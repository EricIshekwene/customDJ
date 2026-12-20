"""Cross-check control shoulder diameters against private overhead references."""

import argparse
import hashlib
import json
from pathlib import Path

import cv2
import numpy as np

import grade
import optical
from parts import number


def edge(image, xy, ppm, dia, expected):
    # Sample radial contrast at every pixel in 48 directions. A printed
    # legend or pointer on one side cannot create a high median edge.
    radii = np.arange(1, expected * ppm * 0.71, 0.25)
    t = np.linspace(0, np.pi * 2, 48, endpoint=False)
    direction = np.array([np.cos(t), np.sin(t)]).T
    sample = np.array(xy) + radii[:, None, None] * direction
    g = cv2.remap(image, sample.astype(np.float32), None, cv2.INTER_LINEAR).astype(float)
    delta = np.abs(g[5:] - g[:-5])
    score = np.quantile(delta, 0.5, axis=1) + np.quantile(delta, 0.65, axis=1) * 0.3
    r = (radii[5:] + radii[:-5]) * 0.5
    if len(r) < 3:
        return dict(status="too few pixels")
    peaks = (
        np.where((score[1:-1] >= score[:-2]) & (score[1:-1] > score[2:]) & (score[1:-1] > 5.0))[0] + 1
    )
    peaks = [k for k in peaks if r[k] > dia * ppm / 2 - 0.25 and r[k] < expected * ppm * 0.65]
    if not peaks:
        return dict(status="no distinct shoulder")
    k = max(peaks, key=lambda k: score[k])
    measured = 2 * r[k] / ppm
    tol = max(1.2 / ppm, 0.045 * expected)
    status = "compatible" if abs(measured - expected) < tol else "ambiguous"
    return dict(
        status=status,
        edgeMm=round(measured, 3),
        resolutionMm=round(1 / ppm, 3),
        contrast=round(float(score[k]), 2),
        tolMm=round(tol, 3),
    )


def survey(dev, raw, ref):
    d = grade.read(grade.DATA / dev / "dossier.json")
    P = d["top_panel"]["controls"]
    candidates = {}
    for p in P:
        dia = number(p.get("dia"))
        if not dia or p["type"] not in ("encoder", "knob", "rotary_switch"):
            continue
        target = max(number(p.get("skirt_dia")) or 0, number(p.get("knurl_dia")) or 0)
        if target > dia + 0.45:
            candidates[p["id"]] = (dia, target)
    if not candidates:
        return
    file = raw / dev / "raw" / ref["file"]
    digest = hashlib.sha256(file.read_bytes()).hexdigest()
    if digest != ref["sha256"]:
        raise ValueError("reference changed")
    im = optical.load(file, ref.get("rotate", 0))
    gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    fixed = {p["id"]: p for p in P}
    expected = {k: (p["x"], p["y"]) for k, p in fixed.items()}
    pairs, info = optical.top(im, *d["top_panel"]["size_mm"], fixed, expected, ref)
    scale = info["pixelsPerMm"]
    origin = info.get("_origin", ref.get("bounds", [0, 0]))[:2]
    results = {}
    for k, (dia, target) in candidates.items():
        p = fixed[k]
        xy = pairs[k][1] if k in pairs else np.array(origin) + np.array(expected[k]) * scale
        q = edge(gray, xy, scale, dia, target)
        results[k] = dict(
            dia=dia,
            target=target,
            source=p.get("conf", {}).get("size"),
            center="contour" if k in pairs else "registered",
            **q,
        )
    return dict(sourceSha256=digest, controls=results)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--raw", type=Path, default=Path.home() / "code/gear-builder-assets/dossiers")
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    result = {}
    for dev, refs in grade.read(grade.HERE / "references.json").items():
        q = survey(dev, args.raw, refs[0])
        if q:
            result[dev] = q
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
