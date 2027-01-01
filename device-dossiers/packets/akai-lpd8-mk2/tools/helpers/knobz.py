import sys

sys.path.insert(0, "/home/user/raw/akai-lpd8-mk2/work")
from hero import *

C = [
    (196.78, 23.32),
    (225.72, 23.32),
    (254.76, 23.32),
    (283.71, 23.32),
    (196.78, 57.91),
    (225.72, 57.91),
    (254.76, 57.91),
    (283.71, 57.91),
]
A = [(255, 311), (599.5, 314), (943.5, 315), (1281.5, 313), (261.5, 718), (609.5, 723), (956, 725), (1301, 727)]
A = [(740 + x / 3, 340 + y / 3) for x, y in A]
B = [(289, 305), (651, 303), (1006, 305), (1377, 302), (288, 713), (637, 717), (999, 721), (1364, 718)]
B = [(700 + x / 3, 560 + y / 3) for x, y in B]
for nm, f, M in (("A", "camu_A.npz", A), ("B", "camu_B.npz", B)):
    d = np.load(f)
    zs = np.arange(0, 16, 0.05)
    out = []
    for c, m in zip(C, M):
        p = project(d["q"], d["sh"], np.c_[np.full(len(zs), c[0]), np.full(len(zs), c[1]), zs])
        e = np.hypot(*(p - np.array(m) + 0.0).T)
        i = e.argmin()
        out.append((round(zs[i], 2), round(e[i], 1), round(float(np.hypot(*(p[200] - p[0]))) / 10, 2)))
    print(nm, "z, miss px, px/mm", out)
print("heroes")
L = [(297, 243), (703, 197), (1083, 158), (1447, 120), (565, 733), (968, 681), (1355, 629), (1713, 577)]
L = [(930 + x / 4, 185 + y / 4) for x, y in L]
R_ = [(272, 160), (667, 240), (1063, 323), (1473, 410), (128, 617), (514, 710), (912, 803), (1317, 892)]
R_ = [(640 + x / 4, 500 + y / 4) for x, y in R_]
for nm, f, M in (("L", "cam_L.npz", L), ("R", "cam_R.npz", R_), ("Lf", "camf_L.npz", L), ("Rf", "camf_R.npz", R_)):
    d = np.load(f)
    zs = np.arange(0, 16, 0.05)
    out = []
    for c, m in zip(C, M):
        p = project(d["q"], d["sh"], np.c_[np.full(len(zs), c[0]), np.full(len(zs), c[1]), zs])
        e = np.hypot(*(p - np.array(m) + 0.5).T)
        i = e.argmin()
        out.append((round(zs[i], 2), round(e[i], 1), round(float(np.hypot(*(p[200] - p[0]))) / 10, 2)))
    print(nm, [tuple(float(v) for v in o) for o in out], "mean", np.mean([o[0] for o in out]).round(2))
from lines3d import *
import cams

for c in "LR":
    im = load(cams.CAMS[c][0])
    for f in ("cam_", "camf_"):
        d = np.load(f + c + ".npz")
        q, sh = d["q"], d["sh"]
        print(c, f)
        for px0, px1 in ((44.55, 72.25), (79.12, 106.82), (113.62, 141.31), (148.11, 175.74)):
            for y in (37.26, 71.81):
                pk, nn = off(im, q, sh, (px0 + 4, y, 0), (px1 - 4, y, 0), srch=14)
                s = sens(q, sh, (px0 + 4, y, 0), (px1 - 4, y, 0), (0, 0, 1), nn)
                print("  pad front edge", px0, y, round(s, 2), [(round(p / s, 2), g) for p, g in pk if abs(g) > 10])
