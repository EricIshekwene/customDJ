"""Reloop Spin packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

Numbers: pub = stated by the maker, drw = read off the maker's true-to-scale line drawings in the user guide (p. 9), photo = measured on a
picture whose camera was solved on that drawing. Where the drawing and the real unit differ, the real unit is used and the note says so.
x = from the left edge, y = from the rear edge toward the player, z = above the desk, all mm."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "reloop-spin"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- sources -------------------------------------------------------------------------------------------------------------
M = "manual/RDJPSPIN_User_Guide.pdf"
for k, n, t in (
    ("M9", 9, "true-to-scale line drawings: top, bottom, left end, right end"),
    ("M10", 10, "fitting and removing the lid"),
    ("M11", 11, "crossfader change"),
    ("M12", 12, "stylus change"),
    ("M13", 13, "specifications"),
):
    P.source(k, M, page=n, title=f"User guide, p.{n}: {t}", tag="drw" if n == 9 else None, tol=0.15 if n == 9 else None)
for k, f, t in (
    ("TP", "reloop_239980_Reloop_TP.jpg", "Maker picture, straight from above"),
    ("AB1", "reloop_239980_Reloop_AB1.jpg", "Maker picture, lid closed"),
    ("AB2", "reloop_239980_Reloop_AB2.jpg", "Maker picture, front, high, lid off"),
    ("AB3", "reloop_239980_Reloop_AB3.jpg", "Maker picture, front right, lid off"),
    ("AB4", "reloop_239980_Reloop_AB4.jpg", "Maker picture"),
    ("AB5", "reloop_239980_Reloop_AB5.jpg", "Maker picture, right end at an angle"),
    ("AB6", "reloop_239980_Reloop_AB6.jpg", "Maker picture"),
    ("AB7", "reloop_239980_Reloop_AB7.jpg", "Maker picture"),
    ("AB8", "reloop_239980_Reloop_AB8.jpg", "Maker picture"),
    ("AB9", "reloop_239980_Reloop_AB9.jpg", "Maker picture, lid open, record on the platter"),
    ("BA", "reloop_239980_Reloop_BA.jpg", "Maker picture, right end with sockets"),
    ("FR", "reloop_239980_Reloop_FR.jpg", "Maker picture, left end with speaker"),
    ("PP", "reloop_239980_Reloop_PP.jpg", "Maker picture, front, high"),
    ("CART", "reloop_241955_Reloop_PP.jpg", "Maker picture of the spare cartridge"),
    ("B01", "bonedo_01_Reloop_SPiN.jpg", "Real photo, magazine review"),
    ("B04", "bonedo_04_Reloop_SPiN.jpg", "Real photo, magazine review"),
    ("B05", "bonedo_05_Reloop_SPiN.jpg", "Real photo, whole unit with record, arm parked"),
    ("B06", "bonedo_06_Reloop_SPiN.jpg", "Real photo, supplied items: lid from inside, record, guide, cable"),
    ("B07", "bonedo_07_Reloop_SPiN.jpg", "Real close-up, buttons and knobs, unlit"),
    ("B08", "bonedo_08_Reloop_SPiN.jpg", "Real photo, bare platter without slip mat, hub, parked head"),
    ("B10", "bonedo_10_Reloop_SPiN.jpg", "Real photo, left end, low"),
    ("B11", "bonedo_11_Reloop_SPiN.jpg", "Real photo, left end with the speaker"),
    ("B12", "bonedo_12_Reloop_SPiN.jpg", "Real photo, right end with the sockets"),
    ("B17", "bonedo_17_Reloop_SPiN.jpg", "Real photo, twelve-inch record on the unit, from above"),
    ("B18", "bonedo_18_Reloop_SPiN.jpg", "Real photo, control field lit, straight from above, with the end of the head pocket"),
    ("B20", "bonedo_20_Reloop_SPiN.jpg", "Real photo, crossfader being unscrewed, front left corner"),
    ("B23", "bonedo_23_Reloop_SPiN.jpg", "Real photo, underside at an angle"),
    ("B24", "bonedo_24_Reloop_SPiN.jpg", "Real photo, underside with open battery room"),
    ("B25", "bonedo_25_Reloop_SPiN.jpg", "Real photo, magazine review"),
    ("B26", "bonedo_26_Reloop_SPiN.jpg", "Real close-up, crossfader with its plate taken out"),
    ("LM", "long-mcquade_md_51_97c22e009d1f92d66f6ebf32306edf17_IMG_3448.webp", "Real photo, lid closed, front, high"),
    ("AFTOP", "audiofanzine_reloop-spin-5988245.jpg", "Real photo, whole unit from above"),
    ("AFR", "audiofanzine_reloop-spin-5988247.jpg", "Real photo, right end and tail of the arm"),
    ("AFLID", "audiofanzine_reloop-spin-5988244.jpg", "Real photo, closed unit beside its box"),
    ("AFREC", "audiofanzine_reloop-spin-5988246.jpg", "Real photo, supplied seven-inch record"),
    ("DT1", "djtechtools_reloop_spin_main_1.jpg", "Picture at a magazine"),
    ("DT2", "djtechtools_reloop_spin_main_2.jpg", "Picture at a magazine"),
    ("BACK", "reloop_detail_back.jpg", "Maker picture, right end, dark ground"),
    ("FRONT", "reloop_detail_front.jpg", "Maker picture, left end, dark ground"),
):
    P.source(k, "photo/" + f if os.path.exists(f"{P.raw}/photo/{f}") else f, title=t)

# ---- numbers with their source ---------------------------------------------------------------------------------------------
m = lambda v, how=None, tol=0.15: drw(v, "M9", how, tol)
ph = lambda v, src, how=None, tol=0.5: photo(v, src, how, tol)

# ---- small shapes ------------------------------------------------------------------------------------------------------------
R3 = lambda L: [[round(float(a), 3) for a in q] for q in L]
S, C_ = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))


def arc(cx, cy, r, a0, a1, n=8):
    return [[cx + r * C_(a0 + (a1 - a0) * k / n), cy + r * S(a0 + (a1 - a0) * k / n)] for k in range(n + 1)]


def rr(w, d, r, cx=0.0, cy=0.0, n=8):
    a, b = w / 2 - r, d / 2 - r
    return R3(
        arc(cx + a, cy + b, r, 0, 90, n)
        + arc(cx - a, cy + b, r, 90, 180, n)
        + arc(cx - a, cy - b, r, 180, 270, n)
        + arc(cx + a, cy - b, r, 270, 360, n)
    )


disc = lambda dia, cx=0.0, cy=0.0, n=40: R3(arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1))
move = lambda L, dx, dy: R3([[a + dx, b + dy] for a, b in L])
arch = lambda w, h: R3([[-w / 2, 0], [w / 2, 0]] + arc(0, h - w / 2, w / 2, 0, 180, 14))
sol = lambda L, c, src, tol=0.3, **k: dict(kind="solids", solids=L, c=c, src=src, tol=tol, **k)
cut = lambda **k: dict(cut=True, **k)
W0, D0 = 370.0, 259.66
CX, CY = W0 / 2, D0 / 2
A = lambda x, y, z=0.0: [round(x - CX, 3), round(y - CY, 3), round(z, 3)]


def strips(M_, E_, zb):
    """the flat strips between the middle outline M_ and the end outline E_ (both lists of (x, y, z), same length): one cut per strip and side"""
    out, (ox, oy, oz) = [], (CX, CY, 40.0)
    for i in range(len(M_) - 1):
        q = [M_[i], M_[i + 1], E_[i + 1], E_[i]]
        d1, d2 = [q[2][k] - q[0][k] for k in range(3)], [
            q[3][k] - q[1][k] for k in range(3)
        ]  # normal of a quad = its two diagonals crossed
        n = [d1[1] * d2[2] - d1[2] * d2[1], d1[2] * d2[0] - d1[0] * d2[2], d1[0] * d2[1] - d1[1] * d2[0]]
        s = math.sqrt(sum(v * v for v in n))
        if s < 1e-6:
            continue
        n = [v / s for v in n]
        c = [sum(p[k] for p in q) / 4 for k in range(3)]
        if sum(n[k] * (c[k] - (ox, oy, oz)[k]) for k in range(3)) < 0:
            n = [-v for v in n]
        for side in (0, 1):
            nn, cc = (n, c) if side == 0 else ([-n[0], n[1], n[2]], [W0 - c[0], c[1], c[2]])
            out.append(cut(box=[420, 420, 60], axis=[round(v, 5) for v in nn], at=A(cc[0], cc[1], cc[2] - zb)))
    return out


# ---- body ---------------------------------------------------------------------------------------------------------------------
W, D = pub(370, "M13"), m(259.66, "depth of the top view when its width is 370; published 260")
H, FOOT = m(58.44, "top face above the desk, both end views", 0.15), m(3.30, "flat underside above the desk", 0.2)
FEET = [("rl", 25.35, 25.0), ("rr", 344.65, 25.0), ("fl", 25.35, 184.6), ("fr", 344.65, 184.6)]
P.identity = dict(
    brand="Reloop",
    model="Spin",
    maker="Reloop (Global Distribution)",
    category="turntable",
    decks=1,
    mixer_channels=0,
    naming='Show as "in the style of a portable scratch turntable"; never as the maker\'s product.',
    colours=["light grey deck on a black lower case, black lid"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=m(1.0, "the four corners are straight 45 degree cuts of 9.7 mm, not round", 1),
    published=dict(width_mm=W, depth_mm=pub(260, "M13"), height_mm=pub(95, "M13", "with the lid on"), weight_kg=pub(1.98, "M13")),
    measured=dict(
        corner_cut_mm=m(9.72, "45 degree corner"),
        seam_z_mm=m(45.75, "dark groove between the two halves, 1.2 high"),
        highest_point_open_mm=m(84.47, "disc on the arm housing", 0.2),
        height_with_lid_mm=ph(95.1, "AB1+LM", "lid fitted on two pictures and held to the published 95; a free fit gives 99", 4),
    ),
    feet=dict(
        count=4,
        dia_mm=9.4,
        centres_mm=[dict(x=a, y=b) for _, a, b in FEET],
        shape="low round rubber foot; places from the real unit, the drawing shows them elsewhere",
    ),
    engine=dict(
        body_color="#2b2c2e",
        face_color="#a6aaad",
        top_color="#a9adb0",
        legend_color="#1a1a1b",
        legend_dim_color="#3a3b3d",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="upper half of the case",
        material="ABS (est)",
        finish="light grey, satin, very fine grain; real photos look lighter (about #d9dad8) than the maker pictures",
        color="#a9adb0",
        src="AFTOP+TP",
    ),
    dict(part="lower half", material="ABS (est)", finish="anthracite, matt fine grain", color="#2b2c2e", src="B12+B11"),
    dict(part="lid", material="ABS (est)", finish="black, satin", color="#101114", src="LM+AB1"),
    dict(part="slip mat", material="felt", finish="black with a thin grey ring", color="#17181a", src="TP+AFTOP"),
    dict(part="plates of the crossfader", material="plastic (est)", finish="black, fine texture", color="#121314", src="TP+B26"),
]
P.specs = dict(
    drive="belt drive",
    speeds="33 1/3, 45, 78 rpm",
    pitch_range_pct="+-20 (+10 / -25 at 78 rpm)",
    power="2 x 18650 cells (not supplied) or 5 V / 2 A by micro USB",
    speaker="3 W, built in, at the left end",
    bluetooth="receiver, for playing along",
    usb="USB-A socket for a stick: play and record",
    outputs="RCA line out, 6.35 mm and 3.5 mm headphones",
    input="3.5 mm stereo at the left end",
    crossfader="replaceable mini fader on the front left plate",
    supplied="lid, seven-inch scratch record, slip mat, USB cable",
    weight_kg=1.98,
)
P.io = [
    dict(panel="right", what="USB micro-B, power 5 V / 2 A", count=1),
    dict(panel="right", what="power button", count=1),
    dict(panel="right", what="line out RCA, red and white", count=2),
    dict(panel="right", what="headphones 6.35 mm", count=1),
    dict(panel="right", what="headphones 3.5 mm", count=1),
    dict(panel="right", what="USB type A", count=1),
    dict(panel="right", what="lock slot", count=1),
    dict(panel="left", what="stereo input 3.5 mm", count=1),
]
P.check("depth of the top view, scaled by the published width", 259.66, 260, "M13", 0.5)
P.check("hole of the 6.35 mm headphone socket, right end view", 6.39, 6.35, "M9", 1.0)
P.check("hole of the 3.5 mm headphone socket, right end view", 3.59, 3.5, "M9", 3.0)
P.check("width of the USB type A socket (12.5 to 13.3 mm in the standard)", 13.18, 13.1, "M9", 2.0)
P.check("height with the lid: fit on two pictures, not held to the published value", 99, 95, "M13", 5.0)

# ---- case --------------------------------------------------------------------------------------------------------------------
zb = lambda z: round(z - 3.30, 3)
REAR = [
    (0, 45.75),
    (0.8, 33.3),
    (2.0, 25.6),
    (3.5, 18.5),
    (5.87, 10.23),
    (6.85, 8.09),
    (8.3, 6.24),
    (10.15, 4.78),
    (12.29, 3.79),
    (15.38, 3.3),
]
BELLY = [
    (194.43, 3.3),
    (202.0, 3.66),
    (210.4, 4.87),
    (218.52, 6.94),
    (227.0, 9.92),
    (235.3, 13.62),
    (243.22, 18.19),
    (247.9, 21.83),
    (251.9, 26.1),
    (254.9, 30.6),
    (257.3, 35.5),
    (258.8, 40.2),
    (259.66, 45.75),
]
xm = lambda z: 9.6 + 3.05 * (45.75 - z) / 42.45  # where the middle outline ends: 9.6 at the seam, 12.65 at the bottom
xe = lambda z: 2.94 * (45.75 - z) / 33.55  # the end wall leans in: 0 at the seam, 2.94 at z 12.2
MID = [
    (9.75, 0, 45.75),
    (12.64, 5.87, 10.23),
    (12.64, 15.38, 3.3),
    (12.65, 194.43, 3.3),
    (12.2, 218.52, 6.94),
    (11.32, 243.22, 18.19),
    (10.6, 254.5, 30.0),
    (9.53, 259.69, 45.75),
]
END = [
    (0, 9.72, 45.75),
    (2.93, 15.15, 12.36),
    (2.94, 15.38, 12.2),
    (2.94, 197.1, 12.7),
    (2.67, 215.5, 15.9),
    (1.79, 237.54, 25.9),
    (1.0, 244.1, 32.0),
    (0, 249.9, 45.75),
]
WELLS = [
    (40.16, 69.9),
    (40.16, 181.78),
    (108.09, 49.92),
    (108.09, 234.72),
    (180.01, 41.93),
    (185.0, 204.75),
    (261.92, 234.72),
    (288.89, 91.38),
    (329.84, 24.95),
    (329.84, 137.82),
    (329.84, 209.75),
]
octo = lambda i=0.0, c=9.72: R3(
    [
        [-CX + c + i * 0.41, -CY + i],
        [CX - c - i * 0.41, -CY + i],
        [CX - i, -CY + c + i * 0.41],
        [CX - i, CY - c - i * 0.41],
        [CX - c - i * 0.41, CY - i],
        [-CX + c + i * 0.41, CY - i],
        [-CX + i, CY - c - i * 0.41],
        [-CX + i, -CY + c + i * 0.41],
    ]
)
HOLE = (185.0, 237.195, 103.9, 28.97)  # hand opening
DOOR = (232.2, 40.55, 83.9, 72.93)
P.part(
    "case_bottom",
    "Case, lower half",
    "chassis",
    dict(w=W, d=D, h=m(42.45, "from 3.30 to the seam at 45.75")),
    dims=dict(
        corner_cut=m(9.72),
        wall_lean=m(2.94, "the end walls stand 2.94 further in at z 12.2"),
        bottom_bevel_w=m(9.71, "strip between the end wall and the underside"),
        bottom_bevel_h=m(8.9),
        flat_y0=m(15.38),
        flat_y1=m(194.43, "from here the underside curves up to the front edge"),
        rear_round_r=m(9.6, None, 0.5),
        seam_h=m(1.2),
        seam_depth=est(1.2, "dark line only", 0.6),
        speaker_recess_y0=m(83.0),
        speaker_recess_y1=m(169.7),
        speaker_recess_depth=m(12.55),
        socket_recess_y0=m(45.55),
        socket_recess_y1=m(197.1),
        socket_panel_z0=m(11.49, "edge at the foot of the panel; the recess itself runs on down through the underside"),
        socket_recess_z1=m(31.87),
        socket_recess_depth=m(12.5),
        hand_opening_w=m(103.9),
        hand_opening_d=m(28.97),
        hand_opening_r=m(14.49),
        hand_opening_bottom_d=m(32.96, "it widens to y 222.35-255.31 at the underside"),
        screw_well_dia=m(7.33),
        screw_well_depth=est(25, "heads lie deep in the wells", 8),
        foot_well_dia=est(13.0, "just wider than the foot", 0.7),
        wall=est(2.5, "usual wall of a moulded case", 0.7),
    ),
    profile=sol(
        [
            dict(
                side=R3([[y - CY, zb(z)] for y, z in REAR + BELLY]),
                w=370.0,
                within=dict(
                    pts=R3([[-CX, 42.45], [-CX + 2.94, 8.9], [-CX + 3.7, -0.2], [CX - 3.7, -0.2], [CX - 2.94, 8.9], [CX, 42.45]]),
                    d=262,
                ),
            )
        ]
        + strips(MID, END, 3.30)
        + [
            cut(
                xy=R3([[-CX - 2, 82.3 - CY], [-CX + 12.55, 89.6 - CY], [-CX + 12.55, 163.1 - CY], [-CX - 2, 170.4 - CY]]),
                h=43.4,
                at=[0, 0, -0.5],
            ),
            cut(
                xy=R3([[CX - 12.5, 45.55 - CY], [CX + 2, 45.55 - CY], [CX + 2, 197.1 - CY], [CX - 12.5, 197.1 - CY]]),
                h=round(zb(31.87) + 0.5, 2),
                at=[0, 0, -0.5],
            ),
            cut(box=[4.0, 151.5, 20.36], at=A(357.5, 121.3, zb(11.5))),
            cut(box=[4.4, 74.5, 42.2], at=A(12.55, 126.3, zb(3.5))),
            cut(xy=rr(HOLE[2], HOLE[3], 14.48), h=60, at=A(HOLE[0], HOLE[1], -6)),
            cut(box=[DOOR[2] + 0.6, 74.0, 2.6], r=1.0, at=A(DOOR[0], 41.0, -0.6)),
        ]
        + [cut(cyl=[7.33, 25.5], at=A(x, y, -0.5)) for x, y in WELLS]
        + [cut(cyl=[13.0, 1.5], at=A(x, y, -0.5)) for _, x, y in FEET]
        + [
            dict(
                xy=octo(1.2),
                holes=[rr(HOLE[2] + 0.1, HOLE[3] + 0.1, 14.5, HOLE[0] - CX, HOLE[1] - CY)],
                h=1.25,
                at=[0, 0, 42.42],
                colour="#0a0a0b",
            )
        ],
        "drw",
        "M9",
        0.3,
        base="3.30 above the desk; the point is the middle of the case",
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#2b2c2e",
    finish="anthracite, matt, fine grain",
    detail=[
        "Boat-shaped: the front rises in one long curve from the underside to the seam; the rear wall is almost upright with a small round at the bottom.",
        "The corners are cut at 45 degrees; the cut runs on round the bottom as a flat strip about 10 mm wide.",
        "Left end: a wide recess, open at the bottom, with the speaker panel 12.5 mm inside. Right end: a long recess, also open at the bottom, with all sockets; a fine edge at z 11.5 runs along the foot of the socket panel.",
        "The hand opening goes straight through behind the front edge.",
        "The maker's name is moulded in the rear wall and in the underside: leave both blank.",
    ],
    refs=[
        ("M9", "outline from below and from both ends"),
        ("B11", "left end with recess"),
        ("B12", "right end with recess"),
        ("B23", "underside"),
        ("B24", "underside and rear wall"),
        ("BA", "right end, maker picture"),
        ("FR", "left end, maker picture"),
    ],
    build=[
        "Pull the end outline (rear wall, underside, front curve) over 370 mm and let both ends lean in by 2.9 mm.",
        "Cut the 10 mm strip along the corner and the bottom edge of both ends.",
        "Cut the speaker recess, the socket recess, the hand opening, eleven screw wells and the shallow bed of the battery door.",
        "Leave a dark groove 1.2 mm high to the upper half.",
    ],
    unknown=["wall thickness and ribs inside", "rear wall: no straight picture; its profile comes from the end drawings"],
)
zt = lambda z: round(z - 46.95, 3)
T = zt(58.44)
RIM = [(-0.02, 46.95), (0.0, 48.77), (0.09, 50.58), (0.28, 52.4), (0.85, 55.62), (1.24, 57.21), (1.56, 58.44)]


def ramp(y0, y1, xl0, xl1, xr=296.7, deep=1.25):
    """a sunk field whose floor rises from its rear edge to its front edge"""
    L = math.hypot(y1 - y0, deep)
    c, s = (y1 - y0) / L, deep / L
    return cut(
        pts=R3([[xl0 - CX, 0], [xr - CX, 0], [xr - CX, L], [xl1 - CX, L]]),
        d=10,
        axis=[0, round(c, 5), round(s, 5)],
        at=[0, round(y0 - CY - 5 * s, 3), round(T - deep + 5 * c, 3)],
    )


FIELDS = [
    (37.41, 60.4, 54.38, 41.11),
    (60.4, 83.36, 41.11, 27.86),
    (169.27, 192.23, 27.86, 41.11),
    (192.23, 215.22, 41.11, 54.38),
]


def plank(dx=0.0, g=0.0):
    """outline of the crossfader plate (g mm wider), from the drawing"""
    L = [
        (3.72, 171.41),
        (4.68, 167.14),
        (6.54, 164.97),
        (10.62, 163.37),
        (12.52, 163.47),
        (13.73, 163.8),
        (15.42, 164.66),
        (21.59, 168.88),
        (58.55, 232.89),
        (59.12, 240.35),
        (58.16, 244.62),
        (56.30, 246.79),
        (52.22, 248.38),
        (50.32, 248.29),
        (49.11, 247.96),
        (47.42, 247.10),
        (41.25, 242.88),
        (4.29, 178.87),
    ]
    out = []
    for x, y in L:
        d = math.hypot(x - 31.42, y - 205.88)
        u = (x - 31.42) * 0.866 - (y - 205.88) * 0.5
        v = (x - 31.42) * 0.5 + (y - 205.88) * 0.866
        u += g * (1 if u > 0 else -1)
        v += g * (1 if v > 0 else -1) * (abs(v) > 35)
        out.append([31.42 + u * 0.866 + v * 0.5, 205.88 - u * 0.5 + v * 0.866])
    return R3(out)


FADER = lambda g=0.0: move(plank(g=g), -31.42, -205.88)
BLANK = lambda g=0.0: R3([[a, -b] for a, b in FADER(g)][::-1])
BX, BY = 31.31, 47.78
P.part(
    "case_top",
    "Case, upper half",
    "chassis",
    dict(w=W, d=D, h=m(11.49, "from 46.95 to 58.44")),
    dims=dict(
        corner_cut=m(9.74),
        edge_lean=m(1.56, "the side curves in by this much toward the top"),
        platter_hole_dia=ph(186.6, "TP+AB2", "edge of the round opening", 0.4),
        platter_well_floor_z=est(52.0, "hidden under the platter", 4),
        hinge_slot_w=m(14.72),
        hinge_slot_y0=m(0.27),
        hinge_slot_y1=m(9.94),
        hinge_slot_floor_z=est(50.0, "black in every picture", 3),
        latch_bay_w=m(36.96),
        latch_bay_y=m(253.07),
        latch_bay_floor_z=ph(48.3, "AB2", None, 0.6),
        field_depth=ph(1.25, "AB9+B18", "step at the rear edge of each field; the floor rises to nothing at its front edge", 0.4),
        head_pocket_l=m(41.4),
        head_pocket_w=m(15.7),
        head_pocket_floor_z=ph(44.0, "B18+AB2", "seen at an angle", 2),
        hand_opening_w=m(103.9),
        hand_opening_d=m(28.97),
        adapter_seat_dia=m(39.7),
        groove_outer_x0=m(301.87),
        groove_outer_x1=m(359.81),
        groove_outer_y0=m(37.41),
        groove_outer_y1=m(249.68),
        groove_w=m(2.0),
        groove_depth=est(0.5, "thin shadow only", 0.3),
        knob_recess_dia=m(15.48),
        rec_recess_dia=m(13.0),
        play_recess_dia=m(14.98),
        recess_depth=est(1.0, "soft shadow round each knob", 0.5),
    ),
    profile=sol(
        [
            dict(
                side=R3([[y - CY, zt(z)] for y, z in RIM] + [[CY - y, zt(z)] for y, z in RIM[::-1]]),
                w=370.0,
                within=dict(pts=R3([[-CX + y, zt(z)] for y, z in RIM] + [[CX - y, zt(z)] for y, z in RIM[::-1]]), d=262),
            )
        ]
        + [
            cut(
                xy=R3(
                    [
                        [sx * (CX + 5), sy * (CY - 9.74 - 5 + 5)],
                        [sx * (CX + 5), sy * (CY + 5)],
                        [sx * (CX - 9.74), sy * (CY + 5)],
                        [sx * (CX - 9.74), sy * CY],
                        [sx * CX, sy * (CY - 9.74)],
                    ]
                ),
                h=30,
                at=[0, 0, -5],
            )
            for sx in (-1, 1)
            for sy in (-1, 1)
        ]
        + [ramp(*f) for f in FIELDS]
        + [
            cut(cyl=[186.6, 20], at=A(175.01, 124.82, zt(52.0))),
            cut(xy=rr(HOLE[2], HOLE[3], 14.48), h=40, at=A(HOLE[0], HOLE[1], -10)),
            cut(cyl=[39.9, 20], at=A(272.41, 40.41, zt(54.2))),
            cut(box=[41.4, 15.7, 20], r=2, at=A(247.3, 202.2, -0.2), turn=-30),
            cut(xy=FADER(0.2), h=9, at=A(31.42, 205.88, zt(55.0))),
            cut(xy=BLANK(0.2), h=9, at=A(BX, BY, zt(56.7))),
        ]
        + [cut(box=[14.72, 9.67 + 2, 20], at=A(x, 9.94 - 11.67 / 2, zt(50.0))) for x in (85.24, 285.02)]
        + [cut(box=[36.96, 12, 20], at=A(x, 253.07 + 6, zt(48.3))) for x in (68.13, 301.87)]
        + [
            cut(box=q, at=A(*a, T - 0.5))
            for q, a in (
                ([57.94, 2.0, 2], (330.84, 38.41)),
                ([57.94, 2.0, 2], (330.84, 248.68)),
                ([2.0, 212.27, 2], (302.87, 143.545)),
                ([2.0, 212.27, 2], (358.81, 143.545)),
            )
        ]
        + [cut(cyl=[15.48, 5], at=A(345.33, y, T - 1.0)) for y in (152.79, 180.76, 208.72, 236.69)]
        + [cut(cyl=[d, 5], at=A(314.86, y, T - 1.0)) for d, y in ((13.0, 180.76), (13.0, 208.72), (14.98, 236.69))]
        + [
            cut(box=[12.99, 6.99, 5], at=A(345.325, 126.815, T - 3.0)),
            cut(box=[5.24, 2.3, 5], at=A(314.86, 152.79, T - 2.0)),
            cut(box=[0.25, 83, 2], at=A(87.2, 51.4, T - 0.3)),
            cut(box=[0.25, 31.5, 2], at=A(179.9, 15.75, T - 0.3)),
        ],
        "drw",
        "M9",
        0.3,
        base="46.95 above the desk; the point is the middle of the case",
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#a9adb0",
    finish="light grey, satin, very fine grain; printing black",
    detail=[
        "A flat grey deck with 45 degree corners; its side curves in by 1.6 mm toward the top.",
        "Four long sunk fields across the deck, two behind and two before the platter: each has a sharp step at its rear edge and fades out toward the front; their left ends follow the slanted plates.",
        "A fine sunk frame 2 mm wide surrounds the control field on the right.",
        "Front: two latch bays, open to the front. Rear: two slots for the hinge hooks of the lid.",
        "A slanted pocket under the parked head holds a clear plastic clip.",
        "Two hairline joints run from the rear edge toward the platter.",
    ],
    refs=[
        ("M9", "every outline from above"),
        ("TP", "straight from above"),
        ("AB2", "front edge with latch bays"),
        ("AB9", "fields and rear slots"),
        ("AFTOP", "real unit from above"),
        ("B18", "fields and end of the pocket, real unit"),
    ],
    build=[
        "Slab with 45 degree corners and the curved edge.",
        "Cut the four ramps, then all openings.",
        "Print the words from assembly prints.",
    ],
    unknown=["depth of the platter well", "inside"],
)
P.part(
    "catch_ledge",
    "Catch for a latch of the lid",
    "other",
    dict(w=ph(24.8, "AB2", None, 0.6), d=ph(4.7, "AB2", None, 0.6), h=ph(9.7, "AB2", "from 48.3 to 58.0", 0.6)),
    dims=dict(ledge_t=ph(1.4, "AB2", None, 0.5), block_w=ph(12.7, "AB2", None, 0.8)),
    profile=sol(
        [
            dict(box=[24.8, 3.3, 1.4], at=[0, 0, 8.3]),
            dict(box=[24.8, 1.6, 9.7], at=[0, -2.3, 0]),
            dict(box=[12.7, 3.6, 8.4], at=[6.05, 0.2, 0]),
        ],
        "photo",
        "AB2",
        0.6,
        base="48.3 above the desk; the point is y 256.1",
    ),
    look=dict(type="hinge", style="catch"),
    material="ABS (est)",
    colour="#a9adb0",
    finish="as the deck",
    detail=[
        "A thin ledge across the inner two thirds of the bay; the slider of the lid grips under it. A block below its inner half stiffens it."
    ],
    refs=[("AB2", "both bays from the front"), ("AB3", "the same from the right"), ("M9", "bay from above")],
    build=["Ledge, thin back wall and one block; mirror it for the right bay."],
)

# ---- slanted plates and crossfader ----------------------------------------------------------------------------------------------
seat = lambda x, y, d=6.0: [cut(cyl=[d, 3], at=[x, y, 0.7])]
FS = [(10.44, 169.55), (15.19, 177.77), (47.65, 234.0), (52.40, 242.21)]
P.part(
    "fader_plate",
    "Crossfader plate",
    "panel",
    dict(w=m(55.4), d=m(85.0), h=est(1.5, "level with the deck in the end view", 0.5)),
    dims=dict(
        plate_w=m(20.0, "across"),
        plate_l=m(98.0, "along"),
        slant_deg=m(30.0, "against the depth of the unit", 0.3),
        slot_w=m(3.4),
        slot_l=m(56.0, "front end from the drawing, rear end the same distance from the middle", 1.5),
        screw_seat_dia=m(6.0),
    ),
    profile=sol(
        [dict(xy=FADER(), h=1.5), cut(box=[3.4, 56.0, 9], r=0.4, turn=-30, at=[0, 0, -3])]
        + [q for x, y in FS for q in seat(x - 31.42, y - 205.88)],
        "drw",
        "M9",
        0.2,
        base="56.94 above the desk; the point is the middle of the plate",
    ),
    look=dict(type="plate"),
    material="plastic (est)",
    colour="#121314",
    finish="black, fine matt texture",
    detail=[
        "A slim plank with cut and rounded ends, let into the deck, turned by 30 degrees.",
        "Two screws at each end; take them out to change the fader or to swap it with the blank plate at the rear.",
    ],
    refs=[("M9", "outline, slot, screws"), ("TP", "straight from above"), ("B26", "taken out"), ("M11", "changing the fader")],
    build=["Flat plate from the outline.", "Cut the slot and four round seats."],
)
P.part(
    "fader_bed",
    "Dark bed below the fader slot",
    "other",
    dict(
        w=est(8.0, "only darkness is visible", 3),
        d=est(60.0, "only darkness is visible", 5),
        h=est(0.4, "only darkness is visible", 0.3),
    ),
    look=dict(type="bezel"),
    material="fader body",
    colour="#050506",
    finish="black",
    refs=[("TP", "dark slot"), ("B26", "mini fader on a green board below the plate")],
    build=["Black floor under the slot."],
    unknown=["depth"],
)
P.part(
    "fader_board",
    "Mini crossfader on its board",
    "other",
    dict(
        w=ph(18.0, "B26", "beside the 20 mm plate", 3),
        d=ph(74.0, "B26", "beside the 98 mm plate", 6),
        h=est(9.0, "side view at an angle", 3),
    ),
    profile=sol(
        [
            dict(box=[18, 74, 1.6], at=[0, 0, 0], colour="#1f6b3a"),
            dict(box=[9, 60, 6.5], at=[0, 0, 1.6], colour="#b9babb", metal=True),
            dict(box=[8, 6, 5], at=[4, -32, 1.6], colour="#c8302a"),
        ],
        "photo",
        "B26",
        4,
    ),
    look=dict(type="other"),
    material="printed board, metal fader",
    colour="#1f6b3a",
    finish="green board, metal housing, red plug",
    detail=["Hidden below the plate; it comes out together with the plate on two screws."],
    refs=[("B26", "fader with plate, board and red plug"), ("M11", "drawing of the change")],
    build=["Leave it out unless the unit is shown opened."],
    unknown=["exact sizes"],
)
P.part(
    "fader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=m(21.5, "across the slot"),
            d=m(8.5, "along the slot, at its foot"),
            h=ph(15.2, "AB2+FR", "top at 75.2; the drawing has 76.0, two photos 72 to 74.4", 0.8),
        )
    ),
    dims=dict(top_w=m(20.5), top_d=m(5.0), line_mm=ph(0.9, "TP", "white line", 0.2)),
    profile=sol(
        [
            dict(
                side=[
                    [-4.25, 0],
                    [4.25, 0],
                    [4.25, 1.2],
                    [2.7, 3.4],
                    [2.5, 14.4],
                    [1.9, 15.2],
                    [-1.9, 15.2],
                    [-2.5, 14.4],
                    [-2.7, 3.4],
                    [-4.25, 1.2],
                ],
                w=21.5,
                within=dict(
                    pts=[
                        [-10.75, 0],
                        [10.75, 0],
                        [10.75, 1.5],
                        [10.25, 14.4],
                        [9.6, 15.2],
                        [-9.6, 15.2],
                        [-10.25, 14.4],
                        [-10.75, 1.5],
                    ],
                    d=12,
                ),
                round=0.35,
            ),
            dict(box=[19.2, 0.9, 0.06], at=[0, 0, 15.2], colour="#f2f2f2"),
        ]
        + [dict(box=[0.06, 0.9, 13.4], at=[s * 10.52, 0, 1.4], colour="#f2f2f2") for s in (-1, 1)]
        + [dict(cyl=[2.6, 3], at=[0, 0, -2.6])],
        "photo",
        "AB2+FR+TP",
        0.6,
        base="60.0 above the desk",
    ),
    look=dict(type="crossfader", style="tall blade", cap_color="#17181a"),
    material="plastic",
    colour="#17181a",
    finish="satin black, white line over the top and down both ends",
    detail=[
        "A tall narrow blade with a wider foot, set square to the slanted slot.",
        "The faces carry the maker's sign in relief: leave blank.",
    ],
    motion=dict(
        kind="slide",
        axis="along the slot, 60 degrees from the width",
        travel_mm=m(43.4, "twice the distance of the drawn cap from the middle of the plate", 2),
    ),
    refs=[
        ("M9", "plan and side"),
        ("TP", "straight from above"),
        ("FR", "left end"),
        ("B10", "real unit from the left"),
        ("B26", "cap taken out with the plate"),
    ],
    build=["Body shared by the two outlines.", "White line 0.9 mm wide over the top and both ends."],
)
P.part(
    "blank_plate",
    "Blank plate at the rear left",
    "panel",
    dict(w=m(55.4), d=m(85.0), h=est(1.5, "level with the deck", 0.5)),
    dims=dict(screw_seat_dia=m(6.0), slant_deg=m(-30.0, None, 0.3)),
    profile=sol(
        [dict(xy=BLANK(), h=1.5)] + [q for x, y in ((52.34, 11.48), (10.38, 84.15)) for q in seat(x - BX, y - BY)],
        "drw",
        "M9",
        0.2,
        base="56.94 above the desk; the point is the middle of the plate",
    ),
    look=dict(type="plate"),
    material="plastic (est)",
    colour="#121314",
    finish="black, fine matt texture",
    detail=["Mirror image of the crossfader plate without slot, one screw at each end. The crossfader may be moved here."],
    refs=[("M9", "outline and screws"), ("TP", "straight from above"), ("AFTOP", "real unit")],
    build=["Flat plate, two round seats."],
)
cross = lambda w, t, h, z: [cut(box=[w, t, h], at=[0, 0, z]), cut(box=[t, w, h], at=[0, 0, z])]
P.part(
    "plate_screw",
    "Screw of the slanted plates",
    "screw",
    dict(dia=ph(4.8, "TP", "head in its 6 mm seat", 0.4), h=est(1.5, "usual head", 0.5)),
    dims=dict(cross_w=ph(2.6, "TP", None, 0.4)),
    profile=sol([dict(rz=[[0, 0], [2.4, 0], [2.4, 0.4], [1.7, 0.75], [0, 0.8]])] + cross(2.6, 0.6, 2, 0.25), "photo", "TP", 0.4),
    look=dict(type="screw"),
    material="steel",
    colour="#1c1c1e",
    finish="black, worn edges bright",
    standard="screw_pan_phillips_iso7045",
    refs=[("TP", "six heads"), ("M9", "cross drawn in each seat"), ("B26", "screws and brass inserts")],
    build=["Pan head with a cross recess, just below the plate."],
    unknown=["length and thread"],
)

# ---- left end ----------------------------------------------------------------------------------------------------------------------
SLOTS = [
    (43.1, 107.9, 144.4),
    (37.5, 99.0, 153.4),
    (32.1, 96.0, 156.5),
    (26.7, 94.0, 158.4),
    (21.2, 96.1, 156.5),
    (15.8, 99.1, 153.4),
    (10.3, 107.9, 144.4),
]
SY, SZ = 126.3, 25.0
bar = lambda z, y0, y1, h=2.75: rr(y1 - y0, h, 0.5, (y0 + y1) / 2 - SY, SZ - z, 3)


def slots():
    out = []
    for z, a, b in SLOTS:
        q = [a] + [v for v in (113.3, 114.0, 138.4, 139.1) if a < v < b] + [b]
        out += [bar(z, q[k], q[k + 1]) for k in range(0, len(q), 2)]
    return out


P.part(
    "speaker_panel",
    "Speaker panel",
    "panel",
    dict(
        w=m(74.0, "between the slanted sides of the recess", 0.5),
        hgt=m(42.0, "from 3.6 to 45.6", 0.5),
        protrude=est(1.8, "usual wall", 0.6),
    ),
    dims=dict(
        slot_count=ph(7, "B11", "counted; the drawing shows another pattern", 0),
        slot_h=ph(2.75, "B11", None, 0.3),
        slot_pitch=ph(5.45, "B11", None, 0.15),
        rib_w=ph(0.7, "B11", "two upright ribs cross all slots", 0.2),
        behind_outer_edge=m(12.5),
    ),
    profile=sol(
        [
            dict(xy=R3([[-37, -20.6], [37, -20.6], [37.2, 21.4], [-37.2, 21.4]]), h=0.5, colour="#060607"),
            dict(xy=R3([[-37, -20.6], [37, -20.6], [37.2, 21.4], [-37.2, 21.4]]), holes=slots(), h=1.3, at=[0, 0, 0.5]),
        ]
        + [cut(cyl=[6.1, 2], at=[y - SY, SZ - z, 1.0]) for y in (94.85, 157.78) for z in (43.25, 10.29)],
        "photo",
        "B11",
        0.4,
        base="1.8 behind the visible face; the point is y 126.3, z 25",
    ),
    look=dict(type="grille", style="slots"),
    material="ABS (est)",
    colour="#2b2c2e",
    finish="as the lower case; black behind the slots",
    detail=[
        "Seven long slots form a rounded field; two thin upright ribs run through all of them.",
        "Four screws in round seats at the corners.",
        "The drawing shows another hole pattern; the real unit and the maker pictures show these slots.",
    ],
    refs=[
        ("B11", "real unit"),
        ("B10", "real unit, wider view"),
        ("FR", "maker picture"),
        ("FRONT", "maker picture"),
        ("M9", "size of the panel and its screws"),
    ],
    build=["Flat plate with the slots of the list, black room behind."],
    unknown=["whether it is a loose panel"],
)
P.part(
    "speaker_cone",
    "Speaker behind the slots",
    "other",
    dict(dia=est(40.0, "3 W speaker behind a field of 64 x 36", 6), h=est(4.0, "only darkness is visible", 3)),
    look=dict(type="grille"),
    material="paper cone (est)",
    colour="#070708",
    finish="matt black",
    refs=[("B11", "black behind the slots"), ("M13", "3 W speaker")],
    build=["Dark disc behind the slots, or leave it out."],
    unknown=["the speaker itself: no picture shows it"],
)
P.part(
    "panel_screw",
    "Screw of the end panels",
    "screw",
    dict(dia=m(4.8), protrude=est(1.0, "usual head", 0.4)),
    dims=dict(seat_dia=m(6.1)),
    profile=sol([dict(rz=[[0, 0], [2.4, 0], [2.4, 0.5], [1.7, 0.95], [0, 1.0]])] + cross(2.6, 0.6, 2, 0.4), "drw", "M9", 0.3),
    look=dict(type="screw"),
    material="steel",
    colour="#18181a",
    finish="black",
    standard="screw_pan_phillips_iso7045",
    refs=[("B11", "four at the left end"), ("B12", "two at the right end"), ("M9", "places")],
    build=["Pan head with a cross recess."],
    unknown=["length and thread"],
)
jack = lambda r0, r1, rh, p: sol(
    [
        dict(rz=[[0, 0], [r0, 0], [r0, p * 0.6], [r1, p], [rh + 0.1, p], [rh, p - 0.15], [rh, 0.1], [0, 0.1]]),
        dict(cyl=[2 * rh - 0.1, 0.06], at=[0, 0, 0.1], colour="#040404"),
    ],
    "drw",
    "M9",
    0.2,
)
P.part(
    "aux_jack",
    "AUX input 3.5 mm",
    "socket",
    dict(dia=m(7.3), protrude=est(0.8, "flat ring in a round recess", 0.4)),
    dims=dict(recess_dia=m(11.2), inner_ring_dia=m(5.8), hole_dia=m(3.6)),
    profile=jack(3.65, 2.9, 1.8, 0.8),
    look=dict(type="socket", style="jack_3_5 black"),
    material="black plastic, metal contacts inside",
    colour="#161617",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("M9", "circles"), ("B10", "real unit"), ("FR", "maker picture")],
    build=["Shared 3.5 mm socket in a round recess 11.2 mm wide."],
)
P.part(
    "aux_seat",
    "Round recess of the AUX input",
    "bezel",
    dict(dia=m(11.2), protrude=est(0.3, "edge of a shallow recess", 0.2)),
    dims=dict(depth=est(1.0, "shadow only", 0.6)),
    profile=dict(
        kind="revolve", rz=[[4.2, 0], [5.6, 0], [5.6, 0.2], [5.2, 0.3], [4.2, 0.3], [4.2, 0]], c="drw", src="M9", tol=0.2
    ),
    look=dict(type="bezel"),
    material="ABS (est)",
    colour="#222325",
    finish="as the lower case",
    refs=[("M9", "outer circle"), ("B10", "ring round the socket"), ("FR", "ring round the socket")],
    build=["Shallow round recess in the end wall; here a thin ring marks its edge."],
    unknown=["depth"],
)

# ---- right end ---------------------------------------------------------------------------------------------------------------------
RY, RZ = 121.3, 21.68
P.part(
    "socket_panel",
    "Socket panel",
    "panel",
    dict(w=m(151.4), hgt=m(20.3), protrude=est(1.6, "usual wall", 0.6)),
    dims=dict(behind_outer_edge=m(12.5)),
    profile=sol(
        [dict(xy=R3([[-75.7, -10.15], [75.7, -10.15], [75.7, 10.15], [-75.7, 10.15]]), h=1.6)]
        + [cut(cyl=[6.1, 2], at=[RY - y, RZ - 19.98, 0.9]) for y in (49.42, 193.26)],
        "drw",
        "M9",
        0.2,
        base="1.6 behind the visible face; the point is y 121.3, z 21.68",
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#2b2c2e",
    finish="as the lower case; printing light grey",
    detail=["Flat floor of the long recess; all sockets stand on it, one screw at each end."],
    refs=[("M9", "outline, sockets, printing"), ("B12", "real unit"), ("BA", "maker picture"), ("BACK", "maker picture")],
    build=["Flat plate, print the words."],
    unknown=["whether it is a loose panel"],
)
P.part(
    "micro_usb",
    "USB micro-B socket",
    "socket",
    dict(w=m(8.5), hgt=m(3.3), protrude=est(0.4, "edge of the shell", 0.3)),
    dims=dict(inner_w=m(7.0), inner_h=m(1.9)),
    profile=sol(
        [
            dict(
                xy=[[-4.25, -1.65], [4.25, -1.65], [4.25, 0.2], [2.8, 1.65], [-2.8, 1.65], [-4.25, 0.2]],
                holes=[[[-3.8, -1.2], [3.8, -1.2], [3.8, 0], [2.6, 1.2], [-2.6, 1.2], [-3.8, 0]]],
                h=0.4,
                colour="#c4c4c0",
                metal=True,
            ),
            dict(box=[7.6, 2.4, 0.08], colour="#040404"),
            dict(box=[4.6, 0.7, 0.3], at=[0, -0.2, 0.05], colour="#1c1c1e"),
        ],
        "drw",
        "M9",
        0.2,
    ),
    look=dict(type="socket", style="micro_usb"),
    material="steel shell",
    colour="#c4c4c0",
    finish="plated",
    standard="usb-micro-b-receptacle",
    refs=[("M9", "outline"), ("B12", "real unit"), ("BA", "maker picture")],
    build=["Shared micro USB socket."],
)
P.part(
    "power_button",
    "POWER button",
    "button",
    dict(w=m(6.5), hgt=m(6.5), protrude=m(6.0, "bottom view: to x 363.8", 0.3)),
    dims=dict(
        cap_w=m(6.0),
        cap_h=m(6.0),
        pushed_protrude=m(4.8, "second line in the bottom view", 0.4),
        step_z=m(18.98, "thin line across the cap"),
    ),
    profile=sol(
        [dict(box=[6.5, 6.5, 0.4], colour="#0a0a0b"), dict(box=[6.0, 6.0, 5.9], r=0.3, bevel=0.4, at=[0, 0, 0.1])],
        "drw",
        "M9",
        0.3,
    ),
    look=dict(type="switch", style="square latching push button"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    motion=dict(kind="push", axis="x", travel_mm=m(1.2, "the two lines in the bottom view", 0.5)),
    refs=[("M9", "square and length"), ("B12", "real unit"), ("AFR", "real unit")],
    build=["Square block."],
)
RCA = lambda c: sol(
    [
        dict(cyl=[10.99, 0.8]),
        dict(
            rz=[[0, 0.8], [5.35, 0.8], [5.35, 1.3], [4.15, 1.6], [4.15, 6.1], [3.65, 6.6], [3.0, 6.6], [3.0, 1.2], [0, 1.2]],
            colour="#c9c9c6",
            metal=True,
        ),
        dict(rz=[[1.65, 1.2], [3.0, 1.2], [3.0, 6.3], [2.0, 6.3], [1.65, 6.0], [1.65, 1.2]], colour=c),
        dict(cyl=[3.3, 0.05], at=[0, 0, 1.25], colour="#040404"),
    ],
    "drw",
    "M9",
    0.3,
)
for n, w, c in (("red", "right", "#c8262b"), ("white", "left", "#e9e9e6")):
    P.part(
        f"rca_{n}",
        f"Master out socket, {n}",
        "socket",
        dict(dia=m(10.99, "collar"), protrude=m(6.6, "bottom view: to x 364.1", 0.3)),
        dims=dict(barrel_dia=m(8.29), mouth_dia=m(7.29), hole_dia=m(3.29), tabs=m(4, "four notches in the collar", 0)),
        profile=RCA(c),
        look=dict(type="socket", style=f"rca_{n}"),
        material="plated steel, plastic ring",
        colour="#1a1a1c",
        finish=f"bright barrel, {n} ring",
        standard="rca-panel-jack",
        refs=[("M9", "circles and length"), ("B12", "real unit"), ("BA", "maker picture")],
        build=[f"Shared RCA socket, {n} ring."],
    )
P.part(
    "jack_635",
    "Headphone socket 6.35 mm",
    "socket",
    dict(dia=m(10.79), protrude=m(1.8, "bottom view: to x 359.3", 0.3)),
    dims=dict(front_dia=m(10.39), hole_dia=m(6.39)),
    profile=jack(5.395, 5.195, 3.195, 1.8),
    look=dict(type="socket", style="jack_6_35 black"),
    material="black plastic, metal contacts inside",
    colour="#161617",
    finish="satin",
    standard="jack-6.35-panel",
    refs=[("M9", "three circles"), ("B12", "real unit"), ("BA", "maker picture")],
    build=["Shared 6.35 mm socket with a plain ring."],
)
P.part(
    "jack_35",
    "Headphone socket 3.5 mm",
    "socket",
    dict(dia=m(7.29), protrude=m(0.8, "bottom view: to x 358.3", 0.3)),
    dims=dict(front_dia=m(6.99), hole_dia=m(3.59)),
    profile=jack(3.645, 3.495, 1.795, 0.8),
    look=dict(type="socket", style="jack_3_5 black"),
    material="black plastic, metal contacts inside",
    colour="#161617",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("M9", "three circles"), ("B12", "real unit"), ("BA", "maker picture")],
    build=["Shared 3.5 mm socket with a plain ring."],
)
P.part(
    "usb_a",
    "USB type A socket",
    "socket",
    dict(w=m(13.6), hgt=m(5.6), protrude=est(0.4, "edge of the shell", 0.3)),
    dims=dict(shell_w=m(13.18), opening_w=m(12.18), opening_h=m(4.7)),
    profile=sol(
        [
            dict(xy=rr(13.18, 5.6, 0.3), holes=[rr(12.18, 4.7, 0.2)], h=0.4, colour="#c4c4c0", metal=True),
            dict(box=[13.6, 5.6, 0.06], colour="#040404"),
            dict(box=[11.4, 1.9, 0.25], at=[0, -1.0, 0.05], colour="#e6e6e2"),
        ],
        "drw",
        "M9",
        0.2,
    ),
    look=dict(type="socket", style="usb_a"),
    material="steel shell, light tongue",
    colour="#c4c4c0",
    finish="plated",
    standard="usb-a-receptacle",
    refs=[("M9", "outline"), ("B12", "real unit"), ("BA", "maker picture")],
    build=["Shared USB-A socket."],
)
P.part(
    "lock_slot",
    "Lock slot",
    "other",
    dict(w=m(7.08), hgt=m(3.3), protrude=est(0.05, "a hole; here a dark film", 0.05)),
    dims=dict(corner_r=m(1.0)),
    profile=sol([dict(xy=rr(7.08, 3.3, 1.0), h=0.05)], "drw", "M9", 0.2),
    look=dict(type="socket", style="kensington"),
    material="hole",
    colour="#040404",
    finish="black",
    refs=[("M9", "outline"), ("B12", "real unit")],
    build=["Rounded slot through the panel."],
)

# ---- platter --------------------------------------------------------------------------------------------------------------------
PX, PY = m(175.01, "platter circles"), m(124.82, "platter circles")
P.part(
    "platter",
    "Platter",
    "platter",
    dict(
        dia=m(184.8, "widest edge at z 58.94"), h=est(6.9, "top of the rim at 60.93; the lower edge is hidden in the deck", 1.5)
    ),
    dims=dict(
        rim_top_dia=m(179.8, "z 60.93"),
        rim_z=m(60.93),
        hub_recess_dia=m(30.03),
        hub_disc_dia=m(25.97),
        hub_hole_dia=m(12.99),
        gap_to_deck=ph(0.9, "TP+AB2", "dark gap", 0.3),
    ),
    profile=sol(
        [
            dict(
                rz=[
                    [0, 0],
                    [91.4, 0],
                    [92.1, 0.7],
                    [92.4, 4.3],
                    [92.4, 4.94],
                    [89.9, 6.93],
                    [86.6, 6.93],
                    [86.2, 6.4],
                    [15.0, 6.4],
                    [15.0, 4.6],
                    [13.0, 4.6],
                    [13.0, 5.4],
                    [6.5, 5.4],
                    [6.5, 3.0],
                    [0, 3.0],
                ]
            )
        ],
        "drw",
        "M9",
        0.3,
        base="54.0 above the desk",
    ),
    look=dict(type="turntable_platter"),
    material="die-cast aluminium or plastic (not known)",
    colour="#e2e3e3",
    finish="rim light, almost white, satin",
    detail=[
        "Seven to eight inches wide, without strobe dots; a broad sloped rim.",
        "A black rubber mat lies in it, the felt slip mat on top.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78]),
    refs=[("M9", "circles and rim"), ("B08", "hub close up"), ("AB2", "rim"), ("TP", "light rim and dark gap")],
    build=["Revolve the profile."],
    unknown=["underside and belt groove", "material"],
)
P.part(
    "rubber_mat",
    "Rubber face of the platter",
    "other",
    dict(dia=m(172.8), h=m(1.0, "top at 61.93", 0.2)),
    dims=dict(
        rings_inner_dia=m(100.0),
        rings_outer_dia=m(120.0),
        ring_count=m(10, "fine rings, 1 mm apart", 1),
        slot_l=m(17.3),
        slot_w=m(4.9),
        slot_radius=m(73.0),
        slot_count=m(4, None, 0),
        hole_dia=m(30.03),
    ),
    profile=sol(
        [
            dict(
                xy=disc(172.8, n=128),
                holes=[disc(30.03, n=48)]
                + [rr(17.3, 4.9, 2.4, 73, 0), rr(17.3, 4.9, 2.4, -73, 0), rr(4.9, 17.3, 2.4, 0, 73), rr(4.9, 17.3, 2.4, 0, -73)],
                h=0.98,
            )
        ]
        + [dict(rz=[[r - 0.25, 0.9], [r + 0.25, 0.9], [r + 0.1, 1.08], [r - 0.1, 1.08], [r - 0.25, 0.9]]) for r in range(51, 60)],
        "drw",
        "M9",
        0.2,
        base="60.93 above the desk, on the platter",
    ),
    look=dict(type="platter"),
    material="rubber",
    colour="#17181a",
    finish="matt black",
    refs=[("M9", "circles and four slots"), ("B08", "rubber round the hub"), ("DT1", "platter")],
    build=["Flat disc with four long holes and fine rings. It is hidden once the slip mat is on."],
    unknown=["whether the four long holes go through"],
)
P.part(
    "platter_clip",
    "Spring clip of the platter",
    "ring",
    dict(dia=ph(11.5, "B08", "inside the 13 mm hole of the hub", 0.8), h=est(0.7, "usual spring clip", 0.3)),
    dims=dict(inner_dia=ph(6.6, "B08", None, 0.5)),
    profile=sol(
        [dict(rz=[[3.55, 0], [5.75, 0], [5.75, 0.7], [3.55, 0.7], [3.55, 0]]), cut(box=[4.5, 5, 4], at=[0, 5.0, -1])],
        "photo",
        "B08",
        0.6,
        base="58.6 above the desk",
    ),
    look=dict(type="ring"),
    material="spring steel",
    colour="#c4c4c6",
    finish="bright",
    refs=[("B08", "clip round the spindle"), ("M9", "open ring drawn round the spindle")],
    build=["Flat ring, open on one side; hidden under the slip mat."],
    unknown=["exact outline"],
)
P.part(
    "hub_bush",
    "Brass bush in the hub",
    "ring",
    dict(dia=ph(9.0, "B08", None, 1), h=est(1.4, "only its top is visible", 1)),
    profile=dict(
        kind="revolve",
        rz=[[3.5, 0], [4.5, 0], [4.5, 1.3], [4.3, 1.4], [3.5, 1.4], [3.5, 0]],
        c="photo",
        src="B08",
        tol=0.8,
        base="57.2 above the desk",
    ),
    look=dict(type="ring"),
    material="brass",
    colour="#b8944a",
    finish="plain brass",
    refs=[("B08", "brass below the clip"), ("M9", "circle in the hub")],
    build=["Short ring round the spindle; hidden under the slip mat."],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=ph(180.4, "TP+AB2", "edge of the felt", 0.5), h=ph(1.4, "AB2+AB3", "top at about 63.3", 0.4)),
    dims=dict(
        hole_dia=est(7.4, "just round the spindle", 0.4),
        ring_r0=ph(80.6, "TP", "thin grey ring", 0.3),
        ring_r1=ph(82.0, "TP", None, 0.3),
    ),
    profile=sol(
        [dict(xy=disc(180.4, n=128), holes=[disc(7.4, n=24)], h=1.4)], "photo", "TP+AB2", 0.4, base="61.93 above the desk"
    ),
    look=dict(type="platter"),
    material="felt",
    colour="#17181a",
    finish="black felt with one thin grey printed ring; the maker's name on the right half is left blank",
    refs=[("TP", "straight from above"), ("AFTOP", "real unit"), ("AB2", "thickness")],
    build=["Flat disc with a hole, fibre noise in the shading, one grey ring."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=m(7.0), h=m(17.6, "top at 75.6")),
    dims=dict(straight_to_z=m(72.12)),
    profile=dict(
        kind="revolve",
        base="58.0 above the desk",
        rz=R3([[0, 0], [3.5, 0], [3.5, 13.6], [3.3, 14.12]] + [[3.5 * C_(t), 14.12 + 3.48 * S(t)] for t in range(12, 91, 13)]),
        c="drw",
        src="M9",
        tol=0.3,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#d6d6d8",
    finish="chrome, mirror",
    detail=["On the close-up the round head looks slightly wider than the neck below it."],
    refs=[("M9", "outline from both ends"), ("B08", "close-up"), ("AB2", "on the unit")],
    build=["Revolve the profile."],
)
EX, EY = m(272.41), m(40.41)


def moon(s):
    a = 47.6
    outer = arc(0, 0, 15.7, -a, a, 18)
    inner = arc(23.4, 0, 17.4, 137.8, 222.2, 14)
    return R3([[s * x, y] for x, y in outer + inner])


P.part(
    "adapter",
    "45 rpm adapter",
    "other",
    dict(dia=m(38.7), h=est(4.0, "seen from above only", 1.5)),
    dims=dict(
        seat_dia=m(39.7),
        bar_waist_w=m(12.0, "bar between the two openings, at its narrowest", 0.6),
        hole_dia=ph(7.8, "TP", None, 0.3),
        step_dia=ph(17.0, "TP", "low round step in the middle", 0.6),
    ),
    profile=sol(
        [
            dict(xy=disc(38.7, n=72), holes=[moon(1), moon(-1), disc(7.8, n=28)], h=3.4),
            dict(rz=[[15.7, 3.4], [17.6, 3.4], [17.4, 4.0], [15.9, 4.0], [15.7, 3.4]]),
            cut(rz=[[17.9, 2.4], [18.7, 2.4], [18.7, 5], [17.9, 5], [17.9, 2.4]]),
        ],
        "drw",
        "M9+TP",
        0.4,
        base="54.4 above the desk",
    ),
    look=dict(type="ep_adaptor"),
    material="ABS (est)",
    colour="#26272a",
    finish="satin black",
    detail=[
        "A ring with an hourglass bar; two half-moon openings to lift it out.",
        "It lies level with the deck in a round seat.",
    ],
    refs=[("M9", "plan"), ("TP", "straight from above"), ("AFTOP", "real unit")],
    build=["Disc with two openings and a round hole in the middle."],
    unknown=["thickness and underside"],
)
P.part(
    "adapter_post",
    "Post in the 45 adapter",
    "screw",
    dict(dia=ph(7.0, "TP", None, 0.3), h=est(3.6, "its top is level with the adapter", 1)),
    dims=dict(slot_w=ph(0.9, "TP", None, 0.2)),
    profile=sol(
        [dict(cyl=[7.0, 3.6], bevel=0.3), cut(box=[0.9, 8, 2], at=[0, 0, 2.7])], "photo", "TP", 0.4, base="54.2 above the desk"
    ),
    look=dict(type="screw", style="slotted"),
    material="steel or bright plastic (not known)",
    colour="#d2d3d3",
    finish="bright, satin",
    refs=[("TP", "bright round head with a slot"), ("M9", "slot drawn in the middle"), ("AFTOP", "real unit")],
    build=["Round post with a slot from front to rear."],
    unknown=["whether it is a loose screw"],
)

# ---- controls ------------------------------------------------------------------------------------------------------------------------
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(dia=m(11.49), h=m(10.8, "top at 68.23", 0.3)),
    dims=dict(
        top_dia=m(9.99),
        bevel_z=m(67.23),
        recess_dia=m(15.48),
        pointer_line_w=m(1.2),
        pointer_line_len=m(3.95, "from the middle to the edge"),
    ),
    profile=sol(
        [
            dict(rz=[[0, 0], [5.745, 0], [5.745, 0.8], [5.25, 1.6], [5.1, 9.8], [4.995, 9.85], [4.3, 10.8], [0, 10.8]]),
            dict(box=[1.2, 3.4, 0.06], at=[0, -2.4, 10.8], colour="#f2f2f2"),
        ],
        "drw",
        "M9",
        0.3,
        base="57.44 above the desk, floor of its shallow recess",
    ),
    look=dict(type="knob", style="pointer", cap_color="#17181a", body_color="#121314"),
    material="plastic",
    colour="#121314",
    finish="satin black, fine ribs on the side, white pointer",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual small control", 30)),
    refs=[("M9", "circles, pointer, height"), ("B07", "real close-up"), ("AB3", "height"), ("TP", "from above")],
    build=["Revolve the profile, ribs on the side.", "White bar on top toward the rear."],
    unknown=["number of ribs", "turning range"],
)


def ringbutton(d1, r1, r2, h, c, extra=()):
    return sol(
        [
            dict(rz=[[r2, 0], [r1, 0], [r1, h - 0.5], [r1 - 0.5, h], [r2, h], [r2, 0]], colour=c, alpha=0.92),
            dict(rz=[[0, 0], [r2, 0], [r2, h - 0.2], [r2 - 0.3, h], [0, h]], colour="#121314"),
        ]
        + list(extra),
        "drw",
        "M9",
        0.3,
        base="57.44 above the desk, floor of its shallow recess",
    )


P.part(
    "rec_button",
    "USB REC button",
    "button",
    dict(dia=m(8.99), h=m(1.35, "top at about 58.8", 0.4)),
    dims=dict(disc_dia=m(6.99), recess_dia=m(13.0)),
    profile=ringbutton(8.99, 4.495, 3.4, 1.35, "#c4343a", [dict(cyl=[2.1, 0.05], at=[0, 0, 1.35], colour="#d8353a")]),
    look=dict(type="button", style="round, lit ring"),
    light=dict(colour="#ff3a3a", where="ring round the black disc; light grey when it is off"),
    material="plastic, clear ring",
    colour="#c4343a",
    finish="gloss",
    detail=["A black disc with a red dot inside a ring that lights red; on the unlit unit the ring is light grey."],
    refs=[("TP", "lit"), ("B07", "unlit, real unit"), ("M9", "circles")],
    build=["Disc with a ring, red dot 2.1 mm."],
)
P.part(
    "bt_button",
    "BLUETOOTH button",
    "button",
    dict(dia=m(8.99), h=m(1.35, "top at about 58.8", 0.4)),
    dims=dict(disc_dia=m(6.99), recess_dia=m(13.0)),
    profile=ringbutton(8.99, 4.495, 3.4, 1.35, "#3a6fd0"),
    look=dict(type="button", style="round, lit ring"),
    light=dict(colour="#3a7bff", where="ring round the black disc; light grey when it is off"),
    material="plastic, clear ring",
    colour="#3a6fd0",
    finish="gloss",
    detail=["As the button above it, with a blue ring and the wireless sign (leave the sign blank or draw a plain dot)."],
    refs=[("TP", "lit"), ("B07", "unlit, real unit"), ("M9", "circles")],
    build=["Disc with a ring."],
)
P.part(
    "play_button",
    "PLAY/STOP button",
    "button",
    dict(dia=m(10.98), h=m(1.85, "top at 59.29", 0.3)),
    dims=dict(face_dia=m(9.99), recess_dia=m(14.98), dome_h=m(0.6, "slightly domed", 0.3)),
    profile=sol(
        [
            dict(rz=[[0, 0], [5.49, 0], [5.49, 0.9], [5.0, 1.5], [3.6, 1.75], [0, 1.85]]),
            dict(xy=[[-2.3, -1.3], [0, 0], [-2.3, 1.3]], h=0.08, at=[0, 0, 1.8], colour="#f2f2f2"),
            dict(box=[1.9, 1.9, 0.08], at=[1.6, 0, 1.79], colour="#f2f2f2"),
        ],
        "drw",
        "M9",
        0.3,
        base="57.44 above the desk",
    ),
    look=dict(type="button", style="round", cap_color="#121314"),
    material="plastic",
    colour="#121314",
    finish="satin black, white triangle and square",
    refs=[("M9", "circles and height"), ("TP", "triangle and square"), ("B07", "real unit")],
    build=["Low round button with a white triangle and a square."],
)
P.part(
    "led",
    "Power lamp",
    "led",
    dict(w=m(5.24), d=m(2.3), h=est(2.0, "level with the deck", 0.3)),
    profile=sol([dict(box=[5.24, 2.3, 2.0], r=0.2, colour="#35d07a", glow=0.8)], "drw", "M9", 0.2, base="56.44 above the desk"),
    look=dict(type="led", light="#35d07a"),
    light=dict(colour="#35d07a", where="whole face"),
    material="clear plastic",
    colour="#35d07a",
    finish="satin",
    refs=[("M9", "outline"), ("TP", "lit green"), ("B07", "real unit")],
    build=["Small lit rectangle, level with the deck."],
    unknown=["colour while charging"],
)
P.part(
    "speed_frame",
    "Frame of the speed switch",
    "bezel",
    dict(w=m(12.99), d=m(6.99), h=est(3.0, "level with the deck, dark floor", 1)),
    dims=dict(window_w=m(10.99), window_d=m(4.99)),
    profile=sol(
        [dict(xy=rr(12.99, 6.99, 0.4), holes=[rr(10.99, 4.99, 0.2)], h=3.0), dict(box=[12.0, 6.0, 0.3], colour="#050506")],
        "drw",
        "M9",
        0.3,
        base="55.44 above the desk",
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#151517",
    finish="black",
    refs=[("M9", "two rectangles"), ("B07", "real unit"), ("TP", "from above")],
    build=["Thin frame with a dark floor."],
    unknown=["depth"],
)
P.part(
    "speed_cap",
    "Speed switch, cap",
    "switch",
    dict(w=ph(5.8, "TP", None, 0.3), d=ph(4.7, "TP", None, 0.3), h=est(4.6, "low cap, top at about 60.3", 1)),
    dims=dict(ridges=ph(4, "TP+B07", "upright ridges", 1)),
    profile=sol(
        [dict(box=[5.8, 4.7, 4.0], r=0.3)]
        + [dict(box=[0.55, 4.7, 0.6], at=[round(-2.1 + 1.4 * k, 2), 0, 4.0]) for k in range(4)],
        "photo",
        "TP+B07",
        0.5,
        base="55.74 above the desk",
    ),
    look=dict(type="switch", style="slide_3pos", positions=3),
    material="plastic",
    colour="#121314",
    finish="satin black",
    motion=dict(
        kind="slide",
        axis="x",
        travel_mm=m(4.4, "distance between the printed 33 and 78 is 8.8; the window leaves about 5", 1),
        positions=["33", "45", "78"],
    ),
    refs=[("TP", "cap at 33"), ("B07", "real close-up"), ("AB3", "on the unit")],
    build=["Block with four ridges, at its left stop (33)."],
)

# ---- tonearm: u = across the arm, v = along it from the pivot toward the head; the arm is parked, turned by 28.95 degrees ------------------
AX, AY, AR = 336.54, 57.39, 28.95
U = lambda u, v: (round(AX + u * C_(AR) - v * S(AR), 3), round(AY + u * S(AR) + v * C_(AR), 3))
P.part(
    "arm_base",
    "Arm base",
    "tonearm",
    dict(dia=m(17.97), h=m(4.0, "from 58.44 to 62.43", 0.2)),
    dims=dict(foot_h=m(2.12), collar_dia=m(10.0)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [8.985, 0], [8.985, 1.6], [8.0, 2.12], [5.0, 2.12], [5.0, 3.6], [4.6, 4.0], [0, 4.0]],
        c="drw",
        src="M9",
        tol=0.25,
    ),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#a9adb0",
    finish="light grey, as the deck",
    detail=["Low round foot of the deck colour with a grey collar."],
    refs=[("M9", "circles and outline"), ("AFR", "real unit, seen from the right"), ("AB3", "on the unit")],
    build=["Revolve the profile."],
)
P.part(
    "arm_post",
    "Pivot tube of the arm",
    "tonearm",
    dict(dia=m(6.8, "over the thread"), h=m(6.6, "from 62.4 to 69.0", 0.3)),
    dims=dict(thread_pitch=m(1.25, "five turns drawn", 0.4)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0]]
        + [q for k in range(5) for q in ([3.0, round(1.3 * k + 0.1, 2)], [3.4, round(1.3 * k + 0.75, 2)])]
        + [[3.0, 6.6], [0, 6.6]],
        c="drw",
        src="M9",
        tol=0.3,
    ),
    look=dict(type="tonearm"),
    material="brass",
    colour="#b8944a",
    finish="plain brass, threaded",
    motion=dict(kind="rotate", axis="z", range_deg=est(40, "from the rest to the end of the record", 12)),
    refs=[("M9", "thread seen from the right"), ("AFR", "brass between base and housing"), ("B12", "real unit")],
    build=["Short threaded brass tube."],
)
P.part(
    "arm_housing",
    "Arm housing",
    "tonearm",
    dict(dia=m(28.0, "drum"), h=m(13.95, "from 70.52 to 84.47", 0.2)),
    dims=dict(
        rim_z=m(82.71),
        bevel_z=m(83.77),
        disc_dia=ph(17.5, "TP+M9", "flat disc on top; 16 in the side view, 18.4 from above", 1),
        window_w=m(7.0, "arch-shaped window with the bearing screw", 0.4),
    ),
    profile=sol(
        [
            dict(
                rz=[
                    [0, 0],
                    [14.0, 0],
                    [14.0, 12.19],
                    [9.3, 13.25],
                    [9.3, 13.0],
                    [8.75, 13.0],
                    [8.75, 13.45],
                    [7.5, 13.85],
                    [0, 13.95],
                ]
            )
        ]
        + [
            cut(pts=R3([[-3.5, -1], [3.5, -1]] + arc(0, 7.0, 3.5, 0, 180, 12)), d=3.0, turn=90, at=[s * 13.6, 0, 0])
            for s in (-1, 1)
        ],
        "drw",
        "M9",
        0.4,
        base="70.52 above the desk",
    ),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#1c1d1f",
    finish="black, fine grain",
    detail=[
        "Round drum with a sloped shoulder and a flat disc on top, a thin groove round the disc.",
        "On each side an arch-shaped notch, open at the bottom, with the bearing screw.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(40, "from the rest to the end of the record", 12)),
    refs=[("M9", "outline from the right and from above"), ("TP", "from above"), ("AFR", "real unit"), ("AB3", "on the unit")],
    build=["Revolve the drum, cut the two arches."],
)
P.part(
    "pivot_screw",
    "Bearing screw of the arm",
    "screw",
    dict(dia=m(5.0), protrude=est(1.0, "inside the arch", 0.5)),
    dims=dict(inner_dia=m(2.6), point_dia=m(2.0)),
    profile=sol(
        [
            dict(rz=[[1.3, 0], [2.5, 0], [2.5, 0.7], [2.2, 0.9], [1.3, 0.9], [1.3, 0]]),
            dict(cyl=[2.0, 0.8], colour="#c9c9cb", metal=True),
        ],
        "drw",
        "M9",
        0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1d",
    finish="black ring, bright point",
    refs=[("M9", "three circles in the arch"), ("AFR", "real unit"), ("B12", "real unit")],
    build=["Ring with a bright pin."],
)
P.part(
    "arm_tail",
    "Arm, tail",
    "tonearm",
    dict(
        w=ph(22.4, "M9+TP", None, 0.6),
        d=ph(25.3, "M9+TP", "from the rear face to the drum", 1),
        h=m(17.7, "from 65.03 to 82.71", 0.3),
    ),
    dims=dict(
        rear_h=m(8.5, "height of the rear face"),
        slope_len=m(16.2, "from the rear face to the full height", 0.8),
        cheek_w=ph(23.4, "TP", "part beside the drum", 0.7),
        corner_r=ph(1.5, "TP", None, 0.5),
    ),
    profile=sol(
        [
            dict(
                side=[[-32.6, 0], [-14.4, 0], [-14.4, 17.21], [-14.95, 17.21], [-31.1, 9.67], [-32.5, 8.4]],
                w=22.4,
                within=dict(
                    xy=R3([[-10.0, -32.6], [-9.0, -33.4], [9.6, -33.4], [10.6, -32.6], [11.6, -14.0], [-11.2, -14.0]]),
                    h=30,
                    at=[0, 0, -2],
                ),
                round=0.35,
            ),
            dict(side=[[-14.0, 0.53], [-6.6, 5.49], [-6.6, 17.68], [-14.0, 17.68]], w=23.4),
            dict(box=[20, 1.2, 15], at=[0, -14.2, 1.2], colour="#0b0b0c"),
        ],
        "drw",
        "M9+TP",
        0.7,
        base="65.03 above the desk; the point is the pivot",
    ),
    look=dict(type="counterweight"),
    material="ABS shell, weight inside (est)",
    colour="#1c1d1f",
    finish="black, fine grain",
    detail=[
        "A wedge in place of a counterweight: low at the rear, rising to the height of the drum.",
        "A thin dark joint separates it from the cheeks beside the drum.",
        "The balance is fixed: the guide has no setting for it.",
    ],
    refs=[("M9", "outline from the right"), ("TP", "from above"), ("AFR", "real unit, close"), ("AB5", "from the right")],
    build=["Extrude the wedge, taper it toward the rear, add the cheeks."],
)
P.part(
    "arm_collar",
    "Arm, collar at the housing",
    "tonearm",
    dict(w=m(10.0), d=m(15.0, "v 12 to 27"), h=m(10.99, "from 70.52 to 81.51")),
    dims=dict(nose=m(1.3, "sloped front edge")),
    profile=sol(
        [dict(pts=arch(10.0, 10.99), d=13.7, at=[0, -0.65, 0]), dict(pts=move(arch(8.2, 9.6), 0, 0.7), d=15.0)],
        "drw",
        "M9",
        0.3,
        base="70.52 above the desk; the point is v 19.5",
    ),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#1c1d1f",
    finish="black, fine grain",
    refs=[("M9", "from the right and from above"), ("TP", "from above"), ("AB3", "on the unit")],
    build=["Extrude the arch, slope its front end."],
)
P.part(
    "arm_tube",
    "Arm tube",
    "tonearm",
    dict(dia=m(7.2), h=m(108.9, "from v 27.0 to v 135.9")),
    dims=dict(axis_z=m(76.67)),
    look=dict(type="tonearm"),
    material="aluminium tube (est)",
    colour="#1b1c1e",
    finish="black, satin, one long highlight",
    refs=[("M9", "from above and from the right"), ("AB2", "on the unit"), ("AFTOP", "real unit")],
    build=["Straight round tube."],
)
P.part(
    "head_collar",
    "Arm, collar at the head",
    "tonearm",
    dict(w=m(10.0), d=m(15.1, "v 135.9 to 151.0"), h=m(8.99, "from 72.52 to 81.51")),
    profile=sol(
        [dict(pts=arch(10.0, 8.99), d=15.1, round=0.3)], "drw", "M9", 0.3, base="72.52 above the desk; the point is v 143.45"
    ),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#1c1d1f",
    finish="black, fine grain",
    refs=[("M9", "from above and from the right"), ("TP", "from above"), ("B08", "real unit")],
    build=["Extrude the arch; it is one piece with the head."],
)
HX, HY, HR = 258.7, 195.2, 59.0
V = lambda u, v: (round(HX + u * C_(HR) - v * S(HR), 3), round(HY + u * S(HR) + v * C_(HR), 3))
P.part(
    "head",
    "Head with finger lift",
    "tonearm",
    dict(
        w=m(15.8),
        d=ph(30.8, "TP+M9", "hood; the clear front of the cartridge stands out by another 5", 1),
        h=m(10.0, "from 73.5 to 83.5", 0.3),
    ),
    dims=dict(
        hood_front_z=m(79.2, "top of the hood at its front edge", 0.6),
        hood_low_z=m(76.2, "lower edge at the front", 0.5),
        lift_reach=ph(15.4, "TP", "beside the head", 0.6),
        lift_w=ph(3.4, "TP", "narrows to 2.7", 0.3),
        offset_deg=m(30.05, "against the tube", 0.5),
        groove_l=ph(13.0, "TP", None, 1),
        groove_w=ph(0.9, "TP", None, 0.3),
    ),
    profile=sol(
        [
            dict(
                side=[
                    [0, 0],
                    [9.0, 0],
                    [20.0, 1.0],
                    [30.4, 2.6],
                    [30.4, 5.9],
                    [24.0, 7.6],
                    [14.0, 9.2],
                    [8.0, 10.0],
                    [1.0, 10.0],
                    [0, 9.0],
                ],
                w=15.8,
                at=[-0.85, 0, 0],
                within=dict(
                    xy=R3(
                        [
                            [-8.75, 0],
                            [-8.0, -0.4],
                            [6.4, -0.4],
                            [7.05, 0.4],
                            [7.05, 29.9],
                            [6.4, 30.5],
                            [-8.2, 30.5],
                            [-8.75, 29.9],
                        ]
                    ),
                    h=20,
                    at=[0, 0, -3],
                ),
                round=0.4,
            ),
            dict(xy=[[-6.7, -4.4], [1.6, -10.0], [6.6, 0.6], [-8.0, 0.6]], h=9.2, round=0.4),
            cut(box=[12.6, 30.5, 9.0], at=[-0.85, 16.6, -2.6]),
            cut(box=[0.9, 13.0, 1.5], at=[-0.4, 24.5, 6.9]),
            cut(box=[0.5, 17, 1.2], at=[-5.2, 22, 7.6]),
            dict(
                xy=R3([[6.6, 3.7], [9.0, 3.7], [20.6, 4.2]] + arc(20.6, 5.6, 1.4, -90, 90, 8) + [[9.0, 7.3], [6.6, 7.3]]),
                h=1.6,
                at=[0, 0, 7.0],
                round=0.3,
            ),
        ],
        "drw",
        "M9+TP",
        0.6,
        base="73.5 above the desk with the tube level; the point is the middle of its rear end, y runs to its front",
    ),
    look=dict(type="headshell"),
    material="ABS (est)",
    colour="#1c1d1f",
    finish="black, fine grain, soft edges",
    detail=[
        "Fixed to the arm and turned a further 30 degrees toward the platter; no exchangeable shell.",
        "A flat hood over the cartridge, open at the sides toward the front, with a short groove that shows where the needle is.",
        "The finger lift is a flat strip that sticks out square on the right side and tapers to a round end.",
    ],
    refs=[
        ("M9", "from above and from the right"),
        ("TP", "from above, close"),
        ("B08", "real unit"),
        ("AB3", "on the unit"),
        ("AB2", "from the front"),
    ],
    build=[
        "Extrude the side outline, hollow it from below.",
        "Add the strip of the finger lift.",
        "Turn the whole by 59 degrees against the depth of the unit.",
    ],
    unknown=["inside of the hood"],
)
P.part(
    "cartridge",
    "Cartridge",
    "tonearm",
    dict(
        w=est(9.0, "between the walls of the hood; the usual ceramic cartridge", 0.8),
        d=ph(26.0, "CART+B18", "against its width", 3),
        h=m(8.6, "z 67.2 to 75.8 in the right view", 1.0),
    ),
    dims=dict(pins=ph(4, "CART", "two rows of two", 0), pin_dia=est(1.2, "usual", 0.3)),
    profile=sol(
        [
            dict(side=[[12.0, 5.0], [9.5, 8.4], [-12.0, 8.4], [-12.0, 0.8], [-1.0, 0.8], [-3.0, 4.6]], w=9.0),
            dict(box=[7.4, 1.2, 1.8], at=[0, 8.5, 8.2]),
            dict(box=[7.4, 1.2, 1.8], at=[0, -7.0, 8.2]),
        ]
        + [
            dict(cyl=[1.2, 3.6], at=[a, -11.9, b], axis=[0, -1, 0], colour="#c9b27a", metal=True)
            for a in (-2.0, 2.0)
            for b in (2.2, 4.4)
        ],
        "photo",
        "CART+M9",
        1.0,
        base="67.2 above the desk; the point is the middle of the body",
    ),
    look=dict(type="headshell", style="cartridge"),
    material="plastic, bright pins",
    colour="#0e0e0f",
    finish="semi-gloss black",
    detail=["Small ceramic cartridge that snaps into the hood; four pins at its rear end."],
    refs=[("CART", "spare cartridge by itself"), ("M12", "changing the stylus"), ("B08", "in the head")],
    build=["Extrude the side outline, add two posts and four pins."],
    unknown=["exact size: no picture carries a scale"],
)
P.part(
    "stylus",
    "Stylus with its red holder",
    "tonearm",
    dict(
        w=est(8.5, "as wide as the cartridge", 0.8),
        d=ph(17.0, "TP+B08", "red edge seen from above, v 14.5 to 31", 1.5),
        h=est(4.8, "the lower part is hidden in the pocket", 1.5),
    ),
    dims=dict(tip_z_level_arm=est(63.0, "with the tube level; the cartridge ends at 67.2 and the red part hangs below it", 1.5)),
    profile=sol(
        [
            dict(side=[[8.5, 4.8], [8.2, 2.3], [-6.2, 1.5], [-8.5, 4.6]], w=8.5, round=0.25),
            dict(path=[[0, -0.4, 1.9], [0, 3.0, 1.5], [0, 6.2, 0.9]], dia=0.9, colour="#7a1d16"),
            dict(rz=[[0, 0], [0.18, 0.5], [0.25, 1.0], [0, 1.1]], at=[0, 5.7, 0], colour="#d8d8d8"),
        ],
        "est",
        "CART+AB9",
        1.5,
        base="63.0 above the desk with the tube level; the point is the middle of the red part",
    ),
    look=dict(type="headshell", style="stylus"),
    material="plastic; tip not known",
    colour="#d8291f",
    finish="bright red, slightly see-through",
    refs=[
        ("CART", "red front part with window"),
        ("AB9", "red bar below the clear front, arm on a record"),
        ("B08", "in the parked head"),
        ("M12", "how it comes off"),
    ],
    build=["Extrude the side outline, thin lever with the needle below its front end."],
    unknown=["tip shape and material", "exact height of the tip"],
)
P.part(
    "cartridge_nose",
    "Clear front of the cartridge",
    "tonearm",
    dict(
        w=m(14.0, "plan of the block before the hood", 0.5),
        d=m(4.4, "v 30.8 to 35.2; the maker picture shows it to 37", 1.2),
        h=ph(9.5, "M9+AB2", "drawing 67.5 to 75.0; the picture shows it about 3 mm higher", 2),
    ),
    dims=dict(posts=ph(2, "AB9", "two upright posts behind the front", 0)),
    profile=sol(
        [
            dict(box=[14.0, 1.6, 9.5], r=0.3, at=[-0.7, 1.4, 0], alpha=0.55),
            dict(box=[2.2, 3.4, 9.0], at=[-5.6, -1.0, 0], alpha=0.55),
            dict(box=[2.2, 3.4, 9.0], at=[4.2, -1.0, 0], alpha=0.55),
            dict(box=[9.0, 2.6, 1.2], at=[-0.7, -0.8, 0], alpha=0.55),
        ],
        "photo",
        "AB2+AB9+M9",
        1.5,
        base="67.5 above the desk with the tube level; the point is v 33",
    ),
    look=dict(type="headshell", style="cartridge front"),
    material="clear plastic",
    colour="#cfd6dc",
    finish="clear with a faint grey-blue tint, gloss",
    detail=[
        "A clear block that stands out before the black hood, above the red stylus.",
        "It stays on when a record is played, so it is no transport guard.",
    ],
    refs=[
        ("AB9", "above the red stylus, arm on a record"),
        ("AB2", "parked, from the front"),
        ("TP", "from above"),
        ("B08", "real unit"),
        ("M9", "plan and side"),
    ],
    build=["Thin front plate, two short side posts, one cross bar, clear material."],
    unknown=["whether it belongs to the cartridge or to the stylus"],
)
P.part(
    "pocket_insert",
    "Clear insert of the head pocket",
    "other",
    dict(
        w=m(15.2, "fills the 15.7 mm pocket", 0.5),
        d=ph(47.0, "AB9+B18", "pocket plus the two tabs at its end", 2),
        h=est(14.0, "from the floor of the pocket to the tabs on the deck", 2),
    ),
    dims=dict(
        tab_w=ph(4.2, "B18", None, 0.6),
        tab_l=ph(4.0, "B18", None, 0.8),
        tab_pitch=ph(8.1, "B18", None, 0.8),
        hump_l=ph(6.5, "AB3", "clear hump at the front end, just below the deck", 1.5),
    ),
    profile=sol(
        [
            dict(box=[15.0, 40.6, 0.8], r=1.5, at=[0.15, 13.4, 0], alpha=0.45),
            dict(box=[13.4, 6.5, 12.6], r=1.0, bevel=2.0, at=[0.15, 29.5, 0.8], alpha=0.45),
        ]
        + [
            q
            for u in (-4.9, 3.2)
            for q in (
                dict(box=[4.2, 0.9, 14.0], at=[u, -6.7, 0], alpha=0.45),
                dict(box=[4.2, 4.0, 0.8], r=0.4, at=[u, -8.6, 13.2], alpha=0.55),
            )
        ],
        "photo",
        "AB9+AB3+B18",
        1.5,
        base="45.3 above the desk; the point is the rear end of the head, y runs to its front",
    ),
    look=dict(type="arm_clamp", style="clear head holder"),
    material="clear plastic",
    colour="#dfe4e6",
    finish="clear, gloss",
    detail=[
        "Lines the slanted pocket so that the cartridge does not touch the case; two small tabs at the end near the arm lie on the deck.",
        "The floor below it looks warm light grey.",
    ],
    refs=[("AB9", "empty pocket from above"), ("AB3", "empty pocket from the front right"), ("B18", "two tabs, real unit")],
    build=["Thin clear floor, a hump at the front end, two tabs at the other end."],
    unknown=["its shape inside the pocket", "how it is held"],
)
P.part(
    "arm_rest",
    "Arm rest",
    "tonearm",
    dict(dia=m(12.48, "foot"), h=m(14.98, "from 58.44 to 73.42", 0.2)),
    dims=dict(body_dia=m(10.0), neck_z=m(67.0), tip_dia=m(3.0), tip_z0=m(70.92)),
    profile=dict(
        kind="revolve",
        rz=[
            [0, 0],
            [6.24, 0],
            [6.24, 2.6],
            [5.9, 2.99],
            [5.0, 3.2],
            [4.55, 8.5],
            [2.8, 8.99],
            [1.5, 12.48],
            [1.5, 14.0],
            [1.0, 14.8],
            [0, 14.98],
        ],
        c="drw",
        src="M9",
        tol=0.3,
    ),
    look=dict(type="arm_rest"),
    material="ABS (est)",
    colour="#b4b7b9",
    finish="light grey, satin",
    detail=["A small round post with a pointed top beside the arm; it stops the arm from swinging outward."],
    refs=[("M9", "outline"), ("AFR", "real unit"), ("AB3", "on the unit"), ("TP", "from above")],
    build=["Revolve the profile."],
    unknown=["its purpose is not named in the guide"],
)

# ---- underside -------------------------------------------------------------------------------------------------------------------------
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=ph(12.4, "B10+B11+B12+B23", "base", 0.5), h=est(4.3, "3.3 stands out, about 1 lies in its well", 0.5)),
    dims=dict(contact_dia=ph(9.4, "B23", None, 0.5), stands_out=m(3.3, None, 0.3)),
    profile=dict(
        kind="revolve",
        base="desk",
        rz=[[0, 0], [4.4, 0], [4.7, 0.25], [5.6, 2.2], [6.2, 3.1], [6.2, 4.3], [0, 4.3]],
        c="photo",
        src="B12+B23",
        tol=0.4,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#111112",
    finish="matt black",
    detail=["The drawing puts the feet elsewhere; these places come from four solved photos of the real unit."],
    refs=[("B23", "from below"), ("B24", "from below"), ("B12", "from the right"), ("B11", "from the left")],
    build=["Revolve the profile, set it into a round well."],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=m(5.49, "inner circle of the wells", 0.5), h=est(2.0, "usual pan head", 0.6)),
    dims=dict(cross_w=est(2.8, "usual", 0.5)),
    profile=sol([dict(rz=[[0, 0], [2.7, 0], [2.7, 0.9], [2.0, 1.8], [0, 2.0]])] + cross(2.8, 0.6, 2, 1.0), "est", "M9", 0.5),
    look=dict(type="screw"),
    material="steel",
    colour="#3a3a3c",
    finish="dark",
    standard="screw_pan_phillips_iso7045",
    refs=[("M9", "eleven wells"), ("B23", "wells on the real unit"), ("B24", "wells on the real unit")],
    build=["Pan head deep in its well."],
    unknown=["length, thread and depth of the head"],
)
DX, DY = DOOR[0], 41.0
P.part(
    "battery_door",
    "Battery door",
    "panel",
    dict(w=m(83.9), d=m(72.9, "y 4.09 to 77.02"), h=est(2.0, "usual wall", 0.6)),
    dims=dict(
        wraps_up_to_z=ph(16.0, "B24", "its rear end bends up the rear wall", 2),
        grip_x0=m(217.0),
        grip_x1=m(247.0),
        grip_y0=m(52.0),
        grip_y1=m(77.0),
        ribs=m(4, None, 0),
    ),
    profile=sol(
        [
            dict(box=[83.9, 72.0, 2.0], r=0.8),
            cut(
                xy=R3(
                    [[217.0 - DX, DY - 77.6], [247.0 - DX, DY - 77.6]]
                    + [[232.0 - DX + 15 * C_(a), DY - 67.0 + 15 * S(a)] for a in range(0, 181, 15)]
                ),
                h=3,
                at=[0, 0, 1.2],
            ),
        ]
        + [
            dict(box=[b - a, 0.9, 0.9], at=[(a + b) / 2 - DX, DY - y, 1.1])
            for y, a, b in ((73.6, 219.4, 244.4), (69.7, 221.0, 242.6), (65.5, 223.4, 240.6), (61.5, 225.3, 238.9))
        ]
        + [
            dict(
                xy=R3([[193 - DX, DY - 67], [215 - DX, DY - 67], [215 - DX, DY - 25], [193 - DX, DY - 25]]),
                holes=[
                    R3([[193.6 - DX, DY - 66.4], [203.7 - DX, DY - 66.4], [203.7 - DX, DY - 25.6], [193.6 - DX, DY - 25.6]]),
                    R3([[204.3 - DX, DY - 66.4], [214.4 - DX, DY - 66.4], [214.4 - DX, DY - 25.6], [204.3 - DX, DY - 25.6]]),
                ],
                h=0.25,
                at=[0, 0, 2.0],
            )
        ],
        "drw",
        "M9+B24",
        0.5,
        base="inner side; it points down",
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#2b2c2e",
    finish="as the lower case",
    printed=[dict(text="two cells with + and -, raised lines", src="B23")],
    detail=[
        "Half-round finger grip with four ribs at its front edge; raised picture of two cells.",
        "Its rear end follows the round of the case and bends up the rear wall (not in the simple shape here).",
        "Below it: a light grey holder with two 18650 cells side by side.",
    ],
    refs=[("M9", "outline and grip"), ("B23", "in place"), ("B24", "open battery room")],
    build=["Flat plate with a gap of 0.3 mm, sunk grip with four ribs.", "Carry it on round the rear edge up to z 16."],
    unknown=["hooks on its inner side"],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=ph(121.0, "B23+B24", "the drawing has 120", 1), d=ph(35.4, "B23+B24", None, 1), h=est(0.1, "sticker", 0.05)),
    profile=sol([dict(xy=rr(121.0, 35.4, 1.0), h=0.1)], "photo", "B23+B24", 1.0, base="underside of the case; it points down"),
    look=dict(type="label"),
    material="printed film",
    colour="#d9dadb",
    finish="silver grey, black print (est; the photos show it small)",
    printed=["model name, 5 V / 2 A, marks and address: too small to read in the photos; leave as grey lines, no logo"],
    refs=[("B23", "place"), ("B24", "place"), ("M9", "outline")],
    build=["Flat sticker with neutral grey lines."],
    unknown=["its text"],
)
P.part(
    "cells",
    "Battery room with two 18650 cells",
    "other",
    dict(w=ph(48.0, "B24", None, 4), d=ph(74.0, "B24", None, 4), h=est(20.0, "cells are 18 mm thick", 3)),
    profile=sol(
        [dict(box=[48, 74, 4], r=1, colour="#c9cbcc")]
        + [dict(cyl=[18.3, 65], at=[x, -32.5, 12.5], axis=[0, 1, 0], colour="#58b04a") for x in (-10.5, 10.5)],
        "photo",
        "B24",
        4,
    ),
    look=dict(type="other"),
    material="plastic holder, two cells",
    colour="#c9cbcc",
    finish="light grey holder, green cells",
    detail=["The cells are not supplied with the unit."],
    refs=[("B24", "open battery room"), ("AB7", "maker picture"), ("M13", "2 x 18650")],
    build=["Leave it out unless the door is shown open."],
    unknown=["depth of the room"],
)

# ---- lid and loose pieces ---------------------------------------------------------------------------------------------------------------
LI = [
    (1.56, 58.44),
    (3.4, 62.32),
    (6.95, 67.69),
    (10.73, 72.23),
    (14.58, 76.05),
    (19.23, 79.84),
    (24.79, 83.45),
    (29.62, 85.96),
    (35.11, 88.23),
    (41.35, 90.22),
    (48.51, 91.9),
    (63.19, 93.93),
    (79.06, 94.83),
    (105.86, 95.08),
    (153.62, 94.96),
    (174.56, 94.49),
    (194.29, 92.99),
    (210.68, 90.14),
    (226.92, 84.96),
    (241.69, 77.11),
    (253.06, 67.29),
    (256.69, 62.23),
    (258.14, 58.44),
]
LO = [
    (10.2, 58.44),
    (13.4, 65.41),
    (20.24, 71.86),
    (30.66, 77.78),
    (42.22, 81.99),
    (55.95, 85.21),
    (74.3, 87.72),
    (107.0, 89.44),
    (136.6, 89.36),
    (161.9, 88.37),
    (185.2, 86.34),
    (203.5, 83.5),
    (217.3, 80.15),
    (230.6, 75.21),
    (241.7, 68.61),
    (248.5, 61.28),
    (249.5, 58.44),
]
zl = lambda z: round(z - 58.44, 3)


def at_part(L, t):
    """the point a share t of the way along an outline"""
    d = [0.0]
    for p, q in zip(L, L[1:]):
        d.append(d[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
    s = t * d[-1]
    k = max(i for i in range(len(L) - 1) if d[i] <= s + 1e-9)
    f = (s - d[k]) / (d[k + 1] - d[k])
    return [L[k][i] + f * (L[k + 1][i] - L[k][i]) for i in (0, 1)]


TT = (0, 0.08, 0.16, 0.26, 0.38, 0.55, 0.7, 0.8, 0.88, 0.94, 1)
LM_, LE_ = [(CX - 174.8 + 0.128 * (z - 58.44), y, z) for y, z in (at_part(LI, t) for t in TT)], [
    (CX - 183.44 + 0.128 * (z - 58.44), y, z) for y, z in (at_part(LO, t) for t in TT)
]
P.part(
    "lid",
    "Lid",
    "other",
    dict(
        w=ph(366.9, "AB1+LM", "at its lower edge", 1.5),
        d=ph(256.6, "AB1+LM", None, 2),
        h=ph(36.6, "AB1+LM", "from 58.44 to 95.1; held to the published height", 4),
    ),
    dims=dict(
        edge_strip_w=ph(8.6, "AB1+LM", "strip between the end wall and the top, seen from above", 1.5),
        end_lean=ph(0.128, "AB1+LM", "mm inward per mm of height", 0.03),
        hand_opening_x0=ph(132.4, "AB1+LM", None, 1.5),
        hand_opening_x1=ph(237.6, "AB1+LM", None, 1.5),
        hand_opening_y0=ph(219.4, "AB1+LM", None, 2),
        hand_opening_y1=ph(254.3, "AB1+LM", None, 2),
        latch_recess_x0=ph(51.0, "AB1+LM", None, 1.5),
        latch_recess_x1=ph(93.0, "AB1+LM", None, 1.5),
        latch_recess_top_z=ph(69.0, "AB1+LM", None, 2),
        wall=est(2.5, "usual wall of a moulded cover", 0.7),
    ),
    profile=sol(
        [
            dict(
                side=R3([[y - CY, zl(z)] for y, z in LI]),
                w=370.0,
                within=dict(pts=R3([[-183.44, 0], [-183.44 + 0.128 * 40, 40], [183.44 - 0.128 * 40, 40], [183.44, 0]]), d=262),
            )
        ]
        + strips(LM_, LE_, 58.44)
        + [
            cut(side=R3([[(y - CY) * 0.975, zl(z) * 0.93 - (0.5 if z < 59 else 0)] for y, z in LI]), w=337.0),
            dict(xy=rr(110.2, 39.9, 19.9, 0, 236.85 - CY), h=36, within=dict(side=R3([[y - CY, zl(z)] for y, z in LI]), w=370.0)),
            cut(xy=rr(105.2, 34.9, 17.4, 0, 236.85 - CY), h=60, at=[0, 0, -2]),
        ]
        + [cut(box=[42.0, 14, 12.6], at=A(x, 260.0, -2)) for x in (72.0, 298.0)],
        "photo",
        "AB1+LM",
        2.5,
        base="58.44 above the desk, the edge that rests on the deck",
    ),
    look=dict(type="chassis", style="lid"),
    material="ABS (est)",
    colour="#101114",
    finish="black, satin, fine grain",
    printed=[dict(text="round maker sign on top, x 123-253, y 60-187.5: leave blank", src="LM+AFLID")],
    detail=[
        "A cushion-shaped cover: highest over the platter, falling in one long curve to the front and to the rear.",
        "Each end has a flat leaning wall and a slanted strip up to the top.",
        "The hand opening of the case goes on through the lid; its rim is rounded inward and a wall runs down all round to the deck.",
        "Two light grey sliders at the front lock it; hooks at the rear hang in the slots of the deck.",
    ],
    motion=dict(
        kind="lift off",
        hinge_y=m(5.0, "slots of the deck", 1.5),
        note="tilts up at the front to about 110 degrees, then draws out of the slots",
    ),
    refs=[
        ("LM", "closed unit, real photo"),
        ("AB1", "closed unit"),
        ("AFLID", "from above, real photo"),
        ("AB9", "open, inside"),
        ("M10", "how it is fitted"),
    ],
    build=[
        "Pull the middle outline over the width and let the ends lean in.",
        "Cut the strip between middle outline and end outline on both ends.",
        "Hollow it, cut the hand opening and the two latch recesses.",
        "Leave it off in the normal view (shown = false).",
    ],
    unknown=["wall thickness and ribs", "exact rear third: +-3 mm"],
)
P.part(
    "lid_slider",
    "Slider of the lid latch",
    "other",
    dict(w=ph(25.2, "AB1+LM", None, 1), d=ph(5.2, "AB1+LM", "leans back", 1.5), h=ph(14.0, "AB1+LM", "from 51.6 to 65.6", 1)),
    dims=dict(
        ribs=ph(4, "AB1", None, 0),
        rib_pitch=ph(2.4, "AB1", None, 0.4),
        word_h=ph(2.4, "AB1", "raised word OPEN", 0.5),
        travel=est(6.0, "to clear the ledge", 3),
    ),
    profile=sol(
        [
            dict(
                side=[
                    [2.6, 0],
                    [-2.2, 14.0],
                    [-4.2, 14.0],
                    [-1.6, 6.0],
                    [-1.6, 4.6],
                    [-4.2, 4.6],
                    [-4.2, 3.0],
                    [0.4, 3.0],
                    [0.6, 0],
                ],
                w=25.2,
            )
        ]
        + [dict(box=[0.8, 1.0, 9.0], at=[round(4.1 + 2.4 * k, 2), 0.6, 2.5]) for k in range(4)]
        + [dict(pts=[[-9.3, 7.0], [-7.6, 8.2], [-7.6, 5.8]], d=2.4, at=[0, 0.8, 0])],
        "photo",
        "AB1+LM",
        1.2,
        base="51.6 above the desk; the point is y 258.5",
    ),
    look=dict(type="hinge", style="slide latch"),
    material="ABS (est)",
    colour="#b4b7b9",
    finish="light grey, satin",
    printed=[dict(text="OPEN", how="raised letters 2.4 high, x 68 to 77 on the left slider", src="AB1")],
    detail=[
        "Leans back with the front of the lid; its hook grips under the ledge of the deck.",
        "Four upright ribs, the raised word OPEN and a small triangle that points outward.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=est(6.0, "to clear the ledge", 3), positions=["shut", "open: outward"]),
    refs=[("AB1", "both sliders"), ("LM", "real unit"), ("M10", "how they move")],
    build=["Extrude the side outline, add ribs, word and triangle; mirror it for the right side."],
    unknown=["its inner side"],
)
P.part(
    "hinge_hook",
    "Hinge hook of the lid",
    "other",
    dict(
        w=est(13.0, "fits the 14.7 mm slot", 1),
        d=est(8.0, "fits the slot, y 1 to 9", 2),
        h=est(12.0, "only its outer edges are visible", 4),
    ),
    dims=dict(fin_t=est(2.0, "black fins at both sides of the slot", 0.8)),
    profile=sol(
        [
            dict(
                side=[[-3.5, 6], [-3.5, 1.5], [-1, 0], [2.5, 0], [4, 1.5], [2.5, 3], [-0.5, 3], [-0.5, 12], [-3.5, 12]],
                w=2.0,
                at=[x, 0, 0],
            )
            for x in (-5.5, 5.5)
        ]
        + [dict(cyl=[2.4, 11.4], at=[-5.7, 1.5, 2.2], axis=[1, 0, 0])],
        "est",
        "AB9+M10",
        3,
        base="50.6 above the desk; the point is y 5",
    ),
    look=dict(type="hinge"),
    material="ABS (est)",
    colour="#101114",
    finish="as the lid",
    refs=[("AB9", "open lid, black fins in the slots"), ("M10", "how the lid is hung")],
    build=["Two small hooks with a pin between them, one set for each slot."],
    unknown=["true shape: no close picture was found"],
)
P.part(
    "record",
    "Seven-inch scratch record",
    "other",
    dict(dia=est(175.0, 'standard seven-inch record; the guide says only 7"', 1), h=est(1.6, "usual", 0.5)),
    dims=dict(label_dia=ph(90.0, "AFREC", "against the record", 5), hole_dia=est(7.2, "standard small hole", 0.2)),
    profile=sol(
        [
            dict(xy=disc(175, n=128), holes=[disc(7.2, n=24)], h=1.4),
            dict(xy=disc(90, n=72), holes=[disc(7.2, n=24)], h=0.1, at=[0, 0, 1.4], colour="#ececec"),
        ],
        "est",
        "AFREC",
        3,
    ),
    look=dict(type="platter"),
    material="vinyl",
    colour="#101011",
    finish="gloss black, fine grooves",
    detail=["Its label carries a printed title and the maker's sign: use a neutral label."],
    refs=[("AFREC", "record in its sleeve"), ("AB9", "on the platter"), ("M13", "supplied")],
    build=["Flat disc with a neutral label; leave it out in the normal view."],
)
P.part(
    "usb_cable",
    "USB cable",
    "cable",
    dict(dia=est(3.5, "usual charging cable", 1), length=est(1000, "not published", 500)),
    profile=sol(
        [
            dict(path=R3([[35 * C_(a), 28 * S(a), 2 + a / 360 * 3.6] for a in range(0, 721, 20)]), dia=3.5),
            dict(box=[15, 24, 7], r=1.5, at=[52, 12, 0]),
            dict(box=[10, 20, 6], r=1.5, at=[-52, 6, 0]),
        ],
        "est",
        "M13",
        10,
    ),
    look=dict(type="cable"),
    material="PVC, plated plugs",
    colour="#161617",
    finish="satin black",
    refs=[("M13", "supplied"), ("B06", "in its bag beside the unit")],
    build=["Coil with a type A and a micro-B plug; leave it out in the normal view."],
    unknown=["length"],
)

# ---- placement: case ------------------------------------------------------------------------------------------------------------------
P.place("case_bottom", "case", m(CX), m(CY), FOOT)
P.place("case_top", "case.top", m(CX), m(CY), m(46.95), parent="case")
P.place(
    "catch_ledge",
    "case.catch_l",
    ph(74.3, "AB2", None, 0.6),
    ph(256.1, "AB2", None, 0.6),
    ph(48.3, "AB2", None, 0.6),
    parent="case.top",
)
P.place(
    "catch_ledge",
    "case.catch_r",
    ph(295.8, "AB2", None, 0.6),
    ph(256.1, "AB2", None, 0.6),
    ph(48.3, "AB2", None, 0.6),
    mirror=True,
    parent="case.top",
)
P.place("speaker_panel", "case.speaker_panel", m(14.35, "its face lies at 12.55", 0.4), m(SY), m(SZ), face="left", parent="case")
P.place(
    "speaker_cone",
    "case.speaker",
    est(18.5, "behind the panel", 4),
    m(126.2),
    ph(26.7, "B11", "middle of the slots", 0.4),
    face="left",
    parent="case",
    shown=False,
    note="hidden behind the slots",
)
for i, (y, z) in enumerate(((94.85, 43.25), (157.78, 43.25), (94.85, 10.29), (157.78, 10.29))):
    P.place(
        "panel_screw",
        f"case.speaker_screw_{i + 1}",
        m(13.35, "in its seat", 0.5),
        m(y),
        m(z),
        face="left",
        rot=[10, 50, 30, 70][i],
        parent="case.speaker_panel",
    )
P.place("aux_seat", "case.aux_seat", m(1.1, "the end wall leans", 0.3), m(223.25), m(35.0), face="left", parent="case")
P.place("socket_panel", "case.socket_panel", m(355.9, "its face lies at 357.5", 0.3), m(RY), m(RZ), face="right", parent="case")
for i, y in enumerate((49.42, 193.26)):
    P.place(
        "panel_screw",
        f"case.socket_screw_{i + 1}",
        m(356.8, "in its seat", 0.5),
        m(y),
        m(19.98),
        face="right",
        rot=[20, 55][i],
        parent="case.socket_panel",
    )
for s, x, y in FEET:
    P.place("foot", f"foot_{s}", ph(x, "B10+B11+B12+B23", None, 0.7), ph(y, "B10+B11+B12+B23", None, 0.7), 0, parent="case")
for i, (x, y) in enumerate(WELLS):
    P.place(
        "case_screw",
        f"case.screw_{i + 1}",
        m(x),
        m(y),
        est(28.8, "bottom of its well", 8) if y < 215 else est(28.8, "bottom of its well; the underside rises here", 8),
        face="bottom",
        rot=[20, 65, 10, 40, 75, 30, 50, 5, 35, 80, 15][i],
        parent="case",
    )
P.place(
    "battery_door",
    "battery_door",
    m(DX),
    m(DY),
    est(5.3, "its outer side is level with the underside", 0.4),
    face="bottom",
    parent="case",
)
P.place(
    "cells",
    "battery_cells",
    ph(232, "B24", None, 4),
    ph(41, "B24", None, 4),
    est(26, "inside the case", 4),
    face="bottom",
    parent="case",
    shown=False,
    note="behind the battery door",
)
P.place(
    "rating_label",
    "label.rating",
    ph(184.5, "B23+B24", None, 1),
    ph(130.3, "B23+B24", None, 1),
    FOOT,
    face="bottom",
    parent="case",
)

# ---- placement: ends --------------------------------------------------------------------------------------------------------------------
side = lambda part, id, y, z, name, s="right", **k: P.put(
    part, id, (m(y), m(z)), s, name, face=s, face_x=k.pop("face_x", 357.5), **k
)
side("micro_usb", "right.usb_power", 60.41, 16.33, "Power input, micro USB", label="5V/2A")
side("power_button", "right.power", 71.40, 20.48, "Power button", label="POWER")
side("rca_red", "right.master_r", 84.88, 21.48, "Master out, red", label="MASTER OUT")
side("rca_white", "right.master_l", 99.87, 21.48, "Master out, white")
side("jack_635", "right.headphones_635", 118.85, 21.58, "Headphones 6.35 mm", label="HEADPHONES OUT")
side("jack_35", "right.headphones_35", 139.32, 21.48, "Headphones 3.5 mm")
side("usb_a", "right.usb_rec", 158.05, 19.08, "USB port for a stick", label="USB REC")
P.place("lock_slot", "right.lock_slot", m(357.5), m(178.53), m(19.48), face="right", parent="case.socket_panel")
side("aux_jack", "left.aux_in", 223.25, 35.0, "AUX input", "left", label="AUX IN", face_x=1.0)

# ---- placement: deck --------------------------------------------------------------------------------------------------------------------
P.place("fader_plate", "fader.plate", m(31.42), m(205.88), m(56.94, "its top is level with the deck", 0.3), parent="case.top")
P.place("fader_bed", "fader.bed", m(31.42), m(205.88), est(55.05, "dark", 1), rot=-30, parent="case.top")
P.place(
    "fader_board",
    "fader.board",
    m(31.42),
    m(205.88),
    est(46, "below the plate", 4),
    rot=-30,
    parent="fader.plate",
    shown=False,
    note="hidden below the plate",
)
P.put(
    "fader_cap",
    "fader.crossfader",
    (m(20.57, "as drawn, at the rear end of its way", 0.5), m(187.09, None, 0.5)),
    "fader",
    "Crossfader",
    z_base=60.0,
    rot_deg=-30,
    slot=dict(
        y=205.88, x0=17.4, x1=45.4, w=3.4, angle_deg=60, note="the slit is slanted: it runs from (17.4, 181.6) to (45.4, 230.1)"
    ),
)
P.place("blank_plate", "fader.blank_plate", m(BX), m(BY), m(56.94, "its top is level with the deck", 0.3), parent="case.top")
for i, (x, y) in enumerate(FS):
    P.place(
        "plate_screw",
        f"fader.screw_{i + 1}",
        m(x),
        m(y),
        m(57.64, "in its seat", 0.3),
        rot=[15, 35, 60, 5][i],
        face="top",
        parent="fader.plate",
    )
for i, (x, y) in enumerate(((52.34, 11.48), (10.38, 84.15))):
    P.place(
        "plate_screw",
        f"fader.blank_screw_{i + 1}",
        m(x),
        m(y),
        m(57.64, "in its seat", 0.3),
        rot=[25, 70][i],
        face="top",
        parent="fader.blank_plate",
    )
P.put(
    "platter",
    "deck.platter",
    (PX, PY),
    "deck",
    "Platter",
    z_base=54.0,
    slipmat=dict(dia=180.4, top_h=4.89, thickness=1.4, color="#17181a"),
)
P.place("rubber_mat", "deck.rubber_mat", PX, PY, m(60.93), parent="deck.platter")
P.place("platter_clip", "deck.platter_clip", PX, PY, est(58.6, "on the hub", 1), parent="deck.platter")
P.place("hub_bush", "deck.hub_bush", PX, PY, est(57.2, "below the clip", 1), parent="deck.platter")
P.place("slip_mat", "deck.slip_mat", PX, PY, m(61.93), parent="deck.platter")
P.put("spindle", "deck.spindle", (PX, PY), "deck", "Centre spindle", z_base=58.0)
P.put("adapter", "deck.ep_adaptor", (EX, EY), "deck", "45 rpm adapter", z_base=54.4, h=0.05)
P.place(
    "adapter_post",
    "deck.adapter_post",
    EX,
    EY,
    est(54.3, "its top is level with the adapter", 1),
    face="top",
    parent="deck.ep_adaptor",
)
P.place("speed_frame", "panel.speed.frame", m(345.325), m(126.815), est(55.44, "level with the deck", 0.5), parent="case.top")
P.put(
    "speed_cap",
    "panel.speed",
    (ph(342.9, "TP", None, 0.3), m(126.815)),
    "panel",
    "Speed switch",
    z_base=55.74,
    h=4.6,
    orientation="slides left and right",
)
P.put("led", "panel.power_led", (m(314.86), m(152.79)), "panel", "Power lamp", z_base=56.44, h=0.05, light_color="#35d07a")
for i, y, t, n in (
    ("rec", 180.76, "USB REC", "rec_button"),
    ("bluetooth", 208.72, "BLUETOOTH PAIRING", "bt_button"),
    ("play", 236.69, "PLAY/STOP", "play_button"),
):
    P.put(n, f"panel.{i}", (m(314.86), m(y)), "panel", t, z_base=57.44, label=t)
for i, y, t in (("pitch", 152.79, "PITCH"), ("tone", 180.76, "TONE"), ("aux", 208.72, "AUX IN"), ("volume", 236.69, "VOLUME")):
    P.put("knob", f"panel.{i}", (m(345.33), m(y)), "panel", t.capitalize(), z_base=57.44, label=t)

# ---- placement: tonearm, parked over its pocket ------------------------------------------------------------------------------------------
DIP, SINK = (
    4.0,
    1.0,
)  # parked, the head sinks into its pocket: the whole arm leans down toward the head by this many degrees about the bearing screws, and the bearing sits 1 mm lower than drawn
UP, WAY = (-S(DIP) * S(AR), S(DIP) * C_(AR), C_(DIP)), (-C_(DIP) * S(AR), C_(DIP) * C_(AR), -S(DIP))


def lean(x, y, z):
    """a point measured with the tube level (drawing) moved to the parked, leaning arm"""
    dx, dy, dz = x - AX, y - AY, z - 76.5
    u, v = dx * C_(AR) + dy * S(AR), -dx * S(AR) + dy * C_(AR)
    a, b = U(u, v * C_(DIP) + dz * S(DIP))
    return a, b, round(76.5 - SINK - v * S(DIP) + dz * C_(DIP), 3)


dip = "as drawn with the tube level, then leaned by 4.0 degrees about the bearing screws and set 1 mm lower (fitted on AB2: 3.5 degrees and 1.2 mm, on FR: 4.8 degrees; the drawing shows the arm level)"


def arm(part, id, x, y, z, parent, turn=None, t=0.8, axis=UP):
    x, y, z = lean(x, y, z)
    return P.place(
        part,
        id,
        ph(x, "M9+FR+AB2", dip, t),
        ph(y, "M9+FR+AB2", dip, t),
        ph(z, "M9+FR+AB2", dip, t + 0.7),
        axis=axis,
        rot=turn,
        parent=parent,
    )


P.place("arm_base", "tonearm.base", m(AX), m(AY), H, parent="case.top")
P.place("arm_post", "tonearm.post", m(AX), m(AY), m(62.4), parent="tonearm.base", note="its upper end is hidden in the housing")
arm("arm_housing", "tonearm.housing", AX, AY, 70.52, "tonearm.post", t=0.4)
for n, s_ in (("left", -1), ("right", 1)):
    x, y = U(s_ * 12.2, 0)
    P.place(
        "pivot_screw",
        f"tonearm.pivot_screw_{n}",
        m(x, None, 0.5),
        m(y, None, 0.5),
        ph(75.5, "AB2", None, 0.8),
        axis=(s_ * C_(AR), s_ * S(AR), 0),
        parent="tonearm.housing",
    )
arm("arm_tail", "tonearm.tail", AX, AY, 65.03, "tonearm.housing")
arm("arm_collar", "tonearm.collar", *U(0, 19.5), 70.52, "tonearm.housing")
arm("arm_tube", "tonearm.tube", *U(0, 27.0), 76.67, "tonearm.collar", axis=WAY)
arm("head_collar", "tonearm.head_collar", *U(0, 143.45), 72.52, "tonearm.tube", t=1.5)
hr = m(30.05, "against the tube", 0.5)
arm("head", "tonearm.head.shell", HX, HY, 73.5, "tonearm.tube", hr, 1.5)
arm("cartridge", "tonearm.cartridge", *V(-0.85, 17.5), 67.2, "tonearm.head.shell", hr, 1.5)
arm("stylus", "tonearm.stylus", *V(-0.85, 22.8), 63.0, "tonearm.cartridge", hr, 1.8)
arm("cartridge_nose", "tonearm.cartridge_nose", *V(0, 33.0), 67.5, "tonearm.cartridge", hr, 1.8)
P.place(
    "pocket_insert",
    "case.pocket_insert",
    m(HX, None, 0.8),
    m(HY, None, 0.8),
    est(45.3, "on the floor of the pocket", 2),
    rot=m(HR, "edges of the pocket", 0.4),
    parent="case.top",
)
P.place("arm_rest", "tonearm.rest", m(336.54), m(97.35), H, parent="case.top")
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="M9", **k)
tipx, tipy, tipz = lean(*V(-0.85, 28.5), 63.0)
t0, t1 = lean(*U(0, 27), 76.67)[:2], lean(*U(0, 135.9), 76.67)[:2]
G(
    "tonearm.arm",
    "Tone arm (straight, fixed balance)",
    "tonearm",
    (m(AX), m(AY)),
    ["tonearm.base", "tonearm.post", "tonearm.housing", "tonearm.tail", "tonearm.collar", "tonearm.tube", "tonearm.head_collar"],
    dia=28.0,
    h=25.1,
    tonearm=dict(
        kind="straight tube, fixed head turned by 30 degrees, fixed balance, no counterweight",
        pivot=dict(x=AX, y=AY),
        effective_length_mm=round(math.dist(V(-0.85, 28.5), (AX, AY)), 1),
        offset_angle_deg=30.05,
        pivot_to_spindle_mm=dict(measured=round(math.hypot(AX - 175.01, AY - 124.82), 2)),
        rest_stylus=dict(x=tipx, y=tipy),
        arm_axis_h_mm=17.23,
        rest_lean_deg=DIP,
        rest_stylus_z_mm=tipz,
        top_h_mm=25.1,
        tube_dia_mm=7.2,
        tube_path_rest_xy=dict(points=[list(t0), list(t1)]),
        headshell=dict(
            root_xy=[HX, HY], plate_len_mm=30.8, plate_w_mm=15.8, plate_t_mm=10.0, finger_lift_len_mm=15.4, color="#1c1d1f"
        ),
        arm_rest=dict(x=336.54, y=97.35, h_mm=14.98),
        arm_lift=None,
    ),
)
x, y, _ = lean(*V(-0.85, 16.2), 78.0)
G(
    "tonearm.head",
    "Head with cartridge",
    "headshell",
    (m(x), m(y)),
    ["tonearm.head.shell", "tonearm.cartridge", "tonearm.stylus", "tonearm.cartridge_nose"],
    w=15.8,
    d=30.8,
    h=11.5,
    rotation_deg=59.0,
    part_of="tonearm.arm",
)
G("tonearm.arm_rest", "Arm rest", "arm_rest", (m(336.54), m(97.35)), ["tonearm.rest"], dia=12.48, h=14.98)

# ---- placement: loose pieces -------------------------------------------------------------------------------------------------------------
P.place(
    "lid",
    "lid",
    ph(185.0, "AB1+LM", None, 1),
    ph(CY, "AB1+LM", None, 1.5),
    H,
    shown=False,
    note="clipped on for transport; left off in the normal view",
)
P.place(
    "lid_slider",
    "lid.slider_l",
    ph(75.6, "AB1", None, 1),
    ph(258.5, "AB1", None, 1.5),
    ph(51.6, "AB1", None, 1),
    parent="lid",
    shown=False,
)
P.place(
    "lid_slider",
    "lid.slider_r",
    ph(294.4, "AB1", None, 1),
    ph(258.5, "AB1", None, 1.5),
    ph(51.6, "AB1", None, 1),
    mirror=True,
    parent="lid",
    shown=False,
)
for s, x in (("l", 85.24), ("r", 285.02)):
    P.place(
        "hinge_hook",
        f"lid.hook_{s}",
        m(x),
        est(5.0, "middle of the slot", 2),
        est(50.6, "just above the floor of the slot", 3),
        parent="lid",
        shown=False,
    )
P.place(
    "record",
    "accessory.record",
    PX,
    PY,
    ph(63.33, "AB2", None, 0.4),
    shown=False,
    note="supplied; lies on the slip mat when used",
)
P.place("usb_cable", "accessory.usb_cable", 460.0, 120.0, 0, shown=False, note="loose, beside the unit")

# ---- printing ------------------------------------------------------------------------------------------------------------------------------
INK, LV = "#1a1a1b", 0.02
say = lambda t, x0, y0, x1, y1, src="TP", **k: P.text(
    t, [x0, y0, x1, y1], src, color=k.pop("color", INK), level=k.pop("level", LV), **k
)
for t, a, b in (("33", 339.6, 342.4), ("45", 343.9, 346.7), ("78", 348.4, 351.2)):
    say(t, a, 113.9, b, 115.7)
P.print(
    "printed_dots",
    [340.3, 116.5, 350.0, 117.8],
    "TP",
    points=[[340.9, 117.1], [345.2, 117.2], [349.4, 117.25]],
    dot_mm=1.1,
    color=INK,
    level=LV,
)
say("PITCH", 342.0, 141.6, 348.5, 143.6)
say("TONE", 342.6, 169.6, 348.3, 171.5)
say("LO", 336.6, 187.1, 339.1, 188.7)
say("LO", 351.9, 187.1, 354.3, 188.7, note="the unit prints LO at both ends")
say("USB REC", 310.0, 169.7, 320.0, 171.6)
say("BLUETOOTH", 308.9, 196.2, 321.5, 198.0)
say("PAIRING", 310.8, 198.6, 319.6, 200.5)
say("AUX IN", 341.9, 197.7, 349.5, 199.5)
say("VOLUME", 341.0, 225.5, 350.3, 227.4)
say("PLAY/STOP", 308.9, 225.5, 321.2, 227.4)
for y in (160.2, 216.0, 244.0):
    P.print(
        "printed_lines",
        [336.6, y - 1, 354.0, y + 1],
        "TP",
        points=[[336.65, y, 338.55, y], [352.05, y, 353.95, y], [353.0, y - 0.95, 353.0, y + 0.95]],
        line_mm=0.35,
        color=INK,
        level=LV,
        note="minus on the left, plus on the right of the knob",
    )
P.print(
    "printed_lines",
    [336.6, 189.3, 354.0, 191.2],
    "TP",
    points=[[336.65, 190.2, 338.55, 190.2], [352.05, 190.2, 353.95, 190.2], [353.0, 189.25, 353.0, 191.15]],
    line_mm=0.35,
    color=INK,
    level=LV,
    note="minus and plus below LO",
)
P.print(
    "printed_path",
    [342.2, 138.6, 348.2, 141.0],
    "TP",
    points=R3([[342.4 + k * 0.28, 139.8 - 1.0 * math.sin(k / 20 * 4 * math.pi)] for k in range(21)]),
    line_mm=0.35,
    color=INK,
    level=LV,
    note="wave sign over PITCH",
)
P.print(
    "printed_arc",
    [312.6, 145.3, 317.0, 149.7],
    "TP",
    centre=[314.8, 147.5],
    r_outer=2.2,
    arcs=[dict(a0=35, a1=325, w0=0.45, w1=0.45)],
    color=INK,
    level=LV,
    note="power sign: ring open at the top",
)
P.print(
    "printed_path",
    [314.5, 144.9, 315.1, 147.4],
    "TP",
    points=[[314.8, 145.0], [314.8, 147.3]],
    line_mm=0.45,
    color=INK,
    level=LV,
    note="its stroke",
)
P.print(
    "printed_lines",
    [343.7, 165.6, 347.4, 168.7],
    "TP",
    points=[[344.2, 168.6, 344.2, 166.6], [345.55, 168.6, 345.55, 165.7], [346.9, 168.6, 346.9, 167.2]],
    line_mm=0.7,
    color=INK,
    level=LV,
    note="bars sign over TONE",
)
for y0, y1 in ((194.5, 196.7), (222.4, 224.6)):
    P.print(
        "printed_icon",
        [343.1, y0, 348.0, y1],
        "TP",
        outline=[[343.1, y1], [348.0, y0], [348.0, y1]],
        fill=True,
        color=INK,
        level=LV,
        note="rising wedge",
    )
P.print(
    "printed_lines",
    [313.0, 166.9, 317.0, 168.6],
    "TP",
    points=[
        [313.3, 167.75, 316.9, 167.75],
        [314.3, 167.75, 315.0, 167.05],
        [315.0, 167.05, 315.8, 167.05],
        [314.9, 167.75, 315.5, 168.4],
        [315.5, 168.4, 316.2, 168.4],
    ],
    line_mm=0.3,
    color=INK,
    level=LV,
    note="trident sign of USB, simplified",
)
P.brand([306.0, 8.0, 356.5, 16.0], "TP", "maker logo at the rear right of the deck", level=LV)
say("PORTABLE TURNTABLE SYSTEM", 306.8, 17.5, 345.9, 19.6)
for q, L in (
    (
        "S",
        [
            [15.9, 115.3],
            [17.7, 114.0],
            [18.4, 111.5],
            [18.3, 108.6],
            [16.9, 106.3],
            [14.9, 106.0],
            [13.4, 107.6],
            [12.4, 110.6],
            [11.4, 113.6],
            [9.7, 115.2],
            [7.8, 114.6],
            [6.6, 112.3],
            [6.6, 109.0],
            [7.3, 106.8],
            [9.0, 105.6],
        ],
    ),
    (
        "P",
        [
            [4.6, 119.4],
            [18.4, 119.4],
            [18.4, 125.2],
            [17.6, 127.2],
            [15.6, 128.3],
            [13.6, 128.3],
            [11.6, 127.2],
            [10.9, 125.2],
            [10.9, 121.4],
        ],
    ),
    ("i", [[4.6, 132.7], [15.5, 132.7]]),
    ("dot of the i", [[17.4, 132.7], [20.4, 132.7]]),
    ("N", [[4.6, 137.7], [20.4, 137.7], [4.6, 147.3], [20.4, 147.3]]),
):
    xs, ys = [a for a, _ in L], [b for _, b in L]
    P.print(
        "printed_path",
        [min(min(xs), 4.6), round(min(ys) - 2, 2), max(max(xs), 20.4), round(max(ys) + 2, 2)],
        "TP",
        points=L,
        line_mm=4.0,
        color=INK,
        level=LV,
        note=f"{q}: letter of the model name SPiN, y 103.8 to 149.3, x 4.6 to 20.4; turned by 90 degrees, tops to the right, read from the rear to the front. Plain heavy strokes here, not the maker's letter shapes",
    )
P.print(
    "printed_arc",
    [93.01, 42.82, 257.01, 206.82],
    "TP",
    centre=[175.01, 124.82],
    r_outer=82.0,
    arcs=[dict(a0=0, a1=360, w0=1.4, w1=1.4)],
    color="#8b8e90",
    level=4.91,
    note="grey ring on the slip mat",
)
P.brand([190.0, 119.0, 252.0, 129.5], "TP", "maker logo on the slip mat", level=4.91)
GREY = "#c9cbcc"
on = lambda t, y0, z0, y1, z1, s="right", **k: P.text(
    t,
    [y0, z0, y1, z1],
    "M9",
    face=s,
    color=GREY,
    note="lies on the socket panel, x 357.5" if s == "right" else "on the end wall",
    **k,
)
on("5V/2A", 58.1, 25.3, 63.5, 27.0)
on("POWER", 68.5, 25.3, 74.8, 27.0)
on("MASTER OUT", 86.9, 13.6, 98.2, 15.2)
on("HEADPHONES OUT", 122.0, 13.6, 137.6, 15.3)
on("USB REC", 154.1, 23.2, 161.7, 25.1)
P.print(
    "printed_arc",
    [127.5, 19.9, 132.0, 24.4],
    "M9",
    face="right",
    centre=[129.75, 21.9],
    r_outer=2.1,
    arcs=[dict(a0=270, a1=450, w0=0.4, w1=0.4)],
    color=GREY,
    note="headphone sign: bow",
)
P.print(
    "printed_lines",
    [127.5, 19.4, 132.0, 22.0],
    "M9",
    face="right",
    points=[[127.95, 19.6, 127.95, 21.9], [131.55, 19.6, 131.55, 21.9]],
    line_mm=0.9,
    color=GREY,
    note="headphone sign: two cups",
)
for y0, z0, y1, z1 in ((156.0, 26.0, 160.0, 28.0), (58.2, 20.6, 63.4, 23.1)):
    zc = (z0 + z1) / 2
    P.print(
        "printed_lines",
        [y0, z0, y1, z1],
        "M9",
        face="right",
        points=[
            [y0 + 0.2, zc, y1 - 0.2, zc],
            [y0 + 1.4, zc, y0 + 2.1, zc + 0.75],
            [y0 + 2.1, zc + 0.75, y0 + 3.0, zc + 0.75],
            [y0 + 1.9, zc, y0 + 2.5, zc - 0.75],
            [y0 + 2.5, zc - 0.75, y0 + 3.3, zc - 0.75],
        ],
        line_mm=0.3,
        color=GREY,
        note="trident sign of USB, simplified",
    )
P.print("printed_fill", [176.9, 23.4, 179.8, 25.2], "M9", face="right", corner_r=0.2, color=GREY, note="lock sign: body")
P.print(
    "printed_arc",
    [177.3, 24.4, 179.4, 26.6],
    "M9",
    face="right",
    centre=[178.35, 25.4],
    r_outer=1.05,
    arcs=[dict(a0=270, a1=450, w0=0.35, w1=0.35)],
    color=GREY,
    note="lock sign: bow",
)
on("AUX IN", 206.9, 34.0, 214.6, 36.2, "left")
P.brand([18.3, 32.6, 73.5, 41.0], "M9", "maker logo at the left end", face="left")
on("PORTABLE TURNTABLE SYSTEM", 19.3, 28.6, 61.6, 31.0, "left")
P.brand([128.0, 24.0, 238.0, 44.0], "B24", "maker name moulded in the rear wall", face="rear")

# ---- pictures and cameras ----------------------------------------------------------------------------------------------------------------
import json

for k, f, n in (
    ("AB3", "work/cam-ab3.json", None),
    ("PP", "work/cam-pp.json", None),
    ("AB2", "work/cam-ab2.json", "nearly the same view as PP; fewer marks found"),
    ("BA", "work/cam-ba.json", "marks read by hand"),
    ("FR", "work/cam-fr.json", "marks read by hand"),
    ("B12", "work/cam-b12.json", "real photo, marks read by hand; good for the right end"),
    ("AB9", "work/cam-ab9.json", "marks read by hand; lid open, record on the platter"),
):
    if os.path.exists(f"{P.raw}/{f}"):
        P.camera_file(k, f, None, n)
P.gaps = [
    "No straight picture of the front, the rear or the underside was found: front and rear come from the end drawings and from pictures at an angle, the underside from the drawing and two real photos at an angle.",
    "The FCC filing (inside photos) stands behind a bot check and was left alone; the inside was not measured. No listing of a used unit was found.",
    "Shops that refused our tool (juno, thomann, zzounds, perfectcircuit, idjnow, hhv, deejay.de, musicstore) were left alone; larger real photos may exist there.",
    "Lid: +-2 mm, rear third +-3. A free fit gives 99 mm total height, the shape here is held to the published 95.",
    "Feet and speaker slots follow the real unit; the drawing shows other places and another pattern.",
    "Wall thickness, platter well, speaker, recess depths and the depth of the case screws are estimates.",
    "Cartridge and stylus: no picture with a scale; the tip is hidden in the pocket in every picture of the parked arm.",
    "The drawing shows a coil-like line near the arm base that no photo shows; it is left out.",
    "Real photos show the deck lighter than the maker pictures (#d9dad8 against #a6aaad); the colour here is the maker's.",
    "Parked arm: the drawing shows the tube level, every picture shows the head sunk into its pocket. The arm is leaned by 4.0 degrees and set 1 mm lower here (AB2 gives 3.5 degrees and 1.2 mm, FR 4.8 degrees): height of the head +-2.5 mm. In AB2 the arm also stands 2.6 degrees further out than in the drawing and in TP.",
    "Hinge hooks of the lid: only their edges are visible; shape is an estimate.",
    "Text of the rating label could not be read.",
]
P.brief = dict(
    summary="Battery-powered portable turntable of 370 x 260 mm: light grey deck on a boat-shaped black lower case, belt-driven platter of 185 mm, straight black arm with fixed head parked over a slanted pocket, slanted crossfader at the front left, hand opening through the front, speaker in the left end, all sockets in the right end. The black lid is a loose piece.",
    start_from="The portable numark-pt01-scratch is the nearest finished packet for the order of work only; no piece was taken over. Case, plates, arm and lid follow the profiles here.",
    new_shapes=[
        "Boat-shaped lower case with 45 degree corners whose cut runs on as a strip round the bottom.",
        "Grey deck with four wedge-shaped sunk fields and a fine sunk frame round the controls.",
        "Two mirror-image slanted plates, one with the crossfader and its tall blade cap.",
        "Low arm: threaded brass post, drum with a disc on top, wedge-shaped tail, straight tube, flat hood turned by 30 degrees with a square finger lift.",
        "Clear insert in the slanted head pocket and a clear front on the cartridge.",
        "Speaker panel with seven slots and two ribs.",
        "Cushion-shaped lid with hand opening and two grey sliders.",
    ],
)
P.play = [
    "PLAY/STOP starts and stops the platter; it turns clockwise seen from above.",
    "The arm turns about its brass post; parked, it leans down by about 4 degrees into its pocket; lift the head by its finger lift first.",
    "The crossfader slides along the slanted slot, 21.7 mm to each side of the middle.",
    "The speed switch slides 33 - 45 - 78; PITCH changes the speed by 20 per cent.",
    "A twelve-inch record is wider than the platter and reaches over the slanted plates.",
]
if __name__ == "__main__":
    P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
