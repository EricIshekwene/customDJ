"""Reloop RMX-44 BT packet. Run from the packet folder:  python3 tools/packet.py
It needs the private raw folder $RAW_ROOT/reloop-rmx-44-bt/ (pictures, manual, work/top.json, work/rear.json, solved cameras).
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

ID = "reloop-rmx-44-bt"
P = Packet(ID, raw=os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), ID), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
M = "manual/243591_Reloop_IM.pdf"
P.source("TOP", M, page=2, title="Instruction manual V.2 p.2: top view, the maker's CAD as a vector drawing", tag="drw", tol=0.05)
P.source(
    "REAR", M, page=2, title="Instruction manual V.2 p.2: rear view, the maker's CAD as a vector drawing", tag="drw", tol=0.05
)
P.source("P1", M, page=1, title="Instruction manual V.2 p.1: the same top view with the numbers of the controls")
P.source("NAMES", M, page=3, title="Instruction manual V.2 p.3: names of the controls and sockets")
P.source("USE", M, page=4, title="Instruction manual V.2 p.4: how it is connected and what the controls do")
P.source("USE2", M, page=5, title="Instruction manual V.2 p.5: master section and Bluetooth key")
P.source("SPEC", M, page=6, title="Instruction manual V.2 p.6: technical specifications")
P.source(
    "LEGAL", M, page=8, title="Instruction manual V.2 p.8: FCC words, UK distributor, Bluetooth power, print date 28 April 2026"
)
for k, n, t in (
    ("TP", "TP", "Maker picture, straight from above, 1800 px"),
    ("PP", "PP", "Maker picture, three-quarter view, 1800 px"),
    ("BA", "BA", "Maker picture, rear from above, 1800 px"),
    ("FR", "FR", "Maker picture, front from above, 1800 px"),
    ("AB1", "AB1", "Maker picture, rear and left end, 1800 px (an earlier rear print)"),
    ("AB2", "AB2", "Maker picture, from below the front, front wall and right end, 1800 px"),
    ("AB3", "AB3", "Maker picture, close view of the meters and knobs, 1800 px"),
    ("AB4", "AB4", "Maker picture, close view of the mic section and channels 1 to 3, 1800 px"),
    ("AB5", "AB5", "Maker picture, close view of the input levers and channel 4, 1800 px"),
    ("AB6", "AB6", "Maker picture, close view of the right half, 1800 px (an earlier print)"),
):
    P.source(k, f"243591_Reloop_{n}.jpg", title=t, tag="photo", tol=0.2)
for k, n, t in (
    ("TH_TOP", "18662372", "Thomann studio photo, real unit straight from above, switched on"),
    ("TH_FRONT", "18662387", "Thomann studio photo, real unit from the front above, switched on"),
    ("TH_RIGHT", "18662393", "Thomann studio photo, real unit, front wall and right end"),
    ("TH_LEFT", "18662392", "Thomann studio photo, real unit, front wall and left end"),
    ("TH_BACK", "18662377", "Thomann studio photo, real unit, rear wall and top from behind"),
    ("TH_REAR", "18662363", "Thomann studio photo, real unit, rear wall straight on"),
    ("TH_KNOBS", "18662402", "Thomann studio photo, close view of knobs, keys and meters"),
    ("TH_FILTER", "18662407", "Thomann studio photo, close view of the SOUND FILTER knobs"),
    ("TH_FADERS", "18662412", "Thomann studio photo, close view of the faders and slide switches"),
    ("TH_BOTTOM", "18662362", "Thomann studio photo, underside of the real unit"),
    ("TH_OFF", "18662382", "Thomann studio photo, real unit switched off, with its power supply"),
):
    P.source(k, f"thomann_{n}.jpg", title=t, tag="photo", tol=0.5)
P.source(
    "XFCAP",
    "234052_Reloop_PP.jpg",
    title="Maker picture, spare crossfader with the same cap shape, three-quarter view",
    tag="photo",
    tol=0.3,
)
P.source(
    "XFCAP2",
    "234052_Reloop_AB1.jpg",
    title="Maker picture, spare crossfader with the same cap shape, from the side",
    tag="photo",
    tol=0.3,
)
P.source(
    "XFGUIDE",
    "234052_Reloop_IM.pdf",
    page=1,
    title="Maker's guide to changing the crossfader: photos of a sister RMX mixer opened",
)
P.source(
    "AMAZONA",
    url="https://www.amazona.de/test-reloop-rmx-44bt-dj-mixer/",
    title="Review (German): metal case, rubber coated knobs, stiff channel faders",
    kind="page",
)
P.source("THOMANN", url="https://www.thomann.ie/reloop_rmx_44bt.htm", title="Shop page: size, weight, sockets", kind="page")
T, R = P.drawing("work/top.json", "TOP"), P.drawing("work/rear.json", "REAR")
t = lambda v, how, tol=0.05: drw(v, "TOP", how, tol)
r = lambda v, how, tol=0.05: drw(v, "REAR", how, tol)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D = T["F3735"].w, T["F3735"].h
H, FOOT = r(88.3, "F1809: upper edge of the top plate above the desk"), R["F1747"].h
PLATE = r(2.0, "F1809: the plate runs from z 86.3 to 88.3")
P.identity = dict(
    brand="Reloop",
    model="RMX-44 BT",
    maker="Global Distribution GmbH & Co. KG (Reloop), Muenster",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=pub(
        2020, "NAMES", "maker's launch news of 10 November 2020: https://www.reloop.com/news/new-rmx-44-bt-475-article"
    ),
    status="current",
    naming='Show as "in the style of a 4-channel club mixer"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t(3.0, "F3735.r"),
    published=dict(
        width_mm=pub(320, "SPEC"),
        depth_mm=pub(379.4, "SPEC", "from the front edge of the plate to the end of the GND post"),
        height_mm=pub(106.4, "SPEC", "desk to the top of the knob pointers"),
        weight_kg=pub(5.4, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=r(106.4, "desk to the top of the pointers, F55"),
        overall_depth_mm=t(379.44, "plate depth 370.0 plus the GND post 9.44 behind it"),
        case_width_mm=R["F1751"].w,
        case_height_mm=R["F1751"].h,
        case_x0_mm=R["F1751"].x0,
        plate_mm=PLATE,
        plate_overhang_ends_mm=r(1.0, "F1751 against F1809: the plate stands out 1.0 at each end"),
        plate_overhang_front_rear_mm=photo(
            1.5, "TH_FRONT", "front wall at y 368.5 (four pictures), rear wall at y 1.5 (BA)", 0.25
        ),
        case_depth_mm=photo(367.0, "TH_BOTTOM", "rear wall to front wall", 0.3),
    ),
    feet=dict(
        count=4,
        dia_mm=18.8,
        centres_mm=[[60.0, 54.6], [260.0, 54.6], [60.0, 316.6], [260.0, 316.6]],
        note="x from the rear drawing, y from the underside photo laid flat, +-0.4",
    ),
    engine=dict(
        body_color="#1c1c1d",
        face_color="#19191a",
        top_color="#1b1b1c",
        legend_color="#ececec",
        legend_dim_color="#dcdcdc",
        top_roughness=0.55,
        top_metalness=0.0,
        body_roughness=0.6,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="sheet steel, powder coated",
        finish="black, fine texture, white screen print",
        color="#1b1b1c",
        src="AB5",
    ),
    dict(part="case", material="sheet steel 1.2 mm, powder coated", finish="black, fine texture", color="#1c1c1d", src="AB1"),
    dict(
        part="knobs",
        material="plastic, rubber coated (AMAZONA)",
        finish="matt black, white, grey or blue ring",
        color="#161617",
        src="TH_FILTER",
    ),
]
P.specs = dict(
    power="12 V DC, 2 A, external supply with EU, UK and US plug",
    consumption_w=8.5,
    weight_kg=5.4,
    line_cd="10 kohm, 0 dBV",
    phono="47 kohm, -36 dBV",
    mic="4.7 kohm, -40 dBV, unbalanced",
    bluetooth="-15 dBFS, 2402 to 2480 MHz, +9.01 dBm, receives only",
    master="1 kohm, 1.9 dBV; balanced 600 ohm",
    booth="1 kohm, 1.9 dBV",
    rec="1 kohm, -0.6 dBV",
    phones="33 ohm, -0.6 dBV",
)
P.io = [
    dict(panel="top", what="mic input, XLR / 6.35 mm combo socket", count=1),
    dict(panel="top", what="headphones, 6.35 mm jack", count=1),
    dict(panel="rear", what="channel inputs, RCA pairs (CD and LINE on 1 and 4, CD and PHONO on 2 and 3)", count=8),
    dict(panel="rear", what="BOOTH, REC and MASTER out, RCA pairs", count=3),
    dict(panel="rear", what="MASTER OUT balanced, XLR male", count=2),
    dict(panel="rear", what="GND post", count=1),
    dict(panel="rear", what="DC inlet 12 V", count=1),
    dict(panel="rear", what="POWER push button", count=1),
]
P.check("width of the top plate in the drawing", W, 320, "SPEC", 0.3)
P.check("depth from the front edge to the end of the GND post", 379.44, 379.4, "SPEC", 0.3)
P.check("height from the desk to the knob pointers", 106.4, 106.4, "SPEC", 0.3)
P.check(
    "case width, rear view against the underside photo laid flat on its other three edges", R["F1751"].w, 318.0, "TH_BOTTOM", 0.5
)


# ---- 3. shapes that come back ---------------------------------------------------------------------------------------------
BLACK, MATT, WHITE, GREY, BLUE, ORANGE = "#1b1b1d", "#17171a", "#e6e9ec", "#7f868d", "#0c9bea", "#ee6d10"
GLOSS, DARK, GOLD, NICKEL, STEEL = "#0f0f11", "#050506", "#cfa75a", "#b9b9ba", "#a7a6a2"
rnd = lambda v: round(float(v), 3)
turn90 = lambda pts: [[-y, x] for x, y in pts]


def circle(x, y, dia, n=40):
    return [
        [rnd(x + dia / 2 * math.cos(2 * math.pi * i / n)), rnd(y + dia / 2 * math.sin(2 * math.pi * i / n))] for i in range(n)
    ]


def rect(x0, y0, x1, y1):
    return [[rnd(x0), rnd(y0)], [rnd(x1), rnd(y0)], [rnd(x1), rnd(y1)], [rnd(x0), rnd(y1)]]


def rounded_rect(x0, y0, x1, y1, r, n=5):
    out = []
    for px, py, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        out += [
            [rnd(px + r * math.cos(math.radians(a + 90 * i / n))), rnd(py + r * math.sin(math.radians(a + 90 * i / n)))]
            for i in range(n + 1)
        ]
    return out


def fillet(r0, z0, r1, z1, n=5):
    """quarter round from (r0, z0), standing, to (r1, z1), lying: the rounded upper edge of a turned or stepped piece"""
    return [
        [rnd(r1 + (r0 - r1) * math.cos(math.pi / 2 * i / n)), rnd(z0 + (z1 - z0) * math.sin(math.pi / 2 * i / n))]
        for i in range(n + 1)
    ]


def flutes(low, high, radius):
    """eleven round grooves at 30 degree steps, none at the pointer; low, high = [radius, height] of a groove's own axis"""
    out = []
    for k in range(1, 12):
        s, c = math.sin(math.radians(30 * k)), -math.cos(math.radians(30 * k))
        run = [(high[0] - low[0]) * s, (high[0] - low[0]) * c, high[1] - low[1]]
        out.append(
            dict(
                cyl=[2 * radius, rnd(math.dist((0, 0, 0), run) + 2)],
                at=[rnd(low[0] * s), rnd(low[0] * c), low[1]],
                axis=[rnd(v) for v in run],
                cut=True,
            )
        )
        out.append(dict(ball=2 * radius, at=[rnd(low[0] * s), rnd(low[0] * c), rnd(low[1] - radius)], cut=True))
    return out


def cross(size, wide, z, deep=1.0):
    """the cross recess of a screw, cut from height z down"""
    return [
        dict(box=[size, wide, deep + 1], at=[0, 0, rnd(z - deep)], cut=True),
        dict(box=[wide, size, deep + 1], at=[0, 0, rnd(z - deep)], cut=True),
    ]


def dish(at, axis, top, floor, deep, sheet, bore=2.95):
    """a round recess pressed into a sheet: first the hole, then the dish; at = its middle on the outer face, axis = outward, bore = hole for the screw"""
    n = math.dist((0, 0, 0), axis)
    u = [v / n for v in axis]
    back = lambda d: [rnd(a - d * b) for a, b in zip(at, u)]
    s = [
        [top / 2, 0.0],
        [top / 2 - 0.25, -0.12 * deep],
        [floor / 2 + 0.25, -0.88 * deep],
        [floor / 2, -deep],
        [bore, -deep],
        [bore, -deep - sheet],
        [floor / 2 + 0.4, -deep - sheet],
        [top / 2 + 0.6, -sheet],
        [top / 2 + 0.6, 0.0],
        [top / 2, 0.0],
    ]
    return dict(cyl=[top, sheet + 0.2], at=back(sheet + 0.1), axis=axis, cut=True), dict(
        rz=[[rnd(a), rnd(b)] for a, b in s], at=[rnd(v) for v in at], axis=axis
    )


S_ = lambda *solids, **kw: dict(kind="solids", solids=[q for s in solids for q in (s if isinstance(s, list) else [s])], **kw)

# ---- 4. pieces: the case ---------------------------------------------------------------------------------------------------
SHEET = r(1.2, "F1767 and F1799: thickness of the end walls and the bottom")
CX0, CX1, CY0, CY1, CZ0, CZ1 = (
    1.0,
    319.0,
    1.5,
    368.5,
    6.3,
    86.3,
)  # outer faces: end walls, rear wall, front wall, bottom, underside of the plate
WALL = 2.7  # inner face of the rear wall
ox, oy, oz = (lambda v: rnd(v - 160)), (lambda v: rnd(v - 185)), (lambda v: rnd(v - 6.3))
sh = float(SHEET)
ENDS = dict(  # both end walls, [y, z]; TH_LEFT and TH_RIGHT laid flat with their solved cameras, the same on both ends
    y0=1.8,
    y1=351.1,
    strip=[354.1, 1.85, 8.5],  # strip of the front wall: starts at this y, its face stands at this x, its lower edge at this z
    screws=[[48.0, 76.3], [185.5, 76.3], [323.0, 76.3]],
    holes=[[115.7, 76.3], [255.2, 76.3]],
    dome=[7.2, 63.3],
    front_dome=[359.1, 63.3],
    vent=dict(y=148.1, z=46.3, rows=7, pitch=4.07, h=2.0, two=(25.0, 2.0), three=(17.0, 1.5, 15.0)),
)
FRONT = dict(screws=[[45.0, 75.4], [160.0, 75.4], [275.0, 75.4]], slits=[[62.5, 81.5], [238.5, 257.5]], tab=[5.0, 9.3])
UNDER = dict(  # underside, [x, y]; TH_BOTTOM laid flat over the lines of its four edges, places brought to the depth they lie in
    feet=[[60.0, 54.6], [260.0, 54.6], [60.0, 316.6], [260.0, 316.6]],
    holes=[[60.0, 34.3], [260.0, 34.3], [60.0, 336.0], [260.0, 336.0]],
    screws=[[158.9, 59.1], [292.1, 136.1], [188.7, 144.2], [52.4, 144.2]],
    dish=dict(top=19.0, floor=9.0, deep=2.5),
    label=dict(at=[210.2, 26.4], w=72.4, d=42.1, turn=-0.88),
)
REC_DEEP, SUNK = 0.7, 0.45  # floor of a pressed dish and face of its screw, both below the wall
DISH = dict(top=10.0, floor=8.0, deep=REC_DEEP, sheet=sh)


