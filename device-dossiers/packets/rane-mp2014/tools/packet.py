"""RANE MP2014, 2 channel rotary mixer (shown and sold from January 2016).
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private folder raw/rane-mp2014)
Places on the top come from the maker's vector drawings (manual p.7, p.16, p.21: all knob centres agree within 0.001 pt after scaling).
Heights, knob, key, toggle, wall and wood outlines come from the maker's CAD line drawing (manual p.20), the rear from manual p.8 and p.20.
Rear sockets, foot and tray are the same parts as on the TTM57mkII: details below 1 mm of those were read on that unit's sharper rear photo.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "rane-mp2014"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
R2 = lambda v: round(float(v), 3) + 0.0

# ---- sources ---------------------------------------------------------------------------------------------------------------
MAN, DAT, WP = "manual/mp2014_manual.pdf", "manual/mp2014_data.pdf", "manual/mp2014_white_paper.pdf"
for k, n, t, tol in (
    ("M7", 7, "Manual p.7: top as line drawing with knurled knobs (early layout)", 0.15),
    ("M8", 8, "Manual p.8: rear wall with its printing, vector drawing", 0.2),
    ("M16", 16, "Manual p.16: top in colour, vector drawing, true to scale", 0.1),
    ("M20", 20, "Manual p.20: front and side line drawing with dimensions (maker CAD)", 0.15),
    ("M21", 21, "Manual p.21: top and front in colour with rack ears, vector drawing", 0.1),
):
    P.source(k, MAN, page=n, title=t, tag="drw", tol=tol)
P.source("SPEC", MAN, page=20, title="Manual p.20: dimensions, weight, power")
P.source("SPEC4", DAT, page=4, title="Data sheet p.4: specifications and the same line drawing")
P.source("DHERO", DAT, page=1, title="Data sheet p.1: cover photo")
P.source("DREAR", DAT, page=3, title="Data sheet p.3: rear photo")
P.source("WPAP", WP, page=1, title="White paper, January 2016")
for k, n, t in (
    ("M9", 9, "source selectors, GAIN, tone, FILTER, CUE, FX, meter colours, MIX"),
    ("M10", 10, "session, microphone"),
    ("M11", 11, "main outputs, isolator, headphones"),
    ("M12", 12, "USB audio"),
    ("M13", 13, "DJ changeover"),
):
    P.source(k, MAN, page=n, title=f"Manual p.{n}: {t}")
DJ = "djworx_rane-mp2014-%d.jpg"
PIC = dict(
    TOP=("djworx_mp2014flat.jpg", "maker photo from straight above, 5.8 px per mm, lights on"),
    SFLAT=("bigcommerce_mp2014_flat__60613.1774125340.jpg", "Pro Acoustics: maker photo from above"),
    FRONT=("bigcommerce_mp2014_front__73518.1774125341.jpg", "Pro Acoustics: maker photo of the front, straight on"),
    REAR=(
        "bigcommerce_mp2014_back_1200w__45166.1774125341.jpg",
        "Pro Acoustics: maker photo of the rear, straight on, with approval marks",
    ),
    RIGHTW=(
        "bigcommerce_mp2014_left_white__77193.1774125341.jpg",
        "Pro Acoustics: maker photo from the front right: right wood end",
    ),
    LEFTW=(
        "bigcommerce_mp2014_right_white__41391.1774125342.jpg",
        "Pro Acoustics: maker photo from the front left: left wood end",
    ),
    RECL=("djworx_mp2014reclined.jpg", "maker photo: unit leaning back"),
    BACKR=("djworx_mp2014_back_recline.jpg", "maker photo: rear and top"),
    ANGLE=("djworx_mp2014angle.jpg", "maker photo at an angle"),
    RIGHT=("djworx_mp2014right.jpg", "maker photo from the side"),
    SATIN=("djworx_mp2014_reclined_satin.jpg", "maker photo: unit leaning back, satin light"),
    DECK=("co_ds-pc-mp2014_3qtr.jpg", "Decksaver: unit under its cover"),
    **{
        f"D{n}": (DJ % n, "djworx show unit: " + t)
        for n, t in (
            (1, "close up 1"),
            (10, "MID knob, rear edge of the panel, slide switch"),
            (11, "effects loop, slide switch, ground post, mic socket"),
            (12, "rear, USB and serial label"),
            (13, "rear, left half as seen"),
            (14, "rear, straight on"),
            (15, "wood end: slots, screw holes"),
            (16, "front: headphone sockets, wood edge"),
            (18, "filter part: small knob, keys, toggles"),
            (23, "whole unit from above"),
        )
    },
)
for k, (f, t) in PIC.items():
    P.source(k, "photo/" + f, title=t[0].upper() + t[1:])
P.source(
    "T57R",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2015/05/Rane_TTM57_MKII_19-2048x1234.jpg",
    title="Rear of the RANE TTM57mkII, 7.8 px per mm: same sockets",
    kind="photo",
)
SHOP = json.load(open(f"{RAW}/work/shop.json"))


def SP(n):
    """RANE's own part title (it often holds a size) as a source: P<number>"""
    if "P" + n not in P.src:
        P.source(
            "P" + n,
            url=SHOP[n]["page"],
            title="Part title: " + SHOP[n]["title"].replace(" - Rane", "").replace(" - RANE", ""),
            kind="page",
        )
    return "P" + n


for n in SHOP:
    SP(n)
