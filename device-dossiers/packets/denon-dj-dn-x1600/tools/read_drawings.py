"""Read the DN-X1600 drawings of the owner's manual into millimetres (private work files for packet.py).

   python read_drawings.py <raw folder>
Uses the shape reader of the measuring kit (vec.py). The outer edges are given by hand, because the unit's outline is drawn with
loose lines; the side view of page 29 stands on its rear edge, so it is turned upright here (x = depth from the rear edge, y = height).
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
    R = sys.argv[1] if len(sys.argv) > 1 else "/home/user/raw/denon-dj-dn-x1600"
    M = f"{R}/manual/om/DN-X1600_ownersmanual_english.pdf"
    W, D = 320.0, 357.0
    k = W / (383.455 - 66.869)
    read(M, 8, f"{R}/work/top8.json", (60, 118, 392, 500), lambda x, y: ((x - 66.869) * k, (y - 131.197) * k), [W, D], "top")
    k2 = W / (603.322 - 475.105)
    read(
        M,
        29,
        f"{R}/work/top29.json",
        (470, 349.5, 604.5, 503.5),
        lambda x, y: ((x - 475.105) * k2, (y - 358.926) * k2),
        [W, D],
        "top",
    )
    k3 = W / (793.449 - 436.787)
    read(
        M,
        10,
        f"{R}/work/rear10.json",
        (436, 85, 794.5, 191.5),
        lambda x, y: (W - (x - 436.787) * k3, (186.215 - y) * k3),
        [W, 88.0],
        "rear",
    )
    k4 = D / (503.251 - 358.429)
    read(
        M,
        29,
        f"{R}/work/side29.json",
        (652.5, 349.5, 700.5, 505.5),
        lambda x, y: ((y - 358.429) * k4, (698.77 - x) * k4),
        [D, 88.0],
        "right",
    )
    k5 = W / (478.066 - 360.297)
    read(
        M,
        6,
        f"{R}/work/front6.json",
        (359, 106, 480, 152),
        lambda x, y: ((x - 360.297) * k5, (148.409 - y) * k5),
        [W, 88.0],
        "front",
    )
    print("mm per pt", k, k2, k3, k4, k5)