def vent_slots():
    """[y0, y1, z] of every slot, rows from the top: two long slots, then three shorter ones, in turn"""
    v, out = ENDS["vent"], []
    for k in range(v["rows"]):
        z = v["z"] + v["pitch"] * (v["rows"] // 2 - k)
        if k % 2:
            a, b, c = v["three"]
            runs = [(-c / 2 - b - a, -c / 2 - b), (-c / 2, c / 2), (c / 2 + b, c / 2 + b + a)]
        else:
            a, b = v["two"]
            runs = [(-b / 2 - a, -b / 2), (b / 2, b / 2 + a)]
        out += [[rnd(v["y"] + p), rnd(v["y"] + q), rnd(z)] for p, q in runs]
    return out


def slit(a, b):
    """low slit at the upper edge of the front or rear wall, outline [x, height]: 1.0 high, a small V notch 2 mm inside both ends"""
    f = oz(85.3)
    return [
        [a, 82.0],
        [a, f],
        [rnd(a + 1.0), f],
        [rnd(a + 2.0), rnd(f - 1.0)],
        [rnd(a + 3.0), f],
        [rnd(b - 3.0), f],
        [rnd(b - 2.0), rnd(f - 1.0)],
        [rnd(b - 1.0), f],
        [b, f],
        [b, 82.0],
    ]


def case_solids():
    ys, xs, zs = ENDS["strip"]
    fold = [[0.85, 0.0], [0.52, 0.06], [0.25, 0.25], [0.06, 0.52], [0.0, 0.85]]
    s = [
        # front: the bottom runs on narrower and turns up into the front wall; the wall is turned back round both ends as a strip
        dict(inset=[*fold, [0.0, 6.0]], w=313.1, d=30.0, r=0.3, at=[0, rnd(oy(CY1) - 15.0), 0]),
        dict(inset=[[0.0, oz(zs)], [0.0, 80.0]], w=rnd(320 - 2 * xs), d=30.0, r=1.2, at=[0, rnd(oy(CY1) - 15.0), 0]),
        dict(box=[330.0, 40.0, 90.0], at=[0, rnd(oy(ys) - 20.0), sh], cut=True),
        dict(box=[rnd(320 - 2 * (xs + sh)), 40.0, 90.0], at=[0, rnd(oy(CY1) - sh - 20.0), sh], cut=True),
    ]
    for a, b in FRONT["slits"]:
        s.append(dict(pts=slit(ox(a), ox(b)), d=4.0, at=[0, oy(CY1), 0], cut=True))
    dishes, tabs = [], []
    for x, z in FRONT["screws"]:
        c, p = dish([ox(x), oy(CY1), oz(z)], [0, 1, 0], **DISH)
        s.append(c), dishes.append(p)
    # bottom and end walls: one folded sheet
    y0, y1 = ENDS["y0"], ENDS["y1"]
    s += [
        dict(inset=[*fold, [0.0, 80.0]], w=318.0, d=rnd(y1 - y0), r=0.3, at=[0, rnd(oy((y0 + y1) / 2)), 0]),
        dict(box=[318.0 - 2 * sh, rnd(y1 - y0 + 6), 90.0], at=[0, rnd(oy((y0 + y1) / 2)), sh], cut=True),
        dict(box=[318.0 - 2 * sh, 4.0, 4.0], at=[0, rnd(oy(WALL) - 2.0), -2.0], cut=True),
    ]
    h = ENDS["vent"]["h"]
    for a, b, z in vent_slots():
        s.append(dict(pts=rounded_rect(oy(a), oz(z) - h / 2, oy(b), oz(z) + h / 2, 0.45, 3), d=330.0, turn=90, cut=True))
    for y, z in ENDS["holes"]:
        s.append(dict(cyl=[3.2, 330.0], at=[-165.0, oy(y), oz(z)], axis=[1, 0, 0], cut=True))
    for y, z in ENDS["screws"]:
        for side in (-1, 1):
            c, p = dish([side * 159.0, oy(y), oz(z)], [side, 0, 0], **DISH)
            s.append(c), dishes.append(p)
    # the corner of the bottom beside the gap
    q = [[158.2, oy(340.0)], [158.2, oy(350.6)], [156.55, oy(352.2)], [156.55, oy(356.0)]]
    s.append(dict(xy=q + [[-a, b] for a, b in q[::-1]], h=sh, at=[0, 0, 0]))
    for x, y in UNDER["screws"]:
        q = UNDER["dish"]
        c, p = dish([ox(x), oy(y), 0.0], [0, 0, -1], q["top"], q["floor"], q["deep"], sh, 1.2)
        s.append(c), dishes.append(p)
    for x, y in UNDER["holes"]:
        s.append(dict(cyl=[3.05, 3.0], at=[ox(x), oy(y), -1.0], cut=True))
    # behind the gaps: the end walls run on inside, one sheet further in; behind the slits: bare metal tabs of the top plate
    tabs += [dict(box=[sh, 24.0, 78.0], at=[side * rnd(160 - xs - 1.5 * sh - 0.1), oy(352.6), sh]) for side in (-1, 1)]
    off, wide = FRONT["tab"]
    tabs += [
        dict(box=[wide, 1.0, 3.0], at=[rnd(ox(a) + off + wide / 2), rnd(oy(CY1) - sh - 0.6), oz(83.3)], colour=STEEL, metal=True)
        for a, b in FRONT["slits"]
    ]
    return s + dishes + tabs


wall_ = lambda v, how, tol=0.4, src="TH_RIGHT": photo(v, src, how, tol)
P.part(
    "case",
    "Case: bottom, front wall and both end walls",
    "chassis",
    dict(
        w=R["F1751"].w,
        d=photo(367.0, "TH_BOTTOM", "from the rear wall to the front wall; four pictures give y 1.5 and y 368.5", 0.3),
        h=r(80.0, "F1751: z 6.3 to 86.3"),
    ),
    look=dict(type="chassis"),
    dims=dict(
        sheet=SHEET,
        edge_round=r(0.85, "F1751, lower corners", 0.1),
        plate_overhang_ends=r(1.0, "F1751 against F1809"),
        plate_overhang_front=photo(1.5, "TH_FRONT", "front wall at y 368.5; the same in TH_RIGHT, AB2 and FR", 0.2),
        plate_overhang_rear=photo(
            1.5, "BA", "rear wall at y 1.5: its printed bars seen with the solved camera; TH_BACK says 1.2", 0.25
        ),
        end_wall_to=wall_(351.1, "front end of the end walls, y"),
        gap_w=wall_(3.0, "gap between end wall and front strip", 0.3),
        strip_from=wall_(354.1, "start of the strip, y"),
        strip_set_in=wall_(0.85, "the strip lies further in than the end wall", 0.2),
        strip_low_z=wall_(8.5, "lower edge of the strip above the desk: 2.2 higher than the end wall (TH_RIGHT and AB2)", 0.4),
        bottom_front_w=wall_(313.1, "width of the bottom in front of the gaps", 0.4, "TH_BOTTOM"),
        dish_dia=R["F1817"].w,
        dish_floor_dia=R["F1818"].w,
        dish_deep=photo(REC_DEEP, "TH_RIGHT", "pressed dish, floor below the wall", 0.25),
        hole_dia=wall_(3.2, "two empty holes in each end wall", 0.3),
        vent_rows=wall_(7, "rows of slots", 0),
        vent_pitch=wall_(4.07, "from row to row", 0.03),
        vent_slot_h=wall_(2.0, "height of a slot", 0.2),
        vent_len=wall_(52.0, "whole block, y 122.1 to 174.1", 0.4),
        under_dish_dia=wall_(19.0, "wide dishes of the underside", 0.5, "TH_BOTTOM"),
        under_dish_deep=est(2.5, "seen from straight below only", 1.0),
        under_hole_dia=wall_(3.05, "four small holes of the underside", 0.15, "TH_BOTTOM"),
    ),
    profile=S_(case_solids(), base="6.3 above the desk", c="drw", src="REAR+TH_LEFT+TH_RIGHT+TH_BOTTOM", tol=0.4),
    material="sheet steel 1.2 mm, folded, powder coated",
    colour="#1c1c1d",
    finish="black, fine texture, satin",
    detail=[
        "One folded sheet: the bottom, the front wall and both end walls. The rear wall is a sheet of its own between the end walls.",
        "The front wall is turned back round both ends as a strip 14.4 wide. A gap 3.0 wide, closed from inside by the same black sheet, separates it from the end wall; the strip lies 0.85 further in and ends 2.2 above the lower edge. One round-headed screw sits on it.",
        "Each end wall, the same left and right: three black screws in round pressed dishes in a row near the top (y 48.0, 185.5, 323.0), two empty 3.2 holes between them (y 115.7, 255.2), a dome screw near the rear edge (y 7.2, z 63.3).",
        "Vent in each end wall: seven rows, pitch 4.07; rows 1, 3, 5, 7 have two slots of 25.0 with a bridge of 2.0, rows 2, 4, 6 three slots of 17.0, 15.0 and 17.0 with bridges of 1.5; middle at y 148.1, z 46.3. The maker's renders AB1 and AB2 show the block nearer to the rear (middle at y 100.6); the real unit is taken.",
        "Front wall: three black screws in pressed dishes (x 45, 160, 275, z 75.4) and two low slits at its upper edge, in which a bare metal tab of the top plate shows. No printing.",
        "Underside: four pressed dishes with a bright screw end each, four small holes in line with the feet (a green board shows in them), a white rating label at the rear.",
    ],
    mount="stands on four feet; the top plate lies on it and is held by 11 countersunk screws",
    refs=[
        ("REAR", "case seen from the rear"),
        ("TH_LEFT", "front wall and left end"),
        ("TH_RIGHT", "front wall and right end"),
        ("TH_BOTTOM", "underside"),
        ("AB1", "left end with the vent"),
        ("AB2", "right end and front wall"),
    ],
    build=[
        "Fold bottom and end walls from 1.2 mm sheet: 318.0 wide, y 1.8 to 351.1, z 6.3 to 86.3; round the lower edges 0.85.",
        "Fold the front wall up at y 368.5, turn it back round both corners (radius 1.2) as strips that end at y 354.1.",
        "Cut the vents, the small holes and the two slits at the upper edge of the front wall.",
        "Press the dishes for the screws, then set the screws of their own pieces into them.",
        "Powder texture: fine grain, bump about 0.02 mm, roughness about 0.55.",
    ],
    unknown=["thickness of the front wall (taken as the 1.2 mm of the other walls)", "depth of the dishes in the underside"],
)

RP_Z = (7.5, 85.8)  # lower and upper edge of the rear wall
RCX, RCZ = 160.0, sum(RP_Z) / 2
ru, rv = (lambda x: rnd(RCX - x)), (lambda z: rnd(RCZ - z))
RCA_X = [12.5, 26.5, 42.5, 56.5, 84.5, 98.5, 114.5, 128.5, 146.5, 160.5, 174.5]


def rear_outline():
    top, low = rv(RP_Z[1]), rv(RP_Z[0])
    pts = [[-157.8, low], [-157.8, top]]
    for a, b in ((225.5, 244.5), (75.5, 94.5)):  # slits at the upper edge, from the viewer's left to the right
        f = rv(85.3)
        pts += [
            [ru(b), top],
            [ru(b), f],
            [ru(b - 1.0), f],
            [ru(b - 2.0), rnd(f + 1.0)],
            [ru(b - 3.0), f],
            [ru(a + 3.0), f],
            [ru(a + 2.0), rnd(f + 1.0)],
            [ru(a + 1.0), f],
            [ru(a), f],
            [ru(a), top],
        ]
    return pts + [[157.8, top], [157.8, low]]


REAR_HOLES = (
    [circle(ru(x), rv(76.3), 10.0) for x in (58.0, 160.0, 262.0)]
    + [circle(ru(275.0), rv(17.9), 11.35), rounded_rect(ru(303.85), rv(23.85), ru(294.15), rv(11.95), 0.6)]
    + [circle(ru(x), rv(17.0), 6.0) for x in (260.0, 309.5)]
    + [circle(ru(x), rv(22.8), 24.2, 60) for x in (201.25, 235.25)]
    + [circle(ru(x), rv(z), 10.5) for x in RCA_X for z in (32.9, 18.9)]
)
P.part(
    "rear_panel",
    "Rear wall",
    "panel",
    dict(w=r(315.6, "between the end walls, x 2.2 to 317.8"), h=r(78.3, "z 7.5 to 85.8", 0.3), d=SHEET),
    look=dict(type="plate"),
    dims=dict(
        slit_w=r(19.0, "F1751 region, x 75.5 to 94.5 and 225.5 to 244.5"),
        slit_h=r(1.0, "z 85.3 to 86.3"),
        relief=r(2.0, "small V-shaped notches 2.0 inside both ends of a slit"),
        dish_dia=R["F1817"].w,
        dish_floor_dia=R["F1818"].w,
        dish_deep=photo(REC_DEEP, "TH_REAR", "shadow and light rim of the pressed dish", 0.25),
    ),
    profile=S_(
        dict(xy=rear_outline(), holes=REAR_HOLES, h=sh),
        [dish([ru(x), rv(76.3), sh], [0, 0, 1], **DISH)[1] for x in (58.0, 160.0, 262.0)],
        [
            dict(box=[9.3, 2.6, 0.8], at=[ru((a + b) / 2), rnd(rv(85.3) - 0.1), -0.9], colour=STEEL, metal=True)
            for a, b in ((225.5, 244.5), (75.5, 94.5))
        ],
        base="inner face of the wall",
        c="drw",
        src="REAR",
        tol=0.1,
    ),
    material="sheet steel 1.2 mm, powder coated",
    colour="#1c1c1d",
    finish="black, fine texture, white screen print",
    detail=[
        "Three black screws in pressed round dishes near the upper edge, at x 58, 160 and 262.",
        "Two low slits at the upper edge; a bare metal tab of the top plate about 9.3 wide shows in each.",
        "Openings for 22 RCA sockets, two XLR sockets, power key and DC inlet, two countersinks beside them; the ground post is screwed on.",
        "Stands 0.3 out from the rear ends of the end walls; its lower edge lies 1.2 above the underside.",
    ],
    mount="set between the end walls",
    refs=[
        ("REAR", "all openings, screws and words"),
        ("BA", "rear wall from above"),
        ("TH_REAR", "real unit, straight on"),
        ("AB1", "rear wall at an angle"),
    ],
    build=[
        "Cut a 315.6 x 78.3 x 1.2 plate with the slits and all openings.",
        "Press three dishes.",
        "Print the words white (section printing, face rear).",
    ],
)
P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(w=W, d=D, h=PLATE),
    look=dict(type="plate"),
    dims=dict(
        corner_r=t(3.0, "F3735"),
        countersinks=t(11, "circles of 6.1 mm"),
        edge_round=photo(0.3, "TH_LEFT", "thin bright line along the edge", 0.2),
    ),
    profile=dict(
        kind="xy",
        xy=rounded_rect(-160, -185, 160, 185, 3.0),
        h=2.0,
        base="86.3 above the desk",
        c="drw",
        src="TOP+REAR",
        tol=0.05,
    ),
    material="sheet steel 2.0 mm, powder coated",
    colour="#1b1b1c",
    finish="black, fine texture, white screen print",
    detail=["One flat plate that stands out 1.0 over the case on all four sides.", "All openings and the print are on it."],
    mount="11 black countersunk cross screws",
    refs=[
        ("TOP", "outline, openings, screws, print"),
        ("REAR", "thickness"),
        ("TP", "straight from above"),
        ("TH_TOP", "real unit from above"),
    ],
    build=[
        "Plate 320.0 x 370.0 x 2.0, corner radius 3.0, edges broken 0.3.",
        "Cut every opening named in assembly.json.",
        "Countersink 11 holes 6.1 mm.",
        "Print the words white.",
    ],
)
P.part(
    "inner_board",
    "Dark board under the top plate",
    "other",
    dict(
        w=est(300, "closes the view through the slots", 10),
        d=est(345, "closes the view through the slots", 10),
        h=est(1.6, "usual circuit board", 0.4),
    ),
    look=dict(type="plate"),
    profile=S_(dict(box=[300, 345, 1.6], colour="#070708"), base="own lower face", c="est", src="XFGUIDE", tol=5),
    material="circuit board, black lacquer",
    colour="#070708",
    finish="matt",
    detail=[
        "Not visible as a piece: only keeps light out of the slots and openings. The opened sister mixer in the maker's crossfader guide has its boards close under the top plate."
    ],
    refs=[("XFGUIDE", "boards of a sister mixer under the top plate"), ("TH_FADERS", "slots look black inside")],
    build=["Flat dark sheet about 8 mm below the top plate."],
    unknown=["real size and place of the boards"],
)
FOOT_RZ = [
    [4.5, 3.6],
    [4.5, 0.0],
    [8.06, 0.0],
    *[[v[0], rnd(1.0 - v[1])] for v in fillet(9.06, 0.0, 8.06, 1.0)][::-1],
    [9.4, 6.3],
    [2.0, 6.3],
    [2.0, 3.6],
    [4.5, 3.6],
]
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=r(18.8, "F1747 and F1749, at the case"), h=FOOT),
    look=dict(type="foot"),
    dims=dict(
        bottom_dia=r(18.12, "F1747, at the desk"),
        edge_round=r(1.0, "F1747", 0.1),
        recess_dia=photo(9.0, "TH_BOTTOM", "round recess for the screw, circle through 150 edge points on each foot", 0.1),
        recess_deep=est(3.6, "the screw head lies well below the edge of the foot", 1),
    ),
    profile=S_(dict(rz=FOOT_RZ), base="desk", c="drw", src="REAR+TH_BOTTOM", tol=0.1),
    material="black rubber",
    colour="#2b2b2e",
    finish="matt",
    mount="one black cross screw through its middle",
    refs=[("REAR", "side outline"), ("TH_BOTTOM", "four feet from below")],
    build=["Turn the outline round the vertical axis: a ring with a recess for the screw head."],
)

# ---- screws ----------------------------------------------------------------------------------------------------------------


def screw(
    id,
    name,
    dia,
    h,
    solids,
    cross_,
    what,
    refs,
    colour=GLOSS,
    metal="black steel",
    finish="black, satin",
    base="wall",
    standard=None,
    dims=None,
    tol=0.1,
    c="drw",
    src="REAR",
    build=(),
):
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=h),
        look=dict(type="screw"),
        dims=dict(cross_w=cross_[0], cross_arm=cross_[1], **(dims or {})),
        profile=S_(solids, base=base, c=c, src=src, tol=tol),
        material=metal,
        colour=colour,
        finish=finish,
        detail=[what],
        refs=refs,
        build=list(build) or ["Turn the head from its outline, cut the cross recess about 1 mm deep."],
        standard=standard,
    )