T7, T, RR = P.drawing("work/top7.json", "M7"), P.drawing("work/top21.json", "M21"), P.drawing("work/rear.json", "M8")
d21 = lambda v, what="", tol=0.1: drw(v, "M21", what, tol)
d7 = lambda v, what="", tol=0.15: drw(v, "M7", what, tol)
cad = lambda v, what="", tol=0.15: drw(v, "M20", what, tol)
r8 = lambda v, what="", tol=0.2: drw(v, "M8", what, tol)
top = lambda v, what="", tol=0.25: photo(v, "TOP", what, tol)
front = lambda v, what="", tol=0.3: photo(v, "FRONT", what, tol)
rear = lambda v, what="", tol=0.3: photo(v, "REAR", what, tol)
t57 = lambda v, what="", tol=0.25: photo(v, "T57R", (what + "; " if what else "") + "same part, read on the TTM57mkII", tol)

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(279.4, "SPEC", "11 in with the wood ends"), pub(355.6, "SPEC", "14 in")
FOOT, H = cad(6.35, "foot, 1/4 in"), cad(87.88, "printed face: case bottom 6.35, tray to 85.73, panel, film on it")
Y0, Y1 = 0.0, 355.6
CX, CY = 139.7, 177.8
Hf = 87.88
P.identity = dict(
    brand="RANE",
    model="MP2014",
    maker="Rane Corporation (now part of inMusic)",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=pub(2016, "WPAP", "white paper and data sheet of January 2016, shown at NAMM January 2016; our list says 2015"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel rotary mixer"; never as the maker\'s product.',
    colours=["black with reddish brown wood ends"],
    editions=[
        "Rear printing of the units on sale: four approval marks and small maker words under the power inlet (Pro Acoustics photo, manual p.8): this packet.",
        "Show unit of January 2016 (djworx photos): no approval marks, a white serial label right of the model name; BOOTH stands between the two sockets instead of above them.",
        "Manual p.7 shows an early layout: SPLIT as a toggle, a small SESSION OUT knob, an ACTIVE word. No photo shows it; not used here.",
        "Without the wood ends the unit is 254 mm (10 in) wide; steel rack ears are an accessory (manual p.21).",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=cad(0.4, "the wood ends have square corners seen from above", 0.4),
    wall_y=dict(rear=Y0, front=Y1),
    published=dict(
        width_mm=pub(279.4, "SPEC", "11 in"),
        depth_mm=pub(355.6, "SPEC", "14 in"),
        height_mm=pub(109.5, "SPEC", "4.31 in with knobs and feet"),
        weight_kg=pub(4.7, "SPEC", "10.4 lb"),
    ),
    measured=dict(
        case_width_mm=cad(254.0, "steel tray without the wood ends"),
        case_depth_mm=cad(355.6),
        case_bottom_above_desk_mm=FOOT,
        case_top_above_desk_mm=cad(85.73, "top of the folds, underside of the panel"),
        overall_height_mm=cad(109.66, "desk to the cap of the big knobs"),
        depth_with_sockets_mm=pub(376.9, "SPEC", "14.84 in with the sockets of both walls"),
        overhang=dict(
            left=cad(0),
            right=cad(0),
            rear=cad(0),
            front=cad(0),
            note="panel, tray and wood are level at front and rear; the panel stops 0.25 mm before the wood",
        ),
        panel_stack=dict(plate=cad(1.905, "0.075 in, z 85.73 to 87.62"), film=cad(0.26, "z 87.62 to 87.88", 0.1)),
    ),
    feet=dict(
        count=4,
        dia_mm=12.7,
        centres_mm=[[38.1, 25.4], [241.3, 25.4], [38.1, 332.74], [241.3, 332.74]],
        note="x from the front drawing, y from the side drawing",
    ),
    engine=dict(
        body_color="#202022",
        face_color="#202022",
        top_color="#232325",
        legend_color="#d6d7d7",
        legend_dim_color="#7c8180",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top film",
        material="printed film on 1.9 mm steel",
        finish="matt black, very fine grain that sparkles a little; white and grey printing",
        color="#232325",
        src="D18",
    ),
    dict(
        part="tray, front plate, panel",
        material="steel, painted",
        finish="fine black texture paint, dull",
        color="#202022",
        src="D13",
    ),
    dict(
        part="wood ends",
        material="solid wood, reddish brown (looks like stained cherry or walnut; the kind is not named)",
        finish="satin varnish, open grain along the length",
        color="#6b3a22",
        src="D15",
    ),
    dict(
        part="knob caps",
        material="aluminium, turned",
        finish="fine rings that give a bow-tie shine, bright bevel",
        color="#c9cacb",
        src="D18",
    ),
]
P.specs = dict(
    power="100 to 240 V AC, 50/60 Hz, 20 W, inlet with switch",
    weight_kg=4.7,
    usb="two USB ports, two computers at once",
    audio="24 bit, 44.1, 48 or 96 kHz over USB",
    isolator="three bands, -infinity to +10 dB, movable crossovers",
    depth_with_sockets_mm=376.9,
)
P.io = [
    dict(panel="rear", what="MAIN, XLR male, balanced", count=2),
    dict(panel="rear", what="BOOTH, 1/4 in TRS", count=2),
    dict(panel="rear", what="EXTERNAL FX LOOP send and return, RCA", count=4),
    dict(panel="rear", what="DECK 1 and DECK 2, PH/CD and AUX, RCA", count=8),
    dict(panel="rear", what="SESSION in and out, line, RCA", count=4),
    dict(panel="rear", what="SESSION in and out, S/PDIF, RCA orange", count=2),
    dict(panel="rear", what="phono ground posts", count=2),
    dict(panel="rear", what="slide switches: PH-CD two times, LINE-S/PDIF", count=3),
    dict(panel="rear", what="push switches: MIC/LINE, -10/+4", count=2),
    dict(panel="rear", what="MIC, XLR and 1/4 in combination socket", count=1),
    dict(panel="rear", what="USB type B with a light", count=2),
    dict(panel="rear", what="power inlet with switch", count=1),
    dict(panel="front", what="PHONES 1/4 in", count=1),
    dict(panel="front", what="PHONES 3.5 mm", count=1),
    dict(panel="top", what="PHONES 1/4 in", count=1),
]


# ---- shapes ----------------------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=8):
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


def circle(cx, cy, dia, n=32):
    return arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1)


def cuthex(flats, corners, turn=0, hole=None):
    """a hexagon whose corners are turned off to a circle"""
    f, c = flats / 2, corners / 2
    a = math.degrees(math.acos(f / c))
    q = []
    for i in range(6):
        q += [
            [R2(c * math.sin(math.radians(60 * i + b + turn))), R2(c * math.cos(math.radians(60 * i + b + turn)))]
            for b in (-a, a)
        ] + [
            [R2(c * math.sin(math.radians(60 * i + b + turn))), R2(c * math.cos(math.radians(60 * i + b + turn)))]
            for b in (a + (60 - 2 * a) * t for t in (1 / 3, 2 / 3))
        ]
    return q


def knurl(dia, n, deep):
    """n teeth with sloped flanks, as drawn on manual p.7"""
    o, i, s, q = dia / 2, dia / 2 - deep, 360 / n, []
    for k in range(n):
        q += [
            [R2(r * math.sin(math.radians(k * s + a * s))), R2(-r * math.cos(math.radians(k * s + a * s)))]
            for a, r in ((-0.27, o), (0.27, o), (0.36, i), (0.64, i))
        ]
    return q


rel = lambda pts, cx, cy: [[R2(x - cx), R2(y - cy)] for x, y in pts]
CROSS = lambda s, w, z, h: [
    dict(box=[s, w, h], at=[0, 0, R2(z - h)], cut=True),
    dict(box=[w, s, h], at=[0, 0, R2(z - h)], cut=True),
]

# ---- places on the top (manual p.16 and p.21; the holes are drawn as circles and squares) -----------------------------------
F = {q["id"]: q for q in json.load(open(f"{RAW}/work/top21.json"))["features"]}


def hole(kind, x, y, lo, hi):
    """the drawn hole nearest to (x, y): its middle and size are used, not the typed number"""
    c = [
        q
        for q in F.values()
        if (q["kind"] == kind or kind == "rect" and q["kind"] in ("rrect", "shape"))
        and lo <= q["w"] <= hi
        and abs(q["x"] - x) < 0.7
        and abs(q["y"] - y) < 0.7
    ]
    if not c:
        raise SystemExit(f"no drawn hole at {x}, {y}")
    return T[min(c, key=lambda q: abs(q["x"] - x) + abs(q["y"] - y))["id"]]


BIG = dict(
    low=(63.5, 27.94), mid=(139.7, 27.94), high=(215.9, 27.94), main=(234.95, 76.2), mix1=(95.25, 312.41), mix2=(184.15, 312.41)
)
MED = dict(
    session_out=(44.45, 76.2),
    mic_gain=(44.45, 127.0),
    session_in=(44.45, 222.24),
    session_filter=(44.45, 266.69),
    booth=(234.95, 213.35),
    pan=(234.95, 266.69),
    phones=(234.95, 312.41),
    **{
        f"{k}{n}": (x, y)
        for n, x in ((1, 95.25), (2, 184.15))
        for k, y in (("gain", 114.3), ("high", 151.12), ("mid", 186.68), ("low", 222.24), ("filter", 266.69))
    },
)
SMALL = dict(xover_low=(101.6, 39.37), xover_high=(177.8, 39.37), tone=(44.45, 168.9), resonance=(139.7, 261.61))
SRC = dict(source1=(95.25, 76.2), source2=(184.15, 76.2))
KEYS = dict(
    iso=(247.65, 39.37),
    mic_fx=(29.21, 151.12),
    fx1=(115.57, 204.46),
    fx2=(163.83, 204.46),
    session_cue=(62.23, 204.46),
    session_filter_on=(29.21, 284.47),
    filter_on1=(115.57, 284.47),
    filter_on2=(163.83, 284.47),
    split=(250.19, 284.47),
    cue1=(115.57, 331.46),
    cue2=(163.83, 331.46),
)
TOG = dict(
    mic=(29.21, 111.75), session_src=(29.21, 204.46), session_mode=(29.21, 248.91), mode1=(115.57, 248.91), mode2=(163.83, 248.91)
)
JACK = (44.45, 331.46)
SCREWS = [
    (18.29, 22.86),
    (139.7, 5.58),
    (139.7, 66.03),
    (139.7, 226.05),
    (139.7, 307.33),
    (247.65, 22.86),
    (29.21, 134.87),
    (29.21, 297.17),
    (18.29, 177.79),
    (18.29, 332.73),
    (261.11, 22.86),
    (261.11, 177.79),
    (261.11, 332.73),
    (52.07, 350.0),
    (229.87, 350.0),
]
LX, LY = [121.92, 157.48, 223.52, 246.38], [113.02 + 5.08 * i for i in range(16)]
HK = {k: hole("circle", *v, 11.2, 11.7) for k, v in {**BIG, **MED, **SMALL}.items()}
HS = {k: hole("circle", *v, 7.0, 7.4) for k, v in {**SRC, **TOG}.items()}
HQ = {k: hole("rect", *v, 9.6, 10) for k, v in KEYS.items()}
HJ = hole("circle", *JACK, 10.4, 10.8)
HP = [hole("circle", *v, 7.0, 7.4) for v in SCREWS]
HL = [[hole("rect", x, y, 5.8, 6.1) for y in LY] for x in LX]
HOLES = (
    [circle(q.x, q.y, float(q.w), 40) for q in (*HK.values(), *HS.values(), HJ, *HP)]
    + [rrect(q.x0, q.y0, q.x1, q.y1, 0.15, 2) for q in HQ.values()]
    + [rrect(q.x0, q.y0, q.x1, q.y1, 0.1, 1) for c in HL for q in c]
)

# ---- case, panel, wood -----------------------------------------------------------------------------------------------------
hw, hd, ch, ro, ri, st, fl = 127.0, 177.8, 79.38, 1.82, 0.6, 1.22, 12.7
U = (
    [[R2(-hw + fl), ch]]
    + arc(-hw + ro, ch - ro, ro, 90, 180, 6)
    + arc(-hw + ro, ro, ro, 180, 270, 6)
    + arc(hw - ro, ro, ro, 270, 360, 6)
    + arc(hw - ro, ch - ro, ro, 0, 90, 6)
    + [[R2(hw - fl), ch], [R2(hw - fl), R2(ch - st)]]
    + arc(hw - ro, ch - ro, ri, 90, 0, 4)
    + arc(hw - ro, ro, ri, 360, 270, 4)
    + arc(-hw + ro, ro, ri, 270, 180, 4)
    + arc(-hw + ro, ch - ro, ri, 180, 90, 4)
    + [[R2(-hw + fl), R2(ch - st)]]
)
SIDE = arc(-hd + ro, ro, ro, 270, 180, 6) + [[-hd, ch], [hd, ch], [hd, 0]]
BACK = (
    arc(-hd + ro, ro, ro, 270, 180, 6)
    + [[-hd, R2(ch - 0.02)], [R2(-hd + st), R2(ch - 0.02)]]
    + arc(-hd + ro, ro, ri, 180, 270, 4)
)
EAR = [(50.8, 21.59), (177.8, 63.49), (304.8, 21.59)]
P.part(
    "chassis",
    "Chassis: folded steel tray, bottom, both ends and rear wall",
    "chassis",
    dict(w=cad(254.0), d=cad(355.6), h=cad(79.38)),
    dims=dict(
        sheet=cad(1.22, "thickness of the walls"),
        fold_r_outside=cad(ro, "both long lower edges and the upper folds"),
        fold_r_inside=cad(ri),
        top_flange_w=est(fl, "the folds at the top turn inward and carry the panel; only their first 3 mm are drawn", 6),
        rear_joint_w=est(0.45, "thin dark joint between the rear wall and each end wall, as on the TTM57mkII", 0.2),
        rear_joint_from_side=est(0.95, "as on the TTM57mkII", 0.3),
        wood_hole_dia=est(3.2, "threaded holes that take the wood screws; hidden", 0.8),
        wood_hole_y=[cad(y) for y, z in EAR],
        wood_hole_z=[cad(z, "above the desk") for y, z in EAR],
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M20",
        tol=0.3,
        base="case bottom, 6.35 above the desk; x and y from the middle of the panel",
        solids=[dict(pts=U, d=355.6, within=dict(side=SIDE, w=260)), dict(side=BACK, w=251.65, at=[0, -0.01, 0])]
        + [dict(box=[0.45, 1.3, 74.1], at=[R2(s * (hw - 0.95)), R2(-hd + 0.6), 1.05], cut=True) for s in (1, -1)]
        + [
            dict(cyl=[3.2, 4], at=[R2(s * 124.5), R2(y - hd), R2(z - 6.35)], axis=[s, 0, 0], cut=True)
            for s in (1, -1)
            for y, z in EAR
        ]
        + [
            dict(cyl=[22.1, 6], at=[R2(x - CX), R2(-hd + 3), R2(26.77 - 6.35)], axis=[0, -1, 0], cut=True)
            for x in (194.31, 170.69)
        ]
        + [dict(box=[31.0, 6, 37.0], at=[R2(245.11 - CX), R2(-hd), R2(32.64 - 6.35 - 18.5)], cut=True)],
    ),
    material="steel 1.22 mm, painted",
    colour="#202022",
    finish="fine black texture paint, dull",
    detail=[
        "One sheet folded to a tray: round folds along both long lower edges; the rear wall is folded up between the end walls and leaves a thin dark joint near both corners.",
        "Both end walls are covered by the wood ends; three screws on each side go into them.",
        "The rear wall carries all sockets and the white printing.",
    ],
    refs=[
        ("M20", "front and side with dimensions and folds"),
        ("M8", "rear wall"),
        ("REAR", "rear wall, straight on"),
        ("D13", "rear wall of a show unit"),
        ("FRONT", "lower fold and feet"),
    ],
    build=[
        "Pull the U outline (bottom, two ends, folds at the top) along the depth of 355.6; round the lower rear edge.",
        "Rear wall between the ends, joint 0.45 mm at 0.95 mm from each side.",
        "Open the rear wall behind the two XLR sockets (22.1) and the power inlet: one looks into them. The other sockets hide their openings.",
    ],
    unknown=[
        "openings, screws and labels in the bottom",
        "what the end walls look like behind the wood: whether there are vents behind the five slots",
        "real width of the flanges under the panel",
    ],
)
P.place("chassis", "chassis", CX, CY, FOOT, note="x and y are the middle of the unit; z is the case bottom")
FZ = 46.9
FHOLE = [(44.45, 30.86, 9.7), (50.45, 48.64, 6.72), (50.6, 65.15, 6.0)]
SECT = (
    [[38.7, 0], [38.7, 1.22]]
    + [
        [R2(-38.7 + 1.8 - 1.8 * math.sin(math.radians(a))), R2(1.22 - 1.8 + 1.8 * math.cos(math.radians(a)))]
        for a in range(0, 91, 15)
    ]
    + [[-38.7, -10.0], [-37.48, -10.0]]
    + [
        [R2(-38.7 + 1.8 - 0.58 * math.sin(math.radians(a))), R2(1.22 - 1.8 + 0.58 * math.cos(math.radians(a)))]
        for a in range(90, -1, -30)
    ]
)
P.part(
    "front_plate",
    "Front plate",
    "plate",
    dict(
        w=front(250.6, "outline of the plate", 0.5),
        hgt=front(77.4, "outline of the plate", 0.4),
        protrude=est(1.22, "same sheet as the tray", 0.2),
    ),
    dims=dict(
        middle_above_desk=front(FZ, "z 8.2 to 85.6", 0.4),
        gap_to_case=front(1.0, "black gap to the tray left, right and below", 0.3),
        top_fold_r=front(1.8, "its top edge is folded back", 0.5),
        top_fold_depth=est(11.2, "the fold runs under the panel, not visible", 6),
        corner_notch_w=cad(1.79, "x 13.97 to 15.76 at all four corners", 0.3),
        corner_notch_h=cad(1.3, "both lower corners", 0.3),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.3,
        base="back of the plate; x right and y down as you look at the front",
        solids=[dict(side=SECT, w=250.6)]
        + [dict(cyl=[d, 4], at=[R2(x - CX), R2(FZ - z), -1.5], cut=True) for x, z, d in FHOLE]
        + [dict(box=[1.3, 1.3, 4], at=[R2(s * (125.3 - 0.65)), 38.05, -1.5], cut=True) for s in (1, -1)],
    ),
    material="steel, painted",
    colour="#202022",
    finish="fine black texture paint; white printing",
    detail=[
        "Stands between the front edges of the tray with a black gap of about 1 mm left, right and below.",
        "The top edge is a round fold; the two lower corners have small square cut-outs.",
        "Printing: PHONES under the 1/4 in socket, the maker logo and the model name in the middle.",
    ],
    refs=[
        ("FRONT", "the whole front, straight on"),
        ("D16", "front of a show unit from the left"),
        ("M20", "front with sockets and corners, line drawing"),
    ],
    build=[
        "Flat plate, its face level with the front edges of the tray, top edge folded back with radius 1.8.",
        "Three holes: 1/4 in socket, 3.5 mm socket, screw.",
        "Cut the two lower corners.",
    ],
    unknown=["how the plate is fixed: only one screw shows at the left"],
)
P.place(
    "front_plate",
    "front_plate",
    CX,
    Y1 - 1.22,
    FZ,
    face="front",
    note="x, y, z = middle of its back; its face is level with the front edges of the case",
)
P.part(
    "panel",
    "Top panel, steel",
    "plate",
    dict(w=d21(253.49, "F0"), d=d21(355.08, "F0"), h=cad(1.905, "0.075 in")),
    dims=dict(corner_r=est(0.6, "nearly square corners", 0.3), gap_to_wood=cad(0.25, "dark line along both wood ends")),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M21",
        tol=0.1,
        base="underside, 85.73 above the desk; x and y from the middle of the unit",
        xy=rel(rrect(12.956, 0.252, 266.444, 355.336, 0.6), CX, CY),
        holes=[rel(q, CX, CY) for q in HOLES],
    ),
    material="steel 1.9 mm, painted",
    colour="#202022",
    finish="fine black texture paint; only its edge shows",
    detail=["One plate over the whole top; the film on it stops 0.25 mm inside its edge.", "Fifteen flat head screws hold it."],
    refs=[("M20", "layers seen from the front and the side"), ("M21", "outline and openings"), ("D10", "rear edge close up")],
    build=["Rounded plate with all openings: 27 knobs and selectors, 11 square keys, 5 toggles, 64 lights, one jack, 15 screws."],
    unknown=["its real holes for the screws: countersunk or not lies under the heads"],
)
P.place("panel", "panel", CX, CY, cad(85.73, "underside"))
P.part(
    "overlay_cover",
    "Printed film on the panel (top cover, carries the printing)",
    "plate",
    dict(w=d21(252.98, "F1"), d=d21(354.58, "F1"), h=cad(0.26, "film", 0.1)),
    dims=dict(corner_r=d21(0.8, "F1", 0.2)),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M21",
        tol=0.1,
        base="underside, 87.62 above the desk; x and y from the middle of the unit",
        xy=rel(rrect(13.21, 0.51, 266.19, 355.09, 0.8), CX, CY),
        holes=[rel(q, CX, CY) for q in HOLES],
    ),
    material="printed film or coating",
    colour="#232325",
    finish="matt black with a very fine sparkling grain; white words, grey numbers, dots and lines",
    detail=[
        "All printing of the top sits on this layer.",
        "On the close-ups the surface looks like fine powder paint: the CAD draws it as a layer of its own, 0.26 mm thick.",
    ],
    refs=[
        ("M21", "outline, openings and printing"),
        ("TOP", "colours from above"),
        ("D18", "grain close up"),
        ("D10", "grain and rear edge"),
    ],
    build=["Thin sheet with the same openings as the panel.", "Lines first, then dots and words."],
    unknown=["whether it is a film or a thick coat of paint"],
)
P.place("overlay_cover", "overlay_cover", CX, CY, cad(87.62, "on the panel"), note="x and y are the middle of the unit")
SLOT = [(248.79, 29.65, 64.58), (256.73, 18.54, 75.69), (264.67, 18.54, 75.69), (272.61, 18.54, 75.69), (280.54, 29.65, 64.58)]
P.part(
    "wood_end",
    "Wood end",
    "panel",
    dict(w=cad(12.7, "thickness, 1/2 in"), d=cad(355.6), h=cad(81.53, "z 6.35 to 87.88")),
    dims=dict(
        edge_r=cad(1.59, "all four long edges"),
        width_seen=top(
            11.6, "wood seen from above between the dark gap and its outer edge: the round edges and the gap take the rest", 0.5
        ),
        slot_w=cad(3.175, "five upright slots with round ends, 1/8 in"),
        slot_y=[cad(q[0]) for q in SLOT],
        slot_z0=[cad(q[1], "lower end above the desk") for q in SLOT],
        slot_z1=[cad(q[2], "upper end above the desk") for q in SLOT],
        screw_y=[cad(y) for y, z in EAR],
        screw_z=[cad(z, "above the desk") for y, z in EAR],
        counterbore_dia=cad(9.5, "outer circle"),
        counterbore_dia_inner=cad(8.0, "second circle: small bevel at the mouth"),
        counterbore_deep=est(6.4, "the head lies deep in a dark hole", 2),
        hole_dia=est(3.6, "hidden under the head", 0.6),
        sign_y=[cad(66, "sunk maker sign, leave blank", 1), cad(162, "", 1)],
        sign_z=[cad(30, "", 1), cad(64, "", 1)],
    ),
    look=dict(type="chassis", style="solid wood"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M20",
        tol=0.2,
        base="lower edge, 6.35 above the desk; x and y from its own middle; -x is the outside",
        solids=[dict(pts=rrect(-6.35, 0, 6.35, 81.53, 1.59, 5), d=355.6)]
        + [
            dict(pts=rrect(-1.5875, 0, 1.5875, z1 - z0, 1.58, 6), d=20, turn=90, at=[0, R2(y - hd), R2(z0 - 6.35)], cut=True)
            for y, z0, z1 in SLOT
        ]
        + [dict(cyl=[8.0, 8.0], at=[0.05, R2(y - hd), R2(z - 6.35)], axis=[-1, 0, 0], cut=True) for y, z in EAR]
        + [dict(cyl=[3.6, 20], at=[-10, R2(y - hd), R2(z - 6.35)], axis=[1, 0, 0], cut=True) for y, z in EAR],
    ),
    material="solid wood, reddish brown",
    colour="#6b3a22",
    finish="satin varnish; fine grain runs along the depth, darker streaks, some pores",
    detail=[
        "Both ends are the same piece as a mirror image.",
        "Five upright slots with round ends: the three in the middle reach higher and lower than the two outer ones; it is dark inside.",
        "Three screws sit deep in round holes.",
        "The maker logo is sunk into the wood near the rear third: leave that place blank.",
        "The front and rear edges are sawn square: end grain, a little darker.",
    ],
    refs=[
        ("M20", "left end with slots, holes and thickness"),
        ("D15", "slots and screw holes close up"),
        ("LEFTW", "left end"),
        ("RIGHTW", "right end"),
        ("D16", "front edge"),
        ("FRONT", "front edges of both ends"),
    ],
    build=[
        "Rounded bar 12.7 x 81.53, 355.6 long.",
        "Cut the five slots right through and the three screw holes.",
        "Wood grain along the depth; use end grain on the two short faces.",
        "Mirror it for the right side.",
    ],
    unknown=[
        "kind of wood: no page names it",
        "depth of the slots: taken as cut through",
        "depth of the screw holes",
        "depth of the sunk sign",
    ],
)
P.place("wood_end", "wood_left", cad(6.35, "middle of its thickness"), CY, FOOT)
P.place("wood_end", "wood_right", cad(273.05, "middle of its thickness"), CY, FOOT, mirror=True)
P.part(
    "wood_screw",
    "Pan head screw of the wood ends",
    "screw",
    dict(dia=cad(6.9, "head"), h=est(12.0, "length is not visible", 4)),
    dims=dict(
        head_h=est(2.3, "usual pan head of this size", 0.5),
        cross_w=cad(3.4, "cross as drawn", 0.6),
        thread_dia=est(3.5, "fits the head", 0.7),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M20",
        tol=0.4,
        base="tip of the thread",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [1.4, 0.5],
                    [1.75, 1.2],
                    [1.75, 9.7],
                    [3.45, 9.7],
                    [3.45, 10.8],
                    [2.95, 11.55],
                    [1.7, 11.95],
                    [0, 12.0],
                ]
            )
        ]
        + CROSS(3.4, 0.85, 12.0, 1.4),
    ),
    material="steel, dark zinc",
    colour="#3a3a3c",
    finish="dark metal, cross recess",
    refs=[("M20", "heads with their cross"), ("D15", "two of them deep in their holes")],
    build=["Turn the screw, cut the cross."],
    unknown=["screw type and length"],
)
for s, x, ax in (("left", 16.1, (-1, 0, 0)), ("right", 263.3, (1, 0, 0))):
    for i, (y, z) in enumerate(EAR, 1):
        P.place(
            "wood_screw",
            f"wood_screw_{s}_{i}",
            est(x, "tip of the thread; the head lies at the bottom of the hole", 2),
            cad(y),
            cad(z),
            axis=ax,
            rot=(31 * i) % 90,
        )
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=cad(12.7), h=FOOT),
    dims=dict(
        edge_r=cad(3.17, "lower edge as drawn"),
        counterbore_dia=photo(6.4, "P17540", "spare part picture, scaled by the 12.7 mm outside", 0.5),
        hole_dia=photo(3.1, "P17540", "spare part picture", 0.5),
        counterbore_h=est(3.2, "depth is not readable on the picture", 1.2),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="M20",
        tol=0.8,
        base="the desk",
        rz=[
            [1.55, 3.2],
            [3.2, 3.2],
            [3.2, 0],
            [4.4, 0],
            [5.3, 0.25],
            [5.9, 0.75],
            [6.25, 1.5],
            [6.35, 2.3],
            [6.35, 6.35],
            [1.55, 6.35],
            [1.55, 3.2],
        ],
    ),
    material="rubber",
    colour="#141414",
    finish="matt black",
    detail=[
        "A plain round rubber foot with a round recess for its screw.",
        "The CAD draws the lower edge as a half round of 3.17; the photos show a smaller round: this outline lies between the two.",
    ],
    refs=[
        ("M20", "two feet in the front view and two in the side view"),
        ("FRONT", "the two front feet"),
        ("REAR", "the two rear feet"),
        ("P17540", "the foot on its own"),
    ],
    build=["Turn the outline."],
)
for i, (x, y) in enumerate(((38.1, 25.4), (241.3, 25.4), (38.1, 332.74), (241.3, 332.74)), 1):
    P.place("foot", f"foot_{i}", cad(x, "front view"), cad(y, "side view"), 0)
