"""Stanton STR8.150 M2 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("stanton-str8-150-m2", raw=os.environ.get("RAW", "/home/user/raw/stanton-str8-150-m2"), kit=KIT)
src = lambda k, f, t, tol=0.3: P.source(k, f, title=t, tag="photo", tol=tol)
src("HERO", "bonedo_Stanton_STR8_150m2-04.jpg", "Maker picture STR8.150 M2, three-quarter view, 5346 px")
src("REAR", "bonedo_Stanton_m2-05.jpg", "Maker picture STR8.150 M2, straight rear, 5239 px, label STR8150 M2", 0.2)
src("SIDE", "bonedo_Stanton_m2-06.jpg", "Maker picture STR8.150 M2, straight right side, 4319 px", 0.3)
src("FRONT", "bonedo_Stanton_STR8_150M2_10.jpg", "Real STR8.150 M2, high front view", 0.2)
src(
    "LEFT",
    "bonedo_Stanton_ST-STR8_150M2_05.jpg",
    "Both models, high view from the left end; the right one is the STR8.150 M2",
    0.2,
)
src(
    "LEFT2",
    "bonedo_Stanton_ST-STR8_150M2_04.jpg",
    "Both models with records, high view from the left end; the right one is the STR8.150 M2",
    0.2,
)
src("S08", "bonedo_Stanton_STR8_150M2_08.jpg", "Real STR8.150 M2, platter off, contents of the box")
src("S17", "bonedo_Stanton_STR8_150M2_17.jpg", "Real STR8.150 M2, pitch fader", 0.2)
src("S18", "bonedo_Stanton_STR8_150M2_18.jpg", "Real STR8.150 M2, rear panel")
src("S19", "bonedo_Stanton_STR8_150M2_19.jpg", "Real STR8.150 M2, arm base from above")
src("S20", "bonedo_Stanton_STR8_150M2_20.jpg", "Real STR8.150 M2, start and speed buttons", 0.2)
src("S21", "bonedo_Stanton_STR8_150M2_21.jpg", "Real STR8.150 M2, arm on a record and pitch select", 0.2)
src(
    "SHELLU",
    "audiofanzine_stanton-magnetics-str8-150-m2-6628255.jpg",
    "Real STR8.150 M2: underside of the headshell, target light in the hand",
)
src("STOP", "audiofanzine_stanton-magnetics-str8-150-m2-6650356.jpg", "Real STR8.150 M2 from above, no slip mat")
src("N52", "djworx_namm-2017-52.jpg", "STR8.150 M2 from above at NAMM 2017, arm at rest, cartridge fitted")
src("S59", "djworx_namm-2017-59.jpg", "STR8.150 M2: strobe light and start button at NAMM 2017")
SIB = "sister ST.150 M2 (same unit with an S-shaped arm): "
src("HIGH", "bonedo_Stanton_ST150M2_11.jpg", SIB + "real unit, high front view", 0.3)
src("ARMCU", "bonedo_Stanton_ST150M2_15.jpg", SIB + "real unit, arm and pitch corner", 0.3)
src("OPEN", "bonedo_Stanton_ST150M2_10.jpg", SIB + "real unit, platter off, accessories")
src("MOTOR", "bonedo_Stanton_ST150M2_09.jpg", SIB + "real unit, motor under the platter")
src("NAMM", "djtechtools_stanton-str8-150-st-150-turntables-namm-2017.jpg", SIB + "at NAMM 2017, headshell and front corner")
src("USED", "reverb_56e31077-c234-45c5-bab0-2199ea5b386e.jpg", SIB + "used unit from above", 0.8)
P.source("LEAF", "djworx_stanton-page-3.jpg", title="Maker leaflet 2017, table of data, column STR8.150 M2")
P.source("LEAF1", "djworx_stanton-page-1.jpg", title="Maker leaflet 2017, features")
P.source(
    "TEST",
    "page/bonedo_stanton-st150m2-und-str8150m2-test.html",
    title='bonedo test: "apart from the tonearm both turntables are completely identical" (translated)',
    kind="page",
)
P.source(
    "BAX",
    url="https://www.bax-shop.co.uk/direct-belt-drive-turntables/stanton-str8-150-m2-turntable",
    title="Bax Music, product page of the STR8.150 M2: 353 x 450 x 146 mm, 10.5 kg, liquid-filled adjustable feet (text read once; the shop then showed a bot check, no picture taken)",
    kind="page",
)
P.source(
    "OLDMAN",
    "manual/5b36d409-1a3d-9974-61c2-3e19ef578e7e.pdf",
    title="Owner manual of the FIRST STR8-150 (not the M2): only used to compare the outer size",
    kind="manual",
)
P.source(
    "QSG",
    url="https://www.manualslib.es/manual/450296/Stanton-Str8-150-M2.html",
    title="Quick start guide on manualslib: not opened (closed to automatic reading)",
    kind="page",
)

two = lambda v, how="solved pictures FRONT, LEFT and HERO", tol=0.3: photo(v, "FRONT+LEFT+HERO", how, tol)
sib = lambda v, how="solved pictures of the sister unit: same piece", tol=0.3: photo(v, "HIGH+ARMCU", how, tol)
top = lambda v, how="read on the top face of two solved pictures", tol=0.3: photo(v, "FRONT+LEFT", how, tol)
rr = lambda v, how="straight rear picture", tol=0.2: photo(v, "REAR", how, tol)
sd = lambda v, how="straight side picture with its solved camera", tol=0.3: photo(v, "SIDE", how, tol)
hs = lambda v, how="HERO straightened on the headshell plate", tol=0.5: photo(v, "HERO", how, tol)
FIT = "one fit of twelve pictures of both models at once: "
joint = lambda v, how="printed marks, plate edges and strobe dots", tol=0.3: photo(
    v, "HIGH+ARMCU+LEFT+LEFT2+FRONT+S08+S17+STOP+N52", FIT + how, tol
)

# ---- body ------------------------------------------------------------------------------------------------------------
W = joint(450.0, "width between the plate edges, the scale of every picture", 0.3)
D = joint(353.1, "plate edges; 353.11 to 353.18 when pictures are left out; 353 is the listed size", 0.3)
H = photo(
    86.6,
    "SIDE+REAR+HIGH+LEFT+FRONT",
    "underside of the feet to the top face: 86 to 87.1 in the pictures of both models; the feet turn",
    0.9,
)
Z = lambda v: round(float(H) + v, 2)
CX, CY = joint(180.0, "platter centre from the strobe dots; 0.1 between the two models", 0.15), joint(
    176.65, "platter centre from the strobe dots; 0.2 between the two models", 0.2
)
PX, PY = joint(377.4, "circle round the height ring 377.35, pivot nut 377.55", 0.4), joint(
    91.5, "circle round the height ring 91.65, pivot nut 91.4", 0.4
)
FEET = [
    (sd(x, "rear picture and both angled pictures", 1), sd(y, "side picture and both angled pictures", 1))
    for y in (42.4, 310.7)
    for x in (42.4, 407.6)
]
P.identity = dict(
    brand="Stanton",
    model="STR8.150 M2",
    maker="Stanton Magnetics / inMusic",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2017, "LEAF", "shown at NAMM in January 2017"),
    status="discontinued (est)",
    naming='Show as "in the style of a high-torque DJ turntable"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    rr(18.2, "under the round blocks that carry the feet", 0.8),
    corner_r=top(2.0, tol=0.6),
    published=dict(
        width_mm=pub(450, "BAX"),
        depth_mm=pub(353, "BAX"),
        height_mm=pub(146, "BAX", "other listings print 145"),
        weight_kg=pub(10.2, "LEAF", "22.5 lbs; Bax prints 10.5 kg"),
    ),
    measured=dict(
        overall_height_mm=photo(143.6, "HIGH+LEFT+FRONT+REAR", "top face at 86.6 and pivot nut 57.0 above it", 1.2),
        case_bottom_above_desk_mm=rr(57.0, tol=0.8),
        plate_edge_h_mm=rr(7.9),
    ),
    feet=dict(
        count=4,
        dia_mm=68.4,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        diameter_mm=68.4,
        shape="black turned ring on a black neck, adjustable",
    ),
    engine=dict(
        body_color="#2a2b2d",
        face_color="#2a2b2d",
        top_color="#2b2b2c",
        legend_color="#dfe3e6",
        legend_dim_color="#9a9ea2",
        top_roughness=0.38,
        top_metalness=0.7,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="aluminium, brushed along the width, anodised black",
        finish="satin, bright cut edge",
        color="#2b2b2c",
        src="HIGH",
    ),
    dict(part="case and foot blocks", material="moulded plastic (est)", finish="fine matt", color="#2a2b2d", src="HERO"),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright ring and lip, black band with raised bright dots",
        color="#c3c5c7",
        src="HIGH",
    ),
]
P.specs = dict(
    drive="direct drive, 16 poles, 3 phases, brushless",
    starting_torque="more than 4.5 kgf cm",
    speeds="33 1/3, 45, 78 rpm",
    pitch_range_pct="+-8, +-25, +-50",
    platter_mm=332,
    wow_flutter="less than 0.1 % WRMS",
    signal_to_noise="more than 60 dB",
    brake="electronic, adjustable",
    tonearm="static balance, straight, detachable headshell",
    effective_length_mm_printed=194,
    tracking_force_g="0 to 3",
    cartridge_weight_g="13 to 18",
    weight_kg=10.2,
    output="phono or line",
)
P.io = [
    dict(panel="rear", what="RCA output", count=2),
    dict(panel="rear", what="phono ground lift switch", count=1),
    dict(panel="rear", what="PHONO/LINE switch", count=1),
    dict(panel="rear", what="BRAKE knob", count=1),
    dict(panel="rear", what="IEC C14 power inlet", count=1),
    dict(panel="rear", what="power switch", count=1),
]
P.check(
    "effective length: pivot to the usual stylus place 9.5 mm in front of the cartridge screws",
    round(144.1 + 39.8 + 9.5, 1),
    194,
    "LEAF",
    1,
)
P.check("overall height against the listed size (the feet turn)", 143.6, 146, "BAX", 2)
P.check("body depth, shared fit against the listed size", 353.1, 353, "BAX", 0.2)
P.check("platter diameter: lip edge as a circle in five pictures, 331.7 to 332.0, against the leaflet", 331.9, 332, "LEAF", 0.3)
P.check("height of the pivot nut, side picture against the rear picture", 55.98, 56.57, "REAR", 1.5)
P.check("counterweight axis height, side picture against the rear picture", 34.4, 35.0, "REAR", 2)
P.check("IEC inlet, distance of its two screws against the standard 40 mm", 39.4, 40, "REAR", 2)
P.check("row of pitch dots: ten steps against 10 mm each", 99.85, 100, "FRONT", 0.5)
P.check("row of RCA sockets to the inlet, this unit against the sister unit", 151.1, 151.1, "REAR", 0.3)

# ---- case ------------------------------------------------------------------------------------------------------------
MX, MY = 225.0, 176.55
P.part(
    "top_plate",
    "Top plate",
    "plate",
    dict(w=W, d=D, h=rr(7.9, "bright-edged band on the rear and right side")),
    dims=dict(
        corner_r=top(2.0, tol=0.6),
        edge_bevel=two(1.15, "bright 45 degree edge, seen in four pictures", 0.15),
        gap_below=rr(0.4, "dark line under it", 0.2),
    ),
    look=dict(type="plate"),
    material="aluminium",
    colour="#2b2b2c",
    finish="brushed along the width, black anodised, cut edge bright",
    detail=[
        "The brushing runs left to right on the top and along the edges.",
        "Under the platter the plate has a round opening; a second disc with a ring groove round it fills it (piece platter_deck).",
    ],
    refs=[
        ("HIGH", "top and front edge"),
        ("REAR", "edge band"),
        ("S20", "bevel and gap close up"),
        ("OPEN", "plate with the platter off"),
    ],
    build=["Flat slab with a 1.15 mm bevel round the top.", "Cut one opening for each control.", "Brushed grain along x."],
    unknown=["solid plate or folded skin"],
)
WX, WY = (
    180.0,
    176.65,
)  # the round opening was read at 179.8, 177.0, the square of the four screws within 1.5 of the platter centre
deck = lambda v, how="platter-off picture, camera solved on the plate edges and prints", tol=1.0: photo(v, "S08", how, tol)
mot = lambda v, how="motor close-up, camera solved on the four deck screws and the round opening", tol=1.0: photo(
    v, "MOTOR", how, tol
)
P.part(
    "case",
    "Case",
    "chassis",
    dict(
        w=rr(448.4, "upper edge"),
        d=sd(351.3, "upper edge, 0.9 inside the plate at each end", 0.5),
        h=rr(21.3, "from -29.6 to -8.3"),
    ),
    dims=dict(
        corner_r=est(3.0, "soft corners in every picture", 1),
        draft=rr(0.9, "the wall leans in by this much from top to bottom", 0.3),
        bottom_edge_r=rr(1.6, tol=0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[2.6, 0], [1.3, 0.5], [0.9, 1.6], [0, 21.3]], w=448.4, d=351.3, r=3),
            dict(cyl=[112, 30], at=[WX - MX, WY - MY, -4], cut=True),
        ],
        c="photo",
        src="REAR+SIDE",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="moulded plastic (est)",
    colour="#2a2b2d",
    finish="fine matt",
    detail=[
        "A straight wall under the metal plate, set in 0.8 mm, with a dark gap between them.",
        "Maker logo in light grey and blue on the front, right and rear wall: leave blank.",
    ],
    refs=[("REAR", "rear wall"), ("SIDE", "right wall"), ("HERO", "front wall")],
    build=["Rounded box with the leaning wall of the profile, open at the top."],
    unknown=["wall thickness", "inside"],
)
V10 = [235.5 - 9.8 * k for k in range(10)]
P.part(
    "lower_chassis",
    "Lower chassis",
    "chassis",
    dict(
        w=est(429, "side aprons set back like the front one", 6),
        d=photo(331.5, "HERO", "front apron 10.7 behind the plate edge", 3),
        h=rr(39.3, "from -68.9 to -29.6", 0.8),
    ),
    dims=dict(
        apron_h=sd(19.1),
        apron_x0=sd(58.0, "side apron starts here, from the rear", 0.8),
        apron_x1=sd(295.0, tol=0.8),
        belly_bottom_z=sd(Z(-58.5), tol=0.8),
        vent_w=sd(4.3),
        vent_pitch=sd(9.8),
        power_box_z=rr(Z(-67.6)),
        tray_z=rr(Z(-68.9)),
    ),
    profile=dict(
        kind="solids",
        base="17.7 above the desk",
        solids=[
            dict(inset=[[7, 0], [3, 1.2], [1, 3.8], [0, 8], [0, 19.1]], w=429, d=331.5, r=30, at=[0, 0, 20.2]),
            dict(box=[111.8, 14, 26], at=[67.7, -165.0, 14.4], cut=True),
            dict(box=[107.8, 14, 26], at=[-74.1, -165.0, 14.4], cut=True),
            dict(box=[345, 195.4, 12.3], at=[5, 0.8, 10.4], r=4),
        ]
        + [dict(box=[5, 4.3, 9], at=[176, y - MY, 10.3], cut=True) for y in V10]
        + [dict(box=[6, 14.4, 9], at=[176, 123.8 - MY, 10.3], cut=True)]
        + [
            dict(box=[q1 - q0, 30, 29.1], r=1.2, at=[(q0 + q1) / 2 - 225, -156.1, 10.2])
            for q0, q1 in ((77.6, 95.3), (204.7, 236.8), (348.5, 373.8))
        ]
        + [dict(box=[107.8, 24, 3.6], at=[-74.1, -157.1, 10.8]), dict(box=[111.8, 24, 3.6], at=[67.7, -157.1, 10.8])]
        + [
            dict(inset=[[7, 0], [6.4, 0.5], [0, 8.8]], w=121, d=95, r=3, at=[-73.5, -110, 1.3]),
            dict(inset=[[2, 0], [0, 2], [0, 12]], w=58, d=110, r=4, at=[-125, -25, 0]),
            dict(inset=[[3, 0], [0, 3], [0, 8]], w=127, d=90, r=3, at=[67.5, -115, 8.0]),
        ],
        c="photo",
        src="REAR+SIDE+HERO",
        tol=1,
    ),
    look=dict(type="chassis"),
    material="moulded plastic (est)",
    colour="#28292b",
    finish="fine matt",
    detail=[
        "Aprons with a soft lower edge run between the foot blocks on the front and the sides.",
        "Right side, below the apron: ten upright slots 4.3 wide, 9.8 apart, and one wider round notch toward the rear.",
        "Rear: two sunk bays for the sockets between three blocks.",
        "A box with sloping ends hangs under the power bay, a shallow tray beside it is the lowest part.",
    ],
    refs=[
        ("REAR", "blocks, bays, box and tray"),
        ("SIDE", "apron and vents"),
        ("HERO", "front apron"),
        ("S18", "rear blocks from above"),
    ],
    build=["Rounded slab, then blocks, bays and boxes.", "Cut the ten slots into the right wall of the belly."],
    unknown=["plan of the underside: no picture from below was found", "depth of the boxes under the case", "vents on the left"],
)
P.part(
    "foot_block",
    "Foot block",
    "foot",
    dict(dia=rr(75.6, "upper end; the side picture gives 75", 0.6), h=rr(38.8, "from -68.4 to -29.6", 0.6)),
    dims=dict(bottom_dia=rr(65.3, tol=0.5)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [31.6, 0], [32.4, 0.6], [34.2, 11], [36.0, 23.5], [37.8, 38.8], [0, 38.8]],
        c="photo",
        src="REAR+SIDE",
        tol=0.5,
    ),
    look=dict(type="foot"),
    material="moulded plastic (est)",
    colour="#2a2b2d",
    finish="fine matt",
    refs=[("REAR", "outline"), ("SIDE", "outline"), ("HERO", "shading"), ("NAMM", "front right block")],
    build=["Revolve the profile."],
)
P.part(
    "foot_neck",
    "Foot, neck",
    "foot",
    dict(dia=rr(48.5, tol=0.4), h=rr(5.6, tol=0.6)),
    look=dict(type="foot"),
    material="metal (est)",
    colour="#1a1a1c",
    finish="gloss black",
    refs=[("REAR", "neck with highlights"), ("SIDE", "neck")],
    build=["Cylinder."],
)
P.part(
    "foot",
    "Foot ring",
    "foot",
    dict(dia=rr(68.4, tol=0.4), h=rr(13.9, "from -86.6 to -72.7", 0.6)),
    dims=dict(top_dia=rr(66.3, tol=0.4), bottom_dia=rr(64.9, tol=0.5)),
    profile=dict(
        kind="revolve",
        rz=[
            [0, 0],
            [32.4, 0],
            [33.0, 0.4],
            [34.2, 2.7],
            [34.2, 10.4],
            [34.0, 10.8],
            [33.2, 11.2],
            [33.1, 13.5],
            [32.4, 13.9],
            [0, 13.9],
        ],
        c="photo",
        src="REAR+SIDE",
        tol=0.4,
    ),
    look=dict(type="foot"),
    material="rubber over a turned core (est)",
    colour="#1e1f21",
    finish="satin black",
    detail=["The feet turn to level the unit and damp shocks."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("REAR", "ring with its step"),
        ("SIDE", "ring"),
        ("NAMM", "ring from the front"),
        ("LEAF1", "adjustable shock-absorbing feet"),
    ],
    build=["Revolve the profile."],
    unknown=["thread and travel"],
)

# ---- rear ------------------------------------------------------------------------------------------------------------
BAY = est(9.0, "depth of the sunk bays: the inlet flange and its shadow stand inside them", 4)
P.part(
    "bay_left",
    "Socket panel",
    "panel",
    dict(w=rr(111.7), hgt=rr(24.0), protrude=est(1.5, "usual sheet", 0.5)),
    look=dict(type="panel"),
    material="steel or plastic (est)",
    colour="#26282b",
    finish="fine matt",
    refs=[("REAR", "panel with sockets"), ("S18", "the same on a real unit")],
    build=["Flat panel at the bottom of the bay."],
)
P.part(
    "bay_right",
    "Power panel",
    "panel",
    dict(w=rr(107.7), hgt=rr(24.0), protrude=est(1.5, "usual sheet", 0.5)),
    look=dict(type="panel"),
    material="steel or plastic (est)",
    colour="#26282b",
    finish="fine matt",
    refs=[("REAR", "panel with inlet and switch"), ("S18", "the same on a real unit")],
    build=["Flat panel at the bottom of the bay."],
)
P.part(
    "rca",
    "RCA output",
    "socket",
    dict(dia=rr(8.9, "bright shell"), protrude=est(8.5, "usual RCA socket", 1)),
    dims=dict(collar_dia=rr(10.1), pin_hole=rr(2.6, tol=0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[10.1, 1.2], colour="#0b0b0c"),
            dict(rz=[[3.55, 1.0], [4.45, 1.0], [4.45, 8.0], [4.1, 8.5], [3.55, 8.5], [3.55, 1.0]], colour="#d9cfae", metal=True),
            dict(rz=[[1.3, 1.0], [3.5, 1.0], [3.5, 7.4], [1.3, 7.4], [1.3, 1.0]], colour="#e6e6e6"),
        ],
        c="photo",
        src="REAR+S18",
        tol=0.4,
    ),
    look=dict(type="socket", style="rca"),
    material="plated shell, plastic core",
    colour="#d9cfae",
    finish="bright",
    standard="rca-socket",
    refs=[("REAR", "two sockets"), ("S18", "red core on R, white core on L, gilt shells")],
    build=["Shared RCA socket; red core for R, white for L."],
)
P.part(
    "panel_screw",
    "Panel screw",
    "screw",
    dict(dia=rr(5.7), h=est(1.7, "usual pan head", 0.5)),
    dims=dict(cross_w=rr(3.0, tol=0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#121214",
    finish="black, cross recess",
    refs=[("REAR", "two heads in the left panel"), ("S18", "the same")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
P.part(
    "lift_switch",
    "Ground lift switch",
    "switch",
    dict(w=rr(5.8), hgt=rr(4.0), protrude=est(2.2, "knob stands out a little in the real picture", 0.8)),
    dims=dict(knob_w=rr(3.6, tol=0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[5.8, 4.0, 0.3], colour="#050505"),
            dict(box=[3.6, 3.6, 2.2], at=[-0.9, 0, 0], colour="#151516"),
            dict(box=[0.8, 3.6, 0.1], at=[2.3, 0, 0.3], colour="#b9bcbf"),
        ],
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#151516",
    finish="black",
    motion=dict(kind="slide", axis="x", travel_mm=est(2.0, "usual slide switch", 0.5), positions=["ground", "lifted"]),
    refs=[("REAR", "opening and knob"), ("S18", "the same")],
    build=["Dark opening with a small knob."],
)
P.part(
    "phono_switch",
    "PHONO/LINE switch",
    "switch",
    dict(w=rr(6.1), hgt=rr(3.2), protrude=est(1.8, "knob stands out a little", 0.8)),
    dims=dict(knob_w=rr(3.2, tol=0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[6.1, 3.2, 0.3], colour="#050505"),
            dict(box=[3.2, 2.8, 1.8], at=[-1.2, 0, 0], colour="#151516"),
            dict(box=[0.7, 2.4, 0.1], at=[2.5, 0, 0.3], colour="#b9bcbf"),
        ],
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#151516",
    finish="black, ribbed knob",
    motion=dict(kind="slide", axis="x", travel_mm=est(2.4, "usual slide switch", 0.5), positions=["PHONO", "LINE"]),
    refs=[("REAR", "opening and knob"), ("S18", "the same")],
    build=["Dark opening with a small knob."],
)
P.part(
    "brake_knob",
    "BRAKE knob",
    "knob",
    dict(dia=rr(9.6), protrude=est(9.0, "real picture from above", 2)),
    dims=dict(seat_dia=rr(11.8), pointer_w=rr(1.0, tol=0.3), pointer_len=rr(3.4, tol=0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[11.8, 0.8], colour="#060607"),
            dict(cyl=[9.6, 9.0], bevel=0.4, colour="#17181a"),
            dict(box=[1.0, 3.4, 0.1], at=[-1.9, 2.1, 9.0], turn=42, colour="#e8eaec"),
        ],
        c="photo",
        src="REAR",
        tol=0.3,
    ),
    look=dict(type="knob", style="pointer"),
    material="plastic",
    colour="#17181a",
    finish="satin black, white pointer",
    motion=dict(kind="rotate", axis="z", range_deg=est(280, "MIN and MAX at the lower left and right", 20)),
    refs=[("REAR", "face"), ("S18", "side")],
    build=["Short cylinder with a white pointer."],
)
FL = [
    [-24.3, 0],
    [-22.6, -4.3],
    [-14.9, -10.6],
    [14.9, -10.6],
    [22.6, -4.3],
    [24.3, 0],
    [22.6, 4.3],
    [14.9, 10.6],
    [-14.9, 10.6],
    [-22.6, 4.3],
]
P.part(
    "ac_inlet",
    "IEC C14 inlet",
    "socket",
    dict(w=rr(48.6), hgt=rr(21.2), protrude=est(4.0, "flange and raised body", 1)),
    dims=dict(body_w=rr(29.8), cavity_w=rr(24.4), cavity_h=rr(16.5), screw_pitch=rr(39.3), pin_w=rr(2.0, tol=0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=FL, h=2.4),
            dict(box=[29.8, 21.2, 4.0], r=2),
            dict(
                xy=[[-12.2, -8.2], [12.2, -8.2], [12.2, 4.6], [8.6, 8.2], [-8.6, 8.2], [-12.2, 4.6]],
                h=12,
                at=[0, 0, -10],
                cut=True,
            ),
            dict(
                xy=[[-12.2, -8.2], [12.2, -8.2], [12.2, 4.6], [8.6, 8.2], [-8.6, 8.2], [-12.2, 4.6]], h=6, at=[0, 0, 2], cut=True
            ),
        ]
        + [
            dict(box=[2.0, 5.0, 11], at=[x, y, -9], colour="#d6d8da", metal=True)
            for x, y in ((-6.9, -3.4), (6.9, -3.4), (0, 2.4))
        ],
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="socket", style="iec_c14"),
    material="black plastic, plated blades",
    colour="#1b1c1e",
    finish="matt",
    standard="iec-c14-inlet",
    refs=[("REAR", "flange, cavity and three blades"), ("S18", "the same")],
    build=["Shared IEC C14 inlet with an eared flange."],
)
P.part(
    "inlet_screw",
    "Inlet screw",
    "screw",
    dict(dia=rr(5.4), h=est(1.4, "countersunk head standing a little proud", 0.5)),
    dims=dict(cross_w=rr(3.0, tol=0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#101012",
    finish="black, cross recess",
    refs=[("REAR", "two heads"), ("S18", "the same")],
    build=["Head with a cross recess."],
    unknown=["thread length"],
)
P.part(
    "power_switch",
    "POWER switch",
    "switch",
    dict(w=rr(20.1), hgt=rr(14.9), protrude=est(4.5, "rocker", 1.2)),
    dims=dict(opening_w=rr(15.9), opening_h=rr(11.2), dot_dia=rr(2.0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[20.1, 14.9, 1.8], r=1),
            dict(box=[15.9, 11.2, 0.1], at=[0, 0, 1.8], colour="#060607"),
            dict(pts=[[-6.8, 0], [6.8, 0], [6.8, 2.0], [0, 3.0], [-6.8, 4.5]], d=10.0, at=[0, 0, 1.0], colour="#1b1c1e"),
            dict(cyl=[2.0, 0.1], at=[-4.7, 0, 5.0], colour="#f0f2f4"),
        ],
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="switch", style="rocker"),
    material="plastic",
    colour="#1b1c1e",
    finish="black, white dot",
    motion=dict(kind="rock", axis="y", range_deg=est(14, "usual rocker", 4), positions=["ON", "OFF"]),
    refs=[("REAR", "frame, rocker and dot"), ("S18", "the same")],
    build=["Frame with a rocker, one white dot on the ON side."],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=rr(39.65, tol=0.3), hgt=rr(14.95, tol=0.3), protrude=est(0.12, "foil label", 0.05)),
    dims=dict(corner_r=rr(1.0, tol=0.3)),
    look=dict(type="label"),
    material="foil",
    colour="#121214",
    finish="gloss black, white print",
    printed=["MODEL NO.: STR8150 M2", "PROFESSIONAL TURNTABLE", "Voltage AC 120V~ 60Hz 16W", "MADE IN CHINA"],
    refs=[("REAR", "120 V label"), ("S18", "230 V label of the sibling, with a second label beside it")],
    build=["Thin rounded sheet; the maker name on it stays blank."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(w=rr(35.7), hgt=rr(9.3), protrude=est(0.1, "paper label", 0.05)),
    look=dict(type="label"),
    material="paper",
    colour="#f2f3f4",
    finish="white, black figures",
    refs=[
        ("REAR", "white label that touches the rating label; on the ST.150 M2 it stands 3 mm lower with a gap of 2 mm"),
        ("S18", "its place on a European unit"),
    ],
    build=["Thin white sheet; use an invented number."],
)

# ---- platter ---------------------------------------------------------------------------------------------------------
ROWS = [
    (153.68, 168, 0.0, 12.02, 2.9, 2.45),
    (156.46, 174, -0.742, 9.72, 2.9, 2.45),
    (159.70, 180, -0.435, 7.01, 4.0, 3.55),
    (162.91, 186, -0.141, 4.34, 2.9, 2.45),
]  # shared fit: r +-0.05, height +-0.1, every fifth dot left out lands within 0.05 to 0.19
LEAN = 39.8
RISE = 0.5
fr = lambda r: r - RISE * math.sin(math.radians(LEAN))
fz = lambda z: z - RISE * math.cos(math.radians(LEAN)) - 0.4
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=pub(332, "LEAF"), h=two(15.7, "from 0.4 to 16.1 above the top face", 0.4)),
    dims=dict(
        cone_angle_deg=joint(39.8, "through the four rows of dots", 0.3),
        cone_top_dia=rr(304.0, tol=1),
        top_dia=rr(299.0, tol=1),
        paint_dia=photo(283.4, "STOP", "black painted top inside the bright ring", 1),
        finger_hole_dia=photo(26.7, "STOP", "two holes to lift it", 0.6),
        finger_hole_r=photo(111.0, "STOP", tol=0.6),
        dot_rows=4,
        dot_rise=est(RISE, "raised studs with a visible flank", 0.2),
        dot_small_dia_top=two(2.45, tol=0.15),
        dot_big_dia_top=two(3.55, tol=0.15),
    ),
    profile=dict(
        kind="solids",
        base="0.4 above the top face",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [165.6, 0],
                    [166.0, 0.4],
                    [166.0, 1.9],
                    [165.6, 2.05],
                    [164.45, 2.05],
                    [152.0, 12.38],
                    [149.5, 15.5],
                    [149.2, 15.7],
                    [0, 15.7],
                ]
            ),
            dict(cyl=[26.7, 20], at=[-104.9, -36.4, -2], cut=True),
            dict(cyl=[26.7, 20], at=[104.9, 36.4, -2], cut=True),
            dict(rz=[[152.05, 12.14], [164.3, 1.94], [164.3, 2.19], [152.05, 12.39], [152.05, 12.14]], colour="#0e0e10"),
            dict(rz=[[3.6, 15.7], [97.4, 15.7], [97.4, 15.78], [3.6, 15.78], [3.6, 15.7]], colour="#111112"),
            dict(rz=[[124.4, 15.7], [141.7, 15.7], [141.7, 15.78], [124.4, 15.78], [124.4, 15.7]], colour="#111112"),
        ],
        dots=[
            dict(r=round(fr(r), 3), z=round(fz(z), 3), count=n, first_deg=ph, dia=b, top_dia=t, rise=RISE, lean_deg=LEAN)
            for r, n, ph, z, b, t in ROWS
        ],
        c="photo",
        src="FRONT+LEFT+LEFT2+HERO",
        tol=0.3,
    ),
    look=dict(type="turntable_platter", dot_color="#e4e6e8"),
    material="die-cast aluminium",
    colour="#c3c5c7",
    finish="bright turned lip and shoulder; black band with raised bright dots; top painted black inside the bright ring",
    detail=[
        "Four rows of dots, counted from the spindle: 168 small, 174 small, 180 big, 186 small. 167 was tried for the inner row and fits worse.",
        "first_deg counts from the rear edge, clockwise seen from above; the rows keep these offsets to each other.",
        "Top: black paint to a diameter of 283.4, two lifting holes opposite each other, a white and red caution label 66 x 19.",
        "A magnet ring sits on the underside: the platter is the rotor of the motor.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78]),
    refs=[
        ("LEFT", "86 dots measured"),
        ("LEFT2", "72 dots measured"),
        ("FRONT", "56 dots measured"),
        ("HERO", "149 dots measured, close view of the studs"),
        ("S20", "dots close up"),
        ("HIGH", "sister unit, same platter"),
        ("REAR", "outline"),
        ("STOP", "top without the slip mat"),
        ("S08", "top, lifted off"),
        ("OPEN", "top, lifted off, sister unit"),
        ("LEAF", "die-cast aluminium, 332 mm"),
    ],
    build=["Revolve the profile, cut the two holes.", "Paint the cone and the inner top black.", "Add the 708 studs from dots."],
    unknown=["turn of the lifting holes against the dots", "heights of the underside"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=rr(295.4, "edge radius 147.7", 0.8), h=rr(1.8, "from 16.1 to 17.9", 0.3)),
    dims=dict(hole_dia=est(7.4, "fits the spindle", 0.4)),
    look=dict(type="platter"),
    material="felt",
    colour="#242527",
    finish="woven felt, dark grey; large maker logo in white and blue (leave blank)",
    refs=[("REAR", "thickness"), ("HERO", "cloth"), ("OPEN", "both sides"), ("LEFT", "from above")],
    build=["Flat disc; the logo stays blank."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=rr(6.9, tol=0.2), h=rr(11.7, "above the slip mat", 0.3)),
    profile=dict(
        kind="revolve",
        base="top of the slip mat",
        rz=[[0, 0], [3.45, 0], [3.45, 8.8], [3.2, 9.9], [2.3, 11.1], [1.2, 11.6], [0, 11.7]],
        c="photo",
        src="REAR",
        tol=0.3,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#cfd1d3",
    finish="polished, round top",
    refs=[("REAR", "outline"), ("NAMM", "round top"), ("MOTOR", "shaft with the platter off")],
    build=["Revolve the profile."],
)

# ---- deck controls ---------------------------------------------------------------------------------------------------
P.part(
    "start_ring",
    "Ring round START/STOP",
    "ring",
    dict(dia=joint(35.8, "circle found in the pictures of both models", 0.2), h=est(1.6, "dished ring let into the plate", 0.5)),
    dims=dict(inner_dia=top(31.0), opening_dia=top(36.0)),
    profile=dict(
        kind="revolve",
        base="1.5 below the top face",
        rz=[[15.5, 0], [17.9, 0], [17.9, 1.6], [17.3, 1.55], [16.0, 1.0], [15.6, 0.4], [15.5, 0]],
        c="photo",
        src="HIGH+HERO",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="metal or metallised plastic",
    colour="#c9cdd1",
    finish="satin silver; lit from below when the unit is on (est)",
    refs=[("HIGH", "ring"), ("HERO", "dished face"), ("S20", "close up"), ("S59", "at NAMM")],
    build=["Dished ring."],
    unknown=["depth"],
)
P.part(
    "start_cap",
    "START/STOP button",
    "button",
    dict(dia=two(30.6, "edge circle found in both pictures", 0.3), h=two(0.4, "top edge lies between -0.1 and 0.9", 0.5)),
    dims=dict(side_below_face=est(1.5, "goes down into the ring", 0.7)),
    profile=dict(
        kind="revolve",
        base="top face",
        rz=[[0, -1.5], [15.3, -1.5], [15.3, -0.1], [14.8, 0.4], [0, 0.3]],
        c="photo",
        src="HIGH+HERO",
        tol=0.4,
    ),
    look=dict(type="button", style="round"),
    material="plastic",
    colour="#1d1e20",
    finish="satin black, white lettering",
    printed=["START/STOP", "rev"],
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual push button", 0.5)),
    detail=['Press twice for reverse (bonedo test): "rev" stands on its lower part.'],
    refs=[("HIGH", "lettering and edge"), ("S20", "close up"), ("HERO", "edge")],
    build=["Revolve the profile."],
)
P.part(
    "small_ring",
    "Seat of a small button",
    "ring",
    dict(dia=joint(16.4, "dark circle; 16.4 at SPEED, 16.5 at PITCH SELECT", 0.3), h=est(1.4, "dished seat", 0.5)),
    dims=dict(inner_dia=top(13.0, tol=0.3), opening_dia=joint(16.4, tol=0.3)),
    profile=dict(
        kind="revolve",
        base="1.4 below the top face",
        rz=[[6.5, 0], [8.2, 0], [8.2, 1.4], [7.9, 1.4], [6.9, 0.7], [6.5, 0]],
        c="photo",
        src="HIGH+S20",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#1a1b1c",
    finish="satin black",
    refs=[("HIGH", "dark circles"), ("S20", "dished seat"), ("ARMCU", "pitch side")],
    build=["Dished ring."],
    unknown=["depth"],
)
P.part(
    "small_button",
    "SPEED or PITCH SELECT button",
    "button",
    dict(dia=top(12.5, "edge circle, 12.3 to 12.6", 0.2), h=two(0.7, "edge circle fitted in two pictures", 0.5)),
    dims=dict(side_below_face=est(1.3, "goes down into its seat", 0.5)),
    profile=dict(
        kind="revolve",
        base="top face",
        rz=[[0, -1.3], [6.25, -1.3], [6.25, 0.2], [5.7, 0.7], [0, 0.6]],
        c="photo",
        src="HIGH+ARMCU+HERO",
        tol=0.5,
    ),
    look=dict(type="button", style="round"),
    material="plastic",
    colour="#1d1e20",
    finish="satin black",
    motion=dict(kind="press", axis="z", travel_mm=est(0.7, "usual push button", 0.4)),
    refs=[("HIGH", "both buttons"), ("S20", "soft edge"), ("HERO", "SPEED button")],
    build=["Revolve the profile."],
)
P.part(
    "led_hole",
    "Indicator light",
    "led",
    dict(dia=top(2.65, "countersunk edge", 0.2), recess=est(0.6, "lens sits a little below the face", 0.3)),
    dims=dict(lens_dia=top(1.9, tol=0.3)),
    look=dict(type="led", off_color="#26292c"),
    light=dict(colour="#5fc8ff", where="light blue when its speed or range is on"),
    material="clear plastic",
    colour="#5fc8ff",
    finish="gloss",
    refs=[("HERO", "the light for 33 is on"), ("S20", "countersunk holes"), ("ARMCU", "pitch side"), ("S59", "lit blue")],
    build=["Small lens in a countersunk hole."],
)
yy = lambda a: [[-a, 0]]
FC = [
    [-10.1, 0],
    [-10.1, 0.9],
    [-9.4, 1.3],
    [-7.4, 2.0],
    [-5.6, 3.9],
    [-4.1, 7.6],
    [-3.05, 11.3],
    [-2.3, 14.0],
    [-1.5, 14.8],
    [1.5, 14.8],
    [2.3, 14.0],
    [3.05, 11.3],
    [4.1, 7.6],
    [5.6, 3.9],
    [7.4, 2.0],
    [9.4, 1.3],
    [10.1, 0.9],
    [10.1, 0],
]
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        w=photo(14.2, "HERO", "ridge and foot in the solved picture", 0.3),
        d=sd(20.2),
        h=sd(14.8, "from 2.0 to 16.8 above the plate", 0.4),
    ),
    dims=dict(stem_w=sd(4.0, tol=0.4), line_w=sd(1.6, tol=0.2), line_down=sd(6.8, "white line runs down the end face")),
    profile=dict(
        kind="solids",
        base="2.0 above the top face",
        solids=[
            dict(side=FC, w=14.2, round=0.4),
            dict(box=[14.3, 1.6, 0.12], at=[0, 0, 14.75], colour="#f2f4f5"),
            dict(box=[0.12, 1.6, 6.8], at=[7.1, 0, 8.0], colour="#f2f4f5"),
            dict(box=[0.12, 1.6, 6.8], at=[-7.1, 0, 8.0], colour="#f2f4f5"),
            dict(box=[1.6, 4.0, 3.0], at=[0, 0, -3.0], colour="#b9bcbf", metal=True),
        ],
        c="photo",
        src="SIDE+HERO",
        tol=0.4,
    ),
    look=dict(type="fader_cap"),
    material="plastic",
    colour="#202124",
    finish="satin black, white line across the ridge and down the end",
    motion=dict(
        kind="slide",
        axis="y",
        travel_mm=est(100, "scale dots from 217.3 to 317.7; the bonedo test writes 105 mm working length", 3),
    ),
    refs=[
        ("SIDE", "outline from the side"),
        ("HERO", "line over the ridge"),
        ("HIGH", "from the front"),
        ("NAMM", "from the front right"),
    ],
    build=["Pull the side outline over 14.2 mm.", "White line across the top and down the end."],
    unknown=["true travel"],
)
P.part(
    "fader_slot",
    "Pitch slot",
    "fader_slot",
    dict(w=joint(2.8, tol=0.2), d=joint(109.9, "from 212.7 to 322.6", 0.3), h=est(0.4, "dark liner under the plate edge", 0.3)),
    dims=dict(opening_w=joint(2.8, tol=0.2), opening_d=joint(109.9, tol=0.3)),
    look=dict(type="fader_slot"),
    material="opening in the plate",
    colour="#050506",
    finish="dark",
    refs=[("HIGH", "slot with round ends"), ("ARMCU", "rear part"), ("LEFT", "whole length")],
    build=["Slot with round ends through the plate."],
)
tri = lambda v, how="corners found in eight views of both models", tol=1.0: photo(v, "FRONT+LEFT+LEFT2+S08+HIGH+N52", how, tol)
POD = [[-14.3, -13.9], [14.3, -13.9], [11.5, 11.0], [10.7, 13.0], [8.8, 13.9], [-8.8, 13.9], [-10.7, 13.0], [-11.5, 11.0]]
P.part(
    "strobe_pod",
    "Strobe light housing",
    "lamp",
    dict(
        w=tri(28.6, "foot along the platter edge"),
        d=tri(27.8, "from the foot at the platter to the low end"),
        h=tri(8.4, "upper edge: rounded corners found at 7.1 and 8.7", 1.2),
    ),
    dims=dict(
        turn_deg=tri(53.5, "edge along the platter 54.5, middle line 53.4", 2),
        top_edge_w=tri(24.7),
        low_end_w=tri(21.9),
        top_edge_back=tri(3.0, "upper edge stands behind the foot"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=POD,
                h=10,
                within=[
                    dict(
                        side=[[-13.9, 0], [-11.4, 7.6], [-10.9, 8.2], [-10.0, 8.4], [-8.6, 8.2], [13.9, 0.5], [13.9, 0]],
                        w=60,
                        turn=53.5,
                    ),
                    dict(
                        pts=[
                            [-14.3, 0],
                            [14.3, 0],
                            [12.3, 7.0],
                            [11.6, 8.1],
                            [10.4, 8.6],
                            [-10.4, 8.6],
                            [-11.6, 8.1],
                            [-12.3, 7.0],
                        ],
                        d=60,
                        turn=53.5,
                    ),
                ],
                turn=53.5,
            ),
            dict(box=[19, 0.4, 4.6], at=[10.35, -7.66, 1.7], colour="#45b6ff", glow=1.0, turn=53.5),
        ],
        c="photo",
        src="FRONT+LEFT+LEFT2+S08",
        tol=1,
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#2f9dff", where="the upright face toward the platter glows blue"),
    material="plastic, clear window",
    colour="#1f2022",
    finish="satin black",
    detail=[
        "A wedge: steep toward the platter, its flat top slopes down to the plate at the outer end.",
        "Side walls lean in, the two long top edges are softly rounded, the two outer corners are round.",
        "Its middle line points straight away from the spindle.",
    ],
    refs=[
        ("FRONT", "four corners"),
        ("LEFT", "four corners"),
        ("LEFT2", "four corners"),
        ("S08", "four corners, platter off"),
        ("HERO", "blue light on the platter"),
        ("S59", "lit window"),
        ("N52", "lit, from above"),
    ],
    build=[
        "Pull the plan up, keep only what lies under the sloping side outline and inside the leaning walls, round the long edges.",
        "Glowing window on the steep face.",
    ],
    unknown=["window size (read by eye, +-1.5)"],
)
P.part(
    "light_seat",
    "Seat of the target light",
    "ring",
    dict(
        dia=joint(13.3, "dark ring round the collar, 12.9 and 14.1 in single pictures", 0.5),
        h=est(1.2, "ring let into the plate", 0.5),
    ),
    dims=dict(ring_dia=top(9.6, "bright ring", 0.3), opening_dia=joint(13.3, tol=0.5)),
    profile=dict(
        kind="solids",
        base="1.2 below the top face",
        solids=[dict(rz=[[4.9, 0], [6.65, 0], [6.65, 1.2], [5.2, 1.0], [4.9, 0]], colour="#141416")],
        c="photo",
        src="HIGH",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="plastic and metal",
    colour="#141416",
    finish="black",
    refs=[("HIGH", "open seat with the light taken out"), ("STOP", "open seat")],
    build=["Ring round the socket."],
)
P.part(
    "target_light",
    "Target light",
    "lamp",
    dict(
        dia=sd(11.1, "side picture 11.2, rear picture 10.7, hero 11.8", 0.4),
        h=photo(32.5, "HERO+SIDE", "32.0 in the hero, 33.4 in the side picture", 0.8),
    ),
    dims=dict(
        collar_dia=sd(9.1), collar_h=sd(5.0, tol=0.6), window_h=est(12.0, "slot in the rear side, seen in the hand picture", 4)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[9.1, 5.2], colour="#c9cbcd", metal=True),
            dict(cyl=[11.1, 27.5], bevel=0.4, at=[0, 0, 5.0], colour="#161618"),
            dict(box=[3.4, 1.0, 12.0], at=[0, -5.2, 16.0], colour="#e9f4ff", glow=0.8),
        ],
        c="photo",
        src="SIDE+HERO",
        tol=0.6,
    ),
    look=dict(type="stylus_light"),
    light=dict(colour="#e9f4ff", where="slot in the side toward the stylus"),
    material="metal tube",
    colour="#161618",
    finish="black, spun top, chrome collar",
    motion=dict(kind="lift", axis="z", travel_mm=None),
    detail=["Pulls out of its seat; two real pictures show the empty seat."],
    refs=[
        ("HERO", "spun top"),
        ("SIDE", "outline and collar"),
        ("REAR", "light window"),
        ("NAMM", "in place"),
        ("SHELLU", "taken out, slot"),
    ],
    build=["Chrome collar, black tube, glowing slot."],
    unknown=["true size of the light slot"],
)
P.part(
    "ep_seat",
    "Seat of the record adapter",
    "ring",
    dict(dia=joint(46.0, "edge of the round well", 0.4), h=est(5.0, "well floor", 1.5)),
    dims=dict(opening_dia=joint(46.0, tol=0.4), pin_dia=est(6.8, "pin that the adapter sits on", 0.5)),
    profile=dict(
        kind="solids",
        base="5.0 below the top face",
        solids=[
            dict(rz=[[0, 0], [23.0, 0], [23.0, 5.0], [22.55, 5.0], [20.2, 1.0], [0, 1.0]]),
            dict(cyl=[6.8, 4.4], colour="#1a1b1c"),
        ],
        c="photo",
        src="HIGH+USED",
        tol=0.8,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#1a1b1c",
    finish="satin black",
    refs=[("USED", "empty well"), ("HIGH", "with the adapter in it"), ("STOP", "with the adapter")],
    build=["Dished well with a pin."],
    unknown=["depth"],
)
P.part(
    "ep_adapter",
    "Record adapter, 7 inch",
    "other",
    dict(dia=joint(38.0, "circle found in the pictures of both models; the standard is 38.2", 0.4), h=est(4.6, "usual disc", 1)),
    dims=dict(hole_dia=top(7.3, tol=0.3)),
    profile=dict(
        kind="revolve",
        rz=[[3.65, 0], [19.0, 0], [19.0, 4.0], [18.5, 4.6], [4.2, 4.6], [3.65, 4.1], [3.65, 0]],
        c="photo",
        src="HIGH",
        tol=0.5,
    ),
    look=dict(type="ring"),
    material="aluminium",
    colour="#d4d6d7",
    finish="spun",
    refs=[("HIGH", "in its well"), ("OPEN", "loose"), ("LEFT", "from the left")],
    build=["Revolve the profile."],
)

# ---- tonearm ---------------------------------------------------------------------------------------------------------
rad = math.radians
az = lambda a: (math.sin(rad(a)), -math.cos(rad(a)))
REST, GIM, YOKE, SHELL = 180.6, 124.0, 306.2, 180.6  # degrees clockwise from the rear edge
V, U, HS, HN = az(REST), az(GIM), az(SHELL), az(SHELL - 90)
AX = lambda r: -0.0  # kept level
ZA = two(
    35.0,
    "middle of the arm at the pivot; 34.7 to 36 in the pictures of real units, 34.1 in the maker side picture (the height ring may be set lower there)",
    0.8,
)
DIP = 0.0085  # the tube dips toward the headshell by half a degree
arm = lambda r: (float(PX) + r * V[0], float(PY) + r * V[1])
RN = 132.1  # knurl of the lock nut in front of the pivot, side picture
RING = (
    photo(
        round(float(PX) + RN * V[0], 2),
        "LEFT+FRONT+HERO",
        "on the axis of the arm at rest, azimuth 180.6 +- .5 in three pictures",
        1,
    ),
    sd(round(float(PY) + RN * V[1], 2), tol=0.4),
)
shp = lambda u, v: (float(RING[0]) + u * HN[0] + (v + 11.7) * HS[0], float(RING[1]) + u * HN[1] + (v + 11.7) * HS[1])
ZH = photo(33.8, "SIDE+LEFT", "middle of the lock nut: 1.2 lower than the arm at the pivot in the side picture", 0.8)


def dimples(n, r, z, dia, a0=0.0):
    return [
        dict(
            ball=dia,
            at=[
                round(r * math.sin(rad(a0 + 360 * k / n)), 2),
                round(-r * math.cos(rad(a0 + 360 * k / n)), 2),
                round(z - dia / 2, 2),
            ],
            cut=True,
        )
        for k in range(n)
    ]


P.part(
    "ring_seat",
    "Gap round the height ring",
    "ring",
    dict(
        dia=two(95.7, "outer edge of the dark circle on the plate, 0.1 between three pictures", 0.2),
        h=est(0.8, "dark gap or felt ring", 0.6),
    ),
    dims=dict(opening_dia=two(95.7, tol=0.2)),
    profile=dict(
        kind="revolve", rz=[[30, 0], [47.85, 0], [47.85, 0.8], [30, 0.8], [30, 0]], c="photo", src="HIGH+ARMCU", tol=0.4
    ),
    look=dict(type="ring"),
    material="gap or felt",
    colour="#070708",
    finish="dark",
    refs=[("HIGH", "dark circle outside the ring"), ("ARMCU", "the same"), ("HERO", "the same")],
    build=["Dark ring flush with the plate."],
    unknown=["whether it is a gap or a felt ring"],
)
P.part(
    "height_ring",
    "Arm height ring",
    "dial",
    dict(dia=rr(93.4, "rear 93.6, side 93.4", 0.5), h=rr(10.0)),
    dims=dict(top_dia=rr(80.4, tol=0.6), dimples=18, dimple_pitch_deg=rr(20.0, tol=0.4), dimple_dia=rr(10.2, tol=0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [34, 0],
                    [46.7, 0],
                    [46.7, 0.7],
                    [46.2, 2.4],
                    [44.6, 5.0],
                    [42.9, 7.5],
                    [41.0, 9.6],
                    [40.2, 10.0],
                    [36.2, 9.6],
                    [34, 9.6],
                    [34, 0],
                ]
            )
        ]
        + dimples(18, 51.6, 10.7, 22.8, -6.3),
        c="photo",
        src="REAR+SIDE",
        tol=0.5,
    ),
    look=dict(type="dial"),
    material="plastic",
    colour="#1d1e20",
    finish="satin black, 18 round hollows, white scale 0 to 6 with half marks",
    printed=["0", "1", "2", "3", "4", "5", "6", "6 mm", "HEIGHT ADJUST"],
    motion=dict(
        kind="rotate", axis="z", range_deg=two(169, "six steps of 28.2 on the scale", 6), note="lifts the arm by up to 6 mm"
    ),
    refs=[
        ("REAR", "outline and hollows"),
        ("HIGH", "scale"),
        ("HERO", "lettering behind"),
        ("S19", "from above"),
        ("SIDE", "outline"),
    ],
    build=["Revolve the outline, press in the 18 hollows."],
)
arc = lambda r0, r1, a0, a1, n=18: [
    [round(r * az(a)[0], 2), round(r * az(a)[1], 2)]
    for r, s in ((r1, 1), (r0, -1))
    for a in [a0 + (a1 - a0) * (k if s > 0 else n - k) / n for k in range(n + 1)]
]
q = lambda x, y: [round(x - 377.2, 2), round(y - 91.2, 2)]
P.part(
    "arm_base",
    "Arm base",
    "other",
    dict(
        w=rr(77.7, "from the plate edge at 342 to the round end of the anti-skating arm", 0.8),
        d=two(89.0, "from the plate edge behind to the rest boss in front", 1),
        h=rr(9.7, "from 10.0 to 19.7", 0.4),
    ),
    dims=dict(
        plate_dia=two(70.4, tol=0.6),
        cup_dia=rr(31.2, tol=0.4),
        cup_top=rr(19.7),
        arm_end_dia=sd(22.3, tol=0.4),
        boss_dia=sd(9.7),
        lever_slot_w=two(2.6, tol=0.4),
        lever_slot_len=two(11.5, tol=0.8),
    ),
    profile=dict(
        kind="solids",
        base="10.0 above the top face",
        solids=[
            dict(cyl=[70.4, 0.9]),
            dict(cyl=[31.2, 9.7]),
            dict(cyl=[28.0, 6], at=[0, 0, 6.5], cut=True),
            dict(xy=[q(383, 88), q(406.5, 87.5), q(410, 92), q(410, 104.5), q(406, 106), q(381, 106)], h=5.9),
            dict(cyl=[22.3, 4.7], at=[39.9, 4.3, 0.9]),
            dict(xy=[q(383, 104), q(402, 104), q(402, 115.5), q(383, 115.5)], h=3.4),
            dict(
                xy=[q(397.9 - 1.3, 105.5), q(397.9 + 1.3, 105.5), q(397.9 + 1.3, 117), q(397.9 - 1.3, 117)],
                h=9,
                at=[0, 0, -1],
                cut=True,
            ),
            dict(xy=[q(374.0, 104), q(381.0, 104), q(379.4, 142), q(374.6, 142)], h=4.6, at=[0, 0, 0.4]),
            dict(cyl=[9.7, 6.5], at=[0.0, 54.4, 2.7], bevel=0.5),
            dict(xy=arc(25.6, 33.4, 205, 288), h=6.0),
            dict(cyl=[13.0, 9.3], at=[-17.8, 21.6, 0], bevel=0.6),
            dict(box=[2.6, 1.6, 1.6], at=[25.4, 3.5, 5.6]),
        ],
        c="photo",
        src="REAR+SIDE+HIGH+ARMCU",
        tol=0.8,
    ),
    look=dict(type="tonearm_base"),
    material="metal, sprayed or plated",
    colour="#c3c6c9",
    finish="satin silver",
    detail=[
        "One bright casting: a flat round plate, the cup for the bearing in its middle, a flat arm to the anti-skating dial, a low block with the slot for the lever, a curved wall and a round boss for the lifter, and a straight arm to the boss of the arm rest.",
        "The outline of the smaller steps is read from two angled pictures (+-0.8).",
    ],
    refs=[
        ("HIGH", "from the front"),
        ("ARMCU", "from the pitch side"),
        ("HERO", "from the right"),
        ("S19", "from above, close"),
        ("REAR", "heights"),
        ("SIDE", "heights"),
    ],
    build=["Build the solids in the order given.", "Round the edges by 0.5."],
    unknown=["small ribs behind the lifter"],
)
P.part(
    "bearing_dish",
    "Bearing dish",
    "other",
    dict(dia=sd(25.4, "rear 25.4, side 25", 0.3), h=sd(4.6, "from 20.0 to 24.6", 0.5)),
    profile=dict(
        kind="solids",
        base="19.0 above the top face",
        solids=[
            dict(rz=[[0, 0], [13.6, 0], [13.6, 0.9], [12.7, 1.0], [12.7, 3.0], [12.2, 3.4], [6.0, 5.3], [0, 5.6]]),
            dict(rz=[[12.8, 0], [14.0, 0], [14.0, 0.95], [12.8, 0.95], [12.8, 0]], colour="#0b0b0c"),
        ],
        c="photo",
        src="SIDE+REAR",
        tol=0.5,
    ),
    look=dict(type="tonearm_bearing"),
    material="metal",
    colour="#cfd1d3",
    finish="polished, black gap round it",
    refs=[("SIDE", "low cone"), ("REAR", "edge"), ("ARMCU", "dish with its black gap"), ("HERO", "reflections")],
    build=["Revolve the profile."],
)
YO = [[4, 56.0], [11.1, 54.6], [17.5, 53.1], [22.2, 51.4], [24.1, 48.9], [27.0, 42.8], [30.2, 32.8], [31.9, 23.9], [32.4, 10.9]]
YI = [
    [14.9, 10.9],
    [14.9, 19.8],
    [20.0, 20.0],
    [23.0, 21.9],
    [24.0, 25.8],
    [23.5, 36.5],
    [22.9, 41.2],
    [21.5, 45.4],
    [18.2, 48.1],
    [12.6, 50.0],
    [4, 50.6],
]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(
        w=rr(37.3, "from the far side of the nut to the outer edge of the leg", 0.5),
        d=rr(13.0, "leg, seen from two sides in the rear picture", 0.6),
        h=rr(46.1, "from 10.9 to 57.0; nut top 57.4 in the real pictures, 56.3 and 57.0 in the two maker pictures", 0.8),
    ),
    dims=dict(
        bar_d=two(10.5, "upper bar", 0.8),
        nut_dia=sd(9.8, "rear 9.5, side 9.8", 0.3),
        nut_h=sd(6.3),
        direction_deg=rr(YOKE, "from the pivot to the leg, clockwise from the rear", 2),
    ),
    profile=dict(
        kind="solids",
        base="10.9 above the top face",
        solids=[
            dict(pts=[[a, round(b - 10.9, 2)] for a, b in YO + YI], d=10.5, round=1.0),
            dict(
                pts=[[a, round(b - 10.9, 2)] for a, b in ([[27.0, 42.8], [30.2, 32.8], [31.9, 23.9], [32.4, 10.9]] + YI[:7])],
                d=13.0,
                round=1.0,
            ),
            dict(cyl=[9.8, 6.3], at=[0, 0, 39.8], bevel=0.3),
        ],
        c="photo",
        src="REAR+SIDE",
        tol=0.6,
    ),
    look=dict(type="tonearm_yoke"),
    material="metal",
    colour="#bcc0c4",
    finish="satin silver, smooth",
    detail=[
        "A bracket like a C: a wide foot beside the bearing cup, an upright leg that gets thinner upward and a bar that ends in a round boss over the pivot."
    ],
    refs=[
        ("REAR", "outline from behind"),
        ("SIDE", "outline from the right"),
        ("HIGH", "from the front"),
        ("HERO", "from the right front"),
        ("LEFT", "from the left"),
    ],
    build=["Pull the outline to its thickness, round the edges.", "Round boss at the end."],
)
P.part(
    "crown_screw",
    "Bearing screw",
    "screw",
    dict(dia=sd(5.7, "side boss; the upper one is alike", 0.4), h=est(1.0, "head lies almost flush", 0.4)),
    dims=dict(slot_w=two(1.2, tol=0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[5.7, 0.5]),
            dict(rz=[[1.9, 0], [2.8, 0], [2.8, 1.0], [1.9, 1.0], [1.9, 0]]),
            dict(cyl=[2.6, 0.9]),
            dict(box=[7, 1.2, 2], at=[0, 0, 0.55], cut=True),
            dict(box=[1.2, 7, 2], at=[0, 0, 0.55], cut=True),
        ],
        c="photo",
        src="HERO+SIDE",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#d8d4c8",
    finish="bright, crown-shaped lock nut round a slotted screw",
    refs=[("HERO", "upper and side screw"), ("HIGH", "upper screw"), ("SIDE", "side screw")],
    build=["Slotted crown nut with a slotted screw in it."],
)
GO = [[6, 48.9], [13.3, 46.1], [18.7, 42.8], [21.0, 40.0], [21.3, 35.0], [20.5, 29.0], [17.5, 25.0], [11.2, 22.8], [4, 22.3]]
GI = [[5, 45.8], [12, 43.4], [16.3, 40.6], [18.2, 38.0], [18.4, 35.0], [17.8, 30.0], [15.5, 27.0], [10, 25.5], [4, 25.1]]
mir = lambda L: [[-a, b] for a, b in L]
gz = lambda L: [[a, round(b - 22.3, 2)] for a, b in L]
P.part(
    "gimbal",
    "Gimbal frame",
    "other",
    dict(
        w=two(42.6, "outer faces 21.0 and 21.6 from the pivot", 0.8),
        d=sd(4.6, "width of the band", 0.5),
        h=sd(27.1, "from 22.3 to 49.4", 0.5),
    ),
    dims=dict(
        top_boss_dia=sd(9.9, tol=0.4),
        side_boss_dia=sd(7.9, tol=0.3),
        direction_deg=two(GIM, "axis of the side bearings, clockwise from the rear, arm at rest", 2),
    ),
    profile=dict(
        kind="solids",
        base="22.3 above the top face",
        solids=[
            dict(pts=gz(GO + mir(GO)[::-1]), d=4.6, round=0.9),
            dict(pts=gz(GI + mir(GI)[::-1]), d=30, cut=True),
            dict(cyl=[9.9, 4.1], at=[0, 0, 23.0], bevel=0.3),
            dict(cyl=[2.3, 2.0], at=[0, 0, 26.8]),
            dict(cyl=[7.9, 6.5], at=[15.0, 0, 12.7], axis=[1, 0, 0]),
            dict(cyl=[7.9, 6.5], at=[-15.0, 0, 12.7], axis=[-1, 0, 0]),
            dict(rz=[[0, 0], [5.2, 0], [3.6, 9.0], [0, 9.0]], at=[6.5, 0, 12.7], axis=[1, 0, 0]),
            dict(rz=[[0, 0], [5.2, 0], [3.6, 9.0], [0, 9.0]], at=[-6.5, 0, 12.7], axis=[-1, 0, 0]),
        ],
        c="photo",
        src="SIDE+HERO+HIGH",
        tol=0.8,
    ),
    look=dict(type="tonearm_gimbal"),
    material="metal",
    colour="#cfd2d4",
    finish="bright satin",
    detail=["A closed frame of one narrow band. It turns with the arm; its side bearings stand at 57 degrees to the arm."],
    refs=[
        ("SIDE", "frame, bosses and inner opening"),
        ("HERO", "band from the right front"),
        ("HIGH", "from the front"),
        ("ARMCU", "with the arm on a record"),
    ],
    build=["Pull the frame outline, cut its window.", "Add the bosses and the two cones to the arm body."],
    motion=dict(kind="rotate", axis="z", range_deg=est(45, "rest to the inner groove", 5)),
)
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=sd(15.6, "widest place", 0.3), len=sd(47.6, "from 17.9 behind to 29.7 in front of the pivot", 0.5)),
    dims=dict(front_dia=sd(12.1), rear_dia=sd(13.8)),
    profile=dict(
        kind="revolve",
        base="its rear end; runs toward the headshell",
        rz=[
            [0, 0],
            [6.9, 0],
            [7.4, 6],
            [7.8, 16],
            [7.75, 31],
            [7.2, 38.9],
            [6.5, 44.5],
            [6.3, 46.6],
            [6.5, 46.7],
            [6.5, 47.6],
            [0, 47.6],
        ],
        c="photo",
        src="SIDE+HIGH",
        tol=0.4,
    ),
    look=dict(type="tonearm"),
    material="aluminium",
    colour="#c9c8c4",
    finish="satin, polished ring at its front end",
    refs=[("SIDE", "outline"), ("HIGH", "from above"), ("HERO", "polished front ring"), ("LEFT", "from the left")],
    build=["Revolve the profile.", "Thin bright ring at the front end."],
)
R0, R1 = 29.5, 128.0
P.part(
    "arm_tube",
    "Straight arm tube",
    "other",
    dict(
        dia=sd(8.9, "both edges in the side picture: 8.9 near the body, 8.8 near the nut", 0.2),
        len=sd(98.5, "from the body to the lock nut, seen length", 0.5),
    ),
    profile=dict(
        kind="revolve",
        base="its end at the arm body; runs toward the headshell",
        rz=[[0, 0], [4.45, 0], [4.45, 98.5], [0, 98.5]],
        c="photo",
        src="SIDE+HERO",
        tol=0.2,
    ),
    look=dict(type="tonearm"),
    material="aluminium (est)",
    colour="#d3d4d4",
    finish="mirror bright, polished",
    detail=["A plain straight tube; body, tube, lock nut and headshell lie on one line."],
    refs=[
        ("SIDE", "both edges, length"),
        ("HERO", "reflections"),
        ("S21", "from above on a record"),
        ("S19", "its rear end"),
        ("N52", "from above at rest"),
    ],
    build=["Cylinder."],
)
P.part(
    "tube_screw",
    "Screw under the arm tube",
    "screw",
    dict(dia=sd(3.2, tol=0.3), h=sd(1.4, tol=0.3)),
    dims=dict(pitch=sd(5.8, "the two stand one behind the other", 0.2)),
    look=dict(type="screw"),
    material="steel",
    colour="#cfd1d3",
    finish="bright, domed",
    refs=[("SIDE", "two domed heads under the tube near the lock nut")],
    build=["Domed head."],
    unknown=["kind of recess: only seen from the side"],
)
P.part(
    "body_screw",
    "Screw under the arm body",
    "screw",
    dict(dia=sd(3.6, "4.0 and 3.1 for the two in front", 0.6), h=sd(1.0, tol=0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#cfd1d3",
    finish="bright, domed",
    refs=[("SIDE", "three heads under the body")],
    build=["Domed head."],
    unknown=["kind of recess: only seen from the side"],
)
P.part(
    "rear_stub",
    "Rear shaft",
    "other",
    dict(dia=sd(13.6), len=sd(41.9, "from 17.9 to 59.8 behind the pivot", 0.8)),
    dims=dict(hole_w=rr(9.6, "opening like a D, flat side below", 0.3), gap_ring_dia=sd(14.3, tol=0.4)),
    profile=dict(
        kind="solids",
        base="rear end of the arm body; runs to the rear",
        solids=[
            dict(cyl=[12.6, 1.8], colour="#4a4b4d"),
            dict(rz=[[0, 1.7], [6.8, 1.7], [6.8, 41.4], [6.3, 41.9], [0, 41.9]]),
            dict(
                xy=[
                    [4.8, 0],
                    [4.4, 2.0],
                    [3.6, 3.1],
                    [2.4, 3.1],
                    [-2.4, 3.1],
                    [-3.6, 3.1],
                    [-4.4, 2.0],
                    [-4.8, 0],
                    [-4.4, -2.0],
                    [-3.4, -3.4],
                    [-1.8, -4.5],
                    [0, -4.8],
                    [1.8, -4.5],
                    [3.4, -3.4],
                    [4.4, -2.0],
                ],
                h=14,
                at=[0, 0, 30],
                cut=True,
            ),
        ],
        c="photo",
        src="SIDE+REAR",
        tol=0.5,
    ),
    look=dict(type="tonearm"),
    material="metal",
    colour="#bfc0bf",
    finish="satin, one black line on top as pointer for the dial",
    refs=[("SIDE", "outline"), ("REAR", "end with its hole"), ("ARMCU", "black pointer line")],
    build=["Cylinder with a D-shaped hole in its rear end.", "Black line 0.4 wide along its top in front of the dial."],
    unknown=["depth of the hole"],
)
P.part(
    "pressure_dial",
    "Stylus pressure dial",
    "dial",
    dict(dia=sd(30.0), h=sd(8.9, "from 28.6 to 37.5 behind the pivot")),
    dims=dict(front_dia=sd(15.0), knurl_h=sd(4.5)),
    profile=dict(
        kind="solids",
        base="its front end; runs to the rear",
        solids=[
            dict(rz=[[6.9, 0], [7.6, 0], [14.4, 4.2], [14.7, 4.4], [15.0, 4.6], [15.0, 8.6], [14.7, 8.9], [6.9, 8.9], [6.9, 0]])
        ],
        c="photo",
        src="SIDE",
        tol=0.3,
    ),
    look=dict(type="dial", style="knurled"),
    material="plastic",
    colour="#141416",
    finish="satin black, white scale on the slanted front, fine knurl",
    printed=["0", ".5", "1", "1.5", "2", "2.5", "3", "3.5"],
    detail=["One turn is 4 g: figures every 0.5, short ticks every 0.1.", "About 90 straight ribs round the edge (est)."],
    motion=dict(kind="rotate", axis="y", range_deg=360),
    refs=[("SIDE", "outline"), ("HERO", "figures and ticks"), ("ARMCU", "figures and ticks"), ("HIGH", "figures")],
    build=["Revolve the profile, rib the edge.", "Print the figures on the slanted face."],
)
P.part(
    "counterweight",
    "Counterweight",
    "other",
    dict(dia=sd(29.5), len=sd(19.4, "from 37.7 to 57.1 behind the pivot")),
    dims=dict(end_dia=rr(28.8, "bright rear face", 0.4), end_bevel=sd(1.9)),
    profile=dict(
        kind="solids",
        base="its front end; runs to the rear",
        solids=[dict(rz=[[6.9, 0], [14.5, 0], [14.75, 0.3], [14.75, 17.4], [14.4, 18.2], [12.7, 19.4], [6.9, 19.4], [6.9, 0]])],
        c="photo",
        src="SIDE",
        tol=0.3,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#c4c6c8",
    finish="satin silver, spun rear face",
    motion=dict(kind="screw", axis="y", travel_mm=None),
    refs=[("SIDE", "outline"), ("REAR", "rear face"), ("ARMCU", "from above"), ("HERO", "from the right")],
    build=["Revolve the profile."],
)
P.part(
    "weight_grip",
    "Grip rings of the counterweight",
    "ring",
    dict(dia=sd(30.6), h=sd(7.1, "two ribbed rows with a groove between them")),
    dims=dict(ribs=est(60, "counted on a third of the edge in the rear picture", 6)),
    profile=dict(
        kind="solids",
        base="its front end; runs to the rear",
        solids=[
            dict(
                rz=[
                    [14.7, 0],
                    [15.1, 0],
                    [15.3, 0.3],
                    [15.3, 3.1],
                    [14.9, 3.4],
                    [14.9, 3.7],
                    [15.3, 4.0],
                    [15.3, 6.8],
                    [15.1, 7.1],
                    [14.7, 7.1],
                    [14.7, 0],
                ]
            )
        ],
        c="photo",
        src="SIDE",
        tol=0.3,
    ),
    look=dict(type="ring", style="ribbed"),
    material="rubber or plastic",
    colour="#141416",
    finish="satin black, rounded ribs along the arm",
    refs=[("SIDE", "two rows"), ("REAR", "scalloped edge"), ("ARMCU", "from above")],
    build=["Ring with two rows of round ribs."],
)
P.part(
    "lock_nut",
    "Headshell lock nut",
    "ring",
    dict(dia=sd(13.6, "over the knurl", 0.3), len=sd(13.0)),
    dims=dict(body_dia=sd(12.5), knurl_h=sd(3.6)),
    profile=dict(
        kind="solids",
        base="its end toward the arm; runs toward the headshell",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [6.0, 0],
                    [6.25, 0.3],
                    [6.25, 2.6],
                    [6.7, 2.7],
                    [6.8, 3.0],
                    [6.8, 4.2],
                    [6.5, 4.5],
                    [6.8, 4.8],
                    [6.8, 6.0],
                    [6.7, 6.3],
                    [6.25, 6.4],
                    [6.25, 12.8],
                    [6.0, 13.0],
                    [0, 13.0],
                ]
            )
        ],
        c="photo",
        src="SIDE+HERO",
        tol=0.3,
    ),
    look=dict(type="locking_nut", style="knurled"),
    material="aluminium",
    colour="#cdcfd0",
    finish="satin, two knurled rows with a groove",
    motion=dict(kind="rotate", axis="y", range_deg=None),
    refs=[("SIDE", "outline"), ("HERO", "knurl close up"), ("HIGH", "from above"), ("NAMM", "in place")],
    build=["Revolve the profile, knurl the two raised rows."],
)
PLAN = [
    [-7.7, 0],
    [7.7, 0],
    [7.3, 26.5],
    [8.4, 29.6],
    [10.0, 31.4],
    [10.6, 33.5],
    [10.5, 41],
    [9.6, 46],
    [7.6, 49.8],
    [4.6, 51.7],
    [0, 52.2],
]
PLAN = PLAN + [[-a, b] for a, b in PLAN[2:-1][::-1]]
SIDEV = [
    [0, 0],
    [0, 12.9],
    [36, 12.9],
    [43, 12.3],
    [49, 11.3],
    [51.8, 10.5],
    [52.3, 9.9],
    [51.8, 9.4],
    [19, 9.3],
    [15.5, 8.5],
    [12, 7.2],
    [9, 5.2],
    [7.4, 3.2],
    [6.4, 2.4],
    [4.2, 0],
]
slot = lambda x, y, w, l: [
    [round(x + w / 2 * math.sin(rad(a)), 3), round(y + (l - w) / 2 * (1 if abs(a) >= 90 else -1) - w / 2 * math.cos(rad(a)), 3)]
    for a in list(range(-90, 91, 30)) + list(range(90, 271, 30))
]
slot = lambda x, y, w, l: [
    [round(x + w / 2 * math.cos(rad(a)), 3), round(y + (l - w) / 2 + w / 2 * math.sin(rad(a)), 3)] for a in range(0, 181, 30)
] + [[round(x + w / 2 * math.cos(rad(a)), 3), round(y - (l - w) / 2 + w / 2 * math.sin(rad(a)), 3)] for a in range(180, 361, 30)]
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(
        w=photo(21.2, "SHELLU+HERO", "nose; length taken as scale", 0.5),
        d=sd(52.2, "from the rear face to the nose", 0.4),
        h=sd(12.9, "from the lower edge of the rear block to the top"),
    ),
    dims=dict(
        plate_t=sd(3.5),
        rear_w=photo(15.4, "SHELLU", tol=0.5),
        slot_w=photo(3.3, "SHELLU", tol=0.3),
        slot_len=photo(10.6, "SHELLU", tol=0.5),
        slot_pitch=photo(12.8, "SHELLU+HERO", "standard is 12.7", 0.5),
        hole_dia=hs(7.2),
        hole_pitch=hs(9.0),
    ),
    profile=dict(
        kind="solids",
        base="lower edge of the rear block; y runs from its rear face to the nose",
        solids=[dict(xy=PLAN, h=12.9, within=dict(side=SIDEV, w=40)), dict(box=[12.8, 31, 11.4], at=[0, 16.8, -1], cut=True)]
        + [dict(cyl=[7.2, 20], at=[0, y, -2], cut=True) for y in (8.0, 17.0, 25.2)]
        + [dict(xy=slot(x, 39.8, 3.3, 10.6), h=20, at=[0, 0, -2], cut=True) for x in (-6.4, 6.4)]
        + [dict(box=[12.8, 1.0, 2.6], at=[0, y, 7.8]) for y in (21.5, 30.2)]
        + [
            dict(cyl=[11.3, 1.4], at=[0, 0, 6.4], axis=[0, -1, 0], colour="#d6d8da", metal=True),
            dict(cyl=[10.6, 0.9], at=[0, -1.4, 6.4], axis=[0, -1, 0], colour="#0c0c0d"),
            dict(cyl=[8.0, 9.0], at=[0, -2.2, 6.4], axis=[0, -1, 0], colour="#d6d8da", metal=True),
            dict(cyl=[7.0, 11.0], at=[0, 1.0, 6.4], axis=[0, 1, 0], colour="#cfe0e4", alpha=0.5),
        ],
        c="photo",
        src="SIDE+SHELLU+HERO",
        tol=0.5,
    ),
    look=dict(type="headshell"),
    material="die-cast metal",
    colour="#8f8e88",
    finish="satin grey; maker logo printed at the nose (leave blank)",
    detail=[
        "A rear block hollow from below runs into a flat plate with a wider round nose.",
        "Three round holes in a row, two slots for the cartridge screws 12.7 apart, two cross ribs below.",
        "A black rubber ring sits on its metal shank.",
        "The nose slopes down over its last 10 mm.",
    ],
    refs=[
        ("SIDE", "outline from the side"),
        ("SHELLU", "whole underside"),
        ("HERO", "top at an angle"),
        ("NAMM", "on the unit with a cartridge"),
        ("REAR", "from behind"),
    ],
    build=[
        "Plan outline, kept inside the side outline.",
        "Hollow it from below, cut holes and slots, add the ribs.",
        "Shank with a rubber ring at the rear.",
    ],
)
P.part(
    "shell_weight",
    "Headshell weight",
    "knob",
    dict(dia=sd(11.7, "side 11.8, rear 11.6"), h=sd(3.0, "from 0.4 to 3.4 above the shell")),
    dims=dict(neck_dia=sd(4.0, tol=0.8), knurl_h=sd(2.0)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [2.0, 0], [2.0, 1.0], [5.6, 1.0], [5.85, 1.3], [5.85, 2.8], [5.6, 3.0], [0, 3.0]],
        c="photo",
        src="SIDE",
        tol=0.3,
    ),
    look=dict(type="knob", style="knurled"),
    material="steel or brass, plated",
    colour="#d0d2d3",
    finish="spun top, straight knurl",
    printed=["+2g"],
    motion=dict(kind="screw", axis="z", travel_mm=None),
    detail=["Screwed into the shell from above; it also holds the finger lift. A second weight comes in the box."],
    refs=[("HERO", "top with +2g"), ("SIDE", "outline"), ("NAMM", "in place"), ("OPEN", "spare weight in the box")],
    build=["Revolve the profile, knurl the edge."],
)
P.part(
    "finger_lift",
    "Finger lift",
    "other",
    dict(
        w=hs(20.0, "beside the shell", 1.5),
        d=sd(2.9, "where it leaves the shell", 0.3),
        h=sd(5.6, "its tip stands 4 mm above the shell", 0.6),
    ),
    dims=dict(thick=est(1.3, "thin bent strip", 0.4), tip_w=sd(2.0, tol=0.4)),
    profile=dict(
        kind="solids",
        base="1.6 below the top of the shell; x runs outward",
        solids=[
            dict(pts=[[0, 0], [7, 0.1], [13, 1.4], [20.0, 4.6], [19.6, 5.6], [12.6, 2.7], [6.8, 1.4], [0, 1.3]], d=2.9, round=0.4)
        ],
        c="photo",
        src="SIDE+HERO+NAMM",
        tol=1,
    ),
    look=dict(type="headshell"),
    material="metal",
    colour="#8f8e88",
    finish="satin grey",
    refs=[
        ("NAMM", "from the front, curved upward"),
        ("SIDE", "seen on its end"),
        ("SHELLU", "from below"),
        ("HERO", "edge of the strip"),
    ],
    build=["Bent strip, a little narrower at the tip."],
)
WR = lambda x0, z0, x1, col: [
    dict(
        path=[[x0, 9, z0], [x0 * 0.6, 15, 5.4], [-x0 * 0.8 + 0.4, 23, 5.2], [x1 * 0.9, 31, 4.6], [x1, 38, 2.8]],
        dia=1.25,
        colour=col,
    ),
    dict(box=[1.9, 5.0, 1.5], r=0.3, at=[x1, 40.6, 1.6], colour="#d5d2c4", metal=True),
]
P.part(
    "lead_wires",
    "Four lead wires",
    "cable",
    dict(dia=photo(1.25, "SHELLU", tol=0.2), len=photo(32.0, "SHELLU", "from the shank to the clips", 3)),
    dims=dict(clip_len=photo(5.0, "SHELLU", tol=0.6)),
    profile=dict(
        kind="solids",
        base="lower edge of the rear block of the shell",
        solids=[
            w
            for a, b, c, col in (
                (-2.4, 8.2, -3.6, "#f0ede4"),
                (2.4, 8.2, -1.2, "#c8302e"),
                (-2.4, 4.6, 1.2, "#2c5f9e"),
                (2.4, 4.6, 3.6, "#2f8a4a"),
            )
            for w in WR(a, b, c, col)
        ],
        c="photo",
        src="SHELLU+SIDE",
        tol=2,
    ),
    look=dict(type="cable"),
    material="stranded wire, plated clips",
    colour="#2c5f9e",
    finish="white, red, blue and green",
    detail=["They hang free: no cartridge is supplied."],
    refs=[("SHELLU", "four colours, twisted, clips"), ("SIDE", "hanging below the shell"), ("REAR", "from behind")],
    build=["Four soft curves; hide the clips when a cartridge is shown."],
)
P.part(
    "skate_wire",
    "Anti-skating wire hook",
    "other",
    dict(w=two(9.5, tol=1), d=two(3.0, tol=1), h=two(7.6, tol=1), dia=two(1.9, "thickness of the wire", 0.3)),
    profile=dict(
        kind="solids",
        base="middle of the arm at the pivot",
        solids=[
            dict(
                path=[
                    [-5.0, 27.6, 1.0],
                    [-9.5, 27.0, 1.4],
                    [-14.5, 26.0, 1.2],
                    [-17.6, 25.6, -0.8],
                    [-18.7, 26.0, -3.6],
                    [-18.9, 26.4, -6.4],
                ],
                dia=1.9,
            )
        ],
        c="photo",
        src="HIGH+ARMCU+LEFT",
        tol=1.2,
    ),
    look=dict(type="tonearm"),
    material="steel wire",
    colour="#d2d2ce",
    finish="bright",
    detail=["A bent wire that sticks out of the front ring of the arm body to the left and points down behind the lifter bar."],
    refs=[("ARMCU", "whole hook"), ("HIGH", "from the front"), ("HERO", "from the right"), ("LEFT", "from the left")],
    build=["Sweep a 1.9 mm circle along the path."],
)
P.part(
    "lifter_bar",
    "Arm lifter bar",
    "other",
    dict(w=two(25.5, tol=1), d=two(39.5, tol=1), h=sd(4.8, "from 20.5 to 25.3", 0.4)),
    dims=dict(
        radius=two(31.5, "middle line round the arm pivot", 0.8),
        from_deg=two(201, "round end", tol=3),
        to_deg=two(287, "round end", tol=3),
        bar_w=two(4.2, tol=0.6),
        bead_dia=est(3.4, "rubber bead on the bar, read from its bright lines", 0.6),
        peg_dia=est(5.0, "half of it is hidden by the bar", 1),
        peg_top_h=two(23.9, "above the top face", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="19.3 above the top face; the point is the arm pivot",
        solids=[
            dict(xy=arc(29.4, 33.6, 204.0, 284.0), h=1.9, at=[0, 0, 2.6], round=0.6),
            dict(path=[[round(31.5 * az(a)[0], 2), round(31.5 * az(a)[1], 2), 4.3] for a in range(204, 285, 4)], dia=3.4),
        ]
        + [dict(ball=3.4, at=[round(31.5 * az(a)[0], 2), round(31.5 * az(a)[1], 2), 2.6]) for a in (204, 284)]
        + [
            dict(cyl=[5.0, 4.9], at=[-26.8, -0.5, -0.3], round=0.4),
            dict(cyl=[7.6, 5.4], at=[-17.8, 21.6, 0]),
            dict(xy=[[-20.5, 18.5], [-14.8, 20.0], [-16.2, 27.5], [-24.0, 24.0]], h=2.6, at=[0, 0, 1.6]),
        ],
        c="photo",
        src="SIDE+HIGH+ARMCU",
        tol=0.8,
    ),
    look=dict(type="arm_lift"),
    material="plastic, rubber on top",
    colour="#131315",
    finish="satin black",
    motion=dict(kind="lift", axis="z", travel_mm=est(6, "usual lifter", 2)),
    refs=[
        ("ARMCU", "curved bar and its screw"),
        ("HIGH", "from the front"),
        ("SIDE", "height and neck"),
        ("LEFT", "from the left"),
    ],
    detail=[
        "A round rubber bead lies on a flat curved holder; both ends are round.",
        "A short black peg stands inside the bar near its rear end.",
    ],
    build=["Curved bar round the arm pivot on a short neck."],
)
P.part(
    "lifter_screw",
    "Lifter screw",
    "screw",
    dict(dia=two(4.6, tol=0.6), h=est(1.4, "head on the neck of the bar", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#161618",
    finish="black, cross recess",
    refs=[("ARMCU", "head beside the arm"), ("LEFT", "the same")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
P.part(
    "lift_lever",
    "Lifter lever",
    "lever",
    dict(dia=sd(5.0, "knob", 0.2), len=two(40.2, "from the slot to the end of the knob", 0.8)),
    dims=dict(rod_dia=sd(2.0, tol=0.3), knob_len=sd(10.6, tol=0.5)),
    profile=dict(
        kind="solids",
        base="in the slot; runs along the rod",
        solids=[dict(cyl=[2.0, 31]), dict(rz=[[0, 29.4], [1.6, 29.4], [2.5, 30.0], [2.4, 39.8], [2.1, 40.2], [0, 40.2]])],
        c="photo",
        src="SIDE+HIGH+HERO",
        tol=0.5,
    ),
    look=dict(type="cue_lever"),
    material="steel",
    colour="#cfcdc6",
    finish="bright",
    motion=dict(kind="rotate", axis="x", range_deg=est(60, "length of its slot", 20), positions=["down", "up"]),
    refs=[("SIDE", "length and slope"), ("HIGH", "from the front"), ("HERO", "knob end"), ("ARMCU", "rod and slot")],
    build=["Rod with a turned knob."],
)
P.part(
    "skate_dial",
    "ANTI-SKATING dial",
    "dial",
    dict(dia=sd(22.6, "lower edge", 0.5), h=rr(5.5, "from 15.7 to 21.2")),
    dims=dict(
        top_dia=rr(18.6, tol=0.4), dimples=12, dimple_dia=sd(3.1, tol=0.3), dish_dia=two(5.5, "soft hollow in the middle", 0.6)
    ),
    profile=dict(
        kind="solids",
        base="15.7 above the top face",
        solids=[dict(rz=[[0, 0], [11.1, 0], [11.3, 0.4], [9.6, 5.0], [9.1, 5.5], [0, 5.5]])]
        + dimples(12, 12.5, 3.4, 5.6, 15)
        + [dict(ball=16.0, at=[0, 0, 5.0], cut=True)],
        c="photo",
        src="REAR+SIDE+HERO",
        tol=0.4,
    ),
    look=dict(type="dial"),
    material="plastic",
    colour="#19191b",
    finish="satin black, white scale 0 to 3, round hollows in the edge",
    printed=["ANTI-SKATING", "0", "1", "2", "3"],
    motion=dict(kind="rotate", axis="z", range_deg=two(202, "from 0 to 3", 6)),
    refs=[("HERO", "face and hollows"), ("HIGH", "face"), ("ARMCU", "face"), ("REAR", "outline"), ("SIDE", "outline")],
    build=["Revolve the profile, press in the hollows."],
)
P.part(
    "height_lock",
    "Arm height lock",
    "knob",
    dict(dia=sd(8.9, tol=0.3), h=rr(3.4, "from 11.2 to 14.6")),
    dims=dict(lever_len=sd(13.0, "from the middle to its end, plan", 1.5), lever_w=est(4.5, "seen only from its side", 1)),
    profile=dict(
        kind="solids",
        base="11.2 above the top face; the lever runs along x",
        solids=[dict(cyl=[8.9, 3.4], bevel=0.4), dict(box=[11.5, 4.5, 2.8], r=1.2, at=[8.6, 0, 0.3])],
        c="photo",
        src="SIDE+REAR",
        tol=0.6,
    ),
    look=dict(type="knob"),
    material="plastic",
    colour="#151517",
    finish="satin black",
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "usual lock lever", 25)),
    refs=[("SIDE", "round part and lever"), ("REAR", "from behind"), ("HERO", "round top"), ("ARMCU", "end of the lever")],
    build=["Low round knob with a flat lever."],
)
P.part(
    "rest_post",
    "Post of the arm rest",
    "other",
    dict(dia=sd(6.1), h=sd(8.4, "from 18.6 to 27.0", 0.4)),
    look=dict(type="arm_rest"),
    material="plastic or painted metal",
    colour="#131315",
    finish="satin black",
    refs=[("SIDE", "post in its boss"), ("ARMCU", "post in its boss")],
    build=["Cylinder."],
)
BR = 26.8  # underside of the rest above the top face
up = lambda L: [[a, round(b - 25.7, 2)] for a, b in L]
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(
        w=photo(16.0, "S19+FRONT+HERO", "low end 7.4 left of the post, upright to 8.6 right of it", 1),
        d=sd(6.3),
        h=sd(21.2, "from 26.8 to 48.0", 0.5),
    ),
    dims=dict(
        window_w=sd(2.6), window_h=sd(3.9), top_d=sd(5.0), cradle_w=photo(8.6, "S19", "round trough for the 8.9 mm tube", 0.8)
    ),
    profile=dict(
        kind="solids",
        base="26.8 above the top face; x from the middle of its post",
        solids=[
            dict(
                pts=up(
                    [
                        [-7.4, 33.2],
                        [-7.4, 29.5],
                        [-5.5, 27.0],
                        [-3.0, 25.7],
                        [3.0, 25.7],
                        [6.0, 27.0],
                        [8.2, 30.5],
                        [8.6, 36.0],
                        [8.3, 46.4],
                        [7.8, 46.9],
                        [6.3, 46.9],
                        [5.7, 46.4],
                        [5.2, 36.0],
                        [4.9, 33.6],
                        [3.6, 30.7],
                        [1.6, 29.2],
                        [-1.6, 29.2],
                        [-3.4, 30.4],
                        [-4.4, 33.2],
                    ]
                ),
                d=6.3,
                round=0.4,
            ),
            dict(box=[8, 2.6, 3.9], at=[7.0, 0, 15.0], cut=True),
            dict(box=[1.6, 2.6, 13], at=[8.2, 0, 4.4], cut=True),
        ],
        c="photo",
        src="SIDE+S19+FRONT+HERO",
        tol=1,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#151517",
    finish="satin black",
    detail=["A cradle like a J: a low square end to the left, a tall slotted upright to the right, a round trough between them."],
    refs=[
        ("S19", "open, from above"),
        ("S21", "open, from the front"),
        ("SIDE", "upright with its window"),
        ("HERO", "closed round the arm"),
        ("FRONT", "closed, from the front"),
        ("LEFT", "from the left"),
    ],
    build=["Pull the J outline to 6.3 mm, cut the slot and the window."],
)
CL = [
    [round(-0.2 + q0 * math.sin(math.radians(a)), 2), round(8.05 + q0 * math.cos(math.radians(a)), 2)]
    for q0, rng in ((6.6, range(-95, 71, 11)), (4.75, range(70, -96, -11)))
    for a in rng
]
P.part(
    "arm_clip",
    "Clip of the arm rest",
    "other",
    dict(
        w=photo(14.5, "HERO+S21", tol=1.2), d=est(3.6, "a little narrower than the rest", 1), h=photo(8.0, "HERO+SIDE", tol=1.2)
    ),
    dims=dict(inner_r=est(4.75, "lies round the 8.9 mm tube", 0.4), strap_t=photo(1.9, "HERO", tol=0.6)),
    profile=dict(
        kind="solids",
        base="the underside of the rest, 26.8 above the top face; shown closed over the arm",
        solids=[dict(pts=CL, d=3.6, round=0.3), dict(box=[3.2, 3.6, 2.4], at=[6.6, 0, 9.0], r=0.3)],
        c="photo",
        src="HERO+S21+FRONT",
        tol=1.2,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#151517",
    finish="satin black",
    motion=dict(
        kind="rotate", axis="y", range_deg=est(120, "open it stands to the right of the rest", 20), positions=["closed", "open"]
    ),
    refs=[
        ("HERO", "closed over the tube"),
        ("S21", "open, a round hook"),
        ("S19", "open, from above"),
        ("N52", "closed, from above"),
    ],
    build=["Curved strap that hooks over the low end of the rest."],
)

# ---- under the platter -----------------------------------------------------------------------------------------------
import math

ring = lambda r, n=144, x=0, y=0: [
    [round(x + r * math.sin(2 * math.pi * k / n), 3), round(y - r * math.cos(2 * math.pi * k / n), 3)] for k in range(n)
]
star = lambda x, y: [
    [round(x + r * math.sin(math.radians(a)), 3), round(y - r * math.cos(math.radians(a)), 3)]
    for k in range(6)
    for r, a in ((3.4, 60 * k + 12), (3.4, 60 * k + 48), (4.9, 60 * k + 52), (4.9, 60 * k + 68))
]
P.part(
    "platter_deck",
    "Deck under the platter",
    "plate",
    dict(dia=deck(335.5, "outer edge of the groove", 2), h=deck(8.4, "groove 8.0 deep and its floor", 0.8)),
    dims=dict(
        opening_dia=deck(335.5, tol=2),
        groove_inner_dia=deck(291.0, "288 at the front, 293 at the sides", 3),
        groove_depth=deck(8.0, tol=0.6),
        motor_hole_dia=photo(102.3, "S08+MOTOR", "circle fit", 1.5),
        star_w=mot(9.8, tol=1),
    ),
    profile=dict(
        kind="solids",
        base="floor of the groove",
        solids=[
            dict(xy=ring(167.75), holes=[ring(51.15)], h=0.4),
            dict(xy=ring(145.5), holes=[ring(51.15), star(-70.3, -64.8), star(-93.1, 1.6)], h=8.0, at=[0, 0, 0.4]),
        ],
        c="photo",
        src="S08",
        tol=2,
    ),
    look=dict(type="plate"),
    material="aluminium",
    colour="#2b2b2c",
    finish="brushed along the width, black, the same as the top plate; walls of the groove black and glossy",
    detail=[
        "A groove about 22 wide and 8.0 deep runs round it; the edge of the platter turns above it.",
        "Small star-shaped openings: two on the disc (drawn), two more on its left edge (57, 99) and (35, 164), and two 2 mm holes in the groove (141, 28) and near the front (126, 335).",
    ],
    refs=[
        ("S08", "whole deck with the platter off"),
        ("OPEN", "the same, sister unit"),
        ("MOTOR", "screws and round opening close up"),
    ],
    build=["Thin floor ring, disc on it, both open round the motor.", "Fits into the round opening of the top plate."],
    unknown=["one pressed sheet or two pieces"],
)
P.part(
    "deck_screw",
    "Motor screw",
    "screw",
    dict(dia=deck(6.5, tol=0.6), h=mot(3.5, "height of the heads solved with the camera", 0.8)),
    dims=dict(cross_w=mot(4.0, tol=0.7), pitch=deck(97.7, "they stand on a square", 0.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.5, 3.5], bevel=0.7),
            dict(box=[4.0, 1.0, 3], at=[0, 0, 2.0], turn=20, cut=True),
            dict(box=[1.0, 4.0, 3], at=[0, 0, 2.0], turn=20, cut=True),
        ],
        c="photo",
        src="MOTOR",
        tol=0.6,
    ),
    look=dict(type="screw", drive="cross"),
    material="steel",
    colour="#101011",
    finish="black, glossy pan head with a cross recess",
    refs=[("MOTOR", "close up"), ("S08", "places"), ("OPEN", "places")],
    build=["Pan head with a cross recess."],
)
COIL = [
    dict(
        box=[16.4, 7.0, 12.1],
        r=1.2,
        at=[round(35.6 * math.sin(math.radians(30 * k)), 2), round(-35.6 * math.cos(math.radians(30 * k)), 2), 6.0],
        turn=30 * k,
        colour="#7fae3c",
    )
    for k in range(12)
]
P.part(
    "stator",
    "Motor stator",
    "other",
    dict(
        dia=photo(78.8, "S08+MOTOR", "79.7 and 78.4", 1.2),
        h=est(23.1, "top 1.5 above the plate; the circuit board under it is seen but its depth is not measured", 3),
    ),
    dims=dict(
        hole_dia=mot(40.8, tol=1.2),
        step_dia=mot(58.8, tol=1.2),
        coil_w=mot(16.4),
        coil_h=mot(12.1, tol=1.2),
        coils=est(12, "four are seen 29.6 degrees apart, so 12 on the round"),
        slot_w=mot(2.0, tol=0.5),
        screw_circle_dia=mot(52.4, "26.0, 26.2 and 26.3 from the middle", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="21.6 below the top face",
        solids=[
            dict(xy=ring(50), holes=[ring(9.2)], h=1.6, colour="#0f5a3c"),
            dict(cyl=[66, 17.5], at=[0, 0, 1.6], colour="#1a1a1b"),
            dict(
                rz=[
                    [20.4, 19.4],
                    [39.4, 19.4],
                    [39.4, 22.4],
                    [38.7, 23.1],
                    [29.4, 23.1],
                    [28.8, 22.5],
                    [21.0, 22.5],
                    [20.4, 21.9],
                    [20.4, 19.4],
                ],
                colour="#1b1b1d",
            ),
            dict(cyl=[40.8, 40], at=[0, 0, 6.6], cut=True),
            dict(cyl=[19.5, 40], at=[0, 0, -2], cut=True),
            dict(rz=[[10.4, 6.6], [16.4, 6.6], [16.4, 7.4], [10.4, 7.4], [10.4, 6.6]], colour="#e8ebe6"),
        ]
        + COIL
        + [
            dict(cyl=[4.4, 1.2], at=[x, y, 22.4], colour="#d6d8da", metal=True)
            for x, y in ((7.0, -25.2), (-25.5, 6.0), (18.2, 18.9))
        ],
        c="photo",
        src="MOTOR",
        tol=1.5,
    ),
    look=dict(type="motor"),
    material="plastic ring, wound coils with green covers, circuit board",
    colour="#1b1b1d",
    finish="matt black ring, glossy light green coil covers, dark green board",
    detail=[
        "A narrow slot in the black ring stands between each pair of coils.",
        "A white plastic washer lies at the bottom of the funnel.",
        "Three bright cross-head screws hold the ring.",
    ],
    refs=[("MOTOR", "close up"), ("S08", "in the unit"), ("OPEN", "from above")],
    build=["Board, twelve coil covers, black ring with a step, washer, screws."],
    unknown=["small parts on the board", "depth of the board"],
)
P.part(
    "shaft",
    "Platter shaft",
    "other",
    dict(dia=mot(18.4, "steel bearing", 0.8), h=mot(46.0, "from the bearing at -27.6, the lowest place seen, up to 18.4", 1.5)),
    dims=dict(
        pin_dia=photo(7.1, "S08+MOTOR", "7.15 in both; 6.9 in the rear picture", 0.3),
        taper_top_dia=photo(10.6, "S08+MOTOR", "10.8 and 10.4", 0.5),
        taper_bottom_dia=photo(11.8, "S08+MOTOR", "11.5 and 12.1", 0.5),
        taper_h=mot(24.3, tol=1.2),
    ),
    profile=dict(
        kind="solids",
        base="27.6 below the top face",
        solids=[
            dict(cyl=[18.4, 15.2], bevel=0.8, colour="#a9acae", metal=True),
            dict(
                rz=[[0, 15.2], [6.0, 15.2], [6.0, 19.6], [5.9, 19.9], [5.3, 43.3], [4.9, 43.9], [0, 43.9], [0, 15.2]],
                colour="#b98a4a",
                metal=True,
            ),
            dict(cyl=[7.0, 2.3], at=[0, 0, 43.7], colour="#cfd1d3", metal=True),
        ],
        c="photo",
        src="MOTOR+S08",
        tol=1.2,
    ),
    look=dict(type="spindle"),
    material="brass cone on a steel bearing",
    colour="#b98a4a",
    finish="turned brass, zinc grey bearing",
    detail=["The platter sits on the brass cone; the polished pin above it is the centre spindle."],
    refs=[("MOTOR", "close up"), ("S08", "in the unit"), ("OPEN", "in the unit")],
    build=["Bearing, slim brass cone, pin."],
)

# ---- in the box ------------------------------------------------------------------------------------------------------
loop = lambda L, w1, w2, z, k=1: [
    [
        round(L / 2 * math.cos(t), 2),
        round((w2 if math.cos(t) > 0 else w1) / 2 * k * math.sin(2 * t) * 0.98, 2),
        z + 1.2 * math.sin(t),
    ]
    for t in [2 * math.pi * i / 48 for i in range(49)]
]
P.part(
    "rca_cable",
    "RCA cable, two plugs at each end",
    "cable",
    dict(
        w=deck(193, "folded bundle", 6), d=deck(73, "widest place of the bundle", 5), h=est(18, "two to three layers of cable", 6)
    ),
    dims=dict(
        cable_dia=deck(4.8, tol=0.8),
        plug_len=deck(49, "49.4 white, 48.3 red", 3),
        plug_dia=deck(14.5, "round boot; read 17 slanted", 3),
        pin_len=deck(10, tol=2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(path=loop(188, 50, 66, 2.6 + 4.6 * i, 1 - 0.1 * i), dia=4.8) for i in range(3)]
        + [dict(cyl=[12.5, 38], at=[30, y, 8], axis=[1, 0.15, 0], colour=c) for y, c in ((-22, "#d8202c"), (4, "#ece8dc"))]
        + [dict(cyl=[9.5, 8], at=[68, y, 8], axis=[1, 0.15, 0], colour="#c9a24a", metal=True) for y in (-16.3, 9.7)],
        c="photo",
        src="S08",
        tol=6,
    ),
    look=dict(type="cable"),
    material="rubber cable, gold-plated plugs",
    colour="#101011",
    finish="satin black, red and white ribbed boots",
    refs=[("S08", "folded, beside the unit"), ("OPEN", "folded, sister unit")],
    build=["Fold as drawn, or model it straight."],
    unknown=["length"],
)
P.part(
    "power_cord",
    "Power cord",
    "cable",
    dict(w=deck(224, "folded bundle", 7), d=deck(69, "widest place", 5), h=est(26, "layers of cable and the plug", 7)),
    dims=dict(
        cable_dia=deck(6.9, tol=0.8), connector_w=deck(22, "C13 connector, slanted view", 4), connector_l=deck(25.5, tol=4)
    ),
    profile=dict(
        kind="solids",
        solids=[dict(path=loop(217, 52, 62, 3.6 + 6.8 * i, 1 - 0.12 * i), dia=6.9) for i in range(3)]
        + [dict(box=[25.5, 22, 16], r=2, at=[60, 0, 2]), dict(cyl=[36, 14], at=[-66, 0, 3])],
        c="photo",
        src="S08",
        tol=7,
    ),
    look=dict(type="cable"),
    material="rubber",
    colour="#0e0e0f",
    finish="satin black",
    detail=["IEC C13 connector at one end; European earthed plug at the other end in this set. Other regions get another plug."],
    refs=[("S08", "folded, beside the unit"), ("OPEN", "folded, plug seen")],
    build=["Fold as drawn, or model it straight."],
    unknown=["length", "shape of the wall plug under the loops"],
)
P.part(
    "guide_paper",
    "Printed guide",
    "other",
    dict(w=deck(147, "A5 is 148", 4), d=deck(214, "A5 is 210", 6), h=est(1.0, "a thin stapled booklet", 0.6)),
    profile=dict(kind="solids", solids=[dict(box=[147, 214, 1.0])], c="photo", src="S08", tol=5),
    look=dict(type="paper"),
    material="paper",
    colour="#f4f4f2",
    finish="white, small black print (leave blank)",
    refs=[("S08", "front page"), ("OPEN", "front page")],
    build=["Thin white sheet."],
)
P.part(
    "card",
    "Software card",
    "other",
    dict(w=deck(150.4, tol=3), d=deck(103.9, tol=3), h=est(0.35, "postcard", 0.15)),
    profile=dict(kind="solids", solids=[dict(box=[150.4, 103.9, 0.35])], c="photo", src="S08", tol=3),
    look=dict(type="paper"),
    material="card",
    colour="#c96a35",
    finish="glossy print with a partner logo: leave blank",
    refs=[("S08", "front"), ("OPEN", "front")],
    build=["Thin card."],
)

# ---- placement: case and rear ----------------------------------------------------------------------------------------
P.place("top_plate", "cover", MX, MY, rr(Z(-7.9)))
P.place("case", "body", MX, MY, rr(Z(-29.6)))
P.place("lower_chassis", "lower", MX, photo(175.75, "HERO", tol=3), rr(Z(-68.9)), parent="body")
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot", f"foot_{n}", a, b, 0, parent="lower")
    P.place("foot_neck", f"foot_{n}.neck", a, b, rr(13.5, tol=0.6), parent=f"foot_{n}")
    P.place("foot_block", f"foot_{n}.block", a, b, rr(Z(-68.4)), parent="lower")
P.place("bay_left", "rear.panel_left", rr(292.65), BAY + 1.5, rr(Z(-41.9)), face="rear", parent="lower")
P.place("bay_right", "rear.panel_right", rr(150.85), BAY + 1.5, rr(Z(-41.9)), face="rear", parent="lower")
R = lambda p, i, x, z, n, **k: P.put(p, i, (rr(x), rr(Z(z))), "rear", n, face="rear", face_y=float(BAY), **k)
R("rca", "rear.output_r", 329.6, -39.6, "Output R", label="R", group_label="OUTPUT")
R("rca", "rear.output_l", 315.7, -39.6, "Output L", label="L", group_label="OUTPUT")
R("lift_switch", "rear.ground_lift", 291.3, -40.8, "Phono ground lift", label="PHONO GROUND LIFT")
R("phono_switch", "rear.phono_line", 272.5, -43.5, "PHONO/LINE switch", label="PHONO LINE")
R("brake_knob", "rear.brake", 254.9, -39.1, "BRAKE", label="BRAKE")
R("ac_inlet", "rear.ac_in", 178.5, -40.9, "AC IN", label="AC IN")
R("power_switch", "rear.power", 112.1, -40.7, "POWER", label="POWER")
for n, x, z in ((1, 322.4, -32.2), (2, 243.2, -41.0)):
    P.place("panel_screw", f"rear.panel_screw_{n}", rr(x), BAY, rr(Z(z)), face="rear", parent="rear.panel_left")
for n, x in ((1, 198.4), (2, 159.1)):
    P.place("inlet_screw", f"rear.inlet_screw_{n}", rr(x), BAY - 2.4, rr(Z(-40.9)), face="rear", parent="rear.panel_right")
P.place("rating_label", "rear.rating_label", rr(184.45), rr(0.95, tol=0.4), rr(Z(-16.35)), face="rear", parent="body")
P.place("serial_label", "rear.serial_label", rr(146.7), rr(1.05, tol=0.4), rr(Z(-16.3)), face="rear", parent="body")

# ---- placement: deck -------------------------------------------------------------------------------------------------
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=Z(0.4),
    rim=dict(
        bottom_r=166.0,
        bottom_h=0.4,
        lip_r=164.45,
        cone_bottom_h=2.45,
        cone_top_r=152.0,
        cone_top_h=12.78,
        chamfer_top_r=149.5,
        top_h=16.1,
    ),
    strobe=dict(
        rows=[dict(r_top_view=r, count=n, dot_mm=t, first_deg=ph) for r, n, ph, z, b, t in ROWS],
        rise_mm=RISE,
        lit="blue from the housing at the front left",
    ),
    slipmat=dict(dia=295.4, top_h=17.9, thickness=1.8, color="#242527"),
)
P.place("slip_mat", "deck.slip_mat", CX, CY, rr(Z(16.1), tol=0.4), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=Z(17.9))
SX, SY = joint(30.15, "circle fitted in the pictures of both models", 0.2), joint(
    325.05, "circle fitted in the pictures of both models", 0.3
)
P.place("start_ring", "deck.start_ring", SX, SY, H - 1.5)
P.put("start_cap", "deck.start_stop", (SX, SY), "deck", "START/STOP", cap_text="START/STOP rev", hole_dia=31.0, bezel_dia=35.8)
P.place("small_ring", "deck.speed_ring", joint(68.6), joint(330.1), H - 1.4)
P.put("small_button", "deck.speed", (joint(68.6), joint(330.1)), "deck", "SPEED", label="SPEED")
for n, a in ((33, 61.65), (45, 68.6), (78, 75.6)):
    P.put("led_hole", f"deck.led_{n}", (joint(a), joint(316.2)), "deck", f"Speed light {n}", label=str(n), light_color="#5fc8ff")
P.put("strobe_pod", "deck.strobe_light", (tri(29.7), tri(282.45)), "deck", "Strobe light", light_color="#2f9dff")
P.place("light_seat", "deck.target_light_seat", joint(259.4, tol=0.4), joint(336.6, tol=0.5), H - 1.2)
P.put(
    "target_light",
    "deck.target_light",
    (joint(259.4, tol=0.4), joint(336.6, tol=0.5)),
    "deck",
    "Target light",
    raised=True,
    h_up=32.5,
    light_color="#e9f4ff",
)
P.place("ep_seat", "deck.ep_seat", joint(33.7, tol=0.4), joint(35.5, tol=0.4), H - 5.0)
P.put(
    "ep_adapter",
    "deck.ep_adapter",
    (joint(33.7, tol=0.4), joint(35.4, "the disc lies loose in its well", 0.5)),
    "deck",
    "Record adapter",
    z_base=float(H) - 5.0 + 0.9,
)
P.put("small_button", "pitch.select", (joint(422.35), joint(184.8)), "pitch", "PITCH SELECT", label="PITCH SELECT")
P.place("small_ring", "pitch.select_ring", joint(422.35), joint(184.8), H - 1.4)
for n, a in ((8, 415.35), (25, 422.4), (50, 429.4)):
    P.put(
        "led_hole",
        f"pitch.led_{n}",
        (joint(a), joint(170.75)),
        "pitch",
        f"Pitch range light {n}",
        label=str(n),
        light_color="#5fc8ff",
    )
P.place("fader_slot", "pitch.slot", joint(422.35), joint(267.65), H - 7.0)
P.put(
    "pitch_cap",
    "pitch.fader",
    (joint(422.35), joint(267.65, "in the middle")),
    "pitch",
    "Pitch fader",
    slot=dict(x=422.35, y0=212.7, y1=322.6, w=2.8),
    travel_mm=99.85,
    range="+-8, 25 or 50 %",
    orientation="vertical",
    z_base=Z(2.0),
)

P.place("platter_deck", "cover.platter_deck", deck(WX, tol=1.5), deck(WY, tol=1.5), H - 8.4, parent="cover")
P.place("stator", "motor.stator", mot(WX), mot(WY), H - 21.6, parent="body")
P.place("shaft", "motor.shaft", mot(CX), mot(CY), H - 27.6, parent="motor.stator")
for n, x, y in (("rl", 131.15, 127.8), ("rr", 228.85, 127.8), ("fl", 131.15, 225.5), ("fr", 228.85, 225.5)):
    P.place(
        "deck_screw",
        f"motor.screw_{n}",
        deck(x, "square of 97.7 round the platter centre", 1.5),
        deck(y, "square of 97.7 round the platter centre", 1.5),
        H,
        parent="cover.platter_deck",
        face="top",
    )
for q, i, x, y in (
    ("rca_cable", "box.rca_cable", 600, 60),
    ("power_cord", "box.power_cord", 600, 160),
    ("guide_paper", "box.guide", 560, 330),
    ("card", "box.card", 730, 330),
):
    P.place(q, i, est(x, "loose, laid beside the unit", 50), est(y, "loose, laid beside the unit", 50), 0, shown=False)

# ---- placement: tonearm ----------------------------------------------------------------------------------------------
on = lambda p, i, x, y, z, t=0.5, **k: P.place(
    p, i, two(round(float(x), 2), tol=t), two(round(float(y), 2), tol=t), rr(round(float(H) + float(z), 2), tol=t), **k
)
V3, N3, HS3 = (V[0], V[1], -DIP), (-V[0], -V[1], DIP), (HS[0], HS[1], -DIP)
at_ = lambda r: (*arm(r), float(ZA) - DIP * r)
on("ring_seat", "tonearm.ring_seat", PX, PY, -0.8)
on("height_ring", "tonearm.height_ring.ring", PX, PY, 0)
on("arm_base", "tonearm.base", PX, PY, 10.0, parent="tonearm.height_ring.ring")
on("bearing_dish", "tonearm.bearing_dish", PX, PY, 19.0, parent="tonearm.gimbal")
on("arm_bracket", "tonearm.bracket", PX, PY, 10.9, rot=YOKE - 90, parent="tonearm.base")
on("crown_screw", "tonearm.pivot_screw_top", PX, PY, 56.6, rot=25, parent="tonearm.bracket", face="top")
on("gimbal", "tonearm.gimbal", PX, PY, 22.3, rot=GIM - 90, parent="tonearm.bracket")
for n, s in (("r", 1), ("l", -1)):
    on(
        "crown_screw",
        f"tonearm.pivot_screw_{n}",
        float(PX) + s * 21.1 * U[0],
        float(PY) + s * 21.1 * U[1],
        ZA,
        axis=(s * U[0], s * U[1], 0),
        rot=30,
        parent="tonearm.gimbal",
    )
on("arm_body", "tonearm.body", *at_(-17.9), axis=V3, parent="tonearm.gimbal")
on("arm_tube", "tonearm.tube", *at_(R0), axis=V3, parent="tonearm.body")
on("rear_stub", "tonearm.rear_shaft", *at_(-17.9), axis=N3, parent="tonearm.body")
for n, q0 in ((1, 117.8), (2, 123.6)):
    on("tube_screw", f"tonearm.tube_screw_{n}", *arm(q0), float(ZA) - DIP * q0 - 4.35, axis=(0, 0, -1), parent="tonearm.tube")
for n, q0, dz in ((1, 19.3, 6.75), (2, 14.6, 7.0), (3, -12.9, 7.3)):
    on("body_screw", f"tonearm.body_screw_{n}", *arm(q0), float(ZA) - DIP * q0 - dz, axis=(0, 0, -1), parent="tonearm.body")
on("pressure_dial", "tonearm.pressure_dial", *at_(-28.6), axis=N3, parent="tonearm.counterweight")
on("counterweight", "tonearm.counterweight", *at_(-37.7), axis=N3, parent="tonearm.rear_shaft")
on("weight_grip", "tonearm.weight_grip", *at_(-48.0), axis=N3, parent="tonearm.counterweight")
on(
    "lock_nut",
    "tonearm.lock_nut.nut",
    float(RING[0]) - 4.5 * HS[0],
    float(RING[1]) - 4.5 * HS[1],
    ZH,
    axis=HS3,
    parent="tonearm.tube",
)
zs = float(ZH) - 6.4
on("headshell", "tonearm.headshell.shell", *shp(0, 0), zs, rot=SHELL - 180, parent="tonearm.lock_nut.nut")
on("shell_weight", "tonearm.headshell.weight", *shp(0, 32.8), zs + 13.3, parent="tonearm.headshell.shell")
on(
    "finger_lift",
    "tonearm.headshell.finger_lift",
    *shp(6.6, 25.4),
    zs + 11.3,
    t=1,
    rot=SHELL - 180,
    parent="tonearm.headshell.shell",
)
on("lead_wires", "tonearm.headshell.wires", *shp(0, 0), zs, rot=SHELL - 180, t=1, parent="tonearm.headshell.shell")
on("skate_wire", "tonearm.anti_skating.wire", PX, PY, ZA, t=1, rot=-5.6, parent="tonearm.body")
on("lifter_bar", "tonearm.arm_lifter.bar", PX, PY, 19.3, parent="tonearm.base")
on("lifter_screw", "tonearm.arm_lifter.screw", 359.6, 113.1, 24.7, face="top", parent="tonearm.arm_lifter.bar")
TIP, FOOT_ = (411.1, 144.9, 31.4), (398.1, 112.8, 11.3)
on("lift_lever", "tonearm.lifter_lever.lever", *FOOT_, axis=tuple(a - b for a, b in zip(TIP, FOOT_)), parent="tonearm.base")
on("skate_dial", "tonearm.anti_skating.dial", 417.4, 96.0, 15.7, parent="tonearm.base")
on("height_lock", "tonearm.height_lock.knob", 398.2, 79.4, 11.2, rot=-45, parent="tonearm.base")
on("rest_post", "tonearm.rest_post", 377.4, 145.9, 18.6, parent="tonearm.base")
on("arm_rest", "tonearm.arm_rest.rest", 377.4, 145.9, BR, parent="tonearm.rest_post")
on("arm_clip", "tonearm.arm_rest.clip", 377.4, 145.9, BR, t=1, parent="tonearm.arm_rest.rest")

G = lambda i, name, type, at, pieces, **k: P.control_of(
    pieces, i, at, "tonearm", name, type, c="photo", src="HIGH+HERO", tol=0.6, **k
)
nx = lambda p: (two(round(p[0], 1), tol=0.6), two(round(p[1], 1), tol=0.6))
G(
    "tonearm.arm",
    "Tone arm (straight, static balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.ring_seat",
        "tonearm.base",
        "tonearm.bearing_dish",
        "tonearm.bracket",
        "tonearm.pivot_screw_top",
        "tonearm.gimbal",
        "tonearm.pivot_screw_r",
        "tonearm.pivot_screw_l",
        "tonearm.body",
        "tonearm.tube",
        "tonearm.tube_screw_1",
        "tonearm.tube_screw_2",
        "tonearm.body_screw_1",
        "tonearm.body_screw_2",
        "tonearm.body_screw_3",
        "tonearm.rear_shaft",
    ],
    dia=93.4,
    h=57.0,
    tonearm=dict(
        kind="straight, gimbal bearing, static balance, detachable headshell",
        pivot=dict(x=float(PX), y=float(PY)),
        effective_length_mm=194,
        overhang_mm=round(194 - math.hypot(PX - CX, PY - CY), 1),
        pivot_to_spindle_mm=dict(measured=round(math.hypot(PX - CX, PY - CY), 1)),
        headshell_axis_deg=SHELL - 180,
        arm_axis_h_mm=35.0,
        top_h_mm=57.0,
        tube_dia_mm=8.9,
        tube_path_rest_xy=dict(points=[[float(PX), float(PY)]] + [[round(v, 2) for v in arm(q0)] for q0 in (R0, R1)]),
        rear_stub=dict(dir_xy=[round(-V[0], 4), round(-V[1], 4)], length_mm=59.8, dia_mm=13.6),
        counterweight=dict(
            centre_behind_pivot_mm=47.4,
            dia_mm=29.5,
            length_mm=19.4,
            pressure_ring=dict(dia_mm=30.0, len_mm=8.9, scale="0 to 3.5 g"),
        ),
        gimbal_yoke=dict(len_mm=37.3, w_mm=13.0, bottom_h_mm=10.9, yaw_deg=YOKE, top_h_mm=57.0),
        turret=dict(dia_mm=31.2, h_mm=19.7),
        height_ring=dict(dia_mm=93.4, h_mm=10.0, scale="0 to 6 mm", range_mm=6),
        headshell=dict(
            root_xy=[round(v, 1) for v in shp(0, 0)],
            plate_len_mm=52.2,
            plate_w_mm=21.2,
            plate_t_mm=3.5,
            nut_dia_mm=13.6,
            nut_len_mm=13.0,
            finger_lift_len_mm=20,
            color="#8f8e88",
        ),
        arm_rest=dict(x=377.4, y=145.9, h_mm=48.0),
        arm_lift=dict(x=359.6, y=113.1, h_mm=25.3),
    ),
)
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    nx(arm(-47.4)),
    ["tonearm.counterweight", "tonearm.weight_grip"],
    dia=30.6,
    h=50.7,
    part_of="tonearm.arm",
)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure dial",
    "stylus_pressure_ring",
    nx(arm(-33)),
    ["tonearm.pressure_dial"],
    dia=30.0,
    h=50.3,
    part_of="tonearm.arm",
)
G(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    nx(shp(0, 26)),
    ["tonearm.headshell.shell", "tonearm.headshell.weight", "tonearm.headshell.finger_lift", "tonearm.headshell.wires"],
    w=21.2,
    d=52.2,
    h=44.4,
    rotation_deg=SHELL - 180,
    part_of="tonearm.arm",
)
G(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    RING,
    ["tonearm.lock_nut.nut"],
    dia=13.6,
    h=40.8,
    part_of="tonearm.arm",
)
G(
    "tonearm.height_ring",
    "Arm height ring",
    "arm_height_ring",
    (PX, PY),
    ["tonearm.height_ring.ring"],
    dia=93.4,
    h=10.0,
    scale="0 to 6 mm",
)
G(
    "tonearm.height_lock",
    "Arm height lock",
    "tonearm_lock",
    (sd(398.2, tol=0.6), sd(79.4, tol=0.6)),
    ["tonearm.height_lock.knob"],
    dia=8.9,
    h=14.6,
    base_z=11.2,
)
G(
    "tonearm.anti_skating",
    "ANTI-SKATING dial",
    "tonearm_dial",
    (joint(417.4, "edge of the dial face in three pictures", 0.5), joint(96.0, "edge of the dial face in three pictures", 0.6)),
    ["tonearm.anti_skating.dial", "tonearm.anti_skating.wire"],
    dia=22.6,
    h=21.2,
    base_z=15.7,
    legend="ANTI-SKATING, 0 to 3",
)
G(
    "tonearm.lifter_lever",
    "Lifter lever",
    "cue_lever",
    (two(398.1, tol=0.6), two(112.8, tol=0.6)),
    ["tonearm.lifter_lever.lever"],
    tip=dict(x=411.1, y=144.9),
    w=13.0,
    d=32.1,
    h=33.0,
)
G(
    "tonearm.arm_lifter",
    "Arm lifter",
    "arm_lift",
    (two(359.6, tol=0.6), two(113.1, tol=0.6)),
    ["tonearm.arm_lifter.bar", "tonearm.arm_lifter.screw"],
    dia=7.6,
    h=25.3,
    curve_r_mm=31.5,
)
G(
    "tonearm.arm_rest",
    "Arm rest",
    "arm_rest",
    (joint(377.4, "post of the rest", 0.6), joint(145.9, "post of the rest", 0.5)),
    ["tonearm.arm_rest.rest", "tonearm.arm_rest.clip", "tonearm.rest_post"],
    dia=6.3,
    h=48.0,
)

# ---- printing: top ---------------------------------------------------------------------------------------------------
WHITE = "#dfe3e6"


def say(t, x0, y0, x1, y1, s="HIGH", **k):
    P.print("printed_text", [x0, y0, x1, y1], s, text=t, size_mm=round(abs(y1 - y0), 2), color=k.pop("color", WHITE), **k)


for t, c in (("33", 61.6), ("45", 68.6), ("78", 75.7)):
    say(t, c - 1.95, 310.9, c + 1.95, 313.5)
say("SPEED", 63.85, 339.8, 73.4, 342.5)
say("START/STOP", 20.7, 323.0, 39.4, 326.1, level=0.35)
say("rev", 27.7, 335.7, 32.5, 338.2, level=0.35)
for t, a, b in (("8", 414.4, 416.5), ("25", 420.4, 424.5), ("50", 427.4, 431.6)):
    say(t, a, 165.4, b, 168.2)
say("PITCH SELECT", 411.9, 194.7, 432.8, 197.5)
P.print(
    "printed_line",
    [405.43, 210.7, 408.93, 211.6],
    "S17",
    points=[[405.43, 211.15], [408.93, 211.15]],
    line_mm=0.9,
    color=WHITE,
    note="minus",
)
P.print(
    "printed_dots",
    [406.2, 216.6, 408.1, 318.4],
    "S17",
    points=[[407.13, round(217.57 + 9.985 * k, 2)] for k in range(11)],
    dot_mm=1.75,
    color=WHITE,
)
P.print(
    "printed_line",
    [405.31, 322.19, 408.91, 323.09],
    "S17",
    points=[[405.31, 322.64], [408.91, 322.64]],
    line_mm=0.9,
    color=WHITE,
    note="plus",
)
P.print(
    "printed_line",
    [406.66, 320.84, 407.56, 324.44],
    "S17",
    points=[[407.11, 320.84], [407.11, 324.44]],
    line_mm=0.9,
    color=WHITE,
    note="plus",
)
P.brand([337.4, 325.1, 390.3, 335.6], "HIGH", "maker logo, light grey and blue")
say("STR8.150 M2", 358.2, 338.3, 389.7, 342.1, note="model name")
P.brand([66.0, 150.0, 294.0, 203.0], "LEFT", "maker logo on the slip mat, white and blue; size read by eye", level=17.9)
pt = lambda r, a, c: [round(c[0] + r * az(a)[0], 2), round(c[1] + r * az(a)[1], 2)]


def tick(c, r0, r1, a, w, lv, s="HIGH"):
    b, e = pt(r0, a, c), pt(r1, a, c)
    P.print(
        "printed_line",
        [min(b[0], e[0]), min(b[1], e[1]), max(b[0], e[0]) + 0.1, max(b[1], e[1]) + 0.1],
        s,
        points=[b, e],
        line_mm=w,
        level=lv,
        color=WHITE,
    )


ring_text = lambda t, r, a0, a1, h, lv, c, s, **k: P.print(
    "printed_arc_text",
    [round(c[0] - r - h, 2), round(c[1] - r - h, 2), round(c[0] + r + h, 2), round(c[1] + r + h, 2)],
    s,
    text=t,
    centre=list(c),
    r_mm=r,
    from_deg=a0,
    to_deg=a1,
    size_mm=h,
    level=lv,
    color=WHITE,
    **k,
)
PC, SC = (float(PX), float(PY)), (417.4, 96.0)
for k in range(7):
    a = 264 - 29.6 * k
    tick(PC, 36.8, 38.7, a, 0.45, 10.0, "ARMCU")
    ring_text(str(k), 40.55, a + 1.4, a - 1.4, 1.7, 10.0, PC, "ARMCU", reads="from outside")
    if k < 6:
        tick(PC, 37.2, 38.1, a - 14.8, 0.4, 10.0, "ARMCU")
ring_text("6 mm", 37.0, 78, 71, 1.7, 10.0, PC, "HERO", reads="from outside")
ring_text("HEIGHT ADJUST", 37.0, 64, 38, 1.7, 10.0, PC, "HERO", reads="from outside")
ring_text("ANTI-SKATING", 7.0, -65, 52, 1.5, 21.25, SC, "HERO")
P.print("printed_dots", [409.0, 95.6, 409.8, 96.4], "HERO", points=[[409.4, 96.0]], dot_mm=0.7, level=21.25, color=WHITE)
for k in range(4):
    ring_text(str(k), 6.2, 265 - 67.3 * k + 7, 265 - 67.3 * k - 7, 1.5, 21.25, SC, "HERO", reads="from outside")
for k in range(23):
    a = 216 - 142 * k / 22
    tick(SC, 7.7 if k % 5 else 7.2, 8.8, a, 0.25, 21.25, "HERO")

# ---- printing: walls -------------------------------------------------------------------------------------------------
P.brand([366.7, Z(-21.7), 418.6, Z(-11.0)], "HERO", "maker logo", face="front")
P.brand([32.6, Z(-22.8), 84.8, Z(-12.0)], "SIDE", "maker logo", face="right")
P.brand([32.0, Z(-22.8), 84.5, Z(-12.1)], "REAR", "maker logo", face="rear")
P.brand([175.9, Z(-13.2), 193.6, Z(-9.4)], "REAR", "maker logo on the rating label", face="rear")


def back(t, x0, z0, x1, z1, inb=True, **k):
    P.print(
        "printed_text",
        [x0, Z(z0), x1, Z(z1)],
        "REAR",
        face="rear",
        text=t,
        size_mm=round(z1 - z0, 2),
        color=k.pop("color", WHITE),
        **(dict(level=-float(BAY)) if inb else {}),
        **k,
    )


for t, x0, x1, z0, z1 in (
    ("MODEL NO.: STR8150 M2", 179.0, 202.6, -15.9, -14.3),
    ("PROFESSIONAL TURNTABLE", 176.0, 202.6, -18.1, -16.5),
    ("Voltage AC 120V~ 60Hz 16W", 174.6, 202.6, -20.5, -18.8),
    ("MADE IN CHINA", 166.6, 181.7, -22.7, -21.0),
):
    back(t, x0, z0, x1, z1, False)
back("S000000HC00", 131.9, -18.0, 161.5, -14.6, False, color="#222222", note="serial number: use an invented one")
for t, x0, x1, z0, z1 in (
    ("R", 328.7, 330.5, -47.5, -45.7),
    ("L", 315.0, 316.4, -47.5, -45.7),
    ("OUTPUT", 317.6, 327.7, -51.6, -49.2),
    ("PHONO", 293.0, 300.1, -49.5, -47.8),
    ("GROUND LIFT", 290.4, 302.6, -51.9, -50.3),
    ("PHONO", 273.2, 280.3, -52.9, -51.2),
    ("LINE", 267.2, 271.1, -52.9, -51.2),
    ("MIN", 256.8, 260.5, -47.5, -45.8),
    ("MAX", 249.1, 253.5, -47.5, -45.8),
    ("BRAKE", 250.9, 258.8, -51.6, -49.4),
    ("AC IN", 152.4, 159.2, -50.9, -48.9),
    ("POWER", 107.6, 116.7, -32.6, -30.6),
    ("ON", 119.6, 122.8, -51.0, -49.5),
    ("OFF", 101.8, 105.3, -51.0, -49.5),
):
    back(t, x0, z0, x1, z1)
bl = lambda pts, w, n=None: P.print(
    "printed_path",
    [min(p[0] for p in pts), Z(min(p[1] for p in pts)), max(p[0] for p in pts) + 0.1, Z(max(p[1] for p in pts)) + 0.1],
    "REAR",
    face="rear",
    points=[[a, Z(b)] for a, b in pts],
    line_mm=w,
    color=WHITE,
    level=-float(BAY),
    note=n,
)
bl([[275.4, -46.0], [275.4, -50.4]], 0.3, "to PHONO")
bl([[269.7, -46.0], [269.7, -50.4]], 0.3, "to LINE")
bl([[294.3, -44.9], [292.7, -44.9], [292.7, -42.9]], 0.3, "to the ground sign")
bl([[290.0, -42.9], [290.0, -44.9], [288.2, -44.9]], 0.3, "to the lifted sign")
P.print(
    "printed_icon",
    [294.7, Z(-46.8), 298.2, Z(-43.0)],
    "REAR",
    face="rear",
    icon="ground sign",
    color=WHITE,
    line_mm=0.3,
    level=-float(BAY),
    outlines=[
        [[298.2, Z(-44.9)], [294.7, Z(-44.9)]],
        [[297.6, Z(-45.8)], [295.3, Z(-45.8)]],
        [[297.0, Z(-46.6)], [295.9, Z(-46.6)]],
        [[296.45, Z(-43.9)], [296.45, Z(-44.9)]],
    ],
)
P.print(
    "printed_icon",
    [282.9, Z(-47.3), 287.6, Z(-42.7)],
    "REAR",
    face="rear",
    icon="ground sign in a circle, crossed out",
    color=WHITE,
    line_mm=0.3,
    level=-float(BAY),
)
P.print(
    "printed_icon",
    [160.4, Z(-51.0), 162.1, Z(-48.9)],
    "REAR",
    face="rear",
    icon="filled arrow head pointing to the inlet",
    color=WHITE,
    level=-float(BAY),
    outline=[[162.1, Z(-49.95)], [160.4, Z(-48.9)], [160.4, Z(-51.0)]],
)
P.print(
    "printed_icon",
    [132.0, Z(-46.1), 145.1, Z(-32.4)],
    "REAR",
    face="rear",
    icon="crossed-out wheeled bin (WEEE)",
    color=WHITE,
    line_mm=0.35,
    level=-float(BAY),
)
P.print(
    "printed_line",
    [132.8, Z(-51.4), 144.4, Z(-48.3)],
    "REAR",
    face="rear",
    points=[[132.8, Z(-49.85)], [144.4, Z(-49.85)]],
    line_mm=3.1,
    color=WHITE,
    level=-float(BAY),
    note="bar below the bin",
)

# ---- cameras, gaps, words --------------------------------------------------------------------------------------------
for k, s, n in (
    ("FRONT", "FRONT", "real unit; lens distortion taken out before use"),
    ("LEFT", "LEFT", "the right one of the two units; lens distortion taken out before use"),
    ("LEFT2", "LEFT2", "the right one of the two units, records on the platters"),
    ("HERO", "HERO", "prototype: some prints lie up to 1.5 mm elsewhere"),
    ("SIDE", "SIDE", "very long lens"),
    ("REAR", "REAR", "very long lens"),
):
    P.camera_file(s, f"work/cam-{k}.json", s, n)
P.gaps = [
    "Arm height: the real units give the pivot nut 57.4 above the plate, the maker pictures 56.3 and 57.0; the height ring may be set otherwise, so 57.0 +- 0.8 is kept.",
    "Underside of the platter (hub, magnet ring, hollow) is in no picture: the platter is drawn solid, so the four deck screws, the motor ring and the shaft stand inside it in the closed model. Hide the platter to see them.",
    "The scale of the parts under the platter comes from two solved pictures that differ by up to 2 %.",
    "No manual of the M2 could be opened: the quick start guide stands only on manualslib.com and manualmachine.com, which are closed to automatic reading; the maker site has no page for this model any more. No exploded view and no spare parts list was found. The manual that opens (archive.org) is for the first STR8-150, another unit.",
    "No picture of the bottom was found: the plan under the case, its screws, the depth of the boxes and the vents on the left are estimates.",
    "No straight left side and no straight front picture: both were read from solved angled pictures.",
    "Depth of the two socket bays, of the button seats and of the adapter well are estimates.",
    "Pivot to stylus: the leaflet prints 194 mm for the effective length; the cartridge screws stand 183.9 mm in front of the pivot, which agrees with a normal cartridge. No cartridge is supplied.",
    "Size: a shop prints 353 x 450 x 146 mm for the M2 (others 145), no maker page opens. Measured 450 (scale) x 353.1 +- .3 x 143.6 +- 1.2: about 2 mm lower than printed. The feet turn, so the pictured units may stand screwed in; not proven.",
    "The leaflet names an anti-skate only for the ST.150 M2, but every picture of the STR8.150 M2 shows the same ANTI-SKATING dial.",
    "Pieces that both models share (case, platter top, buttons, arm base, headshell) were read together with the sister packet stanton-st-150-m2; both packets now hold one shared set, from one fit of twelve pictures of both models (printed marks 0.1 to 0.4 mm off, dots left out 0.05 to 0.3 mm). Only the arm, its rest and clip and the places of the two labels differ, because the pictures show it.",
    "zZounds, Music Store, Gear4music, Guitar Center, Musician's Friend, Adorama and others refuse automatic reading; their pictures of this unit are not used.",
    "The listing on marktplaats.nl (m2456346074) shows the first STR8.150, not the M2: nothing was measured from it.",
    "Two or three clamp details behind the arm body are hidden by the bracket in every picture.",
]
P.brief = dict(
    summary="High-torque direct drive turntable: black brushed metal plate on a matt black case, big round feet, straight polished arm on a wide dimpled height ring, blue strobe light and small blue lights.",
    start_from="The stanton-st-150-m2 packet (same unit with an S-shaped arm) or the pioneer-dj-plx-500 packet.",
    new_shapes=[
        "Straight tube 8.9 mm thick; body, tube, nut and headshell on one line.",
        "Height ring 93.4 mm wide with 18 round hollows.",
        "C-shaped arm bracket with a wide foot, a narrow band as gimbal frame that stands askew to the arm.",
        "Wedge-shaped strobe housing with a glowing upright face.",
        "J-shaped arm rest with a slotted upright and a round clip.",
        "Headshell with three holes and a knurled extra weight.",
        "Rear bays with rocker switch, IEC inlet, BRAKE knob, ground lift and PHONO/LINE switches.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above; pressing START/STOP twice plays in reverse.",
    "SPEED steps through 33, 45 and 78; the light beside the figure shows which.",
    "PITCH SELECT steps through 8, 25 and 50 %.",
    "The arm turns about the pivot at 377.4, 91.5; at rest it points straight toward the player (0.6 degrees to the left).",
    "The straight arm stands short of the spindle: the stylus passes about 22 mm in front of it, so there is no offset angle.",
    "The height ring lifts base, arm and weight together by up to 6 mm.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
