import sys

sys.path.insert(0, "/home/user/raw/akai-amx/tools")
import json
from bundle import *

HH = dict(browse=18.8, gain=16.9, eq=18.0, filter=16.3, cue=16.65, rca=-8.6)
J = json.load(open(R + "work/planes.json"))
for n in ("rear", "front", "angle"):
    L = [
        [[m[0], m[1], 30.0], [m[2], m[3]]]
        for m in J[n]["marks"]
        if m[1] < 215 and not (n == "angle" and abs(m[0] - 59.9) < 1 and m[1] < 5)
    ]
    L += [
        [[P3[k][0], P3[k][1], 30 + HH[P3[k][2]]], list(q)]
        for k, q in MK[n].items()
        if P3[k][2] in ("eq", "cue", "filter", "gain", "rca")
    ]
    json.dump(L, open(R + f"work/pts-{n}.json", "w"))
    print(n, len(L))
