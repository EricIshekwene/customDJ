"""Pioneer DJ RMX-1000 (effects unit, 2012, black) packet.   cd <packet folder>; /home/user/envs/measure/bin/python tools/packet.py
Frame of the panel: s = mm along the panel from the point (0, 44.96) of the slope, h = mm square to it, 0 = top of the two glossy plates.
Plan: y = s cos t + h sin t, z = 44.96 - s sin t + h cos t (t = the lean). The panel drawing (manual p.9) looks square onto the panel.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-rmx-1000"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---------------------------------------------------------------------------------------------------------------- 1. SOURCES
MAN, SRV = "manual/RMX-1000_DRB1587D_manual.pdf", "service/RMX1000.pdf"
for key, page, title, tol in (
    ("M9", 9, "Manual p.9: the whole panel, vector drawing square onto the panel, to scale", 0.1),
    ("M7", 7, "Manual p.7: rear, vector drawing level with the desk, to scale", 0.15),
    ("M10", 10, "Manual p.10: rear left corner with cable hook and plugs", 0.5),
    ("M12", 12, "Manual p.12: X-Pad, isolate section, SD card slot", 0.5),
    ("M14", 14, "Manual p.14: RELEASE FX lever and selector, SETTING switch, FX source", 0.5),
):
    P.source(key, MAN, page=page, title=title, tag="drw", tol=tol)
P.source("SPEC", MAN, page=25, title="Manual p.25: specifications, 334 x 57 x 157 mm, 1.3 kg")
P.source(
    "S70",
    SRV,
    page=3,
    title="Service manual RRV4310 p.70: exploded view of the chassis (isometric CAD lines)",
    tag="drw",
    tol=0.3,
)
P.source(
    "S72",
    SRV,
    page=5,
    title="Service manual RRV4310 p.72: exploded view, control panel 1/2 (isometric CAD lines)",
    tag="drw",
    tol=0.2,
)
P.source("S74", SRV, page=7, title="Service manual RRV4310 p.74: control panel 2/2 seen from below", tag="drw", tol=0.3)
P.source("S71", SRV, page=4, title="Service manual RRV4310 p.71: parts list of the chassis")
P.source("S73", SRV, page=6, title="Service manual RRV4310 p.73: parts list, control panel 1/2")
P.source("S75", SRV, page=8, title="Service manual RRV4310 p.75: parts list, control panel 2/2")
for key, file, title, tol in (
    ("PIC1", "pioneerdj_rmx-1000_1.png", "Maker photo 1: straight down on the panel, all lamps on", 0.2),
    ("PIC2", "pioneerdj_rmx-1000_2.png", "Maker photo 2: from the front right and above, all lamps on", 0.15),
    ("PIC3", "pioneerdj_rmx-1000_3.png", "Maker render 3: rear straight on", 0.2),
    ("PIC4", "pioneerdj_rmx-1000_4.png", "Maker photo 4: right end straight on", 0.2),
    ("PIC5", "pioneerdj_rmx-1000_5.png", "Maker photo 5: low, from the front", 0.25),
    ("REAR", "sonovente_34615_3.jpg", "Real unit, rear straight on, 3000 px", 0.3),
    ("STAND", "pioneerdj_rmx-1000-stand_3.png", "Maker photo of the unit on its stand, rear", 0.4),
    ("UNDER", "gumtree_86_dc84f3.jpg", "Used unit, whole underside straight on", 0.6),
    ("REARL", "gumtree_86_446c9f.jpg", "Used unit, rear half with DC IN, USB and cable hook", 0.6),
    ("REARR", "gumtree_86_dfa39a.jpg", "Used unit, rear half with OUTPUT, INPUT and lock slot", 0.6),
    ("LEFT", "yimg_i-img1200x736-17975560152622neiflw36.jpg", "Used unit, left end", 0.8),
    ("RIGHT", "yimg_i-img1200x739-17975560152118rf2r2p28.jpg", "Used unit, right end", 0.8),
    ("BSCENE", "bonedo_Scene_FX_Pioneer_RMX-100011-2048x1205.jpg", "Review photo: scene keys, ring and knob from close by", 0.5),
    ("BREL", "bonedo_Release_FX_Pioneer_RMX-100013-2048x1205.jpg", "Review photo: release section from close by, lamps off", 0.5),
    ("BISO", "bonedo_Isolatoren_Pioneer_RMX-100012-2048x1205.jpg", "Review photo: isolate section from close by", 0.5),
    ("BQ", "bonedo_Quantize_Pioneer_RMX-100022-2048x1205.jpg", "Review photo: QUANTIZE, NUDGE, display from close by", 0.5),
    ("BXPAD", "googleapis_Drum_Xpad_Pioneer_RMX-100023-2048x1205.jpg", "Review photo: X-Pad and pads from close by", 0.5),
    ("BUSER", "bonedo_User_Pioneer_RMX-100025-2048x1205.jpg", "Review photo: SETTING switch from close by", 0.5),
    ("BBACK", "bonedo_Backpanel_Pioneer_RMX-100008-2048x1205.jpg", "Review photo: rear straight on", 0.5),
    ("SDCUT", "djtechtools_RMX-1000_SDcut_low1.jpg", "News photo: right end with the card slot", 0.8),
    ("OFF", "kleinanzeigen_9429ca27-c855-4cfc-8509-f3b090ed243f.jpg", "Used unit switched off: true colour of the key caps", 0.8),
    ("BAG", "pioneerdj_prodj-rmxbag_1.png", "Maker photo of the bag with the unit switched off", 0.8),
    ("WHITE", "pioneerdj_rmx-1000-w_1.png", "Maker render: pearl white version RMX-1000-W", 0.3),
    ("PLAT", "pioneerdj_rmx-1000-m_1.png", "Maker render: platinum limited edition RMX-1000-M", 0.3),
):
    P.source(key, file, title=title, tag="photo", tol=tol)

# ---------------------------------------------------------------------------------------------------------------- 2. FRAME AND BODY
H0, D0, H1 = 44.96, 149.47, 29.48
LEAN = math.atan((H0 - H1) / D0)
C, S = math.cos(LEAN), math.sin(LEAN)
CX, CS = 166.8, 75.0  # where the pieces of the panel are placed: middle of the width, 75 mm along the panel
WHITE_INK, BLACK_INK = "#d6d6d8", "#121213"


def Y(s, h=0.0):
    """plan y of a point s mm along the panel and h mm above it"""
    return s * C + h * S


def own(points, x=CX, s=CS):
    """points (x, s) of the panel drawing in the piece's own axes"""
    return [[round(a - x, 3), round(b - s, 3)] for a, b in points]


def desk(y, z, s=CS, h=0.0):
    """a point given in plan y and height above the desk -> own axes [y, height] of a piece placed at s, h of the panel"""
    y0, z0 = s * C + h * S, H0 - s * S + h * C
    return [round((y - y0) * C - (z - z0) * S, 3), round((y - y0) * S + (z - z0) * C, 3)]


def rr(x0, y0, x1, y1, r=0.0, n=6):
    """rounded rectangle as points, clockwise seen from above"""
    if r < 0.02:
        return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
    q = []
    for cx, cy, a in ((x1 - r, y0 + r, 0), (x1 - r, y1 - r, 90), (x0 + r, y1 - r, 180), (x0 + r, y0 + r, 270)):
        q += [
            [cx + r * math.sin(math.radians(a + 90 * i / n)), cy - r * math.cos(math.radians(a + 90 * i / n))]
            for i in range(n + 1)
        ]
    return q


def arc(x, y, r, a0, a1, n=24):
    """points on a circle, degrees from the rear edge, clockwise seen from above"""
    return [
        [x + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), y - r * math.cos(math.radians(a0 + (a1 - a0) * i / n))]
        for i in range(n + 1)
    ]


def disc(x, y, dia, n=64):
    return arc(x, y, dia / 2, 0, 360, n)[:-1]


PAN = {f["id"]: f for f in json.load(open(f"{RAW}/drawing/panel.json"))["features"]}
REARD = {f["id"]: f for f in json.load(open(f"{RAW}/drawing/rear.json"))["features"]}
line = lambda i: [[q[0], q[1]] for q in PAN[i]["pts"]]
rect = lambda i, grow=0.0: rr(
    PAN[i]["x0"] - grow, PAN[i]["y0"] - grow, PAN[i]["x1"] + grow, PAN[i]["y1"] + grow, (PAN[i].get("corner_r") or 0.0) + grow
)


def letters(x0, s0, x1, s1, top=4.5):
    """bounds of the printed letters inside a field of the panel drawing: x0, s0, x1, s1"""
    L = [
        f
        for f in PAN.values()
        if f.get("stroke") is None
        and f.get("fill")
        and f["w"] < top
        and f["h"] < top
        and f["x0"] >= x0
        and f["x1"] <= x1
        and f["y0"] >= s0
        and f["y1"] <= s1
    ]
    return min(f["x0"] for f in L), min(f["y0"] for f in L), max(f["x1"] for f in L), max(f["y1"] for f in L)


