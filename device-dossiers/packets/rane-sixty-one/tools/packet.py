"""RANE SIXTY-ONE, 2 channel battle mixer (2012). The packet describes the later edition (2014, "Serato DJ"): DECK 1 and DECK 2, blue FILTER knobs.
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private folder raw/rane-sixty-one)
Places on the top come from the maker's vector drawing (manual p.10), checked on the maker's 2,400 px photo at 438 spots: 0.05 mm mean.
Heights and the rear wall come from the maker's 4,048 px rear photo through its solved camera (0.10 mm rms)."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "rane-sixty-one"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- sources ---------------------------------------------------------------------------------------------------------------
MAN, DAT = "manual/sixtyone_manual_dj.pdf", "manual/sixtyone_data.pdf"
for k, f, n, t, tol in (
    ("M10", MAN, 10, "Manual p.10: top view, vector drawing", 0.15),
    ("M19", MAN, 19, "Manual p.19: top view as line drawing", 0.2),
    ("M7", MAN, 7, "Manual p.7: rear view, vector drawing", 0.5),
    ("M15", MAN, 15, "Manual p.15: front view, vector drawing", 0.3),
    ("M25", MAN, 25, "Manual p.25: side view with dimensions", 0.2),
    ("D2", DAT, 2, "Data sheet p.2: top view, vector drawing", 0.15),
):
    P.source(k, f, page=n, title=t, tag="drw", tol=tol)
P.source("SPEC", MAN, page=25, title="Manual p.25: dimensions, weight and power")
P.source("SPEC4", DAT, page=4, title="Data sheet p.4: specifications")
P.source("M13", MAN, page=13, title="Manual p.13: what the deck controls do")
P.source("M14", MAN, page=14, title="Manual p.14: joysticks, meters, faders")
P.source("M11", MAN, page=11, title="Manual p.11: what the sockets are")
P.source("TOP", "maker_top_datasheet_2400x3192.jpg", title="Data sheet p.1: maker photo from straight above, 9.4 px per mm")
P.source("REAR", "maker_rear_datasheet_4048x1560.jpg", title="Data sheet p.1: maker photo of the rear, 15.7 px per mm")
P.source("SANGLE", "sera_rane-61-top-down-angle-xl.jpg", title="Serato: maker photo at an angle, left end (2012 edition)")
P.source("SFLAT", "sera_rane-61-top-down-flat-xl.jpg", title="Serato: maker photo from straight above (2012 edition)")
P.source("SREAR", "sera_rane-61-reverse-xl.jpg", title="Serato: maker photo of the rear with the feet (2012 edition)")
P.source("SHERO", "sera_rane-61-hero-shot-xl.jpg", title="Serato: maker photo from above on black, keys lit (2012 edition)")
SHOP = json.load(open(f"{RAW}/work/spares61.json"))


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


for (
    n
) in "21959 20223 20225 21969 21658 20226 20239 17540 20259 11952 20160 20161 20162 19563 19637 8957 15527 21006 21699 20194 20930 20641-A 22034-R 19595 19939 19910 18572-R 19208 12058 19071 19705 16924 17997 681 20191 20673".split():
    SP(n)
T, RR, FF, SS = (
    P.drawing("work/top10.json", "M10"),
    P.drawing("work/rear7.json", "M7"),
    P.drawing("work/front15.json", "M15"),
    P.drawing("work/side25.json", "M25"),
)
d10 = lambda v, what="", tol=0.15: drw(v, "M10", what, tol)
s25 = lambda v, what="", tol=0.2: drw(v, "M25", what, tol)
f15 = lambda v, what="", tol=0.3: drw(v, "M15", what, tol)
top = lambda v, what="", tol=0.2: photo(v, "TOP", what, tol)
rear = lambda v, what="", tol=0.2: photo(v, "REAR", what, tol)
R2 = lambda v: round(float(v), 3) + 0.0

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(254.0, "SPEC", "10 in"), T["F0"].h
FOOT, H = s25(6.35, "foot, 1/4 in"), s25(88.90, "label 3.25 in from the case bottom to the top face, plus the 6.35 mm foot", 0.25)
CW, CD, CH = (
    s25(228.6, "case is 1/2 in narrower than the panel on each side; the rear photo gives 229.4", 0.5),
    s25(325.12, "labels .25 in: the panel stands 1/4 in over the case at the front and the rear"),
    s25(80.01, "case bottom to the underside of the base panel", 0.3),
)
X0, X1, Y0, Y1 = 12.7, 241.3, 6.35, 331.47
P.identity = dict(
    brand="RANE",
    model="SIXTY-ONE",
    maker="Rane Corporation (now part of inMusic)",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=pub(2012, "M10", 'first edition; the manual used here is the later "Serato DJ" one'),
    status="discontinued",
    naming='Show as "in the style of a 2-channel battle mixer"; never as the maker\'s product.',
    colours=["black"],
    editions=[
        '2012 "Scratch Live": PGM 1 / PGM 2 labels, "3" with a USB sign instead of AUX, FILTER knobs with a light grey core, round open side slots without the wide relief, other partner logos. All four Serato pictures show it.',
        '2014 "Serato DJ": DECK 1 / DECK 2, AUX, FILTER knobs with a blue core, wide reliefs in the decor plates round the side slots. Manual, data sheet and both maker photos show it: this packet.',
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=d10(0.5, "F0"),
    wall_y=dict(rear=Y0, front=Y1),
    published=dict(
        width_mm=pub(254.0, "SPEC", "10 in"),
        depth_mm=pub(337.82, "SPEC", "13.3 in"),
        height_mm=pub(101.6, "SPEC", "4 in, desk to the knobs, rounded by the maker"),
        weight_kg=pub(3.7, "SPEC", "8 lb"),
    ),
    measured=dict(
        case_width_mm=CW,
        case_depth_mm=CD,
        case_bottom_above_desk_mm=FOOT,
        case_top_above_desk_mm=s25(86.36, "underside of the base panel", 0.3),
        overall_height_mm=s25(105.94, "desk to the knob pointers; the drawing says 4.2 in", 0.3),
        overhang=dict(
            left=s25(12.7, "end of the case to the edge of the panel", 0.3),
            right=s25(12.7, "end of the case to the edge of the panel", 0.3),
            rear=s25(6.35, "label .25 in"),
            front=s25(6.35, "label .25 in"),
            note="the top panel stands over the steel case on all four sides; under the overhang one looks at the bare underside of the base panel",
        ),
        panel_stack=dict(
            base=pub(1.22, "P21959", "sheet 0.048 in, z 86.36 to 87.58"),
            decor=pub(0.91, "P20223", "sheet 0.036 in, z 87.58 to 88.49"),
            film=s25(0.41, "rest of the 2.54 mm drawn; the rear photo shows 2.33 to 2.45 in all", 0.12),
        ),
    ),
    feet=dict(
        count=4,
        dia_mm=12.7,
        centres_mm=[[31.75, 42.03], [222.25, 42.03], [31.75, 299.79], [222.25, 299.79]],
        note="x from the rear photo of the first edition (+- 1), y from the side drawing",
    ),
    engine=dict(
        body_color="#1d1e20",
        face_color="#1d1e20",
        top_color="#464645",
        legend_color="#d9dfdc",
        legend_dim_color="#9fa1a4",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
    seams=[dict(y0=178.31, y1=179.32, what="real gap between the upper and the lower decor plate, 1.3 mm deep, dark")],
)
P.materials = [
    dict(
        part="decor plates and films",
        material="0.036 in steel, painted, with a printed film",
        finish="matt dark grey, very fine grain, no shine; printing white and light grey",
        color="#464645",
        src="TOP",
    ),
    dict(
        part="sunk-looking fields",
        material="print",
        finish="flat darker print, same texture, no real step",
        color="#2c2d2e",
        src="TOP",
    ),
    dict(
        part="chassis, rear wall, base panel",
        material="0.048 in electro-galvanised steel, painted",
        finish="fine black texture paint",
        color="#1d1e20",
        src="REAR",
    ),
    dict(
        part="front plate",
        material="0.036 in electro-galvanised steel, painted",
        finish="fine black texture paint",
        color="#1d1e20",
        src="P20239",
    ),
]
P.specs = dict(
    power="100 to 240 V AC, 50/60 Hz, 15 W, inlet with switch",
    audio="32 bit floating point, 48 kHz",
    weight_kg=3.7,
    usb="USB 2.0, 12 in / 8 out",
    software="Serato DJ",
    faders="three magnetic no-contact faders",
)
P.io = [
    dict(panel="rear", what="MAIN OUT, 1/4 in TRS", count=2),
    dict(panel="rear", what="SESSION OUT and IN, RCA", count=4),
    dict(panel="rear", what="FLEXFX LOOP return and send, 1/4 in", count=4),
    dict(panel="rear", what="analog inputs 1 to 4, RCA", count=8),
    dict(panel="rear", what="phono ground posts", count=2),
    dict(panel="rear", what="PH / CD switches", count=4),
    dict(panel="rear", what="MIC / LINE switch", count=1),
    dict(panel="rear", what="MIC INPUT, XLR and 1/4 in combination socket", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="power inlet with switch", count=1),
    dict(panel="front", what="HEADPHONES 1/4 in", count=1),
    dict(panel="front", what="HEADPHONES 3.5 mm", count=1),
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


def slotted(x0, y0, x1, y1, r, slots):
    """a plate outline with round-ended slots open to both ends: slots = [(y0, y1, end of the left one, end of the right one)]"""
    right, left = [], []
    for a, b, xl, xr in slots:
        q = (b - a) / 2
        right += (
            [[x1, a]]
            + [
                [R2(xr + q - q * math.sin(math.radians(t))), R2((a + b) / 2 - q * math.cos(math.radians(t)))]
                for t in range(0, 181, 15)
            ]
            + [[x1, b]]
        )
    for a, b, xl, xr in slots[::-1]:
        q = (b - a) / 2
        left += (
            [[x0, b]]
            + [
                [R2(xl - q + q * math.sin(math.radians(t))), R2((a + b) / 2 + q * math.cos(math.radians(t)))]
                for t in range(0, 181, 15)
            ]
            + [[x0, a]]
        )
    return (
        arc(x1 - r, y0 + r, r, -90, 0, 4)
        + right
        + arc(x1 - r, y1 - r, r, 0, 90, 4)
        + arc(x0 + r, y1 - r, r, 90, 180, 4)
        + left
        + arc(x0 + r, y0 + r, r, 180, 270, 4)
    )


rel = lambda pts, cx, cy: [[R2(x - cx), R2(y - cy)] for x, y in pts]
KEYS = "F53 F54 F55 F56 F257 F258 F259 F260 F261 F262 F263 F264 F265 F266 F332".split()
LEDS = [f"F{i}" for i in range(268, 308)]
SMALL, FADERS, SCREWS = "F47 F48 F49 F339".split(), "F50 F51 F52".split(), "F43 F44 F45 F46 F267 F308 F309 F310".split()
KNOBS = [q.id if hasattr(q, "id") else q for q in []]
ROUND = [
    (k, k.x, k.y, k.w) for k in (T[f"F{i}"] for i in range(311, 339) if f"F{i}" in T.F) if abs(k.w - k.h) < 0.1 and 9 < k.w < 11
]


def holes(y0, y1, screw=6.35):
    q = [rrect(T[i].x0, T[i].y0, T[i].x1, T[i].y1, 1.48) for i in KEYS if y0 < T[i].y < y1] + [
        rrect(T[i].x0, T[i].y0, T[i].x1, T[i].y1, 1.86) for i in SMALL + FADERS if y0 < T[i].y < y1
    ]
    return (
        q
        + [circle(T[i].x, T[i].y, 4.29, 20) for i in LEDS if y0 < T[i].y < y1]
        + [circle(T[i].x, T[i].y, screw) for i in SCREWS if y0 < T[i].y < y1]
        + [circle(x, y, w) for _, x, y, w in ROUND if y0 < y < y1]
    )


OPEN = [(35.26, 41.61, 7.34, 246.66), (290.53, 296.88, 7.34, 246.66)]
RELIEF = [(31.45, 45.42, 11.20, 242.90), (286.72, 300.69, 11.20, 242.90)]
CX, CY = 127.0, 168.91

# ---- case and panels -------------------------------------------------------------------------------------------------------
SH, RC = pub(1.22, "P20226", "0.048 in in the part name"), rear(1.9, "outside of the fold seen from behind", 0.4)
hw, zt = 114.3, 80.01
U = (
    arc(-hw + 1.9, 1.9, 1.9, 180, 270, 6)
    + arc(hw - 1.9, 1.9, 1.9, 270, 360, 6)
    + [[hw, zt], [hw - 1.22, zt]]
    + arc(hw - 1.9, 1.9, 0.68, 360, 270, 4)
    + arc(-hw + 1.9, 1.9, 0.68, 270, 180, 4)
    + [[-hw + 1.22, zt], [-hw, zt]]
)
VENT = [[R2(a), R2(b)] for a, b in rrect(-12.7, -0.76, 12.7, 0.76, 0.755, 6)]
P.part(
    "chassis",
    "Chassis: folded steel tray, bottom, both ends and rear wall",
    "chassis",
    dict(w=CW, d=CD, h=CH),
    dims=dict(
        sheet=SH,
        long_corner_r=RC,
        rear_joint_w=rear(0.55, "dark joint between the rear wall and each end wall", 0.15),
        rear_joint_from_side=rear(1.6, "middle of the joint, 1.3 to 1.9", 0.3),
        rear_joint_starts_above_bottom=rear(4.0, "bend relief, below it the fold is closed", 0.8),
        vent_w=s25(25.4, "right end only"),
        vent_h=s25(1.52),
        vent_count=s25(6),
        vent_pitch=s25(5.08),
        vent_first_z=s25(41.40, "middle of the lowest vent above the case bottom"),
        vent_y=s25(240.5, "middle of all six, from the rear edge of the panel"),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M25",
        tol=0.3,
        base="case bottom, 6.35 above the desk; x and y from the middle of the panel",
        solids=[dict(pts=U, d=325.12)]
        + [dict(pts=VENT, d=6, turn=90, at=[113.7, 71.59, R2(41.40 + 5.08 * i)], cut=True) for i in range(6)]
        + [dict(box=[224.8, 1.22, 80.01], at=[0, -161.95, 0])],
    ),
    material="steel 1.22 mm, electro-galvanised, painted",
    colour="#1d1e20",
    finish="fine black texture paint, dull",
    detail=[
        "One sheet folded to a tray: the two long lower edges are round folds, the rear wall is folded up between the end walls and leaves a thin dark joint at both rear corners.",
        "Six long vents with round ends, one over the other, in the right end only (the side drawing); the left end is plain on the Serato photo.",
        "The panel stands 12.7 mm over it left and right and 6.35 mm at the front and the rear.",
    ],
    refs=[
        ("M25", "right end with the vents, height, foot and overhang labels"),
        ("REAR", "rear wall, joints and round lower folds"),
        ("SANGLE", "left end without vents"),
        ("SREAR", "rear with feet"),
        ("P20226", "sheet 0.048 in in the part name"),
    ],
    build=[
        "Pull the U outline (bottom and two ends, sheet 1.22, fold radius 1.9 outside) along the depth of 325.12.",
        "Cut the six vents through the right end only.",
        "Set the rear wall between the end walls, 0.55 mm joint left and right.",
        "Set the front plate between the front edges.",
        "Openings behind the sockets are hidden by the sockets.",
    ],
    unknown=[
        "openings and screws in the bottom",
        "inside flanges that carry the top panel",
        "labels on the bottom (sizes in the gaps)",
    ],
)
P.place("chassis", "chassis", CX, CY, FOOT, note="x and y are the middle of the panel; z is the case bottom")
FH = [circle(78.10, 16.74, 10.2), circle(57.28, 22.74, 6.73, 24), circle(65.91, 22.91, 3.0, 16)]
P.part(
    "front_plate",
    "Front plate",
    "plate",
    dict(
        w=f15(225.65, "outline of the plate"),
        hgt=f15(77.97, "outline of the plate"),
        protrude=pub(0.91, "P20239", "0.036 in in the part name"),
    ),
    dims=dict(
        middle_above_desk=f15(46.74, "40.39 above the case bottom"),
        gap_to_case_edge=f15(0.25, "to the 1.22 mm edge of the end walls", 0.15),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M15",
        tol=0.3,
        base="back of the plate; x right and y down as you look at the front",
        xy=rrect(-112.825, -38.985, 112.825, 38.985, 0.5, 2),
        holes=FH,
    ),
    material="steel 0.91 mm, electro-galvanised, painted",
    colour="#1d1e20",
    finish="fine black texture paint; white printing",
    refs=[
        ("M15", "outline and the three holes"),
        ("P20239", "sheet 0.036 in in the part name"),
        ("SPEC", "front of the unit in the side view"),
    ],
    build=[
        "Flat plate between the front edges of the tray, its face level with them.",
        "Two holes for the headphone sockets and one for their screw.",
    ],
    unknown=["no photo of the front was found: colour and finish as the rear wall"],
)
P.place(
    "front_plate",
    "front_plate",
    CX,
    Y1 - 0.91,
    46.74,
    face="front",
    note="x, y, z = middle of its back; its face is level with the front edges of the case",
)
ALL = holes(0, 400, 5.92)
P.part(
    "panel_base",
    "Base panel (steel, carries the decor plates)",
    "plate",
    dict(w=W, d=D, h=pub(1.22, "P21959", "0.048 in in the part name")),
    dims=dict(
        corner_r=d10(0.5, "F0"),
        side_slot_w=d10(6.35, "open slot in both side edges"),
        side_slot_depth=d10(7.34, "from the edge to the round end"),
        side_slot_1_y=d10(38.43, "middle"),
        side_slot_2_y=d10(293.70, "middle"),
        visible_rim=d10(0.76, "seen round the decor plates"),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M10",
        tol=0.15,
        base="underside, 86.36 above the desk; x and y from the middle of the panel",
        xy=rel(slotted(0, 0, 254, 337.82, 0.5, OPEN), CX, CY),
        holes=[rel(q, CX, CY) for q in ALL],
    ),
    material="steel 1.22 mm, electro-galvanised, painted",
    colour="#1b1919",
    finish="fine black texture paint; seen as a 0.76 mm rim, in the gap between the decor plates and round the side slots",
    detail=[
        "Four mounting slots, open to the side, 6.35 wide with a round end.",
        "The decor plates stop 0.76 mm inside its edge on all sides.",
    ],
    refs=[
        ("M10", "outline, rim, side slots"),
        ("TOP", "rim and slots on the photo"),
        ("REAR", "the three layers of the panel seen from behind"),
        ("P21959", "sheet 0.048 in in the part name"),
    ],
    build=[
        "Rounded plate with four open side slots.",
        "Same openings as the decor plates, only the eight screw holes are 5.92 (the heads fill them, level with its top).",
    ],
    unknown=["its other holes lie hidden under the decor plates: taken the same"],
)
P.place("panel_base", "panel_base", CX, CY, s25(86.36, "underside", 0.3))
for id, n, nm, f, y0, y1, sl in (
    ("decor_upper", "20223", "Upper decor plate", "F57", 0.76, 178.31, RELIEF[0]),
    ("decor_lower", "20225", "Lower decor plate", "F1", 179.32, 337.06, RELIEF[1]),
):
    cy = (y0 + y1) / 2
    P.part(
        id,
        nm,
        "plate",
        dict(w=T[f].w, d=T[f].h, h=pub(0.91, "P" + n, "0.036 in in the part name")),
        dims=dict(
            corner_r=d10(0.76, f),
            relief_w=d10(13.97, "wide cut round the side slot"),
            relief_depth=d10(10.44, "from its own edge to the round end"),
            relief_y=d10(sum(sl[:2]) / 2, "middle, from the rear edge of the panel"),
        ),
        look=dict(type="plate"),
        profile=dict(
            kind="outline_xy",
            c="drw",
            src="M10",
            tol=0.15,
            base="underside, 87.58 above the desk; x and y from its own middle",
            xy=rel(slotted(0.76, y0, 253.23, y1, 0.76, [sl]), 126.995, cy),
            holes=[rel(q, 126.995, cy) for q in holes(y0, y1)],
        ),
        material="steel 0.91 mm, electro-galvanised, painted",
        colour="#464645",
        finish="matt dark grey under the printed film",
        refs=[
            ("M10", "outline and openings"),
            ("TOP", "plate, gap and wide side cuts"),
            ("P" + n, "sheet 0.036 in in the part name"),
            ("SPEC", "side view: the layers of the panel"),
        ],
        build=["Rounded plate with the two wide side cuts.", "Cut all openings: keys, slots, knobs, lights and screws."],
    )
    P.place(id, id, 126.995, cy, s25(87.58, "on the base panel", 0.3))
P.part(
    "overlay_cover",
    "Printed films on the decor plates (top cover, carries the printing)",
    "plate",
    dict(
        w=d10(252.47, "as the decor plates"),
        d=d10(336.30, "both films with the gap"),
        h=s25(0.41, "rest of the 2.54 mm drawn", 0.12),
    ),
    dims=dict(
        corner_r=d10(0.76, "F57, F1"),
        gap_y0=T["F57"].y1,
        gap_y1=T["F1"].y0,
        relief_w=d10(13.97, "wide cut round the side slots"),
        relief_depth=d10(10.44, "from its own edge"),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M10",
        tol=0.15,
        base="underside, 88.49 above the desk; x and y from the middle of the panel. Two films: xy is the upper one, also is the lower one",
        xy=rel(slotted(0.76, 0.76, 253.23, 178.31, 0.76, RELIEF[:1]), CX, CY),
        also=dict(xy=rel(slotted(0.76, 179.32, 253.23, 337.06, 0.76, RELIEF[1:]), CX, CY)),
    ),
    material="printed film (Lexan type, est)",
    colour="#464645",
    finish="matt, very fine grain; dark fields and white and grey printing on it",
    detail=[
        "These are two films, one on each decor plate (parts 21969 and 21658): the gap y 178.31 to 179.32 between them is open down to the base panel.",
        "The dark fields are print only, the surface runs on without a step.",
        "Openings follow the decor plates.",
    ],
    refs=[
        ("M10", "printing, fields and openings"),
        ("TOP", "colours and grain"),
        ("SHERO", "keys lit"),
        ("P21969", "upper film"),
        ("P21658", "lower film"),
    ],
    build=[
        "Two thin films with the outline of the decor plates.",
        "Print the dark fields first, then lines, dots and words.",
        "Cut every opening right through.",
    ],
    unknown=["film material"],
)
P.place(
    "overlay_cover", "overlay_cover", CX, CY, s25(88.49, "on the decor plates", 0.3), note="x and y are the middle of the panel"
)

# ---- feet and screws -------------------------------------------------------------------------------------------------------
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=s25(12.7, "side view"), h=FOOT),
    dims=dict(
        recess_dia=photo(7.0, "P17540", "spare part picture, scaled by the 12.7 mm outside", 0.7),
        hole_dia=photo(2.5, "P17540", "spare part picture", 0.7),
        recess_h=est(3.0, "depth is not readable on the picture", 1.2),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="M25",
        tol=0.3,
        base="the desk",
        rz=[[1.25, 3.0], [3.5, 3.0], [3.5, 0], [6.0, 0], [6.35, 0.35], [6.35, 6.35], [1.25, 6.35], [1.25, 3.0]],
    ),
    material="rubber",
    colour="#141414",
    finish="matt black",
    detail=["A ring with a round recess in the foot side; one screw goes through the middle into the case bottom."],
    refs=[("M25", "two feet in the side view, 12.7 x 6.35"), ("SREAR", "the two rear feet"), ("P17540", "the foot on its own")],
    build=["Turn the outline."],
)
for i, (x, y) in enumerate(((31.75, 42.03), (222.25, 42.03), (31.75, 299.79), (222.25, 299.79)), 1):
    P.place("foot", f"foot_{i}", photo(x, "SREAR", "3/4 in in from the end of the case", 1.0), s25(y, "side view"), 0)
CROSS = lambda s, w, z, h: [dict(box=[s, w, h], at=[0, 0, z - h], cut=True), dict(box=[w, s, h], at=[0, 0, z - h], cut=True)]
P.part(
    "panel_screw",
    "Panel screw, M3 x 5 flat head",
    "screw",
    dict(
        dia=top(5.5, "head inside its dark ring; the usual flat head M3 has 5.5 too", 0.2),
        h=pub(5.0, "P20259", "M3 x 5 mm in the part name"),
    ),
    dims=dict(
        opening_dia=d10(6.35, "hole in film and decor plate"),
        countersink_dia=d10(5.92, "second circle: hole in the base panel round the head"),
        thread_dia=pub(3.0, "P20259", "M3"),
        head_h=est(1.65, "usual flat head M3 (ISO 7046), undercut", 0.3),
        cross_w=est(3.0, "usual size 1 cross", 0.4),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M10",
        tol=0.2,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.3, 0], [1.5, 0.3], [1.5, 3.6], [2.75, 4.8], [2.75, 5.0], [0, 5.0]])]
        + CROSS(3.0, 0.75, 5.0, 1.3),
    ),
    material="steel, black zinc",
    colour="#17181a",
    finish="satin black metal, cross recess",
    refs=[
        ("M10", "eight heads, F43 to F46, F267, F308 to F310"),
        ("TOP", "heads in their holes"),
        ("P20259", "SCREW M M3x5mm PFH UC BZ: flat head, undercut, black zinc"),
    ],
    build=["Turn the screw, cut the cross.", "The head sits inside the 6.35 mm hole of the decor plate."],
)
SCREW_TOP = top(
    87.65,
    "the head lies 1.2 mm under the surface, level with the top of the base panel: shift of the eight heads across the maker photo",
    0.3,
)
for i, s in enumerate(SCREWS, 1):
    P.place("panel_screw", f"panel_screw_{i}", T[s].x, T[s].y, SCREW_TOP - 5.0, face="top", rot=(17 * i) % 90)

# ---- knobs -----------------------------------------------------------------------------------------------------------------
GRIP = "#131315"


def knob(id, name, number, core, corename, skirt, grip, disc, fin, dia, gd, extra=()):
    r_top = grip[-1][0]
    g = lambda z: next(a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(grip, grip[1:]) if a[1] <= z <= b[1])
    rib = lambda a: dict(
        pts=[
            [R2(g(7.1) - 0.5), 7.1],
            [R2(g(7.1) + 0.1), 7.1],
            [R2(g(8) + 0.25), 7.7],
            [R2(g(12) + 0.25), 12],
            [R2(g(14) + 0.25), 14.3],
            [R2(g(14.7) + 0.1), 14.9],
            [R2(g(14.7) - 0.6), 15.1],
        ],
        d=0.84,
        turn=R2(a),
        colour=GRIP,
    )
    FIN = [
        [-0.35, 15.6],
        [-0.35, 16.5],
        [-0.75, 17.04],
        [R2(-fin + 0.95), 17.04],
        [R2(-fin + 0.35), 16.75],
        [R2(-fin + 0.06), 16.1],
        [-fin, 15.2],
        [-fin, 4.5],
        [R2(-fin + 0.8), 4.37],
        [-4.2, 4.37],
        [-4.2, 15.2],
    ]
    INLAY = [
        [-3.2, 15.6],
        [-3.2, 16.0],
        [R2(-grip[-2][0] + 0.1), 15.75],
        [R2(-g(14) - 0.28), 14.4],
        [R2(-g(8) - 0.28), 8],
        [R2(-g(6.4) - 0.2), 5.2],
        [R2(-g(6.4) + 0.6), 4.9],
        [-3.6, 4.9],
    ]
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=dia,
            skirt_dia=dia,
            h=s25(17.04, "top of the pointer"),
            top_dia=rear(2 * disc[0][0], "coloured disc with its step"),
        ),
        dims=dict(
            opening_dia=d10(9.6, "hole in the panel; 10.29 at the two deck LEVEL knobs"),
            h_without_pointer=s25(disc[-1][1], "middle of the disc"),
            skirt_top=s25(grip[0][1], "where the soft grip starts"),
            grip_dia_bottom=gd,
            grip_dia_at_14=rear(2 * g(14), "grip seen from behind"),
            ribs=s25(16, "22.5 degrees apart; the pointer takes the place of one"),
            rib_w=s25(0.84),
            rib_h=s25(0.25, "above the grip", 0.1),
            pointer_inlay_w=s25(1.73, "pointer seen from its front"),
            pointer_ridge_w=s25(0.89, "narrow ridge on the inlay"),
            pointer_ridge_front=top(fin, "how far the ridge stands out from the axis", 0.25),
            pointer_foot=s25(4.37, "rounded end on the skirt"),
            gap_under_skirt=s25(max(0, skirt[0][1]), "the skirt almost touches the panel", 0.15),
        ),
        look=dict(
            type="knob", style="fluted soft grip on a coloured core", cap_color=core, body_color=GRIP, line_color=core, ribs=16
        ),
        profile=dict(
            kind="solids",
            c="photo",
            src="REAR+M25",
            tol=0.2,
            base="panel surface; the pointer points to the rear at rotation 0",
            solids=[
                dict(rz=[[0, skirt[0][1]]] + skirt + [[0, skirt[-1][1]]], colour=core),
                dict(rz=[[0, grip[0][1]]] + grip + [[0, grip[-1][1]]], colour=GRIP),
            ]
            + [rib(22.5 * i) for i in range(16) if i != 12]
            + [
                dict(rz=[[0, disc[0][1] - 0.5], [disc[0][0], disc[0][1] - 0.5]] + disc, colour=core),
                dict(pts=INLAY, d=1.73, turn=90, colour=core),
                dict(pts=FIN, d=0.89, turn=90, colour=core),
            ],
        ),
        material="ABS core with a soft rubber-like grip",
        colour=GRIP,
        finish=f"grip matt soft-touch black, core satin {corename}",
        detail=[
            f"One {corename} core shows in three places: the flared skirt, the round disc on top and the pointer.",
            "The pointer is a 1.73 mm wide inlay in the grip with a 0.89 mm wide ridge on it: it starts in the middle of the disc, crosses the top 0.6 mm above it, goes over the edge and straight down to the skirt.",
            "15 slim ribs round the grip end below its top edge in small round tips.",
        ]
        + list(extra),
        motion=dict(kind="rotate", axis="z", range_deg=d10(300, "from the number 0 at 210 to 10 at 150 degrees", 6)),
        mount="push fit on the 6 mm D shaft of the pot",
        refs=[
            ("M25", "side view with skirt, ribs and pointer"),
            ("REAR", "outline from behind, read through the solved camera"),
            ("TOP", "colours, disc and pointer from above"),
            ("P" + number, "the knob on its own"),
        ],
        build=[
            "Turn skirt and disc in the core colour, turn the grip.",
            "Set 15 ribs at 22.5 degrees, leave the place of the pointer free.",
            "Set inlay and ridge of the pointer.",
            "Rotate the whole knob round z.",
        ],
        unknown=["wall thickness inside"],
        maker_part=number,
    )


knob(
    "knob_small",
    "Knob, small grip, mid grey core",
    "20160",
    "#77797d",
    "mid grey",
    [[6.92, 0.04], [7.33, 0.68], [7.04, 2.0], [6.67, 3.35], [6.19, 4.8], [5.53, 6.36]],
    [[5.53, 6.36], [5.52, 8.0], [5.47, 10.0], [5.43, 12.0], [5.38, 14.0], [5.05, 14.85], [4.2, 15.6], [3.5, 15.98]],
    [[3.5, 15.98], [3.0, 15.98], [2.5, 16.25], [0, 16.47]],
    6.3,
    s25(14.66, "widest place of the skirt"),
    top(11.1, "grip bottom"),
)
knob(
    "knob_medium",
    "Knob, medium grip, light grey core",
    "20161",
    "#c9cbce",
    "light grey",
    [[6.92, 0], [7.4, 0.63], [7.4, 1.5], [7.25, 2.5], [7.1, 3.5], [6.86, 4.5], [6.57, 5.5], [6.26, 6.3]],
    [[6.26, 6.3], [6.1, 8.0], [6.03, 11.0], [6.0, 14.0], [5.7, 14.6], [5.1, 15.25], [4.6, 15.6], [3.54, 15.93]],
    [[3.54, 15.93], [3.06, 15.93], [2.6, 16.2], [0, 16.42]],
    6.75,
    s25(14.8, "widest place of the skirt"),
    top(12.5, "grip bottom"),
)
knob(
    "knob_large",
    "Knob, large grip, blue core (FILTER)",
    "20162",
    "#1f6fe0",
    "blue",
    [[7.05, 0], [7.5, 0.6], [7.48, 1.5], [7.4, 3.4], [7.22, 4.8], [6.83, 6.35]],
    [[6.83, 6.35], [6.76, 8.0], [6.68, 10.0], [6.6, 13.0], [6.45, 14.6], [6.3, 15.2], [5.6, 15.75], [3.6, 16.0]],
    [[3.6, 16.0], [3.1, 16.0], [2.6, 16.25], [0, 16.45]],
    7.0,
    top(15.0, "skirt from above"),
    top(13.66, "grip bottom"),
    ["On the first edition (2012) the core of this knob is light grey."],
)
LENS = lambda k, e, n=10: (
    lambda R, dy: [
        [R2(-(R - k) + R * math.cos(math.radians(t))), R2(R * math.sin(math.radians(t)))]
        for t in [-dy + 2 * dy * i / n for i in range(n + 1)]
    ]
)((7.05**2 + (k - e) ** 2) / (2 * (k - e)), math.degrees(math.asin(7.05 / ((7.05**2 + (k - e) ** 2) / (2 * (k - e))))))


def lens(k, e):
    a = LENS(k, e)
    return a + [[-x, -y] for x, y in a]


DOME = [[0, 3.8], [7.42, 3.8], [7.4, 11.8], [7.23, 12.34], [6.86, 12.87], [5.94, 13.4], [4.8, 13.93], [3.34, 14.46], [0, 14.8]]
P.part(
    "knob_source",
    "SOURCE knob, black, oval grip",
    "knob",
    dict(dia=rear(14.84, "base from behind"), h=rear(14.8, "top of the grip")),
    dims=dict(
        opening_dia=d10(9.6, "hole in the panel"),
        base_h=rear(4.3, "round base", 0.4),
        grip_w=top(10.1, "oval grip across its middle", 0.4),
        grip_w_end=top(4.6, "oval grip at its ends", 0.8),
        groove_len=top(7.2, "pointer groove from the middle to the front edge", 0.4),
        groove_w=top(0.95, "pointer groove", 0.2),
        groove_deep=est(0.4, "read from its shadow", 0.2),
    ),
    look=dict(
        type="rotary_switch", style="oval grip with a groove as pointer", cap_color="#121214", body_color="#121214", positions=4
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+TOP",
        tol=0.4,
        base="panel surface; the groove points to the rear at rotation 0",
        solids=[dict(rz=[[0, 0.5], [6.84, 0.5], [7.42, 1.14], [7.42, 4.1], [7.3, 4.3], [0, 4.3]])]
        + [
            dict(xy=lens(k, e), h=R2(b - a), at=[0, 0, a], within=dict(rz=DOME))
            for a, b, k, e in (
                (4.2, 4.7, 6.9, 5.0),
                (4.7, 5.4, 6.2, 3.6),
                (5.4, 6.4, 5.7, 2.9),
                (6.4, 7.6, 5.35, 2.5),
                (7.6, 15.2, 5.05, 2.3),
            )
        ]
        + [dict(box=[0.95, 7.4, 3.0], at=[0, -3.7, 14.05], cut=True)],
    ),
    material="ABS",
    colour="#121214",
    finish="satin black, no printing",
    detail=[
        "Round base, oval grip across it: the flanks are scooped down to the base left and right, the ends run flush with the base.",
        "The top is a gentle dome, highest in the middle.",
        "The pointer is a groove, not a white line.",
        "Manual drawings still show an older knurled knob here: do not copy it.",
    ],
    motion=dict(kind="rotate", axis="z", steps_deg=[-45, -15, 15, 45], note="four positions, switch 19910 1P4P"),
    mount="push fit on the shaft of the rotary switch",
    refs=[
        ("TOP", "both knobs from above"),
        ("REAR", "height and base from behind"),
        ("P19563", "the knob on its own"),
        ("P19910", "the four-position switch under it"),
    ],
    build=[
        "Turn the base.",
        "Pull the oval up, cut it with the dome, blend the flanks into the base.",
        "Cut the groove from the middle to the front edge.",
    ],
    maker_part="19563",
)
for q in (
    (35.56, 28.19, "medium", "mic", "mic.level", "Mic level", "LEVEL", "l"),
    (35.56, 53.59, "small", "mic", "mic.high", "Mic high", "HIGH", "t"),
    (35.56, 78.99, "small", "mic", "mic.low", "Mic low", "LOW", "t"),
    (35.56, 142.49, "medium", "usb aux", "aux.level", "USB AUX level", "LEVEL", "l"),
    (108.71, 28.19, "medium", "deck 1", "deck1.level", "Deck 1 level", "LEVEL", "l"),
    (108.71, 53.59, "small", "deck 1", "deck1.high", "Deck 1 high", "HIGH", "t"),
    (108.71, 78.99, "small", "deck 1", "deck1.mid", "Deck 1 mid", "MID", "t"),
    (108.71, 104.39, "small", "deck 1", "deck1.low", "Deck 1 low", "LOW", "t"),
    (72.14, 53.59, "small", "deck 1", "deck1.pan", "Deck 1 pan", "PAN", "p"),
    (72.14, 78.99, "large", "deck 1", "deck1.filter", "Deck 1 filter", "FILTER", "f"),
    (145.29, 28.19, "medium", "deck 2", "deck2.level", "Deck 2 level", "LEVEL", "l"),
    (145.29, 53.59, "small", "deck 2", "deck2.high", "Deck 2 high", "HIGH", "t"),
    (145.29, 78.99, "small", "deck 2", "deck2.mid", "Deck 2 mid", "MID", "t"),
    (145.29, 104.39, "small", "deck 2", "deck2.low", "Deck 2 low", "LOW", "t"),
    (181.86, 53.59, "small", "deck 2", "deck2.pan", "Deck 2 pan", "PAN", "p"),
    (181.86, 78.99, "large", "deck 2", "deck2.filter", "Deck 2 filter", "FILTER", "f"),
    (218.44, 28.19, "medium", "mix", "mix.main", "Main level", "MAIN", "l"),
    (218.44, 53.59, "small", "mix", "mix.session_out", "Session out level", "SESSION OUT", "l"),
    (218.44, 78.99, "small", "mix", "mix.session_in", "Session in level", "SESSION IN", "l"),
    (218.44, 117.09, "medium", "phones", "phones.level", "Phones level", "LEVEL", "l"),
    (218.44, 142.49, "small", "phones", "phones.pan", "Phones pan, cue to main", "PAN", "c"),
):
    x, y, s, sec, id, nm, lab, sc = q
    P.put(
        "knob_" + s,
        id,
        (d10(x, "hole of the knob"), d10(y, "hole of the knob")),
        sec,
        nm,
        label=lab,
        scale=dict(
            l=dict(numbers=["0", "2", "4", "6", "8", "10"], r_mm=9.4),
            t=dict(ends=["OFF", "+6"], dots=8, r_mm=9.6),
            p=dict(ends=["LEFT", "RIGHT"], dots=8, r_mm=9.6),
            f=dict(ends=["LOW", "HIGH"], dots=8, r_mm=9.6),
            c=dict(ends=["CUE", "MAIN"], dots=8, r_mm=9.6),
        )[sc],
        manual_ref="p.10, p.13",
    )
P.put(
    "knob_source",
    "deck1.source",
    (d10(72.14, "F315"), d10(28.19, "F315")),
    "deck 1",
    "Deck 1 source, 4 positions",
    label="SOURCE",
    positions=["PH/CD 1 (THRU)", "PH/CD 2 (THRU)", "USB 1", "USB 2"],
    rot_deg=-45,
    manual_ref="p.13",
)
P.put(
    "knob_source",
    "deck2.source",
    (d10(181.86, "F333"), d10(28.19, "F333")),
    "deck 2",
    "Deck 2 source, 4 positions",
    label="SOURCE",
    positions=["PH/CD 3 (THRU)", "PH/CD 4 (THRU)", "USB 1", "USB 2"],
    rot_deg=-45,
    manual_ref="p.13",
)

# ---- joysticks -------------------------------------------------------------------------------------------------------------
P.part(
    "joystick",
    "Joystick cap (MUTE)",
    "other",
    dict(dia=rear(7.36, "widest place, h 11.85"), h=rear(13.3, "top edge")),
    dims=dict(
        opening_dia=d10(9.53, "F340"),
        waist_dia=rear(4.86, "just over the panel"),
        widest_h=rear(11.85),
        dish_deep=est(0.7, "hollow top, read from its shade", 0.3),
        below_panel=est(4.0, "goes down through the foam washer", 1.5),
    ),
    look=dict(type="joystick", cap_color="#101012"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="REAR",
        tol=0.15,
        base="panel surface",
        rz=[
            [0, -4],
            [2.43, -4],
            [2.43, 0],
            [2.44, 2.6],
            [2.52, 3.25],
            [2.65, 4.57],
            [2.78, 5.9],
            [2.95, 7.22],
            [3.15, 8.54],
            [3.34, 9.87],
            [3.55, 11.19],
            [3.68, 11.85],
            [3.63, 12.5],
            [3.25, 13.18],
            [2.95, 13.3],
            [2.6, 13.1],
            [1.6, 12.7],
            [0, 12.55],
        ],
    ),
    material="ABS",
    colour="#101012",
    finish="satin black",
    detail=["Slim waist, opens upward to a round head with a hollow top.", "Pushing it any way cuts the sound while it is held."],
    motion=dict(kind="tilt", max_deg=est(12, "usual for this type of switch, limited by the hole", 4), returns=True),
    mount="push fit on the stick of the encoder and switch 15527",
    refs=[
        ("REAR", "outline from behind through the solved camera"),
        ("TOP", "head, hole and foam from above"),
        ("P19637", "the cap on its own"),
        ("P15527", "the joystick switch under it"),
    ],
    build=["Turn the outline.", "Tilts round a point below the panel."],
)
P.put(
    "joystick",
    "deck1.joystick",
    (d10(72.14, "F340"), d10(152.39, "F340")),
    "deck 1",
    "Deck 1 mute joystick",
    label="DECK 1",
    sublabel="MUTE",
    manual_ref="p.14",
)
P.put(
    "joystick",
    "deck2.joystick",
    (d10(181.86, "F338"), d10(152.39, "F338")),
    "deck 2",
    "Deck 2 mute joystick",
    label="DECK 2",
    sublabel="MUTE",
    manual_ref="p.14",
)
P.part(
    "foam_washer",
    "Foam washer under the joystick",
    "other",
    dict(dia=pub(25.4, "P8957", "1 in outside in the part name"), h=est(3.0, "thickness is not in the name", 1.5)),
    dims=dict(hole_dia=pub(3.81, "P8957", "0.15 in inside in the part name")),
    look=dict(type="label"),
    profile=dict(
        kind="revolve",
        c="pub",
        src="P8957",
        tol=0.5,
        base="its underside",
        rz=[[1.905, 0], [12.7, 0], [12.7, 3.0], [1.905, 3.0], [1.905, 0]],
    ),
    material="open-cell foam",
    colour="#1c1c1d",
    finish="coarse black foam",
    detail=["Closes the 9.5 mm hole round the joystick from below; seen as black foam in the hole."],
    refs=[("P8957", "WASHER FOAM 0.15in ID - 1in OD"), ("TOP", "foam seen in the hole round the joystick")],
    build=["Flat ring under the base panel, the joystick goes through it."],
)
for n, x in ((1, 72.14), (2, 181.86)):
    P.place(
        "foam_washer",
        f"foam_washer_{n}",
        d10(x),
        d10(152.39),
        est(83.3, "pressed against the underside of the base panel at 86.36", 0.8),
    )

# ---- keys ------------------------------------------------------------------------------------------------------------------
KEYH = top(
    -1.2,
    "its face lies UNDER the panel surface (minus): shift of the 15 lit keys across the maker photo -1.3 +- .2, the rear photo shows none of them over the panel, the angled photo agrees",
    0.4,
)
P.part(
    "key",
    "Milky key, lit from below, set 1.2 mm deep",
    "button",
    dict(w=pub(11.43, "P21006", "0.45 in in the part name"), d=pub(6.35, "P21006", "0.25 in in the part name"), h=KEYH),
    dims=dict(
        opening_w=d10(12.85, "F53 to F266, F332"),
        opening_d=d10(7.77, "F53 to F266, F332"),
        opening_corner_r=d10(1.48, "F53"),
        corner_r=d10(0.6, "drawn key top"),
        drawn_top_w=d10(11.30, "flat top without the rounded edge"),
        drawn_top_d=d10(6.16, "flat top without the rounded edge"),
        lit_w=top(11.03, "bright field of a lit key"),
        lit_d=top(6.01, "bright field of a lit key"),
        flange_w=est(13.0, "wider foot of the key under the panel; it is what glows in the gap", 0.8),
        flange_d=est(8.0, "the same across", 0.8),
        flange_top_below_key_face=est(3.35, "from the look of the spare part", 1.0),
        moulding_ring_dia=photo(3.3, "SANGLE", "two faint rings in the key top", 0.5),
        moulding_ring_from_middle=photo(2.4, "SANGLE", "left and right", 0.3),
    ),
    look=dict(type="button", style="translucent", cap_color="#bcc3c9"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M10",
        tol=0.15,
        base="panel surface; the key goes on below it",
        solids=[
            dict(inset=[[0, 0], [0, 3.15], [0.06, 3.29], [0.2, 3.35]], w=11.43, d=6.35, r=0.6, at=[0, 0, float(KEYH) - 3.35]),
            dict(box=[13.0, 8.0, 1.0], r=0.6, at=[0, 0, float(KEYH) - 4.35], colour="#b4bbc1"),
        ],
    ),
    light=dict(colour="by key, see the control"),
    material="translucent plastic",
    colour="#bcc3c9",
    finish="satin, milky; looks light grey with a blue tint when it is not lit",
    detail=[
        "Its face lies about 1.2 mm deeper than the panel surface: one looks into a small well with light walls (film and decor plate, 1.3 mm).",
        "A hollow milky box on a wider foot with a hinge arm (21699); foot and arm lie under the panel.",
        "0.71 mm of gap on all four sides. When the key is lit the foot fills this gap with a strong ring in the key colour; two notches at the rear corners stay dark (the coloured part of the rear side is about 6.4 mm wide).",
        "Lit: the face is nearly white in the middle and full of colour only at the edge.",
        "Not lit: two faint moulding rings left and right of the middle and the light inner walls of the box shine through.",
    ],
    motion=dict(kind="press", travel_mm=est(0.8, "usual for a small dome key", 0.4)),
    mount="hinged on the circuit board over a push switch 20194",
    refs=[
        ("M10", "opening and key top"),
        ("SHERO", "colours of the lit keys"),
        ("SANGLE", "keys not lit, from the side"),
        ("P21006", "PUSH BUTTON CLEAR 0.25x0.45in"),
        ("P21699", "BUTTON PUSH HINGE 0.25x0.45in PP"),
    ],
    build=[
        "Box with small round corners and a slightly rounded top edge, its face 1.2 mm under the panel surface.",
        "Wider foot below it.",
        "Lit look: face almost white, foot in the full colour of the control.",
    ],
    unknown=["shape of the hinge arm is only seen on the spare part picture"],
)
for i, id, sec, nm, lab, c in (
    ("F257", "mic.flexfx", "mic", "Mic to FlexFX", "FLEXFX", "#1447ff"),
    ("F265", "aux.flexfx", "usb aux", "USB AUX to FlexFX", "FLEXFX", "#1447ff"),
    ("F258", "deck1.flexfx", "deck 1", "Deck 1 to FlexFX", "FLEXFX", "#1447ff"),
    ("F332", "deck2.flexfx", "deck 2", "Deck 2 to FlexFX", "FLEXFX", "#1447ff"),
    ("F259", "fx.analog_insert", "flexfx", "Analog insert on", "ANALOG INSERT", "#ff3b6b"),
    ("F260", "fx.usb_insert", "flexfx", "USB insert on", "INSERT", "#ff3b6b"),
    ("F264", "cue.deck1", "cue", "Cue deck 1", "DECK 1", "#ffb02e"),
    ("F263", "cue.aux", "cue", "Cue USB AUX", "AUX", "#ffb02e"),
    ("F262", "cue.flexfx", "cue", "Cue FlexFX", "FLEX FX", "#ffb02e"),
    ("F261", "cue.deck2", "cue", "Cue deck 2", "DECK 2", "#ffb02e"),
    ("F266", "phones.split_cue", "phones", "Split cue", "SPLIT CUE", "#ff5a2a"),
    ("F53", "fader.channel_swap", "faders", "Channel swap", "CHANNEL SWAP", "#2ee04a"),
    ("F54", "fader.reverse_1", "faders", "Reverse deck 1 fader", "REVERSE", "#2ee04a"),
    ("F55", "fader.reverse_x", "faders", "Reverse crossfader", "REVERSE", "#2ee04a"),
    ("F56", "fader.reverse_2", "faders", "Reverse deck 2 fader", "REVERSE", "#2ee04a"),
):
    P.put("key", id, (T[i].x, T[i].y), sec, nm, label=lab, light=c, light_src="SHERO", manual_ref="p.10, p.14")

# ---- faders and small sliders ----------------------------------------------------------------------------------------------
WIDE = [
    [-11.05, 2.1],
    [11.05, 2.1],
    [10.35, 14.0],
    [10.1, 14.9],
    [9.5, 15.5],
    [8.8, 15.7],
    [-8.8, 15.7],
    [-9.5, 15.5],
    [-10.1, 14.9],
    [-10.35, 14.0],
]
NH = [
    [5.7, 2.1],
    [5.4, 3.2],
    [5.17, 4.6],
    [4.78, 7.6],
    [4.36, 10.7],
    [4.09, 12.7],
    [3.93, 13.75],
    [3.78, 14.56],
    [3.33, 15.27],
    [2.8, 15.68],
]
NARROW = [[-a, b] for a, b in NH[::-1]] + NH
NARROW = [[-a, b] for a, b in NARROW]
CAPSIZE = dict(
    w=photo(22.1, "TOP+REAR", "base length, both photos", 0.3),
    d=photo(11.45, "TOP+REAR", "base width, both photos", 0.3),
    h=rear(15.7, "top of the cap"),
    color="#1b1c1f",
    finish="satin",
    line=True,
    line_color="#f2f4f2",
)
P.part(
    "fader_cap",
    "Fader cap (two channel faders and the crossfader)",
    "fader_cap",
    dict(cap=CAPSIZE),
    dims=dict(
        base_above_panel=rear(2.1, "lower edge", 0.3),
        top_l=rear(17.6, "flat of the top along the line", 0.5),
        top_w=rear(5.6, "flat of the top across the line", 0.5),
        plan_corner_r=top(2.0, "upright edges", 0.5),
        line_l=top(17.7, "white line on top, round ends"),
        line_w=top(1.55, "white line on top"),
        end_line_w=rear(1.45, "white line down both narrow ends"),
        end_line_top=rear(11.0, "it stops here, 4.7 mm under the top", 0.4),
        blade_w=rear(7.5, "metal blade under the cap, along the slot"),
        blade_window=rear(4.4, "window in the blade"),
        blade_t=rear(1.3, "thickness", 0.3),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+TOP",
        tol=0.25,
        base="panel surface; long side along x, the slot runs along y",
        solids=[
            dict(pts=WIDE, d=14, within=[dict(pts=NARROW, d=26, turn=90), dict(box=[22.1, 11.45, 20], r=2.0)], round=0.35),
            dict(box=[17.7, 1.55, 0.12], r=0.77, at=[0, 0, 15.62], colour="#f2f4f2"),
        ]
        + [
            dict(
                pts=[[R2(s * a), b] for a, b in ((11.1, 2.15), (10.57, 11.0), (10.2, 11.0), (10.6, 2.15))],
                d=1.45,
                colour="#f2f4f2",
            )
            for s in (1, -1)
        ]
        + [dict(box=[1.3, 1.55, 9.0], at=[0, s * 2.975, -6.5], colour="#9b9c98", metal=True) for s in (1, -1)],
    ),
    material="ABS",
    colour="#1b1c1f",
    finish="satin black, white printed lines",
    detail=[
        "A long saddle: both long sides fall away steeply, the top edges are round.",
        "White line with round ends along the top; a second white line runs down the middle of both narrow ends from h 11.0 to the lower edge.",
        "It rides 2.1 mm above the panel on a metal blade with a window; the blade stands on the carrier of the magnetic fader (22034-R) that is seen in the slot.",
    ],
    motion=dict(
        kind="slide",
        axis="along the slot",
        travel_mm=est(45, "usual for this fader; the slot is 52 mm and the blade 7.5 mm long", 1.5),
    ),
    mount="pushed on the blade of the fader carrier",
    refs=[
        ("TOP", "three caps from above"),
        ("REAR", "crossfader and channel caps from behind, outlines through the solved camera"),
        ("SANGLE", "shape from the side"),
        ("P20930", "the cap on its own"),
        ("P20641-A", "the magnetic fader under it"),
        ("P22034-R", "carrier with the blade"),
    ],
    build=[
        "Take the body that the wide outline (x) and the narrow outline (y) share, round the upright edges.",
        "Lay the white line on the top and one on both narrow ends.",
        "Two legs of the blade go down into the slot.",
        "Turn it by 90 degrees for the crossfader.",
    ],
    unknown=["the RANE TTM57mkII drawing of the same cap is 0.3 mm wider and 0.2 mm higher"],
)
LINES = dict(ticks=11, major_every=10, line_mm=0.35, major_line_mm=0.35, color="#9fa1a4")
for n, s, y, x0 in ((1, "F50", 268.0, 64.77), (2, "F51", 242.7, 163.83)):
    P.put(
        "fader_cap",
        f"fader.deck{n}",
        (T[s].x, top(y, "as on the maker photo, any place in the slot is right", 1.0)),
        "faders",
        f"Deck {n} fader",
        label=f"DECK {n}",
        slot=dict(x=T[s].x, y0=T[s].y0, y1=T[s].y1, w=T[s].w, r=1.86),
        scale=dict(x0=x0, x1=x0 + 25.4, y0=229.36, y1=267.46, **LINES),
        manual_ref="p.14",
    )
P.put(
    "fader_cap",
    "fader.crossfader",
    (top(146.0, "as on the maker photo, any place in the slot is right", 1.0), T["F52"].y),
    "faders",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=T["F52"].y, x0=T["F52"].x0, x1=T["F52"].x1, w=T["F52"].h, r=1.86),
    scale=dict(x0=107.95, x1=146.05, y0=294.64, y1=320.04, **LINES),
    manual_ref="p.14",
)
FORK = [
    [-2.65, -6],
    [2.65, -6],
    [2.65, 5.9],
    [2.5, 6.1],
    [0.85, 6.1],
    [0.73, 5.9],
    [0.73, 3.0],
    [-0.73, 3.0],
    [-0.73, 5.9],
    [-0.85, 6.1],
    [-2.5, 6.1],
    [-2.65, 5.9],
]
RIBS = [dict(box=[2.2, 0.7, 0.4], at=[0, s * 3.85, -3.2], colour="#6d6a66") for s in (1, -1)]
for id, nm, extra in (
    ("slider_lever", "Contour slider lever (no cap)", []),
    (
        "slider_lever_marked",
        "Dry / wet slider lever with a white mark",
        [dict(box=[1.95, 1.3, 0.1], at=[0, 0, 6.05], colour="#eef1ee")],
    ),
):
    f = FORK if not extra else [[-2.65, -6], [2.65, -6], [2.65, 5.9], [2.5, 6.1], [-2.5, 6.1], [-2.65, 5.9]]
    P.part(
        id,
        nm,
        "lever",
        dict(
            cap=dict(
                w=top(2.3, "across the slot"),
                d=top(5.3, "along the slot", 0.25),
                h=rear(6.1, "top of the lever", 0.3),
                color="#17181a",
                finish="satin",
            )
        ),
        dims=dict(
            notch_w=rear(1.45, "notch in the middle of the contour levers"),
            notch_deep=rear(3.1, "from the top", 0.4),
            mark_w=top(1.3, "white mark along the slot, dry / wet lever only"),
            mark_d=top(1.95, "white mark across the slot"),
            travel=pub(20, "P19595", "20 mm in the part name"),
        ),
        look=dict(type="channel_fader", cap_color="#17181a"),
        profile=dict(
            kind="solids",
            c="photo",
            src="REAR+TOP",
            tol=0.3,
            base="panel surface; along the slot is y",
            solids=[dict(pts=f, d=2.3, turn=90)] + extra + RIBS,
        ),
        material="plastic lever of the slide pot",
        colour="#17181a",
        finish="satin black",
        detail=[
            "The bare lever of a 20 mm slide pot stands in the slot, there is no cap."
            + (" This one carries a white mark on its top." if extra else " A notch splits it into two teeth."),
            "Two narrow light ribs left and right of it lie deep in the slot.",
        ],
        motion=dict(kind="slide", axis="along the slot", travel_mm=pub(20, "P19595", "20 mm in the part name")),
        refs=[
            ("TOP", "all four levers from above"),
            ("REAR", "lever from behind over the panel"),
            ("P19595", "POT 20kB SLD DUAL 20mm 5x5 VERT"),
        ],
        build=["Pull the outline across the slot.", "The slot is 27.18 x 3.81 with round ends and black inside."],
    )
for s, id, nm, lab, p, ref in (
    ("F339", "fx.dry_wet", "FlexFX dry / wet", None, "slider_lever_marked", "flexfx"),
    ("F49", "fader.contour_1", "Deck 1 contour", "DECK 1 CONTOUR", "slider_lever", "faders"),
    ("F48", "fader.contour_x", "Crossfader contour", "CROSSFADER CONTOUR", "slider_lever", "faders"),
    ("F47", "fader.contour_2", "Deck 2 contour", "DECK 2 CONTOUR", "slider_lever", "faders"),
):
    P.put(
        p,
        id,
        (T[s].x, T[s].y),
        ref,
        nm,
        label=lab,
        orientation="horizontal",
        slot=dict(y=T[s].y, x0=T[s].x0, x1=T[s].x1, w=T[s].h, r=1.86),
        manual_ref="p.10, p.14",
    )

# ---- level lights ----------------------------------------------------------------------------------------------------------
LEDZ = top(-0.9, "its face lies UNDER the panel surface (minus): shift of the 40 lights across the maker photo", 0.4)
P.part(
    "led_lens",
    "Level light: 3 mm light pipe in a black holder, set 0.9 mm deep",
    "lens",
    dict(dia=pub(3.0, "P19939", "3 mm in the part name; the photo gives 2.9"), h=LEDZ),
    dims=dict(
        opening_dia=d10(4.29, "F268 to F307"),
        holder_below=est(2.54, "the black bar that holds the pipes touches the panel from below", 0.6),
        per_strip=pub(8, "P19939", "8 positions on one strip"),
        strip_pitch=d10(5.08, "from light to light"),
    ),
    look=dict(type="led", style="clear round lens in a black ring"),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP",
        tol=0.2,
        base="panel surface",
        solids=[
            dict(cyl=[4.9, 1.5], at=[0, 0, -4.04], colour="#0b0b0c"),
            dict(cyl=[3.0, 1.9], at=[0, 0, -2.8], bevel=0.1, colour="#5b5f63"),
        ],
    ),
    light=dict(colour="red, amber or green, see the meter"),
    material="clear acrylic in a black holder",
    colour="#5b5f63",
    finish="clear, looks dark grey when it is off",
    detail=[
        "Eight of them are one moulded strip behind the panel: 8 pipes in a black bar.",
        "Each pipe ends about 0.9 mm under the panel surface in a 4.29 mm hole: a dark ring of 0.65 mm is left round it, its wall is light on the side that faces the lamp.",
    ],
    refs=[
        ("TOP", "forty lights, off"),
        ("M10", "holes 4.29"),
        ("SHERO", "the same rows"),
        ("P19939", "LITEPIPE LED RND 3mm BLK/CLEAR 8 POS"),
    ],
    build=["Clear rod in the middle of the hole, 0.9 mm deep, black below it."],
)
for id, sec, nm, xx in (
    ("mic.meter", "mic", "Mic level", [52.58]),
    ("deck1.meter", "deck 1", "Deck 1 level", [90.42]),
    ("deck2.meter", "deck 2", "Deck 2 level", [163.57]),
    ("mix.meter_l", "mix", "Main level, left", [197.25]),
    ("mix.meter_r", "mix", "Main level, right", [202.59]),
):
    made = []
    for i in range(8):
        P.place(
            "led_lens",
            f"{id}.light_{i + 1}",
            d10(xx[0], "column"),
            d10(40.11 + 5.08 * i, "light 1 is the rear one"),
            H,
            face="top",
        )
        made.append(f"{id}.light_{i + 1}")
    P.control_of(
        made,
        id,
        (d10(xx[0]), d10(57.89)),
        sec,
        nm,
        "led_meter",
        w=3.0,
        d=38.56,
        h=LEDZ,
        inside=True,
        leds=dict(
            count=8,
            pitch=5.08,
            y0=40.11,
            columns=xx,
            dia=3.0,
            colors=["#ff2a1f", "#ffae2b", "#ffae2b", "#3ddc3a", "#3ddc3a", "#3ddc3a", "#3ddc3a", "#3ddc3a"],
            shape="round",
            note="from the rear: 1 red, 2 amber, 5 green",
        ),
        manual_ref="p.14",
    )

# ---- rear wall: sockets (own x runs to the right as one looks at the wall, own y down) --------------------------------------
QO = rear(10.4, "how far the front ring stands out; the drawing says 7.1", 0.8)
P.part(
    "jack_quarter",
    "1/4 in socket, plastic thread with a nickel front ring",
    "socket",
    dict(dia=rear(9.7, "thread"), protrude=QO),
    dims=dict(
        hole_dia=rear(6.6, "black hole"),
        ring_dia=rear(9.7, "nickel ring over the end of the thread"),
        depth_inside=est(30, "usual for a 1/4 in jack", 4),
    ),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(rz=[[3.3, -1], [4.85, -1], [4.85, 9.0], [3.3, 9.0], [3.3, -1]], colour="#0d0d0e"),
            dict(
                rz=[[3.3, 8.2], [4.75, 8.2], [4.85, 9.0], [4.7, 9.8], [4.25, 10.4], [3.8, 10.2], [3.45, 9.5], [3.3, 8.2]],
                colour="#b8b2a6",
                metal=True,
            ),
            dict(cyl=[6.6, 0.6], at=[0, 0, 4.0], colour="#030303"),
        ],
    ),
    material="black plastic thread, nickel-plated brass ring",
    colour="#0d0d0e",
    finish="polished nickel ring, rolled edge; dull black thread",
    detail=[
        "The ring at the front is rounded inward like a small trumpet.",
        "The black plastic nut (its own piece) holds it from outside.",
    ],
    refs=[
        ("REAR", "six sockets close up"),
        ("M7", "places"),
        ("P19705", "JACK 1/4in PHONE, stereo, with thread"),
        ("M11", "what they are"),
    ],
    build=["Turn the thread tube, put the rolled ring on its end.", "Close the hole with black inside."],
    unknown=["the drawing shows them 3 mm shorter than the photo"],
)
NO = [[7.525, -2.2], [7.525, 2.2], [5.3, 6.525], [-5.3, 6.525], [-7.525, 2.2], [-7.525, -2.2], [-5.3, -6.525], [5.3, -6.525]]
P.part(
    "jack_nut",
    "Black plastic nut of the 1/4 in sockets",
    "other",
    dict(
        w=drw(15.05, "M7", "across the corners", 0.4),
        hgt=drw(13.05, "M7", "across the flats", 0.4),
        protrude=rear(3.0, "photo; the drawing says 1.52", 0.8),
    ),
    dims=dict(
        flange_dia=drw(16.4, "M7", "round flange", 0.4),
        flange_h=est(1.0, "thin flange under the hexagon", 0.4),
        hole_dia=rear(9.8, "thread"),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M7",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(xy=circle(0, 0, 16.4, 40), holes=[circle(0, 0, 9.8, 30)], h=1.0),
            dict(xy=NO, holes=[circle(0, 0, 9.8, 30)], h=2.0, at=[0, 0, 1.0]),
        ],
    ),
    material="black plastic",
    colour="#101011",
    finish="satin black, small notches at the corners",
    refs=[("M7", "hexagon and flange"), ("REAR", "nuts behind the rings"), ("P17997", "NUT HEX 1/4in PLASTIC STACK JACK")],
    build=["Round flange with a hexagon on it, corners cut, hole for the thread."],
)
for id, x, z, sec, nm, lab in (
    ("main.out_l", 173.84, 39.1, "main out", "Main out, left", "L"),
    ("main.out_r", 173.84, 20.1, "main out", "Main out, right", "R"),
    ("loop.return_l", 127.13, 39.1, "flexfx loop", "FlexFX loop return, left", "L"),
    ("loop.return_r", 127.13, 20.1, "flexfx loop", "FlexFX loop return, right", "R"),
    ("loop.send_l", 110.87, 39.1, "flexfx loop", "FlexFX loop send, left", "L"),
    ("loop.send_r", 110.87, 20.1, "flexfx loop", "FlexFX loop send, right", "R"),
):
    P.put(
        "jack_quarter",
        id,
        (rear(x, "middle of the hole", 0.15), rear(z, "middle of the hole, above the desk", 0.15)),
        sec,
        nm,
        face="rear",
        face_y=Y0,
        label=lab,
        manual_ref="p.11",
    )
    P.place("jack_nut", id + ".nut", rear(x, "", 0.15), Y0, rear(z, "", 0.15), face="rear")
RO = rear(8.8, "front edge of the barrel; the drawing says 7.1", 0.8)
for id, nm, c in (
    ("rca_white", "RCA socket, gold, white insert (left)", "#eceef0"),
    ("rca_red", "RCA socket, gold, red insert (right)", "#c23a40"),
):
    P.part(
        id,
        nm,
        "socket",
        dict(dia=rear(8.25, "barrel"), protrude=RO),
        dims=dict(
            collar_dia=rear(10.2, "notched collar on the wall"),
            collar_h=rear(1.6, "collar", 0.6),
            notches=rear(4, "at 45 degrees"),
            insert_dia=rear(6.2, "plastic insert"),
            hole_dia=rear(3.2, "pin hole"),
        ),
        look=dict(type="socket", style="rca", insert_color=c),
        profile=dict(
            kind="solids",
            c="photo",
            src="REAR",
            tol=0.4,
            base="face of the rear wall",
            solids=[dict(rz=[[4.1, 0], [5.1, 0], [5.1, 1.2], [4.7, 1.6], [4.1, 1.6], [4.1, 0]], colour="#b8a46a", metal=True)]
            + [
                dict(
                    box=[1.1, 2.6, 2.4],
                    at=[R2(4.9 * math.sin(math.radians(a))), R2(4.9 * math.cos(math.radians(a))), -0.1],
                    turn=-a,
                    cut=True,
                )
                for a in (45, 135, 225, 315)
            ]
            + [
                dict(rz=[[3.35, 0], [4.125, 0], [4.125, 8.3], [3.8, 8.8], [3.35, 8.5], [3.35, 0]], colour="#b8a46a", metal=True),
                dict(rz=[[1.6, 0], [3.35, 0], [3.35, 7.9], [2.9, 8.3], [1.9, 8.3], [1.6, 7.9], [1.6, 0]], colour=c),
                dict(cyl=[3.2, 0.4], at=[0, 0, 3.0], colour="#030303"),
            ],
        ),
        material="gold-plated brass, plastic insert",
        colour="#b8a46a",
        finish="polished gold, glossy insert",
        detail=[
            "The barrel stands on a round collar with four small notches at 45 degrees.",
            "Insert white for left, red for right; it ends 0.5 mm inside the barrel.",
        ],
        refs=[
            ("REAR", "twelve sockets close up"),
            ("M7", "places"),
            ("P12058", "the socket on its own"),
            ("M11", "what they are"),
        ],
        build=["Turn collar and barrel in gold, cut the four notches.", "Put the insert in, leave the pin hole black."],
        unknown=["the drawing shows them 1.7 mm shorter than the photo"],
    )
for x, sec, a, nm in (
    (157.51, "session", "session.out", "Session out"),
    (143.51, "session", "session.in", "Session in"),
    (94.51, "analog in", "input.4", "Analog input 4"),
    (80.52, "analog in", "input.3", "Analog input 3"),
    (66.32, "analog in", "input.2", "Analog input 2"),
    (52.32, "analog in", "input.1", "Analog input 1"),
):
    for s, z, p in (("l", 34.1, "rca_white"), ("r", 20.1, "rca_red")):
        P.put(
            p,
            f"{a}_{s}",
            (rear(x, "middle of the pin hole", 0.15), rear(z, "middle of the pin hole, above the desk", 0.15)),
            sec,
            f'{nm}, {"left" if s == "l" else "right"}',
            face="rear",
            face_y=Y0,
            label=s.upper(),
            manual_ref="p.11",
        )
GO = photo(
    17.2, "SANGLE", "both posts seen over the rear edge, 16.6 to 17.9; the side drawing has 15.48 with the nut screwed tight", 1.0
)
P.part(
    "ground_post",
    "Phono ground post",
    "terminal",
    dict(dia=rear(12.7, "knurled foot"), protrude=GO),
    dims=dict(
        cap_dia=rear(11.17, "front with the mirror face"),
        collar_dia=s25(9.78, "collar on the wall"),
        neck_dia=s25(9.15, "neck"),
        dimple_dia=rear(0.35, "turning mark in the middle", 0.15),
    ),
    look=dict(type="terminal", style="knurled thumb nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+M25",
        tol=0.6,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [4.89, 0],
                    [4.89, 2.0],
                    [4.58, 2.0],
                    [4.58, 6.9],
                    [6.2, 6.9],
                    [6.35, 7.2],
                    [6.35, 11.3],
                    [6.1, 11.6],
                    [5.75, 11.9],
                    [5.65, 16.1],
                    [5.45, 16.8],
                    [5.0, 17.17],
                    [0.3, 17.2],
                    [0, 17.0],
                ],
                colour="#b9b4aa",
                metal=True,
            )
        ],
    ),
    material="nickel-plated brass",
    colour="#b9b4aa",
    finish="polished nickel, mirror front, fine knurl on the wide ring",
    detail=[
        "A thumb nut on a hub: the wide ring is finely knurled, the front part is smooth with a rounded edge.",
        "The face is a flat mirror with a tiny turning mark in the middle.",
        "A ground wire goes under the wide ring.",
    ],
    refs=[
        ("REAR", "both posts close up"),
        ("SREAR", "both posts, first edition"),
        ("P19208", "nut, hub and screw on their own"),
        ("M7", "places"),
    ],
    build=["Turn the outline.", "Knurl the wide ring with about 60 fine ridges (est)."],
    unknown=["number of ridges"],
)
for i, x in ((1, 59.31), (2, 87.50)):
    P.put(
        "ground_post",
        f"ground.{i}",
        (rear(x, "middle", 0.15), rear(69.27, "middle, above the desk", 0.15)),
        "phono grounds",
        f"Phono ground {i}",
        face="rear",
        face_y=Y0,
        sublabel="PHONO GROUNDS" if i == 1 else None,
        manual_ref="p.11",
    )
P.part(
    "slide_switch",
    "Slide switch in the rear wall",
    "switch",
    dict(
        w=rear(5.0, "slot in the wall", 0.3),
        hgt=rear(2.4, "slot in the wall"),
        protrude=est(0.3, "the white lever ends about level with the wall", 0.6),
    ),
    dims=dict(lever_w=rear(2.3, "white lever"), lever_h=rear(2.3, "white lever"), travel=rear(2.6, "end to end", 0.4)),
    look=dict(type="switch", style="slide", cap_color="#dedcd4"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.3,
        base="face of the rear wall; the lever stands on the right",
        solids=[
            dict(box=[5.0, 2.4, 0.04], colour="#040404"),
            dict(box=[2.3, 2.3, 0.3], at=[1.3, 0, 0], bevel=0.1, colour="#dedcd4"),
        ],
    ),
    material="plastic lever behind a slot in the steel wall",
    colour="#dedcd4",
    finish="matt off-white",
    detail=["Two positions; a pen tip moves it."],
    motion=dict(kind="slide", axis="left and right", travel_mm=rear(2.6, "end to end", 0.4)),
    refs=[("REAR", "five switches close up"), ("M7", "places"), ("SREAR", "the same five"), ("M11", "what they switch")],
    build=["Black slot, white lever block at one end."],
)
for id, x, sec, nm, lab, sub, r in (
    ("input.4_switch", 96.69, "analog in", "Input 4: PH / CD", "PH", "CD", None),
    ("input.3_switch", 81.19, "analog in", "Input 3: PH / CD", "PH", "CD", None),
    ("input.2_switch", 65.66, "analog in", "Input 2: PH / CD", "PH", "CD", None),
    ("input.1_switch", 50.20, "analog in", "Input 1: PH / CD", "PH", "CD", None),
    ("mic.switch", 26.8, "mic input", "Mic input: MIC / LINE", "MIC", "LINE", 180),
):
    P.put(
        "slide_switch",
        id,
        (rear(x, "middle of the slot", 0.2), rear(56.2, "middle of the slot, above the desk", 0.2)),
        sec,
        nm,
        face="rear",
        face_y=Y0,
        label=lab,
        sublabel=sub,
        manual_ref="p.11",
        **({} if r is None else dict(rot_deg=r)),
    )
P.part(
    "power_inlet",
    "Power inlet with rocker switch",
    "socket",
    dict(
        w=rear(33.2, "black frame", 0.3),
        hgt=rear(40.2, "black frame", 0.3),
        protrude=est(2.5, "flange of a snap-in inlet, from its bright edge", 1.0),
    ),
    dims=dict(
        frame_r=rear(1.3, "corners", 0.4),
        well_w=rear(29.6, "switch well"),
        well_h=rear(15.2, "switch well"),
        rocker_w=rear(26.0, "rocker"),
        rocker_h=rear(11.5, "rocker"),
        inlet_w=rear(25.1, "opening for the plug"),
        inlet_h=rear(17.7, "opening for the plug"),
    ),
    look=dict(type="socket", style="iec_c14 with rocker"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-16.6, -20.1, 16.6, 20.1, 1.3),
                holes=[
                    rrect(-14.85, -17.85, 14.75, -2.65, 0.8),
                    [[-12.65, 17.85], [12.45, 17.85], [12.45, 4.6], [8.0, 0.15], [-8.2, 0.15], [-12.65, 4.6]],
                ],
                h=2.5,
            ),
            dict(box=[29.6, 15.2, 0.3], at=[-0.05, -10.25, 0], colour="#060606"),
            dict(box=[25.1, 17.7, 0.3], at=[-0.1, 9.0, 0], colour="#050505"),
            dict(
                pts=[[-13.0, 0.3], [13.0, 0.3], [13.0, 1.2], [0, 2.4], [-13.0, 4.2]],
                d=11.5,
                at=[-1.15 + 1.3, -10.1, 0],
                colour="#111112",
            ),
        ]
        + [
            dict(box=[2.0, 4.0, 1.6], at=[a, b, 0.3], colour="#b9b6ae", metal=True)
            for a, b in ((0.25, 6.15), (-6.05, 9.65), (7.75, 9.55))
        ],
    ),
    material="black plastic",
    colour="#0e0e0f",
    finish="satin black; white O and I on the rocker",
    detail=[
        "Rocker on top: O left and I right as you look at it.",
        "Three-pin inlet below with two cut upper corners, earth pin on top in the middle.",
        "The drawing shows it 30.48 x 36.58; the photo is 9 percent larger and right.",
    ],
    refs=[
        ("REAR", "frame, rocker, pins"),
        ("SREAR", "the same from the first edition"),
        ("P19071", "PLUG IEC PWR 250V 10A PNL SWITCH"),
        ("M7", "place"),
    ],
    build=["Frame with two openings.", "Tilted rocker in the upper one, three flat pins in the lower one."],
    standard="IEC 60320 C14 inlet",
    unknown=["how far the frame stands out"],
)
P.put(
    "power_inlet",
    "power.inlet",
    (rear(221.65, "middle of the frame", 0.2), rear(32.15, "middle of the frame, above the desk", 0.2)),
    "power",
    "Power inlet and switch",
    face="rear",
    face_y=Y0,
    sublabel="100-240V~50/60 Hz 15 WATTS",
    manual_ref="p.11",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=rear(11.3, "plated shell"),
        hgt=rear(11.0, "plated shell"),
        protrude=est(0.6, "the shell ends about level with the wall", 0.6),
    ),
    dims=dict(
        opening_w=rear(8.6, "dark opening", 0.3),
        opening_h=rear(7.8, "dark opening", 0.3),
        tongue_w=rear(5.7, "orange tongue", 0.3),
        tongue_h=rear(3.2, "orange tongue", 0.3),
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
                xy=rrect(-5.65, -5.5, 5.65, 5.5, 0.3, 2),
                holes=[[[-4.3, 3.9], [4.3, 3.9], [4.3, -1.9], [2.3, -3.9], [-2.3, -3.9], [-4.3, -1.9]]],
                h=0.6,
                colour="#a59d90",
                metal=True,
            ),
            dict(box=[8.6, 7.8, 0.05], colour="#3a1210"),
            dict(box=[5.7, 3.2, 0.5], colour="#d9812a"),
        ],
    ),
    material="plated steel shell, coloured plastic inside",
    colour="#a59d90",
    finish="dull nickel, dark red inside with an orange tongue",
    refs=[("REAR", "socket close up"), ("M7", "place"), ("SREAR", "the same from the first edition")],
    build=["Shell with the usual type B opening, two upper corners cut.", "Dark red floor, orange tongue in the middle."],
    standard="USB type B",
)
P.put(
    "usb_b",
    "usb.port",
    (rear(195.75, "middle of the shell", 0.2), rear(19.3, "middle of the shell, above the desk", 0.2)),
    "usb",
    "USB",
    face="rear",
    face_y=Y0,
    label="USB",
    manual_ref="p.11",
)
P.part(
    "usb_led",
    "USB light, 3 mm",
    "led",
    dict(dia=rear(3.0, "clear dome", 0.3), protrude=est(1.2, "dome of a usual 3 mm light", 0.6)),
    look=dict(type="lamp"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="REAR",
        tol=0.4,
        base="face of the rear wall",
        rz=[[0, 0], [1.5, 0], [1.4, 0.55], [1.05, 0.95], [0.5, 1.15], [0, 1.2]],
    ),
    light=dict(colour="#3f6bff"),
    material="clear epoxy",
    colour="#c9ced6",
    finish="clear dome",
    refs=[("REAR", "beside the USB socket"), ("M7", "place")],
    build=["Clear dome."],
    unknown=["colour of the light: not seen lit"],
)
P.put(
    "usb_led",
    "usb.led",
    (rear(185.9, "middle", 0.3), rear(15.5, "middle, above the desk", 0.3)),
    "usb",
    "USB light",
    face="rear",
    face_y=Y0,
    light="#3f6bff",
)
P.part(
    "mic_combo",
    "Mic input: XLR and 1/4 in combination socket",
    "socket",
    dict(dia=rear(23.4, "black ring as seen", 0.3), protrude=rear(5.3, "front of the ring", 0.8)),
    dims=dict(
        opening_dia=rear(20.6, "opening", 0.3),
        inner_dia=rear(15.5, "inner face with the 1/4 in hole", 0.4),
        tab_w=rear(10.3, "metal PUSH tab", 0.4),
        tab_h=rear(5.8, "metal PUSH tab", 0.4),
        tab_above_middle=rear(14.2, "middle of the tab over the middle of the socket", 0.4),
        tab_out=rear(10, "how far it stands out", 3),
        tab_neck_w=rear(4.8, "neck under the tab", 0.4),
    ),
    look=dict(type="socket", style="xlr_combo"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        base="face of the rear wall",
        solids=[
            dict(rz=[[10.3, 0], [11.7, 0], [11.7, 4.7], [11.2, 5.3], [10.3, 5.3], [10.3, 0]], colour="#111112"),
            dict(cyl=[20.6, 0.5], colour="#060606"),
            dict(cyl=[15.5, 1.4], at=[0, 0, 0.5], colour="#161617"),
            dict(cyl=[6.5, 0.2], at=[0, 0, 1.85], colour="#020202"),
        ]
        + [dict(cyl=[2.6, 0.15], at=[R2(a), R2(b), 1.88], colour="#020202") for a, b in ((-5.4, -2.2), (5.4, -2.2), (0, 5.8))]
        + [
            dict(box=[4.8, 5.0, 1.2], at=[0.1, -11.2, 5.3], colour="#a7a49c", metal=True),
            dict(box=[10.3, 5.8, 1.2], at=[0.1, -14.2, 7.0], bevel=0.3, colour="#a7a49c", metal=True),
        ],
    ),
    material="black plastic with a steel lever",
    colour="#111112",
    finish="satin black, bright steel tab with the word PUSH",
    detail=["The steel tab over the ring opens the lock of the XLR plug.", "Three XLR holes round the 1/4 in hole."],
    refs=[
        ("REAR", "socket and tab close up"),
        ("M7", "place"),
        ("SREAR", "the same from the first edition"),
        ("M11", "XLR and TRS combination jack"),
    ],
    build=["Ring, sunk black face with three pin holes and the jack hole.", "Steel tab on a neck above it."],
    unknown=["pin places are the standard ones of such a socket, not measured"],
)
P.put(
    "mic_combo",
    "mic.input",
    (rear(30.0, "middle of the ring", 0.2), rear(28.6, "middle of the ring, above the desk", 0.2)),
    "mic input",
    "Mic input, XLR or 1/4 in",
    face="rear",
    face_y=Y0,
    label="MIC INPUT",
    manual_ref="p.11",
)
P.part(
    "wall_screw",
    "Pan head screw in the rear wall",
    "screw",
    dict(dia=rear(5.0, "head", 0.3), h=est(9.6, "head 1.7 and thread 5/16 in", 0.6)),
    dims=dict(
        head_h=est(1.7, "usual for this pan head", 0.3),
        thread_dia=pub(2.9, "P11952", "M2.9 in the part name"),
        thread_len=pub(7.94, "P11952", "5/16 in in the part name"),
        cross_w=rear(2.6, "cross", 0.3),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.3,
        base="tip of the thread, 7.94 inside the wall",
        solids=[
            dict(rz=[[0, 0], [1.0, 0.6], [1.45, 1.6], [1.45, 7.94], [2.5, 7.94], [2.5, 8.7], [2.1, 9.35], [1.2, 9.6], [0, 9.64]])
        ]
        + CROSS(2.6, 0.7, 9.7, 1.2),
    ),
    material="steel, black zinc",
    colour="#141416",
    finish="satin black, cross recess",
    detail=["The three between the RCA sockets and the two of the mic socket look a little smaller: head 4.5 to 4.6."],
    refs=[("REAR", "seven screws"), ("P11952", "SCREW STP M2.9x5/16in SPPH BZ"), ("M7", "places")],
    build=["Turn the head, cut the cross."],
)
for i, (x, z, w) in enumerate(
    (
        (108.6, 58.4, "wall"),
        (38.2, 58.0, "wall"),
        (150.5, 26.4, "session sockets"),
        (87.0, 26.6, "input sockets"),
        (58.5, 26.6, "input sockets"),
        (39.9, 40.2, "mic socket"),
        (20.1, 17.0, "mic socket"),
    ),
    1,
):
    P.place("wall_screw", f"rear_screw_{i}", rear(x, w, 0.2), Y0 + 7.94, rear(z, w, 0.2), face="rear", rot=(23 * i) % 90, note=w)

# ---- front wall: sockets ---------------------------------------------------------------------------------------------------
P.part(
    "phones_quarter",
    "Headphones socket 1/4 in, thread",
    "socket",
    dict(dia=f15(9.93, "thread"), protrude=s25(6.35, "stands level with the front edge of the panel", 0.4)),
    dims=dict(hole_dia=f15(6.6, "hole"), depth_inside=est(30, "usual for a 1/4 in jack", 4)),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M15",
        tol=0.3,
        base="face of the front plate",
        solids=[
            dict(
                rz=[[3.3, -1], [4.96, -1], [4.96, 5.9], [4.6, 6.35], [3.6, 6.35], [3.3, 6.0], [3.3, -1]],
                colour="#b9b6ae",
                metal=True,
            ),
            dict(cyl=[6.6, 0.5], at=[0, 0, 3.0], colour="#030303"),
        ],
    ),
    material="nickel-plated brass",
    colour="#b9b6ae",
    finish="polished nickel",
    refs=[
        ("M15", "place, thread and hole"),
        ("M25", "stand-out seen from the end"),
        ("P19705", "JACK 1/4in PHONE, stereo, with thread"),
    ],
    build=["Turn the thread tube, black inside."],
    unknown=["no photo of the front was found"],
)
P.part(
    "phones_nut",
    "Nut and washer of the 1/4 in headphones socket",
    "other",
    dict(
        w=f15(15.11, "across the corners"),
        hgt=f15(13.09, "across the flats"),
        protrude=est(2.8, "washer 0.51 and a nut of the usual height", 0.7),
    ),
    dims=dict(
        washer_dia=f15(16.0, "drawn; the washer 20191 in the parts list is 14.0"),
        washer_h=pub(0.51, "P20191", "0.02 in in the part name"),
        hole_dia=f15(9.93, "thread, 3/8 in nut 681"),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M15",
        tol=0.4,
        base="face of the front plate",
        solids=[
            dict(xy=circle(0, 0, 16.0, 40), holes=[circle(0, 0, 9.93, 30)], h=0.51, colour="#a9a69e", metal=True),
            dict(
                xy=[[7.55, 0], [3.78, 6.545], [-3.78, 6.545], [-7.55, 0], [-3.78, -6.545], [3.78, -6.545]],
                holes=[circle(0, 0, 9.93, 30)],
                h=2.3,
                at=[0, 0, 0.51],
                colour="#bdbab2",
                metal=True,
            ),
        ],
    ),
    material="nickel-plated steel",
    colour="#bdbab2",
    finish="bright nickel (drawn light)",
    refs=[("M15", "hexagon and washer"), ("P681", "NUT HEX 3/8in DECOR"), ("P20191", "WASHER FLAT 0.551 x 0.357 x 0.02in")],
    build=["Washer, then the hexagon with two corners left and right."],
    unknown=["colour: the drawing shows it light, like nickel"],
)
P.put(
    "phones_quarter",
    "phones.jack_quarter",
    (f15(205.10, "F43"), f15(30.00, "F43, above the desk")),
    "phones",
    "Headphones 1/4 in",
    face="front",
    face_y=Y1,
    label="HEADPHONES",
    manual_ref="p.15",
)
P.place("phones_nut", "phones.jack_quarter.nut", f15(205.10), Y1, f15(30.00), face="front")
P.part(
    "phones_mini",
    "Headphones socket 3.5 mm",
    "socket",
    dict(dia=f15(6.73, "black ring in the plate"), protrude=est(0.4, "the barrel ends about level with the plate", 0.5)),
    dims=dict(barrel_dia=f15(5.53, "metal barrel"), hole_dia=f15(3.48, "hole")),
    look=dict(type="socket", style="jack_3.5"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M15",
        tol=0.3,
        base="face of the front plate",
        solids=[
            dict(rz=[[2.77, 0], [3.365, 0], [3.365, 0.2], [2.77, 0.2], [2.77, 0]], colour="#0a0a0b"),
            dict(rz=[[1.74, -1], [2.77, -1], [2.77, 0.3], [2.6, 0.4], [1.74, 0.4], [1.74, -1]], colour="#b9b6ae", metal=True),
            dict(cyl=[3.48, 0.3], at=[0, 0, -0.9], colour="#030303"),
        ],
    ),
    material="nickel-plated barrel in black plastic",
    colour="#b9b6ae",
    finish="polished nickel",
    refs=[("M15", "three circles"), ("P16924", "JACK 3.5mm PHONE ST with shield")],
    build=["Black ring, metal barrel, black hole."],
    unknown=["no photo of the front was found"],
)
P.put(
    "phones_mini",
    "phones.jack_mini",
    (f15(184.28, "F42"), f15(24.00, "F42, above the desk")),
    "phones",
    "Headphones 3.5 mm",
    face="front",
    face_y=Y1,
    label="HEADPHONES",
    manual_ref="p.15",
)
P.part(
    "front_screw",
    "Screw beside the 3.5 mm socket",
    "screw",
    dict(dia=f15(5.0, "soft drawn disc", 0.6), h=est(6.0, "length is not visible", 2)),
    dims=dict(cross_w=f15(2.53, "F62"), head_h=est(1.7, "usual for this pan head", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M15",
        tol=0.4,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.45, 0.5], [1.45, 4.3], [2.5, 4.3], [2.5, 5.0], [2.1, 5.7], [1.2, 5.97], [0, 6.0]])]
        + CROSS(2.5, 0.7, 6.0, 1.1),
    ),
    material="steel, black zinc",
    colour="#141416",
    finish="satin black, cross recess",
    refs=[("M15", "cross and disc"), ("P11952", "the pan head screw of the parts list")],
    build=["Turn the head, cut the cross."],
    unknown=["screw type and length"],
)
P.place("front_screw", "front_screw", f15(192.91, "F62"), Y1 - 4.3, f15(23.83, "F62, above the desk"), face="front", rot=20)

# ---- printing on the top ---------------------------------------------------------------------------------------------------
WHITE, GREY, DARK, DECK, FIELD = "#d9dfdc", "#9fa1a4", "#2c2d2e", "#303232", "#353638"
for i, c, r in [("F6", DARK, 10.16), ("F58", DECK, 5.0), ("F59", DECK, 5.0)] + [
    (i, FIELD, 2.56) for i in ("F2", "F3", "F4", "F5")
]:
    P.print("printed_fill", T[i].rect, "M10", color=c, corner_r=r, color_src="TOP")
P.print(
    "recess", [0, 178.31, 254, 179.32], "M10", corner_r=0, what="gap between the two decor plates, open down to the base panel"
)
words = json.load(open(f"{RAW}/work/top10.json"))["text"]
for q in words:
    c = 0.716 * q["size_mm"]
    small = q["size_mm"] < 3 and q["text"] != "THRU"
    P.print(
        "printed_text",
        [q["x"] - q["w"] / 2, q["y"] - c / 2, q["x"] + q["w"] / 2, q["y"] + c / 2],
        "M10",
        text=q["text"],
        size_mm=R2(c),
        text_size=q["size_mm"],
        color=GREY if small else WHITE,
        font="bold condensed sans (drawn in Trade Gothic Bold Condensed 20)",
    )
for i in "F40 F41 F42 F154 F155 F156 F157".split():
    q = T[i]
    P.print(
        "printed_line",
        [q.x0, q.y0, q.x1, q.y1],
        "M10",
        points=[[R2(q.x0), R2(q.y0)], [R2(q.x1), R2(q.y1)]],
        line_mm=0.35,
        color=GREY,
    )
for pts in (
    [[134.62, 127], [159.76, 127], [159.76, 130.05]],
    [[94.23, 130.05], [94.23, 127], [119.38, 127]],
    [[131.82, 152.15], [159.76, 152.15], [159.76, 155.2]],
    [[94.23, 155.2], [94.23, 152.15], [122.17, 152.15]],
):
    P.print(
        "printed_line",
        [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
        "M10",
        points=pts,
        line_mm=0.35,
        color=GREY,
    )
ticks = [
    q
    for q in json.load(open(f"{RAW}/work/top10.json"))["features"]
    if q["kind"] == "line" and abs(q["h"] - 2.54) < 0.05 and q["w"] < 0.05 and q["y"] < 170
]
for q in ticks:
    P.print(
        "printed_line",
        [q["x0"], q["y0"], q["x1"], q["y1"]],
        "M10",
        points=[[q["x0"], q["y0"]], [q["x1"], q["y1"]]],
        line_mm=0.35,
        color=GREY,
        what="12 o'clock mark of a knob",
    )
dots = [
    [q["x"], q["y"]]
    for q in json.load(open(f"{RAW}/work/top10.json"))["features"]
    if abs(q["w"] - 0.76) < 0.02 and abs(q["h"] - 0.76) < 0.02 and q["y"] < 170
]
P.print(
    "printed_dots",
    [min(p[0] for p in dots), min(p[1] for p in dots), max(p[0] for p in dots), max(p[1] for p in dots)],
    "M10",
    points=dots,
    dot_mm=0.76,
    color=GREY,
)
USBS = [
    [76.55, 14.69, 82.9, 17.64],
    [186.28, 14.69, 192.63, 17.64],
    [28.99, 125.53, 35.34, 128.47],
    [151.68, 139.5, 158.03, 142.45],
    [109.51, 164.65, 115.86, 167.59],
]
for r in USBS:
    P.print("printed_icon", r, "M10", icon="usb trident", color=WHITE)
for x in (72.14, 181.86):
    P.print(
        "printed_line",
        [x - 1.47, 159.51, x + 1.47, 162.05],
        "M10",
        points=[[x - 1.47, 159.7], [x + 1.47, 159.7], [x, 161.9], [x - 1.47, 159.7]],
        line_mm=0.4,
        color=WHITE,
        what="small filled triangle that points to the player",
    )
P.brand([38.5, 303.0, 70.5, 310.6], "M10", "partner logo zone, left")
P.brand([174.7, 303.3, 196.2, 311.1], "M10", "maker logo zone, right")
P.print(
    "printed_text",
    [198.8, 304.6, 224.1, 309.9],
    "M10",
    text="SIXTY-ONE",
    size_mm=5.3,
    text_size=7.4,
    color=WHITE,
    what="model name beside the maker logo; leave it out or use a neutral name",
)

# ---- printing on the rear and the front ------------------------------------------------------------------------------------
RW = "#cfd3d1"


def wall(text, x0, x1, z0, z1):
    P.print(
        "printed_text",
        [x0, z0, x1, z1],
        "REAR",
        face="rear",
        text=text,
        size_mm=R2(z1 - z0),
        text_size=R2((z1 - z0) / 0.716),
        color=RW,
    )


for q in (
    ("SIXTY-ONE", 165.0, 199.5, 66.8, 73.7),
    ("100-240V~50/60 Hz 15 WATTS", 205.0, 237.1, 53.1, 55.1),
    ("USB", 192.8, 199.5, 48.8, 51.7),
    ("MAIN OUT", 165.6, 182.3, 48.8, 51.8),
    ("SESSION", 143.4, 157.8, 48.8, 51.8),
    ("FLEXFX LOOP", 107.7, 130.3, 48.8, 51.8),
    ("ANALOG INPUT SELECT", 54.0, 92.9, 48.8, 51.8),
    ("MIC INPUT", 20.9, 39.4, 48.8, 51.8),
    ("L", 180.9, 181.8, 43.3, 45.9),
    ("R", 180.5, 181.7, 23.9, 26.4),
    ("OUT", 155.5, 159.8, 39.8, 42.3),
    ("IN", 142.5, 144.7, 39.8, 42.3),
    ("L", 150.0, 151.1, 32.4, 34.9),
    ("R", 149.9, 151.2, 18.2, 20.6),
    ("L", 118.5, 119.6, 43.3, 45.8),
    ("R", 118.4, 119.9, 23.9, 26.4),
    ("RETURN", 122.9, 131.6, 28.6, 31.0),
    ("SEND", 108.1, 114.0, 28.6, 31.0),
    ("4", 93.6, 95.6, 41.5, 44.5),
    ("3", 79.6, 81.5, 41.5, 44.5),
    ("2", 65.4, 67.3, 41.5, 44.5),
    ("1", 51.75, 53.0, 41.5, 44.5),
    ("L", 87.1, 88.2, 32.4, 34.9),
    ("L", 58.8, 59.9, 32.4, 34.9),
    ("R", 86.9, 88.4, 18.2, 20.6),
    ("R", 58.8, 60.2, 18.2, 20.6),
    ("4", 95.7, 97.7, 58.7, 61.7),
    ("3", 80.2, 82.1, 58.7, 61.7),
    ("2", 64.7, 66.6, 58.7, 61.7),
    ("1", 49.5, 50.8, 58.7, 61.7),
    ("PH", 100.3, 103.2, 55.1, 57.3),
    ("PH", 84.8, 87.7, 55.1, 57.3),
    ("PH", 69.2, 72.2, 55.1, 57.3),
    ("PH", 53.7, 56.6, 55.1, 57.3),
    ("CD", 90.0, 93.0, 55.1, 57.3),
    ("CD", 74.5, 77.5, 55.1, 57.3),
    ("CD", 59.0, 62.0, 55.1, 57.3),
    ("CD", 43.4, 46.5, 55.1, 57.3),
    ("MIC", 30.3, 34.6, 55.1, 57.3),
    ("LINE", 18.0, 23.2, 55.1, 57.3),
    ("PHONO", 69.4, 77.3, 70.9, 73.4),
    ("GROUNDS", 67.9, 78.7, 67.2, 69.8),
    ("ACN 001", 106.6, 113.8, 65.7, 67.6),
    ("345 482", 106.7, 113.8, 62.7, 64.7),
):
    wall(*q)
for x in (182.55, 165.2, 136.0, 102.3, 44.65):
    P.print("printed_line", [x, 12.8, x, 46.8], "REAR", face="rear", points=[[x, 12.8], [x, 46.8]], line_mm=0.45, color=RW)
for x in (204.35, 203.2):
    P.print("printed_line", [x, 65.0, x, 75.4], "REAR", face="rear", points=[[x, 65.0], [x, 75.4]], line_mm=0.4, color=RW)
P.print("printed_icon", [192.2, 28.7, 200.0, 32.3], "REAR", face="rear", icon="usb trident", color=RW)
P.brand([208.0, 65.0, 237.3, 75.3], "REAR", "maker logo zone", face="rear")
P.brand([16.5, 75.0, 28.0, 76.9], "REAR", "maker name in small letters", face="rear")
P.brand([106.4, 60.0, 133.0, 82.7], "REAR", "approval marks (CSA, CE, crossed bin, C-tick): leave blank", face="rear")
P.print(
    "printed_text",
    [191.265, 45.71, 208.115, 48.23],
    "M15",
    face="front",
    text="HEADPHONES",
    size_mm=2.53,
    text_size=3.53,
    color=WHITE,
)
for i in ("F44", "F45"):
    q = FF[i]
    pts = [[R2(a), R2(b + 6.35)] for a, b in simplify([[p[0], p[1]] for p in q.pts], 0.03)]
    P.print(
        "printed_line",
        [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
        "M15",
        face="front",
        points=pts,
        line_mm=0.35,
        color=WHITE,
    )
P.brand([44.27, 41.62, 72.97, 51.86], "M15", "maker logo zone", face="front")

# ---- checks ----------------------------------------------------------------------------------------------------------------
P.check("drawn width of the panel against the published width", T["F0"].w, 254.0, "SPEC", 0.5)
P.check("drawn depth of the panel against the published depth", T["F0"].h, 337.82, "SPEC", 0.5)
P.check("desk to the knob pointers in the side drawing against its own label 4.2 in", 105.94, 106.68, "SPEC", 1.0)
P.check("case height with panel: side drawing against its own label 3.25 in", 81.91, 82.55, "M25", 1.0)
P.check("knob pointer over the panel: rear photo (solved camera) against the side drawing", 16.93, 17.04, "REAR", 1.0)
P.check("case width: rear photo against the drawing", 229.4, 228.6, "REAR", 0.6)


# ---- each piece on its own: the spare part shop's pictures (numbers and names are RANE's) --------------------------------------
def spare(parts, n, shows, k=0):
    P.spare(parts, n, SHOP[n]["pics"][k], SHOP[n]["page"], shows)


spare("ground_post", "19208", "thumb nut, hub and screw")
spare("power_inlet", "19071", "inlet with rocker switch")
spare(["rca_white", "rca_red"], "12058", "one gold socket")
spare("foot", "17540", "the foot")
spare("panel_screw", "20259", "the flat head screw")
spare("fader_cap", "20930", "the cap")
spare("fader_cap", "22034-R", "the carrier with the blade the cap sits on (aluminium version)")
spare("fader_cap", "20641-A", "the whole magnetic fader: board, two rods, end blocks, carrier")
spare("fader_cap", "20641-A", "the same from another side", 1)
spare("fader_cap", "17380", "end block of the fader")
spare("fader_cap", "17375", "screw that holds the fader")
spare("joystick", "19637", "the cap")
spare("joystick", "15527", "the joystick switch with its brass stick")
spare("foam_washer", "8957", "the foam ring")
spare("key", "21699", "white key with its hinge arm")
spare("key", "21006", "the clear key")
spare("knob_large", "20162", "blue core, large grip")
spare("knob_medium", "20161", "light grey core, medium grip")
spare("knob_small", "20160", "mid grey core, small grip")
spare("knob_source", "19563", "oval knob")
spare(["knob_small", "knob_medium", "knob_large"], "18572-R", "the pot under the knob: threaded neck, 6 mm split D shaft")
spare(["slider_lever", "slider_lever_marked"], "19595", "the slide pot, black lever")
spare(["slider_lever", "slider_lever_marked"], "19595", "the same from below", 1)

P.gaps = [
    "No picture of the bottom was found: its screws, openings and the places of the labels are not known. Label sizes from the part names: FCC 3.50 x 0.9375 in (21064), UL caution 3.25 x 0.875 in (21994), ground 1.125 x 4 in (21229), RoHS E 1/2 in round (21431), Prop 65 (21823), altitude (21682), date code (21432).",
    "No photo of the front was found: it comes from the maker's vector drawing alone (places, sizes, printing); colours there are taken over from the rear.",
    "No picture of the inside of a whole unit was found; the parts shop shows the fader, pots, switches and the joystick on their own.",
    "Left and right end: the left one is seen only on the angled Serato photo (plain, no vents), the right one only in the side drawing (six vents); no picture straight on the left or the right was found.",
    "How far the 1/4 in, RCA and ground sockets stand out is known to about 1 mm: the drawing and the photo differ by 2 to 3 mm.",
    "The depth of keys, lights and panel screws under the surface is known to 0.3 or 0.4 mm: it comes from their shift across the maker photo.",
    "Two editions exist, see identity.editions; the packet is the later one.",
]
P.brief = dict(
    summary="Two-channel battle mixer: a flat dark grey steel panel, 254 x 338 mm, that stands over a black folded steel case on all four sides, 21 soft knobs in three sizes, two oval selectors, two joysticks, 15 lit keys, 40 round lights, three magnetic faders and four small sliders.",
    start_from="RANE SIXTY-TWO and TTM57mkII packets of the same batch: same knobs (20160, 20161, 20162, 19563), same keys (21006), same fader cap (20930), same joystick (19637) and light pipes.",
    new_shapes=[
        "Panel in three layers: steel base with four open side slots, two decor plates with a 1 mm gap, printed film on top.",
        "Overhang of the panel: 12.7 mm left and right, 6.35 mm front and rear.",
        "Knob with a coloured core: flared skirt, disc and ridged pointer in one colour, black ribbed grip between.",
        "Oval selector knob with scooped flanks and a groove as pointer.",
        "Fader cap: long saddle with white lines on the top and on both ends, on a visible metal blade.",
        "Bare slide pot levers in the slots, no caps.",
    ],
)
P.play = [
    "SOURCE: picks one of two analog inputs or one of two USB channels per deck.",
    "LEVEL, PAN, HIGH, MID, LOW, FILTER: per deck; MIC and USB AUX have their own LEVEL, the mic also HIGH and LOW.",
    "FLEXFX keys send mic, aux, deck 1 or deck 2 to the effect loop; ANALOG INSERT and INSERT switch the outside and the USB effect in; DRY / WET mixes it.",
    "Joysticks cut the deck while they are pushed any way.",
    "CUE keys choose what the phones hear; PAN fades from cue to main; SPLIT CUE puts cue left and main right.",
    "CHANNEL SWAP changes the two faders over; REVERSE turns a fader round; CONTOUR sets its curve.",
    "Channel faders and crossfader are magnetic and need no contact.",
]
for src, f, note in (("TOP", "flat", ""),):
    if os.path.exists(f"{RAW}/work/{f}.json"):
        P.flat_file(src, f"work/{f}.json", note=note)
for k, f in (("TOP", "top"), ("REAR", "rear"), ("SANGLE", "angle"), ("SFLAT", "sflat"), ("SHERO", "hero")):
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
