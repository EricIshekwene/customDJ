"""DJControl Mix Ultra packet.  Run:  python3 tools/packet.py [out folder]   (needs the private raw folder; see sources.json)

Where the numbers come from
  1. The quick start guide (last pages of the manual) holds a true-to-scale vector drawing: the top view and the rear view. Scale: the published width, 316 mm.
     It gives 173.9 mm depth and 44.1 mm height, the maker's dimension picture says 174 and 44.
  2. Seven real photos of four units were solved together (one camera each, 180 printed marks): printing, the caps, key heights. They showed that the scales of the
     volume faders and of the crossfader are printed otherwise than in the drawing; the packet follows the real units.
  3. One real photo of the underside, solved on the outline of the case and the four feet: feet, screws, labels, battery door.
Levels: z counts from the desk, h from the top face. The unit does not fold. It has a battery and a loose cover that is also the stand for a phone or tablet.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "hercules-djcontrol-mix-ultra"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ==== 1. SOURCES ============================================================================================================
MAN = "manual/HEAMSDJCRTL.pdf"
P.source(
    "Q1",
    MAN,
    page=61,
    title="Quick start guide (p.61 of the pdf): true-to-scale top view and rear view, vector",
    tag="drw",
    tol=0.25,
)
P.source("Q2", MAN, page=62, title="Quick start guide (p.62 of the pdf): 5 V 1.0 A, part number")
for p, t in (
    (4, "what is in the box"),
    (5, "cover on and off, seen from a corner"),
    (6, "cover turned over as a stand for a phone"),
    (7, "features"),
    (8, "deck: tempo, jog, lights"),
    (11, "battery light"),
    (12, "deck: keys and pads"),
    (18, "mixer"),
    (21, "rear: USB-C and switch"),
):
    P.source(f"M{p}", MAN, page=p, title=f"User manual p.{p}: {t}")
P.source(
    "BAX",
    url="https://www.bax-shop.co.uk/dj-controllers/hercules-djcontrol-mix-ultra-portable-dj-controller",
    kind="page",
    title="Shop page: 315 x 174 x 40 mm, cover 322 x 197 x 40 mm, 0.86 kg, cover 0.27 kg, battery up to 10 hours",
)
P.source(
    "REVIEW",
    url="https://www.bonedo.de/artikel/hercules-djcontrol-mix-ultra-test/",
    kind="page",
    title="Bonedo test with photos of every side",
)
for k, f, t in (
    ("DIM", "woodbrass_790c8a43", "Maker dimension picture: 316 x 174 x 44 mm"),
    ("TOP", "recordcase_Hercules-DJ-Control-Mix-Ultra-top-view", "Maker picture straight from above, lit"),
    (
        "HERO",
        "recordcase_Hercules-DJ-Control-Mix-Ultra-side-angle-view",
        "Maker picture from the front left, lit; stretched by 8.7 % in height",
    ),
    ("FRONT", "audiofanzine_hercules", "Maker picture from the front and above, lit"),
    ("REAR", "bonedo_Hercules_DJControl_Mix_Ultra.jpg", "Real photo from the rear and above, unlit"),
    ("UNDER", "bonedo_Hercules_DJControl_Mix_Ultra_12", "Real photo of the underside"),
    ("B3", "bonedo_Hercules_DJControl_Mix_Ultra_3.jpg", "Real photo: cover, cables and guide from the box"),
    ("B5", "bonedo_Hercules_DJControl_Mix_Ultra_5.", "Real close-up: mixer and right deck, lit"),
    ("B7", "bonedo_Hercules_DJControl_Mix_Ultra_7", "Real close-up: mixer and left deck, lit"),
    ("B8", "bonedo_Hercules_DJControl_Mix_Ultra_8", "Real photo from above, unit in the turned cover with a phone"),
    ("B9", "bonedo_Hercules_DJControl_Mix_Ultra_9", "Real photo from above, keys lit, tablet"),
    ("MAG", "exactdn_IMG_2787", "Real photo from above, unit in the turned cover, splitter cable"),
    ("MAGF", "exactdn_IMG_2788", "Real photo from the front, unit in the turned cover"),
    ("U43", "imageflux_2026_05_14_15_09_43", "Used unit: right deck close up, unlit"),
    ("U46", "imageflux_2026_05_14_15_09_46", "Used unit: mixer close up, unlit"),
    ("U49", "imageflux_2026_05_14_15_09_49", "Used unit: left deck close up, unlit"),
    ("U02", "imageflux_2026_05_14_15_10_02", "Used unit: underside, one end"),
    ("U05", "imageflux_2026_05_14_15_10_05", "Used unit: underside, middle"),
    ("U07", "imageflux_2026_05_14_15_10_07", "Used unit: underside, other end"),
    ("U19", "imageflux_2026_05_14_15_10_19", "Used unit: rear close up: port, switch, ribs, knobs from the side"),
    ("U22", "imageflux_2026_05_14_15_10_22", "Used unit: rear corner: jog rim and tempo cap from the side"),
    ("UCOV", "imageflux_2026_05_14_15_10_42", "Used unit with its cover on"),
    ("UTOP", "imageflux_IMG_1778739063698", "Used unit in its cover from above"),
    ("COV1", "co_hercules-djcontrol-mix-ultra-cover-1", "Maker picture: cover clipped on"),
    ("COV2", "co_hercules-djcontrol-mix-ultra-cover-2", "Maker picture: unit in the turned cover with a phone"),
    ("COVT", "sonovente_101558_3.jpg", "Maker picture: cover on, straight from above"),
):
    P.source(k, next(r["file"] for r in P.saved if os.path.basename(r["file"]).startswith(f)), title=t)
REAL = "MAG+B8+B7+U43+U46+U49"  # the real photos that were solved together
S = REAL

# ==== 2. BODY ===============================================================================================================
W, D = pub(316, "DIM"), drw(173.88, "Q1", "outline of the case at the scale of the published width; published 174", 0.2)
H = drw(27.03, "Q1", "desk to top face, rear view", 0.2)
FOOT, SEAM = drw(1.5, "Q1", "rubber feet, rear view", 0.15), drw(
    10.01, "Q1", "lower edge of the white shell above the desk", 0.15
)
CX, CY = 158.0, 86.94
WHITE, WALL, INK, ORANGE, GREY = "#ecebe8", "#e2e0dc", "#2a2a31", "#f39a1d", "#c1beb4"
BLACK, MILK = "#1d1d1f", "#8b9aa1"
P.identity = dict(
    brand="Hercules",
    model="DJControl Mix Ultra",
    maker="Guillemot Corporation",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2025, "REVIEW", "reviews of January and February 2025; announced for the turn of the year", 1),
    status="current",
    naming='Show as "in the style of a small 2-channel Bluetooth controller with a battery"; never as the maker\'s product.',
    product_no="5063590 on the type label, 5063592 in the guide",
    colours=["white with orange base"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(6.9, "Q1", "corner of the outline", 0.3),
    published=dict(
        width_mm=W, depth_mm=pub(174, "DIM"), height_mm=pub(44, "DIM", "to the top of the knobs"), weight_kg=tp(0.86, "BAX")
    ),
    measured=dict(
        overall_height_mm=drw(44.1, "Q1", "desk to the top of the browser knob, rear view", 0.2),
        seam_above_desk_mm=SEAM,
        tray_bottom_above_desk_mm=FOOT,
        end_wall_lean_deg=drw(3.0, "Q1", "0.87 over 16.5 mm; the walls lean out toward the desk", 0.3),
        top_edge_round_mm=drw(0.5, "Q1", None, 0.2),
    ),
    feet=dict(
        count=4,
        shape="square 27.3 mm, corner radius 2.3",
        centres_mm=[[53.8, 25.7], [262.2, 25.7], [53.8, 147.8], [262.2, 147.8]],
    ),
    engine=dict(
        body_color=WALL,
        face_color=WALL,
        top_color=WHITE,
        legend_color=INK,
        legend_dim_color=INK,
        top_roughness=0.5,
        top_metalness=0.0,
        body_roughness=0.5,
        edge_round_mm=0.5,
    ),
    two_tone=dict(
        z_below_mm=10.01,
        color=ORANGE,
        note="everything under the white shell is the orange tray; its middle part reaches up to z 19 at the rear",
    ),
)
P.materials = [
    dict(part="top shell", material="ABS (est)", finish="satin white", color=WHITE, src="MAG"),
    dict(part="bottom tray", material="ABS (est)", finish="satin orange, fine grain", color=ORANGE, src="UNDER"),
    dict(part="key caps", material="milky translucent plastic, black printed top", finish="satin", color=MILK, src="U49"),
]
P.specs = dict(
    power="USB-C, 5 V 1.0 A; built-in rechargeable battery, up to 10 hours",
    wireless="Bluetooth LE, 2402 to 2480 MHz, at most 5 mW",
    weight_kg=0.86,
    audio="none: the sound comes from the phone, the splitter cable gives speakers and headphones",
    jog="touch-sensitive",
    pads="16",
    software="djay app",
)
P.io = [
    dict(panel="rear", what="USB type C, charging and USB", count=1),
    dict(panel="rear", what="on / off slide switch", count=1),
]
P.check("depth of the case in the drawing, scale taken from the width", 173.88, 174, "DIM", 0.5)
P.check("overall height in the drawing, desk to knob tops, same scale", 44.1, 44, "DIM", 0.7)
P.check("height of the USB-C opening in the drawing (standard shell 3.16 plus its gap)", 4.09, 3.96, "Q1", 5)
P.check("distance of the middles of the two rear feet: photo of the underside against the rear drawing", 206.2, 208.4, "Q1", 1.5)

# ==== 3. WHERE EVERYTHING STANDS (mm on the top face: x from the left edge, y from the rear edge) ===========================
DECKS = (("deck_left", "deck 1", 0.0, 67.55, 15.57, 24.2), ("deck_right", "deck 2", 201.3, 248.62, 300.43, 24.2))
JOG_Y = 53.8
COLS = [38.1 + 20.24 * i for i in range(4)]
DKEYS = dict(
    shift=("key_shift", 15.84, 121.42),
    sync=("key_sync", 15.84, 131.99),
    cue=("key_cue", 15.84, 144.26),
    play=("key_play", 15.84, 160.23),
)
MODES = (
    ("mode_hotcue", "hot cue", "pitch play"),
    ("mode_loop", "loop", "bounce loop"),
    ("mode_fx", "fx", "slicer"),
    ("mode_neural", "Neural Mix", "sampler"),
)
MODE_Y, PAD_Y = 121.42, (137.84, 158.09)
KNOBS = (
    ("high_1", 127.76, 14.39, "high / gain", "High or gain, deck 1", "11", 0),
    ("mid_1", 127.76, 39.58, "mid", "Mid, deck 1", "12", 0),
    ("low_1", 127.76, 64.68, "low", "Low, deck 1", "13", 0),
    ("high_2", 188.24, 14.39, "high / gain", "High or gain, deck 2", "11", 0),
    ("mid_2", 188.24, 39.58, "mid", "Mid, deck 2", "12", 0),
    ("low_2", 188.24, 64.68, "low", "Low, deck 2", "13", 0),
    ("master", 158.0, 65.19, "master", "Master volume", "18", 0),
)
FILTERS = (("filter_1", 127.94, 89.93, "Filter, deck 1"), ("filter_2", 188.25, 89.93, "Filter, deck 2"))
BROWSER = (158.0, 24.19)
ROUND = dict(
    load_1=("key_load", 147.05, 10.9),
    load_2=("key_load", 168.95, 10.9),
    neural_mix=("key_neural", 158.0, 46.8),
    phones_1=("key_phones", 147.05, 89.9),
    phones_2=("key_phones", 168.95, 89.9),
)
VOL = (("volume_1", 127.8, "Volume, deck 1"), ("volume_2", 188.2, "Volume, deck 2"))
SCREWS = (
    (16.5, 13.2),
    (299.5, 13.2),
    (102.1, 37.1),
    (213.9, 37.1),
    (158.0, 95.2),
    (57.6, 106.5),
    (258.4, 106.5),
    (123.2, 157.9),
    (192.8, 157.9),
)
FEET = ((53.77, 25.7), (262.23, 25.7), (53.77, 147.8), (262.23, 147.8))
USB_X, SW_X, PORT_Z = 176.98, 138.98, 12.95


# ==== 4. SHAPES =============================================================================================================
def corners(w, d, r, n=6):
    L = []
    for x, y, a in (
        (-w / 2 + r, -d / 2 + r, 180),
        (w / 2 - r, -d / 2 + r, 270),
        (w / 2 - r, d / 2 - r, 0),
        (-w / 2 + r, d / 2 - r, 90),
    ):
        L += [
            [round(x + r * math.cos(math.radians(a + 90 * i / n)), 3), round(y + r * math.sin(math.radians(a + 90 * i / n)), 3)]
            for i in range(n + 1)
        ]
    return L


def seat(o, e, n):
    """place of a solid on a slanted face: o = a point of the face, e = the direction it is pulled along, n = the way out of the face"""
    unit = lambda v: [q / math.hypot(*v) for q in v]
    cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    n = unit(n)
    up = unit([-n[2] * n[0], -n[2] * n[1], 1 - n[2] ** 2])
    turn = math.degrees(math.atan2(sum(a * b for a, b in zip(e, cross(n, up))), sum(a * b for a, b in zip(e, up))))
    return dict(at=[round(v, 3) for v in o], axis=[round(v, 5) for v in n], turn=round(turn, 2))


on_wheel = lambda deg, r, h: [r * math.sin(math.radians(deg)), -r * math.cos(math.radians(deg)), h]


def valleys(count, low, high, wide, short, d):
    """count creases round a wheel: a valley along the line low to high (deg, r, h), its wide face passes through the point wide, its short face through short"""
    L = []
    for k in range(count):
        a, b, c, g = (on_wheel(q[0] + 360 * k / count, q[1], q[2]) for q in (low, high, wide, short))
        sub = lambda p, q: [i - j for i, j in zip(p, q)]
        cross = lambda p, q: [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]]
        unit = lambda v: [i / math.hypot(*v) for i in v]
        dot = lambda p, q: sum(i * j for i, j in zip(p, q))
        u, mid = unit(sub(b, a)), [(i + j) / 2 for i, j in zip(a, b)]
        n = unit(cross(u, sub(c, a)))
        n = [-q for q in n] if dot(n, a) < 0 else n
        across = unit([i - dot(sub(c, a), u) * j for i, j in zip(sub(c, a), u)])
        w = sub(g, mid)
        up = dot(w, n) / abs(dot(w, across))
        L.append(
            dict(
                pts=[
                    [0, 0],
                    [22, 0],
                    [22, 9],
                    [round(-9 / max(up, 0.5), 3), 9],
                    [round(-9 / max(up, 0.5), 3), round(9 / max(up, 0.5) * up, 3)],
                ],
                d=d,
                cut=True,
                **seat(mid, u, n),
            )
        )
    return L


mirror = lambda L: [[-a, b] for a, b in L[::-1]] + [list(q) for q in L]
through = lambda outline, x, y: dict(xy=outline, h=8, at=[round(x - CX, 2), round(y - CY, 2), 12], cut=True)
round_hole = lambda dia, x, y: dict(cyl=[dia, 8], at=[round(x - CX, 2), round(y - CY, 2), 12], cut=True)

# ==== 5. PIECES =============================================================================================================
# ---- case ------------------------------------------------------------------------------------------------------------------
TR = lambda y: round(y - CY, 2)
tray = [
    dict(inset=[[1.34, 0], [0.62, 0.3], [0.34, 0.95], [0, 7.9]], w=306.46, d=164.4, r=4.2, at=[0, TR(86.75), 0]),
    dict(xy=corners(311.6, 162.0, 4, 2), h=1.0, at=[0, TR(90.5), 7.7]),
]
tray += [dict(xy=corners(w_, 8, 0.5, 1), h=1.0, at=[round(x - CX, 2), TR(6.0), 7.7]) for x, w_ in ((54.0, 103.6), (262.0, 103.6))]
tray += [
    dict(
        side=[
            [TR(1.2), 17.5],
            [TR(1.5), 8.5],
            [TR(3.6), 0.9],
            [TR(4.6), 0],
            [TR(6.2), 0],
            [TR(6.2), 7.75],
            [TR(9.4), 7.75],
            [TR(9.4), 17.5],
        ],
        w=120,
        within=dict(pts=[[-51.2, -1], [-51.2, 8.5], [-45.4, 17.4], [45.4, 17.4], [51.2, 8.5], [51.2, -1]], d=400),
    )
]
tray += [dict(cyl=[6.6, 7.0], at=[round(x - CX, 2), TR(y), -0.5], cut=True) for x, y in SCREWS]
tray += [
    dict(xy=corners(45.0, 24.9, 0.3), h=1.1, at=[0.3, TR(125.6), -0.5], cut=True),
    dict(
        side=[[TR(0), -1], [TR(0), 7.6], [TR(6.2), 7.6], [TR(6.2), 1.3], [TR(43.3), 1.3], [TR(43.3), -1]],
        w=62.5,
        at=[round(59.1 - CX, 2), 0, 0],
        cut=True,
    ),
]
tray += [
    dict(
        inset=[[0, 0], [0.7, 0.9], [1.65, 2.3]],
        w=w_,
        d=10.6,
        r=5.3,
        at=[round(x - CX, 2), TR(1.0), round(PORT_Z - 1.5, 2)],
        axis=[0, 1, 0],
        cut=True,
    )
    for x, w_ in ((USB_X, 19.8), (SW_X, 19.8))
]
tray += [
    dict(
        inset=[[0, 0], [0, 6]],
        w=9.92,
        d=4.09,
        r=2.045,
        at=[round(USB_X - CX, 2), TR(2), round(PORT_Z - 1.5, 2)],
        axis=[0, 1, 0],
        cut=True,
    ),
    dict(
        inset=[[0, 0], [0, 1.6]],
        w=14.01,
        d=5.01,
        r=2.5,
        at=[round(SW_X - CX, 2), TR(3.0), round(PORT_Z - 1.5, 2)],
        axis=[0, 1, 0],
        cut=True,
    ),
]
P.part(
    "bottom_tray",
    "Bottom tray, orange",
    "chassis",
    dict(
        w=drw(306.46, "Q1", "tray body at z 9; its flange inside the white shell is 312 wide", 0.2),
        d=photo(164.4, "UNDER", "tray body, 4.5 to 168.9 from the rear edge", 1),
        h=drw(17.5, "Q1", "flat underside z 1.5 to the top of the raised rear middle, z 19", 0.2),
    ),
    dims=dict(
        body_h=drw(8.5, "Q1", "underside to the white shell", 0.15),
        corner_r=photo(4.2, "UNDER+REAR", "front corners from below, rear corners from behind", 1.2),
        rear_middle_w=drw(102.7, "Q1", "at its foot; 92.6 at the top, 45-degree-like slanted ends", 0.2),
        rear_middle_top_z=drw(19.0, "Q1", None, 0.15),
        screw_hole_dia=photo(6.6, "UNDER", "nine round holes", 0.3),
        label_window=[45.0, 24.9],
        label_window_depth=est(0.6, "low step seen on the photo", 0.3),
        dish_w=photo(19.8, "REAR+U19", "outer edge of the two oval dishes in the rear", 0.5),
        dish_h=photo(10.6, "REAR+U19", None, 0.6),
        dish_floor_w=drw(16.5, "Q1", "flat floor of the dish", 0.3),
        dish_floor_h=drw(7.45, "Q1", None, 0.2),
        dish_depth=est(2.3, "sloped edge 1.7 wide seen at about 45 degrees", 0.6),
        wall=est(1.8, "inside not visible", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="the flat underside, 1.5 above the desk",
        what="low tray with a soft lower edge, the flange that carries the white shell, the raised middle of the rear wall with two oval dishes, nine screw holes, a sunk field for the serial label and the seat of the battery door",
        solids=tray,
        c="drw",
        src="Q1+UNDER+U19+REAR",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=ORANGE,
    finish="satin, fine grain on the underside",
    detail=[
        "Seen from behind, the orange middle of the rear wall rises between the slanted ends of the white shell up to a level line at z 19; port and switch lie in it.",
        "The tray stands back under the white shell: 4.8 mm at both ends and the front.",
        "A small moulded ring 4.7 mm wide lies 9 mm behind the middle screw.",
        "The battery door is a piece of its own (battery_door).",
    ],
    refs=[
        ("UNDER", "whole underside"),
        ("U19", "raised rear middle with both dishes"),
        ("REAR", "rear wall"),
        ("Q1", "rear view"),
        ("U05", "underside of another unit"),
    ],
    build=[
        "Body 306.5 x 164.4 mm, 8.5 high, lower edge rounded 1 mm.",
        "Raise the rear middle to z 19.",
        "Sink two oval dishes 2.3 deep, then the USB opening and the slot of the switch.",
        "Nine holes 6.6 mm for the screws, the sunk label field, the seat of the battery door.",
    ],
    unknown=["wall thickness, ribs, board and battery inside"],
)
DY = lambda y: round(y - 23.7, 2)
P.part(
    "battery_door",
    "Battery door",
    "panel",
    dict(
        w=photo(61.8, "UNDER+REAR", "x 28.2 to 90.0; the drawing shows 28.5 to 88.1", 1),
        d=photo(38.6, "UNDER", "from the rear wall of the tray to its front groove at y 43", 0.8),
        h=drw(7.5, "Q1", "its upright part closes the rear wall of the tray up to the white shell", 0.5),
    ),
    dims=dict(
        plate_t=est(1.2, "thickness not visible", 0.5),
        groove_w=drw(0.5, "Q1", "line round the door", 0.15),
        grip_ribs=photo(3, "REAR", "fine upright ribs on its rear face at x 53.2, 57.6 and 62.2", 0),
    ),
    profile=dict(
        kind="solids",
        base="the flat underside",
        what="an L: the plate in the underside and a low upright part in the rear wall, which follows the rounded lower edge of the tray",
        solids=[
            dict(
                side=[
                    [DY(4.55), 7.5],
                    [DY(4.89), 0.95],
                    [DY(5.17), 0.3],
                    [DY(5.89), 0],
                    [DY(43), 0],
                    [DY(43), 1.2],
                    [DY(6.1), 1.2],
                    [DY(6.0), 7.5],
                ],
                w=61.8,
            )
        ]
        + [
            dict(path=[[round(x - 59.1, 2), DY(4.75), 1.6], [round(x - 59.1, 2), DY(4.55), 7.2]], dia=0.7)
            for x in (53.2, 57.6, 62.2)
        ],
        c="photo",
        src="UNDER+REAR",
        tol=0.8,
    ),
    look=dict(type="panel"),
    material="ABS (est), as the tray",
    colour=ORANGE,
    finish="satin, fine grain",
    detail=[
        "Flush with the underside and the rear of the tray, only a fine groove shows. The rubber foot at the rear left (seen from above) is stuck on it."
    ],
    refs=[
        ("UNDER", "rectangle round the foot at the upper right"),
        ("REAR", "its grooves and three ribs in the rear wall"),
        ("Q1", "grooves in the rear view"),
        ("U02", "the door on another unit"),
    ],
    build=["Flat plate with a low upright rear part, let into the tray.", "0.5 mm groove on all sides."],
    unknown=["how it is held", "the battery behind it"],
)

SHELL = [
    dict(inset=[[0, 0], [0.87, 16.54], [1.0, 16.86], [1.37, 17.02]], w=316, d=173.88, r=6.9),
    dict(xy=corners(311.8, 169.7, 4.8), h=15.0, at=[0, 0, -1], cut=True),
    dict(
        pts=[[-51.36, -1], [-51.36, 0], [-45.16, 8.86], [-44.6, 9.0], [44.6, 9.0], [45.16, 8.86], [51.36, 0], [51.36, -1]],
        d=16,
        at=[0, TR(0), 0],
        cut=True,
    ),
]
SHELL += [
    through(corners(17.6, 5.9, 0.7), x + q, y)
    for q in (0, 201.3)
    for x, y in [(15.84, 121.42), (15.84, 131.99)] + [(c, MODE_Y) for c in COLS]
] + [through(corners(17.6, 13.3, 0.7), 15.84 + q, y) for q in (0, 201.3) for y in (144.26, 160.23)]
SHELL += (
    [through(corners(17.6, 17.6, 0.7), c + q, y) for q in (0, 201.3) for c in COLS for y in PAD_Y]
    + [round_hole(8.1, x, y) for _, x, y in ROUND.values()]
    + [round_hole(78.9, d[3], JOG_Y) for d in DECKS]
    + [round_hole(2.7, x, y) for x, y in ((97.6, 11.2), (219.0, 11.3))]
)
SHELL += (
    [through(corners(3.04, 60.68, 0.3, 2), d[4], 53.73) for d in DECKS]
    + [through(corners(2.49, 34.96, 0.3, 2), x, 129.09) for _, x, _ in VOL]
    + [through(corners(33.96, 2.5, 0.3, 2), 158, 159.1)]
)
SHELL += [dict(box=[1.0, 180, 1.0], at=[s * 44.8, 0, 16.5], cut=True) for s in (-1, 1)] + [
    dict(box=[1.0, 1.4, 18], at=[s * 44.8, round(t * 86.94, 2), -0.3], cut=True) for s in (-1, 1) for t in (-1, 1)
]
SHELL += [
    dict(pts=[[-0.5, 9.0], [0.5, 9.0], [0.12, 15.2], [-0.12, 15.2]], d=1.2, at=[u, -86.35, 0])
    for u in (-9.3, -4.65, 0, 4.65, 9.3)
]
P.part(
    "top_shell",
    "Top shell, white, with its four walls",
    "chassis",
    dict(w=W, d=D, h=drw(17.02, "Q1", "z 10.01 to 27.03", 0.15)),
    dims=dict(
        corner_r=drw(6.9, "Q1", None, 0.3),
        wall=photo(2.1, "UNDER", "white rim seen from below, 1.9 to 2.2", 0.3),
        width_at_top=drw(314.3, "Q1", "between the ends of its rounded top edge", 0.2),
        seam_x=[113.2, 202.8],
        seam_w=drw(1.0, "Q1", "the two grooves between decks and mixer", 0.2),
        seam_depth=est(0.5, "fine dark line on the photos", 0.3),
        rear_cutout_w=drw(102.7, "Q1", "at the lower edge; 92 at z 19", 0.2),
        rear_cutout_top_z=drw(19.02, "Q1", None, 0.15),
        rib_count=photo(5, "REAR+U19", "counted", 0),
        rib_pitch=photo(4.65, "REAR", None, 0.3),
        rib_h=photo(6, "U19+REAR", "from the lower edge up, narrowing", 1),
    ),
    profile=dict(
        kind="solids",
        base="its lower edge, 10.01 above the desk",
        what="rounded block with leaning walls, hollow, the cut-out in the rear wall, one opening for every key, slot and jog, two grooves over top and walls, five ribs at the rear",
        solids=SHELL,
        section=[[-86.94, 0], [-86.07, 16.54], [-85.57, 17.02], [85.57, 17.02], [86.07, 16.54], [86.94, 0]],
        section_is="cut across the depth: y from the middle, height above the lower edge",
        c="drw",
        src="Q1+UNDER+U19",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=f"{WHITE} top, {WALL} walls",
    finish="satin white",
    detail=[
        "Two straight grooves divide the top and the front and rear walls into left deck, mixer and right deck. They may be the joints of three separate shells; the photos do not decide it.",
        'The end walls are plain. Front and rear carry logo zones only, and the rear middle the battery sign and "on - off".',
        "Five upright ribs in the lower half of the rear middle: the grip for taking the cover off.",
        "A small dark nick shows at the lower edge of the front wall at each groove.",
    ],
    refs=[
        ("TOP", "whole top face"),
        ("U43", "openings, right deck, in daylight"),
        ("U46", "mixer in daylight"),
        ("U22", "corner, rear wall and slanted end of the cut-out"),
        ("UNDER", "thickness of the wall"),
        ("Q1", "top and rear view"),
    ],
    build=[
        "Rounded block 316 x 173.9 mm, walls leaning 3 degrees, top edge rounded 0.5 mm.",
        "Shell it, 2.1 mm.",
        "Cut the rear middle with slanted ends.",
        "Cut the openings from assembly.json.",
        "Two grooves 1 mm wide.",
        "Print the artwork.",
    ],
    unknown=["whether it is one moulding or three", "ribs and posts inside"],
)
P.part(
    "foot",
    "Rubber foot, square",
    "foot",
    dict(w=drw(27.28, "Q1", "rear view", 0.15), d=photo(26.9, "UNDER", "as wide as deep within the error", 0.5), h=FOOT),
    dims=dict(corner_r=photo(2.3, "UNDER", None, 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0.15, 0], [0, 0.2], [0, 1.5]], w=27.28, d=27.28, r=2.3)],
        c="drw",
        src="Q1+UNDER",
        tol=0.2,
    ),
    look=dict(type="foot"),
    material="rubber or foam",
    colour="#3a393b",
    finish="matt black",
    refs=[("UNDER", "four feet from below"), ("Q1", "two feet in the rear view"), ("U02", "foot of another unit")],
    build=["Flat square pad with rounded corners, stuck on."],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=photo(4.6, "UNDER", "black head inside the hole", 0.5), h=est(1.8, "usual head of a 2.6 to 3 mm screw", 0.5)),
    dims=dict(
        hole_dia=photo(6.6, "UNDER", None, 0.3),
        head_below_underside=est(5.0, "the head is hidden behind the edge of the hole by about 3 mm in the slanted photo", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="the outer face of the head; the screw lies behind it",
        solids=[
            dict(rz=[[0, -1.8], [2.3, -1.8], [2.3, -0.7], [1.8, -0.2], [1.0, 0], [0, 0]]),
            dict(box=[2.6, 0.55, 2], at=[0, 0, -0.9], cut=True),
            dict(box=[0.55, 2.6, 2], at=[0, 0, -0.9], cut=True),
        ],
        c="est",
        src="UNDER",
        tol=0.5,
    ),
    look=dict(type="screw", head="pan", drive="cross"),
    material="steel, black",
    colour="#26241f",
    finish="black, cross recess",
    refs=[("UNDER", "nine screws in deep holes"), ("U05", "the same on another unit")],
    build=["Nine holes 6.6 mm wide, a black pan head with a cross recess in each."],
    unknown=["thread and length"],
)
film = est(0.1, "printed film", 0.05)
P.part(
    "label_type",
    "Type label",
    "label",
    dict(w=photo(79.3, "UNDER", None, 0.6), d=photo(48.2, "UNDER", None, 0.6), h=film),
    dims=dict(corner_r=photo(1.8, "UNDER", None, 0.5)),
    look=dict(type="label"),
    material="printed film",
    colour="#f7f7f5",
    finish="satin white, black print",
    printed="maker logo zone (leave blank) at the upper left; GUILLEMOT CORPORATION; Model No: DJCONTROL MIX ULTRA; the name in Chinese; Contains FCC ID and IC numbers; CAN ICES-003(B) / NMB-003(B); a line of Japanese; approval marks (leave blank); Made in China, Power 5V 1.0A; 5063590",
    refs=[("UNDER", "readable"), ("U05", "the same label on another unit")],
    build=["Thin rounded sheet, stuck to the flat underside."],
)
P.part(
    "label_serial",
    "Serial label in its sunk field",
    "label",
    dict(w=photo(45.0, "UNDER", None, 0.5), d=photo(20.2, "UNDER", None, 0.5), h=film),
    dims=dict(corner_r=photo(1.5, "UNDER", None, 0.5)),
    look=dict(type="label"),
    material="printed film",
    colour="#f7f7f5",
    finish="satin white",
    printed="bar code and number: blank in the photo; use a made-up pattern",
    refs=[("UNDER", "white field near the front edge"), ("U05", "another unit")],
    build=["Thin sheet in the sunk field 45 x 24.9 mm."],
)
P.part(
    "label_qc",
    "Inspection sticker",
    "label",
    dict(w=photo(12.1, "UNDER", None, 0.4), d=photo(8.1, "UNDER", None, 0.4), h=film),
    dims=dict(corner_r=photo(4.0, "UNDER", "oval", 0.4)),
    look=dict(type="label"),
    material="printed film",
    colour="#f1efe6",
    finish="satin",
    printed="Q.C. PASSED 2 in a thin oval line",
    refs=[("UNDER", "small oval in front of the type label"), ("U05", "another unit")],
    build=["Thin oval sheet."],
)
BANDSRC = "fine lines on all sides show in the photos; the step itself is too small to measure"
for id, name, w, d, holes in (
    ("band_deck", "Grey band across a deck", 111.7, 9.2, []),
    ("band_mixer", "Grey field behind the filter knobs", 88.6, 24.5, [(147.05, 89.9, 8.2), (168.95, 89.9, 8.2)]),
):
    P.part(
        id,
        name,
        "panel",
        dict(w=drw(w, "Q1", None, 0.3), d=drw(d, "Q1", None, 0.3), h=est(0.05, BANDSRC, 0.1)),
        dims=dict(edge_line=photo(0.2, "U46+B5", "fine line round it", 0.1)),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    xy=corners(w, d, 0.1, 1),
                    holes=[
                        [
                            [
                                round(x - CX + r / 2 * math.cos(a / 12 * math.pi), 2),
                                round(y - 89.85 + r / 2 * math.sin(a / 12 * math.pi), 2),
                            ]
                            for a in range(24)
                        ]
                        for x, y, r in holes
                    ],
                    h=0.05,
                )
            ],
            c="drw",
            src="Q1+U46",
            tol=0.3,
        ),
        look=dict(type="panel"),
        material="ABS (est), painted or an inlay",
        colour=GREY,
        finish="satin warm grey",
        detail=["In daylight a warm grey; in the maker pictures a pale grey with a shine across it."],
        refs=[("U46", "edge lines of the field"), ("B5", "field and band in raking light"), ("TOP", "all three bands")],
        build=["Flat field, level with the top face, a fine line at its edges."],
        unknown=["whether paint or a separate inlay"],
    )
P.part(
    "fader_body",
    "Black fader under a tempo slot",
    "other",
    dict(w=drw(3.04, "Q1", "slot width", 0.2), d=drw(60.7, "Q1", "slot length", 0.3), h=est(5, "hidden", 3)),
    profile=dict(kind="solids", solids=[dict(box=[5, 62.6, 5])], c="est", src="U49", tol=1),
    look=dict(type="other"),
    material="not visible",
    colour="#0a0a0b",
    finish="matt black",
    detail=["Through the slot one sees only black; at the rear end a grey end of about 1 mm shows."],
    refs=[("U49", "slot of the left tempo fader"), ("U43", "slot of the right one")],
    build=["A black strip under the slot, 1 mm larger on every side."],
    unknown=["kind and size of the fader"],
)
P.part(
    "fader_body_short",
    "Black fader under a volume slot",
    "other",
    dict(w=drw(2.49, "Q1", "slot width", 0.2), d=drw(34.96, "Q1", "slot length", 0.3), h=est(5, "hidden", 3)),
    profile=dict(kind="solids", solids=[dict(box=[4.5, 37, 5])], c="est", src="U46", tol=1),
    look=dict(type="other"),
    material="not visible",
    colour="#0a0a0b",
    finish="matt black",
    refs=[("U46", "both volume slots"), ("MAG", "slots from above")],
    build=["A black strip under the slot, 1 mm larger on every side."],
    unknown=["kind and size of the fader"],
)
P.part(
    "xfader_body",
    "Crossfader under its slot: black middle, white ends",
    "other",
    dict(w=photo(28.0, REAL, "black part, x 143.8 to 171.8", 0.4), d=drw(2.5, "Q1", "slot width", 0.2), h=est(5, "hidden", 3)),
    dims=dict(white_end=photo(3.0, REAL, "white shelf at each end of the slot, a little below the cover", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[28.0, 4.5, 4.6]),
            dict(box=[4, 4.5, 5.0], at=[-16, 0, 0], colour="#d9d8d4"),
            dict(box=[4, 4.5, 5.0], at=[16, 0, 0], colour="#d9d8d4"),
        ],
        c="photo",
        src=REAL,
        tol=0.4,
    ),
    look=dict(type="other"),
    material="not visible",
    colour="#0a0a0b",
    finish="matt black",
    refs=[("U46", "slot with its white ends"), ("MAG", "the same from above")],
    build=["A black strip 28 mm long under the slot; at both ends 3 mm of white shelf."],
    unknown=["kind and size of the fader"],
)
P.part(
    "led",
    "Small light",
    "led",
    dict(dia=photo(2.5, "U49+U43+TOP", "round lens", 0.3), h=est(0.2, "lies about level with the top face", 0.2)),
    dims=dict(opening_dia=photo(2.7, "U49", None, 0.3)),
    profile=dict(
        kind="solids", base="the top face", solids=[dict(cyl=[2.5, 1.7], at=[0, 0, -1.7])], c="photo", src="U49", tol=0.3
    ),
    look=dict(type="led", color="#a6e22e"),
    material="clear plastic",
    colour="#5b4745 when off",
    finish="gloss",
    light=dict(
        colour="battery: green, yellow or orange, red by charge; Bluetooth: blue", where="the lens", off="dark reddish brown"
    ),
    refs=[
        ("U49", "battery light, off"),
        ("U43", "Bluetooth light, off"),
        ("B5", "Bluetooth light, blue"),
        ("M11", "colours of the battery light"),
    ],
    build=["Round lens in a hole of the cover."],
)

# ---- jog -------------------------------------------------------------------------------------------------------------------
P.part(
    "jog_collar",
    "White collar round the jog wheel",
    "panel",
    dict(dia=drw(82.37, "Q1", "foot of the slope", 0.2), h=drw(1.18, "Q1", "inner edge above the top face", 0.15)),
    dims=dict(inner_dia=drw(78.84, "Q1", None, 0.2)),
    profile=dict(
        kind="revolve",
        what="ring, height above the top face; below 0 the white floor under the wheel",
        rz=[[41.18, 0], [40.62, 0.1], [39.42, 1.18], [39.42, -1.0], [36, -1.0], [36, -1.4], [41.18, -1.4], [41.18, 0]],
        c="drw",
        src="Q1",
        tol=0.2,
    ),
    look=dict(type="panel"),
    material="ABS (est), one moulding with the shell",
    colour=WHITE,
    finish="satin white",
    refs=[("U22", "collar from the side"), ("U43", "collar from above"), ("Q1", "rear view")],
    build=["Part of the shell: a ring that rises at 45 degrees to the edge of the opening."],
    unknown=["depth of the floor under the wheel"],
)
RZ = [
    [0, 1.3],
    [38.5, 1.3],
    [38.75, 1.5],
    [38.75, 3.2],
    [38.3, 3.95],
    [37.25, 4.1],
    [33.95, 10.0],
    [33.6, 10.2],
    [33.1, 10.1],
    [33.0, 9.7],
    [32.6, 9.7],
    [32.58, 10.1],
    [0, 10.1],
]
FACETS = valleys(13, (0, 37.2, 4.2), (-18, 33.3, 9.9), (-24, 34.3, 9.4), (-8, 33.95, 9.9), 13.6)
P.part(
    "jog_rim",
    "Jog wheel, rim with twisted facets",
    "jog",
    dict(
        dia=drw(77.5, "Q1", "widest line, the upright band", 0.4),
        top_dia=drw(67.6, "Q1", "upper lip", 0.3),
        h=drw(10.2, "Q1", "lip above the top face", 0.15),
    ),
    dims=dict(
        opening_dia=drw(78.9, "Q1", "hole in the cover", 0.3),
        band_top_h=drw(4.0, "Q1", "upright band, above it the slope", 0.2),
        facet_count=photo(13, "U43+B7", "counted on the unrolled photos", 0),
        facet_pitch_deg=photo(27.7, "U43+B7+UTOP", "360 / 13", 0.3),
        blade_turn_deg=photo(18, "U43+B7", "the upper end of each crease lies this much further anticlockwise", 2),
        crease_depth_top=est(
            0.7, "the crease is deepest under the lip and runs out at the band; depth judged by the shading", 0.4
        ),
        short_face_deg=est(10, "width of the darker face beside the crease under the lip; it narrows to nothing at the band", 4),
    ),
    profile=dict(
        kind="revolve",
        what="turned outline (radius, height above the top face), then 13 creases across the slope, each with a wide and a short face",
        rz=RZ,
        solids=[dict(rz=[[0, 3.6], [37.45, 3.6], [37.25, 4.1], [33.95, 9.95], [0, 9.95]])]
        + FACETS
        + [
            dict(rz=[[0, 1.3], [38.5, 1.3], [38.75, 1.5], [38.75, 3.2], [38.3, 3.95], [37.3, 4.15], [0, 4.15]]),
            dict(
                rz=[
                    [32.55, 9.0],
                    [33.6, 9.0],
                    [34.1, 9.65],
                    [33.95, 10.0],
                    [33.6, 10.2],
                    [33.1, 10.1],
                    [33.0, 9.7],
                    [32.55, 9.7],
                    [32.55, 9.0],
                ]
            ),
        ],
        c="drw",
        src="Q1+U43+U22",
        tol=0.3,
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact cone_twisted",
        facets=13,
        facet_twist_deg=18,
        rim_color="#17181b",
        top_color="#1f1f20",
        top_finish="fine grooves",
        hub_dia=13.08,
        hub_color="#f59a0e",
        centre_dot_dia=1.7,
        centre_dot_color="#d9dfe2",
    ),
    material="plastic",
    colour="#17181b",
    finish="satin black slope, fine grain",
    detail=[
        "The same piece on both decks; the facets turn the same way.",
        "Thirteen creases wind round the slope like a slow screw. Each starts in a point just above the band and gets deeper up to the lip. On its clockwise side lies a short triangular face, point down; on the other side a wide face that swells softly to the next crease.",
        "In a finished model the wide faces are gently bent, not flat: they follow the round band at the bottom and the round lip at the top.",
        "The same idea as on the DJControl Mix, 40 % larger.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, note="turns without end; touch-sensitive"),
    mount="stands in the round opening of the collar",
    refs=[
        ("U22", "rim from the side"),
        ("U43", "the right wheel from above"),
        ("U49", "the left wheel from above"),
        ("REAR", "both wheels from behind"),
        ("M8", "number 2"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 13 creases (V-shaped, one long and one short side), soften the outer edges.",
        "Lay the disc on top.",
    ],
    unknown=["what is under the wheel"],
)
DISC_RZ = (
    [[0, 0], [32.4, 0], [32.4, 0.25], [32.2, 0.4], [31.6, 0.4]]
    + [q for k in range(20) for q in ([31.5 - k * 1.1, 0.4], [31.2 - k * 1.1, 0.32], [30.9 - k * 1.1, 0.4])]
    + [[9.9, 0.4], [0, 0.4]]
)
P.part(
    "jog_disc",
    "Jog wheel, record-like touch disc",
    "jog",
    dict(dia=photo(64.8, "MAG+U49", None, 0.5), h=est(0.4, "its top lies about 0.3 above the lip", 0.3)),
    dims=dict(
        groove_field_r=[photo(9.9, "U49+MAG", "inner edge of the grooves", 0.4), photo(31.5, "U49+MAG", None, 0.5)],
        groove_pitch=est(0.45, "about 48 fine rings can be counted on the close-up, blurred", 0.15),
        label_dia=drw(13.08, "Q1", "orange print", 0.15),
        dot_dia=drw(1.61, "Q1", "white dot", 0.15),
    ),
    profile=dict(
        kind="revolve",
        what="flat disc; the profile shows 20 of the about 48 fine grooves",
        rz=DISC_RZ,
        c="photo",
        src="U49+MAG",
        tol=0.4,
    ),
    look=dict(type="jog_plate"),
    material="plastic",
    colour="#1f1f20",
    finish="satin black, fine concentric grooves like a record that throw fan-shaped shine; smooth ring round the label",
    printed="orange disc 13.1 mm wide with a white dot 1.6 mm wide",
    refs=[("U49", "left disc"), ("U43", "right disc"), ("MAG", "shine on the grooves"), ("U22", "disc from the side")],
    build=["Flat disc, about 48 fine grooves between radius 10 and 31.5.", "Print the orange disc and the white dot."],
    unknown=["thickness below the lip"],
)

# ---- knobs -----------------------------------------------------------------------------------------------------------------
KN = [
    [6.2, 0.53],
    [6.285, 0.6],
    [6.285, 0.98],
    [6.0, 1.45],
    [5.6, 1.78],
    [5.54, 1.78],
    [5.32, 14.75],
    [5.25, 15.0],
    [5.09, 15.17],
    [4.1, 15.73],
    [3.9, 15.79],
]
KSK = [[0, 0.53], [6.2, 0.53], [6.285, 0.6], [6.285, 0.98], [6.0, 1.45], [5.6, 1.78], [0, 1.78]]
KBD = [[0, 1.7], [5.54, 1.7], [5.32, 14.75], [5.25, 15.0], [5.09, 15.17], [4.1, 15.73], [3.9, 15.79], [0, 15.79]]
GROOVE = lambda deg, r0, r1, z0, z1: dict(
    path=[[round(v, 3) for v in on_wheel(deg, r + 0.12, z)] for r, z in ((r0, z0), (r1, z1))], dia=0.75, cut=True
)
RIB = [
    [-0.4, 14.9],
    [-0.4, 15.85],
    [4.2, 15.89],
    [5.35, 15.35],
    [5.95, 14.6],
    [6.1, 13.6],
    [6.45, 1.0],
    [6.45, 0.55],
    [4.5, 0.55],
    [4.5, 14.9],
]
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=drw(11.07, "Q1", "body just above the skirt", 0.15),
        skirt_dia=drw(12.57, "Q1", None, 0.15),
        h=drw(15.79, "Q1", "flat top above the top face; the orange rib stands 0.1 higher", 0.15),
        top_dia=drw(8.0, "Q1", "flat part of the top", 0.3),
    ),
    dims=dict(
        gap_under_skirt=drw(0.53, "Q1", None, 0.1),
        skirt_h=drw(1.25, "Q1", None, 0.15),
        rib_w=drw(1.0, "Q1", "0.93 in the rear view, 1.32 on the top view", 0.25),
        rib_above_top=drw(0.1, "Q1", None, 0.1),
        rib_out_of_side=photo(0.7, "U19+U46", "orange rib in front of the side", 0.3),
        rib_start=drw(-0.46, "Q1", "it begins just behind the middle of the top", 0.3),
        groove_count=photo(11, "U46+REAR", "counted at 30 degree steps; the twelfth place is the rib", 0),
        groove_depth=est(0.3, "fine lines", 0.2),
    ),
    profile=dict(
        kind="revolve",
        what="turned outline (radius, height above the top face), eleven upright grooves, orange skirt and orange rib; the rib points to the rear",
        rz=KN,
        solids=[dict(rz=KBD)]
        + [GROOVE(30 * k, 5.54, 5.32, 1.7, 14.9) for k in range(1, 12)]
        + [dict(rz=KSK, colour=ORANGE), dict(pts=[[a, b] for a, b in RIB], d=1.0, turn=-90, colour=ORANGE)],
        c="drw",
        src="Q1+U46+U19",
        tol=0.2,
    ),
    look=dict(
        type="knob", style="knob_pointer fluted ring", cap_color="#2b2b2d", body_color="#1f1f21", pointer_color=ORANGE, ribs=12
    ),
    material="plastic, soft touch (est)",
    colour="#1f1f21 body, #2b2b2d top, orange skirt and rib",
    finish="satin black",
    detail=[
        "The seven knobs are alike.",
        "The orange skirt is a flat ring under the black body.",
        "The rib starts at the middle of the top, bends over the edge and runs down the side into the skirt.",
        "The black body has eleven fine upright grooves, its lower edge looks slightly scalloped.",
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=photo(280, REAL, "end dots of the printed scale at 140 degrees left and right", 3)
    ),
    mount="push fit on the shaft (est)",
    refs=[
        ("U19", "knobs from the side"),
        ("U46", "knobs from above"),
        ("B5", "knobs in use"),
        ("REAR", "knobs from behind"),
        ("Q1", "side outline in the rear view"),
    ],
    build=["Revolve the black body, cut 11 grooves.", "Orange ring under it.", "Orange rib over the top and down the side."],
    unknown=["shaft and bore"],
)
BIG = [[0, 0.55], [8.0, 0.55], [7.8, 14.6], [7.77, 14.75], [0, 14.75]]
RING = [
    [0, 14.75],
    [7.77, 14.75],
    [7.74, 15.4],
    [7.55, 15.9],
    [6.53, 16.9],
    [6.15, 17.04],
    [5.3, 17.04],
    [5.25, 16.85],
    [0, 16.85],
]
SPIRAL = [
    dict(rz=[[r, 16.8], [r, 16.94], [r + 0.22, 16.94], [r + 0.22, 16.8], [r, 16.8]], colour="#29292b")
    for r in (0.6, 1.25, 1.9, 2.55, 3.2, 3.85, 4.5)
]
big = (
    lambda: [dict(rz=BIG)]
    + [GROOVE(18 * k + 9, 8.0, 7.8, 0.55, 14.3) for k in range(20)]
    + [dict(rz=RING, colour="#f1f0ed"), dict(cyl=[10.5, 0.1], at=[0, 0, 16.8], colour="#161617")]
    + SPIRAL
)
BIGDIM = dict(
    ring_z0=drw(14.75, "Q1", "line between black body and white ring", 0.2),
    black_disc_dia=photo(10.5, "U46+MAG", None, 0.4),
    chamfer=drw(1.07, "Q1", "45 degrees", 0.15),
    groove_count=photo(20, "U46", "counted: 18 degrees apart", 0),
    groove_depth=est(0.3, "fine lines", 0.2),
    gap_under=drw(0.55, "Q1", None, 0.1),
)
P.part(
    "knob_filter",
    "Filter knob with a white ring",
    "knob",
    dict(
        dia=drw(16.0, "Q1", "foot of the body", 0.15),
        h=drw(17.04, "Q1", "top above the top face", 0.15),
        top_dia=drw(13.07, "Q1", "inner edge of the bevel", 0.2),
    ),
    dims=dict(
        BIGDIM,
        pointer_w=drw(1.27, "Q1", None, 0.15),
        pointer_len=drw(9.66, "Q1", "from 0.55 behind the middle to 9.1 in front of it", 0.3),
    ),
    profile=dict(
        kind="revolve",
        what="black fluted body, white ring round the top with a 45 degree bevel, black disc in it, white pointer; the pointer points to the rear",
        rz=BIG + RING[1:],
        solids=big()
        + [
            dict(
                pts=[[-0.55, 16.8], [-0.55, 17.15], [6.3, 17.2], [8.35, 15.9], [8.5, 15.2], [8.4, 14.75], [7, 14.75]],
                d=1.27,
                turn=-90,
                colour="#f7f7f5",
            )
        ],
        c="drw",
        src="Q1+U46",
        tol=0.25,
    ),
    look=dict(
        type="knob",
        style="knob_pointer fluted ring",
        cap_color="#161617",
        body_color="#202022",
        pointer_color="#f7f7f5",
        ring_color="#f1f0ed",
        ribs=20,
    ),
    material="plastic",
    colour="#202022 body, #f1f0ed ring, #161617 disc",
    finish="satin black, satin white ring",
    detail=[
        "The black disc has fine concentric grooves.",
        "The white pointer is a raised bar that runs over the ring and a little past its edge.",
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=photo(300, REAL, "end dots of the printed scale at 150 degrees left and right", 3)
    ),
    refs=[("U46", "both filter knobs from above"), ("B7", "both in use"), ("MAG", "both from above"), ("Q1", "side outline")],
    build=["Revolve the body, cut 20 grooves.", "White ring with a bevel.", "Black disc with fine rings, white pointer over it."],
    unknown=["shaft and bore"],
)
P.part(
    "knob_browser",
    "Browser knob with a white ring, no pointer",
    "encoder",
    dict(
        dia=drw(16.0, "Q1", "foot of the body", 0.15),
        h=drw(17.07, "Q1", "top above the top face", 0.15),
        top_dia=drw(12.8, "Q1", "inner edge of the bevel", 0.2),
    ),
    dims=dict(BIGDIM),
    profile=dict(
        kind="revolve",
        what="as the filter knob, without a pointer",
        rz=BIG + RING[1:],
        solids=big(),
        c="drw",
        src="Q1+U19",
        tol=0.25,
    ),
    look=dict(type="encoder", style="fluted ring", cap_color="#161617", body_color="#202022", ring_color="#f1f0ed", ribs=20),
    material="plastic",
    colour="#202022 body, #f1f0ed ring, #161617 disc",
    finish="satin black, satin white ring",
    detail=["The black disc has fine concentric rings and a small smooth centre.", "It turns without end and can be pressed."],
    motion=dict(kind="rotate", axis="z", range_deg=None, note="endless; press down as a key"),
    refs=[("U19", "from the side, close"), ("U46", "from above"), ("B5", "in use"), ("M18", "number 16")],
    build=["Revolve the body, cut 20 grooves.", "White ring with a bevel.", "Black disc with fine rings."],
    unknown=["shaft", "press travel"],
)

# ---- fader caps ------------------------------------------------------------------------------------------------------------
LINE = dict(line=True, line_color="#f0a12a")
T_WIDE = [
    [-8.01, 0.3],
    [-7.61, 4.61],
    [-6.97, 11.9],
    [-6.6, 12.5],
    [-5.97, 12.81],
    [5.97, 12.81],
    [6.6, 12.5],
    [6.97, 11.9],
    [7.61, 4.61],
    [8.01, 0.3],
]
T_NARROW = mirror(
    [
        [2.3, 12.81],
        [2.8, 12.6],
        [3.05, 12.1],
        [3.12, 11.2],
        [3.35, 9.8],
        [3.75, 8.3],
        [4.35, 6.8],
        [5.05, 5.5],
        [5.75, 4.6],
        [5.92, 3.9],
        [6.03, 0.3],
    ]
)
grow = lambda L, e=0.03: [[a + (e if a > 0 else -e), b + (e if b > 6 else 0)] for a, b in L]
P.part(
    "tempo_cap",
    "Tempo fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(16.1, "Q1", "across the slot, at the foot", 0.15),
            d=drw(12.07, "Q1", "along the slot, at the foot", 0.15),
            h=drw(12.81, "Q1", "ridge above the top face", 0.15),
            color=BLACK,
            finish="satin black",
            **LINE,
        )
    ),
    dims=dict(
        foot_above_cover=est(0.3, "its lower edge lies close to the cover", 0.3),
        ridge_d=drw(6.1, "Q1", "between the edges of the ridge", 0.2),
        ridge_w=drw(13.9, "Q1", "at h 11.9", 0.2),
        line_d=drw(1.0, "Q1", None, 0.15),
        plinth_h=drw(4.2, "Q1", "a kink in the hollow faces, 3.7 to 4.6 up", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="narrow = seen from the end (along the slot), wide = seen from the front; heights above the top face",
        narrow=T_NARROW,
        wide=T_WIDE,
        solids=[
            dict(pts=T_WIDE, d=30, within=dict(pts=T_NARROW, d=30, turn=90)),
            dict(pts=grow(T_WIDE), d=1.0, colour="#f0a12a"),
            dict(box=[1.6, 4, 4], at=[0, 0, -2.6], colour="#2a2a2c"),
        ],
        c="drw",
        src="Q1+U22+U49",
        tol=0.3,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour=BLACK,
    finish="satin black, fine grain, orange line",
    detail=[
        "A saddle: an upright ridge in the middle, both faces hollow, below them a short steeper plinth.",
        "The orange line runs along the ridge and straight down both ends.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=drw(54.8, "Q1", "first to last mark of the scale", 0.5)),
    refs=[
        ("U22", "right cap from behind"),
        ("B7", "left cap close up"),
        ("U49", "left cap from above"),
        ("REAR", "both caps"),
        ("Q1", "top and rear view"),
    ],
    build=[
        "Pull the narrow outline across the width and cut it with the wide outline.",
        "Round the edges 0.5 mm.",
        "Orange line 1 mm wide over the ridge and down both ends.",
    ],
    unknown=["stem and underside"],
)
V_WIDE = [[-8.13, 0.4], [-7.35, 11.6], [-7.0, 12.3], [-6.5, 12.6], [6.5, 12.6], [7.0, 12.3], [7.35, 11.6], [8.13, 0.4]]
V_NARROW = [[-4.03, 0.4], [-3.4, 11.8], [-3.1, 12.4], [-2.7, 12.6], [2.7, 12.6], [3.1, 12.4], [3.4, 11.8], [4.03, 0.4]]
VREFS = [
    ("U46", "caps from above, close"),
    ("B7", "caps in use"),
    ("MAG", "caps from above"),
    ("REAR", "caps from behind"),
    ("Q1", "plan"),
]
VDIM = dict(
    foot_above_cover=est(0.4, "its lower edge lies close to the cover", 0.3),
    top_long=photo(14.0, "U46+MAG", "flat top, long side", 0.4),
    top_short=photo(
        6.7, "U46+MAG", "flat top, short side; the drawing shows lines 4.1 apart there, the real caps have no such edge", 0.4
    ),
    line_w=drw(1.0, "Q1", None, 0.15),
)
P.part(
    "volume_cap",
    "Volume fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(16.26, "Q1", "across the slot, at the foot", 0.15),
            d=drw(8.05, "Q1", "along the slot, at the foot", 0.15),
            h=photo(12.6, "U46+MAG+FRONT", "about as high as the tempo cap; the rear view hides it", 0.6),
            color=BLACK,
            finish="satin black",
            **LINE,
        )
    ),
    dims=VDIM,
    profile=dict(
        kind="solids",
        what="wide = seen from the front, narrow = seen from the end; heights above the top face",
        narrow=V_NARROW,
        wide=V_WIDE,
        solids=[
            dict(pts=V_WIDE, d=30, within=dict(pts=V_NARROW, d=30, turn=90)),
            dict(pts=grow(V_WIDE), d=1.0, colour="#f0a12a"),
            dict(box=[1.6, 4, 4], at=[0, 0, -2.6], colour="#2a2a2c"),
        ],
        c="photo",
        src="Q1+U46+MAG",
        tol=0.5,
    ),
    look=dict(type="channel_fader"),
    material="plastic",
    colour=BLACK,
    finish="satin black, fine grain, orange line",
    detail=[
        "A plain block, slightly narrower at the flat top; edges rounded 0.5 mm.",
        "The orange line runs over the top and down both ends.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=photo(30.2, REAL, "first to last mark of the scale", 0.5)),
    refs=VREFS,
    build=["Block with leaning sides.", "Orange line 1 mm wide over the top and down both short ends."],
    unknown=["stem and underside"],
)
P.part(
    "xfader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(16.26, "Q1", "long side, across the slot", 0.15),
            d=drw(8.05, "Q1", "short side, along the slot", 0.15),
            h=photo(12.6, "U46+MAG+FRONT", "as the volume caps", 0.6),
            color=BLACK,
            finish="satin black",
            **LINE,
        )
    ),
    dims=VDIM,
    profile=dict(
        kind="solids",
        what="the same shape as the volume cap; here drawn like a channel cap with its long side along x, the unit has it turned by 90 degrees",
        narrow=V_NARROW,
        wide=V_WIDE,
        solids=[
            dict(pts=V_WIDE, d=30, within=dict(pts=V_NARROW, d=30, turn=90)),
            dict(pts=grow(V_WIDE), d=1.0, colour="#f0a12a"),
            dict(box=[1.6, 4, 4], at=[0, 0, -2.6], colour="#2a2a2c"),
        ],
        c="photo",
        src="Q1+U46+MAG",
        tol=0.5,
    ),
    look=dict(type="crossfader"),
    material="plastic",
    colour=BLACK,
    finish="satin black, fine grain, orange line",
    same_as="volume_cap",
    motion=dict(kind="slide", axis="x", travel_mm=photo(24.2, REAL, "first to last mark of the scale", 0.5)),
    refs=VREFS,
    build=["The volume cap, turned by 90 degrees."],
    unknown=["stem and underside"],
)

# ---- keys ------------------------------------------------------------------------------------------------------------------
KEY_H = photo(
    1.0, REAL, "printed tops of 30 keys matched between pairs of real photos: 0.9 to 1.3 above the print of the cover", 0.3
)
PAD_H = photo(0.8, REAL + "+HERO", "about 0.9 between pairs of real photos, 0.5 to 0.7 in the angled maker picture", 0.35)
LIT = dict(pad="#2fb4ff", key_mode="#f4fbff", key_sync="#ff4a3c", key_cue="#ff9a2e", key_play="#2fe07a")
KW = est(0.25, "thin dark gap round the keys on the photos", 0.15)


def key(id, name, w, d, pw, pd, refs, words, detail=(), kind="button", look=None):
    lit, top_ = LIT[id], 0.8 if id == "pad" else 1.0
    sol = [dict(inset=[[0, -2.0], [0, top_ - 0.3], [0.3, top_]], w=w, d=d, r=0.5, colour=lit, glow=0.35)]
    if pw:
        sol.append(dict(inset=[[0, 0.9], [0, 1.02]], w=pw, d=pd, r=0.15, colour="#26282c"))
    P.part(
        id,
        name,
        kind,
        dict(
            w=drw(w, "Q1", None, 0.15),
            d=drw(d, "Q1", None, 0.15),
            h=PAD_H if id == "pad" else KEY_H,
            corner_r=drw(0.5, "Q1", None, 0.2),
        ),
        dims=dict(
            dict(
                opening_w=round(w + 2 * float(KW), 2),
                opening_d=round(d + 2 * float(KW), 2),
                gap=KW,
                top_bevel=photo(0.3, "U49", "soft edge", 0.2),
            ),
            **(
                dict(
                    print_w=photo(pw, "U49+B8", "black print on the top", 0.3),
                    print_d=photo(pd, "U49+B8", "black print on the top", 0.3),
                )
                if pw
                else {}
            ),
        ),
        profile=dict(
            kind="solids",
            base="the top face; below 0 the part inside the opening",
            what="milky block" + (", black print on its top" if pw else ""),
            solids=sol,
            c="drw",
            src="Q1+U49",
            tol=0.25,
        ),
        look=dict(
            dict(
                type="button",
                style="framed",
                light=lit,
                cap_color="#26282c" if pw else "#b3bfc3",
                hole=dict(w=round(w + 0.5, 2), d=round(d + 0.5, 2)),
            ),
            **(look or {}),
        ),
        material="milky translucent plastic" + (" with a printed top" if pw else ""),
        colour=f"{MILK} milky frame, #26282c print" if pw else "#b3bfc3 when off",
        finish="satin",
        light=dict(
            colour=lit,
            where="frame and letters glow, the black print stays dark" if pw else "the whole pad glows, brighter in the middle",
            off="blue-grey frame, white letters" if pw else "pale blue-grey",
        ),
        printed=words,
        detail=list(detail),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber or tact switch under the key; not visible", 0.3)),
        refs=refs,
        build=[
            "Block with a small soft edge.",
            *(["Black print on the top, letters cut out so that the light shines through."] if pw else []),
            "Opening in the cover 0.25 mm larger all round.",
        ],
        unknown=["travel", "depth below the cover"],
    )


key(
    "pad",
    "Performance pad",
    17.09,
    17.09,
    None,
    None,
    [("U49", "pads, off"), ("B7", "pads, lit"), ("U43", "pads of the right deck, off"), ("M12", "number 10")],
    "its number, 1 to 8, in the front right corner",
    ["Eight on each deck, two rows of four.", "Colours in use: blue, cyan, violet, white, by function."],
    "pad",
    dict(type="performance_pad", style="pad_rgb framed", photo_color="#2fb4ff"),
)
key(
    "key_mode",
    "Mode key",
    17.09,
    5.4,
    15.2,
    3.9,
    [("U49", "four mode keys, off"), ("B7", "lit white and blue"), ("M12", "number 9")],
    "hot cue, loop, fx or Neural Mix",
)
key("key_sync", "Sync key", 17.09, 5.4, 15.1, 3.8, [("U49", "off"), ("B7", "lit red"), ("M12", "number 6")], "sync")
key("key_cue", "Cue key", 17.09, 12.82, 13.8, 9.2, [("U49", "off"), ("B7", "lit orange"), ("M12", "number 7")], "cue")
key(
    "key_play",
    "Play / pause key",
    17.09,
    12.82,
    13.6,
    9.3,
    [("U49", "off"), ("B9", "lit green"), ("M12", "number 8")],
    "play / pause sign",
)
P.part(
    "key_shift",
    "Shift key",
    "button",
    dict(w=drw(17.09, "Q1", None, 0.15), d=drw(5.4, "Q1", None, 0.15), h=KEY_H, corner_r=drw(0.5, "Q1", None, 0.2)),
    dims=dict(opening_w=17.6, opening_d=5.9, top_bevel=photo(0.3, "U49", None, 0.2)),
    profile=dict(
        kind="solids",
        base="the top face; below 0 the part inside the opening",
        solids=[dict(inset=[[0, -2.0], [0, 0.7], [0.3, 1.0]], w=17.09, d=5.4, r=0.5)],
        c="drw",
        src="Q1+U49",
        tol=0.25,
    ),
    look=dict(type="button", style="black", cap_color="#121214", hole=dict(w=17.6, d=5.9)),
    material="plastic, black all over",
    colour="#121214",
    finish="satin black",
    light=dict(colour="#ff4a3c", where="a faint red shine at its lower edge on one photo", off="black"),
    printed="shift in white italics",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "not visible", 0.3)),
    refs=[("U49", "left shift key"), ("U43", "right shift key"), ("B7", "in use"), ("M12", "number 5")],
    build=["Black block with a small soft edge, white print."],
    unknown=["travel", "its light"],
)
RK_H = drw(0.7, "Q1", "load keys in the rear view", 0.15)


def round_key(id, name, dia, colour, finish, sol, refs, words, light=None, detail=()):
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=RK_H),
        dims=dict(opening_dia=photo(8.1, "U46", None, 0.3), top_bevel=photo(0.3, "U19", None, 0.2)),
        profile=dict(
            kind="solids", base="the top face; below 0 the part inside the opening", solids=sol, c="drw", src="Q1+U46", tol=0.25
        ),
        look=dict(
            type="button", style="round_icon", cap_color=colour, hole_dia=8.1, **(dict(light=light["colour"]) if light else {})
        ),
        material="plastic",
        colour=colour,
        finish=finish,
        light=light,
        printed=words,
        detail=list(detail),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key; not visible", 0.3)),
        refs=refs,
        build=["Flat round button with a soft edge in a round opening."],
        unknown=["travel"],
    )


disc = lambda r, c, **k: dict(rz=[[0, -2], [r, -2], [r, 0.4], [r - 0.3, 0.7], [0, 0.7]], colour=c, **k)
round_key(
    "key_load",
    "Round load key",
    drw(7.7, "Q1", None, 0.2),
    "#242526",
    "satin black",
    [disc(3.85, "#242526")],
    [("U46", "keys 1 and 2"), ("U19", "both keys from behind"), ("B5", "both keys"), ("M18", "number 15")],
    "1 or 2 in white",
)
round_key(
    "key_neural",
    "Round Neural Mix key",
    photo(7.4, "U46+MAG", None, 0.3),
    "#c9d2d8",
    "milky, soft gloss",
    [disc(3.7, "#e8f2f8", glow=0.4)],
    [("U46", "off"), ("B5", "lit white"), ("M18", "number 17")],
    "partner logo (leave blank)",
    dict(colour="#ffffff", where="the whole key", off="pale blue-grey"),
)
round_key(
    "key_phones",
    "Round headphones key",
    drw(7.7, "Q1", None, 0.2),
    "#c6d2d8",
    "clear, soft gloss, grey ring at the edge",
    [disc(3.85, "#cfe0ea", glow=0.3)],
    [("U46", "both keys, off"), ("B7", "close up"), ("TOP", "lit blue"), ("M18", "number 19")],
    "headphones sign",
    dict(colour="#2fb9f5", where="the whole key", off="pale blue-grey, dark headphones sign"),
)

# ---- rear ------------------------------------------------------------------------------------------------------------------
STD = "std:usb_c_receptacle"
P.part(
    "usb_c",
    "USB type C port",
    "socket",
    dict(
        w=tp(8.94, STD, "metal shell", 0.05),
        hgt=tp(3.16, STD, "metal shell", 0.05),
        recess=est(3.9, "floor of the dish 3.4 behind the white wall, the shell a little deeper", 0.8),
    ),
    dims=dict(
        recess_w=drw(9.92, "Q1", "opening in the floor of the dish", 0.15),
        recess_h=drw(4.09, "Q1", None, 0.15),
        tongue_w=tp(6.7, STD, None, 0.05),
        tongue_h=tp(0.7, STD, None, 0.05),
    ),
    profile=dict(
        kind="solids",
        base="the face of the white rear wall; the port lies behind it",
        what="seen from outside: x along the wall, y down",
        solids=[
            dict(
                xy=corners(8.94, 3.16, 1.57),
                holes=[corners(8.34, 2.56, 1.27)],
                h=5,
                at=[0, 0, -8.6],
                metal=True,
                colour="#a9abae",
            ),
            dict(xy=corners(8.4, 2.6, 1.29), h=1, at=[0, 0, -8.5], colour="#101012"),
            dict(box=[6.7, 0.7, 3.9], at=[0, 0, -7.9], r=0.2, colour="#1a1a1c"),
        ],
        c="drw",
        src="Q1+U19+" + STD,
        tol=0.3,
    ),
    look=dict(type="socket", style="usb_c"),
    material="steel shell, black tongue",
    colour="#a9abae shell, #101012 tongue",
    finish="plated",
    standard="usb_c_receptacle",
    detail=["Lies in the floor of an oval dish of the orange tray, 19.8 x 10.6 mm at its outer edge."],
    refs=[("U19", "port in its dish"), ("REAR", "rear"), ("Q1", "rear view"), ("M21", "number 22")],
    build=["The shared USB-C receptacle in an opening 9.9 x 4.1 mm with half-round ends."],
)
P.part(
    "power_switch",
    "Slide switch, on - off",
    "switch",
    dict(
        w=photo(9.1, "REAR+U19", "orange slider", 0.4),
        hgt=photo(4.4, "REAR", None, 0.3),
        protrude=est(-1.6, "the slider stands a little out of the floor of its dish and stays behind the wall", 0.8),
    ),
    dims=dict(
        slot_w=drw(14.01, "Q1", "half-round ends", 0.15),
        slot_h=drw(5.01, "Q1", None, 0.15),
        slider_offset=photo(2.3, "REAR+U19", 'toward "off" from the middle of the slot', 0.4),
    ),
    profile=dict(
        kind="solids",
        base="the face of the white rear wall; the switch lies behind it",
        what='seen from outside: x along the wall, y down; the slider stands on "off"',
        solids=[
            dict(xy=corners(9.1, 4.4, 2.15), h=2.6, at=[2.3, 0, -5.0], round=0.25),
            dict(box=[0.6, 3.2, 0.35], at=[2.3, 0, -2.5]),
        ],
        c="photo",
        src="REAR+U19",
        tol=0.5,
    ),
    look=dict(type="switch", style="slide", cap_color="#ef9419"),
    material="ABS (est)",
    colour="#ef9419",
    finish="satin orange",
    detail=[
        "Orange like the tray, in an oval dish like that of the port.",
        "A fine upright line runs over the middle of the slider.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=photo(4.6, "U19+Q1", "slot less slider", 0.5), positions=["on", "off"]),
    refs=[("U19", "switch close up"), ("REAR", "switch from behind"), ("Q1", "rear view"), ("M21", "number 23")],
    build=["Oval slot 14 x 5 mm in the floor of the dish.", "Oval slider with a fine line."],
    unknown=["how far the slider stands out"],
)

# ---- cover and cables ------------------------------------------------------------------------------------------------------
WID, DEP = tp(322, "BAX", "cover"), tp(197, "BAX", "cover")
YC = -98.5


def flange_wall(dep):
    """what stands above the ledge: a ring 2 mm thick, cut to the lower outline of the walls"""
    ring = dict(xy=corners(322, 197, 11), holes=[corners(318, 193, 9)], h=25.8, at=[0, 0, 17.5])
    side = [
        [-98.5 + a, b]
        for a, b in (
            (16, 60),
            (16, 43.3),
            (36, 24.9),
            (76, 24.9),
            (78, 20.5),
            (108, 20.5),
            (110, 24.9),
            (163, 24.9),
            (176, 33.6),
            (179, 33.6),
            (186, 39.9),
            (199, 39.9),
            (199, 60),
        )
    ]
    front = [[-143, 60], [-143, 39.9], [-138, 35], [138, 35], [143, 39.9], [143, 60]]
    return [
        ring,
        dict(side=side, w=400, cut=True),
        dict(pts=front, d=30, at=[0, 98.5, 0], cut=True),
        dict(box=[292.5, 12, 10.3], at=[0, -98.5, 17.5], cut=True),
    ]


COVER = [
    dict(inset=[[2.6, 0], [1.6, 0.6], [1.4, 1.6], [0, 17.5], [0, 19.5]], w=312, d=179.5, r=8, at=[0, 3.7, 0]),
    dict(xy=corners(322, 197, 11), h=2, at=[0, 0, 17.5]),
    dict(inset=[[2.8, 2], [1.6, 3], [0, 25]], w=308.4, d=176, r=6.5, at=[0, 3.7, 0], cut=True),
]
FEETC = [(s * 107, YC + y) for s in (-1, 1) for y in (47, 172)]
COVER += [dict(xy=corners(26, 26, 1), holes=[corners(24.6, 24.6, 0.6)], h=0.3, at=[x, y, -0.3]) for x, y in FEETC] + [
    dict(xy=corners(71, 26, 4), holes=[corners(69.6, 24.6, 3.4)], h=0.3, at=[0, 18, -0.3])
]
COVER += flange_wall(197)
P.part(
    "cover",
    "Protective cover, also the stand for a phone or tablet",
    "other",
    dict(
        w=WID,
        d=DEP,
        h=photo(
            43.3,
            "M5",
            "read on the drawing of the manual with the height of the white wall as scale; the shop page says 40, which is the height at the front corners",
            1.5,
        ),
    ),
    dims=dict(
        chamber_w=photo(312, "MAGF+COVT", "the flat chamber that covers the knobs", 2),
        chamber_d=photo(179.5, "M5", None, 2.5),
        chamber_h=photo(17.5, "M5+MAGF", "top of the cover to its ledge", 1),
        wall=est(2.0, "edge seen on the photos", 0.5),
        slot_w=photo(292.5, "COVT", "opening and pad along the rear", 2),
        ledge=photo(5, "M5", "ledge that lies on the edge of the unit", 1),
        square_marks=photo(26, "COVT", "four squares with a fine grid", 1),
        logo_frame=[71, 26],
    ),
    profile=dict(
        kind="solids",
        base="turned over: its outer top face lies on the desk",
        what="flat chamber, ledge round it, upright walls with deep cut-outs at the ends and a low front edge",
        solids=[dict(q, alpha=0.35) if not q.get("cut") else q for q in COVER],
        c="photo",
        src="M5+COVT+MAGF+COV1",
        tol=2,
    ),
    look=dict(type="other"),
    material="clear plastic, frosted",
    colour="#e6e7e6, milky, clear at the edges",
    finish="frosted, glossy at the walls; translucent",
    detail=[
        "Clipped on, it covers the knobs: its ledge lies on the edge of the unit, its rear wall hangs behind the unit and is unhooked at the five ribs.",
        "Turned over it is a tray: the unit stands in it, 9.5 mm higher, and a phone or tablet leans in the gap behind the unit against a white strip.",
        "Four squares with a fine grid and a framed field with the maker logo (leave blank) are moulded into the flat face.",
    ],
    refs=[
        ("COV2", "in use as a stand"),
        ("COV1", "clipped on"),
        ("MAG", "turned over, from above"),
        ("B3", "the cover on the unit in the box"),
        ("UCOV", "clipped on, rear edge at the left"),
        ("M5", "end and rear in outline"),
        ("M6", "as a stand"),
    ],
    build=[
        "Flat box 312 x 180 x 17.5 mm, 2 mm thick.",
        "Ledge round it out to 322 x 197 mm.",
        "Upright walls from the ledge, cut to the outline at the ends, front low between two corner tabs.",
        "White strip along the inside of the rear wall (cover_strip).",
    ],
    unknown=["exact form of the snap hooks", "inside of the gap for the phone"],
)
P.part(
    "cover_strip",
    "White strip at the rear of the cover",
    "strip",
    dict(
        w=photo(292.5, "COVT+MAG", None, 2),
        d=photo(10, "MAG", "seen from above; it leans", 2),
        h=photo(13, "MAGF+B8", "upright extent", 3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(side=[[-5, 13], [-3.8, 13], [5, 0.8], [5, 0], [3.8, 0]], w=292.5)],
        c="photo",
        src="MAG+B8+MAGF",
        tol=2.5,
    ),
    look=dict(type="strip"),
    material="foam or soft plastic (est)",
    colour="#e9ebea",
    finish="matt white",
    detail=["The phone or tablet leans against it."],
    refs=[("B8", "grey-white strip on both sides of the phone"), ("MAG", "strip from above"), ("MAGF", "strip behind the unit")],
    build=["Leaning strip along the inside of the rear wall."],
    unknown=["thickness and exact angle"],
)
CAB = [("B3", "cables on the cover"), ("M4", "what is in the box")]
along = lambda q, x, z, **k: dict(q, at=[round(x, 2), 0, z], axis=[1, 0, 0], **k)
BOX = "read on the photo of the box contents, scale from the cover below it"
relief = lambda x, r, z, n: [along(dict(cyl=[2 * r - 0.8, n * 2.2]), x - n * 2.2, z)] + [
    along(dict(cyl=[2 * r, 1.3]), x - n * 2.2 + 2.2 * k, z) for k in range(n)
]
P.part(
    "usb_c_plug",
    "USB cable, USB-C plug",
    "other",
    dict(w=photo(21.5, "B3", "body; " + BOX, 1.5), d=photo(11.8, "B3", BOX, 1), h=est(5.6, "usual for such a plug", 0.8)),
    dims=dict(shell_len=photo(6.3, "B3", None, 0.8)),
    profile=dict(
        kind="solids",
        what="contacts toward +x",
        solids=relief(-10.7, 2.9, 2.8, 4)
        + [
            along(dict(inset=[[0.4, 0], [0, 0.4], [0, 21], [0.5, 21.5]], w=11.8, d=5.6, r=1.8), -10.75, 2.8),
            along(dict(inset=[[0, 0], [0, 6.3]], w=8.25, d=2.4, r=1.2), 10.7, 2.8, metal=True, colour="#b8babd"),
        ],
        c="photo",
        src="B3",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="moulded plastic",
    colour="#17161a",
    finish="satin black",
    refs=CAB,
    build=["Rounded block, bend relief with four rings, metal shell."],
)
P.part(
    "usb_a_plug",
    "USB cable, USB-A plug",
    "other",
    dict(w=photo(33, "B3", "body; " + BOX, 2), d=photo(14.5, "B3", BOX, 1), h=est(8, "usual for such a plug", 1)),
    dims=dict(shell_len=photo(12, "B3", None, 1), shell_w=est(12, "standard shell", 0.1)),
    profile=dict(
        kind="solids",
        what="contacts toward +x",
        solids=relief(-16.5, 3.2, 4, 3)
        + [
            dict(
                xy=[[-16.5, -5.4], [-9.5, -5.4], [-7, -7.2], [16.5, -7.2], [16.5, 7.2], [-7, 7.2], [-9.5, 5.4], [-16.5, 5.4]],
                h=8,
                round=0.8,
            ),
            along(dict(inset=[[0, 0], [0, 12]], w=12, d=4.5, r=0.4), 16.5, 4, metal=True, colour="#b8babd"),
        ],
        c="photo",
        src="B3",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="moulded plastic",
    colour="#17161a",
    finish="satin black",
    refs=CAB,
    build=["Rounded block with a narrower neck, metal shell."],
)
P.part(
    "mini_plug",
    "Splitter cable, 3.5 mm stereo plug",
    "other",
    dict(w=photo(18.5, "B3", "grip; " + BOX, 1.5), d=photo(9.2, "B3", BOX, 1), h=est(9.2, "round grip", 1)),
    dims=dict(pin_len=photo(14.5, "B3", None, 1), pin_dia=est(3.5, "standard plug", 0.05)),
    profile=dict(
        kind="solids",
        what="contacts toward +x",
        solids=relief(-9.2, 2.6, 4.6, 5)
        + [
            along(dict(rz=[[0, 0], [3.2, 0], [4.6, 3], [4.6, 13], [3.7, 14], [3.7, 18.5], [0, 18.5]]), -9.25, 4.6),
            along(
                dict(rz=[[0, 0], [1.75, 0], [1.75, 12], [1.25, 12.9], [1.6, 13.7], [0.8, 14.4], [0, 14.5]]),
                9.2,
                4.6,
                metal=True,
                colour="#c4c1ba",
            ),
        ]
        + [along(dict(cyl=[3.56, 0.6]), 9.2 + x, 4.6, colour="#101012") for x in (5.6, 8.7)],
        c="photo",
        src="B3",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="moulded plastic",
    colour="#17161a",
    finish="satin black",
    refs=CAB + [("MAG", "plug beside the unit")],
    build=["Ribbed round grip, three-contact plug with two dark rings."],
)
SOCK = relief(-13, 3.2, 5.8, 5) + [
    along(
        dict(
            rz=[
                [0, 0],
                [3.8, 0],
                [5.8, 1.8],
                [5.8, 21.5],
                [5.5, 21.7],
                [5.5, 22.1],
                [5.8, 22.3],
                [5.8, 24.8],
                [5.1, 25.5],
                [0, 25.5],
            ]
        ),
        -13,
        5.8,
    ),
    along(dict(cyl=[8.1, 3]), 12.5, 5.8, metal=True, colour="#c4c1ba"),
    along(dict(cyl=[3.6, 8]), 7.8, 5.8, cut=True),
]
for c, colour, n in (("green", "#0b5b45", "green headphones"), ("black", "#17161a", "black speaker")):
    P.part(
        f"split_socket_{c}",
        f"Splitter cable, {n} socket",
        "other",
        dict(w=photo(25.5, "B3", BOX, 1.5), d=photo(11.6, "B3", BOX, 1), h=est(11.6, "round body", 1)),
        dims=dict(hole_dia=est(3.6, "takes a 3.5 mm plug", 0.1)),
        profile=dict(kind="solids", what="opening toward +x", solids=SOCK, c="photo", src="B3", tol=1.5),
        look=dict(type="other"),
        material="moulded plastic",
        colour=colour,
        finish="satin",
        refs=CAB + [("MAGF", "both sockets beside the unit")],
        build=["Round body with a ribbed bend relief, metal nose with a 3.5 mm hole."],
    )
arc_path = lambda cx, cy, r, a0, a1, z, n=24: [
    [
        round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 1),
        round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 1),
        z,
    ]
    for i in range(n + 1)
]
P.part(
    "usb_cord",
    "USB cable, cord",
    "cable",
    dict(dia=photo(3.3, "B3", BOX, 0.4)),
    dims=dict(length=photo(1000, "B3", "three and a half turns of about 105 mm plus the ends; not stated", 150)),
    profile=dict(
        kind="solids",
        base="the desk",
        solids=[dict(path=arc_path(0, 0, 50, 180, 1240, 1.7, 90), dia=3.3)],
        c="photo",
        src="B3",
        tol=5,
    ),
    look=dict(type="other"),
    material="soft plastic",
    colour="#17161a",
    finish="satin black",
    refs=CAB,
    build=["Round cord, coiled. It can lie in any shape."],
)
P.part(
    "splitter_cord",
    "Splitter cable, two cords",
    "cable",
    dict(dia=photo(2.4, "B3", BOX, 0.4)),
    dims=dict(length=photo(110, "B3", "from the plug to a socket", 15)),
    profile=dict(
        kind="solids",
        base="the desk",
        solids=[dict(path=arc_path(0, 0, 32, 180, 360, 1.2), dia=2.4), dict(path=arc_path(0, 0, 27, 180, 360, 1.2), dia=2.4)],
        c="photo",
        src="B3",
        tol=5,
    ),
    look=dict(type="other"),
    material="soft plastic",
    colour="#17161a",
    finish="satin black",
    refs=CAB + [("MAG", "cords beside the unit")],
    build=["Two thin round cords from the plug to the two sockets."],
)

# ==== 6. PLACES =============================================================================================================
at = lambda x, y, tol=0.2, src="Q1", how="top view": (drw(x, src, how, tol), drw(y, src, how, tol))
low = lambda x, y, tol=0.8: (
    photo(x, "UNDER", "solved photo of the underside, set to the width of the feet in the rear view", tol),
    photo(y, "UNDER", "solved photo of the underside", tol),
)
P.place("bottom_tray", "body", CX, CY, FOOT)
P.place("top_shell", "cover", CX, CY, SEAM)
P.place("battery_door", "body.battery_door", *low(59.1, 23.7), 1.5, parent="body")
for n, (x, y) in enumerate(FEET, 1):
    P.place("foot", f"foot_{n}", drw(x, "Q1", "rear view", 0.3), photo(y, "UNDER", None, 0.8), 0, parent="body")
for n, (x, y) in enumerate(SCREWS, 1):
    P.place("case_screw", f"case_screw_{n}", *low(x, y), est(6.5, "head 5 mm up in its hole", 1.5), parent="body", face="bottom")
P.place("label_type", "bottom.label_type", *low(158.6, 37.5), 1.5, parent="body", face="bottom")
P.place("label_serial", "bottom.label_serial", *low(158.3, 126.4), 2.1, parent="body", face="bottom")
P.place("label_qc", "bottom.label_qc", *low(165.2, 66.8), 1.5, parent="body", face="bottom")
P.place("band_deck", "deck_left.band", *at(56.8, 106.7), H, parent="cover")
P.place("band_deck", "deck_right.band", *at(259.2, 106.7), H, parent="cover")
P.place("band_mixer", "mixer.band", *at(158.0, 89.85), H, parent="cover")
DARK = est(20.4, "the black begins about 1.6 below the top face", 3)
CAPAT = "middle of its travel, as in the drawing"
for k, name, q, jog, slot, turn in DECKS:
    P.place("jog_collar", f"{k}.jog_collar", *at(jog, JOG_Y), H, parent="cover")
    P.put("jog_rim", f"{k}.jog", at(jog, JOG_Y), k, f"Jog wheel, {name}", manual_ref="2", rot_deg=turn)
    P.place(
        "jog_disc", f"{k}.jog_disc", *at(jog, JOG_Y), H + drw(10.1, "Q1", "lies on the lip of the rim", 0.3), parent=f"{k}.jog"
    )
    P.place("fader_body", f"{k}.tempo_body", *at(slot, 53.73), DARK, parent="cover")
    P.put(
        "tempo_cap",
        f"{k}.tempo",
        at(slot, 53.72, 0.2, "Q1", CAPAT),
        k,
        f"Tempo fader, {name}",
        label="tempo",
        manual_ref="1",
        slot=dict(x=slot, y0=23.39, y1=84.07, w=3.04),
        marks=dict(count=11, pitch_mm=5.48, y_first=26.14),
    )
    for id, (part, x, y) in DKEYS.items():
        what = dict(shift="Shift", sync="Sync", cue="Cue", play="Play / pause")[id]
        P.put(
            part,
            f"{k}.{id}",
            at(x + q, y),
            k,
            f"{what}, {name}",
            manual_ref=dict(shift="5", sync="6", cue="7", play="8")[id],
            **(dict(cap_icon="play_pause") if id == "play" else dict(cap_text=id)),
        )
    for (id, word, sub), x in zip(MODES, COLS):
        P.put(
            "key_mode",
            f"{k}.{id}",
            at(x + q, MODE_Y),
            k,
            f"{word} mode, with shift {sub}, {name}",
            cap_text=word,
            sublabel=sub,
            manual_ref="9",
        )
    for n in range(8):
        P.put(
            "pad",
            f"{k}.pad_{n + 1}",
            at(COLS[n % 4] + q, PAD_Y[n // 4]),
            k,
            f"Pad {n + 1}, {name}",
            corner_text=str(n + 1),
            manual_ref="10",
        )
P.put(
    "led",
    "deck_left.led_battery",
    (photo(97.6, "MAG+B8+UTOP+TOP", "the drawing has it at 96.1", 0.4), photo(11.2, "MAG+B8+UTOP+TOP", None, 0.4)),
    "deck_left",
    "Battery light",
    label="battery",
    manual_ref="3",
)
P.put(
    "led",
    "deck_right.led_bluetooth",
    (photo(219.0, "MAG+B8+UTOP+TOP", "the drawing has it at 216.9", 0.4), photo(11.3, "MAG+B8+UTOP+TOP", None, 0.4)),
    "deck_right",
    "Bluetooth light",
    label="bluetooth",
    manual_ref="4",
)
for id, x, y, label, what, ref, turn in KNOBS:
    P.put("knob", f"mixer.{id}", at(x, y), "mixer", what, label=label, manual_ref=ref, rot_deg=turn, angle_deg=turn)
for id, x, y, what in FILTERS:
    P.put("knob_filter", f"mixer.{id}", at(x, y), "mixer", what, label="filter", manual_ref="14", rot_deg=0, angle_deg=0)
P.put(
    "knob_browser",
    "mixer.browser",
    at(*BROWSER),
    "mixer",
    "Browser: turn to choose, press to open",
    label="browser",
    manual_ref="16",
)
for id, (part, x, y) in ROUND.items():
    P.put(
        part,
        f"mixer.{id}",
        at(x, y),
        "mixer",
        dict(
            load_1="Load to deck 1",
            load_2="Load to deck 2",
            neural_mix="Neural Mix for the high, mid and low knobs",
            phones_1="Listen to deck 1",
            phones_2="Listen to deck 2",
        )[id],
        manual_ref=dict(load="15", neural="17", phones="19")[id.split("_")[0]],
        **(
            dict(cap_text=id[-1])
            if part == "key_load"
            else dict(cap_icon="headphones", label=id[-1]) if part == "key_phones" else {}
        ),
    )
for id, x, what in VOL:
    P.place("fader_body_short", f"mixer.{id}_body", *at(x, 129.09), DARK, parent="cover")
    P.put(
        "volume_cap",
        f"mixer.{id}",
        at(x, 131.0, 0.2, "Q1", "as in the drawing, near the middle"),
        "mixer",
        what,
        manual_ref="20",
        slot=dict(x=x, y0=111.61, y1=146.57, w=2.49),
        marks=dict(count=9, pitch_mm=3.78, y_first=113.7),
    )
P.place("xfader_body", "mixer.crossfader_body", *at(158, 159.1), DARK, parent="cover")
P.put(
    "xfader_cap",
    "mixer.crossfader",
    at(158, 159.19, 0.2, "Q1", "in the middle"),
    "mixer",
    "Crossfader",
    manual_ref="21",
    orientation="horizontal",
    slot=dict(y=159.1, x0=141.02, x1=174.98, w=2.5),
    marks=dict(count=7, pitch_mm=4.03, x_first=145.8),
    cap=dict(
        w=drw(8.05, "Q1", "x: along the slot", 0.15),
        d=drw(16.26, "Q1", "y: across the slot", 0.15),
        h=photo(12.6, "U46+MAG", None, 0.6),
        color=BLACK,
        finish="satin black",
        **LINE,
    ),
)
P.put(
    "usb_c",
    "rear.usb_c",
    (drw(USB_X, "Q1", "rear view", 0.15), drw(PORT_Z, "Q1", "rear view", 0.15)),
    "rear",
    "USB-C: charging and USB",
    face="rear",
    manual_ref="22",
)
P.put(
    "power_switch",
    "rear.power",
    (drw(SW_X, "Q1", "middle of the slot, rear view", 0.15), drw(PORT_Z, "Q1", "rear view", 0.15)),
    "rear",
    "On / off",
    face="rear",
    label="on - off",
    manual_ref="23",
)
loose = dict(parent="accessories", shown=False)
P.place(
    "cover",
    "accessories.cover",
    photo(158, "MAG", "middle", 1),
    photo(78.5, "MAG", "about 20 mm behind the unit, 3 mm in front of it", 2),
    photo(-9.5, "M5+MAGF", "turned over under the unit: the ledge at z 10 carries the white shell", 1.5),
    note="turned over, as in the maker pictures with a phone; left off in the normal view. Clipped on it lies the other way up, its flat face at z 46.5",
    **loose,
)
P.place(
    "cover_strip",
    "accessories.cover_strip",
    photo(158, "MAG", None, 1),
    photo(-10.5, "MAG", None, 2),
    photo(18, "MAGF", None, 3),
    **loose,
)
for part, x, y, turn in (
    ("usb_c_plug", 40, 235, 0),
    ("usb_a_plug", 170, 262, 0),
    ("usb_cord", 110, 250, 0),
    ("mini_plug", 235, 262, 180),
    ("splitter_cord", 262, 235, 0),
    ("split_socket_green", 312, 240, 0),
    ("split_socket_black", 312, 262, 0),
):
    P.place(
        part,
        f"accessories.{part}",
        est(x, "laid in front of the unit; loose", 50),
        est(y, "laid in front of the unit; loose", 50),
        0,
        rot=turn,
        note="loose; it can lie anywhere",
        **loose,
    )

# ==== 7. PRINTING (boxes round the ink; +-0.25 on the cover) ================================================================
FACE, KT, RT = 0.01, 1.03, 0.72
BAND = 0.06


def say(text, x0, y0, x1, y1, color=INK, level=FACE, cap=None, src=S, **k):
    cap = cap or (y1 - y0)
    P.print(
        "printed_text",
        [round(v, 2) for v in (x0, y0, x1, y1)],
        src,
        text=text,
        size_mm=round(cap, 2),
        text_size=round(cap / 0.716, 2),
        color=color,
        text_color=color,
        level=level,
        **k,
    )


def word(text, x, w, base, cap, color=INK, level=FACE, **k):
    """a word by its middle, width, base line and height of a capital; the box is the ink's own (letters without a tail or a stem make it lower)"""
    top = 1.0 if any(c in "bdfhkltNM1234567890" for c in text) else 0.74
    say(
        text,
        x - w / 2,
        base - cap * top,
        x + w / 2,
        base + (cap * 0.29 if any(c in "gpqyj" for c in text) else 0),
        color,
        level,
        cap,
        **k,
    )