pan = lambda d, h, low=0.0, k=0.45: [
    [0.0, low],
    [d / 2, low],
    [d / 2, rnd(low + (1 - k) * (h - low) * 0.7)],
    *fillet(d / 2, rnd(low + (1 - k) * (h - low) * 0.7), 0.55 * d / 2, rnd(h - 0.08 * (h - low)), 6),
    [rnd(0.25 * d), h],
    [0.0, h],
]
screw(
    "screw_top",
    "Countersunk cross screw of the top plate",
    T["F3866"].w,
    est(2.0, "as thick as the plate; only the face shows", 0.5),
    [
        dict(rz=[[1.6, 0.0], [3.05, 0.0], [3.05, 2.0], [2.66, 1.62], [1.6, 0.7], [1.6, 0.0]], colour="#1b1b1c"),
        dict(rz=[[0.0, 0.1], [1.3, 0.1], [2.6, 1.55], [2.6, 1.8], [2.45, 1.9], [0.0, 1.94]]),
        *cross(2.82, 0.56, 1.94, 0.9),
    ],
    (T["F3867"].w, t(0.56, "F3867, width of an arm")),
    "Lies level with the plate in a countersink of 6.1 mm; a thin dark gap shows round the head.",
    [("TOP", "11 screws with their countersinks"), ("TH_TOP", "real screws"), ("AB4", "close view")],
    base="lower face of the top plate",
    standard="screw_countersunk_phillips_iso7046",
    dims=dict(opening_dia=T["F3865"].w),
    src="TOP",
)
screw(
    "screw_case",
    "Flat cross screw in a pressed dish (rear, front and end walls)",
    photo(5.7, "TH_REAR", "three heads straight from the front, 44 px per mm after enlarging; the drawing has 6.0 (F1819)", 0.1),
    photo(REC_DEEP - SUNK, "TH_BACK", "face of the head above the floor of the dish: 0.45 below the wall", 0.2),
    [dict(rz=[[0.0, -1.2], [1.7, -1.2], [2.85, -0.1], [2.85, 0.18], [2.78, 0.25], [0.0, 0.25]]), *cross(2.6, 0.9, 0.25, 0.9)],
    (photo(2.6, "TH_REAR", "cross with rounded arms; the drawing has 3.36", 0.1), photo(0.9, "TH_REAR", "width of an arm", 0.1)),
    "Countersunk screw with a flat glossy head on the floor of a round pressed dish; its face lies 0.45 below the wall.",
    [
        ("REAR", "three in the rear wall"),
        ("TH_REAR", "real screws in the rear wall"),
        ("TH_LEFT", "in the front wall and the left end"),
        ("TH_RIGHT", "in the right end"),
    ],
    base="floor of the dish",
    standard="screw_countersunk_phillips_iso7046",
    c="photo",
    src="TH_REAR",
    tol=0.15,
)
screw(
    "screw_end",
    "Low round-headed cross screw on the end walls",
    r(6.0, "F1815 and F1816, z 60.3 to 66.3"),
    r(0.69, "F1815 and F1816, stand out of the end walls", 0.05),
    [dict(rz=[[0.0, 0.0], [3.0, 0.0], [2.72, 0.28], [2.1, 0.52], [1.2, 0.66], [0.0, 0.69]]), *cross(2.8, 0.6, 0.69, 0.55)],
    (photo(2.8, "TH_RIGHT", "cross", 0.4), photo(0.6, "TH_RIGHT", "arm", 0.3)),
    "Flat dome near the rear edge of each end wall, the same on the strip in front of the gap.",
    [("REAR", "seen from the side at both ends"), ("TH_LEFT", "on the front strip"), ("AB1", "near the rear edge")],
)
screw(
    "screw_wall",
    "Countersunk cross screw of the rear wall",
    photo(5.9, "TH_REAR", "two heads straight from the front; the drawing has 6.0 (F1837)", 0.1),
    est(1.2, "as thick as the wall; only its face shows", 0.2),
    [dict(rz=[[0.0, 0.0], [1.8, 0.0], [2.95, 1.1], [2.95, 1.16], [0.0, 1.16]]), *cross(2.7, 0.75, 1.16, 0.8)],
    (R["F1838"].w, r(0.75, "F1838, width of an arm")),
    "Two of them, beside the power key and at the outer edge beside the DC inlet. They lie flush with the wall (TH_BACK, BA).",
    [
        ("REAR", "at x 260 and 309.5"),
        ("TH_REAR", "real screws from the front"),
        ("TH_BACK", "real screws at an angle: flush"),
        ("BA", "rear wall"),
    ],
    base="inner face of the rear wall",
    standard="screw_countersunk_phillips_iso7046",
    dims=dict(opening_dia=photo(6.0, "TH_REAR", "countersink", 0.15)),
)
screw(
    "screw_socket",
    "Round-headed cross screw of the RCA and XLR sockets",
    photo(5.8, "TH_REAR", "four heads straight from the front: 5.75 to 5.81; the drawing has 6.28 (F1845)", 0.1),
    t(2.32, "heads reach y -0.82, the wall stands at 1.5; TH_BOTTOM gives y -0.97", 0.25),
    [dict(rz=pan(5.8, 2.32)), *cross(3.51, 1.04, 2.32, 1.2)],
    (R["F1846"].w, r(1.04, "F1846, width of an arm")),
    "Holds a block of four or two RCA sockets, or one corner of an XLR socket. Self-tapping, glossy black, upright rim and rounded top.",
    [
        ("REAR", "ten screws"),
        ("TH_REAR", "real screws, glossy black"),
        ("TH_BACK", "real screws at an angle"),
        ("AB1", "at an angle"),
    ],
    standard="screw_pan_phillips_iso7045",
)
screw(
    "screw_clip",
    "Washer screw of the cable clip",
    R["F1990"].w,
    t(5.11, "top at y -3.61, the wall stands at 1.5", 0.25),
    [
        dict(
            rz=[
                [0.0, 2.55],
                [4.0, 2.55],
                [4.0, 3.05],
                [3.9, 3.15],
                [2.72, 3.15],
                [2.72, 4.1],
                *fillet(2.72, 4.1, 1.6, 5.02, 5),
                [0.0, 5.11],
            ]
        ),
        dict(cyl=[3.0, 2.7], at=[0, 0, 0]),
        *cross(3.52, 0.85, 5.11, 1.1),
    ],
    (R["F1991"].w, r(0.85, "F1991, width of an arm")),
    "Black screw with a flange of 8 mm (7.75 on the real unit); it clamps the nylon clip, so its flange stands 2.5 from the wall.",
    [("REAR", "at x 280, z 53.3"), ("TOP", "from the side"), ("TH_REAR", "real screw"), ("TH_BACK", "real screw at an angle")],
)
screw(
    "screw_foot",
    "Cross screw in a foot",
    photo(8.0, "TH_BOTTOM", "black head in the recess", 0.4),
    est(2.2, "round head, seen from below only", 0.6),
    [dict(rz=pan(8.0, 2.2)), *cross(4.4, 1.3, 2.2, 1.2)],
    (photo(4.4, "TH_BOTTOM", "cross", 0.4), photo(1.3, "TH_BOTTOM", "arm", 0.3)),
    "Black round head, deep in the foot, points down.",
    [("TH_BOTTOM", "four screws from below"), ("REAR", "the feet they hold")],
    base="floor of the recess",
    c="photo",
    src="TH_BOTTOM",
    tol=0.4,
)
screw(
    "screw_under",
    "Bright screw end in a black collar, in a dish of the underside",
    photo(7.9, "TH_BOTTOM", "black collar", 0.2),
    est(1.2, "stands on the floor of the dish; seen from straight below only", 0.6),
    [
        dict(rz=[[1.85, 0.0], [3.95, 0.0], [3.95, 0.7], [3.65, 1.0], [2.2, 1.0], [1.85, 0.75], [1.85, 0.0]]),
        dict(
            rz=[[0.0, -1.0], [1.85, -1.0], [1.85, 0.3], [1.55, 0.3], [1.55, 1.0], [1.35, 1.2], [0.0, 1.2]],
            colour=NICKEL,
            metal=True,
        ),
        dict(cyl=[0.8, 1.0], at=[0, 0, 0.7], cut=True),
    ],
    (photo(0.8, "TH_BOTTOM", "small dark hole in the bright end", 0.3), est(0.4, "too small to read", 0.3)),
    "A bright screw end 3.1 dia inside a black collar 7.9 dia with a thin bright ring on its edge, on the floor of a wide pressed dish. It holds a part inside.",
    [("TH_BOTTOM", "four of them from below"), ("REAR", "the bottom sheet they sit in")],
    colour="#101012",
    base="floor of the dish",
    c="photo",
    src="TH_BOTTOM",
    tol=0.3,
    dims=dict(
        bright_end_dia=photo(3.1, "TH_BOTTOM", "bright end", 0.2),
        bore_dia=photo(3.7, "TH_BOTTOM", "dark ring round the bright end", 0.2),
    ),
    build=["Turn the collar with its broken edge and the bright end in it."],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(
        w=photo(UNDER["label"]["w"], "TH_BOTTOM", "white label, five places on each edge", 0.2),
        d=photo(UNDER["label"]["d"], "TH_BOTTOM", "white label, five places on each edge", 0.2),
        h=est(0.1, "paper or foil", 0.05),
    ),
    look=dict(type="label"),
    profile=S_(
        dict(box=[UNDER["label"]["w"], UNDER["label"]["d"], 0.1], r=2.0),
        base="underside of the case",
        c="photo",
        src="TH_BOTTOM",
        tol=0.5,
    ),
    material="white foil, black print",
    colour="#f1f1f3",
    finish="satin",
    detail=[
        "Under the case at the rear, seen from below it reads with its top toward the rear wall.",
        "Fields: maker's address (Reloop - a division of Global Distribution GmbH & Co. KG, Schuckertstr. 28, 48153 Muenster / Germany); maker's logo (leave blank), www.reloop.com, Designed by Reloop Germany, Assembled in China; Name: RMX-44 BT; Voltage: DC IN 12V = 2A; FCC ID: 2AR5RRMX44BT, IC ID: 26263-RMX44BT, CID: CE2005169; Serial No. (write an invented number); approval signs FCC, EAC, UKCA, RCM, CE and the crossed bin.",
    ],
    refs=[("TH_BOTTOM", "label with all fields"), ("REAR", "the same signs on the rear wall")],
    build=["Thin white card with 2 mm corners; print the fields black on a private texture, without the logo."],
)

# ---- knobs -----------------------------------------------------------------------------------------------------------------
SMALL_BODY = [[0.0, 0.3], [6.95, 0.3], [6.9, 0.5], [5.44, 17.14], *fillet(5.44, 17.14, 4.94, 17.6)[1:], [0.0, 17.6]]
IN_S, IN_B = 2.7, 4.89  # inner end of the pointer on the flat top


def rib(inner, outer, wide=1.5):
    """the pointer: a rib of the ring's plastic from the flat top over the edge down to the ring; outer = its outer face from the top edge down"""
    low = [[rnd(r_ - 1.4), z] for r_, z in outer[::-1] if z < 16.5]
    return [
        dict(
            pts=[[inner + wide / 2, 16.9], [inner + wide / 2, 18.1], *outer, *low, [rnd(outer[0][0] - 1.4), 16.9]],
            d=wide,
            turn=-90,
        ),
        dict(cyl=[wide, 1.2], at=[0, -(inner + wide / 2), 16.9]),
    ]


def knob_small(id, ring, name, seen, look_, line_grey):
    P.part(
        id,
        name,
        "knob",
        dict(dia=t(15.742, "ring, F-id + 1 of every small knob"), h=r(18.1, "top of the pointer above the panel, F40 to F55")),
        look=dict(
            type="knob", style=look_, skirt_dia=15.74, body_color=MATT, cap_color=MATT, ring_color=ring, pointer_color=ring
        ),
        dims=dict(
            opening_dia=t(17.0, "hole in the plate round every small knob"),
            body_dia=r(13.8, "at the foot of the black body"),
            top_dia=t(9.88, "flat top"),
            shoulder_dia=r(10.88, "under the rounded top edge"),
            body_top_h=r(17.6, "flat top above the panel"),
            ring_edge_h=r(0.11, "outer edge of the ring above the panel"),
            ring_inner_h=r(0.5, "ring where it meets the body"),
            flute_count=t(11, "grooves at 30 degree steps, none under the pointer", 0),
            flute_radius=t(1.155, "circle through a groove"),
            pointer_w=t(1.5, "F-id + 2"),
            pointer_inner_r=t(2.70, "round inner end, distance from the middle"),
            pointer_edge_round=r(0.95, "where it turns over the top edge", 0.1),
        ),
        profile=S_(
            dict(rz=SMALL_BODY),
            flutes([7.422, 2.07], [6.094, 17.14], 1.155),
            dict(
                pts=[[-2.55, 0.4], [2.55, 0.4], [1.82, 17.14], [1.62, 17.6], [-1.62, 17.6], [-1.82, 17.14]],
                d=3.2,
                at=[0, -6.55, 0],
                within=dict(rz=[[0.0, 0.3], [7.1, 0.3], [5.64, 17.14], *fillet(5.64, 17.14, 5.14, 17.6)[1:], [0.0, 17.6]]),
            ),
            [
                dict(q, colour=ring)
                for q in (
                    dict(rz=[[0.0, -1.0], [7.87, -1.0], [7.87, 0.11], [6.9, 0.5], [0.0, 0.5]]),
                    *rib(
                        IN_S, [[5.0, 18.1], [5.36, 18.03], [5.67, 17.82], [5.88, 17.51], [5.95, 17.15], [7.41, 0.5], [7.68, 0.2]]
                    ),
                )
            ],
            base="top face",
            c="drw",
            src="TOP+REAR",
            tol=0.05,
        ),
        material="plastic with a soft matt coating; ring and pointer are one insert of coloured plastic",
        colour=MATT,
        finish="matt black body, satin ring",
        detail=[
            "Black tapered body with 11 round grooves that end about 1 mm above the ring; the place under the pointer has no groove but a slightly raised pad.",
            f"The {seen} ring under the body and the pointer are one piece: the pointer starts on the flat top, turns over the edge and runs down the side to the ring.",
            "The ring lies in a hole of 17.0 mm, so a dark gap of 0.6 mm shows round it.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=t(300, "scale dots from -150 to +150 degrees", 2)),
        mount="pushed on the shaft of a potentiometer under the plate",
        refs=[("TOP", "from above"), ("REAR", "from the side"), ("TH_KNOBS", "real knobs, close"), ("AB4", "close view")],
        build=[
            "Turn the black body, cut 11 round grooves at 30 degree steps, leave out the one at the pointer.",
            "Add the pad under the pointer.",
            f"Turn the {seen} ring, add the pointer rib 1.5 wide with a round inner end and 0.3 mm round edges.",
        ],
        unknown=["how deep the ring reaches into the hole"],
    )


knob_small("knob_white", WHITE, "Small knob, white ring and pointer", "white", "ring white pointer", 0)
knob_small("knob_grey", GREY, "Small knob, grey ring and pointer", "grey", "ring grey pointer", 1)
BIG_TOP = (7.536, 7.035)  # radius under the round top edge and of the flat top
BIG_BODY = [
    [0.0, 2.6],
    [8.5, 2.6],
    [8.5, 3.8],
    [8.405, 5.1],
    [BIG_TOP[0], 17.12],
    *fillet(BIG_TOP[0], 17.12, BIG_TOP[1], 17.6)[1:],
    [0.0, 17.6],
]


def knob_big(id, ring, name, seen, look_, light=None):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=t(19.0, "ring, F6886 and the same in F7059, F7001, F6943, F7117"), h=r(18.1, "top of the pointer above the panel")
        ),
        look=dict(type="knob", style=look_, skirt_dia=19.0, body_color=MATT, cap_color=MATT, ring_color=ring, pointer_color=ring),
        dims=dict(
            opening_dia=est(9.0, "hidden under the collar: hole for the shaft", 2),
            collar_dia=r(16.1, "under the ring, from the panel to 1.2"),
            ring_low_h=r(1.2, "lower edge of the ring above the panel"),
            ring_edge_h=r(2.744, "upper edge of the ring"),
            body_foot_h=r(3.8, "where the slope of the ring meets the body"),
            body_dia=r(17.0, "at the foot of the black body"),
            shoulder_dia=r(15.07, "under the rounded top edge", 0.3),
            top_dia=r(14.07, "flat top", 0.3),
            body_top_h=r(17.6, "flat top above the panel"),
            flute_count=t(11, "grooves at 30 degree steps, none under the pointer", 0),
            flute_radius=t(1.44, "circle through a groove", 0.1),
            pointer_w=t(1.5, "pointer"),
            pointer_inner_r=t(4.893, "round inner end, distance from the middle"),
        ),
        profile=S_(
            dict(rz=BIG_BODY),
            flutes([8.82, 5.82], [8.0, 17.14], 1.44),
            dict(
                pts=[
                    [-2.62, 2.8],
                    [2.62, 2.8],
                    [2.62, 3.8],
                    [2.02, 17.12],
                    [1.82, 17.6],
                    [-1.82, 17.6],
                    [-2.02, 17.12],
                    [-2.62, 3.8],
                ],
                d=3.0,
                at=[0, -8.55, 0],
                within=dict(
                    rz=[[0.0, 2.8], [8.79, 2.8], [8.79, 3.8], [7.83, 17.12], *fillet(7.83, 17.12, 7.33, 17.6)[1:], [0.0, 17.6]]
                ),
            ),
            [
                dict(q, colour=ring)
                for q in (
                    dict(rz=[[0.0, 1.2], [9.5, 1.2], [9.46, 2.744], [8.5, 3.8], [0.0, 3.8]]),
                    *rib(
                        IN_B, [[7.19, 18.1], [7.55, 18.03], [7.86, 17.82], [8.07, 17.51], [8.14, 17.15], [9.1, 3.8], [9.4, 2.86]]
                    ),
                )
            ],
            dict(cyl=[16.1, 1.2], colour=MATT),
            base="top face",
            c="drw",
            src="TOP+REAR",
            tol=0.1,
        ),
        material="plastic with a soft matt coating; ring and pointer are one insert of coloured plastic",
        colour=MATT,
        finish="matt black body, satin ring",
        detail=[
            "The same family as the small knob, but it stands on a black collar, so its ring hovers 1.2 mm above the panel.",
            f"Ring and pointer are one piece of {seen} plastic. It is not lit: it looks the same with the mixer switched off.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=t(270, "printed arc from -135 to +135 degrees", 2)),
        mount="pushed on the shaft of a potentiometer under the plate",
        refs=[
            ("TOP", "from above"),
            ("REAR", "from the side"),
            ("TH_FILTER", "real knobs, close"),
            ("TH_KNOBS", "real knobs, close"),
            ("AB5", "close view"),
        ],
        build=[
            "Turn collar, ring and black body.",
            "Cut 11 grooves at 30 degree steps from 5 mm up, add the pad and the pointer rib as on the small knob.",
        ],
    )


knob_big("knob_filter", BLUE, "Large knob, blue ring and pointer (SOUND FILTER)", "light blue", "ring blue pointer")
knob_big("knob_master", GREY, "Large knob, grey ring and pointer (MASTER)", "grey", "ring grey pointer")

