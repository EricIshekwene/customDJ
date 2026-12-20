"""Independent side-profile, finish and legend diagnostics on two full controller exports."""

import argparse
import hashlib
import json
import re
import struct
import subprocess
from pathlib import Path

import cv2
import numpy as np

import geometry
import optical
from grade import DATA, HERE, dump, read

VIEWS = {
    "rane-four": [
        ("front", "photos-official/rane-front-d3363a.webp"),
        ("rear", "photos-official/rane-rear-440a6e.webp"),
        ("front", "photos-retailer/zzounds-front-1.jpg"),
        ("rear", "photos-retailer/zzounds-rear-1.jpg"),
    ],
    "rane-performer": [
        ("rear", "photos-official/rane-rear-89e415.jpg"),
        ("rear", "photos-retailer/zzounds-rane_4_CH_MOTORIZED_DJ_CONTROLLER_rear_886207.jpg"),
    ],
}


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def components(path):
    data = path.read_bytes()
    g = json.loads(data[20 : 20 + struct.unpack_from("<I", data, 12)[0]])
    mats = g["materials"]
    return dict(
        materials=len(mats),
        normalMaps=[m["name"] for m in mats if "normalTexture" in m],
        variableRoughness=sum(
            "metallicRoughnessTexture" in m.get("pbrMetallicRoughness", {}) for m in mats
        ),
        baseColorMaps=sum("baseColorTexture" in m.get("pbrMetallicRoughness", {}) for m in mats),
    )


def profile(path, face, width, picks):
    a = optical.load(path)
    if face == "rear":
        a = a[:, ::-1]
    mask = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY) < 135
    full = np.nonzero(mask.mean(1) > 0.95)[0]
    if not len(full):
        raise ValueError("No full casing edge")
    deck = int(full[0])
    case = mask[deck + 3 : deck + 50]
    left = np.median(case.argmax(1)) - 0.5
    right = a.shape[1] - np.median(case[:, ::-1].argmax(1)) - 0.5
    scale = (right - left) / width
    y = (deck - mask.argmax(0)) / scale
    readings = {}
    for key, (x, h) in picks.items():
        strip = y[round(left + (x - 3) * scale) : round(left + (x + 3) * scale)]
        v = float(np.median(strip))
        readings[key] = dict(
            observed=round(v, 2), model=round(float(h), 2), delta=round(float(v - h), 2)
        )
    return dict(
        face=face,
        sha256=digest(path),
        pixelsPerMm=round(float(scale), 4),
        plateRow=deck,
        samples=readings,
    )


def ocr(image):
    # A single fixed pass, identical thresholding and no expected word hints.
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = cv2.resize(gray, None, fx=8, fy=8, interpolation=cv2.INTER_CUBIC)
    _, bw = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    if bw.mean() < 127:
        bw = 255 - bw
    bw = cv2.copyMakeBorder(bw, 22, 22, 22, 22, cv2.BORDER_CONSTANT, value=255)
    text = subprocess.run(
        ["tesseract", "stdin", "stdout", "-l", "eng", "--psm", "7"],
        input=cv2.imencode(".png", bw)[1].tobytes(),
        capture_output=True,
        check=True,
    )
    return re.sub("[^A-Z]", "", text.stdout.decode().upper())


def crop(im, origin, scale, box, pitch):
    x, y, w, d = box
    nw, nh = round(w * pitch), round(d * pitch)
    # Pixel centers cover the same millimeters in every frame.
    M = np.eye(2, 3)
    M[0, 0], M[1, 1] = scale[0] / pitch, scale[1] / pitch
    M[:, 2] = origin + np.array([x - (nw - 1) / pitch / 2, y - (nh - 1) / pitch / 2]) * scale
    return cv2.warpAffine(im, M, (nw, nh), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)


