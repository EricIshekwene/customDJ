"""mm.py: middle lines of p.4 in mm. body = middle line of the outermost outline = 316.0 wide; writes work/top-mm.json and prints the scale"""

import json, numpy as np

R = "/home/user/raw/akai-fire/work/"
S = json.load(open(R + "top-fast.json"))
V = [s for s in S if s["kind"] == "v" and s["b"] - s["a"] > 100]
Hh = [s for s in S if s["kind"] == "h" and s["b"] - s["a"] > 200]
for s in sorted(V, key=lambda s: s["at"]):
    print("v", round(s["at"], 4), round(s["a"], 3), round(s["b"], 3), s["kinds"])
for s in sorted(Hh, key=lambda s: s["at"]):
    print("h", round(s["at"], 4), round(s["a"], 3), round(s["b"], 3), s["kinds"])
B = [s for s in S if s["kind"] == "bent" and max(s["box"][2] - s["box"][0], s["box"][3] - s["box"][1]) > 60]
for s in B:
    print("bent", np.round(s["box"], 3), s["kinds"][:12], s["miss"])
A = [s for s in S if s["kind"] == "area" and max(s["box"][2] - s["box"][0], s["box"][3] - s["box"][1]) > 12]
for s in sorted(A, key=lambda s: -(s["box"][2] - s["box"][0]))[:40]:
    print("area", s["path"], np.round(s["box"], 3), s["kinds"][:14], s["fill"])
