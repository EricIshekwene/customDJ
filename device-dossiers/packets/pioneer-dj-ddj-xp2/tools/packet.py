"""Pioneer DJ DDJ-XP2 (2019) packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-ddj-xp2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/DDJ-XP2_DRI1634A_manual.pdf"
P.source(
    "M14",
    MAN,
    page=14,
    title="Operating instructions DRI1634A p.14: the whole top from above (vector drawing)",
    tag="drw",
    tol=0.15,
)
P.source("M15", MAN, page=15, title="Operating instructions p.15: browser section, the same drawing larger", tag="drw", tol=0.15)
P.source("M17", MAN, page=17, title="Operating instructions p.17: deck section", tag="drw", tol=0.15)
P.source("M20", MAN, page=20, title="Operating instructions p.20: pads and pad mode keys", tag="drw", tol=0.15)
P.source("M22", MAN, page=22, title="Operating instructions p.22: SLIDE FX keys, touch strip, HOLD", tag="drw", tol=0.15)
P.source("M24", MAN, page=24, title="Operating instructions p.24: right half of the rear wall", tag="drw", tol=0.4)
P.source("M86", MAN, page=86, title="Operating instructions p.86: specifications")
for k, f, t in (
    ("TOP", "photo/pioneerdj_ddj-xp2_1.png", "Maker picture from straight above, 10.808 px per mm"),
    ("ANG2", "photo/pioneerdj_ddj-xp2_2.png", "Maker picture, high front view, 3776 px"),
    ("ANG", "photo/pioneerdj_ddj-xp2_3.png", "Maker picture, three-quarter view with the right end, 3776 px"),
    ("REAR", "photo/pioneerdj_ddj-xp2_4.png", "Maker picture, rear wall straight on, 10.80 px per mm"),
    ("STAND", "photo/pioneerdj_ddj-xp2_5.png", "Maker picture: unit on its stand (sold separately)"),
    ("SHERO", "photo/sera_pioneer-ddj-xp2-hero-shot-xl.jpg", "Serato hardware page: high front view"),
    ("SREAR", "photo/sera_pioneer-ddj-xp2-reverse-xl.jpg", "Serato hardware page: rear wall"),
    ("SANGLE", "photo/sera_pioneer-ddj-xp2-top-down-angle-xl.jpg", "Serato hardware page: three-quarter view"),
    ("STOP", "photo/sera_pioneer-ddj-xp2-top-down-flat-xl.jpg", "Serato hardware page: from above"),
    ("CKEYS", "photo/microcms-assets_C4018A1C-E65D-49E5-8E36-C21EC67447AD.jpg", "Maker close-up: deck keys and pad mode keys"),
    (
        "RHAND",
        "photo/microcms-assets_B40F5EE1-3F13-46FB-956A-7D345C6C518B.jpg",
        "Real unit from the left front with a hand: left end, lit strip",
    ),
    ("RSTAND", "photo/microcms-assets_32871ADA-2230-4C1C-814F-87CC87B1CB54.jpg", "Real unit on its stand, lit"),
    ("UTOP", "photo/marktplaats_671e4b9e-7bc2-4c25-8f5b-84f83b2ad41c.jpg", "Used unit from above, lights off"),
    (
        "UCLOSE",
        "photo/marktplaats_bcc1da9d-ffe9-471f-b293-adc9b22e05e8.jpg",
        "Used unit, off: browse knob in its dish, deck keys, first pads",
    ),
    ("UANG", "photo/marktplaats_55c9d79c-f848-4cc3-8971-b8b3ec540006.jpg", "Used unit from the left front, off"),
    ("UFRONT", "photo/marktplaats_f7c6663c-c276-49bd-8aea-059322784eba.jpg", "Used unit, high front view, off"),
    (
        "UU",
        "photo/marktplaats_b9a382be-a727-42cc-9586-b4f126796522.jpg",
        "Used unit: middle of the underside with notch, screws, foot, print and label",
    ),
):
    P.source(k, f, title=t, **(dict(tag="photo", tol=0.2) if k in ("TOP", "REAR") else {}))
P.source(
    "X1",
    url="https://store-pdowf1mync.mybigcommerce.com/content/pdf/DDJ-XP1.pdf",
    title="Sister unit DDJ-XP1: service manual pages 31 to 37, exploded view and parts list",
)
T = P.drawing("work/p14.json", "M14")

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(333, "M86"), pub(235, "M86")
R = lambda v, how, tol=0.1: photo(v, "REAR", how, tol)  # heights above the desk and places on the rear wall
H, FOOT = R(28.9, "top face of the acrylic panels; the rim of the case beside them ends at 28.75"), R(
    1.9, "lower edge of the case"
)
RIM = 0.15  # the acrylic stands this much above the moulded top face
BLACK, WHITE, TAG, INK = "#242425", "#e6e6e4", "#a5a19f", "#1c1c1d"
SILVER = "#b9b9b6"
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-XP2",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="pad controller",
    decks=4,
    mixer_channels=0,
    year_released=pub(2019, "M86", "(c) 2019 on the last page of the manual"),
    status="discontinued",
    naming='Show as "in the style of a 32-pad DJ sub controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(3.02, "M14", "F1.r", 0.2),
    published=dict(
        width_mm=W, depth_mm=D, height_mm=pub(42, "M86", "desk to the top of the browse knob"), weight_kg=pub(1.5, "M86")
    ),
    measured=dict(
        overall_height_mm=R(41.78, "top of the browse knob"),
        case_rim_height_mm=R(28.75, "dark line under the acrylic edge"),
        end_shape=dict(
            lean_mm=R(0.56, "both ends lean in from z 5 to z 28"),
            chamfer_run_mm=R(5.0, "cut corner at both lower ends"),
            chamfer_rise_mm=R(2.9, "from z 1.9 to 4.8"),
        ),
    ),
    feet=dict(
        count=5,
        shape="flat rubber blocks 40.0 x 14.5 mm with a screw hole in the middle, each let into a shallow recess",
        centres_mm=[[29.8, 15.0], [303.2, 15.0], [29.8, 214.5], [303.2, 214.5], [166.5, 114.7]],
        note="x of the outer and the middle foot from the straight rear picture; y from the exploded view of the DDJ-XP1, whose bottom plate has the same foot and screw places as the used DDJ-XP2 seen from below",
    ),
    underside=dict(
        shape="black plastic plate 326.6 x 231.8 mm let into the walls",
        screws=13,
        printed="maker words, approval marks and a serial label in the rear half: see bottom_panel",
        src="UU",
    ),
    engine=dict(
        body_color="#2b2b2c",
        face_color="#2b2b2c",
        top_color=BLACK,
        legend_color=WHITE,
        legend_dim_color=TAG,
        top_roughness=0.45,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(part="control panel (walls and top)", material="ABS (est)", finish="fine grain, matt black", color="#2b2b2c", src="TOP"),
    dict(
        part="three panels at the rear",
        material='acrylic (service manual of the DDJ-XP1: "Acrylic Panels")',
        finish="smooth, gloss, black",
        color="#161617",
        src="TOP",
    ),
    dict(part="pads", material="silicone rubber (est)", finish="milky, satin", color="#d8d8d2", src="UTOP"),
]
P.specs = dict(
    power="USB bus, DC 5 V 500 mA",
    weight_kg=1.5,
    pads="32, lit in every colour",
    strips=2,
    software="rekordbox dj, Serato DJ Pro",
)
P.io = [dict(panel="rear", what="USB type B", count=1), dict(panel="rear", what="security slot", count=1)]
P.check("overall height on the straight rear picture", 41.78, 42, "M86", 1.0)
P.check("depth of the drawing at the published width (outline 306.1 x 215.9 pt)", 234.87, 235, "M86", 0.5)
P.check("depth of the straight-on picture at the published width (3599 x 2540 px)", 235.0, 235, "TOP", 0.5)
P.check("three feet of 40 mm on the rear picture: middle foot width against the outer ones", 40.0, 40.0, "REAR", 0.5)

# ---- outlines ------------------------------------------------------------------------------------------------------------
HW = 166.5
END = [
    [5.0, 0],
    [4.44, 0.2],
    [3.89, 0.5],
    [3.06, 0.9],
    [2.45, 1.3],
    [1.85, 1.7],
    [1.06, 2.1],
    [0.46, 2.5],
    [0, 2.9],
    [0, 4.1],
    [0.09, 8.1],
    [0.19, 12.1],
    [0.32, 16.1],
    [0.42, 20.1],
    [0.5, 23.1],
    [0.56, 26.1],
    [0.62, 26.5],
    [0.78, 26.75],
    [1.05, 26.85],
]
CASE = [[-HW + x, z] for x, z in END] + [[HW - x, z] for x, z in END[::-1]]
LEAN = [[0, 0], [0, 4.1], [0.32, 16.1], [0.56, 26.1], [0.62, 26.5], [0.78, 26.75], [1.05, 26.85]]
CH = float(H) - RIM - float(FOOT)  # 26.85: height of the moulded case


def rr(w, d, r, x=0, y=0, k=5):
    r = min(r, w / 2 - 1e-3, d / 2 - 1e-3)
    return [
        [
            round(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / k)), 3),
            round(y + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / k)), 3),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(k + 1)
    ]


cx, cy = lambda x: round(float(x) - HW, 2), lambda y: round(float(y) - 117.5, 2)
AY0, AY1 = 2.45, 77.63  # acrylic panels, rear and front edge (F170, F273)
XL0, XL1, XM0, XM1 = 2.46, 30.07, 31.63, 301.39
WELLS = [(95.7, 46.9), (236.9, 46.9), (29.8, 115.0), (303.2, 115.0), (98.6, 157.8), (234.6, 157.8)]
FEET = [(29.8, 15.0), (303.2, 15.0), (29.8, 214.5), (303.2, 214.5), (166.5, 114.7)]
USB, LOCK = (187.5, 18.35), (145.45, 18.35)
und = lambda v, how, tol=1.0: drw(v, "X1", how, tol)

# ---- case pieces ---------------------------------------------------------------------------------------------------------
P.part(
    "control_panel",
    "Control panel: four walls and the moulded top face in one piece",
    "chassis",
    dict(w=W, d=D, h=CH),
    dims=dict(
        edge_r=photo(0.45, "REAR", "round edge between wall and top", 0.15),
        corner_r=drw(3.02, "M14", "F1.r", 0.2),
        groove_w=photo(1.05, "TOP", "dark groove at x 30.15 to 31.2, from the acrylic panels to y 233", 0.15),
        groove_deep=est(1.0, "dark line with a bright far edge on the angled pictures", 0.5),
        usb_well_w=R(18.0, "x 178.5 to 196.5", 0.2),
        usb_well_h=R(17.1, "z 9.8 to 26.9", 0.2),
        usb_well_floor_w=R(15.8, "x 179.6 to 195.4", 0.2),
        usb_well_floor_h=R(14.8, "z 10.9 to 25.7", 0.2),
        usb_well_deep=est(2.5, "the bevel round the floor is 1.1 wide", 1.2),
        room_under_top=est(8, "enough to make the openings look deep", 4),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+M14",
        tol=0.15,
        base="lower edge of the case, 1.9 above the desk",
        solids=[
            dict(pts=CASE, d=235.0, within=dict(inset=LEAN, w=333.0, d=235.0, r=3.4)),
            dict(cut=True, box=[326.6, 231.8, 2.2], at=[0, 0, -0.2]),
            dict(cut=True, box=[27.2, 74.8, 9], at=[cx(16.27), cy(40.04), CH - 8]),
            dict(cut=True, box=[269.3, 71.4, 9], at=[0, cy(41.74), CH - 8]),
            dict(cut=True, box=[27.2, 74.8, 9], at=[cx(316.73), cy(40.04), CH - 8]),
            dict(cut=True, box=[27.6, 154.6, 9], at=[cx(16.3), cy(155.35), CH - 8]),
            dict(cut=True, box=[270.2, 154.6, 9], at=[0, cy(155.35), CH - 8]),
            dict(cut=True, box=[27.6, 154.6, 9], at=[cx(316.7), cy(155.35), CH - 8]),
            dict(cut=True, box=[1.05, 230.6, 3], at=[cx(30.68), cy(117.6), CH - 1.0]),
            dict(cut=True, box=[1.05, 230.6, 3], at=[cx(302.32), cy(117.6), CH - 1.0]),
            dict(
                cut=True,
                inset=[[1.1, 0], [0, 2.5], [0, 6]],
                w=18.0,
                d=17.1,
                r=1.5,
                at=[cx(USB[0]), -115.0 + 0.25, USB[1] - 1.9],
                axis=[0, -1, 0],
            ),
            dict(cut=True, box=[10.4, 10.6, 14], at=[cx(USB[0]), -104.0, USB[1] - 1.9], axis=[0, -1, 0]),
            dict(cut=True, box=[3.1, 7.1, 8], r=0.4, at=[cx(LOCK[0]), -110.3, LOCK[1] - 1.9], axis=[0, -1, 0]),
        ]
        + [dict(cut=True, cyl=[9.2, 6.5], at=[cx(x), cy(y), -0.5]) for x, y in WELLS + FEET + [(166.5, 219.3), (166.5, 7.2)]],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#2b2b2c",
    finish="fine grain, matt",
    detail=[
        "The four walls lean in by about 0.6 mm to the top; the edge to the top is only 0.45 mm round.",
        "Both lower ends are cut off in a flat slope, 5.0 mm wide and 2.9 mm high; the outer half of the slope is the wall, the inner half the bottom plate.",
        "A groove 1.05 mm wide runs from the acrylic panels to the front beside each touch strip.",
        "The moulded top face in front of the acrylic panels is given as three plates (top_cover_side, top_cover_mid) only so that its openings can be cut; there is no seam in the real unit apart from the grooves.",
        "USB socket in a bevelled well; security slot beside it.",
        "Large white logos on the front wall, the rear wall and both ends: places kept as blank zones.",
    ],
    refs=[
        ("REAR", "rear wall, both ends of the outline, every height"),
        ("M14", "outline from above"),
        ("ANG", "front and right end"),
        ("RHAND", "left end of a real unit"),
        ("UTOP", "real unit from above"),
        ("X1", "sister unit DDJ-XP1: the same piece from inside, number 33"),
    ],
    build=[
        "Pull the front outline along the depth, cut it with the leaning rounded box.",
        "Cut the rooms under the panels, the grooves, the USB well, the slot and the screw wells.",
        "Fine grain on all outer faces.",
    ],
    unknown=["wall thickness", "ribs inside"],
)
for pid, name, w, d, h, r, col, fin, note in (
    (
        "top_cover_mid",
        "Top face, middle: pads and pad mode keys",
        XM1 - XM0 + 0.6,
        154.9,
        2.0,
        0.3,
        "#2e2e2f",
        "fine grain, matt",
        "part of the control panel moulding",
    ),
    (
        "top_cover_side",
        "Top face, side: touch strip and HOLD key",
        XL1 - XL0 + 0.3,
        154.9,
        2.0,
        0.3,
        "#2e2e2f",
        "fine grain, matt",
        "part of the control panel moulding",
    ),
    (
        "acrylic_cover_mid",
        "Acrylic panel, middle: browser and deck keys",
        T["F170"].w,
        T["F170"].h,
        2.0,
        0.54,
        "#161617",
        "gloss, smooth",
        "stuck on with double-sided tape over its whole face (service manual of the DDJ-XP1)",
    ),
    (
        "acrylic_cover_side",
        "Acrylic panel, side: SLIDE FX keys",
        T["F273"].w,
        T["F273"].h,
        2.0,
        0.73,
        "#161617",
        "gloss, smooth",
        "stuck on with double-sided tape over its whole face (service manual of the DDJ-XP1)",
    ),
):
    P.part(
        pid,
        name,
        "plate",
        dict(w=w, d=d, h=est(h, "usual thickness of such a panel", 1), corner_r=r),
        dims=dict(stands_above_case=R(RIM, "thin dark line between z 28.75 and 28.9", 0.07)) if "acrylic" in pid else {},
        look=dict(type="plate"),
        material="acrylic" if "acrylic" in pid else "ABS (est)",
        colour=col,
        finish=fin,
        detail=[note + ".", "White print; second functions dark on light grey fields."],
        refs=[
            ("M14", "outline and openings"),
            ("TOP", "finish and print"),
            ("UTOP", "real unit"),
            ("X1", "the panels of the DDJ-XP1, numbers 24 to 26 and 33"),
        ],
        build=["Flat plate, cut the openings from assembly.json.", "Print."],
        unknown=["thickness"],
    )
P.part(
    "bottom_plate",
    "Bottom plate",
    "panel",
    dict(
        w=und(326.6, "plate in the exploded view, scaled by the feet of the rear picture"),
        d=und(231.8, "the same scale"),
        h=est(2.0, "usual wall", 0.7),
    ),
    dims=dict(
        well_dia=photo(9.2, "UU", "six round screw holes", 0.4),
        foot_recess_w=photo(40.9, "UU", "edge round the middle foot", 0.5),
        foot_recess_d=photo(15.4, "UU", "edge round the middle foot", 0.5),
        notch_w=photo(9.3, "UU", "round-ended notch in the middle of the rear edge, with a screw", 0.5),
        notch_len=photo(10.3, "UU", "from the rear edge", 1.0),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="X1+UU",
        tol=1.0,
        base="underside of the plate, 1.9 above the desk",
        solids=[
            dict(pts=[[-158.5, 0], [158.5, 0], [163.3, 2.0], [-163.3, 2.0]], d=231.8),
            dict(cut=True, xy=rr(9.3, 14.0, 4.6, 0, -112.9), h=4, at=[0, 0, -1]),
        ]
        + [dict(cut=True, cyl=[9.2, 4], at=[cx(x), cy(y), -1]) for x, y in WELLS + [(166.5, 219.3)]]
        + [dict(cut=True, box=[40.9, 15.4, 2.1], r=1.2, at=[cx(x), cy(y), -1]) for x, y in FEET]
        + [dict(cut=True, cyl=[9.2, 4], at=[cx(x), cy(y), -1]) for x, y in FEET]
        + [dict(cut=True, xy=rr(9.4, 14.5, 4.6, 0, cy(216.0)), h=1.5, at=[0, 0, -1])],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#1d1d1e",
    finish="coarse grain; a smooth field with print in the rear half",
    detail=[
        "Its short edges are sloped and carry on the slope of the walls.",
        "Five foot recesses, six free screw holes, one screw in the rear notch, one screw at the front under a small cushion: 13 screws.",
        "Print and label: bottom_panel in dossier.json.",
    ],
    refs=[
        ("X1", "the same plate of the DDJ-XP1, number 34"),
        ("UU", "middle of the plate on a used DDJ-XP2"),
        ("REAR", "slope at both ends, feet"),
    ],
    build=["Plate with sloped short edges.", "Cut recesses, holes, notch.", "Print seen from below."],
    unknown=["front half of the underside: only seen on the drawing of the DDJ-XP1"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        w=R(40.0, "x 9.78 to 49.78 and 146.48 to 186.48"),
        d=photo(14.5, "UU", "inside its recess", 0.5),
        h=und(2.9, "thickness of the loose foot in the exploded view", 0.5),
        corner_r=1.0,
    ),
    dims=dict(hole_dia=photo(9.6, "UU", "round hole for the screw", 0.5)),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+UU",
        tol=0.3,
        base="desk",
        solids=[dict(xy=rr(40.0, 14.5, 1.0), holes=[rr(9.6, 9.6, 4.8, k=8)], h=2.9)],
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#19191a",
    finish="matt",
    maker_part="DEC3759 (DDJ-XP1)",
    refs=[("UU", "middle foot"), ("REAR", "three feet from behind"), ("X1", "number 5")],
    build=["Block with a round hole."],
)
P.part(
    "cushion",
    "Small cushion over the front screw",
    "foot",
    dict(
        w=und(9.0, "in the exploded view", 1), d=und(8.5, "in the exploded view", 1.5), h=est(1.2, "thin pad", 0.6), corner_r=1.0
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#19191a",
    finish="matt",
    maker_part="DEC3778 (DDJ-XP1)",
    refs=[("X1", "number 6 and its recess"), ("UU", "the same plate on this unit, front half not in the picture")],
    build=["Thin pad with a round cut at one end."],
    unknown=["not seen on a photo of this unit"],
)
P.part(
    "screw_bottom",
    "Screw of the bottom plate, 3 x 12 mm, cross head",
    "screw",
    dict(dia=photo(5.4, "UU", "head", 0.5), h=est(2.0, "pan head M3", 0.4)),
    dims=dict(cross_w=est(0.8, "PH1", 0.3), cross_len=photo(2.8, "UU", "cross", 0.5)),
    profile=dict(
        kind="solids",
        c="photo",
        src="UU",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [2.7, 0], [2.7, 0.8], [2.2, 1.6], [1.2, 2.0], [0, 2.0]]),
            dict(cut=True, box=[2.8, 0.8, 1.2], at=[0, 0, 1.2]),
            dict(cut=True, box=[0.8, 2.8, 1.2], at=[0, 0, 1.2]),
        ],
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#1a1a1b",
    finish="black, satin",
    maker_part="BPZ30P120FTB (DDJ-XP1)",
    refs=[("UU", "four of them"), ("X1", "number 36, thirteen of them")],
    build=["Pan head with a cross."],
)
P.part(
    "rating_label",
    "Serial number label",
    "label",
    dict(w=photo(50.5, "UU", "white foil", 1), d=photo(20.0, "UU", "white foil", 0.6), h=est(0.1, "foil", 0.05), corner_r=1.0),
    look=dict(type="label"),
    material="white foil",
    colour="#e8e6e0",
    finish="satin",
    refs=[("UU", "in the rear half of the underside"), ("X1", "the plate it sits on")],
    build=["White label with a bar code: write neutral text."],
)
P.part(
    "importer_label",
    "Importer label",
    "label",
    dict(w=photo(30.0, "UU", "dark foil", 1), d=photo(13.0, "UU", "dark foil", 0.6), h=est(0.1, "foil", 0.05), corner_r=0.6),
    look=dict(type="label"),
    material="black foil",
    colour="#121213",
    finish="satin, white words",
    refs=[("UU", "beside the middle foot"), ("X1", "the plate it sits on")],
    build=["Black label, four lines of white words."],
    unknown=["only on units sold in Europe"],
)


# ---- keys ----------------------------------------------------------------------------------------------------------------
def key(pid, name, op, w, d, colour, fin, light=None, off=None, mark=None, refs=(), h=1.4, part=None, detail=()):
    o = T[op]
    hh = R(h, "keys end at z 30.2 to 30.3", 0.1)
    P.part(
        pid,
        name,
        "button",
        dict(
            w=(
                R(w, "side of the keys at z 29.2", 0.3)
                if w > 20 or w == 14.1
                else photo(w, "TOP", "opening less 0.7 at each side", 0.4)
            ),
            d=photo(d, "TOP", "opening less 0.65 at each side", 0.4),
            h=hh,
            corner_r=0.6,
        ),
        dims=dict(
            opening_w=o.w,
            opening_d=o.h,
            opening_corner_r=o.r,
            bevel_w=drw(0.6, "M14", "inner outline of the key", 0.15),
            bevel_h=R(0.5, "slope at the key edge", 0.1),
        ),
        look=dict(type="button", style="plain", **({"light": light} if light else {})),
        profile=(
            dict(
                kind="solids",
                solids=[dict(inset=[[0, 0], [0, h - 0.5], [0.12, h - 0.35], [0.55, h]], w=w, d=d, r=0.6)],
                c="photo",
                src="REAR",
                tol=0.15,
                base="top face",
            )
            if colour == KB
            else dict(
                kind="inset",
                inset=[[0, 0], [0, h - 0.5], [0.12, h - 0.35], [0.55, h]],
                c="photo",
                src="REAR",
                tol=0.15,
                base="top face",
            )
        ),
        material="plastic, clear or milky (est)" if light else "plastic",
        colour=colour,
        finish=fin,
        light=dict(colour=light, where=mark or "whole key", off=off) if light else None,
        maker_part=part,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key over a contact sheet", 0.3)),
        detail=list(detail),
        refs=[("M14", "opening and top face"), ("TOP", "seen from above"), ("REAR", "side"), *refs],
        build=["Rounded box, 0.5 mm bevel all round.", "Cut the opening 0.7 mm wider than the key."],
    )


KB, KW = "#1f1f20", "#b4b3ae"  # black key; milky key when it is off
DEAD = "black key; the sign can hardly be seen"
key(
    "key_slide",
    "SLIDE FX key",
    "F15",
    14.1,
    8.7,
    KW,
    "milky, satin",
    "#2cb3fc",
    "light grey, dark figure",
    refs=[("UCLOSE", "milky keys, off"), ("RSTAND", "lit")],
    part="DAC3328 to DAC3330 (DDJ-XP1)",
    detail=["Dark figure on a milky key that lights blue."],
)
key(
    "key_long",
    "4 BEAT LOOP key",
    "F17",
    33.1,
    8.7,
    KB,
    "satin",
    "#ffc02a",
    DEAD,
    "only the letters",
    refs=[("ANG2", "bevel"), ("UTOP", "off")],
    detail=["The letters are clear and light amber through the black key."],
)
key(
    "key_load",
    "LOAD key",
    "F90",
    33.1,
    8.7,
    KB,
    "satin",
    refs=[("ANG2", "bevel"), ("UCLOSE", "white word")],
    detail=["White printed word, no light."],
)
key(
    "key_loop",
    "LOOP 1/2X and 2X key",
    "F21",
    14.1,
    8.7,
    KB,
    "satin",
    "#ffc02a",
    DEAD,
    "only the letters",
    refs=[("ANG2", "bevel"), ("CKEYS", "close")],
)
key(
    "key_param",
    "PARAMETER key",
    "F70",
    14.1,
    8.7,
    KB,
    "satin",
    refs=[("ANG2", "bevel"), ("UCLOSE", "white triangle")],
    part="DAC3332 (DDJ-XP1)",
    detail=["White printed triangle, no light."],
)
key(
    "key_tempo",
    "Tempo range key",
    "F74",
    14.1,
    8.7,
    KB,
    "satin",
    refs=[("CKEYS", "close"), ("UCLOSE", "white sign")],
    detail=["White printed sign: a dial with two arrow heads."],
)
key(
    "key_note",
    "KEY LOCK key",
    "F95",
    14.1,
    8.7,
    KB,
    "satin",
    "#ff4a50",
    DEAD,
    "only the sign",
    refs=[("UTOP", "off"), ("ANG2", "bevel")],
)
key(
    "key_sync",
    "BEAT SYNC key",
    "F97",
    14.1,
    8.7,
    KB,
    "satin",
    "#f0f0f0",
    DEAD,
    "only the letters",
    refs=[("UCLOSE", "off"), ("ANG2", "bevel")],
)
key(
    "key_semitone",
    "KEY - and KEY + key",
    "F104",
    14.1,
    8.7,
    KB,
    "satin",
    "#ff3a42",
    DEAD,
    "only the sign",
    refs=[("CKEYS", "close"), ("ANG2", "bevel")],
)
key(
    "key_silent",
    "SILENT CUE key",
    "F76",
    14.1,
    8.7,
    KW,
    "milky, satin",
    "#ff5560",
    "light grey, dark letters",
    refs=[("CKEYS", "close"), ("UCLOSE", "off")],
)
key(
    "key_shift",
    "SHIFT key",
    "F108",
    14.1,
    8.7,
    KB,
    "satin",
    refs=[("UCLOSE", "white field"), ("ANG2", "bevel")],
    detail=["White field 11.9 x 3.2 mm with dark letters, no light."],
)
key(
    "key_mode",
    "PAD MODE key",
    "F318",
    26.1,
    6.3,
    KW,
    "milky, satin",
    "#ffe868",
    "light grey, dark letters",
    refs=[("CKEYS", "close"), ("UCLOSE", "off")],
    part="DAC3333 (DDJ-XP1)",
    detail=["On the maker picture mode 1 is lit yellow, 2 green, 3 blue, 4 red."],
)
key(
    "key_hold",
    "HOLD key",
    "F27",
    14.1,
    8.7,
    KW,
    "milky, satin",
    "#ffffff",
    "light grey, dark letters",
    refs=[("ANG", "close to the strip"), ("UANG", "off")],
    part="DAC3331 (DDJ-XP1)",
)
P.part(
    "key_int",
    "INT key, round",
    "button",
    dict(dia=R(8.1, "x 143.5 to 151.5 at the panel", 0.2), h=R(1.35, "top of the dome at z 30.25", 0.1)),
    dims=dict(opening_dia=T["F167"].dia, top_dia=T["F168"].dia),
    look=dict(type="button", style="dome", light="#fdb347"),
    light=dict(colour="#fdb347", where="whole key", off="light grey, dark letters"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [4.05, 0], [4.05, 0.1], [3.8, 0.35], [3.2, 0.72], [2.4, 1.03], [1.5, 1.23], [0.7, 1.33], [0, 1.35]])
        ],
        c="photo",
        src="REAR",
        tol=0.12,
        base="top face",
    ),
    material="plastic, milky (est)",
    colour=KW,
    finish="milky, satin",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key over a contact sheet", 0.3)),
    refs=[("REAR", "dome from the side"), ("M14", "opening"), ("UCLOSE", "off")],
    build=["Low dome.", "Dark letters INT."],
)
P.part(
    "key_quantize",
    "QUANTIZE key, round dome",
    "button",
    dict(dia=photo(8.4, "TOP", "dome inside the dark gap", 0.3), h=R(1.4, "top of the dome at z 30.3", 0.15)),
    dims=dict(led_dia=T.box(83.5, 17.9, 86.5, 20.9).w),
    look=dict(type="button", style="dome", light="#ff2a30"),
    light=dict(colour="#ff2a30", where="dot in the middle", off="black dome, the dot hardly shows"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [4.2, 0], [4.2, 0.1], [3.9, 0.38], [3.2, 0.76], [2.4, 1.07], [1.5, 1.28], [0.7, 1.38], [0, 1.4]]),
            dict(cyl=[2.5, 0.06], at=[0, 0, 1.37], colour="#ff2a30", glow=1.0),
        ],
        c="photo",
        src="REAR+TOP",
        tol=0.2,
        base="top face",
    ),
    material="plastic",
    colour="#19191a",
    finish="gloss black",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key over a contact sheet", 0.3)),
    refs=[("TOP", "dome in its ring"), ("M14", "ring and gap"), ("UCLOSE", "off")],
    build=["Dome, gloss black, with a red light in the middle."],
)
P.part(
    "quantize_ring",
    "Funnel ring round the QUANTIZE key",
    "ring",
    dict(dia=T["F166"].dia, h=est(1.3, "its wall falls to the key", 0.6), inner_dia=T["F164"].dia),
    dims=dict(opening_dia=T["F166"].dia, edge_dia=T["F165"].dia),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.7, 0], [6.24, 0], [6.24, 1.3], [5.95, 1.35], [5.72, 1.2], [4.9, 0.2], [4.7, 0]]),
            dict(cyl=[9.42, 0.1], at=[0, 0, 0], colour="#050505"),
        ],
        c="drw",
        src="M14",
        tol=0.3,
        base="1.3 below the top face",
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#1a1a1b",
    finish="gloss",
    refs=[("TOP", "ring"), ("M14", "four circles"), ("ANG2", "its depth at an angle")],
    build=["Ring with a sloped inner wall."],
    unknown=["depth"],
)
P.part(
    "key_bridge",
    "Bridge between two paired keys",
    "other",
    dict(
        w=drw(4.7, "M14", "lines between the keys, F67", 0.3),
        d=drw(9.9, "M14", "F66 to F67", 0.15),
        h=est(1.4, "lip level with the panel, middle about 1 mm lower", 0.5),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14+TOP",
        tol=0.3,
        base="1.2 below the top face",
        solids=[
            dict(
                side=[
                    [-4.95, 0],
                    [4.95, 0],
                    [4.95, 1.35],
                    [3.75, 1.35],
                    [2.6, 0.8],
                    [1.2, 0.5],
                    [0, 0.42],
                    [-1.2, 0.5],
                    [-2.6, 0.8],
                    [-3.75, 1.35],
                    [-4.95, 1.35],
                ],
                w=4.7,
            )
        ],
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#1b1b1c",
    finish="high gloss",
    refs=[
        ("TOP", "bright and dark bands of the hollow"),
        ("ANG2", "between 1/2X and 2X"),
        ("CKEYS", "close"),
        ("UCLOSE", "on a real unit"),
    ],
    build=["Bar with a shallow hollow across, high gloss."],
    unknown=["depth of the hollow"],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=R(26.0, "half of the second pad: 12.99", 0.2),
        d=photo(26.0, "TOP", "as wide as deep", 0.3),
        h=R(1.8, "z 30.7", 0.1),
        corner_r=1.3,
    ),
    dims=dict(
        opening_w=T["F32"].w,
        opening_d=T["F32"].h,
        opening_corner_r=T["F32"].r,
        edge_r=R(0.7, "round edge", 0.15),
        flat_top_w=T["F124"].w,
    ),
    look=dict(type="performance_pad", style="rubber_flat", photo_color="#2aa8ff", light="#2aa8ff"),
    light=dict(colour="#2aa8ff", where="whole pad, any colour", off="milky white (#dcdcd6)"),
    profile=dict(
        kind="inset",
        inset=[[0, 0], [0.05, 1.1], [0.22, 1.45], [0.45, 1.67], [0.75, 1.8]],
        c="photo",
        src="REAR",
        tol=0.12,
        base="top face",
    ),
    material="silicone rubber (est), 8 pads in one mat",
    colour="#dcdcd6",
    finish="milky, satin",
    maker_part="DEB2059 (DDJ-XP1, 8 pads)",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber pad over a contact sheet", 0.4)),
    detail=["Eight pads hang together in one mat under the panel; two mats per side.", "Brightest in the middle when lit."],
    refs=[
        ("M20", "opening and flat top"),
        ("REAR", "edge from the side"),
        ("TOP", "lit"),
        ("UCLOSE", "milky, off"),
        ("X1", "mats of 8 pads, number 27"),
    ],
    build=["Rounded square 26 mm, edge 0.7 mm round.", "Milky material, light from below."],
)
P.part(
    "strip_tray",
    "Bevelled tray of the touch strip",
    "bezel",
    dict(
        w=T["F31"].w,
        d=T["F31"].h,
        h=photo(
            2.05,
            "ANG+ANG2",
            "light bars at z 27.0: both angled pictures laid flat at every height and compared with the straight one (26.7 to 27.9 at four places)",
            0.4,
        ),
        corner_r=T["F31"].r,
    ),
    dims=dict(opening_w=T["F31"].w, opening_d=T["F31"].h, opening_corner_r=T["F31"].r, floor_w=T["F33"].w, floor_d=T["F33"].h),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14+TOP",
        tol=0.3,
        base="2.05 below the moulded top face",
        solids=[
            dict(xy=rr(17.4, 103.1, 1.79), h=2.05),
            dict(cut=True, inset=[[2.7, 0.1], [0, 2.06], [0, 4]], w=17.4, d=103.1, r=1.79),
        ],
    ),
    look=dict(type="plate"),
    material="ABS (est), part of the control panel",
    colour="#29292a",
    finish="fine grain, matt",
    refs=[("M22", "outline and floor"), ("TOP", "shaded walls"), ("ANG", "depth")],
    build=["Sink the rectangle with sloped walls."],
)
P.part(
    "touch_strip",
    "Touch strip with ten light bars",
    "strip",
    dict(w=T["F33"].w, d=T["F33"].h, h=est(0.3, "sheet on a circuit board", 0.15), corner_r=0.45),
    dims=dict(light_count=10, light_w=T["F38"].w, light_len=T["F38"].h, light_pitch=drw(9.146, "M14", "F38 to F56", 0.02)),
    look=dict(type="touch_strip", style="touch strip", light="#5a78ff"),
    light=dict(colour="#5a78ff", where="ten bars", off="white bars stay visible"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14",
        tol=0.15,
        base="floor of the tray",
        solids=[dict(xy=rr(12.0, 97.5, 0.45), h=0.3)]
        + [
            dict(box=[1.25, 7.27, 0.04], at=[4.28, round(110.93 + 9.146 * i - 152.08, 2), 0.29], colour="#5a78ff", glow=1.0)
            for i in range(10)
        ],
    ),
    material='printed sheet (DDJ-XP1: "Sheet" DEC3756) over a touch board',
    colour="#2b2b2c",
    finish="coarse sparkling grain, dark grey",
    maker_part="DEC3756 (DDJ-XP1)",
    refs=[
        ("M22", "strip and its bars"),
        ("TOP", "grain and light"),
        ("RHAND", "finger on the lit strip"),
        ("UANG", "bars off"),
        ("X1", "sheet number 28"),
    ],
    build=[
        "Flat sheet with a sandy grain.",
        "Ten light bars; on the left strip they stand to the right, on the right strip to the left.",
    ],
)
KN = [[0, 0], [9.47, 0], [9.15, 11.3], [8.0, 12.45], [7.6, 12.88], [0, 12.88]]
P.part(
    "browse_knob",
    "Browse knob, turns and pushes",
    "encoder",
    dict(dia=T["F250"].w, h=R(12.88, "z 41.78", 0.1), top_dia=T["F249"].w),
    dims=dict(
        flutes=photo(12, "TOP", "every 30 degrees", 0),
        flute_w=photo(2.9, "TOP", "at the rim", 0.3),
        flute_deep=photo(1.05, "TOP", "at the rim", 0.2),
        flute_top_z=R(12.0, "round upper ends of the flutes at z 41", 0.2),
        chamfer_h=R(1.6, "z 40.2 to 41.8", 0.2),
    ),
    look=dict(type="encoder", style="encoder fluted metal_top", cap_color="#c8c8c6", ribs=12),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+TOP",
        tol=0.15,
        base="top face; the knob runs on into its dish",
        solids=[dict(rz=KN)]
        + [
            dict(
                cut=True,
                path=[
                    [round(10.05 * math.cos(math.radians(30 * i)), 3), round(10.05 * math.sin(math.radians(30 * i)), 3), -1],
                    [round(9.75 * math.cos(math.radians(30 * i)), 3), round(9.75 * math.sin(math.radians(30 * i)), 3), 11.6],
                ],
                dia=2.9,
            )
            for i in range(12)
        ],
    ),
    material="plastic with a metal coat (est)",
    colour="#b4b4b2",
    finish="silver, satin sides, circular hairlines on the flat top",
    maker_part="DAA1384 (DDJ-XP1)",
    motion=dict(kind="rotate", axis="z", range_deg=360, pushes=True),
    detail=["12 rounded flutes from below the panel up to the bevel.", "The top shines in four rays (circular hairlines)."],
    refs=[("REAR", "side"), ("TOP", "flutes and top"), ("M15", "plan"), ("ANG2", "in its dish"), ("UCLOSE", "real unit")],
    build=["Revolve the outline.", "Cut 12 flutes.", "Circular hairlines on the top."],
    unknown=["shaft bore", "length below the panel"],
)
P.part(
    "knob_dish",
    "Dish round the browse knob",
    "ring",
    dict(dia=T["F253"].w, h=est(3.0, "bevel about 1.6 wide, then a dark floor", 1.2), inner_dia=T["F251"].w),
    dims=dict(opening_dia=T["F253"].w, step_dia=T["F252"].w),
    profile=dict(
        kind="solids",
        c="drw",
        src="M15+TOP",
        tol=0.4,
        base="3.0 below the top face",
        solids=[
            dict(rz=[[10.3, 0], [13.3, 0], [13.3, 2.98], [13.05, 3.05], [12.7, 3.0], [12.08, 2.5], [10.44, 0.3], [10.3, 0]]),
            dict(cyl=[20.7, 0.3], at=[0, 0, 0], colour="#060606"),
            dict(cyl=[17.4, 2.98], at=[0, 0, 0], colour="#8c8c8a"),
        ],
    ),
    look=dict(type="ring"),
    material="plastic, part of the control panel (est)",
    colour="#1c1c1d",
    finish="gloss",
    refs=[("TOP", "shine on the sloped wall"), ("M15", "three circles"), ("UCLOSE", "real unit")],
    build=["Ring with a sloped inner wall round the knob."],
    unknown=["depth"],
)

# ---- rear wall -----------------------------------------------------------------------------------------------------------
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=R(10.05, "steel shell, x 182.45 to 192.5"),
        hgt=R(10.2, "steel shell, z 13.25 to 23.45"),
        recess=est(2.6, "shell ends level with the floor of its well", 1.0),
    ),
    dims=dict(
        plug_w=R(8.4, "x 183.3 to 191.7"),
        plug_h=R(7.8, "z 14.45 to 22.25"),
        plug_corner=R(1.4, "cut upper corners"),
        tongue_w=R(5.6, "x 184.7 to 190.3"),
        tongue_h=R(2.7, "z 17.0 to 19.7"),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.12,
        base="outer face of the rear wall",
        solids=[
            dict(
                xy=rr(10.05, 10.2, 0.7),
                holes=[[[-4.2, 3.9], [4.2, 3.9], [4.2, -2.5], [2.8, -3.9], [-2.8, -3.9], [-4.2, -2.5]]],
                h=9.0,
                at=[0, 0, -11.6],
                colour="#a9a9a6",
                metal=True,
            ),
            dict(box=[9.6, 9.8, 0.4], at=[0, 0, -11.6], colour="#0b0b0c"),
            dict(box=[5.6, 2.7, 7.5], at=[0, 0, -11.4], colour="#1a1a1b"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="steel shell, black insert",
    colour="#a9a9a6",
    finish="nickel",
    refs=[("REAR", "socket straight on"), ("SREAR", "rear view"), ("M24", "place and words")],
    build=["Shell with cut upper corners, black tongue in the middle."],
    unknown=["depth"],
)
P.part(
    "kensington_slot",
    "Security slot",
    "socket",
    dict(w=R(3.1, "x 143.9 to 147.0"), hgt=R(7.1, "z 14.8 to 21.9"), recess=est(4, "usual depth of such a slot", 1.5)),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.1,
        solids=[
            dict(xy=rr(3.3, 7.3, 0.45), holes=[rr(3.1, 7.1, 0.4)], h=1.0, at=[0, 0, -1.6], colour="#1a1a1b"),
            dict(box=[3.0, 7.0, 0.2], at=[0, 0, -4.4], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="kensington"),
    standard="std: security slot 3 x 7 mm",
    material="opening in the wall",
    colour="#141415",
    finish="matt",
    refs=[("REAR", "straight on"), ("SREAR", "rear view"), ("M24", "place")],
    build=["Slot with round corners."],
    unknown=["depth"],
)

# ---- places --------------------------------------------------------------------------------------------------------------
P.place("control_panel", "case", HW, 117.5, FOOT)
P.place("bottom_plate", "bottom_plate", HW, 117.5, FOOT, parent="case")
TY = drw(155.35, "M14", "F30: from the acrylic panels to the front", 0.15)
P.place("top_cover_mid", "top_mid", HW, TY, H - RIM - 2.0, parent="case")
P.place("acrylic_cover_mid", "acrylic_mid", T["F170"].x, T["F170"].y, H - 2.0, parent="case")
for s, x, q in (("left", 16.3, "F273"), ("right", 316.7, "F169")):
    P.place("top_cover_side", f"top_{s}", drw(x, "M14", "between rim and groove", 0.2), TY, H - RIM - 2.0, parent="case")
    P.place("acrylic_cover_side", f"acrylic_{s}", T[q].x, T[q].y, H - 2.0, parent="case")
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{i + 1}",
        R(x, "middle of the foot", 0.1) if i in (0, 1, 4) else und(x, "below the rear one", 0.5),
        und(y, "scaled by the feet of the rear picture", 1.0),
        R(0.45, "the middle foot ends 0.45 above the desk", 0.1) if i == 4 else 0,
        parent="bottom_plate",
    )
P.place("cushion", "cushion", 166.5, und(216.0, "recess at the front", 1.0), FOOT, parent="bottom_plate", face="bottom")
for i, (x, y) in enumerate(WELLS + FEET + [(166.5, 219.3), (166.5, 7.2)]):
    P.place(
        "screw_bottom",
        f"screw_{i + 1}",
        und(x, "hole in the plate") if i != 12 else photo(x, "UU", "screw in the notch", 1),
        und(y, "hole in the plate") if i != 12 else photo(y, "UU", "screw in the notch", 1),
        est(
            6.9, "the head lies about 5 mm deep: it moves by 1.5 to 2.3 mm against the rim of its hole on the photo from below", 2
        ),
        rot=(23 * i) % 90,
        parent="bottom_plate",
        face="bottom",
    )
P.place(
    "rating_label",
    "rating_label",
    photo(136.8, "UU", "middle of the foil", 1.5),
    photo(91.5, "UU", "middle of the foil", 1.5),
    FOOT,
    parent="bottom_plate",
    face="bottom",
)
P.place(
    "importer_label",
    "importer_label",
    photo(124.0, "UU", "middle of the foil", 1.5),
    photo(113.5, "UU", "middle of the foil", 1.5),
    FOOT,
    parent="bottom_plate",
    face="bottom",
)

COL = [
    ["#a07bff", "#d65bff", "#ff66d8", "#ff5fae"],
    ["#5fe0a0", "#38d0f5", "#4aa8ff", "#5f86ff"],
    ["#ffe23c", "#c8ee3a", "#7be31a", "#5cd84a"],
    ["#ff6a6a", "#f58a5a", "#fb9a3c", "#ffb84a"],
]
MC = ("#ffe868", "#77f01a", "#69c3ff", "#fe535b")
DECK = {
    "left": dict(
        slide=("F15", "F19", "F25"),
        beat="F17",
        half="F21",
        dbl="F23",
        quant="F163",
        tempo="F74",
        lock="F95",
        sync="F97",
        load="F90",
        pdn="F70",
        pup="F72",
        silent="F76",
        minus="F104",
        plus="F106",
        intk="F167",
        mode=("F318", "F320", "F323", "F325"),
        hold="F27",
        strip="F31",
        floor="F33",
        pads=(
            ("F32", "F131", "F139", "F147"),
            ("F125", "F133", "F141", "F157"),
            ("F127", "F135", "F143", "F159"),
            ("F129", "F137", "F145", "F161"),
        ),
    ),
    "right": dict(
        slide=("F171", "F173", "F179"),
        beat="F60",
        half="F177",
        dbl="F175",
        quant="F243",
        tempo="F207",
        lock="F209",
        sync="F99",
        load="F93",
        pdn="F82",
        pup="F84",
        silent="F302",
        minus="F116",
        plus="F118",
        intk="F247",
        mode=("F148", "F150", "F153", "F155"),
        hold="F181",
        strip="F186",
        floor="F188",
        pads=(
            ("F235", "F227", "F219", "F187"),
            ("F237", "F229", "F221", "F213"),
            ("F239", "F231", "F223", "F215"),
            ("F241", "F233", "F225", "F217"),
        ),
    ),
}
for s, d in DECK.items():
    S = f"deck_{s}"
    n = 1 if s == "left" else 2
    for i, f in enumerate(d["slide"]):
        P.put(
            "key_slide",
            f"{S}.slide_fx{i + 1}",
            T[f],
            S,
            f"Slide FX {n}: effect {i + 1}",
            cap_text=str(i + 1),
            group_label=f"SLIDE FX {n}",
            manual_ref="slide fx 1",
        )
    P.put(
        "key_long",
        f"{S}.beat_loop",
        T[d["beat"]],
        S,
        "4 beat loop",
        cap_text="4 BEAT LOOP",
        group_label="LOOP",
        sublabel="ACTIVE LOOP",
        manual_ref="deck 1",
    )
    P.put(
        "key_loop",
        f"{S}.loop_half",
        T[d["half"]],
        S,
        "Loop half",
        cap_text="1/2X",
        group_label="LOOP",
        sublabel="IN",
        manual_ref="deck 2",
    )
    P.put(
        "key_loop",
        f"{S}.loop_double",
        T[d["dbl"]],
        S,
        "Loop double",
        cap_text="2X",
        group_label="LOOP",
        sublabel="OUT",
        manual_ref="deck 3",
    )
    q = T[d["quant"]]
    P.place("quantize_ring", f"{S}.quantize_ring", q.x, q.y, H - 1.3)
    P.put("key_quantize", f"{S}.quantize", q, S, "Quantize", label="QUANTIZE")
    P.put("key_tempo", f"{S}.tempo_range", T[d["tempo"]], S, "Tempo range", cap_icon="dial")
    P.put("key_note", f"{S}.key_lock", T[d["lock"]], S, "Key lock", cap_icon="note")
    P.put("key_sync", f"{S}.beat_sync", T[d["sync"]], S, "Beat sync", cap_text="BEAT SYNC", manual_ref="deck 7")
    P.put(
        "key_load",
        f"{S}.load",
        T[d["load"]],
        S,
        f"Load to deck {n}",
        cap_text="LOAD",
        label="INST. DOUBLES",
        sublabel="►►|",
        manual_ref="browser 3",
    )
    P.put(
        "key_param",
        f"{S}.param_minus",
        T[d["pdn"]],
        S,
        "Parameter back",
        cap_icon="triangle left",
        group_label="PARAMETER 1",
        sublabel="PARAMETER 2",
        manual_ref="pads 1",
    )
    P.put(
        "key_param",
        f"{S}.param_plus",
        T[d["pup"]],
        S,
        "Parameter on",
        cap_icon="triangle right",
        group_label="PARAMETER 1",
        sublabel="PARAMETER 2",
        manual_ref="pads 1",
    )
    P.put("key_silent", f"{S}.silent_cue", T[d["silent"]], S, "Silent cue", cap_text="SILENT CUE", manual_ref="deck 8")
    P.put(
        "key_semitone", f"{S}.key_minus", T[d["minus"]], S, "Key down", cap_icon="minus", group_label="KEY", sublabel="KEY SYNC"
    )
    P.put("key_semitone", f"{S}.key_plus", T[d["plus"]], S, "Key up", cap_icon="plus", group_label="KEY", sublabel="KEY RESET")
    P.put(
        "key_int",
        f"browser.int_{n}",
        T[d["intk"]],
        "browser",
        f"INT, deck {n}",
        cap_text="INT",
        sublabel=f"DECK {n + 2}",
        manual_ref="browser 1",
    )
    for a, b, i in ((d["half"], d["dbl"], "loop"), (d["pdn"], d["pup"], "param"), (d["minus"], d["plus"], "key")):
        P.place("key_bridge", f"{S}.{i}_bridge", (T[a].x + T[b].x) / 2, T[a].y, H - 1.2)
    for i, f in enumerate(d["mode"]):
        P.put(
            "key_mode",
            f"{S}.pad_mode{i + 1}",
            T[f],
            S,
            f"Pad mode {i + 1}",
            cap_text=f"PAD MODE {i + 1}",
            sublabel=f"PAD MODE {i + 5}",
            z_base=H - RIM,
            photo_color=MC[i],
            light=MC[i],
            manual_ref=f"pads {i + 2}",
        )
    for r_, row in enumerate(d["pads"]):
        for c, f in enumerate(row):
            P.put(
                "pad",
                f"{S}.pad{r_ * 4 + c + 1}",
                T[f],
                S,
                f"Pad {r_ * 4 + c + 1}",
                z_base=H - RIM,
                photo_color=COL[r_][c],
                light=COL[r_][c],
                manual_ref="pads 6",
            )
    P.put("key_hold", f"{S}.hold", T[d["hold"]], S, "Hold", cap_text="HOLD", z_base=H - RIM, manual_ref="slide fx 3")
    P.place("strip_tray", f"{S}.strip_tray", T[d["strip"]].x, T[d["strip"]].y, H - RIM - 2.05)
    P.put(
        "touch_strip",
        f"{S}.fx_level",
        T[d["floor"]],
        S,
        "Touch strip",
        label="FX LEVEL",
        z_base=H - RIM - 2.04,
        inside=True,
        manual_ref="slide fx 2",
        **(dict(rot_deg=180, note="the same sheet turned half round: bars on the left") if n == 2 else {}),
    )
P.place("knob_dish", "browser.knob_dish", T["F251"].x, T["F251"].y, H - 3.0)
P.put("browse_knob", "browser.browse", T["F251"], "browser", "Browse, turn and push", manual_ref="browser 2")
P.put("key_shift", "browser.shift", T["F108"], "browser", "Shift", cap_text="SHIFT", manual_ref="browser 4")
P.put(
    "usb_b",
    "rear.usb",
    (R(USB[0], "middle of the shell"), R(USB[1], "middle of the shell")),
    "rear",
    "USB",
    face="rear",
    label="USB",
)
P.put(
    "kensington_slot",
    "rear.lock",
    (R(LOCK[0], "middle of the slot"), R(LOCK[1], "middle of the slot")),
    "rear",
    "Security slot",
    face="rear",
)


# ---- printing ------------------------------------------------------------------------------------------------------------
def say(t, x0, y0, x1, y1, **k):
    P.text(t, T.box(x0 - 0.3, y0 - 0.3, x1 + 0.3, y1 + 0.3), color=k.pop("color", WHITE), **k)


def tag(f, color=TAG):
    q = T[f]
    P.print("printed_box", q.rect, "M14", color=color, corner_r=0.2, note="light field")


def tri(x0, y0, x1, y1, left, color, **k):
    P.print(
        "printed_icon",
        [x0, y0, x1, y1],
        "M14",
        icon="triangle",
        outline=[[x1, y0], [x1, y1], [x0, (y0 + y1) / 2]] if left else [[x0, y0], [x0, y1], [x1, (y0 + y1) / 2]],
        color=color,
        **k,
    )


for s, o, x in (("left", 0, {}), ("right", 1, {})):
    S = f"deck_{s}"
    pick = lambda a, b: b if o else a
    say(f"SLIDE FX {o + 1}", *pick((7.77, 7.3, 24.63, 9.86), (308.68, 8.76, 325.26, 11.23)))
    say("LOOP", *pick((48.41, 8.7, 57.6, 11.28), (275.38, 8.7, 284.58, 11.28)))
    say("QUANTIZE", *pick((76.46, 8.7, 93.58, 11.45), (239.53, 8.7, 256.65, 11.45)))
    say("INST. DOUBLES", *pick((108.02, 9.89, 128.51, 11.98), (207.06, 9.89, 227.56, 11.98)))
    dx = pick(104.6, 203.65)
    P.print(
        "printed_dots",
        [dx - 0.4, 10.5, dx + 2.2, 11.3],
        "M14",
        points=[[dx, 10.9], [dx + 1.8, 10.9]],
        dot_mm=0.7,
        color=WHITE,
        note="press twice",
    )
    for a, b in (
        ("F58", "F62"),
        ("F63", "F606"),
        ("F64", "F607"),
        ("F65", "F608"),
        ("F59", "F92"),
        ("F101", "F114"),
        ("F102", "F115"),
        ("F103", "F313"),
        ("F326", "F314"),
        ("F327", "F315"),
        ("F328", "F316"),
        ("F329", "F317"),
    ):
        tag(pick(a, b))
    say("ACTIVE LOOP", *pick((43.89, 26.26, 61.89, 28.34), (270.87, 26.26, 288.86, 28.34)), color=INK)
    x0 = pick(114.78, 213.8)
    tri(x0, 26.4, x0 + 1.95, 28.17, False, INK)
    tri(x0 + 1.95, 26.4, x0 + 3.95, 28.17, False, INK)
    P.print("printed_line", [x0 + 4.0, 26.4, x0 + 4.35, 28.17], "M14", color=INK)
    lx = pick(53.0, 279.98)
    P.print("printed_line", [lx - 0.15, 30.33, lx + 0.15, 35.38], "M14", color=WHITE, note="joins LOOP and its two keys")
    q = T[pick("F393", "F394")]
    P.print("printed_line", q.rect, "M14", color=WHITE, note="between LOAD and the browse knob")
    say("IN", *pick((42.31, 48.9, 44.67, 50.88), (269.35, 48.9, 271.71, 50.88)), color=INK)
    say("OUT", *pick((59.7, 48.85, 65.27, 50.93), (286.74, 48.85, 292.31, 50.93)), color=INK)
    say("PARAMETER 1", *pick((41.39, 54.98, 64.65, 57.48), (268.43, 54.98, 291.69, 57.48)))
    say("KEY", *pick((113.64, 54.98, 120.37, 57.48), (212.65, 54.98, 219.38, 57.48)))
    say("PARAMETER 2", *pick((43.45, 71.37, 62.53, 73.39), (270.48, 71.36, 289.57, 73.39)), color=INK)
    a, b = pick(37.86, 265.57), pick(66.12, 292.47)
    tri(a, 71.56, a + 2.01, 73.17, True, INK)
    tri(b, 71.56, b + 2.01, 73.17, False, INK)
    say("KEY SYNC", *pick((102.09, 71.32, 112.57, 73.42), (201.2, 71.32, 211.68, 73.42)), color=INK)
    say("KEY RESET", *pick((120.7, 71.36, 132.31, 73.42), (219.81, 71.36, 231.42, 73.42)), color=INK)
    say(f"DECK {o + 3}", *pick((142.75, 71.31, 152.49, 73.39), (180.69, 71.31, 190.41, 73.39)), color=INK)
    for i, xs in enumerate(
        pick(
            ((42.29, 58.67), (74.3, 90.68), (106.31, 122.67), (138.3, 154.69)),
            ((178.46, 194.84), (210.47, 226.85), (242.46, 258.84), (274.45, 290.85)),
        )
    ):
        say(f"PAD MODE {i + 5}", xs[0], 91.05, xs[1], 93.17, color=INK)
    say("FX LEVEL", *pick((8.21, 90.92, 23.77, 93.41), (308.5, 90.92, 324.6, 93.41)))
    # signs on the keys
    say("4 BEAT LOOP", *pick((42.04, 18.14, 63.94, 20.7), (269.08, 18.14, 290.98, 20.7)), color="#ffc93c", on=f"{S}.beat_loop")
    say("LOAD", *pick((112.78, 18.16, 121.84, 20.74), (211.81, 18.16, 220.87, 20.74)), on=f"{S}.load")
    say("1/2X", *pick((39.85, 40.63, 47.13, 43.22), (266.89, 40.63, 274.17, 43.22)), color="#ffc93c", on=f"{S}.loop_half")
    say("2X", *pick((60.36, 40.68, 64.63, 43.17), (287.4, 40.68, 291.67, 43.17)), color="#ffc93c", on=f"{S}.loop_double")
    say("BEAT", *pick((122.65, 39.16, 130.56, 41.42), (221.78, 39.16, 229.68, 41.42)), on=f"{S}.beat_sync")
    say("SYNC", *pick((122.3, 42.31, 130.71, 44.65), (221.42, 42.31, 229.83, 44.65)), on=f"{S}.beat_sync")
    say("SILENT", *pick((79.65, 61.51, 90.33, 63.85), (242.69, 61.51, 253.37, 63.85)), color="#4a3032", on=f"{S}.silent_cue")
    say("CUE", *pick((81.85, 64.69, 88.13, 67.02), (244.89, 64.69, 251.17, 67.02)), color="#4a3032", on=f"{S}.silent_cue")
    say("INT", *pick((145.01, 63.2, 150.28, 65.7), (183.05, 63.2, 188.32, 65.7)), color="#4b3a20", on=f"browser.int_{o + 1}")
    a, b = pick(41.71, 268.8), pick(61.11, 288.21)
    tri(a, 63.17, a + 3.19, 65.73, True, WHITE, on=f"{S}.param_minus")
    tri(b, 63.12, b + 3.2, 65.68, False, WHITE, on=f"{S}.param_plus")
    a, b = pick(105.96, 205.06), pick(125.04, 224.15)
    P.print(
        "printed_line",
        [a, 64.13, a + 2.99, 64.67],
        "M14",
        points=[[a, 64.4], [a + 2.99, 64.4]],
        line_mm=0.54,
        color="#ff3a42",
        on=f"{S}.key_minus",
    )
    P.print(
        "printed_line",
        [b, 64.13, b + 2.99, 64.67],
        "M14",
        points=[[b, 64.4], [b + 2.99, 64.4]],
        line_mm=0.54,
        color="#ff3a42",
        on=f"{S}.key_plus",
    )
    P.print(
        "printed_line",
        [b + 1.22, 62.89, b + 1.77, 65.9],
        "M14",
        points=[[b + 1.495, 62.89], [b + 1.495, 65.9]],
        line_mm=0.55,
        color="#ff3a42",
        on=f"{S}.key_plus",
    )
    q = T[pick("F75", "F208")]
    P.print(
        "printed_arc",
        [q.x - 2.8, 39.1, q.x + 2.8, 44.7],
        "M14",
        centre=[q.x, 41.95],
        r_outer=2.75,
        arcs=[dict(a0=205, a1=405, w0=0.55, w1=0.55)],
        color=WHITE,
        on=f"{S}.tempo_range",
        note="dial open at the lower right; its right part is dashed",
    )
    P.print(
        "printed_line",
        [q.x - 0.2, 40.0, q.x + 2.0, 42.1],
        "M14",
        points=[[q.x, 41.95], [q.x + 1.9, 40.05]],
        line_mm=0.45,
        color=WHITE,
        on=f"{S}.tempo_range",
        note="pointer",
    )
    P.print(
        "printed_dots",
        [q.x - 0.55, 41.4, q.x + 0.55, 42.5],
        "M14",
        points=[[q.x, 41.95]],
        dot_mm=1.1,
        color=WHITE,
        on=f"{S}.tempo_range",
    )
    P.print(
        "printed_icon",
        [q.x - 2.5, 43.2, q.x - 0.4, 44.9],
        "M14",
        icon="arrow head",
        outline=[[q.x - 2.5, 44.3], [q.x - 0.9, 43.2], [q.x - 0.4, 44.9]],
        color=WHITE,
        on=f"{S}.tempo_range",
    )
    P.print(
        "printed_icon",
        [q.x + 1.4, 42.6, q.x + 2.9, 44.1],
        "M14",
        icon="arrow head",
        outline=[[q.x + 1.5, 44.1], [q.x + 1.6, 42.6], [q.x + 2.9, 43.5]],
        color=WHITE,
        on=f"{S}.tempo_range",
    )
    q = T[pick("F96", "F210")]
    n_ = lambda *v: [[round(float(q.x) + a, 2), b] for a, b in v]
    P.print(
        "printed_icon",
        [q.x - 2.45, 39.1, q.x + 1.3, 43.7],
        "M14",
        icon="musical note",
        outline=n_(
            (-2.4, 43.0),
            (-1.9, 42.2),
            (-1.0, 41.95),
            (-0.75, 42.0),
            (-0.75, 39.1),
            (-0.4, 39.1),
            (0.5, 40.2),
            (1.2, 41.2),
            (0.9, 42.2),
            (0.6, 41.4),
            (-0.3, 40.7),
            (-0.3, 42.9),
            (-0.8, 43.5),
            (-1.7, 43.7),
        ),
        color="#ff6a6e",
        on=f"{S}.key_lock",
    )
    P.print(
        "printed_fill",
        [q.x + 0.55, 43.3, q.x + 2.55, 44.75],
        "M14",
        color="#ff6a6e",
        on=f"{S}.key_lock",
        note="body of a small padlock",
    )
    P.print(
        "printed_arc",
        [q.x + 0.85, 42.4, q.x + 2.25, 43.8],
        "M14",
        centre=[q.x + 1.55, 43.2],
        r_outer=0.75,
        arcs=[dict(a0=-90, a1=90, w0=0.25, w1=0.25)],
        color="#ff6a6e",
        on=f"{S}.key_lock",
        note="bow of the padlock",
    )
    for i, (w1, w2) in enumerate(
        pick(
            ((40.53, 60.44), (72.25, 92.74), (104.25, 124.75), (136.26, 156.75)),
            ((176.7, 196.61), (208.42, 228.91), (240.41, 260.92), (272.43, 292.92)),
        )
    ):
        say(f"PAD MODE {i + 1}", w1, 84.15, w2, 86.71, color="#3a3a38", on=f"{S}.pad_mode{i + 1}")
    for i, (a, b, c, d_) in enumerate(
        pick(
            ((15.0, 17.8, 16.33, 20.96), (14.92, 40.28, 17.06, 43.51), (14.76, 62.8, 17.0, 66.09)),
            ((316.13, 17.8, 317.47, 20.96), (316.05, 40.28, 318.2, 43.51), (315.9, 62.8, 318.14, 66.09)),
        )
    ):
        say(str(i + 1), a, b, c, d_, color="#20303c", on=f"{S}.slide_fx{i + 1}")
    say("HOLD", *pick((11.2, 217.2, 20.7, 219.8), (312.0, 217.2, 321.9, 219.8)), color="#3a3a38", on=f"{S}.hold")
P.print(
    "printed_box", T["F211"].rect, "M14", color="#e6e6e4", corner_r=0.2, on="browser.shift", note="white field on the SHIFT key"
)
say("SHIFT", 161.71, 63.11, 171.41, 65.69, color=INK, on="browser.shift")
P.brand([148.0, 36.6, 185.6, 41.8], "M14", "maker logo under the browse knob")
P.brand([141.7, 47.3, 169.3, 52.0], "M14", "software partner logo")
P.brand([174.3, 47.1, 191.2, 51.2], "M14", "second software partner logo")
P.text("DJ CONTROLLER", [250.4, 227.6, 273.9, 229.6], "M14", color="#9c9c9a")
P.brand([275.0, 226.3, 296.0, 229.7], "M14", "product name: write the neutral name of your model here")
rp = lambda k, x0, z0, x1, z1, **q: P.print(k, [x0, z0, x1, z1], "REAR", face="rear", color=WHITE, **q)
P.text("USB", [181.8, 5.8, 187.4, 7.9], "REAR", face="rear", color=WHITE)
rp("printed_frame", 189.9, 6.3, 192.7, 8.05, line_mm=0.28, corner_r=0.1, note="screen of a laptop sign")
rp(
    "printed_icon",
    189.45,
    5.55,
    193.1,
    6.2,
    icon="foot of the laptop sign",
    outline=[[189.45, 5.55], [193.1, 5.55], [192.65, 6.2], [189.9, 6.2]],
)
rp("printed_fill", 144.2, 5.8, 146.95, 8.2, note="body of a padlock sign")
P.print(
    "printed_arc",
    [144.55, 7.9, 146.6, 9.65],
    "REAR",
    face="rear",
    centre=[145.57, 8.55],
    r_outer=1.05,
    arcs=[dict(a0=-90, a1=90, w0=0.5, w1=0.5)],
    color=WHITE,
    note="bow of the padlock sign",
)
P.brand([11.8, 9.7, 62.0, 21.8], "REAR", "software partner logo, white, rear wall", face="rear")
P.brand([239.4, 7.6, 319.2, 21.2], "REAR", "software partner logo, white, rear wall", face="rear")

P.brand([14.5, 8.0, 95.0, 22.5], "ANG", "software partner logo, white, front wall", face="front")
P.brand([271.5, 9.5, 322.5, 23.0], "ANG", "software partner logo, white, front wall", face="front")
P.brand(
    [77.0, 10.0, 157.5, 23.0],
    "ANG",
    "maker logo in light grey letters on the right end (y, z), laid flat with the solved camera, 0.5 mm",
    face="right",
)
P.brand([77.0, 10.0, 157.5, 23.0], "RHAND", "maker logo on the left end, seen on a photo, taken as on the right one", face="left")

# ---- underside print -----------------------------------------------------------------------------------------------------
BINK, BOT = "#b9b9b8", []
yb = lambda y: round(
    (y + 2.0) * 114.7 / 116.7, 2
)  # the photo gives the rear edge 2.0 too far back; stretched to the exploded view


def bsay(t, x0, x1, y0, y1):
    BOT.append(
        dict(
            kind="printed_text",
            text=t,
            rect=[round(333 - x1, 2), yb(y0), round(333 - x0, 2), yb(y1)],
            size_mm=round(y1 - y0, 2),
            color=BINK,
            src="UU",
        )
    )


BOT.append(
    dict(
        kind="brand_mark",
        what="maker logo",
        rect=[333 - 199.5, yb(16.8), 333 - 132.5, yb(26.8)],
        note="leave blank: never draw a maker logo",
        src="UU",
    )
)
for t, a, b, c, d in (
    ("DJ CONTROLLER    MODEL [name]", 110.5, 155.0, 31.0, 33.3),
    ("CONTRÔLEUR POUR DJ    MODÈLE [name]", 110.5, 163.2, 35.2, 37.6),
    ("5 V  ⎓  500 mA", 110.5, 129.5, 40.0, 42.6),
    ("[maker, address in Japan: three lines]", 110.5, 165.3, 47.5, 63.4),
    ("[importer, address in the United Kingdom: three lines]", 170.5, 220.0, 47.3, 63.0),
    (
        "This device complies with Part 15 of the FCC Rules. Operation is subject to the following two conditions:",
        112.0,
        213.0,
        68.6,
        70.7,
    ),
    ("(1) This device may not cause harmful interference, and (2) this device must accept", 112.0, 192.0, 71.5, 73.6),
    ("any interference received, including interference that may cause undesired operation.", 112.0, 194.2, 74.5, 76.6),
    ("CAN ICES-3 (B) / NMB-3 (B)", 196.8, 220.0, 74.4, 76.4),
    ("MADE IN MALAYSIA", 110.8, 139.5, 83.3, 85.6),
    ("FABRIQUÉ EN MALAISIE", 110.8, 146.0, 86.7, 89.1),
    ("DESIGNED BY [maker] IN JAPAN", 111.0, 155.5, 92.8, 95.1),
    ("CONÇU PAR [maker] AU JAPON", 111.0, 155.5, 96.3, 98.7),
):
    bsay(t, a, b, c, d)
for y in (45.5, 64.8):
    BOT.append(dict(kind="printed_line", rect=[112.0, yb(y), 222.5, yb(y) + 0.3], color=BINK, src="UU"))
BOT.append(
    dict(
        kind="printed_frame",
        rect=[112.0, yb(67.5), 222.0, yb(77.8)],
        line_mm=0.3,
        corner_r=1.0,
        color=BINK,
        src="UU",
        note="frame round the three lines; a small frame of its own at the end of the last line",
    )
)
BOT.append(
    dict(kind="printed_icon", icon="approval marks in a row", rect=[111.0, yb(36.0), 140.0, yb(42.5)], color=BINK, src="UU")
)
BOT.append(
    dict(kind="printed_icon", icon="approval mark", rect=[333 - 168.8, yb(92.3), 333 - 163.0, yb(97.7)], color=BINK, src="UU")
)
P.extra["bottom_panel"] = dict(
    reads="from below with the rear edge up: x then falls to the right",
    coordinates="x and y as on the top, on the face of the bottom plate (z 1.9)",
    tol_mm=2.0,
    colour="light grey",
    smooth_field=[333 - 226.0, yb(11.5), 333 - 101.0, yb(103.5)],
    prints=BOT,
)

# ---- proof and words -----------------------------------------------------------------------------------------------------
P.gaps = [
    "Only two pictures have a solved camera (test error 0.13 mm on both); the Serato pictures and the photos of used units show other lights and could not be matched by the tool.",
    "Front wall: seen on both angled maker pictures, no straight-on picture; it only carries two white logos (blank zones on the ends and the front). Left and right end: only seen at an angle.",
    "Underside: one photo of a used unit shows the middle of the rear half (within 2 mm). The rest of the bottom plate comes from the exploded view of the DDJ-XP1: its foot, screw and notch places agree with that photo within 1.5 mm and its feet with the rear picture; that both plates are the same piece is likely, but no parts list of the DDJ-XP2 was found.",
    "Inside: no picture. The service manual pages of the DDJ-XP1 show circuit boards, rubber sheets, key holders and a steel plate; nothing of it was measured.",
    "Depth of the browse knob dish and of the ring round QUANTIZE: estimates from shaded angled pictures.",
    "Milky keys: their edge glows on the maker pictures; the width was read on the rear picture, where only the keys of the rear row show.",
    "Maker part numbers in the packet are those of the DDJ-XP1.",
]
P.brief = dict(
    summary="Flat black pad controller, 333 x 235 mm: 32 square milky pads in two fields, three gloss acrylic panels with small bevelled keys at the rear, a silver browse knob in a dish, a long touch strip with ten light bars at each side.",
    start_from="control_panel and the plates, then pads by row and the bevelled keys",
    new_shapes=["strip_tray", "touch_strip", "knob_dish", "key_bridge", "browse_knob"],
)
P.play = [
    "PAD MODE 1 to 4 (SHIFT: 5 to 8) choose what the 16 pads of a side do.",
    "4 BEAT LOOP starts a loop of 4 beats; 1/2X and 2X change its length; SHIFT: ACTIVE LOOP, IN, OUT.",
    "Browse knob: turn to move, press to change the list; LOAD puts the track on the deck, twice: INST. DOUBLES.",
    "SLIDE FX 1 to 3 choose an effect; a finger on the touch strip turns it on, its place sets the strength; HOLD keeps it on.",
    "SILENT CUE mutes the deck; BEAT SYNC; KEY LOCK (note with padlock); KEY - and +; tempo range.",
    "INT: internal mode of the deck; SHIFT and INT: deck 3 or 4.",
    "PARAMETER 1 and, with SHIFT, 2: options of the pad mode.",
]
for src, name in (("TOP", "flat"),):
    if os.path.exists(f"{P.raw}/work/{name}.json"):
        P.flat_file(src, f"work/{name}.json", note="straight-on maker picture, 10.8 px per mm")
for src, name in (("ANG", "ang"), ("ANG2", "ang2"), ("SHERO", "shero"), ("SANGLE", "sangle")):
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(src, f"work/cam-{name}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
