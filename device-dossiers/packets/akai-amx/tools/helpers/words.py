import json

d = json.load(open("/home/user/raw/akai-amx/work/top.json"))
L = [q for q in d["features"] if q.get("fill") and q["fill"].lower() not in ("#ffffff",) and int(q["id"][1:]) < 8600]
from collections import Counter

print(Counter(q["fill"] for q in L), len(L), d.keys())
# cluster by gap
G = []
for q in L:
    b = [q["x0"], q["y0"], q["x1"], q["y1"]]
    ids = [q["id"]]
    ch = True
    while ch:
        ch = False
        for g in G:
            if g[0][0] - 1.1 < b[2] and g[0][2] + 1.1 > b[0] and g[0][1] - 0.25 < b[3] and g[0][3] + 0.25 > b[1]:
                b = [min(b[0], g[0][0]), min(b[1], g[0][1]), max(b[2], g[0][2]), max(b[3], g[0][3])]
                ids += g[1]
                G.remove(g)
                ch = True
                break
    G.append((b, ids))
for b, ids in sorted(G, key=lambda g: (round(g[0][1] / 2), g[0][0])):
    print([round(v, 2) for v in b], "w %.1f h %.1f" % (b[2] - b[0], b[3] - b[1]), len(ids), ids[:3])
