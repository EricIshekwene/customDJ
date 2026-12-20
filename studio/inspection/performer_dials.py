"""Cross-check both encoder outlines and compensate for rear profile occlusion."""

import argparse
import hashlib
import json
from pathlib import Path

import cv2
import numpy as np
import pymupdf

import grade


def read_manual(file):
    digest = hashlib.sha256(file.read_bytes()).hexdigest()
    if digest != "13b9c3ff4dffe95d0fd0460a28af40d8d2115f91cbc513b784e7e8b8651cf97f":
        raise ValueError("path map requires the v1.5 guide")
    pdf = pymupdf.open(file)
    shapes = pdf[5].get_drawings()
    refs = [shapes[k]["rect"] for k in (3485, 3486, 3488, 3490)]
    mm = 376.9 / (max(r.y1 for r in refs) - min(r.y0 for r in refs))
    out = {}
    for control, inner, outer in (("beat_jump_length", 2496, 3223), ("scroll_load", 3338, 3339)):
        a, b = shapes[inner]["rect"], shapes[outer]["rect"]
        separation = mm * np.hypot(a.x0 + a.x1 - b.x0 - b.x1, a.y0 + a.y1 - b.y0 - b.y1) / 2
        if separation > 0.1 or max(abs(a.width - a.height), abs(b.width - b.height)) * mm > 0.1:
            raise ValueError("not concentric circles")
        out[control] = dict(
            paths=[inner, outer],
            centersApartMm=round(float(separation), 4),
            innerDiameterMm=round(a.width * mm, 3),
            outerDiameterMm=round(b.width * mm, 3),
            outerStrokeMm=round(shapes[outer]["width"] * mm, 3),
            inkDiameterMm=round((b.width + shapes[outer]["width"]) * mm, 3),
        )
    return dict(digest=digest, page=6, scale=mm, contours=out)


def rear(file):
    im = cv2.imread(str(file), cv2.IMREAD_GRAYSCALE)
    if im.shape != (268, 1739):
        raise ValueError("rear image changed")
    ledge = [20, 608, 1117, 1689]
    # Exclude the two small controls hidden by turntables, and the paddles.
    peaks = [78, 573, 680, 758, 832, 870, 908, 983, 1057, 1180, 1664]

    def centerline(x):
        return float(np.median((im[:90, x - 4 : x + 4] < 138).argmax(0)))

    plate = float(np.median([centerline(x) for x in ledge]))
    scale = 783.3 / (1733 - 5 + 1)
    h = np.array([(plate - centerline(x)) * scale for x in peaks])
    return dict(
        digest=hashlib.sha256(file.read_bytes()).hexdigest(),
        capX=peaks,
        panelX=ledge,
        panelRow=plate,
        mmPerPixel=round(scale, 4),
        heightMm=h.round(3).tolist(),
        medianMm=round(float(np.median(h)), 3),
    )


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--raw", type=Path, default=Path.home() / "code/gear-builder-assets/dossiers")
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    root = args.raw / "rane-performer/raw"
    data = dict(
        manual=read_manual(root / "manuals/performer-user-guide-v1.5.pdf"),
        silhouette=rear(root / "photos-official/rane-rear-89e415.jpg"),
    )
    widths = grade.read(grade.HERE.parent / "model/outlines.json")
    for k, r in data["manual"]["contours"].items():
        for group in ("deck_left", "deck_right"):
            if abs(widths[group + "." + k][0] - r["innerDiameterMm"]) > 0.01:
                raise ValueError("grip does not agree with outline")
    args.out.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
