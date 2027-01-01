"""Stanton SCS.3d DaScratch packet. Run: /home/user/envs/measure/bin/python tools/packet.py
Frame: x from the left end wall, y from the rear wall toward the player, z above the desk.
No drawing with sizes exists. Two studio pictures (TOP, ANGLE) were solved together on about 3,000 printed dots and 24 letters and
windows; the scale is set by the published 120 x 216.5 mm. Outlines of the case were checked on the straight picture of the sister SCS.3m.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "stanton-scs-3d-dascratch"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- 1. sources --------------------------------------------------------------------------------------------------------------
S = P.source
S("TOP", "djresource_stanton-scs-3d.jpg", title="Studio picture from the front and above, all lights on", tag="photo", tol=0.25)
S("ANGLE", "c4d004-stantonscs3d_angle.jpg", title="Studio picture from the front left, 2600 px", tag="photo", tol=0.25)
S(
    "TWO",
    "futurecdn_4b13f5ffeb49f067575a9ff437b2c934.jpg",
    title="Two docked units nearly straight on, lights off and on",
    tag="photo",
    tol=0.4,
)
S(
    "PAIR",
    "futurecdn_a794ed98a8970f334e7791fba8a751a2.jpg",
    title="Two units from the front, right side with the magnetic strip",
    tag="photo",
    tol=0.5,
)
S("RENDER", "pcdn_dascratch-1.jpg", title="Straight-on render, 500 px", tag="photo", tol=0.5)
S("FRONTLOW", "pcdn_dascratch.jpg", title="Front wall from slightly below, review photo", tag="photo", tol=0.6)
S("CORNER", "synthtopia_stanton-dascratch.jpg", title="Front left corner from close to the table", tag="photo", tol=0.8)
S("HALF", "pcdn_stanton_dascratch_1.jpg", title="Front half of the unit, review photo", tag="photo", tol=0.6)
S("DISC", "pcdn_stanton_dascratch_2.jpg", title="Disc from close up, review photo", tag="photo", tol=0.6)
S("BONEDO", "bonedo_ein_scs3d_controller_1_b_02.jpg", title="Whole unit lit, review photo, 3504 px", tag="photo", tol=0.5)
S("BPAIR", "googleapis_scs3d_im_doppelpack_2_a_01.jpg", title="Two docked units, review photo, 3648 px", tag="photo", tol=0.5)
S("BKEYS", "bonedo_Stanton_SCS3d_Buttons_DaScratch.jpg", title="Round button and mode keys close up", tag="photo", tol=0.6)
S("BOX", "googleapis_lieferumfang_a.jpg", title="Box contents")
S("ZVINYL", "googleapis_vinylmode.jpg", title="Touch zones in vinyl mode")
S("ZFX", "googleapis_fxmode_01.jpg", title="Touch zones in FX mode")
S(
    "M_TOP",
    "futurecdn_11504aff307cd869cff6def50324731c.jpg",
    title="Sister SCS.3m straight on, 6144 px: the same case",
    tag="photo",
    tol=0.2,
)
S("M_UNDER", "bonedo_Stanton_SCS3m_DaMix_Bodenplatte.jpg", title="Sister SCS.3m from below: the same case", tag="photo", tol=1.0)
S(
    "M_INSIDE",
    "bonedo_Stanton_SCS3m_DaMix_USB-Port.jpg",
    title="Sister SCS.3m, cable bay with the bottom plate off",
    tag="photo",
    tol=2.0,
)
S("M_END", "bonedo_Stanton_SCS3m_DaMix_Frontshots.jpg", title="Sister SCS.3m, whole unit with the left end", tag="photo", tol=1.0)
S("M_REAR", "Fronthub__USB-Sideports_.jpg", title="Sister SCS.3m, rear wall", tag="photo", tol=1.0)
S(
    "SPEC",
    url="https://www.ecoustics.com/products/stanton-dascratch-controller/",
    title="Press text with the maker's specification: 216.5 x 120 x 35.25 mm",
    kind="page",
)
S(
    "SPEC2",
    url="https://www.djresource.eu/Gearbase/gear/1872/Stanton-SCS-3D-DASCRATCH/",
    title="The same sizes, second page",
    kind="page",
)
S(
    "REVIEW_B",
    url="https://www.bonedo.de/artikel/stanton-scs-3d",
    title="Review: 21 x 12 cm, 1200 g, one USB socket under the bottom plate, no power socket",
    kind="page",
)
S(
    "REVIEW_M",
    url="https://www.musicradar.com/reviews/tech/stanton-dascratch-scs-3d-190510",
    title="Review: bottom plate held by two finger screws, magnetic sides",
    kind="page",
)
S(
    "VDJ",
    url="https://virtualdj.com/manuals/hardware/stanton/scs3d/controls.html",
    title="VirtualDJ guide: names of the controls and disc zones",
    kind="page",
)
S(
    "M_MANUAL",
    "744b5cd7-272c-4932-9a88-d64fa4ed54d3.pdf",
    page=60,
    title="SCS.3m user manual p.60: the same 216.5 x 120 x 35.25 mm",
)

ph = lambda v, s="TOP+ANGLE", how="", tol=0.3: photo(v, s, how, tol)

# ---- 2. body -----------------------------------------------------------------------------------------------------------------
W, D, TOTAL = pub(120.0, "SPEC"), pub(216.5, "SPEC"), pub(35.25, "SPEC")
CX, CY = 60.0, 128.9  # centre of the disc
H = ph(
    35.10,
    how="pocket edges and frame edge shift between the two cameras: gloss panel 1.9, metal frame 2.0 mm above the printed dots",
    tol=0.3,
)
FILM = ph(33.25, how="level of the printed dots: 2.0 mm under the frame", tol=0.3)
KEYFLOOR = ph(34.15, how="FX, LOOP, VINYL, EQ, TRIG, DECK triangulated 0.83 to 0.97 mm above the dots", tol=0.3)
CHAN = ph(33.05, how="openings round the four keys, 0.2 mm under the dots", tol=0.4)
ZF = ph(
    9.7,
    "TOP+ANGLE+FRONTLOW",
    "metal frame 25.5 mm high: 22.9 between its front edges plus the rounding, 26 on the ends; the sister packet has 26.05",
    0.8,
)
FOOT = ph(2.1, "FRONTLOW", "step from the bottom plate to the soles", 0.6)
fl = float
P.identity = dict(
    brand="Stanton",
    model="SCS.3d DaScratch",
    maker="Stanton Magnetics",
    category="controller",
    decks=1,
    mixer_channels=0,
    year_released=tp(2008, "SPEC"),
    status="discontinued",
    colours=["gunmetal and gloss black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(0.6, "the ends are flat and their corners are sharp seen from above", 0.4),
    published=dict(width_mm=W, depth_mm=D, height_mm=TOTAL, weight_kg=tp(1.2, "REVIEW_B")),
    feet=dict(
        count=4,
        shape="corner blocks 30 x 30.5 mm with a cut inner corner",
        centres_mm=[[19.8, 19.6], [100.2, 19.6], [19.8, 196.9], [100.2, 196.9]],
    ),
    engine=dict(
        body_color="#5f5c5a",
        face_color="#6b6866",
        top_color="#0b0b0d",
        legend_color="#4a7dff",
        top_roughness=0.12,
        top_metalness=0.0,
    ),
    magnetic_strip_beyond_right_wall_mm=ph(1.5, "TOP+PAIR", "outer edge of the strip against the end wall", 0.4),
    docked_pitch_mm=ph(120.0, "TWO", "from dot field to dot field of two joined units", 0.5),
)
P.materials = [
    dict(
        part="front shell, bars, end frames",
        material="painted metal look, gunmetal (reviews say metal chassis)",
        finish="fine satin metallic",
        color="#6b6866",
        src="FRONTLOW",
    ),
    dict(
        part="face panel",
        material="thick clear plastic, printed black from behind (est)",
        finish="high gloss",
        color="#0b0b0d",
        src="ANGLE",
    ),
    dict(part="touch films", material="plastic film with raised dots", finish="satin", color="#17171a", src="DISC"),
    dict(part="bottom plate and feet", material="black plastic, rubber soles", finish="matt", color="#1b1b1c", src="M_UNDER"),
]
P.specs = dict(
    power="USB bus, no power socket",
    weight_kg=1.2,
    in_the_box="unit, USB cable, quick start papers",
    leds="65 lamps and windows counted: 21 disc, 16 ring, 18 slider, 6 mode windows, 4 curved windows; plus lit words, letters A and B and the four deck keys",
)
P.io = [dict(panel="bottom, inside the cable bay", what="USB type B", count=1)]
P.check("overall width without the strip, two solved pictures (raw scale from the dock pitch)", 119.4, 120.0, "SPEC", 1.0)
P.check("overall depth: lettering plane of the front wall to the rear edge", 217.1, 216.5, "SPEC", 1.0)
P.check("overall depth on the straight render, scaled by the width", 218.3, 216.5, "SPEC", 1.2)
P.check("depth / width of the same case on the SCS.3m picture", 1.809, 216.5 / 120, "SPEC", 1.0)

# ---- 3. case pieces ----------------------------------------------------------------------------------------------------------
CHEEK = ph(3.7, "TOP+ANGLE+M_TOP", "3.6 at both ends here, 3.7 on the sister", 0.2)
MID = fl(W) - 2 * fl(CHEEK) - 0.4
METAL = dict(material="metal (est)", colour="#6b6866", finish="satin gunmetal paint")
Y1, Y2, Y3, Y4 = (
    ph(3.5, "TOP+ANGLE+TWO", "rear bar to gloss panel", 0.5),
    ph(188.6, how="gloss panel to front bar", tol=0.3),
    ph(193.2, how="front bar to key channel", tol=0.4),
    ph(207.7, how="key channel to front lip", tol=0.5),
)
T = fl(TOTAL)


def arc(cy, cz, r, a0, a1, n=7):
    """points on a circle seen from the end; 0 = up, 90 = toward the player"""
    return [
        [
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cz + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def loop(y0, y1, z0, z1, r, b=None):
    b = b or r  # b: radius of the lower corners
    return (
        arc(y1 - r, z1 - r, r, 0, 90)
        + arc(y1 - b, z0 + b, b, 90, 180)
        + arc(y0 + b, z0 + b, b, 180, 270)
        + arc(y0 + r, z1 - r, r, 270, 360)
    )


RB = 2.8
R0, DD, zf, ch = 4.0, fl(D), fl(ZF), fl(CHAN)
UNDER = 32.0
shell = (
    arc(R0, T - R0, R0, 270, 360)
    + [[fl(Y1) - 0.2, T], [fl(Y1) - 0.2, UNDER], [fl(Y2) + 0.2, UNDER], [fl(Y2) + 0.2, T]]
    + arc(fl(Y3) - 1.6, T - 1.6, 1.6, 0, 90)
    + [[fl(Y3), ch], [fl(Y4), ch]]
    + arc(fl(Y4) + 1.2, T - 1.2, 1.2, 270, 360)
    + arc(DD - R0, T - R0, R0, 0, 90)
    + arc(DD - RB, zf + RB, RB, 90, 180)
    + arc(RB, zf + RB, RB, 180, 270)
)
KEYX = [ph(v, how="middle of the word; the four stand 26.8 apart", tol=0.3) for v in (19.75, 46.6, 73.4, 100.25)]
KW, KD, KY = (
    ph(22.7, how="opening round a key", tol=0.3),
    ph(12.0, how="opening, front edge seen through both cameras", tol=0.5),
    ph(200.4, how="", tol=0.3),
)
mid = lambda pts: [[round(y - DD / 2, 3), z] for y, z in pts]
wells = [dict(box=[fl(KW), fl(KD), 8], r=2.4, at=[fl(x) - 60, fl(KY) - DD / 2, ch - 4.2], cut=True) for x in KEYX]
P.part(
    "case_shell",
    "Metal shell: rear bar, front bar, key channel, front lip, front, rear and lower walls",
    "chassis",
    dict(w=ph(MID, "TOP+ANGLE", "between the two end frames", 0.4), d=D, h=T - zf),
    dims=dict(
        corner_r=ph(4.0, "ANGLE+CORNER", "upper long edges at the front and rear", 0.6),
        lower_corner_r=ph(2.8, "ANGLE", "lower long edges", 0.8),
        rear_bar_d=Y1,
        front_bar_y0=Y2,
        front_bar_y1=Y3,
        channel_y1=Y4,
        channel_depth=T - ch,
        key_well_depth=est(4.2, "black and lit from below; at least 3 mm on the corner photo", 1.5),
        front_joint_z=ph(15.0, "FRONTLOW", "thin joint line 5 mm above the lower edge of the front wall", 0.7),
        joint_w=est(0.3, "hair line", 0.15),
    ),
    profile=dict(
        what="one outline seen from the end, pulled along the width; heights from the desk",
        c="photo",
        src="TOP+ANGLE+CORNER",
        tol=0.6,
        solids=[dict(side=mid(shell), w=MID)] + wells + [dict(box=[MID + 1, 0.6, 0.3], at=[0, DD / 2, 14.85], cut=True)],
    ),
    look=dict(type="chassis"),
    **METAL,
    detail=[
        "Rear bar, front bar and front lip run across the whole width between the end frames; all have rounded long edges.",
        "The four keys stand in a sunk channel between front bar and front lip.",
        "A thin joint line crosses the front wall 5 mm above its lower edge.",
        "The front wall stands upright.",
    ],
    refs=[
        ("ANGLE", "front bar, channel, lip and front wall"),
        ("CORNER", "front left corner"),
        ("FRONTLOW", "front wall and joint line"),
        ("TOP", "all bars"),
        ("M_TOP", "same case, straight on"),
    ],
    build=["Extrude the end outline.", "Cut the four key wells.", "Cut the joint line."],
    unknown=["wall thickness", "joint line on the rear wall"],
)
RY0, RY1, RZ0, RZ1 = (
    ph(6.0, "ANGLE+PAIR", "frame is 6 mm wide at the rear", 0.6),
    ph(210.5, "ANGLE+PAIR", "and 6 mm at the front", 0.6),
    ph(15.4, "ANGLE", "frame is 5.2 mm wide below", 0.7),
    ph(30.0, "ANGLE", "and 5.3 mm above", 0.5),
)
rim, bay = loop(0, DD, zf, T, R0, RB), loop(fl(RY0), fl(RY1), fl(RZ0), fl(RZ1), 1.6)
BAYD = ph(3.0, "ANGLE", "the rear wall of the field is 4 mm wide on the solved picture", 0.6)
t = fl(CHEEK)
for id_, name, sgn in (
    ("end_frame_left", "End frame, left, with a sunk field", 1),
    ("end_frame_right", "End frame, right, holds the magnetic strip", -1),
):
    P.part(
        id_,
        name,
        "chassis",
        dict(w=CHEEK, d=D, h=T - zf),
        dims=dict(
            corner_r=ph(4.0, "ANGLE", "outer corners of the frame", 0.6),
            field_y0=RY0,
            field_y1=RY1,
            field_z0=RZ0,
            field_z1=RZ1,
            field_depth=BAYD,
            field_corner_r=ph(1.6, "ANGLE", "", 0.4),
        ),
        profile=dict(
            what="frame seen from the end, heights from the desk; the field is cut 3 mm deep from outside",
            c="photo",
            src="ANGLE+PAIR",
            tol=0.6,
            solids=[
                dict(pts=mid(rim), d=t, turn=90),
                dict(pts=mid(bay), d=4.0, at=[-sgn * (t / 2 - fl(BAYD) + 2.0), 0, 0], turn=90, cut=True),
            ],
        ),
        look=dict(type="chassis"),
        **METAL,
        detail=["Flat outside, separated from the shell by a dark line 0.2 to 0.3 mm wide."],
        refs=[
            ("ANGLE", "left end complete"),
            ("PAIR", "right end"),
            ("CORNER", "corner of the left end"),
            ("M_END", "same frame on the sister"),
        ],
        build=["Extrude the rounded frame outline.", "Cut the field."],
    )
SW, SH = fl(RY1) - fl(RY0) - 0.3, fl(RZ1) - fl(RZ0) - 0.3
P.part(
    "side_field",
    "Black floor of the left field (takes the strip of the next unit)",
    "panel",
    dict(w=SW, d=SH, h=est(0.4, "only its face is seen", 0.3)),
    profile=dict(kind="inset", inset=[[0, 0], [0, 0.4]], r=1.5, base="floor of the field", c="photo", src="ANGLE", tol=0.6),
    look=dict(type="label"),
    material="plastic over a steel or magnet strip (est)",
    colour="#1c1c1f",
    finish="satin black",
    refs=[("ANGLE", "whole field"), ("CORNER", "front end of the field"), ("M_END", "same field")],
    build=["Thin plate on the floor of the field."],
    unknown=["what lies behind it"],
)
P.part(
    "magnet_strip",
    "Magnetic strip on the right end, joins the next unit",
    "strip",
    dict(w=SW, d=SH, h=ph(4.5, "TOP+PAIR", "3.0 in the field and 1.5 outside", 0.6)),
    dims=dict(
        outside_end_wall=ph(1.5, "TOP+PAIR", "outer edge of the strip in both pictures", 0.4),
        outer_face_w=ph(201.5, "TOP+PAIR", "", 1.5),
        outer_face_h=ph(12.4, "PAIR", "", 0.8),
        slope=ph(1.5, "PAIR", "leaning sides all round", 0.5),
    ),
    profile=dict(
        kind="inset", inset=[[0, 0], [0, 2.6], [1.5, 4.5]], r=1.6, base="floor of the field", c="photo", src="TOP+PAIR", tol=0.6
    ),
    look=dict(type="label"),
    material="black plastic with magnets inside (est)",
    colour="#232326",
    finish="satin black",
    detail=[
        "Fills the field of the right frame and stands 1.5 mm out; its four sides lean in. It drops into the sunk field on the left end of the next unit, so two joined units sit 120 mm apart.",
        "One picture of three units shows them joined only by this strip: no clip and no pin.",
    ],
    refs=[
        ("PAIR", "right end of both units"),
        ("TOP", "strip beside the right frame"),
        ("M_INSIDE", "the same strip on the sister"),
        ("REVIEW_M", "magnetic sides"),
    ],
    build=["Rounded block with leaning sides."],
    unknown=["number and place of the magnets"],
)
PLW, PLD, PLX0, PLY0 = 111.0, 206.5, 4.5, 5.0
slot3 = [dict(box=[5.2, 6, 4.0], at=[x - 60, PLD / 2, 6.4 - fl(FOOT)], cut=True) for x in (39.4, 60.0, 80.6)]
KNOBS = [(21.6, 145.5), (98.4, 145.5)]
kw_ = [
    dict(rz=[[0, -1], [12.9, -1], [12.6, 0], [10.4, 3.0], [10.4, 7.0], [0, 7.0]], at=[x - 60, y - PLY0 - PLD / 2, 0], cut=True)
    for x, y in KNOBS
]
P.part(
    "bottom_plate",
    "Bottom plate, taken off to reach the USB socket",
    "panel",
    dict(w=ph(PLW, "M_UNDER", "", 1.5), d=ph(PLD, "M_UNDER", "", 1.5), h=zf - fl(FOOT)),
    dims=dict(
        cable_openings=3,
        cable_opening_w=ph(5.2, "FRONTLOW", "three black openings in the front edge", 0.6),
        cable_opening_h=ph(4.0, "FRONTLOW", "", 0.6),
        cable_opening_pitch=ph(20.6, "FRONTLOW", "", 0.8),
        knob_recess_dia=ph(25.0, "M_UNDER", "", 1.0),
        knob_hole_dia=ph(20.8, "M_UNDER", "", 1.0),
    ),
    profile=dict(
        what="flat plate with walls; heights from its flat underside",
        c="photo",
        src="FRONTLOW+M_UNDER",
        tol=1.0,
        solids=[dict(inset=[[0.8, 0], [0, 0.8], [0, zf - fl(FOOT)]], w=PLW, d=PLD, r=2.0)] + slot3 + kw_,
    ),
    look=dict(type="plate"),
    material="plastic with a rubber-like coat (est)",
    colour="#1b1b1c",
    finish="matt black",
    detail=[
        "Three cable openings between the two front feet.",
        "Two round recesses with turn knobs hold it; no tool is needed.",
        "Label field 51 x 64 mm behind the middle, its two rear corners cut.",
    ],
    refs=[
        ("FRONTLOW", "this model: front edge, openings, feet, recesses, label"),
        ("M_UNDER", "same case, whole underside"),
        ("CORNER", "base under the frame"),
        ("REVIEW_M", "two finger screws"),
    ],
    build=["Rounded plate.", "Cut three openings into the front edge.", "Cut the two recesses."],
    unknown=["cable openings at the other three edges of this model", "clamps inside"],
)
P.part(
    "turn_knob",
    "Turn knob of the bottom plate",
    "screw",
    dict(dia=ph(20.0, "M_UNDER", "round plate", 1.0), h=ph(5.5, "M_UNDER", "stays inside the recess", 1.5)),
    dims=dict(wing_len=ph(18.0, "M_UNDER", "", 1.0), wing_w=ph(4.5, "M_UNDER", "", 0.7), boss_dia=ph(9.5, "M_UNDER", "", 1.0)),
    profile=dict(
        what="round plate with a wing",
        c="photo",
        src="M_UNDER",
        tol=1.2,
        solids=[dict(cyl=[20.0, 1.2]), dict(cyl=[9.5, 3.0], bevel=0.4), dict(box=[18.0, 4.5, 5.5], r=1.4, bevel=0.6)],
    ),
    look=dict(type="screw"),
    material="grey plastic",
    colour="#6d6c6c",
    finish="satin",
    motion=dict(kind="rotate", axis="z", range_deg=est(90, "bayonet style, not stated", 60)),
    refs=[("M_UNDER", "both knobs"), ("M_INSIDE", "their posts"), ("FRONTLOW", "the recesses on this model")],
    build=["Disc, boss and wing."],
    unknown=["lock underneath"],
)
FT = [[-15, -10.25], [-13.5, -13.8], [-10, -15.25], [15, -15.25], [15, 0.75], [2.5, 15.25], [-15, 15.25]]


def smaller(k):
    """the foot outline moved in by k mm on every side"""
    return [[round(x + (k if x < -9 else -k), 2), round(y + (k if y < 0 else -k), 2)] for x, y in FT]


P.part(
    "foot",
    "Corner foot, rear left; the others are its mirror images",
    "foot",
    dict(w=ph(30.0, "M_UNDER+FRONTLOW", "", 1.0), d=ph(30.5, "M_UNDER", "", 1.0), h=zf),
    dims=dict(
        cut_corner_x=ph(12.5, "M_UNDER", "", 1.0),
        cut_corner_y=ph(14.5, "M_UNDER", "", 1.0),
        sole_h=est(0.4, "a thin rim is seen round the sole", 0.3),
        lower_edge_r=ph(3.0, "ANGLE+PAIR", "the visible lower edge ends 4 mm above the desk and 4 mm behind the front wall", 1.0),
        corner_r=ph(5.0, "PAIR", "outer corner", 1.5),
    ),
    profile=dict(
        what="block with a cut inner corner and a rubber sole, heights from the desk",
        c="photo",
        src="M_UNDER+FRONTLOW",
        tol=1.0,
        solids=[
            dict(xy=FT, h=zf - 3.0, at=[0, 0, 3.0]),
            dict(xy=smaller(0.4), h=1.6, at=[0, 0, 1.4]),
            dict(xy=smaller(1.3), h=1.0, at=[0, 0, 0.4]),
            dict(xy=smaller(2.4), h=0.4, colour="#101010"),
        ],
    ),
    look=dict(type="foot"),
    material="plastic with a rubber sole",
    colour="#1a1a1b",
    finish="matt",
    detail=["The four feet are the corners of the base: they reach from the desk to the metal frame."],
    refs=[
        ("M_UNDER", "four feet"),
        ("FRONTLOW", "two front feet of this model"),
        ("ANGLE", "feet under the front wall"),
        ("CORNER", "front left foot"),
    ],
    build=["Block with one corner cut at 49 degrees.", "Round the lower edge by about 3 mm.", "Sole inset 2.4 mm."],
)
P.part(
    "underside_label",
    "Type label",
    "label",
    dict(w=ph(51.0, "M_UNDER", "", 1.0), d=ph(64.0, "M_UNDER", "", 1.5), h=est(0.2, "printed film", 0.1)),
    profile=dict(
        kind="xy",
        xy=[[-25.5, 32], [25.5, 32], [25.5, -27.5], [21, -32], [-21, -32], [-25.5, -27.5]],
        h=0.2,
        base="bottom plate",
        c="photo",
        src="M_UNDER",
        tol=1.0,
    ),
    look=dict(type="label"),
    material="printed film",
    colour="#151516",
    finish="gloss",
    detail=["Leave blank: only the sister's label could be read."],
    refs=[("M_UNDER", "sister's label"), ("FRONTLOW", "label on this model, not readable")],
    build=["Thin plate."],
    unknown=["text on this model"],
)
P.part(
    "usb_b",
    "USB type B socket in the cable bay",
    "socket",
    dict(
        w=est(12.0, "shared part usb-b-receptacle", 0.3),
        hgt=est(11.0, "shared part usb-b-receptacle", 0.3),
        protrude=est(0.3, "nearly flush in the wall of the bay", 0.3),
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="metal shell, white insert",
    colour="#c9c9c6",
    finish="plated",
    refs=[("M_INSIDE", "same bay, sister with more sockets"), ("REVIEW_B", "one USB socket under the plate")],
    build=["Use the shared part."],
    unknown=["exact place on this model"],
)

# ---- 4. face -----------------------------------------------------------------------------------------------------------------
PD, PYM = fl(Y2) - fl(Y1), (fl(Y2) + fl(Y1)) / 2
P.part(
    "board",
    "Dark layer under the gloss panel",
    "panel",
    dict(w=ph(MID, how="between the end frames", tol=0.5), d=ph(PD, how="", tol=0.5), h=est(1.0, "hidden", 0.5)),
    profile=dict(kind="inset", inset=[[0, 0], [0, 1.0]], r=0.4, base="pocket of the shell", c="est", src="ANGLE", tol=0.5),
    look=dict(type="plate"),
    material="film on a carrier (est)",
    colour="#141417",
    finish="satin",
    refs=[("ANGLE", "floor of the pockets"), ("DISC", "film")],
    build=["Flat plate; the films lie on it."],
    unknown=["real build"],
)
P.part(
    "face_panel",
    "Gloss face panel (top cover) with 13 pockets",
    "plate",
    dict(w=ph(MID, how="between the end frames", tol=0.4), d=ph(PD, how="", tol=0.5), h=fl(H) - fl(FILM) + 0.25),
    dims=dict(corner_r=est(0.5, "square corners", 0.3)),
    look=dict(type="plate"),
    material="clear plastic, printed black from behind (est)",
    colour="#0b0b0d",
    finish="high gloss, mirrors the room",
    detail=[
        "13 pockets: one disc, two sliders, six oblong keys, four round keys; their edges are rounded over about 0.5 mm.",
        "Words and lamps shine through from about 0.8 mm under the surface: they are invisible or dark grey when off.",
    ],
    refs=[("TOP", "all pockets"), ("ANGLE", "pockets and edges"), ("TWO", "off and on"), ("BKEYS", "edges close up")],
    build=["Plate with 13 openings.", "Round the opening edges by 0.5 mm."],
    unknown=["thickness"],
)
SOFT = dict(material="plastic film", finish="satin black")
P.part(
    "disc_film",
    "Touch disc",
    "panel",
    dict(dia=ph(104.4, how="edge circle fitted in both pictures, 103.6 to 105.0", tol=0.5), h=0.25),
    dims=dict(
        opening_dia=ph(104.6, how="", tol=0.5),
        depth=ph(1.85, how="", tol=0.3),
        dot_dia=ph(0.8, how="", tol=0.1),
        dot_pitch_x=ph(1.66, how="24 columns", tol=0.01),
        dot_pitch_y=ph(1.64, how="", tol=0.02),
        dot_rise=est(0.1, "felt as a texture in the reviews", 0.1),
    ),
    profile=dict(what="flat disc", c="photo", src="TOP+ANGLE", tol=0.5, solids=[dict(cyl=[104.4, 0.25], colour="#17171a")]),
    look=dict(type="touch_strip", style="sunk round touch disc", light="#ff2a1f"),
    colour="#17171a",
    light=dict(colour="#ff2a1f", where="21 lamps in three columns", count=21),
    motion=dict(kind="touch", axis="xy"),
    detail=[
        "Printed zones: a middle block 24 columns wide, four blocks at each side, and one curved band of six dot rows at the rear and one at the front.",
        "The dark gaps between the zones are 3.3 to 7 mm wide.",
        "Vinyl mode: one round platter. FX, EQ, LOOP and TRIG mode: three vertical sliders and up to nine keys round the edge.",
    ],
    refs=[("TOP", "disc"), ("ANGLE", "disc"), ("DISC", "close up"), ("ZVINYL", "zones"), ("ZFX", "zones"), ("VDJ", "names")],
    build=["Flat disc.", "Print the dots, slightly raised."],
    **SOFT,
)
P.part(
    "slider_film",
    "Touch slider",
    "strip",
    dict(w=ph(13.7, "TOP+ANGLE+TWO", "", 0.4), d=ph(52.8, "TOP+ANGLE+TWO", "", 0.6), h=0.25, corner_r=ph(4.5, "TWO", "", 0.8)),
    dims=dict(
        opening_w=ph(13.9, "TOP+ANGLE+TWO", "", 0.4),
        opening_d=ph(53.0, "TOP+ANGLE+TWO", "", 0.6),
        opening_corner_r=ph(4.6, "TWO", "", 0.8),
        depth=ph(1.85, how="", tol=0.3),
        dot_pitch=ph(1.655, how="8 columns, 32 rows", tol=0.02),
    ),
    profile=dict(
        what="flat film",
        base="board",
        c="photo",
        src="TOP+ANGLE",
        tol=0.5,
        solids=[dict(inset=[[0, 0], [0, 0.25]], w=13.7, d=52.8, r=4.5, colour="#17171a")],
    ),
    look=dict(type="touch_strip", style="sunk touch slider", light="#ff2a1f", leds=dict(count=9)),
    colour="#17171a",
    light=dict(colour="#ff2a1f", where="nine lamps beside it", count=9),
    motion=dict(kind="touch", axis="y"),
    refs=[("TOP", "both"), ("ANGLE", "both"), ("TWO", "outline")],
    build=["Flat film with dots.", "The rear and front ends are slightly bowed."],
    **SOFT,
)
P.part(
    "mode_key",
    "Oblong touch key",
    "button",
    dict(
        w=ph(22.4, "TOP+ANGLE+TWO", "", 0.4),
        d=ph(10.9, "TOP+ANGLE+TWO", "", 0.4),
        h=fl(KEYFLOOR) - 33.0,
        corner_r=ph(2.5, "TWO", "", 0.5),
    ),
    dims=dict(
        opening_w=ph(22.6, "TOP+ANGLE+TWO", "", 0.4),
        opening_d=ph(11.1, "TOP+ANGLE+TWO", "", 0.4),
        opening_corner_r=ph(2.6, "TWO", "", 0.5),
        depth=ph(0.95, how="", tol=0.3),
        pitch_y=ph(16.8, how="", tol=0.1),
    ),
    profile=dict(
        what="flat block",
        base="board",
        c="photo",
        src="TOP+ANGLE",
        tol=0.4,
        solids=[dict(inset=[[0, 0], [0, round(fl(KEYFLOOR) - 33.0, 2)]], w=22.4, d=10.9, r=2.5, colour="#0f0f12")],
    ),
    look=dict(type="button", style="sunk touch key", light="#4a7dff"),
    colour="#0f0f12",
    light=dict(colour="#4a7dff", where="oblong window with the dark word on it; blue, red or purple, off = black"),
    motion=dict(kind="touch", axis="z"),
    refs=[("TOP", "six keys"), ("ANGLE", "six keys"), ("TWO", "outline, off and on"), ("BKEYS", "close up")],
    build=["Floor of the pocket, gloss black."],
    material="plastic",
    finish="gloss",
)
P.part(
    "round_key",
    "Round touch key",
    "button",
    dict(dia=ph(14.3, "TOP+ANGLE+TWO", "", 0.4), h=fl(KEYFLOOR) - 33.0),
    dims=dict(opening_dia=ph(14.5, "TOP+ANGLE+TWO", "", 0.4), depth=ph(0.95, how="", tol=0.4)),
    profile=dict(
        what="flat disc",
        c="photo",
        src="TOP+ANGLE",
        tol=0.4,
        solids=[dict(cyl=[14.3, round(fl(KEYFLOOR) - 33.0, 2)], colour="#0f0f12")],
    ),
    look=dict(type="button", style="sunk touch key", light="#4a7dff"),
    colour="#0f0f12",
    light=dict(colour="#4a7dff", where="curved window at its rear edge; blue, red or purple"),
    motion=dict(kind="touch", axis="z"),
    refs=[("TOP", "four keys"), ("ANGLE", "four keys"), ("TWO", "outline"), ("BKEYS", "close up")],
    build=["Floor of the pocket, gloss black."],
    material="plastic",
    finish="gloss",
)
GLOW = lambda c: dict(material="light window under the clear panel", finish="gloss, dark when off")
P.part(
    "lamp_disc",
    "Lamp of the disc, red",
    "led",
    dict(dia=ph(2.0, how="lit spot", tol=0.4), h=0.1),
    profile=dict(what="flat", c="photo", src="TOP", tol=0.4, solids=[dict(cyl=[2.0, 0.1], colour="#ff2a1f", glow=1.0)]),
    look=dict(type="led", light="#ff2a1f"),
    colour="#ff2a1f",
    light=dict(colour="#ff2a1f", where="whole spot", count=21),
    refs=[("TOP", "3 x 7"), ("ANGLE", "3 x 7"), ("RENDER", "3 x 7")],
    build=["Round spot in the film."],
    unknown=["size of the lamp behind the film"],
    **GLOW(0),
)
P.part(
    "lamp_ring",
    "Lamp of the ring, blue",
    "led",
    dict(dia=ph(2.1, how="", tol=0.3), h=0.6),
    dims=dict(
        ring_radius=ph(53.8, how="circle through 16 lamps, 53.4 across and 53.9 along", tol=0.3),
        first_deg=ph(11.25, how="then every 22.5 degrees", tol=0.2),
    ),
    profile=dict(what="flat", c="photo", src="TOP", tol=0.4, solids=[dict(cyl=[2.1, 0.6], colour="#5b86ff", glow=1.0)]),
    look=dict(type="led", light="#5b86ff"),
    colour="#5b86ff",
    light=dict(colour="#5b86ff", where="whole spot", count=16),
    detail=["Sits just outside the edge of the disc pocket; the light also colours the edge."],
    refs=[("TOP", "16 lamps"), ("ANGLE", "16 lamps"), ("RENDER", "16 lamps")],
    build=["Round window beside the edge."],
    **GLOW(0),
)
P.part(
    "lamp_slider",
    "Lamp of a slider, red",
    "led",
    dict(w=ph(3.1, how="", tol=0.3), d=ph(2.5, how="", tol=0.3), h=0.6),
    dims=dict(pitch=ph(5.71, how="nine lamps", tol=0.03)),
    profile=dict(
        what="flat window",
        base="face",
        c="photo",
        src="TOP",
        tol=0.4,
        solids=[dict(inset=[[0, 0], [0, 0.6]], w=3.1, d=2.5, r=1.1, colour="#ff3a30", glow=1.0)],
    ),
    look=dict(type="led", light="#ff3a30"),
    colour="#ff3a30",
    light=dict(colour="#ff3a30", where="whole window", count=18),
    detail=["The side toward the slider ends flat at the pocket edge."],
    refs=[("TOP", "2 x 9"), ("ANGLE", "2 x 9"), ("RENDER", "2 x 9")],
    build=["Rounded window."],
    **GLOW(0),
)
P.part(
    "window_mode",
    "Window of a mode key",
    "light",
    dict(w=ph(15.8, how="", tol=0.2), d=ph(3.4, how="", tol=0.15), h=0.1),
    dims=dict(corner_r=ph(1.6, how="", tol=0.2)),
    profile=dict(
        what="flat window",
        c="photo",
        src="TOP+ANGLE",
        tol=0.2,
        solids=[dict(inset=[[0, 0], [0, 0.1]], w=15.8, d=3.4, r=1.6, colour="#6f9bff", glow=1.0)],
    ),
    look=dict(type="led", light="#6f9bff"),
    colour="#6f9bff",
    light=dict(colour="#6f9bff", where="window glows, word stays dark; red and purple too"),
    refs=[("TOP", "six windows"), ("ANGLE", "six windows"), ("TWO", "off and on")],
    build=["Rounded window, dark word on it."],
    **GLOW(0),
)
AR0, AR1, AA = 6.2, 7.9, 32
ring = [
    [round(r * math.sin(math.radians(a)), 3), round(-r * math.cos(math.radians(a)), 3)]
    for r, rng in ((AR1, range(-AA, AA + 1, 4)), (AR0, range(AA, -AA - 1, -4)))
    for a in rng
]
ym = (min(q[1] for q in ring) + max(q[1] for q in ring)) / 2
ringc = [[x, round(y - ym, 3)] for x, y in ring]
P.part(
    "window_arc",
    "Curved window of a round key",
    "light",
    dict(w=ph(8.3, how="", tol=0.2), d=round(max(q[1] for q in ringc) - min(q[1] for q in ringc), 2), h=0.97),
    dims=dict(r_outer=ph(AR1, how="", tol=0.4), r_inner=ph(AR0, how="", tol=0.4), half_angle=ph(AA, how="", tol=3)),
    profile=dict(
        what="ring segment", c="photo", src="TOP+ANGLE", tol=0.3, solids=[dict(xy=ringc, h=0.15, colour="#6f9bff", glow=1.0)]
    ),
    look=dict(type="led", light="#6f9bff"),
    colour="#6f9bff",
    light=dict(colour="#6f9bff", where="whole window; red and purple too"),
    refs=[("TOP", "four windows"), ("ANGLE", "four windows"), ("TWO", "four windows")],
    build=["Ring segment at the rear edge of the round pocket."],
    **GLOW(0),
)

CAPTOP = ph(34.70, how="PLAY, CUE, SYNC, TAP triangulated 1.1 to 1.7 mm above the dots", tol=0.4)
kh = round(fl(CAPTOP) - (ch - 4.0), 2)
P.part(
    "deck_key",
    "Deck key (PLAY, CUE, SYNC, TAP)",
    "button",
    dict(w=ph(21.6, how="", tol=0.3), d=ph(10.9, how="", tol=0.4), h=kh, corner_r=ph(1.6, how="", tol=0.4)),
    dims=dict(
        opening_w=KW,
        opening_d=KD,
        opening_corner_r=ph(2.4, how="", tol=0.4),
        top_above_channel=ph(fl(CAPTOP) - ch, how="", tol=0.4),
    ),
    profile=dict(
        what="black cap on a clear body that lights the gap",
        c="photo",
        src="TOP+ANGLE+CORNER",
        tol=0.5,
        solids=[
            dict(inset=[[0, 0], [0, kh - 1.6]], w=21.6, d=10.9, r=1.6, colour="#3a5cff", glow=0.8),
            dict(inset=[[0, 0], [0, 1.3], [0.3, 1.6]], w=21.6, d=10.9, r=1.6, at=[0, 0, kh - 1.6], colour="#141418"),
        ],
    ),
    look=dict(type="button", style="transport", light="#4a7dff", cap_color="#141418"),
    colour="#141418",
    material="black cap, clear body (est)",
    finish="satin black",
    detail=[
        "The word and the gap round the key glow blue.",
        "The key stands 1.6 mm out of the channel and ends 0.5 mm under the bars.",
    ],
    light=dict(colour="#4a7dff", where="word and gap round the key"),
    motion=dict(kind="touch or press", axis="z", travel_mm=est(0.3, "one review calls them buttons; travel not stated", 0.3)),
    refs=[
        ("TOP", "four keys"),
        ("ANGLE", "four keys and the lit gap"),
        ("CORNER", "PLAY and CUE from the side"),
        ("HALF", "keys on a real unit"),
    ],
    build=["Rounded cap with a 0.3 mm bevel.", "Clear body under it that glows."],
    unknown=["whether the cap moves"],
)

# ---- 5. places ---------------------------------------------------------------------------------------------------------------
P.place("case_shell", "body", 60.0, DD / 2, 0)
P.place("end_frame_left", "end_left", t / 2, DD / 2, 0, parent="body")
P.place("end_frame_right", "end_right", fl(W) - t / 2, DD / 2, 0, parent="body")
P.place("side_field", "field_left", fl(BAYD), (fl(RY0) + fl(RY1)) / 2, (fl(RZ0) + fl(RZ1)) / 2, parent="end_left", face="left")
P.place(
    "magnet_strip",
    "strip_right",
    fl(W) - fl(BAYD),
    (fl(RY0) + fl(RY1)) / 2,
    (fl(RZ0) + fl(RZ1)) / 2,
    parent="end_right",
    face="right",
)
P.place("bottom_plate", "bottom", 60.0, PLY0 + PLD / 2, FOOT, parent="body")
for n, x, y, turn, mir in (
    ("rl", 19.8, 19.6, None, None),
    ("rr", 100.2, 19.6, None, True),
    ("fl", 19.8, 196.9, 180, True),
    ("fr", 100.2, 196.9, 180, None),
):
    P.place(
        "foot",
        f"foot_{n}",
        ph(x, "ANGLE+PAIR+M_UNDER", "front feet in three views; the rear ones as on the sister", 0.8),
        ph(y, "ANGLE+PAIR+M_UNDER", "", 1.0),
        0,
        rot=turn,
        mirror=mir,
        parent="bottom",
    )
for i, (x, y) in enumerate(KNOBS):
    P.place(
        "turn_knob",
        f"turn_knob_{i + 1}",
        ph(x, "M_UNDER", "", 1.0),
        ph(y, "M_UNDER", "", 1.5),
        fl(FOOT) + 6.5,
        rot=35,
        parent="bottom",
        face="bottom",
    )
P.place(
    "underside_label",
    "label_bottom",
    ph(59.0, "M_UNDER", "", 1.5),
    ph(82.0, "M_UNDER", "", 2.0),
    fl(FOOT),
    parent="bottom",
    face="bottom",
)
P.place(
    "usb_b",
    "usb_b",
    est(46.8, "measured on the sister, whose USB type B socket sits there", 8),
    est(46.3, "wall of the cable bay, as on the sister", 3),
    est(15.0, "as on the sister", 2),
    parent="body",
    face="front",
)
P.place("board", "board", 60.0, PYM, UNDER, parent="body")
P.place("face_panel", "cover", 60.0, PYM, 33.0, parent="body")
FB = dict(z_base=33.0, base_z=round(33.0 - fl(H), 2))
P.put("disc_film", "deck.disc", (ph(CX, how="", tol=0.3), ph(CY, how="", tol=0.4)), "deck", "Touch disc", **FB)
SX, SY = 45.9, ph(40.8, "TOP+ANGLE+TWO", "", 0.4)
P.put("slider_film", "deck.gain", (ph(CX - SX, how="", tol=0.3), SY), "deck", "Gain slider", label="GAIN", **FB)
P.put("slider_film", "deck.pitch", (ph(CX + SX, how="", tol=0.3), SY), "deck", "Pitch slider", label="PITCH", **FB)
L1 = [ph(17.0 + 5.71 * i, how="nine lamps, 5.71 apart", tol=0.2) for i in range(9)]
for s, sx in (("gain", -1), ("pitch", 1)):
    for i, y in enumerate(L1):
        P.place("lamp_slider", f"lamp_{s}_{i + 1}", ph(CX + sx * 37.85, how="", tol=0.3), y, fl(H) - 0.55, parent="cover")
MODEY = [23.7, 40.5, 57.3]
WINY = [20.9, 37.7, 54.5]
MODES = (
    ("fx", "FX", -1, 0, "FX mode"),
    ("loop", "LOOP", -1, 1, "Loop mode"),
    ("vinyl", "VINYL", -1, 2, "Vinyl mode"),
    ("eq", "EQ", 1, 0, "EQ mode"),
    ("trig", "TRIG", 1, 1, "Trigger mode"),
    ("deck", "DECK", 1, 2, "Deck select"),
)
TXTW = dict(FX=3.9, LOOP=9.5, VINYL=10.2, EQ=4.6, TRIG=7.7, DECK=9.1)
KF = round(fl(KEYFLOOR) - fl(H), 2)
for k, word, sx, i, name in MODES:
    x = CX + sx * 16.2
    P.put(
        "mode_key",
        f"deck.{k}",
        (ph(x, how="", tol=0.25), ph(MODEY[i], "TOP+ANGLE+TWO", "", 0.4)),
        "deck",
        name,
        cap_text=word,
        **FB,
    )
    P.place(
        "window_mode", f"window_{k}", ph(x - 0.1, how="", tol=0.2), ph(WINY[i], how="", tol=0.2), KEYFLOOR, parent=f"deck.{k}"
    )
    P.text(
        word,
        [round(x - TXTW[word] / 2, 2), WINY[i] - 1.2, round(x + TXTW[word] / 2, 2), WINY[i] + 1.15],
        "TOP+ANGLE",
        color="#101424",
        level=round(KF + 0.12, 2),
    )
RY = (78.9, 177.7)
for j, (row, y) in enumerate(zip(("rear", "front"), RY)):
    for s, sx in (("left", -1), ("right", 1)):
        n = 11 + 2 * j + (sx > 0)
        P.put(
            "round_key",
            f"deck.round_{row}_{s}",
            (ph(CX + sx * 45.8, "TOP+ANGLE+TWO", "", 0.3), ph(y, "TOP+ANGLE+TWO", "", 0.5)),
            "deck",
            f"Round key, {row} {s}",
            **FB,
        )
        P.place(
            "window_arc",
            f"window_{row}_{s}",
            ph(CX + sx * 45.8, how="", tol=0.3),
            ph(round(y + ym, 2), how="", tol=0.3),
            fl(H) - 0.1,
            parent=f"deck.round_{row}_{s}",
        )
for i in range(16):
    a = math.radians(11.25 + 22.5 * i)
    P.place(
        "lamp_ring",
        f"lamp_ring_{i + 1:02d}",
        ph(round(CX + 53.8 * math.sin(a), 2), how="", tol=0.3),
        ph(round(CY - 53.8 * math.cos(a), 2), how="", tol=0.3),
        fl(H) - 0.55,
        parent="cover",
    )
for i in range(3):
    for j in range(7):
        P.place(
            "lamp_disc",
            f"lamp_disc_{'abc'[i]}{j + 1}",
            ph(CX + (i - 1) * 26.05, how="columns 26.05 apart", tol=0.2),
            ph(round(CY + (j - 3) * 9.85, 2), how="rows 9.85 apart", tol=0.2),
            fl(FILM) - 0.05,
            parent="deck.disc",
        )
KEYW = (
    ("play", "PLAY", 11.1, "Play / pause"),
    ("cue", "CUE", 9.0, "Cue"),
    ("sync", "SYNC", 11.4, "Sync"),
    ("tap", "TAP", 8.6, "Tap"),
)
for x, (k, word, w, name) in zip(KEYX, KEYW):
    P.put("deck_key", f"deck.{k}", (x, KY), "deck", name, cap_text=word, z_base=ch - 4.0, base_z=round(ch - 4.0 - fl(H), 2))
    P.text(
        word,
        [fl(x) - w / 2 - 0.3, 198.1, fl(x) + w / 2 - 0.3, 202.0],
        "TOP+ANGLE",
        color="#8fb0ff",
        level=round(fl(CAPTOP) - fl(H) + 0.03, 2),
        weight="bold, rounded",
    )

# ---- 6. printing -------------------------------------------------------------------------------------------------------------
P.text("GAIN", [9.6, 9.7, 17.8, 12.5], "TOP+ANGLE", color="#7ea2ff", weight="bold, rounded, lit blue")
P.text("PITCH", [100.6, 9.6, 110.4, 12.4], "TOP+ANGLE", color="#7ea2ff", weight="bold, rounded, lit blue")
for word, x in (("A", 26.4), ("B", 93.4)):
    P.text(
        word,
        [x - 0.8, 10.0, x + 0.8, 12.1],
        "TOP+ANGLE",
        color="#3d4046",
        note="lamp: which deck is active; dark grey when off, blue (A) or red (B) when lit",
    )
    P.print(
        "printed_frame",
        [x - 1.5, 9.55, x + 1.5, 12.55],
        "TOP+ANGLE",
        color="#3d4046",
        line_mm=0.25,
        corner_r=1.5,
        note="ring round the letter",
    )
P.brand([40.5, 6.0, 78.0, 14.6], "TOP", "maker word sign, lit white and blue")
P.text("DaScratch", [8.9, 24.0, 36.9, 28.6], "TOP+ANGLE", face="front", color="#d9dcdc", weight="medium")
P.text("PERFORMANCE CONTROL SURFACE", [8.8, 20.0, 58.6, 22.4], "TOP+ANGLE", face="front", color="#d9dcdc", weight="medium")
DOTS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dots.json")))
for n, pts in DOTS.items():
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    P.print(
        "printed_dots",
        [min(xs) - 0.4, min(ys) - 0.4, max(xs) + 0.4, max(ys) + 0.4],
        "TOP+ANGLE",
        points=pts,
        dot_mm=0.8,
        color="#8d969b",
        level=round(fl(FILM) - fl(H) + 0.02, 2),
        title=f"touch texture, {n}",
    )

# ---- 7. proof and words ------------------------------------------------------------------------------------------------------
for k, f, note in (
    ("TOP", "cam-top.json", "from the front and above"),
    ("ANGLE", "cam-angle.json", "from the front left"),
    ("PAIR", "cam-pair.json", "right unit"),
    ("BONEDO", "cam-bonedo.json", "review photo of a real unit"),
):
    if os.path.exists(f"{RAW}/work/{f}"):
        P.camera_file(k, f"work/{f}", note)
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("RENDER", "work/flat.json", "500 px render, 2.2 px per mm")
P.gaps = [
    "Compared with the packet of the sister SCS.3m (stanton-scs-3m-damix), measured apart from other pictures, same case: outer size, end frames (3.7 mm), field outline (within 1.1 mm), base (110 x 205 against 111 x 206.5) and turn knobs (within 0.9 mm) agree. They differ in: lower edge of the metal frame 9.2 there, 9.7 here; depth of the left side field 1.5 there, 3.0 here; depth of the slider pockets 1.3 there, 1.85 here; strip on the right end 0.65 mm proud there, 1.5 here. Along the depth both face measurements came out 1.3 to 1.5 % short of 216.5 mm at 120 mm width.",
    "The magnetic strip stands out of the right end on the studio pictures; the sister's packet reports real photos of single units where it does not. Whether it can move is not known.",
    "The list size 120 x 200 x 25 mm is wrong: two pages with the maker's data and the manual of the sister in the same case say 216.5 x 120 x 35.25 mm. 25 mm is about the height of the metal frame alone.",
    "No drawing with sizes, no manual and no quick start guide of this model was found; every size is read from pictures. Along the depth the scale is uncertain by 0.5 %.",
    "Rear wall of this model: no picture. The sister has the maker word and two USB sockets there; reviews say this model has only the one USB socket under the bottom plate, so the rear wall is left plain.",
    "Underside: the whole view comes from the sister SCS.3m in the same case; of this model only its front third is seen, blurred. Places are good to 1 to 1.5 mm.",
    "Inside: no picture of this model; place of the USB socket is an estimate after the sister (+-10 mm).",
    "Heights: total height is published; the frame is measured (25.5 mm, +-0.8), the base is the rest (9.7 mm). The visible lower edge of the front feet, met in three views, gives a total of 31 to 33 mm, so the published 35.25 mm may be 2 to 3 mm generous.",
    "Pocket depths 1.85 and 0.95 mm come from the shift between two cameras (+-0.3); slope of the pocket walls and thickness of the clear panel are not known.",
    "The outermost dot row of the front band is hidden by the pocket edge in the two measured pictures; it is the mirror image of the rear one, and the straight picture of two units shows that it is there.",
    "Size of the red lamps behind the disc film: only the glow is seen.",
    "Number and place of the magnets: not stated anywhere.",
    "Closed or refused sites: eBay item pages, zZounds, Musician's Friend, Guitar Center, Equipboard, GitHub and Mixxx wikis; only links were kept where one was known.",
]
P.brief = dict(
    summary="A flat gunmetal bar, 120 x 216.5 x 35 mm, on a black base with four corner feet: gloss black face with a sunk touch disc full of grey dots, two sunk sliders, six oblong and four round touch keys, 65 lamps and windows in red and blue, and four blue-lit deck keys in a channel at the front.",
    start_from="The Stanton SCS.3m DaMix has the same case, end frames, strip, bottom plate and dot film: model them once.",
    new_shapes=[
        "Case outline with two bars and a key channel",
        "End frame with a sunk field, and a magnetic strip with leaning sides",
        "Gloss panel with 13 pockets in two depths",
        "Dot film: 2,574 dots on the disc, 252 on each slider",
        "Base with cut-corner feet and two turn knobs",
    ],
    order=[
        "shell, end frames, strip",
        "base, feet, turn knobs",
        "board, films with dots, lamps",
        "gloss panel with openings",
        "keys with lit bodies",
        "words as light windows",
    ],
)
P.play = [
    "Disc: vinyl mode = scratch and pitch bend, a tap on the middle holds the record; other modes = three sliders and keys round the edge. The red columns show levels, the blue ring shows the turning record.",
    "FX, EQ, LOOP, TRIG, VINYL, DECK: choose what the disc does; DECK switches between deck A and B.",
    "GAIN and PITCH: touch sliders, nine red lamps show the value.",
    "Four round keys: the software gives them their job (for example pitch range and hot cues).",
    "PLAY, CUE, SYNC, TAP: transport.",
    "Two units, or a unit and an SCS.3m, snap together: the strip on the right end drops into the field on the left end.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
