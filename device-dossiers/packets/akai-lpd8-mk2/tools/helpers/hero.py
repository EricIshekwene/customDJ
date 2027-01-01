import cv2, numpy as np, glob, json, sys
from scipy.optimize import least_squares

R = "/home/user/raw/akai-lpd8-mk2/"
top = cv2.imread(glob.glob(R + "photo/builder*")[0])
S = 5.724
# top photo px -> panel mm: from dots.py
A = np.array([[5.72375701, -0.00438898, 122.930820 - 0.5], [0.00815130, 5.72431912, 390.349353 - 0.5]])


def warp_top(pp=8):  # flatten top to mm grid at 8 px/mm
    M = A @ np.array([[1 / pp, 0, 0], [0, 1 / pp, 0], [0, 0, 1]])
    return cv2.warpAffine(top, M, (306 * pp, 82 * pp), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP)


flat = cv2.cvtColor(warp_top(), cv2.COLOR_BGR2GRAY)
SM = [(191.32, 33.13), (220.29, 33.13), (249.33, 33.13), (278.3, 33.13)]
DD = [
    (191.32, 33.13),
    (202.23, 33.1),
    (220.29, 33.13),
    (231.24, 33.1),
    (249.33, 33.13),
    (260.24, 33.1),
    (278.3, 33.13),
    (289.21, 33.1),
]
DD = DD + [(x, y + 34.55) for x, y in DD]
TX = {
    "AKAI": (7.2, 7.9, 38.7, 17.2),
    "LPD8": (7.2, 19.2, 38.8, 28.8),
    "PROG": (7, 57.2, 21, 59.2),
    "NOTE": (26, 42.2, 32, 44),
    "CC": (27, 57.2, 31, 59.2),
    "PROGRAM": (8.4, 42.2, 20, 44),
    "PAD1": (45, 41, 52, 43),
    "PROG4": (167, 41, 175.5, 43),
    "PROG1": (64, 41, 72, 43),
    "PROG2": (98.5, 41, 106.6, 43),
    "PROG3": (133, 41, 141, 43),
}


def dots(im, guess, r=9):
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(float)
    out = []
    for x, y in guess:
        x0, y0 = int(x) - r, int(y) - r
        s = g[y0 : y0 + 2 * r + 1, x0 : x0 + 2 * r + 1]
        b = np.median(s)
        m = np.clip(s - b - 20, 0, None)
        n, l = cv2.connectedComponents((m > 25).astype(np.uint8))
        best = max(range(1, n), key=lambda k: m[l == k].sum()) if n > 1 else None
        if best is None:
            out.append((np.nan, np.nan))
            continue
        mk = cv2.dilate((l == best).astype(np.uint8), np.ones((3, 3))) * m
        yy, xx = np.mgrid[: mk.shape[0], : mk.shape[1]]
        out.append(((mk * xx).sum() / mk.sum() + x0, (mk * yy).sum() / mk.sum() + y0))
    return np.array(out)


def marks(im, guess, rounds=3, names=TX):
    P = np.array(DD)
    Q = dots(im, guess)
    ok = ~np.isnan(Q[:, 0])
    P, Q = P[ok], Q[ok]
    H, _ = cv2.findHomography(P, Q, cv2.RANSAC, 2.0)
    pp = 8
    TP, TQ = [], []
    g = im
    for it in range(rounds):
        W = cv2.warpPerspective(
            g, H @ np.diag([1 / pp, 1 / pp, 1.0]), (306 * pp, 82 * pp), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP
        )
        W = cv2.cvtColor(W, cv2.COLOR_BGR2GRAY)
        TP, TQ = [], []
        for n in names:
            x0, y0, x1, y1 = TX[n]
            m = (24, 16, 8)[it] if it < 3 else 8
            t = flat[int(y0 * pp) : int(y1 * pp), int(x0 * pp) : int(x1 * pp)]
            w = W[max(0, int(y0 * pp) - m) : int(y1 * pp) + m, max(0, int(x0 * pp) - m) : int(x1 * pp) + m]
            c = cv2.matchTemplate(w, t, cv2.TM_CCOEFF_NORMED)
            _, v, _, (mx, my) = cv2.minMaxLoc(c)
            ox = int(x0 * pp) - max(0, int(x0 * pp) - m)
            oy = int(y0 * pp) - max(0, int(y0 * pp) - m)

            def sub(a, b, c0):
                d = a - 2 * b + c0
                return 0 if d == 0 else 0.5 * (a - c0) / d

            dx = mx + (sub(c[my, mx - 1], v, c[my, mx + 1]) if 0 < mx < c.shape[1] - 1 else 0) - ox
            dy = my + (sub(c[my - 1, mx], v, c[my + 1, mx]) if 0 < my < c.shape[0] - 1 else 0) - oy
            if it == rounds - 1:
                print("   ", n, round(float(v), 2), round(dx / pp, 2), round(dy / pp, 2))
            if v < 0.6:
                continue
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            q = H @ np.array([cx + dx / pp, cy + dy / pp, 1])
            TP.append((cx, cy))
            TQ.append(q[:2] / q[2])
        H, _ = cv2.findHomography(np.vstack([P, TP]), np.vstack([Q, TQ]), cv2.RANSAC, 1.5)
    return np.vstack([P, TP]), np.vstack([Q, TQ]), H


