"""Roland SP-404MKII packet (creative sampler with 17 pads, 2021).
Run:  MEASURE_KIT=<kit folder> python3 packet.py [out folder]      (needs the private raw folder; see sources.json)

How the numbers were read. Eight Thomann photos of one unit were solved together (3,900 shared marks, and the 20 white label frames under the pads
as a regular grid; 0.4 px mean error). That gave the panel its own flat frame. Its scale comes from the published 177.5 x 275.8 mm. Everything
on the panel was read on the straight photo laid flat in that frame; places are in plan (y seen from straight above). Pieces that stand higher than
the panel look shifted in that photo; ap() takes them back to their true place.
Heights and walls: the maker's front, rear and end pictures look straight on but were taken from close by (0.6 to 0.9 m). They are NOT flat views.
Each has its own camera here (FRO, REA, SID), solved against marks of the flat frame; a pixel is read on the plane it lies on."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "roland-sp-404mkii"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- sources --------------------------------------------------------------------------------------------------------------
S = lambda k, f, t, **kw: P.source(k, f, title=t, **kw)
P.source(
    "SPEC",
    url="https://www.roland.com/global/products/sp-404mk2/specs/",
    kind="page",
    title="Maker specification page: size, weight, sockets, display, power",
)
P.source(
    "SHOP", url="https://thomann.de/dk/roland_sp_404mkii.htm", kind="page", title="Shop page with the straight and angled photos"
)
S("TOP", "thomann_17975577.jpg", "Thomann photo straight from above, lit, 3,000 x 4,612 px, 15 px per mm", tag="photo", tol=0.15)
S("REARP", "thomann_17975562.jpg", "Thomann photo, rear straight, 3,000 px")
S("FRONTP", "thomann_17975567.jpg", "Thomann photo, front straight, 3,000 px")
S("BOT", "thomann_17975607.jpg", "Thomann photo straight from below, 3,000 x 4,206 px", tag="photo", tol=0.4)
S("KNB", "thomann_17975572.jpg", "Thomann close view of knobs, display and effect keys, 3,000 px")
S("OBR", "thomann_17975582.jpg", "Thomann photo from the front right, 3,000 px")
S("OBL", "thomann_17975587.jpg", "Thomann photo from the front left, 3,000 px")
S("LOW", "thomann_17975602.jpg", "Thomann photo, low from the front right, 3,000 px")
S("RAB", "thomann_17975612.jpg", "Thomann photo from behind, high, 3,000 px")
S("FRA", "thomann_17975617.jpg", "Thomann photo from the front, high, 3,000 px")
S("PSU", "thomann_17975593.jpg", "Thomann photo with the adaptor, 3,000 px")
S("LOW2", "thomann_17975592.jpg", "Thomann photo, low from the right, 3,000 px")
S("MTOP", "sp-404mkii_-_1.jpg", "Maker picture from straight above, 2,472 px", tag="photo", tol=0.25)
S("MANG", "sp-404mkii_-_0.jpg", "Maker picture from the front right, 2,488 px")
S("REAR", "sp-404mkii_-_4.jpg", "Maker picture, rear straight on, from 0.6 m, 2,472 px", tag="photo", tol=0.25)
S("FRONT", "sp-404mkii_-_2.jpg", "Maker picture, front straight on, from 0.6 m, 2,464 px", tag="photo", tol=0.3)
S("SIDE", "sp-404mkii_-_3.jpg", "Maker picture, right end straight on, from 0.65 m, 2,488 px", tag="photo", tol=0.4)
S("PREP1", "roland_Prep-1-scaled.jpg", "Maker how-to photo: faceplate being lifted off, 2,560 px")
S("PREP2", "roland_Prep-2-scaled.jpg", "Maker how-to photo: unit without its faceplate, 2,560 px")
S("PREP4", "roland_Prep-4-scaled.jpg", "Maker how-to photo: the four faceplate screws in a hand")
S("PREP6", "roland_Prep-6-scaled.jpg", "Maker how-to photo: hex key in a faceplate screw")
S("PLATE", "roland_3-scaled.jpg", "Maker how-to photo: a bare faceplate lying on its own")
S("RESC", "roland_rescrew-IMG_1425-scaled.jpg", "Maker how-to photo: screwing the faceplate on")
S(
    "BDISP",
    "bonedo_Roland_SP-404_MKII_B_03_Display-2048x1365.jpg",
    "bonedo test unit: knobs, display ring and effect keys, close, 2,048 px",
)
S("BPAD", "bonedo_Roland_SP-404_MKII_B_06_Pads-2048x1229.jpg", "bonedo test unit: pads, close")
S("BBACK", "bonedo_Roland_SP-404_MKII_B_05_Back-2048x1229.jpg", "bonedo test unit, rear")
S("BSIDE", "bonedo_Roland_SP-404_MKII_B_05_Back_Side-2048x1229.jpg", "bonedo test unit, left end")
S("BFRONT", "bonedo_Roland_SP-404_MKII_B_05_front.-2048x1229.jpg", "bonedo test unit, front from above")
S("USD", "imageflux_IMG20261124161954.jpg", "Used unit: SD card slot in its dish, close")
S("UFR", "imageflux_IMG20261124161942.jpg", "Used unit: front sockets, close")
S("URE", "imageflux_IMG20261124161947.jpg", "Used unit: rear, close")
S("UKNB", "imageflux_IMG20261124161933.jpg", "Used unit: knobs, glass and effect keys unlit")
S("UKEY", "imageflux_IMG20261124161935.jpg", "Used unit: keys unlit")
S("UPAD", "imageflux_IMG20261124161938.jpg", "Used unit: pads unlit, two faceplate screws")
S("UBAT", "imageflux_IMG20261124162003.jpg", "Used unit: battery bay open, six cells")
S("ULAB", "imageflux_IMG20261124162015.jpg", "Used unit: type field and feet, close")
S("UDOOR", "imageflux_IMG_20261221_160541.jpg", "Used unit: battery door beside the unit")
S("UDC", "imageflux_IMG_20261015_150529.jpg", "Used unit: DC IN, power switch and USB-C, close")
S("ULEFT", "imageflux_IMG_20261221_160521.jpg", "Used unit, left end")
S("UJACK", "imageflux_IMG_20261015_150532.jpg", "Used unit: line sockets and lock slot, close")
S("COVER", "bigcommerce_1757624477847__81482.1757624686.webp", "Spare battery cover 5100074899, outside")
S("MLIT", "marktplaats_21064b9a-636f-45f7-843e-e951f11d43ea.jpg", "Used unit lit orange, yellow, red and green")

JS = "TOP+KNB+OBR+OBL+LOW+RAB+FRA"
T_ = lambda v, how=None, tol=0.15: photo(v, "TOP", how, tol)


def X_(v, src, how=None, tol=0.3):
    return photo(v, src, how, tol)


# ---- frame ----------------------------------------------------------------------------------------------------------------
W0, D0, ZR, ZF = 177.5, 275.8, 55.6, 41.8
TH = math.degrees(math.atan2(ZR - ZF, D0))
CT, ST = math.cos(math.radians(TH)), math.sin(math.radians(TH))
CX = W0 / 2
zt = lambda y: ZR - (ZR - ZF) * y / D0
CAMX, CAMY, CAMH = 97.8, 117.1, 596.0


def ap(x, y, h):
    """a place read on the flat photo TOP (as if it lay on the panel) -> its true place in plan, h mm above the panel"""
    k = 1 - h / CAMH
    return round(CAMX + (x - CAMX) * k, 2), round(CAMY + (y - CAMY) * k, 2)


R2 = lambda L: [round(float(v), 2) for v in L]
# pixel readings of the ruled crops of TOP: left crops start at x -1, right ones at x 87; 16.3 px per mm
CROP = dict(
    g1=(-1, 169.333),
    g2=(87, 169.333),
    g3=(-1, 104.333),
    g4=(87, 104.333),
    g5=(-1, 217.333),
    g6=(87, 217.333),
    g7=(-1, 44.333),
    g8=(87, 44.333),
    g9=(-1, -5),
    g10=(87, -5),
)
gx = lambda g, u: CROP[g][0] + (u - 34) / 16.304
gy = lambda g, v: CROP[g][1] + (v - 26) / 16.304


def bx(g, u0, v0, u1, v1, h=0, g1=None):
    a, b = (gx(g, u0), gy(g, v0)), (gx(g1 or g, u1), gy(g, v1))
    if h:
        a, b = ap(*a, h), ap(*b, h)
    return R2([*a, *b])


# cameras of the maker's three straight-on pictures: (x from the left, y from the rear, z above the desk, 1) -> pixel. They stand 0.6 to 0.65 m away
FRO = [
    [9.58600391, -1.53136063, 0.0457000378, 427.514982],
    [0.0419761821, -1.73317027, -9.45795673, 1570.34175],
    [4.56176139e-05, -0.00114110592, 4.35831707e-05, 1],
]
REA = [
    [-13.9686087, 2.07240782, 0.0236678921, 2475.47375],
    [-0.00318042374, 2.18178783, -13.9462261, 1722.30848],
    [-5.93733219e-07, 0.00161994914, 1.65985092e-05, 1],
]
SID = [
    [-2.24754345, -6.99070428, -0.0961292562, 2332.07736],
    [-1.30288743, 0.0969732929, -7.16489516, 1461.78245],
    [-0.00121879953, 6.94828072e-05, -4.85738651e-05, 1],
]


def hit(M, u, v, n, b):
    """the point that a pixel shows on the plane n . (x, y, z) = b"""
    A = [[M[k][i] - q * M[2][i] for i in range(3)] + [q * M[2][3] - M[k][3]] for k, q in ((0, u), (1, v))] + [[*n, b]]
    det = (
        lambda a: a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
        - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
        + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
    )
    d = det(A)
    return [det([[q[3] if i == j else q[i] for i in range(3)] for q in A]) / d for j in range(3)]


# upright and leaning walls: y at the height z
SX = 176.0  # the right end where its lower edges lie
sd = lambda u, v, x=SX: R2(hit(SID, u, v, (1, 0, 0), x)[1:])
YR, ZRP, KRP = 6.0, 17.2, 0.062  # rear panel: about square to the top
yr = lambda z: YR + (z - ZRP) * KRP
BEND = (267.8, 27.2)  # the front panel bends along this level line (y, z)
KU, KL = (273.9 - 267.8) / (39.1 - 27.2), (267.8 - 261.3) / (27.2 - 8.0)
yf = lambda z: BEND[0] + (z - BEND[1]) * (KU if z > BEND[1] else KL)
TR, TU, TL = [math.degrees(math.atan(k)) for k in (KRP, KU, KL)]
rq = lambda u, v: hit(REA, u, v, (0, 1, -KRP), YR - ZRP * KRP)
fq = lambda u, v, k=None: hit(FRO, u, v, (0, 1, -(k or KL)), BEND[0] - BEND[1] * (k or KL))
XR, XF = 0.3, 0.2  # what the two pictures read too far left: rear and front marks against TOP, RAB and FRA
rx = lambda u, v=1375: rq(u, v)[0] + XR
rz = lambda v, u=1234: rq(u, v)[2]
fx = lambda u, v=1322: fq(u, v, KU if v < 1217 else KL)[0] + XF
fz = lambda v, u=1233: fq(u, v, KU if v < 1217 else KL)[2]
# underside photo, seen from below with the rear edge up: px -> x as on the top, y in plan
by = lambda v: 14.3 + (v - 190) / 15.6
bxx = lambda u, v: 88.75 - (u - (1502 + (v - 190) * 40 / 3840)) / 15.8

W, D = pub(W0, "SPEC"), pub(D0, "SPEC")
H = X_(
    ZR,
    "SIDE+REAR+FRONT",
    "rear edge of the top above the desk: 55.55 +-0.22, three maker pictures solved together with their desk line",
    0.4,
)
FOOT = X_(2.2, "FRONT+REAR+SIDE", "how far the feet stand out of the bottom: 2.17 +-0.12, same solve", 0.4)
P.slope(
    [(0, H), (D, X_(ZF, "SIDE+REAR+FRONT", "front edge of the top above the desk, from the lean of 2.86 degrees", 0.5))],
    "SIDE",
    "the whole top is one flat face; lean 2.86 degrees (2.85 +-0.05 in the solve of the three maker pictures)",
)
P.identity = dict(
    brand="Roland",
    model="SP-404MKII",
    maker="Roland Corporation",
    category="pad-controller (creative sampler)",
    year_released=pub(2021, "SHOP", "not stated on the pages read; see gaps", 0),
    status="current",
    made_in="Malaysia (type field of the unit in BOT)",
    colours=["black with dark grey metallic faceplate"],
    naming="The type field says SP-404MK2, the print SP-404MKII",
)
P.identity["year_released"] = est(
    2021,
    "the maker put its own how-to pictures of this unit online in 2021/10 (picture addresses); no page that was read states the year",
    1,
)
CASE, PLATEC, KEYC, PADC, KNOBC, WHITE, AMBER = "#1d1e21", "#55545b", "#222327", "#26262b", "#1f2024", "#f2f3f5", "#ff9a5c"
KNH = 15.5
KTOP = round(zt(33.35 - 5.9) + KNH * CT, 1)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=X_(1.2, "TOP", "the corners in plan are cut: see silhouette in dims of upper_case", 0.5),
    published=dict(
        width_mm=W, depth_mm=D, height_mm=pub(70.5, "SPEC", "with the knobs"), weight_kg=pub(1.1, "SPEC", "without the adaptor")
    ),
    measured=dict(
        lean_deg=X_(round(TH, 2), "SIDE+REAR+FRONT", None, 0.1),
        front_edge_above_desk_mm=X_(ZF, "SIDE+REAR+FRONT", None, 0.5),
        knob_top_above_desk_mm=X_(KTOP, "SIDE+REAR+FRONT", "rear rim of the knob tops", 0.5),
    ),
    feet=dict(
        count=4,
        size_mm=[31.0, 15.7],
        centres_mm=[
            R2([bxx(730, 432), by(432)]),
            R2([bxx(2283, 437), by(437)]),
            R2([bxx(780, 3802), by(3802)]),
            R2([bxx(2308, 3785), by(3785)]),
        ],
        note="oblong rubber feet, both ends round, small diamond pattern",
    ),
    engine=dict(
        body_color=CASE,
        face_color=PLATEC,
        top_color=PLATEC,
        legend_color=WHITE,
        legend_dim_color="#8a8a90",
        top_roughness=0.5,
        top_metalness=0.35,
        glass_color="#0b0b0d",
        wall_color=CASE,
    ),
)


def rr(w, d, r, x=0, y=0, n=6):
    return [
        [
            round(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / n)), 3),
            round(y + sy_ * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / n)), 3),
        ]
        for sx, sy_, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


def stadium(w, d, x=0, y=0):
    return rr(w, d, d / 2 - 0.01, x, y, 12)


AX = [0, round(ST, 5), round(CT, 5)]


def L(v, n, u=0.0):
    """panel frame (u from the middle, v down the panel from the rear edge, n above it) -> own axes of the case pieces (middle of the plan, desk)"""
    return [u, round(v * CT + n * ST - D0 / 2, 3), round(ZR - v * ST + n * CT, 3)]


def own(pts):
    return [[round(y - D0 / 2, 2), z] for y, z in pts]


# ---- case -----------------------------------------------------------------------------------------------------------------
SPL = [
    [251.2, 18.85],
    sd(1500, 1336),
    sd(1545, 1328),
    sd(1600, 1298),
    sd(1640, 1273),
    sd(1680, 1267),
    [9.6, 37.4],
]  # split line, front to rear
YL = lambda z: round(
    D0 - 0.15 - (ZF - z) * 0.418, 2
)  # the leaning front face of the front frame: it falls back 0.42 mm for every mm down
UP = (
    [
        [0.35, round(zt(0.35), 2)],
        [D0 - 0.15, round(zt(D0 - 0.15), 2)],
        [YL(38.1), 38.1],
        [YL(28.6), 28.6],
        [266.6, 20.5],
        [266.2, 19.2],
        [265.5, 18.4],
        [262.8, 18.4],
    ]
    + SPL
    + [[2.3, 38.4], [1.67, 46.3], [1.14, 51.8]]
)  # end view of the upper case
LO = (
    [[3.5, 37.3]]
    + [[a, round(b - 0.9, 2)] for a, b in SPL[::-1]]
    + [[264.7, 17.0], [262.1, 9.7], [258.9, 2.2], [14.8, 2.2], [5.4, 11.1], [4.56, 25.9]]
)  # end view of the lower case
LIP = (
    [[8.0, round(SPL[-1][1] + 0.04, 2)]] + [[a, round(b - 0.04, 2)] for a, b in SPL[::-1]] + [[261.8, 18.35]]
)  # step behind the split line, closes the gap between the frames
LIP = LIP + [[a, round(b - 3, 2)] for a, b in LIP[::-1]]
SEC_U = [
    [-76.7, 0],
    [76.7, 0],
    [83.75, -3.6],
    [84.6, -4.6],
    [88.75, -24.8],
    [-88.75, -24.8],
    [-84.6, -4.6],
    [-83.75, -3.6],
]  # square to the panel: u, n
SEC_I = [[-75.9, -4], [75.9, -4], [82.6, -4.6], [83.2, -5.2], [87.35, -24.8], [-87.35, -24.8], [-83.2, -5.2], [-82.6, -4.6]]
AP_L = [
    sd(2387, 1190),
    sd(2360, 1197),
    sd(1650, 1233),
    sd(1610, 1246),
    sd(1545, 1288),
    sd(1500, 1298),
    sd(180, 1368),
    sd(150, 1362),
    sd(137, 1348),
]  # lower edge of the bent side of the faceplate
PLY0, PLY1 = 7.95, 267.7
FRI = [
    [268.7, 62],
    [268.7, 42.1],
    [266.65, 38.5],
    [261.3, 24.2],
    [261.3, 5],
    [277, 5],
    [277, 62],
]  # front frame: its inner edge leans like its face
lean = dict(d=700, at=L(D0 / 2, 0), axis=AX)
sec = lambda pts: dict(pts=pts, **lean)
strip = lambda y0, y1: own([[y0, 5], [y0, 62], [y1, 62], [y1, 5]])
RIM_R = [
    R2([rx(u, v), rz(v, u)])
    for u, v in ((190, 985), (100, 1032), (85, 1200), (133, 1524), (2338, 1524), (2394, 1200), (2372, 1034), (2280, 987))
]
RIM_F = [
    R2([fx(u, v), fz(v, u)])
    for u, v in ((200, 1051), (110, 1095), (80, 1350), (118, 1482), (2354, 1482), (2397, 1350), (2354, 1095), (2266, 1051))
]
RPY = round(yr(27), 2)


def leaf(k, y0, z0):
    c = math.hypot(1, k)
    return dict(
        up=[0, k / c, 1 / c], out=[1 / c, -k / c], y0=y0, z0=z0, c=c
    )  # a leaning wall that faces the player: its own up, its outward direction (y, z)


LFU, LFL, LFR = leaf(KU, *BEND), leaf(KL, *BEND), leaf(KRP, YR, ZRP)


def on_leaf(f, rim, d, off, **kw):
    """outline (x, z) on a leaning wall -> a slab of thickness d, its middle off mm in front of the wall (y grows to the player)"""
    return dict(
        pts=[R2([a - CX, (b - f["z0"]) * f["c"]]) for a, b in rim],
        d=d,
        at=[0, round(f["y0"] - D0 / 2 + off * f["out"][0], 3), round(f["z0"] + off * f["out"][1], 3)],
        axis=[round(v, 5) for v in f["up"]],
        **kw,
    )


def split_rim(rim, z):
    """the front outline in two: above and below the bend"""
    out = [[], []]
    for i, a in enumerate(rim):
        b = rim[(i + 1) % len(rim)]
        out[0 if a[1] > z else 1].append(a)
        if (a[1] - z) * (b[1] - z) < 0:
            m = R2([a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]), z])
            out[0].append(m)
            out[1].append(m)
    return out


RIM_U, RIM_L = split_rim(RIM_F, BEND[1])
CUT_R = on_leaf(LFR, RIM_R, 9.5, -3.25, cut=True)  # 1.5 mm behind the face of the field to 8 mm in front of it
CUT_F = [on_leaf(LFU, RIM_U, 9.5, 3.25, cut=True), on_leaf(LFL, RIM_L, 9.5, 3.25, cut=True)]
band = AP_L[::-1] + [[PLY0, 40.0]]
P.part(
    "upper_case",
    "Upper case",
    "chassis",
    dict(
        w=W,
        d=D,
        h=X_(round(ZR - 18.4, 1), "SIDE+FRA", "from the rear top edge to the lowest point of its edge at the front", 0.5),
    ),
    dims=dict(
        end_view_y_z=UP,
        section_square_to_panel_u_n=SEC_U,
        flat_top_half_width=T_(76.7, "bevel starts", 0.4),
        bevel=[X_(7.0, "FRONT+REAR", None, 0.5), X_(3.2, "FRONT+REAR", None, 0.4)],
        corner_cut_in_plan=[T_(8.5, None, 0.5), T_(1.6, None, 0.3)],
        rear_frame_y=[T_(0.35), T_(7.1)],
        front_frame_y=[T_(268.7), T_(275.65)],
        front_face_lean_deg=X_(
            22.7,
            "FRA+OBR+OBL+SIDE",
            "the front face of the front frame falls back 0.42 mm for every mm down; from y 275.65 at the top edge to y 266.3 to 266.9 at the low corners (z 18.4), which are seen in FRA, OBR and OBL",
            1.0,
        ),
        front_low_corners_x=[X_(0.2, "FRA+OBL", None, 0.4), X_(177.2, "FRA+OBR", None, 0.4)],
        gap_to_faceplate=T_(0.9, "black line", 0.2),
        rear_recess_depth=X_(4.5, "RAB+REAR", "field behind the outer face of the rear frame, half way up", 0.8),
        front_recess_depth=[X_(0.6, "FRONT+FRA", "at the top of the field", 0.5), X_(1.7, "FRONT+FRA", "at the bend", 0.6)],
        split_gap=X_(0.9, "SIDE+REAR", None, 0.3),
    ),
    profile=dict(
        what="octagon seen from the front, wedge seen from the end; a thick frame at the rear and at the front, between them a bed one sheet lower for the faceplate",
        c="photo",
        src="SIDE+REAR+FRONT+TOP",
        tol=0.6,
        base="desk",
        y0="middle of the plan",
        solids=[
            dict(side=own(UP), w=190, within=sec(SEC_I)),
            dict(side=strip(-1, 7.1), w=190, within=[dict(side=own(UP), w=190), sec(SEC_U)]),
            dict(side=own(FRI), w=190, within=[dict(side=own(UP), w=190), sec(SEC_U)]),
            dict(
                side=own([[a, b - 0.5] for a, b in band[:-1]] + [[7.0, 40.5], [7.0, 5], [262.5, 5], [262.5, 24.6]]),
                w=190,
                within=[dict(side=own(UP), w=190), sec(SEC_U)],
            ),
            CUT_R,
            *CUT_F,
        ],
    ),
    material="ABS (est)",
    colour=CASE,
    finish="the two frames: coarse leather-like grain, matt; the bed under the faceplate: smooth glossy black (PREP2)",
    mount="on the lower case, seven screws from below",
    detail=[
        "the faceplate lies in the bed; its surface is level with both frames, a black line of 0.9 mm runs round it",
        "under the faceplate (PREP2): four brass inserts for its screws near the corners, four more black cross-head screws, all key openings with raised collars, small windows with green board seen through them at both sides",
        "the edge of the case follows the edge of the faceplate 3.4 mm lower and makes the same S step one third from the rear",
        "rear frame and front frame have corners cut in plan and bevelled",
    ],
    refs=[
        ("SIDE", "end outline"),
        ("REAR", "octagon, rear frame"),
        ("FRONT", "octagon, front frame"),
        ("TOP", "frames from above"),
        ("PREP2", "the case without the faceplate"),
        ("BSIDE", "real unit, left end"),
    ],
    build=[
        "Extrude the octagon section along the panel (it leans 2.86 degrees), cut it with the end outline. The front face is NOT upright: only its top edge reaches y 275.65, all below falls back 0.42 mm per mm, so from above (FRA, OBR, OBL) the front wall is hidden under the lip. Then, round the outer edges 0.6 mm.",
        "Sink the bed for the faceplate by its sheet thickness; leave the frames 6.75 mm deep in plan at the rear and front.",
        "Sink the rear field and the two front planes inside their frames. Give the frames a coarse grain, the bed none.",
    ],
    unknown=["wall thickness"],
)
_sd = [sd(1985, v, 174.7) for v in (1315, 1347)]
SDY, SDZ = round((_sd[0][0] + _sd[1][0]) / 2, 2), round((_sd[0][1] + _sd[1][1]) / 2, 2)
FAC_F = [[-88.6, -24.8], [88.6, -24.8], [83.7, -40.5], [80.3, -51.0], [-80.3, -51.0], [-83.7, -40.5]]
FAC_R = [[-86.8, -17.6], [86.8, -17.6], [81.9, -45.0], [76.9, -53.5], [-76.9, -53.5], [-81.9, -45.0]]


def fac(y):
    """section of the lower case where the split line makes its S step: its widest line follows the split line"""
    a = next((p, q) for p, q in zip(SPL[::-1], SPL[::-1][1:]) if p[0] <= y <= q[0])
    z = a[0][1] + (a[1][1] - a[0][1]) * (y - a[0][0]) / (a[1][0] - a[0][0])
    n = z - zt(y)
    h = 84.6 + (88.75 - 84.6) * (-4.6 - n) / 20.2 - 0.12
    q = [[round(h, 2), round(n, 2)], [82.8, -42.5], [78.6, -51.8]]
    return [[-85.0, -8.0], [85.0, -8.0]] + q + [[-a, b] for a, b in q[::-1]]


STEP = [
    SPL[-2][0],
    SPL[-3][0],
    SPL[-4][0],
    round((SPL[-4][0] + SPL[-5][0]) / 2, 1),
    SPL[-5][0],
    SPL[-6][0],
]  # slices of the S step
P.part(
    "lower_case",
    "Lower case",
    "chassis",
    dict(
        w=X_(177.0, "REAR+FRONT", None, 0.5),
        d=X_(261.2, "SIDE", "y 3.5 to 264.7", 0.6),
        h=X_(35.1, "SIDE", "rear edge to the flat bottom", 0.5),
    ),
    dims=dict(
        end_view_y_z=LO,
        section_front_u_n=FAC_F,
        section_rear_u_n=FAC_R,
        facets_meet_at_y=X_(84, "SIDE", "fine slanting crease in the end wall", 4),
        flat_bottom=dict(
            y0=X_(14.8, "SIDE+BOT", None, 0.6),
            y1=X_(258.9, "SIDE+BOT+FRA", "hidden under the lip in FRA", 0.6),
            w_rear=X_(153.8, "REAR", "156.5 in BOT", 1.5),
            w_front=X_(160.6, "FRONT", None, 1.5),
        ),
        sd_dish="shallow dish round the card slot, y 41 to 86, its floor about 1 mm deep (est)",
        screw_hole_dia=X_(9.5, "BOT", None, 0.3),
    ),
    profile=dict(
        what="tray with walls that lean in downward; the rear lower edge has a wide bevel",
        c="photo",
        src="SIDE+REAR+FRONT+BOT",
        tol=0.8,
        base="desk",
        y0="middle of the plan",
        solids=[
            *[
                dict(
                    side=own([[a - 0.05, 1], [a - 0.05, 40], [b, 40], [b, 1]]),
                    w=190,
                    within=[dict(side=own(LO), w=190), sec(fac(a))],
                )
                for a, b in zip(STEP, STEP[1:])
            ],
            dict(
                side=own([[STEP[-1], 1], [STEP[-1], 40], [270, 40], [270, 1]]),
                w=190,
                within=[dict(side=own(LO), w=190), sec([[-85.4, -9.0], [85.4, -9.0]] + FAC_F[1:] + FAC_F[:1])],
            ),
            dict(
                side=own([[-1, 1], [-1, 40], [STEP[0], 40], [STEP[0], 1]]), w=190, within=[dict(side=own(LO), w=190), sec(FAC_R)]
            ),
            CUT_R,
            *CUT_F,
            dict(side=own(LIP), w=172.0),
        ]
        + [
            dict(cyl=[9.5, 12], at=[round(bxx(u, v) - CX, 2), round(by(v) - D0 / 2, 2), 1.0], cut=True)
            for u, v in ((365, 415), (2645, 420), (365, 2520), (2685, 2510), (1757, 3255), (390, 3855), (2690, 3830))
        ]
        + [
            dict(box=[95.9, 64.6, 1.6], r=0.8, at=[round(bxx(1535, 2397) - CX, 2), round(by(2397) - D0 / 2, 2), 1.2], cut=True),
            dict(box=[24.7, 12.9, 6], r=1.0, at=[round(bxx(1540, 3000) - CX, 2), round(by(3000) - D0 / 2, 2), 1.2], cut=True),
            dict(box=[12, 26.0, 3.7], r=0.6, at=[83.5, round(SDY - D0 / 2, 2), round(SDZ - 1.85, 2)], cut=True),
        ],
    ),
    material="ABS (est)",
    colour="#1b1c1f",
    finish="even fine grain, matt; the type field and the plate in the battery door are smooth and glossy",
    mount="seven screws in round holes of 9.5 mm",
    detail=[
        "a step 2.5 mm behind the outer wall closes the split line, so it reads as a black line; only at the two frames (last 7 mm at each end) does light pass through it (SIDE)",
        "seven deep round holes for the screws",
        "a sunk frame lies round the battery door; it is deepest at the rear and runs out toward the front",
        "at the right end a shallow dish with the SD card slot and an embossed card sign (blank zone)",
        "outer edges of the bottom are rounded by about 1.5 mm at the corners",
    ],
    refs=[
        ("BOT", "straight from below"),
        ("SIDE", "end outline and crease"),
        ("REAR", "rear lower bevel"),
        ("USD", "dish and card slot, real unit"),
        ("LOW2", "right wall"),
        ("ULEFT", "left wall"),
        ("UBAT", "bay open"),
    ],
    build=[
        "Loft the rear section into the front section along the S step (y 86.7 to 106.8): the widest line of the lower case follows the split line down; the two facets meet in a fine slanting crease. Here the loft is given as five slices.",
        "Cut the rear lower edge with the wide bevel from (y 5.4, z 11.1) to (y 14.8, z 2.2).",
        "Drill the seven holes 12 mm deep or more; dark inside.",
    ],
    unknown=["wall thickness", "depth of the dish round the card slot: an estimate", "inner ribs"],
)
P.part(
    "rear_panel",
    "Rear panel field",
    "panel",
    dict(
        w=X_(round(max(a for a, _ in RIM_R) - min(a for a, _ in RIM_R), 1), "REAR", "widest", 0.5),
        hgt=X_(round(RIM_R[0][1] - RIM_R[3][1], 1), "REAR", None, 0.5),
        h=est(1.5, "only its face is visible", 0.6),
    ),
    look=dict(type="panel"),
    dims=dict(
        plane=dict(y_at_z=[[round(yr(z), 2), z] for z in (10, 27, 44)], tilt_deg=round(-TR, 1)),
        note="the field leans 3.5 degrees: its top stands deeper, about square to the top",
    ),
    profile=dict(
        what="octagon field inside the rear frame, leaning 3.5 degrees",
        c="photo",
        src="REAR+RAB",
        tol=0.6,
        base="desk",
        y0="middle of the plan",
        solids=[on_leaf(LFR, RIM_R, 1.5, 0.75)],
    ),
    material="ABS (est)",
    colour="#1e1f22",
    finish="fine grain, matt",
    mount="part of the case; drawn as its own piece because it lies deeper than the frame",
    refs=[("REAR", "straight"), ("BBACK", "real unit"), ("URE", "real unit, close"), ("RAB", "from behind, high")],
    build=["Inset the octagon in the rear frame by 4.5 mm, with a small step 1 mm wide round it."],
    unknown=[],
)
P.part(
    "front_panel",
    "Front panel field",
    "panel",
    dict(
        w=X_(round(max(a for a, _ in RIM_F) - min(a for a, _ in RIM_F), 1), "FRONT", "widest", 0.5),
        hgt=X_(round(RIM_F[0][1] - RIM_F[3][1], 1), "FRONT", None, 0.6),
        h=est(1.5, "only its face is visible", 0.6),
    ),
    look=dict(type="panel"),
    dims=dict(
        upper_plane=dict(y_z=[[273.9, 39.1], list(BEND)], lean_from_upright_deg=X_(round(TU, 1), "FRONT+FRA+BOT", None, 3)),
        lower_plane=dict(y_z=[list(BEND), [261.3, 8.0]], lean_from_upright_deg=X_(round(TL, 1), "FRONT+FRA+BOT", None, 3)),
        bend_line_z=X_(BEND[1], "FRONT", None, 0.6),
        frame_width=X_(2.75, "FRONT", None, 0.3),
    ),
    profile=dict(
        what="octagon field inside the front frame, two leaning planes that meet in a level line 27.2 mm above the desk; both fall back toward the bottom and stay behind the lip when seen from above",
        c="photo",
        src="FRONT+FRA+BOT",
        tol=0.8,
        base="desk",
        y0="middle of the plan",
        solids=[on_leaf(LFU, RIM_U, 1.5, -0.75), on_leaf(LFL, RIM_L, 1.5, -0.75)],
    ),
    material="ABS (est)",
    colour="#1c1d20",
    finish="fine grain, matt",
    mount="part of the case",
    detail=[
        "level bend line at z 27.2 across the whole width (FRONT, y px 1217)",
        "sockets, knob and switch sit on the lower plane and lean with it; in FRA only the tips of the GAIN knob and of the MIC/GUITAR switch look out under the lip",
        "words PHONES, GAIN, MIN, MAX, MIC/GUITAR, INPUT are raised 0.3 mm (est) in the same black, not printed",
    ],
    refs=[("FRONT", "straight"), ("FRONTP", "real unit"), ("UFR", "real unit, close"), ("BFRONT", "real unit from above")],
    build=[
        "Build it as two planes that meet at z 27.2: from y 273.9 at z 39.1 to y 267.8 at z 27.2, then to y 261.3 at z 8.0 (+-0.8)."
    ],
)

# ---- faceplate -------------------------------------------------------------------------------------------------------------
SH = 1.0
P.part(
    "top_cover",
    "Faceplate, flat field",
    "plate",
    dict(
        w=T_(153.4, "between the two bends", 0.5),
        d=T_(round(PLY1 - PLY0, 2), "y 7.95 to 267.7 in plan", 0.2),
        h=est(SH, "sheet edge in PREP1 and PLATE looks about 1 mm thick", 0.3),
    ),
    dims=dict(
        corner_r=0.4,
        outline="seen from above the plate narrows at its four corners: from x 12 to x 6 its rear edge falls back by 1.3 mm and its front edge by 2.6 mm",
        screw_hole_dia=est(3.6, "hidden under the screw heads", 0.4),
    ),
    look=dict(type="plate"),
    material="sheet metal (PREP1, PLATE), painted",
    colour=PLATEC,
    finish="dark grey metallic paint, fine even grain, half matt; #6c6b76 in studio light, #46464e turned away",
    mount="four hex socket screws into brass inserts; made to be changed by the user",
    printed="white: all words, frames and tabs of top_panel",
    detail=[
        "one bent sheet with faceplate_sides: flat field, bevel, bent side aprons",
        "its openings: one long slot for the knob bar, one large opening for display and effect keys, 23 key openings, 20 pad openings, one round one for the encoder",
    ],
    refs=[
        ("TOP", "straight from above"),
        ("MTOP", "maker picture"),
        ("PREP1", "the sheet being lifted off"),
        ("PLATE", "a bare plate (green edition), same openings"),
        ("BDISP", "grain and edges"),
        ("UPAD", "real unit"),
    ],
    build=[
        "Cut every opening from assembly.json, corner radius 1.4 mm for keys and 2 mm for pads; break the edges by 0.1 mm.",
        "Join with faceplate_sides, inner bend radius about 1 mm.",
        "Metallic grey, roughness 0.5, very fine noise bump.",
    ],
    unknown=["exact sheet thickness"],
)
SHL = [[-76.7, 0], [-83.75, -3.6], [-84.6, -4.6], [-88.75, -24.8], [-87.75, -24.8], [-83.6, -5.0], [-82.9, -4.4], [-76.4, -1.0]]
APR = own([[PLY0, 62], [PLY1, 62]] + [[267.7, 42.2]] + AP_L[::-1])
P.part(
    "faceplate_sides",
    "Faceplate, bent sides",
    "panel",
    dict(
        w=W,
        d=T_(259.75, None, 0.3),
        h=X_(23.2, "SIDE", "height of the side at the front, square to the panel; 15.2 in the rear third", 0.5),
    ),
    look=dict(type="panel"),
    dims=dict(
        section_u_n=SHL[:5],
        lower_edge_y_z=AP_L,
        height_rear=X_(15.2, "SIDE", None, 0.4),
        height_front=X_(23.2, "SIDE", None, 0.5),
        step_y=[X_(90.1, "SIDE", None, 0.5), X_(106.8, "SIDE", None, 0.5)],
        corner_r_lower=X_(3.0, "SIDE", None, 0.8),
    ),
    profile=dict(
        what="both sides of the faceplate: 7 mm wide bevel, then a wall that leans out; lower edge with an S step",
        c="photo",
        src="SIDE+FRONT+REAR+LOW2",
        tol=0.6,
        base="desk",
        y0="middle of the plan",
        solids=[dict(side=APR, w=190, within=sec(SHL)), dict(side=APR, w=190, within=sec([[-a, b] for a, b in SHL]))],
    ),
    material="same sheet as the flat field",
    colour=PLATEC,
    finish="as the flat field; the bevel shines lighter",
    mount="one piece with top_cover",
    refs=[
        ("SIDE", "right side straight"),
        ("PREP1", "side seen from inside"),
        ("LOW", "right side"),
        ("BSIDE", "left side, real unit"),
        ("MANG", "bevel and step"),
    ],
    build=["Extrude the section along the panel, cut the lower edge with lower_edge_y_z, round its two lower corners 3 mm."],
    unknown=["whether the lower edge is folded"],
)
P.part(
    "faceplate_screw",
    "Faceplate screw",
    "screw",
    dict(dia=T_(5.95, "mean of four, 5.92 to 5.98", 0.1), h=X_(1.7, "FRONT+SIDE+REAR", None, 0.25)),
    dims=dict(hex_socket=T_(2.1, "across flats", 0.25), hint="sizes fit an M3 button head screw with a 2 mm hex socket (est)"),
    profile=dict(
        what="low round button head with a hex socket",
        c="photo",
        src="TOP+FRONT",
        tol=0.25,
        base="panel",
        solids=[
            dict(rz=[[0, 0], [2.97, 0], [2.97, 0.35], [2.6, 0.95], [1.9, 1.5], [1.2, 1.7], [0, 1.7]]),
            dict(
                xy=[
                    [round(1.2 * math.cos(math.radians(60 * i + 30)), 3), round(1.2 * math.sin(math.radians(60 * i + 30)), 3)]
                    for i in range(6)
                ],
                h=2,
                at=[0, 0, 0.6],
                cut=True,
            ),
        ],
    ),
    material="steel, nickel plated (est)",
    colour="#c9c6bd",
    finish="polished, bright",
    refs=[
        ("TOP", "straight"),
        ("UPAD", "two of them"),
        ("PREP4", "all four in a hand: short thread"),
        ("PREP6", "hex key"),
        ("FRONT", "head from the side"),
    ],
    build=["Button head, bright metal, hex socket dark inside."],
)

# ---- knob bar, display island -----------------------------------------------------------------------------------------------
BARH, ISLH, RINGH, FXH, KH, PH = 1.3, 1.5, 4.2, 3.45, 1.8, 2.1
KX = [33.2, 70.3, 107.35, 144.4]
KY = 33.35
BX, BY = (21.5 + 156.2) / 2, (21.3 + 45.0) / 2
P.part(
    "knob_bar",
    "Knob bar",
    "bezel",
    dict(w=T_(134.7, None, 0.2), d=T_(23.7, None, 0.2), h=X_(BARH, "SIDE", "above the panel", 0.4)),
    dims=dict(well_dia=T_(19.3, None, 0.3), valley_w=T_(12.4, None, 0.5), valley_depth=est(0.7, "shadow in TOP and FRA", 0.4)),
    profile=dict(
        what="long bar with round ends, a flat valley between the knobs and a round well for each",
        c="photo",
        src="TOP+SIDE+FRA",
        tol=0.3,
        base="panel",
        solids=[
            dict(inset=[[0, 0], [0, 0.7], [0.8, BARH]], w=134.7, d=23.7, r=11.8),
            dict(box=[111, 12.4, 2], r=0.3, at=[0, 0, BARH - 0.7], cut=True),
        ]
        + [dict(cyl=[19.3, 4], at=[round(x - BX, 2), round(KY - BY, 2), 0.2], cut=True) for x in KX],
    ),
    material="ABS (est)",
    colour="#24252a",
    finish="fine leather grain like the frames",
    mount="part of the upper case; stands through the slot of the faceplate",
    refs=[
        ("TOP", "straight"),
        ("KNB", "close"),
        ("BDISP", "close, real unit"),
        ("UKNB", "real unit, unlit"),
        ("FRA", "valley between the knobs"),
        ("PREP2", "without the faceplate"),
    ],
    build=[
        "Stadium 134.7 x 23.7, edge bevelled inward by 0.8 mm.",
        "Sink the valley, then the four wells; the wells are deep black.",
    ],
    unknown=["depth of the wells"],
)
IX, IY = 88.75, 82.05
half = [
    (22.4, 82.05),
    (22.75, 76),
    (23.6, 71),
    (25.0, 66.5),
    (27.0, 61.8),
    (29.0, 58.0),
    (30.1, 56.2),
    (31.6, 55.45),
    (69.8, 54.2),
]
isl = (
    half
    + [(177.5 - a, b) for a, b in half[::-1]]
    + [(177.5 - a, 164.1 - b) for a, b in half[1:]]
    + [(a, 164.1 - b) for a, b in half[::-1][:-1]]
)
ISL = [R2([a - IX, b - IY]) for a, b in isl]
quad = dict(
    filter_drive=[(33.7, 59.1), (54.3, 59.2), (49.8, 71.5), (29.4, 71.5)],
    resonator=[(27.7, 75.8), (48.6, 75.8), (48.5, 88.1), (28.3, 88.3)],
    delay=[(29.2, 92.3), (49.5, 92.3), (54.3, 104.4), (34.0, 104.6)],
    isolator=[(123.4, 59.3), (143.7, 59.3), (148.6, 71.6), (128.2, 71.7)],
    djfx_looper=[(129.2, 76.0), (149.8, 76.0), (149.9, 88.2), (129.2, 88.2)],
    mfx=[(128.6, 92.5), (148.7, 92.6), (143.6, 104.5), (123.3, 104.5)],
)
QT = {k: [ap(*q, FXH) for q in v] for k, v in quad.items()}


def grown(q, e):
    """the four-sided outline moved outward by e on every side, corners rounded a little"""
    n = len(q)
    out = []
    area = sum(q[i][0] * q[(i + 1) % n][1] - q[(i + 1) % n][0] * q[i][1] for i in range(n))
    sg = 1 if area > 0 else -1
    for i in range(n):
        a, b, c = q[i - 1], q[i], q[(i + 1) % n]

        def nrm(p, r):
            l = math.hypot(r[0] - p[0], r[1] - p[1])
            return (sg * (r[1] - p[1]) / l, -sg * (r[0] - p[0]) / l)

        n1, n2 = nrm(a, b), nrm(b, c)
        k = 1 + n1[0] * n2[0] + n1[1] * n2[1]
        out.append((b[0] + e * (n1[0] + n2[0]) / k, b[1] + e * (n1[1] + n2[1]) / k))
    return out


def soft(q, r, n=5):
    """corners of a polygon rounded: each corner is replaced by a curve that starts r before it"""
    out = []
    for i in range(len(q)):
        a, b, c = q[i - 1], q[i], q[(i + 1) % len(q)]
        p = []
        for o in (a, c):
            l = math.hypot(o[0] - b[0], o[1] - b[1])
            p.append((b[0] + (o[0] - b[0]) * r / l, b[1] + (o[1] - b[1]) * r / l))
        out += [
            (
                (1 - t) ** 2 * p[0][0] + 2 * t * (1 - t) * b[0] + t * t * p[1][0],
                (1 - t) ** 2 * p[0][1] + 2 * t * (1 - t) * b[1] + t * t * p[1][1],
            )
            for t in (j / n for j in range(n + 1))
        ]
    return out


mid = lambda q: (
    round((min(a for a, _ in q) + max(a for a, _ in q)) / 2, 2),
    round((min(b for _, b in q) + max(b for _, b in q)) / 2, 2),
)
rel = lambda q, c: [[round(a - c[0], 3), round(b - c[1], 3)] for a, b in q]
RING = [
    [29.0, 0],
    [33.4, 0],
    [33.4, 1.5],
    [33.0, 3.2],
    [32.3, 4.0],
    [31.6, 4.2],
    [30.2, 4.05],
    [29.3, 3.7],
    [28.95, 3.2],
    [28.95, 0],
    [29.0, 0],
]
P.part(
    "display_island",
    "Display island with ring",
    "bezel",
    dict(
        w=T_(132.7, None, 0.2),
        d=T_(67.0, "over the ring; 53.2 without it", 0.3),
        h=X_(RINGH, "SIDE", "top of the ring above the panel", 0.5),
    ),
    dims=dict(
        island_h=X_(ISLH, "SIDE", "flat wings above the panel", 0.4),
        ring_outer_dia=T_(66.8, None, 0.4),
        ring_inner_dia=T_(57.9, None, 0.3),
        groove="fine line between ring and wings at radius 33",
        key_well_gap=T_(1.1, "round each effect key", 0.25),
    ),
    profile=dict(
        what="two flat wings that taper to straight ends with a bow, and a higher round ring in the middle; six wells for the effect keys",
        c="photo",
        src="TOP+SIDE+KNB",
        tol=0.4,
        base="panel",
        solids=[dict(xy=ISL, h=ISLH), dict(cyl=[66.8, 1.5]), dict(cyl=[57.9, 9], at=[0, 0, 0.15], cut=True)]
        + [dict(xy=rel(soft(grown(q, 1.1), 2.0), (IX, IY)), h=5, at=[0, 0, 0.2], cut=True) for q in QT.values()]
        + [dict(rz=RING)],
    ),
    material="ABS (est)",
    colour="#212226",
    finish="fine leather grain; the inner wall of the ring is smooth",
    mount="part of the upper case; stands through the faceplate",
    refs=[
        ("TOP", "straight"),
        ("KNB", "close"),
        ("BDISP", "close, real unit"),
        ("UKNB", "unlit, real unit"),
        ("SIDE", "height"),
        ("OBL", "from the left"),
    ],
    build=[
        "Outline 132.7 mm wide, wings 1.5 mm high with a small bevel at the edge.",
        "Turn the ring from profile RING: outer wall rounds over into a top that falls slightly to the glass.",
        "Cut the six wells with 1.1 mm air round every key.",
    ],
    unknown=["height of the ring +-0.5"],
)
P.part(
    "display_glass",
    "Round display glass",
    "lens",
    dict(dia=T_(57.7, None, 0.3), h=est(0.8, "only its face is visible", 0.4)),
    look=dict(type="lens"),
    profile=dict(
        what="flat disc",
        c="est",
        src="KNB",
        tol=0.6,
        base="its rear face",
        solids=[dict(cyl=[57.7, 0.8], colour="#0b0b0d", alpha=0.35)],
    ),
    material="clear acrylic (est), black behind it except the display window",
    colour="#0b0b0d",
    finish="high gloss; purple reflection at some angles (UKNB)",
    refs=[("KNB", "close, lit"), ("UKNB", "unlit"), ("BDISP", "edge of the glass"), ("TOP", "straight")],
    build=["Disc under the ring top, front face about 0.9 mm below it."],
    unknown=["depth below the ring: estimate", "glass or acrylic"],
)
P.part(
    "oled",
    "OLED display",
    "display",
    dict(
        w=T_(56.8, "as seen through the round window: the left and right ends are hidden by the ring", 0.6),
        d=T_(28.4, None, 0.3),
        h=est(0.3, "light plane only", 0.2),
    ),
    look=dict(type="display"),
    dims=dict(
        opening_dia=T_(57.9, "the window goes down through the faceplate", 0.3),
        pixels="128 x 64 (counted from the dot size in TOP: 0.44 mm pitch, 28.4 mm for 64 rows)",
        image_level=X_(-0.7, JS, "the picture lies 0.5 to 1.2 mm below the panel surface", 0.4),
    ),
    light=dict(colour="#eef3ff", where="white dots on black"),
    material="OLED behind the glass",
    colour="#07070a",
    finish="black when off, a little lighter than the black round it",
    refs=[
        ("TOP", "delete page"),
        ("KNB", "delete page, close"),
        ("BDISP", "wave page"),
        ("MLIT", "tempo 90"),
        ("MTOP", "tempo 84"),
    ],
    build=["Emission texture 128 x 64 dots, 0.44 mm pitch, clipped by the round window."],
    unknown=["true width: the ends are never visible"],
)

# ---- knobs -----------------------------------------------------------------------------------------------------------------
KRZ = [[0, 0.3], [7.6, 0.3], [7.6, 0.8], [6.2, KNH - 0.6], [6.05, KNH - 0.2], [5.75, KNH], [0, KNH]]
P.part(
    "knob",
    "Knob",
    "knob",
    dict(
        dia=X_(15.2, "REAR+FRONT+TOP", "at the foot", 0.4),
        h=X_(
            KNH,
            "SIDE+REAR+FRONT+KNB",
            "above the panel: 15.5 +-0.2 in the three maker pictures, 15.5 in the joint solve of the eight photos",
            0.4,
        ),
        top_dia=X_(11.95, JS, "flat top: 11.98 joint solve, 11.9 TOP", 0.15),
    ),
    look=dict(type="knob", style="pointer", cap_color=KNOBC, body_color=KNOBC, pointer_color=WHITE),
    dims=dict(
        opening_dia=T_(19.3, "well in the bar", 0.3),
        pointer_w=X_(1.1, "REAR+TOP", None, 0.15),
        pointer_len_top=T_(3.9, "from 2.1 mm off the middle to the rim, then down the whole side", 0.3),
    ),
    profile=dict(
        kind="revolve",
        rz=KRZ,
        base="panel",
        c="photo",
        src="SIDE+REAR+FRONT",
        tol=0.3,
        solids=[
            dict(rz=KRZ),
            dict(
                pts=[[-0.55, 0.8], [0.55, 0.8], [0.55, KNH + 0.05], [-0.55, KNH + 0.05]],
                d=8,
                at=[0, -5.9, 0],
                within=dict(rz=[[r + 0.07, z] for r, z in KRZ[1:-1]] + [[2.1, KNH + 0.05], [2.1, 0], [7.6, 0]]),
                colour=WHITE,
            ),
        ],
    ),
    material="hard plastic with a soft matt skin (est)",
    colour=KNOBC,
    finish="matt, smooth cone without flutes; thin shine on the top edge",
    motion=dict(kind="rotate", axis="z", range_deg=X_(300, "TOP", "dots at 150 degrees left and right of the rear", 4)),
    mount="push fit (est)",
    detail=[
        "plain cone, round flat top, edge rounded 0.4 mm",
        "white pointer 1.1 mm wide, level with the surface, on the top and down the side",
    ],
    refs=[
        ("REAR", "cone from the side with pointer"),
        ("KNB", "four knobs close"),
        ("SIDE", "height"),
        ("BDISP", "real unit"),
        ("UKNB", "real unit"),
        ("TOP", "straight"),
    ],
    build=[
        "Revolve the profile, inlay the pointer.",
        "Set the pointer as you like; in TOP it stands at about 150 degrees (maximum).",
    ],
    unknown=["shaft"],
)
ENH = 12.0
ERZ = [[0, -0.5], [6.1, -0.5], [6.05, 0.5], [5.0, ENH - 0.7], [4.75, ENH - 0.2], [4.4, ENH], [0, ENH]]
P.part(
    "encoder",
    "Value encoder with push",
    "encoder",
    dict(
        dia=X_(12.1, "SIDE+TOP", "at the foot", 0.4),
        h=X_(ENH, "SIDE+REAR+FRONT", "11.9 +-0.2 in the three maker pictures", 0.4),
        top_dia=X_(9.6, "TOP+SIDE", None, 0.3),
    ),
    look=dict(type="encoder", cap_color=KNOBC),
    dims=dict(opening_dia=T_(13.7, None, 0.25)),
    profile=dict(kind="revolve", rz=ERZ, base="panel", c="photo", src="SIDE+TOP", tol=0.35),
    material="plastic",
    colour=KNOBC,
    finish="matt, smooth cone, no pointer",
    motion=dict(
        kind="rotate", axis="z", range_deg=est(360, "endless: no marks at its place", 0), push_mm=est(0.5, "not measured", 0.3)
    ),
    refs=[("KNB", "close"), ("SIDE", "outline"), ("TOP", "straight"), ("OBR", "from the right")],
    build=["Revolve the profile; round the top edge 0.5 mm."],
    unknown=["travel"],
)

# ---- keys and pads -----------------------------------------------------------------------------------------------------------
PUSH = dict(kind="press", axis="z", travel_mm=est(0.6, "not measured", 0.4))


def rubber(w, d, h, r):
    return dict(
        what="rounded box, upright sides, soft top edge",
        c="photo",
        src="TOP+KNB",
        tol=0.2,
        base="panel",
        solids=[dict(inset=[[0, -3], [0, h - 0.5], [0.12, h - 0.22], [0.45, h]], w=w, d=d, r=r)],
    )


KEYR = dict(
    material="silicone rubber or soft-coated plastic, black, words let light through",
    colour=KEYC,
    finish="matt, takes dust",
    motion=PUSH,
)
P.part(
    "key_wide",
    "Wide key",
    "button",
    dict(w=T_(12.4, "14 keys", 0.1), d=T_(8.12, None, 0.1), h=X_(KH, JS, "1.75 to 1.8 in the joint solve", 0.15)),
    look=dict(type="button", cap_color=KEYC),
    dims=dict(
        opening_w=T_(14.08, "mean of 14, 13.99 to 14.12", 0.08),
        opening_d=T_(9.75, None, 0.12),
        opening_corner_r=T_(1.5, None, 0.3),
        corner_r=T_(1.0, None, 0.3),
    ),
    profile=rubber(12.4, 8.12, KH, 1.0),
    light=dict(colour=AMBER, where="words; REC and RESAMPLE have a lit field with dark words"),
    refs=[("TOP", "straight"), ("UKEY", "unlit, real unit"), ("BDISP", "real unit, angle"), ("KNB", "close"), ("MLIT", "lit")],
    build=["Rounded box with a soft edge of 0.45 mm.", "Words as light windows level with the surface."],
    unknown=["travel"],
    **KEYR,
)
P.part(
    "key_small",
    "Small key",
    "button",
    dict(w=T_(8.45, "8 keys", 0.12), d=T_(8.12, None, 0.1), h=X_(KH, JS, "as the wide keys", 0.25)),
    look=dict(type="button", cap_color=KEYC),
    dims=dict(
        opening_w=T_(10.11, "mean of 8, 10.05 to 10.16", 0.08),
        opening_d=T_(9.75, None, 0.12),
        opening_corner_r=T_(1.5, None, 0.3),
        corner_r=T_(1.0, None, 0.3),
    ),
    profile=rubber(8.45, 8.12, KH, 1.0),
    light=dict(colour=AMBER, where="words; bank keys have a lit field with dark letters"),
    refs=[("TOP", "straight"), ("UKEY", "unlit, real unit"), ("KNB", "close"), ("MLIT", "lit")],
    build=["As key_wide, narrower."],
    unknown=["travel"],
    **KEYR,
)
P.part(
    "key_del",
    "DEL key",
    "button",
    dict(w=T_(8.3, None, 0.25), d=T_(8.1, None, 0.15), h=X_(1.75, JS, None, 0.3)),
    look=dict(type="button", cap_color=KEYC),
    dims=dict(
        opening_w=T_(14.96, None, 0.12),
        opening_d=T_(9.76, None, 0.12),
        opening_corner_r=T_(0.5, None, 0.2),
        corner_r=T_(1.0, None, 0.3),
    ),
    profile=rubber(8.3, 8.1, 1.75, 1.0),
    light=dict(colour="#ffd400", where="word"),
    refs=[("TOP", "straight"), ("KNB", "between its two guards"), ("UKEY", "unlit")],
    build=["Key between two guard ribs in one shared opening."],
    unknown=["travel"],
    **KEYR,
)
P.part(
    "del_guard",
    "Guard rib of the DEL key",
    "other",
    dict(
        w=T_(1.2, None, 0.3),
        d=T_(9.0, None, 0.3),
        h=est(2.2, "stands about as high as the key or a little higher in KNB and BDISP", 0.5),
    ),
    profile=dict(
        what="upright rib with a rounded top",
        c="est",
        src="KNB",
        tol=0.5,
        base="panel",
        solids=[dict(inset=[[0, -4], [0, 1.9], [0.25, 2.2]], w=1.2, d=9.0, r=0.3)],
    ),
    material="ABS (est)",
    colour="#1b1c1f",
    finish="smooth, half gloss",
    mount="part of the upper case",
    refs=[("KNB", "both ribs"), ("TOP", "straight"), ("BDISP", "from the front left"), ("FRA", "from the front")],
    build=["Two ribs, one at each side of DEL."],
)
FXN = dict(
    filter_drive="FILTER+DRIVE", resonator="RESONATOR", delay="DELAY", isolator="ISOLATOR", djfx_looper="DJFX LOOPER", mfx="MFX"
)
FXC = {}
for k, q in QT.items():
    c = FXC[k] = mid(q)
    a, b = [max(p[i] for p in q) - min(p[i] for p in q) for i in (0, 1)]
    w1, w2 = rel(soft(q, 1.1), c), rel(soft(grown(q, -0.35), 1.0), c)
    P.part(
        "fx_" + k,
        f"Effect key {FXN[k]}",
        "button",
        dict(
            w=T_(round(a, 2), "over all", 0.2),
            d=T_(round(b, 2), None, 0.2),
            h=X_(FXH, JS + "+SIDE", "3.44 to 3.48 in the joint solve, 3.4 end picture", 0.25),
        ),
        look=dict(type="button", cap_color=KEYC),
        dims=dict(
            opening_w=T_(round(a + 2.2, 2), "well in the island, 1.1 mm air all round", 0.3),
            opening_d=T_(round(b + 2.2, 2), None, 0.3),
            corners=[R2(p) for p in q],
            corner_r=T_(1.0, None, 0.3),
        ),
        profile=dict(
            what="four-sided key that follows the bow of the island",
            c="photo",
            src="TOP+KNB",
            tol=0.2,
            base="panel",
            solids=[dict(xy=w1, h=FXH - 0.35 + 1, at=[0, 0, -1]), dict(xy=w2, h=0.35, at=[0, 0, FXH - 0.35])],
        ),
        light=dict(colour=AMBER, where="word"),
        refs=[("TOP", "straight"), ("KNB", "close"), ("BDISP", "real unit"), ("UKNB", "unlit")],
        build=["Extrude the outline in dims.corners, top edge rounded 0.45 mm."],
        unknown=["travel"],
        **KEYR,
    )
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=T_(20.8, "20 pads, alike within 0.1", 0.1), d=T_(17.4, None, 0.12), h=X_(PH, JS, "2.05 to 2.1 in the joint solve", 0.2)
    ),
    look=dict(type="performance_pad", corner_r=1.3, cap_color=PADC),
    dims=dict(
        opening_w=T_(22.45, "mean of 20, 22.40 to 22.63", 0.08),
        opening_d=T_(18.82, "mean of 15, 18.78 to 18.89", 0.06),
        opening_corner_r=T_(2.0, None, 0.3),
        corner_r=T_(1.3, None, 0.3),
        pitch=[T_(27.63, None, 0.05), T_(23.97, None, 0.05)],
    ),
    profile=rubber(20.8, 17.4, PH, 1.3),
    material="silicone rubber, black, number and sign let light through",
    colour=PADC,
    finish="matt, smooth, soft; takes dust",
    motion=PUSH,
    light=dict(colour="#ff2f8f", where="number and small framed sign, any colour; pink in TOP"),
    detail=["number upper right, small framed sign lower left, both light windows", "flat top; a soft shine along the edges"],
    refs=[
        ("TOP", "straight"),
        ("BPAD", "real unit, close"),
        ("UPAD", "unlit, real unit"),
        ("MLIT", "orange and green"),
        ("FRONT", "height from the front"),
    ],
    build=[
        "Rounded box 20.8 x 17.4, top edge rounded 0.45 mm.",
        "A lit pad throws a thin glow of its colour round the number, none on the panel.",
    ],
    unknown=["travel", "hardness"],
    mount="one rubber mat through the openings (est)",
)


# ---- sockets ----------------------------------------------------------------------------------------------------------------
def tube(R, r, h, deep, nose=0.4):
    return [
        dict(rz=[[r, -deep], [R, -deep], [R, h - nose], [R - nose, h], [r + 0.9, h], [r, h - 0.8], [r, -deep]]),
        dict(cyl=[2 * r + 0.4, 0.5], at=[0, 0, -deep], colour="#050506"),
    ]


def socket(id, name, dia, hole, h, src, refs, std=None, **kw):
    P.part(
        id,
        name,
        "socket",
        dict(dia=dia, protrude=h),
        look=dict(type="socket", style=kw.pop("style", "jack")),
        dims=dict(hole_dia=hole, **kw.pop("dims", {})),
        profile=kw.pop("profile"),
        material=kw.pop("material", "black plastic"),
        colour="#19191b",
        finish=kw.pop("finish", "smooth, half gloss"),
        standard=std,
        refs=refs,
        build=kw.pop("build", ["Round nose in a round hole of the case, black air gap round it."]),
        mount="on the board behind the wall (est)",
        unknown=["depth inside"],
    )


socket(
    "jack_635_rear",
    "6.35 mm socket, rear",
    X_(10.65, "REAR", "nose", 0.25),
    X_(12.4, "REAR", "hole in the wall", 0.3),
    est(0.3, "about level with the panel", 0.5),
    "REAR",
    [("REAR", "four of them, straight"), ("UJACK", "real unit, close"), ("URE", "real unit")],
    "jack-6.35",
    profile=dict(
        what="tube nose",
        c="photo",
        src="REAR",
        tol=0.3,
        base="rear panel",
        solids=[dict(cyl=[12.4, 0.05], colour="#060607")] + tube(5.32, 3.2, 0.3, 8),
    ),
)
socket(
    "jack_635_front",
    "6.35 mm socket, front",
    X_(10.4, "FRONT", "nose", 0.3),
    X_(11.8, "FRONT", "hole in the wall", 0.3),
    est(0.5, "stands a little out of the front, seen from below in BOT", 0.6),
    "FRONT",
    [("FRONT", "two of them, straight"), ("UFR", "real unit, close"), ("BFRONT", "real unit")],
    "jack-6.35",
    profile=dict(
        what="tube nose",
        c="photo",
        src="FRONT",
        tol=0.3,
        base="front panel",
        solids=[dict(cyl=[11.8, 0.05], colour="#060607")] + tube(5.2, 3.2, 0.5, 8),
    ),
)
socket(
    "jack_35_front",
    "3.5 mm phones socket",
    X_(6.8, "FRONT", "nose", 0.3),
    X_(7.9, "FRONT", None, 0.3),
    est(0.3, "as the large ones", 0.5),
    "FRONT",
    [("FRONT", "straight"), ("UFR", "real unit, close")],
    "jack-3.5",
    dims=dict(dish_dia=X_(12.1, "FRONT", "shallow round dish round it", 0.3)),
    profile=dict(
        what="tube nose in a shallow round dish",
        c="photo",
        src="FRONT",
        tol=0.3,
        base="front panel",
        solids=[dict(cyl=[7.9, 0.05], colour="#060607")] + tube(3.4, 1.78, 0.3, 7, 0.3),
    ),
)
socket(
    "jack_35_rear",
    "3.5 mm MIDI socket",
    X_(7.0, "REAR", "nose", 0.3),
    X_(8.2, "REAR", None, 0.3),
    est(0.3, "as the large ones", 0.5),
    "REAR",
    [("REAR", "two of them, straight"), ("UDC", "real unit, close"), ("URE", "real unit")],
    "jack-3.5",
    profile=dict(
        what="tube nose",
        c="photo",
        src="REAR",
        tol=0.3,
        base="rear panel",
        solids=[dict(cyl=[8.2, 0.05], colour="#060607")] + tube(3.5, 1.78, 0.3, 7, 0.3),
    ),
)
P.part(
    "dc_in",
    "DC socket",
    "socket",
    dict(
        w=X_(9.0, "REAR", "black block", 0.25),
        hgt=X_(11.0, "REAR", None, 0.3),
        protrude=est(0.0, "level with the panel or a little deeper", 0.5),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        opening=[X_(10.1, "REAR", None, 0.25), X_(11.9, "REAR", None, 0.25)],
        bore_dia=X_(6.2, "REAR", None, 0.25),
        pin_dia=X_(1.9, "REAR", "bright pin", 0.4),
    ),
    profile=dict(
        what="black block with a round bore and a bright pin",
        c="photo",
        src="REAR",
        tol=0.3,
        base="rear panel",
        solids=[
            dict(xy=rr(10.1, 11.9, 0.3), h=0.04, colour="#060607"),
            dict(box=[9.0, 11.0, 9], r=0.4, at=[0, 0, -8.9]),
            dict(cyl=[6.2, 9], at=[0, 0.3, -8.5], cut=True),
            dict(cyl=[1.9, 7.5], at=[0, 0.3, -8.4], colour="#c8c4ba", metal=True),
        ],
    ),
    material="black plastic, nickel pin",
    colour="#1c1c1e",
    finish="smooth",
    standard="dc-barrel-5.5x2.1",
    refs=[("REAR", "straight"), ("UDC", "real unit, close"), ("URE", "real unit")],
    build=["Block in a square hole with a thin gap; the plug type 5.5 x 2.1 mm is not stated: read off the picture."],
    unknown=["depth"],
    mount="on the board (est)",
)
P.part(
    "usb_c",
    "USB Type-C socket",
    "socket",
    dict(
        w=X_(9.2, "REAR", None, 0.25), hgt=X_(3.4, "REAR", None, 0.2), protrude=est(-0.8, "lies at the bottom of its dish", 0.5)
    ),
    look=dict(type="socket", style="usb_c"),
    dims=dict(
        dish=[X_(15.6, "REAR", None, 0.3), X_(9.5, "REAR", None, 0.3)],
        dish_depth=est(0.9, "light on its rim in REAR and UDC", 0.4),
    ),
    profile=dict(
        what="metal shell in an oval dish",
        c="photo",
        src="REAR",
        tol=0.3,
        base="rear panel",
        solids=[
            dict(xy=stadium(15.6, 9.5), h=0.05, colour="#141416"),
            dict(xy=stadium(9.2, 3.4), h=0.25, colour="#8b8b8e", metal=True),
            dict(xy=stadium(8.4, 2.6), h=0.3, colour="#070708"),
            dict(box=[6.7, 0.7, 0.33], colour="#1b1b1d"),
        ],
    ),
    material="steel shell, black tongue",
    colour="#8b8b8e",
    finish="metal",
    standard="usb-c-receptacle",
    refs=[("REAR", "straight"), ("UDC", "real unit, close"), ("URE", "real unit")],
    build=["Cut the oval dish 0.9 mm deep into the panel, floor smooth, then the socket."],
    unknown=["depth of the dish"],
    mount="on the board (est)",
)


def slider(id, name, w, h_, sw, shx, src, refs, out, knob):
    P.part(
        id,
        name,
        "switch",
        dict(w=w, hgt=h_, protrude=out),
        look=dict(type="switch", style="slide"),
        dims=dict(cap_w=sw, travel=est(round(float(w) - float(sw) - 1.6, 1), "length of the slot less the cap", 0.6)),
        profile=dict(
            what="slide switch in a sunk slot; its ribbed cap stands out of the wall",
            c="photo",
            src=src,
            tol=0.3,
            base="panel",
            solids=[
                dict(xy=rr(float(w), float(h_), 0.3), h=0.05, colour="#0a0a0b"),
                dict(box=[float(sw), knob, float(out) - 0.3], r=0.2, at=[shx, 0, 0], colour="#2a2a2d"),
            ]
            + [
                dict(
                    box=[0.45, knob, float(out)],
                    at=[round(shx - float(sw) / 2 + 0.55 + i * (float(sw) - 1.1) / 4, 2), 0, 0],
                    colour="#3a3a3e",
                )
                for i in range(5)
            ],
        ),
        material="black plastic",
        colour="#2a2a2d",
        finish="smooth, five ribs that shine",
        motion=dict(
            kind="slide", axis="x", travel_mm=est(round(float(w) - float(sw) - 1.6, 1), "length of the slot less the cap", 0.6)
        ),
        refs=refs,
        build=["Slot in the wall, floor 1.5 mm deep (est), ribbed cap at one end."],
        unknown=["depth"],
        mount="on the board (est)",
    )


slider(
    "power_switch",
    "Power switch",
    X_(11.3, "REAR", None, 0.25),
    X_(6.2, "REAR", None, 0.25),
    X_(4.6, "REAR", "ribbed cap", 0.25),
    1.95,
    "REAR",
    [("REAR", "straight, in OFF"), ("UDC", "real unit, close"), ("URE", "real unit")],
    X_(3.3, "RAB+REAR", "the cap stands out this far", 0.5),
    4.1,
)
slider(
    "mic_guitar_switch",
    "MIC / GUITAR switch",
    X_(10.5, "FRONT", None, 0.25),
    X_(5.4, "FRONT", None, 0.25),
    X_(4.9, "FRONT", "ribbed cap", 0.25),
    -2.1,
    "FRONT",
    [("FRONT", "straight, in MIC"), ("UFR", "real unit, close"), ("BFRONT", "real unit"), ("FRA", "its tip under the lip")],
    X_(1.8, "FRA+BOT", "its tip looks out under the lip in FRA; seen from below in BOT", 0.4),
    4.1,
)
P.part(
    "gain_knob",
    "Input gain knob",
    "knob",
    dict(
        dia=X_(6.4, "FRONT", None, 0.25),
        h=X_(2.2, "FRA+BOT", "its tip looks out under the lip in FRA; seen from below in BOT", 0.4),
    ),
    look=dict(type="knob", style="flat", cap_color="#2a2b2f"),
    dims=dict(
        opening_dia=X_(7.1, "FRONT", None, 0.25),
        flutes="about 40 fine teeth round the rim",
        slot="short sunk pointer to the lower left at minimum",
    ),
    profile=dict(
        what="small toothed disc",
        c="photo",
        src="FRONT",
        tol=0.4,
        base="front panel",
        solids=[
            dict(cyl=[7.1, 0.05], colour="#060607"),
            dict(cyl=[6.4, 2.2], bevel=0.25),
            dict(box=[0.6, 1.7, 0.3], at=[-1.1, 1.1, 2.0], turn=45, cut=True),
        ],
    ),
    material="plastic",
    colour="#2a2b2f",
    finish="grained face, toothed rim",
    motion=dict(kind="rotate", axis="z", range_deg=est(270, "MIN and MAX stand lower left and lower right", 20)),
    refs=[
        ("FRONT", "straight"),
        ("UFR", "real unit, close"),
        ("BFRONT", "real unit"),
        ("BOT", "how far it stands out"),
        ("FRA", "its tip under the lip"),
    ],
    build=["Disc with fine teeth, sunk pointer."],
    unknown=[],
    mount="on the board (est)",
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(w=X_(3.3, "REAR", None, 0.2), hgt=X_(7.3, "REAR", None, 0.2), protrude=est(0.0, "a plain opening", 0.1)),
    look=dict(type="socket", style="kensington"),
    profile=dict(
        what="upright slot with round ends",
        c="photo",
        src="REAR",
        tol=0.2,
        base="rear panel",
        solids=[dict(xy=rr(3.3, 7.3, 1.5), h=0.05, colour="#050506")],
    ),
    material="opening in the case",
    colour="#050506",
    finish="dark",
    standard="kensington-slot",
    refs=[("REAR", "straight"), ("UJACK", "real unit, close"), ("URE", "real unit")],
    build=["Cut through the panel; dark behind it."],
    mount="opening",
)
P.part(
    "sd_slot",
    "SD card slot",
    "socket",
    dict(
        w=X_(25.7, "SIDE", None, 0.4),
        hgt=X_(3.7, "SIDE", "opening", 0.4),
        protrude=est(0.0, "opening; its metal lip lies deeper", 0.3),
    ),
    look=dict(type="socket", style="sd"),
    profile=dict(
        what="long slot, metal edge below",
        c="photo",
        src="SIDE+USD",
        tol=0.4,
        base="wall of the dish",
        solids=[
            dict(xy=rr(25.7, 3.7, 0.4), h=0.05, colour="#070708"),
            dict(box=[23.6, 0.35, 0.1], at=[0, 1.1, 0], colour="#a9a9a6", metal=True),
        ],
    ),
    material="opening in the case, steel card holder behind it",
    colour="#070708",
    finish="dark, bright metal edge",
    standard="sd-card-slot",
    refs=[("SIDE", "straight"), ("USD", "real unit, close"), ("LOW2", "from the right"), ("PREP2", "card holder side")],
    build=["Slot parallel to the panel (leans 2.86 degrees), 25.7 x 3.7 mm."],
    unknown=["depth of the dish"],
    mount="opening",
)

# ---- underside --------------------------------------------------------------------------------------------------------------
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(w=X_(31.0, "BOT", None, 0.3), d=X_(15.7, "BOT", None, 0.3), h=FOOT),
    look=dict(type="foot"),
    dims=dict(seat=[X_(33.5, "BOT", "raised oval round the foot", 0.5), X_(18.0, "BOT", None, 0.5)]),
    profile=dict(
        what="oblong with round ends",
        c="photo",
        src="BOT",
        tol=0.4,
        base="desk",
        solids=[dict(xy=stadium(31.0, 15.7), h=2.6), dict(xy=stadium(33.5, 18.0), h=0.5, at=[0, 0, 1.8], colour="#1b1c1f")],
    ),
    material="rubber",
    colour="#4a4b4d",
    finish="matt grey-black, small raised diamonds, about 1.1 mm apart",
    mount="glued in a low oval seat",
    refs=[("BOT", "four of them, straight"), ("ULAB", "real unit, close: pattern"), ("REAR", "height"), ("FRONT", "height")],
    build=["Stadium 31 x 15.7, diamond bump map."],
)
P.part(
    "battery_door",
    "Battery door",
    "panel",
    dict(
        w=X_(95.2, "BOT", None, 0.4),
        d=X_(63.9, "BOT", None, 0.4),
        h=est(1.5, "spare part photo shows a thin moulded lid with ribs", 0.5),
    ),
    look=dict(type="panel"),
    dims=dict(
        gap=X_(0.35, "BOT", None, 0.15),
        plate=[X_(49.4, "BOT", None, 0.4), X_(19.6, "BOT", None, 0.4)],
        latch_w=X_(9.2, "BOT", "tongue; the finger hole is 24.7 x 12.9", 0.5),
    ),
    profile=dict(
        what="flat lid with a sunk glossy plate and a spring latch toward the front",
        c="photo",
        src="BOT+COVER",
        tol=0.4,
        base="desk side",
        solids=[
            dict(box=[95.2, 63.9, 1.4], r=0.8),
            dict(box=[49.4, 19.6, 0.25], r=0.6, at=[0, round(by(2400) - by(2397), 2), -0.02], cut=True),
            dict(box=[22, 1.2, 1.2], at=[0, 32.3, 0]),
            dict(box=[9.2, 3.0, 1.0], at=[0, 33.6, 0.2]),
        ],
    ),
    material="ABS (est)",
    colour="#1b1c1f",
    finish="fine grain as the case; the small plate is smooth and glossy",
    maker_part=None,
    mount="two hooks at the rear edge, one spring latch at the front",
    printed="BATTERY and two lines of voltage, moulded, not printed",
    refs=[
        ("BOT", "in place, straight"),
        ("COVER", "the spare part on its own"),
        ("UDOOR", "taken off, inside with ribs"),
        ("UBAT", "inside"),
    ],
    build=["Lid level with the bottom, 0.35 mm gap."],
    unknown=["thickness"],
)
P.part(
    "type_field",
    "Type field",
    "label",
    dict(
        w=X_(104.7, "BOT", None, 0.4),
        d=X_(50.0, "BOT", None, 0.4),
        h=est(0.3, "a shallow smooth field moulded into the case", 0.2),
    ),
    profile=dict(
        what="smooth sunk field with raised words and a white serial sticker",
        c="photo",
        src="BOT",
        tol=0.4,
        base="bottom face",
        solids=[
            dict(xy=rr(104.7, 50.0, 1.2), h=0.06, colour="#101215"),
            dict(xy=rr(23.4, 7.6, 0.2, -34.9, 14.1), h=0.1, colour="#f4f4f2"),
        ],
    ),
    look=dict(type="label"),
    material="same plastic as the case, polished",
    colour="#101215",
    finish="glossy, words raised in the same black",
    printed="see bottom_panel",
    refs=[("BOT", "straight"), ("ULAB", "real unit, close")],
    build=["Emboss the words 0.2 mm; keep serial number blank."],
    mount="moulded",
)
_c = P.src["COVER"]
P.spare(
    "battery_door",
    "5100074899",
    _c["url"],
    _c.get("found_on") or "https://www.mpcstuff.com/",
    "the battery cover from outside with its latch",
)

# ==== places ================================================================================================================
P.place("upper_case", "upper_case", CX, D0 / 2, 0, note="own axes: middle of the plan, height from the desk")
P.place("lower_case", "lower_case", CX, D0 / 2, 0, parent="upper_case")
P.place("faceplate_sides", "faceplate_sides", CX, D0 / 2, 0, parent="upper_case")
P.place("top_cover", "top_cover", CX, T_(round((PLY0 + PLY1) / 2, 2)), ZR - SH, parent="upper_case")
P.place("rear_panel", "rear_panel", CX, D0 / 2, 0, parent="upper_case")
P.place("front_panel", "front_panel", CX, D0 / 2, 0, parent="upper_case")
P.place("knob_bar", "knob_bar", T_(round(BX, 2)), T_(round(BY, 2)), 0, on_top=True, parent="upper_case")
P.place("display_island", "display_island", T_(IX), T_(IY), 0, on_top=True, parent="upper_case")
P.place("display_glass", "display_glass", T_(IX), T_(IY), 2.5, on_top=True, parent="display_island")
for n, x, y in (
    ("rear_left", 18.3, 14.35),
    ("rear_right", 159.35, 14.6),
    ("front_left", 18.05, 261.75),
    ("front_right", 159.25, 261.7),
):
    P.place("faceplate_screw", "faceplate_screw_" + n, T_(x), T_(y), 0, on_top=True, face="top", parent="top_cover")
for i, (u, v) in enumerate(((730, 432), (2283, 437), (780, 3802), (2308, 3785))):
    P.place(
        "foot",
        f"foot_{i + 1}",
        X_(round(bxx(u, v), 2), "BOT", None, 0.5),
        X_(round(by(v), 2), "BOT", None, 0.6),
        0,
        parent="lower_case",
    )
P.place(
    "battery_door",
    "battery_door",
    X_(round(bxx(1535, 2397), 2), "BOT", None, 0.5),
    X_(round(by(2397), 2), "BOT", None, 0.6),
    2.2,
    parent="lower_case",
)
P.place(
    "type_field",
    "type_field",
    X_(round(bxx(1517, 1205), 2), "BOT", None, 0.5),
    X_(round(by(1205), 2), "BOT", None, 0.6),
    2.2,
    face="bottom",
    parent="lower_case",
)

for i, (n, name, lab) in enumerate(
    (
        ("volume", "Volume", "VOLUME"),
        ("ctrl_1", "Control knob 1: cutoff", "CTRL 1"),
        ("ctrl_2", "Control knob 2: resonance", "CTRL 2"),
        ("ctrl_3", "Control knob 3: drive", "CTRL 3"),
    )
):
    P.put(
        "knob",
        n,
        (T_(KX[i], "middle of its two dots and of its top", 0.15), T_(KY, "its top taken back to the panel", 0.25)),
        "Knobs",
        name,
        label=lab,
    )
P.put("encoder", "value", (T_(148.2), T_(121.05, None, 0.2)), "Display", "Value encoder, push to enter", label="PUSH ENTER")
P.put("oled", "display", (T_(IX), T_(82.4)), "Display", "Display", h_seat=-1.0)
FXA = {}
for k in QT:
    P.put("fx_" + k, "fx." + k, (T_(FXC[k][0], None, 0.2), T_(FXC[k][1], None, 0.2)), "Effects", FXN[k], label=FXN[k])
R1, R2_, R3 = 123.6, 139.52, 155.6
WIDE = [
    ("pattern_select", 29.39, R1, "PATTERN SELECT", "Pattern sequencer"),
    ("pattern_edit", 47.18, R1, "PATTERN EDIT", "Pattern sequencer"),
    ("record_setting", 65.0, R1, "RECORD SETTING", "Pattern sequencer"),
    ("start_end", 88.8, R1, "START/END", "Sample edit"),
    ("pitch_speed", 106.8, R1, "PITCH/SPEED", "Sample edit"),
    ("mark", 124.85, R1, "MARK", "Sample edit"),
    ("rec", 47.12, R2_, "REC", "Sampling"),
    ("resample", 64.96, R2_, "RESAMPLE", "Sampling"),
    ("loop", 111.7, R2_, "LOOP", "Sample mode"),
    ("reverse", 129.92, R2_, "REVERSE", "Sample mode"),
    ("roll", 148.13, R2_, "ROLL", "Sample mode"),
    ("exit", 29.36, R3, "EXIT", "Common"),
    ("copy", 47.12, R3, "COPY", "Common"),
    ("remain", 64.97, R3, "REMAIN", "Common"),
]
SMALL = [
    ("bpm_sync", 82.68, R2_, "BPM SYNC", "Sample mode"),
    ("gate", 96.16, R2_, "GATE", "Sample mode"),
    ("bank_a", 82.68, R3, "A/F", "Bank"),
    ("bank_b", 96.17, R3, "B/G", "Bank"),
    ("bank_c", 109.65, R3, "C/H", "Bank"),
    ("bank_d", 123.16, R3, "D/I", "Bank"),
    ("bank_e", 136.65, R3, "E/J", "Bank"),
    ("shift", 150.1, R3, "SHIFT", "Common"),
]
for part, L_ in (("key_wide", WIDE), ("key_small", SMALL)):
    for n, x, y, lab, sect in L_:
        P.put(part, n, (T_(x, "middle of its opening", 0.08), T_(y, "middle of its opening", 0.1)), sect, lab, label=lab)
P.put("key_del", "del", (T_(29.45, None, 0.2), T_(R2_, None, 0.1)), "Common", "DEL", label="DEL")
for n, x in (("left", 23.4), ("right", 35.2)):
    P.place("del_guard", "del_guard_" + n, T_(x, None, 0.4), T_(R2_), 0, on_top=True, parent="upper_case")
PX, PY = [33.4, 61.03, 88.66, 116.3, 143.92], [175.55, 199.52, 223.48, 247.5]
SUB = [
    "FIXED VELOCITY",
    "16 VELOCITY",
    "CUE",
    "CHROMATIC",
    "MUTE BUS",
    "EXCHANGE",
    "INIT PARAM",
    "PAD LINK",
    "MUTE GROUPS",
    "PAUSE",
    "METRONOME",
    "COUNT-IN",
    "TAP TEMPO",
    "GAIN",
    "INPUT SETTING",
    "UTILITY",
    "IMPORT/EXPORT",
    "PAD SETTING",
    "EFX SETTING",
    "PROJECT",
]
SIDEP = [("bus_fx", "BUS FX"), ("hold", "HOLD"), ("ext_source", "EXT SOURCE"), ("sub_pad", "SUB PAD")]
for j, y in enumerate(PY):
    for i, x in enumerate(PX):
        n, lab = (f"pad_{4 * j + i + 1}", str(4 * j + i + 1)) if i < 4 else SIDEP[j]
        P.put(
            "pad",
            n,
            (T_(x, "middle of its opening", 0.08), T_(y, "middle of its opening", 0.1)),
            "Pads",
            f"Pad {lab}" if i < 4 else lab,
            label=lab,
            sub_label=SUB[5 * j + i],
        )

RP = lambda u, v: (X_(round(rx(u, v), 2), "REAR", None, 0.3), X_(round(rz(v, u), 2), "REAR", None, 0.4))
FP = lambda u, v: (X_(round(fx(u, v), 2), "FRONT", None, 0.3), X_(round(fz(v, u), 2), "FRONT", None, 0.5))
rk = lambda u, v: dict(face="rear", face_y=round(yr(rz(v, u)), 2), tilt_deg=round(-TR, 2))
fk = lambda u, v: dict(face="front", face_y=round(yf(fz(v, u)), 2), tilt_deg=round(TL, 2))
P.put("dc_in", "dc_in", RP(284, 1358), "Rear", "Power supply", label="DC IN", **rk(284, 1358))
P.put("power_switch", "power", RP(515, 1360), "Rear", "Power switch", label="POWER", **rk(515, 1360))
P.put("usb_c", "usb", RP(756, 1308), "Rear", "USB Type-C", **rk(756, 1308))
P.put("jack_35_rear", "midi_out", RP(957, 1375), "Rear", "MIDI out", label="OUT", **rk(957, 1375))
P.put("jack_35_rear", "midi_in", RP(1151, 1375), "Rear", "MIDI in", label="IN", **rk(1151, 1375))
for n, u, lab, t in (
    ("line_in_r", 1386, "R", "Line in, right"),
    ("line_in_l", 1606, "L/MONO", "Line in, left or mono"),
    ("line_out_r", 1829, "R", "Line out, right"),
    ("line_out_l", 2050, "L/MONO", "Line out, left or mono"),
):
    P.put("jack_635_rear", n, RP(u, 1375), "Rear", t, label=lab, **rk(u, 1375))
P.put("lock_slot", "lock", RP(2226, 1139), "Rear", "Security slot", **rk(2226, 1139))
P.put("jack_635_front", "phones_635", FP(593, 1322), "Front", "Phones, 6.35 mm", label="PHONES", **fk(593, 1322))
P.put("jack_35_front", "phones_35", FP(840, 1322), "Front", "Phones, 3.5 mm", **fk(840, 1322))
P.put(
    "gain_knob", "input_gain", FP(1407, 1317), "Front", "Input gain", label="GAIN", **fk(1407, 1317)
)  # its face stands out along the leaning wall and so lies lower than its foot: 5 px
P.put("mic_guitar_switch", "mic_guitar", FP(1650, 1335), "Front", "Microphone or guitar", label="MIC/GUITAR", **fk(1650, 1335))
P.put("jack_635_front", "input", FP(1892, 1322), "Front", "Microphone or guitar input, 6.35 mm", label="INPUT", **fk(1892, 1322))
P.put(
    "sd_slot",
    "sd",
    (X_(SDY, "SIDE", None, 0.5), X_(SDZ, "SIDE", None, 0.5)),
    "Right end",
    "SD card slot",
    face="right",
    face_x=174.3,
    tilt_deg=TH,
)


# ==== printing ==============================================================================================================
def tx(t, r, **kw):
    P.text(t, r, "TOP", color=kw.pop("color", WHITE), **kw)


P.brand(bx("g9", 440, 270, 1036, 367), "TOP", "maker name and sign, white")
P.brand(bx("g10", 120, 291, 1121, 351), "TOP", "model name, white, wide square letters")
for g, t, *r in (
    ("g9", "VOLUME", 492, 400, 688, 434),
    ("g9", "CTRL 1", 1121, 400, 1268, 434),
    ("g9", "MIN", 428, 879, 508, 909),
    ("g9", "MAX", 665, 879, 761, 909),
    ("g9", "CUTOFF", 1119, 879, 1272, 910),
    ("g10", "CTRL 2", 291, 401, 438, 435),
    ("g10", "CTRL 3", 896, 401, 1043, 435),
    ("g10", "RESONANCE", 245, 879, 488, 910),
    ("g10", "DRIVE", 911, 879, 1029, 910),
    ("g4", "PUSH ENTER", 896, 132, 1171, 165),
    ("g3", "UNDO", 466, 431, 588, 461),
    ("g3", "PATTERN STOP", 383, 953, 673, 985),
    ("g3", "CURRENT PAD", 971, 953, 1248, 985),
    ("g4", "ENVELOPE", 255, 431, 459, 461),
    ("g4", "PING-PONG", 323, 692, 552, 723),
    ("g4", "ROLL SET", 946, 692, 1127, 724),
    ("g4", "DJ MODE", 646, 966, 826, 997),
    ("g3", "CH1", 780, 990, 859, 1021),
    ("g4", "CH2", 248, 990, 328, 1021),
    ("g5", "PHONES", 780, 793, 941, 824),
    ("g6", "GAIN", 208, 791, 310, 823),
    ("g6", "MIC/GUITAR", 426, 792, 681, 824),
    ("g6", "INPUT", 789, 792, 907, 823),
):
    tx(t, bx(g, *r), weight="semibold")
tx("CHOP", bx("g3", 1442, 431, 118, 461, g1="g4"), weight="semibold")
P.print(
    "printed_dots",
    [25.2, 45.9, 152.4, 46.9],
    "TOP",
    points=[[a, 46.4] for a in (25.7, 40.7, 62.8, 77.8, 99.8, 114.8, 136.9, 151.9)],
    dot_mm=0.92,
    color=WHITE,
    what="two dots under each knob: ends of its turn",
)


# white tabs with dark words
def tab(what, pts, line=None):
    P.print(
        "printed_icon",
        [min(a for a, _ in pts), min(b for _, b in pts), max(a for a, _ in pts), max(b for _, b in pts)],
        "TOP",
        icon=what,
        outline=[R2(p) for p in pts],
        color=WHITE,
    )
    if line:
        P.print(
            "printed_line",
            R2([line[0], line[2] - 0.22, line[1], line[2] + 0.22]),
            "TOP",
            points=[R2([line[0], line[2]]), R2([line[1], line[2]])],
            line_mm=0.44,
            color=WHITE,
        )


g = lambda n, *pts: [(gx(n, a), gy(n, b)) for a, b in pts]
INK = "#46464d"
tab(
    "tab under PATTERN SEQUENCER",
    g("g3", (415, 204), (419, 200), (928, 200), (940, 206), (972, 247), (419, 247), (415, 243)),
    (22.4, 58, gy("g3", 244)),
)
rs = (gx("g3", 976), gy("g3", 240), gx("g3", 1243), gy("g3", 437))
P.print(
    "printed_frame",
    R2([rs[0] + 0.55, rs[1] + 0.5, rs[2] - 0.55, rs[3] - 0.5]),
    "TOP",
    line_mm=1.2,
    corner_r=0.8,
    color=WHITE,
    what="white field round RECORD SETTING; it fills the space up to the opening of the key",
)
tab("tab under SAMPLING", g("g3", (706, 465), (710, 461), (970, 461), (982, 466), (1014, 507), (710, 507), (706, 503)))
P.print(
    "printed_path",
    R2([gx("g3", 706), gy("g3", 437), gx("g3", 1108), gy("g3", 506)]),
    "TOP",
    points=[R2(p) for p in g("g3", (1000, 504), (1062, 504), (1072, 502), (1079, 496), (1084, 486), (1107, 437))],
    line_mm=0.36,
    color=WHITE,
    what="line from the SAMPLING tab up to the field round RECORD SETTING",
)
tab(
    "tab under SAMPLE EDIT",
    g("g4", (409, 247), (441, 206), (453, 200), (760, 200), (764, 204), (764, 243), (760, 247)),
    (gx("g3", 1386), gx("g4", 420), gy("g4", 243)),
)
tab(
    "tab under SAMPLE MODE",
    g("g4", (741, 507), (773, 467), (785, 461), (1142, 461), (1146, 465), (1146, 503), (1142, 507)),
    (gx("g3", 1320), gx("g4", 750), gy("g4", 504)),
)
tab(
    "tab under BANK",
    g("g4", (733, 769), (765, 728), (777, 722), (921, 722), (925, 726), (925, 765), (921, 769)),
    (gx("g3", 1320), gx("g4", 742), gy("g4", 766)),
)
for n, t, *r in (
    ("g3", "PATTERN SEQUENCER", 438, 207, 921, 239),
    ("g3", "SAMPLING", 729, 468, 965, 500),
    ("g4", "SAMPLE EDIT", 447, 208, 742, 239),
    ("g4", "SAMPLE MODE", 788, 469, 1123, 500),
    ("g4", "BANK", 777, 730, 903, 761),
):
    tx(t, bx(n, *r), color=INK, weight="medium", on_white=True)
P.print(
    "printed_line",
    bx("g4", 545, 952, 925, 959),
    "TOP",
    points=[R2(p) for p in g("g4", (545, 956), (925, 956))],
    line_mm=0.4,
    color=WHITE,
    what="line over DJ MODE",
)
yb = gy("g3", 1018)
for a, b, c, d in ((22.0, gx("g3", 772), gx("g3", 868), gx("g3", 1240)), (77.3, gx("g4", 243), gx("g4", 337), 127.7)):
    P.print(
        "printed_path",
        R2([a, yb - 0.2, b, 167.0]),
        "TOP",
        points=[R2(p) for p in ((a, 167.0), (a + 0.25, 166.2), (a + 1.0, yb + 0.15), (a + 1.9, yb), (b, yb))],
        line_mm=0.36,
        color=WHITE,
        what="left half of the channel bracket",
    )
    P.print(
        "printed_path",
        R2([c, yb - 0.2, d, 167.0]),
        "TOP",
        points=[R2(p) for p in ((c, yb), (d - 1.9, yb), (d - 1.0, yb + 0.15), (d - 0.25, 166.2), (d, 167.0))],
        line_mm=0.36,
        color=WHITE,
        what="right half of the channel bracket",
    )
# frames and words under the pads
SUBX = [
    ("g1", 443, 746),
    ("g1", 905, 1189),
    None,
    ("g2", 376, 653),
    ("g2", 849, 1082),
    ("g1", 471, 720),
    ("g1", 911, 1180),
    None,
    ("g2", 364, 664),
    ("g2", 895, 1037),
    ("g5", 450, 740),
    ("g5", 934, 1157),
    None,
    ("g6", 459, 569),
    ("g6", 813, 1119),
    ("g5", 509, 681),
    ("g5", 897, 1196),
    None,
    ("g6", 371, 656),
    ("g6", 869, 1061),
]
SPAN = {2: (86.06, 91.36), 7: (82.4, 95.2), 12: (80.8, 96.6), 17: (79.8, 97.8)}
for j, y in enumerate(PY):
    for i, x in enumerate(PX):
        k, cy, cx_ = 5 * j + i, [187.3, 211.27, 235.22, 259.2][j], 33.48 + 27.63 * i + 0.05
        P.print(
            "printed_frame", R2([cx_ - 10.2, cy - 1.69, cx_ + 10.2, cy + 1.69]), "TOP", line_mm=0.35, corner_r=0.7, color=WHITE
        )
        a, b = SPAN.get(k) or (gx(SUBX[k][0], SUBX[k][1]), gx(SUBX[k][0], SUBX[k][2]))
        tx(SUB[k], R2([a, cy - 0.97, b, cy + 0.97]), weight="semibold")


# words on the keys: light windows
def on(id, h, L_, **kw):
    for t, *r in L_:
        tx(t, r[0] if len(r) == 1 else bx(r[0], *r[1:], h=h), on=id, color=kw.get("color", AMBER), weight="bold")


W3 = lambda t, u0, v0, u1, v1: (t, R2([*ap(gx("g3", u0), gy("g3", v0), KH), *ap(gx("g4", u1), gy("g4", v1), KH)]))
for id, *L_ in (
    ("fx.filter_drive", ("FILTER", "g7", 614, 325, 783, 361), ("+DRIVE", "g7", 587, 372, 780, 408)),
    ("fx.resonator", ("RESONATOR", "g7", 513, 613, 776, 650)),
    ("fx.delay", ("DELAY", "g7", 611, 884, 791, 920)),
    ("fx.isolator", ("ISOLATOR", "g8", 750, 350, 988, 388)),
    ("fx.djfx_looper", ("DJFX", "g8", 818, 596, 948, 633), ("LOOPER", "g8", 810, 645, 1018, 683)),
    ("fx.mfx", ("MFX", "g8", 797, 884, 916, 920)),
):
    on(id, FXH, L_)
for id, *L_ in (
    ("pattern_select", ("PATTERN", "g3", 442, 299, 608, 333), ("SELECT", "g3", 459, 342, 593, 376)),
    ("pattern_edit", ("PATTERN", "g3", 734, 303, 901, 336), ("EDIT", "g3", 777, 345, 861, 378)),
    ("record_setting", ("RECORD", "g3", 1031, 302, 1186, 335), ("SETTING", "g3", 1029, 345, 1187, 379)),
    ("start_end", W3("START/", 1419, 301, 148, 334), W3("END", 1451, 343, 113, 377)),
    ("pitch_speed", ("PITCH/", "g4", 279, 301, 438, 334), ("SPEED", "g4", 281, 343, 430, 377)),
    ("mark", ("MARK", "g4", 577, 322, 722, 355)),
    ("bpm_sync", ("BPM", "g3", 1353, 562, 1445, 594), ("SYNC", "g3", 1345, 604, 1452, 638)),
    ("gate", ("GATE", "g4", 132, 584, 236, 616)),
    ("loop", ("LOOP", "g4", 375, 582, 499, 614)),
    ("reverse", ("REVERSE", "g4", 652, 584, 819, 617)),
    ("roll", ("ROLL", "g4", 974, 586, 1090, 619)),
    ("copy", ("COPY", "g3", 750, 843, 877, 876)),
    ("remain", ("REMAIN", "g3", 1024, 843, 1187, 876)),
):
    on(id, KH, L_)
for id, *L_ in (
    ("del", ("DEL", "g3", 481, 580, 570, 613)),
    ("exit", ("EXIT", "g3", 469, 843, 572, 876)),
    ("shift", ("SHIFT", "g4", 1015, 848, 1119, 881)),
):
    on(id, KH, L_, color="#ffd400")
for id, col, F_, t, *r in (
    ("rec", "#ff8f9c", ("g3", 730, 563, 900, 637), "REC", "g3", 775, 584, 860, 617),
    ("resample", "#ff8f9c", ("g3", 1022, 563, 1191, 637), "RESAMPLE", "g3", 1028, 584, 1185, 617),
    ("bank_a", "#ffc4a8", ("g3", 1345, 825, 1450, 897), "A/F", "g3", 1356, 846, 1441, 879),
    ("bank_b", "#ffc4a8", ("g4", 132, 825, 236, 897), "B/G", "g4", 141, 846, 225, 879),
    ("bank_c", "#ffc4a8", ("g4", 354, 826, 458, 897), "C/H", "g4", 363, 846, 449, 879),
    ("bank_d", "#ffd400", ("g4", 573, 825, 679, 898), "D/I", "g4", 592, 846, 663, 879),
    ("bank_e", "#ffc4a8", ("g4", 795, 826, 899, 899), "E/J", "g4", 814, 847, 881, 880),
):
    P.print(
        "printed_fill",
        bx(F_[0], *F_[1:], h=KH),
        "TOP",
        on=id,
        color=col,
        corner_r=0.45,
        what="lit field; the word in it stays dark",
    )
    tx(t, bx(r[0], *r[1:], h=KH), on=id, color="#2a1a1a", weight="semibold")
PINK = "#ff4fa3"
NUM = [
    ("g1", 653, 697),
    ("g1", 1097, 1184),
    ("g2", 113, 202),
    ("g2", 556, 653),
    ("g1", 637, 728),
    ("g1", 1087, 1180),
    ("g2", 107, 200),
    ("g2", 561, 655),
    ("g5", 632, 723),
    ("g5", 1035, 1180),
    ("g6", 104, 200),
    ("g6", 511, 652),
    ("g5", 581, 724),
    ("g5", 1031, 1180),
    ("g6", 53, 199),
    ("g6", 500, 648),
]
BOX = [
    ("BEND+", "g1", 463, 646),
    ("BPM+", "g1", 917, 1078),
    ("BEND+", None, 80.9, 92.05),
    ("BPM+", "g2", 388, 548),
    ("BEND-", "g1", 461, 643),
    ("BPM-", "g1", 913, 1074),
    ("BEND-", None, 80.8, 91.9),
    ("BPM-", "g2", 387, 548),
    ("previous", "g5", 457, 582),
    ("SYNC", "g5", 914, 1070),
    ("previous", "g5", 1366, 1491),
    ("SYNC", "g6", 385, 541),
    ("play_pause", "g5", 457, 582),
    ("CUE", "g5", 914, 1038),
    ("play_pause", "g5", 1366, 1491),
    ("CUE", "g6", 379, 504),
]
for k in range(16):
    j, id = k // 4, f"pad_{k + 1}"
    y0, b0 = [169.45, 193.4, 217.75, 241.65][j], [178.65, 202.75, 226.95, 250.95][j]
    b0 += 0.15 if k % 4 else 0
    n, a, b = NUM[k]
    tx(str(k + 1), R2([*ap(gx(n, a), y0, PH), *ap(gx(n, b), y0 + 3.95, PH)]), on=id, color=PINK, weight="heavy wide")
    t, n, a, b = BOX[k]
    a, b = (gx(n, a), gx(n, b)) if n else (a, b)
    q = R2([*ap(a, b0, PH), *ap(b, b0 + 3.5, PH)])
    P.print(
        "printed_frame",
        R2([q[0] + 0.15, q[1] + 0.15, q[2] - 0.15, q[3] - 0.15]),
        "TOP",
        on=id,
        line_mm=0.35,
        corner_r=0.6,
        color=PINK,
    )
    x0, y1, x1, y2 = q[0] + 1.1, q[1] + 0.8, q[2] - 1.1, q[3] - 0.8
    ym = (y1 + y2) / 2
    if t == "previous":
        P.print(
            "printed_icon",
            R2([x0 + 0.4, y1, x1 - 0.7, y2]),
            "TOP",
            on=id,
            icon="bar and two triangles to the left",
            color=PINK,
            outlines=[
                [R2(p) for p in o]
                for o in (
                    [(x0 + 0.45, y1), (x0 + 0.8, y1), (x0 + 0.8, y2), (x0 + 0.45, y2)],
                    [(x0 + 1.1, ym), (x0 + 2.8, y1), (x0 + 2.8, y2)],
                    [(x0 + 2.9, ym), (x0 + 4.6, y1), (x0 + 4.6, y2)],
                )
            ],
        )
    elif t == "play_pause":
        P.print(
            "printed_icon",
            R2([x0 + 0.4, y1, x1 - 0.4, y2]),
            "TOP",
            on=id,
            icon="play, stroke, pause",
            color=PINK,
            outlines=[
                [R2(p) for p in o]
                for o in (
                    [(x0 + 0.45, y1), (x0 + 2.1, ym), (x0 + 0.45, y2)],
                    [(x0 + 3.1, y1), (x0 + 3.4, y1), (x0 + 2.6, y2), (x0 + 2.3, y2)],
                    [(x0 + 3.65, y1), (x0 + 4.15, y1), (x0 + 4.15, y2), (x0 + 3.65, y2)],
                    [(x0 + 4.6, y1), (x0 + 5.1, y1), (x0 + 5.1, y2), (x0 + 4.6, y2)],
                )
            ],
        )
    else:
        tx(t.replace("-", "\u2212"), R2([x0, y1, x1, y2]), on=id, color=PINK, weight="heavy")
on("bus_fx", PH, [("BUS FX", "g2", 836, 37, 1091, 92)], color="#ffd400")
on("hold", PH, [("HOLD", "g2", 872, 428, 1070, 480)])
on("ext_source", PH, [("EXT", "g2", 902, 816, 1035, 867), ("SOURCE", "g2", 835, 879, 1101, 932)])
on("sub_pad", PH, [("SUB PAD", "g6", 829, 428, 1113, 478)])
P.print(
    "printed_frame",
    R2([*ap(135.0, 216.2, PH), *ap(153.8, 231.5, PH)]),
    "TOP",
    on="ext_source",
    line_mm=0.3,
    corner_r=0.6,
    color=AMBER,
    what="thin frame round EXT SOURCE",
)
# rear
rb = lambda u0, v0, u1, v1: R2([rx(u1, v1), rz(v1, u1), rx(u0, v0), rz(v0, u0)])
ry = lambda v: dict(face="rear", face_y=round(yr(rz(v)), 2), tilt_deg=round(-TR, 2))
P.brand(rb(212, 1068, 868, 1171), "REAR", "maker name and sign, white", **ry(1119.5))
P.brand(rb(1053, 1089, 2137, 1152), "REAR", "model name, white", **ry(1120.5))
for t, *r in (
    ("DC IN", 234, 1222, 336, 1251),
    ("POWER", 450, 1222, 590, 1251),
    ("ON", 419, 1282, 472, 1307),
    ("OFF", 565, 1282, 628, 1307),
    ("USE ROLAND PSD ADAPTOR ONLY", 197, 1469, 692, 1493),
    ("MIDI", 1013.6, 1194, 1101, 1223),
    ("OUT", 924, 1249, 998, 1275),
    ("IN", 1136, 1249, 1171, 1275),
    ("LINE IN", 1432, 1194, 1566, 1223),
    ("R", 1378.6, 1252, 1400, 1278),
    ("L/MONO", 1533, 1249, 1686, 1275),
    ("LINE OUT", 1852, 1194, 2029.5, 1223),
    ("R", 1820, 1249, 1840, 1275),
    ("L/MONO", 1974, 1249, 2128, 1275),
):
    P.text(t, rb(*r), "REAR", **ry((r[1] + r[3]) / 2), color=WHITE, weight="bold")
for a, b in ((904, 1210), (1304.5, 1693), (1746, 2134)):
    P.print(
        "printed_line",
        rb(a, 1232, b, 1238),
        "REAR",
        **ry(1235),
        points=[R2([rx(b, 1235), rz(1235, b)]), R2([rx(a, 1235), rz(1235, a)])],
        line_mm=0.45,
        color=WHITE,
    )
P.print(
    "printed_dots",
    rb(483, 1287, 556, 1302),
    "REAR",
    **ry(1294.5),
    points=[R2([rx(490, 1294.5), rz(1294.5, 490)]), R2([rx(549, 1294.5), rz(1294.5, 549)])],
    dot_mm=1.05,
    color=WHITE,
    what="dots beside ON and OFF",
)
P.print(
    "printed_icon",
    rb(706, 1397, 800, 1440),
    "REAR",
    **ry(1418.5),
    icon="USB sign: line with ball, arrow, branch with ball and branch with square",
    color=WHITE,
    outlines=[
        [R2([rx(u, v), rz(v, u)]) for u, v in o]
        for o in (
            [(715 + 10 * math.cos(math.radians(q)), 1418 + 10 * math.sin(math.radians(q))) for q in range(0, 360, 30)],
            [(724, 1416), (786, 1416), (786, 1420), (724, 1420)],
            [(785, 1411), (800, 1418), (785, 1425)],
            [(728, 1417), (744, 1402), (757, 1402), (757, 1405), (746, 1405), (733, 1418)],
            [(763 + 6 * math.cos(math.radians(q)), 1403 + 6 * math.sin(math.radians(q))) for q in range(0, 360, 30)],
            [(746, 1419), (760, 1435), (771, 1435), (771, 1432), (762, 1432), (751, 1419)],
            [(770, 1427), (783, 1427), (783, 1440), (770, 1440)],
        )
    ],
)
P.print(
    "printed_icon",
    rb(2205, 1239, 2255, 1310),
    "REAR",
    **ry(1274.5),
    icon="padlock with a K left open in its body",
    color=WHITE,
    outlines=[
        [R2([rx(u, v), rz(v, u)]) for u, v in o]
        for o in (
            [(2205, 1264), (2255, 1264), (2255, 1310), (2205, 1310)],
            [
                (2211, 1264),
                (2211, 1255),
                (2216, 1244),
                (2230, 1239),
                (2244, 1244),
                (2249, 1255),
                (2249, 1264),
                (2242, 1264),
                (2242, 1256),
                (2239, 1249),
                (2230, 1246),
                (2221, 1249),
                (2218, 1256),
                (2218, 1264),
            ],
        )
    ],
)
# front: raised letters
fb = lambda u0, v0, u1, v1: R2([fx(u0, v1), fz(v1, u0), fx(u1, v0), fz(v0, u1)])
fy = lambda v: dict(face="front", face_y=round(yf(fz(v)), 2), tilt_deg=round(TU if v < 1217 else TL, 2))
for t, *r in (
    ("PHONES", 633, 1155, 787, 1182),
    ("GAIN", 1360, 1156, 1456, 1182),
    ("MIC/GUITAR", 1534.5, 1156, 1772, 1183),
    ("INPUT", 1841, 1156, 1954, 1182),
    ("MIN", 1308, 1381, 1374, 1404),
    ("MAX", 1439, 1381, 1518, 1404),
):
    P.text(
        t,
        fb(*r),
        "FRONT",
        **fy((r[1] + r[3]) / 2),
        color="#34353a",
        raised_mm=0.3,
        note="raised letters in the black of the case, not printed; they stand on the sunk, leaning front panel (face_y, tilt_deg), not on the front edge",
    )
P.brand(
    R2([*sd(1832, 1372, 174.7), *sd(1753, 1318, 174.7)]), "SIDE", "raised card trade sign in the black of the case", face="right"
)

# level: where the flat print sheet of the kit stands against the outermost line of the plan (minus = sunk). The walls lean, so it touches them at the word's nearest edge
for wall, near in (("rear", lambda q: -yr(min(q[1], q[3]))), ("front", lambda q: yf(max(q[1], q[3])) - D0)):
    for f in P.prints[wall]:
        f["level"] = round(near(f["rect"]) + 0.05, 1)
# ==== proof and words =======================================================================================================
P.check("width: rear and front corners of the joint solve", 177.0, 177.5, "SPEC", 0.6)
P.check("depth: rear edge to front edge of the joint solve", 276.3, 275.8, "SPEC", 0.4)
P.check("height over the knobs, from the three maker pictures", KTOP, 70.5, "SPEC", 0.8)
P.check("display window: rows to columns, 64 to 128", 56.8 / 28.4, 2.0, "SPEC", 1.5)
for k, f, n in (("TOP", "flat.json", None),):
    if os.path.exists(f"{RAW}/work/{f}"):
        P.flat_file(k, "work/" + f, "Photo from about 0.6 m: caps lean outward, so their feet are compared.")
for k, f, n in (
    ("OBR", "cam-obr.json", "from the front right"),
    ("OBL", "cam-obl.json", "from the front left"),
    ("FRA", "cam-fra.json", "from the front, high"),
    ("MANG", "cam-mang.json", "maker picture"),
):
    if os.path.exists(f"{RAW}/work/{f}"):
        P.camera_file(k, f"work/{f}", n)
bp = lambda kind, r, what, **k: dict(
    kind=kind, rect=R2([bxx(r[2], r[1]), by(r[1]), bxx(r[0], r[1]), by(r[3])]), what=what, src="BOT", **k
)
P.extra["bottom_panel"] = dict(
    note="x from the player's left, y from the rear, as on the top. Seen from below with the rear edge up the words run from high x to low x. Everything is moulded in the black of the case except the serial sticker. Places +-0.5 mm.",
    prints=[
        bp(
            "moulded_text",
            (745, 850, 2285, 1075),
            "five lines, capitals 1.8 mm",
            text=[
                "THIS DEVICE COMPLIES WITH PART 15 OF THE FCC RULES.",
                "OPERATION IS SUBJECT TO THE FOLLOWING TWO CONDITIONS: (1) THIS",
                "DEVICE MAY NOT CAUSE HARMFUL INTERFERENCE, AND (2) THIS DEVICE",
                "MUST ACCEPT ANY INTERFERENCE RECEIVED, INCLUDING INTERFERENCE",
                "THAT MAY CAUSE UNDESIRED OPERATION.",
            ],
        ),
        bp("moulded_text", (725, 1105, 1310, 1150), "one line", text="CAN ICES-3 (B)/NMB-3 (B)"),
        bp("moulded_text", (725, 1170, 1310, 1212), "one line, the address underlined", text="Patent: roland.cm/patents"),
        bp("approval_mark", (1745, 1140, 1865, 1255), "UKCA"),
        bp("approval_mark", (1935, 1140, 2095, 1255), "CE"),
        bp("approval_mark", (2160, 1140, 2310, 1255), "triangle with tick (RCM)"),
        bp("approval_mark", (2145, 1325, 2310, 1565), "crossed-out bin with bar"),
        bp("moulded_text", (725, 1290, 940, 1335), "one line", text="SER.NO."),
        bp("sticker", (740, 1360, 1108, 1472), "white sticker with a serial number: leave the number out", color="#f4f4f2"),
        bp("moulded_text", (725, 1490, 1225, 1530), "one line", text="MODEL: SP-404MK2"),
        bp("brand_mark", (1280, 1325, 2095, 1395), "maker name: leave blank"),
        bp("moulded_text", (1330, 1400, 2095, 1490), "two lines, right-aligned: address of the maker"),
        bp("moulded_text", (1600, 1520, 2095, 1565), "one line", text="MADE IN MALAYSIA"),
        bp("moulded_text", (1180, 2275, 1895, 2320), "light bar with the word", text="BATTERY"),
        bp(
            "moulded_text",
            (1225, 2355, 1845, 2520),
            "three lines",
            text=["DC 9V (1.5V x 6) SIZE AA (LR6)", "OR", "DC 7.2V (1.2V x 6) SIZE AA (HR6)"],
        ),
    ],
    screw_holes=[
        dict(x=round(bxx(u, v), 2), y=round(by(v), 2), dia=9.5)
        for u, v in ((365, 415), (2645, 420), (365, 2520), (2685, 2510), (1757, 3255), (390, 3855), (2690, 3830))
    ],
    battery_bay="six AA cells side by side, lying along the depth, springs at the ends (UBAT, IMG_20261015_150453); measured only as seen",
)
P.extra["display_pages"] = dict(
    delete="TOP: white bar with TOT SELECTED PADS:16 in dark dots, under it large seven-segment style letters dEL",
    tempo="MTOP, MLIT: large number of the tempo, small line of text over it",
    wave="BDISP: sample wave with markers, corner words MENU and zoom",
    dot_pitch_mm=0.44,
)
P.extra["light_states"] = dict(
    keys="orange when they can be used, yellow when chosen (DEL, EXIT, SHIFT, BUS FX in TOP), red fields for REC and RESAMPLE, bank keys orange-white, chosen bank yellow",
    pads="number and sign in any colour: pink in TOP, orange and green in MLIT, blue and pink in the maker pictures",
    off="words grey-white on black, fields milky pink-white (UKEY)",
    note="TOP is brightly exposed: the lit colours there are paler than the eye sees; amber #ff8a3c, yellow #ffcc00, red #ff3048 are estimates",
)
P.extra["lettering"] = dict(
    panel="humanist sans serif in capitals, 1.9 to 2.05 mm high, semibold",
    tabs="the same, medium, dark grey on white",
    pads="numbers wide and square, 3.95 mm high; signs heavy sans 1.9 mm in a frame 3.5 mm high",
    nearest_free="Open Sans or Noto Sans Semibold; numbers: Michroma or Orbitron style wide face",
    src="TOP",
)
P.extra["faceplate_change"] = (
    "The user can take the faceplate off: four hex screws, lift it straight up (PREP1). Under it the upper case is glossy black. Coloured faceplates and knob caps exist; this packet is the standard one."
)
P.materials = [
    dict(
        part="faceplate",
        material="sheet metal, metallic paint",
        finish="half matt, fine grain",
        color=PLATEC,
        color_in_studio_light="#6c6b76 to #46464e",
        src="TOP",
    ),
    dict(
        part="frames and lower case",
        material="ABS (est)",
        finish="coarse leather grain on the frames, fine on the lower case",
        color=CASE,
        color_in_studio_light="#222226 to #28292e",
        src="TOP",
    ),
    dict(part="keys and pads", material="silicone rubber (est)", finish="matt", color=KEYC, src="TOP+UKEY"),
    dict(part="knobs", material="hard plastic", finish="matt", color=KNOBC, src="KNB"),
    dict(part="display glass", material="acrylic (est)", finish="high gloss", color="#0b0b0d", src="KNB"),
    dict(part="screws", material="steel, bright", finish="polished", color="#c9c6bd", src="TOP"),
]
P.specs = dict(
    power="adaptor, USB or six AA cells; 1,100 mA",
    weight_kg=1.1,
    display="graphic OLED",
    pads="16 velocity pads and one sub pad",
    knobs="volume, 3 control knobs, push encoder",
)
P.io = [
    dict(panel="rear", what="6.35 mm line out L/MONO and R", count=2),
    dict(panel="rear", what="6.35 mm line in L/MONO and R", count=2),
    dict(panel="rear", what="MIDI in and out, 3.5 mm", count=2),
    dict(panel="rear", what="USB Type-C", count=1),
    dict(panel="rear", what="DC in", count=1),
    dict(panel="front", what="6.35 mm and 3.5 mm phones", count=2),
    dict(panel="front", what="6.35 mm microphone or guitar input", count=1),
    dict(panel="right", what="SD card slot", count=1),
]
P.gaps = [
    "Maker manuals (reference manual, quick start) and the maker's \"Outline Data\" stand behind licence terms on the maker's site. The terms were not accepted and none of these files was used. Copies of two manuals that had been fetched before the terms were seen were deleted unread.",
    "The front wall and the rear field are leaning planes read from several cameras (front +-0.8 mm, rear +-0.8 mm in depth); no picture shows them square from the side. Depth of the USB dish and of the card dish: estimates.",
    "The three straight-on maker pictures are close-ups from 0.6 to 0.65 m, not flat views: read with one fixed scale they are up to 2.5 mm wrong at the front wall and 1.4 mm at the ends of the rear one. Lay a model over them only through the cameras FRO, REA and SID in tools/packet.py.",
    "The photos bend straight lines a little (lens, k1 -0.07). The cameras OBR, OBL and FRA in this packet are plain ones fitted to a joint solve of eight photos that knows the bend; they can be off by 0.1 mm on average and 0.5 mm in the far corners.",
    "Glass depth under the display ring, sheet thickness of the faceplate, travel of keys and pads: estimates.",
    "Heights on the panel (keys 1.8, pads 2.1, effect keys 3.45, ring 4.2, knobs 15.5) are measured on pictures in two or three ways that differ by up to 0.3 mm; the tolerances say so.",
    "The two side facets of the lower case meet in a slanting crease; the packet gives a front and a rear section, not the exact twist between them.",
    "No picture of the circuit boards was found; the inside is known only from the how-to photos without the faceplate and from the open battery bay.",
    "No maker spare part except the battery cover was found with its own picture; the pad mats on sale are another shape and were not used.",
    "The year of release is not stated on any page that was read.",
    "Serial numbers on the type field were left out on purpose.",
]
P.brief = dict(
    summary="A slim dark wedge, 177.5 mm wide, 275.8 mm deep, 55.6 mm high at the rear and 41.8 mm at the front, 70.5 mm with the knobs. A dark grey metallic sheet-metal faceplate with bevelled, bent sides lies between two black grained frames and is held by four bright hex screws. The front wall falls back under a sharp lip: from above it can not be seen. Rear part: a long black bar with four plain cone knobs, under it a black island with a round raised display ring and three effect keys at each side. Then three rows of small black keys with orange words, and at the front four rows of five black pads with lit numbers.",
    start_from="None of the older packets shares its case. The keys and pads are plain rounded boxes; the packet of the Akai MPC One has similar rubber pads, but other sizes.",
    new_shapes=[
        "Octagon case section that leans with the panel, with an S step in its lower edge.",
        "Bent sheet-metal faceplate with bevel and side aprons.",
        "Display island: bowed wings, raised round ring, four-sided effect keys.",
        "Knob bar with valley and four round wells.",
        "DEL key between two guard ribs.",
    ],
    order=[
        "upper and lower case",
        "faceplate with openings and sides, screws",
        "knob bar and display island",
        "glass and display",
        "keys and pads",
        "knobs and encoder",
        "print and light windows",
        "rear, front and right sockets",
        "feet, battery door, type field",
    ],
)
P.play = [
    "Pads 1 to 16: play samples; the words under them are their second jobs with SHIFT.",
    "BANK A/F to E/J: choose a bank; press again for the second letter.",
    "VOLUME: output level. CTRL 1 to 3: the three values of the running effect.",
    "FILTER+DRIVE, RESONATOR, DELAY, ISOLATOR, DJFX LOOPER, MFX: switch an effect on.",
    "BUS FX, HOLD, EXT SOURCE, SUB PAD: effects per bus, hold a sound, hear the input, play the last pad again.",
    "PATTERN SELECT, PATTERN EDIT, RECORD SETTING: pattern sequencer. REC, RESAMPLE: record.",
    "START/END, PITCH/SPEED, MARK: edit a sample. BPM SYNC, GATE, LOOP, REVERSE, ROLL: how a sample plays.",
    "Encoder: turn for values, push to enter. DEL, EXIT, COPY, REMAIN, SHIFT: common keys.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
