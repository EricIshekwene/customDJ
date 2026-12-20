"""Check measured control envelopes on exported meshes, including candidate assemblies."""

import argparse
import json
from collections import Counter
from pathlib import Path

import geometry
import grade

ROUND = (
    "button",
    "knob",
    "encoder",
    "rotary_switch",
    "jog_wheel",
    "jog",
    "performance_pad",
    "turntable_platter",
)
PROFILES = {
    "ddj-flx10": (1.73, 0.35),
    "opus-quad": (1.61, 0.3),
    "xdj-rx3": (1.34, 0.45),
    "xdj-az": (1.49, 0.30),
    "ddj-400": (1.45, 0.20),
    "ddj-flx4": (1.48, 0.30),
    "ddj-flx6": (1.63, 0.41),
}


def number(x):
    if isinstance(x, dict):
        x = x.get("v")
    return float(x) if isinstance(x, (float, int)) and not isinstance(x, bool) else None


def extents(model, parent, node):
    lo, hi = model.local[node] - model.origins[parent] @ model.axes[parent]
    return dict(
        w=round(float(hi[0] - lo[0]), 3),
        d=round(float(hi[2] - lo[2]), 3),
        height=round(float(hi[1]), 3),
        bottom=round(float(lo[1]), 3),
    )


def audit(model, dev, face, p):
    k = p["id"]
    t = p["type"]
    alerts = []
    result = dict(type=t, face=face, review=alerts)
    if model.count[k] != 1 or k not in model.local:
        alerts.append("absent, repeated or empty control")
        return result

    def review(code, source, value):
        alerts.append(f"{code}: source {source:.2f}, mesh {value:.2f} mm")

    q = extents(model, k, k)
    result["meshMm"] = q
    children = model.children[k]
    parts = {v: extents(model, k, v) for v in children if v in model.local and model.count[v] == 1}
    result["children"] = len(children)
    if sum(float(x) > 0.01 for x in (q["w"], q["d"], q["height"] - q["bottom"])) < 2:
        alerts.append("collapsed geometry")
    if face != "top":
        return result
    if t in ROUND:
        # A curved sector's axis-aligned bounds depend on angular span and the
        # manufacturing gap. Its rectangular callout is not a minimum envelope.
        if p.get("sector"):
            result["requiresSectorReview"] = True
            return result
        dia = number(p.get("dia"))
        for axis, val in [("w", dia or number(p.get("w"))), ("d", dia or number(p.get("d")))]:
            if val and q[axis] + max(0.5, val * 0.04) < val:
                review("footprint " + axis, val, q[axis])
        if dia and t in ("knob", "encoder", "rotary_switch", "button", "jog", "jog_wheel"):
            for field in ("knurl_dia", "skirt_dia", "ring_dia", "hole_dia", "recess_dia"):
                val = number(p.get(field))
                if val and val > dia and val > max(q["w"], q["d"]) + max(0.5, val * 0.03):
                    review(
                        "inspect seat " + field
                        if field in ("hole_dia", "ring_dia", "recess_dia")
                        else "undersized " + field,
                        val,
                        max(q["w"], q["d"]),
                    )
        h = number(p.get("h"))
        if t in ("jog_wheel", "turntable_platter"):
            platter = p.get("platter")
            spindle = platter.get("spindle") if isinstance(platter, dict) else None
            if isinstance(spindle, dict) and number(spindle.get("top_above_panel")):
                h = number(spindle["top_above_panel"])
            mat = p.get("slipmat")
            if isinstance(mat, dict) and number(mat.get("top_h")):
                h = max(h or 0, number(mat["top_h"]))
        if dev == "ddj-flx10" and k.split(".")[-1] in (
            "loop_in",
            "loop_out",
            "four_beat",
            "deck_select",
        ):
            # Rear and front silhouette in TRANSPORT.md.
            h = 1.9
        if dev == "xdj-az" and t == "performance_pad":
            # elevations.py measured both the front and side of the manufacturer drawing.
            h = 2.0

        # Transports with direct profile evidence are compared to that profile instead
        # of their older nominal heights. Retain both measurements for traceability.
        if h is not None:
            result["nominalHeightMm"] = h
        if t == "button" and k.endswith((".cue", ".play")) and dia and dia >= 20:
            key = next(
                (
                    v
                    for v in parts
                    if v.startswith(("Spun key face", "Spun metal cap", "Turned actuator"))
                ),
                None,
            )
            cap = parts[key] if key else q
            result["faceHeightMm"] = cap["height"]
            if dev in PROFILES:
                target, tolerance = PROFILES[dev]
                result["profileMm"] = [target, tolerance]
                if abs(cap["height"] - target) > tolerance:
                    review("profile height", target, cap["height"])
            elif cap["height"] > 3 and dev.startswith(("ddj-", "xdj-", "cdj-")):
                alerts.append("transport over 3 mm, check unoccluded side profile")
        elif (
            h is not None
            and h > 0
            and abs(q["height"] - h) > max(0.7, 0.08 * h)
            and not p.get("base_z")
        ):
            review("nominal height", h, q["height"])
        if t in ("jog", "jog_wheel"):
            for prefix, field in [("Rotor:", "dia"), ("Pixels:", "display_dia")]:
                row = next((v for n, v in parts.items() if n.startswith(prefix)), None)
                val = number(p.get(field))
                if row:
                    result[prefix[:-1]] = row
                    if val and abs(max(row["w"], row["d"]) - val) > max(0.5, 0.02 * val):
                        review(prefix[:-1] + " extent", val, max(row["w"], row["d"]))
                elif val and field == "display_dia":
                    alerts.append("display child not separately identifiable")
    if t.endswith("fader"):
        row = parts.get("Cap:" + k)
        cap = p.get("cap")
        if row and isinstance(cap, dict):
            result["capMm"] = row
            for key, field in [("w", "w"), ("d", "d"), ("h", "height")]:
                v = number(cap.get(key))
                if v and abs(row[field] - v) > max(0.6, 0.08 * v):
                    review("fader cap " + field, v, row[field])
    return result


