"""match.py: finds the words, dots and lines of a loose line drawing on a straight picture that was laid flat with pic.py straight.
match(flat png, [{"id", "polys": [[[x, y], ...], ...]}], search mm, scales) -> {id: (dx, dy, scale, score, box)}; normalised correlation of the filled shapes, either polarity.
"""

import json, cv2, numpy as np


def match(flat, objs, search=2.6, scales=(0.98, 1.0, 1.02, 1.04, 1.06), margin=0.8, soft=None):
    im = cv2.imread(flat).astype(np.float32).max(2)
    d = json.load(open(flat + ".json"))
    k, pad = d["px_per_mm"], d["pad_mm"]
    sig = soft or max(0.6, 0.45 * k / d["source_px_per_mm"])
    out = {}
    for o in objs:
        P = [np.array(p, float) for p in o["polys"]]
        A = np.vstack(P)
        lo, hi = A.min(0), A.max(0)
        c = (lo + hi) / 2
        best = None
        for s in scales:
            a, b = c + (lo - c) * s - margin, c + (hi - c) * s + margin
            n = np.ceil((b - a) * k).astype(int)
            t = np.zeros((n[1], n[0]), np.float32)
            cv2.fillPoly(t, [np.round(((c + (p - c) * s) - a) * k * 16).astype(np.int32) for p in P], 1.0, cv2.LINE_AA, 4)
            t = cv2.GaussianBlur(t, (0, 0), sig)
            p0 = np.round((a + pad - search) * k).astype(int)
            p1 = p0 + n + int(2 * search * k)
            w = im[max(0, p0[1]) : p1[1], max(0, p0[0]) : p1[0]]
            if w.shape[0] <= t.shape[0] or w.shape[1] <= t.shape[1]:
                continue
            r = cv2.matchTemplate(w, t, cv2.TM_CCOEFF_NORMED)
            r = np.abs(r)
            yy, xx = np.mgrid[: r.shape[0], : r.shape[1]]
            m = search * k
            q = r * np.exp(-0.5 * (np.hypot(xx - m, yy - m) / (1.3 * m)) ** 2)
            j, i = np.unravel_index(q.argmax(), q.shape)
            if best is None or q[j, i] > best[0]:
                f = [0.0, 0.0]
                if 0 < i < r.shape[1] - 1 and 0 < j < r.shape[0] - 1:
                    for n_, (u, v) in enumerate((((j, i - 1), (j, i + 1)), ((j - 1, i), (j + 1, i)))):
                        g = r[u] - 2 * r[j, i] + r[v]
                        f[n_] = 0.5 * (r[u] - r[v]) / g if g else 0
                off = (np.array([max(0, p0[0]) + i + f[0], max(0, p0[1]) + j + f[1]]) / k - pad) - a
                best = (q[j, i], off, s, r[j, i])
        if best:
            _, off, s, v = best
            a, b = c + (lo - c) * s + off, c + (hi - c) * s + off
            out[o["id"]] = dict(
                dx=round(float(off[0]), 3),
                dy=round(float(off[1]), 3),
                s=s,
                score=round(float(v), 3),
                x=round(float(c[0] + off[0]), 3),
                y=round(float(c[1] + off[1]), 3),
                box=[round(float(q), 2) for q in (*a, *b)],
            )
    return out
