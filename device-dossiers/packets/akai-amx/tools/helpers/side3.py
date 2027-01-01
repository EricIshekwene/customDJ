import numpy as np
from scipy.optimize import least_squares

# y, depth from the right wall, px column
A = [
    (0, 0, 1079.2),
    (252, 0, 27),
    (8.1, 8.1, 1049),
    (243.9, 8.1, 60),
    (17, 16.6, 1000.5),
    (235.2, 16.6, 104.7),
    (262.6, 118, 11.3),
    (-7.1, 14.9, 1101.8),
]


def f(p):
    F, d, u0 = p
    return [u0 - F * (y - 126) / (d + x) - u for y, x, u in A]


o = least_squares(f, [2500, 600, 550])
F, d, u0 = o.x
print("F,d,u0", o.x.round(1), "res", o.fun.round(1), "scale wall", F / d)
s = lambda x: F / (d + x)
for vh in (90, 120, 150, 180, 200):
    zt = (vh - 87.5) / s(2.1)
    print(
        vh,
        {
            n: round((vh - r) / s(x) - zt, 2)
            for n, r, x in [
                ("chamf low", 96, 0),
                ("black low", 159.3, 0),
                ("red top", 162.7, 0),
                ("band low", 174.9, 0),
                ("flat", 198.2, 8.1),
                ("sole", 211.5, 12),
                ("rca axis", 123.7, 14.9),
                ("curve axis", 134, 118),
                ("slot top", 0, 0),
            ]
        },
    )
print("--- joint")
# rows: (depth, row, name)
RO = [(22.5, 14.3, "eq"), (110.6, 22.9, "eq"), (22.5, 31.4, "cap"), (110.6, 37.1, "cap"), (2.1, 87.5, "H")]


def g(p):
    F, d, u0, vh, te, tc = p
    r = [(u0 - F * (y - 126) / (d + x) - u) * 0.35 for y, x, u in A]
    zt = (vh - 87.5) * (d + 2.1) / F
    r += [(vh - F / (d + x) * ({"eq": te, "cap": tc, "H": 0}[n] + zt) - row) for x, row, n in RO]
    r += [(te - 18) / 0.4, (tc - 13.6) / 0.6]
    return r


for d0 in (600, 1500, 3000):
    o = least_squares(g, [4.17 * d0, d0, 553, 150, 18, 13.6])
    F, d, u0, vh, te, tc = o.x
    print(o.x.round(1), "res", o.fun.round(2))
    s = lambda x: F / (d + x)
    zt = (vh - 87.5) / s(2.1)
    print(
        {
            n: round((vh - r) / s(x) - zt, 2)
            for n, r, x in [
                ("chamf low", 96, 0),
                ("black low", 159.3, 0),
                ("red top", 162.7, 0),
                ("band low", 174.9, 0),
                ("flat", 198.2, 8.1),
                ("sole", 211.5, 12),
                ("rca axis", 123.7, 14.9),
                ("curve axis", 134, 118),
                ("xcap top", 24.5, 53),
                ("xcap low", 81, 53),
                ("lock top", 838 / 1.2 / 2.1 * 0 + (838 - 640) * 0.571, 0),
                ("lock bot", (888 - 640) * 0.571, 0),
            ]
        }
    )
    print(
        "lock y",
        [round(126 - (u - u0) / s(0), 2) for u in (586 * 0.571, 608 * 0.571)],
        "xcap y",
        [round(126 - (u - u0) / s(53), 2) for u in (143 * 0.571, 284 * 0.571, 146 * 0.571, 280 * 0.571)],
    )
