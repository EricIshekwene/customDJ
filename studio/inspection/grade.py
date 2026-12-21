"""Rane Four evidence checks for CustomDJ. No source pixels leave the private folder."""

import argparse
import csv
import hashlib
import json
import struct
from collections import Counter
from pathlib import Path

import capture
import corrections
import geometry
import optical
import performer

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / "device-dossiers"
FACES = "top front rear left right".split()


def read(p):
    return json.loads(p.read_text())


def inspect(dev, refs, args):
    folder = args.catalog / dev
    data = read(folder / "dossier.json")
    components = read(folder / "components.json")["templates"]
    width, depth = data["top_panel"]["size_mm"]
    height = data["body"]["measured"]["top_face_above_desk_mm"]["v"]
    faces = {key: (data.get(key + "_panel") or {}).get("controls", []) for key in FACES}
    ctr = [(c["id"], (key, c.copy())) for key, items in faces.items() for c in items]
    controls = dict(ctr)
    calibrated = read(HERE / "turntable-measures.json")["instruments"].get(dev, {}).get("overrides", {})
    for label, values in calibrated.items():
        controls[label][1].update(values)
    original_rear = {}
    if dev == "ddj-flx10":
        rear = read(HERE.parent / "factory" / "flx-measures.json")
        for label, values in rear["overrides"].items():
            if "z" not in values:
                continue
            part = controls[label][1]
            original_rear[label] = [part["x"], part["z"]]
            part.update(values)
    path = args.models / (dev + ".glb")
    revision = dev == "rane-performer" and getattr(args, "revised_performer", None)
    v2 = dev == "rane-performer" and (args.performer is not None or revision)
    if v2:
        path = revision or args.performer
        survey = read(HERE.parent / "model/measurements.json")
        if revision:
            survey = performer.apply(survey, read(HERE / "performer-offsets.json"))
            # The original two top views informed the candidate. Its score
            # must come from a different source with no fitted control IDs.
            refs = read(HERE / "performer-validation.json")[:1] + [
                v for v in refs if v["name"] in ("Angle", "Photo")
            ]
        for k, p in survey.items():
            controls[k][1].update(p)
    problems = []
    notes = []
    views = []
    report = dict(
        id=dev,
        status="catalog",
        controls=len(ctr),
        templates=len(components),
        model=path.is_file(),
        mapped=0,
        viewsPassed=0,
        viewsRequired=3,
        topP90mm=None,
        views=views,
        issues=problems,
        notes=notes,
        bySurface={k: len(v) for k, v in faces.items()},
    )
    if v2:
        report["revision"] = "performer-v3" if revision else "performer-v2"
    if len(ctr) != len(controls):
        problems.append("Duplicate control ID")
    if Counter(controls.keys()) != Counter(k for t in components for k in t["instances"]):
        problems.append("Template mapping is incomplete")
    if any(
        controls.get(k, ("", {}))[1].get("type") != t["type"]
        for t in components
        for k in t["instances"]
    ):
        problems.append("Template type mismatch")
    if not path.is_file():
        if problems:
            report["status"] = "failed"
        notes.append("No GLB supplied for geometry review")
        return report
    try:
        model = geometry.Model(path)
        stats, errors, warnings, coords, points = geometry.check(
            model, controls, width, depth, height, v2, dev
        )
    except (KeyError, ValueError, IndexError, TypeError, struct.error, OverflowError) as e:
        problems.append(f"Invalid model data ({e})")
        report["status"] = "failed"
        return report
    if original_rear:
        # Report both baselines. The p58 screw and the port center are
        # different vector elements. Grading uses the socket lip center.
        checks = {"page": 58, "basis": rear["basis"], "positions": {}}
        for key, original in original_rear.items():
            if key not in model.origins:
                continue
            p = controls[key][1]
            center = model.origins[key]
            actual = [float(center[0] + width / 2), float(center[1] + height)]
            target = [p["x"], p["z"]]

            def distance(ref):
                return round(sum((v - r) ** 2 for v, r in zip(actual, ref)) ** 0.5, 5)

            checks["positions"][key] = dict(
                originalXZmm=original,
                calibratedXZmm=target,
                actualXZmm=[round(v, 5) for v in actual],
                originalErrorMm=distance(original),
                calibratedErrorMm=distance(target),
            )
        stats["checks"]["rearSurvey"] = checks
    if calibrated:
        measurements = {}
        for key in calibrated:
            if key not in model.bounds:
                continue
            p = controls[key][1]
            if p["type"] == "tonearm_dial":
                target = float(p["h"])
                actual = round(float(model.bounds[key][1, 1]), 3)
                measurements[key] = dict(heightMm=actual, sourceMm=target)
                if abs(target - actual) > 0.1:
                    errors.append(f"Anti-skate height mismatch for {key}")
            else:
                measurements[key] = dict(xMm=round(float(coords[key][0]), 3), sourceMm=p["x"])
        stats["checks"]["turntable"] = measurements
    problems.extend(errors)
    notes.extend(warnings)
    report.update(stats)
    landmarks = report["landmarks"] = {}
    fixed = {p["id"]: p for p in faces["top"]}
    seen = set()
    for ref in refs:
        local = (args.raw / dev / "raw").resolve()
        file = (local / ref["file"]).resolve()
        if not file.is_relative_to(local):
            problems.append("Reference path outside the local dossier")
            continue
        if not file.is_file():
            notes.append(ref["name"] + " reference unavailable locally")
            continue
        if "withheld" in ref:
            notes.append(ref["name"] + " withheld (" + ref["withheld"] + ")")
            continue
        if ref["name"] not in ("Top", "Alternate") and "test" not in ref:
            continue
        try:
            key = hashlib.sha256(file.read_bytes()).hexdigest()
            if ref.get("sha256", key) != key:
                raise ValueError("Reference checksum changed")
            if key in seen:
                raise ValueError("Repeated source")
            seen.add(key)
            im = optical.load(file, ref.get("rotate", 0))
            if ref["name"] in ("Top", "Alternate"):
                pairs, extras = optical.top(im, width, depth, fixed, coords, ref)
            else:
                if getattr(args, "remeasure", False) and "homography" in ref:
                    primary = refs[0]
                    path_top = (local / primary["file"]).resolve()
                    if not path_top.is_relative_to(local) or not path_top.is_file():
                        raise ValueError("Original top image unavailable")
                    source = optical.load(path_top, primary.get("rotate", 0))
                    observed = capture.discover(source, im, data, primary, ref)
                    if any(observed[k] != ref[k] for k in ("anchors", "test")):
                        raise ValueError("Optical landmark recovery changed")
                pairs, extras = optical.perspective(im, ref, points)
            if "capFaceOffsetsPx" in ref or ref.get("registration"):
                if "capFaceOffsetsPx" in ref:
                    native = optical.native_centers(im, ref)
                    corrected, adjusted = optical.perspective(im, native, points)
                else:
                    updated = pairs.copy()
                    if lamp := ref.get("turnedLamp"):
                        label = lamp["id"]
                        center = capture.radial_center(im, lamp["seedPx"], lamp["radiusPx"])
                        updated[label] = (pairs[label][0], center)
                    corrected, adjusted = optical.register_top(im, ref, updated, extras, points, depth)
                    if lamp:
                        adjusted["lampFacePx"] = center.tolist()
                old = ref["name"] + "Original"
                landmarks[old] = optical.details(ref, pairs, extras, controls, points, width, depth)
                original = optical.assess(im, ref, pairs, extras)
                original["name"] = old
                original["referenceSha256"] = key
                report[old] = original
                pairs, extras = corrected, adjusted
            landmarks[ref["name"]] = optical.details(ref, pairs, extras, controls, points, width, depth)
            result = optical.assess(im, ref, pairs, extras)
            if ref.get("registration"):
                result.update(
                    originalP90mm=original["p90mm"],
                    originalRmsPx=original["rmsPx"],
                    originalPoints=original["points"],
                )
            elif "capFaceOffsetsPx" in ref:
                result.update(
                    originalRmsPx=original["rmsPx"],
                    originalAnchorRmsPx=original["anchorRmsPx"],
                    originalPoints=original["points"],
                )
            elif "pixelsPerMm" in extras and ("bounds" in ref or not result["passed"]):
                diag = optical.projection_diagnostic(im, ref, pairs, extras, points)
                if diag is not None:
                    result["poseDiagnostic"] = diag
            result["referenceSha256"] = key
            if ref["name"] == "Top":
                report["topP90mm"] = result["p90mm"]
            if ref["name"] == "Alternate":
                report["alternate"] = result
            else:
                views.append(result)
            if args.overlays:
                st = args.overlays / (dev + "-" + ref["name"])
                optical.mark(im, pairs, st.with_suffix(".jpg"))
                st.with_suffix(".json").write_text(
                    json.dumps({k: [p.tolist(), q.tolist()] for k, (p, q) in pairs.items()})
                )
        except (ValueError, KeyError, optical.cv2.error) as e:
            notes.append(
                ref["name"] + " registration unresolved (" + str(e).splitlines()[0][:100] + ")"
            )
    verified = set(v["name"] for v in views)
    report["missingViews"] = sorted({"Top", "Angle", "Photo"} - verified)
    passed = {v["name"] for v in views if v["passed"]}
    report["viewsPassed"] = len(passed)
    report["status"] = "failed" if problems else "review"
    for v in views:
        if not v["passed"] and v["name"] != "Alternate":
            notes.append(v["name"] + " check needs review (" + ", ".join(v["failures"]) + ")")
    if not {"Top", "Angle", "Photo"}.issubset(passed):
        notes.append("Three-view verification incomplete")
    elif not problems and not warnings:
        report["status"] = "checked"
    return report