P.part(
    "panel_screw",
    "Panel screw, M3 flat head",
    "screw",
    dict(dia=d21(6.0, "flat of the head; 6.7 with its bevel"), h=pub(5.0, "P20259", "M3 x 5 mm in the part name")),
    dims=dict(
        opening_dia=d21(7.2, "hole in film and panel"),
        head_dia_outer=d21(6.7, "second circle"),
        thread_dia=pub(3.0, "P20259", "M3"),
        head_h=est(1.75, "usual flat head M3", 0.3),
        cross_w=d21(3.2, "cross as drawn", 0.2),
        below_face=est(0.15, "the head lies about level with the film", 0.2),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M21",
        tol=0.2,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.3, 0], [1.5, 0.3], [1.5, 3.25], [3.35, 4.85], [3.35, 4.9], [3.0, 5.0], [0, 5.0]])]
        + CROSS(3.2, 0.8, 5.0, 1.4),
    ),
    material="steel, black zinc",
    colour="#29292b",
    finish="satin dark metal with bright scratches in the cross",
    detail=[
        "A thin dark ring shows round every head.",
        'The parts list names M3 x 5 flat head (20259) and "small black, decor plate" (4734).',
    ],
    refs=[
        ("M21", "fifteen heads"),
        ("D10", "the middle one at the rear edge"),
        ("D18", "one at the front edge of the picture"),
        ("TOP", "heads in their holes"),
        ("P20259", "SCREW M3 x 5 mm flat head, black zinc"),
        ("P4734", "SCREW SMALL BLACK (DECOR PLATE)"),
    ],
    build=["Turn the screw, cut the cross."],
)
for i, q in enumerate(HP, 1):
    P.place(
        "panel_screw",
        f"panel_screw_{i}",
        q.x,
        q.y,
        est(R2(Hf - 0.15 - 5.0), "head about level with the printed face", 0.2),
        face="top",
        rot=(17 * i) % 90,
    )


# ---- knobs -----------------------------------------------------------------------------------------------------------------
def KNOBPART(id, nm, no, body, bodytop, cap, captop, teeth, deep, line0, line1, seen, pic, extra, dz=0.0):
    b0, b1, c1 = R2(2.99 + dz), R2(bodytop - Hf + dz), R2(captop - Hf + dz)
    r = cap / 2
    hh = (
        cad
        if not dz
        else (
            lambda v, what="", tol=0.6: photo(
                v, "BACKR", (what + "; " if what else "") + "2.1 mm lower than the small knob: mean of three solved photos", tol
            )
        )
    )
    P.part(
        id,
        nm,
        "knob",
        dict(dia=cad(body, "knurled body over the teeth"), h=hh(c1, "top of the cap")),
        dims=dict(
            opening_dia=d21(7.2 if dz else 11.43, "hole in the panel"),
            underside=hh(b0, "above the printed face"),
            body_top=hh(b1),
            cap_dia=cad(cap),
            cap_h=cad(R2(captop - bodytop)),
            cap_edge=cad(0.76, "bevel round the top"),
            teeth=d7(teeth, "counted on the drawn outline; on photos the real knob has a similar count (%s)" % seen, 4),
            teeth_deep=d7(deep, "outline inside to outside"),
            line_w=top(0.75, "black line on the cap", 0.15),
            line_from=d7(line0, "from the axis", 0.3),
            line_to=d7(line1, "from the axis", 0.3),
        ),
        look=dict(
            type="knob",
            style="black knurled body with a turned aluminium cap and a black line",
            cap_color="#c9cacb",
            body_color="#101011",
            line_color="#0d0f0f",
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="M20",
            tol=0.1,
            base="printed face; the line points to the rear at rotation 0",
            solids=[
                dict(xy=knurl(body, teeth, deep), h=R2(b1 - b0 - 0.35), at=[0, 0, b0]),
                dict(cyl=[R2(body - 2 * deep + 0.02), 0.35], at=[0, 0, R2(b1 - 0.35)]),
                dict(
                    rz=[[0, R2(b1 - 0.3)], [R2(r), R2(b1 - 0.3)], [R2(r), R2(c1 - 0.76)], [R2(r - 0.76), c1], [0, c1]],
                    colour="#c9cacb",
                    metal=True,
                ),
                dict(box=[0.75, R2(line1 - line0), 0.05], at=[0, R2(-(line0 + line1) / 2), R2(c1 - 0.02)], colour="#0d0f0f"),
            ],
        ),
        material="black plastic body, turned aluminium cap",
        colour="#101011",
        finish="body satin black; cap with fine turned rings that shine like a bow tie, bright polished bevel",
        detail=[
            "The whole height of the body is knurled with even upright teeth.",
            "The cap is a little narrower than the body and stands on it with a thin dark line between them.",
            "A black line runs from the middle of the cap to its edge.",
            (
                "It stands 3 mm over the panel: the bright nut shows under it."
                if not dz
                else "It sits close to the panel, no nut shows under it."
            ),
        ]
        + extra,
        motion=dict(kind="rotate", axis="z", range_deg=d21(300, "from the first to the last mark of the scale", 6)),
        mount="push fit on the shaft of the pot (21996)",
        refs=[
            ("M20", "front and side view with all heights"),
            ("M7", "outline with teeth, line"),
            (pic, "close up"),
            ("TOP", "caps from above"),
            ("FRONT", "outlines against white"),
            ("P" + no, "the knob on its own"),
        ],
        build=[
            "Pull the toothed outline up.",
            "Turn the cap with its bevel.",
            "Lay the black line on the cap.",
            "Rotate the whole knob round z.",
        ],
        unknown=["true number of teeth to the last one", "inside"],
        maker_part=no,
    )


