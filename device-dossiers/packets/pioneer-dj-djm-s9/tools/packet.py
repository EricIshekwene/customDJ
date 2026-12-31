"""DJM-S9 packet. Run:  /home/user/envs/measure/bin/python tools/packet.py [out folder]   (needs the private raw folder; see sources.json)
x right, y toward the player, z above the desk, h above the top face. Heights in the outlines count from the level a piece stands on.
Kinds of numbers: drw = the manual's own drawing, photo = the maker's straight pictures laid flat at 8 to 11 px per mm (three colours agree
within 0.02 mm), or an angled picture with a solved camera, pub = printed by the maker, est = my guess with its reason."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "pioneer-dj-djm-s9"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ==== 1. sources ==========================================================================================================
M, Q, Q2, S = (
    "manual/DJM-S9_DRI1310A_manual.pdf",
    "manual/DJM-S9_DRH1336B_quickstart_manual.pdf",
    "manual/DJM-S9_DRH1334_quickstart_manual.pdf",
    "service/DJMS9.pdf",
)
P.source("TOP_D", M, page=6, title="Operating instructions p.6: top view drawing", tag="drw", tol=0.1)
P.source("MIX_D", M, page=7, title="Operating instructions p.7: mixer part, larger drawing", tag="drw", tol=0.1)
P.source("REAR_D", M, page=8, title="Operating instructions p.8: rear view drawing", tag="drw", tol=0.15)
P.source("FRONT_D", M, page=9, title="Operating instructions p.9: front view drawing", tag="drw", tol=0.15)
P.source("M30", M, page=30, title="Operating instructions p.30: how to take the fader panel off, screws and caps")
P.source("M31", M, page=31, title="Operating instructions p.31: spare caps, bumpers and their part numbers")
P.source("SPEC", Q, page=17, title="Quick start guide DRH1336B p.17: specifications")
P.source("SPEC2", Q2, page=17, title="Quick start guide DRH1334 p.17: specifications")
for k, p, t in (
    ("SM_EXT", 3, "exploded view, outside and channel faders"),
    ("SM_EXTL", 4, "parts list, outside and channel faders, with the gold numbers"),
    ("SM_CH1", 5, "exploded view, chassis 1: front panel, knobs, guards"),
    ("SM_CH1L", 6, "parts list, chassis 1"),
    ("SM_CH2", 7, "exploded view, chassis 2: case, rear panel, feet"),
    ("SM_CH2L", 8, "parts list, chassis 2"),
    ("SM_XF", 9, "exploded view and parts list, crossfader"),
    ("SM_PN1", 10, "exploded view, panel 1: levers and pads"),
    ("SM_PN1L", 11, "parts list, panel 1"),
    ("SM_PN2", 12, "exploded view, panel 2: keys, displays, upper panel"),
    ("SM_PN2L", 13, "parts list, panel 2, with the gold numbers"),
):
    P.source(k, S, page=p, title=f"Service manual RRV4627, {t}")
for c, name in (("", "black unit"), ("-s", "silver unit DJM-S9-S"), ("-n", "gold limited unit DJM-S9-N")):
    for n, view in {
        "": ((1, "TOP"), (2, "HERO"), (3, "FRONT"), (4, "REAR")),
        "-s": ((1, "TOP"), (2, "FRONT"), (3, "REAR"), (4, "HERO")),
        "-n": ((1, "TOP"), (2, "HERO"), (3, "FRONT"), (4, "REAR")),
    }[c]:
        what = dict(
            TOP="straight from above",
            HERO="three-quarter view from the front right",
            FRONT="straight from the front",
            REAR="straight from behind",
        )[view]
        P.source(
            view + c.replace("-", "_").upper(),
            f"pioneerdj_djm-s9{c}_{n}.png",
            title=f"Maker render, {name}, {what}",
            tag="photo",
            tol=0.1,
        )
for k, f, t in (
    ("C_LEVER", "1718E6B4-A56D-476B-B8DD-5E5917DEA06C.jpg", "effect lever and its frame"),
    ("C_METER", "237539A5-73C7-4F9D-BBBE-A24B34B875E7.jpg", "level meter"),
    ("C_USB", "54C86AAF-1636-4057-BB24-F24775875DF0.jpg", "USB sockets"),
    ("C_XF", "65DA2864-4284-4001-8126-959BBFE88A5E.jpg", "crossfader"),
    ("C_FILTER", "696C816F-A403-4B41-A16E-9A51CCE57619.jpg", "FILTER knob"),
    ("C_FX", "83CB8092-8FFB-48B9-8F80-E4F01DF7D2A1.jpg", "effect keys"),
    ("C_PADS", "8D26BB6F-A372-4D4C-8EB2-1EBC466D7020.jpg", "pads and PARAMETER keys"),
    ("C_INPUT", "90C8961B-E4F1-4B4D-835C-C11D14564A6F.jpg", "input selector"),
    ("C_MIC", "DAA3BC0F-9B70-4678-8063-1F37E54CD859.jpg", "microphone part of the front"),
):
    P.source(k, f, title=f"Maker close-up: {t}", tag="photo", tol=0.2)
P.source(
    "SET",
    "pioneerdj_djm-s9_5.png",
    title="Maker render, unit between two turntables, from the front and above, 3500 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "SET2", "pioneerdj_djm-s9_6.png", title="Maker render, unit in a set, from the front and above, 3776 px", tag="photo", tol=0.3
)
P.source(
    "SERATO", "sera_pioneer-djm-s9-hero-shot-xl.jpg", title="Serato hardware page, straight from above", tag="photo", tol=0.4
)
T, F, R = P.drawing("work/top.json", "TOP_D"), P.drawing("work/front.json", "FRONT_D"), P.drawing("work/rear.json", "REAR_D")
PT, PF, PR = (
    P.drawing("work/print-top.json", "TOP"),
    P.drawing("work/print-front.json", "FRONT"),
    P.drawing("work/print-rear.json", "REAR"),
)  # exact bounds of every printed word

# ---- small helpers -------------------------------------------------------------------------------------------------------
top = lambda v, how, tol=0.1: photo(v, "TOP", how, tol)  # read on the straight top picture
fro = lambda v, how, tol=0.1: photo(v, "FRONT", how, tol)  # ... front picture
rea = lambda v, how, tol=0.15: photo(v, "REAR", how, tol)  # ... rear picture
her = lambda v, how, tol=0.2: photo(v, "HERO", how, tol)  # ... angled picture, through its solved camera
r2 = lambda v: round(float(v), 2)


def circ(x, y, dia, n=48):
    return [[r2(x + dia / 2 * math.sin(2 * math.pi * i / n)), r2(y - dia / 2 * math.cos(2 * math.pi * i / n))] for i in range(n)]


def rr(x, y, w, d, r, n=5):
    """rounded rectangle round (x, y)"""
    r = min(r, w / 2 - 0.01, d / 2 - 0.01)
    return [
        [
            r2(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / n))),
            r2(y + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / n))),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


def moved(points, dx, dy):
    return [[r2(x + dx), r2(y + dy)] for x, y in points]


def rows(*q):
    return [[float(a), r2(b)] for a, b in q]


def flutes(angles, cutter_r, z0, v0, z1, v1):
    """round grooves down the side of a knob: v0, v1 = distance of the groove's floor from the axis at the heights z0 and z1"""
    out = []
    for a in angles:
        s, c = math.sin(math.radians(a)), -math.cos(math.radians(a))
        a0, a1 = v0 + cutter_r, v1 + cutter_r
        L = math.hypot(z1 - z0, a1 - a0)
        out.append(
            dict(
                cyl=[r2(2 * cutter_r), r2(L)],
                at=[r2(a0 * s), r2(a0 * c), r2(z0)],
                axis=[round((a1 - a0) * s, 4), round((a1 - a0) * c, 4), r2(z1 - z0)],
                cut=True,
            )
        )
    return out


def pointer(line, w, colour="#f2f2f2", angle=0):
    """a raised white line: its side view [distance from the axis, height], as wide as w, turned to its angle"""
    return dict(pts=[[r2(-a), r2(b)] for a, b in line], d=w, turn=90 + angle, colour=colour)


ALL11 = [30 * i for i in range(1, 12)]  # eleven grooves: the twelfth place belongs to the pointer

# ==== 2. body =============================================================================================================
W, D = pub(267, "SPEC"), drw(378.75, "TOP_D", "rear edge of the frame to the front edge of the lower panel")
H, FOOT = fro(87.45, "desk to the top face, from the front picture; the drawing gives 87.54"), fro(
    10.0, "desk to the underside of the case"
)
Hf, Df, Wf = float(H), float(D), float(W)
P.identity = dict(
    brand="Pioneer DJ",
    model="DJM-S9",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="mixer",
    decks=2,
    mixer_channels=2,
    year_released=pub(2015, "SPEC2", "launch news of 6 August 2015"),
    status="discontinued",
    successor="DJM-S11",
    naming='Show as "in the style of a 2-channel battle mixer"; never as the maker\'s product.',
    colours=["black DJM-S9", "gold limited edition DJM-S9-N", "silver DJM-S9-S"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(3.0, "front corners of the lower panel; the rear corners are 0.5 to 1", 0.3),
    published=dict(
        width_mm=pub(267, "SPEC"),
        depth_mm=pub(407.3, "SPEC", "with the knobs at the front and the ground posts at the rear"),
        height_mm=pub(107.9, "SPEC", "desk to the tallest knob"),
        weight_kg=pub(4.6, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=fro(107.86, "desk to the white line of the EQ knobs"),
        depth_with_front_guards_and_ground_posts_mm=top(
            402.4,
            "ground posts 13.05 behind the rear edge, top 378.75, front guards 10.6: 4.9 less than published; nothing stands out further on any picture",
            0.4,
        ),
        case_underside_above_desk_mm=FOOT,
        top_plate_thickness_mm=fro(1.94, "edge of the panel on the front picture"),
    ),
    feet=dict(count=4, dia_mm=19.9, centres_mm=[[33.6, 70.8], [233.4, 70.8], [33.6, 343.7], [233.4, 343.7]]),
    engine=dict(
        body_color="#131314",
        face_color="#161617",
        top_color="#0b0b0c",
        legend_color="#e6e6e6",
        legend_dim_color="#aab3b3",
        top_roughness=0.45,
        top_metalness=0.1,
    ),
    seams=[dict(y=153.65, x0=0, x1=50.5), dict(y=174.64, x0=68.5, x1=198.6), dict(y=153.65, x0=216.5, x1=267)],
)
P.materials = [
    dict(
        part="upper panel",
        material="plastic sheet, printed from behind (est)",
        finish="deep black high gloss, mirror-like",
        color="#050506",
        src="HERO",
    ),
    dict(
        part="lower panel",
        material="aluminium, 1.9 mm",
        finish="black with fine metal flakes, light grain; bright cut edge",
        color="#0f0f10",
        src="HERO",
    ),
    dict(part="case", material="ABS (est)", finish="fine matt black texture", color="#131314", src="HERO"),
    dict(part="rear panel", material="steel, painted", finish="satin black", color="#101011", src="REAR"),
    dict(
        part="front panel",
        material="plastic with painted face (est)",
        finish="satin black, light grey printing",
        color="#181819",
        src="FRONT",
    ),
]
P.specs = dict(
    power_w=pub(24, "SPEC"),
    standby_w=pub(0.4, "SPEC"),
    mains="AC 110 to 240 V, 50/60 Hz",
    weight_kg=4.6,
    audio="24 bit / 48 kHz",
    usb="two USB type B sockets for two computers",
    crossfader="contactless magnetic, with a tension screw at the front",
    pads="16 in two blocks of 8",
    displays="two small OLED screens",
)
P.io = [
    dict(panel="rear", what=w, count=n)
    for w, n in (
        ("PHONO in, RCA pair", 2),
        ("CD/LINE in, RCA pair", 2),
        ("AUX in, RCA pair", 1),
        ("MIC in, XLR and 6.35 mm combination socket", 1),
        ("MASTER 1 out, XLR", 2),
        ("MASTER 2 out, RCA pair", 1),
        ("BOOTH out, 6.35 mm TRS", 2),
        ("USB type B", 2),
        ("SIGNAL GND post", 2),
        ("AC IN, IEC", 1),
    )
] + [dict(panel="front", what="PHONES 6.35 mm", count=1), dict(panel="front", what="PHONES 3.5 mm", count=1)]
P.check("overall height, front picture", 107.86, 107.9, "SPEC", 0.3)
P.check("overall height, rear picture", 107.86, 107.9, "SPEC", 0.3)
P.check("overall height, front drawing", 108.07, 107.9, "SPEC", 0.3)
P.check("width of the top on three straight pictures, scaled by the drawn depth", 267.01, 267, "SPEC", 0.3)
P.check(
    "depth: ground posts 13.05 + top face 378.75 + front guards 10.6; the published figure is 4.9 mm more than any picture or drawing shows",
    402.4,
    407.3,
    "SPEC",
    1.5,
)

# ==== 3. case =============================================================================================================
# Places of the pieces in depth, all through the solved camera of the angled picture:
FACE = her(377.73, "face of the front panel: its printed lines agree at four places", 0.1)
FACEf = float(FACE)
BACK = her(3.75, "rear edge of the right side wall; the steel panel is taken as level with it", 0.6)
BACKf = float(BACK)
SEAM = her(365.75, "joint between the case and the front panel, on the right side wall", 0.2)
PLATE = fro(1.94, "edge of the lower panel on the front picture")  # z 85.51 to 87.45
CASE_TOP = Hf - 1.94
CX, CY = Wf / 2, Df / 2
UP_HOLES, LOW_HOLES, FRONT_HOLES = [], [], []  # filled by hole() below: every opening of the two panels, in top-face coordinates
UP_OUT = [
    [2.67, 3.19],
    [2.82, 2.84],
    [3.17, 2.69],
    [263.87, 2.69],
    [264.22, 2.84],
    [264.37, 3.19],
    [264.37, 152.91],
    [264.22, 153.26],
    [263.87, 153.41],
    [218.78, 153.41],
    [217.3, 153.75],
    [216.16, 154.6],
    [199.47, 173.54],
    [198.6, 174.17],
    [197.59, 174.39],
    [69.45, 174.39],
    [68.45, 174.17],
    [67.58, 173.54],
    [50.89, 154.6],
    [49.7, 153.75],
    [48.27, 153.41],
    [3.17, 153.41],
    [2.82, 153.26],
    [2.67, 152.91],
]
LOW_OUT = [
    [0.18, 154.41],
    [0.33, 154.06],
    [0.68, 153.91],
    [48.27, 153.91],
    [49.5, 154.17],
    [50.52, 154.93],
    [67.21, 173.87],
    [68.2, 174.62],
    [69.45, 174.89],
    [197.59, 174.89],
    [198.85, 174.62],
    [199.84, 173.87],
    [216.53, 154.93],
    [217.55, 154.17],
    [218.78, 153.91],
    [266.37, 153.91],
    [266.72, 154.06],
    [266.87, 154.41],
    [266.87, 375.66],
    [266.64, 376.81],
    [266.0, 377.78],
    [265.02, 378.43],
    [263.87, 378.65],
    [3.17, 378.65],
    [2.02, 378.43],
    [1.05, 377.78],
    [0.41, 376.81],
    [0.18, 375.66],
]
UP_C, LOW_C = (133.52, 88.54), (133.52, 266.28)  # middle of each outline: the own zero point of these two pieces


def hole(points, low=False):
    (LOW_HOLES if low else UP_HOLES).append(moved(points, -(LOW_C if low else UP_C)[0], -(LOW_C if low else UP_C)[1]))


CASE = [
    [1.0, 85.51],
    [1.0, 23.0],
    [1.45, 21.9],
    [9.6, 10.7],
    [10.9, 10.0],
    [256.1, 10.0],
    [257.4, 10.7],
    [265.55, 21.9],
    [266.0, 23.0],
    [266.0, 85.51],
]
YC = 184.75  # middle of the case in depth
SIDE, SUNK = [(93.35, 59.45), (288.15, 59.45)], 0.75  # screws of the side walls: y, z and how deep the head lies under the wall
CASEC = [[r2(x - 133.5), z] for x, z in CASE]
WELLS = [
    dict(box=[w, d, 60], at=[r2(x - 133.5), r2(y - YC), z], cut=True)
    for x in (85.58, 181.47)
    for w, d, y, z in ((26.5, 20.5, 140.28, 75.0), (30.1, 24.9, 140.23, 85.1))
]
P.part(
    "lower_case",
    "Lower case with both side walls",
    "chassis",
    dict(
        w=fro(265.0, "side walls at x 1.0 and 266.0"),
        d=her(362.0, "rear edge of the side wall at y 3.75 to the joint with the front panel at y 365.75", 0.6),
        h=fro(75.51, "underside at 10.0 to the panel edge at 85.51"),
    ),
    dims=dict(
        corner_cut_run=fro(9.9, "both lower corners, from the wall inwards"),
        corner_cut_rise=fro(13.0, "both lower corners, from the underside up"),
        rear_flange_w=rea(10.1, "the wall is folded round the rear corners: x 1.0 to 11.1", 0.3),
        side_recess_dia=her(9.2, "four round holes with a sunk screw", 0.3),
        side_recess_y=[her(y, "middle of the hole", 0.3) for y, _ in SIDE],
        side_recess_z=her(59.45, "middle of the holes above the desk", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="front elevation pulled along the depth; heights count from the desk. In truth a hollow tray: the exploded view shows walls folded in at the rear",
        front_outline=CASE,
        solids=[dict(pts=CASEC, d=362.0)]
        + WELLS
        + [
            dict(cyl=[9.2, 20.0], at=[s * (132.5 - SUNK - 1.6), r2(y - YC), z], axis=[s, 0, 0], cut=True)
            for s in (1, -1)
            for y, z in SIDE
        ]
        + [
            dict(
                pts=[[-122.6, 85.6], [122.6, 85.6], [122.6, 22.6], [116.5, 14.2], [-116.5, 14.2], [-122.6, 22.6]],
                d=2.0,
                at=[0.05, -181.0, 0],
                cut=True,
            )
        ],
        c="photo",
        src="FRONT",
        tol=0.15,
        base="the desk; zero point = x 133.5, y 184.75",
    ),
    look=dict(type="chassis"),
    material="ABS (est), a steel tray DNA1456 stands inside",
    colour="#131314",
    finish="fine matt black texture",
    detail=[
        "One plastic tray: underside, both side walls and the four feet are one piece.",
        "The lower corners are cut away at 53 degrees along the whole depth, with small radii.",
        "Each side wall carries sunk maker lettering (blank zone, y 115.7 to 264.8, z 43.4 to 64.9) and two sunk screws; both walls are the same on the exploded view.",
        "The front panel closes it at the front; the joint runs down the side 12 mm behind the front corner.",
        "The two wells under the effect levers are only drawn as deep as the levers need: the real tray is hollow there.",
    ],
    maker_part="DNK6442",
    refs=[
        ("FRONT", "outline with the cut corners and feet"),
        ("HERO", "right side wall with lettering and sunk screws"),
        ("SM_CH2", "the tray on its own, item 21"),
        ("REAR", "outline from behind"),
    ],
    build=[
        "Extrude the front outline along the depth.",
        "Round the long lower edges 0.8 mm.",
        "Sink the two screw holes of each side.",
        "Leave the lettering zone blank.",
    ],
    unknown=["wall thickness", "underside: vents, screws and label (no picture of the bottom was found)"],
)


def rim(a, h, r, n=8):
    return (
        [[-300, 0], [a, 0]]
        + [
            [r2(a - r + r * math.cos(math.radians(90 * i / n))), r2(h - r + r * math.sin(math.radians(90 * i / n)))]
            for i in range(n + 1)
        ]
        + [[-300, h]]
    )  # one long edge with a round shoulder


PANEL_XY = moved([[x, 47.755 * 2 - z] for x, z in CASE], -133.5, -47.755)
P.part(
    "front_panel",
    "Front panel",
    "panel",
    dict(
        w=fro(265.0, "same outline as the case"),
        d=fro(75.51, "height of the panel, z 10.0 to 85.51"),
        h=her(11.98, "its folded ends: joint with the case at y 365.75, face at y 377.73", 0.2),
    ),
    look=dict(type="panel"),
    dims=dict(
        outer_edge_r=fro(
            2.6, "round outer edge left, right, below and on the cut corners: shading from x 263.35 and z 12.65", 0.4
        )
    ),
    profile=dict(
        kind="solids",
        what="the outline pulled 11.98 mm, its outer edges rounded with 2.6 mm, then the openings cut through; xy and holes give the plan, solids the finished shape",
        xy=PANEL_XY,
        solids=[
            dict(
                xy=PANEL_XY,
                h=11.98,
                within=[
                    dict(pts=rim(a, 11.98, 2.6), d=700, turn=t)
                    for a, t in ((132.5, 0), (132.5, 180), (37.755, 90), (122.0, 36.04), (122.0, 143.96))
                ],
            )
        ],
        holes=FRONT_HOLES,
        base="lies on its back: x to the right, y down, height = out of the front; zero point = middle of the panel at x 133.5, z 47.76",
        c="photo",
        src="FRONT",
        tol=0.15,
    ),
    material="plastic (est)",
    colour="#181819",
    finish="satin black, light grey printing",
    maker_part="DXA2291 (gold unit DXA2298)",
    detail=[
        "Printed directly, no separate sheet.",
        "The two black guards are screwed on from behind.",
        "All openings are cut without a visible frame: long slot of the MIC lever, TALK OVER window, three REVERSE windows, two jack holes, a 2.1 mm hole for the lamp.",
        "Round the corner it is 12 mm deep: the joint with the case can be seen on both side walls.",
    ],
    refs=[
        ("FRONT", "whole panel straight on"),
        ("FRONT_D", "outline and openings"),
        ("SM_CH1", "the panel on its own, item 24"),
        ("C_MIC", "left part close up"),
        ("HERO", "round edge and joint on the side wall"),
    ],
    build=[
        "Extrude the outline 12 mm.",
        "Round the outer edges 2.6 mm.",
        "Cut the openings listed with each switch and jack.",
        "Print the lettering.",
    ],
    unknown=["true wall thickness"],
)
P.part(
    "guard",
    "Front guard",
    "panel",
    dict(
        w=fro(14.6, "x 11.46 to 26.0 at its foot"),
        d=fro(66.06, "z 15.73 to 81.79"),
        h=top(10.6, "front face at y 389.3 less the panel edge", 0.3),
    ),
    look=dict(type="panel"),
    dims=dict(
        front_field_w=top(7.9, "x 13.6 to 21.5 at the front"),
        front_field_d=fro(55.5, "z 20.5 to 76"),
        w_at_5mm=top(10.0, "x 13.14 to 23.13 at y 386"),
        w_at_10mm=top(12.95, "x 12.26 to 25.21 at y 381"),
    ),
    profile=dict(
        kind="solids",
        what="lofted block: foot, middle, front field",
        solids=[
            dict(
                pts=[[-7.3, 0], [7.3, 0], [6.5, 3.4], [4.4, 8.4], [2.8, 11.4], [-5.1, 11.4], [-5.6, 8.4], [-6.5, 3.4]],
                d=66.06,
                within=dict(
                    pts=[
                        [-33.03, 0],
                        [33.03, 0],
                        [32.2, 3.4],
                        [29.9, 8.4],
                        [27.75, 11.4],
                        [-27.75, 11.4],
                        [-29.9, 8.4],
                        [-32.2, 3.4],
                    ],
                    d=30,
                    turn=90,
                ),
                round=1.0,
            )
        ],
        c="photo",
        src="TOP",
        tol=0.3,
        base="the front panel; x to the right, y down as seen from the front",
    ),
    material="hard rubber or soft plastic (est)",
    colour="#151516",
    finish="matt black",
    maker_part="DNK6441",
    motion=None,
    detail=[
        "Bumper that protects the knobs when the unit stands upright.",
        "The outer side is steep, the inner side and both ends lean to the flat field at the front.",
        "The same piece is used twice; the right one is turned half round.",
    ],
    refs=[
        ("FRONT", "both guards straight on"),
        ("HERO", "guards at an angle"),
        ("TOP", "how far they stand out"),
        ("SM_CH1", "item 23, two of the same piece"),
    ],
    build=["Loft from the foot through the middle section to the front field.", "Round all edges about 1 mm."],
    unknown=["screws are on the inside"],
)
P.part(
    "rear_panel",
    "Rear panel",
    "panel",
    dict(
        w=rea(244.9, "x 11.1 to 256.0"),
        d=rea(63.2, "z 14.3 to 77.5, its upper edge is behind the apron"),
        h=est(1.0, "usual sheet steel", 0.3),
    ),
    look=dict(type="panel"),
    dims=dict(corner_cut_run=rea(6.05, "lower corners"), corner_cut_rise=rea(8.4, "lower corners, z 14.3 to 22.7")),
    profile=dict(
        kind="outline",
        xy=[[-122.45, -31.6], [122.45, -31.6], [122.45, 23.2], [116.4, 31.6], [-116.4, 31.6], [-122.45, 23.2]],
        holes=[],
        base="x to the right and y down as seen from behind; zero point = middle at x 133.55, z 45.9",
        c="photo",
        src="REAR",
        tol=0.2,
    ),
    material="painted steel",
    colour="#101011",
    finish="satin black, light grey frames",
    maker_part="DNC2118",
    detail=[
        "Holds all sockets; the light grey frames group them.",
        "Two square windows beside the mains inlet (x 251, x 211, z 41.8) show a light grey hook of the cable holder behind.",
        "A notch in the lower edge (x 135.9 to 142.8, z 14.3 to 17.4) shows a grey tab.",
    ],
    refs=[("REAR", "whole panel straight on"), ("REAR_D", "outline and sockets"), ("SM_CH2", "the panel on its own, item 15")],
    build=["Plate with the outline.", "Cut the holes of the sockets.", "Print frames and words."],
)
P.part(
    "panel_frame",
    "Frame of the top",
    "panel",
    dict(
        w=pub(267, "SPEC"),
        d=drw(153.4, "TOP_D", "its visible part ends where the lower panel begins"),
        h=fro(9.95, "apron from z 77.5 to the top at 87.45"),
    ),
    look=dict(type="panel"),
    dims=dict(
        rim_w=top(2.05, "grey rim left, right and rear"),
        gap_w=top(0.6, "black groove between rim and upper panel"),
        apron_x0=rea(8.25, "apron over the rear panel"),
        apron_x1=rea(258.7, "apron over the rear panel"),
        apron_z0=rea(77.5, "lower edge of the apron"),
        corner_r=top(0.8, "rear corners", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="rim with the opening for the upper panel, and the apron over the rear panel",
        solids=[
            dict(
                xy=rr(0, 0, 267, 153.4, 0.8),
                holes=[moved([[2.05, 2.05], [264.95, 2.05], [264.95, 153.0], [2.05, 153.0]], -133.5, -76.7)],
                h=1.94,
                at=[0, 0, 8.01],
            ),
            dict(box=[250.45, 4.0, 8.0], at=[-0.02, -73.6, 0]),
        ],
        c="photo",
        src="TOP",
        tol=0.15,
        base="z 77.5; zero point = middle at x 133.5, y 76.7",
    ),
    material="ABS (est)",
    colour="#2a2a2b",
    finish="satin black, the rim reflects the light",
    maker_part="DNK6438",
    detail=[
        "The whole upper part of the unit hangs on this frame: it also carries the pads and the mode keys under the lower panel.",
        "From above only a rim 2.05 mm wide shows round the glossy panel, then a black groove 0.6 mm wide.",
    ],
    refs=[
        ("TOP", "rim and groove"),
        ("HERO", "rim at the right rear edge"),
        ("REAR", "apron over the rear panel"),
        ("SM_PN2", "the frame from below, item 13"),
    ],
    build=["Rim with a rectangular opening.", "Apron at the rear.", "Black groove round the upper panel."],
    unknown=["the part under the lower panel is not visible"],
)
P.part(
    "upper_panel",
    "Upper panel, high gloss",
    "panel",
    dict(
        w=drw(261.7, "TOP_D", "F842"),
        d=drw(171.7, "TOP_D", "F842, with the middle part that reaches forward"),
        h=est(1.9, "as thick as the lower panel beside it", 0.4),
    ),
    look=dict(type="panel"),
    dims=dict(edge_line_w=top(0.35, "bright cut edge all round", 0.1), side_part_d=drw(150.72, "TOP_D", "F842, at both sides")),
    profile=dict(
        kind="outline",
        xy=moved(UP_OUT, -UP_C[0], -UP_C[1]),
        holes=UP_HOLES,
        base="z 85.55; zero point = middle at x 133.52, y 88.54",
        c="drw",
        src="TOP_D",
        tol=0.1,
    ),
    material="acrylic or polycarbonate, printed (est)",
    colour="#050506",
    finish="mirror gloss black, white and grey printing",
    maker_part="DNK6437 (gold unit DNK6459)",
    detail=[
        "The front edge steps forward between x 50 and 217 with two diagonal runs of 48.6 degrees and 3.4 mm radii.",
        "It lies level with the lower panel; a dark joint 0.5 mm wide separates them.",
        "Knobs and keys mirror themselves clearly in it.",
    ],
    refs=[
        ("TOP_D", "outline and every opening"),
        ("SM_PN2", "the panel on its own, item 23"),
        ("HERO", "gloss and reflections"),
        ("TOP", "printing"),
    ],
    build=["Extrude the outline.", "Cut every opening from this list.", "Gloss clear coat, roughness about 0.03."],
)
P.part(
    "lower_panel",
    "Lower panel, aluminium",
    "panel",
    dict(w=drw(266.69, "TOP_D", "F793"), d=drw(224.74, "TOP_D", "F793"), h=PLATE),
    look=dict(type="panel"),
    dims=dict(front_corner_r=drw(3.0, "TOP_D", "F793"), edge_line_w=top(0.3, "bright cut edge", 0.1)),
    profile=dict(
        kind="outline",
        xy=moved(LOW_OUT, -LOW_C[0], -LOW_C[1]),
        holes=LOW_HOLES,
        base="z 85.51; zero point = middle at x 133.52, y 266.28",
        c="drw",
        src="TOP_D",
        tol=0.1,
    ),
    material="aluminium",
    colour="#101011",
    finish="black paint with fine bright flakes; the cut edge is bright metal",
    maker_part="DNB1241 (gold unit DEA1038)",
    detail=[
        "Six sunk cross-head screws hold it; the knobs, caps and this panel come off to change the crossfader bumpers.",
        "Silver unit: grey fine-blasted metal with black printing. Gold unit: brushed gold, hairlines run left to right, black printing.",
    ],
    refs=[
        ("TOP_D", "outline and every opening"),
        ("SM_EXT", "the panel on its own, item 32"),
        ("HERO", "edge and finish"),
        ("M31", "how it comes off"),
        ("HERO_S", "silver version"),
        ("HERO_N", "gold version"),
    ],
    build=[
        "Extrude the outline 1.94 mm.",
        "Cut every opening from this list.",
        "Fine flake noise in the paint, bright cut edge 0.3 mm.",
    ],
)
P.part(
    "foot",
    "Moulded foot",
    "foot",
    dict(
        w=fro(33.8, "x 16.7 to 50.5 at the case"),
        d=drw(33.8, "SM_CH2", "round: its well inside the tray is a circle of 30.9 mm on the exploded view", 1.5),
        h=fro(9.0, "z 1.0 to 10.0"),
    ),
    look=dict(type="foot"),
    dims=dict(bottom_w=fro(22.9, "x 22.1 to 45.0 at z 1.0")),
    profile=dict(
        kind="revolve",
        what="cone that narrows downward",
        rz=rows((11.45, 0), (11.75, 0.5), (14.9, 6.0), (16.9, 9.0)),
        c="photo",
        src="FRONT",
        tol=0.3,
        base="z 1.0",
    ),
    material="ABS, one piece with the lower case (est)",
    colour="#121213",
    finish="satin black",
    refs=[
        ("FRONT", "two feet from the front"),
        ("SM_CH2", "wells of the feet inside the case tray"),
        ("REAR", "the feet from behind"),
    ],
    build=["Cone under each corner of the case, one piece with it."],
    unknown=["shape seen from below"],
)
P.part(
    "foot_cushion",
    "Rubber cushion of the foot",
    "foot",
    dict(dia=fro(19.9, "x 23.5 to 43.4"), h=fro(1.0, "z 0 to 1.0", 0.15)),
    look=dict(type="foot"),
    material="rubber",
    colour="#0b0b0b",
    finish="matt",
    maker_part="DEC3177",
    dims=dict(hole_dia=est(4.5, "small hole in the middle on the exploded view", 1.5)),
    refs=[("FRONT", "thin disc under the foot"), ("SM_CH2", "item 13, a round disc with a hole")],
    build=["Disc with a small hole, let into the foot."],
)
P.part(
    "panel_screw",
    "Screw of the lower panel",
    "screw",
    dict(dia=top(5.6, "head; a black gap follows to 6.1"), h=est(1.0, "flat head, sunk level with the panel", 0.3)),
    look=dict(type="screw"),
    dims=dict(
        opening_dia=top(7.36, "dished hole in the panel"),
        cross_len=top(2.8, "cross recess"),
        cross_w=top(0.85, "cross recess"),
        thread="M3 (est)",
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[5.6, 1.0], bevel=0.35),
            dict(box=[2.8, 0.85, 0.6], at=[0, 0, 0.55], cut=True),
            dict(box=[0.85, 2.8, 0.6], at=[0, 0, 0.55], cut=True),
            dict(rz=[[2.95, 0], [3.68, 0], [3.68, 0.9], [2.95, 0.35], [2.95, 0]], colour="#0a0a0a"),
        ],
        c="photo",
        src="TOP",
        tol=0.1,
        base="1.2 mm under the top face",
    ),
    material="steel",
    colour="#2b2b2c",
    finish="black, cross recess size 1; gold on the gold unit",
    maker_part="DBA1446 (gold unit DBA1447)",
    refs=[("TOP", "six screws straight on"), ("C_PADS", "one screw close up"), ("M30", "the six places"), ("SM_EXT", "item 44")],
    build=["Flat round head with a cross recess in a dished hole."],
    unknown=["length"],
)
P.part(
    "rear_screw",
    "Screw of the rear panel, large",
    "screw",
    dict(dia=rea(6.1, "head"), h=est(2.0, "pan head M3", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_len=rea(3.5, "cross recess", 0.3), cross_w=rea(1.0, "cross recess", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.1, 2.0], bevel=0.7),
            dict(box=[3.5, 1.0, 1.2], at=[0, 0, 0.9], cut=True),
            dict(box=[1.0, 3.5, 1.2], at=[0, 0, 0.9], cut=True),
        ],
        c="photo",
        src="REAR",
        tol=0.2,
        base="the rear panel",
    ),
    material="steel",
    colour="#1c1c1d",
    finish="black",
    maker_part="BBZ30P060FTB, BPZ30P080FTB",
    refs=[("REAR", "all rear screws"), ("REAR_D", "their places"), ("SM_CH2", "items 24, 26 and 31")],
    build=["Pan head with a cross recess."],
    unknown=["which place takes which of the listed screws"],
)
P.part(
    "rear_screw_small",
    "Screw of the rear panel, small",
    "screw",
    dict(
        dia=rea(5.0, "head"),
        h=top(1.25, "on the bosses of the mains socket, y -1.3 to -2.55, seen from above behind the rear edge", 0.2),
    ),
    look=dict(type="screw"),
    dims=dict(cross_len=rea(3.0, "cross recess", 0.3), cross_w=rea(0.9, "cross recess", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[5.0, 1.25], bevel=0.45),
            dict(box=[3.0, 0.9, 1.1], at=[0, 0, 0.55], cut=True),
            dict(box=[0.9, 3.0, 1.1], at=[0, 0, 0.55], cut=True),
        ],
        c="photo",
        src="REAR",
        tol=0.2,
        base="the rear panel",
    ),
    material="steel",
    colour="#1c1c1d",
    finish="black",
    maker_part="PPZ30P080FTB, DBA1340",
    refs=[("REAR", "at the XLR and USB sockets"), ("C_USB", "two of them close up"), ("SM_CH2", "items 31 and 32")],
    build=["Pan head with a cross recess."],
)
P.part(
    "side_screw",
    "Sunk screw of the side walls",
    "screw",
    dict(dia=her(6.5, "dark head in its hole, on the angled picture", 0.7), h=est(1.6, "countersunk head", 0.5)),
    look=dict(type="screw"),
    dims=dict(
        recess_dia=her(9.2, "round hole in the wall", 0.3),
        head_under_wall=her(0.75, "top of the head under the face of the wall", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.5, 1.6], bevel=0.3),
            dict(box=[3.4, 0.9, 0.9], at=[0, 0, 0.8], cut=True),
            dict(box=[0.9, 3.4, 0.9], at=[0, 0, 0.8], cut=True),
        ],
        c="photo",
        src="HERO",
        tol=0.7,
        base="floor of the round hole",
    ),
    material="steel",
    colour="#1c1c1d",
    finish="black",
    maker_part="IBZ30P080FTB",
    refs=[
        ("HERO", "two holes in the right side wall"),
        ("SM_EXT", "item 43, two on each side"),
        ("SM_CH2", "the holes in the tray"),
    ],
    build=["Round hole in the wall with the screw at its floor."],
    unknown=["depth of the hole"],
)