def appearance(im, origin, scale, keys, pitch):
    ink = {}
    pads = []
    for name, box in keys.items():
        patch = crop(im, origin, scale, box, pitch)
        if ".pad_" in name:
            center = crop(im, origin, scale, box[:2] + [6, 5], pitch)
            saturation = cv2.cvtColor(center, cv2.COLOR_BGR2HSV)[:, :, 1]
            luminance = cv2.cvtColor(patch, cv2.COLOR_BGR2GRAY)
            edge = luminance[:, [0, -1]]
            hot = cv2.cvtColor(center, cv2.COLOR_BGR2GRAY)
            pads.append((np.median(saturation), np.median(hot) - np.median(edge)))
        else:
            expected = name.split(".")[-1].upper()
            found = ocr(patch)
            g = cv2.cvtColor(patch, cv2.COLOR_BGR2GRAY)
            ink[name] = dict(
                read=found,
                match=found == expected,
                span=int(round(float(np.ptp(np.percentile(g, [5, 95]))))),
            )
    # Four bare areas between the controls and deck boundaries.
    strips = [crop(im, origin, scale, [x, y, 6, 29], pitch) for x in (5, 778) for y in (98, 195)]
    levels = np.concatenate([cv2.cvtColor(q, cv2.COLOR_BGR2GRAY).flatten() for q in strips])
    return dict(
        pixelsPerMm=pitch,
        ocrHits=sum(x["match"] for x in ink.values()),
        ink=ink,
        plateGrayMedian=float(np.median(levels)),
        plateGrayP90Span=float(np.ptp(np.percentile(levels, [5, 95]))),
        padsMedianSaturation=float(np.median(np.array(pads)[:, 0])),
        padMedianCenterMinusSide=float(np.median(np.array(pads)[:, 1])),
    )


def luma(bgr):
    return np.asarray(bgr, dtype=float) @ np.array([0.0722, 0.7152, 0.2126])


def profile_values(levels):
    return np.percentile(levels, [5, 50, 95]).round(1).tolist()


def finish(im, origin, scale, keys, metal):
    def sample(x, y, w, d):
        return crop(im, origin, scale, [x, y, w, d], 2)

    pads = []
    for name, (x, y, w, d) in keys.items():
        if ".pad_" not in name:
            continue
        a = sample(x, y, 26, 18)
        Y, X = np.mgrid[:36, :52]
        rho = np.maximum(np.abs(X - 25.5) / 28, np.abs(Y - 17.5) / 20.5)
        center = a[rho < 0.25]
        edge = a[(rho >= 0.72) & (rho < 0.84)]
        body = a[(rho >= 0.44) & (rho < 0.55)]
        bands = [float(np.median(luma(q))) for q in (center, body, edge)]
        pads.append(
            dict(
                key=name,
                Y=np.round(bands, 1).tolist(),
                centerRgb=np.median(center, 0)[::-1].round(1).tolist(),
                edgeRgb=np.median(edge, 0)[::-1].round(1).tolist(),
            )
        )
    bands = np.array([p["Y"] for p in pads])
    jogs = []
    faders = []
    for name, (x, y) in metal.items():
        if name.endswith("pitch_fader"):
            a = luma(sample(x, y, 16, 17))
            faders.append(dict(key=name, Y=profile_values(a), rowSpan=profile_values(np.median(a, 1))))
            continue
        a = luma(sample(x, y, 216, 216))
        Y, X = np.mgrid[:432, :432] - 215.5
        angle = np.floor((np.arctan2(Y, X) + np.pi) * 18 / np.pi)
        r = np.hypot(X, Y) * 0.5

        def ring(lo, hi):
            region = (r >= lo) & (r < hi)
            med = np.array([np.median(a[region & (angle == k)]) for k in range(36)])
            highpass = a - cv2.GaussianBlur(a, (0, 0), 2)
            return dict(
                Y=profile_values(a[region]),
                sectorY=profile_values(med),
                highPassRms=round(float(np.sqrt(np.mean(highpass[region] ** 2))), 2),
            )

        jogs.append(dict(key=name, disc=ring(48, 85), outer=ring(94, 104), innerRim=ring(88, 93)))
    plate = []
    for x, y, w, d in [
        (6, 106, 7, 70),
        (777, 106, 7, 70),
        (269, 98, 9, 38),
        (774, 98, 9, 38),
        (57, 247, 15, 9),
        (563, 247, 15, 9),
    ]:
        plate.append(luma(sample(x, y, w, d)).flatten())
    return dict(
        padY=np.median(bands, 0).round(1).tolist(),
        centerToEdge=profile_values(bands[:, 0] - bands[:, 2]),
        pads=pads,
        jogs=jogs,
        faders=faders,
        plateY=profile_values(np.concatenate(plate)),
    )


