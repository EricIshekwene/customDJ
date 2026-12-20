"""Compare actual V2 and V3 exports against fixed private observations."""

import argparse
import hashlib
from pathlib import Path

import numpy as np

import capture
import geometry
import grade
import optical
import performer


def check_views(source, reference, extra, raw, data, survey, reserved):
    model = geometry.Model(source)
    mapping = {
        a["id"]: (face, dict(a, **survey[a["id"]]))
        for face in ("top", "front", "rear")
        for a in data[face + "_panel"]["controls"]
    }
    stats, errors, warnings, coords, points = geometry.check(
        model, mapping, 783.3, 376.9, 90.5, True, "rane-performer"
    )
    if stats["mapped"] != 191 or errors or warnings or stats["maxPlacementMm"] > 0.001:
        raise ValueError(f"Export disagrees with survey. {errors} {warnings} {stats['maxPlacementMm']}")
    fixed = {q["id"]: q for q in data["top_panel"]["controls"]}
    summary = dict(
        model=stats["modelSha256"],
        maxPlacementMm=stats["maxPlacementMm"],
        mapped=stats["mapped"],
        checks={},
    )

    def image(ref):
        path = raw / ref["file"]
        if (
            not path.resolve().is_relative_to(raw.resolve())
            or hashlib.sha256(path.read_bytes()).hexdigest() != ref["sha256"]
        ):
            raise ValueError("Local reference mismatch")
        return optical.load(path)

    rendered = image(reference[0])
    for label, ref in zip(
        ["guideMaker", "guideSerato", "heldTop", "angle", "manualPhoto", "reviewUnlit", "reviewLit"],
        [reference[0], reference[3], extra[0], reference[1], reference[2], extra[1], extra[2]],
    ):
        im = image(ref)
        if "bounds" in ref:
            pairs, info = optical.top(im, 783.3, 376.9, fixed, coords, ref)
            pairs, info = optical.register_top(im, ref, pairs, info, points, 376.9)
            # The paired control subset is identical across all three renders.
            held = [
                np.linalg.norm((q - p) / [info["pixelsPerMm"], info["pixelsPerMmY"]])
                for k, (p, q) in pairs.items()
                if k in reserved
            ]
            if len(held) != len(reserved):
                raise ValueError("Missing reserved points")
            info["reservedCount"] = len(held)
            info["reservedMedianMm"] = round(float(np.median(held)), 3)
            info["reservedP90mm"] = round(float(np.quantile(held, 0.9)), 3)
        else:
            if "homography" in ref:
                recovered = capture.discover(rendered, im, data, reference[0], ref)
                if any(recovered[k] != ref[k] for k in ("anchors", "test")):
                    raise ValueError("Changed optical correspondences")
            pairs, info = optical.perspective(im, ref, points)
        result = optical.assess(im, ref, pairs, info)
        summary["checks"][label] = {
            k: v
            for k, v in result.items()
            if k
            in (
                "points",
                "calibration",
                "rmsPx",
                "maxPx",
                "medianMm",
                "p90mm",
                "reservedCount",
                "reservedMedianMm",
                "reservedP90mm",
                "passed",
            )
        }
    return summary, model


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("v2", type=Path)
    p.add_argument("candidate", type=Path)
    p.add_argument("--raw", type=Path, default=Path.home() / "code/gear-builder-assets/dossiers")
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    raw = args.raw / "rane-performer/raw"
    data = grade.read(grade.DATA / "rane-performer/dossier.json")
    offsets = grade.read(grade.HERE / "performer-offsets.json")
    refs = grade.read(grade.HERE / "references.json")["rane-performer"]
    extra = grade.read(grade.HERE / "performer-validation.json")
    if extra[0]["sha256"] in offsets["sources"]:
        raise ValueError("Validation and fit image overlap")
    survey = grade.read(performer.MODEL / "measurements.json")
    updated = performer.apply(survey, offsets)
    reserved = {k for s in offsets["panels"].values() for k in s["reserved"]}
    before, old = check_views(args.v2, refs, extra, raw, data, survey, reserved)
    after, new = check_views(args.candidate, refs, extra, raw, data, updated, reserved)
    if before["model"] != offsets["baseline"]:
        raise ValueError("Baseline GLB checksum mismatch")
    changed = []
    for key in survey:
        movement = new.origins[key] - old.origins[key]
        expected = np.array([offsets["offsets"].get(key, {}).get("dx", 0), 0, 0])
        if np.linalg.norm(movement - expected) > 0.001:
            raise ValueError("Unexpected control motion for " + key)
        if np.linalg.norm(movement) > 0.001:
            changed.append(key)
    tests = after["checks"]
    base = before["checks"]
    passed = (
        all(tests[k]["passed"] for k in tests)
        and all(
            tests[k]["reservedP90mm"] < base[k]["reservedP90mm"]
            for k in ("guideMaker", "guideSerato", "heldTop")
        )
        and all(tests[k]["rmsPx"] < base[k]["rmsPx"] for k in ("reviewUnlit", "reviewLit"))
    )
    result = dict(measuredShifts=len(changed), before=before, after=after, passed=passed)
    grade.dump(args.out, result)
    print("Corrected controls", len(changed))
    for key in tests:
        value = "p90mm" if "p90mm" in tests[key] else "rmsPx"
        print(key, value, base[key][value], tests[key][value])
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
