"""fits the lean of the rear and of the front wall to the outline of the case in both photos of the ends"""

from ends import *
from scipy.optimize import least_squares
from scipy.interpolate import PchipInterpolator

R.update(pickle.load(open(RAW + "work/ends.pkl", "rb")))
SIDE = [
    [24.0, 2.6],
    [20.0, 2.95],
    [15.55, 3.5],
    [12.25, 4.5],
    [10.35, 5.65],
    [8.95, 6.8],
    [7.75, 7.9],
    [6.85, 9.0],
    [5.85, 10.1],
    [4.85, 11.25],
    [4.15, 12.35],
    [3.55, 14.7],
    [2.35, 19.1],
    [0.95, 23.5],
    [0, 30.2],
]
sz = np.array([b for a, b in SIDE])
si = np.array([a for a, b in SIDE])
ends = PchipInterpolator(sz, si)
Zs = np.r_[np.arange(2.6, 8, 0.4), np.arange(8, 30.3, 1.2)]
KN = np.array([2.6, 3.6, 5.2, 7.5, 11, 16, 23, 30.2])


def outline(z, ir, if_, ie):
    x0, x1 = 1.25 + ie, 352.75 - ie
    y0, y1 = 1.25 + ir, 240.3 - if_
    r = 14.0
    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        t = np.radians(np.linspace(a0, a0 + 90, 10))
        pts.append(np.c_[cx + r * np.cos(t), cy + r * np.sin(t)])
    p = np.concatenate(pts)
    return np.c_[p[:, 0], -p[:, 1], np.full(len(p), z - 37.4)]


def edges(n):
    """dark case against the light table: x of the left and of the right edge in each row"""
    g = cv2.GaussianBlur(R[n]["g"], (0, 0), 0.8).astype(float)
    out = []
    U = project(R[n]["v"], np.array([[177, -120.0, 0.0]]), R[n]["wh"], V[n][4])[0]
    for v in range(*ROW[n]):
        row = g[v]
        c = int(600)
        dark = np.median(row[c - 100 : c + 100])
        xl = c
        while xl > 3 and row[xl] < LIM:
            xl -= 1
        xr = c
        while xr < len(row) - 3 and row[xr] < LIM:
            xr += 1
        fl = xl + (row[xl] - LIM) / (row[xl] - row[xl + 1] + 1e-6)
        fr = xr - (row[xr] - LIM) / (row[xr] - row[xr - 1] + 1e-6)
        out.append((v, fl, fr))
    return np.array(out)


ROW = dict(endl=(664, 728), endr=(645, 716))
LIM = 95


def hullrow(n, ir, if_, rows):
    L = np.full(len(rows), 1e9)
    Rr = np.full(len(rows), -1e9)
    for z, a, b in zip(Zs, ir(Zs), if_(Zs)):
        P = project(R[n]["v"], outline(z, a, b, ends(z)), R[n]["wh"], V[n][4])
        P = np.r_[P, P[:1]]
        for p, q in zip(P, P[1:]):
            lo, hi = (p, q) if p[1] < q[1] else (q, p)
            m = (rows >= lo[1]) & (rows <= hi[1])
            if m.any() and hi[1] > lo[1]:
                x = lo[0] + (rows[m] - lo[1]) / (hi[1] - lo[1]) * (hi[0] - lo[0])
                L[m] = np.minimum(L[m], x)
                Rr[m] = np.maximum(Rr[m], x)
    return L, Rr


if __name__ == "__main__":
    ob = {n: edges(n) for n in E}
    for n in ob:
        print(n, ob[n][::8].round(1).tolist())

    def res(p, full=False):
        ir = PchipInterpolator(KN, np.r_[p[:7], 0])
        if_ = PchipInterpolator(KN, np.r_[p[7:14], 0])
        o = []
        for n in E:
            L, Q = hullrow(n, ir, if_, ob[n][:, 0])
            s = 1 if n == "endl" else -1  # endl: rear at the left
            m = L < 1e8
            d = np.r_[(L - ob[n][:, 1])[m], (Q - ob[n][:, 2])[m]]
            o.append(np.clip(d, -15, 15) * R[n]["mm"])
        a = np.concatenate(o)
        return (
            a
            if full
            else np.r_[
                a,
                0.15 * np.minimum(np.diff(-np.r_[p[:7], 0]), 0),
                0.15 * np.minimum(np.diff(-np.r_[p[7:14], 0]), 0),
                0.02 * (p - p0),
            ]
        )

    p0 = np.tile([18, 14, 10.5, 7.8, 5, 3.2, 1.2], 2).astype(float)
    s = least_squares(res, p0, loss="soft_l1", f_scale=0.4, diff_step=0.02, max_nfev=25)
    e = res(s.x, True)
    print("rms before %.2f after %.2f mm" % (np.sqrt((res(p0, True) ** 2).mean()), np.sqrt((e**2).mean())))
    print("z   ", KN.tolist())
    print("rear ", s.x[:7].round(1).tolist())
    print("front", s.x[7:].round(1).tolist())