# ==== 4. knobs of the top =================================================================================================
WHITE, GREY, TAG, INK = "#e6e6e6", "#aab3b3", "#b5b7b7", "#17191a"
ROT = dict(kind="rotate", axis="z", range_deg=top(300, "end marks at 210 and 150 degrees", 1))


def knob(
    id,
    name,
    skirt_dia,
    height,
    body,
    collar,
    cuts,
    line,
    refs,
    colour="#1a1a1b",
    collar_colour=None,
    line_colour="#f2f2f2",
    kind="knob",
    style="knob_pointer",
    metal=False,
    dims=None,
    look=None,
    cap=None,
    src="FRONT",
    **kw,
):
    """body and collar: outlines [radius, height above the top face]; cuts = flutes(); line = pointer()"""
    whole = collar + [q for q in body if q[1] >= collar[-1][1]] if collar else body
    made = (
        [dict(rz=body, **(dict(colour=colour, metal=True) if metal else dict(colour=colour)))]
        + cuts
        + ([dict(rz=collar + [[0.5, collar[-1][1]]], colour=collar_colour or colour)] if collar else [])
        + (cap or [])
        + ([line] if line else [])
    )
    P.part(
        id,
        name,
        kind,
        dict(dia=skirt_dia, h=height),
        look=dict(
            dict(
                type=dict(knob="knob", encoder="encoder").get(kind, kind),
                style=style,
                cap_color=colour,
                body_color=colour,
                ribs=len(cuts),
            ),
            **(look or {}),
        ),
        dims=dims or {},
        profile=dict(kind="revolve", rz=whole, solids=made, base="top face", c="photo", src=src, tol=0.1),
        colour=colour,
        motion=kw.pop("motion", ROT),
        refs=refs,
        **kw,
    )


# big black knob with a skirt: MASTER, BOOTH, LEVEL/DEPTH
BIG = rows(
    (7.6, 2.5),
    (7.0, 2.85),
    (6.87, 3.15),
    (6.79, 3.75),
    (6.68, 4.65),
    (6.59, 5.55),
    (6.46, 7.05),
    (6.33, 8.55),
    (6.25, 10.05),
    (6.15, 11.55),
    (6.06, 13.05),
    (5.97, 14.55),
    (5.95, 15.45),
    (5.85, 15.75),
    (5.57, 16.05),
    (5.3, 16.15),
)
NECK = rows((3.55, 0), (3.55, 1.35), (8.0, 1.35), (8.0, 2.55))
knob(
    "knob_level",
    "Level knob (MASTER LEVEL, BOOTH LEVEL, LEVEL/DEPTH)",
    T["F2448"].dia,
    fro(16.15, "flat top at z 103.6"),
    BIG,
    NECK,
    flutes(ALL11, 1.45, 4.4, 6.1, 16.2, 5.35),
    pointer([(-0.45, 15.9), (-0.45, 16.85), (5.3, 16.85), (6.1, 16.2), (6.6, 9.0), (7.2, 2.5), (6.6, 2.5), (5.2, 15.9)], 1.15),
    [("TOP_D", "plan, F2448 F2481 F2512"), ("FRONT", "side outline"), ("HERO", "three knobs at an angle"), ("SM_EXT", "item 7")],
    material="plastic with a soft skin (est)",
    finish="satin black, flat spun top, white line",
    maker_part="DAA1198",
    dims=dict(
        skirt_dia=T["F2448"].dia,
        skirt_h=fro(1.2, "skirt from 1.35 to 2.55 above the panel"),
        gap_under_skirt=fro(1.35, "the knob floats on a 7.1 mm neck"),
        top_dia=fro(11.0, "flat top"),
        pointer_w=top(1.15, "white line"),
        pointer_top_h=fro(16.85, "the line stands 0.7 above the flat top"),
        flute_count=top(11, "counted, every 30 degrees but not under the line", 0),
        flute_w_deg=top(18, "width of one groove", 2),
        flute_depth=top(0.55, "groove in the rim", 0.15),
        opening_dia=est(7.6, "round hole round the 7.1 mm neck", 0.5),
    ),
    detail=[
        "Eleven round grooves every 30 degrees; the land between two grooves is 12 degrees wide; at the place of the twelfth stands the white line.",
        "The white line runs from the middle of the top over the edge and down the side to the skirt.",
    ],
    mount="push fit on a D shaft of 6 mm (est)",
    build=["Revolve the outline.", "Cut 11 grooves.", "Add skirt and neck.", "Add the white line as a raised rib."],
    unknown=["bore of the shaft"],
)
# EQ knob: the same body, longer, with a white skirt
EQB = rows(
    (7.4, 2.9),
    (6.8, 3.55),
    (6.69, 3.65),
    (6.58, 4.55),
    (6.43, 5.75),
    (6.31, 7.55),
    (6.21, 9.05),
    (6.07, 10.55),
    (5.98, 12.05),
    (5.91, 13.55),
    (5.85, 15.05),
    (5.75, 16.55),
    (5.67, 18.05),
    (5.64, 19.25),
    (5.44, 19.55),
    (5.15, 19.85),
    (5.0, 19.95),
)
knob(
    "knob_eq",
    "EQ knob (HI, MID, LOW)",
    T["F2330"].dia,
    fro(19.95, "flat top at z 107.4"),
    EQB,
    rows((3.55, 0), (3.55, 1.35), (8.0, 1.35), (8.0, 2.55), (7.2, 3.1)),
    flutes(ALL11, 1.45, 4.4, 6.0, 20.0, 5.05),
    pointer([(-0.45, 19.7), (-0.45, 20.52), (5.0, 20.52), (5.9, 19.8), (6.4, 10.0), (6.95, 3.3), (6.4, 3.3), (4.9, 19.7)], 1.15),
    [
        ("TOP_D", "plan, six circles"),
        ("FRONT", "side outline behind the faders"),
        ("REAR", "side outline with the line"),
        ("HERO", "six knobs at an angle"),
        ("SM_EXT", "item 9"),
    ],
    collar_colour="#dcdcdc",
    material="plastic; the white skirt is a second part or a second shot (est)",
    finish="satin black, white skirt, flat spun top, white line",
    maker_part="DAA1305",
    dims=dict(
        skirt_dia=T["F2330"].dia,
        skirt_h=fro(1.2, "skirt from 1.35 to 2.55, then a cone to 3.55"),
        gap_under_skirt=fro(1.35, "neck 7.1 mm wide"),
        top_dia=fro(10.3, "flat top"),
        pointer_w=top(1.15, "white line"),
        pointer_top_h=fro(20.52, "highest point of the whole unit, z 107.97"),
        flute_count=top(11, "counted", 0),
        flute_w_deg=top(18, "width of one groove", 2),
        flute_depth=top(0.6, "groove in the rim", 0.15),
        opening_dia=est(7.6, "round hole round the 7.1 mm neck", 0.5),
    ),
    look=dict(skirt_color="#dcdcdc"),
    detail=["Eleven round grooves, white line at the twelfth place.", "Only this knob has a white skirt."],
    mount="push fit on a D shaft of 6 mm (est)",
    build=["Revolve the outline.", "Cut 11 grooves.", "White skirt as its own body.", "White line as a raised rib."],
    unknown=["bore of the shaft"],
)
# TRIM: grey, narrow
TRB = rows((6.2, 2.5), (5.6, 3.3), (5.5, 4.0), (5.3, 8.0), (5.0, 13.0), (4.75, 16.7), (4.6, 17.3), (4.4, 17.5))
knob(
    "knob_trim",
    "TRIM knob",
    T["F2550"].dia,
    her(17.5, "flat top at z 104.9, on the angled picture", 0.2),
    TRB,
    rows((3.3, 0), (3.3, 1.3), (6.98, 1.3), (6.98, 2.4)),
    flutes(ALL11, 0.55, 3.6, 5.15, 17.6, 4.3),
    pointer([(-0.4, 17.2), (-0.4, 18.0), (4.4, 18.0), (4.95, 17.3), (5.8, 3.0), (5.3, 3.0), (4.3, 17.2)], 1.0),
    [("TOP_D", "plan, F2550 F2545"), ("HERO", "both knobs at an angle"), ("TOP", "grey top and grooves"), ("SM_EXT", "item 8")],
    colour="#8e8e90",
    style="knob_pointer grey cap",
    material="plastic",
    finish="satin grey, spun top, white line",
    maker_part="DAA1204",
    look=dict(cap_color="#aeaeae"),
    dims=dict(
        skirt_dia=T["F2550"].dia,
        top_dia=top(8.8, "flat top", 0.2),
        body_dia_bottom=top(11.0, "above the skirt", 0.3),
        pointer_w=top(1.0, "white line"),
        flute_count=top(11, "counted", 0),
        flute_w_deg=top(8, "narrow grooves", 1),
        opening_dia=est(7.2, "round hole round the neck", 0.5),
    ),
    detail=[
        "Eleven narrow grooves, 8 degrees wide each.",
        "Hidden behind other knobs from the front and the rear; its height comes from the angled picture.",
    ],
    mount="push fit on a D shaft of 6 mm (est)",
    build=["Revolve the outline.", "Cut 11 narrow grooves.", "White line."],
    unknown=["bore of the shaft"],
)
# FILTER: bright metal
FIB = rows(
    (7.15, 1.35),
    (7.07, 3.05),
    (6.97, 4.55),
    (6.88, 6.55),
    (6.75, 9.05),
    (6.63, 11.15),
    (6.5, 13.85),
    (6.37, 16.55),
    (6.06, 17.05),
    (5.75, 17.75),
    (5.55, 17.75),
)
knob(
    "knob_filter",
    "FILTER knob",
    top(14.3, "foot of the knob", 0.2),
    fro(17.75, "top at z 105.2"),
    FIB,
    rows((3.4, 0), (3.4, 1.35), (7.1, 1.35)),
    flutes([15 + 30 * i for i in range(12)], 1.3, 1.2, 6.55, 17.9, 5.7),
    pointer([(-0.4, 17.6), (-0.4, 18.15), (5.5, 18.15), (6.2, 17.5), (6.0, 17.2), (5.3, 17.6)], 1.0),
    [
        ("C_FILTER", "top straight on"),
        ("FRONT", "side outline"),
        ("HERO", "both knobs at an angle"),
        ("TOP_D", "plan"),
        ("SM_EXT", "item 12"),
    ],
    colour="#a9abae",
    style="knob_pointer chrome metal",
    metal=True,
    material="plastic with a bright metal coat (est), spun aluminium disc in the top",
    finish="bright metal; the disc in the top is spun",
    maker_part="DAA1320 (gold unit DAA1350)",
    cap=[dict(cyl=[11.1, 0.25], at=[0, 0, 17.62], colour="#c9cbce", metal=True)],
    dims=dict(
        top_disc_dia=fro(11.1, "spun disc"),
        top_dia=fro(12.7, "rim of the top"),
        pointer_w=top(1.0, "white line"),
        pointer_top_h=fro(18.15, "line at z 105.6"),
        flute_count=top(12, "counted, the first at 15 degrees", 0),
        flute_w_deg=top(19, "width of one groove", 2),
        opening_dia=est(7.4, "round hole round the neck", 0.5),
    ),
    detail=["Twelve round grooves; the white line lies on a land.", "Gold on the gold unit."],
    mount="push fit on a D shaft of 6 mm (est)",
    build=[
        "Revolve the outline.",
        "Cut 12 grooves at 15, 45, 75 degrees and so on.",
        "Spun disc in the top.",
        "Short white line from the middle to the edge.",
    ],
    unknown=["bore of the shaft"],
)
# BROWSE encoder
BRB = rows(
    (6.95, 3.2),
    (6.75, 3.45),
    (6.7, 3.75),
    (6.6, 4.65),
    (6.47, 5.55),
    (6.36, 7.05),
    (6.24, 8.55),
    (6.13, 10.05),
    (6.02, 11.55),
    (5.95, 13.05),
    (5.85, 14.55),
    (5.78, 16.05),
    (5.7, 17.55),
    (5.61, 19.65),
    (5.36, 19.95),
    (5.1, 20.15),
)
knob(
    "knob_browse",
    "BROWSE knob (turn and push)",
    T["F2422"].dia,
    fro(20.15, "flat top at z 107.6"),
    BRB,
    rows((4.0, 0), (4.0, 1.55), (8.0, 1.55), (8.0, 2.75), (7.0, 3.3)),
    flutes([30 * i for i in range(12)], 1.45, 4.6, 6.0, 20.2, 5.0),
    None,
    [
        ("TOP_D", "plan, F2422 F2435"),
        ("FRONT", "side outline"),
        ("REAR", "side outline from behind"),
        ("HERO", "both knobs at an angle"),
        ("SM_EXT", "item 10"),
    ],
    kind="encoder",
    style="encoder_large",
    material="plastic with a soft skin (est)",
    finish="satin black, flat spun top, no line",
    maker_part="DAA1344",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of a push encoder", 0.3)),
    dims=dict(
        skirt_dia=T["F2422"].dia,
        skirt_h=fro(1.2, "skirt from 1.55 to 2.75"),
        gap_under_skirt=fro(1.55, "neck 8 mm wide"),
        top_dia=fro(10.2, "flat top"),
        flute_count=top(12, "counted, the first at 0 degrees", 0),
        flute_w_deg=top(18, "width of one groove", 2),
        opening_dia=est(8.5, "round hole round the 8 mm neck", 0.5),
    ),
    detail=[
        "Twelve grooves, no line: it turns without end and can be pressed.",
        "The foot of each groove is rounded, 4.6 mm above the panel.",
    ],
    mount="push fit on the encoder shaft DSX1080",
    build=["Revolve the outline.", "Cut 12 grooves."],
    unknown=["clicks per turn"],
)
# input selector: a bar between two scooped sides
SEL = rows((7.2, 2.5), (6.9, 3.05), (6.75, 5.0), (6.5, 9.0), (6.2, 13.5), (6.0, 17.05), (5.75, 17.55), (5.5, 17.75))
knob(
    "knob_select",
    "Input selector knob",
    top(15.91, "skirt, read on three pictures"),
    fro(17.75, "top at z 105.2"),
    SEL,
    rows((3.55, 0), (3.55, 1.35), (7.95, 1.35), (7.95, 2.55)),
    [
        dict(
            pts=[[-9, 5.9], [-8.0, 6.6], [-6.2, 9.5], [-4.6, 13.0], [-3.35, 17.0], [-3.05, 19], [-9, 19]], d=20, turn=14, cut=True
        ),
        dict(pts=[[9, 5.9], [8.0, 6.6], [6.2, 9.5], [4.6, 13.0], [3.35, 17.0], [3.05, 19], [9, 19]], d=20, turn=14, cut=True),
    ],
    pointer([(2.6, 17.4), (2.6, 18.2), (5.4, 18.2), (6.3, 17.4), (7.1, 2.6), (6.6, 2.6), (5.3, 17.4)], 1.1, angle=0),
    [
        ("C_INPUT", "straight from above with the scale"),
        ("REAR", "scooped side"),
        ("HERO", "left and right knob at an angle"),
        ("TOP_D", "plan"),
        ("SM_EXT", "item 11"),
    ],
    style="knob_pointer",
    kind="knob",
    material="plastic",
    finish="satin black, white line",
    maker_part="DAA1345",
    motion=dict(kind="rotate in steps", axis="z", positions=6, angles_deg=[284, 317, 344, 12, 41, 73], range_deg=None),
    dims=dict(
        skirt_dia=top(15.91, "skirt"),
        bar_w_at_top=top(6.1, "bar between the two scoops", 0.3),
        scoop_foot_h=fro(5.9, "the scoops run down to z 93.3", 0.3),
        pointer_w=top(1.1, "white line"),
        opening_dia=est(7.6, "round hole round the neck", 0.5),
    ),
    detail=[
        "Round body with two hollow scoops, so that a bar 6 mm wide stays; the scoops end in a parabola.",
        "Drawn in the last left step, as on the maker pictures: the white line points to 284 degrees.",
        "The bar stands 90 degrees to the line in this drawing of the knob.",
    ],
    mount="push fit on the rotary switch DSG1131",
    build=["Revolve the body.", "Cut the two scoops.", "White line from the top edge down to the skirt."],
    unknown=["bore of the shaft"],
)
# small knobs: SAMPLER VOLUME, headphones LEVEL and MIXING
SMB = rows(
    (6.2, 2.45),
    (5.78, 2.65),
    (5.03, 2.95),
    (4.57, 3.25),
    (4.55, 3.55),
    (4.43, 4.75),
    (4.28, 5.95),
    (4.19, 7.15),
    (4.08, 8.65),
    (3.97, 9.85),
    (3.9, 11.05),
    (3.78, 12.25),
    (3.72, 13.15),
    (3.49, 13.45),
    (3.3, 13.65),
)
knob(
    "knob_small",
    "Small knob (SAMPLER VOLUME, headphones LEVEL and MIXING)",
    T["F2412"].dia,
    fro(13.65, "flat top at z 101.1"),
    SMB,
    rows((2.25, 0), (2.25, 1.35), (6.5, 1.35), (6.5, 2.45)),
    flutes(ALL11, 1.0, 4.0, 4.0, 13.7, 3.25),
    pointer([(-0.35, 13.4), (-0.35, 14.3), (3.3, 14.3), (4.0, 13.6), (4.9, 3.0), (4.4, 3.0), (3.2, 13.4)], 0.8),
    [
        ("TOP_D", "plan, F2412 F2391 F2401"),
        ("FRONT", "side outline"),
        ("HERO", "three knobs at an angle"),
        ("SM_EXT", "item 13"),
        ("M31", "part number"),
    ],
    material="plastic",
    finish="satin black, white line",
    maker_part="DAA1346",
    dims=dict(
        skirt_dia=T["F2412"].dia,
        skirt_h=fro(1.1, "skirt from 1.35 to 2.45"),
        top_dia=fro(6.6, "flat top"),
        pointer_w=top(0.8, "white line"),
        pointer_top_h=fro(14.3, "line at z 101.75"),
        flute_count=top(11, "counted", 0),
        flute_w_deg=top(18, "width of one groove", 2),
        opening_dia=top(5.4, "hole round the shaft, drawn on the exploded view", 0.8),
    ),
    detail=["A wide flat skirt, then a slim body.", "The three knobs pull off when the lower panel is opened (D shaft)."],
    mount="push fit on a D shaft",
    build=["Revolve the outline.", "Cut 11 grooves.", "White line."],
    unknown=["bore of the shaft"],
)

