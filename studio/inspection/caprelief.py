"""Measure cap relief using the offset between two projected circular outlines.

Use as a cross-check. Off-axis perspective, an illuminated bevel and a recessed
ring can all change apparent height. No physical plane is inferred from a JPEG.
"""

import cv2
import numpy as np


def projected_ellipse(p, n=144):
    x, y, a, b, t = p
    t = np.deg2rad(t)
    theta = np.arange(n) * np.pi * 2 / n
    return np.array([a * np.cos(theta), b * np.sin(theta)]).T @ np.array(
        [[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]]
    ) + [x, y]


def detect(im, seed, mode):
    """Refine a manually initialized oval by sampling 144 rays across an edge."""
    p = np.array(seed, dtype=float)
    gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(float)
    values = np.ptp(im, axis=2) if mode == "chroma" else gray
    r = np.linspace(0.75 if mode == "chroma" else 0.86, 1.125, 161)
    for step in range(4):
        rays = projected_ellipse(p) - p[:2]
        pixels = p[:2] + rays[None, :, :] * r[:, None, None]
        samples = cv2.remap(values.astype("float32"), pixels.astype("float32"), None, cv2.INTER_LINEAR)
        gradient = np.abs(samples[6:] - samples[:-6])
        if mode == "chroma":
            gradient = (samples[:-6] - samples[6:]).clip(min=0)
        if mode == "matte":
            # On matte buttons seek the first change from the uniform center,
            # independently of whether the bevel reflects or absorbs the light.
            drift = np.abs(samples - np.median(samples[:8], axis=0))
            gradient = (drift[6:] - drift[:-6]).clip(min=0) * (drift[:-6] < 5)
        radius = r[3:-3]
        score = gradient * np.exp(-0.5 * ((radius[:, None] - 1) / (0.055 if step == 0 else 0.035)) ** 2)
        best = score.argmax(0)
        selected = score[best, np.arange(len(best))] > (5 if mode in ("chroma", "metal") else 1.35)
        if mode == "chroma":
            selected &= np.max(samples, axis=0) > 88
        if selected.sum() < 64:
            raise ValueError("Not enough edge evidence")
        coords = rays[selected] * radius[best[selected], None] + p[:2]
        (x, y), (minor, major), theta = cv2.fitEllipse(coords.astype(np.float32))
        p = np.array([x, y, major * 0.5, minor * 0.5, theta - 90])
    return p, len(coords)


def oblique(im, src, diameter):
    """Local weak perspective. Keep the two independent fits and their residual."""
    rows = {}
    for seed in src["seeds"]:
        x, y = seed["crop"]
        method = src["method"]
        crop = im[y : y + 369, x : x + (630 if method == "gray" else 400)]
        rim, n = detect(crop, seed["seat"], "chroma" if method == "chroma" else "gray")
        face, k = detect(crop, seed["face"], "matte" if method == "matte" else "metal")
        delta = rim[:2] - face[:2]
        a, b, t = rim[2:]
        # For a circle under local orthographic projection b / a is cos(tilt).
        # A unit height then spans (2 / D) sqrt(a² - b²) along the minor axis.
        theta = np.deg2rad(t)
        normal = np.array([-np.sin(theta), np.cos(theta)])
        px_per_mm = (2 / diameter) * np.sqrt(a * a - b * b)
        if px_per_mm < 0.5:
            raise ValueError("view too near overhead")
        rows[seed["id"]] = dict(
            seatFitPxDeg=rim.round(3).tolist(),
            faceFitPxDeg=face.round(3).tolist(),
            seatRays=n,
            faceRays=k,
            offsetPx=delta.round(3).tolist(),
            acrossPx=round(float(delta @ [normal[1], -normal[0]]), 3),
            projectedPxPerMm=round(float(px_per_mm), 3),
            apparentHeightMm=round(float(delta @ normal / px_per_mm), 3),
        )
    return dict(sha256=src["sha256"], stations=rows)


def raised_front(im, src, width):
    """The main plate, not the ledge behind it, is the local height reference."""
    gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    start, stop = src["search"]
    ppm = src["bodyPx"] / width
    result = []
    for x in src["centers"]:
        y = np.median(gray[start:stop, x - 29 : x + 29], axis=1)
        # First crossing of a 10% loss from the background and first return.
        mask = np.flatnonzero(y < np.median(y[:5]) * 0.9)
        if len(mask) < 4:
            raise ValueError("insufficient front contrast")
        cap, plate = int(start + mask[0]), int(start + mask[-1] + 1)
        result.append(
            dict(centerPx=x, capRow=cap, deckRow=plate, heightMm=round((plate - cap) / ppm, 3))
        )
    return dict(sha256=src["sha256"], onePixelMm=round(1 / ppm, 3), stations=result)


def radial(im, src, width):
    """Radial derivatives of the face bevel and colored light guide, 360 rays."""
    rows = []
    scale = width / src["bodyPx"]
    for x, y in src["seeds"]:
        crop = im[y - 70 : y + 70, x - 70 : x + 70].astype(float)
        chroma = np.ptp(crop, axis=2)
        contours, _ = cv2.findContours(np.uint8(chroma > 90), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
        rings = [cv2.fitEllipse(c) for c in contours if len(c) > 170]
        if len(rings) != 2:
            raise ValueError("colored ring unclear")
        center = np.mean([r[0] for r in rings], axis=0) + [x - 70, y - 70]
        polar = np.deg2rad(np.arange(360))
        radii = np.arange(41, 65, 0.1)
        xy = center + radii[:, None, None] * np.array([np.cos(polar), np.sin(polar)]).T[None, :, :]
        levels = cv2.remap(im, xy.astype(np.float32), None, cv2.INTER_LINEAR).mean(axis=2)
        score = np.median(np.abs(levels[12:] - levels[:-12]), axis=1)
        r = radii[6:-6]

        def diameter(a, b):
            index = int(np.argmax(score * ((r > a) & (r < b))))
            if score[index] < 6:
                raise ValueError("weak contour")
            return round(float(r[index] * 2 * scale), 3)

        rows.append(
            dict(
                centerPx=center.round(3).tolist(),
                flatDiaMm=diameter(42, 48),
                innerDiaMm=diameter(51, 56),
                outerDiaMm=diameter(58, 63),
            )
        )
    return dict(sha256=src["sha256"], onePixelMm=round(scale, 3), stations=rows)