# ---- input levers, keys, slide switches ---------------------------------------------------------------------------------------
P.part(
    "lever_well",
    "Black well under an input lever",
    "bezel",
    dict(w=T["F3868"].w, d=T["F3868"].h, h=est(1.0, "black floor", 0.5)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=T["F3868"].w,
        opening_d=T["F3868"].h,
        opening_corner_r=t(3.5, "round ends"),
        floor_below_panel=est(6.0, "the slot looks black, no floor can be seen", 3),
    ),
    profile=S_(dict(box=[24.0, 11.0, 1.0], colour=DARK), base="own floor", c="est", src="TH_RIGHT", tol=2),
    material="black plastic, the body of the switch",
    colour=DARK,
    finish="matt",
    detail=["Slot with round ends in the top plate; behind it the black body of a toggle switch."],
    refs=[("TOP", "four slots"), ("TH_RIGHT", "real slot with its lever"), ("AB5", "close view")],
    build=["Cut the slot 20.2 x 7.0 with round ends, close it from below with a dark floor."],
    unknown=["what lies below the slot"],
)
P.part(
    "input_lever",
    "Input select lever",
    "lever",
    dict(dia=t(4.8, "round lever"), h=est(16.08, "from its pivot 9.8 mm below the panel, on the line of the leaning lever", 1.5)),
    look=dict(type="switch", style="toggle", cap_color=GLOSS),
    dims=dict(
        lean_deg=r(30, "from upright, to the left or right", 0.5),
        tip_above_panel=r(5.16, "highest point of the leaning tip"),
        tip_dx=r(8.04, "middle of the tip from the middle of the slot"),
        end_dia=t(4.2, "flat end inside its rounded edge"),
        edge_round=r(0.3, "F-ids of the tip"),
    ),
    profile=S_(
        dict(
            rz=[
                [0.0, 0.0],
                [2.4, 0.0],
                [2.4, 15.78],
                *fillet(2.4, 15.78, 2.1, 16.08, 3)[1:],
                [1.6, 16.08],
                [1.5, 15.9],
                [0.0, 15.9],
            ]
        ),
        base="its pivot",
        c="drw",
        src="TOP+REAR",
        tol=0.1,
    ),
    material="plastic, glossy black",
    colour=GLOSS,
    finish="glossy",
    detail=[
        "Plain round stick that leans to CD or to LINE / PHONO. On channel 4 it can also stand upright for the Bluetooth input.",
        "The maker's renders show its flat end light grey; on the real unit it is black.",
    ],
    motion=dict(kind="flip", axis="y", range_deg=r(60, "30 degrees to each side", 1)),
    mount="toggle switch under the plate",
    refs=[
        ("TOP", "from above"),
        ("REAR", "from the side, four levers"),
        ("TH_RIGHT", "real lever on channel 1"),
        ("AB5", "channels 3 and 4, close"),
    ],
    build=["Turn the stick, round its end 0.3.", "Set it in the slot, leaning 30 degrees."],
)
CUE_H = 2.1
P.part(
    "key_cue",
    "CUE key with headphone sign",
    "button",
    dict(
        w=t(14.0, "F3791 and the same of the other keys"),
        d=t(9.0, "F3791"),
        h=photo(
            CUE_H,
            "FR",
            "top above the panel: 2.05 in FR, 2.15 in PP and AB2, 1.95 in AB6, 2.0 to 2.2 on the real unit once the shift of its print is taken off",
            0.15,
        ),
    ),
    look=dict(type="button", style="framed_icon", light="#ff7a14", cap_icon="headphones", corner_r=1.5),
    dims=dict(
        corner_r=t(1.5, "F3791"),
        opening_w=T["F3790"].w,
        opening_d=T["F3790"].h,
        opening_corner_r=t(2.0, "F3790"),
        top_print_w=T["F468"].w,
        top_print_d=T["F468"].h,
        top_print_r=t(1.0, "F468"),
        icon_w=t(4.5, "headphone sign"),
        icon_d=t(4.67, "headphone sign"),
        glow_gap=t(0.5, "gap between key and opening on all sides; it glows orange"),
    ),
    profile=S_(
        dict(
            inset=[[0.0, -2.2], [0.0, CUE_H - 0.35], [0.06, CUE_H - 0.12], [0.22, CUE_H]],
            w=14.0,
            d=9.0,
            r=1.5,
            colour=ORANGE,
            glow=0.55,
        ),
        dict(box=[17.0, 12.0, 0.8], r=2.0, at=[0, 0, -3.0], colour=ORANGE, glow=0.8),
        dict(box=[13.0, 8.0, 0.06], r=1.0, at=[0, 0, CUE_H], colour="#1c1410"),
        [
            dict(
                rz=[[1.62, 0], [2.25, 0], [2.25, 0.05], [1.62, 0.05], [1.62, 0]],
                at=[0, -0.05, CUE_H + 0.06],
                colour="#ff7a14",
                glow=0.9,
                within=dict(box=[6, 2.6, 9], at=[0, -1.35, 0]),
            )
        ],
        [
            dict(box=[1.35, 2.5, 0.05], r=0.6, at=[s * 1.6, 0.95, CUE_H + 0.06], turn=s * -18, colour="#ff7a14", glow=0.9)
            for s in (-1, 1)
        ],
        base="top face",
        c="drw",
        src="TOP+TH_KNOBS",
        tol=0.2,
    ),
    material="orange translucent plastic, black print on its top",
    colour=ORANGE,
    finish="satin",
    detail=[
        "The orange body shows as a rim of 0.5 mm round the black-brown field and on all four upright sides.",
        "A lit foot plate of the key lies close under the panel, so the gap of 0.5 mm round the key glows orange too (TH_TOP, TP).",
        "The headphone sign is left open in the black print and glows orange.",
    ],
    light=dict(
        colour="#ff7a14",
        where="the whole body and the headphone sign",
        when="on: the channel is on the headphones; off: dark orange body, sign grey-white",
    ),
    printed="headphone sign",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual for a tact switch", 0.3)),
    mount="tact switch under the plate",
    refs=[
        ("TOP", "five keys"),
        ("TH_KNOBS", "real keys lit, close"),
        ("TH_FADERS", "real key from the side"),
        ("AB4", "maker's picture, close"),
    ],
    build=[
        "Rounded box 14.0 x 9.0 with upright sides and a small edge, on a wider plate that lies under the panel.",
        "Black print 13.0 x 8.0 with the open headphone sign on top.",
        "Orange light from inside.",
    ],
)
BT_H = 2.0
P.part(
    "bt_ring",
    "Black ring round the Bluetooth key",
    "bezel",
    dict(dia=T["F3832"].w, h=r(1.43, "inner edge above the panel", 0.05)),
    look=dict(type="ring"),
    dims=dict(
        edge_h=r(0.578, "outer edge above the panel"),
        edge_round=r(0.3, "outer edge", 0.05),
        slope_out_dia=r(23.08, "where the slope starts"),
        slope_in_dia=t(20.6, "F3831"),
        inner_dia=t(18.24, "F3833: round the key", 0.3),
        opening_dia=est(20.5, "hidden under the ring", 1.5),
    ),
    profile=S_(
        dict(
            rz=[
                [9.45, -1.5],
                [10.1, -1.5],
                [10.1, 0.0],
                [11.75, 0.0],
                [11.75, 0.578],
                [11.66, 0.77],
                [11.54, 0.865],
                [9.6, 1.42],
                [9.45, 1.3],
                [9.45, -1.5],
            ]
        ),
        base="top face",
        c="drw",
        src="TOP+REAR",
        tol=0.05,
    ),
    material="black plastic",
    colour="#151517",
    finish="satin",
    detail=[
        "Flat cone: 0.6 high at the outer edge, 1.4 at the inner edge.",
        "Catches the blue light of the key on its inner slope.",
    ],
    refs=[("TOP", "from above"), ("REAR", "side outline"), ("TH_RIGHT", "real ring"), ("TH_LEFT", "real ring")],
    build=["Turn the outline."],
)
P.part(
    "key_bluetooth",
    "Bluetooth key with lit ring",
    "button",
    dict(
        dia=t(18.24, "F3833, body of the key", 0.2),
        h=photo(
            BT_H,
            "AB2",
            "top above the panel: the far edge of the lit ring lies on it in AB2, FR, PP and AB6; the real unit agrees within 0.3",
            0.2,
        ),
    ),
    look=dict(type="button", style="round_icon", light="#1f8bff"),
    dims=dict(top_dia=t(16.39, "F3834, flat top"), top_print_dia=t(13.0, "F481, black disc")),
    profile=S_(
        dict(
            rz=[[0.0, -1.5], [9.12, -1.5], [9.12, 1.0], [8.45, BT_H - 0.2], [8.2, BT_H], [0.0, BT_H]], colour="#2a8fff", glow=0.9
        ),
        dict(cyl=[13.0, 0.06], at=[0, 0, BT_H], colour="#101526"),
        base="top face",
        c="photo",
        src="TOP+AB2+FR",
        tol=0.2,
    ),
    material="milky translucent plastic, dark print on its top",
    colour="#cfd6dd",
    finish="satin",
    detail=[
        "Lit ring between the dark middle disc and the side of the key; the side glows too.",
        "The Bluetooth sign in the middle disc is a partner logo: leave it blank.",
    ],
    light=dict(
        colour="#1f8bff",
        where="ring and side of the key",
        when="off = waiting, blinking 0.5 s = connecting, 0.2 s = pairing, on = connected, 1 s = clearing the list",
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual for a large key", 0.4)),
    mount="switch under the plate",
    refs=[("TOP", "from above"), ("TH_RIGHT", "real key lit"), ("TH_LEFT", "real key lit"), ("AB6", "maker's picture, close")],
    build=["Turn the milky body, lay the dark disc 13.0 on it.", "Blue light from inside."],
)
P.part(
    "slide_well",
    "Slide switch body in its window",
    "bezel",
    dict(w=T["F3800"].w, d=T["F3800"].h, h=est(1.0, "black body under the plate", 0.5)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=T["F3800"].w,
        opening_d=T["F3800"].h,
        opening_corner_r=photo(1.0, "TH_TOP", "rounded corners on the real unit; the drawing has 0.3", 0.15),
        floor_below_panel=photo(3.0, "TH_FADERS", "black floor beside the knob", 1),
    ),
    profile=S_(dict(box=[14.0, 9.6, 1.0], colour=DARK), base="own lower face", c="est", src="TH_FADERS", tol=1),
    material="black plastic and metal, the body of the switch",
    colour=DARK,
    finish="dark",
    detail=["Rectangular window in the top plate with a black floor; the knob stands in it."],
    refs=[("TOP", "seven windows"), ("TH_FADERS", "real switch, close"), ("TH_KNOBS", "MIC switch")],
    build=["Cut the window 11.3 x 7.0, close it from below with a dark floor."],
)
SL_H = 0.55
P.part(
    "slide_knob",
    "Slide switch knob with a white line",
    "switch",
    dict(
        w=t(5.52, "F3801, along the travel"),
        d=t(6.59, "F3801, across"),
        h=photo(
            SL_H, "TH_FRONT", "top above the panel: its white line stands 0.58 high in TH_FRONT, 0.54 in FR, 0.5 in AB2", 0.15
        ),
    ),
    look=dict(type="switch", style="slide", cap_color="#1a1a1d"),
    dims=dict(
        top_w=photo(4.7, "TH_TOP", "flat top, two switches; the drawing has 4.0 (F3802)", 0.1),
        top_d=photo(6.0, "TH_TOP", "flat top; the drawing has 6.2", 0.1),
        mark_w=photo(1.5, "TH_TOP", "white line, two switches; the drawing has 1.03 (F3803)", 0.1),
        mark_d=photo(5.3, "TH_TOP", "white line; the drawing has 4.73", 0.1),
        travel=t(4.0, "between the end places"),
    ),
    profile=S_(
        dict(inset=[[0.0, -3.0], [0.0, -2.0], [0.28, 0.2], [0.41, SL_H]], w=5.52, d=6.59, r=0.3),
        dict(box=[1.5, 5.3, 0.05], r=0.2, at=[0, 0, SL_H], colour="#f4f4f5"),
        base="top face",
        c="drw",
        src="TOP+TH_TOP+TH_FRONT",
        tol=0.2,
    ),
    material="black plastic with a white line",
    colour="#1a1a1d",
    finish="satin",
    detail=[
        "Black block that stands in its window and ends only about half a millimetre above the panel; narrow bevelled upper edges, the front one catches the light.",
        "Wide white line across the travel, almost as long as the top.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=t(4.0, "end places 2.0 to each side of the middle")),
    mount="slide switch under the plate",
    refs=[
        ("TOP", "seven switches"),
        ("TH_TOP", "real switches from above"),
        ("TH_FRONT", "how low they stand"),
        ("TH_FADERS", "real switch, close"),
        ("TH_KNOBS", "MIC switch, close"),
    ],
    build=["Box 5.52 x 6.59 that leans in a little, top 4.7 x 6.0 at 0.55 above the panel.", "White line 1.5 x 5.3 on top."],
)

# ---- faders ------------------------------------------------------------------------------------------------------------------
CAP_WIDE = [
    [-11.1, 0.0],
    [11.1, 0.0],
    [10.53, 13.48],
    *[[v[0], rnd(v[1])] for v in fillet(10.53, 13.48, 8.57, 15.4)][1:],
    *[[-v[0], v[1]] for v in fillet(10.53, 13.48, 8.57, 15.4)][:0:-1],
    [-10.53, 13.48],
]
CAP_SIDE = [
    [-5.0, 0.0],
    [5.0, 0.0],
    [3.3, 14.7],
    *fillet(3.3, 14.7, 2.31, 15.4, 4)[1:],
    *[[-v[0], v[1]] for v in fillet(3.3, 14.7, 2.31, 15.4, 4)][:0:-1],
    [-3.3, 14.7],
]


def cap(id, name, along, low, what, same=None):
    turned = 90 if along == "x" else 0
    line = [
        [-11.12, 0.0],
        [-10.55, 13.48],
        [-10.0, 14.75],
        [-8.57, 15.42],
        [8.57, 15.42],
        [10.0, 14.75],
        [10.55, 13.48],
        [11.12, 0.0],
        [10.4, 0.0],
        [9.9, 13.3],
        [8.4, 14.6],
        [-8.4, 14.6],
        [-9.9, 13.3],
        [-10.4, 0.0],
    ]
    mm = dict(w=t(22.2, "F3884"), d=t(10.0, "F3884")) if along == "y" else dict(w=t(10.0, "F5100"), d=t(22.2, "F5100"))
    P.part(
        id,
        name,
        "fader_cap",
        dict(cap=dict(**mm, h=r(15.4 + low, "top above the panel"), color=MATT, finish="satin", line=True, line_color="#f2f2f2")),
        look=dict(type="channel_fader" if along == "y" else "crossfader"),
        dims=dict(
            body_h=r(15.4, "from its lower edge to its top"),
            underside_above_panel=r(low, "lower edge above the panel"),
            top_w=r(17.14, "flat top along the wide side", 0.1),
            top_d=r(4.62, "flat top along the narrow side", 0.1),
            corner_r=t(2.0, "corner seen from above", 0.2),
            line_w=t(1.0, "white line"),
            groove=r(0.49, "the line lies in a groove", 0.05),
        ),
        profile=S_(
            [dict(cyl=[3.0, low + 0.5], at=[0, 0, 0], colour=GLOSS)],
            dict(
                pts=CAP_WIDE,
                d=10.0,
                at=[0, 0, low],
                turn=turned,
                round=0.5,
                within=dict(pts=CAP_SIDE, d=22.2, at=[0, 0, low], turn=turned + 90),
            ),
            dict(pts=line, d=1.0, at=[0, 0, low], turn=turned, colour="#f0f1f2"),
            base="top face",
            c="drw",
            src="TOP+REAR",
            tol=0.1,
        ),
        material="black plastic, white insert",
        colour=MATT,
        finish="satin",
        detail=[
            "Wide flat cap, leaning in on all four sides, rounded upper corners.",
            "A white line 1.0 mm wide runs across the top and down both short sides to the lower edge.",
            "Both broad faces carry the maker's sign as a raised mark: leave them plain (maker logo).",
            what,
        ],
        motion=dict(
            kind="slide",
            axis=along,
            travel_mm=(
                t(58.0, "scale from 10 to 0", 0.5)
                if along == "y"
                else t(45.0, "scale from A to B, length of the slot less the stem", 3)
            ),
        ),
        mount="pushed on the flat stem of the fader",
        refs=[
            ("TOP", "from above"),
            ("REAR", "side outline"),
            ("TH_FADERS", "real caps, close"),
            ("XFCAP", "the same cap on a spare crossfader"),
            ("XFCAP2", "the same cap from the side"),
        ],
        build=[
            "Body = what the two outlines (wide side, narrow side) share; round the edges 0.5 to 1.0.",
            "Cut the groove 0.5 deep and lay the white line in it.",
        ],
        same_as=same,
    )


cap("fader_cap", "Channel fader cap", "y", 1.2, "Stands across the slot; the line shows the place on the scale.")
cap("crossfader_cap", "Crossfader cap", "x", 1.4, "The same cap as on the channels, turned by 90 degrees.", "fader_cap")

# ---- meters, lamp ------------------------------------------------------------------------------------------------------------
METER = ["#ff2a1c", "#fbc412", "#62c400", "#62c400", "#62c400", "#62c400"]
P.part(
    "meter_lens",
    "Level meter: black bar with six windows",
    "lens",
    dict(w=t(4.2, "F3737, black bar"), d=t(44.7, "F3737, black bar", 0.1), h=r(0.6, "above the panel")),
    look=dict(type="led_meter", style="dark window"),
    dims=dict(
        corner_r=t(2.1, "round ends"),
        opening_w=T["F3736"].w,
        opening_d=T["F3736"].h,
        opening_corner_r=t(2.27, "slot in the plate"),
        top_w=t(2.2, "flat top"),
        top_d=t(42.7, "flat top"),
        window_w=t(1.7, "one window"),
        window_d=t(4.7, "one window"),
        window_pitch=t(7.0, "from window to window"),
        leds_below_window_top=est(-0.02, "the windows end level with the bar", 0.05),
    ),
    profile=S_(
        dict(inset=[[0.0, -1.5], [0.0, -0.4], [0.06, -0.05], [0.26, 0.25], [0.6, 0.5], [1.0, 0.6]], w=4.2, d=44.7, r=2.1),
        base="top face",
        c="drw",
        src="TOP+REAR",
        tol=0.05,
    ),
    material="black plastic with six clear windows",
    colour="#0d0d0f",
    finish="satin black, windows clear",
    detail=[
        "A slim black bar with round ends and rounded edges stands 0.6 above the plate.",
        "Six rectangular windows level with its flat top. From the rear: PEAK red, 6 yellow, 0, -6, -12, -24 green.",
        "Windows that are off look grey-blue (#71849b).",
    ],
    light=dict(
        colour="#ff2a1c, #fbc412, #62c400", where="one lamp behind each window", when="level of the channel or of the master"
    ),
    mount="light pipe set into the plate from below",
    refs=[
        ("TOP", "six meters"),
        ("REAR", "side outline"),
        ("TH_KNOBS", "real meters, some windows lit"),
        ("AB4", "all windows lit"),
    ],
    build=["Bar 4.2 x 44.7 with round ends, edges rounded 1.0.", "Six windows 1.7 x 4.7, pitch 7.0, with a lamp colour each."],
)
P.part(
    "led_peak",
    "PEAK lamp of the mic channel",
    "led",
    dict(dia=t(3.0, "dome in the drawing", 0.1), h=r(0.2, "top above the panel", 0.05)),
    look=dict(type="lamp", style="led", light="#ff2a1c"),
    dims=dict(opening_dia=T["F3828"].w, dome_r=r(1.5, "ball end of a 3 mm lamp", 0.05)),
    profile=dict(
        kind="revolve",
        rz=[[0.0, -4.0], [1.5, -4.0], [1.5, -1.3], [1.42, -0.82], [1.2, -0.4], [0.86, -0.07], [0.45, 0.13], [0.0, 0.2]],
        base="top face",
        c="drw",
        src="TOP+REAR",
        tol=0.05,
    ),
    material="red clear plastic, 3 mm lamp",
    colour="#a5141a",
    finish="glossy",
    detail=[
        "The round end of a 3 mm lamp stands 0.2 mm above the plate.",
        "Red on the real unit; the maker's renders show it green.",
    ],
    light=dict(colour="#ff2a1c", where="whole dome", when="the mic input is too loud"),
    mount="in a hole of 3.5 mm",
    refs=[("TOP", "place and size"), ("TH_TOP", "red on the real unit"), ("AB4", "green on the maker's render")],
    build=["3 mm lamp, only its dome shows."],
    standard="led_3mm",
)

# ---- sockets on the top --------------------------------------------------------------------------------------------------------
P.part(
    "mic_combo",
    "Mic input, XLR and 6.35 mm jack combined",
    "socket",
    dict(dia=T["F5407"].w, h=r(1.2, "rim above the panel")),
    look=dict(type="socket", style="combo"),
    dims=dict(
        opening_dia=T["F5406"].w,
        rim_edge_round=r(0.5, "outer edge", 0.05),
        rim_in_dia=t(21.64, "inner edge of the rim"),
        bore_dia=t(20.0, "bore"),
        plug_dia=t(14.8, "middle part"),
        jack_hole_dia=t(6.5, "hole for the 6.35 mm plug"),
        pin_hole_dia=t(2.5, "three holes"),
        pin_from_centre=t(4.0, "three holes"),
        rim_floor_deep=est(6.0, "the gap between rim and middle part looks black", 3),
    ),
    profile=S_(
        dict(
            rz=[
                [10.0, -6.0],
                [12.0, -6.0],
                [12.0, -0.3],
                [11.75, -0.3],
                [11.75, 0.7],
                *fillet(11.75, 0.7, 11.25, 1.2, 4)[1:],
                [10.95, 1.2],
                [10.82, 1.1],
                [10.0, -1.2],
                [10.0, -6.0],
            ]
        ),
        dict(box=[6.3, 3.4, 9.0], at=[0, -10.9, -0.6], cut=True),
        dict(cyl=[24.0, 0.4], at=[0, 0, -6.4], colour=DARK),
        dict(rz=[[0.0, -6.0], [7.7, -6.0], [7.7, -0.4], [7.4, -0.1], [0.0, -0.1]], colour="#26262a"),
        [dict(cyl=[6.5, 5.6], at=[0, 0, -5.6], cut=True)],
        [dict(cyl=[2.5, 5.0], at=[x, y, -4.6], cut=True) for x, y in ((-4, 0), (4, 0), (0, 4))],
        [dict(box=[3.0, 3.0, 5.4], at=[s * 8.7, 0, -5.8], colour="#1c1c1f") for s in (-1, 1)],
        dict(box=[5.5, 2.1, 5.2], at=[0, 8.95, -5.8], colour="#1c1c1f"),
        dict(box=[11.0, 3.4, 1.0], at=[0, -9.25, -1.6], r=0.6, colour="#1a1a1c"),
        dict(box=[5.0, 3.6, 1.5], at=[0, -10.8, -0.7], r=0.4, colour="#232326"),
        base="top face",
        c="drw",
        src="TOP+REAR",
        tol=0.1,
    ),
    material="black plastic",
    colour="#1a1a1c",
    finish="satin",
    detail=[
        "Rim 23.5 mm with a rounded edge, notch and push tab of the lock at the rear.",
        "Middle part with the hole for a 6.35 mm plug and three holes for the pins of an XLR plug at the left, right and front.",
        "The name of the socket's maker in relief at the rear of the middle part: leave it blank.",
    ],
    mount="screwed or soldered under the plate, its rim reaches through a hole of 24.2 mm",
    refs=[
        ("TOP", "from above with all holes"),
        ("REAR", "rim from the side"),
        ("TH_TOP", "real socket"),
        ("TH_LEFT", "real socket at an angle"),
        ("AB4", "close view"),
    ],
    build=[
        "Turn the rim, cut the notch at the rear.",
        "Set the middle part 14.8 in the bore and cut its holes.",
        "Add ribs left and right, key at the front, push tab at the rear.",
    ],
    standard="combo_neutrik_ncj6fi_ncj10fi",
)
P.part(
    "phones_jack",
    "Headphone jack 6.35 mm",
    "socket",
    dict(dia=T["F3829"].w, h=photo(0.5, "TH_LEFT", "black collar above the panel", 0.2)),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(
        hole_dia=T["F3830"].w,
        bush_dia=photo(8.6, "TH_LEFT", "bright bush inside the black collar", 0.3),
        opening_dia=est(10.0, "hidden under the collar", 0.8),
    ),
    profile=S_(
        dict(
            rz=[[4.3, -3.0], [4.9, -3.0], [4.9, 0.0], [5.5, 0.0], [5.5, 0.25], [5.2, 0.5], [4.6, 0.5], [4.3, 0.2], [4.3, -3.0]],
            colour="#0e0e10",
        ),
        dict(
            rz=[[3.2, -9.0], [4.3, -9.0], [4.3, 0.3], [4.1, 0.55], [3.7, 0.55], [3.2, 0.0], [3.2, -9.0]],
            colour=NICKEL,
            metal=True,
        ),
        dict(cyl=[8.0, 0.4], at=[0, 0, -9.4], colour=DARK),
        base="top face",
        c="drw",
        src="TOP+TH_LEFT",
        tol=0.2,
    ),
    material="nickel-plated bush in a black plastic collar",
    colour="#0e0e10",
    finish="glossy collar, bright bush",
    detail=["Bright metal bush with a rounded mouth inside a black collar."],
    mount="under the plate",
    refs=[("TOP", "place and sizes"), ("TH_LEFT", "real jack, close"), ("TH_RIGHT", "real jack from the other side")],
    build=["Turn the black collar and the bright bush, leave the hole 6.4 open."],
    standard="jack_6_35_thread_rean_nrj6hf",
)

# ---- sockets on the rear --------------------------------------------------------------------------------------------------------


def rca(id, name, insert, col, out, which, seen):
    top = rnd(out)
    P.part(
        id,
        name,
        "socket",
        dict(dia=r(8.3, "F1867, metal shell"), protrude=t(out, which, 0.25)),
        look=dict(type="socket", style=f"rca_{col}"),
        dims=dict(
            hole_dia=photo(3.4, "TH_REAR", "middle of 22 circle fits; the drawing has 3.0 (F1870)", 0.1),
            hole_edge_dia=photo(4.5, "TH_REAR", "where the funnel round the hole starts; the drawing has 4.0 (F1869)", 0.2),
            insert_dia=photo(6.2, "TH_REAR", "coloured insert, middle of 22 circle fits; the drawing has 6.0 (F1868)", 0.1),
            collar_dia=r(10.5, "F1865, black collar at the wall"),
            collar_top_dia=r(9.491, "F1866"),
            collar_h=photo(
                1.0, "TH_REAR", "from the shift between its two rings; it ends before the edge of the top plate (TOP)", 0.4
            ),
            shell_round=t(1.0, "outer edge of the shell", 0.05),
        ),
        profile=S_(
            dict(rz=[[4.15, 0.0], [5.25, 0.0], [5.25, 0.6], [4.75, 1.0], [4.15, 1.0], [4.15, 0.0]], colour="#111113"),
            dict(
                rz=[
                    [3.1, 0.2],
                    [4.15, 0.2],
                    [4.15, rnd(top - 1.0)],
                    *fillet(4.15, rnd(top - 1.0), 3.35, top, 5)[1:],
                    [3.18, rnd(top - 0.1)],
                    [3.1, rnd(top - 0.3)],
                    [3.1, 0.2],
                ],
                colour=GOLD,
                metal=True,
            ),
            dict(
                rz=[[1.7, 0.3], [3.1, 0.3], [3.1, rnd(top - 0.3)], [2.25, rnd(top - 0.3)], [1.7, rnd(top - 1.3)], [1.7, 0.3]],
                colour=insert,
            ),
            dict(cyl=[3.2, 0.3], at=[0, 0, 0.0], colour="#160808" if col == "red" else "#0d0a0a"),
            base="outer face of the rear wall",
            c="drw",
            src="TOP+REAR",
            tol=0.1,
        ),
        material="gold-plated metal shell, plastic insert, black plastic collar",
        colour=insert,
        finish="polished shell",
        detail=[
            f"Ring-shaped {seen} insert with a shallow funnel and a dark red-brown hole, black collar with a rounded edge at the wall.",
            "Gold plated on the real unit; the maker's renders show bright chrome.",
        ],
        mount="blocks of two or four on a circuit board behind the wall, one screw between them",
        refs=[
            ("REAR", "all 22 sockets from the front"),
            ("TOP", "from the side: how far they stand out"),
            ("TH_REAR", "real sockets, gold plated"),
            ("TH_BACK", "real sockets at an angle"),
            ("AB1", "at an angle"),
        ],
        build=["Turn the black collar, the gold shell and the insert; leave the hole 3.0 open."],
        standard="rca_jack_pcb_stacked_pair_rcj22",
    )


for col, hue, seen in (("white", "#eceae6", "white"), ("red", "#e23b34", "red")):
    rca(
        f"rca_{col}",
        f"RCA socket, {seen} (channel inputs)",
        hue,
        col,
        7.5,
        "channel sockets end at y -6.0, the wall stands at 1.5 (TH_BOTTOM: y -6.1)",
        seen,
    )
    rca(
        f"rca_{col}_out",
        f"RCA socket, {seen} (BOOTH, REC, MASTER)",
        hue,
        col,
        7.1,
        "BOOTH, REC and MASTER end at y -5.6, the wall stands at 1.5",
        seen,
    )
P.part(
    "xlr_out",
    "Balanced output, XLR male",
    "socket",
    dict(
        dia=R["F2009"].w,
        protrude=photo(1.0, "TH_BACK", "raised ring out of the wall; TH_BOTTOM gives 0.9 to 1.2, the drawing 1.7", 0.4),
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        rim_out_dia=photo(23.0, "TH_BACK", "outer edge of the flat top of the ring", 0.4),
        rim_in_dia=photo(21.0, "TH_BACK", "inner edge of the ring", 0.5),
        cup_dia=R["F2011"].w,
        cup_mouth_deep=photo(3.5, "TH_BACK", "the inner edge of 17.2 mm lies this far behind the wall", 0.5),
        cup_deep=est(15.5, "usual depth of a chassis plug; the floor is dark", 2),
        key_gap=photo(5.2, "TH_REAR", "the ring is broken at the viewer's left", 0.2),
        pin_dia=r(2.3, "three pins"),
        pin_from_centre=r(4.0, "three pins"),
        pin_end_deep=photo(4.3, "TH_BACK", "ends of the pins behind the wall", 0.5),
        pin_boss_dia=r(5.0, "round the foot of a pin", 0.3),
    ),
    profile=S_(
        dict(
            rz=[
                [8.6, -16.0],
                [12.1, -16.0],
                [12.1, 0.6],
                [11.5, 1.0],
                [10.6, 1.0],
                [10.45, 0.8],
                [10.2, -3.4],
                [8.75, -3.5],
                [8.6, -3.65],
                [8.6, -16.0],
            ]
        ),
        dict(box=[2.6, 5.2, 3.0], at=[-11.05, 0, -0.9], cut=True),
        dict(cyl=[17.4, 0.5], at=[0, 0, -16.0], colour="#0b0b0c"),
        [
            dict(rz=[[0.0, -15.6], [2.5, -15.6], [2.5, -14.6], [0.0, -14.6]], at=[u, v, 0], colour="#0e0e10")
            for u, v in ((4, 0), (0, 4), (0, -4))
        ],
        [
            dict(
                rz=[[0.0, -15.6], [1.15, -15.6], [1.15, -5.2], [0.95, -4.6], [0.5, -4.35], [0.0, -4.3]],
                at=[u, v, 0],
                colour="#cbb096",
                metal=True,
            )
            for u, v in ((4, 0), (0, 4), (0, -4))
        ],
        base="outer face of the rear wall",
        c="photo",
        src="TH_BACK+TH_REAR+REAR",
        tol=0.4,
    ),
    material="black plastic, three pale gold pins",
    colour="#141416",
    finish="satin",
    detail=[
        "Black round body with a low raised ring; the ring is broken by a slot 5.2 wide at the viewer's left. Behind the ring the wall goes down 3.5 to the mouth of the cup, 17.2 mm.",
        "Pins with round ends: one at the viewer's right, two at the top and the bottom (2 HOT, 3 COLD, 1 GND). Raised figures 1 and 3 beside them on the floor.",
    ],
    mount="two black screws at opposite corners",
    refs=[
        ("REAR", "both sockets from the front"),
        ("TOP", "how far they stand out"),
        ("TH_REAR", "real sockets from the front"),
        ("TH_BACK", "real socket at an angle"),
        ("BA", "from above"),
    ],
    build=["Turn the body with its two steps, cut the slot at the viewer's left.", "Set three pins on their feet."],
    unknown=["depth of the floor"],
    standard="xlr_male_pcb_neutrik_b",
)


def gear(teeth, outer, inner):
    out = []
    for i in range(teeth):
        a = 2 * math.pi * i / teeth
        s = 2 * math.pi / teeth
        out += [
            [rnd(q * math.cos(a + k * s)), rnd(q * math.sin(a + k * s))]
            for q, k in ((outer, 0.0), (outer, 0.35), (inner, 0.55), (inner, 0.8))
        ]
    return out


P.part(
    "gnd_post",
    "Ground post with knurled nut",
    "terminal",
    dict(
        dia=photo(8.1, "TH_BACK", "washer; 7.9 from the front (TH_REAR), the drawing has 7.39", 0.3),
        protrude=t(10.94, "end at y -9.44, the wall stands at 1.5; it can be screwed in: about 1 mm less in TH_BACK", 0.3),
    ),
    look=dict(type="terminal", style="ground"),
    dims=dict(
        washer_h=photo(1.2, "TH_BACK", "washer", 0.3),
        knurl_dia=t(7.0, "knurled part; 6.9 on the real unit"),
        knurl_teeth=t(26, "lines on the knurled part", 2),
        slot_w=photo(1.8, "TH_REAR", "slot for a screwdriver right across the end", 0.2),
        slot_deep=photo(1.6, "TH_BACK", "slot seen at an angle", 0.4),
    ),
    profile=S_(
        dict(xy=gear(26, 3.5, 3.22), h=9.94, at=[0, 0, 1.0], colour=NICKEL, metal=True),
        dict(rz=[[0.0, 0.0], [3.3, 0.0], [3.3, 10.6], [3.1, 10.94], [0.0, 10.94]], colour=NICKEL, metal=True),
        dict(rz=[[3.12, 10.94], [3.5, 10.6], [3.8, 10.6], [3.8, 11.2], [3.12, 11.2], [3.12, 10.94]], cut=True),
        dict(box=[1.8, 9.0, 3.0], at=[0, 0, 9.34], turn=30, cut=True),
        dict(rz=[[0.0, 0.0], [4.05, 0.0], [4.05, 1.1], [3.95, 1.2], [0.0, 1.2]], colour=NICKEL, metal=True),
        base="outer face of the rear wall",
        c="drw",
        src="TOP+TH_BACK",
        tol=0.3,
    ),
    material="nickel-plated metal",
    colour=NICKEL,
    finish="bright",
    detail=[
        "Round nut, knurled over its whole length, with a flat end and a wide slot across it, on a flat washer.",
        "The drawing shows the last 2.4 mm smooth; the photos show the knurl running to the end.",
    ],
    motion=dict(kind="rotate", axis="y", range_deg=None),
    mount="screwed into the rear wall",
    refs=[
        ("TOP", "side outline"),
        ("REAR", "from the front"),
        ("TH_REAR", "real post with its slot"),
        ("TH_BACK", "real post at an angle"),
        ("TH_BOTTOM", "from below"),
    ],
    build=["Turn the post, add 26 teeth from the washer to the end, cut the slot."],
    standard="ground_terminal_knurled_din464_m4",
)
P.part(
    "power_button",
    "POWER push key",
    "button",
    dict(dia=r(10.03, "key"), protrude=t(5.5, "front at y -4.0, the wall stands at 1.5; the same in TH_BOTTOM (off)", 0.25)),
    look=dict(type="button", style="unlit", cap_color="#1b1b1e"),
    dims=dict(
        hole_dia=r(11.35, "hole in the wall"),
        front_dia=photo(9.7, "TH_REAR", "flat front inside a thin bright edge; the drawing has 9.03", 0.1),
        edge_round=photo(0.3, "TH_REAR", "front edge; the drawing has 0.5", 0.1),
        protrude_when_on=photo(2.2, "TH_BACK", "the key stays in when the mixer is on", 0.5),
    ),
    profile=S_(
        dict(rz=[[0.0, -3.0], [5.015, -3.0], [5.015, 5.1], [4.9, 5.4], [4.65, 5.5], [0.0, 5.5]]),
        dict(cyl=[13.0, 0.4], at=[0, 0, -3.4], colour=DARK),
        base="outer face of the rear wall",
        c="drw",
        src="TOP+REAR",
        tol=0.05,
    ),
    material="black plastic",
    colour="#1b1b1e",
    finish="satin",
    detail=[
        "Round flat key that stays in when it is on. A gap of 0.7 mm shows round it. Drawn in the place off, as in the manual."
    ],
    motion=dict(
        kind="press",
        axis="y",
        travel_mm=photo(3.3, "TH_BACK", "5.5 out of the wall when off (TH_BOTTOM), 2.2 when on (TH_BACK)", 0.6),
    ),
    mount="latching switch behind the wall",
    refs=[("REAR", "from the front"), ("TOP", "from the side"), ("TH_REAR", "real key"), ("BA", "from above")],
    build=["Turn the key with a 0.5 mm round front edge, dark hole round it."],
)
P.part(
    "dc_inlet",
    "DC inlet 12 V",
    "socket",
    dict(
        w=photo(9.1, "TH_REAR", "block in its opening; the drawing has 9.3", 0.1),
        hgt=photo(11.1, "TH_REAR", "block in its opening; the drawing has 11.3", 0.1),
        protrude=photo(0.1, "TH_REAR", "about level with the wall", 0.3),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        opening_wall_w=photo(9.7, "TH_REAR", "opening in the wall, corners 0.6", 0.1),
        opening_wall_h=photo(11.9, "TH_REAR", "opening in the wall", 0.1),
        hole_dia=photo(6.3, "TH_REAR", "hole for the plug; the drawing has 6.0", 0.1),
        pin_dia=r(2.0, "middle pin; the same in TH_REAR"),
        hole_above_middle=photo(0.9, "TH_REAR", "the hole stands above the middle of the block; the drawing has 1.0", 0.1),
        deep=est(8.5, "usual for a 5.5 mm plug", 1.5),
    ),
    profile=S_(
        dict(box=[9.1, 11.1, 9.0], at=[0, 0, -8.9], bevel=0.25),
        dict(cyl=[6.3, 9.5], at=[0, -0.9, -8.5], cut=True),
        dict(box=[0.3, 2.8, 6.5], at=[2.75, -1.5, -8.3], turn=-12, colour=NICKEL, metal=True),
        dict(
            rz=[[0.0, -8.5], [1.0, -8.5], [1.0, -1.5], [0.75, -1.0], [0.35, -0.85], [0.0, -0.8]],
            at=[0, -0.9, 0],
            colour=NICKEL,
            metal=True,
        ),
        base="outer face of the rear wall",
        c="drw",
        src="REAR",
        tol=0.1,
    ),
    material="black plastic, nickel-plated pin",
    colour="#101012",
    finish="satin",
    detail=[
        "Flat black block level with the wall in an opening with a gap of 0.3; round hole for a 5.5 mm plug with a bright pin with a round end, a bright contact spring at the viewer's right."
    ],
    mount="on a circuit board behind the wall",
    refs=[("REAR", "from the front"), ("TH_REAR", "real inlet"), ("BA", "from above")],
    build=["Block 9.3 x 11.3, cut the hole 6.0, set the pin."],
    standard="dc_jack_pcb_5_5x2_1",
)
P.part(
    "cable_clip",
    "Clip that holds the supply cable",
    "other",
    dict(
        w=r(13.25, "from the middle of the screw to the end of the loop", 0.3),
        hgt=r(6.5, "z 50.0 to 56.5; 6.8 at the loop of the real unit"),
        protrude=t(5.6, "loop ends at y -4.1, the wall stands at 1.5", 0.25),
    ),
    look=dict(type="label", style="nylon clip"),
    dims=dict(
        strap=t(1.0, "loop outside at y -4.1, inside at y -3.1", 0.1),
        round_end=photo(4.0, "TH_BACK", "the strap ends round under the washer screw", 0.4),
    ),
    profile=S_(
        dict(
            pts=[
                [4.0, 0.0],
                [4.0, 2.5],
                [-3.2, 2.5],
                [-4.4, 3.1],
                [-5.1, 4.1],
                [-6.0, 5.1],
                [-7.2, 5.6],
                [-8.2, 5.3],
                [-9.0, 4.4],
                [-9.25, 3.0],
                [-8.9, 1.5],
                [-8.0, 0.4],
                [-6.8, 0.0],
                [-4.4, 0.0],
                [-4.4, 1.0],
                [-6.8, 1.0],
                [-7.7, 1.5],
                [-8.2, 2.8],
                [-8.0, 4.0],
                [-7.2, 4.6],
                [-6.4, 4.3],
                [-5.6, 3.3],
                [-4.9, 2.1],
                [-3.6, 1.4],
                [-3.6, 0.0],
            ],
            d=6.5,
            alpha=0.85,
            within=dict(
                xy=[
                    [-9.3, -3.25],
                    [0.0, -3.25],
                    *[
                        [rnd(3.95 * math.sin(math.radians(a))), rnd(-3.95 * math.cos(math.radians(a)))]
                        for a in range(40, 141, 20)
                    ],
                    [0.0, 3.25],
                    [-9.3, 3.25],
                ],
                h=6.0,
            ),
        ),
        base="outer face of the rear wall",
        c="est",
        src="REAR",
        tol=0.6,
    ),
    material="milky white nylon",
    colour="#d8dcdc",
    finish="translucent",
    detail=["A bent nylon strap 6.5 wide: both ends lie under the washer screw, the loop at the viewer's left takes the cable."],
    mount="under the washer screw, x 280, z 53.3",
    refs=[
        ("REAR", "from the front"),
        ("TOP", "loop from the side"),
        ("TH_REAR", "real clip from the front"),
        ("TH_BACK", "real clip at an angle"),
        ("BA", "from above"),
    ],
    build=["Bend a strap 6.5 x 1.0 to a loop, both ends under the screw."],
    unknown=["exact curve of the loop"],
)
P.part(
    "power_supply",
    "Power supply 12 V 2 A (loose)",
    "other",
    dict(
        w=est(46, "no scale: judged beside the mixer in the photo", 10),
        d=est(76, "no scale: judged beside the mixer in the photo", 12),
        h=est(32, "no scale: judged beside the mixer in the photo", 8),
    ),
    look=dict(type="label"),
    profile=S_(dict(box=[46, 76, 32], r=5, bevel=2), base="desk", c="est", src="TH_OFF", tol=12),
    material="black plastic, exchangeable mains plug",
    colour="#141416",
    finish="satin",
    detail=[
        "Wall plug supply with a plug each for Europe, the United Kingdom and the USA (manual p.6). Comes in the box, not part of the mixer."
    ],
    refs=[("TH_OFF", "beside the mixer"), ("SPEC", "values of the supply")],
    build=["Only needed for a picture of the whole set."],
    unknown=["exact size"],
)

# ---- 5. where everything stands -------------------------------------------------------------------------------------------------
ph = lambda v, src, how, tol=0.6: photo(v, src, how, tol)
P.place("case", "case", t(160.0, "middle of the plate"), t(185.0, "middle of the plate", 0.5), r(6.3, "F1751, lower edge"))
P.place(
    "rear_panel",
    "case.rear_wall",
    t(160.0, "middle of the plate"),
    photo(CY0 + sh, "BA", "outer face at y 1.5: the printed bars seen with the solved camera; 1.2 in TH_BACK", 0.25),
    r(RCZ, "middle of z 7.5 to 85.8", 0.3),
    face="rear",
    parent="case",
)
P.place("top_cover", "cover", t(160.0, "F3735"), t(185.0, "F3735"), r(86.3, "F1809"), parent="case")
P.place(
    "inner_board",
    "case.inner_board",
    est(160, "hidden", 10),
    est(185, "hidden", 10),
    est(76.0, "hidden, about 9 mm under the plate", 5),
    parent="case",
)
for n, (x, y) in enumerate(UNDER["feet"], 1):
    how = "underside laid flat; the foot stands 6.3 nearer to the camera, so its place is brought back by 0.5 %"
    P.place("foot", f"case.foot_{n}", r(x, "F1747 or F1749"), ph(y, "TH_BOTTOM", how, 0.4), 0.0, parent="case")
    P.place(
        "screw_foot",
        f"case.foot_screw_{n}",
        r(x, "F1747 or F1749"),
        ph(y, "TH_BOTTOM", how, 0.4),
        est(3.6, "floor of the recess in the foot", 1),
        face="bottom",
        parent=f"case.foot_{n}",
    )
for n, (x, y) in enumerate(UNDER["screws"], 1):
    P.place(
        "screw_under",
        f"case.bottom_screw_{n}",
        ph(x, "TH_BOTTOM", "underside laid flat", 0.3),
        ph(y, "TH_BOTTOM", "underside laid flat", 0.3),
        est(6.3 + UNDER["dish"]["deep"], "floor of the dish", 1),
        face="bottom",
        parent="case",
    )
a = UNDER["label"]
P.place(
    "rating_label",
    "case.rating_label",
    ph(a["at"][0], "TH_BOTTOM", "underside laid flat", 0.3),
    ph(a["at"][1], "TH_BOTTOM", "underside laid flat", 0.3),
    r(6.3, "bottom of the case"),
    face="bottom",
    rot=a["turn"],
    parent="case",
    note="stuck on by hand: turned by 0.9 degrees, its rear edge runs from y 4.9 at x 240 to y 5.8 at x 180",
)
for n, k in enumerate(("F3865", "F3856", "F3850", "F3835", "F3853", "F3859", "F3847", "F3844", "F3841", "F3862", "F3838"), 1):
    P.place("screw_top", f"cover.screw_{n}", T[k].x, T[k].y, r(86.3, "lower face of the plate"), face="top", parent="cover")
floor_ = "floor of the pressed dish, 0.7 behind the wall"
for n, x in enumerate((58.0, 160.0, 262.0), 1):
    P.place(
        "screw_case",
        f"case.rear_screw_{n}",
        r(x, "F1817, F1821, F1825: three dishes at z 76.3"),
        photo(CY0 + REC_DEEP, "TH_REAR", floor_, 0.4),
        r(76.3, "three dishes"),
        face="rear",
        parent="case.rear_wall",
    )
for n, (x, z) in enumerate(FRONT["screws"], 1):
    P.place(
        "screw_case",
        f"case.front_screw_{n}",
        ph(x, "TH_FRONT", "front wall laid flat, the same in TH_LEFT, TH_RIGHT and AB2", 0.3),
        photo(CY1 - REC_DEEP, "TH_FRONT", floor_, 0.4),
        ph(z, "TH_FRONT", "front wall laid flat", 0.4),
        face="front",
        parent="case",
    )
for side, src in (("left", "TH_LEFT"), ("right", "TH_RIGHT")):
    s, x = (1, CX0) if side == "left" else (-1, CX1)
    for n, (y, z) in enumerate(ENDS["screws"], 1):
        P.place(
            "screw_case",
            f"case.{side}_screw_{n}",
            photo(rnd(x + s * REC_DEEP), src, floor_, 0.3),
            ph(y, src, "end wall laid flat; both ends agree", 0.5),
            ph(z, src, "end wall laid flat; the same height as at the rear", 0.4),
            face=side,
            parent="case",
        )
    y, z = ENDS["dome"]
    P.place(
        "screw_end",
        f"case.{side}_screw_4",
        r(x, "outer face of the end wall"),
        ph(y, src, "end wall laid flat", 0.4),
        r(z, "F1815 and F1816"),
        face=side,
        parent="case",
        note="near the rear edge",
    )
    y, z = ENDS["front_dome"]
    P.place(
        "screw_end",
        f"case.{side}_screw_5",
        ph(rnd(x + s * 0.85), src, "face of the front strip", 0.2),
        ph(y, src, "end wall laid flat", 0.5),
        r(z, "F1815 and F1816: the front one hides behind the rear one"),
        face=side,
        parent="case",
        note="on the strip in front of the gap",
    )
for n, x in enumerate((260.0, 309.5), 1):
    P.place(
        "screw_wall",
        f"case.rear_wall_screw_{n}",
        r(x, "F1837 and its twin"),
        photo(CY0 + 1.2, "TH_BACK", "flush: its face lies level with the wall", 0.3),
        r(17.0, "F1837"),
        face="rear",
        parent="case.rear_wall",
    )
SOCKET_SCREWS = [
    (19.5, 25.9),
    (49.5, 25.9),
    (91.5, 25.9),
    (121.5, 25.9),
    (153.5, 25.9),
    (167.5, 25.9),
    (188.75, 32.3),
    (213.75, 13.3),
    (222.75, 32.3),
    (247.75, 13.3),
]
for n, (x, z) in enumerate(SOCKET_SCREWS, 1):
    P.place(
        "screw_socket",
        f"case.socket_screw_{n}",
        r(x, "circles of 6.28 mm"),
        photo(CY0, "BA", "outer face of the rear wall", 0.25),
        r(z, "circles of 6.28 mm"),
        face="rear",
        parent="case.rear_wall",
    )
P.place(
    "cable_clip",
    "case.cable_clip",
    r(280.0, "F1990"),
    photo(CY0, "BA", "outer face of the rear wall", 0.25),
    r(53.25, "z 50.0 to 56.5"),
    face="rear",
    parent="case.rear_wall",
)
P.place(
    "screw_clip",
    "case.cable_clip_screw",
    r(280.0, "F1990"),
    photo(CY0, "BA", "outer face of the rear wall", 0.25),
    r(53.3, "F1990"),
    face="rear",
    parent="case.cable_clip",
)
P.place(
    "power_supply",
    "box.power_supply",
    est(420, "loose, beside the mixer", 50),
    est(60, "loose, beside the mixer", 50),
    0.0,
    shown=False,
)

CX = [83.5, 134.5, 185.5, 236.5]
IDS = dict(  # drawing ids per channel 1 to 4
    lever=("F3868", "F3880", "F3876", "F3872"),
    gain=("F6657", "F6429", "F6201", "F5973"),
    high=("F6714", "F6486", "F6258", "F6030"),
    mid=("F6771", "F6543", "F6315", "F6087"),
    low=("F6828", "F6600", "F6372", "F6144"),
    filter=("F6885", "F7059", "F7001", "F6943"),
    cue=("F3790", "F3798", "F3796", "F3794"),
    fader=("F3884", "F4188", "F4796", "F4492"),
    assign=("F3820", "F3816", "F3804", "F3808"),
    meter=("F3736", "F3745", "F3781", "F3772"),
)


def lever(id, k, section, name, words, ref):
    x, y = T[k].x, T[k].y
    P.place("lever_well", f"{id}_well", x, y, est(82.3, "black floor 6 mm below the panel", 3), parent="cover")
    P.place(
        "input_lever",
        f"{id}_lever",
        x,
        y,
        r(88.3 - 9.82, "pivot: where the middle line of the leaning lever meets the middle of the slot", 0.3),
        axis=(0.5, 0, 0.866),
        parent="cover",
        note="leans to the right as in the drawing and in the maker's straight picture",
    )
    P.control_of(
        [f"{id}_well", f"{id}_lever"],
        id,
        (x, y),
        section,
        name,
        "switch",
        src="TOP",
        tol=0.05,
        w=20.2,
        d=7.0,
        h=5.16,
        style="toggle",
        position=1,
        positions=words,
        label=words[0],
        sublabel=words[-1],
        manual_ref=ref,
    )


def slide(id, k, section, name, words, ref, position, dx=2.0, **kw):
    x, y = T[k].x, T[k].y
    P.place("slide_well", f"{id}_well", x, y, est(84.3, "black floor 3 mm below the panel", 1), parent="cover")
    P.place(
        "slide_knob",
        f"{id}_knob",
        x + dx,
        y,
        r(88.3, "top face"),
        parent="cover",
        note="stands at the right as in the drawing and in the maker's straight picture",
    )
    P.control_of(
        [f"{id}_well", f"{id}_knob"],
        id,
        (x, y),
        section,
        name,
        "switch",
        src="TOP",
        tol=0.05,
        w=11.3,
        d=7.0,
        h=SL_H,
        style="slide",
        position=position,
        positions=words,
        knob_x=round(float(x) + dx, 2),
        manual_ref=ref,
        **kw,
    )


for i, cx in enumerate(CX):
    n, s = i + 1, f"channel {i + 1}"
    names = ["CD", "BLUETOOTH INPUT", "LINE"] if n == 4 else ["CD", "LINE" if n == 1 else "PHONO"]
    lever(f"mixer.source_{n}", IDS["lever"][i], s, f"Channel {n} input select", names, "1")
    P.put("knob_grey", f"mixer.gain_{n}", T[IDS["gain"][i]], s, f"Channel {n} gain", label="GAIN", manual_ref="2")
    P.put(
        "knob_white",
        f"mixer.eq_high_{n}",
        T[IDS["high"][i]],
        s,
        f"Channel {n} EQ high",
        label="HIGH",
        group_label="EQ",
        manual_ref="3",
    )
    P.put(
        "knob_white",
        f"mixer.eq_mid_{n}",
        T[IDS["mid"][i]],
        s,
        f"Channel {n} EQ mid",
        label="MID",
        group_label="EQ",
        manual_ref="3",
    )
    P.put(
        "knob_white",
        f"mixer.eq_low_{n}",
        T[IDS["low"][i]],
        s,
        f"Channel {n} EQ low",
        label="LOW",
        group_label="EQ",
        manual_ref="3",
    )
    P.put(
        "knob_filter",
        f"mixer.filter_{n}",
        T[IDS["filter"][i]],
        s,
        f"Channel {n} sound filter",
        label="SOUND FILTER",
        manual_ref="5",
    )
    P.put("key_cue", f"mixer.cue_{n}", T[IDS["cue"][i]], s, f"Channel {n} cue", sublabel=str(n), manual_ref="6")
    P.put(
        "fader_cap",
        f"mixer.channel_fader_{n}",
        T[IDS["fader"][i]],
        s,
        f"Channel {n} fader",
        slot=dict(x=cx, y0=236.5, y1=304.5, w=3.0),
        scale=dict(x0=cx - 14.08, x1=cx + 14.08, y0=241.5, y1=299.5, ticks=11, major_every=5, line_mm=0.36, major_line_mm=0.79),
        manual_ref="7",
        note="stands on 5, as in the drawing and in the maker's straight picture",
    )
    slide(
        f"mixer.xf_assign_{n}",
        IDS["assign"][i],
        s,
        f"Channel {n} crossfader assign",
        ["A", "THRU", "B"],
        "8",
        2,
        group_label="XFADER ASSIGN",
    )
    P.put(
        "meter_lens",
        f"mixer.level_meter_{n}",
        T[IDS["meter"][i]],
        s,
        f"Channel {n} level",
        leds=dict(count=6, pitch=7.0, y0=52.5, w=1.7, d=4.7, columns=[cx - 22.0], colors=METER, lit=6, shape="rect"),
        manual_ref="4",
    )
s = "mic"
P.put("mic_combo", "mic.input", T["F5406"], s, "Mic input", manual_ref="22")
P.put("led_peak", "mic.peak", T["F3828"], s, "Mic peak lamp", sublabel="PEAK", manual_ref="12")
P.put("knob_grey", "mic.gain", T["F5802"], s, "Mic gain", label="GAIN", manual_ref="11")
P.put("knob_white", "mic.eq_high", T["F5859"], s, "Mic EQ high", label="HIGH", group_label="MIC EQ", manual_ref="13")
P.put("knob_white", "mic.eq_low", T["F5916"], s, "Mic EQ low", label="LOW", group_label="MIC EQ", manual_ref="13")
slide("mic.on_off", "F3800", s, "Mic off, on, talkover", ["OFF", "ON", "TLKOVR"], "14", 2)
s = "cue"
slide("mixer.split", "F3824", s, "Cue split", ["ON", "OFF"], "15", 1, label="SPLIT")
P.put("knob_white", "mixer.cue_mix", T["F5631"], s, "Cue mix", label="CUE MIX", manual_ref="16")
P.put("knob_grey", "mixer.cue_level", T["F5574"], s, "Cue volume", label="CUE VOL", manual_ref="17")
P.put("phones_jack", "phones.jack", T["F3829"], s, "Headphones 6.35 mm", manual_ref="23")
s = "master"
P.put("knob_master", "mixer.master", T["F7117"], s, "Master volume", manual_ref="18")
for side, k in (("l", "F3763"), ("r", "F3754")):
    P.put(
        "meter_lens",
        f"mixer.master_meter_{side}",
        T[k],
        s,
        f"Master level, {'left' if side == 'l' else 'right'}",
        leds=dict(count=6, pitch=7.0, y0=81.25, w=1.7, d=4.7, columns=[plain(T[k].x)], colors=METER, lit=6, shape="rect"),
        group_label="LEVELS",
        manual_ref="19",
    )
P.put("knob_white", "mixer.balance", T["F5745"], s, "Master balance", label="MST BAL", manual_ref="20")
P.put("knob_grey", "mixer.booth", T["F5688"], s, "Booth volume", label="BOOTH", manual_ref="21")
P.put("key_cue", "mixer.cue_master", T["F3792"], s, "Master cue", sublabel="M", manual_ref="6")
P.place("bt_ring", "bluetooth.ring", T["F3832"].x, T["F3832"].y, r(88.3, "top face"), parent="cover")
P.put("key_bluetooth", "bluetooth.pairing", T["F3833"], s, "Bluetooth pairing", sublabel="BLUETOOTH PAIRING", manual_ref="32")
slide("mixer.xf_curve", "F3812", s, "Crossfader curve", ["sharp", "smooth"], "10", 1, label="XF CURVE")
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    T["F5100"],
    "crossfader",
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=347.0, x0=131.5, x1=188.5, w=3.0),
    label="A",
    sublabel="B",
    manual_ref="9",
    note="stands in the middle",
)
Y0 = dict(face="rear", face_y=CY0)
for i, x in enumerate(RCA_X):
    ch, src = [
        (1, "CD"),
        (1, "LINE"),
        (2, "CD"),
        (2, "PHONO"),
        (3, "CD"),
        (3, "PHONO"),
        (4, "CD"),
        (4, "LINE"),
        (0, "BOOTH"),
        (0, "REC"),
        (0, "MASTER"),
    ][i]
    for z, side, col in ((32.9, "l", "white"), (18.9, "r", "red")):
        if ch:
            P.put(
                f"rca_{col}",
                f"io.ch{ch}_{src.lower()}_{side}",
                (r(x, "circles of 8.3 mm"), r(z, "circles of 8.3 mm")),
                f"channel {ch} in",
                f"Channel {ch} {src} input, {'left' if side == 'l' else 'right'}",
                label=src if side == "l" else None,
                side_label=side.upper(),
                group_label=f"CHANNEL {ch}",
                manual_ref="29",
                **Y0,
            )
        else:
            ref = {"BOOTH": "27", "REC": "28", "MASTER": "25"}[src]
            P.put(
                f"rca_{col}_out",
                f"io.{src.lower()}_{side}",
                (r(x, "circles of 8.3 mm"), r(z, "circles of 8.3 mm")),
                "outputs",
                f"{src.capitalize()} out, {'left' if side == 'l' else 'right'}",
                side_label=side.upper(),
                group_label=src,
                manual_ref=ref,
                **Y0,
            )
