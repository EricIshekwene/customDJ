"""RANE SEVENTY-TWO, 2 channel battle mixer, first version (announced August 2017, sold from 2018).
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private folder raw/rane-seventy-two)
Places on the top and on the rear come from the vector drawings in the MKII guide. They count for this first version, because its own
manual drawing (a picture only) lies on them tile by tile: top 666 tiles, spread 0.2 mm; rear 137 tiles, spread 0.1 mm. The front wall is
different and comes from this device's own maker photo and its own manual drawing. Heights come from solved photos of this device.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "rane-seventy-two"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
R2 = lambda v: round(float(v), 3) + 0.0

# ---- sources ---------------------------------------------------------------------------------------------------------------
M2, M13, M11, DS = (
    "manual/Seventy-Two_MKII-UserGuide-v1.4.pdf",
    "manual/Seventy-Two-UserGuide-v1.3.pdf",
    "manual/Seventy-Two-UserGuide-v1.1.pdf",
    "manual/37929-SeventyTwoDataSheet.pdf",
)
P.source(
    "TOPD",
    M2,
    page=4,
    title="MKII guide p.4: top view, vector drawing to scale. Same places as on this version (its own drawing lies on it, spread 0.2 mm)",
    tag="drw",
    tol=0.25,
)
P.source(
    "REARD",
    M2,
    page=7,
    title="MKII guide p.7: rear view, vector drawing to scale. Same places as on this version (spread 0.1 mm)",
    tag="drw",
    tol=0.25,
)
P.source(
    "FRONTD2",
    M2,
    page=8,
    title="MKII guide p.8: front view, vector drawing; here only for the case, the layers, the handles and the feet",
    tag="drw",
    tol=0.25,
)
P.source("OWN_T", M13, page=5, title="Own guide v1.3 p.5: top view drawing (picture)", tag="drw", tol=0.4)
P.source("OWN_R", M13, page=8, title="Own guide v1.3 p.8: rear view drawing (picture)", tag="drw", tol=0.4)
P.source("OWN_F", M13, page=9, title="Own guide v1.3 p.9: front view drawing (picture)", tag="drw", tol=0.4)
P.source("SPEC", M11, page=83, title="Own guide v1.1 p.83: size and weight")
P.source("SPEC2", M11, page=82, title="Own guide v1.1 p.82: technical data")
P.source("SHEET", DS, page=3, title="Maker data sheet p.3: size, weight, screen")
PIC = dict(
    ORTHO=("djtechtools_SeventyTwo_Ortho_8x10.jpg", "maker photo from straight above, 3.2 px per mm, launch printing"),
    SFLAT=("sera_rane-seventy-two-top-down-flat-xl.jpg", "Serato: maker photo from straight above"),
    FRONT=("sera_rane-seventy-two-front-xl.jpg", "Serato: maker photo of the front, straight on, 5.6 px per mm"),
    REAR=("sera_rane-seventy-two-reverse-xl.jpg", "Serato: maker photo of the rear, straight on, 5.6 px per mm"),
    HERO=("djbooth_rane72.jpg", "maker picture from the front right, 2700 px"),
    ANGLE=("bonedo_SeventyTwo_angle_10x8_media.jpg", "maker picture at an angle, 2032 px"),
    LEND=("sonovente_56529_5.jpg", "maker picture of the left end"),
    REND=("sonovente_56529_6.jpg", "maker picture of the right end"),
    B03=("bonedo_03_Rane_Seventy_Two_Top.jpg", "bonedo test unit: top and front"),
    B04=("bonedo_04_Rane_Seventy_Two_Seitenansicht.jpg", "bonedo test unit from the side"),
    B06=("bonedo_06_Rane_Seventy_Two_Pads.jpg", "bonedo test unit: pads close up"),
    B07=("bonedo_07_Rane_Seventy_Two_EQs_Effects.jpg", "bonedo test unit: upper half, knobs, paddles, screen"),
    B09=("bonedo_09_Rane_Seventy_Two_Front_Fader.jpg", "bonedo test unit: front wall and faders"),
    B10=("bonedo_10_Rane_Seventy_Two_Back.jpg", "bonedo test unit: rear wall"),
    BD=("bonedo_Rane_Seventy_Two_Display_Nah.jpg", "bonedo test unit switched on: screen, knobs, keys"),
    DSIDE=("djtechtools_rane-seventy-two-side.jpg", "DJ TechTools: end wall, handle and foot of a real unit"),
    DREAR=("djtechtools_72-rear-io.jpg", "DJ TechTools: rear wall of a real unit"),
    DFAD=("djtechtools_rane72faders.jpg", "DJ TechTools: faders of a real unit"),
    DPAD=("djtechtools_rane-seventy-two-pads.jpg", "DJ TechTools: pads of a real unit"),
    S2=("sonovente_56529-2.jpg", "Sonovente studio photo of a real unit, second of eight angles"),
    M2SIDE=(
        "zzounds_rane-seventy-two-mkii-side-left-HiRes_817771-4970665bca84da2010e6c967424d0600.jp.jpg",
        "MKII left end, 10 px per mm: only for parts both versions share (case, knobs, handle)",
    ),
)
for k, (f, t) in PIC.items():
    P.source(k, "photo/" + f, title=t[0].upper() + t[1:])
SHOPPAGE = "https://instrumentalparts.com/shop-by-brand/rane-seventy-two-spare-parts-72/"
P.source("SHOP", url=SHOPPAGE, title="Parts shop: RANE Seventy-Two spare parts with part numbers and pictures", kind="page")
T, F2, RR = P.drawing("work/top.json", "TOPD"), P.drawing("work/front.json", "FRONTD2"), P.drawing("work/rear.json", "REARD")
for q in T.data["features"]:  # half a pen line: the drawing's outline then runs from 0 to 285
    for k in ("x", "x0", "x1"):
        q[k] -= 0.11
    if q.get("pts"):
        q["pts"] = [[a - 0.11, b] for a, b in q["pts"]]
t4 = lambda v, w="", tol=0.25: drw(v, "TOPD", w, tol)
r7 = lambda v, w="", tol=0.25: drw(v, "REARD", w, tol)
f8 = lambda v, w="", tol=0.25: drw(v, "FRONTD2", w, tol)
top = lambda v, w="", tol=0.3: photo(v, "ORTHO", w, tol)
front = lambda v, w="", tol=0.3: photo(v, "FRONT", w, tol)
rear = lambda v, w="", tol=0.3: photo(v, "REAR", w, tol)
real = lambda v, k, w="", tol=0.5: photo(v, k, w, tol)
FZ = lambda z: R2(z + FZ0 + (z - 14) * FZ1)
FZ0, FZ1 = 0.15, 0.0105  # correction of the heights on the front photo, see below

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(285.0, "SPEC", "11.2 in"), t4(413.9, "top plates; 445 mm in the data is with handles and ground posts")
FOOT, H = f8(5.62, "desk to the case bottom"), f8(88.41, "desk to the printed face, front and rear drawing agree")
CX, CY = 142.5, 206.95
HAND = real(21.8, "M2SIDE", "handle in front of the front wall, same handle bar on both versions", 0.5)
P.identity = dict(
    brand="RANE",
    model="SEVENTY-TWO",
    maker="inMusic Brands (RANE DJ)",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=pub(2017, "SPEC", "shown in August 2017; guide v1.1 is of January 2018, sold from 2018"),
    status="discontinued, followed by the SEVENTY-TWO MKII in 2020",
    naming='Show as "in the style of a 2-channel battle mixer"; never as the maker\'s product.',
    colours=["black"],
    editions=[
        "Printing of the sold unit (bonedo test unit, own guide): LOAD and SCROLL at the upper encoder, TAP over EFFECTS, CUE over the pads keys with PITCH PLAY under them, CUE over the two cue keys, OFF and ON at DECK SWAP, bare nickel toggle. This packet.",
        "Printing of the launch pictures of 2017 (all maker photos): BROWSE, TAP, PITCH PLAY over and CUE under the mode keys, CUE DECK 1 and CUE DECK 2, no OFF and ON at DECK SWAP, a red washer under the toggle. Same places, other words.",
        "MKII (2020): other front wall, light rings round the EQ knobs, MAG FOUR. Not this device.",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t4(1.5, "corner of the top plates", 0.3),
    wall_y=dict(rear=0.4, front=413.5),
    published=dict(
        width_mm=pub(285, "SPEC"),
        depth_mm=pub(445, "SPEC", "with handles and ground posts"),
        height_mm=pub(105, "SPEC", "guide v1.1, with knobs; the data sheet says 108"),
        weight_kg=pub(5.6, "SPEC", "12.3 lb; the data sheet says 5.46 kg"),
    ),
    measured=dict(
        case_width_mm=f8(285.0),
        case_bottom_above_desk_mm=FOOT,
        case_top_above_desk_mm=f8(85.6, "under the plates"),
        height_with_knobs_mm=R2(88.41 + 17.5),
        panel_stack=dict(
            base=f8(1.21, "z 85.59 to 86.80", 0.1), decor=f8(1.2, "z 86.80 to 88.00", 0.1), film=f8(0.36, "z 88.05 to 88.41", 0.1)
        ),
        overhang=dict(front_handles=HAND, rear_ground_posts=real(9.3, "M2SIDE", "what is left of 445", 1.0)),
    ),
    feet=dict(
        count=4,
        dia_mm=20.07,
        centres_mm=[[39.5, 44.8], [245.5, 44.8], [39.5, 373.9], [245.5, 373.9]],
        note="x from the front drawing, y from the pictures of both ends",
    ),
    engine=dict(
        body_color="#222326",
        face_color="#222326",
        top_color="#27282b",
        legend_color="#e9eaec",
        legend_dim_color="#8d8f96",
        top_roughness=0.62,
        top_metalness=0.0,
    ),
    seams=[
        dict(
            y0=273.93,
            y1=296.01,
            what="step-shaped gap between the upper and the lower plate, about 1 mm wide in the print and 0.5 mm in the steel",
        )
    ],
)
WHITE, GREY, LIGHT, DARK, BLUE = "#e9eaec", "#8d8f96", "#5a5c65", "#27282b", "#2d9ad6"
P.materials = [
    dict(
        part="upper and lower top plate",
        material="printed film on 1.2 mm steel",
        finish="matt, very fine grain",
        color=DARK,
        src="B07",
    ),
    dict(part="lighter fields MIC and MIX", material="print", finish="flat, same grain", color=LIGHT, src="B07"),
    dict(
        part="case, front and rear wall",
        material="folded steel, painted",
        finish="fine black texture paint, dull",
        color="#222326",
        src="B09",
    ),
    dict(
        part="screen module",
        material="plastic frame with a black window",
        finish="smooth, dark, low shine",
        color="#17181a",
        src="B07",
    ),
]
P.specs = dict(
    power="100 to 240 V AC, 50/60 Hz, 30 W, inlet with rocker switch",
    screen="4.3 in touch screen, 54 x 95 mm",
    weight_kg=5.6,
    usb="two USB B ports for two computers, two USB A ports for RANE TWELVE or other controllers",
    software="Serato DJ",
    faders="three contactless magnetic faders (MAG THREE), tension adjustable",
    pads="16 pads with RGB light",
)
P.io = [
    dict(panel="rear", what="power inlet with switch", count=1),
    dict(panel="rear", what="MAIN OUT, XLR male", count=2),
    dict(panel="rear", what="BOOTH, 1/4 in TRS", count=2),
    dict(panel="rear", what="SESSION in and out, RCA", count=4),
    dict(panel="rear", what="DECK 1 and DECK 2, PH/CD and AUX, RCA", count=8),
    dict(panel="rear", what="phono ground posts", count=2),
    dict(panel="rear", what="MIC 1 and MIC 2, XLR and 1/4 in combination", count=2),
    dict(panel="rear", what="slide switches PH / CD and LINE / MIC", count=4),
    dict(panel="rear", what="USB type B", count=2),
    dict(panel="rear", what="USB type A, TWELVE / CONTROLLER", count=2),
    dict(panel="front", what="HEADPHONES 3.5 mm and 1/4 in", count=2),
    dict(panel="front", what="FOOTSWITCH 1/4 in", count=1),
]


# ---- shapes ----------------------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=6):
    return [
        [R2(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n))), R2(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]
        for i in range(n + 1)
    ]


def rrect(x0, y0, x1, y1, r, n=5):
    return (
        arc(x1 - r, y0 + r, r, -90, 0, n)
        + arc(x1 - r, y1 - r, r, 0, 90, n)
        + arc(x0 + r, y1 - r, r, 90, 180, n)
        + arc(x0 + r, y0 + r, r, 180, 270, n)
    )


def cr(cx, cy, w, d, r, n=5):
    return rrect(cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2, r, n)


def circle(cx, cy, dia, n=32):
    return arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1)


def hexa(flats, turn=0, corner=None):
    c = corner or flats / math.cos(math.radians(30))
    f = flats / 2
    a = math.degrees(math.acos(min(1, f / (c / 2))))
    q = []
    for i in range(6):
        q += [
            [R2(c / 2 * math.sin(math.radians(60 * i + b + turn))), R2(c / 2 * math.cos(math.radians(60 * i + b + turn)))]
            for b in (a, 30, 60 - a)
        ]
    return q


rel = lambda pts, cx, cy: [[R2(x - cx), R2(y - cy)] for x, y in pts]


def upper(x0, x1, y0, yb, yt, xl, xr, ro=1.5, rc=2.5):
    return (
        [[x0, y0], [x1, y0], [x1, yb]]
        + arc(xr + ro, yb - ro, ro, 90, 180)
        + arc(xr - rc, yt + rc, rc, 0, -90)
        + arc(xl + rc, yt + rc, rc, 270, 180)
        + arc(xl - ro, yb - ro, ro, 0, 90)
        + [[x0, yb]]
    )


def lower(x0, x1, yb, yt, xl, xr, y1, ro=1.5, rc=2.5):
    return (
        [[x0, yb]]
        + arc(xl - rc, yb - rc, rc, 90, 0)
        + arc(xl + ro, yt + ro, ro, 180, 270)
        + arc(xr - ro, yt + ro, ro, -90, 0)
        + arc(xr + rc, yb - rc, rc, 180, 90)
        + [[x1, yb]]
        + arc(x1 - 1.4, y1 - 1.4, 1.4, 0, 90)
        + arc(x0 + 1.4, y1 - 1.4, 1.4, 90, 180)
    )


# ---- where everything stands -----------------------------------------------------------------------------------------------
L, DK1, NAV1, CEN, NAV2, DK2, RI = 26.6, 58.64, 91.53, 142.5, 193.47, 226.36, 258.4
A = lambda x, y, i=None: (t4(x, i or "", 0.25), t4(y, i or "", 0.25))
KNOBS = [
    ("mic1.level", "mic 1", "Mic 1 level", "LEVEL", "white", "n", L, 22.66),
    ("mic1.tone", "mic 1", "Mic 1 tone", "TONE", "grey", "t", L, 47.76),
    ("session_in.level", "session", "Session in level", "SESSION IN", "grey", "n", L, 100.59),
    ("sampler.level", "sampler", "Sampler level", "SAMPLER LEVEL", "white", "n", L, 141.45),
    ("sampler.lp_hp", "sampler", "Sampler filter", "LP/HP", "blue", "t", L, 167.55),
    ("mix.main", "mix", "Main level", "MAIN", "white", "n", RI, 22.66),
    ("mix.booth", "mix", "Booth level", "BOOTH", "white", "n", RI, 61.65),
    ("session_out.level", "session", "Session out level", "SESSION OUT", "grey", "n", RI, 100.59),
    ("cue.level", "cue", "Cue level", "CUE LEVEL", "white", "n", RI, 141.45),
    ("cue.mix", "cue", "Cue mix", "CUE MIX", "grey", "c", RI, 167.55),
]
for n, x, fx in ((1, DK1, NAV1), (2, DK2, NAV2)):
    s = f"deck {n}"
    KNOBS += [
        (f"deck{n}.level", s, f"Deck {n} level", "LEVEL", "white", "n", x, 51.94),
        (f"deck{n}.eq_high", s, f"Deck {n} high", "HIGH", "grey", "e", x, 82.56),
        (f"deck{n}.eq_mid", s, f"Deck {n} mid", "MID", "grey", "e", x, 113.17),
        (f"deck{n}.eq_low", s, f"Deck {n} low", "LOW", "grey", "e", x, 143.78),
        (f"deck{n}.lp_hp", s, f"Deck {n} filter", "LP/HP", "blue", "d", x, 174.39),
        (f"deck{n}.depth", f"effects {n}", f"Deck {n} effect depth", "DEPTH", "blue", "n", fx, 137.9),
    ]
SRCK = [("deck1.source", 1, DK1), ("deck2.source", 2, DK2)]
ENCS = [
    (f"deck{n}.{i}", n, nm, lab, sub, x, y)
    for n, x, b in ((1, NAV1, "BANK A"), (2, NAV2, "BANK B"))
    for i, nm, lab, sub, y in (
        ("load_scroll", "library encoder", "LOAD", "SCROLL", 37.09),
        ("parameter", "effect bank encoder", b, None, 61.98),
    )
]
OR, GN, BL, WH = "#ffb347", "#5fe85f", "#4f9dff", "#f4f7ff"
KEYS = [
    ("mic1.on_duck", "mic 1", "Mic 1 on / duck", "ON", "DUCK", L, 67.04, GN),
    ("mic1.echo", "mic 1", "Mic 1 echo", "ECHO", None, L, 79.08, BL),
    ("session_in.cue", "session", "Session in cue", "CUE", None, L, 119.87, OR),
    ("sampler.effects", "sampler", "Sampler to effects", "EFFECTS", None, L, 186.81, BL),
    ("cue.split", "cue", "Split cue", "SPLIT CUE", None, RI, 186.81, OR),
]
for n, x in ((1, NAV1), (2, NAV2)):
    KEYS += (
        [(f"deck{n}.back", f"library {n}", f"Deck {n} library back", "BACK", None, x, 18.86, WH)]
        + [
            (f"deck{n}.fx{k}", f"effects {n}", f"Deck {n} effect {k}", f"FX {k}", None, x, y, OR)
            for k, y in ((1, 79.62), (2, 91.68), (3, 103.73))
        ]
        + [(f"deck{n}.flex_fx", f"effects {n}", f"Deck {n} FLEX FX", "FLEX FX", None, x, 115.77, BL)]
    )
KEYS += [
    ("deck1.param_left", "pads 1", "Deck 1 pad parameter left", "PARAMETER", None, L, 285.06, WH),
    ("deck1.param_right", "pads 1", "Deck 1 pad parameter right", "PARAMETER", None, 50.73, 285.06, WH),
    ("deck2.param_left", "pads 2", "Deck 2 pad parameter left", "PARAMETER", None, 234.27, 285.06, WH),
    ("deck2.param_right", "pads 2", "Deck 2 pad parameter right", "PARAMETER", None, RI, 285.06, WH),
    ("deck1.cue", "faders", "Cue deck 1", "CUE", None, 130.46, 285.06, OR),
    ("deck2.cue", "faders", "Cue deck 2", "CUE", None, 154.54, 285.06, OR),
]
SCRKEYS = [
    ("screen.view_menu", "screen", "View / menu", "VIEW", "MENU", 130.44, 32.08, WH),
    ("screen.tap_effects", "screen", "Effects / tap", "EFFECTS", "TAP", 154.57, 32.08, WH),
]
SQK = [
    ("effects.touch_fx", "effects", "TOUCH FX", "TOUCH FX", CEN, 174.38, GN),
    ("pads.shift", "pads", "SHIFT", "SHIFT", CEN, 241.73, WH),
]
MODES = [
    ("CUE", "PITCH PLAY", "#35e02a"),
    ("AUTO LOOP", "MAN LOOP", "#e06cf0"),
    ("ROLL", "PAD FX", "#5a5af0"),
    ("SAMPLER", "FADER FX", "#35d8e8"),
    ("SLICER", "TRANSPORT", "#8df0b0"),
]
MX = {1: [26.84 + 23.005 * i for i in range(5)], 2: [166.14 + 23.005 * i for i in range(5)]}
MY = 206.95
PX = {1: [31.45 + 27.595 * i for i in range(4)], 2: [170.75 + 27.595 * i for i in range(4)]}
PY = (228.7, 254.8)
PADC = ["#ff3a44", "#fff04a", "#4bf04b", "#6a6cff", "#6a6cff", "#e06cff", "#f4f7ff", "#38e4f0"]
LEDY = [24.27 + 5.018 * i for i in range(8)]
LEDS = [
    ("mic1.meter", "mic 1", 38.55, LEDY),
    ("deck1.meter", "deck 1", 70.87, LEDY),
    ("deck2.meter", "deck 2", 214.16, LEDY),
    ("mix.meter_l", "mix", 241.35, LEDY),
    ("mix.meter_r", "mix", 246.3, LEDY),
    ("sampler.meter", "sampler", 38.82, [143.06 + 5.018 * i for i in range(8)]),
]
SCR = [
    (16.35, 7.2),
    (95.3, 7.3),
    (189.75, 7.2),
    (268.65, 7.2),
    (70.1, 132.75),
    (214.6, 132.75),
    (142.45, 224.4),
    (71.95, 280.7),
    (212.75, 280.7),
    (5.7, 288.95),
    (279.35, 288.95),
    (5.6, 301.0),
    (279.45, 301.0),
    (16.6, 405.9),
    (268.3, 405.9),
]
PSCR = [(79.85, 174.2), (205.15, 174.2)]
SLOTS = [(92.33, 325.62, 3.36, 52.2), (192.68, 325.62, 3.36, 52.2), (CEN, 383.83, 52.2, 3.36)]


def holes(y0, y1, screw=6.9, grow=0.0):
    ok = lambda y: y0 < y < y1
    g = grow
    q = (
        [circle(k[6], k[7], 9.0 + g, 24) for k in KNOBS if ok(k[7])]
        + [circle(x, 22.66, 9.0 + g, 24) for _, _, x in SRCK if ok(22.66)]
        + [circle(e[5], e[6], 8.0 + g, 24) for e in ENCS if ok(e[6])]
        + [cr(k[5], k[6], 12.37 + g, 7.28 + g, 1.14) for k in KEYS if ok(k[6])]
    )
    q += (
        [cr(x, MY, 12.45 + g, 11.99 + g, 1.1) for v in MX.values() for x in v if ok(MY)]
        + [cr(x, y, 22.07 + g, 22.07 + g, 1.01) for v in PX.values() for x in v for y in PY if ok(y)]
        + ([cr(CEN, 241.73, 12.37 + g, 12.37 + g, 1.14)] if ok(241.73) else [])
    )
    q += (
        [circle(x, y, 2.05 + g, 16) for _, _, x, ys in LEDS for y in ys if ok(y)]
        + [circle(x, y, screw, 28) for x, y in SCR if ok(y)]
        + [cr(x, y, w + g, d + g, 1.66) for x, y, w, d in SLOTS if ok(y)]
    )
    if ok(80):
        q += [rrect(103.4, 10.85, 181.6, 149.4, 1.9), rrect(75.55, 153.55, 209.45, 195.2, 2.6)]
    return q


# ---- case ------------------------------------------------------------------------------------------------------------------
hw, hd, ch, st = 142.5, 206.55, 79.97, 1.4
U = (
    [[R2(-hw + 12), ch]]
    + arc(-hw + 1.5, ch - 1.5, 1.5, 90, 180)
    + arc(-hw + 1.5, 1.5, 1.5, 180, 270)
    + arc(hw - 1.5, 1.5, 1.5, 270, 360)
    + arc(hw - 1.5, ch - 1.5, 1.5, 0, 90)
    + [
        [R2(hw - 12), ch],
        [R2(hw - 12), R2(ch - st)],
        [R2(hw - st), R2(ch - st)],
        [R2(hw - st), st],
        [R2(-hw + st), st],
        [R2(-hw + st), R2(ch - st)],
        [R2(-hw + 12), R2(ch - st)],
    ]
)
GZ, GY = (64.6, 46.1, 27.5), ((18.0, 135.0), (278.4, 394.6))
P.part(
    "chassis",
    "Case: folded steel, bottom and both ends",
    "chassis",
    dict(w=f8(285.0), d=t4(413.1, "between the faces of the front and rear wall", 0.5), h=f8(79.97, "case bottom 5.62 to 85.59")),
    dims=dict(
        sheet=f8(1.4, "edge of the end walls in the front drawing", 0.3),
        fold_r=f8(1.5, "long edges"),
        groove_count=real(3, "LEND", "left and right of the logo, on both ends", 0),
        groove_h=real(3.8, "M2SIDE", "pressed groove with round ends; the original shows the same", 0.4),
        groove_depth=est(0.6, "read from the shade in the groove", 0.4),
        groove_z=[real(z, "M2SIDE", "middle above the desk", 0.5) for z in GZ],
        groove_y=[[real(v, "M2SIDE", "from the rear edge", 0.6) for v in g] for g in GY],
        notch_l=real(13.0, "LEND", "dark slot under the top plate at the front end of both walls", 2),
        notch_h=real(1.3, "M2SIDE", "dark slot", 0.5),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="drw",
        src="FRONTD2+M2SIDE",
        tol=0.4,
        base="case bottom, 5.62 above the desk; x and y from the middle",
        solids=[dict(pts=U, d=413.1)]
        + [
            dict(
                xy=[[R2(-c), R2(b)] for b, c in rrect(-(g1 - g0) / 2, -1.9, (g1 - g0) / 2, 1.9, 1.88, 6)],
                h=2.0,
                at=[R2(s * (hw - 0.6)), R2((g0 + g1) / 2 - CY), R2(z - 5.62)],
                axis=[s, 0, 0],
                turn=0,
                cut=True,
            )
            for s in (1, -1)
            for z in GZ
            for g0, g1 in GY
        ]
        + [dict(box=[14, 13, 1.3], at=[R2(s * (hw - 6)), R2(hd - 6.5), R2(ch - 1.3)], cut=True) for s in (1, -1)],
    ),
    material="steel, painted",
    colour="#222326",
    finish="fine black texture paint, dull",
    detail=[
        "Three pressed grooves with round ends stand left and three right of the logo on both ends.",
        "One black screw near the upper front corner of each end.",
        "At the front end the top fold is cut away: a dark slot shows under the plate.",
    ],
    refs=[
        ("LEND", "left end"),
        ("REND", "right end"),
        ("DSIDE", "end wall of a real unit"),
        ("M2SIDE", "left end of the MKII, same case, 10 px per mm"),
        ("FRONTD2", "outline from the front"),
    ],
    build=[
        "Fold the U from one sheet: bottom, two ends, folds at the top.",
        "Press six grooves into each end.",
        "Cut the slots at the front end.",
        "Leave the logo zone blank.",
    ],
    unknown=["underside: no picture found", "width of the hidden folds"],
)
P.place("chassis", "chassis", CX, CY, FOOT)


def zc(z):
    return R2(45.6 - z)  # wall pieces: y down from their middle at z 45.6


FHOLES = []
P.part(
    "rear_wall",
    "Rear wall",
    "plate",
    dict(
        w=r7(282.1, "between the end walls"), hgt=r7(76.8, "z 7.2 to 84.0", 0.4), protrude=est(1.4, "same sheet as the case", 0.3)
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids", c="drw", src="REARD", tol=0.3, base="back of the wall", solids=[dict(xy=cr(0, 0, 282.1, 76.8, 0.4), h=1.4)]
    ),
    material="steel, painted",
    colour="#222326",
    finish="fine black texture paint; white printing",
    refs=[("REAR", "whole wall, straight on"), ("REARD", "outline"), ("B10", "real unit")],
    build=["Flat plate between the end walls, a fine dark joint left and right.", "The sockets hide their holes."],
)
P.place("rear_wall", "rear_wall", CX, 1.8, 45.6, face="rear")
P.part(
    "front_wall",
    "Front wall",
    "plate",
    dict(
        w=f8(282.1, "inside the case edge"), hgt=f8(76.8, "z 7.2 to 84.0", 0.4), protrude=est(1.4, "same sheet as the case", 0.3)
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="drw",
        src="FRONTD2+FRONT",
        tol=0.3,
        base="back of the wall",
        solids=[dict(xy=cr(0, 0, 282.1, 76.8, 0.4), h=1.4)],
    ),
    material="steel, painted",
    colour="#222326",
    finish="fine black texture paint; white printing",
    refs=[("FRONT", "whole wall, straight on"), ("OWN_F", "own drawing"), ("B09", "real unit")],
    build=["Flat plate inside the edge of the case with a fine dark joint."],
)
P.place("front_wall", "front_wall", CX, 412.1, 45.6, face="front")

# ---- top plates ------------------------------------------------------------------------------------------------------------
P.part(
    "panel_base",
    "Lower layer of the top (steel sheet)",
    "plate",
    dict(w=W, d=D, h=f8(1.21, "z 85.59 to 86.80", 0.1)),
    dims=dict(corner_r=t4(1.5, "", 0.3)),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="FRONTD2+TOPD",
        tol=0.2,
        base="underside, 85.59 above the desk; x and y from the middle",
        xy=rel(rrect(0, 0, 285, 413.9, 1.4), CX, CY),
        holes=[rel(q, CX, CY) for q in holes(0, 420, 5.6, 0.4)],
    ),
    material="steel, painted",
    colour="#1c1d20",
    finish="black; only its edge shows",
    detail=["Front, rear and end pictures show two sheets on each other with a fine dark line between them."],
    refs=[("FRONTD2", "layers from the front"), ("REARD", "layers from the rear"), ("FRONT", "the line between the sheets")],
    build=["Rounded plate with the same openings as the plates on it."],
    unknown=["whether it is one sheet or two like the plates on it"],
)
P.place("panel_base", "panel_base", CX, CY, f8(85.59, "underside"))
DU, DL = upper(0, 285, 0, 295.26, 274.18, 64.57, 220.43), lower(0, 285, 295.76, 274.68, 65.07, 219.93, 413.9)
for id, nm, xy, y0, y1, a, b in (
    ("plate_upper", "Upper top plate", DU, 0, 295.26, -1, 299.0),
    ("plate_lower", "Lower top plate (fader plate)", DL, 274.68, 413.9, 0, 420),
):
    cy = (y0 + y1) / 2
    H_ = [
        q
        for q in holes(0, 420)
        if (lambda x, y: (y < 274 or (y < 295.5 and (x < 64 or x > 221))) == (id == "plate_upper"))(
            sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q)
        )
    ]
    P.part(
        id,
        nm,
        "plate",
        dict(w=W, d=t4(y1 - y0), h=f8(1.2, "z 86.80 to 88.00", 0.1)),
        dims=dict(gap=t4(0.5, "between both plates"), step_x=[t4(64.8), t4(220.2)], step_y=[t4(274.4), t4(295.5)]),
        look=dict(type="plate"),
        profile=dict(
            kind="outline_xy",
            c="drw",
            src="TOPD",
            tol=0.2,
            base="underside, 86.80 above the desk; x and y from its own middle",
            xy=rel(xy, CX, cy),
            holes=[rel(q, CX, cy) for q in H_],
        ),
        material="steel, painted",
        colour="#1c1d20",
        finish="black; only the edge shows",
        refs=[("TOPD", "outline and openings"), ("OWN_T", "own drawing, same places"), ("B09", "step between both plates")],
        build=["Cut the outline with its step.", "Cut the openings.", "Countersink the screw holes."],
    )
    P.place(id, id, CX, R2(cy), f8(86.8, "on the lower layer"))
FU, FL = upper(0.4, 284.6, 0.43, 295.01, 273.93, 64.31, 220.68), lower(0.4, 284.6, 296.01, 274.94, 65.31, 219.69, 413.55)
P.part(
    "overlay_cover",
    "Printed films on both plates (top cover, carries the printing)",
    "plate",
    dict(w=t4(284.2), d=t4(413.12), h=f8(0.41, "z 88.00 to 88.41", 0.1)),
    dims=dict(gap=t4(1.0, "between both films"), rim=t4(0.4, "the film stops inside the edge of the plate")),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="TOPD",
        tol=0.2,
        base="underside, 88.00 above the desk; x and y from the middle of the unit. xy is the upper film, also is the lower one",
        xy=rel(FU, CX, CY),
        also=dict(xy=rel(FL, CX, CY)),
        holes=[rel(q, CX, CY) for q in holes(0, 420)],
    ),
    material="printed plastic film",
    colour=DARK,
    finish="matt, very fine grain",
    detail=[
        "Two films, one on each plate; the step-shaped gap between them is a dark line.",
        "The lighter fields at MIC 1 and MIX, the blue frames and strips are print only.",
    ],
    refs=[("TOPD", "fields and openings"), ("ORTHO", "colours"), ("B07", "surface and colours of a real unit")],
    build=["Two thin films with all openings.", "Print the fields first, then frames, scales and words."],
)
P.place("overlay_cover", "overlay_cover", CX, CY, 88.0)
P.part(
    "effects_plate",
    "Plate round the paddles and TOUCH FX",
    "plate",
    dict(w=t4(133.47, "F3707"), d=t4(41.15, "F3707"), h=est(1.6, "its top is level with the film, its underside is hidden", 0.8)),
    dims=dict(corner_r=t4(2.52), gap=t4(0.3, "dark line round it", 0.2)),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="TOPD",
        tol=0.2,
        base="underside; x and y from its middle",
        xy=rrect(-66.735, -20.575, 66.735, 20.575, 2.52),
        holes=[cr(s * 37.635, 0.1, 33.2, 33.2, 1.76) for s in (1, -1)]
        + [cr(0, 0, 12.37, 12.37, 1.14)]
        + [circle(x - CEN, y - 174.38, 6.9, 28) for x, y in PSCR],
    ),
    material="steel or plastic with printed film",
    colour=DARK,
    finish="matt, like the films",
    detail=["A plate of its own, held by one screw at each end; a dark line runs round it."],
    refs=[("TOPD", "outline and openings"), ("B07", "real unit"), ("ORTHO", "from above")],
    build=["Rounded plate, two square openings, one for TOUCH FX, two countersunk holes."],
    unknown=["material"],
)
P.place(
    "effects_plate",
    "effects_plate",
    CEN,
    174.38,
    R2(88.46 - 1.6),
    note="0.05 over the film, so that both faces never lie in one plane; on the photos they look level",
)

# ---- screws, feet, handles -------------------------------------------------------------------------------------------------
CROSS = lambda s, w, z, h: [
    dict(box=[s, w, h], at=[0, 0, R2(z - h)], cut=True),
    dict(box=[w, s, h], at=[0, 0, R2(z - h)], cut=True),
]
P.part(
    "panel_screw",
    "Black countersunk Phillips screw of the top",
    "screw",
    dict(dia=top(5.6, "head", 0.3), h=est(8.0, "length is hidden", 3)),
    dims=dict(
        opening_dia=top(6.9, "countersunk hole, outer edge", 0.3),
        cross=top(3.0, "cross", 0.4),
        head_below_face=est(0.4, "the head stands a little lower than the film", 0.3),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="ORTHO",
        tol=0.3,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.3, 0.1], [1.5, 0.5], [1.5, 6.6], [2.75, 7.8], [2.8, 8.0], [0, 8.0]])]
        + CROSS(3.0, 0.8, 8.0, 1.4),
    ),
    material="steel, black",
    colour="#1e1f21",
    finish="satin black, cross recess",
    refs=[("ORTHO", "all seventeen"), ("B07", "five close up"), ("SFLAT", "second picture")],
    build=["Flat head in a wider countersunk hole: a dark ring with a bright lower edge stays round it."],
    unknown=["thread length"],
)
for i, (x, y) in enumerate(SCR + PSCR, 1):
    P.place("panel_screw", f"panel_screw_{i}", top(x), top(y), R2(88.0 - 8.0), face="top", rot=(23 * i) % 90)
P.part(
    "foot",
    "Round rubber foot",
    "foot",
    dict(dia=f8(20.07, "body"), h=FOOT),
    dims=dict(
        body_from=f8(2.2, "lower edge of the wide part"),
        ring_outer=f8(15.15, "ring that stands on the desk"),
        ring_inner=f8(3.85, "hole in it"),
        ring_h=f8(1.2),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="FRONTD2",
        tol=0.3,
        base="the desk",
        rz=[
            [1.93, 1.2],
            [1.93, 0.2],
            [2.1, 0],
            [7.4, 0],
            [7.58, 0.2],
            [7.58, 1.2],
            [9.03, 1.2],
            [10.03, 2.2],
            [10.03, 5.62],
            [1.93, 5.62],
            [1.93, 1.2],
        ],
    ),
    material="rubber",
    colour="#101112",
    finish="matt black",
    refs=[
        ("FRONTD2", "both front feet"),
        ("OWN_F", "own drawing, the same"),
        ("DSIDE", "foot of a real unit"),
        ("LEND", "both feet from the side"),
    ],
    build=["Turn the outline."],
    unknown=["its screw"],
)
for i, (x, y) in enumerate(((39.5, 44.8), (245.5, 44.8), (39.5, 373.9), (245.5, 373.9)), 1):
    P.place(
        "foot",
        f"foot_{i}",
        f8(x),
        real(y, "LEND", "middle of both ends pictures: 45.3 and 44.2; 373.8 and 374.0", 1.5),
        0,
        parent="chassis",
    )
HP = [
    [0, 0, -30.1],
    [0, 13.8, -30.1],
    [0, 16.2, -29.5],
    [0, 18.1, -27.6],
    [0, 18.8, -25.1],
    [0, 18.8, 25.1],
    [0, 18.1, 27.6],
    [0, 16.2, 29.5],
    [0, 13.8, 30.1],
    [0, 0, 30.1],
]
P.part(
    "handle",
    "Handle bar",
    "other",
    dict(w=f8(6.02, "round bar"), d=HAND, h=f8(66.2, "z 13.9 to 80.1")),
    dims=dict(
        bar_dia=f8(6.02),
        leg_pitch=f8(60.2, "middle to middle", 0.4),
        bend_r_outside=real(8.0, "M2SIDE", "outside of the bend", 1.0),
    ),
    look=dict(type="handle"),
    profile=dict(
        kind="solids",
        c="drw",
        src="FRONTD2+M2SIDE",
        tol=0.4,
        base="lowest point; y from the front wall toward the player",
        solids=[dict(path=[[a, R2(b), R2(c + 33.11)] for a, b, c in HP], dia=6.02)],
    ),
    material="steel bar, black",
    colour="#131416",
    finish="satin black, smooth",
    detail=["One round bar with two bends stands in front of the front wall at each side and protects the knobs."],
    refs=[
        ("FRONT", "both from the front"),
        ("B09", "both of a real unit"),
        ("M2SIDE", "outline from the side"),
        ("LEND", "the left one of this version"),
        ("SHOP", "handle bar MT1220501 on its own"),
    ],
    build=["Sweep a 6 mm circle along the bent line."],
    maker_part="MT1220501",
)
for n, x in (("left", 12.39), ("right", 272.6)):
    P.place("handle", f"handle_{n}", f8(x), 413.5, f8(13.89), note="y = the front wall, where both legs come out")

# ---- knobs -----------------------------------------------------------------------------------------------------------------
KH = dict(knob=17.5, enc=16.0, src=16.8, key=2.2, sq=1.6, mode=2.4, pad=2.6, cap=15.2)
CAPC = dict(white=("#eceeee", "PT1210627", "white"), grey=("#a9abac", "PT1210626", "grey"), blue=("#2f86d8", "PT1210628", "blue"))
kh = KH["knob"]
kz = lambda z: R2(z * kh / 16.8)


def knob(c):
    fl = [
        dict(
            cyl=[1.75, kz(12.6)],
            at=[R2(6.98 * math.sin(math.radians(a))), R2(6.98 * math.cos(math.radians(a))), 3.1],
            axis=[R2(-0.062 * math.sin(math.radians(a))), R2(-0.062 * math.cos(math.radians(a))), 0.998],
            cut=True,
        )
        for a in range(0, 360, 30)
        if a != 180
    ]
    return (
        [
            dict(
                rz=[
                    [0, 2.2],
                    [6.8, 2.2],
                    [6.6, kz(4.5)],
                    [6.02, kz(15.2)],
                    [5.85, kz(15.9)],
                    [5.45, kz(16.4)],
                    [4.9, kz(16.65)],
                    [4.13, R2(kh - 0.05)],
                    [0, R2(kh - 0.05)],
                ]
            )
        ]
        + fl
        + [
            dict(rz=[[0, 0.2], [7.4, 0.2], [7.525, 0.5], [7.42, 2.1], [6.9, 2.3], [0, 2.3]], colour=c),
            dict(rz=[[0, kz(16.4)], [4.13, kz(16.4)], [4.13, R2(kh - 0.03)], [3.0, R2(kh + 0.0)], [0, R2(kh)]], colour=c),
            dict(
                pts=[
                    [-6.7, 2.2],
                    [-7.0, 2.2],
                    [-6.82, kz(4.5)],
                    [-6.22, kz(15.3)],
                    [-6.05, kz(16.1)],
                    [-5.5, kz(16.6)],
                    [-4.9, R2(kh)],
                    [-3.9, R2(kh)],
                    [-3.9, kz(15.8)],
                    [-5.0, kz(15.2)],
                    [-6.0, 6],
                ],
                d=1.4,
                turn=90,
                colour=c,
            ),
        ]
    )


for n, (c, num_, w) in CAPC.items():
    P.part(
        "knob_" + n,
        f"Knob, black with {w} cap, line and skirt",
        "knob",
        dict(
            dia=t4(15.05, "skirt"),
            h=real(
                kh,
                "B07",
                "coloured disc on top, read on five knobs in two solved photos of a real unit (17.4 to 17.6); the end picture of the MKII gives 16.8 with its perspective",
                0.3,
            ),
        ),
        dims=dict(
            opening_dia=est(9.0, "hole hidden under the skirt", 1.5),
            skirt_h=real(2.2, "M2SIDE", "coloured ring", 0.2),
            body_dia_bottom=real(13.5, "M2SIDE", "above the ring", 0.3),
            body_dia_top=real(11.9, "M2SIDE", "under the round edge", 0.3),
            cap_dia=t4(8.26, "coloured disc on top"),
            line_w=t4(1.5, "line from the disc to the edge and down the side", 0.3),
            flutes=t4(12, "one every 30 degrees, the line takes one place", 0),
            flute_w=real(1.7, "M2SIDE", "", 0.3),
            flute_z=[real(3.1, "M2SIDE", "lower end", 0.4), real(kz(15.7), "M2SIDE", "upper end", 0.5)],
        ),
        look=dict(type="knob", style="fluted, coloured cap with pointer line", cap_color=c, body_color="#19191b", line_color=c),
        profile=dict(
            kind="solids",
            c="photo",
            src="M2SIDE+TOPD",
            tol=0.3,
            base="printed face; the line points to the rear at rotation 0",
            solids=knob(c),
        ),
        material="black plastic, second colour moulded through",
        colour="#19191b",
        finish="satin black, cap and ring satin " + w,
        detail=[
            "The colour is one piece: ring at the foot, line up the side with a small nose at the upper edge, round disc on top.",
            "Eleven long flutes with round ends.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=t4(300, "from the 0 at 210 to the 10 at 150 degrees", 8)),
        mount="push fit on the shaft",
        refs=[
            ("B07", "many of them close up"),
            ("BD", "close up, unit on"),
            ("M2SIDE", "outline from the side"),
            ("TOPD", "plan"),
            ("SHOP", f"knob {num_} on its own"),
            ("FRONT", "the ones of the front wall from the front"),
        ],
        build=["Turn the black body, cut the flutes.", "Add ring, line and disc in one colour.", "Rotate the whole knob."],
        unknown=["size of the hole under it"],
        maker_part=num_,
    )
SCALE = dict(
    n=dict(numbers=["0", "2", "4", "6", "8", "10"], dots_between=True),
    t=dict(ends=["LOW", "HI"], dots=True),
    d=dict(ends=["LOW", "HI"], dots=True),
    e=dict(ends=["OFF", "+6"], dots=True),
    c=dict(ends=["CUE", "MAIN"], dots=True),
)
for id, sec, nm, lab, col, sc, x, y in KNOBS:
    P.put("knob_" + col, id, (t4(x), t4(y)), sec, nm, label=lab, scale=SCALE[sc], color_src="B07", manual_ref="p.5")


def LENS(k, e, n=10):
    R = (7.3**2 + (k - e) ** 2) / (2 * (k - e))
    dy = math.degrees(math.asin(7.3 / R))
    a = [
        [R2(-(R - k) + R * math.cos(math.radians(t))), R2(R * math.sin(math.radians(t)))]
        for t in [-dy + 2 * dy * i / n for i in range(n + 1)]
    ]
    return a + [[-x, -y] for x, y in a]


SKIN = [[0, 0.3], [7.4, 0.3], [7.52, 0.8], [7.2, 9.0], [6.95, 13.8], [6.6, 15.0], [5.6, 15.9], [3.4, 16.5], [0, 16.8]]
STEPS = [(5.2, 6.0, 6.9, 5.6), (6.0, 7.2, 6.2, 4.6), (7.2, 9.0, 5.5, 3.7), (9.0, 11.5, 5.0, 3.1), (11.5, 16.9, 4.7, 2.8)]
P.part(
    "knob_source",
    "SOURCE selector knob with a grip",
    "knob",
    dict(dia=t4(15.05), h=real(KH["src"], "B07", "same height as the knobs beside it", 0.5)),
    dims=dict(
        opening_dia=est(9.0, "hidden", 1.5),
        base_h=real(5.2, "B07", "round foot under the two hollow sides", 0.8),
        grip_w=real(9.4, "B07", "grip across its middle", 0.8),
        line_l=real(5.0, "B07", "white line on top at the pointing end", 0.6),
        line_w=real(1.0, "B07", "", 0.3),
    ),
    look=dict(
        type="rotary_switch",
        style="grip with two hollow sides, white line",
        cap_color="#151517",
        body_color="#151517",
        line_color=WHITE,
        positions=4,
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B07+TOPD",
        tol=0.6,
        base="printed face; the line points to the rear at rotation 0",
        solids=[dict(rz=[[0, 0.3], [7.4, 0.3], [7.52, 0.8], [7.35, 5.2], [0, 5.2]])]
        + [dict(xy=LENS(k, e), h=R2(b - a), at=[0, 0, a], within=dict(rz=SKIN)) for a, b, k, e in STEPS]
        + [dict(box=[1.0, 5.0, 0.3], r=0.45, at=[0, -4.3, 15.75], colour=WHITE)],
    ),
    material="black plastic",
    colour="#151517",
    finish="satin black, smooth",
    detail=["Two hollow sides leave a grip across the middle; the round foot stays.", "A short white line on the pointing end."],
    motion=dict(kind="rotate", axis="z", steps_deg=[-46, -16, 15, 46], note="USB A, PH/CD, AUX, USB B"),
    refs=[("B07", "both close up"), ("BD", "right one close up"), ("ORTHO", "from above"), ("TOPD", "plan")],
    build=["Round foot, grip with hollow sides on it, white line."],
    unknown=["exact curve of the hollow sides"],
)
for id, n, x in SRCK:
    P.put(
        "knob_source",
        id,
        (t4(x), t4(22.66)),
        f"deck {n}",
        f"Deck {n} source, 4 positions",
        positions=["USB A", "PH/CD", "AUX", "USB B"],
        rot_deg=-16,
        manual_ref="p.5",
    )
eh = KH["enc"]
P.part(
    "encoder",
    "Encoder knob, black, hollow top",
    "encoder",
    dict(dia=t4(12.04), h=real(eh, "B07", "", 0.4)),
    dims=dict(
        opening_dia=est(8.0, "hidden", 1.5),
        top_dia=real(10.4, "B07", "under the round edge", 0.5),
        dish_dia=t4(6.45, "edge of the hollow"),
        dish_deep=est(0.6, "read from the shade", 0.4),
        flutes=real(12, "BD", "slim flutes", 2),
    ),
    look=dict(type="encoder", style="slim flutes, hollow top", cap_color="#18181a", body_color="#18181a"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B07+TOPD",
        tol=0.5,
        base="printed face",
        solids=[
            dict(
                rz=[
                    [0, 0.3],
                    [5.9, 0.3],
                    [6.02, 0.8],
                    [5.9, 2.5],
                    [5.25, R2(eh - 1.4)],
                    [5.0, R2(eh - 0.5)],
                    [4.4, eh],
                    [3.3, eh],
                    [2.2, R2(eh - 0.45)],
                    [0, R2(eh - 0.6)],
                ]
            )
        ]
        + [
            dict(
                cyl=[1.3, R2(eh - 4.0)],
                at=[R2(6.13 * math.sin(math.radians(a))), R2(6.13 * math.cos(math.radians(a))), 2.6],
                axis=[R2(-0.052 * math.sin(math.radians(a))), R2(-0.052 * math.cos(math.radians(a))), 0.9986],
                cut=True,
            )
            for a in range(0, 360, 30)
        ],
    ),
    material="black plastic",
    colour="#18181a",
    finish="satin black",
    detail=["No line and no colour: it turns without end and can be pressed."],
    motion=dict(kind="rotate", axis="z", endless=True, press_mm=est(0.5, "usual for such an encoder", 0.3)),
    refs=[("B07", "four of them close up"), ("BD", "close up"), ("TOPD", "plan"), ("SHOP", "browse knob PT1210623 on its own")],
    build=["Turn the body with its hollow top.", "Cut the slim flutes."],
    maker_part="PT1210623",
)
for id, n, nm, lab, sub, x, y in ENCS:
    P.put(
        "encoder",
        id,
        (t4(x), t4(y)),
        f"library {n}" if "load" in id else f"effects {n}",
        f"Deck {n} {nm}",
        label=lab,
        sublabel=sub,
        manual_ref="p.5",
    )

# ---- keys and pads ---------------------------------------------------------------------------------------------------------
KW = "#e9ebec"


def key(id, nm, w, d, h, ow, od, r, refs, num_, mat, detail, kind="button", ty="button", edge=0.5, what="", unk=()):
    P.part(
        id,
        nm,
        kind,
        dict(w=t4(w), d=t4(d), h=real(h, "B07" if kind == "button" else "B06", what or "edge of the key over the film", 0.4)),
        dims=dict(
            opening_w=t4(ow), opening_d=t4(od), opening_corner_r=t4(1.1, "", 0.2), edge_r=t4(edge, "round upper edge", 0.2)
        ),
        look=dict(type=ty, style="milky, lit from below", cap_color=KW),
        profile=dict(
            kind="solids",
            c="drw",
            src="TOPD",
            tol=0.3,
            base="printed face; the key goes on below it",
            solids=[dict(inset=[[0, -3.0], [0, R2(h - edge)], [R2(edge * 0.3), R2(h - edge * 0.35)], [edge, h]], w=w, d=d, r=r)],
        ),
        light=dict(colour="by key, see the control", where="the whole key glows"),
        material=mat,
        colour=KW,
        finish="milky white when off, satin",
        detail=detail,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual for such a key", 0.3)),
        refs=refs,
        build=["Rounded block in its opening, a thin dark gap round it.", "Light it as a whole."],
        unknown=list(unk),
        maker_part=num_,
    )


key(
    "key_rect",
    "Small lit key",
    11.37,
    6.27,
    KH["key"],
    12.37,
    7.28,
    0.64,
    [("B07", "eighteen of them, unlit"), ("BD", "lit"), ("TOPD", "plan"), ("SHOP", "rectangle key PT1210615 on its own")],
    "PT1210615",
    "milky plastic cap",
    ["Clear body with a milky top; unlit it is plain white."],
)
key(
    "key_square",
    "Square lit key (TOUCH FX, SHIFT)",
    11.37,
    11.37,
    KH["sq"],
    12.37,
    12.37,
    0.7,
    [("B07", "TOUCH FX close up"), ("B03", "both"), ("TOPD", "plan"), ("SHOP", "key PT1210614 on its own")],
    "PT1210614",
    "milky plastic cap",
    ["Same make as the small keys."],
)
key(
    "key_mode",
    "Pad mode key",
    11.84,
    11.4,
    KH["mode"],
    12.45,
    11.99,
    0.8,
    [("B07", "five close up"), ("B06", "close up"), ("TOPD", "plan"), ("SHOP", "rubber sheet RU1210603 with pads and mode keys")],
    "RU1210603",
    "milky silicone, one sheet with the eight pads",
    ["Moulded with the pads in one sheet."],
)
key(
    "pad",
    "Performance pad",
    21.07,
    21.07,
    KH["pad"],
    22.07,
    22.07,
    1.0,
    [("B06", "close up"), ("DPAD", "real unit"), ("TOPD", "plan"), ("SHOP", "rubber sheet RU1210603, FSR film OTFSR8KEY-RM07")],
    "RU1210603, OTFSR8KEY-RM07",
    "milky silicone, one sheet of eight pads and five mode keys for each deck",
    ["Flat top with a round edge.", "Pressure is read by a film of eight force sensors under the sheet."],
    kind="pad",
    ty="performance_pad",
    edge=0.8,
)
for id, sec, nm, lab, sub, x, y, c in KEYS:
    P.put("key_rect", id, (t4(x), t4(y)), sec, nm, label=lab, sublabel=sub, light=c, light_src="ORTHO", manual_ref="p.5")
for id, sec, nm, lab, sub, x, y, c in SCRKEYS:
    P.put("key_rect", id, (t4(x), t4(y)), sec, nm, label=lab, sublabel=sub, light=c, light_src="ORTHO", manual_ref="p.5")
for id, sec, nm, lab, x, y, c in SQK:
    P.put("key_square", id, (t4(x), t4(y)), sec, nm, label=lab, light=c, light_src="ORTHO", manual_ref="p.5")
for n in (1, 2):
    for i, (a, b, c) in enumerate(MODES):
        P.put(
            "key_mode",
            f"deck{n}.pad_mode_{i + 1}",
            (t4(MX[n][i]), t4(MY)),
            f"pads {n}",
            f"Deck {n} pad mode {a} / {b}",
            label=a,
            sublabel=b,
            light=c,
            light_src="ORTHO",
            manual_ref="p.5",
        )
    for i in range(8):
        P.put(
            "pad",
            f"deck{n}.pad_{i + 1}",
            (t4(PX[n][i % 4]), t4(PY[i // 4])),
            f"pads {n}",
            f"Deck {n} pad {i + 1}",
            light=PADC[i],
            light_src="ORTHO",
            manual_ref="p.5",
        )

# ---- screen ----------------------------------------------------------------------------------------------------------------
SH = 0.2
P.part(
    "screen",
    "Screen module: black frame with window, two keys in it",
    "display",
    dict(
        w=t4(77.87), d=t4(138.31), h=real(SH, "B07", "its face over the film, read as -0.1 to 0.3 in five solved pictures", 0.3)
    ),
    dims=dict(
        corner_r=t4(1.92),
        active_w=pub(54, "SHEET", "screen 54 x 95 mm; drawn 54.04"),
        active_h=pub(95, "SHEET", "drawn 95.39"),
        active_y=t4(94.69, "its middle from the rear edge"),
        key_opening_w=t4(12.37),
        key_opening_d=t4(7.28),
        module_depth=est(9.0, "part TFTUMSH-9214MD seen from above only", 4),
    ),
    look=dict(type="display", style="dark window"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOPD",
        tol=0.3,
        base="printed face; the module goes on below it",
        solids=[
            dict(
                xy=rrect(-38.935, -69.155, 38.935, 69.155, 1.92),
                holes=[cr(130.44 - CEN, 32.08 - 80.14, 12.37, 7.28, 1.14), cr(154.57 - CEN, 32.08 - 80.14, 12.37, 7.28, 1.14)],
                h=R2(6 + SH),
                at=[0, 0, -6.0],
            ),
            dict(xy=rrect(-27.02, 46.99 - 80.14, 27.02, 142.38 - 80.14, 0.5), h=0.03, at=[0, 0, SH], colour="#0a0b0d"),
        ],
    ),
    material="black plastic frame, plastic window",
    colour="#141517",
    finish="frame smooth and dark, window glossy",
    light=dict(colour="#ffffff", where="the 54 x 95 mm picture"),
    detail=[
        "Frame and window are one flat black face; the picture area shows only when it is on.",
        "A protective film with a small round tab lies on the bonedo test unit: leave it off.",
        "The keys VIEW and EFFECTS stand in this module, not in the plate.",
    ],
    refs=[
        ("B07", "module close up"),
        ("BD", "switched on"),
        ("TOPD", "outline and picture area"),
        ("SHEET", "screen 54 x 95 mm"),
        ("SHOP", "module TFTUMSH-9214MD on its own"),
    ],
    build=[
        "Flat rounded block with two key openings, set into the plate with a thin dark line round it.",
        "Picture area as a separate surface.",
    ],
    maker_part="TFTUMSH-9214MD",
)
P.put("screen", "screen.touch", (t4(CEN), t4(80.14)), "screen", "Touch screen", active=[54, 95], manual_ref="p.5")

# ---- paddles ---------------------------------------------------------------------------------------------------------------
PDX, PDY = (104.87, 180.13), 174.47
PT, PB = 12.8, 0.2  # top of the alu bar over the film
P.part(
    "paddle_frame",
    "Black well round each paddle",
    "bezel",
    dict(w=t4(33.12), d=t4(33.12), h=est(16.0, "depth of the well is hidden by the paddle", 5)),
    dims=dict(
        corner_r=t4(1.76),
        opening=t4(29.82, "inner edge of the rim"),
        bottom_opening=t4(25.1, "the walls lean in"),
        rim_h=real(0.3, "B07", "rim over the plate", 0.3),
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOPD",
        tol=0.4,
        base="its lower end; the rim stands 0.3 over the plate",
        solids=[
            dict(inset=[[0, 0], [0, 15.7], [0.3, 16.0]], w=33.1, d=33.1, r=1.7),
            dict(inset=[[2.4, -0.1], [2.3, 1.0], [0, 16.1]], w=29.82, d=29.82, r=1.5, cut=True),
        ],
    ),
    material="black plastic",
    colour="#101113",
    finish="satin black",
    refs=[("B07", "both close up"), ("TOPD", "plan"), ("SHOP", "fixed frame PT1204401 on its own")],
    build=["Square frame, its four walls lean inward on the way down."],
    maker_part="PT1204401",
    unknown=["depth"],
)
RD, DZ = 13.2, -14.9  # drum: through the foot of the stem and the round light, both met in three solved pictures
P.part(
    "paddle",
    "Effect paddle: metal bar on a black drum",
    "lever",
    dict(
        w=t4(24.3, "drum"),
        d=t4(24.6, "drum as seen in the well"),
        h=real(
            PT,
            "B07",
            "top of the metal bar over the film, met in three solved pictures; its slot comes out at 12.6 (HERO and B07) and 13.1 (HERO and B03)",
            0.6,
        ),
    ),
    dims=dict(
        opening_w=t4(33.12, "the frame of the well"),
        opening_d=t4(33.12),
        opening_corner_r=t4(1.76),
        bar_w=real(21.7, "B03", "metal bar; the MKII drawing has 23.0", 0.5),
        bar_d=real(7.7, "B03", "the MKII drawing has 9.0", 0.5),
        slot_w=t4(15.4, "light slot in the bar", 0.3),
        bar_edge=real(1.2, "B07", "side of the metal", 0.4),
        stem_foot_w=real(23.4, "B03", "black stem at the drum", 0.5),
        stem_foot_d=real(10.4, "B07", "twice its front edge from the middle", 1.0),
        slot_d=t4(1.5),
        mark_top_w=t4(4.12, "small light behind the bar"),
        mark_top_d=t4(0.94),
        mark_bottom=t4(2.14, "small round light in front of the bar", 0.3),
        drum_r=real(RD, "B07", "through the foot of the stem (2.5 under the film) and the round light (5.8 under it)", 1.5),
        drum_axis_z=real(DZ, "B07", "under the film", 1.5),
    ),
    look=dict(type="paddle_lever", style="metal bar with a light slot", cap_color="#c9ccd0"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B07+TOPD",
        tol=0.8,
        base="printed face; the drum goes on below it",
        solids=[
            dict(cyl=[2 * RD, 24.3], at=[-12.15, 0, DZ], axis=[1, 0, 0], within=dict(box=[24.3, 24.6, 15.5], at=[0, 0, -15.6])),
            dict(inset=[[0, -4.0], [0, -2.5], [1.1, 11.8], [1.1, 12.2]], w=23.4, d=10.4, r=2.0),
            dict(
                inset=[[0.2, 11.5], [0, 11.8], [0, R2(PT - 0.5)], [0.6, PT]],
                w=21.7,
                d=7.7,
                r=1.5,
                at=[0, -0.6, 0],
                colour="#c9ccd0",
                metal=True,
            ),
            dict(box=[15.4, 1.5, 0.06], r=0.74, at=[0, -0.7, PT], colour="#2b2d2f"),
            dict(box=[4.12, 0.94, 0.1], r=0.2, at=[0, -9.75, R2(DZ + (RD**2 - 9.75**2) ** 0.5 - 0.03)], colour="#3d4042"),
            dict(xy=circle(0, 0, 2.1, 20), h=0.1, at=[0, 9.55, R2(DZ + (RD**2 - 9.55**2) ** 0.5 - 0.03)], colour="#3d4042"),
        ],
    ),
    light=dict(colour="#59f86c", where="slot in the bar, mark behind it, dot in front of it"),
    material="die-cast bar on a black plastic drum",
    colour="#151617",
    finish="bar fine silver, drum satin black",
    detail=[
        "The bar stands on a black drum that turns in the well.",
        "A slot along the bar lights up, as well as a short mark behind and a dot in front of it.",
    ],
    motion=dict(kind="tilt", axis="x", max_deg=est(20, "three positions: up is momentary, down locks", 8), positions=3),
    refs=[
        ("B07", "both close up"),
        ("ORTHO", "lit, from above"),
        ("TOPD", "plan"),
        ("SHOP", "paddle MT1210601 and its light guide PT1210612 on their own"),
    ],
    build=[
        "Drum with a level axis across the unit, only its top shows.",
        "Black stem with the metal bar on it.",
        "Slot and two marks as lights.",
    ],
    unknown=["exact swing"],
    maker_part="MT1210601, PT1210612",
)
for n, x in ((1, PDX[0]), (2, PDX[1])):
    P.place("paddle_frame", f"paddle_frame_{n}", t4(x), t4(PDY), R2(88.41 - 15.7))
    P.put(
        "paddle",
        f"deck{n}.fx_paddle",
        (t4(x), t4(PDY)),
        "effects",
        f"Deck {n} effects paddle",
        label="EFFECTS",
        light="#59f86c",
        light_src="ORTHO",
        manual_ref="p.5",
    )

# ---- faders ----------------------------------------------------------------------------------------------------------------
c_ = KH["cap"]
b_ = 2.3
WIDE = [
    [-11.09, b_],
    [11.09, b_],
    [10.4, c_ - 2.0],
    [10.15, c_ - 1.0],
    [9.7, c_ - 0.35],
    [8.9, c_],
    [-8.9, c_],
    [-9.7, c_ - 0.35],
    [-10.15, c_ - 1.0],
    [-10.4, c_ - 2.0],
]
NH = [
    [5.93, b_],
    [5.3, b_ + 2.8],
    [4.85, b_ + 5.9],
    [4.42, b_ + 8.9],
    [4.12, c_ - 3.1],
    [3.9, c_ - 1.9],
    [3.45, c_ - 0.9],
    [2.95, c_ - 0.3],
    [2.3, c_],
]
NAR = NH + [[-a, b] for a, b in NH[::-1]]
WIDE, NAR = [[R2(a), R2(b)] for a, b in WIDE], [[R2(a), R2(b)] for a, b in NAR]
P.part(
    "fader_cap",
    "Fader cap (two channel faders and the crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=t4(22.18, "length"),
            d=t4(11.87, "width"),
            h=real(c_, "B09", "top of the cap over the film, read on all three caps in a solved photo", 0.7),
            color="#141517",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    dims=dict(
        base_above_panel=real(b_, "FRONT", "gap under the cap", 0.4),
        top_flat_l=t4(18.8),
        top_flat_w=t4(4.64),
        top_line_l=t4(17.6, "white line on top", 0.4),
        top_line_w=t4(1.4),
        end_line_w=real(1.4, "B09", "white line down both narrow ends", 0.4),
        end_line_top=real(c_ - 4.6, "B09", "it starts here with a round end", 0.8),
        blade_w=real(4.5, "FRONT", "bright metal blade under the cap", 1.5),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOPD+B09",
        tol=0.4,
        base="printed face; long side along x",
        solids=[
            dict(pts=WIDE, d=14, within=[dict(pts=NAR, d=26, turn=90), dict(box=[22.18, 11.87, 22], r=1.6)], round=0.35),
            dict(box=[17.6, 1.4, 0.08], r=0.65, at=[0, 0, c_ - 0.05], colour=WHITE),
        ]
        + [
            dict(
                pts=[[R2(s * a), R2(b)] for a, b in ((11.14, b_ + 0.1), (10.62, c_ - 4.6), (10.2, c_ - 4.6), (10.6, b_ + 0.1))],
                d=1.4,
                colour=WHITE,
            )
            for s in (1, -1)
        ]
        + [dict(box=[4.5, 1.2, 8.0], at=[0, 0, -5.9], colour="#a8abab", metal=True)],
    ),
    material="black plastic",
    colour="#141517",
    finish="satin black, white lines",
    detail=[
        "Long saddle with steep sides.",
        "White line along the top and one down each narrow end.",
        "Rides about 2 mm over the film on a metal blade.",
    ],
    motion=dict(
        kind="slide",
        axis="along the slot",
        travel_mm=tp(45, "SHOP", "name of part TWVRMAGF02: slide 45 mm; the slot is 52.2 mm long", 1),
    ),
    mount="pushed on the blade of the magnetic fader",
    refs=[
        ("B09", "all three close up"),
        ("DFAD", "faders of a real unit"),
        ("TOPD", "plan"),
        ("FRONT", "from the front"),
        ("SHOP", "cap PT1210611, faders TWVRMAGF01 and TWVRMAGF02 on their own"),
    ],
    build=["Body that both outlines share, edges round.", "White lines.", "Turn it by 90 degrees for the crossfader."],
    maker_part="PT1210611, TWVRMAGF01, TWVRMAGF02",
)
for n, (x, y, w, d) in enumerate(SLOTS[:2], 1):
    P.put(
        "fader_cap",
        f"deck{n}.channel_fader",
        (t4(x), t4(325.62, "as drawn, in the middle")),
        "faders",
        f"Deck {n} fader",
        slot=dict(x=x, y0=R2(y - d / 2), y1=R2(y + d / 2), w=w, r=1.66),
        manual_ref="p.5",
    )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (t4(CEN, "as drawn, in the middle"), t4(383.83)),
    "faders",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=383.83, x0=R2(CEN - 26.1), x1=R2(CEN + 26.1), w=3.36, r=1.66),
    manual_ref="p.5",
)

# ---- level lights ----------------------------------------------------------------------------------------------------------
P.part(
    "led_lens",
    "Level light",
    "lens",
    dict(dia=t4(2.01), h=real(0.1, "B07", "level with the film", 0.3)),
    dims=dict(opening_dia=t4(2.05)),
    look=dict(type="lamp", style="small round light"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="TOPD",
        tol=0.3,
        base="printed face",
        rz=[[0, -2.0], [1.0, -2.0], [1.0, 0.05], [0.85, 0.1], [0, 0.1]],
    ),
    light=dict(colour="red, amber or green by place"),
    material="diffuse plastic",
    colour="#9a9c9a",
    finish="dull; faint red, yellow or green tint when off",
    detail=["From the rear: one red, two amber, five green."],
    refs=[("TOPD", "place and size"), ("B07", "unlit"), ("ORTHO", "lit")],
    build=["Small round light level with the film."],
)
for g, sec, x, ys in LEDS:
    for i, y in enumerate(ys):
        c = "#ff3b30" if i == 0 else "#ffab2e" if i < 3 else "#3ee86a"
        P.put(
            "led_lens",
            f"{g}.{8 - i}",
            (
                (
                    t4(x)
                    if "mic" not in g and "mix" not in g
                    else drw(x, "OWN_T", "only in the own drawing; the straight photo gives the same", 0.4)
                ),
                t4(y),
            ),
            sec,
            f'{g.replace(".", " ")} light {8 - i}',
            light=c,
            light_src="ORTHO",
        )

# ---- front wall ------------------------------------------------------------------------------------------------------------
FK = [
    ("front.mic2_level", "Mic 2 level", "LEVEL", "white", 72.43, 52.93, "n"),
    ("front.mic2_tone", "Mic 2 tone", "TONE", "grey", 72.4, 26.43, "t"),
    ("front.mic1_echo", "Mic 1 echo amount", "MIC 1 ECHO", "blue", 40.27, 26.33, "n"),
    ("front.contour_1", "Deck 1 fader contour", "DECK 1", "grey", 107.58, 53.03, "s"),
    ("front.contour_x", "Crossfader contour", "CROSSFADER", "grey", 142.73, 53.03, "s"),
    ("front.contour_2", "Deck 2 fader contour", "DECK 2", "grey", 177.83, 53.03, "s"),
]
for id, nm, lab, col, x, z, sc in FK:
    P.put(
        "knob_" + col,
        id,
        (front(x, "middle of its printed scale"), front(FZ(z), "middle of its printed scale", 0.5)),
        "front",
        nm,
        face="front",
        label=lab,
        scale=dict(ends=["SLOW", "FAST"], dots=True) if sc == "s" else SCALE[sc],
        color_src="B09",
        manual_ref="p.9",
    )


def slide(id, nm, vertical, src, w, h, lw, lh, refs, col, move):
    P.part(
        id,
        nm,
        "switch",
        dict(w=src(w, "slot in the wall"), hgt=src(h, "slot in the wall"), protrude=real(1.6, "B09", "lever over the wall", 0.7)),
        dims=dict(lever_w=src(lw, "lever"), lever_h=src(lh, "lever"), travel=src(move, "end to end", 0.5)),
        look=dict(type="switch", style="slide", cap_color=col),
        profile=dict(
            kind="solids",
            c="photo",
            src=src(1).src,
            tol=0.4,
            base="face of the wall; the lever stands " + ("up" if vertical else "on the left"),
            solids=[
                dict(box=[w, h, 0.05], colour="#050505"),
                dict(box=[lw, lh, 1.6], at=[0, R2(-move / 2), 0] if vertical else [R2(-move / 2), 0, 0], bevel=0.15, colour=col),
            ],
        ),
        material="plastic lever in a slot",
        colour=col,
        finish="matt",
        detail=["Fine ribs across the lever."],
        motion=dict(kind="slide", axis="up and down" if vertical else "left and right", travel_mm=src(move, "", 0.5)),
        refs=refs,
        build=["Dark slot, small lever block at one end."],
    )


slide(
    "slide_front",
    "Slide switch in the front wall",
    False,
    front,
    6.2,
    3.4,
    2.15,
    2.4,
    [("FRONT", "four of them"), ("B09", "real unit, cream levers"), ("OWN_F", "own drawing")],
    "#e6e0cb",
    2.6,
)
for id, nm, lab, x, z in (
    ("front.reverse_1", "Deck 1 fader reverse", "REVERSE", 107.2, 20.95),
    ("front.reverse_x", "Crossfader reverse", "REVERSE", 142.35, 20.95),
    ("front.reverse_2", "Deck 2 fader reverse", "REVERSE", 177.45, 20.95),
    ("front.deck_swap", "Deck swap", "DECK SWAP", 205.75, 47.1),
):
    P.put(
        "slide_front",
        id,
        (front(x), front(FZ(z), "", 0.5)),
        "front",
        nm,
        face="front",
        label=lab,
        positions=["OFF", "ON"],
        manual_ref="p.9",
    )
P.part(
    "toggle",
    "MIC 2 ON toggle switch",
    "switch",
    dict(dia=front(6.4, "nut", 0.4), protrude=real(11.5, "B09", "tip of the lever", 1.0)),
    dims=dict(
        bush_out=real(4.0, "B09", "front of the bush over the wall", 0.7),
        nut_flats=front(5.9, "two flat sides", 0.4),
        lever_dia=front(1.9, "lever, thicker at its tip", 0.4),
        lean_deg=est(8, "the lever on the photo stands almost level", 6),
    ),
    look=dict(type="switch", style="toggle", cap_color="#c5c6c4"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B09+FRONT",
        tol=0.6,
        base="face of the wall; the lever leans down",
        solids=[
            dict(xy=circle(0, 0, 6.4, 32), holes=[circle(0, 0, 3.0, 20)], h=0.5, colour="#8f8f8a", metal=True),
            dict(
                rz=[[1.6, 1.0], [1.6, 0], [2.95, 0], [2.95, 3.6], [2.6, 4.0], [2.1, 4.0], [1.6, 3.4], [1.6, 1.0]],
                metal=True,
                colour="#b9bab6",
            ),
            dict(
                rz=[[0, 0], [0.75, 0], [0.8, 6.5], [1.05, 10.0], [0.8, 11.2], [0, 11.5]],
                at=[0, 0, 0.1],
                axis=[0, 0.139, 0.99],
                metal=True,
                colour="#c5c6c4",
            ),
        ],
    ),
    material="nickel-plated brass",
    colour="#c5c6c4",
    finish="bright nickel",
    detail=["Short bush with a slim lever.", "The launch pictures show a red washer under it, the sold unit does not."],
    motion=dict(kind="tilt", positions=2, max_deg=est(20, "up or down", 8)),
    refs=[("B09", "real unit"), ("FRONT", "launch unit from the front"), ("OWN_F", "own drawing")],
    build=["Washer, bush, leaning lever with a round tip."],
)
P.put(
    "toggle",
    "front.mic2_on",
    (front(40.27), front(FZ(49.63), "", 0.5)),
    "front",
    "Mic 2 on",
    face="front",
    label="ON",
    manual_ref="p.9",
)


def jack(id, nm, src, flats, corner, out, bush, refs, pn=None):
    P.part(
        id,
        nm,
        "socket",
        dict(
            dia=src(corner, "nut over its corners"),
            protrude=real(out, "B09" if id == "jack_front" else "B10", "front of the threaded bush", 0.8),
        ),
        dims=dict(
            washer_dia=src(corner + (0.6 if id == "jack_front" else 0), "washer under the nut", 0.4),
            nut_flats=src(flats, "nut", 0.4),
            nut_h=est(2.2, "usual for this nut", 0.6),
            bush_dia=src(bush, "thread", 0.3),
            hole_dia=src(6.5, "hole"),
        ),
        look=dict(type="socket", style="jack_6.35"),
        profile=dict(
            kind="solids",
            c="photo",
            src=src(1).src,
            tol=0.4,
            base="face of the wall",
            solids=[
                dict(
                    xy=circle(0, 0, corner + 0.4, 48), holes=[circle(0, 0, bush - 0.2, 30)], h=0.5, colour="#b7b4a9", metal=True
                ),
                dict(
                    xy=hexa(flats, 15),
                    holes=[circle(0, 0, bush - 0.2, 30)],
                    h=2.2,
                    at=[0, 0, 0.5],
                    round=0.2,
                    colour="#c4c1b6",
                    metal=True,
                ),
                dict(
                    rz=[
                        [3.25, 0.2],
                        [bush / 2, 0.2],
                        [bush / 2, R2(out - 0.5)],
                        [bush / 2 - 0.5, out],
                        [3.6, out],
                        [3.25, R2(out - 0.4)],
                        [3.25, 0.2],
                    ],
                    colour="#c4c1b6",
                    metal=True,
                ),
                dict(cyl=[6.5, 0.3], at=[0, 0, 0.6], colour="#030303"),
            ],
        ),
        material="nickel-plated brass",
        colour="#c4c1b6",
        finish="bright nickel",
        detail=["Fine thread on the bush, hexagon nut, flat washer."],
        refs=refs,
        build=["Washer, nut, threaded bush, dark hole."],
        standard="6.35 mm socket",
    )


jack(
    "jack_front",
    "1/4 in socket in the front wall",
    front,
    12.4,
    13.5,
    7.5,
    9.4,
    [("FRONT", "both from the front"), ("B09", "real unit"), ("OWN_F", "own drawing")],
)
jack(
    "jack_rear",
    "1/4 in socket in the rear wall (BOOTH)",
    rear,
    13.1,
    14.1,
    7.0,
    9.73,
    [("REAR", "both from the front"), ("B10", "real unit"), ("REARD", "drawing")],
)
P.part(
    "jack_mini",
    "3.5 mm socket in the front wall",
    "socket",
    dict(dia=front(6.2, "bright bush"), protrude=real(3.4, "B09", "bush over the wall", 0.7)),
    dims=dict(hole_dia=front(3.6, "hole")),
    look=dict(type="socket", style="jack_3.5"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.4,
        base="face of the wall",
        solids=[
            dict(rz=[[1.8, 0], [3.1, 0], [3.1, 3.0], [2.7, 3.4], [2.2, 3.4], [1.8, 2.9], [1.8, 0]], colour="#c4c1b6", metal=True),
            dict(cyl=[3.6, 0.2], colour="#030303"),
        ],
    ),
    material="nickel-plated brass",
    colour="#c4c1b6",
    finish="bright nickel",
    refs=[("FRONT", "from the front"), ("B09", "real unit")],
    build=["Round bush with a dark hole."],
    standard="3.5 mm socket",
)
P.put(
    "jack_mini",
    "front.phones_mini",
    (front(228.13), front(FZ(49.87), "", 0.5)),
    "front",
    "Headphones 3.5 mm",
    face="front",
    label="HEADPHONES",
    manual_ref="p.9",
)
P.put(
    "jack_front",
    "front.phones",
    (front(250.3), front(FZ(49.5), "", 0.5)),
    "front",
    "Headphones 1/4 in",
    face="front",
    label="HEADPHONES",
    manual_ref="p.9",
)
P.put(
    "jack_front",
    "front.footswitch",
    (front(205.8), front(FZ(23.2), "", 0.5)),
    "front",
    "Footswitch",
    face="front",
    label="FOOTSWITCH",
    manual_ref="p.9",
)
P.part(
    "wall_screw",
    "Black pan-head Phillips screw (walls and ends)",
    "screw",
    dict(dia=front(5.2, "head"), h=est(1.9, "usual head of an M3 screw", 0.5)),
    dims=dict(cross=front(2.9, "cross", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.4,
        base="face of the wall",
        solids=[dict(rz=[[0, 0], [2.6, 0], [2.6, 0.7], [2.3, 1.35], [1.6, 1.75], [0, 1.9]])] + CROSS(2.9, 0.75, 2.0, 1.2),
    ),
    material="steel, black",
    colour="#1b1c1e",
    finish="satin black",
    refs=[("FRONT", "three from the front"), ("REAR", "seven"), ("B09", "real unit"), ("LEND", "the one on the end wall")],
    build=["Low round head with a cross."],
)
P.part(
    "socket_screw",
    "Black screw at the sockets (XLR, combo, RCA blocks)",
    "screw",
    dict(dia=rear(5.8, "head"), h=est(1.9, "flat round head", 0.5)),
    dims=dict(cross=rear(3.1, "cross", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.4,
        base="face of the wall",
        solids=[dict(rz=[[0, 0], [2.9, 0], [2.9, 0.5], [2.55, 1.2], [1.7, 1.7], [0, 1.9]])] + CROSS(3.1, 0.8, 2.0, 1.2),
    ),
    material="steel, black",
    colour="#26272a",
    finish="satin black",
    refs=[("REAR", "eleven from the front"), ("B10", "real unit")],
    build=["As the wall screw, a little wider."],
)
for i, (x, z) in enumerate(((30.0, 48.4), (125.07, 22.0), (218.0, 48.4)), 1):
    P.place("wall_screw", f"front_screw_{i}", front(x), 413.5, front(FZ(z), "", 0.5), face="front", rot=20 * i)
for i, (x, z) in enumerate(((74.93, 60.4), (108.8, 60.4), (161.75, 60.4), (230.1, 60.4), (18.1, 48.7), (17.95, 18.4)), 1):
    P.place("wall_screw", f"rear_screw_{i}", rear(x), 0.4, rear(z), face="rear", rot=25 * i)
for i, (x, z) in enumerate(
    (
        (46.7, 70.1),
        (26.6, 47.3),
        (46.7, 38.6),
        (26.6, 15.6),
        (68.25, 29.2),
        (101.9, 29.2),
        (135.5, 29.2),
        (176.8, 18.1),
        (196.6, 38.0),
        (204.4, 18.1),
        (224.4, 38.0),
    ),
    1,
):
    P.place("socket_screw", f"socket_screw_{i}", rear(x), 0.4, rear(z), face="rear", rot=20 * i)
for s, x in (("left", 0.0), ("right", 285.0)):
    P.place(
        "wall_screw",
        f"{s}_screw",
        x,
        real(401.6, "M2SIDE", "same place on the pictures of this version", 0.8),
        real(78.8, "M2SIDE", "", 0.8),
        face=s,
        rot=20,
    )

# ---- rear wall -------------------------------------------------------------------------------------------------------------
P.part(
    "xlr_male",
    "XLR output, male, three gold pins",
    "socket",
    dict(dia=r7(22.08, "round body"), protrude=rear(1.2, "ring over the wall", 1.0)),
    dims=dict(
        cup_dia=r7(16.06),
        cup_deep=est(13, "usual for such a socket", 3),
        pin_dia=r7(2.39),
        pin_from_middle=r7(4.07, "left, right and below"),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        c="drw",
        src="REARD",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(rz=[[8.03, -6], [11.04, -6], [11.04, 0.8], [10.6, 1.2], [8.4, 1.2], [8.03, 0.8], [8.03, -6]], colour="#1b1c1e"),
            dict(cyl=[16.0, 0.3], at=[0, 0, -5.9], colour="#070708"),
        ]
        + [
            dict(rz=[[0, -5.8], [1.19, -5.8], [1.19, -1.6], [0.8, -1.1], [0, -1.0]], at=[a, b, 0], colour="#c9a55c", metal=True)
            for a, b in ((-4.07, 0), (4.07, 0), (0, 3.97))
        ],
    ),
    material="black plastic, gold-plated pins",
    colour="#1b1c1e",
    finish="satin black, gold pins",
    refs=[("REAR", "both from the front"), ("REARD", "places and sizes"), ("B10", "real unit")],
    build=["Black ring with a deep cup, three gold pins."],
    standard="XLR-3 male",
)
for n, x in (("left", 186.71), ("right", 214.36)):
    P.put(
        "xlr_male", f"rear.main_{n}", (r7(x), r7(28.08)), "rear", f"Main out {n}", face="rear", label=n.upper(), manual_ref="p.8"
    )
for n, z in (("l", 41.17), ("r", 22.05)):
    P.put(
        "jack_rear",
        f"rear.booth_{n}",
        (r7(161.85), r7(z)),
        "rear",
        f"Booth out {n.upper()}",
        face="rear",
        label="BOOTH",
        sublabel=n.upper(),
        manual_ref="p.8",
    )
GOLD = "#c2a66a"
for id, nm, c, w in (("rca_white", "RCA socket, white", "#eef0ee", "left"), ("rca_red", "RCA socket, red", "#d3202c", "right")):
    P.part(
        id,
        nm,
        "socket",
        dict(dia=r7(10.54, "collar"), protrude=real(9.0, "B10", "front of the barrel", 1.0)),
        dims=dict(
            wall_hole=r7(11.14),
            barrel_dia=r7(8.33),
            insert_dia=r7(6.32),
            hole_dia=r7(3.31),
            notches=rear(2, "gaps in the collar, at upper left and lower right", 1),
        ),
        look=dict(type="socket", style="rca", insert_color=c),
        profile=dict(
            kind="solids",
            c="drw",
            src="REARD+REAR",
            tol=0.4,
            base="face of the rear wall",
            solids=[
                dict(
                    rz=[[4.2, -0.5], [5.27, -0.5], [5.27, 1.4], [4.9, 1.8], [4.2, 1.8], [4.2, -0.5]], colour="#c9c4b4", metal=True
                )
            ]
            + [
                dict(
                    box=[1.1, 2.4, 3.0],
                    at=[R2(5.0 * math.sin(math.radians(a))), R2(5.0 * math.cos(math.radians(a))), -0.6],
                    turn=-a,
                    cut=True,
                )
                for a in (45, 225)
            ]
            + [
                dict(rz=[[3.16, 0], [4.165, 0], [4.165, 8.5], [3.85, 9.0], [3.16, 8.7], [3.16, 0]], colour=GOLD, metal=True),
                dict(rz=[[1.65, 0], [3.16, 0], [3.16, 8.0], [2.8, 8.4], [1.95, 8.4], [1.65, 8.0], [1.65, 0]], colour=c),
                dict(cyl=[3.3, 0.4], at=[0, 0, 3.0], colour="#030303"),
            ],
        ),
        material="gold-plated brass, plastic insert",
        colour=GOLD,
        finish="polished pale gold, glossy insert",
        detail=[f"{w.capitalize()} channel. Four sockets are one block with one screw in the middle."],
        refs=[("REAR", "twelve from the front"), ("REARD", "places and sizes"), ("B10", "real unit")],
        build=["Turn collar, barrel and insert, leave the pin hole black."],
        standard="RCA",
    )
for x, k, nm, sec in (
    (61.28, "deck1_phcd", "Deck 1 PH/CD", "PH/CD"),
    (75.33, "deck1_aux", "Deck 1 AUX", "AUX"),
    (94.9, "deck2_phcd", "Deck 2 PH/CD", "PH/CD"),
    (108.95, "deck2_aux", "Deck 2 AUX", "AUX"),
    (128.52, "session_in", "Session in", "IN"),
    (142.57, "session_out", "Session out", "OUT"),
):
    P.put(
        "rca_white",
        f"rear.{k}_l",
        (r7(x), r7(36.1)),
        "rear",
        nm + " left",
        face="rear",
        label=sec,
        sublabel="L",
        manual_ref="p.8",
    )
    P.put(
        "rca_red",
        f"rear.{k}_r",
        (r7(x), r7(22.05)),
        "rear",
        nm + " right",
        face="rear",
        label=sec,
        sublabel="R",
        manual_ref="p.8",
    )
P.part(
    "combo",
    "MIC socket: XLR and 1/4 in combination",
    "socket",
    dict(dia=r7(23.58, "round body"), protrude=rear(2.2, "ring over the wall", 1.0)),
    dims=dict(
        wall_hole=r7(24.08),
        inner_ring_dia=rear(20.4, "inside edge of the outer ring", 0.5),
        core_dia=rear(15.6, "round core with the holes", 0.5),
        jack_dia=rear(6.5, "middle hole", 0.5),
        pin_holes=rear(2.4, "three", 0.4),
        pin_from_middle=rear(4.4, "", 0.5),
    ),
    look=dict(type="socket", style="combo"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+REARD",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(rz=[[10.2, -4], [11.79, -4], [11.79, 1.6], [11.2, 2.2], [10.6, 2.2], [10.2, 1.6], [10.2, -4]], colour="#1b1c1e"),
            dict(cyl=[20.4, 0.3], at=[0, 0, -4.0], colour="#08080a"),
            dict(cyl=[15.6, 5.0], at=[0, 0, -4.0], colour="#17181a"),
            dict(cyl=[6.5, 9], at=[0, 0, -3.6], cut=True),
        ]
        + [dict(cyl=[2.4, 9], at=[a, b, -3.6], cut=True) for a, b in ((-4.4, 0.2), (4.4, 0.2), (0, 4.3))]
        + [dict(box=[3.0, 2.2, 1.4], at=[0, -8.3, -0.4], colour="#1b1c1e")],
    ),
    material="black plastic",
    colour="#1b1c1e",
    finish="satin black",
    detail=["The maker name of the socket is moulded over the holes: leave it out.", "A release tab stands at the top."],
    refs=[("REAR", "both from the front"), ("REARD", "places"), ("B10", "real unit")],
    build=["Outer ring, dark ring gap, round core with one big and three small holes."],
    standard="XLR / 6.35 mm combo",
)
for n, z in ((1, 58.64), (2, 27.06)):
    P.put("combo", f"rear.mic{n}", (r7(36.95), r7(z)), "rear", f"Mic {n} input", face="rear", label=f"MIC {n}", manual_ref="p.8")
P.part(
    "ground_post",
    "Phono ground post",
    "terminal",
    dict(
        dia=r7(12.74),
        protrude=real(
            9.3,
            "M2SIDE",
            "what is left of 445 mm behind the case; the straight picture from above gives 12 with its perspective",
            1.5,
        ),
    ),
    dims=dict(front_dia=rear(10.4, "dull face", 0.3), edge=r7(1.08, "polished rounded edge")),
    look=dict(type="terminal", style="knurled thumb nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+SFLAT",
        tol=0.8,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [5.0, 0],
                    [5.0, 1.6],
                    [4.6, 2.0],
                    [6.1, 2.2],
                    [6.37, 2.5],
                    [6.37, 7.4],
                    [6.1, 8.0],
                    [5.5, 8.6],
                    [5.25, 9.2],
                    [5.1, 9.3],
                    [0, 9.3],
                ],
                colour="#bdbcb8",
                metal=True,
            )
        ],
    ),
    material="nickel-plated metal",
    colour="#bdbcb8",
    finish="bright edge, fine turning rings on the face, knurled side",
    refs=[
        ("REAR", "both from the front"),
        ("SFLAT", "both from above, knurl visible"),
        ("REARD", "places"),
        ("B10", "real unit"),
    ],
    build=["Turned nut, side knurled, face with fine rings."],
    unknown=["exact outline from the side"],
)
for n, x in ((1, 87.86), (2, 119.62)):
    P.put(
        "ground_post",
        f"rear.ground_{n}",
        (r7(x), r7(63.34)),
        "rear",
        f"Phono ground {n}",
        face="rear",
        label="PHONO GROUNDS",
        manual_ref="p.8",
    )
slide(
    "slide_rear",
    "Slide switch in the rear wall, level (PH / CD)",
    False,
    rear,
    6.02,
    3.21,
    2.2,
    2.4,
    [("REAR", "both from the front"), ("REARD", "slot"), ("B10", "real unit")],
    "#e6e4da",
    2.4,
)
slide(
    "slide_mic",
    "Slide switch in the rear wall, upright (LINE / MIC)",
    True,
    rear,
    3.21,
    6.02,
    2.5,
    2.2,
    [("REAR", "both from the front"), ("REARD", "slot"), ("B10", "real unit")],
    "#e6e4da",
    2.4,
)
for n, x in ((1, 61.28), (2, 94.9)):
    P.put(
        "slide_rear",
        f"rear.phcd_{n}",
        (r7(x), r7(49.95)),
        "rear",
        f"Deck {n} phono or CD level",
        face="rear",
        positions=["PH", "CD"],
        manual_ref="p.8",
    )
for n, z in ((1, 64.66), (2, 33.08)):
    P.put(
        "slide_mic",
        f"rear.mic_line_{n}",
        (r7(17.61), r7(z)),
        "rear",
        f"Mic {n} line or mic level",
        face="rear",
        positions=["LINE", "MIC"],
        manual_ref="p.8",
    )
P.part(
    "usb_b",
    "USB type B socket, orange inside",
    "socket",
    dict(
        w=r7(13.65, "hole in the wall"),
        hgt=r7(12.23, "hole in the wall"),
        protrude=est(0.3, "the shell ends about level with the wall", 0.5),
    ),
    dims=dict(shell_w=r7(12.04), shell_h=r7(11.43), mouth_w=r7(9.28), mouth_h=r7(8.68), tongue_w=r7(5.92), tongue_h=r7(3.71)),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        c="drw",
        src="REARD",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(box=[13.65, 12.23, 0.04], colour="#060607"),
            dict(
                xy=cr(0, 0, 12.04, 11.43, 0.4),
                holes=[[[-4.64, 4.2], [4.64, 4.2], [4.64, -2.4], [2.9, -4.3], [-2.9, -4.3], [-4.64, -2.4]]],
                h=0.3,
                colour="#b9bbbd",
                metal=True,
            ),
            dict(
                xy=[[-4.64, 4.2], [4.64, 4.2], [4.64, -2.4], [2.9, -4.3], [-2.9, -4.3], [-4.64, -2.4]], h=0.08, colour="#b04a16"
            ),
            dict(box=[5.92, 3.71, 0.28], colour="#f08a3c"),
        ],
    ),
    material="plated steel shell, orange plastic",
    colour="#b9bbbd",
    finish="bright shell, orange inside",
    refs=[("REAR", "both from the front"), ("REARD", "sizes"), ("SHOP", "socket 17448-R on its own")],
    build=["Shell with the usual type B opening, orange tongue."],
    standard="USB type B",
    maker_part="17448-R",
)
for n, x in (("a", 196.9), ("b", 217.0)):
    P.put(
        "usb_b",
        f"rear.usb_{n}",
        (r7(x), r7(61.41)),
        "rear",
        f"USB {n.upper()} to computer",
        face="rear",
        label=f"USB {n.upper()}",
        manual_ref="p.8",
    )
P.part(
    "usb_a",
    "USB type A socket, upright",
    "socket",
    dict(w=r7(7.02, "hole in the wall"), hgt=r7(14.35, "hole in the wall"), protrude=est(0.2, "level with the wall", 0.5)),
    dims=dict(mouth_w=r7(5.64), mouth_h=r7(13.05)),
    look=dict(type="socket", style="usb_a"),
    profile=dict(
        kind="solids",
        c="drw",
        src="REARD",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(box=[7.02, 14.35, 0.04], colour="#060607"),
            dict(xy=cr(0, 0, 6.4, 13.8, 0.5), holes=[cr(0, 0, 5.64, 13.05, 0.3)], h=0.2, colour="#b9bbbd", metal=True),
            dict(box=[1.9, 11.2, 0.15], at=[-1.3, 0, 0], colour="#17181a"),
        ],
    ),
    material="plated steel shell, black tongue",
    colour="#b9bbbd",
    finish="bright shell, black inside",
    refs=[("REAR", "both from the front"), ("REARD", "sizes"), ("B10", "real unit")],
    build=["Shell upright, tongue on the left side."],
    standard="USB type A",
)
for n, x in ((1, 149.56), (2, 174.15)):
    P.put(
        "usb_a",
        f"rear.twelve_{n}",
        (r7(x), r7(62.92)),
        "rear",
        f"TWELVE or controller, deck {n}",
        face="rear",
        label=f"DECK {n}",
        manual_ref="p.8",
    )
IEC = [[-12.79, 6.2], [-9.03, 9.95 - 0.3], [9.03, 9.65], [12.79, 6.2], [12.79, -4.6], [8.95, -8.2], [-8.95, -8.2], [-12.79, -4.6]]
P.part(
    "power_inlet",
    "Power inlet with rocker switch",
    "socket",
    dict(w=r7(33.11, "black frame"), hgt=r7(40.13, "black frame"), protrude=rear(2.5, "frame over the wall", 1.0)),
    dims=dict(
        well_w=r7(29.9, "switch well"),
        well_h=r7(14.85),
        rocker_w=r7(24.1),
        rocker_h=r7(11.04),
        rocker_z=r7(41.68, "middle above the desk"),
        inlet_w=r7(25.59, "mouth for the plug"),
        inlet_h=r7(17.56),
        pin_w=r7(1.97),
        pin_h=r7(3.96),
        pin_pitch=r7(14.05),
    ),
    look=dict(type="socket", style="iec_c14 with rocker"),
    profile=dict(
        kind="solids",
        c="drw",
        src="REARD",
        tol=0.4,
        base="face of the rear wall; y down",
        solids=[
            dict(inset=[[0, -8], [0, 2.0], [0.5, 2.5]], w=33.11, d=40.13, r=1.0),
            dict(box=[29.9, 14.85, 8], at=[0, R2(31.14 - 41.68), -1.5], cut=True),
            dict(xy=[[a, R2(b + 31.14 - 22.3)] for a, b in IEC], h=12, at=[0, 0, -6.5], cut=True),
            dict(
                pts=[[-12.05, 0], [12.05, 0], [12.05, 1.2], [0, 2.4], [-12.05, 3.6]],
                d=11.04,
                at=[0, R2(31.14 - 41.68), -1.5],
                colour="#1a1b1d",
            ),
        ]
        + [
            dict(box=[1.97, 3.96, 5.0], at=[a, R2(31.14 - z), -6.5], colour="#b9bbbd", metal=True)
            for a, z in ((-7.03, 20.61), (7.03, 20.61), (0, 24.62))
        ],
    ),
    material="black plastic, metal pins",
    colour="#17181a",
    finish="satin black",
    detail=[
        "Rocker lies across, O on the left and I on the right as you look at the rear.",
        "Two upper corners of the plug mouth are cut.",
    ],
    refs=[("REAR", "from the front"), ("REARD", "all sizes"), ("B10", "real unit")],
    build=["Frame with two openings: rocker above, inlet below."],
    standard="IEC C14 with switch",
)
P.put("power_inlet", "rear.power", (r7(252.48), r7(31.14)), "rear", "Power inlet and switch", face="rear", manual_ref="p.8")

# ---- printing on the top ---------------------------------------------------------------------------------------------------
FX = lambda box, c, r, what, src="TOPD": P.print(
    "printed_icon",
    [R2(v) for v in box],
    src,
    icon=what,
    outline=[[R2(a), R2(b)] for a, b in rrect(*box, max(r, 0.05))],
    corner_r=r,
    color=c,
    color_src="B07",
)
P.print(
    "printed_icon",
    [0.4, 0.43, 284.6, 195.6],
    "TOPD",
    icon="lighter ground of the upper half; it stays visible at MIC 1, MIX and as lines between the dark fields",
    outline=[[0.4, 0.43], [284.6, 0.43], [284.6, 195.6], [0.4, 195.6]],
    color=LIGHT,
    color_src="B07",
)


def field(x0, y0, x1, y1, c, what):
    r = 3.0
    FX([x0, y0, x1, y1], DARK, r, what)


P.print(
    "printed_icon",
    [76.52, 0.43, 208.47, 51.04],
    "TOPD",
    icon="dark field behind the screen, upper part",
    outline=[[76.52, 0.43], [208.47, 0.43]] + arc(205.47, 48.04, 3.0, 0, 90) + arc(79.52, 48.04, 3.0, 90, 180),
    color=DARK,
    color_src="B07",
)
P.print(
    "printed_icon",
    [76.52, 53.05, 208.47, 194.3],
    "TOPD",
    icon="dark field round screen and effects",
    outline=arc(79.52, 56.05, 3.0, 180, 270)
    + arc(205.47, 56.05, 3.0, 270, 360)
    + arc(205.47, 191.3, 3.0, 0, 90)
    + arc(79.52, 191.3, 3.0, 90, 180),
    color=DARK,
    color_src="B07",
)
for x0, y0, x1, y1, side in (
    (0.4, 87.97, 43.61, 126.64, "l"),
    (0.4, 128.64, 43.61, 195.05, "l"),
    (241.36, 87.97, 284.6, 126.64, "r"),
    (241.36, 128.64, 284.6, 195.05, "r"),
):
    o = (
        [[x0, y0]] + arc(x1 - 3, y0 + 3, 3, -90, 0) + arc(x1 - 3, y1 - 3, 3, 0, 90) + [[x0, y1]]
        if side == "l"
        else arc(x0 + 3, y0 + 3, 3, 180, 270) + [[x1, y0], [x1, y1]] + arc(x0 + 3, y1 - 3, 3, 90, 180)
    )
    P.print(
        "printed_icon",
        [x0, y0, x1, y1],
        "TOPD",
        icon="dark field, open to the side of the unit",
        outline=o,
        color=DARK,
        color_src="B07",
    )
for a, b in ((45.41, 74.72), (210.26, 239.57)):
    FX([a, 6.04, b, 195.25], BLUE, 1.93, "blue frame round a deck column")
    FX([a + 1.0, 7.04, b - 1.0, 194.24], DARK, 1.21, "inside of the blue frame")
    FX([a, 2.66, b, 7.52], BLUE, 1.78, "blue tab with the deck name")
for a, b, r in (
    (14.25, 20.6, 0.78),
    (33.05, 43.61, 0),
    (56.05, 66.61, 0),
    (79.06, 89.62, 0),
    (102.06, 112.62, 0),
    (125.07, 131.42, 0.78),
    (153.55, 159.91, 0.78),
    (172.35, 182.92, 0),
    (195.36, 205.92, 0),
    (218.36, 228.93, 0),
    (241.37, 251.93, 0),
    (264.38, 270.73, 0.78),
):
    FX([a, 204.19, b, 209.71], BLUE, r, "blue strip between the mode keys")


def word(t, b, c=WHITE, src="TOPD", **k):
    P.text(t, [R2(b[0] - 0.11), b[1], R2(b[2] - 0.11), b[3]], src, color=c, **k)


for t, b in (
    ("MIC 1", [22.6, 3.45, 30.95, 6.6]),
    ("MIX", [255.97, 3.5, 261.61, 6.56]),
    ("BACK", [88.34, 11.52, 95.16, 14.15]),
    ("BACK", [190.28, 11.52, 197.09, 14.15]),
    ("LOAD", [88.58, 26.32, 94.66, 28.94]),
    ("LOAD", [190.51, 26.32, 196.6, 28.94]),
    ("LEVEL", [22.76, 33.48, 30.85, 36.04]),
    ("MAIN", [255.18, 33.54, 261.81, 36.1]),
    ("SCROLL", [86.91, 44.33, 96.39, 46.96]),
    ("SCROLL", [188.85, 44.33, 198.33, 46.96]),
    ("TONE", [23.2, 58.47, 30.02, 61.1]),
    ("LEVEL", [54.77, 62.77, 62.86, 65.32]),
    ("LEVEL", [222.41, 62.78, 230.5, 65.33]),
    ("DUCK", [38.0, 65.49, 43.53, 68.11]),
    ("BANK A", [87.06, 69.25, 96.37, 71.81]),
    ("BANK B", [188.55, 69.25, 197.93, 71.81]),
    ("ON", [25.02, 71.39, 28.29, 74.02]),
    ("BOOTH", [254.1, 72.44, 262.86, 75.06]),
    ("ECHO", [23.2, 83.43, 30.09, 86.06]),
    ("HIGH", [55.63, 93.28, 61.87, 95.9]),
    ("HIGH", [223.27, 93.27, 229.51, 95.9]),
    ("SESSION IN", [19.16, 111.29, 34.57, 113.92]),
    ("SESSION OUT", [249.51, 111.31, 267.5, 113.93]),
    ("CUE", [34.95, 118.25, 39.99, 120.88]),
    ("MID", [56.35, 123.92, 61.12, 126.48]),
    ("MID", [223.99, 123.92, 228.76, 126.48]),
    ("DEPTH", [87.28, 148.75, 95.9, 151.31]),
    ("DEPTH", [189.27, 148.75, 197.88, 151.31]),
    ("SAMPLER LEVEL", [17.01, 152.5, 36.06, 154.87]),
    ("CUE LEVEL", [251.33, 152.24, 265.79, 154.86]),
    ("LOW", [55.98, 154.5, 61.64, 157.13]),
    ("LOW", [223.63, 154.5, 229.28, 157.13]),
    ("LP/HP", [22.34, 178.37, 31.05, 180.99]),
    ("CUE MIX", [252.98, 178.27, 264.15, 180.89]),
    ("LP/HP", [54.39, 185.11, 63.17, 187.74]),
    ("LP/HP", [222.11, 185.11, 230.88, 187.74]),
    ("EFFECTS", [21.65, 191.44, 31.83, 193.81]),
    ("SPLIT CUE", [252.35, 191.44, 264.58, 193.81]),
    ("SHIFT", [137.83, 249.66, 144.63, 252.28]),
    ("PARAMETER", [30.56, 276.83, 46.97, 279.39]),
    ("PARAMETER", [238.23, 276.83, 254.65, 279.39]),
    ("CUE", [128.05, 276.88, 133.09, 279.51]),
    ("CUE", [152.18, 276.88, 157.23, 279.51]),
):
    word(t, b)
for x in (NAV1 + 0.11, NAV2 + 0.11):
    for t, y, w in (("FX 1", 84.25, 4.55), ("FX 2", 96.31, 4.91), ("FX 3", 108.34, 4.88), ("FLEX FX", 120.66, 9.36)):
        word(t, [x - w / 2 + 0.1, y, x + w / 2 + 0.1, y + 2.34])
for a in (45.41, 210.26):
    P.text(f"DECK {1 if a < 100 else 2}", [a + 9.15, 3.45, a + 9.15 + (10.6 if a < 100 else 11.07), 6.6], "TOPD", color=WHITE)
    word("PH/", [a + 6.98, 8.61, a + 10.84, 10.71])
    word("CD", [a + 7.55, 11.19, a + 10.04, 13.29])
    word("AUX", [a + 14.35, 10.05, a + 18.2, 12.1])
    word("A", [a + 5.7, 14.05, a + 7.19, 16.61], "#3fae49")
    word("B", [a + 19.73, 14.05, a + 21.11, 16.61], "#e0452f")
    for dx, c in ((3.98, "#3fae49"), (22.66, "#e0452f")):
        q = T.F["F668" if dx < 10 else "F674"]
        pts = [[R2(u + a - 45.41), R2(v)] for u, v in simplify(q["pts"], 0.03)]
        P.print(
            "printed_icon",
            [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
            "TOPD",
            icon="usb trident",
            outline=pts,
            color=c,
        )
TICK, DOTS = [], []
pol = lambda x, y, r, a: [R2(x + r * math.sin(math.radians(a))), R2(y - r * math.cos(math.radians(a)))]
num_ = lambda t, x, y, w=1.2, face="top", src="TOPD", s=2.37, c=GREY: P.text(
    t, [R2(x - w / 2), R2(y - s / 2), R2(x + w / 2), R2(y + s / 2)], src, face=face, color=c
)
SCW = WHITE
for id, sec, nm, lab, col, sc, x, y in KNOBS:
    if sc == "n":
        for t, dx, dy, w in (
            ("0", -5.6, 8.23, 1.12),
            ("2", -9.22, 0, 1.14),
            ("4", -4.82, -8.38, 1.26),
            ("6", 4.74, -8.38, 1.12),
            ("8", 9.0, 0, 1.12),
            ("10", 5.55, 8.23, 2.17),
        ):
            num_(t, x + dx, y + dy, w, c=SCW)
        DOTS += [pol(x, y, 9.5, a) for a in (-120, -60, 0, 60, 120)]
    else:
        DOTS += [pol(x, y, 9.5, a) for a in (-120, -90, -60, -30, 30, 60, 90, 120)] + ([pol(x, y, 9.5, 0)] if sc == "c" else [])
        if sc != "c":
            TICK.append([x, R2(y - 9.83), x, R2(y - 6.6)])
        for t, dx, dy, w in dict(
            t=(("LOW", -7.15, 8.29, 4.72), ("HI", 7.25, 8.29, 2.04)),
            d=(("LOW", -7.33, 8.3, 4.73), ("HI", 6.67, 8.3, 2.05)),
            e=(("OFF", -6.57, 8.3, 4.11), ("+6", 5.9, 8.3, 3.03)),
            c=(("CUE", -6.3, 8.34, 4.29), ("MAIN", 6.88, 8.34, 5.48)),
        )[sc]:
            num_(t, x + dx, y + dy, w, c=SCW)
for _, n, x in SRCK:
    DOTS += [pol(x, 22.66, 9.03, a) for a in (-16, 15)]
P.print(
    "printed_dots",
    [min(p[0] for p in DOTS), min(p[1] for p in DOTS), max(p[0] for p in DOTS), max(p[1] for p in DOTS)],
    "TOPD",
    points=DOTS,
    dot_mm=0.85,
    color=WHITE,
    what="dots of the knob scales, radius 9.5",
)
P.print(
    "printed_lines",
    [min(q[0] for q in TICK), min(q[1] for q in TICK), max(q[2] for q in TICK), max(q[3] for q in TICK)],
    "TOPD",
    points=TICK,
    line_mm=0.45,
    color=WHITE,
    what="12 o'clock marks",
)
P.print(
    "printed_line",
    [36.3, 66.55, 37.55, 66.95],
    "TOPD",
    points=[[36.3, 66.75], [37.55, 66.75]],
    line_mm=0.45,
    color=WHITE,
    what="dash in front of DUCK",
)


def arrow(x, y, c, h=2.6, face="top", level=None):
    P.print(
        "printed_icon",
        [R2(x - 0.87), R2(y - h / 2), R2(x + 0.87), R2(y + h / 2)],
        "TOPD",
        icon="small arrow up (with SHIFT)",
        outline=[
            [R2(x), R2(y - h / 2)],
            [R2(x + 0.87), R2(y - 0.1)],
            [R2(x + 0.3), R2(y - 0.1)],
            [R2(x + 0.3), R2(y + h / 2)],
            [R2(x - 0.3), R2(y + h / 2)],
            [R2(x - 0.3), R2(y - 0.1)],
            [R2(x - 0.87), R2(y - 0.1)],
        ],
        color=c,
        **(dict(level=level) if level else {}),
    )


arrow(146.5, 250.97, WHITE)
for n, L_ in (
    (1, ((24.68, 29.25), (43.06, 56.74), (70.04, 75.99), (90.15, 101.72), (114.58, 123.31))),
    (2, ((163.99, 168.56), (182.37, 196.04), (209.35, 215.29), (229.46, 241.03), (253.88, 262.61))),
):
    for i, (a, b) in enumerate(L_):
        word(MODES[i][0], [a, 197.77, b, 200.14])
for L_ in ((19.78, 34.25), (43.71, 56.22), (68.69, 77.35), (90.14, 101.91), (111.57, 126.34)), (
    (159.08, 173.56),
    (183.02, 195.53),
    (208.0, 216.65),
    (229.45, 241.21),
    (250.88, 265.65),
):
    for i, (a, b) in enumerate(L_):
        word(MODES[i][1], [a, 213.97, b, 216.33], "#b4b6bb")
for off in (0, 139.31):
    for i, (a, b) in enumerate(((15.93, 19.45), (38.58, 42.58), (61.56, 65.51), (84.38, 88.49), (107.42, 111.48))):
        word(str(i + 1), [a + off, 205.6, a + off + (0.75 if i == 0 else 1.25), 208.2])
        arrow(b + off - 0.98, 206.9, WHITE)
for a, left in ((25.09, 1), (50.96, 0), (232.77, 1), (258.64, 0)):
    b = a + 1.51
    t = [[b, 277.22], [b, 278.96], [a, 278.09]] if left else [[a, 277.22], [b, 278.09], [a, 278.96]]
    P.print(
        "printed_icon",
        [a, 277.22, b, 278.96],
        "TOPD",
        icon="small filled triangle, points " + ("left" if left else "right"),
        outline=t,
        color=WHITE,
    )
for ids, wd in ((range(8), 0),):
    G = [[79.99 + dx, y, 90.54 + dx, y] for dx in (0, 14.13, 100.35, 114.48) for y in [306.39 + 3.856 * k for k in range(11)]]
    P.print(
        "printed_lines",
        [79.99, 306.39, 205.02, 344.95],
        "TOPD",
        points=[[R2(v) for v in q] for q in G],
        line_mm=0.35,
        color="#b9bbbf",
        what="scales left and right of both channel faders: 11 lines each",
    )
    G = [[x, a, x, b] for x in [123.22 + 3.856 * k for k in range(11)] for a, b in ((371.75, 382.1), (385.5, 396.2))]
    P.print(
        "printed_lines",
        [123.22, 371.75, 161.78, 396.2],
        "TOPD",
        points=[[R2(v) for v in q] for q in G],
        line_mm=0.35,
        color="#b9bbbf",
        what="scale of the crossfader: 11 lines",
    )
P.brand([125.19, 341.96, 160.23, 348.16], "TOPD", "name plate of the fader technology (word and X3 in a blue field)")
word("TENSION ADJUSTABLE", [124.93, 350.3, 158.18, 351.76])
P.brand([12.9, 378.2, 44.1, 389.8], "ORTHO", "maker logo zone")
P.brand([244.0, 380.0, 272.0, 387.6], "ORTHO", "partner logo zone")
P.text(
    "SEVENTY-TWO",
    top(1) and [48.6, 381.6, 81.1, 387.0],
    "ORTHO",
    color=WHITE,
    what="model name; leave it out or use a neutral name",
)
for t, b, c in (
    ("EFFECTS", [123.87, 158.83, 135.68, 161.45], GREY),
    ("EFFECTS", [149.4, 158.83, 161.21, 161.45], GREY),
    ("TOUCH FX", [136.04, 182.63, 149.41, 185.25], WHITE),
):
    word(t, b, c, level=0.05)
P.brand([133.66, 15.02, 151.3, 21.32], "TOPD", "maker logo zone on the screen module", level=SH)
for t, b in (
    ("MENU", [126.0, 24.49, 133.2, 27.11]),
    ("TAP", [151.12, 24.49, 155.81, 27.08]),
    ("VIEW", [127.16, 37.21, 133.87, 39.76]),
    ("EFFECTS", [149.06, 37.17, 160.37, 39.8]),
):
    word(t, b, level=SH)
arrow(134.87, 25.78, WHITE, level=SH)
arrow(157.3, 25.78, WHITE, level=SH)
P.print("recess", [64.4, 273.93, 220.6, 274.94], "TOPD", corner_r=0, what="gap between both films, middle part")
P.print("recess", [0.4, 295.01, 62.8, 296.01], "TOPD", corner_r=0, what="gap, left part")
P.print("recess", [222.2, 295.01, 284.6, 296.01], "TOPD", corner_r=0, what="gap, right part")
P.print("recess", [64.31, 275, 65.31, 294.9], "TOPD", corner_r=0, what="gap, left step")
P.print("recess", [219.69, 275, 220.68, 294.9], "TOPD", corner_r=0, what="gap, right step")


# ---- printing on the front -------------------------------------------------------------------------------------------------
def fw(t, x0, x1, z0, z1, **k):
    P.text(t, [x0, FZ(z0), x1, FZ(z1)], "FRONT", face="front", color=WHITE, **k)


for q in (
    ("MIC 2", 52.93, 59.93, 70.87, 73.27),
    ("LEVEL", 68.67, 76.4, 64.5, 66.93),
    ("ON", 38.7, 42.0, 56.07, 58.6),
    ("MIC 1 ECHO", 32.8, 47.73, 37.73, 40.27),
    ("TONE", 69.13, 75.6, 37.73, 40.27),
    ("LOW", 62.73, 67.6, 16.87, 19.33),
    ("HI", 78.47, 80.87, 16.87, 19.33),
    ("CONTOUR CONTROLS", 129.47, 156.2, 70.8, 73.33),
    ("DECK 1", 102.93, 112.07, 64.47, 66.93),
    ("CROSSFADER", 134.27, 151.27, 64.47, 66.93),
    ("DECK 2", 173.27, 182.6, 64.47, 66.93),
    ("DECK SWAP", 198.4, 213.27, 53.73, 56.4),
    ("FOOTSWITCH", 197.27, 214.07, 33.67, 36.27),
    ("HEADPHONES", 236.6, 253.9, 31.7, 34.2),
):
    fw(*q)
FD = []
for i in range(3):
    o = 35.1 * i
    fw("SLOW", R2(95.0 + o), R2(101.47 + o), 42.87, 45.27)
    fw("FAST", R2(114.33 + o), R2(119.87 + o), 42.87, 45.27)
    fw("REVERSE", R2(101.73 + o), R2(113.4 + o), 27.13, 29.67)
    fw("OFF", R2(98.53 + o), R2(102.87 + o), 19.13, 21.6)
    fw("ON", R2(112.2 + o), R2(115.13 + o), 19.13, 21.6)
P.text("OFF", [197.0, FZ(45.8), 201.3, FZ(48.25)], "B09", face="front", color=WHITE, what="only on the sold unit")
P.text("ON", [210.9, FZ(45.8), 213.8, FZ(48.25)], "B09", face="front", color=WHITE, what="only on the sold unit")
for id, nm, lab, col, x, z, sc in FK:
    if sc == "n":
        for t, dx, dz, w in (
            ("0", -5.67, -8.13, 1.2),
            ("2", -9.2, 0.1, 1.2),
            ("4", -4.8, 8.47, 1.26),
            ("6", 4.8, 8.47, 1.15),
            ("8", 9.2, 0.1, 1.2),
            ("10", 5.55, -8.13, 2.2),
        ):
            P.text(
                t,
                [R2(x + dx - w / 2), FZ(z + dz - 1.2), R2(x + dx + w / 2), FZ(z + dz + 1.2)],
                "FRONT",
                face="front",
                color=WHITE,
            )
    for a in (-120, -60, 0, 60, 120) if sc == "n" else (-120, -90, -60, -30, 0, 30, 60, 90, 120):
        FD.append([R2(x + 9.5 * math.sin(math.radians(a))), R2(FZ(z) + 9.5 * math.cos(math.radians(a)))])
P.print(
    "printed_dots",
    [min(p[0] for p in FD), min(p[1] for p in FD), max(p[0] for p in FD), max(p[1] for p in FD)],
    "FRONT",
    face="front",
    points=FD,
    dot_mm=0.9,
    color=WHITE,
    what="dots of the knob scales, radius 9.5",
)


def fp(pts, what):
    q = [[R2(a), FZ(b)] for a, b in pts]
    P.print(
        "printed_path",
        [min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)],
        "FRONT",
        face="front",
        points=q,
        line_mm=0.4,
        color=WHITE,
        what=what,
    )


fp(
    [[50.47, 72.13]]
    + arc(25.67, 70.13, 2.0, 90, 180)
    + arc(25.67, 15.87, 2.0, 180, 270)
    + arc(85.4, 15.87, 2.0, 270, 360)
    + arc(85.4, 70.13, 2.0, 0, 90)
    + [[62.47, 72.13]],
    "frame of MIC 2, open at its name",
)
fp([[23.67, 42.67]] + arc(54.53, 40.67, 2.0, 90, 0) + [[56.53, 13.87]], "field of MIC 1 ECHO")
fp([[107.6, 68.27]] + arc(109.6, 70.13, 2.0, 180, 90) + [[127.07, 72.13]], "bracket of CONTOUR CONTROLS, left")
fp([[158.47, 72.13]] + arc(175.87, 70.13, 2.0, 90, 0) + [[177.87, 68.27]], "bracket of CONTOUR CONTROLS, right")
fp([[228.3, 44.4]] + arc(230.5, 35.2, 2.2, 180, 270) + [[234.4, 33.0]], "bracket of HEADPHONES, left")
fp(
    [[259.5, 49.4]] + arc(260.5, 47.4, 2.0, 90, 0) + arc(260.3, 35.2, 2.2, 0, -90) + [[256.4, 33.0]],
    "bracket of HEADPHONES, right",
)
P.brand([227.6, FZ(61.93), 258.53, FZ(73.13)], "FRONT", "maker logo zone", face="front")


# ---- printing on the rear and the ends -------------------------------------------------------------------------------------
def rw(t, b, **k):
    P.text(t, b, k.pop("src", "REARD"), face="rear", color=WHITE, **k)


for t, b in (
    ("R", [67.52, 16.41, 68.94, 18.97]),
    ("R", [101.09, 16.41, 102.52, 18.97]),
    ("R", [134.75, 16.41, 136.17, 18.97]),
    ("R", [170.38, 25.92, 171.81, 28.48]),
    ("L", [67.55, 39.33, 68.68, 41.89]),
    ("L", [101.13, 39.33, 102.26, 41.89]),
    ("L", [134.78, 39.33, 135.91, 41.89]),
    ("L", [170.35, 45.72, 171.47, 48.28]),
    ("MIC", [15.84, 26.01, 19.44, 28.11]),
    ("LINE", [15.45, 37.7, 19.75, 39.74]),
    ("MIC", [15.84, 57.76, 19.44, 59.86]),
    ("LINE", [15.45, 69.45, 19.75, 71.49]),
    ("MIC 2", [33.45, 41.07, 40.38, 43.69]),
    ("MIC 1", [33.84, 72.59, 40.38, 75.22]),
    ("LEFT", [183.81, 41.97, 189.47, 44.52]),
    ("RIGHT", [210.53, 41.94, 217.94, 44.56]),
    ("PH/CD", [57.22, 43.35, 65.85, 45.98]),
    ("AUX", [72.93, 43.35, 77.75, 45.94]),
    ("PH/CD", [90.59, 43.35, 99.22, 45.98]),
    ("AUX", [106.54, 43.35, 111.36, 45.94]),
    ("IN", [127.35, 43.39, 129.62, 45.94]),
    ("OUT", [140.08, 43.35, 144.74, 45.98]),
    ("CD", [54.66, 48.76, 57.15, 50.86]),
    ("PH", [65.42, 48.79, 67.91, 50.83]),
    ("CD", [88.43, 48.76, 90.92, 50.86]),
    ("PH", [99.19, 48.79, 101.69, 50.83]),
    ("DECK-1", [71.57, 49.97, 80.25, 52.6]),
    ("DECK-2", [104.74, 49.97, 113.8, 52.6]),
    ("SESSION I/O", [128.85, 49.97, 144.29, 52.6]),
    ("BOOTH", [158.25, 49.97, 166.28, 52.6]),
    ("MAIN OUT", [195.15, 49.97, 207.1, 52.6]),
    ("50/60Hz 30W", [233.78, 54.76, 247.75, 56.86]),
    ("AC INPUT: 100-240V~", [250.87, 54.76, 272.03, 56.86]),
    ("DECK 1", [145.46, 71.57, 153.74, 74.2]),
    ("DECK 2", [169.65, 71.57, 178.32, 74.2]),
    ("USB A", [193.01, 71.57, 200.22, 74.2]),
    ("USB B", [213.09, 71.57, 220.37, 74.2]),
    ("GROUNDS", [97.71, 73.11, 109.57, 75.74]),
    ("PHONO", [99.47, 77.01, 107.9, 79.63]),
    ("TWELVE / CONTROLLER", [147.57, 77.01, 175.97, 79.64]),
):
    rw(t, b)
rw(
    "SEVENTY-TWO",
    [237.87, 60.13, 269.33, 64.87],
    src="REAR",
    what="model name, larger than on the MKII; leave it out or use a neutral name",
)
for x, z0, z1 in (
    (172.6, 12.66, 52.93),
    (150.71, 12.66, 52.93),
    (119.03, 12.66, 52.93),
    (85.33, 12.66, 52.93),
    (134.81, 54.58, 75.52),
    (186.56, 54.58, 75.52),
    (51.36, 12.49, 75.51),
):
    P.print(
        "printed_line",
        [R2(x - 0.27), z0, R2(x + 0.27), z1],
        "REARD",
        face="rear",
        points=[[x, z0], [x, z1]],
        line_mm=0.53,
        color=WHITE,
    )
P.print(
    "printed_line",
    [51.36, 53.44, 225.77, 53.98],
    "REARD",
    face="rear",
    points=[[51.36, 53.71], [225.77, 53.71]],
    line_mm=0.53,
    color=WHITE,
)
P.brand([237.39, 67.64, 268.4, 78.72], "REARD", "maker logo zone", face="rear")
for s in ("left", "right"):
    P.brand(
        [150.0, 26.4, 262.2, 66.9],
        "M2SIDE",
        "large white maker logo; the pictures of both ends of this version show it in the same place",
        face=s,
    )

# ---- proof and words -------------------------------------------------------------------------------------------------------
P.check("drawn depth of both screen edges against the 95 mm of the data sheet", 95.39, 95.0, "SHEET", 1.0)
P.check("drawn width of the picture against 54 mm", 54.04, 54.0, "SHEET", 0.5)
P.check("height with knobs: 88.41 to the face and 17.5 of knob, against 105 mm of the guide", 105.91, 105.0, "SPEC", 1.0)
P.check("distance between both XLR sockets: rear photo against the drawing", 27.7, 27.65, "REAR", 0.8)
P.check("pitch of the RCA columns DECK 1: rear photo against the drawing", 14.1, 14.05, "REAR", 1.0)
if os.path.exists(f"{RAW}/work/checks.json"):
    for q in json.load(open(f"{RAW}/work/checks.json")):
        P.check(*q)
SP = json.load(open(f"{KIT}/spares.json"))["pieces"]["rane-seventy-two"]
FN = {"knob-browse": "PT1210623", "button-touch-fx": "PT1210614", "knob-fader": "PT1210611"}
for q in [
    q
    for q in (lambda d: d if isinstance(d, list) else d.get("files") or list(d.values()))(json.load(open(f"{RAW}/sources.json")))
    if isinstance(q, dict) and "bigcommerce" in str(q.get("url"))
]:
    SP.append(dict(number=next((v for k, v in FN.items() if k in q["url"]), None), picture=q["url"], page=q["page"]))
SPM = {
    "PT1210612": ("paddle", "light guide of the paddle"),
    "MT1210601": ("paddle", "paddle: metal bar, black drum"),
    "PT1204401": ("paddle_frame", "the frame"),
    "PT1210627": ("knob_white", "the knob"),
    "PT1210626": ("knob_grey", "the knob"),
    "PT1210628": ("knob_blue", "the knob"),
    "PT1210623": ("encoder", "the knob"),
    "PT1210611": ("fader_cap", "the cap"),
    "PT1210614": ("key_square", "the key"),
    "PT1210615": ("key_rect", "the key"),
    "RU1210603": (["pad", "key_mode"], "rubber sheet with eight pads and five mode keys"),
    "TFTUMSH-9214MD": ("screen", "the module"),
    "MT1220501": ("handle", "the bar"),
    "MT123001001": ("plate_upper", "the bare top plate with all openings"),
    "TWVRMAGF01": ("fader_cap", "the magnetic crossfader"),
    "TWVRMAGF02": ("fader_cap", "the magnetic channel fader"),
    "OTFSR8KEY-RM07": ("pad", "force sensor film for eight pads"),
    "17448-R": ("usb_b", "the socket"),
}
seen = set()
for q in SP:
    n = q.get("number") or ""
    k = next((k for k in SPM if k in n or k in (q.get("picture") or "")), None)
    if k and k not in seen and q.get("picture"):
        seen.add(k)
        P.spare(SPM[k][0], k, q["picture"], q["page"], SPM[k][1])
P.gaps = [
    "bottom, underside: no picture was found. Its screws, openings and labels are not known; the feet come from the drawings (x) and the pictures of both ends (y, within 1.5 mm).",
    "inside: only single boards at the parts shop (top board TWPC17C00101, processor TWPC17C00201, front TWPC17C003A01S, rear TWPC17C00401, USB TWPC17C00501), no picture of the open unit.",
    "The places on the top and rear come from the MKII vector drawing. The first version's own drawing is only a picture; it lies on it with a spread of 0.2 and 0.1 mm.",
    "Depth of the paddle wells: hidden. The drum below the light and the swing of the paddle are not shown either. In all pictures the paddle stands in the middle position.",
    "The sold unit has OFF and ON at DECK SWAP; the straight photo is of a launch unit without them, so their place comes from the solved photo of the bonedo unit.",
    "On the bonedo unit the word HEADPHONES and its bracket stand 2 mm lower than on the launch photo and in the own guide; the packet follows the bonedo unit.",
    "Length of the ground posts: from the published depth, no straight side picture shows them alone.",
    "Size: the list and the data sheet say 108 mm high, the guide says 105; the drawing plus the knobs gives 105.9.",
    "Sites that refused (link kept): zZounds, Guitar Center used, Sound House, Adorama, Musician's Friend, Music Store, Equipboard.",
]
P.brief = dict(
    summary="A 285 x 414 mm black steel battle mixer: upright touch screen in the middle, two metal effect paddles, 16 milky pads, three faders on a plate of their own, blue frames round both deck columns, two handle bars in front.",
    start_from="RANE SEVENTY-TWO MKII shares case, top and rear; build its front wall and scales new. Knob family and faders are close to rane-ttm57mkii.",
    new_shapes=[
        "Paddle: metal bar on a drum in a leaning well.",
        "Two-colour knob: ring, line and disc in one colour.",
        "Handle bars in front of the front wall.",
        "Step-shaped joint between two top plates.",
    ],
)
P.play = [
    "SOURCE: chooses USB A, PH/CD, AUX or USB B for a deck.",
    "Paddles: push up for a moment or pull down to lock the effects FX 1 to FX 3.",
    "Pads: cue, loops, roll, sampler and slicer; SHIFT with a mode key gives the second mode.",
    "Upper encoder: turn to scroll the library, push to load.",
    "VIEW and EFFECTS change what the touch screen shows.",
    "CONTOUR: how fast each fader opens.",
]
for k, f, n in (("ORTHO", "flat", ""),):
    if os.path.exists(f"{RAW}/work/{f}.json"):
        P.flat_file(k, f"work/{f}.json", note=n)
for k in ("B07", "B09", "HERO", "ANGLE", "B03", "B10", "FRONT"):
    if os.path.exists(f"{RAW}/work/cam-{k.lower()}.json"):
        P.camera_file(k, f"work/cam-{k.lower()}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
