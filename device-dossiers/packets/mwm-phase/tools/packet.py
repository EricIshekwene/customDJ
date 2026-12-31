"""MWM Phase (Phase Essential, Phase Ultimate): receiver, wireless remotes, magnetic sticker, cables.
     /home/user/envs/measure/bin/python /home/user/packets/mwm-phase/tools/packet.py
It needs the private raw folder /home/user/raw/mwm-phase/ (see fetch.py). Every number is one of:
     pub(…) stated by the maker     tp(…) stated by someone else (shop, review)     photo(…) measured on a picture     est(…) estimate with its reason

Frame: x right, y toward the player (0 = rear edge of the metal sleeve), z up from the desk. Dock A is the left one.
Heights in this file are first counted from the underside of the metal sleeve (0 to 25.0) and lifted by the rubber pads with up().
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "mwm-phase"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
S = P.source

# ---- 1. SOURCES ---------------------------------------------------------------------------------------------------------------
# words
S(
    "STORE",
    url="https://store.phasedj.com/products/phase-essential",
    title="Maker's store: Phase Essential, sizes, weights, what is in the box",
    kind="page",
)
S(
    "MAN",
    "66f2c8ed8e43d7c64911ae57_Phase_User_Manual_EN_-_official_version.pdf",
    page=4,
    title="Phase User Manual (EN) p.4: names of the pieces, box content",
)
S(
    "BON",
    url="https://www.bonedo.de/artikel/mwm-phase-essential-und-phase-ultimate-test/",
    title="bonedo.de test of Phase Essential and Phase Ultimate: sizes, material, versions",
    kind="page",
)
S(
    "SUP_RATTLE",
    url="https://support.phasedj.com/support/solutions/articles/201000076772-phase-essential-receiver-rattling-sound-what-it-i",
    title="Maker's support: metal weight plate glued inside the receiver",
    kind="page",
)
S(
    "SUP_PINS",
    url="https://support.phasedj.com/support/solutions/articles/201000077488-damaged-or-stuck-pins-on-phase-essential-remote-o",
    title="Maker's support: 6 spring pins in each dock, 6 contacts on each remote",
    kind="page",
)
S("FCC", url="https://fccid.io/2ARK6-M0501", title="FCC filing 2ARK6-M0501 (receiver); the site turns our tool away", kind="page")
# real photos of the receiver
S(
    "TOP",
    "sera_phase-essential-top-down-flat-xl.jpg",
    title="Receiver with docked remotes from straight above (real photo)",
    tag="photo",
    tol=0.15,
)
S(
    "B06",
    "bonedo_06_MWM_Phase_DVS_Ultimate.jpg",
    title="Receiver with empty docks from the front left (real photo)",
    tag="photo",
    tol=0.2,
)
S(
    "B00",
    "googleapis_00_MWM_Phase-Ultimate_Essential_DVS_Test.jpg",
    title="Receiver from the rear with four remotes, Phase Ultimate (real photo)",
    tag="photo",
    tol=0.2,
)
S(
    "B09",
    "googleapis_MWM_Phase-Essential_09-2048x1205.jpg",
    title="Receiver with docked remotes from the front (real photo)",
    tag="photo",
    tol=0.2,
)
S(
    "B08",
    "bonedo_08_MWM_Phase_DVS_Ultimate.jpg",
    title="Receiver standing on its side, remotes stacked beside it (real photo)",
    tag="photo",
    tol=0.2,
)
S(
    "SIDE",
    "energyson_phase-dj-essential_d028dd.jpg",
    title="Studio photo, left side straight on (under a clear lid)",
    tag="photo",
    tol=0.15,
)
S(
    "REAR",
    "energyson_phase-dj-essential_2d50f8.jpg",
    title="Studio photo, rear straight on (under a clear lid)",
    tag="photo",
    tol=0.15,
)
S("FRONT", "energyson_phase-dj-essential.jpg", title="Studio photo, front straight on (under a clear lid)", tag="photo", tol=0.15)
S("UNDER", "imageflux_2026_12_03_15_59_55.jpg", title="Used unit from straight below (Hard Off)", tag="photo", tol=0.3)
S("USEDL", "imageflux_2026_12_03_16_00_06.jpg", title="Used unit: left side and front end (Hard Off)", tag="photo", tol=0.3)
S(
    "USEDR",
    "imageflux_2026_12_03_16_00_18.jpg",
    title="Used unit: right side and rear with the sockets (Hard Off)",
    tag="photo",
    tol=0.3,
)
S("USEDT", "imageflux_2026_12_03_15_59_43.jpg", title="Used unit from above (Hard Off)", tag="photo", tol=0.3)
# maker renders
S(
    "MS1",
    "musicstore_phase-essential_1_DJE0006899-000.jpg",
    title="Maker render: receiver with empty docks and two remotes from straight above",
    tag="photo",
    tol=0.15,
)
S(
    "MS6",
    "musicstore_phase-essential_6_DJE0006899-000.jpg",
    title="Maker render: receiver with docked remotes from straight above",
    tag="photo",
    tol=0.15,
)
S(
    "HERO",
    "musicstore_phase-essential_5_DJE0006899-000.jpg",
    title="Maker render: receiver at an angle, remote B lifted out of its dock",
    tag="photo",
    tol=0.2,
)
S("REARR", "sera_phase-reciever-reverse-xl.jpg", title="Maker render: rear straight on", tag="photo", tol=0.15)
S(
    "DJK",
    "djkit_phase-dvs-essential.jpg",
    title="Maker render, 2,018 px: receiver with empty docks and two remotes from straight above",
    tag="photo",
    tol=0.15,
)
# remote
S("RTOP", "sera_phase-remote-top-down-flat-xl.jpg", title="Maker render: remote from straight above", tag="photo", tol=0.1)
S("RBOT", "sera_phase-remote-reverse-xl.jpg", title="Maker render: remote from straight below", tag="photo", tol=0.1)
S(
    "B11",
    "googleapis_MWM_Phase-Essential_11-2048x1205.jpg",
    title="Two remotes from above at an angle (real photo)",
    tag="photo",
    tol=0.15,
)
S(
    "B12",
    "bonedo_MWM_Phase-Essential_12-2048x1204.jpg",
    title="Two remotes, undersides with contacts and label (real photo)",
    tag="photo",
    tol=0.15,
)
S(
    "B22",
    "googleapis_MWM_Phase-Essential_22-2048x1205.jpg",
    title="Remote on a record over the spindle, light bar lit (real photo)",
    tag="photo",
    tol=0.2,
)
S("R5T", "shopify_1643203859_IMG_1684822.jpg", title="Real remote from straight above (shop photo)", tag="photo", tol=0.3)
S("R5B", "shopify_1643203859_IMG_1684823.jpg", title="Real remote from straight below (shop photo)", tag="photo", tol=0.3)
# sticker, cables, box
S(
    "STK",
    "phasedj_pack4_1cc5bd51-0e51-4e00-9dea-543c769e2bfc.png",
    title="Maker picture: the four magnetic stickers from above",
    tag="photo",
    tol=0.3,
)
S(
    "STKREC",
    "bonedo_MWM_Phase-Essential_24.jpg",
    title="Magnetic sticker on a record, backing half pulled off (real photo)",
    tag="photo",
    tol=0.4,
)
S(
    "STKSLIP",
    "energyson_phase-stickers_d0c2e3.jpg",
    title="Magnetic sticker on a slipmat over the spindle, remote above it (real photo)",
    tag="photo",
    tol=0.4,
)
S(
    "CAB",
    "bonedo_MWM_Phase-Essential_08-2048x1205.jpg",
    title="RCA cables and USB cable out of the box (real photo)",
    tag="photo",
    tol=0.8,
)
S(
    "CABM",
    "phasedj_pack3_9ccf572a-bb2e-4b0c-a72b-4d8a4dcb0db6.png",
    title="Maker picture: USB cable and RCA cables",
    tag="photo",
    tol=1.0,
)
S(
    "BOX4",
    "bonedo_05_MWM_Phase_DVS_Ultimate.jpg",
    title="Everything in the box of Phase Ultimate: receiver, four remotes (real photo)",
    tag="photo",
    tol=1.0,
)
S(
    "BOX2",
    "bonedo_MWM_Phase-Essential_19-2048x1205.jpg",
    title="Everything in the box of Phase Essential: receiver, two remotes (real photo)",
    tag="photo",
    tol=1.0,
)
# parts with a known size
S(
    "USBSTD",
    url="https://raw.githubusercontent.com/seuscq/books/master/usb_20.pdf#page=124",
    title="USB 2.0 standard p.124: size of the type B socket (from the shared list of standard parts)",
    kind="page",
)
S(
    "USBFOOT",
    url="https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Connector_USB.pretty/USB_B_OST_USB-B1HSxx_Horizontal.kicad_mod",
    title="USB type B socket OST USB-B1HS: 12.1 mm wide (from the shared list of standard parts)",
    kind="page",
)
S(
    "RCASTD",
    url="https://cloud.kycon.com/Pub_Eng_Draw/KLPX-0848A-2-x.pdf",
    title="RCA socket Kycon KLPX-0848A: barrel 8.3 mm (from the shared list of standard parts)",
    kind="page",
)


# ---- 2. SHAPES: small helpers -----------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=8):
    """points on a circle from a0 to a1 (degrees, counted from +x toward +y)"""
    return [
        [cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))]
        for i in range(n + 1)
    ]


def soft(points, r, n=6):
    """a polygon with round corners; r = one radius or a list, one for each point (0 = sharp)"""
    out, count = [], len(points)
    for i, p in enumerate(points):
        q = r[i] if isinstance(r, (list, tuple)) else r
        a, b = points[i - 1], points[(i + 1) % count]
        u = [a[0] - p[0], a[1] - p[1]]
        v = [b[0] - p[0], b[1] - p[1]]
        lu, lv = math.hypot(*u), math.hypot(*v)
        u, v = [u[0] / lu, u[1] / lu], [v[0] / lv, v[1] / lv]
        half = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1]))) / 2
        if q < 0.01 or half > 1.56:
            out.append([p[0], p[1]])
            continue
        long = min(q / math.tan(half), 0.49 * lu, 0.49 * lv)
        q = long * math.tan(half)
        m = [u[0] + v[0], u[1] + v[1]]
        lm = math.hypot(*m)
        c = [p[0] + m[0] / lm * q / math.sin(half), p[1] + m[1] / lm * q / math.sin(half)]
        s, e = [p[0] + u[0] * long, p[1] + u[1] * long], [p[0] + v[0] * long, p[1] + v[1] * long]
        a0, a1 = math.atan2(s[1] - c[1], s[0] - c[0]), math.atan2(e[1] - c[1], e[0] - c[0])
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [[c[0] + q * math.cos(a0 + d * k / n), c[1] + q * math.sin(a0 + d * k / n)] for k in range(n + 1)]
    return [[round(x, 3), round(y, 3)] for x, y in out]


def move(points, dx=0.0, dy=0.0, sx=1.0):
    return [[round(sx * x + dx, 3), round(y + dy, 3)] for x, y in points]


def rect(w, d):
    return [[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2]]


# ---- 3. THE RECEIVER IN NUMBERS ------------------------------------------------------------------------------------------------------
# joint solution of five real photos (TOP, B06, B00, B09, B08) for one shell; scale: height of the sleeve 25 mm = 124 mm depth
SW, K, T, R = (
    77.24,
    0.0436,
    1.43,
    2.09,
)  # sleeve: width at the desk if its lower corners were sharp, lean of the sides (mm for each mm of height), sheet, bend outside
PAD = photo(0.4, "SIDE", "rubber pads below the edge of the sleeve", 0.2)
HS = photo(25.0, "TOP", "height of the sleeve without its pads", 0.15)
lean = lambda z: K * float(z)  # how far the outer face of the sleeve stands in at height z
OX = 0.09  # the lower corners of the sleeve are round, so its true side is 0.09 mm inside the sharp corner
W = photo(SW - 2 * OX, "TOP", "widest place of the sleeve, joint solution of five photos", 0.3)
D = photo(124.13, "TOP", "length of the sleeve, joint solution of five photos", 0.3)
H = photo(float(HS) + float(PAD), "TOP", "top of the sleeve above the desk", 0.25)
FOOT = PAD
up = lambda z: round(float(PAD) + float(z), 3)  # height above the desk of a height above the underside of the sleeve
X = lambda x: round(x - OX, 3)  # places were read from the sharp corner
MX = lambda x: round(SW - x - OX, 3)  # the same place in dock B (mirror)

Y1, Y2 = 18.10, 114.82  # the top of the sleeve is cut away between these
ZF = 22.87  # black top face
ZB = T + 0.02  # underside of the base plate
YR, YF = 2.92, 124.13 - 1.74  # rear plate and front panel stand back from the edges of the sleeve
FL = 15.0  # floor of the docks

P.identity = dict(
    brand="MWM",
    model="Phase (Phase Essential, Phase Ultimate)",
    maker="MWM (Music World Media), Paris; assembled in China",
    category="wireless DVS receiver with remotes (controller accessory)",
    decks=2,
    mixer_channels=0,
    year_released=tp(2019, "BON", "sold since 2019"),
    status="current",
    colours=["dark blue-grey aluminium with black plastic"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(0.3, "TOP", "cut ends of the sheet, seen from above", 0.2),
    published=dict(
        width_mm=tp(77, "BON", "size in the test: 25 x 124 x 77 mm"),
        depth_mm=pub(124, "STORE", "12.4 cm"),
        height_mm=tp(25, "BON", "size in the test"),
        weight_kg=pub(0.223, "STORE", "223 g"),
    ),
    feet=dict(count=2, dia_mm=None, centres_mm=None, note="two rubber pads, one under each band of the sleeve"),
    engine=dict(
        body_color="#1a1a1b",
        face_color="#1c1c1d",
        top_color="#1c1c1d",
        legend_color="#e9e9ec",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)

# ---- 4. PIECES OF THE RECEIVER ------------------------------------------------------------------------------------------------------
mid = float(D) / 2
half = SW / 2
OUT = soft([[-half, 0], [half, 0], [half - lean(25), 25], [-half + lean(25), 25]], R, 8)
c = math.hypot(1, K)
inner = lambda z, gap=0.0: half - lean(z) - T * c - gap  # half width inside the sleeve at height z
INN = soft([[-inner(T), T], [inner(T), T], [inner(25 - T), 25 - T], [-inner(25 - T), 25 - T]], R - T, 6)
ZW, ZL = 14.3, 4.7  # lower edge of the side windows, upper edge of the cut along the desk
rear_edge = lambda z: Y1 + (25 - z) * 0.41  # slanted ends of the window, side view
front_edge = lambda z: Y2 - (25 - z) * 0.3814
WIN = soft(
    [
        [rear_edge(27) - mid, up(27)],
        [front_edge(27) - mid, up(27)],
        [front_edge(ZW) - mid, up(ZW)],
        [rear_edge(ZW) - mid, up(ZW)],
    ],
    [0, 0, 1.7, 1.7],
    8,
)
low_rear = lambda z: 18.70 + z * 0.3166
low_front = lambda z: 114.47 - z * 0.294
LOW = soft(
    [[low_rear(-2) - mid, up(-2)], [low_rear(ZL) - mid, up(ZL)], [low_front(ZL) - mid, up(ZL)], [low_front(-2) - mid, up(-2)]],
    [0, 1.6, 1.6, 0],
    8,
)
GAP, RG = 0.8, 0.9  # seam in the middle of the underside, its corners are round


def seam(y0, y1):
    """cutter for the seam under one band: a slot whose two ends open like a trumpet"""
    g, r, far = GAP / 2, RG, 1.0
    left = (
        [[-g - r, y0 - far], [-g - r, y0]] + arc(-g - r, y0 + r, r, -90, 0) + arc(-g - r, y1 - r, r, 0, 90) + [[-g - r, y1 + far]]
    )
    return [[round(x, 3), round(y - mid, 3)] for x, y in left + [[-x, y] for x, y in left[::-1]]]


P.part(
    "sleeve",
    "Metal sleeve round the receiver",
    "chassis",
    dict(w=W, d=D, h=HS),
    look=dict(type="chassis"),
    dims=dict(
        sheet=photo(T, "REARR", "thickness of the bent sheet", 0.05),
        bend_r_outside=photo(R, "REARR", "outside radius of the four bends", 0.1),
        width_at_top=photo(SW - 2 * lean(25), "TOP", "width of the upper face if its corners were sharp", 0.3),
        side_lean_deg=photo(2.5, "REARR", "both sides lean inward going up", 0.2),
        rear_band_top=photo(Y1, "TOP", "length of the rear band on the upper face", 0.1),
        front_band_top=photo(float(D) - Y2, "TOP", "length of the front band on the upper face", 0.1),
        window_sill=photo(ZW, "SIDE", "lower edge of the side window above the underside of the sleeve", 0.4),
        low_cut=photo(ZL, "SIDE", "upper edge of the cut along the desk above the underside of the sleeve", 0.2),
        seam_gap=photo(GAP, "UNDER", "gap of the seam in the middle of the underside", 0.2),
        seam_corner_r=photo(RG, "UNDER", "round corners at both ends of the seam", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP",
        tol=0.2,
        base="the desk; the sleeve itself begins at the thickness of the rubber pads",
        solids=[
            dict(pts=move(OUT, 0, float(PAD)), d=float(D)),
            dict(pts=move(INN, 0, float(PAD)), d=float(D) + 6, cut=True),
            dict(side=WIN, w=SW + 10, cut=True),
            dict(side=LOW, w=SW + 10, cut=True),
            dict(xy=seam(0, low_rear(0)), h=2.6, at=[0, 0, -0.6], cut=True),
            dict(xy=seam(low_front(0), float(D)), h=2.6, at=[0, 0, -0.6], cut=True),
        ],
    ),
    material="aluminium sheet, bent (the maker calls it high-quality aluminium reinforcement)",
    colour="#4b4c54",
    finish="aluminium, fine bead-blasted, anodised dark blue-grey, half matt",
    detail=[
        "One sheet bent round the body like a flat tube: both ends are open, the two edges meet in the middle of the underside with a small gap.",
        "The upper face and the upper half of both sides are cut away between the two bands; the cut has slanted ends and round lower corners.",
        "Along the desk the sheet is cut away between the bands as well, so that one strip is left on each side.",
    ],
    mount="holds the black body from outside; how it is fixed cannot be seen",
    refs=[
        ("TOP", "outline and both bands from above"),
        ("SIDE", "left side: window, strip and lower cut"),
        ("REAR", "section of the sheet with its bends and the seam"),
        ("UNDER", "underside with the seam and both pads"),
        ("USEDR", "right side and sheet edge"),
    ],
    build=[
        "Draw the outer section (trapezoid with round corners), offset it inward by the sheet thickness and pull it along the depth.",
        "Cut the window through the top and both sides, then the lower cut through the underside.",
        "Cut the seam, round its corners, give every edge a 0.15 mm bevel.",
    ],
    unknown=["how the sleeve is fixed to the body"],
)
P.place("sleeve", "sleeve", float(W) / 2, mid, 0)

# black body: one block with two docks open to the outer sides
B0 = 3.0  # where the housing stands on the base plate, above the underside of the sleeve
HB = ZF - B0
sec = lambda z, gap=0.06: inner(z, gap)
BODY = soft([[-sec(B0), 0], [sec(B0), 0], [sec(ZF), HB], [-sec(ZF), HB]], [0, 0, 0.5, 0.5], 5)
BD, BY = YF - YR, (YF + YR) / 2
DX0, DX1, DY0, DY1 = 3.3, 30.61, 41.0, 109.26  # opening of dock A in the black top face
DW, DD = DX1 - DX0, DY1 - DY0
fz = lambda z: round(z - B0, 3)
dock = [[2.0, fz(FL)], [1.5, fz(FL + 0.12)], [1.15, fz(FL + 0.5)], [0.95, fz(FL + 1.0)], [0, fz(ZF)], [0, fz(ZF + 2)]]
KX0, KX1, KY0, KY1 = 7.27, 27.62, 25.4, 37.11  # opening of key A
bx = lambda x: round(x - half, 3)  # x inside the housing, from its middle
by = lambda y: round(y - BY, 3)
side_gap = [[by(43.3), fz(ZF + 2)], [by(46.45), fz(16.45)], [by(103.55), fz(16.45)], [by(106.7), fz(ZF + 2)]]
PW, PH, PZ = 69.6, 18.1, 12.5  # rear plate and its middle height
cuts = []
for s in (1, -1):
    m = lambda x: round(s * bx(x), 3)
    cuts += [
        dict(inset=dock, w=round(DW, 3), d=round(DD, 3), r=2.1, at=[m((DX0 + DX1) / 2), by((DY0 + DY1) / 2), 0], cut=True),
        dict(side=soft(side_gap, [0, 0.8, 0.8, 0], 6), w=4.0, at=[m(2.6), 0, 0], cut=True),
        dict(
            box=[round(KX1 - KX0, 3), round(KY1 - KY0, 3), 4],
            r=1.3,
            at=[m((KX0 + KX1) / 2), by((KY0 + KY1) / 2), fz(ZF - 2.0)],
            cut=True,
        ),
    ]
P.part(
    "housing",
    "Black body with two docks",
    "panel",
    dict(
        w=photo(2 * sec(B0), "REARR", "fills the sleeve from side to side", 0.2),
        d=photo(BD, "B09", "from the rear plate to the front panel", 0.3),
        h=photo(HB, "TOP", "up to the black top face", 0.3),
    ),
    look=dict(type="panel"),
    dims=dict(
        top_face_below_sleeve=photo(25 - ZF, "TOP", "the black face lies lower than the bands", 0.15),
        dock_floor_below_top=photo(ZF - FL, "B06", "depth of the docks", 0.3),
        dock_w=photo(DW, "B06", "width of a dock at the top face", 0.3),
        dock_d=photo(DD, "TOP", "length of a dock at the top face", 0.2),
        dock_corner_r=photo(2.1, "MS1", "corners of a dock at the top face", 0.3),
        dock_lip_h=photo(16.45 - FL, "B06", "low lip on the open side of a dock above its floor", 0.3),
        front_set_back=photo(1.74, "B09", "front panel behind the edge of the sleeve", 0.15),
        rear_set_back=photo(2.92, "REARR", "rear plate behind the edge of the sleeve", 0.3),
        key_well_w=photo(KX1 - KX0, "MS1", "opening round a key", 0.15),
        key_well_d=photo(KY1 - KY0, "MS1", "opening round a key", 0.15),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B06",
        tol=0.3,
        base="the seam with the base plate",
        solids=[dict(pts=BODY, d=round(BD, 3))]
        + cuts
        + [dict(box=[PW + 0.5, PH + 0.5, 0.9], r=1.4, at=[0, by(YR + 0.8), fz(PZ)], axis=[0, -1, 0], cut=True)],
    ),
    material="ABS (est); the test calls it a plastic chassis",
    colour="#1a1a1b",
    finish="very fine matt grain",
    detail=[
        "Both docks are open to the outer side of the receiver: there only a low lip stands, and the side wall is cut down with slanted ends.",
        "The dock walls lean outward going up; their corners and the edge of the floor are round.",
    ],
    mount="slides into the sleeve; its top face lies 2.1 mm below the bands",
    refs=[
        ("B06", "both docks, empty"),
        ("TOP", "outline of the docks"),
        ("MS1", "docks and key openings from above"),
        ("SIDE", "side wall with its slanted ends"),
        ("FRONT", "flat front panel"),
    ],
    build=[
        "Pull the section along the depth.",
        "Cut the docks, the side openings and the wells of the keys.",
        "Cut the seat of the rear plate.",
        "Round every edge 0.3 mm.",
    ],
    unknown=["wall thickness, screws and clips inside"],
)
P.place("housing", "housing", float(W) / 2, BY, up(B0))

BASE = [[-sec(ZB) + 0.35, 0], [sec(ZB) - 0.35, 0], [sec(ZB), 0.35], [sec(B0), B0 - ZB], [-sec(B0), B0 - ZB], [-sec(ZB), 0.35]]
P.part(
    "base_plate",
    "Base plate",
    "panel",
    dict(
        w=photo(2 * sec(ZB), "UNDER", "between the two side strips of the sleeve", 0.3),
        d=photo(BD, "UNDER", "runs on under both bands", 1.0),
        h=est(B0 - ZB, "the seam to the body is hidden behind the side strips; usual wall of a moulded cover", 0.7),
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="pts", pts=[[round(x, 3), round(z, 3)] for x, z in BASE], c="photo", src="UNDER", tol=0.4, base="its underside"
    ),
    material="plastic (est)",
    colour="#232428",
    finish="matt, smooth",
    detail=["Flat, no screws and no vents. Text and signs in dark grey ink near the front edge."],
    mount="lies on the inside of the sleeve",
    refs=[("UNDER", "the whole plate with its print"), ("SIDE", "its edge in the lower cut")],
    build=["Pull the outline along the depth."],
    unknown=["whether it is a piece of its own or one with the body"],
)
P.place("base_plate", "base_plate", float(W) / 2, BY, up(ZB), parent="housing")

# rear plate
UX, UZ, UW, UH = (59.99 + 71.30) / 2, (5.955 + 16.26) / 2, 12.0, 10.9
RX = [10.28 + 13.367 * i for i in range(4)]
RZ = 10.0
rear_hole = lambda x, z: [-(x - half), -(z - PZ)]  # seen from behind: right and down, from the middle of the plate
ring_hole = lambda x, z, dia, n=40: [
    [
        round(rear_hole(x, z)[0] + dia / 2 * math.cos(2 * math.pi * i / n), 3),
        round(rear_hole(x, z)[1] + dia / 2 * math.sin(2 * math.pi * i / n), 3),
    ]
    for i in range(n)
]
usb_hole = [[round(x + rear_hole(UX, UZ)[0], 3), round(y + rear_hole(UX, UZ)[1], 3)] for x, y in rect(UW + 0.4, UH + 0.4)]
P.part(
    "rear_plate",
    "Rear plate",
    "panel",
    dict(
        w=photo(PW, "REARR", "inside its fine groove", 0.2),
        d=photo(PH, "REARR", "inside its fine groove", 0.2),
        h=est(0.8, "a thin plate; only its outline can be seen", 0.4),
    ),
    look=dict(type="panel"),
    dims=dict(
        rca_hole_dia=photo(9.3, "REAR", "dark ring round each RCA socket", 0.2),
        corner_r=photo(1.2, "REARR", "corners of the plate", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="REARR",
        tol=0.2,
        base="its back",
        solids=[dict(xy=soft(rect(PW, PH), 1.2), holes=[usb_hole] + [ring_hole(x, RZ, 9.3) for x in RX], h=0.8)],
    ),
    material="ABS (est)",
    colour="#191919",
    finish="fine matt grain",
    detail=["Flush with the rear of the body, a fine groove runs round it."],
    mount="let into the rear of the body",
    refs=[("REAR", "plate, groove, sockets and signs"), ("REARR", "the same as a render"), ("USEDR", "the same on a used unit")],
    build=["Pull the outline up, cut the openings of the sockets."],
)
P.place("rear_plate", "rear_plate", float(W) / 2, YR + 0.8, up(PZ), face="rear", parent="housing")

# keys
KW, KD, KH = 27.12 - 8.02, 36.29 - 26.26, 1.87
P.part(
    "key",
    "Setup key A or B",
    "button",
    dict(
        w=photo(KW, "MS1", "outline of the key", 0.15),
        d=photo(KD, "MS1", "outline of the key", 0.15),
        h=photo(KH + 1.5, "B06", "from the floor of its well; 1.87 above the black face", 0.3),
    ),
    look=dict(type="button", style="setup", light="#5a7dff"),
    dims=dict(
        above_face=photo(KH, "B06", "top of the key above the black face", 0.15),
        light_bar_w=photo(13.87, "B09", "light bar", 0.2),
        light_bar_d=photo(0.52, "MS1", "light bar", 0.15),
        corner_r=photo(1.0, "MS1", "corners", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B06",
        tol=0.2,
        base="1.5 mm below the black face",
        solids=[
            dict(inset=[[0, 0], [0, 2.75], [0.18, 3.1], [0.5, 3.29], [0.85, 3.37]], w=round(KW, 2), d=round(KD, 2), r=1.0),
            dict(box=[13.87, 0.52, 0.04], at=[0, 33.89 - (26.26 + 36.29) / 2, 3.35], colour="#8b93a6"),
        ],
    ),
    light=dict(colour="#5a7dff", where="the thin bar near the front edge of the key", off="light blue-grey"),
    material="silicone rubber or soft-touch plastic (est)",
    colour="#232326",
    finish="matt",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual travel of a small key", 0.3)),
    mount="stands in a well of the black body with a dark gap round it",
    refs=[
        ("B06", "both keys, raised with a bevelled edge"),
        ("B09", "letter and light bar"),
        ("MS1", "outline and gap"),
        ("MAN", "name: A & B setup buttons"),
    ],
    build=["Rounded box with a bevelled top edge.", "Lay the light bar into it.", "Print the letter."],
)

# spring pins and posts
PINX = [9.45, 11.77, 14.53, 17.39, 20.12, 22.43]
PINY = [57.97, 56.28, 55.42, 55.41, 56.26, 57.95]
P.part(
    "pin",
    "Spring contact pin",
    "terminal",
    dict(
        dia=photo(1.1, "B06", "collar of a pin", 0.2),
        h=photo(1.3, "B06", "above the floor of the dock when nothing presses on it", 0.3),
    ),
    look=dict(type="terminal", style="pogo_pin"),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [0.55, 0], [0.55, 0.45], [0.42, 0.55], [0.38, 1.05], [0.2, 1.25], [0, 1.3]],
        c="photo",
        src="B06",
        tol=0.15,
        base="floor of the dock",
    ),
    material="brass, gold plated (the test names gold contacts)",
    colour="#d9a93a",
    finish="metal, polished gold",
    motion=dict(kind="press", axis="z", travel_mm=est(0.9, "the pin is pushed in until the remote lies on the floor", 0.4)),
    refs=[("B06", "six pins of dock B"), ("B00", "pins of both docks"), ("SUP_PINS", "six pins in each dock")],
    build=["Revolve the profile."],
)
P.part(
    "post",
    "Post in the dock",
    "other",
    dict(dia=photo(6.2, "B06", "foot of the post", 0.3), h=photo(1.0, "B06", "above the floor of the dock", 0.4)),
    look=dict(type="post"),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [3.1, 0], [3.1, 0.25], [2.7, 0.9], [2.45, 1.0], [0, 1.0]],
        c="photo",
        src="B06",
        tol=0.3,
        base="floor of the dock",
    ),
    material="same plastic as the body, moulded with it",
    colour="#1a1a1b",
    finish="matt",
    detail=["Fits into the hole of the remote and centres it over the pins."],
    refs=[("B06", "posts of both docks"), ("MS1", "from above")],
    build=["Revolve the profile, join it with the floor of the dock."],
)

# level lights
P.part(
    "level_dot",
    "Battery level light",
    "led",
    dict(dia=photo(0.55, "MS1", "one dot", 0.15), h=est(0.05, "flush with the face", 0.05)),
    look=dict(type="led", style="dot"),
    light=dict(colour="#ffffff", where="the dot", off="hardly visible in the black face"),
    material="light guide in a hole of the body",
    colour="#3a3a3e",
    finish="matt",
    refs=[
        ("MS1", "five dots in front of each dock"),
        ("TOP", "the same on a real unit"),
        ("MAN", "name: remote battery level indicator"),
    ],
    build=["A flat disc in the face."],
)

# sockets
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(UW, "REAR", "outside of the metal shell", 0.15),
        hgt=photo(UH, "REAR", "outside of the metal shell", 0.2),
        protrude=photo(0.1, "USEDR", "its rim lies about level with the rear plate", 0.3),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening=tp(8.45, "USBSTD", "width of the opening", 0.1), opening_h=tp(7.78, "USBSTD", "height of the opening", 0.1)
    ),
    profile=dict(
        kind="solids",
        c="3p",
        src="USBSTD",
        tol=0.2,
        base="inside the receiver; the rim stands level with the rear plate",
        solids=[
            dict(
                xy=soft(rect(UW, UH), 0.4),
                holes=[
                    soft([[-4.225, -3.89], [4.225, -3.89], [4.225, 2.26], [2.595, 3.89], [-2.595, 3.89], [-4.225, 2.26]], 0.38)
                ],
                h=0.1,
                colour="#cfcac2",
                metal=True,
            ),
        ],
    ),
    standard="usb_b_receptacle",
    material="steel, nickel plated; black plastic insert",
    colour="#cfcac2",
    finish="metal, nickel",
    detail=["Mounted upside down: the cut corners of the opening point to the desk."],
    refs=[("REAR", "the socket on a real unit"), ("USEDR", "the same on a used unit"), ("USBSTD", "size of the opening")],
    build=["Shell with the standard opening, insert, four contacts."],
)
for col, name, hexa in (("white", "left", "#e4e8ea"), ("red", "right", "#b8404a")):
    P.part(
        f"rca_{col}",
        f"RCA socket, {col} ({name} channel)",
        "socket",
        dict(
            dia=photo(8.3, "REAR", "gold barrel, the usual size of an RCA socket", 0.15),
            protrude=photo(0.2, "USEDR", "the barrel ends about level with the rear plate", 0.4),
        ),
        look=dict(type="socket", style=f"rca_{col}"),
        profile=dict(
            kind="solids",
            c="photo",
            src="REAR",
            tol=0.2,
            base="inside the receiver",
            solids=[
                dict(
                    rz=[[3.15, 0], [4.15, 0], [4.15, 0.05], [3.75, 0.2], [3.35, 0.2], [3.15, 0.1], [3.15, 0]],
                    colour="#d3a545",
                    metal=True,
                ),
                dict(rz=[[1.65, 0], [3.15, 0], [3.15, 0.08], [2.15, 0.08], [1.65, 0], [1.65, 0]], colour=hexa),
            ],
        ),
        standard="rca_jack_pcb_single_kycon_klpx",
        material="brass, gold plated; plastic insulator",
        colour="#d3a545",
        finish="metal, polished gold",
        refs=[
            ("REAR", "the four sockets on a real unit"),
            ("USEDR", "the same on a used unit"),
            ("RCASTD", "size of the barrel"),
        ],
        build=["Revolve the barrel, then the coloured insulator with its hole."],
    )

# rubber pads
P.part(
    "pad_rear",
    "Rubber pad, rear",
    "foot",
    dict(w=photo(71.5, "UNDER", "from below", 0.5), d=photo(15.1, "UNDER", "from below", 0.4), h=PAD),
    look=dict(type="foot"),
    dims=dict(corner_r=photo(1.3, "UNDER", "corners", 0.4)),
    material="rubber (est)",
    colour="#1d1d1f",
    finish="matt, smooth",
    mount="stuck on the underside of the rear band, across the seam",
    refs=[("UNDER", "whole outline"), ("USEDR", "its edge below the sleeve")],
    build=["Rounded plate."],
)
P.part(
    "pad_front",
    "Rubber pad, front",
    "foot",
    dict(w=photo(71.5, "UNDER", "from below", 0.5), d=photo(6.3, "UNDER", "from below", 0.4), h=PAD),
    look=dict(type="foot"),
    dims=dict(corner_r=photo(1.3, "UNDER", "corners", 0.4)),
    material="rubber (est)",
    colour="#1d1d1f",
    finish="matt, smooth",
    mount="stuck on the underside of the front band, across the seam",
    refs=[("UNDER", "whole outline"), ("USEDL", "its edge below the sleeve")],
    build=["Rounded plate."],
)
P.place("pad_rear", "pad_rear", float(W) / 2, photo(9.6, "UNDER", "middle", 0.4), 0, parent="sleeve")
P.place("pad_front", "pad_front", float(W) / 2, photo(119.4, "UNDER", "middle", 0.4), 0, parent="sleeve")

# places on the receiver
for s, name, xk in (("a", "A", X((8.02 + 27.12) / 2)), ("b", "B", MX((8.02 + 27.12) / 2))):
    at = lambda x: X(x) if s == "a" else MX(x)
    P.put(
        "key",
        f"receiver.key_{s}",
        (photo(xk, "MS1", "middle of the key", 0.15), photo((26.26 + 36.29) / 2, "MS1", "middle of the key", 0.15)),
        "receiver",
        f"Setup {name}",
        z_base=up(ZF - 1.5),
        label=name,
        manual_ref="A & B setup buttons",
    )
    order = range(6) if s == "a" else range(5, -1, -1)
    for n, i in enumerate(order, 1):
        P.put(
            "pin",
            f"dock_{s}.pin_{n}",
            (
                photo(at(PINX[i]), "B06", "pin, solved on two photos", 0.12),
                photo(PINY[i], "B06", "pin, solved on two photos", 0.12),
            ),
            f"dock_{s}",
            f"Dock {name} pin {n}",
            z_base=up(FL),
        )
    P.place(
        "post",
        f"dock_{s}.post",
        photo(at(16.04), "B06", "middle of the post", 0.15),
        photo(64.4, "B06", "middle of the post", 0.15),
        up(FL),
        parent="housing",
    )
    for n in range(5):
        x = 16.0 + (n - 2) * 2.007
        P.put(
            "level_dot",
            f"dock_{s}.level_{n + 1}",
            (
                photo(X(x) if s == "a" else X(SW - 16.0 + (n - 2) * 2.007), "MS1", "dot", 0.1),
                photo(112.03, "TOP", "row of dots", 0.15),
            ),
            f"dock_{s}",
            f"Battery level {name} {n + 1}",
            z_base=up(ZF),
        )
P.put(
    "usb_b",
    "rear.usb",
    (photo(X(UX), "REARR", "middle of the socket", 0.15), photo(up(UZ), "REARR", "middle of the socket", 0.2)),
    "rear",
    "USB port",
    face="rear",
    face_y=YR,
    manual_ref="USB port",
)
for i, (col, ch) in enumerate((("red", "A"), ("white", "A"), ("red", "B"), ("white", "B"))):
    P.put(
        f"rca_{col}",
        f"rear.out_{ch.lower()}_{'r' if col == 'red' else 'l'}",
        (photo(X(RX[i]), "REARR", "middle of the socket", 0.1), photo(up(RZ), "REARR", "middle of the socket", 0.15)),
        "rear",
        f"Output {ch} {'right' if col == 'red' else 'left'}",
        face="rear",
        face_y=YR,
        manual_ref="A & B output channels",
    )

# ---- 5. THE REMOTE ---------------------------------------------------------------------------------------------------------------------
# joint solution of the two straight renders, two receiver renders and the photo TOP. Own frame: middle of the remote, z from its underside
RT = 8.06  # thickness
RW, RL, RWT, RLT = 25.36, 66.72, 24.06, 65.66  # widest outline, top face
HOLE = -10.56  # middle of the hole, toward the rear
Z1, Z2 = RT - 6.09, RT - 7.10  # widest line; lower end of the grey bevel
RC = 2.6  # corners in plan
OUTR = [[(RW - RWT) / 2, RT], [0, Z1]]
P.part(
    "remote_shell",
    "Remote, upper shell",
    "panel",
    dict(
        w=photo(RW, "RTOP", "widest outline", 0.1),
        d=photo(RL, "RTOP", "widest outline", 0.15),
        h=photo(RT - Z1, "HERO", "from the seam to the top face", 0.1),
    ),
    look=dict(type="panel"),
    dims=dict(
        top_w=photo(RWT, "RTOP", "top face", 0.1),
        top_d=photo(RLT, "RTOP", "top face", 0.1),
        corner_r=photo(RC, "RTOP", "corners in plan", 0.3),
        hole_dia=photo(9.0, "RTOP", "seat of the metal ring", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="RTOP",
        tol=0.15,
        base="seam with the grey lower shell",
        solids=[
            dict(inset=[[0, 0], [0.61, RT - Z1 - 0.35], [0.72, RT - Z1 - 0.1], [0.95, RT - Z1]], w=RW, d=RL, r=RC),
            dict(cyl=[8.8, 12], at=[0, HOLE, -2], cut=True),
            dict(xy=soft(rect(1.3, 25.6), 0.64), h=0.5, at=[0, 14.0, RT - Z1 - 0.3], cut=True),
        ]
        + [
            dict(
                side=[[-22.4, -1], [-22.4, 0.0], [-20.25, 2.4], [-0.75, 2.4], [1.55, 0.0], [1.55, -1]],
                w=0.9,
                at=[s * (RW / 2 - 0.25), 0, 0],
                cut=True,
            )
            for s in (1, -1)
        ],
    ),
    material="plastic (est)",
    colour="#1d1d1e",
    finish="fine matt grain, a little satin",
    detail=[
        "Name on the left side near the front edge (blank zone).",
        "The grey lower shell reaches up into both long sides with a flat trapezoid.",
    ],
    mount="snapped on the lower shell",
    refs=[
        ("RTOP", "from above"),
        ("B11", "left side and top"),
        ("B22", "on a record"),
        ("R5T", "a real one from above"),
        ("HERO", "docked and lifted"),
    ],
    build=[
        "Rounded box with leaning sides and a small bevel round the top.",
        "Cut the hole, the slot of the light bar and the two notches at the sides.",
    ],
)
P.part(
    "remote_base",
    "Remote, lower shell",
    "panel",
    dict(
        w=photo(RW, "RBOT", "outline", 0.1),
        d=photo(RL, "RBOT", "outline", 0.15),
        h=photo(Z1 - Z2 + 2.4, "HERO", "with the trapezoids at the sides", 0.2),
    ),
    look=dict(type="panel"),
    dims=dict(
        bevel_h=photo(Z1 - Z2, "HERO", "bevel round the underside", 0.1),
        side_field_bottom=photo(23.95, "HERO", "trapezoid at each long side, lower length", 0.3),
        side_field_top=photo(19.5, "HERO", "trapezoid at each long side, upper length", 0.3),
        side_field_h=photo(2.4, "HERO", "trapezoid above the seam", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="RBOT",
        tol=0.15,
        base="lower end of the bevel",
        solids=[
            dict(inset=[[0.95, 0], [0.25, 0.7], [0, Z1 - Z2]], w=RW, d=RL, r=RC),
            dict(cyl=[8.8, 5], at=[0, HOLE, -1], cut=True),
        ]
        + [
            dict(
                side=[
                    [-22.3, 0.8],
                    [-22.3, Z1 - Z2],
                    [-20.2, Z1 - Z2 + 2.4],
                    [-0.8, Z1 - Z2 + 2.4],
                    [1.45, Z1 - Z2],
                    [1.45, 0.8],
                ],
                w=0.5,
                at=[s * (RW / 2 - 0.42), 0, 0],
            )
            for s in (1, -1)
        ],
    ),
    material="plastic, metal-look paint (est)",
    colour="#77777b",
    finish="fine sparkling grey, half matt",
    refs=[("B12", "bevel and side"), ("B11", "grey line and trapezoid at the side"), ("RBOT", "from below")],
    build=["Rounded box with a bevel round the underside.", "Add the two flat trapezoids at the long sides."],
    unknown=["whether it is painted plastic or metal"],
)
WX, WY = 6.03, 26.77  # window in the pad
contacts = [(1.46, -19.85), (4.25, -18.94), (6.60, -17.23)]


def fan(r0, r1, a, grow=0.0):
    """part of a ring round the hole, open by +-a degrees to the rear"""
    return arc(0, HOLE, r1 + grow, -90 - a, -90 + a, 24) + arc(0, HOLE, r0 - grow, -90 + a, -90 - a, 24)


window = soft(
    [
        [-WX, -WY],
        [WX, -WY],
        [WX, -20.6],
        [7.7, -19.7],
        [9.1, -18.2],
        [9.4, -17.1],
        [WX + 0.35, -14.6],
        [WX, -13.9],
        [WX, WY],
        [-WX, WY],
        [-WX, -13.9],
        [-WX - 0.35, -14.6],
        [-9.4, -17.1],
        [-9.1, -18.2],
        [-7.7, -19.7],
        [-WX, -20.6],
    ],
    [0.5, 0.5, 0.3, 0.8, 0.5, 0.5, 0.4, 0.3, 0.5, 0.5, 0.3, 0.4, 0.5, 0.5, 0.8, 0.3],
)
P.part(
    "remote_pad",
    "Remote, soft pad on the underside",
    "foot",
    dict(
        w=photo(23.18, "RBOT", "outline", 0.1),
        d=photo(64.72, "RBOT", "outline", 0.2),
        h=photo(Z2, "HERO", "from the bevel to the underside", 0.25),
    ),
    look=dict(type="foot"),
    dims=dict(
        window_w=photo(2 * WX, "RBOT", "window for the label and the magnetic sticker", 0.1),
        window_d=photo(2 * WY, "RBOT", "window", 0.1),
        corner_r=photo(1.4, "RBOT", "corners", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="RBOT",
        tol=0.15,
        base="the underside",
        solids=[dict(xy=soft(rect(23.18, 64.72), 1.4), holes=[window], h=round(Z2, 3))],
    ),
    material="soft rubber or silicone (est)",
    colour="#1b1b1c",
    finish="matt",
    refs=[("RBOT", "outline and window"), ("B12", "a real one"), ("R5B", "another real one from below")],
    build=["Pull the outline up with its window."],
)
P.part(
    "remote_label",
    "Remote, grey field with the print",
    "label",
    dict(
        w=photo(2 * WX, "RBOT", "as the window", 0.1),
        d=photo(2 * WY, "RBOT", "as the window", 0.1),
        h=est(0.15, "sheet of paint or foil on the lower shell", 0.1),
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        c="photo",
        src="RBOT",
        tol=0.2,
        base="the lower shell",
        solids=[
            dict(
                xy=window,
                holes=[
                    [
                        [round(4.5 * math.cos(2 * math.pi * i / 40), 3), round(HOLE + 4.5 * math.sin(2 * math.pi * i / 40), 3)]
                        for i in range(40)
                    ]
                ],
                h=0.15,
            )
        ],
    ),
    material="painted face of the lower shell (est)",
    colour="#656568",
    finish="fine sparkling grey, half matt",
    printed="white: Designed by MWM in Paris - Assembled in China; FCC ID: 2ARK6-M0601 - SN: (own number) - 5V, direct current sign; CE, FCC and bin signs; maker sign in a white box (blank zone)",
    refs=[("B12", "print of a real one"), ("RBOT", "field without print")],
    build=["A thin sheet in the window of the pad."],
)
P.part(
    "remote_fan",
    "Remote, black contact holder",
    "other",
    dict(
        w=photo(17.4, "RBOT", "part of a ring round the hole", 0.2),
        d=photo(6.1, "RBOT", "part of a ring round the hole", 0.2),
        h=est(0.45, "stands a little above the grey field", 0.2),
    ),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        c="photo",
        src="RBOT",
        tol=0.2,
        base="the grey field",
        solids=[
            dict(
                xy=[
                    [round(x, 3), round(y, 3)]
                    for x, y in soft(
                        [
                            [-8.7, -17.05],
                            [-7.2, -18.9],
                            [-4.6, -20.75],
                            [-1.6, -21.6],
                            [1.6, -21.6],
                            [4.6, -20.75],
                            [7.2, -18.9],
                            [8.7, -17.05],
                            [6.3, -15.35],
                            [4.4, -16.9],
                            [1.7, -18.05],
                            [-1.7, -18.05],
                            [-4.4, -16.9],
                            [-6.3, -15.35],
                        ],
                        [0.5, 1.2, 1.5, 2, 2, 1.5, 1.2, 0.5, 0.5, 1.5, 2, 2, 1.5, 0.5],
                        4,
                    )
                ],
                h=0.45,
            )
        ],
    ),
    material="black plastic",
    colour="#1a1a1b",
    finish="matt",
    refs=[("RBOT", "outline"), ("B12", "a real one")],
    build=["Pull the outline up."],
)
P.part(
    "remote_contact",
    "Remote, gold contact",
    "terminal",
    dict(dia=photo(2.0, "RBOT", "one contact", 0.1), h=est(0.08, "flat, level with the holder", 0.05)),
    look=dict(type="terminal", style="contact"),
    material="brass, gold plated (the test names gold contacts)",
    colour="#dfb64d",
    finish="metal, polished gold",
    refs=[("RBOT", "six contacts"), ("B12", "a real one"), ("SUP_PINS", "six contacts on each remote")],
    build=["A flat disc."],
)
P.part(
    "remote_ring",
    "Remote, metal ring of the hole",
    "ring",
    dict(
        dia=photo(9.69, "RTOP", "outside of the ring on the top face", 0.1), h=photo(RT, "HERO", "through the whole remote", 0.3)
    ),
    look=dict(type="ring"),
    dims=dict(hole_dia=photo(7.28, "RTOP", "free hole for the spindle", 0.1)),
    profile=dict(
        kind="revolve",
        rz=[
            [3.64, 0.3],
            [4.35, 0.3],
            [4.35, RT - 0.1],
            [4.84, RT - 0.1],
            [4.84, RT + 0.05],
            [4.7, RT + 0.08],
            [3.64, RT - 1.1],
            [3.64, 0.3],
        ],
        c="photo",
        src="RTOP",
        tol=0.15,
        base="the underside of the remote",
    ),
    material="aluminium or steel (est)",
    colour="#c9cbd0",
    finish="polished metal, bevelled toward the hole",
    refs=[("B11", "bevelled ring on the top face"), ("B12", "its lower end"), ("RTOP", "from above")],
    build=["Revolve the profile."],
)
P.part(
    "remote_collar",
    "Remote, black collar round the hole on the underside",
    "ring",
    dict(dia=photo(10.6, "RBOT", "outside", 0.15), h=est(0.5, "level with the contact holder", 0.25)),
    look=dict(type="ring"),
    profile=dict(
        kind="revolve",
        rz=[[4.4, 0], [5.3, 0], [5.3, 0.4], [5.2, 0.5], [4.4, 0.5], [4.4, 0]],
        c="photo",
        src="RBOT",
        tol=0.2,
        base="the grey field",
    ),
    material="black plastic",
    colour="#171718",
    finish="satin",
    refs=[("RBOT", "dark ring"), ("B12", "a real one")],
    build=["Revolve the profile."],
)
P.part(
    "remote_bar",
    "Remote, light bar",
    "led",
    dict(w=photo(1.2, "RTOP", "width", 0.1), d=photo(25.5, "RTOP", "length", 0.2), h=est(0.3, "a light guide in its slot", 0.2)),
    look=dict(type="led", style="bar"),
    light=dict(
        colour="#7ea2ff",
        where="the bar",
        off="light grey",
        choices="nine colours in the app (white, red, orange, yellow, green, cyan, blue, violet, pink)",
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="RTOP",
        tol=0.15,
        base="floor of its slot",
        solids=[dict(xy=soft(rect(1.2, 25.5), 0.59), h=0.3)],
    ),
    material="milky plastic",
    colour="#9a9ca2",
    finish="satin",
    refs=[("RTOP", "lit"), ("B11", "off"), ("B22", "lit, real")],
    build=["A bar with round ends, level with the top face."],
)


def remote(key, x, y, z, flip=False, parent=None):
    """place every piece of one remote. x, y = middle of the remote, z = its underside (flip: lies on its top face, underside up)"""
    ids = []

    def one(part, name, dx, dy, dz, turn=0):
        id = f"{key}.{name}"
        kw = dict(axis=(0, 0, -1)) if flip else {}
        P.place(
            part,
            id,
            round(x + dx, 3),
            round(y + (-dy if flip else dy), 3),
            round(z + (RT - dz if flip else dz), 3),
            parent=parent if not ids else ids[0],
            **kw,
        )
        ids.append(id)

    one("remote_shell", "shell", 0, 0, Z1)
    one("remote_base", "base", 0, 0, Z2)
    one("remote_pad", "pad", 0, 0, 0)
    one("remote_label", "label", 0, 0, Z2 - 0.15)
    one("remote_fan", "fan", 0, 0, Z2 - 0.6)
    for n, (a, b) in enumerate(
        [(-6.60, -17.23), (-4.25, -18.94), (-1.46, -19.85), (1.46, -19.85), (4.25, -18.94), (6.60, -17.23)], 1
    ):
        one("remote_contact", f"contact_{n}", a, b, Z2 - 0.65)
    one("remote_ring", "ring", 0, HOLE, 0)
    one("remote_collar", "collar", 0, HOLE, Z2 - 0.65)
    if flip:
        one("remote_bar", "bar", 0, 14.0, RT - 0.32)
    else:  # the studio knows the light of a docked remote
        dock = "a" if key.endswith("_a") else "b"
        P.put(
            "remote_bar",
            f"{key}.bar",
            (photo(x, "TOP", "middle of the light bar", 0.15), photo(y + 14.0, "TOP", "middle of the light bar", 0.2)),
            f"dock_{dock}",
            f"Light bar of the remote on dock {dock.upper()}",
            z_base=round(z + RT - 0.32, 3),
        )
    return ids


RX0, RY0 = photo(16.39, "TOP", "middle of the docked remote, joint solution", 0.15), photo(
    74.95, "TOP", "middle of the docked remote, joint solution", 0.15
)
ra = remote("remote_a", X(float(RX0)), float(RY0), up(FL), parent="housing")
rb = remote("remote_b", MX(float(RX0)), float(RY0), up(FL), parent="housing")
LX, LY = float(W) + 20 + RW / 2, 40.0
rc = remote("remote_loose", LX, LY, 0.0, flip=True)

# ---- 6. STICKER AND CABLES ---------------------------------------------------------------------------------------------------------------
SKW, SKL, SKH = 11.6, 51.8, 0.6
P.part(
    "sticker",
    "Magnetic sticker",
    "other",
    dict(
        w=photo(SKW, "STK", "fits the window under the remote", 0.4),
        d=photo(SKL, "STK", "4.47 times as long as wide", 0.8),
        h=est(SKH, "thin steel strip with its adhesive, seen edge-on", 0.3),
    ),
    look=dict(type="other"),
    dims=dict(
        hole_dia=photo(7.75, "STK", "0.67 of the width", 0.3),
        hole_from_middle=photo(10.6, "STK", "toward one end, as in the remote", 0.4),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="STK",
        tol=0.4,
        base="the sticky side",
        solids=[
            dict(
                xy=soft(rect(SKW, SKL), 0.8),
                holes=[
                    [
                        [
                            round(3.875 * math.cos(2 * math.pi * i / 40), 3),
                            round(-10.6 + 3.875 * math.sin(2 * math.pi * i / 40), 3),
                        ]
                        for i in range(40)
                    ]
                ],
                h=SKH - 0.05,
                colour="#b9bbbe",
                metal=True,
            ),
            dict(
                xy=soft(rect(SKW, SKL), 0.8),
                holes=[
                    [
                        [
                            round(3.875 * math.cos(2 * math.pi * i / 40), 3),
                            round(-10.6 + 3.875 * math.sin(2 * math.pi * i / 40), 3),
                        ]
                        for i in range(40)
                    ]
                ],
                h=0.05,
                at=[0, 0, SKH - 0.05],
            ),
        ],
    ),
    material="thin steel strip, black face, double-sided 3M tape on the back",
    colour="#121213",
    finish="black, glossy",
    detail=["Name lengthwise on the long half (blank zone).", "Four of them lie in a black card folder in the box."],
    refs=[("STK", "four from above"), ("STKREC", "bare back and backing paper"), ("STKSLIP", "on a slipmat over the spindle")],
    build=["Pull the outline with its hole up, black face, bare metal edge."],
)
SX, SY = LX + RW / 2 + 20 + SKW / 2, 40.0
P.place("sticker", "sticker", round(SX, 3), SY, 0)

P.part(
    "cable_rca",
    "RCA cable, stereo",
    "cable",
    dict(dia=photo(3.4, "CAB", "one lead", 0.6), h=est(1000, "length not measured", 500)),
    look=dict(type="cable"),
    profile=dict(
        kind="solids",
        c="photo",
        src="CAB",
        tol=1.0,
        base="the desk",
        solids=[
            dict(path=[[0, 0, 5], [0, 60, 5], [30, 90, 5], [60, 60, 5], [60, 0, 5]], dia=3.4),
            dict(cyl=[10, 22], at=[0, 0, 5], axis=[0, -1, 0]),
            dict(cyl=[10, 22], at=[60, 0, 5], axis=[0, -1, 0]),
        ],
    ),
    material="PVC, metal plugs",
    colour="#161617",
    finish="matt",
    refs=[("CAB", "both cables"), ("CABM", "maker picture")],
    build=["Two leads side by side with a plug at each end."],
    unknown=["length"],
)
P.part(
    "cable_usb",
    "USB cable, type A to type B",
    "cable",
    dict(dia=photo(4.0, "CAB", "lead", 0.6), h=est(1000, "length not measured", 500)),
    look=dict(type="cable"),
    profile=dict(
        kind="solids",
        c="photo",
        src="CAB",
        tol=1.0,
        base="the desk",
        solids=[
            dict(path=[[0, 0, 5], [0, 60, 5], [30, 90, 5], [60, 60, 5], [60, 0, 5]], dia=4.0),
            dict(box=[12, 30, 9], r=2, at=[0, -15, 0.5]),
            dict(box=[15, 30, 8], r=2, at=[60, -15, 1]),
        ],
    ),
    material="PVC, nickel-plated plugs",
    colour="#161617",
    finish="matt",
    refs=[("CAB", "the cable"), ("CABM", "maker picture")],
    build=["Lead with a plug at each end."],
    unknown=["length"],
)
for n in (1, 2):
    P.place("cable_rca", f"cable_rca_{n}", 200 + 80 * n, 60, 0, shown=False)
P.place("cable_usb", "cable_usb", 440, 60, 0, shown=False)

# ---- 7. PRINTING ---------------------------------------------------------------------------------------------------------------------------
WHITE = "#e9e9ec"
P.text("B", [X(42.63), up(17.95), X(44.66), up(20.28)], "REARR", face="rear", color=WHITE)
P.text("A", [X(16.0), up(17.95), X(18.17), up(20.28)], "REARR", face="rear", color=WHITE)
for name, x0, x1 in (("B left", 50.39, 48.07), ("B right", 36.95, 39.22), ("A left", 23.76, 21.48), ("A right", 10.37, 12.69)):
    P.print(
        "printed_path",
        None,
        "REARR",
        face="rear",
        points=[[X(x0), up(15.83)], [X(x0), up(18.87)], [X(x1), up(18.87)]],
        line_mm=0.45,
        color=WHITE,
    )
P.print(
    "printed_icon",
    [X(67.34), up(18.3), X(70.26), up(19.93)],
    "REARR",
    face="rear",
    icon="lightning bolt: power LED, lights up",
    color=WHITE,
)
P.print(
    "printed_icon",
    [X(61.16), up(18.0), X(64.32), up(20.38)],
    "REARR",
    face="rear",
    icon="two linked rings: status LEDs, light up",
    color=WHITE,
)
P.brand([X(22), 3.5, X(54), 12.5], "B06", "PHASE name on the left half of the rear band", level=0.01)

# ---- 8. PROOF AND WORDS ----------------------------------------------------------------------------------------------------------------------
P.materials = [
    dict(part="sleeve", material="aluminium (est)", finish="bead-blasted, anodised", color="#4b4c54", src="USEDR"),
    dict(part="body", material="plastic", finish="fine matt grain", color="#1a1a1b", src="BON"),
]
P.specs = dict(
    power="USB type B, 5 V",
    weight_receiver_kg=pub(0.223, "STORE"),
    weight_remote_kg=pub(0.018, "STORE"),
    radio="2.4 GHz",
    battery_life_h=pub(10, "STORE"),
    battery="lithium-ion in each remote",
)
P.io = [dict(panel="rear", what="USB type B", count=1), dict(panel="rear", what="RCA line output, stereo pair", count=2)]
P.check("receiver, depth", float(D), 124, "STORE", 1.0)
P.check("receiver, width", float(W), 77, "BON", 1.0)
P.check("receiver, height", float(H), 25, "BON", 2.0)
P.check("remote, length", RL, 66, "STORE", 2.0)
P.gaps = [
    "First version, still being refined.",
    "Inside of the receiver: no picture; the maker writes that a metal weight plate is glued inside (hidden, not modelled).",
]
P.brief = dict(
    summary="Small receiver box: a black plastic body with two charging docks in an open dark blue-grey aluminium sleeve; two thin black remotes with a spindle hole and a light bar lie in the docks.",
    start_from="nothing: every shape is described here",
    new_shapes=["sleeve", "housing", "remote_shell", "remote_pad"],
)
P.extra["units"] = [
    dict(
        id="receiver",
        name="Receiver",
        pieces=[
            "sleeve",
            "housing",
            "base_plate",
            "rear_plate",
            "key",
            "pin",
            "post",
            "level_dot",
            "usb_b",
            "rca_white",
            "rca_red",
            "pad_rear",
            "pad_front",
        ],
        x0=0,
        y0=0,
        w=float(W),
        d=float(D),
        h=float(H),
    ),
    dict(
        id="remote",
        name="Remote",
        pieces=[
            "remote_shell",
            "remote_base",
            "remote_pad",
            "remote_label",
            "remote_fan",
            "remote_contact",
            "remote_ring",
            "remote_collar",
            "remote_bar",
        ],
        x0=round(LX - RW / 2, 2),
        y0=round(LY - RL / 2, 2),
        w=RW,
        d=RL,
        h=RT,
    ),
    dict(
        id="sticker",
        name="Magnetic sticker",
        pieces=["sticker"],
        x0=round(SX - SKW / 2, 2),
        y0=round(SY - SKL / 2, 2),
        w=SKW,
        d=SKL,
        h=SKH,
    ),
]
P.extra["versions"] = [
    dict(name="Phase Essential", colours="the same", differs_in="receiver and 2 remotes"),
    dict(
        name="Phase Ultimate",
        colours="the same",
        differs_in="the same receiver with two docks, 4 remotes in the box; everything else in the box is the same",
    ),
]

sys.exit(0 if P.write(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1)
