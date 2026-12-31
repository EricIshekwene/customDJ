"""Draw a packet over a solved picture at any zoom, or try several heights side by side.

  zoom.py <packet folder> <picture> <cam.json> <out.jpg> --at x_mm,y_mm --span mm [--sweep part=1.0,1.5,2.0,2.5]

Yellow = the outline where the piece meets the panel, magenta = its top outline at the packet's height. With --sweep the same spot
is drawn once per height: pick the one where magenta lies on the real top edge. That reads a height to about 0.2 to 0.4 mm."""

import sys, json, math
import numpy as np, cv2

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from camera import read, heights
from slope import Top


def opt(a, k, d=None):
    return a[a.index(k) + 1] if k in a else d


def main():
    a = sys.argv[1:]
    if len(a) < 6:
        raise SystemExit(__doc__)
    d = json.load(open(a[0] + "/dossier.json"))
    c = json.load(open(a[2]))
    im = read(a[1])
    W, D = d["top_panel"]["size_mm"]
    H, L = heights(d)
    top = Top.of(d)
    s = im.shape[1] / c["frame"][0]
    R = np.array(c["rotation"])
    C = np.array(c["camera_position_mm"])
    f = c["focal_px"] * s
    cx, cy = [v * s for v in c["centre_px"]]

    def px(P):
        B = np.array([[p[0] - W / 2, D / 2 - p[1], p[2]] for p in P], float)
        q = (B - C) @ R.T
        return np.c_[f * q[:, 0] / q[:, 2] + cx, f * q[:, 1] / q[:, 2] + cy]

    x, y = map(float, opt(a, "--at").split(","))
    r = float(opt(a, "--span", 60)) / 2
    part, _, vs = opt(a, "--sweep", "").partition("=")
    vs = [float(v) for v in vs.split(",")] if vs else [None]
    q = px([top.up(x, y, z, u, v) for u in (-r, r) for v in (-r, r) for z in (0, max([v for v in vs if v] + [0]))])
    lo, hi = np.maximum(q.min(0), 0), np.minimum(q.max(0), im.shape[1::-1])
    cols = min(len(vs), 3)
    z = max(0.5, (1500 / cols) / (hi - lo).max())
    lo = np.floor(lo)
    tiles = []
    for v in vs:
        o = cv2.resize(im[int(lo[1]) : int(hi[1]), int(lo[0]) : int(hi[0])], None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC)

        def ln(P, col):
            cv2.polylines(o, [np.round((px(P) - lo) * z * 16).astype(np.int32)], True, col, 1, cv2.LINE_AA, 4)

        for i, p, u, w_, w, e, rnd, h, full in L:
            h = v if v is not None and p == part else h
            ring = lambda rr, up: [top.up(u, w_, up, rr * math.cos(t), rr * math.sin(t)) for t in np.linspace(0, 6.2832, 73)]
            bx = lambda up: [top.up(u, w_, up, i_, j_) for i_, j_ in ((-w, -e), (w, -e), (w, e), (-w, e))]
            ln(ring(full, 0.0) if rnd else bx(0.0), (0, 230, 255))
            ln(ring(w, h) if rnd else bx(h), (255, 0, 255))
        if v is not None:
            cv2.rectangle(o, (0, 0), (150, 26), (255, 255, 255), -1)
            cv2.putText(o, f"h = {v:g}", (6, 19), 0, 0.6, (0, 0, 0), 1, cv2.LINE_AA)
        tiles.append(cv2.copyMakeBorder(o, 0, 6, 0, 6, cv2.BORDER_CONSTANT, value=(255, 255, 255)))
    tiles += [np.full_like(tiles[0], 255)] * (-len(tiles) % cols)
    g = np.vstack([np.hstack(tiles[i : i + cols]) for i in range(0, len(tiles), cols)])
    cv2.imwrite(a[3], g, [1, 90])
    print(a[3], g.shape[1], "x", g.shape[0], f"{z:.1f}x")


if __name__ == "__main__":
    main()
