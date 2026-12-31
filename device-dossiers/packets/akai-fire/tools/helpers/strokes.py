"""strokes.py <pdf> <page> <clip x0,y0,x1,y1> <out.json>   the drawing's lines were turned into thin filled shapes; this gives back their middle lines (pt)
Every filled sub-path is a stroke outline. Straight ones: the two short ends are found, the middle line runs between their middles.
Bent ones: the outline is cut at its two ends, both sides are resampled to the same number of points and averaged."""

import sys, json, math
import numpy as np, pymupdf

sys.path.insert(0, "/home/user/measure-kit")
from vec import subpaths

pdf, page, clip, out = sys.argv[1], int(sys.argv[2]), [float(v) for v in sys.argv[3].split(",")], sys.argv[4]
W = float(sys.argv[5]) if len(sys.argv) > 5 else 0.255  # width of the pen in pt


def resample(P, n):
    P = np.asarray(P, float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    if d[-1] == 0:
        return np.repeat(P[:1], n, 0)
    t = np.linspace(0, d[-1], n)
    return np.c_[np.interp(t, d, P[:, 0]), np.interp(t, d, P[:, 1])]


def middle(P):
    """outline of a pen stroke -> its middle line; None when it is no pen stroke"""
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
    # the two ends: the pair of outline places that halves the outline most evenly and lies farthest apart along it
    Q = resample(np.r_[P, P[:1]], 400)[:-1]
    n = len(Q)
    best = None
    half = n // 2
    for i in range(half):
        for dj in range(-6, 7):
            j = (i + half + dj) % n
            a = Q[i : j + 1] if j > i else np.r_[Q[i:], Q[: j + 1]]
            b = Q[j:] if j > i else Q[j : i + 1]
            if j > i:
                b = np.r_[Q[j:], Q[: i + 1]]
            if len(a) < 3 or len(b) < 3:
                continue
            A, B = resample(a, 24), resample(b[::-1], 24)
            g = np.hypot(*(A - B).T)[3:-3]
            s = abs(g - W).mean()
            if best is None or s < best[0]:
                best = (s, A, B)
    s, A, B = best
    return ((A + B) / 2, s)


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
        if min(w, h) < W * 1.2 and max(w, h) > W * 1.2:  # straight, upright or level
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
import collections

print(len(R), collections.Counter(r["kind"] for r in R))