fill = lambda x0, y0, x1, y1, color=INK, r=0.05, level=FACE, **k: P.print(
    "printed_fill", [round(v, 2) for v in (x0, y0, x1, y1)], S, color=color, corner_r=r, level=level, **k
)
bar = lambda x0, y0, x1, y1, **k: P.print("printed_line", [round(v, 2) for v in (x0, y0, x1, y1)], S, color=INK, level=FACE, **k)


def stroke(points, wide, color=INK, level=FACE, **k):
    xs, ys = [a for a, _ in points], [b for _, b in points]
    P.print(
        "printed_path",
        [round(min(xs) - wide / 2, 2), round(min(ys) - wide / 2, 2), round(max(xs) + wide / 2, 2), round(max(ys) + wide / 2, 2)],
        S,
        points=[[round(a, 2), round(b, 2)] for a, b in points],
        line_mm=wide,
        color=color,
        level=level,
        **k,
    )


def icon(name, x, y, outlines, **k):
    q = [[[round(x + a, 2), round(y + b, 2)] for a, b in L] for L in outlines]
    xs, ys = [a for L in q for a, _ in L], [b for L in q for _, b in L]
    P.print(
        "printed_icon", [min(xs), min(ys), max(xs), max(ys)], S, icon=name, outlines=q, **dict(dict(color=INK, level=FACE), **k)
    )


