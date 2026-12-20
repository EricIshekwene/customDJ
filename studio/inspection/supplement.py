"""Independent extra views and height hypotheses. No primary report is written."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

import geometry
import grade
import optical

HERE = Path(__file__).resolve().parent
LIGHT = "deck.target_illuminator"


def file_for(folder, digest):
    for f in sorted(folder.glob("photos-*/*")):
        if f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest() == digest:
            return f
    raise FileNotFoundError(f"Missing private source {digest}")


def unpack(dev, models, baseline):
    m = geometry.Model(models / (dev + ".glb"))
    if m.digest != baseline["modelSha256"]:
        raise ValueError("Stale baseline " + dev)
    d = grade.read(grade.DATA / dev / "dossier.json")
    s = grade.read(HERE / "turntable-measures.json")["instruments"].get(dev, {}).get("overrides", {})
    c = {
        p["id"]: (k, p | s.get(p["id"], {}))
        for k in grade.FACES
        for p in (d.get(k + "_panel") or {}).get("controls", [])
    }
    return geometry.check(
        m,
        c,
        *d["top_panel"]["size_mm"],
        d["body"]["measured"]["top_face_above_desk_mm"]["v"],
        False,
        dev,
    )[-1]


def height(im, ref, xyz, pairs, step=1.0):
    """Translate each test point up one mm. Anchors and camera stay fixed."""

    def moved(step):
        pts = {k: v + np.array([0.0, step, 0.0]) if k in pairs else v for k, v in xyz.items()}
        return optical.perspective(im, ref, pts)[0]

    f = moved(step)
    result = {}
    for k, (a, b) in pairs.items():
        diff = b - a
        v = (f[k][0] - a) / step
        z = xyz[k][1]
        if np.linalg.norm(v) < 0.1:
            continue
        h = float(v @ diff / (v @ v))
        result[k] = dict(
            observedMinusModelPx=diff.round(3).tolist(),
            pxPerMmUp=v.round(3).tolist(),
            modelYmm=round(float(z), 3),
            apparentDeltaMm=round(h, 3),
            unexplainedPx=round(float(np.linalg.norm(diff - v * h)), 3),
        )
    if "post" in ref:
        point = xyz[LIGHT]
        k = LIGHT
        proj0 = moved(-point[1])[k][0]
        v = (moved(10 - point[1])[k][0] - proj0) / 10
        d = np.subtract(ref["post"]["cap"], ref["post"]["sleeve"])
        h = float(d @ v / (v @ v))
        result[k].update(
            lit=ref["post"]["lit"],
            relativeCapMm=round(h, 2),
            relativeUnexplainedPx=round(float(np.linalg.norm(d - v * h)), 2),
        )
    return result


def survey(dev, refs, sources, args):
    baseline = grade.read(args.baseline / (dev + ".json"))
    xyz = unpack(dev, args.models, baseline)
    raw = args.raw / dev / "raw"
    prior = {v["name"]: v for v in baseline["views"]}
    if "alternate" in baseline:
        prior["Alternate"] = baseline["alternate"]
    outcomes = dict(modelSha256=baseline["modelSha256"], prior=prior, extra=[], projections={})
    seen = {v["referenceSha256"] for v in prior.values()}
    for ref in refs + sources:
        name = ref["name"]
        if name in prior:
            if prior[name]["passed"] or name in ("Top", "Alternate"):
                continue
            path = raw / ref["file"]
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            if digest != prior[name]["referenceSha256"]:
                raise ValueError("Stale reference " + dev)
            if dev == "plx-crss12" and name == "Photo":
                ref = dict(ref, post=dict(lit=False, cap=[1381, 96], sleeve=[1396, 124]))
        else:
            digest = ref["sha256"]
            if digest in seen:
                raise ValueError("Duplicate image " + dev)
            seen.add(digest)
            path = file_for(raw, digest)
        im = optical.load(path, ref.get("rotate", 0))
        if "capFaceOffsetsPx" in ref:
            ref = optical.native_centers(im, ref)
        pairs, extra = optical.perspective(im, ref, xyz)
        score = optical.assess(im, ref, pairs, extra)
        if name in prior:
            if score["rmsPx"] != prior[name]["rmsPx"]:
                raise ValueError("Baseline drift " + dev)
        else:
            outcomes["extra"].append(dict(score, referenceSha256=digest))
        outcomes["projections"][name] = height(im, ref, xyz, pairs)
    if "Alternate" in prior:
        a, b = (baseline["landmarks"][name]["test"] for name in ("Top", "Alternate"))

        def residual(q, name):
            ppm = prior[name]["pixelsPerMm"]
            return [
                round(q["dxPx"] / ppm, 3),
                round(q["dyPx"] / prior[name].get("pixelsPerMmY", ppm), 3),
            ]

        outcomes["pairedTopResidualsMm"] = {
            k: [residual(a[k], "Top"), residual(b[k], "Alternate")] for k in a if k in b
        }
    if not any(
        v["calibration"] >= 6 and v["points"] >= 6
        for v in outcomes["extra"] + [prior.get("Alternate", dict(calibration=0))]
    ):
        raise ValueError("No independent supplemental view " + dev)
    return outcomes


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for x in ["models", "baseline", "out"]:
        p.add_argument("--" + x, type=Path, required=True)
    p.add_argument("--raw", type=Path, default=Path.home() / "code/gear-builder-assets/dossiers")
    args = p.parse_args()
    if args.out.resolve().is_relative_to(args.baseline.resolve()):
        raise ValueError("The baseline folder is read-only")
    labels = grade.read(HERE / "supplement-views.json")
    refs = grade.read(HERE / "references.json")
    result = {dev: survey(dev, refs[dev], views, args) for dev, views in labels.items()}
    args.out.parent.mkdir(exist_ok=True, parents=True)
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
