"""lays an angled photo on the plane of the printing, matches patches of it with the maker's straight-on picture, and fits a camera"""

import numpy as np, cv2, json, sys
from scipy.optimize import least_squares

RAW = "/home/user/raw/vestax-spin/"
PP = 10.88
PAD = 4
S = 5.44
TOP = cv2.imread(RAW + "work/top.png", 0)
top = cv2.resize(TOP, None, fx=S / PP, fy=S / PP, interpolation=cv2.INTER_AREA)


def gm(a):
    a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 1.2)
    gx = cv2.Sobel(a, cv2.CV_32F, 1, 0)
    gy = cv2.Sobel(a, cv2.CV_32F, 0, 1)
    m = np.hypot(gx, gy)
    return np.minimum(m / (cv2.GaussianBlur(m, (0, 0), 25) + 3), 4)


Gt = gm(top)
lay = {f["id"]: f for f in json.load(open(RAW + "work/layout.json"))["features"]}


def warp(im, H):
    M = np.array([[1 / S, 0, -PAD + 0.5 / S], [0, 1 / S, -PAD + 0.5 / S], [0, 0, 1]])  # flat px -> mm
    return cv2.warpPerspective(im, H @ M, (top.shape[1], top.shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)


def ap(H, p):
    p = np.c_[np.array(p, float), np.ones(len(p))] @ H.T
    return p[:, :2] / p[:, 2:]


def match(Gp, x, y, w, d, rng):
    """offset (mm) of the patch centred at x,y in the photo laid flat, and its score"""
    a = lambda v: int(round((v + PAD) * S))
    X0, X1, Y0, Y1 = a(x - w / 2), a(x + w / 2), a(y - d / 2), a(y + d / 2)
    r = int(rng * S)
    if X0 - r < 0 or Y0 - r < 0 or X1 + r >= top.shape[1] or Y1 + r >= top.shape[0]:
        return None
    t = Gt[Y0:Y1, X0:X1]
    s = Gp[Y0 - r : Y1 + r, X0 - r : X1 + r]
    if t.std() < 0.05 or s.std() < 0.05:
        return None
    c = cv2.matchTemplate(s, t, cv2.TM_CCOEFF_NORMED)
    _, m, _, (i, j) = cv2.minMaxLoc(c)
    if not (0 < i < c.shape[1] - 1 and 0 < j < c.shape[0] - 1):
        return None
    q = lambda l, c_, r_: 0.5 * (l - r_) / (l - 2 * c_ + r_ + 1e-9)
    return (i + q(c[j, i - 1], m, c[j, i + 1]) - r) / S, (j + q(c[j - 1, i], m, c[j + 1, i]) - r) / S, m


# patches of pure printing (no caps, no jogs)
PRINT = [
    (31, 6.3, 14, 5),
    (321.5, 6.5, 14, 5),
    (20.3, 37.2, 3, 3),
    (43, 37.2, 3, 3),
    (310.4, 37.3, 3, 3),
    (333.1, 37.3, 3, 3),
    (92.8, 9, 14, 5),
    (120.3, 9, 18, 5),
    (144.6, 12, 21, 5),
    (176.4, 12.9, 18, 5),
    (208.4, 11.8, 9, 5),
    (245.6, 11, 26, 5),
    (283.4, 9, 15, 5),
    (223.5, 18.4, 5, 11),
    (69.7, 36.5, 12, 5),
    (69.9, 52.7, 14, 5),
    (69.9, 69, 7, 5),
    (56.1, 50.5, 12, 20),
    (283.2, 36.5, 12, 5),
    (283.4, 52.7, 14, 5),
    (283.4, 69, 7, 5),
    (297.2, 50.5, 12, 20),
    (108.6, 35.6, 38, 8),
    (244.4, 35.8, 38, 8),
    (144.4, 37.5, 12, 5),
    (208.4, 37.5, 12, 5),
    (176.4, 31.6, 8, 4),
    (176.4, 62.6, 12, 4),
    (164.7, 39.5, 11, 7),
    (188, 39.5, 11, 7),
    (31.6, 69.8, 14, 5),
    (321.6, 70, 14, 5),
    (154.4, 60, 5, 34),
    (198.3, 60, 5, 34),
    (249.5, 18.8, 48, 9),
    (176.9, 95.7, 13, 13),
    (176.4, 110.8, 26, 14),
    (148.7, 154, 10, 64),
    (164, 154, 10, 64),
    (189.7, 154, 10, 64),
    (204.8, 154, 10, 64),
    (154.3, 212, 4, 10),
    (154.3, 228, 4, 10),
    (199.2, 212, 4, 10),
    (199.2, 228, 4, 10),
    (18.5, 230.8, 8, 11),
    (335.3, 229.7, 11, 11),
    (36, 229.1, 27, 6),
    (67.5, 227, 23, 6),
    (93.5, 227, 23, 6),
    (262, 229.1, 27, 6),
    (293.5, 227, 23, 6),
    (319.5, 227, 23, 6),
    (25.5, 37, 8, 50),
    (37.6, 37, 8, 50),
    (315.7, 37, 8, 50),
    (327.7, 37, 8, 50),
    (176.6, 68, 22, 3),
]


def project(v, X, wh, free):
    f = v[0] * 1000
    R = cv2.Rodrigues(v[1:4])[0]
    t = v[4:7] * 1000
    c = np.array([wh[0] / 2 + v[7] * 100, wh[1] / 2 + v[8] * 100])
    Y = X @ R.T + t
    q = Y[:, :2] / Y[:, 2:]
    r2 = (q**2).sum(1)[:, None]
    return q * (1 + v[9] * r2) * f + c


def camera(X, U, wh, H, f0, free=(0, 0, 0)):
    """X: x,y,z with y toward the player and z up -> right-handed as (x,-y,z)"""
    K = np.array([[f0, 0, wh[0] / 2], [0, f0, wh[1] / 2], [0, 0, 1]])
    best = None
    for fl in (cv2.SOLVEPNP_IPPE, cv2.SOLVEPNP_SQPNP):
        try:
            ok, rv, tv = cv2.solvePnP(X.copy(), U.copy(), K, None, flags=fl)
        except cv2.error:
            continue
        if not ok:
            continue
        v0 = np.r_[f0 / 1000, rv.ravel(), tv.ravel() / 1000, 0, 0, 0]
        idx = np.r_[np.arange(7), [7 + i for i in range(3) if free[i]]].astype(int)

        def res(p):
            v = v0.copy()
            v[idx] = p
            return np.r_[(project(v, X, wh, free) - U).ravel(), 0.02 * v[7:9] * 100 * np.array(free[:2])]

        s = least_squares(res, v0[idx], loss="soft_l1", f_scale=1.0, max_nfev=300)
        if best is None or s.cost < best[0]:
            v = v0.copy()
            v[idx] = s.x
            best = (s.cost, v)
    return best[1]


def run(pic, hand, scale=1, rounds=((4, 0.3), (2, 0.4), (1.2, 0.45), (0.8, 0.45)), f0=None, free=(0, 0, 0), verbose=True):
    im = cv2.imread(RAW + "photo/" + pic)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    wh = (im.shape[1], im.shape[0])
    A = np.array([h[0] for h in hand], float)
    B = np.array([h[1] for h in hand], float) * scale
    H, _ = cv2.findHomography(A, B, 0)
    print("hand marks off px", np.hypot(*(ap(H, A) - B).T).round(1).tolist()) if verbose else 0
    for rng, thr in rounds:
        Gp = gm(warp(g, H))
        src = []
        dst = []
        sc = []
        for x, y, w, d in PRINT:
            m = match(Gp, x, y, w, d, rng)
            if m and m[2] > thr:
                src.append((x, y))
                dst.append(ap(H, [(x + m[0], y + m[1])])[0])
                sc.append(m[2])
        src = np.array(src)
        dst = np.array(dst)
        H2, ok = cv2.findHomography(src, dst, cv2.RANSAC, 3.0 * wh[0] / 2000)
        ok = ok.ravel() > 0
        e = np.hypot(*(ap(H2, src) - dst).T)
        H = H2
        if verbose:
            print(f"  round {rng}: {len(src)} patches, {ok.sum()} kept, med {np.median(e[ok]):.2f} px")
    src, dst = src[ok], dst[ok]
    return dict(im=im, g=g, wh=wh, H=H, src=src, dst=dst)
