"""facefit.py front|rear <picture> : camera of a straight front or rear picture from what the drawings fix (case corners, five knobs), then feet, lower half, prints"""

import sys

sys.path.insert(0, "/home/user/packets/akai-fire/tools/helpers")
import numpy as np
from PIL import Image, ImageOps
from scipy.optimize import least_squares

Z = np.array(
    [
        27.018,
        28.842,
        29.145,
        29.61,
        30.08,
        30.57,
        31.22,
        31.89,
        32.58,
        33.39,
        34.2,
        35.02,
        36.09,
        37.17,
        38.26,
        39.39,
        40.52,
        41.65,
        41.94,
        43.02,
    ]
)
RR = np.array(
    [9.0, 8.937, 8.85, 8.55, 8.27, 8.02, 7.75, 7.53, 7.34, 7.13, 6.95, 6.79, 6.61, 6.46, 6.33, 6.23, 6.15, 6.07, 5.93, 5.06]
)
rad = lambda z: np.interp(z, Z, RR)
KX = [41.6, 76.6, 111.6, 146.6, 253.6]


def wall(z):
    return max(0, (z - 10.307) * 0.254 / 14.545)


class Fit:
    """u right in the picture; side = +1 front (x runs right), -1 rear (x runs left); dep = distance of the face y from the front (front) or rear (rear) edge"""

    def __init__(s, path, side, t=40, crop=None):
        im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
        if crop:
            im = im.crop(crop)
        s.im = np.asarray(im).astype(float)
        s.d = 255 - s.im.min(2)
        s.side = side
        s.t = t
        s.H, s.W = s.d.shape
        ys, xs = np.where(s.d > t)
        s.x0, s.x1, s.y0, s.y1 = xs.min(), xs.max(), ys.min(), ys.max()

    def cross(s, v, t=None):
        t = t or s.t
        k = np.argmax(v > t)
        return np.nan if v[k] <= t or k == 0 else k - (v[k] - t) / max(v[k] - v[k - 1], 1e-6)

    def left(s, y):
        return s.cross(s.d[y])

    def right(s, y):
        return s.W - 1 - s.cross(s.d[y, ::-1])

    def top(s, x):
        return s.cross(s.d[:, x])

    def bottom(s, x):
        return s.H - 1 - s.cross(s.d[::-1, x])

    def depth(s, y):
        return (166 - y) if s.side > 0 else y  # how far behind the near face

    def S(s, p, y):
        return p[0] * p[1] / (p[1] + s.depth(y))

    def uv(s, p, x, y, z):
        S = s.S(p, y)
        return p[2] + s.side * S * (x - p[4]), p[3] - S * (z - p[5])

    def xz(s, p, u, v, y):
        S = s.S(p, y)
        return p[4] + s.side * (u - p[2]) / S, p[5] + (p[3] - v) / S

    def runs(s, v, t=110):
        q = s.d[v] > t
        e = np.flatnonzero(np.diff(q.astype(int)))
        out = []
        for i in range(0, len(e) - 1, 2):
            a, b = e[i], e[i + 1]
            r = s.d[v]
            out.append((a + (t - r[a]) / (r[a + 1] - r[a]), b + (r[b] - t) / (r[b] - r[b + 1])))
        return out

    def solve(s, joint_v):
        """joint_v = row where the black wall ends at the outer corner"""
        k = (s.x1 - s.x0) / 316
        y = 164.0 if s.side > 0 else 2.0
        rows = np.arange(int(joint_v - 13.5 * k), int(joint_v - 1.0 * k), max(1, int(k / 2)))
        L = np.array([s.left(v) for v in rows])
        R = np.array([s.right(v) for v in rows])
        kn = []
        order = KX if s.side > 0 else KX[::-1]
        for v in range(int(s.y0 + 2.2 * k), int(s.y0 + 11 * k)):
            q = [w for w in s.runs(v) if 8 * k < w[1] - w[0] < 21 * k]
            if len(q) == 5:
                kn += [(x, v, *w) for x, w in zip(order, q)]
        kn = np.array(kn)
        tops = []
        for x in order:
            c = np.median(kn[kn[:, 0] == x][:, 2:].mean(1))
            tops.append((x, np.nanmedian([s.top(int(c) + i) for i in range(-int(3 * k), int(3 * k) + 1)])))
        tops = np.array(tops)
        s.kn, s.tops = kn, tops

        def res(p):
            S = p[0] * p[1] / (p[1] + 2)
            z = p[5] + (p[3] - rows) / S
            w = np.maximum(0, (z - 10.307) * 0.254 / 14.545)
            a, b = (w, 316 - w) if s.side > 0 else (316 - w, w)
            r = [p[2] + s.side * S * (a - p[4]) - L, p[2] + s.side * S * (b - p[4]) - R]
            dep = 139.0 if s.side > 0 else 27.0
            S = p[0] * p[1] / (p[1] + dep)
            z = p[5] + (p[3] - kn[:, 1]) / S
            q = rad(z)
            r += [
                p[2] + s.side * S * (kn[:, 0] - p[4]) - S * q - kn[:, 2],
                p[2] + s.side * S * (kn[:, 0] - p[4]) + S * q - kn[:, 3],
                3 * (p[3] - S * (43.029 - p[5]) - tops[:, 1]),
            ]
            return np.concatenate(r)

        # near face: its top edge (columns beside the outermost keys, where nothing stands behind it) and the row where black ends at the corner
        c0 = [s.x0 + 3.2 * k, s.x0 + 6.0 * k, s.x1 - 6.0 * k, s.x1 - 3.2 * k]
        s.face = np.nanmedian([s.top(int(c) + i) for c in c0 for i in (-1, 0, 1)])

        def res2(p):
            S = p[0] * p[1] / (p[1] + 2)
            S0 = p[0]
            return np.r_[res(p), 4 * (p[3] - S * (26.818 - p[5]) - s.face), 4 * (p[3] - S0 * (10.307 - p[5]) - s.joint)]

        # joint: half way down the black to red step, columns 20 to 120 mm
        q = s.im[:, int(s.x0 + 60 * k) : int(s.x0 + 250 * k)]
        red = np.median(q[:, :, 0] - q[:, :, 1], 1)
        v0 = int(joint_v - 4 * k)
        step = red[v0 : int(joint_v + 4 * k)]
        half = step.max() * 0.5
        i = int(np.argmax(step > half))
        s.joint = v0 + i - (step[i] - half) / (step[i] - step[i - 1])
        p = np.array([k, 1500.0, (s.x0 + s.x1) / 2, joint_v - 15 * k, 158, 25.0])
        a = least_squares(res2, p, loss="soft_l1", f_scale=0.4, x_scale=[0.01, 100, 1, 1, 0.3, 0.3])
        s.p = a.x
        e = res(a.x)
        s.rest = (np.median(abs(e)), np.quantile(abs(e), 0.9))
        s.e = e
        return a.x


