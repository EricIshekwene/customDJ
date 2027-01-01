import numpy as np
from scipy.optimize import least_squares

# unknown heights above desk
Z = dict(ct=25.5, cb=2.5, vt=24.3, vb=2.5, pt=28, pk=26, kt=26, kn=34)
zn = list(Z)
H = lambda q: {k: q[i] for i, k in enumerate(zn)}
KX = [196.78, 225.725, 254.79, 283.7]


def rear_obs(h, rb):
    o = []
    a = lambda X, Y, z, u=None, v=None, w=1: o.append((X, Y, z, u, v, w))
    a(0, 0.6, 14, 1121.39)
    a(306, 0.6, 14, 62.75)
    for X, u in (
        (44.55, 964.55),
        (79.12, 846.6),
        (113.62, 728.36),
        (148.11, 610.5),
        (175.74, 515.81),
        (141.31, 633.8),
        (106.82, 752.4),
        (72.25, 870.4),
    ):
        a(X, 11, h["pt"] - 1, u)
    a(72.25, 45.6, h["pt"] - 1, 865.3)
    a(148.11, 45.6, h["pt"] - 1, 615.2)
    for X, u in zip(KX[::-1], (123.68, 222.79, 321.68, 421.01)):
        a(X + rb, 23.32, 24, u)
    for X, u in zip(KX[::-1], (196.5, 290.65, 386.3, 481.37)):
        a(X - rb, 57.91, 24, u)
    a(304.5, 1.6, h["ct"], None, 568.19)
    a(1.5, 1.6, h["ct"], None, 569.24)
    a(304.5, 1.6, h["cb"], None, 639.53)
    a(1.5, 1.6, h["cb"], None, 640.44)
    a(230, 1.5, h["vb"], None, 640.6)
    a(160, 1.5, h["vb"], None, 641.24)
    a(120, 1.5, h["vb"], None, 640.99)
    a(75, 1.5, h["vb"], None, 640.2)
    for X, v in zip(KX[::-1], (535.94, 535.98, 537.24, 536.44)):
        a(X, 23.32 - 5.9, h["kn"], None, v, 0.5)
    for X, v in zip(KX[::-1], (537.8, 537.98, 538.45, 539.59)):
        a(X - 3, 57.91 - 5, h["kn"], None, v, 0.5)
    for X, v in ((127, 559.41), (92, 559.25), (58, 559.99), (162, 559.85)):
        a(X, 10.5, h["pt"], None, v)
    for X, v in ((127, 566.25), (92, 565.51), (58, 566.2), (162, 566.76)):
        a(X, 9.5, h["pk"], None, v)
    a(29, 45.5, h["kt"], None, 566.72)
    a(14, 45.5, h["kt"], None, 566.36)
    a(230, 3.5, h["vt"], None, 572.44)
    a(75, 3.5, h["vt"], None, 572.0)
    a(130, 3.5, h["vt"], None, 572.4)
    a(292, 14, 0, None, 649.0)
    a(14, 14, 0, None, 648.7)
    return o


def end_obs(h, rb):
    o = []
    a = lambda X, Y, z, u=None, v=None, w=1: o.append((X, Y, z, u, v, w))
    a(0.6, 1.07, 14, 290.33)
    a(0.6, 80.85, 14, 902.15)
    a(46, 9.46, h["pt"] - 1.3, 376.9)
    a(46, 37.26, h["pt"] - 1.3, 572.4)
    a(46, 44.08, h["pt"] - 1.3, 622.1)
    a(1.5, 40, h["ct"], None, 516.35)
    a(1.5, 72, h["ct"], None, 517.1)
    a(1.5, 40, h["cb"], None, 690.54)
    a(1.5, 72, h["cb"], None, 690.53)
    a(46, 20, h["pt"], None, 505.8)
    a(46, 31, h["pt"], None, 505.4)
    a(46, 50, h["pt"], None, 504.6)
    a(46, 60, h["pt"], None, 504.5)
    a(10, 64, h["kt"], None, 509.47)
    a(191, 23, h["kn"], None, 485.43, 0.7)
    a(191, 58, h["kn"], None, 486.2, 0.7)
    a(14, 14, 0, None, 708.6, 0.7)
    a(14, 67, 0, None, 708.8, 0.7)
    return o


KY = [1.0]


def proj(c, X, Y, z, kind):
    f, D, c0, p0, cv, zc, roll, tilt = c
    d, l = (D + Y, -(X - p0)) if kind == "r" else (D + X, (Y - p0))
    s = f / d
    u = s * l
    v = -s * (z - zc) * (KY[0] if kind == "e" else 1)
    return c0 + u - roll * v, cv + v + roll * u, s


def res(q, full=False):
    h = H(q)
    rb = q[8]
    KY[0] = q[25]
    out = []
    tab = []
    for kind, c, obs in (("r", q[9:17], rear_obs(h, rb)), ("e", q[17:25], end_obs(h, rb))):
        for X, Y, z, u, v, w in obs:
            pu, pv, s = proj(c, X, Y, z, kind)
            if u is not None:
                out.append(w * (pu - u))
                tab.append((kind, "u", X, Y, round(z, 1), round((pu - u) / s, 3)))
            if v is not None:
                out.append(w * (pv - v))
                tab.append((kind, "v", X, Y, round(z, 1), round((pv - v) / s, 3)))
    if full:
        return tab
    out += [(q[9 + 7]) * 10, (q[17 + 7]) * 10, (q[9] / q[10] - 3.45) * 0, 0.02 * (q[9 + 4] - 600), 0.02 * (q[17 + 4] - 600)]
    return np.array(out)


q0 = list(Z.values()) + [8.05] + [3.46 * 800, 800, 700, 120, 600, 15, 0, 0] + [7.6 * 560, 560, 650, 45, 600, 15, 0, 0] + [1.1]
r = least_squares(res, q0, x_scale=np.maximum(np.abs(q0), 0.01), loss="soft_l1", f_scale=0.6, max_nfev=5000)
J = r.jac
cov = np.linalg.pinv(J.T @ J) * 0.25
print({k: (round(v, 2), round(cov[i, i] ** 0.5, 2)) for i, (k, v) in enumerate(H(r.x).items())}, "rb", r.x[8].round(2))
print(r.x[9:17].round(3))
print(r.x[17:].round(3))
for t in res(r.x, True):
    print(*t)