def inspect(file, d, dev):
    model = geometry.Model(file)
    rows = {}
    overrides = (
        grade.read(grade.HERE / "turntable-measures.json")["instruments"]
        .get(dev, {})
        .get("overrides", {})
    )

    for face in grade.FACES:
        for c in (d.get(face + "_panel") or {}).get("controls", []):
            if c["id"] in rows:
                raise ValueError("duplicate control " + c["id"])
            rows[c["id"]] = audit(model, dev, face, c | overrides.get(c["id"], {}))
    return dict(
        id=dev,
        modelSha256=model.digest,
        count=len(rows),
        flagged=sum(bool(r["review"]) for r in rows.values()),
        controls=rows,
    )


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--models", type=Path, required=True)
    p.add_argument("--performer", type=Path)
    p.add_argument("--staged", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("ids", nargs="*")
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    result = {}
    counts = Counter()
    for dev in args.ids or grade.read(grade.HERE / "references.json"):
        file = args.models / (dev + ".glb")
        if args.performer and dev == "rane-performer":
            file = args.performer
        if args.staged and (args.staged / (dev + ".glb")).is_file():
            file = args.staged / (dev + ".glb")
        d = grade.read(grade.DATA / dev / "dossier.json")
        q = inspect(file, d, dev)
        (args.out / (dev + ".parts.json")).write_text(json.dumps(q, indent=2, allow_nan=False) + "\n")
        result[dev] = {k: v for k, v in q.items() if k != "controls"}
        counts.update(msg.split(":")[0] for r in q["controls"].values() for msg in r["review"])
    report = dict(
        total=sum(q["count"] for q in result.values()),
        flagged=sum(q["flagged"] for q in result.values()),
        reasons=counts,
        models=result,
    )
    (args.out / "parts-index.json").write_text(json.dumps(report, indent=2) + "\n")
    print(report["total"], report["flagged"], counts)


if __name__ == "__main__":
    main()
