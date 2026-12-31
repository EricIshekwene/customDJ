"""circles.py: full circles among the filled outlines; a pen ring has an outer and an inner circle in one path -> middle diameter"""

import sys, json, numpy as np, collections

sys.path.insert(0, "/home/user/packets/akai-fire/tools/helpers")
from mmlist import ALL

P = collections.defaultdict(list)
for r in ALL:
    b = r["box"]
    w, h = b[2] - b[0], b[3] - b[1]
    if r["kind"] in ("area", "bent") and w > 0.5 and abs(w - h) < 0.06 * max(w, h) + 0.03 and set(r["kinds"]) <= set("c"):
        P[r["path"]].append((w, h, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2))
rows = []
for k, q in P.items():
    if len(q) == 2:
        a, b = q
        rows.append(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, a[2], a[3], k, "ring"))
    else:
        for a in q:
            rows.append((*a, k, "one" if len(q) == 1 else "%d" % len(q)))
for r in sorted(rows, key=lambda r: (round(r[2] / 2), round(r[3] / 2), -r[0])):
    print("dia %.3f x %.3f  c %.3f, %.3f  path %s %s" % r)
