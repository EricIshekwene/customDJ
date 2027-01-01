"""Mixars STA packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "mixars-sta"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
G = "manual/LTA-STA-User-Guide-EN-FR-D-IT-ES.pdf"
P.source("G1", G, page=1, title="User guide p.1 (cover): true-to-scale top view of the STA, 2.50 px per mm", tag="drw", tol=0.15)
P.source(
    "G4",
    G,
    page=4,
    title="User guide p.4 (EN 3): true-to-scale top view of the STA and rear view of both units, 2.10 px per mm",
    tag="drw",
    tol=0.2,
)
P.source(
    "G5",
    G,
    page=5,
    title="User guide p.5 (EN 4): true-to-scale side view from the right, 11.81 px per mm; one drawing for LTA and STA, checked on photos of the STA",
    tag="drw",
    tol=0.1,
)
P.source("G3", G, page=3, title="User guide p.3: list of the supplied parts, specifications, controls")
P.source(
    "TECH",
    "manual/401377_specs.pdf",
    page=2,
    title="Maker data sheet of the STA: platter 332 mm, effective length 230 mm, overhang 15 mm",
)
P.source(
    "TOPS",
    "prosoundgear_1-Mixars-STA-S-Shaped-Arm-High-Torque-Turntable-Odyssey-FR1200E-2-RCA-579.99.png",
    title="Shop picture, STA straight from above, 1.45 px per mm",
)
P.source("S07", "bonedo_Mixars_STA_07.jpg", title="Review photo (bonedo) of the STA, whole unit, arm in its rest, 2844 px")
P.source("S08", "bonedo_Mixars_STA_08.jpg", title="Review photo (bonedo) of the STA with record and one-piece cartridge, 2523 px")
P.source("S14", "bonedo_Mixars_STA_14.jpg", title="Review photo (bonedo) of the STA, S-shaped arm close up, 3320 px")
P.source("S06", "bonedo_Mixars_STA_06.jpg", title="Review photo (bonedo) of the STA, platter off, supplied parts, 3076 px")
P.source(
    "HERO",
    "mixars_STA_prospettiva_1280x980.png",
    title="Maker picture of the STA, three-quarter view, target light fitted, 1280 px",
)
P.source("FRONTR", "mixars_STA_front_right_1280x768.png", title="Maker picture of the STA from the front right, 1280 px")
P.source("MREAR", "mixars_STA_rear_1280x768.png", title="Maker picture of the STA straight from the rear, 1280 px")
P.source("ARMP", "mixars_STA.jpg", title="Maker close-up of the STA arm on a record")
P.source("DJS", "dj-solutions_preview-9.jpg", title="Shop picture of the STA with its headshell")
P.source("AF", "audiofanzine_mixars-sta-252599.png", title="Picture of the STA without mat, weight and headshell")
P.source("L07", "bonedo_Mixars_LTA_07.jpg", title="Review photo (bonedo), sister LTA with the platter off, 3033 px")
P.source(
    "L08", "bonedo_Mixars_LTA_08.jpg", title="Review photo (bonedo), whole sister LTA, 2744 px; same case, controls and platter"
)
P.source("L09", "bonedo_Mixars_LTA_09.jpg", title="Review photo (bonedo), whole sister LTA with a record, 2989 px")
P.source(
    "L12",
    "bonedo_Mixars_LTA_12.jpg",
    title="Review photo (bonedo), front right corner of the sister LTA, 3138 px; same case and controls",
)
P.source(
    "L13",
    "bonedo_Mixars_LTA_13.jpg",
    title="Review photo (bonedo), arm of the sister LTA, 3223 px; same arm base, bearing and weight",
)
P.source(
    "L14",
    "bonedo_Mixars_LTA_14.jpg",
    title="Review photo (bonedo), front left corner of the sister LTA, 3018 px; same case and controls",
)
P.source("L15", "bonedo_Mixars_LTA_15.jpg", title="Review photo (bonedo), rear of the sister LTA, 3252 px; same rear wall")
P.source("REV", url="https://www.bonedo.de/artikel/mixars-lta-und-sta-test/", title="Review of LTA and STA (bonedo)", kind="page")
P.source("PAGE", url="https://mixars.com/product/sta/", title="Maker product page", kind="page")
SAME = {"S07", "S08", "S14", "S06", "HERO", "MREAR", "TOPS", "FRONTR", "ARMP", "DJS", "AF"}
_part = P.part


def part(
    id, *a, **k
):  # every shape that the side view or the sister unit gives was looked up on a picture of the STA; name that picture too
    if not SAME & {x[0] for x in k["refs"]}:
        k["refs"].append(
            ("MREAR", "the same piece on the STA")
            if any(x[0] == "L15" for x in k["refs"]) and "foot" not in id
            else ("S07", "the same piece on the STA")
        )
    return _part(id, *a, **k)


P.part = part
s5 = lambda v, how=None, tol=0.1: drw(v, "G5", how, tol)
t1 = lambda v, how=None, tol=0.15: drw(v, "G1", how, tol)
r4 = lambda v, how=None, tol=0.3: drw(v, "G4", how, tol)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D, H = (
    pub(450, "G3"),
    t1(352.2, "case without the hinge holders, scale from the width; the side view gives 352.0, the picture from above 351.9"),
    s5(87.0, "top face"),
)
MX, MY = float(W) / 2, float(D) / 2
CX, CY, PX, PY = (
    t1(180.18, "five platter circles", 0.1),
    t1(176.27, "five platter circles", 0.1),
    t1(377.42, "circles of pivot and height ring", 0.1),
    t1(91.41, "circles of pivot and height ring", 0.1),
)
AZ, REST, OFFS = (
    -0.6,
    7.4,
    27.8,
)  # arm height on the photographed units against the side view; arm turned into its rest; angle of the shell in the drawing
FEET = [("rl", 38.0, 38.0), ("rr", 412.0, 38.0), ("fl", 38.0, 314.0), ("fr", 412.0, 314.0)]
P.identity = dict(
    brand="Mixars",
    model="STA",
    maker="Mixars (dB-J Technologies)",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2016, "REV", "review of September 2016"),
    status="discontinued",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    s5(18.7, "under the round blocks that carry the feet"),
    corner_r=t1(2.0, "outer corners", 0.5),
    published=dict(
        width_mm=W,
        depth_mm=pub(353, "G3", "over the hinge holders; the drawing gives 353.2"),
        height_mm=pub(144.6, "G3", "arm lift at its lowest"),
        weight_kg=pub(10, "G3"),
    ),
    measured=dict(
        case_bottom_above_desk_mm=s5(29.5),
        overall_height_mm=photo(
            145.3,
            "MREAR+S07+S08",
            "pivot screw; drawn 145.9, rear picture 0.7 less, review photos 0.4 less; the height ring lifts the arm by up to 6 mm",
            0.8,
        ),
        depth_with_hinge_holders_mm=s5(353.2),
    ),
    feet=dict(
        count=4,
        dia_mm=68.0,
        centres_mm=[dict(x=a, y=b) for _, a, b in FEET],
        diameter_mm=68.0,
        shape="wide ring on a short neck with a rubber pad",
    ),
    engine=dict(
        body_color="#121213",
        face_color="#131314",
        top_color="#161617",
        legend_color="#e6e6e6",
        legend_dim_color="#b5b5b5",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(part="top case", material="die-cast metal or ABS (est)", finish="matt black paint", color="#161617", src="L14"),
    dict(part="lower case", material="moulded resin (est)", finish="matt black, very fine grain", color="#1b1b1c", src="L15"),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright turned edges, black strobe band with bright raised dots",
        color="#bcbcbe",
        src="L12",
    ),
]
P.specs = dict(
    drive="direct drive, 16 poles, 3 phases",
    speeds="33 1/3, 45 rpm",
    tempo_range_pct="+-8, 16, 50",
    starting_torque="more than 4.5 kgf cm",
    platter_mm=332,
    tonearm="static balance, S-shaped",
    effective_length_mm=230,
    overhang_mm=15,
    cartridge_weight_g="13 to 18 with the shell",
    outputs="2 x RCA, first one phono or line",
    weight_kg=10,
)
P.io = [
    dict(panel="rear", what="RCA pair LINE OUT 1 (phono or line)", count=1),
    dict(panel="rear", what="PH/LN switch", count=1),
    dict(panel="rear", what="RCA pair LINE OUT 2", count=1),
    dict(panel="rear", what="AC inlet, 3 pins", count=1),
    dict(panel="rear", what="voltage switch 230 V / 115 V", count=1),
]
P.check("case depth: top view against side view", 352.2, 352.0, "G5", 0.2)
P.check("case depth in the picture from above, scale from the width", 351.9, 352.2, "TOPS", 0.3)
P.check("depth over the hinge holders", 353.2, 353, "G3", 0.2)
P.check("platter diameter in the top view, scale from the case width", 331.6, 332, "G3", 0.1)
P.check("foot diameter against the review", 68.0, 68, "REV", 0.5)
P.check(
    "pivot to spindle against effective length less overhang (230 - 15)",
    math.hypot(float(PX) - float(CX), float(PY) - float(CY)),
    215.0,
    "TECH",
    0.1,
)
P.check("overall height on the photos against the published one (the arm height can be set by 6 mm)", 145.3, 144.6, "G3", 1.0)
P.check(
    "height of the case and its feet on photos of the STA against the side view: ring of the front feet", 87.3, 87.0, "S07", 0.4
)
P.check("S tube: thickness in the top view against the side view", 9.51, 9.5, "G5", 0.05)
P.check("strobe dots for 0 %: 33 1/3 rpm in 100 Hz light", 180, 100 * 60 / 33.3333, "G1", 0.1)

# ---- case ----------------------------------------------------------------------------------------------------------------
P.part(
    "top_case",
    "Lid, side walls",
    "chassis",
    dict(w=W, d=D, h=s5(15.0, "from 72.0 to 87.0")),
    dims=dict(
        corner_r=t1(2.0, tol=0.5),
        edge_bevel_run=s5(1.05),
        edge_bevel_rise=s5(1.0),
        wall_lean_mm=s5(0.3, "the wall is 0.3 narrower on each side at the top"),
        wall=est(3.0, "usual wall", 1),
    ),
    profile=dict(
        kind="solids",
        base="72.0 above the desk",
        solids=[
            dict(inset=[[0, 0], [0.3, 14.0], [1.35, 15.0]], w=450, d=352, r=2.0),
            dict(box=[444.0, 346.0, 14.0], r=1.0, at=[0, 0, -1.0], cut=True),
            dict(box=[447.3, 349.3, 3.0], r=0.8, at=[0, 0, 13.0], cut=True),
        ],
        c="drw",
        src="G5",
        tol=0.1,
    ),
    look=dict(type="chassis"),
    material="die-cast metal or ABS (est)",
    colour="#161617",
    finish="matt black paint, thin bright bevel round the top",
    detail=[
        "A lid over the whole unit, straight walls 15 mm high; a narrow dark joint runs round below it.",
        "The top is one flat face; a round field under the platter is let in a little.",
    ],
    refs=[
        ("G5", "side outline"),
        ("G1", "plan"),
        ("L14", "front left corner with bevel and joint"),
        ("L12", "front right corner"),
    ],
    build=["Rounded box with the bevel of the profile.", "The top face with its openings is the piece top_cover."],
    unknown=["wall thickness and ribs inside"],
)
P.part(
    "top_cover",
    "Lid, top face",
    "plate",
    dict(
        w=s5(447.3, "inside the bevel"),
        d=s5(349.3, "inside the bevel"),
        h=est(2.0, "usual sheet; in the real lid it is one piece with the walls", 1),
    ),
    dims=dict(corner_r=t1(1.5, tol=0.7)),
    look=dict(type="plate"),
    material="die-cast metal or ABS (est)",
    colour="#161617",
    finish="matt black paint, white printing",
    detail=[
        "One piece with the side walls in the real unit; it is listed by itself so that every opening and the printing can be laid on it."
    ],
    refs=[("G1", "plan with every opening"), ("S07", "whole top"), ("L12", "surface close up")],
    build=["Join it with the side walls.", "Cut one opening for every control from assembly.json."],
    unknown=["thickness"],
)
LOW = [[11.75, 0], [9.25, 0.5], [7.05, 1.5], [5.8, 2.5], [4.9, 3.5], [4.2, 4.5], [3.6, 5.5], [3.0, 7.0], [2.7, 9.5], [0.5, 42.0]]
P.part(
    "lower_case",
    "Lower case",
    "chassis",
    dict(w=r4(449.0), d=s5(351.0), h=s5(42.0, "from 29.5 to 71.5")),
    dims=dict(
        edge_line_z=s5(38.8, "line where the round lower edge begins"),
        joint_h=s5(0.5, "dark joint under the lid"),
        joint_depth=s5(3.7),
        recess_1_x0=r4(228.0),
        recess_1_x1=r4(331.0),
        recess_2_x0=r4(117.0),
        recess_2_x1=r4(197.0),
        recess_top_z=r4(64.3),
        recess_depth=photo(33.0, "L15", "printing on the panels against the camera of the picture; seven marks give 32 to 36", 4),
    ),
    profile=dict(
        kind="solids",
        base="29.5 above the desk",
        solids=[dict(inset=LOW, w=450, d=352, r=5), dict(box=[442.6, 344.6, 0.6], r=3, at=[0, 0, 41.95])]
        + [
            dict(
                pts=[[a, -5], [b, -5], [c, 31.5], [c - 1.2, 33.7], [c - 4.0, 34.8], [d + 4.0, 34.8], [d + 1.2, 33.7], [d, 31.5]],
                d=33 * 2,
                at=[0, -176, 0],
                cut=True,
            )
            for a, b, c, d in ((-1.3, 110.6, 106.9, 1.7), (-111.7, -24.0, -27.8, -107.9))
        ],
        c="drw",
        src="G5+G4",
        tol=0.2,
    ),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#1b1b1c",
    finish="matt black, very fine grain",
    detail=[
        "The walls lean inward toward the bottom by 2.2 mm and end in a round lower edge of about 9 mm.",
        "Two deep recesses in the rear wall, open at the bottom, hold the socket panels.",
        "Where the round foot blocks meet the round edge a soft wave shows from every side.",
    ],
    refs=[
        ("G5", "side outline"),
        ("G4", "rear view"),
        ("L15", "rear wall with both recesses"),
        ("L14", "leaning front wall and joint"),
    ],
    build=["Rounded box with the outline of the profile.", "Cut both recesses from behind."],
    unknown=["wall thickness", "vents and screws below: no picture from below"],
)
P.part(
    "foot_block",
    "Round block over the foot",
    "foot",
    dict(dia=s5(67.2), h=s5(16.0, "from 18.7 up into the case")),
    dims=dict(dia_bottom=s5(65.15)),
    profile=dict(kind="revolve", rz=[[0, 0], [32.57, 0], [33.6, 14.7], [33.6, 16.0], [0, 16.0]], c="drw", src="G5", tol=0.1),
    look=dict(type="foot"),
    material="moulded resin, one piece with the lower case (est)",
    colour="#1b1b1c",
    finish="matt black",
    refs=[("G5", "outline"), ("L15", "rear feet"), ("L12", "block above the ring")],
    build=["Revolve the profile and join it to the lower case."],
)
P.part(
    "foot_neck",
    "Foot, neck",
    "foot",
    dict(dia=s5(47.35), h=s5(5.0, "from 13.7 to 18.7")),
    dims=dict(top_dia=s5(46.65)),
    profile=dict(kind="revolve", rz=[[0, 0], [23.68, 0], [23.33, 5.0], [0, 5.0]], c="drw", src="G5", tol=0.1),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#161617",
    finish="matt black",
    refs=[("G5", "neck between ring and block"), ("L15", "neck"), ("L12", "dark neck over the ring")],
    build=["Revolve the profile."],
    unknown=["the damper inside"],
)
P.part(
    "foot",
    "Foot ring",
    "foot",
    dict(dia=s5(68.0), h=s5(12.25, "from 1.45 to 13.7")),
    dims=dict(edge_dia=s5(65.3), step_dia=s5(67.0)),
    profile=dict(
        kind="revolve",
        rz=[
            [0, 0],
            [32.65, 0],
            [33.5, 1.55],
            [33.5, 2.1],
            [34.0, 2.15],
            [34.0, 10.1],
            [33.5, 10.15],
            [33.5, 10.7],
            [32.65, 12.25],
            [0, 12.25],
        ],
        c="drw",
        src="G5",
        tol=0.1,
    ),
    look=dict(type="foot"),
    material="plastic (est)",
    colour="#1a1a1b",
    finish="satin black",
    detail=["Bevelled at the top and at the bottom with a small step below each bevel."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[("G5", "outline"), ("L15", "both rear feet"), ("L12", "front right foot"), ("REV", "68 mm across")],
    build=["Revolve the profile."],
    unknown=["thread and travel"],
)
P.part(
    "foot_pad",
    "Foot pad",
    "foot",
    dict(dia=s5(40.0), h=s5(1.45)),
    look=dict(type="foot"),
    material="rubber",
    colour="#0e0e0f",
    finish="matt",
    refs=[("G5", "pad under the ring"), ("G4", "the same from the rear")],
    build=["Flat disc."],
)
P.part(
    "belly_tray",
    "Tray under the case",
    "chassis",
    dict(
        w=est(
            318.0,
            "its ends lie behind the feet in every view; the deep end runs past the inner edge of the foot on the rear picture",
            30,
        ),
        d=s5(194.0, "at the top, from y 79 to 273"),
        h=s5(18.5, "from 11.0 to 29.5"),
    ),
    dims=dict(
        deep_x0=est(60.5, "hidden behind the foot", 20),
        deep_x1=r4(144.3),
        flat_x0=r4(212.7),
        flat_z=r4(23.6),
        bottom_y0=s5(89.0),
        bottom_y1=s5(262.5),
    ),
    profile=dict(
        kind="solids",
        base="11.0 above the desk; the point is x 225.5, y 176",
        solids=[
            dict(
                pts=[[-165, 0], [-81.2, 0], [-12.8, 12.6], [153, 12.6], [153, 18.6], [-165, 18.6]],
                d=194,
                within=dict(side=[[-97, 18.6], [-86.8, 0], [86.8, 0], [97, 18.6]], w=350),
            )
        ],
        c="drw",
        src="G5+G4",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="steel sheet or resin (est)",
    colour="#141415",
    finish="matt black",
    detail=[
        "Deep on the side of the power inlet, then a slope up to a shallow part.",
        "Front and rear sides lean by 30 degrees.",
    ],
    refs=[("G5", "side outline"), ("G4", "deep and shallow part from the rear"), ("L15", "dark tray below the case")],
    build=["Pull the front outline and cut it with the side outline."],
    unknown=["both ends in x", "vents, screws and label below"],
)

# ---- rear wall -----------------------------------------------------------------------------------------------------------
P.part(
    "hinge_holder",
    "Hinge holder",
    "hinge",
    dict(w=r4(53.4), hgt=r4(40.5, "from 31.0 to 71.5"), protrude=s5(1.2, "stands 1.2 behind the case edge")),
    dims=dict(
        field_w=r4(47.6), field_z0=r4(45.5), foot_w=r4(51.2), foot_z0=r4(31.0), foot_z1=r4(43.0), slot_h=r4(4.2), slot_len=r4(9.0)
    ),
    profile=dict(
        kind="solids",
        base="rear wall; the point is z 51.25",
        solids=[
            dict(xy=[[-26.7, -20.2], [26.7, -20.2], [26.0, 8.2], [25.6, 20.2], [-25.6, 20.2], [-26.0, 8.2]], h=1.6),
            dict(box=[47.6, 27.0, 2.0], at=[0, -7.8, 0.9], cut=True),
            dict(
                xy=[
                    [-20.0, -17.4],
                    [-18.0, -17.4],
                    [18.0, -17.4],
                    [20.0, -17.4],
                    [20.0, -12.3],
                    [11.8, -12.3],
                    [11.8, -8.2],
                    [20.0, -8.2],
                    [20.0, 0.6],
                    [11.8, 0.6],
                    [11.8, 5.6],
                    [-11.8, 5.6],
                    [-11.8, 0.6],
                    [-20.0, 0.6],
                    [-20.0, -8.2],
                    [-11.8, -8.2],
                    [-11.8, -12.3],
                    [-20.0, -12.3],
                ],
                h=1.7,
            ),
            dict(box=[51.2, 11.5, 1.2], at=[0, 14.2, 1.0]),
        ],
        c="drw",
        src="G4",
        tol=0.4,
    ),
    look=dict(type="hinge"),
    material="plastic",
    colour="#151516",
    finish="satin black",
    detail=["A frame with a plate on four screws; the brackets of a dust cover (not supplied) slide in between."],
    refs=[("G4", "both holders from the rear"), ("L15", "close up with four screws each"), ("MREAR", "the same")],
    build=["Frame, plate with four lugs and a foot bar."],
    unknown=["depth of the slots"],
)
P.part(
    "hinge_screw",
    "Screw of the hinge holder",
    "screw",
    dict(dia=r4(5.4), h=est(1.6, "usual pan head", 0.5)),
    dims=dict(cross_w=photo(3.0, "L15", "cross recess", 0.3)),
    look=dict(type="screw"),
    material="steel",
    colour="#2a2a2b",
    finish="black, glossy",
    refs=[("G4", "eight heads"), ("L15", "cross recess")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
P.part(
    "panel_line",
    "Socket panel",
    "plate",
    dict(w=r4(107.0), d=r4(29.8, "height, 34.5 to 64.3"), h=est(1.5, "usual sheet", 0.5)),
    dims=dict(corner_r=r4(4.0), sunk=photo(33.0, "L15", "depth of the recess", 4)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=[[-50.6, -14.9], [50.6, -14.9], [54.0, 14.9], [-54.0, 14.9]], h=1.5)],
        c="drw",
        src="G4",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="steel sheet (est)",
    colour="#1a1a1b",
    finish="matt black, white printing",
    refs=[("G4", "outline"), ("L15", "sockets and printing")],
    build=["Flat sheet at the bottom of the recess."],
)
P.part(
    "panel_power",
    "Power panel",
    "plate",
    dict(w=r4(83.0), d=r4(29.8, "height, 34.5 to 64.3"), h=est(1.5, "usual sheet", 0.5)),
    dims=dict(corner_r=r4(4.0), sunk=photo(33.0, "L15", "depth of the recess", 4)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=[[-39.0, -14.9], [39.0, -14.9], [42.5, 14.9], [-42.5, 14.9]], h=1.5)],
        c="drw",
        src="G4",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="steel sheet (est)",
    colour="#1a1a1b",
    finish="matt black, white printing",
    refs=[("G4", "outline"), ("L15", "inlet, voltage switch and printing")],
    build=["Flat sheet at the bottom of the recess."],
)
for k, nm, col in (("rca_red", "RCA socket, right", "#b3202c"), ("rca_white", "RCA socket, left", "#e9e6dc")):
    P.part(
        k,
        nm,
        "socket",
        dict(dia=r4(8.3, "metal sleeve"), protrude=est(9.0, "usual RCA socket", 1.5)),
        dims=dict(base_dia=r4(13.0, "black base disc"), hole_dia=est(3.4, "RCA standard, pin 3.2", 0.2)),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[13.0, 1.5], colour="#0d0d0e"),
                dict(rz=[[3.4, 1.5], [4.15, 1.5], [4.15, 9.0], [3.6, 9.0], [3.4, 8.6], [3.4, 1.5]], colour="#d6b15a", metal=True),
                dict(rz=[[1.7, 1.5], [3.35, 1.5], [3.35, 8.2], [1.7, 8.2], [1.7, 1.5]], colour=col),
            ],
            c="drw",
            src="G4",
            tol=0.4,
        ),
        look=dict(type="socket", style="rca"),
        material="gilt sleeve, coloured insulator",
        colour=col,
        finish="gilt",
        standard="rca-socket",
        refs=[("G4", "place and base disc"), ("L15", "gilt sleeves, red and white")],
        build=["Use the shared RCA socket with a black base disc."],
    )
P.part(
    "phono_switch",
    "PH/LN switch",
    "switch",
    dict(w=r4(6.5), hgt=r4(5.5), protrude=est(1.5, "knob just outside the sheet", 0.8)),
    dims=dict(knob_w=r4(3.0), travel=est(2.5, "usual slide switch", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[6.5, 5.5, 0.5], colour="#050505"), dict(box=[3.0, 4.9, 1.6], at=[-1.6, 0, 0], colour="#2a2a2b")],
        c="drw",
        src="G4",
        tol=0.3,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#232324",
    finish="satin black",
    motion=dict(kind="slide", axis="x", travel_mm=est(2.5, "usual slide switch", 0.5), positions=["PH", "LN"]),
    refs=[("G4", "opening and knob"), ("L15", "close up")],
    build=["Dark opening with a small knob."],
)
P.part(
    "panel_screw",
    "Screw of the panels",
    "screw",
    dict(dia=r4(6.0), h=est(1.8, "usual pan head", 0.5)),
    dims=dict(cross_w=photo(3.0, "L15", "cross recess", 0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#2a2a2b",
    finish="black",
    refs=[("G4", "six heads"), ("L15", "cross recess")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
IEC = lambda k: [
    [-12.3 * k, -8.15 * k],
    [12.3 * k, -8.15 * k],
    [12.3 * k, 2.6 * k],
    [7.0 * k, 8.15 * k],
    [-7.0 * k, 8.15 * k],
    [-12.3 * k, 2.6 * k],
]
P.part(
    "ac_inlet",
    "Power inlet, 3 pins",
    "socket",
    dict(w=r4(31.4), hgt=r4(22.5), protrude=est(3.0, "collar outside the sheet", 1.5)),
    dims=dict(opening_w=r4(24.6), opening_h=r4(16.3), pin_w=r4(3.0), pin_h=r4(4.6)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[31.4, 22.5, 3.0], r=5, colour="#111112"), dict(xy=IEC(1), h=5, at=[0, 0, 0.4], cut=True)]
        + [
            dict(box=[2.0, 4.6, 2.2], at=[a, b, 0.3], colour="#c9c9cb", metal=True)
            for a, b in ((-7.0, -2.0), (7.0, -2.0), (0, 2.4))
        ],
        c="drw",
        src="G4",
        tol=0.4,
    ),
    look=dict(type="socket", style="iec_c14"),
    material="black plastic, metal pins",
    colour="#111112",
    finish="satin",
    standard="iec-c14-inlet",
    refs=[("G4", "collar, opening and pins"), ("L15", "close up")],
    build=["Use the shared IEC C14 inlet; it is mounted with the flat side up."],
)
P.part(
    "voltage_switch",
    "Voltage switch",
    "switch",
    dict(w=r4(13.6), hgt=r4(7.6), recess=est(1.0, "knob lies inside", 0.8)),
    dims=dict(knob_w=r4(4.0), knob_h=r4(5.0)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[13.6, 7.6, 0.6], colour="#7a1016"), dict(box=[4.6, 5.6, 1.0], at=[-3.8, 0, 0], colour="#a3141c")],
        c="drw",
        src="G4",
        tol=0.4,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#a3141c",
    finish="red",
    motion=dict(
        kind="slide", axis="x", travel_mm=est(5.0, "width of the opening less the knob", 1.5), positions=["230V", "115V"]
    ),
    refs=[("G4", "opening and knob"), ("L15", "red switch in the shade")],
    build=["Red opening with a red knob."],
)

# ---- under the platter ---------------------------------------------------------------------------------------------------
P.part(
    "motor_plate",
    "Round field under the platter",
    "plate",
    dict(dia=photo(330.0, "L07", "edge of the round field", 4), h=est(1.0, "step at its edge", 0.5)),
    dims=dict(hole_dia=photo(110.0, "L07", "opening round the motor", 5)),
    profile=dict(
        kind="solids", solids=[dict(rz=[[55, 0], [165, 0], [165, 0.3], [55, 0.3], [55, 0]])], c="photo", src="L07", tol=1
    ),
    look=dict(type="plate"),
    material="painted metal",
    colour="#1a1a1b",
    finish="matt black",
    detail=["Hidden by the platter. Ten screws stand on it."],
    refs=[("S06", "platter taken off"), ("G5", "heads on it below the platter")],
    build=["Flat ring under the platter."],
)
P.part(
    "motor",
    "Motor",
    "other",
    dict(dia=photo(84.0, "L07", "rotor with its green magnet ring", 4), h=est(14.0, "top just above the deck", 4)),
    dims=dict(magnet_segments=16),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[84, 9], colour="#7f9a3c"),
            dict(rz=[[21, 9], [41, 9], [41, 12], [21, 12], [21, 9]], colour="#141415"),
            dict(cyl=[14, 15], colour="#b88a35", metal=True),
        ],
        c="photo",
        src="L07",
        tol=4,
    ),
    look=dict(type="other"),
    material="steel and magnets",
    colour="#7f9a3c",
    finish="green magnet ring, black top, brass bush",
    detail=["Hidden by the platter: 16 magnets in a ring round a brass bush."],
    refs=[("S06", "motor in the middle of the open deck"), ("TECH", "16 poles, brushless")],
    build=["Simple stack; it is not seen when the platter is on."],
    unknown=["everything below the deck"],
)
P.part(
    "deck_screw",
    "Screw on the deck",
    "screw",
    dict(dia=s5(5.3), h=s5(1.6, "top at 88.6")),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(2.8, "L07", "cross recess", 0.4)),
    material="steel",
    colour="#202021",
    finish="black",
    refs=[("G5", "low heads below the platter"), ("S06", "six near the edge of the round field")],
    build=["Pan head with a cross recess."],
)
P.part(
    "motor_screw",
    "Screw of the motor",
    "screw",
    dict(dia=s5(6.9), h=s5(2.6, "top at 89.6")),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(3.0, "L07", "cross recess", 0.5)),
    material="steel",
    colour="#202021",
    finish="black",
    refs=[("G5", "high head below the platter"), ("S06", "four round the motor")],
    build=["High head with a cross recess."],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
TAN = (103.9 - 93.55) / (163.8 - 151.75)
LEAN = math.degrees(math.atan(TAN))
CONE = lambda r: 93.55 + (163.8 - r) * TAN - 90.0
ROWS = [
    (153.2, 168, 1.46, 3.0, 2.5, "+7.2 %"),
    (155.95, 174, 1.47, 3.0, 2.5, "+3.3 %"),
    (159.17, 180, 0.6, 4.0, 3.5, "0 %"),
    (162.4, 186, 1.68, 3.0, 2.5, "-3.3 %"),
]  # radii: mean of drawing and photos; turn of the rows: photo S07
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=pub(332, "G3"), h=s5(16.45, "from 90.0 to 106.45")),
    dims=dict(
        cone_angle_deg=s5(round(LEAN, 1), tol=0.5),
        cone_bottom_dia=s5(327.6),
        cone_top_dia=s5(303.5),
        shoulder_dia=s5(298.8),
        dot_rows=4,
        dot_small_dia_base=t1(3.0),
        dot_big_dia_base=t1(4.0),
        dot_rise=dict(
            v=0.8,
            c="photo",
            src="L14",
            tol=0.2,
            note="side wall of the studs in L14 against its camera; the side drawing shows only 0.5",
        ),
    ),
    profile=dict(
        kind="solids",
        base="90.0 above the desk",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [165.5, 0],
                    [166.0, 0.5],
                    [166.0, 2.1],
                    [165.6, 2.8],
                    [164.6, 3.5],
                    [163.8, 3.55],
                    [151.75, 13.9],
                    [151.75, 14.55],
                    [149.4, 16.45],
                    [0, 16.45],
                ]
            ),
            dict(rz=[[151.85, 13.7], [163.6, 3.6], [163.6, 3.85], [151.85, 13.95]], colour="#121213"),
        ],
        dots=[
            dict(r=r, z=round(CONE(r) + 0.1, 3), count=n, first_deg=ph, dia=b, top_dia=t, rise=0.8, lean_deg=round(LEAN, 2))
            for r, n, ph, b, t, _ in ROWS
        ],
        c="drw",
        src="G5+G1",
        tol=0.1,
    ),
    look=dict(type="turntable_platter", dot_color="#dcdcde"),
    material="die-cast aluminium",
    colour="#bcbcbe",
    finish="bright turned lip and shoulder; the cone between them is satin black with raised bright dots",
    detail=[
        "Four rows of dots, counted from the spindle: 168 small, 174 small, 180 big, 186 small. The big row stands still at 0 %, the others at +7.2, +3.3 and -3.3 % in 100 Hz light.",
        "Each dot is a low round stud with a flat bright top and a steep wall, about 0.8 mm high.",
        "first_deg counts from the rear edge, clockwise seen from above.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45]),
    refs=[
        ("G1", "708 dots from above"),
        ("G5", "outline and dots from the side"),
        ("L12", "dots, lip and shoulder close up"),
        ("L14", "relief of the dots"),
    ],
    build=["Revolve the profile.", "Paint the cone black.", "Add the 708 studs from dots."],
    unknown=["underside: L07 shows it with holes and a rubber or plaster mark"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=t1(295.0, "circle on the platter; the mat covers it"), h=est(1.6, "usual felt mat", 0.6)),
    dims=dict(ring_dia_outer=t1(283.0), ring_w=t1(4.3), hole_dia=t1(7.6, tol=0.4)),
    look=dict(type="platter"),
    material="felt",
    colour="#19191a",
    finish="woven felt, black with a white ring and a white maker logo",
    refs=[("G1", "mat with its ring"), ("S07", "real mat"), ("S06", "mat on its own")],
    build=["Flat disc.", "White printed ring; the maker logo stays blank."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(
        dia=s5(7.15),
        h=photo(
            14.6,
            "S07+S08+MREAR",
            "from 106.4 to 121.0; 15.0 on the review photos, 13.8 above the mat on the rear picture; the drawing shows 17.0",
            0.8,
        ),
    ),
    profile=dict(
        kind="revolve",
        base="top of the platter",
        rz=[[0, 0], [3.575, 0], [3.575, 11.7], [3.3, 13.0], [2.5, 14.2], [1.3, 14.85], [0, 15.0]],
        c="photo",
        src="S14",
        tol=0.7,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c8c8ca",
    finish="polished, round top",
    refs=[("G4", "outline from the rear"), ("S14", "close up"), ("S06", "the whole shaft")],
    build=["Revolve the profile."],
)

# ---- power, start and speed ----------------------------------------------------------------------------------------------
WINDOW = lambda r0, r1, a0, a1: [
    [
        round(r * math.cos(math.radians(a0 + (a1 - a0) * (k if r == r1 else 14 - k) / 14)), 3),
        round(r * math.sin(math.radians(a0 + (a1 - a0) * (k if r == r1 else 14 - k) / 14)), 3),
    ]
    for r in (r1, r0)
    for k in range(15)
]
P.part(
    "power_sleeve",
    "POWER knob, sleeve",
    "knob",
    dict(dia=s5(28.2, "at the height of its top"), h=s5(25.6, "top at 112.6")),
    dims=dict(base_dia=t1(29.6), inner_dia=t1(26.4), opening_dia=t1(31.0), notch_depth=est(4.0, "read from the photo", 1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[12.9, -2], [14.8, -2], [14.8, 0], [14.1, 25.0], [13.5, 25.6], [13.0, 25.5], [12.9, -2]]),
            dict(box=[8, 40, 10], at=[-13.4, 0, 21.0], cut=True),
            dict(xy=WINDOW(11, 17, -61, 22.7), h=13.8, at=[0, 0, 6.1], cut=True),
        ],
        c="drw",
        src="G5+G1",
        tol=0.4,
    ),
    look=dict(type="power_switch_knob", style="black"),
    material="plastic",
    colour="#101011",
    finish="satin black",
    detail=[
        "The left of the sleeve is cut down so that the ribbed edge of the cap can be gripped.",
        "The strobe window sits in its side toward the platter.",
    ],
    refs=[("L14", "sleeve, notch and window close up"), ("G5", "top and width behind the platter"), ("G1", "plan")],
    build=["Revolve the profile, cut the notch on the left and the window."],
)
P.part(
    "power_cap",
    "POWER knob, cap",
    "knob",
    dict(
        dia=t1(25.0),
        h=photo(
            25.3, "L14", "circles of cap and sleeve against the camera of the picture; the sleeve reads 0.5 too low there", 0.5
        ),
    ),
    dims=dict(
        face_dia=t1(21.7),
        teeth=photo(95, "L14", "pitch of the fine teeth, front third of the edge", 2),
        teeth_h=photo(0.7, "L14", "from the outline", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [round(q * math.cos(math.pi * k / 95), 3), round(q * math.sin(math.pi * k / 95), 3)]
                    for k in range(190)
                    for q in ((12.75,) if k % 2 else (12.05,))
                ],
                h=24.7,
            ),
            dict(rz=[[0, 24.7], [11.9, 24.7], [11.5, 25.1], [10.9, 25.3], [0, 25.3]]),
        ],
        c="photo",
        src="L14",
        tol=0.5,
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#19191a",
    finish="satin black, fine ribs round the edge, white printing",
    printed=["OFF", "ON", "POWER", "arc with two arrow heads"],
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "arc on the cap", 20)),
    refs=[("L14", "ribs and printing"), ("G1", "plan"), ("TOPS", "from above")],
    build=["Revolve the profile, rib the edge.", "The printing lies on the cap."],
)
P.part(
    "strobe_window",
    "Strobe light window",
    "lamp",
    dict(
        w=photo(7.9, "L14", "depth of the arc; its far end is hidden in the photo and comes from the plan", 1.5),
        d=photo(17.9, "L14", "chord of the arc", 1.5),
        h=photo(13.8, "L14", "from 6.1 to 19.9 above the deck, 16 points on its edge", 0.4),
    ),
    dims=dict(
        low_edge_above_deck=photo(6.1, "L14", None, 0.4),
        near_end_deg=photo(22.7, "L14", "end toward the player, clockwise from the right", 1),
        corner_r=photo(2.5, "L14", "round corners", 0.8),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(xy=WINDOW(12.9, 14.2, -61, 22.7), h=13.8, at=[0, 0, 6.1], colour="#c9d6ee", glow=0.6)],
        c="photo",
        src="L14",
        tol=1,
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#2a4bff", where="the window glows blue and lights the dots beside it"),
    material="milky plastic",
    colour="#c5d2ea",
    finish="satin, milky white when off",
    refs=[("L14", "milky window, light off"), ("TOPS", "blue light on the dots"), ("HERO", "blue light")],
    build=["Curved pane flush in the opening of the sleeve."],
)
P.part(
    "start_ring",
    "Ring round START/STOP",
    "ring",
    dict(dia=t1(36.2), h=est(1.5, "depth of the ring", 0.6)),
    dims=dict(inner_dia=t1(31.8), opening_dia=t1(36.2)),
    profile=dict(
        kind="revolve",
        base="1.5 below the top face",
        rz=[[15.7, 0], [15.9, 0.4], [17.4, 1.2], [17.7, 1.6], [18.1, 1.6], [18.1, 0], [15.7, 0]],
        c="est",
        src="L14",
        tol=0.5,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#0b0b0c",
    finish="gloss black",
    refs=[("L14", "dished ring"), ("G1", "circles")],
    build=["Dished ring let into the top."],
    unknown=["depth"],
)
P.part(
    "start_cap",
    "START/STOP button",
    "button",
    dict(dia=t1(30.2), h=s5(3.0, "dome at 90.0; edge at 88.8")),
    dims=dict(edge_h=s5(1.8), side_below_face=est(1.5, "the side goes down into the ring", 0.7)),
    profile=dict(
        kind="revolve",
        base="top face; the side goes on 1.5 below it",
        rz=[[0, -1.5], [15.1, -1.5], [15.1, 1.5], [14.8, 1.9], [12.0, 2.35], [8.0, 2.72], [4.0, 2.93], [0, 3.0]],
        c="drw",
        src="G5+G1",
        tol=0.3,
    ),
    look=dict(type="button", style="round"),
    material="plastic",
    colour="#111112",
    finish="satin black, slightly domed, white lettering",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual push button", 0.5)),
    printed=["START", "STOP"],
    refs=[("L14", "cap in its ring"), ("G1", "plan and lettering"), ("G5", "dome")],
    build=["Revolve the profile."],
)


def small_key(id, name, txt, dia=14.1):
    P.part(
        id,
        name,
        "button",
        dict(dia=t1(dia), h=s5(2.1, "dome at 89.1; edge at 88.2")),
        dims=dict(opening_dia=t1(17.6), ring_dia=t1(18.0), edge_h=s5(1.2)),
        profile=dict(
            kind="revolve",
            base="top face; the side goes on 1.0 below it",
            rz=[[0, -1], [dia / 2, -1], [dia / 2, 0.9], [dia / 2 - 0.25, 1.2], [5.0, 1.65], [2.5, 1.98], [0, 2.1]],
            c="drw",
            src="G5+G1",
            tol=0.2,
        ),
        look=dict(type="button", style="round"),
        material="plastic or rubber (est)",
        colour="#151516",
        finish="matt black, slightly domed, white sign",
        light=None,
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual push button", 0.5)),
        printed=txt,
        refs=[("G1", "plan"), ("G5", "dome above the deck"), ("L14" if "speed" in id else "L12", "close up")],
        build=["Revolve the profile, set it into a dished hole 18 mm wide."],
    )


small_key("speed_key", "Speed key", ["33", "45"])
small_key("round_key", "Round key", ["Q", "REV arrow", "TEMPO RANGE"])
P.part(
    "adjust_knob",
    "START / BRAKE knob",
    "knob",
    dict(
        dia=t1(9.4),
        h=photo(
            2.6,
            "S07+S08",
            "middle of the face against the marks round it, both photos the same; on the sister unit 3.5 was read",
            0.6,
        ),
    ),
    dims=dict(opening_dia=t1(10.2), face_dia=photo(7.5, "S07", "edge of the flat face", 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[0, -2.0], [4.7, -2.0], [4.65, 0.8], [4.2, 2.1], [3.75, 2.6], [0, 2.6]],
        c="photo",
        src="S07+S08",
        tol=0.5,
    ),
    look=dict(type="knob", style="dot"),
    material="plastic",
    colour="#111112",
    finish="satin black, white dot",
    motion=dict(kind="rotate", axis="z", range_deg=drw(270, "G1", "end marks", 5)),
    refs=[("G1", "plan"), ("S07", "both knobs"), ("L12", "close up")],
    build=["Revolve the profile, white dot near the edge."],
)
P.part(
    "zero_led",
    "Light at 0 % beside the slider",
    "led",
    dict(w=photo(4.5, "S07+S08", None, 0.3), d=photo(1.1, "S07+S08", None, 0.3), h=est(0.2, "flush", 0.2)),
    profile=dict(kind="solids", solids=[dict(box=[4.5, 1.1, 0.2], colour="#3c3c3e")]),
    look=dict(type="led", color_on="#2a5bff"),
    light=dict(colour="#2a5bff", where="narrow window, lit at 0 %"),
    material="clear plastic",
    colour="#3c3c3e",
    finish="grey when off",
    refs=[("S07", "grey when off"), ("HERO", "lit blue"), ("REV", "a light, no click, marks 0 %")],
    build=["Small flat bar flush with the top."],
)
P.part(
    "range_led",
    "Range light",
    "led",
    dict(dia=t1(3.2), h=est(0.3, "flush or sunk", 0.4)),
    dims=dict(opening_dia=t1(3.4)),
    look=dict(type="led", color_on="#2a5bff"),
    light=dict(colour="#2a5bff", where="lens; blue on the maker picture"),
    material="clear plastic",
    colour="#0a0a0b",
    finish="dark when off",
    refs=[("G1", "three circles"), ("S14", "three dark lenses close up"), ("HERO", "lit blue")],
    build=["Small dark lens in its hole."],
)
P.part(
    "ep_seat",
    "Seat of the 45 adapter",
    "other",
    dict(dia=t1(41.6), h=est(4.0, "depth of the dish", 1.5)),
    dims=dict(opening_dia=t1(42.0)),
    profile=dict(
        kind="revolve", rz=[[0, 0], [20.8, 0], [20.8, 4.0], [20.5, 4.0], [20.5, 0.6], [0, 0.6]], c="est", src="G1", tol=1.5
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#0d0d0e",
    finish="matt",
    refs=[("G1", "two circles"), ("L15", "adapter in its dish")],
    build=["Shallow dish."],
    unknown=["depth"],
)
P.part(
    "ep_adaptor",
    "45 rpm adapter",
    "other",
    dict(dia=t1(38.8), h=est(4.5, "as deep as a usual adapter; only the top is seen", 2)),
    dims=dict(hole_dia=t1(7.4, tol=0.6), rim_bevel=photo(1.0, "L15", "bevel round the top", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[3.7, 0], [19.4, 0], [19.4, 3.6], [18.5, 4.5], [5.0, 4.0], [3.7, 3.6], [3.7, 0]])],
        c="photo",
        src="L08",
        tol=1,
    ),
    look=dict(type="ep_adaptor"),
    material="aluminium",
    colour="#c9c9cb",
    finish="turned, bright",
    refs=[("S07", "in its seat"), ("G1", "plan"), ("G3", "supplied part"), ("L15", "edge")],
    build=["Revolve the profile."],
)

# ---- target light --------------------------------------------------------------------------------------------------------
P.part(
    "light_socket",
    "Socket of the target light",
    "socket",
    dict(
        dia=photo(9.9, "L12", "lower collar", 0.3),
        h=photo(8.4, "L12", "middle of the hole seen in L08 and L12: 8.8; edge circles 8.0 and 8.2", 0.4),
    ),
    dims=dict(
        opening_dia=t1(11.0, tol=0.6),
        sleeve_dia=photo(8.1, "L12", "L12 gives 8.0, L08 8.2", 0.2),
        collar_h=photo(2.8, "L12", "top edge of the lower collar", 0.3),
        hole_dia=photo(3.25, "L12", "black hole in the insulator", 0.2),
        wall=photo(0.6, "L12", "bright edge round the insulator", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [4.95, 0],
                    [4.95, 2.4],
                    [4.5, 2.8],
                    [4.05, 2.8],
                    [4.05, 8.0],
                    [3.8, 8.4],
                    [3.5, 8.4],
                    [3.5, 7.9],
                    [0, 7.9],
                ]
            ),
            dict(cyl=[7.0, 0.15], at=[0, 0, 7.85], colour="#3a3b3b"),
            dict(cyl=[3.25, 0.1], at=[0, 0, 8.0], colour="#050505"),
        ],
        c="photo",
        src="L12+L08",
        tol=0.4,
    ),
    look=dict(type="socket", style="rca"),
    material="nickel plated",
    colour="#b9b2a6",
    finish="bright nickel, black inside",
    refs=[("L12", "close up"), ("S07", "whole unit"), ("S06", "from above")],
    build=["Lower collar, then a sleeve like an RCA socket with a grey insulator and one hole."],
)
P.part(
    "target_light",
    "Target light",
    "lamp",
    dict(w=t1(14.0), d=s5(13.9), h=s5(35.2, "from 87.1 to 122.3")),
    dims=dict(
        barrel_dia=s5(9.6),
        top_dia=s5(13.4),
        waist_dia=s5(12.0),
        lens_dia=s5(4.8),
        lens_z=s5(115.9),
        lens_protrude=s5(2.7),
        ring_z=s5(107.3),
    ),
    profile=dict(
        kind="solids",
        base="87.1 above the desk",
        solids=[
            dict(
                rz=[
                    [0, 3.4],
                    [4.75, 3.4],
                    [4.75, 8.6],
                    [5.0, 8.6],
                    [5.0, 10.1],
                    [5.4, 10.15],
                    [6.0, 11.2],
                    [6.1, 14.5],
                    [6.35, 20.0],
                    [6.75, 26.0],
                    [6.95, 30.0],
                    [6.8, 34.0],
                    [6.5, 34.4],
                    [4.0, 34.9],
                    [0, 35.2],
                ]
            ),
            dict(cyl=[8.4, 3.4]),
            dict(ball=5.0, at=[-1.5, -6.9, 26.3], colour="#dfe6f5", alpha=0.6),
            dict(cyl=[7.0, 1.0], at=[-1.5, -6.0, 28.8], axis=[0, -1, 0]),
        ],
        c="drw",
        src="G5+G4",
        tol=0.2,
    ),
    look=dict(type="target_light"),
    light=dict(colour="#2a4bff", where="LED in the side toward the platter; blue beam over the record in the maker pictures"),
    material="plastic",
    colour="#141415",
    finish="satin black",
    detail=["Three short grooves on its front side serve as a grip.", "It is pushed into the socket and lights up at once."],
    refs=[
        ("G5", "outline from the side"),
        ("G4", "lens from the rear"),
        ("L15", "fitted, seen over the record"),
        ("HERO", "fitted"),
        ("G3", "supplied part"),
    ],
    build=["Revolve the profile, add the lens on the platter side."],
)

# ---- pitch ---------------------------------------------------------------------------------------------------------------
P.part(
    "pitch_plate",
    "Pitch slider bay",
    "plate",
    dict(w=t1(22.4), d=t1(126.0), h=est(1.0, "depth of the bay", 0.5)),
    dims=dict(
        corner_r=t1(4.0),
        inner_w=t1(20.6),
        opening_w=t1(22.4),
        opening_d=t1(126.0),
        sunk=photo(3.2, "S07+S08", "both ends of the slot against their drawn places; the sister unit gives 3.3", 0.4),
        slot_w=t1(3.2),
        slot_len=t1(110.8),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-11.2, -63], [11.2, -63], [11.2, 63], [-11.2, 63]],
                holes=[[[-1.6, -55.4], [1.6, -55.4], [1.6, 55.4], [-1.6, 55.4]]],
                h=1.0,
            )
        ],
        c="drw",
        src="G1",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="plastic (est)",
    colour="#131314",
    finish="matt black with a soft raised edge",
    refs=[("G1", "outline and slot"), ("L12", "bay with its rounded edge")],
    build=["Shallow bay with round corners and one slot."],
)
P.part(
    "pitch_cap",
    "Pitch slider cap",
    "fader_cap",
    dict(cap=dict(w=t1(16.9), d=t1(20.2), h=s5(8.1, "top at 95.1"), color="#111112", line=True, line_color="#f2f2f2")),
    dims=dict(top_d=s5(6.9), line_w=t1(0.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                side=[
                    [-10.1, -1.2],
                    [-10.1, 0],
                    [-7.6, 0.5],
                    [-5.4, 2.0],
                    [-4.0, 4.4],
                    [-3.6, 6.2],
                    [-3.5, 7.9],
                    [0, 8.1],
                    [3.5, 7.9],
                    [3.6, 6.2],
                    [4.0, 4.4],
                    [5.4, 2.0],
                    [7.6, 0.5],
                    [10.1, 0],
                    [10.1, -1.2],
                ],
                w=16.9,
            ),
            dict(box=[16.95, 0.8, 0.1], at=[0, 0, 8.05], colour="#f2f2f2"),
        ],
        c="drw",
        src="G5+G1",
        tol=0.2,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#111112",
    finish="satin black, one white line",
    motion=dict(kind="slide", axis="y", travel_mm=t1(100.1, "length of the printed scale"), positions=None),
    refs=[("G5", "side outline"), ("G1", "plan"), ("L12", "close up with the white line"), ("REV", "105 mm slider")],
    build=["Pull the side outline 17 mm wide.", "White line across the top."],
)

# ---- tonearm base --------------------------------------------------------------------------------------------------------
P.part(
    "height_ring",
    "Height ring",
    "dial",
    dict(dia=s5(94.6), h=s5(11.1, "from 87.0 to 98.1")),
    dims=dict(
        top_dia=s5(80.8),
        dimple_count=18,
        dimple_dia=s5(9.0),
        dimple_centre_r=t1(43.9),
        dimple_depth=est(1.8, "read from the photo", 0.8),
        scale_deg_per_mm=photo(29.3, "L13", "places of 0, 2, 3, the dot of 5.5 and 6", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[36.5, 0], [47.3, 0], [47.1, 0.3], [46.6, 1.0], [40.8, 10.9], [40.2, 11.1], [36.5, 11.1], [36.5, 0]])]
        + [
            dict(
                ball=13.0,
                at=[
                    round(48.0 * math.sin(math.radians(20 * k + 10)), 3),
                    round(-48.0 * math.cos(math.radians(20 * k + 10)), 3),
                    1.9,
                ],
                cut=True,
            )
            for k in range(18)
        ],
        c="drw",
        src="G5+G1",
        tol=0.3,
    ),
    look=dict(type="tonearm_dial"),
    material="plastic or metal (est)",
    colour="#121213",
    finish="satin black, 18 round dimples",
    printed=["0 to 6 on the inner step"],
    motion=dict(kind="rotate", axis="z", range_deg=photo(176, "L13", "from 0 to 6 on the scale, 29.3 degrees each", 2)),
    refs=[("G5", "cone with dimples"), ("G1", "18 dimples from above"), ("S14", "dimples close up"), ("L15", "from the rear")],
    build=["Revolve the cone.", "Cut 18 dimples with a ball."],
)
P.part(
    "arm_base",
    "Tonearm base plate",
    "plate",
    dict(dia=s5(72.2), h=est(9.7, "from 87.0 to 96.7; only its top is seen, down in the ring", 3)),
    dims=dict(step_dia=t1(67.6), edge_h=s5(1.4), top_below_ring=photo(1.4, "S07+S14", None, 0.8)),
    profile=dict(kind="revolve", rz=[[0, 0], [36.4, 0], [36.4, 9.1], [35.4, 9.7], [0, 9.7]], c="drw", src="G5+G1", tol=0.3),
    look=dict(type="plate"),
    material="die-cast metal (est)",
    colour="#141415",
    finish="satin black",
    refs=[("G5", "edge above the ring"), ("G1", "circles"), ("S14", "round plate with everything on it, sunk in the ring")],
    build=["Disc with a small bevel, sunk in the height ring."],
)
P.part(
    "turret",
    "Bearing seat",
    "other",
    dict(dia=t1(31.4), h=s5(11.8, "from 99.4 to 111.2")),
    dims=dict(upper_dia=s5(26.4), step_z=s5(108.6)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [15.7, 0], [15.7, 9.1], [13.2, 9.3], [13.2, 11.4], [12.6, 11.8], [0, 11.8]])],
        c="drw",
        src="G5+G1",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#121213",
    finish="satin black",
    refs=[("S14", "round seat below the gimbal"), ("G5", "steps from the side"), ("G4", "from the rear")],
    build=["Revolve the profile."],
)
U_ = lambda pts: [[round(-u, 2), round(z - 99.4, 2)] for u, z in pts]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(w=r4(44.9, "from the leg to the end over the pivot"), d=t1(12.0, "leg"), h=s5(46.0, "from 99.4 to 145.4")),
    dims=dict(
        end_dia=s5(10.0),
        end_z0=s5(139.3),
        bar_h=s5(5.3),
        turned_deg=t1(37.5, "counterclockwise from the left, seen from above", 1),
    ),
    profile=dict(
        kind="solids",
        base="99.4 above the desk; the point is the pivot",
        solids=[
            dict(
                pts=U_(
                    [
                        (39.9, 99.4),
                        (39.2, 107),
                        (38.1, 115),
                        (36.9, 121),
                        (35.3, 127),
                        (33.4, 132.5),
                        (31.0, 137),
                        (27.7, 140.5),
                        (22, 142.6),
                        (15, 143.8),
                        (9.5, 144.6),
                        (0, 145.2),
                        (0, 139.6),
                        (8, 139.4),
                        (14, 138.4),
                        (18, 137.3),
                        (22.5, 135.8),
                        (25, 134.2),
                        (26.7, 131.5),
                        (27.8, 127),
                        (28.4, 115),
                        (29.0, 99.4),
                    ]
                ),
                d=11.0,
                round=0.8,
            ),
            dict(cyl=[10.0, 6.1], at=[0, 0, 39.9], bevel=0.4),
        ],
        c="drw",
        src="G5+G4",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#131314",
    finish="satin black",
    detail=["A broad leg on the left rear of the arm goes over in one bend into a bar whose round end sits over the pivot."],
    refs=[("S14", "leg, bend and round end"), ("G4", "from the rear"), ("G5", "from the side"), ("S07", "from the front")],
    build=["Pull the outline 11 mm deep, round all edges.", "Round end over the pivot."],
)
OCT = lambda w, h, r, n=6: [
    [
        round(sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * k / n)), 3),
        round(h / 2 + sz * (h / 2 - r) + r * math.sin(math.radians(a + 90 * k / n)), 3),
    ]
    for sx, sz, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
    for k in range(n + 1)
]
P.part(
    "gimbal",
    "Gimbal frame",
    "other",
    dict(w=t1(46.0), d=s5(10.0), h=s5(27.0, "from 111.3 to 138.3")),
    dims=dict(
        hub_dia=s5(9.4),
        hub_len=t1(6.0),
        turned_deg=t1(30.0, "the right end points toward the player", 1),
        top_block_dia=s5(10.0),
        top_block_z0=s5(134.0),
    ),
    profile=dict(
        kind="solids",
        base="111.3 above the desk; the point is the pivot",
        solids=[
            dict(pts=OCT(41.0, 26.0, 11.0), d=8.0, round=1.5),
            dict(pts=[[a, b + 4.2] for a, b in OCT(33.0, 17.6, 8.5)], d=30, cut=True),
            dict(cyl=[10.0, 4.3], at=[0, 0, 22.7], bevel=0.3),
            dict(cyl=[9.4, 7.0], at=[16.4, 0, 12.7], axis=[1, 0, 0], round=0.4),
            dict(cyl=[8.0, 7.0], at=[-16.4, 0, 12.7], axis=[-1, 0, 0], round=0.4),
        ],
        c="drw",
        src="G5+G1+L13",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#141415",
    finish="satin black, round bars",
    detail=[
        "A round-cornered frame with a hub at each side; the arm body goes through it and tilts between the two side screws."
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(65, "from the rest to the end of a record", 10)),
    refs=[("S14", "right bar with its hub"), ("G5", "outline from the side"), ("G1", "plan"), ("S07", "from the front")],
    build=["Rounded frame with round bars.", "Hubs left and right."],
)
P.part(
    "pivot_screw",
    "Bearing screw",
    "screw",
    dict(dia=t1(6.9), h=s5(0.6)),
    dims=dict(inner_dia=s5(3.3), slot_w=photo(0.8, "L13", "slots", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.9, 0.3], bevel=0.1),
            dict(cyl=[3.3, 0.6], bevel=0.1),
            dict(box=[8, 0.8, 0.5], at=[0, 0, 0.15], cut=True),
            dict(box=[2.6, 0.6, 0.6], at=[0, 0, 0.3], turn=40, cut=True),
        ],
        c="photo",
        src="L13",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="brass, plated",
    colour="#cdbf9a",
    finish="bright, light gold",
    refs=[("S14", "two of them close up"), ("G1", "dark disc over the pivot"), ("TOPS", "bright from above")],
    build=["Slotted ring nut with a slotted screw in it."],
)
P.part(
    "antiskate_beam",
    "Anti-skating housing",
    "other",
    dict(w=t1(39.5), d=t1(20.2), h=s5(7.1, "from 99.4 to 106.5")),
    dims=dict(disc_dia=s5(22.6), disc_z1=s5(104.3)),
    profile=dict(
        kind="solids",
        base="99.4 above the desk; the point is the middle of the knob",
        solids=[
            dict(cyl=[22.6, 3.1], at=[0, 0, 1.8]),
            dict(xy=[[-31.0, -10.1], [-4.0, -10.1], [-4.0, 10.1], [-31.0, 10.1]], h=7.1),
        ],
        c="drw",
        src="G5+G4+G1",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#131314",
    finish="satin black, a raised triangle beside the knob",
    refs=[
        ("S14", "beam from the bearing seat to the knob"),
        ("G1", "plan"),
        ("G5", "disc from the side"),
        ("L15", "from the rear"),
    ],
    build=["Beam with a round disc at its end."],
)
P.part(
    "antiskate_knob",
    "Anti-skating knob",
    "dial",
    dict(dia=s5(23.0), h=s5(6.0, "from 104.3 to 110.3")),
    dims=dict(top_dia=s5(18.8), dish_dia=t1(6.5), dimple_count=12, dimple_dia=s5(3.7)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [11.3, 0], [11.5, 0.5], [11.4, 1.0], [9.6, 5.6], [9.2, 6.0], [3.25, 6.0], [2.2, 5.4], [0, 5.1]])]
        + [
            dict(
                ball=5.0,
                at=[round(12.0 * math.sin(math.radians(30 * k)), 3), round(-12.0 * math.cos(math.radians(30 * k)), 3), 3.8],
                cut=True,
            )
            for k in range(12)
        ],
        c="drw",
        src="G5+G1",
        tol=0.3,
    ),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#161617",
    finish="matt black, white printing",
    printed=["ANTI-SKATING", "0", "1", "2", "3", "26 marks from 0.5 to 3"],
    detail=["Twelve round dimples in the cone, a shallow dish in the middle of the top."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[("S14", "close up"), ("G1", "plan"), ("G5", "cone with dimples")],
    build=["Revolve the cone, cut 12 dimples and the dish on top."],
)
P.part(
    "height_lock",
    "Height lock lever",
    "other",
    dict(
        w=photo(9.0, "L13", "round head; the top view gives 9.5", 0.6),
        d=photo(15.5, "L13", "from the edge of the head to the tip of the lever", 1),
        h=est(4.0, "read from the photo", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[9.5, 4.0], bevel=0.6), dict(box=[3.0, 10.5, 2.6], r=1.2, at=[0, -6.0, 0.6], turn=-24)],
        c="photo",
        src="TOPS+L13",
        tol=1,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#151516",
    finish="satin black",
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "locks the height ring", 30)),
    refs=[("S14", "round head with its lever behind the knob"), ("TOPS", "from above")],
    build=["Round head with a short lever."],
    unknown=["the user guide does not draw it"],
)
P.part(
    "lifter_seat",
    "Block of the lift lever",
    "other",
    dict(w=t1(18.0), d=t1(8.9), h=s5(5.1, "from 99.4 to 104.5")),
    profile=dict(
        kind="solids",
        solids=[dict(box=[18.0, 8.9, 5.1], r=0.8, bevel=0.5), dict(cyl=[4.6, 17], at=[-13, 0, 2.6], axis=[1, 0, 0])],
        c="drw",
        src="G1+G5",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#131314",
    finish="satin black",
    refs=[("S14", "block beside the beam"), ("G1", "plan")],
    build=["Rounded block on the base plate."],
)
P.part(
    "lift_lever",
    "Lift lever",
    "lever",
    dict(w=t1(13.5), d=t1(30.0), h=s5(28.9, "from 102.9 to 131.8")),
    dims=dict(rod_dia=s5(3.0), grip_dia=s5(5.6), grip_len=s5(10.2)),
    profile=dict(
        kind="solids",
        base="102.9 above the desk; the point is x 397.6, y 109.5",
        solids=[
            dict(path=[[0, 0, -1.4], [0, 1.5, 0], [0.9, 4.5, 0.9], [9.3, 21.3, 21.0]], dia=3.0),
            dict(
                rz=[[0, 0], [2.3, 0], [2.8, 0.8], [2.8, 3.4], [2.6, 3.6], [2.6, 9.4], [2.1, 10.2], [0, 10.2]],
                at=[8.9, 20.4, 19.6],
                axis=[0.29, 0.56, 0.78],
            ),
        ],
        c="drw",
        src="G5+G1",
        tol=0.5,
    ),
    look=dict(type="lever"),
    material="metal rod, plastic grip",
    colour="#121213",
    finish="satin black",
    motion=dict(kind="swing", axis="x", range_deg=est(75, "up and down", 20)),
    refs=[("G5", "raised, from the side"), ("G1", "plan"), ("S14", "lowered, close up")],
    build=["Bent rod with a round grip."],
)
RB = lambda r0, r1, a0, a1, n=16: [
    [
        round(r * math.sin(math.radians(a0 + (a1 - a0) * (k if r == r1 else n - k) / n)), 3),
        round(-r * math.cos(math.radians(a0 + (a1 - a0) * (k if r == r1 else n - k) / n)), 3),
    ]
    for r in (r1, r0)
    for k in range(n + 1)
]
P.part(
    "lift_bar",
    "Arm lift bar",
    "other",
    dict(w=t1(31.0), d=t1(38.0), h=s5(14.4, "from 99.4 to 113.8")),
    dims=dict(radius=t1(31.6), bar_w=t1(3.4), post_x=t1(360.8), post_y=t1(112.2), post_dia=t1(9.6)),
    profile=dict(
        kind="solids",
        base="99.4 above the desk; the point is the pivot",
        solids=[
            dict(xy=RB(29.8, 33.2, 206, 283), h=3.0, at=[0, 0, 10.6]),
            dict(xy=RB(31.0, 32.2, 206, 283), h=0.8, at=[0, 0, 13.6]),
            dict(box=[17.0, 3.4, 3.0], r=1.4, at=[-8.0, 28.2, 10.6]),
            dict(cyl=[9.6, 10.8], at=[-16.7, 21.2, 0], bevel=0.5),
            dict(cyl=[4.6, 11.6], at=[-16.7, 21.2, 0], colour="#2a2a2b"),
            dict(xy=[[-20, 18], [-14, 25], [-9, 30], [-17, 30.5], [-24, 24]], h=2.6, at=[0, 0, 9.0]),
        ],
        c="drw",
        src="G1+G5",
        tol=0.6,
    ),
    look=dict(type="arm_lift"),
    material="plastic with a rubber edge",
    colour="#131314",
    finish="satin black",
    motion=dict(kind="lift", axis="z", travel_mm=pub(7.5, "TECH", "height of the cue, 7.5 to 10 mm")),
    refs=[
        ("G1", "curved bar and post"),
        ("G5", "height"),
        ("S14", "post with its screw and curved bar"),
        ("S07", "bar left of the arm"),
    ],
    build=["Curved bar round the pivot on one post."],
)

# ---- arm -----------------------------------------------------------------------------------------------------------------
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=s5(15.9), h=s5(48.1, "length along the arm, y 72.9 to 121.0")),
    dims=dict(front_dia=s5(12.2), rear_dia=s5(14.2)),
    profile=dict(
        kind="revolve",
        base="rear end; runs along the arm",
        rz=[
            [0, 0],
            [6.9, 0],
            [7.1, 0.3],
            [7.6, 8],
            [7.9, 18],
            [7.95, 27],
            [7.7, 34],
            [7.0, 42],
            [6.3, 47.4],
            [6.0, 48.1],
            [0, 48.1],
        ],
        c="drw",
        src="G5+G1",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#151516",
    finish="satin black",
    refs=[("S14", "swelling body in the gimbal"), ("G5", "outline"), ("G1", "plan")],
    build=["Revolve the profile and lay it along the arm."],
)
S_PATH = [
    [0, 0, 0],
    [0.02, 4, 0],
    [0.3, 8, 0],
    [0.75, 12.2, 0],
    [1.22, 15.45, 0],
    [2.83, 21.74, 0],
    [5.51, 30.84, 0],
    [7.17, 36.61, 0],
    [8.82, 42.38, 0],
    [10.47, 48.15, 0],
    [12.13, 53.91, 0],
    [13.78, 59.68, 0],
    [15.43, 65.45, 0],
    [17.09, 71.21, 0],
    [18.8, 76.97, 0],
    [20.5, 82.71, 0],
    [21.68, 88.6, 0],
    [22.42, 94.55, 0],
    [22.54, 100.55, 0],
    [22.06, 106.53, 0],
    [21.02, 112.43, 0],
    [19.64, 118.27, 0],
    [17.23, 123.76, 0],
    [14.48, 129.09, 0],
    [9.579999999999984, 138.6, 0],
]
P.part(
    "arm_tube",
    "Arm tube, S-shaped",
    "other",
    dict(w=t1(32.1, "over the bow"), d=t1(138.6, "from the arm body to the lock nut, along the arm"), h=s5(9.5)),
    dims=dict(
        tube_dia=s5(9.5),
        apex_out=t1(22.6, "middle of the tube at the bow, right of the line through the pivot"),
        apex_from_pivot=t1(128.1),
        first_bend_from_pivot=t1(52, tol=2),
        first_bend_deg=t1(16.0, tol=0.4),
        second_bend_deg=t1(43.8, "from 16.0 to the right to 27.8 to the left", 0.4),
        path_length=t1(148.0, tol=1),
    ),
    profile=dict(
        kind="solids",
        base="front end of the arm body; the arm points straight at the player",
        solids=[dict(path=S_PATH, dia=9.5)],
        c="drw",
        src="G1+G5",
        tol=0.2,
    ),
    look=dict(type="tonearm"),
    material="metal tube",
    colour="#171718",
    finish="satin black",
    detail=[
        "One round tube, bent in one plane: it leaves the arm body straight, bends 16 degrees to the right at once, runs straight for 45 mm, then sweeps round to 28 degrees to the left.",
        "The outline of the drawing, turned about the pivot, lies on the tube of two photos within 0.5 mm in the middle.",
    ],
    refs=[("G1", "both edges of the S"), ("S14", "close up over the record"), ("S07", "in its rest"), ("G5", "thickness")],
    build=["Sweep a 9.5 mm circle along the path of the profile."],
)
P.part(
    "tube_screw",
    "Screw below the tube",
    "screw",
    dict(dia=s5(3.8), h=s5(1.3)),
    look=dict(type="screw"),
    dims=dict(cross_w=est(1.8, "usual", 0.4)),
    material="steel",
    colour="#1b1b1c",
    finish="black",
    refs=[("G5", "two heads below the tube")],
    build=["Small pan head."],
)
P.part(
    "locking_nut",
    "Headshell lock nut",
    "ring",
    dict(dia=s5(14.2), h=s5(15.0, "y 218.0 to 233.0")),
    dims=dict(body_dia=s5(13.0), knurl_from=s5(2.5), knurl_to=s5(6.7), neck_dia=s5(11.8)),
    profile=dict(
        kind="revolve",
        base="end of the tube; runs toward the shell",
        rz=[
            [0, 0],
            [6.2, 0],
            [6.5, 0.3],
            [6.5, 2.4],
            [7.1, 2.7],
            [7.1, 6.4],
            [6.5, 6.7],
            [6.5, 13.2],
            [5.9, 13.3],
            [5.9, 15.0],
            [0, 15.0],
        ],
        c="drw",
        src="G5",
        tol=0.1,
    ),
    look=dict(type="locking_nut"),
    material="metal",
    colour="#151516",
    finish="satin black, one band of diamond knurling",
    motion=dict(kind="rotate", axis="along the arm", range_deg=est(30, "bayonet lock", 15)),
    refs=[("G5", "outline with the knurled band"), ("S14", "knurl close up"), ("S07", "open socket in it")],
    build=["Revolve the profile, diamond knurl on the 4 mm band."],
)
circle = lambda x, y, r, n=20: [
    [round(x + r * math.cos(2 * math.pi * k / n), 3), round(y + r * math.sin(2 * math.pi * k / n), 3)] for k in range(n)
]
slot = lambda x, y0, y1, r, n=6: [
    [round(x + r * math.cos(math.pi * i / n), 3), round(y1 - r + r * math.sin(math.pi * i / n), 3)] for i in range(n + 1)
] + [[round(x - r * math.cos(math.pi * i / n), 3), round(y0 + r - r * math.sin(math.pi * i / n), 3)] for i in range(n + 1)]
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(w=t1(20.6), d=s5(51.4, "y 233.0 to 284.4"), h=s5(13.1, "from 117.45 to 130.55")),
    dims=dict(
        plate_h=s5(4.05),
        rear_w=t1(15.0),
        slope_from=s5(36.0, "fold line from the nut"),
        hole_1_dia=t1(8.2, tol=0.4),
        hole_2_dia=t1(7.6, tol=0.4),
        hole_3_dia=t1(7.0, tol=0.4),
        small_hole_dia=t1(3.4, tol=0.4),
        slot_w=t1(4.0, tol=0.5),
        slot_len=t1(12.8),
        screw_pitch=t1(12.7, "the half inch of the standard"),
        lift_len=t1(21.3),
        lift_top_z=s5(134.4),
    ),
    profile=dict(
        kind="solids",
        base="underside of the plate, 126.5 above the desk; the point is the front end of the nut",
        solids=[
            dict(
                xy=[
                    [-7.5, 0],
                    [7.5, 0],
                    [7.5, 29.0],
                    [8.0, 30.2],
                    [9.6, 31.0],
                    [10.3, 31.8],
                    [10.3, 50.0],
                    [9.6, 50.9],
                    [0, 51.4],
                    [-9.6, 50.9],
                    [-10.3, 50.0],
                    [-10.3, 31.8],
                    [-9.6, 31.0],
                    [-8.0, 30.2],
                    [-7.5, 29.0],
                ],
                h=4.05,
            ),
            dict(
                pts=[[0, -9.05], [3.9, -9.05], [6.5, -5.6], [9.5, -3.2], [13.0, -1.4], [16.5, -0.4], [19.5, 0], [0, 0]],
                d=15.0,
                turn=90,
            ),
        ]
        + [dict(xy=circle(0, y, r), h=9, at=[0, 0, -3], cut=True) for y, r in ((7.1, 4.1), (16.6, 3.8), (25.3, 3.5), (32.1, 1.7))]
        + [dict(xy=slot(x, 34.0, 46.8, 2.0), h=9, at=[0, 0, -3], cut=True) for x in (-6.35, 6.35)]
        + [dict(pts=[[-12, 0], [12, 0], [12, 4], [-12, 4]], d=17, at=[0, 44.2, 2.95], axis=[0, 0.13, 0.9915], cut=True)]
        + [
            dict(xy=[[7.0, 23.6], [28.4, 24.9], [28.4, 26.3], [7.0, 27.0]], h=1.0, at=[0, 0, 4.6]),
            dict(xy=[[7.0, 23.6], [9.0, 23.8], [9.0, 26.9], [7.0, 27.0]], h=5.0, at=[0, 0, 0]),
        ],
        c="drw",
        src="G5+G1",
        tol=0.3,
    ),
    look=dict(type="headshell"),
    material="aluminium",
    colour="#161617",
    finish="satin black",
    detail=[
        "A flat plate with three big round holes in line, one small hole and two screw slots; the top folds down over the last 15 mm.",
        "Below the rear half a rounded skirt goes down to the plug.",
        "A thin finger lift stands out to the right.",
        "A sign and the maker logo are printed on it in white: leave them blank.",
        "Set at 27.8 degrees to the line through the pivot; with the stylus 230 mm from the pivot the offset angle is 22.3 degrees.",
    ],
    refs=[
        ("G5", "outline from the side"),
        ("G1", "plan with holes and slots"),
        ("S06", "the shell on its own, with its printing"),
        ("HERO", "at an angle"),
        ("G3", "supplied part"),
    ],
    build=["Pull the plate outline, fold its front down.", "Skirt below, holes and slots through.", "Finger lift on the right."],
    unknown=["the hollow side of the skirt"],
)
P.part(
    "rear_shaft",
    "Weight shaft",
    "other",
    dict(dia=s5(14.0), h=s5(41.4, "y 72.6 to 31.4")),
    dims=dict(line_w=t1(0.9, "white line along the top"), bore=photo(9.5, "L15", "open rear end", 1)),
    profile=dict(
        kind="revolve",
        base="rear end of the arm body; runs to the rear",
        rz=[[0, 0], [6.6, 0], [6.6, 0.8], [7.0, 1.0], [7.0, 40.9], [6.5, 41.4], [4.9, 41.4], [4.9, 34], [0, 34]],
        c="drw",
        src="G5+G1",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#141415",
    finish="satin black, white line along the top",
    refs=[("G5", "outline"), ("S14", "shaft with its white line"), ("L15", "open rear end")],
    build=["Revolve the profile and lay it along the arm."],
)
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "dial",
    dict(dia=s5(30.7), h=s5(8.7, "y 65.0 to 56.3")),
    dims=dict(
        cone_dia_front=s5(15.6),
        cone_dia_rear=s5(29.5),
        knurl_from=s5(4.3),
        knurl_to=s5(8.3),
        scale_deg_per_half=photo(45, "L13", "chord between 2.5 and 3 against the ring; eight numbers fill the turn", 4),
        marks_per_half=photo(5, "L13", "one mark each 0.1, 9 degrees", 0),
    ),
    profile=dict(
        kind="revolve",
        base="front end; runs to the rear",
        rz=[[7.05, 0], [7.8, 0], [14.75, 3.8], [14.75, 4.2], [15.35, 4.4], [15.35, 8.2], [14.5, 8.7], [7.05, 8.7], [7.05, 0]],
        c="drw",
        src="G5",
        tol=0.1,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="plastic",
    colour="#0f0f10",
    finish="satin black, white printing on the cone, knurled edge",
    printed=["0", ".5", "1", "1.5", "2", "2.5", "3", "3.5", "a mark every 0.1"],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None),
    refs=[("S14", "scale and knurl close up"), ("G5", "outline"), ("S06", "weight on its own")],
    build=["Revolve the profile, fine knurl on the edge.", "Print the scale on the cone."],
)
P.part(
    "counterweight",
    "Balance weight",
    "other",
    dict(dia=s5(29.7), h=s5(21.8, "y 56.3 to 34.5")),
    dims=dict(knurl_from=s5(12.7), knurl_mid=s5(16.2), knurl_to=s5(19.7)),
    profile=dict(
        kind="revolve",
        base="front end; runs to the rear",
        rz=[[7.05, 0], [14.5, 0], [14.85, 0.5], [14.85, 20.6], [13.7, 21.8], [7.05, 21.8], [7.05, 0]],
        c="drw",
        src="G5",
        tol=0.1,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#1a1a1b",
    finish="satin black, bright ring lines at the rear end",
    motion=dict(kind="rotate", axis="along the arm", range_deg=None, travel_mm=est(12, "moves on its thread", 4)),
    refs=[("G5", "outline and both bands"), ("S14", "close up"), ("L15", "rear end"), ("S06", "weight on its own")],
    build=["Revolve the profile."],
)
P.part(
    "weight_band",
    "Rubber band of the weight",
    "ring",
    dict(dia=s5(30.8), h=s5(7.0, "both bands")),
    dims=dict(teeth=est(56, "pitch of the ribs in the side view", 6)),
    profile=dict(
        kind="solids",
        base="front edge of the first band; runs to the rear",
        solids=[
            dict(
                xy=[
                    [
                        round(r * math.cos(math.radians(a + 360 * k / 56)), 3),
                        round(r * math.sin(math.radians(a + 360 * k / 56)), 3),
                    ]
                    for k in range(56)
                    for r, a in ((15.0, -2.2), (15.4, -1.2), (15.4, 1.2), (15.0, 2.2))
                ],
                holes=[circle(0, 0, 14.7, 40)],
                h=3.3,
                at=[0, 0, b],
            )
            for b in (0.1, 3.6)
        ],
        c="drw",
        src="G5",
        tol=0.3,
    ),
    look=dict(type="ring"),
    material="rubber",
    colour="#111112",
    finish="matt black, two rows of blocks",
    refs=[("S14", "two rows of rubber blocks"), ("G5", "two bands from the side")],
    build=["Two toothed bands round the weight."],
)

# ---- arm rest ------------------------------------------------------------------------------------------------------------
P.part(
    "rest_holder",
    "Holder of the arm rest",
    "other",
    dict(w=t1(12.0, tol=1), d=s5(31.0, "y 119.2 to 150.2"), h=s5(7.8, "from 99.7 to 107.5")),
    dims=dict(boss_dia=s5(9.7), boss_z0=s5(101.0)),
    profile=dict(
        kind="solids",
        base="99.7 above the desk; the point is the middle of the rest",
        solids=[
            dict(rz=[[0, 1.3], [4.95, 1.3], [4.75, 7.2], [4.2, 7.8], [0, 7.8]]),
            dict(pts=[[-26.2, 0], [-19.0, 0], [-18.4, 1.7], [-4.0, 1.7], [-4.0, 4.9], [-26.2, 4.9]], d=10.0, turn=90),
        ],
        c="drw",
        src="G5",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#131314",
    finish="satin black",
    refs=[("S14", "round boss outside the ring"), ("G5", "arm and boss from the side")],
    build=["Arm from the base plate out over the height ring, round boss at its end."],
)
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(w=t1(17.2, tol=0.6), d=s5(6.4), h=s5(29.1, "from 107.5 to 136.6")),
    dims=dict(stem_w=est(6.4, "round stem as deep as wide", 0.6), prong_top_z=s5(136.6), saddle_z=s5(114.5)),
    profile=dict(
        kind="solids",
        base="107.5 above the desk; the point is the middle of the stem",
        solids=[
            dict(cyl=[6.4, 7.0]),
            dict(
                pts=[
                    [-8.0, 6.0],
                    [-3.2, 5.0],
                    [3.2, 5.0],
                    [8.6, 8.0],
                    [9.0, 28.4],
                    [8.2, 29.1],
                    [6.6, 29.1],
                    [5.6, 28.0],
                    [5.0, 14.0],
                    [4.0, 12.0],
                    [0, 11.2],
                    [-4.0, 12.0],
                    [-5.0, 13.6],
                    [-8.0, 13.6],
                ],
                d=6.2,
                round=0.4,
            ),
        ],
        c="photo",
        src="L13+G5",
        tol=0.8,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    detail=["A saddle for the tube, a short arm on the left and a tall prong on the right."],
    refs=[
        ("S14", "saddle and prong, arm lifted off"),
        ("G5", "outline from the side"),
        ("G1", "plan"),
        ("S07", "with the arm in it"),
    ],
    build=["Pull the front outline 6.2 mm deep on a round stem."],
)
P.part(
    "arm_clamp",
    "Arm clamp",
    "other",
    dict(w=t1(17.8), d=t1(2.3), h=est(12.0, "half ring over the tube", 2)),
    dims=dict(behind=t1(145.3, "middle of the strap")),
    profile=dict(
        kind="solids",
        base="middle of the tube in the rest",
        solids=[
            dict(
                pts=[
                    [round(6.9 * math.cos(math.radians(a)), 2), round(6.9 * math.sin(math.radians(a)), 2)]
                    for a in range(0, 200, 12)
                ]
                + [
                    [round(4.85 * math.cos(math.radians(a)), 2), round(4.85 * math.sin(math.radians(a)), 2)]
                    for a in range(192, -1, -12)
                ],
                d=2.3,
                round=0.3,
            ),
            dict(box=[3.4, 2.3, 1.8], at=[-7.6, 0, -1.2]),
        ],
        c="photo",
        src="L08+G1",
        tol=1,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#151516",
    finish="satin black",
    motion=dict(kind="swing", axis="along the arm", range_deg=est(120, "swings off to the right", 30)),
    refs=[("S14", "open, hanging beside the rest"), ("S07", "closed over the tube"), ("G1", "strap from above")],
    build=["Half ring over the tube."],
)

# ---- supplied, not shown -------------------------------------------------------------------------------------------------
P.part(
    "power_cable",
    "Power cable",
    "cable",
    dict(dia=est(7.0, "usual cable", 1), length=est(1500, "the guide does not give it", 400)),
    look=dict(type="cable"),
    profile=dict(kind="solids", solids=[dict(path=[[0, 0, 4], [60, -20, 4], [120, 0, 4]], dia=7.0)], c="est", src="L07", tol=5),
    material="black cable, moulded plugs",
    colour="#141415",
    finish="satin",
    refs=[("S06", "coil beside the unit"), ("G3", "supplied part")],
    build=["Leave it out unless the stand needs it."],
    unknown=["length"],
)
P.part(
    "rca_cable",
    "RCA cable",
    "cable",
    dict(dia=est(4.0, "usual cable", 1), length=est(1000, "the guide does not give it", 400)),
    look=dict(type="cable"),
    profile=dict(kind="solids", solids=[dict(path=[[0, 0, 2], [60, -20, 2], [120, 0, 2]], dia=4.0)], c="est", src="L07", tol=5),
    material="black cable, red and white plugs",
    colour="#141415",
    finish="satin",
    refs=[("S06", "coil beside the unit"), ("G3", "supplied part")],
    build=["Leave it out unless the stand needs it."],
    unknown=["length"],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
P.place("lower_case", "body", MX, MY, s5(29.5))
P.place("top_case", "lid", MX, MY, s5(72.0))
P.place("top_cover", "cover", MX, MY, s5(85.0), parent="lid")
P.place("belly_tray", "belly", 225.5, 176.0, s5(11.0), parent="body")
for n, a, b in FEET:
    a, b = r4(a, "rear view"), s5(b)
    P.place("foot_block", f"foot_{n}.block", a, b, s5(18.7), parent="body")
    P.place("foot_neck", f"foot_{n}.neck", a, b, s5(13.7), parent=f"foot_{n}")
    P.place("foot", f"foot_{n}", a, b, s5(1.45), parent="body")
    P.place("foot_pad", f"foot_{n}.pad", a, b, 0, parent=f"foot_{n}")
RY = 33.0
for n, a in (("l", 85.0), ("r", 365.0)):
    P.place(
        "hinge_holder",
        f"hinge_{n}",
        r4(a),
        est(0.6, "the holder stands 1.2 outside the case edge", 0.5),
        r4(51.25),
        face="rear",
        parent="body",
    )
    for i, dx in enumerate((-16.5, 16.5)):
        for j, z in enumerate((55.0, 67.3)):
            P.place(
                "hinge_screw",
                f"hinge_{n}.screw_{i}{j}",
                r4(a + dx),
                est(-1.0, "on the plate", 0.6),
                r4(z),
                face="rear",
                parent=f"hinge_{n}",
            )
P.place(
    "panel_line", "rear.panel_line", r4(279.7), photo(RY, "L15", "depth of the recess", 4), r4(49.4), face="rear", parent="body"
)
P.place(
    "panel_power", "rear.panel_power", r4(157.2), photo(RY, "L15", "depth of the recess", 4), r4(49.4), face="rear", parent="body"
)
for i, a, k, t in (
    ("line1_r", 317.1, "rca_red", "R"),
    ("line1_l", 303.1, "rca_white", "L"),
    ("line2_r", 255.5, "rca_red", "R"),
    ("line2_l", 241.6, "rca_white", "L"),
):
    P.put(
        k,
        f"rear.{i}",
        (r4(a), r4(50.5)),
        "rear",
        ("LINE OUT 1 " if "1" in i else "LINE OUT 2 ") + t,
        face="rear",
        face_y=RY - 1.5,
        label=t,
        manual_ref="1" if "1" in i else "3",
    )
P.put(
    "phono_switch", "rear.phono_line", (r4(286.5), r4(49.2)), "rear", "PH/LN switch", face="rear", face_y=RY - 1.5, manual_ref="2"
)
P.put("ac_inlet", "rear.ac_in", (r4(174.4), r4(49.4)), "rear", "Power inlet", face="rear", face_y=RY - 1.5, manual_ref="4")
P.put(
    "voltage_switch",
    "rear.voltage",
    (r4(127.9), r4(57.6)),
    "rear",
    "Voltage switch",
    face="rear",
    face_y=RY - 1.5,
    manual_ref="5",
)
for i, (a, z) in enumerate(((310.0, 58.0), (273.1, 49.0), (248.5, 58.0), (194.6, 49.4), (154.4, 49.4), (145.0, 57.7))):
    P.place(
        "panel_screw",
        f"rear.panel_screw_{i + 1}",
        r4(a),
        photo(RY - 1.5, "L15", "on the panel", 4),
        r4(z),
        face="rear",
        parent="body",
    )

# ---- placement: deck -----------------------------------------------------------------------------------------------------
P.place("motor_plate", "deck.motor_plate", CX, CY, est(86.9, "flush with the top", 0.5), shown=True)
P.place("motor", "deck.motor", CX, CY, est(74.5, "below the platter", 3))
for k in range(6):
    P.place(
        "deck_screw",
        f"deck.screw_{k + 1}",
        s5(
            round(180 + 142.4 * math.sin(math.radians(60 * k)), 2),
            "rear, front and one more in the side view, six on the photo",
            0.4,
        ),
        s5(round(176 - 142.4 * math.cos(math.radians(60 * k)), 2), None, 0.4),
        H,
        face="top",
    )
for k, (a, b) in enumerate(((-49.2, -49.2), (49.2, -49.2), (-49.2, 49.2), (49.2, 49.2))):
    P.place(
        "motor_screw",
        f"deck.motor_screw_{k + 1}",
        r4(180 + a, "one head in the rear view, four on the photo", 0.5),
        s5(176 + b, "one head in the side view", 0.3),
        H,
        face="top",
    )
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=90.0,
    rim=dict(
        bottom_r=166.0,
        bottom_h=3.0,
        lip_r=164.6,
        cone_bottom_h=6.55,
        cone_top_r=151.75,
        cone_top_h=16.9,
        chamfer_top_r=149.4,
        top_h=19.45,
    ),
    strobe=dict(
        rows=[dict(r_top_view=r, count=n, dot_mm=b, first_deg=ph, reads=t) for r, n, ph, b, _, t in ROWS],
        rise_mm=0.5,
        lit="blue beside the power knob",
    ),
    slipmat=dict(dia=295.0, top_h=21.05, thickness=1.6, ring_r=139.3, ring_w=4.3, color="#19191a"),
    manual_ref="22",
)
P.place("slip_mat", "deck.slip_mat", CX, CY, s5(106.45), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=106.45)
QX, QY = t1(27.88), t1(280.6)
P.put(
    "power_sleeve",
    "deck.power",
    (QX, QY),
    "deck",
    "POWER knob",
    face_dia=21.7,
    cap_dia=25.0,
    legend="OFF to ON arc and POWER on the knob",
    manual_ref="21",
)
P.place("power_cap", "deck.power.cap", QX, QY, H, parent="deck.power")
P.put(
    "strobe_window",
    "deck.strobe_light",
    (QX, QY),
    "deck",
    "Strobe light",
    arc=dict(centre=[27.88, 280.6], r=14.5, from_deg=-61, to_deg=29.5),
)
SX, SY = t1(34.3), t1(324.08)
P.place("start_ring", "deck.start_ring", SX, SY, H - 1.5)
P.put(
    "start_cap",
    "deck.start_stop",
    (SX, SY),
    "deck",
    "START/STOP",
    cap_text="START STOP",
    hole_dia=31.8,
    bezel_dia=36.2,
    manual_ref="20",
)
for n, a in ((33, 67.37), (45, 89.34)):
    P.put("speed_key", f"deck.speed_{n}", (t1(a), t1(332.0)), "deck", f"Speed {n}", legend=str(n), manual_ref="19")
P.put("light_socket", "deck.light_socket", (t1(259.45), t1(334.5)), "deck", "Target light socket", manual_ref="18")
P.place(
    "target_light",
    "deck.target_light",
    t1(259.45),
    t1(334.5),
    s5(90.4, "pushed onto the socket", 0.5),
    parent="deck.light_socket",
)
P.put("adjust_knob", "deck.start_adjust", (t1(293.5), t1(334.5)), "deck", "START time", label="START", manual_ref="17")
P.put("adjust_knob", "deck.brake_adjust", (t1(313.5), t1(334.5)), "deck", "BRAKE time", label="BRAKE", manual_ref="17")
P.put(
    "round_key",
    "deck.reverse",
    (photo(341.4, "G1+S07+S08", "drawn at 341.0, 0.6 more on the photos", 0.3), t1(334.57)),
    "deck",
    "REV",
    label="REV",
    cap_icon="reverse",
    manual_ref="16",
)
P.put(
    "round_key",
    "pitch.quartz_lock",
    (t1(378.0), t1(304.0)),
    "pitch",
    "QUARTZ LOCK",
    label="QUARTZ LOCK",
    cap_text="Q",
    manual_ref="15",
)
P.put("round_key", "pitch.range", (t1(413.0), t1(181.0)), "pitch", "TEMPO RANGE", cap_text="TEMPO RANGE", manual_ref="11")
for n, a in ((8, 404.9), (16, 412.95), (50, 420.9)):
    P.put("range_led", f"pitch.led_{n}", (t1(a), t1(166.75)), "pitch", f"Range +-{n} %", label=str(n))
P.put(
    "zero_led",
    "pitch.zero_led",
    (photo(390.6, "S07+S08", None, 0.3), photo(259.9, "S07+S08", None, 0.4)),
    "pitch",
    "Light at 0 %",
    manual_ref="14",
)
P.place("ep_seat", "deck.ep_seat", t1(35.4), t1(34.8), H - 4.0)
P.put("ep_adaptor", "deck.ep_adaptor", (t1(35.4), t1(34.8)), "deck", "45 rpm adapter", z_base=H - 3.8, h=0.7, manual_ref="23")
P.place("pitch_plate", "pitch.plate", t1(413.0), t1(259.0), H - 4.3)
P.put(
    "pitch_cap",
    "pitch.fader",
    (t1(413.0), t1(259.2)),
    "pitch",
    "Pitch slider",
    slot=dict(x=413.0, y0=203.6, y1=314.4, w=3.2),
    travel_mm=100.1,
    range="+-8, 16, 50 %",
    orientation="vertical",
    manual_ref="14",
)

# ---- placement: tonearm --------------------------------------------------------------------------------------------------
on = lambda q, i, x, y, zz, **k: P.place(
    q,
    i,
    t1(round(float(x), 3)),
    t1(round(float(y), 3)),
    photo(
        round(zz + (AZ if i != "tonearm.height_ring.ring" else 0), 3),
        "G5+MREAR+S07",
        "side view less 0.6 mm: height of the arm on the photographed units" if i != "tonearm.height_ring.ring" else None,
        0.6,
    ),
    **k,
)


def turned_in(x, y, a=REST):  # a point of the drawing after the arm is turned into its rest
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    dx, dy = x - float(PX), y - float(PY)
    return float(PX) + dx * c - dy * s, float(PY) + dx * s + dy * c


def along(a):
    return [round(-math.sin(math.radians(a)), 5), round(math.cos(math.radians(a)), 5), 0]


arm = lambda q, i, x, y, zz, **k: on(q, i, *turned_in(x, y), zz, **k)
FWD, BACK, SH = along(REST), [-v for v in along(REST)], along(REST + OFFS)
on("height_ring", "tonearm.height_ring.ring", PX, PY, 87.0)
P.place("arm_base", "tonearm.base", PX, PY, est(87.0, "under the plate", 3), parent="tonearm.height_ring.ring")
on("turret", "tonearm.turret", PX, PY, 99.4, parent="tonearm.base")
on("arm_bracket", "tonearm.bracket", PX, PY, 99.4, rot=37.5, parent="tonearm.base")
on("gimbal", "tonearm.gimbal", PX, PY, 111.3, rot=30 + REST, parent="tonearm.bracket")
c, s = math.cos(math.radians(30 + REST)), math.sin(math.radians(30 + REST))
on("pivot_screw", "tonearm.pivot_screw_top", PX, PY, 145.4, rot=20, parent="tonearm.bracket", face="top")
on(
    "pivot_screw",
    "tonearm.pivot_screw_right",
    float(PX) + 23.3 * c,
    float(PY) + 23.3 * s,
    124.0,
    axis=[c, s, 0],
    rot=20,
    parent="tonearm.gimbal",
)
on(
    "pivot_screw",
    "tonearm.pivot_screw_left",
    float(PX) - 23.3 * c,
    float(PY) - 23.3 * s,
    124.0,
    axis=[-c, -s, 0],
    rot=70,
    parent="tonearm.gimbal",
)
on("antiskate_beam", "tonearm.anti_skating.housing", 416.6, 96.7, 99.4, parent="tonearm.base")
on("antiskate_knob", "tonearm.anti_skating.knob", 416.6, 96.7, 104.3, parent="tonearm.anti_skating.housing")
P.place(
    "height_lock",
    "tonearm.height_lock.lever",
    photo(397.5, "L13", "the top view gives 395.5", 1.2),
    photo(78.6, "L13", "the top view gives 79.0", 1.2),
    photo(99.4 + AZ, "S14", None, 0.8),
    parent="tonearm.base",
)
on("lifter_seat", "tonearm.lift.seat", 393.8, 111.0, 99.4, parent="tonearm.base")
on("lift_lever", "tonearm.lift.lever", 397.6, 109.5, 102.9, parent="tonearm.lift.seat")
on("lift_bar", "tonearm.lift.bar", PX, PY, 99.4, parent="tonearm.base")
NX, NY = 387.0, 259.6
HX, HY = NX - 15.0 * math.sin(math.radians(OFFS)), NY + 15.0 * math.cos(math.radians(OFFS))
arm("arm_body", "tonearm.body", PX, 72.9, 124.0, axis=FWD, parent="tonearm.gimbal")
arm("arm_tube", "tonearm.tube", PX, 121.0, 124.0, rot=REST, parent="tonearm.body")
arm("locking_nut", "tonearm.locking_nut.nut", NX, NY, 124.0, axis=SH, parent="tonearm.tube")
arm("headshell", "tonearm.headshell.shell", HX, HY, 126.5, rot=REST + OFFS, parent="tonearm.locking_nut.nut")
for k, u in ((1, 4.0), (2, 9.6)):
    arm(
        "tube_screw",
        f"tonearm.tube_screw_{k}",
        NX + u * math.sin(math.radians(OFFS)),
        NY - u * math.cos(math.radians(OFFS)),
        119.3,
        face="bottom",
        parent="tonearm.tube",
    )
arm("rear_shaft", "tonearm.rear_shaft", PX, 72.8, 124.0, axis=BACK, parent="tonearm.body")
arm("pressure_ring", "tonearm.pressure_ring", PX, 65.0, 124.0, axis=BACK, parent="tonearm.counterweight")
arm("counterweight", "tonearm.counterweight", PX, 56.3, 124.0, axis=BACK, parent="tonearm.rear_shaft")
arm("weight_band", "tonearm.weight_band", PX, 43.6, 124.0, axis=BACK, parent="tonearm.counterweight")
RX, RYY = photo(375.7, "S07+S08+S14", None, 0.6), t1(145.3)
on("rest_holder", "tonearm.rest_holder", RX, RYY, 99.7, parent="tonearm.base")
on("arm_rest", "tonearm.arm_rest.rest", RX, RYY, 107.5, parent="tonearm.rest_holder")
TX, TY = turned_in(381.1, 145.6)
on("arm_clamp", "tonearm.arm_clamp.strap", TX, TY, 124.0, rot=REST - 16, parent="tonearm.arm_rest.rest")
P.place("power_cable", "power_cable", 200, -60, 0, shown=False)
P.place("rca_cable", "rca_cable", 280, -60, 0, shown=False)
G = lambda i, name, type, at, pieces, **k: P.control_of(
    pieces, i, tuple(t1(round(float(v), 2)) for v in at), "tonearm", name, type, src="G1", **k
)
mid = lambda u, x=float(PX): turned_in(x, u)
SHM = turned_in(HX - 25.7 * math.sin(math.radians(OFFS)), HY + 25.7 * math.cos(math.radians(OFFS)))
NM = turned_in(NX - 7.5 * math.sin(math.radians(OFFS)), NY + 7.5 * math.cos(math.radians(OFFS)))
G(
    "tonearm.arm",
    "Tone arm (S-shaped, static balance)",
    "tonearm",
    (PX, PY),
    ["tonearm.base", "tonearm.turret", "tonearm.bracket", "tonearm.gimbal", "tonearm.body", "tonearm.tube", "tonearm.rear_shaft"],
    dia=94.6,
    h=56.3,
    tonearm={
        "kind": "S-shaped tube, gimbal bearing, static balance, detachable headshell",
        "pivot": {"x": 377.42, "y": 91.41},
        "effective_length_mm": 230,
        "overhang_mm": 15,
        "offset_angle_deg": 22.3,
        "rest_deg": 7.4,
        "pivot_to_spindle_mm": {"measured": 214.7},
        "headshell_axis_deg": -35.2,
        "arm_axis_h_mm": 36.4,
        "top_h_mm": 56.3,
        "tube_dia_mm": 9.5,
        "tube_path_rest_xy": {
            "points": [
                [377.42, 91.41],
                [373.61, 120.75],
                [373.11, 124.72],
                [372.88, 128.72],
                [372.78, 132.94],
                [372.83, 136.23],
                [373.62, 142.67],
                [375.1, 152.04],
                [376.01, 157.98],
                [376.9, 163.91],
                [377.79, 169.85],
                [378.7, 175.77],
                [379.59, 181.71],
                [380.48, 187.64],
                [381.39, 193.57],
                [382.34, 199.5],
                [383.29, 205.41],
                [383.7, 211.4],
                [383.67, 217.4],
                [383.01, 223.37],
                [381.77, 229.23],
                [379.97, 234.95],
                [377.85, 240.56],
                [374.76, 245.7],
                [371.34, 250.63],
                [365.26, 259.43],
            ]
        },
        "rear_stub": {"dir_xy": [0.129, -0.992], "length_mm": 60.0, "dia_mm": 14.0},
        "counterweight": {
            "centre_behind_pivot_mm": 46.0,
            "dia_mm": 29.7,
            "length_mm": 21.8,
            "pressure_ring": {"dia_mm": 30.7, "len_mm": 8.7},
        },
        "gimbal_yoke": {"len_mm": 46.0, "w_mm": 10.0, "bottom_h_mm": 23.7, "yaw_deg": 37.4, "top_h_mm": 50.7},
        "turret": {"dia_mm": 31.4, "h_mm": 23.6},
        "height_ring": {"dia_mm": 94.6, "h_mm": 11.1, "scale": "0 to 6 mm", "range_mm": 6},
        "headshell": {
            "root_xy": [356.61, 271.69],
            "nut_dia_mm": 14.2,
            "nut_len_mm": 15.0,
            "plate_len_mm": 51.4,
            "plate_w_mm": 20.6,
            "plate_t_mm": 4.05,
            "finger_lift_len_mm": 21.3,
        },
        "arm_rest": {"x": 375.7, "y": 145.3, "top_h_mm": 49.0},
    },
    manual_ref="12",
)
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    mid(45.4),
    ["tonearm.counterweight", "tonearm.weight_band"],
    dia=29.7,
    h=49.7,
    part_of="tonearm.arm",
    manual_ref="6",
)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    mid(60.6),
    ["tonearm.pressure_ring"],
    dia=30.7,
    h=49.7,
    part_of="tonearm.arm",
)
G(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    SHM,
    ["tonearm.headshell.shell"],
    w=20.6,
    d=51.4,
    h=40.9,
    rotation_deg=round(REST + OFFS, 1),
    part_of="tonearm.arm",
)
G(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    NM,
    ["tonearm.locking_nut.nut"],
    dia=14.2,
    h=41.4,
    part_of="tonearm.arm",
    manual_ref="13",
)
G(
    "tonearm.height_ring",
    "Arm height ring",
    "arm_height_ring",
    (PX, PY),
    ["tonearm.height_ring.ring"],
    dia=94.6,
    h=11.1,
    scale="0 to 6 mm",
    manual_ref="7",
)
G(
    "tonearm.height_lock",
    "Arm height lock",
    "tonearm_lock",
    (397.5, 78.6),
    ["tonearm.height_lock.lever"],
    dia=9.5,
    h=13.7,
    base_z=9.7,
)
G(
    "tonearm.anti_skating",
    "Anti-skating dial",
    "tonearm_dial",
    (416.6, 96.7),
    ["tonearm.anti_skating.knob", "tonearm.anti_skating.housing"],
    dia=23.0,
    h=20.6,
    base_z=14.6,
    scale="0 to 3",
    manual_ref="8",
)
G(
    "tonearm.lifter_lever",
    "Lift lever",
    "cue_lever",
    (397.6, 109.5),
    ["tonearm.lift.lever", "tonearm.lift.seat"],
    tip=dict(x=410.0, y=138.0),
    w=13.5,
    d=30.0,
    h=42.1,
    manual_ref="9",
)
G(
    "tonearm.arm_lifter",
    "Arm lift",
    "arm_lift",
    (360.8, 112.5),
    ["tonearm.lift.bar"],
    dia=9.6,
    h=24.1,
    curve_r_mm=31.6,
    manual_ref="9",
)
G(
    "tonearm.arm_rest",
    "Arm rest",
    "arm_rest",
    (RX, RYY),
    ["tonearm.arm_rest.rest", "tonearm.rest_holder"],
    dia=9.7,
    h=46.9,
    manual_ref="10",
)
G(
    "tonearm.arm_clamper",
    "Arm clamp",
    "arm_clamp",
    (TX, TY),
    ["tonearm.arm_clamp.strap"],
    w=17.8,
    d=2.3,
    h=41.3,
    part_of="tonearm.arm_rest",
    manual_ref="10",
)

# ---- printing ------------------------------------------------------------------------------------------------------------
WH = "#e6e6e6"


def say(t, x0, y0, x1, y1, src="G1", **k):
    P.print(
        "printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(k.pop("size", y1 - y0), 2), color=k.pop("color", WH), **k
    )


def bar(a, b, w, src="G1", **k):
    P.print(
        "printed_line",
        [
            min(a[0], b[0]) - (w / 2 if a[0] == b[0] else 0),
            min(a[1], b[1]) - (w / 2 if a[1] == b[1] else 0),
            max(a[0], b[0]) + (w / 2 if a[0] == b[0] else 0),
            max(a[1], b[1]) + (w / 2 if a[1] == b[1] else 0),
        ],
        src,
        points=[list(a), list(b)],
        line_mm=w,
        color=k.pop("color", WH),
        **k,
    )


def arc_text(t, c, r, a0, a1, h, src="G1", **k):
    P.print(
        "printed_arc_text",
        [round(c[0] - r - h, 2), round(c[1] - r - h, 2), round(c[0] + r + h, 2), round(c[1] + r + h, 2)],
        src,
        text=t,
        centre=[round(float(v), 3) for v in c],
        r_mm=r,
        from_deg=round(a0, 2),
        to_deg=round(a1, 2),
        size_mm=h,
        color=k.pop("color", WH),
        **k,
    )


rad = lambda r, a, c: [round(c[0] + r * math.sin(math.radians(a)), 2), round(c[1] - r * math.cos(math.radians(a)), 2)]
P.brand([372.3, 340.3, 409.8, 347.5], "G1", "maker logo")
say("STA", 413.2, 342.9, 425.4, 347.5, note="model name")
for t, a in (("8", 404.9), ("16", 412.95), ("50", 420.9)):
    w = 0.85 if len(t) == 1 else 1.7
    say(t, a - w, 161.9, a + w, 164.1)
say("TEMPO", 408.2, 179.1, 417.8, 181.0, level=2.12)
say("RANGE", 408.2, 181.3, 417.8, 183.2, level=2.12)
say("QUARTZ", 372.1, 315.6, 383.9, 317.6)
say("LOCK", 374.0, 318.3, 382.0, 320.3)
say("Q", 375.7, 301.6, 380.8, 306.6, level=2.12, note="round letter Q")
say("START", 288.9, 345.3, 298.0, 347.4)
say("BRAKE", 308.7, 345.3, 318.3, 347.4)
say("REV", 338.1, 345.4, 343.8, 347.5)
P.print(
    "printed_path",
    [338.4, 332.0, 343.4, 337.4],
    "G1",
    points=[rad(2.35, a, (340.9, 334.7)) for a in range(75, -196, -15)][::-1],
    line_mm=0.9,
    level=2.12,
    color=WH,
    note="round arrow, open at the lower right",
)
P.print(
    "printed_icon",
    [340.7, 334.9, 343.6, 337.6],
    "G1",
    icon="arrow head",
    outline=[[340.7, 336.0], [343.5, 334.9], [343.3, 337.6]],
    level=2.12,
    color=WH,
)
for a in (293.5, 313.5):
    bar((a, 326.5), (a, 328.1), 0.55)
    P.print("printed_dots", [a - 0.9, 330.9, a + 0.9, 332.7], "G1", points=[[a, 331.8]], dot_mm=1.7, level=2.6, color=WH)
    for sg in (-1, 1):
        b, e = [round(a + sg * 3.95, 2), 339.4], [round(a + sg * 5.2, 2), 340.7]
        P.print("printed_line", [min(b[0], e[0]), 339.4, max(b[0], e[0]), 340.7], "G1", points=[b, e], line_mm=0.55, color=WH)
say("33", 64.6, 330.5, 69.5, 333.6, level=2.12)
say("45", 86.7, 330.5, 91.6, 333.6, level=2.12)
say("START", 26.8, 320.1, 41.2, 323.2, level=3.03)
bar((26.6, 324.05), (41.5, 324.05), 0.4, level=3.03)
say("STOP", 26.8, 325.0, 41.2, 328.2, level=3.03)
PW = (27.88, 280.6)
arc_text("OFF", PW, 8.0, -85, -55, 1.9, level=25.3)
arc_text("ON", PW, 8.0, 61, 84, 1.9, level=25.3)
arc_text("POWER", PW, 9.7, 210, 150, 1.9, level=25.3, reads="from outside")
P.print(
    "printed_path",
    [18.0, 270.7, 36.9, 276.0],
    "G1",
    points=[rad(10.0, a, PW) for a in range(-54, 55, 6)],
    line_mm=0.35,
    level=25.3,
    color=WH,
    note="arc from OFF to ON",
)
for sg in (-1, 1):
    P.print(
        "printed_icon",
        [round(PW[0] + sg * 8.1 - 1, 2), 273.0, round(PW[0] + sg * 8.1 + 1, 2), 276.2],
        "G1",
        icon="arrow head",
        outline=[rad(9.6, sg * 45, PW), rad(10.7, sg * 45, PW), rad(10.0, sg * 57, PW)],
        level=25.3,
        color=WH,
    )
# strobe key beside the power knob: turned 45 degrees, reads toward the lower right
Q45 = math.sqrt(0.5)


def turned(t, x, y, length, h, **k):  # x, y = left end of the base line
    R_ = 80.0
    half = math.degrees(length / R_)
    mx, my = x + Q45 * length / 2, y + Q45 * length / 2
    arc_text(t, (mx - R_ * Q45, my + R_ * Q45), R_, 45 - half / 2, 45 + half / 2, h, **k)


for t, x, y, d, ln in (
    ("+7.2", 47.5, 286.4, 0.9, 4.6),
    ("+3.3", 45.05, 288.85, 0.9, 4.6),
    ("0", 42.6, 291.2, 2.1, 1.3),
    ("-3.3", 40.15, 293.8, 0.9, 4.6),
):
    P.print("printed_dots", [x - d / 2, y - d / 2, x + d / 2, y + d / 2], "G1", points=[[x, y]], dot_mm=d, color=WH)
    g = 1.1 if t != "0" else 2.0
    turned(t, x + g * Q45 - 0.7 * Q45, y + g * Q45 + 0.7 * Q45, ln, 1.5)
P.print(
    "printed_path",
    [46.4, 292.0, 54.0, 299.9],
    "G1",
    points=[[45.2, 298.7], [46.6, 300.0], [48.9, 297.6]],
    line_mm=0.3,
    color=WH,
    note="bracket",
)
P.print(
    "printed_path",
    [51.3, 291.5, 54.0, 295.2],
    "G1",
    points=[[52.4, 291.3], [53.8, 292.7], [51.4, 295.1]],
    line_mm=0.3,
    color=WH,
    note="bracket",
)
turned("%", 49.0, 296.0, 2.0, 1.9)
bar((399.8, 209.15), (399.8, 309.25), 0.3, note="scale line")
for k in range(17):
    y = round(209.2 + 6.253 * k, 2)
    bar((396.9, y), (399.95, y), 0.3)
bar((392.3, 209.2), (394.5, 209.2), 0.3, note="minus")
bar((392.3, 309.2), (394.5, 309.2), 0.3, note="plus")
bar((393.4, 308.1), (393.4, 310.3), 0.3, note="plus")
pass
P.print(
    "printed_arc",
    [38.5, 34.5, 321.5, 317.5],
    "G1",
    centre=[180.0, 176.0],
    r_outer=141.5,
    arcs=[dict(a0=0, a1=360, w0=4.3, w1=4.3)],
    level=21.05,
    color="#ececec",
    note="ring on the slip mat",
)
P.brand([69.5, 168.0, 152.0, 181.5], "G1", "maker logo on the slip mat", level=21.05)
P.print(
    "printed_icon",
    [401.5, 95.1, 404.4, 98.6],
    "G1",
    icon="triangle",
    outline=[[401.5, 95.1], [401.5, 98.6], [404.4, 96.85]],
    level=18.95,
    color="#2b2b2c",
    note="raised, black",
)
for n in range(7):  # height scale on the flat top of the ring, seen between ring and base plate
    a = 216.0 - 29.33 * n
    m, e, w = rad(36.4, a, (PX, PY)), rad(37.9, a, (PX, PY)), rad(39.5, a, (PX, PY))
    P.print(
        "printed_line",
        [min(m[0], e[0]) - 0.2, min(m[1], e[1]) - 0.2, max(m[0], e[0]) + 0.2, max(m[1], e[1]) + 0.2],
        "L13",
        points=[m, e],
        line_mm=0.4,
        level=11.15,
        color=WH,
        note="mark of the height scale",
    )
    P.print(
        "printed_text",
        [round(w[0] - 0.8, 2), round(w[1] - 0.8, 2), round(w[0] + 0.8, 2), round(w[1] + 0.8, 2)],
        "L13",
        text=str(n),
        size_mm=1.5,
        level=11.15,
        color=WH,
        turn_deg=round(a, 1),
        note="reads from outside the ring; 0, 2, 3 and 6 are seen, the others follow the same step",
    )
    if n < 6:
        h = rad(36.9, a - 14.67, (PX, PY))
        P.print(
            "printed_dots",
            [h[0] - 0.25, h[1] - 0.25, h[0] + 0.25, h[1] + 0.25],
            "L13",
            points=[h],
            dot_mm=0.5,
            level=11.15,
            color=WH,
        )
R1 = lambda t, x0, x1, z0, z1, **k: P.print(
    "printed_text", [x0, z0, x1, z1], "G4", face="rear", text=t, size_mm=round(z1 - z0, 2), color=WH, **k
)
for t, a, z in (("R", 317.1, 42.6), ("L", 303.1, 42.6), ("R", 255.5, 42.6), ("L", 241.6, 42.6)):
    R1(t, a - 0.8, a + 0.8, z - 1.0, z + 1.0)
R1("LINE OUT 1", 302.4, 318.0, 38.5, 40.6)
R1("LINE OUT 2", 240.7, 256.3, 38.5, 40.6)
R1("PH", 287.6, 290.6, 40.8, 42.9)
R1("LN", 282.6, 285.4, 40.8, 42.9)
R1("AC IN~", 148.2, 157.7, 38.9, 41.0)
R1("230V", 130.3, 136.9, 51.0, 53.1)
R1("115V", 119.4, 126.0, 51.0, 53.1)
P.print(
    "printed_line", [263.2, 36.5, 263.7, 62.2], "G4", face="rear", points=[[263.45, 36.5], [263.45, 62.2]], line_mm=0.45, color=WH
)
P.print(
    "printed_line", [288.7, 42.9, 289.1, 46.4], "G4", face="rear", points=[[288.9, 42.9], [288.9, 46.4]], line_mm=0.35, color=WH
)
P.print(
    "printed_line", [284.7, 42.9, 285.1, 46.4], "G4", face="rear", points=[[284.9, 42.9], [284.9, 46.4]], line_mm=0.35, color=WH
)
P.print("printed_icon", [138.9, 42.6, 147.4, 51.6], "G4", face="rear", icon="crossed-out waste bin", color=WH)
P.print(
    "printed_line",
    [138.8, 39.0, 146.6, 40.9],
    "G4",
    face="rear",
    points=[[138.8, 39.95], [146.6, 39.95]],
    line_mm=1.9,
    color=WH,
    note="bar below the bin",
)

LB = lambda t, x0, z0, x1, z1, col="#e6e6e6": P.print(
    "printed_text", [x0, z0, x1, z1], "L15", face="rear", text=t, size_mm=round((z1 - z0) * 0.8, 2), color=col, level=0.1
)
P.print(
    "printed_box",
    [398.5, 48.0, 438.2, 69.0],
    "MREAR",
    face="rear",
    fill="#f4f4f6",
    color="#f4f4f6",
    corner_r=2.0,
    note="white sticker",
)
for t, *b in (
    ("This device complies with Part 15 of the FCC Rules.", 401.9, 65.0, 440.3, 67.2),
    ("Operation is subject to the following two conditions:", 401.8, 61.9, 440.3, 64.0),
    ("(1) this device may not cause harmful interference, and", 399.1, 58.7, 440.1, 60.9),
    ("(2) this device must accept any interference received,", 400.3, 55.5, 440.0, 57.7),
    ("including interference that may cause undesired", 401.3, 52.4, 437.6, 54.6),
    ("operation.", 427.9, 49.3, 437.6, 51.4),
):
    LB(t, b[0], b[1] + 0.4, b[2] - 3.3, b[3] + 0.4, col="#4a4a4c")
P.print(
    "printed_box",
    [6.5, 56.3, 53.0, 68.3],
    "L15",
    face="rear",
    fill="#0c0c0d",
    color="#0c0c0d",
    corner_r=1.0,
    note="black rating plate",
)
P.brand([35.4, 64.1, 51.8, 67.4], "L15", "maker logo on the rating plate", face="rear")
for t, *b in (
    ("MODEL NO.: STA", 18.6, 64.0, 34.1, 65.8),
    ("PROFESSIONAL HIGH TORQUE TURNTABLE", 17.0, 61.6, 52.0, 63.5),
    ("VOLTAGE  AC115/230V~ 60/50Hz  11W", 17.1, 59.2, 51.9, 61.2),
    ("Designed in Florence [Italy]  MADE IN CHINA", 12.6, 56.9, 51.9, 58.8),
    ("CE", 8.1, 60.1, 15.8, 65.3),
):
    LB(t, *b)
P.print(
    "printed_box",
    [11.8, 46.1, 49.1, 55.1],
    "L15",
    face="rear",
    fill="#f6f6f7",
    color="#f6f6f7",
    corner_r=0.3,
    note="white sticker for the serial number; leave it blank",
)

AK = (416.6, 96.7)
arc_text("ANTI-SKATING", AK, 7.2, -62, 60, 1.6, level=22.75)
P.print(
    "printed_dots",
    [408.6, 94.4, 409.4, 95.2],
    "G1",
    points=[[409.0, 94.8]],
    dot_mm=0.8,
    level=22.75,
    color=WH,
    note="dot beside the 0",
)
for t, a in (("0", -77), ("3", 77), ("2", 140), ("1", 203)):
    arc_text(t, AK, 4.9, a - 6, a + 6, 1.4, level=22.75)
for k in range(26):
    a, long = 77 + 6.3 * k, k in (0, 5, 10, 15, 20, 25)
    bar(rad(7.3 if long else 7.8, a, AK), rad(9.0, a, AK), 0.25, level=22.75)


# ---- pictures, cameras, words --------------------------------------------------------------------------------------------
if os.path.exists(os.path.join(P.raw, "work/flat.json")):
    P.flat_file("TOPS", "work/flat.json")
for k, f in (("S07", "cam-s07"), ("S08", "cam-s08"), ("S14", "cam-s14"), ("HERO", "cam-hero"), ("MREAR", "cam-rear")):
    if os.path.exists(os.path.join(P.raw, f"work/{f}.json")):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "No picture of the underside (bottom) was found: looked on the maker page, in the review, in the user guide, in five shops or on a used listing (the used one with 13 pictures is on a site that refuses our tool): ends of the tray, vents, screws and what is printed below are missing or estimates.",
    "Left and right end: no photo straight from an end was found; the side view of the user guide (11.8 px per mm) shows the right end, the left end is taken as its mirror image.",
    "No service manual, exploded view or spare part shop for this model was found.",
    "A cartridge is not supplied, so none is built.",
    "The side view of the user guide is one drawing for LTA and STA and shows the straight arm; case, feet, platter, ring, bearing and weight of it were laid over photos of the STA and agree within about 0.5 mm. Heights above the case are less sure than places on it: the review photos are taken from far above, and two fits of equal quality (with and without the case edges) differ by 1.1 mm at the platter and 2.6 mm at the arm. The nearly level rear picture of the maker, solved from the case alone, decides for the drawing: platter 0.2 (+-0.4), arm 0.7 (+-0.6), spindle top 3.3 (+-0.8) mm lower than drawn; the fit with case edges gives 0.4, 0.4 and 2.4.",
    "The strobe lamp stands about 2 mm lower on the rear picture than drawn (it slides in its socket); the drawn height is kept.",
    "The perspective picture of the maker (HERO) has a strong lens distortion (k1 -0.05): a render without it lies up to 15 mm off at the left edge of the case, so use HERO for looks, not for sizes there.",
    "Printing and platter lie about 0.5 mm further left on the case than drawn (photos S07, S08); the drawn places are kept.",
    "Drawn and photographed unit differ in the length of the spindle: 17.0 against 14 to 15 mm; the photos are used.",
]
P.brief = dict(
    summary="A flat black direct drive turntable: a lid with straight walls over a leaning lower case on four big round feet, a platter with a steep 41 degree strobe band, a long satin black S-shaped tonearm with a black shell.",
    start_from="pioneer-dj-plx-500 for the kinds of pieces; every size here comes from the drawings and photos of this unit. The sister unit mixars-lta shares everything but the arm tube, the scale on the anti-skating dial and the model name.",
    new_shapes=[
        "S-shaped tube: 148 mm long, 9.5 mm thick, one path in one plane.",
        "Steep strobe cone with four rows of 168, 174, 180 and 186 dots.",
        "Height ring with 18 dimples and a sunk plate in it.",
        "Turned gimbal under a bent bracket.",
        "Target light on a socket like an RCA plug.",
    ],
)
P.play = [
    "The platter turns clockwise, with REV the other way.",
    "The arm turns about the pivot; the stylus is 230 mm away from it and passes the spindle by 15 mm.",
    "In the rest the arm is turned 7.4 degrees to the left of the drawn position.",
    "The pitch slider moves 100 mm; Q holds the speed at 0 %.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
