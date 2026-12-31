"""DDJ-RX: every size, place and print of the unit. Run: <python> tools/packet.py   (writes the packet folder next to tools/).

1 sources and drawings, 2 every different piece once, 3 where each piece stands, 4 all printing, 5 body, checks, cameras, gaps.
All numbers are mm; x right, y from the rear wall of the case toward the player, z up from the desk."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "pioneer-dj-ddj-rx"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN, QS, SVC = "manual/DDJ-RX_DRI1328A_manual.pdf", "manual/DDJ-RX_DRH1338A_quickstart-manual.pdf", "service/DDJRX.pdf"

# ---- sources -------------------------------------------------------------------------------------------------------------------
P.source("M9", MAN, page=9, title="Operating instructions p.9: whole unit from above, both decks", tag="drw", tol=0.15)
P.source("M10", MAN, page=10, title="Operating instructions p.10: left deck from above, large", tag="drw", tol=0.1)
P.source("M12", MAN, page=12, title="Operating instructions p.12: mixer from above, large", tag="drw", tol=0.1)
P.source("M13", MAN, page=13, title="Operating instructions p.13: effect section from above, large", tag="drw", tol=0.1)
P.source("M8", MAN, page=8, title="Operating instructions p.8: front view", tag="drw", tol=0.15)
P.source("M7", MAN, page=7, title="Operating instructions p.7: rear view", tag="drw", tol=0.15)
P.source("Q9", QS, page=9, title="Quick start guide p.9: names of the mixer controls")
P.source("Q17", QS, page=17, title="Quick start guide p.17: specifications")
P.source("QEND", QS, page=20, title="Quick start guide, last page: copyright line")
P.source("S3", SVC, page=3, title="Service manual RRV4641: exploded view of the outside, with item numbers", tag="drw", tol=0.8)
P.source("S4", SVC, page=4, title="Service manual RRV4641: parts list of the outside")
P.source("S2", SVC, page=2, title="Service manual RRV4641: packing and accessories")
P.source("TOP", "pioneerdj_ddj-rx_1.png", title="Maker studio photo, straight from above, 5293 px")
P.source("HIGH", "pioneerdj_ddj-rx_2.png", title="Maker studio photo, high front view, 4791 px")
P.source("FRONT", "pioneerdj_ddj-rx_3.png", title="Maker studio photo, straight front, 4725 px")
P.source("REAR", "pioneerdj_ddj-rx_4.png", title="Maker studio photo, straight rear, 4727 px")
P.source("ANGLE", "pioneerdj_ddj-rx_5.png", title="Maker studio photo, three-quarter view with the right end, 4896 px")
P.source("WIDE", "pioneerdj_ddj-rx_6.png", title="Maker studio photo, three-quarter view with the right end, 4627 px")
P.source("JOGC", "2163331A-9CE5-4D27-99B3-D2253F38543C.jpg", title="Maker close-up: jog wheel and its display")
P.source("PADC", "5C6EE687-DD3F-4238-BA0E-FFA2C648124C.jpg", title="Maker close-up: pads and mode keys")
P.source("CFXC", "83E0C412-7D6E-4332-9261-4E5F1BA3C440.jpg", title="Maker close-up: SOUND COLOR FX keys and COLOR knobs")
P.source("SLIPC", "B25B1F30-3269-4E37-8342-B34EFA583762.jpg", title="Maker close-up: SLIP key, tempo scale, screw, metal top")
P.source("FXC", "4CA66B86-CA0E-4EF1-953A-FA010A706DE0.jpg", title="Maker close-up: FX knobs, ON keys, needle strip")
P.source("REARC", "09395B57-334A-43FE-A363-46E1575A0BCF.jpg", title="Maker close-up: MASTER and BOOTH sockets")
P.source("USE", "22B89A1B-6E1B-4163-A4DF-36BBADEDCDB5.jpg", title="Real unit in use, from above")
BON = "https://www.bonedo.de/artikel/pioneer-ddj-rx-test"
P.source("RTOP", "bonedo_01_Pioneer_DDJ-RX.jpg", title="bonedo review: real unit from above and the front, 3944 px")
P.source("RREAR", "bonedo_02_DDJ-RX_Backpanel-2048x1205.jpg", title="bonedo review: real unit from behind")
P.source("RFRONT", "bonedo_03_Pioneer_DDJ-RX_Front-2048x1205.jpg", title="bonedo review: real unit from the front")
P.source(
    "RMIX",
    "bonedo_04_Pioneer_DDJ-RX-2048x1205.jpg",
    title="bonedo review close-up: mixer knobs, SOUND COLOR FX, sampler, lights off",
)
P.source(
    "RCFX",
    "bonedo_05_Pioneer-DDJ-RX-CFX-2048x1205.jpg",
    title="bonedo review close-up: SOUND COLOR FX keys lit, CUE and MASTER CUE keys off, sampler SYNC",
)
P.source(
    "RJOG",
    "bonedo_08_Pioneer_DDJ-RX-2048x1205.jpg",
    title="bonedo review close-up: left jog wheel, tempo slider, round keys, lights off",
)
P.source("RFX", "bonedo_09_Effektregler-2048x1205.jpg", title="bonedo review close-up: FX knobs, ON keys, needle strip")
P.source("RPAD", "bonedo_10_Pioneer_DDJ-RX-2048x1205.jpg", title="bonedo review close-up: pads and mode keys")
P.source(
    "RLOOP",
    "bonedo_11_DDJ-RX_Loopsektion-2048x1205.jpg",
    title="bonedo review close-up: loop section, sequencer keys, lights off",
)
P.source("RDARK", "bonedo_14_PAD_FX_DArk-2048x1205.jpg", title="bonedo review: lit unit in the dark")
P.source(
    "RSEQ", "bonedo_15_Pioneer_DDJ-RX-2048x1204.jpg", title="bonedo review close-up: CAPTURE, OVERDUB, START, fader slots, screw"
)
P.source(
    "RSAMP", "bonedo_18_DDJ-RX_Sampervol-2048x1205.jpg", title="bonedo review close-up: sampler fader and keys, MASTER CUE lit"
)
P.source("RDISP", "bonedo_55_DDJ-RX_Jogdisplay-2048x1204.jpg", title="bonedo review close-up: lit jog display in the dark")
P.source(
    "BELOW",
    "yimg_i-img1200x1200-17976632066456ilehut34.jpg",
    title="Used listing: underside of the sister unit DDJ-SX2 (nearest relative)",
)
P.source(
    "SXEND",
    "yimg_i-img1200x1200-17976632056181fqwl2534.jpg",
    title="Used listing: right end of the sister unit DDJ-SX2 (nearest relative)",
)
P.source(
    "SXREAR",
    "yimg_i-img1200x1200-17976632060997gvxssu34.jpg",
    title="Used listing: sister unit DDJ-SX2 from behind with the left end (nearest relative)",
)
SHOP = "https://instrumentalparts.com/"

# ---- drawings: one packet frame for all (x right, y from the rear wall of the case, z from the desk) -----------------------------
T = P.drawing("work/whole.json", "M9")  # both decks and the mixer, small
K = P.drawing("work/deck.json", "M10")  # left deck, large
M = P.drawing("work/mixer.json", "M12")  # mixer, large
F = P.drawing("work/front.json", "M8")
B = P.drawing("work/rear.json", "M7")

W, D = pub(664.0, "Q17"), drw(340.0, "M10", "case without cord hook and front knobs", 0.15)
H, FOOT = drw(50.1, "M8", "top face, F523 and F568", 0.15), drw(2.0, "M8", "feet below the case", 0.15)
DX = drw(431.54, "M9", "centre of the right jog minus centre of the left jog", 0.02)
WHITE, RED, BLUE, AMBER = "#e8e8e8", "#e0303c", "#4fb4ff", "#f5a21c"


def r2(*v):
    return [round(float(q), 2) for q in v]


def base(rz, up=0.0):
    """heights read with another zero"""
    return [[round(a, 2), round(b + up, 2)] for a, b in rz]


def cap_outline(half):
    """half outline [half width, height] from the bottom up -> closed outline"""
    return [[-a, b] for a, b in half] + [[a, b] for a, b in half[::-1]]


# ======================================================================================================================
# 2. every different physical piece, once
# ======================================================================================================================
STROKE = est(0.4, "tact switch under the key", 0.3)
OFF = "Unlit it is a milky blue-grey plastic body with a dark grey printed top and mid grey letters; the colour comes only from the light."
press = lambda: dict(kind="press", axis="z", travel_mm=STROKE)

# ---- case ----------------------------------------------------------------------------------------------------------------------
OUT = [
    (0, 20.7),
    (0.13, 19.87),
    (0.42, 19.08),
    (0.75, 18.34),
    (1.19, 17.66),
    (1.75, 17.07),
    (2.35, 16.5),
    (22.6, 3.6),
    (23.88, 2.95),
    (25.18, 2.47),
    (26.5, 2.17),
    (27.95, 2.0),
]
UPPER = [(0, 21.5), (0.95, 47.25), (1.2, 48.34), (1.6, 48.97), (2.15, 49.5), (2.84, 49.88), (3.94, 50.1)]
cx = lambda L: [[round(x - 332, 2), z] for x, z in L]
mir = lambda L: [(664 - x, z) for x, z in L[::-1]]
WALL = cx(OUT + mir(OUT) + mir(UPPER)[:0] + [(664 - x, z) for x, z in UPPER] + UPPER[::-1])
INNER = cx(
    [
        (1.2, 20.7),
        (3.3, 17.4),
        (23.2, 4.5),
        (28, 3.1),
        (636, 3.1),
        (640.8, 4.5),
        (660.7, 17.4),
        (662.8, 20.7),
        (662.0, 47.2),
        (660.0, 49.05),
        (4.0, 49.05),
        (2.0, 47.2),
    ]
)
OPEN = cx(
    [
        (4.74, 20.57),
        (25.1, 7.55),
        (27.96, 7.02),
        (636.04, 7.02),
        (638.9, 7.55),
        (659.26, 20.57),
        (658.46, 43.56),
        (657.9, 44.7),
        (656.69, 45.27),
        (7.31, 45.27),
        (6.1, 44.7),
        (5.54, 43.56),
    ]
)
FIELD = cx(
    [
        (6.55, 21.4),
        (26.0, 9.0),
        (28.0, 8.5),
        (636.0, 8.5),
        (638.0, 9.0),
        (657.45, 21.4),
        (656.7, 42.6),
        (655.8, 43.49),
        (8.2, 43.49),
        (7.3, 42.6),
    ]
)
DEEP = photo(1.48, "ANGLE+WIDE", "printed strip behind the edge of the frame", 0.4)
step = lambda t: [[round(p[0] + (q[0] - p[0]) * t, 2), round(p[1] + (q[1] - p[1]) * t, 2)] for p, q in zip(OPEN, FIELD)]
FRAME = []
for s_ in (1, -1):
    FRAME += [dict(pts=WALL, d=2.05, at=[0, round(s_ * 168.95, 3), 0]), dict(pts=INNER, d=2.4, at=[0, round(s_ * 166.75, 3), 0])]
for s_ in (1, -1):
    FRAME += [
        dict(pts=OPEN, d=0.98, at=[0, s_ * 170, 0], cut=True),
        dict(pts=step(0.5), d=1.96, at=[0, s_ * 170, 0], cut=True),
        dict(pts=FIELD, d=14, at=[0, s_ * 170, 0], cut=True),
    ]
FRAME += [dict(box=[3.0, 331.2, 26.0], at=[s_ * 325.5, 0, 22.0], colour="#101011") for s_ in (1, -1)]
P.part(
    "chassis_frame",
    "Plastic frame with front and rear wall",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        lip_at_front=drw(2.0, "M10", "F-lines y 337.94 to 339.95"),
        lip_at_rear=drw(2.0, "M10", "y 0 to 2.0"),
        panel_edge_top=drw(45.27, "M8", "F578"),
        panel_edge_bottom=drw(7.02, "M8", "F578"),
        panel_edge_from_end=drw(4.74, "M8", "F578"),
        panel_depth=DEEP,
        bevel_run=drw(1.65, "M8", "F578 to F593", 0.2),
        corner_cut_run=drw(27.95, "M8", "F165"),
        corner_cut_rise=drw(18.7, "M8", "F165"),
    ),
    profile=dict(
        kind="solids",
        base="the desk; x counts from the middle of the unit, y from the middle of the depth",
        c="drw",
        src="M8+M10",
        tol=0.2,
        solids=FRAME,
    ),
    look=dict(type="chassis"),
    material="ABS (the base carries the mark >ABS<)",
    colour="#141415",
    finish="fine matt texture, darker than the metal top",
    maker_part="705-SXMK3-1630",
    detail=[
        "Front and rear wall stand 2 mm in front of and behind the metal top; their upper edge is level with it.",
        "Each wall is a picture frame: a long opening with a bevel runs 5 mm in from the edge all round, the printed strip lies in it 1.5 mm deep; its lower corners are cut off like the case.",
        "Both lower ends are cut away: from 28 mm in at the bottom up to 20.7 mm high at the end.",
    ],
    refs=[
        ("M8", "outline of the front wall and of the field"),
        ("M7", "the same at the rear"),
        ("ANGLE", "front wall and seam at the right end"),
        ("S3", "item 39, chassis with front and rear panel"),
    ],
    build=[
        "Two walls from the full outline, joined by the frame that carries the metal top.",
        "Cut the opening for the printed strip into both walls, its edge bevelled at about 45 degrees.",
        "Round the outer edges of the walls by about 0.8 mm.",
    ],
    unknown=["ribs and posts inside"],
)
GRIP = [
    [-333, 115.0],
    [-330, 115.0],
    [-314, 118.6],
    [-308, 121.0],
    [-306, 126.5],
    [-306, 214.0],
    [-308, 219.3],
    [-314, 221.8],
    [-330, 225.3],
    [-333, 225.3],
]
GRIPS = (
    [dict(xy=[[k * x, round(y - 170, 2)] for x, y in GRIP], h=14.0, at=[0, 0, 0], cut=True) for k in (1, -1)]
    + [dict(xy=[[k * x, round(y - 170, 2)] for x, y in GRIP], h=1.2, at=[0, 0, 14.0], colour="#121213") for k in (1, -1)]
    + [dict(box=[1.4, 98, 9.2], at=[k * 305.4, 0.4, 5.0], colour="#121213") for k in (1, -1)]
    + [
        dict(box=[r, 86, 3.0], at=[k * x, 0, 12.0], colour="#121213")
        for k in (1, -1)
        for x, r in ((312, 1.2), (316.5, 1.2), (321, 1.2))
    ]
)
BASE = (
    OUT
    + [(664 - x, z) for x, z in OUT[::-1]]
    + [(661.0, 20.7), (659.2, 18.6), (640.2, 6.2), (636, 5.0), (28, 5.0), (23.8, 6.2), (4.8, 18.6), (3.0, 20.7)]
)
P.part(
    "bottom_case",
    "Base plate",
    "chassis",
    dict(w=W, d=drw(335.6, "S3", "rim of the base in the isometric view", 1), h=drw(18.7, "M8", "F165", 0.2)),
    dims=dict(
        rim_above_desk=drw(20.7, "M8", "upper edge of the base, 0.8 mm below the metal end", 0.2),
        floor_thickness=drw(3.0, "S3", "inner floor against the bottom in the isometric view", 0.6),
        round_bed_under_jog_dia=drw(35, "S3", "two round beds on the inside", 1),
        grip_y0=photo(115.0, "ANGLE", "upper edge of the hand grip", 2),
        grip_y1=photo(225.3, "ANGLE", "upper edge of the hand grip", 2),
        grip_reach=photo(24, "BELOW", "inner wall of the grip from the end", 3),
        screw_hole_dia=photo(7.0, "BELOW", "dark round holes", 1),
    ),
    profile=dict(
        kind="solids",
        base="the desk; x counts from the middle of the unit",
        c="drw",
        src="M8+S3",
        tol=0.3,
        solids=[dict(pts=cx(BASE), d=335.4)] + GRIPS,
    ),
    look=dict(type="chassis"),
    material="ABS",
    colour="#121213",
    finish="fine matt texture",
    maker_part="100-SX3-3158",
    detail=[
        "Flat in the middle, both ends rise at 32.5 degrees to a rim at 20.7 mm.",
        "Fits between the front and the rear wall of the frame.",
        "A hand grip is pressed into the middle of each raised end.",
        "21 screws from below, six shallow beds for the feet, a 35 mm round bed on the inside under each jog wheel.",
    ],
    refs=[
        ("S3", "item 104: the base from above with all posts, beds and grips"),
        ("M8", "its outline from the front"),
        ("ANGLE", "raised right end with the grip"),
        ("BELOW", "underside of the sister unit DDJ-SX2: same 21 holes, 6 feet and 2 grips"),
    ],
    build=[
        "Pull the U-shaped outline along the depth.",
        "Press the hand grips into the ends, three ribs along the depth on their roof.",
        "Leave 21 screw holes.",
    ],
    unknown=["label and printing on the underside: only the sister unit was seen from below"],
)
P.part(
    "top_cover",
    "Metal top cover",
    "plate",
    dict(
        w=drw(656.12, "M8", "F523, flat part between the bends", 0.15),
        d=drw(335.36, "M10", "y 2.30 to 337.66", 0.15),
        h=drw(1.0, "M8", "F523", 0.1),
    ),
    dims=dict(gap_to_frame=drw(0.28, "M10", "gap to the front and rear wall", 0.1), bend_radius=drw(3.0, "M8", "F547", 0.2)),
    look=dict(type="plate"),
    material="aluminium sheet",
    colour="#1a1a1c",
    finish="black, brushed: fine hairlines run left to right; white, grey and red printing",
    maker_part="300-SX3-2043B",
    detail=[
        "One sheet: the flat top and both ends are folded from the same piece.",
        "Every key, knob, slot and pad has its own opening.",
        "33 black cross-head screws hold it.",
    ],
    refs=[
        ("S3", "item 40, folded sheet with all openings"),
        ("M10", "outline and openings"),
        ("TOP", "brushed finish"),
        ("SLIPC", "hairlines close up"),
    ],
    build=["Flat plate 1 mm thick.", "Cut one opening for every control from assembly.json.", "Brushed texture along x."],
)
P.part(
    "end_sheet",
    "Folded end of the metal top",
    "panel",
    dict(
        w=drw(3.94, "M8", "F547", 0.1), d=drw(335.36, "M10", "as the flat part", 0.15), h=drw(28.6, "M8", "z 21.5 to 50.1", 0.15)
    ),
    profile=dict(
        kind="solids",
        base="lower edge of the sheet; x counts from the end of the case",
        c="drw",
        src="M8+M7",
        tol=0.15,
        solids=[
            dict(
                pts=[
                    [0, 0],
                    [0.95, 25.75],
                    [1.2, 26.84],
                    [1.6, 27.47],
                    [2.15, 28.0],
                    [2.84, 28.38],
                    [3.94, 28.6],
                    [3.94, 27.55],
                    [2.9, 27.3],
                    [2.3, 26.6],
                    [2.04, 25.7],
                    [1.1, 0],
                ],
                d=335.36,
            )
        ],
    ),
    look=dict(type="chassis"),
    material="aluminium sheet",
    colour="#1a1a1c",
    finish="black, brushed, the hairlines run toward the player",
    detail=["The sheet goes round a 3 mm bend and leans outward by 1 mm down to 21.5 mm above the desk."],
    refs=[
        ("M8", "cross section of the bend, F547 and F523"),
        ("M7", "the same from behind, F556"),
        ("ANGLE", "right end"),
        ("S3", "item 40"),
    ],
    build=["Pull the L-shaped outline along the depth, one for each end, the left one mirrored."],
)
as_box = lambda x, y, w, h, r: Shape(dict(x=x, y=y, w=w, h=h, corner_r=r), "M12", "drw", 0.1, "outline")
round_hole = lambda x, z, dia, n=36: [
    [x + dia / 2 * math.cos(2 * math.pi * i / n), z + dia / 2 * math.sin(2 * math.pi * i / n)] for i in range(n)
]


def box_hole(s, n=6):
    r, w, h, L = float(s.r) if "corner_r" in s.d else 0.3, float(s.w) / 2, float(s.h) / 2, []
    for cx_, cz_, a0 in ((w - r, h - r, 0), (-w + r, h - r, 90), (-w + r, -h + r, 180), (w - r, -h + r, 270)):
        L += [
            [
                float(s.x) + cx_ + r * math.cos(math.radians(a0 + 90 * i / n)),
                float(s.y) + cz_ + r * math.sin(math.radians(a0 + 90 * i / n)),
            ]
            for i in range(n + 1)
        ]
    return L


def wall_panel(id, name, D_, src, sign, holes, colour, refs, what):
    """printed strip with one hole for everything that comes through it; own axes as seen from outside: x right, y down, height out of the wall"""
    L = []
    for q in holes:
        s = D_[q] if isinstance(q, str) else None
        L.append(
            round_hole(*q)
            if s is None
            else (
                round_hole(float(s.x), float(s.y), float(s.w))
                if s.d["kind"] == "circle"
                else box_hole(s) if s.d["kind"] in ("rrect", "rect") else [list(t) for t in simplify(s.pts, 0.05)][:-1]
            )
        )
    own = lambda O: [[round(sign * (x - 332), 2), round(26.0 - z, 2)] for x, z in O]
    P.part(
        id,
        name,
        "panel",
        dict(
            w=drw(650.92, src, "field of the wall", 0.15),
            hgt=drw(34.99, src, "field of the wall", 0.15),
            protrude=est(1.0, "thin plastic sheet", 0.5),
        ),
        dims=dict(
            behind_case_edge=DEEP,
            hole_count=drw(len(L), src, "holes counted", 0),
            screw_hole_dia=photo(7.2, "FRONT+REAR", "dark round recess with the screw in it", 0.3),
        ),
        profile=dict(
            kind="solids",
            base="its back; the outer face lies 1.48 mm behind the edge of the case",
            c="drw",
            src=src,
            tol=0.15,
            solids=[dict(xy=own([[x + 332, z] for x, z in FIELD]), holes=[own(O) for O in L], h=1.0)],
        ),
        look=dict(type="panel"),
        material="printed plastic sheet (est)",
        colour=colour,
        finish="satin black with white printing",
        refs=refs,
        build=[
            "Flat sheet with the outline of the field, let into the opening of the wall.",
            "One hole for every socket, switch, cup and screw as listed.",
            what,
        ],
        unknown=["thickness; whether it is one sheet with the wall"],
    )


wall_panel(
    "front_panel",
    "Printed strip in the front wall",
    F,
    "M8",
    1,
    ["F1127", "F690", "F689", "F688", "F687", "F1186", "F1203", "F1220", "F1237", (70.5, 20.9, 7.2), (332.0, 21.2, 7.2)],
    "#141415",
    [
        ("M8", "outline, openings and words"),
        ("FRONT", "finish and printing, straight on"),
        ("RFRONT", "front of a real unit"),
        ("S3", "front panel (NSP)"),
    ],
    "White printing only.",
)
wall_panel(
    "rear_panel",
    "Printed strip in the rear wall",
    B,
    "M7",
    -1,
    [
        "F208",
        "F1608",
        "F330",
        "F568",
        "F1618",
        "F1571",
        "F1559",
        "F1547",
        "F1535",
        "F1508",
        "F1532",
        "F1527",
        "F1522",
        "F187",
        "F315",
        (332.0, 18.9, 6.0),
        (116.9, 14.8, 7.2),
        (231.2, 14.8, 7.2),
        (347.0, 14.9, 7.2),
        (461.8, 15.0, 7.2),
    ],
    "#141415",
    [
        ("M7", "outline, openings and words"),
        ("REAR", "finish and printing, straight on"),
        ("RREAR", "rear of a real unit"),
        ("S3", "rear panel (NSP)"),
    ],
    "White printing, light grey name fields with dark words.",
)
P.part(
    "fader_plate",
    "Crossfader plate",
    "plate",
    dict(w=drw(122.18, "M12", "outline", 0.1), d=drw(34.1, "M12", "outline", 0.1), h=est(1.0, "same sheet as the top", 0.3)),
    dims=dict(
        corner_r=drw(1.0, "M12", "outline", 0.2),
        opening_w=drw(122.8, "M12", "plate with the fine gap round it", 0.2),
        opening_d=drw(34.7, "M12", "plate with the fine gap round it", 0.2),
        opening_corner_r=drw(1.3, "M12", "outline", 0.3),
        slot_w=drw(52.51, "M12", "slot x 305.49 to 358.0", 0.2),
        slot_d=drw(3.0, "M12", "slot y 318.92 to 321.92", 0.1),
    ),
    profile=dict(
        kind="solids",
        base="its underside, level with the underside of the metal top",
        c="drw",
        src="M12",
        tol=0.15,
        solids=[
            dict(xy=box_hole(as_box(0, 0, 122.18, 34.1, 1.0)), holes=[box_hole(as_box(-0.255, -0.18, 52.51, 3.0, 0.3))], h=1.0)
        ],
    ),
    look=dict(type="plate"),
    material="aluminium sheet",
    colour="#1a1a1c",
    finish="black, brushed left to right like the top",
    maker_part="703-SX3-1396",
    detail=["A separate plate let into the top, held by two screws: taken off to change the crossfader."],
    refs=[
        ("M12", "outline"),
        ("S3", "item 101, board with cushion and two screws 133"),
        ("TOP", "fine dark gap round the plate"),
    ],
    build=["Rounded rectangle, level with the top, 0.3 mm gap round it.", "Cut the crossfader slot."],
    unknown=["thickness"],
)
P.part(
    "foot",
    "Foot mat",
    "foot",
    dict(
        w=drw(24.7, "M8", "front view, z 0 to 2", 0.3),
        d=drw(8.4, "S3", "item 45 in the isometric view", 0.6),
        h=FOOT,
        corner_r=drw(4.2, "S3", "both ends are half circles", 0.3),
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    maker_part="612-S1-445-HA",
    refs=[("S3", "item 45, six long pads with round ends"), ("M8", "24.7 wide, 2 high"), ("FRONT", "two feet from the front")],
    build=["Stadium shape, 2 mm high, 0.3 mm edge radius."],
)


def screw(id, name, dia, h, number, refs, **kw):
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=h),
        look=dict(type="screw", head="cross recess"),
        material="steel, black",
        colour=kw.pop("colour", "#19191a"),
        finish=kw.pop("finish", "black oxide"),
        maker_part=number,
        refs=refs,
        build=["Low round head with a cross recess."],
        **kw,
    )


screw(
    "screw_top",
    "Screw in the metal top",
    photo(5.4, "TOP", "width of the head", 0.3),
    est(0.9, "low flat head seen on the close-up", 0.4),
    "602-HP1010K-182-HA",
    [("S3", "item 135"), ("SLIPC", "one screw close up"), ("TOP", "all places")],
)
screw(
    "screw_wall",
    "Screw in the front and rear wall",
    photo(5.4, "FRONT+REAR", "width of the head", 0.4),
    est(0.9, "low head", 0.4),
    "602-MP3-324-HA",
    [("S3", "item 136"), ("FRONT", "two screws in the front wall"), ("REAR", "screws in the rear wall")],
)
screw(
    "screw_plate",
    "Screw in the crossfader plate",
    photo(5.4, "TOP", "width of the head", 0.4),
    est(0.9, "as the screws in the top", 0.4),
    "602-CTF3010-698B-HA",
    [("S3", "item 133"), ("TOP", "two screws in the plate")],
)
screw(
    "screw_bottom",
    "Screw in the base",
    est(5.6, "usual pan head of a 3 mm self-cutting screw", 0.5),
    est(2.0, "usual head height", 0.5),
    "602-PTP3012-571-HA",
    [("S3", "item 122 and the 21 posts it goes into"), ("S4", "parts list")],
)

# ---- jog wheel -----------------------------------------------------------------------------------------------------------------
JX, JY = K["F266"].x, K["F266"].y
P.part(
    "jog_ring",
    "Ring round the jog wheel",
    "ring",
    dict(dia=drw(156.44, "M10", "outer edge", 0.1), h=drw(1.39, "M8", "z 50.66 to 51.49", 0.15)),
    dims=dict(
        hole_in_top_dia=est(152.0, "the ring covers the edge of the opening; it is cut by the jog wheel", 1.5),
        inner_dia=drw(151.0, "M10", "circles 151.13 and 150.9", 0.15),
        top_outer_dia=drw(153.13, "M10", "upper edge of the bevel", 0.1),
        foot_dia=drw(157.53, "M10", "outermost circle", 0.1),
    ),
    profile=dict(
        kind="revolve",
        rz=[[75.5, 0], [78.22, 0], [78.1, 0.56], [76.57, 1.39], [75.57, 1.39], [75.5, 1.2], [75.5, 0]],
        base="top face",
        c="drw",
        src="M8+M10",
        tol=0.15,
    ),
    look=dict(type="ring"),
    material="plastic, bright plated",
    colour="#c4c6c9",
    finish="mirror chrome bevel, thin black gap to the wheel",
    maker_part="100-S1-3001-HA",
    refs=[("S3", "item 76"), ("M10", "circles 157.53 to 150.9"), ("M8", "side view"), ("JOGC", "ring close up")],
    build=["Revolve the profile.", "Press it round the opening, 1.4 mm proud."],
)
RIM = [
    [60.0, 0.9],
    [74.29, 1.4],
    [74.29, 1.9],
    [74.18, 2.9],
    [73.9, 3.4],
    [72.94, 4.9],
    [71.0, 7.9],
    [69.67, 9.9],
    [68.32, 11.9],
    [66.94, 13.9],
    [66.6, 14.38],
    [65.6, 14.89],
    [63.3, 14.89],
    [63.1, 14.6],
    [60.0, 14.6],
]
P.part(
    "jog_rim",
    "Jog wheel body with finger scoops",
    "jog",
    dict(
        dia=drw(148.58, "M8+M10", "widest line of the side view", 0.15),
        top_dia=drw(133.2, "M10", "F262", 0.1),
        h=drw(14.89, "M8", "z 64.99", 0.15),
        recess_dia=drw(151.0, "M10", "inner edge of the ring", 0.15),
        hub_dia=drw(59.66, "M10", "display window", 0.1),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_large scalloped",
        top_finish="metal",
        top_color="#8f9194",
        rim_color="#141415",
        hub_color="#050505",
        scallops=23,
        scallop_len_mm=14.4,
    ),
    dims=dict(
        opening_dia=est(152.0, "the ring covers the edge of the opening", 1.5),
        scallop_count=drw(23, "M10", "middle lines every 15.65 degrees", 0),
        scallop_pitch_deg=drw(15.652, "M10", "360 / 23", 0.01),
        first_scallop_deg=drw(0, "M10", "one scoop points straight to the rear edge", 0.1),
        scallop_width_bottom=drw(14.4, "M10", "+-5.56 degrees at radius 74.25", 0.15),
        scallop_width_top=drw(6.7, "M10", "+-2.83 degrees at radius 67.9", 0.15),
        scallop_z0=drw(1.4, "M8", "lower end", 0.2),
        scallop_z1=drw(12.66, "M8", "z 62.76, upper end", 0.2),
        rim_land_outer=drw(65.62, "M10", "F263 radius", 0.1),
        rim_land_inner=drw(63.3, "M10", "F265 radius", 0.1),
    ),
    profile=dict(kind="revolve", rz=RIM + [RIM[0]], base="top face", c="drw", src="M8+M10", tol=0.2),
    material="plastic with a rubber-like coat (est)",
    colour="#141415",
    finish="satin black",
    maker_part="703-SX3-1383",
    detail=[
        "The side leans in from 148.6 mm at the bottom to 133.2 mm at the top edge.",
        "23 finger scoops, each wide at the bottom and narrow with a flat end at the top.",
        "A narrow flat land 2.3 mm wide runs round the metal plate.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.4, "touch top moves slightly", 0.4)),
    refs=[
        ("S3", "item 29, wheel and shaft"),
        ("M8", "side view"),
        ("M10", "plan with the scoops"),
        ("JOGC", "wheel from above"),
        ("ANGLE", "side at an angle"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 23 scoops every 15.65 degrees, the first one toward the rear edge.",
        "Lay the metal plate into the top.",
    ],
    unknown=["exact depth of a scoop"],
)
P.part(
    "jog_plate",
    "Jog wheel, metal top plate",
    "jog",
    dict(dia=drw(126.1, "M10", "F274", 0.1), h=est(1.0, "plate glued on with thin adhesive", 0.5)),
    dims=dict(hole_dia=drw(59.66, "M10", "display window", 0.1)),
    profile=dict(
        kind="revolve",
        rz=[[29.9, 0], [63.05, 0], [63.05, 1.0], [29.9, 1.0], [29.9, 0]],
        base="its own underside",
        c="drw",
        src="M10",
        tol=0.15,
    ),
    look=dict(type="jog_plate"),
    material="aluminium",
    colour="#8f9194",
    finish="spun: circular hairlines with bright fan-shaped highlights",
    refs=[("S3", "Wheel plate (NSP) with its adhesive"), ("M10", "both edges"), ("JOGC", "spun finish"), ("TOP", "highlights")],
    build=["Flat ring with a circular anisotropic finish."],
    unknown=["thickness"],
)
P.part(
    "jog_display",
    "Jog display window",
    "display",
    dict(dia=drw(59.06, "M10", "inner circle", 0.1), h=est(1.0, "clear lens over the LED ring", 0.5)),
    dims=dict(
        frame_dia=drw(59.66, "M10", "outer circle", 0.1),
        arcs_inner_r=drw(7.0, "M10", "12 arcs", 0.5),
        arcs_outer_r=drw(9.75, "M10", "12 arcs", 0.75),
        tick_r=drw(12.5, "M10", "96 red ticks in four groups", 0.75),
        bar_r0=drw(15.9, "M10", "36 bars", 0.1),
        bar_r1=drw(19.3, "M10", "36 bars", 0.1),
        block_r0=drw(19.7, "M10", "first row of 72 blocks", 0.1),
        block_r1=drw(23.1, "M10", "second row of 72 blocks", 0.1),
    ),
    look=dict(type="display", style="round led", bg="#050505"),
    light=dict(colour="white bars and blocks, red ticks", where="behind the black print"),
    material="clear acrylic over a black mask",
    colour="#050505",
    finish="gloss",
    maker_part="100-SX3-2985, 704-S1MK2-A961",
    detail=[
        "White: 36 bars and 144 small blocks form the running ring; red: 96 ticks in four groups of 24; two inner rings of 12 arcs stay dark grey."
    ],
    refs=[("S3", "items 97 and 27: lens, diffuser, LED board"), ("M10", "the whole pattern"), ("JOGC", "lit display close up")],
    build=["Black disc under a clear lens.", "Emissive pattern from the printing list."],
    unknown=["how far the lens lies below the plate"],
)

# ---- knobs ---------------------------------------------------------------------------------------------------------------------
turn = lambda a=300: dict(
    kind="rotate", axis="z", range_deg=drw(a, "M12", "two end lines at 150 degrees left and right of the middle", 3)
)
SHAFT = "push fit on a 6 mm shaft (est)"


def flutes(z0, floor0, z1, floor1, rc, n=12, up=0.0):
    """n round grooves; floor = distance of the deepest line of the groove from the middle at two heights; rc = radius of the groove"""
    lean, L = (floor1 - floor0) / (z1 - z0), []
    for i in range(n):
        a = math.radians(360 * i / n)
        s, c = math.sin(a), math.cos(a)
        L.append(
            dict(
                cyl=[round(2 * rc, 2), round((z1 - z0) + up, 2)],
                at=[round((floor0 + rc) * s, 3), round(-(floor0 + rc) * c, 3), z0],
                axis=[round(lean * s, 4), round(-lean * c, 4), 1],
                cut=True,
            )
        )
    return L


def pointer(w, line, rise=0.45, colour="#f2f2f2"):
    """white bar that follows the outline [[radius, height], ...] from the foot over the edge to the middle of the top"""
    out = [[-(r + 0.12), z] for r, z in line] + [[-(line[-1][0] - 0.5), line[-1][1] + rise], [0.4, line[-1][1] + rise]]
    back = [[0.4, line[-1][1] - 0.4], [-(line[-1][0] - 0.8), line[-1][1] - 0.4]] + [[-(r - 0.7), z] for r, z in line[-2::-1]]
    return dict(pts=[[round(a, 2), round(b, 2)] for a, b in out + back], d=w, turn=90, colour=colour)


def knob_solids(rz, grooves, line=None):
    L = [dict(rz=[[0, rz[0][1]]] + rz + [[0, rz[-1][1]]], colour=None)] + grooves + ([pointer(1.2, line)] if line else [])
    del L[0]["colour"]
    return L


FXR = base([[8.0, 1.19], [7.97, 2.41], [6.75, 2.99], [6.64, 4.13], [6.47, 5.2], [5.97, 12.2], [5.64, 19.38], [5.09, 19.89]], -0.1)
FXG = flutes(4.0, 6.24, 19.3, 5.36, 2.2, up=1.2)
P.part(
    "fx_knob",
    "Tall knob (effect level)",
    "knob",
    dict(
        dia=drw(13.28, "M8", "body above the foot ring", 0.1),
        skirt_dia=drw(16.0, "M10", "foot ring", 0.1),
        h=drw(19.79, "M8", "z 69.89", 0.15),
        top_dia=drw(10.18, "M8", "flat top", 0.1),
    ),
    look=dict(type="knob", style="knob_pointer fluted tall", cap_color="#111113", body_color="#0d0d0e", ribs=12),
    dims=dict(
        opening_dia=est(9.0, "nut and shaft under the knob", 2),
        pointer_w=drw(1.2, "M10", "pointer", 0.1),
        pointer_len=drw(8.0, "M10", "pointer", 0.3),
        pointer_rises_above_cap=drw(0.5, "M8", "z 70.39", 0.1),
        flute_pitch_deg=drw(30, "M10", "12 flutes", 0.5),
        flute_depth=drw(0.32, "M10", "lower ends r 6.24 to 6.56", 0.1),
        flute_width=drw(2.05, "M8", "width in the side view", 0.1),
        flute_z0=drw(4.0, "M8", "round lower end", 0.15),
    ),
    profile=dict(
        kind="solids",
        base="top face; the foot ring starts 1.1 mm above it",
        c="drw",
        src="M8+M10",
        tol=0.2,
        solids=knob_solids(FXR, FXG, [[6.54, 4.2], [5.87, 12.1], [5.54, 19.28]]),
    ),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black, white pointer",
    maker_part="100-S1-3006-HA",
    detail=[
        "12 round flutes from the foot ring up to the top edge.",
        "The white pointer runs from the middle of the top over the edge and down the whole side.",
        "Three quarters taller than the other knobs: it sets the overall height of the unit.",
    ],
    motion=turn(),
    mount=SHAFT,
    refs=[
        ("M8", "side view of the row at the rear"),
        ("M10", "plan with 12 flutes"),
        ("FXC", "three knobs close up"),
        ("S3", "item 58"),
    ],
    build=["Revolve the profile.", "Cut 12 flutes at 30 degree steps.", "Add the pointer."],
    unknown=["shaft bore"],
)
P.part(
    "fx_encoder",
    "Tall knob without pointer (BEAT / RELEASE FX)",
    "encoder",
    dict(
        dia=drw(13.28, "M8", "body", 0.1),
        skirt_dia=drw(16.0, "M10", "foot ring", 0.1),
        h=drw(19.79, "M8", "z 69.89", 0.15),
        top_dia=drw(10.18, "M8", "flat top", 0.1),
    ),
    look=dict(type="encoder", style="encoder_tall fluted", cap_color="#111113", body_color="#0d0d0e", ribs=12),
    dims=dict(opening_dia=est(9.0, "nut and shaft under the knob", 2), flute_pitch_deg=drw(30, "M10", "12 flutes", 0.5)),
    profile=dict(kind="solids", base="top face", c="drw", src="M8+M10", tol=0.2, solids=knob_solids(FXR, FXG)),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black, no pointer",
    maker_part="100-S1-3007-HA",
    same_as="fx_knob without the white pointer",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)),
    refs=[("M8", "side view"), ("M10", "plan without pointer"), ("S3", "item 59"), ("TOP", "fourth knob of each row")],
    build=["As fx_knob, without pointer."],
    unknown=["detents per turn"],
)
KNR = [
    [8.0, 1.3],
    [7.97, 2.3],
    [6.92, 2.75],
    [6.64, 4.9],
    [6.40, 7.9],
    [6.26, 9.9],
    [6.13, 11.9],
    [6.02, 13.9],
    [5.94, 15.5],
    [5.4, 16.1],
]
KNG = flutes(4.0, 6.40, 15.5, 5.67, 1.79, up=1.2)
P.part(
    "knob",
    "Rotary knob (TRIM, HI, MID, LOW, levels)",
    "knob",
    dict(
        dia=drw(13.84, "M8", "body above the foot ring", 0.1),
        skirt_dia=drw(16.0, "M12", "foot ring", 0.1),
        h=drw(16.1, "M8", "top edge", 0.15),
        top_dia=drw(10.8, "M8", "flat top", 0.1),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#111113", body_color="#0d0d0e", ribs=12),
    dims=dict(
        opening_dia=est(9.0, "nut and shaft under the knob", 2),
        pointer_w=drw(1.2, "M12", "pointer", 0.1),
        pointer_len=drw(8.2, "M12", "pointer", 0.3),
        pointer_rises_above_cap=drw(0.5, "M8", "pointer above the top", 0.1),
        flute_pitch_deg=drw(30, "M12", "12 flutes", 0.5),
        flute_depth=drw(0.38, "M12", "lower ends r 6.40 to 6.80", 0.1),
        flute_width=drw(2.04, "M12", "lower ends", 0.1),
    ),
    profile=dict(
        kind="solids",
        base="top face; the foot ring starts 1.3 mm above it",
        c="drw",
        src="M8+M12",
        tol=0.2,
        solids=knob_solids(KNR, KNG, [[6.7, 4.4], [6.13, 11.9], [5.94, 15.4], [5.4, 16.1]]),
    ),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black, white pointer",
    maker_part="100-S1-3008-HA",
    detail=[
        "12 round flutes.",
        "White pointer over the top and down the side.",
        "The same knob sits on the three front controls.",
    ],
    motion=turn(),
    mount=SHAFT,
    refs=[("M8", "side view"), ("M12", "plan with flutes and pointer"), ("ANGLE", "four rows at an angle"), ("S3", "item 60")],
    build=["Revolve the profile.", "Cut 12 flutes at 30 degree steps.", "Add the pointer."],
    unknown=["shaft bore"],
)
P.part(
    "knob_filter",
    "COLOR knob",
    "knob",
    dict(
        dia=drw(14.14, "M8", "lowest visible part", 0.1),
        skirt_dia=drw(16.0, "M12", "foot ring", 0.2),
        h=drw(19.79, "M8", "top edge", 0.15),
        top_dia=drw(10.18, "M8", "flat top", 0.1),
    ),
    look=dict(type="knob", style="knob_pointer fluted metal", cap_color="#b9bbbe", body_color="#a7a9ac", ribs=12),
    dims=dict(
        opening_dia=est(9.0, "nut and shaft under the knob", 2),
        pointer_w=drw(1.2, "M8", "pointer", 0.1),
        pointer_len=drw(8.2, "M12", "pointer", 0.3),
        pointer_rises_above_cap=drw(0.5, "M8", "pointer above the top", 0.1),
        flute_pitch_deg=drw(30, "M12", "12 flutes", 0.5),
        flute_top=drw(16.6, "M8", "flutes end as arches", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="M8+M12",
        tol=0.25,
        solids=knob_solids(
            [[8.0, 1.3], [7.97, 2.3], [7.07, 2.74], [6.40, 16.64], [5.71, 17.33], [5.63, 19.28], [5.09, 19.79]],
            flutes(4.0, 6.65, 16.6, 6.06, 1.79),
            [[7.0, 4.0], [6.45, 16.5], [5.75, 17.3], [5.63, 19.2]],
        ),
    ),
    material="plastic, silver paint",
    colour="#a7a9ac",
    finish="satin silver, white pointer",
    maker_part="100-SX3-3009",
    detail=[
        "A step at 16.6 mm: the fluted lower part ends in arches, a narrower smooth neck carries the top.",
        "White pointer over the top and down the side.",
    ],
    motion=turn(),
    mount=SHAFT,
    refs=[("M8", "side view"), ("M12", "plan"), ("CFXC", "two silver knobs close up"), ("S3", "item 61")],
    build=["Revolve the profile.", "Cut 12 flutes that end at 16.6 mm.", "Add the pointer."],
    unknown=["shaft bore"],
)
P.part(
    "browse_knob",
    "Rotary selector",
    "encoder",
    dict(
        dia=drw(18.84, "M8", "widest", 0.1),
        h=drw(13.99, "M8", "middle of the crown", 0.15),
        ring_dia=drw(23.96, "M12", "F3947", 0.1),
    ),
    look=dict(type="encoder", style="encoder_large fluted", cap_color="#1b1b1d", ribs=12),
    dims=dict(
        opening_dia=drw(20.82, "M12", "F3987", 0.1),
        base_ring_dia=drw(23.96, "M12", "F3947", 0.1),
        top_dia=drw(17.6, "M8", "edge of the crown", 0.1),
        cap_flat_dia=drw(15.02, "M12", "F3986", 0.1),
        rib_count=drw(12, "M12", "12 ribs", 0),
    ),
    profile=dict(
        kind="revolve",
        rz=[[9.42, 0.04], [9.05, 12.6], [8.8, 13.0], [6.5, 13.55], [3.0, 13.9], [0.1, 13.99]],
        base="top face",
        c="drw",
        src="M8",
        tol=0.15,
    ),
    material="plastic",
    colour="#101012",
    finish="satin black, crown with fine circular lines",
    maker_part="100-S1-3010-HA",
    detail=["12 flat ribs, the flutes between them are open at the top."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)),
    refs=[
        ("M8", "side view behind the mixer"),
        ("M12", "plan with the ribs"),
        ("S3", "item 62"),
        ("ANGLE", "knob between the LOAD keys"),
    ],
    build=["Revolve the profile.", "Cut 12 flutes.", "Dished ring round it."],
    unknown=["detents per turn"],
)

# ---- keys: a frosted light body with a black printed top ---------------------------------------------------------------------------
KTOP = drw(1.38, "M8", "key tops z 51.48", 0.15)


def lit(w, d, r, top, bevel, tw, td, colour, glow=0.6, tr=0.5):
    """milky light body with straight sides and a small sloped edge; black print on the flat top"""
    w, d, top = float(w), float(d), float(top)
    return dict(
        kind="solids",
        base="top face",
        solids=[
            dict(
                inset=[[0, -1.5], [0, round(top - bevel, 2)], [round(bevel * 0.75, 2), top]],
                w=w,
                d=d,
                r=r,
                colour=colour,
                glow=glow,
            ),
            dict(box=[tw, td, 0.06], r=tr, at=[0, 0, round(top - 0.03, 2)], colour="#0d0d0f"),
        ],
    )


def key(id, name, D_, hole, body, top, style, light, number, refs, bevel=0.4, off=OFF, src="M8+TOP", joint=False, **kw):
    """hole = drawn opening (outer line), body = drawn inner line: the edge of the black print on the top"""
    a, b = D_[hole], D_[body]
    w, d = kw.pop("w", a.w - 0.4), kw.pop("d", a.h - 0.4)
    corner = a.r if "corner_r" in a.d else drw(0.5, "M12", "small round corners", 0.2)
    cut = {("joint_" if joint else "opening_") + k: v for k, v in (("w", a.w), ("d", a.h), ("corner_r", corner))}
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=top, corner_r=drw(0.6, "M12", "small round corners", 0.3)),
        dims=dict(
            cut,
            top_print_w=b.w,
            top_print_d=b.h,
            bevel_h=photo(bevel, "RCFX+RLOOP", "sloped edge round the top", 0.2),
            **kw.pop("dims", {}),
        ),
        profile=dict(
            lit(w, d, 0.6, top, bevel, float(b.w), float(b.h), light or "#d9dbde", glow=0.7 if light else 0),
            c="photo",
            src=src,
            tol=0.3,
        ),
        look=dict(
            dict(type="button", style=style),
            hole=dict(w=plain(a.w), d=plain(a.h)),
            **({"light": light} if light else {}),
            **kw.pop("look", {}),
        ),
        colour=kw.pop("colour", "milky white body, #0d0d0f top"),
        finish=kw.pop("finish", "satin black print on the top, frosted sides"),
        material=kw.pop("material", "frosted plastic with a printed top"),
        motion=press(),
        refs=refs,
        maker_part=number,
        light=dict(colour=light, where="sides, the narrow edge round the print and the letters") if light else None,
        detail=kw.pop("detail", []) + ([off] if light else []),
        build=[
            "Rounded box with straight sides, a small sloped edge round the flat top.",
            "Black film on the top that leaves a narrow light edge; the letters stay open and glow.",
        ]
        + kw.pop("build", []),
        **kw,
    )


key(
    "key_fx",
    "Effect ON key",
    K,
    "F2606",
    "F2607",
    KTOP,
    "framed",
    BLUE,
    "100-S1-2993-HA",
    [("M13", "plan"), ("FXC", "three keys close up"), ("S3", "item 48"), ("ANGLE", "side of the keys")],
)
key(
    "key_beat",
    "BEAT ◄ ► key",
    K,
    "F2594",
    "F2595",
    KTOP,
    "framed",
    BLUE,
    "100-S1C-2994-HA",
    [("M13", "plan"), ("FXC", "pair of keys"), ("S3", "item 70")],
    detail=["Two keys stand on both sides of a lower black bridge."],
    joint=True,
)
key(
    "key_load",
    "LOAD key",
    M,
    "F3396",
    "F3397",
    KTOP,
    "framed",
    BLUE,
    "100-S1D-2993-HA",
    [("M12", "plan"), ("S3", "item 71"), ("ANGLE", "four keys at the rear")],
)
key(
    "key_fx_assign",
    "FX 1 / FX 2 assign key",
    M,
    "F3405",
    "F3406",
    KTOP,
    "framed",
    BLUE,
    "100-S1-2994-HA",
    [("M12", "plan"), ("S3", "item 49"), ("ANGLE", "eight keys")],
)
key(
    "key_sfx",
    "SOUND COLOR FX key",
    M,
    "F6357",
    "F6358",
    KTOP,
    "framed",
    BLUE,
    "100-SX3-3257, 100-SX3A-3258, 100-SX3A-3259",
    [("M12", "plan"), ("CFXC", "four keys close up"), ("S3", "items 108, 111, 112")],
    detail=["Four keys of the same size with their names on them: NOISE, CRUSH, PITCH, FILTER."],
)
key(
    "key_cue_ch",
    "Channel CUE key",
    M,
    "F3457",
    "F3458",
    KTOP,
    "framed",
    AMBER,
    "100-S1B-2993-HA",
    [("M12", "plan"), ("S3", "item 66"), ("ANGLE", "four amber keys")],
)
key(
    "key_cue_master",
    "MASTER CUE key",
    M,
    "F3506",
    "F3507",
    KTOP,
    "framed",
    AMBER,
    "100-SX3-2993",
    [("M12", "plan"), ("CFXC", "key close up"), ("S3", "item 69")],
)
key(
    "key_mode",
    "Pad mode key",
    K,
    "F1529",
    "F1530",
    KTOP,
    "framed",
    BLUE,
    "100-SX3-3156, 100-SX2-3156",
    [("M10", "plan"), ("PADC", "keys above the pads"), ("S3", "items 103 and 74")],
)
key(
    "key_autoloop",
    "AUTO BEAT LOOP key",
    K,
    "F1762",
    "F1763",
    KTOP,
    "framed",
    AMBER,
    "100-SX3A-2993",
    [("M10", "plan"), ("S3", "item 72"), ("ANGLE", "amber key at the right deck")],
)
key(
    "key_loop",
    "Loop 1/2X and 2X key",
    K,
    "F1784",
    "F1785",
    KTOP,
    "framed",
    AMBER,
    "100-S1B-2994-HA",
    [("M10", "plan"), ("S3", "item 67"), ("ANGLE", "amber keys at the right deck")],
    joint=True,
)
key(
    "key_inout",
    "Loop IN and OUT key",
    K,
    "F1794",
    "F1795",
    KTOP,
    "framed",
    AMBER,
    "100-S1A-2994-HA",
    [("M10", "plan"), ("S3", "item 64"), ("ANGLE", "amber keys at the right deck")],
    joint=True,
)

BLK, KT = "#1b1b1c", float(KTOP)
R_ = lambda v: round(float(v), 2)
ph = lambda v, how, tol=0.2, src="TOP": photo(v, src, how, tol)


def black_key(id, name, w, d, hole, top_w, top_d, marks, number, refs, h=KTOP, r=0.6, light=None, own="opening_", **kw):
    """black moulded key with a flat top and sloped edges; marks = small lit or printed fields on the top; own = what the drawn hole is"""
    w, d = float(w), float(d)
    a, b = (w - float(top_w)) / 2, (d - float(top_d)) / 2
    h_ = float(h)
    P.part(
        id,
        name,
        "button",
        dict(w=ph(w, "black body", 0.3), d=ph(d, "black body", 0.3), h=h, corner_r=drw(r, "M10", "corner", 0.3)),
        dims=dict(
            {own + k: v for k, v in (("w", hole.w), ("d", hole.h), ("corner_r", hole.r))},
            top_w=top_w,
            top_d=top_d,
            **kw.pop("dims", {}),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="photo",
            src="TOP+RJOG",
            tol=0.3,
            solids=[
                dict(
                    inset=[
                        [0, -1.2],
                        [0, round(h_ - 0.75, 2)],
                        [round(min(a, b) * 0.7, 2), round(h_ - 0.15, 2)],
                        [round(min(a, b), 2), h_],
                    ],
                    w=w,
                    d=d,
                    r=r,
                    colour=BLK,
                )
            ]
            + marks,
        ),
        look=dict(
            dict(type="button", style=kw.pop("style", "rubber"), cap_color=BLK, hole=dict(w=plain(hole.w), d=plain(hole.h))),
            **({"light": light} if light else {}),
        ),
        material=kw.pop("material", "black plastic"),
        colour=BLK,
        finish=kw.pop("finish", "satin black"),
        motion=press(),
        light=dict(colour=light, where=kw.pop("where", "mark on the top")) if light else None,
        maker_part=number,
        refs=refs,
        build=["Rounded box, upper edges sloped."] + kw.pop("build", []),
        **kw,
    )


# ---- black keys that stand straight in the metal top ----------------------------------------------------------------------------------
hole_ = lambda s, r=0.5: Shape(
    dict(w=float(s.w), h=float(s.h), corner_r=float(s.r) if "corner_r" in s.d else r), s.src, s.tag, s.tol, s.name
)
black_key(
    "key_panel",
    "Small rectangular key (FX PANEL, ADJUST, SLIDE)",
    11.4,
    6.25,
    hole_(K["F464"], 0.9),
    drw(10.62, "M10", "F465", 0.1),
    drw(5.43, "M10", "F465", 0.1),
    [],
    "100-SX-2989S-HA",
    [
        ("M10", "plan"),
        ("S3", "item 73"),
        ("TOP", "three keys on the left deck, two on the right one"),
        ("RJOG", "ADJUST and SLIDE of a real unit"),
    ],
    detail=["No print and no light on the key itself; the word stands above it."],
)
black_key(
    "key_back",
    "BACK / TAG TRACK key",
    14.1,
    6.4,
    hole_(M["F3908"]),
    drw(13.32, "M12", "F3909", 0.1),
    drw(5.67, "M12", "F3909", 0.1),
    [],
    "100-S1-2992S-HA",
    [("M12", "plan"), ("S3", "item 47"), ("TOP", "both keys")],
    detail=["No print and no light on the key itself; the word stands above it."],
)
black_key(
    "key_sampler",
    "SAMPLER SYNC / CUE key",
    10.3,
    6.5,
    hole_(M["F3923"]),
    drw(9.95, "M12", "F3924", 0.1),
    drw(5.72, "M12", "F3924", 0.1),
    [],
    "100-SX3-3258, 100-SX3-3259",
    [("M12", "plan"), ("S3", "items 109 and 110"), ("RCFX", "both keys close up, SYNC lit"), ("RSAMP", "both keys at an angle")],
    material="smoked black plastic, light only through the letters",
    light=RED,
    where="only the letters: SYNC red, CUE amber",
    detail=["Off, the letters are mid grey."],
    build=["Letters let into the top, they glow."],
)
TRI = lambda s: [
    dict(xy=[[s * 1.3, 0], [-s * 1.2, -0.95], [-s * 1.2, 0.95]], h=0.06, at=[0, 0, KT - 0.02], colour="#ff5a50", glow=1.0)
]
PAR = [("M10", "plan"), ("S3", "item 107"), ("TOP", "both keys lit"), ("ANGLE", "keys at the right deck")]
black_key(
    "key_param",
    "PARAMETER ◄ key",
    10.14,
    6.5,
    hole_(K["F1804"]),
    drw(9.49, "M10", "F1805", 0.1),
    drw(5.56, "M10", "F1805", 0.1),
    TRI(-1),
    "100-SX3-3255",
    PAR,
    own="joint_",
    light=RED,
    where="only the triangle",
    dims=dict(mark_w=ph(2.5, "red triangle", 0.15), mark_d=ph(1.9, "red triangle", 0.15)),
    detail=["Two keys stand on both sides of a lower black bridge.", "Off, the triangle is mid grey."],
    build=["Triangular window in the top."],
)
black_key(
    "key_param_right",
    "PARAMETER ► key",
    10.14,
    6.5,
    hole_(K["F1806"]),
    drw(9.49, "M10", "F1805", 0.1),
    drw(5.56, "M10", "F1805", 0.1),
    TRI(1),
    "100-SX3-3255",
    PAR,
    own="joint_",
    light=RED,
    where="only the triangle",
    dims=dict(mark_w=ph(2.5, "red triangle", 0.15), mark_d=ph(1.9, "red triangle", 0.15)),
    same_as="key_param with the triangle the other way round",
    build=["Triangular window in the top."],
)

# ---- framed keys that stand in a well ----------------------------------------------------------------------------------------------
black_key(
    "key_shift",
    "SHIFT key",
    12.1,
    6.7,
    K["F1331"],
    drw(11.48, "M10", "F1332", 0.1),
    drw(5.87, "M10", "F1332", 0.1),
    [dict(box=[9.31, 3.19, 0.06], r=0.17, at=[0, -0.35, KT - 0.04], colour="#d6d7d8")],
    "100-S1-2989-HA",
    [("M10", "plan"), ("RJOG", "key in its well, lights off"), ("S3", "item 92"), ("TOP", "white field with the word")],
    dims=dict(label_w=drw(9.31, "M10", "F1334", 0.1), label_d=drw(3.19, "M10", "F1334", 0.1)),
    detail=["A light grey field 9.3 x 3.2 mm with the dark word SHIFT is printed on the top."],
    build=["Print the light field and the word on the top."],
    own="hole_in_well_",
)
black_key(
    "key_slip_reverse",
    "SLIP REVERSE / MASTER TEMPO key",
    12.1,
    7.0,
    K["F1264"],
    drw(11.4, "M10", "F1265", 0.1),
    drw(6.15, "M10", "F1265", 0.1),
    [dict(box=[4.9, 1.0, 0.06], r=0.5, at=[0, 0, KT - 0.04], colour="#ff5a50", glow=1.0)],
    "100-SX3-3254",
    [
        ("M10", "plan"),
        ("TOP", "both keys with a red bar"),
        ("S3", "item 106"),
        ("RJOG", "MASTER TEMPO key in its well, light off"),
    ],
    light=RED,
    where="bar in the middle of the top",
    dims=dict(bar_w=ph(4.9, "red bar", 0.2), bar_d=ph(1.0, "red bar", 0.15)),
    detail=["Only a bar 4.9 x 1.0 mm in the middle of the top glows red; off, it is dark grey."],
    build=["Red light bar let into the top."],
    own="hole_in_well_",
)


def well(id, name, a, b, floor_w, floor_d, refs, depth=2.0):
    o, i = K[a], K[b]
    w, d = float(o.w), float(o.h)
    sx, sy = (w - 1.3 - float(floor_w)) / 2, (d - 1.3 - float(floor_d)) / 2
    P.part(
        id,
        name,
        "bezel",
        dict(w=o.w, d=o.h, h=ph(depth, "depth of the floor beside the key", 0.7, "RJOG+ANGLE")),
        dims=dict(
            opening_w=o.w,
            opening_d=o.h,
            opening_corner_r=o.r,
            rim_w=drw(0.67, "M10", f"{a} to {b}", 0.1),
            floor_w=floor_w,
            floor_d=floor_d,
        ),
        profile=dict(
            kind="solids",
            base="top face; the piece hangs below it",
            c="photo",
            src="TOP+RJOG",
            tol=0.4,
            solids=[
                dict(inset=[[0, -depth - 0.8], [0, -0.1], [0.12, 0.05]], w=w, d=d, r=2.05, colour="#1d1d1e"),
                dict(inset=[[R_(min(sx, sy)), -depth], [0.1, -0.1], [0, 0.1]], w=R_(w - 1.3), d=R_(d - 1.3), r=1.45, cut=True),
            ],
        ),
        look=dict(type="bezel"),
        material="ABS, part of the plastic frame below the metal top",
        colour="#1d1d1e",
        finish="satin black, the slopes catch the light",
        maker_part="705-SXMK3-1630",
        refs=refs,
        build=[
            "Tray with sloped walls let into the opening of the metal top, upper edge level with it.",
            "The key comes through a hole in its floor.",
        ],
        unknown=["true depth"],
    )


well(
    "well_shift",
    "Well of the SHIFT key",
    "F1341",
    "F1340",
    ph(16.9, "flat floor", 0.4),
    ph(8.6, "flat floor", 0.4),
    [("M10", "two outlines"), ("RJOG", "well with the black key"), ("TOP", "both decks")],
)
well(
    "well_slip",
    "Well of the SLIP REVERSE key",
    "F1268",
    "F1267",
    ph(17.2, "flat floor", 0.4),
    ph(8.9, "flat floor", 0.4),
    [("M10", "two outlines"), ("TOP", "light floor inside a black slope"), ("ANGLE", "well at the right deck")],
)
well(
    "well_tempo",
    "Well of the MASTER TEMPO key",
    "F1962",
    "F1960",
    ph(17.2, "flat floor", 0.4),
    ph(8.9, "flat floor", 0.4),
    [("M10", "two outlines"), ("TOP", "both decks"), ("RJOG", "well at the end of the needle strip")],
)

SQ = [
    ("M10", "plan with its printed frame"),
    ("RSEQ", "both keys close up, lights off"),
    ("RLOOP", "both keys at an angle"),
    ("S3", "item 75"),
    ("TOP", "both keys lit"),
]
HOLE_SQ = Shape(dict(w=11.1, h=9.5, corner_r=1.0), "TOP", "photo", 0.3, "black gap round the key")
black_key(
    "key_overdub",
    "OVERDUB key",
    10.2,
    8.7,
    HOLE_SQ,
    ph(9.2, "flat top", 0.3),
    ph(7.6, "flat top", 0.3),
    [dict(cyl=[3.3, 0.06], at=[0, 0, KT + 0.16], colour="#ff5248", glow=1.0)],
    "100-SX3-3256",
    SQ,
    h=photo(1.6, "RSEQ+ANGLE", "top above the panel", 0.4),
    light=RED,
    where="round dot",
    dims=dict(dot_dia=ph(3.3, "red dot", 0.15)),
    detail=["A red printed frame runs round the opening.", "Off, the dot is light grey."],
    build=["Round window in the top."],
)
black_key(
    "key_start",
    "START key",
    10.2,
    8.7,
    HOLE_SQ,
    ph(9.2, "flat top", 0.3),
    ph(7.6, "flat top", 0.3),
    [dict(xy=[[-1.65, -1.35], [1.65, 0], [-1.65, 1.35]], h=0.06, at=[0, 0, KT + 0.16], colour="#f4f2ff", glow=1.0)],
    "100-SX3-3256",
    SQ,
    h=photo(1.6, "RSEQ+ANGLE", "top above the panel", 0.4),
    light="#ffffff",
    where="triangle",
    dims=dict(mark_w=ph(3.3, "white triangle", 0.15), mark_d=ph(2.7, "white triangle", 0.15)),
    same_as="key_overdub with a triangle",
    detail=["A white printed frame runs round the opening.", "Off, the triangle is light grey."],
    build=["Triangular window in the top."],
)

# ---- round keys and the rings they stand in --------------------------------------------------------------------------------------------


def round_key(
    id,
    name,
    dia,
    h,
    solids,
    refs,
    number,
    hole,
    colour,
    light=None,
    where="ring and mark",
    style="round_icon",
    finish="satin",
    material="frosted plastic with a printed top",
    dims=None,
    c="photo",
    src="TOP+RJOG",
    **kw,
):
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(opening_dia=hole, **(dims or {})),
        profile=dict(kind="solids", base="top face", c=c, src=src, tol=0.25, solids=solids),
        look=dict(
            dict(type="button", style=style, hole_dia=plain(hole)), **({"light": light} if light else {}), **kw.pop("look", {})
        ),
        colour=colour,
        material=material,
        finish=finish,
        motion=press(),
        maker_part=number,
        refs=refs,
        light=dict(colour=light, where=where) if light else None,
        **kw,
    )


def ring(id, name, outer, inner, depth, refs, number="705-SXMK3-1630", rim=0.45, opening=True, src="TOP+RJOG", **kw):
    ro, ri = float(outer) / 2, float(inner) / 2
    P.part(
        id,
        name,
        "bezel",
        dict(dia=outer, h=ph(depth, "depth of the ring beside the key", 0.6, "RJOG+RSEQ")),
        dims=dict(
            {"opening_dia" if opening else "outer_edge_dia": outer},
            inner_dia=inner,
            rim_w=ph(rim, "light line round the ring", 0.15),
        ),
        profile=dict(
            kind="solids",
            base="top face; the piece hangs below it",
            c="photo",
            src=src,
            tol=0.4,
            solids=[
                dict(
                    rz=[
                        [ri, -depth - 0.8],
                        [ro, -depth - 0.8],
                        [ro, -0.08],
                        [round(ro - 0.08, 2), 0.04],
                        [round(ro - rim, 2), 0.04],
                        [round(ri + 0.35, 2), -depth],
                        [ri, -depth],
                        [ri, -depth - 0.8],
                    ]
                )
            ],
        ),
        look=dict(type="bezel"),
        material=kw.pop("material", "ABS, part of the plastic frame below the metal top"),
        colour="#121213",
        finish=kw.pop("finish", "gloss black slope with a fine light edge"),
        maker_part=number,
        refs=refs,
        build=["Dished ring let into the opening of the metal top."],
        unknown=["true depth"],
        **kw,
    )


round_key(
    "key_deck",
    "DECK 1-4 key",
    ph(10.6, "lit ring without its glow", 0.4),
    photo(1.7, "ANGLE+RJOG", "top above the deck panel", 0.4),
    [
        dict(rz=[[0, -2], [5.3, -2], [5.3, 0.6], [5.1, 1.2], [4.2, 1.7], [0, 1.7]], colour="#cfe6ff", glow=0.7),
        dict(cyl=[7.5, 0.06], at=[0, 0, 1.67], colour="#0d0d0f"),
    ],
    [
        ("M10", "circles 10.96 and 8.34"),
        ("RJOG", "key 3 close up, light off"),
        ("TOP", "keys lit"),
        ("S3", "items 43, 65, 63, 68"),
    ],
    "100-S1-2990-HA, 100-S1A-2990-HA, 100-S1B-2990-HA, 100-S1C-2990-HA",
    drw(10.96, "M10", "F1275", 0.15),
    "#c3cad6",
    light="#4fb4ff",
    dims=dict(top_print_dia=ph(7.5, "black disc with the figure", 0.15)),
    detail=[
        "Four parts that differ only in the printed figure.",
        "Decks 1 and 2 glow blue, decks 3 and 4 white; off, the side is milky white.",
    ],
    build=["Turned key with a sloped edge.", "Black disc with a lit figure on the top."],
)
P.parts["key_deck"]["dims"]["hole_in_field_dia"] = P.parts["key_deck"]["dims"].pop("opening_dia")
DOT = [
    ("M10", "five circles"),
    ("RJOG", "both keys close up, light off"),
    ("SLIPC", "SLIP lit, close up"),
    ("S3", "items 46 and 105"),
    ("TOP", "both keys lit"),
]
round_key(
    "key_round",
    "QUANTIZE / SLIP key",
    ph(8.1, "lit ring", 0.4),
    photo(1.5, "RJOG+ANGLE", "top edge above the panel", 0.4),
    [
        dict(rz=[[0, -2], [4.05, -2], [4.05, 0.9], [3.7, 1.4], [3.05, 1.5], [3.0, 1.45], [0, 1.2]], colour="#ff4a45", glow=0.7),
        dict(rz=[[0, 1.21], [3.0, 1.46], [3.0, 1.52], [0, 1.27], [0, 1.21]], colour="#0d0d0f"),
        dict(cyl=[2.6, 0.06], at=[0, 0, 1.27], colour="#ff6a5e", glow=1.0),
    ],
    DOT,
    "100-S1-2991-HA, 100-SX3-3160A",
    drw(9.3, "M10", "F1305", 0.3),
    "#c9c5c8",
    light=RED,
    where="outer ring and the dot",
    dims=dict(top_print_dia=ph(6.0, "black field", 0.2), dot_dia=ph(2.6, "red dot", 0.15)),
    detail=["The black top is dished a little, a small dot glows in its middle.", "Off, ring and dot are milky white."],
    build=["Turned key; black dished field with a lit dot."],
)
del P.parts["key_round"]["dims"]["opening_dia"]
P.parts["key_round"]["dims"]["hole_in_ring_dia"] = drw(9.3, "M10", "F1305", 0.3)
ring("ring_round", "Dished ring of QUANTIZE and SLIP", ph(13.3, "outer edge", 0.2), ph(9.2, "inner edge", 0.4), 1.6, DOT)
CAP = [
    ("M10", "four circles"),
    ("RSEQ", "key and ring close up"),
    ("RLOOP", "key and ring at an angle"),
    ("S3", "item 81"),
    ("TOP", "both decks"),
]
round_key(
    "key_capture",
    "CAPTURE key",
    ph(7.6, "domed black key", 0.2),
    photo(1.6, "RSEQ+RLOOP", "top above the panel", 0.5),
    [dict(rz=[[0, -2], [3.8, -2], [3.8, 0.5], [3.6, 1.0], [2.9, 1.35], [1.6, 1.55], [0, 1.6]], colour="#1d1d1e")],
    CAP,
    "100-SXMK2-3160A",
    drw(7.35, "M10", "F1644", 0.2),
    "#1d1d1e",
    style="rubber",
    material="black plastic",
    finish="satin, domed, no light",
    build=["Turned key with a domed top."],
)
del P.parts["key_capture"]["dims"]["opening_dia"]
P.parts["key_capture"]["dims"]["hole_in_ring_dia"] = drw(8.4, "M10", "gap round F1644", 0.4)
ring("ring_capture", "Dished ring of CAPTURE", drw(13.6, "M10", "F1646", 0.1), ph(9.0, "inner edge", 0.4), 1.6, CAP)


def transport(id, name, foot, face, top, hole, light, refs, words, lip, src):
    f, t = float(foot) / 2, float(face) / 2
    round_key(
        id,
        name,
        foot,
        top,
        [
            dict(
                rz=[[0, -2.4], [round(f - 0.15, 2), -2.4], [f, 0], [f, 0.42], [t, float(top)], [0, float(top)]],
                colour="#d5d6d8",
                metal=True,
            ),
            dict(cyl=[2 * t, 0.04], at=[0, 0, float(top) - 0.02], colour="#b2b4b7", metal=True),
        ],
        refs,
        "100-S1-2995-HA",
        hole,
        "#b2b4b7",
        light=light,
        where="only the letters",
        style="transport metal_bezel",
        material="plastic with a metal look skin (est)",
        finish="face spun with bright fan-shaped highlights, polished slope round it",
        dims=dict(face_dia=face, slope_rise=drw(0.98, "M8", "z 50.5 to 51.48", 0.15)),
        c="drw",
        src=src,
        look=dict(cap_color="#b2b4b7"),
        detail=words + ["SYNC, CUE and PLAY/PAUSE hang on one frame.", "Off, the letters are dark grey."],
        build=[
            "Turned key: short upright foot, sloped polished edge, flat spun face.",
            "Letters cut through the face and lit from below.",
        ],
    )
    del P.parts[id]["dims"]["opening_dia"]
    P.parts[id]["dims"]["hole_in_ring_dia"] = hole


TR = [
    ("M10", "circles"),
    ("PADC", "keys close up"),
    ("S3", "item 50, three keys on one frame"),
    ("TOP", "both decks"),
    ("ANGLE", "keys at the right deck"),
]
transport(
    "key_sync",
    "SYNC key",
    ph(15.7, "polished edge", 0.4),
    drw(12.49, "M10", "F1346", 0.15),
    KTOP,
    drw(17.0, "M10", "gap round F1342", 0.5),
    "#f03028",
    TR,
    ["Red letters."],
    0,
    "M10+M8",
)
transport(
    "key_cue",
    "CUE key",
    drw(25.45, "M8", "z 50.5", 0.15),
    drw(22.4, "M8", "flat top, z 51.48", 0.2),
    KTOP,
    drw(26.4, "M10", "gap", 0.5),
    "#f5a21c",
    TR,
    ["Amber letters."],
    0,
    "M8",
)
transport(
    "key_play",
    "PLAY/PAUSE key",
    drw(25.45, "M8", "z 50.5", 0.15),
    drw(22.4, "M8", "flat top, z 51.48", 0.2),
    KTOP,
    drw(26.4, "M10", "gap", 0.5),
    "#b9f000",
    TR,
    ["Yellow-green play and pause signs."],
    0,
    "M8",
)
ring("ring_sync", "Ring round the SYNC key", drw(20.6, "M10", "F1345", 0.1), ph(16.9, "inner edge", 0.4), 1.8, TR, rim=0.9)
ring(
    "ring_transport",
    "Ring round CUE and PLAY/PAUSE",
    drw(30.71, "M10", "outer circle", 0.1),
    ph(26.6, "inner edge", 0.4),
    1.8,
    TR,
    rim=1.05,
)

# ---- pads ------------------------------------------------------------------------------------------------------------------------------
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=drw(26.04, "M8", "base", 0.15),
        d=drw(26.04, "M8", "as wide as deep in the plan", 0.2),
        h=drw(1.89, "M8", "flat top z 51.99", 0.15),
        corner_r=drw(1.51, "M10", "F1497.r", 0.2),
    ),
    dims=dict(
        opening_w=K["F1497"].w,
        opening_d=K["F1497"].h,
        opening_corner_r=K["F1497"].r,
        top_edge_r=drw(1.0, "M8", "rounded edge", 0.15),
        flat_top_w=drw(24.0, "M8", "flat top", 0.2),
    ),
    profile=dict(
        kind="inset",
        inset=[[0, 0], [0, 0.89], [0.08, 1.27], [0.3, 1.6], [0.63, 1.81], [1.02, 1.89]],
        base="top face",
        c="drw",
        src="M8+M10",
        tol=0.15,
    ),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#e9ecee", hole=dict(w=27.0, d=27.0), light="#35b8ff"),
    light=dict(colour="#35b8ff", where="the whole pad, brightest in the middle; any colour"),
    material="translucent silicone rubber",
    colour="#e9ecee",
    finish="soft matt, milky white when off",
    maker_part="604-SXMK2-651, 704-S1MK2-A962",
    detail=[
        "Eight pads are one rubber sheet with a pressure sensor board below.",
        "Off, the pads are plain milky white; no print on them.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "pressure sensitive rubber", 0.4)),
    refs=[
        ("M8", "side view of the front row"),
        ("M10", "openings"),
        ("PADC", "pads close up"),
        ("RPAD", "lit and unlit pads close up"),
        ("S3", "item 95"),
    ],
    build=["Rounded box with a 1 mm radius along the top edge.", "Emission for the light, stronger in the middle."],
)

# ---- pieces of the plastic frame that show through the metal top -----------------------------------------------------------------------------
P.part(
    "key_bridge",
    "Black bridge between two paired keys",
    "bezel",
    dict(w=K["F1793"].w, d=K["F1793"].h, h=photo(1.3, "RLOOP", "block below the panel", 0.6)),
    dims=dict(
        opening_w=K["F1793"].w,
        opening_d=K["F1793"].h,
        opening_corner_r=drw(0.5, "M10", "F1793 corners", 0.2),
        bridge_w=ph(4.3, "black field between the keys", 0.4),
        top_below_panel=photo(0.9, "RLOOP", "step from the panel down to the block", 0.4),
        lip=photo(0.5, "RLOOP", "raised edge at the front and the rear of the block", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="top face; the piece hangs below it",
        c="photo",
        src="RLOOP+TOP",
        tol=0.35,
        solids=[dict(box=[4.3, 6.6, 1.6], at=[0, 0, -2.5], r=0.3, bevel=0.15, colour="#1c1c1d")]
        + [dict(box=[4.3, 0.5, 0.4], at=[0, s_ * 3.05, -0.95], r=0.2, bevel=0.1, colour="#1c1c1d") for s_ in (-1, 1)]
        + [dict(box=[26.6, 6.7, 0.3], at=[0, 0, -3.2], colour="#0c0c0d")],
    ),
    look=dict(type="bezel"),
    material="ABS, part of the key frame",
    colour="#1c1c1d",
    finish="gloss black",
    refs=[
        ("RLOOP", "blocks between 1/2X and 2X, IN and OUT"),
        ("M10", "joint opening F1793"),
        ("TOP", "dark field between the keys"),
        ("ANGLE", "pairs at the right deck"),
    ],
    build=["One opening 27 x 7 mm for both keys, a black block fills the gap between them a little below the panel."],
    unknown=["exact depth"],
)
DP = K["F135"]
P.part(
    "deck_field",
    "Black field of the DECK keys",
    "panel",
    dict(
        w=DP.w - 0.3,
        d=DP.h - 0.3,
        h=est(1.2, "comes up from the plastic frame through the metal top", 0.5),
        corner_r=drw(5.17, "M10", "F140.r", 0.15),
    ),
    dims=dict(opening_w=DP.w, opening_d=DP.h, opening_corner_r=DP.r),
    profile=dict(
        kind="solids",
        base="its own underside, 1.15 mm below the top face",
        c="drw",
        src="M10+TOP",
        tol=0.2,
        solids=[
            dict(inset=[[0, 0], [0, 1.1], [0.2, 1.2]], w=R_(DP.w - 0.3), d=R_(DP.h - 0.3), r=5.17, colour="#0b0b0c"),
            dict(cyl=[10.96, 5], at=[0, -19.12, -1], cut=True),
            dict(cyl=[10.96, 5], at=[0, 19.0, -1], cut=True),
        ],
    ),
    look=dict(type="panel"),
    material="ABS, part of the plastic frame (est)",
    colour="#0b0b0c",
    finish="smooth black, a fine light line along the edge",
    refs=[("M10", "outline F135 and F140"), ("TOP", "both decks"), ("RJOG", "field at an angle")],
    build=["Rounded plate level with the metal top.", "Two round holes for the DECK keys."],
    unknown=["thickness"],
)
N, S = K["F116"], K["F2285"]
P.part(
    "needle_bezel",
    "Trough of the needle search strip",
    "bezel",
    dict(w=N.w, d=N.h, h=photo(2.0, "RFX+ANGLE", "depth of the trough", 0.7)),
    dims=dict(
        opening_w=N.w,
        opening_d=N.h,
        opening_corner_r=N.r,
        rim_w=ph(0.7, "light line round the trough", 0.2),
        strip_y_from_middle=S.y - N.y,
        front_slope_d=ph(4.0, "slope toward the player", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="top face; the piece hangs below it",
        c="photo",
        src="TOP+RFX",
        tol=0.4,
        solids=[
            dict(inset=[[0, -2.8], [0, -0.1], [0.12, 0.05]], w=R_(N.w), d=R_(N.h), r=2.1, colour="#1d1d1e"),
            dict(pts=[[-6.75, -2.0], [3.75, -2.0], [7.75, 0.1], [-7.75, 0.1]], d=138.6, turn=90, cut=True),
            dict(pts=[[-69.3, -2.0], [69.3, -2.0], [71.4, 0.1], [-71.4, 0.1]], d=10.4, at=[0, -1.5, 0], cut=True),
        ],
    ),
    look=dict(type="bezel"),
    material="ABS, part of the plastic frame below the metal top",
    colour="#1d1d1e",
    finish="satin black with a light upper edge",
    maker_part="705-SXMK3-1630",
    refs=[("M10", "outline F116"), ("RFX", "trough close up"), ("FXC", "trough at an angle"), ("TOP", "both decks")],
    build=["Trough with a steep rear wall and a flat front slope."],
    unknown=["true depth"],
)
BARS = [
    dict(
        box=[0.4, 3.75, 0.06],
        at=[round(57.52 + 3.913 * i - float(S.x), 3), round(float(K["F2643"].y) - float(S.y), 2), 0.87],
        colour="#e8e8e8",
    )
    for i in range(31)
]
MARKS = [
    dict(
        xy=[[round(float(a) - float(S.x), 3), round(float(b) - float(S.y), 3)] for a, b in simplify(K[k].pts, 0.03)],
        h=0.06,
        at=[0, 0, 0.87],
        colour="#e8e8e8",
    )
    for k in ("F2639", "F2651")
]
P.part(
    "needle_strip",
    "Needle search strip",
    "strip",
    dict(w=S.w, d=S.h, h=est(0.9, "thin sheet over the touch board", 0.4), corner_r=S.r),
    dims=dict(
        bar_count=drw(31, "M10", "F2643 onward", 0),
        bar_pitch=drw(3.913, "M10", "x 57.52 to 174.91", 0.01),
        bar_w=drw(0.4, "M10", "F2643", 0.1),
        bar_d=drw(3.75, "M10", "F2643", 0.1),
        end_marks=drw(2, "M10", "triangles F2639 and F2651", 0),
    ),
    profile=dict(
        kind="solids",
        base="floor of the trough",
        c="drw",
        src="M10",
        tol=0.2,
        solids=[dict(box=[R_(S.w), R_(S.h), 0.9], r=R_(S.r), bevel=0.1, colour="#2b2b2d")] + BARS + MARKS,
    ),
    look=dict(type="touch_strip", style="needle_search"),
    material="printed plastic sheet",
    colour="#2b2b2d",
    finish="coarse sparkling grain, dark grey, white bars",
    maker_part="704-S1MK2-A957",
    refs=[
        ("M10", "strip, 31 bars and two triangles"),
        ("RFX", "strip close up"),
        ("FXC", "sparkling grain"),
        ("TOP", "both decks"),
    ],
    build=["Flat strip on the floor of the trough.", "White bars every 3.913 mm, a white triangle at each end."],
)
P.part(
    "tempo_lamp",
    "TEMPO lamp window",
    "lens",
    dict(w=drw(2.53, "M10", "F1864", 0.15), d=drw(3.66, "M10", "F1864", 0.15), h=est(1.0, "lens as thick as the sheet", 0.4)),
    dims=dict(mark_w=drw(2.15, "M10", "F1831", 0.1), mark_d=drw(3.4, "M10", "F1831", 0.1)),
    profile=dict(
        kind="solids",
        base="its underside, 1 mm below the top face",
        c="drw",
        src="M10",
        tol=0.2,
        solids=[dict(xy=[[0, -1.7], [-1.08, 1.7], [1.08, 1.7]], h=1.02, colour="#ff4a45", glow=0.9)],
    ),
    look=dict(type="led", style="triangle lens"),
    light=dict(colour=RED, where="the whole triangle, when the tempo has to go this way"),
    material="smoked clear plastic",
    colour="#3a3a3d",
    finish="gloss; off it is dark, only its edge shows",
    maker_part="100-S1-2998-HA",
    refs=[
        ("M10", "two triangles beside the slot"),
        ("RJOG", "both windows close up, light off"),
        ("RSEQ", "lower window close up"),
        ("S3", "item 51"),
    ],
    build=["Narrow triangle let into the metal top; the upper one points up, the lower one down."],
)
for id, name, s_, n, no, col in (
    (
        "meter_lens",
        "Channel level window",
        M["F358"],
        10,
        "100-SXMK2-3154",
        "red, orange, orange, orange, then six yellow-green from the rear",
    ),
    (
        "meter_lens_master",
        "Master level window",
        M["F357"],
        5,
        "100-SXMK2-3155",
        "red, amber, then three yellow-green from the rear",
    ),
):
    P.part(
        id,
        name,
        "lens",
        dict(w=s_.w, d=s_.h, h=est(0.12, "level with the metal top", 0.15), corner_r=s_.r),
        dims=dict(
            opening_w=s_.w + 0.1,
            opening_d=s_.h + 0.1,
            opening_corner_r=s_.r,
            led_count=drw(n, "M12", "bars counted", 0),
            led_w=drw(1.5, "M12", "bar", 0.1),
            led_d=drw(5.0, "M12", "bar", 0.1),
            led_pitch=drw(7.0, "M12", "bar to bar", 0.02),
            leds_below_window_top=est(0.5, "the bars look close to the surface", 0.4),
        ),
        profile=dict(
            kind="solids",
            base="top face; the window reaches down into the opening",
            c="drw",
            src="M12",
            tol=0.2,
            solids=[
                dict(box=[R_(s_.w), R_(s_.h), 0.5], at=[0, 0, -1.3], r=R_(s_.r), colour="#050506"),
                dict(box=[R_(s_.w), R_(s_.h), 0.3], at=[0, 0, -0.22], r=R_(s_.r), bevel=0.05, colour="#0b0b0d", alpha=0.3),
            ],
        ),
        look=dict(type="led_meter", style="gloss window"),
        light=dict(colour=col, count=n),
        material="smoked clear plastic",
        colour="#070708",
        finish="gloss",
        maker_part=no,
        refs=[("M12", "window and bars"), ("TOP", "lit bars"), ("RMIX", "window close up, off"), ("S3", "items 77 and 78")],
        build=["Flat window level with the metal top.", "Emissive bars just below it."],
        detail=["Off, the bars show as dark grey fields."],
    )

# ---- caps --------------------------------------------------------------------------------------------------------------------------------
TSIDE = [
    [-9.72, 0.3],
    [-9.72, 2.3],
    [-9.3, 2.75],
    [-8.2, 3.0],
    [-7.0, 3.5],
    [-6.0, 4.5],
    [-5.2, 6.2],
    [-4.5, 8.5],
    [-4.0, 10.5],
    [-3.7, 11.6],
    [-3.2, 12.09],
]
TSIDE += [[-a, b] for a, b in TSIDE[::-1]]
TFRONT = [[-9.0, 0.3], [-8.87, 4.0], [-8.53, 11.52], [-8.3, 11.92], [-8.0, 12.09]]
TFRONT += [[-a, b] for a, b in TFRONT[::-1]]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=K["F1870"].w if "F1870" in K.F and abs(K["F1870"].w - 17.48) < 0.1 else drw(17.48, "M10", "cap", 0.1),
            d=drw(19.45, "M10", "cap from lip to lip", 0.1),
            h=drw(12.09, "M8", "top of the ridge", 0.15),
            color="#141415",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    dims=dict(
        base_w=drw(18.0, "M8", "widest place, at the foot", 0.15),
        underside_h=drw(1.09, "M8", "gap under the cap", 0.3),
        lip_h=drw(2.75, "M8", "thin lips at both ends, saddle line z 52.6 to 53.2", 0.3),
        ridge_d=ph(6.6, "flat ridge in the middle", 0.3),
        line_w=ph(1.15, "white line", 0.15),
        line_len=ph(16.2, "white line", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="saddle: side outline pulled across, kept inside the front outline",
        base="top face",
        c="photo",
        src="M8+M10+SXEND",
        tol=0.35,
        solids=[
            dict(pts=TSIDE, d=20, turn=90, within=dict(pts=TFRONT, d=24)),
            dict(box=[16.2, 1.15, 0.07], at=[0, 0, 12.06], colour="#f0f0f0"),
        ],
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#141415",
    finish="satin black, white line across the ridge",
    maker_part="100-S1-3005-HA",
    detail=["Saddle: a ridge in the middle, from it a hollow curve runs down to a thin lip at the rear and at the front."],
    motion=dict(kind="slide", axis="y", travel_mm=drw(100.0, "M10", "scale lines y 99.95 to 199.94", 0.1)),
    refs=[
        ("M8", "front view over the front edge"),
        ("M10", "plan"),
        ("RJOG", "cap at an angle"),
        ("SXEND", "the same part from the end on the sister unit"),
        ("S3", "item 57"),
    ],
    build=[
        "Pull the side outline across the width.",
        "Trim both ends to the front outline.",
        "Round the edges by 0.4 mm.",
        "White line across the ridge.",
    ],
    unknown=["stem under the cap"],
)
WIDE = [[-10.4, 1.09], [-9.68, 14.7], [-9.55, 15.23], [-9.2, 15.68], [-8.75, 15.98], [-8.2, 16.09]]
WIDE += [[-a, b] for a, b in WIDE[::-1]]
NARROW = [[-4.5, 1.09], [-3.87, 6.75], [-3.34, 12.41], [-3.08, 15.62], [-2.58, 16.09]]
NARROW += [[-a, b] for a, b in NARROW[::-1]]
P.part(
    "fader_cap",
    "Channel, sampler and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(20.94, "M12", "cap", 0.1),
            d=drw(9.07, "M12", "cap", 0.1),
            h=drw(16.09, "M8", "top", 0.15),
            color="#111112",
            finish="satin",
            line=True,
            line_color="#f4f4f4",
        )
    ),
    dims=dict(
        underside_h=drw(1.09, "M8", "gap under the cap", 0.15),
        top_w=drw(16.4, "M8", "flat top", 0.2),
        top_d=drw(5.2, "M8", "flat top", 0.2),
        corner_r=drw(1.31, "M12", "cap", 0.15),
        line_w=drw(1.05, "M8", "groove with the white line", 0.1),
        line_groove=drw(0.4, "M8", "depth of the groove", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="wedge that the wide and the narrow outline share; the white line runs over the top and down both short ends",
        base="top face",
        c="drw",
        src="M8+M12",
        tol=0.15,
        solids=[
            dict(pts=WIDE, d=9.3, within=dict(pts=NARROW, d=24, turn=90)),
            dict(pts=[[R_(a * 1.003), R_(b + 0.03)] for a, b in WIDE], d=1.05, colour="#f4f4f4"),
        ],
    ),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#111112",
    finish="satin black, white line over the top and down both ends",
    maker_part="100-SXMK2-3157",
    detail=["The same cap six times: four channels, the sampler and, turned by 90 degrees, the crossfader."],
    motion=dict(kind="slide", travel_mm=drw(45.0, "M12", "channel scale y 217.44 to 262.43", 0.1)),
    refs=[
        ("M8", "both side outlines"),
        ("M12", "plan"),
        ("RSEQ", "cap close up"),
        ("RSAMP", "caps at an angle"),
        ("S3", "item 79"),
    ],
    build=["Shared body of the two outlines.", "Round the long upper edges by 0.5 mm.", "White line 1.05 mm wide."],
    unknown=["stem under the cap"],
)
for id, n_, a, b, r_ in (
    ("slot_felt_tempo", "TEMPO", 3.0, 106.8, "y"),
    ("slot_felt_channel", "channel fader", 3.0, 52.0, "y"),
    ("slot_felt_sampler", "sampler fader", 3.0, 37.0, "y"),
    ("slot_felt_cross", "crossfader", 52.5, 3.0, "x"),
):
    thin = [
        dict(box=[a, b, 0.8], colour="#0f0f10"),
        dict(box=[0.25, b, 0.1] if r_ == "y" else [a, 0.25, 0.1], at=[0, 0, 0.75], colour="#2a2a2c"),
    ]
    P.part(
        id,
        f"Dust strip under the {n_} slot",
        "strip",
        dict(
            w=drw(a, "M10+M12", "as wide as the slot shows", 0.2),
            d=drw(b, "M10+M12", "as long as the slot shows", 0.6),
            h=est(0.8, "soft strip with a slit", 0.4),
        ),
        dims=dict(
            slit_w=est(0.25, "fine line in the middle of the slot", 0.15),
            below_top_face=est(2.2, "it lies on the plastic frame under the metal top", 1),
        ),
        profile=dict(kind="solids", base="its underside", c="est", src="RSEQ", tol=0.6, solids=thin),
        look=dict(type="strip"),
        material="black felt",
        colour="#0f0f10",
        finish="matt, rough, a fine slit along the middle",
        refs=[("RSEQ", "felt in two slots close up"), ("RJOG", "felt in the tempo slot"), ("S3", "cushions of the sliders")],
        build=["Strip about 2 mm below the metal top, slit along the middle."],
        unknown=["true size: only the slot shows it"],
    )

# ---- switches ------------------------------------------------------------------------------------------------------------------------------


def switch(id, name, s3, face, number, refs, src, positions, tol=0.15):
    (w, h, r), (iw, ih, ir), (sw, sh, sr) = s3
    up = face == "top"
    body = [
        dict(inset=[[0, -4.5], [0, 0.1], [0.3, 0.3]], w=w, d=h, r=r, colour="#1b1b1c"),
        dict(inset=[[0.9, -1.2], [0, 0.4]], w=iw, d=ih, r=ir, cut=True),
        dict(box=[sw, sh, 8], r=sr, at=[0, 0, -4.2], cut=True),
        dict(box=[5.5, R_(sh - 0.25), 2.6], r=0.35, bevel=0.4, at=[-2.0, 0, -4.2], colour="#3c3c3e"),
        dict(box=[1.55, 5.3, 0.06], at=[-2.0, 0, -1.62], colour="#f2f2f2"),
    ]
    size = dict(w=drw(w, src, "outer frame", tol))
    size["d" if up else "hgt"] = drw(h, src, "outer frame", tol)
    size["h" if up else "protrude"] = est(0.3, "frame almost level with the panel", 0.3)
    P.part(
        id,
        name,
        "switch",
        size,
        dims=dict(
            **(
                dict(
                    opening_w=drw(w, src, "outer frame", tol),
                    opening_d=drw(h, src, "outer frame", tol),
                    opening_corner_r=drw(r, src, "outer frame", 0.2),
                )
                if up
                else {}
            ),
            corner_r=drw(r, src, "outer frame", 0.2),
            inner_w=drw(iw, src, "inner edge of the frame", tol),
            inner_h=drw(ih, src, "inner edge of the frame", tol),
            window_w=drw(sw, src, "window", tol),
            window_h=drw(sh, src, "window", tol),
            slider_w=ph(5.5, "grey slider", 0.2, "TOP+FRONT"),
            line_w=ph(1.55, "white line on the slider", 0.15, "TOP+FRONT"),
            line_len=ph(5.3, "white line on the slider", 0.2, "TOP+FRONT"),
            step=ph(2.0, "spacing of the printed dots", 0.1, "TOP+FRONT"),
            slider_offset=ph(-2.0, "slider in its left position on the photos", 0.15, "TOP+FRONT"),
        ),
        profile=dict(
            kind="solids",
            base="top face" if up else "printed strip in the wall; x to the right of the viewer, y down, height out of the wall",
            c="drw",
            src=src,
            tol=0.3,
            solids=body,
        ),
        look=dict(type="switch", style="slide_switch"),
        material="plastic",
        colour="#1b1b1c frame, #3c3c3e slider",
        finish="satin black frame, white line on the slider",
        maker_part=number,
        motion=dict(
            kind="slide", axis="x", positions=positions, step_mm=ph(2.0, "spacing of the printed dots", 0.1, "TOP+FRONT")
        ),
        refs=refs,
        build=[
            "Rounded frame with a sloped inner edge and a floor about 1.2 mm lower.",
            "Window in the floor, grey slider with a white line in it.",
        ],
        unknown=["depth of the floor and the slider"],
    )


switch(
    "assign_switch",
    "CROSS FADER ASSIGN switch",
    ((17.8, 13.7, 3.08), (15.8, 11.5, 2.46), (11.44, 7.34, 0.45)),
    "top",
    "100-S1-3003-HA, 403-ID-333-HA",
    [("M12", "three outlines"), ("TOP", "four switches close up"), ("S3", "item 55"), ("RSAMP", "frame at an angle")],
    "M12",
    "3: A, THRU, B",
)
switch(
    "input_switch",
    "INPUT SELECT switch",
    ((17.8, 13.7, 3.08), (15.8, 11.5, 2.46), (11.43, 7.34, 0.45)),
    "front",
    "100-S1-3004-HA, 403-S1-420-HA",
    [("M8", "three outlines"), ("FRONT", "four switches straight on"), ("RFRONT", "switches of a real unit"), ("S3", "item 56")],
    "M8",
    "3: PC, middle, right",
)

# ---- sockets and pieces in the front and rear wall. Own axes: x to the right of the viewer, y down, height out of the wall; 0 = outer face of the case -------------------
NICK, GOLD, SINK = "#c9cbce", "#d9ad52", float(DEEP)


def wall(
    id,
    name,
    kind,
    size,
    solids,
    refs,
    material,
    colour,
    finish,
    src="M7",
    c="drw",
    tol=0.3,
    style=None,
    dims=None,
    look=None,
    build=(),
    **kw,
):
    P.part(
        id,
        name,
        kind,
        size,
        dims=dims or {},
        look=look or dict(type="socket" if kind == "socket" else kind, **({"style": style} if style else {})),
        profile=dict(
            kind="solids",
            base="outer face of the case; x to the right of the viewer, y down, height out of the wall",
            c=c,
            src=src,
            tol=tol,
            solids=solids,
        ),
        material=material,
        colour=colour,
        finish=finish,
        refs=refs,
        build=list(build) or ["Build as given in the profile."],
        **kw,
    )


RC = [
    ("M7", "four circles each"),
    ("REAR", "sockets straight on"),
    ("REARC", "sockets close up"),
    ("RREAR", "sockets of a real unit"),
]
for id, name, col in (("rca", "RCA socket, white (left)", "#eceeee"), ("rca_red", "RCA socket, red (right)", "#d8404a")):
    wall(
        id,
        name,
        "socket",
        dict(dia=drw(8.27, "M7", "barrel, F1580", 0.1), protrude=drw(2.2, "M10", "barrel seen from above behind the case", 0.15)),
        [
            dict(rz=[[4.15, -3.4], [5.48, -3.4], [5.48, -0.2], [5.2, 0.1], [4.15, 0.1], [4.15, -3.4]], colour=NICK, metal=True),
            dict(rz=[[3.14, -3.2], [4.13, -3.2], [4.13, 2.0], [3.95, 2.2], [3.14, 2.2], [3.14, -3.2]], colour=GOLD, metal=True),
            dict(rz=[[0, -3.2], [3.14, -3.2], [3.14, 1.7], [2.0, 1.7], [1.99, -1.0], [0, -1.0]], colour=col),
        ],
        RC,
        "gold-plated barrel, nickel ring, coloured plastic insert",
        f"{col} insert, {GOLD} barrel, {NICK} ring",
        "bright metal",
        style="rca_red" if "red" in id else "rca_white",
        dims=dict(
            ring_dia=drw(10.96, "M7", "F1575", 0.1),
            insert_dia=drw(6.28, "M7", "F1581", 0.1),
            pin_hole_dia=drw(3.98, "M7", "F1582", 0.1),
            pitch=drw(13.95, "M7", "F1575 to F1576", 0.05),
        ),
        standard="rca-panel-jack",
        maker_part="420-CDN24A-051",
        build=["Nickel ring, gold barrel, coloured insert with a dark pin hole."],
        **(dict(same_as="rca") if "red" in id else {}),
    )
wall(
    "rca_housing",
    "Light grey body behind a pair of RCA sockets",
    "bezel",
    dict(
        w=drw(27.2, "M7", "F1573 and F1574", 0.2),
        hgt=drw(13.23, "M7", "F1573", 0.15),
        protrude=est(0.0, "behind the wall", 0.5) + 0.01,
    ),
    [
        dict(
            xy=[
                [-13.6, 0],
                [-13.1, -3.4],
                [-11.4, -5.6],
                [-8.6, -6.6],
                [-5.4, -6.4],
                [-2.4, -4.0],
                [0, -3.2],
                [2.4, -4.0],
                [5.4, -6.4],
                [8.6, -6.6],
                [11.4, -5.6],
                [13.1, -3.4],
                [13.6, 0],
                [13.1, 3.4],
                [11.4, 5.6],
                [8.6, 6.6],
                [5.4, 6.4],
                [2.4, 4.0],
                [0, 3.2],
                [-2.4, 4.0],
                [-5.4, 6.4],
                [-8.6, 6.6],
                [-11.4, 5.6],
                [-13.1, 3.4],
            ],
            h=2.0,
            at=[0, 0, -4.4],
            colour="#c7cdcb",
        )
    ],
    RC,
    "light plastic",
    "#c7cdcb",
    "satin light grey",
    dims=dict(neck_h=drw(6.4, "REAR", "light bridge between the sockets", 0.4)),
    look=dict(type="bezel"),
    unknown=["how deep it lies"],
    detail=["It shows as a light figure-eight in the opening of the wall."],
)
JK = lambda col=GOLD: [
    dict(rz=[[4.65, -3.2], [5.75, -3.2], [5.75, 2.6], [5.25, 2.95], [4.65, 2.95], [4.65, -3.2]], colour="#1b1b1c"),
    dict(
        rz=[[3.08, -3.2], [4.64, -3.2], [4.64, 3.05], [4.4, 3.25], [3.4, 3.25], [3.08, 2.9], [3.08, -3.2]], colour=col, metal=True
    ),
    dict(cyl=[6.1, 0.1], at=[0, 0, -3.1], colour="#040404"),
]
wall(
    "jack_rear",
    "6.35 mm socket in the rear wall (MIC2, BOOTH OUT)",
    "socket",
    dict(dia=drw(11.55, "M7", "F1532", 0.1), protrude=drw(3.25, "M10", "seen from above behind the case", 0.15)),
    JK(),
    [
        ("M7", "four circles"),
        ("REAR", "three sockets with gold rings"),
        ("REARC", "BOOTH OUT close up"),
        ("RREAR", "sockets of a real unit"),
    ],
    "black plastic nut, gold-plated bush",
    "#1b1b1c nut, #d9ad52 bush",
    "satin black, bright ring",
    style="jack_6_35",
    dims=dict(
        nut_dia=drw(10.5, "M7", "F1530", 0.1),
        gold_ring_dia=drw(9.27, "M7", "F1533", 0.1),
        hole_dia=drw(6.15, "M7", "F1534", 0.1),
        nut_protrude=drw(2.95, "M10", "seen from above", 0.15),
    ),
    standard="jack-6.35-panel",
    maker_part="420-CDMIX1-086",
    build=["Black nut, gold bush, dark hole."],
)
wall(
    "jack_635",
    "6.35 mm HEADPHONES socket in the front wall",
    "socket",
    dict(dia=drw(10.97, "M8", "F1125", 0.1), protrude=drw(0.5, "M10", "y 340.45, seen from above", 0.2)),
    [
        dict(rz=[[4.8, -5], [5.45, -5], [5.45, -0.3], [5.2, 0.0], [4.8, 0.0], [4.8, -5]], colour="#1b1b1c"),
        dict(rz=[[3.22, -5], [4.8, -5], [4.8, 0.3], [4.5, 0.5], [3.5, 0.5], [3.22, 0.2], [3.22, -5]], colour=GOLD, metal=True),
        dict(cyl=[6.4, 0.1], at=[0, 0, -4.9], colour="#040404"),
    ],
    [("M8", "four circles"), ("FRONT", "gold ring straight on"), ("RFRONT", "socket of a real unit"), ("S3", "front board")],
    "black plastic, gold-plated bush",
    "#1b1b1c collar, #d9ad52 ring",
    "satin black, bright ring",
    src="M8",
    style="jack_6_35",
    dims=dict(
        gold_ring_dia=drw(9.69, "M8", "F1128", 0.1),
        hole_dia=drw(6.43, "M8", "F1129", 0.1),
        wall_hole_dia=drw(12.07, "M8", "F1127", 0.1),
    ),
    standard="jack-6.35-panel",
    maker_part="420-CDMIX1-086",
    build=["Black collar, gold ring, dark hole."],
)
wall(
    "jack_35",
    "3.5 mm HEADPHONES socket",
    "socket",
    dict(dia=drw(11.7, "M8", "F662", 0.1), protrude=est(0.01, "level with the case", 0.5)),
    [
        dict(
            rz=[
                [0, -5],
                [5.85, -5],
                [5.85, -1.5],
                [5.6, -1.3],
                [4.13, -2.2],
                [4.1, -0.4],
                [3.8, 0],
                [3.5, 0],
                [2.75, -0.8],
                [1.8, -1.0],
                [1.8, -4.5],
                [0, -4.5],
            ],
            colour="#1b1b1c",
        )
    ],
    [("M8", "seven circles"), ("FRONT", "black socket straight on"), ("RFRONT", "socket of a real unit"), ("S3", "front board")],
    "black plastic",
    "#1b1b1c",
    "satin",
    src="M8",
    style="jack_3_5 black",
    dims=dict(
        collar_dia=drw(8.25, "M8", "F661", 0.1),
        collar_edge_dia=drw(7.0, "M8", "F663", 0.1),
        inner_dia=drw(5.5, "M8", "F665", 0.1),
        hole_dia=drw(3.6, "M8", "F666", 0.1),
        wall_hole_dia=drw(12.15, "M8", "F690", 0.1),
    ),
    standard="jack-3.5-panel",
    maker_part="420-HDJ7100-063",
    build=["Dished ring, raised collar, dark hole."],
)
CUPD = 9.15
wall(
    "knob_cup",
    "Cup round a front knob",
    "bezel",
    dict(dia=drw(23.3, "M8", "F689", 0.1), protrude=est(0.01, "rim level with the printed strip or a little proud", 0.5)),
    [
        dict(
            rz=[
                [0, -CUPD - 1],
                [11.5, -CUPD - 1],
                [11.5, -1.2],
                [11.2, -0.95],
                [10.68, -1.0],
                [10.25, -1.5],
                [9.05, -1.8],
                [9.0, -CUPD],
                [0, -CUPD],
            ],
            colour="#19191a",
        )
    ],
    [
        ("M8", "circles 23.3 to 18.0"),
        ("FRONT", "three cups straight on"),
        ("RTOP", "knobs standing in their cups"),
        ("S3", "item 54"),
    ],
    "plastic",
    "#19191a",
    "satin black, fine light steps",
    src="M8",
    look=dict(type="bezel", style="cup"),
    dims=dict(
        step_dia_1=drw(21.37, "M8", "F652", 0.1),
        step_dia_2=drw(20.5, "M8", "F646", 0.1),
        inner_dia=drw(18.1, "M8", "F692", 0.1),
        depth=drw(CUPD, "M8+M10", "knob height 16.1 less the 6.95 that stand out of the case", 0.4),
    ),
    maker_part="100-S1-3002-HA",
    detail=["The knob stands on the floor of the cup; 6.95 mm of it (pointer 7.45) stand out of the case."],
    build=["Turned cup with two fine steps in its rim."],
    unknown=["true depth of the floor"],
)
wall(
    "mic1_combo",
    "MIC1 socket, XLR and 6.35 mm in one",
    "socket",
    dict(dia=drw(23.83, "M7", "F1618", 0.1), protrude=drw(1.3, "M10", "seen from above behind the case", 0.2)),
    [
        dict(
            rz=[[9.73, -4], [11.9, -4], [11.9, 0.4], [11.4, 1.0], [10.9, 1.3], [10.1, 1.3], [9.73, 0.9], [9.73, -4]],
            colour="#2a2a2b",
        ),
        dict(cyl=[19.46, 0.4], at=[0, 0, -4], colour="#050505"),
        dict(cyl=[14.37, 4.6], at=[0, 0, -4], bevel=0.4, colour="#3a3a3c"),
        dict(box=[2.6, 10.6, 0.08], at=[0, 0, 0.58], r=1.2, colour="#161617"),
        dict(box=[8.2, 2.6, 0.08], at=[0, 0, 0.6], r=1.2, colour="#161617"),
        dict(cyl=[2.6, 0.08], at=[-4.1, 0, 0.62], colour="#070707"),
        dict(cyl=[2.6, 0.08], at=[4.1, 0, 0.62], colour="#070707"),
        dict(cyl=[2.6, 0.08], at=[0, 4.1, 0.62], colour="#070707"),
        dict(box=[10.4, 1.6, 4.2], at=[0, -10.0, -3], r=0.4, colour="#101011"),
    ],
    [
        ("M7", "circles 23.8 to 5.9"),
        ("REAR", "socket straight on"),
        ("RREAR", "socket of a real unit"),
        ("SXREAR", "the same socket on the sister unit"),
    ],
    "black plastic",
    "#2a2a2b ring, #3a3a3c insert",
    "satin",
    style="combo",
    dims=dict(
        inner_ring_dia=drw(19.46, "M7", "F1653", 0.1),
        gap_dia=drw(17.73, "M7", "F1652", 0.1),
        insert_dia=drw(14.37, "M7", "F1651", 0.1),
        centre_dia=drw(5.93, "M7", "F1650", 0.1),
        latch_w=drw(10.78, "M7", "F1648", 0.1),
        latch_h=drw(1.62, "M7", "F1648", 0.1),
    ),
    standard="xlr-combo-jack",
    maker_part="420-MH2-223-HA",
    detail=["Three small holes and the large one in the middle join to a cross-shaped opening; release tab at the top."],
    build=["Ring with a rounded lip, dark gap, insert with the cross-shaped opening, release tab."],
    unknown=["mechanism inside"],
)
wall(
    "xlr_out",
    "MASTER OUT 1 socket, XLR male",
    "socket",
    dict(dia=drw(19.5, "M7", "F187 height", 0.15), protrude=drw(0.6, "M10", "ring a little proud of the wall", 0.4)),
    [
        dict(rz=[[8.0, -9], [9.75, -9], [9.75, 0.3], [9.4, 0.6], [8.3, 0.6], [8.0, 0.3], [8.0, -9]], colour="#303032"),
        dict(cyl=[16.0, 0.3], at=[0, 0, -9], colour="#0a0a0b"),
        dict(box=[4.6, 6.2, 3.0], at=[11.4, 0, -3.4], r=0.5, colour="#303032"),
        dict(box=[3.0, 5.6, 0.3], at=[11.4, 0, -0.4], r=0.4, colour="#c9cbce", metal=True),
    ]
    + [
        dict(cyl=[2.4, 7.6], at=[x, y, -8.8], bevel=0.7, colour="#e8e9eb", metal=True)
        for x, y in ((0, -4.0), (0, 4.0), (-4.0, 0))
    ],
    [
        ("M7", "ring, latch and three pins"),
        ("REAR", "two sockets straight on"),
        ("REARC", "sockets close up"),
        ("RREAR", "sockets of a real unit"),
    ],
    "black plastic, silver pins",
    "#303032 ring, #0a0a0b well, #e8e9eb pins",
    "satin, bright pins",
    style="xlr_male",
    dims=dict(
        well_dia=drw(16.0, "M7", "F7", 0.1),
        pin_dia=drw(2.4, "M7", "pins", 0.1),
        pin_offset=drw(4.0, "M7", "pins from the middle", 0.05),
        latch_reach=drw(13.9, "M7", "F187", 0.15),
        latch_h=drw(6.0, "M7", "F860", 0.15),
    ),
    standard="xlr-panel-male",
    maker_part="S4",
    detail=["Pins above, below and on the left of the viewer; the bright latch shows on the right."],
    build=["Ring, dark well, three round-ended pins, latch beside the ring."],
    unknown=["depth of the well"],
)
P.parts["xlr_out"]["maker_part"] = None
wall(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=drw(14.7, "M7", "F330 metal plate", 0.1),
        hgt=drw(19.5, "M7", "F330 with its round tab", 0.1),
        protrude=est(0.1, "plate level with the printed strip", 0.5),
    ),
    [
        dict(
            xy=[
                [-7.0, 6.6],
                [-7.0, -4.4],
                [-4.0, -4.4],
                [-3.0, -7.0],
                [-2.6, -10.2],
                [-1.6, -11.6],
                [0, -12.1],
                [1.6, -11.6],
                [2.6, -10.2],
                [3.0, -7.0],
                [4.0, -4.4],
                [7.0, -4.4],
                [7.0, 6.6],
            ],
            h=0.6,
            at=[0, 0, -2.1],
            colour="#c7cdcb",
        ),
        dict(
            xy=[[-5.69, 5.27], [-5.69, -2.3], [-2.75, -5.27], [2.75, -5.27], [5.69, -2.3], [5.69, 5.27]],
            h=1.2,
            at=[0, 0, -1.9],
            colour="#a9abae",
            metal=True,
        ),
        dict(
            xy=[[-4.9, 4.5], [-4.9, -2.0], [-2.45, -4.45], [2.45, -4.45], [4.9, -2.0], [4.9, 4.5]], h=3, at=[0, 0, -1.8], cut=True
        ),
        dict(box=[9.8, 9.0, 0.1], at=[0, 0, -1.75], colour="#9c2413"),
        dict(box=[6.29, 3.62, 0.6], at=[0, 0.3, -1.7], colour="#ff6a4a"),
    ],
    [
        ("M7", "plate, shell and tongue"),
        ("REAR", "socket straight on"),
        ("RREAR", "orange-red socket of a real unit"),
        ("S3", "socket board"),
    ],
    "steel shell, orange-red plastic, light plate",
    "#a9abae shell, #9c2413 inside, #ff6a4a tongue, #c7cdcb plate",
    "plated steel",
    style="usb_b",
    dims=dict(
        shell_w=drw(11.38, "M7", "F1583", 0.1),
        shell_h=drw(10.54, "M7", "F1583", 0.1),
        tongue_w=drw(6.29, "M7", "F1585", 0.1),
        tongue_h=drw(3.62, "M7", "F1585", 0.1),
        tab_dia=drw(6.0, "M7", "F869", 0.1),
    ),
    standard="usb-b-receptacle",
    maker_part="420-S1-377-HA",
    detail=["The inside is orange-red.", "The round tab above the shell carries a small screw."],
    build=["Standard USB-B with the bevelled corners up, on a light plate with a round tab."],
)
wall(
    "dc_jack",
    "DC IN 5 V socket",
    "socket",
    dict(
        w=drw(9.8, "M7", "F205", 0.1), hgt=drw(11.8, "M7", "F205", 0.1), protrude=est(0.01, "level with the printed strip", 0.6)
    ),
    [
        dict(box=[9.8, 11.8, 2.0], at=[0, 0, -3.2], r=0.3, colour="#232324"),
        dict(cyl=[6.0, 6], at=[0, -1.0, -3.0], cut=True),
        dict(cyl=[6.0, 0.1], at=[0, -1.0, -3.1], colour="#050505"),
        dict(cyl=[2.0, 1.6], at=[0, -1.0, -3.0], colour="#e6e7e9", metal=True),
    ],
    [
        ("M7", "block, hole and pin"),
        ("REAR", "socket left of the cord hook"),
        ("RREAR", "socket of a real unit"),
        ("S3", "socket board"),
    ],
    "black plastic, nickel pin",
    "#232324 block, #e6e7e9 pin",
    "satin",
    style="dc_barrel",
    dims=dict(
        wall_hole_w=drw(11.9, "M7", "F208", 0.1),
        wall_hole_h=drw(13.9, "M7", "F208", 0.1),
        hole_dia=drw(6.0, "M7", "F1", 0.1),
        pin_dia=drw(2.0, "M7", "pin", 0.1),
    ),
    standard="dc-barrel-jack",
    maker_part="420-CDMIX1-078-HA",
    build=["Block in a rectangular hole of the wall, round hole, pin."],
)
wall(
    "power_switch",
    "STANDBY/ON button with its frame",
    "switch",
    dict(
        w=drw(23.29, "M7", "F1608", 0.1),
        hgt=drw(17.69, "M7", "F1608", 0.1),
        protrude=drw(2.4, "M10", "two ribs seen from above behind the case", 0.2),
    ),
    [
        dict(box=[23.29, 17.69, 3.4], at=[0, 0, -4.4], r=1.55, bevel=0.3, colour="#1a1a1b"),
        dict(box=[17.9, 14.5, 5], at=[0, 0, -3.4], r=1.3, cut=True),
        dict(box=[1.9, 16.6, 4.4], at=[-10.2, 0, -2.0], r=0.5, bevel=0.7, colour="#1a1a1b"),
        dict(box=[1.9, 16.6, 4.4], at=[10.2, 0, -2.0], r=0.5, bevel=0.7, colour="#1a1a1b"),
        dict(box=[17.15, 11.93, 4.4], at=[0, 0, -4.4], r=1.54, bevel=0.6, colour="#2e2e30"),
    ],
    [
        ("M7", "frame, button and two ribs"),
        ("REAR", "button straight on"),
        ("RREAR", "button of a real unit"),
        ("S3", "item 102"),
    ],
    "plastic",
    "#1a1a1b frame, #2e2e30 button",
    "satin, fine grain",
    look=dict(type="switch", style="push_push"),
    dims=dict(
        button_w=drw(17.15, "M7", "F1586", 0.1),
        button_h=drw(11.93, "M7", "F1586", 0.1),
        button_corner_r=drw(1.54, "M7", "F1586.r", 0.1),
        rib_w=drw(1.9, "M7", "F1594 to F1607", 0.3),
    ),
    motion=dict(kind="push", axis="y", travel_mm=est(3, "latching button: the printed icons show two heights", 1)),
    maker_part="100-HDJ2000-1641-HA, 403-VP9812-162-HA",
    detail=["Two upright ribs protect the button from both sides.", "Pushed in = ON, out = STANDBY."],
    build=["Frame with a rounded opening, two ribs, button with rounded edges."],
)
wall(
    "kensington_slot",
    "Security slot",
    "socket",
    dict(w=drw(5.5, "M7", "F568", 0.1), hgt=drw(9.5, "M7", "F568", 0.1), protrude=est(0.01, "level with the printed strip", 0.4)),
    [
        dict(box=[5.5, 9.5, 5], at=[0, 0, -6.6], r=2.0, bevel=0.4, colour="#202021"),
        dict(box=[3.5, 7.5, 6], at=[0, 0, -6.0], r=1.0, cut=True),
        dict(box=[3.5, 7.5, 0.1], at=[0, 0, -6.1], r=1.0, colour="#030303"),
    ],
    [("M7", "three outlines"), ("REAR", "slot over the lock mark"), ("RREAR", "slot of a real unit")],
    "opening in the case",
    "#030303 slot, #202021 edge",
    "dark, light edge",
    style="kensington",
    dims=dict(slot_w=drw(3.5, "M7", "F333", 0.1), slot_h=drw(7.5, "M7", "F333", 0.1)),
    standard="kensington-slot",
    build=["Rounded slot with a bevelled edge."],
)
wall(
    "ground_terminal",
    "SIGNAL GND terminal",
    "terminal",
    dict(
        dia=drw(10.0, "M10", "knob seen from above behind the case", 0.15),
        protrude=drw(5.31, "M10", "knob seen from above", 0.15),
    ),
    [
        dict(cyl=[4.0, 4.5], at=[0, 0, -4], colour=NICK, metal=True),
        dict(cyl=[10.0, 4.4], at=[0, 0, 0.9], bevel=0.45, colour=NICK, metal=True),
    ],
    [("M7", "circle F8"), ("REAR", "bright knob straight on"), ("RREAR", "knob of a real unit"), ("S3", "item 82")],
    "nickel-plated brass",
    NICK,
    "bright, knurled edge, flat face",
    look=dict(type="terminal", style="ground_post"),
    dims=dict(face_dia=drw(9.4, "M7", "F8", 0.1), knob_len=est(4.4, "knurled part", 0.5)),
    standard="ground-terminal-post",
    maker_part="200-S1-665-HA",
    build=["Turned knob with a straight knurl on a threaded post."],
)
wall(
    "cord_hook",
    "Hook for the power cord",
    "other",
    dict(
        w=drw(18.6, "M7", "F127", 0.15),
        hgt=drw(21.4, "M7", "z 13.3 to 34.7", 0.2),
        protrude=drw(5.9, "M10", "hook seen from above", 0.2),
    ),
    [
        dict(
            xy=[[-8.9, 10.6], [8.9, 10.6], [9.3, 6.0], [9.0, -0.6], [6.4, -10.7], [-6.4, -10.7], [-9.0, -0.6], [-9.3, 6.0]],
            h=1.9,
            at=[0, 0, 4.0],
            colour="#262627",
            round=0.6,
        ),
        dict(box=[17.8, 3.6, 5.6], at=[0, 8.6, -1.0], r=0.8, colour="#232324"),
        dict(box=[2.2, 11.5, 5.6], at=[-7.9, 4.8, -1.0], r=0.6, colour="#232324"),
        dict(box=[2.2, 11.5, 5.6], at=[7.9, 4.8, -1.0], r=0.6, colour="#232324"),
        dict(box=[13.4, 5.6, 9], at=[0, 6.9, 0.4], r=1.2, cut=True),
        dict(box=[13.4, 6.2, 0.9], at=[0, 6.9, 0.1], colour="#232324"),
    ],
    [
        ("M7", "outline"),
        ("REAR", "hook with its screw"),
        ("RREAR", "hook of a real unit"),
        ("SXREAR", "the same part on the sister unit"),
        ("S3", "item 53"),
    ],
    "black plastic",
    "#262627",
    "fine grain, satin",
    c="photo",
    look=dict(type="bracket", style="hook"),
    dims=dict(
        tongue_top_w=drw(14.87, "M7", "F117", 0.15),
        foot_w=drw(17.13, "M7", "F155", 0.15),
        screw_below_middle=drw(6.6, "M7", "F10", 0.15),
    ),
    maker_part="100-S1-3000-HA",
    detail=["The tongue stands free of the wall above the screw, so the cord can be pushed in from above."],
    build=["Tongue 1.9 mm thick with a rounded outline, held at the foot by a block with the screw in it."],
    unknown=["inner shape behind the tongue"],
)
screw(
    "screw_usb",
    "Screw of the USB socket",
    drw(3.34, "M7", "F4", 0.15),
    est(1.0, "usual flat head", 0.4),
    "602-HP1010K-181",
    [("M7", "F4"), ("REAR", "small screw in the tab above the socket")],
)
P.parts["screw_usb"]["maker_part"] = None
screw(
    "screw_hook",
    "Screw of the cord hook",
    drw(5.98, "M7", "F10", 0.1),
    est(2.0, "usual pan head", 0.5),
    "602-BTB3012-446B-HA",
    [("M7", "F10 to F12"), ("REAR", "screw in the foot of the hook"), ("S3", "item 132")],
)

# ---- what comes in the box ------------------------------------------------------------------------------------------------------------------
P.part(
    "usb_cable",
    "USB cable",
    "cable",
    dict(dia=est(5.0, "usual jacket of a USB 2.0 cable", 1), len=est(1500, "usual length of the family cable", 400)),
    dims=dict(),
    look=dict(type="cable"),
    material="PVC",
    colour="#111111",
    finish="matt",
    maker_part="408-SUB-132",
    refs=[("S2", "packing drawing with the accessories"), ("S4", "parts list")],
    build=["Cable with a USB-A and a USB-B plug."],
    unknown=["true length and thickness"],
    profile=dict(
        kind="path",
        path=[[0, 0, 2.5], [200, 0, 2.5], [260, 40, 2.5], [200, 80, 2.5], [0, 80, 2.5]],
        dia=5.0,
        base="desk",
        c="est",
        src="S2",
        tol=2,
    ),
)
P.part(
    "ac_adapter",
    "AC adapter, DC 5 V 3 A",
    "other",
    dict(
        w=est(46, "usual wall adapter of this power", 10),
        d=est(80, "usual wall adapter of this power", 15),
        h=est(33, "usual wall adapter of this power", 8),
    ),
    dims=dict(),
    look=dict(type="accessory"),
    material="plastic",
    colour="#111111",
    finish="matt",
    maker_part="411-SXMK3-957",
    refs=[("S2", "packing drawing with the accessories"), ("S4", "parts list")],
    build=["Block with plug prongs and a thin cable to a barrel plug."],
    unknown=["true size: only a picture of the spare part exists"],
)

# ======================================================================================================================
# 3. where every piece stands
# ======================================================================================================================
CX, CY = float(W) / 2, float(D) / 2
SKIN = 1.0  # thickness of the two printed strips
P.place("chassis_frame", "frame", CX, CY, 0)
P.place("bottom_case", "base", CX, CY, 0, parent="frame")
P.place("top_cover", "cover", CX, drw(169.98, "M10", "y 2.30 to 337.66", 0.1), H - 1.0, parent="frame")
P.place(
    "end_sheet",
    "end_left",
    0,
    drw(169.98, "M10", "y 2.30 to 337.66", 0.1),
    drw(21.5, "M8", "lower edge of the metal", 0.15),
    parent="cover",
)
P.place(
    "end_sheet",
    "end_right",
    W,
    drw(169.98, "M10", "y 2.30 to 337.66", 0.1),
    drw(21.5, "M8", "lower edge of the metal", 0.15),
    parent="cover",
    mirror=True,
)
P.place(
    "front_panel",
    "front_panel",
    CX,
    float(D) - DEEP - SKIN,
    drw(26.0, "M8", "middle of the field", 0.1),
    face="front",
    parent="frame",
)
P.place("rear_panel", "rear_panel", CX, DEEP + SKIN, drw(26.0, "M7", "middle of the field", 0.1), face="rear", parent="frame")
P.place(
    "fader_plate",
    "fader_plate",
    drw(332.0, "M12", "plate x 270.91 to 393.09", 0.1),
    drw(320.6, "M12", "plate y 303.56 to 337.65", 0.1),
    H - 1.0,
    parent="frame",
)
for i, (x, y) in enumerate([(x, y) for y in (26.0, 313.0) for x in (54.0, 331.5, 609.8)]):
    P.place(
        "foot",
        f"foot_{i + 1}",
        drw(x, "S3+M8", "item 45 in the isometric view and the front view", 1.0),
        drw(y, "S3", "item 45 in the isometric view", 2.0),
        0,
        parent="base",
    )
for i, (x, y) in enumerate(
    [
        (32.6, 23.3),
        (631.5, 23.3),
        (146.4, 25.8),
        (517.7, 25.8),
        (270.6, 27.3),
        (393.5, 27.3),
        (37.8, 112.1),
        (193.3, 112.1),
        (470.8, 112.1),
        (626.3, 112.1),
        (332.0, 158.2),
        (41.8, 221.0),
        (189.3, 221.0),
        (474.7, 221.0),
        (622.4, 221.0),
        (273.9, 310.8),
        (390.2, 310.8),
        (41.7, 326.7),
        (189.2, 326.7),
        (474.7, 326.7),
        (622.2, 326.7),
    ]
):
    P.place(
        "screw_bottom",
        f"screw_bottom_{i + 1}",
        drw(x, "S3", "axis line of item 122 and its post in the isometric view", 1.0),
        drw(y, "S3", "axis line of item 122 and its post in the isometric view", 1.0),
        est(9.0, "head on the floor of a well as deep as on the sister unit", 3),
        face="bottom",
        parent="base",
    )
TOPS = [
    (9.4, 10.4),
    (155.3, 10.4),
    (116.2, 79.6),
    (9.4, 106.8),
    (46.5, 106.8),
    (185.6, 107.0),
    (46.8, 213.8),
    (185.6, 213.8),
    (9.4, 218.9),
    (116.0, 262.0),
    (116.0, 333.1),
    (9.4, 329.2),
    (222.7, 329.6),
    (270.2, 10.4),
    (393.0, 10.4),
    (270.4, 171.5),
    (393.1, 171.5),
    (331.9, 291.6),
    (263.3, 320.2),
    (400.5, 320.4),
    (440.8, 329.4),
    (507.0, 10.0),
    (546.5, 79.0),
    (477.0, 106.8),
    (616.5, 106.8),
    (653.5, 10.0),
    (653.8, 106.8),
    (477.5, 213.8),
    (616.8, 213.8),
    (654.0, 218.5),
    (547.5, 262.0),
    (547.5, 333.0),
    (654.0, 329.0),
]
for i, (x, y) in enumerate(TOPS):
    P.place(
        "screw_top",
        f"screw_top_{i + 1}",
        photo(x, "TOP", "dark round head on the flattened photo", 0.3),
        photo(y, "TOP", "dark round head on the flattened photo", 0.3),
        H,
        face="top",
        parent="cover",
    )
for i, (x, y) in enumerate([(278.0, 320.2), (385.6, 320.4)]):
    P.place(
        "screw_plate",
        f"screw_plate_{i + 1}",
        photo(x, "TOP", "dark round head", 0.3),
        photo(y, "TOP", "dark round head", 0.3),
        H,
        face="top",
        parent="fader_plate",
    )
for i, (x, z) in enumerate([(70.5, 20.9), (332.0, 21.2)]):
    P.place(
        "screw_wall",
        f"screw_front_{i + 1}",
        photo(x, "FRONT", "head in a round recess", 0.2),
        float(D) - DEEP - 1.0,
        photo(z, "FRONT", "head in a round recess", 0.2),
        face="front",
        parent="front_panel",
    )
for i, (x, z) in enumerate([(116.9, 14.8), (231.2, 14.8), (347.0, 14.9), (461.8, 15.0)]):
    P.place(
        "screw_wall",
        f"screw_rear_{i + 1}",
        photo(x, "REAR", "head in a round recess", 0.2),
        DEEP + 1.0,
        photo(z, "REAR", "head in a round recess", 0.2),
        face="rear",
        parent="rear_panel",
    )

# ---- both decks: left from the large drawing of p.10, right from the whole view of p.9 ----------------------------------------------------
FX = [
    ("fx_level_1", "F2382", "F16870"),
    ("fx_level_2", "F2384", "F16871"),
    ("fx_level_3", "F2386", "F16872"),
    ("release_fx", "F2388", "F16873"),
]
at_ = lambda s, k, t: K[k] if s == "deck_left" else T[t]
near = lambda s, x, y: (drw(x, "M10", "middle on p.10", 0.1), drw(y, "M10", "middle on p.10", 0.1)) if s == "deck_left" else None
for s, n, decks in (("deck_left", 1, (1, 3)), ("deck_right", 2, (2, 4))):
    L = s == "deck_left"
    a = lambda k, t: K[k] if L else T[t]
    dx = 0.0 if L else DX
    side = "Left" if L else "Right"
    ref = lambda q: dict(manual_ref=q)
    # effect section
    for i, (id, k, t) in enumerate(FX):
        if i < 3:
            P.put(
                "fx_knob",
                f"{s}.{id}",
                a(k, t),
                s,
                f"FX{n} level {i + 1}",
                label=str(i + 1),
                scale=dict(dots=9, r_mm=9.83, end_marks_deg=[-150, 150]),
                **ref("effect 1"),
            )
        else:
            P.put(
                "fx_encoder",
                f"{s}.{id}",
                a(k, t),
                s,
                f"FX{n} release effect, turn to choose, press to play",
                label="RELEASE FX",
                sublabel="TIME",
                scale=dict(dots=12, r_mm=9.83),
                **ref("effect 2"),
            )
    for i, (k, t) in enumerate((("F2606", "F17096"), ("F2611", "F17101"), ("F2613", "F17103"))):
        P.put(
            "key_fx",
            f"{s}.fx_on_{i + 1}",
            a(k, t),
            s,
            f"FX{n} effect {i + 1} on",
            cap_text="ON",
            sublabel="FX SELECT",
            group_label=f"FX{n}",
            **ref("effect 3"),
        )
    P.put(
        "key_beat",
        f"{s}.beat_less",
        a("F2594", "F17084"),
        s,
        "Beat, shorter",
        cap_text="◄",
        label="BEAT",
        sublabel="AUTO",
        **ref("effect 4"),
    )
    P.put(
        "key_beat",
        f"{s}.beat_more",
        a("F2596", "F17086"),
        s,
        "Beat, longer",
        cap_text="►",
        label="BEAT",
        sublabel="TAP",
        **ref("effect 5"),
    )
    P.place("key_bridge", f"{s}.bridge_beat", a("F2603", "F17093").x, a("F2603", "F17093").y, H, parent="frame")
    if L:
        P.put(
            "key_panel",
            f"{s}.fx_panel",
            K["F464"],
            s,
            "FX panel in the software",
            label="FX PANEL",
            sublabel="SAMPLER PANEL",
            **ref("deck t"),
        )
    # rear rows
    P.place("needle_bezel", f"{s}.needle_trough", a("F116", "F17129").x, a("F116", "F17129").y, H, parent="frame")
    P.put(
        "needle_strip",
        f"{s}.needle",
        a("F2285", "F17155"),
        s,
        "Needle search strip",
        label="NEEDLE SEARCH",
        z_base=float(H) - 2.0,
        **ref("deck 2"),
    )
    P.place("well_slip", f"{s}.well_slip", a("F1268", "F16766").x, a("F1268", "F16766").y, H, parent="frame")
    P.put(
        "key_slip_reverse",
        f"{s}.slip_reverse",
        a("F1264", "F16762"),
        s,
        "Slip reverse",
        label="SLIP REVERSE",
        sublabel="REVERSE",
        **ref("deck s"),
    )
    P.place("well_tempo", f"{s}.well_tempo", a("F1962", "F17320").x, a("F1962", "F17320").y, H, parent="frame")
    P.put(
        "key_slip_reverse",
        f"{s}.master_tempo",
        (a("F1962", "F17320").x, a("F1962", "F17320").y),
        s,
        "Master tempo",
        label="MASTER TEMPO",
        sublabel="TEMPO RANGE",
        **ref("deck 4"),
    )
    # left column
    P.put(
        "key_panel",
        f"{s}.grid_adjust",
        a("F1269", "F16767"),
        s,
        "Beat grid adjust",
        label="ADJUST",
        sublabel="1/2X",
        group_label="GRID",
        **ref("deck p"),
    )
    P.put(
        "key_panel",
        f"{s}.grid_slide",
        a("F1271", "F16769"),
        s,
        "Beat grid slide",
        label="SLIDE",
        sublabel="2X",
        group_label="GRID",
        **ref("deck q"),
    )
    P.place("deck_field", f"{s}.deck_field", a("F135", "F16683").x, a("F135", "F16683").y, H - 1.15, parent="frame")
    for q, k, t in ((0, "F1275", "F16695"), (1, "F1279", "F16698")):
        P.put(
            "key_deck",
            f"{s}.deck_{decks[q]}",
            a(k, t),
            s,
            f"Deck {decks[q]}",
            cap_text=str(decks[q]),
            group_label="DUAL DECK",
            light="#4fb4ff" if q == 0 else "#e9f0ff",
            **ref("deck o"),
        )
    P.place("well_shift", f"{s}.well_shift", a("F1341", "F16438").x, a("F1341", "F16438").y, H, parent="frame")
    P.put("key_shift", f"{s}.shift", a("F1331", "F16428"), s, "Shift", cap_text="SHIFT", **ref("deck n"))
    # round keys
    for id, name, x, x9, y, word, sub, r in (
        ("quantize", "Quantize", 50.13, 481.94, 229.38, "QUANTIZE", None, "deck u"),
        ("slip", "Slip", 182.01, 613.60, 95.50, "SLIP", "VINYL", "deck r"),
    ):
        q = (
            drw(x if L else x9, "M10" if L else "M9", "middle of five circles", 0.15),
            drw(y, "M10", "middle of five circles", 0.1),
        )
        P.place("ring_round", f"{s}.ring_{id}", q[0], q[1], H, parent="frame")
        P.put("key_round", f"{s}.{id}", q, s, name, label=word, **({"sublabel": sub} if sub else {}), **ref(r))
    q = (
        drw(182.02 if L else 613.59, "M10" if L else "M9", "middle of four circles", 0.15),
        drw(229.37, "M10", "middle of four circles", 0.1),
    )
    P.place("ring_capture", f"{s}.ring_capture", q[0], q[1], H, parent="frame")
    P.put("key_capture", f"{s}.capture", q, s, "Capture", label="CAPTURE", sublabel="SLICER CAPTURE", **ref("deck b"))
    P.put(
        "key_overdub",
        f"{s}.overdub",
        (a("F1651", "F17581").x, a("F1651", "F17581").y),
        s,
        "Sequencer overdub",
        label="OVERDUB",
        sublabel="SAVE",
        group_label="SEQUENCER",
        **ref("deck c"),
    )
    P.put(
        "key_start",
        f"{s}.start",
        (a("F1655", "F17585").x, a("F1655", "F17585").y),
        s,
        "Sequencer start",
        label="START",
        sublabel="SLOT",
        group_label="SEQUENCER",
        **ref("deck d"),
    )
    # SYNC, CUE, PLAY
    for id, part, ring_, name, x, y, kw in (
        ("sync", "key_sync", "ring_sync", "Sync", 25.74, 243.10, dict(cap_text="SYNC", sublabel="MASTER", manual_ref="deck m")),
        ("cue", "key_cue", "ring_transport", "Cue", 25.74, 277.26, dict(cap_text="CUE", sublabel="◄◄", manual_ref="deck l")),
        ("play", "key_play", "ring_transport", "Play / pause", 25.74, 317.26, dict(cap_icon="play_pause", manual_ref="deck k")),
    ):
        q = (
            drw(x + (0 if L else 431.5), "M10" if L else "M9", "middle of the circles", 0.1),
            drw(y, "M10", "middle of the circles", 0.1),
        )
        P.place(ring_, f"{s}.ring_{id}", q[0], q[1], H, parent="frame")
        P.put(part, f"{s}.{id}", q, s, name, **kw)
    # jog wheel
    jx, jy = (JX, JY) if L else (drw(547.773, "M9", "middle of the circles", 0.1), JY)
    P.place("jog_ring", f"{s}.jog_ring", jx, jy, H, parent="cover")
    P.put("jog_rim", f"{s}.jog", (jx, jy), s, "Jog wheel", **ref("deck 1"))
    P.place("jog_plate", f"{s}.jog_plate", jx, jy, H + 13.9, parent=f"{s}.jog")
    P.put("jog_display", f"{s}.jog_display", (jx, jy), s, "Jog display", z_base=float(H) + 13.4, manual_ref="jog display 1 and 2")
    # tempo
    P.place(
        "slot_felt_tempo",
        f"{s}.tempo_felt",
        drw(209.5 + dx, "M10", "slot x 208.0 to 211.0", 0.15),
        drw(150.0, "M10", "slot y 96.6 to 203.4", 0.2),
        H - 3.0,
        parent="frame",
    )
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        (drw(210.1 + dx, "M10", "cap", 0.15), drw(149.94, "M10", "middle line of the scale", 0.1)),
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(
            x=drw(209.5 + dx, "M10", "slot", 0.15),
            y0=drw(96.6, "M10", "slot", 0.3),
            y1=drw(203.4, "M10", "slot", 0.3),
            w=drw(3.0, "M10", "slot", 0.15),
        ),
        scale=dict(x0=200.1 + dx, x1=220.1 + dx, y0=99.95, y1=199.94, ticks=21, major_every=10, line_mm=0.5, major_line_mm=1.0),
        **ref("deck 3"),
    )
    P.put(
        "tempo_lamp",
        f"{s}.takeover_up",
        (drw(196.47 + dx, "M10", "F1831", 0.1), drw(104.6, "M10", "F1831", 0.1)),
        s,
        "Takeover lamp, upward",
        z_base=float(H) - 1.0,
        **ref("deck 5"),
    )
    P.put(
        "tempo_lamp",
        f"{s}.takeover_down",
        (drw(196.47 + dx, "M10", "lower lamp", 0.1), drw(195.4, "M10", "lower lamp", 0.1)),
        s,
        "Takeover lamp, downward",
        z_base=float(H) - 1.0,
        rot_deg=180,
        **ref("deck 5"),
    )
    # pads
    for i, (k, t, word, sub, id, r) in enumerate(
        (
            ("F1529", "F16626", "HOT CUE", "BEAT JUMP", "hot_cue", "deck e"),
            ("F1531", "F16628", "PAD FX 1", "PAD FX 2", "pad_fx_1", "deck f"),
            ("F1533", "F16630", "SLICER", "SLICER LOOP", "slicer", "deck g"),
            ("F1535", "F16632", "SAMPLER", "VELOCITY SAMPLER", "sampler", "deck h"),
        )
    ):
        P.put(
            "key_mode",
            f"{s}.mode_{id}",
            a(k, t),
            s,
            f"{word.title()} mode",
            cap_text=word,
            sublabel=sub,
            group_label="PAD MODE",
            **ref(r),
        )
    for i, (k, t) in enumerate(
        (
            ("F1497", "F16594"),
            ("F1513", "F16610"),
            ("F1465", "F16562"),
            ("F1481", "F16578"),
            ("F1505", "F16602"),
            ("F1521", "F16618"),
            ("F1473", "F16570"),
            ("F1489", "F16586"),
        )
    ):
        P.put("pad", f"{s}.pad_{i + 1}", a(k, t), s, f"Pad {i + 1}", **ref("deck i"))
    # loop section
    P.put(
        "key_autoloop",
        f"{s}.auto_beat_loop",
        a("F1762", "F17434"),
        s,
        "Auto beat loop",
        cap_text="AUTO BEAT LOOP",
        sublabel="ACTIVE LOOP",
        group_label="LOOP",
        **ref("deck 6"),
    )
    P.put(
        "key_loop",
        f"{s}.loop_half",
        a("F1784", "F17456"),
        s,
        "Loop, half as long",
        cap_text="1/2X",
        label="BEAT",
        sublabel="LOOP MOVE",
        group_label="LOOP",
        **ref("deck 7"),
    )
    P.put(
        "key_loop",
        f"{s}.loop_double",
        a("F1786", "F17458"),
        s,
        "Loop, twice as long",
        cap_text="2X",
        label="BEAT",
        sublabel="LOOP MOVE",
        group_label="LOOP",
        **ref("deck 8"),
    )
    P.put(
        "key_inout",
        f"{s}.loop_in",
        a("F1794", "F17466"),
        s,
        "Loop in, hold for a 4 beat loop",
        cap_text="IN",
        label="4 BEAT",
        sublabel="RE-TRIGGER",
        group_label="LOOP",
        **ref("deck 9"),
    )
    P.put(
        "key_inout",
        f"{s}.loop_out",
        a("F1796", "F17468"),
        s,
        "Loop out",
        cap_text="OUT",
        sublabel="RELOOP/EXIT",
        group_label="LOOP",
        **ref("deck a"),
    )
    P.put(
        "key_param",
        f"{s}.param_left",
        a("F1804", "F17476"),
        s,
        "Parameter, down",
        cap_text="◄",
        label="PARAMETER1",
        sublabel="PARAMETER2",
        **ref("deck j"),
    )
    P.put(
        "key_param_right",
        f"{s}.param_right",
        a("F1806", "F17478"),
        s,
        "Parameter, up",
        cap_text="►",
        label="PARAMETER1",
        sublabel="PARAMETER2",
        **ref("deck j"),
    )
    for id, k, t in (("loop", "F1793", "F17465"), ("inout", "F1803", "F17475"), ("param", "F1813", "F17485")):
        P.place("key_bridge", f"{s}.bridge_{id}", a(k, t).x, a(k, t).y, H, parent="frame")

# ---- mixer ---------------------------------------------------------------------------------------------------------------------------------
m = "mixer"
CH = (3, 1, 2, 4)
c_ = lambda x, y, how, tol=0.1, src="M12": (drw(x, src, how, tol), drw(y, src, how, tol))
for c, k, sub in zip(CH, ("F3396", "F3436", "F13092", "F13119"), ("TRACK#", "BPM", "TRACK TITLE", "ARTIST")):
    P.put(
        "key_load",
        f"{m}.load_{c}",
        M[k],
        m,
        f"Load, deck {c}",
        cap_text="LOAD",
        label="INST. DOUBLES",
        sublabel=sub,
        light="#4fb4ff" if c in (1, 2) else "#e9f0ff",
        manual_ref="browser 1",
    )
P.put("browse_knob", f"{m}.browse", M["F3947"], m, "Rotary selector, press to change the list", manual_ref="browser 2")
for c, one, two in zip(CH, ("F3405", "F6347", "F10697", "F13064"), ("F3408", "F6350", "F10700", "F13067")):
    for n, k in ((1, one), (2, two)):
        P.put(
            "key_fx_assign",
            f"{m}.fx{n}_ch{c}",
            M[k],
            m,
            f"FX{n} to channel {c}",
            cap_text=str(n),
            label="FX",
            manual_ref=f"mixer {n}",
        )
P.put("key_back", f"{m}.back", M["F3908"], m, "Back", label="BACK", sublabel="AREA", manual_ref="browser 3")
P.put(
    "key_back", f"{m}.tag_track", M["F3910"], m, "Tag track", label="TAG TRACK", sublabel="RELATED TRACKS", manual_ref="browser 4"
)
KN = dict(
    trim=("TRIM", "Trim", 59.89, "mixer 3"),
    hi=("HI", "High", 87.89, "mixer 4"),
    mid=("MID", "Middle", 115.88, "mixer 4"),
    low=("LOW", "Low", 143.88, "mixer 4"),
)
KX = {3: 250.02, 1: 291.01, 2: 373.04, 4: 413.60}
for id, (word, name, y, r) in KN.items():
    for c in CH:
        P.put(
            "knob",
            f"{m}.{id}_{c}",
            c_(KX[c], y, "middle of the foot ring"),
            m,
            f"{name}, channel {c}",
            label=word,
            scale=dict(dots=9, r_mm=9.83, end_marks_deg=[-150, 150], **({} if id == "trim" else dict(centre_mark=True))),
            manual_ref=r,
        )
for c in CH:
    x = (
        photo(290.9, "TOP", "silver knob on the flattened photo; the manual draws it at 290.23, 0.8 mm too far left", 0.25)
        if c == 1
        else drw({3: 250.01, 2: 373.04, 4: 413.60}[c], "M12", "middle of the scale", 0.1)
    )
    P.put(
        "knob_filter",
        f"{m}.color_{c}",
        (x, drw(172.18, "M12", "middle of the scale", 0.2)),
        m,
        f"Color, channel {c}",
        label="SOUND COLOR FX",
        scale=dict(arc=True, arc_r_mm=9.78, end_marks=["LOW", "HI"]),
        manual_ref="mixer 6",
    )
P.put(
    "knob",
    f"{m}.master_level",
    M["F588"],
    m,
    "Master level",
    label="MASTER LEVEL",
    scale=dict(dots=6, r_mm=9.83, end_marks_deg=[-150, 150]),
    manual_ref="mixer c",
)
P.put(
    "knob",
    f"{m}.booth_level",
    M["F586"],
    m,
    "Booth monitor level",
    label="BOOTH MONITOR LEVEL",
    scale=dict(dots=9, r_mm=9.83, end_marks_deg=[-150, 150]),
    manual_ref="mixer e",
)
LEDS = ["#ff4a3a", "#ff9a2e", "#ff9a2e", "#ff9a2e"] + ["#b8f03c"] * 6
for c, k in zip(CH, ("F358", "F359", None, None)):
    x = M[k].x if k else drw({2: 389.60, 4: 430.59}[c], "M12", "middle of the window", 0.1)
    P.put(
        "meter_lens",
        f"{m}.level_{c}",
        (x, drw(115.39, "M12", "middle of the window", 0.1)),
        m,
        f"Level, channel {c}",
        leds=dict(count=10, pitch=7.0, y0=83.89, columns=[round(float(x), 2)], w=1.5, d=5.0, colors=LEDS, shape="rect"),
        manual_ref="mixer 5",
    )
for id, k in (("l", "F357"), ("r", "F356")):
    P.put(
        "meter_lens_master",
        f"{m}.master_{id}",
        M[k],
        m,
        f'Master level, {"left" if id == "l" else "right"}',
        label=id.upper(),
        leds=dict(
            count=5,
            pitch=7.0,
            y0=83.89,
            columns=[round(float(M[k].x), 2)],
            w=1.5,
            d=5.0,
            colors=["#ff4a3a", "#ff9a2e", "#b8f03c", "#b8f03c", "#b8f03c"],
            shape="rect",
        ),
        manual_ref="mixer d",
    )
for id, k in (("noise", "F6357"), ("crush", "F6361"), ("pitch", "F6359"), ("filter", "F6363")):
    P.put(
        "key_sfx",
        f"{m}.{id}",
        M[k],
        m,
        f"Sound color FX: {id}",
        cap_text=id.upper(),
        group_label="SOUND COLOR FX",
        manual_ref="mixer f",
    )
for c, k in zip(CH, ("F3457", "F3462", "F3501", "F3508")):
    P.put(
        "key_cue_ch",
        f"{m}.cue_{c}",
        M[k],
        m,
        f"Headphones cue, channel {c}",
        cap_text="CUE",
        sublabel="TAP",
        **({"label": "MIC TALK OVER"} if c in (3, 4) else {}),
        manual_ref="mixer 7" if c in (3, 4) else "mixer 8",
    )
P.put("key_cue_master", f"{m}.cue_master", M["F3506"], m, "Headphones cue, master", cap_text="MASTER CUE", manual_ref="mixer g")
P.put(
    "key_sampler",
    f"{m}.sampler_sync",
    M["F3923"],
    m,
    "Sampler sync",
    cap_text="SYNC",
    sublabel="MASTER",
    group_label="SAMPLER",
    light=RED,
    manual_ref="mixer h",
)
P.put(
    "key_sampler",
    f"{m}.sampler_cue",
    M["F3925"],
    m,
    "Sampler cue",
    cap_text="CUE",
    sublabel="TAP",
    group_label="SAMPLER",
    light=AMBER,
    manual_ref="mixer i",
)
for c, x in zip(CH, (250.01, 291.02, 372.94, 413.90)):
    P.place(
        "slot_felt_channel",
        f"{m}.felt_{c}",
        drw(x, "M12", "middle of the slot", 0.1),
        drw(239.95, "M12", "slot y 213.97 to 265.93", 0.3),
        H - 3.0,
        parent="frame",
    )
    P.put(
        "fader_cap",
        f"{m}.fader_{c}",
        (drw(x, "M12", "middle of the scale lines", 0.1), drw(262.43, "M12", "cap drawn at the lower end", 0.1)),
        m,
        f"Channel fader {c}",
        label=f"{c}",
        sublabel="CH FADER START",
        slot=dict(
            x=drw(x, "M12", "slot", 0.1),
            y0=drw(213.97, "M12", "slot", 0.2),
            y1=drw(265.93, "M12", "slot, as far below the lowest line as above the highest", 0.5),
            w=drw(3.0, "M12", "slot", 0.1),
        ),
        scale=dict(x0=x - 12.9, x1=x + 12.9, y0=217.44, y1=262.43, ticks=11, major_every=10, line_mm=0.5, major_line_mm=1.0),
        manual_ref="mixer 9",
    )
P.place(
    "slot_felt_sampler",
    f"{m}.felt_sampler",
    drw(332.0, "M12", "middle of the slot", 0.1),
    drw(247.45, "M12", "slot y 228.97 to 265.93", 0.4),
    H - 3.0,
    parent="frame",
)
P.put(
    "fader_cap",
    f"{m}.sampler_volume",
    (drw(332.0, "M12", "middle of the scale lines", 0.1), drw(262.43, "M12", "cap drawn at the lower end", 0.1)),
    m,
    "Sampler volume",
    label="SAMPLER",
    slot=dict(
        x=drw(332.0, "M12", "slot", 0.1),
        y0=drw(228.97, "M12", "slot", 0.2),
        y1=drw(265.93, "M12", "slot", 0.5),
        w=drw(3.0, "M12", "slot", 0.1),
    ),
    manual_ref="mixer j",
)
for c, x in zip(CH, (250.02, 291.11, 372.98, 413.97)):
    P.put(
        "assign_switch",
        f"{m}.assign_{c}",
        (drw(x, "M12", "middle of the frame", 0.1), drw(286.11, "M12", "middle of the frame", 0.1)),
        m,
        f"Crossfader assign, channel {c}",
        label="CROSS FADER ASSIGN" if c in (1, 2) else "A THRU B",
        manual_ref="mixer a",
    )
P.place(
    "slot_felt_cross",
    f"{m}.felt_cross",
    drw(331.75, "M12", "slot x 305.49 to 358.0", 0.2),
    drw(320.42, "M12", "middle of the slot", 0.1),
    H - 3.0,
    parent="frame",
)
XF = (drw(332.08, "M12", "cap", 0.1), drw(320.39, "M12", "cap", 0.1))
P.place("fader_cap", f"{m}.crossfader_cap", XF[0], XF[1], H, rot=90, parent="fader_plate")
P.control_of(
    [f"{m}.crossfader_cap"],
    f"{m}.crossfader",
    XF,
    m,
    "Crossfader",
    "crossfader",
    src="M12",
    tol=0.1,
    orientation="horizontal",
    cap=dict(w=9.07, d=20.94, h=16.09, color="#111112", finish="satin", line=True, line_color="#f4f4f4"),
    slot=dict(
        y=drw(320.42, "M12", "slot", 0.1),
        x0=drw(305.49, "M12", "slot", 0.2),
        x1=drw(358.0, "M12", "slot", 0.2),
        w=drw(3.0, "M12", "slot", 0.1),
    ),
    scale=dict(x0=310.51, x1=353.5, y0=307.52, y1=333.32, ticks=11, major_every=5, line_mm=0.5, major_line_mm=1.0),
    manual_ref="mixer b",
)

# ---- front wall ------------------------------------------------------------------------------------------------------------------------------
f_ = lambda s, z=None: (s.x, s.z)
SINKF = float(D) - float(DEEP)
P.put(
    "jack_635",
    "front.phones_635",
    f_(F["F1125"]),
    "front",
    "Headphones, 6.35 mm",
    face="front",
    group_label="HEADPHONES",
    manual_ref="front 1",
)
P.put(
    "jack_35",
    "front.phones_35",
    f_(F["F662"]),
    "front",
    "Headphones, 3.5 mm",
    face="front",
    group_label="HEADPHONES",
    manual_ref="front 1",
)
for id, name, word, k, r in (
    ("phones_level", "Headphones level", "LEVEL", "F689", "front 2"),
    ("phones_mix", "Headphones mix", "MIXING", "F688", "front 3"),
    ("curve", "Crossfader curve", "CROSS FADER CURVE", "F687", "front 6"),
):
    P.place("knob_cup", f"front.cup_{id}", F[k].x, D, F[k].z, face="front", parent="front_panel")
    P.put("knob", f"front.{id}", f_(F[k]), "front", name, face="front", label=word, face_y=float(D) - CUPD, manual_ref=r)
for c, k, words in (
    (3, "F1186", ["PC", "MIC1", "CD"]),
    (1, "F1203", ["PC", "PHONO", "LINE"]),
    (2, "F1220", ["PC", "PHONO", "LINE"]),
    (4, "F1237", ["PC", "MIC2", "CD"]),
):
    P.put(
        "input_switch",
        f"front.input_{c}",
        f_(F[k]),
        "front",
        f"Input select, channel {c}",
        face="front",
        label=f"CH{c}",
        group_label="INPUT SELECT",
        positions=words,
        face_y=SINKF,
        manual_ref="front 4" if c in (3, 4) else "front 5",
    )


# ---- rear wall -------------------------------------------------------------------------------------------------------------------------------
def rear(part, id, at, name, r, **kw):
    P.put(part, f"rear.{id}", at, "rear", name, face="rear", manual_ref=f"rear {r}", **kw)


b_ = lambda x, z, how="middle of the circles", tol=0.1: (drw(x, "M7", how, tol), drw(z, "M7", how, tol))
P.place(
    "cord_hook",
    "rear.cord_hook",
    drw(34.04, "M7", "middle of the outline", 0.1),
    0,
    drw(24.0, "M7", "z 13.3 to 34.7", 0.2),
    face="rear",
    parent="rear_panel",
    note="manual rear d",
)
P.place(
    "screw_hook",
    "rear.hook_screw",
    drw(34.04, "M7", "F10", 0.1),
    est(-1.2, "on the foot of the hook", 1.0),
    drw(17.40, "M7", "F10", 0.1),
    face="rear",
    parent="rear.cord_hook",
)
rear(
    "dc_jack", "dc_in", (B["F205"].x, drw(17.9, "M7", "middle of the block", 0.1)), "DC IN 5 V", "c", label="DC IN", sublabel="5V"
)
rear("power_switch", "power", (B["F1608"].x, B["F1608"].z), "STANDBY/ON", "b", label="ON", sublabel="STANDBY")
rear("usb_b", "usb", (B["F330"].x, drw(17.5, "M7", "middle of the shell", 0.1)), "USB", "a", label="USB")
P.place("screw_usb", "rear.usb_screw", B["F4"].x, DEEP + 0.6, B["F4"].z, face="rear", parent="rear.usb")
rear("kensington_slot", "lock", (B["F568"].x, B["F568"].z), "Security slot", "9")
rear("mic1_combo", "mic1", (B["F1618"].x, B["F1618"].z), "Microphone 1, XLR or 6.35 mm", "8", label="MIC1")
rear("ground_terminal", "ground", (B["F8"].x, B["F8"].z), "Ground", "7", label="SIGNAL GND")
for id, name, xs, z, word, r, group in (
    ("cd_ch3", "CD input, channel 3", (243.05, 257.00), 18.75, "CD", "5", "CH3"),
    ("line_ch1", "Phono/line input, channel 1", (284.07, 298.02), 18.90, "PHONO/LINE", "6", "CH1"),
    ("line_ch2", "Phono/line input, channel 2", (366.15, 380.10), 18.81, "PHONO/LINE", "6", "CH2"),
    ("cd_ch4", "CD input, channel 4", (406.96, 420.90), 18.86, "CD", "5", "CH4"),
    ("master2", "Master out 2, RCA", (524.99, 538.94), 18.81, "MASTER OUT2", "2", None),
):
    P.place(
        "rca_housing",
        f"rear.{id}_body",
        drw(sum(xs) / 2, "M7", "middle of the pair", 0.1),
        0,
        drw(z, "M7", "middle of the pair", 0.1),
        face="rear",
        parent="rear_panel",
    )
    for lr, x in (("l", xs[0]), ("r", xs[1])):
        rear(
            "rca" if lr == "l" else "rca_red",
            f"{id}_{lr}",
            b_(x, z),
            f'{name}, {"left" if lr == "l" else "right"}',
            r,
            label=word,
            sublabel=lr.upper(),
            **({"group_label": group} if group else {}),
        )
rear("jack_rear", "mic2", b_(441.51, 19.0), "Microphone 2, 6.35 mm", "4", label="MIC2")
for lr, x in (("l", 485.43), ("r", 504.49)):
    rear(
        "jack_rear",
        f"booth_{lr}",
        b_(x, 19.0),
        f'Booth out, {"left" if lr == "l" else "right"}, 6.35 mm TRS',
        "3",
        label="BOOTH OUT",
        sublabel=lr.upper(),
    )
for lr, x in (("l", 576.97), ("r", 613.47)):
    rear(
        "xlr_out",
        f"master1_{lr}",
        b_(x, 19.8, "middle of the ring"),
        f'Master out 1, {"left" if lr == "l" else "right"}, XLR',
        "1",
        label="MASTER OUT1",
        sublabel=lr.upper(),
    )

# ---- in the box ---------------------------------------------------------------------------------------------------------------------------------
P.place("usb_cable", "usb_cable", 760, 60, 0, shown=False, note="supplied with the unit")
P.place("ac_adapter", "ac_adapter", 780, 220, 0, shown=False, note="supplied with the unit")

# ======================================================================================================================
# 4. all printing; word boxes were measured on the letter outlines of the manual drawings (raw/work/words)
# ======================================================================================================================
WORDS = {f[:-5]: json.load(open(f"{P.raw}/work/words/{f}")) for f in os.listdir(f"{P.raw}/work/words") if f.endswith(".json")}
PAGE = dict(dA="M10", dB="M10", dC="M10", mA="M12", mB="M12", fA="M8", fB="M8", rA="M7", rB="M7", rC="M7")
WALL = dict(fA="front", fB="front", rA="rear", rB="rear", rC="rear")
TAG, INK, LAMP = "#b9babd", "#17171a", "#c9ccd0"
CUE_, GO = "#ffb42c", "#b9f000"


def span(g, ids):
    q = [WORDS[g][i] for i in ids]
    return [min(b[0] for b in q), min(b[1] for b in q), max(b[2] for b in q), max(b[3] for b in q)]


def as_shape(r, src, name="letter outlines"):
    return Shape(
        dict(x0=r[0], y0=r[1], x1=r[2], y1=r[3], x=(r[0] + r[2]) / 2, y=(r[1] + r[3]) / 2, w=r[2] - r[0], h=r[3] - r[1]),
        src,
        "drw",
        0.1,
        name,
    )


# the right deck is drawn on its own on p.9: find each word there and take its true place
RIGHT = [f for f in T.F.values() if f["x0"] > 434.5]
LEFT = [f for f in K.F.values()]


def to_right(r, near_dx=431.54):
    """distance from this spot of the left deck to the same print on the right one"""
    L = []
    for f in LEFT:
        if (
            f["x0"] >= r[0] - 0.05
            and f["x1"] <= r[2] + 0.05
            and f["y0"] >= r[1] - 0.05
            and f["y1"] <= r[3] + 0.05
            and max(f["w"], f["h"]) > 0.4
        ):
            hit = [
                g
                for g in RIGHT
                if abs(g["w"] - f["w"]) < 0.04
                and abs(g["h"] - f["h"]) < 0.04
                and abs(g["x"] - f["x"] - near_dx) < 0.9
                and abs(g["y"] - f["y"]) < 0.4
            ]
            if hit:
                g = min(hit, key=lambda g: abs(g["x"] - f["x"] - near_dx) + abs(g["y"] - f["y"]))
                L.append((g["x"] - f["x"], g["y"] - f["y"]))
    if not L:
        return None
    L.sort()
    return round(L[len(L) // 2][0], 2), round(sorted(q[1] for q in L)[len(L) // 2], 2)


FAR = []
# prints whose letters are drawn a little different on p.9: left box -> right box, both measured
KNOWN = {
    (161.89, 32.92, 172.22, 35.86): (593.44, 32.86, 604.00, 35.86),
    (165.05, 33.43, 171.44, 35.37): (596.43, 33.35, 603.02, 35.39),
    (162.5, 33.31, 164.75, 35.34): (594.14, 33.26, 596.44, 35.33),
    (199.16, 279.82, 214.5, 281.8): (630.30, 279.80, 646.67, 281.88),
    (195.65, 280.06, 197.49, 281.53): (626.54, 280.04, 628.51, 281.62),
    (216.1, 280.06, 217.94, 281.53): (648.37, 280.04, 650.33, 281.62),
}


def move(r, s, dx=None):
    """rect of the left deck -> the same print on deck s"""
    if s == "deck_left":
        return list(r)
    if tuple(round(float(v), 2) for v in r) in KNOWN:
        return list(KNOWN[tuple(round(float(v), 2) for v in r)])
    q = to_right(r) if dx is None else (dx, 0)
    if q is None:
        FAR.append([round(v, 2) for v in r])
        q = (431.54, 0)
    return [round(r[0] + q[0], 2), round(r[1] + q[1], 2), round(r[2] + q[0], 2), round(r[3] + q[1], 2)]


def say(text, g, *ids, s="deck_left", color=WHITE, box=None, **kw):
    """a printed word; its box comes from the outlines of its letters"""
    r = move(box or span(g, ids), s)
    src = PAGE[g] if s == "deck_left" else "M9"
    P.text(text, as_shape(r, src), face=WALL.get(g, "top"), color=color, **kw)
    return r


def tag(r, src="M10", s="deck_left", color=TAG, corner=0.25, **kw):
    r = move(r, s)
    P.print("printed_fill", r, src if s == "deck_left" else "M9", color=color, corner_r=corner, **kw)
    return r


def around(x, y, w, h):
    return [round(x - w / 2, 2), round(y - h / 2, 2), round(x + w / 2, 2), round(y + h / 2, 2)]


def filled(outlines, src, color=WHITE, face="top", step=0.12, **kw):
    """a filled shape with any outline: fine strokes for the builder, the outline itself for everybody else"""
    pts = [p for o in outlines for p in o]
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    L, n = [], max(1, round((y1 - y0) / step))
    for i in range(n):
        y = y0 + (y1 - y0) * (i + 0.5) / n
        X = []
        for o in outlines:
            for (ax, ay), (bx, by) in zip(o, o[1:] + o[:1]):
                if (ay <= y) != (by <= y):
                    X.append(ax + (y - ay) * (bx - ax) / (by - ay))
        X.sort()
        L += [[round(a, 2), round(y, 2), round(b, 2), round(y, 2)] for a, b in zip(X[::2], X[1::2]) if b - a > 0.03]
    if L:
        P.print(
            "printed_lines",
            [min(p[0] for p in pts), y0, max(p[0] for p in pts), y1],
            src,
            face=face,
            points=L,
            line_mm=round((y1 - y0) / n + 0.03, 2),
            color=color,
            outline=[[[round(a, 2), round(b, 2)] for a, b in o] for o in outlines],
            note="filled shape; the strokes only fill its outline",
            **kw,
        )


def drawn(D_, ids, src, color=WHITE, face="top", s=None, **kw):
    """fill shapes of a drawing: arrows, signs"""
    O = []
    for i in ids:
        q = D_[i]
        pts = (
            [[float(a), float(b)] for a, b in q.pts]
            if q.d.get("pts")
            else [[float(q.x0), float(q.y0)], [float(q.x1), float(q.y0)], [float(q.x1), float(q.y1)], [float(q.x0), float(q.y1)]]
        )
        O.append(simplify(pts, 0.02))
    if s == "deck_right":
        a = [
            min(p[0] for o in O for p in o),
            min(p[1] for o in O for p in o),
            max(p[0] for o in O for p in o),
            max(p[1] for o in O for p in o),
        ]
        b = move(a, s)
        O = [[[p[0] + b[0] - a[0], p[1] + b[1] - a[1]] for p in o] for o in O]
        src = "M9"
    filled(O, src, color, face, **kw)


def stroke(points, w, src, face="top", color=WHITE, **kw):
    P.print(
        "printed_line",
        [min(p[0] for p in points), min(p[1] for p in points), max(p[0] for p in points), max(p[1] for p in points)],
        src,
        face=face,
        points=[[round(a, 2), round(b, 2)] for a, b in points],
        line_mm=w,
        color=color,
        **kw,
    )


def scale(x, y, src, dots=(-120, -90, -60, -30, 0, 30, 60, 90, 120), ends=(-150, 150), top=False):
    """dots 1.0 mm wide on a circle of 9.83 mm, end lines 7.95 to 10.35 mm from the middle"""
    P.print(
        "printed_dots",
        [x - 10.4, y - 10.4, x + 10.4, y + 10.4],
        src,
        centre=[round(x, 2), round(y, 2)],
        r_mm=9.83,
        angles_deg=list(dots),
        dot_mm=1.0,
        color=WHITE,
        **({"end_dashes": dict(angles_deg=list(ends), r0=7.95, r1=10.35, w=0.5)} if ends else {}),
    )
    if top:
        stroke([(x, y - 10.53), (x, y - 8.02)], 0.5, src)


for s, n, decks in (("deck_left", 1, (1, 3)), ("deck_right", 2, (2, 4))):
    L = s == "deck_left"
    src = "M10" if L else "M9"
    a = lambda k, t: K[k] if L else T[t]
    on = lambda i: dict(on=f"{s}.{i}")
    # effect section
    for i, (id, k, t) in enumerate(FX):
        x, y = float(a(k, t).x), float(a(k, t).y)
        scale(
            x,
            y,
            src,
            dots=range(0, 360, 30) if i == 3 else (-120, -90, -60, -30, 0, 30, 60, 90, 120),
            ends=None if i == 3 else (-150, 150),
        )
        if i < 3:
            stroke([(x, y + 9.49), (x, y + 13.96)], 0.5, src)
            say(str(i + 1), "dA", 67 + i, s=s)
            say("ON", "dA", 71 + i, s=s, color="#59c8ff", **on(f"fx_on_{i + 1}"))
            tag(around(float(K[("F426", "F417", "F435")[i]].x), 50.77, 27.0, 2.98), s=s)
            say("FX SELECT", "dA", 77 + i, s=s, color=INK)
    for f in ("F2579", "F2538", "F2578"):
        r = move([float(v) for v in K[f].rect], s)
        stroke([(r[0], (r[1] + r[3]) / 2), (r[2], (r[1] + r[3]) / 2)], 0.5, src)
    say("RELEASE FX", "dA", 0, 1, s=s)
    tag(around(167.05, 34.39, 10.33, 2.93), s=s)
    tag(around(180.54, 34.36, 14.96, 3.0), s=s)
    say("TIME", "dA", box=[165.05, 33.43, 171.44, 35.37], s=s, color=INK)
    drawn(K, ["F2662"], src, INK, s=s)
    drawn(K, ["F2582", "F2581"], src, INK, s=s)
    say("PUSH", "dA", box=[176.13, 33.55, 180.38, 35.19], s=s, color=INK)
    say("MODE", "dA", box=[181.16, 33.30, 187.44, 35.46], s=s, color=INK)
    say("BEAT", "dA", 70, s=s)
    say("AUTO", "dA", 80, s=s, color=INK)
    tag(around(166.94, 50.74, 10.0, 3.04), s=s)
    say("TAP", "dA", 81, s=s, color=INK)
    tag(around(182.94, 50.74, 10.0, 3.04), s=s)
    for id, w, sg in (("beat_less", WORDS["dA"][74], -1), ("beat_more", WORDS["dA"][75], 1)):
        r = move(w, s)
        filled(
            [[[r[0] if sg < 0 else r[2], (r[1] + r[3]) / 2], [r[2] if sg < 0 else r[0], r[1]], [r[2] if sg < 0 else r[0], r[3]]]],
            src,
            "#59c8ff",
            **on(id),
        )
    if L:
        plate = [[220.25, 40.87], [201.51, 40.87], [198.73, 44.12], [201.51, 47.37], [220.25, 47.37], [220.25, 40.87]]
        say("FX1", "dA", box=[206.10, 42.39, 213.76, 45.87], s=s)
        say("FX", "dA", 65)
        say("PANEL", "dA", 66)
        tag(around(22.28, 50.77, 19.86, 2.98))
        say("SAMPLER PANEL", "dA", 76, color=INK)
        P.print(
            "printed_dots",
            [12.35, 34.18, 32.11, 48.55],
            "M10",
            points=[
                [f["x"], f["y"]]
                for f in K.F.values()
                if f["kind"] == "circle" and f["w"] < 0.3 and 12 < f["x"] < 32.5 and 33.9 < f["y"] < 48.8
            ],
            dot_mm=0.4,
            color="#d0d1d3",
            note="staggered grid; drawn 0.25 wide, about 0.4 on the photos",
        )
    else:
        plate = [[443.75, 40.87], [462.49, 40.87], [465.27, 44.12], [462.49, 47.37], [443.75, 47.37], [443.75, 40.87]]
        say("FX2", "dA", box=[450.05, 42.39, 457.8, 45.87])
    stroke(plate, 0.5, src)
    # rear rows
    say("NEEDLE SEARCH", "dA", 98, 99, s=s)
    say("SLIP REVERSE", "dA", 83, 84, s=s)
    say("MASTER", "dA", 82, s=s)
    say("TEMPO", "dA", 87, s=s)
    tag(around(22.25, 75.71, 20.63, 2.98), s=s)
    say("REVERSE", "dA", 96, s=s, color=INK)
    tag(around(210.31, 75.72, 21.4, 3.0), s=s)
    say("TEMPO RANGE", "dA", 97, s=s, color=INK)
    # left column
    r = move([12.91, 84.16, 31.61, 128.49], s)
    P.print("printed_frame", r, src, line_mm=0.5, corner_r=1.5, gaps_top=[[r[0] + 3.0, r[0] + 14.8]], color=WHITE)
    say("GRID", "dB", 2, s=s)
    say("ADJUST", "dB", 5, s=s)
    say("SLIDE", "dB", 13, s=s)
    tag(around(22.25, 103.82, 12.0, 3.58), s=s)
    say("1/2X", "dB", 10, s=s, color=INK)
    tag(around(22.25, 123.81, 12.0, 3.58), s=s)
    say("2X", "dB", 14, s=s, color=INK)
    px, py = float(a("F135", "F16683").x), float(a("F135", "F16683").y)
    P.print(
        "printed_arc",
        [px - 7.4, py - 7.4, px + 7.4, py + 7.4],
        src,
        centre=[round(px, 2), round(py, 2)],
        r_outer=7.35,
        arcs=[dict(a0=-180, a1=180, w0=0.3, w1=0.3)],
        color=WHITE,
        level=0.05,
    )
    say("DECK", "dB", 48, s=s, level=0.05)
    say("DUAL", "dB", 47, s=s)
    for f in ("F393", "F392"):
        r = move([float(v) for v in K[f].rect], s)
        up = f == "F393"
        stroke(
            [
                (r[2], r[1] + 0.15 if up else r[3] - 0.15),
                (r[0] + 0.15, r[1] + 0.15 if up else r[3] - 0.15),
                (r[0] + 0.15, r[3] if up else r[1]),
            ],
            0.3,
            src,
        )
    for q, k, t in ((0, "F1275", "F16695"), (1, "F1279", "F16698")):
        c = a(k, t)
        wide = 1.5 if decks[q] == 1 else 2.35 if decks[q] == 4 else 2.2
        P.text(
            str(decks[q]),
            as_shape(
                [float(c.x) - wide / 2, float(c.y) - 1.75, float(c.x) + wide / 2, float(c.y) + 1.75],
                "TOP",
                "figure on the flattened photo",
            ),
            color="#59c8ff" if q == 0 else "#eef2ff",
            on=f"{s}.deck_{decks[q]}",
        )
    say("SHIFT", "dB", 82, s=s, color=INK, **on("shift"))
    say("QUANTIZE", "dC", 2, s=s)
    say("SLIP", "dB", 3, s=s)
    tag(around(186.08, 85.98, 10.2, 3.28), s=s)
    say("VINYL", "dB", 4, s=s, color=INK)
    # curved SEARCH mark, REV and FWD arrows
    jx, jy = (float(JX), float(JY)) if L else (547.773, float(JY))
    ang = lambda d, r_: [jx + r_ * math.sin(math.radians(d)), jy - r_ * math.cos(math.radians(d))]
    turnto = lambda O: [[p[0] - float(JX) + jx, p[1]] for p in O]
    filled([turnto([[float(u), float(v)] for u, v in simplify(K["F379"].pts, 0.02)])], src, TAG)
    P.print(
        "printed_arc_text",
        [57.0 + jx - float(JX), 94.7, 69.0 + jx - float(JX), 104.8],
        src,
        text="SEARCH",
        centre=[round(jx, 2), round(jy, 2)],
        r_mm=81.67,
        from_deg=-44.9,
        to_deg=-35.95,
        size_mm=2.29,
        color=INK,
    )
    filled([[ang(-47.28, 82.72), ang(-45.63, 82.72), ang(-45.63, 83.19), ang(-47.28, 83.19)]], src, INK)
    filled([turnto([[float(u), float(v)] for u, v in simplify(K["F389"].pts, 0.02)])], src, INK)
    for f in ("F1301", "F339"):
        filled([turnto([[float(u), float(v)] for u, v in simplify(K[f].pts, 0.02)])], src, WHITE)
    say("REV", "dC", 14, s=s)
    say("FWD", "dC", 15, s=s)
    drawn(K, ["F1300"], src, s=s)
    r = move(WORDS["dC"][10], s)
    filled(
        [
            [
                [r[0], (r[1] + r[3]) / 2 - 0.19],
                [r[2], (r[1] + r[3]) / 2 - 0.19],
                [r[2], (r[1] + r[3]) / 2 + 0.19],
                [r[0], (r[1] + r[3]) / 2 + 0.19],
            ]
        ],
        src,
    )
    filled(
        [
            [
                [(r[0] + r[2]) / 2 - 0.19, r[1]],
                [(r[0] + r[2]) / 2 + 0.19, r[1]],
                [(r[0] + r[2]) / 2 + 0.19, r[3]],
                [(r[0] + r[2]) / 2 - 0.19, r[3]],
            ]
        ],
        src,
    )
    # tempo
    say("TEMPO", "dB", 8, s=s)
    say("0", "dB", 34, s=s)
    drawn(K, ["F1912"], src, s=s)
    r = move(WORDS["dB"][81], s)
    filled(
        [
            [
                [r[0], (r[1] + r[3]) / 2 - 0.25],
                [r[2], (r[1] + r[3]) / 2 - 0.25],
                [r[2], (r[1] + r[3]) / 2 + 0.25],
                [r[0], (r[1] + r[3]) / 2 + 0.25],
            ]
        ],
        src,
    )
    filled(
        [
            [
                [(r[0] + r[2]) / 2 - 0.25, r[1]],
                [(r[0] + r[2]) / 2 + 0.25, r[1]],
                [(r[0] + r[2]) / 2 + 0.25, r[3]],
                [(r[0] + r[2]) / 2 - 0.25, r[3]],
            ]
        ],
        src,
    )
    # sequencer
    say("SEQUENCER", "dC", 1, s=s)
    say("CAPTURE", "dC", 3, s=s)
    say("OVERDUB", "dC", 4, s=s, color=RED)
    say("START", "dC", 5, s=s)
    for f, col in (("F1651", RED), ("F1655", WHITE)):
        q = a(f, dict(F1651="F17581", F1655="F17585")[f])
        P.print(
            "printed_frame",
            [round(float(q.x0) + 0.3, 2), round(float(q.y0) + 0.3, 2), round(float(q.x1) - 0.3, 2), round(float(q.y1) - 0.3, 2)],
            src,
            line_mm=0.6,
            corner_r=1.0,
            color=col,
        )
    for f in ("F1610", "F1611"):
        r = move([float(v) for v in K[f].rect], s)
        stroke([(r[0], (r[1] + r[3]) / 2), (r[2], (r[1] + r[3]) / 2)], 0.3, src)
    tag(around(182.04, 240.16, 12.0, 5.74), s=s)
    say("SLICER", "dC", 11, s=s, color=INK)
    say("CAPTURE", "dC", 16, s=s, color=INK)
    tag(around(198.8, 238.81, 10.0, 3.04), s=s)
    say("SAVE", "dC", 12, s=s, color=INK)
    tag(around(214.8, 238.81, 10.0, 3.04), s=s)
    say("SLOT", "dC", 13, s=s, color=INK)
    r = move([180.34, 244.13, 182.25, 254.64], s)
    stroke([(r[2] - 0.15, r[1]), (r[2] - 0.15, r[3] - 0.15), (r[0], r[3] - 0.15)], 0.3, src)
    # SYNC, CUE, PLAY
    say("SYNC", "dC", 17, s=s, color="#ff3a30", **on("sync"))
    say("CUE", "dC", 44, s=s, color=CUE_, **on("cue"))
    tag(around(25.76, 256.46, 15.09, 3.33), s=s)
    say("MASTER", "dC", 28, s=s, color=INK)
    r = move([23.28, 282.57, 28.18, 285.02], s)
    P.print("printed_fill", r, src, color="#26262a", corner_r=0.25, **on("cue"))
    drawn(K, ["F1370"], src, "#e6e7e9", s=s, **on("cue"))
    say("PLAY/PAUSE", "dC", 52, s=s)
    drawn(K, ["F1382", "F1380", "F1383"], src, GO, s=s, **on("play"))
    drawn(K, ["F1381"], src, GO, s=s, **on("play"))
    # pads
    for f in ("F1403", "F1404"):
        r = move([float(v) for v in K[f].rect], s)
        stroke([(r[0], (r[1] + r[3]) / 2), (r[2], (r[1] + r[3]) / 2)], 0.5, src)
    say("PAD MODE", "dC", 18, 19, s=s)
    for id, word, ids, sub, sid, x, w, col in (
        ("mode_hot_cue", "HOT CUE", (21,), "BEAT JUMP", (29,), 68.26, 27.0, "#f2f5ff"),
        ("mode_pad_fx_1", "PAD FX 1", (22, 23), "PAD FX 2", (30,), 99.9, 26.3, "#59c8ff"),
        ("mode_slicer", "SLICER", (24,), "SLICER LOOP", (31,), 132.6, 26.3, "#4f9cff"),
        ("mode_sampler", "SAMPLER", (25,), "VELOCITY SAMPLER", (32,), 164.24, 27.0, "#59c8ff"),
    ):
        say(word, "dC", *ids, s=s, color=col, **on(id))
        tag(around(x, 261.1, w, 3.0), s=s)
        say(sub, "dC", *sid, s=s, color=INK)
    # loop
    r = move([190.45, 247.78, 222.95, 305.72], s)
    P.print("printed_frame", r, src, line_mm=0.5, corner_r=1.5, gaps_top=[[r[0] + 10.1, r[0] + 22.35]], color=WHITE)
    say("LOOP", "dC", 20, s=s)
    say("AUTO BEAT LOOP", "dC", 26, 27, s=s, color=CUE_, **on("auto_beat_loop"))
    tag(around(206.74, 261.1, 27.0, 3.01), s=s)
    say("ACTIVE LOOP", "dC", 33, 34, s=s, color=INK)
    say("BEAT", "dC", 36, s=s)
    for i, sg in ((35, -1), (37, 1)):
        r = move(WORDS["dC"][i], s)
        filled(
            [[[r[0] if sg < 0 else r[2], (r[1] + r[3]) / 2], [r[2] if sg < 0 else r[0], r[1]], [r[2] if sg < 0 else r[0], r[3]]]],
            src,
        )
    say("1/2X", "dC", 42, s=s, color=CUE_, **on("loop_half"))
    say("2X", "dC", 43, s=s, color=CUE_, **on("loop_double"))
    tag(around(206.79, 280.79, 27.0, 3.01), s=s)
    say("LOOP MOVE", "dC", 46, s=s, color=INK)
    r, q = move(WORDS["dC"][45], s), move(WORDS["dC"][47], s)
    bar = lambda r_, up: [
        [(r_[0] + r_[2]) / 2 - (0.12 if up else 0.92), (r_[1] + r_[3]) / 2 - (0.92 if up else 0.12)],
        [(r_[0] + r_[2]) / 2 + (0.12 if up else 0.92), (r_[1] + r_[3]) / 2 - (0.92 if up else 0.12)],
        [(r_[0] + r_[2]) / 2 + (0.12 if up else 0.92), (r_[1] + r_[3]) / 2 + (0.92 if up else 0.12)],
        [(r_[0] + r_[2]) / 2 - (0.12 if up else 0.92), (r_[1] + r_[3]) / 2 + (0.92 if up else 0.12)],
    ]
    filled([bar(r, False)], "RLOOP+M10", INK)
    filled([bar(q, False)], "RLOOP+M10", INK)
    filled([bar(q, True)], "RLOOP+M10", INK)
    drawn(K, ["F1698"], src, s=s)
    say("4 BEAT", "dC", box=[195.62, 285.65, 204.63, 287.63], s=s)
    say("IN", "dC", 50, s=s, color=CUE_, **on("loop_in"))
    say("OUT", "dC", 51, s=s, color=CUE_, **on("loop_out"))
    tag(around(198.72, 300.71, 12.0, 5.74), s=s)
    say("RE-", "dC", 53, s=s, color=INK)
    say("TRIGGER", "dC", 55, s=s, color=INK)
    tag(around(214.72, 300.71, 12.0, 5.74), s=s)
    say("RELOOP", "dC", 54, s=s, color=INK)
    say("/EXIT", "dC", 56, s=s, color=INK)
    say("PARAMETER1", "dC", 62, s=s)
    tag(around(206.72, 322.09, 27.0, 3.01), s=s)
    say("PARAMETER2", "dC", 67, s=s, color=INK)
    for i, sg in ((66, -1), (68, 1)):
        r = move(WORDS["dC"][i], s)
        filled(
            [[[r[0] if sg < 0 else r[2], (r[1] + r[3]) / 2], [r[2] if sg < 0 else r[0], r[1]], [r[2] if sg < 0 else r[0], r[3]]]],
            src,
            INK,
        )
    r = move([180.22, 315.23, 190.72, 315.73], s)
    stroke([(r[0], 315.48), (r[2], 315.48)], 0.5, src)
    # jog display
    top = 14.45
    ring_ = lambda r0, r1, L_, col: P.print(
        "printed_arc",
        [jx - r1, jy - r1, jx + r1, jy + r1],
        src,
        centre=[round(jx, 2), round(jy, 2)],
        r_outer=r1,
        arcs=[dict(a0=round(p, 2), a1=round(q, 2), w0=round(r1 - r0, 2), w1=round(r1 - r0, 2)) for p, q in L_],
        color=col,
        level=top,
    )
    ring_(6.5, 7.5, [(30 * i + 2.5, 30 * i + 27.5) for i in range(12)], "#3a3a3e")
    ring_(9.0, 10.5, [(30 * i + 2.0, 30 * i + 28.0) for i in range(12)], "#3a3a3e")
    ring_(
        11.75,
        13.25,
        [(90 * q + 10.6 + 2.99 * i - 0.75, 90 * q + 10.6 + 2.99 * i + 0.75) for q in range(4) for i in range(24)],
        "#ff3b30",
    )
    ring_(15.9, 19.3, [(10 * i - 3.0, 10 * i + 3.0) for i in range(36)], "#f4f6ff")
    for r0, r1 in ((19.7, 21.1), (21.5, 23.1)):
        ring_(r0, r1, [(10 * i + e - 1.08, 10 * i + e + 1.08) for i in range(36) for e in (-3.3, 3.3)], "#f4f6ff")

# ---- mixer ----------------------------------------------------------------------------------------------------------------------------------
for x0, x1, y0, y1 in ((229.17, 230.17, 8.44, 333.32), (433.84, 434.84, 8.44, 333.32)):
    stroke([(229.67 if x0 < 300 else 434.34, y0), (229.67 if x0 < 300 else 434.34, y1)], 1.0, "M12")
for x, parts in (
    (270.53, ((14.17, 168.0), (175.45, 214.04), (266.04, 299.29))),
    (393.51, ((14.17, 168.0), (175.45, 214.04), (266.04, 299.29))),
    (310.42, ((8.50, 266.04),)),
    (353.62, ((8.50, 266.04),)),
):
    for y0, y1 in parts:
        stroke(
            [(x, y0), (x, y1)],
            0.5,
            "M12",
            **({"note": "seen on real units and in the manual, missing on the maker photo"} if len(parts) == 1 else {}),
        )
on = lambda i: dict(on=f"mixer.{i}")
for c, sq, i1, i2, ld, tg, tx, word in (
    (3, "F1312 F1311", 4, 5, 17, 27, 249.99, "TRACK#"),
    (1, None, 7, 8, 18, 28, 291.02, "BPM"),
    (2, None, 12, 13, 21, 30, 373.02, "TRACK TITLE"),
    (4, None, 15, 16, 22, 31, 413.88, "ARTIST"),
):
    r = WORDS["mA"][{3: 3, 1: 6, 2: 11, 4: 14}[c]]
    for u in (r[0], r[2] - 0.56):
        filled([[[u, r[1]], [u + 0.56, r[1]], [u + 0.56, r[3]], [u, r[3]]]], "M12")
    say("INST. DOUBLES", "mA", i1, i2)
    say("LOAD", "mA", ld, color="#59c8ff" if c in (1, 2) else "#eef2ff", **on(f"load_{c}"))
    tag(around(tx, 24.27, 27.0, 3.0), "M12")
    say(word, "mA", tg, color=INK)
for i, c in ((32, 3), (33, 1), (36, 2), (37, 4)):
    say("FX", "mA", i)
for i, c, n in ((38, 3, 1), (39, 3, 2), (40, 1, 1), (41, 1, 2), (42, 2, 1), (43, 2, 2), (44, 4, 1), (45, 4, 2)):
    say(str(n), "mA", i, color="#59c8ff", **on(f"fx{n}_ch{c}"))
say("BACK", "mA", 34)
say("TAG TRACK", "mA", 35)
tag(around(322.07, 44.76, 15.0, 3.0), "M12")
say("AREA", "mA", 48, color=INK)
tag(around(342.11, 44.70, 20.42, 3.0), "M12")
say("RELATED TRACKS", "mA", 49, color=INK)
for c, ti, hi, mi, lo, m9, p9, a26, b26, c26, d26, e26, g26 in (
    (3, 46, 133, 227, 316, 123, 124, 219, 220, 307, 308, 33, 34),
    (1, 47, 134, 228, 317, 125, 126, 221, 222, 309, 310, 35, 36),
    (2, 50, 137, 229, 318, 129, 130, 223, 224, 312, 313, 37, 38),
    (4, 51, 138, 230, 319, 131, 132, 225, 226, 314, 315, 39, 40),
):
    x = KX[c]
    scale(x, 59.89, "M12")
    say("TRIM", "mA", ti)
    say("−∞", "mA", m9)
    say("+9", "mA", p9)
    for y, word, i in ((87.89, "HI", hi), (115.88, "MID", mi), (143.88, "LOW", lo)):
        scale(x, y, "M12", dots=(-120, -90, -60, -30, 30, 60, 90, 120), top=True)
        say(word, "mA", i)
    for i, w in ((a26, "−26"), (b26, "+6"), (c26, "−26"), (d26, "+6")):
        say(w, "mA", i)
    say("−26", "mB", e26)
    say("+6", "mB", g26)
scale(332.0, 59.89, "M12", dots=(-120, -90, -60, -30, 0, 30))
say("−∞", "mA", 127)
say("0", "mA", 128)
say("MASTER LEVEL", "mA", 135, 136)
P.print(
    "printed_arc",
    [340.0, 54.0, 343.4, 66.0],
    "M12+TOP",
    centre=[332.0, 59.89],
    r_outer=10.3,
    arcs=[dict(a0=60, a1=120, w0=0.5, w1=0.5)],
    color=WHITE,
)
pol = lambda d, r_: (332.0 + r_ * math.sin(math.radians(d)), 59.89 - r_ * math.cos(math.radians(d)))
for d, r0, r1 in ((60, 9.2, 10.3), (120, 9.2, 10.3), (90, 10.0, 10.8)):
    stroke([pol(d, r0), pol(d, r1)], 0.5, "M12+TOP")
scale(332.0, 140.88, "M12")
say("−∞", "mB", 23)
say("0", "mB", 24)
say("BOOTH MONITOR", "mA", 301, 302)
say("LEVEL", "mA", 311)
say("OVER", "mA", 176, color=RED)
say("4", "mA", 199)
say("0", "mA", 214)
say("−6", "mA", 232)
say("−18", "mA", 251)
say("L", "mA", 282)
say("dB", "mA", 283)
say("R", "mA", 284)
for x0, shift in ((232.89, 0), (273.11, 0.78), (355.92, 0), (396.48, 0)):
    P.print(
        "printed_dots",
        [round(x0 + shift, 2), 157.76, round(x0 + shift + 34.24, 2), 184.17],
        "M12+TOP",
        points=[
            [round(x0 + 0.135 + shift + 0.489 * i, 2), round(157.895 + 0.489 * j, 2)]
            for j in range(55)
            for i in range(71)
            if (i + j) % 2 == 0
        ],
        dot_mm=0.45,
        color="#d5d6d8",
        note="staggered grid, half pitch 0.489 mm; drawn 0.27 wide, about 0.45 on the photos",
    )
P.print(
    "printed_dots",
    [314.57, 157.76, 349.11, 184.17],
    "M12+TOP",
    points=[
        [round(314.70 + 0.489 * i, 2), round(157.895 + 0.489 * j, 2)] for j in range(55) for i in range(71) if (i + j) % 2 == 0
    ],
    dot_mm=0.45,
    color="#d5d6d8",
    note="staggered grid, half pitch 0.489 mm; drawn 0.27 wide, about 0.45 on the photos",
)
for c, x, lo, hi, shift in ((3, 250.01, 92, 93, 0), (1, 290.9, 94, 95, 0.72), (2, 373.04, 96, 97, 0), (4, 413.60, 98, 99, 0)):
    y = 172.18
    P.print(
        "printed_arc",
        [x - 9.8, y - 9.8, x + 9.8, y + 9.8],
        "M12+RCFX",
        centre=[x, y],
        r_outer=9.78,
        arcs=[
            dict(
                a0=round(k * (2.4 + 143.6 * i / 12) if k > 0 else -(2.4 + 143.6 * (i + 1) / 12), 2),
                a1=round((2.4 + 143.6 * (i + 1) / 12) if k > 0 else -(2.4 + 143.6 * i / 12), 2),
                w0=round(0.58 + 0.8 * (i + 0.5) / 12, 2),
                w1=round(0.58 + 0.8 * (i + 0.5) / 12, 2),
            )
            for k in (1, -1)
            for i in range(12)
        ],
        color="#e2e4e7",
        note="two arcs that grow from 0.58 mm at the top to 1.38 mm at both ends, outer edge on one circle; grey on the maker photo, white on real units",
    )
    for w, i in (("LOW", lo), ("HI", hi)):
        r = WORDS["mB"][i]
        say(w, "mB", box=[r[0] + shift, r[1], r[2] + shift, r[3]])
say("SOUND COLOR FX", "mB", 51, 52, 53)
for w, i in (("NOISE", 41), ("CRUSH", 42), ("PITCH", 88), ("FILTER", 89)):
    say(w, "mB", i, color="#59c8ff", **on(w.lower()))
for dx in (0, 163.98):
    P.print(
        "printed_arc",
        [237.6 + dx, 186.9, 239.6 + dx, 188.9],
        "M12",
        centre=[round(238.6 + dx, 2), 187.91],
        r_outer=0.85,
        arcs=[dict(a0=-180, a1=180, w0=0.85, w1=0.85)],
        color=WHITE,
    )
    for d in range(0, 360, 45):
        q = lambda r_: (238.6 + dx + r_ * math.sin(math.radians(d)), 187.91 - r_ * math.cos(math.radians(d)))
        stroke([q(1.13), q(1.63)], 0.2, "M12")
say("MIC TALK OVER", "mB", box=[241.4, 186.86, 262.36, 188.95])
say("MIC TALK OVER", "mB", box=[405.38, 186.86, 426.33, 188.95])
for c, q, t, x in ((3, 102, 108, 250.06), (1, 103, 109, 291.06), (2, 106, 111, 373.0), (4, 107, 112, 413.98)):
    say("CUE", "mB", q, color=CUE_, **on(f"cue_{c}"))
    tag(around(x, 200.66, 8.0, 3.1), "M12")
    say("TAP", "mB", t, color=INK)
say("MASTER CUE", "mB", 104, 105, color=CUE_, **on("cue_master"))
for c, r, xs in (
    (3, [248.65, 205.79, 251.39, 209.84], (241.62, 258.41)),
    (1, [289.95, 205.90, 291.59, 209.80], (282.61, 299.41)),
    (2, [371.61, 205.87, 374.27, 209.84], (364.60, 381.40)),
    (4, [412.51, 205.94, 415.28, 209.84], (405.59, 422.39)),
):
    say(str(c), "mB", box=r)
    for x in xs:
        P.print("printed_fill", around(x, 207.84, 9.0, 2.0), "M12", color=WHITE, corner_r=0.25)
for y, w, col in ((232.44, 1.0, WHITE), (239.97, 0.5, RED), (247.47, 0.5, RED), (254.97, 0.5, RED), (262.43, 1.0, WHITE)):
    stroke([(319.1, y), (330.4, y)], w, "M12+TOP", color=col)
    stroke([(333.6, y), (344.9, y)], w, "M12+TOP", color=col)
say("SAMPLER", "mB", 110)
say("SYNC", "mB", 114, color="#ff3a30", **on("sampler_sync"))
say("CUE", "mB", 115, color=CUE_, **on("sampler_cue"))
tag(around(321.82, 219.16, 11.24, 3.1), "M12")
say("MASTER", "mB", 118, color=INK)
tag(around(342.28, 219.16, 11.24, 3.1), "M12")
say("TAP", "mB", 119, color=INK)
for i, w in zip(
    (116, 120, 122, 124, 126, 128, 130, 132, 134, 140, 155), ("10", "9", "8", "7", "6", "5", "4", "3", "2", "1", "0")
):
    for k in (i, {140: 150, 155: 162}.get(i, i + 1)):
        say(w, "mB", k)
for i, x in ((174, 250.03), (176, 291.11), (178, 373.01), (180, 414.01)):
    tag(around(x, 272.45, 25.8, 3.01), "M12")
    say("CH FADER START", "mB", i, i + 1, color=INK)
for x in (250.01, 291.0, 372.88, 413.86):
    P.print(
        "printed_dots",
        [x - 2.5, 294.2, x + 2.5, 295.3],
        "M12",
        points=[[round(x + q, 2), 294.73] for q in (-2, 0, 2)],
        dot_mm=1.0,
        color=WHITE,
    )
    for sg in (-1, 1):
        stroke([(x + sg * 6.4, 295.67), (x + sg * 6.4, 294.83), (x + sg * 3.23, 294.83)], 0.5, "M12")
for i in (196, 199, 204, 207):
    say("A", "mB", i)
    say("THRU", "mB", i + 1)
    say("B", "mB", i + 2)
say("CROSS FADER ASSIGN", "mB", 202, 203)
PL = dict(level=0.05)
say("A", "mB", box=[291.28, 318.45, 295.07, 322.42], **PL)
say("B", "mB", box=[369.50, 318.45, 372.76, 322.42], **PL)
drawn(M, ["F1157"], "M12", **PL)
q = M["F1157"]
filled([[[2 * 332.0 - float(u) - 0.33, float(v)] for u, v in simplify(q.pts, 0.02)]], "M12", **PL)
for i in range(11):
    stroke([(310.51 + 4.299 * i, 307.52), (310.51 + 4.299 * i, 318.92)], 1.0 if i in (0, 5, 10) else 0.5, "M12", **PL)
    stroke([(310.51 + 4.299 * i, 321.92), (310.51 + 4.299 * i, 333.32)], 1.0 if i in (0, 5, 10) else 0.5, "M12", **PL)
say("PERFORMANCE", "mB", 217)
say("DJ", "mB", 218)
say("CONTROLLER", "mB", 219)
P.brand([307.4, 278.4, 357.7, 285.9], "M12", "maker name under the sampler fader")
P.brand([399.8, 328.2, 427.2, 333.5], "M12", "model name in wide letters: use an own name of the same size (27 x 5 mm)")
P.brand(
    [443.0, 11.5, 476.5, 17.5],
    "RTOP",
    "sign and name of the software partner behind the FX2 plate; on real units only, not on the maker photo",
)

# ---- front wall --------------------------------------------------------------------------------------------------------------------------------
fr = dict(src="M8", face="front")
say("HEADPHONES", "fA", box=[121.55, 21.68, 145.05, 24.29])
for x0, x1, z in ((117.28, 120.25, 23.0), (146.15, 149.12, 23.0), (179.81, 193.06, 23.5)):
    stroke([(x0, z), (x1, z)], 0.4, "M8", face="front")
drawn(F, ["F1024", "F1023", "F1025"], **fr)
drawn(F, ["F948"], **fr)  # crescent round the LEVEL cup, narrow at the left end and wide at the right end
for k in ("F964", "F965", "F1027", "F1028"):
    drawn(F, [k], **fr)  # end ticks of MIXING and CROSS FADER CURVE
for x in (206.71, 457.28):
    stroke([(x, 34.11), (x, 36.11)], 0.5, "M8", face="front")
drawn(F, ["F1042"], **fr)
drawn(F, ["F1043"], **fr)  # signs: steep and smooth crossfader curve
say("−∞", "fA", 0)
say("0", "fA", 1)
say("CUE", "fA", 2)
say("MASTER", "fA", 3)
say("LEVEL", "fA", 50)
say("MIXING", "fA", 51)
for g, ids in (
    ("fA", ((44, "PC"), (45, "MIC1"), (46, "CD"), (47, "PC"), (48, "PHONO"), (49, "LINE"))),
    ("fB", ((35, "PC"), (36, "PHONO"), (37, "LINE"), (38, "PC"), (39, "MIC2"), (40, "CD"))),
):
    for i, w in ids:
        say(w, g, i)
for w, g, i in (("CH3", "fA", 52), ("CH1", "fA", 53), ("CH2", "fB", 44), ("CH4", "fB", 45)):
    say(w, g, i)
say("INPUT SELECT", "fB", 42, 43)
say("CROSS FADER CURVE", "fB", 46, 47)
for x in (249.97, 290.97, 372.96, 413.95):
    P.print(
        "printed_dots",
        [x - 2.5, 29.6, x + 2.5, 30.6],
        "M8",
        face="front",
        points=[[round(x + q, 2), 30.09] for q in (-2, 0, 2)],
        dot_mm=0.8,
        color=WHITE,
    )
    for sg in (-1, 1):
        stroke(
            [
                (x + sg * (7.02 if x not in (290.97, 372.96) else 8.02), 31.03),
                (x + sg * (7.02 if x not in (290.97, 372.96) else 8.02), 30.09),
                (x + sg * 3.23, 30.09),
            ],
            0.3,
            "M8",
            face="front",
        )
for x0, x1 in ((236.11, 244.45), (255.50, 285.60), (295.94, 316.99), (346.99, 367.24), (378.04, 407.89), (418.98, 427.88)):
    stroke([(x0, 38.69), (x1, 38.69)], 0.5, "M8", face="front")
P.brand([502, 15.7, 623, 33.0], "FRONT+M8", "maker name in large letters", face="front")

# ---- rear wall ---------------------------------------------------------------------------------------------------------------------------------
rr = dict(src="M7", face="rear")
BAND, LINE = "#cfd1d3", dict(src="M7", face="rear", color="#cfd1d3")


def title(x0, x1, bump=None):
    """light grey name field: round upper corners (2 mm), straight lower edge at z 37"""
    c = lambda x, z, a0, a1: [
        [x + 2.0 * math.cos(math.radians(a0 + (a1 - a0) * i / 6)), z + 2.0 * math.sin(math.radians(a0 + (a1 - a0) * i / 6))]
        for i in range(7)
    ]
    O = c(x1 - 2.0, 39.99, 0, 90) + c(x0 + 2.0, 39.99, 90, 180) + [[x0, 36.99]] + (bump or []) + [[x1, 36.99]]
    filled([O], "M7", BAND, "rear")


BUMP = [[float(a), float(b)] for a, b in B["F1334"].pts if float(b) > 37.05]
for x0, x1, k in (
    (194.76, 270.50, 1),
    (270.50, 311.75, 0),
    (352.24, 393.49, 0),
    (393.49, 453.43, 0),
    (475.88, 513.83, 0),
    (513.83, 550.12, 0),
    (550.12, 626.21, 0),
):
    title(x0, x1, ([[204.32, 36.99]] + sorted(BUMP) + [[219.7, 36.99]]) if k else None)
for x0, x1, inner in ((194.76, 311.75, (270.50,)), (352.24, 453.43, (393.49,)), (475.88, 626.21, (513.83, 550.12))):
    for x in (x0 + 0.25, x1 - 0.25) + inner:
        stroke([(x, 9.45), (x, 37.0)], 0.5, **LINE)
    stroke([(x0, 9.70), (x1, 9.70)], 0.5, **LINE)
# lock sign below the security slot, pin sign of the XLR sockets
drawn(B, ["F1501", "F1498", "F1499", "F1500"], **rr)
PX_, PZ_ = 555.37, 29.61
P.print(
    "printed_arc",
    [PX_ - 3.1, PZ_ - 3.1, PX_ + 3.1, PZ_ + 3.1],
    "M7",
    face="rear",
    centre=[PX_, PZ_],
    r_outer=3.1,
    arcs=[dict(a0=-180, a1=180, w0=0.4, w1=0.4)],
    color=WHITE,
)
for x, z, tx, tz in ((PX_, PZ_ + 1.8, PX_, PZ_ + 3.55), (PX_, PZ_ - 1.8, PX_, PZ_ - 3.55), (PX_ + 1.8, PZ_, PX_ + 3.55, PZ_)):
    P.print(
        "printed_arc",
        [x - 0.6, z - 0.6, x + 0.6, z + 0.6],
        "M7",
        face="rear",
        centre=[round(x, 2), round(z, 2)],
        r_outer=0.6,
        arcs=[dict(a0=-180, a1=180, w0=0.2, w1=0.2)],
        color=WHITE,
    )
    stroke([(x + (0.6 if tx > x else 0), z + (0.6 if tz > z else -0.6 if tz < z else 0)), (tx, tz)], 0.2, "M7", face="rear")
say("5V", "rA", 31)
drawn(B, ["F1409", "F1413"], **rr)
drawn(B, ["F1411", "F1414"], **rr)
say("DC", "rA", 42)
say("IN", "rA", 41)
say("ON", "rA", 43)
drawn(B, ["F1399"], **rr)
say("STANDBY", "rA", 55)
drawn(B, ["F1396"], **rr)
say("USB", "rA", 45)
drawn(B, ["F1497"], **rr)
say("SIGNAL", "rB", 4)
say("GND", "rB", 3)
say("MIC1", "rA", 51)
for i in (5, 7, 9, 11):
    say("L", "rB", i)
    say("R", "rB", i + 1)
say("CD", "rB", 14)
say("PHONO/LINE", "rB", 15)
say("PHONO/LINE", "rB", 16)
say("CD", "rB", 17)
for i, w in ((18, "CH3"), (19, "CH1"), (20, "CH2"), (21, "CH4")):
    say(w, "rB", i, color=INK)
say("TRS", "rC", 21)
say("MIC2", "rC", 30)
say("TRS", "rC", 31)
say("L", "rC", 22)
say("R", "rC", 23)
say("L", "rC", 24)
say("R", "rC", 25)
say("L", "rC", 33)
say("R", "rC", 34)
say("BOOTH OUT", "rC", 36, 37, color=INK)
say("MASTER OUT2", "rC", 38, 39, color=INK)
say("MASTER OUT1", "rC", 40, 41, color=INK)
say("2 HOT", "rC", 15)
say("3 COLD", "rC", 29)
say("1 GND", "rC", 32)
P.brand([147.0, 31.5, 189.0, 39.0], "REAR+M7", "maker name in the middle between USB and MIC1", face="rear")
if FAR:
    print("printing: not found again on the right deck, moved by 431.54:", len(FAR), FAR[:12])

# ======================================================================================================================
# 5. body, checks, spare part pictures, gaps, cameras
# ======================================================================================================================
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-RX",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=pub(2015, "QEND", "(c) 2015 Pioneer DJ Corporation"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
    sister_units=["DDJ-SX", "DDJ-SX2", "DDJ-SX3"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.4, "TOP", "front and rear corners seen from above", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=pub(353.4, "Q17", "case 340.0 + cord hook behind it + knobs in front of it"),
        height_mm=pub(70.4, "Q17", "desk to the pointer of the tall knobs"),
        weight_kg=pub(5.8, "Q17"),
    ),
    measured=dict(
        case_depth_mm=D,
        overall_height_mm=drw(70.39, "M8", "desk to the pointer of the tall knobs", 0.1),
        cord_hook_behind_case_mm=drw(5.9, "M10", "hook seen from above", 0.2),
        front_knobs_before_case_mm=drw(7.45, "M10", "pointer of the front knobs", 0.2),
        ends=dict(
            note="both ends are cut away below: from x 27.95 at the desk side up to x 0 at z 20.7; above it the folded metal end leans in by 1 mm and turns into the top face at x 3.94"
        ),
    ),
    feet=dict(
        count=6,
        shape="long rubber mats with round ends, 24.7 x 8.4 mm",
        centres_mm=[[x, y] for y in (26.0, 313.0) for x in (54.0, 331.5, 609.8)],
    ),
    engine=dict(
        body_color="#141415",
        face_color="#141415",
        top_color="#1a1a1c",
        legend_color="#e8e8e8",
        legend_dim_color="#b9babd",
        top_roughness=0.38,
        top_metalness=0.6,
    ),
)
P.materials = [
    dict(
        part="top cover with both folded ends",
        material="aluminium sheet",
        finish="black, brushed: fine hairlines from left to right, on the ends toward the player",
        color="#1a1a1c",
        src="SLIPC",
    ),
    dict(
        part="frame, base, wells and rings",
        material="ABS (the base is marked >ABS<)",
        finish="fine matt black, the wells and rings glossier",
        color="#141415",
        src="ANGLE",
    ),
    dict(part="front and rear strip", material="printed plastic sheet (est)", finish="satin black", color="#141415", src="FRONT"),
    dict(part="jog plate", material="aluminium", finish="spun: circular hairlines with bright fans", color="#8f9194", src="JOGC"),
    dict(part="jog ring", material="plastic, bright plated", finish="mirror chrome bevel", color="#c4c6c9", src="JOGC"),
    dict(part="lit keys", material="frosted plastic", finish="black printed top, milky sides", color="#c9ced8", src="RLOOP"),
    dict(
        part="pads", material="translucent silicone rubber", finish="soft matt, milky white when off", color="#e9ecee", src="RPAD"
    ),
    dict(
        part="knobs and caps",
        material="plastic",
        finish="satin black, white pointer; COLOR knobs satin silver",
        color="#0d0d0e",
        src="RMIX",
    ),
]
P.specs = dict(
    power="AC adapter 100 to 240 V, 800 mA; output DC 5 V, 3 A",
    audio="24 bit, 44.1 kHz",
    weight_kg=5.8,
    usb="one USB type B socket",
    jog="touch top, lit ON JOG display in the middle",
    pads="16 (8 on each side), pressure sensitive, coloured light",
    software="rekordbox dj",
)
P.io = [
    dict(panel="rear", what="MASTER OUT 1, XLR pair", count=1),
    dict(panel="rear", what="MASTER OUT 2, RCA pair", count=1),
    dict(panel="rear", what="BOOTH OUT, 6.3 mm TRS pair", count=1),
    dict(panel="rear", what="CD in, RCA pair", count=2),
    dict(panel="rear", what="PHONO/LINE in, RCA pair", count=2),
    dict(panel="rear", what="MIC1, combined XLR and 6.3 mm", count=1),
    dict(panel="rear", what="MIC2, 6.3 mm", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC IN 5 V", count=1),
    dict(panel="rear", what="SIGNAL GND terminal", count=1),
    dict(panel="rear", what="security lock slot", count=1),
    dict(panel="front", what="PHONES 6.3 mm", count=1),
    dict(panel="front", what="PHONES 3.5 mm", count=1),
]
P.check("overall height: desk to the pointer of the tall knobs", 70.39, 70.4, "Q17", 0.3)
P.check("case + cord hook behind it + front knobs before it", 340.0 + 5.9 + 7.45, 353.4, "Q17", 0.5)
P.check("jog wheel in the large drawing: width against depth (it must be round)", K["F266"].w, K["F266"].h, "M10", 0.3)
P.check("spacing of the jog wheels: exploded view against the manual drawing", 431.54, DX, "S3", 0.5)


def spare(parts, number, key, shows, of=None):
    """picture of a single spare piece that lies in the photo folder"""
    q = next(r for r in P.saved if key in r["file"])
    P.spare(parts, number, q["url"], q["page"], shows, of)


for a in (
    (["key_fx"], "100-S1-2993-HA", "100-S1-2993-HA__93947", "ON keys, unlit: milky frame, black print, light letters"),
    ("key_load", "100-S1D-2993-HA", "100-S1D-2993-HA__25836", "LOAD key"),
    ("key_cue_ch", "100-S1B-2993-HA", "button-cue-15__85492", "headphones CUE key, unlit"),
    ("key_back", "100-S1-2992S-HA", "100-S1-2992S-HA__05993", "both keys on one frame"),
    (["key_sync", "key_cue", "key_play"], "100-S1-2995-HA", "play-sync-button-3__60001", "SYNC, CUE and PLAY/PAUSE on one frame"),
    (["key_sync", "key_cue", "key_play"], "100-S1-2995-HA", "bopdj_100-s1-2995-ha", "the same set, second shop"),
    ("fx_knob", "100-S1-3006-HA", "fx-rotate-knob-3__24113", "tall knob with its white line"),
    ("fx_encoder", "100-S1-3007-HA", "100-S1-3007__42364", "tall knob without a line"),
    ("knob", "100-S1-3008-HA", "100-S1-3008-HA__59633", "knob with its white line"),
    ("browse_knob", "100-S1-3010-HA", "browser-rotate-knob-2__24347", "12 round flutes, dark spun top with bright rays"),
    ("tempo_cap", "100-S1-3005-HA", "speed-push-button-3__92333", "cap of the tempo slider"),
    ("fader_cap", "100-SXMK2-3157", "100-SXMK2-3157__30891", "cap of the channel, sampler and crossfader"),
    ("fader_cap", "100-22-2824", "bopdj_100-22-2824", "the same shape of cap, other number"),
    ("input_switch", "100-S1-3004-HA", "button-33__45112", "slide of the INPUT SELECT switches"),
    ("input_switch", "403-S1-420-HA", "pioneer-switch-ddj-sx-others-6", "switch under the slide"),
    ("assign_switch", "403-ID-333-HA", "403-ID-333__81915", "crossfader assign switch"),
    ("pad", "704-S1MK2-A962", "pad-sensor-fsr-assy-pioneer-2", "sensor sheet under the eight pads"),
    ("usb_b", "420-S1-377-HA", "pioneer-usb-port-jack-connector", "orange USB socket"),
    ("dc_jack", "420-CDMIX1-078-HA", "jack-dc-jk1", "DC socket"),
    ("jack_35", "420-HDJ7100-063", "420-HDJ7100-063", "3.5 mm socket"),
    (["jack_rear", "jack_635"], "420-CDMIX1-086", "420-CDMIX1-086", "6.3 mm socket"),
    ("ac_adapter", "411-SXMK3-957", "411-SXMK3-957__50201", "adapter with ferrite and barrel plug"),
    ("ac_adapter", "411-SX3-1063", "bopdj_411-sxmk3-957a", "adapter, second shop"),
):
    spare(*a)
IMG = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/500x659/products/"
for ids, no, pic, slug, what in (
    ("jog_ring", "100-S1-3001-HA", "370470/113710/jw-ring-2__19202.1556868398.jpg?c=2", "jw-ring", "ring round the jog wheel"),
    (
        "ground_terminal",
        "200-S1-665-HA",
        "370589/117040/200-S1-665-HA__82829.1686761294.png?c=2",
        "ground-terminal-200-s1-665-ha",
        "terminal on its own",
    ),
    (
        "screw_top",
        "602-HP1010K-182-HA",
        "370747/113778/screw-12__34136.1556868427.jpg?c=2",
        "screw-602-hp1010k-182-ha",
        "screw of the metal top",
    ),
    (
        "screw_plate",
        "602-CTF3010-698B-HA",
        "370744/113776/screw-7__56733.1556868426.jpg?c=2",
        "screw-602-ctf3010-698b-ha",
        "screw of the crossfader plate",
    ),
    (
        "screw_bottom",
        "602-PTP3012-571-HA",
        "370754/114884/602-PTP3012-571-HA__91380.1567174268.jpg?c=2",
        "screw-602-ptp3012-571-ha",
        "screw of the base",
    ),
):
    P.spare(ids, no, IMG + pic, SHOP + slug + "/", what)

P.gaps = [
    "No picture of the inside of this unit was found; the exploded view of its own service manual shows every inside piece (S3).",
    "No picture of its own underside was found: 21 screws, 6 feet and 2 hand grips come from its own exploded view (+-1 to 2 mm) and were seen on a photo of the sister unit DDJ-SX2; label and moulded text below are not known.",
    "The published depth of 353.4 mm counts the cord hook (5.9) and the front knobs (7.45); the case alone is 340.0 mm deep.",
    "Depths of wells, rings, trough and bridges are read on angled photos (+-0.5 mm); no picture shows them in section.",
]
P.brief = dict(
    summary="Long flat four-deck, four-channel controller: one brushed black metal sheet with folded ends on a black plastic case whose lower ends are cut away. Two black scalloped jog wheels with spun silver plates, lit displays and chrome rings; eight coloured pads on each side; a mixer in the middle.",
    start_from="The finished sister packet pioneer-dj-ddj-sx: same case, same base, same knobs and caps. New here: 23 scoops on a black wheel, SEQUENCER keys, SOUND COLOR FX keys, keys with a lit frame.",
    new_shapes=[
        "Metal top folded over both ends, held by 33 black screws, between a plastic front and rear wall with a sunk printed strip.",
        "Jog wheel 148.6 mm wide with 23 finger scoops, spun plate, window with 36 white bars, 144 blocks and 96 red ticks.",
        "Keys of milky plastic with a black printed top: only the narrow edge, the sides and the letters glow.",
        "SYNC, CUE and PLAY/PAUSE: spun metal look face, polished slope, letters that glow.",
        "Keys that stand in sloped wells and dished rings of the plastic frame below the metal top.",
        "Pairs of keys that share one opening with a black bridge between them.",
        "Trough with the sparkling needle search strip, 31 white bars.",
        "Tall and short knobs with 12 round flutes and a raised white line.",
    ],
)
P.play = [
    "LOAD puts the chosen track on that deck; pressed twice it copies the track that plays on the other side. The rotary selector turns through the list, pressed it changes between tree and list; BACK, TAG TRACK.",
    "FX 1 to 3 with their ON keys: the beat effects; the fourth knob chooses a release effect, pressed it plays it; BEAT keys halve or double its time; FX 1 and FX 2 keys send a channel to an effect.",
    "NEEDLE SEARCH: touch the strip to jump inside the track.",
    "Jog wheel: the metal top scratches, the rim bends the tempo; the white ring in the middle turns with the record, the red ring shows that the deck is on air.",
    "SLIP lets the track run on silently; SLIP REVERSE plays backwards while held; QUANTIZE snaps to the beat; GRID ADJUST and SLIDE move the beat grid with the jog wheel.",
    "DECK 1/3 and 2/4 switch the side between two decks, both together play both.",
    "SYNC, CUE and PLAY/PAUSE: transport. TEMPO slider: speed; the small triangles show the way back to the tempo of the software; MASTER TEMPO keeps the pitch.",
    "HOT CUE, PAD FX 1, SLICER, SAMPLER choose what the eight pads do; PARAMETER keys change their setting.",
    "AUTO BEAT LOOP, 1/2X, 2X, IN, OUT: loops. CAPTURE and a pad: the loop goes into the sampler. SEQUENCER OVERDUB records, START plays a sequence of samples.",
    "Per channel: FX 1/2, TRIM, HI, MID, LOW, COLOR, headphones CUE, fader, crossfader assign A THRU B; the source is chosen on the front wall.",
    "NOISE, CRUSH, PITCH, FILTER choose the effect of the COLOR knobs.",
    "MASTER LEVEL, BOOTH MONITOR LEVEL, SAMPLER VOLUME with its SYNC and CUE keys, MASTER CUE; on the front wall headphones level and mix, crossfader curve.",
]
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="straight-on studio photo of the maker; tall pieces lean outward by perspective")
for src, n in (("HIGH", "2"), ("ANGLE", "5"), ("WIDE", "6")):
    if os.path.exists(f"{P.raw}/work/cam-{n}.json"):
        P.camera_file(src, f"work/cam-{n}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