def solve(P, Q, shape, freepp=False, k1=False, f0=None):
    h, w = shape[:2]
    best = None
    X = np.c_[P - [153, 40.6], np.zeros(len(P))]
    for f in ([f0] if f0 else [1500, 3000, 6000]):
        K = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1.0]])
        ok, r, t = cv2.solvePnP(X, Q, K, None)

        def fun(q):
            K = np.array([[q[6], 0, w / 2 + q[7]], [0, q[6], h / 2 + q[8]], [0, 0, 1.0]])
            p, _ = cv2.projectPoints(X, q[:3], q[3:6], K, np.array([q[9], 0, 0, 0, 0]))
            e = (p[:, 0] - Q).ravel()
            return np.r_[e, (q[7:9] * (0 if freepp else 100)), q[9] * (0 if k1 else 1e4)]

        q = least_squares(
            fun,
            np.r_[r.ravel(), t.ravel(), f, 0, 0, 0],
            x_scale=np.r_[0.1, 0.1, 0.1, 10, 10, 100, 100, 10, 10, 0.1],
            loss="soft_l1",
            max_nfev=3000,
        )
        if best is None or q.cost < best.cost:
            best = q
    q = best.x
    e = best.fun[: 2 * len(P)].reshape(-1, 2)
    print(
        "f",
        q[6].round(1),
        "pp",
        q[7:9].round(1),
        "k1",
        q[9].round(4),
        "rms px",
        (e**2).sum(1).mean() ** 0.5,
        "max",
        np.abs(e).max(),
    )
    return q, (h, w)


def project(q, sh, X):
    X = np.atleast_2d(X).astype(float)
    h, w = sh
    Y = np.c_[X[:, 0] - 153, X[:, 1] - 40.6, -X[:, 2]]  # z up from panel: y down x right => z into desk; height is -z
    K = np.array([[q[6], 0, w / 2 + q[7]], [0, q[6], h / 2 + q[8]], [0, 0, 1.0]])
    p, _ = cv2.projectPoints(Y, q[:3], q[3:6], K, np.array([q[9], 0, 0, 0, 0]))
    return p[:, 0]


G = {
    "gearnews_akai-lpd8-angle.jpg": [
        (981, 309),
        (1020, 303),
        (1081, 297),
        (1119, 291),
        (1177, 289),
        (1213, 281),
        (1269, 275),
        (1303, 270),
        (1047, 434),
        (1087, 429),
        (1149, 416),
        (1186, 411),
        (1243, 401),
        (1280, 396),
        (1338, 388),
        (1372, 383),
    ],
    "energyson_lpd8-mk2_1c7814.png": [
        (692, 581),
        (727, 588),
        (788, 600),
        (824, 608),
        (885, 622),
        (922, 630),
        (985, 643),
        (1022, 652),
        (654, 695),
        (690, 703),
        (749, 717),
        (786, 727),
        (847, 740),
        (886, 749),
        (948, 763),
        (988, 773),
    ],
}


def load(n):
    return cv2.imread(R + "photo/" + n)


if __name__ == "__main__":
    for n, g in G.items():
        im = load(n)
        print(n)
        P, Q, H = marks(im, g)
        q, sh = solve(P, Q, im.shape)
        solve(P, Q, im.shape, freepp=True)
        np.savez(R + "work/h_" + n[:8] + n[-8:-4] + ".npz", q=q, sh=sh)