# ==== 5. keys, pads, levers, caps, displays ===============================================================================
RED, BLUE = "#ff2a2a", "#2081ff"
KEY_H = her(
    2.32, "top of the keys above the panel: their lettering laid flat on the black and on the silver angled picture", 0.05
)


def cap(bw, bd, tw, td, h, colour, window=None, r=0.6, glow=None):
    """a key: upright foot, bevelled edge, flat top, and the dark window let into it"""
    e = ((bw - tw) + (bd - td)) / 4
    s = [
        dict(
            inset=[[0, 0], [0, r2(h - 1.0)], [0.12, r2(h - 0.6)], [r2(e), r2(h)]],
            w=bw,
            d=bd,
            r=r,
            colour=colour,
            **(dict(glow=glow) if glow else {}),
        )
    ]
    return s + (
        [dict(inset=[[0, 0], [0, 0.05]], w=window[0], d=window[1], r=0.15, at=[0, 0, r2(h - 0.04)], colour="#191919")]
        if window
        else []
    )


def key(
    id,
    name,
    opening,
    base,
    flat,
    refs,
    maker,
    window=None,
    light=None,
    h=None,
    r=0.6,
    more=(),
    text_colour="#e8e8ea",
    opening_r=0.8,
    detail=(),
    colour="#2c2c2d",
    shared=None,
    src="TOP",
    **kw,
):
    h = h if h is not None else KEY_H
    hf = float(h)
    dims = dict(
        flat_top_w=top(flat[0], "flat top inside the bevel"),
        flat_top_d=top(flat[1], "flat top inside the bevel"),
        corner_r=top(r, "corners of the cap", 0.2),
        opening_w=opening[0],
        opening_d=opening[1],
        opening_corner_r=drw(opening_r, "TOP_D", "opening in the panel"),
    )
    if shared:
        dims = {k: v for k, v in dims.items() if not k.startswith("opening")}
        dims["shared_opening_w"], dims["shared_opening_d"] = opening
    if window:
        dims.update(window_w=top(window[0], "dark window"), window_d=top(window[1], "dark window"))
    P.part(
        id,
        name,
        "button",
        dict(w=top(base[0], "foot of the cap"), d=top(base[1], "foot of the cap"), h=h),
        look=dict(
            type="button",
            style="framed" if window else "dark_text",
            cap_color="#191919" if window else colour,
            light=light or text_colour,
            corner_r=r,
        ),
        dims=dims,
        profile=dict(
            kind="solids",
            solids=cap(*base, *flat, hf, light if light and window else colour, window, r, 0.55 if light and window else None)
            + list(more),
            c="photo",
            src=src,
            tol=0.1,
            base="top face",
        ),
        light=dict(colour=light, zone="bevelled edge and lettering" if window else "small bar") if light else None,
        material="clear plastic, painted black, lettering left open (est)" if window else "plastic, painted (est)",
        colour="#191919" if window else colour,
        finish="satin, bevel shines" if window else "fine matt black, legend printed",
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.2)),
        refs=refs,
        maker_part=maker,
        detail=list(detail)
        + [
            f"A black gap of {r2((float(opening[0]) - base[0]) / 2) if not shared else .55} mm runs round the cap inside its opening."
        ],
        build=["Rounded block with a 0.5 to 0.6 mm bevel."]
        + (
            ["Lay the dark window 0.01 mm over the top.", "Give the bevel the light colour."] if window else ["Print the legend."]
        ),
        unknown=["length of the foot under the panel"],
        **kw,
    )


O = lambda f: (T[f].w, T[f].h)
op = lambda w, d, how="opening in the panel": (drw(w, "TOP_D", how), drw(d, "TOP_D", how))
key(
    "key_back_load",
    "BACK and LOAD key",
    op(14.28, 8.99),
    (13.03, 7.81),
    (11.9, 6.6),
    [
        ("TOP_D", "openings"),
        ("TOP", "both decks straight on"),
        ("HERO", "keys at an angle"),
        ("SM_PN2", "item with BACK and LOAD on one bridge"),
    ],
    "DAC3085 (gold unit DAC3101)",
    detail=["BACK and LOAD of a deck are one moulding; under the panel a thin bridge joins them."],
)
key(
    "key_4beat",
    "4 BEAT LOOP key",
    op(34.26, 8.99),
    (33.1, 7.75),
    (32.0, 6.72),
    [("TOP_D", "opening"), ("TOP", "both decks straight on"), ("HERO", "key at an angle"), ("SM_PN2", "long key")],
    "DAC3082",
    window=(30.92, 5.63),
    light=RED,
)
key(
    "key_loop",
    "Loop key 1/2X or 2X",
    op(34.26, 8.94, "one opening for both keys and the piece between them"),
    (13.12, 7.77),
    (12.07, 6.72),
    [
        ("TOP_D", "shared opening"),
        ("TOP", "both decks straight on"),
        ("HERO", "keys at an angle"),
        ("SM_PN2", "pair on one piece"),
    ],
    "DAC3090",
    window=(10.94, 5.6),
    light=RED,
    shared=True,
    detail=["The two keys and the piece between them are one moulding in one opening."],
)
key(
    "key_param",
    "PARAMETER key",
    op(34.26, 8.99, "one opening for both keys and the piece between them"),
    (13.06, 7.76),
    (12.0, 6.7),
    [("TOP_D", "shared opening"), ("C_PADS", "pair close up"), ("HERO", "keys at an angle"), ("SM_PN2", "pair on one piece")],
    "DAC3094",
    window=(10.92, 5.57),
    light=RED,
    shared=True,
    detail=["The two keys and the piece between them are one moulding in one opening of the aluminium panel."],
)
key(
    "key_fx",
    "Effect select key",
    op(13.28, 11.99),
    (12.13, 10.81),
    (11.07, 9.73),
    [("C_FX", "six keys close up"), ("TOP_D", "openings"), ("HERO", "keys at an angle"), ("SM_PN2", "rows of three")],
    "DAC3084 (ECHO, BACK SPIN, FLANGER), DAC3093 (REVERB, VINYL BRAKE, PHASER), DAC3095 (FX1 row), DAC3096 (FX2 row)",
    window=(9.95, 8.57),
    light=BLUE,
    detail=["Three keys of a row are one moulding under the panel.", "All twelve light up blue."],
)
key(
    "key_beat",
    "Beat key left or right",
    op(14.28, 8.89),
    (13.03, 7.85),
    (11.92, 6.8),
    [("C_LEVER", "left key close up"), ("TOP_D", "openings"), ("HERO", "keys at an angle"), ("SM_PN2", "two single keys")],
    "DAC3091 (left), DAC3092 (right); gold unit DAC3103, DAC3104",
)
BAR = lambda w, d, colour: [
    dict(xy=rr(0, 0, w, d, r2(d / 2 - 0.01), 8), h=1.0, at=[0, 0, 2.2], cut=True),
    dict(xy=rr(0, 0, w, d, r2(d / 2 - 0.01), 8), h=0.1, at=[0, 0, 2.1], colour=colour, glow=1.0),
]  # its face lies 0.12 under the top of the key
key(
    "key_fx_on",
    "SAMPLER or AUX FX ON key",
    op(14.28, 8.99),
    (13.03, 7.84),
    (11.95, 6.65),
    [("C_LEVER", "left key close up"), ("TOP_D", "openings"), ("HERO", "keys at an angle"), ("SM_PN2", "two single keys")],
    "DXA2289",
    light="#1389f8",
    more=BAR(6.46, 0.97, "#1389f8"),
    detail=["A blue light bar 6.46 x 0.97 mm with round ends sits in the middle, 0.12 mm under the top."],
)
key(
    "key_tap",
    "TAP key",
    op(14.28, 8.99),
    (13.03, 7.84),
    (11.95, 6.65),
    [("TOP_D", "opening"), ("TOP", "straight on"), ("HERO", "at an angle"), ("SM_PN2", "single key")],
    "DAC3087 (gold unit DAC3102)",
)
key(
    "key_shift",
    "SHIFT key",
    op(20.28, 9.39),
    (19.03, 8.35),
    (18.0, 7.1),
    [("TOP_D", "opening"), ("TOP", "straight on"), ("HERO", "at an angle"), ("SM_PN2", "one piece with the PANEL/UTILITY key")],
    "DXA2288 (gold unit DXA2290)",
    more=[dict(box=[11.0, 3.97, 0.03], at=[0.04, 0.12, 2.3], colour="#b9babb")],
    text_colour="#e0e0e0",
    detail=["A silver field 11.0 x 3.97 mm carries the dark lettering."],
)
key(
    "key_utility",
    "PANEL/UTILITY key",
    op(11.79, 5.29),
    (10.3, 4.2),
    (9.35, 2.96),
    [("TOP_D", "oval opening"), ("TOP", "straight on"), ("HERO", "at an angle"), ("SM_PN2", "one piece with the SHIFT key")],
    "DXA2288 (gold unit DXA2290)",
    light="#f0145a",
    r=2.09,
    opening_r=2.63,
    more=BAR(3.94, 0.97, "#f0145a"),
    detail=["Oval key, as tall as the others, with a red light bar 3.94 x 0.97 mm that lies 0.12 mm under the top."],
)
P.part(
    "key_bridge",
    "Piece between two paired keys",
    "other",
    dict(w=top(5.6, "x 20.6 to 26.25"), d=top(8.1, "y 79.9 to 88.0"), h=est(0.6, "thickness not visible", 0.4)),
    look=dict(type="bridge"),
    dims=dict(highlight_y=top(1.5, "light line in front of the middle")),
    profile=dict(
        kind="solids",
        what="shallow dish, hollow from the rear to the front",
        solids=[
            dict(
                pts=[
                    [-4.05, 0],
                    [4.05, 0],
                    [4.05, 0.6],
                    [2.9, 0.2],
                    [1.5, 0.06],
                    [0, 0.03],
                    [-1.5, 0.06],
                    [-2.9, 0.2],
                    [-4.05, 0.6],
                ],
                d=5.6,
                turn=90,
            )
        ],
        c="est",
        src="TOP",
        tol=0.5,
        base="top face",
    ),
    material="the same moulding as the two keys",
    colour="#1b1b1c",
    finish="high gloss black; shows one soft light band",
    maker_part="DAC3090, DAC3094",
    detail=[
        "It lies a little lower than the panel: on the angled picture a dark gap and the edge of the opening can be seen behind it.",
        "The shading (dark at the rear, bright band at y 85.5, dark edge) is that of a hollow gloss surface.",
    ],
    refs=[
        ("C_PADS", "between the two PARAMETER keys"),
        ("TOP", "four places straight on"),
        ("HERO", "at an angle"),
        ("SM_PN2", "pair on one piece"),
    ],
    build=["Hollow strip between the two keys.", "High gloss."],
    unknown=["true curve"],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=top(20.23, "visible rubber"),
        d=top(20.23, "visible rubber"),
        h=fro(1.98, "top of the front row above the panel edge, on the straight front picture", 0.1),
    ),
    look=dict(type="performance_pad", style="pad_rgb", light="RGB", corner_r=1.3),
    dims=dict(
        corner_r=top(1.3, "corners of the rubber", 0.2),
        edge_band_w=top(0.9, "bevelled edge, brighter than the field", 0.2),
        opening_w=T["F796"].w,
        opening_d=T["F796"].h,
        opening_corner_r=drw(1.91, "TOP_D", "F796"),
        pitch=drw(25.77, "TOP_D", "left to right and rear to front", 0.03),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 1.1], [0.25, 1.6], [0.9, 1.98]], w=20.23, d=20.23, r=1.3)],
        c="photo",
        src="TOP",
        tol=0.2,
        base="top face",
    ),
    light=dict(colour="RGB, each pad on its own", zone="whole pad, brightest in the middle"),
    material="translucent silicone rubber",
    colour="#d9d9dc",
    finish="smooth matt",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber pad on contact switches", 0.3)),
    maker_part="DEB2014 (one mat of 8, used twice)",
    detail=[
        "Eight pads of a deck are one rubber mat under the panel.",
        "A black gap 0.77 mm wide runs round each pad.",
        "Off: light milky grey. Colours in the maker picture, rear row: red, orange, blue, yellow; front row: green, pink, light blue, purple.",
    ],
    refs=[
        ("C_PADS", "eight pads close up"),
        ("TOP_D", "all sixteen openings"),
        ("HERO", "pads at an angle"),
        ("SM_PN1", "the mat on its own"),
    ],
    build=["Rounded square block with a soft bevel.", "Light it from below with a bright middle."],
    unknown=["thickness under the panel"],
)
P.part(
    "key_mode",
    "PAD MODE key",
    "button",
    dict(
        w=top(14.98, "visible rubber"),
        d=top(9.49, "visible rubber"),
        h=her(2.28, "top of the key above the panel: its lettering laid flat on the angled picture", 0.08),
    ),
    look=dict(type="button", style="rubber", cap_color="#d0d0d0", light="#202020", corner_r=1.1),
    dims=dict(
        lit_top_w=top(14.12, "flat top"),
        lit_top_d=top(8.69, "flat top"),
        corner_r=top(1.1, "corners", 0.2),
        opening_w=T["F2019"].w,
        opening_d=T["F2019"].h,
        opening_corner_r=drw(1.2, "TOP_D", "F2019"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 1.55], [0.15, 2.0], [0.43, 2.28]], w=14.98, d=9.49, r=1.1)],
        c="photo",
        src="TOP",
        tol=0.15,
        base="top face",
    ),
    light=dict(colour="white, turquoise, red, violet", zone="whole key"),
    material="translucent silicone rubber",
    colour="#d8d8da",
    finish="smooth matt, black lettering",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber key", 0.3)),
    maker_part="DEB2015 (one mat of four)",
    refs=[("TOP", "four keys straight on"), ("TOP_D", "openings"), ("HERO", "at an angle"), ("SM_PN1", "the mat on its own")],
    detail=["Four keys on one rubber mat.", "The lettering is black on the lit rubber."],
    build=["Rounded block with a soft bevel.", "Black lettering on top."],
    unknown=["thickness under the panel"],
)


# ---- effect lever: frame, drum and blade
# frame: four mitred bars with the same cross section, heights above their foot at z 85.13. The rim is level with the panel, then a round edge, then a slope down to the window.
def bar(out, line_, slope_, win, mitre, turn):
    return dict(
        pts=[[-out, 0], [-out, 2.27], [-line_, 1.97], [-slope_, 1.91], [-win, 0.6], [-win, 0]],
        d=40,
        turn=turn,
        within=[dict(xy=mitre, h=6, at=[0, 0, -1]), dict(xy=rr(0, 0, 29.87, 24.67, 4.0, 10), h=6, at=[0, 0, -1])],
    )


def mitre(sx, sy):
    return (
        [[14.935, 12.335], [13.985, 11.385], [12.97, 9.87], [12.97, -9.87], [13.985, -11.385], [14.935, -12.335]]
        if sx > 0
        else (
            [[-14.935, 12.335], [-13.985, 11.385], [-12.97, 9.87], [-12.97, -9.87], [-13.985, -11.385], [-14.935, -12.335]]
            if sx < 0
            else [
                [14.935, sy * 12.335],
                [13.985, sy * 11.385],
                [12.97, sy * 9.87],
                [-12.97, sy * 9.87],
                [-13.985, sy * 11.385],
                [-14.935, sy * 12.335],
            ]
        )
    )