for side, x in (("l", 201.25), ("r", 235.25)):
    P.put(
        "xlr_out",
        f"io.master_xlr_{side}",
        (r(x, "F2009 and its twin"), r(22.8, "F2009")),
        "outputs",
        f"Master out balanced, {'left' if side == 'l' else 'right'}",
        label=side.upper(),
        group_label="MASTER OUT (BALANCED)",
        manual_ref="26",
        **Y0,
    )
P.put(
    "gnd_post",
    "io.ground",
    (r(70.5, "washer"), r(17.0, "washer")),
    "ground",
    "Ground post",
    group_label="GND",
    manual_ref="30",
    **Y0,
)
P.put(
    "power_button",
    "io.power",
    (r(275.0, "circle of 10.03 mm"), r(17.9, "circle of 10.03 mm")),
    "power",
    "Power on and off",
    group_label="POWER",
    manual_ref="31",
    **Y0,
)
P.put(
    "dc_inlet",
    "io.dc_in",
    (r(299.0, "rectangle 9.3 x 11.3"), r(17.9, "rectangle 9.3 x 11.3")),
    "power",
    "DC inlet 12 V",
    group_label="DC IN",
    manual_ref="24",
    **Y0,
)

# ---- 6. printing on the top -----------------------------------------------------------------------------------------------------
INK, PAPER = "#ececec", "#131314"


