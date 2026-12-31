"""Measure the isometric exploded view of the service manual (pdf page 32) in millimetres.

   python iso.py <raw folder> <case: right|left> <plane: left|right|front|rear|floor|top> x0,y0,x1,y1 [smallest size in pt]
The case is drawn in true isometric: 1 mm is as long along x, y and z. The mapping is set by the case corners (316 x 352.6 x 86 mm, read off
the owner's manual); a shape on a known wall is then turned back into the two coordinates of that wall."""

import math, sys, collections

sys.path.insert(0, "/home/user/measure-kit")
import numpy as np, pymupdf
import vec

# picture corners (pt) of the case edge at x = 318 (right), y = 355 (front), z = 86 (upper edge, counted from the case bottom); mm per axis
CASES = dict(right=dict(corner=(578.056, 488.239), k=0.38559), left=dict(corner=(181.371, 509.937), k=0.30921))


def mapping(c):
    k = c["k"]
    a = math.radians(30)
    ex, ey, ez = np.array([k * math.cos(a), k * math.sin(a)]), np.array([-k * math.cos(a), k * math.sin(a)]), np.array([0, -k])
    P0 = np.array(c["corner"])
    return lambda x, y, z: P0 + (x - 318) * ex + (y - 355) * ey + (z - 86) * ez, ex, ey, ez, P0


def back(c, plane, level):
    f, ex, ey, ez, P0 = mapping(c)
    if plane in ("left", "right"):
        U, V, base = ey, ez, f(level, 0, 0)
    elif plane in ("front", "rear"):
        U, V, base = ex, ez, f(0, level, 0)
    else:
        U, V, base = ex, ey, f(0, 0, level)
    A = np.linalg.inv(np.array([U, V]).T)
    return lambda p: A @ (np.array(p) - base)


def runs(pdf, page):
    pg = pymupdf.open(pdf)[page - 1]
    M = pg.rotation_matrix
    for d in pg.get_drawings():
        for P, kinds in vec.subpaths(d):
            yield [tuple(pymupdf.Point(*p) * M) for p in P]


LEVEL = dict(left=2.0, right=318.0, front=355.0, rear=2.4, floor=0.0, top=86.0)

if __name__ == "__main__":
    R, case, plane = sys.argv[1:4]
    clip = [float(v) for v in sys.argv[4].split(",")]
    mn = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
    c = CASES[case]
    b = back(c, plane, LEVEL[plane])
    out = []
    for P in runs(f"{R}/service/DNX1700.pdf", 32):
        A = np.array(P)
        lo, hi = A.min(0), A.max(0)
        if lo[0] < clip[0] or lo[1] < clip[1] or hi[0] > clip[2] or hi[1] > clip[3] or max(hi - lo) < mn:
            continue
        Q = np.array([b(p) for p in P])
        l, h = Q.min(0), Q.max(0)
        out.append(
            (
                round(float(l[0] + h[0]) / 2, 1),
                round(float(l[1] + h[1]) / 2, 1),
                round(float(h[0] - l[0]), 1),
                round(float(h[1] - l[1]), 1),
                len(P),
                [round(float(v), 1) for v in (*lo, *hi)],
            )
        )
    for q in sorted(out):
        print(*q)
    print(len(out))
