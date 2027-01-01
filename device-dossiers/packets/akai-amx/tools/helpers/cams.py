"""camera with lens distortion for every picture from the labels of the top face (z = 0). saves work/cams0.json"""

import sys

sys.path.insert(0, "/home/user/raw/akai-amx/tools")
import plane, plane2, json, cv2, numpy as np
from scipy.optimize import least_squares
from warp import plan, F, R

PP, OX, OY = 6, 8, 14


def proj(p, X):
    f, rx, ry, rz, tx, ty, tz, k1, cx, cy = p
    Rm, _ = cv2.Rodrigues(np.array([rx, ry, rz]))
    q = X @ Rm.T + [tx, ty, tz]
    u = q[:, :2] / q[:, 2:]
    r = (u**2).sum(1, keepdims=True)
    return u * (1 + k1 * r) * f + [cx, cy]


def warpc(im, p, z=0, pp=PP, box=(-OX, -OY, 133 + OX, 252 + OY)):
    x0, y0, x1, y1 = box
    gx, gy = np.meshgrid(np.arange(int((x1 - x0) * pp)) / pp + x0, np.arange(int((y1 - y0) * pp)) / pp + y0)
    q = proj(p, np.c_[gx.ravel(), gy.ravel(), np.full(gx.size, float(z))]).astype(np.float32)
    return cv2.remap(im, q[:, 0].reshape(gx.shape), q[:, 1].reshape(gx.shape), cv2.INTER_CUBIC)


def start(H, sh, f):
    K = np.array([[f, 0, sh[1] / 2], [0, f, sh[0] / 2], [0, 0, 1.0]])
    B = np.linalg.inv(K) @ H
    B /= np.sqrt(np.linalg.norm(B[:, 0]) * np.linalg.norm(B[:, 1]))
    if B[2, 2] < 0:
        B = -B
    U, _, V = np.linalg.svd(np.c_[B[:, 0], B[:, 1], np.cross(B[:, 0], B[:, 1])])
    Rm = U @ V
    return np.r_[f, cv2.Rodrigues(Rm)[0].ravel(), B[:, 2], 0, sh[1] / 2, sh[0] / 2]


# with this handedness (x right, y down) z points INTO the desk: heights are negative
a, L = plane2.labels(plane.art())
SKIP = lambda n, x, y: (n in ("flat", "test_b") and abs(x - 66.6) < 1 and 13 < y < 15 and n == "flat") or (
    n == "angle" and abs(x - 59.9) < 1 and y < 5
)


def match(n, W, m):
    out = []
    for x, y, w, h in L:
        cx, cy = (x + w / 2) / PP - OX, (y + h / 2) / PP - OY
        if SKIP(n, cx, cy):
            continue
        t = cv2.GaussianBlur(a[y : y + h, x : x + w], (0, 0), 1.2)
        x0, y0 = x - m, y - m
        if x0 < 0 or y0 < 0:
            continue
        q = cv2.GaussianBlur(W[y0 : y + h + m, x0 : x + w + m], (0, 0), 0.8)
        c = cv2.matchTemplate(q, t, cv2.TM_CCOEFF_NORMED)
        _, v, _, (u, k) = cv2.minMaxLoc(c)
        if v < 0.6 or u in (0, c.shape[1] - 1) or k in (0, c.shape[0] - 1):
            continue
        du = (c[k, u - 1] - c[k, u + 1]) / (2 * (c[k, u - 1] + c[k, u + 1] - 2 * v))
        dk = (c[k - 1, u] - c[k + 1, u]) / (2 * (c[k - 1, u] + c[k + 1, u] - 2 * v))
        out.append([cx, cy, (u + du - m) / PP, (k + dk - m) / PP, v])
    return np.array(out)


if __name__ == "__main__":
    J = json.load(open(R + "work/planes.json"))
    res = {}
    for n, f0 in dict(front=2100, rear=2050, angle=3000, flat=9000, test_b=2500).items():
        im = cv2.imread(R + "photo/" + F[n])
        sh = im.shape
        p = start(np.array(J[n]["H"]), sh, f0)
        g = im.max(2)
        for it in range(6):
            M = match(n, warpc(g, p), [26, 20, 14, 9, 6, 6][it])
            X = np.c_[M[:, :2], np.zeros(len(M))]
            px = proj(p, np.c_[M[:, 0] + M[:, 2], M[:, 1] + M[:, 3], np.zeros(len(M))])

            def e(v):
                return np.r_[
                    (proj(v, X) - px).ravel(),
                    (v[8] - sh[1] / 2) / sh[1] * (20 if n != "flat" else 200),
                    (v[9] - sh[0] / 2) / sh[0] * (20 if n != "flat" else 200),
                    v[7] * 0.5,
                    np.log(v[0] / f0) * 0.3,
                ]

            s = least_squares(e, p, loss="soft_l1", x_scale=np.maximum(abs(p), 1e-1), max_nfev=3000)
            p = s.x
        d = np.hypot(*(proj(p, X) - px).T)
        mm = np.hypot(M[:, 2], M[:, 3])
        C = -cv2.Rodrigues(p[1:4])[0].T @ p[4:7]
        print(
            n,
            len(M),
            "rms px %.2f median %.2f max %.2f" % (np.sqrt((d**2).mean()), np.median(d), d.max()),
            "f %.0f k1 %.4f pp %.0f %.0f of %s" % (p[0], p[7], p[8], p[9], sh[1::-1]),
            "eye",
            C.round(0),
        )
        print(
            "   worst",
            [(round(float(M[i, 0]), 1), round(float(M[i, 1]), 1), *M[i, 2:4].round(2).tolist()) for i in np.argsort(-d)[:4]],
        )
        res[n] = dict(p=p.tolist(), marks=np.c_[M[:, :2], px].round(3).tolist())
    json.dump(res, open(R + "work/cams0.json", "w"))
