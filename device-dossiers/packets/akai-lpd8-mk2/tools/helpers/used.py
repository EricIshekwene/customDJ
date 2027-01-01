import sys

sys.path.insert(0, "/home/user/raw/akai-lpd8-mk2/work")
from lines3d import *
import cams
from cams import TX

A_ = [
    (159, 428),
    (316, 430),
    (490, 430),
    (648, 432),
    (822, 432),
    (980, 433),
    (1153, 433),
    (1310, 434),
    (163, 823),
    (322, 824),
    (499, 825),
    (658, 826),
    (834, 827),
    (993, 828),
    (1168, 829),
    (1325, 830),
]
B_ = [
    (197, 395),
    (361, 396),
    (543, 396),
    (709, 396),
    (893, 396),
    (1061, 397),
    (1246, 397),
    (1415, 398),
    (196, 792),
    (358, 793),
    (538, 795),
    (702, 796),
    (883, 797),
    (1049, 799),
    (1231, 800),
    (1399, 802),
]
U = {
    "A": ("imageflux_IMG_20261128_172125.jpg", [(740 + x / 3, 340 + y / 3) for x, y in A_]),
    "B": ("imageflux_IMG_20251223_164713.jpg", [(700 + x / 3, 560 + y / 3) for x, y in B_]),
}
nm = ["AKAI", "LPD8", "PROG", "NOTE", "CC", "PROGRAM", "PAD1", "PROG4", "PROG1", "PROG2", "PROG3"] + [
    "K%d" % i for i in range(1, 9)
]
if __name__ == "__main__":
    for c, (n, g) in U.items():
        im = load(n)
        print(c)
        P, Q, H = marks(im, g, names=nm)
        N = 16
        P = P[N:]
        Q = Q[N:]
        q, sh = solve(P, Q, im.shape)
        q, sh = solve(P, Q, im.shape, k1=True)
        e = project(q, sh, np.c_[P, np.zeros(len(P))]) - Q
        print(np.abs(e).max(0))
        np.savez("camu_" + c + ".npz", q=q, sh=sh)
        HH, _ = cv2.findHomography(Q, P, 0)
        W = cv2.perspectiveTransform(dots(im, g)[None].astype(float), HH)[0] - np.array(DD)
        print("dots off mm", W.round(2).tolist())
        print("  camera at", end=" ")
        R_, _ = cv2.Rodrigues(q[:3])
        C = -R_.T @ q[3:6]
        print((C + [153, 40.6, 0]).round(0))
        for k, a, b, ch in (
            ("cheekL rear", (1, 1.1, 1), (2.2, 1.1, 1), 1),
            ("cover rear", (60, 2.2, -1), (285, 2.2, -1), 1),
            ("cover rear L", (10, 2.2, -1), (60, 2.2, -1), 1),
            ("cover rear R", (240, 2.2, -1), (295, 2.2, -1), 1),
            ("cover front", (30, 79.75, -1.5), (280, 79.75, -1.5), 1),
            ("front L", (10, 79.75, -1.5), (60, 79.75, -1.5), 1),
            ("front R", (240, 79.75, -1.5), (295, 79.75, -1.5), 1),
            ("left", (-0.28, 15, 1), (-0.28, 65, 1), 1),
            ("left inner", (2.8, 15, 0), (2.8, 65, 0), 1),
            ("right inner", (302.95, 15, 0), (302.95, 65, 0), 1),
            ("right", (305.77, 15, 1), (305.77, 65, 1), 1),
        ):
            pk, nn = off(im, q, sh, a, b, ch=ch, srch=10)
            sy, sz = sens(q, sh, a, b, (0, 1, 0), nn), sens(q, sh, a, b, (0, 0, 1), nn)
            sx = sens(q, sh, a, b, (1, 0, 0), nn)
            s = sy if "cover" in k or "front" in k or "rear" in k else sx
            print("  %-14s px/mm %.2f (z %.2f)" % (k, s, sz), [(round(p / s, 2), g) for p, g in pk if abs(g) > 12])
