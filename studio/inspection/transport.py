"""Measure transport controls separately from the enclosing jog/knob silhouette."""

import argparse
import hashlib
import json
import math
from pathlib import Path

import cv2
import numpy as np

import caprelief
import geometry
import grade
import optical
from parts import PROFILES


def check(path, src):
    f = path / src["file"]
    if hashlib.sha256(f.read_bytes()).hexdigest() != src["sha256"]:
        raise ValueError("changed reference")
    return f


def profile(path, src, width):
    # A clear local strip must be selected on each side of a step.
    im = cv2.cvtColor(optical.load(check(path, src)), cv2.COLOR_BGR2GRAY)

    def edge(key):
        a, b = src[key]
        hit = im[:, a:b] < src["threshold"]
        if not hit.any(0).all():
            raise ValueError("edge absent")
        return float(np.median(hit.argmax(0)))

    s = src["bodyPx"] / width
    q = {key: edge(key) for key in ("plate", "cap", "guide") if key in src}
    return dict(
        rows=q,
        pxPerMm=round(s, 4),
        silhouetteMm={k: round((q["plate"] - y) / s, 3) for k, y in q.items() if k != "plate"},
        onePixelMm=round(1 / s, 3),
    )


def side(path, src, span):
    # Here the side tangent of the cutout, not its near edge, locates the deck.
    im = optical.load(check(path, src))
    a = np.asarray(src["centers"])
    b = np.asarray(src["capCenters"])
    if not np.all((a >= 0) & (a < im.shape[1::-1]) & (b >= 0) & (b < im.shape[1::-1])):
        raise ValueError("side landmark")
    s = np.linalg.norm(a[0] - a[1]) / span
    return dict(
        apparentCapMm=((a[:, 1] - b[:, 1]) / s).round(3).tolist(),
        pxPerMm=round(float(s), 4),
        uncertaintyMm=round(2 / s, 3),
        guide="Inside shadow lip. Absolute guide Z unresolved.",
    )


def lens(path, src, width):
    im = optical.load(check(path, src))
    out = {}
    for j, (x, y) in enumerate(src["seeds"]):
        top = "bodyPx" in src
        w, h = (86, 86) if top else (195, 155)
        b, g, r = np.moveaxis(im[y - h : y + h, x - w : x + w].astype(float), 2, 0)
        color = g - r if j else r - b
        ok = color > 55
        if top:
            Y, X = np.indices(ok.shape)
            ok &= np.hypot(X - w, Y - h) < 79
        contours, _ = cv2.findContours(ok.astype("uint8"), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
        rings = sorted(contours, key=cv2.contourArea, reverse=True)[:2]
        if len(rings) < 2:
            raise ValueError("Ring edges absent")
        (u, v), (minor, major), _ = cv2.fitEllipse(rings[0])
        inner = cv2.fitEllipse(rings[1])[1]
        q = dict(
            centerPx=[round(x - w + u, 2), round(y - h + v, 2)],
            innerOuterRatio=round(inner[1] / major, 4),
        )
        if top:
            s = src["bodyPx"] / width
            q.update(innerRadiusMm=round(inner[1] / 2 / s, 3), outerRadiusMm=round(major / 2 / s, 3))
            rad = np.hypot(X - u, Y - v)
            value = np.maximum.reduce([r, g, b])
            # Bright reflecting bevel begins at the flat disc edge.
            levels = np.array([np.percentile(value[abs(rad - i) < 0.5], 90) for i in range(49, 62)])
            q["bevelStartMm"] = round((49.5 + int(np.argmax(np.diff(levels)))) / s, 3)
        out[["cue", "play"][j]] = q
    return out


def drawing(path, src):
    import pymupdf

    doc = pymupdf.open(check(path, src))
    page = doc[src["page"] - 1]

    def strokes(w):
        return [
            o
            for o in shapes
            if abs(o["rect"].width - w) < 0.02
            and abs((o["rect"].x0 + o["rect"].x1) / 2 - src["centerPt"]) < 0.01
        ]

    shapes = page.get_drawings()
    bottom = max(strokes(src["deckWidthPt"]), key=lambda o: o["rect"].y0)
    top = max(strokes(src["capWidthPt"]), key=lambda o: o["rect"].y0)
    a = bottom["items"][0][1].y
    b = top["items"][0][1].y
    h = (a - b) * 25.4 / 72 / math.cos(math.radians(src["tiltDeg"]))
    return dict(
        page=src["page"],
        capPt=round(b, 4),
        deckPt=round(a, 4),
        heightMm=round(h, 3),
        flatRadiusMm=round(top["rect"].width * 25.4 / 144, 3),
        outerRadiusMm=round(bottom["rect"].width * 25.4 / 144, 3),
    )


def transport(model):
    out = {}
    for k, children in model.children.items():
        if not k.startswith(("deck_left.", "deck_right.", "transport.")) or not k.endswith(
            (".cue", ".play")
        ):
            continue
        meshes = {}
        for c in children:
            if not c.startswith(
                (
                    "Spun",
                    "Turned",
                    "Illuminated",
                    "Guide gasket",
                    "Light guide",
                    "Transport",
                    "Retaining",
                    "Switch",
                    "Cap",
                    "Key",
                    "Round",
                )
            ):
                continue
            a, b = model.local[c] - model.origins[k] @ model.axes[k]
            meshes[c.split(".")[0]] = dict(
                radiusMm=round(float((b[0] - a[0]) / 2), 3), topMm=round(float(b[1]), 3)
            )
        out[k] = meshes
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--models", type=Path, required=True)
    p.add_argument("--staged", type=Path)
    p.add_argument("--raw", type=Path, default=Path.home() / "code/gear-builder-assets/dossiers")
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    result = {}
    for dev, sources in grade.read(grade.HERE / "transport-sources.json").items():
        raw = args.raw / dev / "raw"
        d = grade.read(grade.DATA / dev / "dossier.json")
        w = d["top_panel"]["size_mm"][0]
        file = args.models / (dev + ".glb")
        if args.staged and (args.staged / file.name).is_file():
            file = args.staged / file.name
        model = geometry.Model(file)
        q = result[dev] = dict(modelSha256=model.digest, mesh=transport(model))
        if dev in PROFILES:
            q["nominalAndToleranceMm"] = list(PROFILES[dev])
        for role, src in sources.items():
            if role == "oblique":
                control = next(p for p in d["top_panel"]["controls"] if p["id"] == "deck_left.play")
                dia = control.get("hole_dia", control["dia"])
                q[role] = [caprelief.oblique(cv2.imread(str(check(raw, r))), r, dia) for r in src]
            if role == "raisedFront":
                q[role] = caprelief.raised_front(cv2.imread(str(check(raw, src))), src, w)
            if role == "radial":
                q[role] = caprelief.radial(cv2.imread(str(check(raw, src))), src, w)
            if role == "front":
                q[role] = [profile(raw, r, w) for r in src]
            if role == "drawing":
                q[role] = drawing(raw, src)
            if role == "side":
                C = {p["id"]: p for p in d["top_panel"]["controls"]}
                q[role] = side(raw, src, C["deck_left.play"]["y"] - C["deck_left.cue"]["y"])
            if role in ["photos", "tops"]:
                q[role] = [lens(raw, r, w) for r in src]
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
