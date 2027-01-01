import sys

sys.path.insert(0, "/home/user/raw/akai-midimix/scripts")
from look import *


def tile(k, x, y, half, z, bars):
    im = cv2.imread(C[k]["file"])
    u, v = P(k, [[x, y - 3, 5]])[0]
    x0, y0 = int(u - half), int(v - half)
    a = cv2.resize(im[y0 : y0 + 2 * half, x0 : x0 + 2 * half], None, fx=z, fy=z, interpolation=2)
    a = np.clip(a.astype(float) * (1.3 if k != "A1" else 1), 0, 255).astype(np.uint8)
    for col, pr in bars:
        for s in (-1, 1):
            L = [[x + s * w, y + yy, zz] for yy, zz, w in pr]
            cv2.polylines(a, [((P(k, L) - [x0, y0] + 0.5) * z).astype(int).reshape(-1, 1, 2)], False, col, 1)
    return cv2.resize(a, (620, 620))


B1 = [
    (1.1, 7.95, 0.3),
    (0.6, 7.95, 0.9),
    (0, 7.95, 1.02),
    (-5.6, 7.95, 1.02),
    (-5.95, 7.8, 1.02),
    (-6.1, 7.4, 1.02),
    (-6.15, 5, 1.0),
    (-6.4, 3.2, 0.85),
    (-6.7, 2.1, 0.55),
    (-6.95, 1.3, 0.1),
]
B2 = [
    (1.1, 7.95, 0.3),
    (0.6, 7.95, 0.9),
    (0, 7.95, 1.02),
    (-5.8, 7.95, 1.02),
    (-6.2, 7.8, 1.02),
    (-6.35, 7.4, 1.02),
    (-6.3, 5, 1.0),
    (-6.4, 3.2, 0.85),
    (-6.7, 2.1, 0.55),
    (-6.95, 1.3, 0.1),
]
row = []
for k, x, y, h, s in (
    ("H1", 194.81, 28.13, 30, 14),
    ("H1", 119.5, 92.42, 30, 14),
    ("H2", 69.29, 60.27, 16, 26),
    ("A1", 69.29, 92.42, 55, 8),
    ("R1", 194.81, 28.13, 30, 14),
    ("H2", 194.81, 92.42, 16, 26),
):
    row.append(np.vstack([tile(k, x, y, h, s, b) for b in ([], [((0, 0, 255), B1)], [((0, 160, 0), B2)])]))
cv2.imwrite(R + "work/bar.png", np.hstack(row))