if __name__ == "__main__":
    side = 1 if sys.argv[1] == "front" else -1
    crop = [int(v) for v in sys.argv[4].split(",")] if len(sys.argv) > 4 else None
    F = Fit(sys.argv[2], side, crop=crop)
    p = F.solve(float(sys.argv[3]))
    k = p[0]
    print(
        "scale %.4f px/mm, distance %.0f, axis u %.1f v %.1f = x %.1f z %.1f; rest median %.2f px, 90 %% %.2f px" % (*p, *F.rest)
    )
    y = 164.0 if side > 0 else 2.0
    print("ends of the near face (x at the left and right edge of the picture) by height")
    for v in range(int(F.uv(p, 0, y, 13)[1]), int(F.uv(p, 0, y, 3.2)[1])):
        print(
            "  z %.2f: %.2f %.2f" % (F.xz(p, 0, v, y)[1], F.xz(p, F.left(v), v, y)[0], F.xz(p, F.right(v), v, y)[0]),
            end="\n" if v % 4 == 0 else " |",
        )
    print()
    print("face top row %.2f joint row %.2f" % (F.face, F.joint))
    print(
        "underside line z",
        [
            round(F.xz(p, u, F.bottom(u), 164 if side > 0 else 2)[1], 2)
            for u in range(int(F.uv(p, 60, y, 0)[0]), int(F.uv(p, 250, y, 0)[0]), side * 60)
        ],
    )
    yf = 141.0 if side > 0 else 25.0
    for x in (25.0, 291.0):
        a = [F.uv(p, x + d, yf, 0)[0] for d in (-8, 8)]
        print(
            "near foot",
            x,
            [
                (round(F.xz(p, u, 0, yf)[0], 2), round(F.xz(p, u, F.bottom(u), yf)[1], 2))
                for u in range(int(min(a)), int(max(a)) + 1, max(1, int(k / 2)))
            ],
        )
    yb = 25.0 if side > 0 else 141.0
    for x in (25.0, 291.0):
        a = [F.uv(p, x + d, yb, 0)[0] for d in (-8, 8)]
        print(
            "far foot",
            x,
            [
                (round(F.xz(p, u, 0, yb)[0], 2), round(F.xz(p, u, F.bottom(u), yb)[1], 2))
                for u in range(int(min(a)), int(max(a)) + 1, max(1, int(k / 2)))
            ],
        )
