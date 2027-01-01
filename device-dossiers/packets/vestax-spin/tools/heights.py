import numpy as np
from scipy.optimize import least_squares

D = 241.8
# name, y (depth) , v rear, v front(None if unseen)
M = [
    ("foot", 20, 155.9, 152.6, 20),
    ("bottom", 25, 149.75, 146.12, 25),
    ("frame_low", 0, 82.1, 79.95, 0),
    ("frame_top", 0.8, 66.0, 64.05, 0.8),
    ("rim_top", 147.4, 51.3, 48.07, 94.4),
    ("rim_low", 147.4, 63.0, 59.6, 94.4),
    ("plate_top", 147.4, 47.6, 45.0, 94.4),
    ("knob", 19.6, 25.5, 30.4, 222.2),
    ("tempo", 37.4, 38.0, None, 0),
    ("cross", 219.9, 40.05, 32.05, 21.9),
    ("ch", 153.8, 37.9, 33.7, 88),
    ("eq", 60, 39.95, 41, 181.8),
]
names = [m[0] for m in M]


def F(r, v, dy):
    return r


def res(p):
    Vr, zr, Vf, zf, sr, sf = p[:6]
    z = dict(zip(names, p[6:]))
    o = []
    for n, yr, vr, vf, yf in M:
        o.append(Vr - Fr * (z[n] - zr) / (Dr + yr) - vr)
        if vf:
            o.append(Vf - Ff * (z[n] - zf) / (Df + yf) - vf)
    o.append(10 * z["foot"])
    return np.array(o + [(sr) * 0.1, (sf) * 0.1])


for Dr, Df in ((1679, 1652), (1600, 1600), (1750, 1750)):
    Fr = 2.3764 * (Dr + 15.4)
    Ff = 2.3556 * (Df + 15.4)
    s = least_squares(res, np.r_[100, 30, 100, 30, 0, 0, np.linspace(0, 50, len(M))])
    z = dict(zip(names, s.x[6:].round(2)))
    print(
        Dr,
        Df,
        "cam z",
        s.x[1].round(1),
        s.x[3].round(1),
        z,
        "res",
        np.abs(s.fun[:-3]).mean().round(2),
        np.abs(s.fun[:-3]).max().round(2),
    )
    print("  above frame top:", {k: round(float(v - z["frame_top"]), 2) for k, v in z.items()})
    # foot x
    for w, F_, D_, a, b in (
        ("rear", Fr, Dr, (106.96, 152.74), (748.9, 794.06)),
        ("front", Ff, Df, (107.9, 153.04), (742.09, 787.15)),
    ):
        U0 = 449.7 if w == "rear" else (31.11 + 865.01) / 2
        for yy in (30,):
            print(
                "  foot",
                w,
                [round((q - U0) * (D_ + yy) / F_, 1) for q in a + b],
                "dia",
                round((a[1] - a[0]) * (D_ + yy) / F_, 2),
                round((b[1] - b[0]) * (D_ + yy) / F_, 2),
            )
    if (Dr, Df) == (1679, 1652):
        p = s.x
        for v in (113.5, 113, 102, 124.5, 89.5, 136.5):
            print("front panel z of v", v, round(p[3] - (v - p[2]) * (Df + 8.65) / Ff, 2))
        zr = lambda v, y=9.0: round(p[1] - (v - p[0]) * (Dr + y) / Fr, 2)
        import json

        json.dump(
            dict(Vr=p[0], zr=p[1], Fr=Fr, Dr=Dr, Vf=p[2], zf=p[3], Ff=Ff, Df=Df),
            open("/home/user/raw/vestax-spin/work/straight.json", "w"),
        )
        print("rear v for z 16.05, 15.07", [round(p[0] - (z - p[1]) * Fr / (Dr + 9), 1) for z in (16.05, 15.07, 26.8, 6)])
