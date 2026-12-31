"""RANE SEVENTY A-TRAK Signature Edition, 2 channel battle mixer (2021).
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private folder raw/rane-seventy-a-trak)
Places on the top, front and rear come from the maker's vector drawings in this edition's own guide (p.5, p.8, p.9). Knobs, screws, pads and
paddles come from pictures of this edition; the straight front and rear pictures were solved with one camera each (90 marks, 0.13 mm in the middle).
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "rane-seventy-a-trak"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
R2 = lambda v: round(float(v), 3) + 0.0

# ---- sources ---------------------------------------------------------------------------------------------------------------
MAN = "manual/Seventy_A-Trak_Edition_-_User_Guide_-_v1.1.pdf"
for k, n, t, tol in (
    ("M5", 5, "top, vector drawing, true to scale", 0.2),
    ("M8", 8, "rear, vector drawing, true to scale", 0.3),
    ("M9", 9, "front, vector drawing, true to scale", 0.25),
):
    P.source(k, MAN, page=n, title=f"A-Trak Edition User Guide v1.1, p.{n}: {t}", tag="drw", tol=tol)
P.source("SPEC", MAN, page=95, title="A-Trak Edition User Guide v1.1, p.95: size, weight, power")
P.source("SPEC94", MAN, page=94, title="A-Trak Edition User Guide v1.1, p.94: specifications")
for k, n, t in (("M6", 6, "what the controls on the top do"), ("M7", 7, "what the controls on the top do, second page")):
    P.source(k, MAN, page=n, title=f"A-Trak Edition User Guide v1.1, p.{n}: {t}")
P.source(
    "STD5",
    "manual/Seventy_User_Guide_v1-3_zyx.pdf",
    page=5,
    title="Standard SEVENTY User Guide v1.3, p.5: top drawing of the sister unit",
    tag="drw",
    tol=0.3,
)
PIC = dict(
    TOP=("long-mcquade_xl_f37470d80debf2b61476f9f1b3611e54.jpg", "maker picture from straight above, 1700 px, 3.5 px per mm"),
    FRONT=("long-mcquade_xl_a9a424a1197c1f99f93d2299d3e570e6.webp", "maker picture of the front, straight on, 5.2 px per mm"),
    REAR=("long-mcquade_xl_74613f46d7a88aa974ea277fae2f119f.webp", "maker picture of the rear, straight on, 5.2 px per mm"),
    RIGHT=("djtechtools_rane_seventy_atrak_front_angle.jpg", "maker picture from the front right: right end, front, top"),
    LEFT=("bonedo_Seventy-A-Track-Angle-Right-Web.jpg", "maker picture from the front left: left end, front, top, 2032 px"),
    LEFT2=("djtechtools_rane_seventy_atrak_left_angle.jpg", "maker picture from the front left, second copy"),
    B09=("bonedo_09_Rane_Seventy_A-TRAK_Test.jpg", "bonedo test unit: left end, front and top"),
    B10=("bonedo_10_Rane_Seventy_A-TRAK_Test.jpg", "bonedo test unit: front with its knobs"),
    B12=("bonedo_12_Rane_Seventy_A-TRAK_Test.jpg", "bonedo test unit: controls close up"),
    B13=("bonedo_13_Rane_Seventy_A-TRAK_Test.jpg", "bonedo test unit: faders and pads close up"),
    B18=("bonedo_18_Rane_Seventy_A-TRAK_Test.jpg", "bonedo test unit: DEPTH, TIME, joystick and paddles close up"),
    B24=("bonedo_24_Rane_Seventy_A-TRAK_Test.jpg", "bonedo test unit: close up"),
    P40=("pcdn_IMG_6540-scaled.jpg", "Crossfader test unit: the whole top"),
    P41=("pcdn_IMG_6541-scaled.jpg", "Crossfader test unit: the front"),
    P28=("pcdn_IMG_6528-scaled.jpg", "Crossfader test unit: knobs close up"),
    P38=("pcdn_IMG_6538.jpg", "Crossfader test unit: effect plate lit, 2340 px"),
    P37=("pcdn_IMG_6537.jpg", "Crossfader test unit: the screen"),
    P33=("pcdn_IMG_6533.jpg", "Crossfader test unit opened: base panel, three magnetic faders"),
    A60=("audiofanzine_rane-seventy-a-trak-signature-edition-6326360.jpg", "owner photo of a used unit"),
    A44=("audiofanzine_rane-seventy-a-trak-signature-edition-7007044.jpg", "owner photo of a second used unit"),
)
for k, (f, t) in PIC.items():
    P.source(k, "photo/" + f, title=t[0].upper() + t[1:], tag="photo", tol=0.3)
SHOP_PAGE = "https://instrumentalparts.com/shop-by-brand/rane-parts/rane-dj-seventy-a-trak-se-spare-parts/"
REC = {os.path.basename(q.get("file") or ""): q for q in json.load(open(f"{RAW}/sources.json"))}
P.source(
    "SFILM",
    "photo/bigcommerce_NP212RAN59__88611.1709323581.png",
    title="Parts shop: film of the effect plate of this edition, on its own",
)
P.source("SMAG", "photo/bigcommerce_rane-mag-four-hero3K__04033.1646772658.jpg", title="Parts shop: Mag Four fader with its cap")
T, FF, RV = P.drawing("work/top.json", "M5"), P.drawing("work/front.json", "M9"), P.drawing("work/rearv.json", "M8")
m5 = lambda v, what="", tol=0.2: drw(v, "M5", what, tol)
m8 = lambda v, what="", tol=0.3: drw(v, "M8", what, tol)
m9 = lambda v, what="", tol=0.25: drw(v, "M9", what, tol)
top = lambda v, what="", tol=0.3: photo(v, "TOP", what, tol)
front = lambda v, what="", tol=0.3: photo(v, "FRONT", what, tol)
rear = lambda v, what="", tol=0.4: photo(v, "REAR", what, tol)
KN = lambda v, what="", tol=0.25: photo(v, "FRONT", what or "camera fit over front and rear picture", tol)
U = lambda x: R2(285 - x)  # the rear drawing is read as the viewer sees it; the unit counts x from its own left
rvx = lambda x, what="", tol=0.3: drw(U(x), "M8", what, tol)

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(285, "SPEC", "11.2 in"), m5(414.12, "top plates, from the drawing scaled by the 285 mm width", 0.5)
CASE_BOTTOM, FOLD, Z_BASE, Z_DECOR, Z_FILM = 5.62, 85.60, 85.60, 86.81, 88.06
FOOT, H = m9(CASE_BOTTOM, "lower edge of the case above the desk"), m9(
    88.36, "printed face above the desk; the rear drawing gives the same"
)
P.identity = dict(
    brand="RANE",
    model="SEVENTY A-TRAK Signature Edition",
    maker="inMusic Brands (RANE)",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=est(2021, "year from our own list; no dated maker page was read", None),
    status="discontinued",
    colours=["silver"],
    naming='Show as "in the style of a 2-channel battle mixer"; never as the maker\'s product.',
    variants=[
        "rane-seventy: the black standard edition. Same case, same places of all controls (drawing against drawing); this edition differs in colour, knobs, screws, printing, handles and in effect key 7 (Fader Fx in place of Delay)."
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=m5(1.2, "corner of the decor plates"),
    wall_y=dict(rear=0, front=R2(D)),
    published=dict(
        width_mm=pub(285, "SPEC", "11.2 in"),
        depth_mm=pub(445, "SPEC", "17.5 in, with handles and ground posts"),
        height_mm=pub(105, "SPEC", "4.13 in, with knobs"),
        weight_kg=pub(5.6, "SPEC", "12.3 lb"),
    ),
    measured=dict(
        overall_depth_mm=photo(453.5, "TOP", "ground posts 16.5 behind the rear wall to the handles 22.9 before the front", 1.5),
        overall_height_mm=KN(107.8, "desk to the knob tops", 0.5),
        case_bottom_above_desk_mm=FOOT,
        plate_stack=dict(
            base=m9(1.21, "steel sheet, z 85.60 to 86.81"),
            decor=m9(1.25, "z 86.81 to 88.06"),
            film=m9(0.30, "z 88.06 to 88.36", 0.15),
        ),
    ),
    feet=dict(
        count=4,
        size_mm=[20.07, 20.07],
        centres_mm=[[39.5, 60], [245.5, 60], [39.5, 354], [245.5, 354]],
        note="x from the front drawing; y is an estimate, no picture of the underside exists",
    ),
    engine=dict(
        body_color="#aeb1b4",
        face_color="#aeb1b4",
        top_color="#b3b6b8",
        legend_color="#0c0c0d",
        legend_dim_color="#0c0c0d",
        top_roughness=0.38,
        top_metalness=0.75,
    ),
    seams=[
        dict(
            y0=164.01,
            y1=165.22,
            what="gap between the upper and the lower decor plate; the effect plate lies in a cut-out of both, with a gap of 1.2 mm all round",
        )
    ],
)
P.materials = [
    dict(
        part="films on the three decor plates",
        material="printed metallic film on steel",
        finish="silver with fine sparkling grain, satin; it goes from light to dark grey as the light changes",
        color="#b3b6b8",
        src="B18",
    ),
    dict(
        part="edges of the decor plates",
        material="bare metal",
        finish="bright line round every plate and opening",
        color="#d6d8da",
        src="B18",
    ),
    dict(
        part="case, front plate, base panel",
        material="steel sheet, painted",
        finish="silver metallic paint with fine grain, satin",
        color="#aeb1b4",
        src="B09",
    ),
    dict(part="printing", material="ink", finish="flat black", color="#0c0c0d", src="P38"),
]
P.specs = dict(
    power="100-240 V, 50/60 Hz, 30 W",
    weight_kg=5.6,
    display="1.6 in OLED",
    pads="16 velocity-sensitive pads",
    faders="three MAG FOUR magnetic faders",
    software="Serato DJ Pro",
)
P.io = [
    dict(panel="rear", what="MAIN OUT, XLR male", count=2),
    dict(panel="rear", what="BOOTH, 1/4 in TRS", count=2),
    dict(panel="rear", what="SESSION OUT and IN, RCA", count=4),
    dict(panel="rear", what="DECK 1 and DECK 2, AUX and PH / CD, RCA", count=8),
    dict(panel="rear", what="phono ground posts", count=2),
    dict(panel="rear", what="slide switches PH / CD", count=2),
    dict(panel="rear", what="slide switches LINE / MIC", count=2),
    dict(panel="rear", what="MIC-1 and MIC-2, XLR and 1/4 in combination socket", count=2),
    dict(panel="rear", what="USB type B", count=2),
    dict(panel="rear", what="USB type A for two TWELVE controllers", count=2),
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


def cuthex(flats, corners, turn=0):
    """a hexagon whose corners are turned off to a circle"""
    f, c = flats / 2, corners / 2
    a = math.degrees(math.acos(f / c))
    q = []
    for i in range(6):
        q += [
            [R2(c * math.sin(math.radians(60 * i + b + turn))), R2(c * math.cos(math.radians(60 * i + b + turn)))]
            for b in [-a, a] + [a + (60 - 2 * a) * t for t in (1 / 3, 2 / 3)]
        ]
    return q


rel = lambda pts, cx, cy: [[R2(x - cx), R2(y - cy)] for x, y in pts]
CROSS = lambda s, w, z, h: [
    dict(box=[s, w, h], at=[0, 0, R2(z - h)], cut=True),
    dict(box=[w, s, h], at=[0, 0, R2(z - h)], cut=True),
]
KNOBS = dict(
    F78=14.58,
    F66=14.58,
    F54=14.58,
    F28=14.58,
    F16=14.58,
    F79=14.58,
    F67=14.58,
    F55=14.58,
    F29=14.58,
    F17=14.58,
    F7=14.58,
    F6=14.58,
    F87=14.58,
    F86=14.58,
    F68=14.58,
    F30=14.58,
    F80=14.58,
    F18=14.58,
    F93=13.68,
    F9=13.68,
    F43=13.68,
    F41=17.7,
    F33=17.7,
    F45=10.66,
    F95=15.69,
    F116=15.69,
    F118=15.69,
)
SMALL = "F94 F92 F10 F0 F89 F88 F8 F83 F90 F12 F5 F82 F91 F2 F4 F77 F65 F42 F44 F31 F27 F39 F34".split()
LOOPS, SQUARE = ["F85", "F11"], ["F37", "F35", "F36"]
MODES, PADS = (
    "F84 F98 F81 F104 F64 F32 F111 F14 F13 F3".split(),
    "F97 F100 F103 F40 F96 F99 F102 F106 F109 F114 F15 F1 F108 F113 F115 F119".split(),
)
WELLS, SLOTS, SCREEN = ["F105", "F110"], ["F101", "F112", "F107", "F117"], ["F38"]
LEDCOL = {"deck1": range(69, 77), "main_l": range(56, 64), "main_r": range(46, 54), "deck2": range(19, 27)}
LEDS = [f"F{i}" for c in LEDCOL.values() for i in c]
SCREWS = [
    (16.86, 7.19),
    (268.12, 7.49),
    (119.39, 6.39),
    (165.48, 6.45),
    (5.72, 157.11),
    (50.99, 157.12),
    (234.06, 157.17),
    (279.30, 157.18),
    (5.70, 171.92),
    (50.98, 171.92),
    (234.07, 171.95),
    (279.32, 171.96),
    (142.5, 207.9),
    (5.59, 289.52),
    (279.41, 289.25),
    (16.82, 406.97),
    (268.41, 406.52),
    (65.61, 120.56),
    (219.27, 120.63),
    (65.57, 188.58),
    (219.09, 188.58),
]
RAD = {
    **{i: 1.15 for i in SMALL + LOOPS + SQUARE},
    **{i: 1.01 for i in MODES + PADS},
    **{i: 2.48 for i in WELLS},
    "F38": 2.32,
    **{i: 1.70 for i in SLOTS},
}
FXP = (58.88, 114.34, 226.12, 195.19)
infx = lambda x, y: FXP[0] < x < FXP[2] and FXP[1] < y < FXP[3]


def holes(where, knob=None, screw=7.0):
    o = [rrect(q.x0, q.y0, q.x1, q.y1, min(RAD[i], min(q.w, q.h) / 2 - 0.02), 6) for i in RAD for q in [T[i]] if where(q.x, q.y)]
    for i, d in KNOBS.items():
        q = T[i]
        e = d if knob is None else knob(i, d)
        if where(q.x, q.y):
            o.append(circle(q.x, q.y, e, 40))
    return (
        o
        + [circle(T[i].x, T[i].y, 2.26, 16) for i in LEDS if where(T[i].x, T[i].y)]
        + [circle(x, y, screw, 32) for x, y in SCREWS if where(x, y)]
    )


CX, CY = 142.5, 207.06

# ---- case and panels -------------------------------------------------------------------------------------------------------
hw, hd, ch, ro, ri, st, fl = 142.5, 207.06, R2(FOLD - CASE_BOTTOM), 1.8, 0.6, 1.2, 12.0
UU = (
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
BACK = arc(-hd + ro, ro, ro, 270, 180, 6) + [[-hd, ch], [R2(-hd + st), ch]] + arc(-hd + ro, ro, ri, 180, 270, 4)
GROOVE_Y, GROOVE_Z, GROOVE_H, GROOVE_DEEP = [(19.0, 135.5), (279.2, 395.3)], [64.0, 45.5, 27.1], 3.4, 0.7
wall = lambda v, what="", tol=0.8: photo(v, "B09", what, tol)
SLOTX = [[R2(a), R2(b)] for a, b in rrect(-(116.3 / 2), -GROOVE_H / 2, 116.3 / 2, GROOVE_H / 2, 1.65, 5)]
P.part(
    "chassis",
    "Chassis: folded steel case, bottom, both ends and rear wall",
    "chassis",
    dict(w=W, d=D, h=m9(ch, "case bottom to the underside of the base panel")),
    dims=dict(
        sheet=m9(1.2, "cut edges of the end walls seen from the front"),
        fold_r_outside=m9(1.5, "long lower edges", 0.4),
        top_fold_r=photo(1.8, "B09", "round shoulder under the top panel", 0.5),
        top_flange_w=est(fl, "the folds that carry the panel are hidden", 6),
        front_relief_l=wall(13.6, "at the front the upper fold of the end walls is cut away: a dark slot from y 400.5"),
        front_relief_z=[wall(84.0, "lower edge of the dark slot; the drawing gives 82.9", 0.9), m9(85.6)],
        rear_joint_w=rear(0.5, "thin dark joint near both corners", 0.2),
        rear_joint_from_side=rear(1.0, "middle of the joint", 0.3),
        groove_y_rear=[wall(19.0, "real unit 20 to 136, maker picture 17 to 134.5", 1.2), wall(135.5, "", 1.2)],
        groove_y_front=[wall(279.2, "real unit 280 to 396, maker picture 278 to 394.5"), wall(395.3)],
        groove_z=[wall(64.0, "middle of the groove above the desk"), wall(45.5), wall(27.1)],
        groove_h=photo(3.4, "RIGHT", "from the dark upper to the bright lower wall", 1.0),
        groove_deep=est(0.7, "pressed line, read from its shade", 0.4),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9",
        tol=0.4,
        base="case bottom, 5.62 above the desk; x and y from the middle of the top",
        solids=[
            dict(pts=UU, d=414.12, within=dict(side=SIDE, w=290)),
            dict(box=[282.3, 2.4, 6], at=[0, R2(-hd), R2(ch - 3)], cut=True),
            dict(side=BACK, w=282.3),
        ]
        + [dict(cyl=[22.2, 4], at=[R2(142.5 - x), R2(-hd - 1), 22.46], axis=[0, 1, 0], cut=True) for x in (70.63, 98.2)]
        + [
            dict(box=[6.02, 4, 3.21], at=[R2(142.5 - x), R2(-hd), R2(49.95 - CASE_BOTTOM - 1.605)], cut=True)
            for x in (190.1, 223.7)
        ]
        + [
            dict(box=[3.21, 4, 6.02], at=[R2(142.5 - 267.385), R2(-hd), R2(z - CASE_BOTTOM - 3.01)], cut=True)
            for z in (64.64, 33.2)
        ]
        + [dict(box=[0.5, 1.3, 78], at=[R2(s * (hw - 1.0)), R2(-hd + 0.6), 1.2], cut=True) for s in (1, -1)]
        + [dict(box=[12.6, 13.7, 2.3], at=[R2(s * (hw - 6.2)), R2(hd - 6.75), R2(ch - 2.1)], cut=True) for s in (1, -1)]
        + [
            dict(pts=SLOTX, d=2 * GROOVE_DEEP, turn=90, at=[R2(s * hw), R2((a + b) / 2 - hd), R2(z - CASE_BOTTOM)], cut=True)
            for s in (1, -1)
            for a, b in GROOVE_Y
            for z in GROOVE_Z
        ],
    ),
    material="steel about 1.2 mm, painted",
    colour="#aeb1b4",
    finish="silver metallic paint, fine sparkling grain, satin",
    detail=[
        "One sheet folded to a tray with round lower edges; the rear wall stands between the end walls with a thin dark joint near both corners.",
        "Six pressed lines in each end wall, three behind and three before the large printed logo zone.",
        "The last 13.6 mm at the front have no upper fold: a dark slot under the top panel.",
        "One bright pan head screw in each end wall near the upper front corner.",
    ],
    refs=[
        ("M9", "front view with the cut edges"),
        ("M8", "rear view"),
        ("B09", "left end of a real unit"),
        ("LEFT", "left end"),
        ("RIGHT", "right end, laid flat with its camera"),
        ("REAR", "rear wall, joints"),
    ],
    build=[
        "Pull the U outline along the depth, round the lower rear edge.",
        "Set the rear wall between the ends with a joint of 0.5 mm.",
        "Press the six lines into both ends.",
        "Take the upper folds away over the last 13.6 mm at the front.",
        "Rear wall: round openings of 22.2 for the two XLR outputs, small ones for the four slide switches; the other sockets hide theirs.",
    ],
    unknown=["underside: openings, screws, labels", "real width of the flanges under the panel"],
)
P.place("chassis", "chassis", CX, CY, FOOT, note="x and y are the middle of the top; z is the case bottom")
FX0, FX1, FZ0, FZ1 = 1.8, 283.2, 7.0, 85.2
P.part(
    "front_plate",
    "Front plate",
    "plate",
    dict(w=front(281.4, "outline"), hgt=front(78.2, "outline"), protrude=est(1.2, "same sheet as the case", 0.3)),
    dims=dict(
        middle_above_desk=front(46.1, "z 7.0 to 85.2"),
        gap_to_case=front(1.4, "dark gap at both sides, .5"),
        corner_notch=front(1.5, "both lower corners are cut out", 0.5),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.4,
        base="back of the plate; x right and y down as you look at the front",
        solids=[
            dict(
                xy=[
                    [-140.7, -39.1],
                    [140.7, -39.1],
                    [140.7, 37.6],
                    [139.2, 37.6],
                    [139.2, 39.1],
                    [-139.2, 39.1],
                    [-139.2, 37.6],
                    [-140.7, 37.6],
                ],
                holes=[
                    rel(circle(x, 92.2 - z, d, 28), CX, 46.1)
                    for x, z, d in (
                        (72.3, 50.4, 9),
                        (72.3, 27.1, 9),
                        (40.2, 27.1, 9),
                        (107.4, 50.4, 9),
                        (142.5, 50.4, 9),
                        (177.6, 50.4, 9),
                        (142.4, 74.1, 7),
                        (249.9, 46.9, 9.2),
                        (230.8, 42.9, 6.6),
                        (40.14, 46.5, 5.2),
                    )
                ]
                + [rel(rrect(x - 3.0, 92.2 - 22.65, x + 3.0, 92.2 - 19.43, 0.2), CX, 46.1) for x in (107.4, 142.5, 177.6)]
                + [rel(rrect(202.5, 92.2 - 45.98, 208.52, 92.2 - 42.77, 0.2), CX, 46.1)],
                h=1.2,
            )
        ],
    ),
    material="steel about 1.2 mm, painted",
    colour="#aeb1b4",
    finish="silver metallic paint, fine grain, black printing",
    detail=[
        "Its face is level with the front edges of the case and the top panel.",
        "The top edge runs right under the base panel.",
    ],
    refs=[("FRONT", "the whole front"), ("M9", "openings and printing"), ("B10", "a real unit"), ("P41", "a second real unit")],
    build=["Flat plate with all openings.", "Leave a dark gap to the end walls."],
    unknown=["how it is fixed: three flat head screws show"],
)
P.place("front_plate", "front_plate", CX, R2(D) - 1.2, front(46.1), face="front", note="x, y, z = middle of its back")
base_hole = lambda i, d: 13.9 if d == 17.7 else 10.66 if i == "F45" else 9.0
P.part(
    "panel_base",
    "Base panel (steel, carries the three decor plates)",
    "plate",
    dict(w=W, d=D, h=m9(1.21, "layer z 85.60 to 86.81")),
    dims=dict(
        corner_r=m5(1.2),
        pot_hole=est(9.0, "under the washers, not visible", 1.5),
        depth_hole=photo(13.9, "B18", "inner edge of the ring round the two DEPTH knobs", 0.5),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M9",
        tol=0.3,
        base="underside, 85.60 above the desk; x and y from the middle",
        xy=rel(rrect(0, 0, 285, 414.12, 1.2), CX, CY),
        holes=[rel(q, CX, CY) for q in holes(lambda x, y: True, base_hole, 3.0)],
    ),
    material="steel, painted",
    colour="#aeb1b4",
    finish="silver metallic paint; seen in the gaps, in the screw holes and as a ring round the DEPTH knobs",
    detail=[
        "The lowest of the three layers of the top.",
        "Round the DEPTH knobs one looks down on it: a sparkling ring 13.9 to 17.7.",
    ],
    refs=[("M9", "the layers seen from the front"), ("B18", "ring round the DEPTH knobs"), ("P33", "the panel from inside")],
    build=["Rounded plate, 285 x 414.1.", "Key openings as in the decor plates, small holes under the knobs."],
    unknown=["size of the holes under the washers"],
)
P.place("panel_base", "panel_base", CX, CY, m9(Z_BASE, "underside"))
cx0, cx1, cy0, cy1, ri2, rp = 57.67, 227.33, 113.13, 196.39, 2.4, 1.2
UPPER = (
    arc(rp, rp, rp, 180, 270, 5)
    + arc(285 - rp, rp, rp, 270, 360, 5)
    + arc(285 - rp, 164.01 - rp, rp, 0, 90, 5)
    + [[cx1, 164.01]]
    + arc(cx1 - ri2, cy0 + ri2, ri2, 0, -90, 5)
    + arc(cx0 + ri2, cy0 + ri2, ri2, 270, 180, 5)
    + [[cx0, 164.01]]
    + arc(rp, 164.01 - rp, rp, 90, 180, 5)
)
LOWER = (
    arc(rp, 165.22 + rp, rp, 180, 270, 5)
    + [[cx0, 165.22]]
    + arc(cx0 + ri2, cy1 - ri2, ri2, 180, 90, 5)
    + arc(cx1 - ri2, cy1 - ri2, ri2, 90, 0, 5)
    + [[cx1, 165.22]]
    + arc(285 - rp, 165.22 + rp, rp, 270, 360, 5)
    + arc(285 - rp, 414.12 - rp, rp, 0, 90, 5)
    + arc(rp, 414.12 - rp, rp, 90, 180, 5)
)
MID = rrect(*FXP, 1.2)
AREA = dict(
    decor_upper=(
        UPPER,
        lambda x, y: y < 164.6 and not infx(x, y),
        142.5,
        82.0,
        "Upper decor plate",
        285,
        164.01,
        "cut-out for the effect plate in its front edge",
    ),
    decor_lower=(
        LOWER,
        lambda x, y: y > 164.6 and not infx(x, y),
        142.5,
        289.66,
        "Lower decor plate",
        285,
        248.9,
        "cut-out for the effect plate in its rear edge",
    ),
    decor_fx=(MID, infx, 142.5, 154.77, "Effect plate", 167.24, 80.85, "lies in the cut-out of the two others"),
)
for id, (xy, inside, cx, cy, nm, w, d, what) in AREA.items():
    P.part(
        id,
        nm,
        "plate",
        dict(w=m5(w), d=m5(d), h=m9(1.25, "layer z 86.81 to 88.06")),
        dims=dict(
            corner_r=m5(1.2),
            gap=m5(1.2, "dark gap to the next plate"),
            **(
                {}
                if id == "decor_fx"
                else dict(
                    cutout_x=[m5(cx0), m5(cx1)],
                    cutout_y=m5(cy0 if "upper" in id else cy1),
                    cutout_r=m5(2.4, "inner corners", 0.5),
                )
            ),
        ),
        look=dict(type="plate"),
        profile=dict(
            kind="outline_xy",
            c="drw",
            src="M5",
            tol=0.2,
            base="underside, on the base panel; x and y from its own middle",
            xy=rel(xy, cx, cy),
            holes=[rel(q, cx, cy) for q in holes(inside)],
        ),
        material="steel with a bright cut edge",
        colour="#cfd2d4",
        finish="bright metal edge; the face is covered by the film",
        detail=[
            what[0].upper() + what[1:] + ".",
            "The bright edge shows as a fine light line round the plate and round every opening.",
        ],
        refs=[
            ("M5", "outline and openings"),
            ("B18", "edges and gaps close up"),
            ("P38", "gaps round the effect plate"),
            ("TOP", "from above"),
        ],
        build=["Cut the outline and all openings from one sheet.", "Leave a dark gap of 1.2 mm to its neighbours."],
    )
    P.place(id, id, cx, R2(cy), m9(Z_DECOR, "on the base panel"))


def shrink(xy, cx, cy, d=0.3):
    """the film stops 0.3 mm inside the plate"""
    n, o = len(xy), []
    for i in range(n):
        (ax, ay), (bx, by), (qx, qy) = xy[i - 1], xy[i], xy[(i + 1) % n]
        u = (qx - ax, qy - ay)
        L = math.hypot(*u) or 1
        o.append([R2(bx - u[1] / L * d), R2(by + u[0] / L * d)])
    return o


film = lambda k: dict(xy=rel(shrink(AREA[k][0], 0, 0), CX, CY), holes=[rel(q, CX, CY) for q in holes(AREA[k][1])])
fu = film("decor_upper")
P.part(
    "overlay_cover",
    "Printed films on the three decor plates (top cover, carries the printing)",
    "plate",
    dict(w=m5(284.4), d=m5(413.5, "three films with their gaps"), h=m9(0.30, "layer z 88.06 to 88.36", 0.15)),
    dims=dict(corner_r=m5(1.2), inside_plate=m9(0.3, "the film stops this far inside the edge of its plate", 0.15)),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M5",
        tol=0.2,
        base="underside, 88.06 above the desk; x and y from the middle of the top. Three films: xy with holes is the upper one, also lists the lower one and the effect plate",
        xy=fu["xy"],
        holes=fu["holes"],
        also=[film("decor_lower"), film("decor_fx")],
    ),
    material="printed metallic plastic film",
    colour="#b3b6b8",
    finish="silver with fine sparkling grain, satin; flat black printing",
    detail=[
        "Three separate films, one on each decor plate.",
        "The metal look changes with the light: near white at the rear and mid grey at the front on the maker picture.",
        "Openings follow the decor plates.",
    ],
    refs=[
        ("M5", "printing and openings"),
        ("TOP", "colour from above"),
        ("P38", "grain and printing close up"),
        ("B18", "grain in the light"),
        ("SFILM", "film of the effect plate on its own"),
    ],
    build=[
        "Three thin films, 0.3 mm smaller than their plates on every side.",
        "Metallic silver with fine grain, black printing.",
        "Cut every opening right through.",
    ],
    unknown=["film material"],
)
P.place("overlay_cover", "overlay_cover", CX, CY, m9(Z_FILM, "on the decor plates"), note="x and y are the middle of the top")

# ---- feet and screws -------------------------------------------------------------------------------------------------------
P.part(
    "foot",
    "Foot: square black block with two soft pads",
    "foot",
    dict(w=m9(20.07), d=est(20.07, "taken square: only its width is drawn", 5), h=FOOT),
    dims=dict(
        body_h=m9(4.41, "z 1.21 to 5.62"),
        edge_r=m9(1.0, "lower edge of the body", 0.3),
        pad_w=m9(6.02),
        pad_h=m9(1.21),
        pad_from_middle=m9(4.74, "middle of each pad"),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9",
        tol=0.4,
        base="the desk",
        solids=[dict(inset=[[1.0, 1.21], [0.3, 1.5], [0, 2.21], [0, 5.62]], w=20.07, d=20.07, r=1.5)]
        + [dict(box=[6.02, 14, 1.4], at=[s * 4.74, 0, 0], r=0.8, colour="#1d1d1f") for s in (1, -1)],
    ),
    material="black plastic with rubber pads",
    colour="#141416",
    finish="matt black",
    refs=[("M9", "both front feet"), ("REAR", "feet under the rear edge"), ("FRONT", "feet under the front edge")],
    build=["Rounded block, two pads below."],
    unknown=["depth of the block and the pads", "place from front to rear"],
)
for i, (x, y) in enumerate(((39.5, 60), (245.5, 60), (39.5, 354), (245.5, 354)), 1):
    P.place(
        "foot", f"foot_{i}", m9(x, "front view"), est(y, "no picture from below; both rows are seen just inside the edges", 25), 0
    )
P.part(
    "panel_screw",
    "Panel screw, bright flat head with cross recess",
    "screw",
    dict(dia=photo(5.5, "B18", "head", 0.3), h=est(5.5, "length is hidden", 2)),
    dims=dict(
        opening_dia=photo(7.0, "B18", "hole in film and decor plate: a light ring round the head", 0.4),
        cross_w=photo(3.2, "B18", "cross", 0.3),
        head_h=est(1.7, "usual flat head of this size", 0.4),
        thread_dia=est(3.0, "usual for this head", 0.3),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B18",
        tol=0.3,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.3, 0], [1.5, 0.3], [1.5, 3.8], [2.75, 5.25], [2.75, 5.5], [0, 5.5]])]
        + CROSS(3.2, 0.8, 5.5, 1.3),
    ),
    material="steel, nickel-plated",
    colour="#c3bfb6",
    finish="bright nickel, warm tone",
    detail=[
        "The standard edition has black screws here.",
        "The head stays under the printed face; round it one sees the silver base panel.",
    ],
    refs=[("B18", "one close up"), ("P38", "four of the effect plate"), ("TOP", "all of them"), ("B12", "close up")],
    build=["Turn the screw, cut the cross."],
    unknown=["thread and length"],
)
for i, (x, y) in enumerate(SCREWS, 1):
    P.place(
        "panel_screw",
        f"panel_screw_{i}",
        top(x, "maker picture with its solved camera", 0.3),
        top(y, "maker picture with its solved camera", 0.3),
        est(82.5, "head 0.4 below the printed face, read from its shade", 0.4),
        face="top",
        rot=(17 * i) % 90,
    )

# ---- knobs -----------------------------------------------------------------------------------------------------------------
LINE, ALU, KB = "#0b0b0c", "#cfd1d2", "#141416"


def knob_body(dh=0.0, line=True, rc=5.36, rt=6.42, rf=6.96, ribs=32, capz=16.10, topz=19.44, wide=0.8):
    z = lambda v: R2(v + dh)
    q = []
    q += [dict(rz=[[0, z(2.0)], [R2(rf - 0.45), z(2.0)], [R2(rt - 0.45), z(capz - 0.3)], [R2(rc), z(capz)], [0, z(capz)]])]
    rib = [
        [R2(rt - 1.0), z(2.0)],
        [rf, z(2.0)],
        [rt, z(capz - 0.35)],
        [R2(rt - 0.4), z(capz + 0.05)],
        [R2(rt - 1.0), z(capz + 0.05)],
    ]
    q += [dict(pts=rib, d=wide, turn=R2(360 / ribs * i)) for i in range(ribs)]
    q += [
        dict(
            rz=[[0, z(capz - 0.1)], [R2(rc), z(capz - 0.1)], [R2(rc), z(topz - 0.65)], [R2(rc - 0.65), z(topz)], [0, z(topz)]],
            colour=ALU,
            metal=True,
        )
    ]
    return q + ([dict(box=[0.65, R2(rc - 0.4), 0.05], at=[0, R2(-(rc - 0.4) / 2), z(topz - 0.02)], colour=LINE)] if line else [])


def knob(id, nm, kind, dh, line, hole, more=(), **kw):
    P.part(
        id,
        nm,
        kind,
        dict(dia=KN(13.92, "foot of the ribbed body", 0.8), h=KN(R2(19.44 + dh), "top of the cap above the panel")),
        dims=dict(
            opening_dia=m5(hole, "hole in the panel"),
            body_top_dia=KN(12.84, "top of the ribbed body", 0.3),
            cap_dia=KN(10.72, "aluminium cap", 0.2),
            body_top_h=KN(R2(16.10 + dh), "ribbed body ends here", 0.3),
            underside_h=KN(R2(2.0 + dh), "lower edge above the panel", 0.4),
            cap_chamfer=photo(0.65, "B18", "bright edge of the cap", 0.2),
            ribs=photo(32, "B18", "counted over the visible half", 2),
            rib_deep=photo(0.45, "B18", "from ridge to groove", 0.15),
            **({"line_w": photo(0.65, "P38", "black line from the middle to the edge", 0.1)} if line else {}),
        ),
        look=dict(
            type="encoder" if kind == "encoder" else "knob",
            style="black ribbed body, spun aluminium cap" + (", black pointer line" if line else ", no line"),
            cap_color=ALU,
            body_color=KB,
            line_color=LINE,
        ),
        profile=dict(
            kind="solids",
            c="photo",
            src="FRONT",
            tol=0.3,
            base="printed face; the line points to the rear at rotation 0",
            solids=knob_body(dh, line),
        ),
        material="black plastic, spun aluminium cap",
        colour=KB,
        finish="body satin black, slightly glossy ridges; cap bright with fine turning rings that throw a cross of light",
        detail=[
            "Hi-fi knob of this edition only: the standard SEVENTY has black rubber knobs.",
            "The body gets 1.1 mm narrower from foot to top; about 32 straight ribs.",
            *more,
        ],
        refs=[
            ("FRONT", "outline and heights, straight on"),
            ("REAR", "outline and heights, straight on"),
            ("B18", "close up"),
            ("P28", "close up of many"),
            ("P38", "caps from above"),
        ],
        build=[
            "Turn the core, set the ribs round it, put the cap on.",
            "Lay the black line on the cap from the middle to the edge." if line else "No line on the cap.",
            "Give the cap a circular brushed finish.",
        ],
        unknown=["shaft and maker number"],
        **kw,
    )


ROT = dict(
    motion=dict(kind="rotate", axis="z", range_deg=m5(300, "from the open ring to the last dot", 6)),
    mount="push fit on the shaft of the pot",
)
END = dict(
    motion=dict(kind="rotate", axis="z", endless=True, press_mm=est(0.5, "usual for such an encoder", 0.3)),
    mount="push fit on the shaft of the encoder",
)
knob(
    "knob_small",
    "Knob: ribbed black body with aluminium cap and black line",
    "knob",
    0,
    True,
    14.58,
    ["Under it one sees a brass-coloured hexagon nut on a bright washer."],
    **ROT,
)
knob(
    "knob_depth",
    "DEPTH knob: the same knob, seated 0.8 mm deeper",
    "knob",
    -0.81,
    True,
    17.7,
    ["Its hole is wider than the others: a sparkling silver ring lies round its foot, the nut sits deeper."],
    **ROT,
)
knob(
    "knob_plain",
    "Knob of SAMPLER LEVEL, CUE MIX and CUE LEVEL (wider hole)",
    "knob",
    0,
    True,
    15.69,
    ["Same knob in a hole of 15.7 mm."],
    **ROT,
)
knob(
    "encoder_scroll",
    "SCROLL / LOAD encoder knob: no line",
    "encoder",
    -0.23,
    False,
    13.68,
    ["Turns without end; a press loads the track."],
    **END,
)
knob(
    "encoder_time",
    "TIME encoder knob: no line",
    "encoder",
    -1.24,
    False,
    13.68,
    ["Stands 1.2 mm lower than the pots; no nut is seen."],
    **END,
)
P.part(
    "knob_big",
    "LP / HP knob: large ribbed body with aluminium cap and black line",
    "knob",
    dict(
        dia=KN(17.94, "top of the ribbed body, the widest size that shows clearly", 0.6),
        h=KN(18.39, "top of the cap above the panel"),
    ),
    dims=dict(
        opening_dia=m5(14.58),
        foot_dia=est(19.0, "foot of the body, half hidden", 0.8),
        cap_dia=KN(15.66, "", 0.6),
        body_top_h=KN(15.05, "", 0.4),
        underside_h=est(0.95, "same step as on the small knob", 0.5),
        ribs=photo(40, "P28", "counted over the visible half", 3),
        line_w=photo(0.8, "P38", "black line", 0.15),
    ),
    look=dict(
        type="knob",
        style="large black ribbed body, spun aluminium cap, black pointer line",
        cap_color=ALU,
        body_color=KB,
        line_color=LINE,
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.5,
        base="printed face; the line points to the rear at rotation 0",
        solids=knob_body(-1.05, True, 7.83, 8.97, 9.5, 40, wide=0.95),
    ),
    material="black plastic, spun aluminium cap",
    colour=KB,
    finish="as the small knob",
    detail=["Wide enough to hide its nut and the hole."],
    refs=[("FRONT", "outline"), ("REAR", "outline"), ("P38", "both from above"), ("P28", "close up")],
    build=["As the small knob, 1.4 times wider."],
    unknown=["shaft and maker number"],
    **ROT,
)
P.part(
    "knob_nut",
    "Nut and washer under each knob",
    "other",
    dict(dia=photo(14.0, "B12", "washer", 0.4), h=photo(3.25, "B12", "washer and nut from the base panel up", 0.5)),
    dims=dict(
        flats=photo(10.8, "B12", "hexagon", 0.4),
        corners=photo(12.2, "B12", "hexagon", 0.4),
        nut_top_above_panel=photo(1.7, "B12", "top of the nut above the printed face", 0.4),
        washer_h=est(0.8, "usual washer", 0.3),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B12",
        tol=0.5,
        base="base panel, 86.81 above the desk",
        solids=[
            dict(xy=circle(0, 0, 14.0, 40), holes=[circle(0, 0, 7, 24)], h=0.8, colour="#c9c9c6", metal=True),
            dict(xy=cuthex(10.8, 12.2), holes=[circle(0, 0, 7, 24)], h=2.45, at=[0, 0, 0.8], metal=True),
        ],
    ),
    material="brass, nickel-plated steel washer",
    colour="#b8a473",
    finish="bright, warm brass tone",
    refs=[("B12", "nuts under the knobs"), ("P28", "close up"), ("FRONT", "nuts of the front knobs")],
    build=["Flat washer, hexagon nut on it."],
    unknown=["thread"],
)
P.part(
    "depth_nut",
    "Nut of the DEPTH knobs, sunk below the panel",
    "other",
    dict(
        w=photo(12.2, "B18", "across the corners", 0.5),
        d=photo(10.8, "B18", "across the flats", 0.5),
        h=est(2.4, "thickness as the other nuts", 0.5),
    ),
    dims=dict(top_below_panel=photo(1.6, "B18", "about level with the silver ring", 0.7)),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B18",
        tol=0.7,
        base="its underside",
        solids=[dict(xy=cuthex(10.8, 12.2), holes=[circle(0, 0, 7, 24)], h=2.4, metal=True)],
    ),
    material="brass",
    colour="#a68c5c",
    finish="bright brass, in shadow",
    refs=[("B18", "both close up"), ("P28", "close up"), ("P38", "from above")],
    build=["Hexagon nut in the hole of the base panel."],
)
SC = dict(
    n=dict(dots=10, zero="open ring", twelve="bar at 12 o'clock"),
    s=dict(positions=["USB A", "PH/CD", "AUX", "USB B"]),
    f=dict(ends=["Low", "Hi"]),
)
PUTS = [
    ("F78", "knob_small", "deck1.source", "Deck 1 source, 4 positions", "SOURCE", "deck 1", "s"),
    ("F66", "knob_small", "deck1.eq_high", "Deck 1 high", "HIGH", "deck 1", "n"),
    ("F54", "knob_small", "mix.main", "Main level", "MAIN", "mix", "n"),
    ("F28", "knob_small", "deck2.eq_high", "Deck 2 high", "HIGH", "deck 2", "n"),
    ("F16", "knob_small", "deck2.source", "Deck 2 source, 4 positions", "SOURCE", "deck 2", "s"),
    ("F79", "knob_small", "deck1.level", "Deck 1 level", "LEVEL", "deck 1", "n"),
    ("F67", "knob_small", "deck1.eq_mid", "Deck 1 mid", "MID", "deck 1", "n"),
    ("F55", "knob_small", "mix.booth", "Booth level", "BOOTH", "mix", "n"),
    ("F29", "knob_small", "deck2.eq_mid", "Deck 2 mid", "MID", "deck 2", "n"),
    ("F17", "knob_small", "deck2.level", "Deck 2 level", "LEVEL", "deck 2", "n"),
    ("F7", "knob_small", "session.in_level", "Session in level", "IN", "session", "n"),
    ("F6", "knob_small", "session.out_level", "Session out level", "OUT", "session", "n"),
    ("F87", "knob_small", "mic1.level", "Mic level", "LEVEL", "mic", "n"),
    ("F86", "knob_small", "mic1.tone", "Mic tone", "TONE", "mic", "f"),
    ("F68", "knob_small", "deck1.eq_low", "Deck 1 low", "LOW", "deck 1", "n"),
    ("F30", "knob_small", "deck2.eq_low", "Deck 2 low", "LOW", "deck 2", "n"),
    ("F80", "knob_big", "deck1.lp_hp", "Deck 1 low pass / high pass filter", "LP/HP", "deck 1", "f"),
    ("F18", "knob_big", "deck2.lp_hp", "Deck 2 low pass / high pass filter", "LP/HP", "deck 2", "f"),
    ("F93", "encoder_scroll", "deck1.scroll_load", "Deck 1 scroll and load", "SCROLL /LOAD", "deck 1", None),
    ("F9", "encoder_scroll", "deck2.scroll_load", "Deck 2 scroll and load", "SCROLL /LOAD", "deck 2", None),
    ("F43", "encoder_time", "fx.time", "Effect time", "TIME", "fx", None),
    ("F41", "knob_depth", "deck1.fx_depth", "Deck 1 effect depth", "DEPTH", "fx", "n"),
    ("F33", "knob_depth", "deck2.fx_depth", "Deck 2 effect depth", "DEPTH", "fx", "n"),
    ("F95", "knob_plain", "sampler.level", "Sampler level", "SAMPLER LEVEL", "sampler", "n"),
    ("F116", "knob_plain", "cue.mix", "Cue mix, cue to main", "CUE MIX", "cue", "n"),
    ("F118", "knob_plain", "cue.level", "Cue level", "CUE LEVEL", "cue", "n"),
]
for f, part, id, nm, lab, sec, sc in PUTS:
    P.put(part, id, (T[f].x, T[f].y), sec, nm, label=lab, manual_ref="p.6, p.7", **({"scale": SC[sc]} if sc else {}))
    if part in ("knob_small", "knob_plain"):
        P.place(
            "knob_nut",
            id + ".nut",
            T[f].x,
            T[f].y,
            m9(Z_DECOR, "on the base panel"),
            face="top",
            rot=(37 * len(id)) % 60,
            note="each nut stands at its own angle",
        )
    if part == "knob_depth":
        P.place("depth_nut", id + ".nut", T[f].x, T[f].y, est(84.4, "in the hole of the base panel", 0.8), face="top", rot=11)

# ---- joystick --------------------------------------------------------------------------------------------------------------
P.part(
    "joystick",
    "BEAT joystick cap",
    "other",
    dict(dia=m5(7.31, "widest place"), h=KN(13.5, "top", 0.5)),
    dims=dict(opening_dia=m5(10.66), waist_dia=m9(4.7, "just over the panel", 0.4), widest_h=m9(11.48, "", 0.5)),
    look=dict(type="joystick", cap_color="#121214"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="M9",
        tol=0.4,
        base="printed face",
        rz=[
            [0, -4],
            [2.35, -4],
            [2.35, 0.1],
            [2.45, 2.5],
            [2.65, 5.0],
            [2.95, 7.5],
            [3.35, 10.0],
            [3.62, 11.2],
            [3.655, 11.6],
            [3.55, 12.3],
            [3.2, 12.95],
            [2.6, 13.3],
            [1.6, 13.48],
            [0, 13.5],
        ],
    ),
    material="black plastic",
    colour="#121214",
    finish="smooth satin black",
    detail=[
        "Slim waist, opens upward to a round head with a gently domed top.",
        "Stands in a dark hole with eight dots round it.",
    ],
    motion=dict(kind="tilt", max_deg=est(12, "limited by the hole", 4), returns=True, press_mm=est(0.5, "usual", 0.3)),
    refs=[("B18", "close up"), ("P38", "from above"), ("M5", "plan"), ("M9", "outline behind the front edge")],
    build=["Turn the outline."],
    unknown=["the switch under it"],
)
P.put("joystick", "fx.beat", (T["F45"].x, T["F45"].y), "fx", "Beat joystick", label="BEAT", manual_ref="p.7")

# ---- keys and pads ---------------------------------------------------------------------------------------------------------
MILK = "#e9eef2"


def key(id, nm, kind, w, d, ow, od, r, top_h, edge, why, more, light, **kw):
    q = [
        [0, -2.5],
        [0, R2(top_h - edge)],
        [R2(0.12 * edge), R2(top_h - 0.6 * edge)],
        [R2(0.45 * edge), R2(top_h - 0.18 * edge)],
        [edge, top_h],
    ]
    P.part(
        id,
        nm,
        kind,
        dict(
            w=m9(w, why, 0.3),
            d=m5(d, why, 0.3),
            h=m9(
                top_h,
                (
                    "top above the printed face"
                    if kind == "pad" or id == "key_mode"
                    else "top above the printed face; two solved pictures give 1.6 to 3.5"
                ),
                0.25 if kind == "pad" or id == "key_mode" else 0.8,
            ),
        ),
        dims=dict(
            opening_w=m5(ow),
            opening_d=m5(od),
            opening_corner_r=m5(RAD["F94"] if r > 1.1 else 1.01),
            edge=m9(edge, "round upper edge", 0.15),
            corner_r=photo(0.9, "P38", "upright corners", 0.3),
            below_panel=est(2.5, "the key goes on under the panel", 1),
        ),
        look=dict(
            type="performance_pad" if kind == "pad" else "button", style="milky translucent block, no print on it", cap_color=MILK
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="M9",
            tol=0.3,
            base="printed face; the key goes on below it",
            solids=[dict(inset=q, w=w, d=d, r=0.9)],
        ),
        light=dict(colour=light),
        material="translucent silicone",
        colour=MILK,
        finish="satin, milky white with a cold tone when it is off; the whole block glows when lit",
        detail=more,
        refs=[
            ("P38", "lit, from above"),
            ("B18", "not lit, close up"),
            ("B13", "not lit"),
            ("M9", "height"),
            ("M5", "place and opening"),
            ("TOP", "lit"),
        ],
        build=[
            "Rounded block with a soft upper edge, a gap of 0.2 to 0.5 mm to the opening.",
            "Light it from inside, brighter in the middle.",
        ],
        **kw,
    )


PRESS = dict(motion=dict(kind="press", travel_mm=est(0.8, "usual for such a key", 0.4)))
key(
    "key_small",
    "Small key, translucent",
    "button",
    12.0,
    6.9,
    12.40,
    7.29,
    1.15,
    2.86,
    0.3,
    "body of the key",
    ["White on this edition; the word stands on the panel, not on the key."],
    "by key, see the control",
    **PRESS,
)
key(
    "key_loop",
    "LOOP ON / OFF key, translucent, wide",
    "button",
    31.5,
    8.98,
    31.91,
    9.38,
    1.15,
    2.86,
    0.3,
    "body of the key",
    ["The widest key."],
    "#ff9d2e",
    **PRESS,
)
key(
    "key_square",
    "Square key (Flex Fx, TAP, SHIFT), translucent",
    "button",
    12.0,
    12.0,
    12.40,
    12.40,
    1.15,
    2.86,
    0.3,
    "body of the key",
    ["Same height as the small keys."],
    "by key, see the control",
    **PRESS,
)
key(
    "key_mode",
    "Pad mode key, translucent",
    "button",
    11.9,
    11.42,
    12.88,
    12.42,
    1.01,
    3.07,
    0.5,
    "body of the key, 0.5 inside the opening",
    ["A little higher than the small keys, softer edge."],
    "by key, see the control",
    **PRESS,
)
key(
    "pad",
    "Performance pad, translucent",
    "pad",
    21.12,
    21.12,
    22.12,
    22.12,
    1.01,
    3.07,
    0.5,
    "body of the pad, 0.5 inside the opening",
    ["Sixteen of them, 27.66 mm from pad to pad.", "Feels strength of the hit."],
    "by pad, see the control",
    motion=dict(kind="press", velocity=True, travel_mm=est(0.5, "silicone over a force sensor", 0.3)),
)
C = dict(
    back="#ff6a78",
    load="#35e08a",
    on="#35e08a",
    echo="#3f9bff",
    loop="#ff9d2e",
    white="#f4f7fa",
    fx="#2f86ff",
    cue="#ffa63a",
    green="#35e67a",
    cyan="#2fd6e8",
    purple="#c56bff",
    orange="#ffb21e",
    pink="#ff4fd0",
    blue="#2f6bff",
    red="#ff6262",
)


def K(part, f, id, sec, nm, lab, c, sub=None):
    P.put(part, id, (T[f].x, T[f].y), sec, nm, label=lab, sublabel=sub, light=C[c], light_src="TOP", manual_ref="p.6, p.7")


for n, (a, b, c, d, e, g, h, i) in (
    (1, ("F94", "F92", "F85", "F83", "F90", "F82", "F91", None)),
    (2, ("F10", "F0", "F11", "F12", "F5", "F2", "F4", None)),
):
    s = f"deck {n}"
    K("key_small", a, f"deck{n}.back", s, f"Deck {n} back", "Back", "back")
    K("key_small", b, f"deck{n}.load_prep", s, f"Deck {n} load prepare", "Load Prep", "load")
    K("key_loop", c, f"deck{n}.loop_on_off", s, f"Deck {n} loop on / off", "LOOP ON /OFF", "loop", "RELOOP")
    K("key_small", d, f"deck{n}.loop_half", s, f"Deck {n} loop half", "×1/2", "loop", "Loop In")
    K("key_small", e, f"deck{n}.loop_double", s, f"Deck {n} loop double", "×2", "loop", "Loop Out")
    K("key_small", g, f"deck{n}.param_left", s, f"Deck {n} parameter left", "PARAMETER", "white")
    K("key_small", h, f"deck{n}.param_right", s, f"Deck {n} parameter right", "PARAMETER", "white")
K("key_small", "F89", "mic1.on_duck", "mic", "Mic on, talk over", "On", "on")
K("key_small", "F88", "mic1.echo", "mic", "Mic echo", "Echo", "echo")
K("key_small", "F8", "session.in_cue", "session", "Session in to cue", "Cue", "cue")
for f, id, lab in (
    ("F77", "echo", "Echo"),
    ("F65", "reverb", "Reverb"),
    ("F42", "brake", "Brake"),
    ("F44", "flanger", "Flanger"),
    ("F31", "phaser", "Phaser"),
    ("F27", "fader_fx", "Fader Fx"),
):
    K("key_small", f, f"fx.{id}", "fx", f"Effect {lab}", lab, "fx")
K("key_square", "F37", "fx.mode", "fx", "Effect Flex Fx, with SHIFT software effects", "Flex Fx", "fx", "SOFTWARE FX")
K("key_square", "F35", "centre.tap", "centre", "Tap tempo", "TAP", "white")
K("key_square", "F36", "centre.shift", "centre", "Shift", "SHIFT", "white")
K("key_small", "F39", "deck1.instant_doubles", "centre", "Deck 1 sync", "SYNC", "green")
K("key_small", "F34", "deck2.instant_doubles", "centre", "Deck 2 sync", "SYNC", "green")
for n in (1, 2):
    for i, (f, lab, c) in enumerate(
        zip(
            MODES[5 * n - 5 : 5 * n],
            ("Hot Cue", "Saved Loop", "Roll", "Sampler", "Transport"),
            ("white", "green", "cyan", "purple", "orange"),
        ),
        1,
    ):
        K("key_mode", f, f"deck{n}.pad_mode_{i}", f"pads {n}", f"Deck {n} pad mode {lab}", lab, c)
    for i, (f, c) in enumerate(
        zip(PADS[8 * n - 8 : 8 * n], ("pink", "green", "white", "blue", "blue", "red", "blue", "green")), 1
    ):
        K("pad", f, f"deck{n}.pad_{i}", f"pads {n}", f"Deck {n} pad {i}", None, c)

# ---- effect paddles -------------------------------------------------------------------------------------------------------
WELL_DEEP, CAPH = est(6.0, "read from the walls of the well on the photo", 2), photo(
    2.4, "B18", "silver cap on the black blade", 0.5
)
P.part(
    "paddle_well",
    "Black well of an effect paddle",
    "bezel",
    dict(w=m5(34.4, "fills the opening of 34.6"), d=m5(34.4), h=est(9.0, "from the floor to just under the panel", 2)),
    dims=dict(
        opening_w=m5(34.60),
        opening_d=m5(34.60),
        opening_corner_r=m5(2.48),
        inner_w=m5(31.70),
        inner_d=m5(31.70),
        inner_r=m5(1.16),
        floor_deep=WELL_DEEP,
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M5",
        tol=1.0,
        base="its underside",
        solids=[
            dict(xy=rrect(-17.2, -17.2, 17.2, 17.2, 2.4), h=1.2),
            dict(
                xy=rrect(-17.2, -17.2, 17.2, 17.2, 2.4), holes=[rrect(-15.85, -15.85, 15.85, 15.85, 1.16)], h=7.6, at=[0, 0, 1.2]
            ),
        ],
    ),
    material="black plastic",
    colour="#0b0b0c",
    finish="satin black, sloping walls",
    detail=["The walls lean inward a little from the bright edge of the panel down to the floor."],
    refs=[("B18", "both wells close up"), ("P38", "from above"), ("M5", "outlines")],
    build=["Square box, open at the top; its rim ends just under the printed face."],
    unknown=["its true depth"],
)
DR = 12.6
P.part(
    "paddle",
    "Effect paddle: rocker drum, black blade, silver cap with a light line",
    "lever",
    dict(w=m5(22.43, "foot of the blade"), d=m5(25.2, "drum"), h=m9(13.7, "top of the cap above the panel")),
    dims=dict(
        drum_w=m5(25.19),
        drum_d=m5(25.20, "as seen from above"),
        drum_r=photo(
            13.9,
            "RIGHT",
            "the lit dot lies 4.8 below the panel (3.8 and 5.7 in two solved pictures), the foot of the blade 0.9 below it",
            1.2,
        ),
        drum_axis_below=photo(14.8, "RIGHT", "middle of the drum below the panel", 1.5),
        blade_foot_d=m5(8.85),
        blade_foot_r=m5(1.89),
        blade_top_w=m5(21.01, "at h 12.7"),
        blade_top_d=m5(7.21, "at h 12.7"),
        top_flat_w=m5(18.87),
        top_flat_d=m5(5.03),
        cap_h=CAPH,
        light_line_w=m5(15.27),
        light_line_d=m5(1.48),
        bar_w=m5(4.07),
        bar_d=m5(0.94),
        dot_w=m5(2.15),
        dot_d=m5(1.60),
    ),
    look=dict(type="paddle_lever", style="silver cap on a black blade, green light line", cap_color="#c9cbcd"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M5",
        tol=0.6,
        base="printed face; middle of the drum in plan",
        solids=[
            dict(cyl=[27.8, 25.19], at=[-12.595, 0, -14.8], axis=[1, 0, 0], within=dict(box=[30, 25.2, 60])),
            dict(box=[25.19, 25.2, 3.0], at=[0, 0, -9.4]),
            dict(inset=[[0, -4.0], [0, 0.5], [0.55, 11.3]], w=22.43, d=8.85, r=1.89),
            dict(inset=[[0.5, 11.3], [0.7, 12.75], [1.78, 13.7]], w=22.43, d=8.85, r=1.89, colour="#c9cbcd", metal=True),
            dict(box=[15.27, 1.48, 0.06], r=0.7, at=[0, 0, 13.68], colour="#2de07e", glow=1.0),
            dict(box=[4.07, 0.94, 0.12], at=[0, -9.70, -4.90], colour="#2de07e", glow=1.0),
            dict(box=[2.15, 1.60, 0.12], r=0.7, at=[0, 9.69, -4.90], colour="#2de07e", glow=1.0),
        ],
    ),
    light=dict(colour="#2de07e"),
    material="black plastic, aluminium cap",
    colour="#0f0f10",
    finish="drum matt black, blade satin black, cap bead-blasted silver with a bevel all round",
    detail=[
        "The cap has a wide bevel and a recessed light line, dark grey when off.",
        "On the drum a small bar at the rear and a dot at the front light up: which side the paddle is locked on.",
        "To the rear it stays in place (LOCK FX), to the front it springs back (ON).",
    ],
    motion=dict(
        kind="rock", axis="x", max_deg=est(25, "read from the room in the well", 8), detent="rear locks, front springs back"
    ),
    refs=[
        ("B18", "both close up"),
        ("P38", "from above, lit"),
        ("M5", "all outlines"),
        ("RIGHT", "both from the front right"),
        ("FRONT", "height"),
    ],
    build=[
        "Lay the drum across the well.",
        "Blade with a small draft, silver cap on it with a bevel.",
        "Light line, bar and dot as thin glowing pieces.",
    ],
    unknown=["place of the axle", "drum below the panel"],
)
for n, f, bx in ((1, "F105", 86.485), (2, "F110", 198.515)):
    P.place(
        "paddle_well",
        f"deck{n}.lock_fx.well",
        T[f].x,
        T[f].y,
        est(79.0, "its rim ends 0.6 below the printed face", 2),
        face="top",
    )
    P.put(
        "paddle",
        f"deck{n}.lock_fx",
        (m5(bx, "middle of the blade"), m5(163.17, "middle of the blade")),
        "fx",
        f"Deck {n} effect paddle",
        label="LOCK FX",
        sublabel="ON",
        light="#2de07e",
        manual_ref="p.7",
    )

# ---- screen ---------------------------------------------------------------------------------------------------------------
SCR = T["F38"]
FRAME_H = photo(0.9, "B18", "the black frame stands a little above the panel", 0.5)
P.part(
    "screen",
    "OLED screen with its black frame",
    "display",
    dict(w=m5(49.6, "fills the opening of 49.88"), d=m5(33.3, "fills the opening of 33.59"), h=FRAME_H),
    dims=dict(
        opening_w=m5(49.88),
        opening_d=m5(33.59),
        opening_corner_r=m5(2.32),
        glass_w=photo(45.6, "P38", "glass inside the bevel", 0.6),
        glass_d=photo(29.6, "P38", "glass inside the bevel", 0.6),
        picture_w=photo(36.5, "P38", "lit field; 1.6 in diagonal is published", 0.8),
        picture_d=photo(18.3, "P38", "lit field", 0.8),
        picture_middle_y=photo(-2.4, "P38", "the lit field sits this far to the rear of the middle", 0.5),
    ),
    look=dict(type="display", style="black glass in a black bevelled frame", text="RANE start picture or effect name"),
    profile=dict(
        kind="solids",
        c="photo",
        src="P38",
        tol=0.6,
        base="printed face",
        solids=[
            dict(inset=[[0, -2.0], [0, 0.5], [0.4, 0.9], [2.0, 0.15], [2.0, -2.0]], w=49.6, d=33.3, r=2.2),
            dict(box=[45.6, 29.6, 0.1], r=0.6, at=[0, 0, 0.1], colour="#050507"),
            dict(box=[36.5, 18.3, 0.03], at=[0, -2.4, 0.2], colour="#0a1a22"),
        ],
    ),
    light=dict(colour="#cfeaf2", kind="OLED, white with a blue tone"),
    material="black plastic frame, glass",
    colour="#0b0b0c",
    finish="frame glossy black, glass clear and black",
    detail=[
        "The frame has a raised round lip and slopes down to the glass.",
        "The lit field sits in the upper part of the glass: 5 mm of black above it, 9 mm below.",
        "The test unit still had its red pull tab of the protective film: do not copy it.",
    ],
    refs=[
        ("P38", "lit, from above"),
        ("P37", "lit, close up"),
        ("B18", "edge of the frame"),
        ("M5", "opening"),
        ("SPEC94", "1.6 in OLED"),
    ],
    build=["Black frame with a lip, glass 0.7 mm below the lip, lit field on it."],
    unknown=["exact height of the lip"],
)
P.put("screen", "display", (SCR.x, SCR.y), "fx", "OLED screen", manual_ref="p.7")

# ---- faders ---------------------------------------------------------------------------------------------------------------
WHITE = "#eef0f0"
WIDE = [[-11.1, 1.77], [11.1, 1.77], [10.45, 14.07], [10.2, 15.0], [9.4, 15.81], [-9.4, 15.81], [-10.2, 15.0], [-10.45, 14.07]]
NH = [[5.94, 1.77], [5.35, 4.7], [4.88, 7.8], [4.5, 11.0], [4.31, 14.07], [3.85, 15.0], [3.1, 15.55], [2.32, 15.81]]
NARROW = [[-a, b] for a, b in NH] + NH[::-1]
P.part(
    "fader_cap",
    "Fader cap (two channel faders and the crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=m5(22.2, "base length"),
            d=m5(11.88, "base width"),
            h=m9(15.81, "top of the cap"),
            color="#131315",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    dims=dict(
        base_above_panel=m9(1.77),
        length_at_14=m9(20.9),
        width_at_14=m5(8.62),
        corner_r=photo(1.0, "B13", "upright edges", 0.4),
        top_flat_l=m9(18.8),
        top_flat_w=m5(4.65),
        top_line_l=m5(17.64, "white line on top, round ends"),
        top_line_w=m5(1.41),
        end_line_w=m9(1.40, "white line down both narrow ends"),
        end_line_top=m9(10.93),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9",
        tol=0.3,
        base="printed face; long side along x, the slot runs along y",
        solids=[
            dict(pts=WIDE, d=14, within=[dict(pts=NARROW, d=26, turn=90), dict(box=[22.2, 11.88, 20], r=1.4)], round=0.3),
            dict(box=[17.64, 1.41, 0.08], r=0.7, at=[0, 0, 15.77], colour=WHITE),
        ]
        + [
            dict(
                pts=[[R2(s * a), b] for a, b in ((11.14, 1.85), (10.66, 10.93), (10.3, 10.93), (10.7, 1.85))], d=1.4, colour=WHITE
            )
            for s in (1, -1)
        ]
        + [dict(box=[1.3, 6.0, 8.5], at=[0, 0, -6.5], colour="#9b9c98", metal=True)],
    ),
    material="black plastic",
    colour="#131315",
    finish="satin black, white printed lines",
    detail=[
        "A long saddle: both long sides fall away steeply.",
        "White line with round ends along the top, a second one down the middle of both narrow ends from h 10.9 to the lower edge.",
        "It rides 1.8 mm above the panel.",
    ],
    motion=dict(kind="slide", axis="along the slot", travel_mm=est(45, "usual for this fader; the slot is 52.4 mm long", 1.5)),
    mount="pushed on the blade of the fader carrier",
    refs=[
        ("B13", "close up"),
        ("FRONT", "crossfader cap, straight on"),
        ("M9", "front outline"),
        ("M5", "plan"),
        ("SMAG", "cap on the fader"),
    ],
    build=[
        "Take the body that the wide outline (x) and the narrow outline (y) share.",
        "White line on the top and on both narrow ends.",
        "Turn it by 90 degrees for the crossfader.",
    ],
    unknown=["width of the metal blade in the slot"],
)
for n, s in ((1, "F101"), (2, "F112")):
    P.put(
        "fader_cap",
        f"deck{n}.channel_fader",
        (T[s].x, top(296.1, "where the maker picture has it; any place in the slot is right", 0.5)),
        "faders",
        f"Deck {n} fader",
        slot=dict(x=T[s].x, y0=T[s].y0, y1=T[s].y1, w=T[s].w, r=1.73),
        manual_ref="p.7",
    )
q = T["F107"]
P.put(
    "fader_cap",
    "crossfader",
    (m5(142.5, "as drawn, any place in the slot is right", 1), q.y),
    "faders",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=q.y, x0=q.x0, x1=q.x1, w=q.h, r=1.73),
    manual_ref="p.7",
)
CW2 = [
    [-5.55, 1.76],
    [5.55, 1.76],
    [4.55, 9.0],
    [4.2, 12.4],
    [3.7, 13.3],
    [2.9, 13.81],
    [-2.9, 13.81],
    [-3.7, 13.3],
    [-4.2, 12.4],
    [-4.55, 9.0],
]
CD2 = [
    [-5.07, 1.76],
    [5.07, 1.76],
    [3.72, 12.06],
    [3.3, 13.1],
    [2.6, 13.6],
    [1.73, 13.81],
    [-1.73, 13.81],
    [-2.6, 13.6],
    [-3.3, 13.1],
    [-3.72, 12.06],
]
P.part(
    "cue_cap",
    "Small fader cap (cue DECK-1 / DECK-2)",
    "fader_cap",
    dict(
        cap=dict(
            w=m5(11.11, "across the slot"),
            d=m5(10.13, "along the slot"),
            h=m9(13.81, "top of the cap"),
            color="#131315",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    dims=dict(
        base_above_panel=m9(1.76),
        d_at_12=m5(7.43),
        top_flat_d=m5(3.45),
        top_line_l=m5(8.1, "white line across the top", 0.5),
        top_line_w=m5(0.7),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9",
        tol=0.4,
        base="printed face; the slot runs along y before it is turned",
        solids=[
            dict(pts=CW2, d=14, within=[dict(pts=CD2, d=26, turn=90), dict(box=[11.11, 10.13, 20], r=1.0)], round=0.3),
            dict(box=[8.1, 0.7, 0.08], r=0.3, at=[0, 0, 13.77], colour=WHITE),
            dict(box=[1.2, 4.0, 7.0], at=[0, 0, -5.0], colour="#111113"),
        ]
        + [
            dict(pts=[[R2(s * a), b] for a, b in ((5.6, 1.85), (4.72, 9.0), (4.3, 9.0), (5.1, 1.85))], d=0.9, colour=WHITE)
            for s in (1, -1)
        ],
    ),
    material="black plastic",
    colour="#131315",
    finish="satin black, white line",
    detail=["A short version of the fader cap with the same kind of white line."],
    motion=dict(kind="slide", axis="along the slot", travel_mm=est(20, "usual for a slot of 27.8 mm", 2)),
    refs=[("B13", "close up"), ("M5", "plan"), ("M9", "outline"), ("B09", "from the left")],
    build=["As the fader cap, shorter."],
    unknown=["how far the white line runs down its sides"],
)
q = T["F117"]
P.put(
    "cue_cap",
    "cue.slider",
    (m5(263.41, "as drawn, any place in the slot is right", 1), q.y),
    "cue",
    "Cue deck 1 or deck 2",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=q.y, x0=q.x0, x1=q.x1, w=q.h, r=1.7),
    label="DECK-1",
    sublabel="DECK-2",
    manual_ref="p.7",
)

# ---- level lights ---------------------------------------------------------------------------------------------------------
P.part(
    "led_lens",
    "Level light: clear light pipe in a small hole",
    "lens",
    dict(dia=m5(2.2, "fills the hole of 2.26", 0.2), h=est(0.1, "looks level with the panel", 0.2)),
    dims=dict(
        opening_dia=m5(2.26, "hole in film and plate"),
        pitch=m5(5.03, "from light to light"),
        below=est(2.5, "the pipe goes down through the panel", 1),
    ),
    look=dict(type="led", style="small clear round light"),
    profile=dict(
        kind="solids", c="drw", src="M5", tol=0.3, base="printed face", solids=[dict(cyl=[2.2, 2.6], at=[0, 0, -2.5], bevel=0.1)]
    ),
    light=dict(colour="see the meter"),
    material="clear plastic",
    colour="#6e7274",
    finish="clear, looks grey when it is off",
    refs=[("M5", "places and size"), ("TOP", "lit"), ("P40", "on a real unit")],
    build=["Clear rod that ends level with the printed face."],
    unknown=["true height of its end"],
)
LCOL = ["#ff3a2a", "#ffd23a", "#ffd23a"] + ["#3fe06a"] * 5
for id, sec, nm, cols in (
    ("deck1.meter", "deck 1", "Deck 1 level", ["deck1"]),
    ("mix.meter", "mix", "Main level, left and right", ["main_l", "main_r"]),
    ("deck2.meter", "deck 2", "Deck 2 level", ["deck2"]),
):
    made = []
    for c in cols:
        for i, n in enumerate(LEDCOL[c], 1):
            f = T[f"F{n}"]
            P.place("led_lens", f"{id}.{c}_{i}", f.x, f.y, H, face="top")
            made.append(f"{id}.{c}_{i}")
    xs = [R2(T[f"F{list(LEDCOL[c])[0]}"].x) for c in cols]
    P.control_of(
        made,
        id,
        (m5(sum(xs) / len(xs)), m5(41.3)),
        sec,
        nm,
        "led_meter",
        w=R2(max(xs) - min(xs) + 2.26),
        d=37.46,
        h=0.1,
        inside=True,
        leds=dict(
            count=8,
            pitch=5.03,
            y0=23.7,
            columns=xs,
            dia=2.26,
            colors=LCOL,
            shape="round",
            note="colours as lit on the maker picture, light 1 is the rear one",
        ),
        manual_ref="p.6",
    )
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "walls.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prints.py")).read())
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
