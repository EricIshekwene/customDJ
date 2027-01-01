"""marks for camera.py points: scale dots (their measured middles) + points of the black/red joint, measured across the edge"""

import sys

sys.path.insert(0, "/home/user/raw/akai-midimix/scripts")
from look import *
import dots as D
from scipy.spatial import cKDTree

H = 22.0
J = 8.7 - H
out = dict(H1="hero", H2="front", R1="rear", A1="used-l", M1="wood-b")
for k, n in out.items():
    im = cv2.imread(C[k]["file"])
    s = {"H1": 6, "H2": 3, "M1": 4, "A1": 8, "R1": 3}[k]
    b = D.blobs(im, s)
    p = P(k, np.c_[D.XY, np.zeros(len(D.XY))])
    d, j = cKDTree(b).query(p)
    ok = np.nonzero(d < 1.5 if k != "A1" else d < 3)[0]
    pick = []
    Q = D.XY[ok]  # spread: farthest-point choice of 26 dots
    pick = [int(Q.sum(1).argmin())]
    while len(pick) < min(26, len(Q)):
        dd = np.min([np.hypot(*(Q - Q[i]).T) for i in pick], 0)
        pick.append(int(dd.argmax()))
    M = [[[float(Q[i][0]), float(Q[i][1]), H], [float(v) for v in b[j[ok[i]]]]] for i in pick]
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)[:, :, 1]
    L = dict(
        H1=[("f", x) for x in (15, 60, 110, 160, 205, 225)] + [("r", y) for y in (30, 70, 110, 150, 185)],
        H2=[("f", x) for x in (15, 60, 110, 160, 205, 225)],
        R1=[("b", x) for x in (15, 60, 100, 140, 180, 225)],
        M1=[("b", x) for x in (30, 60, 110, 140, 190, 220)],
        A1=[],
    )[k]
    off = []
    for side, q in L:
        X = dict(f=lambda q: [q, 201 - 0.08, J], r=lambda q: [239, q, J], b=lambda q: [q, 0, J])[side](q)
        Y = [X[0], X[1], X[2] - 1]
        u = P(k, [X, Y])
        nrm = u[1] - u[0]
        mm = np.hypot(*nrm)
        nrm /= mm
        t = np.arange(-6, 6.01, 0.1)
        pts = (u[0] + t[:, None] * nrm).astype(np.float32)
        a = cv2.remap(lab, pts[None, :, 0], pts[None, :, 1], 1)[0]
        lo, hi = np.median(a[:25]), np.percentile(a, 95)
        if hi - lo < 15:
            continue
        i = np.nonzero(a > (lo + hi) / 2)[0][0]
        off.append(round(float(t[i] / mm), 2))
        X[1] = min(X[1] + (0.08 if side == "f" else 0), 201)
        M.append([[X[0], X[1], H + J], [float(v) for v in pts[i]]])
    json.dump(M, open(R + f"work/marks-{n}.json", "w"))
    print(n, len(ok), "dots, joint lower than 9.1 by (mm):", off)
