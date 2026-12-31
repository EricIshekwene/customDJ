"""Denon DJ Prime 4 G2 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import inspect, os, sys
from math import asin, atan2, cos, degrees, hypot, pi, radians, sin

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "denon-dj-prime-4-g2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
FACE_OK = "face" in inspect.signature(Packet.place).parameters


def place(part, id, x, y, z=0.0, face=None, **kw):
    P.place(part, id, x, y, z, **(dict(kw, face=face) if FACE_OK else kw))


# ---- sources -------------------------------------------------------------------------------------------------------------
M = "PRIME_4_G2_-_User_Guide_-_v5.4.0.pdf"
P.source(
    "TOP",
    M,
    page=8,
    title="User guide v5.4.0 p.8: top panel drawing, true to scale (pages 10, 12, 14 and 15 print the same drawing with other callouts; together they show what a callout hides)",
    tag="drw",
    tol=0.25,
)
P.source(
    "M10",
    M,
    page=10,
    title="User guide p.10: the same drawing, callouts for the mixer and the connections on top",
    tag="drw",
    tol=0.25,
)
P.source("M12", M, page=12, title="User guide p.12: the same drawing, callouts for the deck", tag="drw", tol=0.25)
P.source("M14", M, page=14, title="User guide p.14: the same drawing, callouts for pads, loop and stems", tag="drw", tol=0.25)
P.source("M15", M, page=15, title="User guide p.15: the same drawing, callouts for the effects", tag="drw", tol=0.25)
P.source(
    "REAR_D", M, page=16, title="User guide p.16: rear panel, vector drawing (lower drawing on the page)", tag="drw", tol=0.2
)
P.source(
    "FRONT_D",
    M,
    page=16,
    title="User guide p.16: front panel, vector drawing (upper drawing on the page, cut off at x 752)",
    tag="drw",
    tol=0.3,
)
P.source("M24", M, page=24, title="User guide p.24: what the display in the jog wheel shows")
P.source("M6", M, page=6, title="User guide p.6: fitting a drive under the cover at the bottom")
P.source("SPEC", M, page=80, title="User guide p.80: size, weight and power", tag="pub", tol=0.1)
P.source("SPEC78", M, page=78, title="User guide p.78: faders, pads, display and light counts", tag="pub", tol=0.5)
for k, f, t in (
    ("G1", "denondj_1.webp", "Maker render, three-quarter view"),
    ("G2", "denondj_2.webp", "Maker render, high front view"),
    ("G3", "denondj_3.webp", "Maker render, front, screen up"),
    ("G4", "denondj_4.webp", "Maker render, left end, screen up"),
    ("G5", "denondj_5.webp", "Maker render, rear, screen up"),
    ("G6", "denondj_6.webp", "Maker render, right end, screen up"),
    ("G7", "denondj_7.webp", "Maker render, straight-on top view"),
    ("DEV", "denondj_device-desktop.webp", "Maker render, top view, 2560 px"),
    ("HX", "denondj_hero-xl.webp", "Maker photo, low three-quarter view, 3840 px"),
    ("I01", "denondj_image-01.webp", "Maker photo, pads close up"),
    ("I04", "denondj_image-04.webp", "Maker photo, jog wheel close up, blue ring"),
    ("I05", "denondj_image-05.webp", "Maker photo, jog wheel and pad mode keys close up"),
    ("I06", "denondj_image-06.webp", "Maker photo, upper right plate from above"),
    ("I07", "denondj_image-07.webp", "Maker photo, MAIN FX lever, VINYL key and the edge of the light plate"),
    ("I08", "denondj_image-08.webp", "Maker photo, playlist keys and the corner of the screen"),
    ("I10", "denondj_image-10.webp", "Maker photo, unit in use, angled"),
    ("I11", "denondj_image-11.webp", "Maker photo, screen close up"),
    ("FLAT", "sera_top-down-flat-xl.jpg", "Serato hardware page, straight-on top view, 1800 px"),
    ("ANGLE", "sera_top-down-angle-xl.jpg", "Serato hardware page, high front view, 1800 px"),
    ("HERO", "sera_top-left-angle-xl.jpg", "Serato hardware page, three-quarter view, 1800 px"),
    ("BACK", "sera_back-xl.jpg", "Serato hardware page, high rear view with the screen up, 1800 px"),
    ("SFRONT", "sera_front-xl.jpg", "Serato hardware page, front view, 1800 px"),
    ("TA", "thomann_21476746.jpg", "Thomann photo, three-quarter view, 3000 px"),
    ("TB", "thomann_21476751.jpg", "Thomann photo, three-quarter view, other side, 3000 px"),
    ("TFRONT", "thomann_21476841.jpg", "Thomann photo, high front view, 3000 px"),
    ("TREAR", "thomann_21476846.jpg", "Thomann photo, high rear view, screen up, 3000 px"),
    ("TTOP", "thomann_21476756.jpg", "Thomann photo, from above, 3000 px"),
    ("TRS", "thomann_21476766.jpg", "Thomann photo, straight rear, screen lying flat, 3000 px"),
    ("TL", "thomann_21476771.jpg", "Thomann photo, left front, 3000 px"),
    ("TDECK", "thomann_21476781.jpg", "Thomann photo, right deck close up, 3000 px"),
    ("TCORNER", "thomann_21476786.jpg", "Thomann photo, rear corner with the sockets, 3000 px"),
    ("TLEFT", "thomann_21476791.jpg", "Thomann photo, left end and foot, 3000 px"),
    ("TMIX", "thomann_21476776.jpg", "Thomann photo, mixer close up, 3000 px"),
    ("TBOT", "thomann_21476761.jpg", "Thomann photo, underside straight on, 3000 px"),
    ("TACC", "thomann_21476796.jpg", "Thomann photo, unit with its leads, screen lying flat, 3000 px"),
    (
        "DET1",
        "DENONDJ_PRIME4G2_DETAIL_01_HIRES_1403531-b5d681626c009e509bcff4fcebcbec76.jpg",
        "Maker render at a shop, upper left plate close up, 2018 px",
    ),
    (
        "DET2",
        "DENONDJ_PRIME4G2_DETAIL_02_HIRES_1403532-bc8fb9d00b885b731485fb4465ef43cb.jpg",
        "Maker render at a shop, right deck close up, 2018 px",
    ),
    ("DET3", "thedjhookup_DENONDJ_PRIME4G2_DETAIL_03_WEB.jpg", "Maker render at a shop, mixer and front edge close up, 1920 px"),
    (
        "HR",
        "DENONDJ_PRIME4G2_TOP_DOWN_HIRES_1403539-e62ad70414eccd71212facb142f83959.jpg",
        "Maker render at a shop, straight-on top view, 2018 px",
    ),
    (
        "ELEFT",
        "DENONDJ_PRIME4G2_LEFT_HIRES_1403536-e488ff4f492a2d1e1dec0e22a00d057b.jpg",
        "Maker render at a shop, left end straight on, screen up, 2018 px",
    ),
    (
        "ERIGHT",
        "DENONDJ_PRIME4G2_RIGHT_HIRES_1403538-6a806aa1df8e7543e9e460b6698664e4.jpg",
        "Maker render at a shop, right end straight on, screen up, 2018 px",
    ),
    (
        "EREAR",
        "DENONDJ_PRIME4G2_REAR_HIRES_1403537-d8abab5d740620bcb698db9072c2bc68.jpg",
        "Maker render at a shop, rear straight on, screen up, 2018 px",
    ),
    (
        "FLATDOWN",
        "thedjhookup_DENONDJ_PRIME4G2_LEFT_ANGLE_HERO_SCREEN_DOWN_WEB.jpg",
        "Maker render at a shop, three-quarter view with the screen lying flat, 1920 px",
    ),
    ("B05", "bonedo_05_Denon_DJ_Prime_4_G2_Seite-1024x602.jpg", "Bonedo photo, right end straight on, screen up"),
    ("B06", "bonedo_06_Denon_DJ_Prime_4_G2_Fader-1024x602.jpg", "Bonedo photo, faders and crossfader plate, lights off"),
    (
        "B07",
        "bonedo_07_Denon_DJ_Prime_4_G2_EQ_Navigation-1024x602.jpg",
        "Bonedo photo, EQ, SWEEP FX and browse knobs, lights off",
    ),
    ("B08", "bonedo_08_Denon_DJ_Prime_4_G2_Front-1024x602.jpg", "Bonedo photo, headphone jacks in the front wall"),
    ("B10", "bonedo_10_Denon_DJ_Prime_4_G2_MPCe-1024x602.jpg", "Bonedo photo, pads, CUE, PLAY and pad mode keys, lights off"),
    ("B11", "bonedo_11_Denon_DJ_Prime_4_G2_Jog_Wheel-1024x602.jpg", "Bonedo photo, left jog wheel, lights off"),
    ("B12", "bonedo_12_Denon_DJ_Prime_4_G2_Mikrofon-1024x602.jpg", "Bonedo photo, upper left plate, lights off"),
    (
        "B13",
        "bonedo_13_Denon_DJ_Prime_4_G2_Slots-1024x602.jpg",
        "Bonedo photo, upper right plate with the media covers, lights off",
    ),
    ("B14", "bonedo_14_Denon_DJ_Prime_4_G2_Back-1024x602.jpg", "Bonedo photo, whole unit from behind, screen up"),
    ("B15", "bonedo_15_Denon_DJ_Prime_4_G2_Back_II-1024x602.jpg", "Bonedo photo, POWER key, lock slot, mains socket and vent"),
    (
        "B16",
        "bonedo_16_Denon_DJ_Prime_4_G2_Back_III-1024x602.jpg",
        "Bonedo photo, well under the raised screen with its notches; XLR and RCA sockets",
    ),
    ("B17", "bonedo_17_Denon_DJ_Prime_4_G2_Back_IV-1024x602.jpg", "Bonedo photo, inputs, RCA sockets and ground post"),
):
    P.source(k, f, title=t)
for k, u, t in (
    ("DEN", "https://www.denondj.com/prime-4-g2", "Maker product page"),
    ("SER", "https://serato.com/dj/hardware/denon-dj-prime-4-g2", "Serato hardware page"),
    ("THO", "https://www.thomann.de/be/denon_dj_prime_4_g2.htm", "Thomann shop page with its own photos"),
    (
        "BON",
        "https://www.bonedo.de/artikel/denon-dj-prime-4-g2-test/",
        "Bonedo review with close-up photos (materials, screen angle, fader length)",
    ),
    ("CROSS", "https://wearecrossfader.co.uk/blog/prime-4-g2-review/", "Crossfader review with photos (metal plate, FX levers)"),
    ("DJT", "https://www.digitaldjtips.com/reviews/denon-dj-prime-4-gen-2/", "Digital DJ Tips review with photos"),
):
    P.source(k, url=u, title=t, kind="page")
T, WD = P.drawing("work/top.json", "TOP"), P.drawing("work/words.json", "TOP")
r = lambda v, how, tol=0.2: drw(v, "REAR_D", how, tol)  # read on the rear drawing
f = lambda v, how, tol=0.3: drw(v, "FRONT_D", how, tol)  # read on the front drawing
t = lambda v, how, tol=0.25: drw(v, "TOP", how, tol)  # read on the top drawing


def ph(v, src, how, tol=0.4):
    return photo(v, src, how, tol)  # read on a picture


DX = 494.03  # the right deck repeats the left one: every pair of equal pieces was compared, spread 0.1 mm
FX = 602.34  # BEATS, PARAMETER and AMOUNT of effect 2 against effect 1
MX = 381.0  # the mirror line of the upper plates
CH = {3: 287.20, 1: 334.09, 2: 427.97, 4: 474.90}
# ---- small helpers that write the words of SHAPES.md ----------------------------------------------------------------------
n2 = lambda v: round(float(v), 2) + 0.0


def circle(cx, cy, dia, n=48):
    return [
        [n2(float(cx) + float(dia) / 2 * cos(2 * pi * i / n)), n2(float(cy) + float(dia) / 2 * sin(2 * pi * i / n))]
        for i in range(n)
    ]


def rrect(cx, cy, w, d, r=0.5, n=6):
    """outline of a rounded rectangle seen from above"""
    w, d, r = float(w) / 2, float(d) / 2, max(0.02, min(float(r), float(w) / 2 - 0.01, float(d) / 2 - 0.01))
    return [
        [
            n2(float(cx) + a * (w - r) + r * cos(radians(t0 + 90 * i / n))),
            n2(float(cy) + b * (d - r) + r * sin(radians(t0 + 90 * i / n))),
        ]
        for a, b, t0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


def arc(r0, r1, a0, a1, step=4, cx=0.0, cy=0.0):
    """band between two radii, degrees clockwise from the rear, seen from above"""
    k = max(2, int(abs(a1 - a0) / step) + 1)
    A = [radians(a0 + (a1 - a0) * i / k) for i in range(k + 1)]
    return [[n2(cx + r1 * sin(a)), n2(cy - r1 * cos(a))] for a in A] + [
        [n2(cx + r0 * sin(a)), n2(cy - r0 * cos(a))] for a in A[::-1]
    ]


def star(dia, n, deep, lean=0.5):
    """outline of a ribbed or knurled body: n teeth, deep mm"""
    r = float(dia) / 2
    return [
        [n2(q * sin(2 * pi * (i + f) / n)), n2(-q * cos(2 * pi * (i + f) / n))]
        for i in range(n)
        for f, q in ((0, r), (lean, r - deep))
    ]


def fluted(rz, n, dia_cut, r_cut, h0, h1, lean=0.0, first=0.0):
    """the turned body with n round flutes cut into its side from h0 to h1; lean = how much the side moves in for each mm of height"""
    return [dict(rz=rz)] + [
        dict(
            cyl=[dia_cut, n2(h1 - h0)],
            at=[n2(r_cut * sin(a)), n2(-r_cut * cos(a)), h0],
            axis=[round(-lean * sin(a), 4), round(lean * cos(a), 4), 1],
            cut=True,
        )
        for a in (radians(first + 360 * i / n) for i in range(n))
    ]


def rib(w, L, colour="#f2f2f0", **k):
    return dict(
        path=[[0, n2(y), n2(h)] for y, h in L], dia=w, colour=colour, **k
    )  # a white pointer: a rounded rib along [y, height]


def pan(dia, h, cross, deep=0.7):
    return [
        dict(
            rz=[[n2(dia / 2), 0], [n2(dia / 2), n2(h * 0.45)], [n2(dia * 0.42), n2(h * 0.8)], [n2(dia * 0.25), n2(h)], [0, n2(h)]]
        ),
        dict(box=[n2(cross), 0.75, 3], r=0.1, at=[0, 0, n2(h - deep)], cut=True),
        dict(box=[0.75, n2(cross), 3], r=0.1, at=[0, 0, n2(h - deep)], cut=True),
    ]  # pan head with a cross recess


FX2 = 326.56  # MAIN FX lever, SELECT and their frame: effect 2 against effect 1
q3 = lambda L: [[n2(a), n2(b)] for a, b in L]


def turned90(L):
    return dict(pts=q3(L), d=900, turn=90)  # an outline seen from the end, [y toward the player, height]


# ---- body ----------------------------------------------------------------------------------------------------------------
W, D, H = (
    pub(762.0, "SPEC", "76.20 cm wide", 0.1),
    t(445.13, "case outline, rear wall to front wall", 0.4),
    r(85.05, "top line of the case; the plates lie at the same level"),
)
FOOT = r(39.99, "desk to the underside of the case")
CASE = [
    [1.58, 39.99],
    [1.01, 40.1],
    [0.54, 40.41],
    [0.21, 40.88],
    [0, 41.48],
    [0.7, 83.57],
    [0.82, 84.17],
    [1.15, 84.64],
    [1.62, 84.95],
    [2.19, 85.05],
]
TUB = [[98.44, 2.89], [95.58, 3.3], [93.82, 4.0], [92.24, 5.0], [90.88, 6.28], [89.78, 7.81], [89.34, 8.66], [74.82, 39.99]]
SPO = [[98.01, 6.74], [95.18, 7.39], [93.42, 8.77], [92.49, 10.24], [76.57, 44.63], [82.43, 53.03]]
both = lambda L, w=762.0: L + [[round(w - a, 2), b] for a, b in reversed(L)]
SW_D = t(51.75, "rear edge of the screen when it lies flat", 0.4)
P.identity = dict(
    brand="Denon DJ",
    model="Prime 4 G2",
    maker="inMusic Brands (Denon DJ)",
    category="all-in-one",
    decks=4,
    mixer_channels=4,
    year_released=tp(2026, "BON", "reviews and shop pages date from September 2026"),
    status="current",
    naming='Show as "in the style of a 4-channel all-in-one DJ system"; never as the maker\'s product.',
    colours=["black with champagne upper plates"],
    predecessors=["Prime 4", "Prime 4+ (other case, other jog)"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t(8.75, "corner of the case outline", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=pub(
            497.1,
            "SPEC",
            "49.71 cm: from the rear edge of the screen lying flat to the front wall; the headphone jack stands 6.3 mm further out and is not counted",
            0.1,
        ),
        height_mm=pub(104.9, "SPEC", "10.49 cm: desk to the pointer rib of the SWEEP FX knobs, screen lying flat", 0.1),
        weight_kg=pub(9.9, "SPEC"),
    ),
    measured=dict(
        case_depth_mm=D,
        screen_reaches_behind_the_case_mm=SW_D,
        headphone_jack_in_front_of_the_case_mm=ph(6.3, "ELEFT+ERIGHT", "both end views", 0.5),
        overall_height_mm=r(104.95, "pointer rib of the SWEEP FX knob"),
        case_height_mm=H - FOOT,
        corner_r_mm=t(8.75, "case outline", 0.4),
    ),
    feet=dict(
        count=4,
        diameter_mm=70.2,
        centres_mm=[[43.5, 43.0], [718.15, 43.0], [43.5, 397.5], [718.15, 397.5]],
        note="four round towers of 40 mm carry the case; the tub hangs between them, 2.9 mm above the desk",
    ),
    engine=dict(
        body_color="#2b2a28",
        face_color="#2b2a28",
        top_color="#21201e",
        legend_color="#cfcfcf",
        legend_dim_color="#a9a9a9",
        top_roughness=0.45,
        top_metalness=0.1,
    ),
    modules=[
        dict(
            id="deck_plate_left",
            rect=[4.1, 123.59, 264.07, 441.08],
            color="#21201e",
            finish="black brushed, hairlines from left to right",
        ),
        dict(id="mixer_plate", rect=[266.19, 132.51, 495.9, 441.08], color="#262522", finish="black brushed"),
        dict(id="deck_plate_right", rect=[498.0, 123.59, 757.9, 441.08], color="#21201e", finish="black brushed"),
        dict(
            id="upper_plate_left",
            rect=[3.95, 3.5, 253.66, 125.5],
            color="#8e7e6e",
            note="champagne; its front edge follows upper_plate_left.dims.plan_outline_mm",
        ),
        dict(id="upper_plate_right", rect=[508.35, 3.5, 758.05, 125.5], color="#8e7e6e", note="champagne, mirrored"),
    ],
    seams=[dict(x=265.13, y0=132.5, y1=441.1), dict(x=496.95, y0=132.5, y1=441.1)],
)
P.materials = [
    dict(
        part="case, tub, feet",
        material="moulded plastic (a review calls the housing plastic)",
        finish="fine grain with a faint metallic sparkle, matt",
        color="#2b2a28",
        src="TCORNER+BON",
    ),
    dict(
        part="upper plates",
        material="thin metal (est), painted",
        finish="champagne satin, black print",
        color="#8e7e6e",
        src="I06+TA",
    ),
    dict(
        part="deck and mixer plates",
        material="metal (a review calls it a matt metal plate)",
        finish="black, brushed from left to right",
        color="#21201e",
        src="TMIX+CROSS",
    ),
    dict(
        part="knobs", material="rubber over plastic", finish="matt, 12 flutes, white pointer rib", color="#252422", src="TMIX+BON"
    ),
    dict(
        part="SWEEP FX knobs",
        material="metal, or metal-coated plastic (est)",
        finish="black chrome side, spun warm silver top",
        color="#8d8176",
        src="TMIX+BON",
    ),
    dict(part="name strips", material="acrylic or film (est)", finish="mirror gloss", color="#0b0b0a", src="TDECK"),
]
P.specs = dict(
    power="100 to 240 V, 100 W",
    screen="10.1 inch, 1280 x 800, multi-touch, optically bonded",
    jog_display="in the middle of each jog wheel",
    pads="16, velocity sensitive, RGB",
    faders="45 mm channel faders and crossfader",
    drive="one 2.5 inch SATA drive under the lid at the bottom",
    platter_lights="60 RGB LEDs in each jog display (manual p.78)",
    weight_kg=9.9,
)
P.io = [
    dict(panel="rear", what="XLR and 6.35 mm combo inputs, microphone or instrument", count=2),
    dict(panel="rear", what="RCA pair, line or phono input", count=2),
    dict(panel="rear", what="ground terminal", count=1),
    dict(panel="rear", what="main out: XLR pair and RCA pair", count=2),
    dict(panel="rear", what="booth out, XLR pair", count=1),
    dict(panel="rear", what="zone out, XLR pair", count=1),
    dict(panel="rear", what="lighting (DMX) out, XLR 3 pole female", count=1),
    dict(panel="rear", what="USB type A, media or control", count=1),
    dict(panel="rear", what="USB type C, media or computer", count=1),
    dict(panel="rear", what="mains inlet, IEC C14 with lock", count=1),
    dict(panel="front", what="headphones 6.35 mm and 3.5 mm", count=2),
    dict(panel="top", what="USB 1 type A, USB 2 type C, SD card", count=3),
]

# ---- places in the rear panel, read on the rear drawing (x from the left end seen from above, z from the desk) -------------
COMBO, XLRM, XLRF = (
    [(136.25, 27.43), (184.77, 27.43)],
    [(a, 24.89) for a in (311.78, 339.26, 366.74, 394.17, 421.60, 449.0)],
    (477.96, 24.89),
)
RCAX, RCAZ, SWX, SWZ = (224.85, 245.80, 278.66), (32.95, 18.90), (161.40, 208.88, 259.28, 292.01), 18.99
GND, USBA, USBC, USBL, IEC, VENT = (
    (208.26, 42.20),
    (558.86, 24.33),
    (577.14, 21.92),
    (577.10, 28.61),
    (640.55, 30.71),
    (551.99, 42.29),
)
SR = (
    [(a, 15.95) for a in (126.31, 174.79)]
    + [(a, 38.94) for a in (146.22, 194.70)]
    + [(a, 15.10) for a in (301.85, 329.28, 356.76, 384.15, 411.58, 439.06)]
    + [(a, 35.13) for a in (321.80, 349.24, 376.71, 404.14, 431.53, 459.01)]
    + [(468.11, 15.0), (487.87, 34.87)]
)
SRCA, SPAN = [(a, 25.95) for a in (218.37, 239.33, 271.62)], [(a, 28.31) for a in (498.78, 607.64)]
VROW = [
    (49.22, 500.1, 603.88, 27),
    (45.81, 502.06, 601.86, 26),
    (42.27, 504.08, 599.9, 25),
    (38.85, 506.13, 597.93, 24),
    (35.35, 508.1, 595.87, 23),
]
SPY = 6.5  # the socket panel lies this far behind the rear wall of the case
PZ = 29.885  # middle of the socket panel, z

# ---- case pieces ---------------------------------------------------------------------------------------------------------
UPL = [[3.95, 3.5], [253.66, 3.5], [253.66, 125.5], [173.7, 125.5], [133.8, 97.61], [3.95, 97.61]]
STR = [[6.85, 100.98], [132.5, 100.98], [159.8, 120.08], [6.85, 120.08]]
DKL = [[4.1, 123.59], [158.8, 123.59], [171.5, 132.51], [264.07, 132.51], [264.07, 441.08], [4.1, 441.08]]
mir = lambda L: [[round(762.0 - a, 2), b] for a, b in L][::-1]
CX, CY, CH0 = 381.0, 222.565, 45.06  # the case in its own axes: middle of its plan, height from its underside
own = lambda L: [[n2(a - CX), n2(b - CY)] for a, b in L]
GAP = [
    [3.95, 97.61],
    [133.8, 97.61],
    [173.7, 125.5],
    [254.5, 125.5],
    [254.5, 132.51],
    [171.5, 132.51],
    [158.8, 123.59],
    [3.95, 123.59],
]  # what the plates leave open: name strip and V groove up to the screen
TROUGH = ph(
    1.8, "TDECK+HERO+ANGLE", "the floor of the trough lies this far below the plates (letters on the strip, three pictures)", 0.4
)


def slope(x0, y0, x1, y1, turn, run, **k):
    """a leaning wall that starts at the top face along a line and falls away from it by the depth of the trough; turn = where it falls to, clockwise from the right"""
    return dict(
        pts=[[0, 0], [0, 1.8], [run, 0]],
        d=n2(hypot(x1 - x0, y1 - y0)),
        at=[n2((x0 + x1) / 2), n2((y0 + y1) / 2), 0],
        turn=turn,
        **k,
    )


def walls(
    m=1,
):  # the walls of the trough that belong to the case: end wall, front wall, along the deck plate, along the mixer plate
    L = [
        (3.95, 97.61, 3.95, 123.59, 0, 2.9),
        (3.95, 123.59, 158.8, 123.59, 270, 3.51),
        (158.8, 123.59, 171.5, 132.51, 305.1, 3.45),
        (171.5, 132.51, 254.5, 132.51, 270, 3.45),
    ]
    return [slope(m * (a - CX), b - CY, m * (c - CX), e - CY, g if m > 0 else 180 - g, w) for a, b, c, e, g, w in L]


def up(L, z):
    return [dict(q, at=[q["at"][0], q["at"][1], n2(q["at"][2] + z)]) for q in L]


P.part(
    "upper_case",
    "Upper case",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        front_outline_mm=both(CASE),
        corner_r_plan=t(8.75, "corner of the outline seen from above", 0.4),
        top_edge_r=r(1.5, "upper corner of the rear outline", 0.3),
        bottom_edge_r=r(1.5, "lower corner of the rear outline", 0.3),
        wall_lean=r(
            0.7,
            "each end leans in this much from bottom to top; read on the end views the front wall leans .85 and the rear wall 1.3, both +-.3",
        ),
        rim_w=t(2.2, "rounded rim round the plates, seen from above"),
        gap_to_plates=t(1.55, "dark gap between the rim and the plates"),
        trough_depth=TROUGH,
        trough_end_wall_run=t(2.9, "x 3.95 to 6.85"),
        trough_front_wall_run=t(3.51, "y 120.08 to 123.59"),
        rear_opening_top_z=r(55.48, "upper edge of the opening for the socket panel"),
        rear_opening_x0_top=r(81.4, "where the slanted end of the opening meets its top edge", 0.5),
        rear_opening_x0_bottom=r(71.32, "the same at the lower edge of the case", 0.3),
        rear_opening_bevel_h=r(1.5, "second line under the upper edge"),
        bottom_plate_seam=ph(2.45, "TBOT", "wall beside the bottom plate, seen from below", 0.3),
        rear_wall_under_the_screen_z=ph(66.9, "TRS+TREAR", "the rear wall is cut down to this height behind the screen", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="underside of the case, 39.99 mm above the desk",
        c="drw",
        src="REAR_D+TOP",
        tol=0.25,
        solids=[
            dict(inset=[[n2(a), n2(b - 39.99)] for a, b in CASE], w=762.0, d=445.13, r=8.75),
            dict(box=[757.55, 440.77, 5], r=6.0, at=[0.12, -0.165, n2(CH0 - 1.2)], cut=True),  # field in which the plates lie
            dict(xy=own(GAP), h=9, at=[0, 0, n2(CH0 - 2.6)], cut=True),
            dict(xy=own(mir(GAP)), h=9, at=[0, 0, n2(CH0 - 2.6)], cut=True),  # troughs of the name strips
            dict(box=[254.9, 142.6, 40], r=0.5, at=[0, -161.35, 21.5], cut=True),  # bay of the screen, open to the rear
            dict(
                pts=[[-309.9, -1], [-309.68, 0], [-299.6, 15.49], [299.6, 15.49], [309.68, 0], [309.9, -1]],
                d=70,
                at=[0, -222.565, 0],
                cut=True,
            ),  # opening for the socket panel, seen from the front; 35 deep
            dict(box=[757.0, 440.1, 4], r=6.3, at=[0, 0, -1.5], cut=True),  # seat of the bottom plate, 2.5 deep
            dict(cyl=[204.84, 9], at=[n2(134.02 - CX), n2(245.85 - CY), n2(CH0 - 5)], cut=True),
            dict(cyl=[204.84, 9], at=[n2(628.05 - CX), n2(245.85 - CY), n2(CH0 - 5)], cut=True),  # jog wheels
            dict(box=[25.0, 128.4, 9], r=2.2, at=[n2(247.09 - CX), n2(348.96 - CY), n2(CH0 - 4)], cut=True),
            dict(box=[25.0, 128.4, 9], r=2.2, at=[n2(741.12 - CX), n2(348.96 - CY), n2(CH0 - 4)], cut=True),  # pitch faders
            dict(box=[32.0, 33.3, 29], r=5, at=[n2(217.79 - CX), n2(88.12 - CY), n2(CH0 - 24)], cut=True),
            dict(box=[32.0, 33.3, 29], r=5, at=[n2(544.33 - CX), n2(88.11 - CY), n2(CH0 - 24)], cut=True),  # MAIN FX levers
            dict(box=[147, 61.3, 9], r=2, at=[n2(134.11 - CX), n2(402.47 - CY), n2(CH0 - 3)], cut=True),
            dict(box=[147, 61.3, 9], r=2, at=[n2(628.14 - CX), n2(402.47 - CY), n2(CH0 - 3)], cut=True),  # pads
            dict(cyl=[24.8, 12], at=[n2(T["sd_round"].x - CX), n2(T["sd_round"].y - CY), n2(CH0 - 6)], cut=True),
            dict(
                box=[3.4, 25.4, 30], r=0.6, at=[n2(T["sd_in"].x - CX), n2(T["sd_in"].y - CY), n2(CH0 - 26)], cut=True
            ),  # hollow and slot of the SD card
            dict(box=[5.8, 13.2, 30], r=0.6, at=[n2(T["usb1_in"].x - CX), n2(T["usb1_in"].y - CY), n2(CH0 - 20)], cut=True),
            dict(
                box=[3.3, 9.0, 30], r=1.6, at=[n2(T["usb2_in"].x - CX), n2(T["usb2_in"].y - CY), n2(CH0 - 20)], cut=True
            ),  # sockets under both USB covers
            dict(box=[7.05, 8, 3.15], r=0.3, at=[n2(740.73 - CX), -222.565, n2(54.0 - 39.99)], cut=True),
            dict(
                cyl=[18.6, 24], at=[n2(719.5 - CX), -234.565, n2(55.5 - 39.99)], axis=[0, 1, 0], cut=True
            ),  # security slot, POWER key
            dict(cyl=[12.2, 40], at=[n2(54.5 - CX), 182.565, n2(56.79 - 39.99)], axis=[0, 1, 0], cut=True),
            dict(cyl=[6.2, 40], at=[n2(74.7 - CX), 182.565, n2(52.68 - 39.99)], axis=[0, 1, 0], cut=True),
        ]  # headphone jacks
        + up(walls(1) + walls(-1), CH0 - 1.8),
    ),
    look=dict(type="chassis"),
    material="moulded plastic (a review calls the housing plastic)",
    colour="#2b2a28",
    finish="fine grain with a faint metallic sparkle, matt",
    detail=[
        "A flat box 45 mm high on four round towers; all vertical edges have a radius of 8.75 mm, the upper and lower edges about 1.5 mm.",
        "The rear wall is cut open from below for the socket panel: slanted ends, straight upper edge at z 55.5, the edge has a small bevel.",
        "Between the plates the rear wall is cut down from above to z 66.9, as wide as the screen bay (x 253.7 to 508.3).",
        "The top is one sunk field for the plates; a rounded rim about 2 mm wide stands round it, then a dark gap of 1.6 mm.",
        "The end wall, the front wall and the slanted wall of the two name-strip troughs belong to the case and have its grain; they lean 3 to 3.5 mm inward over 1.8 mm.",
    ],
    refs=[
        ("REAR_D", "outline and the opening for the sockets"),
        ("TOP", "plan with corner radius and rim"),
        ("TCORNER", "rear corner on a real unit: grain, edges, opening, POWER key and lock slot"),
        ("TLEFT", "grain and left end on a real unit"),
        ("TRS", "whole rear on a real unit"),
        ("BACK", "rear wall, opening and screen bay"),
    ],
    build=[
        "Rounded box that leans in by 0.7 mm (profile.solids, first entry); the other entries cut the field for the plates, both troughs, the screen bay, the opening for the sockets, the seat of the bottom plate and the bores.",
        "Add the leaning walls of the troughs.",
        "Fine grain normal map with a faint metallic sparkle on all walls.",
    ],
    unknown=["wall thickness: the unit was never seen open, the inside is shown as solid"],
)
UF = 2.89  # underside of the tub, above the desk
own2 = lambda L: [[n2(a - 381.0), n2(b - 222.55)] for a, b in L]
FHOLE = (
    [(a, 437.1) for a in (97.25, 170.79, 264.95, 327.87, 434.50, 497.39, 591.32, 664.78, 726.13)]
    + [(753.85, b) for b in (69.8, 129.69, 209.56, 289.33, 349.22, 415.75)]
    + [(7.9, b) for b in (70.17, 161.3, 245.86, 307.25, 364.11, 425.94)]
)
DHOLE = [(496.33, 183.36), (265.69, 199.36), (496.36, 320.91), (265.61, 320.87)]
P.parts["upper_case"]["profile"]["solids"] += [
    dict(cyl=[8.3, 9.5], at=[n2(a - CX), n2(b - CY), -0.5], cut=True) for a, b in FHOLE
]  # the holes of the bottom plate go on into the case; 9 deep (est)
u = lambda v, how, tol=0.3: ph(v, "TBOT", how, tol)  # read on the underside photo with a solved camera
P.part(
    "lower_tub",
    "Bottom plate with the tub",
    "chassis",
    dict(
        w=u(755.8, "x 3.1 to 758.9", 0.5),
        d=u(438.9, "y 3.1 to 442.0", 0.5),
        h=est(39.5, "z 2.89 to 39.99 as drawn, plus a plate of 2.4 let into the case (thickness never seen)", 0.8),
    ),
    dims=dict(
        tub_front_outline_mm=both(TUB[::-1]),
        tub_w_at_the_case=r(612.36, "outline at the underside of the case"),
        floor_w=r(565.12, "flat bottom, x 98.44 to 663.56"),
        floor_rear_y=u(2.65, "rear edge of the floor", 0.5),
        floor_front_y=u(347.5, "fold, rounded by about 2 mm", 0.8),
        slope_front_y=u(384.9, "where the front slope meets the plate", 0.5),
        front_slope_deg=u(44.8, "from the fold to the plate", 1),
        end_slope_deg=r(65.1, "straight part of both ends", 0.5),
        tub_h=r(37.1, "z 2.89 to 39.99"),
        plate_corner_r=u(6.0, "corner of the seam", 1),
        seam_gap=u(0.6, "dark line round the plate", 0.2),
        hole_dia_plate=u(8.3, "21 deep holes along both ends and the front", 0.2),
        hole_dia_floor=u(9.05, "four deep holes in the floor", 0.2),
        drive_opening_w=u(125.05, "x 496.95 to 622.0"),
        drive_opening_d=u(92.25, "y 203.55 to 295.8"),
        hollow_for_sockets_d=est(30, "room behind the socket panel, never seen", 15),
    ),
    profile=dict(
        kind="solids",
        base="underside of the tub, 2.89 mm above the desk",
        c="photo",
        src="TBOT+REAR_D",
        tol=0.4,
        solids=[
            dict(
                xy=rrect(0, 0, 755.8, 438.9, 6),
                holes=[circle(a - 381, b - 222.55, 8.3, 24) for a, b in FHOLE],
                h=2.4,
                at=[0, 0, 37.1],
            ),
            dict(
                pts=[[n2(a - 381), n2(b - UF)] for a, b in both(TUB[::-1])],
                d=438.9,
                within=turned90(
                    [
                        (2.65 - 222.55, 0),
                        (346.4 - 222.55, 0),
                        (347.7 - 222.55, 0.5),
                        (348.7 - 222.55, 1.4),
                        (384.9 - 222.55, 37.1),
                        (384.9 - 222.55, 39),
                        (2.65 - 222.55, 39),
                    ]
                ),
            ),
            dict(
                pts=[
                    [n2(a - 381), n2(b - UF)]
                    for a, b in both(
                        [[82.43, 53.03], [76.57, 44.63], [92.49, 10.24], [93.42, 8.77], [95.18, 7.39], [98.01, 6.74]][::-1]
                    )
                ],
                d=60,
                at=[0, n2(-222.55 + 2.65 - 0.01), 0],
                cut=True,
            ),
            dict(box=[125.05, 92.25, 4], r=5.3, at=[n2(559.475 - 381), n2(249.675 - 222.55), -1], cut=True),
        ]
        + [dict(cyl=[9.05, 11], at=[n2(a - 381), n2(b - 222.55), -1], cut=True) for a, b in DHOLE],
    ),
    look=dict(type="chassis"),
    material="moulded plastic (as the case)",
    colour="#232220",
    finish="plate with a coarse grain, tub with a finer grain, both matt",
    detail=[
        "One piece: a flat plate let into the walls of the case from below, and a tub 37 mm deep in its middle that holds the sockets at the rear and the drive bay below.",
        "Both ends of the tub slope in at 65 degrees, the front slopes up at 45 degrees; the rear is open for the socket panel.",
        "21 screws in deep holes along both ends and the front, nine flush screws along the rear and four deep ones in the floor hold it.",
        "It ends 2.9 mm above the desk.",
    ],
    refs=[
        ("TBOT", "whole underside of a real unit, straight on"),
        ("REAR_D", "outline between the feet"),
        ("TRS", "tub from behind, real unit"),
        ("SFRONT", "front slope in the shade between the feet"),
    ],
    build=[
        "Plate with rounded corners and 21 holes.",
        "Tub: the front outline pulled along the depth, cut by the end outline (floor to y 347.5, then up to y 384.9).",
        "Open the rear for the socket panel, sink the seat of the drive lid, drill the four deep holes.",
    ],
    unknown=["wall thickness", "the inside"],
)
pan_xy = lambda L: [[n2(-(a - 381.0)), n2(-(b - PZ))] for a, b in L]


def pc(p_, dia, n=32):
    return circle(-(p_[0] - 381.0), -(p_[1] - PZ), dia, n)


def pb(p_, w_, h_, r_):
    return rrect(-(p_[0] - 381.0), -(p_[1] - PZ), w_, h_, r_)


VHOLES = [(x0 + (x1 - x0) * i / (n - 1), z_) for z_, x0, x1, n in VROW for i in range(n)]
P.part(
    "socket_panel",
    "Socket panel",
    "panel",
    dict(
        w=r(608.86, "outline without the bevel, x 76.57 to 685.43"),
        hgt=r(46.29, "z 6.74 to 53.03"),
        h=est(2.0, "usual wall of such a panel", 0.8),
    ),
    dims=dict(
        set_back=ph(SPY, "TRS+TCORNER", "its face lies this far behind the rear wall (two pictures of real units)", 0.8),
        plan_outline_mm=both(SPO[::-1]),
        bevel_round_it=r(2.6, "leaning edge between the walls and the panel", 0.6),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        base="back of the panel",
        c="drw",
        src="REAR_D",
        tol=0.2,
        solids=[
            dict(
                xy=pan_xy(both(SPO[::-1])),
                h=2.0,
                holes=[pc(q, 23.98, 48) for q in COMBO]
                + [pc(q, 22.4, 48) for q in XLRM + [XLRF]]
                + [pc(q, 5.2, 20) for q in SR + SRCA]
                + [pc((a, b), 11.7) for a in RCAX for b in RCAZ]
                + [pb((a, SWZ), 4.9, 7.53, 0.8) for a in SWX]
                + [
                    pc(GND, 4.5, 20),
                    pb(USBA, 14.79, 7.53, 0.8),
                    pb(USBC, 9.36, 3.59, 1.6),
                    pc(USBL, 2.98, 20),
                    pb(IEC, 28.2, 20.4, 3),
                ]
                + [pc(q, 2.5, 14) for q in VHOLES],
            )
        ],
    ),
    material="sheet metal or plastic, painted (est)",
    colour="#1b1a19",
    finish="matt black, fine texture, light grey print",
    detail=[
        "Six-sided panel sunk in the rear of the tub: narrow top corners, slanted ends, rounded lower corners.",
        "All rear sockets, their screws and the 125 vent holes are in it.",
        "The edges of case and tub round it lean toward the panel.",
    ],
    refs=[
        ("REAR_D", "outline, holes and print"),
        ("TRS", "whole panel on a real unit, straight on"),
        ("TCORNER", "close up on a real unit"),
        ("BACK", "panel with all sockets"),
        ("B17", "inputs close up, real unit"),
    ],
    build=[
        "Flat plate with the outline and all holes of profile.solids; set it 6.5 mm behind the rear wall.",
        "Lean the edge of the opening toward it.",
    ],
    unknown=["thickness", "material"],
)
# ---- plates on top (outline and holes of every plate are filled in after the placement, see plate_shapes) ------------------
PLATE_H = est(1.2, "painted sheet on the case; its edge is only seen as a line", 0.6)
BEV = dict(bevel_run=t(3.37, "the front edge falls away to the name strip", 0.3), bevel_drop=TROUGH)
UPREF = [("TA", "plate on a real unit"), ("TCORNER", "rear corner of the plate, real unit"), ("BACK", "plate from behind")]
P.part(
    "upper_plate_left",
    "Upper plate, left (microphones, MAIN FX 1)",
    "plate",
    dict(w=t(249.71, "x 3.95 to 253.66"), d=t(122.0, "y 3.5 to 125.5"), h=PLATE_H),
    dims=dict(
        plan_outline_mm=UPL,
        front_edge_y_at_the_end=t(97.61, "heavy line"),
        front_edge_y_at_the_screen=t(125.5, "line"),
        slope_deg=t(34.95, "0.70 mm per mm", 0.5),
        rear_corner_r=t(5.0, "inner corner follows the case corner", 0.6),
        **BEV,
    ),
    look=dict(type="plate"),
    material="thin metal (est), painted",
    colour="#8e7e6e",
    finish="champagne satin with a fine metallic grain; black print",
    detail=[
        "The front edge is not straight: at the end it stops at y 97.6, then runs at 35 degrees to y 125.5 beside the screen.",
        "Along the whole front edge the plate falls away in a 3.4 mm wide bevel of the same colour: beside the name strip it is the rear wall of the trough, beside the screen it forms a V groove with the black wall opposite.",
        "The inner edge (x 253.7) is the wall of the screen bay.",
    ],
    refs=[
        ("TOP", "outline and every opening"),
        ("I07", "plate edge and bevel close up"),
        ("B12", "plate from above, real unit, lights off"),
        ("DET1", "plate, bevel and strip close up"),
        ("HERO", "plate at an angle"),
    ]
    + UPREF,
    build=[
        "Plate from profile.solids: outline with one hole for every control.",
        "The bevel strips along the front edge are the other entries.",
        "Champagne metallic paint, black legends.",
    ],
    unknown=["true thickness", "whether it is metal or painted plastic"],
)
P.part(
    "upper_plate_right",
    "Upper plate, right (levels, media, MAIN FX 2)",
    "plate",
    dict(w=t(249.71, "x 508.35 to 758.05"), d=t(122.0, "y 3.5 to 125.5"), h=PLATE_H),
    dims=dict(
        plan_outline_mm=mir(UPL),
        slope_deg=t(34.95, "0.70 mm per mm", 0.5),
        rear_corner_r=t(5.0, "inner corner follows the case corner", 0.6),
        **BEV,
    ),
    look=dict(type="plate"),
    material="thin metal (est), painted",
    colour="#8e7e6e",
    finish="champagne satin with a fine metallic grain; black print",
    detail=[
        "Mirror image of the left plate, with other openings.",
        "It has the round hollow and the three openings for the media covers.",
    ],
    refs=[
        ("TOP", "outline and openings"),
        ("I06", "plate from above, real unit"),
        ("B13", "plate with the media covers, real unit, lights off"),
        ("TB", "plate on a real unit"),
    ]
    + UPREF[2:],
    build=[
        "Mirror the left outline about x 381; its own holes are in profile.solids.",
        "The same bevel strips along the front edge.",
    ],
    unknown=["true thickness"],
)
P.part(
    "name_strip_left",
    "Name strip, left",
    "strip",
    dict(
        w=t(152.95, "x 6.85 to 159.8"),
        d=t(19.1, "y 100.98 to 120.08"),
        h=est(0.8, "gloss film or sheet on the floor of the trough", 0.5),
    ),
    dims=dict(plan_outline_mm=STR, trough_depth=TROUGH),
    profile=dict(kind="plan", xy=[[n2(a - 83.325), n2(b - 110.53)] for a, b in STR], c="drw", src="TOP", tol=0.25),
    look=dict(type="plate"),
    material="gloss black acrylic or film (est)",
    colour="#0b0b0a",
    finish="mirror gloss",
    detail=[
        "Floor of a trough between the light upper plate and the black deck plate. All four walls lean, about 3 mm wide, with mitred corners: rear and slanted wall in champagne (part of the upper plate), end and front wall in the grain of the case.",
        "It carries the maker name: leave blank.",
    ],
    refs=[
        ("TOP", "floor and bevel lines"),
        ("TDECK", "strip on a real unit"),
        ("DET1", "strip and its walls close up"),
        ("HERO", "gloss strip and its walls"),
    ],
    build=["Sheet with the outline of profile.xy on the floor of the trough.", "Gloss black, no print."],
    unknown=["whether it is a separate sheet or a gloss field of the case"],
)
P.part(
    "name_strip_right",
    "Name strip, right",
    "strip",
    dict(
        w=t(152.95, "x 602.2 to 755.15"),
        d=t(19.1, "y 100.98 to 120.08"),
        h=est(0.8, "gloss film or sheet on the floor of the trough", 0.5),
    ),
    dims=dict(plan_outline_mm=mir(STR), trough_depth=TROUGH),
    profile=dict(kind="plan", xy=[[n2(a - 678.675), n2(b - 110.53)] for a, b in mir(STR)], c="drw", src="TOP", tol=0.25),
    look=dict(type="plate"),
    material="gloss black acrylic or film (est)",
    colour="#0b0b0a",
    finish="mirror gloss",
    detail=["Mirror image of the left strip; carries the model name: leave blank."],
    refs=[
        ("TOP", "floor and bevel lines"),
        ("TA", "strip on a real unit"),
        ("TB", "strip on a real unit, other side"),
        ("HERO", "gloss strip and its walls"),
    ],
    build=["Mirror the left strip about x 381."],
    unknown=["whether it is a separate sheet or a gloss field of the case"],
)
for side, x0, L in (("left", 4.1, DKL), ("right", 497.93, mir(DKL))):
    P.part(
        f"deck_plate_{side}",
        f"Deck plate, {side}",
        "plate",
        dict(w=t(259.97, "outer edge to the groove beside the mixer"), d=t(317.49, "y 123.59 to 441.08"), h=PLATE_H),
        dims=dict(
            plan_outline_mm=L,
            jog_opening_dia=t(204.84, "edge of the opening for the jog wheel"),
            outer_corner_r=t(5.0, "front corner beside the case corner", 0.8),
        ),
        look=dict(type="plate"),
        material="metal plate, black (a review calls it a matt metal plate)",
        colour="#21201e",
        finish="black, brushed from left to right; light grey print",
        detail=[
            "The rear edge has a step beside the upper plate: y 123.6 at the end, 132.5 beside the mixer, joined at 35 degrees.",
            "The brushed lines run from left to right.",
            "A black groove 2.1 mm wide parts it from the mixer plate.",
        ],
        refs=[
            ("TOP", "outline and openings"),
            ("TDECK", "brushed plate on a real unit"),
            ("B10", "plate round CUE, PLAY and pads, real unit") if side == "left" else ("TB", "plate on a real unit"),
            ("FLAT", "brushed lines and print"),
            ("CROSS", "review text: matt metal plate"),
        ],
        build=[
            "Plate from profile.xy with profile.holes (jog wheel, pads, pitch fader, one for every key and knob).",
            "Brushed roughness map along x.",
        ],
        unknown=["true thickness"],
    )
P.part(
    "mixer_plate",
    "Mixer plate",
    "plate",
    dict(w=t(229.71, "x 266.19 to 495.9"), d=t(308.57, "y 132.51 to 441.08"), h=PLATE_H),
    dims=dict(
        groove_w=t(2.12, "black groove on both sides"),
        crossfader_bay_w=t(151.0, "x 305.6 to 456.6"),
        crossfader_bay_d=t(34.67, "y 406.6 to 441.25"),
    ),
    look=dict(type="plate"),
    material="metal plate, black (a review calls it a matt metal plate)",
    colour="#262522",
    finish="black, brushed from left to right; light grey print",
    detail=[
        "Lies between the two grooves; its rear edge is the straight line under the screen.",
        "The crossfader plate is let into its front edge.",
    ],
    refs=[
        ("TOP", "outline and openings"),
        ("TMIX", "plate on a real unit"),
        ("B06", "plate round the faders, real unit"),
        ("FLAT", "print and brushed lines"),
    ],
    build=[
        "Plate from profile.xy: the bay for the crossfader plate is part of the outline.",
        "profile.holes: one for every control.",
    ],
    unknown=["true thickness"],
)
P.part(
    "crossfader_plate",
    "Crossfader plate",
    "plate",
    dict(w=T["xf_plate_in"].w, d=T["xf_plate_in"].h, h=PLATE_H),
    dims=dict(
        bay_w=T["xf_plate"].w,
        bay_d=T["xf_plate"].h,
        corner_r=t(3.6, "rear corners of the bay", 0.4),
        screw_pitch=T["xf_screwR"].x - T["xf_screwL"].x,
    ),
    look=dict(type="plate"),
    material="metal plate, black (as the mixer plate)",
    colour="#262522",
    finish="black, brushed as the mixer plate",
    detail=[
        "Loose plate with a 1 mm gap round it and rounded rear corners; two cross-head screws hold it so that the crossfader can be changed."
    ],
    refs=[
        ("TOP", "plate, screws and slot"),
        ("B06", "plate and both screws, real unit"),
        ("FLAT", "plate and both screws"),
        ("BON", "text: crossfader can be replaced"),
    ],
    build=["Rounded plate in its bay (profile.xy, profile.holes).", "Two screws, one slot."],
    unknown=["true thickness"],
)
P.part(
    "screw_xf",
    "Screw of the crossfader plate",
    "screw",
    dict(dia=T["xf_screwL"].dia, h=est(1.6, "countersunk head, its face level with the plate", 0.5)),
    dims=dict(
        cross_w=ph(3.6, "FLAT", "cross recess", 0.5),
        opening_dia=est(6.6, "countersink in the plate, just wider than the head", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="under the head",
        c="drw",
        src="TOP+FLAT",
        tol=0.3,
        solids=[
            dict(rz=[[1.3, 0], [float(T["xf_screwL"].dia) / 2, 1.2], [float(T["xf_screwL"].dia) / 2, 1.6], [0, 1.6]]),
            dict(box=[3.4, 0.75, 2], r=0.1, at=[0, 0, 0.8], cut=True),
            dict(box=[0.75, 3.4, 2], r=0.1, at=[0, 0, 0.8], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1c",
    finish="black",
    detail=["Flat head with a cross recess, sunk level with the plate."],
    refs=[("TOP", "both heads"), ("FLAT", "cross recess visible"), ("B06", "both heads on a real unit"), ("TMIX", "real unit")],
    build=["Countersunk head with a cross recess, flush in the plate."],
    unknown=["thread"],
)


def plate_shapes():
    """outline and holes of every top plate, from the placed pieces: a hole for each opening and slot whose middle lies on the plate; openings inside a bigger one are left to that one"""
    O = []
    for i in P.items:
        q = P.parts[i["part"]]
        d_, kw = q["dims"], i.get("kw") or {}
        if (i.get("points") or i.get("face") or "top") != "top" or i.get("axis") or i.get("parent") in ("case", "tub"):
            continue
        x, y = (float(i["a"]), float(i["b"])) if "a" in i else (float(i["x"]), float(i["y"]))
        s = kw.get("slot")
        g = lambda k: float(d_[k]) if k in d_ else None
        if g("opening_dia"):
            O.append(
                (x, y, g("opening_dia"), g("opening_dia"), circle(x, y, g("opening_dia"), 128 if g("opening_dia") > 100 else 48))
            )
        elif g("opening_w") and g("opening_d"):
            a, b = (
                (g("opening_w"), g("opening_d"))
                if round(float(kw.get("rot_deg") or 0)) % 180 == 0
                else (g("opening_d"), g("opening_w"))
            )
            O.append((x, y, a, b, rrect(x, y, a, b, g("opening_corner_r") or 0.5)))
        if s:
            a, b, x, y = (
                (float(s["w"]), float(s["y1"]) - float(s["y0"]), float(s["x"]), (float(s["y0"]) + float(s["y1"])) / 2)
                if "y0" in s
                else (float(s["x1"]) - float(s["x0"]), float(s["w"]), (float(s["x0"]) + float(s["x1"])) / 2, float(s["y"]))
            )
            O.append((x, y, a, b, rrect(x, y, a, b, 0.4)))
    inside = (
        lambda a, b: a is not b
        and abs(a[0] - b[0]) + a[2] / 2 <= b[2] / 2 + 0.2
        and abs(a[1] - b[1]) + a[3] / 2 <= b[3] / 2 + 0.2
    )
    O = [o for k, o in enumerate(O) if not any(inside(o, b) and (not inside(b, o) or j < k) for j, b in enumerate(O))]

    def on(px, py, L):
        n, c = len(L), False
        for k in range(n):
            (x1, y1), (x2, y2) = L[k], L[k - 1]
            if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1:
                c = not c
        return c

    b0, b1, y1 = 381.08 - 75.5, 381.08 + 75.5, 406.6
    R_ = 3.6
    corner = lambda cx, cy, r_, a0: [
        [n2(cx + r_ * cos(radians(a0 + 15 * k))), n2(cy + r_ * sin(radians(a0 + 15 * k)))] for k in range(7)
    ]
    UPO = corner(8.95, 8.5, 5.0, 180) + UPL[1:]  # rear outer corner rounded
    DKO = DKL[:5] + corner(9.1, 436.08, 5.0, 90)  # front outer corner rounded
    MXO = (
        [[266.19, 132.51], [495.9, 132.51], [495.9, 441.08], [b1, 441.08]]
        + [[n2(b1 - R_ + R_ * cos(radians(a))), n2(y1 + R_ - R_ * sin(radians(a)))] for a in range(0, 91, 15)]
        + [[n2(b0 + R_ - R_ * sin(radians(a))), n2(y1 + R_ - R_ * cos(radians(a)))] for a in range(0, 91, 15)]
        + [[b0, 441.08], [266.19, 441.08]]
    )
    x, y, w_, d_ = (float(getattr(T["xf_plate_in"], k)) for k in "xywh")
    XFO = (
        [[n2(x + w_ / 2), n2(y + d_ / 2)], [n2(x - w_ / 2), n2(y + d_ / 2)]]
        + corner(x - w_ / 2 + 2.8, y - d_ / 2 + 2.8, 2.8, 180)
        + corner(x + w_ / 2 - 2.8, y - d_ / 2 + 2.8, 2.8, 270)
    )
    mirP = lambda L: [[n2(762 - a), b] for a, b in L][::-1]
    used = 0
    bev = lambda m, cx, cy: [
        dict(
            slope(m * (a - 381) + 381 - cx, b - cy, m * (c - 381) + 381 - cx, e - cy, g if m > 0 else 180 - g, 3.37),
            at=[n2((m * (a - 381) + m * (c - 381)) / 2 + 381 - cx), n2((b + e) / 2 - cy), -0.6],
        )
        for a, b, c, e, g in (
            (3.95, 97.61, 134.4, 97.61, 90),
            (133.8, 97.61, 173.7, 125.5, 124.95),
            (173.4, 125.5, 253.66, 125.5, 90),
        )
    ]
    for id, L, cx, cy, m in (
        ("upper_plate_left", UPO, 128.805, 64.5, 1),
        ("upper_plate_right", mirP(UPO), 633.195, 64.5, -1),
        ("deck_plate_left", DKO, 134.085, 282.335, 0),
        ("deck_plate_right", mirP(DKO), 627.915, 282.335, 0),
        ("mixer_plate", MXO, 381.045, 286.795, 0),
        ("crossfader_plate", XFO, x, y, 0),
    ):
        H_ = [o[4] for o in O if on(o[0], o[1], L)]
        used += len(H_)
        o_ = lambda Q: [[n2(a - cx), n2(b - cy)] for a, b in Q]
        for h_ in H_:
            if not all(on(a, b, L) for a, b in h_):
                raise SystemExit(f"{id}: a hole crosses the edge of the plate near {h_[0]}")
        shape = dict(xy=o_(L), holes=[o_(h_) for h_ in H_])
        P.parts[id]["profile"] = (
            dict(
                kind="solids",
                base="back of the plate, 1.2 mm below the top face",
                c="drw",
                src="TOP",
                tol=0.25,
                solids=[dict(shape, h=1.2)] + bev(m, cx, cy),
            )
            if m
            else dict(kind="plan", base="back of the plate", c="drw", src="TOP", tol=0.25, **shape)
        )
    print(
        "plate holes",
        used,
        "of",
        len(O),
        "openings;",
        [
            (round(o[0], 1), round(o[1], 1))
            for o in O
            if not any(on(o[0], o[1], L) for L in (UPO, mirP(UPO), DKO, mirP(DKO), MXO, XFO))
        ],
        "lie on no plate",
    )


# ---- screen, its bay, hinge covers and stand -------------------------------------------------------------------------------
def soft(L, r_, n=4):
    """a path with its corners rounded: r_ mm are taken off on both sides of every corner"""
    out = [list(L[0])]
    for a, v, b in zip(L, L[1:], L[2:]):
        e = lambda p_, o: [
            v[k] + (p_[k] - v[k]) * min(1, o / max(1e-6, sum((p_[j] - v[j]) ** 2 for j in range(len(v))) ** 0.5))
            for k in range(len(v))
        ]
        p1, p2 = e(a, r_), e(b, r_)
        out += [
            [n2((1 - s_) ** 2 * p1[k] + 2 * s_ * (1 - s_) * v[k] + s_ * s_ * p2[k]) for k in range(len(v))]
            for s_ in [i / n for i in range(n + 1)]
        ]
    return [[n2(c_) for c_ in p_] for p_ in out + [list(L[-1])]]


def band(r0, r1, a0, a1, step=4):
    """cross section of a band round the hinge line: [toward the player, height] from the line; degrees below the horizontal that points to the rear"""
    k = max(3, int((a1 - a0) / step))
    A = [radians(a0 + (a1 - a0) * i / k) for i in range(k + 1)]
    return [[-r1 * cos(a), -r1 * sin(a)] for a in A] + [[-r0 * cos(a), -r0 * sin(a)] for a in A[::-1]]


def fit(L):
    """shift a cross section to its own middle and lowest point; returns it and the shift"""
    y_, z_ = (min(p_[0] for p_ in L) + max(p_[0] for p_ in L)) / 2, min(p_[1] for p_ in L)
    return [[n2(a - y_), n2(b - z_)] for a, b in L], y_, z_


HY, HZ = 120.3, 73.25  # the line about which the screen tilts: y, z; it runs along x
tr = lambda v, how, tol: ph(v, "TREAR", how, tol)  # read on the high rear photo with a solved camera
WZ = 61.5  # underside of the bay
TEETH_Y = [56.9, 49.3, 41.7, 34.1, 26.6, 19.1, 11.6]
P.part(
    "screen_well",
    "Screen bay with the notches for the stand",
    "panel",
    dict(
        w=T["scr_well"].w,
        d=t(132.5, "open at the rear, front wall at the mixer plate"),
        h=ph(22.35, "TREAR", "from the underside of the plates down to 5 mm below the floor (thickness est)", 1.5),
    ),
    dims=dict(
        inner_w=t(249.8, "x 256.3 to 506.1, second line beside each wall", 0.4),
        floor_z=tr(66.5, "floor of the bay, above the desk", 1.0),
        tray_x0=tr(318.5, "sunk tray for the stand", 1.0),
        tray_x1=tr(443.85, "sunk tray for the stand", 1.0),
        tray_y0=tr(6.4, "its rear edge", 1.5),
        tray_y1=tr(70.0, "its front edge", 2.0),
        tray_floor_z=tr(63.5, "floor of the tray, above the desk", 1.2),
        teeth_per_side=tr(7, "counted", 0),
        tooth_foot_w=tr(17.9, "x 416.8 to 434.8 and 327.2 to 345.2", 0.6),
        tooth_top_w=tr(13.0, "the ends lean", 0.6),
        tooth_h=tr(2.6, "height", 0.6),
        tooth_d=tr(2.5, "from rear to front", 0.6),
        tooth_y=TEETH_Y,
        tooth_pitch=tr(7.55, "mean of six steps", 0.15),
        rib_x=tr(381.1, "small rib in the middle, x 377.7 to 384.5, y 31.4", 0.8),
        disc_dia=tr(7.4, "two light grey discs at x 281.3 and 480.9, y 12.5", 0.8),
    ),
    profile=dict(
        kind="solids",
        base="5 mm below the floor of the bay, z 61.5",
        c="photo",
        src="TREAR+TOP",
        tol=1.0,
        solids=[
            dict(box=[254.75, 132.5, 22.35], r=0.3),
            dict(box=[249.8, 141.2, 30], r=0.5, at=[0, -5.65, 5.35], cut=True),
            dict(box=[249.8, 129.0, 30], r=0.5, at=[0, 0.75, 5.0], cut=True),  # rear edge .35 higher than the floor
            dict(box=[125.35, 63.6, 30], r=1.5, at=[0.13, -28.05, 2.0], cut=True),
            dict(box=[12.8, 9, 30], r=0.5, at=[-66.34, 0.25, 1.2], cut=True),
            dict(box=[13.5, 9, 30], r=0.5, at=[66.11, 0.25, 1.2], cut=True),
            dict(box=[46, 13.5, 40], r=0.5, at=[-90.44, 28.6, -5], cut=True),
            dict(box=[46, 13.5, 40], r=0.5, at=[90.41, 28.6, -5], cut=True),
            dict(box=[56, 14, 40], r=0.5, at=[0.21, 43.5, -5], cut=True),
        ]
        + [
            dict(pts=[[-8.95, 0], [-6.5, 2.6], [6.5, 2.6], [8.95, 0]], d=2.5, at=[n2(cx - 381.04), n2(y_ - 66.25), 2.0])
            for cx in (425.8, 336.2)
            for y_ in TEETH_Y
        ]
        + [dict(box=[6.8, 1.6, 2.0], r=0.3, at=[0.06, -34.85, 2.0])]
        + [dict(cyl=[7.4, 0.3], at=[n2(x_ - 381.04), -53.75, 5.0], colour="#8c8c8a") for x_ in (281.3, 480.9)]
        + [dict(box=[125.0, 0.8, 0.3], at=[0.13, -60.2, 5.0], colour="#a8a8a6")],
    ),
    look=dict(type="panel"),
    material="moulded plastic (as the case)",
    colour="#1d1c1b",
    finish="fine grain, matt",
    detail=[
        "Black bay between the two light plates, open to the rear, in which the screen lies when it is folded down.",
        "In the middle of its floor lies a sunk tray with two rows of seven teeth: the foot of the wire stand drops between two of them, which gives the steps of the tilt.",
        "A bright thin edge runs along the rear of the tray, three fine lines along its front.",
        "Two light grey discs sit near the rear edge (bumpers or plugs, est).",
    ],
    refs=[
        ("TREAR", "bay, tray and teeth on a real unit, screen up"),
        ("B16", "teeth and foot of the stand close up, real unit"),
        ("BACK", "bay with the screen up"),
        ("EREAR", "bay straight from behind"),
    ],
    build=[
        "Open box; its floor is 0.35 mm below the rear edge.",
        "Sink the tray, stand the 14 teeth and the small rib in it.",
        "Slots for the hinge covers and the cable cover (est: hidden by the screen on every picture).",
    ],
    unknown=["front half of the floor: always hidden by the screen", "depth of the slots for the hinge covers"],
)
RAISED = dict(
    kind="tilt",
    axis="x",
    pivot_mm=dict(y=tr(HY, "hinge line", 1.2), z=tr(HZ, "hinge line, above the desk", 1.5)),
    usual_angle_deg=tr(46.1, "high rear photo; two front photos give 45.0, the maker end views 38.9 and 39.0", 1.0),
    steps_deg=[0, 23, 33, 40, 45.5, 51, 55],
    steps_note="from the seven teeth and the length of the stand, +-2; 0 = lying flat",
    moves_with_it=[
        "screen.housing",
        "screen.glass",
        "screen.touchscreen",
        "screen.hinge_cover_l",
        "screen.hinge_cover_r",
        "screen.cable_cover",
        "screen.stand_pivot_l",
        "screen.stand_pivot_r",
        "screw.screen_1",
        "screw.screen_2",
        "screw.screen_3",
        "screw.screen_4",
        "screw.screen_5",
    ],
)
SCRW = [(270.65, -39.2), (381.2, -39.2), (491.9, -39.2), (270.4, 31.0), (491.6, 31.0)]
P.part(
    "screen_housing",
    "Screen housing",
    "panel",
    dict(w=T["scr_case"].w, d=T["scr_case"].h, h=r(18.2, "z 66.86 to 85.05, lying flat")),
    dims=dict(
        chamfer_top=r(1.35, "lines at z 83.7 and 84.9"),
        chamfer_bottom=r(1.3, "lines at z 67.8 and 69.0"),
        corner_r=t(6.0, "corner seen from above", 0.8),
        band_in_front_of_the_glass=t(18.15, "y 110.87 to 129.02", 0.4),
        band_behind_the_glass=t(3.9, "y -51.75 to -47.85", 0.4),
        screw_hole_dia=u(5.2, "five sunk screw holes in the back", 0.3),
        stub_pocket_note="two pockets in the back take the stubs of the wire stand",
    ),
    profile=dict(
        kind="solids",
        base="back of the housing (its underside when it lies flat)",
        c="drw",
        src="REAR_D+TOP",
        tol=0.25,
        solids=[
            dict(inset=[[1.3, 0], [0, 1.3], [0, 16.85], [1.35, 18.2]], w=248.21, d=180.77, r=6.0),
            dict(box=[240.1, 158.74, 4], r=2.0, at=[-0.02, -7.11, 17.0], cut=True),
        ]
        + [dict(cyl=[5.2, 3], at=[n2(a - 381.01), n2(b - 38.62), -1.8], cut=True) for a, b in SCRW]
        + [dict(cyl=[7.0, 13], at=[n2(x_ - 381.01), n2(66.0 - 38.62), -0.4], axis=[1, 0, 0], cut=True) for x_ in (310.4, 438.8)],
    ),
    look=dict(type="panel"),
    material="moulded plastic (ABS, est)",
    colour="#1c1b1a",
    finish="fine grain, matt; narrow gloss chamfer round the glass",
    detail=[
        "Flat slab with sharp chamfers on all edges.",
        "Lying down its glass is level with the plates and it stands out 51.75 mm behind the case.",
        "The hinge sits near its front edge: raised, the rear edge goes up and the front band dips into the bay.",
        "Back: plain, five small screws in sunk holes, two pivots of the wire stand; a thin upright slit near the upper edge.",
    ],
    motion=RAISED,
    refs=[
        ("TOP", "plan, lying flat"),
        ("REAR_D", "rear edge, lying flat"),
        ("TREAR", "back of the housing on a real unit, screen up"),
        ("B14", "back with the stand, real unit"),
        ("ELEFT", "left end, screen up"),
        ("I08", "corner on a real unit"),
    ],
    build=[
        "Rounded slab with chamfers (profile.solids).",
        "Pocket for the glass.",
        "Five sunk screw holes and the pockets for the stubs in the back.",
        "To raise it, turn all pieces of motion.moves_with_it about the hinge line.",
    ],
    unknown=["inside"],
)
P.part(
    "screen_glass",
    "Screen glass",
    "lens",
    dict(
        w=T["scr_glass"].w,
        d=T["scr_glass"].h,
        h=est(1.1, "usual cover glass of a touch screen", 0.4),
        corner_r=t(2.0, "corner", 0.6),
    ),
    dims=dict(active_w=T["scr_active"].w, active_d=T["scr_active"].h),
    profile=dict(
        kind="inset", inset=[[0, 0], [0, 0.9], [0.2, 1.1]], r=2.0, base="floor of its pocket", c="est", src="TOP", tol=0.4
    ),
    look=dict(type="lens"),
    material="glass",
    colour="#0a0a0b",
    finish="mirror gloss",
    detail=["One pane over the whole front, level with the housing; the picture area is 217.3 x 135.9 mm (10.1 inch)."],
    refs=[
        ("TOP", "glass and picture area"),
        ("I11", "screen on a real unit"),
        ("TFRONT", "raised screen on a real unit"),
        ("FLAT", "lit screen"),
    ],
    build=["Pane flush in the housing."],
    unknown=["thickness"],
)
P.part(
    "screen_area",
    "Picture area of the screen",
    "display",
    dict(
        w=T["scr_active"].w,
        d=T["scr_active"].h,
        h=est(0.05, "drawn as a film on the glass so that it shows; the real picture lies behind the glass", 0.05),
    ),
    look=dict(
        type="display", style="lcd", accent="#3b7bff", raise_mm=0, tilt_deg=0, housing=dict(w=248.2, d=180.8, color="#1c1b1a")
    ),
    dims=dict(diagonal=t(256.3, "from its sides"), pixels_x=pub(1280, "SPEC78", tol=0), pixels_y=pub(800, "SPEC78", tol=0)),
    profile=dict(kind="inset", inset=[[0, 0], [0, 0.05]], base="top of the glass", c="drw", src="TOP", tol=0.25),
    light=dict(colour="#ffffff", where="LCD picture"),
    material="LCD behind glass, optically bonded",
    colour="#101012",
    finish="gloss",
    refs=[
        ("TOP", "inner frame"),
        ("I11", "lit picture"),
        ("TFRONT", "lit picture on a real unit"),
        ("SPEC78", "10.1 inch, 1280 x 800"),
    ],
    build=["Emissive rectangle just under the glass; draw own generic content."],
    motion=RAISED,
)
hb, hby, hbz = fit(band(29.0, 31.0, 11, 48))
cb, cby, cbz = fit(band(15.0, 17.0, 22, 75))
P.part(
    "hinge_cover",
    "Hinge cover",
    "hinge",
    dict(
        w=tr(45.0, "x 268.1 to 313.1 and 448.9 to 494.0", 0.8),
        d=tr(n2(max(a for a, b in hb) - min(a for a, b in hb)), "from radius and angles", 2.0),
        h=tr(n2(max(b for a, b in hb)), "from radius and angles", 2.0),
    ),
    dims=dict(
        radius=tr(31.0, "outer face, round the hinge line", 2.0),
        thickness=est(2.0, "only its outer face is seen", 0.8),
        from_deg=tr(11, "below the back of the screen, seen from the hinge line, screen lying flat", 3),
        to_deg=tr(48, "where it goes into the bay when the screen is up", 4),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point, screen lying flat",
        c="photo",
        src="TREAR",
        tol=2.0,
        solids=[dict(pts=hb, d=45.0, turn=90)],
    ),
    look=dict(type="panel"),
    material="moulded plastic",
    colour="#262523",
    finish="fine grain, matt",
    detail=[
        "Curved cover on the back of the screen: part of a tube round the hinge line. When the screen goes up it comes out of a slot in the bay; when the screen lies flat it is hidden in the case.",
        "One left, one right; the hinge itself is behind it and is never seen.",
    ],
    motion=RAISED,
    refs=[
        ("TREAR", "both covers on a real unit"),
        ("B14", "both covers from behind, real unit"),
        ("B16", "cover close up, real unit"),
        ("BACK", "both covers"),
    ],
    build=["Pull the band of profile.solids 45 mm wide.", "Turn it with the screen about the hinge line."],
    unknown=["the hinge under it", "thickness"],
)
P.part(
    "cable_cover",
    "Cover over the cable between the hinges",
    "hinge",
    dict(
        w=tr(54.5, "x 354 to 408.5", 1.0),
        d=tr(n2(max(a for a, b in cb) - min(a for a, b in cb)), "from radius and angles", 3.0),
        h=tr(n2(max(b for a, b in cb)), "from radius and angles", 3.0),
    ),
    dims=dict(
        radius=tr(17.0, "outer face, round the hinge line", 3.0),
        thickness=est(2.0, "only its outer face is seen", 0.8),
        corner_cut=tr(4.0, "upper corners cut at 45 degrees", 1.0),
        from_deg=tr(22, "below the back of the screen, seen from the hinge line", 6),
        to_deg=tr(75, "where it goes into the bay", 8),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point, screen lying flat",
        c="photo",
        src="TREAR",
        tol=3.0,
        solids=[dict(pts=cb, d=54.5, turn=90)],
    ),
    look=dict(type="panel"),
    material="moulded plastic",
    colour="#262523",
    finish="fine grain, matt",
    detail=["Smaller curved cover in the middle; the screen cable runs under it (est).", "Both upper corners are cut off."],
    motion=RAISED,
    refs=[
        ("TREAR", "between the hinge covers, real unit"),
        ("B14", "from behind, real unit"),
        ("BACK", "between the hinge covers"),
    ],
    build=["Pull the band of profile.solids 54.5 mm wide, cut the upper corners by 4 mm.", "Turn it with the screen."],
    unknown=["what lies under it"],
)
P.part(
    "stand_pivot",
    "Pivot stub of the wire stand",
    "hinge",
    dict(w=tr(11.0, "x 311.4 to 322.4 and 439.8 to 450.8", 0.6), d=tr(5.2, "diameter", 0.4), h=tr(5.2, "diameter", 0.4)),
    dims=dict(axis_z_flat=tr(66.45, "middle of the stub above the desk, screen lying flat", 1.0)),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="photo",
        src="TREAR",
        tol=0.5,
        solids=[dict(cyl=[5.2, 11.0], bevel=0.4, at=[-5.5, 0, 2.6], axis=[1, 0, 0])],
    ),
    look=dict(type="hinge"),
    material="plastic",
    colour="#1c1b1a",
    finish="satin black",
    detail=["Short round stub on the back of the screen, half sunk in it; the end of the wire turns in it."],
    motion=RAISED,
    refs=[("TREAR", "both stubs on a real unit"), ("B14", "both stubs, real unit"), ("BACK", "both stubs")],
    build=["Cylinder lying along x."],
    unknown=["how the wire is held"],
)
WS = lambda L: [[n2(a - 381.15), n2(s_ - 28.25), 1.65] for a, s_ in L]
P.part(
    "stand_wire",
    "Wire stand of the screen",
    "other",
    dict(
        w=tr(117.8, "over both legs", 0.8), d=tr(59.8, "foot bar to pivot, outside", 0.8), h=tr(3.3, "thickness of the wire", 0.3)
    ),
    dims=dict(
        leg_x=[323.9, 438.4],
        leg_length=tr(56.5, "foot bar to pivot, middle to middle", 0.8),
        foot_inner_x=[343.7, 418.5],
        cross_piece_x=[363.4, 399.0],
        cross_piece_from_foot=tr(24.4, "middle to middle", 0.6),
        corner_r=tr(4.0, "corners", 1.0),
        sleeve_dia=tr(4.0, "grey sleeves on the foot", 0.4),
        sleeve_len=tr(12.0, "x 328.4 to 340.4 and 421.8 to 433.8", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="the desk side of the wire",
        c="photo",
        src="TREAR",
        tol=0.8,
        solids=[
            dict(
                path=soft(
                    WS(
                        [
                            (381.1, 56.5),
                            (323.9, 56.5),
                            (323.9, 0),
                            (343.7, 0),
                            (363.4, 24.4),
                            (399.0, 24.4),
                            (418.5, 0),
                            (438.4, 0),
                            (438.4, 56.5),
                            (381.1, 56.5),
                        ]
                    ),
                    4.0,
                ),
                dia=3.3,
            )
        ]
        + [
            dict(cyl=[4.0, 12.0], bevel=0.3, at=[n2(x_ - 381.15), -28.25, 1.65], axis=[1, 0, 0], colour="#8f9092", metal=False)
            for x_ in (328.4, 421.8)
        ],
    ),
    look=dict(type="stem"),
    material="steel wire, bright",
    colour="#c9cac8",
    finish="polished, grey sleeves of rubber or plastic on the foot",
    detail=[
        "One bent wire: two legs, a foot bar at each side, two slanted pieces and a cross piece between them, like a flat letter M.",
        "The two sleeves on the foot drop between the teeth of the tray.",
        "Screen flat: it lies folded in the tray. Screen up: it leans back from its pivots (y about 76, z about 107) to the teeth (at 45 degrees: y 38.1, z 65.5).",
    ],
    motion=dict(kind="swing", axis="x", pivot="stub on the back of the screen"),
    refs=[
        ("TREAR", "stand in the teeth, real unit"),
        ("B14", "stand from behind, real unit"),
        ("B16", "foot and sleeves close up, real unit"),
        ("EREAR", "straight from behind"),
    ],
    build=["Tube along the path of profile.solids, both ends meet behind the screen.", "Two sleeves on the foot bars."],
    unknown=["the top bar: hidden by the stubs and the screen"],
)
P.part(
    "screw_screen",
    "Small screw on the back of the screen",
    "screw",
    dict(dia=u(3.6, "head in its sunk hole", 0.3), h=est(0.9, "low head, the hole is about 1.2 deep", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross_w=u(2.0, "cross recess", 0.4), hole_dia=u(5.2, "sunk hole", 0.3)),
    profile=dict(kind="solids", base="floor of the sunk hole", c="photo", src="TBOT", tol=0.4, solids=pan(3.6, 0.9, 2.0, 0.5)),
    material="steel",
    colour="#1b1a19",
    finish="black",
    detail=[
        "Small head with a cross recess in a sunk hole.",
        "Three along the edge that lies at the rear when the screen is flat, two level with the stand. Four more small ones sit beside the stand.",
    ],
    refs=[
        ("TBOT", "three along the rear edge of the screen"),
        ("TREAR", "back of the raised screen, real unit"),
        ("TCORNER", "back of the screen on a real unit"),
    ],
    build=["Low head with a cross recess, sunk."],
    unknown=["thread", "exact place of the four small ones beside the stand"],
)
# ---- jog wheel -----------------------------------------------------------------------------------------------------------
JX, JY = float(T["jog_outer"].x), 245.86
JR = [
    [101.3, 0],
    [91.0, 17.1],
    [88.9, 17.1],
    [88.9, 17.6],
    [86.9, 17.6],
    [86.9, 17.47],
    [37.2, 17.47],
    [37.2, 12.6],
    [0, 12.6],
]  # the hollow in the middle takes the display
FT_DEG, LE_DEG, LE_R, LE_H = (
    60.2,
    64.75,
    91.2,
    11.0,
)  # finger pockets: middle of the foot and of the ledge, radius and height of the ledge


def pockets():
    """18 pockets: a leaning trapezoid prism whose inner face is the flat facet from the foot to the ledge, and a box above the ledge"""
    out, half = [], radians((LE_DEG - FT_DEG) / 2)
    run, L = (101.3 - LE_R) * cos(half), 0
    L = hypot(run, LE_H)
    un, zn = LE_H / L, run / L
    uf, ul = -101.3 * sin(half), LE_R * sin(half)
    dp = 10.0
    for i in range(18):
        a, b = radians((FT_DEG + LE_DEG) / 2 + 20 * i), LE_DEG + 20 * i
        r0 = 101.3 * cos(half)
        k = (ul - uf) / L
        g = (7.6 - 11.5) / L
        P0 = [(r0 + un * dp / 2) * sin(a), -(r0 + un * dp / 2) * cos(a), zn * dp / 2]
        out += [
            dict(
                pts=q3([[uf - 11.5 - 2 * (k - g), -2], [uf + 11.5 - 2 * (k + g), -2], [ul + 7.6, L], [ul - 7.6, L]]),
                d=dp,
                at=[n2(P0[0]), n2(P0[1]), n2(P0[2])],
                axis=[round(-run / L * sin(a), 5), round(run / L * cos(a), 5), round(LE_H / L, 5)],
                cut=True,
            ),
            dict(
                box=[15.2, 12, 9],
                at=[n2((LE_R + 6) * sin(radians(b))), n2(-(LE_R + 6) * cos(radians(b))), LE_H],
                turn=n2(b % 360),
                cut=True,
            ),
        ]
    return out


P.part(
    "jog_rim",
    "Jog wheel, rim with finger pockets",
    "jog",
    dict(
        dia=t(202.6, "foot of the side wall", 0.3),
        top_dia=t(177.8, "outer edge of the light ring", 0.3),
        h=r(17.6, "edge under the light ring"),
    ),
    dims=dict(
        opening_dia=T["jog_outer"].dia,
        wheel_top=r(18.47, "flat top of ring and platter; read on three photos 18.2 to 18.9"),
        side_dia_at_the_top=t(182.0, "upper edge of the cone", 0.4),
        pocket_count=t(18, "counted on drawing and picture", 0),
        pocket_pitch_deg=t(20.0, "360 / 18", 0.1),
        first_pocket_deg=t(60.2, "middle of a pocket at the foot, clockwise from the rear, seen from above", 0.6),
        first_pocket_ledge_deg=t(64.75, "middle of the same pocket at its ledge", 0.6),
        pocket_width_at_foot=t(23.0, "53.75 to 66.75 degrees at r 101.3", 0.7),
        pocket_width_at_ledge=t(15.2, "60.0 to 69.5 degrees at r 91.2", 0.7),
        pocket_ledge_h=r(11.0, "z 96: the pocket floor starts here", 0.4),
        pocket_ledge_r=t(91.2, "inner end of a pocket", 0.3),
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped platter",
        scallops=18,
        scallop_len_mm=20.0,
        led_ring=dict(inner_dia=173.8, outer_dia=177.8, color="#1ab9fe"),
        display_dia=88.28,
        hub_dia=88.28,
        recess_dia=204.84,
        top_finish="grooved",
        top_color="#252526",
        rim_color="#202021",
        ring_count=20,
        hub_color="#0a0a0b",
        display_accent="#1ab9fe",
    ),
    profile=dict(
        kind="solids",
        rz=JR,
        base="top face of the deck plate",
        c="drw",
        src="REAR_D+TOP",
        tol=0.3,
        note="rz is the turned body before the pockets are cut",
        solids=[dict(rz=JR)] + pockets(),
    ),
    material="plastic",
    colour="#202021",
    finish="satin anthracite, crisp facets",
    detail=[
        "A straight cone: 202.6 mm wide at the plate, 182 mm at the top.",
        "18 pockets at 20 degrees. Each pocket drops from the top edge to a small ledge about 11 mm above the plate, then one flat facet runs out and down to the foot; the pocket leans: its foot lies 4.5 degrees anticlockwise of its ledge.",
        "The wheel stands in an opening of 204.8 mm, so a thin dark gap shows round it.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, note="touch sensitive top, no detents"),
    refs=[
        ("TOP", "plan with all pockets"),
        ("REAR_D", "side outline and pockets"),
        ("I05", "rim close up on a real unit"),
        ("TDECK", "whole wheel on a real unit"),
        ("B11", "wheel on a real unit, lights off"),
        ("HERO", "rim at an angle"),
    ],
    build=[
        "Revolve profile.rz.",
        "Cut the 18 leaning pockets of profile.solids (facet, then the upright wall above the ledge).",
        "Keep the facet edges sharp.",
        "Lay ring, platter and display lens in the top.",
    ],
    unknown=["how deep the wheel goes below the plate"],
)
P.part(
    "jog_light_ring",
    "Jog wheel, light ring",
    "light",
    dict(dia=t(177.8, "outer edge", 0.3), h=r(0.87, "h 17.6 to 18.47")),
    dims=dict(inner_dia=t(173.8, "inner edge", 0.3), chamfer=r(0.9, "outer edge, 45 degrees")),
    look=dict(type="light"),
    profile=dict(
        kind="revolve",
        rz=[[86.9, 0], [88.9, 0], [88.7, 0.05], [87.8, 0.87], [86.9, 0.87], [86.9, 0]],
        base="top of the rim",
        c="drw",
        src="REAR_D+TOP",
        tol=0.2,
    ),
    light=dict(
        colour="#1ab9fe",
        where="the whole ring; its colour can be set per deck, blue on most maker pictures and on the real units seen",
        count=1,
    ),
    material="translucent plastic",
    colour="#e8eef8 off, #1ab9fe lit",
    finish="satin",
    detail=[
        "2 mm wide band on the shoulder between rim and platter; half of it lies on the chamfer.",
        "White hot in the middle, deeper blue at both edges.",
    ],
    refs=[
        ("TOP", "two circles"),
        ("I04", "lit ring close up"),
        ("TDECK", "lit ring on a real unit"),
        ("B11", "ring off, real unit"),
        ("I05", "ring in green"),
    ],
    build=["Revolve the ring.", "Emissive, soft falloff to the edges."],
)
GRV = [n2(48.84 + 1.7595 * i) for i in range(20)]
P.part(
    "jog_platter",
    "Jog wheel, grooved platter",
    "platter",
    dict(dia=t(173.8, "inside the light ring", 0.3), h=est(1.0, "a disc let into the wheel; only its top is seen", 0.6)),
    dims=dict(
        groove_count=t(20, "circles between r 48.8 and 82.3", 0),
        groove_first_r=t(48.84, "smallest circle"),
        groove_last_r=t(82.27, "largest circle"),
        groove_pitch=t(1.76, "mean of 19 steps", 0.02),
        hole_dia=T["jog_disp"].dia,
        groove_depth=est(0.25, "fine record-like grooves, read by eye", 0.15),
    ),
    look=dict(type="platter", style="slipmat", platter_color="#252526", vinyl_dia=173.8),
    profile=dict(
        kind="revolve",
        rz=[[44.2, 0], [86.88, 0], [86.88, 1.0]]
        + [p_ for g_ in GRV[::-1] for p_ in ([n2(g_ + 0.28), 1.0], [g_, 0.75], [n2(g_ - 0.28), 1.0])]
        + [[44.2, 1.0], [44.2, 0]],
        base="floor in the rim",
        c="drw",
        src="TOP",
        tol=0.25,
    ),
    material="plastic",
    colour="#252526",
    finish="satin black, spun, 20 fine rings like a record",
    detail=["Flat disc, level with the light ring.", "Highlights fan out from the centre as on spun metal."],
    refs=[("TOP", "20 circles"), ("I04", "rings close up"), ("TDECK", "real unit"), ("B11", "real unit, lights off")],
    build=["Revolve profile.rz: a disc with a hole and 20 shallow V grooves.", "Anisotropic satin black."],
    unknown=["depth of the grooves"],
)
NEED = [k * 360 / 56 + 360 / 112 for k in range(56)]
P.part(
    "jog_lens",
    "Jog wheel, glass with black border",
    "lens",
    dict(dia=T["jog_disp"].dia, h=est(0.8, "thin glass, level with the platter", 0.5)),
    dims=dict(
        window_dia=ph(70.8, "FLAT", "thin circle: inner edge of the black border", 0.6),
        glass_above_the_display_mm=ph(
            4.6,
            "TA+TFRONT+TREAR",
            "the lit ring is seen this far below the glass (six readings, 4.4 to 5.2; the maker renders show 3.4)",
            0.4,
        ),
    ),
    look=dict(type="glass"),
    profile=dict(
        kind="solids",
        base="floor in the platter",
        c="photo",
        src="FLAT+TA",
        tol=0.4,
        solids=[dict(rz=[[35.4, 0], [44.1, 0], [44.1, 0.64], [44.0, 0.74], [35.4, 0.74], [35.4, 0]], colour="#070708")],
    ),
    material="clear glass or acrylic, black border printed on its back",
    colour="#070708",
    finish="mirror gloss",
    detail=[
        "One disc of 88.2 mm: a black border 8.7 mm wide and a clear window of 70.8 mm in the middle.",
        "The window is left open in profile.solids so that the display shows: lay a clear disc of 70.8 x 0.74 mm in it, gloss, ior 1.5.",
        "A thin bright line runs round its outer edge where the platter ends.",
    ],
    refs=[
        ("FLAT", "border and window"),
        ("DET2", "border, window and depth"),
        ("TA", "real unit, lit"),
        ("B11", "real unit, lights off"),
    ],
    build=[
        "Disc with mirror gloss, black border on its underside, clear middle.",
        "It lies level with the platter; the display lies in a hollow below it.",
    ],
    unknown=["whether the glass turns with the wheel"],
)
DSP = lambda r0, r1, a0, a1: arc(r0, r1, a0, a1)


def stem(k):
    """one of the four stem fields: a quarter ring with straight ends, 1.42 mm from the axes"""
    out = []
    e = 1.42
    for r_, d_ in ((12.4, 1), (9.3, -1)):
        a0, a1 = degrees(asin(e / r_)), 90 - degrees(asin(e / r_))
        out += [
            [n2(r_ * sin(radians(90 * k + a))), n2(-r_ * cos(radians(90 * k + a)))]
            for a in [a0 + (a1 - a0) * j / 12 for j in range(13)][::d_]
        ]
    return out


P.part(
    "jog_display",
    "Jog wheel, display",
    "display",
    dict(dia=ph(73.0, "FLAT", "fills the window; its own edge is hidden", 2), h=est(1.0, "only its face is seen", 0.5)),
    look=dict(type="jog_display"),
    dims=dict(
        needle_ring_r_inner=t(27.5, "marks"),
        needle_ring_r_outer=t(33.3, "marks"),
        needle_count=t(
            56,
            "counted on the drawing and on the straight-on render, 28 on each half; no mark stands exactly at the rear or at the front",
            0,
        ),
        needle_mark_deg=t(3.1, "width of a mark", 0.3),
        led_count=pub(60, "SPEC78", "60 RGB LEDs in each display", 0),
        progress_ring_r_inner=t(22.0, "20 dashes"),
        progress_ring_r_outer=t(23.4, "20 dashes"),
        progress_count=t(20, "counted", 0),
        progress_dash_deg=t(13.4, "length of a dash", 0.5),
        deck_ring_r_inner=t(17.0, "ring"),
        deck_ring_r_outer=t(18.3, "ring"),
        stem_field_r_inner=t(9.3, "four fields"),
        stem_field_r_outer=t(12.4, "four fields"),
        stem_field_gap=t(2.84, "between two fields, straight ends", 0.3),
        stem_word_h=t(2.0, "capitals in the fields", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="floor of the hollow in the rim",
        c="drw",
        src="TOP+M24",
        tol=0.3,
        solids=[dict(cyl=[73.0, 0.94], colour="#08090b")]
        + [dict(xy=arc(27.5, 33.3, a - 1.55, a + 1.55), h=0.06, at=[0, 0, 0.94], colour="#dff3fb", glow=0.9) for a in NEED]
        + [
            dict(xy=arc(22.0, 23.4, 18 * k - 6.7, 18 * k + 6.7), h=0.06, at=[0, 0, 0.94], colour="#dff3fb", glow=0.9)
            for k in range(20)
        ]
        + [dict(xy=circle(0, 0, 36.6, 64), holes=[circle(0, 0, 34.0, 64)], h=0.06, at=[0, 0, 0.94], colour="#1ab9fe", glow=1.0)]
        + [dict(xy=stem(k), h=0.06, at=[0, 0, 0.94], colour="#1ab9fe", glow=1.0) for k in range(4)],
    ),
    light=dict(
        colour="#1ab9fe",
        where="needle marks and dashes white, deck ring and four stem fields in the deck colour; words black in the fields; on some maker pictures the marks of the front half are orange",
        count=60,
    ),
    material="segment display with 60 lamps",
    colour="#08090b lit, #c9c8be off",
    finish="matt behind the glass",
    detail=[
        "From outside to inside: 56 needle marks, 20 progress dashes, the deck ring, four stem fields with the words VOCAL (rear left), MELODY (rear right), DRUMS (front right), BASS (front left).",
        "Lit, the ground is black; with the unit off it is pale grey like a pocket calculator and all marks stay faintly visible.",
        "Two or three marks (the needle) and the dashes already played are dark.",
        "It lies in a hollow: seen at an angle the front edge of the window cuts off the marks nearest to the player.",
    ],
    refs=[
        ("M24", "what each ring shows"),
        ("TOP", "all rings and words"),
        ("DET2", "lit display at an angle"),
        ("TA", "lit display on a real unit"),
        ("B11", "display off, real unit"),
    ],
    build=[
        "Matt black disc at the bottom of the hollow.",
        "Emissive marks at the places in profile.solids; the words are cut out of the four fields.",
    ],
    unknown=["whether the picture on it is an LCD or a mask with lamps behind it"],
)
# ---- knobs ---------------------------------------------------------------------------------------------------------------
KN = [[5.5, 0], [5.45, 0.79], [5.4, 4.64], [5.2, 16.54], [4.85, 17.5], [3.98, 18.03], [2.0, 18.3], [0, 18.38]]
KNREF = [("REAR_D", "side outline of the MIC and LEVEL knobs"), ("TOP", "plan: opening, flange, flutes and cap")]
WHITE_RIB = "White pointer: a raised rib 1.3 mm wide from half way on the cap over the edge and down the whole side."


def knob(id, name, colour, flange, refs, words, **kw):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=r(11.0, "foot of the body"),
            skirt_dia=T["mid_1_r1"].dia,
            top_dia=T["mid_1_r3"].dia,
            h=r(18.38, "top of the cap; read on four solved pictures 18.0 to 18.7"),
        ),
        look=dict(type="knob", style="rubber cap", cap_color=colour, body_color=colour, skirt_color=flange, hole_dia=15.1),
        dims=dict(
            opening_dia=t(15.1, "bevelled hole in the plate, mean of 24", 0.15),
            flange_dia=T["mid_1_r1"].dia,
            flange_h=ph(0.3, "HERO+TMIX", "almost level with the plate", 0.3),
            body_dia_top=T["mid_1_r2"].dia,
            cap_flat_dia=T["mid_1_r3"].dia,
            pointer_w=r(1.3, "rib on the top edge"),
            pointer_rises_above_cap=r(0.47, "h 18.85 against 18.38"),
            pointer_len=t(5.6, "from the edge toward the centre", 0.4),
            flute_count=t(12, "counted", 0),
            flute_pitch_deg=t(30, "a rib between two grooves is in line with the pointer", 1),
            flute_width_deg=ph(10.5, "TMIX+DET1", "narrow groove; the rib between two of them is 19.5 degrees wide", 1.5),
            flute_depth=r(0.35, "step in the side outline", 0.15),
        ),
        profile=dict(
            kind="solids",
            rz=KN,
            base="top face",
            c="drw",
            src="REAR_D",
            tol=0.2,
            note="rz is the turned body; the flutes are cut into it",
            solids=fluted(KN, 12, 1.1, 5.65, 0.3, 17.0, 0.018, 15)
            + [
                dict(rz=[[0, 0], [6.73, 0], [6.73, 0.2], [6.55, 0.3], [0, 0.3]], colour=flange),
                rib(1.3, [(-2.7, 18.15), (-4.0, 18.1), (-4.85, 17.5), (-5.15, 16.6), (-5.3, 4.6), (-5.38, 0.5)]),
            ],
        ),
        material="soft rubber skin over plastic",
        colour=colour,
        finish="matt; the cap is a shallow dome with a soft edge",
        detail=words + ["12 narrow grooves from the flange up to the edge radius.", WHITE_RIB],
        motion=dict(kind="rotate", axis="z", range_deg=t(300, "end dots 150 degrees to both sides", 3)),
        mount="push fit on a shaft (est)",
        refs=KNREF + refs,
        build=[
            "Revolve profile.rz.",
            "Cut the 12 grooves, add the thin flange and the pointer rib (profile.solids).",
            "The flange disc lies in the bevelled hole of the plate.",
        ],
        unknown=["shaft bore"],
        **kw,
    )


knob(
    "knob_level",
    "LEVEL knob, grey",
    "#4f4d4b",
    "#4f4d4b",
    [("TMIX", "four of them on a real unit"), ("B12", "two on the light plate, real unit"), ("BACK", "whole side at an angle")],
    ["Dark warm grey body with a flange of the same grey."],
    maker_part="PT11106800",
)
knob(
    "knob_black",
    "Black knob with black flange (LOW, HIGH, AMOUNT, ZONE, BOOTH)",
    "#252422",
    "#1f1f20",
    [("I06", "on the light plate, real unit"), ("B12", "four on the light plate, real unit"), ("BACK", "whole side at an angle")],
    ["Black body, black flange."],
    maker_part="TWPT11106688",
)
knob(
    "knob_eq",
    "EQ and headphone knob, white flange",
    "#252422",
    "#d6d6d6",
    [("TMIX", "EQ knobs on a real unit"), ("B07", "EQ knobs close up, real unit"), ("HERO", "white flanges at an angle")],
    ["Black body on a white flange: the flange shows as a white ring in the hole.", "Detent in the middle (review)."],
)
MN = [[7.0, 0], [6.5, 10.33], [6.2, 16.2], [5.8, 17.3], [5.1, 17.9], [2.6, 18.25], [0, 18.35]]
P.part(
    "knob_main",
    "MAIN LEVEL knob",
    "knob",
    dict(
        dia=r(14.0, "foot of the body"),
        skirt_dia=T["main_level_r1"].dia,
        top_dia=T["main_level_r3"].dia,
        h=r(18.35, "top of the cap"),
    ),
    look=dict(type="knob", style="rubber cap", cap_color="#252422", body_color="#252422", skirt_color="#1f1f20", hole_dia=17.9),
    dims=dict(
        opening_dia=T["main_level"].dia,
        flange_dia=T["main_level_r1"].dia,
        body_dia_top=T["main_level_r2"].dia,
        cap_flat_dia=T["main_level_r3"].dia,
        ring_line_h=r(10.33, "a line runs round the body"),
        pointer_w=r(1.3, "rib"),
        pointer_rises_above_cap=r(0.8, "h 19.15 against 18.35"),
        pointer_len=t(6.4, "from the edge toward the centre", 0.5),
        flute_count=t(12, "counted", 0),
    ),
    profile=dict(
        kind="solids",
        rz=MN,
        base="top face",
        c="drw",
        src="REAR_D",
        tol=0.25,
        note="rz is the turned body; the flutes are cut into it",
        solids=fluted(MN, 12, 1.3, 7.2, 0.3, 17.2, 0.047, 15)
        + [
            dict(
                rz=[[0, 0], [n2(T["main_level_r1"].dia / 2), 0], [n2(T["main_level_r1"].dia / 2), 0.3], [0, 0.3]],
                colour="#1f1f20",
            ),
            rib(1.3, [(-1.6, 18.5), (-4.6, 18.35), (-5.7, 17.6), (-6.1, 16.2), (-6.4, 10.3), (-6.9, 0.5)]),
        ],
    ),
    material="soft rubber skin over plastic",
    colour="#252422",
    finish="matt black, white pointer rib",
    detail=["Same style as the other knobs, 3 mm wider.", "12 grooves; the upper part is a little slimmer.", WHITE_RIB],
    motion=dict(kind="rotate", axis="z", range_deg=t(300, "end dots 150 degrees to both sides", 3)),
    refs=[
        ("REAR_D", "side outline"),
        ("TOP", "plan"),
        ("I06", "real unit"),
        ("B13", "real unit, lights off"),
        ("BACK", "at an angle"),
    ],
    build=["Revolve profile.rz, cut 12 grooves, add flange and pointer rib."],
    unknown=["shaft bore"],
)
SW = [[8.35, 0], [8.35, 0.6], [7.45, 0.6], [7.4, 17.3], [6.57, 19.2], [6.2, 19.34], [0, 19.34]]
_sw = fluted(SW, 12, 2.13, 7.62, 1.8, 19.6, 0.0, 15)
P.part(
    "knob_sweep",
    "SWEEP FX knob",
    "knob",
    dict(dia=T["ch_sweep"].dia, top_dia=T["ch_sweep_top"].dia, h=r(19.34, "flat top")),
    look=dict(type="knob", style="metal cap", cap_color="#8d8176", body_color="#4a4946", hole_dia=17.4),
    dims=dict(
        opening_dia=t(17.4, "dark ring round its foot", 0.5),
        body_dia=r(14.8, "side wall"),
        pointer_w=r(1.4, "rib"),
        pointer_rises_above_cap=r(0.56, "h 19.9 against 19.34"),
        pointer_len=t(5.4, "from the edge toward the centre", 0.5),
        flute_count=t(12, "counted", 0),
        flute_width_deg=ph(16, "TMIX+DET3", "round groove; the rib between two of them is 14 degrees wide", 2),
        flute_depth=r(0.9, "side wall r 6.4 to 7.9", 0.2),
        flute_starts_h=ph(1.8, "TMIX+DET3", "rounded lower end of a groove above the plate", 0.4),
    ),
    profile=dict(
        kind="solids",
        rz=SW,
        base="top face",
        c="drw",
        src="REAR_D",
        tol=0.25,
        note="rz is the turned body; the flutes are cut into it",
        solids=[
            _sw[0],
            dict(rz=[[6.2, 17.3], [7.42, 17.3], [6.6, 19.2], [6.2, 19.36], [6.2, 17.3]], colour="#b5b1ab", metal=True),
            dict(cyl=[12.4, 0.05], at=[0, 0, 19.32], colour="#8d8176", metal=True),
        ]
        + _sw[1:]
        + [rib(1.4, [(-2.0, 19.2), (-6.1, 19.2), (-6.9, 18.6), (-7.25, 17.2), (-7.3, 0.9)])],
    ),
    material="metal, or metal-coated plastic (est)",
    colour="#4a4946",
    finish="black chrome side, bright silver edge, spun warm silver top with fan highlights, white pointer",
    detail=[
        "Tallest pieces of the unit: the published height is measured to their pointer.",
        "12 deep round grooves, straight side, chamfer at the top, flat spun cap.",
        WHITE_RIB,
        "A thin arc is printed round it from 7 to 150 degrees on both sides, with an arrow at each lower end.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=t(300, "printed arc", 4)),
    refs=[
        ("REAR_D", "side outline"),
        ("TOP", "plan"),
        ("TMIX", "four of them on a real unit"),
        ("B07", "close up, real unit"),
        ("DET3", "close up at an angle"),
        ("BON", "text: silver knobs"),
    ],
    build=["Revolve profile.rz.", "Cut 12 grooves 0.9 mm deep.", "Silver edge, spun top, white pointer rib."],
    unknown=["shaft bore"],
)
LP = [[10.05, 0], [10.05, 0.5], [9.45, 0.5], [9.2, 17.0], [8.6, 18.2], [7.4, 18.65], [6.6, 18.42], [4.5, 18.22], [0, 18.15]]
P.part(
    "knob_loop",
    "AUTO LOOP encoder knob",
    "encoder",
    dict(
        dia=r(18.9, "foot of the body"),
        skirt_dia=r(20.1, "flange"),
        top_dia=T["loop_knob_top"].dia,
        h=r(18.65, "edge of the top"),
    ),
    look=dict(type="encoder", style="large lit_ring", cap_color="#242425", light="#2a87f7", ring_dia=27.27),
    dims=dict(
        opening_dia=T["loop_ring"].dia,
        flange_h=r(0.5, "step at the foot"),
        flute_count=t(12, "counted", 0),
        flute_depth=r(0.8, "side outline", 0.3),
        top_dish=est(0.5, "the middle of the top is sunk; depth read by eye", 0.3),
        top_dish_dia=ph(14.8, "TDECK", "smooth sunk top", 0.5),
    ),
    profile=dict(
        kind="solids",
        rz=LP,
        base="top face",
        c="drw",
        src="REAR_D",
        tol=0.25,
        note="rz is the turned body; the flutes are cut into it",
        solids=fluted(LP, 12, 2.6, 9.8, 0.5, 16.9, 0.012, 15),
    ),
    material="plastic",
    colour="#242425",
    finish="satin black sides, gloss dished top, no pointer",
    detail=["12 round grooves that end just below the top edge.", "It stands in a flat light ring 27.3 mm wide."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)),
    refs=[
        ("REAR_D", "side outline"),
        ("TOP", "plan"),
        ("TDECK", "real unit"),
        ("DET2", "close up at an angle"),
        ("HERO", "at an angle"),
    ],
    build=["Revolve profile.rz (dished top), cut 12 grooves."],
    unknown=["detents per turn"],
)
P.part(
    "loop_light_ring",
    "Light ring of the AUTO LOOP knob",
    "light",
    dict(dia=T["loop_ring"].dia, h=r(0.15, "just above the plate", 0.15)),
    dims=dict(inner_dia=t(20.6, "gap round the knob flange", 0.5)),
    profile=dict(
        kind="revolve",
        rz=[[10.3, 0], [13.6, 0], [13.6, 0.1], [13.5, 0.15], [10.3, 0.15], [10.3, 0]],
        base="top face",
        c="drw",
        src="TOP",
        tol=0.25,
    ),
    look=dict(type="light"),
    light=dict(colour="#2a87f7", where="whole ring, in the deck colour"),
    material="translucent plastic",
    colour="#2a87f7 lit, light grey off (est)",
    finish="satin",
    refs=[
        ("TOP", "ring"),
        ("TDECK", "lit ring on a real unit"),
        ("FLAT", "lit ring from above"),
        ("HERO", "lit ring at an angle"),
    ],
    build=["Flat ring, level with the plate, emissive."],
)
PR = [[6.7, 0], [6.7, 0.3], [6.4, 0.3], [6.25, 11.6], [5.9, 12.4], [4.9, 12.8], [4.2, 12.5], [2.5, 12.28], [0, 12.2]]
PSRC = "DET1+ANGLE+HERO+BACK+TFRONT+TA+TREAR"
P.part(
    "knob_param",
    "PARAMETER encoder knob",
    "encoder",
    dict(
        dia=ph(12.8, PSRC, "foot of the body", 0.3),
        skirt_dia=r(13.4, "flange"),
        top_dia=ph(9.8, "DET1+I06", "sunk top", 0.4),
        h=ph(12.8, PSRC, "edge of the top, height sweeps on seven solved pictures", 0.3),
    ),
    look=dict(type="encoder", style="rubber cap", cap_color="#252422", hole_dia=15.0),
    dims=dict(
        opening_dia=T["param2"].dia,
        flange_h=ph(0.3, "HERO", "step at the foot", 0.3),
        flute_count=ph(11, "DET1+I06", "counted", 0),
        top_dish=est(0.6, "smooth hollow top; depth read by eye", 0.3),
    ),
    profile=dict(
        kind="solids",
        rz=PR,
        base="top face",
        c="photo",
        src=PSRC,
        tol=0.3,
        note="rz is the turned body; the flutes are cut into it",
        solids=fluted(PR, 11, 1.5, 6.6, 0.3, 11.4, 0.013, 0),
    ),
    material="plastic",
    colour="#252422",
    finish="satin black sides, dished shiny top, no pointer",
    detail=[
        "Lower than the other knobs (12.8 against 18.4 mm) and without a pointer.",
        "11 round grooves, smooth hollow top.",
        "Push for on and off.",
        "The rear drawing of the manual shows another, taller knob here (18.75 mm, 11 mm wide); every picture, maker renders and real units alike, shows this one.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)),
    refs=[
        ("DET1", "close up at an angle"),
        ("I06", "from above, real unit"),
        ("B12", "on the left plate, real unit"),
        ("TOP", "plan"),
        ("BACK", "at an angle"),
    ],
    build=["Revolve profile.rz (dished top), cut 11 grooves."],
    unknown=["detents per turn"],
    maker_part="PT11106782",
)
BRZ = [
    [13.0, 0],
    [13.0, 4.85],
    [13.15, 5.05],
    [13.15, 16.25],
    [12.7, 16.25],
    [12.7, 16.75],
    [13.0, 16.75],
    [12.6, 17.8],
    [11.15, 18.65],
    [9.15, 17.75],
    [0, 17.75],
]
P.part(
    "knob_browse",
    "Browse encoder knob",
    "encoder",
    dict(dia=r(26.3, "knurled body"), top_dia=T["nav_top"].dia, h=r(18.65, "z 103.7")),
    look=dict(type="encoder", style="large lit_ring metal", cap_color="#2b2b2c", light="#f8f8f8", ring_dia=29.43, ribs=50),
    dims=dict(
        opening_dia=T["nav_ring"].dia,
        skirt_dia=r(26.0, "below the knurl"),
        knurl_h0=r(5.05, "z 90.1"),
        knurl_h1=r(16.25, "z 101.3"),
        knurl_count=r(50, "teeth counted round the body", 1),
        knurl_rows=ph(8, "TMIX+DET3", "rows of small square pyramids", 1),
        knurl_depth=est(0.55, "read by eye", 0.25),
        groove_h=r(0.5, "groove above the knurl"),
        edge_r=r(2.4, "edge of the cap", 0.5),
        top_dish=ph(0.9, "TMIX+DET3", "flat sunk disc with a leaning wall", 0.4),
        top_dish_dia=ph(18.3, "TMIX+DET3", "flat sunk disc", 0.5),
    ),
    profile=dict(
        kind="solids",
        rz=BRZ,
        base="top face",
        c="drw",
        src="REAR_D",
        tol=0.25,
        note="rz is the turned body without the knurl",
        solids=[
            dict(
                rz=[
                    [13.0, 0],
                    [13.0, 4.85],
                    [12.55, 5.05],
                    [12.55, 16.25],
                    [12.7, 16.25],
                    [12.7, 16.75],
                    [13.0, 16.75],
                    [12.6, 17.8],
                    [11.15, 18.65],
                    [9.15, 17.75],
                    [0, 17.75],
                ]
            ),
            dict(
                xy=star(26.3, 50, 0.6),
                h=11.2,
                at=[0, 0, 5.05],
                within=dict(
                    rz=[[0, 5.05], [12.55, 5.05]]
                    + [p_ for i in range(8) for p_ in ([13.15, n2(5.75 + 1.4 * i)], [12.55, n2(6.45 + 1.4 * i)])]
                    + [[0, 16.25]]
                ),
            ),
            dict(cyl=[18.2, 0.04], at=[0, 0, 17.74], colour="#3a3936", metal=True),
        ],
    ),
    material="plastic, or metal cap (est)",
    colour="#1f1f20",
    finish="small pyramids round the side, satin rim, spun flat top",
    detail=[
        "Stands inside the four navigation keys.",
        "The side is cut in small square pyramids: 8 rows, 50 round the body.",
        "It turns, can be pushed down and tilted to four sides.",
    ],
    motion=dict(
        kind="rotate, push and tilt",
        axis="z",
        range_deg=None,
        push_mm=est(0.6, "usual travel of a push encoder", 0.4),
        tilt_deg=est(4, "usual tilt of a 4-way encoder", 2),
    ),
    refs=[
        ("REAR_D", "side outline and knurl"),
        ("TOP", "plan"),
        ("TMIX", "real unit"),
        ("B07", "close up, real unit"),
        ("DET3", "close up at an angle"),
    ],
    build=[
        "Revolve profile.rz.",
        "Knurl between knurl_h0 and knurl_h1: a star of 50 teeth cut by a zigzag lathe outline.",
        "Groove above it, rounded cap edge, sunk spun disc.",
    ],
    unknown=["detents per turn"],
)
P.part(
    "browse_light_ring",
    "Light ring of the browse encoder",
    "light",
    dict(dia=T["nav_ring"].dia, h=ph(0.9, "ANGLE+HERO+TMIX", "inner edge above the plate", 0.8)),
    dims=dict(inner_dia=t(26.7, "gap round the knob", 0.4), dark_gap_dia=t(34.0, "dark gap round the ring, up to the keys", 1.0)),
    profile=dict(
        kind="revolve",
        rz=[[13.35, 0], [14.71, 0], [14.71, 0.3], [13.35, 0.9], [13.35, 0]],
        base="top face",
        c="photo",
        src="TOP+TMIX",
        tol=0.5,
    ),
    look=dict(type="light"),
    light=dict(colour="#f8f8f8", where="whole ring, white"),
    material="translucent plastic",
    colour="#f8f8f8 lit, light grey off",
    finish="satin",
    detail=["Its top leans outward."],
    refs=[
        ("TOP", "ring round the knob"),
        ("TMIX", "lit ring on a real unit"),
        ("B07", "ring off, real unit"),
        ("FLAT", "white ring from above"),
    ],
    build=["Sloping ring round the foot of the knob, emissive white."],
)
# ---- keys ----------------------------------------------------------------------------------------------------------------
KEY_OFF = "Lettering is light grey when the key is off; the colour comes from a light behind it."
BLUE, WHT, GREEN = "#2a87f7", "#a9c9e1", "#04985f"  # lit colours read on the 3000 px photos of a real unit
HSRC = "TMIX+TDECK+HERO+ANGLE+BACK"  # heights: sweeps over solved pictures


def key(id, name, opening, body, top, h, refs, corner=1.0, light=BLUE, dims=None, detail=(), build=(), **kw):
    """opening, body and top: (w, d) of the hole, of the key and of its flat top"""
    b = lambda q: n2(max(0.15, (float(body[0]) - float(top[0])) / 2)) if q else 0
    P.part(
        id,
        name,
        kw.pop("kind", "button"),
        dict(w=body[0], d=body[1], h=h, corner_r=est(round(corner - 0.3, 2), "a little less than the drawn opening", 0.3)),
        dims=dict(
            opening_w=opening[0],
            opening_d=opening[1],
            opening_corner_r=t(corner, "corner of the opening", 0.3),
            top_w=top[0],
            top_d=top[1],
            bevel_run=t(b(1), "half of what the flat top is smaller", 0.25),
            bevel_drop=est(0.5, "leaning edge round the top, read by eye", 0.2),
            **(dims or {}),
        ),
        profile=kw.pop("profile", None)
        or dict(
            kind="solids",
            inset=[[0, 0], [0, n2(float(h) - 0.5)], [n2(min(b(1), 0.9)), n2(h)]],
            base="top face",
            c="drw",
            src="TOP+" + HSRC,
            tol=0.3,
            solids=[
                dict(
                    inset=[[0, 0], [0, n2(float(h) - 0.5)], [n2(min(b(1), 0.9)), n2(h)]],
                    w=n2(body[0]),
                    d=n2(body[1]),
                    r=n2(corner - 0.3),
                )
            ],
        ),
        look=dict(
            type="button",
            style=kw.pop("style", "rubber"),
            cap_color="#252422",
            light=light,
            hole=dict(w=plain(opening[0]), d=plain(opening[1])),
            **kw.pop("look", {}),
        ),
        material=kw.pop("material", "plastic with a soft matt skin; lettering shines through"),
        colour=kw.pop("colour", "#252422"),
        finish=kw.pop("finish", "matt black, leaning edges, light grey lettering"),
        light=dict(colour=light, where="lettering only") if light else None,
        detail=list(detail) + ([KEY_OFF] if light else []),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual key travel", 0.3)),
        refs=refs,
        build=[
            "Rounded box whose edge leans in all round the top (profile.inset).",
            "Opening in the plate about 0.35 mm wider on each side: it shows as a black line.",
        ]
        + list(build),
        unknown=["travel"],
        **kw,
    )


two = lambda s, d=0.65: (T[s].w - d, T[s].h - d)
op = lambda s: (T[s].w, T[s].h)
hh = lambda v, tol=0.3, how="above the plate, height sweeps on solved pictures": ph(v, HSRC, how, tol)
key(
    "key_menu",
    "Menu key (SOURCE, BROWSE, MIXER, MENU)",
    op("source"),
    (r(28.85, "body in the rear outline"), T["source"].h - 0.65),
    op("source_top"),
    r(1.75, "z 86.8"),
    [("TOP", "plan"), ("REAR_D", "height and width"), ("TMIX", "real unit"), ("B07", "real unit, lights off")],
    light=WHT,
)
key(
    "key_stem",
    "Stem key (ACAPELLA, INSTRUMENTAL)",
    op("acapella"),
    (r(28.7, "body in the rear outline"), T["acapella"].h - 0.65),
    op("acapella_top"),
    hh(1.5),
    [("TOP", "plan"), ("TDECK", "real unit"), ("B11", "real unit, lights off"), ("REAR_D", "width; it shows them 1.75 high")],
    light=WHT,
)
key(
    "key_mode",
    "Pad mode key (HOT CUE, LOOP, ROLL, STEMS)",
    op("m_hotcue"),
    (t(22.0, "opening less 0.65", 0.3), t(9.33, "opening less 0.65", 0.3)),
    (ph(20.4, "TDECK+DET2", "flat top", 0.4), ph(7.7, "TDECK+DET2", "flat top", 0.4)),
    hh(2.0, 0.25),
    [("TOP", "plan"), ("I05", "real unit close up"), ("B10", "real unit, lights off"), ("I01", "real unit, pads")],
    light=WHT,
)
key(
    "key_select",
    "SELECT key of MAIN FX",
    op("fx1_select"),
    two("fx1_select"),
    (ph(17.0, "I07+DET1", "flat top", 0.4), T["fx1_select_top"].h),
    hh(1.0),
    [("TOP", "plan"), ("I07", "real unit"), ("B12", "real unit, lights off"), ("FLAT", "from above")],
    light=WHT,
)
key(
    "key_view",
    "VIEW key",
    op("view"),
    two("view"),
    op("view_top"),
    hh(1.4),
    [("TOP", "plan"), ("TMIX", "real unit"), ("B07", "real unit, lights off"), ("FLAT", "from above")],
    light=WHT,
)
key(
    "key_censor",
    "CENSOR key",
    op("censor"),
    two("censor"),
    op("censor_top"),
    hh(1.5, 0.4),
    [("TOP", "plan"), ("TDECK", "real unit"), ("B11", "real unit, lights off"), ("FLAT", "from above")],
)
key(
    "key_ch_cue",
    "Channel CUE key (numbers 1 to 4)",
    (t(18.0, "opening", 0.4), T["ch_cue"].h),
    (t(17.35, "opening less 0.65", 0.4), T["ch_cue"].h - 0.65),
    op("ch_cue_top"),
    hh(1.5),
    [("TOP", "plan"), ("TMIX", "real unit"), ("B06", "real unit, lights off"), ("FLAT", "from above")],
    detail=["Lit in the deck colour: blue on 1 and 2, green on 3 and 4 in the photos; bright when on, dim when off."],
)
SMALL = [("TOP", "plan"), ("REAR_D", "height and width"), ("FLAT", "from above")]
key(
    "key_small",
    "Small key, 12 mm, on a black plate",
    op("filter"),
    (r(11.6, "body in the rear outline"), T["filter"].h - 0.65),
    (t(11.0, "flat top", 0.4), T["filter_top"].h),
    hh(1.4, 0.2),
    SMALL + [("TMIX", "sweep FX and fader FX keys on a real unit"), ("B06", "fader FX keys, real unit, lights off")],
    detail=["Sweep FX, fader FX, key lock and pad parameter arrows.", "The openings are drawn 12.9 to 13.3 mm wide."],
)
key(
    "key_small_light",
    "Small key, 12 mm, on a light plate",
    op("fav_a"),
    (r(11.6, "body in the rear outline"), T["fav_a"].h - 0.65),
    op("fav_a_top"),
    hh(1.0, 0.25),
    SMALL + [("I08", "playlist keys on a real unit"), ("B12", "playlist and favorite keys, real unit, lights off")],
    detail=[
        "Playlist A B C and favorite A B. The same key as on the black plates, but it stands 0.4 mm lower on all solved pictures.",
        "The openings are drawn 12.3 to 13.2 mm wide.",
    ],
    same_as="key_small",
)
key(
    "key_well",
    "Small key in a frame (IN, OUT, SYNC, LEAD, BEATS)",
    (t(12.3, "opening in the frame", 0.3), t(8.7, "opening in the frame", 0.3)),
    two("in"),
    op("in_top"),
    hh(1.35, 0.2),
    [
        ("TOP", "plan"),
        ("TDECK", "real unit"),
        ("B12", "BEATS keys, real unit, lights off"),
        ("DET1", "BEATS keys close up"),
        ("FLAT", "pairs of keys in their frames"),
    ],
    detail=["Two of them stand in one long frame with round ends (key_frame)."],
    light=WHT,
)
key(
    "key_play",
    "CUE and PLAY/PAUSE key",
    op("cue"),
    (r(28.6, "body in the rear outline"), T["cue"].h - 0.65),
    (t(28.0, "flat top", 0.4), T["cue_top"].h),
    r(1.7, "z 86.75"),
    [
        ("TOP", "plan"),
        ("REAR_D", "height and width"),
        ("B08", "both keys close up, real unit, lights off"),
        ("B10", "both keys, real unit"),
        ("TDECK", "real unit"),
    ],
    corner=1.1,
    material="rubber keypad (a spare part shop lists the CUE rubber on its own)",
    finish="matt black rubber; frame and sign light up",
    maker_part="RU0710623001",
    dims=dict(frame_w=T["cue_print"].w, frame_d=T["cue_print"].h, frame_line=t(0.6, "printed frame", 0.15)),
    detail=[
        "A thin frame 24.7 x 19.6 mm and the word or symbol light up; the rest stays black.",
        "Same frame on both keys: white on CUE, blue on PLAY in the pictures.",
    ],
)
key(
    "key_shift",
    "SHIFT key",
    (T["shift"].w, t(7.3, "opening", 0.4)),
    (T["shift"].w - 0.65, t(6.65, "opening less 0.65", 0.4)),
    (
        ph(15.9, "TDECK+DET2", "flat top, just wider than the printed frame", 0.3),
        ph(5.7, "TDECK+DET2", "flat top, just deeper than the printed frame", 0.3),
    ),
    hh(1.5, 0.2),
    [("TOP", "plan"), ("TDECK", "real unit"), ("B10", "real unit, lights off"), ("FLAT", "frame and key from above")],
    corner=0.8,
    light=WHT,
    dims=dict(
        printed_frame_w=ph(20.7, "TDECK+HR", "outer edge of the light frame on the plate", 0.3),
        printed_frame_d=ph(10.55, "TDECK+HR", "outer edge of the light frame on the plate", 0.3),
    ),
    detail=[
        "A light grey frame 1.3 mm wide is printed on the plate round it.",
        "A second line, 0.5 mm wide, runs round the word on the key itself: 15.6 x 5.3 mm outside.",
    ],
)
KFR = 34.1, 12.5
P.part(
    "key_frame",
    "Frame round a pair of small keys",
    "panel",
    dict(
        w=ph(34.1, "TDECK+DET1+HR", "outside", 0.4),
        d=ph(12.5, "TDECK+DET1+HR", "outside", 0.4),
        h=est(1.5, "its top is .4 above the plate; how deep it goes is not seen", 0.5),
        corner_r=t(3.9, "round ends", 0.5),
    ),
    dims=dict(
        opening_w=t(35.3, "opening in the plate", 0.5),
        opening_d=t(13.7, "opening in the plate", 0.5),
        opening_corner_r=t(4.4, "corner of the opening", 0.5),
        top_above_plate=ph(0.4, "TDECK+DET1", "top of the frame", 0.3),
        key_opening_w=t(12.3, "two openings", 0.3),
        key_opening_d=t(8.7, "two openings", 0.3),
        key_pitch=t(17.6, "middle of both keys", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="1.1 mm below the top face",
        c="photo",
        src="TOP+TDECK+DET1",
        tol=0.4,
        solids=[dict(inset=[[0, 0], [0, 0.9], [0.25, 1.3], [0.7, 1.5]], w=34.1, d=12.5, r=3.9)]
        + [dict(box=[12.8, 9.2, 4], r=0.9, at=[s_ * 8.8, 0, -1], cut=True) for s_ in (-1, 1)]
        + [dict(cyl=[9.0, 7.0], at=[0, -3.5, 5.55], axis=[0, 1, 0], cut=True)],
    ),
    look=dict(type="recess"),
    material="plastic",
    colour="#1a1a1a",
    finish="satin black, round edges",
    detail=[
        "Long frame with round ends that holds two small keys: IN and OUT, SYNC and LEAD, BEATS left and right.",
        "The bar between the two keys is hollowed a little.",
        "A dark gap of 0.6 mm runs round it in the plate.",
    ],
    refs=[
        ("TOP", "plan"),
        ("TDECK", "IN/OUT and SYNC/LEAD on a real unit"),
        ("DET1", "BEATS frame close up"),
        ("B12", "BEATS frame, real unit, lights off"),
    ],
    build=["Rounded frame with two key openings (profile.solids)."],
    unknown=["depth"],
)
P.part(
    "nav_base",
    "Base of the navigation keys",
    "panel",
    dict(
        w=t(51.2, "just inside its opening", 0.4),
        d=t(42.65, "just inside its opening", 0.4),
        h=est(1.9, "its top is .95 above the top face; how deep it goes is not seen", 0.5),
        corner_r=t(1.9, "corner", 0.4),
    ),
    dims=dict(
        opening_w=T["nav_frame"].w,
        opening_d=T["nav_frame"].h,
        opening_corner_r=t(2.0, "corner of the opening", 0.4),
        top_above_plate=r(0.95, "floor between the keys", 0.3),
        encoder_hole_dia=t(34.0, "dark gap round the light ring", 1.0),
    ),
    profile=dict(
        kind="solids",
        base=".95 mm below the top face",
        c="drw",
        src="TOP+REAR_D",
        tol=0.4,
        solids=[dict(xy=rrect(0, 0, 51.2, 42.65, 1.9), holes=[circle(0.17, 0.06, 30.2, 64)], h=1.9)],
    ),
    look=dict(type="recess"),
    material="plastic",
    colour="#141414",
    finish="satin black",
    detail=["Flat black floor between the four navigation keys; the encoder and its light ring stand in its round hole."],
    refs=[("TOP", "plan"), ("REAR_D", "height between the keys"), ("TMIX", "real unit"), ("DET3", "close up at an angle")],
    build=["Rounded plate with a round hole."],
    unknown=["depth"],
)


def nav_plan(m):
    """rounded box 22.3 x 18 without the disc of 17.5 mm radius round the encoder; the encoder lies 13.9 mm to the inner side and 11.2 mm to the front of the middle of the key"""
    ex, ey, rr_ = 13.9, 11.24, 17.5
    a0, a1 = 4.03, None
    L = [[-11.15 + 0.8 * (1 - cos(radians(9 * k))), -9 + 0.8 * (1 - sin(radians(9 * k)))] for k in range(0, 11, 2)] + [
        [11.15, -9.0]
    ]
    y_ = ey - (rr_**2 - (ex - 11.15) ** 2) ** 0.5
    x_ = ex - (rr_**2 - (ey - 9.0) ** 2) ** 0.5
    b0, b1 = atan2(y_ - ey, 11.15 - ex), atan2(9.0 - ey, x_ - ex)
    b1 = b1 if b1 < b0 else b1 - 2 * pi
    L += [[ex + rr_ * cos(b0 + (b1 - b0) * k / 14), ey + rr_ * sin(b0 + (b1 - b0) * k / 14)] for k in range(15)] + [
        [-11.15 + 0.8 * (1 - cos(radians(9 * k))), 9 - 0.8 * (1 - sin(radians(9 * k)))] for k in range(10, -1, -2)
    ]
    return [[n2(m * a), n2(b)] for a, b in L]


for s, n, m in (
    ("a", "Navigation key (BACK and LOAD right)", 1),
    ("b", "Navigation key, mirrored (LOAD/PREP and LOAD left)", -1),
):
    P.part(
        f"key_nav_{s}",
        n,
        "button",
        dict(w=t(22.3, "x 356.0 to 378.3", 0.4), d=t(18.0, "y 140.5 to 158.5", 0.4), h=r(2.35, "z 87.4")),
        dims=dict(
            arc_cut_r=t(17.5, "cut round the encoder, centre of the encoder", 0.5),
            encoder_dx=t(13.9 * m, "middle of the encoder from the middle of the key", 0.3),
            encoder_dy=t(11.24, "the same toward the player", 0.3),
            key_gap=t(5.4, "between the left and the right pair", 0.5),
            edge_round=ph(0.6, "TMIX+DET3", "rounded upper edge", 0.3),
        ),
        profile=dict(
            kind="solids",
            xy=nav_plan(m),
            base="top face",
            c="drw",
            src="TOP",
            tol=0.4,
            solids=[dict(xy=nav_plan(m), h=2.35, round=0.5)],
        ),
        look=dict(type="button", style="rubber", cap_color="#252422", light=BLUE),
        material="plastic with a soft matt skin",
        colour="#252422",
        finish="matt black",
        light=dict(colour=BLUE, where="arrow and word on the two LOAD keys; the words BACK and LOAD PREP are light grey"),
        detail=[
            "A quarter of a rounded square: the corner toward the encoder is cut out by an arc round it.",
            "Four of them, two of each hand, stand on one black base of 51.5 x 43 mm round the encoder.",
        ],
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual key travel", 0.3)),
        refs=[
            ("TOP", "plan"),
            ("REAR_D", "height"),
            ("TMIX", "real unit"),
            ("B07", "real unit, lights off"),
            ("FLAT", "words and arrows"),
        ],
        same_as="key_nav_a" if m < 0 else None,
        build=[
            "Pull profile.xy up by h; it already has the arc round the encoder.",
            "Round the upper edge.",
            "Mirror it for the other hand.",
        ],
        unknown=["travel"],
    )
RK = [[5.87, 0], [5.87, 0.85], [5.6, 1.15], [3.5, 1.3], [0, 1.35]]


def rkey(id, name, dia, opening, h, prof, refs, detail, light, dims=None, extra=(), **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(opening_dia=opening, **(dims or {})),
        look=dict(type="button", style="round_icon rubber", cap_color="#252422", light=light, hole_dia=plain(opening)),
        profile=dict(
            kind="revolve",
            rz=prof,
            base="top face",
            c="drw",
            src="TOP+REAR_D+" + HSRC,
            tol=0.25,
            solids=[dict(rz=prof)] + list(extra),
        ),
        material="plastic with a soft matt skin",
        colour="#252422",
        finish="matt black",
        light=dict(colour=light, where=kw.pop("where", "lettering or symbol")),
        detail=detail,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual key travel", 0.3)),
        refs=refs,
        build=["Low disc with a soft edge.", "Round opening: it shows as a black ring."],
        unknown=["travel"],
        **kw,
    )


rkey(
    "key_round",
    "Round key, 12 mm (SLIP, VINYL, DECK, TRACK SKIP, BEAT JUMP)",
    T["slip_r1"].dia,
    t(13.0, "mean of ten", 0.15),
    hh(1.35, 0.25, "middle of the top; the rear drawing shows 1.45 to 1.55"),
    RK,
    [
        ("TOP", "plan"),
        ("REAR_D", "side outline"),
        ("I07", "VINYL key on a real unit"),
        ("TDECK", "real unit"),
        ("B11", "real unit, lights off"),
    ],
    ["Slightly domed top."],
    WHT,
)
rkey(
    "key_ring",
    "Round key with a light ring, 8 mm (MIC ON, TALK OVER, MIC FX ON, ANTI-FEEDBACK, EQUALIZER, ZONE CUE)",
    T["talkover_r1"].dia,
    t(8.95, "mean of seven", 0.2),
    hh(1.15, 0.2),
    [[4.04, 0], [4.04, 0.85], [3.75, 1.15], [0, 1.15]],
    [
        ("TOP", "plan"),
        ("REAR_D", "side outline"),
        ("I06", "real unit"),
        ("B12", "real unit, lights off"),
        ("FLAT", "light rings from above"),
    ],
    ["A thin light ring lies on the top.", "Light grey ring when off, white or blue when on."],
    "#e6eef5",
    dims=dict(light_ring_dia=t(6.5, "outer edge", 0.3), light_ring_w=ph(0.7, "FLAT", "ring width", 0.15)),
    extra=[dict(xy=circle(0, 0, 6.5), holes=[circle(0, 0, 5.1)], h=0.04, at=[0, 0, 1.13], colour="#e6eef5", glow=0.6)],
    where="thin ring on the top",
)
rkey(
    "key_bend",
    "PITCH BEND key",
    T["bend_minus_r1"].dia,
    T["bend_minus"].dia,
    r(1.2, "top"),
    [[3.68, 0], [3.68, 0.9], [3.4, 1.2], [0, 1.2]],
    [("TOP", "plan"), ("REAR_D", "side outline"), ("TDECK", "real unit"), ("TB", "real unit"), ("FLAT", "from above")],
    ["Minus and plus sign, light grey."],
    WHT,
)
Lc = [[0.6, 12.3], [15.1, 12.3], [15.1, 0.6], [12.65, 0.6], [12.65, 9.6], [0.6, 9.6]]
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=T["pad1"].w, d=T["pad1"].h, h=r(2.7, "front row above the plate; read on four solved pictures 2.5 to 2.9")),
    dims=dict(
        corner_r=t(1.2, "corner", 0.3),
        top_w=ph(33.3, "TDECK+HR", "flat top", 0.4),
        top_d=ph(27.2, "TDECK+HR", "flat top", 0.4),
        light_outer_w=ph(30.2, "HR+TDECK", "lit frame, outer edge", 0.3),
        light_outer_d=ph(24.6, "HR+TDECK", "lit frame, outer edge", 0.3),
        light_inner_w=ph(25.3, "HR+TDECK", "lit frame, inner edge", 0.3),
        light_inner_d=ph(19.2, "HR+TDECK", "lit frame, inner edge", 0.3),
        light_gap=ph(1.2, "HR+TDECK", "gap in the middle of each side", 0.3),
        pitch_x=t(36.8, "mean of three", 0.2),
        pitch_y=t(30.66, "two rows", 0.2),
    ),
    profile=dict(
        kind="solids",
        inset=[[0, 0], [0, 2.1], [0.15, 2.45], [0.41, 2.7]],
        base="top face",
        c="photo",
        src="TOP+HR+TDECK",
        tol=0.3,
        solids=[dict(inset=[[0, 0], [0, 2.1], [0.15, 2.45], [0.41, 2.7]], w=34.12, d=27.98, r=1.2)]
        + [
            dict(xy=[[a * sx, b * sy] for a, b in Lc], h=0.05, at=[0, 0, 2.63], colour="#e4e4e2", glow=0.7)
            for sx in (-1, 1)
            for sy in (-1, 1)
        ],
    ),
    look=dict(type="performance_pad", style="framed pad_rgb", photo_color="#d8ba4d", cap_color="#252422"),
    material="soft rubber, frame in translucent plastic or thin rubber",
    colour="#252422",
    finish="matt; velocity sensitive",
    light=dict(
        colour="#d8ba4d",
        where="flat frame on the top of the pad, split in four L-shaped corners; light grey-white when off",
        count=4,
    ),
    detail=[
        "4 x 2 pads per deck in one dark frame with a thin raised web between them (pad_frame).",
        "The light frame is split: a gap in the middle of each side leaves four L-shaped corners.",
        "The rubber in the middle stays black.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "firm drum pad", 0.4)),
    refs=[
        ("TOP", "plan"),
        ("FRONT_D", "height"),
        ("I01", "real unit close up"),
        ("B10", "real unit, lights off"),
        ("TDECK", "real unit"),
    ],
    build=[
        "Rounded box with a soft edge (profile.inset).",
        "Four L-shaped emissive strips on the top.",
        "Black rubber in the middle.",
    ],
    unknown=["travel"],
)
P.part(
    "pad_frame",
    "Frame of the eight pads",
    "panel",
    dict(
        w=t(146.2, "just inside its opening", 0.4),
        d=t(60.5, "just inside its opening", 0.4),
        h=est(2.8, "the web is 1.6 above the plate; how deep it goes is not seen", 0.6),
        corner_r=t(1.8, "corner", 0.4),
    ),
    dims=dict(
        opening_w=T["pad_well"].w,
        opening_d=T["pad_well"].h,
        opening_corner_r=t(1.9, "corner of the opening", 0.4),
        web_top_above_plate=f(1.6, "web between two pads", 0.3),
        pad_opening_w=t(34.8, "one pad", 0.5),
        pad_opening_d=t(28.7, "one pad", 0.5),
        web_w=t(2.0, "between two pads", 0.4),
    ),
    profile=dict(
        kind="plan",
        xy=rrect(0, 0, 146.2, 60.5, 1.8),
        holes=[rrect(a, b, 34.8, 28.7, 1.4) for a in (-55.27, -18.47, 18.27, 55.11) for b in (-15.45, 15.21)],
        base="1.2 mm below the top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.4,
    ),
    look=dict(type="recess"),
    material="plastic",
    colour="#191918",
    finish="satin black",
    detail=["One dark frame with eight openings; its webs stand 1.6 mm above the plate, the pads 2.7."],
    refs=[
        ("TOP", "plan"),
        ("FRONT_D", "height of the webs"),
        ("I01", "real unit close up"),
        ("B10", "real unit, lights off"),
        ("TDECK", "real unit"),
    ],
    build=["Rounded plate with eight openings (profile.xy, profile.holes).", "Round the upper edges of the webs a little."],
    unknown=["depth"],
)
# ---- faders --------------------------------------------------------------------------------------------------------------
FSRC = "TMIX+B06+HERO+BACK"
FW, FN = [[-9.85, 1.1], [-9.6, 7.0], [-9.28, 15.6], [-8.9, 16.0], [8.9, 16.0], [9.28, 15.6], [9.6, 7.0], [9.85, 1.1]], [
    [-4.325, 1.1],
    [-2.75, 15.7],
    [-2.45, 16.0],
    [2.45, 16.0],
    [2.75, 15.7],
    [4.325, 1.1],
]
P.part(
    "fader_cap",
    "Channel fader cap (the crossfader has the same)",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(19.7, FSRC, "foot", 0.4),
            d=ph(8.65, FSRC, "foot", 0.3),
            h=ph(16.0, FSRC, "top above the plate, height sweeps on four pictures", 0.5),
            color="#2a2927",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        line_w=ph(1.45, FSRC, "white line", 0.15),
        top_w=ph(18.55, FSRC, "flat top", 0.4),
        top_d=ph(5.4, FSRC, "flat top", 0.4),
        foot_above_plate=ph(1.1, FSRC, "gap between cap and plate", 0.4),
        line_ends_h=ph(1.0, FSRC, "the line runs down both ends to this height above the foot", 0.6),
    ),
    profile=dict(
        kind="solids",
        wide=FW,
        narrow=FN,
        base="top face",
        c="photo",
        src=FSRC,
        tol=0.4,
        solids=[
            dict(pts=FW, d=9, within=dict(pts=FN, d=60, turn=90)),
            dict(
                pts=[
                    [-9.86, 2.1],
                    [-9.64, 7.0],
                    [-9.32, 15.62],
                    [-8.92, 16.04],
                    [8.92, 16.04],
                    [9.32, 15.62],
                    [9.64, 7.0],
                    [9.86, 2.1],
                ],
                d=1.45,
                colour="#f0f0ee",
            ),
        ],
    ),
    material="plastic",
    colour="#2a2927",
    finish="satin black, white line over the top and down both ends",
    detail=[
        "Upright slab: wide from left to right, all four sides lean in toward the flat top, plain flanks.",
        "It stands about 1 mm above the plate; below it the metal lever glints.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=pub(45, "SPEC78", "45 mm faders")),
    refs=[
        ("FLAT", "from above"),
        ("B06", "faders and crossfader close up, real unit"),
        ("TMIX", "real unit"),
        ("BACK", "at an angle"),
        ("HERO", "at an angle"),
    ],
    build=[
        "The body that both outlines share (profile.wide from the front, profile.narrow from the side).",
        "White line over the crest.",
        "Small edge radius all round.",
    ],
    unknown=["how the lever is held in the cap"],
)
PN_ = [
    [-9.95, 1.0],
    [-9.95, 1.5],
    [-8.6, 1.6],
    [-7.5, 2.0],
    [-6.0, 3.2],
    [-4.75, 4.8],
    [-3.95, 6.8],
    [-3.55, 9.0],
    [-3.1, 12.2],
    [-2.7, 12.6],
]
PN = PN_ + [[-a, b] for a, b in reversed(PN_)]
PWD = [[-8.95, 1.0], [-8.4, 12.6], [8.4, 12.6], [8.95, 1.0]]
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(17.9, "TDECK+HERO", "foot", 0.4),
            d=ph(19.9, "TDECK+HERO", "foot", 0.4),
            h=ph(12.6, "TDECK+HERO+BACK", "ridge above the plate", 0.3),
            color="#252422",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        line_w=ph(1.46, "TDECK", "white line", 0.15),
        top_w=ph(16.8, "TDECK+HERO", "ridge, the ends lean in", 0.4),
        foot_above_plate=ph(1.0, "TDECK", "gap between cap and rim", 0.4),
    ),
    profile=dict(
        kind="solids",
        wide=PWD,
        narrow=PN,
        base="top face",
        c="photo",
        src="TDECK+HERO",
        tol=0.4,
        note="narrow is the side outline read on the 3000 px photo: a ridge in the middle and a scoop on both sides",
        solids=[
            dict(pts=PWD, d=22, within=dict(pts=PN, d=60, turn=90)),
            dict(pts=[[-8.97, 1.0], [-8.43, 12.64], [8.43, 12.64], [8.97, 1.0]], d=1.46, colour="#f0f0ee"),
        ],
    ),
    material="plastic",
    colour="#252422",
    finish="satin black, white line on the ridge and down both ends",
    detail=["Saddle: a ridge across the middle, both sides scooped for the finger down to a thin flat foot."],
    motion=dict(kind="slide", axis="y", travel_mm=t(99.65, "printed scale", 0.3)),
    refs=[("FLAT", "from above"), ("TDECK", "real unit, close up"), ("BACK", "at an angle"), ("HERO", "at an angle")],
    build=["The body that both outlines share (profile.wide, profile.narrow).", "White line on the ridge."],
    unknown=["how the lever is held in the cap"],
)
P.part(
    "pitch_trough",
    "Pitch fader trough",
    "fader_slot",
    dict(
        w=T["pitch_frame"].w,
        d=T["pitch_frame"].h,
        h=est(2.9, "its rim is about level with the plate; 1 mm of floor under the scale (est)", 0.8),
        corner_r=t(2.2, "corner", 0.4),
    ),
    dims=dict(
        opening_w=T["pitch_frame"].w,
        opening_d=T["pitch_frame"].h,
        opening_corner_r=t(2.2, "corner", 0.4),
        floor_w=T["pitch_in"].w,
        floor_d=T["pitch_in"].h,
        floor_depth=ph(1.9, "TDECK+HERO", "floor with the scale below the plate", 0.3),
        rim_w=t(2.3, "rim", 0.3),
        slot_w=T["pitch_slot"].w,
        slot_d=T["pitch_slot"].h,
    ),
    profile=dict(
        kind="solids",
        base="2.9 mm below the top face",
        c="photo",
        src="TOP+TDECK",
        tol=0.4,
        solids=[
            dict(inset=[[0, 0], [0, 2.7], [0.2, 2.9]], w=25.05, d=128.43, r=2.2),
            dict(inset=[[2.3, 1.0], [1.8, 2.9], [1.8, 5]], w=25.11, d=128.49, r=2.2, cut=True),
            dict(box=[2.75, 109.81, 9], r=0.3, at=[0, 0, -2], cut=True),
        ],
    ),
    look=dict(type="recess"),
    material="plastic",
    colour="#1b1b1a",
    finish="matt black with light grey scale",
    detail=["Long sunk field with a rim 2.3 mm wide.", "The scale of 23 lines and the slot lie on its floor."],
    refs=[("TOP", "plan"), ("TDECK", "real unit, close up"), ("FLAT", "from above"), ("DET2", "at an angle")],
    build=["Rounded frame, sunk floor, slot in the middle (profile.solids)."],
    unknown=["depth below the floor"],
)
P.part(
    "stem_fader",
    "Lever of a channel fader and of the crossfader",
    "other",
    dict(
        w=t(1.3, "thickness, seen from above", 0.2), d=r(4.0, "length along the slot", 0.3), h=r(9.25, "z 94.3, inside the cap")
    ),
    look=dict(type="stem"),
    material="steel or plastic (est)",
    colour="#8f9092",
    finish="plain",
    detail=["Flat lever that stands in the slot; the cap is pushed on it. Between plate and cap a little of it can be seen."],
    refs=[("REAR_D", "height, drawn without caps"), ("TOP", "in the slot, drawn without caps")],
    build=["Thin upright bar."],
    unknown=["colour: hidden by the caps on every picture"],
)
P.part(
    "stem_pitch",
    "Lever of a pitch fader",
    "other",
    dict(w=r(1.25, "thickness", 0.15), d=t(10.0, "length along the slot", 0.4), h=r(7.1, "z 92.15, inside the cap")),
    look=dict(type="stem"),
    material="steel or plastic (est)",
    colour="#8f9092",
    finish="plain",
    detail=["Flat lever that stands in the slot; the cap is pushed on it."],
    refs=[("REAR_D", "height, drawn without caps"), ("TOP", "in the slot, drawn without caps")],
    build=["Thin upright bar."],
    unknown=["colour: hidden by the caps on every picture"],
)
# ---- MAIN FX lever, covers, lights ---------------------------------------------------------------------------------------
PD = [
    [-12.06, 0],
    [-11.36, 12.78],
    [-10.4, 15.4],
    [-7.69, 16.89],
    [0, 17.65],
    [7.62, 16.89],
    [10.3, 15.4],
    [11.21, 12.78],
    [11.91, 0],
]
PS = [[-3.9, 0], [-2.95, 15.6], [-2.4, 17.0], [-1.3, 17.65], [1.3, 17.65], [2.4, 17.0], [2.95, 15.6], [3.9, 0]]
P.part(
    "fx_lever",
    "MAIN FX lever",
    "lever",
    dict(w=r(24.0, "foot"), d=ph(7.8, "I07+TA+HERO", "foot", 0.5), h=r(17.65, "top of the crest")),
    dims=dict(
        top_corner_r=r(4.0, "upper corners", 0.5),
        crest_d=ph(5.8, "I07+TA+HERO", "just below the crest", 0.5),
        light_line_w=ph(1.5, "I07+HR", "lit line on the crest", 0.2),
        light_ends_h=ph(8.5, "I07+DET1", "the line runs down both ends to this height", 1.0),
        swing_deg=est(20, "to each side; no picture shows it out of the middle", 8),
    ),
    look=dict(type="paddle_lever", light="#4fa0f5", cap=dict(color="#1c1c1b")),
    profile=dict(
        kind="solids",
        wide=PD,
        narrow=PS,
        base="top face of the plate",
        c="drw",
        src="REAR_D+I07",
        tol=0.3,
        solids=[
            dict(pts=PD, d=9, within=dict(pts=PS, d=60, turn=90)),
            dict(
                path=[
                    [-11.28, 0, 8.5],
                    [-11.0, 0, 12.6],
                    [-10.05, 0, 15.0],
                    [-7.55, 0, 16.42],
                    [-3.8, 0, 16.95],
                    [0, 0, 17.15],
                    [3.8, 0, 16.95],
                    [7.5, 0, 16.42],
                    [9.95, 0, 15.0],
                    [10.85, 0, 12.6],
                    [11.15, 0, 8.5],
                ],
                dia=1.5,
                colour="#4fa0f5",
                glow=1.0,
            ),
        ],
    ),
    material="plastic",
    colour="#1c1c1b",
    finish="satin black, lit line along the crest",
    light=dict(colour="#4fa0f5", where="one line over the crest and down both ends"),
    detail=[
        "Flat upright paddle, wider at the foot, with rounded upper corners and round long edges.",
        "Three positions: middle; away from the player it stays (LOCK); toward the player it springs back (FX ON).",
    ],
    motion=dict(kind="tilt", axis="x", positions=3, pivot_below_the_plate_mm=est(17, "axis of the curved floor in its well", 3)),
    refs=[
        ("REAR_D", "outline seen from behind"),
        ("I07", "real unit close up"),
        ("B12", "real unit, lights off"),
        ("DET1", "close up at an angle"),
        ("CROSS", "text: lever locks away from the player, springs back the other way"),
    ],
    build=[
        "The body that both outlines share (profile.wide from the front, profile.narrow from the side), long edges rounded.",
        "Emissive line along the crest.",
        "It turns about an axis 17 mm below the plate.",
    ],
    unknown=["swing angle", "pivot height"],
)
P.part(
    "fx_well",
    "Well of the MAIN FX lever",
    "panel",
    dict(
        w=T["fx1_frame"].w,
        d=T["fx1_frame"].h,
        h=est(22.0, "its rim is level with the plate; only the upper 6 mm are seen", 8),
        corner_r=t(5.0, "corner", 0.5),
    ),
    dims=dict(
        opening_w=T["fx1_frame"].w,
        opening_d=T["fx1_frame"].h,
        opening_corner_r=t(5.0, "corner", 0.5),
        inner_w=T["fx1_well"].w,
        inner_d=T["fx1_well"].h,
        floor_depth_at_the_lever=ph(2.2, "I07+DET1", "top of the curved floor below the plate", 0.8),
        floor_depth_at_the_front=ph(4.0, "I07+DET1", "where the small light sits", 0.8),
        drum_r=ph(15, "I07+DET1", "curved floor, axis from left to right", 3),
    ),
    profile=dict(
        kind="solids",
        base="22 mm below the top face",
        c="photo",
        src="TOP+I07",
        tol=1.0,
        solids=[
            dict(inset=[[0, 0], [0, 21.6], [0.4, 22.0]], w=31.95, d=33.27, r=5.0),
            dict(inset=[[0, 0.8], [0, 21.3], [-0.7, 22.0], [-0.7, 30]], w=27.78, d=29.52, r=3.0, cut=True),
            dict(
                cyl=[30.0, 27.6],
                at=[-13.8, 0.1, 4.8],
                axis=[1, 0, 0],
                within=dict(box=[27.7, 29.4, 40], r=2.9, at=[0, 0, 0.8]),
                colour="#6d6d6f",
            ),
        ],
    ),
    look=dict(type="recess"),
    material="plastic",
    colour="#141413",
    finish="gloss black walls, satin dark rim; curved floor dark silver with a fine sparkle",
    detail=[
        "Rounded frame 2 to 3 mm wide, level with the plate.",
        "The floor is part of a drum (axis from left to right) that turns with the lever, so the well never opens (est).",
        "A small round light sits in the floor in front of the lever.",
    ],
    refs=[
        ("TOP", "frame and inner edge"),
        ("I07", "real unit close up"),
        ("DET1", "close up at an angle"),
        ("B12", "real unit, lights off"),
    ],
    build=["Rounded frame with a deep well.", "Drum of 15 mm radius as the floor."],
    unknown=["depth", "whether the drum is one piece with the lever"],
)
P.part(
    "led_fx",
    "Small light in front of the MAIN FX lever",
    "led",
    dict(dia=ph(1.8, "I07+DET1", "dome", 0.3), h=est(0.7, "half a ball", 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[0.9, 0], [0.88, 0.25], [0.65, 0.55], [0, 0.7]],
        base="curved floor of the well",
        c="photo",
        src="I07",
        tol=0.3,
    ),
    look=dict(type="led", color="#7fb2ff"),
    light=dict(colour="#4fa0f5", where="whole dome (est: blue when the effect is on)"),
    material="clear plastic",
    colour="#cfd8e6 off",
    finish="gloss",
    detail=["Small clear dome in the curved floor."],
    refs=[("I07", "real unit close up"), ("DET1", "close up at an angle")],
    build=["Half ball, emissive when lit."],
    unknown=["what it shows: the manual does not mention it"],
)
SX, SY_ = n2(T["sd_round"].x - T["sd_in"].x), n2(T["sd_round"].y - T["sd_in"].y)


def sd_outline(a, y0, y1, R_, rc):
    """long rounded strap joined with a circle: half width a, ends y0 and y1, radius R_ round (SX, SY_)"""
    k = lambda s_: (R_**2 - (s_ * a - SX) ** 2) ** 0.5
    C = lambda cx, cy, a0: [[cx + rc * cos(radians(a0 + 18 * i)), cy + rc * sin(radians(a0 + 18 * i))] for i in range(6)]
    b0, b1 = atan2(-k(1), a - SX), atan2(k(1), a - SX)
    c0, c1 = atan2(k(-1), -a - SX), atan2(-k(-1), -a - SX) + 2 * pi
    return q3(
        C(-a + rc, y0 + rc, 180)
        + C(a - rc, y0 + rc, 270)
        + [[SX + R_ * cos(b0 + (b1 - b0) * i / 20), SY_ + R_ * sin(b0 + (b1 - b0) * i / 20)] for i in range(21)]
        + C(a - rc, y1 - rc, 0)
        + C(-a + rc, y1 - rc, 90)
        + [[SX + R_ * cos(c0 + (c1 - c0) * i / 20), SY_ + R_ * sin(c0 + (c1 - c0) * i / 20)] for i in range(21)]
    )


sy0, sy1 = n2(T["sd_stem"].y0 - T["sd_in"].y), n2(T["sd_stem"].y1 - T["sd_in"].y)
P.part(
    "cover_sd",
    "Cover of the SD slot",
    "other",
    dict(
        w=T["sd_round"].dia,
        d=T["sd_stem"].h,
        h=est(
            3.75, "the frame stands .55 above the plate, the tab 1.55; the floor of the hollow is about 2.2 below it (est)", 0.8
        ),
    ),
    dims=dict(
        opening_outline_mm=sd_outline(8.93, sy0, sy1, 12.58, 3.0),
        strap_w=T["sd_in"].w,
        strap_d=T["sd_in"].h,
        frame_w=T["sd_stem"].w,
        frame_d=T["sd_stem"].h,
        frame_h=r(0.55, "z 85.6", 0.15),
        finger_hole_dia=T["sd_round"].dia,
        tab_w=T["sd_tab"].w,
        tab_d=T["sd_tab"].h,
        tab_h=r(1.55, "z 86.6", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="2.2 mm below the top face (est)",
        c="drw",
        src="TOP+REAR_D",
        tol=0.5,
        solids=[
            dict(xy=sd_outline(8.88, sy0 + 0.05, sy1 - 0.05, 12.53, 3.0), h=0.6, colour="#0c0c0c"),
            dict(
                xy=sd_outline(8.88, sy0 + 0.05, sy1 - 0.05, 12.53, 3.0),
                holes=[sd_outline(7.1, sy0 + 1.85, sy1 - 1.85, 10.7, 1.2)],
                h=2.75,
            ),
            dict(inset=[[0, 0], [0, 2.5], [0.4, 2.75]], w=13.9, d=41.8, r=1.2),
            dict(
                inset=[[0, 0], [0, 3.35], [0.4, 3.75]],
                w=8.0,
                d=3.94,
                r=0.6,
                at=[n2(T["sd_tab"].x - T["sd_in"].x), n2(T["sd_tab"].y - T["sd_in"].y), 0],
            ),
        ],
    ),
    look=dict(type="button", style="rubber", cap_color="#353536"),
    material="rubber",
    colour="#353536",
    finish="matt",
    detail=[
        "Long strap over the slot, from the rear to the player; it hinges at the rear and has a raised tab at the front.",
        "Half way along, the plate has a round hollow 25.2 mm wide, black inside, so that a finger can lift the strap.",
        "A dark grey frame 1.9 mm wide runs round strap and hollow.",
    ],
    refs=[
        ("TOP", "plan"),
        ("REAR_D", "height of frame and tab"),
        ("I06", "real unit from above"),
        ("B13", "real unit, lights off"),
        ("BACK", "at an angle"),
    ],
    build=["Frame with the outline of dims.opening_outline_mm.", "Black hollow inside.", "Strap across it with the tab."],
    unknown=["depth of the hollow", "the slot under it"],
)
for s, n, q in (("usb1", "Cover of USB 1 (type A)", "USB type A"), ("usb2", "Cover of USB 2 (type C)", "USB type C")):
    P.part(
        f"cover_{s}",
        n,
        "other",
        dict(
            w=T[s].w,
            d=T[s].h,
            h=est(
                2.55, "the frame is level with the plate or just above it, the tab stands 1.55 out; 1 mm lies in the plate", 0.5
            ),
        ),
        dims=dict(
            opening_w=T[s].w,
            opening_d=T[s].h,
            opening_corner_r=t(2.6, "corner", 0.4),
            flap_w=T[f"{s}_in"].w,
            flap_d=T[f"{s}_in"].h,
            flap_h=r(0.15, "z 85.2", 0.15),
            tab_w=T[f"{s}_tab"].w,
            tab_d=T[f"{s}_tab"].h,
            tab_h=r(1.55, "z 86.6", 0.2),
        ),
        profile=dict(
            kind="solids",
            base="1 mm below the top face",
            c="drw",
            src="TOP+REAR_D",
            tol=0.4,
            solids=[
                dict(inset=[[0, 0], [0, 0.85], [0.35, 1.1]], w=n2(T[s].w - 0.1), d=n2(T[s].h - 0.1), r=2.6),
                dict(
                    box=[n2(T[f"{s}_in"].w + 0.5), n2(T[f"{s}_in"].h + 0.5), 3],
                    r=1.2,
                    at=[n2(T[f"{s}_in"].x - T[s].x), n2(T[f"{s}_in"].y - T[s].y), 0.55],
                    cut=True,
                ),
                dict(
                    inset=[[0, 0.5], [0, 1.0], [0.2, 1.15]],
                    w=T[f"{s}_in"].w,
                    d=T[f"{s}_in"].h,
                    r=1.0,
                    at=[n2(T[f"{s}_in"].x - T[s].x), n2(T[f"{s}_in"].y - T[s].y), 0],
                ),
                dict(
                    inset=[[0, 0.5], [0, 2.2], [0.35, 2.55]],
                    w=T[f"{s}_tab"].w,
                    d=T[f"{s}_tab"].h,
                    r=0.6,
                    at=[n2(T[f"{s}_tab"].x - T[s].x), n2(T[f"{s}_tab"].y - T[s].y), 0],
                ),
            ],
        ),
        look=dict(type="button", style="rubber", cap_color="#353536"),
        material="rubber",
        colour="#353536",
        finish="matt",
        detail=[
            "Flap in a dark grey frame, raised tab at the front edge.",
            "The USB mark is embossed, not painted.",
            f"Under it sits a {q} socket.",
        ],
        refs=[
            ("TOP", "plan"),
            ("REAR_D", "height"),
            ("I06", "real unit from above"),
            ("B13", "real unit, lights off"),
            ("BACK", "at an angle"),
        ],
        build=["Frame, flap with tab (profile.solids).", "Embossed USB mark (a common sign, not a maker logo)."],
        unknown=["hinge under the rear edge"],
        same_as=None,
    )
HID = (
    "No picture shows the cover open: place, direction and depth are estimates, the sizes are those of the shared standard part."
)
P.part(
    "sd_slot_top",
    "SD card slot under its cover",
    "socket",
    dict(
        w=est(3.0, "mouth of a usual slot for a card 2.1 thick", 0.5),
        d=est(25.0, "mouth of a usual slot for a card 24 wide", 0.8),
        h=est(1.0, "frame round the mouth", 0.5),
    ),
    look=dict(type="socket", style="sd"),
    standard="sd_card_slot",
    profile=dict(
        kind="solids",
        base="under the strap",
        c="est",
        src="est",
        tol=1,
        solids=[dict(box=[5.0, 27.0, 1.0], r=0.5), dict(box=[2.6, 24.6, 4], r=0.3, at=[0, 0, -1], cut=True)],
    ),
    material="black plastic",
    colour="#0f0f10",
    finish="satin",
    detail=[HID],
    refs=[("I06", "its cover, real unit"), ("B13", "its cover, real unit"), ("M10", "manual: SD card slot")],
    build=["Use the shared SD slot upright under the strap."],
    unknown=["everything but its place"],
)
P.part(
    "usb_a_top",
    "USB 1 socket (type A) under its cover",
    "socket",
    dict(
        w=est(5.72, "shell of a usual type A socket", 0.3),
        d=est(13.1, "shell of a usual type A socket", 0.3),
        h=est(1.0, "upper end of the shell", 0.5),
    ),
    look=dict(type="socket", style="usb_a"),
    standard="usb_a_receptacle",
    profile=dict(
        kind="solids",
        base="under the flap",
        c="est",
        src="est",
        tol=1,
        solids=[
            dict(box=[5.72, 13.1, 1.0], r=0.6),
            dict(box=[5.12, 12.5, 4], r=0.4, at=[0, 0, -1], cut=True),
            dict(box=[1.84, 11.1, 0.8], r=0.2, at=[-0.9, 0, 0], colour="#1a1a1a"),
        ],
    ),
    material="steel shell, black tongue",
    colour="#b9babd",
    finish="plated",
    detail=[HID],
    refs=[("I06", "its cover, real unit"), ("B13", "its cover, real unit"), ("M10", "manual: USB 1")],
    build=["Use the shared USB-A socket upright under the flap."],
    unknown=["everything but its place"],
)
P.part(
    "usb_c_top",
    "USB 2 socket (type C) under its cover",
    "socket",
    dict(
        w=est(3.16, "shell of a usual type C socket", 0.2),
        d=est(8.94, "shell of a usual type C socket", 0.2),
        h=est(1.0, "upper end of the shell", 0.5),
    ),
    look=dict(type="socket", style="usb_c"),
    standard="usb_c_receptacle",
    profile=dict(
        kind="solids",
        base="under the flap",
        c="est",
        src="est",
        tol=1,
        solids=[
            dict(box=[3.16, 8.94, 1.0], r=1.57),
            dict(box=[2.56, 8.34, 4], r=1.27, at=[0, 0, -1], cut=True),
            dict(box=[0.7, 6.7, 0.8], r=0.2, colour="#1a1a1a"),
        ],
    ),
    material="steel shell, black tongue",
    colour="#8f9092",
    finish="plated",
    detail=[HID],
    refs=[("I06", "its cover, real unit"), ("B13", "its cover, real unit"), ("M10", "manual: USB 2")],
    build=["Use the shared USB-C socket upright under the flap."],
    unknown=["everything but its place"],
)
P.part(
    "led_media",
    "Status light window (USB 1, USB 2, SD)",
    "led",
    dict(w=T["usb2_led"].w, d=T["usb2_led"].h, h=est(0.05, "level with the plate", 0.1)),
    look=dict(type="led", shape="rect", color="#ffffff"),
    light=dict(colour="#ffffff", where="whole window"),
    material="clear plastic",
    colour="#f2f2f2",
    finish="satin",
    refs=[("TOP", "three windows"), ("FLAT", "lit white"), ("I06", "real unit")],
    build=["Small rectangle, level with the plate, emissive."],
)
P.part(
    "led_bus",
    "Light window of the MAIN and ZONE meter choice",
    "led",
    dict(w=T["led_main"].w, d=T["led_main"].h, h=est(0.05, "level with the plate", 0.1)),
    look=dict(type="led", shape="rect", color="#6487dc"),
    light=dict(colour="#6487dc", where="whole window; shows which output the two level columns follow"),
    material="clear plastic",
    colour="#6487dc lit",
    finish="satin",
    refs=[("TOP", "both windows"), ("FLAT", "lit window"), ("TMIX", "real unit")],
    build=["Small rectangle, level with the plate, emissive."],
)
P.part(
    "led_peak",
    "Peak light of a microphone",
    "led",
    dict(dia=T["mic1_led"].dia, h=est(0.05, "level with the plate", 0.1)),
    look=dict(type="led", color="#ffffff"),
    light=dict(colour="green, amber or red", where="whole dot; white on the pictures"),
    material="clear plastic",
    colour="#ffffff on the pictures",
    finish="satin",
    refs=[("TOP", "dot beside the LEVEL knob"), ("FLAT", "lit dots"), ("BACK", "both dots")],
    build=["Small disc, level with the plate, emissive."],
)
P.part(
    "led_pitch",
    "Pitch light",
    "led",
    dict(dia=T["pitch_led0"].dia, h=est(0.05, "level with the plate", 0.1)),
    look=dict(type="led", color="#a9a9a9"),
    light=dict(
        colour="#ffffff",
        where="whole dot: middle position, and shows which way to move the fader; the triangles above and below light up too",
    ),
    material="clear plastic",
    colour="#8a8a8a off",
    finish="satin",
    refs=[("TOP", "dot beside the pitch fader"), ("FLAT", "dot and both triangles"), ("BACK", "at an angle")],
    build=["Small disc, level with the plate, emissive."],
)
P.part(
    "led_arrow",
    "Takeover arrow beside the pitch fader",
    "led",
    dict(w=WD["tri_top"].w, d=WD["tri_top"].h, h=est(0.05, "level with the plate", 0.1)),
    look=dict(type="led", shape="triangle", color="#a9a9a9"),
    light=dict(colour="#ffffff", where="whole triangle; shows which way to move the fader"),
    material="clear plastic",
    colour="#8f8f8f off",
    finish="satin",
    detail=["Triangle with rounded corners; the rear one points to the rear, the front one to the player."],
    refs=[("TOP", "both triangles"), ("FLAT", "grey when off"), ("BACK", "at an angle")],
    build=["Small triangle, level with the plate, emissive when lit."],
)
SEG = ["#deb729"] + ["#6487dc"] * 3 + ["#f4f4f4"] * 6
MTY = [209.2 + 7.18 * i for i in range(10)]
P.part(
    "meter",
    "Level column of ten windows",
    "led",
    dict(w=t(1.8, "mean of 40 windows", 0.15), d=t(69.5, "y 206.7 to 276.4", 0.3), h=est(0.05, "level with the plate", 0.1)),
    dims=dict(
        window_w=t(1.8, "mean", 0.15),
        window_d=t(4.92, "mean", 0.15),
        window_pitch=t(7.18, "mean", 0.03),
        window_count=t(10, "counted", 0),
        leds_below_window_top=est(0.02, "the lit faces are level with the plate", 0.1),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="TOP",
        tol=0.2,
        solids=[dict(box=[1.8, 4.92, 0.05], at=[0, n2(y_ - 241.51), 0], colour=c_, glow=0.8) for y_, c_ in zip(MTY, SEG)],
    ),
    look=dict(type="led_meter", style="windows"),
    light=dict(colour="top amber #deb729, next three blue #6487dc, six white #f4f4f4; dark grey when off", count=10),
    material="clear plastic",
    colour="#f4f4f4 lit, #3a3a3a off",
    finish="satin",
    detail=["Ten separate windows let into the plate, no common glass."],
    refs=[
        ("TOP", "ten windows"),
        ("TMIX", "lit windows on a real unit"),
        ("B07", "dark windows, real unit"),
        ("FLAT", "all windows lit"),
    ],
    build=["Ten emissive rectangles, level with the plate."],
)
P.parts["led_arrow"]["profile"] = dict(
    kind="plan",
    xy=soft(
        [
            [0, n2(WD["tri_top"].h / 2)],
            [n2(-WD["tri_top"].w / 2), n2(WD["tri_top"].h / 2)],
            [0, n2(-WD["tri_top"].h / 2)],
            [n2(WD["tri_top"].w / 2), n2(WD["tri_top"].h / 2)],
            [0, n2(WD["tri_top"].h / 2)],
        ],
        0.4,
    )[:-1],
    base="top face",
    c="drw",
    src="TOP",
    tol=0.25,
)
# ---- sockets and rear pieces (own axes of a wall piece: x to the right and y down as you look at the wall, height outward) ----
REFR = [("REAR_D", "outline"), ("TRS", "straight on, real unit")]
RSRC = "TCORNER+TRS"
P.part(
    "combo",
    "Combo input, XLR and 6.35 mm",
    "socket",
    dict(dia=r(23.6, "front ring"), protrude=ph(4.0, RSRC, "front ring above the panel", 0.5)),
    look=dict(type="socket", style="combo"),
    dims=dict(
        hole_dia=r(23.98, "hole in the panel"),
        groove_dia=ph(19.3, RSRC, "dark groove inside the front ring", 0.5),
        inner_ring_dia=r(15.66, "round the insert"),
        insert_dia=r(14.61, "insert"),
        jack_hole_dia=r(6.3, "middle hole", 0.3),
        xlr_hole_radius=r(4.7, "three keyhole slots round the middle", 0.4),
        depth=est(20, "usual depth of the jack", 5),
    ),
    profile=dict(
        kind="solids",
        base="face of the socket panel",
        c="drw",
        src="REAR_D+" + RSRC,
        tol=0.5,
        solids=[
            dict(
                rz=[
                    [0, -20],
                    [11.8, -20],
                    [11.8, 3.6],
                    [11.4, 4.0],
                    [9.95, 4.0],
                    [9.65, 3.7],
                    [9.65, -8],
                    [7.83, -8],
                    [7.83, 3.0],
                    [7.3, 3.4],
                    [3.35, 3.4],
                    [3.15, 3.2],
                    [3.15, -18],
                    [0, -18],
                ]
            )
        ]
        + [dict(cyl=[2.7, 14], at=[n2(4.7 * sin(radians(a))), n2(-4.7 * cos(radians(a))), -8], cut=True) for a in (90, 180, 270)],
    ),
    material="black plastic",
    colour="#141415",
    finish="satin",
    standard="combo_neutrik_ncj6fa",
    detail=["Three keyhole-shaped slots round the jack hole.", "Two cross-head screws at 11 and 5 o'clock seen from behind."],
    refs=REFR + [("B17", "close up, real unit"), ("TREAR", "real unit")],
    build=[
        "Turned body with a deep groove (profile.solids), three contact slots; or the shared combo socket without flange.",
        "Round hole in the panel.",
    ],
)
P.part(
    "xlr_m",
    "XLR output, male",
    "socket",
    dict(dia=r(21.9, "front ring"), protrude=ph(1.3, RSRC, "front ring above the panel", 0.4)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        hole_dia=r(22.4, "hole in the panel"),
        cup_dia=r(15.93, "cup"),
        pin_dia=r(2.36, "pins", 0.1),
        pin_x=r(4.05, "outer pins left and right of the middle", 0.1),
        pin_down=r(3.93, "third pin below the middle", 0.1),
        cup_depth=est(12.0, "usual depth of an XLR male cup", 2),
    ),
    profile=dict(
        kind="solids",
        base="face of the socket panel",
        c="drw",
        src="REAR_D+" + RSRC,
        tol=0.4,
        solids=[
            dict(rz=[[0, -15], [10.95, -15], [10.95, 1.0], [10.65, 1.3], [8.2, 1.3], [7.965, 1.05], [7.965, -10.7], [0, -10.7]])
        ]
        + [
            dict(cyl=[2.36, 10.3], bevel=0.4, at=[a, b, -10.7], colour="#d8a93a", metal=True)
            for a, b in ((-4.05, 0), (4.05, 0), (0, 3.93))
        ],
    ),
    material="black plastic, gold-plated pins",
    colour="#141415",
    finish="satin",
    standard="xlr_male_pcb_neutrik_a",
    detail=["Two pins side by side, the third below them.", "Screws at 11 and 5 o'clock seen from behind."],
    refs=REFR + [("TCORNER", "real unit close up"), ("B16", "real unit")],
    build=["Turned cup with three gold pins (profile.solids); or the shared XLR male socket without flange."],
)
P.part(
    "xlr_f",
    "LIGHTING output, XLR female",
    "socket",
    dict(dia=r(21.9, "front ring", 0.4), protrude=ph(1.3, RSRC, "front ring above the panel", 0.4)),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(
        hole_dia=r(22.4, "hole in the panel"),
        insert_dia=r(13.83, "insert"),
        pin_hole_dia=r(2.54, "holes", 0.15),
        key_up=r(8.8, "key slot above the insert", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="face of the socket panel",
        c="drw",
        src="REAR_D+" + RSRC,
        tol=0.5,
        solids=[
            dict(
                rz=[
                    [0, -15],
                    [10.95, -15],
                    [10.95, 1.0],
                    [10.65, 1.3],
                    [8.3, 1.3],
                    [8.1, 1.1],
                    [8.1, -11],
                    [6.915, -11],
                    [6.915, 0.6],
                    [6.7, 0.8],
                    [0, 0.8],
                ]
            )
        ]
        + [dict(cyl=[2.54, 14], at=[a, b, -11], cut=True) for a, b in ((-4.05, 0), (4.05, 0), (0, 3.93))]
        + [dict(box=[2.6, 1.8, 14], r=0.3, at=[0, -8.4, -11], cut=True)],
    ),
    material="black plastic",
    colour="#141415",
    finish="satin",
    standard="xlr_female_pcb_neutrik_a",
    detail=["Three holes, key slot at the top."],
    refs=REFR + [("TCORNER", "real unit close up")],
    build=[
        "Turned body with a deep groove, three holes and the key slot (profile.solids); or the shared XLR female socket without flange."
    ],
)
for c, n, h in (("white", "left", "#efece4"), ("red", "right", "#c62026")):
    P.part(
        f"rca_{c}",
        f"RCA socket, {c} ({n})",
        "socket",
        dict(dia=r(8.3, "barrel"), protrude=ph(7.2, RSRC, "barrel above the panel", 0.5)),
        look=dict(type="socket", style=f"rca_{c}"),
        dims=dict(
            collar_dia=r(11.64, "black ring in the panel"),
            insert_dia=r(5.9, "plastic insert"),
            pin_hole_dia=r(3.24, "hole", 0.15),
            bevel_dia=r(7.3, "inner edge of the barrel"),
        ),
        profile=dict(
            kind="solids",
            base="face of the socket panel",
            c="drw",
            src="REAR_D+" + RSRC,
            tol=0.5,
            solids=[
                dict(rz=[[0, -8], [2.95, -8], [2.95, 6.6], [1.62, 6.6], [1.62, -6], [0, -6]], colour=h),
                dict(
                    rz=[[2.95, -8], [4.15, -8], [4.15, 6.9], [3.95, 7.2], [3.65, 7.2], [2.95, 6.7], [2.95, -8]],
                    colour="#c9a14a",
                    metal=True,
                ),
                dict(rz=[[4.15, -2], [5.82, -2], [5.82, 0.3], [5.6, 0.5], [4.15, 0.5], [4.15, -2]], colour="#141415"),
            ],
        ),
        material="gold-plated barrel, plastic insert",
        colour=h,
        finish="bright gold barrel, coloured insert",
        standard="rca_jack_pcb_stacked_pair_rcj22",
        detail=["Barrel stands well out of the panel, a dark ring round its foot.", "White above, red below, 14.05 mm apart."],
        refs=REFR + [("B17", "close up, real unit"), ("TREAR", "real unit")],
        build=["Black ring, gold barrel, coloured insert with a dark hole (profile.solids)."],
        same_as="rca_white" if c == "red" else None,
    )
P.part(
    "ground",
    "Ground terminal",
    "terminal",
    dict(
        dia=ph(7.9, "FLAT", "knurled head seen from above; the drawing has 6.94 for its front face", 0.4),
        protrude=ph(8.0, RSRC, "above the panel", 0.6),
    ),
    look=dict(type="terminal", style="ground"),
    dims=dict(front_dia=r(6.94, "front face")),
    profile=dict(
        kind="solids",
        base="face of the socket panel",
        c="photo",
        src="REAR_D+B17+TRS",
        tol=0.6,
        solids=[
            dict(cyl=[4.4, 4.5], at=[0, 0, -2], colour="#1a1a1a"),
            dict(xy=star(7.9, 36, 0.3), h=5.2, at=[0, 0, 2.2], colour="#c9cacc", metal=True),
            dict(cyl=[7.0, 0.6], bevel=0.2, at=[0, 0, 7.4], colour="#c9cacc", metal=True),
        ],
    ),
    material="nickel-plated steel",
    colour="#c9cacc",
    finish="bright, knurled side",
    standard="ground_terminal_knurled_din464_m4",
    detail=["Knurled thumb screw above the phono sockets, silver, on a black neck."],
    refs=REFR + [("B17", "close up, real unit"), ("TREAR", "real unit"), ("FLAT", "its edge shows behind the case")],
    build=["Knurled cylinder on a thin black neck."],
    unknown=["thread"],
)
P.part(
    "slide_switch",
    "Slide switch (LINE/PHONO, INSTRUMENT/MIC, STEREO/MONO)",
    "switch",
    dict(w=r(4.9, "opening"), hgt=r(7.53, "opening"), protrude=ph(0.05, RSRC, "level with the panel or a little below it", 0.5)),
    look=dict(type="switch", style="slide", shape="slide", cap_color="#0e0e0f"),
    dims=dict(
        slider_w=r(3.85, "slider", 0.2),
        slider_h=r(2.19, "ridge on the slider", 0.2),
        slider_travel=est(2.0, "usual small slide switch", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="face of the socket panel",
        c="drw",
        src="REAR_D+" + RSRC,
        tol=0.5,
        solids=[
            dict(box=[4.8, 7.43, 0.8], r=0.8, at=[0, 0, -2.4]),
            dict(box=[4.0, 5.2, 1.0], r=0.3, at=[0, -1.0, -1.7]),
            dict(box=[3.85, 2.19, 0.8], r=0.2, bevel=0.2, at=[0, -1.0, -0.75]),
        ],
    ),
    material="black plastic",
    colour="#0e0e0f",
    finish="satin",
    standard="slide_switch_small",
    motion=dict(kind="slide", axis="z", positions=2),
    detail=["The slider sits in a rounded opening, level with the panel or a little below it.", "Drawn in its upper position."],
    refs=REFR + [("B17", "close up, real unit"), ("TREAR", "real unit")],
    build=["Rounded opening 4.9 x 7.5 mm.", "Dark slider with one ridge."],
    unknown=["depth of the slider"],
)
P.part(
    "usb_c",
    "USB type C socket",
    "socket",
    dict(w=r(9.36, "opening"), hgt=r(3.59, "opening"), recess=est(0.5, "shell sits just inside the panel", 0.5)),
    look=dict(type="socket", style="usb_c"),
    dims=dict(corner_r=r(1.6, "round ends", 0.2)),
    profile=dict(
        kind="solids",
        base="face of the socket panel",
        c="drw",
        src="REAR_D+std",
        tol=0.4,
        solids=[
            dict(box=[8.94, 3.16, 8], r=1.57, at=[0, 0, -8.5]),
            dict(box=[8.34, 2.56, 9], r=1.27, at=[0, 0, -5.3], cut=True),
            dict(box=[6.7, 0.7, 4.4], r=0.2, at=[0, 0, -5.3], colour="#161616"),
        ],
    ),
    material="steel shell, black tongue",
    colour="#6e6f72",
    finish="plated",
    standard="usb_c_receptacle",
    refs=REFR + [("TCORNER", "real unit close up")],
    build=["Shell with a black tongue (profile.solids); or the shared USB-C socket."],
)
P.part(
    "usb_c_lock",
    "Threaded hole above the USB type C socket",
    "socket",
    dict(dia=r(2.98, "outer ring"), recess=est(4.0, "thread for the screw of a locking USB-C plug", 2)),
    look=dict(type="socket", style="hole"),
    dims=dict(thread_hole_dia=r(1.99, "inner circle", 0.1)),
    profile=dict(
        kind="solids",
        base="face of the socket panel",
        c="drw",
        src="REAR_D",
        tol=0.4,
        solids=[dict(rz=[[0, -5], [1.45, -5], [1.45, -0.1], [1.0, -0.6], [1.0, -4], [0, -4]])],
    ),
    material="threaded steel insert (est)",
    colour="#3a3a3b",
    finish="dark",
    refs=REFR + [("TCORNER", "real unit close up")],
    build=["Small countersunk hole, dark inside."],
    detail=[
        "Sits 6.7 mm above the socket; its size fits the single screw of a locking USB-C plug (M2). The manual does not explain it."
    ],
    unknown=["what it is for"],
)
P.part(
    "usb_a",
    "USB type A socket, blue",
    "socket",
    dict(w=r(14.79, "opening"), hgt=r(7.53, "opening"), recess=est(0.5, "shell sits just inside the panel", 0.5)),
    look=dict(type="socket", style="usb_a blue"),
    dims=dict(tongue_color_note="blue tongue (USB 3)"),
    profile=dict(
        kind="solids",
        base="face of the socket panel",
        c="drw",
        src="REAR_D+std",
        tol=0.4,
        solids=[
            dict(box=[14.4, 7.1, 0.4], r=0.8, at=[0, 0, -0.9]),
            dict(box=[13.1, 5.72, 10], r=0.6, at=[0, 0, -10.9]),
            dict(box=[12.5, 5.12, 12], r=0.5, at=[0, 0, -9.8], cut=True),
            dict(box=[11.1, 1.84, 8.4], r=0.2, at=[0, -0.85, -9.8], colour="#1f6fd0"),
        ],
    ),
    material="steel shell, blue tongue",
    colour="#b9babd",
    finish="plated",
    standard="usb_a_receptacle",
    refs=REFR + [("TCORNER", "real unit close up")],
    build=["Shell with a blue tongue (profile.solids); or the shared USB-A socket."],
)
EAR, MOUTH = [
    [-25.91, -5.43],
    [-15.5, -11.0],
    [15.5, -11.0],
    [25.91, -5.43],
    [25.91, 5.43],
    [15.5, 11.0],
    [-15.5, 11.0],
    [-25.91, 5.43],
], [[-11.975, -8.05], [11.975, -8.05], [11.975, 2.8], [6.725, 8.05], [-6.725, 8.05], [-11.975, 2.8]]
P.part(
    "iec",
    "Mains inlet, IEC C14",
    "socket",
    dict(
        w=r(51.82, "over the ears"),
        hgt=r(22.05, "body"),
        protrude=ph(5.0, RSRC, "middle block above the panel; the ears 3.0", 0.4),
    ),
    look=dict(type="socket", style="iec"),
    dims=dict(
        ear_protrude=ph(3.0, RSRC, "ears above the panel", 0.4),
        body_w=r(29.92, "middle block"),
        body_corner_r=r(5.0, "corners of the block", 0.4),
        opening_w_in=r(23.95, "mouth"),
        opening_h_in=r(16.1, "mouth"),
        screw_pitch=r(39.95, "between both screws"),
        ear_end_h=r(10.85, "straight end of an ear", 0.4),
        mouth_depth=est(17, "std:iec_c14_schurter_6100_3", 1),
    ),
    profile=dict(
        kind="solids",
        base="face of the socket panel",
        c="drw",
        src="REAR_D+" + RSRC,
        tol=0.4,
        solids=[
            dict(xy=soft(EAR + [EAR[0]], 1.5)[:-1], h=3.0),
            dict(inset=[[0, 0], [0, 4.6], [0.4, 5.0]], w=29.92, d=22.05, r=5.0),
            dict(box=[27.5, 19.5, 16], r=2, at=[0, 0, -15.5]),
            dict(xy=soft([[0, -8.05]] + MOUTH[1:] + [MOUTH[0], [0, -8.05]], 0.8)[:-1], h=20, at=[0, 0, -12], cut=True),
        ]
        + [
            dict(box=[2.0, 4.0, l_], r=0.15, bevel=0.4, at=[a, b, -12], colour="#c9cacc", metal=True)
            for a, b, l_ in ((-7.0, -2.0, 12.0), (7.0, -2.0, 12.0), (0, 2.0, 15.0))
        ],
    ),
    material="black plastic, plated blades",
    colour="#121213",
    finish="satin",
    standard="iec_c14_schurter_6100_3",
    detail=[
        "Flat flange with pointed ears, the middle block stands further out.",
        "Three blades: two above, the earth blade in the middle below; the two lower corners of the mouth are cut.",
        "Takes a plug with a lock.",
    ],
    refs=REFR + [("TCORNER", "real unit close up"), ("B15", "real unit close up")],
    build=["Eight-sided flange, raised rounded block, mouth with two cut lower corners (profile.solids).", "Three blades."],
)
P.part(
    "power_key",
    "POWER key with its collar",
    "button",
    dict(dia=r(18.55, "collar at the wall"), protrude=ph(4.1, RSRC, "light key above the wall", 0.5)),
    look=dict(type="button", style="round_icon", cap_color="#d9d9d6", cap_icon="power"),
    dims=dict(
        key_dia=ph(14.05, RSRC, "light key", 0.3),
        collar_rim_dia=ph(16.7, RSRC, "outer edge of the collar 2 mm out", 0.4),
        collar_h=ph(2.0, RSRC, "collar above the wall", 0.5),
        icon_w=r(6.2, "arc of the sign", 0.2),
        icon_h=r(8.3, "whole sign", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="rear wall of the case",
        c="photo",
        src="REAR_D+" + RSRC,
        tol=0.5,
        solids=[
            dict(
                rz=[[7.3, -4], [9.2, -4], [9.2, 0], [9.27, 0.2], [8.35, 2.0], [7.55, 2.0], [7.3, 1.6], [7.3, -4]],
                colour="#121213",
            ),
            dict(rz=[[0, -4], [7.025, -4], [7.025, 3.6], [6.6, 4.1], [0, 4.1]], colour="#d5d3ce"),
            dict(xy=[[a, b + 1.05] for a, b in arc(2.3, 3.1, 38, 322, 8)], h=0.05, at=[0, 0, 4.08], colour="#4a4a4b"),
            dict(box=[0.85, 4.6, 0.05], r=0.3, at=[0, -1.85, 4.08], colour="#4a4a4b"),
        ],
    ),
    material="plastic",
    colour="#d5d3ce",
    finish="light satin key, gloss black collar",
    detail=[
        "The power sign is dark grey on the light key.",
        "The black collar leans in toward the key; the key stands about 2 mm further out than the collar.",
    ],
    motion=dict(kind="press", axis="y", travel_mm=est(1.0, "usual push switch", 0.5)),
    refs=REFR + [("TCORNER", "real unit close up"), ("B15", "real unit close up")],
    build=["Black collar (turned), light disc in it with a dark power sign (profile.solids)."],
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(
        w=r(7.05, "x 737.2 to 744.25", 0.15),
        hgt=r(3.15, "z 54.0 to 57.15", 0.15),
        recess=est(4, "usual depth of the standard slot", 1.5),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=r(1.0, "corners", 0.2)),
    profile=dict(
        kind="solids",
        base="rear wall of the case",
        c="drw",
        src="REAR_D",
        tol=0.2,
        solids=[dict(box=[7.0, 3.1, 0.3], r=0.3, at=[0, 0, -3.9])],
    ),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington_slot",
    refs=REFR + [("TCORNER", "real unit close up"), ("B15", "real unit close up")],
    detail=["The slot itself is cut into upper_case; this piece is its dark floor."],
    build=["Rounded slot cut into the wall."],
)
P.part(
    "vent_field",
    "Vent holes",
    "grille",
    dict(w=r(106.28, "x 498.85 to 605.13"), hgt=r(16.37, "z 34.1 to 50.47")),
    dims=dict(
        hole_dia=r(2.5, "holes", 0.15),
        pitch_x=r(3.99, "mean of 120 steps", 0.02),
        pitch_z=r(3.47, "mean of four", 0.05),
        rows=r(5, "counted", 0),
        holes=r(125, "counted", 0),
        row_shift=r(2.0, "every second row", 0.05),
        rows_mm=[dict(z=a, x_first=b, x_last=c_, count=d_) for a, b, c_, d_ in VROW],
    ),
    profile=dict(
        kind="solids",
        base="face of the socket panel",
        c="drw",
        src="REAR_D",
        tol=0.2,
        solids=[dict(xy=[[-54.5, -9.3], [54.5, -9.3], [48.3, 9.3], [-48.3, 9.3]], h=0.2, at=[0, 0, -4.0])],
    ),
    look=dict(type="grille", style="round holes"),
    material="holes in the socket panel",
    colour="#050505",
    finish="dark",
    detail=[
        "Five rows of round holes, 27 in the top row and one less in each row below (27, 26, 25, 24, 23), so both ends slant.",
        "The holes are cut in socket_panel; this piece is the darkness behind them. A fan sits behind them (manual).",
    ],
    refs=REFR + [("TCORNER", "real unit close up"), ("B15", "real unit close up")],
    build=["Punch the 125 holes at the places in dims.rows_mm."],
)
HEXN = [[n2(13.0 / 3**0.5 * cos(radians(60 * k))), n2(13.0 / 3**0.5 * sin(radians(60 * k)))] for k in range(6)]
P.part(
    "jack_635",
    "Headphone jack, 6.35 mm",
    "socket",
    dict(dia=f(15.7, "washer"), protrude=ph(6.3, "ELEFT+ERIGHT", "stands out in front of the case in both end views", 0.5)),
    look=dict(type="socket", style="jack_6_35 hex"),
    dims=dict(
        washer_t=est(0.8, "usual washer", 0.3),
        nut_across_flats=f(13.0, "hexagon nut", 0.5),
        nut_t=ph(2.4, "TL+B08", "as the nut of the shared jack", 0.5),
        bush_dia=ph(11.0, "TL", "threaded nose; 10.3 read on the photo, 11.0 on the shared jack", 0.7),
        hole_dia=f(6.44, "hole", 0.2),
        bright_ring_dia=f(9.8, "bright ring in the end of the nose", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="front wall of the case",
        c="drw",
        src="FRONT_D+TL",
        tol=0.5,
        solids=[
            dict(cyl=[15.7, 0.8], bevel=0.15, colour="#d9d2c6", metal=True),
            dict(xy=HEXN, h=2.4, at=[0, 0, 0.8], colour="#d9d2c6", metal=True),
            dict(rz=[[0, -16], [5.5, -16], [5.5, 5.9], [5.2, 6.2], [0, 6.2]], colour="#141415"),
            dict(cyl=[9.8, 0.12], at=[0, 0, 6.18], colour="#d9d2c6", metal=True),
            dict(cyl=[6.44, 24], at=[0, 0, -14], cut=True, colour="#0a0a0a"),
        ],
    ),
    material="nickel-plated washer, nut and end ring, black plastic nose",
    colour="#d9d2c6",
    finish="bright nickel; nose satin black",
    standard="jack_6_35_thread_rean_nrj6hf",
    detail=["Bright washer, bright hexagon nut, black threaded nose with a bright ring in its end."],
    refs=[
        ("FRONT_D", "circles and hexagon"),
        ("B08", "real unit close up"),
        ("TL", "real unit"),
        ("ELEFT", "stands out at the front"),
    ],
    build=["Washer, nut, nose, end ring, hole (profile.solids)."],
)
P.part(
    "jack_35",
    "Headphone jack, 3.5 mm",
    "socket",
    dict(dia=f(6.2, "bush"), protrude=ph(0.3, "TL", "almost level with the wall", 0.3)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(ring_dia=ph(5.2, "TL+FRONT_D", "bright ring; the drawing has 5.6", 0.4), hole_dia=f(3.45, "hole", 0.2)),
    profile=dict(
        kind="solids",
        base="front wall of the case",
        c="drw",
        src="FRONT_D+TL",
        tol=0.4,
        solids=[
            dict(rz=[[0, -12], [3.08, -12], [3.08, 0.1], [2.95, 0.2], [0, 0.2]], colour="#141415"),
            dict(cyl=[5.2, 0.12], at=[0, 0, 0.18], colour="#d9d2c6", metal=True),
            dict(cyl=[3.45, 20], at=[0, 0, -11], cut=True, colour="#0a0a0a"),
        ],
    ),
    material="black plastic nose, nickel-plated ring",
    colour="#141415",
    finish="satin black, bright ring",
    standard="jack_3_5_plain_samesky_sj1_353",
    detail=["A black nose level with the wall, a bright ring round the hole."],
    refs=[("FRONT_D", "circles"), ("TL", "real unit"), ("SFRONT", "front view")],
    build=["Short nose, bright ring, hole (profile.solids)."],
)


def screw(id, name, dia, h, cross, colour, finish, refs, detail=(), extra=(), **kw):
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=h),
        look=dict(type="screw"),
        dims=dict(cross_w=cross, **kw.pop("dims", {})),
        profile=dict(
            kind="solids",
            base="under the head",
            c=dia.c,
            src=dia.src,
            tol=0.4,
            solids=list(extra) + pan(float(dia), float(h), float(cross), min(0.7, float(h) * 0.6)),
        ),
        material="steel",
        colour=colour,
        finish=finish,
        refs=refs,
        detail=["Pan head with a cross recess."] + list(detail),
        build=["Low pan head with a cross recess (profile.solids)."],
        unknown=["thread"],
        **kw,
    )


HP = ph(0.8, RSRC, "what stands above the panel", 0.4)
screw(
    "screw_socket",
    "Screw of the XLR and combo sockets",
    r(5.03, "mean of 18 heads", 0.1),
    HP,
    r(2.85, "cross recess", 0.3),
    "#19191a",
    "black",
    REFR + [("TCORNER", "real unit close up")],
    dims=dict(hole_dia=r(6.0, "clearance ring in the panel", 0.1)),
)
screw(
    "screw_rca",
    "Screw of the RCA sockets",
    r(5.03, "as the others in the row", 0.3),
    HP,
    r(2.85, "cross recess", 0.3),
    "#19191a",
    "black",
    REFR + [("B17", "real unit close up")],
)
screw(
    "screw_panel",
    "Screw of the socket panel",
    r(5.3, "both heads", 0.1),
    HP,
    r(4.0, "cross recess", 0.2),
    "#19191a",
    "black",
    REFR + [("TCORNER", "real unit close up")],
)
screw(
    "screw_iec",
    "Screw of the mains inlet",
    r(5.95, "both heads", 0.1),
    ph(1.0, RSRC, "about .5 of it stands above the ear", 0.4),
    ph(3.6, "BACK", "cross recess", 0.5),
    "#19191a",
    "black",
    REFR + [("TCORNER", "real unit close up")],
    dims=dict(hole_dia=r(6.3, "countersink in the ear", 0.1)),
)
screw(
    "screw_silver",
    "Silver screw beside the mains inlet",
    r(5.5, "head", 0.2),
    ph(1.2, RSRC, "above the panel", 0.5),
    r(4.0, "cross recess", 0.4),
    "#c8c8c6",
    "bright metal",
    REFR + [("TCORNER", "the only silver screw"), ("B15", "real unit close up")],
    detail=["Earth screw of the case (est): the only bright one, with a washer 7 mm wide."],
    extra=[dict(cyl=[7.0, 0.3], bevel=0.1)],
    dims=dict(washer_dia=r(7.0, "ring round the head")),
)
# ---- underside (own axes of a piece that points down: x to the right, y toward the rear, height toward the desk) -------------
FT = [
    [32.47, 0],
    [35.0, 2.01],
    [35.09, 26.08],
    [32.64, 28.09],
    [32.64, 28.1],
    [31.6, 28.1],
    [31.6, 29.9],
    [33.25, 29.93],
    [33.4, 38.59],
]
UREF = ("THO", "gallery picture of the underside")
P.part(
    "foot",
    "Foot tower",
    "foot",
    dict(dia=r(70.18, "widest"), h=r(38.59, "z 1.40 to 39.99")),
    dims=dict(
        neck_dia=r(66.8, "at the case"),
        groove_z0=r(29.5, "dark groove, above the desk"),
        groove_z1=r(31.3, "dark groove, above the desk"),
        bottom_dia=r(64.94, "flat bottom"),
        chamfer=r(2.5, "polished edge, r 32.5 to 35.0", 0.3),
        centre_x=u(43.5, "left pair; right pair 718.15"),
        centre_y=u(43.0, "rear pair; front pair 397.5"),
    ),
    profile=dict(kind="revolve", rz=FT, base="1.40 mm above the desk, where the rubber pad ends", c="drw", src="REAR_D", tol=0.2),
    look=dict(type="foot"),
    material="moulded plastic (est)",
    colour="#262523",
    finish="satin black side, bright polished chamfer at the foot, fine matt grain on the bottom",
    detail=[
        "Big round tower, 40 mm high with its pad.",
        "A dark groove runs round it just below the case.",
        "Edges rounded by about 2 mm.",
    ],
    refs=[
        ("REAR_D", "outline of both rear feet"),
        ("TLEFT", "real unit from the end"),
        ("TBOT", "all four from below"),
        ("TCORNER", "real unit close up"),
    ],
    build=["Revolve the profile.", "Rubber pad in its bottom."],
    unknown=["whether the lower part can be turned to level the unit"],
)
P.part(
    "foot_pad",
    "Rubber pad",
    "foot",
    dict(dia=r(39.9, "under a foot"), h=r(1.4, "z 0 to 1.40: this much stands out; the spare part is about 3.5 thick")),
    dims=dict(centre_hole_dia=u(11.8, "hole in the middle")),
    profile=dict(
        kind="revolve",
        rz=[[5.9, 0], [19.7, 0], [19.95, 0.25], [19.95, 1.4], [5.9, 1.4], [5.9, 0]],
        base="desk",
        c="drw",
        src="REAR_D+TBOT",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#121211",
    finish="matt",
    detail=["The same ring sits under each foot and twice under the middle of the tub, where it ends 0.5 mm above the desk."],
    refs=[("TBOT", "six rings from below"), ("REAR_D", "side view"), ("TLEFT", "under the foot, real unit")],
    build=["Flat ring."],
    maker_part="RU0730609",
)
LX, LY = 559.6, 249.35
BOSS = [(605.6, 219.6), (529.3, 219.55), (605.65, 280.6), (529.2, 280.55)]
P.part(
    "drive_lid",
    "Lid of the drive bay",
    "panel",
    dict(
        w=u(123.9, "x 497.65 to 621.55"),
        d=u(90.9, "y 203.9 to 294.8"),
        h=est(1.5, "sheet or plastic lid, level with the floor", 0.7),
    ),
    dims=dict(
        corner_r=u(5, "corners", 1),
        edge_chamfer=u(0.35, "bright edge", 0.2),
        drive_hole_pitch_x=u(76.3, "four raised rings for the drive screws"),
        drive_hole_pitch_y=u(61.0, "four raised rings; a 2.5 inch drive has 76.6 x 61.7"),
        boss_cone_dia=u(13.0, "shiny raised cone", 0.6),
        boss_ring_dia=u(8.9, "flat ring on it"),
        boss_hole_dia=u(3.7, "hole, slightly oval"),
        boss_h=est(0.8, "read by eye from its shading", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="inner side of the lid",
        c="photo",
        src="TBOT",
        tol=0.4,
        solids=[dict(inset=[[0, 0], [0, 1.15], [0.35, 1.5]], w=123.9, d=90.9, r=5.0)]
        + [dict(rz=[[0, 0], [6.5, 0], [6.5, 1.5], [4.45, 2.3], [0, 2.3]], at=[n2(a - LX), n2(LY - b), 0]) for a, b in BOSS]
        + [dict(cyl=[3.7, 6], at=[n2(a - LX), n2(LY - b), -1], cut=True) for a, b in BOSS],
    ),
    look=dict(type="plate"),
    material="painted steel or plastic (est)",
    colour="#1c1b1a",
    finish="satin black, fine grain",
    detail=[
        "Lid let into the floor of the tub, held by four screws near its corners.",
        "Four raised rings with holes take the screws of a 2.5 inch drive on its inner side.",
        "A dark gap of 0.35 to 0.6 mm runs round it.",
    ],
    refs=[("M6", "how it comes off and how the drive is fixed"), ("TBOT", "real unit from below"), UREF],
    build=["Rounded lid level with the floor.", "Four raised rings with holes (profile.solids)."],
    unknown=["thickness"],
)
FL = est(1.0, "low head whose face is level with the floor", 0.5)
screw(
    "screw_cover",
    "Screw of the drive lid",
    u(6.15, "head, mean of four"),
    FL,
    u(3.4, "cross recess", 0.6),
    "#19191a",
    "black",
    [("TBOT", "four corners of the lid"), ("M6", "text: Phillips screws"), UREF],
)
screw(
    "screw_floor",
    "Screw in the rear edge of the floor",
    u(5.75, "head, mean of nine"),
    FL,
    u(3.2, "cross recess", 0.6),
    "#19191a",
    "black",
    [("TBOT", "row of nine at the rear edge"), UREF],
    detail=["Nine in a row, 66.1 mm apart."],
)
screw(
    "screw_deep",
    "Case screw in a deep hole",
    est(5.6, "smaller than its hole of 8.3 mm; the head is too deep to be read", 0.8),
    est(1.8, "usual pan head", 0.6),
    est(3.2, "usual cross recess", 0.8),
    "#111112",
    "black",
    [("TBOT", "holes along both ends and the front"), UREF],
    detail=["Only the hole shows: 8.3 mm wide in the plate, 9.05 mm in the floor of the tub."],
    dims=dict(
        hole_dia_plate=u(8.3, "hole", 0.2), hole_dia_floor=u(9.05, "hole", 0.2), depth_in_the_hole=est(8, "dark on the photo", 5)
    ),
)
screw(
    "screw_small",
    "Small screw in the underside",
    u(5.15, "head, mean of six"),
    FL,
    u(2.8, "cross recess", 0.6),
    "#19191a",
    "black",
    [("TBOT", "four in the floor, two beside it"), UREF],
)
P.part(
    "bottom_ribs",
    "Ribs beside the tub",
    "grille",
    dict(
        w=u(22.1, "four ribs", 0.5),
        d=u(181.6, "y 132.0 to 313.6", 0.6),
        h=est(1.0, "raised; height read by eye from their shading", 0.6),
    ),
    dims=dict(rib_w=u(2.6, "one rib"), rib_pitch=u(6.51, "mean of six steps", 0.1), rib_count=u(4, "counted", 0)),
    profile=dict(
        kind="solids",
        base="underside of the bottom plate",
        c="photo",
        src="TBOT",
        tol=0.4,
        solids=[
            dict(inset=[[0, 0], [0, 0.6], [0.4, 1.0]], w=2.6, d=181.6, r=1.29, at=[a, 0, 0])
            for a in (-9.765, -3.255, 3.255, 9.765)
        ],
    ),
    look=dict(type="grille"),
    material="moulded into the bottom plate",
    colour="#232220",
    finish="as the plate",
    detail=["Four raised ribs with round ends from rear to front on each side of the tub, between the feet."],
    refs=[("TBOT", "both groups"), UREF],
    build=["Four thin ribs (profile.solids)."],
)
for id_, n, w_, d_, c_, fin, words in (
    (
        "label_rating",
        "Rating label",
        76.0,
        51.55,
        "#0f0f10",
        "satin black foil, light print",
        "Black label with light text: maker name, model, power, approval marks. Leave the text out or use own words.",
    ),
    (
        "label_test_mark",
        "Label with a test mark",
        24.9,
        40.2,
        "#e6e6e2",
        "white, black print",
        "White label with the mark of a test house. Leave the mark blank.",
    ),
    (
        "label_barcode",
        "Bar code label",
        69.85,
        15.05,
        "#ecebe6",
        "white on a clear film 71.75 x 16.3 mm, black print",
        "White bar code label on a clear film. Use an own bar pattern.",
    ),
    (
        "label_radio",
        "Label with a radio note",
        19.75,
        14.9,
        "#0f0f10",
        "satin black foil, light print",
        "Small black label with a few lines of light text about the radio module.",
    ),
):
    P.part(
        id_,
        n,
        "label",
        dict(w=u(w_, "edge to edge"), d=u(d_, "edge to edge"), h=est(0.1, "paper or foil", 0.1)),
        profile=dict(kind="inset", inset=[[0, 0], [0, 0.1]], r=0.5, base="floor of the tub", c="photo", src="TBOT", tol=0.3),
        look=dict(type="label"),
        material="printed foil",
        colour=c_,
        finish=fin,
        detail=[words],
        refs=[("TBOT", "middle of the floor"), UREF],
        build=["Thin rectangle."],
    )


# ---- small lamps: the windows are cut into the plate and their lens lies a little below it; colours of a real unit ---------------
def window(id, rec, off, lit, w=None, d=None, dia=None, where=""):
    q = P.parts[id]
    e = dict(at=[0, 0, n2(-rec - 0.5)], colour=lit or off, **({"glow": 0.9} if lit else {}))
    q["profile"] = dict(
        kind="solids",
        base="top face of the plate",
        c="photo",
        src="TA+TFRONT+TREAR",
        tol=0.25,
        solids=[dict(cyl=[n2(dia), 0.5], **e) if dia else dict(box=[n2(w), n2(d), 0.5], r=0.25, **e)],
    )
    q["dims"].update(
        dict(opening_dia=ph(n2(float(dia) + 0.1), "TOP", "window in the plate", 0.25))
        if dia
        else dict(
            opening_w=ph(n2(float(w) + 0.1), "TOP", "window in the plate", 0.25),
            opening_d=ph(n2(float(d) + 0.1), "TOP", "window in the plate", 0.25),
            opening_corner_r=est(0.3, "sharp to the eye", 0.2),
        )
    )
    q["dims"]["sunk"] = ph(rec, "TFRONT+TREAR", "dark edge of the plate seen beside the lens", 0.2)
    q["colour"] = f"{off} off" + (f", {lit} lit" if lit else "")
    q["detail"] = (q.get("detail") or []) + [f"The lens lies about {rec} mm below the face of the plate." + where]


window("led_peak", 0.35, "#50545a", None, dia=T["mic1_led"].dia, where=" Off it is dark grey; it lights green, amber or red.")
window("led_media", 0.35, "#646c76", None, w=T["usb2_led"].w, d=T["usb2_led"].h, where=" Off it is blue-grey; lit it is white.")
P.parts["led_media"]["refs"] = [
    ("TOP", "three windows"),
    ("TA", "real unit, off"),
    ("TFRONT", "real unit, off"),
    ("FLAT", "lit white"),
]
P.parts["led_peak"]["refs"] = [
    ("TOP", "dot beside the LEVEL knob"),
    ("TA", "real unit, off"),
    ("HR", "off"),
    ("FLAT", "lit dots"),
]
P.parts["led_arrow"]["profile"] = dict(
    kind="solids",
    base="top face",
    c="drw",
    src="TOP",
    tol=0.25,
    solids=[dict(xy=P.parts["led_arrow"]["profile"]["xy"], h=0.05, colour="#777c82")],
)
P.parts["led_arrow"]["colour"] = "#777c82 off, white lit"
P.parts["led_arrow"]["refs"] = [
    ("TOP", "both triangles"),
    ("TA", "real unit, off"),
    ("TDECK", "real unit, off"),
    ("FLAT", "grey when off"),
]
# ---- placement: case, plates, screen -------------------------------------------------------------------------------------
TOPZ, STRZ = n2(float(H) - 1.2), n2(float(H) - 2.6)
place("upper_case", "case", 381.0, t(222.565, "middle of its outline"), FOOT, note="z = its underside")
place("lower_tub", "tub", 381.0, u(222.55, "middle of the bottom plate", 0.5), r(UF, "underside of the tub"), parent="case")
place(
    "socket_panel",
    "rear.panel",
    381.0,
    ph(SPY + 2.0, "TRS+TCORNER", "its back; its face lies 6.5 mm behind the rear wall", 0.8),
    r(PZ, "middle of its height"),
    face="rear",
    parent="tub",
)
place("upper_plate_left", "plate.upper_left", t(128.805, "middle of its box"), t(64.5, "middle of its box"), TOPZ, parent="case")
place(
    "upper_plate_right", "plate.upper_right", t(633.195, "middle of its box"), t(64.5, "middle of its box"), TOPZ, parent="case"
)
place("name_strip_left", "strip.left", t(83.325, "middle of its box"), t(110.53, "middle"), STRZ, parent="case")
place("name_strip_right", "strip.right", t(678.675, "middle of its box"), t(110.53, "middle"), STRZ, parent="case")
place("deck_plate_left", "plate.deck_left", t(134.085, "middle of its box"), t(282.335, "middle of its box"), TOPZ, parent="case")
place(
    "deck_plate_right", "plate.deck_right", t(627.915, "middle of its box"), t(282.335, "middle of its box"), TOPZ, parent="case"
)
place("mixer_plate", "plate.mixer", t(381.045, "middle"), t(286.795, "middle"), TOPZ, parent="case")
place("crossfader_plate", "plate.crossfader", T["xf_plate_in"].x, T["xf_plate_in"].y, TOPZ, parent="plate.mixer")
for s_, q in (("l", "xf_screwL"), ("r", "xf_screwR")):
    place("screw_xf", f"screw.xf_{s_}", T[q].x, T[q].y, n2(float(H) - 1.6), face="top", parent="plate.crossfader")
place(
    "screen_well",
    "screen.well",
    T["scr_well"].x,
    t(66.25, "middle, y 0 to 132.5"),
    ph(WZ, "TREAR", "its underside, 5 mm below its floor (est)", 1.5),
    parent="case",
)

# ---- the raised screen: a face that leans by itself ------------------------------------------------------------------------
LEAN = ph(
    45.0,
    "TFRONT+TA",
    "two solved photos of a real unit: 281 marks of the lit picture and of the edges of the glass crossed in space, rest 0.59 mm",
    0.5,
)
A_ = radians(float(LEAN))
SX0, SYR, SZT = float(T["scr_case"].x0), float(T["scr_case"].y0), float(H)


def raised(y_, z_):
    """a place of the screen lying flat (y, z above the desk) -> the same place when the screen is up: turned about the hinge line"""
    a, b = float(y_) - HY, float(z_) - HZ
    return HY + a * cos(A_) + b * sin(A_), HZ - a * sin(A_) + b * cos(A_)


y_, z_ = raised(SYR, SZT)
P.plane(
    "screen",
    (
        T["scr_case"].x0,
        ph(n2(y_), "TFRONT+TA", "rear upper edge of the raised screen", 0.8),
        ph(n2(z_), "TFRONT+TA", "the same edge above the desk", 0.8),
    ),
    LEAN,
    (T["scr_case"].w, T["scr_case"].h),
    "TFRONT+TA",
    "the raised touch screen at the 45 degree notch of its stand; its glass and its housing lie on this face",
    tol=0.8,
)
sc = lambda y_flat: n2(float(y_flat) - SYR)  # y of the screen lying flat -> distance down the face


def on_screen(part, id, x, y_flat, z_flat, **kw):
    place(part, id, None, None, n2(float(z_flat) - SZT), on="screen", uv=(n2(float(x) - SX0), sc(y_flat)), **kw)


on_screen(
    "screen_housing",
    "screen.housing",
    T["scr_case"].x,
    T["scr_case"].y,
    66.86,
    parent="case",
    note="z and lean are those of the raised screen at 45 degrees; lying flat its underside is at z 66.86 and its middle at y 38.62",
)
on_screen("screen_glass", "screen.glass", T["scr_glass"].x, T["scr_glass"].y, SZT - 1.1, parent="screen.housing")
P.put(
    "screen_area",
    "screen.touchscreen",
    None,
    "screen",
    "10.1 inch touch screen",
    on="screen",
    uv=(n2(float(T["scr_active"].x) - SX0), sc(T["scr_active"].y)),
    manual_ref="top 1",
    inside=True,
)
for s_, x_ in (("l", 290.6), ("r", 471.45)):
    on_screen("hinge_cover", f"screen.hinge_cover_{s_}", tr(x_, "middle", 0.8), HY + hby, HZ + hbz, parent="screen.housing")
on_screen("cable_cover", "screen.cable_cover", tr(381.25, "middle", 1), HY + cby, HZ + cbz, parent="screen.housing")
for s_, x_ in (("l", 316.9), ("r", 445.3)):
    on_screen("stand_pivot", f"screen.stand_pivot_{s_}", tr(x_, "middle", 0.6), 66.0, 66.45 - 2.6, parent="screen.housing")
PV = raised(66.0, 66.45)
FT_Y, FT_Z = 38.1, 65.5  # pivots of the stand and its foot between the teeth at y 34.1 and 41.7
ST = atan2(PV[1] - FT_Z, PV[0] - FT_Y)
SN = (0, -sin(ST), cos(ST))  # the stand leans back: its own height points up and to the rear
place(
    "stand_wire",
    "screen.stand",
    tr(381.15, "middle of both legs", 0.6),
    tr(n2((PV[0] + FT_Y) / 2 - 1.65 * SN[1]), "from the pivots to the notch", 1),
    tr(n2((PV[1] + FT_Z) / 2 - 1.65 * SN[2]), "from the pivots to the notch", 1),
    axis=SN,
    rot=180,
    parent="screen.housing",
    note="foot in the third notch from the hinge; the screen then leans 45 degrees",
)
for i, (a, b) in enumerate(SCRW):
    y_, z_ = raised(b, 66.86 + 1.2)
    place(
        "screw_screen",
        f"screw.screen_{i + 1}",
        u(a, "centre", 0.3),
        n2(y_),
        n2(z_),
        axis=(0, -sin(A_), -cos(A_)),
        parent="screen.housing",
    )

# ---- placement: decks ----------------------------------------------------------------------------------------------------
at = lambda s, dx=0.0: (T[s].x + dx, T[s].y)
PADC = ["#ffc94a", "#ff9440", "#c7b2ff", "#ff4b55", "#4fe06e", "#2fe0b4", "#33c9ee", "#36b2ff"]  # read on TDECK, HOT CUE mode
for s, dx, n, m in (("deck_left", 0.0, 1, 3), ("deck_right", DX, 2, 4)):
    q = lambda k: dict(manual_ref=f"top {k}")
    place("loop_light_ring", f"{s}.loop_ring", T["loop_ring"].x + dx, T["loop_ring"].y, H, parent=f"plate.{s}")
    P.put(
        "knob_loop",
        f"{s}.auto_loop",
        at("loop_ring", dx),
        s,
        "Auto loop: turn for the size, push for on",
        label="AUTO LOOP",
        sublabel="SIZE / MOVE",
        **q(57),
    )
    P.put(
        "key_round",
        f"{s}.slip",
        at("slip", dx),
        s,
        "Slip, hold for grid edit",
        cap_text="SLIP",
        sublabel="GRID EDIT",
        light=WHT,
        **q(40),
    )
    P.put("key_round", f"{s}.vinyl", at("vinyl", dx), s, "Vinyl mode", cap_text="VINYL", light=BLUE, **q(39))
    for id_, a, b, x_ in (
        ("loop_frame", "in", "out", (T["in"].x + T["out"].x) / 2),
        ("sync_frame", "sync", "lead", (T["sync"].x + T["lead"].x) / 2),
    ):
        place("key_frame", f"{s}.{id_}", x_ + dx, T[a].y, n2(SZT - 1.1), parent=f"plate.{s}")
    P.put(
        "key_well",
        f"{s}.loop_in",
        at("in", dx),
        s,
        "Loop in",
        cap_text="IN",
        group_label="MANUAL LOOP",
        light=WHT,
        inside=True,
        **q(58),
    )
    P.put("key_well", f"{s}.loop_out", at("out", dx), s, "Loop out", cap_text="OUT", light=WHT, inside=True, **q(58))
    P.put(
        "key_censor",
        f"{s}.censor",
        at("censor", dx),
        s,
        "Censor, with SHIFT reverse",
        cap_text="CENSOR",
        sublabel="REVERSE",
        light=BLUE,
        **q(41),
    )
    P.put(
        "key_stem",
        f"{s}.acapella",
        at("acapella", dx),
        s,
        "Acapella",
        cap_text="ACAPELLA",
        sublabel="STEM FX",
        light=WHT,
        **q(59),
    )
    P.put(
        "key_stem",
        f"{s}.instrumental",
        at("instrumental", dx),
        s,
        "Instrumental",
        cap_text="INSTRUMENTAL",
        sublabel="STEM FX",
        light=WHT,
        **q(60),
    )
    P.put("key_round", f"{s}.deck_a", at("deck_top", dx), s, f"Deck {n}", cap_text=str(n), sublabel="DECK", light=BLUE, **q(38))
    P.put("key_round", f"{s}.deck_b", at("deck_bot", dx), s, f"Deck {m}", cap_text=str(m), light=GREEN, **q(38))
    P.put("jog_rim", f"{s}.jog", (T["jog_outer"].x + dx, t(JY, "mean of outer circle and lens")), s, "Jog wheel", **q(37))
    for part, id_, z_ in (
        ("jog_light_ring", "jog_ring", 17.6),
        ("jog_platter", "jog_platter", 17.47),
        ("jog_lens", "jog_lens", 17.67),
    ):
        place(part, f"{s}.{id_}", T["jog_outer"].x + dx, t(JY, "as the jog"), r(n2(SZT + z_), "on the wheel"), parent=f"{s}.jog")
    place(
        "jog_display",
        f"{s}.jog_display",
        T["jog_outer"].x + dx,
        t(JY, "as the jog"),
        ph(
            n2(SZT + 12.7),
            "TA+TFRONT+TREAR",
            "its lit face is seen 13.7 above the plate, looking straight through the glass",
            0.4,
        ),
        parent=f"{s}.jog",
    )
    for a, w_, c_, j in (("skip", "Track skip", "skip", 42), ("jump", "Beat jump", "arc_arrow", 43)):
        for d_, e_, i_ in (("back", "back", "left"), ("fwd", "forward", "right")):
            P.put(
                "key_round",
                f"{s}.{a}_{d_}",
                at(f"{a}_{d_}", dx),
                s,
                f"{w_} {e_}",
                cap_icon=f"{c_}_{i_}" if a == "jump" else f"skip_{e_}",
                group_label=w_.upper(),
                light=WHT,
                **(dict(sublabel="JUMP SIZE") if (a, d_) == ("jump", "back") else {}),
                **q(j),
            )
    P.put("key_well", f"{s}.sync", at("sync", dx), s, "Sync", cap_text="SYNC", sublabel="OFF", light=BLUE, inside=True, **q(44))
    P.put("key_well", f"{s}.lead", at("lead", dx), s, "Lead", cap_text="LEAD", light=WHT, inside=True, **q(45))
    P.put("key_play", f"{s}.cue", at("cue", dx), s, "Cue", cap_text="CUE", light=WHT, **q(46))
    P.put(
        "key_play", f"{s}.play", at("play", dx), s, "Play / pause", cap_icon="play_pause", sublabel="STUTTER", light=BLUE, **q(47)
    )
    P.put("key_small", f"{s}.key_lock", at("keylock", dx), s, "Key lock", cap_icon="note", sublabel="RESET", light=BLUE, **q(48))
    place(
        "pitch_trough",
        f"{s}.pitch_trough",
        T["pitch_frame"].x + dx,
        T["pitch_frame"].y,
        n2(SZT - 2.9),
        parent=f"plate.{s}",
        note="z = its underside; the floor with the scale lies 1.9 below the plate",
    )
    place("stem_pitch", f"{s}.pitch_stem", T["pitch_slot"].x + dx, t(348.8, "middle position"), H, parent=f"{s}.pitch")
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        (T["pitch_slot"].x + dx, ph(348.9, "FLAT", "middle position", 0.4)),
        s,
        "Pitch fader",
        slot=dict(x=T["pitch_slot"].x + dx, y0=T["pitch_slot"].y0, y1=T["pitch_slot"].y1, w=T["pitch_slot"].w),
        **q(49),
    )
    P.put("led_pitch", f"{s}.pitch_light", at("pitch_led0", dx), s, "Pitch light", **q(49))
    P.put("led_arrow", f"{s}.pitch_arrow_rear", (WD["tri_top"].x + dx, WD["tri_top"].y), s, "Takeover arrow, rear", **q(49))
    P.put(
        "led_arrow",
        f"{s}.pitch_arrow_front",
        (WD["tri_bot"].x + dx, WD["tri_bot"].y),
        s,
        "Takeover arrow, front",
        rot_deg=180,
        **q(49),
    )
    P.put(
        "key_bend",
        f"{s}.bend_minus",
        at("bend_minus", dx),
        s,
        "Pitch bend minus",
        cap_text="−",
        group_label="PITCH BEND",
        sublabel="RANGE",
        **q(50),
    )
    P.put("key_bend", f"{s}.bend_plus", at("bend_plus", dx), s, "Pitch bend plus", cap_text="+", **q(50))
    P.put("key_shift", f"{s}.shift", (T["shift_ring"].x + dx, T["shift_ring"].y), s, "Shift", cap_text="SHIFT", **q(13))
    for k, w_, j in (("m_hotcue", "HOT CUE", 52), ("m_loop", "LOOP", 53), ("m_roll", "ROLL", 54), ("m_stems", "STEMS", 55)):
        P.put(
            "key_mode", f"{s}.mode_{k[2:]}", at(k, dx), s, f"Pad mode {w_}", cap_text=w_, light=BLUE if j == 52 else WHT, **q(j)
        )
    for k, w_, j in (("m_left", "arrow_left", "left"), ("m_right", "arrow_right", "right")):
        P.put("key_small", f"{s}.param_{j}", at(k, dx), s, f"Pad parameter {j}", cap_icon=w_, light=WHT, **q(56))
    place(
        "pad_frame",
        f"{s}.pad_frame",
        T["pad_well"].x + dx,
        T["pad_well"].y,
        n2(SZT - 1.2),
        parent=f"plate.{s}",
        note="z = its underside (est); its webs end 1.6 above the plate",
    )
    for i in range(1, 9):
        P.put("pad", f"{s}.pad{i}", at(f"pad{i}", dx), s, f"Pad {i}", photo_color=PADC[i - 1], inside=True, **q(51))
# ---- placement: mixer ----------------------------------------------------------------------------------------------------
for k, w_, j in (("source", "SOURCE", 2), ("browse_key", "BROWSE", 3), ("mixer_key", "MIXER", 4), ("menu", "MENU", 5)):
    P.put("key_menu", f"mixer.{w_.lower()}", T[k], "mixer", w_.title() + " page", cap_text=w_, light=WHT, manual_ref=f"top {j}")
nx, ny = T["nav_knob"].x, t(160.7, "mean of ring and knob")
place(
    "nav_base",
    "mixer.nav_base",
    T["nav_frame"].x,
    T["nav_frame"].y,
    n2(SZT - 0.95),
    parent="plate.mixer",
    note="z = its underside (est); its top is .95 above the plate",
)
place("browse_light_ring", "mixer.browse_ring", nx, ny, H, parent="mixer.nav_base")
P.put(
    "knob_browse", "mixer.browse_encoder", (nx, ny), "mixer", "Browse encoder: turn, push, tilt", inside=True, manual_ref="top 6"
)
for id_, part, a, b, w_, j, rot in (
    ("nav_back", "key_nav_a", 367.15, 149.5, "BACK", 7, 0),
    ("nav_load_prep", "key_nav_b", 394.85, 149.5, "LOAD PREP", 8, 0),
    ("nav_load_left", "key_nav_b", 367.15, 172.0, "LOAD", 9, 180),
    ("nav_load_right", "key_nav_a", 394.85, 172.0, "LOAD", 10, 180),
):
    P.put(
        part,
        f"mixer.{id_}",
        (t(a, "middle of its box", 0.4), t(b, "middle of its box", 0.4)),
        "mixer",
        w_.title() + (" to the left deck" if j == 9 else " to the right deck" if j == 10 else ""),
        cap_text=w_,
        light=BLUE if j > 8 else WHT,
        inside=True,
        manual_ref=f"top {j}",
        **(dict(rot_deg=rot) if rot else {}),
    )
P.put(
    "key_view",
    "mixer.view",
    T["view"],
    "mixer",
    "View, with SHIFT layout",
    cap_text="VIEW",
    sublabel="LAYOUT",
    manual_ref="top 11",
)
EQW = {"level": ("LEVEL", None, 14), "high": ("HIGH", "VOCAL", 15), "mid": ("MID", "MELODY", 15), "low": ("LOW", "DRUMS", 15)}
for c, x in CH.items():
    dx = x - CH[3]
    for k, (w_, w2, j) in EQW.items():
        P.put(
            "knob_level" if k == "level" else "knob_eq",
            f"mixer.{k}_{c}",
            T[f"{k}_{c}"],
            "mixer",
            f"{w_.title()}, channel {c}",
            label=w_,
            sublabel=w2,
            manual_ref=f"top {j}",
        )
    P.put(
        "knob_sweep",
        f"mixer.sweep_{c}",
        (T["ch_sweep"].x + dx, T["ch_sweep"].y),
        "mixer",
        f"Sweep FX, channel {c}",
        label="SWEEP FX",
        manual_ref="top 61",
    )
    P.put(
        "key_ch_cue",
        f"mixer.cue_{c}",
        (T["ch_cue"].x + dx, T["ch_cue"].y),
        "mixer",
        f"Headphone cue, channel {c}",
        cap_text="CUE",
        sublabel="STEM LEVEL",
        light=BLUE if c < 3 else GREEN,
        manual_ref="top 16",
    )
    place("stem_fader", f"mixer.fader_{c}_stem", T["ch_slot"].x + dx, t(386.83, "lowest position"), H, parent=f"mixer.fader_{c}")
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (T["ch_slot"].x + dx, ph(386.8, "FLAT", "lowest position, on the last line", 0.4)),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=T["ch_slot"].x + dx, y0=T["ch_slot"].y0, y1=T["ch_slot"].y1, w=T["ch_slot"].w),
        manual_ref="top 17",
    )
    mx = {3: 272.96, 1: 319.86, 2: 442.1, 4: 489.1}[c]
    P.put(
        "meter",
        f"mixer.meter_{c}",
        (t(mx, "column"), t(241.51, "middle")),
        "mixer",
        f"Level, channel {c}",
        leds=dict(count=10, pitch=7.18, y0=209.2, columns=[mx], w=1.8, d=4.92, colors=SEG, shape="rect"),
        manual_ref="top 21",
    )
for k, mx in (("l", 376.49), ("r", 385.54)):
    P.put(
        "meter",
        f"mixer.meter_main_{k}",
        (t(mx, "column"), t(241.51, "middle")),
        "mixer",
        "Main or zone level, " + ("left" if k == "l" else "right"),
        leds=dict(count=10, pitch=7.18, y0=209.2, columns=[mx], w=1.8, d=4.92, colors=SEG, shape="rect"),
        manual_ref="top 22",
    )
P.put("led_bus", "mixer.led_main", T["led_main"], "mixer", "Meters show MAIN", label="MAIN", manual_ref="top 22")
P.put("led_bus", "mixer.led_zone", T["led_zone"], "mixer", "Meters show ZONE", label="ZONE", manual_ref="top 22")
for k, w_ in (("filter", "FILTER"), ("noise", "NOISE"), ("wash", "WASH"), ("verb", "VERB")):
    P.put(
        "key_small",
        f"mixer.{k}",
        T[k],
        "mixer",
        f"Sweep FX: {w_.lower()}",
        cap_text=w_,
        group_label="SWEEP FX",
        light=BLUE,
        manual_ref="top 62",
    )
P.put("knob_eq", "mixer.phones_mix", T["hp_mix"], "mixer", "Headphones: cue mix", label="CUE MIX", manual_ref="top 18")
P.put("knob_eq", "mixer.phones_level", T["hp_level"], "mixer", "Headphones: level", label="LEVEL", manual_ref="top 19")
P.put(
    "key_small",
    "mixer.fader_fx_a",
    T["fader_a"],
    "mixer",
    "Fader FX A",
    cap_text="A",
    group_label="FADER FX",
    sublabel="SETUP",
    light=BLUE,
    manual_ref="top 63",
)
P.put("key_small", "mixer.fader_fx_b", T["fader_b"], "mixer", "Fader FX B", cap_text="B", light=BLUE, manual_ref="top 63")
place("stem_fader", "mixer.crossfader_stem", t(381.08, "middle position"), T["xf_slot"].y, H, rot=90, parent="mixer.crossfader")
XC = P.parts["fader_cap"]["size"]["cap"]
P.put(
    "fader_cap",
    "mixer.crossfader",
    (ph(381.08, "FLAT", "middle position", 0.4), T["xf_slot"].y),
    "mixer",
    "Crossfader",
    cap=dict(XC, w=XC["d"], d=XC["w"]),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=T["xf_slot"].y, x0=T["xf_slot"].x0, x1=T["xf_slot"].x1, w=T["xf_slot"].h),
    manual_ref="top 20",
)

# ---- placement: upper plates ---------------------------------------------------------------------------------------------
for i in (1, 2):
    dy = 0 if i == 1 else 28.71
    P.put(
        "key_ring",
        f"upper_left.mic{i}_on",
        T[f"mic{i}_on"],
        "upper_left",
        f"Microphone {i} on",
        label="ON",
        light=WHT,
        manual_ref="top 23",
    )
    P.put(
        "knob_level",
        f"upper_left.mic{i}_level",
        T[f"mic{i}_gain"],
        "upper_left",
        f"Microphone {i} level",
        label="LEVEL",
        manual_ref="top 24",
    )
    P.put(
        "knob_black",
        f"upper_left.mic{i}_low",
        T[f"mic{i}_low"],
        "upper_left",
        f"Microphone {i} low",
        label="LOW",
        manual_ref="top 25",
    )
    P.put(
        "knob_black",
        f"upper_left.mic{i}_high",
        T[f"mic{i}_high"],
        "upper_left",
        f"Microphone {i} high",
        label="HIGH",
        manual_ref="top 25",
    )
    P.put(
        "led_peak",
        f"upper_left.mic{i}_peak",
        (T["mic1_led"].x, T["mic1_led"].y + dy),
        "upper_left",
        f"Microphone {i} level light",
        manual_ref="top 24",
    )
P.put(
    "key_ring",
    "upper_left.talk_over",
    T["talkover"],
    "upper_left",
    "Talk over",
    label="TALK OVER",
    light=WHT,
    manual_ref="top 26",
)
P.put(
    "key_ring",
    "upper_left.mic_fx_on",
    T["micfx_on"],
    "upper_left",
    "Microphone FX on",
    label="MIC FX ON",
    light=BLUE,
    manual_ref="top 27",
)
P.put(
    "knob_black",
    "upper_left.mic_fx_amount",
    T["micfx_amount"],
    "upper_left",
    "Microphone FX amount",
    label="MIC FX AMOUNT",
    manual_ref="top 28",
)
for k in "abc":
    P.put(
        "key_small_light",
        f"upper_left.playlist_{k}",
        T[f"pl_{k}"],
        "upper_left",
        f"Playlist {k.upper()}",
        cap_text=k.upper(),
        group_label="PLAYLIST BANK",
        light=WHT,
        manual_ref="top 12",
    )
for i, s, dx, dfx, dv in ((1, "upper_left", 0.0, 0.0, 0.0), (2, "upper_right", FX, FX2, 400.14)):
    place(
        "key_frame",
        f"{s}.beats_frame",
        (T["beats_l"].x + T["beats_r"].x) / 2 + dx,
        T["beats_l"].y,
        n2(SZT - 1.1),
        parent=f"plate.{s}",
    )
    P.put(
        "key_well",
        f"{s}.beats_down",
        at("beats_l", dx),
        s,
        f"FX {i} beats down",
        cap_icon="arrow_left",
        label="BEATS",
        light=WHT,
        inside=True,
        manual_ref="top 67",
    )
    P.put(
        "key_well",
        f"{s}.beats_up",
        at("beats_r", dx),
        s,
        f"FX {i} beats up",
        cap_icon="arrow_right",
        light=WHT,
        inside=True,
        manual_ref="top 67",
    )
    P.put("knob_param", f"{s}.fx_parameter", at("param1", dx), s, f"FX {i} parameter", label="PARAMETER", manual_ref="top 68")
    P.put("knob_black", f"{s}.fx_amount", at("amount1", dx), s, f"FX {i} amount", label="AMOUNT", manual_ref="top 69")
    for k in "ab":
        P.put(
            "key_small_light",
            f"{s}.favorite_{k}",
            (T[f"fav_{k}"].x + dv - (0.23 if i == 2 else 0), T[f"fav_{k}"].y),
            s,
            f"Favorite FX {k.upper()}",
            cap_text=k.upper(),
            group_label="FAVORITE FX",
            sublabel="SAVE",
            light=BLUE,
            manual_ref="top 66",
        )
    place(
        "fx_well",
        f"{s}.fx_well",
        T["fx1_frame"].x + dfx,
        T["fx1_frame"].y,
        n2(SZT - 22.0),
        parent=f"plate.{s}",
        note="z = its underside (est); its rim is level with the plate",
    )
    P.put(
        "fx_lever",
        f"{s}.fx_lever",
        (T["fx1_well"].x + dfx, ph(88.2, "FLAT", "middle position", 0.4)),
        s,
        f"Main FX {i} lever",
        side_label="LOCK / FX ON",
        label=f"MAIN FX {i}",
        inside=True,
        manual_ref="top 64",
    )
    place(
        "led_fx",
        f"{s}.fx_light",
        ph(n2(217.77 + dfx), "I07+DET1", "in the middle of the well", 0.6),
        ph(98.2, "I07+DET1", "in front of the lever", 1.0),
        ph(n2(SZT - 4.0), "I07+DET1", "on the curved floor", 0.8),
        parent=f"{s}.fx_well",
    )
    P.put(
        "key_select",
        f"{s}.fx_select",
        at("fx1_select", dfx),
        s,
        f"Main FX {i} select",
        cap_text="SELECT",
        light=WHT,
        manual_ref="top 65",
    )
P.put(
    "knob_main", "upper_right.main_level", T["main_level"], "upper_right", "Main level", label="MAIN LEVEL", manual_ref="top 29"
)
P.put(
    "key_ring",
    "upper_right.anti_feedback",
    T["antifb"],
    "upper_right",
    "Anti-feedback",
    label="ANTI-FEEDBACK",
    light=WHT,
    manual_ref="top 30",
)
P.put(
    "key_ring",
    "upper_right.equalizer",
    T["eq_btn"],
    "upper_right",
    "Equalizer",
    label="EQUALIZER",
    light=WHT,
    manual_ref="top 31",
)
P.put(
    "knob_black",
    "upper_right.zone_level",
    T["zone_level"],
    "upper_right",
    "Zone level",
    label="LEVEL",
    group_label="ZONE",
    manual_ref="top 32",
)
P.put("key_ring", "upper_right.zone_cue", T["zone_cue"], "upper_right", "Zone cue", label="CUE", light=WHT, manual_ref="top 33")
P.put(
    "knob_black",
    "upper_right.booth_level",
    T["booth_level"],
    "upper_right",
    "Booth level",
    label="LEVEL",
    group_label="BOOTH",
    manual_ref="top 34",
)
place(
    "cover_sd",
    "upper_right.sd_cover",
    T["sd_in"].x,
    T["sd_in"].y,
    n2(SZT - 2.2),
    parent="plate.upper_right",
    note="opens to the rear: the tab is at its front end; z = floor of the finger hollow (est)",
)
place("cover_usb1", "upper_right.usb1_cover", T["usb1"].x, T["usb1"].y, n2(SZT - 1.0), parent="plate.upper_right")
place("cover_usb2", "upper_right.usb2_cover", T["usb2"].x, T["usb2"].y, n2(SZT - 1.0), parent="plate.upper_right")
for part, id_, q in (
    ("sd_slot_top", "sd_slot", "sd_in"),
    ("usb_a_top", "usb1_socket", "usb1_in"),
    ("usb_c_top", "usb2_socket", "usb2_in"),
):
    place(
        part,
        f"upper_right.{id_}",
        T[q].x,
        T[q].y,
        est(n2(SZT - 4.5), "just under its cover; no picture shows the cover open", 2),
        parent="plate.upper_right",
        note="hidden under its cover",
    )
P.put("led_media", "upper_right.usb1_led", T["usb1_led"], "upper_right", "USB 1 light", label="USB 1", manual_ref="top 36")
P.put("led_media", "upper_right.usb2_led", T["usb2_led"], "upper_right", "USB 2 light", label="USB 2", manual_ref="top 36")
P.put("led_media", "upper_right.sd_led", T["sd_led"], "upper_right", "SD light", label="SD", manual_ref="top 35")
# ---- placement: rear, front, underside -----------------------------------------------------------------------------------
rr = lambda part, id, p_, name, j=None, face_y=SPY, **kw: P.put(
    part,
    id,
    (r(p_[0], "centre"), r(p_[1], "centre")),
    "rear",
    name,
    face="rear",
    face_y=face_y,
    **(dict(manual_ref=f"rear {j}") if j else {}),
    **kw,
)
for i, p_ in enumerate(COMBO, 1):
    rr("combo", f"rear.input_{i}", p_, f"Microphone / instrument {i}", 1, label=str(i))
for n, x, dz in zip(
    ("input_1_switch", "input_3_switch", "input_4_switch", "main_switch"),
    SWX,
    ("INSTRUMENT / MIC", "LINE / PHONO", "LINE / PHONO", "STEREO / MONO"),
):
    rr("slide_switch", f"rear.{n}", (x, SWZ), dz.title(), {"input_1_switch": 2, "main_switch": 7}.get(n, 4), side_label=dz)
rr("ground", "rear.ground", GND, "Ground terminal", 5)
for (n, j, w_), x in zip((("input_3", 3, "Input 3"), ("input_4", 3, "Input 4"), ("main_rca", 6, "Main out")), RCAX):
    rr("rca_white", f"rear.{n}_l", (x, RCAZ[0]), f"{w_}, left", j, label="L")
    rr("rca_red", f"rear.{n}_r", (x, RCAZ[1]), f"{w_}, right", j, label="R")
for (n, j, w_), p_ in zip(
    (
        ("main_l", 8, "Main out, left"),
        ("main_r", 8, "Main out, right"),
        ("booth_l", 9, "Booth out, left"),
        ("booth_r", 9, "Booth out, right"),
        ("zone_l", 10, "Zone out, left"),
        ("zone_r", 10, "Zone out, right"),
    ),
    XLRM,
):
    rr("xlr_m", f"rear.{n}", p_, w_, j, label="L" if n.endswith("l") else "R")
rr("xlr_f", "rear.lighting", XLRF, "Lighting out", 11, label="LIGHTING")
rr("usb_a", "rear.usb3", USBA, "USB 3, media or control", 12, label="3", sublabel="MEDIA / CONTROL")
rr("usb_c", "rear.usb_computer", USBC, "USB, media or computer", 13, sublabel="MEDIA / COMPUTER")
rr("usb_c_lock", "rear.usb_lock_hole", USBL, "Threaded hole for a locking plug")
rr("iec", "rear.mains", IEC, "Mains inlet", 15, sublabel="AC IN")
rr("vent_field", "rear.vent", VENT, "Vent", 14)
rr("power_key", "rear.power", (719.5, 55.5), "Power", 16, face_y=0, label="POWER")
rr("lock_slot", "rear.lock", (740.73, 55.575), "Security slot", 17, face_y=0)
for w_, part, L, y_ in (
    ("socket", "screw_socket", SR, SPY),
    ("rca", "screw_rca", SRCA, SPY),
    ("panel", "screw_panel", SPAN, SPY),
    ("mains", "screw_iec", [(620.59, 30.71), (660.52, 30.71)], SPY - 2.5),
):
    for i, (a, b) in enumerate(L):
        place(
            part,
            f"screw.{w_}_{i + 1}",
            r(a, "centre"),
            n2(y_),
            r(b, "centre"),
            face="rear",
            parent="rear.mains" if w_ == "mains" else "rear.panel",
        )
place("screw_silver", "screw.earth", r(665.04, "centre"), SPY, r(18.29, "centre"), face="rear", parent="rear.panel")
P.put(
    "jack_635",
    "front.phones_635",
    (f(54.5, "centre"), f(56.79, "centre; the front drawing times 1.0056")),
    "front",
    "Headphones 6.35 mm",
    face="front",
    label="HEADPHONES",
    manual_ref="front 1",
)
P.put(
    "jack_35",
    "front.phones_35",
    (f(74.7, "centre"), f(52.68, "centre; the front drawing times 1.0056")),
    "front",
    "Headphones 3.5 mm",
    face="front",
    manual_ref="front 1",
)
for n, x in (("l", 43.5), ("r", 718.15)):
    for m, y in (("rear", 43.0), ("front", 397.5)):
        place("foot", f"foot.{m}_{n}", u(x, "centre", 0.3), u(y, "centre", 0.3), r(1.4, "where its pad ends"), parent="case")
        place("foot_pad", f"foot.{m}_{n}_pad", u(x, "as the foot", 0.3), u(y, "as the foot", 0.3), 0, parent=f"foot.{m}_{n}")
for m, x, y in (("rear", 381.27, 72.0), ("front", 381.02, 270.0)):
    place("foot_pad", f"foot.middle_{m}", u(x, "centre"), u(y, "centre"), r(0.53, "its underside"), parent="tub")
bot = lambda part, id, x, y, z_, parent="tub", **kw: place(
    part, id, u(x, "centre"), u(y, "centre"), z_, face="bottom", parent=parent, **kw
)
bot("drive_lid", "drive_lid", LX, LY, n2(UF + 1.5))
for i, (a, b) in enumerate(((606.18, 207.72), (513.32, 207.74), (606.02, 290.78), (513.24, 290.80))):
    bot("screw_cover", f"screw.lid_{i + 1}", a, b, n2(UF + 0.95), "drive_lid")
for i in range(9):
    bot("screw_floor", f"screw.floor_{i + 1}", n2(380.94 + 66.14 * (i - 4)), 11.9, n2(UF + 0.95))
for i, (a, b) in enumerate(FHOLE):
    bot(
        "screw_deep",
        f"screw.case_{i + 1}",
        a,
        b,
        est(n2(39.99 + 9.0), "on the floor of its hole; how deep that lies is a guess", 5),
    )
for i, (a, b) in enumerate(DHOLE):
    bot(
        "screw_deep",
        f"screw.floor_deep_{i + 1}",
        a,
        b,
        est(n2(UF + 10.0), "on the floor of its hole; how deep that lies is a guess", 5),
    )
for i, (a, b) in enumerate(((608.70, 174.20), (614.83, 319.37), (133.70, 170.71), (198.85, 283.08))):
    bot("screw_small", f"screw.floor_small_{i + 1}", a, b, n2(UF + 0.95))
for i, (a, b) in enumerate(((692.80, 283.60), (66.17, 277.81))):
    bot("screw_small", f"screw.case_small_{i + 1}", a, b, n2(39.99 + 0.95))
bot("bottom_ribs", "ribs.right", 737.95, 222.8, r(39.99, "underside of the bottom plate"))
bot("bottom_ribs", "ribs.left", 23.9, 222.8, r(39.99, "underside of the bottom plate"))
for id_, a, b in (("rating", 381.35, 160.13), ("test_mark", 329.0, 165.0), ("barcode", 381.2, 199.5), ("radio", 406.85, 217.3)):
    bot(f"label_{id_}", f"label.{id_}", a, b, UF)
plate_shapes()

# ---- printing on top -----------------------------------------------------------------------------------------------------
BLK, LGT, BOX, INK = (
    "#141414",
    "#cfcfcf",
    "#c2c2c2",
    0.02,
)  # print on the light plates, print on the black plates, label boxes; INK = the print stands this much above the plates
FLOOR = -1.9  # the pitch scale lies on the floor of its trough
rc = lambda L: [round(float(v), 2) for v in L]


def say(txt, x0, y0, x1, y1, src="TOP", color=LGT, face="top", size=None, **k):
    if face == "top" and not k.get("on"):
        k.setdefault("level", INK)
    P.text(txt, rc((x0, y0, x1, y1)), src, face=face, color=color, **({"size_mm": round(float(size), 2)} if size else {}), **k)


def word(txt, id, dx=0.0, dy=0.0, color=LGT, **k):
    q = WD[id]
    say(txt, q.x0 + dx, q.y0 + dy, q.x1 + dx, q.y1 + dy, color=color, **k)


def mark(kind, rect, src="TOP", **k):
    if k.get("face", "top") == "top" and not k.get("on"):
        k.setdefault("level", INK)
    P.print(kind, rc(rect), src, **k)


TAGW = {
    "REMOVE": 12.1,
    "MOVE": 9.9,
    "REVERSE": 15.1,
    "STEM FX": 14.4,
    "JUMP SIZE": 17.8,
    "OFF": 6.3,
    "STUTTER": 15.1,
    "RESET": 10.3,
    "RANGE": 11.7,
    "STEM LEVEL": 19.6,
    "LAYOUT": 12.7,
}  # width of the words, read on the drawing and on the straight picture


def tag(txt, id, dx=0.0, dy=0.0, fill=BOX, ink="#1c1c1c", **k):
    """a small filled box with a word in it (second use of the key with SHIFT); the word is a print of its own so that it gets its true size"""
    q = WD[id]
    mark(
        "printed_box",
        (q.x0 + dx, q.y0 + dy, q.x1 + dx, q.y1 + dy),
        color=fill,
        corner_r=0.4,
        note=f"box of the word {txt}: second use of the key with SHIFT",
        **k,
    )
    cx, cy = (float(q.x0) + float(q.x1)) / 2 + dx, (float(q.y0) + float(q.y1)) / 2 + dy
    say(txt, cx - TAGW[txt] / 2, cy - 0.975, cx + TAGW[txt] / 2, cy + 0.975, color=ink, bold=True)


def line(x0, y0, x1, y1, w=0.6, color=LGT, src="TOP", **k):
    e = w / 2
    mark(
        "printed_line",
        (
            min(x0, x1) - (e if x0 == x1 else 0),
            min(y0, y1) - (e if y0 == y1 else 0),
            max(x0, x1) + (e if x0 == x1 else 0),
            max(y0, y1) + (e if y0 == y1 else 0),
        ),
        src,
        points=[rc((x0, y0)), rc((x1, y1))],
        line_mm=w,
        color=color,
        **k,
    )


def dots(cx, cy, pts, d=1.1, color=LGT, src="TOP", **k):
    Q = [rc((float(cx) + a, float(cy) + b)) for a, b in pts]
    mark(
        "printed_dots",
        (min(a for a, b in Q) - d / 2, min(b for a, b in Q) - d / 2, max(a for a, b in Q) + d / 2, max(b for a, b in Q) + d / 2),
        src,
        points=Q,
        dot_mm=d,
        color=color,
        **k,
    )


def ring0(cx, cy, color=BLK):
    mark(
        "printed_arc",
        (float(cx) - 0.85, float(cy) - 0.85, float(cx) + 0.85, float(cy) + 0.85),
        centre=rc((cx, cy)),
        arcs=[dict(a0=-180, a1=180)],
        r_outer=0.85,
        w_centre=0.4,
        w_ends=0.4,
        color=color,
        note="small open ring: the 0 dB mark of the scale",
    )


def strokes(L, w, src="TOP", color=LGT, **k):
    mark(
        "printed_lines",
        (
            min(min(a, c) for a, b, c, d in L),
            min(min(b, d) for a, b, c, d in L),
            max(max(a, c) for a, b, c, d in L),
            max(max(b, d) for a, b, c, d in L),
        ),
        src,
        points=[rc(q) for q in L],
        line_mm=w,
        color=color,
        **k,
    )


END, TOPDOT = [(-4.55, 8.0), (4.55, 8.0)], [(0, -9.2)]
# upper left plate
for i, dy in ((1, 0.0), (2, 28.71)):
    say(f"MIC {i}", 14.95, 7.13 + dy, 29.33 if i == 1 else 30.22, 10.77 + dy, color=BLK, bold=True)
    word("ON", "on2", dy=dy - 28.71, color=BLK)
    for k, cx, a, b in (("level2", 50.81, "LEVEL", "+20"), ("low2", 82.93, "LOW", "+15"), ("high2", 115.06, "HIGH", "+15")):
        word(a, k, dy=dy - 28.71, color=BLK, bold=True)
        off = cx - 50.81
        q = WD["inf2"]
        say("-∞", q.x0 + off, q.y0 + dy - 28.71, q.x1 + off, q.y1 + dy - 28.71, color=BLK)
        q = WD["p20"] if a == "LEVEL" else WD["p15"]
        off = 0 if a != "HIGH" else 32.13
        say(b, q.x0 + off, q.y0 + dy - 28.71, q.x1 + off, q.y1 + dy - 28.71, color=BLK)
        dots(cx, 18.53 + dy, END + (TOPDOT if a != "LEVEL" else []), color=BLK)
    for a, b in ((60.1, 73.9), (92.2, 106.1)):
        line(a, 18.55 + dy, b, 18.55 + dy, 0.6, BLK)
for a, b in (
    ("TALK OVER", "talk"),
    ("MIC FX ON", "micfxon"),
    ("MIN", "min_a"),
    ("MAX", "max_a"),
    ("MIC FX", "micfx"),
    ("AMOUNT", "amount_a"),
):
    word(a, b, color=BLK, bold=b in ("micfx", "amount_a"))
dots(169.1, 32.88, END, color=BLK)
word("PLAYLIST BANK", "plbank", color=BLK, bold=True)
word("– SAVE", "save1", color=BLK, note="dash: hold the key")
tag("REMOVE", "rem1", fill="#1c1c1c", ink="#d8d2ca")
P.brand([159.4, 8.5, 190.7, 15.9], "TOP", "software partner logo")
word("MAIN FX 1", "mainfx1", color=BLK, bold=True)
word("MAIN FX 2", "mainfx2", color=BLK, bold=True)
P.brand([512.5, 7.5, 575.9, 17.0], "TOP", "software logo")


def bracket(q, dx=0.0):  # the bracket is open where the keys stand
    x0, x1, y0, y1 = float(q.x0) + dx, float(q.x1) + dx, float(q.y0), float(q.y1)
    for a, b in ((x0, 1), (x1, -1)):
        mark(
            "printed_path",
            (min(a, a + 3 * b), y0, max(a, a + 3 * b), y1),
            points=[rc(p_) for p_ in ((a + 3 * b, y0), (a + b, y0), (a, y0 + 1), (a, y1 - 1), (a + b, y1), (a + 3 * b, y1))],
            line_mm=0.5,
            color=BLK,
            note="half of the bracket that ties the keys together",
        )


bracket(T["pl_frame"])
bracket(T["fav_frame"])
bracket(T["fav_frame"], 400.14)
for dx in (0.0, 400.14):
    word("FAVORITE FX", "favfx", dx, color=BLK, bold=True)
    word("– SAVE", "save2", dx, color=BLK, note="dash: hold the key")
    tag("REMOVE", "rem2", dx, fill="#1c1c1c", ink="#d8d2ca")
for dx in (0.0, 278.92):
    word("LOCK", "lock1", dx, color=BLK)
    word("FX ON", "fxon1", dx, color=BLK)
line(6.8, 65.62, 197.2, 65.62, 0.66, BLK)
line(564.8, 65.62, 755.2, 65.62, 0.66, BLK)
for dx in (-FX, 0.0):
    word("BEATS", "beats", dx, color=BLK, bold=True)
    word("PARAMETER", "param", dx, color=BLK, bold=True)
    word("AMOUNT", "amount_b", dx, color=BLK, bold=True)
    q = WD["min_b"]
    say("MIN", q.x0 + dx + FX, q.y0, q.x1 + dx + FX, q.y1, color=BLK)
    word("MAX", "max_b", dx, color=BLK, size=1.45)
    dots(737.15 + dx, 79.4, END + TOPDOT, color=BLK)
# upper right plate
for a, b in (
    ("MAIN LEVEL", "mainlevel"),
    ("ANTI-FEEDBACK", "antifb"),
    ("EQUALIZER", "equal"),
    ("ZONE", "zone"),
    ("CUE", "zcue"),
    ("LEVEL", "zlevel"),
    ("BOOTH", "booth"),
    ("LEVEL", "blevel"),
    ("USB 1", "usb1"),
    ("USB 2", "usb2"),
    ("-∞", "inf_m"),
    ("+10", "p10_m"),
    ("+10", "p10_z"),
):
    word(a, b, color=BLK, bold=b in ("mainlevel", "zone", "booth", "zlevel", "blevel", "zcue"))
q = WD["p10_z"]
say("+10", q.x0 + 48.97, q.y0, q.x1 + 48.97, q.y1, color=BLK)
say("-∞", 599.9, 41.1, 603.6, 42.4, color=BLK)
say("-∞", 648.87, 41.1, 652.57, 42.4, color=BLK)
dots(544.29, 32.91, [(-5.75, 10.0), (5.75, 10.0)], color=BLK)
dots(609.74, 32.9, END, color=BLK)
dots(658.71, 32.91, END, color=BLK)
ring0(550.08, 22.91)
ring0(614.35, 24.98)
ring0(663.3, 24.96)
for k in ("zl1", "zl2"):
    q = WD[k]
    line(float(q.x0), 16.57, float(q.x1), 16.57, 0.66, BLK)
line(618.4, 32.9, 628.3, 32.9, 0.6, BLK)
mark(
    "printed_icon",
    (703.9, 58.58, 707.1, 61.31),
    icon="sd card",
    outline=[[704.3, 58.58], [706.2, 58.58], [707.1, 59.4], [707.1, 61.31], [703.9, 61.31], [703.9, 59.0]],
    color=BLK,
)
say("SD", 708.0, 58.75, 711.94, 61.1, color=BLK)
P.brand([33.6, 107.7, 115.8, 113.5], "TOP", "maker name on the left name strip")
P.brand([658.0, 107.7, 723.2, 113.45], "TOP", "model name on the right name strip")
# decks
for s, dx in (("deck_left", 0.0), ("deck_right", DX)):
    for a, b in (
        ("• AUTO LOOP", "autoloop"),
        ("SIZE /", "size"),
        ("MANUAL LOOP", "manloop"),
        ("– GRID EDIT", "grid"),
        ("DECK", "deck"),
        ("TRACK SKIP", "trackskip"),
        ("BEAT JUMP", "beatjump"),
        ("PITCH BEND", "pbend"),
    ):
        word(a, b, dx, bold=b != "grid")
    for a, b in (
        ("MOVE", "move"),
        ("REVERSE", "reverse"),
        ("STEM FX", "stem1"),
        ("STEM FX", "stem2"),
        ("JUMP SIZE", "jumpsize"),
        ("OFF", "off"),
        ("STUTTER", "stutter"),
        ("RESET", "reset"),
        ("RANGE", "range"),
    ):
        tag(a, b, dx)
    for k, r_ in (("stem_frame", 1.3), ("deck_frame", 1.6)):
        q = T[k]
        mark("printed_frame", (q.x0 + dx, q.y0, q.x1 + dx, q.y1), line_mm=0.45, corner_r=r_, color=LGT)
    q = T["shift_ring"]
    mark(
        "printed_frame",
        (q.x - 9.72 + dx, q.y - 4.65, q.x + 9.72 + dx, q.y + 4.65),
        "TDECK+HR",
        line_mm=1.25,
        corner_r=1.2,
        color=BOX,
        note="light grey frame round the SHIFT key, 20.7 x 10.55 mm outside",
    )
    line(231.35 + dx, 304.48, 233.25 + dx, 304.48, 0.45, note="minus sign")
    say("+", 231.35 + dx, 392.55, 233.25 + dx, 394.45)
    for k, a, m in (("cue_print", "cue", WHT), ("play_print", "play", BLUE)):
        q = T[k]
        mark(
            "printed_frame",
            (q.x0 + dx, q.y0, q.x1 + dx, q.y1),
            on=f"{s}.{a}",
            line_mm=0.6,
            corner_r=0.2,
            color=m,
            note="on the key itself; it lights",
        )
    Y_ = [298.95 + 4.5295 * i for i in range(23)]
    SL = T["pitch_slot"].x + dx
    strokes(
        [
            (a, y_, b, y_)
            for i, y_ in enumerate(Y_)
            if i not in (0, 11, 22)
            for a, b in ((237.3 + dx, SL - 1.4), (SL + 1.4, 256.8 + dx))
        ],
        0.4,
        level=FLOOR,
        note="pitch scale on the floor of the trough, cut by the slot; the middle line and the two ends are thicker",
    )
    strokes(
        [(a, Y_[i], b, Y_[i]) for i in (0, 11, 22) for a, b in ((237.3 + dx, SL - 1.4), (SL + 1.4, 256.8 + dx))],
        0.8,
        level=FLOOR,
        note="first, middle and last line of the pitch scale",
    )
# mixer
for x in CH.values():
    dx = x - CH[3]
    cx = 287.2 + dx
    word("MIN", "c_min", dx)
    word("MAX", "c_max", dx)
    word("LEVEL", "c_level", dx, bold=True)
    dots(cx, 170.23, END)
    for k, a, b, y in (
        ("c_high", "HIGH", "VOCAL", 199.63),
        ("c_mid", "MID", "MELODY", 229.05),
        ("c_low", "LOW", "DRUMS", 258.47),
    ):
        w = WD[k]
        cut = {"c_high": 7.6, "c_mid": 6.1, "c_low": 7.6}[k]
        say(a, w.x0 + dx, w.y0, w.x0 + dx + cut, w.y1, bold=True)
        say("/ " + b, w.x0 + dx + cut + 0.8, w.y0, w.x1 + dx, w.y1, bold=False)
        say("-24/-∞", 276.5 + dx, y + 8.3, 284.5 + dx, y + 10.35, size=1.5)
        say("+6", 292.0 + dx, y + 8.3, 294.8 + dx, y + 10.0, size=1.6)
        dots(cx, y, END + TOPDOT)
    mark(
        "printed_arc",
        (cx - 10.9, 280.98, cx + 10.9, 302.6),
        centre=rc((cx, 291.88)),
        arcs=[dict(a0=-150, a1=-7), dict(a0=7, a1=150)],
        r_outer=10.9,
        w_centre=0.4,
        w_ends=0.4,
        color=LGT,
        arrow="a small arrow head at both lower ends",
    )
    mark("printed_frame", (276.37 + dx, 304.1, 297.81 + dx, 308.05), line_mm=0.35, corner_r=0.5, color=LGT)
    say("SWEEP FX", 278.6 + dx, 304.95, 295.6 + dx, 307.2, bold=True)
    tag("STEM LEVEL", "c_stem", dx)
    Y_ = [341.94 + 4.489 * i for i in range(11)]
    a0, a1, b0, b1 = 273.9 + dx, 284.75 + dx, 289.6 + dx, 300.7 + dx
    strokes(
        [q for y_ in Y_[1:-1] for q in ((a0, y_, a1, y_), (b0, y_, b1, y_))], 0.4, note="channel fader scale, cut by the slot"
    )
    strokes(
        [q for y_ in (Y_[0], Y_[-1]) for q in ((a0, y_, a1, y_), (b0, y_, b1, y_))],
        0.8,
        note="first and last line of the channel fader scale",
    )
for n, k in ((3, "n3"), (1, "n1"), (2, "n2"), (4, "n4")):
    word(str(n), k, bold=True)
for a, b in (
    ("MAIN", "l_main"),
    ("ZONE", "l_zone"),
    ("dB", "db"),
    ("HEADPHONES", "hp"),
    ("CUE MIX", "cuemix"),
    ("MAIN", "hp_main"),
    ("CUE", "hp_cue"),
    ("LEVEL", "hp_lev"),
    ("+10", "hp_p10"),
    ("-∞", "hp_inf"),
    ("FADER FX", "faderfx"),
    ("A", "xa"),
    ("B", "xb"),
):
    word(a, b, bold=b in ("hp", "cuemix", "hp_lev", "faderfx", "xa", "xb"))
for i, a in enumerate(("+10", "+8", "+6", "+2", "0", "-2", "-4", "-6", "-20", "-30")):
    y, w = 209.2 + 7.18 * i, {"+10": 3.7, "0": 1.4, "-20": 4.2, "-30": 4.3}.get(a, 3.1)
    for cx in (371.7, 390.4):
        say(a, cx - w / 2, y - 0.82, cx + w / 2, y + 0.82, size=1.64)
mark(
    "printed_path",
    (362.5, 201.4, 367.7, 209.5),
    points=[[362.7, 201.4], [362.7, 209.3], [367.7, 209.3]],
    line_mm=0.35,
    color=LGT,
    note="leads from MAIN to the +10 line",
)
mark(
    "printed_path",
    (394.5, 201.4, 399.7, 209.5),
    points=[[399.5, 201.4], [399.5, 209.3], [394.5, 209.3]],
    line_mm=0.35,
    color=LGT,
    note="leads from ZONE to the +10 line",
)
mark(
    "printed_box",
    (373.4, 200.1, 388.8, 203.7),
    color=BOX,
    corner_r=0.4,
    note="box of the word LAYOUT: second use of the key with SHIFT",
)
say("LAYOUT", 381.1 - TAGW["LAYOUT"] / 2, 200.925, 381.1 + TAGW["LAYOUT"] / 2, 202.875, color="#1c1c1c", bold=True)
q = T["fx_box"]
mark("printed_frame", q.rect, line_mm=0.35, corner_r=0.4, color=LGT)
say("SWEEP FX", 372.2, 294.45, 389.8, 296.85, bold=True)
q = T["hp_frame"]
mark(
    "printed_frame",
    q.rect,
    line_mm=0.4,
    corner_r=2.0,
    color=LGT,
    gaps_top=[[366.6, 395.4]],
    note="the word HEADPHONES breaks its upper line",
)
dots(381.04, 330.8, END + TOPDOT)
dots(381.05, 358.51, END)
for k in ("ffl", "ffr"):
    q = WD[k]
    line(float(q.x0), 381.18, float(q.x1), 381.18, 0.5)
say("– SETUP", 372.8, 396.6, 387.2, 398.9, note="dash: hold both keys (est)")
X_ = [358.63 + 4.491 * i for i in range(11)]
strokes(
    [q for x_ in X_[1:-1] for q in ((x_, 414.4, x_, 421.55), (x_, 426.35, x_, 433.4))],
    0.4,
    note="crossfader scale, cut by the slot",
)
strokes(
    [q for x_ in (X_[0], X_[-1]) for q in ((x_, 414.4, x_, 421.55), (x_, 426.35, x_, 433.4))],
    0.8,
    note="first and last line of the crossfader scale",
)

# ---- printing on rear and front (x as on the top, z from the desk) -------------------------------------------------------
GR = "#c9c9c9"


def rs(txt, x0, x1, z0, z1, **k):
    say(txt, x0, z0, x1, z1, "REAR_D", color=k.pop("color", GR), face="rear", **k)


for a, *b in (
    ("POWER", 714.05, 725.42, 70.62, 72.72),
    ("AC IN: 100V-240V~", 635.73, 660.84, 12.6, 14.44),
    ("50/60Hz 1.5A", 639.49, 656.91, 9.98, 11.81),
    ("LOCKING", 621.12, 632.58, 12.69, 14.79),
    ("CONNECTOR", 613.5, 633.54, 9.45, 11.64),
    ("MEDIA /", 572.9, 582.79, 13.65, 15.66),
    ("COMPUTER", 568.88, 584.89, 10.41, 12.51),
    ("MEDIA /", 554.7, 564.41, 13.65, 15.66),
    ("CONTROL", 551.02, 566.25, 10.41, 12.51),
    ("3", 557.94, 559.69, 29.58, 31.85),
    ("4", 251.4, 253.42, 37.8, 40.16),
    ("3", 230.45, 232.2, 37.8, 40.16),
    ("2", 170.2, 172.04, 33.78, 36.23),
    ("1", 122.95, 124.0, 33.78, 36.31),
    ("STEREO", 287.37, 296.64, 23.71, 25.64),
    ("MONO", 288.3, 295.8, 12.34, 14.26),
    ("LINE", 256.74, 261.64, 23.71, 25.64),
    ("PHONO", 255.34, 263.39, 12.34, 14.26),
    ("LINE", 206.34, 211.33, 23.71, 25.64),
    ("PHONO", 204.59, 212.9, 12.34, 14.26),
    ("INSTRUMENT", 153.57, 168.89, 23.71, 25.64),
    ("MIC", 159.17, 163.37, 12.34, 14.26),
    ("(UNBALANCED)", 279.4, 298.6, 38.75, 41.0),
    ("(BALANCED)", 318.0, 334.0, 38.75, 41.0),
):
    rs(a, *b)
for x in (301.5, 356.41, 411.23):
    rs("L", x - 0.8, x + 0.8, 33.78, 36.14)
for x in (329.98, 384.81, 439.7):
    rs("R", x - 1.1, x + 1.1, 33.78, 36.14)
for x in (269.87, 237.0, 216.18):
    rs("L", x - 0.85, x + 0.85, 31.85, 34.04)
    rs("R", x - 1.05, x + 1.05, 17.76, 20.04)
for x0, x1, a, b0, b1 in (
    (463.36, 491.9, "LIGHTING", 475.6, 488.6),
    (408.13, 462.56, "ZONE OUT", 426.0, 444.5),
    (353.44, 407.43, "BOOTH OUT", 370.5, 390.5),
    (267.5, 352.74, "MAIN OUT", 300.5, 319.5),
    (201.53, 266.81, "INPUT", 229.0, 239.5),
    (120.06, 200.83, "MICROPHONE / INSTRUMENT", 127.8, 193.0),
):
    P.print(
        "printed_box",
        [x0, 7.96, x1, 11.55],
        "REAR_D",
        face="rear",
        text=a,
        text_rect=[b0, 8.27, b1, 11.24],
        text_mm=2.97,
        color="#d3d3d3",
        text_color="#1a1a1a",
        corner_r=0,
        note="light bar under a group of sockets, dark letters",
    )
for x in (119.7, 201.2, 267.2, 353.1, 407.8, 462.9, 492.8):
    P.print(
        "printed_dots",
        [x - 0.2, 12.0, x + 0.2, 40.0],
        "REAR_D",
        face="rear",
        points=[[x, round(12.0 + 0.7 * i, 2)] for i in range(41)],
        dot_mm=0.4,
        color=GR,
        note="row of fine dots between two groups",
    )
for x in (151.7, 234.4):
    P.print(
        "printed_lines",
        [x - 0.15, 12.0, x + 0.15, 40.0],
        "REAR_D",
        face="rear",
        points=[[x, round(12.0 + 2.0 * i, 2), x, round(13.2 + 2.0 * i, 2)] for i in range(14)],
        line_mm=0.3,
        color=GR,
        note="thin dashed line inside a group",
    )
for a, b in ((311.78, 317.4), (339.26, 333.6)):
    P.print(
        "printed_path",
        rc((min(a, b), 36.8, max(a, b), 39.9)),
        "REAR_D",
        face="rear",
        points=[[a, 36.8], [a, 39.9], [b, 39.9]],
        line_mm=0.3,
        color=GR,
        note="half of the bracket that ties both MAIN OUT sockets to the word (BALANCED)",
    )
P.print(
    "printed_path",
    [284.6, 32.9, 289.0, 38.5],
    "BACK",
    face="rear",
    points=[[289.0, 38.5], [289.0, 32.9], [284.6, 32.9]],
    line_mm=0.3,
    color=GR,
    note="leads from (UNBALANCED) to the RCA pair",
)
for ic, x0, x1, z0, z1 in (
    ("padlock", 739.34, 742.05, 69.57, 73.5),
    ("padlock with flash", 614.29, 617.18, 12.69, 16.8),
    ("monitor", 586.29, 590.66, 21.0, 24.0),
    ("ground", 205.38, 211.41, 34.13, 36.75),
):
    P.print("printed_icon", [x0, z0, x1, z1], "REAR_D", face="rear", icon=ic, color=GR)
P.brand([562.0, 65.5, 680.7, 73.5], "REAR_D", "maker name", face="rear")
P.brand([14.0, 64.5, 95.0, 76.5], "REAR_D", "software logo", face="rear")
P.brand([14.0, 51.5, 55.0, 61.5], "REAR_D", "software partner logo", face="rear")
P.brand([507.27, 16.8, 547.7, 20.48], "REAR_D", "model name", face="rear")
P.brand([496.77, 20.56, 505.61, 22.84], "REAR_D", "model name, second part", face="rear")
P.brand([327.0, 72.0, 438.0, 80.0], "REAR_D", "maker name on the rear edge of the screen (seen when it lies flat)", face="rear")
say("HEADPHONES", 52.7, 69.42, 74.5, 71.55, "FRONT_D", color=GR, face="front")
P.brand([290.0, 55.0, 471.0, 69.0], "SFRONT", "maker name", face="front")
P.brand([667.0, 47.0, 749.0, 78.0], "SFRONT", "software logos", face="front")
for s in ("left", "right"):
    P.brand([132.0, 55.0, 313.0, 69.0], "G4" if s == "left" else "G6", "maker name on the end wall", face=s)

# ---- words and signs on the keys (sizes read on the flattened tops of the close-up photos, work/capwords.py) ----------------
AT = {i_["id"]: i_ for i_ in P.items if "a" in i_}
OFF = "#8f9090"


def lit_of(id):
    i_ = AT[id]
    return i_["kw"].get("light") or (P.parts[i_["part"]].get("look") or {}).get("light") or WHT


def cap(id, txt, w, h=2.4, dx=0.0, dy=0.0, src="DET2+TMIX+TDECK", **k):
    i_ = AT[id]
    x_, y_ = float(i_["a"]) + dx, float(i_["b"]) + dy
    say(
        txt,
        x_ - w / 2,
        y_ - h / 2,
        x_ + w / 2,
        y_ + h / 2,
        src,
        color=k.pop("color", None) or lit_of(id),
        on=id,
        color_off=OFF,
        bold=True,
        **k,
    )


def sign(id, what, outlines, src="DET2+TMIX+TDECK", dx=0.0, dy=0.0, **k):
    i_ = AT[id]
    x_, y_ = float(i_["a"]) + dx, float(i_["b"]) + dy
    L = [[rc((x_ + a, y_ + b)) for a, b in o_] for o_ in outlines]
    Q = [q_ for o_ in L for q_ in o_]
    mark(
        "printed_icon",
        (min(a for a, b in Q), min(b for a, b in Q), max(a for a, b in Q), max(b for a, b in Q)),
        src,
        icon=what,
        outlines=L,
        on=id,
        color=k.pop("color", None) or lit_of(id),
        color_off=OFF,
        **k,
    )


mirx = lambda L: [[[-a, b] for a, b in o_] for o_ in L]
TRI = [[[-1.4, 0], [1.4, -1.15], [1.4, 1.15]]]  # points to the left
PLAY = [
    [[-5.75, -1.85], [-1.9, 0], [-5.75, 1.85]],
    [[0.6, -2.55], [1.4, -2.55], [-0.75, 2.55], [-1.55, 2.55]],
    rrect(2.95, 0, 1.4, 4.2, 0.35, 3),
    rrect(5.05, 0, 1.4, 4.2, 0.35, 3),
]
SKIP = [
    [[-3.4, -1.45], [-0.7, 0], [-3.4, 1.45]],
    [[-0.35, -1.45], [2.35, 0], [-0.35, 1.45]],
    [[2.75, -1.5], [3.35, -1.5], [3.35, 1.5], [2.75, 1.5]],
]  # forward
JUMP = [
    arc(2.45, 3.5, -62, 92, 14, 0.15, 1.3),
    [[-3.65, -0.6], [-1.0, 0.35], [-3.2, 2.1]],
]  # back: bow over the top, arrow head at the left end
NOTE = [
    [[-0.15, -2.75], [2.0, -1.8], [2.0, -0.7], [0.55, -1.05], [0.55, 1.7], [-0.15, 1.7]],
    [[n2(-0.78 + 1.33 * cos(radians(a))), n2(1.65 + 1.1 * sin(radians(a)))] for a in range(0, 360, 20)],
]
PLUS, MINUS = [rrect(0, 0, 3.3, 0.6, 0.1, 2), rrect(0, 0, 0.6, 3.3, 0.1, 2)], [rrect(0, 0, 3.4, 0.65, 0.1, 2)]
NUMW = {1: 2.4, 2: 4.5, 3: 4.1, 4: 4.65}
for s, n, m in (("deck_left", 1, 3), ("deck_right", 2, 4)):
    for k, a, w_, h_ in (
        ("slip", "SLIP", 7.6, 2.4),
        ("vinyl", "VINYL", 9.7, 2.45),
        ("loop_in", "IN", 3.25, 2.3),
        ("loop_out", "OUT", 7.0, 2.4),
        ("censor", "CENSOR", 13.4, 2.45),
        ("acapella", "ACAPELLA", 19.6, 2.45),
        ("instrumental", "INSTRUMENTAL", 25.2, 2.45),
        ("sync", "SYNC", 9.4, 2.45),
        ("lead", "LEAD", 9.1, 2.4),
        ("cue", "CUE", 11.1, 3.7),
        ("mode_hotcue", "HOT CUE", 17.1, 2.45),
        ("mode_loop", "LOOP", 10.4, 2.4),
        ("mode_roll", "ROLL", 9.6, 2.35),
        ("mode_stems", "STEMS", 12.9, 2.4),
        ("shift", "SHIFT", 8.55, 2.4),
        ("deck_a", str(n), NUMW[n], 4.4),
        ("deck_b", str(m), NUMW[m], 4.4),
    ):
        cap(f"{s}.{k}", a, w_, h_)
    x_, y_ = float(AT[f"{s}.shift"]["a"]), float(AT[f"{s}.shift"]["b"])
    mark(
        "printed_frame",
        (x_ - 7.55, y_ - 2.4, x_ + 7.55, y_ + 2.4),
        "TDECK+DET2",
        on=f"{s}.shift",
        line_mm=0.5,
        corner_r=0.1,
        color=WHT,
        color_off=OFF,
        note="on the key, round the word; 15.6 x 5.3 outside",
    )
    sign(f"{s}.play", "play and pause", PLAY)
    sign(f"{s}.skip_fwd", "two triangles and a bar", SKIP)
    sign(f"{s}.skip_back", "a bar and two triangles", mirx(SKIP))
    sign(f"{s}.jump_back", "bow with an arrow head to the left", JUMP)
    sign(f"{s}.jump_fwd", "bow with an arrow head to the right", mirx(JUMP))
    sign(f"{s}.key_lock", "quaver", NOTE)
    sign(f"{s}.param_left", "triangle to the left", TRI)
    sign(f"{s}.param_right", "triangle to the right", mirx(TRI))
    sign(f"{s}.bend_minus", "minus", MINUS)
    sign(f"{s}.bend_plus", "plus", PLUS)
for k, a, w_, h_ in (
    ("source", "SOURCE", 15.45, 2.4),
    ("browse", "BROWSE", 16.1, 2.35),
    ("mixer", "MIXER", 11.2, 2.3),
    ("menu", "MENU", 10.8, 2.4),
    ("view", "VIEW", 9.45, 2.3),
    ("filter", "FILTER", 8.6, 2.35),
    ("noise", "NOISE", 7.55, 2.4),
    ("wash", "WASH", 7.6, 2.35),
    ("verb", "VERB", 6.95, 2.45),
    ("fader_fx_a", "A", 3.2, 3.25),
    ("fader_fx_b", "B", 2.9, 3.25),
    *((f"cue_{c}", "CUE", 8.1, 2.4) for c in CH),
):
    cap(f"mixer.{k}", a, w_, h_, src="TMIX+HR")
for id_, a, *q in (
    ("nav_back", "BACK", 358.85, 142.95, 369.3, 145.4),
    ("nav_load_prep", "LOAD", 395.3, 142.95, 404.7, 145.35),
    ("nav_load_prep", "PREP", 395.4, 146.4, 404.6, 148.7),
    ("nav_load_left", "LOAD", 358.9, 175.95, 368.4, 178.4),
    ("nav_load_right", "LOAD", 394.0, 175.95, 403.5, 178.4),
):
    say(a, *q, "TMIX+HR", color=lit_of(f"mixer.{id_}"), on=f"mixer.{id_}", color_off=OFF, bold=True)
for id_, x_, L in (("nav_load_left", 362.2, TRI), ("nav_load_right", 400.5, mirx(TRI))):
    i_ = AT[f"mixer.{id_}"]
    sign(
        f"mixer.{id_}",
        "triangle toward the deck it loads",
        [[[1.15 * a, 1.25 * b] for a, b in L[0]]],
        "TMIX+HR",
        x_ - float(i_["a"]),
        173.05 - float(i_["b"]),
    )
for s in ("upper_left", "upper_right"):
    cap(f"{s}.fx_select", "SELECT", 13.7, 2.3, src="DET1")
    sign(f"{s}.beats_down", "triangle to the left", TRI, "DET1")
    sign(f"{s}.beats_up", "triangle to the right", mirx(TRI), "DET1")
    for k in "ab":
        cap(f"{s}.favorite_{k}", k.upper(), 3.2 if k == "a" else 2.95, 3.4, src="DET1")
for k, w_ in (("a", 3.2), ("b", 2.95), ("c", 3.3)):
    cap(f"upper_left.playlist_{k}", k.upper(), w_, 3.35, src="DET1+HR")
# the lit frames of the pads in the colours of the real unit (a light, not ink), and the words in the jog displays
for s, dx in (("deck_left", 0.0), ("deck_right", DX)):
    for i in range(1, 9):
        x, y = (float(v) for v in at(f"pad{i}", dx))
        P.print(
            "printed_icon",
            rc((x - 15.1, y - 12.3, x + 15.1, y + 12.3)),
            "TDECK+HR",
            on=f"{s}.pad{i}",
            icon="lit frame of the pad, four corners",
            outlines=[[rc((x + a * sx, y + b * sy)) for a, b in Lc] for sx in (-1, 1) for sy in (-1, 1)],
            color=PADC[i - 1],
            note="a light, not ink: the translucent frame in the colour it has on the real unit in HOT CUE mode",
        )
    x, y = float(T["jog_outer"].x) + dx, JY
    for w_, a0, a1, rd in (("VOCAL", 287, 346, None), ("MELODY", 12, 84, None), ("DRUMS", 167, 102, 1), ("BASS", 256, 201, 1)):
        X_ = [x + r_ * sin(radians(a)) for r_ in (9.3, 12.4) for a in (a0, a1)]
        Y_ = [y - r_ * cos(radians(a)) for r_ in (9.3, 12.4) for a in (a0, a1)]
        P.print(
            "printed_arc_text",
            rc((min(X_), min(Y_), max(X_), max(Y_))),
            "TOP+DET2",
            text=w_,
            centre=rc((x, y)),
            r_mm=11.85 if rd else 9.85,
            from_deg=a0,
            to_deg=a1,
            size_mm=2.0,
            level=13.72,
            color="#07131c",
            note="black word in a lit field of the jog display",
            **(dict(reads="from outside") if rd else {}),
        )

# ---- checks, cameras, gaps, brief ----------------------------------------------------------------------------------------
P.check("depth: rear edge of the flat screen to the front wall", D + 51.75, 497.1, "SPEC", 0.5)
P.check("height: desk to the pointer rib of the SWEEP FX knob", 104.95, 104.9, "SPEC", 0.5)
P.check("picture area of the screen, diagonal in mm (10.1 inch)", 256.28, 256.54, "SPEC78", 0.5)
P.check("channel fader scale, first to last line (45 mm fader)", 44.89, 45.0, "SPEC78", 1)
P.check("crossfader scale, first to last line (45 mm fader)", 44.91, 45.0, "SPEC78", 1)
P.check("case depth: straight-on picture against the drawing, both scaled by the width", 444.88, 445.13, "FLAT", 0.5)
P.check("holes for the drive screws, long side (2.5 inch drive: 76.6 mm)", 76.4, 76.6, "TBOT", 1.5)
W_ = os.path.join(P.raw, "work")
for k, f_, n_ in (
    ("ANGLE", "cam-angle.json", "Serato render, high front view"),
    ("HERO", "cam-hero.json", "Serato render, three-quarter view"),
    ("BACK", "cam-back.json", "Serato render, high rear view"),
    ("TA", "cam-ta2.json", "Thomann photo, three-quarter view"),
    ("TFRONT", "cam-tfront2.json", "Thomann photo, high front view"),
    ("TREAR", "cam-trear2.json", "Thomann photo, high rear view"),
    ("TDECK", "cam-tdeck2.json", "Thomann photo, right deck close up"),
    ("TMIX", "cam-tmix2.json", "Thomann photo, mixer close up"),
    ("DET1", "cam-det1w.json", "Maker render, upper left plate close up"),
    ("DET2", "cam-det2w.json", "Maker render, right deck close up"),
):
    if os.path.exists(f"{W_}/{f_}"):
        P.camera_file(k, f"work/{f_}", name=n_)
if os.path.exists(f"{W_}/flat.json"):
    P.flat_file("FLAT", "work/flat.json")
P.gaps = [
    "No inside picture was found: no service manual, no teardown, and the radio filing pages (fccid.io) refuse to open from here. Wall thicknesses and everything inside are estimates or left out."
]
P.brief = dict(summary="", start_from="", new_shapes=[])
P.play = []
for q in P.parts.values():
    q["profile"] = plain(q["profile"]) if q.get("profile") else q.get("profile")  # numbers only, no records, inside the shapes
if __name__ == "__main__":
    P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
