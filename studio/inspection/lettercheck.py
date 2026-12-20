"""Compare embedded GLB cap artwork with measured regions of the private top references."""

import argparse
import hashlib
import json
from pathlib import Path

import cv2
import numpy as np

from clearance import Export

HERE = Path(__file__).resolve().parent


def spans(mask, scale):
    y, x = np.where(mask)
    if not len(y):
        raise ValueError("blank cap art")
    return np.round(np.array([np.ptp(x) + 1, np.ptp(y) + 1]) * scale, 3)


def references(raw, spec):
    path = raw / spec["file"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != spec["sha256"]:
        raise ValueError("reference digest mismatch")
    im = cv2.imread(str(path))
    result = {}
    for label, (x, y, w, h, channel) in spec["labels"].items():
        pixels = im[y : y + h, x : x + w]
        bright = pixels.max(axis=2)
        # Light or reverse ink, or the dominant chromatic channel.
        mask = {
            "L": bright > 147,
            "W": bright > 169,
            "B": pixels[:, :, 0] > 125,
            "D": bright < 115,
            "R": pixels[:, :, 2] > 160,
            "O": pixels[:, :, 2] > 128,
        }[channel]
        result[label] = spans(mask, spec["bodyMm"] / spec["bodyPx"])
    return result


def texture(im, label, mm):
    h, w = im.shape[:2]
    signal = np.abs(im.astype(float) - im[0, 0]).max(axis=2)
    mask = signal > signal.max() * 0.5
    # Inset reverse legends have paint on all four sides. Measure the
    # unpainted letter inside it, avoiding the rounded corners of the frame.
    if label in ("SHIFT", "SLIP") and mask.mean() > 0.11:
        y, x = np.where(mask)
        mask = ~mask
        mask[: y.min() + 3] = False
        mask[y.max() - 3 :] = False
        mask[:, : x.min() + 3] = False
        mask[:, x.max() - 3 :] = False
    return spans(mask, np.array(mm) / [w, h])


def read_caps(path, labels):
    obj = Export(path)
    found = {}
    # Material names retain the complete key. Escaped line breaks can
    # push the shorter image name past its 56 character export limit.
    for material in obj.g["materials"]:
        key = material.get("name", "")
        if not key.startswith("Cap • "):
            continue
        size, _, _, text = key[6:].split(" ", 3)
        index = material["pbrMetallicRoughness"]["baseColorTexture"]["index"]
        image = obj.g["images"][obj.g["textures"][index]["source"]]
        label = " ".join(text.replace("_NL_", " ").replace("_CR_", " ").split())
        if label not in labels:
            continue
        if label in found:
            raise ValueError("ambiguous label " + label)
        mm = [float(z) for z in size.split("x")]
        view = obj.g["bufferViews"][image["bufferView"]]
        start = obj.start + view.get("byteOffset", 0)
        im = cv2.imdecode(
            np.frombuffer(obj.data, np.uint8, view["byteLength"], start), cv2.IMREAD_COLOR
        )
        found[label] = texture(im, label, mm)
    if found.keys() != labels.keys():
        raise ValueError(f"{path.stem}: missing labels {labels.keys() - found.keys()}")
    return obj.model.digest, found


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--raw", type=Path, default=Path.home() / "code/gear-builder-assets/dossiers")
    p.add_argument("--models", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    output = {}
    errors = []
    args = p.parse_args()
    for dev, source in json.loads((HERE / "letter-art.json").read_text()).items():
        expected = references(args.raw / dev / "raw", source)
        digest, found = read_caps(args.models / f"{dev}.glb", expected)
        data = {}
        for key, measured in expected.items():
            data[key] = dict(referenceMm=measured.tolist(), artworkMm=found[key].tolist())
            errors.append(np.abs(found[key] - measured))
        output[dev] = dict(sha256=digest, labels=data)
    result = dict(
        count=len(errors),
        meanAbsMm=np.mean(errors, axis=0).round(3).tolist(),
        maxAbsMm=np.max(errors, axis=0).round(3).tolist(),
    )
    print(result)
    args.out.write_text(
        json.dumps(dict(summary=result, devices=output), allow_nan=False, indent=2) + "\n"
    )


if __name__ == "__main__":
    main()
