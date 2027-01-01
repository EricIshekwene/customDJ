"""Vestax QFO packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("vestax-qfo", raw=os.environ.get("RAW", "/home/user/raw/vestax-qfo"), kit=KIT)
sin, cos, rad = math.sin, math.cos, math.radians
M = lambda n: f"manual/qfo_owners-manual_10092180{n:02d}.webp"
for n, t, tag in (
    (3, "Owner's manual p.3: what is in the box", None),
    (5, "Owner's manual p.5: names of the parts, numbered", None),
    (6, "Owner's manual p.6: names of the parts, front and sides", None),
    (7, "Owner's manual p.7: rear panel drawing", "drw"),
    (8, "Owner's manual p.8: top view drawing", "drw"),
    (9, "Owner's manual p.9: putting the platter on", None),
    (10, "Owner's manual p.10: headshell and cartridge", None),
    (11, "Owner's manual p.11: connections and rating label", None),
    (12, "Owner's manual p.12: tonearm, height and stylus pressure", None),
    (15, "Owner's manual p.15: underside, insulators and strap", "drw"),
    (16, "Owner's manual p.16: specifications", None),
):
    P.source(f"M{n}", M(n), page=n, title=t, tag=tag, tol=1.0 if tag else None)
P.source(
    "TOP", "photo/ytimg_maxresdefault_ff1ca6.jpg", title="Real unit seen almost straight from above in use, video still 1280 px"
)
P.source("LEFT", "photo/ytimg_maxresdefault_7d5c4b.jpg", title="Real unit from the left side, video still 1280 px")
P.source(
    "LEFT2",
    "photo/ytimg_maxresdefault_aeea80.jpg",
    title="Real unit from the left side, second place of the camera, video still 1280 px",
)
P.source(
    "LEFT3",
    "photo/ytimg_maxresdefault_b81b37.jpg",
    title="Real unit from the left side with the original headshell, video still 1280 px",
)
P.source(
    "REAR",
    "photo/ytimg_maxresdefault.jpg",
    title="Real unit from the rear left, rear panel and side visible, video still 1280 px",
)
P.source(
    "HERO",
    "recordcase_1117700573-2897158eac2f2c6f2f.jpg",
    title="Publicity picture, three-quarter view, silver, 500 px (early unit)",
)
P.source("COLL", "audiofanzine_vestax-qfo-29344.jpg", title="Publicity sheet: whole unit and four close-ups (early unit)")
P.source("PROTO", "recordcase_b058eac2f33435e.jpg", title="Prototype with another layout")
P.source("LE1", "djworx_vestax-qfo-le-01.jpg", title="QFO LE, press picture 1")
P.source("LE2", "djworx_vestax-qfo-le-05.jpg", title="QFO LE, press picture 5")
P.source("LE3", "djworx_vestax-qfo-le-09.jpg", title="QFO LE, press picture 9")
P.source("LE4", "djworx_vestax-qfo-le-13.jpg", title="QFO LE, press picture 13")
P.source("STRAP", "djworx_qfostrap.jpg", title="QFO with its strap")
P.source("CASE", "djworx_qfo_in_case.jpg", title="QFO in a carrying case")
VIDEO = "TOP+LEFT+LEFT2+LEFT3"
v3 = lambda v, how="the same mark in the solved video stills", tol=0.4: photo(v, VIDEO, how, tol)
top = lambda v, how="flattened video stills, two or more agree", tol=0.5: photo(v, "TOP+LEFT+LEFT2", how, tol)
man = lambda v, src, how=None, tol=2.0: drw(v, src, how, tol)
R2 = lambda L: [[round(float(a), 2), round(float(b), 2)] for a, b in L]
MX, MY, CX, CY, PX, PY, HD = (
    227.5,
    266.5,
    top(227.4, "middle of record, platter and marks"),
    top(290.0, "middle of record, platter and marks"),
    v3(227.4, "middle of the six ring screws", 0.3),
    v3(71.7, "middle of the six ring screws", 0.3),
    78.0,
)
z = lambda v, src="REAR", how="height against the top face, solved picture; top face 78 above the desk", tol=1.0: photo(
    round(HD + v, 2), src, how, tol
)
at = lambda r, a, c=(227.4, 290.0): (round(c[0] + r * sin(rad(a)), 2), round(c[1] - r * cos(rad(a)), 2))

# ---- outline of the case: straight lines, arcs about the spindle and corner radii; mirror image about x 227.5 -------------
XC, YC, R0 = 227.5, 290.0, 209.0


def _hit(p, d, r, near):
    x, y = p[0] - XC, p[1] - YC
    n = math.hypot(*d)
    d = (d[0] / n, d[1] / n)
    b = x * d[0] + y * d[1]
    q = math.sqrt(b * b - (x * x + y * y - r * r))
    return min(
        ((p[0] + d[0] * s, p[1] + d[1] * s) for s in (-b + q, -b - q)), key=lambda v: math.hypot(v[0] - near[0], v[1] - near[1])
    )


def _line(p, q, o):
    n = math.hypot(q[0] - p[0], q[1] - p[1])
    d = ((q[0] - p[0]) / n, (q[1] - p[1]) / n)
    return (p[0] + d[1] * o, p[1] - d[0] * o), d


def corners(o=0.0):
    r = R0 - o
    to = lambda p, d, k, v: (p[0] + d[0] * (v - p[k]) / d[k], p[1] + d[1] * (v - p[k]) / d[k])
    a, da = _line((158.6, 16.5), (148.3, 90), o)
    b, db = _line((23, 230.6), (8, 233.3), o)
    c, dc = _line((8.9, 347.8), (20.1, 349.7), o)
    e, de = _line((144.9, 487.2), (149.1, 521.4), o)
    return dict(
        A0=to(a, da, 1, o),
        A1=_hit(a, da, r, (148, 97)),
        B0=_hit(b, db, r, (27, 229)),
        B1=to(b, db, 0, o),
        C0=to(c, dc, 0, o),
        C1=_hit(c, dc, r, (27, 350)),
        E0=_hit(e, de, r, (143, 481)),
        E1=to(e, de, 1, 533 - o),
        r=r,
    )


def _round(p, c, q, r, n=7):
    a, b = math.hypot(p[0] - c[0], p[1] - c[1]), math.hypot(q[0] - c[0], q[1] - c[1])
    u, v = ((p[0] - c[0]) / a, (p[1] - c[1]) / a), ((q[0] - c[0]) / b, (q[1] - c[1]) / b)
    th = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1])))
    t = min(r / math.tan(th / 2), 0.95 * a, 0.95 * b)
    r = t * math.tan(th / 2)
    w = math.hypot(u[0] + v[0], u[1] + v[1])
    k = r / sin(th / 2) / w
    m = (c[0] + (u[0] + v[0]) * k, c[1] + (u[1] + v[1]) * k)
    a0 = math.atan2(c[1] + u[1] * t - m[1], c[0] + u[0] * t - m[0])
    d = (math.atan2(c[1] + v[1] * t - m[1], c[0] + v[0] * t - m[0]) - a0 + math.pi) % (2 * math.pi) - math.pi
    return [(m[0] + r * cos(a0 + d * i / n), m[1] + r * sin(a0 + d * i / n)) for i in range(n + 1)]


def _arc(p, q, r, step=4):
    a = math.atan2(p[1] - YC, p[0] - XC)
    d = (math.atan2(q[1] - YC, q[0] - XC) - a + math.pi) % (2 * math.pi) - math.pi
    n = max(2, int(abs(math.degrees(d)) / step))
    return [(XC + r * cos(a + d * i / n), YC + r * sin(a + d * i / n)) for i in range(n + 1)]


def outline(o=0.0, radii=(9.5, 11, 11, 13.5), cc=6.0):
    """the case seen from above, o mm inside the outer edge"""
    g = corners(o)
    R = g["r"]
    k = lambda v: max(v - o, 0.5)
    f = cc + o * 0.6
    a1, a2 = _arc(g["A1"], g["B0"], R), _arc(g["C1"], g["E0"], R)
    L = (
        _round((XC, o), g["A0"], g["A1"], k(radii[0]))
        + _round(g["A0"], g["A1"], a1[2], f, 5)
        + a1[2:-2]
        + _round(a1[-3], g["B0"], g["B1"], f, 5)
        + _round(g["B0"], g["B1"], g["C0"], k(radii[1]))
        + _round(g["B1"], g["C0"], g["C1"], k(radii[2]))
        + _round(g["C0"], g["C1"], a2[2], f, 5)
        + a2[2:-2]
        + _round(a2[-3], g["E0"], g["E1"], f, 5)
        + _round(g["E0"], g["E1"], (XC, 533 - o), k(radii[3]))
    )
    return L + [(2 * XC - x, y) for x, y in reversed(L)]


def tray(rd=148, lobe=45, rec=40):
    """the tray under the case: a disc with three lobes, less four round recesses at the threads for the feet"""
    out = []
    for k in range(0, 360, 4):
        d = (sin(rad(k)), -cos(rad(k)))
        r = rd
        for cx, cy in ((72, 295), (383, 295), (227.5, 473)):
            v = (cx - XC, cy - YC)
            b = v[0] * d[0] + v[1] * d[1]
            q = b * b - (v[0] ** 2 + v[1] ** 2 - lobe**2)
            if q > 0 and b > 0:
                r = max(r, b + math.sqrt(q))
        for fx, fy in FEET:
            v = (fx - XC, fy - YC)
            b = v[0] * d[0] + v[1] * d[1]
            q = b * b - (v[0] ** 2 + v[1] ** 2 - rec**2)
            if q > 0 and b > 0:
                r = min(r, b - math.sqrt(q))
        out.append((XC + r * d[0], YC + r * d[1]))
    return out


mid = lambda L: R2([(x - MX, y - MY) for x, y in L])
FEET = [(102, 163.5), (353, 163.5), (102, 420), (353, 420)]

# ---- body ----------------------------------------------------------------------------------------------------------------
W = pub(455, "M16", "width")
D = photo(
    533.0,
    VIDEO + "+M8",
    "outline in the flattened stills at the scale of the published width; the published 524 is 1.7 % less",
    1.5,
)
H = photo(
    78.0,
    "REAR+M15",
    "top face above the lowest point of the tray, from the rear picture and from the drawing of the underside",
    3.0,
)
P.identity = dict(
    brand="Vestax",
    model="QFO",
    maker="Vestax Corporation",
    category="turntable",
    decks=1,
    mixer_channels=2,
    year_released=pub(2004, "M16", "the manual is dated JUL.2004"),
    status="out of production",
    naming='Show as "in the style of an all-in-one scratch turntable with a mixer"; never as the maker\'s product.',
    colours=["silver"],
)
P.body(
    W,
    D,
    H,
    est(0.0, "without the optional insulators it lies on its tray", 0.5),
    corner_r=top(9.5, "rear corners; side pods 11, front corners 13.5", 1.0),
    published=dict(
        width_mm=W,
        depth_mm=pub(524, "M16", "measured 533"),
        height_mm=pub(130, "M16", "reaches the top of the arm block; the pressure bar stands higher"),
        weight_kg=pub(7.0, "M16"),
    ),
    measured=dict(
        silver_shell_bottom_above_desk_mm=z(-25),
        black_shell_bottom_above_desk_mm=z(-52),
        arm_block_top_above_desk_mm=z(51, VIDEO, tol=3.0),
        overall_height_mm=z(65, VIDEO, "top of the stylus pressure knob, arm at its lowest setting", 3.5),
        edge_crease_inside_outline_mm=top(9.5, tol=1.0),
        widest_level_below_top_mm=photo(9.0, "REAR+LEFT", "line where the rounded edge meets the upright wall", 1.0),
    ),
    feet=dict(count=0, note="four threads for optional insulators", centres_mm=[dict(x=a, y=b) for a, b in FEET]),
    engine=dict(
        body_color="#c4c5c9",
        face_color="#c9cace",
        top_color="#c9cace",
        legend_color="#1a1a1c",
        legend_dim_color="#4a4a4c",
        top_roughness=0.38,
        top_metalness=0.55,
    ),
)
P.materials = [
    dict(
        part="upper shell",
        material="moulded ABS (est)",
        finish="silver metallic paint, fine sparkle",
        color="#c4c5c9",
        src="HERO",
    ),
    dict(part="lower shell and tray", material="moulded resin (est)", finish="black, matt", color="#232326", src="REAR"),
    dict(
        part="fader plates",
        material="aluminium sheet (est)",
        finish="fine satin, lighter than the shell",
        color="#cfd0d2",
        src="HERO",
    ),
    dict(
        part="platter edge",
        material="die-cast aluminium",
        finish="black cone with bright silver bars",
        color="#0e0f14",
        src="COLL",
    ),
    dict(part="arm base ring", material="steel", finish="mirror polish", color="#b4b4b8", src="COLL"),
]
P.specs = dict(
    drive="direct drive, quartz",
    speeds="33 1/3, 45 rpm",
    pitch_range_pct="+-60",
    start_time="0.5 s to 33 1/3 rpm",
    starting_torque="2.7 kgf cm",
    wow_flutter_pct=0.07,
    tonearm="straight arm, dynamic balance",
    stylus_pressure_g="0 to 4.0",
    arm_height_range_mm=9,
    line_in="-10 dBV, 10 kOhm",
    master_out="-10 dBV, 220 Ohm",
    phones="58 mW at 47 Ohm",
    frequency="25 Hz to 25 kHz",
    thd="below 0.01 %",
    signal_to_noise="75 dB or more",
    power="AC 100 V 50/60 Hz, 15 W (Japanese unit)",
    weight_kg=7.0,
)
P.io = [
    dict(panel="rear", what="LINE 2 input, RCA pair", count=1),
    dict(panel="rear", what="MASTER OUT, RCA pair", count=1),
    dict(panel="rear", what="LINE 1 input, RCA pair", count=1),
    dict(panel="rear", what="fixed mains cable", count=1),
    dict(panel="left", what="POWER rocker", count=1),
    dict(panel="left", what="PHONES 2, 3.5 mm", count=1),
    dict(panel="left", what="PHONES LEVEL wheel", count=1),
    dict(panel="right", what="PHONES 1, 6.3 mm", count=1),
    dict(panel="front", what="C.F. CURVE and C.F. REVERSE slide switches", count=2),
    dict(panel="front", what="I.F. REVERSE slide switches in the side pods", count=2),
]
P.check(
    "depth: outline in the stills against the published depth (the manual rounds or leaves out the front slope)",
    533.0,
    524,
    "M16",
    2.0,
)
P.check("height: top of the arm block against the published height", 129.0, 130, "M16", 1.5)
P.check("scale: record on the platter, 12 inch", 301.2, 301.6, VIDEO, 0.5)
P.check(
    "fourth video still, camera solved on 13 other marks: distance between the outer rear right and the outer front left plate screw (four screws kept out, off by 0.2 to 0.8 mm)",
    433.2,
    432.8,
    "LEFT3",
    0.5,
)

# ---- case ----------------------------------------------------------------------------------------------------------------
FIELD = (
    [
        at(r, a, (XC, YC))
        for r, a in (
            (226, 252.8),
            (212, 252.4),
            (200, 251.7),
            (190, 250.9),
            (187, 250.4),
            (184, 249.7),
            (181.5, 248.6),
            (179.5, 247.5),
            (178.3, 246.0),
            (177.0, 244.0),
        )
    ]
    + [at(177.0, a, (XC, YC)) for a in range(240, 215, -4)]
    + [
        at(r, a, (XC, YC))
        for r, a in (
            (177.2, 215.0),
            (178.2, 213.5),
            (179.0, 212.0),
            (181.5, 210.3),
            (184, 209.4),
            (188, 208.5),
            (192, 207.5),
            (200, 206.0),
            (212, 204.6),
            (226, 204.0),
        )
    ]
    + [at(226, a, (XC, YC)) for a in range(208, 252, 4)]
)
CONE = [[178.0, 0.0], [186.0, -2.8], [192.0, -4.6], [209.0, -10.5], [240.0, -21.5], [240.0, 6.0], [178.0, 6.0], [178.0, 0.0]]
BTN = [("quartz", 55.3, 374.8), ("reverse", 70.5, 400.7), ("speed", 89.7, 424.1), ("start", 117.4, 448.0)]


def lean(x, y, deg=19.0):
    n = math.hypot(x - XC, y - YC)
    return ((x - XC) / n * sin(rad(deg)), (y - YC) / n * sin(rad(deg)), cos(rad(deg)))


def on_field(x, y):
    r = math.hypot(x - XC, y - YC)
    L = CONE[:4]
    for (a, p), (b, q) in zip(L, L[1:]):
        if a <= r <= b:
            return p + (q - p) * (r - a) / (b - a)
    return 0.0


s = lambda v: round(v + 25.0, 3)  # height against the top face -> height in the shell piece (its lower edge is 25 below the face)
mir = lambda L: [(455 - x, y) for x, y in L]
stad = lambda w, d, n=8: R2(
    [(w / 2 - d / 2 + d / 2 * cos(rad(a)), d / 2 * sin(rad(a))) for a in [-90 + 180 * i / n for i in range(n + 1)]]
    + [(-w / 2 + d / 2 + d / 2 * cos(rad(a)), d / 2 * sin(rad(a))) for a in [90 + 180 * i / n for i in range(n + 1)]]
)
SWITCH = [
    ("left.phono_line", 53.3, 221.3, 12.7, 5.6, -75.0),
    ("monitor.select", 119.0, 137.0, 17.0, 6.0, -32.5),
    ("deck.pitch_mode", 141.0, 123.5, 17.5, 6.0, -27.5),
    ("master.mute", 337.6, 138.9, 13.0, 6.0, 33.0),
    ("right.phono_line", 402.0, 221.7, 12.7, 5.6, 75.0),
]
PLATE_L = [(11, 239.3), (50.3, 239.3), (50.3, 341.5), (11, 341.5)]


def rounded_poly(L, r, n=5):
    return [q for i in range(len(L)) for q in _round(L[i - 1], L[i], L[(i + 1) % len(L)], r, n)]


XF = [(148.2, 457.0)] + [at(177.8, a, (XC, YC)) for a in range(204, 155, -4)] + [(306.8, 457.0), (299.5, 517.0), (155.5, 517.0)]
XFP = (
    _round(XF[-1], XF[0], XF[1], 4.5, 5)
    + XF[2:-4]
    + _round(XF[-5], XF[-3], XF[-2], 4.5, 5)
    + _round(XF[-3], XF[-2], XF[-1], 6, 5)
    + _round(XF[-2], XF[-1], XF[0], 6, 5)
)
EDGE_IN = [
    [9.5, 0.0],
    [7.0, -1.2],
    [4.6, -2.8],
    [2.5, -4.7],
    [0.9, -6.8],
    [0.2, -8.0],
    [0.0, -9.0],
]  # soft edge: [mm inside the outline, height against the top face]
SLOPE_IN = [[13.5, 0.0], [0.0, -9.0]]  # flat slope along the front


def edge(p, q, prof=EDGE_IN):
    """half space behind the straight edge p to q (its outside lies to the left of p to q as printed on paper with y down), with the soft edge along its top"""
    n = math.hypot(q[0] - p[0], q[1] - p[1])
    nx, ny = (q[1] - p[1]) / n, -(q[0] - p[0]) / n
    c = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    return dict(
        pts=[[-300, s(-25)], [0, s(-25)]] + [[-i, s(h)] for i, h in reversed(prof)] + [[-300, s(0)]],
        d=700,
        turn=round(math.degrees(math.atan2(ny, nx)), 4),
        at=[round(c[0] - MX, 3), round(c[1] - MY, 3), 0],
    )


K0 = corners()
flip = lambda q: (455 - q[0], q[1])


def pod(area, *edges):
    return dict(xy=mid(area), h=9.1, at=[0, 0, 15.9], within=[edge(*e) for e in edges])


rear_l, side_l, front_l = (
    (K0["A1"], K0["A0"]),
    [(K0["B1"], K0["B0"]), (K0["C0"], K0["B1"]), (K0["C1"], K0["C0"])],
    (K0["E1"], K0["E0"]),
)
other = lambda e: (flip(e[1]), flip(e[0]))
near = lambda x0, y0, x1, y1: [(x, y) for x, y in outline() if x0 <= x <= x1 and y0 <= y <= y1]
rear_area = near(150.5, -1, 304.5, 60)
rear_area = (
    [(302, 150), (153, 150)]
    + sorted([q for q in rear_area if q[0] < XC], key=lambda q: -q[1])
    + sorted([q for q in rear_area if q[0] >= XC], key=lambda q: q[1])
)
side_area = [(60, 340), (60, 241)] + [q for q in outline() if q[0] < 21 and 225 < q[1] < 355]
front_area = (
    [(150.0, 440), (305.0, 440)]
    + sorted([q for q in outline() if q[1] > 484 and q[0] > XC], key=lambda q: math.atan2(q[1] - 480, q[0] - XC))
    + sorted([q for q in outline() if q[1] > 484 and q[0] < XC], key=lambda q: math.atan2(q[1] - 480, q[0] - XC))
)
shell = [dict(xy=mid(outline()), h=16.0)] + [
    dict(xy=mid(outline(EDGE_IN[k][0] + 0.5)), h=round(s(EDGE_IN[k][1]) - 15.08, 3), at=[0, 0, 15.0]) for k in range(5)
]
shell += [
    dict(
        rz=[[0, 15.9], [209.0, 15.9]]
        + [[209.0 - i, round(s(h) - (0.04 if h == 0 else 0), 3)] for i, h in reversed(EDGE_IN)]
        + [[0, 24.96]],
        at=[XC - MX, YC - MY, 0],
    )
]
shell += [
    pod(rear_area, rear_l, (K0["A0"], flip(K0["A0"])), other(rear_l)),
    pod(side_area, *side_l),
    pod([flip(q) for q in reversed(side_area)], *[other(e) for e in side_l]),
    pod(front_area, front_l, (flip(K0["E1"]), K0["E1"], SLOPE_IN), other(front_l)),
]
shell += [
    dict(side=[[519.5 - MY, 25.0], [533.4 - MY, 15.7], [545 - MY, 15.7], [545 - MY, 40], [519.5 - MY, 40]], w=260, cut=True)
]
for F in (FIELD, mir(FIELD)):
    shell += [dict(xy=mid(F), h=40, at=[0, 0, s(-10.5)], cut=True)]
for F in (FIELD, mir(FIELD)):
    shell += [
        dict(
            rz=[[0, 14.0], [208.9, 14.0]]
            + [[min(r, 208.9), s(h)] for r, h in reversed(CONE[1:4])]
            + [[178.0, 24.96], [0, 24.96]],
            at=[XC - MX, YC - MY, 0],
            within=dict(xy=mid(F), h=60, at=[0, 0, -10]),
        )
    ]
shell += [
    dict(cyl=[333.6, 80], at=[227.4 - MX, 290 - MY, -20], cut=True),
    dict(cyl=[118.8, 30], at=[227.4 - MX, 71.7 - MY, s(-3.6)], cut=True),
    dict(cyl=[88.4, 80], at=[227.4 - MX, 71.7 - MY, -20], cut=True),
]
for q in (PLATE_L, mir(PLATE_L)):
    shell += [dict(xy=mid(rounded_poly(q, 5.0)), h=20, at=[0, 0, s(-1.5)], cut=True)]
shell += [dict(xy=mid(XFP), h=20, at=[0, 0, s(-1.5)], cut=True)]
for x in (30.5, 424.5):
    shell += [dict(box=[8, 62, 30], at=[x - MX, 289.7 - MY, s(-14)], cut=True)]
shell += [dict(box=[62, 8, 30], at=[226.5 - MX, 495.5 - MY, s(-14)], cut=True)]
for n, x, y in BTN:
    for q in (x, 455 - x):
        shell += [
            dict(
                cyl=[18.3 if n == "start" else 13.6, 20],
                at=[q - MX - 4 * lean(q, y)[0], y - MY - 4 * lean(q, y)[1], s(on_field(q, y)) - 4 * lean(q, y)[2]],
                axis=[round(v, 4) for v in lean(q, y)],
                cut=True,
            )
        ]
for i, x, y, w, d, a in SWITCH:
    shell += [dict(xy=stad(w, d), h=20, at=[x - MX, y - MY, s(-4)], turn=a, cut=True)]
shell += [
    dict(box=[30, 21.5, 30], at=[150.5 - MX + 5, 73.75 - MY, s(-14) - 30], cut=True),
    dict(xy=R2([(-55.5, -20), (55.5, -20), (55.5, 5.0), (-55.5, 5.0)]), h=40, at=[227.5 - MX, -MY + 5, s(-12) - 40], cut=True),
]
P.part(
    "upper_shell",
    "Upper shell, silver",
    "chassis",
    dict(w=W, d=D, h=photo(25.0, "REAR+LEFT", "top face to the line where the black shell begins", 1.0)),
    dims=dict(
        circle_r=top(209.0, "round part, about the spindle"),
        rear_pod_w_rear=top(133.2, "between the corner points at y 0"),
        rear_pod_w_front=top(158.4, "at y 90"),
        side_pod_y0=top(234.7),
        side_pod_y1=top(346.3),
        front_pod_w_front=top(154.0, "at y 533"),
        front_pod_w_rear=top(166.6, "at y 482"),
        rear_corner_r=top(9.5, tol=1),
        side_corner_r=top(11.0, tol=1),
        front_corner_r=top(13.5, tol=1),
        inner_corner_r=top(6.0, "where a pod meets the circle", 1.5),
        edge_run=top(9.5, "the edge is one soft curve from the crease on the top to the upright wall", 1.0),
        edge_drop=photo(9.0, "REAR+LEFT", "soft curve", 1.0),
        front_slope_run=top(13.5, "flat slope along the front, carries the maker logo", 0.8),
        front_slope_drop=photo(9.0, "HERO+LEFT", "flat slope", 1.5),
        well_dia=top(333.6, "round opening for the platter"),
        arm_ring_seat_dia=v3(118.8),
        field_r0=top(178.0, "button fields: here the slope begins"),
        field_slope_deg=v3(19.0, "heights of the eight buttons and six lights", 2.0),
        field_z_at_edge=v3(-10.5, tol=1.0),
        rear_opening_w=man(111.0, "M7"),
        wall=est(3.0, "usual wall of a moulded shell", 1),
        edge_profile=[dict(inside_outline_mm=i, below_top_mm=-h) for i, h in EDGE_IN],
    ),
    profile=dict(
        kind="solids", base="lower edge of the silver shell, 53 above the desk", solids=shell, c="photo", src=VIDEO, tol=0.6
    ),
    look=dict(type="chassis"),
    material="moulded ABS (est)",
    colour="#c4c5c9",
    finish="silver metallic paint, satin; bright line of light along the rounded edge",
    detail=[
        "From above: a circle of 418 mm, cut into by four pods: one at the rear for the tonearm, one on each side for a channel fader, one in front for the crossfader. Left and right are mirror images.",
        "The top is flat inside a crease 9.5 mm from the edge; from there one soft curve goes down to the upright wall. Along the front pod it is a flat slope instead.",
        "Between the side pods and the front pod the top slopes outward by 19 degrees: these two fields carry the buttons. They end at the pods in soft steps with a large curve (about 15 mm) toward the platter; in the pictures each step is a hollow about 4 mm wide, here it is drawn upright.",
        "Outline as a list of points: the first solid. It was compared with the traced edge of the picture from above: mean 0.23, 95 % within 0.6, largest 1.4 mm.",
    ],
    refs=[
        ("TOP", "outline from above"),
        ("M8", "outline and all openings"),
        ("HERO", "edge, button field, front slope"),
        ("LEFT", "button field and edge"),
        ("REAR", "heights of the walls"),
        ("COLL", "pods close up"),
    ],
    build=[
        "Pull the outline up by 25 mm, round the top edge over 9.5 x 9.0 mm (edge_profile). The solids here do it with a turned circle and four pods; the thin layers only fill the inner corners.",
        "Cut the front slope and the two button fields (cone about the spindle, only between the pods).",
        "Cut the platter well, the arm seat, plates, slots and button holes.",
    ],
    unknown=[
        "wall thickness and ribs inside",
        "exact curve of the edge: its two ends are measured, the shape between them is an estimate (edge_profile)",
    ],
)
P.part(
    "lower_shell",
    "Lower shell, black",
    "chassis",
    dict(
        w=photo(450.0, "REAR", "2.5 inside the silver shell on each side", 1.5),
        d=photo(528.0, "REAR", "2.5 inside the silver shell", 2.0),
        h=photo(27.0, "REAR+M15", "from the silver shell to the flat bottom", 2.0),
    ),
    dims=dict(
        inset=photo(2.5, "REAR+LEFT", "step at the seam", 0.8),
        lean_in=photo(1.5, "REAR", "the pod walls lean in a little toward the bottom", 1.0),
        bottom_edge_r=est(2.0, "soft edge in the picture", 1),
    ),
    profile=dict(
        kind="solids",
        base="flat bottom of the case, 26 above the desk",
        solids=[
            dict(xy=mid(outline(2.5)), h=27.0, round=2.0),
            dict(cyl=[320, 24], at=[0, YC - MY, 5], cut=True),
            dict(box=[111, 30, 40], at=[0, -MY + 2.5, 1.9], cut=True),
            dict(box=[30, 21.5, 30], at=[150.5 - MX + 5, 73.75 - MY, 21.0], cut=True),
        ],
        c="photo",
        src="REAR+M15",
        tol=2.0,
    ),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#232326",
    finish="fine grain, matt black",
    detail=[
        "Follows the outline of the silver shell 2.5 mm further in.",
        "The rear panel sits in one opening through both shells; the power rocker in another on the left of the rear pod.",
    ],
    refs=[("REAR", "black band under the silver one"), ("M15", "underside"), ("HERO", "black wall under the front field")],
    build=["Outline 2.5 mm inside the case, 27 mm high."],
    unknown=["screws and vents of the underside: only the drawing of page 15 shows it"],
)
P.part(
    "tray",
    "Tray under the case",
    "chassis",
    dict(
        w=man(401.0, "M15", tol=5),
        d=man(376.0, "M15", tol=5),
        h=man(26.0, "M15", "27 +- 2 in the drawing; the rear picture gives the lowest point 77 to 78 below the top face", 2.5),
    ),
    dims=dict(
        disc_r=man(148.0, "M15", tol=3),
        lobe_r=man(45.0, "M15", "three lobes: left, right, front", 3),
        recess_r=man(40.0, "M15", "round recess at each thread", 3),
        washer_dia=man(22.0, "M15", "ring round the thread", 3),
        edge_r=est(3.0, "soft edge in the drawing", 1.5),
    ),
    profile=dict(kind="solids", base="desk", solids=[dict(xy=mid(tray()), h=26.0, round=3.0)], c="drw", src="M15", tol=3.0),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#1d1d20",
    finish="fine grain, matt black",
    detail=[
        "Holds motor and electronics. The unit stands on it when the insulators are not fitted.",
        "Between its lobes lie the four threads for insulators, with room for the round feet.",
    ],
    refs=[("M15", "the only view from below"), ("REAR", "dark lobe under the case")],
    build=["Pull the outline up by 26 mm and soften its lower edge."],
    unknown=["screws, vents, rating plate: no photo from below was found"],
)
P.part(
    "foot_thread",
    "Thread for an insulator",
    "other",
    dict(dia=man(22.0, "M15", tol=3), h=est(1.0, "raised ring in the drawing", 0.7)),
    dims=dict(hole_dia=man(8.0, "M15", "M8 looks likely", 2)),
    profile=dict(kind="revolve", rz=[[4, 0], [11, 0], [11, 1.0], [4, 1.0], [4, 0]], c="drw", src="M15", tol=3),
    look=dict(type="other"),
    material="metal insert (est)",
    colour="#55565a",
    finish="plain",
    refs=[("M15", "four of them"), ("STRAP", "the front pair also takes the strap hooks")],
    build=["Ring with a hole."],
)
P.part(
    "insulator",
    "Insulator foot (optional)",
    "foot",
    dict(dia=man(72.0, "M15", tol=4), h=est(35.0, "seen from above in the drawing; the height is not given", 10)),
    dims=dict(ribbed_ring_dia=man(60.0, "M15", tol=4), stud_dia=man(8.0, "M15", tol=2)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [33, 0], [36, 3], [36, 14], [30, 17], [30, 30], [11, 34], [11, 35], [0, 35]],
        c="est",
        src="M15",
        tol=8,
    ),
    look=dict(type="foot"),
    material="rubber and metal (est)",
    colour="#1b1b1d",
    finish="matt",
    detail=['Sold apart ("OPTION" in the manual); shown off.'],
    refs=[("M15", "four insulators with threaded studs"), ("M3", "not in the list of supplied parts")],
    build=["Revolve the profile."],
    unknown=["height"],
)
P.part(
    "strap_hook",
    "Hook plate for the strap (optional)",
    "other",
    dict(w=man(30.0, "M15", tol=5), d=man(40.0, "M15", tol=5), h=est(3.0, "sheet with a bent hook", 1.5)),
    dims=dict(screws=3),
    look=dict(type="other"),
    material="steel (est)",
    colour="#8d8d92",
    finish="plated",
    detail=["Two of them, each with three screws at a front thread."],
    refs=[("M15", "drawing"), ("STRAP", "strap fitted")],
    build=["Small plate with three screws."],
    unknown=["exact shape"],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
P.part(
    "well",
    "Floor of the platter well",
    "plate",
    dict(dia=top(333.6), h=est(1.0, "black floor under the platter edge", 0.5)),
    dims=dict(
        gap_w=top(2.9, "black gap between platter and shell", 0.5),
        depth=est(-8.0, "the gap is black in every picture; its floor was not seen", 4),
        lever_track_r1=top(168.0, "the gap is a little wider over the front half, where the pitch lever runs", 0.8),
    ),
    profile=dict(kind="solids", solids=[dict(cyl=[333.4, 1.0])], c="est", src="TOP", tol=1),
    look=dict(type="plate"),
    material="moulded resin",
    colour="#0c0c0f",
    finish="matt black",
    refs=[("TOP", "black gap"), ("COLL", "gap with the stalk of the pitch lever")],
    build=["Black disc under the platter."],
)
BAR = 47.0
al = math.degrees(math.atan2(163.9 - 153.3, 12.8 - 3.8))
bars = []
for k in range(180):
    a = rad(2 * k)
    r, h = 158.6, 8.3
    bars.append(
        dict(
            box=[2.5, 13.9, 0.5],
            r=1.2,
            at=[round(r * cos(a), 3), round(r * sin(a), 3), round(h + 3.0, 3)],
            axis=[round(cos(a) * cos(rad(al)), 4), round(sin(a) * cos(rad(al)), 4), round(sin(rad(al)), 4)],
            colour="#d6d7db",
            metal=True,
        )
    )
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=v3(329.0, "outer edge of the cone", 0.8), h=v3(17.0, "from under the edge up to the slip mat", 1.0)),
    dims=dict(
        cone_r_low=v3(163.9),
        cone_z_low=v3(3.8, tol=0.6),
        cone_r_high=v3(153.3),
        cone_z_high=v3(12.8, tol=0.6),
        bar_count=v3(180, "regular pattern counted in four pictures: one bar every 2.0 degrees", 0),
        bar_w=v3(2.5, tol=0.3),
        bar_len=v3(11.3, "seen from above; round ends", 0.6),
        mat_seat_z=v3(14.8, tol=0.8),
        finger_hole_count=man(2, "M9", tol=0),
        screw_count=man(2, "M9", tol=0),
    ),
    profile=dict(
        kind="solids",
        base="3.0 below the top face",
        solids=[dict(rz=[[0, 0], [163.5, 0], [164.5, 1.0], [164.5, 6.2], [163.9, 6.8], [153.3, 15.8], [152.6, 17.0], [0, 17.0]])]
        + bars,
        c="photo",
        src=VIDEO,
        tol=0.6,
    ),
    look=dict(type="turntable_platter", dot_color="#d6d7db"),
    material="die-cast aluminium",
    colour="#0e0f14",
    finish="black cone, satin, with bright silver bars",
    detail=[
        "Instead of dots the edge carries 180 straight bars with round ends, one every 2 degrees; they catch the light in turn and look like a fan.",
        "The platter is fixed with two screws beside the spindle and has two finger holes (manual page 9); both lie under the slip mat.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45]),
    refs=[
        ("COLL", "bars close up"),
        ("LEFT", "cone and bars"),
        ("TOP", "bars from above"),
        ("M9", "platter off, screws and holes"),
    ],
    build=["Revolve the profile.", "Put 180 bars on the cone."],
    unknown=["underside"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=top(305.4), h=v3(1.9, "from 14.5 to 16.4 above the top face", 0.8)),
    dims=dict(hole_dia=est(7.6, "standard spindle 7.2", 0.4)),
    look=dict(type="platter"),
    material="felt",
    colour="#18191e",
    finish="woven felt, black, white print",
    refs=[("LEFT", "mat with print"), ("M3", "supplied part"), ("M9", "mat on the platter")],
    build=["Flat disc."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=est(7.2, "standard record hole 7.24", 0.1), h=est(14.0, "usual height above the mat", 3)),
    dims=dict(tip_dia=est(3.0, "round top", 1)),
    profile=dict(
        kind="revolve", rz=[[0, 0], [3.6, 0], [3.6, 10.5], [2.9, 13.0], [1.5, 14.0], [0, 14.0]], c="est", src="TOP", tol=2
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c8c8ca",
    finish="polished",
    refs=[("TOP", "spindle through the record"), ("M9", "spindle and two platter screws")],
    build=["Revolve the profile."],
)
P.part(
    "pitch_lever",
    "Pitch lever",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(6.0, "COLL+HERO", "against the strobe bars", 1.0),
            d=photo(11.0, "COLL+HERO", "against the strobe bars", 2.0),
            h=photo(12.0, "COLL+HERO", "cap above the gap", 2.5),
            color="#101012",
            finish="satin",
            line=True,
            line_color="#f0f0f2",
        )
    ),
    dims=dict(
        cap_len=photo(9.5, "COLL", "face seen square", 1.5),
        cap_depth=photo(6.0, "COLL", tol=1.5),
        line_w=photo(0.9, "COLL", "white line down the face", 0.3),
        stalk_w=photo(3.0, "COLL", tol=1),
        ride_r=photo(168.0, "COLL+HERO+TOP", "the stalk runs in the gap round the platter", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="top face; the piece stands at the front, 180 degrees; it turns with its place",
        solids=[
            dict(xy=stad(9.5, 6.0), h=6.0, turn=90, at=[0, -1.5, 5.5], axis=[0, 0.64, 0.77], colour="#101012", round=0.5),
            dict(xy=stad(8.6, 5.2), h=0.15, turn=90, at=[0, 2.38, 10.15], axis=[0, 0.64, 0.77], colour="#6d7078"),
            dict(box=[0.9, 8.4, 0.1], at=[0, 2.47, 10.27], axis=[0, 0.64, 0.77], colour="#f0f0f2"),
            dict(box=[3.0, 3.0, 12.0], at=[0, 0, -6.0], colour="#141416"),
        ],
        c="photo",
        src="COLL",
        tol=1.5,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#101012",
    finish="black cap, dark grey face with a white line",
    motion=dict(
        kind="rotate about the spindle", from_deg=90, to_deg=270, note="degrees from the rear edge, clockwise seen from above"
    ),
    detail=[
        "A small cap on a stalk that comes out of the gap beside the platter. It rides round the front half of the platter.",
        "In the mode 180 it uses the whole half circle, in 90L and 90R only one quarter each.",
    ],
    refs=[("COLL", "close-up bottom right"), ("HERO", "near the front"), ("M8", "in the drawing"), ("M5", "named PITCH CONTROL")],
    build=["Oval cap on a stalk, leaning outward."],
    unknown=["the part of the lever below the platter"],
)

# ---- faders, buttons, knobs, switches ------------------------------------------------------------------------------------
P.part(
    "fader_plate",
    "Plate of a channel fader",
    "plate",
    dict(w=top(39.3), d=top(102.2), h=est(1.5, "usual sheet", 0.5)),
    dims=dict(
        corner_r=top(5.0, tol=0.8),
        frame_line_w=top(0.7, "dark line round the plate", 0.2),
        slot_w=top(2.0, tol=0.3),
        slot_len=top(55.3),
        slot_x=top(30.5, "left plate; right 424.5"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=mid2, h=1.5)
            for mid2 in [
                R2(
                    [
                        (x - 30.65, y - 290.4)
                        for x, y in rounded_poly([(11.35, 239.65), (49.95, 239.65), (49.95, 341.15), (11.35, 341.15)], 4.7)
                    ]
                )
            ]
        ]
        + [
            dict(box=[2.0, 55.3, 6], r=0.9, at=[-0.15, -0.75, -2], cut=True),
            dict(box=[7.6, 60, 1.0], at=[-0.15, -0.75, -4.0], colour="#050506"),
        ],
        c="photo",
        src=VIDEO,
        tol=0.5,
    ),
    look=dict(type="plate"),
    material="aluminium sheet (est)",
    colour="#cfd0d2",
    finish="fine satin, black print",
    detail=[
        "Lies flush in the side pod; the narrow gap round it reads as a thin black line.",
        "The right plate is the mirror image.",
    ],
    refs=[("TOP", "both plates"), ("COLL", "both plates close up"), ("M8", "outline")],
    build=["Flat plate with a slot, a dark strip under the slot."],
    unknown=["thickness"],
)
XM = (227.5, 484.0)
P.part(
    "crossfader_plate",
    "Plate of the crossfader",
    "plate",
    dict(
        w=top(158.6, "over the two rear corners", 0.8),
        d=top(60.0, "at the corners; 49 in the middle", 0.8),
        h=est(1.5, "usual sheet", 0.5),
    ),
    dims=dict(
        rear_edge_r=top(177.8, "about the spindle"),
        corner_r=top(5.0, tol=1),
        slot_w=top(2.6, tol=0.3),
        slot_len=top(54.0),
        front_w=top(144.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=R2([(XM[0] + (x - XM[0]) * 0.9955 - XM[0], y + (0.35 if y < 484 else -0.35) - XM[1]) for x, y in XFP]), h=1.5
            ),
            dict(box=[54.0, 2.6, 6], r=1.2, at=[-1.0, 11.5, -2], cut=True),
            dict(box=[60, 7.6, 1.0], at=[-1.0, 11.5, -4.0], colour="#050506"),
        ],
        c="photo",
        src=VIDEO,
        tol=0.6,
    ),
    look=dict(type="plate"),
    material="aluminium sheet (est)",
    colour="#cfd0d2",
    finish="fine satin, black print",
    detail=["Its rear edge is an arc about the spindle, its sides follow the front pod."],
    refs=[("HERO", "plate from the front"), ("LEFT", "plate from the left"), ("M8", "outline")],
    build=["Flat plate with a slot, a dark strip under the slot."],
    unknown=["thickness"],
)
P.part(
    "plate_screw",
    "Screw of a fader plate",
    "screw",
    dict(dia=top(6.8, tol=0.4), h=photo(1.2, "HERO+LEFT", "low head", 0.5)),
    dims=dict(cross_w=top(3.6, "cross recess", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.4, 0], [3.3, 0.6], [2.3, 1.1], [0, 1.2]]),
            dict(box=[3.6, 0.8, 2], at=[0, 0, 0.5], cut=True),
            dict(box=[0.8, 3.6, 2], at=[0, 0, 0.5], cut=True),
        ],
        c="photo",
        src=VIDEO,
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1c1c1e",
    finish="black; gold on the early units of the publicity pictures",
    refs=[("TOP", "black heads"), ("LEFT3", "black heads"), ("HERO", "gold heads")],
    build=["Low head with a cross recess."],
    unknown=["thread"],
)
EDGE = [[-9.1, 15.5], [9.1, 15.5]]
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=v3(19.0, tol=0.6),
            d=v3(10.5, tol=0.6),
            h=v3(15.5, "top above the top face", 0.7),
            color="#161618",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    dims=dict(
        top_w=v3(18.2, tol=0.6),
        top_d=v3(7.7, tol=0.6),
        line_w=v3(1.0, "white line across the top and down both ends", 0.3),
        gap_below=est(1.5, "cap clears the plate", 0.7),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(
                pts=[[-9.5, 1.5], [9.5, 1.5], [9.1, 15.5], [-9.1, 15.5]],
                d=10.5,
                within=dict(side=[[-5.25, 1.5], [5.25, 1.5], [3.85, 15.5], [-3.85, 15.5]], w=30),
                round=0.6,
            ),
            dict(pts=[[-9.56, 2.4], [9.56, 2.4], [9.17, 15.56], [-9.17, 15.56]], d=1.0, colour="#f2f2f2"),
            dict(box=[4, 1.2, 12], at=[0, 0, -9], colour="#101012"),
        ],
        c="photo",
        src=VIDEO,
        tol=0.6,
    ),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#161618",
    finish="satin black, white line",
    motion=dict(kind="slide", travel_mm=45.2),
    detail=["The same cap on all three faders. The green cap on the crossfader in the video stills was put on by the owner."],
    refs=[
        ("LEFT", "left cap with its white line"),
        ("HERO", "crossfader cap"),
        ("COLL", "three caps"),
        ("LEFT2", "caps from the side"),
    ],
    build=["Wedge block with a white line."],
    unknown=["stem"],
)


def button_part(i, name, d, gap):
    P.part(
        i,
        name,
        "button",
        dict(dia=v3(d, tol=0.4), h=est(1.5, "it stands a little above the sloping field in every picture", 0.7)),
        dims=dict(
            gap_dia=v3(gap, "dark ring round the button", 0.4),
            skirt_depth=est(3.0, "goes down into the hole", 1.5),
            edge_r=photo(0.7, "HERO+COLL", "soft edge", 0.4),
        ),
        profile=dict(
            kind="solids",
            base="sloping field",
            solids=[
                dict(cyl=[gap - 0.1, 0.3], at=[0, 0, -3.6], colour="#08080a"),
                dict(rz=[[0, -3.3], [d / 2, -3.3], [d / 2, 0.8], [d / 2 - 0.25, 1.25], [d / 2 - 0.8, 1.5], [0, 1.5]]),
            ],
            c="photo",
            src=VIDEO,
            tol=0.5,
        ),
        look=dict(type="button", style="round"),
        material="plastic, painted",
        colour="#b9bbc1",
        finish="silver metallic, satin, a shade darker than the case",
        motion=dict(kind="press", travel_mm=1.0),
        detail=["Plain round button square to the sloping field."],
        refs=[
            ("LEFT", "buttons on the left field"),
            ("HERO", "both fields"),
            ("TOP", "both fields from above"),
            ("M8", "outline"),
        ],
        build=["Revolve the profile."],
        unknown=["how far it stands out: no straight side view"],
    )


button_part("button_small", "Button, small", 12.6, 13.6)
button_part("button_start", "START/STOP button", 17.0, 18.3)
P.part(
    "led",
    "Light, red",
    "led",
    dict(dia=v3(2.2, tol=0.4), h=est(0.6, "low dome", 0.3)),
    look=dict(type="led", style="round"),
    light=dict(colour="#ff2a1c", where="lights when its function is on"),
    material="plastic",
    colour="#7a1512",
    finish="clear red, dark when off",
    refs=[("LEFT", "three lights above the buttons"), ("COLL", "POWER light"), ("M5", "named")],
    build=["Small dome."],
)
N = 18
FL = R2(
    [
        (
            (5.65 + (0.0 if k % 2 else -0.45)) * cos(rad(360 * k / (2 * N))),
            (5.65 + (0.0 if k % 2 else -0.45)) * sin(rad(360 * k / (2 * N))),
        )
        for k in range(2 * N)
    ]
)
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(dia=v3(15.2, "black skirt", 0.4), h=v3(15.5, tol=0.8)),
    dims=dict(
        cap_dia_low=v3(11.3, tol=0.4),
        cap_dia_top=v3(8.6, tol=0.4),
        skirt_h=photo(3.0, "COLL", "against the height of the knob", 0.7),
        flutes=photo(18, "COLL", "counted on the visible half", 3),
        pointer_w=v3(1.3, "light ridge that reaches over the black skirt", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [7.6, 0], [7.6, 2.3], [7.0, 3.0], [0, 3.0]], colour="#101012"),
            dict(xy=FL, h=12.5, at=[0, 0, 3.0], within=dict(rz=[[0, 2.9], [5.65, 3.0], [4.55, 14.8], [4.0, 15.5], [0, 15.5]])),
            dict(side=[[-7.3, 2.9], [-7.3, 3.4], [-4.7, 13.5], [-4.0, 15.6], [-1.5, 15.6], [-1.5, 2.9]], w=1.1, colour="#e9eaec"),
        ],
        c="photo",
        src=VIDEO + "+COLL",
        tol=0.5,
    ),
    look=dict(type="knob", style="fluted"),
    material="plastic, plated look",
    colour="#c3c4c9",
    finish="silver cap with fine flutes, black skirt",
    motion=dict(kind="turn", range_deg=300),
    detail=[
        "A slim silver cone on a flat black skirt; a light pointer runs down the cap and ends in a small tip over the skirt."
    ],
    refs=[
        ("COLL", "four knobs from the side and five from above"),
        ("LEFT", "knobs of the left side"),
        ("REAR", "heights against the case"),
        ("M8", "outline"),
    ],
    build=["Skirt disc, fluted cone, pointer ridge."],
    unknown=["exact number of flutes"],
)


def lever_part(i, name, w, d, dia, h, colour, pos, look):
    P.part(
        i,
        name,
        "switch",
        dict(w=top(w), d=top(d), h=v3(h, "top of the lever", 1.0)),
        dims=dict(
            lever_dia=v3(dia, tol=0.6),
            positions=pos,
            slot_r=top(d / 2, "round ends"),
            throw=top(w - d, "length of the slot less the lever", 1.0),
        ),
        profile=dict(
            kind="solids",
            base="top face; the lever stands at its left end",
            solids=[
                dict(xy=stad(w - 0.1, d - 0.1), h=0.5, at=[0, 0, -3.5], colour="#070708"),
                dict(cyl=[dia, h + 3.0], at=[-(w - d) / 2, 0, -3.0], bevel=0.8),
            ],
            c="photo",
            src=VIDEO,
            tol=0.7,
        ),
        look=dict(type="switch", style="lever"),
        material="metal" if "c8" in colour else "plastic",
        colour=colour,
        finish=look,
        motion=dict(kind="slide along the slot", positions=pos),
        refs=[("LEFT", "slots and levers"), ("LEFT2", "levers from the side"), ("COLL", "slots close up"), ("M8", "place")],
        build=["Dark slot with round ends, a round lever in it."],
        unknown=["inner parts"],
    )


lever_part("switch_input", "PHONO/LINE switch", 12.7, 5.6, 4.5, 12.5, "#151517", 2, "satin black")
lever_part(
    "switch_monitor",
    "MONITOR SELECT switch",
    17.0,
    6.0,
    4.6,
    12.5,
    "#151517",
    3,
    "satin black, as in the rear picture; the unit in the video stills has a bright cap of 5.6 mm on this one lever",
)
lever_part("switch_pitch", "PITCH MODE switch", 17.5, 6.0, 4.6, 12.5, "#151517", 3, "satin black")
lever_part(
    "switch_mute", "MASTER MUTE switch", 13.0, 6.0, 4.6, 12.5, "#151517", 2, "satin black; bright metal in the publicity pictures"
)

# ---- walls ---------------------------------------------------------------------------------------------------------------
wall = lambda v, src="M7", how=None, tol=1.0: drw(v, src, how, tol)
P.part(
    "rear_panel",
    "Rear panel",
    "plate",
    dict(w=wall(110.0), hgt=wall(38.0, how="from 12 to 50 below the top face"), protrude=est(1.0, "usual sheet", 0.5)),
    dims=dict(corner_r=wall(3.0), sunk=photo(3.0, "REAR", "shadow at the edge of the opening", 1.5)),
    profile=dict(kind="solids", solids=[dict(box=[110.0, 38.0, 1.0], r=2.0)], c="drw", src="M7", tol=1),
    look=dict(type="plate"),
    material="plastic (est)",
    colour="#1b1b1d",
    finish="matt black, white print",
    refs=[("M7", "front of it"), ("REAR", "in its opening"), ("M11", "connections and label")],
    build=["Flat plate in the opening of both shells."],
)
RCA = [
    dict(rz=[[0, 0], [5.6, 0], [5.6, 1.4], [4.6, 1.6], [4.6, 2.4], [0, 2.4]], colour="#17171a"),
    dict(rz=[[1.7, 1.0], [4.15, 1.0], [4.15, 9.4], [3.5, 9.6], [1.7, 9.6], [1.7, 1.0]], metal=True, colour="#c9cacd"),
]
for c, col in (("white", "#e8e8e4"), ("red", "#c4202a")):
    P.part(
        f"rca_{c}",
        f"RCA socket, {c}",
        "socket",
        dict(dia=wall(11.2, tol=1.2), protrude=est(9.6, "usual RCA socket", 1.0)),
        dims=dict(shell_dia=est(8.3, "RCA standard", 0.1), hole_dia=est(3.4, "RCA standard", 0.2)),
        profile=dict(
            kind="solids",
            solids=RCA
            + [
                dict(rz=[[1.7, 1.0], [3.45, 1.0], [3.45, 9.5], [1.7, 9.5], [1.7, 1.0]], colour=col),
                dict(cyl=[3.3, 0.4], at=[0, 0, 2.5], colour="#060606"),
            ],
            c="est",
            src="M7",
            tol=1,
        ),
        look=dict(type="socket", style=f"rca_{c}"),
        material="plated metal shell, plastic insert",
        colour=col,
        finish="bright shell",
        standard="rca-phono-socket",
        refs=[("M7", "three pairs"), ("REAR", "pairs in the panel"), ("M11", "wiring")],
        build=["Standard RCA socket with a coloured insert."],
    )
P.part(
    "panel_screw",
    "Screw of the rear panel",
    "screw",
    dict(dia=wall(4.5, tol=0.8), h=est(1.6, "usual pan head", 0.5)),
    dims=dict(cross_w=est(2.4, "usual", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#2a2a2c",
    finish="black",
    refs=[("M7", "two heads between the sockets"), ("REAR", "panel")],
    build=["Pan head with a cross recess."],
)
P.part(
    "cord_grommet",
    "Strain relief of the mains cable",
    "other",
    dict(w=wall(15.0, tol=1.5), hgt=wall(11.0, tol=1.5), protrude=est(9.0, "usual strain relief", 4)),
    dims=dict(cable_dia=est(6.0, "usual flat or round 2-core cable", 1.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[15.0, 11.0, 2.5], r=2.5),
            dict(box=[10.0, 8.0, 9.0], r=2.5),
            dict(path=[[0, 0, 8], [0, 0, 20], [-2, 8, 32], [-6, 26, 42], [-16, 44, 60]], dia=6.0),
        ],
        c="est",
        src="M7",
        tol=2,
    ),
    look=dict(type="other"),
    material="rubber",
    colour="#0f0f10",
    finish="matt",
    detail=["The mains cable is fixed; it leaves the panel at the player's left end."],
    refs=[("M7", "left of the serial label"), ("M11", "AC cord"), ("REAR", "cable")],
    build=["Block with a round cable."],
    unknown=["length of the cable", "plug"],
)
P.part(
    "power_rocker",
    "POWER rocker",
    "switch",
    dict(
        w=photo(21.0, "REAR", "opening from y 63 to 84.5", 1.5),
        hgt=photo(17.0, "REAR", "from 14 to 31 below the top face", 1.5),
        protrude=est(2.0, "rocker stands a little out of its frame", 1.5),
    ),
    dims=dict(rocker_w=photo(9.0, "REAR", "from y 70 to 79", 1.0), rocker_h=est(13.0, "usual rocker of this width", 2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[21.0, 17.0, 1.0], r=1, at=[0, 0, -3.0], colour="#0b0b0c"),
            dict(pts=[[-6.4, -2.5], [6.4, -2.5], [6.4, 2.0], [0, 0.2], [-6.4, 0.4]], d=9.0, turn=90),
        ],
        c="photo",
        src="REAR",
        tol=1.5,
    ),
    look=dict(type="switch", style="rocker"),
    material="plastic",
    colour="#141416",
    finish="black",
    refs=[
        ("REAR", "in the left wall of the rear pod"),
        ("M6", "named POWER"),
        ("COLL", "OFF, ON, POWER printed above it on the early unit"),
    ],
    build=["Rocker in a dark recess."],
    unknown=["marks on the rocker"],
)
P.part(
    "jack_35",
    "PHONES 2 jack, 3.5 mm",
    "socket",
    dict(dia=est(7.5, "usual ring of a 3.5 mm jack", 1.0), protrude=est(0.8, "usual", 0.5)),
    dims=dict(hole_dia=est(3.6, "standard", 0.1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[1.8, 0], [3.75, 0], [3.75, 0.5], [3.3, 0.8], [1.8, 0.8], [1.8, 0]]),
            dict(cyl=[3.7, 0.2], colour="#040404"),
        ],
        c="est",
        src="M6",
        tol=1,
    ),
    look=dict(type="socket", style="jack_3.5"),
    material="plastic",
    colour="#1a1a1c",
    finish="black",
    standard="jack-3.5",
    refs=[("M6", "left wall of the front pod"), ("HERO", "dark round on the left wall")],
    build=["Ring with a hole."],
)
P.part(
    "jack_63",
    "PHONES 1 jack, 6.3 mm",
    "socket",
    dict(dia=est(12.0, "usual ring of a 6.3 mm jack", 1.5), protrude=est(1.2, "usual", 0.7)),
    dims=dict(hole_dia=est(6.5, "standard", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[3.25, 0], [6.0, 0], [6.0, 0.8], [5.4, 1.2], [3.25, 1.2], [3.25, 0]]),
            dict(cyl=[6.6, 0.2], colour="#040404"),
        ],
        c="est",
        src="M6",
        tol=1.5,
    ),
    look=dict(type="socket", style="jack_6.3"),
    material="plastic",
    colour="#1a1a1c",
    finish="black",
    standard="jack-6.3",
    refs=[("M6", "right wall of the front pod"), ("M8", "PHONES printed above it")],
    build=["Ring with a hole."],
)
P.part(
    "phones_dial",
    "PHONES LEVEL wheel",
    "dial",
    dict(dia=photo(9.0, "HERO", "dark round on the left wall", 2.5), protrude=est(4.0, "small knob", 2)),
    dims=dict(ribs=est(16, "usual", 6)),
    look=dict(type="knob", style="fluted"),
    material="plastic",
    colour="#161618",
    finish="black",
    refs=[("M6", "left wall of the front pod"), ("HERO", "same wall")],
    build=["Small round knob on the wall."],
    unknown=["exact shape: seen only small"],
)
P.part(
    "slide_switch",
    "Slide switch in a wall",
    "switch",
    dict(
        w=photo(11.0, "HERO", "dark slot at the front", 2.5), hgt=photo(5.0, "HERO", tol=1.5), protrude=est(1.5, "small tab", 1)
    ),
    dims=dict(tab_w=est(4.0, "usual slide switch", 1), travel=est(4.0, "usual slide switch", 1)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[11.0, 5.0, 0.3], r=0.5, colour="#060607"), dict(box=[4.0, 4.0, 1.5], at=[-2.6, 0, 0])],
        c="est",
        src="HERO",
        tol=1.5,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#1d1d1f",
    finish="black",
    refs=[("M6", "four of them: two in front, one in each side pod"), ("HERO", "nub at the front")],
    build=["Dark slot with a tab."],
    unknown=["exact size: seen only small"],
)

# ---- tonearm. The arm pieces are built with the pivot axis in their middle: x to the right of the arm, y toward the stylus, height 0 = arm axis
AX = 36.3
ANG = 144.0
ROT = ANG - 180.0
V = (sin(rad(ANG)), -cos(rad(ANG)))
U = (-cos(rad(ANG)), -sin(rad(ANG)))
arm = lambda rho, lat=0.0: (round(227.4 + rho * V[0] + lat * U[0], 2), round(71.7 + rho * V[1] + lat * U[1], 2))
Y = [0, 1, 0]
a3 = lambda v, how="fit of the arm on five solved stills, each with its own swing", tol=0.8: photo(v, VIDEO + "+REAR", how, tol)
P.part(
    "arm_ring",
    "Steel ring round the arm base",
    "ring",
    dict(dia=a3(118.0, tol=0.6), h=est(2.0, "plate; only its face is seen", 1)),
    dims=dict(
        inner_dia=a3(88.4, tol=0.6),
        top_below_face=v3(1.5, "heights of its six screws", 0.5),
        cut_r=top(166.8, "cut off by the platter well"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[44.2, 0], [59.0, 0], [59.0, 1.7], [58.7, 2.0], [44.2, 2.0], [44.2, 0]]),
            dict(cyl=[334.4, 10], at=[0, 218.3, -3], cut=True),
        ],
        c="photo",
        src=VIDEO,
        tol=0.6,
    ),
    look=dict(type="ring"),
    material="steel",
    colour="#b4b4b8",
    finish="mirror polish",
    detail=[
        "Mirror-bright; it reflects arm and base. The platter well cuts a little off its front.",
        "The drawing on page 8 shows five screws, the real units have six.",
    ],
    refs=[("LEFT", "ring and screws"), ("COLL", "close-up of the arm base"), ("M8", "outline")],
    build=["Flat ring, cut by the platter well."],
)
P.part(
    "arm_ring_screw",
    "Screw of the arm ring",
    "screw",
    dict(dia=v3(6.3, tol=0.4), h=est(0.8, "nearly flush", 0.4)),
    dims=dict(cross_w=v3(3.2, tol=0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.15, 0], [3.0, 0.5], [0, 0.8]]),
            dict(box=[3.2, 0.7, 2], at=[0, 0, 0.3], cut=True),
            dict(box=[0.7, 3.2, 2], at=[0, 0, 0.3], cut=True),
        ],
        c="photo",
        src=VIDEO,
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1a1a1c",
    finish="black",
    refs=[("COLL", "five of the six"), ("LEFT", "heads")],
    build=["Flat head with a cross recess."],
)
P.part(
    "arm_gap",
    "Dark gap ring",
    "ring",
    dict(dia=a3(88.2, tol=0.6), h=est(1.5, "reads as a black groove", 1.0)),
    dims=dict(inner_dia=a3(83.0, tol=0.6)),
    profile=dict(
        kind="revolve", rz=[[0, 0], [44.1, 0], [44.1, 1.5], [41.6, 1.5], [41.6, 1.0], [0, 1.0]], c="est", src="COLL", tol=1.5
    ),
    look=dict(type="ring"),
    material="rubber (est)",
    colour="#0b0b0c",
    finish="matt black",
    refs=[("COLL", "black ring between base and steel"), ("LEFT", "the same")],
    build=["Dark ring a little lower than its neighbours."],
)
SECT = lambda c, r0=19.0, r1=48.0, half=21.0: R2(
    [(r0 * sin(rad(c)), -r0 * cos(rad(c)))]
    + [(r1 * sin(rad(c + a)), -r1 * cos(rad(c + a))) for a in range(-int(half), int(half) + 1, 7)]
)
P.part(
    "arm_base",
    "Arm base, cast",
    "other",
    dict(dia=a3(83.0, tol=0.6), h=a3(10.5, "rim to the shoulder of the pedestal", 2.0)),
    dims=dict(
        pocket_count=v3(6, "counted from above", 0),
        pocket_half_width_deg=v3(21.0, "at the rim", 3),
        pocket_apex_r=v3(19.0, tol=2),
        shoulder_dia=a3(41.0, tol=1.5),
        small_screw_r=v3(35.0, tol=1),
        hole_dia=photo(4.5, "COLL", "three dark round holes near the rim", 1.0),
    ),
    profile=dict(
        kind="solids",
        base="1.5 below the top face",
        solids=[dict(rz=[[0, 0], [41.5, 0], [41.5, 1.6], [41.0, 2.0], [20.5, 9.0], [20.5, 10.5], [0, 10.5]])]
        + [dict(xy=SECT(a), h=20, at=[0, 0, 1.2], cut=True) for a in range(0, 360, 60)]
        + [dict(rz=[[0, 0.3], [20.5, 0.3], [20.5, 10.5], [0, 10.5]])]
        + [
            dict(cyl=[4.5, 0.15], at=[round(36 * sin(rad(a)), 2), round(-36 * cos(rad(a)), 2), 1.15], colour="#0a0a0b")
            for a in (60, 240, 300)
        ]
        + [dict(cyl=[4.0, 1.2], at=[0, 33.0, 1.1], colour="#8f8f93", metal=True)],
        c="photo",
        src=VIDEO + "+COLL",
        tol=1.0,
    ),
    look=dict(type="other"),
    material="die-cast aluminium",
    colour="#c6c7ca",
    finish="satin silver",
    detail=[
        "Six ribs run like a star from the rim up to the pedestal, between them lie six flat three-cornered pockets.",
        "The LE has eight ribs.",
    ],
    refs=[("COLL", "close-up"), ("LEFT", "from the left"), ("TOP", "from above")],
    build=["Low cone, cut six pockets, add the shoulder."],
    unknown=["height of the ribs within 2 mm"],
)
P.part(
    "pedestal",
    "Pedestal, height adjustable",
    "other",
    dict(dia=a3(36.0, tol=1.5), h=a3(14.0, "from the shoulder to the arm block", 2.0)),
    dims=dict(ring_dia=a3(41.0, tol=1.5), adjust_range=pub(9.0, "M12")),
    profile=dict(
        kind="solids",
        base="9 above the top face",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [20.5, 0],
                    [20.5, 2.6],
                    [19.6, 3.2],
                    [18.0, 3.4],
                    [18.0, 7.6],
                    [17.2, 8.2],
                    [15.5, 8.4],
                    [15.5, 14.0],
                    [0, 14.0],
                ]
            )
        ],
        c="photo",
        src=VIDEO + "+COLL",
        tol=1.5,
    ),
    look=dict(type="arm_height_ring"),
    material="aluminium",
    colour="#cfd0d3",
    finish="turned, bright",
    motion=dict(kind="lift", travel_mm=9, note="loosen the side screw, set the height, tighten"),
    refs=[("COLL", "stepped rings under the block"), ("M12", "height adjustment"), ("LEFT", "from the left")],
    build=["Revolve the profile."],
)
KN = R2(
    [((6.35 - (0.25 if k % 2 else 0)) * cos(rad(6 * k)), (6.35 - (0.25 if k % 2 else 0)) * sin(rad(6 * k))) for k in range(60)]
)
P.part(
    "height_lock",
    "Height lock screw",
    "screw",
    dict(dia=v3(12.7, tol=0.7), h=v3(19.0, "from the pedestal out to its face", 2.0)),
    dims=dict(
        slot_w=photo(1.6, "COLL", tol=0.5),
        axis_z=v3(8.7, "above the top face", 1.0),
        shank_dia=est(8.0, "hidden behind the head", 2),
        head_len=photo(7.0, "COLL", tol=2),
    ),
    profile=dict(
        kind="solids",
        base="pedestal; it points outward",
        solids=[
            dict(cyl=[8.0, 14.0]),
            dict(xy=KN, h=7.0, at=[0, 0, 12.0], round=0.0 or None),
            dict(box=[14, 1.6, 3], at=[0, 0, 18.0], turn=60, cut=True),
        ],
        c="photo",
        src=VIDEO + "+COLL",
        tol=1.0,
    ),
    look=dict(type="tonearm_lock"),
    material="brass, nickel plated (est)",
    colour="#cfccc4",
    finish="bright, knurled edge, coin slot",
    refs=[("COLL", "big slotted head"), ("LEFT", "from the left"), ("M12", "named")],
    build=["Round head with a coin slot on a shank."],
    unknown=["thread"],
)
OCT = [[-18, -6.0], [-9.5, -15.3], [9.5, -15.3], [18, -6.0], [18, 5.5], [9.5, 14.7], [-9.5, 14.7], [-18, 5.5]]
P.part(
    "arm_block",
    "Arm block",
    "other",
    dict(w=a3(36.0, tol=1.5), d=a3(26.0, tol=1.5), h=a3(30.0, "from 21 to 51 above the top face", 2.5)),
    dims=dict(
        facet=photo(12.5, "COLL", "eight flat faces round the arm", 2),
        pivot_screw_dia=photo(6.0, "COLL", tol=1),
        window_w=est(14, "opening at the rear", 4),
    ),
    profile=dict(
        kind="solids",
        base="arm axis",
        solids=[
            dict(pts=OCT, d=26.0, round=0.6),
            dict(cyl=[27, 4], at=[0, -13.2, 0], axis=Y, cut=True),
            dict(cyl=[24, 5], at=[0, -13.5, 0], axis=Y, colour="#b8b9bc", metal=True),
            dict(cyl=[6.0, 0.8], at=[17.6, 0, 0], axis=[1, 0, 0], colour="#dcdcde", metal=True),
            dict(cyl=[6.0, 0.8], at=[-17.6, 0, 0], axis=[-1, 0, 0], colour="#dcdcde", metal=True),
        ],
        c="photo",
        src=VIDEO + "+COLL",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="aluminium",
    colour="#c8c9cc",
    finish="satin silver, sharp facets",
    detail=[
        "Seen along the arm it is an eight-sided ring; inside it a round drum carries the arm. A slotted bearing screw sits on each side at the height of the arm."
    ],
    refs=[("COLL", "close-up from the rear"), ("LEFT", "from the left"), ("LEFT2", "from the left"), ("M12", "drawing")],
    build=["Pull the eight-sided outline along the arm.", "Cut the rear recess, add drum and bearing screws."],
    unknown=["parts inside: spring of the dynamic balance"],
)
P.part(
    "arm_tube",
    "Arm tube",
    "other",
    dict(dia=a3(9.1, tol=0.4), h=a3(116.0, "length from the block to the lock nut", 1.0)),
    dims=dict(sleeve_dia=a3(14.0, "at the block", 1.5), sleeve_to=a3(38.5, "from the pivot", 1.5)),
    profile=dict(
        kind="solids",
        base="arm axis at the pivot; runs toward the stylus",
        solids=[
            dict(rz=[[0, 13.0], [7.0, 13.0], [7.0, 22.0], [5.6, 36.0], [4.9, 38.5], [0, 38.5]], axis=Y),
            dict(cyl=[9.1, 91.5], at=[0, 38.0, 0], axis=Y),
        ],
        c="photo",
        src=VIDEO,
        tol=0.6,
    ),
    look=dict(type="tonearm"),
    material="aluminium",
    colour="#c9cacd",
    finish="satin silver",
    motion=dict(
        kind="swing", from_deg=111.5, to_deg=190, note="degrees from the rear edge, clockwise seen from above; 111.5 = at rest"
    ),
    refs=[("LEFT", "whole arm"), ("TOP", "from above"), ("COLL", "tube and nut"), ("M12", "drawing")],
    build=["Straight tube with a tapered sleeve at the block."],
)
NUT = R2(
    [((6.3 - (0.5 if k % 2 else 0)) * cos(rad(15 * k)), (6.3 - (0.5 if k % 2 else 0)) * sin(rad(15 * k))) for k in range(24)]
)
P.part(
    "lock_nut",
    "Headshell lock nut",
    "other",
    dict(dia=a3(12.6, tol=0.5), h=a3(15.0, "length, from 129 to 144 from the pivot", 0.8)),
    dims=dict(flutes=photo(12, "COLL", "counted on the visible half", 3), collar_len=photo(2.5, "COLL", tol=0.8)),
    profile=dict(
        kind="solids",
        base="its rear end; along the arm",
        solids=[
            dict(cyl=[12.6, 2.5], bevel=0.3),
            dict(xy=NUT, h=10.0, at=[0, 0, 2.5]),
            dict(cyl=[12.6, 2.5], at=[0, 0, 12.5], bevel=0.3),
        ],
        c="photo",
        src=VIDEO + "+COLL",
        tol=0.6,
    ),
    look=dict(type="locking_nut"),
    material="aluminium",
    colour="#d2d3d6",
    finish="polished",
    motion=dict(kind="turn"),
    refs=[("COLL", "fluted nut"), ("LEFT3", "nut and headshell"), ("M10", "named")],
    build=["Fluted sleeve."],
)
SHELL_XY = [
    [-5.5, 146.0],
    [5.5, 146.0],
    [7.75, 149.5],
    [7.75, 173.5],
    [8.6, 176.0],
    [11.0, 177.5],
    [11.0, 194.5],
    [6.5, 199.8],
    [-6.5, 199.8],
    [-11.0, 194.5],
    [-11.0, 177.5],
    [-8.6, 176.0],
    [-7.75, 173.5],
    [-7.75, 149.5],
]
oval = lambda x, y, w=2.5, d=5.0: [[round(x + a, 2), round(y + b, 2)] for b, a in stad(d, w)]
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(
        w=photo(22.0, "LEFT3+COLL", tol=0.8),
        d=photo(53.8, "LEFT3", "from the flange to the front edge", 1.0),
        h=est(9.0, "folded flange at the nut", 2),
    ),
    dims=dict(
        neck_w=photo(15.5, "LEFT3", tol=0.8),
        neck_to=photo(176.0, "LEFT3", "from the pivot", 1),
        plate=est(2.0, "usual sheet", 0.7),
        screw_slot_len=photo(12.0, "LEFT3", tol=1),
        screw_slot_w=est(2.8, "for M2.5 screws", 0.3),
        hole_w=photo(2.5, "COLL", "five oval holes in the neck", 0.5),
        hole_len=photo(5.0, "COLL", tol=0.8),
        finger_lift_len=photo(23.0, "LEFT3+COLL", tol=2),
        stylus_from_flange=pub(50.0, "M10"),
        tail_len=est(7.0, "plug inside the nut", 2),
    ),
    profile=dict(
        kind="solids",
        base="arm axis at the pivot; y counts from the pivot",
        solids=[
            dict(
                xy=SHELL_XY,
                holes=[
                    oval(-4.2, 154.0),
                    oval(3.6, 153.0),
                    oval(-0.6, 160.0),
                    oval(4.2, 165.5),
                    oval(-4.2, 167.0),
                    oval(-6.35, 185.5, 2.8, 12.0),
                    oval(6.35, 185.5, 2.8, 12.0),
                ],
                h=2.0,
                at=[0, 0, 2.5],
            ),
            dict(box=[15.5, 2.0, 9.0], r=0.8, at=[0, 146.8, -4.5]),
            dict(cyl=[10.0, 3.0], at=[0, 143.5, 0], axis=Y),
            dict(path=[[10.5, 190, 3.4], [17, 190, 4.4], [25, 190, 5.2], [33.5, 190, 5.4]], dia=2.2),
        ],
        c="photo",
        src="LEFT3+COLL",
        tol=1.0,
    ),
    look=dict(type="headshell"),
    material="aluminium",
    colour="#cfd0d3",
    finish="satin silver",
    detail=[
        "Straight in line with the arm, no offset angle: narrow neck with five oval holes, wider plate with two long slots and cut front corners, a flat finger lift on the side away from the spindle.",
        "The maker mark on the plate stays blank.",
        "Cartridge and screws are the buyer's own: none are supplied.",
    ],
    refs=[
        ("COLL", "from above and from the side"),
        ("LEFT3", "original headshell on a real unit"),
        ("M10", "headshell with cartridge"),
        ("M3", "supplied part"),
    ],
    build=["Flat plate from the outline with its holes, flange and finger lift."],
    unknown=["height profile: the neck and the flange are seen from two sides only"],
)
P.part(
    "rear_shaft",
    "Rear shaft",
    "other",
    dict(dia=a3(9.0, tol=0.6), h=a3(45.0, "from the block to the end of the stub", 1.5)),
    dims=dict(
        collar_dia=a3(15.5, tol=2),
        collar_len=a3(5.0, tol=1.5),
        stub_dia=a3(12.3, tol=0.8),
        stub_from=a3(56.5, "behind the pivot", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="arm axis 13 behind the pivot; runs to the rear",
        solids=[
            dict(rz=[[0, 0], [7.75, 0], [7.75, 5.0], [4.5, 5.2], [4.5, 43.0], [6.15, 43.2], [6.15, 48.4], [5.6, 49.0], [0, 49.0]])
        ],
        c="photo",
        src=VIDEO,
        tol=1.0,
    ),
    look=dict(type="other"),
    material="steel",
    colour="#cfcfd2",
    finish="bright",
    refs=[("COLL", "shaft between block and weight"), ("LEFT", "stub behind the weight")],
    build=["Revolve the profile."],
)
P.part(
    "counterweight",
    "Balance weight",
    "other",
    dict(dia=a3(25.0, tol=0.6), h=a3(26.5, "length", 1.0)),
    dims=dict(chamfer=photo(1.2, "COLL+LEFT", tol=0.4)),
    profile=dict(
        kind="revolve",
        base="front end; runs to the rear",
        rz=[[0, 0], [11.3, 0], [12.5, 1.2], [12.5, 25.3], [11.3, 26.5], [0, 26.5]],
        c="photo",
        src=VIDEO,
        tol=0.6,
    ),
    look=dict(type="counterweight"),
    material="brass, plated (est)",
    colour="#c4c5c9",
    finish="satin silver",
    motion=dict(kind="slide along the shaft", travel_mm=6, note="in the five stills it stands up to 6 mm apart"),
    refs=[("LEFT", "weight"), ("COLL", "weight close up"), ("LEFT3", "weight"), ("M12", "balance")],
    build=["Revolve the profile."],
)
P.part(
    "pressure_bar",
    "Stylus pressure bar",
    "other",
    dict(dia=a3(8.3, tol=0.5), h=a3(66.9, "length, from 25.6 behind the pivot to 41.3 in front", 1.0)),
    dims=dict(
        slot_len=v3(47.5, tol=1),
        slot_w=v3(2.6, tol=0.6),
        axis_above_arm=a3(19.7, tol=1.5),
        marks_mm=[-2.9, 5.4, 13.5, 21.8, 29.1],
    ),
    profile=dict(
        kind="solids",
        base="arm axis at the pivot",
        solids=[
            dict(cyl=[8.3, 66.9], at=[0, -25.6, 19.7], axis=Y, bevel=0.4),
            dict(box=[2.6, 47.5, 6], r=1.2, at=[0, 13.75, 20.5], cut=True),
            dict(box=[2.4, 47, 0.5], at=[0, 13.75, 20.4], colour="#101012"),
        ]
        + [dict(box=[1.6, 0.5, 0.12], at=[2.35, y, 23.2], turn=0, colour="#161618") for y in (-2.9, 5.4, 13.5, 21.8, 29.1)],
        c="photo",
        src=VIDEO,
        tol=0.8,
    ),
    look=dict(type="other"),
    material="aluminium",
    colour="#cdced1",
    finish="satin silver, black scale 0 to 4",
    detail=[
        "A round bar on top of the arm block, along the arm. A slot runs along its top; the black knob slides in it and tightens a spring (dynamic balance).",
        "Marks 0, 1, 2, 3, 4 beside the slot, 0 toward the weight.",
    ],
    refs=[
        ("TOP", "bar, slot and marks"),
        ("LEFT", "bar with its knob"),
        ("COLL", "bar from the rear"),
        ("M12", "stylus pressure 0 to 4 g"),
    ],
    build=["Round bar with a slot along the top."],
)
P.part(
    "pressure_knob",
    "Stylus pressure knob",
    "knob",
    dict(dia=v3(10.5, tol=0.8), h=v3(5.0, "from the bar to its top", 1.2)),
    dims=dict(ribs=est(24, "fine knurl, not countable", 8)),
    profile=dict(
        kind="solids",
        base="top of the bar",
        solids=[
            dict(
                xy=R2(
                    [
                        ((5.25 - (0.3 if k % 2 else 0)) * cos(rad(7.5 * k)), (5.25 - (0.3 if k % 2 else 0)) * sin(rad(7.5 * k)))
                        for k in range(48)
                    ]
                ),
                h=4.6,
            ),
            dict(cyl=[9.6, 0.4], at=[0, 0, 4.6]),
        ],
        c="photo",
        src=VIDEO,
        tol=0.8,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="metal",
    colour="#1a1a1c",
    finish="black, knurled",
    motion=dict(kind="slide along the bar", travel_mm=32, scale="0 to 4 g"),
    refs=[("TOP", "black knob"), ("LEFT", "on the bar"), ("LEFT3", "on the bar"), ("M12", "named")],
    build=["Knurled disc."],
)
pt = lambda r, a, h: [round(r * sin(rad(a)), 2), round(-r * cos(rad(a)), 2), h]
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(
        w=v3(52.0, "from the pedestal to the clip", 3), d=v3(56.0, tol=4), h=v3(20.0, "from the pads to the top of the clip", 3)
    ),
    dims=dict(
        pad1_dia=v3(15.5, tol=0.8),
        pad1_r=v3(42.0, "from the pivot", 1),
        pad1_deg=v3(48.5, tol=2),
        pad2_dia=v3(16.0, tol=1),
        pad2_r=v3(32.0, "from the pivot", 3),
        pad2_deg=v3(112.0, tol=3),
        clip_x=v3(279.0, tol=1.5),
        clip_y=v3(95.0, tol=1.5),
        holds_tube_at=photo(63.0, "REAR", "from the pivot, arm at rest", 2),
    ),
    profile=dict(
        kind="solids",
        base="14 above the top face; the point is the pivot",
        solids=[
            dict(cyl=[15.5, 5.0], at=pt(42.0, 48.5, 2.5), bevel=0.6),
            dict(path=[pt(17, 60, 2.0), pt(30, 52, 3.2), pt(42, 48.5, 4.0)], dia=5.0),
            dict(cyl=[16.0, 5.0], at=pt(32.0, 112.0, 0), bevel=0.6),
            dict(path=[pt(16, 100, 2), pt(32, 112, 2.5)], dia=5.0),
            dict(path=[pt(32, 112, 2.5), pt(45, 113.5, 4.5), pt(55.5, 114, 9)], dia=4.4),
            dict(
                pts=[
                    [-7, 7],
                    [7, 7],
                    [7, 22],
                    [4.9, 22],
                    [4.9, 17],
                    [3.4, 14.6],
                    [0, 13.6],
                    [-3.4, 14.6],
                    [-4.9, 17],
                    [-4.9, 22],
                    [-7, 22],
                ],
                d=6.0,
                turn=24,
                at=pt(56.5, 114, 0),
                colour="#121214",
            ),
        ],
        c="photo",
        src=VIDEO + "+REAR",
        tol=2.5,
    ),
    look=dict(type="arm_rest"),
    material="metal, black plastic clip",
    colour="#b9babd",
    finish="satin silver",
    detail=[
        "Two round pads on short links beside the pedestal; the second carries the black clip that holds the tube at rest.",
        "The long black arcs in the video stills were made by the owner and do not belong to the unit.",
    ],
    refs=[("LEFT", "pads and clip"), ("TOP", "from above"), ("REAR", "arm resting in the clip"), ("M12", "named")],
    build=["Two discs, two links, one U-shaped clip."],
    unknown=["how the links are joined: partly hidden under the arm"],
)
P.part(
    "ep_adaptor",
    "EP record adapter (supplied, loose)",
    "other",
    dict(dia=est(38.0, "45 rpm record hole 38.2", 0.3), h=est(7.0, "usual", 3)),
    dims=dict(hole_dia=est(7.3, "spindle", 0.1)),
    profile=dict(
        kind="revolve", rz=[[3.65, 0], [19.0, 0], [19.0, 6.5], [18.5, 7.0], [3.65, 7.0], [3.65, 0]], c="est", src="M3", tol=2
    ),
    look=dict(type="ep_adaptor"),
    material="plastic or aluminium (not said)",
    colour="#a8a8ac",
    finish="plain",
    refs=[("M3", "in the list of supplied parts"), ("M9", "use")],
    build=["Disc with a hole."],
    unknown=["no picture; there is no seat for it on the unit"],
)

# ---- places --------------------------------------------------------------------------------------------------------------
P.place("upper_shell", "body", MX, MY, z(-25))
P.place("lower_shell", "lower", MX, MY, z(-52), parent="body")
P.place("tray", "tray", MX, MY, est(0.0, "lies on the desk", 0.5), parent="lower")
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot_thread", f"thread_{n}", man(a, "M15", tol=3), man(b, "M15", tol=3), z(-53, "M15", tol=3), parent="lower")
    P.place(
        "insulator",
        f"insulator_{n}",
        man(a, "M15", tol=3),
        man(b, "M15", tol=3),
        est(-9.0, "screwed on, it lifts the unit by about 9 mm; set the unit higher when shown", 10),
        parent="lower",
        shown=False,
    )
for n, a in (("l", 102), ("r", 353)):
    P.place(
        "strap_hook",
        f"strap_hook_{n}",
        man(a, "M15", tol=3),
        man(420.0, "M15", tol=3),
        z(-55, "M15", tol=3),
        parent="lower",
        shown=False,
    )
P.place("well", "deck.well", CX, CY, est(HD - 8.0, "floor of the gap not seen", 4), parent="body")
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=HD - 3.0,
    h=17.0,
    strobe=dict(kind="bars", count=180, pitch_deg=2.0, bar_mm=[2.5, 11.3], cone=[[163.9, 3.8], [153.3, 12.8]]),
)
P.place("slip_mat", "deck.slip_mat", CX, CY, v3(HD + 14.0, tol=0.8), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=HD + 15.9)
x, y = at(168, 180)
P.put(
    "pitch_lever",
    "deck.pitch",
    (photo(x, "COLL+HERO", "shown at the middle of its way", 1.5), photo(y, "COLL+HERO", tol=1.5)),
    "deck",
    "PITCH lever",
    label="PITCH",
    slot=dict(x0=59.4, x1=395.4, y=458.0, w=3.0),
    arc=dict(centre=[227.4, 290.0], r=168.0, from_deg=90, to_deg=270),
    range="+-60 %",
    manual_ref="PITCH CONTROL",
)
for sd, n, k in (("left", "1", 0), ("right", "2", 1)):
    m = (lambda v: v) if not k else (lambda v: round(454.9 - v, 2))
    X = m(30.5)
    P.place(
        "fader_plate", f"{sd}.plate", top(m(30.65)), top(290.4), top(HD - 1.5), parent="body", rot=None, mirror=bool(k) or None
    )
    for i, (a, b) in enumerate(
        (
            ((16.3, 244.3), (45.4, 244.1), (16.3, 336.7), (45.7, 336.8)),
            ((439.1, 244.2), (409.8, 244.1), (438.7, 336.6), (409.2, 336.7)),
        )[k]
    ):
        P.place(
            "plate_screw",
            f"{sd}.screw_{i + 1}",
            v3(a, tol=0.3),
            v3(b, tol=0.3),
            v3(HD, tol=0.4),
            rot=20 * i,
            parent=f"{sd}.plate",
            face="top",
        )
    P.put(
        "fader_cap",
        f"{sd}.level",
        (top(X), top(267.0, "shown at the top end")),
        sd,
        f"PGM {n} LEVEL fader",
        label="LEVEL",
        group_label=f"PGM {n}",
        slot=dict(x=X, y0=262.0, y1=317.3, w=2.0),
        travel_mm=45.2,
        range="0 to 10",
        orientation="vertical",
        legend="10 to 0",
        manual_ref=f"PGM {n} LEVEL",
    )
P.place("crossfader_plate", "crossfader.plate", top(227.5), top(484.0), top(HD - 1.5), parent="body")
for i, (a, b) in enumerate(((154.1, 459.1), (301.3, 458.5), (162.1, 511.6), (293.0, 511.2))):
    P.place(
        "plate_screw",
        f"crossfader.screw_{i + 1}",
        v3(a, tol=0.3),
        v3(b, tol=0.3),
        v3(HD, tol=0.4),
        rot=15 * i,
        parent="crossfader.plate",
        face="top",
    )
P.put(
    "fader_cap",
    "crossfader.fader",
    (top(226.5), top(495.5)),
    "crossfader",
    "Crossfader",
    type="crossfader",
    label="PGM1",
    group_label="PGM2",
    slot=dict(y=495.5, x0=199.5, x1=253.5, w=2.6),
    travel_mm=45.5,
    orientation="horizontal",
    manual_ref="CROSS FADER",
)
NAMES = dict(
    quartz=("QUARTZ LOCK", "QUARTZ LOCK button"),
    reverse=("REVERSE", "REVERSE button"),
    speed=("33 / 45 rpm", "33 / 45 button"),
    start=("START / STOP", "START / STOP button"),
)
for k, sd in enumerate(("left", "right")):
    for i, x, y in BTN:
        x = x if not k else round(455 - x, 2)
        ax = lean(x, y)
        big = i == "start"
        P.place(
            "button_start" if big else "button_small",
            f"{sd}.{i}.cap",
            v3(x, tol=0.3),
            v3(y, tol=0.3),
            v3(round(HD + on_field(x, y), 2), "on the sloping field", 0.6),
            axis=ax,
            parent="body",
        )
        P.control_of(
            [f"{sd}.{i}.cap"],
            f"{sd}.{i}",
            (v3(x, tol=0.3), v3(y, tol=0.3)),
            sd,
            NAMES[i][1] + f", {sd}",
            "button",
            c="photo",
            src=VIDEO,
            dia=17.0 if big else 12.6,
            h=1.5,
            label=NAMES[i][0],
            photo_color="#b9bbc1",
            tilt_out_deg=19.0,
            base_z=round(on_field(x, y), 2),
            manual_ref=NAMES[i][0],
        )
for i, x, y in (("quartz", 55.3, 360.4), ("reverse", 68.3, 386.2), ("speed", 85.5, 410.2)):
    for k, sd in enumerate(("left", "right")):
        q = x if not k else round(455 - x, 2)
        P.put(
            "led",
            f"{sd}.{i}_light",
            (v3(q, tol=0.3), v3(y, tol=0.3)),
            sd,
            f"{NAMES[i][0]} light, {sd}",
            z_base=round(HD + on_field(q, y) - 0.15, 2),
            light_color="#ff2a1c",
        )
P.put(
    "led",
    "master.power_light",
    (v3(289.9, tol=0.3), v3(114.6, tol=0.3)),
    "master",
    "POWER light",
    label="POWER",
    light_color="#ff2a1c",
)
for i, x, y, g, n, lab in (
    ("left.low", 66.4, 195.2, "left", "LOW, PGM 1", "LOW"),
    ("left.hi", 81.1, 173.7, "left", "HI, PGM 1", "HI"),
    ("left.trim", 98.7, 154.4, "left", "TRIM, PGM 1", "TRIM"),
    ("right.low", 388.7, 195.3, "right", "LOW, PGM 2", "LOW"),
    ("right.hi", 373.7, 173.7, "right", "HI, PGM 2", "HI"),
    ("right.trim", 356.2, 154.5, "right", "TRIM, PGM 2", "TRIM"),
    ("master.level", 314.2, 124.1, "master", "MASTER LEVEL", "MASTER LEVEL"),
):
    P.put(
        "knob",
        i,
        (v3(x, tol=0.3), v3(y, tol=0.3)),
        g,
        n,
        label=lab,
        group_label="EQ" if lab in ("LOW", "HI") else None,
        legend=dict(LOW="-24dB, +12dB", HI="-12dB, +12dB").get(lab, "MIN, MAX"),
        manual_ref=lab,
    )
for (i, x, y, w, d, a), q, n, lab, leg in zip(
    SWITCH,
    ("switch_input", "switch_monitor", "switch_pitch", "switch_mute", "switch_input"),
    ("PHONO / LINE 1 switch", "MONITOR SELECT switch", "PITCH MODE switch", "MASTER MUTE switch", "PHONO / LINE 2 switch"),
    ("PHONO", "MONITOR SELECT", "PITCH MODE", "MASTER MUTE", "PHONO"),
    ("PHONO, LINE 1", "PGM 1, MASTER, PGM 2", "90L, 180, 90R", "OFF, ON", "PHONO, LINE 2"),
):
    P.place(q, i + ".lever", top(x), top(y), top(HD), rot=a if a > -70 else a + 180, parent="body")
    P.control_of(
        [i + ".lever"],
        i,
        (top(x), top(y)),
        i.split(".")[0],
        n,
        "switch",
        c="photo",
        src=VIDEO,
        w=round(abs(w * cos(rad(a))) + abs(d * sin(rad(a))) - (0.0), 1),
        d=round(abs(w * sin(rad(a))) + abs(d * cos(rad(a))), 1),
        h=12.5,
        rotation_deg=a,
        slot_mm=[w, d],
        label=lab,
        legend=leg,
        manual_ref=lab,
    )
# walls
bz = lambda v, src="M7", tol=1.0: drw(round(HD + v, 2), src, "height against the opening in the silver shell", tol)
P.place(
    "rear_panel",
    "rear.panel",
    man(227.5, "M7"),
    photo(4.0, "REAR", "sunk behind the wall", 1.5),
    bz(-31.0),
    face="rear",
    parent="body",
)
for i, n, x, g in (
    ("line2", "LINE 2 in", 261.7, "LINE 2"),
    ("master", "MASTER OUT", 248.1, "MASTER OUT"),
    ("line1", "LINE 1 in", 234.5, "LINE 1"),
):
    P.put(
        "rca_white",
        f"rear.{i}_l",
        (wall(x), bz(-20.5)),
        "rear",
        f"{n}, left",
        face="rear",
        face_y=3.0,
        label="L",
        group_label=g,
        manual_ref=g,
    )
    P.put(
        "rca_red",
        f"rear.{i}_r",
        (wall(x), bz(-33.5)),
        "rear",
        f"{n}, right",
        face="rear",
        face_y=3.0,
        label="R",
        group_label=g,
        manual_ref=g,
    )
for i, x in ((1, 254.9), (2, 241.3)):
    P.place("panel_screw", f"rear.screw_{i}", wall(x), photo(3.0, "REAR", tol=1.5), bz(-27.0), face="rear", parent="rear.panel")
P.place(
    "cord_grommet",
    "rear.ac_cord",
    wall(177.7, tol=2),
    photo(3.0, "REAR", tol=1.5),
    bz(-30.5, tol=2),
    face="rear",
    parent="rear.panel",
)
P.put(
    "power_rocker",
    "left.power",
    (photo(73.8, "REAR", tol=1.0), photo(HD - 22.5, "REAR", tol=1.5)),
    "rear",
    "POWER switch",
    face="left",
    face_x=150.6,
    manual_ref="POWER",
)
P.put(
    "jack_35",
    "phones.jack_35",
    (man(488.0, "M6", "callout of the drawing", 4), man(HD - 27.0, "M6", tol=4)),
    "phones",
    "PHONES 2, 3.5 mm",
    face="left",
    face_x=147.4,
    manual_ref="PHONES 2",
)
P.put(
    "phones_dial",
    "phones.level",
    (
        man(511.0, "M6", "PHONES / LEVEL is printed above it; the early unit has jack and wheel the other way round", 6),
        man(HD - 27.0, "M6", tol=4),
    ),
    "phones",
    "PHONES LEVEL",
    face="left",
    face_x=150.2,
    manual_ref="PHONES LEVEL",
)
P.put(
    "jack_63",
    "phones.jack_63",
    (man(505.0, "M6", "callout of the drawing; PHONES is printed above it", 8), man(HD - 27.0, "M6", tol=4)),
    "phones",
    "PHONES 1, 6.3 mm",
    face="right",
    face_x=305.5,
    manual_ref="PHONES 1",
)
for i, x, n in (("curve", 193.0, "C.F. CURVE switch"), ("reverse", 262.0, "C.F. REVERSE switch")):
    P.put(
        "slide_switch",
        f"crossfader.{i}",
        (man(x, "M6", "callout of the drawing; the early unit has one near x 225", 12), photo(HD - 19.0, "HERO", tol=3)),
        "crossfader",
        n,
        face="front",
        manual_ref=n.replace(" switch", ""),
    )
for sd, x in (("left", 17.0), ("right", 438.0)):
    P.put(
        "slide_switch",
        f"{sd}.if_reverse",
        (man(x, "M6", "callout of the drawing", 4), man(HD - 19.0, "M6", tol=4)),
        sd,
        f"I.F. REVERSE switch, {sd}",
        face="front",
        face_y=348.9,
        manual_ref="I.F. REVERSE",
    )
# tonearm
P.place("arm_ring", "tonearm.ring", PX, PY, v3(HD - 3.5, tol=1), parent="body")
P.place("arm_gap", "tonearm.gap", PX, PY, est(HD - 4.0, "dark groove", 1.5), parent="body")
for i, a in enumerate((30, 90, 150, 210, 270, 330)):
    x, y = at(53.0, a, (227.4, 71.7))
    P.place(
        "arm_ring_screw",
        f"tonearm.ring_screw_{i + 1}",
        v3(x, tol=0.3),
        v3(y, tol=0.3),
        v3(HD - 1.5, tol=0.5),
        rot=17 * i,
        face="top",
        parent="tonearm.ring",
    )
P.place("arm_base", "tonearm.base", PX, PY, a3(HD - 1.5, tol=1), parent="body")
P.place("pedestal", "tonearm.pedestal", PX, PY, a3(HD + 9.0, tol=2), parent="tonearm.base")
x, y = at(18.4, 240, (227.4, 71.7))
P.place(
    "height_lock",
    "tonearm.height_lock.screw",
    v3(x, tol=1),
    v3(y, tol=1),
    v3(HD + 8.7, tol=1),
    axis=(sin(rad(240)), -cos(rad(240)), 0),
    parent="tonearm.base",
)
AZ = a3(HD + AX, "arm axis at the lowest height setting; the unit in the rear picture is set 11 higher", 1.0)
for q, i, par in (
    ("arm_block", "tonearm.block", "tonearm.pedestal"),
    ("arm_tube", "tonearm.tube", "tonearm.block"),
    ("headshell", "tonearm.headshell.shell", "tonearm.locking_nut.nut"),
    ("pressure_bar", "tonearm.pressure_bar", "tonearm.block"),
):
    P.place(q, i, PX, PY, AZ, rot=ROT, parent=par)
ln = lambda rho, tol=1.0: (a3(arm(rho)[0], tol=tol), a3(arm(rho)[1], tol=tol))
P.place("lock_nut", "tonearm.locking_nut.nut", *ln(129.0), AZ, axis=(*V, 0), parent="tonearm.tube")
P.place("rear_shaft", "tonearm.rear_shaft", *ln(-13.0), AZ, axis=(-V[0], -V[1], 0), parent="tonearm.block")
P.place("counterweight", "tonearm.balance_weight.weight", *ln(-30.0, 3), AZ, axis=(-V[0], -V[1], 0), parent="tonearm.rear_shaft")
P.place(
    "pressure_knob",
    "tonearm.stylus_pressure.knob",
    *[v3(q, tol=1) for q in arm(4.5, 1.0)],
    v3(HD + 60.0, tol=1.5),
    parent="tonearm.pressure_bar",
)
P.place("arm_rest", "tonearm.arm_rest.rest", PX, PY, v3(HD + 14.0, tol=3), parent="tonearm.pedestal")
P.place("ep_adaptor", "ep_adaptor", 480.0, 60.0, 0.0, shown=False)
G = lambda i, name, type, at_, pieces, **k: P.control_of(pieces, i, at_, "tonearm", name, type, c="photo", src=VIDEO, **k)
G(
    "tonearm.arm",
    "Tone arm (straight, dynamic balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.ring",
        "tonearm.gap",
        "tonearm.base",
        "tonearm.pedestal",
        "tonearm.block",
        "tonearm.tube",
        "tonearm.rear_shaft",
        "tonearm.pressure_bar",
    ],
    dia=118.0,
    h=60.0,
    tonearm=dict(
        kind="straight arm, no offset angle, dynamic balance by a spring, detachable headshell",
        pivot=dict(x=227.4, y=71.7),
        effective_length_mm=196.5,
        offset_angle_deg=0,
        pivot_to_spindle_mm=218.3,
        underhang_mm=21.8,
        rest_deg=111.5,
        shown_deg=ANG,
        axis_above_top_mm=AX,
        tube_dia_mm=9.1,
        tube_path_rest_xy={
            "points": [[227.4, 71.7], [303.2, 176.1]],
            "note": "as the model shows the arm (144 degrees); in its rest the arm points to 111.5 degrees",
        },
        arm_axis_h_mm=36.3,
        headshell={
            "root_xy": [313.5, 190.2],
            "plate_len_mm": 46.8,
            "plate_w_mm": 22.0,
            "plate_t_mm": 2.0,
            "finger_lift_len_mm": 23.0,
            "nut_dia_mm": 12.6,
            "nut_len_mm": 15.0,
        },
        rest_stylus=dict(x=round(227.4 + 196.5 * sin(rad(111.5)), 1), y=round(71.7 - 196.5 * cos(rad(111.5)), 1)),
        rear_stub=dict(length_mm=62.0, dia_mm=9.0),
        counterweight=dict(centre_behind_pivot_mm=43.3, dia_mm=25.0, length_mm=26.5),
    ),
    manual_ref="TONEARM",
)
g = lambda rho: tuple(photo(q, VIDEO, tol=1.0) for q in arm(rho))
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    g(-43.3),
    ["tonearm.balance_weight.weight"],
    dia=25.0,
    h=48.8,
    part_of="tonearm.arm",
)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure knob",
    "stylus_pressure_ring",
    g(4.5),
    ["tonearm.stylus_pressure.knob"],
    dia=10.5,
    h=65.0,
    part_of="tonearm.arm",
    legend="0 1 2 3 4",
)
G(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    g(173.0),
    ["tonearm.headshell.shell"],
    w=22.0,
    d=53.8,
    h=41.0,
    rotation_deg=ROT,
    part_of="tonearm.arm",
)
G(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    g(136.5),
    ["tonearm.locking_nut.nut"],
    dia=12.6,
    h=42.6,
    part_of="tonearm.arm",
)
G(
    "tonearm.height_ring",
    "Arm height pedestal",
    "arm_height_ring",
    (PX, PY),
    ["tonearm.pedestal"],
    dia=41.0,
    h=23.0,
    scale="9 mm range",
)
x, y = at(31, 240, (227.4, 71.7))
G(
    "tonearm.height_lock",
    "Arm height lock screw",
    "tonearm_lock",
    (v3(x, tol=1), v3(y, tol=1)),
    ["tonearm.height_lock.screw"],
    dia=12.7,
    h=15.0,
)
G(
    "tonearm.arm_rest",
    "Arm rest",
    "arm_rest",
    (v3(279.0, tol=1.5), v3(95.0, tol=1.5)),
    ["tonearm.arm_rest.rest"],
    dia=14.0,
    h=36.0,
)

# ---- printing ------------------------------------------------------------------------------------------------------------
INK, LV = "#1a1a1c", 0.06


def say(t, x0, y0, x1, y1, src="TOP", **k):
    P.print(
        "printed_text",
        [x0, y0, x1, y1],
        src,
        text=t,
        size_mm=round(y1 - y0, 2),
        color=k.pop("color", INK),
        level=k.pop("level", LV),
        **k,
    )


def bar(x0, y0, x1, y1, w, src="TOP", **k):
    P.print(
        "printed_line",
        [
            round(min(x0, x1) - w / 2, 2),
            round(min(y0, y1) - w / 2, 2),
            round(max(x0, x1) + w / 2, 2),
            round(max(y0, y1) + w / 2, 2),
        ],
        src,
        points=[[x0, y0], [x1, y1]],
        line_mm=w,
        color=k.pop("color", INK),
        level=k.pop("level", LV),
        **k,
    )


def lean_text(t, x, y, deg, w, h, src="TOP", **k):
    """a word on a straight line that leans: written as letters on a very large circle"""
    R = 2000.0
    c = [round(x - R * sin(rad(deg)), 2), round(y + R * cos(rad(deg)), 2)]
    q = math.degrees(w / 2 / R)
    a, b = abs(w * cos(rad(deg))) / 2 + h / 2, abs(w * sin(rad(deg))) / 2 + h / 2
    P.print(
        "printed_arc_text",
        [round(x - a, 2), round(y - b, 2), round(x + a, 2), round(y + b, 2)],
        src,
        text=t,
        centre=c,
        r_mm=R - h / 2,
        from_deg=round(deg - q, 4),
        to_deg=round(deg + q, 4),
        size_mm=h,
        level=LV,
        color=INK,
        leans_deg=deg,
        note="straight word, leaning clockwise by leans_deg; the circle is only a way to write it",
        **k,
    )


def ring_text(t, r, a0, a1, h, src="TOP", **k):
    P.print(
        "printed_arc_text",
        [
            round(min(at(q, a)[0] for q in (r, r + h) for a in (a0, a1)), 2),
            round(min(at(q, a)[1] for q in (r, r + h) for a in (a0, a1)), 2),
            round(max(at(q, a)[0] for q in (r, r + h) for a in (a0, a1)), 2),
            round(max(at(q, a)[1] for q in (r, r + h) for a in (a0, a1)), 2),
        ],
        src,
        text=t,
        centre=[227.4, 290.0],
        r_mm=r,
        from_deg=a0,
        to_deg=a1,
        size_mm=h,
        level=LV,
        color=INK,
        note="letters stand on a circle about the spindle; degrees from the rear edge, clockwise seen from above",
        **k,
    )


# frame lines and scales of the three fader plates
P.print(
    "printed_path",
    [11, 239.3, 50.3, 341.5],
    "TOP",
    points=(lambda L: L + L[:1])(R2(rounded_poly(PLATE_L, 5.0))),
    line_mm=0.7,
    color="#2a2a2c",
    level=LV,
    note="gap round the plate",
)
P.print(
    "printed_path",
    [404.7, 239.3, 444, 341.5],
    "TOP",
    points=(lambda L: L + L[:1])(R2(rounded_poly(mir(PLATE_L), 5.0))),
    line_mm=0.7,
    color="#2a2a2c",
    level=LV,
    note="gap round the plate",
)
P.print(
    "printed_path",
    [148.2, 457, 306.8, 517],
    "LEFT",
    points=(lambda L: L + L[:1])(R2(XFP)),
    line_mm=0.8,
    color="#2a2a2c",
    level=LV,
    note="gap round the plate",
)
for k in range(11):
    y = round(267.8 + 4.52 * k, 2)
    for a, b in ((16.5, 28), (33, 43.7), (409.5, 421), (426, 437.5)):
        bar(a, y, b, y, 0.35)
    t = str(10 - k)
    w = 2.6 if k == 0 else 1.4
    say(t, 16.4, round(y - 2.5, 2), round(16.4 + w, 2), round(y - 0.6, 2))
    say(t, round(437.4 - w, 2), round(y - 2.5, 2), 437.4, round(y - 0.6, 2))
for y in (251.5, 328.9):
    bar(16.8, y, 43.5, y, 1.5)
    bar(411.4, y, 438.1, y, 1.5)
for x in (30.5, 424.4):
    say("LEVEL", x - 5.5, 255.0, x + 5.5, 258.0)
say("PGM 1", 24.5, 323.5, 36.5, 326.0)
say("PGM 2", 418.4, 323.5, 430.4, 326.0)
for k in range(11):
    x = round(204.0 + 4.54 * k, 2)
    bar(x, 483.5, x, 493.5, 0.35, "LEFT")
    bar(x, 498.0, x, 507.5, 0.35, "LEFT")
for x in (188.5, 265.0):
    bar(x, 482.0, x, 509.0, 1.9, "LEFT")
bar(174.5, 509.0, 188.0, 509.0, 0.4, "LEFT")
bar(265.5, 509.0, 278.0, 509.0, 0.4, "LEFT")
say("PGM1", 176.0, 505.0, 186.0, 508.3, "LEFT")
say("PGM2", 267.5, 505.0, 277.8, 508.3, "LEFT")
say("C.F. CURVE", 217.0, 509.5, 237.0, 512.0, "LEFT")
bar(217.5, 513.6, 235.0, 513.6, 0.3, "LEFT")
P.print("printed_dots", [225.9, 513.9, 227.1, 515.1], "LEFT", points=[[226.5, 514.5]], dot_mm=1.1, color=INK, level=LV)
P.print(
    "printed_path",
    [207.0, 512.0, 216.0, 515.0],
    "LEFT",
    points=[[207.0, 512.2], [213.5, 512.4], [215.3, 513.2], [216.0, 515.0]],
    line_mm=0.3,
    color=INK,
    level=LV,
    note="sign of the soft curve",
)
P.print(
    "printed_path",
    [239.0, 512.0, 248.0, 515.0],
    "LEFT",
    points=[[239.0, 512.2], [246.5, 512.2], [246.7, 515.0], [248.0, 515.0]],
    line_mm=0.3,
    color=INK,
    level=LV,
    note="sign of the sharp curve",
)
say("PHONES", 155.0, 485.0, 170.0, 487.5, "LEFT")
say("PHONES", 157.0, 498.0, 171.0, 500.0, "LEFT")
say("LEVEL", 157.0, 502.0, 168.0, 504.0, "LEFT")
say("PHONES", 283.0, 492.5, 297.0, 495.0, "LEFT")
P.brand([155, 466, 186, 481], "LEFT", "model logo", level=LV)
P.brand([267, 465, 299, 482], "LEFT", "partner logo", level=LV)
P.brand([203, 520, 247, 528], "HERO", "maker logo on the front slope", level=-3.0)
P.brand([180, 215, 275, 235], "LEFT", "maker logo on the slip mat", level=16.5)
say(
    "PROFESSIONAL",
    178.0,
    338.0,
    224.0,
    342.5,
    "LEFT",
    level=15.96,
    color="#c9cacd",
    note="slip mat, place +-10 mm: the mat turns",
)
say(
    "DIRECT-DRIVE TURNTABLE",
    178.0,
    345.0,
    277.0,
    349.5,
    "LEFT",
    level=15.96,
    color="#c9cacd",
    note="slip mat, place +-10 mm: the mat turns",
)
# pitch scale round the platter and its legend
P.print(
    "printed_ticks",
    [55, 285, 400, 463],
    "TOP",
    centre=[227.4, 290.0],
    r0=167.0,
    r1=171.0,
    marks=[[90 + 7.5 * k, 3.0] for k in range(25) if k % 6],
    color="#111113",
    level=LV,
)
P.print(
    "printed_ticks",
    [54, 280, 401, 463.5],
    "TOP",
    centre=[227.4, 290.0],
    r0=167.0,
    r1=172.5,
    marks=[[a, 20.0] for a in (90, 135, 180, 225, 270)],
    color="#111113",
    level=LV,
    note="wide blocks at 0 and at the ends of the scales",
)
for r in (183.0, 185.8):
    a0, a1 = (math.degrees(math.asin((x - 227.4) / r)) for x in (193, 262))
    P.print(
        "printed_path",
        [193, 470, 262, 476],
        "LEFT",
        points=R2([at(r, 180 - (a0 + (a1 - a0) * k / 12)) for k in range(13)]),
        line_mm=0.35,
        color=INK,
        level=LV,
    )
for t, x, y, dg in (("90L", 202.0, 471.0, 8.0), ("90R", 252.5, 471.0, -8.0), ("180", 218.5, 476.8, 2.5)):
    P.print(
        "printed_fill",
        [round(x - 4.25, 2), round(y - 2.2, 2), round(x + 4.25, 2), round(y + 2.2, 2)],
        "LEFT",
        corner_r=2.1,
        text=t,
        text_color="#d6d7da",
        color=INK,
        level=LV + 0.02,
        leans_deg=dg,
    )
for t, a, b, c, e in (
    ("+60", 189, 474, 195, 476.5),
    ("0", 208.8, 475.8, 210.2, 478.2),
    ("-60", 226, 477, 231, 479.4),
    ("0", 243.8, 476.3, 245.2, 478.7),
    ("+60", 259, 473.8, 265, 476.2),
):
    say(t, a, b, c, e, "LEFT")
say("PITCH", 221.5, 470.5, 232.0, 473.0, "LEFT")
# button fields
for t, a0, a1, b0, b1 in (
    ("QUARTZ LOCK", 249.2, 239.9, 120.5, 111.5),
    ("REVERSE", 237.9, 231.9, 128.2, 122.4),
    ("33 / 45 rpm", 229.2, 222.6, 137.8, 131.3),
    ("START / STOP", 219.1, 210.7, 149.3, 140.9),
):  # the last one on the right is hidden by an arm in every still: mirrored
    ring_text(t, 176.9, a0, a1, 2.7, "LEFT+LEFT2+LEFT3", reads="from outside")
    ring_text(t, 176.9, b0, b1, 2.7, "LEFT+LEFT2+LEFT3", reads="from outside")
# knobs
for x, y in ((66.4, 195.2), (81.1, 173.7), (98.7, 154.4), (388.7, 195.3), (373.7, 173.7), (356.2, 154.5), (314.2, 124.1)):
    P.print(
        "printed_ticks",
        [round(x - 9.6, 2), round(y - 9.6, 2), round(x + 9.6, 2), round(y + 8.4, 2)],
        "TOP",
        centre=[x, y],
        r0=8.3,
        r1=9.6,
        marks=[[a, 0.35] for a in range(-150, 151, 30)],
        color=INK,
        level=LV,
    )
for t, x0, x1, y0, y1 in (
    ("TRIM", 101.0, 109.2, 141.8, 144.1),
    ("MIN", 89.9, 95.0, 162.9, 164.9),
    ("MAX", 102.9, 109.2, 162.9, 164.9),
    ("HI", 93.6, 96.4, 169.4, 171.2),
    ("-12dB", 70.9, 78.7, 182.1, 184.2),
    ("+12dB", 83.2, 91.8, 182.1, 184.2),
    ("EQ", 95.1, 99.7, 177.0, 179.5),
    ("LOW", 76.9, 83.6, 190.8, 192.9),
    ("-24dB", 55.7, 63.9, 203.7, 205.7),
    ("+12dB", 68.6, 77.2, 203.7, 205.7),
    ("TRIM", 345.4, 354.0, 143.6, 146.0),
    ("MIN", 346.8, 352.4, 163.3, 165.3),
    ("MAX", 360.1, 366.5, 163.3, 165.3),
    ("HI", 359.7, 363.0, 169.7, 171.6),
    ("-12dB", 362.8, 371.1, 182.6, 184.7),
    ("+12dB", 375.1, 384.1, 182.6, 184.7),
    ("EQ", 355.5, 360.3, 177.5, 180.0),
    ("LOW", 371.7, 378.7, 191.2, 193.5),
    ("-24dB", 377.1, 385.7, 204.2, 206.2),
    ("+12dB", 390.1, 398.9, 204.2, 206.2),
    ("MASTER", 297.1, 311.9, 112.0, 114.2),
    ("LEVEL", 297.1, 308.2, 115.6, 117.8),
    ("MIN", 304.3, 309.6, 133.0, 135.2),
    ("MAX", 317.4, 324.0, 133.0, 135.2),
    ("POWER", 283.2, 296.6, 109.0, 111.2),
):
    say(t, x0, y0, x1, y1, "TOP+LEFT+LEFT2")
for L in (
    [[96.9, 170.2, 104.7, 170.2], [104.7, 170.2, 99.3, 176.0], [95.7, 180.7, 87.9, 191.9], [87.9, 191.9, 84.9, 191.9]],
    [[358.5, 170.8, 350.4, 170.8], [350.4, 170.8, 355.8, 176.0], [359.4, 180.2, 367.5, 192.3], [367.5, 192.3, 370.3, 192.3]],
):
    P.print(
        "printed_lines",
        [min(min(q[0], q[2]) for q in L), 170.0, max(max(q[0], q[2]) for q in L), 192.5],
        "TOP+LEFT",
        points=L,
        line_mm=0.35,
        color=INK,
        level=LV,
        note="lines from EQ to HI and LOW",
    )
# switches
say("PHONO", 60.0, 214.5, 70.5, 216.9)
say("LINE 1", 56.4, 225.8, 67.0, 228.2)
say("PHONO", 384.6, 214.5, 395.1, 216.9)
say("LINE 2", 387.0, 225.8, 398.0, 228.2)
lean_text("MONITOR", 114.2, 129.9, -34.0, 16.6, 2.4)
lean_text("SELECT", 116.6, 132.7, -34.0, 13.0, 2.4)
lean_text("PGM 1", 115.1, 146.6, -34.0, 9.4, 2.1)
lean_text("PGM 2", 128.0, 137.3, -34.0, 9.4, 2.1)
lean_text("MASTER", 124.2, 146.1, -34.0, 12.6, 2.1)
bar(121.3, 141.4, 122.8, 143.6, 0.3)
lean_text("PITCH MODE", 138.3, 118.5, -27.5, 22.0, 2.4)
lean_text("90L", 137.0, 132.0, -27.5, 5.2, 2.1)
lean_text("90R", 148.3, 126.2, -27.5, 5.8, 2.1)
lean_text("180", 145.3, 133.0, -27.5, 5.0, 2.1)
bar(141.8, 128.3, 143.0, 130.6, 0.3)
bar(124.8, 121.3, 137.8, 143.4, 0.4)
lean_text("MASTER MUTE", 341.1, 133.5, 36.0, 23.4, 2.4)
lean_text("OFF", 330.9, 141.5, 36.0, 5.8, 2.1)
lean_text("ON", 339.2, 147.0, 36.0, 4.4, 2.1)
# rear panel (black, white print); heights above the desk
WH = "#d8d8da"


def rear(t, x, h, w, s_=1.9, **k):
    P.print(
        "printed_text",
        [round(x - w / 2, 2), round(HD + h - s_ / 2, 2), round(x + w / 2, 2), round(HD + h + s_ / 2, 2)],
        "M7",
        face="rear",
        text=t,
        size_mm=s_,
        color=WH,
        face_y=3.0,
        **k,
    )


for t, x, w in (("LINE 2", 261.7, 8.0), ("MASTER OUT", 248.1, 12.4), ("LINE 1", 234.5, 8.0)):
    rear(t, x, -41.6, w)
rear("L", 270.0, -20.5, 1.2)
rear("R", 270.0, -33.5, 1.4)
for x in (254.9, 241.3):
    P.print(
        "printed_lines",
        [x - 0.2, HD - 39.5, x + 0.2, HD - 15.0],
        "M7",
        face="rear",
        points=[[x, HD - 39.5, x, HD - 30.0], [x, HD - 24.0, x, HD - 15.0]],
        line_mm=0.3,
        color=WH,
        face_y=3.0,
    )
P.print(
    "printed_frame",
    [201.0, HD - 28.0, 225.6, HD - 17.5],
    "M7",
    face="rear",
    line_mm=0.3,
    color=WH,
    face_y=3.0,
    note="label with MODEL NO. and rating",
)
rear("MODEL NO. QFO", 213.3, -20.4, 20.0, 1.6)
rear("100V 50/60Hz 15W", 213.3, -24.6, 22.0, 1.6)
P.brand([196.0, HD - 34.5, 225.6, HD - 31.0], "M7", "maker name", face="rear", face_y=3.0)
P.print(
    "printed_fill",
    [190.0, HD - 46.0, 225.6, HD - 38.0],
    "M7",
    face="rear",
    color="#e4e4e2",
    corner_r=0.4,
    face_y=3.0,
    note="white serial number label: SERIAL NO., MADE IN CHINA; the number stays blank",
)

# ---- other versions, cameras, gaps ---------------------------------------------------------------------------------------
P.extra["versions"] = [
    dict(
        name="QFO LE (limited edition, later)",
        same="shape of the case, platter with bars, plates, buttons",
        different=[
            "case black; red headshell",
            "arm black, without the stylus pressure bar: static balance with a larger weight",
            "arm base with eight ribs instead of six",
            "rear: SUB PHONO, MASTER OUT and LINE IN pairs and a GND terminal",
            "right side: MASTER LEVEL, SUB PHONO / LINE IN switch, TRIM; left side: MONITOR SELECT, PGM REV ON/OFF, TRIM; no EQ knobs",
        ],
        src="LE1+LE2+LE3+LE4",
        refs=[P.src[k]["url"] for k in ("LE1", "LE2", "LE3", "LE4")],
    ),
    dict(
        name="early unit of the publicity pictures",
        different=[
            "pitch scale marked +-50 instead of +-60",
            "PGM 1 LEVEL and PGM 2 LEVEL printed at the rear end of the plates",
            "gold plate screws",
            "OFF / ON / POWER printed on the rear pod above the rocker",
            "LINE instead of LINE 1 and LINE 2",
        ],
        src="HERO+COLL",
        refs=[P.src[k]["url"] for k in ("HERO", "COLL")],
    ),
    dict(name="prototype", different=["another layout of the whole top"], src="PROTO", refs=[P.src["PROTO"]["url"]]),
]
P.camera_file(
    "TOP",
    "work/cam-ff.json",
    "TOP",
    "marks: screws, buttons, lights and knobs; the arm stands 0.7 degrees further back, the owner added the black arcs",
)
P.camera_file("LEFT", "work/cam-H.json", "LEFT", None)
P.camera_file("LEFT2", "work/cam-A.json", "LEFT2", "the arm is swung in further")
P.camera_file("LEFT3", "work/cam-B.json", "LEFT3", "solved without being used for the measurements of the plates")
P.camera_file("HERO", "work/cam-hero.json", "HERO", "early unit")
P.camera_file("REAR", "work/cam-Z.json", "REAR", "small in the frame; the arm is at rest and set 11 mm higher")
P.gaps = [
    "No picture of the bottom was found: tray, threads and hook plates come from the drawing on page 15 of the manual (+-3 mm).",
    "No straight picture of the front, the left or the right side was found: jacks, phones wheel, C.F. and I.F. switches are placed from the callouts on page 6 of the manual and one small press picture (+-4 to 12 mm along the wall); their sizes are usual sizes.",
    "Published depth 524 mm, measured 533 mm in every solved still at the published width of 455 mm. Published height 130 mm fits the top of the arm block (129); with the stylus pressure bar and its knob the unit is about 143 mm high.",
    "How far the buttons stand out, the depth of the gap round the platter, wall thicknesses and plate thickness are estimates.",
    "The curve of the rounded edge is known at its two ends only.",
    "The joints of the arm rest are partly hidden in every picture.",
    "Side profile of the headshell is estimated from two pictures.",
    "The mains cable is fixed; length and plug are not published.",
    "The service manuals of the QFO and QFO LE are named at elektrotanya and the owner's manual as PDF at manualslib; both sites refuse automatic download (links kept in images.json).",
    "Reverb listing 52272509 is a repainted unit: no colour was taken from it. Colours are read from small pictures and are estimates.",
    "The arcs that hold the arm, the wood stand, stickers and the green cap in the video stills belong to the owners, not to the unit.",
]
P.brief = dict(
    summary="All-in-one scratch turntable in silver: a round case with four pods, two channel faders, a crossfader, start and speed buttons on both sides, EQ knobs along the rear and a short straight tonearm at the rear centre.",
    start_from="The turntable build (platter, slip mat, tonearm) on a case of its own; no rectangular case fits. Everything except the tonearm, the switch row at the rear right and the print is a mirror image about x 227.5.",
    new_shapes=[
        "Case outline: circle of 418 mm with four pods, one soft edge all round, flat slope in front, two button fields that slope outward by 19 degrees.",
        "Platter with 180 bright bars on a black cone instead of dots.",
        "Pitch lever on a stalk that rides round the front half of the platter in the gap.",
        "Arm base with a mirror-bright steel ring and a star of six ribs, big slotted lock screw.",
        "Eight-sided arm block with a round pressure bar and sliding black knob on top.",
        "Crossfader plate with a rear edge that follows the platter.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above, or backwards with REVERSE.",
    "The arm turns about its pivot: at rest 111.5 degrees from the rear edge, clockwise; shown at 144. The stylus stands 196.5 mm from the pivot and does not reach the spindle (218.3).",
    "The pitch lever rides on a circle of 168 mm about the spindle from 90 to 270 degrees.",
    "PITCH MODE chooses which part of that half circle is used: 90L, 180 or 90R.",
    "Both sets of buttons do the same, for right-handed and left-handed players.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
