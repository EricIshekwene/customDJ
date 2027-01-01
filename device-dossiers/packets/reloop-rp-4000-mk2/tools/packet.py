"""Reloop RP-4000 MK2 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("reloop-rp-4000-mk2", raw=os.environ.get("RAW", "/home/user/raw/reloop-rp-4000-mk2"), kit=KIT)
M = "manual/239857_Reloop_IM.pdf"
P.source("MTOP", M, page=7, title="Instruction manual p.7: true-to-scale top view", tag="drw", tol=0.2)
P.source("MREAR", M, page=7, title="Instruction manual p.7: true-to-scale rear view", tag="drw", tol=0.2)
P.source("MSPEC", M, page=8, title="Instruction manual p.8: specifications")
P.source("MPARTS", M, page=7, title="Instruction manual p.7: list of parts and how they are used")
P.source("TP", "reloop_239857_Reloop_TP.jpg", title="Maker picture, straight-on top view")
P.source("FR", "djworx_239857_Reloop_FR.jpg", title="Maker picture, high front view")
P.source("PP", "djworx_239857_Reloop_PP.jpg", title="Maker picture, three-quarter view from the right")
P.source("AB1", "djworx_239857_Reloop_AB1.jpg", title="Maker picture, close view from the front left")
P.source("AB2", "djworx_239857_Reloop_AB2.jpg", title="Maker picture, close view of the arm from the front right")
P.source("AB6", "reloop_239857_Reloop_AB6.jpg", title="Maker picture, dust cover open")
P.source("AB7", "reloop_239857_Reloop_AB7.jpg", title="Maker close-up, arm, headshell and keys from above")
P.source("AB8", "reloop_239857_Reloop_AB8.jpg", title="Maker close-up, headshell and cartridge from low in front")
P.source("BA", "djworx_239857_Reloop_BA.jpg", title="Maker picture, rear view")
P.source("USED_TOP", "marktplaats_f4a859cb-c302-434d-9068-a2c27b2e62cc.jpg", title="Photo of a used unit from above")
P.source(
    "USED_BELOW", "marktplaats_55953157-abf6-4fb6-a68b-1768b4900fe3.jpg", title="Photo of the underside with the rating label"
)
P.source(
    "USED_MOTOR",
    "long-mcquade_lg_47_34f46850d79efcfc35d4fdae89fec473_PXL_20250319_150706100.MP.webp",
    title="Photo of a used unit, platter taken off",
)
P.source(
    "USED_CASE",
    "marktplaats_81669c44-58a9-4112-95f3-9a07781ab6cd.jpg",
    title="Photo of a used unit in its flight case, lights on",
)
P.source("PAGE", url="https://www.reloop.com/reloop-rp-4000-mk2", title="Maker product page", kind="page")
P.source(
    "PLX",
    url="https://www.pioneerdj.com/en/product/dj-players-turntables/plx-500/",
    title="Sister unit from the same factory line (our packet pioneer-dj-plx-500): same tonearm, weight, platter and slider cap",
    kind="page",
    note="Its measured shapes were laid over FR, PP, AB2 and BA of the RP-4000 MK2 and fit when the arm stands 2.7 mm lower on the top plate.",
)
T, R = P.drawing("work/top.json", "MTOP"), P.drawing("work/rear.json", "MREAR")
mt = lambda v, how=None, tol=0.2: drw(v, "MTOP", how, tol)
mr = lambda v, how=None, tol=0.3: drw(v, "MREAR", how, tol)
ph = lambda v, how="several angled pictures, cameras solved on the strobe dots", tol=0.3, src="FR+PP": photo(v, src, how, tol)
# shapes taken over from the sister unit: always a reading of pictures here, never a drawing
SAME = "same part as on the PLX-500, laid over the pictures of this unit"
same = lambda v, how=None, tol=0.2: photo(v, "PLX+FR+PP", SAME + ("; " + how if how else ""), max(tol, 0.4))
t8 = r9 = s11 = same
two = lambda v, how=None, tol=0.3: same(v, how, tol)
z = lambda v: round(float(v), 3)
RECT = lambda w, d, x=0, y=0: [
    [round(x - w / 2, 3), round(y - d / 2, 3)],
    [round(x + w / 2, 3), round(y - d / 2, 3)],
    [round(x + w / 2, 3), round(y + d / 2, 3)],
    [round(x - w / 2, 3), round(y + d / 2, 3)],
]
FRAME = lambda x0, z0, x1, z1, r, n=5: [
    [round(x + r * math.cos(math.radians(a + 90 * k / n)), 3), round(z + r * math.sin(math.radians(a + 90 * k / n)), 3)]
    for x, z, a in ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180), (x1 - r, z0 + r, 270))
    for k in range(n + 1)
]

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(450, "MSPEC"), pub(352, "MSPEC")
H = mr(81.93, "top of the plate above the lower edge of the feet")
CX, CY = mt(179.0, "platter circles"), mt(175.0, "platter circles")
PX, PY = mt(377.92, "arm base circles"), mt(95.0, "arm base circles")
_fx = "both drawing views; the rear picture gives 45.4 from the side edge, the front picture 41.3, the middle of both is the drawing"
FEET = [
    (mr(a, _fx, 2), ph(b, h, 3, k))
    for b, h, k in ((44.0, "rear picture, camera solved", "BA"), (308.6, "three front pictures give 305.5 to 312", "FR+PP"))
    for a in (43.34, 406.66)
]
P.identity = dict(
    brand="Reloop",
    model="RP-4000 MK2",
    maker="Reloop (Global Distribution GmbH, Muenster)",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2018, "MSPEC", "print date of the manual"),
    status="on sale or just sold out",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["black, silver keys"],
)
P.body(
    W,
    D,
    H,
    mr(24.95, "flat underside of the tub; the tray goes down to 13.47, the box of the power inlet to 8.78"),
    corner_r=mt(2.5, "outer corners"),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(144, "MSPEC", "not explained: the closed cover comes to about 152, the arm at its highest to about 142.5"),
        weight_kg=pub(9.48, "MSPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=mr(24.95),
        overall_height_mm=ph(136.0, "pivot screw on top of the arm bracket, arm at its lowest", 0.6),
        top_plate_mm=mr(5.01),
        ring_mm=mr(10.04),
    ),
    feet=dict(
        count=4,
        dia_mm=67.9,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        diameter_mm=67.9,
        shape="black drum fixed to the tub, narrow neck, flat black disc with a bevel",
    ),
    engine=dict(
        body_color="#17181a",
        face_color="#1c1d20",
        top_color="#1c1d20",
        legend_color="#e6e6e6",
        legend_dim_color="#bdbdbd",
        top_roughness=0.62,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="metal or hard plastic with powder paint (est)",
        finish="black, fine even grain, matt",
        color="#1c1d20",
        src="TP",
    ),
    dict(part="tub", material="moulded plastic", finish="grained, matt black", color="#17181a", src="USED_BELOW"),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright turned edges, black strobe band with raised metal dots",
        color="#b9b9bb",
        src="FR",
    ),
    dict(part="keys", material="metallised plastic (est)", finish="brushed silver, black letters", color="#c9cacc", src="AB7"),
]
P.specs = dict(
    drive="quartz direct drive",
    speeds="33 1/3, 45, 78 rpm",
    tempo_range_pct="+-8 and +-16",
    starting_torque="more than 1800 g cm",
    start_time_s="less than 1",
    wow_flutter_pct="less than 0.2 WRMS",
    platter_mm=332,
    tonearm="static balance, S-shaped",
    mains="AC 115/230 V, 60/50 Hz, selector under the platter",
    power_w=12,
    cable="RCA cable and ground wire from the rear opening",
    weight_kg=9.48,
)
P.io = [
    dict(panel="rear", what="AC inlet, 2 pins", count=1),
    dict(panel="rear", what="opening with the RCA cable (red, white) and the ground wire", count=1),
    dict(panel="under the platter", what="voltage selector 115/230 V", count=1),
]
P.check("ratio width to depth: case edges in the straight-on picture (1677.2 x 1311.9 px)", 1677.2 / 1311.9, 450 / 352, "TP", 0.2)
P.check(
    "top of the ANTI-SKATING dial above the desk: printed marks met in two pictures against the rear drawing",
    106.86,
    106.83,
    "FR+PP",
    0.5,
)
P.check("platter diameter in the drawing against the sister unit", 332.0, 332, "PLX", 0.1)
P.check("strobe rows against 60 Hz: dots of row 3 for 33 1/3 rpm", 216, 2 * 60 * 60 / 33.3333, "MTOP", 0.1)
P.check("strobe rows against 50 Hz: dots of row 1 for 33 1/3 rpm", 180, 2 * 50 * 60 / 33.3333, "MTOP", 0.1)
P.check("ring under the plate: its lower edge below the top face, rear picture against the rear drawing", 15.0, 15.05, "BA", 1)
P.check("height with the closed cover against the published height", 152.3, 144, "AB6", 3)

# ---- case ----------------------------------------------------------------------------------------------------------------
P.part(
    "case",
    "Ring under the top plate",
    "chassis",
    dict(w=W, d=D, h=mr(10.04, "from 66.88 to 76.92")),
    dims=dict(corner_r=mt(2.5), wall=est(7.0, "usual frame; not visible", 3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 9.74], [0.3, 10.04]], w=450, d=352, r=2.5),
            dict(box=[436.0, 338.0, 30], r=2, at=[0, 0, -5], cut=True),
        ],
        c="drw",
        src="MREAR",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="plastic",
    colour="#17181a",
    finish="fine grain, matt black",
    detail=["A plain upright band, full width, between the top plate and the tub.", "A fine dark line runs above and below it."],
    refs=[
        ("MREAR", "band between two lines"),
        ("BA", "the same in the picture"),
        ("AB1", "front left corner"),
        ("MTOP", "outline"),
    ],
    build=["Rounded box, hollow inside."],
    unknown=["wall thickness and ribs inside"],
)
P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(w=mr(449.28, "from .36 to 449.64"), d=est(351.28, "same step as at the sides", 0.4), h=mr(5.01, "from 76.92 to 81.93")),
    dims=dict(corner_r=mt(2.5), edge_r=mr(1.37, "about 2 mm bevel in the pictures", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 3.6], [0.18, 4.15], [0.55, 4.65], [1.37, 5.01]], w=449.28, d=351.28, r=2.3)],
        c="drw",
        src="MREAR",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="painted plate",
    colour="#1c1d20",
    finish="matt black powder paint with a fine even grain; the rounded edge catches a thin light line; printing white",
    refs=[
        ("MTOP", "outline and every opening"),
        ("MREAR", "layer 5 mm thick with a rounded edge"),
        ("TP", "printing and colours"),
        ("AB7", "grain close up"),
    ],
    build=["Flat plate with a rounded upper edge.", "Cut one opening for every control from assembly.json."],
    unknown=["true material and thickness"],
)
HOLD = lambda s: [dict(box=[52.4, 14, 28.6], at=[s * 139.74, -172.0, 13.4], cut=True)] + [
    dict(box=[11.03, 6, 14.0], r=0, at=[s * 139.74 + a, -175.5, -0.3], cut=True)
    for a in ((-17.74, 17.72) if s < 0 else (-17.75, 17.75))
]
P.part(
    "lower_chassis",
    "Tub",
    "chassis",
    dict(
        w=mr(448.18, "upper edge, .91 inside the ring"),
        d=est(350.18, "same step as at the sides", 0.6),
        h=mr(41.92, "from 24.95 to 66.87"),
    ),
    dims=dict(
        inset_top=mr(0.91),
        inset_low=mr(3.13),
        bottom_edge_r=mr(11.0, "photo of the front corner comes out 1 to 3 mm rounder", 2),
        belly_z=mr(24.95),
        cable_opening_x0=mr(114.70),
        cable_opening_x1=mr(160.62),
        cable_opening_z0=mr(45.91),
        cable_opening_r=mr(7.79),
        rib_w=mr(11.03),
        rib_z=mr(38.43),
    ),
    profile=dict(
        kind="solids",
        base="24.95 above the desk",
        solids=[
            dict(
                inset=[[13.18, 0], [10.1, 0.45], [7.3, 1.75], [5.0, 3.75], [3.3, 6.3], [2.45, 9.0], [2.22, 10.22], [0, 41.92]],
                w=448.18,
                d=350.18,
                r=6,
            ),
            dict(box=[430.0, 332.0, 50], r=2, at=[0, 0, 3.0], cut=True),
        ]
        + HOLD(-1)
        + HOLD(1)
        + [dict(pts=FRAME(-22.96, 20.96, 22.96, 60.0, 7.79), d=24, at=[-87.34, -170.0, 0], cut=True)],
        c="drw",
        src="MREAR",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="moulded plastic",
    colour="#17181a",
    finish="grained, matt black",
    detail=[
        "One tub that leans in a little toward the bottom and ends in a wide rounded edge.",
        "At the rear: two places for the hinge holders, two short grooves below each of them, one dark opening with rounded lower corners for the cables.",
    ],
    printed=[
        "rating label below: name RP4000MK2, AC IN 115/230 V, 60/50 Hz, 12 W, CE and other marks",
        "black warning label in French beside it",
    ],
    refs=[
        ("MREAR", "outline, holders, grooves, opening"),
        ("BA", "every step shaded"),
        ("PP", "front corner"),
        ("USED_BELOW", "grain and labels below"),
    ],
    build=[
        "Rounded box with the leaning sides of the profile, hollow.",
        "Cut the two holder places, the four grooves and the cable opening.",
    ],
    unknown=["plan of the underside: only one photo of the label and its surroundings", "wall thickness"],
)
P.part(
    "tray",
    "Tray below the tub",
    "chassis",
    dict(
        w=mr(269.38, "from 125.68 to 395.06"),
        d=est(210.0, "rear edge at y 50 from the rear picture; the front is not visible in any picture", 60),
        h=mr(11.48, "from 13.47 to 24.95"),
    ),
    dims=dict(rear_y=ph(50.0, "rear picture", 2, "BA"), bottom_z=mr(13.47)),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[2.0, 0], [0.6, 0.6], [0, 2.0], [0, 11.6]], w=269.38, d=210.0, r=4)],
        c="drw",
        src="MREAR",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="moulded plastic",
    colour="#141416",
    finish="grained, matt black",
    refs=[("MREAR", "width and lower edge"), ("BA", "dark band below the tub"), ("USED_BELOW", "the grain of the underside")],
    build=["Flat box under the tub."],
    unknown=["its front edge", "screws and vents"],
)
P.part(
    "tray_pad",
    "Round stud below the tray",
    "foot",
    dict(dia=ph(18.0, "rear picture", 0.6, "BA"), h=ph(5.0, "from 10.5 to 15.5 above the desk; 12.48 in the drawing", 1.0, "BA")),
    dims=dict(edge_r=est(0.6, "soft edge", 0.3)),
    profile=dict(kind="revolve", rz=[[0, 0], [8.4, 0], [9.0, 0.6], [9.0, 5.0], [0, 5.0]], c="photo", src="BA", tol=0.6),
    look=dict(type="foot"),
    material="plastic or rubber",
    colour="#17181a",
    finish="matt black",
    refs=[("BA", "three studs"), ("MREAR", "three studs")],
    build=["Short round stud."],
    unknown=["whether more of them follow further to the front"],
)
P.part(
    "foot_drum",
    "Foot, fixed drum",
    "foot",
    dict(dia=mr(64.88), h=est(18.0, "from 14.17 up into the tub; 10.78 of it are visible below 24.95", 4)),
    dims=dict(visible_h=mr(10.78, "from 14.17 to 24.95")),
    profile=dict(kind="revolve", rz=[[0, 0], [32.2, 0], [32.44, 0.4], [32.44, 18.0], [0, 18.0]], c="drw", src="MREAR", tol=0.3),
    look=dict(type="foot"),
    material="plastic",
    colour="#17181a",
    finish="matt black",
    refs=[("MREAR", "drum"), ("BA", "drum under the tub"), ("PP", "front foot")],
    build=["Revolve the profile."],
)
P.part(
    "foot_neck",
    "Foot, neck",
    "foot",
    dict(dia=mr(45.91), h=mr(1.99, "from 12.18 to 14.17; the rear picture shows the feet screwed out about 3 mm further", 1)),
    dims=dict(travel=est(5.0, "levelling thread", 3)),
    profile=dict(kind="revolve", rz=[[0, 0], [22.96, 0], [22.96, 1.99], [0, 1.99]], c="drw", src="MREAR", tol=0.3),
    look=dict(type="foot"),
    material="plastic or rubber",
    colour="#121214",
    finish="matt black",
    refs=[("MREAR", "neck"), ("BA", "dark neck between disc and drum")],
    build=["Revolve the profile."],
)
P.part(
    "foot",
    "Foot disc",
    "foot",
    dict(dia=mr(67.87), h=mr(12.4, "up to the neck")),
    dims=dict(side_z0=mr(2.59), side_z1=mr(10.08), top_edge_z=mr(12.18)),
    profile=dict(
        kind="revolve",
        rz=[
            [0, 0],
            [31.0, 0],
            [33.2, 1.6],
            [33.94, 3.2],
            [33.94, 9.6],
            [33.5, 9.9],
            [33.5, 10.2],
            [33.9, 10.5],
            [32.0, 12.0],
            [23.0, 12.4],
            [0, 12.4],
        ],
        c="drw",
        src="MREAR",
        tol=0.4,
    ),
    look=dict(type="foot"),
    material="plastic with a rubber sole (est)",
    colour="#19191b",
    finish="satin black, a fine light line at the upper bevel",
    detail=[
        "A flat round disc with bevels above and below and one fine groove under the upper bevel.",
        "It turns to level the unit.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[("MREAR", "outline"), ("BA", "disc with its bevel"), ("PP", "front foot"), ("AB1", "front left foot")],
    build=["Revolve the profile."],
    unknown=["the sole below"],
)

# ---- rear wall -----------------------------------------------------------------------------------------------------------
ZS = (-2.25, 10.13)  # screw rows from the middle of the holder (52.65 above the desk)
POCK = lambda s: [dict(xy=RECT(2.2, 24.0, s * 22.4, -1.6), h=9, at=[0, 0, 1.4], cut=True)] + [
    dict(xy=RECT(7.6, 4.1, s * 18.0, 0), h=9, at=[0, -(zz - 6.0), 1.4], cut=True) for zz in ZS
]
P.part(
    "hinge_holder",
    "Hinge holder",
    "hinge",
    dict(
        w=mr(52.5),
        hgt=mr(28.45, "from 38.43 to 66.88"),
        protrude=mr(0.2, "its frame lies almost flush with the upper wall of the tub", 0.5),
    ),
    dims=dict(
        frame_w=mr(2.5),
        inner_z0=mr(40.92),
        screw_dx=mr(32.94),
        screw_z_low=mr(50.40),
        screw_z_high=mr(62.78),
        inner_plate_below_frame=ph(2.5, "the screws lie that much further in", 0.6, "BA"),
        pocket_depth=est(4.0, "the pockets are black in the picture", 2),
    ),
    profile=dict(
        kind="solids",
        base="6.6 inside the rear wall; the point is x and z 52.65",
        solids=[dict(xy=RECT(52.5, 28.45), h=6.6), dict(xy=RECT(47.5, 27.0, 0, -1.77), h=6, at=[0, 0, 4.2], cut=True)]
        + POCK(-1)
        + POCK(1)
        + [dict(cyl=[4.6, 0.4], at=[a, -b, 4.2], bevel=0.15) for a in (-16.47, 16.47) for b in ZS],
        c="drw",
        src="MREAR+BA",
        tol=0.4,
    ),
    look=dict(type="hinge"),
    material="plastic",
    colour="#17181a",
    finish="matt black",
    detail=[
        "A shallow frame, open at the top, with a flat plate in it; black slots at both sides leave four small platforms with one screw each.",
        "The hinge of the dust cover is pushed down into it.",
    ],
    refs=[("MREAR", "frame, slots and four screws"), ("BA", "the same shaded"), ("AB6", "both hinges of the open cover")],
    build=["Plate with the raised frame, slots cut beside and between the screws."],
    unknown=["depth of the slots"],
)
P.part(
    "hinge_screw",
    "Screw of the hinge holder",
    "screw",
    dict(dia=mr(2.5), h=est(0.8, "only a small round head is seen", 0.4)),
    dims=dict(seat_dia=ph(4.6, "round seat", 0.5, "BA")),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[2.5, 0.8], bevel=0.2, colour="#26272a"), dict(cyl=[1.2, 0.6], at=[0, 0, 0.4], cut=True)],
        c="drw",
        src="MREAR",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#26272a",
    finish="black",
    refs=[("MREAR", "eight heads"), ("BA", "heads in round seats")],
    build=["Small head in its round seat."],
    unknown=["its drive"],
)
P.part(
    "cable_bay",
    "Inside of the cable opening",
    "other",
    dict(w=mr(47.0), d=est(18.0, "pure black in every picture", 10), h=mr(22.5)),
    dims=dict(opening_r=mr(7.79)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[50.0, 1.0, 24.0], at=[0, 9.0, 0]),
            dict(box=[50.0, 18.0, 1.0], at=[0, 0, -1.0]),
            dict(box=[1.0, 18.0, 24.0], at=[-24.5, 0, 0]),
            dict(box=[1.0, 18.0, 24.0], at=[24.5, 0, 0]),
        ],
        c="est",
        src="BA",
        tol=8,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#050506",
    finish="black",
    refs=[("BA", "black opening"), ("MREAR", "outline of the opening")],
    build=["Dark box behind the opening."],
    unknown=["its depth and the terminals in it"],
)
P.part(
    "inlet_box",
    "Box of the power inlet",
    "chassis",
    dict(
        w=mr(47.0, "from 78.77 to 125.7"),
        d=est(44.0, "its rear face lies at y 57 in the picture; the front is not visible", 20),
        h=mr(16.2, "from 8.78 to 24.95"),
    ),
    dims=dict(
        rear_y=ph(57.0, "rear picture", 3, "BA"),
        left_slope=ph(7.0, "its side toward the tray leans", 0.8, "BA"),
        corner_r=ph(7.0, "other lower corner", 1, "BA"),
    ),
    profile=dict(
        kind="solids",
        base="8.78 above the desk; seen from the front",
        solids=[
            dict(
                pts=[
                    [-23.5, 16.3],
                    [-23.5, 7.0],
                    [-22.9, 4.1],
                    [-21.4, 2.0],
                    [-19.2, 0.5],
                    [-16.5, 0],
                    [20.4, 0],
                    [27.4, 13.5],
                    [27.4, 16.3],
                ],
                d=44.0,
            ),
            dict(box=[22.46, 6, 13.2], r=0.8, at=[-0.0, -22.0, 3.0], cut=True),
        ],
        c="photo",
        src="BA+MREAR",
        tol=0.6,
    ),
    look=dict(type="chassis"),
    material="plastic",
    colour="#17181a",
    finish="matt black",
    refs=[("BA", "outline with one round and one leaning corner"), ("MREAR", "width and lower edge")],
    build=["Pull the outline to the front, cut the opening for the inlet."],
    unknown=["its length to the front"],
)
P.part(
    "ac_inlet",
    "Power inlet, 2 pins",
    "socket",
    dict(w=mr(22.46), hgt=mr(13.17, "from 11.78 to 24.95"), recess=est(9.0, "standard inlet", 2)),
    dims=dict(pin_pitch=ph(8.6, "the two bright pins", 0.5, "BA"), pin_dia=est(2.4, "standard inlet", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[22.2, 12.9, 1.4], r=1.2, colour="#1b1b1c"),
            dict(cyl=[7.8, 3], at=[-4.3, 0, 0.2], cut=True),
            dict(cyl=[7.8, 3], at=[4.3, 0, 0.2], cut=True),
            dict(box=[8.6, 5.6, 3], at=[0, 0, 0.2], cut=True),
            dict(cyl=[2.4, 0.9], at=[-4.3, 0, 0.2], colour="#d9d9da", metal=True),
            dict(cyl=[2.4, 0.9], at=[4.3, 0, 0.2], colour="#d9d9da", metal=True),
        ],
        c="photo",
        src="BA+MREAR",
        tol=0.4,
    ),
    look=dict(type="socket", style="iec_c8"),
    material="black plastic, metal pins",
    colour="#1b1b1c",
    finish="satin",
    standard="iec-c8-inlet",
    refs=[("MREAR", "opening and body"), ("BA", "figure-8 recess with two pins")],
    build=["Use the shared IEC C8 inlet (figure 8 with two pins)."],
)
P.part(
    "audio_cable",
    "RCA cable and ground wire",
    "cable",
    dict(dia=est(4.5, "one of the two cores; seen only from far away", 1), length=est(1200, "not published", 400)),
    dims=dict(
        plug_len=est(36.0, "usual moulded plug", 6),
        plug_dia=est(10.0, "usual moulded plug", 2),
        ground_wire_dia=est(2.0, "usual wire", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="desk; the point is the middle of the opening",
        solids=[
            dict(
                path=[
                    [x, 16, 50],
                    [x, 2, 50],
                    [x, -14, 42],
                    [x * 1.2, -26, 18],
                    [x * 1.4, -40, 2.6],
                    [x * 1.6, -90, 2.4],
                    [x * 1.8, -130, 2.4],
                ],
                dia=4.5,
            )
            for x in (-6.0, 6.0)
        ]
        + [dict(path=[[13, 16, 50], [13, 2, 50], [14, -12, 40], [16, -24, 14], [18, -40, 1.2], [26, -120, 1.2]], dia=2.0)]
        + [
            dict(rz=[[0, 0], [2.6, 0], [4.2, 3], [5.0, 16], [5.0, 25], [0, 25]], at=[x, -130, 5.0], axis=[0, -1, 0], colour=c)
            for x, c in ((-10.8, "#b3203a"), (10.8, "#e4e4e4"))
        ]
        + [
            dict(
                rz=[[0, 0], [4.2, 0], [4.2, 6.0], [1.6, 6.0], [1.6, 13.0], [0.8, 14.2], [0, 14.2]],
                at=[x, -155, 5.0],
                axis=[0, -1, 0],
                colour="#c9c9cb",
                metal=True,
            )
            for x in (-10.8, 10.8)
        ]
        + [
            dict(
                xy=[[-3, 0], [3, 0], [3, -10], [1.6, -10], [1.6, -5], [-1.6, -5], [-1.6, -10], [-3, -10]],
                h=0.8,
                at=[26, -119, 0.8],
                colour="#c9c9cb",
                metal=True,
            )
        ],
        c="est",
        src="USED_MOTOR",
        tol=10,
    ),
    look=dict(type="cable"),
    material="black cables, red and white plugs, spade lug",
    colour="#141415",
    finish="satin",
    refs=[("MPARTS", "RCA cable and GND cable in the list of parts"), ("USED_MOTOR", "both plugs and the lug")],
    build=[
        "Two round cores and a thin ground wire out of the opening.",
        "Leave it out when the stand hides it, as the maker does in its rear picture.",
    ],
    unknown=["length", "whether it can be unplugged inside the opening"],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
CONE = lambda r: 90.05 + (163.73 - r) * math.tan(math.radians(30)) - 88.0
ROWS = [
    (152.14, 180, 0.0, 2.50, 2.10),
    (155.49, 133, 1.338, 3.30, 2.90),
    (158.80, 216, 0.0, 2.50, 2.10),
    (162.13, 160, 0.0, 3.31, 2.90),
]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=mt(332.0, "second circle"), h=same(11.9, "side of the platter; its dots prove the cone in seven pictures", 0.3)),
    dims=dict(
        gap_dia=mt(335.42, "dark gap round it"),
        lip_top_h=same(2.05),
        cone_angle_deg=same(30.0),
        cone_top_dia=mt(301.3),
        top_dia=mt(295.0),
        dot_rows=4,
        dot_rise=same(0.4),
        dot_small_dia_base=mt(2.5),
        dot_big_dia_base=mt(3.3),
    ),
    profile=dict(
        kind="solids",
        base="1.0 above the top face",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [166.0, 0],
                    [166.0, 1.2],
                    [164.53, 2.05],
                    [163.73, 2.05],
                    [150.62, 9.62],
                    [150.62, 10.25],
                    [147.5, 11.9],
                    [0, 11.9],
                ]
            ),
            dict(rz=[[150.7, 9.33], [163.6, 1.88], [163.6, 2.13], [150.7, 9.58]], colour="#0e0e0f"),
        ],
        dots=[
            dict(r=r, z=round(CONE(r), 3), count=n, first_deg=a, dia=b, top_dia=t, rise=0.4, lean_deg=30)
            for r, n, a, b, t in ROWS
        ],
        c="photo",
        src="PLX+MTOP",
        tol=0.3,
    ),
    look=dict(type="turntable_platter", dot_color="#dcdcde"),
    material="die-cast aluminium",
    colour="#b9b9bb",
    finish="bright turned lip and shoulder; the 30 degree cone between them is satin black with raised bright dots",
    detail=[
        "Four rows of dots. Counted from the spindle: 180 small, 133 big, 216 small, 160 big. Small dots stand for 33, big ones for 45; the two inner rows are for 50 Hz mains, the two outer ones for 60 Hz.",
        "first_deg counts from the rear edge, clockwise seen from above; the platter turns, so it is different in every picture.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78]),
    refs=[
        ("MTOP", "689 dots from above"),
        ("FR", "dots, lip and shoulder"),
        ("AB7", "dots close up"),
        ("BA", "rows seen from the side"),
    ],
    build=["Revolve the profile.", "Paint the cone black.", "Add the 689 studs from dots."],
    unknown=["underside"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=mt(295.0), h=ph(2.4, "the rear picture shows 2.0 to 3.0", 0.6, "BA")),
    dims=dict(ring_dia_outer=mt(275.8), ring_dia_inner=mt(271.4), hole_dia=mt(7.39)),
    look=dict(type="platter"),
    material="felt",
    colour="#18181a",
    finish="black felt with a white printed ring",
    refs=[("TP", "mat with its ring"), ("MTOP", "two circles"), ("BA", "thickness")],
    build=["Flat disc.", "One white printed ring 2.2 mm wide; the maker logo stays blank."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(
        dia=mt(7.39, "outer circle; 6.36 the step", 0.3),
        h=ph(11.3, "tip at 26.6 above the top face; pictures give 25.5 to 27.2", 0.8),
    ),
    profile=dict(
        kind="revolve",
        base="top of the slip mat",
        rz=[[0, 0], [3.6, 0], [3.6, 6.9], [1.285, 10.6], [0.8, 11.05], [0, 11.3]],
        c="photo",
        src="BA+FR",
        tol=0.6,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c8c8ca",
    finish="polished",
    refs=[("BA", "cone and shaft"), ("MTOP", "two circles"), ("FR", "tip")],
    build=["Revolve the profile."],
)
P.part(
    "voltage_selector",
    "Voltage selector under the platter",
    "switch",
    dict(w=mt(9.94), d=mt(6.40), h=est(1.5, "usual sunk slide switch", 1)),
    dims=dict(positions=2),
    profile=dict(
        kind="solids",
        solids=[dict(box=[9.94, 6.4, 0.6], colour="#0a0a0a"), dict(box=[5.0, 4.6, 1.5], at=[-2.0, 0, 0], colour="#b3202a")],
        c="drw",
        src="MTOP",
        tol=0.4,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#0a0a0a",
    finish="dark window",
    motion=dict(kind="slide", axis="x", travel_mm=est(4.0, "usual slide switch", 1), positions=["115 V", "230 V"]),
    refs=[
        ("MTOP", "rectangle inside the platter"),
        ("USED_MOTOR", "window at the left of the motor plate"),
        ("MPARTS", "voltage selector in the list"),
    ],
    build=["Hidden by the platter: only needed when the platter is lifted off."],
    unknown=["colour of its slider"],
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
    dict(dia=ph(30.4, "base; the drawing gives 30.9 for the opening", 0.5), h=ph(21.75, "top edge, two pictures", 0.2)),
    dims=dict(top_dia=ph(29.2, tol=0.3), inner_dia=mt(24.8), opening_dia=mt(30.9)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[12.7, 0], [15.2, 0], [15.0, 21.2], [14.6, 21.7], [14.05, 21.8], [12.7, 21.5], [12.7, 0]]),
            dict(box=[8, 40, 10], at=[-13.9, 0, 17.7], cut=True),
            dict(xy=WINDOW(11, 17), h=16.25, at=[0, 0, -1], cut=True),
        ],
        c="photo",
        src="FR+PP+PLX",
        tol=0.4,
    ),
    look=dict(type="power_switch_knob", style="metal"),
    material="metal or metallised plastic",
    colour="#b4b5b7",
    finish="satin silver, bright edge",
    detail=[
        "The far left of the sleeve is cut down 4 mm so that the ribbed edge of the black cap can be gripped.",
        "A red strobe window sits in its side toward the platter.",
    ],
    refs=[("MTOP", "plan"), ("FR", "sleeve and window"), ("AB1", "close up from the left"), ("TP", "from above")],
    build=["Revolve the profile, cut the notch on the left.", "Set strobe_window into the side."],
)
P.part(
    "power_cap",
    "POWER knob, cap",
    "knob",
    dict(dia=mt(24.8), h=ph(21.75, "level with the sleeve", 0.2)),
    dims=dict(face_dia=mt(23.6), ribs=same(90, "teeth", 6)),
    profile=dict(
        kind="revolve", rz=[[0, 0], [12.4, 0], [12.4, 20.75], [11.7, 21.75], [0, 21.75]], c="photo", src="FR+PP", tol=0.4
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, fine ribs round the edge, light printing",
    printed=["OFF", "ON", "POWER", "arc with two arrow heads from OFF to ON"],
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "arc on the cap between OFF and ON", 20)),
    refs=[("TP", "printing and ribs"), ("AB1", "cap in the sleeve"), ("MTOP", "circle")],
    build=["Revolve the profile, rib the edge.", "Printing lies on the cap."],
)
P.part(
    "strobe_window",
    "Strobe light window",
    "lamp",
    dict(w=same(8.2, tol=0.5), d=same(21.4), h=same(15.25)),
    dims=dict(
        cover_r=same(15.0),
        red_r=same(13.9),
        foot_r=ph(16.0, "the clear cover stands on a light foot", 0.5, "AB1"),
        front_edge_deg=same(29.5, tol=2),
        rear_edge_deg=same(-61, tol=3),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(xy=WINDOW(12.7, 13.9, -58, 25), h=12.5, at=[0, 0, 1.4], colour="#ff2a2a", glow=1.0),
            dict(xy=WINDOW(13.95, 15.05), h=15.2, colour="#f2b8b0", alpha=0.3),
            dict(xy=WINDOW(14.6, 16.0), h=1.0, colour="#f2b8b0", alpha=0.4),
        ],
        c="photo",
        src="FR+PP",
        tol=0.4,
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#ff2a22", where="the red face behind the clear cover glows and lights the dots beside it"),
    material="clear plastic over a red lamp",
    colour="#e8281f",
    finish="gloss",
    refs=[
        ("AB1", "red face, clear cover and its foot"),
        ("FR", "left edge and the clear side"),
        ("PP", "red light on the dots"),
        ("TP", "red rim seen from above"),
    ],
    build=[
        "Cut the opening out of the sleeve.",
        "Clear cover flush in it, red face behind it.",
        "Red light on the dots next to it.",
    ],
)


def frame(i, name, w, d, holes, rise, inner, refs, cx=0):
    P.part(
        i,
        name,
        "bezel",
        dict(w=mt(w), d=mt(d), h=est(rise + 3.0, "rim measured, depth in the plate assumed", 1)),
        dims=dict(
            opening_w=mt(w),
            opening_d=mt(d),
            rim_above_face=ph(rise, "edge of the rim", 0.3),
            inner_w=mt(inner[0]),
            inner_d=mt(inner[1]),
        ),
        profile=dict(
            kind="solids",
            base="3.0 below the top face",
            solids=[
                dict(xy=RECT(w, d), holes=holes, h=2.95),
                dict(inset=[[0, 0], [0, rise - 0.35], [0.5, rise + 0.05]], w=w - 0.9, d=d - 0.9, r=0.4, at=[0, 0, 2.95]),
                dict(box=[w - 2.6, d - 2.6, 9], r=0.2, at=[0, 0, 0.8], cut=True),
            ]
            + [dict(box=[w - 2.0, d - 2.0, 0.9])],
            c="drw",
            src="MTOP+FR",
            tol=0.4,
        ),
        look=dict(type="bezel"),
        material="plastic",
        colour="#0d0d0f",
        finish="satin black, a thin light line on its edge",
        refs=refs,
        build=["Low black frame let into the top plate, a little proud of it."],
        unknown=["depth"],
    )


frame(
    "start_frame",
    "Frame of START/STOP",
    43.1,
    33.1,
    [RECT(40.0, 30.0)],
    1.2,
    (40.2, 30.2),
    [("MTOP", "four rectangles"), ("TP", "black frame"), ("AB1", "rim at an angle")],
)
P.part(
    "start_cap",
    "START/STOP button",
    "button",
    dict(w=mt(39.53), d=mt(29.49), h=ph(2.8, "top face, two pictures", 0.2)),
    dims=dict(
        top_w=ph(39.2, tol=0.4),
        top_d=ph(28.3, "the drawing gives 37.8 x 27.8", 0.6),
        side_below_face=est(2.0, "goes down into the frame", 1),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(inset=[[0, -2.0], [0, 2.1], [0.25, 2.55], [0.8, 2.8]], w=39.53, d=29.49, r=0.5)],
        c="photo",
        src="FR+PP+MTOP",
        tol=0.4,
    ),
    look=dict(type="button", style="metal_top"),
    material="metal or metallised plastic",
    colour="#c9cacc",
    finish="finely brushed silver, black lettering",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual push button", 0.5)),
    printed=["START/STOP"],
    refs=[("TP", "silver key with black letters"), ("AB1", "bevel and side"), ("MTOP", "rectangles")],
    build=["Flat silver block with a small bevel."],
)
frame(
    "key_frame",
    "Frame of the speed keys",
    49.1,
    9.6,
    [RECT(46.6, 7.0)],
    1.0,
    (47.69, 8.19),
    [("MTOP", "frame and two openings"), ("TP", "black frame"), ("AB1", "rim at an angle")],
)
P.part(
    "speed_key",
    "Speed key",
    "button",
    dict(w=mt(22.18), d=mt(6.68), h=ph(1.65, "top face, 1.5 to 1.7", 0.2)),
    dims=dict(
        top_w=ph(21.7, "the drawing gives 20.3", 0.4),
        top_d=ph(5.0, tol=0.4),
        window_w=mt(4.0),
        window_d=mt(1.5),
        window_x=mt(7.25, "middle of the window from the middle of the key"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -1.8], [0, 0.9], [0.3, 1.4], [0.75, 1.65]], w=22.18, d=6.5, r=0.3),
            dict(box=[4.0, 1.5, 0.12], at=[7.25, 0, 1.58], colour="#ff2436", glow=1.0),
        ],
        c="photo",
        src="FR+PP+MTOP",
        tol=0.3,
    ),
    look=dict(type="button", style="slim"),
    material="metallised plastic",
    colour="#c9cacc",
    finish="finely brushed silver, black numbers",
    light=dict(colour="#ff2436", where="only the small window at the right end; dark grey when it is off; both light for 78"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("MTOP", "plan with the window"), ("TP", "lettering, the 45 window is dark"), ("AB1", "the 33 window glows red")],
    build=["Bevelled bar with a window 4.0 x 1.5 mm."],
)
frame(
    "small_frame",
    "Frame of a small key",
    20.5,
    9.53,
    [RECT(18.0, 7.0)],
    0.9,
    (17.74, 6.73),
    [("MTOP", "four rectangles"), ("AB7", "rim close up"), ("TP", "black frame")],
)
P.part(
    "small_key",
    "Small key",
    "button",
    dict(
        w=ph(17.0, "foot of the key, close-up", 0.3, "AB7"),
        d=ph(6.1, "foot of the key, close-up", 0.3, "AB7"),
        h=ph(1.9, "three keys in two pictures: 1.91, 2.07, 1.89", 0.2),
    ),
    dims=dict(top_w=ph(16.2, "the drawing gives 15.86", 0.3, "AB7"), top_d=ph(5.3, "the drawing gives 4.85", 0.3, "AB7")),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -1.8], [0, 1.4], [0.4, 1.9]], w=17.0, d=6.1, r=0.3)],
        c="photo",
        src="AB7+FR+PP",
        tol=0.3,
    ),
    look=dict(type="button", style="slim"),
    material="metallised plastic",
    colour="#c9cacc",
    finish="finely brushed silver, black letters",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("AB7", "three keys close up"), ("MTOP", "rectangles"), ("TP", "lettering")],
    build=["Bevelled silver bar."],
)
for i, name, c, w in (
    (
        "led_red",
        "Red light above a key",
        "#ff2020",
        "REVERSE: flashes while the platter turns backwards. 8%/16%: steady at 8, flashes at 16",
    ),
    ("led_green", "Green light at zero", "#8dff1e", "lights at zero and while the quartz lock is on"),
):
    P.part(
        i,
        name,
        "led",
        dict(w=mt(5.5), d=mt(2.5), h=est(0.1, "flush lens", 0.1)),
        dims=dict(opening_w=mt(5.5), opening_d=mt(2.5)),
        profile=dict(
            kind="solids",
            base=".5 below the top face",
            solids=[dict(box=[5.4, 2.4, 0.5], r=0.3, colour=c, glow=1.0)],
            c="drw",
            src="MTOP",
            tol=0.2,
        ),
        look=dict(type="led", style="bar"),
        light=dict(colour=c, where=w),
        material="plastic",
        colour=c,
        finish="clear bar, flush with the plate, glowing",
        refs=[("TP", "glowing bar"), ("MTOP", "outline"), ("AB7", "flush in the plate")],
        build=["Flush bar in the plate."],
    )

# ---- stylus light --------------------------------------------------------------------------------------------------------
pill = lambda r, x=7.0, n=12: [
    [round(x + r * math.cos(a), 3), round(r * math.sin(a), 3)] for a in [math.pi * (i / n - 0.5) for i in range(n + 1)]
] + [[round(-x - r * math.cos(a), 3), round(-r * math.sin(a), 3)] for a in [math.pi * (i / n - 0.5) for i in range(n + 1)]]
P.part(
    "light_pod",
    "Plate of the stylus light",
    "bezel",
    dict(w=mt(28.3), d=mt(14.3), h=est(2.2, "as deep as the seat of the switch", 0.6)),
    dims=dict(
        opening_w=mt(28.3),
        opening_d=mt(14.3),
        opening_corner_r=mt(7.17),
        plate_r=est(6.8, "thin groove round it", 0.2),
        top_above_face=ph(0.05, "flush", 0.3),
        seat_dia=mt(9.5),
    ),
    profile=dict(
        kind="solids",
        base="2.0 below the top face",
        solids=[
            dict(xy=pill(7.15), h=1.3),
            dict(xy=pill(6.8), h=2.05),
            dict(rz=[[0, 0.5], [4.0, 0.5], [4.75, 2.1], [0, 2.1]], at=[7.0, 0, 0], cut=True),
        ],
        c="drw",
        src="MTOP",
        tol=0.3,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#19191b",
    finish="satin black",
    refs=[("MTOP", "outline and circles"), ("TP", "plate with its groove"), ("PP", "dished seat")],
    build=["Pill-shaped plate with a groove round it.", "Seat for the switch."],
)
P.part(
    "stylus_light",
    "Stylus light",
    "lamp",
    dict(
        dia=ph(9.9, "side of the post", 0.3), h=ph(28.6, "raised; 28.5 to 28.7 in three pictures, 22.6 in the front picture", 0.4)
    ),
    dims=dict(ring_dia=mt(11.0)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(rz=[[0, 0], [5.5, 0], [5.5, 0.35], [5.0, 0.5], [0, 0.5]], colour="#0c0c0d"),
            dict(rz=[[0, 0.4], [4.95, 0.4], [4.95, 27.9], [4.3, 28.6], [0, 28.6]], metal=True),
            dict(box=[3.6, 4.4, 8.4], r=0.4, at=[-1.75, -3.48, 18.3], turn=-26.7, cut=True),
            dict(ball=3.2, at=[-0.9, -1.8, 21.0], colour="#ffd9a0", glow=1.0),
        ],
        c="photo",
        src="PP+AB2+FR",
        tol=0.4,
    ),
    look=dict(type="target_light"),
    light=dict(
        colour="#ffd9a0",
        where="warm light from an upright opening 3.6 x 8.4 in the side of the post that looks toward the spindle",
    ),
    material="aluminium",
    colour="#c6c7c9",
    finish="plain, finely brushed silver",
    motion=dict(kind="pop up", axis="z", travel_mm=est(28.0, "sinks until its top is level with the plate", 2)),
    refs=[
        ("PP", "height and plain side"),
        ("TP", "warm light"),
        ("MTOP", "circle"),
        ("BA", "opening with the lamp in it"),
        ("MPARTS", "pressed down to switch it off"),
    ],
    build=[
        "Plain silver post with a black ring at its foot, an opening 3.6 wide from 18.3 to 26.7 above the top face on the side toward the spindle, a warm lamp in it.",
        "Shown raised, as in every maker picture.",
    ],
    unknown=["the lamp inside the opening"],
)
P.part(
    "light_switch",
    "Switch of the stylus light",
    "button",
    dict(dia=ph(5.4, "the drawing gives 5.55", 0.2), h=ph(5.0, "top, two pictures", 0.4)),
    dims=dict(top_dia=mt(4.65)),
    profile=dict(
        kind="solids",
        base="top face; it goes down to the floor of its seat",
        solids=[dict(rz=[[0, -1.5], [2.7, -1.5], [2.7, 4.6], [2.33, 5.0], [0, 5.0]])],
        c="photo",
        src="PP+MTOP",
        tol=0.3,
    ),
    look=dict(type="button", style="metal round"),
    material="metal",
    colour="#c6c7c9",
    finish="silver",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual push button", 0.6)),
    refs=[("MTOP", "circles"), ("PP", "silver pin in its seat"), ("TP", "from above")],
    build=["Revolve the profile."],
)

# ---- pitch ---------------------------------------------------------------------------------------------------------------
NAR = [
    [a, round(0.926 * b + 0.55, 2)]
    for a, b in [
        [-10, -0.594],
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
        [10, -0.594],
    ]
]
P.part(
    "pitch_cap",
    "Pitch slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=mt(16.5),
            d=mt(20.0),
            h=ph(8.7, "from .9 to 9.6 above the top face", 0.4),
            color="#c9cacc",
            finish="satin",
            line=True,
            line_color="#0a0a0a",
        )
    ),
    dims=dict(ridge_d=mt(7.0), line_d=mt(1.0), base_above_face=ph(0.9, "light gap below the cap", 0.3)),
    profile=dict(
        kind="two outlines",
        wide=[[-8.25, 0], [8.25, 0], [8.25, 8.7], [-8.25, 8.7]],
        narrow=NAR,
        c="photo",
        src="FR+PP+PLX",
        tol=0.4,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#c9cacc",
    finish="satin silver, black groove line across the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=mt(100.0, "printed scale from -8 to +8")),
    refs=[("MTOP", "plan"), ("AB7", "silver cap close up"), ("PP", "hollow flanks and ridge"), ("TP", "black line")],
    build=["Side outline pulled 16.5 mm wide.", "Black line 1.0 mm wide over the ridge."],
)

# ---- tonearm: shapes of the sister unit, 2.7 mm lower on the plate (heights above the desk are those of this unit) ------------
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
    "arm_base",
    "Arm base disc",
    "other",
    dict(dia=t8(79.0), h=r9(1.54, "from 92.23 to 93.77")),
    dims=dict(slot_x0=t8(394.45), slot_x1=t8(397.47), slot_y0=t8(113.2), slot_y1=t8(127.0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [39.5, 0], [39.5, 1.04], [39.0, 1.54], [0, 1.54]]),
            dict(box=[3.0, 13.8, 6], at=[17.96, 25.1, -1], cut=True),
        ],
        c="photo",
        src="PLX+FR+PP",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#111112",
    finish="satin black",
    refs=[("MTOP", "circle and lever slot"), ("MREAR", "height"), ("TP", "from above")],
    build=["Flat disc with a slot for the lever.", "Two small raised marks beside the slot: arm up, arm down."],
)
P.part(
    "turret",
    "Arm bearing seat",
    "other",
    dict(dia=t8(37.2), h=r9(9.1, "from 93.77 to 102.87")),
    dims=dict(step_dia=t8(30.0)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [18.6, 0], [18.6, 8.1], [18.1, 8.6], [15.0, 8.6], [14.7, 9.1], [0, 9.1]],
        c="photo",
        src="PLX+FR+PP",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#131314",
    finish="satin black",
    refs=[("MTOP", "four circles about the pivot"), ("PP", "round step under the bracket")],
    build=["Revolve the profile."],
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
    dict(w=t8(44.0), d=t8(20.0), h=r9(8.2, "from 93.73 to 101.93")),
    dims=dict(
        end_radius=t8(10.0), mark_x=t8(405.5), mark_size=photo(2.3, "PLX+FR+PP", "raised triangle that points at the dial", 0.3)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=AH, h=8.2),
            dict(xy=[[-13.6, -1.1], [-11.1, 0], [-13.6, 1.1]], h=0.5, at=[0, 0, 8.2]),
            dict(xy=[[0, -10]] + AH[2:-2] + [[0, 10], [-6, 10], [-6, -10]], h=1.5, at=[0, 0, -1.4]),
        ],
        c="photo",
        src="PLX+FR+PP",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#131314",
    finish="satin black",
    refs=[
        ("MTOP", "outline with the round end"),
        ("MREAR", "height"),
        ("PP", "arm with the dial on it"),
        ("TP", "triangle mark"),
    ],
    build=["Bar with a round end that runs from the bearing seat to the dial."],
)
P.part(
    "antiskate_dial",
    "ANTI-SKATING dial",
    "dial",
    dict(dia=r9(19.0), h=two(4.92, "printed marks at 106.85 above the desk, from 101.93; 107.03 in the rear view", 0.1)),
    dims=dict(top_dia=r9(17.5)),
    profile=dict(
        kind="revolve", rz=[[0, 0], [9.5, 0], [9.25, 4.42], [8.75, 4.92], [0, 4.92]], c="photo", src="PLX+FR+PP", tol=0.2
    ),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#1b1b1c",
    finish="grained black, light printing",
    printed=[
        "ANTI-SKATING",
        "0 1 2 3 4 5 6 7",
        "dot at 0, a long mark at 1 to 7 and three short marks between; none between 0 and 1",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=photo(180, "PLX+FR+PP", "from 0 to 7 on its scale", 5)),
    refs=[("MTOP", "circle"), ("MREAR", "outline"), ("TP", "scale"), ("MPARTS", "how it is set")],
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
        d=photo(8.5, "FR+PP+AB2", "depth of the bar; 9.8 on the sister unit", 0.5),
        h=r9(41.54, "from 93.73 to 135.27"),
    ),
    dims=dict(
        gap_h=r9(26.0),
        top_bar_h=r9(5.0),
        lean_of_leg=two(3.6, tol=0.3),
        end_radius=t8(4.9),
        edge_radius=r9(0.75, "two lines along every edge"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=BR, d=8.5, at=[0, 0.6, 0], round=0.75),
            dict(cyl=[9.0, 5.0], at=[0, 0.3, 36.54], round=0.75),
            dict(box=[3.4, 1.0, 27.0], at=[-23.9, -2.4, 9.5], colour="#050505"),
        ],
        c="photo",
        src="PLX+FR+PP",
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
        ("FR", "the yoke almost from the front; both top edges read in two pictures"),
        ("PP", "at an angle"),
        ("MTOP", "plan, turned 25 degrees"),
        ("MREAR", "outline"),
        ("AB2", "outline from the side"),
    ],
    unknown=[
        "what closes the narrow gap between leg and gimbal: it is black in the front, right and rear pictures while the window of the gimbal is open, so a black strip is put there (estimate)"
    ],
    build=[
        "Pull the outline 8.5 mm deep; the leg runs straight down to the disc.",
        "Round the edges, round the end over the pivot.",
    ],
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
        h=r9(24.73, "from 104.23 to 128.96"),
    ),
    dims=dict(
        bar_left=two(4.05, tol=0.2),
        bar_right=two(4.5, tol=0.3),
        bar_top=two(4.8, tol=0.2),
        corner_r=two(4.6, tol=0.5),
        cross_tube_dia=s11(12.0, "part of its circle beside the frame", 0.6),
        cross_tube_step_dia=photo(9.0, "PLX+FR+PP", "thinner step at both ends", 0.8),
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
        c="photo",
        src="PLX+FR+PP",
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
        ("FR", "frame, cross tube and side screw"),
        ("PP", "at an angle"),
        ("MREAR", "outline"),
        ("AB2", "side face and tube"),
        ("MTOP", "plan"),
    ],
    build=["Rounded frame with 5 mm bars.", "Cross tube through it."],
)
P.part(
    "pivot_screw",
    "Pivot screw",
    "screw",
    dict(dia=t8(6.1), h=r9(0.5)),
    dims=dict(
        inner_dia=photo(4.2, "PLX+FR+PP", "inner screw", 0.3),
        slot_w=t8(0.6, tol=0.2),
        nut_ring=photo(1.0, "PLX+FR+PP", "bright ring", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.1, 0.5], bevel=0.15),
            dict(cyl=[4.2, 0.7], bevel=0.1),
            dict(box=[8, 0.6, 1], at=[0, 0, 0.3], cut=True),
        ],
        c="photo",
        src="PLX+FR+PP",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#cfcfd1",
    finish="bright",
    refs=[("TP", "slotted screw in a bright ring"), ("MTOP", "circle"), ("PP", "top and side screw")],
    build=["Bright ring with a slotted screw in it."],
)
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=t8(14.0), h=t8(51.0, "length along the arm")),
    dims=dict(front_dia=t8(12.1), rear_dia=t8(9.8)),
    profile=dict(
        kind="solids",
        base="rear end; runs along the arm",
        solids=[
            dict(rz=[[0, 0], [4.9, 0], [7.0, 1.0], [7.0, 41.5], [6.05, 50.5], [5.75, 51.0], [0, 51.0]]),
            dict(cyl=[11.0, 4], at=[0, 0, 48.0], cut=True),
            dict(cyl=[11.0, 0.3], at=[0, 0, 48.0], colour="#0b0b0c"),
        ],
        c="photo",
        src="PLX+FR+PP",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#8b8b8f",
    finish="satin grey metallic",
    refs=[("MTOP", "outline from above"), ("TP", "grey body"), ("PP", "taper toward the tube")],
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
    profile=dict(
        kind="path", dia=9.5, path=TUBE, base="the pivot at the height of the tube axis", c="photo", src="PLX+FR+PP", tol=0.2
    ),
    look=dict(type="tonearm"),
    material="steel or aluminium tube",
    colour="#d4d4d6",
    finish="polished chrome",
    detail=[
        "The S: straight 6 mm, bend to the right (radius 65.4, 15 degrees), straight 65 mm, bend to the left (radius 50, 42 degrees), straight 22 mm.",
        "It lies level at 115.96 above the desk.",
    ],
    refs=[("MTOP", "both edges of the tube"), ("AB2", "height and thickness"), ("TP", "from above"), ("PP", "reflections")],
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
        c="photo",
        src="PLX+FR+PP",
        tol=0.2,
    ),
    look=dict(type="locking_nut"),
    material="metal",
    colour="#cfcfd1",
    finish="polished, one band of diamond knurling",
    motion=dict(kind="rotate", axis="along the arm", range_deg=est(30, "bayonet lock", 15)),
    refs=[("MTOP", "outline with the knurled band"), ("AB8", "knurling close up"), ("PP", "two rows of points")],
    build=["Revolve the profile, diamond knurl on the 4 mm band."],
)
slot = lambda x, y0, y1, r, n=6: [
    [round(x + r * math.cos(math.pi * i / n), 3), round(y1 - r + r * math.sin(math.pi * i / n), 3)] for i in range(n + 1)
] + [[round(x - r * math.cos(math.pi * i / n), 3), round(y0 + r - r * math.sin(math.pi * i / n), 3)] for i in range(n + 1)]
P.part(
    "rear_shaft",
    "Weight shaft",
    "other",
    dict(dia=t8(8.8), h=t8(43.0, "length behind the arm body")),
    dims=dict(
        line_w=t8(0.6, "black line along the top"),
        end_hole_dia=photo(5.2, "BA", "dark hole in the bright collar behind the weight", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="rear end of the arm body; runs to the rear",
        solids=[
            dict(rz=[[0, 0], [4.4, 0], [4.4, 42.3], [4.1, 42.7], [0, 42.7]]),
            dict(cyl=[5.2, 10], at=[0, 0, 35.0], cut=True),
            dict(cyl=[5.2, 5.6], at=[0, 0, 35.0], colour="#060607"),
        ],
        c="photo",
        src="PLX+FR+PP",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="steel",
    colour="#cfcfd1",
    finish="polished, black line along the top",
    refs=[("MTOP", "outline and centre line"), ("TP", "bright shaft"), ("AB2", "end behind the weight")],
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
        kind="solids",
        base="front end; runs to the rear",
        solids=[dict(rz=[[0, 0], [5.3, 0], [14.65, 3.51], [15.45, 4.0], [15.45, 8.5], [14.4, 9.0], [0, 9.0]])]
        + [
            dict(
                path=[
                    [
                        round(q * math.cos(math.radians(9 * k)), 3),
                        round(q * math.sin(math.radians(9 * k)), 3),
                        round((q - 5.3) * 0.3754, 3),
                    ]
                    for q in (7.0, 8.8 if k % 5 else 9.8)
                ],
                dia=0.28,
                colour="#e4e4e4",
            )
            for k in range(40)
        ],
        c="photo",
        src="PLX+FR+PP",
        tol=0.2,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="plastic",
    colour="#101011",
    finish="satin black, light printing on the cone, knurled edge",
    printed=[
        "0",
        "0.5",
        "1",
        "1.5",
        "2",
        "2.5",
        "3",
        "3.5",
        "a mark every 0.1 from 7.0 to 8.8 mm from the axis, every fifth one to 9.8; figures 2.4 high at 11.3, their feet toward the axis",
    ],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None),
    refs=[("MTOP", "outline"), ("PP", "scale on the cone"), ("FR", "scale and knurl"), ("MPARTS", "how it is set")],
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
    dims=dict(knurl_from=t8(10.6), knurl_mid=t8(14.1), knurl_to=t8(17.6), side_screw_dia=s11(4.0)),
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
            [14.1, 19.55],
            [0, 19.55],
        ],
        c="photo",
        src="PLX+FR+PP",
        tol=0.2,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#c6c6c8",
    finish="polished; two black knurled bands near the rear",
    detail=[
        "Two bands of coarse knurling, black, side by side.",
        "A slotted screw sits in the right side.",
        "The rear end is one flat bright disc with a thin dark line at its edge; the collar of the shaft sticks out of it.",
    ],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None, travel_mm=est(10, "moves on its thread", 4)),
    refs=[
        ("MTOP", "outline and both bands"),
        ("PP", "chrome body, black bands, side screw"),
        ("AB2", "side screw"),
        ("MPARTS", "loose weight"),
    ],
    build=["Revolve the profile, knurl both bands (about 44 teeth) and paint them black."],
)
P.part(
    "weight_band",
    "Knurled band of the weight",
    "ring",
    dict(dia=t8(30.2, tol=0.3), h=t8(7.0, "both bands")),
    dims=dict(teeth=photo(44, "PLX+FR+PP", "counted on the visible half", 4)),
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
        src="PLX+FR+PP",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="painted metal",
    colour="#141415",
    finish="black",
    refs=[("TP", "two rows of teeth"), ("PP", "at an angle")],
    build=["Two toothed bands painted black."],
)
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
    [3.5, 18.9],
    [3.75, 19.6],
    [4.3, 20.1],
    [4.9, 20.2],
    [5.5, 20.05],
    [6.05, 19.5],
    [6.3, 18.8],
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
_ar = lambda r, a0, a1, n=14: [
    [round(r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), 3), round(r * math.sin(math.radians(a0 + (a1 - a0) * k / n)), 3)]
    for k in range(n + 1)
]
CLAMP = (
    [[4.95, -9.0], [7.1, -9.0], [7.1, 5.0], [6.7, 5.6]]
    + _ar(7.1, 62, 158)
    + [[-10.6, 3.0], [-10.6, 1.5], [-7.0, 1.0], [-6.8, -1.6], [-4.95, -1.6]]
    + _ar(4.95, 197, 0)
)
NOSE = [
    [-10.4, 0],
    [-9.8, 16.0],
    [-8.6, 27.0],
    [-7.3, 33.9],
    [-6.2, 38.0],
    [-4.4, 38.9],
    [-1.4, 39.7],
    [2.0, 40.2],
    [4.6, 39.7],
    [6.2, 38.3],
    [7.1, 36.0],
    [7.9, 31.0],
    [8.8, 25.0],
    [9.3, 18.0],
    [9.9, 0],
]
P.part(
    "rest_housing",
    "Arm rest housing",
    "other",
    dict(
        w=t8(20.3),
        d=photo(40.2, "FR+PP+AB2", "its outline read in three pictures, they agree within .5", 0.6),
        h=r9(7.6, "from 92.32 to 99.92"),
    ),
    dims=dict(boss_dia=t8(9.0), boss_h=r9(2.0)),
    profile=dict(
        kind="solids",
        base="92.32 above the desk; the point is x 378.0, y 111.0",
        solids=[dict(xy=NOSE, h=7.6), dict(cyl=[9.0, 2.0], at=[-0.3, 33.4, 7.6], bevel=0.3)],
        c="photo",
        src="PLX+FR+PP",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    refs=[("MTOP", "outline"), ("PP", "nose with the clamp on it"), ("FR", "from the front")],
    build=["Rounded nose that carries rest, clamp and lifter."],
)
P.part(
    "rest_post",
    "Post of the arm rest",
    "other",
    dict(dia=same(5.0), h=photo(4.0, "AB2+PP", "from the housing up into the rest; only a bright sliver of it shows", 1.0)),
    look=dict(type="other"),
    material="steel",
    colour="#c9c9cb",
    finish="polished",
    refs=[("AB2", "bright spot between boss and rest"), ("PP", "the same"), ("FR", "the same")],
    build=["Plain pin; a bright sliver shows between the round boss and the rest."],
)
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(
        w=two(18.2, "from the tip of the left arm to the outside of the prong", 0.3),
        d=s11(7.0, "prong and stem, from y 140.15 to 147.0", 0.2),
        h=photo(
            20.2, "AB2+PP", "from 103.23 to 123.4: the prong ends level with the clamp, 5.8 lower than on the sister unit", 1.2
        ),
    ),
    dims=dict(
        prong_w=two(2.8, "the plan gives 3.05", 0.2),
        prong_top_z=photo(123.4, "AB2+PP", None, 1.2),
        left_arm_top_z=two(112.23, "corner in both pictures", 0.2),
        left_arm_h=two(2.7, tol=0.3),
        saddle_dia=t8(9.5, "the tube lies in it"),
        stem_w_bottom=two(6.3, tol=0.6),
        stem_h=s11(8.0, "from 103.23 to the tube", 0.5),
        turned_deg=two(8.5, "counterclockwise seen from above; 10.4 in the plan", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="103.23 above the desk; the point is x 377.0, y 144.6; pull the front outline 7.0 deep",
        solids=[dict(pts=REST, d=7.0, at=[0, -0.4, 0], round=0.3)],
        c="photo",
        src="PLX+FR+PP",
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
        ("PP", "prong, left arm and the tapered stem"),
        ("FR", "left arm from the front, prong"),
        ("TP", "from above"),
        ("MTOP", "plan"),
        ("AB2", "outline from the side"),
    ],
    build=["Pull the front outline 7 mm deep, round the edges .3 mm.", "The prong stands right against the tube."],
)
P.part(
    "arm_clamp",
    "Arm clamp",
    "other",
    dict(
        w=photo(17.7, "AB2+PP", "from the tip of the tab to the right side", 0.8),
        d=photo(2.4, "TP", "thickness along the tube", 0.6),
        h=photo(16.1, "AB2+PP", "from 107.0 to 123.1 above the desk", 1.0),
    ),
    dims=dict(
        outer_r=photo(7.1, "AB2+PP", "round hoop over the tube", 0.5),
        inner_r=photo(4.95, "AB2+PP", "lies close round the tube", 0.4),
        tab_tip_above_tube_axis=photo(2.3, "FR+PP+AB2", "three pictures", 0.6),
        tab_len=photo(3.5, "FR+PP+AB2", "beyond the hoop", 0.8),
    ),
    profile=dict(
        kind="solids",
        base="the middle of the tube in the rest",
        solids=[dict(pts=CLAMP, d=2.4, at=[0, 1.2, 0], round=0.35)],
        c="photo",
        src="AB2+PP+FR",
        tol=0.7,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#17181a",
    finish="satin black, a light line on both edges of the hoop",
    detail=[
        "A round hoop that closes over the tube from the right, with a small flat tab at the left to lift it.",
        "Shown closed.",
    ],
    motion=dict(kind="swing", axis="along the arm", range_deg=est(100, "swings off the tube to the right", 30)),
    refs=[
        ("AB2", "hoop, tab and right side"),
        ("PP", "the same from the right"),
        ("FR", "hoop from the front"),
        ("TP", "thin line across the tube"),
    ],
    build=["Pull the front outline 2.4 mm deep, right in front of the prong of the rest."],
    unknown=["its hinge"],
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
    dict(w=t8(45.0, "from x 341.4 to 386.6", 0.5), d=t8(26.5, tol=0.6), h=r9(7.0, "from 99.93 to 106.92")),
    dims=dict(
        radius=t8(38.0),
        band_w=t8(4.2, "from 35.9 to 40.1 round the pivot; 36.2 to 40.5 in the pictures", 0.3),
        ridge_w=t8(2.2),
        band_top_z=two(105.13, "right end; 105.33 in the side view", 0.3),
        ridge_top_z=r9(106.92),
        end_right_deg=two(166.4, "degrees from the rear edge, clockwise", 1),
        end_left_deg=t8(249.5, tol=1),
    ),
    profile=dict(
        kind="solids",
        base="99.93 above the desk; the point is the pivot",
        solids=[
            dict(xy=ARC(38.0, 2.1, 169.5, 246.4), h=5.3),
            dict(xy=ARC(38.0, 1.1, 178.0, 246.4), h=7.0, colour="#2f2f31"),
            dict(cyl=[5.3, 6.8], at=[-23.0, 23.1, -4.0]),
            dict(xy=[[-25.6, 21.0], [-21.0, 20.2], [-9.0, 31.0], [-9.0, 36.5], [-14.0, 35.5]], h=3.0, at=[0, 0, -2.5]),
        ],
        c="photo",
        src="PLX+FR+PP",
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
        ("PP", "round right end beside the rest, ridge on the left"),
        ("TP", "curved bar"),
        ("FR", "band with its ridge"),
        ("MREAR", "heights"),
        ("MTOP", "named elevation"),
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
        h=s11(2.95, "from 99.93 to 102.88"),
    ),
    dims=dict(
        screw_hole_dia=two(4.9, "dark ring round the screw", 0.4), step_h=s11(1.5, "lower step behind it, from y 112.8 to 120.4")
    ),
    profile=dict(
        kind="solids",
        base="99.93 above the desk; the point is the middle of the screw",
        solids=[
            dict(xy=[[-8.1, -4.35], [3.3, -4.35], [4.0, -1.8], [4.3, 3.5], [4.3, 4.5], [-8.1, 4.5]], h=2.95),
            dict(cyl=[4.9, 3], at=[0, 0, 1.9], cut=True),
            dict(box=[8.0, 7.6, 1.5], at=[-4.1, -8.2, 0]),
        ],
        c="photo",
        src="PLX+FR+PP",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    refs=[("PP", "block with the screw beside the prong"), ("AB2", "heights and depth")],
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
    refs=[("PP", "cross-head screw in its round seat"), ("MPARTS", "lifter height")],
    build=["Pan head with a cross recess, sunk a little into the block."],
    unknown=["thread"],
)
P.part(
    "base_cover",
    "Cover plate beside the lever",
    "other",
    dict(w=t8(29.0, tol=0.4), d=t8(22.3), h=r9(1.55, "from 93.77 to 95.32")),
    dims=dict(
        outer_dia=t8(79.1, "glint of the edge at 39.6 in the picture"), slot_w=t8(3.02), slot_y0=t8(113.2), slot_y1=t8(127.0)
    ),
    profile=dict(
        kind="solids",
        base="93.77 above the desk; the point is the pivot",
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
        c="photo",
        src="PLX+FR+PP",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    refs=[("PP", "raised plate with the lever slot"), ("MREAR", "height"), ("TP", "from above")],
    detail=[
        "Two raised marks right of the slot, .5 mm high: an arrow head with a gap to its bar means arm up, an arrow head that touches its bar means arm down."
    ],
    build=[
        "Segment of a disc with the lever slot, the two raised marks beside it.",
        "Its round side is flush with the arm base disc and goes down over it to 92.23; only that edge is rounded, .5 mm.",
    ],
)
# ---- parts of the arm that are different here ------------------------------------------------------------------------------
P.part(
    "scale_plate",
    "Round plate under the arm",
    "plate",
    dict(dia=mt(115.0), h=ph(1.2, "from the top face to the foot of the height ring", 0.6)),
    dims=dict(ring_edge_dia=mt(115.9, "dark groove round it", 0.5), cut_radius=ph(167.6, "cut off along the platter", 0.6, "TP")),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -0.6], [57.5, -0.6], [57.5, -0.15], [57.0, 0.1], [52.0, 0.35], [46.0, 0.6], [0, 0.6]]),
            dict(cyl=[335.2, 9], at=[-198.92, 80.0, -3], cut=True),
        ],
        c="photo",
        src="TP+FR",
        tol=0.5,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#1a1b1d",
    finish="satin black, plain: no scale is printed on it",
    detail=[
        "Beside the platter it is cut off along an arc round the spindle.",
        "A dark line runs round it; toward the ring it rises by a hair.",
    ],
    refs=[
        ("TP", "circle and the cut along the platter"),
        ("MTOP", "circles"),
        ("FR", "reflections on the plain plate"),
        ("AB2", "the same from the right"),
    ],
    build=["Revolve the profile, cut it round the spindle."],
    unknown=["its exact slope"],
)
GEAR = [
    [round(r * math.sin(math.radians(3 * k + a)), 3), round(-r * math.cos(math.radians(3 * k + a)), 3)]
    for k in range(120)
    for r, a in ((43.5, 0.81), (43.5, 2.19), (42.3, 2.35), (42.3, 3.65))
]
P.part(
    "height_ring",
    "Arm height ring",
    "dial",
    dict(
        dia=mt(87.0, "middle one of three circles; pictures give 86.6 to 88", 0.8),
        h=ph(9.6, "from .6 to 10.2 above the top face", 0.4),
    ),
    dims=dict(rib_count=ph(120, "spacing of the ribs in the rear picture", 1, "BA"), chamfer=est(1.0, "soft upper edge", 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=GEAR, h=8.8), dict(rz=[[0, 8.8], [42.5, 8.8], [41.9, 9.6], [0, 9.6]])],
        c="photo",
        src="BA+AB8+MTOP",
        tol=0.4,
    ),
    look=dict(type="arm_height_ring", style="ribbed"),
    material="plastic",
    colour="#131315",
    finish="satin black",
    detail=["120 upright ribs, 3 degrees apart. No scale and no mark is visible in any picture."],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=same(180, "as on the sister unit", 30),
        lifts_arm_mm=same(6, "as on the sister unit", 1),
    ),
    refs=[("BA", "ribs from the rear"), ("AB8", "ribs close up"), ("MTOP", "diameter"), ("TP", "from above")],
    build=["Ribbed outline pulled up, small chamfer on top."],
)
P.part(
    "lift_carrier",
    "Curved block below the arm lifter",
    "other",
    dict(
        w=ph(29.5, tol=2, src="TP+AB8"),
        d=ph(28.0, tol=2, src="TP+AB8"),
        h=ph(3.4, "from 11.8 to 15.2 above the top face", 1.2, "AB8"),
    ),
    dims=dict(outer_r=ph(36.0, tol=1, src="AB8"), inner_r=ph(28.4, tol=1, src="TP")),
    profile=dict(
        kind="solids",
        base="11.84 above the top face; the point is the pivot",
        solids=[dict(xy=ARC(32.2, 3.8, 196, 244), h=3.4, round=0.4)],
        c="photo",
        src="AB8+TP",
        tol=1.2,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#151517",
    finish="satin black, a light line on the upper edge",
    refs=[("AB8", "curved block with a gap above it"), ("TP", "its inner edge and round end")],
    build=["Curved bar with a round end, concentric with the pivot."],
    unknown=["where it ends under the tube"],
)
P.part(
    "lifter_lever",
    "Arm lifter lever",
    "switch",
    dict(dia=same(5.5, "thick end of the handle", 0.5), h=ph(25.6, "from the disc to the tip at 37.4 above the top face", 0.8)),
    dims=dict(tip_x=ph(412.0, "four pictures", 1.0), tip_y=ph(133.0, "four pictures", 1.5), tip_dia=same(3.0), rod_dia=same(2.4)),
    profile=dict(
        kind="solids",
        base="11.84 above the top face; the point is the middle of the slot",
        solids=[
            dict(
                path=[[0, 2.4, -1.5], [0.1, 3.2, 1.6], [0.5, 5.2, 6.2], [1.6, 6.6, 8.6], [4.38, 9.62, 14.36]],
                dia=2.4,
                colour="#b9babc",
                metal=True,
            ),
            dict(
                rz=[[0, 0], [2.25, 0], [2.75, 3.0], [1.5, 14.4], [1.3, 15.1], [0.75, 15.7], [0, 15.9]],
                at=[4.38, 9.62, 14.36],
                axis=[11.7, 3.3, 11.2],
            ),
        ],
        c="photo",
        src="FR+PP+AB2+AB8",
        tol=0.9,
    ),
    look=dict(type="cue_lever"),
    material="plastic handle on a bent steel rod",
    colour="#141415",
    finish="satin black handle, bright rod",
    motion=dict(kind="swing", axis="x", range_deg=est(50, "from arm down to arm up", 15), positions=["up", "down"]),
    refs=[
        ("AB8", "bright rod and tapered handle"),
        ("FR", "from the front"),
        ("TP", "leaning to the right, seen from above"),
        ("AB2", "from the right"),
    ],
    build=[
        "Bent bright rod out of the slot, on it a black handle that is thickest near the rod and runs out to a small round tip."
    ],
)

# ---- headshell, cartridge ------------------------------------------------------------------------------------------------
SIDE = [
    [16.3, 4.4],
    [42.6, 4.4],
    [42.6, 0],
    [36, -0.2],
    [30, -0.9],
    [26, -2.7],
    [22.5, -5.7],
    [20.3, -8.1],
    [18.5, -9.2],
    [15.4, -9.2],
    [16, -3.4],
    [14.3, -3.0],
    [15, -0.9],
    [16.3, 0.1],
]
FOLD = [[42.0, 4.4], [50.2, 4.4], [58.5, 3.15], [67.0, 1.65], [67.0, -0.95], [58.0, -0.45], [47.0, 0.5], [42.0, 0]]
PLAN = [
    [-7.2, 41.9],
    [-7.2, 46.3],
    [-7.7, 46.8],
    [-9.3, 47.2],
    [-9.85, 47.8],
    [-9.9, 64.9],
    [-9.4, 65.5],
    [-5.0, 66.15],
    [0, 66.4],
    [5.0, 66.15],
    [9.4, 65.5],
    [9.9, 64.9],
    [9.85, 47.8],
    [9.3, 47.2],
    [7.7, 46.8],
    [7.2, 46.3],
    [7.2, 41.9],
]
BLADE = [
    [7.0, 4.1],
    [12.3, 5.6],
    [16.4, 6.75],
    [20.2, 7.6],
    [23.9, 8.1],
    [26, 8.2],
    [27.3, 7.2],
    [28, 6.0],
    [27.85, 5.5],
    [26.9, 5.4],
    [26, 6.5],
    [23.9, 6.5],
    [20.2, 5.9],
    [16.4, 4.95],
    [11.5, 2.9],
    [7.0, 0.4],
]
ab8 = lambda v, how="two close-ups in the frame of the shell", tol=0.2: photo(v, "AB7+AB8", how, tol)
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(
        w=ab8(19.8),
        d=ab8(52.0, "from the hook at the rear to the middle of the front edge", 0.5),
        h=ab8(17.4, "from the lower end of the side walls to the top of the finger lift", 0.4),
    ),
    dims=dict(
        tongue_w=ab8(14.4),
        top_above_face=ab8(38.3, "flat top above the top face of the unit", 0.3),
        top_above_tube_axis=ab8(4.3),
        front_edge_top_above_face=ab8(35.8),
        front_plate_h=ab8(3.9, "near the shoulders; 2.7 at the front edge"),
        fold_from=ab8(50.0, "from the end of the tube", 0.5),
        fold_deg=ab8(9.5, tol=0.8),
        hole_dias="7.5, 7.2, 6.7",
        small_hole_dia=ab8(4.2, "countersink; thread 3.0"),
        screw_slot_w=ab8(5.2),
        screw_slot_through_w=ab8(3.0),
        screw_slot_len=ab8(12.5),
        screw_pitch=ab8(12.3),
        lift_tip_out=ab8(28.0, "from the middle of the shell", 0.3),
        lift_top_above_face=ab8(42.1),
        wall=est(1.4, "edges seen from below only in part", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="33.9 above the top face; the point is the end of the arm tube",
        solids=[
            dict(pts=SIDE, d=14.4, turn=90, round=0.25),
            dict(pts=FOLD, d=20.4, turn=90, within=dict(xy=PLAN, h=14, at=[0, 0, -4])),
            dict(pts=[[17.7, -12], [43.5, -12], [43.5, -0.1], [41.0, 2.2], [17.7, 2.2]], d=11.6, turn=90, cut=True),
        ]
        + [dict(cyl=[d, 12], at=[0, v, -2.5], cut=True) for v, d in ((23.05, 7.0), (32.4, 6.7), (41.35, 6.2))]
        + [
            dict(rz=[[0, 3.8], [d / 2, 3.8], [d / 2 + 0.7, 4.5], [0, 4.5]], at=[0, v, 0], cut=True)
            for v, d in ((23.05, 7.0), (32.4, 6.7), (41.35, 6.2))
        ]
        + [
            dict(cyl=[3.0, 12], at=[0, 48.6, -2.5], cut=True),
            dict(rz=[[0, 3.6], [1.5, 3.6], [2.2, 4.6], [0, 4.6]], at=[0, 48.6, 0], cut=True),
        ]
        + [dict(xy=slot(x, 50.0, 62.5, 1.5), h=9, at=[0, 0, -3], cut=True) for x in (-6.15, 6.15)]
        + [dict(xy=slot(x, 50.0, 62.5, 2.6), h=6, at=[0, 0, 1.35], cut=True) for x in (-6.15, 6.15)]
        + [
            dict(
                rz=[[4.3, 0], [5.9, 0], [5.9, 1.6], [4.3, 1.6], [4.3, 0]],
                at=[0, 14.6, -3.2],
                axis=[0, 1, 0],
                within=dict(box=[14.4, 6, 14], at=[0, 16, -9.2]),
            ),
            dict(cyl=[8.4, 8.0], at=[0, 14.4, -3.0], axis=[0, 1, 0], colour="#0a0a0b"),
            dict(
                pts=BLADE,
                d=6,
                at=[0, 41.0, 0],
                within=dict(
                    xy=[
                        [6.8, 42.6],
                        [9.0, 42.3],
                        [16.0, 41.9],
                        [28.4, 41.6],
                        [28.4, 40.3],
                        [16.0, 40.1],
                        [9.0, 39.7],
                        [6.8, 39.4],
                    ],
                    h=14,
                    at=[0, 0, -2],
                ),
                round=0.2,
            ),
        ],
        c="photo",
        src="AB7+AB8",
        tol=0.3,
    ),
    look=dict(type="headshell"),
    material="die-cast aluminium",
    colour="#1a1b1d",
    finish="satin black; the cut edges of holes and slots catch a thin light line",
    detail=[
        "A flat plate with a narrow rear part, three round holes one behind the other and a small threaded hole; in front it widens with two rounded shoulders and folds down by 9.5 degrees.",
        "At both sides of the rear part a thin wall goes down in a soft curve and ends in a hook just before the lock nut.",
        "Two screw slots with a wider seat for the heads.",
        "The finger lift is a thin blade standing on edge: it rises to the right, 4 mm high at the root, and turns down at its tip.",
        "The front edge carries a maker logo: leave it blank.",
    ],
    refs=[
        ("AB7", "plate, holes, slots and lift from above"),
        ("AB8", "side wall, hook, fold and lift from low in front"),
        ("AB2", "the same from the right"),
        ("FR", "from the front"),
        ("TP", "from above"),
    ],
    build=[
        "Rear part: side outline pulled 14.4 mm wide, hollow below.",
        "Front plate: folded side outline inside the plan.",
        "Cut holes and slots, chamfer them.",
        "Blade of the lift from its front outline and its plan.",
    ],
    unknown=["inside of the side walls and the locking pin"],
)
P.part(
    "shell_screw",
    "Cartridge screw with nut",
    "screw",
    dict(
        dia=ab8(4.2),
        h=ab8(
            10.2,
            "from the thread end at 26.7 to the head at 36.9 above the top face; corrected after the overlay of the build",
            0.8,
        ),
    ),
    dims=dict(head_h=ab8(1.8, tol=0.3), thread_dia=ab8(3.0, "M2.5 or M3", 0.3), nut_dia=ab8(5.0), slot_w=ab8(0.7, tol=0.2)),
    profile=dict(
        kind="solids",
        base="lower end of the thread",
        solids=[
            dict(cyl=[2.7, 9.0], bevel=0.2),
            dict(cyl=[4.2, 1.8], at=[0, 0, 8.4], bevel=0.3),
            dict(box=[6, 0.7, 1], at=[0, 0, 9.4], cut=True),
            dict(rz=[[0, 1.2], [2.1, 1.2], [2.5, 1.6], [2.5, 2.8], [2.1, 3.2], [0, 3.2]]),
        ],
        c="photo",
        src="AB7+AB8",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#d2d2d4",
    finish="bright",
    refs=[("AB7", "slotted head in its slot"), ("AB8", "thread and nut below")],
    build=["Cylinder head with a slot, thread and nut below."],
)
P.part(
    "cartridge",
    "Cartridge body",
    "other",
    dict(
        w=ph(17.0, "over the two ears", 1.0, "AB8"),
        d=ab8(17.0, tol=0.4),
        h=ab8(15.6, "from the lower edge at 18.5 to the shell", 0.8),
    ),
    dims=dict(
        body_w=est(7.0, "one side is seen 3.3 from the middle, the other is hidden", 1.2), ear_h=ab8(1.9, tol=0.4), pin_count=4
    ),
    profile=dict(
        kind="solids",
        base="tip of the needle, 16.4 above the top face; the point is the middle between the two screws",
        solids=[
            dict(
                pts=[[-14.2, 12.0], [-13.95, 5.8], [-11.2, 5.0], [-1.7, 2.1], [-0.4, 7.4], [1.4, 7.8], [-3.0, 10.9]],
                d=7.0,
                turn=90,
                round=0.3,
            ),
            dict(pts=[[-11.6, 10.4], [1.4, 7.4], [7.0, 13.8], [7.0, 16.4], [-11.6, 17.5]], d=5.2, turn=90),
            dict(pts=[[-7.6, 13.4], [1.8, 13.4], [1.8, 16.8], [-7.6, 17.7]], d=17.0, turn=90, round=0.4),
        ]
        + [
            dict(cyl=[1.2, 2.4], at=[a, -14.0, b], axis=[0, -1, 0], colour="#c9a24a", metal=True)
            for a in (-1.7, 1.7)
            for b in (7.0, 9.9)
        ],
        c="photo",
        src="AB7+AB8",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#161618",
    finish="satin black, light maker sign on its side: leave it blank",
    detail=[
        "A slim black body that hangs from a thin plate with two ears; toward the front it hands over to the stylus along a slanted line.",
        "Four pins at the rear.",
    ],
    refs=[("AB8", "side of the body and the plate with its ears"), ("AB7", "rear with four clips"), ("AB2", "from the right")],
    build=[
        "Body from its side outline, 7 mm wide.",
        "Narrow web and a plate with two ears under the shell.",
        "Four pins at the rear.",
    ],
    unknown=["true width"],
)
P.part(
    "stylus",
    "Stylus",
    "other",
    dict(
        w=est(7.0, "as the body", 1.2),
        d=ab8(12.1, tol=0.4),
        h=ab8(7.4, "from the needle to the upper end of the split line", 0.4),
    ),
    dims=dict(
        fork_gap_w=ab8(1.9, "round notch in the tip", 0.5),
        tip_w=ab8(4.6, "it narrows toward the tip", 0.6),
        needle_v=ab8(8.7, "in front of the screws", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="tip of the needle; the point is the middle between the two screws",
        solids=[
            dict(
                pts=[[-1.6, 2.1], [0.7, 1.3], [10.4, 1.1], [9.9, 2.5], [-0.3, 7.4]],
                d=7.0,
                turn=90,
                within=dict(xy=[[-3.5, -3], [3.5, -3], [3.5, 0.5], [2.3, 10.8], [-2.3, 10.8], [-3.5, 0.5]], h=12, at=[0, 0, -1]),
            ),
            dict(cyl=[1.9, 9], at=[0, 8.3, 0], cut=True),
            dict(box=[1.9, 4.0, 9], at=[0, 10.3, 0], cut=True),
            dict(path=[[0, 3.0, 2.6], [0, 9.3, 0.75]], dia=0.5, colour="#c8c8ca", metal=True),
            dict(rz=[[0, 0], [0.35, 0.8], [0, 0.8]], at=[0, 8.7, 0], colour="#2d59b8"),
        ],
        c="photo",
        src="AB7+AB8",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#161618",
    finish="satin black, fine metal needle holder with a blue tip; a white maker sign on its sloping top: leave it blank",
    refs=[("AB8", "wedge that narrows to a tip with a small round notch, needle below it"), ("AB7", "from above")],
    build=["Wedge from its side outline, notch in front, fine needle holder in it."],
    unknown=["needle and its holder"],
)
WIRE = lambda x, zz, out: [
    [x, -19.0, zz + 0.3],
    [x + out * 0.5, -21.5, zz + 1.2],
    [x + out, -23.5, zz + 3.0],
    [x + out, -26.0, 13.0],
    [x * 0.8 + out * 0.4, -31.0, 16.0],
    [x * 0.5, -37.0, 17.5],
]
P.part(
    "lead_wires",
    "Four lead wires with clips",
    "cable",
    dict(dia=ph(1.1, "red and white wire", 0.3, "AB8"), h=ph(10.5, "from the lower clips up into the shell", 1.5, "AB8")),
    dims=dict(clip_len=est(5.0, "usual clip", 1), clip_dia=ph(1.8, tol=0.4, src="AB8")),
    profile=dict(
        kind="solids",
        base="as the cartridge",
        solids=[
            q
            for a, b, c, o in (
                (1.7, 9.9, "#e8e8e8", 2.4),
                (1.7, 7.0, "#c0252b", 3.0),
                (-1.7, 9.9, "#2b8a3e", 0.6),
                (-1.7, 7.0, "#2356a8", 0.2),
            )
            for q in (
                dict(path=[[a, -14.4, b], [a, -19.2, b + 0.3]], dia=1.8, colour="#c9a24a", metal=True),
                dict(path=WIRE(a, b, o), dia=1.1, colour=c),
            )
        ],
        c="est",
        src="AB8+BA",
        tol=1.5,
    ),
    look=dict(type="cable"),
    material="wire, gilt clips",
    colour="#c0252b",
    finish="red, white, green and blue",
    detail=[
        "The manual gives: white left +, blue left -, red right +, green right -.",
        "The wires make a small loop out to the right before they go up into the shell.",
    ],
    refs=[("AB8", "red and white loop"), ("BA", "green, white and red seen from behind"), ("MSPEC", "colours")],
    build=["Four clips on the pins.", "Four thin wires from the clips into the shell."],
    unknown=["exact run of each wire"],
)

# ---- dust cover (supplied; off in most pictures) -------------------------------------------------------------------------
lid = lambda v, how="cover fitted to 14 marks through the solved camera of the open picture", tol=2.0: photo(v, "AB6", how, tol)
P.part(
    "dust_cover",
    "Dust cover",
    "other",
    dict(w=lid(437.9), d=lid(343.5), h=lid(65.6)),
    dims=dict(
        top_inset=lid(4.8, "the walls lean in toward the top", 1.0),
        wall=est(3.0, "usual acrylic", 0.8),
        closed_rim_above_face=est(4.7, "rests on its front pads as on the sister unit", 2),
        open_angle_deg=lid(53.0, tol=1.5),
        open_rear_rim_y=lid(-10.0),
        open_rear_rim_above_face=lid(6.8),
    ),
    profile=dict(
        kind="solids",
        base="its rim, closed",
        solids=[
            dict(inset=[[0, 0], [0.4, 6.0], [4.4, 63.6], [6.6, 65.6]], w=437.9, d=343.5, r=6),
            dict(inset=[[3.0, -1], [3.4, 6], [7.3, 62.6]], w=437.9, d=343.5, r=3, cut=True),
        ],
        c="photo",
        src="AB6",
        tol=2,
    ),
    look=dict(type="other"),
    material="clear acrylic",
    colour="#a9b4c4",
    finish="clear, a touch of blue at the edges",
    detail=[
        "A clear box; two moulded pockets at the rear take the hinges, two black pads sit at the front corners.",
        "A small black plate with the maker logo sits inside the front wall: leave it blank.",
    ],
    motion=dict(kind="swing", axis="x", range_deg=lid(53.0, "the angle of the picture", 5)),
    refs=[
        ("AB6", "open, from the front right"),
        ("MPARTS", "dust cover and hinges in the box"),
        ("PAGE", "supplied with the unit"),
    ],
    build=["Hollow box, 3 mm walls that lean in.", "Leave it off for the normal view; placed closed here."],
    unknown=["exact size: no drawing shows it"],
)
P.part(
    "cover_hinge",
    "Hinge of the dust cover",
    "hinge",
    dict(
        w=est(46.0, "fits the holder, 47.5 inside", 3),
        d=est(24.0, "seen only through the cover", 6),
        h=est(44.0, "arm down into the holder", 8),
    ),
    dims=dict(centre_x=lid(85.0, "both centres 140 from the middle", 3)),
    profile=dict(
        kind="solids",
        base="hinge axis",
        solids=[
            dict(cyl=[14.0, 26], at=[-13, 0, 0], axis=[1, 0, 0]),
            dict(box=[45.0, 3.0, 34.0], at=[0, 5.0, -38.0]),
            dict(box=[24.0, 9.0, 8.0], at=[0, 1.5, -7.0]),
            dict(box=[46.0, 16.0, 3.0], r=1, at=[0, 14.0, 6.0]),
            dict(box=[24.0, 10.0, 4.0], at=[0, 6.0, 4.0]),
        ],
        c="est",
        src="AB6",
        tol=5,
    ),
    look=dict(type="hinge"),
    material="plastic",
    colour="#0f0f10",
    finish="satin black",
    refs=[("AB6", "both hinges"), ("BA", "the holders they go into")],
    build=["Round barrel with an arm down into the holder and a plate into the cover."],
    unknown=["hidden parts"],
)
P.part(
    "cover_pad",
    "Pad of the dust cover",
    "foot",
    dict(
        w=lid(6.0, "black pad at a front corner", 2),
        d=lid(8.0, "black pad at a front corner", 2),
        h=est(7.0, "it stands below the rim", 2),
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    refs=[("AB6", "at both front corners"), ("PAGE", "supplied cover")],
    build=["Small pad below the rim."],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
MX, MY = 225.0, 176.0
P.place("case", "body", MX, MY, mr(66.88))
P.place("top_cover", "cover", MX, MY, mr(76.92))
P.place("lower_chassis", "lower", MX, MY, mr(24.95), parent="body")
P.place("tray", "lower.tray", mr(260.37), est(155.0, "rear edge at 50, front not visible", 30), mr(13.47), parent="lower")
for n, a in (("l", 139.2), ("m", 225.0), ("r", 310.8)):
    P.place(
        "tray_pad",
        f"lower.pad_{n}",
        mr(a),
        ph(50.0 + 9.5, "rear picture", 2.5, "BA"),
        ph(10.5, "rear picture", 1, "BA"),
        parent="lower.tray",
    )
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot_drum", f"foot_{n}.drum", a, b, mr(14.17), parent="lower")
    P.place("foot_neck", f"foot_{n}.neck", a, b, mr(12.18), parent=f"foot_{n}")
    P.place("foot", f"foot_{n}", a, b, mr(0.0), parent="lower")
for n, a in (("l", 85.26), ("r", 364.74)):
    P.place("hinge_holder", f"hinge_{n}", mr(a), mr(7.5), mr(52.65), face="rear", parent="lower")
    for i, (q, w) in enumerate(((-16.47, 50.40), (16.47, 50.40), (-16.47, 62.78), (16.47, 62.78))):
        P.place(
            "hinge_screw",
            f"hinge_{n}.screw_{i + 1}",
            mr(a + q),
            ph(3.0, "about 2.5 inside the rear plane", 0.7, "BA"),
            mr(w),
            face="rear",
            parent=f"hinge_{n}",
        )
P.place("cable_bay", "rear.cable_bay", mr(137.66), est(12.0, "behind the wall", 5), mr(44.9), parent="lower")
P.place("inlet_box", "rear.inlet_box", mr(102.2), est(79.0, "rear face at 57", 10), mr(8.78), parent="lower")
P.put("ac_inlet", "rear.ac_in", (mr(102.23), mr(18.4)), "rear", "Power inlet", face="rear", face_y=58.5, manual_ref="21")
P.place("audio_cable", "audio_cable", mr(137.66), est(0.0, "leaves the opening", 5), 0, parent="lower", shown=False)

# ---- placement: deck -----------------------------------------------------------------------------------------------------
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=z(H) + 1.0,
    rim=dict(
        bottom_r=166.0,
        bottom_h=1.0,
        lip_r=164.53,
        cone_bottom_h=3.05,
        cone_top_r=150.62,
        cone_top_h=10.6,
        chamfer_top_r=147.5,
        top_h=12.9,
    ),
    strobe=dict(
        rows=[
            dict(r_top_view=r, count=n, dot_mm=b, first_deg=a, reads=t)
            for (r, n, a, b, _), t in zip(ROWS, ("33 at 50 Hz", "45 at 50 Hz", "33 at 60 Hz", "45 at 60 Hz"))
        ],
        rise_mm=0.4,
        lit="red beside the power knob",
    ),
    slipmat=dict(dia=295.0, top_h=15.3, thickness=2.4, ring_r=136.8, ring_w=2.2, color="#18181a"),
    manual_ref="1",
)
P.place("slip_mat", "deck.slip_mat", CX, CY, H + 12.9, parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=z(H) + 15.3)
P.place("voltage_selector", "deck.voltage_selector", mt(92.72), mt(216.75), H, shown=False)
PWX, PWY = ph(27.9, "every picture; the drawing puts it at 26.4", 0.4), mt(280.1)
P.put(
    "power_sleeve",
    "deck.power",
    (PWX, PWY),
    "deck",
    "POWER knob",
    face_dia=23.6,
    cap_dia=24.8,
    legend="OFF to ON arc and POWER on the knob",
    manual_ref="4",
)
P.place("power_cap", "deck.power.cap", PWX, PWY, H, parent="deck.power")
P.put(
    "strobe_window",
    "deck.strobe_light",
    (PWX, PWY),
    "deck",
    "Strobe light",
    arc=dict(centre=[27.9, 280.1], r=15.0, from_deg=-61, to_deg=29.5),
    manual_ref="4",
)
P.place("start_frame", "deck.start_frame", mt(33.4), mt(324.1), H - 3.0)
P.put("start_cap", "deck.start_stop", (mt(33.4), mt(324.1)), "deck", "START/STOP", cap_text="START/STOP", manual_ref="5")
P.place("key_frame", "deck.key_frame", mt(84.4), mt(336.0), H - 3.0)
for n, a in ((33, 72.4), (45, 96.4)):
    P.put(
        "speed_key",
        f"deck.speed_{n}",
        (mt(a), mt(336.0)),
        "deck",
        f"Speed {n}",
        legend=str(n),
        light_color="#ff2436",
        group_label="78",
        manual_ref="6",
    )
P.place("light_pod", "deck.light_pod", mt(266.0), mt(334.0), H - 2.0)
P.put("stylus_light", "deck.stylus_light", (mt(259.0), mt(334.0)), "deck", "Stylus light", raised=True, h_up=28.6, manual_ref="7")
P.put("light_switch", "deck.stylus_light_switch", (mt(273.0), mt(334.0)), "deck", "Stylus light switch", manual_ref="7")
for i, name, a, b, t, ref in (
    ("reverse", "REVERSE", 369.5, 336.0, "REVERSE", "8"),
    ("pitch_range", "Pitch range 8 % or 16 %", 392.5, 336.0, "8% / 16%", "9"),
    ("reset", "Quartz lock (RESET)", 376.9, 253.0, "RESET", "10"),
):
    P.place("small_frame", f"pitch.{i}_frame", mt(a), mt(b), H - 3.0)
    P.put("small_key", f"pitch.{i}", (mt(a), mt(b)), "pitch", name, legend=t, manual_ref=ref)
for i, name, a, b, q in (
    ("reverse_light", "Light of REVERSE", 369.5, 327.0, "led_red"),
    ("range_light", "Light of the pitch range", 392.5, 327.0, "led_red"),
    ("zero_light", "Zero and quartz light", 395.5, 253.0, "led_green"),
):
    P.put(
        q, f"pitch.{i}", (mt(a), mt(b)), "pitch", name, z_base=z(H) - 0.5, light_color="#ff2020" if q == "led_red" else "#8dff1e"
    )
P.put(
    "pitch_cap",
    "pitch.fader",
    (mt(412.75), mt(253.0)),
    "pitch",
    "Pitch slider",
    slot=dict(x=415.5, y0=198.0, y1=308.0, w=2.5),
    travel_mm=100.0,
    range="+-8 % or +-16 %",
    orientation="vertical",
    z_base=z(H) + 0.9,
    manual_ref="11",
)

# ---- placement: tonearm --------------------------------------------------------------------------------------------------
UP = 81.93
LOW = -7.77  # LOW: from the heights of the sister unit to those of this one
on = lambda q, i, x, y, zz, **k: P.place(q, i, same(round(x, 3)), same(round(y, 3)), same(round(zz, 2)), **k)
on("scale_plate", "tonearm.base_plate", PX, PY, UP)
on("height_ring", "tonearm.height_ring.ring", PX, PY, UP + 0.6)
on("arm_base", "tonearm.base", PX, PY, 100.0 + LOW, parent="tonearm.height_ring.ring")
on("turret", "tonearm.turret", PX, PY, 101.54 + LOW, parent="tonearm.base")
on("antiskate_housing", "tonearm.anti_skating.housing", 417.92, 101.16, 101.5 + LOW, parent="tonearm.base")
on("antiskate_dial", "tonearm.anti_skating.dial", 417.92, 101.16, 109.7 + LOW, parent="tonearm.anti_skating.housing")
on("arm_bracket", "tonearm.bracket", PX, PY, 101.5 + LOW, rot=round(YAW, 2), parent="tonearm.turret")
on("gimbal", "tonearm.gimbal", PX, PY, 112.0 + LOW, rot=round(YAW, 2), parent="tonearm.bracket")
on("pivot_screw", "tonearm.pivot_screw_top", PX, PY, 143.04 + LOW, rot=30, parent="tonearm.bracket", face="top")
AX = 123.73 + LOW
on(
    "pivot_screw",
    "tonearm.pivot_screw_side",
    float(PX) + 17.6 * U[0],
    float(PY) + 17.6 * U[1],
    AX,
    axis=U,
    rot=40,
    parent="tonearm.gimbal",
)
x, y = arm(-21.07, -0.19)
on("arm_body", "tonearm.body", x, y, AX, axis=V, parent="tonearm.gimbal")
on("arm_tube", "tonearm.tube", PX, PY, AX, parent="tonearm.body")
on("rear_shaft", "tonearm.rear_shaft", x, y, AX, axis=[-q for q in V], parent="tonearm.body")
x, y = arm(-28.67, -0.19)
on("pressure_ring", "tonearm.pressure_ring", x, y, AX, axis=[-q for q in V], parent="tonearm.counterweight")
x, y = arm(-38.12, -0.19)
on("counterweight", "tonearm.counterweight", x, y, AX, axis=[-q for q in V], parent="tonearm.rear_shaft")
x, y = arm(-48.67, -0.19)
on("weight_band", "tonearm.weight_band", x, y, AX, axis=[-q for q in V], parent="tonearm.counterweight")
on("locking_nut", "tonearm.locking_nut.nut", *END, AX, axis=HS, parent="tonearm.tube")
on("headshell", "tonearm.headshell.shell", *hs(-0.35, 0), UP + 33.9, rot=round(SHELL, 2), parent="tonearm.locking_nut.nut")
for n, u in (("l", -6.5), ("r", 5.8)):
    on(
        "shell_screw",
        f"tonearm.shell_screw_{n}",
        *hs(u, 55.6),
        UP + 26.7,
        rot=round(SHELL + (35 if n == "l" else -20), 1),
        parent="tonearm.headshell.shell",
        face="top",
    )
for q in ("cartridge", "stylus", "lead_wires"):
    on(
        q,
        f"tonearm.{q}",
        *hs(-0.35, 55.6),
        UP + 16.4,
        rot=round(SHELL, 2),
        parent="tonearm.headshell.shell" if q == "cartridge" else "tonearm.cartridge",
    )
on("rest_housing", "tonearm.rest_housing", 378.0, 111.0, 100.09 + LOW, parent="tonearm.base")
on("rest_post", "tonearm.rest_post", 377.7, 144.4, 107.69 + LOW, parent="tonearm.rest_housing")
on("arm_rest", "tonearm.arm_rest.rest", 377.0, 144.6, 111.0 + LOW, rot=-8.5, parent="tonearm.rest_housing")
on("arm_clamp", "tonearm.arm_clamp.strap", 374.82, 140.5, AX, rot=-8.5, parent="tonearm.arm_rest.rest")
on("lifter_bar", "tonearm.arm_lifter.bar", PX, PY, 107.7 + LOW, parent="tonearm.base")
on("lift_carrier", "tonearm.arm_lifter.carrier", PX, PY, 101.54 + LOW, parent="tonearm.base")
on("lifter_block", "tonearm.arm_lifter.block", 378.1, 124.8, 107.7 + LOW, parent="tonearm.rest_housing")
on("lifter_screw", "tonearm.lifter_screw", 378.1, 124.8, 108.8 + LOW, parent="tonearm.arm_lifter.block", face="top")
on("lifter_lever", "tonearm.lifter_lever.lever", 395.92, 120.08, 101.54 + LOW, parent="tonearm.base")
on("base_cover", "tonearm.base_cover", PX, PY, 101.54 + LOW, parent="tonearm.base")

# ---- tonearm as the studio reads it --------------------------------------------------------------------------------------
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="PLX+FR+PP", **k)
path = [[round(a + float(PX), 1), round(b + float(PY), 1)] for a, b, _ in TUBE]
G(
    "tonearm.arm",
    "Tone arm (S-shaped, static balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.base_plate",
        "tonearm.base",
        "tonearm.turret",
        "tonearm.bracket",
        "tonearm.gimbal",
        "tonearm.body",
        "tonearm.tube",
        "tonearm.rear_shaft",
    ],
    dia=115.0,
    h=54.0,
    tonearm=dict(
        kind="S-shaped, gimbal bearing, static balance, detachable headshell",
        pivot=dict(x=377.92, y=95.0),
        rest_stylus=dict(x=round(hs(-0.35, 64.3)[0], 1), y=round(hs(-0.35, 64.3)[1], 1)),
        headshell_axis_deg=-31.71,
        arm_axis_h_mm=34.03,
        top_h_mm=54.0,
        tube_dia_mm=9.2,
        tube_path_rest_xy=dict(points=[[377.9, 95.0]] + path),
        rear_stub=dict(dir_xy=[0.0821, -0.9966], length_mm=63.8, dia_mm=8.8),
        counterweight=dict(
            centre_behind_pivot_mm=47.9,
            dia_mm=30.2,
            length_mm=19.55,
            end_cap=dict(dish_dia=22.4, hole_dia=10.05),
            pressure_ring=dict(dia_mm=30.9, len_mm=9.0, scale="0 to 3.5 g"),
        ),
        gimbal_yoke=dict(
            len_mm=41.8, w_mm=8.5, bottom_h_mm=11.8, yaw_deg=round(YAW, 1), top_h_mm=53.4, centre_offset_xy=[-14.4, -6.7]
        ),
        turret=dict(dia_mm=37.2, h_mm=20.9),
        base_well=dict(dia_mm=115.0, depth_mm=0, rings_dia_mm=[115.0, 87.0, 79.0, 37.2, 30.0]),
        height_ring=dict(dia_mm=87.0, h_mm=10.2, range_mm=6),
        headshell=dict(
            root_xy=[369.2, 265.1],
            plate_len_mm=52.0,
            plate_w_mm=19.8,
            plate_t_mm=4.4,
            nut_dia_mm=13.0,
            nut_len_mm=14.4,
            finger_lift_len_mm=21,
            color="#1a1b1d",
        ),
        arm_rest=dict(x=377.0, y=144.6, h_mm=47.3),
        arm_lift=dict(x=355.0, y=118.1, dia_mm=5.3, h_mm=25.0),
    ),
)
wx, wy = arm(-47.9)
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    (same(round(wx, 1)), same(round(wy, 1))),
    ["tonearm.counterweight", "tonearm.weight_band"],
    dia=30.2,
    h=49.1,
    part_of="tonearm.arm",
)
wx, wy = arm(-34.9)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    (same(round(wx, 1)), same(round(wy, 1))),
    ["tonearm.pressure_ring"],
    dia=30.9,
    h=49.5,
    part_of="tonearm.arm",
)
wx, wy = hs(0, 42.0)
G(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    (same(round(wx, 1)), same(round(wy, 1))),
    [
        "tonearm.headshell.shell",
        "tonearm.shell_screw_l",
        "tonearm.shell_screw_r",
        "tonearm.cartridge",
        "tonearm.stylus",
        "tonearm.lead_wires",
    ],
    w=19.8,
    d=52.0,
    h=38.3,
    rotation_deg=-31.71,
    part_of="tonearm.arm",
)
wx, wy = hs(0, 6.8)
G(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    (same(round(wx, 1)), same(round(wy, 1))),
    ["tonearm.locking_nut.nut"],
    dia=14.0,
    h=41.0,
    part_of="tonearm.arm",
)
G("tonearm.height_ring", "Arm height ring", "arm_height_ring", (PX, PY), ["tonearm.height_ring.ring"], dia=87.0, h=10.2)
G(
    "tonearm.anti_skating",
    "ANTI-SKATING dial",
    "tonearm_dial",
    (mt(417.92), mt(101.16)),
    ["tonearm.anti_skating.dial", "tonearm.anti_skating.housing"],
    dia=19.0,
    h=24.9,
    base_z=20.0,
    legend="ANTI-SKATING, 0 to 7",
)
G(
    "tonearm.lifter_lever",
    "Lifter lever",
    "cue_lever",
    (mt(395.92), mt(120.08)),
    ["tonearm.lifter_lever.lever", "tonearm.base_cover"],
    tip=dict(x=412.0, y=133.0),
    w=20.0,
    d=16.0,
    h=37.4,
)
G(
    "tonearm.arm_lifter",
    "Arm lifter",
    "arm_lift",
    (same(355.0), same(118.1)),
    ["tonearm.arm_lifter.bar", "tonearm.arm_lifter.carrier", "tonearm.lifter_screw"],
    dia=5.3,
    h=25.0,
    curve_r_mm=38.0,
)
G(
    "tonearm.arm_rest",
    "Arm rest",
    "arm_rest",
    (same(379.0), same(145.0)),
    ["tonearm.arm_rest.rest", "tonearm.rest_housing", "tonearm.rest_post"],
    dia=9.0,
    h=47.3,
)
G(
    "tonearm.arm_clamper",
    "Arm clamp",
    "arm_clamp",
    (same(374.7), same(140.3)),
    ["tonearm.arm_clamp.strap"],
    w=17.0,
    d=3.2,
    h=41.0,
    part_of="tonearm.arm_rest",
)

# ---- dust cover, closed --------------------------------------------------------------------------------------------------
P.place("dust_cover", "dust_cover", MX, est(176.0, "centred on the case when closed", 3), H + 4.7, shown=False)
for n, a in (("l", 85.26), ("r", 364.74)):
    P.place(
        "cover_hinge",
        f"dust_cover.hinge_{n}",
        mr(a),
        est(-4.0, "seen only through the cover", 5),
        est(82.0, "seen only through the cover", 6),
        parent="dust_cover",
        shown=False,
    )
for n, a in (("l", 12.0), ("r", 438.0)):
    P.place("cover_pad", f"dust_cover.pad_{n}", lid(a, tol=3), lid(338.0, tol=4), H, parent="dust_cover", shown=False)

# ---- printing ------------------------------------------------------------------------------------------------------------
WHITE = "#e6e6e6"
BLACK = "#141414"


def say(t, x0, y0, x1, y1, src="MTOP", **k):
    P.print("printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(y1 - y0, 2), color=k.pop("color", WHITE), **k)


for hz, dy in (("50Hz", 0.0), ("60Hz", 7.0)):
    say(hz, 38.4, 293.7 + dy, 44.0, 295.5 + dy)
    say("33", 51.3, 291.97 + dy, 53.9, 293.67 + dy)
    say("45", 51.3, 295.47 + dy, 53.9, 297.17 + dy)
    P.print("printed_dots", [48.5, 292.2 + dy, 49.8, 293.5 + dy], "MTOP", points=[[49.18, 292.82 + dy]], dot_mm=1.17, color=WHITE)
    P.print("printed_dots", [48.1, 295.3 + dy, 50.3, 297.4 + dy], "MTOP", points=[[49.18, 296.32 + dy]], dot_mm=2.04, color=WHITE)
    P.print(
        "printed_line",
        [44.67, 292.6 + dy, 47.83, 296.6 + dy],
        "MTOP",
        points=[[47.83, 292.82 + dy], [44.9, 292.82 + dy], [44.9, 296.32 + dy], [47.83, 296.32 + dy]],
        line_mm=0.35,
        color=WHITE,
    )
say("SPEED", 80.0, 323.4, 88.7, 325.5)
say("78", 82.7, 326.75, 86.1, 329.07)
for a, b in ((71.57, 81.48), (97.22, 87.32)):
    P.print(
        "printed_line",
        [min(a, b), 327.74, max(a, b), 329.59],
        "MTOP",
        points=[[a, 329.59], [a, 327.91], [b, 327.91]],
        line_mm=0.35,
        color=WHITE,
    )
P.brand([286.0, 331.0, 322.0, 336.7], "MTOP", "maker logo")
say("RP", 323.2, 331.5, 330.4, 336.1, note="model name, bold")
say("4000MK2", 331.0, 331.5, 355.0, 336.1, note="model name, light")
say("Professional High Torque Turntable System", 286.75, 337.70, 349.8, 340.30)
for k in range(9):
    y = 203.0 + 12.5 * k
    if k != 4:
        P.print(
            "printed_line",
            [404.5, round(y - 0.3, 2), 410.56, round(y + 0.3, 2)],
            "MTOP",
            points=[[404.5, y], [410.56, y]],
            line_mm=0.6,
            color=WHITE,
        )
        say(("-8", "6", "4", "2", "", "2", "4", "6", "+8")[k], 400.9 if k in (0, 8) else 402.1, y - 1.0, 403.6, y + 1.0)
    if k < 8 and k not in (3, 4):
        P.print(
            "printed_line",
            [405.7, round(y + 6.1, 2), 410.56, round(y + 6.4, 2)],
            "MTOP",
            points=[[405.7, y + 6.25], [410.56, y + 6.25]],
            line_mm=0.3,
            color=WHITE,
        )
# on the keys, the knob and the mat: level = height above the top face
say("START/STOP", 23.8, 322.9, 43.0, 325.3, level=2.8, color=BLACK)
say("33", 63.6, 334.6, 67.0, 336.9, "TP", level=1.65, color=BLACK)
say("45", 88.1, 334.6, 91.5, 336.9, "TP", level=1.65, color=BLACK)
say("REVERSE", 364.2, 335.15, 374.8, 336.85, level=1.9, color=BLACK)
say("8% / 16%", 387.3, 335.12, 397.7, 336.9, level=1.9, color=BLACK)
say("RESET", 373.23, 252.16, 380.57, 253.84, level=1.9, color=BLACK)
GREY = "#c4c4c6"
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
PW = (27.9, 280.1)
turned_text("OFF", 9.4, -39, -5, 2.3, 21.75, PW, "TP")
turned_text("ON", 9.4, 95, 123, 2.3, 21.75, PW, "TP")
turned_text("POWER", 11.4, 256, 196, 2.3, 21.75, PW, "TP", reads="from outside")
P.print(
    "printed_line",
    [28.5, 269.7, 38.9, 279.7],
    "TP",
    points=[
        [round(27.9 + 10.6 * math.sin(math.radians(a)), 2), round(280.1 - 10.6 * math.cos(math.radians(a)), 2)]
        for a in range(3, 88, 6)
    ],
    line_mm=0.35,
    level=21.75,
    color=GREY,
    note="arc with an arrow head at each end, from OFF to ON",
)
P.print(
    "printed_arc",
    [41.1, 37.1, 316.9, 312.9],
    "MTOP",
    centre=[179.0, 175.0],
    r_outer=137.9,
    arcs=[dict(a0=0, a1=360, w0=2.2, w1=2.2)],
    level=15.35,
    color="#d9d9da",
    note="ring on the slip mat",
)
P.brand([204.23, 166.9, 306.55, 183.1], "MTOP", "maker logo on the slip mat", level=15.35)
rad = lambda r, a, c: [round(c[0] + r * math.sin(math.radians(a)), 2), round(c[1] - r * math.cos(math.radians(a)), 2)]
AK = (417.92, 101.16)
LV = 24.9
turned_text("ANTI-SKATING", 6.55, -62, 62, 1.7, LV, AK, "TP")
P.print("printed_dots", [410.1, 100.6, 411.2, 101.7], "TP", points=[rad(7.3, 270, AK)], dot_mm=0.85, level=LV, color=GREY)
for k in range(4, 29):
    a = 270 - 6.43 * k
    b, e = rad(6.25 if k % 4 == 0 else 7.0, a, AK), rad(8.1, a, AK)
    P.print(
        "printed_line",
        [min(b[0], e[0]), min(b[1], e[1]), max(b[0], e[0]) + 0.1, max(b[1], e[1]) + 0.1],
        "TP",
        points=[b, e],
        line_mm=0.25,
        level=LV,
        color=GREY,
    )
for k in range(8):
    turned_text(
        str(k), 5.3, round(270 - 25.7 * k + 6, 1), round(270 - 25.7 * k - 6, 1), 1.5, LV, AK, "TP", reads="upright at 270"
    )

# ---- pictures and cameras ------------------------------------------------------------------------------------------------
for k, n in (
    ("FR", None),
    ("PP", None),
    ("AB2", None),
    ("BA", "rear picture; its own lens bends straight lines a little (k -0.022), so edges near the border are off by up to 5 px"),
    ("AB6", "the dust cover is open here"),
    ("AB7", "the arm lies 2 degrees further to the right here"),
    ("AB8", "the arm lies 2 degrees further to the right here"),
):
    P.camera_file(k, f"work/pc-{k.lower()}.json", k, n)
P.flat_file(
    "TP",
    "work/flat.json",
    "Pieces flat on the plate lie within .5 mm. The high ones (knob, spindle, arm, weight) look moved because the picture is taken from a finite distance; their places were checked in the solved angled pictures instead.",
)
P.gaps = [
    "The published height of 144 mm fits neither the closed cover (about 152 mm: cover measured in one picture) nor the arm at its lowest (136 mm) or highest (about 142.5 mm).",
    "Underside: one photo shows only the rating label, a round recess and a stud. The plan of the tray, screws and vents and the place of the label are not known. The photo of the label says: name RP4000MK2, AC IN 115/230 V, 60/50 Hz, 12 W.",
    "No straight side view exists in the manual or in a picture. The left, right and front walls follow the rear drawing and two angled pictures; their lower edge comes out 1 to 3 mm rounder in the pictures.",
    "The arm, its base, weight and rest were not drawn from the side by this maker. Their shapes come from the sister unit and were laid over four pictures of this one (0.2 to 1 mm).",
    "The width of the cartridge and the run of its wires are estimates.",
    "The dust cover has no drawing: fitted on one solved picture (+-2 mm); its hinges are seen only through the cover.",
    "Depth of the key frames, of the cable opening and length of the cables are estimates. Whether the RCA cable is fixed or plugged in behind the opening is not shown.",
    "The motor plate under the platter is seen in one photo only and is not measured; it is hidden in use.",
    "No inside picture of this model was found (web searches for a service manual and for a teardown): only the photo with the platter taken off, and a repair guide for the older RP-4000 M3D at ifixit.com (guide 120346), which is another model.",
    "Several shops with more photos refuse downloads (listed in images.json); three videos were not opened.",
]
P.brief = dict(
    summary="Direct drive turntable in matt black with silver keys: square START/STOP key, speed keys with red windows, silver pitch slider, S-shaped tonearm with a black headshell, a red strobe lamp beside the power knob and a hinged clear cover.",
    start_from="The PLX-500 packet: same platter with four rows of strobe dots, same tonearm, weight, rest and lifter (here 2.7 mm lower), same power knob and slider cap. Case, feet, rear wall, keys, stylus light and headshell are different. The studio factory builds this packet with its general tonearm; its shapes are chosen by device id in turntable_io.py, arms.py and io_housing.py, so add this id there.",
    new_shapes=[
        "Case from three layers: 5 mm top plate, upright band, grained tub that leans in and ends in a wide rounded edge.",
        "Feet: fixed black drum, narrow neck, flat black disc.",
        "Rear: two hinge holders with black slots and four screws each, dark cable opening with rounded lower corners, power inlet in a box of its own below.",
        "Keys: silver blocks in low black frames.",
        "Headshell with three round holes, two slots, folded front and a blade-shaped finger lift; slim black cartridge.",
        "Plain silver stylus light with a silver switch in one pill-shaped plate.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above; with REVERSE it turns backwards and the light flashes.",
    "Both speed keys together give 78.",
    "The pitch range light is steady at 8 % and flashes at 16 %; RESET holds the exact speed and lights the green bar.",
    "The stylus light is pressed down to switch it off and pops up with the switch beside it.",
    "Turning the height ring lifts base, arm and weight together.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
