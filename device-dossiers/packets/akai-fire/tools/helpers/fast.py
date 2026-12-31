"""strokes.py made fast: the middle lines of the pen outlines, all candidates of one outline tried at once with numpy
fast.py <pdf> <page> <clip x0,y0,x1,y1> <out.json> [pen]"""

import sys, json, collections
import numpy as np, pymupdf

sys.path.insert(0, "/home/user/measure-kit")
from vec import subpaths

pdf, page, clip, out = sys.argv[1], int(sys.argv[2]), [float(v) for v in sys.argv[3].split(",")], sys.argv[4]
W = float(sys.argv[5]) if len(sys.argv) > 5 else 0.255


def resample(P, n):
    P = np.asarray(P, float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    t = np.linspace(0, d[-1], n)
    return np.c_[np.interp(t, d, P[:, 0]), np.interp(t, d, P[:, 1])]


def middle(P, N=240, M=25):
    P = np.asarray(P, float)
    if np.hypot(*(P[0] - P[-1])) < 1e-3:
        P = P[:-1]
    if len(P) < 4:
        return None
    x, y = P[:, 0], P[:, 1]
    area = abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))) / 2
    per = np.hypot(*(np.roll(P, -1, 0) - P).T).sum()
    L = per / 2 - W
    if L <= 0.02 or not 0.55 * W < area / L < 1.6 * W:
        return None
    Q = resample(np.r_[P, P[:1]], N + 1)[:-1]
    half = N // 2
    best = None
    i = np.arange(N)
    for dj in range(-8, 9):
        la, lb = half + dj, half - dj  # length of the two sides in steps
        t = np.linspace(0, 1, M)
        ia = (i[:, None] + t[None] * la) % N
        ib = (i[:, None] - t[None] * lb) % N

        def at(u):
            lo = np.floor(u).astype(int)
            f = (u - lo)[..., None]
            return Q[lo % N] * (1 - f) + Q[(lo + 1) % N] * f

        A, B = at(ia), at(ib)
        g = np.hypot(*np.moveaxis(A - B, -1, 0))[:, 3:-3]
        s = np.abs(g - W).mean(1)
        k = int(s.argmin())
        if best is None or s[k] < best[0]:
            best = (float(s[k]), A[k], B[k])
    s, A, B = best
    return (A + B) / 2, s


d = pymupdf.open(pdf)[page - 1]
R = []
for k, dr in enumerate(d.get_drawings()):
    r = dr["rect"]
    if r.x1 < clip[0] or r.x0 > clip[2] or r.y1 < clip[1] or r.y0 > clip[3]:
        continue
    f = dr.get("fill")
    f = "#%02x%02x%02x" % tuple(round(v * 255) for v in f) if f else None
    for P, kinds in subpaths(dr):
        P = np.array(P)
        lo, hi = P.min(0), P.max(0)
        if lo[0] < clip[0] or lo[1] < clip[1] or hi[0] > clip[2] or hi[1] > clip[3]:
            continue
        rec = dict(path=k, fill=f, box=[*map(float, lo), *map(float, hi)], kinds=kinds)
        w, h = hi - lo
        if min(w, h) < W * 1.2 and max(w, h) > W * 1.2:
            c = (lo + hi) / 2
            rec.update(
                kind="h" if w > h else "v",
                at=float(c[1] if w > h else c[0]),
                a=float(lo[0] if w > h else lo[1]),
                b=float(hi[0] if w > h else hi[1]),
            )
        else:
            m = middle(P)
            if m:
                rec.update(kind="bent", mid=np.round(m[0], 4).tolist(), miss=round(float(m[1]), 4))
            else:
                rec.update(kind="area", pts=np.round(P, 4).tolist())
        R.append(rec)
json.dump(R, open(out, "w"))
print(len(R), collections.Counter(r["kind"] for r in R))
