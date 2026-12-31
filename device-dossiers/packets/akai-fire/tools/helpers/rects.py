"""rects.py: every closed rounded rectangle among the middle lines (two upright + two level lines whose ends leave equal corners) and every circle"""

import sys, json, numpy as np, collections

sys.path.insert(0, "/home/user/packets/akai-fire/tools/helpers")
from mmlist import ALL

V = [r for r in ALL if r["kind"] == "v" and r["b"] - r["a"] > 0.8]
Hh = [r for r in ALL if r["kind"] == "h" and r["b"] - r["a"] > 0.8]
ka = lambda r: (round(r["a"], 2), round(r["b"], 2))
out = []
vb = collections.defaultdict(list)
for v in V:
    vb[round(v["a"], 1)].append(v)


def near(v):
    q = round(v["a"], 1)
    return [
        w
        for d in (-0.1, 0, 0.1)
        for w in vb.get(round(q + d, 1), [])
        if abs(w["a"] - v["a"]) < 0.04 and abs(w["b"] - v["b"]) < 0.04 and w["at"] > v["at"] + 0.8
    ]


for v in V:
    for w in near(v):
        for h in Hh:
            r = h["a"] - v["at"]
            if not -0.05 < r < 12 or abs((w["at"] - h["b"]) - r) > 0.06:
                continue
            if abs((v["a"] - h["at"]) - r) > 0.08:
                continue
            for g in Hh:
                if abs(g["a"] - h["a"]) < 0.05 and abs(g["b"] - h["b"]) < 0.05 and abs((g["at"] - v["b"]) - r) < 0.08:
                    out.append((round(v["at"], 3), round(h["at"], 3), round(w["at"], 3), round(g["at"], 3), round(r, 3)))
out = sorted(set(out), key=lambda q: (round(q[1] / 3), q[0]))
seen = []
for q in out:
    if any(max(abs(a - b) for a, b in zip(q, s)) < 0.03 for s in seen):
        continue
    seen.append(q)
json.dump(seen, open("/home/user/raw/akai-fire/work/rects.json", "w"))
print(len(seen))
for q in seen:
    print(
        "x %.3f..%.3f y %.3f..%.3f  w %.3f h %.3f r %.3f  c %.3f,%.3f"
        % (q[0], q[2], q[1], q[3], q[2] - q[0], q[3] - q[1], q[4], (q[0] + q[2]) / 2, (q[1] + q[3]) / 2)
    )
