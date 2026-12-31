"""the rear drawing holds true pen strokes: list its lines in pt (no pen width)"""

import json, sys, collections
import numpy as np, pymupdf

sys.path.insert(0, "/home/user/measure-kit")
from vec import subpaths

d = pymupdf.open("/home/user/raw/akai-fire/manual/Fire-UserGuide-v1.0.pdf")[4]
R = []
for k, q in enumerate(d.get_drawings()):
    r = q["rect"]
    if r.y0 < 288 or r.y1 > 335 or r.x0 < 36 or r.x1 > 363:
        continue
    c = q.get("color") or q.get("fill")
    for P, kinds in subpaths(q):
        R.append(
            dict(
                path=k,
                type=q["type"],
                grey=round(c[0], 2) if c else None,
                kinds=kinds,
                pts=[[round(float(a), 4), round(float(b), 4)] for a, b in P],
            )
        )
json.dump(R, open("/home/user/raw/akai-fire/work/rear-raw.json", "w"))
print(len(R))
S = [r for r in R if r["type"] == "s"]


def straight(r):
    P = np.array(r["pts"])
    return P[0], P[-1], np.ptp(P[:, 0]), np.ptp(P[:, 1])


print("body outline candidates (bent or slanted, long)")
for r in S:
    a, b, w, h = straight(r)
    if (w > 100) or (h > 10):
        print(r["kinds"][:12], "from", a, "to", b, "w", round(w, 3), "h", round(h, 3), "n", len(r["pts"]))