def word(text, x0, y0, x1, y1, m=0.12, **kw):
    """a printed word: its place and height are read from the letters in the drawing"""
    kw.setdefault("color", INK)
    P.text(text, T.box(x0 - m, y0 - m, x1 + m, y1 + m), **kw)


def line(points, wide, **kw):
    xs, ys = [q[0] for q in points], [q[1] for q in points]
    P.print(
        "printed_line",
        [min(xs), min(ys), max(xs), max(ys)],
        "TOP",
        points=[[rnd(a), rnd(b)] for a, b in points],
        line_mm=wide,
        color=INK,
        **kw,
    )


def bar(x0, x1, y0, y1):
    P.print("printed_fill", [x0, y0, x1, y1], "TOP", color=INK, corner_r=0.05)


def dots_(points, dia, **kw):
    xs, ys = [q[0] for q in points], [q[1] for q in points]
    P.print(
        "printed_dots",
        [min(xs), min(ys), max(xs), max(ys)],
        "TOP",
        points=[[rnd(a), rnd(b)] for a, b in points],
        dot_mm=dia,
        color=INK,
        **kw,
    )


def triangle(cx, y):
    sign("small triangle over the knob", cx - 0.75, y - 0.12, cx + 0.75, y + 1.2)


def sign(what, x0, y0, x1, y1, src=None, color=INK, face="top", skip=()):
    """a small printed sign: every filled shape of the drawing in that region, with its exact outline (fill=True: it is a filled shape)"""
    D_ = src or T
    seen = set()
    for f in sorted(D_.inside(x0, y0, x1, y1, skip=skip), key=lambda f: (f["x0"], f["y0"])):
        key = tuple(round(f[k], 1) for k in ("x0", "y0", "x1", "y1"))
        if not f.get("fill") or key in seen:
            continue
        seen.add(key)
        pts = [[rnd(a), rnd(b)] for a, b in simplify(f.get("pts") or rect(f["x0"], f["y0"], f["x1"], f["y1"]), 0.02)]
        pts = pts if pts[0] == pts[-1] else pts + [pts[0]]
        area = lambda q: abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1]))) / 2
        path, mx, my = list(pts), sum(q[0] for q in pts) / len(pts), sum(q[1] for q in pts) / len(pts)
        if area(pts) > 0.8 * area(hull(pts)):  # plain shapes: rings inside the outline close it in the picture
            for k in (0.75, 0.5, 0.25):
                path += [[rnd(mx + k * (a - mx)), rnd(my + k * (b - my))] for a, b in pts]
        P.print(
            "printed_line",
            [f["x0"], f["y0"], f["x1"], f["y1"]],
            D_.src,
            face=face,
            name=what,
            points=path,
            outline=pts,
            fill=True,
            line_mm=0.14,
            color=color,
        )
    if not seen:
        raise SystemExit(f"no sign inside {x0},{y0},{x1},{y1}: {what}")