def measure(dev, path, renders, raw):
    root = raw / dev / "raw"
    model = geometry.Model(path)
    twin = dev == "rane-performer"
    data = read(DATA / dev / "dossier.json")
    width, depth = data["top_panel"]["size_mm"]
    keys = {}
    envelope = {}
    metal = {}
    for part in data["top_panel"]["controls"]:
        key = part["id"]
        u, h, v = model.origins[key]
        x, y = u + width / 2, v + depth / 2
        if key.endswith((".sync", ".cue", ".acapella", ".instrumental")) and key.startswith("deck_"):
            w, d = {"sync": (22, 8), "cue": (22, 8), "acapella": (29, 7), "instrumental": (29, 7)}[
                key.split(".")[-1]
            ]
            keys[key] = [x, y, w, d]
        elif part["type"] == "performance_pad":
            keys[key] = [x, y, 23, 15]
        if part["type"] in ("knob", "encoder") and key.startswith("mixer."):
            # Front and rear shots collapse a column of knobs into one silhouette.
            nearest = min([303, 338, 374, 409, 445, 480], key=lambda n: abs(x - n))
            if abs(x - nearest) < 2:
                label = "column" + str(nearest)
                top = float(model.bounds[key][1, 1] - h)
                if top > envelope.get(label, [0, -1])[1]:
                    envelope[label] = (float(x), top)
        if key.endswith((".jog", ".platter", ".pitch_fader")):
            metal[key] = (x, y)
        if key.endswith((".jog", ".platter")):
            envelope[key] = (float(x), float(model.bounds[key][1, 1] - h))
    result = dict(
        modelSha256=model.digest,
        materials=components(path),
        profiles=[profile(root / f, a, width, envelope) for a, f in VIEWS[dev]],
    )
    ref = (
        read(HERE / "performer-validation.json")[0] if twin else read(HERE / "references.json")[dev][0]
    )
    source = root / ref["file"]
    if digest(source) != ref["sha256"]:
        raise ValueError("Top source changed")
    image = optical.load(source)
    left, top, right = ref["bounds"]
    sx = (right - left) / width
    sy = ref.get("measuredHeight", sx * depth) / depth
    result["sourceSha256"] = ref["sha256"]
    result["source"] = appearance(image, np.array([left, top]), np.array([sx, sy]), keys, 2)
    result["sourceFinish"] = finish(image, np.array([left, top]), np.array([sx, sy]), keys, metal)
    rendered = renders / (dev + ".png")
    top_image = optical.load(rendered)
    size = top_image.shape[1] / 800
    if top_image.shape[:2] != (1600, 3200):
        raise ValueError("Render at 3200 × 1600")
    center = (np.array(top_image.shape[:2][::-1]) - 1) * 0.5
    origin = center - np.array([width, depth]) * size * 0.5
    result["renderSha256"] = digest(rendered)
    result["renderFinish"] = finish(top_image, origin, np.array([size, size]), keys, metal)
    for pitch in [2, 4]:
        result["render" + str(pitch)] = appearance(
            top_image, origin, np.array([size, size]), keys, pitch
        )
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--four", type=Path, required=True)
    p.add_argument("--twin", type=Path, required=True)
    p.add_argument("--renders", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--raw", type=Path, default=Path.home() / "code/gear-builder-assets/dossiers")
    args = p.parse_args()
    report = {}
    for dev, path in zip(VIEWS, (args.four, args.twin)):
        report[dev] = measure(dev, path, args.renders, args.raw)
    dump(args.out, report)


if __name__ == "__main__":
    main()