def dump(path, obj):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(obj, ensure_ascii=False, allow_nan=False, indent=2) + "\n")
    temp.replace(path)


def publish(out, reports):
    dump(
        out / "index.json",
        {
            d: {
                k: v
                for k, v in r.items()
                if k
                not in (
                    "landmarks",
                    "railDetails",
                    "alternate",
                    "TopOriginal",
                    "AlternateOriginal",
                    "AngleOriginal",
                )
            }
            for d, r in reports.items()
        },
    )
    with (out / "residuals.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "model",
                "view",
                "control",
                "result",
                "dxPx",
                "dyPx",
                "errorPx",
                "errorMm",
                "separateScaleMm",
            ]
        )
        for dev, report in reports.items():
            for view, data in report.get("landmarks", {}).items():
                for name, values in data["test"].items():
                    w.writerow([dev, view, name, "test", *values.values()])
                for role in ("anchors", "unmatched", "unassessed"):
                    for name in data[role]:
                        w.writerow([dev, view, name, role])

    cols = ["id", "status", "controls", "templates", "mapped", "viewsPassed", "topP90mm"]
    with (out / "summary.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(reports.values())
    s = [
        "# Model inspection",
        "",
        "Checks cover device control IDs, placement and selected reference landmarks. A checked model has passed a top view, an angled render and a real photo. A model under review has insufficient evidence or a missed target. A failed model has a structural or catalogue error. Catalogue entries lack an exported model.",
        "",
        "The top target is a 90th percentile error of 1 mm or less on matched centers. Each view requires six or more test landmarks and root mean square error under 5 pixels on renders or 10 pixels on photos. Registration and scoring use separate points. A dash means no measurement. These checks do not certify finishes, printed markings, moving clearances, functional electronics or manufacturing fit.",
        "",
        "| Model | Status | Mapped / total | Templates | Views passed | Top p90 mm | Notes |",
        "|---|---|---:|---:|---:|---:|---|",
    ]
    for k, r in reports.items():
        p = r["topP90mm"]
        notes = ". ".join(r["issues"] + r["notes"])
        s.append(
            f"| {k} | {r['status']} | {r['mapped']} / {r['controls']} | {r['templates']} | {r['viewsPassed']} / 3 | {p if p is not None else '—'} | {notes} |"
        )
    (out / "REPORT.md").write_text("\n".join(s) + "\n")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--catalog", type=Path, default=DATA)
    p.add_argument("--raw", type=Path, default=Path.home() / "code/gear-builder-assets/dossiers")
    p.add_argument("--models", type=Path, required=True)
    twin = p.add_mutually_exclusive_group()
    twin.add_argument(
        "--revised-performer",
        type=Path,
        help="Use the V3 calibrated Twin.glb and held-out maker top view",
    )
    twin.add_argument(
        "--performer", type=Path, help="Use the independent V2 Twin.glb for the Performer"
    )
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--overlays", type=Path, help="Private scratch folder only")
    p.add_argument(
        "--remeasure",
        action="store_true",
        help="Redetect each registered contour set and check against stored labels",
    )
    p.add_argument("--strict", action="store_true", help="Fail if any requested check is unresolved")
    p.add_argument("devices", nargs="*")
    args = p.parse_args()
    if args.overlays:
        if args.overlays.resolve().is_relative_to(
            args.out.resolve()
        ) or args.overlays.resolve().is_relative_to(HERE.parents[1]):
            p.error("Keep overlays outside published files and outside the repository")
        args.overlays.mkdir(parents=True, exist_ok=True)
    args.out.mkdir(parents=True, exist_ok=True)
    refs = read(HERE / "references.json")
    inventory = sorted(f.parent.name for f in args.catalog.glob("*/components.json"))
    reports = {}
    for dev in args.devices or inventory:
        if dev not in inventory:
            p.error("Device is not in inventory")
        # New donors keep camera measurements with their numeric dossier.
        local = [args.catalog / dev / name for name in ('references.json', 'verification/references.json')]
        measurements = refs.get(dev) or next((read(f) for f in local if f.exists()), [])
        report = reports[dev] = inspect(dev, measurements, args)
        dump(args.out / (dev + ".json"), report)
        print(
            dev,
            report["status"],
            report["mapped"],
            report["viewsPassed"],
            report["topP90mm"],
            flush=True,
        )
    corrections.publish(args.out, reports)
    publish(args.out, reports)
    return int(
        any(
            v["status"] == "failed" or args.strict and v["status"] != "checked"
            for v in reports.values()
        )
    )


if __name__ == "__main__":
    raise SystemExit(main())