def hull(pts):
    P_ = sorted(set(map(tuple, pts)))
    out = []
    for row in (P_, P_[::-1]):
        half_ = []
        for q in row:
            while (
                len(half_) > 1
                and (half_[-1][0] - half_[-2][0]) * (q[1] - half_[-2][1]) - (half_[-1][1] - half_[-2][1]) * (q[0] - half_[-2][0])
                <= 0
            ):
                half_.pop()
            half_.append(q)
        out += half_[:-1]
    return [list(q) for q in out]


# title bars
for x0, x1, a, b, text in (
    (8.12, 56.88, 25.0, 44.2, "MIC SECTION"),
    (59.12, 107.88, 75.0, 91.6, "CHANNEL 1"),
    (110.12, 158.88, 126.0, 143.1, "CHANNEL 2"),
    (161.12, 209.88, 177.0, 194.1, "CHANNEL 3"),
    (212.12, 260.88, 228.0, 245.2, "CHANNEL 4"),
    (263.12, 311.88, 274.5, 300.6, "MASTER SECTION"),
):
    bar(x0, x1, 29.68, 33.48)
    word(text, a, 30.05, b, 33.0, color=PAPER, font="heavy condensed sans")
sign("small mic sign in the bar", 21.6, 30.1, 24.75, 33.2, color=PAPER)
bar(8.12, 56.88, 201.75, 205.55), word("CUE SECTION", 22.94, 202.21, 42.09, 205.09, color=PAPER, font="heavy condensed sans")
for i, (name, a) in enumerate((("ONE", 87.0), ("TWO", 138.0), ("THREE", 187.3), ("FOUR", 238.9))):
    x0 = 59.12 + 51 * i
    bar(x0, x0 + 48.76, 201.75, 205.55)
    L = sorted(T.inside(x0 + 0.2, 201.9, x0 + 48.5, 205.4), key=lambda f: f["x0"])
    gap = max(range(1, len(L)), key=lambda q: L[q]["x0"] - max(f["x1"] for f in L[:q]))
    word(
        "CHANNEL",
        L[0]["x0"],
        202.3,
        max(f["x1"] for f in L[:gap]),
        205.0,
        color=PAPER,
        font="light condensed sans",
        label_part="1 of 2",
    )
    word(
        name,
        L[gap]["x0"],
        202.3,
        max(f["x1"] for f in L[gap:]),
        205.0,
        color=PAPER,
        font="heavy condensed sans",
        label_part="2 of 2",
    )

# maker's marks: left blank
P.brand([8.0, 16.6, 57.0, 23.4], "TOP", "maker's logo with its name, white")
word("RMX-44BT", 263.1, 15.5, 311.9, 23.8, font="heavy extended sans", note="the unit's name in the maker's lettering, white")
P.brand([278.24, 341.4, 296.76, 352.6], "TOP", "innoFADER compatible sign (partner logo), white")

# words over and under the small knobs; dots on a circle of 9.75 mm
SMALL = [
    ("GAIN", 32.5, 85.5),
    ("HIGH", 32.5, 116.5),
    ("LOW", 32.5, 147.5),
    ("CUE MIX", 32.5, 250.0),
    ("CUE VOL", 32.5, 287.5),
    ("MST BAL", 287.5, 147.5),
    ("BOOTH", 287.5, 185.0),
]
SMALL += [(k, cx, y) for cx in CX for k, y in (("GAIN", 54.5), ("HIGH", 85.5), ("MID", 116.5), ("LOW", 147.5))]
for text, cx, cy in SMALL:
    word(text, cx - 5.5, cy - 13.2, cx + 5.5, cy - 10.6)
    plain_top = text in ("CUE VOL", "BOOTH")  # a dot instead of the triangle
    P.print(
        "printed_dots",
        [cx - 9.75, cy - 9.75, cx + 9.75, cy + 9.75],
        "TOP",
        centre=[cx, cy],
        r_mm=9.75,
        angles_deg=[a for a in range(-150, 151, 30) if a or plain_top],
        dot_mm=0.955,
        color=INK,
    )
    if not plain_top:
        triangle(cx, cy - 10.28)
    if text in ("GAIN", "CUE VOL", "BOOTH"):
        word("-\u221e", cx - 8.51, cy + 9.69, cx - 4.01, cy + 11.26), word("max", cx + 3.81, cy + 9.9, cx + 7.17, cy + 11.1)
    elif text == "CUE MIX":
        word("cue", 25.49, 259.87, 28.27, 261.06), word("mst", 36.31, 259.60, 39.25, 261.09)
    elif text == "MST BAL":
        word("L", 281.48, 157.01, 282.33, 158.52), word("R", 292.44, 157.01, 293.46, 158.52)
    else:
        word("min", cx - 7.08, cy + 9.54, cx - 4.23, cy + 11.06), word("max", cx + 3.81, cy + 9.9, cx + 7.17, cy + 11.1)
# MASTER: arc with an arrow head at both ends
P.print(
    "printed_arc",
    [275.92, 38.42, 299.08, 58.3],
    "TOP",
    centre=[287.5, 50.0],
    r_outer=11.58,
    arcs=[dict(a0=-135, a1=135, w0=0.32, w1=0.32)],
    color=INK,
)
for s in (-1, 1):
    q = [287.5 + s * 11.42 * math.sin(math.radians(135)), 50 - 11.42 * math.cos(math.radians(135))]
    line([q, [q[0] + s * 2.45, q[1] - 2.55], [q[0] + s * 1.75, q[1] - 1.85]], 0.3, note="arrow head at the end of the arc")
word("-\u221e", 276.29, 60.13, 280.79, 61.70), word("max", 294.21, 60.29, 297.57, 61.49)

# lines between the columns
for i in range(4):
    x = 58.0 + 51 * i
    line([[x, 29.68], [x, 40.73], [x + 3.5, 44.23], [x + 3.5, 47.6]], 0.353)
    line([[x + 3.5, 92.4], [x + 3.5, 95.78], [x, 99.28], [x, 326.79 if i == 0 else 236.5]], 0.353)
    line([[x, 44.06], [x, 95.94]], 0.176)
    y0 = 52.5
    for k, v in enumerate(("PEAK", "6", "0", "-6", "-12", "-24")):
        word(v, x + 6.4, y0 + 7 * k - 1.0, x + 11.5, y0 + 7 * k + 1.0, m=0)
line([[262.0, 29.68], [262.0, 326.79]], 0.353)
for k, v in enumerate(("PEAK", "6", "0", "-6", "-12", "-24")):
    word(v, 283.5, 80.2 + 7 * k, 291.5, 82.3 + 7 * k, m=0)
word("LEVELS", 283.21, 70.69, 291.79, 73.04)
word("PEAK", 16.41, 77.44, 20.59, 78.95)

# brackets of the equalisers
for i, cx in enumerate(CX):
    x = cx + 12.96
    line([[x, 85.5], [x + 3.13, 85.5], [x + 3.13, 113.33]], 0.35), line([[x + 3.13, 119.53], [x + 3.13, 147.5], [x, 147.5]], 0.35)
    P.print("printed_text", [cx + 14.66, 115.32, cx + 17.66, 117.91], "TOP", text="EQ", size_mm=2.35, text_size=3.28, color=INK)
line([[46.17, 116.5], [49.3, 116.5], [49.3, 126.48]], 0.35), line([[49.3, 137.52], [49.3, 147.5], [46.17, 147.5]], 0.35)
P.print(
    "printed_text",
    [47.93, 127.79, 50.52, 136.04],
    "TOP",
    text="MIC EQ",
    size_mm=2.59,
    text_size=3.6,
    color=INK,
    rotate=-90,
    note="reads from the front edge toward the rear",
)