KNOBPART(
    "knob_big",
    "Big knob, 23 mm, knurled, aluminium cap",
    "14780",
    23.36,
    107.98,
    21.34,
    109.66,
    58,
    0.48,
    0.0,
    10.35,
    "54 to 58",
    "D10",
    ["The part name gives 0.93 in (23.6 mm)."],
)
KNOBPART(
    "knob_medium",
    "Medium knob, 18.5 mm, knurled, aluminium cap",
    "14779",
    18.54,
    106.72,
    15.74,
    108.39,
    48,
    0.47,
    0.0,
    7.6,
    "42 to 48",
    "D18",
    [],
)
KNOBPART(
    "knob_small",
    "Small knob, 13.5 mm, knurled, aluminium cap",
    "14778",
    13.46,
    105.73,
    11.41,
    107.38,
    34,
    0.46,
    0.0,
    5.3,
    "32 to 37",
    "D18",
    [],
)
KNOBPART(
    "knob_source",
    "SOURCE knob: the small knob on a four-position switch",
    "14778",
    13.46,
    105.73,
    11.41,
    107.38,
    34,
    0.46,
    0.0,
    5.3,
    "32 to 37",
    "BACKR",
    ["Same knob as the other small ones, but it sits about 2.1 mm lower because the switch has no nut on the panel."],
    dz=-2.1,
)
P.part(
    "knob_nut",
    "Nut and washer under each knob",
    "other",
    dict(dia=cad(13.97, "washer, 0.55 in"), h=cad(3.1, "top of the nut above the printed face")),
    dims=dict(
        washer_h=cad(0.81),
        nut_flats=cad(12.7, "1/2 in"),
        nut_h=cad(2.29),
        nut_hole=est(9.5, "thread 3/8 in, hidden under the knob", 0.5),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M20",
        tol=0.2,
        base="printed face",
        solids=[
            dict(xy=circle(0, 0, 13.97, 48), holes=[circle(0, 0, 9.6, 30)], h=0.81, metal=True),
            dict(xy=cuthex(12.7, 14.4), holes=[circle(0, 0, 9.5, 30)], h=2.29, at=[0, 0, 0.81], round=0.2, metal=True),
            dict(cyl=[9.4, 2.9], at=[0, 0, 0], colour="#8d8f90", metal=True),
        ],
    ),
    material="nickel-plated steel",
    colour="#c9c6bd",
    finish="bright nickel",
    detail=[
        "The bright nut and washer show as a silver ring under every knob.",
        "The two SOURCE switches stand in a smaller hole (7.2) and have no nut on the panel: neither the drawing nor the photos show one.",
    ],
    refs=[
        ("M20", "nuts and washers seen from the side"),
        ("D10", "nuts under the small knobs"),
        ("D18", "nut under the small knob"),
        ("REAR", "nuts under the rear knobs"),
    ],
    build=["Flat ring, bright hexagon on it, round stub in the middle."],
)
KN = [
    ("low", "isolator", "iso.low", "Isolator low", "LOW", "d", 11),
    ("mid", "isolator", "iso.mid", "Isolator mid", "MID", "d", 11),
    ("high", "isolator", "iso.high", "Isolator high", "HIGH", "d", 11),
    ("main", "main", "main.level", "Main level", "MAIN", "n", 11),
    ("mix1", "channel I", "ch1.mix", "Channel I mix level", "MIX", "n", 9),
    ("mix2", "channel II", "ch2.mix", "Channel II mix level", "MIX", "n", 9),
    ("session_out", "session", "session.out_level", "Session out level", "SESSION OUT", "n", 10),
    ("mic_gain", "mic", "mic.gain", "Mic gain", "GAIN", "n", 10),
    ("session_in", "session", "session.in_level", "Session in level", "SESSION IN", "n", 10),
    ("session_filter", "session", "session.filter", "Session filter", "FILTER", "f", 10),
    ("booth", "main", "booth.level", "Booth level", "BOOTH", "n", 11),
    ("pan", "phones", "phones.pan", "Phones pan, cue to mix", "PAN", "p", 11),
    ("phones", "phones", "phones.level", "Phones level", "LEVEL", "n", 11),
]
for n, r in ((1, "I"), (2, "II")):
    KN += [
        (f"gain{n}", f"channel {r}", f"ch{n}.gain", f"Channel {r} gain", "GAIN", "n", 9),
        (f"high{n}", f"channel {r}", f"ch{n}.high", f"Channel {r} high", "HIGH", "e", 9),
        (f"mid{n}", f"channel {r}", f"ch{n}.mid", f"Channel {r} mid", "MID", "e", 9),
        (f"low{n}", f"channel {r}", f"ch{n}.low", f"Channel {r} low", "LOW", "e", 9),
        (f"filter{n}", f"channel {r}", f"ch{n}.filter", f"Channel {r} filter", "FILTER", "f", 9),
    ]
KN += [
    ("xover_low", "isolator", "iso.crossover_low", "Isolator crossover low to mid, Hz", "CROSSOVER", "x", 11),
    ("xover_high", "isolator", "iso.crossover_high", "Isolator crossover mid to high, Hz", "CROSSOVER", "y", 11),
    ("tone", "mic", "mic.tone", "Mic tone", "TONE", "t", 10),
    ("resonance", "filter", "filter.resonance", "Filter resonance", "RESONANCE", "r", 9),
]
SCALE = dict(
    n=dict(numbers=[str(i) for i in range(11)]),
    d=dict(ends=["-infinity", "+10"], centre="0 dB", dots=True),
    e=dict(ends=["OFF", "+6"], dots=True, centre_mark=True),
    f=dict(dots=True, centre_mark=True),
    p=dict(ends=["CUE", "MIX"], dots=True, centre_mark=True),
    x=dict(numbers=["80", "135", "225", "380", "640"]),
    y=dict(numbers=["1.0k", "1.7k", "2.8k", "4.75k", "8.0k"]),
    t=dict(ends=["BASS", "TREBLE"], centre_mark=True),
    r=dict(ends=["LOW", "HIGH"], dots=True),
)
for k, sec, id, nm, lab, sc, pg in KN:
    q = HK[k]
    P.put(
        "knob_big" if k in BIG else "knob_medium" if k in MED else "knob_small",
        id,
        (q.x, q.y),
        sec,
        nm,
        label=lab,
        scale=SCALE[sc],
        manual_ref=f"p.{pg}",
    )
    P.place("knob_nut", id + ".nut", q.x, q.y, H, face="top", rot=(37 * len(id)) % 60, note="each nut stands at its own angle")
for n, r in ((1, "I"), (2, "II")):
    q = HS[f"source{n}"]
    P.put(
        "knob_source",
        f"ch{n}.source",
        (q.x, q.y),
        f"channel {r}",
        f"Channel {r} source, 4 positions",
        label="SOURCE",
        type="rotary_switch",
        positions=[f"USB {n}A", f"PH/CD {n}", f"AUX {n}", f"USB {n}B"],
        steps_deg=[-45, -15, 15, 45],
        rot_deg=-15,
        manual_ref="p.9",
    )

# ---- keys, toggles, lights, the jack on the top ----------------------------------------------------------------------------
P.part(
    "key_white",
    "Lit square key, milky white",
    "button",
    dict(w=d21(8.6, "cap", 0.15), d=d21(8.6, "cap", 0.15), h=cad(5.15, "flat top")),
    dims=dict(
        opening_w=d21(9.8),
        opening_d=d21(9.8),
        edge_r=cad(0.25, "upper edge"),
        pressed_h=est(4.6, "moves about half a millimetre", 0.4),
    ),
    look=dict(type="button", style="white translucent square cap", cap_color="#e6e7ea"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M20",
        tol=0.15,
        base="printed face; the cap goes on below it",
        solids=[dict(inset=[[0, -2.4], [0, 4.9], [0.08, 5.08], [0.25, 5.15]], w=8.6, d=8.6, r=0.35)],
    ),
    light=dict(colour="by key, see the control"),
    material="milky translucent plastic",
    colour="#e6e7ea",
    finish="satin white, glows as a whole when lit",
    detail=[
        "A plain square cap with sharp edges; nothing is printed on it.",
        "A thin dark gap of 0.6 mm runs round it.",
        "The parts list has the switch with a yellow (22113) and with a green light (22112).",
    ],
    motion=dict(kind="press", travel_mm=est(0.5, "usual for such a switch", 0.3)),
    refs=[
        ("D18", "two of them close up, off"),
        ("TOP", "from above, some lit"),
        ("M20", "height from the side"),
        ("M21", "cap and opening"),
        ("P22113", "the switch with a yellow light"),
        ("P22112", "the switch with a green light"),
    ],
    build=["Square block with tiny round edges.", "Light it from inside as a whole."],
    unknown=["part number of the cap itself"],
)
KEYN = [
    ("iso", "isolator", "iso.on", "Isolator on", "ISO", "#3ddc3a", 11),
    ("mic_fx", "mic", "mic.fx", "Mic to effects", "FX", "#3f7bff", 10),
    ("session_cue", "session", "session.cue", "Session cue", "CUE", "#ffb52e", 11),
    ("session_filter_on", "session", "session.filter_on", "Session filter on", "FILTER", "#3ddc3a", 10),
    ("split", "phones", "phones.split", "Split cue", "SPLIT", "#ffb52e", 11),
]
for n, r in ((1, "I"), (2, "II")):
    KEYN += [
        (f"fx{n}", f"channel {r}", f"ch{n}.fx", f"Channel {r} to effects", "FX", "#3f7bff", 9),
        (f"filter_on{n}", f"channel {r}", f"ch{n}.filter_on", f"Channel {r} filter on", "FILTER", "#3ddc3a", 9),
        (f"cue{n}", f"channel {r}", f"ch{n}.cue", f"Channel {r} cue", "CUE", "#ffb52e", 9),
    ]
for k, sec, id, nm, lab, col, pg in KEYN:
    P.put(
        "key_white",
        id,
        (HQ[k].x, HQ[k].y),
        sec,
        nm,
        label=lab,
        light=col,
        light_src="M9" if lab in ("FX", "FILTER", "CUE") else "TOP",
        manual_ref=f"p.{pg}",
    )


def LEVER(a):
    ax = [0, R2(-math.sin(math.radians(a))), R2(math.cos(math.radians(a)))]
    return [
        dict(
            rz=[[0, 0], [0.95, 0], [0.95, 5.2], [1.33, 5.7], [1.33, 6.75], [1.1, 7.2], [0.6, 7.45], [0, 7.5]],
            at=[0, 0, -0.6],
            axis=ax,
            colour="#b9bbbd",
            metal=True,
        )
    ]


