"""Read the DN-X1700 drawings of the owner's manual into millimetres (private work files for packet.py).

   python read_drawings.py <raw folder>
Uses the shape reader of the measuring kit (vec.py). The outer edges are given by hand, because the unit's outline is drawn with
loose lines; the side view of page 23 stands on its rear edge, so it is turned upright here (x = depth from the rear edge, y = height).
"""

import json, math, os, sys, collections

sys.path.insert(0, os.environ.get("MEASURE_KIT", "/home/user/measure-kit"))
import numpy as np, pymupdf
import vec

HEX = lambda c: None if c is None else "#%02x%02x%02x" % tuple(round(255 * v) for v in (c if len(c) == 3 else [c[0]] * 3))


def read(pdf, page, out, clip, to_mm, body_mm, face, skip_dash=True, min_width=None):
    """to_mm(px, py) -> (x, y) in mm"""
    pg = pymupdf.open(pdf)[page - 1]
    F, n = [], 0
    for di, d in enumerate(pg.get_drawings()):
        r = d["rect"]
        if r.x0 < clip[0] - 0.5 or r.y0 < clip[1] - 0.5 or r.x1 > clip[2] + 0.5 or r.y1 > clip[3] + 0.5:
            continue
        if skip_dash and d.get("dashes") not in (None, "[] 0"):
            continue
        for P, kinds in vec.subpaths(d):
            Q = [to_mm(*p) for p in P]
            kind, closed, info = vec.classify(Q, kinds)
            Q = np.array(Q)
            lo, hi = Q.min(0), Q.max(0)
            f = dict(
                id=f"F{n}",
                kind=kind,
                x=round(float(lo[0] + hi[0]) / 2, 3),
                y=round(float(lo[1] + hi[1]) / 2, 3),
                w=round(float(hi[0] - lo[0]), 3),
                h=round(float(hi[1] - lo[1]), 3),
                x0=round(float(lo[0]), 3),
                x1=round(float(hi[0]), 3),
                y0=round(float(lo[1]), 3),
                y1=round(float(hi[1]), 3),
                closed=bool(closed),
                fill=HEX(d.get("fill")),
                stroke=HEX(d.get("color")),
                pen=round(d.get("width") or 0, 3),
                path=di,
            )
            if kind in ("circle", "ellipse"):
                f["dia"] = round((f["w"] + f["h"]) / 2, 3)
            if "r" in info:
                f["corner_r"] = round(float(info["r"]), 2)
            step = 1 if len(Q) <= 240 else max(1, len(Q) // 240)
            f["pts"] = [[round(float(a), 3), round(float(b), 3)] for a, b in Q[::step]]
            F.append(f)
            n += 1
    json.dump(
        dict(pdf=os.path.basename(pdf), page=page, clip=clip, face=face, body_mm=body_mm, features=F, text=[]), open(out, "w")
    )
    print(out, len(F), "shapes", dict(collections.Counter(f["kind"] for f in F)))


if __name__ == "__main__":
    R = sys.argv[1] if len(sys.argv) > 1 else "/home/user/raw/denon-dj-dn-x1700"
    M = f"{R}/manual/DN-X1700_ownersmanual_english.pdf"
    W, D = 320.0, 357.0
    k = W / (383.686 - 66.593)
    read(M, 7, f"{R}/work/top7.json", (48, 126, 402, 523), lambda x, y: ((x - 66.593) * k, (y - 152.675) * k), [W, D], "top")
    k2 = W / (612.675 - 484.058)
    read(
        M,
        23,
        f"{R}/work/top23.json",
        (482, 359.5, 613.5, 513.5),
        lambda x, y: ((x - 484.058) * k2, (y - 368.907) * k2),
        [W, D],
        "top",
    )
    k3 = W / (405.104 - 48.473)
    read(
        M,
        9,
        f"{R}/work/rear9.json",
        (48, 87, 406, 190),
        lambda x, y: (W - (x - 48.473) * k3, (186.476 - y) * k3),
        [W, 88.0],
        "rear",
    )
    k4 = D / (513.392 - 368.570)
    read(
        M,
        23,
        f"{R}/work/side23.json",
        (662.5, 359.5, 709.5, 514.5),
        lambda x, y: ((y - 368.570) * k4, (707.808 - x) * k4),
        [D, 88.0],
        "right",
    )
    k5 = W / (737.642 - 619.873)
    read(
        M,
        5,
        f"{R}/work/front5.json",
        (619, 153, 738.5, 196.5),
        lambda x, y: ((x - 619.873) * k5, (194.183 - y) * k5),
        [W, 88.0],
        "front",
    )
    read(M, 5, f"{R}/work/top5.json", (619, 232, 738.5, 368.5), lambda x, y: ((x - 620.0) * k5, (y - 237.7) * k5), [W, D], "top")
    print("mm per pt", k, k2, k3, k4, k5)