P.part(
    "lever_frame",
    "Frame of the effect lever",
    "bezel",
    dict(
        w=T["F841"].w,
        d=T["F841"].h,
        h=her(2.27, "outer edge level with the panel (z 87.4) down to the lower edge of its inner lip (z 85.13)", 0.2),
    ),
    look=dict(type="bezel"),
    dims=dict(
        corner_r=drw(4.0, "TOP_D", "F841"),
        window_w=T["F922"].w,
        window_d=T["F922"].h,
        window_corner_r=drw(1.0, "TOP_D", "F922"),
        bright_line_w=top(0.45, "bright line 0.5 to 0.95 mm inside the edge: light on the round shoulder", 0.1),
        shoulder_z=her(87.1, "height of that line above the desk", 0.1),
        window_edge_z=her(85.73, "lower end of the slope above the desk", 0.15),
    ),
    profile=dict(
        kind="solids",
        what="four bars, cross section [distance from the outer edge, height above the foot]: 0 2.27, 0.5 1.97, 0.95 1.91, then the slope to the window edge at 0.6 and straight down",
        solids=[
            bar(14.935, 14.435, 13.985, 12.97, mitre(-1, 0), 0),
            bar(14.935, 14.435, 13.985, 12.97, mitre(1, 0), 180),
            bar(12.335, 11.835, 11.385, 9.87, mitre(0, -1), 90),
            bar(12.335, 11.835, 11.385, 9.87, mitre(0, 1), 270),
        ],
        c="photo",
        src="HERO",
        tol=0.15,
        base="z 85.13",
    ),
    material="plastic with a bright metal coat",
    colour="#8b8c8e",
    finish="polished; the inner slope mirrors light at the rear and front",
    maker_part="DNK6435 (holder)",
    detail=[
        "It does not stand above the panel: only its round shoulder catches the light and shows as a bright line all round.",
        "Inside the shoulder a mirror slope falls 1.3 mm to the window.",
        "The drawing puts the window 0.05 mm nearer to the player than the frame.",
        "Gold on the gold unit.",
    ],
    refs=[
        ("C_LEVER", "close up"),
        ("TOP_D", "outer edge and window"),
        ("HERO", "both frames at an angle"),
        ("SM_PN1", "holder with frame"),
    ],
    build=["Pull the cross section round the rounded rectangle.", "Round the shoulder about 0.3 mm.", "Polished metal."],
    unknown=["depth of the lip under the window edge"],
)
P.part(
    "lever_drum",
    "Round cover under the effect lever",
    "other",
    dict(
        w=her(24.3, "its round ends at x 73.4 and 97.7", 0.3),
        d=T["F922"].h,
        h=her(11.9, "top of the drum at z 86.9 down to the floor of the well", 1.0),
    ),
    look=dict(type="drum"),
    dims=dict(
        drum_dia=her(29.0, "radius 14.5 from the round end edges and the light band", 1.0),
        axis_y=her(141.5, "middle line of the drum", 0.4),
        axis_z=her(72.4, "middle line of the drum above the desk", 0.8),
        under_panel=her(0.55, "its top lies under the panel face", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="the part of a cylinder that can be seen in the window",
        solids=[dict(cyl=[29.0, 24.3], at=[-12.15, 0, -2.6], axis=[1, 0, 0], within=dict(box=[30, 19.74, 30], at=[0, -1.22, 0]))],
        c="photo",
        src="HERO",
        tol=0.5,
        base="z 75.0; zero point = middle line of the drum at y 141.5",
    ),
    material="plastic",
    colour="#232324",
    finish="satin black, shows a soft light band behind the lever",
    maker_part="DAC3081 (one piece with the lever)",
    motion=dict(kind="turns with the lever", axis="x", axis_z_mm=72.4),
    detail=[
        "It closes the window while the lever moves: lever and drum turn round the same line.",
        "Its two round end edges can be seen in the window left and right.",
    ],
    refs=[
        ("C_LEVER", "light band and round end edges"),
        ("HERO", "end edges at an angle"),
        ("TOP", "both levers"),
        ("SM_PN1", "lever on its own"),
    ],
    build=["Cylinder left to right, 29 mm thick, cut to the window."],
    unknown=["what is under the part that can be seen"],
)


def shoulder(half, z, top_, r, n=8, foot=None):
    """right half of an outline with a round upper corner, then mirrored: half = [[half width, height], ...] from the foot up"""
    a = half + [
        [r2(z - r + r * math.cos(math.radians(90 * i / n))), r2(top_ - r + r * math.sin(math.radians(90 * i / n)))]
        for i in range(n + 1)
    ]
    return [[-u, v] for u, v in a][::-1] + a


LEV = shoulder([[11.5, -1.2], [11.27, 3.05]], 10.78, 14.48, 1.65)
LGT = shoulder([[11.0, 0.65], [10.45, 7.0]], 9.95, 13.93, 1.5)
SEC = [[-3.85, -1.2], [3.85, -1.2], [3.05, 13.88], [2.45, 14.48], [-2.45, 14.48], [-3.05, 13.88]]
CHA = [[-11.58, -1.2], [11.58, -1.2], [10.48, 14.6], [-10.48, 14.6]]
P.part(
    "fx_lever",
    "Effect lever",
    "lever",
    dict(
        w=her(23.0, "foot of the blade, where it stands on the drum", 0.2),
        d=her(7.7, "foot of the blade, y 137.75 to 145.45", 0.2),
        h=fro(14.48, "top edge at z 101.93"),
    ),
    look=dict(type="paddle_lever", style="paddle_lever", light="#007aff", cap_color="#353535"),
    dims=dict(
        foot_under_top=her(1.2, "its foot meets the drum at z 86.25", 0.2),
        width_at_z90=fro(22.54, "half width 11.27 at z 90.5"),
        width_under_corners=fro(21.56, "half width 10.78 at z 100.25"),
        top_corner_r=fro(1.65, "both upper corners", 0.2),
        depth_at_top=top(4.9, "flat top", 0.2),
        bevel_w=top(0.6, "long bevels, 45 degrees", 0.15),
        corner_chamfer=top(0.9, "the four upright corners, seen from above; 0.46 on the wide side", 0.2),
        light_d=top(2.12, "blue bar, y 140.5 to 142.62"),
        light_under_top=her(0.57, "top of the blue bar under the top of the shells", 0.15),
        light_w_at_foot=her(22.0, "blue strips on both narrow ends at z 88.1", 0.3),
        slot_from=her(0.65, "height above the panel where the slot begins; below it both shells are one piece", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="two black shells joined at the foot, with a light guide between them; all sides lean in 3 degrees",
        solids=[
            dict(
                pts=LEV, d=7.7, within=[dict(pts=SEC, d=30, turn=90), dict(pts=CHA, d=60, turn=27), dict(pts=CHA, d=60, turn=-27)]
            ),
            dict(box=[30, 2.12, 30], at=[0, -0.02, 0.65], cut=True),
            dict(pts=LGT, d=2.12, at=[0, -0.02, 0], colour="#308bf6", glow=1.0),
        ],
        c="photo",
        src="HERO",
        tol=0.2,
        base="top face; the foot stands on the drum 1.2 mm lower",
    ),
    light=dict(colour="blue", hex="#308bf6", zone="bar along the top edge and down both ends between the shells"),
    material="plastic shells, clear light guide",
    colour="#2c2c2d",
    finish="satin black",
    maker_part="DAC3081 with cap DNK5344, spring DBH1702, holder DNK6435",
    motion=dict(
        kind="tilt",
        axis="x",
        turns_round=dict(y=141.5, z=72.4),
        positions=["LOCK ON (to the rear, stays)", "OFF (upright)", "ON (to the front, springs back)"],
        range_deg=est(36, "the foot of the blade can move about 4.5 to 6 mm in the window on a radius of 14 mm", 12),
    ),
    detail=[
        "Seen from the front a trapezium: 23.0 mm at the foot, 21.6 mm under the round upper corners.",
        "Seen from above two dark strips with chamfered corners and the blue bar between them.",
        "The bar also shows on both narrow ends, 0.4 to 0.8 mm behind the shells.",
        "Drawn upright, as on the maker pictures.",
    ],
    refs=[
        ("C_LEVER", "close up from above"),
        ("FRONT", "outline behind the fader caps"),
        ("HERO", "both levers at an angle"),
        ("SM_PN1", "lever, cap and spring apart"),
    ],
    build=[
        "Extrude the front outline 7.7 mm, lean all sides 3 degrees.",
        "Chamfer the four upright corners and the long upper edges.",
        "Cut a slot 2.12 mm wide from 0.65 mm above the panel.",
        "Set the light guide 0.57 mm lower than the shells.",
    ],
    unknown=["exact tilt angles"],
)

# ---- fader caps
WIDE = [
    [-10.37, 1.25],
    [10.37, 1.25],
    [9.72, 14.75],
    [9.67, 15.35],
    [9.5, 15.75],
    [9.3, 15.95],
    [8.9, 16.1],
    [-8.9, 16.1],
    [-9.3, 15.95],
    [-9.5, 15.75],
    [-9.67, 15.35],
    [-9.72, 14.75],
]
NARROW = [
    [-5.92, 1.25],
    [5.92, 1.25],
    [4.75, 14.6],
    [4.5, 15.4],
    [4.1, 15.9],
    [3.6, 16.1],
    [-3.6, 16.1],
    [-4.1, 15.9],
    [-4.5, 15.4],
    [-4.75, 14.6],
]
lift = lambda pts, dz: [[a, r2(b + dz)] for a, b in pts]
P.part(
    "fader_cap",
    "Fader cap (channel faders and crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(20.74, "TOP_D", "long side"),
            d=drw(11.85, "TOP_D", "short side"),
            h=fro(16.1, "top at z 103.55"),
            color="#b1b1b1",
            finish="metal",
            line=True,
            line_color="#fcfcfc",
        )
    ),
    look=dict(type="channel_fader", style="metal cap"),
    dims=dict(
        gap_under_cap=fro(1.25, "lower edge at z 88.7"),
        foot_corner_r=drw(0.86, "TOP_D", "corners in plan"),
        top_w=fro(18.6, "top of the long side"),
        top_d=top(8.4, "top of the short side", 0.3),
        line_w=top(1.45, "white line over the top and both ends"),
        edge_r=top(1.2, "round upper edges", 0.3),
    ),
    profile=dict(
        kind="solids",
        wide=WIDE,
        narrow=NARROW,
        solids=[
            dict(pts=WIDE, d=11.84, within=dict(pts=NARROW, d=22, turn=90)),
            dict(pts=[[a * 1.004, b] if b < 15 else [a * 1.004, b + 0.05] for a, b in WIDE], d=1.45, colour="#fcfcfc"),
        ],
        c="photo",
        src="FRONT",
        tol=0.12,
        base="top face; x = long side of the cap",
    ),
    material="plastic with a metal coat (est)",
    colour="#b1b1b1",
    finish="satin metal, lighter on the upper edges",
    motion=dict(kind="slide"),
    maker_part="DAC3233 / DAC3089 (gold unit DAC3100), line insert DAC2685 (gold unit DAC3164), base DNK6440",
    detail=[
        "Three pieces: base, metal cap, line insert.",
        "The white insert is 1.45 mm wide and runs over the top and down both ends; under the cap it ends dark and round at z 88.4.",
        "The long sides lean in 1.2 mm, the ends 0.65 mm.",
        "The same cap sits on both channel faders and, turned a quarter, on the crossfader.",
        "Silver unit: dark grey line. Gold unit: gold cap, black line.",
    ],
    refs=[
        ("FRONT", "long side on both channel faders, short side on the crossfader"),
        ("TOP", "three caps straight on"),
        ("C_XF", "crossfader cap close up"),
        ("M30", "the three pieces of a cap"),
    ],
    build=["Intersect the two outlines.", "Round the upper edges.", "Lay the white insert into the middle."],
    unknown=["hollow inside"],
)
P.part(
    "fader_blade",
    "Blade under a fader cap",
    "lever",
    dict(
        w=fro(1.55, "thin side, under the channel fader caps, x 91.15 to 92.7", 0.1),
        d=fro(7.2, "wide side, under the crossfader cap, x 129.9 to 137.1", 0.2),
        h=fro(1.25, "part between the panel and the cap"),
    ),
    look=dict(type="lever"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[1.55, 7.2, 5.25], at=[0, 0, -4.0], bevel=0.1)],
        c="photo",
        src="FRONT",
        tol=0.2,
        base="top face; it goes on down through the slot",
    ),
    material="metal (est)",
    colour="#4a4a4c",
    finish="satin",
    refs=[("FRONT", "under all three caps"), ("SM_XF", "crossfader slider"), ("SM_EXT", "channel faders")],
    build=["Thin upright strip in the slot; its wide side lies along the slot."],
    unknown=["depth under the panel"],
)
P.part(
    "cue_blade",
    "Blade of the headphones CUE fader",
    "lever",
    dict(
        w=fro(3.0, "along the slot, x 238.8 to 241.8", 0.2),
        d=est(1.4, "must pass the 2.79 mm slot; this side is hidden", 0.5),
        h=fro(1.25, "part between the panel and the cap"),
    ),
    look=dict(type="lever"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[3.0, 1.4, 5.25], at=[0, 0, -4.0], bevel=0.1)],
        c="photo",
        src="FRONT",
        tol=0.2,
        base="top face; it goes on down through the slot",
    ),
    material="metal or plastic (est)",
    colour="#4a4a4c",
    finish="satin",
    maker_part="DCV1014",
    refs=[("FRONT", "under the small cap at the right"), ("SM_EXT", "the fader under the panel"), ("SM_PN2L", "its part number")],
    build=["Thin upright strip in the slot."],
    unknown=["depth under the panel"],
)
CUE_L, CUE_S = [[-4.95, 1.25], [4.95, 1.25], [4.55, 11.3], [4.1, 11.75], [-4.1, 11.75], [-4.55, 11.3]], [
    [-3.5, 1.25],
    [3.5, 1.25],
    [2.95, 11.3],
    [2.5, 11.75],
    [-2.5, 11.75],
    [-2.95, 11.3],
]
P.part(
    "cue_cap",
    "Cap of the headphones CUE fader",
    "fader_cap",
    dict(
        cap=dict(
            w=top(9.9, "long side, across the travel: 9.4 in the drawing, 10.4 on the silver picture", 0.5),
            d=top(7.0, "short side, along the travel"),
            h=fro(11.75, "top at z 99.2"),
            color="#1c1c1c",
            finish="satin",
            line=True,
            line_color="#dddddc",
        )
    ),
    look=dict(type="crossfader", style="small black cap"),
    dims=dict(
        gap_under_cap=fro(1.25, "lower edge at z 88.7"),
        top_d=fro(5.7, "short side at the top"),
        line_w=fro(0.95, "white line in a groove, to z 98.7"),
    ),
    profile=dict(
        kind="solids",
        wide=CUE_L,
        narrow=CUE_S,
        solids=[
            dict(pts=CUE_L, d=7.0, within=dict(pts=CUE_S, d=12, turn=90)),
            dict(box=[12, 0.95, 3], at=[0, 0, 11.25], cut=True),
            dict(box=[8.3, 0.95, 0.1], at=[0, 0, 11.2], colour="#dddddc"),
        ],
        c="photo",
        src="FRONT",
        tol=0.15,
        base="top face; x = long side of the cap",
    ),
    material="plastic",
    colour="#1c1c1c",
    finish="satin black",
    motion=dict(kind="slide", axis="x", travel_mm=top(18.0, "between the two end marks")),
    maker_part="DAC3088",
    detail=[
        "White line in a groove 0.5 mm deep; it also runs down the end that faces the player.",
        "On the unit its long side points to the player.",
    ],
    refs=[("TOP", "straight on"), ("FRONT", "outline"), ("HERO", "at an angle"), ("M31", "cap on its own")],
    build=["Intersect the two outlines.", "Cut the groove.", "White line at its floor."],
    unknown=["hollow inside"],
)

# ---- displays and meter
P.part(
    "display_effect",
    "Effect display",
    "display",
    dict(
        w=top(34.94, "outer edge of the printed frame"),
        d=top(12.58, "outer edge of the printed frame"),
        h=est(1.0, "a clear plate in its own opening, thickness not visible", 0.5),
    ),
    look=dict(type="display", style="oled", screen_color="#262626", light="#ffffff"),
    dims=dict(
        corner_r=top(1.0, "corners", 0.3),
        frame_line_w=top(0.35, "grey printed frame"),
        window_w=top(34.35, "inside the frame"),
        window_d=top(11.43, "inside the frame"),
        under_panel=her(0.4, "frame and logo laid flat on the angled picture lie at z 87.07", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rr(0, 0, 34.94, 12.58, 1.0), h=1.0, colour="#1c1c1d")],
        c="photo",
        src="TOP",
        tol=0.1,
        base="top face",
    ),
    material="OLED module under the clear part of the panel",
    colour="#1c1c1d",
    finish="gloss",
    light=dict(colour="white dots", zone="text"),
    maker_part="MXS4057, holder DNK6439, display panel DNK6436 (gold unit DNK6457)",
    detail=[
        "A plate of its own (DNK6436) that lies 0.4 mm under the glossy panel; the grey frame is printed on its edge.",
        "Shows the maker logo in the maker pictures: leave it blank or show the effect name.",
        "Text is made of white dots.",
    ],
    refs=[("TOP", "straight on"), ("HERO", "at an angle"), ("SM_PN2", "module and holder"), ("MIX_D", "frame")],
    build=["Flat dark plate in its opening, 0.4 mm under the panel.", "Grey frame line on its edge.", "White dot text on it."],
    unknown=["size of the lit field"],
)
P.part(
    "display_pads",
    "Pad display window",
    "display",
    dict(
        w=top(38.1, "window"), d=top(15.8, "window"), h=est(1.0, "a clear plate in its own opening, thickness not visible", 0.5)
    ),
    look=dict(type="display", style="oled", screen_color="#101011", light="#ffffff"),
    dims=dict(
        corner_r=top(1.2, "corners", 0.2),
        screen_w=top(33.56, "lighter field = the screen behind the window"),
        screen_d=top(11.19, "screen"),
        screen_off_y=top(-1.39, "the screen sits toward the rear"),
        under_panel=her(0.18, "its words laid flat on the angled picture", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 0.85], [0.15, 1.0]], w=38.1, d=15.8, r=1.2, colour="#0b0b0c"),
            dict(box=[33.56, 11.19, 0.02], at=[0.02, -1.39, 1.0], colour="#1b1b1c"),
        ],
        c="photo",
        src="TOP",
        tol=0.1,
        base="1.2 mm under the top face",
    ),
    material="clear acrylic, black print behind (est)",
    colour="#0b0b0c",
    finish="gloss",
    light=dict(colour="white dots", zone="text"),
    maker_part="window DAH3034, module MXS4057, holder DNK6443",
    detail=[
        "It lies 0.2 mm under the aluminium panel; the bright cut edge of the opening runs round it.",
        'Maker pictures show the model name in large letters at the left and "Ver.1.00" small at the lower right.',
    ],
    refs=[("TOP", "straight on"), ("HERO", "at an angle"), ("SM_EXT", "window on its own"), ("MIX_D", "outline")],
    build=["Rounded window let into its opening.", "Lighter screen field behind it.", "White text."],
    unknown=["size of the lit field"],
)
ROWS = [259.12 + 5.4375 * i for i in range(9)]
RC = ["#f35c6c"] * 2 + ["#f0a05a"] * 3 + ["#b7cf09"] * 4
bars = []
for y, c in zip(ROWS, RC):
    for x in (123.58, 143.565):
        bars.append(dict(box=[1.33, 3.6, 0.02], at=[r2(x - 133.51), r2(y + 1.8 - 280.0), 1.0], colour=c, glow=1.0))
    for x in (132.155, 135.05):
        bars += [
            dict(box=[1.31, 1.66, 0.02], at=[r2(x - 133.51), r2(y + q - 280.0), 1.0], colour=c, glow=1.0) for q in (0.83, 2.8)
        ]
P.part(
    "meter",
    "Level meter",
    "led",
    dict(
        w=top(31.1, "window"), d=top(62.28, "window"), h=est(1.0, "a clear plate in its own opening, thickness not visible", 0.5)
    ),
    look=dict(type="led_meter", bezel_color="#0a0a0b"),
    dims=dict(
        corner_r=top(0.5, "corners", 0.2),
        bar_w=top(1.33, "channel bars"),
        bar_d=top(3.6, "channel bars"),
        master_bar_w=top(1.31, "master bars"),
        master_bar_d=top(1.66, "two bars in each row, 0.31 mm apart"),
        row_pitch=top(5.4375, "nine rows", 0.02),
        bar_count=top(54, "9 + 18 + 18 + 9, counted", 0),
        under_panel=her(0.18, "its words laid flat on the angled picture", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 0.85], [0.15, 1.0]], w=31.1, d=62.28, r=0.5, colour="#0a0a0b")] + bars,
        c="photo",
        src="TOP",
        tol=0.08,
        base="1.2 mm under the top face; zero point = middle of the window at y 280.0",
    ),
    light=dict(
        colour="red, orange, green",
        hex="#f35c6c, #f0a05a, #b7cf09",
        zone="54 bars: two red rows (15, 12), three orange rows (9, 6, 0), four green rows (-6, -12, -18, -24)",
    ),
    material="clear acrylic, black print behind (est)",
    colour="#0a0a0b",
    finish="gloss",
    maker_part="plate DAH3033",
    detail=[
        "It lies 0.2 mm under the aluminium panel; the bright cut edge of the opening runs round it.",
        "CH1 left, CH2 right: one bar per row, 1.33 x 3.6 mm.",
        "MASTER in the middle: two columns, two bars per row.",
        "Lettering is grey, CLIP red; it lies behind the window.",
        "Maker pictures show all bars lit.",
    ],
    refs=[
        ("C_METER", "whole meter close up"),
        ("TOP", "straight on"),
        ("MIX_D", "outline and figures"),
        ("SM_EXT", "plate on its own"),
        ("HERO", "at an angle"),
    ],
    build=["Rounded window let into its opening.", "54 bars at the places given.", "Lettering in grey."],
    unknown=["order of the light sources behind"],
)

