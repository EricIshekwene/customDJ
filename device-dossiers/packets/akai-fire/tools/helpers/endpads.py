import sys

sys.path.insert(0, "/home/user/packets/akai-fire/tools/helpers")
import numpy as np
from endfit import p, model, top, bot, dark, first

S0, D, uc, vc, yc, zc = p


def yz(u, v, x):
    S = model(p, x)
    return yc - (u - uc) / S, zc + (vc - v) / S


if __name__ == "__main__":
    x = float(sys.argv[1])
    a, b = map(int, sys.argv[2].split(","))
    st = int(sys.argv[3])
    print("u: y z (seen at x = %g), px/mm %.3f" % (x, model(p, x)))
    print("  ".join("%d: %.2f %.2f" % (u, *yz(u, top[u], x)) for u in range(a, b, st)))
