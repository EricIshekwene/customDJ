import sys

sys.path.insert(0, "/home/user/packets/akai-fire/tools/helpers")
import numpy as np
from endfit import p, model, dark

S0, D, uc, vc, yc, zc = p


def firstx(v, t):
    k = np.argmax(v > t)
    return np.nan if v[k] <= t or k == 0 else k - (v[k] - t) / max(v[k] - v[k - 1], 1e-6)


x = float(sys.argv[1])
a, b = map(int, sys.argv[2].split(","))
st = int(sys.argv[3])
t = float(sys.argv[4])
S = model(p, x)
out = []
for u in range(a, b, st):
    v = firstx(dark[400:760, u], t) + 400
    out.append((u, yc - (u - uc) / S, zc + (vc - v) / S))
print("  ".join("%d: %.2f %.2f" % q for q in out))
