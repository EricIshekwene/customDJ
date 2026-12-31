# ---- helpers: outlines that several pieces share ------------------------------------------------------------------------------
W2, D2 = WF / 2, DF / 2
sin, cos = (lambda a: math.sin(math.radians(a))), (lambda a: math.cos(math.radians(a)))
rr = lambda pts: [[round(float(a), 2), round(float(b), 2)] for a, b in pts]
steps = lambda a, b, n: [a + (b - a) * i / n for i in range(n + 1)]
WHITE, LIGHT, DARK = "#e6e6e6", "#c2c2c2", "#141414"  # white print, light grey fields, letters in those fields
MILK, SILVER = "#e4e2da", "#c4c5c8"
RED, AMB, WHT, GRN, BLU, RINGAMB = "#e0282c", "#ff9a10", "#f0f0f0", "#46fb59", "#3a8cff", "#fd9e00"

# half outline of the unit seen from the front, bottom to top (left side; heights above the desk)
END = rr(
    [(28.2 - 10 * sin(t), 12.3 - 10 * cos(t)) for t in steps(0, 35.75, 5)]
    + [(4 - 4 * cos(t), 22.35 - 4 * sin(t)) for t in steps(54.25, 0, 6)]
)
EDGE = rr([(2 - 2 * cos(t), HF - 2 + 2 * sin(t)) for t in steps(0, 90, 6)])
BASE = rr(
    [(28.2 - 10.3 * sin(t), 12.3 - 10.3 * cos(t)) for t in steps(0, 35.75, 5)] + [(2.36, 18.21), (2.36, 19.2)]
)  # bottom case, 0.3 outside of the walls
PAN0 = rr(
    [
        (28.36, 7.30),
        (26.7, 7.55),
        (25.15, 8.34),
        (6.01, 22.11),
        (5.25, 22.98),
        (4.97, 24.15),
        (4.97, 46.50),
        (5.41, 47.57),
        (6.47, 48.01),
    ]
)  # outer line of the sunk wall panel
PAN1 = rr(
    [
        (28.20, 8.80),
        (27.1, 8.96),
        (26.16, 9.46),
        (6.68, 23.48),
        (6.56, 23.65),
        (6.48, 23.89),
        (6.48, 46.00),
        (6.63, 46.35),
        (6.98, 46.50),
    ]
)  # its inner line


def whole(half):
    """left half [x from the left end, z] -> closed outline round the middle of the unit"""
    return rr([(x - W2, z) for x, z in half] + [(W2 - x, z) for x, z in half[::-1]])


mixed = lambda a, b, t: rr([(p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t) for p, q in zip(a, b)])
CUTC = 1.25
PLANXY = rr(
    [
        (-W2 + CUTC, -D2),
        (W2 - CUTC, -D2),
        (W2, -D2 + CUTC),
        (W2, D2 - CUTC),
        (W2 - CUTC, D2),
        (-W2 + CUTC, D2),
        (-W2, D2 - CUTC),
        (-W2, -D2 + CUTC),
    ]
)
SIDEYZ = rr([(-D2, 2.3), (D2, 2.3), (D2, HF - CUTC), (D2 - CUTC, HF), (-D2 + CUTC, HF), (-D2, HF - CUTC)])


def flutes(r, z0, z1, n=12, wide=2.0, deep=0.4, first=0):
    """n round finger flutes in the side of a knob of radius r (at its ridges)"""
    q = (wide * wide / 4 + deep * deep) / (2 * deep)  # radius of the round cut
    at = r - deep + q
    return [
        dict(
            cyl=[round(2 * q, 2), round(z1 - z0, 2)],
            at=[round(at * sin(first + 360 * k / n), 3), round(-at * cos(first + 360 * k / n), 3), z0],
            cut=True,
        )
        for k in range(n)
    ]


def dome(r, edge, h, n=6):
    """low dome: upright to edge, then a round top"""
    return rr(
        [(0.0, 0.0), (r, 0.0), (r, edge)]
        + [(r * cos(t), edge + (h - edge) * sin(t)) for t in steps(12, 78, n)]
        + [(0.3, h), (0.0, h)]
    )[1:-1]


def dish(r_in, r_out, r_hole, deep, lip=0.8, up=0.0):
    """black ring that stands in a hole of the plate and falls toward the key in its middle; base = 2.5 mm below the top face"""
    return rr(
        [
            (r_hole, 0.0),
            (r_out, 0.0),
            (r_out, 2.5 + up),
            (r_out - lip, 2.5 + up),
            (r_in, 2.5 - deep),
            (r_hole, 2.5 - deep - 0.3),
            (r_hole, 0.0),
        ]
    )
