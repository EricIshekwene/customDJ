import sys

sys.path.insert(0, "/home/user/packets/akai-fire/tools/helpers")
import numpy as np
from endfit import p, model, dark, left, right, top, bot

S0, D, uc, vc, yc, zc = p
S = model(p, 314.0)
print("lower half at the near end: z, y front edge, y rear edge")
for v in range(666, 719):
    print(
        "v%d z %.2f  front %.2f rear %.2f" % (v, zc + (vc - v) / S, yc - (left[v] - uc) / S, yc - (right[v] - uc) / S),
        end=" | " if v % 3 else "\n",
    )
print()
print(
    "underside line: ",
    [
        (u, round(zc + (vc - bot[u]) / S, 2))
        for u in list(range(90, 180, 12)) + list(range(330, 880, 60)) + list(range(1020, 1110, 12))
    ],
)
for nm, x, a, b in (("front foot near", 291.0, 176, 292), ("rear foot near", 291.0, 912, 1010)):
    s = model(p, x)
    print(nm, [(u, round(yc - (u - uc) / s, 2), round(zc + (vc - bot[u]) / s, 2)) for u in range(a, b, 3)])
