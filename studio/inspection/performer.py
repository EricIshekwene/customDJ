"""Fit the V3-only panel calibration. V2 remains an immutable input."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent / "model"


def read(path):
    return json.loads(path.read_text())


def inspect_offsets(path):
    report = read(path)
    survey = read(MODEL / "measurements.json")
    if report["id"] != "rane-performer" or report["mapped"] != 191:
        raise ValueError("A complete baseline inspection is required")
    sources = [report["views"][0], report["alternate"]]
    labels = [report["landmarks"][view["name"]]["test"] for view in sources]
    eligible = set(labels[0]) & set(labels[1])
    keys = sorted(
        (
            k
            for k in eligible
            if k.startswith("deck_left.") and k.replace("deck_left.", "deck_right.") in eligible
        ),
        key=lambda k: (survey[k]["y"], survey[k]["x"], k),
    )
    if len(keys) != 36:
        raise ValueError("Expected all 36 paired deck buttons and pads in both views")
    # One parameter for both complete key banks. Preserve within-bank pitch.
    # Difference between homologous keys cancels a common lateral crop offset.
    reserved = keys[::3]
    training = [k for k in keys if k not in reserved]
    shifts = []
    for v, d in zip(sources, labels):
        per_key = [
            (d[k.replace("deck_left.", "deck_right.")]["dxPx"] - d[k]["dxPx"]) / (2 * v["pixelsPerMm"])
            for k in training
        ]
        if np.quantile(per_key, 0.1) <= 0:
            raise ValueError("Too few consistent outward observations")
        shifts.append(round(float(np.median(per_key)), 5))
    if abs(shifts[0] - shifts[1]) > 0.2 or max(shifts) > 0.8:
        raise ValueError("Deck spacing not established across both sources")
    dx = round(float(np.mean(shifts)), 3)
    offsets = {}
    for k in keys:
        offsets[k] = dict(dx=-dx, dy=0)
        offsets[k.replace("deck_left.", "deck_right.")] = dict(dx=dx, dy=0)
    audit = {
        s: dict(
            train=[k.replace("deck_left", s) for k in training],
            reserved=[k.replace("deck_left", s) for k in reserved],
        )
        for s in ("deck_left", "deck_right")
    }
    return dict(
        schema=1,
        baseline=report["modelSha256"],
        survey=hashlib.sha256((MODEL / "measurements.json").read_bytes()).hexdigest(),
        sources=[v["referenceSha256"] for v in sources],
        medianOutwardMm=shifts,
        appliedMm=dx,
        panels=audit,
        offsets=offsets,
    )


def apply(survey, correction):
    if correction["survey"] != hashlib.sha256((MODEL / "measurements.json").read_bytes()).hexdigest():
        raise ValueError("V2 measurements changed")
    shifted = {k: q.copy() for k, q in survey.items()}
    for k, delta in correction["offsets"].items():
        for a in ("x", "y"):
            shifted[k][a] = round(survey[k][a] + delta["d" + a], 3)
    return shifted


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("inspection", type=Path)
    p.add_argument("out", type=Path)
    a = p.parse_args()
    result = inspect_offsets(a.inspection)
    a.out.write_text(json.dumps(result, indent=2) + "\n")
    print("Measured shifts", len(result["offsets"]))
