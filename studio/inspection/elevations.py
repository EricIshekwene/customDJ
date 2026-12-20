"""Verify the measured elevation lines in local maker PDFs, independently of camera fits."""

import argparse
import hashlib
from pathlib import Path

import numpy as np

import geometry
from grade import DATA, HERE, dump, read


def endpoints(page):
    pts = []
    for path in page.get_drawings():
        for kind, *args in path["items"]:
            if kind in ("l", "c"):
                pts.extend([args[0], args[-1]])
            elif kind == "re":
                r = args[0]
                pts.extend([r.tl, r.tr, r.bl, r.br])
    return np.asarray(pts, dtype=float)


def lines_for(raw, dev, drawing):
    import pymupdf

    data = read(DATA / dev / "dossier.json")
    file = data["body"]["measured"]["top_face_above_desk_mm"]["src"].split("#")[0]
    path = raw / dev / file
    if hashlib.sha256(path.read_bytes()).hexdigest() != drawing["sha256"]:
        raise ValueError(f"Drawing changed for {dev}")
    with pymupdf.open(path) as source:
        return endpoints(source[drawing["page"] - 1])


def nearest(points, axis, expect):
    candidates = points[:, axis]
    selected = float(candidates[np.abs(candidates - expect).argmin()])
    if abs(selected - expect) > 0.01:
        raise ValueError(f"Drawing coordinate {expect} missing")
    return selected


def dial(points, drawing):
    schema = drawing["profilePt"]
    # Clip each elevation to its own case. For the dial, also use the
    # actual horizontal span of the knurling as a search window.
    edge = points[
        (points[:, 0] >= schema["left"] - 1)
        & (points[:, 0] <= schema["right"] + 1)
        & (points[:, 1] >= schema["face"] - 1)
        & (points[:, 1] <= schema["plate"] + 25)
    ]
    x0, x1 = drawing["gripPt"]
    face = edge[
        (edge[:, 0] >= x0 - 1) & (edge[:, 0] <= x1 + 1) & (edge[:, 1] <= schema["shoulder"] + 1)
    ]
    left, right = [nearest(edge, 0, schema[k]) for k in ("left", "right")]
    z0 = nearest(edge, 1, schema["plate"])
    top = nearest(face, 1, schema["face"])
    shoulder = nearest(face, 1, schema["shoulder"])
    xl, xr = [nearest(face, 0, x) for x in (x0, x1)]
    k = drawing["bodyWidthMm"] / (right - left)
    return dict(
        faceHeightMm=round((z0 - top) * k, 3),
        shoulderHeightMm=round((z0 - shoulder) * k, 3),
        centerXMm=round((right - (xl + xr) / 2) * k, 3),
    )


def az_planes(points):
    # The dimensions addendum is 1:1. Its front and side elevations are independent.
    front = points[
        (points[:, 0] >= 718) & (points[:, 0] <= 1440) & (points[:, 1] >= 2742) & (points[:, 1] <= 2759)
    ]
    side = points[
        (points[:, 0] >= 386) & (points[:, 0] <= 399) & (points[:, 1] >= 2030) & (points[:, 1] <= 2277)
    ]
    scale = 25.4 / 72
    plate = nearest(points, 1, 2756.97)
    left = nearest(points, 0, 389.48)
    return dict(
        front={
            k: round((plate - nearest(front, 1, h)) * scale, 3)
            for k, h in [("pad", 2751.34), ("button", 2752.72), ("lip", 2751.30)]
        },
        side={
            k: round((nearest(side, 0, h) - left) * scale, 3)
            for k, h in [("pad", 395.12), ("button", 393.73)]
        },
    )


def inspect(raw, models):
    out = {}
    for dev, guide in read(HERE / "turntable-measures.json")["instruments"].items():
        d = guide["rearDrawing"]
        m = geometry.Model(models / (dev + ".glb"))
        observed = dial(lines_for(raw, dev, d), d)
        key = "tonearm.anti_skate" if dev == "audio-technica-at-lp140xp" else "tonearm.anti_skating"
        item = out[dev] = dict(
            sourceSha256=d["sha256"],
            modelSha256=m.digest,
            page=d["page"],
            drawing=observed,
            mesh=dict(
                faceHeightMm=round(float(m.bounds[key][1, 1]), 3),
                centerXMm=round(float(m.origins[key][0] + d["bodyWidthMm"] / 2), 3),
            ),
        )
        if abs(observed["faceHeightMm"] - item["mesh"]["faceHeightMm"]) > 0.15:
            raise ValueError(f"{dev} cap height inconsistent with drawing")
        if "speedCaps" in guide:
            ref = guide["speedCaps"]
            sources = [
                k for k in read(HERE / "references.json")[dev] if k["name"] in ("Top", "Alternate")
            ]
            if [
                hashlib.sha256((raw / dev / "raw" / k["file"]).read_bytes()).hexdigest()
                for k in sources
            ] != ref["sources"]:
                raise ValueError(f"Speed cap source changed for {dev}")
            bounds = np.array(ref["faceBoundsMm"]).reshape(2, 2, 2)
            centers = bounds.mean(axis=2) + ref["heightCorrectionMm"]
            item["speedCaps"] = dict(
                sourceCentersMm=centers.round(3).tolist(),
                physicalUncertaintyMm=ref["mmUncertainty"],
                sourceWidthsMm=np.ptp(bounds, axis=2).round(3).tolist(),
                meshCentersMm=[
                    round(float(m.origins[k][0] + d["bodyWidthMm"] / 2), 3)
                    for k in ("deck.speed_33", "deck.speed_45")
                ],
            )
            if abs(centers - item["speedCaps"]["meshCentersMm"]).max() > ref["mmUncertainty"]:
                raise ValueError(f"{dev} speed cap displacement")
    dev = "xdj-az"
    m = geometry.Model(models / (dev + ".glb"))
    d = dict(page=1, sha256="5a4fc39cb47fca0e422222c1978fd16ce524a7c2719708fa88f3209bc62d24ac")
    observed = az_planes(lines_for(raw, dev, d))
    heights = dict(pad=[], button=[], lip=[])
    for side in ("left", "right"):
        for num in range(1, 9):
            label = f"deck_{side}.pad{num}"
            heights["pad"].append(float(m.bounds[label][1, 1]))
        for key in ("cue", "play"):
            names = m.children[f"deck_{side}.{key}"]
            for role, tag in [("button", "Spun metal cap"), ("lip", "Illuminated ring")]:
                label = next(n for n in names if n.startswith(tag))
                heights[role].append(float(m.bounds[label][1, 1]))
    for elevation in observed.values():
        if any(np.max(np.abs(np.array(heights[k]) - height)) > 0.05 for k, height in elevation.items()):
            raise ValueError("AZ cap, lip or pad inconsistent with drawing")
    out[dev] = dict(
        sourceSha256=d["sha256"],
        modelSha256=m.digest,
        page=1,
        drawing=observed,
        meshHeightsMm={k: np.round(v, 3).tolist() for k, v in heights.items()},
    )
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--raw", type=Path, default=Path.home() / "code/gear-builder-assets/dossiers")
    p.add_argument("--models", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    dump(args.out, inspect(args.raw, args.models))
