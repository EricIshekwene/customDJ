import sys, json

sys.path.insert(0, "/home/user/raw/akai-lpd8-mk2/work")
from hero import *
import cams
from used import U, nm

C_ = [(255, 311), (599.5, 314), (943.5, 315), (1281.5, 313), (261.5, 718), (609.5, 723), (956, 725), (1301, 727)]
CA = [(740 + x / 3, 340 + y / 3) for x, y in C_]
CB = []
for c, (n, g) in U.items():
    im = load(n)
    P, Q, H = marks(im, g, names=nm)
    L = [
        [[round(p[0] + 0.25, 2), round(p[1] - 1.07, 2), 22.2], [round(float(q[0]), 2), round(float(q[1]), 2)]]
        for p, q in zip(P[16:], Q[16:])
    ]
    D = dots(im, g)
    for i in range(16):
        k = i // 2
        x = (197.03, 225.96, 255.0, 284.01)[k % 4] + (6.87 if i % 2 else -6.87)
        y = (22.25, 56.84)[k // 4] + 9.4
        L.append([[round(x, 2), round(y, 2), 22.2], [round(float(D[i][0]), 2), round(float(D[i][1]), 2)]])
    M = CA if c == "A" else CB
    if c == "A":
        for k in range(8):
            L.append(
                [
                    [(197.03, 225.96, 255.0, 284.01)[k % 4], (22.25, 56.84)[k // 4], 32.8],
                    [round(M[k][0] - 0.5, 2), round(M[k][1] - 0.5, 2)],
                ]
            )
    json.dump(L, open(f"/home/user/raw/akai-lpd8-mk2/work/pts-{c}.json", "w"))
