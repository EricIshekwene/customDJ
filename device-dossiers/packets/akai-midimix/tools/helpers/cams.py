import json, sys, numpy as np, cv2
from scipy.optimize import least_squares

R = "/home/user/raw/akai-midimix/"


def proj(c, X):
    f, cx, cy, k = c[0], c[1], c[2], c[3]
    Rm, _ = cv2.Rodrigues(np.float64(c[4:7]))
    p = (X @ Rm.T) + c[7:10]
    u = p[:, :2] / p[:, 2:]
    r = (u**2).sum(1, keepdims=True)
    u = u * (1 + k * r)
    return u * f + np.array([cx, cy])


def fit(xy, px, size, pp=False, k=False, f0=None):
    X = np.c_[xy, np.zeros(len(xy))]
    X[:, 1] *= -1
    best = None  # world: x right, y up (toward the rear), z up; origin rear left corner on the top face
    for f in ([f0] if f0 else [size[0] * s for s in (0.7, 1, 1.5, 2.2, 3.5, 6)]):
        K = np.array([[f, 0, size[0] / 2], [0, -f, size[1] / 2], [0, 0, 1.0]])
        K2 = np.array([[f, 0, size[0] / 2], [0, f, size[1] / 2], [0, 0, 1.0]])
        ok, r, t = cv2.solvePnP(X, px, K2, None)
        c = np.r_[f, size[0] / 2, size[1] / 2, 0, r.ravel(), t.ravel()]
        free = [0] + ([1, 2] if pp else []) + ([3] if k else []) + list(range(4, 10))

        def fn(v):
            q = c.copy()
            q[free] = v
            return (proj(q, X) - px).ravel()

        s = least_squares(fn, c[free], x_scale=np.maximum(abs(c[free]), 1e-2), loss="soft_l1", f_scale=0.5, max_nfev=400)
        q = c.copy()
        q[free] = s.x
        e = np.sqrt((fn(s.x) ** 2).mean() * 2)
        if best is None or e < best[0]:
            best = (e, q)
    return best


if __name__ == "__main__":
    d = json.load(open(R + "work/dots.json"))
    for k, v in d.items():
        im = cv2.imread(v["file"])
        sz = (im.shape[1], im.shape[0])
        a, b = np.array(v["xy"]), np.array(v["px"])
        for pp, kk in ((0, 0), (0, 1), (1, 0), (1, 1)):
            e, q = fit(a, b, sz, pp, kk)
            print(k, pp, kk, "rms %.3f" % e, np.round(q, 3))
