"""Reloop RP-7000 MK2 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math, json

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "reloop-rp-7000-mk2"
RAW = os.environ.get("RAW", "/home/user/raw/" + ID)
P = Packet(ID, raw=RAW, kit=KIT)
UK, IM, I8 = "manual/RDJERP7000_User_Guide.pdf", "manual/238667_Reloop_IM.pdf", "manual/238668_Reloop_IM.pdf"
P.source(
    "UK3",
    UK,
    page=3,
    title="RP-7000MK2 user guide of 7 July 2017, p.3: true-to-scale top view and rear view (15.46 px per mm)",
    tag="drw",
    tol=0.2,
)
P.source("UK5", UK, page=5, title="RP-7000MK2 user guide 2017: specifications and setting up")
P.source(
    "IM3",
    IM,
    page=3,
    title="Maker manual of the RP-7000 MK2, 2026 edition, p.3: drawings with the new printing",
    tag="drw",
    tol=0.2,
)
P.source("IM5", IM, page=5, title="Maker manual of the RP-7000 MK2, 2026 edition, p.5: specifications")
P.source(
    "R8",
    I8,
    page=9,
    title="RP-8000 MK2 manual p.9: vector drawing; the pieces used here were laid on the RP-7000MK2 drawing and agree within 0.07 mm",
    tag="drw",
    tol=0.2,
)
P.source("TOP", "photo/reloop_238667_Reloop_TP.jpg", title="Maker picture, straight-on top view, black")
P.source("WTOP", "photo/reloop_238928_Reloop_TP.jpg", title="Maker picture, straight-on top view, silver")
P.source("FRONT", "photo/reloop_238928_Reloop_FR.jpg", title="Maker picture, high front view, silver")
P.source("KFRONT", "photo/reloop_238667_Reloop_FR.jpg", title="Maker picture, high front view, black")
P.source("ANGLE", "photo/reloop_238928_Reloop_PP.jpg", title="Maker picture, three-quarter view from the right, silver")
P.source("KANGLE", "photo/reloop_238667_Reloop_PP.jpg", title="Maker picture, three-quarter view from the right, black")
P.source("ANGLE2", "photo/reloop_238667_Reloop_AB2.jpg", title="Maker picture, second three-quarter view, black")
P.source("REAR", "photo/reloop_238928_Reloop_BA.jpg", title="Maker picture, rear view, silver")
P.source("KREAR", "photo/reloop_238667_Reloop_BA.jpg", title="Maker picture, rear view, black")
B = lambda n: f"photo/bonedo_{n}_Reloop_RP-7000_MK2.jpg"
P.source("REAL1", "photo/bonedo_01_Reloop_RP-7000_MK2-1.jpg", title="Real unit (black, 2017), whole deck from the front right")
P.source("REAL25", B("25"), title="Real unit, whole deck with a record")
P.source("OPEN", B("05"), title="Real unit, platter taken off: motor, screws, spindle")
P.source("BELOW", B("27"), title="Real unit, underside")
P.source("PUNDER", B("14"), title="Real unit, underside of the platter")
P.source("PKNOB", B("18"), title="Real unit, POWER knob close up")
P.source("LIGHT", B("17"), title="Real unit, stylus light pulled out of its socket")
P.source("DIALCU", B("29"), title="Real unit, anti-skating dial and height lock close up")
P.source("RESTCU", B("33"), title="Real unit, arm rest, clamp, lever and arm finger close up")
P.source("PITCHCU", B("32"), title="Real unit, pitch fader, light and shell close up")
P.source("KEYCU", B("23"), title="Real unit, speed keys and strobe dots close up")
P.source("RANGECU", B("24"), title="Real unit, pitch range keys and small knobs close up")
P.source("KNOBCU", B("28"), title="Real unit, TORQUE and BRAKE ADJUST close up")
P.source("RCACU", B("20"), title="Real unit, phono sockets close up")
P.source("ACCU", B("21"), title="Real unit, mains side close up")
P.source("CABLED", B("19"), title="Real unit, rear with cables plugged in")
P.source("FOOTCU", B("13"), title="Real unit, foot close up")
P.source("CORNER", B("30"), title="Real unit, rear corner with foot and printing")
P.source("MATCU", B("31"), title="Real unit, mat and strobe light from the rear")
P.source(
    "CUT",
    "photo/reloop_general_3_right.jpg",
    title="Maker product page: section through the right part of the unit seen from the front, 2.1 px per mm",
    tag="drw",
    tol=0.5,
)
P.source("BOX", B("04"), title="Real unit, everything in the box")
P.source("AMARM", "photo/amazona_rp-7000mk2tonarm1.jpg", title="Real unit (silver), tonearm and pitch fader")
P.source("PAGE", url="https://www.reloop.com/reloop-rp-7000-mk2", title="Maker product page", kind="page")
P.source("BONEDO", url="https://www.bonedo.de/artikel/reloop-rp-7000-mk2-test/", title="Review with the real photos", kind="page")
R8F = {f["id"]: f for f in json.load(open(f"{RAW}/work/r8top.json"))["features"]}
u3 = lambda v, how=None, tol=0.2: drw(v, "UK3", how, tol)  # own drawing of 2017
r8 = lambda v, how="same line as in the RP-7000MK2 drawing", tol=0.2: drw(v, "R8", how, tol)
cut = lambda v, how="section drawing of the maker, scaled on the foot ring of 68 mm", tol=0.5: drw(v, "CUT", how, tol)
two = lambda v, how="two angled pictures, cameras solved on the strobe dots", tol=0.5: photo(v, "FRONT+ANGLE", how, tol)
low = lambda v, how="underside photo, camera solved on the hinge plates, corners and feet; it meets the front edge of the case within 2 px, unused in the solve", tol=1.5: photo(
    v, "BELOW", how, tol
)
opn = lambda v, how="photo without the platter, camera solved on the known outline", tol=1.0: photo(v, "OPEN", how, tol)
R3 = lambda v: round(float(v), 3)
circ = lambda r, n=36, x=0, y=0: [
    [R3(x + r * math.sin(2 * math.pi * i / n)), R3(y - r * math.cos(2 * math.pi * i / n))] for i in range(n)
]
rect = lambda w, d, x=0, y=0: [
    [R3(x - w / 2), R3(y - d / 2)],
    [R3(x + w / 2), R3(y - d / 2)],
    [R3(x + w / 2), R3(y + d / 2)],
    [R3(x - w / 2), R3(y + d / 2)],
]


def rrect(w, d, r, x=0, y=0, n=5):
    out = []
    for cx, cy, a0 in (
        (w / 2 - r, -d / 2 + r, -90),
        (w / 2 - r, d / 2 - r, 0),
        (-w / 2 + r, d / 2 - r, 90),
        (-w / 2 + r, -d / 2 + r, 180),
    ):
        out += [
            [R3(x + cx + r * math.cos(math.radians(a0 + 90 * k / n))), R3(y + cy + r * math.sin(math.radians(a0 + 90 * k / n)))]
            for k in range(n + 1)
        ]
    return out


def outline(f, ox, oy, eps=0.02):  # an outline of the vector drawing, moved to the piece's own point, without needless points
    p = R8F[f]["pts"][:]
    if p[0] == p[-1]:
        p = p[:-1]
    keep = [p[0]]
    for a in p[1:]:
        if math.dist(a, keep[-1]) > 0.35:
            keep.append(a)
    if math.dist(keep[0], keep[-1]) < 0.3:
        keep.pop()
    return [[R3(a - ox), R3(b - oy)] for a, b in keep]


# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(458, "IM5"), u3(353.1, "outline of the top view; the two hinge pads add 1.0 at the rear")
H = u3(86.0, "top face above the desk in the rear view; 308 strobe dots of a real photo agree")
MX, MY = 229.0, 176.55
CX, CY = u3(201.0, "platter circles"), u3(175.5, "platter circles")
PX, PY, AX = (
    r8(398.5, "arm base circles"),
    r8(90.5, "arm base circles"),
    two(123.8, "middle of the arm tube at arm height 0; the maker pictures show the arm 3.3 higher", 0.6),
)
FEET = [(45.5, 45.5), (412.5, 45.5), (45.5, 307.6), (412.5, 307.6)]
P.identity = dict(
    brand="Reloop",
    model="RP-7000 MK2",
    maker="Reloop (Global Distribution GmbH, Germany)",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2017, "UK3", "the first user guide is dated 7 July 2017"),
    status="on sale",
    naming='Show as "in the style of a direct drive DJ turntable with high torque"; never as the maker\'s product.',
    colours=["black RP-7000 MK2 (238667)", "silver RP-7000 MK2 silver (238928)"],
)
P.body(
    W,
    D,
    H,
    u3(18.0, "under the round blocks that carry the feet"),
    corner_r=u3(2.5, "vertical corners", 0.5),
    published=dict(
        width_mm=W,
        depth_mm=pub(354, "IM5", "measured 353.1 for the case and 354.1 with the hinge pads"),
        height_mm=pub(144.6, "IM5", "top of the pivot nut at arm height 0"),
        weight_kg=pub(11.7, "IM5"),
    ),
    measured=dict(
        belly_above_desk_mm=u3(28.0),
        overall_height_mm=photo(144.0, "REAL1", "pivot nut of a real unit; the published 144.6 is used", 0.8),
        seam_metal_to_plastic_mm=u3(80.95),
        widest_line_mm=u3(71.0),
        pivot_to_spindle_mm=u3(215.0),
    ),
    feet=dict(
        count=4,
        dia_mm=68.0,
        centres_mm=[dict(x=a, y=b) for a, b in FEET],
        diameter_mm=68.0,
        shape="black ring, hollow below, with a rubber disc in the middle; screwed on a glossy neck",
    ),
    engine=dict(
        body_color="#19191a",
        face_color="#1c1c1d",
        top_color="#1c1c1d",
        legend_color="#b4b6b8",
        legend_dim_color="#8c8e90",
        top_roughness=0.45,
        top_metalness=0.25,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="metal (maker: heavy metal case)",
        finish="fine powder paint, satin; the silver unit satin silver",
        color="#1c1c1d",
        src="REAL25",
    ),
    dict(part="case", material="moulded plastic (est)", finish="fine grain, matt", color="#19191a", src="BELOW"),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="turned lip and shoulder, black cone with bright dots",
        color="#c2c2c4",
        src="KEYCU",
    ),
    dict(part="arm body", material="metal", finish="nickel, brushed", color="#8d8a84", src="RESTCU"),
    dict(part="arm tube", material="aluminium", finish="matt silver paint with fine sparkle", color="#a9abae", src="RESTCU"),
]
P.specs = dict(
    drive="direct drive, brushless DC motor",
    speeds="33 1/3, 45, 78 rpm",
    pitch_range_pct="+-8, +-16, +-50",
    torque="2800 to 4500 gf cm (CLASSIC to TURBO)",
    start_brake_time="minimum to 6 s",
    platter="die-cast aluminium, 332 mm",
    effective_length_mm=230,
    overhang_mm=15,
    tracking_error="less than 3 degrees",
    arm_height_range_mm=6,
    anti_skating="0 to 3 g",
    cartridge_weight="3.5 to 8.5 g; 13 to 18 g with headshell",
    mains="115 / 230 V, selector",
    power_w=13,
    weight_kg=11.7,
)
P.io = [
    dict(panel="rear", what="phono/line output, RCA pair", count=1),
    dict(panel="rear", what="ground terminal", count=1),
    dict(panel="rear", what="PH/LN switch", count=1),
    dict(panel="rear", what="voltage selector 230/115 V behind a clear cover", count=1),
    dict(panel="rear", what="AC inlet, 2 pins", count=1),
    dict(panel="top", what="socket of the stylus light (RCA shape, light only)", count=1),
]
P.check("platter diameter from the drawing scale", 332.0, 332, "UK3", 0.1)
P.check("case with hinge pads against the published depth", 354.1, 354, "IM5", 0.1)
P.check("pivot to spindle: published effective length less overhang", math.dist((398.5, 90.5), (201.0, 175.5)), 215.0, "IM5", 0.1)
P.check("pivot nut in the section drawing of the maker", 143.8, 144.6, "CUT", 0.7)
P.check("foot centre x in the section drawing", 412.6, 412.5, "CUT", 0.1)
P.check("height of the pivot nut, real unit, camera solved on 308 dots, against the published height", 144.0, 144.6, "REAL1", 0.6)
P.check("strobe row 3: 180 dots stand still for 33 1/3 rpm at 50 Hz", 180, 2 * 50 * 60 / 33.3333, "UK3", 0.1)
P.check("strobe row 1: 168 dots, printed as +7.2 %", (180 / 168 - 1) * 100, 7.2, "UK3", 2)
P.check("RP-8000 MK2 vector drawing against the RP-7000MK2 drawing: platter lip", 332.0, 332.0, "R8", 0.1)

# ---- case ----------------------------------------------------------------------------------------------------------------
P.part(
    "case",
    "Case",
    "chassis",
    dict(w=W, d=D, h=u3(62.95, "from the blocks at 18.0 to the metal plate at 80.95")),
    dims=dict(
        corner_r=u3(2.5, tol=0.5),
        widest_z=u3(71.0),
        lower_inset_top=u3(0.5),
        lower_inset_at_39=u3(2.8),
        belly_z=u3(28.0),
        belly_inset=u3(14.5, "where the rounded edge meets the flat belly", 1),
        block_dia_top=u3(66.8),
        block_dia_bottom=u3(65.0),
        recess_x0=u3(130.0),
        recess_x1=u3(327.8),
        recess_top_z=u3(60.9),
        recess_floor_y=photo(
            37.0,
            "BELOW+REAR",
            "underside photo 37.5 (36.1 to 38.1 with one mark left out each time); rear photo 34.2, less sharp in depth",
            2,
        ),
        ceiling_slot_len=photo(18.1, "BELOW", "four dark slots in the ceiling of the recess, x 193.9, 207.9, 250.2, 265.0", 1.5),
        ceiling_slot_w=photo(3.0, "BELOW", tol=0.6),
        wall=cut(8.3, tol=0.8),
        floor=cut(7.9),
        deck_underside_z=cut(71.3),
        deck_underside_right_z=cut(76.6),
        upper_board_z=cut(59.3, "board hung on posts below the deck, x 320 to 448; its depth is not known", 0.7),
        lower_board_z=cut(39.9, "second board, ends at x 348", 0.7),
    ),
    profile=dict(
        kind="solids",
        base="desk",
        solids=[
            dict(
                inset=[
                    [14.5, 28.0],
                    [11.6, 28.4],
                    [9.5, 29.4],
                    [7.4, 30.9],
                    [5.2, 32.9],
                    [3.8, 35.1],
                    [3.0, 37.4],
                    [2.8, 39.3],
                    [0.55, 70.9],
                    [0, 71.0],
                    [0.3, 80.95],
                ],
                w=458,
                d=353.1,
                r=2.5,
            )
        ]
        + [dict(rz=[[0, 18.0], [32.5, 18.0], [33.4, 28.0], [34.6, 41.5], [0, 41.5]], at=[a - MX, b - MY, 0]) for a, b in FEET]
        + [
            dict(
                pts=[
                    [130.0 - MX, 20],
                    [131.7 - MX, 56.0],
                    [133.8 - MX, 59.4],
                    [137.0 - MX, 60.9],
                    [321.0 - MX, 60.9],
                    [324.4 - MX, 59.4],
                    [326.3 - MX, 56.0],
                    [327.8 - MX, 20],
                ],
                d=10,
                at=[0, -MY - 2.5, 0],
                cut=True,
            ),
            dict(
                pts=[
                    [132.1 - MX, 20],
                    [133.6 - MX, 54.4],
                    [135.6 - MX, 57.7],
                    [138.6 - MX, 59.1],
                    [319.4 - MX, 59.1],
                    [322.4 - MX, 57.7],
                    [324.4 - MX, 54.4],
                    [326.2 - MX, 20],
                ],
                d=80.0,
                at=[0, -MY - 3, 0],
                cut=True,
            ),
        ]
        + [
            dict(box=[3.0, 18.1, 0.12], r=1.4, at=[x - MX, 23.3 - MY, 59.0], colour="#020202")
            for x in (193.9, 207.9, 250.2, 265.0)
        ]
        + [dict(cyl=[7.0, 0.3], at=[229.7 - MX, 25.4 - MY, 58.8], colour="#0d0d0e")]
        + [
            dict(box=[430.0, 272.0, 14.0], r=1, at=[0, 26.0, 25.0], cut=True),
            dict(box=[436.0, 316.0, 35.3], r=6, at=[0, 8.0, 36.0], cut=True),
        ],
        c="drw",
        src="UK3+BELOW",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="moulded plastic (est)",
    colour="#19191a",
    finish="fine grain, matt",
    detail=[
        "Four short dark slots and one screw sit in the ceiling of the socket recess; they are only seen from below.",
        "Widest at 71.0 above the desk: above that line the wall leans in by .3, below it jumps back .5 and leans in to 2.8, then a round edge of about 11 mm runs into the flat belly.",
        "A deep recess for the sockets in the rear wall, open downwards, with a rounded lip.",
        "Four round blocks carry the feet.",
        "Both side walls carry the maker name as a raised emblem 120 x 17 mm (y 116 to 236, z 50 to 67): left blank here.",
        "The floor of the belly is a panel of its own in this packet (belly_panel), so that its slots and screw wells are real holes.",
    ],
    refs=[
        ("UK3", "rear view: every step"),
        ("R8", "the same outline as vectors"),
        ("ANGLE", "right wall with its line"),
        ("BELOW", "round edge, blocks, recess from below"),
        ("CORNER", "rear corner and block"),
        ("REAR", "recess"),
    ],
    build=[
        "Rounded box with the inset profile.",
        "Add four round blocks.",
        "Cut the socket recess: first the wider lip 2.5 deep, then the rest.",
        "Leave the belly floor open for the belly panel.",
        "Hollow inside: walls 8.3, floor 7.9, underside of the deck at 71.3.",
    ],
    unknown=["ribs and posts inside, apart from what one section shows"],
)
SLOT = [
    rrect(18.0, 2.5, 1.2, x - MX, y - 202.55)
    for x in (406.7, 68.1)
    for y in (121.6, 135.5, 149.4, 163.3, 177.2, 191.1, 205.1, 218.9)
] + [rrect(2.5, 24.4, 1.2, 325.0 - 13.857 * k - MX, 293.5 - 202.55) for k in range(15)]
WELL = [(431.0, 135.8), (411.4, 241.1), (317.4, 325.0), (138.1, 325.7), (37.6, 243.9), (38.0, 113.5)]
TWELL = [(306.3, 177.4), (200.6, 269.5), (155.8, 104.7)]
RWELL = [(359.3, 29.2), (98.9, 29.1)]
P.part(
    "belly_panel",
    "Belly with vent slots",
    "panel",
    dict(
        w=low(430.0, "flat part of the belly"),
        d=low(272.0, "from behind the socket recess to the front edge"),
        h=cut(7.9, "floor of the case"),
    ),
    dims=dict(
        slots_side=low(8, "counted on each side", 0.1),
        slots_front=low(15, "counted", 0.1),
        slot_w=low(2.5),
        side_slot_len=low(18.0),
        front_slot_len=low(24.4),
        slot_pitch=low(13.9, tol=0.3),
        well_dia=low(14.1, tol=0.6),
    ),
    profile=dict(
        kind="solids",
        base="28.0 above the desk; the point is x 229.0, y 202.55",
        solids=[
            dict(
                xy=rect(429.8, 271.8),
                holes=[h for h in SLOT if not (h[0][0] < -140 and h[0][1] < -4)]
                + [circ(7.05, 24, x - MX, y - 202.55) for x, y in WELL],
                h=2.4,
            ),
            dict(
                xy=rect(429.8, 271.8),
                holes=[h for h in SLOT if not (h[0][0] < -140 and h[0][1] < -4)]
                + [circ(3.6, 16, x - MX, y - 202.55) for x, y in WELL],
                h=5.5,
                at=[0, 0, 2.4],
            ),
        ],
        c="photo",
        src="BELOW",
        tol=1.5,
    ),
    look=dict(type="grille"),
    material="moulded plastic (est)",
    colour="#19191a",
    finish="fine grain, matt",
    detail=[
        "Eight slots along each side and fifteen along the front; behind them it is dark.",
        "On the left side (seen from above) the transformer box hides the rear slots; only those in front of it are open here.",
        "Six of the eight case screws sit in round wells in this panel.",
    ],
    refs=[("BELOW", "every slot and well"), ("CUT", "floor thickness")],
    build=["Flat panel with holes; the inside behind it is dark."],
    unknown=["depth of the wells"],
)
P.part(
    "tray",
    "Bottom tray",
    "panel",
    dict(w=low(299.4), d=low(239.0, "with its tongue to the socket recess"), h=u3(5.6, "from 22.4 to the belly at 28.0")),
    dims=dict(tray_z=u3(22.95), step_z=u3(24.9), raised_text_z=u3(22.4), tongue_x0=low(120.0), tongue_x1=low(336.6)),
    profile=dict(
        kind="solids",
        base="22.4 above the desk; the point is x 245.6, y 176.45",
        solids=[
            dict(inset=[[1.2, 0.55], [0.4, 0.95], [0, 2.5], [0, 6.0]], w=299.4, d=198.5, r=4),
            dict(inset=[[2.8, 0.55], [2.2, 0.95], [0, 6.0]], w=220.0, d=44.5, r=3, at=[-17.0, -117.5, 0]),
            dict(box=[92, 31, 0.7], at=[285.0 - 245.6, 61.5 - 176.45, 0]),
            dict(xy=[[-11, 9], [11, 9], [0, -9]], h=0.7, at=[218.5 - 245.6, 62.0 - 176.45, 0]),
            dict(xy=[[-11, 9], [11, 9], [0, -9]], h=0.7, at=[137.5 - 245.6, 62.0 - 176.45, 0]),
            dict(box=[52, 18.5, 0.7], at=[178.0 - 245.6, 61.7 - 176.45, 0]),
            dict(cyl=[14, 0.8], at=[228.3 - 245.6, 178.5 - 176.45, 0]),
        ]
        + [dict(cyl=[14.1, 5], at=[x - 245.6, y - 176.45, -1], cut=True) for x, y in TWELL],
        c="photo",
        src="BELOW+UK3",
        tol=1.5,
    ),
    look=dict(type="panel"),
    material="moulded plastic (est)",
    colour="#19191a",
    finish="fine grain, matt",
    detail=[
        "Raised fields carry moulded warning lettering, two warning triangles and a caution frame; they are plain raised fields here.",
        "Three of the case screws sit in wells in the tray.",
    ],
    refs=[("BELOW", "plan"), ("UK3", "heights in the rear view"), ("KREAR", "its edge below the sockets")],
    build=["Two flat rounded boxes with sloped edges, raised fields on them, three wells."],
)
P.part(
    "transformer_box",
    "Transformer box below the case",
    "panel",
    dict(w=low(85.6), d=low(91.4, tol=2), h=u3(18.5, "from 9.5 to the belly at 28.0")),
    dims=dict(
        corner_r=low(17.4),
        hole_dia=low(2.8, tol=0.5),
        hole_pitch_x=low(17.95, tol=0.5),
        hole_pitch_y=low(17.7, tol=0.5),
        round_edge=u3(5.6),
    ),
    profile=dict(
        kind="solids",
        base="9.5 above the desk",
        solids=[dict(inset=[[5.6, 0], [3.2, 0.6], [1.2, 2.2], [0.3, 4.2], [0, 5.6], [0, 18.6]], w=85.6, d=91.4, r=17.4)]
        + [
            dict(cyl=[2.8, 0.06], at=[x, y, -0.05], colour="#030303")
            for x in (27.0, 9.0, -8.9, -26.8)
            for y in (-26.6, -8.7, 9.0, 26.6)
        ],
        c="photo",
        src="BELOW+UK3",
        tol=1.5,
    ),
    look=dict(type="panel"),
    material="moulded plastic (est)",
    colour="#19191a",
    finish="fine grain, matt",
    detail=["It hangs lowest of the case, 9.5 above the desk; 16 small round vent holes in its floor (dark discs here)."],
    refs=[("BELOW", "plan and holes"), ("UK3", "its height in the rear view"), ("KREAR", "round lower edge")],
    build=["Rounded box with a large lower edge.", "16 holes in a 4 x 4 grid."],
    unknown=["whether the holes go through: they look dark"],
)
P.part(
    "case_screw",
    "Case screw in its well",
    "screw",
    dict(dia=low(7.0, "dark head at the bottom of the well", 1.5), h=est(2.4, "usual pan head", 0.6)),
    look=dict(type="screw"),
    dims=dict(cross_w=est(4.0, "usual cross recess for this head", 1)),
    material="steel",
    colour="#141415",
    finish="black",
    refs=[("BELOW", "eleven wells with screws"), ("CUT", "one of them in its post")],
    build=["Pan head with a cross recess, sunk 2 mm in its well."],
    unknown=["thread, length, exact size of the head"],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=low(71.7), d=low(40.9), h=est(0.1, "sticker", 0.05)),
    look=dict(type="label"),
    material="paper or film",
    colour="#e4e4e2",
    finish="white, satin, black printing",
    detail=["White sticker with maker address, model, voltage and serial number: leave the text out or write your own."],
    refs=[("BELOW", "place and size")],
    build=["Thin white sheet on the tray."],
)
P.part(
    "top_cover",
    "Metal top plate",
    "plate",
    dict(w=u3(457.5, ".25 inside the widest line on each side", 0.3), d=u3(352.6, tol=0.4), h=u3(5.05, "from 80.95 to 86.0")),
    dims=dict(
        corner_r=u3(2.5, tol=0.5),
        edge_radius=u3(1.46, "round edge from 84.54 to 86.0"),
        sheet=cut(1.0, "black line along the top and down the side", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0.3, 0], [0, 0.3], [0, 3.59], [0.2, 4.3], [0.7, 4.82], [1.5, 5.05]], w=457.5, d=352.6, r=2.5)],
        c="drw",
        src="UK3",
        tol=0.2,
    ),
    look=dict(type="plate"),
    material="metal",
    colour="#1c1c1d",
    finish="fine powder paint, satin black, printing light grey; the silver unit satin silver with black printing",
    detail=[
        "A metal sheet 1.0 thick, bent down 5 mm at the edges, that lies like a lid on the moulded deck of the case; it is built here as one solid with the 4 mm of deck under it, because no gap can be seen; a fine dark seam runs round it at 80.95.",
        "The powder paint has a fine grain that breaks up highlights.",
    ],
    refs=[
        ("UK3", "outline and openings"),
        ("CUT", "thin sheet over the deck"),
        ("REAL25", "round bright edge"),
        ("ANGLE", "the same in silver"),
        ("MATCU", "grain"),
    ],
    build=["Rounded plate.", "Cut one opening for every control from assembly.json."],
    unknown=["how the sheet is fixed"],
)
RIMF = [
    [23.0, 0.55],
    [32.7, 0],
    [33.6, 1.5],
    [33.6, 2.1],
    [34.0, 2.1],
    [34.0, 10.1],
    [33.6, 10.1],
    [33.6, 10.6],
    [32.7, 12.2],
    [0, 12.2],
    [0, 5.0],
    [23.0, 5.0],
    [23.0, 0.55],
]
P.part(
    "foot_neck",
    "Foot, neck",
    "foot",
    dict(dia=u3(47.6), h=u3(4.3, "from 13.7 to 18.0")),
    look=dict(type="foot"),
    material="plastic or painted metal",
    colour="#101011",
    finish="gloss black",
    refs=[("UK3", "neck"), ("FOOTCU", "glossy neck")],
    build=["Plain cylinder."],
)
P.part(
    "foot",
    "Foot ring",
    "foot",
    dict(dia=u3(68.0), h=u3(12.2, "from 1.5 to 13.7")),
    dims=dict(edge_dia=u3(65.4), step_dia=u3(67.2), inner_dia_below=low(58.0, "hollow below", 2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [29.0, 0.6],
                    [32.7, 0],
                    [33.6, 1.5],
                    [33.6, 2.1],
                    [34.0, 2.1],
                    [34.0, 10.1],
                    [33.6, 10.1],
                    [33.6, 10.6],
                    [32.7, 12.2],
                    [0, 12.2],
                    [0, 6.0],
                    [29.0, 6.0],
                    [29.0, 0.6],
                ]
            )
        ],
        c="drw",
        src="UK3+BELOW",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="plastic (est)",
    colour="#151516",
    finish="satin black, glossy edges",
    detail=[
        "Bevel, small step and upright side, the same above and below.",
        "Hollow below, with the rubber disc in the middle.",
        "Turns to level the unit.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[("UK3", "outline"), ("FOOTCU", "real foot"), ("BELOW", "hollow with the disc")],
    build=["Revolve the profile."],
    unknown=["thread and travel", "depth of the hollow"],
)
P.part(
    "foot_pad",
    "Foot pad",
    "foot",
    dict(
        dia=low(45.0, "rubber disc in the hollow; the drawing shows 40 at the desk", 2.5),
        h=u3(7.5, "from the desk into the hollow", 2),
    ),
    dims=dict(desk_dia=u3(40.0), hole_dia=low(6.0, tol=1)),
    profile=dict(
        kind="revolve", rz=[[3.0, 0], [20.0, 0], [22.5, 1.5], [22.5, 7.5], [3.0, 7.5], [3.0, 0]], c="drw", src="UK3+BELOW", tol=1
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#3a3a3c",
    finish="matt dark grey, round hole in the middle",
    refs=[("UK3", "pad below the ring"), ("BELOW", "grey disc with a hole")],
    build=["Revolve the profile."],
)

# ---- rear wall -----------------------------------------------------------------------------------------------------------
P.part(
    "hinge_mount",
    "Mount for the hinge of a dust cover",
    "hinge",
    dict(w=u3(54.8), hgt=u3(29.0, "from 42.0 to the edge at 71.0"), protrude=u3(1.0, "proud of the outline in the top view")),
    dims=dict(
        inner_w=u3(47.8),
        inner_z0=u3(45.0),
        inner_z1=u3(70.35),
        hole_dia=u3(3.5),
        hole_inner_dia=u3(2.5),
        hole_dx=u3(33.1),
        hole_dz=u3(12.45),
        corner_r=u3(2.0),
    ),
    profile=dict(
        kind="solids",
        base="3.0 inside the rear outline; the point is z 56.5",
        solids=[
            dict(xy=[[-27.4, -14.45], [27.4, -14.45], [26.9, 12.5], [24.9, 14.5], [-24.9, 14.5], [-26.9, 12.5]], h=3.6),
            dict(xy=[[-23.9, -13.85], [23.9, -13.85], [23.9, 11.5], [-23.9, 11.5]], h=4.0),
        ]
        + [dict(cyl=[3.5, 3], at=[a, b, 1.6], cut=True) for a in (-16.55, 16.55) for b in (-10.45, 2.0)],
        c="drw",
        src="UK3",
        tol=0.4,
    ),
    look=dict(type="hinge"),
    material="plastic (est)",
    colour="#19191a",
    finish="as the case",
    detail=[
        "A flat pad with a second flat step and four threaded holes; the cover itself is not supplied.",
        "In the real photos and maker pictures the pads sit about 1.1 mm lower than in the drawing; the drawing is used.",
    ],
    refs=[("UK3", "plan of the pad"), ("KREAR", "pads with open holes"), ("CORNER", "real pad")],
    build=["Two flat steps, four holes."],
    unknown=["thread of the holes"],
)
P.part(
    "rear_panel",
    "Socket panel",
    "plate",
    dict(w=u3(194.0, "between the sides of the recess", 1), d=u3(29.0, "from 31.0 to 60.0", 1), h=est(1.6, "usual sheet", 0.6)),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rect(194.0, 29.0),
                holes=[rrect(20.6, 12.9, 2.2, 229.0 - 154.0, 45.5 - 48.1), rect(6.0, 3.0, 229.0 - 265.0, 45.5 - 43.0)],
                h=1.6,
            )
        ],
        c="drw",
        src="UK3",
        tol=0.4,
    ),
    material="steel sheet or plastic (est)",
    colour="#161617",
    finish="satin black, printing light grey",
    refs=[("UK3", "every hole and word"), ("RCACU", "left half"), ("ACCU", "right half"), ("KREAR", "whole panel")],
    build=["Sheet at the bottom of the recess with openings for the inlet and the switch."],
    unknown=["vents under the roof of the recess: only dark slits can be seen"],
)
RCA = lambda ins: dict(
    kind="solids",
    solids=[
        dict(cyl=[11.5, 0.6], bevel=0.1, colour="#101011"),
        dict(
            rz=[[3.5, 0], [4.95, 0], [4.95, 1.4], [4.1, 1.6], [4.1, 7.4], [3.85, 8.0], [3.45, 7.8], [3.45, 0]],
            colour="#c9a24c",
            metal=True,
        ),
        dict(rz=[[1.75, 0], [3.4, 0], [3.4, 7.3], [3.0, 7.6], [1.9, 7.6], [1.75, 7.4], [1.75, 0]], colour=ins),
        dict(cyl=[3.5, 0.5], at=[0, 0, 0.5], colour="#0a0a0a"),
    ],
    c="drw",
    src="UK3",
    tol=0.3,
)
for k, nm, c in (("rca_red", "Phono/line output, right", "#8e1f1c"), ("rca_white", "Phono/line output, left", "#e2ddd0")):
    P.part(
        k,
        nm,
        "socket",
        dict(dia=u3(8.2, "barrel"), protrude=photo(8.0, "RCACU", "about as long as the barrel is wide", 1)),
        dims=dict(seat_dia=u3(11.5), collar_dia=u3(9.9), insert_dia=u3(6.7), hole_dia=u3(3.5)),
        profile=RCA(c),
        look=dict(type="socket", style=k),
        material="gilt barrel, plastic insert",
        colour="#c9a24c",
        finish="gilt, polished",
        standard="rca-panel-jack",
        refs=[("UK3", "four circles"), ("RCACU", "gilt barrel with its insert"), ("CABLED", "with plugs")],
        build=["Use the shared RCA panel socket."],
    )
P.part(
    "ground_post",
    "Ground terminal",
    "terminal",
    dict(dia=u3(8.1), protrude=photo(9.0, "RCACU", "knurled head, seen at an angle", 1.5)),
    dims=dict(slot_w=u3(1.0, tol=0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[5.0, 3.0]),
            dict(
                xy=[
                    [
                        R3((4.05 if k % 2 else 3.8) * math.sin(math.radians(4 * k))),
                        R3((4.05 if k % 2 else 3.8) * math.cos(math.radians(4 * k))),
                    ]
                    for k in range(90)
                ],
                h=6.0,
                at=[0, 0, 3.0],
            ),
            dict(box=[9, 1.0, 1.2], at=[0, 0, 8.0], cut=True),
        ],
        c="drw",
        src="UK3+RCACU",
        tol=0.6,
    ),
    look=dict(type="terminal", style="ground"),
    material="brass, nickel plated",
    colour="#d6cfb8",
    finish="bright",
    standard="ground_terminal_knurled_din464_m4",
    refs=[("UK3", "circle with a slot"), ("RCACU", "knurled head, slotted")],
    build=["Knurled head with a screwdriver slot."],
    motion=dict(kind="rotate", axis="y", range_deg=None),
)
P.part(
    "phono_switch",
    "PH/LN switch",
    "switch",
    dict(w=u3(6.0), hgt=u3(3.0), protrude=est(0.5, "the knob stays inside or just at the sheet", 0.5)),
    dims=dict(knob_w=u3(3.2), knob_h=u3(2.2), travel=u3(2.4, "opening less knob", 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[5.9, 2.9, 0.4], colour="#050505"), dict(box=[2.9, 2.2, 1.6], at=[1.4, 0, 0.3], colour="#2b2b2d")],
        c="drw",
        src="UK3",
        tol=0.3,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#2b2b2d",
    finish="black",
    motion=dict(kind="slide", axis="x", travel_mm=u3(2.4, tol=0.4), positions=["PH", "LN"]),
    refs=[("UK3", "opening and knob"), ("RCACU", "ribbed knob in its slit")],
    build=["Dark opening with a small knob."],
)
P.part(
    "panel_screw",
    "Screw of the socket panel",
    "screw",
    dict(dia=u3(6.0), h=est(2.2, "usual pan head", 0.6)),
    dims=dict(cross_w=photo(3.3, "ACCU", "cross recess", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#121213",
    finish="black, glossy",
    standard="screw_pan_phillips_iso7045",
    refs=[("UK3", "six heads"), ("ACCU", "cross recess")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
P.part(
    "voltage_selector",
    "Voltage selector with clear cover",
    "switch",
    dict(w=u3(42.4), hgt=u3(9.9), protrude=photo(1.4, "ACCU", "clear plate on the panel", 0.6)),
    dims=dict(window_w=u3(12.6), window_h=u3(6.4), window_x=u3(192.9)),
    profile=dict(
        kind="solids",
        base="socket panel; the point is x 193.0, z 48.25",
        solids=[
            dict(box=[12.6, 6.4, 0.5], at=[0.1, 0, 0], colour="#7e2226"),
            dict(box=[4.2, 4.6, 0.4], at=[-3.6, 0, 0.4], colour="#8e3034"),
            dict(
                xy=[
                    [-21.2, -4.95],
                    [-18.6, -4.95],
                    [-18.6, -2.2],
                    [-17.4, -1.4],
                    [-16.2, -2.2],
                    [-16.2, -4.95],
                    [17.3, -4.95],
                    [19.6, -4.1],
                    [21.0, -2.0],
                    [21.2, 0],
                    [21.0, 2.0],
                    [19.6, 4.1],
                    [17.3, 4.95],
                    [-21.2, 4.95],
                ],
                h=0.8,
                at=[0, 0, 0.9],
                colour="#8d8a78",
                alpha=0.25,
            ),
        ],
        c="drw",
        src="UK3+ACCU",
        tol=0.5,
    ),
    look=dict(type="switch", style="slide"),
    material="red slider under a clear plastic plate",
    colour="#7e2226",
    finish="satin; the cover is glossy and clear",
    motion=dict(kind="slide", axis="x", travel_mm=photo(5.0, "ACCU", "window less slider", 1.5), positions=["230 V", "115 V"]),
    refs=[
        ("UK3", "outline of the cover with its notch, window"),
        ("ACCU", "red slider under the clear cover"),
        ("KREAR", "the same"),
    ],
    build=["Red slider in its window.", "Clear plate with a notch at the upper left and a round right end, held by two screws."],
)
P.part(
    "ac_inlet",
    "Power inlet, 2 pins",
    "socket",
    dict(w=u3(20.8), hgt=u3(13.1), protrude=photo(1.2, "ACCU", "rim stands a little proud", 0.5)),
    dims=dict(figure_w=u3(17.05), figure_h=u3(8.6), pin_dia=u3(2.4), pin_pitch=u3(8.6), corner_r=u3(2.2)),
    profile=dict(
        kind="solids",
        base="6.0 behind the panel",
        solids=[
            dict(xy=rrect(20.4, 12.7, 2.0), holes=[rrect(17.05, 8.6, 1.0)], h=7.2),
            dict(box=[18, 10, 1.0], colour="#070707"),
            dict(xy=[[-1.6, -4.3], [1.6, -4.3], [0.5, -2.0], [-0.5, -2.0]], h=6.6),
            dict(xy=[[-1.6, 4.3], [-0.5, 2.0], [0.5, 2.0], [1.6, 4.3]], h=6.6),
            dict(cyl=[2.4, 5.4], at=[-4.3, 0, 0.8], bevel=0.5, colour="#cfcfd0", metal=True),
            dict(cyl=[2.4, 5.4], at=[4.3, 0, 0.8], bevel=0.5, colour="#cfcfd0", metal=True),
        ],
        c="drw",
        src="UK3+ACCU",
        tol=0.3,
    ),
    look=dict(type="socket", style="iec_c8"),
    material="black plastic, metal pins",
    colour="#131314",
    finish="satin",
    standard="iec-c8-inlet",
    refs=[("UK3", "plate, figure, pins"), ("ACCU", "left side round, right side square: a polarised figure 8")],
    build=["Use the shared IEC C8 inlet; the right half of the figure is square."],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
Z0 = 88.15
CONE = lambda r: 91.6 + (164.5 - r) * math.tan(math.radians(39.1)) - Z0
ROWS = [
    (153.345, 168, 0.0, 2.85, 2.005),
    (156.102, 174, 0.8, 2.85, 2.005),
    (159.321, 180, 0.0, 4.057, 3.204),
    (162.536, 186, 0.8, 2.85, 2.005),
]
PH = {168: 4.28 % (360 / 168), 174: 5.165 % (360 / 174), 180: 4.0 % 2, 186: 4.767 % (360 / 186)}
ROWS = [(r, n, R3(PH[n]), b, t) for r, n, _, b, t in ROWS]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=u3(332.0), h=u3(16.05, "from 88.15 to 104.2")),
    dims=dict(
        lip_top_h=photo(3.55, "REAL1", "lip top at 91.7", 0.4),
        cone_angle_deg=photo(39.5, "REAL1+FRONT", "308 and 246 dots", 1),
        shoulder_dia=u3(303.4),
        top_dia=u3(298.75),
        dot_rows=4,
        dot_rise=photo(0.5, "KEYCU", "low round studs", 0.2),
        dot_small_dia_base=u3(2.85),
        dot_small_dia_top=u3(2.0),
        dot_big_dia_base=u3(4.06),
        dot_big_dia_top=u3(3.2),
        top_skin=cut(3.9),
        rim_inner_dia=cut(300.6, tol=1),
        finger_hole_r=cut(112.6, "two holes to lift it, closed by black covers under the mat", 1),
        finger_hole_dia=cut(26.7, tol=1),
    ),
    profile=dict(
        kind="solids",
        base="88.15 above the desk",
        solids=[
            dict(
                rz=[
                    [158.0, 0.6],
                    [165.6, 0],
                    [166.0, 0.5],
                    [166.0, 2.8],
                    [165.4, 3.4],
                    [164.5, 3.55],
                    [164.45, 3.4],
                    [152.0, 13.55],
                    [151.7, 13.7],
                    [151.6, 14.3],
                    [149.375, 16.05],
                    [0, 16.05],
                    [0, 12.7],
                    [146.8, 12.7],
                    [149.4, 10.9],
                    [150.3, 8.0],
                    [150.3, 0.9],
                    [158.0, 0.6],
                ]
            ),
            dict(rz=[[152.0, 13.42], [164.35, 3.35], [164.4, 3.6], [152.1, 13.72], [152.0, 13.42]], colour="#0e0e0f"),
        ],
        dots=[
            dict(r=r, z=R3(CONE(r)), count=n, first_deg=ph, dia=R3(t + 0.15), top_dia=t, rise=0.5, lean_deg=39.1)
            for r, n, ph, b, t in ROWS
        ],
        c="drw",
        src="UK3+REAL1",
        tol=0.3,
    ),
    look=dict(type="turntable_platter", dot_color="#d6d4d0"),
    material="die-cast aluminium",
    colour="#c2c2c4",
    finish="turned lip and shoulder, satin bright; the cone between them is satin black with raised bright dots",
    detail=[
        "Four rows of dots, counted from the spindle: 168, 174, 180 (big) and 186. For 33 1/3 rpm at 50 Hz the big row stands still at 0 %, the others at +7.2, +3.3 and -3.3 %.",
        "Each dot is a low round stud with a flat bright top and black flanks. The list of dots gives the bright tops (2.0 and 3.2 mm); the black flanks widen to 2.85 and 4.06 at the base (dims).",
        "first_deg counts from the rear edge, clockwise seen from above.",
        "Below: ribs and a black magnet ring round the hub (seen in one photo, not measured).",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78]),
    refs=[
        ("UK3", "708 dots from above"),
        ("REAL1", "308 dots of a real unit"),
        ("KEYCU", "dots, lip and shoulder close up"),
        ("PUNDER", "underside"),
        ("CUT", "section: skin, rim, hollow"),
        ("FRONT", "lip in profile"),
    ],
    build=["Revolve the profile.", "Paint the cone black.", "Add the 708 studs from dots."],
    unknown=["ribs and magnet ring of the underside"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=u3(295.0), h=two(2.1, "from 104.2 to 106.3; the near edge reads up to 108.5 in one picture", 1.0)),
    dims=dict(
        ring_dia=photo(273.8, "REAL1", "middle of the grey printed ring, 180 places round it", 1.5),
        ring_w=photo(2.2, "REAL1", "grey printed ring", 0.4),
        hole_dia=est(7.5, "fits the spindle", 0.4),
    ),
    look=dict(type="platter"),
    material="felt",
    colour="#1b1b1c",
    finish="coarse black felt with fine light fibres",
    refs=[("TOP", "mat with its ring"), ("MATCU", "felt and ring close up"), ("FRONT", "thickness")],
    build=["Flat disc.", "One printed ring; the maker logo stays blank."],
    unknown=["exact thickness"],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=u3(7.15), h=two(13.0, "from the mat at 106.3 to 119.3", 0.8)),
    dims=dict(shoulder_z=two(116.7, tol=0.8)),
    profile=dict(
        kind="revolve",
        base="top of the slip mat; it goes on below",
        rz=[[0, -6], [3.575, -6], [3.575, 10.4], [3.2, 11.6], [2.2, 12.6], [1.1, 12.95], [0, 13.0]],
        c="photo",
        src="FRONT+ANGLE",
        tol=0.6,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c8c8ca",
    finish="polished, round top",
    refs=[("UK3", "circles"), ("MATCU", "round top"), ("AMARM", "dome")],
    build=["Revolve the profile."],
)
P.part(
    "motor",
    "Motor under the platter",
    "other",
    dict(dia=opn(109.5), h=opn(4.5, "from the plate at 86.0 to 90.5")),
    dims=dict(
        ring_inner_dia=opn(100.0), stator_dia=opn(78.0, tol=2), stator_hole_dia=opn(39.0, tol=2), cone_dia=opn(13.0, tol=2)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[50.0, 0], [54.75, 0], [54.75, 4.0], [54.2, 4.5], [50.0, 4.5], [50.0, 0]]),
            dict(rz=[[19.5, 0.3], [39.0, 0.3], [39.0, 3.0], [19.5, 3.0], [19.5, 0.3]], colour="#2f6a4a"),
            dict(cyl=[100, 0.3], colour="#1a3a2a"),
            dict(cyl=[13.0, 10.0], bevel=1.5, colour="#b08a48", metal=True),
        ],
        c="photo",
        src="OPEN",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="steel ring, green coils, brass hub",
    colour="#141415",
    finish="black ring, enamelled coils",
    detail=["Hidden while the platter is on; build it only for an open or exploded view."],
    refs=[("OPEN", "motor from above")],
    build=["Ring, coil ring and brass hub."],
    unknown=["number of coils and circuit board under them"],
)
P.part(
    "plate_screw",
    "Screw in the top plate under the platter",
    "screw",
    dict(dia=opn(6.5, "black head", 1), h=est(1.8, "usual pan head", 0.6)),
    look=dict(type="screw"),
    material="steel",
    colour="#111112",
    finish="black",
    refs=[("OPEN", "nine black heads"), ("CUT", "two of them in section")],
    build=["Pan head with a cross recess."],
)
P.part(
    "motor_screw",
    "Screw of the motor",
    "screw",
    dict(dia=opn(7.0, "bright head", 1.2), h=est(2.0, "usual pan head", 0.6)),
    look=dict(type="screw"),
    material="steel",
    colour="#bdbdbf",
    finish="bright",
    refs=[("OPEN", "four bright heads")],
    build=["Pan head with a cross recess."],
)

# ---- power, start and speed ----------------------------------------------------------------------------------------------
WINDOW = lambda r0, r1, a0, a1, n=14: [
    [
        R3(r * math.cos(math.radians(a0 + (a1 - a0) * (k if r == r1 else n - k) / n))),
        R3(r * math.sin(math.radians(a0 + (a1 - a0) * (k if r == r1 else n - k) / n))),
    ]
    for r in (r1, r0)
    for k in range(n + 1)
]  # degrees from the right side, positive toward the player
P.part(
    "power_sleeve",
    "POWER knob, metal sleeve",
    "knob",
    dict(dia=u3(29.22), h=opn(25.6, "rim at 111.6", 0.5)),
    dims=dict(
        opening_dia=photo(30.2, "PKNOB", "dark seam round the knob", 0.4),
        inner_dia=u3(26.0),
        step_dia=u3(28.0),
        notch_z=photo(105.8, "PKNOB", "height of the low part against the knob, both seen in one photo", 0.8),
        notch_from_deg=u3(128, "from the rear edge the high rim runs from 308 clockwise to 232", 3),
        window_z0=opn(90.2, tol=0.8),
        window_z1=opn(109.1, tol=0.8),
        window_edge_deg=opn(14, "front edge, from the right side toward the player", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[13.0, 0], [14.61, 0], [14.61, 25.0], [14.3, 25.5], [13.6, 25.6], [13.0, 25.3], [13.0, 0]]),
            dict(xy=WINDOW(11.5, 18, 128, 232), h=9, at=[0, 0, 19.8], cut=True),
            dict(xy=WINDOW(11.5, 18, -52, 14), h=18.9, at=[0, 0, 4.2], cut=True),
        ],
        c="drw",
        src="UK3+OPEN+PKNOB",
        tol=0.6,
    ),
    look=dict(type="power_switch_knob", style="metal"),
    material="metal or metallised plastic",
    colour="#a3a5a8",
    finish="satin silver, bright rim",
    detail=[
        "On the left the rim is cut down 5.8 mm with rounded ends, so that the ribbed edge of the black cap can be gripped.",
        "The red strobe window sits in its side toward the platter.",
    ],
    refs=[
        ("UK3", "plan: the high rim ends at the left"),
        ("PKNOB", "low part of the rim"),
        ("MATCU", "window from the rear"),
        ("ANGLE", "window lit"),
    ],
    build=["Turn the sleeve, cut the low part and the window."],
    unknown=["radius of the rounded ends of the low part"],
)
P.part(
    "power_cap",
    "POWER knob, cap",
    "knob",
    dict(dia=u3(24.8), h=opn(25.5, "face level with the rim of the sleeve", 0.6)),
    dims=dict(face_dia=u3(23.4), ribs=u3(120, "teeth counted on a part of the drawing", 6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [
                        R3((12.4 if k % 2 else 12.05) * math.sin(math.radians(1.5 * k))),
                        R3((12.4 if k % 2 else 12.05) * math.cos(math.radians(1.5 * k))),
                    ]
                    for k in range(240)
                ],
                h=24.6,
            ),
            dict(rz=[[0, 24.5], [12.0, 24.5], [11.7, 25.5], [0, 25.5]]),
        ],
        c="drw",
        src="UK3+PKNOB",
        tol=0.4,
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#19191a",
    finish="satin black, fine ribs round the edge, light printing",
    printed=["OFF", "ON", "POWER", "arc with an arrow head at each end"],
    detail=["Drawn as in the user guide (OFF). In the maker pictures the cap is turned about 40 degrees clockwise: ON."],
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "length of the arc on the cap", 25)),
    refs=[("PKNOB", "ribs and printing"), ("UK3", "toothed circle"), ("MATCU", "the same from the rear")],
    build=["Revolve, rib the edge."],
    unknown=["true angle between OFF and ON"],
)
P.part(
    "strobe_window",
    "Strobe light window",
    "lamp",
    dict(w=opn(6.0, tol=1.5), d=opn(15.0, "length along the round side", 2), h=opn(18.9, "from 90.2 to 109.1", 1)),
    dims=dict(cover_r=u3(14.4)),
    profile=dict(
        kind="solids",
        base="top face; the point is the middle of the knob",
        solids=[
            dict(xy=WINDOW(12.6, 13.4, -51, 13), h=18.7, at=[0, 0, 4.3], colour="#ff2a1c", glow=1.0),
            dict(xy=WINDOW(13.6, 14.45, -51.5, 13.5), h=18.8, at=[0, 0, 4.25], colour="#f3b9b0", alpha=0.3),
        ],
        c="photo",
        src="OPEN+ANGLE",
        tol=0.8,
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#ff2a1c", where="the window glows red and lights the dots beside it and the plate below"),
    material="clear plastic over red lamps",
    colour="#e8281f",
    finish="gloss",
    refs=[("MATCU", "lit window"), ("ANGLE", "lit window from the right"), ("PKNOB", "red light on the dots")],
    build=["A red glowing face behind a clear cover that follows the round side."],
    unknown=["rear edge of the window: hidden in every sharp picture, taken from the opening seen in ANGLE"],
)
P.part(
    "start_frame",
    "Frame of START/STOP",
    "bezel",
    dict(w=u3(44.0), d=u3(34.0), h=photo(1.6, "KEYCU", "steps of the frame", 0.6)),
    dims=dict(opening_w=u3(44.0), opening_d=u3(34.0), opening_corner_r=0.5, step_w=u3(40.0), step_d=u3(30.0)),
    profile=dict(
        kind="solids",
        base="1.2 below the top face",
        solids=[
            dict(xy=rect(43.8, 33.8), holes=[rect(41.4, 31.4)], h=1.5),
            dict(xy=rect(41.6, 31.6), holes=[rect(40.6, 30.6)], h=2.4),
            dict(box=[41.5, 31.5, 0.4]),
        ],
        c="drw",
        src="UK3+KEYCU",
        tol=0.5,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0b0b0c",
    finish="gloss black",
    refs=[("UK3", "four rectangles"), ("KEYCU", "steps close up"), ("PITCHCU", "gloss")],
    build=["Frame with two steps let into the plate."],
    unknown=["depth"],
)
P.part(
    "start_key",
    "START/STOP key",
    "button",
    dict(
        w=u3(39.2, "second rectangle; the opening is 40 x 30"),
        d=u3(29.2),
        h=two(3.6, "top at 89.6; 90.0 in the photo without the platter", 0.5),
    ),
    dims=dict(
        top_w=two(38.4, "overlay with the front view; the drawing has 37.7", 0.6),
        top_d=two(28.4, "overlay with the front view; the drawing has 27.7", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -0.6], [0, 2.7], [0.4, 3.6]], w=39.2, d=29.2, r=0.5)],
        c="drw",
        src="UK3+OPEN",
        tol=0.4,
    ),
    look=dict(type="button", style="rect metal"),
    material="metal cap or metallised plastic",
    colour="#c9c9ca",
    finish="brushed satin silver, mirror-like bevel all round, black lettering",
    light=dict(colour="#ff2222", where="the lettering turns red while the platter runs"),
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual push button", 0.6)),
    refs=[("UK3", "plan"), ("KEYCU", "bevel close up"), ("FRONT", "height"), ("OPEN", "height")],
    build=["Box with a narrow bevel."],
)


def frame(id, name, w, d, keys, kw, kd, src="KEYCU"):
    P.part(
        id,
        name,
        "bezel",
        dict(w=u3(w), d=u3(d), h=est(2.2, "depth of the sunk frame", 0.7)),
        dims=dict(opening_w=u3(w), opening_d=u3(d), opening_corner_r=0.4, key_hole_w=u3(kw), key_hole_d=u3(kd)),
        profile=dict(
            kind="solids",
            base="2.0 below the top face",
            solids=[
                dict(xy=rect(w - 0.2, d - 0.2), holes=[rect(kw, kd, x) for x in keys], h=1.4),
                dict(xy=rect(w - 0.2, d - 0.2), holes=[rect(w - 1.4, d - 1.4)], h=2.15),
                dict(box=[w - 0.3, d - 0.3, 0.3]),
            ],
            c="drw",
            src="UK3",
            tol=0.4,
        ),
        look=dict(type="bezel"),
        material="plastic",
        colour="#0b0b0c",
        finish="satin black, sunk, glossy edge",
        refs=[("UK3", "plan"), (src, "sunk frame close up")],
        build=["Sunk frame with one opening for each key."],
        unknown=["depth"],
    )


frame("reverse_frame", "Frame of REVERSE and RESET", 25.7, 9.7, [0], 23.18, 7.18)
frame("speed_frame", "Frame of the speed keys", 52.7, 9.7, [-13.5, 13.5], 23.18, 7.18)
frame("range_frame", "Frame of the pitch range keys", 45.7, 13.2, [-11.75, 11.75], 19.18, 10.18, "RANGECU")


def key(id, name, w, d, src):
    P.part(
        id,
        name,
        "button",
        dict(w=u3(w), d=u3(d), h=two(1.6, "top at 87.6; 87.5 to 88.5 in the pictures", 0.5)),
        dims=dict(edge_bevel=u3(0.45)),
        profile=dict(
            kind="solids",
            solids=[dict(inset=[[0, -1.6], [0, 1.25], [0.35, 1.6]], w=w, d=d, r=0.4)],
            c="drw",
            src="UK3+OPEN",
            tol=0.5,
        ),
        look=dict(type="button", style="slim"),
        material="plastic",
        colour="#d2d2d1",
        finish="pearl silver-white, fine sparkle, black lettering",
        light=dict(colour="#ff1f35", where="only the lettering lights red when the key is on"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "tact switch", 0.4)),
        refs=[("UK3", "plan"), (src, "close up, lit lettering"), ("OPEN", "height")],
        build=["Small bar with a fine bevel."],
    )


key("small_key", "Key 22 x 6 (33, 45, REVERSE, RESET)", 22.0, 6.0, "KEYCU")
key("range_key", "Pitch range key", 18.0, 9.0, "RANGECU")

# ---- pitch ---------------------------------------------------------------------------------------------------------------
P.part(
    "pitch_panel",
    "Pitch fader panel",
    "plate",
    dict(w=u3(31.75), d=u3(125.44), h=opn(4.0, "recess floor at 83.3, frame level with the top face", 1)),
    dims=dict(
        opening_w=u3(31.75),
        opening_d=u3(125.44),
        opening_corner_r=0.4,
        recess_x0=u3(425.65),
        recess_x1=u3(445.1),
        recess_y0=u3(209.4),
        recess_y1=u3(331.9),
        recess_floor_z=opn(83.3, tol=0.8),
        slot_w=u3(2.7),
        slot_len=u3(113.0),
    ),
    profile=dict(
        kind="solids",
        base="82.0 above the desk; the point is the middle of the panel",
        solids=[
            dict(xy=rect(31.6, 125.3), holes=[rrect(2.7, 113.0, 0.4, 435.5 - 430.575, 0)], h=1.3),
            dict(xy=rect(31.6, 125.3), holes=[rect(19.45, 122.5, 435.375 - 430.575, 0.08)], h=3.6),
            dict(xy=rect(31.6, 125.3), holes=[rect(28.95, 122.5, 430.4 - 430.575, 0.08)], h=4.05),
            dict(xy=[[-15.7, -62.5], [-15.7, 62.5], [-15.0, 62.5], [-15.0, -62.5]], h=4.1),
            dict(box=[9.4, 122.3, 0.3], at=[-9.6, 0.08, 3.6]),
            dict(box=[9, 118, 0.3], at=[4.9, 0, -0.4], colour="#020202"),
        ],
        c="drw",
        src="UK3+OPEN",
        tol=0.5,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#161617",
    finish="satin black, fine frame with glossy edges; light grey on the silver unit",
    detail=[
        "A narrow left strip lies nearly level with the top and carries the scale and the green light; the rest is a trough 2.7 mm deep with the fader slit in its floor."
    ],
    refs=[("UK3", "plan"), ("PITCHCU", "strip, trough and frame close up"), ("AMARM", "the same in silver")],
    build=["Frame, strip and trough from flat layers.", "Slit 2.7 x 113 mm in the floor."],
    unknown=["exact step between strip and top face"],
)
NAR = [
    [-10, 0.8],
    [-10, 2.2],
    [-9.3, 2.5],
    [-8.0, 2.8],
    [-6.7, 3.4],
    [-5.6, 4.4],
    [-4.7, 5.8],
    [-4.0, 7.5],
    [-3.6, 9.0],
    [-3.5, 10.0],
    [-3.0, 10.7],
    [2.6, 10.7],
    [3.4, 10.1],
    [3.6, 9.0],
    [4.0, 7.5],
    [4.7, 5.8],
    [5.6, 4.4],
    [6.7, 3.4],
    [8.0, 2.8],
    [9.3, 2.5],
    [10, 2.2],
    [10, 0.8],
]
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=u3(16.5),
            d=u3(20.0),
            h=two(10.7, "ridge at 94.2 from the trough floor; the photo without the platter gives 95.1", 0.9),
            color="#c2c0bc",
            finish="satin silver",
            line=True,
            line_color="#8a8884",
        )
    ),
    dims=dict(
        ridge_d=u3(7.0),
        line_w=u3(16.5),
        line_d=u3(1.0),
        foot_z=two(85.7, "upper edge of the front foot; 86.5 in the photo without the platter", 0.8),
    ),
    profile=dict(
        kind="two outlines",
        wide=[[-8.25, 0], [8.25, 0], [8.25, 10.7], [-8.25, 10.7]],
        narrow=NAR,
        c="drw",
        src="UK3+PITCHCU",
        tol=0.8,
    ),
    look=dict(type="pitch_fader"),
    material="metal or metallised plastic",
    colour="#c2c0bc",
    finish="satin silver; two fine lines across the flat ridge",
    motion=dict(kind="slide", axis="y", travel_mm=u3(100.0, "printed scale from -8 to +8")),
    refs=[("UK3", "plan with the ridge"), ("PITCHCU", "hollow front flank"), ("AMARM", "from the right"), ("FRONT", "height")],
    build=["Side outline pulled 16.5 mm wide."],
    unknown=["curve of the rear flank: taken as the mirror image of the front one"],
)
P.part(
    "zero_light",
    "Zero mark light",
    "led",
    dict(w=u3(5.3), d=u3(2.3), h=est(0.15, "flush lens", 0.1)),
    look=dict(type="led", style="bar"),
    light=dict(colour="#38d23a", where="green while RESET holds the pitch at 0"),
    material="plastic",
    colour="#2fae32",
    finish="green window, dark when off",
    refs=[("UK3", "window beside the middle of the scale"), ("PITCHCU", "window with an edge"), ("FRONT", "green")],
    build=["Flush window in the left strip."],
)


def KNURL(r0, r1, n):
    return [
        [R3((r1 if k % 2 else r0) * math.sin(math.pi * k / n)), R3(-(r1 if k % 2 else r0) * math.cos(math.pi * k / n))]
        for k in range(2 * n)
    ]


P.part(
    "knob_seat",
    "Round well of a small knob",
    "ring",
    dict(dia=u3(11.7), h=est(4.0, "the well looks about as deep as the knob is thick; its floor is dark", 1.5)),
    dims=dict(opening_dia=u3(11.7), inner_dia=u3(9.5)),
    profile=dict(
        kind="solids",
        base="3.9 below the top face",
        solids=[dict(rz=[[0, 0], [5.85, 0], [5.85, 4.0], [5.35, 4.0], [5.1, 3.4], [5.1, 0.4], [0, 0.4]])],
        c="est",
        src="KNOBCU",
        tol=1.5,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#070708",
    finish="gloss black edge",
    refs=[("UK3", "circle"), ("KNOBCU", "deep dark well")],
    build=["Thin-walled cup let into the plate."],
    unknown=["depth"],
)
P.part(
    "small_knob",
    "Small knob (TORQUE, BRAKE ADJUST)",
    "knob",
    dict(dia=u3(8.5), h=opn(8.0, "top at 94.0", 1.0)),
    dims=dict(top_dia=u3(7.0, tol=0.4), toothed_dia=u3(7.98), dot_dia=u3(1.0), dot_r=u3(2.6)),
    profile=dict(
        kind="solids",
        base="top face; it goes on 3 below it",
        solids=[
            dict(xy=KNURL(3.95, 4.25, 45), h=6.0, at=[0, 0, -3]),
            dict(xy=KNURL(3.75, 4.0, 45), h=10.4, at=[0, 0, -3]),
            dict(rz=[[0, 7.3], [3.75, 7.3], [3.5, 8.0], [0, 7.95]]),
            dict(cyl=[1.0, 0.06], at=[0, -2.6, 7.97], colour="#e6e6e6"),
        ],
        c="drw",
        src="UK3+OPEN",
        tol=0.6,
    ),
    look=dict(type="knob", style="fluted"),
    material="plastic or metal",
    colour="#151516",
    finish="satin black with fine teeth and a spun top; bright spun metal on the silver unit",
    motion=dict(
        kind="rotate", axis="z", range_deg=u3(280, "dots from 219.8 clockwise to 140.3 degrees from the rear", 5), default_deg=0
    ),
    refs=[("UK3", "toothed circles and pointer dot"), ("KNOBCU", "spun top, white dot"), ("AMARM", "silver version")],
    build=["Toothed cylinder with a spun top and a white dot."],
)

# ---- stylus light --------------------------------------------------------------------------------------------------------
P.part(
    "light_socket",
    "Socket of the stylus light",
    "socket",
    dict(
        dia=photo(10.4, "LIGHT", "flange against the body of the light", 0.5),
        h=photo(6.6, "LIGHT", "from the plate to the top of the barrel", 0.8),
    ),
    dims=dict(
        opening_dia=est(8.0, "thread through the plate", 1),
        barrel_dia=photo(8.3, "LIGHT", "standard RCA barrel", 0.4),
        neck_dia=photo(7.6, "LIGHT", tol=0.5),
        hole_dia=photo(3.3, "LIGHT", "pin hole", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [5.2, 0],
                    [5.2, 0.8],
                    [4.6, 1.4],
                    [3.8, 1.6],
                    [3.8, 4.4],
                    [4.15, 4.9],
                    [4.15, 6.2],
                    [3.8, 6.6],
                    [3.1, 6.4],
                    [3.1, 4],
                    [0, 4],
                ]
            ),
            dict(rz=[[1.65, 4], [3.1, 4], [3.1, 6.3], [1.65, 6.3], [1.65, 4]], colour="#0b0b0b"),
        ],
        c="photo",
        src="LIGHT",
        tol=0.6,
    ),
    look=dict(type="socket", style="rca"),
    material="nickel-plated brass, black insert",
    colour="#b8ab8e",
    finish="bright, warm silver",
    refs=[("LIGHT", "socket beside the pulled light"), ("UK3", "place"), ("PITCHCU", "with the light in it")],
    build=["Collar, narrow neck and rolled barrel of an RCA socket."],
)
P.part(
    "stylus_light",
    "Stylus light",
    "lamp",
    dict(dia=u3(11.5), h=two(36.1, "from 87.4 to 123.5; the body starts at 92.7", 0.8)),
    dims=dict(
        body_z0=two(92.7, "overlay with the front view", 0.6),
        shell_dia=two(9.5, "plug shell below the body, overlay with the front view", 0.5),
        slot_z0=two(110.0, tol=1),
        slot_z1=two(122.0, tol=1),
        slot_w=photo(3.8, "LIGHT", "round-ended opening in its side", 0.5),
        plug_pin_dia=photo(3.2, "LIGHT", "RCA pin", 0.3),
        plug_len=photo(16.0, "LIGHT", "pin and shell below the body", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="87.4 above the desk",
        solids=[
            dict(rz=[[4.25, 0], [4.75, 0], [4.75, 5.4], [4.25, 5.4], [4.25, 0]], colour="#c2b595", metal=True),
            dict(rz=[[0, 5.3], [5.5, 5.3], [5.75, 5.7], [5.75, 35.6], [5.3, 36.1], [0, 36.1]]),
            dict(box=[3.8, 5.0, 12.0], r=1.8, at=[0, -4.8, 22.6], cut=True),
            dict(box=[2.6, 1.0, 10.0], r=0.8, at=[0, -2.7, 23.6], colour="#e9eef6", glow=0.6),
        ],
        c="photo",
        src="LIGHT+FRONT",
        tol=0.7,
    ),
    look=dict(type="target_light"),
    light=dict(colour="#f2f5ff", where="white light from the slot in its side toward the needle"),
    material="turned aluminium, nickel-plated plug",
    colour="#cfd0d1",
    finish="fine turned rings on the side, spun top, bright bevel",
    detail=["It is an RCA plug: its shell is pushed over the socket and turns freely by 360 degrees."],
    motion=dict(kind="rotate", axis="z", range_deg=360),
    refs=[("LIGHT", "pulled out: pin, shell, slot"), ("FRONT", "height and shell"), ("PITCHCU", "standing in its socket")],
    build=["Turned rod with a round-ended slot in the side that looks at the platter, thin shell below."],
)

# ---- tonearm base --------------------------------------------------------------------------------------------------------
V = (-0.1042, 0.9946, 0)
U = (0.9946, 0.1042, 0)
HS = (-0.552, 0.834, 0)
G2 = (0.7739, 0.6333, 0)  # along the arm body to the player, across it, along the shell, along bracket and gimbal
arm = lambda t, u=0.0: (398.5 + t * V[0] + u * U[0], 90.5 + t * V[1] + u * U[1])
YAW = math.degrees(math.atan2(G2[1], G2[0]))
P.part(
    "height_ring",
    "Arm height ring",
    "dial",
    dict(dia=r8(97.8), h=two(12.1, "from 85.5 to 97.6", 0.7)),
    dims=dict(
        opening_dia=r8(98.6, "edge of the hole in the top plate", 0.5),
        knurl_dia=r8(95.0),
        knurl_pitch=r8(1.15, "zigzag line in the drawing", 0.1),
        chamfer_z=two(95.7),
        inner_dia=r8(72.6),
        finger_recess_depth=photo(1.6, "ANGLE", "long kidney-shaped hollow in the ring face", 0.7),
    ),
    profile=dict(
        kind="solids",
        base="85.5 above the desk",
        solids=[
            dict(rz=[[36.35, 0], [48.9, 0], [48.9, 1.2], [47.0, 1.8], [36.35, 1.8], [36.35, 0]]),
            dict(xy=KNURL(46.7, 47.5, 260), holes=[circ(36.35, 72)], h=8.0, at=[0, 0, 1.7]),
            dict(rz=[[36.35, 9.6], [47.0, 9.6], [47.0, 10.2], [45.9, 11.6], [45.0, 12.1], [36.35, 12.1], [36.35, 9.6]]),
            dict(xy=outline("F2172", 398.5, 90.5), h=4, at=[0, 0, 10.5], cut=True),
        ]
        + [
            dict(rz=[[47.4, z], [47.6, z], [47.6, z + 0.25], [47.4, z + 0.25], [47.4, z]], colour="#050505")
            for z in (3.0, 4.2, 5.4, 6.6, 7.8, 9.0)
        ],
        c="drw",
        src="R8+ANGLE",
        tol=0.6,
    ),
    look=dict(type="arm_height_ring", style="knurled"),
    material="plastic or painted metal",
    colour="#151516",
    finish="satin black, diamond knurl round the side, light printing on the face",
    detail=[
        "It turns under the arm base and lifts it by 0 to 6 mm; it does not rise itself.",
        "The side carries rows of small pyramids about 1.15 mm wide.",
        "A long hollow in its face serves as a finger grip.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=r8(180, "30 degrees for each millimetre from 0 to 6", 3)),
    refs=[
        ("R8", "circles, scale, hollow"),
        ("UK3", "the same piece"),
        ("ANGLE", "knurl and hollow"),
        ("DIALCU", "scale and groove close up"),
        ("AMARM", "knurl of a real unit"),
    ],
    build=["Turned ring, pyramids round the side, hollow in the face."],
    unknown=["depth of the hollow"],
)
BASE = 97.0
P.part(
    "arm_base",
    "Arm base",
    "other",
    dict(dia=r8(72.5), h=two(7.6, "from 97.0 to the top of the dial arm at 104.6", 0.7)),
    dims=dict(
        disc_top_z=two(99.1),
        dial_arm_top_z=two(104.6),
        dial_drum_dia=r8(22.72),
        lever_barrel_top_z=two(103.2, "both ends read in one picture", 0.8),
        rest_bush_dia=r8(10.0),
        rest_bush_top_z=two(105.9),
        rest_bush_bottom_z=cut(98.8),
        dial_drum_bottom_z=cut(98.2),
        slot_w=r8(3.5),
        slot_len=r8(9.5),
    ),
    profile=dict(
        kind="solids",
        base="97.0 above the desk; the point is the pivot",
        solids=[
            dict(rz=[[0, 0], [36.2, 0], [36.2, 1.4], [35.3, 2.1], [0, 2.1]]),
            dict(xy=outline("F2167", 398.5, 90.5), h=6.0, at=[0, 0, 1.25]),
            dict(xy=[[6.4, -5.0], [33.0, -5.0], [33.0, 15.0], [6.4, 15.0]], h=7.6),
            dict(cyl=[22.72, 6.1], at=[39.8, 5.0, 1.2]),
            dict(xy=[[25.0, 3.8], [27.8, 5.05], [25.0, 6.3]], h=0.6, at=[0, 0, 7.6]),
            dict(rz=[[0, 0], [4.4, 0], [4.4, 20.5], [0, 20.5]], at=[4.5, 19.6, 1.8], axis=[1, 0, 0]),
            dict(xy=[[4.5, 15], [26.0, 15], [26.0, 22.9], [25.2, 24.0], [4.5, 24.0]], h=4.2),
            dict(cyl=[8.7, 5.5], at=[20.5, 21.0, 2.0], cut=True),
            dict(box=[3.5, 9.5, 8], r=1.6, at=[20.5, 21.0, 1.6], colour="#030303", cut=True),
            dict(path=[[1.7, 27.5, 4.6], [0.3, 50.0, 6.0]], dia=5.2),
            dict(cyl=[10.0, 7.1], bevel=0.4, at=[0, 54.3, 1.8]),
            dict(rz=[[13.6, 0], [15.835, 0], [15.835, 10.4], [15.4, 10.9], [14.0, 10.9], [13.6, 10.4], [13.6, 0]]),
            dict(
                xy=[
                    [-31.0, -7],
                    [-24, -1.5],
                    [-21.5, 9],
                    [-16.9, 14.3],
                    [-10.1, 16.7],
                    [-9.7, 21.3],
                    [-12, 26],
                    [-22, 24],
                    [-29, 12],
                ],
                h=4.8,
            ),
        ],
        c="drw",
        src="R8+ANGLE",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#1a1a1b",
    finish="satin black paint; bright satin silver on the silver unit",
    detail=[
        "Flat disc with everything cast on it: a raised arm to the round drum under the ANTI-SKATING dial, a half-round barrel with the slit of the lifter lever, a round bar with a bush for the arm rest, a collar round the bearing.",
        "A small raised arrow points at the dial.",
        "The base rises up to 6 mm when the height ring is turned; it is built at 0.",
    ],
    refs=[
        ("R8", "every outline from above"),
        ("UK3", "the same lines"),
        ("ANGLE", "the shapes at an angle, silver"),
        ("DIALCU", "arm, arrow and lever barrel in black"),
        ("RESTCU", "bar and bush"),
    ],
    build=["Disc, then the raised parts of the profile.", "Cut the lever slit.", "Give every cast edge a small round."],
    unknown=["exact height of the lever barrel and of the screw boss"],
)
P.part(
    "bearing_cup",
    "Bearing cup",
    "other",
    dict(dia=r8(25.4), h=two(13.0, "top at 110.1", 0.8)),
    dims=dict(black_ring_dia=r8(27.2)),
    profile=dict(
        kind="solids",
        base="97.1 above the desk",
        solids=[
            dict(rz=[[0, 0], [13.5, 0], [13.5, 10.0], [0, 10.0]], colour="#0c0c0d"),
            dict(rz=[[0, 9.5], [12.7, 9.5], [12.7, 11.4], [11.4, 12.4], [8.5, 13.0], [0, 13.0]]),
        ],
        c="drw",
        src="R8+ANGLE",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="metal in a black ring",
    colour="#8d8a84",
    finish="nickel, satin",
    refs=[("R8", "circles"), ("ANGLE", "nickel dome in a black ring"), ("DIALCU", "coloured wires come out of it at the rear")],
    build=["Revolve the profile."],
)
P.part(
    "height_lock",
    "Arm height lock",
    "knob",
    dict(dia=r8(10.0), h=two(3.8, "from 99.1 to 102.9", 0.5)),
    dims=dict(lever_to_y=r8(66.5), lever_w=r8(3.1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [5.0, 0], [5.0, 3.4], [4.6, 3.8], [0, 3.8]]),
            dict(path=[[0, -3.5, 1.7], [0, -10.95, 1.7]], dia=3.0),
        ],
        c="drw",
        src="R8+DIALCU",
        tol=0.4,
    ),
    look=dict(type="tonearm_lock"),
    material="plastic",
    colour="#151516",
    finish="satin black, LOCK and an arrow moulded into the top",
    motion=dict(
        kind="rotate", axis="z", range_deg=est(90, "locked and open; not seen in two positions", 40), positions=["LOCK", "open"]
    ),
    refs=[("R8", "knob and lever"), ("DIALCU", "close up"), ("ANGLE", "at an angle")],
    build=["Round knob with a round lever to the rear."],
)
P.part(
    "antiskate_dial",
    "ANTI-SKATING dial",
    "dial",
    dict(dia=r8(23.0), h=two(5.7, "from 104.3 to 110.0", 0.5)),
    dims=dict(face_dia=r8(19.0), dish_dia=r8(7.0), dish_depth=photo(0.9, "DIALCU", "round hollow in the middle", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=KNURL(11.25, 11.5, 100), h=4.0),
            dict(rz=[[3.5, 3.9], [11.3, 3.9], [11.3, 4.4], [9.8, 5.5], [9.5, 5.7], [3.7, 5.7], [3.5, 5.5], [3.5, 3.9]]),
            dict(cyl=[7.2, 4.8]),
        ],
        c="drw",
        src="R8+DIALCU",
        tol=0.4,
    ),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#19191a",
    finish="satin black, knurled side, light printing",
    printed=["ANTI-SKATING", "dot at 0", "0 1 2 3"],
    motion=dict(kind="rotate", axis="z", range_deg=r8(208, "from the dot at 284.2 to the mark of 3 at 75.9 degrees", 3)),
    refs=[("R8", "circles and scale"), ("DIALCU", "close up"), ("UK3", "the same dial")],
    build=["Revolve the profile, knurl the side, dish in the middle."],
)
rot2 = lambda p, a: [p[0] * math.cos(a) + p[1] * math.sin(a), -p[0] * math.sin(a) + p[1] * math.cos(a)]
BPLAN = [
    [-34.2, -7.0],
    [-33.4, -7.0],
    [-26, -5.2],
    [-20, -4.6],
    [0, -4.6],
    [3.5, -3.5],
    [4.8, 0],
    [3.5, 3.5],
    [0, 4.6],
    [-20, 4.6],
    [-26, 5.2],
    [-33.4, 7.0],
    [-34.8, 6.0],
    [-35.6, 0],
    [-34.8, -6.0],
]
BR = [
    [-35.6, 0],
    [-35.2, 14],
    [-34.2, 26.0],
    [-33.2, 33.5],
    [-31.8, 38.2],
    [-29.8, 41.2],
    [-27.0, 43.0],
    [-23.5, 44.1],
    [-19, 44.8],
    [-10, 46.6],
    [-4.8, 47.4],
    [4.8, 47.4],
    [4.8, 43.4],
    [-4.8, 43.4],
    [-9.0, 41.9],
    [-18, 41.2],
    [-22.5, 40.0],
    [-25.6, 36.6],
    [-27.2, 28.0],
    [-28.4, 14],
    [-26.8, 5.5],
    [-24.0, 2.6],
    [-22.0, 0],
]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(
        w=r8(40.4, "from its foot to the far side of the pivot"),
        d=r8(14.0, "at the foot; 9.2 over the pivot", 0.6),
        h=two(47.4, "from 96.3 to 143.7", 0.8),
    ),
    dims=dict(
        foot_x=r8(371.0), foot_y=r8(69.5), outer_corner_z=two(139.6), arch_inner_top_z=two(137.9), inner_corner_z=two(133.3)
    ),
    profile=dict(
        kind="solids",
        base="96.3 above the desk; the point is the pivot",
        solids=[dict(pts=BR, d=16, within=dict(xy=BPLAN, h=60, at=[0, 0, -2]))],
        c="drw",
        src="R8+ANGLE",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#1a1a1b",
    finish="satin black, round edges; satin silver on the silver unit",
    detail=[
        "One curved leg stands behind the pivot on the left and reaches over it like a hook; it carries the upper pivot nut.",
        "Broad at the foot, narrow over the pivot, all edges rounded.",
    ],
    refs=[
        ("R8", "plan"),
        ("ANGLE", "leg and arch from the right"),
        ("REAL1", "height of a real unit"),
        ("AMARM", "from the right"),
        ("RESTCU", "round edges, black"),
    ],
    build=["Side outline pulled through the width, cut to the plan outline.", "Round all edges about 1 mm."],
    unknown=["section of the leg behind the ring"],
)
P.part(
    "pivot_nut",
    "Upper pivot nut",
    "screw",
    dict(dia=r8(10.0), h=two(5.8, "from 138.8 to 144.6", 0.5)),
    dims=dict(screw_dia=r8(6.4, tol=0.4), slot_w=r8(0.7, tol=0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=KNURL(4.9, 5.0, 40), h=5.4),
            dict(rz=[[0, 5.3], [4.95, 5.3], [4.6, 5.8], [3.4, 5.8], [3.2, 5.2], [0, 5.2]]),
            dict(cyl=[6.0, 5.5], bevel=0.2, colour="#c8b27a", metal=True),
            dict(box=[5.8, 0.7, 0.05], at=[0, 0, 5.48], turn=62, colour="#1a1712"),
        ],
        c="drw",
        src="R8+ANGLE",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel nut, brass screw",
    colour="#a9a9aa",
    finish="bright",
    refs=[("R8", "circles and slot"), ("ANGLE", "nut with its screw"), ("AMARM", "finely ribbed side")],
    build=["Ribbed nut with a slotted screw in it."],
)
GR = [
    [-20.0, 9.0],
    [-18.6, 6.4],
    [-15.6, 4.4],
    [-9.0, 1.2],
    [0, 0],
    [9.0, 1.2],
    [15.6, 4.4],
    [18.6, 6.4],
    [20.0, 9.0],
    [20.4, 14.5],
    [19.6, 17.4],
    [17.6, 20.0],
    [14.4, 22.2],
    [10.0, 23.9],
    [5.0, 25.0],
    [4.4, 25.3],
    [-4.4, 25.3],
    [-5.0, 25.0],
    [-10.0, 23.9],
    [-14.4, 22.2],
    [-17.6, 20.0],
    [-19.6, 17.4],
    [-20.4, 14.5],
]
GI = [
    [-15.2, 10.2],
    [-12.6, 7.4],
    [-7.6, 4.6],
    [0, 3.6],
    [7.6, 4.6],
    [12.6, 7.4],
    [15.2, 10.2],
    [15.4, 14.6],
    [14.2, 16.8],
    [11.4, 18.9],
    [7.6, 20.5],
    [4.0, 21.4],
    [-4.0, 21.4],
    [-7.6, 20.5],
    [-11.4, 18.9],
    [-14.2, 16.8],
    [-15.4, 14.6],
]
P.part(
    "gimbal",
    "Gimbal ring",
    "other",
    dict(
        w=r8(42.6, "from the screw at the front right to the one at the rear left"),
        d=two(8.0, tol=1),
        h=two(25.3, "from 111.0 to 136.3", 1),
    ),
    dims=dict(side_boss_dia=two(8.5, tol=0.7), axis_z=two(123.8, tol=0.6), cross_tube_dia=two(8.0, tol=0.8)),
    profile=dict(
        kind="solids",
        base="111.0 above the desk; the point is the pivot",
        solids=[dict(pts=GR, d=8.0, round=0.8), dict(pts=GI, d=20, cut=True), dict(cyl=[9.4, 5.0], at=[0, 0, 20.6], bevel=0.4)]
        + [dict(cyl=[8.5, 6.6], at=[s * 14.7, 0, 12.8], axis=[s, 0, 0], bevel=0.5) for s in (1, -1)]
        + [
            dict(
                rz=[[0, 0], [4.7, 0], [4.0, 6.5], [3.3, 7.0], [3.3, 9.5], [0, 9.5]],
                at=[s * 6.6, 0, 12.8],
                axis=[s, 0, 0],
                colour="#8d8a84",
                metal=True,
            )
            for s in (1, -1)
        ],
        c="photo",
        src="ANGLE+AMARM",
        tol=1.2,
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#8d8a84",
    finish="nickel, satin; the ring is black on the black unit where the bracket is black (seen dark in DIALCU)",
    detail=[
        "A ring round the arm body: from the hub under the pivot nut two arms slope down to round bosses with the side screws, below it closes over the bearing cup.",
        "Two short cross tubes join the arm body to the side bosses.",
    ],
    refs=[
        ("ANGLE", "sloping arms and bosses"),
        ("AMARM", "the same on a real unit"),
        ("R8", "plan"),
        ("DIALCU", "side boss close up"),
    ],
    build=["Ring outline 8 mm thick, hub, two bosses, two cross tubes."],
    unknown=["lower part of the ring: mostly hidden"],
)
P.part(
    "side_screw",
    "Side pivot screw",
    "screw",
    dict(dia=r8(8.0, tol=0.6), h=r8(1.9, "two steps in the plan", 0.4)),
    dims=dict(screw_dia=photo(5.0, "DIALCU", "inner screw", 0.5), slot_w=photo(0.8, "DIALCU", "slot across ring and screw", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[2.6, 0], [4.0, 0], [4.0, 0.9], [3.6, 1.3], [2.6, 1.3], [2.6, 0]]),
            dict(cyl=[5.0, 1.9], bevel=0.7),
            dict(box=[9, 0.8, 1.2], at=[0, 0, 0.9], cut=True),
        ],
        c="photo",
        src="DIALCU",
        tol=0.5,
    ),
    look=dict(type="screw"),
    material="brass, nickel plated",
    colour="#cbbf9a",
    finish="bright",
    refs=[("DIALCU", "slotted lock ring and screw"), ("R8", "plan"), ("ANGLE", "front right boss")],
    build=["Slotted ring with a slotted screw in it."],
)

# ---- arm -----------------------------------------------------------------------------------------------------------------
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=r8(16.9), h=r8(48.0, "length along the arm")),
    dims=dict(front_dia=r8(12.0), rear_dia=r8(14.4)),
    profile=dict(
        kind="revolve",
        base="rear end, 18.0 behind the pivot; runs along the arm",
        rz=[
            [0, 0],
            [6.9, 0],
            [7.2, 0.3],
            [7.9, 7.0],
            [8.4, 14.6],
            [8.48, 23.5],
            [8.2, 30.0],
            [7.8, 34.0],
            [7.35, 38.8],
            [6.74, 43.3],
            [6.1, 47.6],
            [5.9, 48.0],
            [0, 48.0],
        ],
        c="drw",
        src="R8",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#8d8a84",
    finish="nickel, brushed round",
    refs=[("R8", "outline from above"), ("RESTCU", "brushed nickel, slender front end"), ("ANGLE", "belly round the pivot")],
    build=["Revolve the profile and lay it along the arm."],
)
TUBE = [
    (395.6, 118.0),
    (395.0, 123.0),
    (394.8, 128.2),
    (395.1, 134.0),
    (395.8, 139.8),
    (396.6, 145.0),
    (401.75, 175.0),
    (406.9, 205.0),
    (407.6, 210.2),
    (407.9, 215.4),
    (407.6, 221.0),
    (406.7, 226.7),
    (404.9, 233.0),
    (402.5, 238.8),
    (399.2, 244.9),
    (394.9, 251.5),
    (389.9, 259.7),
]
P.part(
    "arm_tube",
    "Arm tube",
    "other",
    dict(dia=r8(9.6), h=r8(145.0, "about, along its curve", 2)),
    profile=dict(
        kind="solids",
        solids=[dict(path=[[R3(x - 398.5), R3(y - 90.5), 0] for x, y in TUBE], dia=9.6)],
        c="drw",
        src="R8",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="aluminium",
    colour="#a9abae",
    finish="matt silver paint with fine sparkle",
    detail=["S-shaped in plan, level all along."],
    refs=[("R8", "both edges from above"), ("RESTCU", "paint close up"), ("AMARM", "whole tube")],
    build=["Pipe along the path."],
)
P.part(
    "arm_finger",
    "Lift finger of the arm body",
    "other",
    dict(w=r8(10.7, tol=0.4), d=r8(3.5), h=photo(9.0, "RESTCU", "bent down in a quarter circle", 1.5)),
    dims=dict(rod_dia=r8(3.5)),
    profile=dict(
        kind="solids",
        base="axis of the arm; the point is x 389.0, y 117.4",
        solids=[
            dict(
                path=[
                    [3.0, 0.3, -2.4],
                    [-3.5, -0.4, -2.4],
                    [-6.0, -0.65, -2.9],
                    [-7.8, -0.85, -4.3],
                    [-8.7, -0.95, -6.5],
                    [-8.9, -0.95, -9.6],
                ],
                dia=3.5,
            )
        ],
        c="photo",
        src="RESTCU+R8",
        tol=1,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#a39f95",
    finish="bright nickel",
    refs=[("RESTCU", "close up"), ("R8", "plan"), ("REAL1", "from the front")],
    build=["Bent round rod; its end rests on the lifter."],
)
P.part(
    "rear_shaft",
    "Rear shaft",
    "other",
    dict(dia=r8(13.88), h=r8(42.2, "from 18.0 to 60.2 behind the pivot")),
    dims=dict(step_dia=r8(12.62), stub_dia=r8(14.08), line_w=r8(0.6, tol=0.2)),
    profile=dict(
        kind="solids",
        base="18.0 behind the pivot; runs to the rear",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [6.31, 0],
                    [6.31, 0.9],
                    [6.94, 0.9],
                    [6.94, 10.0],
                    [5.0, 10.0],
                    [5.0, 38.6],
                    [7.04, 38.6],
                    [7.04, 41.9],
                    [6.7, 42.2],
                    [4.6, 42.2],
                    [4.6, 37.0],
                    [0, 37.0],
                ]
            ),
            dict(box=[0.6, 0.12, 7.6], at=[0, -6.94, 1.2], colour="#1a1a1a"),
        ],
        c="drw",
        src="R8+REAR",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#8d8a84",
    finish="nickel, brushed; one fine line along the top to read the weight scale",
    refs=[("R8", "outline and line"), ("ANGLE", "line on top"), ("REAR", "end with its hole")],
    build=["Revolve the profile."],
    unknown=["thread under the weight"],
)
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "other",
    dict(dia=r8(30.4), h=r8(8.2, "from 27.2 to 35.4 behind the pivot")),
    dims=dict(cone_front_dia=r8(15.8), cone_rear_dia=r8(29.3)),
    profile=dict(
        kind="solids",
        base="27.2 behind the pivot; runs to the rear",
        solids=[
            dict(rz=[[6.98, 0], [7.9, 0], [14.65, 4.1], [15.0, 4.2], [15.0, 8.2], [6.98, 8.2], [6.98, 0]]),
            dict(xy=KNURL(14.9, 15.2, 90), holes=[circ(7, 24)], h=3.6, at=[0, 0, 4.3]),
        ]
        + [
            dict(
                path=[
                    [
                        R3(q * math.sin(math.radians(9 * k))),
                        R3(-q * math.cos(math.radians(9 * k))),
                        R3((q - 7.9) / 6.75 * 4.1 + 0.02),
                    ]
                    for q in (8.4, 10.9 if k % 5 == 0 else 9.9)
                ],
                dia=0.3 if k % 5 == 0 else 0.22,
                colour="#c9cacb",
            )
            for k in range(40)
        ],
        c="drw",
        src="R8+AMARM",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#151516",
    finish="satin black, ribbed, light scale 0 to 3.5 on the cone",
    detail=[
        "The cone carries a scale from 0 to 3.5: a long mark with a figure at every half gram and shorter ones between, 40 marks round (four short ones between two figures in AMARM and ANGLE).",
        "The marks are built as fine raised lines; the eight figures (2.0 high, tops outward, on a circle of 24.5) are not built: put them at every fifth mark.",
    ],
    printed=["0 0.5 1 1.5 2 2.5 3 3.5"],
    motion=dict(kind="rotate", axis="along the arm", range_deg=360),
    refs=[("R8", "outline and figures"), ("ANGLE", "scale at an angle"), ("AMARM", "scale close up")],
    build=["Cone and ribbed ring.", "Print the scale on the cone: 0 stands on top at the line of the shaft."],
)
P.part(
    "counterweight",
    "Counterweight",
    "other",
    dict(dia=r8(29.76), h=r8(22.1, "from 35.4 to 57.5 behind the pivot")),
    dims=dict(knurl_dia=r8(30.5), hole_dia=photo(14.1, "REAR", "ring in its rear face", 0.5), knurl_len=r8(6.6)),
    profile=dict(
        kind="solids",
        base="35.4 behind the pivot; runs to the rear",
        solids=[
            dict(rz=[[7.1, 0], [14.6, 0], [14.88, 0.9], [14.88, 13.2], [7.1, 13.2], [7.1, 0]]),
            dict(xy=KNURL(14.7, 15.25, 60), holes=[circ(7.1, 24)], h=3.3, at=[0, 0, 13.25], colour="#161617"),
            dict(xy=KNURL(14.7, 15.25, 60), holes=[circ(7.1, 24)], h=3.3, at=[0, 0, 16.55], turn=3, colour="#161617"),
            dict(rz=[[7.1, 19.8], [14.8, 19.8], [14.7, 21.0], [13.8, 22.1], [7.1, 22.1], [7.1, 19.8]]),
        ],
        c="drw",
        src="R8+REAR",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="steel",
    colour="#a4a5a7",
    finish="turned satin silver in front, black knurled grip at the rear",
    motion=dict(kind="rotate", axis="along the arm", range_deg=None),
    refs=[("R8", "outline"), ("ANGLE", "silver body with a black knurl"), ("REAR", "rear face")],
    build=["Turned body, two offset rows of knurl, rear bevel."],
)
NUT0 = (389.9, 259.7)
P.part(
    "locking_nut",
    "Headshell lock nut",
    "other",
    dict(dia=r8(13.3, tol=0.4), h=r8(15.5, "from its collar to the open front end", 0.4)),
    dims=dict(knurl_len=r8(5.2, tol=0.4), front_len=r8(6.6), socket_dia=est(8.0, "standard four-pin plug", 0.4)),
    profile=dict(
        kind="solids",
        base="rear edge of the collar; runs toward the player along the shell axis",
        solids=[
            dict(rz=[[4.7, 0], [6.4, 0], [6.5, 0.3], [6.5, 2.5], [4.7, 2.5], [4.7, 0]]),
            dict(xy=KNURL(6.35, 6.75, 34), h=2.6, at=[0, 0, 2.6]),
            dict(xy=KNURL(6.35, 6.75, 34), h=2.6, at=[0, 0, 5.3], turn=5.3),
            dict(
                rz=[
                    [4.0, 2.4],
                    [6.4, 2.4],
                    [6.4, 8.8],
                    [6.57, 8.9],
                    [6.57, 15.1],
                    [6.2, 15.5],
                    [4.2, 15.5],
                    [4.0, 15.2],
                    [4.0, 9.0],
                    [0, 9.0],
                    [0, 2.4],
                ]
            ),
        ],
        c="drw",
        src="R8+PITCHCU",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#a9a9aa",
    finish="satin nickel, diamond knurl in the middle",
    motion=dict(kind="rotate", axis="along the shell", range_deg=est(60, "bayonet nut", 30)),
    refs=[("R8", "collar, knurl and front"), ("AMARM", "open front end, knurl"), ("PITCHCU", "with a cartridge in it")],
    build=["Collar, knurled band, smooth front with the socket for the shell."],
)
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(w=r8(16.9, tol=0.4), d=r8(9.2), h=two(31.1, "from the bush at 105.9 to the tip of the prong at 137.0", 1)),
    dims=dict(
        post_dia=photo(6.6, "RESTCU", "post against the tube", 0.7),
        prong_top_z=two(137.0, tol=1),
        turned_deg=r8(-11.1, "counterclockwise seen from above", 1),
        saddle_dia=r8(9.7),
    ),
    profile=dict(
        kind="solids",
        base="105.9 above the desk; the point is the middle of the bush",
        solids=[
            dict(cyl=[6.6, 9.0]),
            dict(
                pts=[
                    [-3.3, 6.5],
                    [3.3, 6.5],
                    [5.5, 9.0],
                    [8.1, 13.0],
                    [8.2, 30.6],
                    [7.6, 31.1],
                    [5.0, 31.1],
                    [4.2, 30.2],
                    [3.2, 18.5],
                    [2.2, 14.8],
                    [0.4, 13.1],
                    [-1.9, 12.8],
                    [-4.2, 13.1],
                    [-6.4, 14.8],
                    [-8.0, 15.6],
                    [-8.4, 14.2],
                    [-7.0, 11.0],
                ],
                d=9.2,
                at=[0, 0, 0],
                round=0.4,
            ),
            dict(box=[8.0, 2.4, 14.5], at=[7.8, -0.2, 14.5], cut=True),
        ],
        c="photo",
        src="RESTCU+R8",
        tol=1,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#0f0f10",
    finish="satin black",
    detail=["A round post in the bush, a flat saddle under the tube and one tall prong on the right with a slit for the clamp."],
    refs=[("RESTCU", "close up from the rear"), ("R8", "plan"), ("ANGLE", "height"), ("AMARM", "from the right")],
    build=["Outline of the profile 9.2 mm deep on a round post; slit 2.4 mm wide in the prong."],
)
CL = [
    [6.6, -5.0],
    [6.8, 3.5],
    [5.2, 6.6],
    [2.2, 8.6],
    [-1.6, 9.1],
    [-5.0, 8.0],
    [-7.8, 5.4],
    [-9.4, 2.0],
    [-10.6, 2.5],
    [-11.2, 1.3],
    [-9.6, -0.8],
    [-7.9, -0.9],
    [-6.8, 0],
    [-6.2, 2.6],
    [-4.4, 4.9],
    [-1.9, 5.7],
    [0.8, 5.1],
    [2.6, 3.2],
    [3.0, 0.5],
    [3.2, -5.0],
]
P.part(
    "arm_clamp",
    "Arm clamp",
    "other",
    dict(w=r8(18.2), d=r8(2.2), h=two(14.1, "from the slit up over the tube", 1.5)),
    dims=dict(over_tube=photo(3.2, "RESTCU", "thickness above the tube", 0.6)),
    profile=dict(
        kind="solids",
        base="middle of the tube; the point is the middle of the bush",
        solids=[dict(pts=CL, d=2.2, round=0.3)],
        c="photo",
        src="RESTCU+ANGLE",
        tol=1,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#0f0f10",
    finish="satin black",
    detail=["A thin hook that swings out of the slit of the prong over the tube; its free end carries a small tab."],
    motion=dict(kind="swing", axis="along the tube", range_deg=est(100, "opens to the right", 30), pivot="in the prong"),
    refs=[("RESTCU", "closed over the tube"), ("R8", "plan"), ("ANGLE", "from the right")],
    build=["Hook outline 2.2 mm thick."],
)
P.part(
    "arm_lifter",
    "Arm lifter",
    "other",
    dict(w=r8(22.8), d=r8(38.8), h=cut(5.8, "blade from 107.0 to 112.8; two pictures give its top at 111.5 to 113", 1)),
    dims=dict(band_w=r8(4.2), ridge_w=r8(2.6), screw_x=r8(381.88), screw_y=r8(111.78)),
    profile=dict(
        kind="solids",
        base="101.8 above the desk; the point is the pivot",
        solids=[
            dict(xy=outline("F2184", 398.5, 90.5), h=5.2, at=[0, 0, 5.2]),
            dict(xy=[[R3(a * 1.0), R3(b)] for a, b in outline("F2184", 398.5, 90.5)], h=0.6, at=[0.0, 0, 10.4], colour="#2a2a2c"),
            dict(cyl=[5.6, 7.0], at=[-26.6, 9.0, -1.2], bevel=0.3),
            dict(cyl=[7.9, 5.0], at=[-16.62, 21.28, -1.0], bevel=0.4),
        ],
        c="drw",
        src="R8+ANGLE",
        tol=1,
    ),
    look=dict(type="arm_lift"),
    material="plastic with a rubber top",
    colour="#0f0f10",
    finish="satin black",
    detail=[
        "A curved upright blade round the pivot; the finger of the arm body rests on it when it is up.",
        "It stands on a post and a screw boss.",
    ],
    motion=dict(kind="lift", axis="z", travel_mm=est(5, "usual lift; not measured", 3)),
    refs=[("R8", "plan of the curved blade"), ("ANGLE", "height and form at an angle"), ("RESTCU", "its end below the finger")],
    build=["Curved wall from the plan outline, post and boss below."],
    unknown=["height in the lowered and raised position"],
)
P.part(
    "lifter_screw",
    "Lifter height screw",
    "screw",
    dict(dia=r8(3.6), h=est(1.2, "usual pan head", 0.4)),
    dims=dict(hex_across=r8(4.5, tol=0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [R3(2.6 * math.cos(math.radians(60 * k + 5))), R3(2.6 * math.sin(math.radians(60 * k + 5)))] for k in range(6)
                ],
                h=1.0,
            ),
            dict(cyl=[3.6, 1.6], bevel=0.3),
            dict(box=[2.0, 0.5, 1], at=[0, 0, 1.0], cut=True),
            dict(box=[0.5, 2.0, 1], at=[0, 0, 1.0], cut=True),
        ],
        c="drw",
        src="R8",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#8d8d8f",
    finish="bright",
    refs=[("R8", "hexagon nut with a cross-head screw")],
    build=["Hexagon with a cross-head screw in it."],
)
P.part(
    "lifter_lever",
    "Arm lifter lever",
    "switch",
    dict(dia=r8(6.0), h=photo(26.5, "RESTCU+ANGLE", "lever up; its tip at about 124", 3)),
    dims=dict(
        knob_len=photo(12.5, "RESTCU", "against the rod", 1),
        knob_front_dia=r8(4.6),
        rod_dia=r8(2.6),
        rise_deg=photo(35, "RESTCU+ANGLE", "above the horizontal", 6),
    ),
    profile=dict(
        kind="solids",
        base="98.0 above the desk; the point is the middle of the slot",
        solids=[
            dict(path=[[0, 0, 1.5], [0.1, 26.5, 18.2]], dia=2.6),
            dict(
                rz=[[0, 0], [2.4, 0], [3.0, 0.8], [3.0, 4.2], [2.45, 11.8], [2.0, 12.5], [0, 12.5]],
                at=[0.1, 25.5, 17.6],
                axis=[0, 0.846, 0.533],
            ),
        ],
        c="photo",
        src="RESTCU+R8",
        tol=1.5,
    ),
    look=dict(type="cue_lever"),
    material="black plastic knob on a black rod",
    colour="#0d0d0e",
    finish="gloss black",
    motion=dict(kind="swing", axis="x", range_deg=est(70, "up toward the front, down over the base", 25)),
    refs=[("RESTCU", "knob and rod against white"), ("R8", "plan"), ("AMARM", "from the front")],
    build=["Rod with a conical knob."],
    unknown=["exact angle; it differs from picture to picture"],
)

# ---- loose pieces --------------------------------------------------------------------------------------------------------
P.part(
    "rca_cable",
    "Audio cable with ground wire (in the box)",
    "cable",
    dict(dia=photo(4.5, "CABLED", "one core against the plug", 0.8), length=est(1200, "coiled in the only photo", 400)),
    dims=dict(plug_len=photo(24, "CABLED", "angled plug", 4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(path=[[0, 0, 2.3], [0, 120, 2.3], [20, 180, 2.3]], dia=4.5),
            dict(path=[[8, 0, 2.3], [8, 120, 2.3], [28, 180, 2.3]], dia=4.5),
            dict(cyl=[10, 24], at=[0, 0, 5], axis=[0, -1, 0], colour="#b52328"),
            dict(cyl=[10, 24], at=[13, 0, 5], axis=[0, -1, 0], colour="#e6e2d6"),
        ],
        c="est",
        src="CABLED+BOX",
        tol=6,
    ),
    look=dict(type="cable"),
    material="black cable, red and white angled plugs, thin ground wire with a gilt fork",
    colour="#141415",
    finish="satin",
    refs=[("CABLED", "plugged in"), ("BOX", "in the box")],
    build=["Optional: lay it behind the unit."],
    unknown=["length", "shape was not measured"],
)
P.part(
    "mains_cable",
    "Mains cable (in the box)",
    "cable",
    dict(dia=est(6.0, "usual twin cable", 1), length=est(1500, "usual length", 500)),
    look=dict(type="cable"),
    profile=dict(
        kind="solids",
        solids=[dict(path=[[0, 0, 3], [0, 150, 3], [-30, 260, 3]], dia=6.0), dict(box=[15, 20, 8], r=3, at=[0, -8, 0])],
        c="est",
        src="CABLED",
        tol=6,
    ),
    material="black cable with a C7 plug",
    colour="#111112",
    finish="satin",
    refs=[("CABLED", "plugged in"), ("BOX", "in the box")],
    build=["Optional."],
    unknown=["length", "shape was not measured"],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
P.place("case", "body", MX, MY, 0)
P.place("top_cover", "cover", MX, MY, u3(80.95), parent="body")
P.place("belly_panel", "belly", MX, 202.55, u3(28.0), parent="body")
P.place("tray", "tray", low(245.6), low(176.45), u3(22.4), parent="body")
P.place("transformer_box", "transformer_box", low(103.6), low(147.5), u3(9.5), parent="body")
P.place("rating_label", "rating_label", low(294.4), low(99.7), u3(22.9), parent="tray")
for i, (a, b) in enumerate(WELL):
    P.place(
        "case_screw", f"case_screw_{i + 1}", low(a), low(b), est(30.4, "sunk in its well", 1.5), axis=(0, 0, -1), parent="belly"
    )
for i, (a, b) in enumerate(TWELL):
    P.place(
        "case_screw", f"case_screw_{i + 7}", low(a), low(b), est(26.3, "sunk in its well", 1.5), axis=(0, 0, -1), parent="tray"
    )
for i, (a, b) in enumerate(RWELL):
    P.place(
        "case_screw",
        f"case_screw_{i + 10}",
        low(a),
        low(b),
        est(29.0, "at the round edge beside the recess", 1.5),
        axis=(0, 0, -1),
        parent="body",
    )
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot_pad", f"foot_{n}.pad", a, b, 0, parent=f"foot_{n}")
    P.place(
        "foot",
        f"foot_{n}",
        u3(a),
        u3(b, tol=1.0) if b < 100 else two(b, "front feet in two pictures", 1.5),
        u3(1.5),
        parent="body",
    )
    P.place("foot_neck", f"foot_{n}.neck", a, b, u3(13.7), parent=f"foot_{n}")
for n, a in (("r", 369.0), ("l", 89.15)):
    P.place("hinge_mount", f"hinge_mount_{n}", u3(a), 3.0, u3(56.5), face="rear", parent="body")
RY = photo(37.0, "BELOW+REAR", "socket panel: underside photo 37.5, rear photo 34.2", 2.0)
P.place("rear_panel", "rear.panel", u3(229.0), RY + 1.6, u3(45.5), face="rear", parent="body")
ry = 37.0
P.put(
    "rca_red",
    "rear.out_r",
    (u3(308.97), u3(47.3)),
    "rear",
    "Phono/line output, right",
    face="rear",
    face_y=ry,
    label="R",
    manual_ref="phono/line output",
)
P.put(
    "rca_white",
    "rear.out_l",
    (u3(295.0), u3(47.3)),
    "rear",
    "Phono/line output, left",
    face="rear",
    face_y=ry,
    label="L",
    manual_ref="phono/line output",
)
P.put(
    "ground_post",
    "rear.ground",
    (u3(278.97), u3(47.3)),
    "rear",
    "Ground terminal",
    face="rear",
    face_y=ry,
    label="GND",
    manual_ref="ground",
)
P.put(
    "phono_switch",
    "rear.phono_line",
    (u3(265.0), u3(43.0)),
    "rear",
    "Phono/line switch",
    face="rear",
    face_y=ry + 1.2,
    label="PH/LN",
    manual_ref="phono/line switch",
)
P.put(
    "voltage_selector",
    "rear.voltage",
    (u3(193.0), u3(48.25)),
    "rear",
    "Voltage selector",
    face="rear",
    face_y=ry,
    legend="230 V, 115 V",
    manual_ref="voltage selector",
)
P.put(
    "ac_inlet",
    "rear.ac_in",
    (u3(154.0), u3(48.1)),
    "rear",
    "Power inlet",
    face="rear",
    face_y=ry + 6.0,
    label="AC IN~",
    manual_ref="mains",
)
for i, (a, b, dy) in enumerate(
    ((302.05, 54.36, 0), (225.0, 45.5, 0), (210.1, 48.3, -1.7), (175.9, 48.3, -1.7), (167.4, 48.1, 0), (140.5, 48.1, 0))
):
    P.place("panel_screw", f"rear.screw_{i + 1}", u3(a), RY + dy, u3(b), face="rear", parent="rear.panel")

# ---- placement: deck -----------------------------------------------------------------------------------------------------
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=Z0,
    rim=dict(
        bottom_r=166.0,
        bottom_h=2.15,
        lip_r=165.4,
        cone_bottom_h=5.6,
        cone_top_r=152.0,
        cone_top_h=15.8,
        chamfer_top_r=149.4,
        top_h=18.2,
    ),
    strobe=dict(
        rows=[
            dict(r_top_view=r, count=n, dot_mm=b, first_deg=ph, reads=t)
            for (r, n, ph, b, _), t in zip(ROWS, ("+7.2 %", "+3.3 %", "0 %", "-3.3 %"))
        ],
        rise_mm=0.5,
        lit="red beside the power knob",
    ),
    slipmat=dict(dia=295.0, top_h=20.3, thickness=2.1, ring_r=136.9, ring_w=2.2, color="#1b1b1c"),
    manual_ref="platter",
)
P.place("slip_mat", "deck.slip_mat", CX, CY, two(104.2, tol=0.8), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=106.3)
P.place("motor", "deck.motor", opn(201.0), opn(176.0), H, parent="cover")
for i, (a, b) in enumerate(
    (
        (100.8, 77.2),
        (201.2, 34.7),
        (201.0, 98.0),
        (301.8, 76.5),
        (343.4, 177.3),
        (301.6, 278.2),
        (201.0, 319.3),
        (100.7, 278.3),
        (59.2, 177.7),
    )
):
    P.place("plate_screw", f"deck.plate_screw_{i + 1}", opn(a), opn(b), H - 1.0, parent="cover", face="top")
for i, (a, b) in enumerate(((152.4, 128.7), (249.9, 128.7), (152.4, 226.3), (249.9, 226.3))):
    P.place("motor_screw", f"deck.motor_screw_{i + 1}", opn(a), opn(b), H, parent="cover", face="top")
PWX, PWY = u3(48.5), u3(280.0)
P.put(
    "power_sleeve",
    "deck.power",
    (PWX, PWY),
    "deck",
    "POWER knob",
    face_dia=23.4,
    cap_dia=24.8,
    legend="OFF to ON arc and POWER on the cap",
    manual_ref="power",
)
P.place("power_cap", "deck.power.cap", PWX, PWY, H, parent="deck.power")
P.put(
    "strobe_window",
    "deck.strobe_light",
    (PWX, PWY),
    "deck",
    "Strobe light",
    arc=dict(centre=[48.5, 280.0], r=14.45, from_deg=-51, to_deg=13),
    manual_ref="strobe",
)
for n, x, y in (("front", 33.5, 324.585), ("rear", 33.4, 28.405)):
    P.place("start_frame", f"deck.start_{n}.frame", u3(x), u3(y), H - 1.2, parent="cover")
    P.put(
        "start_key",
        f"deck.start_stop_{n}",
        (u3(x), u3(y)),
        "deck",
        f"START/STOP, {n}",
        cap_text="START/STOP",
        light_color="#ff2222",
        manual_ref="start/stop",
    )
P.place("reverse_frame", "deck.reverse.frame", u3(74.5), u3(312.48), H - 2.0, parent="cover")
P.place("speed_frame", "deck.speed.frame", u3(88.0), u3(336.69), H - 2.0, parent="cover")
P.place("reverse_frame", "pitch.reset.frame", u3(398.5), u3(270.57), H - 2.0, parent="cover")
P.place("range_frame", "pitch.range.frame", u3(423.75), u3(197.05), H - 2.0, parent="cover")
P.put(
    "small_key",
    "deck.reverse",
    (u3(74.5), u3(312.48)),
    "deck",
    "REVERSE",
    cap_text="REVERSE",
    light_color="#ff1f35",
    manual_ref="reverse",
)
for n, a in ((33, 74.5), (45, 101.5)):
    P.put(
        "small_key",
        f"deck.speed_{n}",
        (u3(a), u3(336.69)),
        "deck",
        f"Speed {n}",
        cap_text=str(n),
        light_color="#ff1f35",
        group_label="SPEED 78",
        manual_ref="speed",
    )
P.put(
    "small_key",
    "pitch.reset",
    (u3(398.5), u3(270.57)),
    "pitch",
    "RESET",
    cap_text="RESET",
    light_color="#ff1f35",
    manual_ref="reset",
)
for n, a in ((8, 412.0), (16, 435.5)):
    P.put(
        "range_key",
        f"pitch.range_{n}",
        (u3(a), u3(197.05)),
        "pitch",
        f"Pitch range +/-{n}",
        cap_text=f"+/-{n}",
        light_color="#ff1f35",
        group_label="ULTRA +/- 50",
        manual_ref="pitch range",
    )
P.place("pitch_panel", "pitch.panel", u3(430.575), u3(270.57), opn(82.0), parent="cover")
P.put(
    "pitch_cap",
    "pitch.fader",
    (u3(435.5), u3(270.57)),
    "pitch",
    "Pitch fader",
    z_base=83.5,
    slot=dict(x=435.5, y0=214.07, y1=327.07, w=2.7),
    travel_mm=100.0,
    range="+-8, +-16, +-50 %",
    orientation="vertical",
    manual_ref="pitch",
)
P.put("zero_light", "pitch.zero_light", (u3(421.5), u3(270.57)), "pitch", "Zero light", z_base=85.9, light_color="#38d23a")
for n, a, t in (("torque", 412.0, "TORQUE"), ("brake", 435.5, "BRAKE ADJUST")):
    P.place("knob_seat", f"pitch.{n}.seat", u3(a), u3(161.0), H - 3.9, parent="cover")
    P.put(
        "small_knob",
        f"pitch.{n}",
        (u3(a), u3(161.0)),
        "pitch",
        t,
        label=t,
        legend="CLASSIC to TURBO" if n == "torque" else "MIN to 6 SEC.",
        manual_ref=n,
    )
P.put(
    "light_socket", "deck.light_socket", (u3(280.5), u3(334.0)), "deck", "Socket of the stylus light", manual_ref="stylus light"
)
P.put(
    "stylus_light",
    "deck.stylus_light",
    (u3(280.5), u3(334.0)),
    "deck",
    "Stylus light",
    z_base=87.4,
    raised=True,
    h_up=37.5,
    manual_ref="stylus light",
)

# ---- placement: tonearm --------------------------------------------------------------------------------------------------
on = lambda q, i, x, y, zz, tol=0.6, **k: P.place(q, i, r8(R3(x)), r8(R3(y)), two(zz, tol=tol), **k)
PXf, PYf = 398.5, 90.5
RV = [-q for q in V]
on("height_ring", "tonearm.height_ring.ring", PXf, PYf, 85.5, parent="cover")
on("arm_base", "tonearm.base", PXf, PYf, BASE, parent="tonearm.height_ring.ring")
on("bearing_cup", "tonearm.bearing_cup", PXf, PYf, 97.1, parent="tonearm.base")
on("height_lock", "tonearm.height_lock.knob", 418.5, 79.0, 99.1, parent="tonearm.base")
on("antiskate_dial", "tonearm.anti_skating.dial", 438.3, 95.5, 104.3, parent="tonearm.base")
on("arm_bracket", "tonearm.bracket", PXf, PYf, 96.3, rot=R3(YAW), parent="tonearm.base")
on("gimbal", "tonearm.gimbal", PXf, PYf, 111.0, rot=R3(YAW), parent="tonearm.bracket")
on("pivot_nut", "tonearm.pivot_nut", PXf, PYf, 138.8, parent="tonearm.bracket", face="top")
for n, s in (("front", 1), ("rear", -1)):
    on(
        "side_screw",
        f"tonearm.side_screw_{n}",
        PXf + s * 21.3 * G2[0],
        PYf + s * 21.3 * G2[1],
        123.8,
        axis=[s * q for q in G2],
        parent="tonearm.gimbal",
    )
x, y = arm(-18.0)
on("arm_body", "tonearm.body", x, y, 123.8, axis=V, parent="tonearm.gimbal")
on("rear_shaft", "tonearm.rear_shaft", x, y, 123.8, axis=RV, parent="tonearm.body")
on("arm_tube", "tonearm.tube", PXf, PYf, 123.8, parent="tonearm.body")
on("arm_finger", "tonearm.finger", 389.0, 117.4, 123.8, parent="tonearm.body")
x, y = arm(-27.2)
on("pressure_ring", "tonearm.pressure_ring", x, y, 123.8, axis=RV, parent="tonearm.counterweight")
x, y = arm(-35.4)
on("counterweight", "tonearm.counterweight", x, y, 123.8, axis=RV, parent="tonearm.rear_shaft")
on("locking_nut", "tonearm.locking_nut.nut", *NUT0, 123.8, axis=HS, parent="tonearm.tube")
on("arm_rest", "tonearm.arm_rest.rest", 398.5, 144.8, 105.9, rot=-11.1, parent="tonearm.base")
on("arm_clamp", "tonearm.arm_clamp.strap", 398.5, 144.6, 123.8, rot=-11.1, parent="tonearm.arm_rest.rest")
on("arm_lifter", "tonearm.arm_lifter.bar", PXf, PYf, 101.8, tol=1.2, parent="tonearm.base")
on("lifter_screw", "tonearm.lifter_screw", 381.88, 111.78, 105.7, tol=1.0, parent="tonearm.arm_lifter.bar", face="top")
on("lifter_lever", "tonearm.lifter_lever.lever", 419.0, 111.55, 98.0, tol=1.5, parent="tonearm.base")
P.place("rca_cable", "box.audio_cable", 40, -120, 0, shown=False)
P.place("mains_cable", "box.mains_cable", 160, -120, 0, shown=False)

# ---- tonearm as the studio reads it --------------------------------------------------------------------------------------
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="R8", **k)
path = [[R3(a), R3(b)] for a, b in TUBE]
STY = (NUT0[0] + HS[0] * 62.3, NUT0[1] + HS[1] * 62.3)
G(
    "tonearm.arm",
    "Tone arm (S-shaped, static balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.base",
        "tonearm.bearing_cup",
        "tonearm.bracket",
        "tonearm.gimbal",
        "tonearm.pivot_nut",
        "tonearm.side_screw_front",
        "tonearm.side_screw_rear",
        "tonearm.body",
        "tonearm.finger",
        "tonearm.tube",
        "tonearm.rear_shaft",
    ],
    dia=97.8,
    h=58.6,
    tonearm=dict(
        kind="S-shaped, gimbal bearing, static balance, socket for a detachable headshell (none supplied)",
        pivot=dict(x=398.5, y=90.5),
        effective_length_mm=230,
        overhang_mm=15,
        pivot_to_spindle_mm=dict(measured=215.0, published_derived=215.0),
        headshell_axis_deg=R3(-math.degrees(math.atan2(-HS[0], HS[1]))),
        arm_axis_h_mm=37.8,
        top_h_mm=58.6,
        tube_dia_mm=9.6,
        tube_path_rest_xy=dict(points=[[398.5, 90.5]] + path),
        rear_stub=dict(dir_xy=[0.1042, -0.9946], length_mm=60.2, dia_mm=13.9),
        counterweight=dict(
            centre_behind_pivot_mm=46.4,
            dia_mm=30.5,
            length_mm=22.1,
            end_cap=dict(hole_dia=14.1),
            pressure_ring=dict(dia_mm=30.4, len_mm=8.2, scale="0 to 3.5 g"),
        ),
        gimbal_yoke=dict(len_mm=42.6, w_mm=8.0, bottom_h_mm=25.0, yaw_deg=R3(YAW), top_h_mm=50.3),
        turret=dict(dia_mm=31.7, h_mm=21.9),
        base_well=dict(dia_mm=98.6, depth_mm=0, rings_dia_mm=[98.6, 95.0, 72.6, 31.7, 25.4]),
        height_ring=dict(dia_mm=97.8, h_mm=11.6, scale="0 to 6 mm", range_mm=6),
        arm_rest=dict(x=398.5, y=145.0, top_h_mm=51.0),
        arm_lift=dict(x=367.5, y=101.0, top_h_mm=27.0),
    ),
)
wx, wy = arm(-46.4)
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    (r8(R3(wx)), r8(R3(wy))),
    ["tonearm.counterweight"],
    dia=30.5,
    h=53.1,
    part_of="tonearm.arm",
)
wx, wy = arm(-31.3)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    (r8(R3(wx)), r8(R3(wy))),
    ["tonearm.pressure_ring"],
    dia=30.4,
    h=53.0,
    part_of="tonearm.arm",
)
G(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    (r8(R3(NUT0[0] + HS[0] * 7.7)), r8(R3(NUT0[1] + HS[1] * 7.7))),
    ["tonearm.locking_nut.nut"],
    dia=13.5,
    h=44.6,
    part_of="tonearm.arm",
)
G(
    "tonearm.height_ring",
    "Arm height ring",
    "arm_height_ring",
    (PX, PY),
    ["tonearm.height_ring.ring"],
    dia=97.8,
    h=11.6,
    scale="0 to 6 mm",
)
G(
    "tonearm.height_lock",
    "Arm height lock",
    "tonearm_lock",
    (r8(418.5), r8(79.0)),
    ["tonearm.height_lock.knob"],
    dia=10.0,
    h=16.9,
    base_z=13.1,
    legend="LOCK",
)
G(
    "tonearm.anti_skating",
    "ANTI-SKATING dial",
    "tonearm_dial",
    (r8(438.3), r8(95.5)),
    ["tonearm.anti_skating.dial"],
    dia=23.0,
    h=24.0,
    base_z=18.3,
    legend="ANTI-SKATING, 0 to 3",
)
G(
    "tonearm.lifter_lever",
    "Lifter lever",
    "cue_lever",
    (r8(419.0), r8(111.55)),
    ["tonearm.lifter_lever.lever"],
    tip=dict(x=419.4, y=147.0),
    w=6.0,
    d=36.0,
    h=38.0,
)
G(
    "tonearm.arm_lifter",
    "Arm lifter",
    "arm_lift",
    (r8(367.5), r8(101.0)),
    ["tonearm.arm_lifter.bar", "tonearm.lifter_screw"],
    dia=5.6,
    h=27.0,
    curve_r_mm=31.5,
)
G("tonearm.arm_rest", "Arm rest", "arm_rest", (r8(398.5), r8(144.8)), ["tonearm.arm_rest.rest"], dia=10.0, h=51.0)
G(
    "tonearm.arm_clamper",
    "Arm clamp",
    "arm_clamp",
    (r8(398.6), r8(144.6)),
    ["tonearm.arm_clamp.strap"],
    w=18.2,
    d=2.2,
    h=46.9,
    part_of="tonearm.arm_rest",
)

# ---- printing (2017 edition, as on the real unit) ------------------------------------------------------------------------
GREY = "#b4b6b8"
INK = "#17171a"


def say(t, x0, y0, x1, y1, src="UK3", **k):
    P.print(
        "printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(k.pop("size", y1 - y0), 2), color=k.pop("color", GREY), **k
    )


def line(pts, w, src="UK3", **k):
    xs, ys = [a for a, _ in pts], [b for _, b in pts]
    P.print(
        "printed_line",
        [R3(min(xs) - w / 2), R3(min(ys) - w / 2), R3(max(xs) + w / 2), R3(max(ys) + w / 2)],
        src,
        points=[[R3(a), R3(b)] for a, b in pts],
        line_mm=w,
        color=k.pop("color", GREY),
        **k,
    )


def dot(x, y, d, src="UK3", **k):
    P.print(
        "printed_dots",
        [R3(x - d / 2), R3(y - d / 2), R3(x + d / 2), R3(y + d / 2)],
        src,
        points=[[R3(x), R3(y)]],
        dot_mm=d,
        color=k.pop("color", GREY),
        **k,
    )


for y, d, t, x0, x1 in (
    (290.85, 1.12, "+7.2", 65.29, 70.14),
    (294.32, 1.12, "+3.3", 65.29, 70.14),
    (297.78, 2.01, "0", 67.23, 68.33),
    (301.27, 1.12, "-3.3", 65.29, 70.14),
):
    dot(63.57, y, d)
    say(t, x0, y - 0.87, x1, y + 0.87)
line([[70.6, 290.9], [72.5, 290.9], [72.5, 294.3]], 0.28)
line([[70.6, 301.3], [72.5, 301.3], [72.5, 297.8]], 0.28)
say("%", 71.37, 295.09, 73.57, 297.09)
say("SPEED", 83.65, 324.38, 92.32, 326.58)
say("78", 86.95, 327.81, 90.2, 330.07, weight="bold")
line([[75.15, 330.59], [75.15, 328.95], [84.95, 328.95]], 0.35)
line([[91.0, 328.95], [100.8, 328.95], [100.8, 330.59]], 0.35)
for t, x0, x1 in (("TORQUE", 406.28, 417.79), ("BRAKE ADJUST", 425.29, 445.79)):
    say(t, x0, 150.04, x1, 152.2)
for t, x0, x1 in (("CLASSIC", 401.9, 410.68), ("TURBO", 415.07, 422.12), ("MIN", 427.75, 431.31), ("6 SEC.", 438.68, 444.89)):
    say(t, x0, 168.3, x1, 169.96)
for x in (412.0, 435.5):
    for k in range(-8, 9):
        a = math.radians(17.55 * k)
        dot(x + 7.26 * math.sin(a), 161.0 - 7.26 * math.cos(a), 0.84 if k in (-8, 0, 8) else 0.56)
say("ULTRA +/-", 415.14, 204.7, 427.75, 206.69)
say("50", 428.78, 204.75, 432.5, 206.69, weight="bold")
line([[411.8, 203.97], [411.8, 205.55], [414.69, 205.55]], 0.3)
line([[432.85, 205.55], [435.75, 205.55], [435.75, 203.97]], 0.3)
SL = 0.05
line([[424.4, 220.27], [424.4, 320.89]], 0.37, level=SL, note="scale line")
for k in range(9):
    y = round(220.57 + 12.5 * k, 2)
    if k != 4:
        line([[420.7, y], [424.4, y]], 0.6, level=SL)
        t = str(abs(8 - 2 * k))
        t = {0: "-8", 8: "+8"}.get(k, t)
        say(t, 416.0 if k in (0, 8) else 418.57, y - 1.04, 419.99, y + 1.04, level=SL)
    if k < 8:
        line([[422.0, y + 6.25], [424.4, y + 6.25]], 0.3, level=SL)
P.brand([315.81, 330.27, 351.77, 335.89], "UK3", "maker logo")
say("RP7000MK2", 353.77, 330.95, 387.9, 335.31, note="model name; RP bold")
say("Professional Upper Torque Turntable System", 316.52, 336.99, 388.5, 340.36, size=2.6, note="the line ends at x 388.5")
# on keys, knobs and mat: level = height above the top face
for y in (324.585, 28.405):
    say("START/STOP", 23.88, y - 1.17, 43.05, y + 1.17, level=3.63, color=INK)
say("REVERSE", 67.36, 311.3, 81.6, 313.63, level=1.63, color=INK)
say("33", 72.79, 335.5, 76.09, 337.75, level=1.63, color="#d3122c", glow=True, note="lit red: this speed is on")
say("45", 99.76, 335.5, 103.05, 337.75, level=1.63, color=INK)
say("RESET", 393.4, 269.45, 403.5, 271.7, level=1.63, color=INK)
say("+/-8", 409.0, 195.89, 414.95, 198.22, level=1.63, color="#d3122c", glow=True, note="lit red: this range is on")
say("+/-16", 431.63, 195.89, 439.32, 198.22, level=1.63, color=INK)
turned = lambda t, r, a0, a1, h, lv, c, src, **k: P.print(
    "printed_arc_text",
    [round(c[0] - r - h, 2), round(c[1] - r - h, 2), round(c[0] + r + h, 2), round(c[1] + r + h, 2)],
    src,
    text=t,
    centre=[float(c[0]), float(c[1])],
    r_mm=r,
    from_deg=a0,
    to_deg=a1,
    size_mm=h,
    level=lv,
    color=k.pop("color", GREY),
    note="letters stand on a circle; degrees from the rear edge, clockwise seen from above",
    **k,
)
polar = lambda c, r, a: [R3(c[0] + r * math.sin(math.radians(a))), R3(c[1] - r * math.cos(math.radians(a)))]
PW = (48.5, 280.0)
turned("OFF", 9.0, 269, 298, 2.0, 25.55, PW, "UK3")
turned("ON", 9.0, 67, 90, 2.0, 25.55, PW, "UK3")
turned("POWER", 10.6, 208, 154, 2.0, 25.55, PW, "UK3", reads="from outside")
line([polar(PW, 10.1, a) for a in range(-50, 51, 5)], 0.22, level=25.55, note="arc from OFF to ON")
line([polar(PW, 10.1, 0), polar(PW, 10.8, 0)], 0.22, level=25.55)
for s in (1, -1):
    P.print(
        "printed_icon",
        [48.5 + s * 7.9 - 0.9, 271.9, 48.5 + s * 7.9 + 0.9, 274.0],
        "UK3",
        icon="arrow head",
        outline=[polar(PW, 10.1, s * 52), polar(PW, 9.75, s * 41), polar(PW, 10.45, s * 41)],
        level=25.55,
        color=GREY,
    )
P.print(
    "printed_arc",
    [63.0, 37.5, 339.0, 313.5],
    "REAL1",
    centre=[201.0, 175.5],
    r_outer=138.0,
    arcs=[dict(a0=0, a1=360, w0=2.2, w1=2.2)],
    level=20.33,
    color="#9a9c9c",
    note="ring on the slip mat",
)
P.brand([222.0, 168.0, 327.0, 184.0], "WTOP", "maker logo on the slip mat; the mat lies loose, so its place is free", level=20.33)
# arm height scale on the ring: 0 at 200.0 degrees, 30 degrees for each millimetre against the clock
AC = (398.5, 90.5)
for k in range(7):
    a = 200.0 - 30 * k
    line([polar(AC, 36.5, a), polar(AC, 37.9, a)], 0.5, "R8", level=11.63)
    turned(
        str(k) if k < 6 else "6mm",
        40.45,
        round(a + (1.7 if k < 6 else 5), 1),
        round(a - (1.7 if k < 6 else 6), 1),
        2.1,
        11.63,
        AC,
        "R8",
        reads="from outside",
    )
    if k < 6:
        line([polar(AC, 36.5, a - 15), polar(AC, 37.5, a - 15)], 0.3, "R8", level=11.63)
turned("HEIGHT ADJ.", 39.0, 368, 331, 2.0, 11.63, AC, "R8+ANGLE", reads="from outside")
turned("LOCK", 2.8, 266, 371, 1.2, 16.93, (418.5, 79.0), "R8", color="#2f2f31")
AK = (438.3, 95.5)
turned("ANTI-SKATING", 6.9, -62, 62, 1.6, 24.03, AK, "R8")
dot(*polar(AK, 7.76, 284.2), 0.78, "R8", level=24.03)
for k in range(26):
    a = 234.2 - 6.34 * k
    big = k % 5 == 0
    line([polar(AK, 6.95 if big else 7.6, a), polar(AK, 8.8, a)], 0.42 if big else 0.22, "R8", level=24.03)
for t, a in (("0", 283.9), ("1", 202.9), ("2", 139.9), ("3", 75.5)):
    turned(t, 5.85, a + 7, a - 7, 1.55, 24.03, AK, "R8", reads="upright at 270")
# rear: x as on the top, z above the desk
rs = lambda t, x0, z0, x1, z1, src="UK3", **k: P.print(
    "printed_text", [x0, z0, x1, z1], src, face="rear", text=t, size_mm=round(z1 - z0, 2), color=GREY, **k
)
rs("PREMIERELINE", 419.5, 64.6, 450.8, 67.4, note="PREMIERE bold; a small mark ends the word at x 415")
P.brand([424.5, 58.6, 450.8, 62.7], "UK3", "maker logo", face="rear")
rs("RP7000MK2", 425.4, 54.2, 450.8, 57.7)
rs("Professional Upper Torque Turntable System", 406.6, 51.4, 450.7, 53.1)
rs("www.reloop.com", 427.7, 48.2, 450.7, 50.0)
rs("ASSEMBLED IN CHINA", 424.0, 45.6, 450.7, 47.0)
rs("DESIGNED BY RELOOP GERMANY", 410.8, 42.8, 450.7, 44.5)
P.print("printed_frame", [8.7, 49.5, 50.0, 69.8], "UK3", face="rear", line_mm=0.3, corner_r=2.5, color=GREY)
P.brand([10.5, 50.5, 48.5, 69.0], "UK3", "approval mark and its legal text: write your own or leave blank", face="rear")
P.brand([8.7, 40.5, 37.0, 48.0], "UK3", "three approval marks", face="rear")
INSIDE = [
    ("R", 308.2, 54.0, 309.8, 56.0),
    ("L", 294.3, 54.0, 295.7, 56.0),
    ("VINYL OUT", 274.2, 54.2, 290.4, 56.4),
    ("GND", 276.2, 40.0, 281.5, 41.7),
    ("PHONO / LINE", 292.7, 37.5, 311.3, 39.5),
    ("PH/LN", 261.4, 37.9, 268.5, 39.5),
    ("230 V", 194.2, 41.5, 201.3, 43.3),
    ("115 V", 183.5, 41.5, 190.4, 43.3),
    ("AC IN~", 147.1, 37.6, 157.4, 39.5),
]
for t, x0, z0, x1, z1 in INSIDE:
    rs(t, x0, z0, x1, z1, note="on the socket panel, 37.0 mm inside the rear outline")
P.print(
    "printed_frame",
    [272.05, 35.8, 317.05, 57.7],
    "UK3",
    face="rear",
    line_mm=0.35,
    corner_r=2.0,
    color=GREY,
    note="on the socket panel, 37.0 mm inside the rear outline",
)
P.brand([116.0, 49.5, 236.0, 67.0], "ANGLE", "raised maker emblem in the right wall", face="right")
P.brand(
    [116.0, 49.5, 236.0, 67.0],
    "KREAR",
    "raised maker emblem in the left wall (seen in the pictures of the left side; same size assumed)",
    face="left",
)

# ---- pictures, gaps, brief -----------------------------------------------------------------------------------------------
BEND = "this picture has a lens curve; the camera given here is the nearest one without curve and drifts at the picture edges; use it to look, not to measure"
for k, f, n in (
    ("FRONT", "cam-front.json", None),
    ("KFRONT", "cam-kfront.json", None),
    ("REAR", "cam-rear.json", None),
    ("KREAR", "cam-krear.json", None),
    ("ANGLE", "cam-angle.json", BEND),
    ("REAL1", "cam-real1.json", BEND),
):
    P.camera_file(k, "work/" + f, k, n)
P.camera_file(
    "BELOW",
    "work/cam-below.json",
    "BELOW",
    "solved on 18 marks of known pieces read by hand (hinge holes, corners, socket panel, feet), each one left out once: 7.8 px = 1.6 mm root mean square, .6 mm median; the form without lens term adds 2 px, 6 at the edges. The front edge of the case, not used in the solve, is met within 2 px",
)
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("WTOP", "work/flat.json", "straight-on maker picture")
P.gaps = [
    "Front view straight on: no picture; the front wall comes from the high front views (FRONT, KFRONT) and from the outline of the rear drawing, which fits there too.",
    "Printing: the packet follows the 2017 unit (user guide and all real photos). Units sold today carry a newer logo and other words: RP-7000 MK2, PROFESSIONAL UPPER TORQUE TURNTABLE SYSTEM, a new block of text and nine approval marks at the rear (maker manual of 2026, p.3).",
    "Pictures straight from the left and right: none found. The side walls come from the rear drawing (outline) and from the three-quarter pictures; the raised emblem on them is left blank.",
    "Inside of the case: one section drawing of the maker (2.1 px per mm) gives walls, floor, deck and the height of two boards; ribs, wiring and the size of the boards are open. Motor, screws and spindle were seen in one photo without the platter, good to about 1 mm.",
    "Underside of the platter: one real photo, not solved; the hollow comes from the section, ribs and magnet ring are not measured.",
    "Depths that no picture shows: key frames, wells of the two small knobs, screw wells, hollow of the arm height ring. All are tagged est.",
    "Dust cover: the two mounts at the rear are there, but no cover is supplied and none was measured. Headshell and cartridge: not supplied (specification), so not built.",
    "The mounts at the rear sit about 1.1 mm lower in every photo than in the drawing. The drawing is used.",
    "Arm height: the maker pictures show the arm raised by about 3.3 mm. Everything is built at setting 0, where the pivot nut reaches the published 144.6 mm.",
    "Lifter: the height of the blade was read with the lever up in one picture and is good to about 1.2 mm; its travel is an estimate.",
    "Bot check, login or refusal, so their pictures were not seen: Thomann, Audiofanzine, Resident Advisor, Scan, Guitar Center, Full Compass, zZounds, Music Store, Juno, HHV, Media Expert (user guide), one picture of bonedo; used units: eBay item 156895682722, Reverb items 93622703, 99676971, 99676970, 73163147, 40581438.",
]
P.brief = dict(
    summary="A heavy direct drive turntable for DJs: thick metal plate with round edges on a black plastic case, S-shaped tone arm on a round base with a knurled height ring, two big metal START/STOP keys (front left and rear left), a pitch fader with a silver cap at the right.",
    start_from="The RP-8000 MK2 shares case, platter and tone arm (proved on the drawings); it has pads and a screen that this one lacks.",
    new_shapes=["arm base with everything cast on it", "power knob with low left rim and strobe window", "sunk key frames"],
)
P.play = [
    "POWER: turn the cap on the knob; the strobe window lights red.",
    "START/STOP front or rear; REVERSE; 33, 45, both together for 78.",
    "Pitch range: +/-8, +/-16, both together for +/-50; RESET holds 0 and lights the green window.",
    "TORQUE and BRAKE ADJUST: turn the small knobs.",
    "Lever up lifts the arm; swing the arm round the pivot; turn weight, pressure ring, anti-skating dial, height ring (release LOCK first).",
    "The stylus light is pulled out of or pushed into its socket and turns by 360 degrees.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