P.part(
    "toggle",
    "Small toggle switch",
    "switch",
    dict(dia=cad(6.18, "bush"), h=cad(6.93, "round tip of the lever")),
    dims=dict(
        opening_dia=d21(7.2, "hole in the panel"),
        bush_h=cad(0.92, "top of the bush"),
        bush_bevel=cad(0.71, "from dia 6.18 to 4.76"),
        bush_bore=top(3.9, "dark hole in the bush", 0.3),
        keyway_w=photo(0.9, "D18", "two small notches in the rim, front and rear", 0.3),
        lever_dia=cad(2.66, "round tip"),
        lever_neck=photo(1.9, "D18", "thinner neck below the tip", 0.4),
        lean_deg=cad(17, "to each side", 4),
    ),
    look=dict(type="switch", style="bat toggle"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M20",
        tol=0.3,
        base="printed face; the lever leans to the rear at rotation 0",
        solids=[
            dict(
                rz=[[1.95, -2.0], [3.09, -2.0], [3.09, 0.21], [2.38, 0.92], [1.95, 0.92], [1.95, -2.0]],
                colour="#b3aca0",
                metal=True,
            ),
            dict(cyl=[3.9, 0.3], at=[0, 0, -1.6], colour="#050505"),
            dict(box=[0.9, 1.4, 0.8], at=[0, 2.75, 0.25], cut=True),
            dict(box=[0.9, 1.4, 0.8], at=[0, -2.75, 0.25], cut=True),
        ]
        + LEVER(17),
    ),
    material="nickel-plated bush, chrome lever",
    colour="#b3aca0",
    finish="bush satin nickel, lever polished",
    detail=[
        "A round threaded bush without a nut, with a small notch in its rim at the front and at the rear.",
        "The lever has a thin neck and a thicker round tip.",
        "Three-way switches also stop upright in the middle.",
    ],
    motion=dict(kind="tilt", axis="front to rear", steps_deg=[-17, 0, 17]),
    refs=[
        ("D18", "two of them close up"),
        ("TOP", "all five from above"),
        ("M20", "bush and lever from the front and the side"),
        ("M21", "hole and bush"),
    ],
    build=[
        "Turn the bush, cut the two notches, leave it black inside.",
        "Lever with its thicker tip, tilts round a point 0.6 mm below the panel.",
    ],
    unknown=["part number"],
)
for k, sec, id, nm, pos, rot, pg in (
    ("mic", "mic", "mic.switch", "Mic: duck, on, off", ["DUCK", "ON", "OFF"], 180, 10),
    ("session_src", "session", "session.source", "Session source: USB aux or session in", ["USB AUX", "SESSION IN"], 0, 9),
    ("session_mode", "session", "session.filter_mode", "Session filter mode", ["HP", "L-H", "LP"], 180, 9),
    ("mode1", "channel I", "ch1.filter_mode", "Channel I filter mode", ["HP", "L-H", "LP"], 180, 9),
    ("mode2", "channel II", "ch2.filter_mode", "Channel II filter mode", ["HP", "L-H", "LP"], 0, 9),
):
    P.put("toggle", id, (HS[k].x, HS[k].y), sec, nm, positions=pos, rot_deg=rot, orientation="vertical", manual_ref=f"p.{pg}")
P.part(
    "led_lens",
    "Level light: small oblong lens",
    "lens",
    dict(w=d21(5.0, "lens"), d=d21(2.33, "lens"), h=cad(0.65, "top above the printed face", 0.2)),
    dims=dict(
        opening_w=d21(5.97),
        opening_d=d21(3.05),
        rim_w=d21(5.46, "dark rim"),
        rim_d=d21(2.54, "dark rim"),
        pitch=d21(5.08, "from light to light"),
    ),
    look=dict(type="led", style="oblong light in a dark slot"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M21",
        tol=0.2,
        base="printed face",
        solids=[
            dict(box=[5.46, 2.54, 1.2], at=[0, 0, -2.0], colour="#08080a"),
            dict(box=[5.0, 2.33, 2.15], at=[0, 0, -1.5], bevel=0.12, r=0.15),
        ],
    ),
    light=dict(colour="see the meter"),
    material="translucent plastic",
    colour="#3c3d3f",
    finish="satin, dark grey when it is off",
    detail=["Sixteen in a column, one word or number beside each.", "It stands a little out of its slot."],
    refs=[
        ("TOP", "all 64, about half of them lit"),
        ("M21", "slot and lens"),
        ("M20", "height from the front"),
        ("M9", "yellow during peaks"),
    ],
    build=["Small block in the slot, dark below it."],
    unknown=["depth below the panel"],
)
COL = ["#ff2a1f"] + ["#ffc400"] * 5 + ["#2bff1f"] * 10
NUM = ["OL", "+10", "+7", "+5", "+3", "+2", "+1", "0", "-1", "-2", "-3", "-5", "-7", "-10", "-15", "-24"]
for c, (id, sec, nm) in enumerate(
    (
        ("ch1.meter", "channel I", "Channel I level"),
        ("ch2.meter", "channel II", "Channel II level"),
        ("main.meter_l", "main", "Main level, left"),
        ("main.meter_r", "main", "Main level, right"),
    )
):
    made = []
    for i, q in enumerate(HL[c], 1):
        P.place("led_lens", f"{id}.light_{i}", q.x, q.y, H, face="top")
        made.append(f"{id}.light_{i}")
    P.control_of(
        made,
        id,
        (HL[c][0].x, d21(151.12)),
        sec,
        nm,
        "led_meter",
        w=5.0,
        d=78.53,
        h=0.65,
        inside=True,
        leds=dict(
            count=16,
            pitch=5.08,
            y0=113.02,
            columns=[LX[c]],
            w=5.0,
            d=2.33,
            colors=COL,
            labels=NUM,
            shape="rect",
            note="red for overload: manual p.11; yellow at +2 and +3 and green from +1 down: seen lit; +5 to +10 taken as yellow (est)",
        ),
        manual_ref="p.9, p.11",
    )
P.part(
    "phones_top",
    "Headphones socket 1/4 in on the top",
    "socket",
    dict(dia=cad(9.5, "thread"), h=cad(5.1, "front ring", 0.3)),
    dims=dict(opening_dia=d21(10.6, "hole in the panel"), hole_dia=d21(6.6), neck_dia=cad(8.6, "narrower end", 0.3)),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M20",
        tol=0.3,
        base="printed face",
        solids=[
            dict(
                rz=[
                    [3.3, -1.5],
                    [4.75, -1.5],
                    [4.75, 3.9],
                    [4.3, 4.3],
                    [4.3, 4.85],
                    [4.05, 5.1],
                    [3.5, 5.1],
                    [3.3, 4.9],
                    [3.3, -1.5],
                ],
                metal=True,
            ),
            dict(cyl=[6.6, 0.5], at=[0, 0, -1.2], colour="#030303"),
        ],
    ),
    material="nickel-plated brass",
    colour="#c4c6c8",
    finish="polished nickel",
    detail=["The same kind of socket as in the front wall, with its nut and washer."],
    refs=[
        ("TOP", "from above"),
        ("M20", "from the front and the side"),
        ("M21", "hole and rings"),
        ("FRONT", "behind the front edge"),
        ("P19705", "JACK 1/4in PHONE, stereo, with thread"),
    ],
    build=["Turn the thread tube, black inside."],
    unknown=["which of the two jack numbers sits here"],
)
P.put(
    "phones_top",
    "phones.jack_top",
    (HJ.x, HJ.y),
    "phones",
    "Headphones 1/4 in, top",
    label="PHONES",
    type="socket",
    manual_ref="p.11",
)
P.part(
    "hex_nut",
    "Bright hexagon nut and washer of the 1/4 in headphone sockets",
    "other",
    dict(dia=cad(16.0, "washer"), h=cad(3.1, "front of the nut")),
    dims=dict(
        washer_h=cad(0.81), nut_flats=cad(12.7, "1/2 in"), nut_h=cad(2.29), hole_dia=pub(9.525, "P681", "3/8 in in the part name")
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M20",
        tol=0.2,
        base="face of the wall",
        solids=[
            dict(xy=circle(0, 0, 16.0, 48), holes=[circle(0, 0, 9.6, 30)], h=0.81, metal=True),
            dict(xy=cuthex(12.7, 14.5), holes=[circle(0, 0, 9.55, 30)], h=2.29, at=[0, 0, 0.81], round=0.2, metal=True),
        ],
    ),
    material="nickel-plated steel",
    colour="#c9cbcd",
    finish="bright nickel, corners a little rounded",
    detail=["The washer is wider than the nut and shows as a thin bright ring behind it.", "Each nut stands at its own angle."],
    refs=[
        ("FRONT", "front nut, straight on"),
        ("D16", "front nut and washer"),
        ("M20", "both nuts from the front and the side"),
        ("P681", "NUT HEX 3/8in DECOR"),
    ],
    build=["Flat ring, hexagon 12.7 across the flats on it, hole for the thread."],
    maker_part="681",
)
P.place("hex_nut", "phones.jack_top.nut", HJ.x, HJ.y, H, face="top", rot=14)