ring = lambda r, n=14: [[r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)] for i in range(n)]
move = lambda L, x, y: [[a + x, b + y] for a, b in L]
for k, name, q, jog, slot, turn in DECKS:
    s = q and 284.86
    # tempo scale: marks of the drawing (the real units print the outer ones up to 0.35 further out)
    for i in range(11):
        y, long = 26.14 + 5.477 * i, i in (0, 5, 10)
        a, t = (6.54, 0.2) if long else (8.2, 0.12)
        bar(a + s, y - t, 13.15 + s, y + t)
        bar(18.0 + s, y - t, (24.6 if long else 22.97) + s, y + t)
    fill(15.1 + s, 20.6, 16.05 + s, 20.98, what="minus sign of the tempo scale")
    fill(14.65 + s, 87.05, 16.6 + s, 87.4, what="plus sign"), fill(15.45 + s, 86.25, 15.8 + s, 88.2, what="plus sign")
    say("tempo", 11.6 + s, 89.6, 19.4 + s, 91.75, cap=1.75)
    say(name, 8.75 + (q and 201.5), 105.1, 22.45 + (q and 201.5), 108.2, level=BAND, bold=True)
    for (id, name_, sub), x in zip(MODES, COLS):
        w = {"pitch play": 9.6, "bounce loop": 12.5, "slicer": 5.3, "sampler": 8.3}[sub]
        word(sub, x + q, w, 126.87, 1.64, italic=True)
        w = {"hot cue": 8.9, "loop": 5.0, "fx": 2.2, "Neural Mix": 12.6}[name_]
        word(name_, x + q, w, 122.45, 1.9, "#f3f7f9", KT, on=f"{k}.{id}")
    for id, w, low_ in (("shift", 5.0, 1.15), ("sync", 5.4, 0.55), ("cue", 4.2, 0.7)):
        _, x, y = DKEYS[id]
        word(id, x + q, w, y + low_, 1.9, "#f3f7f9", KT, on=f"{k}.{id}", italic=id == "shift")
    x, y = 15.84 + q, 160.23
    lit = dict(color="#f3f7f9", level=KT, on=f"{k}.play")
    icon("play triangle", x, y, [[[-3.95, -1.7], [-1.0, 0], [-3.95, 1.7]]], text="play / pause", **lit)
    stroke([[x + 1.0, y - 1.7], [x - 0.1, y + 1.7]], 0.32, **lit)
    for u in (2.95, 3.8):
        fill(x + u, y - 1.7, x + u + 0.42, y + 1.7, r=0.03, **dict(lit))
    for n in range(8):
        cx, cy = COLS[n % 4] + q, PAD_Y[n // 4]
        say(str(n + 1), cx + 5.5, cy + 5.2, cx + 7.0, cy + 7.3, INK, 0.83, on=f"{k}.pad_{n + 1}")
    for dia, color, what in (
        (13.08, "#f59a0e", "orange disc in the middle of the jog"),
        (1.61, "#e8edee", "white dot in its middle"),
    ):
        P.print(
            "printed_dots",
            [round(v, 2) for v in (jog - dia / 2, JOG_Y - dia / 2, jog + dia / 2, JOG_Y + dia / 2)],
            "Q1",
            points=[[jog, JOG_Y]],
            dot_mm=dia,
            color=color,
            level=10.52 if dia > 5 else 10.53,
            note=what,
        )
word("battery", 97.4, 7.4, 15.95, 1.73)
word("bluetooth", 218.75, 10.2, 16.1, 1.78)
for id, x, y, label, what, ref, turn in KNOBS:
    P.print(
        "printed_dots",
        [x - 9.1, y - 9.1, x + 9.1, y + 9.1],
        S,
        centre=[x, y],
        r_mm=8.65,
        dot_mm=0.7,
        angles_deg=[a for a in range(-112, 113, 28) if a],
        points=[
            [round(x + 8.65 * math.sin(math.radians(a)), 2), round(y - 8.65 * math.cos(math.radians(a)), 2)]
            for a in range(-112, 113, 28)
            if a
        ],
        color=INK,
        level=FACE,
        knob=f"mixer.{id}",
    )
    P.print(
        "printed_dots",
        [x - 6.1, y + 6.1, x + 6.1, y + 7.2],
        S,
        centre=[x, y],
        r_mm=8.65,
        dot_mm=1.05,
        points=[[round(x + s * 5.56, 2), round(y + 6.63, 2)] for s in (-1, 1)],
        color=INK,
        level=FACE,
        knob=f"mixer.{id}",
        note="end dots, larger",
    )
    bar(x - 0.15, y - 10.1, x + 0.15, y - 8.3, knob=f"mixer.{id}", note="middle mark")
    w = {"high / gain": 11.6, "mid": 3.9, "low": 3.7, "master": 7.0}[label]
    y0 = {"high / gain": 24.05, "mid": 49.35, "low": 73.7, "master": 73.8}[label]
    say(label, x - w / 2, y0, x + w / 2, y0 + (2.35 if "g" in label else 1.8), cap=1.75)
for id, x, y, what in FILTERS:
    P.print(
        "printed_dots",
        [x - 10.3, y - 10.3, x + 10.3, y + 10.3],
        S,
        centre=[x, y],
        r_mm=9.85,
        dot_mm=0.7,
        points=[
            [round(x + 9.85 * math.sin(math.radians(a)), 2), round(y - 9.85 * math.cos(math.radians(a)), 2)]
            for a in range(-120, 121, 30)
            if a
        ],
        color=INK,
        level=BAND,
        knob=f"mixer.{id}",
    )
    P.print(
        "printed_dots",
        [x - 5.6, y + 8.0, x + 5.6, y + 9.1],
        S,
        centre=[x, y],
        dot_mm=1.05,
        points=[[round(x + s * 5.0, 2), round(y + 8.55, 2)] for s in (-1, 1)],
        color=INK,
        level=BAND,
        knob=f"mixer.{id}",
        note="end dots, larger",
    )
    P.print(
        "printed_line", [x - 0.15, y - 10.8, x + 0.15, y - 9.2], S, color=INK, level=BAND, knob=f"mixer.{id}", note="middle mark"
    )
    say("filter", x - 2.3, 98.95, x + 2.3, 100.75, level=BAND, cap=1.75)
say("browser", 153.8, 34.6, 162.2, 36.4, cap=1.75)
for n, x in (("1", 147.05), ("2", 168.95)):
    say(n, x - 0.5, 95.05, x + 0.5, 96.55, level=BAND)
    say(n, x - 0.6, 9.9, x + 0.6, 11.9, "#eef0f0", RT, on=f"mixer.load_{n}")
# Neural Mix key: black ring, six lines, six signs
P.print(
    "printed_arc",
    [153.05, 41.85, 162.95, 51.75],
    S,
    centre=[158.0, 46.8],
    arcs=[dict(a0=0, a1=360)],
    r_outer=4.95,
    w_centre=0.85,
    w_ends=0.85,
    color=INK,
    level=FACE,
    note="ring round the key",
)
for s in (-1, 1):
    X = lambda v: 158.0 + s * v
    stroke([[X(8.35), 46.9], [X(4.9), 46.9]], 0.28)
    stroke([[X(8.35), 40.9], [X(5.1), 40.9], [X(4.5), 41.05], [X(3.9), 41.5], [X(3.05), 42.8]], 0.28)
    stroke([[X(8.35), 52.85], [X(5.1), 52.85], [X(4.5), 52.7], [X(3.9), 52.25], [X(3.05), 50.85]], 0.28)
for x in (147.5, 168.95):
    icon(
        "microphone with its cord",
        x,
        41.0,
        [
            [[0.2, -1.1], [0.6, -1.8], [1.2, -1.9], [1.55, -1.5], [1.5, -0.9], [0.8, -0.4]],
            [[0.05, -0.95], [0.65, -0.3], [-0.9, 1.35], [-1.35, 0.95]],
            [[-1.2, 1.2], [-1.3, 1.9], [-0.6, 1.75], [0.1, 1.3], [0.6, 1.35], [0.15, 1.5], [-0.5, 1.95], [-1.5, 2.05]],
        ],
    )
    icon(
        "three music notes",
        x,
        46.95,
        [
            move(ring(0.42), -1.2, 0.75),
            move(ring(0.42), 0.1, 0.45),
            [[-0.95, 0.75], [-0.8, 0.75], [-0.8, -1.0], [0.35, -1.25], [0.35, 0.45], [0.5, 0.45], [0.5, -1.6], [-0.95, -1.25]],
            move(ring(0.42), 1.15, 1.3),
            [[1.42, 1.3], [1.55, 1.3], [1.55, 0], [1.95, 0.6], [1.55, -0.6], [1.42, -0.6]],
        ],
    )
    icon(
        "drum with sticks",
        x,
        53.0,
        [
            [[-1.6, -0.4], [1.2, -0.4], [1.2, -0.15], [-1.6, -0.15]],
            [[-1.6, 1.2], [1.2, 1.2], [1.0, 1.5], [-1.4, 1.5]],
            [[-1.6, -0.4], [-1.4, -0.4], [-1.4, 1.3], [-1.6, 1.2]],
            [[1.0, -0.4], [1.2, -0.4], [1.2, 1.2], [1.0, 1.3]],
            [[-0.75, -0.2], [-0.6, -0.2], [-0.6, 1.3], [-0.75, 1.3]],
            [[0.2, -0.2], [0.35, -0.2], [0.35, 1.3], [0.2, 1.3]],
            [[0, -0.6], [1.5, -1.6], [1.6, -1.45], [0.1, -0.45]],
            [[-0.6, -0.9], [0.4, -0.6], [0.35, -0.45], [-0.65, -0.75]],
        ],
    )
for n, x in (("1", 147.05), ("2", 168.95)):
    k = dict(color="#23262b", level=RT, on=f"mixer.phones_{n}")
    P.print(
        "printed_arc",
        [x - 1.75, 88.0, x + 1.75, 91.4],
        S,
        centre=[x, 89.75],
        arcs=[dict(a0=-100, a1=100)],
        r_outer=1.75,
        w_centre=0.22,
        w_ends=0.22,
        **k,
    )
    for s in (-1, 1):
        icon(
            "ear pad of the headphones sign",
            x,
            90.35,
            [
                [[s * 1.05, -0.65], [s * 1.35, -0.65], [s * 1.35, 0.7], [s * 1.05, 0.7]],
                [[s * 1.5, -0.55], [s * 2.0, -0.3], [s * 2.05, 0.3], [s * 1.5, 0.6]],
            ],
            **k,
        )
# volume scales (nine marks on the real units; the drawing has them closer), crossfader scale (seven marks, 4.03 apart)
for id, x, what in VOL:
    for i in range(9):
        y, long = 113.75 + 3.78 * i, i in (0, 8)
        t = 0.2 if long else 0.12
        for s in (-1, 1):
            a, b = 2.35, 9.0 if long else 7.35
            bar(min(x + s * a, x + s * b), y - t, max(x + s * a, x + s * b), y + t)
for i in range(7):
    x, long = 158 + 4.03 * (i - 3), i in (0, 3, 6)
    t = 0.18 if long else 0.12
    bar(x - t, 149.8 if long else 151.4, x + t, 156.3)
    bar(x - t, 161.6, x + t, 168.4 if long else 166.6)
# rear wall: x as on the top, z above the desk
P.print(
    "printed_icon",
    [173.4, 20.75, 178.65, 23.15],
    "REAR+U19",
    face="rear",
    icon="battery with a flash",
    outlines=[
        [[178.65, 20.75], [174.05, 20.75], [174.05, 23.15], [178.65, 23.15]],
        [[174.05, 21.4], [173.4, 21.55], [173.4, 22.35], [174.05, 22.5]],
    ],
    line_mm=0.25,
    color=INK,
    note="outline of a lying battery, its nose toward the switch, a small flash in the middle",
)
P.print(
    "printed_icon",
    [175.9, 21.2, 176.6, 22.75],
    "REAR+U19",
    face="rear",
    icon="flash",
    outlines=[[[176.15, 22.75], [176.6, 21.9], [176.25, 21.9], [176.35, 21.2], [175.9, 22.05], [176.25, 22.05]]],
    color=INK,
)
P.print(
    "printed_text",
    [140.75, 21.4, 143.4, 22.8],
    "REAR+U19",
    face="rear",
    text="on",
    size_mm=1.9,
    text_size=2.65,
    color=INK,
    text_color=INK,
)
P.print("printed_line", [137.05, 21.95, 138.05, 22.2], "REAR+U19", face="rear", color=INK, note="dash between on and off")
P.print(
    "printed_text",
    [132.4, 21.4, 135.2, 23.3],
    "REAR+U19",
    face="rear",
    text="off",
    size_mm=1.9,
    text_size=2.65,
    color=INK,
    text_color=INK,
)
P.brand([9.0, 9.0, 24.9, 14.7], S, "logo of the partner app")
P.brand([264.6, 7.4, 309.9, 11.7], S, "product name in the maker's own lettering")
P.brand([145.0, 120.5, 171.1, 136.4], S, "maker logo")
P.brand([155.6, 44.4, 160.4, 49.2], S, "logo of the partner function on its round key", level=RT)
P.brand([283.5, 11.2, 304.4, 24.0], "REAR", "maker logo", face="rear")
P.brand([8.9, 14.8, 25.6, 20.9], "REAR", "logo of the partner app", face="rear")
P.brand([11.9, 12.5, 32.5, 25.0], "FRONT", "maker logo", face="front")
P.brand([288.5, 16.1, 304.9, 22.1], "FRONT", "logo of the partner app", face="front")

# ==== 8. PROOF AND WORDS ====================================================================================================
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="maker picture straight from above")
# HERO is left out: that picture is stretched by 8.7 % in height, so no camera fits it (see gaps)
for k, f in (("HERO", "cam-hero"), ("FRONT", "cam-front"), ("MAG", "cam-mag"), ("B8", "cam-b8"), ("REAR", "cam-rear")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.extra = dict(
    print_tolerance_mm=0.25,
    lettering=dict(
        src="U46",
        note="plain grotesque like Helvetica or Arial, all in lower case, capitals only in Neural Mix. Words on the cover: regular, 1.75 mm to the top of an l; on the keys 1.9 mm, under the mode keys 1.65 mm. Words with shift and the word shift: slanted. deck 1 and deck 2: a broad bold face, 3.1 mm high.",
    ),
    lights=dict(
        note="colours in use on real photos; blue pads in the maker pictures",
        shift="black, faint red shine",
        sync="red",
        cue="orange, green on one photo",
        play="green",
        modes="white when chosen, blue or violet else",
        pads="blue, cyan, violet, white",
        neural_mix="white",
        phones="blue",
        battery="green, yellow, orange",
        bluetooth="blue",
    ),
    drawing_against_real_units=dict(
        note="the vector drawing shows an earlier print",
        volume_mark_pitch=dict(drawing=3.64, maker_picture=3.77, real_photos=3.8),
        crossfader_marks=dict(
            drawing="9 marks, 3.65 apart", maker_picture="7 marks, 3.72 apart", real_photos="7 marks, 4.03 apart"
        ),
        tempo_mark_pitch=dict(drawing=5.48, maker_picture=5.47, real_photos=5.53),
        rear_words=dict(drawing="on - power - off", real_photos="on - off"),
        battery_door=dict(drawing="28.5 to 88.1", real_photos="28.2 to 90.0"),
    ),
    battery=dict(
        kind="built in, rechargeable",
        runtime_h=tp(10, "BAX", "up to"),
        door="underside, rear, below deck 1",
        charge="USB-C, 5 V 1.0 A",
    ),
    folds="no",
)
P.gaps = [
    "Size: the list and one shop say 315 x 174 x 40 mm. The maker's dimension picture says 316 x 174 x 44 mm, and the true-to-scale drawing gives 173.9 and 44.1 at a width of 316. 44 is measured to the knob tops; nothing on the unit is 40 mm high. 316 x 174 x 44 is used.",
    "Left end: no picture straight on. It is seen at an angle in HERO (plain white wall over the orange tray) and in outline on M5: no socket, no print.",
    "Right end: no picture straight on; seen at an angle in FRONT and in the used-unit photos: plain like the left end.",
    "Inside: no picture, teardown, exploded view or parts list was found; the radio module is an approved part of its own (its number is on the type label), so its filing would not show this unit.",
    "Not visible anywhere: walls and ribs inside the tray, circuit board, battery, key travel, faders under their slots, shafts of the knobs, depth of the screw holes.",
    "Volume and crossfader caps: height not shown in any straight view; 12.6 +-0.6 from angled photos.",
    "Real photos and drawing differ by up to 0.4 mm in y toward the front edge (0.6 % over the depth); the packet keeps the drawing for keys and controls and sets the print to it.",
    "The maker's angled picture (HERO) is stretched by 8.7 % in height: with that taken out, printing, knobs and jogs all fit to about 0.2 mm, without it knobs look 2 mm too tall. Do not read heights from it; use FRONT, REAR and MAG, which are true.",
    "Cameras: the lenses of MAG, B8 and REAR bend the picture. Printing in the middle fits to 0.3 mm, but toward the edges the lines lie up to about 1 mm (REAR, both ends of the case) off. The numbers do not come from these four cameras but from the drawing and from a joint solve that includes the bending.",
    "Protective cover: outline and heights come from a small drawing in the manual and photos through clear plastic: +-2 mm. Its snap hooks and the gap for the phone could not be measured.",
    "Cables: read on one photo of the box contents, +-1.5 mm; hidden thicknesses are estimates.",
    "The type label is described but its approval marks and logos are left blank; the serial number field is blank in the photo.",
    "The maker's own site and web shop, and several shops, refuse automated visits: their links are kept in images.json as not reached.",
]
P.brief = dict(
    summary="A flat white two-deck controller, 316 x 174 mm, on an orange tray: two black record-like jog wheels in white collars, sixteen milky pads, ten black knobs (seven with orange skirts, three larger with white rings), five black fader caps with orange lines, grey bands across the decks. USB-C and a slide switch in an orange field at the rear. Battery inside.",
    start_from="The packet hercules-djcontrol-mix shares the shape language: twisted jog cone, knob with an orange rib, saddle-shaped tempo cap, keys with a milky rim.",
    new_shapes=[
        "Rear wall whose middle is cut away with slanted ends so that the orange tray rises there, with two oval dishes.",
        "Jog disc with fine record grooves in a cone with 13 twisted facets.",
        "Large knob with a white bevelled ring and a finely ringed black disc.",
        'Clear cover that turns into a tray and phone stand (parent "accessories", shown = false).',
    ],
)
P.play = [
    "Tempo fader: speed of the track.",
    "Jog wheel: touch scratches or stops the track, the rim bends the speed; paused it moves through the track.",
    "shift: second use of the other keys (slanted words).",
    "sync, cue, play / pause: the usual deck keys.",
    "hot cue, loop, fx, Neural Mix: what the pads do; with shift pitch play, bounce loop, slicer, sampler.",
    "Pads 1 to 8: cues, loops, effects or parts of the track.",
    "high / gain, mid, low: tone of each deck; when the Neural Mix key is lit: voice, melody and drums.",
    "filter: one per deck, middle = off.",
    "browser: turn to scroll, press to open; keys 1 and 2 load the track.",
    "master: main volume. Volume faders and crossfader blend the decks.",
    "Headphones keys 1 and 2: listen to that deck.",
    "Rear: USB-C for charging, slide switch on - off.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