# input levers
for i, cx in enumerate(CX):
    n = i + 1
    word("CD", cx - 8.82, 9.40, cx - 6.35, 11.23)
    if n in (1, 4):
        word("LINE", cx + 5.54, 9.40, cx + 9.52, 11.23)
    else:
        word("PHONO", cx + 4.36, 9.40, cx + 10.67, 11.23)
    dots_([[cx - 6.93, 15.55], [cx + 6.83, 15.55]] + ([[cx - 0.04, 15.55]] if n == 4 else []), 0.93)
    line([[cx - 7.53, 11.9], [cx - 6.92, 12.97], [cx - 6.92, 14.33]], 0.27), line(
        [[cx + 7.55, 11.93], [cx + 6.83, 12.96], [cx + 6.83, 14.33]], 0.27
    )
line([[236.455, 8.06], [236.455, 14.33]], 0.26)
word("BLUETOOTH INPUT", 227.06, 5.04, 243.6, 7.21)
P.brand([243.9, 5.0, 246.0, 7.3], "TOP", "Bluetooth sign (partner logo), white")

# SOUND FILTER fields
SQUARES = [f for f in T.F.values() if f.get("fill") and 0.6 <= f["w"] <= 0.7 and 0.6 <= f["h"] <= 0.7]
FIELDS = [("mic", 8.0, 35.2, 57.2, 64.7)] + [(f"channel {i + 1}", 59.0 + 51 * i, 164.3, 108.0 + 51 * i, 201.0) for i in range(4)]
for name, x0, y0, x1, y1 in FIELDS:
    pts = sorted([rnd(f["x"]), rnd(f["y"])] for f in SQUARES if x0 < f["x"] < x1 and y0 < f["y"] < y1)
    dots_(pts, 0.65, shape="square", pitch_mm=1.786, name=f"dotted field, {name}")
for i, cx in enumerate(CX):
    word("SOUND FILTER", cx - 11.56, 168.54, cx + 11.56, 171.56, font="heavy condensed sans")
    word("LPF", cx - 11.46, 195.04, cx - 6.42, 197.07), word("HPF", cx + 6.18, 195.04, cx + 11.55, 197.07)
    P.print(
        "printed_arc",
        [cx - 12.15, 172.93, cx + 12.15, 193.59],
        "TOP",
        centre=[cx, 185.0],
        r_outer=12.15,
        arcs=[dict(a0=-135, a1=-6.8, w0=2.65, w1=2.65), dict(a0=6.8, a1=135, w0=2.65, w1=2.65)],
        color=INK,
        ends="square",
        note="two plain white fields round the knob, straight ends",
    )

# MIC switch
word("OFF", 24.69, 173.21, 28.08, 175.04), word("TLKOVR", 35.02, 173.21, 42.25, 175.04), word(
    "ON", 32.504, 170.055, 35.011, 171.888
)
sign("small mic sign", 29.05, 169.5, 32.2, 172.65)
dots_([[27.0, 179.37], [32.5, 179.37], [38.0, 179.37]], 0.93)
line([[26.42, 176.05], [27.0, 177.1], [27.0, 178.5]], 0.2), line([[32.5, 173.3], [32.5, 178.5]], 0.2), line(
    [[38.6, 176.05], [38.0, 177.1], [38.0, 178.5]], 0.2
)
# SPLIT and XF CURVE, crossfader assign
word("SPLIT", 29.18, 208.64, 35.82, 211.0), word("ON", 27.27, 222.70, 29.78, 224.53), word("OFF", 34.21, 222.70, 37.60, 224.53)
sign("mark with a square foot", 28.5, 220.1, 36.5, 221.9), sign("mark with a square foot", 283.6, 295.1, 291.4, 296.9)
word("XF CURVE", 281.73, 282.94, 293.27, 285.30)
sign("sign for a sharp curve", 282.4, 297.2, 285.2, 299.05)
sign("sign for a smooth curve", 289.35, 297.2, 293.05, 299.05)
for i, cx in enumerate(CX):
    word("A", cx - 5.01, 314.52, cx - 3.83, 316.06), word("THRU", cx - 2.11, 314.52, cx + 2.11, 316.06), word(
        "B", cx + 4.0, 314.52, cx + 4.98, 316.06
    )
    sign("marks of the three places", cx - 4.7, 316.45, cx + 4.7, 318.25)
line([[69.38, 309.755], [148.7, 309.755]], 0.35), line([[171.3, 309.755], [250.62, 309.755]], 0.35)
word("XFADER ASSIGN", 149.57, 308.23, 170.43, 310.86, note="XFADER light with a heavy X, ASSIGN heavy")

# circles with the channel numbers under the CUE keys
for cx, v in zip(CX + [287.5], "1234M"):
    P.print(
        "printed_arc",
        [cx - 4.13, 222.85, cx + 4.13, 231.1],
        "TOP",
        centre=[cx, 226.97],
        r_outer=4.13,
        arcs=[dict(a0=0, a1=360, w0=0.353, w1=0.353)],
        color=INK,
    )
    line([[cx, 220.5], [cx, 223.0]], 0.353)
    word(v, cx - 2.2, 225.2, cx + 2.2, 228.65, font="heavy condensed sans")
P.text("BLUETOOTH", T.box(280.55, 266.29, 294.45, 268.75), color=INK), P.text(
    "PAIRING", T.box(280.55, 268.8, 294.45, 271.71), color=INK
)

# scales
for i, cx in enumerate(CX):
    for k in range(11):
        line([[cx - 14.08, 241.5 + 5.8 * k], [cx + 14.08, 241.5 + 5.8 * k]], 0.79 if k in (0, 5, 10) else 0.36)
for i, x in enumerate((109.0, 160.0, 211.0)):
    for v in range(10, -1, -1):
        y = 241.5 + 5.8 * (10 - v)
        if v == 0 and i != 1:
            continue
        up = 0 if v != 1 else (0.0 if i == 1 else -0.5)
        word(str(v), x - 1.6, y - 1.0 + up, x + 1.6, y + 1.0 + up, m=0.05)
for x in (138.5, 142.8, 147.1, 151.4, 168.6, 172.9, 177.2, 181.5):
    w_ = 0.79 if x in (138.5, 181.5) else 0.36
    line([[x, 336.86], [x, 345.5]], w_), line([[x, 348.5], [x, 357.14]], w_)
sign("triangle that points left", 120.4, 345.5, 122.8, 348.5), sign("triangle that points right", 197.2, 345.5, 199.6, 348.5)
word("A", 123.50, 345.74, 125.47, 348.26), word("B", 194.94, 345.74, 196.60, 348.26)
# headphone sign over the jack
sign("headphone sign", 30.1, 329.7, 34.9, 334.7)
line([[32.5, 335.3], [32.5, 340.45]], 0.26)

# ---- 7. printing on the rear, [x0, z0, x1, z1] -------------------------------------------------------------------------------------


def rword(text, x0, z0, x1, z1, color=INK, **kw):
    P.print(
        "printed_text",
        [x0, z0, x1, z1],
        "REAR",
        face="rear",
        text=text,
        size_mm=rnd(z1 - z0),
        text_size=rnd((z1 - z0) / 0.716),
        color=color,
        **kw,
    )


def rline(points, wide, **kw):
    xs, zs = [q[0] for q in points], [q[1] for q in points]
    P.print(
        "printed_line", [min(xs), min(zs), max(xs), max(zs)], "REAR", face="rear", points=points, line_mm=wide, color=INK, **kw
    )


BARS = [
    ("CHANNEL 1", 5.68, 33.33),
    ("CHANNEL 2", 35.68, 63.33),
    ("GND", 65.68, 75.33),
    ("CHANNEL 3", 77.68, 105.33),
    ("CHANNEL 4", 107.68, 135.33),
    ("BOOTH", 140.58, 152.42),
    ("REC", 154.57, 166.43),
    ("MASTER", 168.65, 180.35),
    ("MASTER OUT (BALANCED)", 182.74, 253.56),
    ("POWER", 269.15, 280.85),
    ("DC IN", 293.15, 304.85),
]
for text, x0, x1 in BARS:
    P.print("printed_fill", [x0, 42.88, x1, 46.70], "REAR", face="rear", color=INK, corner_r=0.05)
    b = R.box(x0 + 0.1, 43.0, x1 - 0.1, 46.6)
    P.text(text, b, face="rear", color=PAPER, font="condensed sans, medium weight")
for x in (34.5, 106.5, 139.48, 153.48, 167.48):
    rline([[x, 9.9], [x, 46.7]], 0.35)
for x0, x1 in ((4.33, 64.68), (76.33, 136.68), (181.35, 254.88), (267.80, 282.20), (291.80, 306.20)):
    rline([[x0, 46.7], [x0, 9.9], [x1, 9.9], [x1, 46.7]] if x1 - x0 > 20 else [[x0, 46.7], [x0, 9.9]], 0.35)
    if x1 - x0 <= 20:
        rline([[x1, 46.7], [x1, 9.9]], 0.35)
for text, x0, x1 in (
    ("LINE", 24.51, 28.49),
    ("LINE", 126.51, 130.49),
    ("CD", 11.26, 13.74),
    ("CD", 41.27, 43.74),
    ("CD", 83.27, 85.74),
    ("CD", 113.27, 115.74),
    ("PHONO", 53.34, 59.66),
    ("PHONO", 95.34, 101.66),
):
    rword(text, x0, 39.38, x1, 41.21)
for x in (19.5, 49.5, 91.5, 121.5):
    rword("L", x - 0.49, 34.39, x + 0.49, 36.16), rword("R", x - 0.6, 15.91, x + 0.6, 17.67)
for x in (146.5, 160.5, 174.5):
    rword("L", x - 0.49, 39.4, x + 0.49, 41.18), rword("R", x - 0.6, 10.11, x + 0.6, 11.87)
rword("R", 234.65, 36.81, 235.85, 38.58), rword("L", 200.76, 36.81, 201.74, 38.58)
# wiring sign of the XLR sockets
P.print(
    "printed_arc",
    [243.32, 31.91, 249.0, 37.46],
    "REAR",
    face="rear",
    centre=[246.1, 34.69],
    r_outer=2.77,
    arcs=[dict(a0=0, a1=360, w0=0.25, w1=0.25)],
    color=INK,
    note="ring of the wiring sign",
)
P.print(
    "printed_dots",
    [244.7, 33.2, 247.6, 36.2],
    "REAR",
    face="rear",
    points=[[247.3, 34.69], [246.1, 35.9], [246.1, 33.5]],
    dot_mm=0.6,
    color=INK,
    note="three pins of the wiring sign",
)
rword("2 HOT", 248.91, 37.65, 252.32, 38.60), rword("1 GND", 248.94, 30.78, 252.39, 31.73), rword(
    "3 COLD", 239.3, 34.2, 243.0, 35.15
)
rword("12V / 2A", 294.15, 29.55, 303.85, 31.60)
for s in (-1, 1):  # polarity sign: minus and plus in a diamond at the ends, ring and dot in the middle
    m = 299.0 + s * 3.55
    rline([[m - 1.55, 27.7], [m, 29.2], [m + 1.55, 27.7], [m, 26.2], [m - 1.55, 27.7]], 0.25)
    rline([[m - 0.6, 27.7], [m + 0.6, 27.7]], 0.25)
rline([[295.45, 27.1], [295.45, 28.3]], 0.25, note="plus at the viewer's right")
P.print(
    "printed_arc",
    [297.6, 26.3, 300.4, 29.1],
    "REAR",
    face="rear",
    centre=[299.0, 27.7],
    r_outer=1.35,
    arcs=[dict(a0=100, a1=440, w0=0.3, w1=0.3)],
    color=INK,
)
P.print("printed_dots", [298.4, 27.1, 299.6, 28.3], "REAR", face="rear", points=[[299.0, 27.7]], dot_mm=1.0, color=INK)
rline([[296.33, 25.7], [301.67, 25.7]], 0.25)
for a in (296.33, 298.3, 300.27):
    rline([[a, 24.68], [a + 1.4, 24.68]], 0.25)
rword("ON", 276.51, 25.83, 279.56, 27.93), rword("OFF", 270.08, 25.83, 274.25, 27.93)
P.print("printed_fill", [276.75, 29.0, 279.25, 29.3], "REAR", face="rear", color=INK), P.print(
    "printed_fill", [277.2, 29.3, 278.8, 29.97], "REAR", face="rear", color=INK
)
P.print("printed_fill", [270.93, 29.0, 273.43, 29.3], "REAR", face="rear", color=INK), P.print(
    "printed_fill", [271.38, 29.3, 272.98, 30.59], "REAR", face="rear", color=INK
)
rline([[70.5, 13.3], [70.5, 11.6]], 0.3), rline([[68.01, 11.6], [72.99, 11.6]], 0.3), rline(
    [[68.9, 10.8], [72.1, 10.8]], 0.3
), rline([[69.8, 10.13], [71.2, 10.13]], 0.3)
# legal words at the viewer's left
for text, x0, z0, x1, z1 in (
    ("WARNING", 302.12, 82.55, 312.83, 84.39),
    ("TO PREVENT ELECTRIC SHOCK DO NOT", 270.71, 80.08, 312.84, 81.92),
    ("REMOVE COVER. NO USER SERVICABLE", 270.77, 77.61, 312.68, 79.45),
    ("PARTS INSIDE. LEAVE SERVICING TO", 270.82, 75.14, 312.68, 76.98),
    ("QUALIFIED SERVICE PERSONNEL.", 277.07, 72.32, 312.74, 74.52),
    ("CAUTION", 303.28, 69.38, 312.83, 71.22),
    ("TO REDUCE THE RISK OF FIRE AND ELECTRIC", 265.43, 66.91, 312.90, 68.75),
    ("SHOCK DO NOT EXPOSE THIS APPLIANCE TO", 265.48, 64.44, 312.88, 66.28),
    ("RAIN AND MOISTURE. THIS PRODUCT IS NOT", 265.38, 61.97, 312.74, 63.81),
    ("INTENDED FOR USE OTHER THAN STATED", 268.53, 59.50, 312.70, 61.34),
    ("(1) this device my not cause harmful interference and (2) this device", 193.28, 73.19, 253.71, 75.37),
    ("must accept any interference that may cause undesired operation.", 194.81, 70.31, 253.67, 72.47),
    ("WWW.RELOOP.COM", 167.72, 79.39, 190.06, 81.43),
    ("DESIGNED BY", 177.75, 76.18, 190.06, 77.82),
    ("RELOOP GERMANY", 167.72, 73.43, 190.06, 75.56),
    ("ASSEMBLED IN PRC", 172.13, 71.17, 190.06, 72.81),
    ("UK Distributor:", 27.01, 79.03, 46.82, 81.48),
    ("Henley Designs Ltd.", 26.36, 74.93, 46.83, 77.27),
    ("Unit B, Park 34, Collet", 23.80, 72.26, 46.86, 74.50),
    ("OX11 7WB, Didcot, Oxfordshire, UK", 10.19, 69.53, 46.85, 71.74),
    ("RMX-44BT", 71.75, 60.3, 129.06, 69.92),
):
    rword(text, x0, z0, x1, z1)
FCC_LINES = [
    ("This device complies with Part 15 of the FCC Rules.", 78.9, 81.42),
    ("Operation is subject to the following two conditions:", 75.96, 78.3),
]
for text, z0, z1 in FCC_LINES:
    L = [f for f in R.inside(192.6, z0 - 0.15, 246.5, z1 + 0.15) if f["h"] < 2.7]
    rword(text, min(f["x0"] for f in L), z0, max(f["x1"] for f in L), z1)
rline([[167.72, 78.6], [190.06, 78.6]], 0.14, note="line under WWW.RELOOP.COM")
P.print("printed_frame", [192.31, 69.26, 255.51, 82.47], "REAR", face="rear", line_mm=0.25, color=INK)
P.print("printed_frame", [8.77, 68.78, 47.63, 82.47], "REAR", face="rear", line_mm=0.25, color=INK)
rline([[8.77, 78.14], [47.63, 78.14]], 0.25)
P.brand([71.7, 72.5, 146.3, 82.5], "REAR", "maker's logo with its name, white", face="rear")
P.brand([246.6, 75.9, 254.6, 81.6], "REAR", "FCC sign, white", face="rear")
for what, x0, z0, x1, z1 in (
    ("crossed bin", 247.19, 57.6, 254.28, 67.6),
    ("CE sign", 234.92, 60.3, 244.07, 67.4),
    ("UKCA sign", 225.41, 60.3, 232.41, 67.4),
    ("EAC sign", 215.88, 60.3, 222.91, 67.4),
    ("RCM sign", 204.75, 60.3, 213.38, 67.4),
    ("protection class III sign", 195.71, 60.3, 202.24, 67.4),
):
    P.brand([x0, z0, x1, z1], "REAR", f"approval sign: {what}, white", face="rear")
# ---- 8. proof and words ---------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TP", "work/flat.json", note="maker's picture, flat within 0.1 mm at the printing")
for k, key in (
    ("hero", "PP"),
    ("rear", "BA"),
    ("front", "FR"),
    ("ab1", "AB1"),
    ("ab2", "AB2"),
    ("ab4", "AB4"),
    ("ab5", "AB5"),
    ("ab6", "AB6"),
    ("thtop", "TH_TOP"),
    ("thfront", "TH_FRONT"),
    ("thright", "TH_RIGHT"),
    ("thleft", "TH_LEFT"),
    ("thback", "TH_BACK"),
    ("thoff", "TH_OFF"),
):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(key, f"work/cam-{k}.json")
P.gaps = [
    "left and right: no straight-on picture of an end wall was found. Both ends are seen whole at an angle (left: TH_LEFT, AB1; right: TH_RIGHT, AB2) and were laid flat with the solved cameras.",
    "inside: no picture of this mixer opened was found. The piece inner_board (a dark sheet that closes the view through the slots) is therefore only an estimate.",
    "piece power_supply: only one picture shows it, without a scale; its size is an estimate. It is a loose part of the set.",
    "Kensington slot: none. Rear, both ends and the front are fully visible in the pictures and show no lock slot.",
]
P.brief = dict(
    summary="A flat black steel box with four channel strips, 21 tall fluted knobs, five large ones with grey or blue rings, four faders and a crossfader.",
    start_from="reloop-rmx-60-digital shares the knobs, the fader cap and the slide switches.",
    new_shapes=[],
)
P.play = []
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.exit(0 if P.write(out) else 1)