# ---- rear wall: sockets (own x runs to the right as one looks at the wall, own y down) --------------------------------------
P.part(
    "power_inlet",
    "Power inlet with rocker switch",
    "socket",
    dict(w=r8(33.0, "black frame"), hgt=r8(40.0, "black frame"), protrude=cad(3.0, "frame, seen from the side", 0.3)),
    dims=dict(
        frame_r=r8(1.0, "corners", 0.3),
        well_w=r8(29.8, "switch well"),
        well_h=r8(14.8, "switch well"),
        rocker_w=r8(26.5, "rocker"),
        rocker_h=r8(12.0, "rocker"),
        inlet_w=r8(24.0, "opening for the plug"),
        inlet_h=r8(16.0, "opening for the plug"),
        inlet_corner_cut=r8(5.1, "both upper corners", 0.5),
        pin_w=r8(2.0),
        pin_h=r8(4.0),
        pin_pitch=r8(14.0),
        inlet_deep=est(14.0, "usual for this inlet; the pins end inside", 3),
        earth_pin_up=r8(4.0, "stands higher than the two others"),
    ),
    look=dict(type="socket", style="iec_c14 with rocker"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-16.5, -20.0, 16.5, 20.0, 1.0),
                holes=[
                    rrect(-14.9, -17.9, 14.9, -3.1, 0.8),
                    [
                        [-12.0, 14.5],
                        [-10.0, 16.5],
                        [10.0, 16.5],
                        [12.0, 14.5],
                        [12.0, 5.6],
                        [6.9, 0.5],
                        [-6.9, 0.5],
                        [-12.0, 5.6],
                    ],
                ],
                h=3.0,
            ),
            dict(box=[29.8, 14.8, 0.3], at=[0, -10.5, 0], colour="#060606"),
            dict(
                xy=rrect(-15.4, -18.4, 15.4, 18.4, 1.0),
                holes=[
                    [[-12.0, 14.5], [-10.0, 16.5], [10.0, 16.5], [12.0, 14.5], [12.0, 5.6], [6.9, 0.5], [-6.9, 0.5], [-12.0, 5.6]]
                ],
                h=14.0,
                at=[0, 0, -14.0],
                colour="#0a0a0b",
            ),
            dict(box=[24.0, 16.0, 0.3], at=[0, 8.5, -14.0], colour="#050505"),
            dict(
                pts=[[-13.25, 0.3], [13.25, 0.3], [13.25, 1.4], [0, 2.4], [-13.25, 4.2]],
                d=12.0,
                at=[0, -10.5, 0],
                colour="#131315",
            ),
            dict(box=[0.35, 3.6, 0.12], at=[10.6, -10.5, 1.55], colour="#d9dcdc"),
        ]
        + [
            dict(box=[2.0, 4.0, 12.0], at=[a, b, -13.7], colour="#b9b6ae", metal=True)
            for a, b in ((0, 6.5), (-7.0, 10.5), (7.0, 10.5))
        ],
    ),
    material="black plastic",
    colour="#101012",
    finish="satin black; white O and I on the rocker",
    detail=[
        "Rocker on top: O at the left, I at the right as you look at it.",
        "Three-pin inlet below with two cut upper corners, earth pin on top in the middle.",
    ],
    refs=[
        ("REAR", "frame, rocker, pins"),
        ("M8", "all sizes"),
        ("D13", "on a show unit"),
        ("P19071", "PLUG IEC PWR 250V 10A PNL SWITCH"),
    ],
    build=["Frame with two openings.", "Tilted rocker in the upper one, three flat pins in the lower one."],
    standard="IEC 60320 C14 inlet",
    unknown=["which side of the rocker is pressed on the pictures"],
    maker_part="19071",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=r8(12.83, "opening in the wall"),
        hgt=r8(11.3, "opening in the wall"),
        protrude=cad(0.51, "the shell ends about level with the wall", 0.3),
    ),
    dims=dict(
        mouth_w=t57(9.15, "dark opening", 0.3),
        mouth_h=t57(8.2, "dark opening", 0.4),
        tongue_w=t57(5.6, "orange tongue"),
        tongue_h=t57(3.15, "orange tongue"),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-6.0, -5.65, 6.0, 5.65, 0.4, 2),
                holes=[[[-4.55, 4.1], [4.55, 4.1], [4.55, -2.3], [2.75, -4.1], [-2.75, -4.1], [-4.55, -2.3]]],
                h=0.51,
                colour="#b9bbbd",
                metal=True,
            ),
            dict(box=[9.1, 8.2, 0.05], colour="#5e130d"),
            dict(box=[5.6, 3.15, 0.45], colour="#cc3a22"),
        ],
    ),
    material="plated steel shell, red-orange plastic inside",
    colour="#b9bbbd",
    finish="bright nickel, dark red floor with a brick red tongue",
    detail=["The two upper corners of the mouth are cut."],
    refs=[("REAR", "both sockets"), ("M8", "places and sizes"), ("D13", "on a show unit"), ("P17448-R", "the socket on its own")],
    build=["Shell with the usual type B opening, two upper corners cut.", "Dark floor, red tongue in the middle."],
    standard="USB type B",
    maker_part="17448-R",
)
P.part(
    "usb_led",
    "USB light, 3 mm clear dome",
    "led",
    dict(dia=r8(2.9, "dome"), protrude=cad(0.9, "top of the dome", 0.3)),
    look=dict(type="lamp"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="M8",
        tol=0.3,
        base="face of the rear wall",
        rz=[[0, 0], [1.45, 0], [1.36, 0.42], [1.05, 0.7], [0.55, 0.86], [0, 0.9]],
    ),
    material="clear plastic",
    colour="#aab0b6",
    finish="clear dome",
    refs=[("REAR", "beside the USB sockets"), ("M8", "drawn 1.1 mm further away from the sockets")],
    build=["Clear dome."],
    unknown=["colour of the light: not seen lit"],
)
P.part(
    "xlr_male",
    "XLR output, male, three gold pins",
    "socket",
    dict(dia=r8(22.0, "round body; the photo gives 21.7"), protrude=t57(0.6, "its front stands about level with the wall", 1.0)),
    dims=dict(
        wall_hole=r8(22.1),
        cup_dia=r8(16.0, "inner wall of the cup"),
        cup_deep=est(13.0, "usual for such a socket", 3),
        pin_dia=r8(2.38),
        pin_from_middle=r8(4.05, "left and right; the lower one 3.95"),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(rz=[[8.0, -6], [11.0, -6], [11.0, 0.3], [10.7, 0.6], [8.3, 0.6], [8.0, 0.3], [8.0, -6]], colour="#121214"),
            dict(cyl=[16.0, 0.3], at=[0, 0, -5.9], colour="#070708"),
        ]
        + [
            dict(rz=[[0, -5.8], [1.19, -5.8], [1.19, -1.6], [0.8, -1.1], [0, -1.0]], at=[a, b, 0], colour="#c9a55c", metal=True)
            for a, b in ((-4.05, 0), (4.05, 0), (0, 3.95))
        ],
    ),
    material="black plastic, gold-plated pins",
    colour="#121214",
    finish="satin black, gold pins",
    detail=["Pin 1 and pin 2 left and right, pin 3 below."],
    refs=[("REAR", "both sockets"), ("M8", "places and sizes"), ("D13", "on a show unit"), ("M11", "balanced outputs")],
    build=["Black ring with a deep cup, three gold pins.", "Two screws of their own (wall_screw_small)."],
    standard="XLR-3 male",
    unknown=["depth of the cup"],
)
P.part(
    "jack_quarter",
    "1/4 in socket, plastic thread with a nickel front ring",
    "socket",
    dict(dia=r8(11.1, "crest of the thread"), protrude=cad(7.89, "front of the neck", 0.3)),
    dims=dict(
        thread_root=r8(9.7),
        neck_dia=r8(9.7),
        ring_dia=t57(8.3, "nickel ring at the front", 0.3),
        hole_dia=t57(6.6, "hole; drawn 6.5"),
    ),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[[3.3, -1], [5.4, -1], [5.4, 6.6], [4.85, 6.9], [4.85, 7.7], [4.3, 7.89], [3.3, 7.89], [3.3, -1]],
                colour="#101012",
            ),
            dict(rz=[[3.25, 7.0], [4.15, 7.0], [4.15, 8.0], [3.8, 8.15], [3.4, 7.95], [3.25, 7.0]], colour="#b8b8b4", metal=True),
            dict(cyl=[6.6, 0.6], at=[0, 0, 2.0], colour="#030303"),
        ],
    ),
    material="black plastic thread, nickel-plated ring",
    colour="#101012",
    finish="dull black, bright front ring",
    detail=["The black plastic nut (its own piece) holds it from outside."],
    refs=[
        ("REAR", "both sockets"),
        ("M8", "places, thread and steps"),
        ("D13", "on a show unit"),
        ("P19705", "JACK 1/4in PHONE, stereo, with thread"),
        ("P22895", "JACK 1/4in PHONE, stereo, shield"),
    ],
    build=["Turn the thread tube with its thinner neck, ring in its front, black inside."],
    unknown=["which of the two jack numbers sits here"],
)
P.part(
    "jack_nut",
    "Black plastic nut of the booth sockets",
    "other",
    dict(dia=r8(15.5, "flange"), protrude=cad(5.0, "front of the hexagon", 0.3)),
    dims=dict(
        flange_h=r8(3.8, "round part", 0.3),
        flats=drw(13.05, "P17997", "hexagon, read on the Sixty-One, same part", 0.4),
        hole_dia=r8(11.1, "thread"),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(xy=circle(0, 0, 15.5, 48), holes=[circle(0, 0, 11.0, 30)], h=3.8),
            dict(xy=cuthex(13.05, 14.6), holes=[circle(0, 0, 11.0, 30)], h=1.2, at=[0, 0, 3.8]),
        ],
    ),
    material="black plastic",
    colour="#111113",
    finish="satin black",
    refs=[("REAR", "nuts round both sockets"), ("M8", "steps"), ("P17997", "NUT HEX 1/4in PLASTIC STACK JACK")],
    build=["Round flange with a low hexagon on it, hole for the thread."],
    maker_part="17997",
)
for id, nm, c in (
    ("rca_white", "RCA socket, gold, white insert (left)", "#eceef0"),
    ("rca_red", "RCA socket, gold, red insert (right)", "#a92a2c"),
    ("rca_orange", "RCA socket, gold, orange insert (S/PDIF)", "#e8641c"),
):
    P.part(
        id,
        nm,
        "socket",
        dict(dia=r8(8.3, "barrel; the photo gives 8.05"), protrude=cad(6.79, "front edge of the barrel")),
        dims=dict(
            wall_hole=r8(11.56),
            collar_dia=r8(10.5, "notched collar"),
            collar_h=r8(0.9, "collar", 0.3),
            notches=t57(4, "at 45 degrees", 0),
            edge_r=r8(0.5, "front edge"),
            insert_dia=r8(6.0, "plastic insert"),
            hole_dia=t57(3.3, "pin hole; drawn 3.4, photo 3.1"),
        ),
        look=dict(type="socket", style="rca", insert_color=c),
        profile=dict(
            kind="solids",
            c="drw",
            src="M8",
            tol=0.25,
            base="face of the rear wall",
            solids=[
                dict(rz=[[0, 0], [5.78, 0], [5.78, 0.04], [0, 0.04]], colour="#070708"),
                dict(
                    rz=[[4.0, 0.02], [5.25, 0.02], [5.25, 0.6], [4.9, 0.9], [4.0, 0.9], [4.0, 0.02]], colour="#cfccc3", metal=True
                ),
            ]
            + [
                dict(
                    box=[1.1, 2.4, 2.4],
                    at=[R2(4.95 * math.sin(math.radians(a))), R2(4.95 * math.cos(math.radians(a))), 0.05],
                    turn=-a,
                    cut=True,
                )
                for a in (45, 135, 225, 315)
            ]
            + [
                dict(
                    rz=[[3.1, 0.02], [4.15, 0.02], [4.15, 6.29], [4.0, 6.65], [3.65, 6.79], [3.2, 6.6], [3.1, 6.2], [3.1, 0.02]],
                    colour="#c9a964",
                    metal=True,
                ),
                dict(rz=[[1.6, 0.02], [3.1, 0.02], [3.1, 5.7], [2.8, 6.0], [1.9, 6.0], [1.6, 5.7], [1.6, 0.02]], colour=c),
                dict(cyl=[3.3, 0.4], at=[0, 0, 1.4], colour="#030303"),
            ],
        ),
        material="gold-plated brass, plastic insert, nickel-plated collar",
        colour="#c9a964",
        finish="polished gold, glossy insert",
        detail=[
            "The barrel stands on a round collar with four small notches at 45 degrees; the collar fills the hole in the wall.",
            "Insert white for left, red for right; it ends 0.8 mm inside the barrel.",
        ],
        refs=[
            ("REAR", "eighteen sockets"),
            ("D11", "four close up"),
            ("M8", "places, steps"),
            ("D13", "on a show unit"),
            ("P12058", "the block of four on its own"),
        ],
        build=["Turn collar and barrel, cut the four notches.", "Put the insert in, leave the pin hole black."],
        maker_part="12058",
    )
P.part(
    "push_button",
    "Push switch in the rear wall",
    "button",
    dict(dia=r8(5.59, "button"), protrude=cad(4.93, "the MIC / LINE switch in the side view")),
    dims=dict(wall_hole=r8(6.15), travel=est(2.7, "as on the TTM57mkII", 0.6), edge=t57(0.4, "round front edge", 0.2)),
    look=dict(type="button", style="push push", cap_color="#1a1a1c"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.3,
        base="face of the rear wall; drawn released",
        solids=[
            dict(cyl=[6.15, 0.04], colour="#040404"),
            dict(rz=[[0, 0], [2.795, 0], [2.795, 4.55], [2.6, 4.83], [2.3, 4.93], [0, 4.93]]),
        ],
    ),
    material="black plastic",
    colour="#1a1a1c",
    finish="satin black",
    detail=["Out = the sign with the raised block (LINE, +4); in = the flat sign (MIC, -10)."],
    motion=dict(kind="push push", travel_mm=est(2.7, "as on the TTM57mkII", 0.6)),
    refs=[
        ("REAR", "both"),
        ("D11", "one close up"),
        ("M8", "places and height"),
        ("P2121", "SWITCH PUSH 4P2T"),
        ("P2122", "SWITCH PUSH 2P2T, right angle"),
    ],
    build=["Round button in a slightly wider hole.", "For the pressed state let about 2.2 mm stand out."],
    unknown=["which of the two switch numbers sits where"],
)
P.part(
    "ground_post",
    "Phono ground post",
    "terminal",
    dict(dia=r8(12.7, "hub and knurled ring"), protrude=cad(16.43, "front; the photos give 16.0 to 17.4, the nut turns", 0.7)),
    dims=dict(
        hub_h=r8(3.99, "hub on the wall"),
        neck_dia=r8(11.18),
        knurl_from=r8(8.56),
        knurl_to=r8(14.4),
        boss_dia=r8(10.54, "front face"),
        dimple_dia=t57(0.35, "turning mark in the middle", 0.15),
    ),
    look=dict(type="terminal", style="knurled thumb nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [6.35, 0],
                    [6.35, 3.23],
                    [5.59, 3.99],
                    [5.59, 7.8],
                    [5.4, 8.0],
                    [5.4, 8.4],
                    [6.0, 8.56],
                    [6.35, 8.8],
                    [6.35, 14.4],
                    [6.1, 14.75],
                    [5.6, 14.91],
                    [5.27, 14.91],
                    [5.27, 15.93],
                    [5.1, 16.28],
                    [4.77, 16.43],
                    [0.3, 16.43],
                    [0, 16.25],
                ],
                colour="#bdbcb8",
                metal=True,
            )
        ],
    ),
    material="nickel-plated brass",
    colour="#bdbcb8",
    finish="polished nickel, fine diamond knurl on the hub and the wide ring, turned rings on the front face",
    detail=[
        "A thumb nut on a hub: both the hub at the wall and the wide ring carry a fine diamond knurl.",
        "The front face shows fine turning rings and a tiny mark in the middle.",
        "A ground wire goes under the wide ring.",
    ],
    refs=[
        ("REAR", "both posts from the front"),
        ("BACKR", "the two knurled bands"),
        ("M8", "outline from the side"),
        ("D11", "one post at an angle"),
        ("D14", "both posts"),
        ("P19208", "nut, hub and screw on their own"),
    ],
    build=["Turn the outline.", "Knurl the hub and the wide ring with a fine diamond pattern."],
    unknown=["number of ridges"],
    maker_part="19208",
)
P.part(
    "mic_combo",
    "Mic input: XLR and 1/4 in combination socket",
    "socket",
    dict(w=r8(24.13, "black ring"), hgt=r8(23.31, "black ring"), protrude=cad(5.79, "front of the ring", 0.3)),
    dims=dict(
        opening_w=r8(19.5),
        opening_h=r8(19.2),
        inner_dia=t57(15.5, "inner face; drawn 14.3", 0.6),
        jack_hole=t57(6.6, "middle hole", 0.4),
        pin_hole_dia=t57(3.0, "three holes that run into the middle one", 0.4),
        pin_from_middle=t57(4.3, "left, right and below", 0.3),
        tab_w=r8(10.0, "metal PUSH tab"),
        tab_h=r8(6.7, "metal PUSH tab"),
        tab_above_middle=r8(12.78, "middle of the tab over the middle of the socket"),
        tab_from=r8(6.29, "above the wall"),
        tab_to=r8(9.99, "above the wall"),
    ),
    look=dict(type="socket", style="xlr_combo"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                xy=[[R2(12.065 * math.sin(math.radians(a))), R2(-11.655 * math.cos(math.radians(a)))] for a in range(0, 360, 10)],
                holes=[[[R2(9.75 * math.sin(math.radians(a))), R2(-9.6 * math.cos(math.radians(a)))] for a in range(0, 360, 10)]],
                h=5.79,
                round=0.5,
            ),
            dict(cyl=[19.6, 0.5], colour="#060606"),
            dict(cyl=[15.5, 3.4], at=[0, 0, 0.5], bevel=0.3, colour="#1a1a1c"),
            dict(cyl=[6.6, 0.06], at=[0, 0, 3.88], colour="#020202"),
        ]
        + [dict(cyl=[3.0, 0.06], at=[a, b, 3.88], colour="#020202") for a, b in ((-4.3, 0), (4.3, 0), (0, 4.3))]
        + [
            dict(box=[4.8, 4.0, 1.2], at=[0, -10.6, 5.7], colour="#a9aaa6", metal=True),
            dict(box=[10.0, 6.7, 1.3], r=2.4, at=[0, -12.78, 8.69], bevel=0.3, colour="#a9aaa6", metal=True),
        ],
    ),
    material="black plastic with a steel lever",
    colour="#141416",
    finish="satin black, bright steel tab with the word PUSH",
    detail=[
        "The steel tab over the ring opens the lock of the XLR plug; it carries the word PUSH and the mark of the socket maker (leave the mark out).",
        "Three XLR holes run into the 1/4 in hole in the middle: a clover shape.",
    ],
    refs=[("REAR", "socket and tab"), ("M8", "place and sizes"), ("D13", "on a show unit")],
    build=["Ring, sunk black face with the clover hole.", "Steel tab on a neck above it."],
    standard="XLR / 1/4 in combination socket",
)
for id, nm, dia, hh, cr in (
    ("wall_screw", "Pan head screw in the rear wall", 5.15, 2.17, 2.9),
    ("wall_screw_small", "Small pan head screw of the sockets", 4.5, 1.9, 2.6),
):
    r = dia / 2
    P.part(
        id,
        nm,
        "screw",
        dict(dia=t57(dia, "head; drawn %s" % (5.72 if dia > 5 else 5.6), 0.3), h=est(R2(7.94 + hh), "head and thread", 1.0)),
        dims=dict(
            head_h=r8(hh, "drawn 2.17 for all", 0.4),
            cross_w=t57(cr, "cross", 0.3),
            thread_len=est(7.94, "5/16 in, usual for these mixers", 2),
        ),
        look=dict(type="screw"),
        profile=dict(
            kind="solids",
            c="photo",
            src="REAR",
            tol=0.3,
            base="tip of the thread, 7.94 inside the wall",
            solids=[
                dict(
                    rz=[
                        [0, 0],
                        [1.0, 0.6],
                        [1.45, 1.6],
                        [1.45, 7.94],
                        [R2(r), 7.94],
                        [R2(r), R2(7.94 + 0.45 * hh)],
                        [R2(0.84 * r), R2(7.94 + 0.82 * hh)],
                        [R2(0.5 * r), R2(7.94 + 0.97 * hh)],
                        [0, R2(7.94 + hh)],
                    ]
                )
            ]
            + CROSS(cr, 0.75, R2(7.94 + hh), 1.2),
        ),
        material="steel, black zinc",
        colour="#19191b",
        finish="satin black, cross recess",
        refs=[("REAR", "all fourteen"), ("M8", "places and head height")],
        build=["Turn the head, cut the cross."],
        unknown=["screw type and length"],
    )
