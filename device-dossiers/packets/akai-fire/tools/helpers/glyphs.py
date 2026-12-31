"""glyphs.py: the drawn lettering of p.4 by path, in mm: box of every filled path from number 8980 on"""

import sys, collections

sys.path.insert(0, "/home/user/packets/akai-fire/tools/helpers")
sys.argv = ["x"]
from mmlist import ALL

P = collections.OrderedDict()
for r in ALL:
    if r["path"] >= 8980:
        P.setdefault(r["path"], []).append(r["box"])
B = {k: (min(b[0] for b in v), min(b[1] for b in v), max(b[2] for b in v), max(b[3] for b in v), len(v)) for k, v in P.items()}
if __name__ == "__main__":
    for k, b in B.items():
        print(k, "%.2f %.2f %.2f %.2f  w%.2f h%.2f n%d" % (*b[:4], b[2] - b[0], b[3] - b[1], b[4]), end=" | ")