# ==== 6. pieces of the front ==============================================================================================
FKB = rows((3.2, 0), (3.2, 0.6), (6.4, 0.6), (6.4, 3.2), (6.2, 8.1), (5.9, 9.5), (5.6, 9.85), (5.2, 9.9))
knob(
    "knob_front",
    "Knob of the front panel",
    top(12.8, "widest part, seen from above", 0.2),
    top(9.9, "front face at y 387.8", 0.2),
    FKB,
    None,
    flutes(ALL11, 1.44, 0.7, 5.95, 10.0, 5.3),
    pointer([(-0.5, 9.7), (-0.5, 10.6), (5.6, 10.6), (6.5, 9.6), (7.05, 8.6), (7.05, 1.2), (6.3, 1.2), (5.5, 9.7)], 1.13),
    [
        ("FRONT", "nine knobs straight on"),
        ("C_MIC", "two knobs close up"),
        ("TOP", "how far they stand out"),
        ("HERO", "nine knobs at an angle"),
        ("SM_CH1", "knob on its own"),
    ],
    material="plastic",
    finish="satin black; front face finely turned, it shines like a dark record; white line",
    maker_part="DAA1348",
    src="FRONT",
    cap=[dict(cyl=[10.4, 0.06], at=[0, 0, 9.86], colour="#3a3a3c", metal=True)],
    dims=dict(
        front_dia=fro(10.4, "flat turned face"),
        flute_count=fro(11, "counted, every 30 degrees but not under the line", 0),
        flute_w_deg=fro(18, "width of one groove", 2),
        pointer_w=fro(1.13, "white line; 1.6 with its grey shoulders"),
        pointer_top_h=top(10.6, "line at y 388.5", 0.2),
        pointer_reach=fro(7.05, "the line stands out past the rim"),
        gap_behind=top(0.6, "dark gap between panel and knob", 0.3),
    ),
    detail=[
        "Eleven round grooves; the white line sits on a raised rib at the twelfth place.",
        "The rib starts 0.5 mm past the middle and stands 0.7 mm out over the rim.",
    ],
    mount="push fit on a small pot shaft",
    build=["Revolve the outline, axis out of the front.", "Cut 11 grooves.", "Turned dark disc on the face.", "White rib."],
    unknown=["bore of the shaft"],
)
P.part(
    "mic_lever",
    "MIC ON/OFF lever",
    "switch",
    dict(
        w=fro(4.9, "round bar"),
        d=fro(11.6, "visible length seen from the front, z 45.9 to 57.5"),
        h=top(8.8, "tip at y 386.7", 0.3),
    ),
    look=dict(type="switch", style="toggle", cap_color="#c9cbce"),
    dims=dict(
        bar_dia=fro(4.9, "round bar"),
        slot_w=fro(6.6, "long slot with round ends"),
        slot_d=fro(18.5, "long slot with round ends"),
        lean_deg=est(27, "from the place of the tip (9.1 mm under the middle of the slot) and its reach", 5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[4.9, 20.2], at=[0, 0.1, -9.2], axis=[0, 9.0, 18.0], bevel=0.3, metal=True, colour="#c9cbce"),
            dict(cyl=[4.2, 0.1], at=[0, 9.12, 8.82], axis=[0, 9.0, 18.0], metal=True, colour="#e8e9ea"),
        ],
        c="photo",
        src="FRONT",
        tol=0.4,
        base="front panel; zero point = middle of the slot, y down",
    ),
    material="metal, or plastic with a metal coat",
    colour="#c9cbce",
    finish="bright metal, the tip is finely turned",
    motion=dict(kind="tilt", axis="x", positions=["ON (up)", "OFF (down)"], range_deg=est(54, "twice the lean", 10)),
    maker_part="cap DAC2773, switch DSK1033",
    detail=[
        "Drawn in the OFF position, as on the maker pictures: the tip covers the upper part of the word OFF.",
        "It leaves the slot at its middle and leans down.",
    ],
    refs=[("FRONT", "straight on"), ("C_MIC", "close up"), ("HERO", "at an angle"), ("SM_CH1", "cap on its own")],
    build=["Round bar from the middle of the slot, leaning down 27 degrees.", "Turned tip."],
    unknown=["depth of the pivot"],
)
P.part(
    "talk_slider",
    "TALK OVER slider",
    "switch",
    dict(
        w=fro(6.0, "slider in its window"), d=fro(9.4, "z 51.1 to 60.5"), h=top(2.75, "nub to y 381.5 less the panel edge", 0.3)
    ),
    look=dict(type="switch", style="slide", cap_color="#2a2a2b"),
    dims=dict(
        window_w=fro(7.7, "window in the panel"),
        window_d=fro(14.0, "window in the panel"),
        window_corner_r=fro(0.8, "corners", 0.2),
        grip_w=fro(4.5, "raised grip, x 53.2 to 57.7"),
        grip_d=fro(4.2, "raised grip, z 53.9 to 58.1"),
        mark_w=fro(3.6, "small sunk mark on the grip", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.6], [0.4, 2.0]], w=6.0, d=9.4, r=1.0, at=[0, 0, -2.6]),
            dict(
                pts=[[-2.9, -0.6], [2.9, -0.6], [2.1, 2.4], [1.6, 2.75], [-1.6, 2.75], [-2.1, 2.4]],
                d=4.5,
                turn=90,
                at=[0, -0.2, 0],
                round=0.3,
            ),
            dict(box=[3.6, 1.1, 0.4], at=[0, -0.1, 2.6], cut=True),
        ],
        c="photo",
        src="FRONT",
        tol=0.4,
        base="front panel; zero point = middle of the slider, y down",
    ),
    material="plastic",
    colour="#2a2a2b",
    finish="satin black",
    motion=dict(
        kind="slide",
        axis="z",
        positions=["TALK OVER (up)", "OFF (down)"],
        travel_mm=est(4.0, "free length of the window less a margin", 1),
    ),
    maker_part="switch DSH1066 or DSH1063",
    detail=["The slider fills the lower two thirds of the window: OFF.", "Its grip has a small sunk line in the middle."],
    refs=[("FRONT", "straight on"), ("C_MIC", "close up"), ("HERO", "at an angle"), ("SM_CH1", "behind the panel")],
    build=["Sunk window.", "Rounded slider 0.6 mm under the face.", "Raised grip with a sunk mark."],
    unknown=["depth of the window"],
)
P.part(
    "reverse_slider",
    "REVERSE slider",
    "switch",
    dict(w=fro(3.2, "ribbed nub"), d=fro(3.2, "ribbed nub"), h=top(1.15, "nub to y 379.9", 0.3)),
    look=dict(type="switch", style="slide", cap_color="#3a3a3b"),
    dims=dict(
        window_w=fro(5.0, "window in the panel"),
        window_d=fro(7.5, "window in the panel"),
        window_corner_r=fro(0.7, "corners", 0.2),
        rib_count=fro(5, "fine ribs left to right", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[3.2, 3.2, 4.0], at=[0, 0, -3.0], bevel=0.1)]
        + [dict(box=[3.2, 0.36, 0.3], at=[0, r2(-1.28 + 0.64 * i), 0.85]) for i in range(5)],
        c="photo",
        src="FRONT",
        tol=0.3,
        base="front panel; zero point = middle of the nub, y down",
    ),
    material="plastic",
    colour="#3a3a3b",
    finish="satin black",
    motion=dict(
        kind="slide",
        axis="z",
        positions=["ON (up)", "OFF (down)"],
        travel_mm=est(2.8, "the nub sits 1.4 mm under the middle of its window", 0.5),
    ),
    maker_part="switch DSH1025",
    detail=["Used three times: crossfader, channel 1, channel 2.", "Drawn in the OFF position."],
    refs=[
        ("FRONT", "three places straight on"),
        ("FRONT_D", "windows and nubs"),
        ("HERO", "at an angle"),
        ("SM_CH1", "behind the panel"),
    ],
    build=["Sunk window.", "Small ribbed block low in the window."],
    unknown=["depth of the window"],
)
P.part(
    "talk_lamp",
    "Microphone lamp",
    "led",
    dict(dia=fro(1.66, "lens"), h=est(0.15, "almost level with the panel", 0.2)),
    look=dict(type="lamp", color="#f0145a"),
    dims=dict(ring_dia=fro(2.1, "dark ring = hole in the panel")),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[1.66, 1.0], at=[0, 0, -0.85], bevel=0.2)],
        c="photo",
        src="FRONT",
        tol=0.1,
        base="front panel",
    ),
    light=dict(colour="colour not shown: the lamp is off on every picture", zone="whole lens"),
    material="clear or milky plastic",
    colour="#5a5b5c",
    finish="matt",
    detail=["At the end of the thin line that comes from ON and TALK OVER."],
    refs=[("FRONT", "straight on"), ("C_MIC", "close up"), ("FRONT_D", "place")],
    build=["Small lens in a 2.1 mm hole."],
    unknown=["colour when lit"],
)
P.part(
    "jack_phones_635",
    "Headphones socket 6.35 mm",
    "socket",
    dict(dia=fro(11.58, "black bush"), h=est(0.6, "nothing stands out past the panel edge on the picture from above", 0.5)),
    look=dict(type="socket", style="jack_6_35 gold", ring_color="#d6b45a"),
    dims=dict(gold_ring_dia=fro(8.98, "gold contact ring"), bore_dia=pub(6.35, "SPEC"), hole_dia=fro(11.9, "hole in the panel")),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.49, 0], [5.79, 0], [5.79, 0.35], [5.5, 0.6], [4.6, 0.6], [4.49, 0.3], [4.49, 0]], colour="#0e0e0f"),
            dict(
                rz=[[3.18, -1.5], [4.49, -1.5], [4.49, 0.1], [4.1, 0.25], [3.5, 0], [3.18, -0.6], [3.18, -1.5]],
                colour="#d6b45a",
                metal=True,
            ),
            dict(cyl=[6.36, 0.2], at=[0, 0, -1.6], colour="#050505"),
        ],
        c="photo",
        src="FRONT",
        tol=0.15,
        base="front panel",
    ),
    material="plastic bush, gold plated ring",
    colour="#0e0e0f",
    finish="satin black, bright gold",
    standard="6.35 mm stereo jack",
    maker_part="DKN1622",
    detail=["Gold ring with a funnel into the hole."],
    refs=[("FRONT", "straight on"), ("FRONT_D", "place"), ("SM_CH1", "nut and jack"), ("HERO", "at an angle")],
    build=["Black ring.", "Gold funnel.", "Dark hole."],
    unknown=["depth"],
)
P.part(
    "jack_phones_35",
    "Headphones socket 3.5 mm",
    "socket",
    dict(dia=fro(7.59, "black bush"), h=est(0.4, "nothing stands out past the panel edge on the picture from above", 0.4)),
    look=dict(type="socket", style="jack_3_5", ring_color="#1b1b1c"),
    dims=dict(hole_dia=fro(3.62, "hole"), bore_dia=pub(3.5, "SPEC")),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[1.81, -1.5], [3.8, -1.5], [3.8, 0.2], [3.55, 0.4], [2.4, 0.4], [1.81, -0.1], [1.81, -1.5]], colour="#1b1b1c"
            ),
            dict(cyl=[3.62, 0.2], at=[0, 0, -1.6], colour="#050505"),
        ],
        c="photo",
        src="FRONT",
        tol=0.15,
        base="front panel",
    ),
    material="plastic",
    colour="#1b1b1c",
    finish="satin black",
    standard="3.5 mm stereo mini jack",
    maker_part="XKN3017",
    refs=[("FRONT", "straight on"), ("FRONT_D", "place"), ("SM_CH1", "behind the panel")],
    detail=["No metal ring."],
    build=["Black ring.", "Dark hole."],
    unknown=["depth"],
)

# ==== 7. pieces of the rear ===============================================================================================
P.part(
    "power_guard",
    "Guard round the power button",
    "bezel",
    dict(
        w=rea(24.2, "x 218.9 to 243.1"),
        d=rea(22.2, "z 39.8 to 62.0"),
        h=top(7.95, "rails to y -4.2, seen from above behind the rear edge", 0.3),
    ),
    look=dict(type="bezel"),
    dims=dict(
        rail_w=rea(1.75, "left and right rail"),
        rail_x=top(9.46, "middle of a rail from the middle: x 220.6 to 222.4 and 239.5 to 241.35"),
        frame_h=top(4.85, "frame to y -1.1, seen from above behind the rear edge", 0.4),
        window_w=rea(16.8, "opening for the button", 0.3),
        window_d=rea(13.0, "opening for the button", 0.3),
        corner_r=rea(1.3, "outer corners", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(0, 0, 24.2, 22.2, 1.3), holes=[rr(0, 0, 16.8, 13.0, 0.4)], h=4.85),
            dict(inset=[[0, 0], [0, 7.55], [0.35, 7.95]], w=1.8, d=22.0, r=0.4, at=[-9.43, 0, 0]),
            dict(inset=[[0, 0], [0, 7.55], [0.35, 7.95]], w=1.8, d=22.0, r=0.4, at=[9.5, 0, 0]),
            dict(box=[16.8, 13.0, 0.1], colour="#050505"),
        ],
        c="photo",
        src="REAR",
        tol=0.3,
        base="rear panel",
    ),
    material="plastic",
    colour="#2b2b2c",
    finish="satin black",
    maker_part="DNK4534",
    detail=["Two upright rails left and right of the button keep it from being pressed by accident."],
    refs=[("REAR", "straight on"), ("REAR_D", "outline"), ("SM_CH2", "guard on its own")],
    build=["Frame with a window.", "Two rails over the full height."],
    unknown=["form of the frame between the rails above and below the button"],
)
P.part(
    "power_button",
    "POWER button",
    "button",
    dict(
        w=rea(15.4, "x 223.4 to 238.8"),
        d=rea(11.4, "z 45.2 to 56.6"),
        h=top(8.15, "face at y -4.4, seen from above behind the rear edge: button out = OFF", 0.3),
    ),
    look=dict(type="button", style="rubber", cap_color="#2f2f30", light="#e6e6e6", corner_r=1.2),
    dims=dict(corner_r=rea(1.2, "corners", 0.3), edge_r=top(0.6, "round edge of the face", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 7.55], [0.08, 7.78], [0.25, 8.0], [0.6, 8.15]], w=15.4, d=11.4, r=1.2)],
        c="photo",
        src="REAR",
        tol=0.3,
        base="rear panel",
    ),
    material="plastic",
    colour="#2f2f30",
    finish="satin black",
    motion=dict(kind="press, locks", axis="y", travel_mm=est(3, "usual travel of a mains button", 1.5)),
    maker_part="DAC2306",
    detail=["Out = OFF, in = ON, as the two small signs beside it say.", "Plain face without print."],
    refs=[("REAR", "straight on"), ("REAR_D", "outline"), ("SM_CH2", "button on its own")],
    build=["Rounded block."],
    unknown=["reach when pressed in"],
)
IEC_OUT = [
    [-15.15, -8.0],
    [-12.0, -11.15],
    [12.0, -11.15],
    [15.15, -8.0],
    [15.15, 8.0],
    [12.0, 11.15],
    [-12.0, 11.15],
    [-15.15, 8.0],
]
IEC_IN = [[-12.5, -8.0], [-11.8, -8.7], [11.8, -8.7], [12.5, -8.0], [12.5, 3.6], [7.9, 8.4], [-7.9, 8.4], [-12.5, 3.6]]
P.part(
    "iec_inlet",
    "AC IN socket",
    "socket",
    dict(
        w=rea(48.0, "flange with both ears, x 207 to 255"),
        d=rea(22.3, "z 15.3 to 37.6"),
        h=top(7.35, "face of the body at y -3.6, seen from above behind the rear edge", 0.3),
    ),
    look=dict(type="socket", style="iec"),
    dims=dict(
        body_w=rea(30.3, "x 215.9 to 246.2"),
        cavity_w=rea(25.0, "x 218.4 to 243.4"),
        cavity_d=rea(17.4, "z 17.8 to 35.2"),
        pin_w=rea(2.1, "three upright blades"),
        pin_d=rea(4.0, "three upright blades"),
        outer_pins_apart=rea(14.0, "middle to middle"),
        ear_hole_apart=rea(40.0, "screws at x 211.1 and 251.1"),
        flange_h=top(4.35, "to y -0.6, seen from above behind the rear edge", 0.3),
        boss_h=top(5.05, "round bosses under the screws, to y -1.3", 0.3),
        body_edge_r=top(0.9, "round edge of the body", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-24.0, -1.2],
                    [-22.3, -3.8],
                    [-15.4, -8.2],
                    [15.4, -8.2],
                    [22.3, -3.8],
                    [24.0, -1.2],
                    [24.0, 1.2],
                    [22.3, 3.8],
                    [13.0, 10.2],
                    [-13.0, 10.2],
                    [-22.3, 3.8],
                    [-24.0, 1.2],
                ],
                h=4.35,
            ),
            dict(cyl=[7.0, 5.05], at=[-20.0, 0, 0], bevel=0.3),
            dict(cyl=[7.0, 5.05], at=[20.0, 0, 0], bevel=0.3),
            dict(xy=IEC_OUT, h=7.35, round=0.7),
            dict(xy=IEC_IN, h=20, at=[0, 0, -8.0], cut=True),
            dict(xy=IEC_IN, h=0.3, at=[0, 0, -8.0], colour="#0b0b0c"),
        ]
        + [
            dict(box=[2.1, 4.0, 13.6], at=[x, y, -8.0], bevel=0.6, colour="#d9dadb", metal=True)
            for x, y in ((-7.0, -2.05), (7.0, -2.05), (0, 1.95))
        ],
        c="photo",
        src="REAR",
        tol=0.3,
        base="rear panel; zero point = middle at x 231.05, z 26.45; y down",
    ),
    material="plastic",
    colour="#262627",
    finish="satin black, bright blades",
    standard="IEC 60320 C14",
    maker_part="DKP3973",
    detail=[
        "Lying socket: earth blade below, two blades above, lower corners of the cavity cut off.",
        "Two ears with a screw each.",
    ],
    refs=[("REAR", "straight on"), ("REAR_D", "outline"), ("SM_CH2", "socket on its own")],
    build=["Flat flange with pointed ears.", "Raised body with the cavity.", "Three blades."],
    unknown=["depth of the cavity: drawn 15 mm deep with blades ending 1.8 mm under the face (est)"],
)
P.part(
    "cord_hook",
    "Plate of the cord holder in its window",
    "other",
    dict(
        w=rea(7.7, "x 247.1 to 254.8"), d=rea(6.4, "z 38.6 to 45.0"), h=est(0.2, "behind the panel, seen through a window", 0.5)
    ),
    look=dict(type="plate"),
    dims=dict(notch_w=rea(3.8, "cut in the lower edge", 0.3), notch_d=rea(1.2, "cut in the lower edge", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-3.85, 3.2],
                    [-3.85, -2.6],
                    [-3.25, -3.2],
                    [3.25, -3.2],
                    [3.85, -2.6],
                    [3.85, 3.2],
                    [1.35, 3.2],
                    [1.35, 2.0],
                    [-2.45, 2.0],
                    [-2.45, 3.2],
                ],
                h=0.2,
            )
        ],
        c="photo",
        src="REAR",
        tol=0.2,
        base="rear panel",
    ),
    material="unpainted steel or grey plastic",
    colour="#c9cacb",
    finish="light grey, matt",
    refs=[("REAR", "two places beside the mains socket"), ("REAR_D", "outline"), ("SM_CH2", "rear panel with its windows")],
    detail=["Looks like a hook plate for a cord clip, seen through a window with round upper corners."],
    build=["Light field with a small notch below."],
    unknown=["what it is for: no text names it"],
)
P.part(
    "lower_tab",
    "Grey tab in the notch of the rear panel",
    "other",
    dict(w=rea(6.9, "x 135.9 to 142.8"), d=rea(3.1, "z 14.3 to 17.4"), h=est(0.2, "level with the panel", 0.5)),
    look=dict(type="plate"),
    dims=dict(notch_w=rea(3.9, "cut in its upper edge", 0.3), notch_d=rea(1.6, "cut in its upper edge", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-3.45, 1.55],
                    [-3.45, -1.55],
                    [-1.95, -1.55],
                    [-1.95, 0.05],
                    [1.95, 0.05],
                    [1.95, -1.55],
                    [3.45, -1.55],
                    [3.45, 1.55],
                ],
                h=0.2,
            )
        ],
        c="photo",
        src="REAR",
        tol=0.2,
        base="rear panel",
    ),
    material="unpainted steel",
    colour="#c9cacb",
    finish="light grey, matt",
    refs=[("REAR", "lower edge under MASTER 1"), ("REAR_D", "outline"), ("SM_CH2", "steel tray behind the panel")],
    detail=["Belongs to the steel tray behind the panel."],
    build=["Small U-shaped field."],
    unknown=["depth"],
)
KNURL = [
    dict(
        path=[
            [
                r2(6.3 * math.sin(math.radians(a + s * 9 * q))),
                r2(-6.3 * math.cos(math.radians(a + s * 9 * q))),
                r2(z0 + 0.7 + 6.8 * q),
            ]
            for q in (0, 0.25, 0.5, 0.75, 1)
        ],
        dia=0.16,
        colour="#8f9193",
        metal=True,
    )
    for z0 in (0, 8.4)
    for s in (1, -1)
    for a in range(0, 360, 12)
]
P.part(
    "ground_post",
    "SIGNAL GND post",
    "socket",
    dict(dia=rea(12.61, "knurled head"), h=top(16.8, "outer face at y -13.05, seen from above behind the rear edge", 0.2)),
    look=dict(type="terminal", style="ground", cap_color="#c4c6c8"),
    dims=dict(
        gap_from_panel=top(8.3, "groove between the fixed half and the turning half, at y -4.55", 0.3),
        half_dia=top(12.6, "both halves are equally thick", 0.2),
        edge_chamfer=top(0.6, "at both ends of both halves", 0.2),
        knurl_count=est(60, "fine crossed lines, counted on a quarter of the rim", 8),
        face_dia=rea(11.0, "turned face inside the edge", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=rows((5.7, 0), (6.3, 0.6), (6.3, 7.6), (5.7, 8.2)), metal=True, colour="#c4c6c8"),
            dict(cyl=[7.0, 8.6], metal=True, colour="#6e7072"),
            dict(rz=rows((5.7, 8.4), (6.3, 9.0), (6.3, 16.2), (5.7, 16.8)), metal=True, colour="#c4c6c8"),
            dict(cyl=[11.0, 0.04], at=[0, 0, 16.8], metal=True, colour="#d5d7d9"),
        ]
        + KNURL,
        c="photo",
        src="TOP",
        tol=0.2,
        base="rear panel",
    ),
    material="nickel plated metal",
    colour="#c4c6c8",
    finish="bright, diamond knurl on both halves, finely turned face",
    maker_part="DKE1019",
    motion=dict(kind="screw"),
    detail=[
        "Two equal halves, 8.2 and 8.4 mm long, both with a crossed knurl and small chamfers; the outer one turns and clamps the earth lead.",
        "Only the crossed lines are drawn here (every 12 degrees both ways); the real knurl is about twice as fine.",
    ],
    refs=[
        ("REAR", "two posts straight on"),
        ("TOP", "how far they stand out and the knurl"),
        ("HERO", "at an angle"),
        ("SM_CH2", "post on its own"),
    ],
    build=["Two turned cylinders with 0.6 mm chamfers and a 0.2 mm gap.", "Diamond knurl on both.", "Turned face."],
    unknown=["true number of teeth", "width of the clamping gap when opened"],
)
RCA = lambda c: [
    dict(rz=[[4.15, 0], [5.75, 0], [5.75, 0.5], [5.4, 0.8], [4.15, 0.8], [4.15, 0]], colour="#b79f4e", metal=True),
    dict(
        rz=[[3.25, 0], [4.15, 0], [4.15, 7.77], [4.09, 8.08], [3.9, 8.35], [3.6, 8.53], [3.45, 8.57], [3.25, 8.4], [3.25, 0]],
        colour="#d9bf62",
        metal=True,
    ),
    dict(rz=[[1.65, 0.8], [3.25, 0.8], [3.25, 7.9], [2.7, 8.1], [1.65, 8.1], [1.65, 0.8]], colour=c),
    dict(cyl=[3.3, 0.2], at=[0, 0, 1.0], colour="#050505"),
]
for c, code in (("white", "#e6e4de"), ("red", "#d1131b")):
    P.part(
        f"rca_{c}",
        f"RCA socket, {c}",
        "socket",
        dict(
            dia=rea(11.5, "gold foot ring; 11.8 with its dark edge"),
            h=top(8.57, "to y -4.82, seen from above behind the rear edge", 0.15),
        ),
        look=dict(type="socket", style=f"rca_{c}", ring_color="#d9bf62"),
        dims=dict(
            barrel_dia=rea(8.29, "gold barrel"),
            barrel_edge_r=top(0.8, "round outer edge", 0.2),
            insert_dia=rea(6.5, "coloured plastic"),
            hole_dia=rea(3.3, "hole for the plug pin"),
        ),
        profile=dict(kind="solids", solids=RCA(code), c="photo", src="REAR", tol=0.2, base="rear panel"),
        material="gold plated metal with a plastic insert",
        colour="#d9bf62",
        finish="bright gold",
        standard="RCA (phono) socket",
        maker_part="DKB1112, DKB1120, DKB1122",
        detail=[
            "White = left, red = right.",
            "The sockets of a pair stand 14.0 mm apart above each other, or side by side at MASTER 2.",
        ],
        refs=[("REAR", "ten sockets straight on"), ("REAR_D", "places"), ("TOP", "how far they stand out")],
        build=["Foot ring.", "Barrel.", "Coloured insert with its hole."],
        unknown=["depth of the hole"],
    )
