"""Vestax PMC-05Pro IV packet.  Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Plan, front and rear: the line drawings in the maker's manual (pages 5, 6, 7); three straight photos of a real unit laid onto them fit to 0.1 mm.
The manual draws the red edition, so every word, the fader scales and the front screws come from the photos of the black unit."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from quick import borrow, sockets, paint, see, ink, rings, Photo

ID = "vestax-pmc-05pro-iv"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
f2 = lambda v: round(float(v), 2)

# ==== 1. SOURCES
M = "manual/ve-pmc-05pro-iv-manual-pdf.pdf"
P.source("M5", M, page=5, title="PMC-05Pro IV owner's manual p.5: line drawing from above", tag="drw", tol=0.2)
P.source("M6", M, page=6, title="PMC-05Pro IV owner's manual p.6: line drawing of the front", tag="drw", tol=0.2)
P.source("M7", M, page=7, title="PMC-05Pro IV owner's manual p.7: line drawing of the rear", tag="drw", tol=0.2)
P.source("M13", M, page=13, title="PMC-05Pro IV owner's manual p.13: taking the fader plate off")
P.source(
    "DF",
    url="https://www.deejayforum.de/threads/vestax-pmc-05-pro-iv-battlemixer-mit-midi-und-vielen-anschluessen.5378460/",
    title="Product data typed by a user: 263 x 105 x 330 mm, 4.5 kg",
    kind="page",
)
DW, BO = "photo/djworx_vestax-pmc-05-pro-iv-mixer_", "photo/bonedo_"
for k, n, t in (
    ("TOP", "7704935536_o-scaled", "straight from above"),
    ("FRONT", "7704927718_o-scaled", "straight from the front"),
    ("REAR", "7704926024_o-scaled", "straight from the rear"),
    ("ANG", "7704924926_o-scaled", "from the front right above, lit"),
    ("REARL", "7704942880_o-scaled", "rear, left half"),
    ("REARR", "7704945044_o-scaled", "rear, right half"),
    ("RED", "7704938602_o-scaled", "keys lit red, transform switch"),
    ("BLUE", "7704940896_o-scaled", "keys lit blue"),
    ("REARA", "7704929528_o-scaled", "rear from above"),
    ("METER", "7704936888_o-scaled", "meter lit"),
    ("CORNER", "7704934622_o-scaled", "front left corner"),
    ("EDGE", "7704933202_o-scaled", "along the top"),
):
    P.source(k, DW + n + ".jpg", title="Real black unit, djworx review: " + t, tag="photo", tol=0.5)
for k, n, t in (
    ("INSIDE", "05_pro_IV_2-1", "fader plate off, fader units"),
    ("TRANS", "05_pro_IV_29", "transform switch, close"),
    ("CF", "05_pro_IV_23", "crossfader cap"),
    ("FR27", "05_pro_IV_27", "front from above"),
    ("EFF", "05_pro_IV_38", "effect part"),
    ("WHOLE", "05_pro_IV_9", "whole unit"),
    ("HANDLE", "DSC02036", "front right corner, handle"),
):
    P.source(k, f"photo/djworx_{n}.jpg", title="Real black unit, djworx: " + t, tag="photo", tol=0.8)
for k, n, t in (
    ("B_EQ", "Vestax_PMC_05_Equalizer-2048x1362", "knobs, close"),
    ("B_TR", "transformers-2048x1205", "faders and transform switches, low view"),
    ("B_FR", "Curve_Controls-2048x1205", "front knobs, levers and handles"),
    ("B_MIDI", "MIDI_closeup-2048x1205", "keys and scroll knob"),
    ("B_LEFT", "Produktfoto__2_", "whole unit with its left end"),
    ("B_MIC", "Mikrofonsektion-2048x1205", "input part"),
    ("B_PHONES", "vorhoere-2048x1362", "headphone sliders"),
    ("B_FRONT", "Vestax_PMC_05_Frontpanel-2048x1362", "whole unit from the front"),
):
    P.source(k, BO + n + ".jpg", title="Real black unit, bonedo test: " + t, tag="photo", tol=0.8)
T, F, R = P.drawing("work/top.json", "M5"), P.drawing("work/front.json", "M6"), P.drawing("work/rear.json", "M7")
dt = lambda v, how="read on the drawing", tol=0.2: drw(f2(v), "M5", how, tol)
df = lambda v, how="read on the drawing", tol=0.2: drw(f2(v), "M6", how, tol)
db = lambda v, how="read on the drawing", tol=0.2: drw(f2(v), "M7", how, tol)
ph = lambda v, src="TOP", how="read on the photo", tol=0.4: photo(f2(v), src, how, tol)
es = est
WHT, RED, MET = "#f2f2f2", "#d01c24", "#c9cacd"

# ==== 2. WHAT IT IS
FOOT = 2.9
CASE_H = 81.1
HS = FOOT + 82.74
HP = 1.0
H_ = f2(HS + HP)
W, D, H = (
    pub(263, "DF"),
    dt(342.4, "silver top when its width is 263"),
    df(H_, "feet 2.9 (photo), case and silver top 82.7 (drawing), black plate 1.0", 0.6),
)
P.identity = dict(
    brand="Vestax",
    model="PMC-05Pro IV",
    maker="Vestax Corporation",
    category="mixer",
    mixer_channels=2,
    year_released=ph(2010, "WHOLE", "shown at NAMM in January 2010", 0),
    status="discontinued",
    naming='Show as "in the style of a two-channel battle mixer with MIDI keys"; never as the maker\'s product.',
    colours=["black", "red edition with other printing"],
)
P.body(
    W,
    D,
    H,
    ph(FOOT, "FRONT", "gap under the case", 0.4),
    corner_r=dt(3.0, "corner of the silver top", 0.5),
    published=dict(
        width_mm=W,
        depth_mm=pub(330, "DF", "this is the case without the overhanging top: the drawing and the photos give 342 for the top"),
        height_mm=pub(105, "DF"),
        weight_kg=pub(4.5, "DF"),
    ),
    feet=dict(count=4, dia_mm=None, centres_mm=None),
    engine=dict(
        body_color="#141416", face_color="#0c0c0d", top_color="#0c0c0d", legend_color=WHT, top_roughness=0.15, top_metalness=0.1
    ),
)
P.materials = [
    dict(
        part="silver top",
        material="steel or aluminium (est)",
        finish="silver paint with a fine grain",
        color="#b4b6b9",
        src="CORNER",
    ),
    dict(
        part="black plates",
        material="printed plate under gloss lacquer",
        finish="mirror gloss black with a fine pattern of dots",
        color="#0c0c0d",
        src="B_TR",
    ),
    dict(part="case", material="sheet steel", finish="satin black front and rear, dark grey ends", color="#141416", src="FRONT"),
]
P.specs = dict(
    power="AC adapter, AC 12 V 1.2 A",
    weight_kg=4.5,
    faders="input faders and crossfader 45 mm, headphone sliders 20 mm",
    midi="USB, keys light blue or red by layer",
)
P.io = [
    dict(panel="rear", what="RCA phono, line, to box, from box", count=16),
    dict(panel="rear", what="LINE 7 RCA", count=2),
    dict(panel="rear", what="MIC combo socket", count=1),
    dict(panel="rear", what="MASTER XLR", count=2),
    dict(panel="rear", what="BOOTH 6.35 mm", count=2),
    dict(panel="rear", what="AUX, SEND, RTN RCA", count=6),
    dict(panel="rear", what="GND", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="AC in", count=1),
    dict(panel="front", what="PHONES 6.35 and 3.5 mm", count=2),
]
P.check("fader travel between the end marks of the drawing (published 45)", 44.7, 45, "DF", 0.6)
P.check("barrel of an RCA socket on the rear drawing (standard 8.3)", 8.44, 8.3, "DF", 0.3)
P.check("case width, front drawing against the front photo", 251.8, 250.7, "FRONT", 1.5)
CX, CY = 131.5, 171.2
EX = 5.6  # the case starts 5.6 mm in from the edge of the silver top
CY0, CY1 = 6.2, 336.2  # rear and front wall of the case: 330 deep

# ==== 3. CASE
A1, A2, B1, B2 = T["F3"], None, T["F144"], None
lip = [
    (0.0, 0),
    (0.9, -0.06),
    (3.0, -0.55),
    (5.0, -1.75),
    (6.1, -2.9),
    (6.5, -3.35),
]  # the end of the silver top, from the front drawing (enlarged): x outwards from the start of the bend, height of the upper face
up = [[f2(CX - 6.5 + a), b] for a, b in lip]
lo = [[f2(CX - 1.55 - 0.0), -4.72], [f2(CX - 2.9), -3.1], [f2(CX - 4.6), -2.05], [f2(CX - 6.5), -1.55]]
sec = up + lo
SEC = [[-x, z] for x, z in sec][::-1]
SEC = [[x, f2(z + 4.72)] for x, z in sec + SEC]
P.part(
    "silver_top",
    "Silver top with bent ends",
    "chassis",
    dict(w=W, d=D, h=df(4.72, "from the bent edge to the upper face")),
    dims=dict(sheet=df(1.5, "sheet", 0.2)),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        solids=[dict(pts=SEC, d=342.4), dict(box=[236, 326, 30], at=[0, -0.5, -12], cut=True)],
        base="lower edge of the bent ends",
        c="drw",
        src="M6",
        tol=0.3,
    ),
    material="steel or aluminium (est)",
    colour="#b4b6b9",
    finish="silver paint, fine grain",
    refs=[("M6", "end, enlarged"), ("M5", "outline"), ("CORNER", "finish"), ("EDGE", "bent edge"), ("REAR", "from the rear")],
    detail=[
        "Stands 5.6 mm over both ends of the case and about 6 mm over the front and the rear.",
        "The left and right edges bend down in a soft curve; front and rear edge are cut straight.",
    ],
    build=["Sheet 1.5 mm, both long edges bent down 4.7 mm."],
)
P.part(
    "case",
    "Case",
    "chassis",
    dict(w=df(251.8, "outside"), d=pub(330, "DF"), h=df(81.1, "without the top")),
    dims=dict(wall=df(1.3, "sheet", 0.3)),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[251.8, 330, 81.1]), dict(box=[249.2, 327.4, 80], at=[0, 0, 1.3], cut=True)]
        + [dict(box=[0.1, 329.6, 80.9], at=[sx * 125.92, 0, 0.1], colour="#47474a") for sx in (-1, 1)]
        + [
            dict(cyl=[3.2, 0.1], at=[sx * 125.95, f2(171.2 - hy), 73.0], axis=[sx, 0, 0], colour="#050505")
            for sx in (-1, 1)
            for hy in (70.1, 270.2)
        ],
        base="lower edge",
        c="drw",
        src="M6",
        tol=0.4,
    ),
    material="sheet steel",
    colour="#141416",
    finish="satin black; the ends look dark grey",
    refs=[("M6", "outline"), ("M7", "outline"), ("B_LEFT", "left end, plain"), ("ANG", "right end, plain")],
    detail=[
        "Two small holes near the upper edge of the left end, 70 and 270 mm from the rear, half hidden by the top; the right end is drawn the same (est, not seen from that low)."
    ],
    build=["Plain box, open at the top."],
)
FX, FZ = 125.9, 40.5
P.part(
    "front_sheet",
    "Front sheet",
    "panel",
    dict(w=df(249.2, "outline"), hgt=df(78.2, "outline"), d=es(1.2, "sheet", 0.4)),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[dict(pts=[[-124.6, -39.1], [124.6, -39.1], [124.6, 39.1], [-124.6, 39.1]], d=1.2)],
        base="middle",
        c="drw",
        src="M6",
        tol=0.3,
    ),
    material="sheet steel",
    colour="#111113",
    finish="satin black",
    refs=[("M6", "outline"), ("FRONT", "finish")],
    build=["Flat sheet in the front wall."],
)
P.part(
    "rear_sheet",
    "Rear sheet",
    "panel",
    dict(w=db(249.2, "outline"), hgt=db(78.2, "outline"), d=es(1.2, "sheet", 0.4)),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[dict(pts=[[-124.6, -39.1], [124.6, -39.1], [124.6, 39.1], [-124.6, 39.1]], d=1.2)],
        base="middle",
        c="drw",
        src="M7",
        tol=0.3,
    ),
    material="sheet steel",
    colour="#111113",
    finish="satin black",
    refs=[("M7", "outline"), ("REAR", "finish")],
    build=["Flat sheet in the rear wall."],
)
P.part(
    "plate_top",
    "Black knob plate",
    "plate",
    dict(w=dt(244.14, "outline"), d=dt(109.15, "outline"), h=es(HP, "seen from the front as a thin line", 0.4)),
    look=dict(type="plate"),
    material="printed plate",
    colour="#0c0c0d",
    finish="mirror gloss black with a fine pattern of dark dots",
    refs=[("M5", "outline"), ("TOP", "finish"), ("B_EQ", "pattern of dots")],
    build=["Flat plate; openings from assembly.json."],
)
P.part(
    "plate_low",
    "Black fader plate, can be taken off",
    "plate",
    dict(w=dt(244.14, "outline"), d=dt(225.25, "outline"), h=es(HP, "seen from the front as a thin line", 0.4)),
    look=dict(type="plate"),
    material="printed plate",
    colour="#0c0c0d",
    finish="mirror gloss black; the pattern of dots fades out toward the front",
    refs=[("M5", "outline"), ("TOP", "finish"), ("M13", "how it comes off"), ("B_TR", "mirror gloss")],
    build=["Flat plate; openings from assembly.json."],
)
MP = [[f2(x - 131.5), f2(y - 129.76)] for x, y in T.F["F335"]["pts"]]
P.part(
    "midi_field",
    "Sunk field of the MIDI keys",
    "panel",
    dict(w=dt(173.3, "outline"), d=dt(33.8, "outline"), h=es(0.15, "printed sheet with a fine edge", 0.1)),
    look=dict(type="panel"),
    profile=dict(kind="solids", solids=[dict(xy=MP, h=0.12)], base="top face", c="drw", src="M5", tol=0.3),
    material="printed sheet",
    colour="#101012",
    finish="gloss black, no pattern, thin bright edge at the front",
    refs=[("M5", "outline"), ("TOP", "finish"), ("RED", "edge")],
    detail=["The front edge is a flat curve."],
    build=["Thin flat sheet."],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=ph(14, "FRONT", "corrected for distance", 1.5), h=ph(2.9, "FRONT", "gap under the case", 0.4)),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0e",
    finish="matt",
    refs=[("FRONT", "two front feet"), ("REAR", "two rear feet")],
    build=["Flat cylinder."],
)
P.part(
    "screw_bottom",
    "Screw under the case",
    "screw",
    dict(dia=ph(5.2, "FRONT", "head", 0.8), h=ph(1.6, "FRONT", "head", 0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1d",
    finish="black",
    refs=[("FRONT", "in the middle under the front edge"), ("REAR", "in the middle under the rear edge")],
    build=["Pan head."],
)
cross = lambda r, z, c="#0a0a0a": [
    dict(box=[r, 0.9, 0.06], at=[0, 0, z], colour=c),
    dict(box=[0.9, r, 0.06], at=[0, 0, z], colour=c),
]


def screw(id, name, a, h, refs, c="#2b2b2e", src="M5"):
    P.part(
        id,
        name,
        "screw",
        dict(dia=a, h=h),
        look=dict(type="screw"),
        profile=dict(
            kind="solids",
            solids=[dict(rz=[[0, 0], [f2(a / 2), 0], [f2(a / 2), f2(h * 0.4)], [f2(a * 0.33), f2(h * 0.9)], [0, f2(h)]])]
            + cross(f2(a * 0.55), f2(h)),
            base="panel",
            c="drw",
            src=src,
            tol=0.3,
        ),
        material="steel",
        colour=c,
        finish="black zinc",
        refs=refs,
        build=["Pan head with a cross."],
    )


screw(
    "screw_top",
    "Screw of the black plates",
    dt(5.0, "head", 0.3),
    es(0.9, "low pan head", 0.4),
    [("M5", "ten places"), ("TOP", "look"), ("HANDLE", "close")],
)
screw(
    "screw_big",
    "Screw of the front and rear sheet",
    db(5.96, "head", 0.3),
    es(1.6, "pan head", 0.4),
    [("M7", "places"), ("REAR", "look"), ("FRONT", "look")],
    src="M7",
)
screw(
    "screw_sock",
    "Screw of the sockets",
    db(5.25, "head", 0.3),
    es(1.6, "pan head", 0.4),
    [("M7", "places"), ("REAR", "look")],
    src="M7",
)
screw(
    "screw_mic",
    "Small screw of the MIC socket",
    db(3.85, "head", 0.3),
    es(1.2, "pan head", 0.4),
    [("M7", "places"), ("REAR", "look")],
    src="M7",
)

# ==== 4. PIECES ON THE TOP
KH, KP = 19.0, [
    [6.3, 0.3],
    [6.3, 1.0],
    [6.95, 1.0],
    [6.95, 4.0],
    [6.65, 4.3],
    [6.3, 4.35],
    [6.05, 5.6],
    [5.55, 9],
    [5.1, 13.5],
    [4.85, 17.4],
    [4.5, 18.5],
    [3.8, 19.0],
    [0, 19.0],
]
P.part(
    "knob",
    "Knob with a white foot ring",
    "knob",
    dict(
        dia=dt(13.9, "foot ring"),
        h=ph(KH, "REAR", "over the black plate; 105 published over all", 0.7),
        top_dia=dt(8.92, "flat top"),
    ),
    dims=dict(
        opening_dia=dt(15.88, "hole in the plate"),
        body_dia=dt(10.83, "below the top"),
        ring_h=ph(3.2, "B_EQ", "white ring", 0.5),
        pointer_w=dt(1.0, "line", 0.2),
    ),
    look=dict(type="knob", style="smooth", cap_color="#1b1b1d", body_color="#141416", pointer_color="#f5f5f5"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0.9], [6.95, 0.9], [6.95, 3.9], [6.6, 4.2], [0, 4.2]], colour="#e9e9ea"),
            dict(
                rz=[[0, 4.1], [6.35, 4.1], [6.2, 5.2], [5.7, 8.5], [5.25, 13.0], [4.95, 17.3], [4.6, 18.4], [3.9, 18.95], [0, KH]]
            ),
            dict(
                path=[
                    [0, -0.3, KH - 0.25],
                    [0, -3.7, KH - 0.28],
                    [0, -4.5, 18.25],
                    [0, -4.85, 17.3],
                    [0, -5.15, 13.0],
                    [0, -5.55, 8.8],
                ],
                dia=1.0,
                colour="#f5f5f5",
            ),
            dict(cyl=[7, 3], at=[0, 0, -1.5], colour="#0a0a0a"),
        ],
        base="top face",
        c="drw",
        src="M5",
        tol=0.5,
    ),
    material="soft rubber on plastic",
    colour="#151517",
    finish="satin black body, white ring at the foot, white line",
    motion=dict(kind="rotate", axis="z", range_deg=300),
    refs=[("M5", "four circles"), ("B_EQ", "real unit, close"), ("REAR", "from the side"), ("B_TR", "from the side")],
    detail=[
        "Bell shape: wide at the foot, then nearly straight.",
        "The white line runs over half the top and down the whole side.",
        "The hole in the plate is 1 mm wider all round than the ring.",
    ],
    build=["White ring.", "Turned body, smooth, no flutes.", "White line."],
)
sn = [
    dict(
        path=[
            [f2(7.15 * math.cos(math.radians(a))), f2(7.15 * math.sin(math.radians(a))), 0.6],
            [f2(6.95 * math.cos(math.radians(a))), f2(6.95 * math.sin(math.radians(a))), 13.6],
        ],
        dia=0.5,
    )
    for a in range(0, 360, 12)
]
P.part(
    "scroll_knob",
    "Scroll knob, turns without end and can be pushed",
    "encoder",
    dict(dia=dt(14.7, "body"), h=ph(15.0, "RED", "against the keys and knobs beside it", 1.2), top_dia=dt(13.87, "top")),
    dims=dict(opening_dia=dt(16.87, "hole in the plate"), pointer_w=dt(0.9, "line", 0.2)),
    look=dict(type="knob", style="ribbed", cap_color="#151517", body_color="#111113", pointer_color="#e02a2a"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0.5], [7.2, 0.5], [6.95, 14.0], [6.5, 14.8], [0, 15.0]])]
        + sn
        + [dict(box=[0.9, 4.2, 0.06], at=[0, -4.4, 14.95], colour="#e02a2a")],
        base="top face",
        c="drw",
        src="M5",
        tol=0.6,
    ),
    material="plastic",
    colour="#121214",
    finish="satin black, fine ribs, red line",
    motion=dict(kind="rotate and press", axis="z"),
    refs=[("M5", "circles"), ("B_MIDI", "real unit, close"), ("RED", "real unit, close")],
    build=["Cylinder with fine upright ribs, rounded top edge, short red line."],
)
P.part(
    "key_midi",
    "Lit rubber key",
    "button",
    dict(w=dt(14.89, "outline"), d=dt(7.94, "outline"), h=ph(2.6, "B_MIDI", "against the knob ring", 0.6)),
    dims=dict(opening_w=dt(16.28, "hole"), opening_d=dt(9.33, "hole")),
    look=dict(type="button", style="rubber", light="#3a5bff", hole=dict(w=16.28, d=9.33)),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -2], [0, 1.6], [0.35, 2.2], [1.0, 2.55], [1.6, 2.6]], w=14.89, d=7.94, r=1.1)],
        base="top face",
        c="drw",
        src="M5",
        tol=0.3,
    ),
    material="milky silicone",
    colour="#eef1f6",
    finish="satin, milky white",
    light=dict(
        colour="#3a5bff",
        where="whole key, evenly; brighter over its two lamps",
        other=["#ff5a5a: second layer, red"],
        off="milky white",
    ),
    motion=dict(kind="press", axis="z", travel_mm=es(1, "rubber key", 0.5)),
    refs=[("M5", "outline"), ("B_MIDI", "not lit, close"), ("BLUE", "lit blue"), ("RED", "lit red")],
    build=["Rounded block with a wide bevel round the top."],
)
P.part(
    "key_round",
    "Round metal key",
    "button",
    dict(dia=dt(9.92, "circle"), h=ph(3.6, "B_TR", "against the knob ring", 0.7)),
    dims=dict(opening_dia=dt(10.92, "hole")),
    look=dict(type="button", style="round metal", hole_dia=10.92),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -2], [4.96, -2], [4.96, 3.0], [4.6, 3.45], [0, 3.6]])],
        base="top face",
        c="drw",
        src="M5",
        tol=0.3,
    ),
    material="plastic, silver",
    colour="#c6c8cb",
    finish="satin silver",
    motion=dict(kind="press", axis="z", travel_mm=es(1.5, "push key", 0.7)),
    refs=[("M5", "circles"), ("EFF", "real unit"), ("B_EQ", "real unit, close")],
    build=["Short cylinder, top edge rounded."],
)
rib = lambda w, d, n, z: [dict(box=[w, 0.45, 0.7], at=[0, f2(-d / 2 + d * (i + 0.5) / n), z]) for i in range(n)]
P.part(
    "switch_slide",
    "Three-way slide switch",
    "switch",
    dict(w=dt(4.96, "window"), d=dt(15.88, "window"), h=ph(3.2, "B_MIC", "slide over the plate", 0.8)),
    dims=dict(opening_w=dt(4.96, "window"), opening_d=dt(15.88, "window"), knob_w=dt(3.97, "slide"), knob_d=dt(6.95, "slide")),
    look=dict(type="switch", style="slide", positions=3),
    profile=dict(
        kind="solids",
        solids=[dict(box=[4.9, 15.8, 0.3], at=[0, 0, -4], colour="#050506"), dict(box=[3.97, 6.95, 6.3], at=[0, 0, -3.8])]
        + rib(3.97, 6.9, 7, 2.5),
        base="top face",
        c="drw",
        src="M5",
        tol=0.4,
    ),
    material="plastic",
    colour="#151517",
    finish="satin black, ribs across",
    motion=dict(kind="slide", axis="y", positions=3),
    refs=[("M5", "outline"), ("B_MIC", "real unit"), ("TOP", "from above")],
    build=["Dark slot, ribbed block."],
)
P.part(
    "switch_meter",
    "Meter switch",
    "switch",
    dict(w=dt(10.92, "window"), d=dt(4.96, "window"), h=ph(2.6, "B_TR", "slide over the plate", 0.8)),
    dims=dict(
        opening_w=dt(10.92, "window"), opening_d=dt(4.96, "window"), knob_w=dt(4.96, "slide", 0.3), knob_d=dt(3.97, "slide")
    ),
    look=dict(type="switch", style="slide", positions=2),
    profile=dict(
        kind="solids",
        solids=[dict(box=[10.8, 4.9, 0.3], at=[0, 0, -4], colour="#050506"), dict(box=[5.0, 3.97, 5.8], at=[2.5, 0, -3.8])]
        + [dict(box=[0.45, 3.97, 0.6], at=[f2(0.5 + i * 0.95), 0, 2.0]) for i in range(5)],
        base="top face",
        c="drw",
        src="M5",
        tol=0.4,
    ),
    material="plastic",
    colour="#151517",
    finish="satin black, ribs",
    motion=dict(kind="slide", axis="x", positions=2),
    refs=[("M5", "outline"), ("B_TR", "real unit"), ("RED", "real unit")],
    build=["Dark slot, ribbed block."],
)
P.part(
    "trans_ring",
    "Dished ring of the transform switch",
    "ring",
    dict(dia=dt(22.83, "circle"), h=es(0.4, "nearly level with the plate", 0.3)),
    dims=dict(opening_dia=dt(23.82, "hole in the plate"), inner_dia=dt(14.9, "circle")),
    look=dict(type="ring"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[7.7, -4.5], [11.4, -4.5], [11.4, -0.6], [10.9, -0.2], [9.6, -0.6], [7.7, -1.6], [7.7, -4.5]])],
        base="top face",
        c="drw",
        src="M5",
        tol=0.5,
    ),
    material="plastic",
    colour="#1b1b1d",
    finish="satin black",
    refs=[("M5", "circles"), ("TRANS", "real unit, close")],
    build=["Ring that falls toward the middle."],
)
P.part(
    "trans_lever",
    "Transform switch: ball with a wedge-shaped lever",
    "lever",
    dict(dia=dt(14.9, "ball", 0.3), h=ph(15.5, "B_TR", "against the knobs behind it", 1.2)),
    dims=dict(blade_w=dt(12.5, "wide side at the foot", 0.4), blade_d=dt(5.9, "thick side", 0.4)),
    look=dict(type="switch", style="toggle"),
    profile=dict(
        kind="solids",
        solids=[
            dict(ball=14.9, at=[0, 0, -10.9]),
            dict(
                pts=[[-5.9, 0], [5.9, 0], [4.9, 14.6], [4.6, 15.2], [-4.6, 15.2], [-4.9, 14.6]],
                d=30,
                round=0.35,
                within=dict(side=[[-5.6, 0], [1.6, 0], [-1.2, 15.2], [-3.6, 15.2]], w=30),
            ),
        ],
        base="top face",
        c="photo",
        src="TRANS",
        tol=0.9,
    ),
    material="plastic",
    colour="#161618",
    finish="satin black, fine grain",
    motion=dict(kind="tilt", axis="y", positions=3),
    refs=[("M5", "outline"), ("TRANS", "real unit, close"), ("B_TR", "from the side"), ("RED", "from the side")],
    detail=["Three positions: front, middle, rear. The photos show it pushed to the rear."],
    build=["Ball, two thirds of it in the ring.", "Flat wedge that gets thinner toward the top."],
)


def cap(id, name, h, src, refs):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=dt(19.85, "outline"),
                d=dt(9.93, "outline"),
                h=h,
                color="#141416",
                finish="satin",
                line=True,
                line_color="#f5f5f5",
            )
        ),
        look=dict(type="channel_fader", style="tall", cap_color="#141416"),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    pts=[[-9.92, 1.8], [9.92, 1.8], [9.1, 11.0], [8.4, 11.6], [-8.4, 11.6], [-9.1, 11.0]],
                    d=30,
                    within=dict(side=[[-4.96, 1.8], [4.96, 1.8], [3.4, 11.3], [3.0, 11.6], [-3.0, 11.6], [-3.4, 11.3]], w=30),
                ),
                dict(
                    pts=[[-9.97, 1.8], [9.97, 1.8], [9.14, 11.0], [8.45, 11.65], [-8.45, 11.65], [-9.14, 11.0]],
                    d=1.5,
                    colour="#f5f5f5",
                ),
                dict(box=[1.2, 4.0, 6], at=[0, 0, -3.5], colour="#b08a3a"),
            ],
            base="top face",
            c="drw",
            src="M5",
            tol=0.5,
        ),
        material="plastic",
        colour="#141416",
        finish="satin black, white middle line over the top and both narrow ends",
        motion=dict(kind="slide", axis="y"),
        refs=refs,
        build=["Block that gets narrower toward the top.", "White line over the top and down both narrow ends."],
    )


cap(
    "fader_cap",
    "Fader cap",
    ph(11.6, "FRONT", "crossfader cap over the black plate", 0.5),
    "FRONT",
    [("M5", "outline"), ("CF", "crossfader, close"), ("B_TR", "real unit"), ("FRONT", "from the side")],
)
P.part(
    "meter_window",
    "Meter window",
    "lens",
    dict(w=dt(39.3, "outline"), d=dt(100.8, "outline"), h=es(0.12, "level with the plate", 0.1)),
    look=dict(type="led_meter", style="gloss window"),
    profile=dict(kind="solids", solids=[dict(box=[39.3, 100.83, 0.1])], base="top face", c="drw", src="M5", tol=0.3),
    material="clear sheet, black behind",
    colour="#080809",
    finish="gloss",
    refs=[("M5", "outline"), ("TOP", "not lit"), ("METER", "lit")],
    build=["Flat sheet."],
)
for id, nm, c in (
    ("led_green", "Meter lamp, green", "#a6e02a"),
    ("led_amber", "Meter lamp, yellow", "#ffb62a"),
    ("led_red", "Meter lamp, red", "#ff4236"),
):
    P.part(
        id,
        nm,
        "led",
        dict(w=dt(1.5, "window", 0.2), d=dt(3.5, "window", 0.2), h=es(0.03, "behind the window", 0.02)),
        look=dict(type="led", style="rect", light=c),
        material="lamp behind the window",
        colour=c,
        finish="gloss",
        light=dict(colour=c, where="whole window"),
        refs=[("M5", "outline"), ("METER", "lit"), ("TOP", "not lit")],
        build=["Flat bar."],
    )
for id, nm, c, off in (
    ("lamp_red", "Red lamp, 3 mm", "#ff3a30", "#7a1a16"),
    ("lamp_yellow", "Yellow lamp, 3 mm", "#f0d32a", "#8a7a20"),
    ("lamp_green", "Green lamp, 3 mm", "#9be02a", "#5f6a55"),
):
    P.part(
        id,
        nm,
        "led",
        dict(dia=dt(3.0, "circle", 0.3), h=es(0.6, "round head just over the plate", 0.4)),
        look=dict(type="led", style="round", light=c),
        profile=dict(
            kind="solids",
            solids=[dict(rz=[[0, -1], [1.5, -1], [1.5, 0], [1.1, 0.45], [0, 0.6]], colour=c, glow=0.8)],
            base="top face",
            c="drw",
            src="M5",
            tol=0.3,
        ),
        material="clear plastic",
        colour=c,
        finish="gloss",
        light=dict(colour=c, where="whole lamp", off=off),
        refs=[("M5", "circles"), ("EFF", "real unit"), ("TOP", "not lit")],
        build=["Small dome."],
    )

# ==== 5. PIECES OF THE FRONT AND THE REAR
P.part(
    "handle",
    "Handle",
    "other",
    dict(
        w=ph(6.0, "FRONT", "bar", 0.4),
        hgt=df(62.4, "foot to foot and the bar", 0.4),
        protrude=ph(24.5, "B_LEFT", "solved camera; the straight photo agrees after correction for depth", 1.5),
    ),
    look=dict(type="other", style="handle"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                path=[
                    [0, -29.8, 0],
                    [0, -29.8, 15.5],
                    [0, -28.6, 19.5],
                    [0, -25.8, 21.5],
                    [0, 25.8, 21.5],
                    [0, 28.6, 19.5],
                    [0, 29.8, 15.5],
                    [0, 29.8, 0],
                ],
                dia=6.0,
                metal=True,
            ),
            dict(cyl=[9.6, 1.6], at=[0, -29.8, 0], metal=True),
            dict(cyl=[9.6, 1.6], at=[0, 29.8, 0], metal=True),
        ],
        base="front sheet",
        c="photo",
        src="FRONT",
        tol=0.6,
    ),
    material="steel, chrome plated",
    colour="#cfd0d2",
    finish="mirror chrome",
    refs=[("FRONT", "straight"), ("B_FR", "close"), ("HANDLE", "close"), ("M6", "places of the feet")],
    build=["Round bar bent twice.", "Flat ring under each foot."],
)
P.part(
    "rev_lever",
    "Reverse lever",
    "lever",
    dict(dia=df(5.46, "tip"), h=ph(12.5, "B_FR", "against the knob", 1.5)),
    dims=dict(slot_w=df(6.45, "slot"), slot_h=df(9.92, "slot")),
    look=dict(type="switch", style="toggle", positions=2),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [f2(a + 3.22 * math.cos(math.radians(t))), f2(b + 3.22 * math.sin(math.radians(t)))]
                    for a, b, s in ((0, 1.74, 0), (0, -1.74, 180))
                    for t in range(s, s + 181, 20)
                ],
                h=0.05,
                colour="#040405",
            ),
            dict(
                rz=[[0, -2], [1.6, -2], [1.8, 3], [2.5, 7], [2.73, 10.5], [2.5, 12], [1.6, 12.5], [0, 12.6]],
                at=[0, -0.9, 0],
                axis=[0, -0.18, 0.98],
                metal=True,
            ),
        ],
        base="front sheet",
        c="drw",
        src="M6",
        tol=0.6,
    ),
    material="metal",
    colour="#c3c5c8",
    finish="satin chrome",
    motion=dict(kind="tilt", axis="x", positions=2),
    refs=[("M6", "slot and tip"), ("FRONT", "straight"), ("B_FR", "close"), ("FR27", "from above")],
    build=["Dark slot.", "Round lever, thicker toward its tip."],
)
P.part(
    "trim_pot",
    "Sunk trim knob",
    "knob",
    dict(dia=df(5.95, "body"), h=es(0.4, "level with the sheet", 0.4), top_dia=df(4.96, "top")),
    dims=dict(opening_dia=df(7.14, "hole")),
    look=dict(type="knob", style="plain", cap_color="#19191b", body_color="#111113"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[7.14, 0.05], colour="#030303"),
            dict(rz=[[0, 0], [2.97, 0], [2.97, 0.3], [2.5, 0.5], [0, 0.5]]),
            dict(box=[0.8, 4.4, 0.06], at=[0, 0, 0.5], colour="#050505"),
        ],
        base="front sheet",
        c="drw",
        src="M6",
        tol=0.4,
    ),
    material="plastic",
    colour="#161618",
    finish="satin black, slot across",
    motion=dict(kind="rotate", axis="y", range_deg=300),
    refs=[("M6", "circles"), ("FRONT", "straight"), ("FR27", "real unit")],
    build=["Dark hole with a small slotted knob."],
)
OC = lambda w, h, c: [
    [-w / 2, -h / 2 + c],
    [-w / 2 + c, -h / 2],
    [w / 2 - c, -h / 2],
    [w / 2, -h / 2 + c],
    [w / 2, h / 2 - c],
    [w / 2 - c, h / 2],
    [-w / 2 + c, h / 2],
    [-w / 2, h / 2 - c],
]
P.part(
    "front_cover",
    "Cover plate on the front",
    "plate",
    dict(w=ph(18.6, "FRONT", "outline", 0.5), hgt=ph(54.0, "FRONT", "outline", 0.6), protrude=es(0.8, "sheet", 0.4)),
    look=dict(type="other"),
    profile=dict(
        kind="solids", solids=[dict(xy=OC(18.6, 54.0, 4.2), h=0.8)], base="front sheet", c="photo", src="FRONT", tol=0.5
    ),
    material="sheet steel",
    colour="#101012",
    finish="satin black",
    refs=[("FRONT", "outline"), ("ANG", "real unit")],
    detail=["Not in the manual's drawing; found on the real unit."],
    build=["Plate with cut corners."],
)
P.parts["front_cover"]["kind"] = "panel"
P.part(
    "jack_phones",
    "Headphone socket 6.35 mm",
    "socket",
    dict(dia=df(15.88, "washer"), protrude=ph(5.0, "HANDLE", "thread over the nut", 1)),
    dims=dict(hole_dia=es(6.4, "plug size", 0.2), nut_flats=df(13.2, "nut"), bush_dia=df(9.5, "bush", 0.4)),
    look=dict(type="socket", style="jack_6_35 metal"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[15.88, 0.6], metal=True),
            dict(
                xy=[[f2(7.8 * math.cos(math.radians(a))), f2(7.8 * math.sin(math.radians(a)))] for a in range(30, 390, 60)],
                h=2.4,
                at=[0, 0, 0.6],
                metal=True,
            ),
            dict(rz=[[3.2, 0], [4.75, 0], [4.75, 4.8], [4.5, 5.0], [3.6, 5.0], [3.2, 4.5], [3.2, 0]], metal=True),
            dict(cyl=[6.4, 3.1], colour="#030303"),
        ],
        base="sheet",
        c="drw",
        src="M6",
        tol=0.4,
    ),
    material="nickel plated",
    colour="#cbc8c0",
    finish="bright",
    refs=[("M6", "circles and nut"), ("FRONT", "straight"), ("HANDLE", "from the side")],
    build=["Washer, hexagon nut, threaded bush, dark hole."],
)
P.part(
    "jack_booth",
    "BOOTH socket 6.35 mm",
    "socket",
    dict(dia=db(14.89, "washer"), protrude=ph(5.0, "REARR", "thread over the nut", 1)),
    dims=dict(hole_dia=es(6.4, "plug size", 0.2), nut_flats=db(13.1, "nut", 0.3), bush_dia=db(9.5, "bush", 0.5)),
    look=dict(type="socket", style="jack_6_35 metal"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[14.89, 0.6], metal=True),
            dict(
                xy=[[f2(7.4 * math.cos(math.radians(a))), f2(7.4 * math.sin(math.radians(a)))] for a in range(30, 390, 60)],
                h=2.4,
                at=[0, 0, 0.6],
                metal=True,
            ),
            dict(rz=[[3.2, 0], [4.75, 0], [4.75, 4.8], [4.5, 5.0], [3.6, 5.0], [3.2, 4.5], [3.2, 0]], metal=True),
            dict(cyl=[6.4, 3.1], colour="#030303"),
        ],
        base="sheet",
        c="drw",
        src="M7",
        tol=0.4,
    ),
    material="nickel plated",
    colour="#cbc8c0",
    finish="bright",
    refs=[("M7", "circles and nut"), ("REAR", "straight"), ("REARR", "from the side")],
    build=["Washer, hexagon nut, threaded bush, dark hole."],
)
P.part(
    "jack_mini",
    "Headphone socket 3.5 mm",
    "socket",
    dict(dia=df(6.95, "ring"), protrude=ph(1.5, "FRONT", "ring", 0.6)),
    dims=dict(hole_dia=df(3.57, "hole")),
    look=dict(type="socket", style="jack_3_5"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[1.8, 0], [3.47, 0], [3.47, 1.0], [2.9, 1.5], [1.8, 1.5], [1.8, 0]], metal=True),
            dict(cyl=[3.6, 0.1], colour="#030303"),
        ],
        base="sheet",
        c="drw",
        src="M6",
        tol=0.3,
    ),
    material="nickel plated",
    colour="#cbc8c0",
    finish="bright",
    refs=[("M6", "circles"), ("FRONT", "straight")],
    build=["Ring with a dark hole."],
)
gold = "#d6ac52"
for id, nm, c in (("rca", "RCA socket, white", "#ece9e0"), ("rca_red", "RCA socket, red", "#a31d22")):
    P.part(
        id,
        nm,
        "socket",
        dict(dia=db(8.44, "barrel"), protrude=ph(9.0, "REARA", "usual gold socket", 1)),
        dims=dict(base_dia=db(11.41, "black base"), flange_dia=db(9.92, "gold foot")),
        look=dict(type="socket", style="rca_red" if "red" in id else "rca_white"),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[11.41, 0.6], colour="#0e0e10"),
                dict(
                    rz=[[3.6, 0.6], [4.96, 0.6], [4.96, 1.6], [4.22, 1.9], [4.22, 8.8], [4.0, 9.0], [3.6, 9.0], [3.6, 0.6]],
                    metal=True,
                ),
                dict(rz=[[1.7, 0.5], [3.6, 0.5], [3.6, 8.2], [1.7, 8.2], [1.7, 0.5]], colour=c),
                dict(cyl=[3.4, 4.0], colour="#0a0a0a"),
            ],
            base="sheet",
            c="drw",
            src="M7",
            tol=0.4,
        ),
        material="gold plated",
        colour=gold,
        finish="bright gold, " + ("red" if "red" in id else "white") + " inside",
        refs=[("M7", "circles"), ("REAR", "straight"), ("REARR", "close")],
        build=["Black base, gold foot and barrel, coloured insert, dark hole."],
    )
P.part(
    "xlr_out",
    "MASTER XLR socket",
    "socket",
    dict(dia=db(22.03, "flange"), protrude=es(1.6, "flange", 0.6)),
    dims=dict(ring_dia=db(20.35, "rim"), inner_dia=db(16.96, "bowl")),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.48, 0], [11.0, 0], [11.0, 0.8], [10.2, 1.6], [8.9, 1.6], [8.48, 1.2], [8.48, 0]]),
            dict(cyl=[16.96, 0.1], colour="#050506"),
        ]
        + [
            dict(rz=[[0, 0], [1.2, 0], [1.2, 1.0], [0, 1.4]], at=[x, y, 0], colour="#d9b45a", metal=True)
            for x, y in ((-3.3, 0), (2.0, -3.3), (2.0, 3.3))
        ],
        base="sheet",
        c="drw",
        src="M7",
        tol=0.5,
    ),
    material="plastic, gold pins",
    colour="#131315",
    finish="satin black",
    refs=[("M7", "circles"), ("REARL", "close"), ("REAR", "straight")],
    build=["Round flange, dark bowl, three gold pins."],
)
P.part(
    "combo",
    "MIC combo socket",
    "socket",
    dict(dia=db(21.84, "flange"), protrude=es(1.6, "flange", 0.6)),
    dims=dict(core_dia=db(16.02, "bowl")),
    look=dict(type="socket", style="combo"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.0, 0], [10.92, 0], [10.92, 0.8], [10.2, 1.6], [8.4, 1.6], [8.0, 1.2], [8.0, 0]]),
            dict(cyl=[16.0, 0.9], colour="#19191b"),
            dict(cyl=[6.4, 0.95], colour="#020202"),
        ]
        + [dict(cyl=[2.8, 0.95], at=[x, y, 0], colour="#020202") for x, y in ((-5.0, 0), (5.0, 0), (0, 5.2))]
        + [dict(box=[9.6, 5.4, 2.4], r=2.4, at=[0, -12.3, 0], metal=True, colour="#c4c2bd")],
        base="sheet",
        c="drw",
        src="M7",
        tol=0.6,
    ),
    material="plastic, metal latch",
    colour="#131315",
    finish="satin black",
    refs=[("M7", "circles"), ("REARR", "close"), ("REAR", "latch")],
    build=["Round flange, bowl with a large and three small holes.", "Metal latch marked PUSH above it."],
)
P.part(
    "ground_post",
    "Ground post, a hollow socket with a knurled nut",
    "terminal",
    dict(dia=ph(9.9, "REARR", "corrected for its length", 0.8), protrude=ph(17.0, "REARA", "against the RCA sockets", 2)),
    dims=dict(hole_dia=ph(4.0, "REARR", "hole", 0.6)),
    look=dict(type="terminal", style="post"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[8.9, 2], metal=True),
            dict(
                rz=[[2.0, 2], [4.95, 2], [4.95, 12.5], [4.6, 13], [4.3, 13.2], [4.3, 16.6], [4.0, 17], [2.0, 17], [2.0, 2]],
                metal=True,
            ),
            dict(cyl=[4.0, 8], colour="#040404"),
        ]
        + [
            dict(
                path=[
                    [f2(4.9 * math.cos(math.radians(a))), f2(4.9 * math.sin(math.radians(a))), 2.4],
                    [f2(4.9 * math.cos(math.radians(a + 25))), f2(4.9 * math.sin(math.radians(a + 25))), 12.4],
                ],
                dia=0.45,
                metal=True,
            )
            for a in range(0, 360, 20)
        ],
        base="sheet",
        c="photo",
        src="REARR",
        tol=1.0,
    ),
    material="nickel plated brass",
    colour="#b9b5aa",
    finish="bright, knurled",
    refs=[("M7", "places"), ("REARR", "close"), ("REARA", "from above")],
    build=["Hollow cylinder, knurled over two thirds."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=db(13.5, "shell"), hgt=db(11.51, "shell"), protrude=es(0.6, "shell edge", 0.4)),
    look=dict(type="socket", style="usb_b"),
    material="steel",
    colour="#b9bbbe",
    finish="bright",
    refs=[("M7", "outline"), ("REAR", "straight"), ("REARR", "close")],
    build=["Shell with the usual six-sided opening."],
)
P.part(
    "dc_in",
    "AC INPUT socket",
    "socket",
    dict(w=db(9.53, "block"), hgt=db(11.51, "block"), protrude=ph(1.2, "REARL", "block", 0.6)),
    dims=dict(hole_dia=ph(5.6, "REARL", "hole", 0.5)),
    look=dict(type="socket", style="dc"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9.53, 11.51, 1.2], r=0.4),
            dict(cyl=[5.6, 1.24], colour="#020202"),
            dict(cyl=[2.0, 1.3], colour="#c0c1c4", metal=True),
        ],
        base="sheet",
        c="drw",
        src="M7",
        tol=0.5,
    ),
    material="plastic",
    colour="#0e0e10",
    finish="satin black",
    refs=[("M7", "outline"), ("REARL", "close")],
    build=["Small block, dark hole, pin."],
)
P.part(
    "power_switch",
    "POWER switch",
    "switch",
    dict(
        w=db(7.94, "opening"),
        hgt=ph(7.9, "REAR", "opening; the drawing shows a taller one (13.1)", 0.4),
        protrude=ph(5.0, "REARA", "key out", 1.2),
    ),
    look=dict(type="switch", style="push", positions=2),
    profile=dict(
        kind="solids",
        solids=[dict(box=[7.94, 7.9, 0.1], colour="#050506"), dict(box=[6.5, 6.5, 5.0], r=0.2)],
        base="sheet",
        c="drw",
        src="M7",
        tol=0.5,
    ),
    material="plastic",
    colour="#161618",
    finish="satin black",
    motion=dict(kind="press", axis="y", positions=2),
    refs=[("M7", "outline"), ("REARL", "close")],
    build=["Square key in a dark opening."],
)
P.part(
    "select_key",
    "PHONO / LINE push key",
    "switch",
    dict(w=db(5.96, "opening"), hgt=db(5.96, "opening"), protrude=ph(2.0, "REARA", "key out", 1)),
    look=dict(type="switch", style="push", positions=2),
    profile=dict(
        kind="solids",
        solids=[dict(box=[5.96, 5.96, 0.2], colour="#050506"), dict(box=[4.9, 4.9, 0.6]), dict(cyl=[3.4, 2.0])],
        base="sheet",
        c="drw",
        src="M7",
        tol=0.5,
    ),
    material="plastic",
    colour="#161618",
    finish="satin black",
    motion=dict(kind="press", axis="y", positions=2),
    refs=[("M7", "outline"), ("REARR", "close")],
    build=["Small round key in a square opening."],
)
P.part(
    "switch_ctr",
    "CTR SELECT slide switch",
    "switch",
    dict(w=db(6.7, "window", 0.3), hgt=db(3.0, "window", 0.3), protrude=es(0.5, "slide", 0.4)),
    look=dict(type="switch", style="slide", positions=3),
    profile=dict(
        kind="solids",
        solids=[dict(box=[6.7, 3.0, 0.05], colour="#030303"), dict(box=[2.5, 2.4, 0.5], at=[1.6, 0, 0])],
        base="sheet",
        c="drw",
        src="M7",
        tol=0.5,
    ),
    material="plastic",
    colour="#2a2a2c",
    finish="satin black",
    motion=dict(kind="slide", axis="x", positions=3),
    refs=[("M7", "outline"), ("REARR", "close")],
    build=["Dark window with a small slide."],
)
P.part(
    "strip",
    "Light strip between the sockets",
    "label",
    dict(w=db(2.6, "outline", 0.2), hgt=db(25.9, "outline", 0.3), h=es(0.05, "printed", 0.05)),
    look=dict(type="label"),
    profile=dict(kind="solids", solids=[dict(box=[2.6, 25.9, 0.05])], base="sheet", c="drw", src="M7", tol=0.3),
    material="print",
    colour="#b9b8ac",
    finish="matt light grey",
    refs=[("M7", "outline"), ("REAR", "colour")],
    build=["Flat strip."],
)
P.part(
    "serial_label",
    "Silver label",
    "label",
    dict(w=db(35.55, "outline"), hgt=db(7.93, "outline"), h=es(0.05, "foil", 0.05)),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[35.55, 7.93, 0.05]), dict(box=[24.6, 6.0, 0.08], at=[-1.0, 0, 0], colour="#f4f4f2")],
        base="sheet",
        c="drw",
        src="M7",
        tol=0.4,
    ),
    material="foil",
    colour="#a9aaac",
    finish="satin",
    refs=[("M7", "outline"), ("REAR", "look")],
    detail=["Leave the white field empty: it holds the serial number."],
    build=["Flat label."],
)
P.part(
    "yellow_dot",
    "Yellow sticker",
    "label",
    dict(dia=ph(5.0, "REAR", "circle", 0.3), h=es(0.05, "paper", 0.05)),
    look=dict(type="label"),
    material="paper",
    colour="#f2e613",
    finish="matt",
    refs=[("REAR", "beside USB"), ("REARR", "close")],
    build=["Flat disc."],
)
sockets(P, barrel=9.0)

# ==== 6. PLACES
pl, put = P.place, P.put
pl("case", "body", 131.5, f2((CY0 + CY1) / 2), FOOT)
pl("silver_top", "silver_top", 131.5, 171.2, f2(HS - 4.72), parent="body")
pl("front_sheet", "front_sheet", 131.5, CY1 + 0.1, f2(FOOT + 1.3), parent="body")
pl("rear_sheet", "rear_sheet", 131.5, CY0 - 0.1, f2(FOOT + 1.3), parent="body")
P.parts["front_sheet"]["profile"]["solids"][0]["pts"] = P.parts["rear_sheet"]["profile"]["solids"][0]["pts"] = [
    [-124.6, 0],
    [124.6, 0],
    [124.6, 78.2],
    [-124.6, 78.2],
]
pl("plate_top", "plate_top", 131.5, dt(58.06), HS, parent="silver_top")
pl("plate_low", "plate_low", 131.5, dt(225.28), HS, parent="silver_top")
pl("midi_field", "midi_field", 131.5, dt(129.76), H_, parent="plate_low")
for i, (x, y) in enumerate(((32, 30), (231, 30), (32, 306), (231, 306))):
    pl(
        "foot",
        f"foot_{i + 1}",
        ph(x, "FRONT", "corrected for distance", 2),
        es(y, "from how small the far feet look on FRONT and REAR", 8),
        0,
        parent="body",
    )
for i, y in enumerate((14, 328)):
    pl(
        "screw_bottom",
        f"screw_bottom_{i + 1}",
        ph(126 + 5.6 if i == 0 else 126.6, "FRONT", "photo", 2),
        es(y, "near the edge", 4),
        f2(FOOT - 1.6),
        parent="body",
        axis=(0, 0, -1),
    )
for i, f in enumerate(("F1928", "F1912", "F1924", "F1908", "F1916", "F1892", "F1920", "F1904")):
    pl(
        "screw_top",
        f"screw_top_{i + 1}",
        dt(T[f].x),
        dt(T[f].y),
        H_ - 0.1,
        parent="plate_top" if T[f].y < 112 else "plate_low",
        face="top",
    )
c = lambda part, i, f, g, name, **k: put(
    part, i, (dt(T[f].x), dt(T[f].y)) if isinstance(f, str) else (dt(f[0]), dt(f[1])), g, name, **k
)
TK = lambda n: dict(ticks=n, r_mm=9.0)
for g, L, fs, labs in (
    ("sub", "Sub", ("F1716", "F1715", "F1714", "F1713"), ("LEVEL", "ISO HI", "MID", "LOW")),
    ("pgm1", "Program 1", ("F1720", "F1719", "F1718", "F1717"), ("TRIM", "ISO HI", "MID", "LOW")),
    ("pgm2", "Program 2", ("F1724", "F1723", "F1722", "F1721"), ("TRIM", "ISO HI", "MID", "LOW")),
    ("master", "Master", ("F1728", "F1727", "F1726", "F1725"), ("MASTER", "BOOTH", "AUX", "MASTER")),
):
    for f, t, i in zip(fs, labs, ("level", "hi", "mid", "low") if g != "master" else ("level", "booth", "aux", "phones_select")):
        c(
            "knob",
            f"{g}.{i}",
            f,
            g,
            f"{L}: {t.lower()}" if i != "phones_select" else "Headphones: choose what you hear",
            label=t,
            scale=TK(11),
        )
c("knob", "effect.send", "F1710", "effect", "Effect send", label="SEND", scale=TK(11))
c("knob", "effect.return", "F1729", "effect", "Effect return, dry to wet", label="RTN", scale=TK(11))
c("switch_slide", "sub.source", "F1742", "sub", "Source: line 7, mic, option", label="LINE 7", sublabel="OPTION")
c("switch_slide", "pgm1.input", "F1745", "pgm1", "Input of program 1", label="PHONO 1", sublabel="LINE 5")
c("switch_slide", "pgm2.input", "F1750", "pgm2", "Input of program 2", label="PHONO 2", sublabel="LINE 6")
c("key_round", "sub.mute", "F1751", "sub", "Mute of the sub channel", label="MUTE")
for i, f, t in (("pgm1", "F1730", "PGM 1"), ("pgm2", "F1731", "PGM 2"), ("sub", "F1732", "SUB")):
    c("key_round", f"effect.to_{i}", f, "effect", f"Send {t} to the effect", label=t)
c("key_round", "midi.shift", "F1752", "midi", "Shift", label="SHIFT")
for s, n, fs in (
    ("left", "Left", ("F1855", "F1857", "F1859", "F1867", "F1869", "F1871")),
    ("right", "Right", ("F1861", "F1863", "F1865", "F1873", "F1875", "F1877")),
):
    for f, i, t, l in zip(
        fs,
        ("cue1", "cue2", "cue3", "loop_in", "loop_out", "loop_act"),
        ("cue 1", "cue 2", "cue 3", "loop in", "loop out", "loop on"),
        ("1", "2", "3", "IN", "OUT", "ACT"),
    ):
        c(
            "key_midi",
            f"midi.{s}_{i}",
            f,
            "midi",
            f"{n}: {t}",
            label=l,
            group_label="CUE" if "cue" in i else "LOOP",
            light="#3a5bff",
        )
c(
    "scroll_knob",
    "midi.scroll_left",
    "F1711",
    "midi",
    "Scroll crates, push to load left",
    label="SCROLL CRATES",
    sublabel="LOAD LEFT",
)
c(
    "scroll_knob",
    "midi.scroll_right",
    "F1712",
    "midi",
    "Scroll crates, push to load right",
    label="SCROLL CRATES",
    sublabel="LOAD RIGHT",
)
for s, f, n in (("pgm1", "F1733", "1"), ("pgm2", "F1734", "2")):
    pl("trans_ring", f"{s}_trans_ring", dt(T[f].x), dt(T[f].y), H_ - 4.5, parent="plate_low")
    c("trans_lever", f"{s}.transform", f, s, f"Transform switch {n}", label="MUTE")
c("switch_meter", "meter.select", "F1746", "meter", "Meter shows program 1/2 or master", label="PGM 1/2", sublabel="MASTER")
c(
    "meter_window",
    "meter.window",
    "F147",
    "meter",
    "Level meter",
    leds=dict(count=24, note="two rows of twelve: from the rear three red, two yellow, seven green; the sign above lights red"),
)
LED = [T[f"F{n}"] for n in range(153, 224) if T.F.get(f"F{n}") and T[f"F{n}"].w < 2 and abs(T[f"F{n}"].h - 3.5) < 0.25]
seen = set()
LED = [q for q in LED if not ((k := (round(q.x), round(q.y))) in seen or seen.add(k))]
for q in LED:
    r = round((float(q.y) - 201.9) / 6.0)
    i = "left" if float(q.x) < 131 else "right"
    c(
        ("led_red", "led_red", "led_red", "led_amber", "led_amber")[r] if r < 5 else "led_green",
        f"meter.{i}_{r + 1}",
        (q.x, q.y),
        "meter",
        f"Meter lamp {i} {r + 1}",
        h_seat=0.1,
    )
for p, i, f, t in (
    ("lamp_red", "sub.led_clip", "F1790", "Sub: red"),
    ("lamp_yellow", "sub.led_mid", "F1792", "Sub: yellow"),
    ("lamp_green", "sub.led_low", "F1794", "Sub: green"),
    ("lamp_red", "sub.led_mute", "F1776", "Mute"),
    ("lamp_green", "effect.led_pgm1", "F1778", "Effect on program 1"),
    ("lamp_green", "effect.led_pgm2", "F1780", "Effect on program 2"),
    ("lamp_green", "effect.led_sub", "F1782", "Effect on sub"),
    ("lamp_red", "effect.led_clip", "F1784", "Return: red"),
    ("lamp_yellow", "effect.led_mid", "F1786", "Return: yellow"),
    ("lamp_green", "effect.led_low", "F1788", "Return: green"),
    ("lamp_red", "pgm1.led_mute", "F1774", "Transform mute 1"),
    ("lamp_red", "pgm2.led_mute", "F1796", "Transform mute 2"),
):
    c(p, i, f, i.split(".")[0], f"Lamp: {t}")
for s, x, n in (("pgm1", 91.8, "1"), ("pgm2", 171.2, "2")):
    c(
        "fader_cap",
        f"{s}.fader",
        (x, 242.1),
        s,
        f"Input fader {n}",
        label="LEVEL",
        slot=dict(x=x, y0=217.9, y1=270.4, w=2.98),
        scale=dict(x0=x - 15.4, x1=x + 15.4, y0=219.7, y1=264.3, ticks=11, major_every=10),
    )
c(
    "fader_cap",
    "master.crossfader",
    (131.5, 309.65),
    "master",
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=309.65, x0=105.2, x1=157.8, w=2.98),
    scale=dict(x0=109.2, x1=153.8, y0=296.6, y1=322.6, ticks=3),
)
c(
    "fader_cap",
    "master.phones_level",
    (237.7, 175.34),
    "master",
    "Headphone level",
    label="MAX",
    sublabel="MIN",
    slot=dict(x=237.69, y0=162.9, y1=188.6, w=2.98),
    scale=dict(x0=225.4, x1=250.0, y0=165.7, y1=185.6, ticks=3),
)
c(
    "fader_cap",
    "master.phones_mix",
    (227.8, 216.9),
    "master",
    "Headphone mix, program 1 to 2",
    label="PGM 1",
    sublabel="PGM 2",
    orientation="horizontal",
    slot=dict(y=216.85, x0=214.9, x1=240.7, w=2.98),
    scale=dict(x0=217.9, x1=237.7, y0=204.3, y1=229.4, ticks=3),
)


# front: drawing x counts from the left edge of the case, heights from its lower edge
def fr(part, i, f, name, **k):
    q = F[f] if isinstance(f, str) else None
    x, z = (df(float(q.x) + EX), df(float(q.y) + FOOT)) if q else f
    put(part, f"front.{i}", (x, z), "front", name, face="front", face_y=CY1 + 0.7, **k)


fr("rev_lever", "if1_rev", "F243", "Input fader 1 reverse", label="I.F. REV")
fr("rev_lever", "cf_rev", "F241", "Crossfader reverse", label="C.F. REV")
fr("rev_lever", "if2_rev", "F245", "Input fader 2 reverse", label="I.F. REV")
fr("knob", "if1_curve", "F231", "Input fader 1 curve", label="I.F. 1 CURVE")
fr("knob", "cf_curve", "F233", "Crossfader curve", label="C.F. CURVE")
fr("knob", "if2_curve", "F235", "Input fader 2 curve", label="I.F. 2 CURVE")
fr("trim_pot", "cut_left", "F237", "Crossfader cut, left", label="C.F.CUT CONTROL")
fr("trim_pot", "cut_right", "F239", "Crossfader cut, right", label="C.F.CUT CONTROL")
fr("jack_phones", "phones_635", "F247", "Headphones 6.35 mm", label="PHONES")
fr("jack_mini", "phones_35", "F301", "Headphones 3.5 mm", label="PHONES")
pf = lambda X, Y: (X / 7 - 6, Y / 7 - 6)  # the flat front and rear photos: 7 px per mm, 6 mm margin
for i, x in enumerate((340.3, 1504.5)):
    pl("handle", f"handle_{i + 1}", df((42.98, 208.76)[i] + EX), CY1 + 0.7, df(43.06 + FOOT), parent="front_sheet", face="front")
fx = lambda X: ph(X / 7 - 6 + EX, "FRONT", "photo laid on the drawing", 0.4)
fz = lambda Y: ph(90 - (Y / 7 - 6) + FOOT, "FRONT", "photo laid on the drawing", 0.4)
pl("front_cover", "front_cover", fx(185), CY1 + 0.7, fz(388), parent="front_sheet", face="front")
for i, (x, y) in enumerate(((232, 141), (922, 141), (1618, 139), (181, 221), (183, 554), (1645, 492))):
    pl(
        "screw_big",
        f"front_screw_{i + 1}",
        fx(x),
        CY1 + (1.5 if 3 <= i < 5 else 0.7),
        fz(y),
        parent="front_cover" if 3 <= i < 5 else "front_sheet",
        face="front",
    )


# rear
def re_(part, i, f, name, **k):
    q = R[f]
    put(part, f"rear.{i}", (db(float(q.x) + EX), db(float(q.y) + FOOT)), "rear", name, face="rear", face_y=CY0 - 0.7, **k)


for a, b, i, t, l in (
    ("F783", "F784", "box2", "To box 2", "TO BOX"),
    ("F785", "F786", "line6", "Line 6, from box", "LINE 6"),
    ("F787", "F788", "line4", "Line 4", "LINE 4"),
    ("F789", "F790", "phono2", "Phono 2 / line 2", "PHONO 2/LINE 2"),
    ("F791", "F792", "box1", "To box 1", "TO BOX"),
    ("F793", "F794", "line5", "Line 5, from box", "LINE 5"),
    ("F795", "F796", "line3", "Line 3", "LINE 3"),
    ("F797", "F798", "phono1", "Phono 1 / line 1", "PHONO 1/LINE 1"),
    ("F799", "F800", "line7", "Line 7", "LINE 7"),
    ("F805", "F806", "aux", "Aux out", "AUX"),
    ("F803", "F804", "send", "Effect send", "SEND"),
    ("F801", "F802", "return", "Effect return", "RTN"),
):
    re_("rca", i + "_l", a, t + ", left", label=l)
    re_("rca_red", i + "_r", b, t + ", right", label=l)
re_("xlr_out", "master_r", "F777", "Master out right, XLR", label="MASTER")
re_("xlr_out", "master_l", "F779", "Master out left, XLR", label="MASTER")
re_("combo", "mic", "F809", "Microphone", label="MIC")
re_("jack_booth", "booth_r", "F782", "Booth out right", label="BOOTH OUT")
re_("jack_booth", "booth_l", "F781", "Booth out left", label="BOOTH OUT")
re_("ground_post", "gnd_2", "F870", "Ground 2", label="GND")
re_("ground_post", "gnd_1", "F872", "Ground 1", label="GND")
re_("usb_b", "usb", "F810", "USB (MIDI)", label="USB(MIDI)")
re_("dc_in", "ac_in", "F774", "AC input 12 V", label="AC INPUT")
re_("power_switch", "power", "F771", "Power", label="POWER")
re_("select_key", "phono_line_2", "F765", "Phono 2 or line 2", label="LINE 2")
re_("select_key", "phono_line_1", "F768", "Phono 1 or line 1", label="LINE 1")
re_("switch_ctr", "ctr_2", "F761", "Control signal 2", label="CTR SELECT")
re_("switch_ctr", "ctr_1", "F764", "Control signal 1", label="CTR SELECT")
rp = lambda part, i, f, par="rear_sheet": pl(
    part, i, db(float(R[f].x) + EX), CY0 - 0.7, db(float(R[f].y) + FOOT), parent=par, face="rear"
)
for n, f in enumerate(("F901", "F904", "F907", "F910")):
    rp("screw_big", f"rear_screw_{n + 1}", f)
for n, f in enumerate(
    ("F874", "F877", "F880", "F883", "F886", "F889", "F892", "F895", "F898", "F1009", "F1012", "F1015", "F1018", "F1147", "F1162")
):
    rp("screw_sock", f"socket_screw_{n + 1}", f)
for n, f in enumerate(("F1021", "F1024")):
    rp("screw_mic", f"mic_screw_{n + 1}", f)
for n, f in enumerate(("F277", "F279", "F281", "F283")):
    rp("strip", f"strip_{n + 1}", f)
rp("serial_label", "serial_label", "F660")
pl(
    "yellow_dot",
    "yellow_dot",
    ph(257.4 - (1656 / 7 - 6), "REAR", "photo laid on the drawing", 0.4),
    CY0 - 0.7,
    ph(90 - (572 / 7 - 6) + FOOT, "REAR", "photo laid on the drawing", 0.4),
    parent="rear_sheet",
    face="rear",
)

# ==== 7. PRINT
A = Photo(f"{P.raw}/work/face.png", "TOP")
K1 = 0.8062 * 7


def word(t, X, Y, cap=2.1, col=WHT, gap=1.3, **k):
    P.text(t, A.word(t, X / K1 - 6, Y / K1 - 6, cap, gap=gap, mm=True), src="TOP", color=col, **k)


for t, X, Y, cap in (
    ("SUB", 248, 76, 3.2),
    ("LEVEL", 213, 106, 2.3),
    ("LINE 7", 147, 124, 2),
    ("MIC", 130, 183, 2),
    ("OPTION", 142, 244, 2),
    ("MIN", 229, 213, 2),
    ("MAX", 333, 211, 2),
    ("ISO HI", 211, 247, 2.3),
    ("MID", 209, 387, 2.3),
    ("LOW", 212, 527, 2.3),
    ("MUTE", 163, 621, 2.1),
    ("PGM 1", 579, 76, 3.2),
    ("TRIM", 544, 104, 2.3),
    ("LINE 1", 472, 103, 2),
    ("PHONO 1", 462, 119, 2),
    ("LINE 3", 446, 183, 2),
    ("LINE 5", 445, 233, 2),
    ("MIN", 560, 212, 2),
    ("MAX", 663, 211, 2),
    ("ISO HI", 542, 246, 2.3),
    ("MID", 540, 387, 2.3),
    ("LOW", 541, 527, 2.3),
    ("PGM 2", 974, 76, 3.2),
    ("TRIM", 875, 104, 2.3),
    ("LINE 2", 1081, 102, 2),
    ("PHONO 2", 1092, 119, 2),
    ("LINE 4", 1109, 182, 2),
    ("LINE 6", 1109, 233, 2),
    ("MIN", 892, 212, 2),
    ("MAX", 994, 211, 2),
    ("ISO HI", 873, 246, 2.3),
    ("MID", 872, 387, 2.3),
    ("LOW", 874, 527, 2.3),
    ("MASTER", 1206, 79, 2.6),
    ("MIN", 1223, 212, 2),
    ("MAX", 1327, 211, 2),
    ("BOOTH", 1199, 244, 2.3),
    ("MIN", 1224, 352, 2),
    ("MAX", 1327, 352, 2),
    ("AUX", 1200, 382, 2.3),
    ("MIN", 1223, 492, 2),
    ("MAX", 1327, 492, 2),
    ("PGM 1/2", 1183, 574, 2),
    ("SUB", 1197, 602, 2),
    ("RTN", 1219, 626, 2),
    ("MASTER", 1273, 645, 2),
    ("LOAD LEFT", 220, 690, 2.1),
    ("SET", 117, 710, 2.3),
    ("SCROLL", 221, 815, 2.1),
    ("CRATES", 221, 832, 2.1),
    ("LOAD RIGHT", 1332, 692, 2.1),
    ("SET", 1437, 712, 2.3),
    ("SCROLL", 1330, 817, 2.1),
    ("CRATES", 1330, 833, 2.1),
    ("EFFECT", 280, 901, 2.7),
    ("SEND", 231, 937, 2.3),
    ("MIN", 228, 1061, 2),
    ("MAX", 332, 1061, 2),
    ("RTN", 226, 1085, 2.3),
    ("DRY", 232, 1206, 2),
    ("WET", 329, 1206, 2),
    ("PGM 1", 182, 915, 2),
    ("PGM 2", 183, 1024, 2),
    ("SUB", 173, 1132, 2),
    ("MUTE", 688, 945, 2.4),
    ("MUTE", 863, 945, 2.4),
    ("PGM 1/2", 695, 1024, 2.4),
    ("MASTER", 857, 1024, 2.4),
    ("LEVEL", 550, 1216, 2.3),
    ("LEVEL", 999, 1217, 2.3),
    ("MAX", 1281, 971, 2),
    ("MIN", 1281, 1083, 2),
    ("PGM 1", 1262, 1346, 2),
    ("PGM 2", 1375, 1346, 2),
    ("PROFESSIONAL MIXING CONTROLLER", 296, 1898, 2.0),
):
    word(t, X, Y, cap)
for x in (231, 561, 892):
    for y in (351, 491, 632):
        word("-∞", x, y, 2.0)
        word("+10dB", x + 103, y, 2.0)
P.brand([19.5, 322.5, 73.5, 329.5], "TOP", "model name in outline letters")
P.brand([201.5, 323.5, 244.5, 333.5], "TOP", "maker logo, red")
P.brand([126.5, 183.5, 137.8, 196.6], "TOP", "maker sign in the meter window, lights red", level=0.1)
line = lambda x0, y0, x1, y1, w=0.35, col=WHT, src="TOP", **k: P.print(
    "printed_line",
    [min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)],
    src,
    points=[[f2(x0), f2(y0)], [f2(x1), f2(y1)]],
    line_mm=w,
    color=col,
    **k,
)
for x in (65.9, 131.4, 197.3):
    line(x, 4.0, x, 111.9, 0.85, RED, note="red divider")
for x in (65.7, 196.8):
    line(x, 145.7, x, 296.2, 0.85, RED, note="red divider")
line(131.2, 147.6, 131.2, 171.6, 0.85, RED, note="red divider")
for x in (91.8, 171.2):
    for i in range(11):
        y = 219.75 + 4.455 * i
        o, n = (15.4, 0.45) if i in (0, 10) else (14.3, 0.32)
        line(x - o, y, x - 1.75, y, n)
        line(x + 1.75, y, x + o, y, n)
for a in ("F20", "F22", "F24", "F26", "F28", "F30", "F56", "F58", "F60", "F66", "F68", "F70"):
    q = T[a]
    line(float(q.x), float(q.y0), float(q.x), float(q.y1), 0.4, src="M5")
for a in ("F99", "F101", "F107", "F109", "F116", "F118"):
    q = T[a]
    line(float(q.x0), float(q.y), float(q.x1), float(q.y), 0.4, src="M5")


def phones(x, y, k, src="F135", bars=("F130", "F132", "F127", "F128")):
    o = T[src]
    outs = []
    for f in (src,) + bars:
        if T.F.get(f) and T.F[f].get("pts"):
            outs.append([[f2(x + (a - float(o.x)) * k), f2(y + (b - 157.5) * k)] for a, b in T.F[f]["pts"]])
    X, Y = [p[0] for r in outs for p in r], [p[1] for r in outs for p in r]
    P.print(
        "printed_icon",
        [min(X), min(Y), max(X), max(Y)],
        "TOP",
        icon="headphones: band and two ear pieces",
        outlines=outs,
        color=WHT,
    )


phones(238.2, 157.1, 0.72)
phones(227.9, 197.2, 0.76)
phones(206.8, 88.2, 0.72)
tri = lambda x, y, dx, dy: P.print(
    "printed_icon",
    [f2(x - 1.5), f2(y - 1.5), f2(x + 1.5), f2(y + 1.5)],
    "TOP",
    icon="triangle",
    outlines=[
        [
            [f2(x + dx * 1.5), f2(y + dy * 1.5)],
            [f2(x - dx * 1.5 + dy * 1.6), f2(y - dy * 1.5 + dx * 1.6)],
            [f2(x - dx * 1.5 - dy * 1.6), f2(y - dy * 1.5 - dx * 1.6)],
        ]
    ],
    color=WHT,
)
for x in (91.8, 171.2):
    tri(x, 151.8, 0, -1)
    tri(x, 183.1, 0, 1)
tri(220.8, 198.3, -1, 0)
tri(236.1, 198.3, 1, 0)
for x in (20.9, 242.6):
    tri(x, 116.5, 0, 1)
    P.print(
        "printed_icon",
        [x - 1.8, 118.4, x + 1.8, 121.1],
        "TOP",
        icon="key pressed in",
        outlines=[
            [
                [x - 1.2, 118.4],
                [x + 1.2, 118.4],
                [x + 1.2, 120.4],
                [x + 1.8, 120.4],
                [x + 1.8, 121.1],
                [x - 1.8, 121.1],
                [x - 1.8, 120.4],
                [x - 1.2, 120.4],
            ]
        ],
        color=WHT,
    )
for f in (
    "F1716",
    "F1715",
    "F1714",
    "F1713",
    "F1720",
    "F1719",
    "F1718",
    "F1717",
    "F1724",
    "F1723",
    "F1722",
    "F1721",
    "F1728",
    "F1727",
    "F1726",
    "F1710",
    "F1729",
):
    x, y = float(T[f].x), float(T[f].y)
    L = []
    for i in range(11):
        a = math.radians(-150 + 30 * i)
        e = 11.6 if i in (0, 10) else 10.5
        L.append([f2(x + 8.9 * math.sin(a)), f2(y - 8.9 * math.cos(a)), f2(x + e * math.sin(a)), f2(y - e * math.cos(a))])
    P.print(
        "printed_lines",
        [f2(x - 11.6), f2(y - 11.6), f2(x + 11.6), f2(y + 11.6)],
        "TOP",
        points=L,
        line_mm=0.5,
        color=WHT,
        note="scale: eleven lines, the two ends longer",
    )
P.print(
    "printed_dots",
    [209.5, 95.0, 220.5, 106.5],
    "TOP",
    points=[[210.1, 95.6], [211.3, 100.5], [214.7, 104.0], [219.4, 105.4]],
    dot_mm=1.1,
    color=WHT,
)
MID = 0.13
for f in ("F1160", "F1161", "F1162", "F1202", "F1203", "F1204", "F1244", "F1245", "F1246", "F1247", "F1248", "F1249", "F1266"):
    ink(P, T, [f], "M5", "#5d6168", "grey field under a key", level=MID)
for f, t in (
    ("F1160", "SAMPLER 1"),
    ("F1161", "SAMPLER 2"),
    ("F1162", "SAMPLER 3"),
    ("F1202", "SAMPLER 1"),
    ("F1203", "SAMPLER 2"),
    ("F1204", "SAMPLER 3"),
    ("F1245", "AUTO"),
    ("F1247", "AUTO"),
    ("F1266", "SHIFT"),
):
    q = T[f]
    w = {"S": 12.2, "A": 6.6}[t[0]] if t != "SHIFT" else 7.8
    P.text(
        t,
        [f2(float(q.x) - w / 2), f2(float(q.y) - 0.85), f2(float(q.x) + w / 2), f2(float(q.y) + 0.85)],
        src="M5",
        color="#101012",
        level=MID + 0.02,
    )
for t, x, y, w in (
    ("1", 68.6, 116.3, 1.3),
    ("2", 90.5, 116.3, 1.5),
    ("3", 112.5, 116.3, 1.5),
    ("CUE", 117.8, 119.2, 6.0),
    ("CUE", 145.2, 119.2, 6.0),
    ("1", 150.1, 116.3, 1.3),
    ("2", 172.0, 116.3, 1.5),
    ("3", 193.9, 116.3, 1.5),
    ("IN", 67.7, 129.6, 3.3),
    ("OUT", 89.5, 129.6, 5.0),
    ("ACT", 111.5, 129.6, 5.2),
    ("LOOP", 117.2, 135.5, 8.3),
    ("LOOP", 145.8, 135.5, 8.3),
    ("IN", 150.9, 129.6, 3.3),
    ("OUT", 172.7, 129.6, 5.0),
    ("ACT", 194.6, 129.6, 5.2),
):
    cap = 2.6 if len(t) in (3, 4) and t[0] in "CL" else 2.0
    P.text(
        t,
        [f2(x - w / 2), f2(y - cap / 2), f2(x + w / 2), f2(y + cap / 2)],
        src="M5",
        color=WHT,
        level=MID,
        note="thin technical letters",
    )
P.print(
    "printed_path",
    [44.9, 140.0, 218.1, 147.0],
    "TOP",
    points=[
        [44.9, 141.9],
        [60, 143.6],
        [80, 145.2],
        [105, 146.3],
        [131.5, 146.7],
        [158, 146.3],
        [183, 145.2],
        [203, 143.6],
        [218.1, 141.9],
    ],
    line_mm=0.35,
    color="#c9cacd",
    level=MID,
    note="bright edge of the field",
)
for i, t in enumerate(("10", "5", "3", "1", "0", "-1", "-3", "-5", "-7", "-10", "-15", "-30")):
    y = 201.9 + 5.99 * i
    w = 0.5 + 1.35 * len(t)
    P.text(t, [f2(131.5 - w / 2), f2(y - 1.0), f2(131.5 + w / 2), f2(y + 1.0)], src="TOP", color="#d9d9db", level=0.1)
P.text("(dB)", [128.4, 271.1, 134.6, 273.5], src="TOP", color="#d9d9db", level=0.1)
for t, x in (("L", 117.4), ("R", 125.3), ("L", 137.2), ("R", 145.1)):
    P.text(t, [f2(x - 0.9), 275.7, f2(x + 0.9), 278.3], src="TOP", color="#85878a", level=0.1)
P.print("printed_frame", [111.6, 181.1, 151.4, 282.5], "TOP", line_mm=0.3, color="#85878a", level=0.1)
# front words
B = Photo(f"{P.raw}/work/front.png", "FRONT")
C_ = Photo(f"{P.raw}/work/rear.png", "REAR")


def fw(t, X, Y, cap=1.9):
    a, b, c_, d = B.word(t, *pf(X, Y), cap, gap=1.3, mm=True)
    P.text(t, [f2(a + EX), f2(90 - d + FOOT), f2(c_ + EX), f2(90 - b + FOOT)], src="FRONT", face="front", color=WHT)


for t, X, Y, *cap in (
    ("I.F. REV", 586, 210),
    ("C.F. REV", 834, 210),
    ("I.F. REV", 1252, 210),
    ("OFF", 657, 254),
    ("ON", 651, 283),
    ("OFF", 992, 254),
    ("ON", 986, 283),
    ("OFF", 1326, 254),
    ("ON", 1320, 283),
    ("I.F. 1 CURVE", 588, 321),
    ("C.F. CURVE", 922, 321),
    ("I.F. 2 CURVE", 1255, 321),
    ("MIN", 534, 512),
    ("MAX", 648, 512),
    ("MIN", 871, 512),
    ("MAX", 979, 512),
    ("MIN", 1200, 512),
    ("MAX", 1314, 512),
    ("C.F.CUT CONTROL", 916, 574),
    ("PHONES", 1654, 335),
):
    fw(t, X, Y)
fl = lambda x0, z0, x1, z1, w=0.35, face="front", src="M6", col=WHT: P.print(
    "printed_line",
    [f2(min(x0, x1)), f2(min(z0, z1)), f2(max(x0, x1)), f2(max(z0, z1))],
    src,
    face=face,
    points=[[f2(x0), f2(z0)], [f2(x1), f2(z1)]],
    line_mm=w,
    color=col,
)
for x in (96.1, 155.7):
    fl(x + EX, 11.0 + FOOT, x + EX, 61.0 + FOOT)
for cx in (78.26, 125.9, 173.54):
    P.print(
        "printed_dots",
        [f2(cx + EX - 12), 24 + FOOT, f2(cx + EX + 12), 48.5 + FOOT],
        "M6",
        face="front",
        points=[
            [
                f2(cx + EX + 11.05 * math.sin(math.radians(-150 + 30 * i))),
                f2(36.07 + FOOT + 11.05 * math.cos(math.radians(-150 + 30 * i))),
            ]
            for i in range(11)
        ],
        dot_mm=1.32,
        color=WHT,
    )
for cx in (78.26, 125.9, 173.54):
    fl(cx + EX + 5.1, 59.9 + FOOT, cx + EX + 5.6, 59.9 + FOOT, 0.7)
    fl(cx + EX + 5.1, 55.9 + FOOT, cx + EX + 5.6, 55.9 + FOOT, 0.7)
for cx in (106.05, 145.75):
    P.print(
        "printed_lines",
        [f2(cx + EX - 6.2), f2(36.07 + FOOT - 6.2), f2(cx + EX + 6.2), f2(36.07 + FOOT + 6.2)],
        "FRONT",
        face="front",
        points=[
            [
                f2(cx + EX + a * math.sin(math.radians(t))),
                f2(36.07 + FOOT + a * math.cos(math.radians(t))),
                f2(cx + EX + b * math.sin(math.radians(t))),
                f2(36.07 + FOOT + b * math.cos(math.radians(t))),
            ]
            for t in range(-150, 151, 30)
            for a, b in ((4.1, 6.0),)
        ],
        line_mm=0.3,
        color=WHT,
    )
for cx in (78.26, 173.54):
    P.print(
        "printed_path",
        [f2(cx + EX - 11.4), 18.4 + FOOT, f2(cx + EX - 4.0), 20.7 + FOOT],
        "M6",
        face="front",
        points=[[f2(cx + EX + a), f2(b + FOOT)] for a, b in ((-11.3, 18.6), (-7.5, 18.7), (-5.5, 19.3), (-4.1, 20.5))],
        line_mm=0.35,
        color=WHT,
        note="soft curve",
    )
    P.print(
        "printed_path",
        [f2(cx + EX + 4.0), 18.4 + FOOT, f2(cx + EX + 11.4), 20.7 + FOOT],
        "M6",
        face="front",
        points=[[f2(cx + EX + a), f2(b + FOOT)] for a, b in ((4.2, 18.6), (5.0, 20.5), (11.4, 20.5))],
        line_mm=0.35,
        color=WHT,
        note="sharp curve",
    )
q = 125.9 + EX
for pts, t in (
    (((-11.3, 20.5), (-9.0, 20.5), (-5.5, 18.6), (-4.0, 18.6)), "cross"),
    (((-11.3, 18.6), (-9.0, 18.6), (-5.5, 20.5), (-4.0, 20.5)), "cross"),
    (((4.3, 18.6), (5.4, 20.5), (10.2, 20.5), (11.3, 18.6)), "table"),
    (((-19.9, 23.3), (-19.9, 15.6), (-19.0, 14.5), (-17.2, 14.5)), "bracket"),
    (((19.9, 23.3), (19.9, 15.6), (19.0, 14.5), (17.2, 14.5)), "bracket"),
    (((-22.5, 25.4), (-21.2, 28.3), (-17.2, 28.3)), "cut sign"),
    (((-20.6, 27.0), (-17.4, 27.0)), "arrow"),
    (((22.5, 25.4), (21.2, 28.3), (17.2, 28.3)), "cut sign"),
    (((20.6, 27.0), (17.4, 27.0)), "arrow"),
):
    X, Y = [q + a for a, _ in pts], [b + FOOT for _, b in pts]
    P.print(
        "printed_path" if len(pts) > 2 else "printed_line",
        [f2(min(X)), f2(min(Y)), f2(max(X)), f2(max(Y))],
        "M6",
        face="front",
        points=[[f2(a), f2(b)] for a, b in zip(X, Y)],
        line_mm=0.35 if t != "arrow" else 0.7,
        color=WHT,
        note=t,
    )
# rear words
GR = "#dedee0"
FIX = {
    "TO BOX": 8.4,
    "LINE 6": 7.0,
    "LINE 5": 7.0,
    "LINE 4": 9.0,
    "LINE 3": 9.0,
    "LINE 7": 9.1,
    "(FROM BOX)": 11.3,
    "PHONO 2/LINE 2": 19.4,
    "PHONO 1/LINE 1": 21.3,
    "LINE 2": 6.1,
    "LINE 1": 6.1,
    "PHONO 2": 9.0,
    "PHONO 1": 9.0,
    "OFF  LINE4  PHONO2/LINE2": 26.7,
    "OFF  LINE3  PHONO1/LINE1": 26.3,
    "WARNING ; SHOCK HAZARD - DO NOT OPEN.": 44.9,
    "AVIS ; RISQUE DE CHOC ELECTRIQUE": 37.9,
    "- NE PAS OUVRIR.": 17.7,
    "MADE IN MALAYSIA UNDER LICENCE": 35.6,
    "OF VESTAX TOKYO, JAPAN": 26.1,
    "RISK OF ELECTRIC": 18.1,
    "SHOCK. DO NOT OPEN": 19.6,
    "EFFECT": 15.0,
    "L": 1.25,
    "R": 1.5,
}  # words that stand too close together for the word finder: width read on the flat photo
Y_ = lambda Y: (Y - 749) / 7 - 6


def rw(t, X, Y, cap=1.7):
    a, b, c_, d = (0, Y_(Y) - cap / 2, 0, Y_(Y) + cap / 2) if t in FIX else C_.word(t, *pf(X, Y - 749), cap, gap=1.5, mm=True)
    w = FIX.get(t)
    a, c_ = ((X / 7 - 6) - w / 2, (X / 7 - 6) + w / 2) if w else (a, c_)
    P.text(t, [f2(257.4 - c_), f2(90 - d + FOOT), f2(257.4 - a), f2(90 - b + FOOT)], src="REAR", face="rear", color=GR)


for t, X, Y, *cap in (
    ("PROFESSIONAL MIXING CONTROLLER", 718, 889),
    ("WARNING ; SHOCK HAZARD - DO NOT OPEN.", 1128, 882),
    ("AVIS ; RISQUE DE CHOC ELECTRIQUE", 1105, 898),
    ("- NE PAS OUVRIR.", 1038, 913),
    ("CAUTION", 1446, 882, 2.3),
    ("RISK OF ELECTRIC", 1446, 900, 1.5),
    ("SHOCK. DO NOT OPEN", 1446, 916, 1.5),
    ("INPUT", 905, 946, 3),
    ("TO BOX", 405, 954),
    ("LINE 6", 470, 954),
    ("(FROM BOX)", 535, 955, 1.5),
    ("LINE 4", 614, 953, 2),
    ("PHONO 2/LINE 2", 734, 953, 2),
    ("TO BOX", 1002, 954),
    ("LINE 5", 1068, 954),
    ("(FROM BOX)", 1132, 955, 1.5),
    ("LINE 3", 1212, 953, 2),
    ("PHONO 1/LINE 1", 1331, 953, 2),
    ("LINE 7", 1510, 953, 2),
    ("MIC", 1641, 966, 1.9),
    ("SUB", 1731, 957, 2.8),
    ("PGM 2", 317, 990, 2.8),
    ("PGM 1", 913, 990, 2.8),
    ("L", 664, 981),
    ("R", 664, 1132),
    ("L", 1264, 981),
    ("R", 1264, 1132),
    ("L", 1558, 983),
    ("R", 1558, 1132),
    ("Vestax Corporation", 198, 1032, 2.6),
    ("MADE IN MALAYSIA UNDER LICENCE", 200, 1063, 1.5),
    ("OF VESTAX TOKYO, JAPAN", 168, 1080, 1.5),
    ("CTR SELECT", 304, 1106, 1.5),
    ("OFF  LINE4  PHONO2/LINE2", 342, 1157, 1.5),
    ("CTR SELECT", 901, 1105, 1.5),
    ("OFF  LINE3  PHONO1/LINE1", 938, 1157, 1.5),
    ("LINE 2", 813, 1079, 1.5),
    ("LINE 1", 1410, 1079, 1.5),
    ("PHONO 2", 801, 1151, 1.6),
    ("PHONO 1", 1408, 1151, 1.6),
    ("OUTPUT", 735, 1174, 3),
    ("EFFECT", 1264, 1174, 2.8),
    ("R", 481, 1191, 2),
    ("L", 640, 1191, 2),
    ("GND", 913, 1211, 2),
    ("R", 803, 1255),
    ("L", 916, 1255),
    ("POWER", 155, 1233, 2.8),
    ("OFF", 81, 1262),
    ("ON", 81, 1291),
    ("AC INPUT ~", 310, 1233, 2.5),
    ("12V 1.2A", 309, 1262, 2.5),
    ("L", 1111, 1200),
    ("R", 1111, 1350),
    ("L", 1264, 1204),
    ("R", 1264, 1352),
    ("GND", 1414, 1262, 2),
    ("SERIAL NO.", 1569, 1185),
    ("USB(MIDI)", 1586, 1270, 2.4),
    ("MASTER", 557, 1392, 2.1),
    ("BOOTH OUT", 861, 1392, 2.1),
    ("AUX", 1056, 1381, 2.1),
    ("SEND", 1212, 1381, 2.1),
    ("RTN", 1315, 1381, 2.1),
):
    if t != "Vestax Corporation":
        rw(t, X, Y, *cap)
rl = lambda x0, z0, x1, z1, w=0.4: fl(x0 + EX, z0 + FOOT, x1 + EX, z1 + FOOT, w, "rear", "M7", GR)
for x0, x1, z in (
    (136.0, 248.4, 69.2),
    (4.2, 120.8, 69.2),
    (162.5, 222.0, 35.8),
    (94.7, 142.3, 35.8),
    (51.5, 69.1, 35.8),
    (85.7, 92.8, 35.8),
    (4.2, 48.5, 35.8),
    (210.7, 248.2, 52.6),
):
    rl(x0, z, x1, z)
for x, z0, z1 in ((146.75, 51.3, 64.7), (61.55, 51.3, 64.7), (49.65, 3.4, 68.0), (93.45, 3.1, 36.0), (137.9, 37.0, 68.0)):
    rl(x, z0, x, z1)
for X in (781, 1381):
    gx, gz = 257.4 - (X / 7 - 6), 90 - (470 / 7 - 6) + FOOT
    P.print(
        "printed_path",
        [f2(gx - 2.3), f2(gz - 2.3), f2(gx + 2.3), f2(gz + 2.3)],
        "REAR",
        face="rear",
        points=[
            [f2(gx + 2.25 * math.cos(math.radians(a))), f2(gz + 2.25 * math.sin(math.radians(a)))] for a in range(0, 361, 20)
        ],
        line_mm=0.3,
        color=GR,
        note="ground sign: ring",
    )
    for w, dz in ((1.4, 0), (0.9, -0.6), (0.4, -1.2)):
        P.print(
            "printed_line",
            [f2(gx - w), f2(gz + dz), f2(gx + w), f2(gz + dz)],
            "REAR",
            face="rear",
            points=[[f2(gx - w), f2(gz + dz)], [f2(gx + w), f2(gz + dz)]],
            line_mm=0.3,
            color=GR,
        )
    P.print(
        "printed_line",
        [f2(gx), f2(gz), f2(gx), f2(gz + 1.6)],
        "REAR",
        face="rear",
        points=[[f2(gx), f2(gz)], [f2(gx), f2(gz + 1.6)]],
        line_mm=0.3,
        color=GR,
    )
for X, Y, up in ((110, 512, 1), (110, 544, 0), (755, 400, 1), (1360, 400, 1), (773, 330, 0), (1379, 330, 0)):
    gx, gz = 257.4 - (X / 7 - 6), 90 - (Y / 7 - 6) + FOOT
    h = 1.5 if up else 0.55
    P.print(
        "printed_icon",
        [f2(gx - 1.4), f2(gz - 0.6), f2(gx + 1.4), f2(gz - 0.2 + h)],
        "REAR",
        face="rear",
        icon="key out" if up else "key in",
        outlines=[
            [
                [f2(gx + a), f2(gz + b)]
                for a, b in (
                    (-1.4, -0.6),
                    (1.4, -0.6),
                    (1.4, -0.2),
                    (0.9, -0.2),
                    (0.9, h - 0.2),
                    (-0.9, h - 0.2),
                    (-0.9, -0.2),
                    (-1.4, -0.2),
                )
            ]
        ],
        color=GR,
    )
fr_ = lambda f: P.print(
    "printed_frame",
    [f2(float(R[f].x0) + EX), f2(float(R[f].y0) + FOOT), f2(float(R[f].x1) + EX), f2(float(R[f].y1) + FOOT)],
    "M7",
    face="rear",
    line_mm=0.35,
    corner_r=0.8,
    color=GR,
)
fr_("F394")
fr_("F247")
P.print("printed_frame", [210.7 + EX, 47.2 + FOOT, 248.3 + EX, 58.1 + FOOT], "M7", face="rear", line_mm=0.35, color=GR)
for cx in (35.7, 66.3):
    P.print(
        "printed_icon",
        [cx - 3.9 + EX, 71.4 + FOOT, cx + 3.9 + EX, 78.5 + FOOT],
        "M7",
        face="rear",
        icon="warning triangle",
        outlines=[[[cx - 3.9 + EX, 71.4 + FOOT], [cx + 3.9 + EX, 71.4 + FOOT], [cx + EX, 78.5 + FOOT]]],
        color=GR,
    )
P.brand([170.0 + EX, 70.3 + FOOT, 216.0 + EX, 79.6 + FOOT], "REAR", "maker logo and model name", face="rear")
P.brand([225.0 + EX, 53.4 + FOOT, 247.0 + EX, 57.4 + FOOT], "REAR", "maker name", face="rear")
P.brand([238.5 + EX, 38.0 + FOOT, 248.0 + EX, 45.2 + FOOT], "REAR", "conformity mark", face="rear")
P.brand([241.0 + EX, 3.0 + FOOT, 249.0 + EX, 14.5 + FOOT], "REAR", "crossed-out bin", face="rear")

# ==== 8. CAMERAS, GAPS, BRIEF
for k, f in (("ANG", "cam-ang"), ("WHOLE", "cam-whole"), ("B_LEFT", "cam-left"), ("B_FRONT", "cam-front"), ("REARA", "cam-rear")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "Underside (bottom): pictures were looked for, none found. Feet and screws are only known from the front and rear photos.",
    "Left and right end, straight: pictures were looked for, none found; slanted photos show both ends plain, with two small holes under the edge of the left one.",
    "Inside: one photo with the fader plate taken off; the inside is not part of this packet.",
    "The maker's manual names a page of specifications that is missing in the file. Size and weight come from product data typed by a user; 330 mm is the depth of the case, the top is 342 mm deep.",
    "The manual draws the red edition: words, fader scales and headphone signs of the black one differ and were measured on photos.",
]
P.brief = dict(
    summary="Two-channel battle mixer: a silver top with bent-down ends on a black steel case, mirror-black plates with red lines, twelve lit MIDI keys in the middle, two transform switches, chrome handles at the front.",
    start_from="New shapes; only the kind of build is like the PMC-05Pro III.",
    new_shapes=[
        "Silver top whose left and right edges bend down.",
        "Bell-shaped knob with a white foot ring.",
        "Transform switch: ball and wedge in a dished ring.",
        "Chrome handles, bat levers, knurled ground posts.",
    ],
)
P.play = [
    "Crossfader and two input faders; levers on the front reverse them, knobs beside them set the curve.",
    "Transform switches cut a channel when flicked.",
    "MIDI keys: cue 1 to 3, loop in, out and on for both decks; SHIFT changes the layer from blue to red.",
    "Scroll knobs move through the crates; push to load.",
    "Headphones: knob chooses the source, sliders set level and mix.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