P.part(
    "slide_switch",
    "Small slide switch in the rear wall",
    "switch",
    dict(
        w=r8(5.6, "opening in the wall"),
        hgt=r8(3.1, "opening in the wall"),
        protrude=photo(0.3, "D11", "the slider ends about level with the wall", 0.5),
    ),
    dims=dict(
        slider_w=r8(2.2),
        slider_h=r8(2.3),
        travel=est(2.4, "opening minus slider, less a small gap", 0.5),
        rib=photo(0.5, "D11", "dark rib in the free half of the opening", 0.3),
    ),
    look=dict(type="switch", style="slide switch, white slider"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.3,
        base="face of the rear wall; the slider stands at the left as you look at the wall",
        solids=[
            dict(box=[5.6, 3.1, 0.04], colour="#040404"),
            dict(box=[2.2, 2.3, 0.3], at=[-1.3, 0, 0], bevel=0.08, colour="#dcdcd8"),
            dict(box=[0.45, 1.5, 0.1], at=[1.3, 0, 0], colour="#1a1a1b"),
        ],
    ),
    material="white plastic slider in a black switch",
    colour="#dcdcd8",
    finish="satin white",
    detail=[
        "The opening is level with the wall and dark inside; the slider fills a little less than half of it.",
        "Left as you look at the wall is PH or LINE, right is CD or S/PDIF.",
    ],
    motion=dict(kind="slide", axis="left and right", travel_mm=est(2.4, "opening minus slider", 0.5)),
    refs=[("D11", "close up"), ("D10", "from above"), ("REAR", "all three, straight on"), ("M8", "places and sizes")],
    build=["Dark opening, white block in its left or right half."],
    unknown=["part number"],
)
r = lambda v, w="middle", t=0.15: r8(v, w, t)
A = "middle, above the desk"
RP = dict(face="rear", face_y=Y0, manual_ref="p.8")
P.put(
    "power_inlet",
    "power.inlet",
    (r(245.11), r(32.64, A)),
    "power",
    "Power inlet and switch",
    sublabel="100-240V~50/60 Hz 20 WATTS",
    **RP,
)
for l, x, lx in (("b", 194.82, 204.98), ("a", 170.18, 160.02)):
    P.put("usb_b", f"usb.{l}", (r(x), r(55.22, A)), "usb", f"USB {l.upper()}", label=l.upper(), sublabel="USB", **RP)
    P.put("usb_led", f"usb.{l}_light", (r(lx), r(52.12, A)), "usb", f"USB {l.upper()} light", **RP)
for id, x, nm, lab in (("main.out_r", 194.31, "Main out, right", "R"), ("main.out_l", 170.69, "Main out, left", "L")):
    P.put("xlr_male", id, (r(x), r(26.77, A)), "main out", nm, label=lab, **RP)
for id, z, nm, lab in (("booth.out_l", 39.83, "Booth out, left", "L"), ("booth.out_r", 20.78, "Booth out, right", "R")):
    P.put("jack_quarter", id, (r(216.53), r(z, A)), "booth out", nm, label=lab, **RP)
    P.place("jack_nut", id + ".nut", r(216.53), Y0, r(z), face="rear")
for x, up, sec, a, nm in (
    (47.64, 70.02, "effects loop", "loop.send", "Effects loop send"),
    (33.64, 70.02, "effects loop", "loop.return", "Effects loop return"),
    (66.68, 34.79, "deck 1 in", "input.deck1_phcd", "Deck 1 phono or CD in"),
    (80.65, 34.79, "deck 1 in", "input.deck1_aux", "Deck 1 aux in"),
    (99.7, 34.79, "deck 2 in", "input.deck2_phcd", "Deck 2 phono or CD in"),
    (113.67, 34.79, "deck 2 in", "input.deck2_aux", "Deck 2 aux in"),
    (132.72, 34.79, "session", "session.in", "Session in"),
    (146.69, 34.79, "session", "session.out", "Session out"),
):
    for s, z, p in (("l", up, "rca_white"), ("r", R2(up - 14.0), "rca_red")):
        P.put(p, f"{a}_{s}", (r(x), r(z, A)), sec, f'{nm}, {"left" if s == "l" else "right"}', label=s.upper(), **RP)
for id, x, nm, lab in (
    ("session.spdif_in", 132.72, "Session S/PDIF in", "IN"),
    ("session.spdif_out", 146.69, "Session S/PDIF out", "OUT"),
):
    P.put("rca_orange", id, (r(x), r(54.13, A)), "session", nm, label=lab, sublabel="S/PDIF", **RP)
for i, x in ((1, 81.92), (2, 106.05)):
    P.put("ground_post", f"ground.{i}", (r(x), r(59.06, A)), "phono grounds", f"Phono ground {i}", **RP)
for id, x, sec, nm, lab, pos in (
    ("input.deck1_switch", 66.72, "deck 1 in", "Deck 1 input: phono or CD", "PH - CD 1", ["PH", "CD"]),
    ("input.deck2_switch", 99.74, "deck 2 in", "Deck 2 input: phono or CD", "PH - CD 2", ["PH", "CD"]),
    ("session.in_switch", 132.76, "session", "Session input: line or S/PDIF", "LINE - S/PDIF", ["LINE", "S/PDIF"]),
):
    P.put(
        "slide_switch", id, (r(x), r(74.09, A)), sec, nm, label=lab, positions=pos, rot_deg=0 if pos[0] == "LINE" else 180, **RP
    )
for id, x, z, sec, nm, lab, sub in (
    ("mic.level_switch", 21.59, 19.28, "mic", "Mic input: MIC or LINE", "LINE", "MIC"),
    ("loop.level_switch", 59.69, 54.53, "effects loop", "Effects loop level: +4 or -10", "+4", "-10"),
):
    P.put("push_button", id, (r(x), r(z, A)), sec, nm, label=lab, sublabel=sub, **RP)
P.put("mic_combo", "mic.input", (r(40.64), r(29.29, A)), "mic", "Mic input, XLR or 1/4 in", label="MIC", **RP)
for i, (p, x, z, w) in enumerate(
    (
        ("wall_screw", 182.5, 55.88, "USB board"),
        ("wall_screw", 117.47, 55.88, "wall"),
        ("wall_screw", 71.12, 55.88, "wall"),
        ("wall_screw_small", 139.68, 61.14, "S/PDIF sockets"),
        ("wall_screw_small", 73.66, 27.79, "deck 1 sockets"),
        ("wall_screw_small", 106.68, 27.79, "deck 2 sockets"),
        ("wall_screw_small", 139.7, 27.79, "session sockets"),
        ("wall_screw_small", 40.64, 63.02, "loop sockets"),
        ("wall_screw_small", 204.21, 36.7, "main right"),
        ("wall_screw_small", 184.4, 16.89, "main right"),
        ("wall_screw_small", 180.6, 36.7, "main left"),
        ("wall_screw_small", 160.78, 16.89, "main left"),
        ("wall_screw_small", 50.62, 40.78, "mic socket"),
        ("wall_screw_small", 30.66, 17.77, "mic socket"),
    ),
    1,
):
    P.place(p, f"rear_screw_{i}", r(x, w), Y0 + 7.94, r(z, w), face="rear", rot=(23 * i) % 90, note=w)

# ---- front wall: sockets ---------------------------------------------------------------------------------------------------
P.part(
    "phones_quarter",
    "Headphones socket 1/4 in in the front wall",
    "socket",
    dict(dia=cad(9.5, "thread", 0.3), protrude=cad(4.83, "front ring")),
    dims=dict(hole_dia=cad(6.4), neck_dia=cad(8.76, "narrower end", 0.3), depth_inside=est(30, "usual for a 1/4 in jack", 4)),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M20",
        tol=0.3,
        base="face of the front plate",
        solids=[
            dict(
                rz=[
                    [3.22, -1.2],
                    [4.75, -1.2],
                    [4.75, 3.6],
                    [4.38, 4.0],
                    [4.38, 4.5],
                    [4.1, 4.83],
                    [3.5, 4.83],
                    [3.22, 4.5],
                    [3.22, -1.2],
                ],
                colour="#c4c6c8",
                metal=True,
            ),
            dict(cyl=[6.44, 0.5], at=[0, 0, -1.0], colour="#030303"),
        ],
    ),
    material="nickel-plated brass",
    colour="#c4c6c8",
    finish="polished nickel",
    refs=[
        ("FRONT", "straight on"),
        ("D16", "from the left"),
        ("M20", "from the front and the side"),
        ("P19705", "JACK 1/4in PHONE, stereo, with thread"),
    ],
    build=["Turn the thread tube, black inside."],
    unknown=["which of the two jack numbers sits here"],
)
P.part(
    "phones_mini",
    "Headphones socket 3.5 mm",
    "socket",
    dict(dia=cad(6.0, "metal barrel"), protrude=cad(3.29, "end of the barrel")),
    dims=dict(wall_hole=cad(6.72, "hole in the plate"), hole_dia=cad(3.5), mouth_dia=cad(4.5, "bevel at the mouth")),
    look=dict(type="socket", style="jack_3.5"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M20",
        tol=0.2,
        base="face of the front plate",
        solids=[
            dict(rz=[[1.75, -1.5], [3.0, -1.5], [3.0, 3.05], [2.8, 3.29], [2.25, 3.29], [1.75, 2.8], [1.75, -1.5]], metal=True),
            dict(cyl=[3.5, 0.3], at=[0, 0, -1.2], colour="#030303"),
        ],
    ),
    material="nickel-plated barrel",
    colour="#c4c6c8",
    finish="polished nickel",
    detail=["A bare metal barrel stands out 3.3 mm; a thin black gap shows round it; there is no nut."],
    refs=[
        ("FRONT", "straight on"),
        ("D16", "from the left"),
        ("M20", "four circles and the side view"),
        ("P16924", "JACK 3.5mm PHONE ST with shield"),
    ],
    build=["Metal barrel in a slightly wider hole, black inside."],
    maker_part="16924",
)
P.part(
    "front_screw",
    "Flat head screw over the 3.5 mm socket",
    "screw",
    dict(dia=cad(5.9, "head"), h=est(6.0, "length is not visible", 2)),
    dims=dict(cross_w=front(2.8, "cross", 0.4), head_h=est(1.7, "usual flat head of this size", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M20",
        tol=0.3,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.3, 0.4], [1.45, 0.8], [1.45, 4.3], [2.95, 5.8], [2.95, 6.0], [0, 6.0]])]
        + CROSS(2.8, 0.75, 6.0, 1.3),
    ),
    material="steel, black zinc",
    colour="#1b1b1d",
    finish="satin black, cross recess",
    detail=["The flat head lies level with the plate."],
    refs=[
        ("FRONT", "straight on"),
        ("D16", "from the left"),
        ("M20", "place and size"),
        ("P20259", "the flat head screw of the parts list"),
    ],
    build=["Turn the screw, cut the cross."],
    unknown=["screw type and length"],
)
P.put(
    "phones_quarter",
    "phones.jack_quarter",
    (cad(44.45), cad(30.86, A)),
    "phones",
    "Headphones 1/4 in, front",
    face="front",
    face_y=Y1,
    label="PHONES",
    manual_ref="p.11",
)
P.place("hex_nut", "phones.jack_quarter.nut", cad(44.45), Y1, cad(30.86), face="front", rot=0)
P.put(
    "phones_mini",
    "phones.jack_mini",
    (cad(50.45), cad(48.64, A)),
    "phones",
    "Headphones 3.5 mm",
    face="front",
    face_y=Y1,
    label="PHONES",
    manual_ref="p.11",
)
P.place("front_screw", "front_screw", cad(50.6), Y1 - 6.0, cad(65.15, "above the desk"), face="front", rot=20)