P.part(
    "xlr_out",
    "XLR socket, male",
    "socket",
    dict(
        dia=rea(21.87, "black ring"),
        h=est(1.6, "flat front ring; it does not reach past the rear edge of the frame seen from above, so less than 3.75", 1),
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        cavity_dia=rea(17.1, "inner edge"),
        pin_dia=rea(2.0, "three gold pins"),
        pin_x=rea(4.2, "upper pins left and right of the middle"),
        pin_up=rea(0.2, "upper pins above the middle"),
        pin_down=rea(3.7, "third pin under the middle"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.55, 0], [10.93, 0], [10.93, 1.2], [10.6, 1.6], [8.8, 1.6], [8.55, 1.2], [8.55, 0]], colour="#2a2a2b"),
            dict(cyl=[17.1, 0.1], colour="#141415"),
            dict(box=[2.2, 1.5, 1.3], at=[6.2, -6.0, 0], turn=45, colour="#2a2a2b"),
            dict(pts=[[-2.8, 0], [2.8, 0], [2.4, 0.6], [-2.4, 0.6]], d=0.6, at=[0, -8.3, 0.5], colour="#d9dadb"),
        ]
        + [
            dict(cyl=[2.0, 1.0], at=[x, y, 0.1], bevel=0.45, colour="#d6b45a", metal=True)
            for x, y in ((-4.2, -0.2), (4.2, -0.2), (0, 3.7))
        ],
        c="photo",
        src="REAR",
        tol=0.2,
        base="rear panel; y down",
    ),
    material="plastic shell, gold plated pins",
    colour="#2a2a2b",
    finish="satin black",
    standard="XLR 3-pin male",
    maker_part="DKB1093",
    detail=[
        "Key bump at the upper right, light latch slot at the top.",
        "Two screws of the small kind and a light grey clamp at the lower right.",
    ],
    refs=[("REAR", "two sockets straight on"), ("REAR_D", "places"), ("SM_CH2", "openings in the rear panel")],
    build=["Ring.", "Dark floor.", "Three pins.", "Key bump."],
    unknown=["depth of the cavity"],
)
P.part(
    "xlr_clamp",
    "Light clamp at the XLR socket",
    "other",
    dict(
        w=rea(7.5, "x 142.3 to 149.8", 0.4), d=rea(7.7, "z 19.5 to 27.2", 0.4), h=est(0.6, "thin plate under the screw head", 0.3)
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-3.4, -3.8],
                    [0.1, -2.0],
                    [0.2, -3.85],
                    [2.2, -2.0],
                    [3.1, -0.6],
                    [3.1, 1.3],
                    [2.3, 2.8],
                    [0.9, 3.6],
                    [-0.8, 3.6],
                    [-2.2, 2.9],
                    [-4.4, 0.2],
                    [-3.4, -0.9],
                ],
                h=0.6,
            )
        ],
        c="photo",
        src="REAR",
        tol=0.6,
        base="rear panel; y down",
    ),
    material="steel or light plastic",
    colour="#dcdddd",
    finish="matt light grey",
    refs=[("REAR", "lower right of both XLR sockets"), ("REAR_D", "outline"), ("SM_CH2", "openings in the rear panel")],
    detail=["A rounded tab under the lower screw of each XLR socket; it reaches to the socket ring."],
    build=["Thin rounded tab under the screw."],
    unknown=["its shape under the ring"],
)
P.part(
    "combo_in",
    "MIC combination socket",
    "socket",
    dict(dia=rea(24.6, "outer ring"), h=top(7.1, "to y -3.35, seen from above behind the rear edge", 0.2)),
    look=dict(type="socket", style="combo"),
    dims=dict(
        ring2_dia=top(23.2, "barrel up to 5.9 above the panel"),
        front_dia=top(21.0, "front edge after the chamfer"),
        chamfer_from=top(5.9, "height where the chamfer begins", 0.2),
        cavity_dia=rea(19.49, "black ring gap"),
        core_dia=rea(15.78, "grey core"),
        centre_hole_dia=rea(6.7, "hole for a 6.35 mm plug"),
        pin_hole_dia=rea(2.7, "three holes"),
        pin_x=rea(4.1, "left and right hole"),
        pin_down=rea(4.0, "lower hole"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [9.75, 0],
                    [12.3, 0],
                    [12.3, 0.6],
                    [11.6, 0.9],
                    [11.6, 5.9],
                    [10.5, 7.1],
                    [10.0, 7.1],
                    [9.75, 6.8],
                    [9.75, 0],
                ],
                colour="#2a2a2b",
            ),
            dict(cyl=[19.5, 0.1], colour="#040404"),
            dict(cyl=[15.78, 6.3], bevel=0.2, colour="#3c3c3d"),
            dict(cyl=[6.7, 0.05], at=[0, 0, 6.3], colour="#040404"),
        ]
        + [dict(cyl=[2.7, 0.05], at=[x, y, 6.3], colour="#040404") for x, y in ((-4.1, 0), (4.1, 0), (0, 4.0))],
        c="photo",
        src="REAR",
        tol=0.25,
        base="rear panel; y down",
    ),
    material="plastic",
    colour="#2a2a2b",
    finish="satin black",
    standard="XLR 3-pin female and 6.35 mm jack in one",
    maker_part="DKB1108",
    detail=[
        "Two rings, a black gap and a grey core with one large and three small holes.",
        "A dark triangle beside it at the upper right is a mark in the panel.",
    ],
    refs=[("REAR", "straight on"), ("REAR_D", "place"), ("SM_CH2", "opening in the rear panel")],
    build=["Stepped ring.", "Black gap.", "Core with four holes."],
    unknown=["how far the core lies under the front edge: 0.8 mm is an estimate"],
)
HEX = [[8.125 * math.cos(math.radians(60 * i)), 8.125 * math.sin(math.radians(60 * i))] for i in range(6)]
P.part(
    "jack_booth",
    "BOOTH socket 6.35 mm TRS",
    "socket",
    dict(dia=rea(16.98, "black washer"), h=top(9.2, "bush to y -5.45, seen from above behind the rear edge", 0.2)),
    look=dict(type="socket", style="jack_6_35 hex", ring_color="#d6b45a"),
    dims=dict(
        hex_across_corners=rea(16.25, "nut, corners left and right"),
        hex_across_flats=rea(14.1, "nut"),
        nut_top=top(4.65, "to y -0.9", 0.4),
        bush_dia=top(10.45, "part of the bush that stands out of the nut", 0.2),
        bush_ring_dia=rea(11.8, "black ring inside the nut"),
        gold_ring_dia=rea(9.0, "gold ring"),
        bore_dia=pub(6.35, "SPEC"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[16.98, 1.0], colour="#2f2f30"),
            dict(xy=[[r2(a), r2(b)] for a, b in HEX], h=3.65, at=[0, 0, 1.0], colour="#cfd1d3", metal=True),
            dict(cyl=[11.8, 0.02], at=[0, 0, 4.65], colour="#242425"),
            dict(rz=[[4.5, 0], [5.22, 0], [5.22, 8.9], [4.95, 9.2], [4.6, 9.2], [4.5, 9.0], [4.5, 0]], colour="#242425"),
            dict(
                rz=[[3.18, 7.3], [4.5, 7.3], [4.5, 8.9], [4.1, 9.0], [3.5, 8.7], [3.18, 8.1], [3.18, 7.3]],
                colour="#d6b45a",
                metal=True,
            ),
            dict(cyl=[6.36, 0.2], at=[0, 0, 7.1], colour="#050505"),
        ],
        c="photo",
        src="REAR",
        tol=0.2,
        base="rear panel",
    ),
    material="plastic bush, plated nut, gold plated ring",
    colour="#cfd1d3",
    finish="bright nut, black bush, bright gold",
    standard="6.35 mm stereo jack",
    maker_part="DKN1622, nut M12 DBN1018 or NKX2FNI, washer DEC2920",
    detail=["Nut with two corners left and right, flats above and below.", "The black bush stands 4.5 mm out of the nut."],
    refs=[
        ("REAR", "two sockets straight on"),
        ("REAR_D", "places"),
        ("TOP", "how far they stand out"),
        ("SM_CH2", "nut and washer"),
    ],
    build=["Washer.", "Six-sided nut.", "Black bush with a gold funnel."],
    unknown=["thickness of the washer"],
)
P.part(
    "usb_b",
    "USB socket type B",
    "socket",
    dict(w=rea(8.8, "x 51.8 to 60.6"), d=rea(8.2, "z 21.7 to 29.9"), h=est(0.2, "level with the panel", 0.3)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        core_w=rea(5.4, "black tongue", 0.3), core_d=rea(3.1, "black tongue", 0.3), corner_cut=rea(2.3, "upper corners cut off")
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-4.4, 4.1], [-4.4, -1.9], [-2.2, -4.1], [2.2, -4.1], [4.4, -1.9], [4.4, 4.1]],
                holes=[[[-4.15, 3.85], [-4.15, -1.8], [-2.1, -3.85], [2.1, -3.85], [4.15, -1.8], [4.15, 3.85]]],
                h=0.2,
                colour="#a9abad",
                metal=True,
            ),
            dict(
                xy=[[-4.15, 3.85], [-4.15, -1.8], [-2.1, -3.85], [2.1, -3.85], [4.15, -1.8], [4.15, 3.85]],
                h=0.03,
                colour="#0a0a0b",
            ),
            dict(box=[5.4, 3.1, 0.15], at=[0, 0.05, 0], colour="#3a3a3b"),
        ]
        + [dict(box=[1.1, 0.75, 0.05], at=[x, y, 0.13], colour="#050505") for x in (-1.25, 1.25) for y in (-0.6, 0.7)],
        c="photo",
        src="REAR",
        tol=0.15,
        base="rear panel; y down",
    ),
    material="steel shell, plastic tongue",
    colour="#0a0a0b",
    finish="thin bright edge, black inside",
    standard="USB type B",
    maker_part="DKN1237",
    refs=[("C_USB", "both sockets close up"), ("REAR", "straight on"), ("REAR_D", "places")],
    detail=["Upright house shape, cut corners at the top.", "Tongue with four dark contacts."],
    build=["Thin bright edge.", "Dark cavity.", "Tongue with contacts."],
    unknown=["depth of the cavity"],
)
P.part(
    "slide_att",
    "MASTER ATT. slide switch",
    "switch",
    dict(
        w=rea(6.8, "x 138.3 to 145.1"),
        d=rea(4.1, "z 55.1 to 59.2"),
        h=est(0.3, "nub under the panel face, reach not visible", 0.5),
    ),
    look=dict(type="switch", style="slide", cap_color="#3a3a3b"),
    dims=dict(
        nub_w=rea(2.9, "ribbed nub, x 139.2 to 142.1"), nub_d=rea(3.3, "ribbed nub", 0.3), corner_r=rea(0.5, "corners", 0.2)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(0, 0, 6.8, 4.1, 0.5), h=0.05, colour="#040404"),
            dict(box=[2.9, 3.3, 0.2], at=[1.05, 0, 0.05], colour="#3a3a3b"),
        ]
        + [dict(box=[0.35, 3.3, 0.1], at=[r2(1.05 - 1.0 + 0.67 * i), 0, 0.2], colour="#565657") for i in range(4)],
        c="photo",
        src="REAR",
        tol=0.2,
        base="rear panel; y down",
    ),
    material="plastic",
    colour="#0a0a0b",
    finish="satin black",
    motion=dict(
        kind="slide", axis="x", positions=["-12 dB", "-6 dB", "0 dB"], travel_mm=est(3.0, "three steps in the window", 0.8)
    ),
    maker_part="DSH1063",
    detail=["Three positions; the maker picture shows the nub nearly in the middle."],
    refs=[("REAR", "straight on"), ("REAR_D", "place"), ("SM_CH2", "opening in the rear panel")],
    build=["Dark window.", "Ribbed nub."],
    unknown=["reach of the nub"],
)
P.part(
    "slide_mic",
    "MIC LEVEL slide switch",
    "switch",
    dict(
        w=rea(6.7, "x 68.3 to 75.0"), d=rea(4.1, "z 45.0 to 49.1"), h=est(0.3, "nub under the panel face, reach not visible", 0.5)
    ),
    look=dict(type="switch", style="slide", cap_color="#3a3a3b"),
    dims=dict(nub_w=rea(2.9, "ribbed nub", 0.3), nub_d=rea(3.3, "ribbed nub", 0.3), corner_r=rea(0.5, "corners", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(0, 0, 6.7, 4.1, 0.5), h=0.05, colour="#040404"),
            dict(box=[2.9, 3.3, 0.2], at=[1.1, 0, 0.05], colour="#3a3a3b"),
        ]
        + [dict(box=[0.35, 3.3, 0.1], at=[r2(1.1 - 1.0 + 0.67 * i), 0, 0.2], colour="#565657") for i in range(4)],
        c="photo",
        src="REAR",
        tol=0.2,
        base="rear panel; y down",
    ),
    material="plastic",
    colour="#0a0a0b",
    finish="satin black",
    motion=dict(kind="slide", axis="x", positions=["LINE", "MIC"], travel_mm=est(3.0, "free room in the window", 0.8)),
    maker_part="DSH1025",
    detail=["Two positions; the maker picture shows MIC."],
    refs=[("REAR", "straight on"), ("REAR_D", "place"), ("SM_CH2", "opening in the rear panel")],
    build=["Dark window.", "Ribbed nub."],
    unknown=["reach of the nub"],
)
P.part(
    "lock_slot",
    "Security slot",
    "other",
    dict(w=rea(3.3, "x 70.1 to 73.4"), d=rea(7.1, "z 63.4 to 70.5"), h=est(0.02, "a hole: drawn as a dark field", 0.1)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=rea(0.8, "corners", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rr(0, 0, 3.3, 7.1, 0.8), h=0.02, colour="#030303")],
        c="photo",
        src="REAR",
        tol=0.15,
        base="rear panel",
    ),
    material="hole in the steel panel",
    colour="#030303",
    standard="Kensington lock",
    refs=[("REAR", "straight on"), ("REAR_D", "place"), ("SM_CH2", "opening in the rear panel")],
    detail=["Upright slot; the sign beside it is a padlock."],
    build=["Cut the slot through the rear panel."],
)
P.part(
    "case_nub",
    "Small nub under the case",
    "other",
    dict(dia=est(1.6, "round nub beside each front foot, only its outline is seen", 0.5), h=fro(0.9, "z 9.1 to 10.0", 0.2)),
    look=dict(type="nub"),
    material="same moulding as the case (est)",
    colour="#121213",
    finish="satin black",
    refs=[("FRONT", "beside both feet, x 16.5 and 250.5"), ("REAR", "beside both feet from behind")],
    detail=["Seen beside the outer edge of each foot, from the front and from behind."],
    build=["Small round nub under the case."],
    unknown=["number and place in depth"],
)

FY1, FY2 = [
    drw(
        v,
        "SM_CH2",
        "exploded view of the tray in parallel projection, scale proved by the width (199.8 against 199.8 mm between the feet) and the depth (363.5 against 362)",
        1.5,
    )
    for v in (70.8, 343.7)
]  # feet, distance from the rear edge

# ==== 8. places ===========================================================================================================
SHIFT_R, CH = 219.72, 66.92  # left deck to right deck, channel 1 to channel 2
P.place(
    "lower_case",
    "lower_case",
    W / 2,
    her(YC, "middle between its rear edge and the joint with the front panel", 0.4),
    0.0,
    note="heights of its outline count from the desk",
)
P.place("front_panel", "front_panel", 133.5, SEAM, 47.755, face="front")
P.place("rear_panel", "rear_panel", 133.55, BACK + 1.0, 45.9, face="rear", note="the plate is 1 mm thick: y is its inner side")
P.place("guard", "guard_l", fro(18.76, "middle of its foot"), FACE, 48.76, face="front")
P.place("guard", "guard_r", fro(248.15, "middle of its foot"), FACE, 48.76, face="front", rot=180)
P.place("panel_frame", "panel_frame", 133.5, 76.7, Hf - 9.95)
P.place("upper_panel", "upper_panel", *UP_C, Hf - 1.9)
P.place("lower_panel", "lower_panel", *LOW_C, CASE_TOP)
for i, (x, y) in enumerate(((33.6, FY1), (233.4, FY1), (33.6, FY2), (233.4, FY2))):
    P.place("foot", f"foot_{i + 1}", fro(x, "middle of the foot"), y, 1.0)
    P.place("foot_cushion", f"foot_cushion_{i + 1}", fro(x, "middle of the foot"), y, 0.0, parent=f"foot_{i + 1}")
for i, x in enumerate((16.5, 250.5)):
    P.place("case_nub", f"case_nub_{i + 1}", fro(x, "outline beside the foot", 0.3), FY2, 9.1)
for i, (x, y) in enumerate((x, y) for y in (161.3, 287.73, 367.65) for x in (7.68, 259.35)):
    P.place(
        "panel_screw",
        f"panel_screw_{i + 1}",
        top(x, "middle of the head"),
        top(y, "middle of the head"),
        Hf - 1.2,
        face="top",
        parent="lower_panel",
    )
    hole(circ(x, y, 7.36), True)
for i, (y, z) in enumerate(SIDE):
    for sx, x, f, n in (
        ("r", 266.0 - SUNK - 1.6, "right", None),
        (
            "l",
            1.0 + SUNK + 1.6,
            "left",
            "the left wall is on no picture: the exploded view shows the same two holes and the same lettering there",
        ),
    ):
        P.place(
            "side_screw",
            f"side_screw_{sx}{i + 1}",
            x,
            her(y, "middle of the hole", 0.3),
            her(z, "middle of the hole", 0.3),
            face=f,
            parent="lower_case",
            note=n,
        )

# ---- decks
FXL = (("ECHO",), ("BACK", "SPIN"), ("FLANGER",), ("REVERB",), ("VINYL", "BRAKE"), ("PHASER",))
PADC = ["#f95358", "#ed884d", "#64a1f4", "#f4c755", "#00ea6f", "#e48cf2", "#3fc6f6", "#b98af2"]


def spot(x, y, how="middle of the opening"):
    return (drw(r2(x), "TOP_D", how, 0.1), drw(r2(y), "TOP_D", how, 0.1))


