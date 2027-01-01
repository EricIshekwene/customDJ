"""Numark M4 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
Version: the current black one with light grey EQ knobs and red level lamps. The older grey and all-black ones have the same case and places.
"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-m4"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/M4_QuickStart.pdf"
P.source("TOP", MAN, page=6, title="Quickstart guide p.6: top view drawing", tag="drw", tol=0.3)
P.source("GR", MAN, page=5, title="Quickstart guide p.5: rear view drawing", tag="drw", tol=0.5)
P.source("GC", MAN, page=4, title="Quickstart guide p.4: connection diagram")
P.source("GS", MAN, page=23, title="Quickstart guide p.23: specifications")
P.source(
    "SPEC",
    url="https://www.getinthemix.com/dj-equipment/dj-mixers/numark-m4-mixer_1.htm",
    title="Shop page with size and weight; the maker page gives none",
    kind="page",
)
for k, f, t in (
    ("ORTHO", "numark_M4_TopDown_WEB.jpg", "Maker picture, straight from above, 1200 px"),
    ("ANGLE", "numark_M4_Angle_WEB.jpg", "Maker picture, three-quarter view, 1200 px"),
    ("REAR", "numark_M4_Back_WEB.jpg", "Maker picture, straight rear, 1200 px"),
    ("K61", "audiofanzine_numark-m4-6603461.jpg", "Used current unit straight from above, 4000 px"),
    ("K62", "audiofanzine_numark-m4-6603462.jpg", "Used current unit, 4000 px"),
    ("K64", "audiofanzine_numark-m4-6603464.jpg", "Used current unit beside a controller, 4000 px"),
    ("K78", "audiofanzine_numark-m4-black-4659978.jpg", "Used current unit, rear half close up, 2560 px"),
    ("K75", "audiofanzine_numark-m4-black-4659975.jpg", "Used current unit, front half close up, 2560 px"),
    ("UR", "audiofanzine_numark-m4-black-4659981.jpg", "Used current unit, rear, 2560 px"),
    ("K96", "audiofanzine_numark-m4-black-6627996.jpg", "Current unit from above, 2258 x 3188 px"),
    ("F2D", "marktplaats_2d12afd7-1055-43e2-bf8c-315b16165c39.jpg", "Used current unit from the front, 1600 px"),
    ("GREYA", "audiofanzine_numark-m4-94154.jpg", "Maker picture of the grey version, three-quarter view"),
    ("GREYT", "co_m4_top_jpg.jpg", "Maker picture of the grey version, straight from above"),
    ("GREYR", "co_m4_back__jpg.jpg", "Maker picture of the grey version, rear"),
    ("BLKA", "audiofanzine_numark-m4-black-221925.jpg", "Maker picture of the all-black version, three-quarter view"),
    ("BLKT", "co_n_m4_i_1.jpg", "Maker picture of the all-black version from above"),
    ("G17", "audiofanzine_numark-m4-6146917.jpg", "Used grey unit from the front, 2000 px"),
    ("G18", "audiofanzine_numark-m4-6146918.jpg", "Used grey unit, left end, 2560 px"),
    ("G19", "audiofanzine_numark-m4-6146919.jpg", "Used grey unit, right end, 2560 px"),
    ("G20", "audiofanzine_numark-m4-6146920.jpg", "Used grey unit, rear close up"),
    ("G21", "audiofanzine_numark-m4-6146921.jpg", "Used grey unit, rear with its adapter"),
):
    P.source(k, f, title=t)
T = P.drawing("work/top.json", "TOP")
top = lambda v, how=None, tol=0.3: drw(v, "TOP", how, tol)
gr = lambda v, how=None, tol=0.5: drw(v, "GR", how, tol)
pic = lambda v, how, tol=0.4: photo(v, "K61", how + " (laid flat, 9 px a mm)", tol)
rea = lambda v, how, tol=0.5: photo(v, "REAR", how + " (3.0 px a mm)", tol)
use = lambda v, how, tol=0.5, s="K78": photo(v, s, how, tol)
R2 = lambda v: round(v, 2)
# the rear wall on the maker picture: px -> mm. x is tied to the sockets of the drawing, z to the case bottom and the plate as the solved picture gives them
rx = lambda px: R2(50.18 + (814 - px) / 3.0)
FO, TOPZ = 12.1, 83.7
rz_ = lambda py: R2(FO + (494 - py) / 3.07)
W, D = top(244.0, "plate outline; the drawing is scaled on this published width", 0.5), top(
    293.6, "plate 276.1 deep and the bent apron in front of it", 0.8
)
FOOT, PLATE = gr(FO, "foot under the case", 0.8), rea(1.6, "edge of the top plate; the drawing shows 2.0", 0.3)
H = photo(
    TOPZ,
    "ANGLE+GR",
    "foot of the drawing and 71.6 of case on the solved picture; the rear drawing shows 89.2, which does not fit the pictures",
    1.0,
)
w, d, h, foot, plate = map(float, (W, D, H, FOOT, PLATE))
XC = w / 2
PD = 276.12
under = R2(h - plate)
BX, BY = 17.3, 8.4
# PROFILE
BR = 7.1  # outside radius of the bend, fitted to the marks on both ends
AP = [(R2(276.1 + BR * math.sin(math.radians(a))), R2(h - BR * (1 - math.cos(math.radians(a))))) for a in range(0, 73, 9)] + [
    (293.6, R2(h - 38.4))
]  # outside of the bent apron: y, z
FRONT = [(292.3, h - 38.4), (292.3, foot)]  # lower front wall: y, z from the apron down to the bottom
# END
P.identity = dict(
    brand="Numark",
    model="M4",
    maker="Numark (inMusic Brands)",
    category="mixer",
    decks=0,
    mixer_channels=3,
    status="current",
    naming='Show as "in the style of a 3-channel scratch mixer"; never as the maker\'s product.',
    colours=["black", "grey with a black field (older version)", "all black (older version)"],
)
FEET = [(41.2, 28.0), (202.3, 28.0), (41.2, 250.0), (202.3, 250.0)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(3.5, "plate corners", 0.4),
    wall_y=dict(rear=BY, front=R2((FRONT[0][0] + FRONT[1][0]) / 2)),
    published=dict(
        width_mm=pub(244, "SPEC", "9.6 in"),
        depth_mm=pub(305, "SPEC", "12 in, over the headphone socket"),
        height_mm=pub(102, "SPEC", "4 in, over the knobs"),
        weight_kg=pub(3.0, "SPEC"),
    ),
    measured=dict(
        plate_depth_mm=top(PD, "plate without the apron"), case_width_mm=photo(R2(w - 2 * BX), "REAR", "wall to wall", 1.5)
    ),
    feet=dict(
        count=4,
        dia_mm=20.2,
        centres_mm=[list(q) for q in FEET],
        note="x and shape from the rear drawing and picture; the depth of the places is an estimate, no picture from below was found",
    ),
    engine=dict(
        body_color="#1a1a1b",
        face_color="#1a1a1b",
        top_color="#1b1b1c",
        legend_color="#e6e7e9",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="case and top plate",
        material="steel sheet",
        finish="black powder coat, fine grain, half matt",
        color="#1b1b1c",
        src="K78+K75",
    ),
    dict(part="EQ knobs", material="plastic", finish="light grey, satin", color="#b9bfc3", src="K78"),
    dict(part="other knobs and caps", material="plastic", finish="black, half gloss", color="#121213", src="K78"),
]
P.specs = dict(
    power="10 V AC, 500 mA adapter",
    weight_kg=3.0,
    eq="bass +12/-35 dB, mid +12/-25 dB, treble +12/-20 dB",
    headphones="0.5 W into 47 ohm",
    rack="four slots for a 19 inch frame at 148.6 mm spacing",
)
P.io = [
    dict(panel="front", what="headphones 6.35 mm", count=1),
    dict(panel="rear", what="RCA stereo inputs", count=6),
    dict(panel="rear", what="RCA stereo outputs: master, record", count=2),
    dict(panel="rear", what="microphone 6.35 mm", count=1),
    dict(panel="rear", what="ground post", count=1),
    dict(panel="rear", what="line or phono switch", count=2),
    dict(panel="rear", what="10 V AC inlet and power switch", count=1),
]
KN = dict(big=16.8, small=16.9)
P.check("overall height, desk to the top of the large knobs", h + KN["big"], 102, "SPEC", 2.0)
P.check("RCA pitch across on the drawing against the usual 14 mm", 14.13, 14.0, "GR", 1.5)
P.check("depth to the end of the headphone socket", 292.3 + 8.0, 305, "SPEC", 6.0)

# ---- case ----------------------------------------------------------------------------------------------------------------
CW = R2(w - 2 * BX)
RX = lambda x: R2(x - XC)
YREAR = BY
CY = R2((BY + FRONT[0][0]) / 2)
ly = lambda y: R2(y - CY)
RCX = [
    (50.18, "ch1.phono", "PHONO"),
    (64.61, "ch1.line", "LINE"),
    (80.57, "ch2.line_a", "LINE A"),
    (94.6, "ch2.line_b", "LINE B"),
    (110.67, "ch3.phono", "PHONO"),
    (124.8, "ch3.line", "LINE"),
    (140.96, "out.record", "RECORD"),
    (155.08, "out.master", "MASTER"),
]
ZL, ZR = rz_(400), rz_(443)
hole = lambda x, z, dia: dict(cyl=[dia, 4], at=[RX(x), ly(BY) - 1.5, R2(z - foot)], axis=[0, 1, 0], cut=True)
sq = lambda x, z, a, b: dict(box=[a, 4, b], at=[RX(x), ly(BY) + 0.5, R2(z - foot - b / 2)], cut=True)
hh = R2(under - foot)
s = 1.1
OUT = [
    [ly(BY), 0],
    [ly(FRONT[1][0]), 0],
    [ly(FRONT[0][0]), R2(FRONT[0][1] - foot)],
    [ly(AP[-2][0] - 1.7), R2(AP[-2][1] - foot)],
    [ly(PD + 1), hh],
    [ly(BY), hh],
]
IN = [
    [ly(BY + s), s],
    [ly(FRONT[1][0] - s), s],
    [ly(FRONT[0][0] - s), R2(FRONT[0][1] - foot)],
    [ly(AP[-2][0] - 2.6), hh + 3],
    [ly(BY + s), hh + 3],
]
case = (
    [dict(side=OUT, w=CW), dict(side=IN, w=R2(CW - 2 * s), cut=True)]
    + [hole(x, z, 9.6) for x, _, _ in RCX for z in (ZL, ZR)]
    + [
        hole(29.89, rz_(421.5), 11),
        sq(212.4, rz_(371), 19.3, 13.0),
        sq(212.9, rz_(445.5), 9.2, 11.4),
        sq(50.14, rz_(364), 10.0, 5.6),
        sq(110.76, rz_(364), 10.0, 5.6),
    ]
)
P.part(
    "case",
    "Case: folded steel sheet, bottom, rear, both ends and the lower front",
    "chassis",
    dict(
        w=photo(CW, "REAR", "wall to wall", 1.5),
        d=photo(R2(FRONT[0][0] - BY), "ANGLE+G19", "end wall on the solved pictures", 1.5),
        h=photo(hh, "REAR", "case bottom to the underside of the plate", 1.0),
    ),
    dims=dict(
        sheet=est(1.1, "usual sheet", 0.3),
        wall_back_x=photo(BX, "REAR+ANGLE", "the plate stands over the end walls", 0.8),
        wall_back_rear=photo(BY, "ANGLE+G19", "end wall on the solved pictures", 1.0),
    ),
    profile=dict(kind="solids", c="photo", src="REAR+ANGLE+G19", tol=1.0, base="case bottom", solids=case),
    look=dict(type="chassis"),
    material="steel sheet",
    colour="#1a1a1b",
    finish="black powder coat, fine grain",
    detail=[
        "The front edge of each end wall follows the bent apron down, then drops straight to the bottom, so the lower front wall stands about 1.3 mm behind the edge of the apron.",
        "Three black screws hold each end: two near the front, one near the rear, all pan heads.",
        "On the grey version only the top sheet and the lower front are grey, the rest of the case is black.",
    ],
    refs=[
        ("G19", "right end with its outline and screws"),
        ("G18", "left end"),
        ("REAR", "rear wall"),
        ("G17", "front"),
        ("ANGLE", "left end and front of the current version"),
    ],
    build=[
        "Extrude the end outline, hollow it out to 1.1 mm.",
        "Cut the openings for the sockets in the rear wall.",
        "Fine grain as a bump map.",
    ],
    unknown=["underside: vents, labels and the exact places of the feet", "inside"],
)
P.place("case", "case", XC, CY, foot)
P.part(
    "top_plate",
    "Top plate with four rack slots",
    "plate",
    dict(w=W, d=top(PD, "outline"), h=PLATE),
    dims=dict(corner_r=top(3.5, "corners", 0.4), edge_round=est(0.3, "soft edge on the close-ups", 0.2)),
    look=dict(type="plate"),
    material="steel sheet",
    colour="#1b1b1c",
    finish="black powder coat, fine grain; white screen print",
    detail=[
        "Stands about 17 mm over the end walls: these ears carry four slots, 12 x 7 mm with round ends, for rack or coffin mounting.",
        "At the front the middle part runs on into the bent apron; only the ears end square.",
    ],
    refs=[
        ("TOP", "outline, slots and openings"),
        ("K61", "outline and print"),
        ("K78", "grain and openings"),
        ("G19", "plate edge and slots from the side"),
        ("G17", "how the plate turns into the apron"),
    ],
    build=["One opening for every control, four slots in the ears.", "White print, see the list."],
)
P.place("top_plate", "top_plate", top(XC, "middle"), top(PD / 2, "middle"), under, parent="case")
race = lambda a, b: [
    [R2(sx * (a - b) / 2 + b / 2 * math.cos(math.radians(t))), R2(b / 2 * math.sin(math.radians(t)))]
    for sx, t0 in ((1, -90), (-1, 90))
    for t in range(t0, t0 + 181, 15)
]
P.part(
    "rack_slot",
    "Edge of a rack slot",
    "ring",
    dict(w=top(12.05, "slot"), d=top(7.02, "slot"), h=PLATE),
    dims=dict(opening_w=top(12.05, "slot"), opening_d=top(7.02, "slot"), opening_corner_r=top(3.5, "round ends", 0.2)),
    look=dict(type="ring"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.3,
        base="underside of the plate",
        solids=[dict(xy=race(12.05, 7.02), holes=[race(11.75, 6.72)], h=R2(plate - 0.05))],
    ),
    material="steel sheet",
    colour="#1b1b1c",
    finish="as the top plate",
    detail=["Plain punched slot; the ring only stands for the cut edge of the sheet."],
    refs=[("TOP", "four slots"), ("K78", "slots of the current version"), ("G19", "slots from the side")],
    build=["Cut a slot with round ends through the plate."],
)
for i, (x, y) in enumerate(((9.06, 63.77), (234.94, 63.77), (9.06, 212.34), (234.94, 212.34))):
    P.place("rack_slot", f"rack_slot_{i + 1}", top(x, "middle"), top(y, "middle"), under, parent="top_plate")
AW = 213.8


def sheet(pts, t):
    q = []
    for i, (y, z) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        m = math.hypot(b[0] - a[0], b[1] - a[1])
        q.append((y - t * -(b[1] - a[1]) / m, z - t * (b[0] - a[0]) / m))
    return list(pts) + q[::-1]


AY, AZ = 285.0, R2(AP[-1][1])
P.part(
    "front_apron",
    "Bent front apron, one sheet with the top plate",
    "panel",
    dict(
        w=top(AW, "lines at 15.1 and 228.9", 0.5),
        d=top(R2(AP[-1][0] - PD), "in front of the plate edge", 0.6),
        h=photo(R2(h - AZ), "ANGLE+G17", "top face to the lower edge, solved pictures", 1.2),
    ),
    dims=dict(
        bend_r=photo(BR, "ANGLE", "fitted to marks on both ends, solved picture", 1.0),
        lower_edge_w=top(206.8, "straight part of the lower edge; corners about 3.5", 0.6),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="ANGLE+G17+TOP",
        tol=1.0,
        solids=[dict(side=[[R2(y - AY), R2(z - AZ)] for y, z in sheet([(PD + 0.02, h)] + AP[1:], plate)], w=AW)],
    ),
    look=dict(type="panel"),
    material="steel sheet",
    colour="#1b1b1c",
    finish="as the top plate",
    detail=[
        "The sheet bends down in a soft curve and leans out to its lower edge; two black screws sit in its lower corners.",
        "No print.",
    ],
    refs=[
        ("G17", "front: bend, lower edge and screws"),
        ("TOP", "lines of the bend and the lower edge"),
        ("ANGLE", "from the front left"),
        ("G19", "its end from the side"),
        ("K75", "the bend on the current version"),
    ],
    build=["Bend it from the top plate: same sheet, 30 mm narrower."],
)
P.place("front_apron", "front_apron", top(XC, "middle"), AY, AZ, parent="top_plate")
P.part(
    "foot",
    "Tall rubber foot",
    "foot",
    dict(dia=gr(20.2, "upper end", 0.6), h=FOOT),
    dims=dict(bottom_dia=gr(18.3, "lower end; 16.3 less the round edge", 0.6)),
    look=dict(type="foot"),
    profile=dict(kind="turned", c="drw", src="GR+REAR", tol=0.6, rz=[[0, 0], [8.0, 0], [8.9, 1.0], [10.1, FO], [0, FO]]),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    refs=[("GR", "outline from behind"), ("REAR", "two feet from behind")],
    build=["Turned cone."],
    unknown=["round or square: only seen from behind"],
)
for i, (x, y) in enumerate(FEET):
    P.place("foot", f"foot_{i + 1}", gr(x, "middle"), est(y, "no picture from below", 12), 0, parent="case")
cross = lambda r, z, wd=0.7: [
    dict(box=[2 * r, wd, 2], at=[0, 0, z - 0.9], cut=True),
    dict(box=[wd, 2 * r, 2], at=[0, 0, z - 0.9], cut=True),
]
P.part(
    "panel_screw",
    "Black countersunk screw",
    "screw",
    dict(dia=top(6.5, "head", 0.4), h=est(1.6, "cone of a 3 mm screw", 0.5)),
    dims=dict(cross_w=use(3.2, "cross recess", 0.4), opening_dia=top(6.5, "ring round the head", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="K78",
        tol=0.4,
        base="1.6 under the panel face",
        solids=[dict(rz=[[0, 0], [1.6, 0], [3.1, 1.45], [3.0, 1.55], [0, 1.6]])] + cross(1.6, 1.6),
    ),
    material="steel, black",
    colour="#161617",
    finish="black, half gloss",
    refs=[("K78", "both screws from above"), ("TOP", "places"), ("K61", "close up")],
    build=["Flat head with a cross recess, level with the panel."],
)
for i, (x, y) in enumerate(((27.64, 18.1), (216.36, 18.1))):
    P.place("panel_screw", f"panel_screw_{i + 1}", top(x, "middle"), top(y, "middle"), h - 1.6, face="top", parent="top_plate")
P.part(
    "wall_screw",
    "Black pan head screw",
    "screw",
    dict(dia=rea(6.0, "head", 0.4), h=est(2.0, "usual pan head", 0.5)),
    dims=dict(cross_w=rea(3.2, "cross recess", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+G19",
        tol=0.4,
        solids=[dict(rz=[[3.0, 0], [3.0, 0.7], [2.6, 1.5], [1.5, 2.0], [0, 2.05], [0, 0]][::-1])] + cross(1.6, 2.0),
    ),
    material="steel, black",
    colour="#121213",
    finish="black, glossy",
    refs=[("REAR", "all rear screws"), ("G19", "screws of the right end"), ("G17", "screws of the apron")],
    build=["Round head with a cross recess."],
)
P.part(
    "small_screw",
    "Small black countersunk screw beside a slide switch",
    "screw",
    dict(dia=rea(4.0, "head", 0.4), h=est(0.6, "low head", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[dict(rz=[[2.0, 0], [2.0, 0.25], [1.4, 0.6], [0, 0.65], [0, 0]][::-1])] + cross(1.0, 0.7, 0.5),
    ),
    material="steel, black",
    colour="#121213",
    finish="black, glossy",
    refs=[("REAR", "four of them"), ("UR", "on a used unit")],
    build=["Low head with a cross recess."],
)
for i, (px, py) in enumerate(((388, 313), (811, 313.6), (370, 449), (520.5, 421), (612, 421), (700, 421), (792, 421))):
    P.place("wall_screw", f"rear_screw_{i + 1}", rea(rx(px), "middle"), YREAR, rea(rz_(py), "middle"), face="rear")
for i, (px, py) in enumerate(((604, 365), (661, 364.5), (785, 364), (843, 364.5))):
    P.place("small_screw", f"switch_screw_{i + 1}", rea(rx(px), "middle"), YREAR, rea(rz_(py), "middle"), face="rear")
# PROFILE2
SIDE = [(281.0, h - 26.6), (286.5, h - 60.0), (12.5, h - 21.6)]
JACK = (194.1, 292.3, 26.9)
ASC = [(24.8, 291.0), (219.2, 291.0)]
# END
for s_, x in (("left", BX), ("right", w - BX)):
    for i, (y, z) in enumerate(SIDE):
        P.place(
            "wall_screw",
            f"{s_}_screw_{i + 1}",
            x,
            photo(y, "G19+ANGLE", "solved pictures", 1.2),
            photo(R2(z), "G19+ANGLE", "solved pictures", 1.2),
            face=s_,
        )
for i, (x, y) in enumerate(ASC):
    P.place(
        "wall_screw",
        f"apron_screw_{i + 1}",
        top(x, "middle"),
        y,
        photo(
            R2(AP[-2][1] + (y - AP[-2][0]) / (AP[-1][0] - AP[-2][0]) * (AP[-1][1] - AP[-2][1])),
            "G17+TOP",
            "the place on the leaning sheet",
            1.2,
        ),
        face="front",
        parent="front_apron",
    )

# ---- controls ------------------------------------------------------------------------------------------------------------
BLK, LG, WHT = "#121213", "#b9bfc3", "#eceded"


def knob(id, name, k, opening, colour, refs, pointer=WHT, **kw):
    H_, sk, b0, b1 = (KN["big"], 8.35, 7.7, 6.1) if k == "big" else (KN["small"], 6.7, 5.65, 4.55)
    e = lambda t: R2(b1 + (b0 - b1) * (1 - t) ** 1.3)
    rz = (
        [[0, -2], [sk, -2], [sk, 0], [R2(sk - 0.3), 1.0], [R2(b0 + 0.15), 2.6], [b0, 3.6]]
        + [[e(t), R2(3.6 + t * (H_ - 4.7))] for t in (0.25, 0.5, 0.75, 1)]
        + [[R2(b1 - 0.3), R2(H_ - 0.75)], [R2(b1 * 0.5), R2(H_ - 0.15)], [0, H_]]
    )
    z0 = R2(H_ * 0.42)
    r0 = e((z0 - 3.6) / (H_ - 4.7))
    LL = math.hypot(H_ - z0, r0 - b1)
    a = math.atan2(r0 - b1, H_ - z0)
    cut = []
    for i in range(16):
        t = 2 * math.pi * (i + 0.5) / 16
        c, s = math.sin(t), -math.cos(t)
        cut.append(
            dict(
                rz=[[0, 0], [0.62, R2(LL)], [0, R2(LL)]],
                at=[R2(r0 * c), R2(r0 * s), z0],
                axis=[R2(-math.sin(a) * c), R2(-math.sin(a) * s), R2(math.cos(a))],
                cut=True,
            )
        )
    ps = math.atan2(sk - 0.7 - b1, H_ - 1.4)
    pl = math.hypot(sk - 0.7 - b1, H_ - 1.4)
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=use(2 * b0, "body above the flared foot", 0.5),
            skirt_dia=use(2 * sk, "foot against its opening", 0.4),
            h=photo(H_, "ANGLE+K78", "top above the panel, solved pictures", 0.5),
            top_dia=pic(2 * b1, "upper edge", 0.5),
        ),
        look=dict(type="knob", style="notched", cap_color=colour, body_color=colour, ribs=16),
        dims=dict(
            opening_dia=opening,
            pointer_w=use(1.5, "widest at the upper edge", 0.3),
            pointer_len=pic(R2(b1 * 0.65), "from the edge toward the middle", 0.6),
            notch_count=photo(16, "K78", "eight on the half that is seen", 2),
            notch_len=gr(R2(H_ - z0), "from the top down, running out to a point", 1.0),
            notch_w=use(1.2, "at the top", 0.3),
        ),
        profile=dict(
            kind="solids",
            c="photo",
            src="K78+REAR+GR",
            tol=0.5,
            base="panel face",
            solids=[dict(rz=rz)]
            + cut
            + [
                dict(
                    xy=[
                        [0, R2(-b1 * 0.36)],
                        [0.42, R2(-b1 * 0.55)],
                        [0.72, R2(-b1 * 0.85)],
                        [0.75, R2(-b1 - 0.15)],
                        [-0.75, R2(-b1 - 0.15)],
                        [-0.72, R2(-b1 * 0.85)],
                        [-0.42, R2(-b1 * 0.55)],
                    ],
                    h=1.0,
                    at=[0, 0, R2(H_ - 1.25)],
                    colour=pointer,
                ),
                dict(
                    rz=[[0, 0], [0.3, 0], [0.78, R2(pl * 0.8)], [0.75, R2(pl)], [0, R2(pl)]],
                    at=[0, R2(-sk + 0.6), 0.8],
                    axis=[0, R2(math.sin(ps)), R2(math.cos(ps))],
                    colour=pointer,
                ),
            ],
        ),
        material="plastic",
        colour=colour,
        finish="satin light grey, white pointer" if colour == LG else "black, half gloss, white pointer",
        detail=[
            "Slim cone that flares out softly at the foot and stands down in its opening; nearly flat top with a crisp edge.",
            "Sixteen V notches start at the top edge and run out to a point a little below half height.",
            "Raised white pointer: a drop on the top, widest at the edge, then a thin tapering rib down the whole side.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=pic(300, "end marks at about 207 and 153 degrees", 10)),
        refs=refs,
        build=["Revolve the outline.", "Cut 16 pointed notches.", "Add the white drop and rib."],
        **kw,
    )


C = [38.68, 76.82, 122.0, 167.17, 205.32]
rf = [
    ("TOP", "opening"),
    ("K78", "close up from above"),
    ("G19", "from the side"),
    ("REAR", "outline from behind"),
    ("GR", "outline with the notches"),
]
knob("knob_eq", "EQ knob, light grey", "big", top(18.3, "opening"), LG, rf)
knob("knob_big", "MASTER knob, black", "big", top(18.3, "opening"), BLK, rf)
knob("knob_small", "Small knob, black", "small", top(14.3, "opening"), BLK, rf)
P.part(
    "cue_key",
    "METER push button",
    "button",
    dict(
        dia=photo(6.6, "ANGLE", "rim, solved picture", 0.4),
        h=photo(3.3, "ANGLE+K75", "rim above the panel, solved pictures; about 1 mm lower when pushed in", 0.5),
    ),
    dims=dict(
        opening_dia=top(8.12, "opening"),
        base_dia=use(7.8, "the side widens to the opening", 0.4),
        dish_depth=est(0.6, "shine in the hollow top", 0.3),
    ),
    look=dict(type="button", style="round", cap_color=BLK, hole_dia=8.12),
    profile=dict(
        kind="solids",
        c="photo",
        src="K78",
        tol=0.5,
        solids=[dict(rz=[[0, -5], [3.9, -5], [3.9, 0.2], [3.35, 3.05], [3.2, 3.3], [3.0, 3.25], [2.2, 2.8], [0, 2.65]])],
    ),
    material="black plastic",
    colour=BLK,
    finish="half gloss, hollow top",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "latching push switch", 0.5)),
    refs=[("K78", "key close up"), ("ANGLE", "key from the side"), ("TOP", "opening")],
    build=["Cylinder with a dished top in a round opening."],
)
P.part(
    "led",
    "Level or power lamp",
    "led",
    dict(
        dia=use(3.1, "disc, solved picture; the drawing shows its ring as 3.9", 0.3),
        h=use(0.3, "about level with the panel", 0.3),
    ),
    look=dict(type="led", style="flat"),
    profile=dict(kind="turned", c="photo", src="K78", tol=0.3, rz=[[0, -2], [1.55, -2], [1.55, 0.05], [1.4, 0.25], [0, 0.3]]),
    dims=dict(opening_dia=use(3.4, "dark ring round the disc", 0.3)),
    material="tinted plastic",
    colour="#ff2a30",
    finish="satin",
    light=dict(colour="red"),
    refs=[("ORTHO", "lamps lit"), ("K78", "lamps off, close up"), ("TOP", "places")],
    build=["Flat disc level with the panel."],
)
P.part(
    "led_pale",
    "Top level lamp, pale",
    "led",
    dict(
        dia=use(3.1, "disc, solved picture; the drawing shows its ring as 3.9", 0.3),
        h=use(0.3, "about level with the panel", 0.3),
    ),
    look=dict(type="led", style="flat"),
    profile=dict(kind="turned", c="photo", src="K78", tol=0.3, rz=[[0, -2], [1.55, -2], [1.55, 0.05], [1.4, 0.25], [0, 0.3]]),
    dims=dict(opening_dia=use(3.4, "dark ring round the disc", 0.3)),
    material="clear plastic",
    colour="#f4efd6",
    finish="satin",
    light=dict(colour="warm white"),
    refs=[("ORTHO", "top pair, pale"), ("K78", "the same, off"), ("TOP", "places")],
    build=["Flat disc level with the panel."],
)
LV = dict(h=13.7, lean=11.0, dx=3.0)


def toggle(id, name, wd, sgn, n):
    a = math.radians(LV["lean"]) * sgn
    LL = (LV["h"] + 5) / math.cos(a)
    hw = [(0, 3.3), (4.6, 3.3), (6.2, 2.75), (8.0, 2.05), (10.5, 1.5), (14, 1.2), (LL - 0.7, 1.05), (LL, 0.6)]
    dx = LV["dx"] * sgn - math.tan(a) * 5
    pt = lambda t, u: [R2(dx + math.sin(a) * t + math.cos(a) * u), R2(-5 + math.cos(a) * t - math.sin(a) * u)]
    front = [pt(t, u) for t, u in hw] + [pt(t, -u) for t, u in hw[::-1]]
    q = LV["h"]
    blade = [
        [-3.2, -5.6],
        [3.2, -5.6],
        [3.1, 0],
        [2.85, R2(q - 1.2)],
        [2.5, R2(q - 0.3)],
        [1.7, R2(q + 0.1)],
        [-1.7, R2(q + 0.1)],
        [-2.5, R2(q - 0.3)],
        [-2.85, R2(q - 1.2)],
        [-3.1, 0],
    ]
    P.part(
        id,
        name,
        "switch",
        dict(
            w=pic(wd, "opening", 0.5),
            d=use(9.0 if n == 2 else 8.2, "opening", 0.5),
            h=photo(LV["h"], "REAR+K78", "tip above the panel", 0.8),
        ),
        dims=dict(
            opening_w=pic(wd, "opening, round ends", 0.5),
            opening_d=use(9.0 if n == 2 else 8.2, "opening", 0.5),
            opening_corner_r=use(4.5 if n == 2 else 4.1, "round ends", 0.3),
            blade_w=use(5.6, "flat blade from the side", 0.5),
            lever_tip=rea(2.1, "thickness at the tip", 0.4),
            lean_deg=rea(LV["lean"], "lever leans to its side" if sgn else "the lever stands straight in the middle place", 3),
            foot_dia=pic(6.4, "round foot of the lever", 0.5),
        ),
        look=dict(type="switch", style="paddle"),
        profile=dict(
            kind="solids",
            c="photo",
            src="REAR+K78",
            tol=0.7,
            base="panel face",
            solids=[
                dict(pts=front, d=8, within=dict(pts=blade, d=40, turn=90), round=0.35),
                dict(box=[wd + 1, 9.6, 0.8], at=[0, 0, -5.8], colour="#0b0b0c"),
            ],
        ),
        material="black plastic",
        colour="#0d0d0e",
        finish="black, half gloss",
        detail=[
            "Flat paddle lever: thin when seen from the front, 5.6 mm wide from the side, with a blunt tip that has round corners.",
            "The foot swells in a curve to a round collar deep in an opening with round ends.",
        ],
        motion=dict(kind="tilt", axis="y", positions=n),
        refs=[
            ("K78", "three levers close up"),
            ("REAR", "levers from behind"),
            ("G19", "levers from the side"),
            ("K75", "cue lever"),
            ("K61", "openings"),
        ],
        build=[
            "Extrude the front outline, trim it with the side outline.",
            "Tilt it round a point 5 mm under the panel.",
            "Dark floor under the opening.",
        ],
    )


toggle("toggle_input", "Input lever, two places", 15.9, 1, 2)
toggle("toggle_cue", "CUE lever, three places", 21.0, 0, 3)
ST = 4.7


def small_toggle(id, name, vert):
    a = math.radians(8)
    ax = [0, R2(math.sin(a)), R2(math.cos(a))] if vert else [R2(-math.sin(a)), 0, R2(math.cos(a))]
    off = [0, 0.4, -4] if vert else [-1.0, 0, -4]
    a_, b_ = (7.0, 11.0) if vert else (11.0, 7.0)
    LL = R2((ST + 4) / math.cos(a))
    P.part(
        id,
        name,
        "switch",
        dict(w=top(a_, "opening"), d=top(b_, "opening"), h=photo(ST, "ANGLE+K78", "tip above the panel, solved pictures", 0.7)),
        dims=dict(
            opening_w=top(a_, "opening"),
            opening_d=top(b_, "opening"),
            opening_corner_r=top(3.5, "round ends"),
            lever_dia=top(5.9, "lever head"),
            face_dia=use(4.8, "flat turned end inside a bevel", 0.4),
            lean_deg=est(8, "leans to its side", 4),
        ),
        look=dict(type="switch", style="toggle"),
        profile=dict(
            kind="solids",
            c="photo",
            src="K75+K61",
            tol=0.6,
            base="panel face",
            solids=[
                dict(
                    rz=[[0, 0], [2.0, 0], [2.2, 1.5], [2.8, 3.0], [2.9, R2(LL - 1.4)], [2.4, R2(LL - 0.1)], [2.2, LL], [0, LL]],
                    at=off,
                    axis=ax,
                    metal=True,
                ),
                dict(box=[a_ + 1, b_ + 1, 0.8], at=[0, 0, -4.8], colour="#0b0b0c"),
            ],
        ),
        material="turned aluminium",
        colour="#d4d5d6",
        finish="bright, turned rings on the flat end",
        detail=["Short round metal lever with a flat end; its face shines in rays like a turned part."],
        motion=dict(kind="tilt", axis="x" if vert else "y", positions=2),
        refs=[
            ("K61", "both levers from above"),
            ("K75", "slope lever from the side"),
            ("K78", "crossfader lever"),
            ("G19", "both from far"),
            ("TOP", "opening and head"),
        ],
        build=["Turned lever, tilted.", "Dark floor under the opening."],
    )


small_toggle("toggle_reverse", "Crossfader reverse lever", True)
small_toggle("toggle_slope", "Crossfader slope lever", False)
CAP = dict(zr=15.0, a=8.95, s=3.7, b=9.2, zs=14.3, t=5.2, l=10.25, zb=2.8)  # fitted to six caps on two solved pictures


def cap(id, name, turn):
    q = CAP
    nar = [[-q["t"], q["zb"]], [-q["s"], q["zs"]], [-0.55, q["zr"]], [0.55, q["zr"]], [q["s"], q["zs"]], [q["t"], q["zb"]]]
    wid = [
        [-q["l"], q["zb"]],
        [-q["b"], q["zs"] - 0.3],
        [-q["a"], q["zr"]],
        [q["a"], q["zr"]],
        [q["b"], q["zs"] - 0.3],
        [q["l"], q["zb"]],
    ]
    e = (q["l"] - q["b"]) / (q["zs"] - 0.3 - q["zb"])
    n = math.hypot(1, e)
    hh_ = R2(q["zs"] - 0.1 - q["zb"])
    b = (
        [
            dict(pts=wid, d=24, within=dict(pts=nar, d=24, turn=90), round=0.25),
            dict(box=[2 * q["a"], 1.1, 0.2], at=[0, 0, R2(q["zr"] - 0.15)], colour=WHT),
        ]
        + [
            dict(box=[0.5, 1.1, hh_], at=[R2(k * (q["l"] - 0.15)), 0, q["zb"]], axis=[R2(-k * e / n), 0, R2(1 / n)], colour=WHT)
            for k in (1, -1)
        ]
        + [dict(box=[4.0, 1.4, 8], at=[0, 0, -4.8], colour="#1b1b1c")]
    )
    if turn:
        b[0] = dict(pts=nar, d=24, within=dict(pts=wid, d=24, turn=90), round=0.25)
        for v in b[1:]:
            v["box"] = [v["box"][1], v["box"][0], v["box"][2]]
            v["at"] = [v["at"][1], v["at"][0], v["at"][2]]
            if "axis" in v:
                v["axis"] = [0, v["axis"][0], v["axis"][2]]
    fit = lambda v, how, tol=0.5: photo(v, "K75+ANGLE", how + ", fitted on two solved pictures", tol)
    L_, S_ = 2 * q["l"], 2 * q["t"]
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=fit(S_ if turn else L_, "lower edge"),
                d=fit(L_ if turn else S_, "lower edge"),
                h=fit(q["zr"], "ridge above the panel", 0.8),
                color=BLK,
                line=True,
                line_color=WHT,
            )
        ),
        dims=dict(
            top_long=fit(2 * q["a"], "white line"),
            top_short=fit(2 * q["s"], "across the flat roof"),
            shoulder_z=fit(q["zs"], "the steep sides break to the roof here", 0.8),
            line_w=use(1.1, "white line", 0.2, "K75"),
            air_under=fit(q["zb"], "gap to the panel", 0.8),
        ),
        look=dict(type="channel_fader" if not turn else "crossfader"),
        profile=dict(kind="solids", c="photo", src="K75+ANGLE", tol=0.7, base="panel face", solids=b),
        material="plastic",
        colour=BLK,
        finish="satin black, white line",
        detail=[
            "Wedge: two steep long sides and a very flat roof of two halves whose ridge carries the white line.",
            "White line along the ridge and down both short ends.",
        ],
        motion=dict(kind="slide", axis="along the slot", travel_mm=top(45, "first to last scale line", 1.5)),
        refs=[
            ("K75", "three caps and the crossfader close up"),
            ("G19", "caps from the end"),
            ("ANGLE", "caps on the current version"),
            ("ORTHO", "from above"),
            ("REAR", "outline from behind"),
        ],
        build=["Body both outlines share.", "White strip over the ridge and down the ends."],
    )


cap("fader_cap", "Channel fader cap", False)
cap("crossfader_cap", "Crossfader cap", True)
P.part(
    "phones_jack",
    "Headphone socket, 6.35 mm",
    "socket",
    dict(
        dia=photo(17.0, "G17", "washer, against the 6 mm screw beside it", 1.0),
        protrude=photo(8.0, "F2D+ANGLE", "end of the black sleeve, seen in two solved pictures", 1.0),
    ),
    dims=dict(
        nut_af=photo(13.4, "G17", "hex nut", 1.0),
        sleeve_dia=photo(11.0, "G17", "black threaded sleeve", 0.8),
        hole_dia=photo(6.4, "G17", "hole", 0.5),
    ),
    look=dict(type="socket", style="jack_6_35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="G17",
        tol=1.0,
        base="front wall",
        solids=[
            dict(rz=[[4.6, 0], [8.5, 0], [8.5, 0.6], [7.9, 1.0], [4.6, 1.0], [4.6, 0]], metal=True, colour="#c3b9a4"),
            dict(
                xy=[[R2(7.7 * math.cos(math.radians(a))), R2(7.7 * math.sin(math.radians(a)))] for a in range(0, 360, 60)],
                h=2.6,
                at=[0, 0, 1.0],
                metal=True,
                colour="#c3b9a4",
            ),
            dict(rz=[[3.6, 0], [5.5, 0], [5.5, 7.5], [5.0, 8.0], [3.6, 8.0], [3.6, 0]], colour="#141415"),
            dict(rz=[[3.2, 0], [3.65, 0], [3.65, 7.4], [3.2, 7.4], [3.2, 0]], metal=True, colour="#cfc9bd"),
            dict(cyl=[6.6, 0.1], at=[0, 0, 3.65], colour="#030303"),
        ],
    ),
    standard="jack-6.35-panel",
    material="plastic sleeve, nickel nut",
    colour="#141415",
    finish="black sleeve, bright nut and washer",
    refs=[
        ("G17", "close to the camera on the grey unit"),
        ("ANGLE", "on the current version"),
        ("BLKA", "on the all-black version"),
    ],
    build=["Washer, hex nut, black sleeve with a metal lining."],
)

# ---- rear pieces ---------------------------------------------------------------------------------------------------------
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=gr(11.0, "black round foot"), protrude=est(8.0, "the usual barrel; no straight side view", 1.5)),
    dims=dict(
        barrel_dia=rea(8.3, "nickel ring", 0.3), pin_hole_dia=rea(3.2, "dark hole", 0.4), pitch=gr(14.03, "both ways", 0.1)
    ),
    look=dict(type="socket", style="rca_white"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        base="wall",
        what="the insert has the colour of the channel: white L, red R",
        solids=[
            dict(rz=[[1.6, 1], [3.55, 1], [3.55, 7.7], [1.6, 7.7], [1.6, 1]]),
            dict(rz=[[3.5, 0], [4.15, 0], [4.15, 7.8], [3.95, 8.0], [3.5, 8.0], [3.5, 0]], metal=True, colour="#c9c3b8"),
            dict(rz=[[0, 0], [5.5, 0], [5.5, 1.2], [4.9, 1.8], [0, 1.8]], colour="#0f0f10"),
        ],
    ),
    standard="rca-panel-jack",
    material="nickel barrel, plastic insert, black foot",
    colour="white L, red R",
    finish="nickel",
    refs=[("REAR", "all sixteen"), ("UR", "the same on a used unit"), ("GR", "places"), ("GREYR", "grey version")],
    build=["Black foot, nickel barrel, coloured ring, dark hole."],
)
P.part(
    "jack_mic",
    "Microphone socket, 6.35 mm, with a wide metal nut",
    "socket",
    dict(dia=rea(17.8, "metal washer and nut", 0.5), protrude=est(6.0, "nut and black sleeve; no side view", 2.0)),
    dims=dict(sleeve_dia=rea(11.0, "black ring", 0.6), lining_dia=rea(8.8, "metal ring", 0.5), hole_dia=rea(6.4, "hole", 0.4)),
    look=dict(type="socket", style="jack_6_35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.7,
        base="wall",
        solids=[
            dict(rz=[[4.6, 0], [8.9, 0], [8.9, 0.6], [8.4, 1.0], [4.6, 1.0], [4.6, 0]], metal=True, colour="#c3b9a4"),
            dict(
                xy=[[R2(8.2 * math.cos(math.radians(a))), R2(8.2 * math.sin(math.radians(a)))] for a in range(30, 390, 60)],
                h=2.4,
                at=[0, 0, 1.0],
                metal=True,
                colour="#c3b9a4",
            ),
            dict(rz=[[4.3, 0], [5.5, 0], [5.5, 5.6], [5.1, 6.0], [4.3, 6.0], [4.3, 0]], colour="#141415"),
            dict(rz=[[3.2, 0], [4.4, 0], [4.4, 5.8], [4.0, 5.8], [3.2, 4.8], [3.2, 0]], metal=True, colour="#cfc9bd"),
            dict(cyl=[6.6, 0.1], at=[0, 0, 3.45], colour="#030303"),
        ],
    ),
    standard="jack-6.35-panel",
    material="nickel nut, plastic sleeve",
    colour="#c3b9a4",
    finish="bright nut and lining, black sleeve",
    refs=[("REAR", "nut, sleeve and hole"), ("UR", "on a used unit"), ("G20", "on the grey version"), ("GR", "place")],
    build=["Washer, hex nut, black sleeve with a metal lining."],
)
P.part(
    "ground_post",
    "Ground post, thumb nut",
    "terminal",
    dict(dia=rea(9.0, "nut", 0.5), protrude=est(9.0, "the maker picture shows it from a slant", 2.5)),
    look=dict(type="terminal", style="knurled thumb nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=1.0,
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [4.0, 0],
                    [4.0, 2.5],
                    [2.6, 2.8],
                    [2.6, 3.4],
                    [4.5, 3.6],
                    [4.5, 8.0],
                    [4.1, 8.4],
                    [1.9, 8.4],
                    [1.9, 9.0],
                    [0, 9.0],
                ]
            )
        ]
        + [
            dict(
                box=[0.35, 0.5, 4.2],
                at=[R2(4.55 * math.sin(2 * math.pi * i / 24)), R2(4.55 * math.cos(2 * math.pi * i / 24)), 3.7],
                turn=R2(-15 * i),
                cut=True,
            )
            for i in range(24)
        ],
    ),
    material="nickel-plated brass",
    colour="#b5ad9f",
    finish="bright, knurled",
    refs=[("REAR", "nut"), ("UR", "on a used unit"), ("GR", "place")],
    build=["Turned nut with a knurled edge."],
)
P.part(
    "power_switch",
    "Power rocker switch",
    "switch",
    dict(w=rea(21.5, "frame", 0.5), hgt=rea(14.6, "frame", 0.5), protrude=est(2.0, "frame", 0.7)),
    dims=dict(
        rocker_w=rea(15.3, "rocker", 0.5), rocker_h=rea(10.2, "rocker", 0.5), cut_w=gr(19.0, "opening"), cut_h=gr(13.0, "opening")
    ),
    look=dict(type="switch", style="rocker"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        solids=[
            dict(inset=[[0, 0], [0, 1.4], [0.6, 2.0]], w=21.5, d=14.6, r=0.8),
            dict(box=[15.7, 10.6, 3], at=[0, 0, 0.8], cut=True),
            dict(side=[[-7.6, 0.4], [7.6, 0.4], [7.6, 1.2], [0, 1.9], [-7.6, 4.2]], w=10.2, turn=-90),
            dict(cyl=[1.6, 0.3], at=[-2.6, 0, 2.5], colour="#e9e9ea"),
        ],
    ),
    material="black plastic",
    colour="#19191a",
    finish="satin, white dot",
    refs=[("REAR", "frame, rocker, dot"), ("UR", "on a used unit"), ("GR", "place")],
    build=["Frame with a tilted rocker."],
)
P.part(
    "slide_switch",
    "Line or phono slide switch",
    "switch",
    dict(w=gr(10.0, "opening"), hgt=rea(5.6, "opening", 0.5), protrude=est(0.4, "about level with the wall", 0.6)),
    dims=dict(handle_w=rea(6.0, "ribbed handle", 0.6), rib_count=rea(6, "ribs", 1)),
    look=dict(type="switch", style="slide"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.5,
        base="wall",
        solids=[dict(box=[10.6, 6.4, 0.6], at=[0, 0, -3], colour="#070708"), dict(box=[6.0, 5.0, 3.2], at=[1.8, 0, -2.6])]
        + [dict(box=[0.4, 6, 1], at=[R2(1.8 - 2.3 + i * 0.92), 0, -0.1], cut=True) for i in range(6)],
    ),
    material="black plastic",
    colour="#242425",
    finish="satin, ribbed",
    motion=dict(kind="slide", axis="x", travel_mm=rea(3.8, "opening less handle", 0.6)),
    refs=[("REAR", "both switches"), ("UR", "on a used unit"), ("GR", "place")],
    build=["Ribbed block in a dark opening."],
)
P.part(
    "ac_inlet",
    "10 V AC inlet, barrel socket",
    "socket",
    dict(
        w=rea(9.4, "square frame", 0.5), hgt=rea(11.7, "square frame", 0.5), protrude=est(0.3, "about level with the wall", 0.5)
    ),
    dims=dict(hole_dia=rea(6.2, "round hole", 0.4), pin_dia=gr(2.0, "middle pin", 0.3)),
    look=dict(type="socket", style="dc_barrel"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        base="wall",
        solids=[
            dict(rz=[[3.1, -8], [4.4, -8], [4.4, 0.2], [3.1, 0.2], [3.1, -8]]),
            dict(box=[9.2, 11.4, 8.2], at=[0, 0, -8]),
            dict(cyl=[6.2, 9], at=[0, 0.8, -7.4], cut=True),
            dict(cyl=[2.0, 7], at=[0, 0.8, -7.6], metal=True, colour="#c9b98f"),
        ],
    ),
    standard="barrel jack",
    material="black plastic",
    colour="#19191a",
    finish="satin",
    refs=[("REAR", "inlet"), ("UR", "on a used unit"), ("GR", "place")],
    build=["Block with a round hole and a pin."],
)

# ---- placement: top ------------------------------------------------------------------------------------------------------
ty = lambda y: top(y, "middle")
P.put(
    "led",
    "master.power",
    (top(C[0]), pic(31.5, "middle; the older version has it 7 mm further back")),
    "master",
    "Power lamp",
    label="POWER",
)
for y, n in ((50.72, "TREBLE"), (80.83, "BASS"), (110.95, "GAIN")):
    P.put("knob_small", f"mic.{n.lower()}", (top(C[0]), ty(y)), "mic", f"Mic {n.lower()}", label=f"MIC {n}")
P.put(
    "toggle_reverse",
    "crossfader.reverse",
    (top(C[0]), ty(141.06)),
    "crossfader",
    "Crossfader reverse or normal",
    label="REVERSE / NORMAL",
)
P.put("toggle_slope", "crossfader.slope", (top(C[0]), ty(171.18)), "crossfader", "Crossfader slope", label="SLOPE")
PAIR = {1: ("PHONO", "LINE"), 2: ("LINE A", "LINE B"), 3: ("PHONO", "LINE")}
for c in (1, 2, 3):
    x = C[c]
    g = f"channel_{c}"
    P.put("toggle_input", f"{g}.input", (top(x), ty(24.62)), g, f"Input, channel {c}", label=" / ".join(PAIR[c]))
    P.put("knob_small", f"{g}.gain", (top(x), ty(50.72)), g, f"Gain, channel {c}", label="GAIN")
    for y, n in ((80.84, "TREBLE"), (110.95, "MID"), (141.07, "BASS")):
        P.put("knob_eq", f"{g}.{n.lower()}", (top(x), ty(y)), g, f"{n.title()}, channel {c}", label=n)
    P.put(
        "fader_cap",
        f"{g}.fader",
        (top(x), photo(180.5, "ANGLE", "ridge of the cap as it stands on the maker picture", 0.8)),
        g,
        f"Channel fader {c}",
        label=str(c),
        type="channel_fader",
        slot=dict(x=x, y0=165.7, y1=220.9, w=3.0),
        scale=dict(x0=R2(x - 11.2), x1=R2(x + 11.4), y0=170.8, y1=215.8, ticks=10, major_every=9),
    )
P.put("cue_key", "master.meter", (top(C[4]), ty(24.62)), "master", "Meter shows master or cue", label="METER")
for s_, x in (("l", 201.31), ("r", 209.34)):
    for k in range(6):
        P.put(
            "led_pale" if k == 0 else "led",
            f"master.level_{s_}{6 - k}",
            (top(x), ty(R2(50.73 + 7.026 * k))),
            "master",
            f"Master level {s_.upper()}, lamp {6 - k} of 6",
            **(dict(photo_color="#f4efd6") if k == 0 else {}),
        )
P.put("knob_big", "master.level", (top(C[4]), ty(110.95)), "master", "Master level", label="MASTER")
P.put("knob_small", "cue.gain", (top(C[4]), ty(141.07)), "cue", "Headphone level", label="CUE GAIN")
P.put("knob_small", "cue.mix", (top(C[4]), ty(171.18)), "cue", "Headphone mix: cue to master", label="CUE MIX")
P.put("toggle_cue", "cue.select", (top(C[4]), pic(196.1, "middle")), "cue", "Headphone cue: channel 1, 2 or 3", label="1 / 2 / 3")
P.put(
    "crossfader_cap",
    "crossfader.fader",
    (top(122.0), top(253.49, "middle")),
    "crossfader",
    "Crossfader",
    label="1 / 3",
    type="crossfader",
    slot=dict(y=253.49, x0=94.4, x1=149.6, w=3.0),
    scale=dict(x0=99.6, x1=145.0, y0=241.0, y1=266.4, ticks=3, major_every=1),
)
P.put(
    "phones_jack",
    "cue.phones",
    (
        photo(JACK[0], "F2D+ANGLE", "middle, solved pictures", 1.0),
        photo(R2(JACK[2]), "F2D+ANGLE", "middle, solved pictures", 1.2),
    ),
    "cue",
    "Headphones",
    face="front",
    face_y=JACK[1],
)
# ---- placement: rear -----------------------------------------------------------------------------------------------------
RY = dict(face="rear", face_y=YREAR)
gz = lambda py: rea(rz_(py), "height above the desk", 0.8)
for x, i, l in RCX:
    for py, s_, c in ((400, "l", "rca_white"), (443, "r", "rca_red")):
        P.put(
            "rca",
            f"rear.{i}_{s_}",
            (gr(x, "middle"), gz(py)),
            "rear",
            f'{i.replace(".", " ").replace("_", " ").title()} {s_.upper()}',
            label=l,
            style=c,
            **RY,
        )
P.put("jack_mic", "rear.mic", (gr(29.89, "middle"), gz(421.5)), "rear", "Microphone input", label="MICROPHONE", **RY)
P.put("ground_post", "rear.ground", (gr(80.3, "middle", 1.0), gz(365.5)), "rear", "Phono ground", label="GND", **RY)
P.put(
    "slide_switch",
    "rear.ch1_line_phono",
    (gr(50.14, "middle"), gz(364)),
    "rear",
    "Channel 1: line or phono",
    label="LINE / PHONO",
    **RY,
)
P.put(
    "slide_switch",
    "rear.ch3_line_phono",
    (gr(110.76, "middle"), gz(364)),
    "rear",
    "Channel 3: line or phono",
    label="LINE / PHONO",
    **RY,
)
P.put("power_switch", "rear.power", (gr(212.22, "middle"), gz(371)), "rear", "Power", label="POWER", **RY)
P.put("ac_inlet", "rear.ac_in", (gr(212.4, "middle"), gz(445.5)), "rear", "10 V AC inlet", label="AC IN", **RY)

# ---- printing ------------------------------------------------------------------------------------------------------------
INK = "#e6e7e9"


def say(t, cx, cy, hh, wd=None, **k):
    wd = wd or len(t) * hh * 0.72
    P.text(t, [R2(cx - wd / 2), R2(cy - hh / 2), R2(cx + wd / 2), R2(cy + hh / 2)], "ORTHO", color=INK, **k)


def bar(x0, y0, x1, y1):
    P.print("printed_line", [x0, y0, x1, y1], "ORTHO", color=INK)


def path(pts, m=0.7):
    P.print(
        "printed_path" if len(pts) > 2 else "printed_line",
        [
            R2(min(p[0] for p in pts) - m / 2),
            R2(min(p[1] for p in pts) - m / 2),
            R2(max(p[0] for p in pts) + m / 2),
            R2(max(p[1] for p in pts) + m / 2),
        ],
        "ORTHO",
        points=pts,
        line_mm=m,
        color=INK,
    )


def lines(L, m=0.7):
    P.print(
        "printed_lines",
        [
            R2(min(min(q[0], q[2]) for q in L)),
            R2(min(min(q[1], q[3]) for q in L) - m / 2),
            R2(max(max(q[0], q[2]) for q in L)),
            R2(max(max(q[1], q[3]) for q in L) + m / 2),
        ],
        "ORTHO",
        points=[[R2(v) for v in q] for q in L],
        line_mm=m,
        color=INK,
    )


def ring(cx, cy, r0, r1, marks):
    P.print(
        "printed_ticks",
        [R2(cx - r1), R2(cy - r1), R2(cx + r1), R2(cy + r1)],
        "ORTHO",
        centre=[cx, cy],
        r0=r0,
        r1=r1,
        marks=marks,
        color=INK,
    )


def boxed(t, cx, cy, r, hh, m=0.7):
    P.print(
        "printed_frame", [R2(cx - r), R2(cy - r), R2(cx + r), R2(cy + r)], "ORTHO", corner_r=R2(r * 0.4), line_mm=m, color=INK
    )
    say(t, cx, cy, hh, hh * (0.45 if t == "1" else 0.62))


bar(56.7, 20.2, 58.8, 155.1)
bar(185.8, 20.2, 188.0, 155.1)
path([[99.6, 20.4], [99.6, 155.0]], 1.0)
path([[145.0, 20.4], [145.0, 155.0]], 1.0)
path([[26.0, 130.0], [52.0, 130.0]], 0.6)
path([[192.5, 129.8], [218.5, 129.8]], 0.6)


def ends(cx, cy, a, b, r, tick=True):
    big = r > 8.5
    e = 149 if big else 153
    ring(cx, cy, r, r + 2.4, ([[0, 0.8]] if tick else []) + [[360 - e, 0.9], [e, 0.9]])
    n = a not in ("MIN", "L", "CUE")
    wa, wb = (6.0, 6.0) if n else (3.7, {"MAX": 4.3, "MASTER": 7.6}[b])
    xo = 6.4 if big else 5.2
    say(a, R2(cx - xo - wa / 2), R2(cy + (9.6 if big else 8.2)), 1.8, wa)
    say(b, R2(cx + xo + wb / 2), R2(cy + (9.6 if big else 8.2)), 1.8, wb)


for y, t, wd in ((50.72, "MIC TREBLE", 16.0), (80.83, "MIC BASS", 13.0), (110.95, "MIC GAIN", 13.0)):
    ends(C[0], y, *(("-10dB", "+10dB") if t != "MIC GAIN" else ("MIN", "MAX")), 7.8)
    say(t, C[0], R2(y + 11.9), 2.6, wd)
for c in (1, 2, 3):
    x = C[c]
    a, b = PAIR[c]
    say(a, x - 4.9 + (0.6 if c == 2 else 0), 32.7, 2.7, 9.2 if a == "PHONO" else 8.6)
    say(b, x + (5.4 if c != 2 else 6.1), 32.7, 2.7, 6.0 if b == "LINE" else 8.6)
    ends(x, 50.72, "MIN", "MAX", 7.8, False)
    say("GAIN", x, 62.6, 2.6, 6.6)
    for y, t, wd in ((80.84, "TREBLE", 10.2), (110.95, "MID", 5.0), (141.07, "BASS", 6.8)):
        ends(x, y, "-30dB", "+10dB", 9.4)
        say(t, x, R2(y + 13.0), 2.6, wd)
    boxed(str(c), x, 161.1, 3.2, 4.0, 0.8)
    for m, ks in ((1.0, (0, 9)), (0.6, range(1, 9))):
        lines([[x + p, 170.8 + 5.0 * k, x + q, 170.8 + 5.0 * k] for k in ks for p, q in ((-11.2, -1.7), (1.7, 11.4))], m)
say("POWER", C[0], 35.6, 2.1, 7.4)
say("REVERSE", 30.1, 138.0, 1.9, 8.0)
say("NORMAL", 30.4, 144.0, 1.9, 7.6)
path([[38.9, 148.6], [38.9, 153.0]], 0.7)
P.print("printed_frame", [32.2, 153.0, 45.6, 157.4], "ORTHO", corner_r=1.2, line_mm=0.6, color=INK)
say("X-FADER", 38.9, 155.2, 2.5, 11.0)
path([[38.9, 157.6], [38.9, 161.8]], 0.7)
say("SLOPE", 38.9, 165.1, 2.6, 8.2)
path([[33.4, 171.2], [31.2, 171.2], [31.2, 173.0]], 0.6)
path([[44.0, 171.2], [46.2, 171.2], [46.2, 173.0]], 0.6)
P.print(
    "printed_icon",
    [29.4, 173.8, 34.0, 176.8],
    "ORTHO",
    icon="slow crossfade: two crossing lines",
    line_mm=0.6,
    color=INK,
    outlines=[
        [[29.4, 173.9], [30.7, 174.2], [32.7, 176.5], [34.0, 176.8], [34.0, 176.4], [32.9, 176.1], [30.9, 173.8], [29.4, 173.5]],
        [[29.4, 176.8], [30.7, 176.5], [32.7, 174.2], [34.0, 173.9], [34.0, 173.5], [32.5, 173.8], [30.5, 176.1], [29.4, 176.4]],
    ],
)
P.print(
    "printed_icon",
    [44.0, 173.8, 48.6, 176.8],
    "ORTHO",
    icon="sharp cut: flat top with two steep feet",
    line_mm=0.6,
    color=INK,
    outlines=[
        [[44.0, 173.8], [48.6, 173.8], [48.6, 174.4], [44.0, 174.4]],
        [[45.2, 174.4], [45.8, 174.4], [44.8, 176.8], [44.2, 176.8]],
        [[46.8, 174.4], [47.4, 174.4], [48.4, 176.8], [47.8, 176.8]],
    ],
)
say("METER", 205.6, 18.1, 2.4, 8.1)
say("MASTER", 202.9, 31.6, 2.3, 9.8)
say("PFL", 205.7, 35.6, 2.3, 4.2)
P.print(
    "printed_icon",
    [208.3, 30.0, 213.0, 32.7],
    "ORTHO",
    icon="key up",
    color=INK,
    outlines=[
        [[209.3, 30.0], [212.0, 30.0], [212.0, 32.0], [213.0, 32.0], [213.0, 32.7], [208.3, 32.7], [208.3, 32.0], [209.3, 32.0]]
    ],
)
P.print(
    "printed_icon",
    [208.3, 35.3, 213.0, 36.6],
    "ORTHO",
    icon="key down",
    color=INK,
    outlines=[
        [[209.3, 35.3], [212.0, 35.3], [212.0, 35.9], [213.0, 35.9], [213.0, 36.6], [208.3, 36.6], [208.3, 35.9], [209.3, 35.9]]
    ],
)
say("L", 201.3, 90.8, 2.0, 1.2)
say("R", 209.4, 90.8, 2.0, 1.4)
ends(C[4], 110.95, "MIN", "MAX", 9.4, False)
say("MASTER", C[4], 123.9, 2.6, 11.2)
ends(C[4], 141.07, "MIN", "MAX", 7.8, False)
say("CUE GAIN", C[4], 152.6, 2.6, 12.6)
path([[205.6, 156.0], [205.6, 161.6]], 0.8)
ends(C[4], 171.18, "CUE", "MASTER", 7.8, False)
say("CUE MIX", 205.6, 182.7, 2.7, 11.6)
path([[205.6, 185.3], [205.6, 190.8]], 0.8)
for x, t in ((198.7, "1"), (205.6, "2"), (212.6, "3")):
    boxed(t, x, 203.0, 1.9, 2.4, 0.5)
P.print(
    "printed_lines",
    [99.2, 241.2, 145.4, 266.6],
    "ORTHO",
    points=[[x, a, x, b] for x in (99.6, 122.4, 145.0) for a, b in ((241.2, 251.4), (255.2, 266.6))],
    line_mm=0.8,
    color=INK,
)
boxed("1", 89.3, 253.4, 3.2, 4.0, 0.8)
boxed("3", 155.4, 253.4, 3.2, 4.0, 0.8)
HX, HY = 190.2, 267.7
hp = [[R2(HX + 2.75 * math.sin(math.radians(a))), R2(HY - 2.75 * math.cos(math.radians(a)))] for a in range(-125, 126, 10)]
hq = [[R2(HX + 2.1 * math.sin(math.radians(a))), R2(HY - 2.1 * math.cos(math.radians(a)))] for a in range(125, -126, -10)]
P.print(
    "printed_icon",
    [187.4, 264.9, 193.0, 272.8],
    "ORTHO",
    icon="headphones with an arrow to the front",
    color=INK,
    outlines=[
        hp + hq,
        [[188.3, 267.8], [189.4, 267.6], [189.5, 270.0], [188.5, 270.0]],
        [[192.1, 267.8], [191.0, 267.6], [190.9, 270.0], [191.9, 270.0]],
        [[188.6, 271.1], [191.8, 271.1], [190.2, 272.8]],
    ],
)
P.brand([94.0, 5.0, 149.8, 15.6], "ORTHO", "maker logo")
P.brand([9.5, 257.0, 26.5, 268.5], "ORTHO", "model name")


def rsay(t, x0, z0, x1, z1, c=INK, **k):
    P.print("printed_text", [x0, z0, x1, z1], "REAR", face="rear", text=t, size_mm=R2(z1 - z0), color=c, **k)


def rl(L, m=0.6):
    P.print(
        "printed_lines",
        [
            R2(min(min(q[0], q[2]) for q in L)),
            R2(min(min(q[1], q[3]) for q in L)),
            R2(max(max(q[0], q[2]) for q in L)),
            R2(max(max(q[1], q[3]) for q in L)),
        ],
        "REAR",
        face="rear",
        points=L,
        line_mm=m,
        color=INK,
    )


B = lambda a, b: (rx(b), rx(a))


def rt(t, a, b, y0, y1, **k):
    x0, x1 = B(a, b)
    rsay(t, x0, rz_(y1), x1, rz_(y0), **k)


def rfill(a, b, y0, y1):
    x0, x1 = B(a, b)
    P.print("printed_fill", [x0, rz_(y1), x1, rz_(y0)], "REAR", face="rear", color=INK, corner_r=0.6)


seg = lambda a, y0, b, y1: [rx(b), rz_(y1), rx(a), rz_(y0)]
rfill(567, 906, 333.5, 343.2)
rfill(476, 564.5, 360, 370)
rl(
    [
        seg(567.8, 343, 567.8, 482.8),
        seg(905.2, 343, 905.2, 482.8),
        seg(567.8, 482.8, 905.2, 482.8),
        seg(567.8, 470.6, 905.2, 470.6),
        seg(842, 343, 842, 470.6),
    ]
    + [seg(x, a, x, b) for x in (655.2, 747) for a, b in ((343, 387), (453.5, 470.6))]
)
rl(
    [
        seg(476.8, 370, 476.8, 482.8),
        seg(563.8, 370, 563.8, 482.8),
        seg(476.8, 482.8, 563.8, 482.8),
        seg(476.8, 470.6, 563.8, 470.6),
        seg(520, 370, 520, 387),
        seg(519.6, 453.5, 519.6, 470.6),
    ]
)
DK = "#1a1a1b"
for t, a, b in (("CH 3", 602, 619), ("CH 2", 693, 710), ("CH 1", 784, 799), ("MICROPHONE", 850, 897)):
    rt(t, a, b, 335.5, 341.8, c=DK, level=0.02)
for t, a, b in (("MASTER", 485, 514), ("RECORD", 528, 555.5)):
    rt(t, a, b, 362, 368.4, c=DK, level=0.02)
for t, a, b in (("LINE", 612, 625), ("PHONO", 630.5, 651), ("LINE", 793, 806), ("PHONO", 811.5, 832)):
    rt(t, a, b, 345.4, 351)
rt("GND", 694, 708.5, 359.5, 366.8)
for x in (520.3, 656.5, 747.6):
    rt("L", x - 1.4, x + 1.6, 396.5, 402.8)
    rt("R", x - 2.2, x + 1.9, 438.5, 445.2)
for t, a, b in (
    ("LINE", 581.5, 594),
    ("PHONO", 620.5, 641),
    ("LINE B", 670.5, 689),
    ("LINE A", 712.5, 731),
    ("LINE", 763, 775.5),
    ("PHONO", 802.5, 823),
):
    rt(t, a, b, 462, 468)
rt("OUTPUTS", 503, 536.5, 473.4, 480.4)
rt("INPUTS", 722.5, 749, 473.4, 480.4)
rt("POWER", 318, 343, 327, 334)
rt("AC IN", 320, 339.5, 414, 421)
rt("10V AC~500mA", 302, 357.5, 468, 475)
rt("MADE IN TAIWAN", 303, 356, 478.5, 484.6)


def rbrand(a, b, y0, y1, what):
    x0, x1 = B(a, b)
    P.brand([x0, rz_(y1), x1, rz_(y0)], "REAR", what, face="rear")


rbrand(506, 691, 288.5, 323, "maker logo")
rbrand(378.5, 434, 322, 358, "model name")
rbrand(378, 453, 362, 409, "maker address")
rbrand(378, 473, 412, 484, "approval marks and fine print")

P.gaps = [
    "The rear drawing is not to scale in height: it gives 77.0 for the case with its plate; the solved three-quarter picture gives 71.6 and the used grey unit 72. With the 12.1 of the feet the pictures fit the published 102 over the knobs, so they are used.",
    "Bottom: no picture from below was found; the feet are seen from behind only, their depth and any vents or labels are not known.",
    "Left and Right: both ends are on used photos of the grey version; the current version shows only the left end. They are taken as mirror images.",
    "Front: no straight picture; the apron, the lower front and the socket are read from two solved pictures of the current version, which agree within 1 mm.",
    "Inside: no service manual or inside picture was found. The spare part shop lists this mixer without any products.",
    "Older versions differ in colour and print: a grey plate with a black field, or all black with CH1 to CH3 in words, ten lines round each knob and more lines beside the crossfader; the sheet metal and every place but the power lamp are the same.",
    "Looked for pictures on numark.com, Audiofanzine, Marktplaats, promenademusic and other shops.",
]
P.brief = dict(
    summary="Three-channel scratch mixer in black steel with light grey EQ knobs, paddle levers, wedge faders with white lines and red level lamps; rack ears stand out at both sides.",
    start_from="Numark M6 USB (same knobs, caps, levers and rear sockets).",
    new_shapes=[
        "Conical knobs with pointed notches from the top edge and a white drop pointer.",
        "Flat paddle levers in long openings with round ends.",
        "Top sheet that bends down into a leaning front apron, narrower than the plate.",
        "End walls cut to the slant of the apron at the front.",
        "Tall tapered rubber feet.",
    ],
)
P.play = [
    "The lever over each channel picks its source.",
    "GAIN, TREBLE, MID, BASS and a fader for each channel.",
    "The crossfader blends channel 1 and 3; channel 2 always plays. REVERSE swaps its sides, SLOPE sets its curve.",
    "CUE picks the channel for the headphones, CUE MIX blends it with the master.",
    "METER shows the master or the cued channel.",
]
R = P.raw
for k, f in (("ANGLE", "angle"), ("K78", "k78"), ("K75", "k75"), ("F2D", "f2d")):
    if os.path.exists(f"{R}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if os.path.exists(f"{R}/work/flat.json"):
    P.flat_file("ORTHO", "work/flat.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
