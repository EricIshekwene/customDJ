import sys

sys.path.insert(0, "/home/user/raw/akai-midimix/scripts")
from look import *


def ring(x, y, z, r):
    a = np.linspace(0, 2 * np.pi, 73)
    return np.c_[x + r * np.sin(a), y - r * np.cos(a), 0 * a + z]


A = [[7.53, 0], [7.07, 0.73], [6.44, 1.87], [5.89, 3.25], [5.47, 5.0], [5.4, 6.7], [4.8, 7.6]]
B = (
    json.loads(sys.argv[1])
    if len(sys.argv) > 1
    else [[7.53, 0], [7.07, 0.73], [6.44, 1.87], [5.89, 3.25], [5.4, 5.0], [5.05, 6.4], [4.8, 7.6]]
)


def sil(k, x, y, pr):  # outline of the union of rings
    pr = np.array(pr)
    zz = np.linspace(0, pr[-1][1], 60)
    rr = np.interp(zz, pr[:, 1], pr[:, 0])
    m = np.zeros((1200 * 4,), np.uint8)
    return [ring(x, y, z, r) for z, r in zip(zz, rr)]


def tile(k, x, y, half, z, pr):
    im = cv2.imread(C[k]["file"])
    u, v = P(k, [[x, y, 4]])[0]
    x0, y0 = int(u - half), int(v - half)
    a = cv2.resize(im[y0 : y0 + 2 * half, x0 : x0 + 2 * half], None, fx=z, fy=z, interpolation=2)
    a = np.clip(a.astype(float) * 2 + 10, 0, 255).astype(np.uint8)
    if pr is not None:
        m = np.zeros(a.shape[:2], np.uint8)
        for R_ in sil(k, x, y, pr):
            cv2.fillPoly(m, [((P(k, R_) - [x0, y0] + 0.5) * z).astype(np.int32)], 255)
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cv2.drawContours(a, cs, -1, (0, 255, 0), 1)
        for q in (P(k, ring(x, y, pr[-1][1], pr[-1][0])),):
            cv2.polylines(a, [((q - [x0, y0] + 0.5) * z).astype(int).reshape(-1, 1, 2)], True, (0, 255, 255), 1)
    return a


row = []
for k, x, y, h, s in (
    ("H1", 194.81, 28.13, 50, 8),
    ("H2", 194.81, 28.13, 22, 18),
    ("A1", 69.29, 92.42, 95, 4.2),
    ("R1", 194.81, 28.13, 42, 9.5),
):
    t = [cv2.resize(tile(k, x, y, h, s, q), (620, 620)) for q in (None, A, B)]
    row.append(np.hstack(t))
cv2.imwrite(R + "work/kp.png", np.vstack(row))