for side, dx, n in (("deck_left", 0, 1), ("deck_right", SHIFT_R, 2)):
    s = "l" if n == 1 else "r"
    G = "deck A, left" if n == 1 else "deck B, right"
    put = lambda part, id, x, y, name, **k: P.put(part, f"{side}.{id}", spot(x + dx, y), side, f"{name}, {G}", **k)
    put("knob_browse", "browse", 23.65, 25.56, "BROWSE knob", label="BROWSE", manual_ref="p6 no. 1")
    P.put(
        "knob_select",
        f"{side}.input_select",
        spot(67.11 if n == 1 else 199.94, 30.05),
        side,
        f"Input selector, channel {n}",
        type="rotary_switch",
        positions=6,
        manual_ref="p7 no. 2",
        steps=(
            ["computer A deck 1", "computer A deck 3", "CD/LINE", "PHONO", "computer B deck 1", "computer B deck 3"]
            if n == 1
            else ["computer A deck 2", "computer A deck 4", "CD/LINE", "PHONO", "computer B deck 2", "computer B deck 4"]
        ),
        drawn_at="first step",
    )
    put("key_back_load", "back", 13.70, 46.48, "BACK key", cap_text="BACK", sublabel="VIEW")
    put("key_back_load", "load", 33.68, 46.48, "LOAD key", cap_text="LOAD", sublabel="PREPARE")
    put(
        "key_4beat",
        "auto_loop",
        23.66,
        67.24,
        "4 BEAT LOOP key",
        cap_text="4 BEAT LOOP",
        group_label="LOOP",
        sublabel="LOOP ACTIVE",
    )
    put("key_loop", "loop_half", 13.70, 84.0, "Halve the loop", cap_text="1/2X", sublabel="IN")
    put("key_loop", "loop_double", 33.67, 84.0, "Double the loop", cap_text="2X", sublabel="OUT")
    P.place(
        "key_bridge",
        f"{side}.loop_bridge",
        top(23.43 + dx, "between the two keys"),
        83.95,
        est(Hf - 1.0, "its top is taken 0.4 mm under the panel", 0.5),
    )
    P.place(
        "key_bridge",
        f"{side}.param_bridge",
        top(31.6 + dx, "between the two keys"),
        166.9,
        est(Hf - 1.0, "its top is taken 0.4 mm under the panel", 0.5),
    )
    for i in range(6):
        put(
            "key_fx",
            f"fx_select_{i + 1}",
            (13.19, 29.18, 45.17)[i % 3] + (0 if n == 1 else -10.99),
            (114.48, 137.44)[i // 3],
            f"{'Beat effect' if n == 1 else 'Serato effect'} select key {' '.join(FXL[i]) if n == 1 else f'FX{i // 3 + 1}-{i % 3 + 1}'}",
            cap_text=" ".join(FXL[i]) if n == 1 else f"FX{i // 3 + 1} {i % 3 + 1}",
            **(dict(group_label="BEAT FX SELECT" if n == 1 else "SERATO DJ FX SELECT") if i == 1 else {}),
        )
    put(
        "key_param",
        "param_left",
        21.72 + (0 if n == 1 else -16.08),
        166.88,
        "PARAMETER down",
        cap_icon="arrow_left",
        group_label="PARAMETER 1",
        sublabel="PARAMETER 2",
    )
    put("key_param", "param_right", 41.74 + (0 if n == 1 else -16.08), 166.88, "PARAMETER up", cap_icon="arrow_right")
    for i in range(8):
        P.put(
            "pad",
            f"{side}.pad{i + 1}",
            T[
                (
                    ("F796", "F810", "F807", "F806", "F811", "F809", "F808", "F805")
                    if n == 1
                    else ("F804", "F801", "F800", "F797", "F803", "F802", "F799", "F798")
                )[i]
            ],
            side,
            f"Performance pad {i + 1}, {G}",
            photo_color=PADC[i],
        )
    P.put(
        "knob_trim",
        f"mixer.trim_{n}",
        T["F2550" if n == 1 else "F2545"],
        "mixer",
        f"TRIM, channel {n}",
        label="TRIM",
        manual_ref="p7 no. 4",
    )
    for b, f in zip(("hi", "mid", "low"), ("F2330", "F2342", "F2357") if n == 1 else ("F2291", "F2304", "F2318")):
        P.put(
            "knob_eq", f"mixer.eq_{b}_{n}", T[f], "mixer", f"EQ {b.upper()}, channel {n}", label=b.upper(), manual_ref="p7 no. 5"
        )
    P.put(
        "knob_filter",
        f"mixer.filter_{n}",
        spot(67.1 if n == 1 else 199.94, 86.99),
        "mixer",
        f"FILTER, channel {n}",
        label="FILTER",
        manual_ref="p7 no. 6",
    )
    lx = 85.58 if n == 1 else 181.47
    P.place(
        "lever_frame",
        f"lever_frame_{n}",
        drw(lx, "TOP_D", "outer edge of the frame"),
        drw(140.23, "TOP_D", "outer edge of the frame"),
        her(85.13, "lower edge of the inner lip", 0.2),
        parent="upper_panel",
    )
    P.place(
        "lever_drum",
        f"lever_drum_{n}",
        her(r2(lx - 0.03), "middle between its round ends", 0.2),
        her(141.5, "middle line of the drum", 0.4),
        75.0,
        parent=f"lever_frame_{n}",
    )
    P.put(
        "fx_lever",
        f"mixer.fx_lever_{n}",
        (top(lx, "middle of the blade"), top(141.58, "middle of the blade")),
        "mixer",
        f"Effect lever, channel {n}",
        group_label=f"CH{n}",
        housing=dict(rect=[r2(lx - 14.93), 127.9, r2(lx + 14.93), 152.56], r=4.0, bezel_color="#c9cacc"),
        manual_ref="p7",
    )
    P.put(
        "fader_cap",
        f"mixer.channel_fader_{n}",
        (
            drw(92.08 if n == 1 else 174.97, "TOP_D", "middle of the cap", 0.1),
            top(263.8, "cap at its rear end, as on the maker pictures; travel to 307.75"),
        ),
        "mixer",
        f"Channel fader {n}",
        orientation="vertical",
        travel_mm=top(43.97, "first to last scale line"),
        slot=dict(x=91.99 if n == 1 else 174.88, y0=258.45, y1=313.24, w=3.24),
        scale_lines="eleven lines from y 263.86 to 307.83 on both sides of the slot, listed with the printing",
    )
    P.place(
        "fader_blade",
        f"fader_blade_{n}",
        fro(92.0 if n == 1 else 174.9, "under the cap"),
        263.8,
        Hf,
        parent=f"mixer.channel_fader_{n}",
    )
    hole(rr(91.99 if n == 1 else 174.88, 285.85, 3.24, 54.79, 0.4), True)
# ---- middle of the top
mid = lambda part, id, x, y, name, **k: P.put(part, f"mixer.{id}", spot(x, y), "mixer", name, **k)
P.put("knob_level", "mixer.master_level", T["F2448"], "mixer", "MASTER LEVEL", label="MASTER LEVEL")
P.put("knob_level", "mixer.booth_level", T["F2481"], "mixer", "BOOTH LEVEL", label="BOOTH LEVEL")
P.put("knob_level", "mixer.level_depth", T["F2512"], "mixer", "LEVEL/DEPTH of the beat effect", label="LEVEL/DEPTH")
mid("key_utility", "panel_utility", 133.52, 81.0, "PANEL, held: UTILITY", label="·PANEL /–UTILITY", sublabel="WAKE UP")
mid("key_shift", "shift", 133.52, 94.43, "SHIFT key", cap_text="SHIFT")
P.put(
    "display_effect",
    "mixer.display_effect",
    (top(133.5, "middle of the printed frame"), top(116.96, "middle of the printed frame")),
    "mixer",
    "Effect display",
    z_base=Hf - 1.4,
    group_label="BEAT EFFECTS",
)
mid("key_beat", "beat_left", 102.59, 116.87, "Beat key, down", cap_icon="arrow_left", sublabel="◄PARAMETER")
mid("key_beat", "beat_right", 164.50, 116.89, "Beat key, up", cap_icon="arrow_right", sublabel="PARAMETER►")
mid("key_fx_on", "sampler_fx_on", 113.58, 164.86, "Effect on for the sampler", label="SAMPLER FX ON", sublabel="BANK A")
mid("key_tap", "tap", 133.53, 164.85, "TAP key", cap_text="TAP", sublabel="AUTO BPM")
mid("key_fx_on", "aux_fx_on", 153.51, 164.88, "Effect on for AUX", label="AUX FX ON", sublabel="BANK B")
P.put(
    "display_pads",
    "mixer.display_pads",
    (top(133.5, "middle of the window"), top(190.66, "middle of the window")),
    "mixer",
    "Pad display",
    z_base=Hf - 1.2,
    group_label="PERFORMANCE PADS",
)
for f, i, x, y, w, sub, c in (
    ("F2019", "mode_hot_cue", 124.54, 210.04, "HOT CUE", "CUE LOOP", "#d0d0d0"),
    ("F2009", "mode_roll", 142.53, 210.04, "ROLL", "SAVED LOOP", "#34d0d0"),
    ("F2039", "mode_slicer", 124.54, 223.99, "SLICER", "SLICER LOOP", "#f44748"),
    ("F2029", "mode_sampler", 142.53, 223.99, "SAMPLER", "SAMPLER ROLL", "#d88ff3"),
):
    mid(
        "key_mode",
        i,
        x,
        y,
        f"PAD MODE key {w}",
        cap_text=w,
        sublabel=sub,
        photo_color=c,
        **(dict(group_label="PAD MODE") if i == "mode_hot_cue" else {}),
    )
P.put("knob_small", "mixer.sampler_volume", T["F2412"], "mixer", "SAMPLER VOLUME", label="SAMPLER VOLUME")
P.put("knob_small", "mixer.hp_level", T["F2391"], "mixer", "Headphones LEVEL", label="LEVEL")
P.put("knob_small", "mixer.hp_mixing", T["F2401"], "mixer", "Headphones MIXING", label="MIXING")
P.put(
    "meter",
    "mixer.level_meter",
    (top(133.51, "middle of the window"), top(280.0, "middle of the window")),
    "mixer",
    "Level meter",
    z_base=Hf - 1.2,
    leds=dict(count=9, pitch=5.4375, y0=260.92, columns=[123.58, 132.16, 135.05, 143.57], w=1.33, d=3.6, colors=RC, shape="rect"),
    window=dict(rect=[117.96, 248.86, 149.06, 311.14], color="#0a0a0b"),
    scale_db=[15, 12, 9, 6, 0, -6, -12, -18, -24],
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    (drw(133.46, "TOP_D", "middle of the cap", 0.1), drw(350.7, "TOP_D", "middle of the cap", 0.1)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    cap=dict(
        w=drw(11.70, "TOP_D", "short side, along the travel"),
        d=drw(20.76, "TOP_D", "long side"),
        h=fro(16.1, "top at z 103.55"),
        color="#b1b1b1",
        finish="metal",
        line=True,
        line_color="#fcfcfc",
    ),
    travel_mm=top(43.96, "first to last scale line"),
    slot=dict(y=350.65, x0=105.97, x1=160.92, w=3.33),
    scale_lines="eleven lines from x 111.58 to 155.54 behind and in front of the slot, listed with the printing",
)
P.place("fader_blade", "crossfader_blade", 133.46, 350.65, Hf, rot=90, parent="mixer.crossfader")
hole(rr(133.445, 350.65, 54.95, 3.33, 0.4), True)
P.put(
    "cue_cap",
    "mixer.hp_cue_fader",
    (drw(240.4, "TOP_D", "middle of the cap", 0.1), drw(269.85, "TOP_D", "middle of the cap", 0.15)),
    "mixer",
    "Headphones CUE fader",
    orientation="horizontal",
    cap=dict(
        w=top(7.0, "along the travel"),
        d=top(9.9, "across the travel", 0.5),
        h=fro(11.75, "top at z 99.2"),
        color="#1c1c1c",
        finish="satin",
        line=True,
        line_color="#dddddc",
    ),
    travel_mm=top(18.0, "between the two end marks"),
    slot=dict(y=269.715, x0=227.91, x1=252.71, w=2.79),
)
P.place("cue_blade", "cue_blade", fro(240.3, "middle of the blade"), 269.7, Hf, parent="mixer.hp_cue_fader")
hole(rr(240.31, 269.715, 24.8, 2.79, 0.3), True)

# ---- openings of the two panels (keys, pads, windows, shafts)
for x, y, w, d, r in (
    [
        (a + b, y, w, d, 0.8)
        for b in (0, SHIFT_R)
        for a, y, w, d in (
            (13.7, 46.48, 14.28, 8.99),
            (33.68, 46.48, 14.28, 8.99),
            (23.66, 67.24, 34.26, 8.99),
            (23.65, 84.0, 34.26, 8.94),
        )
    ]
    + [(x, y, 13.28, 11.99, 0.8) for x in (13.19, 29.18, 45.17, 221.92, 237.91, 253.89) for y in (114.48, 137.44)]
    + [
        (102.59, 116.87, 14.28, 8.89, 0.8),
        (164.5, 116.89, 14.28, 8.89, 0.8),
        (113.58, 164.86, 14.28, 8.99, 0.8),
        (133.53, 164.85, 14.28, 8.99, 0.8),
        (153.51, 164.88, 14.28, 8.99, 0.8),
        (133.52, 94.43, 20.28, 9.39, 0.8),
        (133.52, 81.0, 11.79, 5.29, 2.63),
    ]
    + [(85.58, 140.23, 29.87, 24.67, 4.0), (181.47, 140.23, 29.87, 24.67, 4.0), (133.5, 116.96, 34.94, 12.58, 1.0)]
):
    hole(rr(x, y, w, d, r))
hole(rr(133.51, 280.0, 31.1, 62.28, 0.5), True)
hole(rr(133.5, 190.66, 38.1, 15.8, 1.2), True)
for x, y, dia in (
    [(x, 25.56, 8.5) for x in (23.65, 243.41)]
    + [(x, 30.05, 7.6) for x in (67.11, 199.94)]
    + [(x, 58.52, 7.2) for x in (67.13, 199.94)]
    + [(x, 86.99, 7.4) for x in (67.1, 199.94)]
    + [(x, y, 7.6) for x in (100.07, 166.99) for y in (30.06, 58.52, 86.99)]
    + [(133.52, y, 7.6) for y in (30.06, 58.52, 139.93)]
):
    hole(circ(x, y, dia, 32))
for x in (31.69, 235.36):
    hole(rr(x, 166.9, 34.26, 8.99, 1.0), True)
for x in (21.64, 47.43, 73.19, 98.98, 168.03, 193.82, 219.57, 245.36):
    for y in (192.48, 218.25):
        hole(rr(x, y, 21.775, 21.775, 1.91), True)
for x in (124.54, 142.53):
    for y in (210.04, 223.99):
        hole(rr(x, y, 15.48, 9.99, 1.2), True)
for x in (21.7, 228.41, 252.39):
    hole(circ(x, 248.8, 5.4, 32), True)

# ---- front
FR = lambda x, z: (fro(x, "straight on the front picture"), fro(z, "straight on the front picture"))


def front(part, id, x, z, name, **k):
    P.put(part, f"front.{id}", FR(x, z), "front", name, face="front", face_y=FACEf, **k)


def window(points):
    FRONT_HOLES.append([[r2(x - 133.5), r2(47.755 - z)] for x, z in points])


for i, x, z, name, label in (
    ("mic_eq_hi", 81.5, 57.44, "Microphone EQ HI", "EQ HI"),
    ("mic_echo", 107.5, 57.44, "Microphone ECHO", "ECHO"),
    ("xf_feeling", 133.45, 57.43, "Crossfader FEELING ADJUST", "FEELING ADJUST"),
    ("xf_curve", 185.45, 57.46, "Crossfader CURVE", "CURVE"),
    ("mic_level", 55.6, 27.6, "Microphone LEVEL", "LEVEL"),
    ("mic_eq_low", 81.45, 27.58, "Microphone EQ LOW", "EQ LOW"),
    ("aux_level", 107.55, 27.6, "AUX LEVEL", "LEVEL"),
    ("ch1_curve", 133.45, 27.58, "CH1 CURVE", "CH1 CURVE"),
    ("ch2_curve", 185.45, 27.57, "CH2 CURVE", "CH2 CURVE"),
):
    front("knob_front", i, x, z, name, label=label)
    window(circ(x, z, 7.0, 32))
front("mic_lever", "mic_on_off", 39.5, 57.4, "MIC ON/OFF lever", label="ON", sublabel="OFF")
window(rr(39.5, 57.4, 6.6, 18.5, 3.29, 8))
front("talk_slider", "talk_over", 55.5, 55.8, "TALK OVER slider", label="TALK OVER", sublabel="OFF")
window(rr(55.5, 57.4, 7.7, 14.0, 0.8))
front("talk_lamp", "mic_indicator", 67.45, 68.26, "Microphone lamp")
window(circ(67.45, 68.26, 2.1, 20))
for i, x, z, name in (
    ("xf_reverse", 159.47, 57.38, "Crossfader REVERSE"),
    ("ch1_reverse", 153.47, 27.52, "CH1 fader REVERSE"),
    ("ch2_reverse", 165.47, 27.52, "CH2 fader REVERSE"),
):
    front("reverse_slider", i, x, z - 1.35, name, label="REVERSE", sublabel="ON / OFF")
    window(rr(x, z, 5.0, 7.5, 0.7))
front("jack_phones_635", "phones_6_35", 216.48, 57.37, "Headphones socket 6.35 mm", label="PHONES")
front("jack_phones_35", "phones_3_5", 216.48, 33.37, "Headphones socket 3.5 mm")
window(circ(216.48, 57.37, 11.6))
window(circ(216.48, 33.37, 7.62))
P.parts["front_panel"]["profile"]["solids"] += [dict(xy=q, h=30, at=[0, 0, -10], cut=True) for q in FRONT_HOLES]


# ---- rear
def rear(part, id, x, z, name, **k):
    P.put(
        part,
        f"rear.{id}",
        (rea(x, "straight on the rear picture"), rea(z, "straight on the rear picture")),
        "rear",
        name,
        face="rear",
        face_y=BACKf,
        **k,
    )


P.place("power_guard", "power_guard", rea(231.0, "middle"), BACK, 50.9, face="rear", parent="rear_panel")
rear("power_button", "power", 231.1, 50.9, "POWER button", label="POWER")
rear("iec_inlet", "ac_in", 231.05, 26.45, "AC IN socket", label="AC IN")
P.place("cord_hook", "cord_hook_1", rea(250.95, "middle"), BACK, 41.8, face="rear", parent="rear_panel")
P.place("cord_hook", "cord_hook_2", rea(211.0, "middle"), BACK, 41.8, face="rear", mirror=True, parent="rear_panel")
P.place("lower_tab", "lower_tab", rea(139.35, "middle"), BACK, 15.85, face="rear", parent="rear_panel")
for n, x in ((2, 154.74), (1, 128.75)):
    rear("ground_post", f"signal_gnd_{n}", x, 68.54, f"SIGNAL GND post {n}", label="SIGNAL GND")
for i, x, ch, name in (
    ("phono", 193.1, 2, "PHONO"),
    ("line", 179.1, 2, "CD/LINE"),
    ("phono", 104.35, 1, "PHONO"),
    ("line", 90.35, 1, "CD/LINE"),
):
    rear("rca_white", f"ch{ch}_{i}_l", x, 62.53, f"Channel {ch} {name} in, left", label=name, group_label=f"CH {ch}")
    rear("rca_red", f"ch{ch}_{i}_r", x, 48.52, f"Channel {ch} {name} in, right", label=name)
rear("rca_white", "aux_l", 22.25, 62.53, "AUX in, left", label="L", group_label="AUX")
rear("rca_red", "aux_r", 22.25, 48.52, "AUX in, right", label="R")
rear("rca_red", "master2_r", 193.05, 26.63, "MASTER 2 out, right", label="R", group_label="MASTER 2")
rear("rca_white", "master2_l", 179.06, 26.63, "MASTER 2 out, left", label="L")
rear("xlr_out", "master1_r", 154.76, 32.67, "MASTER 1 out, right", label="R", group_label="MASTER 1")
rear("xlr_out", "master1_l", 128.74, 32.67, "MASTER 1 out, left", label="L")
P.place("xlr_clamp", "xlr_clamp_r", rea(146.05, "middle"), BACK, 23.35, face="rear", parent="rear_panel")
P.place("xlr_clamp", "xlr_clamp_l", rea(120.03, "middle"), BACK, 23.35, face="rear", parent="rear_panel")
rear("jack_booth", "booth_r", 100.24, 26.63, "BOOTH out, right", label="R", group_label="BOOTH")
rear("jack_booth", "booth_l", 81.24, 26.63, "BOOTH out, left", label="L")
rear("combo_in", "mic", 46.15, 57.05, "MIC in", group_label="MIC")
rear("slide_mic", "mic_line", 71.65, 47.05, "MIC LEVEL switch", label="LEVEL", sublabel="LINE / MIC")
rear("slide_att", "master_att", 141.7, 57.15, "MASTER ATT. switch", label="MASTER ATT.", sublabel="-12dB / -6dB / 0dB")
rear("usb_b", "usb_b", 56.2, 25.8, "USB socket, computer B", label="B", group_label="USB")
rear("usb_b", "usb_a", 28.5, 25.8, "USB socket, computer A", label="A")
rear("lock_slot", "kensington", 71.75, 66.95, "Security slot")
SCREWS = [
    (251.8, 73.6),
    (231.0, 73.6),
    (252.0, 50.9),
    (210.0, 50.9),
    (186.2, 55.5),
    (186.2, 33.7),
    (141.8, 73.6),
    (166.1, 18.0),
    (97.2, 55.5),
    (56.2, 68.5),
    (36.1, 73.6),
    (15.2, 73.6),
    (15.2, 55.5),
    (36.2, 45.5),
    (68.5, 18.0),
]
SMALL = [
    (251.1, 26.5, 5.05),
    (211.1, 26.5, 5.05),
    (164.7, 42.5, 0),
    (138.7, 42.5, 0),
    (144.8, 22.7, 0.6),
    (118.8, 22.7, 0.6),
    (56.2, 33.8, 0),
    (28.6, 33.8, 0),
]
for i, (x, z) in enumerate(SCREWS):
    P.place(
        "rear_screw",
        f"rear_screw_{i + 1}",
        rea(x, "middle of the head"),
        BACK,
        rea(z, "middle of the head"),
        face="rear",
        parent="rear_panel",
    )
for i, (x, z, up) in enumerate(SMALL):
    P.place(
        "rear_screw_small",
        f"rear_screw_small_{i + 1}",
        rea(x, "middle of the head"),
        BACKf - up,
        rea(z, "middle of the head"),
        face="rear",
        parent="rear.ac_in" if up == 5.05 else "rear_panel",
    )

# dots round the knobs for the studio: the same as in the printing below; a knob without an entry would get eleven lines the studio makes up
EIGHT, NINE = [-120, -90, -60, -30, 30, 60, 90, 120], list(range(-120, 121, 30))
RINGS = {
    "knob_eq": (EIGHT, 9.78),
    "mixer.level_depth": (EIGHT, 9.78),
    "mixer.booth_level": (NINE, 9.78),
    "mixer.master_level": (NINE[:6], 9.78),
    "knob_trim": (NINE, 8.79),
    "knob_front": (NINE, 7.99),
    **{f"front.{k}": (EIGHT, 7.99) for k in ("mic_eq_hi", "mic_eq_low", "ch1_curve", "ch2_curve")},
}
for q in P.items:
    if q["face"] and q["part"].startswith("knob_"):
        a = RINGS.get(q["id"]) or RINGS.get(q["part"])
        q["kw"]["scale"] = (
            dict(angles_deg=a[0], r=a[1], dot_mm=0.97)
            if a
            else dict(arc=True) if q["part"] == "knob_filter" else dict(angles_deg=[])
        )

# ==== 9. printing =========================================================================================================
LV, KH = 0.02, lambda h: r2(float(h) + 0.02)


def area(x0, y0, x1, y1, src="TOP"):
    return Shape(
        dict(x0=x0, y0=y0, x1=x1, y1=y1, x=(x0 + x1) / 2, y=(y0 + y1) / 2, w=x1 - x0, h=r2(y1 - y0)), src, "photo", 0.1, "letters"
    )  # edges of a printed word read by hand


def tx(key, text, color=WHITE, **k):
    P.text(text, PT[key], color=color, **{"level": LV, **k})


def line(points, w, color=WHITE, face="top", src="TOP", **k):
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    P.print(
        "printed_line",
        [r2(min(xs) - w / 2), r2(min(ys) - w / 2), r2(max(xs) + w / 2), r2(max(ys) + w / 2)],
        src,
        face,
        points=[[r2(a), r2(b)] for a, b in points],
        line_mm=w,
        color=color,
        **({"level": LV} if face == "top" else {}),
        **k,
    )


def tag(key):
    P.print(
        "printed_box",
        [float(PT[key].x0), float(PT[key].y0), float(PT[key].x1), float(PT[key].y1)],
        "TOP",
        color=TAG,
        corner_r=0.15,
        level=LV,
    )


def ring(x, y, r, angles, dot, d0, d1, dw, centre=None, face="top", src="TOP", color=WHITE):
    """dots on a circle, a dash at each end of the travel, and a dash or a dot at the middle; degrees clockwise from the rear (from above on a wall)"""
    up = -1 if face == "top" else 1
    p = lambda a, q: (x + q * math.sin(math.radians(a)), y + up * q * math.cos(math.radians(a)))
    P.print(
        "printed_dots",
        [r2(x - r), r2(y - r), r2(x + r), r2(y + r)],
        src,
        face,
        centre=[r2(x), r2(y)],
        r_mm=r,
        angles_deg=angles,
        points=[[r2(v) for v in p(a, r)] for a in angles],
        dot_mm=dot,
        color=color,
        **({"level": LV} if face == "top" else {}),
    )
    for a in (-150, 150):
        line([p(a, d0), p(a, d1)], dw, color, face, src, note=f"end mark at {a} degrees")
    if centre:
        line([p(0, centre[0]), p(0, centre[1])], centre[2], color, face, src, note="middle mark")


def laptop(rect, color, face="top", src="TOP"):
    P.print("printed_icon", rect, src, face, icon="laptop", color=color, **({"level": LV} if face == "top" else {}))


for s in "lr":
    dx = 0 if s == "l" else SHIFT_R
    tx(f"browse_{s}", "BROWSE")
    tx(f"inst_{s}", "··INST.")
    tx(f"double_{s}", "DOUBLE")
    tx(f"loop_{s}", "LOOP")
    for t, w in (
        ("view", "VIEW"),
        ("prep", "PREPARE"),
        ("lact", "LOOP ACTIVE"),
        ("in", "IN"),
        ("out", "OUT"),
        ("par2", "◄ PARAMETER 2 ►"),
    ):
        tag(f"{t}_tag_{s}")
        tx(f"{t}_{s}", w.strip("◄► "), INK)
    for g, a, b in (("◄", 15.95, 17.95), ("►", 45.2, 47.2)):
        P.text(
            g,
            area(r2(a + dx - (0 if s == "l" else 16.12)), 173.6, r2(b + dx - (0 if s == "l" else 16.12)), 175.2),
            color=INK,
            level=LV,
        )
    tx(f"cd_{s}", "CD/")
    tx(f"line_{s}", "LINE")
    tx(f"phono_{s}", "PHONO")
    tx(f"par1_{s}", "PARAMETER 1")
    tx(f"trim_{s}", "TRIM")
    tx(f"trim_min_{s}", "-∞")
    tx(f"trim_max_{s}", "+9")
    tx(f"filter_{s}", "FILTER")
    tx(f"lpf_{s}", "LPF")
    tx(f"hpf_{s}", "HPF")
    for b in ("hi", "mid", "low"):
        tx(f"{b}_{s}", b.upper())
        tx(f"{b}_min_{s}", "-∞")
        tx(f"{b}_max_{s}", "+6")
    for q, w in (("A", "A"), ("B", "B")):
        x0, y0, x1, y1 = [float(v) for v in PT[f"box{q}_{s}"].rect]
        P.print("printed_box", [x0, y0, x1, y1], "TOP", color="#e2e2e2", corner_r=0.2, level=LV)
        laptop([r2(x0 + 0.5), r2(y0 + 0.6), r2(x0 + 4.0), r2(y1 - 0.55)], INK)
        P.text(w, area(r2(x0 + 4.4), r2(y0 + 0.5), r2(x1 - 0.5), r2(y1 - 0.55)), color=INK, level=LV)
    for k, w in (
        (("n1_l", "1"), ("n3_l", "3"), ("n1b_l", "1"), ("n3b_l", "3"))
        if s == "l"
        else (("n2_r", "2"), ("n4_r", "4"), ("n2b_r", "2"), ("n4b_r", "4"))
    ):
        tx(k, w)
    m = 0 if s == "l" else 132.83
    for pts in (
        [(52.5, 23.42), (52.5, 26.33), (59.08, 28.08)],
        [(58.75, 21.83), (61.58, 24.42)],
        [(64.08, 18.67), (65.17, 22.5)],
        [(70.17, 18.67), (69.25, 22.25)],
        [(75.5, 21.83), (72.83, 24.33)],
        [(81.67, 23.42), (81.67, 26.33), (74.92, 28.08)],
    ):
        line([(a + m, b) for a, b in pts], 0.4, GREY, note="step of the input selector")
    d = PT[f"div1_{s}"]
    line([(float(d.x), float(d.y0)), (float(d.x), float(d.y1))], 0.5)
    d = PT[f"div2_{s}"]
    line([(float(d.x), float(d.y0)), (float(d.x), float(d.y1))], 0.55)
    c = 0 if s == "l" else CH - 0.02
    for y in (30.13, 58.60, 87.07):
        ring(100.11 + c, y, 9.78, [-120, -90, -60, -30, 30, 60, 90, 120], 0.97, 8.0, 10.53, 0.53, (8.0, 10.42, 0.52))
    cx = 67.16 if s == "l" else 199.95
    ring(cx, 58.59, 8.79, list(range(-120, 121, 30)), 0.97, 7.0, 9.55, 0.53)
    P.print(
        "printed_arc",
        [r2(cx - 10.12), r2(86.99 - 10.12), r2(cx + 10.12), r2(86.99 + 8.6)],
        "TOP",
        centre=[67.1 if s == "l" else 199.94, 86.99],
        r_inner=8.7,
        r_outer=10.12,
        arcs=[dict(a0=-148, a1=-2.3, w0=1.42, w1=0.53), dict(a0=3, a1=147.6, w0=0.53, w1=1.42)],
        color=WHITE,
        level=LV,
        note="thin at the middle, thick at both ends; the inner edge keeps its radius",
    )
    tx(f"lock_{s}", "LOCK")
    tx(f"on1_{s}", "ON")
    tx(f"on2_{s}", "ON")
    tag(f"beat_tag_{s}")
    tx(f"beat_par_{s}", "◄PARAMETER" if s == "l" else "PARAMETER►", INK)
laptop([float(v) for v in PT["A_icon_l"].rect], WHITE)
tx("A_l", "A")
laptop([float(v) for v in PT["B_icon_l"].rect], WHITE)
tx("B_l", "B")
for x0, xb in ((24.22, 27.67), (51.25, 54.7)):
    line([(x0, 5.52), (xb, 5.52)], 0.3, note="leads to the USB socket at the rear")
    line([(xb, 3.13), (xb, 5.72)], 0.9, note="leads to the USB socket at the rear")
line([(235.56, 5.52), (230.85, 5.52)], 0.3, note="leads to the POWER button at the rear")
line([(230.85, 3.13), (230.85, 5.72)], 0.9, note="leads to the POWER button at the rear")
tx("power_w", "POWER")
tx("panel", "·PANEL /–UTILITY")
tx("master_w", "MASTER LEVEL")
tx("booth_w", "BOOTH LEVEL")
tx("ms_0", "0")
tx("bo_0", "0")
tx("ms_min", "-∞")
tx("bo_min", "-∞")
tx("wake", "WAKE UP", GREY)
w = PT["wake_box"]
P.print("printed_frame", [float(v) for v in w.rect], "TOP", line_mm=0.35, corner_r=0.5, color=GREY, level=LV)
ring(133.54, 30.12, 9.78, [-120, -90, -60, -30, 0, 30], 0.97, 8.0, 10.53, 0.53)
ring(133.56, 58.60, 9.78, list(range(-120, 121, 30)), 0.97, 8.0, 10.53, 0.53)
ring(133.55, 139.99, 9.78, [-120, -90, -60, -30, 30, 60, 90, 120], 0.97, 8.0, 10.53, 0.53, (8.3, 11.28, 0.89))
P.print(
    "printed_arc",
    [r2(133.54 + 9.3 * math.sin(math.radians(60))), r2(30.12 - 10.07 * 0.5), r2(133.54 + 10.07), r2(30.12 + 10.07 * 0.515)],
    "TOP",
    centre=[133.54, 30.12],
    r_inner=9.30,
    r_outer=10.07,
    arcs=[dict(a0=60, a1=121, w0=0.77, w1=0.77)],
    color=WHITE,
    level=LV,
    note="bracket for the loud end of MASTER LEVEL",
)
for a in (60, 90.5, 121):
    line(
        [(133.54 + q * math.sin(math.radians(a)), 30.12 - q * math.cos(math.radians(a))) for q in (9.3, 10.77)],
        0.5,
        note="tick of the bracket",
    )
line([(6.5, 100.55), (46.8, 100.55), (61.4, 105.6), (113.7, 105.6)], 0.5, GREY, note="section line")
line([(153.4, 105.6), (205.5, 105.6), (220.4, 100.55), (260.3, 100.55)], 0.5, GREY, note="section line")
P.print(
    "printed_frame",
    [116.2, 110.85, 150.8, 123.07],
    "TOP",
    line_mm=0.35,
    corner_r=1.0,
    color=GREY,
    level=-0.38,
    note="frame on the edge of the effect display, 0.4 mm under the panel",
)
for k, t in (
    ("beatfx", "BEAT EFFECTS"),
    ("fxsel_l", "BEAT FX SELECT"),
    ("fxsel_r", "SERATO DJ FX SELECT"),
    ("level_w", "LEVEL/DEPTH"),
    ("min_w", "MIN"),
    ("max_w", "MAX"),
    ("ch1_w", "CH1"),
    ("ch2_w", "CH2"),
    ("sampler_w", "SAMPLER"),
    ("samp_fxon", "FX ON"),
    ("aux_w", "AUX"),
    ("aux_fxon", "FX ON"),
    ("pads_w", "PERFORMANCE PADS"),
    ("padmode", "PAD MODE"),
    ("sampvol", "SAMPLER VOLUME"),
    ("sv_min", "-∞"),
    ("sv_max", "+0"),
    ("hplev", "LEVEL"),
    ("hpmix", "MIXING"),
    ("hl_min", "-∞"),
    ("hl_max", "+0"),
    ("hm_cue", "CUE"),
    ("hm_master", "MASTER"),
    ("hc1", "CH1"),
    ("hc2", "CH2"),
    ("pmix", "PERFORMANCE MIXER"),
    ("model", "DJM-S9"),
):
    tx(k, t)
for k, t in (
    ("banka", "BANK A"),
    ("auto", "AUTO BPM"),
    ("bankb", "BANK B"),
    ("cueloop", "CUE LOOP"),
    ("slloop", "SLICER LOOP"),
    ("saved", "SAVED LOOP"),
    ("sroll", "SAMPLER ROLL"),
):
    tag(f"{k}_tag")
    q = PT[f"{k}_tag"]
    (
        tx(k, t, INK)
        if k != "auto"
        else P.text(t, area(r2(q.x0 + 0.55), r2(q.y0 + 0.42), r2(q.x1 - 0.5), r2(q.y1 - 0.42)), color=INK, level=LV)
    )
for k in ("hp_icon1", "hp_icon2"):
    P.print("printed_icon", [float(v) for v in PT[k].rect], "TOP", icon="headphones", color=WHITE, level=LV)
for x, y, c in ((21.7, 248.8, 0), (228.41, 248.8, 0), (252.39, 248.8, 1)):
    for a in (-150, 150):
        line(
            [(x + q * math.sin(math.radians(a)), y - q * math.cos(math.radians(a))) for q in (6.5, 9.04)],
            0.47,
            note=f"end mark at {a} degrees",
        )
    if c:
        line([(x, y - 6.5), (x, y - 8.84)], 0.4, note="middle mark")
for x0, x1, sx in ((79.2, 104.95, 91.99), (162.1, 187.87, 174.88)):
    for i in range(11):
        y, end = r2(263.86 + 4.397 * i), i in (0, 10)
        for a, b in ((x0, sx - 1.62), (sx + 1.62, x1)):
            line(
                [(a, y), (b, y)],
                0.65 if end else 0.45,
                WHITE if end else "#747c7c",
                note=f"channel fader scale, line {i + 1} of 11",
            )
for i in range(11):
    x, end = r2(111.58 + 4.396 * i), i in (0, 5, 10)
    for a, b in ((337.94, 348.98), (352.4, 363.65)):
        line([(x, a), (x, b)], 0.7 if end else 0.45, WHITE if end else "#747c7c", note=f"crossfader scale, line {i + 1} of 11")
for x in (231.45, 249.45):
    for a, b in ((265.62, 268.34), (271.2, 274.16)):
        line([(x, a), (x, b)], 0.5, note="end of the CUE fader")
P.brand([108.9, 5.4, 160.8, 12.9], "TOP", "maker logo")
P.brand([110.06, 330.34, 156.5, 332.88], "TOP", "name of the crossfader, drawn as a logo")
P.brand([14.72, 364.06, 41.0, 370.38], "TOP", "logo of the software partner")
P.brand([117.3, 114.8, 149.8, 120.2], "TOP", "maker logo shown by the effect display")
for f in ("right", "left"):
    P.brand([115.7, 43.4, 264.8, 64.9], "HERO" if f == "right" else "SM_CH2", "maker name, sunk into the side wall", face=f)
# ---- legends on the keys
K, KM = KH(KEY_H), KH(2.28)
RL, BL = "#ff6a6c", "#78b2f7"
for q in (0, SHIFT_R):
    e = 0.28 if q else 0
    for t, r, c in (
        ("BACK", (9.44, 45.41, 18.34, 47.88), "#dcdcdd"),
        ("LOAD", (29.38, 45.41, 38.03, 47.88), "#dcdcdd"),
        ("4 BEAT LOOP", (13.19, 66.0, 34.19, 68.56), RL),
        ("1/2X", (10.16, 82.78, 17.19, 85.38), RL),
        ("2X", (31.53, 82.75, 35.81, 85.38), RL),
    ):
        P.text(t, area(r2(r[0] + q), r[1], r2(r[2] + q), r[3]), color=c, level=K)
    for t, x0 in (("◄", 19.97), ("►", 40.44)):
        P.text(t, area(r2(x0 + (203.6 if q else 0)), 165.75, r2(x0 + 3.05 + (203.6 if q else 0)), 168.19), color=RL, level=K)
for t, r in (
    ("ECHO", (9.38, 113.41, 16.97, 115.66)),
    ("BACK", (25.5, 111.69, 32.81, 113.91)),
    ("SPIN", (26.19, 115.22, 32.12, 117.41)),
    ("FLANGER", (40.72, 113.44, 49.59, 115.62)),
    ("REVERB", (9.03, 136.44, 17.41, 138.53)),
    ("VINYL", (25.31, 134.69, 33.0, 136.88)),
    ("BRAKE", (24.78, 138.12, 33.62, 140.28)),
    ("PHASER", (40.91, 136.38, 49.41, 138.53)),
    *[
        (f"FX{j + 1}", (x, y, r2(x + w), r2(y + h)))
        for j, (y, w, h, xs) in enumerate(
            ((111.31, 4.13, 2.07, (219.84, 235.81, 251.84)), (134.22, 4.76, 2.12, (219.62, 235.59, 251.56)))
        )
        for x in xs
    ],
    *[
        (str(i + 1), (a, y, b, r2(y + 2.62)))
        for y in (114.88, 137.84)
        for i, (a, b) in enumerate(((221.12, 222.31), (237.03, 238.81), (252.97, 254.78)))
    ],
):
    P.text(t, area(*r), color=BL, level=K)
for t, r, c in (
    ("◄", (100.62, 115.84, 103.56, 118.22), "#dcdcdd"),
    ("►", (163.44, 115.84, 166.38, 118.22), "#dcdcdd"),
    ("SHIFT", (128.84, 93.28, 138.34, 95.84), "#3a3a3b"),
    ("TAP", (130.25, 163.75, 137.31, 166.25), "#dcdcdd"),
):
    P.text(t, area(*r), color=c, level=K)
for t, r in (
    ("HOT CUE", (118.56, 208.94, 130.62, 211.19)),
    ("ROLL", (138.62, 208.91, 146.5, 211.25)),
    ("SLICER", (119.16, 222.81, 129.97, 225.16)),
    ("SAMPLER", (136.84, 222.84, 148.22, 225.12)),
):
    P.text(t, area(*r), color="#111111", level=KM)
# ---- words of the meter and of the pad display, 0.15 to 0.2 mm under the panel face
MT = "#a0a6a6"
for t, r, c in (
    ("CH1", (121.06, 251.03, 126.0, 253.16), MT),
    ("MASTER", (128.31, 251.09, 138.94, 253.06), MT),
    ("CH2", (141.06, 251.03, 146.44, 253.16), MT),
    ("CLIP", (130.81, 255.34, 136.5, 257.38), "#ed5966"),
):
    P.text(t, area(*r), color=c, level=-0.15)
for i, (t, a, b, c, d) in enumerate(
    (
        ("15", 126.44, 129.31, 137.91, 140.78),
        ("12", 126.44, 129.31, 137.91, 140.78),
        ("9", 127.16, 128.53, 138.59, 139.97),
        ("6", 127.16, 128.53, 138.59, 139.97),
        ("0", 127.16, 128.53, 138.59, 139.97),
        ("-6", 126.69, 129.09, 138.06, 140.53),
        ("-12", 125.88, 129.84, 137.31, 141.31),
        ("-18", 125.88, 129.84, 137.31, 141.31),
        ("-24", 125.88, 129.84, 137.31, 141.31),
    )
):
    y = 259.81 + 5.45 * i
    for u, v in ((a, b), (c, d)):
        P.text(t, area(u, r2(y), v, r2(y + 2.07)), color=MT, level=-0.15)
for u, v in ((126.25, 129.53), (137.72, 140.97)):
    P.text("dB", area(u, 307.5, v, 309.41), color="#6e7676", level=-0.15)
P.text(
    "DJM-S9",
    area(123.88, 185.97, 142.06, 189.81),
    color="#ffffff",
    level=-0.15,
    note="shown by the pad display in the maker pictures",
)
P.text(
    "Ver.1.00",
    area(139.25, 192.16, 148.66, 194.06),
    color="#ffffff",
    level=-0.15,
    note="shown by the pad display in the maker pictures",
)


def phones_sign(x0, y0, x1, y1):
    """headphones: a bow and two ear cups"""
    c, r = (x0 + x1) / 2, (x1 - x0) / 2 - 0.2
    cy = y0 + 0.2 + r
    line(
        [(c + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))) for a in range(-100, 101, 20)],
        0.3,
        note="sign: headphones",
    )
    for sx in (-1, 1):
        line([(c + sx * (r - 0.15), cy + 0.35), (c + sx * (r - 0.15), y1 - 0.1)], 0.75, note="sign: headphones")


