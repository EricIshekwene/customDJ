import sys

sys.path.insert(0, "/home/user/raw/akai-amx/tools")
from hts import *
from scipy.optimize import least_squares

S = 2006 / 2000 / 1.32
px = lambda u, v: (240 + u * S, 260 + v * S)
M = [
    (45.14, 228.11, 0, 697, 505),
    (45.14, 247.06, 0, 672, 592),
    (87.91, 228.11, 0, 1312, 505),
    (87.91, 247.06, 0, 1336, 592),
    (38.44, 237.6, 0, 598, 545),
    (94.56, 237.6, 0, 1413, 547),
    (11.63, 218.26, 0, 281, 463),
    (121.33, 218.26, 0, 1724, 464),
]
q = np.array([px(m[3], m[4]) for m in M])
X = np.array([[m[0], m[1], -m[2]] for m in M], float)
print("bundle cam residual px", (proj(np.array(B["front"]), X) - q).round(1).tolist())
L = json.load(open(R + "work/pts-front.json"))
X2 = np.array([[a[0], a[1], -(a[2] - 30)] for a, b in L])
q2 = np.array([b for a, b in L], float)
print("bundle on pts", (proj(np.array(B["front"]), X2) - q2).round(1).tolist())
XA = np.vstack([X, X2])
QA = np.vstack([q, q2])
for free in (False, True):
    p0 = np.array(B["front"])

    def f(p):
        p = p.copy()
        if not free:
            p[7] = 0
        return np.r_[(proj(p, XA) - QA).ravel(), (p[8] - 1000) / 60, (p[9] - 612) / 60]

    o = least_squares(f, p0, x_scale="jac", loss="soft_l1")
    r = proj(o.x, XA) - QA
    print("k1 free", free, o.x.round(3), "rms", np.sqrt((r**2).sum(1).mean()).round(2), r.round(1).tolist())
B["front"] = o.x.tolist()
print("ticks/slot in flat (top plane):")
H = np.array(json.load(open(R + "work/planes.json"))["flat"]["H"])
Hi = np.linalg.inv(H)
pl = lambda u, v: ((lambda q: (q[:2] / q[2]).round(2).tolist())(Hi @ [u, v, 1]))
print([pl(u, 1000) for u in (820, 987)])
for nm, uv, fx in (
    [
        ("curve end", (370, 872), dict(y=262.6)),
        ("curve end if 9.5 long", (370, 872), dict(y=261.5)),
        ("curve at wall", (403, 827), dict(y=252)),
        ("jack", (1595, 827), dict(y=252)),
        ("jack L", (1553, 828), dict(y=252)),
        ("jack R", (1637, 828), dict(y=252)),
        ("seam", (1000, 912), dict(y=252)),
        ("band", (1000, 945), dict(y=252)),
        ("AKAI TL", (516, 777), dict(y=252)),
        ("AKAI BR", (890, 893), dict(y=252)),
        ("ser TL", (1125, 790), dict(y=252)),
        ("ser BR", (1502, 880), dict(y=252)),
    ]
    + [(f"s{i}", px(*c), dict(h=0)) for i, c in enumerate(((411, 547), (530, 546), (1471, 548), (1596, 548)))]
    + [
        ("stTL", px(1738, 492), dict(h=0)),
        ("stBR", px(1955, 602), dict(h=0)),
        ("swbtn", px(1018, 460), dict(h=1.5)),
        ("mid tick L", px(996, 540), dict(h=0)),
        ("mid tick R", px(1013, 540), dict(h=0)),
    ]
):
    print(nm, on("front", *uv, **fx))
for yc in (201, 203, 205):
    print(
        "left cap",
        yc,
        "bottom",
        round(h_at("front", 22.4, yc + 6.4, 585), 2),
        "top f",
        round(h_at("front", 22.4, yc + 4, 457), 2),
        "top r",
        round(h_at("front", 22.4, yc - 4, 441), 2),
    )
for yc in (170, 171, 173):
    print(
        "right cap",
        yc,
        "bottom",
        round(h_at("front", 110.55, yc + 6.4, 521), 2),
        "top f",
        round(h_at("front", 110.55, yc + 4, 405), 2),
        "top r",
        round(h_at("front", 110.55, yc - 4, 391), 2),
    )
print("xcap low", round(h_at("front", 80, 247.6, 697), 2), "top", round(h_at("front", 80, 246.5, 526), 2))