# ---- printing on the top ---------------------------------------------------------------------------------------------------
WHITE, GREY = "#d6d7d7", "#7c8180"
CAP = 0.736
RAWT = json.load(open(f"{RAW}/work/top21.json"))
pts = lambda q, tol=0.02: [[R2(a), R2(b)] for a, b in simplify([[p[0], p[1]] for p in q["pts"]], tol)]
bx = lambda q: [R2(q[k]) for k in ("x0", "y0", "x1", "y1")]
for w in RAWT["text"]:
    t, h, bold = w["text"], CAP * w["size_mm"], "Garamond" in w["font"] or "remrPro" in w["font"]
    if w["y"] > 356 or not 12 < w["x"] < 268:
        continue
    dim = (
        "Bd2" not in w["font"]
        and not bold
        or t in ("0 dB", "+10", "\u221e", "OFF", "+6", "225", "BASS", "TREBLE")
        and w["size_mm"] < 3
        or t == "\u221e"
        or t in ("LOW", "HIGH", "CUE", "MIX")
        and w["size_mm"] < 3
    )
    if t == "\u221e":
        h = 1.35
    kw = dict(what="model name; leave it out or use a neutral name") if t == "MP2014" else {}
    P.print(
        "printed_text",
        [R2(w["x"] - w["w"] / 2), R2(w["y"] - h / 2), R2(w["x"] + w["w"] / 2), R2(w["y"] + h / 2)],
        "M21",
        text=t,
        size_mm=R2(h),
        text_size=round(h / 0.716, 2),
        color=GREY if dim else WHITE,
        font="bold old-style serif (Garamond Bold)" if bold else "Trade Gothic Bold No. 2 or a like narrow grotesque",
        **kw,
    )
for i in ("F20", "F21", "F31", "F32", "F33"):
    q = F[i]
    P.print("printed_icon", bx(q), "M21", icon="usb trident", outline=pts(q), color=WHITE)
for x, side in ((21.7, "session"), (123.95, "channel I"), (155.55, "channel II")):
    for y, t in ((243.83, "HP"), (248.91, "L-H"), (253.99, "LP")):
        P.print(
            "printed_text",
            [R2(x - 2.35), R2(y - 1.27), R2(x + 2.35), R2(y + 1.27)],
            "M21",
            text=t,
            size_mm=2.54,
            text_size=3.55,
            color=WHITE,
            what=f"filter mode, {side}; drawn as outlines with a wider gap between the letters",
        )
for q in F.values():
    n = int(q["id"][1:])
    if q["kind"] == "circle" and 0.7 < q["w"] < 1.2 and q["fill"] == "#7c8180":
        P.print("printed_dots", bx(q), "M21", points=[[R2(q["x"]), R2(q["y"])]], dot_mm=R2(q["w"]), color=GREY)
    elif n < 212 and q["stroke"] == "#7c8180" and q["kind"] == "line":
        P.print(
            "printed_line",
            [R2(q["x0"] - 0.18), R2(q["y0"] - 0.18), R2(q["x1"] + 0.18), R2(q["y1"] + 0.18)],
            "M21",
            points=pts(q),
            line_mm=0.35,
            color=GREY,
        )
    elif n < 212 and q["stroke"] == "#7c8180" and q["kind"] == "open":
        P.print(
            "printed_path",
            bx(q),
            "M21",
            points=pts(q),
            line_mm=0.35,
            color=GREY,
            what="thin line with round corners that ties a group together",
        )
P.brand(bx(F["F36"]), "M21", "maker logo zone")

# ---- printing on the rear and the front ------------------------------------------------------------------------------------
RD = json.load(open(f"{RAW}/work/rear.json"))
RF = {q["id"]: q for q in RD["features"]}
RW = "#dfe3e3"
for w in RD["text"]:
    t, h = w["text"], CAP * w["size_mm"]
    if t in ("8", "MP2014 MANUAL") or w["x"] < 12:
        continue
    if t.startswith("100-240V"):
        t = "100-240V~50/60 Hz 20 WATTS"
    kw = dict(what="model name; leave it out or use a neutral name") if t == "MP2014" else {}
    P.print(
        "printed_text",
        [R2(w["x"] - w["w"] / 2), R2(w["y"] - h / 2), R2(w["x"] + w["w"] / 2), R2(w["y"] + h / 2)],
        "M8",
        face="rear",
        text=t,
        size_mm=R2(h),
        text_size=round(h / 0.716, 2),
        color=RW,
        **kw,
    )
for n in range(34, 69):
    q = RF[f"F{n}"]
    b = bx(q)
    if n in (50, 51):
        P.print("printed_icon", b, "M8", face="rear", icon="usb trident", outline=pts(q), color=RW)
    elif n in (63, 68):
        P.print("printed_icon", b, "M8", face="rear", icon="arrow head pointing down", outline=pts(q), color=RW)
    elif 57 <= n <= 61:
        continue
    elif q["kind"] == "line":
        P.print(
            "printed_line",
            [R2(b[0] - 0.18), R2(b[1] - 0.18), R2(b[2] + 0.18), R2(b[3] + 0.18)],
            "M8",
            face="rear",
            points=pts(q),
            line_mm=0.35,
            color=RW,
        )
    else:
        P.print(
            "printed_path",
            b,
            "M8",
            face="rear",
            points=pts(q),
            line_mm=0.35,
            color=RW,
            what="switch sign: button out" if n in (35, 39) else "line with round corners that ties a word to its sockets",
        )
P.brand([228.85, 71.4, 261.37, 83.0], "M8", "maker logo zone", face="rear")
P.brand(
    [212.5, 58.9, 263.0, 68.5], "M8", "approval marks (CSA, CE, RCM, bin): only on the later printing; leave blank", face="rear"
)
P.brand([233.5, 9.2, 257.2, 11.8], "REAR", "maker name in small letters under the power inlet", face="rear")
P.print("printed_text", [35.6, 18.3, 52.2, 20.9], "FRONT", face="front", text="PHONES", size_mm=2.6, text_size=3.63, color=WHITE)
P.print(
    "printed_text",
    [114.4, 31.8, 164.9, 40.2],
    "FRONT",
    face="front",
    text="MP2014",
    size_mm=8.4,
    text_size=11.7,
    color=WHITE,
    font="bold old-style serif (Garamond Bold)",
    what="model name; leave it out or use a neutral name",
)
P.brand([114.4, 45.5, 165.0, 63.5], "FRONT", "maker logo zone", face="front")

# ---- proof -----------------------------------------------------------------------------------------------------------------
P.check("drawn depth of the top panel against the published depth", T["F0"].h, 355.6, "SPEC", 0.5)
P.check("desk to the cap of the big knobs in the CAD drawing against the published height", 109.66, 109.5, "SPEC", 0.5)
P.check("case with panel, without feet, in the CAD drawing against its label 3.21 in", 81.53, 81.5, "SPEC", 0.5)
P.check("front jack to the ground post in the CAD side view against the published depth with sockets", 376.86, 376.9, "SPEC", 0.5)
P.check("panel in the colour drawing against the width without wood ends (10 in)", 254.0 - 2 * 0.25, T["F0"].w, "M21", 0.3)
X = f"{RAW}/work/"
if os.path.exists(X + "flat.json"):
    P.flat_file("TOP", "work/flat.json", note="shot from close by: tall knobs lean outward, the printing is the measure")
for k in ("RIGHTW", "LEFTW", "BACKR", "RECL", "ANGLE", "RIGHT", "FRONT", "REAR"):
    if os.path.exists(X + f"cam-{k}.json"):
        P.camera_file(k, f"work/cam-{k}.json")


def spare(parts, n, shows):
    P.spare(parts, n, SHOP[n]["picture"], SHOP[n]["page"], shows)


spare("knob_big", "14780", "the knob")
spare("knob_medium", "14779", "the knob")
spare(["knob_small", "knob_source"], "14778", "the knob")
spare(["knob_big", "knob_medium", "knob_small"], "21996", "the pot under the knobs")
spare("key_white", "22113", "push switch with a yellow light")
spare("key_white", "22112", "push switch with a green light")
spare("ground_post", "19208", "thumb nut, hub and screw")
spare(["rca_white", "rca_red", "rca_orange"], "12058", "RCA socket block")
spare("foot", "17540", "the foot")
spare("panel_screw", "20259", "the flat head screw")
spare("panel_screw", "4734", "the small black screw")
spare("push_button", "2122", "push switch, 2 poles, right angle")
for p, n, s in (("power_inlet", "19071", "inlet with rocker switch"), ("usb_b", "17448-R", "the socket with its orange insert")):
    if SHOP[n].get("picture"):
        spare(p, n, s)
P.spare(
    "wood_end",
    "22585",
    SHOP["22585"]["picture"],
    SHOP["22585"]["page"],
    "the left wood end of the bigger sister mixer: same wood look, other length",
    of="MP2015",
)
P.gaps = GAPS = [
    "bottom: no picture of the underside was found anywhere. Its screws, openings and labels are not known; the four feet come from the front and the side drawing.",
    "inside: no picture of the open unit was found; the parts shop shows the pot, the push switches, two ribbon cables and the RCA block on their own.",
    "year: our list says 2015; the white paper and the data sheet are dated January 2016 and the unit was shown at NAMM in January 2016.",
    "left and right: no straight-on picture of either wood end was found; outline, slots and holes come from the CAD drawing, checked on angled photos.",
    "Kind of wood: no page names it. Colour differs from photo to photo (reddish on the maker photos, browner on the show unit).",
    "Effects keys: the manual says they light blue; no picture shows them lit. USB lights: colour not seen lit.",
    "Meter: +2 and +3 yellow and +1 and lower green are seen lit; red for overload is in the manual; +5 to +10 were not seen lit.",
    "Teeth of the knobs: 58, 48 and 34 on the maker drawing; the photos allow 54 to 58, 42 to 48 and 32 to 37.",
    "Heights of the knobs: the CAD drawing (and the published 109.5) is used; on three solved photos the medium and small knobs stand 0.5 to 0.9 mm higher; the reason is not known.",
    "Wood ends: 12.7 mm thick in the drawing (11 in over all); the maker photos show 11.6 to 11.9 mm of wood, the show unit about 12.7.",
    "Rear sockets: places come from this unit's own drawing; details below 1 mm were read on the sharper rear photo of the TTM57mkII, which has the same parts.",
    "BOOTH stands above the upper socket on the later printing (this packet) and between the two sockets on the show unit.",
]
P.brief = dict(
    summary="A deep, narrow black two-channel rotary mixer between two reddish brown wood ends: six big, fifteen medium and six small knurled knobs with bright aluminium caps, eleven white square keys, five toggles and four columns of oblong lights.",
    start_from="RANE TTM57mkII (same tray, front plate, feet and rear sockets); knobs, keys, toggles and wood ends are shared with the RANE MP2015.",
    new_shapes=[
        "Knurled knob with a turned aluminium cap in three sizes.",
        "Wood end with five upright slots.",
        "Milky square key.",
        "Small slide switch.",
    ],
)
P.play = [
    "SOURCE I and II: choose USB A, PH/CD, AUX or USB B for each channel.",
    "GAIN, HIGH, MID, LOW: trim and full-cut tone of a channel.",
    "FILTER with its key and its toggle: sweep filter, off or on, high-pass, both or low-pass.",
    "MIX I and II: channel levels, the main performance controls.",
    "LOW, MID, HIGH at the top with ISO: isolator over the main mix; CROSSOVER moves its two split points.",
    "SESSION IN, SESSION OUT: a third stereo source and a second output.",
    "MIC: duck, on or off, gain, tone.",
    "CUE keys, PAN, LEVEL, SPLIT: headphones.",
    "FX keys: send a source to the effects loop.",
    "MAIN and BOOTH: output levels.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