P.prints["top"] = [q for q in P.prints["top"] if q.get("icon") != "headphones"]
for k in ("hp_icon1", "hp_icon2"):
    phones_sign(*[float(v) for v in PT[k].rect])

# ---- front
FW = "#dcdcdc"


def tf(key, text, color=FW, **k):
    P.text(text, PF[key], face="front", color=color, **k)


fl = lambda pts, w, **k: line(pts, w, FW, "front", "FRONT", **k)
for k, t in (
    ("mic", "MIC"),
    ("on_mic", "ON"),
    ("talk", "TALK"),
    ("over", "OVER"),
    ("off_talk", "OFF"),
    ("eqhi", "EQ HI"),
    ("echo", "ECHO"),
    ("xf", "CROSS FADER"),
    ("feeling", "FEELING"),
    ("adjust", "ADJUST"),
    ("m12_1", "−12"),
    ("p12_1", "+12"),
    ("min", "MIN"),
    ("max", "MAX"),
    ("light", "LIGHT"),
    ("heavy", "HEAVY"),
    ("aux", "AUX"),
    ("miclevel", "LEVEL"),
    ("eqlow", "EQ LOW"),
    ("auxlevel", "LEVEL"),
    ("mi_lev", "-∞"),
    ("ma_lev", "0"),
    ("m12_2", "−12"),
    ("p12_2", "+12"),
    ("mi_aux", "-∞"),
    ("ma_aux", "0"),
    ("ch1c", "CH1 CURVE"),
    ("ch2c", "CH2 CURVE"),
    ("rev_x", "REVERSE"),
    ("on_x", "ON"),
    ("off_x", "OFF"),
    ("curve_x", "CURVE"),
    ("rev_1", "REVERSE"),
    ("on_1", "ON"),
    ("off_1", "OFF"),
    ("rev_2", "REVERSE"),
    ("on_2", "ON"),
    ("off_2", "OFF"),
    ("phones", "PHONES"),
):
    tf(k, t)
P.text("OFF", area(36.3, 43.88, 42.55, 46.31, "FRONT"), face="front", color=FW, note="its top is covered by the lever")
for k in ("mic_line1", "mic_line2", "xf_line1", "xf_line2", "aux_l1", "aux_l2", "ch1_l1", "ch1_l2", "ch2_l1", "ch2_l2"):
    q = PF[k]
    fl([(float(q.x0), float(q.y)), (float(q.x1), float(q.y))], r2(q.h))
fl([(42.95, 69.51), (50.3, 69.51)], 0.3, note="from ON to TALK OVER")
fl([(60.89, 69.51), (66.05, 69.51), (66.75, 68.95)], 0.3, note="from TALK OVER to the lamp")
fl([(216.455, 39.18), (216.455, 50.2)], 0.27, note="joins the two headphones sockets")
for x, z, c in (
    (81.5, 57.40, 1),
    (107.5, 57.40, 0),
    (133.49, 57.40, 0),
    (185.49, 57.40, 0),
    (55.5, 27.73, 0),
    (81.5, 27.73, 1),
    (107.5, 27.73, 0),
    (133.49, 27.73, 1),
    (185.49, 27.73, 1),
):
    ring(
        x,
        z,
        7.99,
        [a for a in range(-120, 121, 30) if a or not c],
        0.97,
        6.75,
        8.72,
        0.51,
        (6.9, 9.1, 0.5) if c else None,
        "front",
        "FRONT",
        FW,
    )


def sign(points, w, what):
    fl(points, w, note=f"sign: {what}")


sign([(177.4, 48.85), (178.6, 48.6), (179.55, 48.0), (180.35, 47.15)], 0.25, "round curve")
sign([(180.4, 48.85), (179.2, 48.6), (178.25, 48.0), (177.45, 47.15)], 0.25, "round curve")
sign([(190.65, 48.8), (193.7, 48.8)], 0.25, "sharp curve")
sign([(191.55, 48.8), (190.95, 47.1)], 0.25, "sharp curve")
sign([(192.75, 48.8), (193.4, 47.1)], 0.25, "sharp curve")


def wedge(x0, z0, x1, z1, left, what):
    """a filled wedge out of thin strips; left(u) = how far the strip at height u (0 to 1) starts from the left edge, as a share of the width"""
    n = 9
    t = (z1 - z0) / n
    for i in range(n):
        u = (i + 0.5) / n
        fl([(x0 + left(u) * (x1 - x0), z0 + u * (z1 - z0)), (x1, z0 + u * (z1 - z0))], r2(t + 0.04), note=f"sign: {what}")


for a, b, c, d in ((131.364, 123.477, 139.114, 0), (183.341, 175.5, 191.114, 1)):
    wedge(a, 38.13, a + 3.82, 40.11, lambda u: u, "straight curve")
    wedge(b, 17.77, b + 3.84, 19.72, lambda u: u**0.32, "hollow curve")
    wedge(c, 17.77, c + 3.7, 19.77, lambda u: 0.25 * u**1.3 if u < 0.85 else 0.25 + (u - 0.85) * 3.2, "full curve")

# ---- rear
RW = "#d9d9d9"
DARK = "#1c1c1d"


def tr(key, text, color=RW, **k):
    P.text(text, PR[key], face="rear", color=color, **k)


rl = lambda pts, w, color=RW, **k: line(pts, w, color, "rear", "REAR", **k)


def band(x0, z0, x1, z1):
    P.print(
        "printed_box",
        [x0, z0, x1, z1],
        "REAR",
        "rear",
        color=RW,
        corner_r=1.2,
        note="light head of the frame; its lower corners are square",
    )


for x0, x1, z0, z1, zb in (
    (171.2, 201.25, 41.8, 76.45, 71.77),
    (82.2, 112.25, 41.8, 76.45, 71.77),
    (170.35, 201.35, 15.9, 40.88, 36.86),
    (113.2, 170.25, 15.9, 49.95, 45.86),
    (68.35, 113.2, 15.9, 40.66, 36.59),
    (20.8, 64.02, 15.9, 40.68, 36.59),
    (14.0, 30.55, 41.6, 76.06, 71.86),
):
    P.print("printed_frame", [x0, z0, x1, z1], "REAR", "rear", line_mm=0.5, corner_r=1.3, color=RW)
    band(x0, zb, x1, z1)
rl(
    [(31.85, 41.85), (80.85, 41.85), (80.85, 61.3), (65.9, 61.3), (65.9, 75.0)],
    0.5,
    note="frame of MIC, with a step beside the security slot",
)
rl([(31.85, 41.85), (31.85, 75.0)], 0.5, note="frame of MIC")
band(31.6, 71.86, 66.16, 76.06)
P.text("CH 2", area(181.53, 72.89, 190.83, 75.62, "REAR"), face="rear", color=DARK)
P.text("CH 1", area(92.78, 72.89, 101.61, 75.62, "REAR"), face="rear", color=DARK)
for k, t in (("m2", "MASTER 2"), ("m1", "MASTER 1"), ("mic", "MIC"), ("aux", "AUX"), ("booth", "BOOTH"), ("usb", "USB")):
    tr(k, t, DARK)
P.print("printed_icon", [float(v) for v in PR["ic_usb"].rect], "REAR", "rear", icon="laptop", color=DARK)
for k, t in (
    ("off", "OFF"),
    ("on", "ON"),
    ("power", "POWER"),
    ("acin", "AC IN"),
    ("sig2", "SIGNAL"),
    ("gnd2", "GND"),
    ("sig1", "SIGNAL"),
    ("gnd1", "GND"),
    ("matt1", "MASTER"),
    ("matt2", "ATT."),
    ("m12", "-12dB"),
    ("m6", "-6dB"),
    ("m0", "0dB"),
    ("phono2", "PHONO"),
    ("cdl2", "CD/LINE"),
    ("phono1", "PHONO"),
    ("cdl1", "CD/LINE"),
    ("l2", "L"),
    ("r2", "R"),
    ("l1", "L"),
    ("r1", "R"),
    ("m2r", "R"),
    ("m2l", "L"),
    ("m1r", "R"),
    ("m1l", "L"),
    ("level", "LEVEL"),
    ("line", "LINE"),
    ("micw", "MIC"),
    ("auxl", "L"),
    ("auxr", "R"),
    ("br", "R"),
    ("trs", "TRS"),
    ("bl", "L"),
    ("b", "B"),
    ("a", "A"),
    ("p1", "1 GND"),
    ("p2", "2 HOT"),
    ("p3", "3 COLD"),
):
    tr(k, t)
rl([(250.86, 63.88), (253.8, 63.88)], 0.3, note="sign: button out")
rl([(252.3, 64.0), (252.3, 65.9)], 1.5, note="sign: button out")
rl([(250.86, 59.3), (253.8, 59.3)], 0.3, note="sign: button in")
rl([(251.6, 59.65), (253.05, 59.65)], 0.45, note="sign: button in")
rl([(160.6, 68.5), (166.1, 68.5), (166.1, 65.65)], 0.27, note="leads to the ground sign")
rl([(122.5, 68.5), (117.4, 68.5), (117.4, 65.65)], 0.27, note="leads to the ground sign")
for x in (164.52, 115.84):
    rl([(x + 0.55, 65.65), (x + 3.55, 65.65)], 0.27, note="sign: ground")
    for i in range(4):
        rl([(x + 0.75 + 0.9 * i, 65.65), (x + 0.15 + 0.9 * i, 64.78)], 0.27, note="sign: ground")
rl([(145.4, 57.2), (149.0, 57.2), (149.0, 53.8)], 0.27, note="-12 dB")
rl([(138.0, 57.2), (134.4, 57.2), (134.4, 53.8)], 0.27, note="0 dB")
rl([(141.7, 55.0), (141.7, 53.8)], 0.27, note="-6 dB")
P.print(
    "printed_dots", [69.79, 50.04, 73.75, 51.0], "REAR", "rear", points=[[73.26, 50.52], [70.27, 50.52]], dot_mm=0.95, color=RW
)
rl([(67.5, 47.0), (60.5, 47.0), (57.3, 49.2)], 0.27, note="from the MIC LEVEL switch to the socket")
P.print("printed_box", [75.77, 64.77, 79.2, 67.95], "REAR", "rear", color=RW, corner_r=0.1, note="sign: padlock, body")
rl(
    [(77.49 + 1.05 * math.sin(math.radians(a)), 68.35 + 1.05 * math.cos(math.radians(a))) for a in range(-90, 91, 18)],
    0.55,
    note="sign: padlock, bow",
)
rl([(76.44, 67.9), (76.44, 68.35)], 0.55, note="sign: padlock, bow")
rl([(78.54, 67.9), (78.54, 68.35)], 0.55, note="sign: padlock, bow")
P.text("K", area(76.6, 65.2, 78.4, 67.5, "REAR"), face="rear", color=DARK)
rl(
    [(125.9 + 2.55 * math.sin(math.radians(a)), 18.2 + 2.55 * math.cos(math.radians(a))) for a in range(0, 361, 15)],
    0.15,
    note="sign: XLR pins",
)
for x, z in ((127.5, 18.2), (124.2, 18.2), (125.9, 16.5)):
    rl(
        [(x + 0.38 * math.sin(math.radians(a)), z + 0.38 * math.cos(math.radians(a))) for a in range(0, 361, 30)],
        0.15,
        note="sign: XLR pins",
    )
rl([(127.9, 18.2), (129.3, 18.2)], 0.15, note="pin 1")
rl([(123.8, 18.2), (122.5, 18.2)], 0.15, note="pin 2")
rl([(125.9, 16.1), (125.9, 15.3), (122.6, 15.3)], 0.15, note="pin 3")
rl(
    [(33.0, 66.3), (34.3, 66.75), (34.6, 69.3)],
    0.9,
    "#2c2c2d",
    note="dark triangle beside the MIC socket, x 32.8 to 34.8, z 66.1 to 69.5",
)

# ==== 10. the rest ========================================================================================================
P.gaps = [
    "First version saved on 31 December while the work goes on: the underside, both ends and the used-unit photos are still being read; the numbers below come from the maker pictures, the manual drawing and the service manual."
]
for k, f, t in (("HERO", "hero", "black unit"), ("HERO_S", "hero-s", "silver unit"), ("HERO_N", "hero-n", "gold unit")):
    P.camera_file(
        k,
        f"work/cam-{f}.json",
        f"{t}, three-quarter view from the front right",
        note="The crossfader cap stands at the left end of its travel in this picture (x 111.6); in the packet it stands in the middle, as on the straight pictures.",
    )
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