W = drw(333.6, "M7", "width of the case, rear drawing", 0.3)
D = drw(D0, "M9", "rear lower edge to front rim edge, panel drawing laid on the lean", 0.4)
H = drw(H0, "M7", "height of the panel plane over the rear lower edge of the case", 0.4)
FOOT = drw(3.6, "M7", "desk to the metal bottom plate, less the foot's seat", 0.4)
P.slope(
    [(0, H0), (D0, H1)],
    "M7",
    tol=0.3,
    note="line of the panel = top of the two glossy plates, seen from the end: [y, z], y in plan from the rear lower edge of the case, z above the desk; lean 5.91 degrees, proved on maker photos 1, 2 and 5 with printed letters at the rear, middle and front. The case itself starts at y 6.2 on this line (its rear wall leans)",
)
T = P.drawing("drawing/panel.json", "M9", along=True)
RD = P.drawing("drawing/rear.json", "M7")
P.identity = dict(
    brand="Pioneer (now Pioneer DJ / AlphaTheta)",
    model="RMX-1000",
    long_name="RMX-1000 Remix Station",
    maker="Pioneer Corporation",
    category="effects unit (controller)",
    decks=0,
    mixer_channels=0,
    year_released=tp(2012, "BREL", "review and news of spring 2012"),
    status="discontinued",
    colours=[
        "black (standard, measured here)",
        "pearl white: RMX-1000-W, Nov 2012",
        "platinum: RMX-1000-M, limited edition, Jan 2013",
    ],
    versions=[
        dict(name="RMX-1000", colour="black", measured=True),
        dict(name="RMX-1000-W", colour="pearl white case and plates, same shapes", src="WHITE"),
        dict(name="RMX-1000-M", colour="platinum: brushed plates, numbered plate on the rear in place of the logo", src="PLAT"),
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(5.05, "M9", "corner arcs of the rim and of the lower edge", 0.1),
    published=dict(width_mm=pub(334, "SPEC"), depth_mm=pub(157, "SPEC"), height_mm=pub(57, "SPEC"), weight_kg=pub(1.3, "SPEC")),
    measured=dict(
        overall_height_mm=drw(57.15, "M7", "desk to the top of the knob pointers", 0.2),
        overall_depth_mm=drw(155.9, "S70", "cable hook to front rim", 0.8),
        rim_width_mm=drw(330.19, "M9", "F35.w", 0.1),
        rim_depth_along_panel_mm=drw(144.03, "M9", "F35.h", 0.1),
        lower_edge_width_mm=drw(333.19, "M9", "F534.w", 0.1),
        lower_edge_depth_mm=drw(147.44, "M9", "F534.h", 0.1),
        case_lower_edge_above_desk_mm=drw(4.65, "M7", "lower edge of the plastic case", 0.2),
    ),
    feet=dict(count=4, shape="square", w_mm=10.6, centres_mm=[[15.3, 21.4], [299.9, 15.4], [17.1, 138.2], [304.1, 139.0]]),
    engine=dict(
        body_color="#1d1d1f",
        face_color="#0a0a0b",
        top_color="#0b0b0c",
        legend_color=WHITE_INK,
        top_roughness=0.12,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(part="case", material="ABS, moulded", finish="fine matt texture", color="#1d1d1f", src="PIC2"),
    dict(
        part="rear and front face plate",
        material="clear acrylic sheet 0.6 mm, printed black from below",
        finish="high gloss, mirrors the knobs",
        color="#0a0a0b",
        src="PIC2",
    ),
    dict(
        part="arrow plate",
        material="plastic with a brushed metal face",
        finish="brushed along x, mirrors light",
        color="#7b797b",
        src="PIC1",
    ),
    dict(part="scene ring", material="plastic, plated", finish="dark chrome, polished", color="#8a8788", src="BSCENE"),
    dict(part="scene keys", material="plastic, lit letters", finish="matt", color="#262628", src="BSCENE"),
    dict(part="knobs", material="rubber-like plastic", finish="matt, white pointer", color="#161618", src="PIC2"),
    dict(part="bottom plate", material="steel, painted light grey", finish="matt", color="#b9bbb9", src="UNDER"),
]
P.specs = dict(
    power="DC 5 V, 2 A from the AC adapter DWR1525",
    weight_kg=1.3,
    inputs="2 x 6.3 mm phone (TS / TRS), 1 pair RCA",
    outputs="2 x 6.3 mm phone, 1 pair RCA",
    data="USB type B, SD card slot (right end)",
    display="7-segment display, three red digits",
    lights="two 11-step level meters (3 x 2 squares each), X-Pad with five lit lenses, ten scene keys with red or blue letters, blue ring round the SCENE knob, red bar beside the lever",
)
P.io = [
    dict(panel="rear", what="6.3 mm phone sockets OUTPUT R, L and INPUT R, L (MONO)", count=4),
    dict(panel="rear", what="RCA sockets OUTPUT R, L and INPUT R, L", count=4),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC IN 5 V, centre plus, with cable hook", count=1),
    dict(panel="rear", what="slide switches ON / STANDBY and CONNECTION SEND/RETURN (-10 dB) / MASTER (+4 dB)", count=2),
    dict(panel="rear", what="lock slot", count=1),
    dict(panel="right", what="SD card slot with lamp", count=1),
]
P.check("width of the case", 333.6, 334, "SPEC", 0.5)
P.check("overall height, desk to knob pointer", 57.15, 57, "SPEC", 0.6)
P.check("overall depth, cable hook to front rim", 155.9, 157, "SPEC", 1.0)

# ---------------------------------------------------------------------------------------------------------------- 3. PIECES
# 3a. the case: own axes = the panel frame, x from the middle of the width, y from 75 mm along the panel, height 0 = 40.10 mm under the plates
LOW = 40.10
Z = lambda h: round(h + LOW, 3)
RIM = dict(x0=2.06, x1=332.25, s0=6.29, s1=150.32, r=5.05, R=404.0, mid=78.30, h=-0.56)
DRAFT = math.tan(math.radians(3.0))


def case_line(h, inside=0.0, n=20):
    """outline of the case at height h (3 degrees of draft on all four walls, ends bulged, radius 404), inside = so many mm further in"""
    off = (RIM["h"] - h) * DRAFT - inside
    a, b, m = RIM["s0"] - off, RIM["s1"] + off, RIM["mid"]
    r, R = max(0.6, RIM["r"] - inside), RIM["R"] - inside
    left, right = RIM["x0"] - off + R, RIM["x1"] + off - R  # middles of the two end arcs
    p, q = math.sqrt((R - r) ** 2 - (a + r - m) ** 2), math.sqrt((R - r) ** 2 - (b - r - m) ** 2)
    A, B = math.degrees(math.atan2(p, m - a - r)), math.degrees(math.atan2(q, m - b + r))
    return (
        arc(left - p, a + r, r, 360 - A, 360, 6)
        + arc(right + p, a + r, r, 0, A, 6)
        + arc(right, m, R, A, B, n)[1:-1]
        + arc(right + q, b - r, r, B, 180, 6)
        + arc(left - q, b - r, r, 180, 360 - B, 6)
        + arc(left, m, R, 360 - B, 360 - A, n)[1:-1]
    )


dk = lambda y, z: desk(y, z, CS, -LOW)  # plan y and height above the desk -> own [y, height] of the case
FIELD_R, FIELD_LOW = 200.0, -3.0
field_h = lambda s: FIELD_LOW + FIELD_R - math.sqrt(FIELD_R**2 - (s - 78.30) ** 2)  # the sunk matt field on the right: a cylinder
FIELD_LINE = [44.30 + i * 68.01 / 28 for i in range(29)]
SCX, SCS = 246.08, 78.30  # middle of the scene ring
KEYS = {  # opening, body, top edge in the panel drawing
    "quantize": ("F150", "F151", "F152"),
    "nudge": ("F154", "F155", "F156"),
    "auto": ("F157", "F158", "F159"),
    "isolator": ("F840", "F841", "F842"),
    "cut_add": ("F844", "F845", "F846"),
    "trans_roll": ("F847", "F848", "F849"),
    "gate_drive": ("F851", "F852", "F853"),
    "input": ("F1015", "F1016", "F1017"),
    "xpad": ("F1019", "F1020", "F1021"),
    "roll": ("F177", "F178", "F179"),
    "kick": ("F173", "F174", "F175"),
    "snare": ("F169", "F170", "F171"),
    "clap": ("F165", "F166", "F167"),
    "hi_hat": ("F161", "F162", "F163"),
    "bank": ("F181", "F182", "F183"),
    "overdub": ("F185", "F186", "F187"),
}
REAR_KEYS, FRONT_KEYS, ARROW_KEYS = (
    ("quantize", "nudge", "auto"),
    ("roll", "kick", "snare", "clap", "hi_hat", "bank", "overdub"),
    ("isolator", "cut_add", "trans_roll", "gate_drive", "input", "xpad"),
)
opening = lambda k: rect(KEYS[k][0])
SMALL = {"input_level": (19.05, 31.30), "output_level": (113.06, 31.30), "xpad_level": (18.99, 131.31)}
MEDIUM = {"pitch": (53.04, 131.31), "sub1": (196.57, 131.31), "sub2": (295.59, 131.31)}
BIG = {"low": (53.03, 78.31), "mid": (110.05, 78.31), "hi": (167.06, 78.31), "scene": (SCX, SCS)}
CELLS = [(43.24 + 5.5 * i, s) for s in (23.03, 36.83) for i in range(11)]  # upper left corner of each step of the two meters
PIT = 55.75  # radius of the round pit
FIELD_S = (44.30, 112.31)
turn = math.degrees(math.acos((SCS - FIELD_S[0]) / PIT))  # where the edges of the field meet the pit
right_end = [q for q in case_line(-2.0) if q[0] > 325 and FIELD_S[0] < q[1] < FIELD_S[1]]
end_x = {s: min((q for q in case_line(-2.0, n=200) if q[0] > 300), key=lambda q: abs(q[1] - s))[0] for s in FIELD_S}
FIELD = arc(SCX, SCS, PIT, 180 - turn, turn, 24) + [[end_x[44.30], 44.30]] + right_end + [[end_x[112.31], 112.31]]
rim = case_line(-1.6)
k0 = next(i for i, q in enumerate(rim) if q[0] > 325 and q[1] > FIELD_S[0])
k1 = max(i for i, q in enumerate(rim) if q[0] > 325 and q[1] < FIELD_S[1])
SLAB = (
    rim[:k0]
    + [[end_x[44.30], 44.30]]
    + arc(SCX, SCS, PIT, turn, turn - 360 + (180 - 2 * turn), 100)
    + [[end_x[112.31], 112.31]]
    + rim[k1 + 1 :]
)  # the top, without the pit and the field
slab_holes = (
    [opening(k) for k in KEYS]
    + [disc(x, s, 16.06, 40) for x, s in SMALL.values()]
    + [disc(x, s, 9.4, 32) for x, s in MEDIUM.values()]
    + [disc(*BIG[k], 22, 40) for k in ("low", "mid", "hi")]
    + [disc(187.07, 39.30, 13.55, 40), disc(167.06, 131.32, 13.59, 40)]
    + [rr(72.05, 119.31, 148.06, 143.32, 7.5), rr(297.09, 26.59, 312.79, 36.00, 1.85), rr(149.0, 26.6, 170.6, 36.0, 0.5)]
    + [rr(x - 0.4, s - 0.4, x + 4.4, s + 2.9, 0.2, 2) for x, s in CELLS]
)
BASE_LINE = lambda s: -40.10 + 0.1036 * (s - 4.152)  # lower edge of the case, parallel to the desk
STEP = [round(-40.10 + i * 2.4, 3) for i in range(16)] + [-2.6]
KEEP = dict(side=[[-85, Z(BASE_LINE(CS - 85))], [85, Z(BASE_LINE(CS + 85))], [85, 60], [-85, 60]], w=420)
wall = []
for a, b in zip(STEP, STEP[1:]):
    mid = (a + b) / 2
    q = dict(xy=own(case_line(mid)), holes=[own(case_line(mid, 2.5))], h=round(b - a, 3), at=[0, 0, Z(a)])
    if a < -24.0:
        q["within"] = KEEP
    wall.append(q)
arch = [
    [58.80, 1.0],
    [58.80, 4.7],
    [61.40, 18.1],
    [62.2, 20.4],
    [64.0, 22.3],
    [66.3, 23.26],
    [94.9, 23.26],
    [97.3, 22.4],
    [99.2, 20.5],
    [100.08, 18.1],
    [102.30, 4.7],
    [102.30, 1.0],
]
ramp = lambda x0, x1, a, b, dx, da, db, z0, z1, n=3: [  # a well whose sides lean out: cut in steps
    dict(
        xy=own(
            rr(
                x0 + dx * (1 - (i + 0.5) / n),
                a + da * (1 - (i + 0.5) / n),
                x1 - dx * (1 - (i + 0.5) / n),
                b - db * (1 - (i + 0.5) / n),
                1.5,
            )
        ),
        h=9,
        at=[0, 0, Z(z0 + (z1 - z0) * i / n)],
        cut=True,
    )
    for i in range(n)
]
case_solids = (
    [
        dict(
            side=[[round(s - CS, 3), Z(field_h(s))] for s in FIELD_LINE] + [[112.31 - CS, Z(-6.2)], [44.30 - CS, Z(-6.2)]],
            w=60,
            at=[round(310 - CX, 2), 0, 0],
            within=dict(xy=own(FIELD), h=20, at=[0, 0, 28]),
        )
    ]
    + ramp(307.69, 326.50, 50.22, 60.36, 3.6, 0.83, 0.51, -4.6, -1.3, 4)  # well of the RELEASE FX selector
    + [dict(xy=own(rr(311.29, 51.05, 322.89, 59.85, 1.5)), h=20, at=[0, 0, Z(-12)], cut=True)]
    + ramp(307.69, 326.50, 67.77, 88.85, 1.4, 5.93, 2.47, -5.0, -2.2, 6)  # well of the lever
    + [
        dict(xy=own(rr(309.09, 73.70, 325.09, 86.38, 1.04)), h=20, at=[0, 0, Z(-12)], cut=True),
        dict(xy=own(rr(304.09, 67.80, 305.79, 88.81, 0.63)), h=20, at=[0, 0, Z(-12)], cut=True),
    ]
    + [dict(xy=own(SLAB), holes=[own(q) for q in slab_holes], h=2.0, at=[0, 0, Z(-2.6)])]
    + wall
    + [  # openings of the walls: sockets at the rear, card slot at the right, lock slot; the end wall follows the curve of the field
        dict(side=[dk(-12, 1.0), dk(-12, 30.1), dk(9, 30.1), dk(9, 1.0)], w=283.3, at=[round(167.05 - CX, 2), 0, 0], cut=True),
        dict(side=[dk(y, z) for y, z in arch], w=12, at=[round(332 - CX, 2), 0, 0], cut=True),
        dict(pts=rr(-3.565, -1.535, 3.565, 1.535, 1.0), d=14, at=[round(35.78 - CX, 2), *dk(4.8, 35.27)], cut=True),
        dict(
            side=[[round(s - CS, 3), Z(field_h(s) + 0.002)] for s in FIELD_LINE] + [[FIELD_S[1] - CS, 50], [FIELD_S[0] - CS, 50]],
            w=16,
            at=[round(334 - CX, 2), 0, 0],
            cut=True,
        ),
    ]
    + [  # the sunk rear field: a roof and two cheeks lead in to the rear panel
        dict(side=[dk(4.1, 30.1), dk(4.4, 32.0), dk(9, 32.0), dk(9, 30.1)], w=283.3, at=[round(167.05 - CX, 2), 0, 0]),
        dict(side=[dk(0.05, 4.7), dk(4.35, 32.0), dk(9, 32.0), dk(9, 4.7)], w=2.0, at=[round(24.4 - CX, 2), 0, 0]),
        dict(side=[dk(0.05, 4.7), dk(4.35, 32.0), dk(9, 32.0), dk(9, 4.7)], w=2.0, at=[round(309.7 - CX, 2), 0, 0]),
    ]
    + [  # round pit of the scene keys
        dict(
            xy=own(disc(SCX, SCS, 114.5, 120)),
            holes=[own(disc(SCX, SCS, 111.5, 120))],
            h=7.4,
            at=[0, 0, Z(-9.0)],
            within=dict(xy=own(case_line(-6, 1.0)), h=30, at=[0, 0, 25]),
        ),
        dict(
            xy=own(disc(SCX, SCS, 113, 120)),
            holes=[own(disc(SCX, SCS, 24, 48))],
            h=1.0,
            at=[0, 0, Z(-10.0)],
            within=dict(xy=own(case_line(-6, 1.0)), h=30, at=[0, 0, 25]),
        ),
    ]
    + [  # raised frame round the X-Pad: top level with the plates, inner side leans down to the film
        dict(
            xy=own(rr(72.05, 119.31, 148.06, 143.32, 7.5)),
            holes=[own(rr(72.77 + 2.28 * u, 120.03 + 2.28 * u, 147.34 - 2.28 * u, 142.60 - 2.28 * u, 6.86 - 2.2 * u))],
            h=round(z1 - z0, 3),
            at=[0, 0, Z(z0)],
        )
        for u, z0, z1 in ((0.0, -0.3, 0.0), (0.25, -0.55, -0.3), (0.5, -0.8, -0.55), (0.8, -1.1, -0.8))
    ]
    + [  # frame and floor of the SETTING switch
        dict(
            xy=own(rr(297.09, 26.59, 312.79, 36.00, 1.85)),
            holes=[own(rr(297.94, 27.45, 311.94, 35.15, 1.0))],
            h=2.6,
            at=[0, 0, Z(-2.6)],
        ),
        dict(xy=own(rr(297.60, 27.10, 312.28, 35.50, 1.2)), holes=[own(rect("F221"))], h=0.6, at=[0, 0, Z(-2.6)]),
    ]
)
P.part(
    "case",
    "Case (control panel moulding)",
    "chassis",
    dict(
        w=drw(333.19, "M9", "F534.w, lower outline", 0.1),
        d=drw(147.44, "M9", "F534.h, lower outline along the panel", 0.1),
        h=drw(39.54, "S72", "rim to rear lower edge, square to the panel", 0.3),
    ),
    look=dict(type="chassis"),
    dims=dict(
        rim_w=drw(330.19, "M9", "F35.w", 0.1),
        rim_d=drw(144.03, "M9", "F35.h", 0.1),
        corner_r=drw(5.05, "M9", "corner arcs", 0.1),
        end_bulge_radius=drw(404, "M9", "arc through the end line", 6),
        draft_deg=drw(3.0, "M9", "rim against lower edge", 0.3),
        front_wall_h=drw(24.3, "S72", "rim to lower edge at the front", 0.3),
        wall_t=est(2.5, "moulded ABS case of this size; no section is drawn anywhere", 0.6),
        field_radius=drw(200, "S72", "cylinder of the sunk right field, axis along x", 6),
        field_depth=drw(3.0, "S72", "lowest line under the plates, s 78.3", 0.15),
        rear_field_w=drw(283.39, "M7", "F321.w", 0.15),
        rear_field_h=drw(25.53, "M7", "F321.h", 0.15),
        sd_arch_w=photo(43.4, "PIC4", "opening for the card panel at the lower edge", 0.4),
        sd_arch_h=photo(18.6, "PIC4", "lower edge to the top of the arch", 0.3),
        lock_slot_w=drw(7.13, "M7", "F2062.w", 0.15),
        lock_slot_h=drw(3.07, "M7", "F2062.h", 0.15),
        scene_pit_dia=drw(111.5, "M9", "ring line plus gap", 0.5),
        scene_pit_depth=est(8.4, "deep enough for the scene keys of the exploded view", 2),
    ),
    profile=dict(
        kind="shell",
        c="drw",
        src="M9+S72+M7",
        tol=0.3,
        base="own axes = the panel frame: x from the middle of the width, y from 75 mm along the panel, height 0 = 40.10 mm under the top of the glossy plates (rear lower edge)",
        loft=[
            dict(height=Z(h), outline=[[round(a, 2), round(b, 2)] for a, b in own(case_line(h, n=10))]) for h in (-0.56, -40.10)
        ],
        loft_note="the true wall: loft these two outlines (3 degrees of draft), cut it off below with the plane [y, height] of lower_plane, shell to 2.5 mm; the thin steps of solids only stand for it",
        lower_plane=dict(rear=[-75, Z(BASE_LINE(0))], front=[75, Z(BASE_LINE(150))]),
        solids=case_solids,
    ),
    material="ABS, moulded",
    colour="#1d1d1f",
    finish="fine matt texture; the outer top edge is rounded, radius about 0.6",
    detail=[
        "The top is flat at -0.6 mm and carries the two glossy plates; a groove 0.6 mm wide stays open round them.",
        "Right of the scene ring lies a sunk matt field: a cylinder of radius 200 mm along x between s 44.3 and 112.3, lowest line at s 78.3, 3.0 mm deep. The upper edge of the right end wall follows the same curve.",
        "Rear wall: cut out from x 25.4 to 308.7 up to 30.1 mm above the desk; the socket panel lies 3 mm (top) to 7 mm (bottom) deep in it. The two corner blocks run down to 4.65 mm.",
        "Right end: arch for the card panel, y 58.8 to 102.3 at the lower edge, sides lean in, corners radius about 5.",
        "Small lock slot 7.1 x 3.1 mm with round corners high up on the rear wall.",
    ],
    maker_part="DNK6031",
    mount="five screws from below into bosses, base plate let in between the walls",
    refs=[
        ("M9", "outline, all openings"),
        ("PIC2", "finish, sunk field, front wall"),
        ("S72", "case alone, with the pit of the scene keys"),
        ("S74", "case from below: walls and bosses"),
        ("PIC4", "right end"),
        ("REAR", "rear"),
        ("LEFT", "left end"),
    ],
    build=[
        "Loft the lower outline to the rim outline (3 degrees of draft), cut it with the lower plane, shell it to 2.5 mm.",
        "Top at -0.6 mm: cut the openings of the keys, knobs, meters, display, X-Pad and the round pit of the scene keys (outlines in solids).",
        "Cut the right field with a cylinder of radius 200 mm along x; add the wells of the selector and of the lever with leaning sides.",
        "Cut the rear field, the card arch and the lock slot; add roof and cheeks of the rear field.",
        "Round the outer top edge by 0.6 mm, all other outer edges by 0.3 mm.",
    ],
    unknown=["ribs and screw bosses inside (only seen in the exploded view)", "depth of the pit under the scene keys"],
)


# 3b. the plates on the case: own axes = the panel frame, x from the middle of the width, y from 75 mm along the panel
def meet(p, d, cx, cs, r):
    """first point of the line p + k d (k > 0) on a circle"""
    ux, uy = p[0] - cx, p[1] - cs
    a, b, c = d[0] ** 2 + d[1] ** 2, 2 * (ux * d[0] + uy * d[1]), ux * ux + uy * uy - r * r
    k = (-b - math.sqrt(b * b - 4 * a * c)) / (2 * a)
    return [p[0] + k * d[0], p[1] + k * d[1]]


CUT30 = (math.cos(math.radians(30)), math.sin(math.radians(30)))  # direction of the slanted edges of the arrow
RING_GAP = 55.71  # radius of the plates' edge round the scene ring (F101, F115)
up_end, down_end = meet([170.2, 57.20], CUT30, SCX, SCS, RING_GAP), meet(
    [170.2, 95.40], (CUT30[0], -CUT30[1]), SCX, SCS, RING_GAP
)
ang = lambda q: math.degrees(math.atan2(q[0] - SCX, SCS - q[1])) % 360
PLATE_REAR = line("F110") + [[170.2, 57.20], up_end] + arc(SCX, SCS, RING_GAP, ang(up_end), ang(line("F101")[0]) + 360, 60)[1:-1]
PLATE_FRONT = (
    line("F112")
    + arc(SCX, SCS, RING_GAP, ang(line("F115")[-1]), ang(down_end), 60)[:-1]
    + [down_end, [170.2, 95.40]]
    + line("F127")[:-1]
)
rear_holes = (
    [opening(k) for k in REAR_KEYS]
    + [disc(187.07, 39.30, 13.55, 48), rr(296.69, 26.20, 313.19, 36.40, 2.25)]
    + [disc(*SMALL[k], 10.5, 40) for k in ("input_level", "output_level")]
)
front_holes = (
    [opening(k) for k in FRONT_KEYS]
    + [disc(167.06, 131.32, 13.59, 48), rr(71.65, 118.91, 148.46, 143.72, 7.9)]
    + [disc(*SMALL["xpad_level"], 10.5, 40)]
    + [disc(*q, 14.0, 48) for q in MEDIUM.values()]
)
plate_mount = "lies on the case with double-sided tape (est), a groove 0.6 mm wide stays open to the rim of the case"
P.part(
    "plate_rear",
    "Rear glossy face plate (Plate/TRE)",
    "plate",
    dict(
        w=drw(323.96, "M9", "F110.w", 0.1),
        d=drw(64.9, "M9", "F110 and F101: 8.39 to the tip under the arrow plate", 1.5),
        h=drw(0.6, "S72", "thickness", 0.1),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline",
        c="drw",
        src="M9+S72",
        tol=0.1,
        base="underside, 0.6 mm under the top; x from the middle of the case, y from 75 mm along the panel",
        solids=[dict(xy=own(PLATE_REAR), holes=[own(q) for q in rear_holes], h=0.6)],
    ),
    material="clear acrylic 0.6 mm, printed black and white from below",
    colour="#0a0a0b",
    finish="high gloss, mirrors the knobs",
    detail=[
        "The level meters and the red digits shine through clear windows of the black print; no openings there.",
        "The front edge (s 57.2 to the slanted tip) is hidden under the arrow plate, overlap about 2.9 mm.",
    ],
    maker_part="DAH2872",
    mount=plate_mount,
    refs=[("M9", "outline and openings"), ("S72", "the plate on its own, number 12"), ("PIC2", "gloss")],
    build=[
        "Extrude the outline by 0.6 mm with its openings.",
        "Black print on the underside, words and windows of the meters in it.",
        "Break the upper edges by 0.1 mm.",
    ],
    unknown=["exact shape of the edge under the arrow plate"],
)
P.part(
    "plate_front",
    "Front glossy face plate (Plate/TFR)",
    "plate",
    dict(
        w=drw(324.15, "M9", "F112 and F127", 0.1),
        d=drw(57.5, "M9", "tip under the arrow plate to F112 at 148.22", 1.5),
        h=drw(0.6, "S72", "thickness", 0.1),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline",
        c="drw",
        src="M9+S72",
        tol=0.1,
        base="underside, 0.6 mm under the top; x from the middle of the case, y from 75 mm along the panel",
        solids=[dict(xy=own(PLATE_FRONT), holes=[own(q) for q in front_holes], h=0.6)],
    ),
    material="clear acrylic 0.6 mm, printed black and white from below",
    colour="#0a0a0b",
    finish="high gloss, mirrors the knobs",
    detail=[
        "Large opening with corner radius 7.9 for the frame of the X-Pad.",
        "The rear edge (s 95.4 to the slanted tip) is hidden under the arrow plate, overlap about 2.9 mm.",
    ],
    maker_part="DAH2873",
    mount=plate_mount,
    refs=[("M9", "outline and openings"), ("S72", "the plate on its own, number 13"), ("PIC2", "gloss")],
    build=[
        "Extrude the outline by 0.6 mm with its openings.",
        "Black print on the underside, words in it.",
        "Break the upper edges by 0.1 mm.",
    ],
    unknown=["exact shape of the edge under the arrow plate"],
)
ARROW_TOP = 1.8
arrow_holes = [opening(k) for k in ARROW_KEYS]
P.part(
    "arrow_plate",
    "Arrow plate of the isolate section (Panel/SUB)",
    "plate",
    dict(
        w=drw(202.01, "M9", "F741.w", 0.1),
        d=drw(44.01, "M9", "F741.h", 0.1),
        h=photo(1.8, "PIC2", "top over the glossy plates, two solved photos", 0.15),
    ),
    look=dict(type="plate"),
    dims=dict(
        knob_hole_top_dia=drw(30.0, "M9", "F830.dia", 0.1),
        knob_hole_low_dia=drw(27.97, "M9", "F826.dia", 0.1),
        knob_hole_step_h=drw(0.68, "S72", "height of the narrow end of the bevel", 0.15),
        edge_bevel=drw(0.5, "M9", "F741 against F742", 0.1),
        nose_radius=drw(3.0, "M9", "tip of the arrow between its two 60 degree edges", 0.3),
    ),
    profile=dict(
        kind="outline",
        c="drw",
        src="M9+S72+PIC2",
        tol=0.15,
        base="underside = top of the glossy plates; x from the middle of the case, y from 75 mm along the panel",
        solids=[
            dict(
                xy=own(line("F741")),
                holes=[own(q) for q in arrow_holes] + [own(disc(*BIG[k], 27.97, 72)) for k in ("low", "mid", "hi")],
                h=1.35,
            ),
            dict(
                xy=own(line("F742")),
                holes=[own(q) for q in arrow_holes] + [own(disc(*BIG[k], 27.97, 72)) for k in ("low", "mid", "hi")],
                h=0.45,
                at=[0, 0, 1.35],
            ),
        ]
        + [
            dict(
                rz=[[0, 0.68], [13.985, 0.68], [15.0, 1.8], [15.0, 3.0], [0, 3.0]],
                at=[round(BIG[k][0] - CX, 3), round(BIG[k][1] - CS, 3), 0],
                cut=True,
            )
            for k in ("low", "mid", "hi")
        ],
    ),
    material="plastic with a brushed metal face",
    colour="#7b797b",
    finish="brushed along x, metal, mirrors light and dark; the bevel of the knob holes is black",
    detail=[
        "Tail at the left end cut straight with round corners, tip points at the scene knob and lies over the gap of the chrome ring.",
        "Dark arrow field FX SOURCE printed at the left end (outline in the prints).",
        "Holes: 30.0 mm at the top, bevel down to 28.0 mm.",
    ],
    maker_part="DNK6032",
    mount="three posts under the plate go into the case (exploded view)",
    refs=[
        ("M9", "outline and openings"),
        ("S72", "the plate on its own, number 15"),
        ("PIC1", "brushed face"),
        ("BISO", "edges and bevels"),
    ],
    build=[
        "Extrude the lower outline by 1.35 mm, then the upper outline (0.5 mm smaller) by 0.45 mm: together a 45 degree bevel.",
        "Cut the key openings and the three bevelled knob holes.",
        "Brushed metal along x (anisotropic).",
    ],
)

# 3c. the scene section: own axes = middle of the ring, height 0 = 0.6 mm under the plates where not said otherwise
NOTCH = [
    [150, 41.05],
    [205.09, 72.85],
    [205.69, 73.28],
    [206.18, 73.79],
    [206.54, 74.37],
    [206.83, 74.99],
    [207.03, 76.31],
    [206.82, 77.63],
    [206.56, 78.25],
    [206.18, 78.83],
    [205.69, 79.33],
    [205.09, 79.76],
    [150, 111.57],
]
at_ring = lambda points: own(points, SCX, SCS)
RING = [[51.45, 0.0], [55.4, 0.0], [55.4, 1.12], [54.9, 1.56], [54.33, 1.60], [51.70, 1.68], [51.45, 1.50], [51.45, 0.0]]
P.part(
    "scene_ring",
    "Chrome ring round the scene keys (Ring/SFX)",
    "ring",
    dict(
        dia=drw(110.8, "S72", "outer edge, level circle", 0.3),
        hole_dia=drw(102.91, "M9", "F7.w", 0.1),
        h=drw(1.68, "S72", "underside to inner edge", 0.15),
    ),
    look=dict(type="ring"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="M9+S72",
        tol=0.15,
        base="level of the case top, 0.6 mm under the glossy plates",
        solids=[dict(rz=RING), dict(xy=at_ring(NOTCH), h=6, at=[0, 0, -2], cut=True)],
    ),
    material="plastic, plated",
    colour="#8a8788",
    finish="dark chrome, polished metal",
    detail=[
        "The ring is open on the left: the arrow plate lies in the gap (outline of the gap 0.5 mm wider than the arrow).",
        "Outer flank falls from radius 54.9 to 55.4.",
    ],
    maker_part="DNK6044",
    mount="three screws or pins from below (exploded view)",
    refs=[("M9", "both circles, ends at the arrow"), ("S72", "the ring on its own, number 16"), ("BSCENE", "polish")],
    build=["Revolve the outline.", "Cut the gap with the outline of the arrow plate.", "Polished dark chrome."],
)
KEY_LOW, KEY_IN, KEY_OUT = -6.0, 0.90, 1.70  # heights over the glossy plates
cone = lambda r: KEY_IN + (r - 30.8) * (KEY_OUT - KEY_IN) / (50.9 - 30.8)
half_gap = 0.49
sector = lambda a0, a1, r0=30.78, r1=50.68, g=half_gap: (  # sides run parallel to the rays a0 and a1, g mm inside
    arc(0, 0, r1, a0 + math.degrees(math.asin(g / r1)), a1 - math.degrees(math.asin(g / r1)), 16)
    + arc(0, 0, r0, a1 - math.degrees(math.asin(g / r0)), a0 + math.degrees(math.asin(g / r0)), 10)
)
DISH = lambda z0: [[29.5, z0], [51.5, z0], [51.5, cone(51.5) - KEY_LOW], [29.5, cone(29.5) - KEY_LOW], [29.5, z0]]
P.part(
    "scene_key",
    "Scene key (Button/SF0 to SF9), one of ten sectors",
    "button",
    dict(
        w=drw(20.10, "M9", "F368.w", 0.1),
        d=drw(20.45, "M9", "F368.h", 0.1),
        h=drw(1.70, "S72", "outer edge over the glossy plates", 0.12),
    ),
    look=dict(type="button", style="scene sector", cap_color="#262628"),
    dims=dict(
        sector_deg=drw(24, "M9", "pitch of the sector lines", 0.1),
        inner_radius=drw(30.78, "M9", "inner arc", 0.1),
        outer_radius=drw(50.68, "M9", "outer arc", 0.1),
        side_gap=drw(0.98, "M9", "between two keys at the top", 0.1),
        inner_edge_h=drw(0.90, "S72", "inner edge over the glossy plates", 0.12),
    ),
    profile=dict(
        kind="sector",
        c="drw",
        src="M9+S72",
        tol=0.12,
        base="top of the glossy plates (the key goes on 6 mm below); x = 0 is the middle line of the sector, y = 40.73 the middle of the scene knob: the key points to the rear and is turned round its own middle",
        solids=[
            dict(
                rz=DISH(0.0),
                at=[0, 40.73, KEY_LOW],
                within=dict(xy=[[round(a, 3), round(b + 40.73, 3)] for a, b in sector(-12, 12)], h=20, at=[0, 0, -10]),
                round=0.2,
            )
        ],
    ),
    material="plastic, letters see-through",
    colour="#262628",
    finish="matt",
    light=dict(colour="#e0303a", where="letters; the five rear keys red #e0303a, the five front keys blue #30b8ff"),
    detail=[
        "All ten keys together are a shallow dish: 0.90 mm high at the inner edge, 1.70 mm at the outer edge.",
        "Straight words, turned with the key; the front five read from the front. Dull grey-red or grey-blue letters when the lamp is off.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under each key", 0.2)),
    maker_part="DAC2822, DAC2823, DAC2824, DAC2825, DAC2826, DAC2827, DAC2828, DAC2829, DAC2830, DAC2831",
    mount="ten keys and the blank panel are one assembly (DXB2132) hinged at the hub ring",
    refs=[
        ("M9", "outline"),
        ("S72", "the keys on their own, numbers 19 to 28"),
        ("BSCENE", "matt face and gaps"),
        ("PIC1", "lit letters"),
    ],
    build=[
        "Revolve the dish and keep the 24 degree sector; its sides lie 0.49 mm inside the rays.",
        "Round all top edges by 0.2 mm.",
        "Letters see-through with light from below.",
    ],
)
P.part(
    "scene_blank",
    "Blank panel of the scene keys: hub ring and two sectors (Panel/SFX)",
    "panel",
    dict(
        w=drw(103.05, "M9", "F717 and F718", 0.1),
        d=drw(52.61, "M9", "F717.h", 0.1),
        h=drw(7.70, "S72", "underside to outer edge", 0.5),
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="sector",
        c="drw",
        src="M9+S72",
        tol=0.15,
        base="6 mm under the glossy plates; x = y = 0 is the middle of the ring",
        solids=[
            dict(rz=DISH(0.0), within=dict(xy=sector(240, 300), h=20, at=[0, 0, -2])),
            dict(xy=at_ring(NOTCH), h=30, at=[0, 0, -5], cut=True),
            dict(rz=DISH(0.0), within=dict(xy=sector(60, 120), h=20, at=[0, 0, -2])),
            dict(rz=[[20.5, 0], [30.2, 0], [30.2, 6.2], [20.5, 6.2], [20.5, 0]]),
        ],
    ),
    material="plastic",
    colour="#262628",
    finish="matt, same as the keys",
    detail=["The left sector is notched for the tip of the arrow plate; both sectors span 60 degrees and do not move."],
    maker_part="DNK6045",
    mount="clipped into the button assembly DXB2132",
    refs=[("M9", "outline of both sectors"), ("S72", "the piece on its own, number 29"), ("BSCENE", "face")],
    build=[
        "Revolve the same dish as the keys, keep the sectors 60 to 120 and 240 to 300 degrees.",
        "Cut the notch 0.5 mm wider than the arrow plate.",
        "Add the hub ring under the escutcheon.",
    ],
    unknown=["underside with its clips"],
)
P.part(
    "escutcheon",
    "Black ring with BUILD UP and BREAK DOWN (Escutcheon/SFX)",
    "bezel",
    dict(
        dia=drw(59.98, "M9", "F446.w", 0.1),
        hole_dia=drw(40.0, "M9", "F767.dia", 0.1),
        h=drw(2.04, "S72", "top over the glossy plates", 0.12),
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="M9+S72",
        tol=0.12,
        base="top of the glossy plates",
        rz=[[20.0, 0.30], [20.0, 1.24], [25.5, 2.04], [29.5, 2.00], [29.99, 1.52], [29.99, 0.30], [20.0, 0.30]],
    ),
    material="plastic",
    colour="#141416",
    finish="high gloss black, outer edge polished like dark chrome",
    detail=["Flat ring from radius 25.5 to 29.5, inner cone falls to radius 20.0."],
    maker_part="DNK6047",
    mount="double-sided tape DEH1040 (two arcs)",
    refs=[("M9", "circles"), ("S72", "the ring on its own, number 17"), ("BSCENE", "gloss")],
    build=["Revolve the outline.", "Curved words on the flat ring."],
)
LENS_TOP = 1.04
P.part(
    "scene_lens",
    "Window ring with the blue light (Window/SFX)",
    "lens",
    dict(
        dia=drw(39.39, "M9", "F823.dia", 0.1),
        hole_dia=drw(22.93, "S72", "hole", 0.2),
        h=drw(1.04, "S72", "top edge over the glossy plates", 0.12),
    ),
    look=dict(type="lamp", color="#1f8cff"),
    dims=dict(
        total_h=drw(4.31, "S72", "lower edge of the hole to the top edge", 0.3),
        flange_dia=drw(44.95, "S72", "flange under the escutcheon", 0.3),
        inner_edge_dia=drw(29.88, "S72", "inner end of the flat ring", 0.2),
    ),
    profile=dict(
        kind="turned",
        c="drw",
        src="M9+S72",
        tol=0.2,
        base="top of the glossy plates; the lower edge of the hole lies 3.27 mm below",
        solids=[
            dict(
                rz=[
                    [11.47, 0],
                    [11.47, 0.05],
                    [13.0, 0.82],
                    [14.03, 1.73],
                    [14.13, 2.80],
                    [14.94, 3.79],
                    [19.70, 4.31],
                    [19.70, 2.2],
                    [15.6, 1.6],
                    [13.6, -0.6],
                    [11.47, 0],
                ],
                at=[0, 0, -3.27],
                colour="#1f8cff",
                glow=1.6,
            )
        ],
    ),
    material="milky plastic",
    colour="#1f8cff",
    finish="satin, evenly lit; nearly white close to the knob, clear dark grey when off",
    light=dict(colour="#1f8cff", where="whole ring, brightest next to the knob; red for the rear keys, blue for the front keys"),
    detail=["A thin grey arc is printed on the ring: radius 16.1 to 16.8 mm, open 56 degrees at the front."],
    maker_part="DAH2875",
    mount="four tabs under the escutcheon",
    refs=[("S72", "the window on its own, number 14"), ("M9", "circles"), ("BSCENE", "look when lit"), ("PIC1", "blue light")],
    build=["Revolve the outline.", "Milky material with blue light from below, fading outwards."],
)


# 3d. knobs: turned body, flutes cut in, white pointer that runs over the top edge and down the side
def knob(outline, flutes, depth, cutter, r_low, z_low, r_top, z_top, pointer, long, past, skirt_top, floor=None):
    """solids of a knob. The flutes follow the leaning side from (r_low, z_low) to (r_top, z_top); pointer to the rear (y minus)"""
    top = outline[-2][1] if outline[-1][0] < 0.01 else outline[-1][1]
    lean = (r_low - r_top) / (z_top - z_low)
    q = [dict(rz=outline)]
    for i in range(flutes):
        a = 2 * math.pi * (i + 0.5) / flutes
        out = (math.sin(a), -math.cos(a))
        r = r_low + cutter - depth
        q.append(
            dict(
                cyl=[2 * cutter, 30],
                at=[round(out[0] * r, 3), round(out[1] * r, 3), round(z_low, 3)],
                axis=[round(-out[0] * lean, 4), round(-out[1] * lean, 4), 1],
                cut=True,
            )
        )
    q.append(
        dict(
            box=[pointer, round(long, 2), 0.5],
            at=[0, round(past - long / 2, 3), round(top - 0.1, 3)],
            bevel=0.1,
            colour="#f2f2f2",
        )
    )
    y0, y1 = r_low + 0.35, r_top + 0.35  # the ridge down the side
    q.append(
        dict(
            side=[
                [-y0, skirt_top],
                [-y1, z_top],
                [-(y1 - 1.25), top + 0.38],
                [-(y1 - 1.9), top + 0.38],
                [-(y1 - 1.9), skirt_top],
            ],
            w=pointer,
            colour="#f2f2f2",
        )
    )
    return q


BIG_RZ = [
    [0, 0.4],
    [11.4, 0.4],
    [11.96, 0.4],
    [11.72, 4.0],
    [11.55, 7.0],
    [11.3, 11.0],
    [11.1, 15.0],
    [10.95, 19.28],
    [9.66, 20.48],
    [0, 20.48],
]
MED_RZ = [
    [0, 1.24],
    [7.8, 1.24],
    [7.99, 1.45],
    [7.99, 2.1],
    [7.8, 2.6],
    [6.6, 3.05],
    [6.46, 3.5],
    [6.2, 6.0],
    [6.0, 10.0],
    [5.85, 13.0],
    [5.70, 17.6],
    [4.8, 19.18],
    [0, 19.18],
]
SML_RZ = [
    [0, 1.20],
    [6.3, 1.20],
    [6.48, 1.40],
    [6.48, 2.1],
    [6.3, 2.34],
    [5.15, 2.75],
    [4.96, 2.9],
    [4.5, 5.3],
    [4.3, 7.8],
    [4.1, 9.8],
    [3.92, 12.5],
    [3.0, 13.7],
    [0, 13.7],
]
knob_motion = dict(
    kind="rotate", axis="z", range_deg=drw(300, "M9", "end marks and dots of the scales, 150 degrees to each side of the rear", 6)
)
knob_refs = [
    ("M9", "plan: skirt, flutes, pointer"),
    ("PIC4", "side profile"),
    ("PIC2", "pointer and flutes"),
    ("REAR", "side view from the rear"),
]
P.part(
    "knob_big",
    "Large knob LOW, MID, HI, SCENE (Knob/ELA)",
    "knob",
    dict(
        dia=drw(23.91, "M9", "F854, F907, F960, F769", 0.1),
        h=drw(20.48, "S72", "flat top over the glossy plates; the pointer stands 0.4 higher (photo 20.9)", 0.2),
        top_dia=photo(19.3, "PIC4", "flat top inside the bevel", 0.4),
    ),
    look=dict(type="knob", style="pointer", cap_color="#161618", body_color="#161618"),
    dims=dict(
        top_edge_dia=drw(21.82, "M9", "upper edge of the side", 0.1),
        flutes=24,
        flute_depth=drw(0.46, "M9", "plan outline", 0.1),
        flute_radius=drw(1.2, "M9", "plan outline", 0.2),
        pointer_w=drw(1.20, "M9", "white bar", 0.05),
        pointer_len=drw(12.07, "M9", "white bar on the top, ends 0.57 past the middle", 0.1),
        pointer_rises=photo(0.4, "PIC4", "over the top and out of the side", 0.1),
    ),
    profile=dict(
        kind="revolve",
        c="photo",
        src="PIC4",
        tol=0.2,
        base="top of the glossy plates; the knob stands free over the black floor of its hole",
        rz=BIG_RZ,
        solids=knob(BIG_RZ, 24, 0.46, 1.2, 11.94, 0.4, 10.95, 19.28, 1.20, 12.07, 0.57, 0.6),
    ),
    material="plastic with a rubber-like skin",
    colour="#161618",
    finish="matt; pointer white, satin",
    detail=[
        "24 flutes over the whole side, running out in the 1.2 mm bevel of the top edge.",
        "The white pointer is a ridge: over the top, over the bevel and down the whole side.",
    ],
    motion=knob_motion,
    mount="push fit on a holder with four legs (DNK6069) round the shaft; the scene knob and the isolate knobs have a friction spring (DBH1792)",
    refs=knob_refs + [("BISO", "flutes from close by")],
    build=["Revolve the outline.", "Cut 24 flutes, radius 1.2, 0.46 deep, along the leaning side.", "Add the white ridge."],
    unknown=["inside of the knob"],
)
P.part(
    "knob_medium",
    "Medium knob PITCH, SUB PARAMETER 1 and 2 (Knob/BLK)",
    "knob",
    dict(
        dia=drw(15.98, "M9", "F449, F450, F451: skirt", 0.05),
        h=drw(19.18, "S72", "flat top over the glossy plates", 0.2),
        top_dia=photo(9.6, "PIC4", "flat top inside the bevel", 0.4),
    ),
    look=dict(type="knob", style="pointer", cap_color="#161618", body_color="#161618"),
    dims=dict(
        body_dia=drw(13.16, "M9", "over the skirt", 0.1),
        top_edge_dia=drw(10.78, "M9", "upper edge of the side", 0.2),
        skirt_h=drw(1.36, "S72", "underside 1.24, upper edge 2.60 over the plate", 0.15),
        flutes=12,
        flute_depth=drw(0.36, "M9", "plan outline", 0.1),
        flute_radius=drw(1.37, "M9", "plan outline", 0.2),
        pointer_w=drw(0.94, "M9", "white bar", 0.05),
        pointer_len=drw(7.11, "M9", "white bar on the top, ends 0.5 past the middle", 0.1),
    ),
    profile=dict(
        kind="revolve",
        c="photo",
        src="PIC4",
        tol=0.2,
        base="top of the glossy plates; the skirt hovers 1.24 mm over it",
        rz=MED_RZ,
        solids=knob(MED_RZ, 12, 0.36, 1.37, 6.42, 3.6, 5.70, 17.6, 0.94, 7.11, 0.5, 3.2),
    ),
    material="plastic with a rubber-like skin",
    colour="#161618",
    finish="matt; pointer white, satin",
    detail=[
        "Round smooth skirt, then 12 flutes up to the bevel of the top edge.",
        "White pointer ridge over the top and down the side to the skirt.",
    ],
    motion=knob_motion,
    mount="push fit on a 6 mm shaft with a flat (est), flange nut M9 DBN1008 below",
    refs=knob_refs,
    build=["Revolve the outline.", "Cut 12 flutes, radius 1.37, 0.36 deep, above the skirt.", "Add the white ridge."],
    unknown=["shaft bore"],
)
P.part(
    "knob_small",
    "Small knob INPUT LEVEL, OUTPUT LEVEL, X-PAD LEVEL (Knob/BLK)",
    "knob",
    dict(
        dia=drw(12.97, "M9", "F452, F453, F454: skirt", 0.05),
        h=drw(13.7, "S72", "flat top over the glossy plates; pointer 14.2 on the photos", 0.2),
        top_dia=photo(6.0, "PIC4", "flat top inside the bevel", 0.4),
    ),
    look=dict(type="knob", style="pointer", cap_color="#121214", body_color="#121214"),
    dims=dict(
        body_dia=drw(9.92, "M9", "over the skirt", 0.1),
        top_edge_dia=drw(7.92, "M9", "upper edge of the side", 0.2),
        skirt_h=drw(1.14, "S72", "underside 1.2, upper edge 2.34 over the plate", 0.15),
        flutes=12,
        flute_depth=drw(0.27, "M9", "plan outline", 0.1),
        flute_radius=drw(0.86, "M9", "plan outline", 0.2),
        pointer_w=drw(0.69, "M9", "white bar", 0.05),
        pointer_len=drw(5.23, "M9", "white bar on the top, ends 0.4 past the middle", 0.1),
    ),
    profile=dict(
        kind="revolve",
        c="photo",
        src="PIC4",
        tol=0.2,
        base="top of the glossy plates; the skirt hovers 1.2 mm over it",
        rz=SML_RZ,
        solids=knob(SML_RZ, 12, 0.27, 0.86, 4.9, 3.0, 3.92, 12.5, 0.69, 5.23, 0.4, 2.8),
    ),
    material="plastic",
    colour="#121214",
    finish="satin, a little glossier than the larger knobs; pointer white",
    detail=[
        "Round smooth skirt, then 12 flutes up to the bevel of the top edge.",
        "White pointer ridge over the top and down the side to the skirt.",
    ],
    motion=knob_motion,
    mount="push fit on a 6 mm shaft with a flat (est), flange nut M9 DBN1008 below",
    refs=knob_refs,
    build=["Revolve the outline.", "Cut 12 flutes, radius 0.86, 0.27 deep, above the skirt.", "Add the white ridge."],
    unknown=["shaft bore"],
)


# 3e. keys: a lit body with leaning sides, its top a flat arc from the rear to the front
def key(body, top, side_h, h, lit, field=None, glow=0.9, dark="#0d0d0f", base=-2.6):
    """body and top = (width, depth); side_h = height of the long top edges, h = middle of the arc; field = black print (width, depth)"""
    (w, d), (wt, dt) = body, top
    R = ((dt / 2) ** 2 + (h - side_h) ** 2) / (2 * (h - side_h))
    crown = lambda y: h - R + math.sqrt(R * R - y * y)
    bow = lambda half, up=0.0, n=10: [
        [round(-half + 2 * half * i / n, 3), round(crown(-half + 2 * half * i / n) + up, 3)] for i in range(n + 1)
    ]
    q = [
        dict(
            side=[[-d / 2, base], [-d / 2, 0]] + bow(dt / 2) + [[d / 2, 0], [d / 2, base]],
            w=w + 2,
            within=dict(
                pts=[
                    [-w / 2, base],
                    [-w / 2, 0],
                    [-wt / 2, side_h],
                    [-wt / 2, h + 1],
                    [wt / 2, h + 1],
                    [wt / 2, side_h],
                    [w / 2, 0],
                    [w / 2, base],
                ],
                d=d + 2,
            ),
            round=0.22,
            colour=lit,
            glow=glow if lit != dark else 0.0,
        )
    ]
    if field:
        q.append(dict(side=bow(field[1] / 2, 0.03) + bow(field[1] / 2, -0.3)[::-1], w=field[0], colour=dark))
    return q


key_motion = dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch DSG1079 under the key", 0.2))
MILKY = "milky plastic (unlit: clear grey-white)"
KEY = dict(  # part id: name, part number, drawing ids, height of the top edges, height of the middle, light, black field, spare picture seen, words
    key_quantize=("QUANTIZE key (Button/BT)", "DAC2811", "quantize", 1.84, 2.55, "#ff5a55", (16.65, 5.65)),
    key_auto=("AUTO key (Button/AT)", "DAC2813", "auto", 1.88, 2.55, "#ff5a55", (11.6, 5.65)),
    key_isolate=(
        "Isolate key ISOLATOR, CUT/ADD, TRANS/ROLL, GATE/DRIVE (Button/ISO)",
        "DAC2817",
        "isolator",
        2.52,
        3.30,
        "#e8a83a",
        (11.5, 5.65),
    ),
    key_source=("FX SOURCE key INPUT, X-PAD (Button/SLT)", "DAC2815", "input", 2.80, 3.30, "#eedc80", None),
    key_pad=("Pad key KICK, SNARE, CLAP, HI HAT (Button/RBN)", "DAC2819", "kick", 1.92, 2.40, "#c8f050", (11.55, 5.7)),
    key_roll=("ROLL key (Button/RBN)", "DAC2819", "roll", 1.92, 2.40, "#c8f050", None),
    key_overdub=("OVERDUB key (Button/SDL)", "DAC2820", "overdub", 1.92, 2.40, "#dcf77e", None),
    key_bank=("BANK key (Button/SFT)", "DAC2867", "bank", 1.92, 2.40, "#141416", None),
)
for pid, (name, number, k, side_h, h, lit, field) in KEY.items():
    o, b, t = (PAN[i] for i in KEYS[k])
    n = f"{KEYS[k][0]}, {KEYS[k][1]}, {KEYS[k][2]}"
    dull = pid == "key_bank"
    P.part(
        pid,
        name,
        "button",
        dict(
            w=drw(b["w"], "M9", f"{KEYS[k][1]}.w", 0.06),
            d=drw(b["h"], "M9", f"{KEYS[k][1]}.h", 0.06),
            h=photo(h, "PIC2", "middle of the top over the glossy plates, solved photos 1, 2, 5", 0.15),
        ),
        look=dict(type="button", style="lit key", light=None if dull else lit),
        dims=dict(
            opening_w=drw(o["w"], "M9", f"{KEYS[k][0]}.w", 0.06),
            opening_d=drw(o["h"], "M9", f"{KEYS[k][0]}.h", 0.06),
            opening_r=1.04,
            top_w=drw(t["w"], "M9", f"{KEYS[k][2]}.w", 0.06),
            top_d=drw(t["h"], "M9", f"{KEYS[k][2]}.h", 0.06),
            top_edge_h=drw(side_h, "S72", "long top edges over the plates", 0.15),
            **(
                {}
                if not field
                else dict(
                    black_field_w=photo(field[0], "PIC1", "flattened photo", 0.2),
                    black_field_d=photo(field[1], "PIC1", "flattened photo", 0.2),
                )
            ),
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="M9+S72+PIC2",
            tol=0.12,
            base="top of the glossy plates; the body goes on 2.6 mm below",
            solids=key((b["w"], b["h"]), (t["w"], t["h"]), side_h, h, "#141416" if dull else lit, field, 0.0 if dull else 0.9),
        ),
        material="plastic, black" if dull else MILKY,
        colour="#141416" if dull else "#cfd2c6",
        finish="satin black" if dull else "satin, the light fills the whole body; brightest at the edges",
        light=(
            None
            if dull
            else dict(
                colour=lit,
                where=(
                    "whole body; words see-through in the black field"
                    if field
                    else ("whole body, black letters" if pid != "key_overdub" else "whole body, no word")
                ),
            )
        ),
        detail=[
            "Sides lean in from the opening to the top edge; the top is a flat arc from the rear to the front, straight along x.",
            "Edges rounded by about 0.3 mm.",
        ]
        + (["Black print on the top leaves a lit rim of about 0.5 mm; its corners are square."] if field else []),
        motion=key_motion,
        maker_part=number,
        mount="moulded in one piece with a spring frame that is screwed under the case",
        refs=[
            ("M9", "opening, body and top edge"),
            ("PIC2", "lit key from the side"),
            ("S74", "the moulding with its spring frame"),
            (
                (
                    "BXPAD"
                    if "pad" in pid or pid in ("key_roll", "key_overdub", "key_bank")
                    else "BQ" if pid in ("key_quantize", "key_auto") else "BISO"
                ),
                "key from close by",
            ),
            ("OFF", "key switched off"),
        ],
        build=["Pull the side outline (arc at the top) along x and cut it with the front outline.", "Round the edges by 0.3 mm."]
        + (["Lay the black field on the top, letters see-through."] if field else []),
        unknown=["shape of the spring frame below the panel"],
    )
o, b, t = (PAN[i] for i in KEYS["nudge"])
P.part(
    "key_nudge",
    "NUDGE rocker key - / + (Button/ADJ)",
    "button",
    dict(
        w=drw(b["w"], "M9", "F155.w", 0.06),
        d=drw(b["h"], "M9", "F155.h", 0.06),
        h=photo(2.85, "PIC2", "outer thirds over the glossy plates", 0.2),
    ),
    look=dict(type="button", style="rocker"),
    dims=dict(
        opening_w=drw(o["w"], "M9", "F154.w", 0.06),
        opening_d=drw(o["h"], "M9", "F154.h", 0.06),
        top_w=drw(t["w"], "M9", "F156.w", 0.06),
        top_d=drw(t["h"], "M9", "F156.h", 0.06),
        valley_w=photo(3.0, "PIC1", "gap between the two halves", 0.3),
        valley_depth=photo(1.9, "PIC2", "gap between the two halves", 0.3),
        dot_dia=photo(0.8, "PIC1", "raised dot beside each sign", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9+S72+PIC2",
        tol=0.2,
        base="top of the glossy plates; the body goes on 2.6 mm below",
        solids=key((b["w"], b["h"]), (t["w"], t["h"]), 2.2, 2.85, "#0d0d0f", None, 0.0)
        + [
            dict(pts=[[-1.9, 4], [-1.5, 2.6], [-1.1, 0.95], [1.1, 0.95], [1.5, 2.6], [1.9, 4]], d=12, cut=True),
            dict(cyl=[0.8, 0.35], at=[round(127.07 - 135.06, 2), 0, 2.72], colour="#0d0d0f"),
            dict(cyl=[0.8, 0.35], at=[round(143.05 - 135.06, 2), 0, 2.72], colour="#0d0d0f"),
        ],
    ),
    material="plastic",
    colour="#0d0d0f",
    finish="glossy black, white signs",
    detail=[
        "One key with two halves and a deep valley between them.",
        "Minus on the left half, plus on the right half; a small raised dot near each outer end.",
    ],
    motion=dict(kind="tilt", axis="y", range_deg=est(3, "rocker over two tact switches", 1.5)),
    maker_part="DAC2812",
    mount="spring frame screwed under the case",
    refs=[("M9", "opening, body and top"), ("BQ", "key from close by"), ("PIC2", "valley"), ("S74", "the moulding, number 30")],
    build=[
        "Body like the other keys.",
        "Cut the valley: 2.2 mm wide at the floor, 3 mm at the top, floor 0.95 mm over the plate.",
        "Add the two dots.",
    ],
)
P.part(
    "key_tap",
    "TAP key (Button/TAP)",
    "button",
    dict(dia=drw(12.56, "M9", "F145.w", 0.06), h=photo(2.46, "PIC2", "middle of the dome over the glossy plates", 0.15)),
    look=dict(type="button", style="round dome"),
    dims=dict(opening_dia=drw(13.55, "M9", "hole in the plate", 0.06), top_edge_dia=drw(11.33, "M9", "F147.w", 0.06)),
    profile=dict(
        kind="revolve",
        c="drw",
        src="M9+S72+PIC2",
        tol=0.12,
        base="top of the glossy plates; the body goes on 2.6 mm below",
        rz=[[0, -2.6], [6.28, -2.6], [6.28, 0.80], [6.01, 1.0], [5.665, 1.36], [4.6, 1.83], [3.1, 2.21], [1.5, 2.41], [0, 2.46]],
    ),
    material="plastic",
    colour="#0f0f11",
    finish="satin black, white word",
    detail=["Shallow dome, edge with a narrow step."],
    motion=key_motion,
    maker_part="DAC2814",
    mount="spring frame screwed under the case",
    refs=[("M9", "hole and circles"), ("BQ", "key from close by"), ("PIC2", "dome"), ("S74", "the moulding, number 32")],
    build=["Revolve the outline.", "White word on the dome."],
)
P.part(
    "key_hold",
    "HOLD (MUTE) key (Button/HLD)",
    "button",
    dict(dia=drw(12.57, "M9", "F189.w", 0.06), h=photo(2.40, "PIC2", "middle of the dome over the glossy plates", 0.15)),
    look=dict(type="button", style="round dome, lit ring", light="#b4ea2e"),
    dims=dict(
        opening_dia=drw(13.59, "M9", "F124.w", 0.06),
        top_edge_dia=drw(11.32, "M9", "F190.w", 0.06),
        black_disc_dia=photo(10.45, "PIC1", "flattened photo", 0.2),
    ),
    profile=dict(
        kind="turned",
        c="drw",
        src="M9+S72+PIC2",
        tol=0.12,
        base="top of the glossy plates; the body goes on 2.6 mm below",
        solids=[
            dict(
                rz=[[0, -2.6], [6.28, -2.6], [6.28, 0.80], [6.01, 1.0], [5.665, 1.36], [5.225, 1.60], [0, 1.60]],
                colour="#b4ea2e",
                glow=1.0,
            ),
            dict(rz=[[0, 1.5], [5.225, 1.5], [5.225, 1.62], [4.6, 1.80], [3.1, 2.16], [1.5, 2.35], [0, 2.40]], colour="#0d0d0f"),
        ],
    ),
    material=MILKY,
    colour="#cfd2c6",
    finish="satin; black disc printed on the dome, lit ring round it",
    light=dict(colour="#b4ea2e", where="ring round the black disc, word HOLD"),
    detail=["Same shape as the TAP key, milky, with a black disc of 10.45 mm and the lit word."],
    motion=key_motion,
    maker_part="DAC2821",
    mount="spring frame screwed under the case",
    refs=[("M9", "hole and circles"), ("BXPAD", "key from close by"), ("PIC1", "lit ring"), ("S74", "the moulding, number 37")],
    build=["Revolve the outline.", "Black disc on the dome, word see-through."],
)
# 3f. switches, lever, lamps, X-Pad, meters, display
P.part(
    "cap_setting",
    "SETTING switch cap (Cap/SSW)",
    "switch",
    dict(
        w=photo(8.63, "PIC2", "foot, triangulated on photos 1, 2, 5", 0.3),
        d=photo(5.15, "PIC2", "foot, triangulated on photos 1, 2, 5", 0.3),
        h=photo(4.0, "PIC2", "ridge over the glossy plates", 0.2),
    ),
    look=dict(type="switch", style="slide, ridge"),
    dims=dict(
        ridge_w=photo(2.84, "PIC2", "flat top", 0.25),
        ridge_d=photo(4.55, "PIC2", "flat top", 0.25),
        slot_w=photo(0.55, "PIC1", "slot in the ridge", 0.15),
        slot_d=photo(3.7, "PIC1", "slot in the ridge", 0.3),
        travel=drw(2.46, "M9", "F224 to F238, the manual draws both positions", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="PIC2+PIC4+M9",
        tol=0.3,
        base="top of the glossy plates; x = 0 is the middle of the ridge",
        solids=[
            dict(
                pts=[
                    [-4.32, -2.6],
                    [-4.32, 0.35],
                    [-3.6, 1.0],
                    [-2.6, 2.1],
                    [-1.75, 3.4],
                    [-1.42, 4.0],
                    [1.42, 4.0],
                    [1.75, 3.4],
                    [2.6, 2.1],
                    [3.6, 1.0],
                    [4.32, 0.35],
                    [4.32, -2.6],
                ],
                d=12,
                within=dict(
                    side=[
                        [-2.62, -2.6],
                        [-2.58, 0.4],
                        [-2.28, 3.6],
                        [-2.05, 3.95],
                        [2.05, 4.05],
                        [2.30, 3.7],
                        [2.55, 0.4],
                        [2.62, -2.6],
                    ],
                    w=20,
                ),
                round=0.18,
            ),
            dict(box=[0.55, 3.7, 3], at=[-0.06, 0, 3.4], cut=True),
            dict(box=[13.0, 7.6, 0.5], at=[0.6, 0, -3.2]),
        ],
    ),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black",
    detail=[
        "A ridge across the slide direction with hollow flanks to the left and right, one narrow slot in its top.",
        "Drawn at DEFAULT (left); USER is 2.46 mm further right.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=drw(2.46, "M9", "both positions drawn in the manual", 0.2)),
    maker_part="DAC2805",
    mount="pushed on the slide switch of the board SSWB (DWX3320)",
    refs=[("M9", "both positions"), ("BUSER", "cap at USER from close by"), ("PIC4", "side profile"), ("PIC2", "shape")],
    build=[
        "Pull the front outline along y and cut it with the side outline.",
        "Round the edges by 0.2 mm, cut the slot.",
        "Add the cover plate that closes the slot in the floor.",
    ],
)
P.part(
    "cap_release",
    "RELEASE FX selector cap (Cap/MIC)",
    "switch",
    dict(
        w=photo(5.15, "PIC1", "top, triangulated", 0.25),
        d=photo(6.5, "PIC1", "top, triangulated", 0.25),
        h=photo(1.9, "PIC4", "top over the sunk field round it", 0.2),
    ),
    look=dict(type="switch", style="slide, block"),
    dims=dict(
        slot_w=photo(1.0, "PIC1", "slot in the top", 0.1),
        slot_d=photo(4.9, "PIC1", "slot in the top", 0.2),
        foot_w=drw(6.0, "M9", "F217.w", 0.1),
        foot_d=drw(7.3, "M9", "F217.h", 0.1),
        travel=est(2.0, "three positions of a small slide switch, the well leaves 2.8 mm to each side", 0.7),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="PIC1+PIC4+M9",
        tol=0.3,
        base="top of the glossy plates (the field lies 1.8 mm lower here)",
        solids=[
            dict(inset=[[0.0, -5.6], [0.10, -3.0], [0.36, -0.35], [0.62, 0.08]], w=6.0, d=7.3, r=0.9),
            dict(box=[1.0, 4.9, 3], at=[0.06, 0, -0.75], cut=True),
            dict(box=[17.0, 10.4, 0.5], at=[0, 0, -6.1]),
        ],
    ),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black",
    detail=["Block with rounded corners and one slot along the panel; three positions, drawn in the middle (ECHO)."],
    motion=dict(kind="slide", axis="x", positions=3, travel_mm=est(4.0, "left VINYL BRAKE, middle ECHO, right BACK SPIN", 1.0)),
    maker_part="DAC2773",
    mount="pushed on the slide switch of the board SSWB (DWX3320)",
    refs=[("M9", "plan"), ("BREL", "cap from close by"), ("PIC1", "top"), ("PIC4", "height")],
    build=[
        "Rounded block with leaning sides, edges rounded by 0.4 mm.",
        "Cut the slot.",
        "Add the cover plate that closes the well below.",
    ],
)
stadium = lambda w, d, n=8: rr(-w / 2, -d / 2, w / 2, d / 2, min(d / 2 - 0.01, 2.17), n)
P.part(
    "lever",
    "RELEASE FX lever (Lever)",
    "lever",
    dict(
        w=drw(15.17, "M9", "F6.w", 0.1),
        d=photo(7.0, "PIC4", "blade at the level of the plates", 0.3),
        h=photo(11.4, "PIC4", "top over the glossy plates", 0.25),
    ),
    look=dict(type="paddle_lever"),
    dims=dict(
        top_w=drw(14.42, "M9", "F460 to F468", 0.1),
        top_d=photo(5.2, "PIC4", "flat top", 0.3),
        foot_w=drw(16.0, "M9", "F71.w", 0.1),
        foot_d=drw(12.68, "M9", "F71.h", 0.1),
        rear_lean_deg=photo(8.0, "PIC4", "rear face against the panel normal", 1.0),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="PIC4+M9",
        tol=0.3,
        base="top of the glossy plates; y = 0 is 80.3 mm along the panel",
        solids=[
            dict(
                side=[
                    [-5.0, -7.0],
                    [-4.45, -2.7],
                    [-3.75, 3.4],
                    [-3.05, 9.3],
                    [-2.7, 10.9],
                    [-2.1, 11.35],
                    [1.75, 11.0],
                    [2.35, 10.55],
                    [2.46, 6.0],
                    [2.35, 2.0],
                    [2.42, -0.6],
                    [2.8, -2.2],
                    [3.6, -3.3],
                    [4.8, -4.0],
                    [6.08, -4.4],
                    [6.08, -7.0],
                ],
                w=18,
                within=dict(
                    pts=[
                        [-8.0, -7.0],
                        [-8.0, -4.6],
                        [-7.7, -3.0],
                        [-7.58, 0.0],
                        [-7.35, 9.6],
                        [-7.0, 10.9],
                        [-6.2, 11.6],
                        [6.2, 11.6],
                        [7.0, 10.9],
                        [7.35, 9.6],
                        [7.58, 0.0],
                        [7.7, -3.0],
                        [8.0, -4.6],
                        [8.0, -7.0],
                    ],
                    d=30,
                ),
                round=0.5,
            ),
        ],
    ),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black; corners of the blade rounded, radius about 2.2 seen from above",
    detail=[
        "A blade across the unit: front face nearly square to the panel, rear face leans forward by about 8 degrees; the foot flares out to the front in a hollow curve.",
        "Drawn at rest (pushed away from the player); it is pulled toward the player and springs back.",
    ],
    motion=dict(
        kind="tilt", axis="x", range_deg=est(25, "the well leaves about 3 mm in front of the foot", 8), spring_return=True
    ),
    maker_part="DAC2804",
    mount="turns on two pins in the holder DNK6025, springs DBH1790 and DBH1791",
    refs=[("M9", "plan"), ("PIC4", "side profile"), ("BREL", "shape from close by"), ("S74", "lever with its pins from below")],
    build=[
        "Pull the side outline along x, cut it with the front outline.",
        "Round the four upright edges of the blade by 2.2 mm, all other edges by 0.5 mm.",
    ],
    unknown=["exact angle of travel"],
)
P.part(
    "light_bar",
    "Red light bar beside the lever (Lens/LVR)",
    "lens",
    dict(
        w=drw(1.70, "M9", "F36.w", 0.05), d=drw(21.0, "M9", "F36.h", 0.05), h=est(0.05, "flush with the sunk field round it", 0.2)
    ),
    look=dict(type="lamp", color="#f8442f", light="#f8442f"),
    dims=dict(bright_core_w=drw(1.10, "M9", "F495 to F492", 0.05)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9",
        tol=0.1,
        base="top of the glossy plates; the bar follows the curve of the field",
        solids=[
            dict(
                side=[[round(s - 78.305, 3), round(field_h(s) + 0.05, 3)] for s in [67.80 + i * 21.01 / 12 for i in range(13)]]
                + [[10.505, -5.5], [-10.505, -5.5]],
                w=1.70,
                round=0.12,
                colour="#f8442f",
                glow=1.6,
            )
        ],
    ),
    material="milky plastic",
    colour="#dcdcd4",
    finish="satin, lit red over its whole length by the lever's position",
    light=dict(colour="#f8442f", where="whole bar, grows with the pull of the lever"),
    detail=["Unlit it is a clear grey-white strip."],
    maker_part="DNK6035",
    mount="from below into the case",
    refs=[("M9", "outline"), ("BREL", "unlit"), ("PIC1", "lit"), ("S74", "the bar on its own, number 40")],
    build=["Pull the curve of the field up by 0.05 mm, 1.7 mm wide, ends rounded by 0.6 mm."],
)
film_corner = rr(-34.905, -8.90, 34.905, 8.90, 4.43)
P.part(
    "xpad_film",
    "X-Pad, touch strip (Sheet/CDC)",
    "panel",
    dict(
        w=drw(69.81, "M9", "F1784.w", 0.05),
        d=drw(17.80, "M9", "F1784.h", 0.05),
        h=est(0.05, "printed film on the board, lies 1.1 mm under the plates", 0.05),
    ),
    look=dict(type="touch_strip", color="#1a1a1c", light="#eef4ff"),
    dims=dict(
        corner_r=drw(4.43, "M9", "F1784.r", 0.1),
        depth_under_plates=drw(1.1, "S72", "film under the top of the plates", 0.2),
        dot_columns=39,
        dot_rows=9,
        dot_pitch_x=drw(1.708, "M9", "dots", 0.01),
        dot_pitch_y=drw(1.5, "M9", "dots", 0.01),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9+S72",
        tol=0.15,
        base="top of the glossy plates (the film lies 1.1 mm lower)",
        solids=[dict(xy=film_corner, h=0.2, at=[0, 0, -1.3])],
    ),
    material="polyester film",
    colour="#161618",
    finish="satin, slightly smoked; dots shine through",
    light=dict(colour="#eef4ff", where="351 round dots, five groups of 7 columns with a dim column of 0.5 mm dots between them"),
    detail=["Dots grow to the middle of each group: 0.5 to 1.2 mm (sizes in the prints).", "Off: dots dull grey."],
    maker_part="DEC3396",
    mount="glued on the frame of the case, sensor board DWX3316 and five lenses DNK6028 below",
    refs=[("M9", "outline and dots"), ("BXPAD", "from close by"), ("PIC1", "lit"), ("S72", "the film on its own, number 10")],
    build=["Film 0.2 mm with round corners.", "Dots see-through, white light from below, brightest in the middle of each group."],
)
cells = lambda: [[(43.24 + 5.5 * i + 1.5 * a, 23.03 + 1.5 * b) for a in range(3) for b in range(2)] for i in range(11)]
METER_COLOUR = ["#d0fa40"] * 6 + ["#ffd528"] * 4 + ["#ff4a40"]
P.part(
    "level_meter",
    "Level meter, 11 steps of 3 x 2 squares",
    "display",
    dict(
        w=drw(59.0, "M9", "43.24 to 102.24", 0.05),
        d=drw(2.5, "M9", "23.03 to 25.53", 0.05),
        h=est(0.05, "clear windows in the black print of the face plate, flush", 0.05),
    ),
    look=dict(
        type="led_meter",
        leds=dict(
            count=11,
            pitch=5.5,
            runs="along x, level grows to the right",
            first_x_from_middle=-28.0,
            cells="3 x 2 squares of 1.0 mm, pitch 1.5",
            colors=METER_COLOUR,
        ),
    ),
    dims=dict(
        square=drw(1.0, "M9", "F1189.w", 0.03),
        square_pitch=drw(1.5, "M9", "F1189 to F1190", 0.02),
        step_pitch=drw(5.5, "M9", "F1190 to F1196", 0.02),
        steps=11,
        seen_depth=photo(0.14, "PIC2", "squares seem to lie that far under the top", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9",
        tol=0.05,
        base="top of the glossy plate",
        solids=[
            dict(
                box=[1.0, 1.0, 0.05],
                at=[round(x + 0.5 - 72.74, 3), round(s + 0.5 - 24.28, 3), 0],
                colour=METER_COLOUR[i],
                glow=1.3,
            )
            for i, L in enumerate(cells())
            for x, s in L
        ],
    ),
    material="light from LEDs behind clear windows of the face plate",
    colour="#3a3a3c",
    finish="unlit: dark grey squares behind gloss",
    light=dict(colour="#d0fa40", where="steps 1 to 6 green #d0fa40, 7 to 10 yellow #ffd528, 11 red #ff4a40"),
    detail=["Marks under the steps: -15 -9 -6 -3 -1 0 1 3 5 9 OVER (dB)."],
    mount="LEDs on the board PNCE (DWX3317) below openings of the case",
    refs=[("M9", "squares"), ("PIC1", "all steps lit"), ("OFF", "unlit"), ("S72", "openings of the case under the plate")],
    build=["66 squares of 1 mm as windows in the black print, light from below."],
)
SEGMENTS = {f"F{n}" for n in range(1255, 1276)}
LIT = {"F1256", "F1267", "F1263", "F1257", "F1273", "F1261", "F1258", "F1262", "F1255", "F1272", "F1259", "F1265", "F1271"}  # 120
P.part(
    "bpm_display",
    "BPM display, three red digits",
    "display",
    dict(
        w=drw(20.30, "M9", "F1266 to F1255", 0.05),
        d=drw(8.0, "M9", "F1264 to F1260", 0.05),
        h=est(0.05, "seen through the black face plate, flush", 0.05),
    ),
    look=dict(type="display", style="7-segment", digits=3, color="#ff3a45"),
    dims=dict(
        digit_pitch=drw(7.5, "M9", "F1256 to F1257", 0.02),
        segment_w=drw(1.0, "M9", "F1258.h", 0.03),
        slant_deg=drw(10, "M9", "lean of the upright bars", 1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9",
        tol=0.05,
        base="top of the glossy plate; digits show 120 as on the maker photos",
        solids=[
            dict(
                xy=[[round(a - 159.80, 3), round(b - 31.31, 3)] for a, b in line(i)],
                h=0.04,
                colour="#ff3a45" if i in LIT else "#1c0d0f",
                glow=1.5 if i in LIT else 0.0,
            )
            for i in sorted(SEGMENTS)
        ],
    ),
    material="7-segment LED module behind the tinted face plate",
    colour="#160c0d",
    finish="black gloss; unlit bars can not be seen",
    light=dict(colour="#ff3a45", where="bars of the digits"),
    detail=["Bars have pointed ends and lean by 10 degrees."],
    mount="board 7SEG (DWX3323) in the holder DNK6049 under the plate",
    refs=[("M9", "bars"), ("BQ", "lit digits from close by"), ("PIC1", "lit digits 120"), ("S74", "module, numbers 7 and 25")],
    build=["21 bars as windows, red light; only lit bars are visible."],
)
# 3g. rear: own axes of a rear piece: x to the right as you look at the rear wall, y down, height out of the wall
PANEL_Y = 6.35  # plan y of the face of the socket panel
RXC, RZC = 166.95, 17.90
rv = lambda points, x=RXC, z=RZC: [[round(-(a - x), 3), round(-(b - z), 3)] for a, b in points]
JACKS = {"output_r": 170.06, "output_l": 151.03, "input_r": 70.92, "input_l": 51.90}
RCAS = {"output_r": 133.00, "output_l": 118.99, "input_r": 102.97, "input_l": 88.95}
clip = lambda q, half: [[max(-half, min(half, a)), b] for a, b in q]
jack_hole = lambda x: [[x + a, 18.78 + b] for a, b in clip(disc(0, 0, 14.1, 48), 6.55)]
usb_hole = [[239.0, 11.9], [239.0, 21.2], [240.9, 23.1], [247.4, 23.1], [249.3, 21.2], [249.3, 11.9]]
rear_openings = (
    [jack_hole(x) for x in JACKS.values()]
    + [disc(x, 18.78, 11.5, 48) for x in RCAS.values()]
    + [
        rr(284.15 - 4.505, 17.74 - 4.455, 284.15 + 4.505, 17.74 + 4.455, 0.2),
        rr(264.12 - 3.255, 17.39 - 2.505, 264.12 + 3.255, 17.39 + 2.505, 0.2),
        rr(224.04 - 3.255, 17.41 - 2.505, 224.04 + 3.255, 17.41 + 2.505, 0.2),
        usb_hole,
        disc(244.16, 25.98, 5.0, 32),
    ]
)
P.part(
    "rear_panel",
    "Rear panel with the prints (Rear Panel)",
    "panel",
    dict(
        w=drw(283.39, "M7", "F321.w", 0.15),
        hgt=drw(24.4, "M7", "F321 less the light strip below", 0.3),
        h=est(0.6, "printed sheet on the steel wall, together 1.35 mm in the exploded view", 0.2),
    ),
    look=dict(type="panel"),
    dims=dict(
        corner_r=drw(1.42, "M7", "F321.r", 0.1),
        jack_hole_w=drw(13.1, "S70", "hole with two flats", 0.4),
        jack_hole_h=drw(14.1, "S70", "hole with two flats", 0.4),
        rca_hole_dia=drw(11.5, "S70", "round hole", 0.4),
    ),
    profile=dict(
        kind="outline",
        c="drw",
        src="M7+S70+REAR",
        tol=0.3,
        base="face of the steel wall behind it; x to the right as you look at the rear, y down",
        solids=[dict(xy=rv(rr(25.26, 5.70, 308.64, 30.10, 1.42)), holes=[rv(q) for q in rear_openings], h=0.6)],
    ),
    material="sheet, painted black and printed white",
    colour="#1b1b1d",
    finish="satin black, fine grain",
    detail=[
        "Upright, 3 mm (top) to 7 mm (bottom) deep in the rear wall of the case.",
        "Under its lower edge a light strip of the steel base shows, 1.6 mm high.",
    ],
    maker_part="DAH2891",
    mount="held by the socket nuts and screws; tabs at its upper edge reach behind the case",
    refs=[
        ("M7", "outline and openings"),
        ("REAR", "face and prints"),
        ("S70", "the sheet on its own, number 10"),
        ("BBACK", "face"),
    ],
    build=["Cut the sheet with its openings.", "White prints."],
    unknown=["tabs above the visible field"],
)
P.part(
    "jack_635",
    "6.3 mm phone socket",
    "socket",
    dict(
        dia=photo(11.9, "REAR", "black threaded barrel M12", 0.3), h=drw(8.25, "S70", "end of the barrel before the panel", 0.8)
    ),
    look=dict(type="socket", style="jack_635"),
    dims=dict(hole_dia=photo(6.4, "REAR", "hole in the brass ring", 0.2), ring_dia=photo(9.1, "REAR", "brass ring", 0.3)),
    profile=dict(
        kind="turned",
        c="photo",
        src="REAR+S70",
        tol=0.4,
        base="face of the rear panel",
        solids=[
            dict(rz=[[4.55, -3], [5.95, -3], [5.95, 7.6], [5.6, 8.0], [4.55, 8.0], [4.55, -3]], colour="#1c1c1e"),
            dict(
                rz=[[3.2, -3], [4.6, -3], [4.6, 7.9], [4.2, 8.25], [3.5, 8.1], [3.2, 7.6], [3.2, -3]],
                colour="#c9a24a",
                metal=True,
            ),
            dict(cyl=[6.6, 0.4], at=[0, 0, -3.2], colour="#050506"),
        ],
    ),
    material="black plastic barrel, gold plated ring",
    colour="#1c1c1e",
    finish="barrel satin with fine thread, ring polished gold",
    detail=["Barrel M12 with thread, gold ring at the mouth."],
    standard="jack-635",
    mount="on the main board, nut M12 outside",
    refs=[("M7", "places"), ("REAR", "front view"), ("S70", "socket on the board"), ("STAND", "real rear")],
    build=["Turn the barrel, thread as fine rings.", "Gold ring with a round lip, dark hole."],
)
P.part(
    "jack_washer",
    "Washer behind the socket nut",
    "other",
    dict(
        dia=photo(16.6, "REAR", "dark disc behind the nut", 0.5),
        hole_dia=est(12.2, "goes over the M12 thread", 0.3),
        h=est(0.6, "thin washer in the exploded view", 0.3),
    ),
    look=dict(type="washer"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="REAR",
        tol=0.4,
        base="face of the rear panel",
        rz=[[6.1, 0], [8.3, 0], [8.3, 0.6], [6.1, 0.6], [6.1, 0]],
    ),
    material="black fibre or painted steel",
    colour="#121214",
    finish="satin black",
    maker_part="DEC2920",
    mount="over the barrel, under the nut",
    refs=[("S70", "number 18"), ("REAR", "dark disc round the nut")],
    build=["Flat ring."],
)
HEX = [
    [
        round(14.1 / math.sqrt(3) * math.sin(math.radians(60 * i + 8)), 3),
        round(-14.1 / math.sqrt(3) * math.cos(math.radians(60 * i + 8)), 3),
    ]
    for i in range(6)
]
P.part(
    "jack_nut",
    "Hexagon nut M12 of the phone socket",
    "other",
    dict(
        w=photo(14.1, "PIC3", "across the flats", 0.2),
        d=photo(16.3, "PIC3", "across the corners", 0.2),
        h=est(2.4, "seen from the side in the exploded view", 0.5),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="PIC3+REAR",
        tol=0.3,
        base="outer face of the washer",
        solids=[
            dict(
                xy=HEX,
                holes=[disc(0, 0, 12.0, 48)],
                h=2.4,
                within=dict(rz=[[0, -1], [8.5, -1], [8.5, 1.9], [7.3, 2.5], [0, 2.5]]),
            )
        ],
    ),
    material="steel, nickel plated",
    colour="#b9b6ae",
    finish="polished metal, slightly warm",
    detail=["Outer corners chamfered."],
    maker_part="NKX2FNI",
    mount="M12 thread",
    refs=[("S70", "number 19"), ("REAR", "four nuts, each turned a little differently"), ("PIC3", "size")],
    build=["Hexagon 14.1 mm across the flats, hole 12 mm, corners chamfered."],
)
for col, code, side in (("red", "#c8322c", "R"), ("white", "#e8e4d8", "L")):
    P.part(
        f"rca_{col}",
        f"RCA socket {side}, {col} insert",
        "socket",
        dict(
            dia=drw(10.0, "M7", "outer circle of the socket", 0.15), h=drw(7.25, "S70", "end of the shell before the panel", 0.8)
        ),
        look=dict(type="socket", style=f"rca {col}"),
        dims=dict(
            shell_dia=drw(8.9, "M7", "second circle", 0.15),
            insert_dia=photo(6.0, "REAR", "coloured insert", 0.2),
            hole_dia=photo(3.4, "REAR", "hole for the pin", 0.2),
        ),
        profile=dict(
            kind="turned",
            c="drw",
            src="M7+REAR+S70",
            tol=0.3,
            base="face of the rear panel",
            solids=[
                dict(rz=[[1.7, -2], [3.0, -2], [3.0, 6.6], [2.7, 6.95], [1.9, 6.75], [1.7, 6.4], [1.7, -2]], colour=code),
                dict(
                    rz=[[3.0, -2], [4.15, -2], [4.15, 6.4], [3.85, 7.1], [3.45, 7.25], [3.0, 6.9], [3.0, -2]],
                    colour="#c4c2bc",
                    metal=True,
                ),
                dict(rz=[[4.2, -2], [5.0, -2], [5.0, 1.2], [4.2, 1.2], [4.2, -2]], colour="#c4c2bc", metal=True),
                dict(cyl=[11.2, 0.4], at=[0, 0, -1.4], colour="#121214"),
                dict(cyl=[3.6, 0.3], at=[0, 0, -1.0], colour="#050506"),
            ],
        ),
        material="nickel plated shell, coloured plastic insert",
        colour=code,
        finish="shell polished, insert matt",
        detail=["Stands in a round hole of 11.5 mm with a dark gap round it."],
        standard="rca-socket",
        maker_part="AKB7181",
        mount="two sockets in one block, each pair held by one screw between them",
        refs=[("M7", "places and circles"), ("REAR", "front view"), ("S70", "blocks on the board")],
        build=["Turn shell and insert.", "Thin ring at the foot, dark gap round it."],
        **({} if col == "red" else dict(same_as="rca_red")),
    )
P.part(
    "dc_jack",
    "DC IN socket, 5 V, centre plus",
    "socket",
    dict(
        w=drw(9.01, "M7", "opening", 0.15),
        hgt=drw(8.91, "M7", "opening", 0.15),
        h=est(0.2, "face of the socket about level with the panel", 0.4),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        body_w=photo(8.0, "PIC3", "black body in the opening", 0.2),
        body_h=photo(8.3, "PIC3", "black body in the opening", 0.2),
        hole_dia=photo(4.4, "PIC3", "round hole", 0.2),
        pin_dia=est(1.65, "shared part dc-jack 4.0 x 1.7 mm", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="M7+PIC3+REAR",
        tol=0.3,
        base="face of the rear panel",
        solids=[
            dict(xy=rr(-4.0, -4.15, 4.0, 4.15, 0.3), holes=[disc(0, -1.04, 4.4, 40)], h=9.2, at=[0, 0, -9.0]),
            dict(cyl=[1.65, 8.0], at=[0, -1.04, -9.0], bevel=0.4, colour="#c4c2bc", metal=True),
            dict(box=[8, 8.3, 0.4], at=[0, 0, -9.4]),
        ],
    ),
    material="black plastic, metal pin",
    colour="#101012",
    finish="satin black",
    maker_part="DKN1523",
    mount="on the main board",
    detail=["Pin sits 1.04 mm above the middle of the square opening."],
    refs=[("M7", "place, opening and pin"), ("REAR", "front view"), ("PIC3", "sizes")],
    build=["Square body with a round hole and a pin."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=drw(9.06, "M7", "metal shell in the opening", 0.15),
        hgt=drw(8.39, "M7", "metal shell in the opening", 0.15),
        h=est(0.5, "shell a little out of the panel", 0.4),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        inner_w=drw(8.46, "M7", "inside of the shell", 0.15),
        inner_h=drw(7.77, "M7", "inside of the shell", 0.15),
        tongue_w=drw(5.61, "M7", "tongue", 0.15),
        tongue_h=drw(3.21, "M7", "tongue", 0.15),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M7+REAR",
        tol=0.2,
        base="face of the rear panel; y down",
        solids=[
            dict(
                xy=[[-2.9, -4.2], [2.9, -4.2], [4.53, -2.6], [4.53, 4.2], [-4.53, 4.2], [-4.53, -2.6]],
                holes=[[[-2.75, -3.88], [2.75, -3.88], [4.23, -2.45], [4.23, 3.88], [-4.23, 3.88], [-4.23, -2.45]]],
                h=12,
                at=[0, 0, -11.5],
                colour="#c4c2bc",
                metal=True,
            ),
            dict(box=[8.4, 7.7, 0.5], at=[0, 0, -11.4], colour="#0a0a0c"),
            dict(box=[5.61, 3.21, 9.5], at=[0, -0.2, -11.0], colour="#17171a"),
        ],
    ),
    material="nickel plated steel shell, black tongue",
    colour="#c4c2bc",
    finish="metal, bare",
    standard="usb-b-receptacle",
    maker_part="DKN1237",
    mount="on the main board, its tab screwed to the panel (M3 x 5) in a round boss above it",
    refs=[("M7", "place and outline"), ("REAR", "front view"), ("S70", "socket on the board")],
    build=["Shell with two cut upper corners, tongue in it."],
)
P.part(
    "slide_switch",
    "Slide switch ON / STANDBY and CONNECTION",
    "switch",
    dict(
        w=drw(6.51, "M7", "opening", 0.1),
        hgt=drw(5.01, "M7", "opening", 0.1),
        h=est(0.2, "actuator about level with the panel", 0.5),
    ),
    look=dict(type="switch", style="slide, flush"),
    dims=dict(
        actuator_w=drw(2.15, "M7", "drawn bar", 0.1),
        actuator_h=drw(3.0, "M7", "drawn bar", 0.1),
        knob_w=photo(3.6, "REAR", "ribbed black block with its flat part", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="M7+REAR",
        tol=0.3,
        base="face of the rear panel; drawn with the actuator at STANDBY (right as you look at the rear)",
        solids=[
            dict(box=[6.5, 5.0, 0.4], at=[0, 0, -2.4], colour="#c9c7bf", metal=True),
            dict(box=[3.7, 4.2, 1.5], at=[1.3, 0, -2.0], colour="#0c0c0e"),
        ]
        + [dict(box=[0.28, 4.0, 0.35], at=[round(1.2 + 0.52 * i, 2), 0, -0.55], colour="#1a1a1c") for i in range(4)],
    ),
    material="black plastic actuator in a steel frame",
    colour="#0c0c0e",
    finish="satin",
    detail=["Ribbed block slides in a small bright steel frame that lies about 2 mm deep."],
    motion=dict(
        kind="slide", axis="x", positions=2, travel_mm=est(2.6, "the block leaves about that much room in its opening", 0.8)
    ),
    maker_part="DSH1066",
    mount="on the main board",
    refs=[("M7", "opening and actuator"), ("REAR", "from the front"), ("S70", "switch on the board")],
    build=["Steel frame as the back of the opening, ribbed block in it."],
)
cross = [dict(box=[0.95, 3.6, 3], at=[0, 0, 0.75], cut=True), dict(box=[3.6, 0.95, 3], at=[0, 0, 0.75], cut=True)]
P.part(
    "screw_rear",
    "Black cross screw on the rear panel",
    "screw",
    dict(dia=drw(6.08, "M7", "F269.dia", 0.1), h=est(2.1, "round head of a 3 mm tapping screw", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(3.6, "REAR", "cross slot", 0.3), thread=3),
    profile=dict(
        kind="turned",
        c="drw",
        src="M7+REAR",
        tol=0.2,
        base="face of the rear panel",
        solids=[dict(rz=[[0, 0], [3.04, 0], [3.04, 0.55], [2.75, 1.25], [2.0, 1.85], [1.0, 2.08], [0, 2.1]])] + cross,
    ),
    material="steel, black chromate",
    colour="#26262a",
    finish="glossy black metal",
    detail=["Pan head with a cross slot (size 2)."],
    maker_part="BPZ30P120FTB, BBZ30P080FTB",
    refs=[("M7", "two of the four"), ("REAR", "all four"), ("S70", "numbers 21 and 23")],
    build=["Turn the head, cut the cross."],
)
P.part(
    "screw_usb",
    "Screw over the USB socket (M3 x 5)",
    "screw",
    dict(dia=photo(4.9, "REAR", "head", 0.3), h=est(1.2, "low head", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(2.2, "REAR", "cross slot", 0.3)),
    profile=dict(
        kind="turned",
        c="photo",
        src="REAR",
        tol=0.3,
        base="face of the rear panel",
        solids=[
            dict(rz=[[0, -0.6], [2.45, -0.6], [2.45, 0.1], [2.1, 0.5], [0, 0.6]]),
            dict(box=[0.7, 2.2, 3], at=[0, 0, 0.0], cut=True),
            dict(box=[2.2, 0.7, 3], at=[0, 0, 0.0], cut=True),
        ],
    ),
    material="steel, zinc plated dark",
    colour="#4a4a4e",
    finish="dull metal",
    maker_part="DBA1340",
    refs=[("REAR", "over the USB socket"), ("S70", "number 24")],
    build=["Low head with a cross slot."],
)
end_wall = lambda sgn: [
    [round(a, 3), round(b * sgn, 3)] for a, b in arc(0, 5.575, 5.175, 90, 270, 20) + arc(0, 5.575, 3.9, 270, 90, 20)
]
P.part(
    "cord_hook",
    "Cable hook for the AC adapter lead (Hook)",
    "other",
    dict(
        w=drw(10.36, "M7", "F2104.w", 0.1), hgt=drw(21.50, "M7", "F2104.h", 0.1), h=drw(12.85, "S70", "panel to outer face", 0.8)
    ),
    look=dict(type="hook"),
    dims=dict(
        hole_dia=photo(8.5, "REAR", "round opening with the screw at its bottom", 0.2),
        window_w=drw(5.86, "M7", "windows above and below", 0.1),
        window_h=drw(3.59, "M7", "windows above and below", 0.1),
        tube_dia=drw(10.4, "S70", "middle tube", 0.4),
        lip_depth=drw(6.7, "S70", "upper and lower lip toward the panel", 0.6),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M7+S70+REAR",
        tol=0.4,
        base="face of the rear panel; y down",
        solids=[
            dict(rz=[[4.25, 0], [5.17, 0], [5.17, 12.2], [4.25, 12.2], [4.25, 0]]),
            dict(cyl=[8.6, 1.2]),
            dict(
                xy=rr(-5.18, -10.75, 5.18, 10.75, 3.35, 8),
                holes=[disc(0, 0, 8.5, 48), rr(-2.93, -9.43, 2.93, -5.84, 1.2), rr(-2.93, 5.84, 2.93, 9.43, 1.2)],
                h=1.4,
                at=[0, 0, 11.45],
                round=0.25,
            ),
            dict(xy=end_wall(-1), h=6.0, at=[0, 0, 6.15]),
            dict(xy=end_wall(1), h=6.0, at=[0, 0, 6.15]),
            dict(cyl=[2.0, 2.0], at=[-6.6, 0, 0]),
            dict(cyl=[2.0, 2.0], at=[6.6, 0, 0]),
        ],
    ),
    material="plastic",
    colour="#121214",
    finish="satin black",
    detail=[
        "A tube with a flat face plate; the plate has one window above and one below the hole, its rounded ends bend back toward the panel as lips.",
        "The adapter lead is wound over the upper and under the lower lip.",
    ],
    maker_part="DNK6067",
    mount="one screw through the bottom of the tube, two locating pins",
    refs=[("M7", "face"), ("S70", "the hook on its own, number 9"), ("REARL", "from the side"), ("M10", "how the lead is laid")],
    build=[
        "Turn the tube, add the face plate with its three openings.",
        "Bend the ends of the plate back as lips.",
        "Round the edges by 0.3 mm.",
    ],
    unknown=["exact depth: the panel drawing of the manual shows it deeper"],
)
# 3h. right end: own axes: x to the right (= to the rear) as you look at the end, y down, height out of the wall
SDX, SDY, SDZ = 332.9, 80.55, 14.0
ev = lambda points: [[round(-(a - SDY), 3), round(-(b - SDZ), 3)] for a, b in points]
FRAME_OUT = [
    [59.89, 3.9],
    [59.89, 4.72],
    [62.40, 17.6],
    [63.4, 19.9],
    [65.3, 21.5],
    [67.2, 21.98],
    [94.0, 21.98],
    [96.0, 21.4],
    [97.8, 19.8],
    [98.9, 17.6],
    [100.93, 4.72],
    [100.93, 3.9],
]
FRAME_IN = [
    [61.98, 3.8],
    [61.98, 4.9],
    [64.0, 15.9],
    [64.9, 18.1],
    [66.2, 19.5],
    [68.0, 20.15],
    [93.3, 20.15],
    [95.0, 19.6],
    [96.4, 18.2],
    [97.1, 15.9],
    [98.96, 4.9],
    [98.96, 3.8],
]
P.part(
    "sd_panel",
    "Card slot panel on the right end (Panel/SD)",
    "panel",
    dict(
        w=photo(41.04, "PIC4", "frame at its lower edge", 0.3),
        hgt=photo(18.1, "PIC4", "lower edge to the top of the frame", 0.3),
        h=est(4.0, "frame 2 mm, panel behind it 2 mm", 1.0),
    ),
    look=dict(type="panel"),
    dims=dict(
        groove_w=photo(1.06, "PIC4", "gap to the case", 0.15),
        frame_w=photo(1.85, "PIC4", "face of the frame", 0.15),
        sunk=photo(1.9, "PIC4", "inner panel behind the frame", 0.5),
        slot_w=photo(24.96, "PIC4", "slot", 0.2),
        slot_h=photo(2.81, "PIC4", "slot", 0.15),
        bevel_w=photo(26.73, "PIC4", "bevel round the slot", 0.2),
        bevel_h=photo(4.72, "PIC4", "bevel round the slot", 0.2),
        dish_dia=photo(10.65, "PIC4", "finger dish over and under the slot", 0.3),
        lamp_ring_dia=photo(2.9, "PIC4", "ring round the lamp", 0.15),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="PIC4+S70",
        tol=0.3,
        base="4 mm behind the face of the frame; x to the rear, y down as you look at the end",
        solids=[
            dict(xy=ev(FRAME_OUT), holes=[ev(rr(69.38, 12.63, 94.34, 15.44)), ev(disc(66.0, 9.77, 2.2, 24))], h=1.2),
            dict(
                xy=ev(FRAME_OUT),
                holes=[ev(rr(68.95, 12.1, 94.85, 15.9, 0.5)), ev(disc(66.0, 9.77, 2.9, 24))],
                h=0.4,
                at=[0, 0, 1.2],
            ),
            dict(
                xy=ev(FRAME_OUT),
                holes=[ev(rr(68.6, 11.7, 95.2, 16.3, 0.8)), ev(disc(66.0, 9.77, 2.9, 24))],
                h=0.4,
                at=[0, 0, 1.6],
            ),
            dict(ball=23.2, at=[ev([[81.78, 14.0]])[0][0], ev([[81.78, 14.0]])[0][1], 0.7], cut=True),
            dict(xy=ev(FRAME_OUT), holes=[ev(FRAME_IN)], h=1.9, at=[0, 0, 2.0]),
        ],
    ),
    material="plastic",
    colour="#1c1c1e",
    finish="matt, a little smoother than the case",
    detail=[
        "Frame like an arch with leaning sides, inner panel 1.9 mm deeper.",
        "Slot with a bevel all round, a round finger dish above and below its middle.",
        "Moulded signs: letters SD to the rear of the middle, a card with an arrow to the front.",
    ],
    maker_part="DNK6046",
    mount="two screws to the base plate",
    refs=[
        ("PIC4", "straight on"),
        ("S70", "the panel on its own, number 12"),
        ("SDCUT", "from close by"),
        ("M12", "slot and signs"),
    ],
    build=["Extrude the arch, sink the inner panel by 1.9 mm.", "Cut slot, bevel and dish.", "Raise the signs by 0.2 mm."],
    unknown=["depth of the panel behind the wall"],
)
P.part(
    "sd_slot",
    "SD card connector behind the slot",
    "socket",
    dict(
        w=photo(24.96, "PIC4", "slot", 0.2),
        hgt=photo(2.81, "PIC4", "slot", 0.15),
        h=est(0.1, "mouth level with the inner panel", 0.3),
    ),
    look=dict(type="socket", style="sd_card"),
    profile=dict(
        kind="solids",
        c="photo",
        src="PIC4",
        tol=0.3,
        base="face of the inner panel",
        solids=[
            dict(
                xy=rr(-12.6, -1.5, 12.6, 1.5),
                holes=[rr(-12.1, -1.1, 12.1, 1.1)],
                h=9.0,
                at=[0, 0, -10.2],
                colour="#8f8f8d",
                metal=True,
            ),
            dict(box=[24.2, 2.2, 0.4], at=[0, 0, -10.2], colour="#060607"),
            dict(box=[23.6, 0.5, 8.0], at=[0, 0.8, -9.8], colour="#131315"),
        ],
    ),
    material="steel shell, black inside",
    colour="#0b0b0c",
    finish="dark",
    standard="sd-card-slot",
    mount="on the main board, shielded by the steel angle DNF1895",
    refs=[("PIC4", "mouth with contacts"), ("S70", "connector on the board"), ("SDCUT", "from close by")],
    build=["Shell of thin steel, black inside, gold contacts at the back."],
)
P.part(
    "sd_lamp",
    "Lamp beside the card slot (Lens/SD)",
    "lens",
    dict(dia=photo(2.1, "PIC4", "lens", 0.15), h=est(0.3, "slightly round end of the light guide", 0.2)),
    look=dict(type="lamp", color="#cfe23c"),
    profile=dict(
        kind="turned",
        c="photo",
        src="PIC4+PIC2",
        tol=0.2,
        base="face of the inner panel",
        solids=[dict(rz=[[0, -2], [1.05, -2], [1.05, 0.05], [0.7, 0.25], [0, 0.32]], colour="#cfe23c", glow=1.0)],
    ),
    material="clear plastic light guide",
    colour="#cfd2c8",
    finish="clear",
    light=dict(colour="#cfe23c", where="whole lens, yellow-green on maker photo 2"),
    maker_part="DNK6048",
    mount="from behind into the panel",
    refs=[("PIC4", "place and size"), ("S70", "the lens on its own, number 8"), ("PIC2", "lit")],
    build=["Pin of 2.1 mm with a round end in a ring of 2.9 mm."],
)

# 3i. underside: own axes: x from the middle of the width, y from 74 mm in plan toward the player
UX, UY = 166.8, 74.0
under = lambda points: [[round(a - UX, 3), round(b - UY, 3)] for a, b in points]


def bulged(x0, x1, a, b, r, R, m, n=20):
    left, right = x0 + R, x1 - R
    p, q = math.sqrt((R - r) ** 2 - (a + r - m) ** 2), math.sqrt((R - r) ** 2 - (b - r - m) ** 2)
    A, B = math.degrees(math.atan2(p, m - a - r)), math.degrees(math.atan2(q, m - b + r))
    return (
        arc(left - p, a + r, r, 360 - A, 360, 6),
        arc(right + p, a + r, r, 0, A, 6),
        arc(right, m, R, A, B, n)[1:-1],
        arc(right + q, b - r, r, B, 180, 6),
        arc(left - q, b - r, r, 180, 360 - B, 6),
        arc(left, m, R, 360 - B, 360 - A, n)[1:-1],
    )


def between(points, y0, y1, x):
    """cut a side back to x between y0 and y1 (points run down the right end or up the left end)"""
    down = points[0][1] < points[-1][1]
    before = [q for q in points if (q[1] < y0 if down else q[1] > y1)]
    after = [q for q in points if (q[1] > y1 if down else q[1] < y0)]
    side = lambda y: min(points, key=lambda q: abs(q[1] - y))[0]
    step = [[side(y0), y0], [x, y0], [x, y1], [side(y1), y1]]
    return before + (step if down else step[::-1]) + after


Q = bulged(2.3, 332.0, 0.7, 146.6, 4.0, 403.0, 72.0, 60)
BASE = Q[0] + [[26.0, 0.7], [26.0, 7.9], [308.8, 7.9], [308.8, 0.7]] + Q[1] + between(Q[2], 60, 101, 329.0) + Q[3] + Q[4] + Q[5]
P.part(
    "base_plate",
    "Base plate with rear wall (Chassis)",
    "chassis",
    dict(
        w=drw(329.7, "S70", "over the bulged ends", 0.6),
        d=drw(145.9, "S70", "rear ears to front edge", 0.6),
        h=drw(27.4, "S70", "underside to the upper edge of the rear wall behind the panel", 1.5),
    ),
    look=dict(type="chassis"),
    dims=dict(
        sheet_t=est(1.0, "usual steel sheet for a base of this size", 0.3),
        rear_wall_w=drw(282.8, "S70", "between the two ears", 0.6),
        rib_w=drw(252, "S70", "long pressed rib at x 43 to 295", 1),
        rib_d=drw(7.0, "S70", "rib at y 128.7 to 135.7", 0.5),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="S70+UNDER",
        tol=0.6,
        base="underside of the steel, 3.8 mm above the desk; x from the middle of the width, y from 74 mm toward the player",
        solids=[
            dict(box=[282.8, 0.8, 27.4], at=[round(167.4 - UX, 2), round(PANEL_Y + 1.0 - UY, 2), 0]),
            *[
                dict(cyl=[11.9, 6], at=[round(x - UX, 3), round(12 - UY, 2), 14.98], axis=[0, -1, 0], cut=True)
                for x in list(JACKS.values()) + list(RCAS.values())
            ],
            *[
                dict(box=[w, 6, h], at=[round(x - UX, 3), round(9 - UY, 2), round(z - h / 2 - 3.8, 3)], cut=True)
                for x, z, w, h in (
                    (284.15, 17.74, 9.6, 9.5),
                    (264.12, 17.39, 7.0, 5.5),
                    (224.04, 17.41, 7.0, 5.5),
                    (244.16, 17.5, 10.4, 11.4),
                )
            ],
            dict(xy=under(BASE), h=1.0),
        ],
    ),
    material="steel sheet",
    colour="#b9bbb9",
    finish="painted light grey, matt",
    detail=[
        "One bent sheet: flat bottom with an ear at each rear corner, rear wall upright between them.",
        "Bent edge at the rear shows as a light strip under the black rear panel, 1.6 mm high.",
        "Long pressed rib along the front, domes for the boards (inside).",
    ],
    maker_part="DNA1435",
    mount="five screws into the case",
    refs=[
        ("S70", "the plate on its own, number 3"),
        ("UNDER", "rim round the black sheet"),
        ("REAR", "light strip at the lower edge"),
    ],
    build=[
        "Flat plate with the outline in solids, ears at the rear, notch for the card panel.",
        "Bend the rear wall up, cut its openings.",
        "Press the rib and the domes.",
    ],
    unknown=["thickness of the steel", "domes and tabs inside, only seen in the exploded view"],
)
L_ = bulged(4.3, 330.0, 10.0, 145.0, 3.0, 401.0, 72.0, 60)
right_side = [q for q in between(between(L_[2], 49, 60, 326.0), 60, 102, 328.0) if 16.5 < q[1] < 128.5]
left_side = [q for q in between(L_[5], 48, 52, 9.0) if q[1] > 16.5]
SHEET = (
    [[28.5, 10.0], [306.5, 10.0], [306.5, 16.5], [right_side[0][0], 16.5]]
    + right_side
    + [[right_side[-1][0], 128.5], [317.0, 128.5]]
    + arc(317, 135.5, 7.0, 360, 270, 8)
    + [[310.0, 145.0], [167.5, 145.0], [167.5, 140.0], [165.0, 140.0], [165.0, 145.0]]
    + L_[4]
    + left_side
    + [[left_side[-1][0], 16.5], [28.5, 16.5]]
)
P.part(
    "bottom_sheet",
    "Black printed sheet on the underside (Sheet)",
    "panel",
    dict(
        w=photo(325.7, "UNDER", "over the ends", 1.0),
        d=photo(135.0, "UNDER", "rear to front edge", 0.8),
        h=est(0.2, "thin plastic sheet, light plate shows round it", 0.1),
    ),
    look=dict(type="panel"),
    dims=dict(hole_dia=photo(13.5, "UNDER", "two free spots round screws", 0.5)),
    profile=dict(
        kind="outline",
        c="photo",
        src="UNDER+S70",
        tol=0.8,
        base="underside, 3.6 mm above the desk; x from the middle of the width, y from 74 mm toward the player",
        solids=[dict(xy=under(SHEET), holes=[under(disc(166.0, 50.5, 13.5, 40)), under(disc(31.5, 135.0, 13.5, 40))], h=0.2)],
    ),
    material="plastic sheet, self-adhesive",
    colour="#19191b",
    finish="satin black, printed light grey",
    detail=[
        "Free round spots at two screws, cut corners at the three others; small notches at the front middle, left end and right end.",
        "Print, counted from the left end of the unit (x) and the rear (y): type box x 215.3 to 276.7, y 22 to 42 with a line at x 246.5; a line of small words at y 44.5; signs CE (270, 65.5), certification sign (245, 65), crossed bin (220, 65); block diagram in a frame x 65 to 266.7, y 83.5 to 127.8.",
        "A white sticker with the unit's own number lies at x 55.2 to 106.5, y 56 to 76: leave it blank.",
    ],
    maker_part="DEC3423 (other markets DEC3424, DEC3425, DEC3427, DEC3428)",
    mount="stuck on the base plate",
    refs=[("UNDER", "whole sheet"), ("S70", "the sheet on its own, number 11")],
    build=["Cut the outline, two holes.", "Print frames and words in light grey; no maker logo, no number."],
)
P.part(
    "foot",
    "Square rubber foot (Rubber Foot)",
    "foot",
    dict(
        w=drw(10.6, "M7", "foot in the rear drawing", 0.15),
        d=photo(10.8, "UNDER", "square", 0.4),
        h=drw(3.6, "M7", "desk to the underside of the sheet", 0.4),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M7+UNDER",
        tol=0.3,
        base="desk",
        solids=[dict(inset=[[0.7, 0], [0.25, 0.35], [0, 1.0], [0, 3.6]], w=10.6, d=10.6, r=1.0)],
    ),
    material="rubber",
    colour="#141416",
    finish="matt black",
    detail=["Lower edge bevelled."],
    maker_part="VEB1349",
    mount="stuck on",
    refs=[("M7", "width and height"), ("UNDER", "places"), ("S70", "number 6"), ("REAR", "height")],
    build=["Block with round corners and a bevelled lower edge."],
)
P.part(
    "screw_bottom",
    "Screw of the underside (3 x 12)",
    "screw",
    dict(dia=photo(6.0, "UNDER", "head", 0.5), h=est(2.1, "same round head as on the rear", 0.5)),
    look=dict(type="screw"),
    dims=dict(thread=3, length=12),
    profile=dict(
        kind="turned",
        c="photo",
        src="UNDER",
        tol=0.5,
        base="underside of the steel",
        solids=[dict(rz=[[0, 0], [3.0, 0], [3.0, 0.55], [2.7, 1.25], [2.0, 1.85], [1.0, 2.08], [0, 2.1]])] + cross,
    ),
    material="steel, black",
    colour="#2a2a2e",
    finish="black metal",
    maker_part="BPZ30P120FTB",
    refs=[("UNDER", "five heads"), ("S70", "number 23")],
    build=["Round head with a cross slot, sunk in a shallow dish of the plate."],
)

# 3j. hidden pieces of the knobs and of the light ring, sizes from level circles of the exploded view
P.part(
    "flange_nut",
    "Flange nut M9 of the rotary controls",
    "other",
    dict(dia=drw(14.0, "S72", "flange", 0.2), h=drw(2.5, "S72", "flange 0.6 and hexagon 1.9", 0.2)),
    look=dict(type="nut"),
    dims=dict(across_flats=drw(11.0, "S72", "hexagon", 0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="S72",
        tol=0.2,
        base="top of the case",
        solids=[
            dict(rz=[[4.4, 0], [7.0, 0], [7.0, 0.6], [4.4, 0.6], [4.4, 0]]),
            dict(
                xy=[
                    [
                        round(11 / math.sqrt(3) * math.sin(math.radians(60 * i)), 3),
                        round(11 / math.sqrt(3) * math.cos(math.radians(60 * i)), 3),
                    ]
                    for i in range(6)
                ],
                holes=[disc(0, 0, 8.8, 40)],
                h=1.9,
                at=[0, 0, 0.6],
            ),
        ],
    ),
    material="steel, nickel plated",
    colour="#b9b6ae",
    finish="metal",
    detail=["Hidden under the knob."],
    maker_part="DBN1008",
    mount="on the threaded neck of the rotary control",
    refs=[("S72", "number 32"), ("S70", "number 17")],
    build=["Hexagon with a round flange, thread M9."],
)
P.part(
    "knob_holder",
    "Holder inside the large knobs (Holder/TRQ)",
    "other",
    dict(dia=drw(14.6, "S72", "body", 0.2), h=drw(19.8, "S72", "with its four legs", 0.6)),
    look=dict(type="holder"),
    dims=dict(bore_top=drw(9.5, "S72", "upper bore", 0.2), bore=drw(6.9, "S72", "lower bore", 0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="S72",
        tol=0.6,
        base="feet of the four legs",
        solids=[
            dict(rz=[[4.75, 9.5], [7.3, 9.5], [7.3, 19.8], [4.75, 19.8], [4.75, 9.5]]),
            *[
                dict(
                    box=[1.6, 4.5, 11.0],
                    at=[
                        round(6.4 * math.sin(math.radians(45 + 90 * i)), 3),
                        round(6.4 * math.cos(math.radians(45 + 90 * i)), 3),
                        0,
                    ],
                    turn=45 + 90 * i,
                )
                for i in range(4)
            ],
        ],
    ),
    material="plastic",
    colour="#1a1a1c",
    finish="matt",
    detail=["Hidden inside the large knob; four legs snap into the case, the friction spring sits in it."],
    maker_part="DNK6069",
    mount="snaps into the case round the shaft",
    refs=[("S72", "number 5"), ("S73", "parts list")],
    build=["Tube with four legs."],
    unknown=["exact height in the unit"],
)
P.part(
    "friction_base",
    "Base of the friction spring (Base/TRQ)",
    "other",
    dict(dia=drw(12.4, "S72", "outer edge", 0.3), h=est(2.6, "seen from the side in the exploded view", 0.8)),
    look=dict(type="holder"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="S72",
        tol=0.4,
        base="its own underside",
        rz=[[3.2, 0], [6.2, 0], [6.2, 1.2], [4.6, 1.2], [4.6, 2.6], [3.2, 2.6], [3.2, 0]],
    ),
    material="plastic",
    colour="#d8d6cc",
    finish="matt",
    detail=["Hidden; four small teeth on its rim."],
    maker_part="DNK6068",
    refs=[("S72", "number 4"), ("S73", "parts list")],
    build=["Ring with a neck."],
    unknown=["teeth and inner shape"],
)
P.part(
    "friction_ring",
    "Ring of the friction spring (Ring/TRQ)",
    "other",
    dict(
        dia=drw(12.43, "S72", "outer edge", 0.2),
        hole_dia=drw(8.15, "S72", "hole", 0.2),
        h=est(1.0, "flat ring in the exploded view", 0.4),
    ),
    look=dict(type="ring"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="S72",
        tol=0.3,
        base="its own underside",
        rz=[[4.08, 0], [6.215, 0], [6.215, 1.0], [4.08, 1.0], [4.08, 0]],
    ),
    material="plastic",
    colour="#2a2a2c",
    finish="matt",
    detail=["Hidden. The one under the scene knob has a cut-out at its rim, the three others have none."],
    maker_part="DNK6116",
    refs=[("S72", "number 6 with two small photos"), ("S73", "parts list")],
    build=["Flat ring with a D-shaped hole."],
)
P.part(
    "friction_spring",
    "Friction spring of the large knobs (Spring/TRQ)",
    "other",
    dict(
        dia=drw(13.5, "S72", "outer edge", 0.2),
        hole_dia=drw(8.8, "S72", "inner edge", 0.2),
        h=est(2.4, "a few turns of wire", 0.8),
    ),
    look=dict(type="spring"),
    profile=dict(
        kind="solids",
        c="drw",
        src="S72",
        tol=0.4,
        base="its own underside",
        solids=[
            dict(rz=[[r0, z], [r0 + 1.0, z], [r0 + 1.0, z + 0.7], [r0, z + 0.7], [r0, z]])
            for r0, z in ((5.7, 0.0), (5.7, 0.8), (5.7, 1.6))
        ],
    ),
    material="spring steel",
    colour="#9a9a98",
    finish="metal",
    detail=["Hidden; coil of flat turns."],
    maker_part="DBH1792",
    refs=[("S72", "number 3"), ("S73", "parts list")],
    build=["Three turns of wire."],
    unknown=["wire size and number of turns"],
)
P.part(
    "light_film",
    "Diffusing film of the light ring (Film/SFX)",
    "other",
    dict(dia=drw(40.0, "S72", "outer edge", 0.2), hole_dia=drw(23.0, "S72", "hole", 0.2), h=est(0.2, "thin film", 0.1)),
    look=dict(type="film"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="S72",
        tol=0.2,
        base="its own underside",
        rz=[[11.5, 0], [20.0, 0], [20.0, 0.2], [11.5, 0.2], [11.5, 0]],
    ),
    material="milky film",
    colour="#e8e8e4",
    finish="matt",
    detail=["Hidden under the blue window."],
    maker_part="DEC3429",
    refs=[("S72", "number 1"), ("S73", "parts list")],
    build=["Flat ring."],
)
P.part(
    "light_guide",
    "Light guide under the film (Lens/SFX)",
    "lens",
    dict(
        dia=drw(40.0, "S72", "flange", 0.2),
        hole_dia=drw(23.0, "S72", "hole", 0.2),
        h=est(5.0, "flange and skirt in the exploded view", 1.5),
    ),
    look=dict(type="lens"),
    dims=dict(skirt_dia=drw(34.6, "S72", "skirt", 0.3)),
    profile=dict(
        kind="solids",
        c="drw",
        src="S72",
        tol=0.4,
        base="lower edge of the skirt",
        solids=[
            dict(rz=[[11.5, 4.0], [20.0, 4.0], [20.0, 5.0], [11.5, 5.0], [11.5, 4.0]]),
            dict(rz=[[15.8, 0], [17.3, 0], [17.3, 4.1], [15.8, 4.1], [15.8, 0]]),
        ],
    ),
    material="clear plastic",
    colour="#dfe4e8",
    finish="clear",
    detail=["Hidden; passes the light of the LEDs of the board to the window."],
    maker_part="DNK6026",
    refs=[("S72", "number 11"), ("S73", "parts list")],
    build=["Flat ring with a skirt."],
    unknown=["waves of the lower edge"],
)
P.part(
    "ring_tape",
    "Double-sided tape under the black ring (DS Tape/SFX), one of two arcs",
    "other",
    dict(w=drw(50.0, "S72", "chord of one arc", 1.5), d=drw(19.0, "S72", "height of one arc", 1.5), h=est(0.15, "tape", 0.1)),
    look=dict(type="film"),
    dims=dict(outer_radius=drw(28.3, "S72", "outer edge", 0.2)),
    profile=dict(
        kind="outline",
        c="drw",
        src="S72",
        tol=0.8,
        base="its own underside; x = y = 0 is the middle of the ring",
        solids=[dict(xy=arc(0, 0, 28.3, -62, 62, 24) + arc(0, 0, 23.6, 62, -62, 24), h=0.15)],
    ),
    material="tape",
    colour="#c9c9c4",
    finish="matt",
    detail=["Hidden."],
    maker_part="DEH1040",
    refs=[("S72", "number 2"), ("S73", "parts list")],
    build=["Two arcs."],
)
# ---------------------------------------------------------------------------------------------------------------- 4. PLACES
at_x = lambda v, how="middle of the width": drw(v, "M9", how, 0.1)
at_s = lambda s, how="along the panel, turned into plan": drw(Y(s), "M9", how, 0.15)
P.place(
    "case",
    "case",
    at_x(CX),
    at_s(CS),
    -LOW,
    on_top=True,
    note="stands in the panel's own frame: x, y = the middle of the panel, height 0 = 40.10 mm under the glossy plates, square to the panel",
)
P.place("plate_rear", "plate_rear", at_x(CX), at_s(CS), -0.6, on_top=True, parent="case")
P.place("plate_front", "plate_front", at_x(CX), at_s(CS), -0.6, on_top=True, parent="case")
P.place("arrow_plate", "arrow_plate", at_x(CX), at_s(CS), 0.0, on_top=True, parent="case")
P.place("scene_ring", "scene_ring", at_x(SCX), at_s(SCS), -0.6, on_top=True, parent="case")
P.place("scene_blank", "scene_blank", at_x(SCX), at_s(SCS), KEY_LOW, on_top=True, parent="case")
P.place("escutcheon", "escutcheon", at_x(SCX), at_s(SCS), 0.0, on_top=True, parent="scene_blank")
desk_x = lambda v, how: drw(v, "M7", how, 0.15)
wall = PANEL_Y
P.place(
    "rear_panel",
    "rear_panel",
    desk_x(RXC, "F321.x"),
    drw(PANEL_Y + 0.6, "S70", "rear wall of the base plate, unfolded", 0.8),
    RZC,
    face="rear",
    parent="base_plate",
)
for n, x in JACKS.items():
    P.place("jack_washer", f"{n}.washer", x, wall, 18.78, face="rear", parent=f"rear.jack_{n}")
    P.place(
        "jack_nut",
        f"{n}.nut",
        x,
        round(wall - 0.6, 2),
        18.78,
        face="rear",
        rot={"output_r": 0, "output_l": 12, "input_r": -9, "input_l": 5}[n],
        parent=f"rear.jack_{n}",
        note="each nut is turned a little differently",
    )
for n, x, z in (("output", 125.99, 25.79), ("input", 95.96, 25.79)):
    P.place("screw_rear", f"screw_rca_{n}", desk_x(x, "F269, F268"), wall, z, face="rear", parent="rear_panel")
for n, x in (("a", 209.0), ("b", 198.0)):
    P.place(
        "screw_rear",
        f"screw_panel_{n}",
        photo(x, "REAR", "not drawn in the manual; the same on PIC3", 0.3),
        wall,
        16.8,
        face="rear",
        parent="rear_panel",
    )
P.place(
    "screw_usb", "screw_usb", photo(244.16, "REAR", "over the USB socket", 0.3), wall, 25.98, face="rear", parent="rear_panel"
)
P.place("cord_hook", "cord_hook", desk_x(298.13, "F2104.x"), wall, 16.97, face="rear", parent="rear_panel")
P.place(
    "sd_panel",
    "sd_panel",
    photo(SDX - 4.0, "PIC4", "face of the frame about level with the case", 0.6),
    photo(SDY, "PIC4", "middle of the arch", 0.2),
    SDZ,
    face="right",
    parent="base_plate",
)
P.place(
    "base_plate",
    "base_plate",
    drw(UX, "S70", "over the bulged ends", 0.5),
    drw(UY, "S70", "own point 0", 0.5),
    drw(3.8, "M7", "underside of the steel", 0.4),
)
P.place("bottom_sheet", "bottom_sheet", UX, UY, drw(3.6, "M7", "under the steel", 0.4), parent="base_plate")
for n, x, y, how in (
    ("rear_left", 15.3, 21.4, "UNDER"),
    ("rear_right", 299.9, 15.4, "PIC4+UNDER"),
    ("front_left", 17.1, 138.2, "UNDER"),
    ("front_right", 304.1, 139.0, "PIC4+UNDER"),
):
    P.place(
        "foot",
        f"foot_{n}",
        drw(x, "M7", "foot in the rear drawing", 0.2),
        photo(y, how, "middle of the foot", 0.6),
        0,
        parent="bottom_sheet",
    )
for i, (x, y) in enumerate(((18.0, 9.5), (318.5, 9.5), (166.0, 50.5), (31.5, 135.0), (317.0, 136.0)), 1):
    P.place(
        "screw_bottom",
        f"screw_bottom_{i}",
        drw(x, "S70", "screw 23, unfolded; fits the photo of the underside within 0.4 mm", 0.4),
        drw(y, "S70", "screw 23, unfolded", 0.4),
        3.8,
        face="bottom",
        parent="base_plate",
    )
for n, (x, s) in BIG.items():
    k = {"scene": "scene.knob"}.get(n, f"isolate.{n}")
    P.place(
        "flange_nut",
        f"{n}.nut",
        x,
        Y(s),
        est(-2.6, "on the floor under the knob, the threaded neck ends 2.5 mm over the plates", 1.0),
        on_top=True,
        parent="case",
    )
    P.place("knob_holder", f"{n}.holder", x, Y(s), est(-3.0, "legs snap into the ring of the case", 1.5), on_top=True, parent=k)
    P.place("friction_spring", f"{n}.spring", x, Y(s), est(8.0, "inside holder and knob", 4), on_top=True, parent=f"{n}.holder")
    P.place(
        "friction_base", f"{n}.friction_base", x, Y(s), est(10.4, "inside holder and knob", 4), on_top=True, parent=f"{n}.holder"
    )
    P.place(
        "friction_ring", f"{n}.friction_ring", x, Y(s), est(13.0, "inside holder and knob", 4), on_top=True, parent=f"{n}.holder"
    )
for n, (x, s) in MEDIUM.items():
    P.place(
        "flange_nut",
        f"{n}.nut",
        x,
        Y(s),
        est(-0.6, "on the case in the 14 mm hole of the plate; the threaded neck ends 2.5 mm over the plates", 0.8),
        on_top=True,
        parent="case",
    )
P.place(
    "light_film",
    "light_film",
    at_x(SCX),
    at_s(SCS),
    est(-3.6, "right under the window ring", 1),
    on_top=True,
    parent="scene_blank",
)
P.place(
    "light_guide", "light_guide", at_x(SCX), at_s(SCS), est(-8.7, "right under the film", 1.5), on_top=True, parent="scene_blank"
)
for i, a in enumerate((0, 180)):
    P.place(
        "ring_tape",
        f"ring_tape_{i + 1}",
        at_x(SCX),
        at_s(SCS),
        est(0.12, "between blank panel and black ring", 0.3),
        rot=a,
        on_top=True,
        parent="scene_blank",
    )

# controls -------------------------------------------------------------------------------------------------------------------
LV, TM, SC, IS, RL, XP, PM = "Levels", "Timing", "Scene FX", "Isolate FX", "Release FX", "X-Pad FX", "Pitch and sub parameters"
key_at = lambda k: T[KEYS[k][0]]
knob_at = lambda i: T[i]
P.put("knob_small", "levels.input", knob_at("F452"), LV, "INPUT LEVEL", label="INPUT LEVEL")
P.put("knob_small", "levels.output", knob_at("F453"), LV, "OUTPUT LEVEL", label="OUTPUT LEVEL")
P.put("level_meter", "levels.meter_input", (at_x(72.74, "F1189 to F1254"), at_s(24.28)), LV, "Level meter INPUT", label="INPUT")
P.put(
    "level_meter", "levels.meter_output", (at_x(72.74, "F1189 to F1254"), at_s(38.08)), LV, "Level meter OUTPUT", label="OUTPUT"
)
P.put("key_quantize", "timing.quantize", key_at("quantize"), TM, "QUANTIZE on / off", label="QUANTIZE")
P.put("key_nudge", "timing.nudge", key_at("nudge"), TM, "NUDGE - / +", label="NUDGE")
P.put("bpm_display", "timing.bpm", (at_x(159.80, "middle digit"), at_s(31.31)), TM, "BPM display", label="BPM")
P.put("key_auto", "timing.auto", key_at("auto"), TM, "BPM AUTO", label="AUTO")
P.put("key_tap", "timing.tap", T["F145"], TM, "BPM TAP", label="TAP")
SCENES = [  # key, angle of its middle line from the rear edge, clockwise; words; colour
    ("bpf_echo", 312, ["BPF", "ECHO"]),
    ("echo", 336, ["ECHO"]),
    ("noise", 0, ["NOISE"]),
    ("spiral_up", 24, ["SPIRAL", "UP"]),
    ("reverb_up", 48, ["REVERB", "UP"]),
    ("hpf_echo", 228, ["HPF", "ECHO"]),
    ("lpf_echo", 204, ["LPF", "ECHO"]),
    ("crush_echo", 180, ["CRUSH", "ECHO"]),
    ("spiral_down", 156, ["SPIRAL", "DOWN"]),
    ("reverb_down", 132, ["REVERB", "DOWN"]),
]
RED, BLUE = "#e0303a", "#30b8ff"
polar = lambda a, r: (SCX + r * math.sin(math.radians(a)), SCS - r * math.cos(math.radians(a)))
for n, a, words in SCENES:
    x, s = polar(a, 40.73)
    rear = a > 270 or a < 90
    P.put(
        "scene_key",
        f"scene.{n}",
        (at_x(round(x, 3), "sector lines round the scene knob"), at_s(s)),
        SC,
        " ".join(words) + (" (BUILD UP)" if rear else " (BREAK DOWN)"),
        rot_deg=a,
        label=" ".join(words),
        group_label="BUILD UP" if rear else "BREAK DOWN",
        light=RED if rear else BLUE,
        inside=True,
    )  # inside the ring: sectors, 0.98 mm apart; only their boxes overlap
P.put("scene_lens", "scene.ring_light", (at_x(SCX), at_s(SCS)), SC, "Ring light round the SCENE knob")
P.put("knob_big", "scene.knob", (at_x(SCX, "F769"), at_s(SCS)), SC, "SCENE FX knob", label="SCENE FX")
for n, i, word in (("low", "F854", "LOW"), ("mid", "F907", "MID"), ("hi", "F960", "HI")):
    P.put("knob_big", f"isolate.{n}", (at_x(BIG[n][0], f"{i}.x"), at_s(BIG[n][1])), IS, word, label=word)
for n, word in (
    ("isolator", "ISOLATOR"),
    ("cut_add", "CUT / ADD"),
    ("trans_roll", "TRANS / ROLL"),
    ("gate_drive", "GATE / DRIVE"),
):
    P.put("key_isolate", f"isolate.{n}", key_at(n), IS, word, label=word, group_label="ISOLATE FX")
P.put("key_source", "source.input", key_at("input"), "FX source", "FX SOURCE INPUT", label="INPUT", group_label="FX SOURCE")
P.put("key_source", "source.xpad", key_at("xpad"), "FX source", "FX SOURCE X-PAD", label="X-PAD", group_label="FX SOURCE")
P.put(
    "cap_setting",
    "setting.switch",
    (at_x(303.32, "middle of the ridge at DEFAULT"), photo(Y(31.37), "PIC2", "triangulated on photos 1, 2, 5", 0.3)),
    "Setting",
    "SETTING DEFAULT / USER",
    label="SETTING",
    sublabel="DEFAULT USER",
)
P.put(
    "cap_release",
    "release.selector",
    (photo(316.72, "PIC1", "triangulated", 0.3), photo(Y(55.60), "PIC1", "triangulated", 0.3)),
    RL,
    "RELEASE FX selector",
    label="RELEASE FX",
    sublabel="VINYL BRAKE ECHO BACK SPIN",
)
P.put(
    "lever",
    "release.lever",
    T["F6"].x and (at_x(317.09, "F6.x"), drw(Y(80.30), "M9", "own point 0 of the lever", 0.3)),
    RL,
    "RELEASE FX lever",
)
P.put("light_bar", "release.light", T["F36"], RL, "Light bar of the lever")
P.put("knob_small", "xpad.level", knob_at("F454"), XP, "X-PAD LEVEL", label="X-PAD LEVEL")
P.put("xpad_film", "xpad.strip", T["F1784"], XP, "X-Pad", label="X-PAD FX")
P.put("key_roll", "xpad.roll", key_at("roll"), XP, "ROLL", label="ROLL")
for n, word in (("kick", "KICK"), ("snare", "SNARE"), ("clap", "CLAP"), ("hi_hat", "HI HAT")):
    P.put("key_pad", f"xpad.{n}", key_at(n), XP, word, label=word)
P.put("key_bank", "xpad.bank", key_at("bank"), XP, "BANK 1 to 4", label="BANK")
P.put("key_overdub", "xpad.overdub", key_at("overdub"), XP, "OVERDUB (DELETE)", label="OVERDUB", sublabel="DELETE")
P.put("key_hold", "xpad.hold", (at_x(167.06, "F189.x"), at_s(131.32)), XP, "HOLD (MUTE)", label="HOLD", sublabel="MUTE")
P.put("knob_medium", "pitch.pitch", knob_at("F449"), PM, "PITCH", label="PITCH")
P.put("knob_medium", "pitch.sub_1", knob_at("F450"), PM, "SUB PARAMETER 1", label="SUB PARAMETER 1")
P.put("knob_medium", "pitch.sub_2", knob_at("F451"), PM, "SUB PARAMETER 2", label="SUB PARAMETER 2")
ends = dict(face="rear", face_y=PANEL_Y)
z_jack = drw(18.78, "M7", "middle of the sockets above the desk", 0.15)
for n, x in JACKS.items():
    a, b = n.split("_")
    P.put(
        "jack_635",
        f"rear.jack_{n}",
        (desk_x(x, "circle"), z_jack),
        "Rear",
        f"{a.upper()} {b.upper()}{' (MONO)' if n == 'input_l' else ''}, 6.3 mm",
        label=a.upper(),
        sublabel="L (MONO)" if n == "input_l" else b.upper(),
        **ends,
    )
for n, x in RCAS.items():
    a, b = n.split("_")
    P.put(
        "rca_red" if b == "r" else "rca_white",
        f"rear.rca_{n}",
        (desk_x(x, "circle"), z_jack),
        "Rear",
        f"{a.upper()} {b.upper()}, RCA",
        label=a.upper(),
        sublabel=b.upper(),
        **ends,
    )
P.put(
    "dc_jack",
    "rear.dc_in",
    (desk_x(284.15, "opening"), drw(17.74, "M7", "opening", 0.15)),
    "Rear",
    "DC IN 5 V",
    label="DC IN",
    **ends,
)
P.put("usb_b", "rear.usb", (desk_x(244.16, "shell"), drw(17.78, "M7", "shell", 0.15)), "Rear", "USB", label="USB", **ends)
P.put(
    "slide_switch",
    "rear.power",
    (desk_x(264.12, "opening"), drw(17.39, "M7", "opening", 0.15)),
    "Rear",
    "ON / STANDBY",
    label="ON STANDBY",
    **ends,
)
P.put(
    "slide_switch",
    "rear.connection",
    (desk_x(224.04, "opening"), drw(17.41, "M7", "opening", 0.15)),
    "Rear",
    "CONNECTION SEND/RETURN (-10 dB) or MASTER (+4 dB)",
    label="CONNECTION",
    rot_deg=180,
    **ends,
)
P.put(
    "sd_slot",
    "right.sd_slot",
    (photo(81.86, "PIC4", "middle of the slot", 0.2), photo(14.03, "PIC4", "middle of the slot", 0.2)),
    "Right end",
    "SD card slot",
    face="right",
    face_x=SDX - 2.0,
)
P.put(
    "sd_lamp",
    "right.sd_lamp",
    (photo(66.0, "PIC4", "ring", 0.2), photo(9.77, "PIC4", "ring", 0.2)),
    "Right end",
    "SD card lamp",
    face="right",
    face_x=SDX - 2.0,
)

# ---------------------------------------------------------------------------------------------------------------- 5. PRINTING
GL = 0.01  # words on the glossy plates (printed below the clear sheet, seen level with it)


def word(text, x0, s0, x1, s1, level=GL, color=WHITE_INK, src="M9", **kw):
    """a word whose letters fill x0..x1 and s0..s1 (s = mm along the panel), level mm over the glossy plates"""
    up = level or 0.0
    P.text(text, [round(x0, 2), round(Y(s0, up), 2), round(x1, 2), round(Y(s1, up), 2)], src=src, level=level, color=color, **kw)


def key_word(text, on, x0, s0, x1, s1, h, color, **kw):
    """a word on a key: on = id of the control, h = height of its top"""
    P.text(
        text, [round(x0, 2), round(Y(s0, h), 2), round(x1, 2), round(Y(s1, h), 2)], src="M9", on=on, level=h, color=color, **kw
    )


flat_pts = lambda points, up=0.0: [[round(a, 2), round(Y(b, up), 2)] for a, b in points]


def dots(points, dia, level=GL, color=WHITE_INK, src="M9", **kw):
    q = flat_pts(points, level)
    r = dia / 2
    P.print(
        "printed_dots",
        [min(a for a, _ in q) - r, min(b for _, b in q) - r, max(a for a, _ in q) + r, max(b for _, b in q) + r],
        src,
        level=level,
        color=color,
        points=q,
        dot_mm=dia,
        **kw,
    )


def stroke(points, wide, level=GL, color=WHITE_INK, src="M9", **kw):
    q = flat_pts(points, level)
    P.print(
        "printed_line",
        [min(a for a, _ in q), min(b for _, b in q), max(a for a, _ in q), max(b for _, b in q)],
        src,
        level=level,
        color=color,
        points=q,
        line_mm=wide,
        **kw,
    )


def ring(x, s, r_in, r_out, arcs, level, color=WHITE_INK, src="M9", **kw):
    P.print(
        "printed_arc",
        [x - r_out, Y(s, level) - r_out, x + r_out, Y(s, level) + r_out],
        src,
        level=level,
        color=color,
        centre=[x, round(Y(s, level), 2)],
        r_outer=r_out,
        r_inner=r_in,
        arcs=[dict(a0=a, a1=b, w0=round(r_out - r_in, 2), w1=round(r_out - r_in, 2)) for a, b in arcs],
        **kw,
    )


# levels, meters
word("INPUT", 15.03, 15.94, 23.15, 17.98), word("LEVEL", 14.98, 19.30, 23.19, 21.30)
word("OUTPUT", 107.51, 15.89, 118.74, 17.98), word("LEVEL", 109.06, 19.30, 117.28, 21.30)
word("INPUT", 30.10, 23.30, 38.33, 25.27), word("OUTPUT", 28.70, 37.10, 39.80, 39.07)
for s0, s1 in ((22.12, 26.44), (35.92, 40.24)):
    P.print("printed_frame", [27.59, Y(s0), 40.90, Y(s1)], "M9", level=GL, color=WHITE_INK, line_mm=0.3, corner_r=1.23)
for t, a, b in (
    ("dB", 37.27, 40.75),
    ("-15", 43.00, 46.97),
    ("-9", 49.28, 51.69),
    ("-6", 54.78, 57.19),
    ("-3", 60.27, 62.69),
    ("-1", 66.02, 67.95),
    ("0", 72.07, 73.42),
    ("1", 77.83, 78.66),
    ("3", 83.06, 84.44),
    ("5", 88.57, 89.93),
    ("9", 93.51, 94.88),
    ("OVER", 96.56, 103.96),
):
    word(t, a, 30.10, b, 32.13)
# timing
word("NUDGE", 130.23, 31.13, 139.89, 33.23), word("BPM", 171.69, 33.46, 177.60, 35.46)
LETTER_RED, LETTER_GREEN, LETTER_AMBER = "#ff4f4b", "#c8f050", "#ffce40"
key_word("QUANTIZE", "timing.quantize", 127.27, 22.04, 142.82, 24.55, 2.58, LETTER_RED)
key_word("AUTO", "timing.auto", 182.96, 22.18, 191.09, 24.43, 2.58, LETTER_RED)
key_word("TAP", "timing.tap", 183.88, 38.06, 190.16, 40.56, 2.46, WHITE_INK)
for a, b in (([128.50, 39.32], [130.50, 39.32]), ([139.53, 39.32], [141.53, 39.32]), ([140.53, 38.32], [140.53, 40.32])):
    q = flat_pts([a, b], 2.85)
    P.print(
        "printed_line",
        [q[0][0] - 0.16, q[0][1] - 0.16, q[1][0] + 0.16, q[1][1] + 0.16],
        "M9",
        level=2.85,
        on="timing.nudge",
        color=WHITE_INK,
        points=q,
        line_mm=0.32,
        note="sign - or + of the rocker key",
    )
# setting, maker logo
word("SETTING", 299.16, 23.15, 310.72, 25.24)
word("DEFAULT", 291.58, 39.42, 303.54, 41.52), word("USER", 306.34, 39.42, 313.66, 41.52)
P.brand([281.84, Y(12.67), 318.85, Y(18.05)], "M9", "maker logo at the rear right of the panel", level=GL)
# scene section
word("SCENE FX", 237.62, 17.75, 254.57, 20.36)
SCENE_LEVEL = 1.45
half_w = dict(BPF=2.88, ECHO=4.17, NOISE=4.54, SPIRAL=5.25, UP=1.96, REVERB=5.9, HPF=2.85, LPF=2.63, CRUSH=5.2, DOWN=4.6)
for n, a, words in SCENES:
    rear = a > 270 or a < 90
    rows = [(39.52, 41.85)] if len(words) == 1 else [(41.46, 43.66), (38.13, 40.35)] if rear else [(38.20, 40.43), (41.55, 43.90)]
    for t, (r0, r1) in zip(words, rows):
        (x, s), hw = polar(a, (r0 + r1) / 2), half_w[t]
        y, tall = Y(s, SCENE_LEVEL), r1 - r0
        P.text(
            t,
            [round(x - hw, 2), round(y - tall / 2, 2), round(x + hw, 2), round(y + tall / 2, 2)],
            src="M9",
            on=f"scene.{n}",
            level=SCENE_LEVEL,
            color=RED if rear else BLUE,
            rot=(a + 180) % 360 - 180 if rear else a - 180,
            note="rect = the straight word before it is turned round its own middle by rot degrees, clockwise seen from above",
        )
arc_word = lambda t, a0, a1, r, tall, **kw: P.print(
    "printed_arc_text",
    [SCX - 28.6, Y(SCS, 2.05) - 28.6, SCX + 28.6, Y(SCS, 2.05) + 28.6],
    "M9",
    level=2.05,
    color=WHITE_INK,
    text=t,
    centre=[SCX, round(Y(SCS, 2.05), 2)],
    r_mm=r,
    from_deg=a0,
    to_deg=a1,
    size_mm=tall,
    **kw,
)
arc_word("BUILD UP", -11.70, 13.24, 26.46, 1.85)
arc_word("BREAK DOWN", 197.25, 161.31, 28.52, 1.88, reads="from outside")
ring(SCX, SCS, 16.10, 16.81, [(-152, 152)], 1.0, "#b9c4cf", note="thin grey-white arc on the blue ring light")
# isolate section, on the arrow plate
AT = ARROW_TOP
word("ISOLATE FX", 100.42, 56.85, 119.69, 59.47, AT, BLACK_INK)
word("LOW", 71.48, 76.60, 81.56, 80.03, AT, BLACK_INK), word("MID", 128.49, 76.68, 136.66, 79.95, AT, BLACK_INK), word(
    "HI", 185.50, 76.68, 189.40, 79.95, AT, BLACK_INK
)
for k in ("low", "mid", "hi"):
    ring(
        *BIG[k],
        16.10,
        16.81,
        [(2.6, 152.0), (208.0, 357.3)],
        AT,
        "#f0f0f0",
        note="scale of the knob: two arcs, a gap of 5 degrees at the rear",
    )
field_line = [q for i, q in enumerate(line("F1013")) if i % 2 == 0 or q[0] < 33]
P.print(
    "printed_icon",
    [5.53, Y(58.93, AT), 34.24, Y(93.77, AT)],
    "M9",
    level=AT - 0.02,
    color="#1f1f20",
    icon="dark arrow field of FX SOURCE",
    outline=flat_pts(field_line, AT),
)
word("FX SOURCE", 9.49, 74.99, 29.08, 77.61, AT, WHITE_INK)
key_word("INPUT", "source.input", 11.92, 59.73, 20.04, 61.78, 3.33, BLACK_INK)
key_word("X-PAD", "source.xpad", 11.80, 90.75, 20.16, 92.75, 3.33, BLACK_INK)
key_word("ISOLATOR", "isolate.isolator", 66.18, 59.71, 76.81, 61.80, 3.34, LETTER_AMBER)
for n, a, b, x0, x1, xa, xb in (
    ("cut_add", "CUT", "ADD", 86.60, 94.24, (86.60, 91.30), (88.95, 94.24)),
    ("trans_roll", "TRANS", "ROLL", 124.87, 134.09, (124.87, 132.20), (127.95, 134.09)),
    ("gate_drive", "GATE", "DRIVE", 143.50, 153.48, (143.50, 149.80), (145.85, 153.48)),
):
    key_word(a, f"isolate.{n}", xa[0], 58.38, xa[1], 60.48, 3.34, LETTER_AMBER)
    key_word(b, f"isolate.{n}", xb[0], 61.02, xb[1], 63.12, 3.34, LETTER_AMBER)
# release section: words on the sunk matt field, each at the height of the curve there
low_word = lambda t, x0, s0, x1, s1: word(
    t, x0, s0, x1, s1, round(max(field_h(s0), field_h(s1)) + 0.03, 2), note="lies on the curved matt field"
)
low_word("RELEASE FX", 306.72, 45.99, 327.47, 48.61)
low_word("VINYL", 303.06, 61.31, 309.66, 63.41), low_word("BRAKE", 303.06, 64.13, 310.50, 66.23), low_word(
    "ECHO", 313.20, 64.13, 320.20, 66.23
)
low_word("BACK", 323.20, 61.31, 329.58, 63.41), low_word("SPIN", 323.60, 64.13, 329.58, 66.23)
low_word("REMIX STATION", 301.43, 98.93, 326.03, 101.43), low_word("RMX-1000", 301.43, 103.76, 326.19, 107.56)
dots([(315.05, 62.01), (317.05, 62.01), (319.05, 62.01)], 1.2, round(field_h(61.4) + 0.03, 2))
# X-Pad section
for t, a, b, c, d, on in (
    ("ROLL", 58.71, 66.29, 0, BLACK_INK, "roll"),
    ("KICK", 78.04, 84.95, 0, LETTER_GREEN, "kick"),
    ("SNARE", 95.55, 105.46, 0, LETTER_GREEN, "snare"),
    ("CLAP", 115.67, 123.35, 0, LETTER_GREEN, "clap"),
    ("HI HAT", 133.88, 143.15, 0, LETTER_GREEN, "hi_hat"),
):
    key_word(t, f"xpad.{on}", a, 108.20, b, 110.43, 2.43, d)
P.print("printed_fill", [30.51, Y(100.02), 41.91, Y(103.17)], "M9", level=GL, color=WHITE_INK, corner_r=0.3)
word("BANK", 32.10, 100.60, 40.30, 102.60, 0.02, BLACK_INK)
P.print(
    "printed_lines",
    [45.66, Y(101.69), 131.85, Y(101.99)],
    "M9",
    level=GL,
    color=WHITE_INK,
    points=[
        [a, round(Y(101.84), 2), b, round(Y(101.84), 2)]
        for a, b in ((45.66, 74.84), (88.16, 93.85), (107.17, 112.85), (126.17, 131.85))
    ],
    line_mm=0.3,
)
for i, (a, b) in enumerate(((78.65, 84.35), (97.66, 103.36), (116.66, 122.36), (135.66, 141.36)), 1):
    P.print("printed_frame", [a, Y(99.18), b, Y(103.49)], "M9", level=GL, color=WHITE_INK, line_mm=0.3, corner_r=0.3)
    word(
        str(i),
        (a + b) / 2 - 0.75,
        100.23,
        (a + b) / 2 + 0.75,
        102.43,
        GL,
        "#b0d878",
        note="lit bank number behind the plate, only the chosen one lights",
    )
word("OVERDUB", 159.87, 100.95, 174.15, 103.18)
P.print("printed_fill", [159.97, Y(115.95), 174.20, Y(119.09)], "M9", level=GL, color=WHITE_INK, corner_r=0.3)
word("DELETE", 161.70, 116.50, 172.50, 118.55, 0.02, BLACK_INK)
word("X-PAD", 14.60, 115.83, 23.02, 117.84), word("LEVEL", 14.82, 119.21, 23.10, 121.23)
word("X-PAD FX", 102.10, 114.99, 118.01, 117.49)
word("SUB", 192.13, 114.36, 197.79, 116.47), word("PARAMETER 1", 185.43, 117.79, 204.13, 119.81)
word("SUB", 294.15, 114.36, 299.80, 116.47), word("PARAMETER 2", 287.45, 117.79, 306.62, 119.81)
word("PITCH", 49.08, 117.68, 57.01, 119.77)
key_word("HOLD", "xpad.hold", 163.01, 130.20, 171.03, 132.45, 2.40, "#b4ea2e")
P.print("printed_fill", [161.27, Y(140.44), 172.80, Y(143.59)], "M9", level=GL, color=WHITE_INK, corner_r=0.3)
word("MUTE", 163.00, 141.00, 171.05, 143.03, 0.02, BLACK_INK)
dots(
    [
        (19.00, 23.34),
        (113.02, 23.34),
        (14.99, 38.24),
        (22.99, 38.24),
        (109.01, 38.24),
        (117.01, 38.24),
        (302.94, 37.94),
        (306.94, 37.94),
        (53.04, 121.82),
        (196.52, 121.82),
        (18.99, 123.32),
        (14.99, 138.25),
        (22.99, 138.25),
        (48.29, 139.56),
        (57.80, 139.56),
        (191.77, 139.56),
        (201.28, 139.56),
    ],
    1.2,
    note="end and middle marks of the knobs, places of the SETTING switch",
)
ring(295.59, 131.31, 9.25, 9.75, [(-150, 150)], GL, note="arc of SUB PARAMETER 2")
stroke([(206.92, 131.32), (211.66, 131.32), (214.40, 127.08)], 0.3, note="line from SUB PARAMETER 1 to the scene section")
stroke([(284.50, 131.32), (279.80, 131.32), (277.10, 127.08)], 0.3, note="line from SUB PARAMETER 2 to the scene section")
grid = {}
for i in PAN.values():
    if i["kind"] == "circle" and i.get("fill") == "#ffffff" and 75 < i["x"] < 146 and 124 < i["y"] < 139:
        grid.setdefault(round(i["dia"], 1), []).append((i["x"], i["y"]))
for dia, q in sorted(grid.items()):
    dots(q, dia, -1.08, "#eef4ff" if dia > 0.55 else "#9aa0a8", note="lit dots of the X-Pad", on="xpad.strip")

# rear: x as on the top, z above the desk
rear = lambda t, x0, x1, z0, z1, **kw: P.text(t, [x0, z0, x1, z1], src="M7", face="rear", color="#e4e4e2", **kw)
rear("DC IN", 280.05, 288.24, 7.75, 10.13), rear("5V", 269.55, 273.54, 24.79, 27.10)
rear("ON", 267.41, 271.77, 7.75, 10.13), rear("STANDBY", 251.30, 264.42, 7.75, 10.13)
rear("USB", 240.92, 247.18, 7.75, 10.13), rear("CONNECTION", 215.31, 232.93, 21.64, 24.02)
rear("SEND/", 229.42, 236.83, 12.48, 14.59), rear("RETURN", 227.86, 236.74, 9.65, 11.72), rear(
    "(-10dB)", 229.40, 236.80, 6.74, 9.09
)
rear("MASTER", 212.08, 221.50, 9.65, 11.74), rear("(+4dB)", 212.14, 219.12, 6.74, 9.07)
rear("OUTPUT", 131.83, 142.07, 25.65, 27.98), rear("INPUT", 79.14, 88.35, 25.65, 27.98)
for t, a, b in (
    ("R", 169.35, 171.27),
    ("L", 150.09, 151.64),
    ("R", 131.90, 133.82),
    ("L", 118.05, 119.60),
    ("R", 101.86, 103.78),
    ("L", 88.00, 89.56),
    ("R", 69.84, 71.77),
    ("L (MONO)", 44.89, 58.93),
):
    rear(t, a, b, 6.62, 9.26)
sign = lambda what, ids, color="#e4e4e2": P.print(
    "printed_icon",
    [
        min(REARD[i]["x0"] for i in ids),
        min(REARD[i]["y0"] for i in ids),
        max(REARD[i]["x1"] for i in ids),
        max(REARD[i]["y1"] for i in ids),
    ],
    "M7",
    face="rear",
    color=color,
    icon=what,
    outlines=[[[q[0], q[1]] for q in REARD[i]["pts"]] for i in ids],
)
sign("polarity: minus outside, plus on the pin", ["F2070", "F2071"]), sign(
    "dark inside of the two diamonds", ["F2072", "F2073"], "#1b1b1d"
), sign("minus and plus in the diamonds", ["F2074", "F2075"])
sign("USB trident", ["F2065"]), sign("signal leaves the unit", ["F2080", "F2081"]), sign(
    "signal enters the unit", ["F2082", "F2083"]
)
sign("padlock for the lock slot", ["F2076"]), sign("dark K and bow of the padlock", ["F2077", "F2078"], "#1b1b1d")
P.print("printed_line", [36.28, 24.61, 36.83, 27.0], "M7", face="rear", color="#1b1b1d", note="upright of the K in the padlock")
P.print(
    "printed_lines",
    [40.77, 8.22, 181.07, 29.01],
    "M7",
    face="rear",
    color="#e4e4e2",
    points=[[x, 8.22, x, 29.01] for x in (41.02, 110.92, 180.82)],
    line_mm=0.5,
)
P.print(
    "printed_dots",
    [221.83, 12.08, 266.36, 13.08],
    "M7",
    face="rear",
    color="#e4e4e2",
    points=[[x, 12.58] for x in (222.33, 225.81, 262.39, 265.86)],
    dot_mm=1.0,
)
GREY = "#a9a9a7"
box_frame = lambda x0, z0, x1, z1, wide: P.print(
    "printed_frame",
    [x0 + wide / 2, z0 + wide / 2, x1 - wide / 2, z1 - wide / 2],
    "PIC3",
    face="rear",
    color=GREY,
    line_mm=wide,
    corner_r=0.3,
    note="light grey frame round an opening",
)
box_frame(278.84, 12.48, 289.46, 23.00, 0.8), box_frame(260.07, 14.09, 268.17, 20.69, 0.75), box_frame(
    219.99, 14.11, 228.09, 20.71, 0.75
)
usb_line = (
    [[237.79, 11.58], [250.41, 11.58], [250.41, 20.55], [247.75, 23.75]]
    + [[244.16 + 3.63 * math.sin(math.radians(a)), 25.98 + 3.63 * math.cos(math.radians(a))] for a in range(128, -129, -8)]
    + [[240.55, 23.75], [237.79, 20.55]]
)
P.print(
    "printed_icon",
    [237.79, 11.58, 250.41, 29.61],
    "PIC3",
    face="rear",
    color=GREY,
    icon="light grey outline round the USB socket and its screw",
    outline=[[round(a, 2), round(b, 2)] for a, b in usb_line],
    line_mm=0.6,
)
P.print(
    "printed_icon",
    [197.05, 6.55, 198.95, 9.55],
    "REAR",
    face="rear",
    color="#e4e4e2",
    icon="small triangle under the right one of the two screws",
    outline=[[198.95, 6.55], [197.05, 6.55], [198.0, 9.55]],
)
P.brand([138.56, 32.99, 195.38, 41.25], "M7", "maker logo on the rear wall of the case, over the rear panel", face="rear")
P.print(
    "printed_icon",
    [68.81, 6.64, 74.02, 9.63],
    "PIC4",
    face="right",
    color="#2a2a2c",
    icon="letters SD, moulded, raised",
    outline=[[68.81, 6.64], [74.02, 6.64], [74.02, 9.63], [68.81, 9.63]],
    line_mm=0.2,
    note="relief in the colour of the panel, not printed",
)
P.print(
    "printed_icon",
    [91.39, 6.27, 94.56, 10.09],
    "PIC4",
    face="right",
    color="#2a2a2c",
    icon="card with an arrow, moulded, raised",
    outline=[[91.39, 6.27], [94.56, 6.27], [94.56, 10.09], [92.3, 10.09], [91.39, 9.2]],
    line_mm=0.2,
    note="relief in the colour of the panel, not printed",
)

# ---------------------------------------------------------------------------------------------------------------- 6. SPARES, GAPS, BRIEF
SHOP = {}
for r in json.load(open(f"{RAW}/sources.json")):
    if "bigcommerce" in str(r.get("url")) and str(r.get("shows")).startswith("spare part "):
        number = r["shows"].split()[2].strip(":")
        SHOP.setdefault(number, (r["url"], str(r.get("page")).split("?")[0], r["shows"].split(": ", 1)[-1]))
for number, ids in dict(
    DAA1295="knob_big",
    DAA1294="knob_small",
    DAA1296="knob_medium",
    VEB1349="foot",
    DAC2817="key_isolate",
    DAC2815="key_source",
    DAC2811="key_quantize",
    DAC2813="key_auto",
    DNK6032="arrow_plate",
    DKN1237="usb_b",
    DKN1523="dc_jack",
    DSH1066="slide_switch",
    AKB7181=["rca_red", "rca_white"],
    DBN1008="flange_nut",
    DEC2920="jack_washer",
).items():
    if number in SHOP:
        P.spare(ids, number, *SHOP[number][:2], SHOP[number][2])
P.extra["inside"] = [
    dict(name=n, part_no=k, where=w)
    for n, k, w in (
        (
            "Main board assembly",
            "DWX3315",
            "flat on the base plate, carries all rear sockets, the rear switches and the card connector",
        ),
        ("Touch sensor board of the X-Pad", "DWX3316", "under the X-Pad film"),
        ("Panel board PNCE", "DWX3317", "under the control panel: key switches, meters, rotary controls, scene keys"),
        ("Switch board SSWB", "DWX3320", "under SETTING switch, RELEASE FX selector and lever"),
        ("Display board 7SEG", "DWX3323", "under the BPM window, in the holder DNK6049"),
        ("Holder of the lever", "DNK6025", "two springs DBH1790, DBH1791"),
        ("Reflector of the ring light", "DNK6027", "under the scene section"),
        ("Holder of the X-Pad film", "DNK6029", "under the X-Pad, with five lenses DNK6028"),
        ("Steel angle over the card connector", "DNF1895", "on the main board"),
        ("Steel stay of the input sockets", "DNF1896", "on the main board"),
    )
]
P.gaps = [
    "Thickness of the case walls, of the steel base and of the rear panel sheet: not stated anywhere, estimated or read from thin double lines.",
    "The INPUT LEVEL control is drawn without its shaft in the exploded view; it is taken as the same control and knob as OUTPUT LEVEL, as on every photo.",
    "Travel of the lever, of the RELEASE FX selector and of the keys: not stated; estimated from the free room of their openings.",
    "Depth of the cable hook: 12.85 mm from the isometric CAD drawing (overall depth 155.9 mm, published 157); the panel drawing of the manual shows it 3.4 mm deeper and is not used for it.",
    "The knobs are not drawn to scale in the manual's rear view (large ones 1.4 mm too low); their heights come from the exploded view and three solved photos.",
    "Hidden pieces of the friction knobs and of the ring light: their diameters are measured in the exploded view, their heights inside the unit are estimates.",
    "Inside: only the exploded views and shop pictures of single boards were found, no photo of an open unit; ribs, bosses and the tabs of the base plate are not measured.",
    "Two screws of the rear panel (x 198 and 209) and a small triangle are on every photo but not in the manual's drawing: measured on photos.",
    "Underside: one photo of a used unit, 768 px, straightened with the five screws of the exploded view: +-0.6 mm. Its number sticker is private and left out.",
]
P.brief = dict(
    summary="A desk effects unit in matt black ABS that leans 5.9 degrees toward the player: two glossy black face plates, a brushed arrow plate for the isolate section that points at a large round scene section (dark chrome ring, ten sector keys in a shallow dish, black ring, blue lit ring, large knob), and on the right a sunk matt field, curved like a cylinder of 200 mm radius, with the release lever.",
    start_from="The panel frame: x from the left, y along the panel, heights square to it from the top of the glossy plates. All pieces of the panel are given in it (assembly.json gives the place in plan and tilt 5.91 degrees). The case comes as two outlines to loft (3 degrees of draft); the thin slabs in its solids only stand for that loft.",
    new_shapes=[
        "Scene keys: ten 24 degree sectors of one shallow dish (0.90 mm high inside, 1.70 mm outside), straight words turned with each key.",
        "Arrow plate: brushed metal face with a 45 degree bevel, its tip lies in the gap of the chrome ring.",
        "Sunk right field: cylinder of radius 200 mm along x, 3.0 mm deep; the top edge of the right end wall follows it.",
        "Lit keys: milky bodies with a flat arc as top, a black printed field with see-through letters leaves a lit rim.",
        "Knobs: 24 or 12 flutes on a leaning side, white pointer ridge over the top edge and down the side.",
        "Cable hook on the rear: a tube with a face plate whose ends bend back.",
        "Words on the scene keys carry rot = degrees clockwise; the rect is the word before turning.",
    ],
)
P.play = [
    "INPUT LEVEL, OUTPUT LEVEL: level in and out; the two meters show it.",
    "QUANTIZE: the X-Pad plays in time with the beat (lit when on). NUDGE + / -: moves the timing of the X-Pad forward or back.",
    "AUTO: the unit finds the tempo by itself (70 to 180 BPM). TAP: tap at least twice to set it by hand. The display shows the BPM.",
    "SCENE FX: choose one of ten keys, five for BUILD UP (red, rear) and five for BREAK DOWN (blue, front); the large knob drives the effect, the ring round it lights red or blue. SUB PARAMETER 1 and 2 change its details.",
    "ISOLATE FX: ISOLATOR, CUT/ADD, TRANS/ROLL or GATE/DRIVE for the knobs LOW, MID, HI.",
    "FX SOURCE: INPUT and X-PAD choose what the effects work on.",
    "RELEASE FX: the selector chooses VINYL BRAKE, ECHO or BACK SPIN; pull the lever toward you to start it, let it go and all effects switch off. The red bar shows the pull.",
    "X-PAD FX: ROLL repeats the input; KICK, SNARE, CLAP, HI HAT play the sound of the chosen BANK (1 to 4, from the SD card); the place of the finger on the strip sets the speed of the repeat. PITCH and X-PAD LEVEL change it.",
    "HOLD keeps the sound going without a finger, with MUTE it silences a sound; OVERDUB records patterns on top, DELETE erases them.",
    "SETTING: DEFAULT or USER settings from the SD card.",
    "Rear: ON / STANDBY; CONNECTION for a SEND/RETURN loop (-10 dB) or between MASTER and amplifier (+4 dB); USB to a computer; SD card slot in the right end.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
