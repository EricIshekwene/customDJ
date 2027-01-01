"""Reloop RP-5000 MK4 packet. Run:  /home/user/envs/measure/bin/python tools/packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("reloop-rp-5000-mk4", raw=os.environ.get("RAW", "/home/user/raw/reloop-rp-5000-mk4"), kit=KIT)
M = "manual/Reloop-248057_Reloop_IM.pdf"
P.source("M3", M, page=3, title="Instruction manual V3 2026, p.3: true-to-scale vector top view", tag="drw", tol=0.15)
P.source("M3R", M, page=3, title="Instruction manual V3 2026, p.3: true-to-scale vector rear view", tag="drw", tol=0.15)
P.source("M4", M, page=4, title="Instruction manual V3 2026, p.4: operation")
P.source("M5", M, page=5, title="Instruction manual V3 2026, p.5: technical data")
J = "reloop_248057_Reloop_%s.jpg"
P.source("TP", J % "TP", title="Maker photo, straight-on top view, 1800 px")
P.source("PP", J % "PP", title="Maker photo, three-quarter view, 1800 px")
P.source("FR", J % "FR", title="Maker photo, high front view, 1800 px")
P.source("BA", J % "BA", title="Maker photo, straight-on rear view, 1800 px")
P.source("AB1", J % "AB1", title="Maker photo from the front left with a record and a cartridge, 1800 px")
B_ = "bonedo_%s_Reloop-RP-5000-MK4.%s"
for k, n, t in (
    ("R_TOP", "02", "top view"),
    ("R_BOX", "05", "platter taken off, motor well, parts in the box"),
    ("R_FRONT", "06", "front, low"),
    ("R_RIGHT", "07", "right end, low"),
    ("R_LEFT", "08", "left end, low"),
    ("R_UNDER", "09", "underside"),
    ("R_REAR", "10", "socket panel close up"),
    ("R_START", "12", "power knob, start button and speed keys close up"),
    ("R_RESET", "14", "reset button, tempo slider and keys close up"),
    ("R_LIGHT", "15", "stylus light close up"),
    ("R_PLAT", "17", "platter from below on a scale"),
    ("R_18", "18", "three-quarter view with a red cartridge"),
):
    P.source(k, B_ % (n, "png"), title="Real photo (bonedo.de test), " + t)
P.source(
    "CU2", "co_248057_reloop_mi_rp-5000-mk4_closeup02.jpg", title="Maker mood photo, front right close up, 3800 px (early unit)"
)
P.source(
    "CU1", "co_248057_reloop_mi_rp-5000-mk4_closup01.jpg", title="Maker mood photo, front right close up, 3800 px (early unit)"
)
P.source("PAGE", url="https://www.reloop.com/reloop-rp-5000-mk4", title="Maker product page", kind="page")
P.source(
    "TEST",
    url="https://www.bonedo.de/artikel/reloop-rp-5000-mk4-dj-plattenspieler-im-test/",
    title="Test with 18 real photos, bonedo.de",
    kind="page",
)
P.source(
    "FAM",
    url="https://www.pioneerdj.com/en/product/dj-players-turntables/plx-500/",
    title="Pioneer DJ PLX-500, measured packet of a unit from the same tonearm family",
    kind="page",
)
T, R = P.drawing("work/top.json", "M3"), P.drawing("work/rear.json", "M3R")
t8, r9 = (lambda v, how=None, tol=0.15: drw(v, "M3", how, tol)), (lambda v, how=None, tol=0.15: drw(v, "M3R", how, tol))
und = lambda v, how="underside photo, camera solved on feet, hinge mounts and front edge (1.7 px)", tol=0.8: photo(
    v, "R_UNDER", how, tol
)
end = lambda v, how="three low photos of front and both ends solved together with the underside", tol=0.4: photo(
    v, "R_RIGHT+R_LEFT+R_FRONT+R_UNDER", how, tol
)
two = lambda v, how="both angled maker photos, cameras solved on the strobe dots", tol=0.4: photo(v, "PP+FR", how, tol)
fam = lambda v, how="same arm family: PLX-500 number, looks the same in PP, AB1 and R_FRONT", tol=0.8: est(v, how, tol)
z = lambda v: round(float(v), 3)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(450, "M5"), t8(352.0, "outline of the top plate; 353.5 with the two cover mounts")
H = r9(87.7, "printed top face above the desk; the drawing is 142.70 high in all, as published", 0.1)
CX, CY = t8(179.0, "platter circles", 0.05), t8(176.0, "platter circles", 0.05)
PX, PY, AX = (
    t8(378.41, "arm base circles", 0.05),
    t8(95.81, "arm base circles", 0.05),
    r9(122.9, "middle of the weight and its bore"),
)
FX, FY = (r9(36.9), r9(413.1)), (end(40.8), end(311.4))
FEET = [(FX[0], FY[0]), (FX[1], FY[0]), (FX[0], FY[1]), (FX[1], FY[1])]
P.identity = dict(
    brand="Reloop",
    model="RP-5000 MK4",
    maker="Global Distribution GmbH & Co. KG (Reloop)",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=photo(2026, "M3", "manual V3 dated 2026; shop tests of January 2026", 1),
    status="on sale",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    r9(26.1, "top of the feet, where the round sockets of the case begin"),
    corner_r=t8(2.51, "outer corners of the top plate"),
    published=dict(
        width_mm=W,
        depth_mm=pub(353.5, "M5", "includes the dust cover mounts at the rear, 1.5 mm"),
        height_mm=pub(142.7, "M5", "to the pivot screw on the tonearm"),
        weight_kg=pub(8.0, "M5"),
    ),
    measured=dict(
        case_bottom_above_desk_mm=r9(30.1),
        tray_bottom_above_desk_mm=r9(18.1),
        overall_height_mm=r9(142.7, "pivot screw on top of the arm bracket"),
        edge_bevel_top_mm=t8(1.11),
    ),
    feet=dict(
        count=4,
        dia_mm=55.0,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        diameter_mm=55.0,
        shape="round black rubber foot with a bevelled top on a narrow neck",
    ),
    engine=dict(
        body_color="#1b1b1c",
        face_color="#1b1b1c",
        top_color="#1c1c1d",
        legend_color="#a9a9a9",
        legend_dim_color="#8a8a8a",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="metal or painted board (est)",
        finish="satin black, very fine grain",
        color="#1c1c1d",
        src="R_RESET",
    ),
    dict(part="case", material="moulded resin (est)", finish="fine grain, matt", color="#1b1b1c", src="R_RIGHT"),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright turned lip and shoulder, black strobe band with raised metal dots",
        color="#c3c3c5",
        src="R_START",
    ),
]
P.specs = dict(
    drive="direct drive, 8 poles, 3 phases, brushless DC",
    speeds="33 1/3, 45, 78 rpm",
    tempo_range_pct="+-8, +-16, +-50",
    starting_torque="more than 2.0 kgf cm",
    platter_mm=332,
    tonearm="static balance, S-shaped",
    overhang_mm=15,
    anti_skating_g="0 to 7",
    stylus_force_g="0 to 4",
    cartridge_weight_g="3.5 to 8.5",
    weight_kg=8.0,
    mains="AC 100-240 V, 2 W",
)
P.io = [
    dict(panel="rear", what="PHONO OUT, RCA L and R", count=2),
    dict(panel="rear", what="GND terminal", count=1),
    dict(panel="rear", what="AC inlet IEC C14", count=1),
]
P.check("height of the rear view: desk to pivot screw", 142.70, 142.7, "M3R", 0.1)
P.check("depth: top plate and cover mounts", 352.0 + 1.5, 353.5, "M3", 0.1)
P.check("width of the top view", 450.0, 450, "M3", 0.1)
P.check("platter diameter", 332.0, 332, "M3", 0.1)
P.check("strobe rows against the mains: dots of the first row for 33 1/3 rpm at 50 Hz", 180, 2 * 50 * 60 / 33.3333, "M3", 0.1)
P.check("strobe: dots of the second row for 45 rpm at 50 Hz", 133, 2 * 50 * 60 / 45, "M3", 0.5)

# ---- case ----------------------------------------------------------------------------------------------------------------
SIDE = [
    [22.5, 0],
    [16.1, 1.4],
    [14.1, 2.4],
    [12.3, 3.6],
    [10.6, 4.9],
    [8.9, 6.6],
    [7.5, 8.4],
    [6.1, 10.4],
    [4.8, 12.6],
    [3.8, 15.0],
    [2.9, 17.4],
    [2.1, 20.0],
    [1.4, 25.3],
    [0.5, 52.0],
]
HOLES = [
    (365.4, 16.6),
    (85.0, 16.4),
    (432.2, 103.0),
    (17.7, 103.0),
    (432.4, 243.1),
    (17.8, 243.3),
    (370.4, 327.3),
    (225.1, 326.7),
    (109.8, 327.0),
]
P.part(
    "case",
    "Case",
    "chassis",
    dict(
        w=r9(449.0, "widest line under the top plate; 0.5 inside the plate on each side"),
        d=end(351.0),
        h=r9(52.0, "from 30.1 to 82.1"),
    ),
    dims=dict(
        corner_r=r9(2.5, tol=1),
        lower_edge_run=r9(16.1, "the big round lower edge, run"),
        lower_edge_rise=r9(22.0, "the big round lower edge, rise"),
        recess_x0=r9(131.8),
        recess_x1=r9(318.2),
        recess_top_z=r9(67.1),
        recess_depth=und(52.5, tol=1.5),
        screw_hole_dia=und(11.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[round(max(a - 0.5, 0), 2), b] for a, b in SIDE], w=449.0, d=351.0, r=2.5),
            dict(
                inset=[[27.0, 3.5], [21.0, 5.4], [16.0, 8.6], [12.0, 13.0], [9.0, 19.0], [7.5, 27.0], [6.5, 60.0]],
                w=449.0,
                d=351.0,
                r=2.5,
                cut=True,
            ),
            dict(cyl=[312, 20], at=[-46, 0, 1.0], cut=True),
            dict(
                pts=[[-97.4, -6], [-93.2, 35.0], [-91.2, 37.0], [91.2, 37.0], [93.2, 35.0], [97.4, -6]],
                d=57.0,
                at=[0, -151.5, 0],
                cut=True,
            ),
        ]
        + [dict(cyl=[11.0, 6], at=[round(225 - 225 + a - 225, 2), round(b - 176, 2), -1], cut=True) for a, b in HOLES]
        + [
            dict(
                pts=[
                    [-98.9, -0.1],
                    [-94.7, 35.6],
                    [-92.2, 38.5],
                    [92.2, 38.5],
                    [94.7, 35.6],
                    [98.9, -0.1],
                    [97.4, -0.1],
                    [93.2, 35.0],
                    [91.2, 37.0],
                    [-91.2, 37.0],
                    [-93.2, 35.0],
                    [-97.4, -0.1],
                ],
                d=50.0,
                at=[0, -148.5, 0],
            )
        ],
        c="drw",
        src="M3R+R_RIGHT+R_UNDER",
        tol=0.6,
    ),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#1b1b1c",
    finish="fine grain, matt",
    detail=[
        "Four walls that lean in a little and run into a big round lower edge; front, rear and both ends have the same outline.",
        "At the rear a deep recess, open below, holds the socket panel; two screws sit in its ceiling.",
        "Nine round screw holes in the bottom, 11 mm wide.",
        "In each end a maker sign is cut in as a fine groove: leave that zone blank.",
        "Hollow; walls of about 6.5 mm are an estimate, the well for the platter goes down to about 80 above the desk.",
    ],
    refs=[
        ("M3R", "outline with the round lower edge"),
        ("R_RIGHT", "front and rear outline seen from the end"),
        ("R_LEFT", "the other end"),
        ("R_UNDER", "recess, screw holes, tray"),
        ("R_FRONT", "both ends from the front"),
    ],
    build=[
        "Rounded box from the inset profile.",
        "Hollow it, cut the recess for the sockets from the rear and from below.",
        "Nine holes in the bottom.",
    ],
    unknown=["wall thickness and ribs inside"],
)
P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(w=W, d=D, h=r9(5.1, "from 82.6 to 87.7")),
    dims=dict(
        corner_r=t8(2.51),
        edge_round=t8(1.11, "bright line round the top"),
        gap_below=r9(0.5, "dark gap between plate and case, 82.1 to 82.6"),
        well_dia=photo(336.5, "R_BOX", "opening for the platter, four edges give 336 +- 1.5", 1.5),
    ),
    profile=dict(
        kind="inset",
        inset=[[0.1, 0], [0, 0.2], [0, 4.0], [0.15, 4.5], [0.5, 4.9], [1.11, 5.1]],
        r=2.51,
        c="drw",
        src="M3+M3R",
        tol=0.15,
    ),
    look=dict(type="plate"),
    material="metal or painted board (est)",
    colour="#1c1c1d",
    finish="satin black, very fine grain; the round edge catches a bright line",
    detail=["It lies on the case like a lid; a dark gap of 0.5 mm runs round below it."],
    refs=[
        ("M3", "outline and every opening"),
        ("M3R", "thickness and gap"),
        ("R_RIGHT", "thick plate with its round edge"),
        ("R_RESET", "surface and printing close up"),
    ],
    build=[
        "Plate with a rounded top edge.",
        "Round opening for the platter well, one opening for every control from assembly.json.",
    ],
)
P.part(
    "gap_strip",
    "Dark gap under the top plate",
    "plate",
    dict(w=r9(446.6, "from 1.7 to 448.3"), d=est(348.6, "as far inside as at the ends", 0.5), h=r9(0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-223.3, -174.3], [223.3, -174.3], [223.3, 174.3], [-223.3, 174.3]],
                holes=[[[-217, -168], [217, -168], [217, 168], [-217, 168]]],
                h=0.5,
            )
        ],
        c="drw",
        src="M3R",
        tol=0.2,
    ),
    look=dict(type="plate"),
    material="shadow gap",
    colour="#050505",
    finish="black",
    refs=[("M3R", "dark line"), ("R_RIGHT", "the same")],
    build=["Thin frame set back 1.7 mm."],
)
P.part(
    "platter_well",
    "Well under the platter",
    "plate",
    dict(
        dia=photo(336.5, "R_BOX", "upper edge", 1.5),
        h=photo(7.7, "R_BOX", "floor at about 80 above the desk, judged by the round shape of its edge", 2.0),
    ),
    dims=dict(
        opening_dia=photo(336.5, "R_BOX", None, 1.5),
        floor_dia=photo(306.0, "R_BOX", "round edge of the floor", 3),
        motor_disc_dia=photo(130.0, "R_BOX", "slightly raised disc", 3),
        hub_hole_dia=photo(36.0, "R_BOX", None, 3),
        floor_screw_circle_dia=photo(286.5, "R_BOX", "six screws, 142.3 to 143.7 from the middle", 1.5),
        motor_screw_circle_dia=photo(139.5, "R_BOX", "four screws", 2),
    ),
    profile=dict(
        kind="solids",
        base="floor, about 80 above the desk",
        solids=[
            dict(
                rz=[
                    [153.0, 0.4],
                    [153.6, 0.1],
                    [168.3, 7.5],
                    [168.3, 7.0],
                    [153.0, -1.2],
                    [18.0, -1.2],
                    [18.0, 0.6],
                    [64.0, 0.6],
                    [65.5, 0],
                    [153.0, 0],
                    [153.0, 0.4],
                ]
            ),
            dict(box=[9.5, 5.5, 0.2], at=[54.9, 97.9, 0], turn=-10, colour="#030303"),
        ]
        + [
            dict(
                rz=[[0, 0], [2.6, 0], [2.6, 0.9], [2.1, 1.3], [0, 1.3]],
                at=[round(143.2 * math.sin(math.radians(a)), 2), round(-143.2 * math.cos(math.radians(a)), 2), 0],
                colour="#0c0c0c",
            )
            for a in (-30, 30, 90.5, -90.5, 134.6, -134.6)
        ]
        + [
            dict(
                rz=[[0, 0], [3.4, 0], [3.4, 2.2], [2.6, 3.0], [0, 3.0]],
                at=[round(69.8 * math.sin(math.radians(a)), 2), round(-69.8 * math.cos(math.radians(a)), 2), 0],
                colour="#080808",
            )
            for a in (-45, 45, 135, 225)
        ],
        c="photo",
        src="R_BOX",
        tol=2,
    ),
    look=dict(type="plate"),
    material="painted, as the top plate",
    colour="#18181a",
    finish="satin black",
    detail=[
        "Hidden while the platter is on. The wall slopes down to a flat floor; six small screws near its edge, four black screws round a slightly raised disc over the motor, a square slot front right.",
        "The sixth floor screw (front right) lies behind the stylus light in the picture: placed by symmetry.",
    ],
    refs=[("R_BOX", "platter taken off")],
    build=["Revolve the profile, add the screws."],
    unknown=["true depth of the floor (+-2)"],
)
P.part(
    "motor_hub",
    "Motor hub",
    "other",
    dict(dia=photo(30.0, "R_BOX", "flange in the opening", 3), h=est(17.0, "it goes up into the hub of the platter", 4)),
    profile=dict(
        kind="revolve",
        base="motor, about 79 above the desk",
        rz=[[0, 0], [15.0, 0], [15.0, 0.6], [8.6, 0.8], [8.6, 2.6], [8.0, 2.8], [8.0, 14], [6.4, 17], [0, 17]],
        c="photo",
        src="R_BOX",
        tol=2,
    ),
    look=dict(type="other"),
    material="steel and brass",
    colour="#c9c5b4",
    finish="bright turned",
    refs=[("R_BOX", "bright hub in the round opening"), ("R_PLAT", "the bore of the platter that sits on it")],
    build=["Revolve the profile. Hidden by the platter."],
    unknown=["exact steps"],
)
P.part(
    "tray",
    "Raised bottom tray",
    "chassis",
    dict(
        w=r9(322.0, "from 64 to 386"),
        d=und(206.0, "inner edges at y 79.3 and 270.0 and the same 7.4 run as at the ends", 2),
        h=r9(12.0, "from 18.1 to 30.1"),
    ),
    dims=dict(
        flat_w=r9(307.2),
        flat_d=und(190.7, tol=1.2),
        corner_r=und(14, tol=3),
        centre_cap_dia=und(14.5, "round cap in the middle", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[8.2, 0], [7.4, 0.6], [0.6, 11.4], [0, 12.2]], w=322, d=206, r=14),
            dict(cyl=[14.5, 0.4], at=[0, 1.4, -0.35]),
        ],
        c="drw",
        src="M3R+R_UNDER",
        tol=0.8,
    ),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#1b1b1c",
    finish="fine grain, matt",
    detail=[
        "A flat field with sloping sides that stands 12 mm below the bottom of the case, between the feet.",
        "A flat round cap in the middle, two labels at the rear left (seen from above).",
    ],
    refs=[("R_UNDER", "whole underside"), ("M3R", "height, slopes at both ends")],
    build=["Rounded box with sloping sides."],
)
P.part(
    "sill",
    "Sill under the socket panel",
    "chassis",
    dict(w=r9(210.0, "from 120 to 330"), d=und(27.0, "from y 50.2 to the slope of the tray", 1), h=r9(10.2, "from 19.9 to 30.1")),
    dims=dict(middle_set_back=und(2.7, "the middle part ends 2.7 further in", 0.7), groove_z=r9(23.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-105, -13.5], [-97, -13.5], [-97, -10.8], [97, -10.8], [97, -13.5], [105, -13.5], [105, 13.5], [-105, 13.5]],
                h=10.2,
            ),
            dict(box=[195.0, 2, 8], at=[0, -11.0, 4.5], cut=True),
        ],
        c="drw",
        src="M3R+R_UNDER",
        tol=0.6,
    ),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#1a1a1b",
    finish="fine grain, matt",
    refs=[
        ("R_UNDER", "flat bar in front of the sockets"),
        ("M3R", "two ends and the bar between them"),
        ("R_REAR", "edge below the labels"),
    ],
    build=["Bar with two short tongues at its ends."],
)
P.part(
    "foot_socket",
    "Round socket over a foot",
    "chassis",
    dict(dia=r9(55.4, "from 9.1 to 64.5"), h=r9(7.4, "from 26.1 to 33.5")),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [27.5, 0], [27.7, 7.4], [0, 7.4]]), dict(cyl=[46.0, 2.5], at=[0, 0, -0.5], cut=True)],
        c="drw",
        src="M3R",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#1b1b1c",
    finish="fine grain, matt",
    refs=[
        ("M3R", "shape over each foot"),
        ("R_FRONT", "collar that runs into the round edge"),
        ("R_UNDER", "bright edge round each foot"),
    ],
    build=["Short cylinder that runs into the round lower edge of the case."],
    unknown=["depth of the hollow above the foot"],
)
P.part(
    "foot_neck",
    "Foot, neck",
    "foot",
    dict(dia=r9(36.2, "at the foot"), h=r9(6.6, "from 21.1 up into the socket")),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [18.1, 0], [15.2, 1.5], [12.3, 3.5], [11.0, 5.0], [11.0, 6.6], [0, 6.6]],
        c="drw",
        src="M3R",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="metal",
    colour="#8b8b8d",
    finish="bright",
    refs=[("M3R", "outline"), ("R_FRONT", "bright metal in the gap"), ("R_RIGHT", "the same")],
    build=["Revolve the profile."],
    unknown=["thread and travel"],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=r9(55.0), h=r9(20.0, "from 1.1 to 21.1")),
    dims=dict(top_dia=r9(47.6), bevel_h=r9(3.7), edge_dia=r9(53.2)),
    profile=dict(
        kind="revolve", rz=[[0, 0], [26.6, 0], [27.1, 0.5], [27.5, 16.3], [23.8, 20.0], [0, 20.0]], c="drw", src="M3R", tol=0.2
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#1d1d1e",
    finish="satin black",
    detail=["The upper edge is bevelled 45 degrees."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[("M3R", "outline"), ("R_RIGHT", "both right feet"), ("R_FRONT", "both front feet")],
    build=["Revolve the profile."],
)
P.part(
    "foot_pad",
    "Foot pad",
    "foot",
    dict(dia=r9(50.0), h=r9(1.1)),
    dims=dict(hole_dia=und(10.5, "round hole in the middle, screw inside", 1), groove=und(0.8, "dark ring round the pad", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[5.25, 0], [25.0, 0], [25.0, 1.1], [5.25, 1.1], [5.25, 0]]),
            dict(cyl=[10.5, 0.3], at=[0, 0, 0.8], colour="#050505"),
        ],
        c="drw",
        src="M3R+R_UNDER",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#3a3a3b",
    finish="matt",
    refs=[("R_UNDER", "four pads with a hole"), ("M3R", "thickness")],
    build=["Flat ring."],
)
P.part(
    "rating_label",
    "Rating label",
    "plate",
    dict(w=und(72.4), d=und(41.5), h=est(0.1, "foil", 0.05)),
    dims=dict(second_label_w=und(66.2), second_label_d=und(13.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=[[-36.2, -20.75], [36.2, -20.75], [36.2, 20.75], [-36.2, 20.75]], h=0.1, colour="#c9cac9"),
            dict(xy=[[-34.0, -36.8], [32.2, -36.8], [32.2, -23.0], [-34.0, -23.0]], h=0.1, colour="#0b0b0b"),
        ],
        c="photo",
        src="R_UNDER",
        tol=0.8,
    ),
    look=dict(type="plate"),
    material="foil",
    colour="#c9cac9",
    finish="silver print",
    detail=[
        "Silver label: address, model, AC IN 100-240 V 50/60 Hz 2 W, serial number, approval signs, maker logo (leave blank).",
        "Next to it, on the side of the player, a black label with a French safety line in white. The piece hangs under the tray: in its own outline y runs to the rear.",
    ],
    refs=[("R_UNDER", "both labels")],
    build=["Two thin foils on the tray."],
)

# ---- rear wall -----------------------------------------------------------------------------------------------------------
HX = (85.0, 365.0)
P.part(
    "hinge_mount",
    "Dust cover mount",
    "hinge",
    dict(
        w=r9(56.0, "at the top; 54.2 near the bottom"),
        hgt=r9(38.0, "from 44.1 to 82.1"),
        protrude=t8(3.3, "stands 1.5 behind the top plate; the wall leans in below it"),
    ),
    dims=dict(
        field_w=r9(47.6),
        field_z0=r9(47.3),
        hole_dia=r9(3.45),
        hole_pitch_x=r9(33.0),
        hole_pitch_z=r9(12.4),
        field_sunk=t8(0.6, "the field lies 0.5 to 0.9 inside"),
        slots=und(8, "four slots at each side of the lower edge", 0),
    ),
    profile=dict(
        kind="solids",
        base="rear wall; the point is x and z 63.1",
        solids=[
            dict(
                xy=[
                    [-28.0, -19.0],
                    [28.0, -19.0],
                    [27.1, 17.1],
                    [26.3, 18.6],
                    [25.1, 19.0],
                    [-25.1, 19.0],
                    [-26.3, 18.6],
                    [-27.1, 17.1],
                ],
                h=2.3,
            ),
            dict(
                xy=[
                    [-28.0, -19.0],
                    [-23.8, -19.0],
                    [-23.8, 15.8],
                    [23.8, 15.8],
                    [23.8, -19.0],
                    [28.0, -19.0],
                    [27.1, 17.1],
                    [26.3, 18.6],
                    [25.1, 19.0],
                    [-25.1, 19.0],
                    [-26.3, 18.6],
                    [-27.1, 17.1],
                ],
                h=1.0,
                at=[0, 0, 2.3],
            ),
        ]
        + [
            dict(
                xy=[
                    [s * a, b]
                    for a, b in (
                        (22.8, -7.5),
                        (20.3, -7.5),
                        (20.3, -1.6),
                        (11.5, -1.6),
                        (11.5, 2.8),
                        (20.3, 2.8),
                        (20.3, 10.3),
                        (11.5, 10.3),
                        (11.5, 15.8),
                        (22.8, 15.8),
                    )
                ],
                h=0.35,
                at=[0, 0, 2.3],
                colour="#262627",
            )
            for s in (-1, 1)
        ]
        + [dict(cyl=[3.45, 4], at=[a, b, 0.4], cut=True) for a in (-16.5, 16.5) for b in (-5.6, 6.8)]
        + [
            dict(
                xy=[[s * u - 0.7, 17.0], [s * u + 0.7, 17.0], [s * u + 0.7, 20], [s * u - 0.7, 20]],
                h=2.2,
                at=[0, 0, 0.6],
                cut=True,
            )
            for s in (-1, 1)
            for u in (16.0, 19.4, 22.7, 26.0)
        ],
        c="drw",
        src="M3R+M3+R_UNDER",
        tol=0.4,
    ),
    look=dict(type="hinge"),
    material="moulded resin (est)",
    colour="#1b1b1c",
    finish="as the case",
    detail=[
        "A raised frame, open at the top, round a sunk field with four holes; the hinges of the optional dust cover are screwed here.",
        "Raised bars left and right between the holes.",
        "Four short slots at each side of the lower edge.",
    ],
    refs=[("BA", "both mounts"), ("M3R", "every line"), ("M3", "how far they stand out"), ("R_UNDER", "slots of the lower edge")],
    build=["Plate with a raised frame, bars and four holes."],
    unknown=["depth of the holes"],
)
P.part(
    "rear_panel",
    "Socket panel",
    "plate",
    dict(w=r9(194.8, "from 127.6 to 322.4 at the bottom"), d=r9(44.2, "from 22.9 to 67.1"), h=est(1.6, "usual sheet", 0.6)),
    dims=dict(top_w=r9(186.4), corner_r=r9(2.0), sunk=und(52.5, "behind the rear edge of the top plate", 1.5)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=[[-97.4, 22.1], [-93.4, -20.1], [-91.2, -22.1], [91.2, -22.1], [93.4, -20.1], [97.4, 22.1]], h=1.6)],
        c="drw",
        src="M3R",
        tol=0.2,
    ),
    look=dict(type="plate"),
    material="steel sheet or resin (est)",
    colour="#19191a",
    finish="satin black, printing light grey",
    refs=[("M3R", "outline and everything on it"), ("R_REAR", "real panel close up"), ("BA", "maker photo")],
    build=["Flat panel at the back of the recess."],
)
P.part(
    "rca_out",
    "RCA socket",
    "socket",
    dict(dia=r9(12.7, "gilt collar"), protrude=und(9.8, "end at y 42.7", 1.5)),
    dims=dict(seat_dia=r9(14.4), ring_dia=r9(8.4), insulator_dia=r9(7.2), hole_dia=photo(3.4, "R_REAR", "hole for the pin", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[14.4, 1.0], bevel=0.3, colour="#0e0e0e"),
            dict(rz=[[4.2, 0], [6.35, 0], [6.35, 1.6], [4.2, 1.6], [4.2, 0]], colour="#caa04a", metal=True),
            dict(rz=[[3.65, 1], [4.2, 1], [4.2, 9.4], [4.0, 9.8], [3.65, 9.8], [3.65, 1]], colour="#d3ac58", metal=True),
            dict(rz=[[1.7, 1], [3.65, 1], [3.65, 9.2], [1.7, 9.2], [1.7, 1]], colour="#e8e6e0"),
        ],
        c="drw",
        src="M3R+R_UNDER",
        tol=0.5,
    ),
    look=dict(type="socket", style="rca"),
    material="gilt metal, coloured insulator",
    colour="#caa04a",
    finish="polished",
    standard="rca-jack",
    refs=[("R_REAR", "both sockets close up"), ("M3R", "circles"), ("R_UNDER", "length")],
    build=["Use the shared RCA socket; right red, left white."],
)
P.part(
    "rca_out_red",
    "RCA socket, red",
    "socket",
    dict(dia=r9(12.7, "gilt collar"), protrude=und(9.8, "end at y 42.7", 1.5)),
    dims=dict(seat_dia=r9(14.4), ring_dia=r9(8.4), insulator_dia=r9(7.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[14.4, 1.0], bevel=0.3, colour="#0e0e0e"),
            dict(rz=[[4.2, 0], [6.35, 0], [6.35, 1.6], [4.2, 1.6], [4.2, 0]], colour="#caa04a", metal=True),
            dict(rz=[[3.65, 1], [4.2, 1], [4.2, 9.4], [4.0, 9.8], [3.65, 9.8], [3.65, 1]], colour="#d3ac58", metal=True),
            dict(rz=[[1.7, 1], [3.65, 1], [3.65, 9.2], [1.7, 9.2], [1.7, 1]], colour="#b01f28"),
        ],
        c="drw",
        src="M3R+R_UNDER",
        tol=0.5,
    ),
    look=dict(type="socket", style="rca"),
    material="gilt metal, red insulator",
    colour="#caa04a",
    finish="polished",
    standard="rca-jack",
    refs=[("R_REAR", "red one left as you look at it"), ("M3R", "circles")],
    build=["The same with a red insulator."],
)
P.part(
    "panel_screw",
    "Screw of the socket panel",
    "screw",
    dict(dia=r9(6.2), h=est(1.8, "usual pan head", 0.5)),
    dims=dict(cross_w=r9(2.9)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.1, 0], [2.9, 1.0], [1.8, 1.8], [0, 1.9]]),
            dict(box=[2.9, 0.75, 2], at=[0, 0, 1.1], cut=True),
            dict(box=[0.75, 2.9, 2], at=[0, 0, 1.1], cut=True),
        ],
        c="drw",
        src="M3R",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#141414",
    finish="black",
    refs=[("M3R", "three heads"), ("R_REAR", "cross recess")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
P.part(
    "gnd_post",
    "GND terminal",
    "socket",
    dict(dia=r9(9.9, "gilt thumb nut"), protrude=und(14.0, "end at y 38.3", 1.5)),
    dims=dict(slot_w=r9(2.2, "slot across the end"), nut_h=photo(7.5, "R_REAR", "knurled part", 1.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[4.0, 8], colour="#b98f45", metal=True),
            dict(cyl=[9.0, 1.0], colour="#c79f58", metal=True),
            dict(
                xy=[
                    [round(r * math.cos(math.radians(9 * k + a)), 3), round(r * math.sin(math.radians(9 * k + a)), 3)]
                    for k in range(40)
                    for r, a in ((4.6, 0), (4.95, 4.5))
                ],
                h=7.0,
                at=[0, 0, 6.3],
                colour="#d2a65c",
                metal=True,
            ),
            dict(rz=[[0, 13.2], [4.7, 13.2], [4.3, 14.0], [0, 14.0]], colour="#d9b272", metal=True),
            dict(box=[2.2, 12, 1.2], at=[0, 0, 12.9], turn=30, cut=True),
        ],
        c="drw",
        src="M3R+R_UNDER+R_REAR",
        tol=0.6,
    ),
    look=dict(type="socket", style="ground_post"),
    material="gilt metal",
    colour="#d2a65c",
    finish="polished, knurled edge, one slot",
    refs=[("R_REAR", "knurled nut with a slot"), ("M3R", "circle and slot"), ("R_UNDER", "length")],
    build=["Threaded post with a knurled nut."],
)
LUG = lambda k: [[round(k * a, 2), round(b, 2)] for a, b in ((25.0, 0), (24.6, -2.0), (23.9, -3.2), (22.6, -4.3), (14.9, -9.9))]
IEC = (
    LUG(-1)
    + [[-13.8, -10.9], [-10.3, -11.1], [10.3, -11.1], [13.8, -10.9]]
    + LUG(1)[::-1]
    + [[a, -b] for a, b in LUG(1)[1:]]
    + [[13.8, 10.9], [10.3, 11.1], [-10.3, 11.1], [-13.8, 10.9]]
    + [[a, -b] for a, b in LUG(-1)[::-1][:-1]]
)
CUP = [[-12.1, 5.1 - 8.1 - 2.0], [-9.1, -8.1], [9.1, -8.1], [12.1, -5.0], [12.1, 3.1], [7.1, 8.0], [-7.1, 8.0], [-12.1, 3.1]]
P.part(
    "ac_inlet",
    "Power inlet, IEC C14",
    "socket",
    dict(w=r9(50.0, "with both ears"), hgt=r9(22.3), protrude=est(3.0, "collar over the flange, seen in R_REAR and R_UNDER", 1)),
    dims=dict(
        body_w=r9(30.6),
        body_h=r9(22.3),
        opening_w=r9(24.2),
        opening_h=r9(16.1),
        pin_w=r9(2.0),
        pin_h=r9(4.0),
        pin_pitch=r9(14.0),
        screw_pitch=r9(40.0),
        pin_length=est(16.0, "standard inlet", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=IEC, h=2.0),
            dict(box=[30.6, 22.3, 3.0], r=5.0, bevel=0.4),
            dict(xy=CUP, h=16, at=[0, 0, -12.5], cut=True),
            dict(xy=CUP, h=0.5, at=[0, 0, -12.8], colour="#0a0a0a"),
        ]
        + [
            dict(box=[2.0, 4.0, 14.0], bevel=0.5, at=[a, b, -12.5], colour="#d4d4d6", metal=True)
            for a, b in ((-7.0, -2.0), (7.0, -2.0), (0, 2.4))
        ]
        + [
            dict(rz=[[0, 1.6], [2.9, 1.6], [2.7, 2.5], [1.8, 3.0], [0, 3.1]], at=[a, 0, 0], colour="#161616")
            for a in (-20.0, 20.0)
        ],
        c="drw",
        src="M3R",
        tol=0.4,
    ),
    look=dict(type="socket", style="iec_c14"),
    material="black plastic, metal pins",
    colour="#121213",
    finish="satin",
    standard="iec-c14-inlet",
    refs=[("M3R", "every line of it"), ("R_REAR", "close up")],
    build=["Use the shared IEC C14 inlet with a two-eared flange and two cross-head screws."],
)
P.part(
    "recess_screw",
    "Screw in the ceiling of the recess",
    "screw",
    dict(dia=r9(5.0), h=est(2.0, "usual pan head", 0.6)),
    dims=dict(seat_dia=und(9.5, "dark ring round it", 1)),
    look=dict(type="screw"),
    material="steel",
    colour="#2a2a2b",
    finish="dark",
    refs=[("R_UNDER", "two screws"), ("M3R", "edge of both heads")],
    build=["Pan head, points down."],
    unknown=["thread length"],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
PZ = 87.0
CONE = lambda r: 89.6 + (163.73 - r) * math.tan(math.radians(30)) - PZ
ROWS = [
    (152.14, 180, 0.0, 2.56, 2.10),
    (155.49, 133, 1.37, 3.36, 2.90),
    (158.83, 216, 0.0, 2.56, 2.10),
    (162.17, 160, 0.0, 3.36, 2.90),
]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=pub(332, "M5"), h=r9(12.5, "top at 99.5; the lower edge goes about 0.7 into its well", 0.7)),
    dims=dict(
        lip_top_z=r9(89.6),
        lip_edge_z=r9(88.8),
        cone_angle_deg=r9(30.0),
        cone_top_dia=r9(300.65),
        top_dia=r9(295.9),
        dot_rows=4,
        dot_rise=r9(0.4),
        dot_small_dia_base=t8(2.56),
        dot_small_dia_top=t8(2.10),
        dot_big_dia_base=t8(3.36),
        dot_big_dia_top=t8(2.90),
    ),
    profile=dict(
        kind="solids",
        base="87.0 above the desk",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [166.0, 0],
                    [166.0, 1.8],
                    [164.53, 2.6],
                    [163.73, 2.6],
                    [150.32, 10.4],
                    [150.32, 10.8],
                    [147.95, 12.5],
                    [0, 12.5],
                ]
            ),
            dict(rz=[[148.0, -1], [160.5, -1], [160.5, 1.2], [147.0, 9.0], [97.5, 9.0], [97.5, -1], [148.0, -1]], cut=True),
            dict(cyl=[190.0, 10], at=[0, 0, -1], cut=True),
            dict(rz=[[8.2, 1.5], [12.0, 1.5], [14.0, 9.2], [8.2, 9.2], [8.2, 1.5]]),
            dict(cyl=[26, 20], at=[35, -54, -1], cut=True),
            dict(cyl=[26, 20], at=[-35, 54, -1], cut=True),
            dict(box=[27, 36, 20], at=[-86, -61, -1], turn=35, cut=True),
            dict(box=[27, 36, 20], at=[86, 61, -1], turn=35, cut=True),
            dict(rz=[[150.4, 10.15], [163.6, 2.43], [163.6, 2.68], [150.4, 10.4]], colour="#0e0e0f"),
        ],
        dots=[
            dict(r=r, z=round(CONE(r), 3), count=n, first_deg=ph, dia=b, top_dia=t, rise=0.4, lean_deg=30)
            for r, n, ph, b, t in ROWS
        ],
        c="drw",
        src="M3R+M3",
        tol=0.2,
    ),
    look=dict(type="turntable_platter", dot_color="#dcdcde"),
    material="die-cast aluminium",
    colour="#bfbfc1",
    finish="bright turned lip and shoulder; the 30 degree cone between them is satin black with raised bright dots",
    detail=[
        "Four rows of dots. Counted from the spindle: 180 small, 133 big, 216 small, 160 big. The drawing in the manual shows 180 in the third row too, but every photo shows about 216: the photo is followed.",
        "Each dot is a low round stud, 0.4 mm high.",
        "first_deg counts from the rear edge, clockwise seen from above.",
        "Below: a deep ring 194 mm wide round the hub with ten ribs, two round holes 26 mm and two square windows 27 x 36 mm to lift it off (from one photo, +-4 mm); the mats cover them.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78]),
    refs=[
        ("M3", "every dot from above"),
        ("M3R", "outline and raised dots"),
        ("R_START", "dots, lip and shoulder close up"),
        ("R_PLAT", "from below with ribs, holes and windows"),
        ("R_LIGHT", "dots close up"),
    ],
    build=[
        "Revolve the profile.",
        "Paint the cone black (from cone_top_dia out to 327.2 mm).",
        "Add the 689 studs from dots.",
        "Two round holes and two windows.",
    ],
    unknown=["exact depth of the ribs below"],
)
P.part(
    "slip_sheet",
    "Slip sheet",
    "other",
    dict(
        dia=est(290.0, "under the mat: short lines at 144.8 from the middle in the rear view", 5),
        h=r9(0.7, "the gap between platter and mat, 99.5 to 100.2"),
    ),
    dims=dict(hole_dia=est(7.5, "as the mat", 0.5)),
    look=dict(type="platter"),
    material="plastic or paper sheet",
    colour="#232324",
    finish="smooth",
    refs=[("M5", "named in the list of parts"), ("M3R", "gap under the mat")],
    build=["Thin flat disc."],
    unknown=["true thickness and colour"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=r9(295.0), h=r9(2.5, "from 100.2 to 102.7")),
    dims=dict(ring_dia_outer=t8(275.8, "grey printed ring"), ring_dia_inner=t8(271.4), hole_dia=t8(7.3, tol=0.4)),
    look=dict(type="platter"),
    material="felt",
    colour="#171718",
    finish="woven felt, black, thick",
    refs=[("R_START", "thick felt with its ring"), ("M3R", "thickness"), ("TP", "mat with its ring")],
    build=["Flat disc.", "One printed ring; the maker logo stays blank."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=t8(7.15), h=r9(11.6, "from 102.7 to 114.3")),
    profile=dict(
        kind="revolve",
        base="top of the slip mat",
        rz=[[0, 0], [3.576, 0], [3.576, 7.1], [1.3, 10.9], [0.8, 11.35], [0, 11.6]],
        c="drw",
        src="M3R",
        tol=0.2,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c8c8ca",
    finish="polished",
    refs=[("M3R", "outline"), ("M3", "circle"), ("R_FRONT", "cone and side")],
    build=["Revolve the profile."],
)

# ---- power, start and speed ----------------------------------------------------------------------------------------------
WINDOW = lambda r0, r1, a0=-50.0, a1=20.0: [
    [
        round(r * math.cos(math.radians(a0 + (a1 - a0) * (k if r == r1 else 14 - k) / 14)), 3),
        round(r * math.sin(math.radians(a0 + (a1 - a0) * (k if r == r1 else 14 - k) / 14)), 3),
    ]
    for r in (r1, r0)
    for k in range(15)
]  # degrees from the right side, positive toward the player
P.part(
    "power_ring",
    "Ring round the POWER knob",
    "ring",
    dict(dia=t8(32.3), h=est(1.6, "dark groove", 0.6)),
    dims=dict(opening_dia=t8(32.3), inner_dia=t8(30.9)),
    profile=dict(
        kind="solids",
        base="1.6 below the top face",
        solids=[dict(cyl=[32.3, 0.4]), dict(rz=[[15.45, 0], [16.15, 0], [16.15, 1.2], [15.45, 1.2], [15.45, 0]])],
        c="drw",
        src="M3",
        tol=0.3,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#0a0a0a",
    finish="black groove",
    refs=[("M3", "two circles"), ("R_START", "dark line round the foot of the knob")],
    build=["Shallow ring groove."],
    unknown=["depth"],
)
P.part(
    "power_sleeve",
    "POWER knob, metal sleeve",
    "knob",
    dict(dia=r9(30.3), h=r9(21.6, "top at 109.3")),
    dims=dict(
        top_dia=r9(29.0),
        wall_top_dia=r9(29.9),
        inner_dia=t8(27.4),
        notch_z=r9(105.3),
        notch_x=r9(16.0, tol=0.4),
        window_top_z=r9(103.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[13.75, 0], [15.15, 0], [14.95, 21.1], [14.45, 21.6], [13.85, 21.6], [13.75, 21.3], [13.75, 0]]),
            dict(box=[8, 40, 10], at=[-14.4, 0, 17.6], cut=True),
            dict(xy=WINDOW(11, 18), h=16.4, at=[0, 0, -1], cut=True),
        ],
        c="drw",
        src="M3R+M3",
        tol=0.3,
    ),
    look=dict(type="power_switch_knob", style="metal"),
    material="metal or metallised plastic",
    colour="#b4b4b6",
    finish="satin silver, bright edge",
    detail=[
        "The far left of the sleeve is cut down 4 mm so that the ribbed edge of the black cap can be gripped.",
        "The side toward the platter is cut out below 103.1: behind it lies the red strobe lamp.",
    ],
    refs=[
        ("M3", "plan"),
        ("M3R", "outline and cut"),
        ("R_START", "silver sleeve close up"),
        ("R_FRONT", "cut-out toward the platter"),
        ("R_LEFT", "notch on the left"),
    ],
    build=["Revolve the profile, cut the notch on the left.", "Cut the lamp opening out of the right side."],
)
TEETH = [
    [round(r * math.sin(math.radians(4 * k + a)), 3), round(-r * math.cos(math.radians(4 * k + a)), 3)]
    for k in range(90)
    for r, a in ((12.75, 1.2), (13.65, 3.2))
]
P.part(
    "power_cap",
    "POWER knob, cap",
    "knob",
    dict(dia=t8(27.3, "over the ribs"), h=r9(21.0, "top at 108.7")),
    dims=dict(face_dia=t8(25.0), ribs=t8(90, "counted in the drawing", 0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[25.0, 20.8]),
            dict(xy=TEETH, h=3.0, at=[0, 0, 17.6]),
            dict(rz=[[0, 20.6], [12.5, 20.6], [12.3, 21.0], [0, 21.0]]),
        ],
        c="drw",
        src="M3+M3R",
        tol=0.2,
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#141415",
    finish="satin black, 90 fine ribs round the edge, light printing",
    printed=["OFF", "ON", "POWER", "arc with two arrow heads from OFF to ON"],
    detail=[
        "Its printing is given as it stands in the manual drawing: turned to ON, lamp lit. In the maker photos the cap is turned back by about 55 degrees (OFF), POWER then faces the player."
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=photo(55, "TP", "OFF in the maker photo against ON in the manual drawing", 10)
    ),
    refs=[("M3", "printing and ribs"), ("R_START", "cap in the sleeve")],
    build=["Revolve the profile, rib the edge.", "Printing lies on the cap: see the prints with level 21.0."],
)
P.part(
    "strobe_window",
    "Strobe lamp",
    "lamp",
    dict(w=t8(7.0, tol=1.0), d=t8(17.0, "from y 269.0 to 285.6", 1), h=r9(15.4, "upper edge of the opening at 103.1")),
    dims=dict(
        red_r=est(12.7, "set back about 1.5 mm behind the sleeve in R_FRONT", 1.0),
        front_edge_deg=t8(20, "edge of the light cone in the drawing", 4),
        rear_edge_deg=t8(-50, "edge of the light cone in the drawing", 4),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(xy=WINDOW(11.0, 12.7, -48, 18), h=13.0, at=[0, 0, 1.4], colour="#ff2a3a", glow=1.0),
            dict(xy=WINDOW(12.75, 13.6), h=15.3, colour="#f2b8b0", alpha=0.3),
        ],
        c="drw",
        src="M3+R_FRONT",
        tol=1,
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#ff2440", where="the red face behind a clear cover lights the dots beside it"),
    material="clear plastic over a red lamp",
    colour="#e8281f",
    finish="gloss",
    refs=[
        ("M3", "light cone from above"),
        ("M3R", "upper edge"),
        ("R_START", "red light on lip and dots"),
        ("R_FRONT", "opening from the front"),
    ],
    build=["Red face behind a clear cover, set back in the opening of the sleeve.", "Red light on the dots next to it."],
)
P.part(
    "start_frame",
    "Frame of the START/STOP button",
    "bezel",
    dict(
        w=t8(42.6), d=t8(32.6), h=two(3.0, "its upper edge stands 1.5 above the top face, 1.3 to 1.6 in R_FRONT and R_LEFT", 0.4)
    ),
    dims=dict(opening_w=t8(43.0), opening_d=t8(33.0), key_hole_w=t8(39.7), key_hole_d=t8(29.7), above_face=end(1.5, tol=0.3)),
    profile=dict(
        kind="solids",
        base="1.5 below the top face",
        solids=[
            dict(inset=[[0, 0], [0, 2.6], [0.5, 3.0]], w=42.6, d=32.6, r=0.5),
            dict(box=[39.7, 29.7, 6], at=[0, 0, 0.6], cut=True),
            dict(box=[39.7, 4, 6], at=[0, 16.8, 1.7], cut=True),
        ],
        c="drw",
        src="M3+R_FRONT+AB1",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0b0b0c",
    finish="gloss black, bevelled edge",
    detail=[
        "The two side bars stand higher and run past the front of the button; between them the front bar is a low ledge about level with the top face."
    ],
    refs=[("M3", "frame"), ("R_START", "raised black frame"), ("R_LEFT", "height")],
    build=["Raised frame round the button."],
    unknown=["how deep it goes below the plate"],
)
P.part(
    "start_cap",
    "START/STOP button",
    "button",
    dict(w=t8(39.3), d=t8(29.3), h=two(3.0, "its top lies at 90.7 above the desk", 0.4)),
    dims=dict(bevel=t8(0.75), side_below_face=est(1.0, "the side goes down into the frame", 0.5)),
    profile=dict(
        kind="solids",
        base="top face; the side goes on 0.8 below it",
        solids=[dict(inset=[[0, -0.8], [0, 2.4], [0.75, 3.0]], w=39.3, d=29.3, r=0.4)],
        c="drw",
        src="M3+R_FRONT",
        tol=0.4,
    ),
    look=dict(type="button", style="metal_top"),
    material="painted plastic or metal cap",
    colour="#c6c7c8",
    finish="satin silver, fine sparkle, black lettering",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual push button", 0.5)),
    printed=["START/STOP"],
    refs=[("R_START", "silver cap close up"), ("M3", "plan and bevel"), ("R_LEFT", "height from the left")],
    build=["Rounded block with a narrow bevel.", "Black lettering 2.3 mm high."],
)
KF = [dict(inset=[[0, 0], [0, 2.3], [0.55, 2.7]], w=48.4, d=9.1, r=0.3)] + [
    dict(box=[21.99, 6.49, 6], at=[a, 0, 0.5], cut=True) for a in (-11.9, 11.9)
]
P.part(
    "key_frame",
    "Frame of two keys",
    "bezel",
    dict(w=t8(48.4), d=t8(9.1), h=two(2.7, "its upper edge stands 1.2 above the top face", 0.4)),
    dims=dict(
        opening_w=t8(48.7),
        opening_d=t8(9.4),
        key_hole_w=t8(21.99),
        key_hole_d=t8(6.49),
        key_pitch=t8(23.8),
        above_face=end(1.2, tol=0.4),
    ),
    profile=dict(kind="solids", base="1.5 below the top face", solids=KF, c="drw", src="M3+R_FRONT", tol=0.4),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0c0c0d",
    finish="gloss black, bevelled edge",
    refs=[("M3", "frame and two openings"), ("R_START", "left frame"), ("R_RESET", "right frame")],
    build=["Raised bar with a bevelled edge and two key openings."],
    unknown=["how deep it goes below the plate"],
)


def key(id, name, colour, lamp, finish, refs):
    P.part(
        id,
        name,
        "button",
        dict(w=t8(21.8), d=t8(6.3), h=two(2.0, "its top lies at 89.7 above the desk", 0.4)),
        dims=dict(
            bevel=t8(0.55),
            window_w=t8(4.0),
            window_d=t8(1.5),
            window_x=t8(7.25, "middle of the window from the middle of the key"),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(inset=[[0, -0.9], [0, 1.5], [0.55, 2.0]], w=21.8, d=6.3, r=0.2),
                dict(box=[4.0, 1.5, 0.12], at=[7.25, 0, 1.93], colour=lamp, glow=1.0),
            ],
            c="drw",
            src="M3+R_FRONT",
            tol=0.4,
        ),
        look=dict(type="button", style="slim"),
        material="plastic",
        colour=colour,
        finish=finish,
        light=dict(colour=lamp, where="small window at the right end; the key itself stays dark"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
        refs=refs,
        build=["Bevelled bar with a window 4.0 x 1.5 mm."],
    )


key(
    "speed_key",
    "Speed key",
    "#c6c7c8",
    "#ff1a55",
    "satin silver, black figures",
    [("R_START", "33 lit, 45 dark"), ("M3", "plan with the window")],
)
P.parts["speed_key"]["light"]["where"] += ". Press both for 78: then both windows light"
key(
    "reverse_key",
    "REVERSE key",
    "#19191a",
    "#ff1a55",
    "satin black, light lettering",
    [("R_RESET", "lit red"), ("M3", "plan with the window")],
)
key(
    "range_key",
    "PITCH RANGE key",
    "#19191a",
    "#4be04f",
    "satin black, light lettering",
    [("R_RESET", "lit green"), ("M3", "plan with the window")],
)
P.parts["range_key"]["light"]["where"] += ". Off: 8 %, on: 16 %, flashing: 50 %"

# ---- stylus light, headshell stand, storage well, reset ------------------------------------------------------------------
pill = lambda r, x=7.0, n=12: [
    [round(x + r * math.cos(a), 3), round(r * math.sin(a), 3)] for a in [math.pi * (i / n - 0.5) for i in range(n + 1)]
] + [[round(-x - r * math.cos(a), 3), round(-r * math.sin(a), 3)] for a in [math.pi * (i / n - 0.5) for i in range(n + 1)]]
P.part(
    "light_pod",
    "Plate of the stylus light",
    "bezel",
    dict(w=t8(28.0), d=t8(14.0), h=est(2.2, "as deep as the seat of the switch", 0.6)),
    dims=dict(
        opening_w=t8(28.3),
        opening_d=t8(14.3),
        opening_corner_r=t8(7.15),
        seat_dia_top=t8(10.03),
        seat_floor=est(-1.5, "dished seat in R_LIGHT", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="2.0 below the top face",
        solids=[
            dict(xy=pill(7.15), h=1.4),
            dict(xy=pill(7.0), h=2.1),
            dict(rz=[[0, 0.4], [4.0, 0.4], [5.0, 2.3], [0, 2.3]], at=[7.0, 0, 0], cut=True),
        ],
        c="drw",
        src="M3",
        tol=0.3,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#18181a",
    finish="as the top plate",
    refs=[("M3", "two outlines, seat of the switch"), ("R_LIGHT", "plate with its groove and the dished seat")],
    build=["Pill-shaped plate with a groove round it.", "Dished seat for the switch."],
)
P.part(
    "stylus_light",
    "Stylus light",
    "lamp",
    dict(dia=r9(10.4), h=r9(29.7, "raised; top at 117.4")),
    dims=dict(
        top_bevel=r9(0.3),
        collar_dia=t8(11.25),
        window_w=r9(4.4, "opening in its side"),
        window_z0=r9(103.6),
        window_z1=r9(115.2),
        window_dir_deg=r9(-24, "the opening faces the rear left, toward the needle; its middle is 2.1 left of the axis", 5),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(rz=[[0, -1], [5.6, -1], [5.6, 0.1], [5.2, 0.1], [5.2, 29.4], [4.9, 29.7], [0, 29.7]]),
            dict(path=[[-1.4, -3.2, 18.1], [-1.4, -3.2, 25.3]], dia=4.6, cut=True, at=[-0.65, -1.4, 0]),
            dict(cyl=[4.6, 6], at=[-0.4, -0.9, 21.7], axis=[-0.407, -0.914, 0], cut=True),
            dict(cyl=[3.4, 0.6], at=[-0.9, -2.0, 21.7], axis=[-0.407, -0.914, 0], colour="#f4f6ff", glow=0.8),
        ],
        c="drw",
        src="M3R+M3+R_LIGHT",
        tol=0.4,
    ),
    look=dict(type="target_light"),
    light=dict(colour="#f0f4ff", where="white light from an oval opening in the side of the raised post toward the needle"),
    material="turned aluminium",
    colour="#c9c9cb",
    finish="bright, very fine turned grooves, spun top",
    motion=dict(kind="pop up", axis="z", travel_mm=est(28.5, "sinks until its top is level with the plate", 2)),
    refs=[
        ("R_LIGHT", "bright post with fine grooves and the opening"),
        ("M3R", "height and oval opening"),
        ("M3", "circles"),
        ("R_LEFT", "opening"),
    ],
    build=[
        "Plain bright post.",
        "Oval opening 4.4 x 11.6 mm in its side toward the platter.",
        "Shown raised, as in every maker picture.",
    ],
)
P.part(
    "light_switch",
    "Switch of the stylus light",
    "button",
    dict(dia=t8(5.55), h=two(5.0, "top at 92.9 in PP and 92.5 in FR", 0.4)),
    dims=dict(top_dia=t8(4.5)),
    profile=dict(
        kind="revolve",
        base="top face; it goes down to the floor of its seat",
        rz=[[0, -1.6], [2.775, -1.6], [2.775, 4.5], [2.25, 5.0], [0, 5.0]],
        c="drw",
        src="M3+R_FRONT",
        tol=0.6,
    ),
    look=dict(type="button", style="metal round"),
    material="turned aluminium",
    colour="#c9c9cb",
    finish="bright",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual push button", 0.6)),
    refs=[("M3", "circles"), ("R_LIGHT", "in its seat"), ("R_FRONT", "height")],
    build=["Revolve the profile."],
)
P.part(
    "headshell_stand",
    "Headshell stand",
    "other",
    dict(dia=t8(15.2), h=est(0.3, "flat rim", 0.2)),
    dims=dict(
        opening_dia=t8(15.2),
        step_dia=t8(12.49),
        hole_dia=t8(9.46),
        notch_w=t8(1.4, "groove at the front and the rear of the hole"),
        depth=est(16.0, "a headshell plug goes in", 6),
    ),
    profile=dict(
        kind="solids",
        base="16 below the top face",
        solids=[
            dict(
                rz=[[4.73, 0], [7.6, 0], [7.6, 16.0], [7.2, 16.1], [6.6, 15.8], [6.3, 13.8], [5.0, 13.4], [4.73, 13.0], [4.73, 0]]
            ),
            dict(cyl=[9.6, 0.5], colour="#030303"),
            dict(box=[1.4, 12.5, 20], at=[0, 0, 0.6], cut=True),
        ],
        c="drw",
        src="M3",
        tol=0.5,
    ),
    look=dict(type="headshell_stand"),
    material="plastic",
    colour="#101011",
    finish="satin black, bevelled edge",
    refs=[("M3", "four circles and the two notches"), ("TP", "the same in the photo"), ("PP", "at an angle")],
    build=["Hole with a rounded rim, a step and a groove front and rear for the pin of the shell."],
    unknown=["depth"],
)
P.part(
    "storage_well",
    "Storage well for the counterweight or a 45 rpm adapter",
    "other",
    dict(dia=t8(43.0), h=est(17.0, "front floor: 4 below the measured rear shelf, judged from the slope between them", 3)),
    dims=dict(
        opening_dia=t8(43.0),
        wall_dia=t8(39.6),
        inner_dia=t8(38.0),
        shelf_front_edge=t8(30.5),
        slope_y0=t8(31.3),
        slope_y1=t8(34.2),
        floor_y=t8(35.0),
        shelf_depth=two(
            12.7, "edge line round the wall and front edge of the shelf in PP, FR and AB1: 74 to 76.5 above the desk", 1.0
        ),
    ),
    profile=dict(
        kind="solids",
        base="17 below the top face",
        solids=[
            dict(
                rz=[
                    [19.0, 0],
                    [21.4, 0],
                    [21.5, 17.0],
                    [21.1, 17.2],
                    [19.9, 16.6],
                    [19.6, 15.5],
                    [19.4, 4.4],
                    [19.0, 4.2],
                    [19.0, 0],
                ]
            ),
            dict(cyl=[38.2, 0.6]),
            dict(
                pts=[[-18.8, 0], [2.0, 0], [2.4, 0.4], [5.7, 4.0], [6.2, 4.3], [18.8, 4.3], [18.8, 0]],
                d=38.0,
                turn=-90,
                within=dict(cyl=[37.9, 8]),
            ),
        ],
        c="drw",
        src="M3",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    detail=["A round well with a dished rim; its floor has two levels with a short slope between them, the rear one is higher."],
    refs=[("M3", "circles, slope and both floors"), ("R_BOX", "well at an angle"), ("PP", "the same")],
    build=["Dished well with a two-level floor."],
    unknown=["both depths"],
)
P.part(
    "reset_button",
    "RESET button",
    "button",
    dict(dia=t8(8.45), h=est(0.3, "about level with the top face in R_RESET", 0.4)),
    dims=dict(opening_dia=t8(17.7), ring_dia=t8(17.4), dish_dia=t8(15.0), dish_floor_dia=t8(13.0), hole_dia=t8(9.5)),
    profile=dict(
        kind="solids",
        base="3.0 below the top face",
        solids=[
            dict(rz=[[4.75, 0.6], [8.7, 0.6], [8.7, 3.0], [8.5, 3.15], [7.6, 3.1], [6.5, 1.6], [4.75, 1.4], [4.75, 0.6]]),
            dict(cyl=[17.4, 0.6], colour="#050505"),
            dict(rz=[[0, 0.2], [4.225, 0.2], [4.225, 3.0], [3.9, 3.3], [0, 3.35]], colour="#1c1c1d"),
        ],
        c="drw",
        src="M3+R_RESET",
        tol=0.4,
    ),
    look=dict(type="button", style="round"),
    material="plastic",
    colour="#101011",
    finish="gloss black ring, satin black button",
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "tact switch", 0.3)),
    refs=[("R_RESET", "button in its dished ring close up"), ("M3", "six circles")],
    build=["Dished ring with a round button in it."],
)

# ---- tempo ---------------------------------------------------------------------------------------------------------------
P.part(
    "tempo_plate",
    "Tempo slider, sunk plate",
    "plate",
    dict(w=t8(21.2), d=t8(124.2), h=two(4.2, "field 3.2 below the top face, and the plate", 0.4)),
    dims=dict(
        opening_w=t8(21.2),
        opening_d=t8(124.2),
        field_w=t8(18.5),
        field_d=t8(121.5),
        floor_below_face=two(3.2, "both ends of the slot and the rear edge of the field: 84.1 to 85.0 above the desk", 0.4),
        slot_w=t8(3.0),
        slot_len=t8(111.0),
    ),
    profile=dict(
        kind="solids",
        base="4.2 below the top face",
        solids=[
            dict(
                xy=[[-10.6, -62.1], [10.6, -62.1], [10.6, 62.1], [-10.6, 62.1]],
                holes=[
                    [
                        [-1.5, -54.7],
                        [-1.0, -55.3],
                        [0, -55.5],
                        [1.0, -55.3],
                        [1.5, -54.7],
                        [1.5, 54.7],
                        [1.0, 55.3],
                        [0, 55.5],
                        [-1.0, 55.3],
                        [-1.5, 54.7],
                    ]
                ],
                h=1.0,
            ),
            dict(
                xy=[[-10.6, -62.1], [10.6, -62.1], [10.6, 62.1], [-10.6, 62.1]],
                holes=[[[-9.25, -60.75], [9.25, -60.75], [9.25, 60.75], [-9.25, 60.75]]],
                h=3.25,
                at=[0, 0, 1.0],
            ),
        ],
        c="drw",
        src="M3",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#131314",
    finish="satin black, rim with a fine bright line",
    refs=[("M3", "plate, field and slot"), ("R_RESET", "sunk field close up"), ("PP", "depth")],
    build=["Sunk tray with a slot."],
)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t8(16.5),
            d=t8(20.0),
            h=two(7.0, "white line on the ridge: 94.2 in PP, 94.9 in FR", 0.5),
            color="#131314",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    dims=dict(
        ridge_d=t8(7.0),
        line_w=t8(16.2),
        line_d=t8(1.0),
        base_below_face=two(3.0, "its foot stands just over the sunk field", 0.5),
    ),
    profile=dict(
        kind="two outlines",
        wide=[[-8.25, -3.1], [8.25, -3.1], [8.25, 7.1], [-8.25, 7.1]],
        narrow=[
            [-10, -3.1],
            [-10, -1.0],
            [-9.5, -0.8],
            [-8.33, -0.69],
            [-7.37, -0.41],
            [-6.47, 0.02],
            [-5.65, 0.59],
            [-4.94, 1.29],
            [-4.23, 2.32],
            [-3.91, 3.0],
            [-3.58, 4.21],
            [-3.5, 5.2],
            [-3.4, 6.8],
            [-2.9, 7.1],
            [2.9, 7.1],
            [3.4, 6.8],
            [3.5, 5.2],
            [3.58, 4.21],
            [3.91, 3.0],
            [4.23, 2.32],
            [4.94, 1.29],
            [5.65, 0.59],
            [6.47, 0.02],
            [7.37, -0.41],
            [8.33, -0.69],
            [9.5, -0.8],
            [10, -1.0],
            [10, -3.1],
        ],
        c="drw",
        src="M3+FAM",
        tol=0.6,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#131314",
    finish="satin black; silver line across the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=t8(100.0, "printed scale from -8 to +8")),
    refs=[
        ("M3", "plan"),
        ("R_RESET", "hollow flanks and ridge close up"),
        ("R_RIGHT", "outline from the side"),
        ("PP", "at an angle"),
    ],
    build=["Side outline pulled 16.5 mm wide.", "Silver line 1.0 mm wide over the ridge."],
)
P.part(
    "zero_light",
    "Zero mark light",
    "led",
    dict(w=t8(4.9), d=t8(1.9), h=est(0.1, "flush lens", 0.1)),
    look=dict(type="led", style="bar"),
    light=dict(colour="#c8ff3a", where="lights at zero"),
    material="plastic",
    colour="#c8ff3a",
    finish="yellow-green when lit, light grey when dark",
    refs=[("TP", "lit beside the slider"), ("R_RESET", "dark"), ("M3", "outline")],
    build=["Flush bar left of the middle of the scale."],
)

# ---- tonearm base --------------------------------------------------------------------------------------------------------
V = (-0.0809, 0.9967, 0)
U = (0.9063, 0.4226, 0)
HS = (-0.5410, 0.8410, 0)  # along the arm body to the player, along the gimbal, along the headshell
arm = lambda v, u=0.0: (float(PX) + v * V[0] + u * V[1], float(PY) + v * V[1] - u * V[0])  # a point on the arm body axis
YAW = math.degrees(math.atan2(U[1], U[0]))
P.part(
    "scale_plate",
    "Plate under the tonearm",
    "plate",
    dict(dia=t8(115.0), h=r9(2.1, "from 87.7 at the edge to 89.8")),
    dims=dict(opening_dia=t8(115.0), inner_dia=t8(88.2), cut_radius=t8(167.9, "cut off along the platter")),
    profile=dict(
        kind="solids",
        base="87.5 above the desk",
        solids=[
            dict(rz=[[0, -1.5], [57.4, -1.5], [57.3, 0.3], [54.0, 1.0], [50.0, 1.75], [47.0, 2.15], [44.0, 2.3], [0, 2.3]]),
            dict(cyl=[335.8, 9], at=[-199.41, 80.19, -5], cut=True),
        ],
        c="drw",
        src="M3+M3R",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#0d0d0e",
    finish="gloss to satin black, no printing",
    detail=["It falls away toward the edge.", "Beside the platter it is cut off along an arc round the spindle."],
    refs=[
        ("M3", "outline with the cut along the platter"),
        ("M3R", "round outline"),
        ("TP", "dark plate"),
        ("R_RIGHT", "edge line in the top plate"),
    ],
    build=["Revolve the profile, cut it round the spindle."],
)
GEAR = [
    [round(r * math.sin(math.radians(3 * k + a)), 3), round(-r * math.cos(math.radians(3 * k + a)), 3)]
    for k in range(120)
    for r, a in ((44.08, -0.75), (44.08, 0.75), (42.6, 0.85), (42.6, 2.15))
]
P.part(
    "height_ring",
    "Ribbed ring under the arm base",
    "dial",
    dict(dia=t8(88.16), h=r9(9.4, "from 89.8 to 99.2")),
    dims=dict(rib_count=t8(120, "counted in the drawing on two stretches", 0), rib_root_dia=t8(85.0), chamfer=r9(1.0)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=GEAR, h=8.4), dict(rz=[[0, 8.4], [43.6, 8.4], [42.6, 9.4], [0, 9.4]])],
        c="drw",
        src="M3R+M3",
        tol=0.3,
    ),
    look=dict(type="arm_height_ring", style="ribbed"),
    material="plastic",
    colour="#111112",
    finish="satin black",
    detail=["120 upright ribs, 3 degrees apart.", "No scale and no mark on it; the manual names no height adjustment."],
    refs=[
        ("M3R", "height and outline"),
        ("M3", "ribs from above"),
        ("BA", "ribs from the rear"),
        ("R_RIGHT", "ribs from the right"),
    ],
    build=["Ribbed outline pulled up, small chamfer on top."],
    unknown=["whether it turns: the manual does not mention it"],
)
P.part(
    "arm_base",
    "Arm base disc",
    "other",
    dict(dia=r9(79.3), h=r9(1.5, "from 99.2 to 100.7")),
    dims=dict(
        groove_dia=t8(80.7, "dark line round it"), slot_x0=t8(394.9), slot_x1=t8(397.9), slot_y0=t8(114.0), slot_y1=t8(127.8)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [39.65, 0], [39.65, 0.8], [38.95, 1.5], [0, 1.5]]),
            dict(box=[3.0, 13.8, 6], at=[17.99, 25.09, -1], cut=True),
        ]
        + [
            dict(xy=q, h=0.3, at=[0, 0, 1.5])
            for q in (
                [[21.1, 21.6], [23.1, 21.6], [22.1, 19.1]],
                [[21.0, 22.7], [23.1, 22.7], [23.1, 23.2], [21.0, 23.2]],
                [[21.1, 26.0], [23.1, 26.0], [22.1, 28.5]],
                [[21.0, 28.7], [23.1, 28.7], [23.1, 29.2], [21.0, 29.2]],
            )
        ],
        c="drw",
        src="M3R+M3",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#111112",
    finish="satin black",
    refs=[("M3", "circle, lever slot and the two raised marks"), ("M3R", "height"), ("TP", "from above")],
    build=["Flat disc with a slot for the lever.", "Two small raised marks beside the slot: arm up, arm down."],
)
P.part(
    "turret",
    "Arm bearing seat",
    "other",
    dict(dia=t8(35.7), h=r9(9.1, "from 100.7 to 109.8")),
    dims=dict(dish_dia=t8(30.0), dish_floor_dia=t8(28.0), hole_dia=t8(14.0), edge_run=t8(2.0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [17.85, 0],
                    [17.85, 8.6],
                    [17.3, 8.85],
                    [15.85, 9.1],
                    [15.0, 9.1],
                    [14.0, 8.3],
                    [7.0, 8.3],
                    [6.0, 7.3],
                    [0, 7.3],
                ]
            )
        ],
        c="drw",
        src="M3+M3R",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#131314",
    finish="satin black",
    refs=[
        ("M3", "circles about the pivot"),
        ("M3R", "height"),
        ("BA", "drum behind the bracket"),
        ("PP", "round seat under the gimbal"),
    ],
    build=["Revolve the profile."],
    unknown=["depth of the dish"],
)
AH = (
    [[-40.0, -10], [0, -10]]
    + [[round(10 * math.sin(math.radians(a)), 3), round(-10 * math.cos(math.radians(a)), 3)] for a in range(10, 180, 10)]
    + [[0, 10], [-34.0, 10]]
)
P.part(
    "antiskate_housing",
    "Anti-skating housing",
    "other",
    dict(w=t8(43.0), d=t8(20.0), h=r9(9.6, "from 99.2 at its end to 108.8")),
    dims=dict(end_radius=t8(10.0), mark_x=t8(405.6), mark_size=t8(2.5, "raised triangle that points at the dial")),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=[[-33.0, -9.6], [0, -9.6]] + AH[2:-2] + [[0, 10], [-33.0, 10]], h=8.1, round=0.35),
            dict(xy=[[-14.3, -1.1], [-11.6, 0], [-14.3, 1.1]], h=0.5, at=[0, 0, 8.1]),
            dict(xy=[[-0.2, -9.9]] + AH[2:-2] + [[-0.2, 9.9], [-3, 9.9], [-3, -9.9]], h=1.6, at=[0, 0, -1.5]),
        ],
        c="drw",
        src="M3+M3R",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#131314",
    finish="satin black",
    refs=[("M3", "outline with the round end"), ("M3R", "height"), ("BA", "arm with the dial on it"), ("TP", "triangle mark")],
    build=["Bar with a round end that runs from the bearing seat to the dial."],
)
P.part(
    "antiskate_dial",
    "ANTI-SKATING dial",
    "dial",
    dict(dia=t8(19.0), h=r9(5.2, "from 108.8 to 114.0")),
    dims=dict(top_dia=r9(16.9)),
    profile=dict(kind="revolve", rz=[[0, 0], [9.5, 0], [9.25, 4.7], [8.45, 5.2], [0, 5.2]], c="drw", src="M3R+M3", tol=0.2),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#1b1b1c",
    finish="grained black, light printing",
    printed=[
        "ANTI-SKATING",
        "0 1 2 3 4 5 6 7",
        "dot at 0, long marks at 1 to 7 and three short marks between; none between 0 and 1",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=t8(180, "from 0 to 7 on its scale", 5)),
    refs=[("M3", "circles and scale"), ("M3R", "outline"), ("TP", "scale")],
    build=["Revolve the profile.", "Printing lies on it: see the prints with level 26.3."],
)
BR = [
    [-35.7, 0],
    [-32.1, 36.7],
    [-31.5, 39.2],
    [-30.0, 40.9],
    [-27.6, 41.5],
    [0, 41.5],
    [0, 36.5],
    [-22.6, 36.5],
    [-24.4, 35.4],
    [-25.1, 32.5],
    [-25.1, 11.5],
    [-23.4, 9.1],
    [8.0, 9.1],
    [8.0, 0],
]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(w=t8(41.6, "left end to the end over the pivot"), d=t8(11.7, "width of the bar"), h=r9(41.5, "from 100.7 to 142.2")),
    dims=dict(
        gap_h=fam(27.0, tol=1.5),
        top_bar_h=photo(5.0, "R_FRONT", "bar from the front", 0.6),
        lean_of_leg=r9(3.4, "leg leans in this much on its way up"),
        leg_w=photo(10.0, "R_FRONT", "leg from the front", 1.0),
        end_radius=t8(5.9),
        edge_radius=t8(1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(pts=BR, d=11.7, round=0.9), dict(cyl=[11.8, 5.0], at=[0, 0, 36.5], round=0.9)],
        c="drw",
        src="M3+M3R+R_FRONT",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#151516",
    finish="satin black",
    detail=[
        "A C-shaped yoke seen from the front: a broad leaning leg on the left, a bar over the top that ends round right over the pivot.",
        "All edges are rounded about 1 mm. The leg is open toward the gimbal: white shows between them in R_FRONT.",
    ],
    refs=[
        ("R_FRONT", "the yoke from the front with the open gap"),
        ("BA", "from the rear"),
        ("M3", "plan, turned 25 degrees"),
        ("M3R", "outline"),
        ("AB1", "at an angle"),
        ("PP", "at an angle"),
    ],
    unknown=["the foot hidden in the bearing seat"],
    build=["Pull the outline 11.7 mm deep.", "Round the edges, round the end over the pivot."],
)


def FRAME(x0, z0, x1, z1, r, n=5):
    return [
        [round(x + r * math.cos(math.radians(a + 90 * k / n)), 3), round(q + r * math.sin(math.radians(a + 90 * k / n)), 3)]
        for x, q, a in ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180), (x1 - r, z0 + r, 270))
        for k in range(n + 1)
    ]


GF = lambda top: FRAME(-22.3, 1.6, 17.9, top, 4.8)[:18] + [[-10.0, 0], [6.0, 0]] + FRAME(-22.3, 1.6, 17.9, top, 4.8)[18:]
P.part(
    "gimbal",
    "Gimbal frame",
    "other",
    dict(w=t8(40.2, "from 22.3 left to 17.9 right of the pivot"), d=t8(9.8), h=r9(27.2, "from 110.0 to 137.2")),
    dims=dict(
        bar_left=r9(4.4, tol=0.5),
        bar_right=fam(4.5),
        bar_top=r9(5.0, tol=0.8),
        corner_r=r9(4.8),
        window_z0=r9(114.4),
        window_z1=r9(131.3),
        rear_top_z=r9(135.6, "the rear half is 1.6 lower"),
        cross_tube_dia=r9(12.1),
        edge_radius=t8(1.0),
        side_hole_dia=r9(5.9),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=GF(27.2), d=5.2, at=[0, 1.85, 0], round=0.9),
            dict(pts=GF(25.6), d=5.6, at=[0, -2.55, 0], round=0.9),
            dict(pts=FRAME(-17.9, 4.4, 13.4, 21.3, 2.2), d=30, cut=True),
            dict(cyl=[12.1, 31.4], at=[-17.95, 0, 12.9], axis=[1, 0, 0], colour="#1d1d1f"),
            dict(cyl=[5.9, 1.0], at=[-22.5, 0, 12.9], axis=[1, 0, 0], colour="#8b8b8d", metal=True),
        ],
        c="drw",
        src="M3+M3R",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#151516",
    finish="satin black, black tube across",
    detail=[
        "A rounded frame that hangs in the bracket on the pivot screw and turns with the arm; its lower bar is thicker in the middle.",
        "The arm body tilts on a cross tube held by two side screws.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(65, "from the rest to the end of a record", 10)),
    refs=[
        ("M3R", "outline, window and tube"),
        ("M3", "plan"),
        ("R_FRONT", "frame and cross tube"),
        ("R_RIGHT", "right side with its screw"),
        ("AB1", "at an angle"),
    ],
    build=["Rounded frame with 4.5 to 5 mm bars.", "Cross tube through it."],
    unknown=["inner edge of the right bar"],
)
P.part(
    "pivot_screw",
    "Pivot screw",
    "screw",
    dict(dia=t8(6.0), h=r9(0.5, "from 142.2 to 142.7")),
    dims=dict(inner_dia=t8(4.5), core_dia=t8(3.4), slot_w=t8(0.6, tol=0.2), slot_deg=t8(-20, tol=10)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.0, 0.5], bevel=0.2),
            dict(rz=[[2.25, 0.3], [2.3, 0.3], [2.3, 0.6], [2.25, 0.6], [2.25, 0.3]], cut=True),
            dict(box=[3.4, 0.6, 1], at=[0, 0, 0.2], cut=True),
        ],
        c="drw",
        src="M3+M3R",
        tol=0.2,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#cfcfd1",
    finish="bright",
    refs=[("M3", "three circles and the slot"), ("PP", "bright screw with notches"), ("R_RIGHT", "side screw")],
    build=["Bright ring nut with a slotted screw in it."],
)

# ---- arm -----------------------------------------------------------------------------------------------------------------
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=t8(14.0), h=t8(48.4, "length along the arm")),
    dims=dict(front_dia=t8(12.1), cone_from=t8(39.2)),
    profile=dict(
        kind="revolve",
        base="rear end; runs along the arm",
        rz=[[0, 0], [6.7, 0], [7.0, 0.3], [7.0, 39.2], [6.05, 48.1], [5.8, 48.4], [0, 48.4]],
        c="drw",
        src="M3",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#19191b",
    finish="satin to gloss black",
    refs=[("M3", "outline from above"), ("TP", "black body with its front cone"), ("R_RIGHT", "from the right")],
    build=["Revolve the profile and lay it along the arm."],
)


def arc(p, a0, a1, r, n=9):
    out = []
    for i in range(1, n + 1):
        a = a0 + (a1 - a0) * i / n
        m = math.radians((a + a0) / 2)
        L = 2 * r * math.sin(math.radians(abs(a - a0) / 2))
        out.append((p[0] + L * math.sin(m), p[1] + L * math.cos(m)))
    return out


A0, A1 = arm(28.5, -0.19), arm(33.6, -0.19)
P1 = arc(A1, -4.64, 10.37, 65.4)
L1 = (388.45, 214.45)
P2 = arc(L1, 10.37, -32.75, 50.0, 14)
END = (371.05, 266.5)
TUBE = [[round(a - float(PX), 3), round(b - float(PY), 3), 0] for a, b in [A0, A1] + P1 + [L1] + P2 + [END]]
P.part(
    "arm_tube",
    "Arm tube",
    "other",
    dict(dia=t8(9.5), h=t8(9.5)),
    dims=dict(
        bend_1_radius=t8(65.4, tol=1),
        bend_1_deg=t8(15.0, tol=0.4),
        bend_2_radius=t8(50.0, tol=0.5),
        bend_2_deg=t8(43.1, tol=0.4),
        length=round(sum(math.dist(a, b) for a, b in zip(TUBE, TUBE[1:])), 1),
    ),
    profile=dict(kind="path", dia=9.5, path=TUBE, base="the pivot at the height of the tube axis", c="drw", src="M3", tol=0.3),
    look=dict(type="tonearm"),
    material="steel or aluminium tube",
    colour="#1a1a1b",
    finish="satin black",
    detail=[
        "The S: straight 5 mm, bend to the right (radius 65.4, 15 degrees), straight 69 mm, bend to the left (radius 50, 43 degrees), straight 19 mm.",
        "It lies level at 122.9 above the desk.",
    ],
    refs=[
        ("M3", "both edges of the tube"),
        ("TP", "black tube from above"),
        ("PP", "at an angle"),
        ("R_RIGHT", "level tube from the right"),
    ],
    build=["Sweep a 9.5 mm circle along the path."],
)
P.part(
    "locking_nut",
    "Headshell lock nut",
    "ring",
    dict(dia=t8(14.0), h=t8(13.5, "length along the arm")),
    dims=dict(
        body_dia=t8(13.0),
        knurl_from=t8(2.5),
        knurl_to=t8(6.4),
        bore_dia=photo(9.2, "R_FRONT", "dark opening against the bright face", 0.6),
        pin_pitch=photo(2.8, "R_FRONT", "four gilt pins", 0.4),
        slot_w=photo(1.6, "R_RESET", "notches above and below in the face", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="end of the tube; runs toward the shell",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [6.2, 0],
                    [6.5, 0.3],
                    [6.5, 2.4],
                    [7.0, 2.7],
                    [7.0, 6.2],
                    [6.5, 6.5],
                    [6.5, 13.1],
                    [6.1, 13.4],
                    [0, 13.4],
                ]
            ),
            dict(cyl=[9.2, 9], at=[0, 0, 6.5], cut=True),
            dict(box=[1.6, 13, 3], at=[0, 0, 11.5], cut=True, within=dict(cyl=[11.4, 30])),
            dict(rz=[[4.65, 13.2], [6.05, 13.2], [6.05, 13.5], [4.65, 13.5], [4.65, 13.2]], colour="#b9a68e", metal=True),
            dict(cyl=[9.1, 0.4], at=[0, 0, 6.6], colour="#050505"),
        ]
        + [dict(cyl=[1.3, 3.2], at=[a, b, 6.9], colour="#d2a65c", metal=True) for a in (-1.4, 1.4) for b in (-1.4, 1.4)],
        c="drw",
        src="M3+R_FRONT",
        tol=0.4,
    ),
    look=dict(type="locking_nut"),
    material="metal",
    colour="#19191a",
    finish="black, one band of diamond knurling, bright face, four gilt pins inside",
    detail=["The unit comes without a headshell: the open end shows its bright face with two notches and four gilt pins."],
    motion=dict(kind="rotate", axis="along the arm", range_deg=est(30, "bayonet lock", 15)),
    refs=[
        ("M3", "outline with the knurled band"),
        ("R_FRONT", "open end with four pins"),
        ("R_RESET", "open end close up"),
        ("PP", "at an angle"),
    ],
    build=["Revolve the profile, diamond knurl on the 3.9 mm band.", "Bore with a bright ring round it and four pins."],
)

# ---- weight --------------------------------------------------------------------------------------------------------------
P.part(
    "rear_shaft",
    "Weight shaft",
    "other",
    dict(dia=t8(13.95), h=t8(48.9, "from the arm body to its rear end")),
    dims=dict(
        line_w=t8(0.6, "white line along the top, 10.9 long"),
        bore_dia=r9(10.9),
        bore_flat_z=r9(120.4),
        groove=t8(1.3, "narrow groove where it meets the arm body"),
    ),
    profile=dict(
        kind="solids",
        base="rear end of the arm body; runs to the rear",
        solids=[
            dict(rz=[[0, 0], [6.5, 0], [6.5, 1.3], [6.95, 1.6], [6.95, 47.4], [5.45, 48.9], [0, 48.9]]),
            dict(cyl=[9.5, 12], at=[0, 0, 39], cut=True),
            dict(cyl=[9.4, 0.4], at=[0, 0, 39.1], colour="#050505"),
        ],
        c="drw",
        src="M3+M3R",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="metal tube",
    colour="#19191b",
    finish="satin black, short white line on top as the pointer of the scale",
    refs=[("M3", "outline, groove and white line"), ("M3R", "open rear end"), ("BA", "open rear end"), ("PP", "thick shaft")],
    build=["Revolve the profile and lay it along the arm; open at the rear."],
)
GL = {
    "0": (
        1.1,
        [
            [
                (0.55, 0),
                (0.15, 0.2),
                (0, 0.8),
                (0, 1.85),
                (0.15, 2.45),
                (0.55, 2.65),
                (0.95, 2.45),
                (1.1, 1.85),
                (1.1, 0.8),
                (0.95, 0.2),
                (0.55, 0),
            ]
        ],
    ),
    "1": (0.55, [[(0, 2.0), (0.45, 2.65), (0.45, 0)]]),
    "2": (1.15, [[(0, 1.95), (0.15, 2.45), (0.55, 2.65), (1.0, 2.45), (1.1, 1.95), (0.9, 1.4), (0.2, 0.6), (0, 0), (1.15, 0)]]),
    "3": (
        1.15,
        [
            [
                (0, 2.1),
                (0.2, 2.5),
                (0.6, 2.65),
                (1.0, 2.4),
                (1.05, 1.9),
                (0.9, 1.5),
                (0.45, 1.4),
                (0.95, 1.3),
                (1.15, 0.8),
                (1.0, 0.2),
                (0.55, 0),
                (0.15, 0.15),
                (0, 0.6),
            ]
        ],
    ),
    "5": (
        1.15,
        [
            [
                (1.05, 2.65),
                (0.25, 2.65),
                (0.1, 1.35),
                (0.55, 1.65),
                (1.0, 1.4),
                (1.15, 0.85),
                (0.95, 0.2),
                (0.5, 0),
                (0.1, 0.15),
                (0, 0.55),
            ]
        ],
    ),
    ".": (0.2, [[(0.1, 0), (0.1, 0.16)]]),
}  # plain stroke figures, x to the right, y outward, mm
cone = lambda r, a: [
    round(-r * math.sin(a), 3),
    round(-r * math.cos(a), 3),
    round((r - 7.8) * 0.558 - 0.04, 3),
]  # a point on the cone; a = clockwise from the top as seen from the front
SCALE = []
for k in range(40):
    a, big = math.radians(9 * k), k % 5 == 0
    SCALE.append(dict(path=[cone(8.05, a), cone(10.35 if big else 9.1, a)], dia=0.24, colour="#c9c9c9"))
    if big:
        t = "%g" % (k / 10)
        wide = sum(GL[c][0] for c in t) + 0.42 * (len(t) - 1)
        u = -wide / 2
        for c in t:
            SCALE += [
                dict(path=[cone(10.95 + gy / 1.145, a + (u + gx) / 12.1) for gx, gy in st], dia=0.24, colour="#c9c9c9")
                for st in GL[c][1]
            ]
            u += GL[c][0] + 0.42
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "dial",
    dict(dia=t8(30.5), h=t8(8.2, "length along the arm")),
    dims=dict(
        cone_dia_front=t8(15.6),
        cone_dia_rear=t8(29.4),
        knurl_len=t8(3.8),
        ribs=t8(96, "rib pitch 1.0 mm at the middle of the drawing", 2),
        scale_step_deg=t8(9.0),
        long_mark=t8(2.6, tol=0.3),
        short_mark=t8(1.2, tol=0.3),
        figure_h=t8(3.0, "along the cone", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="front end; runs to the rear",
        solids=[
            dict(rz=[[7.0, 0], [7.8, 0], [14.7, 3.85], [14.7, 4.35], [15.0, 4.4], [15.0, 8.1], [7.0, 8.1], [7.0, 0]]),
            dict(
                xy=[
                    [round(r * math.cos(math.radians(3.75 * k + a)), 3), round(r * math.sin(math.radians(3.75 * k + a)), 3)]
                    for k in range(96)
                    for r, a in ((14.9, 0), (15.25, 1.9))
                ],
                holes=[
                    [
                        [round(7.0 * math.cos(math.radians(10 * k)), 3), round(7.0 * math.sin(math.radians(10 * k)), 3)]
                        for k in range(36)
                    ]
                ],
                h=3.7,
                at=[0, 0, 4.35],
            ),
        ]
        + SCALE,
        c="drw",
        src="M3",
        tol=0.3,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="plastic",
    colour="#101011",
    finish="satin black, light printing on the cone, ribbed edge",
    printed=["0", "0.5", "1", "1.5", "2", "2.5", "3", "3.5", "a mark every 0.1"],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None),
    refs=[("M3", "outline and scale"), ("PP", "scale on the cone"), ("TP", "ribs")],
    build=[
        "Revolve the profile, fine ribs on the edge.",
        "The scale on the cone is given as thin strokes that lie on it: 0 on top, 0.5 every 45 degrees clockwise seen from the front, a short mark every 0.1. Replace them by a print of the same size if you like.",
    ],
)
P.part(
    "counterweight",
    "Balance weight",
    "other",
    dict(dia=t8(31.0), h=t8(25.7, "length along the arm")),
    dims=dict(body_len=t8(16.7), band_core_dia=t8(27.5), rear_ring_dia=t8(30.0), bore_dia=r9(15.1), rear_bevel_dia=r9(29.0)),
    profile=dict(
        kind="solids",
        base="front end; runs to the rear",
        solids=[
            dict(
                rz=[
                    [7.0, 0],
                    [14.4, 0],
                    [15.5, 0.6],
                    [15.5, 16.2],
                    [15.0, 16.7],
                    [13.75, 16.8],
                    [13.75, 23.6],
                    [15.0, 23.7],
                    [15.0, 25.2],
                    [14.5, 25.7],
                    [7.55, 25.4],
                    [7.0, 24.6],
                    [7.0, 0],
                ]
            )
        ],
        c="drw",
        src="M3+M3R",
        tol=0.2,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#1b1b1d",
    finish="satin black",
    detail=[
        "Plain body, a toothed band near the rear end, a flat rear face with a round bore in which the open shaft shows.",
        "In the test photos R_RIGHT and R_LEFT the weight sits on the shaft back to front; the maker pictures and the manual show it as given here.",
    ],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None, travel_mm=est(10, "moves on its thread", 4)),
    refs=[("M3", "outline and band"), ("M3R", "rear face"), ("BA", "rear face"), ("PP", "at an angle")],
    build=["Revolve the profile."],
)
P.part(
    "weight_band",
    "Toothed band of the weight",
    "ring",
    dict(dia=t8(30.9, tol=0.3), h=t8(7.0, "both rows")),
    dims=dict(teeth=t8(59, "tooth pitch 6.1 degrees in the drawing", 1)),
    profile=dict(
        kind="solids",
        base="front edge of the first row; runs to the rear",
        solids=[
            dict(
                xy=[
                    [
                        round(r * math.cos(math.radians(a + 360 * k / 59)), 3),
                        round(r * math.sin(math.radians(a + 360 * k / 59)), 3),
                    ]
                    for k in range(59)
                    for r, a in ((15.0, -2.6), (15.45, -1.5), (15.45, 1.5), (15.0, 2.6))
                ],
                h=3.1,
                at=[0, 0, b],
            )
            for b in (0.15, 3.75)
        ]
        + [dict(cyl=[29.4, 7.0])],
        c="drw",
        src="M3",
        tol=0.3,
    ),
    look=dict(type="ring"),
    material="metal",
    colour="#141415",
    finish="satin black",
    refs=[("M3", "two rows of teeth with a groove between"), ("TP", "the same"), ("R_RIGHT", "close up")],
    build=["Two toothed rows side by side."],
)

# ---- arm rest, clamp, lifter ---------------------------------------------------------------------------------------------
REST = [
    [-11.9, 7.0],
    [-11.6, 7.8],
    [-10.9, 8.2],
    [-4.5, 8.2],
    [-3.3, 7.5],
    [-1.5, 7.2],
    [0.3, 7.5],
    [1.5, 8.2],
    [2.6, 9.6],
    [3.3, 11.4],
    [3.5, 12.8],
    [3.5, 23.9],
    [3.75, 24.6],
    [4.3, 25.1],
    [4.9, 25.2],
    [5.5, 25.05],
    [6.05, 24.5],
    [6.3, 23.8],
    [6.3, 7.4],
    [5.95, 6.2],
    [4.85, 3.6],
    [3.7, 1.3],
    [3.2, 0],
    [-3.1, 0],
    [-3.75, 2.3],
    [-4.4, 4.2],
    [-5.7, 5.0],
    [-8.4, 5.5],
    [-10.75, 5.9],
    [-11.6, 6.2],
]
CLAMP = (
    [
        [-8.95, 8.4],
        [-8.45, 8.95],
        [-7.6, 8.75],
        [-5.5, 7.25],
        [-4.0, 6.9],
        [-1.8, 6.95],
        [0.2, 6.98],
        [2.6, 6.45],
        [4.6, 5.55],
        [6.7, 4.3],
        [8.2, 2.4],
        [8.95, 0],
        [8.7, -1.7],
        [7.2, -4.3],
        [5.8, -5.5],
        [4.6, -5.4],
        [4.8, -1.3],
    ]
    + [[round(4.9 * math.sin(math.radians(a)), 3), round(4.9 * math.cos(math.radians(a)), 3)] for a in range(90, -96, -15)]
    + [[-4.6, -1.7], [-4.9, -1.2], [-6.0, 1.8], [-7.05, 3.4]]
)
NOSE = [
    [-11.0, 12.0],
    [-10.0, 40.6],
    [-7.4, 52.9],
    [-5.8, 55.1],
    [-3.5, 57.0],
    [-0.9, 57.8],
    [1.8, 57.6],
    [4.2, 56.6],
    [6.1, 54.8],
    [7.4, 52.5],
    [10.0, 14.0],
]
P.part(
    "rest_housing",
    "Arm rest housing",
    "other",
    dict(w=t8(21.0), d=t8(45.8), h=r9(8.6, "from 100.7 to 109.3", 0.4)),
    dims=dict(
        boss_dia=t8(9.0),
        boss_h=end(1.2, tol=0.5),
        end_y=t8(153.6),
        hangs_below=end(1.2, "its front end hangs down beside the ribbed ring", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="100.7 above the desk; the point is the pivot",
        solids=[
            dict(xy=NOSE, h=8.6, round=0.5),
            dict(xy=[[-8.9, 46.0]] + NOSE[2:-1] + [[7.7, 46.0]], h=2.0, at=[0, 0, -1.2]),
            dict(cyl=[9.0, 1.2], at=[0, 50.0, 8.6], bevel=0.3),
            dict(cyl=[8.5, 0.3], at=[0, 29.9, 8.6], bevel=0.1),
            dict(cyl=[3.6, 0.7], at=[0, 29.9, 8.6], colour="#77777a", metal=True),
        ],
        c="drw",
        src="M3+R_RIGHT",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    refs=[
        ("M3", "outline"),
        ("R_RIGHT", "bar with the boss of the rest"),
        ("R_FRONT", "round end from the front"),
        ("PP", "flat nose"),
    ],
    build=["Long flat nose that carries rest and clamp."],
)
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(w=t8(18.5), d=t8(7.0), h=two(25.2, "from 110.5 to 135.7; R_RIGHT gives 135.0", 1.0)),
    dims=dict(
        prong_w=fam(2.8),
        prong_top_z=two(135.7, tol=1.0),
        saddle_dia=t8(9.5, "the tube lies in it"),
        turned_deg=t8(10.0, "counterclockwise seen from above"),
    ),
    profile=dict(
        kind="solids",
        base="110.5 above the desk; the point is the boss, x 378.4, y 145.8; pull the front outline 7.0 deep",
        solids=[dict(pts=REST, d=7.0, round=0.3)],
        c="drw",
        src="M3+R_RIGHT+FAM",
        tol=0.8,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#151516",
    finish="satin black",
    detail=[
        "One piece: a short flat arm on the left, a shallow saddle for the tube, a tall thin prong on the right with a rounded top.",
        "Below the saddle it narrows to a stem on the round boss.",
    ],
    refs=[
        ("AB1", "free of the arm: prong, saddle and left arm"),
        ("R_RIGHT", "prong from the right"),
        ("M3", "plan"),
        ("TP", "from above"),
    ],
    build=["Pull the front outline 7 mm deep, round the edges .3 mm."],
)
P.part(
    "arm_clamp",
    "Arm clamp",
    "other",
    dict(w=fam(18.0), d=t8(2.0, "thickness along the tube"), h=fam(14.5)),
    dims=dict(over_tube=fam(2.3), behind_rest=t8(2.0, "distance to the rest", 0.4)),
    profile=dict(
        kind="solids",
        base="the middle of the tube in the rest",
        solids=[dict(pts=CLAMP, d=2.0, round=0.3)],
        c="est",
        src="FAM+TP+AB1",
        tol=0.8,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#161617",
    finish="satin black",
    motion=dict(kind="swing", axis="along the arm", range_deg=est(100, "swings off the tube to the right", 30)),
    detail=["The drawing in the manual shows it swung open to the right; TP and R_TOP show it closed over the tube."],
    refs=[("TP", "closed over the tube"), ("M3", "swung open: 12.4 wide, 2.0 thick"), ("AB1", "hook beside the prong")],
    build=[
        "Flat hook 2 mm thick behind the rest: over the tube, a tab that points up on the left, a round hub behind the prong."
    ],
    unknown=["its exact front outline: taken from the PLX-500"],
)
ARC = (
    lambda rm, hw, a0, a1, n=20: [
        [
            round((rm + hw) * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(-(rm + hw) * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]
    + [
        [
            round(rm * math.sin(math.radians(a1)) + hw * math.sin(math.radians(a1 + 22.5 * k)), 3),
            round(-rm * math.cos(math.radians(a1)) - hw * math.cos(math.radians(a1 + 22.5 * k)), 3),
        ]
        for k in range(1, 8)
    ]
    + [
        [
            round((rm - hw) * math.sin(math.radians(a1 + (a0 - a1) * i / n)), 3),
            round(-(rm - hw) * math.cos(math.radians(a1 + (a0 - a1) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]
    + [
        [
            round(rm * math.sin(math.radians(a0)) + hw * math.sin(math.radians(a0 + 180 + 22.5 * k)), 3),
            round(-rm * math.cos(math.radians(a0)) - hw * math.cos(math.radians(a0 + 180 + 22.5 * k)), 3),
        ]
        for k in range(1, 8)
    ]
)  # a curved bar with round ends
P.part(
    "lifter_bar",
    "Arm lifter",
    "other",
    dict(
        w=t8(45.5, "from x 341.7 to 387.2", 0.3),
        d=t8(26.8, tol=0.4),
        h=fam(7.0, "its ridge is measured at 113.8 (FR) and 114.4 (PP); the thickness is that of the PLX-500"),
    ),
    dims=dict(
        radius=t8(37.7),
        band_w=t8(4.5),
        ridge_w=t8(2.2),
        end_right_deg=t8(169.9, "degrees from the rear edge, clockwise", 1),
        end_left_deg=t8(246.1, tol=1),
        ridge_right_deg=t8(180, tol=1),
        post_dia=t8(3.0),
        post_seat_dia=t8(4.1),
    ),
    profile=dict(
        kind="solids",
        base="106.9 above the desk; the point is the pivot",
        solids=[
            dict(xy=ARC(37.7, 2.25, 169.9, 246.1), h=5.3, round=0.4),
            dict(xy=ARC(37.7, 1.1, 180.0, 246.1), h=7.0, colour="#2a2a2c", round=0.4),
            dict(cyl=[3.0, 6.4], at=[-23.82, 23.98, -6.0], colour="#8d8d90", metal=True),
            dict(cyl=[8.2, 3.0], at=[-23.82, 23.98, -0.4]),
            dict(xy=[[-27.0, 23.5], [-22.0, 20.5], [-9.0, 31.0], [-9.0, 36.5], [-14.0, 35.5]], h=2.6, at=[0, 0, -0.2]),
        ],
        c="drw",
        src="M3+FAM",
        tol=0.8,
    ),
    look=dict(type="arm_lift"),
    material="plastic with a soft ridge",
    colour="#121213",
    finish="satin black",
    detail=[
        "A curved bar round the pivot with round ends; it runs on under the tube to the right of the rest.",
        "The tube lies on the soft ridge when the arm is lifted.",
    ],
    motion=dict(kind="lift", axis="z", travel_mm=est(8.0, "arm up and down", 3)),
    refs=[
        ("M3", "curved bar with its ridge and post"),
        ("TP", "the same"),
        ("R_FRONT", "bar from the front"),
        ("PP", "at an angle"),
    ],
    build=["Curved band with a narrow ridge on top, one post below."],
    unknown=["its thickness: taken from the PLX-500"],
)
P.part(
    "lifter_lever",
    "Arm lifter lever",
    "switch",
    dict(dia=t8(5.5, "thick end of the handle", 0.3), h=r9(29.0, "from 100.0 to 129.0")),
    dims=dict(
        handle_len=t8(17.7, "in space, from plan and rear view", 1),
        tip_dia=t8(3.0),
        tip_z=r9(127.5, "middle of the round tip"),
        rod_dia=t8(2.4),
    ),
    profile=dict(
        kind="solids",
        base="100.7 above the desk; the point is the middle of the slot",
        solids=[
            dict(path=[[0.0, -1.4, -1.2], [0.2, -0.4, 3.3], [0.6, 2.6, 9.3], [1.1, 5.6, 13.8]], dia=2.4),
            dict(
                rz=[[0, 0], [2.3, 0], [2.75, 3.2], [1.5, 16.3], [1.25, 17.2], [0.7, 17.8], [0, 18.0]],
                at=[1.1, 5.4, 13.5],
                axis=[1.9, 11.9, 13.0],
            ),
        ],
        c="drw",
        src="M3+M3R",
        tol=0.6,
    ),
    look=dict(type="cue_lever"),
    material="plastic handle on a bent rod",
    colour="#141415",
    finish="satin black handle, dark metal rod",
    motion=dict(kind="swing", axis="x", range_deg=est(50, "from arm down to arm up", 15), positions=["up", "down"]),
    detail=[
        "As drawn in the manual and in the test photos: it points up to the player. In TP and PP the handle is turned to the right on its rod."
    ],
    refs=[("M3", "plan"), ("M3R", "height"), ("R_RIGHT", "outline from the right"), ("R_FRONT", "from the front")],
    build=["Bent rod out of the slot, on it a handle that is thickest near the rod and runs out to a small round tip."],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
MX, MY = 225.0, 176.0
P.place("case", "body", MX, MY, r9(30.1))
P.place("gap_strip", "body.gap", MX, MY, r9(82.1), parent="body")
P.place("top_cover", "cover", MX, MY, r9(82.6))
P.place("platter_well", "cover.well", CX, CY, photo(80.0, "R_BOX", "floor", 2), parent="cover")
P.place("motor_hub", "motor_hub", CX, CY, est(79.0, "inside the round opening", 3), parent="cover.well")
P.place("tray", "tray", MX, und(174.65, tol=1), r9(18.1), parent="body")
P.place("sill", "rear.sill", r9(225.0), und(63.7, tol=1), r9(19.9), parent="body")
P.place("rating_label", "rating_label", und(158.0), und(101.2), r9(18.1), parent="tray", axis=[0, 0, -1])
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot_socket", f"foot_{n}.socket", a, b, r9(26.1), parent="body")
    P.place("foot_neck", f"foot_{n}.neck", a, b, r9(21.1), parent=f"foot_{n}")
    P.place("foot", f"foot_{n}", a, b, r9(1.1), parent="body")
    P.place("foot_pad", f"foot_{n}.pad", a, b, r9(0.0), parent=f"foot_{n}")
for n, a in zip("lr", HX):
    P.place(
        "hinge_mount",
        f"hinge_{n}",
        r9(a),
        t8(1.8, "wall behind it, 1.5 + 1.8 stand out", 0.4),
        r9(63.1),
        face="rear",
        parent="body",
    )
PN = und(52.5, "front of the socket panel", 1.5)
P.place("rear_panel", "rear.panel", r9(225.0), 54.1, r9(45.0), face="rear", parent="body")
P.put(
    "rca_out_red",
    "rear.phono_r",
    (r9(268.0), r9(48.4)),
    "rear",
    "PHONO OUT R",
    face="rear",
    label="R",
    face_y=52.5,
    manual_ref="6",
)
P.put(
    "rca_out", "rear.phono_l", (r9(246.0), r9(48.4)), "rear", "PHONO OUT L", face="rear", label="L", face_y=52.5, manual_ref="6"
)
P.put("gnd_post", "rear.gnd", (r9(225.9), r9(51.8)), "rear", "GND", face="rear", label="GND", face_y=52.5)
P.put("ac_inlet", "rear.ac_in", (r9(157.0), r9(46.4)), "rear", "AC IN", face="rear", label="AC IN~100-240V", face_y=52.5)
for n, (a, b) in enumerate(((308.0, 51.8), (275.0, 39.4), (253.0, 39.4))):
    P.place("panel_screw", f"rear.panel_screw_{n + 1}", r9(a), PN, r9(b), face="rear", parent="rear.panel")
for n, a in enumerate((179.0, 271.0)):
    P.place("recess_screw", f"rear.recess_screw_{n + 1}", r9(a), und(10.8, tol=1), r9(67.1), axis=[0, 0, -1], parent="body")

# ---- placement: deck -----------------------------------------------------------------------------------------------------
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=PZ,
    rim=dict(
        bottom_r=166.0,
        bottom_h=-0.7,
        lip_r=164.53,
        cone_bottom_h=1.9,
        cone_top_r=150.32,
        cone_top_h=9.7,
        chamfer_top_r=147.95,
        top_h=11.8,
    ),
    strobe=dict(
        rows=[
            dict(r_top_view=r, count=n, dot_mm=b, first_deg=ph, reads=t)
            for (r, n, ph, b, _), t in zip(ROWS, ("33 at 50 Hz", "45 at 50 Hz", "33 at 60 Hz", "45 at 60 Hz"))
        ],
        rise_mm=0.4,
        lit="red beside the power knob",
    ),
    slipmat=dict(dia=295.0, top_h=15.0, thickness=2.5, ring_r=136.8, ring_w=2.2, color="#171718"),
    manual_ref="platter",
)
P.place("slip_sheet", "deck.slip_sheet", CX, CY, r9(99.5), parent="deck.platter")
P.place("slip_mat", "deck.slip_mat", CX, CY, r9(100.2), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=102.7)
PWX, PWY = t8(26.4), t8(280.5)
P.place("power_ring", "deck.power.ring", PWX, PWY, H - 1.6)
P.put(
    "power_sleeve",
    "deck.power",
    (PWX, PWY),
    "deck",
    "POWER knob",
    face_dia=25.0,
    cap_dia=27.3,
    legend="OFF to ON arc and POWER on the knob",
    manual_ref="1",
)
P.place("power_cap", "deck.power.cap", PWX, PWY, H, parent="deck.power")
P.put(
    "strobe_window",
    "deck.strobe_light",
    (PWX, PWY),
    "deck",
    "Strobe light",
    arc=dict(centre=[26.4, 280.5], r=13.6, from_deg=-50, to_deg=20),
)
SX, SY = t8(33.416), t8(324.5)
P.place("start_frame", "deck.start_frame", SX, SY, H - 1.5)
P.put("start_cap", "deck.start_stop", (SX, SY), "deck", "START/STOP", cap_text="START/STOP", manual_ref="2")
P.place("key_frame", "deck.key_frame", t8(81.5), t8(336.0), H - 1.5)
P.place("key_frame", "deck.key_frame_right", t8(402.1), t8(336.0), H - 1.5)
for n, a in ((33, 69.6), (45, 93.4)):
    P.put(
        "speed_key",
        f"deck.speed_{n}",
        (t8(a), t8(336.0)),
        "deck",
        f"Speed {n}",
        legend=str(n),
        light_color="#ff1a55",
        group_label="78",
    )
P.put("reverse_key", "deck.reverse", (t8(390.2), t8(336.0)), "deck", "REVERSE", legend="REVERSE", light_color="#ff1a55")
P.put(
    "range_key",
    "pitch.range",
    (t8(414.0), t8(336.0)),
    "pitch",
    "PITCH RANGE",
    label="PITCH RANGE",
    legend="16%",
    light_color="#4be04f",
)
P.place("light_pod", "deck.light_pod", t8(266.0), t8(335.0), H - 2.0)
P.put("stylus_light", "deck.stylus_light", (t8(259.0), t8(335.0)), "deck", "Stylus light", raised=True, h_up=29.7, manual_ref="7")
P.put("light_switch", "deck.stylus_light_switch", (t8(273.0), t8(335.0)), "deck", "Stylus light switch", manual_ref="7")
P.put("headshell_stand", "deck.headshell_stand", (t8(316.78), t8(28.31)), "deck", "Headshell stand", z_base=H - 16.0)
P.put("storage_well", "deck.storage_well", (t8(36.0), t8(37.0)), "deck", "Storage well", z_base=H - 17.0, h=0.1)
P.put("reset_button", "pitch.reset", (t8(380.0), t8(293.0)), "pitch", "RESET", label="RESET", z_base=H - 3.0)
P.place("tempo_plate", "pitch.plate", t8(414.0), t8(248.0), H - 4.2)
P.put(
    "tempo_cap",
    "pitch.fader",
    (t8(414.0), t8(248.0)),
    "pitch",
    "Tempo slider",
    slot=dict(x=414.0, y0=192.5, y1=303.5, w=3.0),
    travel_mm=100.0,
    range="+-8, 16, 50 %",
    orientation="vertical",
)
P.put("zero_light", "pitch.zero_light", (t8(399.35), t8(248.0)), "pitch", "Zero light", light_color="#c8ff3a")

# ---- placement: tonearm --------------------------------------------------------------------------------------------------
on = lambda q, i, x, y, zz, **k: P.place(q, i, t8(round(x, 3)), t8(round(y, 3)), r9(zz), **k)
rear = [-q for q in V]
on("scale_plate", "tonearm.scale_plate", PX, PY, 87.5)
on("height_ring", "tonearm.height_ring.ring", PX, PY, 89.8)
on("arm_base", "tonearm.base", PX, PY, 99.2, parent="tonearm.height_ring.ring")
on("turret", "tonearm.turret", PX, PY, 100.7, parent="tonearm.base")
on("antiskate_housing", "tonearm.anti_skating.housing", 418.40, 101.96, 100.7, parent="tonearm.base")
on("antiskate_dial", "tonearm.anti_skating.dial", 418.40, 101.96, 108.8, parent="tonearm.anti_skating.housing")
on("arm_bracket", "tonearm.bracket", PX, PY, 100.7, rot=round(YAW, 2), parent="tonearm.turret")
on("gimbal", "tonearm.gimbal", PX, PY, 110.0, rot=round(YAW, 2), parent="tonearm.bracket")
on("pivot_screw", "tonearm.pivot_screw_top", PX, PY, 142.2, rot=-20, parent="tonearm.bracket", face="top")
on(
    "pivot_screw",
    "tonearm.pivot_screw_side",
    float(PX) + 17.8 * U[0],
    float(PY) + 17.8 * U[1],
    122.9,
    axis=U,
    rot=60,
    parent="tonearm.gimbal",
)
x, y = arm(-18.78, -0.19)
on("arm_body", "tonearm.body", x, y, 122.9, axis=V, parent="tonearm.gimbal")
on("arm_tube", "tonearm.tube", PX, PY, 122.9, parent="tonearm.body")
on("rear_shaft", "tonearm.rear_shaft", x, y, 122.9, axis=rear, parent="tonearm.body")
x, y = arm(-27.33, -0.15)
on("pressure_ring", "tonearm.pressure_ring", x, y, 122.9, axis=rear, parent="tonearm.counterweight")
x, y = arm(-35.98, -0.15)
on("counterweight", "tonearm.counterweight", x, y, 122.9, axis=rear, parent="tonearm.rear_shaft")
x, y = arm(-52.69, -0.15)
on("weight_band", "tonearm.weight_band", x, y, 122.9, axis=rear, parent="tonearm.counterweight")
on("locking_nut", "tonearm.locking_nut.nut", *END, 122.9, axis=HS, parent="tonearm.tube")
on("rest_housing", "tonearm.rest_housing", PX, PY, 100.7, parent="tonearm.base")
on("arm_rest", "tonearm.arm_rest.rest", 378.41, 145.8, 110.5, rot=-10.0, parent="tonearm.rest_housing")
on("arm_clamp", "tonearm.arm_clamp.strap", 375.5, 141.0, 122.9, rot=-10.0, parent="tonearm.arm_rest.rest")
on("lifter_bar", "tonearm.arm_lifter.bar", PX, PY, 106.9, parent="tonearm.base")
on("lifter_lever", "tonearm.lifter_lever.lever", 396.4, 120.9, 100.7, parent="tonearm.base")

# ---- tonearm as the studio reads it --------------------------------------------------------------------------------------
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="M3", **k)
path = [[round(a + float(PX), 1), round(b + float(PY), 1)] for a, b, _ in TUBE]
PS = math.hypot(float(PX) - float(CX), float(PY) - float(CY))
EFF = PS + 15
q0 = (END[0] - float(PX), END[1] - float(PY))
bb = q0[0] * HS[0] + q0[1] * HS[1]
ss = -bb + math.sqrt(bb * bb - (q0[0] ** 2 + q0[1] ** 2 - EFF**2))
ST = (END[0] + ss * HS[0], END[1] + ss * HS[1])  # where the needle of a shell stands at the published overhang
LINE = math.degrees(math.atan2(ST[0] - float(PX), ST[1] - float(PY)))
HA = math.degrees(math.atan2(HS[0], HS[1]))
G(
    "tonearm.arm",
    "Tone arm (S-shaped, static balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.scale_plate",
        "tonearm.base",
        "tonearm.turret",
        "tonearm.bracket",
        "tonearm.gimbal",
        "tonearm.body",
        "tonearm.tube",
        "tonearm.rear_shaft",
    ],
    dia=115.0,
    h=55.0,
    tonearm=dict(
        kind="S-shaped, gimbal bearing, static balance, for a detachable headshell (not supplied)",
        pivot=dict(x=378.41, y=95.81),
        effective_length_mm=round(EFF, 1),
        overhang_mm=15,
        offset_angle_deg=round(LINE - HA, 1),
        pivot_to_spindle_mm=dict(measured=round(PS, 2), published_derived=None),
        rest_stylus=dict(x=round(ST[0], 1), y=round(ST[1], 1)),
        pivot_to_stylus_line_deg=round(LINE, 2),
        headshell_axis_deg=round(HA, 2),
        arm_axis_h_mm=35.2,
        top_h_mm=55.0,
        tube_dia_mm=9.5,
        tube_path_rest_xy=dict(points=[[378.4, 95.8]] + path),
        rear_stub=dict(dir_xy=[0.0809, -0.9967], length_mm=67.7, dia_mm=13.95),
        counterweight=dict(
            centre_behind_pivot_mm=48.8,
            dia_mm=31.0,
            length_mm=25.7,
            end_cap=dict(dish_dia=29.0, hole_dia=15.1),
            pressure_ring=dict(dia_mm=30.5, len_mm=8.2, scale="0 to 3.5 g"),
        ),
        gimbal_yoke=dict(
            len_mm=41.6, w_mm=11.7, bottom_h_mm=13.0, yaw_deg=round(YAW, 1), top_h_mm=54.5, centre_offset_xy=[-13.5, -6.3]
        ),
        turret=dict(dia_mm=35.7, h_mm=22.1),
        base_well=dict(dia_mm=115.0, depth_mm=0, rings_dia_mm=[115.0, 88.2, 79.3, 35.7, 30.0]),
        height_ring=dict(dia_mm=88.16, h_mm=11.5),
        headshell=dict(
            root_xy=[371.05, 266.5], plate_len_mm=0, supplied=False, nut_dia_mm=13.0, nut_len_mm=13.5, color="#19191a"
        ),
        arm_rest=dict(x=378.4, y=145.8, h_mm=48.0),
        arm_lift=dict(x=354.6, y=119.8, dia_mm=3.0, h_mm=26.2),
    ),
)
wx, wy = arm(-48.8)
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    (t8(round(wx, 1)), t8(round(wy, 1))),
    ["tonearm.counterweight", "tonearm.weight_band"],
    dia=31.0,
    h=50.7,
    part_of="tonearm.arm",
)
wx, wy = arm(-31.4)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    (t8(round(wx, 1)), t8(round(wy, 1))),
    ["tonearm.pressure_ring"],
    dia=30.5,
    h=50.5,
    part_of="tonearm.arm",
)
wx, wy = END[0] + 6.7 * HS[0], END[1] + 6.7 * HS[1]
G(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    (t8(round(wx, 1)), t8(round(wy, 1))),
    ["tonearm.locking_nut.nut"],
    dia=14.0,
    h=42.2,
    part_of="tonearm.arm",
)
G(
    "tonearm.height_ring",
    "Ribbed ring under the arm base",
    "arm_height_ring",
    (PX, PY),
    ["tonearm.height_ring.ring"],
    dia=88.16,
    h=11.5,
)
G(
    "tonearm.anti_skating",
    "ANTI-SKATING dial",
    "tonearm_dial",
    (t8(418.40), t8(101.96)),
    ["tonearm.anti_skating.dial", "tonearm.anti_skating.housing"],
    dia=19.0,
    h=26.3,
    base_z=21.1,
    legend="ANTI-SKATING, 0 to 7",
)
G(
    "tonearm.lifter_lever",
    "Lifter lever",
    "cue_lever",
    (t8(396.4), t8(120.9)),
    ["tonearm.lifter_lever.lever"],
    tip=dict(x=399.5, y=138.5),
    w=6.0,
    d=22.0,
    h=41.3,
)
G(
    "tonearm.arm_lifter",
    "Arm lifter",
    "arm_lift",
    (t8(354.6), t8(119.8)),
    ["tonearm.arm_lifter.bar"],
    dia=3.0,
    h=26.2,
    curve_r_mm=37.7,
)
G(
    "tonearm.arm_rest",
    "Arm rest",
    "arm_rest",
    (t8(378.4), t8(145.8)),
    ["tonearm.arm_rest.rest", "tonearm.rest_housing"],
    dia=9.0,
    h=48.0,
)
G(
    "tonearm.arm_clamper",
    "Arm clamp",
    "arm_clamp",
    (t8(375.5), t8(141.0)),
    ["tonearm.arm_clamp.strap"],
    w=17.0,
    d=2.0,
    h=44.1,
    part_of="tonearm.arm_rest",
)

# ---- printing ------------------------------------------------------------------------------------------------------------
GREY = "#a9a9a9"


def say(t, x0, y0, x1, y1, src="M3", **k):
    P.print(
        "printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(k.pop("size", y1 - y0), 2), color=k.pop("color", GREY), **k
    )


def line(pts, w, src="M3", **k):
    P.print(
        "printed_line" if len(pts) == 2 else "printed_path",
        [
            min(a for a, _ in pts) - w / 2,
            min(b for _, b in pts) - w / 2,
            max(a for a, _ in pts) + w / 2,
            max(b for _, b in pts) + w / 2,
        ],
        src,
        points=[list(q) for q in pts],
        line_mm=w,
        color=k.pop("color", GREY),
        **k,
    )


for yy, dia in ((293.53, 1.165), (297.0, 2.04), (300.46, 1.165), (303.93, 2.04)):
    P.print(
        "printed_dots",
        [round(43.52 - dia / 2, 2), round(yy - dia / 2, 2), round(43.52 + dia / 2, 2), round(yy + dia / 2, 2)],
        "M3",
        points=[[43.52, yy]],
        dot_mm=dia,
        color=GREY,
    )
for t, yy in (("78", 293.53), ("33", 300.46), ("45", 303.93)):
    say(t, 46.9, yy - 0.92, 49.55, yy + 0.92)
say("78", 79.8, 327.3, 83.2, 329.45)
line([(68.65, 329.9), (68.65, 328.15), (78.5, 328.15)], 0.3)
line([(84.5, 328.15), (94.35, 328.15), (94.35, 329.9)], 0.3)
P.brand([294.4, 330.35, 327.0, 334.95], "M3", "maker logo")
say("RP-5000 MK4", 328.8, 330.45, 363.2, 334.85, note="model name")
line([(294.4, 335.95), (363.2, 335.95)], 0.25)
say("PROFESSIONAL HIGH-TORQUE TURNTABLE SYSTEM", 294.4, 337.05, 363.2, 339.35)
line([(380.17, 282.3), (380.17, 248.0), (396.1, 248.0)], 0.38, note="line from RESET to the zero light")
line([(402.45, 197.7), (402.45, 298.3)], 0.3, note="scale line")
for k in range(9):
    yy = 198.0 + 12.5 * k
    if k != 4:
        line([(398.9, yy), (402.45, yy)], 0.55)
    if k < 8:
        line([(400.3, yy + 6.25), (402.45, yy + 6.25)], 0.25)
    if k != 4:
        say(str(abs(8 - 2 * k)), 396.35, round(yy - 0.95, 2), 397.9, round(yy + 0.95, 2))
line([(394.3, 198.0), (395.7, 198.0)], 0.25, note="minus")
line([(394.2, 298.0), (395.8, 298.0)], 0.25, note="plus")
line([(395.0, 297.2), (395.0, 298.8)], 0.25, note="plus")
say("RESET", 375.2, 304.25, 385.2, 306.45)
say("PITCH RANGE", 405.0, 327.9, 423.0, 329.95)
P.print(
    "printed_path",
    [404.93, 342.74, 407.57, 343.68],
    "M3",
    points=[[405.4, 343.21], [407.1, 343.21]],
    line_mm=0.94,
    color=GREY,
    note="flashing lamp sign",
)
say("50%", 408.5, 342.1, 414.8, 344.2)
say("REVERSE", 381.2, 335.05, 393.4, 337.0, level=2.0)
P.print("printed_dots", [405.73, 335.53, 406.67, 336.47], "M3", points=[[406.2, 336.0]], dot_mm=0.94, level=2.0, color=GREY)
say("16%", 408.5, 334.95, 414.8, 337.05, level=2.0)
say("33", 62.4, 334.85, 65.7, 337.15, level=2.0, color="#1a1a1a")
say("45", 86.2, 334.85, 89.5, 337.15, level=2.0, color="#1a1a1a")
say("START/STOP", 23.75, 323.35, 43.1, 325.75, level=3.0, color="#1a1a1a")
turned_text = lambda t, r, a0, a1, h, lv, c, src, **k: P.print(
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
PW = (26.4, 280.5)
turned_text("OFF", 8.6, -31, -3, 2.3, 21.0, PW, "M3")
turned_text("ON", 8.6, 123, 146, 2.3, 21.0, PW, "M3")
turned_text("POWER", 10.9, 263, 211, 2.0, 21.0, PW, "M3", reads="from outside")
AR = [
    [round(26.4 + 10.0 * math.sin(math.radians(a)), 2), round(280.5 - 10.0 * math.cos(math.radians(a)), 2)]
    for a in range(12, 110, 6)
]
P.print(
    "printed_path",
    [28.4, 270.4, 36.5, 283.8],
    "M3",
    points=AR,
    line_mm=0.22,
    level=21.0,
    color=GREY,
    note="arc with an arrow head at each end, from OFF to ON, a short cross mark at 62 degrees",
)
P.print(
    "printed_icon",
    [27.8, 270.2, 30.0, 271.4],
    "M3",
    icon="arrow head",
    outline=[[27.8, 270.65], [29.9, 270.35], [29.8, 271.1]],
    level=21.0,
    color=GREY,
)
P.print(
    "printed_icon",
    [35.6, 282.6, 36.9, 284.6],
    "M3",
    icon="arrow head",
    outline=[[35.7, 284.4], [35.95, 282.6], [36.9, 282.7]],
    level=21.0,
    color=GREY,
)
P.print(
    "printed_arc",
    [41.1, 38.1, 316.9, 313.9],
    "M3",
    centre=[179.0, 176.0],
    r_outer=137.9,
    arcs=[dict(a0=0, a1=360, w0=2.2, w1=2.2)],
    level=15.0,
    color="#9b9b9b",
    note="ring on the slip mat",
)
P.brand([199.9, 169.1, 306.9, 182.9], "M3", "maker logo on the slip mat", level=15.0)
rad = lambda r, a, c: [round(c[0] + r * math.sin(math.radians(a)), 2), round(c[1] - r * math.cos(math.radians(a)), 2)]
AK = (418.40, 101.96)
turned_text("ANTI-SKATING", 6.0, -62, 62, 1.7, 26.3, AK, "M3")
P.print("printed_dots", [410.8, 101.55, 411.62, 102.37], "M3", points=[[411.21, 101.96]], dot_mm=0.82, level=26.3, color=GREY)
for k in range(4, 29):
    a = 270 - 6.43 * k
    b, e = rad(6.3 if k % 4 == 0 else 7.1, a, AK), rad(8.3, a, AK)
    P.print(
        "printed_line",
        [min(b[0], e[0]), min(b[1], e[1]), max(b[0], e[0]) + 0.1, max(b[1], e[1]) + 0.1],
        "M3",
        points=[b, e],
        line_mm=0.2,
        level=26.3,
        color=GREY,
    )  # no marks between 0 and 1
for k in range(8):
    turned_text(
        str(k), 5.4, round(270 - 25.7 * k + 6, 1), round(270 - 25.7 * k - 6, 1), 1.55, 26.3, AK, "M3", reads="upright at 270"
    )  # each figure stands upright when it is turned to the pointer on the left


# rear: x as on the top, heights above the desk; the panel lies 52.5 behind the rear edge
def back(t, x0, z0, x1, z1, **k):
    say(t, x0, z0, x1, z1, "M3R", face="rear", **k)


DEEP = dict(level=-52.5)
for x0, x1, t, tx in (
    (236.8, 277.0, "PHONO OUT", (247.3, 267.2)),
    (216.9, 235.0, "GND", (222.7, 229.5)),
    (137.0, 177.0, "AC IN~100-240V", (143.7, 170.4)),
):
    P.print(
        "printed_box", [x0, 26.05, x1, 30.7], "M3R", face="rear", color="#b0b0b0", note="grey bar, its text is left dark", **DEEP
    )
    back(t, tx[0], 27.1, tx[1], 29.65, color="#2a2a2b", **DEEP)
back("R", 267.2, 32.3, 268.9, 34.5, **DEEP)
back("L", 245.3, 32.3, 246.7, 34.5, **DEEP)
line([(236.0, 26.0), (236.0, 62.4)], 0.35, "M3R", face="rear", **DEEP)
P.print(
    "printed_frame",
    [185.1, 50.8, 218.2, 62.4],
    "M3R",
    face="rear",
    line_mm=0.25,
    corner_r=0.8,
    title="Japanese Distributor:",
    color=GREY,
    **DEEP,
)
P.print(
    "printed_frame",
    [185.1, 37.7, 218.2, 49.3],
    "M3R",
    face="rear",
    line_mm=0.25,
    corner_r=0.8,
    title="UK Distributor:",
    color=GREY,
    **DEEP,
)
line([(185.1, 58.8), (218.2, 58.8)], 0.2, "M3R", face="rear", **DEEP)
line([(185.1, 45.6), (218.2, 45.6)], 0.2, "M3R", face="rear", **DEEP)
back("Japanese Distributor:", 192.6, 59.6, 217.7, 61.5, **DEEP)
back("12-inch Turntable", 201.9, 56.2, 217.6, 57.8, **DEEP)
back("Voltage: AC100-240 V, 50/60 Hz", 188.2, 53.9, 217.6, 55.5, **DEEP)
back("Ginza Jujiya Co., Ltd.", 199.3, 51.5, 217.6, 53.1, **DEEP)
back("UK Distributor:", 200.2, 46.4, 217.7, 48.3, **DEEP)
back("Henley Designs Ltd.", 199.6, 43.1, 217.6, 44.7, **DEEP)
back("Unit B, Park 34, Collet", 197.6, 40.8, 217.6, 42.4, **DEEP)
back("OX11 7WB, Didcot, Oxfordshire, UK", 185.8, 38.4, 217.6, 40.0, **DEEP)
P.print("printed_icon", [303.7, 29.6, 312.5, 38.6], "M3R", face="rear", icon="crossed-out waste bin", color=GREY, **DEEP)
P.print("printed_box", [304.2, 26.1, 311.8, 27.9], "M3R", face="rear", color=GREY, note="bar under the bin", **DEEP)
for a, b, t in (
    (212.6, 218.2, "UKCA sign"),
    (203.6, 209.0, "EAC sign"),
    (193.2, 200.9, "CE sign"),
    (185.1, 190.5, "PSE sign in a circle"),
):
    P.print("printed_icon", [a, 71.7, b, 77.3], "M3R", face="rear", icon=t, color=GREY)
P.brand([421.2, 76.7, 442.9, 79.7], "M3R", "maker logo", face="rear")
for w, x0, z0, z1 in (
    ("RP-5000 MK4", 421.2, 72.4, 75.3),
    ("PROFESSIONAL HIGH-TORQUE", 417.2, 69.4, 71.0),
    ("TURNTABLE SYSTEM", 425.1, 67.1, 68.6),
    ("WWW.RELOOP.COM", 422.8, 62.8, 64.7),
    ("DESIGNED BY", 432.0, 59.9, 61.4),
    ("RELOOP GERMANY", 423.0, 57.5, 59.4),
    ("ASSEMBLED IN PRC", 426.8, 55.4, 56.9),
):
    back(w, x0, z0, 442.9, z1)
for a, b in ((421.2, 76.0), (421.2, 71.7), (422.9, 62.1)):
    line([(a, b), (442.9, b)], 0.15, "M3R", face="rear")
P.print(
    "printed_frame",
    [5.6, 59.1, 46.9, 79.7],
    "M3R",
    face="rear",
    line_mm=0.2,
    corner_r=0.9,
    color=GREY,
    note="box with the FCC text",
)
P.print("printed_icon", [36.6, 72.3, 45.0, 78.3], "M3R", face="rear", icon="FCC sign", color=GREY)
for t, x0, x1, zz in (
    ("This device complies with part", 7.5, 35.8, 76.7),
    ("15 of the FCC Rules.", 18.2, 35.8, 74.6),
    ("Operation is subject to the", 7.5, 35.8, 72.6),
    ("following two conditions:", 13.2, 35.8, 70.5),
    ("(1) this device may not cause harmful", 7.5, 45.0, 68.5),
    ("interference, and (2) this device must", 7.5, 45.0, 66.4),
    ("accept any interference received,", 7.5, 45.0, 64.3),
    ("including interference that may cause", 7.5, 45.0, 62.3),
    ("undesired operation.", 27.4, 45.0, 60.2),
):
    back(t, x0, zz, x1, round(zz + 1.5, 2))
for f in ("left", "right"):
    P.brand(
        [72.9, 47.7, 100.2, 81.0],
        "R_LEFT" if f == "left" else "R_RIGHT",
        "maker sign cut into the end wall as a fine groove; x is the distance from the rear edge",
        face=f,
    )

# ---- pictures and cameras ------------------------------------------------------------------------------------------------
for k, f in (("PP", "cam-pp.json"), ("FR", "cam-fr.json"), ("TP", "cam-tp.json"), ("R_18", "cam-18.json")):
    if os.path.exists(f"{P.raw}/work/{f}"):
        P.camera_file(
            k,
            "work/" + f,
            k,
            {
                "R_18": "a phone photo with lens distortion: printed marks far from the platter are 0.6 mm off (rms); a red cartridge is fitted",
                "TP": "printed marks at the slider are about 1 mm off",
                "PP": "printed marks away from the platter: 0.6 mm rms",
                "FR": "printed marks away from the platter: 0.3 mm rms",
            }[k],
        )
P.gaps = [
    "Printing with level -52.5 on the rear belongs on the socket panel, 52.5 mm inside the rear edge; assemble.py of this kit draws every rear print on the outer wall plane instead (seen straight from behind it looks right).",
    "Depths that no picture shows: front floor of the storage well, headshell stand, dish of the arm bearing seat, how far the frames of the keys go below the top plate.",
    "The outline of the arm clamp and the thickness of the arm lifter are taken from the PLX-500, a unit with the same kind of arm; plan, position and the height of the lifter are measured on this unit.",
    'Two faces of print exist: the manual of 2026 and the maker pictures of today show "RP-5000 MK4 / PROFESSIONAL HIGH-TORQUE TURNTABLE SYSTEM" in capitals; the unit in the bonedo test and the early mood photos carry an older logo with "RP5000MK4 / Professional High Torque Turntable System". The packet follows the maker pictures.',
    "The third strobe row has 180 dots in the drawing and about 216 in the photos; the photos are followed.",
    "Inside, ribs and wall thickness of the case are unknown; no service manual, exploded view or spare part was found (fetch.py spares, search, used).",
    "Loose parts in the box (power cable, RCA cable) are named only; headshell, cartridge, 45 rpm adapter and dust cover are not supplied (the cover is an option).",
    "Thomann, B&H, Galaxus, Scan, Guitar Center and Reverb pages refuse our tool: their links are kept.",
]
P.brief = dict(
    summary="Direct drive turntable in satin black with an all-black S-shaped tonearm, a silver power knob with a red strobe lamp, a square silver start button, silver speed keys and a bright pop-up stylus light. No headshell and no cover in the box.",
    start_from="The PLX-500 packet: tonearm base, arm and weight belong to the same family (pivot, bracket and gimbal agree within 0.5 mm), and the platter has the same four rows of dots. Every size here is this unit's own.",
    new_shapes=[
        "Case with a big round lower edge on all four sides, a sunk tray below and a deep recess with the sockets.",
        "Dust cover mounts as flat raised frames with four holes.",
        "Square START/STOP button and two double keys in raised gloss black frames.",
        "Dished RESET ring, tempo slider in a sunk field.",
        "Thick black weight shaft, open at the rear, black weight with a toothed band.",
        "Open arm end with a bright ring and four gilt pins (no headshell supplied).",
    ],
)
P.play = [
    "The platter turns clockwise seen from above; REVERSE turns it the other way.",
    "Press 33 and 45 together for 78.",
    "RESET sets the speed back to zero pitch; the green lamp beside 0 lights then.",
    "PITCH RANGE steps through 8, 16 and 50 %.",
    "The stylus light pops up; the button beside it turns it on.",
    "Without use the unit goes to standby after 20 minutes.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
