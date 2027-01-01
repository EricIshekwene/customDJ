"""TTX USB packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
Heights in the notes that say "over the deck" count from the grey deck plate, which stands 82.0 mm above the desk."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
import kit as _kit

P = Packet("numark-ttx-usb", raw=os.environ.get("RAW", "/home/user/raw/numark-ttx-usb"), kit=KIT)
M = "manual/ttxusb_quickstart_v2_3.pdf"
P.source("M4", M, page=4, title="Quick start guide p.4: deck without its platter, drawn at an angle", tag="drw", tol=1.5)
P.source("M6", M, page=6, title="Quick start guide p.6: tonearm, names of its parts", tag="drw", tol=1.5)
P.source("M8", M, page=8, title="Quick start guide p.8: top view and list of controls", tag="drw", tol=1.5)
P.source("M9", M, page=9, title="Quick start guide p.9: the display and its signs", tag="drw", tol=1.0)
P.source("M11", M, page=11, title="Quick start guide p.11: specifications")
P.source(
    "PAGE",
    url="https://gear4music.com/PA-DJ-and-Lighting/Numark-TTX-USB-Professional-Direct-Drive-Turntable-With-USB-Nearly-New/1I12",
    title="Shop page with nine photos of one unit",
    kind="page",
)
g, af, bc = "gear4music_preview", "audiofanzine_numark-ttx", "bigcommerce_"
for k, f, t in (
    ("TOP", "numark_ttxusb_topctrls_lg.jpg", "Maker picture, straight from above"),
    ("HERO", af + "-41404.jpg", "Maker picture, three-quarter view"),
    ("HERO2", af + "usb-84352.jpg", "Maker picture, platter without its mat"),
    ("SIGN", "djworx_ttx1.jpg", "Maker close-up of the deck plate"),
    ("G", g + "_b9de6d.jpg", "Shop photo, straight from above"),
    ("A1", g + ".jpg", "Shop photo, from the front left"),
    ("A2", g + "_004e93.jpg", "Shop photo, from the front"),
    ("A3", g + "_87e9a0.jpg", "Shop photo, from the front right"),
    ("L", g + "_e5d468.jpg", "Shop photo, left side"),
    ("R", g + "_9306ee.jpg", "Shop photo, right side"),
    ("B", g + "_9cf081.jpg", "Shop photo, rear"),
    ("C", g + "_5656b2.jpg", "Shop close-up: display, headshell, fader"),
    ("U", af + "usb-6130265.jpg", "Owner photo: the whole underside"),
    ("D", af + "usb-6130266.jpg", "Owner photo: platter taken off"),
    ("P0", af + "usb-6130264.jpg", "Owner photo: platter without its mat"),
    ("K", af + "usb-6130262.jpg", "Owner photo: keys, headshell, fader"),
    ("S2", af + "usb-6130267.jpg", "Owner photo: both arm tubes"),
    ("LOW", af + "-01-at-797328.jpg", "Owner photo of the sister TTX: front left corner"),
    ("KEY", af + "-01-at-2726738.jpg", "Owner photo of the sister TTX: START/STOP key close up"),
    ("PWR", af + "-6778271.jpg", "Owner photo of the sister TTX: power button in the dark"),
    ("USED1", "marktplaats_63ec1384-3bdd-4447-ab95-5a7e8c419a9e.jpg", "Photo of a used TTX USB: keys and lit display"),
    ("USED2", "marktplaats_be3501af-7804-4e9f-84a2-48ae082f991f.jpg", "Photo of a used TTX USB: fader and headshell"),
    ("COVER", "marktplaats_bbb2abe5-2671-4ee1-949f-d0008e9aa61a.jpg", "Photo of a used sister TTX with its dust cover"),
    ("SPW", bc + "counterweight-black-scale-ring-ttx-2__59070.1544683958.jpg", "Spare part photo: counterweight"),
    ("SPF", bc + "yhst-15436568105612_2269_172344297__75681.1544683920.jpg", "Spare part photo: foot"),
    ("SPL", bc + "lifter-arm-assembly-for-tonearm-ttx-tt200-15__37220.1544684054.jpg", "Spare part photo: arm lifter"),
    ("SPC", bc + "PT320360201_2__43732.1643124801.webp", "Spare part photo: arm clip"),
    ("SPR", bc + "yhst-15436568105612_2269_131731206__37910.1544683888.jpg", "Spare part photo: arm rest"),
    ("SPK", bc + "yhst-15436568105612_2269_173359063__78006.1544683843.jpg", "Spare part photo: fader cap on a ruler"),
    ("SPM", bc + "magnet-base-assembly-ttx-tt500-2__37258.1544683982.png", "Spare part photo: magnet ring"),
    ("SPH", bc + "yhst-15436568105612_2269_166345563__84242.1544683803.jpg", "Spare part photo: plate weight of the headshell"),
    ("SPMAT", bc + "yhst-15436568105612_2269_166883429__20619.1544683806.jpg", "Spare part photo: slip mat"),
):
    P.source(
        k,
        (
            "photo/" + f
            if os.path.exists(f"{P.raw}/photo/{f}") and not os.path.exists(f"{P.raw}/{f}") and os.environ.get("LONG")
            else f
        ),
        title=t,
    )

# ---- helpers -------------------------------------------------------------------------------------------------------------
CAMS = "cameras of nine pictures solved together"


def ph(v, src="G+A1+A2+A3", how=None, tol=0.4):
    return photo(v, src, how, tol)


H = photo(82.0, "L+R+B", "deck plate above the desk: desk line and deck line in the pictures of both sides and the rear", 0.5)


def zt(v, src="A1+A2+A3+R", how="height over the deck, " + CAMS, tol=0.5):
    return photo(round(82.0 + float(v), 2), src, how, tol)


r2 = lambda v: round(float(v), 3)


def ring(r, n=48, x=0.0, y=0.0):
    return [[r2(x + r * math.sin(2 * math.pi * i / n)), r2(y - r * math.cos(2 * math.pi * i / n))] for i in range(n)]


def rrect(w, d, r, x=0.0, y=0.0, n=5):
    return [
        [
            r2(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * k / n))),
            r2(y + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * k / n))),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for k in range(n + 1)
    ]


def pill(w, d, n=14, x=0.0, y=0.0):
    r, a = d / 2, w / 2 - d / 2
    return [
        [r2(x + a + r * math.cos(math.pi * (i / n - 0.5))), r2(y + r * math.sin(math.pi * (i / n - 0.5)))] for i in range(n + 1)
    ] + [[r2(x - a - r * math.cos(math.pi * (i / n - 0.5))), r2(y - r * math.sin(math.pi * (i / n - 0.5)))] for i in range(n + 1)]


def turn(pts, a):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return [[r2(x * c - y * s), r2(x * s + y * c)] for x, y in pts]


def shift(pts, x, y):
    return [[r2(a + x), r2(b + y)] for a, b in pts]


def sector(r0, r1, a0, a1, n=16):
    """degrees from the rear edge, clockwise seen from above"""
    f = lambda r, a: [r2(r * math.sin(math.radians(a))), r2(-r * math.cos(math.radians(a)))]
    return [f(r1, a0 + (a1 - a0) * i / n) for i in range(n + 1)] + [f(r0, a1 + (a0 - a1) * i / n) for i in range(n + 1)]


def cross(z, w=3.0, t=0.7):
    return [dict(box=[w, t, 2], at=[0, 0, z], cut=True), dict(box=[t, w, 2], at=[0, 0, z], cut=True)]


def screw(id, name, dia, src, h=2.4, cw=None, colour="#8b8b8b", **k):
    P.part(
        id,
        name,
        "screw",
        dict(dia=ph(dia, src, tol=0.4), h=est(h, "usual pan head", 0.8)),
        dims=dict(cross_w=ph(cw or dia * 0.55, src, "cross recess", 0.5), **k.pop("dims", {})),
        profile=dict(
            kind="solids",
            solids=[dict(rz=[[0, 0], [dia / 2, 0], [dia / 2, h * 0.6], [dia * 0.36, h], [0, h]])]
            + cross(h - 1.0, cw or dia * 0.55),
            c="photo",
            src=src,
            tol=0.5,
        ),
        look=dict(type="screw"),
        material="steel",
        colour=colour,
        finish=k.pop("finish", "dull zinc"),
        build=["Pan head with a cross recess."],
        unknown=["thread length"],
        **k,
    )


# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = ph(446.6, "G+U+B", "outline at the seam of the two rubber shells", 2.0), pub(
    370, "M11", "printed as the width: the sheet has width and depth the wrong way round"
)
CX, CY = ph(200.97, "G+A1+A2+A3+HERO", "middle of the 90 grooves", 0.3), ph(
    184.56, "G+A1+A2+A3+HERO", "middle of the 90 grooves", 0.3
)
PX, PY = ph(390.2, "G+A2+A3+R+B", "middle of the 24 slots of the height ring and of both pivot screws", 0.4), ph(
    90.1, "G+A2+A3+R+B", "middle of the 24 slots of the height ring and of both pivot screws", 0.5
)
cx, cy, px, py = map(float, (CX, CY, PX, PY))
W2, D2 = 223.3, 185.0
FEET = [
    (ph(x, "U", "middle of the foot, four feet in one picture", 1.2), ph(y, "U", "middle of the foot", 1.2))
    for x, y in ((62.3, 62.3), (384.5, 62.3), (62.3, 307.6), (384.5, 307.6))
]
P.identity = dict(
    brand="Numark",
    model="TTX USB",
    maker="Numark Industries",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=est(2007, "the shop pages of the unit; the sister TTX is older", 2),
    status="discontinued",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["dark grey deck, black and grey rubber case"],
)
P.body(
    W,
    D,
    H,
    ph(8.5, "L+R+B", "underside of the four corner blocks above the desk", 0.7),
    corner_r=ph(10.0, "G", "two corners at the right end; the left end is cut off obliquely", 3),
    published=dict(
        width_mm=pub(460, "M11", "printed as the depth; the pictures give 446.6"),
        depth_mm=D,
        height_mm=pub(135, "M11", "with the arm raised by 6"),
        weight_kg=pub(12.6, "M11"),
    ),
    measured=dict(
        overall_height_mm=zt(47.3, "R+B", "top of the arm bracket, arm height at 0", 0.7),
        belly_above_desk_mm=ph(13.0, "L+R+B", "underside between the corner blocks", 0.8),
        lowest_part_above_desk_mm=ph(4.5, "B", "raised field in the middle of the underside", 1.5),
    ),
    feet=dict(
        count=4,
        dia_mm=77.5,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        diameter_mm=77.5,
        shape="black rubber foot, dished below, with grip notches round its edge",
    ),
    engine=dict(
        body_color="#262628",
        face_color="#4a4c51",
        top_color="#4a4c51",
        legend_color="#c9cacb",
        legend_dim_color="#8f9194",
        top_roughness=0.55,
        top_metalness=0.1,
    ),
)
P.materials = [
    dict(part="deck plate", material="steel", finish="dark grey lacquer, satin", color="#4a4c51", src="M11+D+G"),
    dict(part="upper shell", material="rubber", finish="black, fine leather grain", color="#262628", src="LOW+KEY"),
    dict(part="base", material="rubber", finish="grey, matt", color="#595a5c", src="U+L"),
    dict(part="platter", material="cast aluminium", finish="cone turned, disc silver", color="#c4c5c6", src="P0+LOW"),
]
P.specs = dict(
    drive="direct drive, 16 pole, 3 phase",
    speeds="33 1/3, 45 and 78 rpm",
    tempo_range_pct="+-8, +-10, +-20, +-50",
    starting_torque="4.7 / 3.7 / 2.5 kgf cm (three steps)",
    start_time_s="0.2",
    tonearm="static balance, straight or S-shaped tube, both supplied",
    arm_height_range_mm=6,
    counterweight_g=75,
    tracking_force_g="0 to 3.5",
    usb="1.1, type B",
    power="115/230 V, 50/60 Hz, 65 W, IEC C14 inlet",
    weight_kg=12.6,
)
P.io = [
    dict(panel="underside, in a recess near the rear", what=w, count=n)
    for w, n in (
        ("RCA output, right (red) and left (white)", 2),
        ("USB type B", 1),
        ("PHONO/LINE slide switch", 1),
        ("USB GAIN knob", 1),
        ("voltage selector", 1),
        ("IEC C14 power inlet", 1),
    )
]
P.check("overall height, arm raised by 6 mm: 82.0 + 47.3 + 6", 135.3, 135, "M11", 0.8)
P.check("foot diameter, sister piece of the NTX1000 (77.0)", 77.5, 77.0, "U", 1)
P.check("IEC C14 inlet, body width (standard 30.7)", 30.4, 30.7, "U", 2)
P.check("middle of the two pivot screws against the ring centre", (376.97 + 403.22) / 2, 390.2, "R", 0.2)
P.check("distance of two grooves in degrees", 4.0, 360 / 90, "TOP", 0.1)

# ---- case ----------------------------------------------------------------------------------------------------------------
PLAN = [
    (32.5, 0),
    (27.5, 0.4),
    (23, 2.2),
    (19, 6.5),
    (16.5, 13),
    (1.2, 69),
    (0.2, 127),
    (0, 185),
    (0.2, 243),
    (1.2, 301),
    (16.5, 357),
    (19, 363.5),
    (23, 367.8),
    (27.5, 369.6),
    (32.5, 370),
    (436, 370),
    (443, 366.5),
    (446.6, 352),
    (446.6, 18),
    (443, 3.5),
    (436, 0),
]  # seam line: from the rear, down the left end, along the front, up the right side
Z0 = 73.5  # underside of the corner blocks under the deck
S = lambda z: r2(z + Z0)


def wall(prof, ends=None):
    """cuts away what lies outside the outline; prof = [height over the deck, how far in from the outline]; ends = other profile for the left end, None = the same, False = leave the left end alone"""
    out = []
    for (x0, y0), (x1, y1) in zip(PLAN, PLAN[1:] + PLAN[:1]):
        left = max(x0, x1) <= 27.5
        if left and ends is False:
            continue
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        mx, my = (x0 + x1) / 2 - W2, (y0 + y1) / 2 - D2
        if nx * mx + ny * my < 0:
            nx, ny = -nx, -ny
        pr = ends if left and ends else prof
        out.append(
            dict(
                pts=[[r2(-i), S(z)] for z, i in pr] + [[60, S(pr[-1][0])], [60, S(pr[0][0])]],
                d=r2(L + 90),
                at=[r2(mx), r2(my), 0],
                turn=r2(math.degrees(math.atan2(ny, nx))),
                cut=True,
            )
        )
    return out


def plane(a, b, c):
    """cuts everything on the outer (left, upper) side of the plane through three points [x, y, height over the deck]"""
    u, v = [q - w for q, w in zip(b, a)], [q - w for q, w in zip(c, a)]
    n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
    L = math.sqrt(sum(q * q for q in n)) * (1 if n[2] > 0 else -1)
    m = [(a[i] + b[i] + c[i]) / 3 for i in range(3)]
    return dict(cyl=[1000, 90], at=[r2(m[0] - W2), r2(m[1] - D2), S(m[2])], axis=[round(q / L, 5) for q in n], cut=True)


SEAM = -48.3
both = lambda *q: [plane(*q), plane(*[(x, 370 - y, z) for x, y, z in q])]
LEFT = (
    [plane((0, 150, SEAM), (0, 220, SEAM), (8.0, 185, -7.0))]
    + both((1.2, 69, SEAM), (15.0, 69, -10.5), (9.0, 150, -7.5))
    + both((1.2, 69, SEAM), (16.5, 13, SEAM), (18.3, 40, -13.5))
    + both((16.5, 13, SEAM), (19, 6.5, SEAM), (26.1, 13.0, -13.0))
    + both((19, 6.5, SEAM), (23, 2.2, SEAM), (26.5, 9.5, -12.5))
    + both((23, 2.2, SEAM), (27.5, 0.4, SEAM), (27.1, 6.0, -10.0))
)  # the steep left end, facet by facet
TOPS = [plane((8.0, 150, -7.0), (8.0, 220, -7.0), (31.0, 185, -4.0))] + both(
    (25.0, 18, -12.5), (16.5, 60, -11.0), (61.0, 12, -3.9)
)  # its gently falling top


def arch(a, b, c, d, e, f):
    """a, b: ends of the arch at the seam; c, d: ends of its level top; e, f: ends of the opening at the bottom"""
    up = [(0, -48.3), (0.139, -42.9), (0.296, -37.4), (0.454, -33.1), (0.768, -27.0), (1, -23.6)]
    dn = [(0, -73.6), (0.16, -60.6), (0.364, -48.6), (0.59, -38.8), (0.818, -32.9), (1, -29.5)]
    return [[r2(a + (c - a) * t), S(z)] for t, z in up] + [[r2(b + (d - b) * t), S(z)] for t, z in reversed(up)], [
        [r2(e + (c - e) * t), S(z)] for t, z in dn
    ] + [[r2(f + (d - f) * t), S(z)] for t, z in reversed(dn)]


AF = arch(-118.3, 115.3, -70.3, 69.7, -126.3, 129.7)
AR = arch(-118.3, 115.3, -70.3, 69.7, -133.8, 131.2)
AS = arch(-117, 116, -66, 65, -132, 132.5)


def inner(A):
    """edge of the opening of an arch, from the belly up and down again"""
    k = [q for q in A[1] if q[1] > S(-69)]
    f, g = A[1][0], A[1][-1]
    t = (S(-69) - f[1]) / (k[0][1] - f[1])
    u = (S(-69) - g[1]) / (k[-1][1] - g[1])
    return [[r2(f[0] + (k[0][0] - f[0]) * t), S(-69)]] + k + [[r2(g[0] + (k[-1][0] - g[0]) * u), S(-69)]]


def band(A, half):
    return [[-half, S(-69)], [-half, S(-48.3)]] + A[0] + [[half, S(-48.3)], [half, S(-69)]] + inner(A)[::-1]


field = inner
YR, YF = inner(AS)[0][0], inner(AS)[-1][0]  # ends of the side openings at the belly


def block(fx, fy, xi, yi):
    """angle-shaped block at a corner: outside a circle of 44 round the foot, up to the ends xi and yi of the arches"""
    sx, sy = math.copysign(1, fx), math.copysign(1, fy)
    a = math.atan2(math.sqrt(44**2 - (xi - fx) ** 2), sx * (xi - fx))
    b = math.atan2(sy * (yi - fy), math.sqrt(44**2 - (yi - fy) ** 2))
    arc = [
        [r2(fx + sx * 44 * math.cos(a + (b - a) * i / 14)), r2(fy + sy * 44 * math.sin(a + (b - a) * i / 14))] for i in range(15)
    ]
    return [[xi, r2(sy * 188)]] + arc + [[r2(sx * 226), yi], [r2(sx * 226), r2(sy * 188)]]


SCREWS = [(430.3, 15.0), (420.2, 101.3), (420.5, 269.8), (432.3, 360.6), (26.3, 16.1), (27.7, 91.8), (29.8, 273.2), (31.0, 354.5)]
PLUGS = [(310.7, 52.9), (130.9, 53.5), (338.5, 184.6), (107.2, 209.6), (313.0, 314.7), (133.5, 325.0), (221.7, 262.0)]
VENT = [
    (144.8, 86.6),
    (96.8, 84.8),
    (87, 101),
    (80.2, 123.3),
    (78.4, 142),
    (82.7, 185.8),
    (133.2, 185.7),
    (134.6, 124),
    (135.1, 110.5),
    (143.8, 101.5),
]
rel = lambda pts, x=W2, y=D2: [[r2(a - x), r2(b - y)] for a, b in pts]
hollow = lambda x, y, w, d, r, deep, slope=10.5: dict(
    inset=[[0, -8], [0, 4.5], [slope * 0.67, r2(4.5 + (deep - 4.5) * 0.55)], [slope, deep]],
    w=w,
    d=d,
    r=r,
    at=[r2(x - W2), r2(y - D2), 0],
    cut=True,
)
WALL = [(-80, 7.0), (-73.5, 5.5), (-72.8, 3.4), (-70.5, 2.4), (-66, 2.0), (-48.3, 0.4), (-34.8, 0.7), (-23, 1.6), (-10, 3)]
WALL_L = [(-80, 7.5), (-73.5, 6.0), (-72.8, 3.8), (-70.5, 2.8), (-66, 2.2), (-48.3, 0.4), (-10, 0.4)]
DEEP = [(-80, 11), (-69, 10.0), (-50, 6.5), (-35, 3.6), (-26, 2.6), (-20, 2.6)]
DEEP_L = [(-80, 7.5), (-69, 6.0), (-50, 3.5), (-30, 7.5), (-20, 10)]
P.part(
    "base",
    "Lower case",
    "chassis",
    dict(w=W, d=D, h=ph(49.9, "L+R+B", "from the corner blocks to the top of the four arches", 0.8)),
    dims=dict(
        seam_h=zt(-48.3, "L+R+B", "seam to the upper shell, above the desk", 0.7),
        wall_h=ph(24.5, "L+R+B", "grey wall at the corners, from the seam to its rounded lower edge", 0.7),
        arch_top=zt(-23.6, "L+R+B", "level top of the arches, above the desk", 0.7),
        left_field_lean=ph(6.0, "A1+L", "the left field, at its lower edge", 2.5),
        arch_band_w=ph(6.0, "R+L", "raised edge round the arch", 0.5),
        arch_w_side=ph(233.0, "L+R", "at the seam, y 68 to 301", 1.5),
        arch_top_w_side=ph(131.0, "L+R", "level part", 2),
        arch_w_front=ph(233.6, "B", "at the seam, x 105 to 338.6; the front one as the rear one", 2),
        arch_top_w_front=ph(140.0, "B", "level part", 2),
        field_depth_bottom=ph(
            10.0, "U", "the field behind the arch leans in toward its lower edge; at the left and right less", 3
        ),
        belly_z=zt(-69.0, "L+R+B", "underside between the blocks, above the desk", 0.8),
        socket_recess_w=ph(118.0, "U", "at its rim, x 161 to 279", 2),
        socket_recess_d=ph(83.0, "U", "at its rim, y 17 to 100", 2),
        socket_recess_depth=ph(19.0, "U", "from the belly to the panel", 4),
        hand_hollow_r_w=ph(40.0, "U", "x 379 to 419", 2),
        hand_hollow_r_d=ph(124.0, "U", "y 126 to 250", 3),
        hand_hollow_l_w=ph(35.0, "U", "x 31 to 66", 2),
        hand_hollow_l_d=ph(119.0, "U", "y 126 to 245", 3),
        hand_hollow_depth=est(20.0, "dark in the picture", 7),
        front_hollow_w=ph(103.0, "U", "x 170 to 273", 3),
        front_hollow_d=ph(22.0, "U", "y 303 to 325", 2),
        front_vents=ph(13, "U", "small round openings in its rear wall, x 188 to 256", 0),
        middle_field_w=ph(168.5, "U", "raised field, x 136.5 to 305", 2),
        middle_field_d=ph(82.0, "U", "y 101 to 183", 2),
        middle_field_h=ph(8.5, "B", "under the belly", 1.5),
        screw_well_dia=ph(12.0, "U", tol=1.5),
        plug_well_dia=ph(24.0, "U", tol=1.5),
    ),
    profile=dict(
        kind="solids",
        base="underside of the corner blocks, 8.5 above the desk",
        solids=[
            dict(pts=field(AF), d=r2(185 - YF), at=[0, r2((185 + YF) / 2), 0]),
            dict(pts=field(AR), d=r2(185 + YR), at=[0, r2((YR - 185) / 2), 0]),
        ]
        + wall(DEEP)  # the pieces only touch each other: the builder joins them, it does not melt them together
        + [dict(side=field(AS), w=24, at=[sx * 211.3, 0, 0]) for sx in (-1, 1)]
        + wall([(z, i * 0.5) for z, i in DEEP], DEEP_L)
        + [dict(box=[398.6, r2(YF - YR), 29], at=[0, r2((YF + YR) / 2), S(-69)])]
        + [
            dict(
                box=[r2(x1 - x0), r2(171 - abs(y)), 20.7],
                at=[r2((x0 + x1) / 2), r2(math.copysign((171 + abs(y)) / 2, y)), S(-69)],
            )
            for x0, x1, y in (
                (inner(AF)[-1][0], 209.3, YF),
                (inner(AR)[-1][0], 209.3, YR),
                (-199.3, inner(AF)[0][0], YF),
                (-199.3, inner(AR)[0][0], YR),
            )
        ]
        + [
            dict(xy=block(*q), h=4.5)
            for q in (
                (161.2, 122.6, 129.7, 132.5),
                (-161, 122.6, -126.3, 132.5),
                (-161, -122.7, -133.8, -132),
                (161.2, -122.7, 131.2, -132),
            )
        ]
        + [
            dict(pts=band(AF, W2), d=14, at=[0, 178, 0]),
            dict(pts=band(AR, W2), d=14, at=[0, -178, 0]),
            dict(side=band(AS, 171), w=14, at=[216.3, 0, 0]),
            dict(side=band(AS, 171), w=24, at=[-211.3, 0, 0]),
        ]
        + wall(WALL, WALL_L)
        + LEFT
        + [dict(inset=[[3.5, -4.0], [0.8, -2.5], [0, 0], [0, 4.5]], w=168.5, d=82.0, r=10, at=[-2.55, -43, 0])]
        + [
            dict(
                side=[[-168, -10], [-168, 4.5], [-160, 9], [-127, 23.5], [-76, 23.5], [-84, 4.5], [-84, -10]],
                w=117,
                at=[-3.3, 0, 0],
                cut=True,
            ),
            dict(box=[116, 50.5, 22], at=[-3.8, -102.2, 23.4], cut=True),
            hollow(399, 188, 40, 124, 19, 24),
            hollow(48.5, 185.5, 35, 119, 17, 24),
            hollow(221.5, 314, 103, 22, 10.5, 20, 5),
        ]
        + [dict(cyl=[4.0, 16], at=[r2(188 + 68 * i / 12 - W2), r2(308 - D2), 14], axis=[0, -1, 0], cut=True) for i in range(13)]
        + [dict(cyl=[12, 30], at=[r2(x - W2), r2(y - D2), -8], cut=True) for x, y in SCREWS + [(221.7, 345.4)]]
        + [dict(cyl=[24, 12.5], at=[r2(x - W2), r2(y - D2), -4], cut=True) for x, y in PLUGS]
        + [dict(xy=rel(VENT), h=12.5, at=[0, 0, -5], cut=True)],
        c="photo",
        src="U+L+R+B",
        tol=1.5,
    ),
    look=dict(type="chassis"),
    material="rubber",
    colour="#595a5c",
    finish="matt, smooth",
    detail=[
        "On every side the grey base rises in a flat arch into the black shell; a raised edge 6 wide frames a field that leans in toward its lower edge.",
        "In each field and on the raised middle of the underside the maker's name stands in raised letters: it stays blank.",
        "At every corner an angle-shaped block, 4.5 lower than the belly, runs round the foot.",
        "Below: recess with the sockets, vent grille, two deep hand hollows at the ends, a shallow one near the front with 13 small openings.",
        "Left and right end lines of the front arch are taken from the rear one.",
    ],
    refs=[
        ("U", "whole underside"),
        ("L", "left side, arch and blocks"),
        ("R", "right side"),
        ("B", "rear side"),
        ("LOW", "arch at an angle, close up"),
        ("A1", "front left block"),
    ],
    build=[
        "Build the four sunk fields first, lean their faces in.",
        "Add the arches with their raised edge and the corner blocks; cut everything off along the outline.",
        "Take the belly 4.5 off between the blocks, add the raised middle, cut the recess, the hollows, wells and the vent.",
    ],
    unknown=["walls inside", "how deep the hand hollows are", "the front arch: only seen at an angle"],
)
SHELL = [(-48.5, 0), (-34.8, 0.3), (-22.4, 1.3), (-14.7, 2.5), (-8.8, 5.6), (-5.4, 11.2), (-4.4, 15), (-3.9, 20), (5, 20)]
KEYS = [("rear", 56.7, 42.1, -45), ("front", 56.7, 327.9, 45)]
WH = 26.0  # middle of a time wheel from the middle of its visible edge


def wheel_at(y, s):
    return (73.0 + WH * 0.7071, y + s * WH * 0.7071)


shellcut = []
for n, x, y, a in KEYS:
    shellcut += [
        dict(
            inset=[[9.0, S(-9.2)], [6.0, S(-8.6)], [0, S(-3.6)], [0, S(5)]],
            w=79.5,
            d=54.5,
            r=27.2,
            at=[r2(x - W2), r2(y - D2), 0],
            turn=a,
            cut=True,
        ),
        dict(xy=pill(60.6, 35.6), h=20, at=[r2(x - W2), r2(y - D2), S(-15)], turn=a, cut=True),
    ]
for y, s, a in ((57.0, 1, 315), (313.0, -1, 225)):
    q = wheel_at(y, s)
    shellcut += [dict(xy=sector(5, 30.6, -29, 29), h=4.6, at=[r2(q[0] - W2), r2(q[1] - D2), S(-10.6)], turn=a, cut=True)]
shellcut += [
    dict(
        inset=[[7.0, S(-13.6)], [5, S(-13.2)], [0, S(-5)], [0, S(5)]],
        w=25,
        d=37.5,
        r=12.4,
        at=[r2(17 - W2), r2(183 - D2), 0],
        cut=True,
    ),
    dict(xy=turn(pill(23.0, 12.3), 90), h=20, at=[r2(16 - W2), r2(183 - D2), S(-22)], cut=True),
]
P.part(
    "shell",
    "Upper case",
    "chassis",
    dict(w=W, d=D, h=ph(44.4, "L+R+B", "from the seam to the shoulder beside the deck plate", 0.8)),
    dims=dict(
        shoulder_z=zt(-3.9, "L+R+B", "level rim beside the deck plate, above the desk", 0.5),
        edge_r=ph(14.0, "R", "large rounding from the wall to the rim", 2),
        left_crest_x=ph(8.0, "HERO+A2", "middle of the left end: its edge lies so far in from the seam", 2.5),
        left_crest_z=zt(-7.0, "HERO+A2", "the same edge, above the desk", 2.5),
        corner_crest_x=ph(25.0, "G+HERO+B", "edge at the two left corners", 2),
        corner_crest_z=zt(-12.5, "G+HERO+B", "the same edge, above the desk", 2),
        left_facet_len=ph(58.0, "G+A1", "oblique cut at each left corner, y 13 to 69 and 301 to 357", 2),
        key_dish_w=ph(79.0, "KEY+LOW+G", "soft hollow round a START/STOP key", 4),
        key_dish_d=ph(54.0, "KEY+LOW+G", tol=4),
        key_hole_w=ph(60.6, "G", tol=0.6),
        key_hole_d=ph(35.6, "G", tol=0.6),
        rocker_dish_w=ph(37.0, "L+A1", "hollow round the FWD/REV rocker", 4),
        platter_hole_dia=ph(336.0, "D", "under the deck plate", 2),
    ),
    profile=dict(
        kind="solids",
        base="underside of the corner blocks, 8.5 above the desk; the shell itself begins at the seam",
        solids=[dict(box=[446.6, 370, r2(48.5 - 3.9)], at=[0, 0, S(-48.5)])]
        + wall(SHELL, False)
        + LEFT
        + TOPS
        + [
            dict(box=[396.6, 330, 36], at=[5, 0, S(-50)], cut=True),
            dict(cyl=[60, 14], at=[r2(376.6 - W2), r2(287.5 - D2), S(-14)], cut=True),
        ]
        + [
            dict(pts=A[0] + [[A[0][-1][0], S(-55)], [A[0][0][0], S(-55)]], d=24, at=[0, y, 0], cut=True)
            for A, y in ((AF, 183), (AR, -183))
        ]
        + [
            dict(side=AS[0] + [[AS[0][-1][0], S(-55)], [AS[0][0][0], S(-55)]], w=w, at=[x, 0, 0], cut=True)
            for x, w in ((221, 24), (-214, 34))
        ]
        + [dict(cyl=[336, 60], at=[r2(cx - W2), r2(cy - D2), S(-20)], cut=True)]
        + shellcut,
        c="photo",
        src="L+R+B+G",
        tol=1.5,
    ),
    look=dict(type="chassis"),
    material="rubber",
    colour="#262628",
    finish="black with a fine leather grain, matt",
    detail=[
        "Its right, front and rear edges have a large rounding; the left end is a steep face that leans in toward its top edge; that edge is highest in the middle and falls toward the corners, where the end is cut off obliquely.",
        "The two START/STOP keys, their time wheels and the small rocker lie in soft hollows.",
        "The grey deck plate stands 4 higher than its rim.",
    ],
    refs=[
        ("LOW", "left front corner, close up"),
        ("L", "left side"),
        ("R", "rounding of front and rear edge"),
        ("B", "slope of the left end"),
        ("G", "outline from above"),
        ("KEY", "grain and hollow round the key"),
    ],
    build=[
        "Block with the rounded wall profile along the outline.",
        "Slope the left end, cut the arches out.",
        "Cut the hollows and the holes of keys, wheels and rocker.",
    ],
    unknown=["inside"],
)
DECK = (
    [
        [229.8, 16.0],
        [379.6, 16.1],
        [394.9, 18.8],
        [410.1, 27],
        [425.2, 40.2],
        [436.4, 57.6],
        [440.5, 78.8],
        [442.8, 117.3],
        [443.5, 150],
        [443.5, 352.2],
        [442.6, 354.2],
        [440.7, 355.0],
    ]
    + [[r2(cx + 170.6 * math.sin(math.radians(a))), r2(cy - 170.6 * math.cos(math.radians(a)))] for a in range(176, 364, 4)]
    + [[222, 16.0]]
)
HO = [
    (cx, cy, 168.0),
    (px, py, 43.5),
    (331.7, 34.0, 10.7),
    (376.6, 287.5, 28.6),
    (288.8, 339.7, 7.2),
    (402.6, 256.2, 4.15),
    (402.3, 319.4, 4.15),
] + [(x, 340.0, 7.0) for x in (315.9, 343.6, 371.0, 398.0)]
P.part(
    "deck_plate",
    "Deck plate",
    "plate",
    dict(
        w=ph(413.2, "G+HERO+R", "from its round left end to the right edge, x 30.4 to 443.5", 0.8),
        d=ph(341.5, "G+R", "y 13.9 to 355.4", 0.8),
        h=ph(4.0, "L+R+B", "its edge above the rubber rim", 0.5),
    ),
    dims=dict(
        left_end_r=ph(170.6, "G+A1+A2", "round about the middle of the platter", 0.6),
        corner_rear_right_r=ph(62.0, "G", "large soft corner behind the arm", 5),
        platter_hole_dia=ph(336.0, "G+D", tol=1.0),
        arm_hole_dia=ph(87.0, "G+A3", tol=1.0),
        edge_round=ph(1.2, "L+LOW", tol=0.5),
    ),
    profile=dict(
        kind="solids",
        base="top edge of the rubber shell, 4.0 under the deck",
        solids=[
            dict(
                xy=rel(DECK),
                holes=[ring(r, 90 if r > 40 else 36, r2(x - W2), r2(y - D2)) for x, y, r in HO]
                + [shift(turn(pill(110.0, 2.8), 90), r2(427 - W2), r2(282 - D2))],
                h=4.0,
            )
        ],
        c="photo",
        src="G+R+D",
        tol=0.8,
    ),
    look=dict(type="plate"),
    material="steel",
    colour="#4a4c51",
    finish="dark grey lacquer, satin; printing silver-white",
    detail=[
        "A plate of steel (published: solid-core steel top); its left end is a half circle about the platter, its rear right corner is cut in a wide curve behind the arm.",
        "Fine lines and four small screws show two inlaid fields: the key panel and the fader panel.",
    ],
    refs=[
        ("G", "outline and openings"),
        ("D", "with the platter taken off"),
        ("R", "thickness of its edge"),
        ("HERO", "at an angle"),
        ("SIGN", "surface close up"),
        ("LOW", "round left end"),
    ],
    build=["Flat plate with the outline and openings of the profile."],
    unknown=["whether it is thicker below"],
)
screw(
    "case_screw",
    "Case screw",
    8.0,
    "U",
    2.8,
    3.6,
    refs=[("U", "eight in round wells near the edge, one near the front"), ("L", "the walls have none")],
)
P.part(
    "case_plug",
    "Rubber washer of a case screw",
    "other",
    dict(dia=ph(20.0, "U", tol=1), h=est(4.0, "fills most of the well", 1.5)),
    dims=dict(hole_dia=ph(7.0, "U", "the screw lies in it", 0.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[3.5, 0], [9.6, 0], [10, 0.4], [10, 3.6], [9.6, 4.0], [3.5, 4.0], [3.5, 0]]),
            dict(rz=[[0, 0], [3.2, 0], [3.2, 2.2], [2.4, 2.8], [0, 2.8]], colour="#8b8b8b", metal=True),
        ],
        c="photo",
        src="U",
        tol=1,
    ),
    look=dict(type="other"),
    material="rubber washer, steel screw",
    colour="#4a4b4d",
    finish="matt",
    refs=[("U", "seven of them"), ("SPF", "the feet have a stud of the same kind of steel")],
    build=["Ring with a small cross-head screw in the middle."],
    unknown=["depth"],
)


def footline():
    return [
        [r2(r * math.sin(math.radians(20 * k + a))), r2(-r * math.cos(math.radians(20 * k + a)))]
        for k in range(18)
        for r, a in ((38.75, 1.9), (38.75, 7.3), (38.75, 12.7), (38.75, 18.1), (37.8, 18.6), (37.8, 21.4))
    ]


P.part(
    "foot",
    "Foot",
    "foot",
    dict(
        dia=ph(77.5, "L+U", "near and far edges of two feet in the side picture", 0.8),
        h=ph(12.8, "L+R+B", "from the desk to the belly; hidden end not seen", 0.8),
    ),
    dims=dict(
        ground_ring_outer_dia=ph(69.0, "U", tol=1.5),
        ground_ring_inner_dia=ph(58.0, "U", "edge of the dish", 1.5),
        hub_dia=ph(20.0, "U", tol=1.5),
        hub_hole_dia=ph(13.5, "U", tol=1.5),
        notches=ph(18, "U+SPF", "grip notches round the edge", 1),
        dish_depth=est(7.0, "dark in every picture", 3),
        stud_dia=ph(6.0, "SPF", "steel stud on the loose part", 1),
    ),
    profile=dict(
        kind="solids",
        base="desk",
        solids=[
            dict(xy=footline(), h=8.8, at=[0, 0, 2.4]),
            dict(rz=[[29, 0], [34.5, 0], [35.8, 0.4], [38.75, 2.5], [29, 2.5], [29, 0]]),
            dict(rz=[[0, 11.1], [38.6, 11.1], [37.4, 12.8], [0, 12.8]]),
            dict(rz=[[0, -1], [29, -1], [29, 2.3], [26.5, 5.4], [16, 7.0], [0, 7.0]], cut=True),
            dict(rz=[[6.75, 2.8], [10, 2.8], [10, 7.5], [6.75, 7.5], [6.75, 2.8]]),
        ]
        + [
            dict(
                box=[2.2, 6, 2.0],
                at=[r2(8.4 * math.sin(math.radians(a))), r2(-8.4 * math.cos(math.radians(a))), 2.0],
                turn=a,
                cut=True,
            )
            for a in (20, 140, 260)
        ],
        c="photo",
        src="U+SPF+L",
        tol=0.9,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#161617",
    finish="matt black",
    detail=[
        "A flat drum, dished below, with a notched hub; the same kind of foot as on the later NTX1000.",
        "It hangs on a steel stud and can be turned to level the deck.",
    ],
    refs=[("U", "four feet from below"), ("SPF", "the loose foot with its stud"), ("L", "from the side")],
    build=["Notched outline pulled up, bevel below, dish and hub from the profile."],
    unknown=["depth of the dish"],
)

# ---- socket panel in the underside -----------------------------------------------------------------------------------------
un = lambda v, how=None, tol=0.8: photo(v, "U", how, tol)
QX, QY = 219.5, 82.5
PANEL = [
    (275.9, 107.6),
    (273.3, 80.4),
    (269.9, 69.9),
    (266.5, 64),
    (259.8, 60.5),
    (236.2, 58.1),
    (219.4, 58.1),
    (182.6, 60),
    (175.1, 64),
    (170.8, 69.2),
    (167.9, 78.6),
    (163, 106.2),
]
dn = lambda x, y, x0=QX, y0=QY: [
    r2(x - x0),
    r2(y0 - y),
]  # place on a piece that looks down: its own x to the right of the unit, its own y to the rear
P.part(
    "socket_panel",
    "Socket panel",
    "plate",
    dict(w=un(112.9, "x 163 to 275.9"), d=un(49.5, "y 58.1 to 107.6"), h=est(2.0, "usual sheet", 0.8)),
    dims=dict(sunk=un(19.0, "over the belly", 4)),
    profile=dict(
        kind="solids",
        base="its rear side; the face looks down",
        solids=[
            dict(
                xy=[dn(x, y) for x, y in PANEL],
                holes=[
                    shift(rrect(11.6, 10.4, 0.4), *dn(237.2, 95.9)),
                    shift(rrect(26.6, 19.4, 1.5), *dn(203, 88.6)),
                    shift(rrect(6.4, 3.2, 0.3), *dn(226.2, 71.8)),
                    shift(rrect(3.6, 17.0, 0.3), *dn(181.4, 87.4)),
                ],
                h=2.0,
            )
        ],
        c="photo",
        src="U",
        tol=1,
    ),
    look=dict(type="plate"),
    material="steel sheet (est)",
    colour="#242526",
    finish="black, satin, printing white",
    refs=[("U", "whole panel with its printing"), ("M8", "list of the connections")],
    build=["Plate with the outline of the profile, openings for USB, inlet, switch and selector."],
    unknown=["true depth of the recess"],
)
for q, c in (("r", "#c23b30"), ("l", "#e8e6e0")):
    P.part(
        "rca_" + q,
        "RCA socket, " + ("right" if q == "r" else "left"),
        "socket",
        dict(dia=un(9.0, "black collar"), protrude=un(9.5, "from the shift between foot and tip in the picture", 1.5)),
        dims=dict(tip_dia=un(8.3, tol=0.4), hole_dia=est(3.4, "standard", 0.2), collar_h=est(3.0, "dark step at its foot", 1)),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=[[0, 0], [5.6, 0], [5.6, 2.6], [4.4, 3.0], [0, 3.0]], colour="#17181a"),
                dict(
                    rz=[[2.6, 0], [4.15, 0], [4.15, 9.0], [3.9, 9.5], [3.0, 9.5], [2.6, 9.0], [2.6, 0]],
                    colour="#cfcfcc",
                    metal=True,
                ),
                dict(rz=[[1.7, 1], [2.7, 1], [2.7, 9.2], [1.7, 9.2], [1.7, 1]], colour=c),
            ],
            c="photo",
            src="U",
            tol=1,
        ),
        look=dict(type="socket", style="rca"),
        material="nickel-plated metal, plastic",
        colour=c,
        finish="bright metal",
        standard="rca-phono",
        refs=[("U", "red and white socket"), ("M8", "named")],
        build=["Shared RCA socket with a " + ("red" if q == "r" else "white") + " insulator."],
    )
P.part(
    "usb_b",
    "USB socket type B",
    "socket",
    dict(w=un(12.0), hgt=un(10.9), protrude=est(0.8, "edge of the metal shell", 0.5)),
    dims=dict(tongue_w=est(5.6, "standard", 0.2), tongue_h=est(3.2, "standard", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rrect(12.0, 10.9, 0.5),
                holes=[[[-4.2, -2.5], [-2.6, -4.1], [2.6, -4.1], [4.2, -2.5], [4.2, 4.1], [-4.2, 4.1]]],
                h=12,
                at=[0, 0, -11.2],
            ),
            dict(box=[11, 10, 1], at=[0, 0, -11.4], colour="#0a0a0a"),
            dict(box=[5.6, 3.2, 9], at=[0, 0, -11], colour="#6d7174"),
        ],
        c="photo",
        src="U",
        tol=0.6,
    ),
    look=dict(type="socket", style="usb_b"),
    material="metal, plastic",
    colour="#d8d2bd",
    finish="bright",
    standard="usb-b",
    refs=[("U", "square socket with its tongue"), ("M8", "named")],
    build=["Use the shared USB type B socket; its two cut corners look to the rear."],
)
CAV = [[-12.2, 8.3], [12.2, 8.3], [12.2, -3.0], [6.9, -8.3], [-6.9, -8.3], [-12.2, -3.0]]
P.part(
    "ac_inlet",
    "Power inlet IEC C14",
    "socket",
    dict(w=un(30.4), hgt=un(22.6), protrude=est(2.5, "its frame throws a shadow", 1)),
    dims=dict(
        cavity_w=un(24.4),
        cavity_h=un(16.6),
        pin_pitch=un(13.8, "two outer pins", 0.5),
        earth_pin_drop=un(4.2, tol=0.5),
        pin_w=est(2.0, "standard inlet", 0.2),
        pin_h=est(4.0, "standard inlet", 0.3),
        depth=est(17.0, "standard inlet", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rrect(30.4, 22.6, 1.5), holes=[CAV], h=2.5),
            dict(xy=rrect(26.4, 19.2, 1.4), holes=[CAV], h=14.0, at=[0, 0, -14.0]),
            dict(box=[25.5, 18.0, 1.0], at=[0, 0, -14.9], colour="#050505"),
        ]
        + [
            dict(box=[2.0, 4.0, 12.5], at=[x, y, -14.0], colour="#b9b9b6", metal=True)
            for x, y in ((-6.9, 1.6), (6.9, 1.6), (0, -2.6))
        ],
        c="photo",
        src="U",
        tol=0.8,
    ),
    look=dict(type="socket", style="iec_c14"),
    material="black plastic, metal pins",
    colour="#1b1c1e",
    finish="satin",
    standard="iec-c14-inlet",
    refs=[("U", "inlet from below"), ("M8", "named")],
    build=["Shared IEC C14 inlet; the cut-off corners and the earth pin look to the front of the deck."],
)
P.part(
    "gain_knob",
    "USB GAIN knob",
    "knob",
    dict(dia=un(6.2, tol=0.5), h=un(7.0, "from the shift between foot and top in the picture", 2)),
    dims=dict(slot_w=est(1.0, "a fine line on its face", 0.3), gap_dia=un(7.4, tol=0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.1, 0], [3.1, 6.6], [2.8, 7.0], [0, 7.0]]),
            dict(box=[0.9, 3.4, 1.0], at=[0, -1.4, 6.4], cut=True),
        ],
        c="photo",
        src="U",
        tol=1.5,
    ),
    look=dict(type="knob", style="plain small"),
    material="plastic",
    colour="#2a2b2d",
    finish="black, satin",
    motion=dict(kind="rotate", axis="z", range_deg=est(280, "usual small pot; the printed arc is a half circle", 30)),
    refs=[("U", "small round knob under its arc"), ("M8", "named")],
    build=["Short round shaft with a slot."],
)
P.part(
    "line_switch",
    "PHONO/LINE switch",
    "switch",
    dict(w=un(6.4), hgt=un(3.4), protrude=est(1.4, "low slider", 0.6)),
    dims=dict(slider_w=est(2.6, "usual slider", 0.6)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[6.4, 3.4, 0.5], at=[0, 0, -2.0], colour="#0c0c0d"), dict(box=[2.6, 2.6, 3.4], at=[1.4, 0, -2.0])],
        c="photo",
        src="U",
        tol=0.8,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#19191b",
    finish="black",
    motion=dict(kind="slide", axis="x", travel_mm=est(2.5, "usual slide switch", 0.8)),
    refs=[("U", "between PHONO and LINE"), ("M8", "named")],
    build=["Small slider in a dark slot."],
)
P.part(
    "voltage_selector",
    "Voltage selector",
    "switch",
    dict(w=un(3.6), hgt=un(17.0), protrude=est(0.6, "sunk slider", 0.5)),
    dims=dict(slider_len=un(8.6, tol=0.8)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[3.6, 17.0, 0.5], at=[0, 0, -2.4], colour="#5f2320"), dict(box=[3.0, 8.6, 2.0], at=[0, 2.6, -2.2])],
        c="photo",
        src="U",
        tol=1,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#a03a33",
    finish="red",
    motion=dict(kind="slide", axis="y", travel_mm=est(8, "the free part of its slot", 2)),
    refs=[("U", "red slider between the printed voltages"), ("M8", "list of the connections")],
    build=["Red slider in a narrow slot."],
)
screw(
    "panel_screw",
    "Screw of the socket panel",
    5.4,
    "U",
    1.8,
    2.8,
    colour="#6a6a69",
    refs=[("U", "seven heads on the panel"), ("M4", "the same small heads on the deck")],
)
vp = lambda q: [dn(a, b, 111.6, 135.3) for a, b in q]


def rows():
    def lim(y, side):  # where the outline is at height y: the left or the right side
        q = VENT[1:6] if side < 0 else [VENT[0]] + VENT[:5:-1]
        for (a, b), (c, d) in zip(q, q[1:]):
            if b <= y <= d:
                return a + (c - a) * (y - b) / (d - b)
        return q[-1][0]

    out = []
    for i in range(23):
        y = 89.3 + 4.17 * i
        l = max(lim(y - 1.2, -1), lim(y + 1.2, -1)) + 1.6
        r = min(lim(y - 1.2, 1), lim(y + 1.2, 1)) - 1.6
        t = max(0, (y - 125) * 0.56 + 2.5) if 124 < y < 149 else 0  # t: half width of the triangle sign
        out += [
            [(a, y - 1.2), (b, y - 1.2), (b, y + 1.2), (a, y + 1.2)]
            for a, b in ([(l, 108.5 - t), (108.5 + t, r)] if t else [(l, r)])
        ]
    return [vp(q) for q in out]


P.part(
    "vent",
    "Vent grille",
    "plate",
    dict(w=un(66.4, "x 78.4 to 144.8"), d=un(101.0, "y 84.8 to 185.8"), h=est(2.4, "usual wall", 0.8)),
    dims=dict(rows=un(23, "counted", 0), row_pitch=un(4.17, tol=0.1), slot_w=un(2.4, tol=0.4)),
    profile=dict(
        kind="solids",
        base="its inner side; the face looks down",
        solids=[
            dict(xy=vp(VENT), holes=rows(), h=2.4),
            dict(xy=vp([(120, 147.5), (97, 147.5), (108.5, 127.5)]), h=0.7, at=[0, 0, 2.4]),
            dict(xy=vp(VENT), h=0.6, at=[0, 0, -4], colour="#0b0b0c"),
        ],
        c="photo",
        src="U",
        tol=1,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#47484a",
    finish="matt",
    detail=[
        "23 rows of slots; a raised triangle with a flash stands on it.",
        "The rows are drawn as through slots; in the picture small bars behind them divide each row.",
    ],
    refs=[("U", "from below"), ("D", "the vent on the other side of the case")],
    build=["Plate with the outline, rows and triangle of the profile."],
    unknown=["small bars behind the slots"],
)
LAB = "#e2dfd5"


def label(id, name, w, d, src, colour, printed, refs, tol=0.8):
    P.part(
        id,
        name,
        "label",
        dict(w=photo(w, src, None, tol), d=photo(d, src, None, tol), h=est(0.15, "sticker", 0.05)),
        look=dict(type="label"),
        material="sticker",
        colour=colour,
        finish="satin, printing black",
        printed=printed,
        refs=refs,
        build=["Flat sticker."],
    )


label(
    "label_wide",
    "Warning label",
    138.0,
    28.0,
    "U",
    LAB,
    [
        "CAUTION / RISK OF ELECTRIC SHOCK / DO NOT OPEN",
        "WARNING / AVIS (safety text)",
        "N382",
        "FCC text",
        "maker logo and model sign: left blank",
    ],
    [("U", "on the raised middle field"), ("D", "the short form of the text under the platter")],
)
label(
    "label_type",
    "Type label",
    65.2,
    24.7,
    "U",
    LAB,
    ["TYPE: QUARTZ DIRECT DRIVE", "POWER: AC 115/230V-240V~60/50Hz", "CONSUMPTION: 65W", "ASSEMBLED IN TAIWAN"],
    [("U", "in front of the raised field"), ("M11", "65 W")],
)
label(
    "label_date",
    "Date label",
    29.7,
    7.5,
    "U",
    LAB,
    ["OCTOBER.2011"],
    [("U", "beside the type label"), ("D", "the serial label of the same unit")],
)
label(
    "label_serial",
    "Serial label",
    12.0,
    62.0,
    "D",
    "#d9d9d6",
    ["bar code and serial number (not copied)"],
    [("D", "left of the motor"), ("U", "the other labels")],
    4,
)
label(
    "label_caution",
    "Caution label",
    12.0,
    38.0,
    "D",
    "#e4e2da",
    ["CAUTION (safety text)"],
    [("D", "right of the motor"), ("U", "the same text on the wide label")],
    4,
)

# ---- under the platter -----------------------------------------------------------------------------------------------------
dd = lambda v, how=None, tol=0.8: photo(v, "D", how, tol)
P.part(
    "platter_well",
    "Well round the platter",
    "ring",
    dict(dia=dd(337.0, "under the edge of the deck plate"), h=est(11.0, "its lower side is hidden", 3)),
    dims=dict(
        wall_foot_dia=dd(328.6, "where the wall meets the floor"),
        crease_dia=dd(315.0, "deepest line"),
        inner_dia=dd(299.0, "edge round the steel plate"),
        floor_z=dd(-6.5, "over the deck", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="12.0 under the deck",
        solids=[
            dict(
                rz=[
                    [148.6, 0],
                    [167.9, 0],
                    [167.9, 8.0],
                    [164.3, 5.5],
                    [157.5, 4.6],
                    [150.6, 10.0],
                    [149.5, 10.5],
                    [148.6, 10.2],
                    [148.6, 0],
                ]
            )
        ],
        c="photo",
        src="D",
        tol=1.5,
    ),
    look=dict(type="ring"),
    material="as the deck plate",
    colour="#3d3f43",
    finish="dark grey, satin",
    refs=[("D", "platter taken off"), ("M4", "drawn"), ("LOW", "gap beside the platter")],
    build=["Revolve the profile."],
    unknown=["depth at the crease"],
)
VS = [rrect(58, 5.0, 1.5, r2(111 - cx), r2(94.5 + 8.6 * i - cy), 3) for i in range(7)]
P.part(
    "motor_plate",
    "Steel plate under the platter",
    "plate",
    dict(dia=dd(298.0), h=est(1.5, "sheet", 0.6)),
    dims=dict(
        motor_hole_dia=dd(99.0),
        vent_slots=dd(7, "counted, x 82 to 140, y 92 to 149", 0),
        hole_dia=dd(5.0, "a small free hole beside two gold screws", 0.8),
    ),
    profile=dict(
        kind="solids",
        base="3.3 under the deck",
        solids=[
            dict(xy=ring(149.0, 120), holes=[ring(49.5, 60)] + VS + [ring(2.5, 16, r2(341.6 - cx), r2(185.6 - cy))], h=1.5),
            dict(box=[62, 62, 0.6], at=[r2(111 - cx), r2(120.5 - cy), -4.0], colour="#070707"),
        ]
        + [dict(box=[2.2, 60, 1.0], at=[r2(x - cx), r2(120.5 - cy), -0.6]) for x in (101.5, 121)]
        + [dict(rz=[[49.5, 0], [65.5, 1.0], [64.8, 2.2], [51.5, 2.6], [49.5, 1.4], [49.5, 0]])],
        c="photo",
        src="D",
        tol=1,
    ),
    look=dict(type="plate"),
    material="steel",
    colour="#1d1e20",
    finish="black, fine grain",
    refs=[("D", "plate, vent, screws"), ("M4", "drawn"), ("U", "the other vent below")],
    build=["Disc with the motor opening and seven slots; a raised ring round the opening."],
    unknown=["thickness"],
)
P.part(
    "motor_rotor",
    "Motor below the platter",
    "other",
    dict(dia=dd(97.0), h=est(6.0, "hidden", 2)),
    dims=dict(hole_dia=dd(6.0, "two holes for the pins of the platter", 1), hole_pitch=dd(47.0, tol=2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=ring(48.5, 72), holes=[ring(13, 40), ring(3.0, 18, -23.5), ring(3.0, 18, 23.5)], h=2.2),
            dict(rz=[[30, 2.0], [46, 2.0], [46, 5.4], [44.5, 6.0], [31.5, 6.0], [30, 5.4], [30, 2.0]]),
        ],
        c="photo",
        src="D",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="steel and light plastic",
    colour="#cfc9ba",
    finish="bright, light",
    refs=[
        ("D", "light ring with two holes round the hub"),
        ("M4", "drawn"),
        ("SPM", "the magnet ring that sits on the platter turns round it"),
    ],
    build=["Disc with a raised ring."],
    unknown=["true heights"],
)
P.part(
    "motor_hub",
    "Hub on the motor shaft",
    "other",
    dict(dia=dd(26.0), h=est(15.0, "the platter hides it", 4)),
    dims=dict(step_dia=dd(12.0, tol=1)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [13, 0], [13, 3], [9, 4.5], [6.0, 5], [5.6, 15.0], [0, 15.0]])],
        c="photo",
        src="D",
        tol=2,
    ),
    look=dict(type="other"),
    material="brass",
    colour="#b99a55",
    finish="turned",
    refs=[("D", "brass hub with the steel spindle"), ("P0", "brass-coloured end round the spindle in the platter")],
    build=["Revolve the profile."],
    unknown=["heights"],
)
screw(
    "plate_screw",
    "Screw of the steel plate",
    7.0,
    "D",
    2.0,
    3.4,
    colour="#2b2b2d",
    finish="black",
    refs=[("D", "six near the edge, four round the motor"), ("M4", "drawn")],
)
screw(
    "gold_screw",
    "Earth screw",
    6.0,
    "D",
    2.0,
    3.0,
    colour="#c8a75a",
    finish="yellow zinc",
    refs=[("D", "two at the right"), ("M4", "drawn")],
)
gcone = lambda r: 7.0 + (163.6 - r) * (17.5 - 7.0) / (163.6 - 150.5)  # over the platter's own base, 1.5 over the deck
LEAN = math.atan2(17.5 - 7.0, 163.6 - 150.5)
SLOT0 = 2.0


def slot90(k):
    a = math.radians(SLOT0 + 4 * k)
    r0, r1 = 159.5, 153.1
    up = 0.75
    x = lambda r, h: [
        r2((r + h * math.sin(LEAN)) * math.sin(a)),
        r2(-(r + h * math.sin(LEAN)) * math.cos(a)),
        r2(gcone(r) + h * math.cos(LEAN)),
    ]
    way = [r2(-math.cos(LEAN) * math.sin(a)), r2(math.cos(LEAN) * math.cos(a)), r2(math.sin(LEAN))]
    L = (r0 - r1) / math.cos(LEAN)
    cap = [[r2(1.75 * math.cos(math.radians(q))), r2(1.75 * math.sin(math.radians(q)))] for q in (-90, -60, -30, 0)] + [
        [r2(1.75 * math.cos(math.radians(q))), r2(L + 1.75 * math.sin(math.radians(q)))] for q in (0, 30, 60, 90)
    ]
    return dict(rz=cap, at=x(r0, up), axis=way, cut=True)


P.part(
    "platter",
    "Platter",
    "platter",
    dict(
        dia=ph(328.4, "G+A1+A2+A3+HERO", "foot of the cone and upright skirt", 1.0),
        h=ph(17.6, "A1+A2+A3+R", "from the lower edge of the skirt to the shoulder", 0.7),
    ),
    dims=dict(
        skirt_h=ph(7.0, "A2+A3+R", "upright shiny skirt below the cone", 0.5),
        cone_top_dia=ph(301.0, "G+A1+A2+A3", "bright shoulder beside the mat", 0.8),
        cone_angle_deg=ph(38.7, "A1+A2+A3+R", tol=2.5),
        groove_count=ph(90, "TOP+G", "counted all round: one every 4 degrees", 0),
        groove_r_in=ph(151.7, "G+A1+A2+A3", "inner end in plan", 0.3),
        groove_r_out=ph(160.9, "G+A1+A2+A3", "outer end in plan", 0.3),
        groove_w=ph(3.4, "G+LOW", "on the cone", 0.3),
        groove_depth=est(1.0, "light and shade in the grooves", 0.4),
        finger_hole_dia=photo(21.0, "P0", "two round holes, scaled on the shoulder", 0.8),
        finger_hole_r=photo(95.7, "P0", "middle of the hole from the spindle", 1),
        label_field_dia=photo(111.5, "P0", "flat middle inside the fine circles", 1.5),
        rings=photo(18, "P0", "fine circles on the disc, counted", 0),
        ring_pitch=photo(5.1, "P0", tol=0.1),
        smooth_band_from_r=photo(143.6, "P0", "bright turned band up to the shoulder", 0.8),
        bore_dia=est(12.0, "as the hub", 1),
        skirt_t=est(3.0, "hidden", 1),
    ),
    profile=dict(
        kind="solids",
        base="1.5 over the deck",
        solids=[
            dict(
                rz=[
                    [6.0, 6.0],
                    [12, 6.0],
                    [13, 12.5],
                    [149.0, 12.5],
                    [158.6, 4.0],
                    [160.6, 0.4],
                    [161.2, 0],
                    [164.0, 0],
                    [164.2, 0.2],
                    [164.2, 6.6],
                    [163.6, 7.0],
                    [150.5, 17.5],
                    [149.5, 17.6],
                    [144.6, 17.6],
                    [143.6, 17.0],
                    [6.0, 17.0],
                    [6.0, 6.0],
                ]
            )
        ]
        + [slot90(k) for k in range(90)]
        + [
            dict(rz=[[r, 17.0], [r + 0.3, 17.35], [r + 0.7, 17.35], [r + 1.0, 17.0], [r, 17.0]])
            for r in [round(55.9 + 5.1 * i, 1) for i in range(18)]
        ]
        + [dict(cyl=[21.0, 30], at=[x, 0, -5], cut=True) for x in (-95.7, 95.7)],
        c="photo",
        src="G+A1+A2+A3+P0",
        tol=0.7,
    ),
    look=dict(type="turntable_platter"),
    material="cast aluminium",
    colour="#c4c5c6",
    finish="cone and skirt turned and bright, disc silver-grey; the grooves keep the light rough cast surface",
    detail=[
        "No strobe dots: 90 shallow round-ended grooves lie on the cone, one every 4 degrees.",
        "18 fine circles on the disc carry the slip mat; the maker's name, ANTI-DRAG and a caution text stand in the middle (the name stays blank).",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78]),
    refs=[
        ("P0", "disc without its mat"),
        ("LOW", "grooves, skirt and circles close up"),
        ("G", "from above"),
        ("A2", "cone and grooves"),
        ("SPM", "magnet ring under it"),
    ],
    build=[
        "Revolve the profile.",
        "Take the 90 grooves out of the cone, drill the two finger holes.",
        "Fine circles on the disc.",
    ],
    unknown=["underside"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=ph(295.0, "G+A1+A2+A3", "edge of the felt", 0.8), h=ph(2.5, "A1+A2+A3", "up to 21.5 over the deck", 0.6)),
    dims=dict(hole_dia=est(7.6, "close round the spindle", 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[3.8, 0], [147.3, 0], [147.5, 0.4], [147.5, 2.1], [147.1, 2.5], [3.8, 2.5], [3.8, 0]])],
        c="photo",
        src="G+A2",
        tol=0.6,
    ),
    look=dict(type="platter"),
    material="felt",
    colour="#232325",
    finish="black felt",
    refs=[("G", "on the platter"), ("SPMAT", "the loose mat"), ("A2", "edge at an angle")],
    build=["Flat disc; the printed maker logo stays blank."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=ph(7.0, "A1+A2+P0", tol=0.4), h=ph(10.5, "A1+A2+A3", "from the mat at 21.5 to the tip at 32", 1.2)),
    dims=dict(cone_h=ph(5.0, "A1+C", tol=1)),
    profile=dict(
        kind="solids",
        base="top of the slip mat",
        solids=[dict(rz=[[0, -5], [3.5, -5], [3.5, 5.0], [1.4, 9.6], [0.8, 10.3], [0, 10.5]])],
        c="photo",
        src="A1+A2+P0",
        tol=0.8,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#cfd0d0",
    finish="polished",
    refs=[("A1", "through the mat"), ("P0", "without the mat"), ("D", "in the brass hub")],
    build=["Revolve the profile."],
)

# ---- START/STOP, time wheels, rocker ----------------------------------------------------------------------------------------
kk = lambda v, how=None, tol=0.4: photo(v, "G+TOP+KEY", how, tol)
P.part(
    "start_ring",
    "Ring round a START/STOP key",
    "bezel",
    dict(w=kk(60.3), d=kk(35.3), h=est(5.0, "goes down into the shell", 2)),
    dims=dict(inner_w=kk(54.4), inner_d=kk(31.4), top_z=photo(-8.4, "LOW+KEY", "over the deck: a little over the hollow", 0.8)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=pill(60.3, 35.3), holes=[pill(54.4, 31.4)], h=5.0), dict(xy=pill(55, 32), h=1.0, colour="#0b0b0c")],
        c="photo",
        src="G+LOW",
        tol=0.6,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#6b6d70",
    finish="grey, matt",
    refs=[("G", "grey ring from above"), ("LOW", "close up"), ("KEY", "close up")],
    build=["Stadium-shaped ring round the key."],
    unknown=["depth"],
)
P.part(
    "start_key",
    "START/STOP key",
    "button",
    dict(w=kk(52.9), d=kk(30.0), h=kk(4.0, "its domed top over the ring", 0.7)),
    dims=dict(
        sign_depth=est(0.4, "stamped into the metal", 0.2),
        triangle_len=kk(6.3, tol=0.6),
        triangle_w=kk(8.5, tol=0.8),
        bar_w=kk(1.9),
        bar_len=kk(8.5, tol=0.8),
    ),
    profile=dict(
        kind="solids",
        base="10 under the deck",
        solids=[
            dict(
                inset=[[0, -1.5], [0, 0.8], [0.5, 1.9], [1.8, 2.8], [4.5, 3.5], [9.0, 3.9], [12.5, 4.0]], w=52.9, d=30.0, r=14.98
            )
        ]
        + [dict(box=[1.9, 8.5, 2], at=[x, 0, 3.55], cut=True) for x in (-7.4, -3.8)]
        + [
            dict(xy=[[0.4, 0], [6.7, 4.25], [6.7, -4.25]], h=2, at=[0, 0, 3.55], cut=True),
            dict(xy=[[0.4, 0], [6.7, 4.25], [6.7, -4.25]], h=0.05, at=[0, 0, 3.53], colour="#7b7a77"),
        ]
        + [dict(box=[1.9, 8.5, 0.05], at=[x, 0, 3.53], colour="#7b7a77") for x in (-7.4, -3.8)],
        c="photo",
        src="G+KEY+LOW",
        tol=0.5,
    ),
    look=dict(type="button", style="metal_top"),
    material="aluminium",
    colour="#b4b2ae",
    finish="satin silver, fine blasted",
    printed=["pause and play sign, stamped"],
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual push button", 0.5)),
    refs=[
        ("KEY", "close up from the left"),
        ("LOW", "close up from the front"),
        ("G", "both keys from above"),
        ("P0", "both signs from above"),
    ],
    build=["Domed stadium.", "Stamp two bars and a triangle that points at them."],
)
P.part(
    "time_wheel",
    "START TIME / BRAKE TIME wheel",
    "encoder",
    dict(w=kk(26.0, "visible crescent"), d=kk(4.0, "widest visible part", 0.7), h=ph(3.6, "L+KEY", "height of its edge", 0.7)),
    dims=dict(
        wheel_dia=est(59.0, "from the curve of the visible edge", 12),
        slit_h=ph(4.6, "KEY+LOW", tol=0.6),
        ribs_visible=photo(7, "KEY", "small bars across the edge", 1),
    ),
    profile=dict(
        kind="solids",
        base="10.1 under the deck; the point is the hidden axis",
        solids=[dict(xy=sector(12, 29.4, -27.5, 27.5), h=3.6, round=0.5)]
        + [
            dict(
                box=[0.9, 0.9, 3.2], at=[r2(29.4 * math.sin(math.radians(a))), r2(-29.4 * math.cos(math.radians(a))), 0.2], turn=a
            )
            for a in (-24, -16, -8, 0, 8, 16, 24)
        ],
        c="photo",
        src="G+KEY+L",
        tol=1,
    ),
    look=dict(type="encoder", style="edge_wheel"),
    material="metallised plastic",
    colour="#c7c5c0",
    finish="bright",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "not seen", 60)),
    refs=[
        ("KEY", "edge in its slit, close up"),
        ("LOW", "the same from the front"),
        ("G", "crescent from above"),
        ("M8", "named"),
    ],
    build=["Flat wheel that lies under the shell; only a crescent of its edge shows in the slit beside the key."],
    unknown=["its true diameter"],
)
P.part(
    "rocker_ring",
    "Ring round the FWD/REV rocker",
    "bezel",
    dict(w=ph(12.1, "G+A1"), d=ph(22.8, "G+A1"), h=est(5.0, "goes down into the shell", 2)),
    dims=dict(inner_w=ph(9.8, "G+A1"), inner_d=ph(19.6, "G+A1")),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=turn(pill(22.8, 12.1), 90), holes=[turn(pill(19.6, 9.8), 90)], h=5.0),
            dict(xy=turn(pill(20, 10), 90), h=1, colour="#0b0b0c"),
        ],
        c="photo",
        src="G+A1",
        tol=0.5,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#6b6d70",
    finish="grey, matt",
    refs=[("G", "from above"), ("L", "from the left"), ("P0", "close up")],
    build=["Stadium-shaped ring."],
    unknown=["depth"],
)
P.part(
    "rocker_key",
    "FWD/REV rocker",
    "button",
    dict(w=ph(9.3, "G+A1"), d=ph(19.0, "G+A1"), h=ph(3.2, "L+A1", "its domed top", 0.7)),
    dims=dict(sign_w=photo(10.0, "P0", "two small triangles", 1)),
    profile=dict(
        kind="solids",
        base="13.5 under the deck",
        solids=[dict(inset=[[0, -1.5], [0, 1.6], [0.4, 2.6], [1.6, 3.2]], w=9.3, d=19.0, r=4.64)]
        + [dict(xy=[[0, s * 5.0], [1.7, s * 1.6], [-1.7, s * 1.6]], h=1, at=[0, 0, 2.9], cut=True) for s in (-1, 1)],
        c="photo",
        src="G+L+P0",
        tol=0.6,
    ),
    look=dict(type="button", style="rocker"),
    material="aluminium",
    colour="#b4b2ae",
    finish="satin silver",
    printed=["two triangles that point away from each other, stamped"],
    motion=dict(kind="rock", axis="x", range_deg=est(6, "usual rocker", 3)),
    refs=[("P0", "signs from above"), ("L", "from the left"), ("G", "from above"), ("M8", "named")],
    build=["Small domed stadium with two stamped triangles."],
)

# ---- controls of the deck plate -----------------------------------------------------------------------------------------------
P.part(
    "power_ring",
    "Lit ring of the POWER button",
    "ring",
    dict(dia=ph(21.0, "TOP+G+A3+PWR", tol=0.5), h=ph(2.7, "A2+A3", "over the deck", 0.6)),
    dims=dict(inner_dia=ph(14.4, "TOP+PWR", tol=0.8), opening_dia=ph(21.4, "P0", tol=0.6)),
    profile=dict(
        kind="solids",
        base="deck; it goes 3 below it",
        solids=[dict(rz=[[7.2, -3], [10.5, -3], [10.5, 1.2], [9.4, 2.4], [8.2, 2.7], [7.2, 2.2], [7.2, -3]], glow=1.2)],
        c="photo",
        src="TOP+A3+PWR",
        tol=0.5,
    ),
    look=dict(type="ring"),
    light=dict(
        colour="#2f7bff", where="the whole ring glows blue while the unit is on; switched off it is clear and looks dark grey"
    ),
    material="clear plastic",
    colour="#5d9dff",
    finish="glossy",
    refs=[("PWR", "lit, close up"), ("P0", "switched off"), ("TOP", "lit, from above"), ("A3", "at an angle")],
    build=["Rounded ring with its own blue light."],
)
P.part(
    "power_button",
    "POWER button",
    "button",
    dict(dia=ph(14.0, "TOP+PWR+P0", tol=0.8), h=ph(3.4, "A3+P0", "over the deck", 0.8)),
    dims=dict(sign_dia=ph(6.5, "PWR+P0", "power sign", 0.8)),
    profile=dict(
        kind="solids",
        base="deck; it goes 3 below it",
        solids=[dict(rz=[[0, -3], [7.0, -3], [7.0, 2.8], [6.4, 3.4], [0, 3.4]])],
        c="photo",
        src="PWR+P0",
        tol=0.6,
    ),
    look=dict(type="button", style="round power"),
    material="plastic",
    colour="#1c1d20",
    finish="black, glossy, sign silver",
    printed=["power sign"],
    motion=dict(kind="press", axis="z", travel_mm=est(1.5, "usual push button", 0.8)),
    refs=[("PWR", "close up"), ("P0", "switched off"), ("TOP", "from above")],
    build=["Round button inside the lit ring."],
)
P.part(
    "weight_post",
    "Additional weight, parked in the deck",
    "other",
    dict(dia=photo(10.9, "TOP", "at the deck", 0.5), h=photo(13.0, "TOP+P0", "from the shift between foot and top", 2)),
    dims=dict(post_dia=photo(7.8, "TOP", tol=0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [5.45, 0], [5.45, 1.2], [3.9, 2.0], [3.9, 12.4], [3.4, 13.0], [0, 13.0]])],
        c="photo",
        src="TOP+P0",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="steel",
    colour="#c9cacb",
    finish="bright",
    detail=[
        "It is the 7 g weight for the S-shaped tube (published), parked in a hole of the deck. The unit in the shop photos has only the hole."
    ],
    refs=[("TOP", "behind the arm"), ("P0", "on a used unit"), ("M6", "text: additional weight")],
    build=["Small post with a foot ring."],
)
P.part(
    "display_ring",
    "Frame of the display",
    "bezel",
    dict(dia=ph(66.0, "G+C+TOP", "x 343.6 to 409.4", 0.5), h=ph(1.6, "A3+C", "over the deck", 0.6)),
    dims=dict(
        opening_dia=ph(57.2, "G+C"), inner_dia=ph(57.0, "G+C", tol=0.5), seat_z=ph(-3.0, "C+A3", "step inside, over the deck", 1)
    ),
    profile=dict(
        kind="solids",
        base="deck; it goes 9 below it",
        solids=[
            dict(rz=[[28.5, 0], [33.0, 0], [33.0, 0.8], [32.2, 1.5], [30.4, 1.6], [28.5, 0.8], [28.5, 0]]),
            dict(rz=[[26.0, -9], [28.5, -9], [28.5, 0.8], [27.6, -3.0], [26.2, -6.5], [26.0, -9]], colour="#a9abb8"),
        ],
        c="photo",
        src="G+C+A3",
        tol=0.6,
    ),
    look=dict(type="bezel"),
    material="metallised plastic",
    colour="#8e9093",
    finish="silver-grey, satin; the inner slope mirrors the blue light",
    refs=[("C", "close up"), ("K", "switched off"), ("G", "from above"), ("USED1", "lit in the dark")],
    build=["Flat ring with an inner slope down to the glass."],
)
P.part(
    "display",
    "Display",
    "display",
    dict(dia=ph(52.3, "G+C+TOP", tol=0.6), h=est(1.0, "glass", 0.5)),
    dims=dict(glass_z=ph(-7.0, "C+A3", "over the deck", 2)),
    look=dict(type="display", style="round lcd"),
    light=dict(
        colour="#8fd0ff", where="the whole round field glows light blue, signs are darker blue; switched off it is grey-green"
    ),
    material="glass, liquid crystal",
    colour="#9ad4fb",
    finish="glossy",
    detail=[
        "Round field with a bar scale round the edge, the chosen speed (33, 45, 78), a lock for KEY LOCK, the pitch in per cent, the BPM and the letter Q for QUARTZ.",
        "The signs are drawn in the guide on page 9.",
    ],
    refs=[("M9", "all signs, drawn"), ("C", "lit"), ("K", "switched off"), ("USED1", "lit in the dark")],
    build=["Round glass under the frame, lit from behind."],
)
P.part(
    "small_button",
    "BPM / PITCH button",
    "button",
    dict(dia=ph(7.8, "C+G+TOP"), h=ph(2.2, "C+A3", "over the deck", 0.5)),
    dims=dict(opening_dia=ph(8.3, "C+G")),
    profile=dict(
        kind="solids",
        base="deck; it goes 2 below it",
        solids=[dict(rz=[[0, -2], [3.9, -2], [3.9, 0.4], [3.5, 1.3], [2.4, 1.9], [0, 2.2]])],
        c="photo",
        src="C+G",
        tol=0.4,
    ),
    look=dict(type="button", style="metal round domed"),
    material="metallised plastic",
    colour="#bcbcbb",
    finish="satin silver",
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "tact switch", 0.3)),
    refs=[("C", "both, close up"), ("G", "from above"), ("USED1", "used unit")],
    build=["Domed round button on its silver lobe."],
)
P.part(
    "round_key",
    "Round key",
    "button",
    dict(dia=ph(12.4, "G+C+K"), h=ph(2.0, "C+A2", "over the deck", 0.5)),
    dims=dict(opening_dia=ph(14.0, "G+K", "dark ring round it")),
    profile=dict(
        kind="solids",
        base="deck; it goes 3 below it",
        solids=[dict(rz=[[0, -3], [6.2, -3], [6.2, 0.5], [5.8, 1.3], [4.4, 1.8], [0, 2.0]])],
        c="photo",
        src="G+K+C",
        tol=0.4,
    ),
    look=dict(type="button", style="metal round domed"),
    material="metallised plastic",
    colour="#c3c4c4",
    finish="satin silver",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual push button", 0.4)),
    refs=[("K", "three keys close up"), ("C", "at an angle"), ("G", "four keys from above"), ("USED1", "used unit")],
    build=["Domed round button in a dark gap."],
)
screw(
    "deck_screw",
    "Screw of an inlaid field",
    3.8,
    "G+K",
    1.6,
    2.0,
    colour="#2a2b2d",
    finish="black",
    dims=dict(gap_dia=ph(4.2, "K", tol=0.5)),
    refs=[("K", "close up"), ("G", "two at the key field, two at the fader field"), ("TOP", "the same")],
)
for id, name, w, d, xs, ys in (
    ("key_field", "Gap line of the key panel", 115.8, 25.0, "x 298.5 to 414.3", "y 327.4 to 352.4"),
    ("fader_field", "Gap line of the fader panel", 25.0, 140.9, "x 414.8 to 439.8", "y 211.6 to 352.5"),
):
    P.part(
        id,
        name,
        "other",
        dict(w=ph(w, "G", xs), d=ph(d, "G", ys), h=est(0.12, "the panel is level with the deck, only a fine line shows", 0.1)),
        dims=dict(line_w=ph(0.4, "G+K", tol=0.2)),
        profile=dict(
            kind="solids",
            solids=[dict(xy=rrect(w, d, 1.0), holes=[rrect(w - 0.8, d - 0.8, 0.7)], h=0.12)],
            c="photo",
            src="G+K",
            tol=0.4,
        ),
        look=dict(type="other"),
        material="gap",
        colour="#25262a",
        finish="dark line",
        refs=[("G", "fine line from above"), ("K", "close up"), ("M8", "drawn")],
        build=["Only its dark gap line is drawn on the deck."],
    )
P.part(
    "fader_strip",
    "Raised strip of the tempo fader",
    "bezel",
    dict(w=ph(20.8, "G+K", "x 416.2 to 437"), d=ph(127.8, "G+K", "y 218.7 to 346.5"), h=ph(1.8, "A3+R+C", "over the deck", 0.5)),
    dims=dict(slot_w=ph(2.8, "G+K"), slot_len=ph(110.0, "G+K", "y 227 to 337", 1.5), end_r=ph(10.4, "G", "round ends", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=turn(pill(127.8, 20.8), 90), holes=[shift(turn(pill(110.0, 2.8), 90), 0.4, -0.6)], h=1.8),
            dict(box=[4, 111, 0.4], at=[0.4, -0.6, -4.0], colour="#050506"),
        ],
        c="photo",
        src="G+K+A3",
        tol=0.5,
    ),
    look=dict(type="bezel"),
    material="as the deck plate",
    colour="#4d4f54",
    finish="satin, grey",
    refs=[("K", "end of the strip close up"), ("C", "at an angle"), ("G", "from above"), ("R", "its low profile over the deck")],
    build=["Strip with round ends and the slot."],
)
P.part(
    "fader_cap",
    "Tempo fader cap",
    "fader_cap",
    dict(w=ph(24.3, "G+C+SPK", tol=0.6), d=ph(9.1, "G+C", tol=0.6), h=ph(14.5, "R+C", "over the strip", 0.8)),
    dims=dict(
        line_len=ph(17.7, "G+C", "white line, x 419.4 to 437.1", 0.6),
        line_t=ph(1.2, "G+C", tol=0.3),
        waist_w=ph(22.8, "R+C", "a little narrower than at the foot", 1),
    ),
    profile=dict(
        kind="solids",
        base="2.4 over the deck",
        solids=[
            dict(
                xy=[
                    [
                        r2(12.15 * math.cos(2 * math.pi * i / 36)),
                        r2(math.copysign(4.55 * abs(math.sin(2 * math.pi * i / 36)) ** 0.85, math.sin(2 * math.pi * i / 36))),
                    ]
                    for i in range(36)
                ],
                h=14.5,
                within=dict(
                    pts=[
                        [-12.3, 0],
                        [-12.3, 1.2],
                        [-11.4, 5],
                        [-11.4, 10.5],
                        [-12.3, 13.9],
                        [-11.5, 14.5],
                        [11.5, 14.5],
                        [12.3, 13.9],
                        [11.4, 10.5],
                        [11.4, 5],
                        [12.3, 1.2],
                        [12.3, 0],
                    ],
                    d=20,
                ),
            ),
            dict(box=[17.7, 1.2, 0.3], r=0.5, at=[0, 0, 14.4], colour="#f3f3f0"),
            dict(box=[2.2, 5, 8], at=[0, 0, -7], colour="#0d0d0e"),
        ],
        c="photo",
        src="C+G+SPK+R",
        tol=0.7,
    ),
    look=dict(type="fader_cap", style="oval tall"),
    material="rubber-like plastic",
    colour="#1b1b1d",
    finish="matt black, white line",
    motion=dict(kind="slide", axis="y", travel_mm=ph(100.0, "G+TOP", "the scale is 106.6 long, the slot 110", 3)),
    refs=[
        ("C", "close up"),
        ("SPK", "spare part over a ruler: about 24 wide"),
        ("G", "from above"),
        ("R", "from the side"),
        ("USED2", "on a used unit"),
    ],
    build=["Tall oval cap with a slightly drawn-in waist, white line on top."],
)
P.part(
    "target_light",
    "Socket of the target light",
    "lamp",
    dict(dia=ph(14.0, "G+K+P0", tol=0.6), h=ph(1.0, "P0+A3", "over the deck", 0.6)),
    dims=dict(opening_dia=ph(14.4, "G", tol=0.6), white_ring_dia=ph(8.0, "G+P0", tol=0.6), hole_dia=ph(4.0, "P0", tol=0.7)),
    profile=dict(
        kind="solids",
        base="deck; it goes 4 below it",
        solids=[
            dict(
                rz=[[2.2, -4], [7.0, -4], [7.0, 0.2], [6.4, 1.0], [5.0, 0.6], [4.2, -1.0], [2.2, -1.0], [2.2, -4]],
                colour="#17181a",
            ),
            dict(rz=[[2.0, -1.2], [4.0, -1.2], [4.0, 0.7], [3.6, 1.0], [2.0, 1.0], [2.0, -1.2]], colour="#dcdcda"),
            dict(cyl=[4.2, 0.4], at=[0, 0, -4], colour="#050505"),
        ],
        c="photo",
        src="G+P0",
        tol=0.6,
    ),
    look=dict(type="target_light"),
    material="plastic, metal",
    colour="#17181a",
    finish="black ring, white middle",
    light=dict(colour="#dfe8ff", where="a plug-in lamp stands in the socket (no picture shows it plugged in)"),
    refs=[("P0", "socket close up"), ("G", "from above"), ("A3", "at an angle"), ("M8", "named")],
    build=["Round socket; the plug-in lamp is not shown."],
    unknown=["shape of the plug-in lamp"],
)

# ---- tonearm -----------------------------------------------------------------------------------------------------------------
A = lambda v, how=None, tol=0.5, src="R+G+A3+B": photo(v, src, how, tol)
AX = 391.0  # middle line of the arm at rest: it points straight at the player
P.part(
    "arm_seat",
    "Ring in the deck round the arm",
    "ring",
    dict(dia=A(90.8), h=A(1.0, "over the deck", 0.4)),
    dims=dict(inner_dia=A(87.0)),
    profile=dict(
        kind="solids",
        base="deck",
        solids=[dict(rz=[[43.5, -2], [44.6, 0], [45.4, 0], [45.2, 0.6], [44.4, 1.0], [43.6, 0.8], [43.5, -2]])],
        c="photo",
        src="G+A3",
        tol=0.5,
    ),
    look=dict(type="ring"),
    material="metal",
    colour="#b9babb",
    finish="satin silver",
    refs=[("G", "bright line round the arm"), ("A3", "at an angle"), ("TOP", "maker picture")],
    build=["Thin rounded ring."],
)


def slotr(k):
    a = math.radians(2.5 + 15 * k)
    return dict(
        rz=[[0, 0], [1.2, 0.8], [1.4, 1.6], [1.4, 5.0], [1.2, 5.8], [0, 6.6]],
        at=[r2(43.0 * math.sin(a)), r2(-43.0 * math.cos(a)), 2.3],
        axis=[r2(-0.2 * math.sin(a)), r2(0.2 * math.cos(a)), 0.98],
        cut=True,
    )


P.part(
    "height_ring",
    "Arm height ring",
    "ring",
    dict(dia=A(85.4, "at its foot"), h=A(11.0, "over the deck", 0.6)),
    dims=dict(
        top_dia=A(77.0),
        slots=A(24, "grip slots, 15 degrees apart", 0),
        slot_len=A(6.6, tol=0.6),
        slot_w=A(2.7, tol=0.4),
        slot0_deg=A(2.5, "from the rear edge", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="deck",
        solids=[
            dict(
                rz=[
                    [34.5, -2],
                    [42.9, -2],
                    [42.9, 1.2],
                    [42.6, 3],
                    [41.6, 7.3],
                    [40.4, 9.6],
                    [38.5, 10.7],
                    [36.8, 11.0],
                    [35.8, 10.2],
                    [34.5, 8.0],
                    [34.5, -2],
                ]
            )
        ]
        + [slotr(k) for k in range(24)],
        c="photo",
        src="R+B+G",
        tol=0.5,
    ),
    look=dict(type="ring", style="slotted"),
    material="cast metal",
    colour="#b2b3b4",
    finish="satin silver",
    motion=dict(
        kind="rotate", axis="z", note="turning it lifts the arm by 0 to 6 mm (published)", range_deg=est(270, "not published", 90)
    ),
    refs=[("R", "slots from the side"), ("B", "from the rear"), ("G", "from above"), ("TOP", "scale lines")],
    build=["Revolve the profile, cut 24 short slots."],
    unknown=["thread below"],
)
P.part(
    "arm_base",
    "Base plate of the arm",
    "other",
    dict(dia=A(71.0), h=A(7.0, "up to 14.5 over the deck", 0.8)),
    dims=dict(ridge_dia=A(70.0, tol=0.8)),
    profile=dict(
        kind="solids",
        base="7.5 over the deck",
        solids=[dict(rz=[[0, 0], [35.4, 0], [35.4, 5.4], [34.6, 6.6], [33.6, 7.0], [32.6, 6.4], [24, 5.6], [0, 5.6]])],
        c="photo",
        src="R+G",
        tol=0.7,
    ),
    look=dict(type="other"),
    material="cast metal",
    colour="#aeafb0",
    finish="satin silver",
    refs=[("G", "disc inside the height ring"), ("R", "edge from the side"), ("HERO2", "at an angle")],
    build=["Revolve the profile."],
)
NOSE = [[r2(0.8 + 8.6 * math.cos(math.radians(t))), r2(53.0 + 8.6 * math.sin(math.radians(t)))] for t in range(0, 181, 20)]
P.part(
    "turret",
    "Bearing housing with the arm rest carrier",
    "other",
    dict(w=A(42.0), d=A(82.2), h=A(12.0, "from 13 to 25 over the deck", 0.6)),
    dims=dict(drum_dia=A(41.4), dish_dia=A(36.0), carrier_w=A(17.2, "x 382.4 to 399.6"), carrier_front_y=A(151.6)),
    profile=dict(
        kind="solids",
        base="13.0 over the deck; the point is the pivot",
        solids=[
            dict(
                rz=[[0, 0], [20.7, 0], [20.7, 11.2], [20.2, 11.9], [18.9, 12.0], [18.0, 11.2], [17.8, 9.0], [0, 9.0]],
                at=[1.2, 0, 0],
            ),
            dict(xy=[[-7.8, 18.2], [9.4, 18.2]] + NOSE, h=11.6, at=[0, 0, 0.3], round=0.6),
        ],
        c="photo",
        src="R+G+TOP",
        tol=0.7,
    ),
    look=dict(type="other"),
    material="cast metal",
    colour="#b2b3b4",
    finish="satin silver",
    detail=["Round drum with a raised rim; a flat bar runs from it to the player and carries lifter, lever and arm rest."],
    refs=[("R", "from the side"), ("G", "from above"), ("TOP", "carrier not covered by the arm"), ("HERO2", "at an angle")],
    build=["Drum with a dished top, bar with a round front end."],
)
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(w=A(35.4), d=A(29.4, "at its foot"), h=A(23.3, "from 24 to 47.3 over the deck", 0.6)),
    dims=dict(gap_w=A(18.0, "the arm block moves in it"), peak_y=A(90.7, tol=0.5)),
    profile=dict(
        kind="solids",
        base="24.0 over the deck; the point is the pivot",
        solids=[
            dict(
                side=[
                    [-14.4, -2],
                    [-14.4, 0.2],
                    [-9.5, 11],
                    [-4.6, 20.5],
                    [-3, 22.4],
                    [-0.6, 23.3],
                    [1.8, 23.1],
                    [3.6, 21.8],
                    [6.2, 17.0],
                    [10.6, 7.5],
                    [15.0, 0.2],
                    [15.0, -2],
                ],
                w=40,
                within=dict(rz=[[0, -2], [17.7, -2], [17.7, 0], [13.2, 14.2], [11.4, 20], [10.4, 25], [0, 25]]),
            ),
            dict(box=[18.0, 50, 40], at=[0.8, 0, 1.0], cut=True),
        ],
        c="photo",
        src="R+G+B",
        tol=0.7,
    ),
    look=dict(type="arm_bracket"),
    material="cast metal",
    colour="#b2b3b4",
    finish="satin silver",
    detail=["Two half-cone cheeks rise left and right of the arm block and carry the bearing screws."],
    refs=[("R", "cheek from the side"), ("A3", "at an angle"), ("G", "from above"), ("HERO", "maker picture")],
    build=["Cone cut to the side outline, with a slot for the arm block."],
)
P.part(
    "pivot_screw",
    "Bearing screw",
    "screw",
    dict(dia=A(6.8, tol=0.4), h=est(4.0, "only the head shows", 1.5)),
    dims=dict(slot_w=A(1.0, tol=0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -2], [2.2, -2], [2.2, 0], [3.4, 0], [3.4, 1.2], [3.0, 1.6], [0, 1.6]]),
            dict(box=[1.0, 5.4, 1.2], at=[0, 0, 0.9], cut=True),
        ],
        c="photo",
        src="R",
        tol=0.5,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#a9a7a0",
    finish="bright",
    refs=[("R", "slotted head from the side"), ("G", "both from above"), ("HERO2", "at an angle")],
    build=["Round head with a slot and a nut ring."],
    unknown=["the bearing tip"],
)
P.part(
    "arm_block",
    "Arm block",
    "other",
    dict(w=A(17.0), d=A(43.3, "y 66.2 to 109.5"), h=A(16.6, "from 30.4 to 47 over the deck")),
    dims=dict(rear_w=A(14.7), front_w=A(17.0)),
    profile=dict(
        kind="solids",
        base="30.0 over the deck; the point is the pivot",
        solids=[
            dict(
                side=[
                    [-23.9, 0.4],
                    [-23.9, 9.4],
                    [-23, 10.9],
                    [-2.7, 16.6],
                    [3.8, 16.4],
                    [15.2, 13.7],
                    [19.4, 13.0],
                    [19.4, 1.0],
                    [11, 0.3],
                ],
                w=30,
                within=dict(xy=[[-5.3, -23.9], [9.4, -23.9], [9.4, 19.4], [-7.6, 19.4], [-7.6, 0]], h=40, at=[0, 0, -2]),
                round=0.7,
            ),
            dict(rz=[[0, 0], [2.0, 0], [2.0, 4.0], [0, 4.0]], at=[1, -18.4, -3.8]),
        ],
        c="photo",
        src="R+G",
        tol=0.6,
    ),
    look=dict(type="arm_body"),
    material="cast metal",
    colour="#acadae",
    finish="satin silver",
    motion=dict(kind="swing", axis="x and z", note="it carries the tube in front and the weight behind"),
    refs=[("R", "from the side"), ("G", "from above"), ("A3", "at an angle"), ("TOP", "turned")],
    build=["Block with a peaked top, a little narrower at the rear."],
)
ribbed = lambda r, n=40: [
    [r2((r if i % 2 else r - 0.35) * math.sin(math.pi * i / n)), r2(-(r if i % 2 else r - 0.35) * math.cos(math.pi * i / n))]
    for i in range(2 * n)
]
P.part(
    "tube_collar",
    "Collar that holds the arm tube",
    "ring",
    dict(dia=A(13.6), h=A(14.8, "y 109.3 to 124.1")),
    dims=dict(front_dia=A(12.6), knurl_len=A(4.2)),
    profile=dict(
        kind="solids",
        base="rear end; its height runs to the player",
        solids=[
            dict(rz=[[0, 0], [6.5, 0], [6.7, 0.6], [6.7, 3.6], [0, 3.6]]),
            dict(rz=[[0, 3.6], [6.4, 3.6], [6.8, 3.9], [6.8, 7.5], [6.4, 7.8], [0, 7.8]]),
            dict(rz=[[0, 7.8], [6.3, 7.8], [6.3, 14.2], [5.9, 14.8], [0, 14.8]]),
        ],
        c="photo",
        src="R+G",
        tol=0.4,
    ),
    look=dict(type="locking_nut", style="knurled"),
    material="metal",
    colour="#bfc0c1",
    finish="satin with a cross-knurled band",
    motion=dict(kind="rotate", axis="y", note="loosened, the tube comes out: a straight and an S-shaped tube are supplied"),
    refs=[("R", "from the side"), ("G", "from above"), ("K", "the same knurl on the other nut")],
    build=["Revolve the profile; diamond knurl on the middle band."],
)
P.part(
    "arm_tube",
    "Straight arm tube",
    "other",
    dict(dia=A(9.0), h=A(93.4, "y 123.8 to 217.2")),
    dims=dict(stub_dia=A(3.0, "two small stubs below, y 137 and 210")),
    profile=dict(
        kind="solids",
        base="rear end; its height runs to the player",
        solids=[
            dict(cyl=[9.0, 93.4]),
            dict(cyl=[10.2, 1.4]),
            dict(cyl=[3.0, 6.0], at=[0, 0, 13.3], axis=[0, 1, 0]),
            dict(cyl=[3.6, 6.4], at=[0, 0, 86.5], axis=[0, 1, 0]),
        ],
        c="photo",
        src="R+G",
        tol=0.4,
    ),
    look=dict(type="arm_tube"),
    material="aluminium",
    colour="#c9cacb",
    finish="satin, bright line",
    refs=[("R", "from the side"), ("G", "from above"), ("S2", "beside the S-shaped tube")],
    build=["Round tube with two small stubs below."],
)
P.part(
    "locking_nut",
    "Nut of the headshell",
    "ring",
    dict(dia=A(13.4), h=A(15.6, "y 217.2 to 232.8")),
    dims=dict(front_dia=A(12.5), knurl_len=A(4.0, "y 223 to 227")),
    profile=dict(
        kind="solids",
        base="rear end; its height runs to the player",
        solids=[
            dict(rz=[[0, 0], [6.0, 0], [6.2, 0.5], [6.2, 5.6], [0, 5.6]]),
            dict(rz=[[0, 5.6], [6.4, 5.6], [6.7, 5.9], [6.7, 9.3], [6.4, 9.6], [0, 9.6]]),
            dict(rz=[[0, 9.6], [6.25, 9.6], [6.25, 15.0], [5.7, 15.6], [0, 15.6]]),
        ],
        c="photo",
        src="R+G+K",
        tol=0.4,
    ),
    look=dict(type="locking_nut", style="knurled"),
    material="metal",
    colour="#bfc0c1",
    finish="satin with a cross-knurled band",
    motion=dict(kind="rotate", axis="y"),
    refs=[("K", "close up"), ("R", "from the side"), ("G", "from above")],
    build=["Revolve the profile; diamond knurl on the band."],
)
P.part(
    "shell_plug",
    "Plug of the headshell",
    "other",
    dict(dia=A(12.0, "washer", 0.6), h=A(12.0, "y 231 to 243", 0.8)),
    dims=dict(plug_dia=A(8.0)),
    profile=dict(
        kind="solids",
        base="rear end; its height runs to the player",
        solids=[
            dict(cyl=[8.0, 12.0]),
            dict(cyl=[11.6, 0.8], at=[0, 0, 6.6], colour="#1c1c1e"),
            dict(cyl=[1.6, 3.0], at=[0, -3.6, 3.4], axis=[0, -1, 0]),
        ],
        c="photo",
        src="R+K",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="metal, rubber washer",
    colour="#c5c3bd",
    finish="bright",
    refs=[("R", "plug and washer"), ("K", "dark washer beside the headshell"), ("C", "at an angle")],
    build=["Round plug with a thin black washer and a small pin."],
)
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(w=A(20.0, "at its front plate"), d=A(48.5, "y 242.5 to 291"), h=A(10.0, "front end 34 to rear top 44 over the deck", 1)),
    dims=dict(
        stem_w=A(11.4),
        slot_len=A(12.5, tol=1),
        slot_w=A(4.4, tol=0.6),
        slot_pitch=A(12.6, tol=0.8),
        lift_len=A(16.2, "finger lift to the right", 1.5),
        plate_t=A(2.2, tol=0.6),
    ),
    profile=dict(
        kind="solids",
        base="top of the stem at its rear end; the point is the middle line",
        solids=[
            dict(xy=[[-5.7, 0], [5.7, 0], [5.7, 32.5], [-5.7, 32.5]], h=2.6, at=[0, 0, -2.6], round=0.4),
            dict(box=[11.4, 2.0, 10.0], r=0.3, at=[0, 1.0, -11.0]),
            dict(box=[1.4, 32, 5.0], at=[-5.0, 16.2, -5.4]),
            dict(box=[1.4, 32, 5.0], at=[5.0, 16.2, -5.4]),
            dict(
                xy=[
                    [-5.7, 31.5],
                    [-8, 33.4],
                    [-10.0, 33.6],
                    [-10.0, 45.2],
                    [-8.8, 47.2],
                    [-4, 48.2],
                    [0, 48.5],
                    [4, 48.2],
                    [8.8, 47.2],
                    [10.0, 45.2],
                    [10.0, 33.6],
                    [8, 33.4],
                    [5.7, 31.5],
                ],
                holes=[shift(turn(pill(12.0, 4.2), 90), x, 40.0) for x in (-6.6, 6.6)],
                h=2.2,
                at=[0, 0, -4.0],
            ),
        ]
        + [dict(box=[6.0, 0.5, 0.2], at=[0, y, -1.9], colour="#2a2a2c") for y in (36.5, 39.0, 41.5, 44)]
        + [dict(path=[[5.0, 26.2, -2.0], [8.2, 26.0, 0], [11.4, 25.9, 0.8], [20.5, 26.3, 0.4], [21.6, 26.3, -0.6]], dia=2.4)],
        c="photo",
        src="R+G+C+A3",
        tol=0.8,
    ),
    look=dict(type="headshell"),
    material="cast metal",
    colour="#b6b7b8",
    finish="satin silver",
    detail=[
        "Long narrow stem with a wider front plate, two long slots and four fine grooves; the maker's name on the stem stays blank.",
        "The unit in the photos has no cartridge: none is supplied.",
    ],
    refs=[("C", "close up"), ("G", "from above"), ("R", "from the side"), ("A3", "at an angle"), ("USED2", "on a used unit")],
    build=["Stem and front plate, slots cut, finger lift bent to the right."],
)
P.part(
    "lead_wires",
    "Lead wires of the headshell",
    "cable",
    dict(w=A(8.0, tol=1.5), d=A(45.0, tol=4), h=A(6.0, tol=2)),
    dims=dict(wire_dia=est(0.9, "thin wire", 0.3), clip_dia=est(1.8, "gold clip", 0.4)),
    profile=dict(
        kind="solids",
        base="middle line under the stem",
        solids=[
            q
            for x, c in ((-3, "#d8d6cf"), (-1, "#3f8f5a"), (1, "#c9423a"), (3, "#3d66b5"))
            for q in (
                dict(
                    path=[[x * 0.6, 2, -6.5], [x, 12, -6.2], [x * 1.2, 24, -4.2], [x, 34, -5.4], [x, 41, -7.4]], dia=0.9, colour=c
                ),
                dict(path=[[x, 41, -7.4], [x, 46.5, -8.6]], dia=1.8, colour="#b98a45", metal=True),
                dict(path=[[x * 0.6, 1.6, -6.5], [x * 0.7, 7.5, -6.4]], dia=1.8, colour="#b98a45", metal=True),
            )
        ],
        c="photo",
        src="C+R",
        tol=2,
    ),
    look=dict(type="cable"),
    material="copper wire, gold-plated clips",
    colour="#b98a45",
    finish="coloured wire",
    refs=[("C", "four wires with their clips"), ("R", "from the side"), ("A3", "clips under the front plate")],
    build=["Four thin wires with a clip at each end."],
)
P.part(
    "rear_shaft",
    "Shaft of the weight",
    "other",
    dict(dia=A(6.8, "z 31.8 to 38.7"), h=A(43.0, "y 66 back into the weight", 8)),
    profile=dict(
        kind="solids", base="front end; its height runs to the rear", solids=[dict(cyl=[6.8, 43])], c="photo", src="R+G", tol=0.5
    ),
    look=dict(type="other"),
    material="steel",
    colour="#c9cacb",
    finish="bright",
    refs=[("R", "between block and weight"), ("G", "from above"), ("B", "from the rear")],
    build=["Round shaft."],
    unknown=["its thread and hidden end"],
)
P.part(
    "pressure_ring",
    "Scale ring of the weight",
    "ring",
    dict(dia=A(24.6), h=A(11.4, "y 56.7 to 45.3")),
    dims=dict(front_dia=A(15.0, "its scale lies on the cone", 0.8)),
    profile=dict(
        kind="solids",
        base="front end; its height runs to the rear",
        solids=[dict(rz=[[3.6, 0], [7.4, 0], [12.2, 6.0], [12.3, 6.6], [12.3, 11.0], [12.0, 11.4], [3.6, 11.4], [3.6, 0]])]
        + [
            dict(
                box=[0.5, 2.6, 0.3],
                at=[r2(10.0 * math.sin(math.radians(a))), r2(-10.0 * math.cos(math.radians(a))), 3.0],
                axis=[r2(0.78 * math.sin(math.radians(a))), r2(-0.78 * math.cos(math.radians(a))), -0.63],
                colour="#e6e6e4",
            )
            for a in ()
        ],
        c="photo",
        src="R+G+SPW",
        tol=0.5,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="plastic",
    colour="#19191b",
    finish="black, printing white",
    printed=["0", "0.5", "1", "1.5", "2", "2.5", "a mark at each number and between"],
    motion=dict(kind="rotate", axis="y", note="turns alone to set the zero (published range 0 to 3.5 g)"),
    refs=[("R", "scale on the cone"), ("A3", "numbers"), ("SPW", "spare part"), ("M6", "named")],
    build=["Cone with a short cylinder behind it; the white numbers stand on the cone."],
)
P.part(
    "counterweight",
    "Counterweight",
    "other",
    dict(dia=A(24.8), h=A(23.3, "y 45.3 to 22")),
    dims=dict(rear_dia=A(16.4), grooves=A(8, "long grip grooves", 2), groove_len=A(15.0, tol=1), weight_g=pub(75, "M11")),
    profile=dict(
        kind="solids",
        base="front end; its height runs to the rear",
        solids=[dict(rz=[[0, 0], [12.4, 0], [12.4, 0.8], [8.5, 22.6], [8.0, 23.3], [0, 23.3]])]
        + [
            dict(
                rz=[[0, 0], [0.9, 0.7], [0.9, 14.3], [0, 15.0]],
                at=[r2(11.95 * math.sin(math.radians(a))), r2(-11.95 * math.cos(math.radians(a))), 4.0],
                axis=[r2(-0.176 * math.sin(math.radians(a))), r2(0.176 * math.cos(math.radians(a))), 0.984],
                cut=True,
            )
            for a in range(0, 360, 45)
        ]
        + [dict(cyl=[5.0, 3], at=[0, 0, 21.5], cut=True)],
        c="photo",
        src="R+G+SPW",
        tol=0.6,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#b4b5b6",
    finish="satin silver",
    motion=dict(kind="rotate and slide", axis="y"),
    refs=[("R", "from the side"), ("SPW", "spare part"), ("B", "from the rear"), ("G", "from above")],
    build=["Cone with eight long grooves."],
)
CLIP = [
    [-9.4, 6.0],
    [-9.4, 12.2],
    [-6.6, 12.8],
    [-5.6, 8.0],
    [-4.4, 5.4],
    [0, 3.0],
    [4.4, 5.4],
    [5.6, 8.0],
    [6.2, 12.6],
    [9.0, 12.6],
    [9.4, 7.0],
    [7.0, 1.6],
    [2.0, 0],
    [-3.0, 0],
    [-7.6, 2.4],
]
P.part(
    "rest_post",
    "Post of the arm rest",
    "other",
    dict(dia=A(8.0), h=A(6.8, "from 24.4 to 31.2 over the deck")),
    profile=dict(
        kind="solids",
        base="24.4 over the deck",
        solids=[dict(rz=[[0, -1], [3.2, -1], [3.2, 3], [4.0, 6.8], [0, 6.8]])],
        c="photo",
        src="R+SPR",
        tol=0.7,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#1a1a1c",
    finish="black",
    refs=[("R", "foot under the clip"), ("SPR", "loose arm rest with its round foot")],
    build=["Short round foot."],
)
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(w=A(18.8, "x 381.6 to 400.4"), d=A(12.3, "y 137.6 to 149.9"), h=A(12.8, "from 30.2 to 43 over the deck")),
    dims=dict(seat_h=A(32.2, "where the tube lies, over the deck", 0.8)),
    profile=dict(
        kind="solids", base="30.2 over the deck", solids=[dict(pts=CLIP, d=12.2, round=0.4)], c="photo", src="R+G+SPR", tol=0.8
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black",
    refs=[("R", "from the side"), ("G", "from above"), ("SPR", "spare part"), ("K", "dark clip beside the arm")],
    build=["Open clip round the tube."],
)
P.part(
    "arm_clamp",
    "Arm clip",
    "lever",
    dict(w=A(20.0, tol=1.5), d=A(5.0), h=A(16.4, "up to 46.6 over the deck")),
    dims=dict(tab_w=A(4.2, "tab on top")),
    profile=dict(
        kind="solids",
        base="30.2 over the deck",
        solids=[
            dict(
                pts=[
                    [7.8, 3],
                    [10.2, 3],
                    [10.4, 11],
                    [8.8, 14.2],
                    [5, 16.4],
                    [-1, 16.4],
                    [-3.2, 15.0],
                    [-4.6, 13.6],
                    [-1, 13.0],
                    [4, 12.4],
                    [6.8, 10.4],
                ],
                d=4.6,
                round=0.4,
            )
        ],
        c="photo",
        src="R+SPC+G",
        tol=1.0,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black",
    motion=dict(kind="swing", axis="y", note="a hook over the tube; it swings up"),
    refs=[("SPC", "spare part: curved hook"), ("R", "closed, from the side"), ("G", "from above")],
    build=["Curved flat hook over the tube."],
)
pol = lambda r, a: (r2(r * math.sin(math.radians(a))), r2(-r * math.cos(math.radians(a))))  # round the pivot
LIFT = (
    [pol(41.0, a) for a in range(184, 250, 6)]
    + [pol(40.4, 250), pol(39.4, 251.5), pol(38.4, 250)]
    + [pol(37.6, a) for a in range(246, 183, -6)]
)
P.part(
    "arm_lifter",
    "Arm lifter",
    "other",
    dict(w=A(41.0, "x 352 to 391"), d=A(29.0, "y 101 to 131.4", 1.5), h=A(7.0, "from 24.7 to 31.7 over the deck")),
    dims=dict(curve_r=A(39.3, "from the pivot", 1), bar_w=A(3.4)),
    profile=dict(
        kind="solids",
        base="24.7 over the deck; the point is the pivot",
        solids=[
            dict(xy=[list(q) for q in LIFT], h=4.6, round=0.4),
            dict(path=[[*pol(39.3, a), 4.9] for a in range(186, 248, 6)], dia=3.0, colour="#1b1b1d"),
            dict(box=[11.0, 13.0, 4.0], r=1.5, at=[-1.6, 33.4, -0.2], round=0.3),
            dict(cyl=[5.4, 0.6], at=[1.6, 30.0, 3.6], colour="#8a7a62", metal=True),
        ],
        c="photo",
        src="R+G+SPL+TOP",
        tol=0.9,
    ),
    look=dict(type="arm_lift"),
    material="cast metal, rubber edge",
    colour="#adaeaf",
    finish="satin silver, black edge on top",
    motion=dict(kind="lift", axis="z", travel_mm=est(8, "the lever lifts the stylus clear of the record", 3)),
    refs=[
        ("SPL", "spare part"),
        ("TOP", "curve and screw from above"),
        ("G", "left end in front of the base"),
        ("R", "from the side"),
    ],
    build=["Curved bar about the pivot with a black rubber edge, foot with a screw on the carrier."],
)
P.part(
    "lifter_lever",
    "Lifter lever",
    "lever",
    dict(w=A(30.6, "x 399.5 to 430"), d=A(41.0, "y 127 to 168", 1.5), h=A(18.0, "from 12 to 30 over the deck")),
    dims=dict(axle_dia=A(5.3), rod_dia=A(2.4), handle_w=A(5.8), handle_len=A(23.0, tol=1.5)),
    profile=dict(
        kind="solids",
        base="12.0 over the deck; the point is the root of its axle",
        solids=[
            dict(cyl=[5.3, 14.6], at=[0, 0, 3.6], axis=[1, 0, 0]),
            dict(
                path=[[14, 0, 3.6], [24.4, 0, 3.6], [26.4, 1.4, 4.2], [27.4, 11.5, 9.4], [27.4, 17, 12.4]],
                dia=2.4,
                colour="#c9bfae",
                metal=True,
            ),
            dict(
                side=[[13.6, 9.6], [15.5, 8.4], [23, 13.0], [37.0, 16.6], [37.2, 17.4], [31, 17.8], [23, 17.6], [18.5, 15.0]],
                w=5.8,
                at=[27.4, 0, 0],
                round=0.7,
            ),
        ],
        c="photo",
        src="R+G+TOP",
        tol=0.8,
    ),
    look=dict(type="cue_lever"),
    material="steel wire, metal handle",
    colour="#b4b5b6",
    finish="satin silver",
    motion=dict(kind="swing", axis="x", range_deg=est(60, "usual lifter", 20), note="toward the player: arm down; back: arm up"),
    refs=[("R", "from the side"), ("TOP", "from above"), ("G", "from above"), ("A3", "at an angle")],
    build=["Axle out of the carrier, bent wire, flat handle."],
)
P.part(
    "antiskate_knob",
    "ANTI-SKATING knob",
    "knob",
    dict(dia=A(18.0, tol=1.2), h=A(4.6, "from 13 to 17.6 over the deck", 0.8)),
    dims=dict(ribs=est(24, "fine ribs, blurred in the pictures", 8)),
    profile=dict(
        kind="solids",
        base="13.0 over the deck",
        solids=[dict(xy=ribbed(9.0, 24), h=3.6), dict(rz=[[0, 3.6], [8.7, 3.6], [8.2, 4.4], [6.0, 4.6], [0, 4.4]])],
        c="photo",
        src="G+R+A3",
        tol=0.9,
    ),
    look=dict(type="knob", style="fluted flat"),
    material="plastic",
    colour="#19191b",
    finish="black, printing white",
    motion=dict(kind="rotate", axis="z", range_deg=est(180, "scale not readable", 60)),
    refs=[("G", "half under the housing"), ("A3", "ribbed edge"), ("R", "dark disc in the window"), ("M6", "named")],
    build=["Flat ribbed disc that disappears under the housing."],
    unknown=["its scale"],
)
P.part(
    "height_lock",
    "Lock lever of the arm height",
    "lever",
    dict(w=A(9.0, tol=1.5), d=A(16.0, "y 54.8 to 71"), h=A(4.4, "from 13 to 17.4 over the deck")),
    profile=dict(
        kind="solids",
        base="13.0 over the deck",
        solids=[dict(xy=[[-3.6, 8.0], [-3.2, -6.0], [-1.5, -8.0], [4.0, -7.0], [5.0, -5.0], [2.4, 8.0]], h=4.4, round=0.5)],
        c="photo",
        src="R+G+B",
        tol=0.9,
    ),
    look=dict(type="lever"),
    material="plastic",
    colour="#19191b",
    finish="satin black",
    motion=dict(kind="swing", axis="z", range_deg=est(40, "usual lock lever", 15)),
    refs=[("R", "from the side"), ("G", "black end behind the arm"), ("B", "from the rear"), ("M6", "named")],
    build=["Short flat lever at the rear of the base."],
)
SPATH = [
    (383.8, 117.7),
    (367.4, 135.3),
    (358.4, 151.9),
    (350.5, 174.4),
    (346.3, 194.8),
    (338.9, 216.3),
    (323.9, 232.6),
    (305.1, 242.3),
    (291.7, 247.8),
    (280.9, 253.2),
]
P.part(
    "s_tube",
    "S-shaped arm tube",
    "other",
    dict(
        w=photo(103.0, "TOP", "as it stands in the maker picture", 3),
        d=photo(135.5, "TOP", tol=3),
        h=photo(13.4, "TOP+S2", "its nut", 1),
    ),
    dims=dict(tube_dia=photo(9.0, "TOP+S2", tol=0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(path=[[r2(x - 332), r2(y - 185), 6.7] for x, y in SPATH], dia=9.0),
            dict(rz=[[0, 0], [6.7, 0], [6.7, 14], [0, 14]], at=[-51.1, 68.2, 6.7], axis=[-0.9, 0.43, 0]),
        ],
        c="photo",
        src="TOP+S2",
        tol=2,
    ),
    look=dict(type="arm_tube"),
    material="aluminium",
    colour="#c9cacb",
    finish="satin",
    refs=[("TOP", "fitted"), ("S2", "loose on the mat"), ("HERO", "fitted, at an angle")],
    build=["Bent tube with the same nut; it takes the place of the straight tube."],
)
P.part(
    "shell_weight",
    "Plate weight for the headshell",
    "other",
    dict(
        w=est(17.0, "fits on the front plate", 2),
        d=est(22.0, "its length in the picture over that width", 3),
        h=est(1.2, "2.5 g of steel", 0.5),
    ),
    dims=dict(slot_len=est(11.5, "from the picture", 2), slot_w=est(3.6, "from the picture", 0.8)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rrect(17, 22, 2.2), holes=[pill(11.5, 3.6, 8, 0, -6), pill(11.5, 3.6, 8, 0, 6)], h=1.2, round=0.2)],
        c="est",
        src=None,
        tol=3,
    ),
    look=dict(type="other"),
    material="steel",
    colour="#c8c9ca",
    finish="bright",
    refs=[("SPH", "spare part MT320030201"), ("M6", "text: additional weights")],
    build=["Small plate with two slots."],
)
P.part(
    "dust_cover",
    "Dust cover",
    "other",
    dict(
        w=est(440.0, "stands on the rubber case, a little inside its edge", 6),
        d=est(362.0, "the same", 6),
        h=est(62.0, "must clear the arm: 47.3 over the deck", 12),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [7, 58], [11, 62]], w=440, d=362, r=12, alpha=0.25),
            dict(inset=[[2.5, -1], [9.5, 57], [13, 59.5]], w=440, d=362, r=12, cut=True),
        ],
        c="est",
        src=None,
        tol=8,
    ),
    look=dict(type="other"),
    material="clear acrylic (est)",
    colour="#9aa0a0",
    finish="clear, glossy",
    refs=[("COVER", "on a used sister unit"), ("PAGE", "the shop unit came without it")],
    build=["Clear hood without hinges; it lies loose on the case."],
    unknown=["true sizes"],
)

# ---- placement: case ---------------------------------------------------------------------------------------------------------
MX, MY = 223.3, 185.0


def on(part, id, x, y, z, src="G+A1+A2+A3", tol=0.6, how="height over the deck, " + CAMS, **k):
    P.place(
        part,
        id,
        x if isinstance(x, Num) else photo(r2(x), src, None, tol),
        y if isinstance(y, Num) else photo(r2(y), src, None, tol),
        zt(z, src, how, tol),
        **k,
    )


BZ = ph(8.5, "L+R+B", "underside of the corner blocks", 0.7)
P.place("base", "body", MX, MY, BZ)
P.place("shell", "shell", MX, MY, BZ, parent="body")
on("deck_plate", "deck.plate", MX, MY, -4.0, "L+R+B", parent="shell")
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot", f"foot_{n}", a, b, est(0.0, "stands on the desk", 0.1), parent="body")
for i, (a, b) in enumerate(SCREWS + [(221.7, 345.4)]):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        un(a, None, 1.2),
        un(b, None, 1.2),
        est(24.0, "deep in its well: too dark to measure", 6),
        face="bottom",
        rot=25 * i % 90,
        parent="body",
    )
for i, (a, b) in enumerate(PLUGS):
    P.place(
        "case_plug",
        f"case_plug_{i + 1}",
        un(a, None, 1.2),
        un(b, None, 1.2),
        zt(-65.0, "U", "end of the shallow well", 2),
        face="bottom",
        rot=25 * i % 90,
        parent="body",
    )
BELLY = zt(-69.0, "U+L+R", "belly of the underside", 0.8)
P.place(
    "socket_panel",
    "under.panel",
    un(QX),
    un(QY),
    zt(-48.0, "U", "its rear side; the face lies 50 under the deck", 4),
    face="bottom",
    parent="body",
)
for i, (a, b) in enumerate(((265, 96.5), (252.1, 71.1), (255.5, 79.1), (223.2, 96.7), (194.6, 71.6), (183, 68), (178.9, 99.8))):
    P.place(
        "panel_screw",
        f"under.panel_screw_{i + 1}",
        un(a),
        un(b),
        zt(-50.0, "U", "face of the socket panel", 4),
        face="bottom",
        rot=20 * i,
        parent="under.panel",
    )
P.place(
    "vent",
    "under.vent",
    un(111.6),
    un(135.3),
    zt(-66.6, "U", "its inner side: the face is level with the belly", 1),
    face="bottom",
    parent="body",
)
P.place(
    "label_wide",
    "label_wide",
    un(221.0),
    un(158.0),
    ph(4.55, "B+U", "on the raised middle of the underside", 1.5),
    face="bottom",
    parent="body",
)
P.place("label_type", "label_type", un(253.4), un(197.85), BELLY, face="bottom", parent="body")
P.place("label_date", "label_date", un(179.85), un(189.25), BELLY, face="bottom", parent="body")
for p, i, a, b, n in (
    ("rca_r", "under.rca_r", 263.9, 73.0, "RCA output, printed R"),
    ("rca_l", "under.rca_l", 264.7, 86.1, "RCA output, printed L"),
    ("gain_knob", "under.usb_gain", 252.6, 95.9, "printed GAIN with an arc from + to -"),
    ("usb_b", "under.usb", 237.2, 95.9, "printed USB"),
    ("line_switch", "under.phono_line", 226.2, 71.8, "printed PHONO and LINE, a line leads to the RCA sockets"),
    ("ac_inlet", "under.ac_in", 203.0, 88.6, "power inlet, no print"),
    ("voltage_selector", "under.voltage", 181.4, 87.4, "printed 240V/50Hz, 230V/50Hz and 115V/60Hz"),
):
    P.place(p, i, un(a), un(b), zt(-50.0, "U", "face of the socket panel", 4), face="bottom", parent="under.panel", note=n)

# ---- placement: deck -------------------------------------------------------------------------------------------------------------
on("platter_well", "deck.platter_well", CX, CY, -12.0, "D", 1.5, parent="shell")
on("motor_plate", "deck.motor_plate", CX, CY, -3.3, "D", 1.5, parent="shell")
on("motor_rotor", "deck.motor_rotor", CX, CY, -4.0, "D", 2, parent="deck.motor_plate")
on("motor_hub", "deck.motor_hub", CX, CY, -2.0, "D", 2, parent="deck.motor_rotor")
for i, (a, b) in enumerate(
    (
        (323.2, 115.5),
        (322.2, 255.6),
        (200.7, 44.2),
        (200.7, 325),
        (77.4, 114.2),
        (77.4, 254.2),
        (251, 135.8),
        (151.3, 135.2),
        (250.9, 234.4),
        (151.1, 233.9),
    )
):
    on("plate_screw", f"deck.plate_screw_{i + 1}", a, b, -1.8, "D", 1, rot=25 * i, face="top", parent="deck.motor_plate")
for i, (a, b) in enumerate(((317.7, 136.3), (316.3, 194.3))):
    on("gold_screw", f"deck.earth_screw_{i + 1}", a, b, -1.8, "D", 1, rot=30 * i, face="top", parent="deck.motor_plate")
on("label_serial", "deck.label_serial", 97.0, 196.0, -1.8, "D", 4, face="top", parent="deck.motor_plate")
on("label_caution", "deck.label_caution", 288.0, 196.0, -1.8, "D", 4, face="top", parent="deck.motor_plate")
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=83.5,
    rim=dict(bottom_r=164.0, lip_r=164.2, cone_bottom_h=7.0, cone_top_r=150.5, cone_top_h=17.5, top_h=17.6),
    strobe=dict(rows=[], note="no dots: 90 shallow grooves, one every 4 degrees"),
    slipmat=dict(dia=295.0, thickness=2.5, color="#232325"),
    manual_ref="Platter",
)
on("slip_mat", "deck.slip_mat", CX, CY, 19.0, "A1+A2+A3", 0.7, parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=103.5)
for n, x, y, a in KEYS:
    r = 135 if n == "rear" else 45
    on("start_ring", f"deck.start_ring_{n}", x, y, -13.4, "G+KEY+LOW", 0.8, rot=r, parent="shell")
    P.put(
        "start_key",
        f"deck.start_stop_{n}",
        (kk(x), kk(y)),
        "deck",
        f"START/STOP ({n})",
        label="START/STOP",
        z_base=72.0,
        rot_deg=r,
        manual_ref="START/STOP: one key for each way the deck can stand",
    )
for n, y, s, a in (("start_time", 57.0, 1, 315), ("brake_time", 313.0, -1, 225)):
    q = wheel_at(y, s)
    P.put(
        "time_wheel",
        f"deck.{n}",
        (kk(r2(q[0]), "hidden axis; the visible edge is 26 nearer to the key", 4), kk(r2(q[1]), "hidden axis", 4)),
        "deck",
        ("START" if s > 0 else "BRAKE") + " TIME wheel",
        z_base=71.9,
        rot_deg=a,
        manual_ref="start/brake time adjust",
        note="rear and front wheel: no print beside them says which is which",
    )
on("rocker_ring", "deck.rocker_ring", 16.0, 183.2, -17.0, "G+L", 1, parent="shell")
P.put(
    "rocker_key",
    "deck.fwd_rev",
    (ph(16.0, "G+A1"), ph(183.2, "G+A1")),
    "deck",
    "FWD/REV rocker",
    z_base=68.5,
    manual_ref="forward/reverse",
)
P.put(
    "power_ring",
    "deck.power_light",
    (ph(331.7, "TOP+G"), ph(34.0, "TOP+G")),
    "deck",
    "Lit ring of the POWER button",
    light_color="#2f7bff",
)
P.put(
    "power_button",
    "deck.power",
    (ph(331.7, "TOP+G"), ph(34.0, "TOP+G")),
    "deck",
    "POWER button",
    legend="power sign",
    positions=["OFF", "ON"],
    manual_ref="power button",
)
on("weight_post", "deck.weight_post", 391.0, 34.6, 0, "TOP", 0.6, parent="deck.plate")
DX, DY = ph(376.6, "G+TOP+C", "middle of the frame", 0.3), ph(287.5, "G+TOP+C", "middle of the frame", 0.3)
on("display_ring", "deck.display_ring", DX, DY, 0, "G+C", 0.4, parent="deck.plate")
P.put("display", "deck.display", (DX, DY), "deck", "Display", z_base=74.0, light_color="#8fd0ff", manual_ref="display, p.9")
P.put("small_button", "deck.bpm", (ph(402.6, "C+G"), ph(256.2, "C+G")), "deck", "BPM button", label="BPM", manual_ref="BPM")
P.put(
    "small_button",
    "deck.pitch",
    (ph(402.3, "C+G"), ph(319.4, "C+G")),
    "deck",
    "PITCH button",
    label="PITCH",
    manual_ref="pitch range",
)
on("key_field", "deck.key_field", 356.4, 339.9, 0.0, "G", 0.4, parent="deck.plate")
on("fader_field", "deck.fader_field", 427.3, 282.05, 0.0, "G", 0.4, parent="deck.plate")
for i, (a, b) in enumerate(((300.4, 350.3), (412.0, 350.4), (417.1, 213.6), (416.5, 350.4))):
    on("deck_screw", f"deck.screw_{i + 1}", a, b, -1.4, "G+K", 0.4, rot=20 * i, face="top", parent="deck.plate")
for id, x, n, l, m in (
    ("speed_33", 315.9, "Speed 33", "33", "33 RPM; with 45 pressed as well: 78"),
    ("speed_45", 343.6, "Speed 45", "45", "45 RPM"),
    ("key_lock", 371.0, "KEY LOCK", "KEY LOCK", "key lock"),
    ("quartz", 398.0, "QUARTZ", "QUARTZ", "quartz lock"),
):
    P.put(
        "round_key",
        "deck." + id,
        (ph(x, "G+C+TOP", None, 0.3), ph(340.0, "G+C+TOP", None, 0.3)),
        "deck",
        n,
        label=l,
        manual_ref=m,
    )
P.put(
    "target_light",
    "deck.target_light",
    (ph(288.8, "G+TOP"), ph(339.7, "G+TOP")),
    "deck",
    "Target light socket",
    manual_ref="target light",
)
on("fader_strip", "pitch.strip", 426.6, 282.6, 0, "G+K+A3", 0.4, parent="deck.plate")
P.put(
    "fader_cap",
    "pitch.fader",
    (ph(427.0, "G+C"), ph(273.0, "G", "as it stands in the shop photos; 0 % is y 282.4", 0.5)),
    "pitch",
    "Tempo fader",
    z_base=84.4,
    slot=dict(x=427.0, y0=227.0, y1=337.0, w=2.8),
    travel_mm=100.0,
    range="+-8, +-10, +-20, +-50 %",
    orientation="vertical",
    manual_ref="pitch slider",
)

# ---- placement: tonearm ------------------------------------------------------------------------------------------------------------
arm_on = lambda part, id, x, y, z, src="R+G+A3+B", tol=0.6, **k: on(part, id, x, y, z, src, tol, **k)
arm_on("arm_seat", "tonearm.seat", PX, PY, 0, parent="deck.plate")
arm_on("height_ring", "tonearm.height_ring.ring", PX, PY, 0, parent="deck.plate")
arm_on("arm_base", "tonearm.base", PX, PY, 7.5, parent="tonearm.height_ring.ring")
arm_on("turret", "tonearm.turret", PX, PY, 13.0, parent="tonearm.base")
arm_on("arm_bracket", "tonearm.bracket", PX, PY, 24.0, parent="tonearm.turret")
for n, x, s in (("l", 377.3, -1), ("r", 403.1, 1)):
    arm_on("pivot_screw", f"tonearm.pivot_screw_{n}", x, 90.4, 38.2, axis=(s, 0, 0), rot=35, parent="tonearm.bracket")
arm_on("arm_block", "tonearm.block", PX, PY, 30.0, parent="tonearm.bracket")
Y1, Y0 = (0, 1, -0.013), (0, -1, 0)
arm_on("tube_collar", "tonearm.collar", AX, 109.3, 37.6, axis=Y1, parent="tonearm.block")
arm_on("arm_tube", "tonearm.tube", AX, 123.8, 37.4, axis=Y1, parent="tonearm.collar")
arm_on("locking_nut", "tonearm.locking_nut.nut", AX, 217.2, 36.2, axis=Y1, parent="tonearm.tube")
arm_on("shell_plug", "tonearm.headshell.plug", AX, 231.0, 36.0, axis=Y1, parent="tonearm.locking_nut.nut")
arm_on("headshell", "tonearm.headshell.shell", AX, 242.7, 43.4, axis=(0, 0.04, 1), parent="tonearm.headshell.plug")
arm_on("lead_wires", "tonearm.lead_wires", AX, 242.7, 43.0, tol=1.5, parent="tonearm.headshell.shell")
arm_on("rear_shaft", "tonearm.rear_shaft", AX, 67.0, 35.2, axis=Y0, parent="tonearm.block")
arm_on("pressure_ring", "tonearm.pressure_ring", AX, 56.7, 35.2, axis=Y0, parent="tonearm.counterweight")
arm_on("counterweight", "tonearm.counterweight", AX, 45.3, 35.1, axis=Y0, rot=22, parent="tonearm.rear_shaft")
arm_on("rest_post", "tonearm.rest_post", AX, 141.0, 24.4, parent="tonearm.turret")
arm_on("arm_rest", "tonearm.arm_rest.rest", AX, 143.7, 30.2, parent="tonearm.rest_post")
arm_on("arm_clamp", "tonearm.arm_clamp.hook", AX, 143.7, 30.2, parent="tonearm.arm_rest.rest")
arm_on("arm_lifter", "tonearm.arm_lifter.bar", PX, PY, 24.7, parent="tonearm.turret")
arm_on("lifter_lever", "tonearm.lifter_lever.lever", 399.5, 130.9, 12.4, parent="tonearm.turret")
arm_on("antiskate_knob", "tonearm.anti_skating.dial", 415.0, 90.9, 13.0, parent="tonearm.base")
arm_on("height_lock", "tonearm.height_lock.lever", 403.4, 62.8, 13.0, parent="tonearm.base")
for part, id, x, y, n in (
    ("s_tube", "box.s_tube", 540, 120, "supplied beside the straight tube"),
    ("shell_weight", "box.shell_weight", 500, 40, "supplied, sits on the headshell when it is needed"),
    ("dust_cover", "box.dust_cover", 223.3, 185, "loose hood"),
):
    P.place(
        part,
        id,
        est(x, "loose piece", 1),
        est(y, "loose piece", 1),
        zt(-3.9, "L", None, 1) if part == "dust_cover" else est(0, "loose piece", 1),
        shown=False,
        note=n,
    )

# ---- tonearm as the studio reads it -----------------------------------------------------------------------------------------------------
G_ = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="M6", **k)
q2 = lambda x, y: (A(round(x, 1)), A(round(y, 1)))
G_(
    "tonearm.arm",
    "Tone arm (straight tube, static balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.seat",
        "tonearm.base",
        "tonearm.turret",
        "tonearm.bracket",
        "tonearm.pivot_screw_l",
        "tonearm.pivot_screw_r",
        "tonearm.block",
        "tonearm.collar",
        "tonearm.tube",
        "tonearm.rear_shaft",
    ],
    dia=90.8,
    h=47.3,
    manual_ref="Tonearm",
    tonearm=dict(
        kind="straight tube (an S-shaped one is supplied too), gimbal bearing, static balance",
        pivot=dict(x=390.2, y=90.1),
        pivot_to_spindle_mm=dict(measured=round(math.hypot(px - cx, py - cy), 1)),
        rest_tip=dict(x=391.0, y=291.0),
        rest_direction_deg=0.0,
        arm_axis_h_mm=37.0,
        arm_axis_falls_deg=0.8,
        top_h_mm=47.3,
        tube_dia_mm=9.0,
        tube_path_rest_xy=dict(points=[[390.2, 90.1], [391.0, 109.3], [391.0, 217.2], [391.0, 242.5]]),
        rear_stub=dict(dir_xy=[0, -1], length_mm=68.1, dia_mm=6.8),
        counterweight=dict(
            centre_behind_pivot_mm=56.5,
            dia_mm=24.8,
            length_mm=23.3,
            pressure_ring=dict(dia_mm=24.6, len_mm=11.4, scale="0 to 3.5 g (published)"),
        ),
        gimbal_yoke=dict(yaw_deg=0, top_h_mm=47.3),
        turret=dict(dia_mm=41.4, h_mm=25.0),
        base_well=dict(dia_mm=90.8, depth_mm=0, rings_dia_mm=[90.8, 85.4, 77.0, 71.0, 41.4]),
        height_ring=dict(dia_mm=85.4, h_mm=11.0, range_mm=6),
        headshell=dict(
            root_xy=[391.0, 242.5],
            plate_len_mm=48.5,
            plate_w_mm=20.0,
            plate_t_mm=2.2,
            nut_dia_mm=13.4,
            nut_len_mm=15.6,
            finger_lift_len_mm=16.2,
            color="#b6b7b8",
        ),
        arm_rest=dict(x=391.0, y=143.7, h_mm=43.0),
        arm_lift=dict(x=363.0, y=118.0, dia_mm=3.4, h_mm=31.7),
    ),
)
for i, name, type, at, pieces, dia, h, ref, part_of in (
    ("balance_weight", "Balance weight", "counterweight", (AX, 33.7), ["tonearm.counterweight"], 24.8, 47.6, "counterweight", 1),
    (
        "stylus_pressure",
        "Scale ring of the weight",
        "stylus_pressure_ring",
        (AX, 51.0),
        ["tonearm.pressure_ring"],
        24.6,
        47.5,
        "stylus pressure ring",
        1,
    ),
    (
        "headshell",
        "Headshell",
        "headshell",
        (AX, 267.0),
        ["tonearm.headshell.shell", "tonearm.headshell.plug", "tonearm.lead_wires"],
        20.0,
        44.0,
        "headshell",
        1,
    ),
    (
        "locking_nut",
        "Locking nut of the headshell",
        "locking_nut",
        (AX, 225.0),
        ["tonearm.locking_nut.nut"],
        13.4,
        43.0,
        "tonearm nut",
        1,
    ),
    (
        "arm_height",
        "Arm height ring",
        "arm_height_ring",
        (390.2, 90.1),
        ["tonearm.height_ring.ring"],
        85.4,
        11.0,
        "height adjustment",
        0,
    ),
    (
        "arm_height_lock",
        "Lock of the arm height",
        "tonearm_lock",
        (403.4, 62.8),
        ["tonearm.height_lock.lever"],
        16.0,
        17.4,
        "height lock",
        0,
    ),
    ("anti_skate", "Anti-skating", "tonearm_dial", (415.0, 90.9), ["tonearm.anti_skating.dial"], 18.0, 17.6, "anti-skating", 0),
    ("cue_lever", "Lifter lever", "cue_lever", (426.9, 155.0), ["tonearm.lifter_lever.lever"], 6.0, 30.0, "lift lever", 0),
    ("lift", "Arm lifter", "arm_lift", (363.0, 118.0), ["tonearm.arm_lifter.bar"], 3.4, 31.7, "tonearm lift", 0),
    ("rest", "Arm rest", "arm_rest", (AX, 143.7), ["tonearm.arm_rest.rest", "tonearm.rest_post"], 18.8, 43.0, "tonearm rest", 0),
    ("clamp", "Arm clip", "arm_clamp", (AX, 143.7), ["tonearm.arm_clamp.hook"], 20.0, 46.6, "tonearm clip", 0),
):
    G_(
        "tonearm." + i,
        name,
        type,
        q2(*at),
        pieces,
        dia=dia,
        h=h,
        manual_ref=ref,
        **(dict(part_of="tonearm.arm") if part_of else {}),
    )

# ---- printing on the deck ----------------------------------------------------------------------------------------------------------
INK = "#c9cacb"
LV = 0.05


def say(t, x0, y0, x1, y1, src="G+K", **k):
    k.setdefault("size_mm", round(y1 - y0, 2))
    P.print("printed_text", [x0, y0, x1, y1], src, text=t, color=k.pop("color", INK), level=k.pop("level", LV), **k)


def bar(x0, y0, x1, y1, w, src="G+K", **k):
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


def icon(name, src, outlines, level=LV, color=INK, **k):
    q = [p for o in outlines for p in o]
    P.print(
        "printed_icon",
        [round(f(p[i] for p in q), 2) for f, i in ((min, 0), (min, 1), (max, 0), (max, 1))],
        src,
        icon=name,
        color=color,
        level=level,
        **(dict(outline=outlines[0]) if len(outlines) == 1 else dict(outlines=outlines)),
        **k,
    )


def path(pts, w, src, level=LV, color=INK, **k):
    P.print(
        "printed_path",
        [round(f(p[i] for p in pts) + s * w / 2, 2) for f, i, s in ((min, 0, -1), (min, 1, -1), (max, 0, 1), (max, 1, 1))],
        src,
        points=pts,
        line_mm=w,
        color=color,
        level=level,
        **k,
    )


say("33", 314.3, 329.0, 317.7, 331.2)
bar(319.4, 330.1, 326.8, 330.1, 0.35)
say("78", 328.2, 329.0, 331.6, 331.2, note="both keys together")
bar(333.0, 330.1, 340.2, 330.1, 0.35)
say("45", 341.8, 329.0, 345.2, 331.2)
say("KEY LOCK", 363.8, 329.0, 378.2, 331.2)
say("QUARTZ", 392.4, 329.0, 403.6, 331.2)
say("TORQUE HOLD", 375.0, 349.1, 393.2, 351.2)
bar(368.3, 350.2, 374.2, 350.2, 0.35)
bar(394.0, 350.2, 400.0, 350.2, 0.35)
for c in ((402.6, 256.2), (402.3, 319.4)):  # silver lobe from the frame round the button
    a0 = math.degrees(math.atan2(c[0] - 376.6, 287.5 - c[1]))
    icon(
        "silver lobe round the button",
        "C+G",
        [
            [
                [r2(c[0] + 5.6 * math.sin(math.radians(a0 + t))), r2(c[1] - 5.6 * math.cos(math.radians(a0 + t)))]
                for t in range(-90, 91, 15)
            ]
            + [
                [r2(376.6 + 33.0 * math.sin(math.radians(a0 + t))), r2(287.5 - 33.0 * math.cos(math.radians(a0 + t)))]
                for t in (14, 7, 0, -7, -14)
            ]
        ],
        color="#b9babb",
    )
say("BPM", 404.6, 249.0, 411.4, 251.2, "C+G", rotation_deg=38, note="turned with the lobe")
say("PITCH", 404.4, 311.0, 413.2, 313.2, "C+G", rotation_deg=50, note="turned with the lobe")
say("HOLD 8%", 391.8, 324.6, 399.8, 326.4, "C+G", rotation_deg=50, note="small, turned with the lobe")
P.print(
    "printed_dots",
    [402.0, 263.0, 413.4, 312.0],
    "C+G",
    points=[
        [r2(376.6 + 35.8 * math.sin(math.radians(a))), r2(287.5 - 35.8 * math.cos(math.radians(a)))]
        for a in range(50, 131, 2)
        if not 84 < a < 96
    ],
    dot_mm=0.45,
    color=INK,
    level=LV,
    note="dotted arc from BPM to PITCH",
)
icon("contrast sign: circle, half filled", "C+G", [ring(1.4, 20, 412.4, 287.7), [[412.4, 286.3], [412.4, 289.1]]], line_mm=0.3)
for k in range(19):
    y = round(229.1 + 5.917 * k, 2)
    big = k in (0, 9, 18)
    w = 0.75 if big else 0.5
    bar(417.6, y, 425.4, y, w, level=1.85)
    bar(429.4, y, 436.3 if big else 436.0, y, w, level=1.85)
    if k < 18:
        bar(422.4, round(y + 2.96, 2), 425.1, round(y + 2.96, 2), 0.5, level=1.85)
        bar(429.3, round(y + 2.96, 2), 431.6, round(y + 2.96, 2), 0.5, level=1.85)
DDX, DDY = 353.2, 33.9
P.print(
    "printed_arc",
    [346.4, 27.1, 360.0, 40.7],
    "G+TOP",
    centre=[DDX, DDY],
    r_outer=6.75,
    arcs=[dict(a0=0, a1=360, w0=0.45, w1=0.45)],
    level=LV,
    color=INK,
    note="DIRECT DRIVE sign",
)
P.print(
    "printed_ticks",
    [347.2, 27.9, 359.2, 39.9],
    "G+TOP",
    centre=[DDX, DDY],
    r0=4.9,
    r1=5.9,
    marks=[[18 * k, 1.1] for k in range(20)],
    level=LV,
    color=INK,
    note="like the poles of a motor",
)
say("DIRECT", 349.8, 32.0, 356.6, 33.5, "G+TOP")
say("DRIVE", 350.4, 34.2, 356.0, 35.7, "G+TOP")
say("VARIABLE TORQUE", 344.0, 41.6, 362.4, 43.4, "G", note="ULTRA HIGH TORQUE on the unit in the maker's picture")
say("USB", 293.4, 33.2, 303.4, 36.6, "TOP+G", style="outlined capitals")
path([[305.2, 34.9], [314.6, 34.9]], 0.5, "TOP+G", note="USB sign")
path([[307.2, 34.9], [309.0, 32.6], [311.6, 32.6]], 0.5, "TOP+G", note="USB sign")
path([[308.8, 34.9], [310.6, 37.0], [313.0, 37.0]], 0.5, "TOP+G", note="USB sign")
P.print("printed_dots", [304.0, 33.9, 306.0, 35.9], "TOP+G", points=[[305.0, 34.9]], dot_mm=2.0, color=INK, level=LV)
icon("arrow head", "TOP+G", [[[314.4, 33.9], [316.4, 34.9], [314.4, 35.9]]])
path(
    [[r2(331.7 + 2.9 * math.sin(math.radians(a))), r2(34.3 - 2.9 * math.cos(math.radians(a)))] for a in range(35, 326, 15)],
    0.7,
    "PWR+P0",
    level=3.45,
    color="#d4dcf0",
    note="power sign",
)
bar(331.7, 30.9, 331.7, 33.9, 0.7, "PWR+P0", level=3.45, color="#d4dcf0", note="power sign")
P.brand([379.4, 166.7, 430.8, 176.2], "G+TOP", "maker logo on the deck", level=LV)
P.brand([386.0, 185.8, 420.0, 201.2], "G+TOP", "model sign on the deck", level=LV)
P.brand([75, 158, 296, 228], "G+A2", "maker logo and web address on the slip mat; it turns with the mat", level=21.5)
for f, r in (
    ("front", [150.0, 18.0, 297.0, 46.0]),
    ("rear", [150.0, 18.0, 297.0, 46.0]),
    ("left", [111.0, 17.5, 259.0, 46.0]),
    ("right", [111.0, 17.5, 259.0, 46.0]),
):
    P.brand(r, "B+R+L", "raised maker logo in the arch, grey on grey", face=f)

# ---- pictures and cameras ------------------------------------------------------------------------------------------------------------
NOTE = "solved on hand marks whose places come from nine pictures solved together"
for key, file in (
    ("A1", "cam-a1"),
    ("A2", "cam-a2"),
    ("A3", "cam-a3"),
    ("HERO", "cam-hero"),
    ("G", "cam-g"),
    ("R", "cam-r"),
    ("B", "cam-b"),
):
    if os.path.exists(f"{P.raw}/work/{file}.json"):
        P.camera_file(key, f"work/{file}.json", key + " picture", NOTE)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("G", "work/flat.json", "shop photo from far away, laid flat on the measured layout")

# ---- spare parts -----------------------------------------------------------------------------------------------------------------------
SP = "https://instrumentalparts.com/numark-spare-parts/all-numark-units-spare-parts/numark-ttx-usb-ttxusb-spare-parts/"
for parts, no, key, note in (
    (["counterweight", "pressure_ring"], "counterweight with black scale ring", "SPW", "weight with its scale 0.5 to 2.5"),
    ("foot", "rubber foot", "SPF", "loose foot with its stud"),
    ("arm_lifter", "lifter arm assembly", "SPL", "lifter from the side"),
    ("arm_clamp", "PT320360201", "SPC", "curved clip"),
    (["arm_rest", "rest_post"], "PT320360101", "SPR", "rest with its foot"),
    ("fader_cap", "PT0610606", "SPK", "cap over a ruler"),
    ("shell_weight", "MT320030201", "SPH", "plate weight 2.5 g"),
    ("slip_mat", "slip mat", "SPMAT", "loose mat"),
):
    P.spare(parts, no, P.src[key]["url"], SP, note)

P.gaps = [
    "No straight picture of the front could be found (looked on numark.com, gear4music.com, audiofanzine.com, marktplaats.nl, djworx.com, instrumentalparts.com and the shops in images.json): the front arch is taken from the rear one and checked only in the angled pictures A1 and A2.",
    "Places that turned the tools away and would have helped: zzounds.com, bhphotovideo.com, sweetwater.com, musiciansfriend.com, guitarcenter.com, equipboard.com, ricardo.ch (bot check or 403).",
    "The guide prints 370 (W) x 460 (D): the two are the wrong way round, and the pictures from above, below and behind agree on 446.6 for the long side, not 460. With the depth at 370 the foot measures 77.5 against 77.0 on its sister unit and the power inlet 30.4 against the standard 30.7.",
    "Pictures of the left, right, rear and top come from one shop unit, those of the bottom and of the inside under the platter from one owner; the depth of the socket recess and of the hand hollows is good to 4 to 7 mm only.",
    "Estimates because no picture shows them: underside of the platter, heights of motor and hub, diameter of the two time wheels (only the edge shows), plug-in target lamp, dust cover, screws deep in their wells.",
    "The unit in the shop photos has the straight tube, VARIABLE TORQUE as print and no additional weight on the deck; the maker pictures show the S-shaped tube and ULTRA HIGH TORQUE. The packet follows the shop unit and adds the weight.",
    "The printing on the socket panel below is described with each piece and not drawn: the packet has no printed face for the underside.",
    "The picture from below has only four marks that other pictures know too (the feet), so it has no camera of its own in the packet; it was laid flat on the four feet, 0.1 to 0.2 mm off at each.",
    "Nothing inside the case is described: no service manual is on line.",
]
P.brief = dict(
    summary="Heavy direct drive turntable in a rubber case: black grained upper shell, grey base with an arch on every side, dark grey steel deck plate with a half-round left end, silver platter with 90 grooves, round blue display, straight silver arm on a slotted height ring. All sockets lie in a recess in the underside.",
    start_from="The NTX1000 packet: the same kind of grooved platter, foot and studio places of the arm. Every size here is this unit's own.",
    new_shapes=[
        "Case outline: straight at the right, cut off obliquely at the two left corners, the left end falls outward.",
        "Base with four arches, each a raised 6 mm edge round a field that leans in; angle-shaped blocks at the corners.",
        "Stadium-shaped START/STOP keys at 45 degrees in soft hollows, with the edge of a flat wheel in a slit beside each.",
        "Round display in a silver frame with two lobes that carry a small button.",
        "Tempo fader: tall oval cap on a raised strip with round ends.",
        "Arm: half-cone cheeks, block with a peaked top, knurled collar, conical weight with long grooves.",
        "Socket panel that looks down, printed the right way up for someone who looks from below with the rear edge up.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above; it has no strobe dots.",
    "START/STOP: either key; the wheel beside each sets how fast the platter starts and stops.",
    "Hold 33 and 45 together for 78 rpm.",
    "PITCH steps through 8, 10, 20 and 50 per cent.",
    "Turning the height ring lifts the whole arm by up to 6 mm.",
    "Display and power ring glow blue.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
