"""PLX-500 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet(
    "pioneer-dj-plx-500",
    raw=os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), "pioneer-dj-plx-500"),
    kit=KIT,
)
M = "manual/PLX-500_DRH1378E_manual.pdf"
P.source(
    "M7", M, page=7, title="Operating instructions p.7: accessories, cartridge, weight and hinge drawings", tag="drw", tol=0.4
)
P.source("M8", M, page=8, title="Operating instructions p.8: true-to-scale top view", tag="drw", tol=0.2)
P.source("M9", M, page=9, title="Operating instructions p.9: true-to-scale rear view", tag="drw", tol=0.2)
P.source("M10", M, page=10, title="Operating instructions p.10: arm height, anti-skating and stylus pressure")
P.source("M11", M, page=11, title="Operating instructions p.11: true-to-scale side view from the right", tag="drw", tol=0.2)
P.source("M16", M, page=16, title="Operating instructions p.16: specifications")
P.source("TOP", "pioneerdj_plx-500_1.png", title="Maker render, straight-on top view, black, 7.78 px per mm")
P.source("WTOP", "74EA5906-94F1-439D-A2D3-CB88E0955B35.png", title="Maker render, straight-on top view, white, 7.78 px per mm")
P.source("FRONT", "pioneerdj_plx-500_2.png", title="Maker render, high front view, black, 3500 px")
P.source("HERO", "pioneerdj_plx-500_3.png", title="Maker render, three-quarter view, black, 3500 px")
P.source("REAR", "pioneerdj_plx-500_4.png", title="Maker render, rear view, black, 3500 px")
P.source("WREAR", "B7B2730A-52EF-463C-BEB6-8B1E0DCC7948.png", title="Maker render, rear view, white, 3506 px")
P.source("WHERO", "E4F9B377-3513-433B-A2AD-985DFD560087.png", title="Maker render, three-quarter view, white, 3500 px")
P.source("OPEN", "pioneerdj_plx-500_8.png", title="Maker render, dust cover open, arm on a record, 3006 px")
P.source("OPENF", "pioneerdj_plx-500_5.png", title="Maker render, dust cover open, seen from the front with two speakers")
P.source("ARMCU", "411E07C2-8BE1-49FF-9903-9218BA79D71D.jpg", title="Maker close-up, tonearm and tempo slider, white")
P.source("SHELLCU", "5C8B9867-E783-4404-9615-65E900F394C2.jpg", title="Maker close-up, headshell and cartridge")
P.source("LIDCU", "6344269C-19A8-46A9-B6DC-21CA5F5C5115.jpg", title="Maker close-up, dust cover on its hinges")
P.source(
    "PAGE", url="https://www.pioneerdj.com/en/product/dj-players-turntables/plx-500/", title="Maker product page", kind="page"
)
T, R, S = P.drawing("work/top.json", "M8"), P.drawing("work/rear.json", "M9"), P.drawing("work/side.json", "M11")
t8, r9, s11 = (
    (lambda v, how=None, tol=0.2: drw(v, "M8", how, tol)),
    (lambda v, how=None, tol=0.2: drw(v, "M9", how, tol)),
    (lambda v, how=None, tol=0.2: drw(v, "M11", how, tol)),
)
two = lambda v, how="both angled pictures, cameras solved on the strobe dots", tol=0.3: photo(v, "FRONT+HERO", how, tol)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(450, "M16"), t8(352.0, "outline of the top view")
H = two(87.0, "printed top face above the desk: 44 printed letters found in both angled pictures give 87.01 +- 0.03", 0.05)
RIM = r9(87.5, "bevelled rim round the top plate; 87.47 in the side view")
CX, CY = t8(179.0, "platter circles"), t8(175.0, "platter circles")
PX, PY, AX = t8(378.0, "arm base circles"), t8(95.0, "arm base circles"), s11(123.73, "middle of the arm tube")
FEET = [(t8(38.58), t8(38.58)), (t8(411.42), t8(38.58)), (t8(38.58), t8(313.42)), (t8(411.42), t8(313.42))]
P.identity = dict(
    brand="Pioneer DJ",
    model="PLX-500",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2016, "PAGE", "launch news of 2016"),
    status="on sale",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["black PLX-500-K", "white PLX-500-W"],
)
P.body(
    W,
    D,
    H,
    r9(19.7, "under the round blocks that carry the feet"),
    corner_r=t8(6.0, "outer corners; 4.0 on the top face"),
    published=dict(
        width_mm=W,
        depth_mm=pub(368, "M16", "includes the hinge holders at the rear"),
        height_mm=pub(159, "M16", "with the closed dust cover"),
        weight_kg=pub(10.7, "M16"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=r9(39.5, "lower edge of the painted case; the black lower chassis goes on to 18.0"),
        overall_height_mm=s11(144.6, "pivot screw on top of the arm bracket"),
        rim_above_top_face_mm=0.5,
        edge_bevel_top_mm=r9(2.05),
        edge_bevel_bottom_mm=r9(3.2),
    ),
    feet=dict(
        count=4,
        dia_mm=68.0,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        diameter_mm=68.0,
        shape="turned metal ring on a metal neck with a rubber pad",
    ),
    engine=dict(
        body_color="#101011",
        face_color="#101011",
        top_color="#19191a",
        legend_color="#c4c4c4",
        legend_dim_color="#8e8e8e",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(part="case and top plate", material="ABS (est)", finish="fine satin paint", color="#19191a", src="HERO"),
    dict(part="lower chassis", material="moulded resin (est)", finish="grained, matt", color="#1c1c1d", src="FRONT"),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright turned edges, black strobe band with raised metal dots",
        color="#b9b9bb",
        src="HERO",
    ),
]
P.specs = dict(
    drive="direct drive",
    speeds="33 1/3, 45, 78 rpm",
    tempo_range_pct="+-8",
    starting_torque="1.6 kgf cm or more",
    platter_mm=332,
    tonearm="static balance, S-shaped",
    effective_length_mm=230.5,
    overhang_mm=16,
    arm_height_range_mm=6,
    cable="fixed audio cable with RCA plugs",
    usb="type B",
    weight_kg=10.7,
)
P.io = [
    dict(panel="rear", what="PHONO/LINE switch", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="AC inlet, 2 pins", count=1),
    dict(panel="below", what="fixed audio cable, 2 RCA plugs", count=1),
]
P.check("body depth of the side view", 352.0, 352.0, "M11", 0.1)
P.check("rim above the desk, side view against rear view", 87.47, 87.5, "M11", 0.2)
P.check(
    "printed letters, flat top picture against both angled pictures (44 letters, 0.06 mean gap): x of the O of TEMPO",
    417.65,
    417.70,
    "FRONT+HERO",
    0.1,
)
P.check("height of the ANTI-SKATING dial: 21 printed marks in both pictures against the rear view", 114.62, 114.8, "M9", 0.2)
P.check("platter diameter", 332.0, 332, "M16", 0.1)
P.check(
    "pivot to spindle: published effective length less overhang",
    math.hypot(float(PX) - float(CX), float(PY) - float(CY)),
    214.5,
    "M16",
    0.1,
)
P.check("height with the closed cover: cover from the picture on its four pads", 91.7 + 67.3, 159, "OPEN", 1)
P.check("strobe rows against 50 and 60 Hz: dots of row 1 for 33 1/3 rpm at 50 Hz", 180, 2 * 50 * 60 / 33.3333, "M8", 0.1)

# ---- case ----------------------------------------------------------------------------------------------------------------
z = lambda v: round(float(v), 3)
P.part(
    "case",
    "Case",
    "chassis",
    dict(w=W, d=D, h=r9(48.0, "from 39.5 to 87.5")),
    dims=dict(
        corner_r=t8(6.0),
        top_corner_r=t8(4.0),
        top_bevel_run=r9(2.05),
        top_bevel_rise=r9(2.0),
        bottom_bevel_run=r9(3.2),
        bottom_bevel_rise=r9(1.95),
        pocket_w=t8(443.48, "groove line 3.26 inside the edge"),
        pocket_d=t8(345.48, "groove line 3.26 inside the edge"),
        pocket_depth=est(2.5, "the plate is about 2.0 thick and lies 0.5 below the rim", 0.7),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[3.2, 0], [1.15, 1.95], [0, 2.1], [0, 46.0], [2.05, 48.0]], w=450, d=352, r=6),
            dict(box=[443.48, 345.48, 10], r=3.2, at=[0, 0, 45.5], cut=True),
            dict(box=[436.0, 338.0, 60], r=2, at=[0, 0, -5], cut=True),
            dict(box=[52.6, 6, 21.6], r=0.2, at=[77.5, -175.0, 13.2], cut=True),
        ],
        c="drw",
        src="M9",
        tol=0.2,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#101011",
    finish="fine satin paint; the bevel round the top is a little glossier",
    detail=[
        "A straight box with 6 mm corners and a 2 mm bevel round the top edge and a softer one below.",
        "The top plate is let in, a dark groove 0.74 mm wide runs round it.",
        "The rear wall has an opening for the socket panel and carries the two hinge holders.",
        "It is a frame: hollow inside, open at the top under the top plate and closed below by the lower chassis (walls of 7 mm are an estimate).",
    ],
    refs=[
        ("M8", "outline and groove"),
        ("M9", "rear view with bevels"),
        ("M11", "side view with bevels"),
        ("HERO", "front corner with the bright bevel"),
        ("WHERO", "the same in white"),
    ],
    build=[
        "Rounded box with the bevels of the profile.",
        "Cut the pocket for the top plate and the opening for the socket panel.",
    ],
    unknown=["wall thickness and ribs inside"],
)
P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(
        w=t8(442.0, "inner groove line 4.0 inside the edge"),
        d=t8(344.0, "inner groove line 4.0 inside the edge"),
        h=est(2.0, "usual wall of a moulded plate", 0.7),
    ),
    dims=dict(
        corner_r=t8(3.0, tol=0.5),
        gap_w=t8(0.74, "groove lines 3.26 and 4.0 inside the edge"),
        top_below_rim=two(0.5, "printed letters at 87.0, rim at 87.5", 0.1),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#19191a",
    finish="fine satin paint, printing light grey",
    refs=[
        ("M8", "outline and every opening"),
        ("TOP", "printing and colours"),
        ("WTOP", "the groove round it on the white unit"),
    ],
    build=["Flat plate.", "Cut one opening for every control from assembly.json."],
    unknown=["true thickness"],
)
SL = [[13.3, 0], [10.4, 0.55], [8.2, 1.9], [6.5, 4.0], [5.5, 6.6], [5.4, 7.44], [5.4, 9.0]]
P.part(
    "lower_chassis",
    "Lower chassis",
    "chassis",
    dict(w=t8(439.2), d=t8(341.2), h=r9(27.5, "from 12.0 under the power inlet to 39.5")),
    dims=dict(
        boss_dia_bottom=r9(65.5),
        boss_dia_low=r9(67.78),
        boss_dia_top=r9(70.26),
        boss_bottom_z=r9(19.7),
        belly_z=r9(30.5),
        tray_z=r9(19.0),
        tray_x0=r9(121.5),
        tray_x1=r9(360.5),
        tray_y0=s11(84.0, tol=1),
        tray_y1=s11(269.0, tol=1),
        cable_plate_z=r9(18.0),
        inlet_box_x0=r9(77.0),
        inlet_box_x1=r9(126.6),
        inlet_box_z=r9(12.0),
        inlet_box_y1=s11(97.6),
        inlet_box_y0=est(38.0, "its front lies behind the feet in the side view", 12),
    ),
    profile=dict(
        kind="solids",
        base="12.0 above the desk",
        solids=[dict(inset=[[i, h] for i, h in SL], w=450, d=352, r=30, at=[0, 0, 18.5])]
        + [
            dict(rz=[[0, 7.7], [32.75, 7.7], [33.89, 9.67], [35.13, 27.5], [0, 27.5]], at=[a, b, 0])
            for a in (-186.42, 186.42)
            for b in (-137.42, 137.42)
        ]
        + [
            dict(inset=[[7.6, 0], [6.4, 0.4], [5.6, 1.4], [0, 11.5]], w=251.8, d=197.8, r=10, at=[20.5, 0.5, 7.0]),
            dict(box=[62, 153, 1.2], r=1.5, at=[70.0, -1.5, 6.0]),
            dict(inset=[[2.2, 0], [0.9, 0.9], [0, 18.5]], w=51.8, d=61.4, r=4, at=[-123.2, -108.2, 0]),
        ],
        c="drw",
        src="M9+M11",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#1c1c1d",
    finish="fine grain, matt",
    detail=[
        "Four round blocks over the feet run into a flat belly with rounded lower edges.",
        "Under the belly a shallow tray covers motor and electronics; the fixed audio cable leaves it at x 268.",
        "The power inlet sits in a box of its own that hangs lowest of all.",
    ],
    refs=[
        ("M9", "rear view: blocks, belly, tray, inlet box"),
        ("M11", "side view: the same along the depth"),
        ("WREAR", "every step shaded"),
        ("FRONT", "grain and round block over the foot"),
    ],
    build=["Belly slab with a rounded lower edge.", "Four round blocks.", "Tray, cable plate and inlet box below."],
    unknown=["plan of the underside: no picture from below was found", "screws, vents and rating label"],
)
P.part(
    "foot_neck",
    "Foot, neck",
    "foot",
    dict(dia=r9(49.6), h=r9(6.0, "from 13.7 to 19.7")),
    dims=dict(top_dia=r9(48.7)),
    profile=dict(kind="revolve", rz=[[0, 0], [24.8, 0], [24.35, 6.0], [0, 6.0]], c="drw", src="M9", tol=0.2),
    look=dict(type="foot"),
    material="metal",
    colour="#8a8a8c",
    finish="turned metal",
    refs=[("M9", "neck"), ("WREAR", "neck between ring and block")],
    build=["Revolve the profile."],
)
P.part(
    "foot",
    "Foot ring",
    "foot",
    dict(dia=r9(68.0), h=r9(12.2, "from 1.5 to 13.7")),
    dims=dict(groove_z=photo(11.9, "FRONT", "fine dark line under the upper bevel", 0.3), edge_dia=r9(65.3)),
    profile=dict(
        kind="revolve",
        rz=[
            [0, 0],
            [32.65, 0],
            [33.5, 1.5],
            [34.0, 2.1],
            [34.0, 9.8],
            [33.75, 9.95],
            [33.75, 10.2],
            [34.0, 10.35],
            [33.5, 10.7],
            [32.65, 12.2],
            [0, 12.2],
        ],
        c="drw",
        src="M9",
        tol=0.2,
    ),
    look=dict(type="foot"),
    material="aluminium",
    colour="#c9c9cb",
    finish="bright turned metal",
    detail=[
        "Bevelled at the top and bottom; one fine dark groove just under the upper bevel.",
        "The feet turn to level the unit.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("M9", "outline"),
        ("M11", "outline from the side"),
        ("FRONT", "bright ring with its groove"),
        ("WREAR", "reflections"),
    ],
    build=["Revolve the profile."],
    unknown=["thread and travel"],
)
P.part(
    "foot_pad",
    "Foot pad",
    "foot",
    dict(dia=r9(39.5), h=r9(1.5)),
    look=dict(type="foot"),
    material="rubber",
    colour="#4a4a4b",
    finish="matt",
    refs=[("M9", "pad under the ring"), ("WREAR", "grey edge under the ring")],
    build=["Flat disc."],
)

# ---- rear wall -----------------------------------------------------------------------------------------------------------
P.part(
    "hinge_holder",
    "Hinge holder",
    "hinge",
    dict(w=r9(53.6), hgt=r9(41.5, "from 44.0 to 85.5"), protrude=t8(15.2, "the socket stands out furthest")),
    dims=dict(
        pad_thick=t8(1.6),
        pad_w_bottom=r9(49.4),
        holder_w=r9(47.6),
        holder_z0=r9(46.5),
        holder_z1=r9(74.5),
        holder_protrude=t8(8.6),
        socket_w=r9(19.5),
        socket_open_w=r9(15.5),
        socket_floor_z=r9(51.4),
        seat_dia=r9(6.0),
    ),
    profile=dict(
        kind="solids",
        base="rear wall; the point is x and z 65.0",
        solids=[
            dict(xy=[[-26.8, -20.5], [26.8, -20.5], [24.7, 21.0], [-24.7, 21.0]], h=1.6),
            dict(xy=[[-23.8, -9.5], [23.8, -9.5], [23.8, 18.5], [-23.8, 18.5]], h=5.5, at=[0, 0, 1.6]),
            dict(xy=[[-19.4, -9.5], [19.4, -9.5], [19.4, 18.5], [-19.4, 18.5]], h=1.5, at=[0, 0, 7.1]),
            dict(xy=[[-9.75, -9.5], [9.75, -9.5], [9.75, 18.5], [-9.75, 18.5]], h=6.6, at=[0, 0, 8.6]),
            dict(box=[15.5, 30, 5.5], at=[0, -1.4, 8.5], cut=True),
        ]
        + [dict(cyl=[6.0, 3], at=[a, b, 5.6], cut=True) for a in (-16.5, 16.5) for b in (-3.4, 9.0)],
        c="drw",
        src="M9+M8",
        tol=0.3,
    ),
    look=dict(type="hinge"),
    material="plastic",
    colour="#0f0f10",
    finish="satin black",
    detail=[
        "A flat pad on the wall, a holder with four screws, and in the middle a deep socket open at the top; the hinge arm of the dust cover drops into it."
    ],
    refs=[
        ("M9", "front of it with four screws"),
        ("M8", "how far it stands out"),
        ("WREAR", "black holder on the white unit"),
        ("M7", "the hinge is pushed in from above"),
    ],
    build=["Pad, holder and socket from the solids of the profile.", "Cut the socket from above and the four screw seats."],
    unknown=["depth of the socket below the visible floor"],
)
P.part(
    "hinge_screw",
    "Screw of the hinge holder",
    "screw",
    dict(dia=r9(5.0), h=est(1.8, "usual pan head", 0.5)),
    dims=dict(cross_w=photo(2.9, "WREAR", "cross recess", 0.3)),
    look=dict(type="screw"),
    material="steel",
    colour="#1a1a1b",
    finish="black",
    refs=[("M9", "eight heads"), ("WREAR", "cross recess")],
    build=["Pan head with a cross recess in its 6.0 mm seat."],
    unknown=["thread length"],
)
P.part(
    "rear_panel",
    "Socket panel",
    "plate",
    dict(w=r9(52.0), d=r9(21.0), h=est(1.6, "usual sheet", 0.6)),
    dims=dict(corner_r=r9(1.0), sunk=photo(0.4, "REAR", "thin bright edge round it", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-26, -9.5], [-25, -10.5], [25, -10.5], [26, -9.5], [26, 9.5], [25, 10.5], [-25, 10.5], [-26, 9.5]],
                holes=[
                    [[-15.0, -1.5], [-9.0, -1.5], [-9.0, 3.0], [-15.0, 3.0]],
                    [[5.5, -4.3], [7.0, -4.3], [17.0, -4.3], [18.5, -2.5], [18.5, 7.69], [5.5, 7.69]],
                ],
                h=1.6,
            )
        ],
        c="drw",
        src="M9",
        tol=0.2,
    ),
    look=dict(type="plate"),
    material="steel sheet (est)",
    colour="#1d1d1e",
    finish="black, fine grain, printing light grey",
    refs=[("M9", "outline and openings"), ("REAR", "black version"), ("WREAR", "on the white unit")],
    build=["Sheet with two openings, let into the rear wall."],
)
P.part(
    "phono_switch",
    "PHONO/LINE switch",
    "switch",
    dict(w=r9(6.0), hgt=r9(4.5), protrude=est(0.9, "knob stays inside or just outside the sheet", 0.6)),
    dims=dict(knob_w=r9(2.0), knob_h=r9(3.5), travel=est(2.0, "usual slide switch", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[6.0, 4.5, 0.5], colour="#060606"),
            dict(box=[2.0, 3.5, 1.4], at=[-1.0, 0, 0.4], colour="#2c2c2d"),
            dict(box=[0.25, 3.3, 0.1], at=[-1.55, 0, 1.75], colour="#8f8f90"),
            dict(box=[0.25, 3.3, 0.1], at=[-1.0, 0, 1.75], colour="#8f8f90"),
            dict(box=[0.25, 3.3, 0.1], at=[-0.45, 0, 1.75], colour="#8f8f90"),
        ],
        c="drw",
        src="M9",
        tol=0.2,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#2c2c2d",
    finish="black, ribbed knob",
    motion=dict(kind="slide", axis="x", travel_mm=est(2.0, "usual slide switch", 0.5), positions=["PHONO", "LINE"]),
    refs=[("M9", "opening and knob"), ("REAR", "ribbed knob")],
    build=["Dark opening, small ribbed knob."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=r9(8.9), hgt=r9(8.2), recess=est(0.4, "shell ends just inside the sheet", 0.4)),
    dims=dict(plate_w=r9(13.0), plate_h=r9(12.0), tongue_w=r9(5.6), tongue_h=r9(3.1)),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, light tongue",
    colour="#b4b4b6",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("M9", "plate, shell and tongue"), ("REAR", "gold contacts and light tongue")],
    build=["Use the shared USB-B socket."],
)
P.part(
    "panel_screw",
    "Screw of the socket panel",
    "screw",
    dict(dia=r9(4.5), h=est(1.6, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(2.4, "WREAR", "cross recess", 0.3)),
    material="steel",
    colour="#1a1a1b",
    finish="black",
    refs=[("M9", "head"), ("WREAR", "cross recess")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
P.part(
    "ac_inlet",
    "Power inlet, 2 pins",
    "socket",
    dict(w=r9(17.0), hgt=r9(8.5), recess=est(9.0, "standard inlet", 2)),
    dims=dict(opening_w=r9(20.8), opening_h=r9(13.1), pin_dia=r9(2.4), pin_pitch=r9(8.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[20.4, 12.8, 1.2], r=1.8, colour="#1b1b1c"),
            dict(cyl=[7.6, 3], at=[-3.9, 0, 0.2], cut=True),
            dict(cyl=[7.6, 3], at=[3.9, 0, 0.2], cut=True),
            dict(cyl=[2.4, 0.9], at=[-4.3, 0, 0.2], colour="#d9d9da", metal=True),
            dict(cyl=[2.4, 0.9], at=[4.3, 0, 0.2], colour="#d9d9da", metal=True),
        ],
        c="drw",
        src="M9",
        tol=0.2,
    ),
    look=dict(type="socket", style="iec_c8"),
    material="black plastic, metal pins",
    colour="#1b1b1c",
    finish="satin",
    standard="iec-c8-inlet",
    refs=[("M9", "opening, body and two pins"), ("WREAR", "figure-8 recess")],
    build=["Use the shared IEC C8 inlet (figure 8 with two pins)."],
)
P.part(
    "audio_cable",
    "Fixed audio cable with two RCA plugs",
    "cable",
    dict(
        dia=photo(4.4, "WREAR", "one of the two cores, laid beside the feet", 0.5),
        length=est(1000, "usual length; the manual does not give it", 300),
    ),
    dims=dict(
        plug_len=photo(33.0, "WREAR", "grip and barrel", 2),
        plug_dia=photo(9.3, "WREAR", "widest part of the grip", 0.6),
        pin_len=photo(8.6, "WREAR", "gold pin", 0.8),
        pin_dia=photo(3.2, "WREAR", "gold pin", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="desk; the point is where the cable leaves the tray",
        solids=[
            dict(path=[[0, 0, 18], [0, -3, 12], [-3, -14, 6], [-12, -34, 2.6], [-40, -60, 2.4], [-150, -62, 2.4]], dia=4.4),
            dict(path=[[0, 0, 18], [0, 3, 12], [-1, -10, 6], [-8, -30, 2.6], [-38, -55, 2.4], [-150, -57.4, 2.4]], dia=4.4),
        ]
        + [
            dict(
                rz=[[0, 0], [2.6, 0], [3.9, 3], [3.9, 14], [4.65, 18], [4.65, 26], [4.2, 27], [0, 27]],
                at=[-150, y, 4.7],
                axis=[-1, 0, 0],
                colour=c,
            )
            for y, c in ((-65.0, "#b3203a"), (-54.4, "#e4e4e4"))
        ]
        + [
            dict(
                rz=[[0, 0], [4.15, 0], [4.15, 6.0], [1.6, 6.0], [1.6, 13.4], [0.8, 14.6], [0, 14.6]],
                at=[-177, y, 4.7],
                axis=[-1, 0, 0],
                colour="#d8b050",
                metal=True,
            )
            for y in (-65.0, -54.4)
        ],
        c="photo",
        src="WREAR",
        tol=3,
    ),
    look=dict(type="cable"),
    material="black twin cable, red and white grips, gilt plugs",
    colour="#141415",
    finish="satin",
    detail=[
        "It is fixed to the unit and leaves the tray below at x 268.",
        "Red and white grips with ribs, gilt barrels and pins.",
    ],
    refs=[("WREAR", "coil, both plugs"), ("REAR", "the same on the black unit"), ("M9", "named in the list of parts")],
    build=["Two round cores side by side; lay them behind the unit.", "Leave it out when the stand hides it."],
    unknown=["length", "exact point where it leaves the tray along the depth"],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
CONE = lambda r: 90.05 + (163.73 - r) * math.tan(math.radians(30)) - 88.0
ROWS = [
    (152.14, 180, 0.0, 2.56, 2.10),
    (155.49, 133, 1.338, 3.36, 2.90),
    (158.83, 216, 0.0, 2.56, 2.10),
    (162.17, 160, 0.0, 3.36, 2.90),
]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=pub(332, "M16"), h=r9(11.9, "from 88.0 to 99.9")),
    dims=dict(
        lip_top_h=r9(2.05),
        cone_angle_deg=r9(30.0),
        cone_top_dia=r9(300.64),
        top_dia=r9(294.92),
        dot_rows=4,
        dot_rise=r9(0.4),
        dot_small_dia_base=t8(2.56),
        dot_small_dia_top=t8(2.10),
        dot_big_dia_base=t8(3.36),
        dot_big_dia_top=t8(2.90),
    ),
    profile=dict(
        kind="solids",
        base="0.5 above the top face",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [166.0, 0],
                    [166.0, 1.2],
                    [164.53, 2.05],
                    [163.73, 2.05],
                    [150.32, 9.79],
                    [150.32, 10.25],
                    [147.46, 11.9],
                    [0, 11.9],
                ]
            ),
            dict(rz=[[150.4, 9.5], [163.6, 1.88], [163.6, 2.13], [150.4, 9.75]], colour="#0e0e0f"),
        ],
        dots=[
            dict(r=r, z=round(CONE(r), 3), count=n, first_deg=ph, dia=b, top_dia=t, rise=0.4, lean_deg=30)
            for r, n, ph, b, t in ROWS
        ],
        c="drw",
        src="M9+M8",
        tol=0.2,
    ),
    look=dict(type="turntable_platter", dot_color="#dcdcde"),
    material="die-cast aluminium",
    colour="#b9b9bb",
    finish="bright turned lip and shoulder; the 30 degree cone between them is satin black with raised bright dots",
    detail=[
        "Four rows of dots. Counted from the spindle: 180 small, 133 big, 216 small, 160 big. Small dots stand for 33, big ones for 45; the two inner rows are for 50 Hz mains, the two outer ones for 60 Hz.",
        "Each dot is a low round stud, 0.4 mm high.",
        "first_deg counts from the rear edge, clockwise seen from above.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78]),
    refs=[
        ("M8", "689 dots from above"),
        ("M9", "outline and raised dots"),
        ("HERO", "dots, lip and shoulder close up"),
        ("PAGE", "die-cast aluminium, 332 mm"),
    ],
    build=["Revolve the profile.", "Paint the cone black (from cone_top_dia out to 327.5 mm).", "Add the 689 studs from dots."],
    unknown=["underside"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=r9(295.0), h=r9(1.6, "from 99.9 to 101.5")),
    dims=dict(
        ring_dia=photo(284.2, "TOP", "grey printed ring", 0.5),
        ring_w=photo(1.2, "TOP", "grey printed ring", 0.2),
        hole_dia=t8(7.3, tol=0.4),
    ),
    look=dict(type="platter"),
    material="felt",
    colour="#1c1c1d",
    finish="woven felt, black; the white unit has a light grey one",
    refs=[("TOP", "mat with its ring"), ("M9", "thickness"), ("WTOP", "light grey mat")],
    build=["Flat disc.", "One thin printed ring; the maker logo stays blank."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=t8(7.15), h=r9(12.75, "from 101.5 to 114.25")),
    profile=dict(
        kind="revolve",
        base="top of the slip mat",
        rz=[[0, 0], [3.576, 0], [3.576, 8.25], [1.285, 12.03], [0.8, 12.5], [0, 12.75]],
        c="drw",
        src="M9",
        tol=0.2,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c8c8ca",
    finish="polished",
    refs=[("M9", "outline"), ("M8", "two circles"), ("FRONT", "cone and dome")],
    build=["Revolve the profile."],
)

# ---- power, start and speed ----------------------------------------------------------------------------------------------
WINDOW = lambda r0, r1, a0=-61.0, a1=29.5: [
    [
        round(r * math.cos(math.radians(a0 + (a1 - a0) * (k if r == r1 else 14 - k) / 14)), 3),
        round(r * math.sin(math.radians(a0 + (a1 - a0) * (k if r == r1 else 14 - k) / 14)), 3),
    ]
    for r in (r1, r0)
    for k in range(15)
]  # degrees from the right side, positive toward the player
P.part(
    "power_sleeve",
    "POWER knob, metal sleeve",
    "knob",
    dict(dia=r9(30.4), h=r9(21.7, "top at 108.7")),
    dims=dict(top_dia=r9(29.0), inner_dia=t8(25.4), opening_dia=t8(30.8), notch_z=r9(104.7), notch_x=t8(16.5, tol=0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[12.7, 0], [15.2, 0], [15.0, 21.2], [14.5, 21.7], [14.05, 21.8], [12.7, 21.5], [12.7, 0]]),
            dict(box=[8, 40, 10], at=[-13.9, 0, 17.7], cut=True),
            dict(xy=WINDOW(11, 17), h=16.25, at=[0, 0, -1], cut=True),
        ],
        c="drw",
        src="M9+M8",
        tol=0.3,
    ),
    look=dict(type="power_switch_knob", style="metal"),
    material="metal or metallised plastic",
    colour="#a9a9ab",
    finish="satin silver, bright edge",
    detail=[
        "The far left of the sleeve is cut down 4 mm so that the ribbed edge of the black cap can be gripped.",
        "A red strobe window sits in its side toward the platter.",
    ],
    refs=[("M8", "plan"), ("M9", "outline"), ("FRONT", "sleeve with the cut and the window"), ("TOP", "from above")],
    build=["Revolve the profile, cut the notch on the left.", "Set strobe_window into the side."],
)
P.part(
    "power_cap",
    "POWER knob, cap",
    "knob",
    dict(dia=t8(25.0), h=two(21.75, "letters OFF, ON and POWER at 108.75 above the desk", 0.1)),
    dims=dict(face_dia=t8(23.0, tol=0.4), ribs=est(90, "teeth counted on a quarter of the top picture", 6)),
    profile=dict(
        kind="revolve", rz=[[0, 0], [12.5, 0], [12.5, 20.75], [11.6, 21.75], [0, 21.75]], c="photo", src="FRONT+HERO", tol=0.4
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, fine ribs round the edge, light printing",
    printed=["OFF", "ON", "POWER", "arc with two arrow heads from OFF to ON"],
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "arc on the cap between OFF and ON", 20)),
    refs=[("TOP", "printing and ribs"), ("FRONT", "cap in the sleeve"), ("M8", "circle")],
    build=["Revolve the profile, rib the edge.", "Printing lies on the cap: see the prints with level 21.75."],
)
P.part(
    "strobe_window",
    "Strobe light window",
    "lamp",
    dict(w=t8(8.2, tol=0.5), d=t8(21.4, "from y 266.8 to 288.2"), h=two(15.25, "top edge of the opening at 102.25", 0.2)),
    dims=dict(
        cover_r=two(15.0, tol=0.3),
        red_r=two(13.9, "red face behind the clear cover", 0.3),
        red_z0=two(1.4, tol=0.3),
        red_z1=two(13.9, tol=0.3),
        front_edge_deg=two(29.5, "from the right side toward the player", 1),
        rear_edge_deg=t8(-61, tol=3),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(xy=WINDOW(12.7, 13.9, -58, 25), h=12.5, at=[0, 0, 1.4], colour="#ff2a2a", glow=1.0),
            dict(xy=WINDOW(13.95, 15.05), h=15.2, colour="#f2b8b0", alpha=0.3),
        ],
        c="photo",
        src="FRONT+HERO",
        tol=0.3,
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#ff2a22", where="the red face behind the clear cover glows and lights the dots beside it"),
    material="clear plastic over a red lamp",
    colour="#e8281f",
    finish="gloss",
    detail=["A clear cover flush with the sleeve; 1.1 mm behind it a red glowing face that starts 1.4 mm above the plate."],
    refs=[
        ("HERO", "red face, clear cover and lower edge"),
        ("FRONT", "left edge and the clear side"),
        ("M9", "top edge"),
        ("TOP", "red rim seen from above"),
    ],
    build=[
        "Cut the opening out of the sleeve, from 61 degrees behind to 29.5 degrees in front of the right side.",
        "Clear cover flush in it, red face behind it.",
        "Red light on the dots next to it.",
    ],
)
P.part(
    "start_ring",
    "Ring round START/STOP",
    "ring",
    dict(dia=t8(35.8), h=est(1.5, "depth of the black ring", 0.5)),
    dims=dict(inner_dia=t8(31.4), bright_edge_dia=t8(34.9, tol=0.4), opening_dia=t8(35.8)),
    profile=dict(
        kind="revolve",
        base="1.5 below the top face",
        rz=[[15.7, 0], [15.75, 0.5], [17.0, 1.0], [17.45, 1.45], [17.9, 1.5], [17.9, 0], [15.7, 0]],
        c="est",
        src="FRONT+HERO",
        tol=0.5,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#0a0a0a",
    finish="gloss black with a bright line near its outer edge; light grey on the white unit",
    refs=[("M8", "three circles"), ("HERO", "dished ring"), ("WTOP", "the same in light grey")],
    build=["Dished ring let into the top plate."],
    unknown=["depth"],
)
P.part(
    "start_cap",
    "START/STOP button",
    "button",
    dict(
        dia=two(29.95, "the bright outer edge, both pictures give 29.9 to 30.0", 0.15),
        h=two(3.1, "top edge at 90.1 above the desk; the letters lie at 89.9", 0.2),
    ),
    dims=dict(
        edge_h=two(1.95, "outer edge of the bevel at 88.95", 0.15),
        top_dia=t8(27.0),
        side_below_face=est(1.5, "the side goes down into the ring", 0.7),
    ),
    profile=dict(
        kind="revolve",
        base="top face; the side goes on 1.5 below it",
        rz=[[0, -1.5], [14.975, -1.5], [14.975, 1.95], [13.5, 3.1], [0, 2.95]],
        c="photo",
        src="FRONT+HERO",
        tol=0.3,
    ),
    look=dict(type="button", style="metal_top round"),
    material="metal cap",
    colour="#b8b8ba",
    finish="spun metal, bright bevel, black lettering",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual push button", 0.5)),
    printed=["START/", "STOP"],
    refs=[("HERO", "cap in its ring"), ("FRONT", "bevel and side"), ("TOP", "lettering"), ("M8", "circles")],
    build=["Revolve the profile.", "Spun highlights round the centre.", "Black lettering 2.6 mm high."],
)
P.part(
    "key_frame",
    "Frame of the speed keys",
    "bezel",
    dict(w=t8(48.4), d=t8(9.1), h=est(1.6, "depth of the frame", 0.5)),
    dims=dict(opening_w=t8(48.7), opening_d=t8(9.4), key_hole_w=t8(21.99), key_hole_d=t8(6.5), key_pitch=t8(23.8)),
    profile=dict(
        kind="solids",
        base="1.4 below the top face",
        solids=[
            dict(
                xy=[[-24.2, -4.55], [24.2, -4.55], [24.2, 4.55], [-24.2, 4.55]],
                holes=[[[-23.61, -3.96], [23.61, -3.96], [23.61, 3.96], [-23.61, 3.96]]],
                h=1.6,
            ),
            dict(box=[47.4, 8.1, 0.9]),
        ],
        c="drw",
        src="M8",
        tol=0.3,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0c0c0d",
    finish="gloss black with a bright inner edge; light grey on the white unit",
    refs=[("M8", "frame and two openings"), ("TOP", "black frame"), ("WTOP", "light grey frame")],
    build=["Flat frame let into the top plate, floor lower than the rim."],
    unknown=["depth"],
)
P.part(
    "speed_key",
    "Speed key",
    "button",
    dict(w=t8(21.8), d=t8(6.3), h=two(1.95, "printed numbers at 88.95 above the desk", 0.05)),
    dims=dict(
        top_w=two(20.95, tol=0.3),
        top_d=two(5.45, tol=0.3),
        window_w=t8(3.9),
        window_d=t8(1.4),
        window_x=t8(7.25, "middle of the window from the middle of the key"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -0.9], [0, 1.55], [0.42, 1.95]], w=21.8, d=6.3, r=0.3),
            dict(box=[3.9, 1.4, 0.12], at=[7.25, 0, 1.88], colour="#ff1a4d", glow=1.0),
        ],
        c="photo",
        src="FRONT+HERO",
        tol=0.3,
    ),
    look=dict(type="button", style="slim"),
    material="plastic",
    colour="#2a2a2b",
    finish="satin dark grey; silver on the white unit",
    light=dict(colour="#ff1a4d", where="small window at the right end; both light for 78"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("M8", "plan with the window"), ("TOP", "lettering and red window"), ("HERO", "bevelled edge")],
    build=["Bevelled bar with a red window 3.9 x 1.4 mm."],
)
P.parts["speed_key"]["light"]["where"] += ". Only the window lights, the key stays dark"

# ---- stylus light, headshell stand, adaptor ------------------------------------------------------------------------------
pill = lambda r, x=7.0, n=12: [
    [round(x + r * math.cos(a), 3), round(r * math.sin(a), 3)] for a in [math.pi * (i / n - 0.5) for i in range(n + 1)]
] + [[round(-x - r * math.cos(a), 3), round(-r * math.sin(a), 3)] for a in [math.pi * (i / n - 0.5) for i in range(n + 1)]]
ring = lambda x, r, n=36: [
    [round(x + r * math.cos(2 * math.pi * i / n), 3), round(r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]
P.part(
    "light_pod",
    "Plate of the stylus light",
    "bezel",
    dict(w=t8(29.2), d=t8(15.2), h=est(2.2, "as deep as the seat of the switch", 0.6)),
    dims=dict(
        opening_w=t8(29.2),
        opening_d=t8(15.2),
        opening_corner_r=t8(7.6),
        plate_r=t8(7.0),
        top_above_face=two(0.2, tol=0.3),
        seat_dia_top=t8(12.4),
        seat_dia_floor=t8(10.0),
        seat_floor=two(-1.5, "floor at 85.5 above the desk", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="2.0 below the top face",
        solids=[
            dict(xy=pill(7.6), h=1.4),
            dict(xy=pill(7.0), h=2.2),
            dict(rz=[[0, 0.2], [5.0, 0.2], [6.2, 2.3], [0, 2.3]], at=[7.0, 0, 0], cut=True),
        ],
        c="drw",
        src="M8",
        tol=0.3,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#19191a",
    finish="as the top plate",
    refs=[
        ("M8", "two outlines, seat of the switch"),
        ("HERO", "plate with its groove and the dished seat"),
        ("WTOP", "the same in white"),
    ],
    build=["Pill-shaped plate with a groove round it.", "Cone seat for the switch."],
)
P.part(
    "stylus_light",
    "Stylus light",
    "lamp",
    dict(dia=t8(10.5), h=r9(28.7, "raised; top at 115.7")),
    dims=dict(top_dia=t8(9.9), collar_dia=t8(11.0), rib_pitch=photo(0.6, "HERO", "ribs counted over 20 mm", 0.1)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(
                rz=[[0, 0], [5.5, 0], [5.5, 0.6], [5.25, 0.8]]
                + [[5.25 - (0.12 if k % 2 else 0), round(1.2 + 0.3 * k, 2)] for k in range(90)]
                + [[5.25, 28.1], [4.95, 28.7]]
            ),
            dict(rz=[[0, 28.3], [4.95, 28.7], [0, 28.62]], colour="#9a9a9c", metal=True),
        ],
        c="drw",
        src="M9+M8",
        tol=0.2,
    ),
    look=dict(type="target_light"),
    light=dict(colour="#f4f6ff", where="white light from the side of the raised post toward the needle"),
    material="metal",
    colour="#2b2b2d",
    finish="black metal with fine turned ribs, spun top",
    motion=dict(kind="pop up", axis="z", travel_mm=est(27.5, "sinks until its top is level with the plate", 2)),
    refs=[("M9", "height"), ("M8", "four circles"), ("HERO", "ribs and spun top")],
    build=["Revolve the profile, ring grooves 0.6 mm apart on the side.", "Shown raised, as in every maker picture."],
    unknown=["size of the light opening in its side"],
)
P.part(
    "light_switch",
    "Switch of the stylus light",
    "button",
    dict(dia=t8(5.55), h=r9(5.5, "top at 92.5")),
    dims=dict(top_dia=two(4.8, "bright top edge", 0.2)),
    profile=dict(
        kind="solids",
        base="top face; it goes down to the floor of its seat",
        solids=[
            dict(rz=[[0, -1.8], [2.775, -1.8], [2.775, 5.1], [2.4, 5.5]]),
            dict(rz=[[0, 5.2], [2.4, 5.5], [0, 5.45]], colour="#9a9a9c", metal=True),
        ],
        c="drw",
        src="M9+M8",
        tol=0.3,
    ),
    look=dict(type="button", style="metal round"),
    material="metal",
    colour="#2b2b2d",
    finish="black metal, spun top",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual push button", 0.6)),
    refs=[("M8", "circle"), ("M9", "height"), ("HERO", "in its seat")],
    build=["Revolve the profile."],
)
P.part(
    "headshell_stand",
    "Headshell stand",
    "other",
    dict(dia=t8(13.45), h=est(0.3, "flat rim", 0.2)),
    dims=dict(
        hole_dia=t8(12.54),
        opening_dia=t8(12.54),
        depth=est(18.0, "a headshell plug goes in", 6),
        slot_w=photo(1.7, "FRONT", "groove at the front and rear of the hole", 0.4),
    ),
    profile=dict(
        kind="revolve",
        base="top face",
        rz=[[6.27, 0], [6.725, 0], [6.5, 0.1], [6.27, -0.4], [6.27, 0]],
        c="est",
        src="FRONT",
        tol=0.4,
    ),
    look=dict(type="headshell_stand"),
    material="opening in the top plate",
    colour="#060606",
    finish="dark, bevelled edge",
    refs=[("M8", "two circles"), ("FRONT", "hole with its groove"), ("M8", "named headshell stand in the list")],
    build=["Hole with a small bevel; inside a narrower step and a groove front and rear for the pin of the shell."],
    unknown=["depth"],
)
P.part(
    "ep_adaptor",
    "EP record adapter",
    "other",
    dict(dia=two(38.0, tol=0.1), h=est(6.0, "usual height of a metal adapter", 2)),
    dims=dict(
        hole_dia=t8(7.3),
        hole_bevel_dia=t8(7.9),
        seat_dia_top=t8(43.9),
        seat_dia_floor=t8(40.45),
        opening_dia=t8(43.9),
        top_above_face=two(0.2, "top face at 87.2 above the desk", 0.15),
        edge_bevel=t8(0.5),
    ),
    profile=dict(
        kind="revolve",
        base="5.8 below the top face",
        rz=[[3.65, 0], [19.0, 0], [19.0, 5.5], [18.5, 6.0], [3.95, 6.0], [3.65, 5.7], [3.65, 0]],
        c="photo",
        src="FRONT+HERO",
        tol=0.3,
    ),
    look=dict(type="ep_adaptor"),
    material="aluminium",
    colour="#c4c4c6",
    finish="spun metal",
    refs=[("M8", "five circles"), ("HERO", "spun disc in its seat"), ("FRONT", "the same")],
    build=["Turned disc with a hole.", "It lies loose in a dished seat 43.9 mm wide at the top."],
    unknown=["its full height"],
)
P.part(
    "ep_seat",
    "Seat of the EP adapter",
    "ring",
    dict(dia=t8(43.9), h=est(6.5, "as deep as the adapter", 2)),
    dims=dict(floor_dia=t8(40.45)),
    profile=dict(
        kind="revolve",
        base="6.5 below the top face",
        rz=[[0, 0], [21.95, 0], [21.95, 6.5], [20.225, 4.4], [20.225, 0.2], [0, 0.2]],
        c="est",
        src="M8",
        tol=1,
    ),
    look=dict(type="ring"),
    material="as the top plate",
    colour="#131314",
    finish="satin",
    refs=[("M8", "two circles"), ("FRONT", "dark dished seat round the disc")],
    build=["Dished well in the top plate."],
    unknown=["depth"],
)

# ---- tempo ---------------------------------------------------------------------------------------------------------------
P.part(
    "tempo_plate",
    "Tempo slider, sunk plate",
    "plate",
    dict(w=t8(19.2), d=t8(124.1), h=est(1.0, "usual sheet", 0.4)),
    dims=dict(
        opening_w=t8(19.6),
        opening_d=t8(124.5),
        floor_below_face=two(1.8, "floor at 85.2 above the desk", 0.4),
        slot_w=t8(2.5),
        slot_len=t8(110.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-9.6, -62.05], [9.6, -62.05], [9.6, 62.05], [-9.6, 62.05]],
                holes=[
                    [
                        [-1.25 + 0.0, -53.75],
                        [-0.88, -54.65],
                        [0, -55.0],
                        [0.88, -54.65],
                        [1.25, -53.75],
                        [1.25, 53.75],
                        [0.88, 54.65],
                        [0, 55.0],
                        [-0.88, 54.65],
                        [-1.25, 53.75],
                    ]
                ],
                h=1.0,
            )
        ],
        c="drw",
        src="M8",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#141415",
    finish="fine grain; light grey on the white unit",
    refs=[("M8", "plate and slot"), ("HERO", "sunk plate"), ("WTOP", "light grey plate")],
    build=["Sheet with a slot, sunk 1.8 mm."],
)
NAR = [
    [-10, -1.4],
    [-10, 0.5],
    [-9.5, 0.7],
    [-8.33, 0.81],
    [-7.37, 1.09],
    [-6.47, 1.52],
    [-5.65, 2.09],
    [-4.94, 2.79],
    [-4.23, 3.82],
    [-3.91, 4.5],
    [-3.58, 5.71],
    [-3.5, 6.7],
    [-3.4, 8.5],
    [-2.9, 8.8],
    [2.9, 8.8],
    [3.4, 8.5],
    [3.5, 6.7],
    [3.58, 5.71],
    [3.91, 4.5],
    [4.23, 3.82],
    [4.94, 2.79],
    [5.65, 2.09],
    [6.47, 1.52],
    [7.37, 1.09],
    [8.33, 0.81],
    [9.5, 0.7],
    [10, 0.5],
    [10, -1.4],
]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t8(16.5),
            d=t8(20.0),
            h=s11(8.6, "ridge at 95.8; two pictures give 95.3", 0.4),
            color="#1b1b1c",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    dims=dict(
        ridge_d=t8(7.0),
        flank_r=s11(6.0, "quarter round from 87.7 up to 93.7"),
        line_w=t8(16.2),
        line_d=t8(1.0),
        base_below_face=est(1.2, "its foot goes a little into the sunk plate", 0.5),
    ),
    profile=dict(
        kind="two outlines",
        wide=[[-8.25, -1.4], [8.25, -1.4], [8.25, 8.8], [-8.25, 8.8]],
        narrow=NAR,
        c="drw",
        src="M11+M8",
        tol=0.3,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#1b1b1c",
    finish="satin black, silver on the white unit; white line across the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=t8(100.0, "printed scale from -8 to +8")),
    refs=[("M8", "plan"), ("M11", "outline from the side"), ("HERO", "hollow flanks and ridge"), ("ARMCU", "silver version")],
    build=["Side outline pulled 16.5 mm wide.", "White line 1.0 mm wide over the ridge."],
)
P.part(
    "zero_light",
    "Zero mark light",
    "led",
    dict(w=two(4.75, tol=0.2), d=two(1.8, tol=0.2), h=est(0.1, "flush lens", 0.1)),
    look=dict(type="led", style="bar"),
    light=dict(colour="#d8ff2a", where="lights at zero"),
    material="plastic",
    colour="#d8ff2a",
    finish="yellow-green, glowing",
    refs=[("TOP", "yellow-green bar beside 0"), ("HERO", "flush in the plate"), ("M8", "outline")],
    build=["Flush bar left of the middle of the scale."],
)

# ---- tonearm base --------------------------------------------------------------------------------------------------------
V = (-0.0821, 0.9966, 0)
U = (0.9056, 0.4242, 0)
HS = (-0.5256, 0.8507, 0)  # along the arm body to the player, along the gimbal, along the headshell
arm = lambda v, u=0.0: (float(PX) + v * V[0] + u * V[1], float(PY) + v * V[1] - u * V[0])  # a point on the arm body axis
hs = lambda u, v: (
    369.21 + 0.8507 * u - 0.5256 * v,
    265.10 + 0.5256 * u + 0.8507 * v,
)  # headshell frame: u right, v away from the arm
YAW = math.degrees(math.atan2(U[1], U[0]))
SHELL = math.degrees(math.atan2(-HS[0], HS[1]))
P.part(
    "scale_plate",
    "Arm height scale plate",
    "plate",
    dict(dia=t8(115.0), h=r9(2.2, "from 87.0 at the edge to 89.2")),
    dims=dict(
        inner_dia=t8(88.0),
        ring_edge_dia=t8(115.94, "groove in the top plate"),
        cut_radius=photo(167.5, "TOP", "cut off along the platter", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -0.5], [57.5, -0.5], [57.3, 0.15], [54.0, 0.6], [50.0, 1.3], [47.0, 1.6], [44.0, 1.7], [0, 1.7]]),
            dict(cyl=[335.0, 9], at=[-199.0, 80.0, -3], cut=True),
        ],
        c="drw",
        src="M8+M9",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black with fine light specks, printing light grey",
    detail=[
        "It falls away toward the edge.",
        "Beside the platter it is cut off along an arc round the spindle.",
        "Printed scale 0 to 6 mm, a long mark every millimetre and a short one half way; the numbers lie at 88.26 to 88.33 and a mark at 89.08 above the desk, read from two pictures, just as this profile says.",
    ],
    refs=[
        ("WTOP", "scale, specks and the cut along the platter"),
        ("M8", "circles"),
        ("HERO", "specks and marks"),
        ("M10", "what the scale is for"),
    ],
    build=["Revolve the profile, cut it round the spindle.", "Light specks 0.2 to 0.5 mm, about 6 per square centimetre."],
)
GEAR = [
    [round(r * math.sin(math.radians(3 * k + a)), 3), round(-r * math.cos(math.radians(3 * k + a)), 3)]
    for k in range(120)
    for r, a in ((44.0, 1.14), (44.0, 2.52), (42.7, 2.68), (42.7, 3.98))
]  # ribs 1.38 degrees wide, one of them in the middle of 145.83 degrees
P.part(
    "height_ring",
    "Arm height ring",
    "dial",
    dict(dia=t8(88.0), h=r9(10.8, "from 89.2 to 100.0")),
    dims=dict(
        rib_count=photo(120, "WTOP", "counted on three stretches of the edge", 1),
        rib_w_deg=two(1.38, "at the outer edge", 0.1),
        rib_root_dia=photo(85.4, "WTOP", "bottom of the grooves", 0.4),
        chamfer=r9(1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=GEAR, h=9.8),
            dict(rz=[[0, 9.8], [43.0, 9.8], [42.3, 10.8], [0, 10.8]]),
            dict(
                box=[0.87, 0.4, 8.5],
                at=[round(42.95 * math.sin(math.radians(147.55)), 3), round(-42.95 * math.cos(math.radians(147.55)), 3), 1.4],
                turn=147.55,
                colour="#e4e4e4",
            ),
        ],
        c="drw",
        src="M9+M8",
        tol=0.3,
    ),
    look=dict(type="arm_height_ring", style="ribbed"),
    material="plastic",
    colour="#121213",
    finish="satin black, one white line in a groove at the front right",
    detail=[
        "120 upright ribs, 3 degrees apart.",
        "One white line reads the scale. It fills one groove between two ribs at 147.55 degrees (from the rear edge, clockwise), .87 wide, from 90.6 to 99.1 above the desk.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=photo(180, "WTOP", "from 0 at the front right to 6 mm at the rear left, 30 degrees for each millimetre", 3),
        lifts_arm_mm=pub(6, "M16"),
    ),
    refs=[("M9", "height and outline"), ("M8", "diameter"), ("HERO", "ribs and the white mark"), ("WTOP", "ribs from above")],
    build=["Ribbed outline pulled up, small chamfer on top."],
)
P.part(
    "arm_base",
    "Arm base disc",
    "other",
    dict(dia=t8(79.0), h=r9(1.54, "from 100.0 to 101.54")),
    dims=dict(slot_x0=t8(394.45), slot_x1=t8(397.47), slot_y0=t8(113.2), slot_y1=t8(127.0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [39.5, 0], [39.5, 1.04], [39.0, 1.54], [0, 1.54]]),
            dict(box=[3.0, 13.8, 6], at=[17.96, 25.1, -1], cut=True),
        ],
        c="drw",
        src="M9+M8",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#111112",
    finish="satin black",
    refs=[("M8", "circle and lever slot"), ("M9", "height"), ("WTOP", "from above")],
    build=["Flat disc with a slot for the lever.", "Two small raised marks beside the slot: arm up, arm down."],
)
P.part(
    "turret",
    "Arm bearing seat",
    "other",
    dict(dia=t8(37.2), h=r9(9.1, "from 101.54 to 110.64")),
    dims=dict(step_dia=t8(30.0)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [18.6, 0], [18.6, 8.1], [18.1, 8.6], [15.0, 8.6], [14.7, 9.1], [0, 9.1]],
        c="drw",
        src="M8+M9",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#131314",
    finish="satin black",
    refs=[("M8", "four circles about the pivot"), ("HERO", "round step under the bracket")],
    build=["Revolve the profile."],
)
LK = [[4.6, -4.2], [12.6, -3.9], [12.4, 1.6], [4.3, 2.4]]
P.part(
    "height_lock",
    "Arm height lock",
    "knob",
    dict(dia=t8(8.4), h=r9(3.3, "from 101.54 to 104.84")),
    dims=dict(seat_dia=t8(11.5, tol=0.6), lever_to_x=t8(408.4), lever_w=photo(5.4, "WTOP", "lever", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[11.5, 0.4], bevel=0.1),
            dict(cyl=[8.4, 3.3], bevel=0.3),
            dict(xy=[[0, -3.6]] + LK + [[0, 3.6]], h=2.2, at=[0, 0, 0.3]),
        ],
        c="drw",
        src="M8+M9",
        tol=0.4,
    ),
    look=dict(type="tonearm_lock"),
    material="plastic",
    colour="#0f0f10",
    finish="satin black",
    motion=dict(kind="rotate", axis="z", range_deg=est(90, "locked and open", 40), positions=["LOCK", "open"]),
    refs=[("WTOP", "knob with its lever"), ("M8", "circle"), ("M10", "locks the arm height"), ("HERO", "at an angle")],
    build=["Round knob with a flat lever to the right."],
)
AH = (
    [[-34.0, -10], [0, -10]]
    + [[round(10 * math.sin(math.radians(a)), 3), round(-10 * math.cos(math.radians(a)), 3)] for a in range(10, 180, 10)]
    + [[0, 10], [-34.0, 10]]
)
P.part(
    "antiskate_housing",
    "Anti-skating housing",
    "other",
    dict(w=t8(44.0), d=t8(20.0), h=r9(8.2, "from 101.5 to 109.7")),
    dims=dict(
        end_radius=t8(10.0), mark_x=t8(405.5), mark_size=photo(2.3, "WTOP", "raised triangle that points at the dial", 0.3)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=AH, h=8.2),
            dict(xy=[[-13.6, -1.1], [-11.1, 0], [-13.6, 1.1]], h=0.5, at=[0, 0, 8.2]),
            dict(xy=[[0, -10]] + AH[2:-2] + [[0, 10], [-6, 10], [-6, -10]], h=1.5, at=[0, 0, -1.4]),
        ],
        c="drw",
        src="M8+M9",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#131314",
    finish="satin black",
    refs=[("M8", "outline with the round end"), ("M9", "height"), ("HERO", "arm with the dial on it"), ("WTOP", "triangle mark")],
    build=["Bar with a round end that runs from the bearing seat to the dial."],
)
P.part(
    "antiskate_dial",
    "ANTI-SKATING dial",
    "dial",
    dict(dia=r9(19.0), h=two(4.92, "printed marks at 114.62 above the desk, from 109.7; 114.8 in the rear view", 0.1)),
    dims=dict(top_dia=r9(17.5)),
    profile=dict(kind="revolve", rz=[[0, 0], [9.5, 0], [9.25, 4.42], [8.75, 4.92], [0, 4.92]], c="drw", src="M9", tol=0.2),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#1b1b1c",
    finish="grained black, light printing",
    printed=[
        "ANTI-SKATING",
        "0 1 2 3 4 5 6 7",
        "dot at 0, a long mark at 1 to 7 and three short marks between; none between 0 and 1",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=photo(180, "WTOP", "from 0 to 7 on its scale", 5)),
    refs=[("M8", "circle"), ("M9", "outline"), ("WTOP", "scale"), ("M10", "how it is set")],
    build=["Revolve the profile.", "Printing lies on it: see the prints with level 27.62."],
)
BR = [
    [-35.7, 0],
    [-32.1, 36.8],
    [-31.5, 39.2],
    [-30.0, 40.9],
    [-27.6, 41.54],
    [0, 41.54],
    [0, 36.54],
    [-22.6, 36.54],
    [-24.6, 35.4],
    [-25.45, 32.5],
    [-25.45, 12.5],
    [-23.4, 10.5],
    [8.0, 10.5],
    [8.0, 0],
]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(
        w=two(40.6, "leg to the end over the pivot; the rear view agrees", 0.3),
        d=s11(9.8, "width of the bar seen from the right"),
        h=r9(41.54, "from 101.5 to 143.04"),
    ),
    dims=dict(
        foot_d=t8(13.0),
        gap_h=r9(26.0),
        top_bar_h=r9(5.0),
        lean_of_leg=two(3.6, tol=0.3),
        leg_d_bottom=r9(12.8, tol=0.4),
        end_radius=t8(4.9),
        edge_radius=r9(0.75, "two lines along every edge"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=BR, d=9.8, round=0.75),
            dict(cyl=[9.8, 5.0], at=[0, 0, 36.54], round=0.75),
            dict(pts=[[-35.7, 0], [-35.2, 5.5], [-24, 5.5], [-24, 0]], d=13.0, round=0.5),
            dict(box=[17.0, 1.0, 31.5], at=[-17.2, -4.2, 0], colour="#050505"),
        ],
        c="drw",
        src="M9+M11",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#1d1d1f",
    finish="satin black",
    detail=[
        "A C-shaped yoke seen from the front: a broad leaning leg on the left, a bar over the top that ends right over the pivot.",
        "All edges are rounded 0.75 mm; the end over the pivot is a half circle.",
    ],
    refs=[
        ("FRONT", "the yoke almost from the front; both top edges read in two pictures"),
        ("HERO", "at an angle"),
        ("M8", "plan, turned 25 degrees"),
        ("M9", "outline"),
        ("M11", "outline from the side"),
    ],
    unknown=[
        "what closes the gap behind the gimbal: it is pure black in both angled pictures, so a black web up to 133.0 above the desk is put there (estimate)"
    ],
    build=["Pull the outline 9.8 mm deep, widen the foot to 13 mm.", "Round the edges, round the end over the pivot."],
)
FRAME = lambda x0, z0, x1, z1, r, n=5: [
    [round(x + r * math.cos(math.radians(a + 90 * k / n)), 3), round(z + r * math.sin(math.radians(a + 90 * k / n)), 3)]
    for x, z, a in ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180), (x1 - r, z0 + r, 270))
    for k in range(n + 1)
]
P.part(
    "gimbal",
    "Gimbal frame",
    "other",
    dict(
        w=two(39.8, "from 22.2 left to 17.6 right of the pivot; the rear view gives 39.5", 0.3),
        d=s11(9.85, "side face 8.9 wide seen from the right, turned 25 degrees"),
        h=r9(24.73, "from 112.0 to 136.73"),
    ),
    dims=dict(
        bar_left=two(4.05, tol=0.2),
        bar_right=two(4.5, tol=0.3),
        bar_top=two(4.8, tol=0.2),
        corner_r=two(4.6, tol=0.5),
        cross_tube_dia=s11(12.0, "part of its circle beside the frame", 0.6),
        cross_tube_step_dia=photo(9.0, "FRONT", "thinner step at both ends", 0.8),
        edge_radius=r9(0.75, "two lines along every edge"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=FRAME(-22.2, 0, 17.6, 24.73, 4.6), d=9.85, at=[0, -0.2, 0], round=0.75),
            dict(pts=FRAME(-18.15, 4.9, 13.1, 19.95, 2.0), d=30, cut=True),
            dict(cyl=[12.0, 27.8], at=[-17.0, 0, 11.73], axis=[1, 0, 0], colour="#7a7a7d", metal=True),
            dict(cyl=[9.0, 31.2], at=[-18.1, 0, 11.73], axis=[1, 0, 0], colour="#2a2a2c"),
        ],
        c="drw",
        src="M9+M11+FRONT",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#1b1b1d",
    finish="satin black, bright grey tube across",
    detail=[
        "A rounded frame that hangs in the bracket on the pivot screw and turns with the arm.",
        "The arm body tilts on a cross tube held by two side screws.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(65, "from the rest to the end of a record", 10)),
    refs=[
        ("FRONT", "frame, cross tube and side screw"),
        ("HERO", "at an angle"),
        ("M9", "outline"),
        ("M11", "side face and tube"),
        ("M8", "plan"),
    ],
    build=["Rounded frame with 5 mm bars.", "Cross tube through it."],
)
P.part(
    "pivot_screw",
    "Pivot screw",
    "screw",
    dict(dia=t8(6.1), h=r9(0.5)),
    dims=dict(
        inner_dia=photo(4.2, "WTOP", "inner screw", 0.3), slot_w=t8(0.6, tol=0.2), nut_ring=photo(1.0, "WTOP", "bright ring", 0.2)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.1, 0.5], bevel=0.15),
            dict(cyl=[4.2, 0.7], bevel=0.1),
            dict(box=[8, 0.6, 1], at=[0, 0, 0.3], cut=True),
        ],
        c="photo",
        src="WTOP",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#cfcfd1",
    finish="bright",
    refs=[("WTOP", "slotted screw in a bright ring"), ("M8", "circle"), ("HERO", "top and side screw")],
    build=["Bright ring with a slotted screw in it."],
)

# ---- arm, headshell, cartridge -------------------------------------------------------------------------------------------
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=t8(14.0), h=t8(51.0, "length along the arm")),
    dims=dict(front_dia=t8(12.1), rear_dia=t8(9.8)),
    profile=dict(
        kind="revolve",
        base="rear end; runs along the arm",
        rz=[[0, 0], [4.9, 0], [7.0, 1.0], [7.0, 41.5], [6.05, 50.5], [5.45, 51.0], [4.75, 51.0], [0, 51.0]],
        c="drw",
        src="M8",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#8b8b8f",
    finish="satin grey metallic",
    refs=[("M8", "outline from above"), ("WTOP", "grey body"), ("HERO", "taper toward the tube")],
    build=["Revolve the profile and lay it along the arm."],
)


def arc(p, a0, a1, r, side, n=9):
    out = []
    for i in range(1, n + 1):
        a = a0 + (a1 - a0) * i / n
        m = math.radians((a + a0) / 2)
        L = 2 * r * math.sin(math.radians(abs(a - a0) / 2))
        out.append((p[0] + L * math.sin(m), p[1] + L * math.cos(m)))
    return out


A0 = arm(29.0, -0.19)
A1 = arm(35.06, -0.19)
P1 = arc(A1, -4.71, 10.3, 65.4, 1)
L1 = (387.43, 211.175)
P2 = arc(L1, 10.3, -31.7, 50.0, -1, 14)
END = (369.21, 265.10)
TUBE = [A0, A1] + P1 + [L1] + P2 + [END]
TUBE = [[round(a - float(PX), 3), round(b - float(PY), 3), 0] for a, b in TUBE]
P.part(
    "arm_tube",
    "Arm tube",
    "other",
    dict(dia=t8(9.5), h=t8(9.5)),
    dims=dict(
        bend_1_radius=t8(65.4),
        bend_1_deg=t8(15.0),
        bend_2_radius=t8(50.0),
        bend_2_deg=t8(42.0),
        length=round(sum(math.dist(a, b) for a, b in zip(TUBE, TUBE[1:])), 1),
    ),
    profile=dict(kind="path", dia=9.5, path=TUBE, base="the pivot at the height of the tube axis", c="drw", src="M8", tol=0.2),
    look=dict(type="tonearm"),
    material="steel or aluminium tube",
    colour="#d4d4d6",
    finish="polished chrome",
    detail=[
        "The S: straight 6 mm, bend to the right (radius 65.4, 15 degrees), straight 65 mm, bend to the left (radius 50, 42 degrees), straight 22 mm.",
        "It lies level at 123.73 above the desk.",
    ],
    refs=[("M8", "both edges of the tube"), ("M11", "height and thickness"), ("WTOP", "from above"), ("HERO", "reflections")],
    build=["Sweep a 9.5 mm circle along the path."],
)
P.part(
    "locking_nut",
    "Headshell lock nut",
    "ring",
    dict(dia=t8(14.0), h=t8(14.4, "length along the arm")),
    dims=dict(body_dia=t8(13.0), knurl_from=t8(2.5), knurl_to=t8(6.5), neck_dia=t8(10.4)),
    profile=dict(
        kind="revolve",
        base="end of the tube; runs toward the shell",
        rz=[
            [0, 0],
            [6.2, 0],
            [6.5, 0.3],
            [6.5, 2.4],
            [7.0, 2.7],
            [7.0, 6.3],
            [6.5, 6.6],
            [6.5, 13.5],
            [5.2, 13.6],
            [5.2, 14.4],
            [0, 14.4],
        ],
        c="drw",
        src="M8",
        tol=0.2,
    ),
    look=dict(type="locking_nut"),
    material="metal",
    colour="#cfcfd1",
    finish="polished, one band of diamond knurling",
    motion=dict(kind="rotate", axis="along the arm", range_deg=est(30, "bayonet lock", 15)),
    refs=[("M8", "outline with the knurled band"), ("SHELLCU", "knurling close up"), ("HERO", "two rows of points")],
    build=["Revolve the profile, diamond knurl on the 4 mm band."],
)
slot = lambda x, y0, y1, r, n=6: [
    [round(x + r * math.cos(math.pi * i / n), 3), round(y1 - r + r * math.sin(math.pi * i / n), 3)] for i in range(n + 1)
] + [[round(x - r * math.cos(math.pi * i / n), 3), round(y0 + r - r * math.sin(math.pi * i / n), 3)] for i in range(n + 1)]
HOOD = [
    [15.95, -4.0],
    [25.35, -4.0],
    [26.3, -3.0],
    [28.6, -1.43],
    [30.8, -0.7],
    [33.8, -0.2],
    [37.0, -0.1],
    [37.0, 3.99],
    [15.95, 3.99],
]
SKIRT = [[15.95, -9.94], [20.6, -10.06], [21.2, -9.8], [21.7, -9.2], [23.2, -6.9], [24.8, -4.7], [25.35, -4.0], [15.95, -4.0]]
CONE = [
    [0, 0],
    [7.9, 0],
    [8.0, 3.0],
    [8.3, 4.0],
    [8.62, 5.5],
    [8.95, 7.2],
    [9.27, 9.0],
    [9.7, 12.3],
    [10.1, 15.5],
    [10.43, 18.6],
    [10.75, 21.7],
    [10.96, 24.8],
    [11.2, 25.6],
    [0, 25.6],
]
LIFT = [
    [6.9, 3.97],
    [8.5, 4.4],
    [10.4, 5.5],
    [14.2, 6.8],
    [18.0, 7.55],
    [21.8, 8.0],
    [24.0, 8.05],
    [26.4, 7.5],
    [27.3, 6.5],
    [28.1, 4.93],
    [27.9, 4.75],
    [26.3, 4.85],
    [25.6, 5.8],
    [24.4, 6.2],
    [22.0, 6.1],
    [18.5, 5.3],
    [15.0, 3.6],
    [12.0, 1.6],
    [9.9, 0.3],
    [9.3, 0],
    [6.9, 0],
]
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(
        w=t8(21.4),
        d=t8(52.25, "from the nut to the front edge; published 52"),
        h=s11(14.05, "from the lower end of the skirt at 117.67 to the top at 131.72", 0.3),
    ),
    dims=dict(
        plate_h=s11(3.99, "thickness of the front plate"),
        long_slot_w=t8(5.0),
        long_slot_len=t8(20.5),
        screw_slot_w=t8(5.3),
        screw_slot_through_w=t8(2.7),
        screw_slot_len=t8(13.2),
        screw_seat_above_underside=two(1.1, tol=0.4),
        screw_pitch=t8(12.7, "the half inch of the standard"),
        hole_dia=t8(3.9),
        top_z=s11(131.72),
        front_top_z=two(130.1, "both front corners", 0.1),
        underside_z=s11(127.73, "127.86 in the pictures"),
        slope_from=two(54.25, "the fold line from the end of the tube", 0.2),
        hood_w=t8(15.0),
        skirt_bottom_z=two(117.67, "rear corner and hook; 117.8 in the side view", 0.2),
        weight_g=pub(10, "M16"),
        finger_len=pub(21, "M16"),
        lift_top_z=s11(135.8),
        lift_tip_z=two(132.66, tol=0.1),
        lift_tip_out=two(28.1, "from the middle of the shell", 0.1),
        lift_w_root=two(3.1, tol=0.2),
        lift_w_tip=two(1.5, tol=0.1),
    ),
    profile=dict(
        kind="solids",
        base="underside of the plate, 127.73 above the desk; the point is the end of the arm tube",
        solids=[
            dict(
                xy=[
                    [-7.5, 37.0],
                    [-7.5, 43.0],
                    [-8.4, 46.0],
                    [-10.3, 50.0],
                    [-10.7, 51.5],
                    [-10.7, 66.0],
                    [-9.95, 66.94],
                    [-5.0, 67.85],
                    [0, 68.15],
                    [5.0, 67.85],
                    [9.95, 66.94],
                    [10.7, 66.0],
                    [10.7, 51.5],
                    [10.3, 50.0],
                    [8.4, 46.0],
                    [7.5, 43.0],
                    [7.5, 37.0],
                ],
                h=3.99,
            ),
            dict(pts=HOOD, d=15.0, turn=90, within=dict(rz=CONE, at=[0, 15.0, -4.0], axis=[0, 1, 0])),
            dict(pts=SKIRT, d=15.0, turn=90),
            dict(pts=[[17.6, -12], [38.5, -12], [38.5, 0], [36.0, 2.0], [17.6, 2.0]], d=11.8, turn=90, cut=True),
            dict(xy=slot(0, 24.1, 44.6, 2.5), h=9, at=[0, 0, -4], cut=True),
        ]
        + [dict(xy=slot(x, 49.3, 62.5, 1.35), h=6, at=[0, 0, -1], cut=True) for x in (-6.35, 6.35)]
        + [dict(xy=slot(x, 49.3, 62.5, 2.65), h=4, at=[0, 0, 1.1], cut=True) for x in (-6.35, 6.35)]
        + [
            dict(cyl=[3.3, 6], at=[0, 49.63, -1], cut=True),
            dict(cyl=[3.9, 2], at=[0, 49.63, 3.5], cut=True),
            dict(pts=[[-12, 0], [12, 0], [12, 4], [-12, 4]], d=16, at=[0, 62.25, 3.0], axis=[0, 0.123, 0.9924], cut=True),
            dict(cyl=[11.7, 2.6], at=[0, 14.4, -4.0], axis=[0, 1, 0]),
            dict(
                pts=LIFT,
                d=5,
                at=[0, 41.6, 0],
                within=dict(
                    xy=[
                        [6.8, 43.3],
                        [8.5, 42.8],
                        [12.0, 42.45],
                        [18.0, 42.3],
                        [26.5, 42.17],
                        [28.4, 42.2],
                        [28.4, 40.7],
                        [26.4, 40.72],
                        [18.0, 40.6],
                        [12.0, 40.45],
                        [8.5, 40.1],
                        [6.8, 39.9],
                    ],
                    h=12,
                    at=[0, 0, -1],
                ),
            ),
        ],
        c="photo",
        src="FRONT+HERO+M8+M11",
        tol=0.2,
    ),
    look=dict(type="headshell"),
    material="aluminium die-cast",
    colour="#a6a6a8",
    finish="satin silver",
    detail=[
        "A flat plate in front and a hood behind it. The top is one flat face; toward the rear it narrows to a rounded tongue, because the hood goes over into an arch round the plug.",
        "The hood is open below; its two side walls go down in a soft curve and end in a hook just before the nut.",
        "A long slot with a chamfered edge shows the four wires; one round hole; two screw slots with a seat round the heads.",
        "The top folds down by 7 degrees over the last 13 mm.",
        "The finger lift is a thin blade standing on edge: it grows out of the right side, rises 4 mm and turns down at its tip.",
        "The front edge carries a maker logo: leave it blank.",
    ],
    refs=[
        ("SHELLCU", "every shape close up"),
        ("FRONT", "hood, tongue and lift, 6 px per mm"),
        ("HERO", "side wall with its hook, slots and lift"),
        ("M8", "outline, slots and hole"),
        ("M11", "thickness, fold, skirt and lift from the side"),
    ],
    build=[
        "Pull the plate outline 4 mm, fold its front down.",
        "Hood: side outline pulled 15 mm wide, upper half cut by the cone, hollow below.",
        "Cut slots and hole, chamfer the long slot 0.6 mm.",
        "Blade of the lift from its front outline and its plan.",
    ],
    unknown=["walls inside the hood"],
)
P.part(
    "shell_screw",
    "Cartridge screw with nut",
    "screw",
    dict(dia=t8(4.5), h=two(16.8, "from the thread end at 113.7 to the head at 130.5", 0.3)),
    dims=dict(
        head_h=photo(1.8, "SHELLCU", "head in its slot", 0.3),
        slot_w=t8(0.5),
        thread_dia=est(2.5, "M2.5, the standard for cartridges", 0.1),
        nut_dia=s11(4.0, tol=0.3),
        nut_z=s11(123.2, "lower face of the nut"),
    ),
    profile=dict(
        kind="solids",
        base="lower end of the thread",
        solids=[
            dict(cyl=[2.5, 15.2], bevel=0.2),
            dict(cyl=[4.5, 1.8], at=[0, 0, 15.0], bevel=0.3),
            dict(box=[6, 0.5, 1], at=[0, 0, 16.0], cut=True),
            dict(rz=[[0, 9.5], [1.6, 9.5], [2.0, 10.2], [2.0, 11.0], [0, 11.0]]),
        ],
        c="photo",
        src="FRONT+HERO",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#d2d2d4",
    finish="bright",
    detail=["The side view of the manual draws a shorter screw that ends at 119.5; every picture shows the long one."],
    refs=[("SHELLCU", "slotted head and thread below"), ("HERO", "head, thread and nut"), ("M8", "heads"), ("M11", "nut")],
    build=["Cylinder head with a slot, thread and nut below."],
)
P.part(
    "cartridge",
    "Cartridge body",
    "other",
    dict(w=t8(16.8, "over the two ears"), d=two(14.2, "rear face to stylus", 0.4), h=s11(12.7, "from 115.0 to 127.7")),
    dims=dict(
        body_w=two(8.8, "side plate 4.39 from the middle", 0.2),
        ear_d=s11(5.3, tol=0.4),
        ear_h=s11(3.0, "from 124.7 to 127.7"),
        rear_low_corner_z=two(115.98, tol=0.1),
        lean_deg=s11(5.0, "the lower edge rises toward the rear", 1),
        pin_count=4,
    ),
    profile=dict(
        kind="solids",
        base="115.0 above the desk; the point is the middle between the two screws",
        solids=[
            dict(pts=[[-11.85, 1.0], [2.3, 0], [2.3, 12.73], [-11.85, 12.73]], d=8.7, turn=90),
            dict(box=[16.8, 5.3, 3.0], r=1.0, at=[0, -0.73, 9.73]),
        ]
        + [
            dict(pts=[[-10.75, 1.1], [0.8, 0.3], [0.8, 12.0], [-10.75, 12.0]], d=0.2, at=[x, 0, 0], turn=90, colour="#85858f")
            for x in (-4.35, 4.35)
        ]
        + [
            dict(cyl=[1.2, 2.0], at=[a, -11.8, b], axis=[0, -1, 0], colour="#c9a24a", metal=True)
            for a in (-2.5, 2.5)
            for b in (2.6, 6.7)
        ],
        c="photo",
        src="FRONT+HERO+M11",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="plastic with metal side plates",
    colour="#141415",
    finish="satin black, side plates satin grey",
    detail=[
        "Black body with a grey plate on each side and a black end plate 1 mm thick at the rear.",
        "Two ears take the screws; four gilt pins at the rear.",
    ],
    refs=[
        ("HERO", "side plate, black end and pins"),
        ("SHELLCU", "black top behind the light stylus"),
        ("M11", "ears, body and pins from the right"),
    ],
    build=[
        "Black block, lower edge rising 5 degrees to the rear.",
        "Grey plate 0.1 mm proud on each side.",
        "Ears at the top, four pins at the rear.",
    ],
)
P.part(
    "stylus",
    "Stylus",
    "other",
    dict(w=two(11.4, "over the two side ribs", 0.3), d=two(10.0, tol=0.3), h=two(12.4, "from the needle at 111.0 to 123.4", 0.3)),
    dims=dict(
        front_plate_w=two(9.9, tol=0.1),
        front_plate_h=two(6.96, "from 115.44 to 122.40", 0.1),
        front_v=two(67.9, "front face from the end of the tube", 0.1),
        block_low_z=two(112.87, tol=0.1),
        needle_z=two(111.0, "needle on the middle line", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="tip of the needle, 111.0 above the desk; the point is the middle between the two screws",
        solids=[
            dict(pts=[[2.1, 2.6], [11.0, 1.87], [11.12, 11.3], [2.1, 12.3]], d=10.9, at=[-0.25, 0, 0], turn=90),
            dict(box=[7.4, 8.4, 6], at=[-0.25, 5.0, 8.8], cut=True),
            dict(box=[7.4, 8.4, 0.3], at=[-0.25, 5.0, 8.7], colour="#0b0b0b"),
            dict(box=[9.9, 1.1, 6.96], r=0.3, bevel=0.2, at=[-0.3, 11.5, 4.44]),
        ]
        + [dict(box=[0.55, 4.86, 1.0], at=[x, 4.55, 1.6]) for x in (5.4, -5.9)]
        + [
            dict(path=[[-0.3, 4.6, 2.3], [-0.3, 9.2, 0.45]], dia=0.5, colour="#c8c8ca", metal=True),
            dict(rz=[[0, 0], [0.25, 0.5], [0, 0.5]], at=[-0.3, 9.3, 0], colour="#303033"),
        ],
        c="photo",
        src="FRONT+HERO",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#b9b0a7",
    finish="satin light grey-beige",
    detail=[
        "A light block pushed onto the front of the cartridge, with a flat plate on its face, an open top in which the black body shows, and a low rib on each side.",
        "The side view of the manual also draws a guard over the needle; no picture shows it.",
    ],
    refs=[
        ("SHELLCU", "light block close up"),
        ("FRONT", "front plate, open top, needle"),
        ("HERO", "side with its rib"),
        ("M11", "side view with the guard"),
    ],
    build=["Block with a slightly rising top, open above.", "Plate 1 mm thick on the front.", "Fine needle holder below."],
    unknown=["needle and its holder"],
)
WIRE = lambda x, z: [
    [x, -20.2, z + 0.95],
    [x, -22.0, z + 1.3],
    [x, -23.4, z + 2.6],
    [x * 0.9, -24.3, 10.0],
    [x * 0.6, -28.0, 13.2],
    [x * 0.4, -36.0, 12.0],
    [x * 0.3, -40.0, 9.5],
]
P.part(
    "lead_wires",
    "Four lead wires with clips",
    "cable",
    dict(dia=photo(1.2, "HERO", "blue wire", 0.2), h=s11(12.0, "from the lower clips up into the hood", 1)),
    dims=dict(clip_dia=s11(2.2, tol=0.2), clip_len=s11(8.4, tol=0.5), clip_z_low=s11(117.6), clip_z_high=s11(121.7)),
    profile=dict(
        kind="solids",
        base="as the cartridge",
        solids=[
            q
            for a, b, c in ((-2.5, 6.7, "#e8e8e8"), (2.5, 6.7, "#c0252b"), (-2.5, 2.6, "#2b8a3e"), (2.5, 2.6, "#2356a8"))
            for q in (
                dict(path=[[a, -12.4, b], [a, -20.4, b + 0.95]], dia=2.2, colour="#c9a24a", metal=True),
                dict(path=WIRE(a, b), dia=1.2, colour=c),
            )
        ],
        c="drw",
        src="M11+HERO",
        tol=0.8,
    ),
    look=dict(type="cable"),
    material="wire, gilt clips",
    colour="#c0252b",
    finish="red, white, green and blue",
    detail=["Gilt clips on the four pins, the wires go up into the hood and to the plug."],
    refs=[
        ("HERO", "clips and the blue wire at the lower right"),
        ("FRONT", "red, green and white through the slot"),
        ("M11", "clips and wires from the right"),
    ],
    build=["Four clips 2.2 mm thick on the pins.", "Four thin wires from the clips into the hood."],
    unknown=["which colour sits on which of the other three pins"],
)

# ---- weight --------------------------------------------------------------------------------------------------------------
P.part(
    "rear_shaft",
    "Weight shaft",
    "other",
    dict(dia=t8(8.8), h=t8(43.0, "length behind the arm body")),
    dims=dict(line_w=t8(0.6, "black line along the top")),
    profile=dict(
        kind="revolve",
        base="rear end of the arm body; runs to the rear",
        rz=[[0, 0], [4.4, 0], [4.4, 20.0], [4.05, 20.2], [4.05, 41.2], [3.6, 42.7], [0, 42.7]],
        c="drw",
        src="M8",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="steel",
    colour="#cfcfd1",
    finish="polished, black line along the top",
    refs=[("M8", "outline and centre line"), ("WTOP", "bright shaft"), ("M11", "end behind the weight")],
    build=["Revolve the profile and lay it along the arm."],
)
RIB = lambda r, z0, z1: [[r - 0.35, z0], [r, z0 + 0.3], [r, z1 - 0.3], [r - 0.35, z1]]
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "dial",
    dict(dia=t8(30.9), h=t8(9.0, "length along the arm")),
    dims=dict(cone_dia_front=t8(10.6), cone_dia_rear=t8(29.3), knurl_from=t8(4.0), knurl_to=t8(8.5)),
    profile=dict(
        kind="revolve",
        base="front end; runs to the rear",
        rz=[[0, 0], [5.3, 0], [14.65, 3.51], [15.45, 4.0], [15.45, 8.5], [14.4, 9.0], [0, 9.0]],
        c="drw",
        src="M8",
        tol=0.2,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="plastic",
    colour="#101011",
    finish="satin black, light printing on the cone, knurled edge",
    printed=["0", "0.5", "1", "1.5", "2", "2.5", "3", "3.5", "a mark every 0.1"],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None),
    refs=[("M8", "outline"), ("HERO", "scale on the cone"), ("FRONT", "scale and knurl"), ("M10", "how it is set")],
    build=[
        "Revolve the profile, fine knurl on the edge.",
        "Print the scale on the cone: 0 on top, 0.5 every 45 degrees clockwise seen from the front.",
    ],
)
P.part(
    "counterweight",
    "Balance weight",
    "other",
    dict(dia=t8(29.7), h=t8(19.55, "length along the arm")),
    dims=dict(
        knurl_from=t8(10.6),
        knurl_mid=t8(14.1),
        knurl_to=t8(17.6),
        hole_dia=t8(10.05),
        end_dish_dia=t8(22.4),
        side_screw_dia=s11(4.0),
    ),
    profile=dict(
        kind="revolve",
        base="front end; runs to the rear",
        rz=[
            [0, 0],
            [14.85, 0],
            [14.85, 10.4],
            [14.5, 10.6],
            [15.1, 10.8],
            [15.1, 13.8],
            [14.6, 14.1],
            [15.1, 14.4],
            [15.1, 17.4],
            [14.5, 17.6],
            [14.85, 17.8],
            [14.85, 18.35],
            [13.65, 19.55],
            [11.2, 19.55],
            [10.9, 17.5],
            [0, 17.5],
        ],
        c="drw",
        src="M8+M11",
        tol=0.2,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#c6c6c8",
    finish="polished; two black knurled bands near the rear",
    detail=[
        "Two bands of coarse knurling, black, side by side.",
        "A slotted screw sits in the right side.",
        "The rear end is dished.",
    ],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None, travel_mm=est(10, "moves on its thread", 4)),
    refs=[
        ("M8", "outline and both bands"),
        ("HERO", "chrome body, black bands, side screw"),
        ("M11", "side screw"),
        ("M7", "loose weight"),
    ],
    build=["Revolve the profile, knurl both bands (about 44 teeth) and paint them black."],
)
P.part(
    "weight_band",
    "Knurled band of the weight",
    "ring",
    dict(dia=t8(30.2, tol=0.3), h=t8(7.0, "both bands")),
    dims=dict(teeth=photo(44, "HERO", "counted on the visible half", 4)),
    profile=dict(
        kind="solids",
        base="front edge of the first band; runs to the rear",
        solids=[
            dict(
                xy=[
                    [
                        round(r * math.cos(math.radians(a + 360 * k / 44)), 3),
                        round(r * math.sin(math.radians(a + 360 * k / 44)), 3),
                    ]
                    for k in range(44)
                    for r, a in ((15.1, -2.6), (15.35, -1.6), (15.35, 1.6), (15.1, 2.6))
                ],
                h=3.2,
                at=[0, 0, b],
            )
            for b in (0.1, 3.7)
        ],
        c="photo",
        src="HERO+WTOP",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="painted metal",
    colour="#141415",
    finish="black",
    refs=[("WTOP", "two rows of teeth"), ("HERO", "at an angle")],
    build=["Two toothed bands painted black."],
)

# ---- arm rest, clamp, lifter ---------------------------------------------------------------------------------------------
REST = [
    [-11.9, 7.8],
    [-11.6, 8.6],
    [-10.9, 9.0],
    [-4.5, 9.0],
    [-3.3, 8.3],
    [-1.5, 7.98],
    [0.3, 8.3],
    [1.5, 9.0],
    [2.6, 10.4],
    [3.3, 12.2],
    [3.5, 13.6],
    [3.5, 24.7],
    [3.75, 25.4],
    [4.3, 25.9],
    [4.9, 26.0],
    [5.5, 25.85],
    [6.05, 25.3],
    [6.3, 24.6],
    [6.3, 8.2],
    [5.95, 7.0],
    [4.85, 4.1],
    [3.7, 1.5],
    [3.2, 0],
    [-3.1, 0],
    [-3.75, 2.65],
    [-4.4, 4.9],
    [-5.7, 5.7],
    [-8.4, 6.25],
    [-10.75, 6.65],
    [-11.6, 7.0],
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
    [-10.4, 0],
    [-10.4, 31.0],
    [-9.6, 35.4],
    [-7.4, 39.2],
    [-4.0, 41.4],
    [0, 41.8],
    [4.0, 41.0],
    [7.0, 37.8],
    [9.0, 31.0],
    [9.9, 20.0],
    [9.9, 0],
]
P.part(
    "rest_housing",
    "Arm rest housing",
    "other",
    dict(w=t8(20.3), d=t8(41.8), h=r9(7.6, "from 100.09 to 107.69")),
    dims=dict(boss_dia=t8(9.0), boss_h=r9(2.0)),
    profile=dict(
        kind="solids",
        base="100.09 above the desk; the point is x 378.0, y 111.0",
        solids=[dict(xy=NOSE, h=7.6), dict(cyl=[9.0, 2.0], at=[0.7, 34.3, 7.6], bevel=0.3)],
        c="drw",
        src="M8+M9",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    refs=[("M8", "outline"), ("HERO", "nose with the clamp on it"), ("FRONT", "from the front")],
    build=["Rounded nose that carries rest, clamp and lifter."],
)
P.part(
    "rest_post",
    "Post of the arm rest",
    "other",
    dict(dia=s11(5.0), h=s11(23.5, "from 87.5 up through the housing to the rest at 111.0")),
    look=dict(type="other"),
    material="steel",
    colour="#c9c9cb",
    finish="polished",
    refs=[("M11", "post"), ("FRONT", "bright pin below the housing"), ("HERO", "the same")],
    build=["Plain pin from the scale plate through the housing; a bright sliver shows between the round boss and the rest."],
)
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(
        w=two(18.2, "from the tip of the left arm to the outside of the prong", 0.3),
        d=s11(7.0, "prong and stem, from y 140.15 to 147.0", 0.2),
        h=s11(26.0, "from 111.0 to 137.0; 136.7 in the pictures", 0.3),
    ),
    dims=dict(
        prong_w=two(2.8, "the plan gives 3.05", 0.2),
        prong_top_z=s11(137.0),
        left_arm_top_z=two(120.0, "corner in both pictures", 0.2),
        left_arm_h=two(2.7, tol=0.3),
        saddle_dia=t8(9.5, "the tube lies in it"),
        stem_w_bottom=two(6.3, tol=0.6),
        stem_h=s11(8.0, "from 111.0 to the tube", 0.5),
        turned_deg=two(8.5, "counterclockwise seen from above; 10.4 in the plan", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="111.0 above the desk; the point is x 377.0, y 144.6; pull the front outline 7.0 deep",
        solids=[dict(pts=REST, d=7.0, at=[0, -0.4, 0], round=0.3)],
        c="photo",
        src="HERO+FRONT",
        tol=0.4,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#1c1c1d",
    finish="satin black",
    detail=[
        "One piece: a short flat arm on the left, a shallow saddle for the tube, a tall thin prong on the right with a rounded top.",
        "Below the saddle it narrows to a stem on the round boss of the housing.",
    ],
    refs=[
        ("HERO", "prong, left arm and the tapered stem"),
        ("FRONT", "left arm from the front, prong"),
        ("WTOP", "from above"),
        ("M8", "plan"),
        ("M11", "outline from the side"),
    ],
    build=["Pull the front outline 7 mm deep, round the edges .3 mm.", "The prong stands right against the tube."],
)
P.part(
    "arm_clamp",
    "Arm clamp",
    "other",
    dict(
        w=two(18.0, "from the tip of the tab to the right side", 0.3),
        d=t8(2.05, "thickness along the tube"),
        h=two(14.5, "from 118.2 to the tip of the tab at 132.7", 0.4),
    ),
    dims=dict(
        over_tube=two(2.3, "thickness above the tube", 0.2),
        top_z=two(130.7, "130.85 in the side view", 0.15),
        tab_tip_z=two(132.7, tol=0.2),
        behind_rest=t8(0.1, "it lies against the rear side of the prong", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="the middle of the tube in the rest: x 375.4, y 144.9 (the plate starts 3.3 behind it)",
        solids=[dict(pts=CLAMP, d=2.05, at=[0, 0, 0], round=0.3)],
        c="photo",
        src="HERO+FRONT",
        tol=0.4,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    motion=dict(kind="swing", axis="along the arm", range_deg=est(100, "swings off the tube to the right", 30)),
    refs=[
        ("HERO", "hook over the tube, round hub behind the prong"),
        ("FRONT", "hook with its tab"),
        ("M8", "plan"),
        ("M11", "hub from the side"),
    ],
    build=[
        "Flat hook 2 mm thick behind the rest: over the tube, a tab that points up on the left, a round hub behind the prong."
    ],
    unknown=["the hinge pin behind the prong"],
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
    dict(w=t8(45.0, "from x 341.4 to 386.6", 0.5), d=t8(26.5, tol=0.6), h=r9(7.0, "from 107.7 to 114.69")),
    dims=dict(
        radius=t8(38.0),
        band_w=t8(4.2, "from 35.9 to 40.1 round the pivot; 36.2 to 40.5 in the pictures", 0.3),
        ridge_w=t8(2.2),
        band_top_z=two(112.9, "right end; 113.1 in the side view", 0.3),
        ridge_top_z=r9(114.69),
        end_right_deg=two(166.4, "degrees from the rear edge, clockwise", 1),
        end_left_deg=t8(249.5, tol=1),
    ),
    profile=dict(
        kind="solids",
        base="107.7 above the desk; the point is the pivot",
        solids=[
            dict(xy=ARC(38.0, 2.1, 169.5, 246.4), h=5.3),
            dict(xy=ARC(38.0, 1.1, 178.0, 246.4), h=7.0, colour="#2f2f31"),
            dict(cyl=[5.3, 6.8], at=[-23.0, 23.1, -4.0]),
            dict(xy=[[-25.6, 21.0], [-21.0, 20.2], [-9.0, 31.0], [-9.0, 36.5], [-14.0, 35.5]], h=3.0, at=[0, 0, -2.5]),
        ],
        c="drw",
        src="M8+M9",
        tol=0.5,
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
        ("HERO", "round right end beside the rest, ridge on the left"),
        ("WTOP", "curved bar"),
        ("FRONT", "band with its ridge"),
        ("M9", "heights"),
        ("M8", "named elevation"),
    ],
    build=["Curved band with a narrow ridge on top, one post below."],
    unknown=["where the ridge ends under the tube"],
)
P.part(
    "lifter_block",
    "Block with the lifter screw",
    "other",
    dict(
        w=est(12.4, "the left side is hidden under the tube", 3),
        d=s11(8.85, "from y 120.45 to 129.3"),
        h=s11(2.95, "from 107.7 to 110.65"),
    ),
    dims=dict(
        screw_hole_dia=two(4.9, "dark ring round the screw", 0.4), step_h=s11(1.5, "lower step behind it, from y 112.8 to 120.4")
    ),
    profile=dict(
        kind="solids",
        base="107.7 above the desk; the point is the middle of the screw",
        solids=[
            dict(xy=[[-8.1, -4.35], [3.3, -4.35], [4.0, -1.8], [4.3, 3.5], [4.3, 4.5], [-8.1, 4.5]], h=2.95),
            dict(cyl=[4.9, 3], at=[0, 0, 1.9], cut=True),
            dict(box=[8.0, 7.6, 1.5], at=[-4.1, -8.2, 0]),
        ],
        c="photo",
        src="HERO+M11",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    refs=[("HERO", "block with the screw beside the prong"), ("M11", "heights and depth")],
    build=["Small flat block on the housing with a seat for the screw."],
    unknown=["how far it goes to the left under the tube"],
)
P.part(
    "lifter_screw",
    "Lifter height screw",
    "screw",
    dict(dia=two(3.75, "seen in one picture, height from the side view", 0.3), h=est(1.4, "usual pan head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#8d8d8f",
    finish="bright",
    refs=[("HERO", "cross-head screw in its round seat"), ("M10", "lifter height")],
    build=["Pan head with a cross recess, sunk a little into the block."],
    unknown=["thread"],
)
P.part(
    "lifter_lever",
    "Arm lifter lever",
    "switch",
    dict(dia=t8(5.5, "thick end of the handle", 0.3), h=s11(20.4, "from 101.5 to 121.9")),
    dims=dict(
        handle_len=s11(20.0, tol=0.5),
        tip_dia=s11(3.0),
        tip_z=s11(120.45, "middle of the round tip; 120.0 in the pictures", 0.4),
        rod_dia=s11(2.4),
    ),
    profile=dict(
        kind="solids",
        base="101.54 above the desk; the point is the middle of the slot",
        solids=[
            dict(path=[[0.1, 3.6, -1.5], [0.15, 4.6, 1.55], [0.3, 6.0, 3.8], [0.45, 7.4, 5.2], [0.7, 10.8, 7.8]], dia=2.4),
            dict(
                rz=[[0, 0], [2.25, 0], [2.75, 3.44], [1.5, 18.55], [1.3, 19.3], [0.75, 19.85], [0, 20.05]],
                at=[0.7, 10.55, 7.66],
                axis=[2.1, 14.6, 11.25],
            ),
        ],
        c="drw",
        src="M11+M8",
        tol=0.4,
    ),
    look=dict(type="cue_lever"),
    material="plastic handle on a bent rod",
    colour="#141415",
    finish="satin black",
    motion=dict(kind="swing", axis="x", range_deg=est(50, "from arm down to arm up", 15), positions=["up", "down"]),
    refs=[("M11", "outline: rod, thick end, round tip"), ("M8", "plan"), ("WTOP", "from above"), ("HERO", "in its slot")],
    build=["Bent rod out of the slot, on it a handle that is thickest near the rod and runs out to a small round tip."],
)
P.part(
    "base_cover",
    "Cover plate beside the lever",
    "other",
    dict(w=t8(29.0, tol=0.4), d=t8(22.3), h=r9(1.55, "from 101.54 to 103.09")),
    dims=dict(
        outer_dia=t8(79.1, "glint of the edge at 39.6 in the picture"), slot_w=t8(3.02), slot_y0=t8(113.2), slot_y1=t8(127.0)
    ),
    profile=dict(
        kind="solids",
        base="101.54 above the desk; the point is the pivot",
        solids=[
            dict(
                rz=[[0, 0], [36.0, 0], [36.0, -1.5], [39.55, -1.5], [39.55, 1.05], [39.4, 1.4], [39.05, 1.55], [0, 1.55]],
                within=dict(box=[35.0, 43.8, 6], at=[27.5, 38.1, -2]),
            ),
            dict(box=[3.02, 13.8, 6], at=[17.96, 25.1, -2], cut=True),
        ]
        + [
            dict(xy=q, h=0.5, at=[0, 0, 1.55])
            for q in (
                [[21.1, 19.2], [23.2, 19.2], [22.15, 21.75]],
                [[21.05, 22.7], [23.2, 22.7], [23.2, 23.3], [21.05, 23.3]],
                [[21.1, 26.2], [23.2, 26.2], [22.15, 28.7]],
                [[21.05, 28.65], [23.2, 28.65], [23.2, 29.25], [21.05, 29.25]],
            )
        ],
        c="drw",
        src="M8+M9",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    refs=[("HERO", "raised plate with the lever slot"), ("M9", "height"), ("WTOP", "from above")],
    detail=[
        "Two raised marks right of the slot, .5 mm high: an arrow head with a gap to its bar means arm up, an arrow head that touches its bar means arm down."
    ],
    build=[
        "Segment of a disc with the lever slot, the two raised marks beside it.",
        "Its round side is flush with the arm base disc and goes down over it to 100.0; only that edge is rounded, .5 mm.",
    ],
)

# ---- dust cover (supplied; off in most pictures) -------------------------------------------------------------------------
lid = lambda v, how="cover fitted through the solved camera of the open picture, centred on the case", tol=2.0: photo(
    v, "OPEN", how, tol
)
P.part(
    "dust_cover",
    "Dust cover",
    "other",
    dict(w=lid(439.1), d=lid(344.9), h=lid(67.3)),
    dims=dict(
        top_inset=lid(5.3, "the walls lean in toward the top", 1.0),
        wall=lid(3.0, tol=0.8),
        lip_w=photo(2.0, "OPEN", "thicker rim round the opening", 0.7),
        lip_h=photo(6.0, "OPEN", "thicker rim round the opening", 1.0),
        closed_rim_z=lid(91.7, "published height 159 less the height of the cover"),
        hinge_axis_y=lid(-6.4, "turning point that carries it from the open to the closed place", 3),
        hinge_axis_z=lid(83.0, "turning point that carries it from the open to the closed place", 3),
        open_angle_deg=lid(99.6, tol=1.0),
    ),
    profile=dict(
        kind="solids",
        base="its rim, closed",
        solids=[
            dict(inset=[[2.0, 0], [2.0, 0.01]], w=439.1, d=344.9, r=5),
            dict(inset=[[0, 0], [0, 6.0], [2.0, 6.0], [5.0, 65.3], [7.2, 67.3]], w=439.1, d=344.9, r=6),
            dict(inset=[[3.6, -1], [3.6, 6], [7.9, 64.3]], w=439.1, d=344.9, r=3, cut=True),
        ],
        c="photo",
        src="OPEN",
        tol=2,
    ),
    look=dict(type="other"),
    material="clear acrylic, smoke tint",
    colour="#8a8a96",
    finish="clear, slightly grey",
    detail=[
        "A clear box with a thicker rim; two moulded pockets at the rear take the hinge arms.",
        "Two soft pads at the front corners, two black stops inside at the rear: a record sleeve can stand in the open cover.",
    ],
    motion=dict(kind="swing", axis="x", range_deg=lid(99.6, tol=1.0)),
    refs=[
        ("OPEN", "open, from the left"),
        ("OPENF", "open, from the front"),
        ("LIDCU", "close up"),
        ("M7", "how the hinges go in"),
    ],
    build=["Hollow box, 3 mm walls that lean in.", "Leave it off for the normal view; placed closed here."],
    unknown=["exact size: no drawing shows it"],
)
P.part(
    "cover_hinge",
    "Hinge of the dust cover",
    "hinge",
    dict(
        w=photo(46.0, "OPEN", "plate in the pocket of the cover", 3),
        d=est(24.0, "arm down into the holder", 6),
        h=photo(16.0, "OPEN", "barrel", 2),
    ),
    dims=dict(barrel_dia=photo(15.5, "OPEN", "round barrel", 1.5), barrel_len=photo(24.0, "OPEN", "round barrel", 2)),
    profile=dict(
        kind="solids",
        base="hinge axis",
        solids=[
            dict(cyl=[15.5, 24], at=[-12, 0, 0], axis=[1, 0, 0]),
            dict(box=[15.0, 5.0, 30.0], at=[0, -4.0, -34.0]),
            dict(box=[46.0, 14.0, 3.0], r=1, at=[0, 12.0, 6.5]),
            dict(box=[24.0, 10.0, 4.0], at=[0, 5.0, 5.0]),
        ],
        c="photo",
        src="OPEN",
        tol=3,
    ),
    look=dict(type="hinge"),
    material="plastic",
    colour="#0f0f10",
    finish="satin black",
    refs=[("OPEN", "both hinges"), ("LIDCU", "close up"), ("M7", "pushed into the holder")],
    build=["Round barrel with an arm down into the holder and a plate into the cover."],
    unknown=["hidden parts"],
)
P.part(
    "cover_pad",
    "Soft pad of the dust cover",
    "foot",
    dict(
        w=photo(5.0, "OPEN", "pad on the side wall", 1),
        d=photo(8.0, "OPEN", "pad on the side wall", 1),
        h=est(8.0, "it stands 4 mm below the rim", 2),
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    refs=[("OPEN", "at both front corners"), ("OPENF", "the same")],
    build=["Small clip over the rim; the cover rests on it."],
)
P.part(
    "sleeve_stop",
    "Stop for a record sleeve",
    "other",
    dict(
        w=photo(27.0, "OPEN", "black wedge", 3),
        d=photo(10.0, "OPEN", "black wedge", 2),
        h=est(9.0, "seen from the front only", 3),
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#141415",
    finish="satin black",
    refs=[("OPEN", "two wedges near the hinges"), ("OPENF", "the same from the front")],
    build=["Low wedge with sloped ends on the inside of the rear wall."],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
MX, MY = 225.0, 176.0
P.place("case", "body", MX, MY, r9(39.5))
P.place("top_cover", "cover", MX, MY, H - 2.0)
P.place("lower_chassis", "lower", MX, MY, r9(12.0), parent="body")
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot_pad", f"foot_{n}.pad", a, b, r9(0.0), parent=f"foot_{n}")
    P.place("foot", f"foot_{n}", a, b, r9(1.5), parent="lower")
    P.place("foot_neck", f"foot_{n}.neck", a, b, r9(13.7), parent=f"foot_{n}")
for n, a in (("l", 85.0), ("r", 365.0)):
    P.place("hinge_holder", f"hinge_{n}", r9(a), 0, r9(65.0), face="rear", parent="body")
    for i, (q, w) in enumerate(((-16.5, 56.0), (16.5, 56.0), (-16.5, 68.4), (16.5, 68.4))):
        P.place("hinge_screw", f"hinge_{n}.screw_{i + 1}", r9(a + q), t8(-5.6, tol=0.4), r9(w), face="rear", parent=f"hinge_{n}")
P.place("rear_panel", "rear.panel", r9(302.5), est(1.2, "sunk a little into the wall", 0.3), r9(63.5), face="rear", parent="body")
P.put(
    "phono_switch",
    "rear.phono_line",
    (r9(314.5), r9(60.25)),
    "rear",
    "PHONO/LINE switch",
    face="rear",
    label="PHONO/LINE",
    face_y=1.2,
    manual_ref="rear",
)
P.put("usb_b", "rear.usb", (r9(290.5), r9(61.8)), "rear", "USB", face="rear", label="USB", face_y=1.2)
P.place("panel_screw", "rear.panel_screw", r9(280.75), est(-0.4, "on the sheet", 0.3), r9(61.5), face="rear")
P.put("ac_inlet", "rear.ac_in", (r9(102.0), r9(24.0)), "rear", "Power inlet", face="rear", face_y=36.6, manual_ref="rear")
P.place(
    "audio_cable",
    "audio_cable",
    photo(268.0, "WREAR", "where it leaves the tray", 2),
    est(90.0, "depth not visible", 60),
    0,
    parent="lower",
)

# ---- placement: deck -----------------------------------------------------------------------------------------------------
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=88.0,
    rim=dict(
        bottom_r=166.0,
        bottom_h=1.0,
        lip_r=164.53,
        cone_bottom_h=3.05,
        cone_top_r=150.32,
        cone_top_h=10.79,
        chamfer_top_r=147.46,
        top_h=12.9,
    ),
    strobe=dict(
        rows=[
            dict(r_top_view=r, count=n, dot_mm=b, first_deg=ph, reads=t)
            for (r, n, ph, b, _), t in zip(ROWS, ("33 at 50 Hz", "45 at 50 Hz", "33 at 60 Hz", "45 at 60 Hz"))
        ],
        rise_mm=0.4,
        lit="red beside the power knob",
    ),
    slipmat=dict(dia=295.0, top_h=14.5, thickness=1.6, ring_r=142.1, ring_w=1.0, color="#1c1c1d"),
    manual_ref="platter",
)
P.place("slip_mat", "deck.slip_mat", CX, CY, r9(99.9), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=101.5)
PWX, PWY = t8(26.4), t8(280.1)
P.put(
    "power_sleeve",
    "deck.power",
    (PWX, PWY),
    "deck",
    "POWER knob",
    face_dia=23.0,
    cap_dia=25.0,
    legend="OFF to ON arc and POWER on the knob",
    manual_ref="power",
)
P.place("power_cap", "deck.power.cap", PWX, PWY, H, parent="deck.power")
P.put(
    "strobe_window",
    "deck.strobe_light",
    (PWX, PWY),
    "deck",
    "Strobe light",
    arc=dict(centre=[26.4, 280.1], r=15.0, from_deg=-61, to_deg=29.5),
    manual_ref="strobe",
)
SX, SY = t8(27.7), t8(322.7)
P.place("start_ring", "deck.start_ring", SX, SY, H - 1.5)
P.put(
    "start_cap",
    "deck.start_stop",
    (SX, SY),
    "deck",
    "START/STOP",
    cap_text="START/ STOP",
    hole_dia=31.4,
    bezel_dia=35.8,
    manual_ref="start/stop",
)
P.place("key_frame", "deck.key_frame", t8(84.5), t8(336.0), H - 1.4)
for n, a in ((33, 72.6), (45, 96.4)):
    P.put(
        "speed_key",
        f"deck.speed_{n}",
        (t8(a), t8(336.0)),
        "deck",
        f"Speed {n}",
        legend=str(n),
        light_color="#ff1a4d",
        group_label="78",
        manual_ref="speed",
    )
P.place("light_pod", "deck.light_pod", t8(266.0), t8(334.0), H - 2.0)
P.put(
    "stylus_light",
    "deck.stylus_light",
    (t8(259.0), t8(334.0)),
    "deck",
    "Stylus light",
    raised=True,
    h_up=28.7,
    manual_ref="stylus light",
)
P.put(
    "light_switch", "deck.stylus_light_switch", (t8(273.0), t8(334.0)), "deck", "Stylus light switch", manual_ref="stylus light"
)
P.put("headshell_stand", "deck.headshell_stand", (t8(316.3), t8(27.5)), "deck", "Headshell stand", manual_ref="headshell stand")
P.place("ep_seat", "deck.ep_seat", t8(36.0), t8(36.0), H - 6.5)
P.put(
    "ep_adaptor",
    "deck.ep_adaptor",
    (t8(36.0), t8(36.0)),
    "deck",
    "EP record adapter",
    z_base=H - 5.8,
    h=0.2,
    manual_ref="EP adapter",
)
P.place("tempo_plate", "pitch.plate", t8(412.75), t8(244.0), H - 2.8)
P.put(
    "tempo_cap",
    "pitch.fader",
    (t8(412.75), t8(244.0)),
    "pitch",
    "TEMPO slider",
    label="TEMPO",
    slot=dict(x=412.75, y0=189.0, y1=299.0, w=2.5),
    travel_mm=100.0,
    range="+-8 %",
    orientation="vertical",
    manual_ref="tempo",
)
P.put(
    "zero_light",
    "pitch.zero_light",
    (photo(395.53, "TOP", "yellow-green bar", 0.2), photo(244.0, "TOP", "yellow-green bar", 0.2)),
    "pitch",
    "Zero light",
    light_color="#d8ff2a",
)

# ---- placement: tonearm --------------------------------------------------------------------------------------------------
on = lambda q, i, x, y, zz, **k: P.place(q, i, t8(round(x, 3)), t8(round(y, 3)), r9(zz), **k)
on("scale_plate", "tonearm.scale_plate", PX, PY, 87.5)
on("height_ring", "tonearm.height_ring.ring", PX, PY, 89.2)
on("arm_base", "tonearm.base", PX, PY, 100.0, parent="tonearm.height_ring.ring")
on("turret", "tonearm.turret", PX, PY, 101.54, parent="tonearm.base")
on("height_lock", "tonearm.height_lock.knob", 395.9, 78.0, 101.54, parent="tonearm.base")
on("antiskate_housing", "tonearm.anti_skating.housing", 417.99, 101.22, 101.5, parent="tonearm.base")
on("antiskate_dial", "tonearm.anti_skating.dial", 417.99, 101.22, 109.7, parent="tonearm.anti_skating.housing")
on("arm_bracket", "tonearm.bracket", PX, PY, 101.5, rot=round(YAW, 2), parent="tonearm.turret")
on("gimbal", "tonearm.gimbal", PX, PY, 112.0, rot=round(YAW, 2), parent="tonearm.bracket")
on("pivot_screw", "tonearm.pivot_screw_top", PX, PY, 143.04, rot=30, parent="tonearm.bracket", face="top")
on(
    "pivot_screw",
    "tonearm.pivot_screw_side",
    float(PX) + 17.6 * U[0],
    float(PY) + 17.6 * U[1],
    123.73,
    axis=U,
    rot=40,
    parent="tonearm.gimbal",
)
x, y = arm(-21.07, -0.19)
on("arm_body", "tonearm.body", x, y, 123.73, axis=V, parent="tonearm.gimbal")
on("arm_tube", "tonearm.tube", PX, PY, 123.73, parent="tonearm.body")
on("rear_shaft", "tonearm.rear_shaft", x, y, 123.73, axis=[-q for q in V], parent="tonearm.body")
x, y = arm(-28.67, -0.19)
on("pressure_ring", "tonearm.pressure_ring", x, y, 123.73, axis=[-q for q in V], parent="tonearm.counterweight")
x, y = arm(-38.12, -0.19)
on("counterweight", "tonearm.counterweight", x, y, 123.73, axis=[-q for q in V], parent="tonearm.rear_shaft")
x, y = arm(-48.67, -0.19)
on("weight_band", "tonearm.weight_band", x, y, 123.73, axis=[-q for q in V], parent="tonearm.counterweight")
on("locking_nut", "tonearm.locking_nut.nut", *END, 123.73, axis=HS, parent="tonearm.tube")
on("headshell", "tonearm.headshell.shell", *END, 127.73, rot=round(SHELL, 2), parent="tonearm.locking_nut.nut")
for n, u in (("l", -6.35), ("r", 6.35)):
    on(
        "shell_screw",
        f"tonearm.shell_screw_{n}",
        *hs(u, 55.88),
        113.7,
        rot=round(SHELL + (35 if n == "l" else -20), 1),
        parent="tonearm.headshell.shell",
        face="top",
    )
on("cartridge", "tonearm.cartridge", *hs(0, 55.88), 115.0, rot=round(SHELL, 2), parent="tonearm.headshell.shell")
on("stylus", "tonearm.stylus", *hs(0, 55.88), 111.0, rot=round(SHELL, 2), parent="tonearm.cartridge")
on("lead_wires", "tonearm.lead_wires", *hs(0, 55.88), 115.0, rot=round(SHELL, 2), parent="tonearm.cartridge")
on("rest_housing", "tonearm.rest_housing", 378.0, 111.0, 100.09, parent="tonearm.base")
on("rest_post", "tonearm.rest_post", 378.7, 145.3, 87.5, parent="tonearm.rest_housing")
on("arm_rest", "tonearm.arm_rest.rest", 377.0, 144.6, 111.0, rot=-8.5, parent="tonearm.rest_housing")
on("arm_clamp", "tonearm.arm_clamp.strap", 374.82, 140.5, 123.73, rot=-8.5, parent="tonearm.arm_rest.rest")
on("lifter_bar", "tonearm.arm_lifter.bar", PX, PY, 107.7, parent="tonearm.base")
on("lifter_block", "tonearm.arm_lifter.block", 378.1, 124.8, 107.7, parent="tonearm.rest_housing")
P.place(
    "lifter_screw",
    "tonearm.lifter_screw",
    two(378.1, tol=0.4),
    two(124.8, tol=0.4),
    two(108.8, "its top lies at 110.2", 0.4),
    parent="tonearm.arm_lifter.block",
    face="top",
)
on("lifter_lever", "tonearm.lifter_lever.lever", 395.96, 120.1, 101.54, parent="tonearm.base")
on("base_cover", "tonearm.base_cover", PX, PY, 101.54, parent="tonearm.base")

# ---- tonearm as the studio reads it --------------------------------------------------------------------------------------
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="M8", **k)
path = [[round(a + float(PX), 1), round(b + float(PY), 1)] for a, b, _ in TUBE]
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
    h=57.6,
    tonearm=dict(
        kind="S-shaped, gimbal bearing, static balance, detachable headshell",
        pivot=dict(x=378.0, y=95.0),
        effective_length_mm=230.5,
        overhang_mm=16,
        offset_angle_deg=20.8,
        pivot_to_spindle_mm=dict(measured=214.48, published_derived=214.5),
        rest_stylus=dict(x=334.5, y=321.4),
        pivot_to_stylus_line_deg=-10.88,
        headshell_axis_deg=-31.71,
        arm_axis_h_mm=36.73,
        top_h_mm=57.6,
        tube_dia_mm=9.5,
        tube_path_rest_xy=dict(points=[[378.0, 95.0]] + path),
        rear_stub=dict(dir_xy=[0.0821, -0.9966], length_mm=63.8, dia_mm=8.8),
        counterweight=dict(
            centre_behind_pivot_mm=47.9,
            dia_mm=29.7,
            length_mm=19.55,
            end_cap=dict(dish_dia=22.4, hole_dia=10.05),
            pressure_ring=dict(dia_mm=30.9, len_mm=9.0, scale="0 to 3.5 g"),
        ),
        gimbal_yoke=dict(
            len_mm=41.8, w_mm=10.0, bottom_h_mm=14.5, yaw_deg=round(YAW, 1), top_h_mm=56.04, centre_offset_xy=[-14.4, -6.7]
        ),
        turret=dict(dia_mm=37.2, h_mm=23.6),
        base_well=dict(dia_mm=115.0, depth_mm=0, rings_dia_mm=[115.0, 88.0, 79.0, 37.2, 30.0]),
        height_ring=dict(dia_mm=88.0, h_mm=13.0, scale="0 to 6 mm", range_mm=6),
        headshell=dict(
            root_xy=[369.2, 265.1],
            plate_len_mm=52.25,
            plate_w_mm=21.4,
            plate_t_mm=4.0,
            nut_dia_mm=13.0,
            nut_len_mm=14.4,
            finger_lift_len_mm=21,
            color="#a6a6a8",
        ),
        arm_rest=dict(x=377.0, y=144.6, h_mm=50.0),
        arm_lift=dict(x=355.0, y=118.1, dia_mm=5.3, h_mm=27.7),
    ),
)
wx, wy = arm(-47.9)
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    (t8(round(wx, 1)), t8(round(wy, 1))),
    ["tonearm.counterweight", "tonearm.weight_band"],
    dia=29.7,
    h=51.6,
    part_of="tonearm.arm",
)
wx, wy = arm(-34.9)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    (t8(round(wx, 1)), t8(round(wy, 1))),
    ["tonearm.pressure_ring"],
    dia=30.9,
    h=52.2,
    part_of="tonearm.arm",
)
wx, wy = hs(0, 42.0)
G(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    (t8(round(wx, 1)), t8(round(wy, 1))),
    [
        "tonearm.headshell.shell",
        "tonearm.shell_screw_l",
        "tonearm.shell_screw_r",
        "tonearm.cartridge",
        "tonearm.stylus",
        "tonearm.lead_wires",
    ],
    w=21.4,
    d=52.25,
    h=44.7,
    rotation_deg=-31.71,
    part_of="tonearm.arm",
)
wx, wy = hs(0, 6.8)
G(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    (t8(round(wx, 1)), t8(round(wy, 1))),
    ["tonearm.locking_nut.nut"],
    dia=14.0,
    h=43.7,
    part_of="tonearm.arm",
)
G(
    "tonearm.height_ring",
    "Arm height ring",
    "arm_height_ring",
    (PX, PY),
    ["tonearm.height_ring.ring"],
    dia=88.0,
    h=13.0,
    scale="0 to 6 mm",
)
G(
    "tonearm.height_lock",
    "Arm height lock",
    "tonearm_lock",
    (t8(395.9), t8(78.0)),
    ["tonearm.height_lock.knob"],
    dia=8.4,
    h=17.8,
    base_z=14.5,
)
G(
    "tonearm.anti_skating",
    "ANTI-SKATING dial",
    "tonearm_dial",
    (t8(417.99), t8(101.22)),
    ["tonearm.anti_skating.dial", "tonearm.anti_skating.housing"],
    dia=19.0,
    h=27.62,
    base_z=22.7,
    legend="ANTI-SKATING, 0 to 7",
)
G(
    "tonearm.lifter_lever",
    "Lifter lever",
    "cue_lever",
    (t8(395.96), t8(120.1)),
    ["tonearm.lifter_lever.lever", "tonearm.base_cover"],
    tip=dict(x=398.4, y=146.3),
    w=6.0,
    d=30.0,
    h=34.7,
)
G(
    "tonearm.arm_lifter",
    "Arm lifter",
    "arm_lift",
    (t8(355.0), t8(118.1)),
    ["tonearm.arm_lifter.bar", "tonearm.lifter_screw"],
    dia=5.3,
    h=27.7,
    curve_r_mm=37.7,
)
G(
    "tonearm.arm_rest",
    "Arm rest",
    "arm_rest",
    (t8(379.0), t8(145.0)),
    ["tonearm.arm_rest.rest", "tonearm.rest_housing", "tonearm.rest_post"],
    dia=9.0,
    h=50.0,
)
G(
    "tonearm.arm_clamper",
    "Arm clamp",
    "arm_clamp",
    (t8(374.7), t8(140.3)),
    ["tonearm.arm_clamp.strap"],
    w=17.0,
    d=3.2,
    h=43.7,
    part_of="tonearm.arm_rest",
)

# ---- dust cover, closed --------------------------------------------------------------------------------------------------
P.place("dust_cover", "dust_cover", MX, lid(176.0), lid(91.7), shown=False)
for n, a in (("l", 85.0), ("r", 365.0)):
    P.place("cover_hinge", f"dust_cover.hinge_{n}", r9(a), lid(-6.4, tol=3), lid(83.0, tol=3), parent="dust_cover", shown=False)
for n, a in (("l", 7.0), ("r", 443.0)):
    P.place("cover_pad", f"dust_cover.pad_{n}", lid(a, tol=1.5), lid(329.6, tol=3), H, parent="dust_cover", shown=False)
for n, a in (("l", 155.0), ("r", 295.0)):
    P.place(
        "sleeve_stop",
        f"dust_cover.stop_{n}",
        photo(a, "OPENF", "black wedges seen from the front", 4),
        lid(14.0, tol=4),
        est(140.0, "height on the rear wall", 15),
        parent="dust_cover",
        shown=False,
    )

# ---- printing ------------------------------------------------------------------------------------------------------------
GREY = "#b9b9ba"


def say(t, x0, y0, x1, y1, src="TOP", **k):
    P.print("printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(y1 - y0, 2), color=k.pop("color", GREY), **k)


for hz, dy in (("50Hz", 0.0), ("60Hz", 6.0)):
    say(hz, 39.39, 295.24 + dy, 45.43, 297.17 + dy)
    say("33", 51.42, 293.70 + dy, 54.17, 295.63 + dy)
    say("45", 51.34, 296.80 + dy, 54.17, 298.71 + dy)
    P.print("printed_dots", [48.5, 294.2 + dy, 50.44, 298.71 + dy], "TOP", points=[[49.42, 294.72 + dy]], dot_mm=1.03, color=GREY)
    P.print(
        "printed_dots", [48.5, 296.78 + dy, 50.44, 298.71 + dy], "TOP", points=[[49.47, 297.75 + dy]], dot_mm=1.93, color=GREY
    )
    P.print(
        "printed_line",
        [46.33, 294.60 + dy, 47.61, 297.81 + dy],
        "TOP",
        points=[[47.61, 294.75 + dy], [46.48, 294.75 + dy], [46.48, 297.66 + dy], [47.61, 297.66 + dy]],
        line_mm=0.3,
        color=GREY,
    )
say("78", 82.33, 326.61, 86.70, 329.57)
for a, b in ((72.66, 81.07), (96.46, 88.06)):
    P.print(
        "printed_line",
        [min(a, b), 327.87, max(a, b), 331.3],
        "M8",
        points=[[a, 331.3], [a, 328.07], [b, 328.07]],
        line_mm=0.4,
        color=GREY,
    )
P.brand([294.08, 336.9, 339.6, 343.33], "TOP", "maker logo")
say("DIRECT DRIVE TURNTABLE", 353.23, 339.21, 398.74, 341.70)
say("PLX-500", 402.60, 338.18, 422.78, 341.74, note="model name")
P.print(
    "printed_line",
    [401.70, 193.41, 402.0, 294.34],
    "TOP",
    points=[[401.85, 193.41], [401.85, 294.34]],
    line_mm=0.3,
    color=GREY,
    note="scale line",
)
for k in range(9):
    y = round(193.9 + 12.5 * k, 2)
    P.print(
        "printed_line",
        [399.26, round(y - 0.45, 2), 401.96, round(y + 0.45, 2)],
        "TOP",
        points=[[399.26, y], [401.96, y]],
        line_mm=0.95 if k in (0, 4, 8) else 0.75,
        color=GREY,
    )
    if k < 8:
        P.print(
            "printed_line",
            [400.55, round(y + 6.1, 2), 401.96, round(y + 6.4, 2)],
            "TOP",
            points=[[400.55, y + 6.25], [401.96, y + 6.25]],
            line_mm=0.3,
            color=GREY,
        )
    if k != 4:
        say(str(abs(8 - 2 * k)), 396.43, round(y - 1.22, 2), 398.10, round(y + 1.2, 2))
P.print(
    "printed_line",
    [392.83, 193.76, 395.27, 194.06],
    "TOP",
    points=[[392.83, 193.9], [395.27, 193.9]],
    line_mm=0.28,
    color=GREY,
    note="minus",
)
P.print(
    "printed_line",
    [392.83, 292.67, 395.27, 295.11],
    "TOP",
    points=[[392.83, 293.9], [395.27, 293.9]],
    line_mm=0.28,
    color=GREY,
    note="plus",
)
P.print(
    "printed_line",
    [392.83, 292.67, 395.27, 295.11],
    "TOP",
    points=[[394.05, 292.67], [394.05, 295.11]],
    line_mm=0.28,
    color=GREY,
    note="plus",
)
say("TEMPO", 406.97, 308.36, 418.80, 310.93)
# on the keys, the knob, the start button and the mat: level = height above the top face
say("33", 64.2, 334.45, 68.8, 337.55, level=1.95, color="#cfcfd0")
say("45", 88.0, 334.45, 92.5, 337.55, level=1.95, color="#cfcfd0")
say("START/", 22.0, 319.1, 34.2, 321.8, level=3.05, color="#0c0c0c")
say("STOP", 23.4, 323.95, 32.6, 326.6, level=3.05, color="#0c0c0c")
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
PW = (26.4, 280.1)
turned_text("OFF", 9.4, -39, -5, 2.3, 21.75, PW, "TOP")
turned_text("ON", 9.4, 95, 123, 2.3, 21.75, PW, "TOP")
turned_text("POWER", 11.4, 256, 196, 2.3, 21.75, PW, "TOP", reads="from outside")
P.print(
    "printed_line",
    [27.0, 269.7, 37.4, 279.7],
    "TOP",
    points=[
        [round(26.4 + 10.6 * math.sin(math.radians(a)), 2), round(280.1 - 10.6 * math.cos(math.radians(a)), 2)]
        for a in range(3, 88, 6)
    ],
    line_mm=0.35,
    level=21.75,
    color=GREY,
    note="arc with an arrow head at each end, from OFF to ON",
)
P.print(
    "printed_arc",
    [36.4, 32.4, 321.6, 317.6],
    "TOP",
    centre=[179.0, 175.0],
    r_outer=142.7,
    arcs=[dict(a0=0, a1=360, w0=1.2, w1=1.2)],
    level=14.5,
    color="#a9a9aa",
    note="ring on the slip mat",
)
P.brand([61.0, 168.1, 151.1, 180.6], "TOP", "maker logo on the slip mat", level=14.5)
# arm height scale: 0 at the front right, 30 degrees for each millimetre toward the rear left; 5 is hidden under the weight in every picture
rad = lambda r, a, c=(378.0, 95.0): [
    round(c[0] + r * math.sin(math.radians(a)), 2),
    round(c[1] - r * math.cos(math.radians(a)), 2),
]
for k in range(7):
    a = 149.2 - 29.85 * k
    b, e = rad(46.1, a), rad(51.1, a)
    P.print(
        "printed_line",
        [min(b[0], e[0]), min(b[1], e[1]), max(b[0], e[0]) + 0.1, max(b[1], e[1]) + 0.1],
        "WTOP",
        points=[b, e],
        line_mm=0.8,
        level=2.0,
        color=GREY,
    )
    turned_text(str(k), 54.7, round(a + 1.5, 1), round(a - 1.5, 1), 2.5, 1.35, (378.0, 95.0), "WTOP", reads="from outside")
    if k < 6:
        b, e = rad(46.7, a - 14.9), rad(49.1, a - 14.9)
        P.print(
            "printed_line",
            [min(b[0], e[0]), min(b[1], e[1]), max(b[0], e[0]) + 0.1, max(b[1], e[1]) + 0.1],
            "WTOP",
            points=[b, e],
            line_mm=0.8,
            level=2.0,
            color=GREY,
        )
turned_text("mm", 54.7, 328.0, 323.0, 2.5, 1.35, (378.0, 95.0), "TOP", reads="from outside")
turned_text("HEIGHT ADJUST", 54.2, 316.9, 290.9, 2.2, 1.35, (378.0, 95.0), "TOP", reads="from outside")
AK = (417.99, 101.22)
turned_text("ANTI-SKATING", 6.55, -62, 62, 1.7, 27.62, AK, "WTOP")
P.print("printed_dots", [410.2, 100.7, 411.2, 101.7], "WTOP", points=[rad(7.3, 270, AK)], dot_mm=0.85, level=27.62, color=GREY)
for k in range(4, 29):
    a = 270 - 6.43 * k
    b, e = rad(6.25 if k % 4 == 0 else 7.0, a, AK), rad(8.1, a, AK)
    P.print(
        "printed_line",
        [min(b[0], e[0]), min(b[1], e[1]), max(b[0], e[0]) + 0.1, max(b[1], e[1]) + 0.1],
        "WTOP",
        points=[b, e],
        line_mm=0.25,
        level=27.62,
        color=GREY,
    )  # no marks between 0 and 1
for k in range(8):
    turned_text(
        str(k), 5.3, round(270 - 25.7 * k + 6, 1), round(270 - 25.7 * k - 6, 1), 1.5, 27.62, AK, "TOP", reads="upright at 270"
    )  # each figure stands upright when it is turned to the pointer on the left
P.print("printed_text", [304.5, 68.66, 324.3, 71.04], "M9", face="rear", text="PHONO/LINE", size_mm=2.38, color=GREY)
P.print("printed_text", [284.8, 68.66, 291.3, 71.04], "M9", face="rear", text="USB", size_mm=2.38, color=GREY)
P.print("printed_icon", [292.7, 68.66, 296.2, 71.04], "M9", face="rear", icon="computer", color=GREY)

# ---- pictures and cameras ------------------------------------------------------------------------------------------------
P.camera_file("HERO", "work/cam-3.json", "HERO", None)
P.camera_file("FRONT", "work/cam-2.json", "FRONT", None)
P.camera_file("OPEN", "work/cam-8.json", "OPEN", "the arm is on the record and the cover is open here")
P.spare(
    "tempo_cap",
    "418-3565-742",
    "https://www.audiolights.gr/eshop/images/s5250s-1-0520s.jpg",
    "https://www.audiolights.gr/eshop/proionta.php?products_id=10765",
    "the tempo slider under the cap: body, lever and travel",
)
P.gaps = [
    "No picture of the bottom or straight from the right could be opened (the drawings in the manual show the right side; an auction with ten photos, a used listing with five and a review with eight are linked in images.json, their hosts are closed from here): the plan of the lower chassis, its screws, vents and the rating label are estimates.",
    "Depth of the start button ring, the key frame, the headshell stand and the seat of the EP adapter are estimates.",
    "The dust cover has no drawing: it was fitted on one solved picture (+-2 mm) and agrees with the published height.",
    "The length of the fixed audio cable is not published.",
    "The shell weight (accessory) is only named in the manual.",
    "The service manual RRV4664 exists (elektrotanya.com) but the site refuses automatic download; it would show every inside part.",
]
P.brief = dict(
    summary="Direct drive turntable in satin black (also sold in white) with an S-shaped tonearm, a red strobe lamp beside the power knob and a hinged clear cover.",
    start_from='The PLX-1000 build: same maker, same platter with four rows of strobe dots, same kind of tonearm base, headshell stand and rear bay. The numbers here replace all of its sizes. The studio factory builds this packet as it is, with its general tonearm; its shapes for the headshell stand, the arm and the rear trim are chosen by device id in turntable_io.py, arms.py and io_housing.py, so add this id there. Until then validate.py stops at the headshell stand (it looks for the piece "Spare shell sleeve").',
    new_shapes=[
        "Arm bracket and gimbal: a C-shaped yoke with a rounded frame hanging in it (outlines in arm_bracket and gimbal).",
        "Headshell with a sloping hood, two slots, a hook and a blade-shaped finger lift, on it cartridge, stylus, two screws and four coloured lead wires.",
        "Arm height ring with 120 ribs and one white line in a groove, a cut-off scale plate with light specks under it.",
        "Arm rest from one piece with a flat hook as clamp, curved lifter bar with round ends, lever with two raised marks beside its slot.",
        "Power knob: metal sleeve with a red lamp window behind a clear cover, black cap with ribs, printing on a circle.",
        "Tempo slider in a sunk plate, cap with hollow flanks and a white line across the ridge.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above.",
    "The arm turns about the gimbal: the stylus is 230.5 mm from the pivot; at rest it stands 10.9 degrees to the left of straight toward the player.",
    "Turning the height ring lifts base, arm and weight together by up to 6 mm.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
