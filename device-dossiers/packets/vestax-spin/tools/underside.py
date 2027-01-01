import under as u, numpy as np, json
from scipy.optimize import least_squares
import importlib.util, io, contextlib, re

src = open("/home/user/raw/vestax-spin/tools/under2.py").read().split("for n,C,oy,F in")[0]
exec(src)


def blob(im, x, y, r):
    a = im[int(y - r) : int(y + r) + 1, int(x - r) : int(x + r) + 1]
    bg = np.percentile(a, 75)
    lo = a.min()
    w = np.clip((bg + lo) / 2 - a + (bg - lo) * 0.15, 0, None)
    yy, xx = np.mgrid[: a.shape[0], : a.shape[1]]
    return (
        int(x - r) + (w * xx).sum() / w.sum() + 0.5,
        int(y - r) + (w * yy).sum() / w.sum() + 0.5,
        2 * np.sqrt((a < (bg + lo) / 2).sum() / np.pi),
    )


FE = [
    [(238, 137, 36), (1233, 140, 37), (193, 739, 39), (1263, 748, 40)],
    [(192, 167, 43), (1308, 158, 43), (214, 838, 43), (1303, 820, 43)],
]
H = [
    [
        (153, 78),
        (489, 127),
        (1090, 75),
        (1319, 78),
        (121, 441),
        (489, 443),
        (967, 445),
        (1343, 448),
        (727, 564),
        (94, 764),
        (510, 811),
        (936, 815),
        (1361, 777),
    ],
    [
        (87, 97),
        (480, 156),
        (1152, 85),
        (1407, 83),
        (104, 522),
        (504, 518),
        (1007, 510),
        (1401, 505),
        (758, 641),
        (116, 862),
        (547, 893),
        (974, 886),
        (1397, 839),
    ],
]
DI = [
    [
        (681, 152),
        (863, 152),
        (1051, 116),
        (494, 257),
        (1057, 259),
        (156, 630),
        (310, 631),
        (1145, 639),
        (1303, 639),
        (302, 763),
        (1149, 773),
        (141, 807),
        (1312, 821),
    ],
    [
        (696, 185),
        (898, 183),
        (1107, 135),
        (495, 310),
        (1107, 302),
        (165, 723),
        (330, 721),
        (1186, 708),
        (1348, 705),
        (333, 855),
        (1186, 840),
        (172, 905),
        (1347, 884),
    ],
]
LA = [[(555, 331), (906, 334), (904, 499), (552, 494)], [(568, 393), (943, 393), (941, 571), (571, 571)]]
obs = []
cam = []
sil = []
sizes = []
for i, (n, C, oy) in enumerate((("bot1.jpg", A, 30), ("bot3.jpg", B, 60))):
    im = u.load(R + n)
    f = [circ(im, x * s, y * s + oy, r * s) for x, y, r in FE[i]]
    h = [blob(im, x * s, y * s + oy, 11) for x, y in H[i]]
    d = [blob(im, x * s, y * s + oy, 5) for x, y in DI[i]]
    obs.append(np.array([q[:2] for q in f + h + d] + [(x * s, y * s + oy) for x, y in LA[i]]))
    sizes.append([q[2] for q in h + d])
    u.F0, u.FW, u.T0 = (1.9, 1.3)[i], 2000, (0.6, 0.4)[i]
    v, wh, im, r = u.solve(R + n, C)
    cam.append(v)
    # silhouette points
    CC = np.array(C)
    P = []
    for k in range(4):
        a, b = CC[k], CC[(k + 1) % 4]
        dd = (b - a) / np.linalg.norm(b - a)
        nn = np.array([dd[1], -dd[0]])
        for q in np.linspace(0.12, 0.88, 20):
            e = u.edge(im, a + (b - a) * q, nn)
            if e is not None:
                P.append((k, *e))
    sil.append(np.array(P))
    WH = wh
    cam[-1] = v
    sizes[-1].append(wh)
N = len(obs[0])
Z = np.r_[[0] * 4, [-2.6] * (N - 4)]
slope = [4, 7, 8, 11, 13, 16]  # screws near the rim lie on the slope
Z[slope] = -9
W0, D0 = u.W0, u.D0
K = np.array(
    [
        [(354 + W0) / 2, (242 - D0) / 2, u.Z],
        [(354 - W0) / 2, (242 - D0) / 2, u.Z],
        [(354 - W0) / 2, (242 + D0) / 2, u.Z],
        [(354 + W0) / 2, (242 + D0) / 2, u.Z],
    ]
)
whs = [sizes[0][-1], sizes[1][-1]]
pairs = [(0, 1), (2, 3), (4, 7), (8, 11), (9, 10), (13, 16), (14, 15)]


def un(p):
    return p[:7], p[7:14], p[14:].reshape(-1, 2)


def res(p):
    a, b, XY = un(p)
    X = np.c_[XY, Z]
    o = []
    for v, ob, wh, S in zip((a, b), obs, whs, sil):
        o += list(((u.proj(v, X, wh) - ob) / 0.7).ravel())
        c = u.proj(v, K, wh)
        for k in range(4):
            q, w = c[k], c[(k + 1) % 4]
            d = (w - q) / np.linalg.norm(w - q)
            m = S[:, 0] == k
            o += list((S[m][:, 1:] - q) @ np.array([d[1], -d[0]]) / 4)
    o += list((XY[[0, 1, 2, 3], 0] - [313.0, 41, 313, 41]) / 0.3)
    o += [(XY[i, 0] + XY[j, 0] - 354) / 0.8 for i, j in pairs] + [
        (XY[i, 1] - XY[j, 1]) / 0.8 for i, j in pairs if (i, j) != (5, 6)
    ]
    return np.array(o)


X0 = u.back(cam[0], obs[0], -2.6, whs[0])[:, :2]
r = least_squares(res, np.r_[cam[0], cam[1], X0.ravel()], loss="soft_l1")
a, b, XY = un(r.x)
if __name__ == "__main__":
    print("f", a[0] * 1000, b[0] * 1000, "dist", a[6] * 1000, b[6] * 1000)
    e = [np.hypot(*(u.proj(v, np.c_[XY, Z], wh) - ob).T) for v, ob, wh in zip((a, b), obs, whs)]
    names = ["foot"] * 4 + ["screw"] * 13 + ["dimple"] * 13 + ["label"] * 4
    for i in range(N):
        print(
            names[i],
            i,
            XY[i].round(1),
            "miss mm",
            round(float(e[0][i] * a[6] / a[0]), 2),
            round(float(e[1][i] * b[6] / b[0]), 2),
            "dia",
            [round(float(sz[i - 4] * v[6] / v[0]), 1) for sz, v in zip(sizes, (a, b))] if 4 <= i < 30 else "",
        )
    json.dump(dict(names=names, xy=XY.round(2).tolist()), open(R + "under.json", "w"))
