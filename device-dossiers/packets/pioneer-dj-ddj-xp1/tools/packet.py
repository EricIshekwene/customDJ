"""Pioneer DJ DDJ-XP1 (2017) packet. Body, openings and keys are those of the DDJ-XP2 (its drawing laid on this unit's own straight picture fits at every opening within 0.1 mm). Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-ddj-xp1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
XP2 = "https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-XP2/DDJ-XP2_DRI1634A_manual.pdf"
SAME = "sister unit DDJ-XP2, same body: the drawing fits this unit's own straight picture (TOP) at every opening within 0.1 mm, see overlays"
P.source(
    "M14",
    url=XP2,
    page=14,
    title="Operating instructions of the DDJ-XP2, p.14: the whole top from above (vector drawing). " + SAME,
    tag="drw",
    tol=0.15,
)
P.source("M15", url=XP2 + "#page=15", page=15, title="The same manual p.15: browser section, larger", tag="drw", tol=0.15)
P.source("M86", url=XP2 + "#page=86", page=86, title="The same manual p.86: size of the DDJ-XP2, 333 x 235 x 42 mm")
P.source(
    "DIAG",
    "manual/DDJ-XP1_Hardware_Diagram_en.pdf",
    page=1,
    title="Hardware diagram of the DDJ-XP1: numbered picture and table of functions",
)
P.source(
    "REV",
    url="https://www.digitaldjtips.com/reviews/pioneer-dj-ddj-xp1/",
    title="Magazine review with a table: size 332 x 236 x 43 mm, 1.5 kg",
)
for k, f, t in (
    ("TOP", "photo/pioneerdj_ddj-xp1_1.png", "Maker picture from straight above, 10.499 px per mm"),
    ("REAR", "photo/pioneerdj_ddj-xp1_2.png", "Maker picture, rear wall straight on, 10.48 px per mm, drawn without feet"),
    ("ANG", "photo/pioneerdj_ddj-xp1_3.png", "Maker picture, three-quarter view with the right end, 3501 px"),
    ("ANG2", "photo/pioneerdj_ddj-xp1_4.png", "Maker picture, high front view, 3513 px"),
    ("DTOP", "photo/diagram_DDJ-XP1_p1.jpg", "Straight-on picture of the hardware diagram: gloss of the rear panels"),
    (
        "CKEYS",
        "photo/microcms-assets_3B712524-7D3A-44D6-A58D-218F59D32C81.jpg",
        "Maker close-up: SILENT CUE, SLIP REVERSE, page key, mode key",
    ),
    ("CPAD", "photo/microcms-assets_77177596-83EF-4F8B-ADD0-AEC042E379FE.jpg", "Maker close-up: HOT CUE key and first pad"),
    ("CPAD4", "photo/microcms-assets_AF20BB09-694F-4796-8321-C4B19CA72E19.jpg", "Maker close-up: SAMPLER key and fourth pad"),
    (
        "CANG",
        "photo/microcms-assets_6499BF69-DED4-473E-9AFD-2D45DA984DCE.jpg",
        "Maker close-up at an angle: pads, knob, deck keys",
    ),
    (
        "RHAND",
        "photo/microcms-assets_CA604631-9CED-4B19-84E8-56CC29503C02.jpg",
        "Maker close-up at an angle: right end, touch strip, HOLD",
    ),
    (
        "RSTAND",
        "photo/microcms-assets_FF18A173-37D5-42BE-A358-255B4EB4411C.jpg",
        "Real unit on its stand from the right: end wall and front wall",
    ),
    ("RFRONT", "photo/microcms-assets_58BDC6DD-655D-4290-A2F6-F6BFF893AE29.jpg", "Real unit on its stand from the front"),
    ("STAND", "photo/djworx_DDJ-XP1-STAND-DDJ-XP1-FRONT-1.jpg", "Maker picture: unit on its stand (sold separately)"),
    ("UCLOSE", "photo/audiofanzine_pioneer-ddj-xp1-6860850.jpg", "Owner's photo from above, off, sharp: milky keys and pads"),
    ("UTOP", "photo/audiofanzine_pioneer-ddj-xp1-6846455.jpg", "Owner's photo from above, off"),
    ("UANG", "photo/audiofanzine_pioneer-ddj-xp1-6736502.jpg", "Owner's photo from above with the whole outline, off"),
    ("UREAR", "photo/audiofanzine_pioneer-ddj-xp1-6736503.jpg", "Owner's photo of the rear wall"),
    ("UOFF", "photo/marktplaats_15445f78-ab55-4736-9100-1afe3065d977.jpg", "Used unit from above, off"),
):
    P.source(k, f, title=t, **(dict(tag="photo", tol=0.2) if k in ("TOP", "REAR") else {}))
P.source("X1", "service/DDJ-XP1.pdf", page=3, title="Service manual of the DDJ-XP1, p.33: exploded view; p.34: parts list")
P.source(
    "UU",
    url="https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/b9a382be-a727-42cc-9586-b4f126796522?rule=ecg_mp_eps$_87.jpg",
    title="Used DDJ-XP2 from below: the plate with the same foot, screw and notch places as in the exploded view of the DDJ-XP1",
)
T = P.drawing("work/xp2-p14.json", "M14")

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(
    333,
    "M86",
    "size of the DDJ-XP2; this unit has the same outline (proportion of the straight picture 1.4177 against 333 : 235 = 1.4170); a review gives 332 x 236",
), pub(235, "M86", "as the width")
R = lambda v, how, tol=0.1: photo(v, "REAR", how, tol)  # heights above the desk and places on the rear wall
H, FOOT = R(28.9, "top face of the acrylic panels; the rim of the case beside them ends at 28.75"), R(
    1.9, "lower edge of the case"
)
RIM = 0.15  # the acrylic stands this much above the moulded top face
BLACK, WHITE, TAG, INK = "#242425", "#e6e6e4", "#a5a19f", "#1c1c1d"
SILVER = "#b9b9b6"
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-XP1",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="pad controller",
    decks=4,
    mixer_channels=0,
    year_released=pub(2017, "REV", "announced in September 2017"),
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
        width_mm=pub(332, "REV"),
        depth_mm=pub(236, "REV"),
        height_mm=pub(43, "REV", "desk to the top of the browse knob"),
        weight_kg=pub(1.5, "REV"),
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
        note="x of the outer and the middle foot from the straight rear picture; y from the exploded view; the rear maker picture is drawn without feet, so x and height come from the rear picture of the DDJ-XP2, whose plate has the same foot and screw places",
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
        material='acrylic (service manual: "Acrylic Panels")',
        finish="smooth, gloss, black",
        color="#161617",
        src="TOP",
    ),
    dict(part="pads", material="silicone rubber (est)", finish="milky, satin", color="#d8d8d2", src="UTOP"),
]
P.specs = dict(power="USB bus, DC 5 V 500 mA", weight_kg=1.5, pads="32, lit in every colour", strips=2, software="rekordbox dj")
P.io = [dict(panel="rear", what="USB type B", count=1), dict(panel="rear", what="security slot", count=1)]
P.check("case to the top of the knob on the rear picture (39.98) with the feet of 1.9", 41.88, 42, "M86", 1.0)
P.check("depth of the straight-on picture at a width of 333 (3496 x 2466 px)", 234.9, 235, "M86", 0.5)
P.check(
    "width of the rear picture (3490 px) against the straight-on picture (3496 px), at 10.49 px per mm", 332.7, 333, "REAR", 0.5
)
P.check("proportion of the straight-on picture x 235 against the width in the review", 333.2, 332, "REV", 1.5)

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
        "Large white software logo on the left of the front wall and of the rear wall, maker logo on both ends: places kept as blank zones.",
    ],
    refs=[
        ("REAR", "rear wall, both ends of the outline, every height"),
        ("TOP", "outline from above"),
        ("ANG", "front and right end"),
        ("RHAND", "right end close"),
        ("RSTAND", "right end of a real unit"),
        ("UTOP", "real unit from above"),
        ("X1", "the piece from inside, number 33"),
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
        "stuck on with double-sided tape over its whole face",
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
        "stuck on with double-sided tape over its whole face",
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
            ("X1", "numbers 24 to 26 and 33"),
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
        ("X1", "the plate, number 34"),
        ("UU", "middle of the same plate on a used DDJ-XP2"),
        ("REAR", "slope at both ends, feet"),
    ],
    build=["Plate with sloped short edges.", "Cut recesses, holes, notch.", "Print seen from below."],
    unknown=["no photo of the underside of this unit"],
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
    maker_part="DEC3759",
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
    maker_part="DEC3778",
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
    maker_part="BPZ30P120FTB",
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
    "#599af8",
    "light grey, dark figure",
    refs=[("UCLOSE", "milky keys, off"), ("ANG", "lit")],
    part="DAC3328, DAC3329, DAC3330",
    detail=["Dark figure on a milky key that lights blue."],
)
key(
    "key_long",
    "4 BEAT LOOP / EXIT key",
    "F17",
    33.1,
    8.7,
    KB,
    "satin",
    "#eb9200",
    DEAD,
    "only the letters",
    refs=[("ANG2", "bevel"), ("UCLOSE", "off")],
    part="DAC3334",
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
    part="DAC3339",
    detail=["White printed word, no light."],
)
key(
    "key_loop",
    "LOOP IN 1/2X and OUT 2X key",
    "F21",
    14.1,
    8.7,
    KB,
    "satin",
    "#eb9200",
    DEAD,
    "only the letters",
    refs=[("ANG2", "bevel"), ("UCLOSE", "off")],
    part="DAC3335 (two keys in one piece)",
)
key(
    "key_page",
    "PAGE key",
    "F70",
    14.1,
    8.7,
    KB,
    "satin",
    refs=[("ANG2", "bevel"), ("UCLOSE", "white triangle"), ("CKEYS", "close")],
    part="DAC3332 (two keys in one piece)",
    detail=["White printed triangle, no light."],
)
key(
    "key_slip",
    "SLIP REVERSE key",
    "F74",
    14.1,
    8.7,
    KB,
    "satin",
    refs=[("CKEYS", "close"), ("UCLOSE", "white words")],
    part="DAC3337",
    detail=["White printed words, no light."],
)
key(
    "key_tempo",
    "MASTER TEMPO key",
    "F95",
    14.1,
    8.7,
    KB,
    "satin",
    "#c90312",
    DEAD,
    "only the letters",
    refs=[("UCLOSE", "off"), ("ANG2", "bevel")],
    part="DAC3340 (one piece with BEAT SYNC)",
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
    part="DAC3340 (one piece with MASTER TEMPO)",
)
key(
    "key_semitone",
    "SEMITONE - and + key",
    "F104",
    14.1,
    8.7,
    KB,
    "satin",
    "#c20513",
    DEAD,
    "only the sign",
    refs=[("CKEYS", "close"), ("ANG2", "bevel")],
    part="DAC3342 (two keys in one piece)",
)
key(
    "key_silent",
    "SILENT CUE key",
    "F76",
    14.1,
    8.7,
    KW,
    "milky, satin",
    "#ff5965",
    "light grey, dark letters",
    refs=[("CKEYS", "close"), ("UCLOSE", "off")],
    part="DAC3338",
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
    part="DAC3345",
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
    "#a18af5",
    "light grey, dark letters",
    refs=[("CPAD", "close"), ("CPAD4", "close"), ("UCLOSE", "off")],
    part="DAC3333 (four different words)",
    detail=["All modes light purple on the maker pictures."],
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
    refs=[("ANG", "close to the strip"), ("UTOP", "off")],
    part="DAC3331",
)
P.part(
    "key_int",
    "INT key, round",
    "button",
    dict(dia=R(8.1, "x 143.5 to 151.5 at the panel", 0.2), h=R(1.35, "top of the dome at z 30.25", 0.1)),
    dims=dict(opening_dia=T["F167"].dia, top_dia=T["F168"].dia),
    look=dict(type="button", style="dome", light="#fda941"),
    light=dict(colour="#fda941", where="whole key", off="light grey, dark letters"),
    maker_part="DAC3344",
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
    maker_part="DAC3336",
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
        ("CANG", "close"),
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
    maker_part="DEB2059 (8 pads)",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber pad over a contact sheet", 0.4)),
    detail=["Eight pads hang together in one mat under the panel; two mats per side.", "Brightest in the middle when lit."],
    refs=[
        ("M14", "opening and flat top"),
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
    refs=[("M14", "outline and floor"), ("TOP", "shaded walls"), ("ANG", "depth")],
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
    material='printed sheet ("Sheet" DEC3756) over a touch board',
    colour="#2b2b2c",
    finish="coarse sparkling grain, dark grey",
    maker_part="DEC3756",
    refs=[
        ("M14", "strip and its bars"),
        ("TOP", "grain and light"),
        ("RHAND", "grain and light"),
        ("UTOP", "bars off"),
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
    maker_part="DAA1384",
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
    refs=[("REAR", "socket straight on"), ("UREAR", "real unit"), ("M14", "place and words")],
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
    refs=[("REAR", "straight on"), ("UREAR", "real unit"), ("M14", "place")],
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

COL = [["#7ad4fc", "#91f29b", "#cac9f3", "#9fecfb"], ["#a0ecfb", "#beb3f8", "#bbfafb", "#7289fd"]] * 2
MODES, SECOND = ("HOT CUE", "PAD FX 1", "BEAT JUMP", "SAMPLER"), ("KEYBOARD", "PAD FX 2", "BEAT LOOP", "KEY SHIFT")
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
        )
    P.put(
        "key_long",
        f"{S}.beat_loop",
        T[d["beat"]],
        S,
        "4 beat loop / exit",
        cap_text="4 BEAT LOOP / EXIT",
        group_label="LOOP",
        sublabel="ACTIVE LOOP",
    )
    P.put(
        "key_loop",
        f"{S}.loop_half",
        T[d["half"]],
        S,
        "Loop in, half",
        cap_text="IN 1/2X",
        group_label="LOOP",
        sublabel="RETRIGGER",
    )
    P.put(
        "key_loop",
        f"{S}.loop_double",
        T[d["dbl"]],
        S,
        "Loop out, double",
        cap_text="OUT 2X",
        group_label="LOOP",
        sublabel="RELOOP",
    )
    q = T[d["quant"]]
    P.place("quantize_ring", f"{S}.quantize_ring", q.x, q.y, H - 1.3)
    P.put("key_quantize", f"{S}.quantize", q, S, "Quantize", label="QUANTIZE")
    P.put("key_slip", f"{S}.slip_reverse", T[d["tempo"]], S, "Slip reverse", cap_text="SLIP REVERSE")
    P.put("key_tempo", f"{S}.master_tempo", T[d["lock"]], S, "Master tempo", cap_text="MASTER TEMPO")
    P.put("key_sync", f"{S}.beat_sync", T[d["sync"]], S, "Beat sync", cap_text="BEAT SYNC")
    P.put("key_load", f"{S}.load", T[d["load"]], S, f"Load to deck {n}", cap_text="LOAD", label="INST. DOUBLES", sublabel="►►|")
    P.put(
        "key_page",
        f"{S}.page_back",
        T[d["pdn"]],
        S,
        "Page back",
        cap_icon="triangle left",
        group_label="PAGE",
        sublabel="SAMPLER BANK",
    )
    P.put(
        "key_page",
        f"{S}.page_on",
        T[d["pup"]],
        S,
        "Page on",
        cap_icon="triangle right",
        group_label="PAGE",
        sublabel="SAMPLER BANK",
    )
    P.put("key_silent", f"{S}.silent_cue", T[d["silent"]], S, "Silent cue", cap_text="SILENT CUE")
    P.put(
        "key_semitone",
        f"{S}.semitone_minus",
        T[d["minus"]],
        S,
        "Semitone down",
        cap_icon="minus",
        group_label="SEMITONE",
        sublabel="KEY SYNC",
    )
    P.put(
        "key_semitone",
        f"{S}.semitone_plus",
        T[d["plus"]],
        S,
        "Semitone up",
        cap_icon="plus",
        group_label="SEMITONE",
        sublabel="KEY RESET",
    )
    P.put("key_int", f"browser.int_{n}", T[d["intk"]], "browser", f"INT, deck {n}", cap_text="INT", sublabel=f"DECK {n + 2}")
    for a, b, i in ((d["half"], d["dbl"], "loop"), (d["pdn"], d["pup"], "page"), (d["minus"], d["plus"], "semitone")):
        P.place("key_bridge", f"{S}.{i}_bridge", (T[a].x + T[b].x) / 2, T[a].y, H - 1.2)
    for i, f in enumerate(d["mode"]):
        P.put(
            "key_mode",
            f"{S}.pad_mode{i + 1}",
            T[f],
            S,
            f"Pad mode {MODES[i].lower()}",
            cap_text=MODES[i],
            sublabel=SECOND[i],
            z_base=H - RIM,
            photo_color="#a18af5",
            light="#a18af5",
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
            )
    P.put("key_hold", f"{S}.hold", T[d["hold"]], S, "Hold", cap_text="HOLD", z_base=H - RIM)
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
        **(dict(rot_deg=180, note="the same sheet turned half round: bars on the left") if n == 2 else {}),
    )
P.place("knob_dish", "browser.knob_dish", T["F251"].x, T["F251"].y, H - 3.0)
P.put("browse_knob", "browser.browse", T["F251"], "browser", "Browse, turn and push")
P.put("key_shift", "browser.shift", T["F108"], "browser", "Shift", cap_text="SHIFT")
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


TX = lambda *v: [round(float(q), 2) for q in v]


def ink(txt, box, dx, **k):
    x0, y0, x1, y1 = box
    P.text(txt, TX(x0 + dx, y0, x1 + dx, y1), "TOP", color=k.pop("color", WHITE), **k)


AMB, RED, GREY = "#eb9200", "#c90312", "#a9a9a9"
for s, o in (("left", 0), ("right", 1)):
    S, d, L = f"deck_{s}", DECK[s], DECK["left"]
    pick = lambda a, b: b if o else a
    sh = lambda q: float(T[d[q]].x) - float(
        T[L[q]].x
    )  # the right deck repeats the left one; checked on 20 words of the right deck, 0.1 mm
    cl, cq, cs, cm = sh("beat"), sh("quant"), sh("load"), float(T[d["mode"][0]].x) - float(T[L["mode"][0]].x)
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
    P.text(f"SLIDE FX {o + 1}", pick([7.74, 7.26, 24.69, 9.83], [307.9, 7.26, 325.24, 9.83]), "TOP", color=WHITE)
    ink("LOOP", (48.29, 8.76, 57.52, 11.33), cl)
    ink("QUANTIZE", (76.38, 8.76, 93.43, 11.43), cq)
    ink("INST. DOUBLES", (107.95, 10.05, 128.34, 12.05), cs, color=GREY)
    P.print(
        "printed_dots",
        TX(104.4 + cs, 10.7, 106.6 + cs, 11.4),
        "TOP",
        points=[[round(104.76 + cs, 2), 11.05], [round(106.28 + cs, 2), 11.05]],
        dot_mm=0.48,
        color=GREY,
        note="press twice",
    )
    ink("ACTIVE LOOP", (44.19, 26.5, 62.19, 28.4), cl, color=INK)
    ink("RETRIGGER", (37.75, 49.0, 49.38, 50.9), cl, color=INK)
    ink("RELOOP", (56.86, 49.0, 67.91, 50.9), cl, color=INK)
    x0 = round(114.71 + cs, 2)
    tri(x0, 26.5, x0 + 2.05, 28.3, False, INK)
    tri(x0 + 2.05, 26.5, x0 + 4.1, 28.3, False, INK)
    P.print(
        "printed_line",
        TX(x0 + 4.15, 26.5, x0 + 4.48, 28.3),
        "TOP",
        points=[TX(x0 + 4.3, 26.5), TX(x0 + 4.3, 28.3)],
        line_mm=0.33,
        color=INK,
    )
    lx = round(52.9 + cl, 2)
    P.print(
        "printed_line",
        TX(lx - 0.15, 30.43, lx + 0.15, 35.48),
        "TOP",
        points=[[lx, 30.43], [lx, 35.48]],
        line_mm=0.29,
        color=GREY,
        note="joins LOOP and its two keys",
    )
    q = T[pick("F393", "F394")]
    P.print(
        "printed_line",
        q.rect,
        "M14",
        points=[TX(q.rect[0], 19.95), TX(q.rect[2], 19.95)],
        line_mm=0.29,
        color=WHITE,
        note="between LOAD and the browse knob",
    )
    ink("PAGE", (48.48, 54.95, 57.33, 57.52), cl)
    ink("SEMITONE", (108.1, 54.95, 125.72, 57.52), cs)
    ink("SAMPLER BANK", (42.07, 71.5, 63.69, 73.3), cl, color=INK)
    tri(*TX(37.95 + cl, 71.6, 39.95 + cl, 73.12), True, INK)
    tri(*TX(66.05 + cl, 71.6, 67.95 + cl, 73.12), False, INK)
    ink("KEY SYNC", (102.24, 71.5, 112.62, 73.4), cs, color=INK)
    ink("KEY RESET", (120.67, 71.5, 132.1, 73.4), cs, color=INK)
    P.text(f"DECK {o + 3}", pick([142.67, 71.5, 152.29, 73.4], [180.67, 71.5, 190.45, 73.4]), "TOP", color=INK)
    for w, bx in zip(
        SECOND,
        (
            (42.95, 91.09, 58.0, 93.19),
            (76.48, 91.19, 88.38, 93.09),
            (106.81, 91.09, 122.33, 93.19),
            (139.43, 91.09, 153.53, 93.19),
        ),
    ):
        ink(w, bx, cm, color=INK)
    P.text("FX LEVEL", pick([8.05, 90.9, 23.95, 93.4], [308.71, 90.9, 324.33, 93.4]), "TOP", color=WHITE)
    # words and signs on the keys
    ink("4 BEAT LOOP / EXIT", (39.88, 18.16, 65.98, 20.73), cl, color=AMB, on=f"{S}.beat_loop")
    ink("LOAD", (112.71, 18.16, 121.76, 20.73), cs, on=f"{S}.load")
    ink("IN", (42.14, 39.26, 44.81, 41.45), cl, color=AMB, on=f"{S}.loop_half")
    ink("1/2X", (40.24, 42.39, 46.72, 44.67), cl, color=AMB, on=f"{S}.loop_half")
    ink("OUT", (59.38, 39.26, 65.57, 41.55), cl, color=AMB, on=f"{S}.loop_double")
    ink("2X", (60.52, 42.39, 64.33, 44.67), cl, color=AMB, on=f"{S}.loop_double")
    ink("SLIP", (82.52, 39.17, 87.57, 41.55), cq, on=f"{S}.slip_reverse")
    ink("REVERSE", (79.52, 42.29, 90.29, 44.67), cq, on=f"{S}.slip_reverse")
    ink("MASTER", (102.52, 39.17, 112.33, 41.55), cs, color=RED, on=f"{S}.master_tempo")
    ink("TEMPO", (103.29, 42.29, 111.57, 44.67), cs, color=RED, on=f"{S}.master_tempo")
    ink("BEAT", (122.6, 39.26, 130.41, 41.45), cs, on=f"{S}.beat_sync")
    ink("SYNC", (122.21, 42.29, 130.6, 44.67), cs, on=f"{S}.beat_sync")
    ink("SILENT", (79.64, 61.76, 90.22, 64.05), cq, color="#292b2b", on=f"{S}.silent_cue")
    ink("CUE", (81.83, 64.88, 88.02, 67.16), cq, color="#292b2b", on=f"{S}.silent_cue")
    P.text(
        "INT", pick([145.01, 63.2, 150.28, 65.7], [183.05, 63.2, 188.32, 65.7]), "TOP", color="#2b2620", on=f"browser.int_{o + 1}"
    )
    tri(*TX(41.71 + cl, 63.24, 44.86 + cl, 65.71), True, WHITE, on=f"{S}.page_back")
    tri(*TX(61.02 + cl, 63.14, 64.07 + cl, 65.62), False, WHITE, on=f"{S}.page_on")
    a, b = round(105.9 + cs, 2), round(124.9 + cs, 2)
    P.print(
        "printed_line",
        TX(a, 64.1, a + 2.96, 64.67),
        "TOP",
        points=[[a, 64.39], TX(a + 2.96, 64.39)],
        line_mm=0.57,
        color=RED,
        on=f"{S}.semitone_minus",
    )
    P.print(
        "printed_line",
        TX(b, 64.1, b + 3.05, 64.67),
        "TOP",
        points=[[b, 64.39], TX(b + 3.05, 64.39)],
        line_mm=0.57,
        color=RED,
        on=f"{S}.semitone_plus",
    )
    P.print(
        "printed_line",
        TX(b + 1.24, 62.95, b + 1.81, 65.91),
        "TOP",
        points=[TX(b + 1.525, 62.95), TX(b + 1.525, 65.91)],
        line_mm=0.57,
        color=RED,
        on=f"{S}.semitone_plus",
    )
    for i, (w, bx) in enumerate(
        zip(
            MODES,
            (
                (42.95, 84.08, 57.91, 86.65),
                (75.33, 84.17, 89.43, 86.65),
                (104.95, 84.17, 124.29, 86.65),
                (138.24, 84.08, 154.53, 86.65),
            ),
        )
    ):
        ink(w, bx, cm, color="#1d1d1c", on=f"{S}.pad_mode{i + 1}")
    for i, bx in enumerate(((15.0, 17.86, 16.33, 21.1), (14.9, 40.26, 17.1, 43.5), (14.81, 62.86, 17.0, 66.1))):
        ink(str(i + 1), bx, pick(0, 300.81), color="#2b2b2b", on=f"{S}.slide_fx{i + 1}")
    ink("HOLD", (11.43, 216.88, 20.67, 219.45), pick(0, 300.9), color="#313131", on=f"{S}.hold")
P.print(
    "printed_box", T["F211"].rect, "M14", color="#e6e6e4", corner_r=0.2, on="browser.shift", note="white field on the SHIFT key"
)
say("SHIFT", 161.71, 63.11, 171.41, 65.69, color=INK, on="browser.shift")
P.brand([148.1, 36.3, 185.4, 41.8], "TOP", "maker logo under the browse knob")
P.text("DJ CONTROLLER", [155.29, 45.24, 177.95, 47.33], "TOP", color=WHITE)
P.brand([156.4, 49.1, 176.4, 52.9], "TOP", "product name: write the neutral name of your model here")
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
P.brand([239.4, 7.6, 319.2, 21.2], "REAR", "software logo, white, rear wall", face="rear")
P.brand([14.5, 8.0, 95.0, 22.5], "ANG", "software logo, light grey, front wall", face="front")
P.brand([77.0, 10.0, 157.5, 23.0], "ANG", "maker logo in light grey letters on the right end (y, z)", face="right")
P.brand([77.0, 10.0, 157.5, 23.0], "RSTAND", "maker logo on the left end, taken as on the right one", face="left")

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
    note="read on a used DDJ-XP2; no picture of the underside of a DDJ-XP1 was found, its own words may differ",
    reads="from below with the rear edge up: x then falls to the right",
    coordinates="x and y as on the top, on the face of the bottom plate (z 1.9)",
    tol_mm=2.0,
    colour="light grey",
    smooth_field=[333 - 226.0, yb(11.5), 333 - 101.0, yb(103.5)],
    prints=BOT,
)

# ---- proof and words -----------------------------------------------------------------------------------------------------
P.gaps = [
    "No manual: the maker's address of DRI1498A answers 404 and the shop copy shows a bot check. The openings come from the drawing in the manual of the DDJ-XP2, which fits the straight maker picture of this unit at every opening within 0.1 mm; words and signs were read on this unit's own picture.",
    "Size: the maker's own figure was not found. A review gives 332 x 236 x 43 mm; the straight picture has the proportion of 333 x 235, the size of the DDJ-XP2, and that is used.",
    "Feet: the rear maker picture is drawn without them; height 1.9 and x places come from the DDJ-XP2, y from the exploded view of this unit.",
    "Bottom picture: looked for on two second-hand sites, a magazine and the owners' photos, none found. The plate comes from the exploded view of this unit; print and label from one photo of a used DDJ-XP2 (within 2 mm), the words may differ.",
    "Front wall: seen on both angled maker pictures, no straight-on picture; it only carries one white logo (blank zone). Left end: not seen on a sharp picture, taken as the right one.",
    "Inside: the exploded view shows circuit boards, rubber sheets, key holders and a steel plate; nothing of it was measured.",
    "Two pictures have a solved camera (test error 0.1 mm on the three-quarter view). The owners' photos are taken nearly from above and give no heights. No spare part picture: the shop page that lists single pieces turns our tool away.",
    "Depth of the browse knob dish and of the ring round QUANTIZE: estimates from shaded angled pictures.",
]
P.brief = dict(
    summary="Flat black pad controller, 333 x 235 mm: 32 square milky pads in two fields, three gloss acrylic panels with small bevelled keys at the rear, a silver browse knob in a dish, a long touch strip with ten light bars at each side.",
    start_from="control_panel and the plates, then pads by row and the bevelled keys",
    new_shapes=["strip_tray", "touch_strip", "knob_dish", "key_bridge", "browse_knob"],
)
P.play = [
    "HOT CUE, PAD FX 1, BEAT JUMP, SAMPLER (SHIFT: KEYBOARD, PAD FX 2, BEAT LOOP, KEY SHIFT) choose what the 16 pads of a side do.",
    "4 BEAT LOOP / EXIT starts a loop of 4 beats and leaves it; IN and OUT set a loop by hand, then halve and double it; SHIFT: ACTIVE LOOP, RETRIGGER, RELOOP.",
    "Browse knob: turn to move, press to change the list; LOAD puts the track on the deck, twice: INST. DOUBLES.",
    "SLIDE FX 1 to 3 choose an effect; a finger on the touch strip turns it on, its place sets the strength; HOLD keeps it on.",
    "SILENT CUE mutes the deck; BEAT SYNC; MASTER TEMPO; SLIP REVERSE; SEMITONE - and + shift the key, with SHIFT: KEY SYNC, KEY RESET.",
    "INT: internal mode of the deck; SHIFT and INT: deck 3 or 4.",
    "PAGE turns the page of the pad mode; with SHIFT it changes the sampler bank.",
]
for src, name in (("TOP", "flat"),):
    if os.path.exists(f"{P.raw}/work/{name}.json"):
        P.flat_file(src, f"work/{name}.json", note="straight-on maker picture, 10.5 px per mm")
for src, name in (("ANG", "ang"), ("ANG2", "ang2"), ("SHERO", "shero"), ("SANGLE", "sangle")):
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(src, f"work/cam-{name}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
