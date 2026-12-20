"""Rank local discrepancies. Errors are observations, not machining instructions."""

import csv
import json
import math
from collections import Counter
from pathlib import Path


def offset(row, view):
    p = view["pixelsPerMm"]
    return (row["dxPx"] / p, row["dyPx"] / view.get("pixelsPerMmY", p))


def publish(out, reports):
    rows = []
    for dev, report in reports.items():
        evidence = report.get("landmarks", {})
        for view in report["views"]:
            name = view["name"]
            for key, residual in evidence[name]["test"].items():
                candidate = dict(
                    device=dev,
                    view=name,
                    id=key,
                    passed=view["passed"],
                    method=view["method"],
                    **residual,
                )
                if "pixelsPerMm" in view:
                    dx, dy = offset(residual, view)
                    candidate.update(dxMm=round(dx, 3), dyMm=round(dy, 3))
                    other = evidence.get("Alternate", {}).get("test", {}).get(key)
                    if other and report.get("alternate"):
                        sx, sy = offset(other, report["alternate"])
                        delta = math.hypot(sx - dx, sy - dy)
                        candidate.update(
                            secondDxMm=round(sx, 3),
                            secondDyMm=round(sy, 3),
                            differenceMm=round(delta, 3),
                        )
                        if (dx * sx + dy * sy) > 0 and delta <= 0.5:
                            candidate["agreementMm"] = min(other["errorMm"], residual["errorMm"])
                rows.append(candidate)
    cols = "device view id passed method dxPx dyPx errorPx dxMm dyMm errorMm secondDxMm secondDyMm differenceMm agreementMm".split()
    rows.sort(key=lambda row: (row["view"] != "Top", -row.get("errorMm", row["errorPx"])))
    with (out / "ranked.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    counts = Counter(r["status"] for r in reports.values())
    all_views = [v for r in reports.values() for v in r["views"]]
    failed = [(r["id"], v) for r in reports.values() for v in r["views"] if not v["passed"]]
    s = [
        "# Reference discrepancies",
        "",
        f"{len(reports)} models · {counts['checked']} checked · {counts['review']} under review · {counts['failed']} structural failures",
        f"{len(all_views)} views scored · {len(all_views) - len(failed)} within target · {len(failed)} outside target · {len(reports) * 3 - len(all_views)} missing",
        f"{len(rows)} test observations · {sum(v['calibration'] for v in all_views)} matched calibration landmarks",
        "",
        "## Top registrations",
        "",
        "A corrected score uses the declared camera or shell measurements. Calibration and scoring use different landmarks. The original score uses a single scale from the shell width or an isolated calibration set. Angled projections keep the width-derived conversion to approximate millimetres.",
        "",
        "| Model | Method | Original p90 mm | Updated p90 mm | Test points | Second p90 mm |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for r in reports.values():
        v = next((v for v in r["views"] if v["name"] == "Top"), {})
        if "originalP90mm" in v:
            s.append(
                f"| {r['id']} | {v['method']} | {v['originalP90mm']} | {v['p90mm']} | {v['points']} | {r.get('alternate', {}).get('p90mm', '—')} |"
            )
    s += [
        "",
        "## Largest repeated shifts",
        "",
        "Two top images must agree in direction and to within 0.5 mm. The rank uses the smaller error. Some product images reuse the same rendering. Treat repeated shifts as leads for measurement. Lens distortion, cap height, lighting and limited pixels can cause similar shifts. Positive x points right. Positive y points toward the DJ.",
        "",
        "| Model | Control | Primary x, y mm | Secondary x, y mm |",
        "|---|---|---:|---:|",
    ]
    for row in sorted(
        (q for q in rows if q.get("agreementMm", 0) >= 0.5), key=lambda q: -q["agreementMm"]
    )[:25]:
        s.append(
            f"| {row['device']} | {row['id']} | {row['dxMm']}, {row['dyMm']} | {row['secondDxMm']}, {row['secondDyMm']} |"
        )
    s += [
        "",
        "## Failed reference views",
        "",
        "| Model | View | RMS px | Worst tested control | Worst px | Reason |",
        "|---|---|---:|---|---:|---|",
    ]
    for name, v in sorted(failed, key=lambda item: -item[1]["rmsPx"]):
        s.append(
            f"| {name} | {v['name']} | {v['rmsPx']} | {v['worst']} | {v['maxPx']} | {', '.join(v['failures'])} |"
        )
    if len(all_views) < len(reports) * 3:
        s += ["", "## Missing views", ""]
    for r in reports.values():
        if r.get("missingViews"):
            s.append(f"- {r['id']} — {', '.join(r['missingViews'])}")
    s += [
        "",
        "See ranked.csv for individual scored errors, residuals.csv for controls outside each test set, and each model JSON for its calibration and fader checks.",
    ]
    history = json.loads(Path(__file__).with_name("review-baseline.json").read_text())
    comparison = []
    for name, baseline in history.items():
        for v in reports.get(name, {}).get("views", []):
            old = baseline["views"][v["name"]]
            if old["referenceSha256"] != v["referenceSha256"]:
                continue
            if v["name"] == "Photo" and old["passed"] and v["passed"]:
                continue
            if v["name"] == "Top" and old["passed"] and v["passed"]:
                continue
            comparison.append(
                dict(
                    device=name,
                    view=v["name"],
                    baselineRmsPx=old["rmsPx"],
                    baselineP90mm=old.get("p90mm"),
                    baselineAnchorRmsPx=old.get("anchorRmsPx"),
                    baselinePoints=old["points"],
                    beforeNativeMarksRmsPx=v.get("originalRmsPx") if v["name"] == "Angle" else None,
                    rmsPx=v["rmsPx"],
                    p90mm=v.get("p90mm"),
                    anchorRmsPx=v.get("anchorRmsPx"),
                    points=v["points"],
                    oldPassed=old["passed"],
                    passed=v["passed"],
                    baselineModel=baseline["modelSha256"],
                    model=reports[name]["modelSha256"],
                    reference=v["referenceSha256"],
                )
            )
    if comparison:
        with (out / "changes.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=comparison[0])
            writer.writeheader()
            writer.writerows(comparison)
        s.extend(
            [
                "",
                "## Rechecked measurements",
                "",
                "The baseline is the first complete run with all three references per device. The middle reading uses the current mesh with the initial angle markers. Native markings use the visible cap face. Each row keeps its original test and calibration IDs. Top registration includes raised light centers where visible. See changes.csv for digests and additional metrics.",
                "",
                "| Model | View | Baseline RMS px | Before native marks px | Current RMS px | Result |",
                "|---|---|---:|---:|---:|---|",
            ]
        )
        for m in comparison:
            state = "within target" if m["passed"] else "review"
            s.append(
                f"| {m['device']} | {m['view']} | {m['baselineRmsPx']} | {m['beforeNativeMarksRmsPx'] or '—'} | {m['rmsPx']} | {state} |"
            )
    (out / "REVIEW.md").write_text("\n".join(s) + "\n")
