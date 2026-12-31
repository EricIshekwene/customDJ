"""TX-6 field mixer (Teenage Engineering, 2022) packet.
     /home/user/envs/measure/bin/python tools/packet.py            (from the packet folder)
Numbers: T(...) L(...) V(...) R(...) B(...) = read on the maker's 4096 px picture of the top, left, output edge, input edge, underside.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "teenage-engineering-tx-6"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------
pic = lambda key, name, title, tol=None: P.source(key, name, title=title, tag="photo", tol=tol)
pic(
    "TOP",
    "photo/teenage_66e88d84451b14e0fd01dbb0_4096.webp",
    "Maker picture, silver unit from straight above, 28.75 px per mm",
    0.05,
)
pic(
    "BOTTOM",
    "photo/teenage_66e88d7b451b14e0fd01db9c_4096.webp",
    "Maker picture, silver unit from straight below, 28.75 px per mm",
    0.05,
)
pic("LEFT", "photo/teenage_66e88d84451b14e0fd01dbab_4096.webp", "Maker picture, left side straight on, 28.75 px per mm", 0.05)
pic("FRONT", "photo/teenage_66e88d84451b14e0fd01dba6_4096.webp", "Maker picture, output edge straight on, 28.75 px per mm", 0.05)
pic("REAR", "photo/teenage_66e88d84451b14e0fd01dba1_4096.webp", "Maker picture, input edge straight on, 28.75 px per mm", 0.05)
pic(
    "SIDE_R",
    "photo/teenage_66f2c19abc8939145aab4164_4096.webp",
    "Maker photo, 6244 px high: right side with the engraved marks, FX keys, encoder ring, knobs",
    0.1,
)
pic(
    "HAND",
    "photo/teenage_66f2c251bc8939145aab41b8_4096.webp",
    "Maker photo, whole right side, output edge, keys, fader caps, adapter",
    0.1,
)
pic("BTOP", "photo/teenage_684689ed046abe5d95305b43_4096.webp", "Maker picture, black edition from straight above", 0.05)
pic("BBOTTOM", "photo/teenage_684689ed6a568b5d964574b4_4096.webp", "Maker picture, black edition from below", 0.05)
pic("BLEFT", "photo/teenage_684689eb4d4c595d9519c9ee_4096.webp", "Maker picture, black edition, left side", 0.05)
pic("BREAR", "photo/teenage_684689ec2d62055d94066cba_4096.webp", "Maker picture, black edition, input edge", 0.05)
pic("BFRONT", "photo/teenage_684689ece642545d964695dc_4096.webp", "Maker picture, black edition, output edge", 0.05)
pic(
    "BCLOSE",
    "photo/teenage_6847eb4c3b6be9116c7e89d2_5120.webp",
    "Maker picture, black edition close-up: fader caps, slots, green level lights, track keys, knobs",
)
pic("BLOW", "photo/teenage_6846e19e326c0e2bdf19b981_5120.webp", "Maker picture, black edition seen low from the front")
pic(
    "CLOSE_IN",
    "photo/musicstore_teenage-engineering-tx-6_6_SYN0008239-000.jpg",
    "Maker close-up: display, encoder ring, knurled knobs, input edge, light end cap",
)
pic(
    "CLOSE_SW",
    "photo/musicstore_teenage-engineering-tx-6_7_SYN0008239-000.jpg",
    "Maker close-up: power switch with its light, fader slots and caps, track keys, aux key",
)
pic("CLOSE_D", "photo/korn_279156_7.jpg", "Maker close-up of the display corner, 1500 px")
pic("GN_LEFT", "photo/gearnews_Teenage_Engineering_TX-6_04.jpg", "Review photo, left side straight on")
pic("GN_FRONT", "photo/gearnews_Teenage_Engineering_TX-6_05.jpg", "Review photo, output edge with the adapter in")
pic("GN_TOP", "photo/gearnews_Teenage_Engineering_TX-6_06.jpg", "Review photo, unit from above and the adapter beside it")
pic("GN_REAR", "photo/gearnews_Teenage_Engineering_TX-6_07.jpg", "Review photo, input edge straight on")
pic(
    "GN_FR",
    "photo/gearnews_Teenage_Engineering_TX-6_08.jpg",
    "Review photo, front right corner without the adapter: main out ring, marks on the right side",
)
pic("GN_FL", "photo/gearnews_Teenage_Engineering_TX-6_09.jpg", "Review photo, front left corner without the adapter")
pic("GN_BOTTOM", "photo/gearnews_Teenage_Engineering_TX-6_11.jpg", "Review photo, underside straight on")
pic(
    "MR_ADAPT",
    "photo/futurecdn_vSoM52Exge9xwqWWKjTNwQ.jpg",
    "Review photo, adapter pulled out of the main out, whole 6.35 mm plug",
)
pic("MR_REAR", "photo/futurecdn_ci5SBzfQbEsrETWgnVTZ4h.jpg", "Review photo, input edge straight on")
pic("MR_TOP", "photo/futurecdn_anx32fmX8XqQi4NCxt2Ktd.jpg", "Review photo, unit straight from above, display on")
pic(
    "MR_FADER",
    "photo/futurecdn_VRicXSA6GqNCZpHeD9qrMk.jpg",
    "Review photo, close-up of the faders in their slots, track keys, red level lights",
)
pic("OP_BOTTOM", "photo/op-forums_95bcc8258340b5bbd38d16a7842c05a4cd8a120f.jpg", "Owner's photo, underside")
pic(
    "OP_RIGHT",
    "photo/op-forums_95a8b4de517a1b40a0f8898ecaebe934bbfc2472.jpg",
    "Owner's photo, right side, seam round the back plate, screw",
)
pic(
    "MM_KEYS",
    "photo/magazinmehatronika_tx6-2-1.jpg",
    "Review photo, close-up of track keys, shift key, knurled adapter, socket insert, aux and cue keys",
)
pic(
    "MM_SWITCH",
    "photo/magazinmehatronika_tx6-5-1.jpg",
    "Review photo, close-up from the front left: power switch, green light, slots, track keys",
)
pic("USED_TOP", "photo/guitarcenter_000000122815118-03-2000x2000.webp", "Used unit from above, 2000 px")
P.source(
    "GUIDE",
    "manual/6346db43ea5f4d74cad84372_original.pdf",
    page=6,
    title="User guide: names of every control and socket, line drawings",
    tag="drw",
    tol=0.3,
)
P.source("SCREENS", "manual/626279f67385f60004035dfa_original.pdf", page=1, title="Maker sheet with every display screen")
P.source(
    "PAGE",
    url="https://teenage.engineering/products/tx-6",
    title="Maker's product page: size, weight, display, materials, black edition",
    kind="page",
)
P.source(
    "STORE",
    url="https://teenage.engineering/store/tx-6",
    title="Maker's shop page: aluminium 6063, pu leather back, what is in the box",
    kind="page",
)

T = lambda v, how=None, tol=0.05: photo(v, "TOP", how, tol)
L = lambda v, how=None, tol=0.05: photo(v, "LEFT", how, tol)
V = lambda v, how=None, tol=0.05: photo(v, "FRONT", how, tol)
R = lambda v, how=None, tol=0.05: photo(v, "REAR", how, tol)
B = lambda v, how=None, tol=0.05: photo(v, "BOTTOM", how, tol)
S = lambda v, how=None, tol=0.15: photo(v, "SIDE_R", how, tol)

ALU, IVORY, NAVY, ORANGE, INK = "#c4c4c6", "#d9d4cf", "#1b1922", "#f3591a", "#1a191f"
ALU_M = "aluminium 6063 (maker), CNC milled, fine blasted and natural anodised"

# ---- 2. body ---------------------------------------------------------------------------------------------------------
W = photo(62.5, "TOP", "1797.0 px at 28.75 px/mm, the same in five views; the maker rounds to 62", 0.05)
D = pub(90, "PAGE", "gives the scale of the five pictures; the outline is 2587.2 px in each of them")
H = photo(15.45, "FRONT", "top face above the underside of the leather pad", 0.07)
FOOT = photo(0.45, "LEFT", "the leather pad stands 0.39 (output edge) to 0.48 (left side) out of the body", 0.05)
Wf, Df, Hf, Z0 = float(W), float(D), float(H), float(FOOT)
RC = T(2.75, "corner radius of the outline from above, best fit 2.73", 0.05)
P.identity = dict(
    brand="Teenage Engineering",
    model="TX-6",
    maker="Teenage Engineering AB, Sweden (made in Malaysia, print on the underside)",
    category="mixer",
    decks=0,
    mixer_channels=6,
    year_released=tp(2022, "GN_TOP", "review and first pictures of 2022"),
    status="current",
    colours=["silver (2022)", "black edition (2025)"],
    type_no="TE028AS001 (print on the underside)",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=RC,
    published=dict(
        width_mm=pub(62, "PAGE"),
        depth_mm=pub(90, "PAGE"),
        depth_with_adapter_mm=pub(102, "PAGE"),
        height_mm=pub(23, "PAGE", "with the knobs"),
        weight_kg=pub(0.16, "PAGE"),
    ),
    measured=dict(
        body_height_mm=L(15.0, "underside of the metal to the top face, 431 px"),
        top_edge_chamfer_mm=T(0.22, "flat top face starts 0.22 inside the outline"),
        bottom_edge_chamfer_mm=L(0.24),
        height_to_knob_tops_mm=L(22.95, "leather to knob tops; the maker says 23"),
        height_to_encoder_cap_mm=L(23.5),
        depth_with_adapter_mm=T(102.6, "maker says 102"),
    ),
    feet=dict(
        count=1,
        dia_mm=None,
        note="no feet: the unit lies on its synthetic leather pad, 54.5 x 87.7 mm, 0.45 mm proud of the metal",
    ),
    engine=dict(body_color=ALU, face_color=ALU, top_color="#c6c6c8", legend_color=INK, top_roughness=0.38, top_metalness=1.0),
)
P.materials = [
    dict(
        part="body",
        material="aluminium 6063",
        finish="milled, fine blasted, natural anodised silver, satin with a fine even grain",
        color=ALU,
        src="STORE",
    ),
    dict(
        part="input edge and socket inserts",
        material="ivory plastic moulded into the metal ('2k molding' on the maker's page)",
        finish="matt, very fine grain",
        color=IVORY,
        src="PAGE",
    ),
    dict(
        part="back", material="pu synthetic leather", finish="matt, fine leather grain, blue-black", color="#0a121c", src="STORE"
    ),
    dict(
        part="knobs, fader caps, keys",
        material="aluminium colour, see each piece",
        finish="satin, diamond knurl on knobs and encoder",
        color=ALU,
        src="TOP",
    ),
]
P.specs = dict(
    power="internal battery, usb-c",
    battery_h=pub(8, "PAGE"),
    weight_kg=pub(0.16, "PAGE"),
    display="48 x 64 pixel monochrome (maker)",
    wireless="Bluetooth LE",
    channels=6,
)
P.io = [
    dict(panel="rear", what="3.5 mm stereo input", count=6),
    dict(panel="rear", what="USB-C", count=1),
    dict(panel="front", what="3.5 mm aux output", count=1),
    dict(panel="front", what="3.5 mm cue output / headphone / headset", count=1),
    dict(panel="front", what="6.35 mm main output, takes the 6.35 to 3.5 mm adapter", count=1),
]
P.check("width of the body", W, 62, "PAGE", 1.0)
P.check("height, leather to knob tops", 22.95, 23, "PAGE", 1.0)
P.check("depth with the adapter", 102.6, 102, "PAGE", 1.0)


# ---- helpers ---------------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=8):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def rr(w, d, r, cx=0.0, cy=0.0, n=8):
    "rounded rectangle, clockwise seen from above (y toward the player)"
    r = min(r, w / 2 - 1e-3, d / 2 - 1e-3)
    x, y = w / 2 - r, d / 2 - r
    return (
        arc(cx + x, cy - y, r, -90, 0, n)
        + arc(cx + x, cy + y, r, 0, 90, n)
        + arc(cx - x, cy + y, r, 90, 180, n)
        + arc(cx - x, cy - y, r, 180, 270, n)
    )


off = lambda x, y, z=0.0: [
    round(x - Wf / 2, 3),
    round(y - Df / 2, 3),
    round(z, 3),
]  # a place on the plan -> the axes of a body piece

COL = [5.47 + 7.5 * i for i in range(6)]  # the six channels
XR = 53.98  # the right-hand column
TW = 1.15  # upper wall of the body (est)
WALL = 1.2  # side walls (est)
ZB = Hf - Z0  # 15.0

# ---- 3. pieces: body -------------------------------------------------------------------------------------------------
INS_Z0, INS_Z1, INS_Y, INS_R = 1.66, 14.26, 7.55, 4.4
ins_side = (
    [[-46.5, INS_Z0 - Z0], [-46.5, INS_Z1 - Z0]]
    + [[y - 45, z - Z0] for y, z in arc(INS_Y - INS_R, INS_Z1 - INS_R, INS_R, 90, 0)]
    + [[y - 45, z - Z0] for y, z in arc(INS_Y - INS_R, INS_Z0 + INS_R, INS_R, 0, -90)]
)
SW_Y, SW_Z = 72.52, 7.53
KEYS_X, KEYS_Z, JACK_Z = (16.73, 24.23), 8.01, 8.0
OUT_X = (35.47, 42.99)
MAIN_X, MAIN_Z = 54.02, 8.0
STAD = (33.01, 45.52, 5.37, 10.46)
tocentre = lambda x0, x1: (x0 + x1) / 2
front_hole = lambda x, z, dia: dict(cyl=[dia, 6], at=[round(x - Wf / 2, 3), 42.0, round(z - Z0, 3)], axis=[0, 1, 0], cut=True)
P.part(
    "body",
    "Body, milled from one block",
    "chassis",
    dict(w=W, d=D, h=L(15.0, "metal only, without leather and knobs")),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=RC,
        top_edge_chamfer=T(0.22),
        bottom_edge_chamfer=L(0.24),
        wall=est(WALL, "not visible; 1.0 mm shows round the back plate", 0.4),
        upper_wall=est(TW, "1.19 mm of metal shows above the ivory insert", 0.3),
        back_opening_w=B(60.5),
        back_opening_d=B(88.0),
        back_opening_r=B(1.63),
        back_rim=B(1.0),
    ),
    profile=dict(
        kind="solids",
        base="underside of the metal, 0.45 above the desk",
        c="photo",
        src="TOP+LEFT+FRONT",
        tol=0.07,
        solids=[
            dict(inset=[[0.24, 0], [0, 0.24], [0, 14.78], [0.22, 15.0]], w=Wf, d=Df, r=2.75),
            dict(xy=rr(61.9, 89.4, 2.45), h=3.0, at=[0, 0, ZB - TW], cut=True),
            dict(xy=rr(Wf - 2 * WALL, Df - 2 * WALL, 1.55), h=ZB - TW - 1.0 + 0.5, at=[0, 0, 0.9], cut=True),
            dict(xy=rr(60.5, 88.0, 1.63), h=2.0, at=[-0.03, 0.02, -1.0], cut=True),
            dict(side=ins_side, w=70, cut=True),
            dict(
                box=[STAD[1] - STAD[0], STAD[3] - STAD[2], 6],
                r=2.54,
                at=[tocentre(*STAD[:2]) - Wf / 2, 42.0, tocentre(*STAD[2:]) - Z0],
                axis=[0, 1, 0],
                cut=True,
            ),
            front_hole(KEYS_X[0], KEYS_Z, 3.70),
            front_hole(KEYS_X[1], KEYS_Z, 3.70),
            front_hole(MAIN_X, MAIN_Z, 8.9),
            dict(cyl=[0.63, 6], at=[-29.0, 64.0 - 45, 7.53 - Z0], axis=[-1, 0, 0], cut=True),
            dict(box=[10.85, 3.94, 6], r=0.45, at=[-29.0, SW_Y - 45, SW_Z - Z0], axis=[-1, 0, 0], cut=True),
        ],
    ),
    material=ALU_M,
    colour=ALU,
    finish="satin, very fine blasted grain, crisp 0.22 mm chamfer on the upper edge that catches a bright line",
    detail=[
        "Upper face, side walls and rim are one piece of metal. For the test build the upper wall is a plate of its own ('top_face'), let in just inside the chamfer; join both when modelling.",
        "Rear edge and both rear corners are ivory plastic, flush with the metal (rear_insert); a thin 0.05 mm seam line shows round it.",
        "Right side: plain wall with engraved approval marks, no controls.",
    ],
    refs=[
        ("TOP", "outline and corner radius"),
        ("LEFT", "height, chamfers, openings of the left side"),
        ("FRONT", "output edge"),
        ("HAND", "right side and edge finish in real light"),
    ],
    build=[
        "Rounded box 62.5 x 90 x 15, r 2.75.",
        "Chamfer the upper edge 0.22 and the lower edge 0.24.",
        "Cut every opening of the top (see the places), the output edge, the input edge and the left side.",
        "Open it from below: 60.5 x 88.0, r 1.63.",
    ],
    unknown=["inside of the milled block and wall thickness: no picture of an opened unit was found"],
)
P.part(
    "top_face",
    "Top cover: upper wall of the milled body",
    "plate",
    dict(
        w=T(61.9, "just inside the chamfer; test build only"),
        d=T(89.4),
        h=est(TW, "1.19 mm of metal shows above the ivory insert", 0.3),
        corner_r=T(2.45),
    ),
    look=dict(type="plate"),
    material=ALU_M,
    colour="#c6c6c8",
    finish="satin, very fine blasted grain; dark blue-black printed words",
    detail=["One piece with 'body' on the real unit: no seam."],
    refs=[("TOP", "every opening and word"), ("MR_TOP", "the same in a real photo"), ("SIDE_R", "grain in real light")],
    build=["Cut one opening for every control as listed in the places.", "Give the fader slots their 0.23 mm bevel."],
)
P.part(
    "rear_insert",
    "Input edge insert with both rear corners",
    "panel",
    dict(w=R(62.5), d=L(7.55, "how far it runs along both side walls"), h=R(12.6, "seams at 1.66 and 14.26 above the desk")),
    look=dict(type="panel"),
    dims=dict(
        corner_r_plan=RC,
        end_corner_r=L(4.4, "big round corners of its ends on the side walls, a little squarer than a circle", 0.3),
        end_straight_to_y=L(3.1, tol=0.3),
        jack_mouth_dia=R(4.36, "lead-in cone round every socket"),
        usb_mouth_w=R(9.45),
        usb_mouth_h=R(3.46),
        thickness=est(WALL, "taken as thick as the metal wall", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="its lower seam, 1.66 above the desk; middle of the body in plan",
        c="photo",
        src="REAR+LEFT",
        tol=0.07,
        solids=[
            dict(
                xy=rr(Wf, Df, 2.75),
                holes=[rr(Wf - 2 * WALL, Df - 2 * WALL, 1.55)],
                h=20,
                at=[0, 0, -3],
                within=dict(side=[[y, round(z - (INS_Z0 - Z0), 3)] for y, z in ins_side], w=70),
            ),
        ]
        + [
            dict(
                rz=[[1.9, 0], [1.9, 2.2], [2.18, 2.51], [2.18, 4], [0, 4], [0, 0]],
                at=[round(x - Wf / 2, 3), -42.49, JACK_Z - INS_Z0],
                axis=[0, -1, 0],
                cut=True,
            )
            for x in COL
        ]
        + [
            dict(box=[8.6, 2.8, 6], r=1.39, at=[XR - Wf / 2, -42.0, JACK_Z - INS_Z0], axis=[0, -1, 0], cut=True),
            dict(
                inset=[[0.47, 0], [0.45, 0.3], [0, 0.65], [0, 3]],
                w=9.45,
                d=3.46,
                r=1.72,
                at=[XR - Wf / 2, -44.4, JACK_Z - INS_Z0],
                axis=[0, -1, 0],
                cut=True,
            ),
            dict(box=[24.13, 0.99, 6], r=0.49, at=[45.335 - Wf / 2, -42.0, 12.005 - INS_Z0], axis=[0, -1, 0], cut=True),
        ],
    ),
    material="ivory plastic (polycarbonate or ABS, est), moulded into the metal body",
    colour=IVORY,
    finish="matt, very fine grain, lets a little light through ('diffused overmold', maker)",
    detail=[
        "Flush with the metal all round; the ends on the left and right wall are half ovals.",
        "Holes for six 3.5 mm sockets and one USB-C socket with soft lead-in cones.",
        "A metal bar shows through it above sockets 5, 6 and USB (rear_bar).",
        "Black figures 1 to 6 below the sockets, USB in a black box with rounded corners.",
    ],
    printed="1 2 3 4 5 6, USB",
    refs=[
        ("REAR", "whole edge straight on"),
        ("LEFT", "its end on the side wall"),
        ("MR_REAR", "the same in a real photo"),
        ("CLOSE_IN", "corner and surface close up"),
        ("GN_REAR", "real photo"),
    ],
    build=[
        "Take the outer skin of the body between z 1.66 and 14.26 from the rear edge to y 7.55, round its ends with r 4.4.",
        "Cut the seven sockets with their cones and the slot for the metal bar.",
    ],
    unknown=["thickness", "how it is keyed into the metal"],
)
P.part(
    "rear_bar",
    "Metal bar in the input edge",
    "strip",
    dict(w=R(24.13), d=est(WALL, "as thick as the wall", 0.4), hgt=R(0.99)),
    look=dict(type="strip"),
    dims=dict(end_r=R(0.495)),
    profile=dict(
        kind="solids",
        base="its own middle, on the wall",
        c="photo",
        src="REAR",
        tol=0.05,
        solids=[dict(box=[24.13, 0.99, WALL], r=0.49, at=[0, 0, -WALL])],
    ),
    material=ALU_M,
    colour="#a9a9ab",
    finish="satin metal like the body, thin dark seam round it",
    detail=["Both ends fully round. Flush with the ivory insert. It is metal of the body that shows through the plastic."],
    refs=[("REAR", "place and size"), ("MR_REAR", "real photo"), ("GN_REAR", "real photo")],
    build=["Bar 24.13 x 0.99 with round ends, flush."],
    unknown=["what it is for (the maker does not say)"],
)
P.part(
    "front_insert",
    "Insert for the two 3.5 mm outputs",
    "panel",
    dict(w=V(12.51), d=est(WALL, "as thick as the wall", 0.4), hgt=V(5.1)),
    look=dict(type="panel"),
    dims=dict(end_r=V(2.55), hole_dia=V(3.66), mouth_dia=V(4.02, "lead-in edge")),
    profile=dict(
        kind="solids",
        base="its own middle, on the wall",
        c="photo",
        src="FRONT",
        tol=0.07,
        solids=[dict(box=[12.51, 5.1, WALL], r=2.54, at=[0, 0, -WALL])]
        + [
            dict(
                rz=[[1.84, 0], [1.84, 2.0], [2.01, 2.2], [2.01, 4], [0, 4], [0, 0]],
                at=[round(x - tocentre(*STAD[:2]), 3), round(-(JACK_Z - tocentre(*STAD[2:])), 3), -2.2],
                cut=True,
            )
            for x in OUT_X
        ],
    ),
    material="ivory plastic, moulded into the metal",
    colour=IVORY,
    finish="matt, very fine grain",
    detail=["Stadium shape with round ends, flush with the metal."],
    refs=[("FRONT", "place and size"), ("MM_KEYS", "real close-up"), ("GN_FR", "real photo without plugs")],
    build=["Stadium 12.51 x 5.1, two holes 7.52 apart."],
)
P.part(
    "main_ring",
    "Ring round the 6.35 mm main output",
    "ring",
    dict(dia=photo(8.9, "MR_ADAPT", "ivory ring in the wall, first reading", 0.4), h=est(WALL, "as thick as the wall", 0.4)),
    look=dict(type="ring"),
    dims=dict(bore_dia=photo(6.6, "MR_ADAPT", "first reading", 0.4)),
    profile=dict(
        kind="solids",
        base="the wall",
        c="photo",
        src="MR_ADAPT",
        tol=0.4,
        solids=[dict(rz=[[3.3, -WALL], [4.45, -WALL], [4.45, 0], [3.55, 0], [3.3, -0.25], [3.3, -WALL]])],
    ),
    material="ivory plastic, moulded into the metal",
    colour=IVORY,
    finish="matt",
    refs=[
        ("MR_ADAPT", "ring with the adapter pulled out"),
        ("GN_FR", "ring from the front right"),
        ("GN_FL", "ring from the front left"),
    ],
    build=["Flat ring, flush with the output edge."],
)

# ---- sockets ---------------------------------------------------------------------------------------------------------
P.part(
    "jack_35",
    "3.5 mm stereo socket",
    "socket",
    dict(dia=R(3.78, "dark hole in the wall"), protrude=est(0.0, "sits behind the wall, nothing stands out", 0.1)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(
        bore_dia=tp(3.58, "std:jack_3_5_plain_samesky_sj1_353", "usual bore of such a socket"),
        depth_seen=est(12, "a 3.5 mm plug is 14 mm long", 2),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="REAR",
        tol=0.1,
        solids=[
            dict(rz=[[1.79, -12], [3.0, -12], [3.0, -WALL], [1.79, -WALL], [1.79, -12]], colour="#0b0b0c"),
            dict(cyl=[6.0, 0.4], at=[0, 0, -12.4], colour="#050506"),
            dict(box=[0.5, 0.9, 1.6], r=0.1, at=[-1.35, -1.15, -4.5], colour="#a5562a", metal=True),
        ],
    ),
    material="black plastic socket, gold or copper coloured spring contact visible inside",
    colour="#0b0b0c",
    finish="matt black bore",
    detail=["A copper coloured contact shows at the upper outer side of the bore in the picture of the input edge."],
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[("REAR", "six sockets straight on"), ("FRONT", "two sockets straight on"), ("GN_REAR", "real photo")],
    build=["Black tube, bore 3.58, behind the ivory insert."],
    unknown=["maker and type of the socket"],
)
P.part(
    "jack_635",
    "6.35 mm main output socket",
    "socket",
    dict(dia=photo(6.6, "MR_ADAPT", "bore in the ring, first reading", 0.4), protrude=est(0.0, "sits behind the wall", 0.1)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        bore_dia=tp(6.35, "std:jack_6_35_enclosed_switchcraft_hidjax", "nominal size of the plug"),
        depth_seen=est(28, "a 6.35 mm plug is 31 mm long", 4),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="MR_ADAPT",
        tol=0.4,
        solids=[
            dict(rz=[[3.25, -28], [4.6, -28], [4.6, -WALL], [3.25, -WALL], [3.25, -28]], colour="#0b0b0c"),
            dict(cyl=[9.0, 0.4], at=[0, 0, -28.4], colour="#050506"),
        ],
    ),
    material="black plastic socket",
    colour="#0b0b0c",
    finish="matt black bore",
    standard="jack_6_35_enclosed_switchcraft_hidjax",
    refs=[("MR_ADAPT", "socket with the plug pulled out"), ("GN_FR", "real photo"), ("GN_FL", "real photo")],
    build=["Black tube behind the ring."],
    unknown=["maker and type of the socket"],
)
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(w=R(8.52, "opening in the insert"), hgt=R(2.73), protrude=est(0.0, "sits behind the wall", 0.1)),
    look=dict(type="socket", style="usb_c"),
    dims=dict(
        opening_w=tp(8.34, "std:usb_c_receptacle"),
        opening_h=tp(2.56, "std:usb_c_receptacle"),
        tongue_w=tp(6.7, "std:usb_c_receptacle"),
        tongue_h=tp(0.7, "std:usb_c_receptacle"),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="REAR",
        tol=0.1,
        solids=[
            dict(xy=rr(8.94, 3.16, 1.57), holes=[rr(8.34, 2.56, 1.27)], h=6.0, at=[0, 0, -7.2], colour="#8f9093", metal=True),
            dict(box=[8.9, 3.1, 0.3], r=1.5, at=[0, 0, -7.4], colour="#0b0b0c"),
            dict(box=[6.7, 0.7, 5.6], r=0.1, at=[0, 0, -7.2], colour="#141415"),
        ],
    ),
    material="steel shell, black tongue",
    colour="#8f9093",
    finish="dark inside in every picture",
    standard="usb_c_receptacle",
    refs=[("REAR", "straight on"), ("MR_REAR", "real photo"), ("CLOSE_IN", "close-up")],
    build=["Shell and tongue of the standard USB-C receptacle behind the insert."],
)

# ---- knobs -----------------------------------------------------------------------------------------------------------
KNOB_H = L(7.48, "top face to knob top", 0.05)
KR = 3.86 / 2
knob_rz = [[0, 0], [KR - 0.05, 0], [KR, 0.05], [KR, 3.24], [KR - 0.03, 3.27], [KR - 0.03, 7.42], [KR - 0.10, 7.48], [0, 7.48]]
bowl = (
    [[0.0, -0.5]]
    + [
        [round(1.03 * math.sin(math.radians(a)), 3), round(0.52 - 1.02 * math.cos(math.radians(a)), 3)]
        for a in (10, 20, 30, 40, 50, 60)
    ]
    + [[0.895, 0.1], [0, 0.1]]
)


def knob(id, name, colour, word, row):
    solids = [
        dict(rz=knob_rz, metal=True, colour=ALU),
        dict(rz=[[0, 6.9], [0.895, 6.9], [0.895, 8], [0, 8]], cut=True),
        dict(box=[0.52, 1.6, 1.0], r=0.02, at=[0, -1.25, 7.48 - 0.33], cut=True),
        dict(
            rz=[[0, 6.2], [0.9, 6.2], [0.9, 7.44], [0.86, 7.44], [0.80, 7.26], [0.62, 7.08], [0.35, 6.98], [0, 6.95]],
            colour=colour,
        ),
        dict(box=[0.525, 1.12, 0.32], r=0.02, at=[0, -1.36, 6.84], colour=colour),
    ]
    P.part(
        id,
        name,
        "knob",
        dict(dia=T(3.86, "silhouette in the left and front view"), h=KNOB_H, top_dia=T(3.66, "flat ring")),
        look=dict(type="knob", style="alu", cap_color=ALU, body_color=ALU, pointer_color=colour),
        dims=dict(
            smooth_h=L(3.27, "smooth shank below, knurl above"),
            knurl_h=L(4.2),
            dish_dia=T(1.79, "round bowl in the top"),
            dish_depth=est(0.55, "the bowl is shaded like the cap of a ball; no side view into it", 0.25),
            pointer_w=T(0.52),
            pointer_len=T(1.04, "from the bowl to the rim"),
            pointer_depth=L(0.33, "notch in the rim seen from behind"),
        ),
        profile=dict(kind="solids", base="top face of the unit", c="photo", src="LEFT+TOP", tol=0.05, solids=solids),
        material="aluminium coloured metal or metallised sleeve with a coloured plastic core (est)",
        colour=ALU,
        finish=f"satin metal, crossed diamond knurl on the upper 4.2 mm; bowl and pointer groove {word}, matt",
        detail=[
            "Crossed (diamond) knurl: two sets of V grooves that cross; the rim shows about 48 teeth from above (to be counted).",
            "The coloured core shows in the round bowl and in the straight pointer groove that runs from the bowl through the rim.",
            "All 18 knobs have the same shape; only the colour of the core changes by row.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual small pot; the maker shows no scale", 20)),
        mount="pushed on the shaft of a pot below the top face (est)",
        refs=[
            ("LEFT", "side outline and knurl"),
            ("TOP", "bowl and pointer"),
            ("SIDE_R", "knurl and bowl close up in real light"),
            ("CLOSE_IN", "knurl close up"),
            ("GN_LEFT", "real photo from the side"),
        ],
        build=[
            "Turn the profile.",
            "Knurl the upper 4.2 mm.",
            "Sink the bowl, cut the pointer groove, fill both with the coloured core.",
        ],
        unknown=["shaft and bore", "metal or metallised plastic"],
        same_as=None if row == 1 else "knob_upper",
    )


knob("knob_upper", "Upper knob (blue-black core)", NAVY, "blue-black", 1)
knob("knob_middle", "Middle knob (orange core)", ORANGE, "orange", 2)
knob("knob_lower", "Lower knob (ivory core)", "#e7ddd4", "ivory", 3)

ER = 7.44 / 2
P.part(
    "encoder_knob",
    "Encoder knob",
    "encoder",
    dict(dia=T(7.44), h=L(8.04, "top face to the top of the ivory cap"), top_dia=T(6.24, "ivory cap")),
    look=dict(type="encoder", style="alu", cap_color=IVORY, body_color=ALU),
    dims=dict(
        collar_dia=L(6.23),
        collar_h=L(0.30),
        body_h=L(7.42, "top of the metal ring"),
        smooth_to_h=L(3.25),
        knurl_h=L(4.17),
        cap_dia=T(6.24),
        cap_above_ring=L(0.62),
    ),
    profile=dict(
        kind="solids",
        base="top face of the unit",
        c="photo",
        src="LEFT+TOP",
        tol=0.05,
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [3.115, 0],
                    [3.115, 0.33],
                    [ER - 0.07, 0.33],
                    [ER, 0.40],
                    [ER, 3.22],
                    [ER - 0.03, 3.25],
                    [ER - 0.03, 7.34],
                    [ER - 0.10, 7.42],
                    [3.2, 7.42],
                    [3.2, 7.2],
                    [0, 7.2],
                ],
                metal=True,
                colour=ALU,
            ),
            dict(rz=[[0, 7.0], [3.12, 7.0], [3.12, 7.84], [3.06, 7.98], [2.92, 8.04], [0, 8.04]], colour=IVORY),
        ],
    ),
    material="aluminium coloured ring with an ivory plastic cap",
    colour=ALU,
    finish="satin metal, crossed diamond knurl on the upper 4.2 mm; cap matt ivory",
    detail=[
        "Pressing it is a second function (guide).",
        "The cap is flat with a soft 0.2 mm edge and stands 0.62 out of the ring.",
    ],
    motion=dict(kind="rotate", axis="z", endless=True, press_mm=est(0.5, "usual push of a small encoder", 0.3)),
    mount="on the shaft of an encoder below the top face (est)",
    refs=[
        ("LEFT", "side outline"),
        ("TOP", "cap and ring"),
        ("SIDE_R", "real light, close up"),
        ("CLOSE_IN", "close-up"),
        ("GUIDE", "turn and press"),
    ],
    build=["Turn the profile.", "Knurl the upper part.", "Set the ivory cap in."],
    unknown=["shaft and bore", "steps per turn"],
)
P.part(
    "encoder_disc",
    "Split disc round the encoder",
    "ring",
    dict(dia=T(12.29, "inner side of the dark gap"), h=est(1.0, "only its upper face shows", 0.5)),
    look=dict(type="ring"),
    dims=dict(
        opening_dia=T(12.49, "outer side of the dark gap"),
        hole_dia=est(6.5, "just wider than the collar of the knob, hidden under it", 0.4),
        split_w=T(0.1, "two straight dark lines"),
    ),
    profile=dict(
        kind="solids",
        base="its underside, the upper face is flush with the top",
        c="photo",
        src="TOP",
        tol=0.06,
        solids=[
            dict(rz=[[3.25, 0], [6.145, 0], [6.145, 0.94], [6.085, 1.0], [3.25, 1.0], [3.25, 0]]),
            dict(box=[0.1, 14, 0.3], at=[0, 0, 0.85], turn=45, cut=True),
        ],
    ),
    material=ALU_M,
    colour="#b9b9bb",
    finish="satin metal like the top, bright thin edge",
    detail=[
        "Two half discs: the straight split runs through the middle at 45 degrees, from the upper right to the lower left as seen from above.",
        "A dark gap of 0.1 mm runs round it.",
    ],
    refs=[
        ("TOP", "disc, gap and split line"),
        ("SIDE_R", "real light, close up"),
        ("CLOSE_IN", "close-up"),
        ("GUIDE", "line drawing of the encoder"),
    ],
    build=["Disc 12.29 in a hole 12.49, flush.", "Split it at 45 degrees with a 0.1 mm line."],
    unknown=["what it hides (probably the nut of the encoder)"],
)

# ---- display ---------------------------------------------------------------------------------------------------------
P.part(
    "display_glass",
    "Display window",
    "display",
    dict(w=T(9.94, "inner outline"), d=T(13.72), h=est(0.8, "usual cover glass", 0.4)),
    look=dict(type="display", style="oled", screen="oled_mono"),
    dims=dict(
        opening_w=T(10.3),
        opening_d=T(14.1),
        opening_corner_r=T(1.45),
        corner_r=T(1.35),
        pixels_w=pub(48, "PAGE"),
        pixels_h=pub(64, "PAGE"),
    ),
    profile=dict(
        kind="solids",
        base="its underside",
        c="photo",
        src="TOP",
        tol=0.07,
        solids=[dict(inset=[[0, 0], [0, 0.72], [0.08, 0.8]], w=9.94, d=13.72, r=1.35)],
    ),
    material="black glass or clear plastic over an OLED (est)",
    colour="#07080b",
    finish="glossy black, light blue-white pixels when on",
    light=None,
    detail=[
        "48 x 64 pixel monochrome, portrait format. Off = plain glossy black.",
        "Our own generic drawing goes on it, never the maker's screens.",
    ],
    refs=[
        ("TOP", "outline and corner"),
        ("CLOSE_D", "edge and glass close up"),
        ("CLOSE_IN", "close-up"),
        ("MR_TOP", "real photo, on"),
        ("SCREENS", "how the picture is built from dots"),
    ],
    build=["Opening 10.3 x 14.1, r 1.45.", "Glass 9.94 x 13.72 just below the top face."],
    unknown=["type of the display"],
)

# ---- lights ----------------------------------------------------------------------------------------------------------
P.part(
    "light_guide",
    "Light guide of a level or track light",
    "led",
    dict(dia=T(0.63, "36 holes, 0.62 to 0.64", 0.03), h=est(1.1, "as deep as the wall", 0.4)),
    look=dict(type="led"),
    dims=dict(opening_dia=T(0.63, tol=0.03)),
    profile=dict(
        kind="solids",
        base="its underside, its face flush or a hair below the top",
        c="photo",
        src="TOP",
        tol=0.05,
        solids=[dict(cyl=[0.62, 1.1])],
    ),
    material="clear or milky light guide (est)",
    colour="#8e8e90",
    finish="grey when off; lights green, red or orange",
    light=dict(colour="#38e04c", off="#8e8e90", also=["#ff2a1c"], where="whole face"),
    detail=[
        "Five in a row above every fader (level) and one above every track key.",
        "Green light in the maker's black pictures, red in review photos of recording and mute states.",
    ],
    refs=[("TOP", "36 places"), ("MR_FADER", "lit red in a real photo"), ("BCLOSE", "lit green"), ("SIDE_R", "off, real light")],
    build=["Hole 0.63, fill flush."],
)
P.part(
    "light_side",
    "Light guide of the power light",
    "led",
    dict(dia=L(0.63), h=est(1.1, "as deep as the wall", 0.4)),
    look=dict(type="led"),
    profile=dict(
        kind="solids", base="the wall face", c="photo", src="LEFT", tol=0.05, solids=[dict(cyl=[0.62, 1.1], at=[0, 0, -1.1])]
    ),
    material="clear or milky light guide (est)",
    colour="#8e8e90",
    finish="grey when off, green when on",
    light=dict(colour="#38e04c", off="#8e8e90"),
    refs=[("LEFT", "place"), ("GN_LEFT", "lit green"), ("CLOSE_SW", "lit"), ("MM_SWITCH", "real photo")],
    build=["Hole 0.63 in the left wall, fill flush."],
)

# ---- faders ----------------------------------------------------------------------------------------------------------
SL0, SL1 = 51.18, 73.81
P.part(
    "fader_slot",
    "Fader slot with bevelled edge",
    "fader_slot",
    dict(w=T(2.77, "outer edge of the bevel"), d=T(22.63), h=est(TW, "as thick as the upper wall", 0.3)),
    look=dict(type="fader_slot"),
    dims=dict(
        through_w=T(1.40, "black slit, the walls step or slope in below the bevel"),
        bevel_w=T(0.23),
        inner_edge_w=T(2.26),
        floor_below_top=est(1.0, "not visible", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="underside of the upper wall",
        c="photo",
        src="TOP",
        tol=0.06,
        solids=[
            dict(xy=rr(2.78, 22.64, 0.3), h=TW),
            dict(
                inset=[[0.685, -0.2], [0.685, TW - 0.95], [0.255, TW - 0.90], [0.23, TW - 0.20], [0.0, TW], [0.0, TW + 0.3]],
                w=2.77,
                d=22.63,
                r=1.384,
                cut=True,
            ),
        ],
    ),
    material=ALU_M,
    colour="#bfbfc1",
    finish="satin metal, bright bevel; inside black",
    detail=["Milled into the top: one piece with the body on the real unit. Both ends fully round.", "The slit below is black."],
    refs=[
        ("TOP", "slot from above"),
        ("MR_FADER", "real close-up"),
        ("CLOSE_SW", "close-up at an angle"),
        ("BCLOSE", "close-up, black edition"),
    ],
    build=["Mill a stadium 2.77 x 22.63 with a 0.23 bevel.", "Black slit 1.4 wide in its floor."],
    unknown=["depth of the step"],
)
P.part(
    "slot_floor",
    "Black floor below a fader slot",
    "panel",
    dict(w=est(4.0, "wider than the slit, hidden", 1), d=est(24.0, "longer than the slit, hidden", 1), h=est(0.3, "hidden", 0.2)),
    look=dict(type="panel"),
    material="black plastic of the slide pot (est)",
    colour="#0a0a0b",
    finish="matt black",
    refs=[("TOP", "black slit"), ("MR_FADER", "black slit in a real photo")],
    build=["Black plate 2 mm below the top face."],
    unknown=["everything: only seen as black"],
)
P.part(
    "fader_carriage",
    "Slider carriage seen in the slot",
    "other",
    dict(w=T(1.4), d=T(4.4, "from y 70.3 to behind the cap", 0.4), h=est(0.5, "hidden", 0.3)),
    look=dict(type="other"),
    material="brown-grey plastic of the slide pot (est)",
    colour="#474546",
    finish="matt",
    refs=[("TOP", "seen behind each cap in the slot"), ("MR_FADER", "real close-up")],
    build=["Small block that moves with the cap."],
    unknown=["its length below the cap"],
)
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(cap=dict(w=T(2.20), d=T(2.20), h=L(1.64, "above the top face"), color=ALU, line=False)),
    look=dict(type="channel_fader", style="alu"),
    dims=dict(cap_dia=T(2.20), top_dia=T(1.70, "flat, 1.60 to 1.77", 0.08), straight_to_h=L(1.42), chamfer=L(0.22)),
    profile=dict(
        kind="revolve",
        rz=[[0, -0.9], [1.1, -0.9], [1.1, 1.42], [0.86, 1.64], [0, 1.64]],
        base="top face of the unit",
        c="photo",
        src="LEFT+TOP",
        tol=0.05,
    ),
    material="aluminium or metallised plastic (est)",
    colour=ALU,
    finish="satin metal, small bevel on the upper edge",
    detail=["A plain round pin; no line and no pointer."],
    motion=dict(kind="slide", axis="y", travel_mm=T(20.0, "between the two ends of the slot")),
    mount="on the lever of a 20 mm slide pot (est)",
    refs=[
        ("TOP", "plan"),
        ("LEFT", "height above the top"),
        ("CLOSE_SW", "close-up"),
        ("MR_FADER", "real close-up"),
        ("BCLOSE", "close-up, black edition"),
    ],
    build=["Pin 2.20 dia, 1.64 out of the top, 0.22 bevel."],
    unknown=["how far it reaches into the slot"],
)

# ---- keys ------------------------------------------------------------------------------------------------------------
KH = L(0.92, "above the top face, the same for all keys on the top", 0.04)
P.part(
    "track_key",
    "Track key",
    "button",
    dict(w=T(2.40, tol=0.08), d=T(5.88), h=KH),
    look=dict(type="button", style="alu", cap_color="#b9b9bb"),
    dims=dict(
        opening_w=T(2.62),
        opening_d=T(6.14),
        opening_corner_r=T(0.67),
        corner_r=T(0.56),
        flat_w=T(2.03),
        flat_d=T(5.53),
        flat_r=T(0.32),
    ),
    profile=dict(
        kind="solids",
        base="top face of the unit",
        c="photo",
        src="LEFT+TOP",
        tol=0.05,
        solids=[dict(inset=[[0, -0.6], [0, 0.70], [0.09, 0.82], [0.14, 0.89], [0.185, 0.92]], w=2.40, d=5.88, r=0.56)],
    ),
    material="aluminium coloured, metal or metallised plastic (est)",
    colour="#b9b9bb",
    finish="satin metal like the body, soft edge",
    detail=["No mark on it; the light above it belongs to it.", "Dark gap of 0.1 mm all round."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "small dome switch", 0.2)),
    refs=[
        ("TOP", "plan"),
        ("LEFT", "height and edge"),
        ("MR_FADER", "real close-up"),
        ("MM_KEYS", "real close-up"),
        ("CLOSE_SW", "close-up"),
    ],
    build=["Rounded bar 2.40 x 5.88, 0.92 high, soft upper edge."],
)
fx_rz = [[0, -0.6], [4.94, -0.6], [4.94, 0.62], [4.87, 0.75], [4.80, 0.82], [4.70, 0.89], [4.55, 0.92], [0, 0.92]]


def fx(id, name, colour, field, bars, word):
    x0, y0, x1, y1 = field
    cx, cy = XR, 56.27 if id == "fx1_key" else 68.75
    solids = [
        dict(rz=fx_rz, metal=True, colour="#b0b0b2"),
        dict(box=[x1 - x0, y1 - y0, 0.03], r=0.47, at=[tocentre(x0, x1) - cx, tocentre(y0, y1) - cy, 0.915], colour=colour),
    ]
    solids += [
        dict(box=[c - a, d - b, 0.03], r=0.02, at=[tocentre(a, c) - cx, tocentre(b, d) - cy, 0.93], metal=True, colour="#c0c0c2")
        for a, b, c, d in bars
    ]
    P.part(
        id,
        name,
        "button",
        dict(dia=T(9.88), h=KH),
        look=dict(type="button", style="alu", cap_color="#b0b0b2"),
        dims=dict(
            opening_dia=T(10.05),
            flat_dia=T(9.4),
            field_w=T(7.21),
            field_h=T(3.11),
            field_r=T(0.47),
            bar_w=T(0.25),
            bar_len=T(1.95),
        ),
        profile=dict(
            kind="solids",
            base="top face of the unit",
            c="photo",
            src="LEFT+TOP",
            tol=0.05,
            solids=[{k: ([round(v, 3) for v in q] if k == "at" else q) for k, q in s.items()} for s in solids],
        ),
        material="aluminium coloured, metal or metallised plastic (est)",
        colour="#b0b0b2",
        finish=f"satin metal, soft edge, {word} field flush with the face, matt",
        printed="I" if id == "fx1_key" else "II",
        detail=[
            f"{word.capitalize()} field 7.21 x 3.11, r 0.47; the sign is left open in it, so the metal shows as {'one bar' if id == 'fx1_key' else 'two bars'}."
        ],
        motion=dict(kind="press", axis="z", travel_mm=est(0.3, "small dome switch", 0.2)),
        refs=[
            ("TOP", "plan, field and sign"),
            ("LEFT", "height and edge"),
            ("SIDE_R", "real light, close up"),
            ("MR_ADAPT", "real photo"),
            ("GUIDE", "name of the key"),
        ],
        build=["Disc 9.88 dia, 0.92 high, soft edge.", "Colour field flush in the face."],
        unknown=["printed or moulded-in field"],
        same_as=None if id == "fx1_key" else "fx1_key",
    )


FX1F, FX2F = (50.34, 54.76, 57.55, 57.87), (50.35, 67.15, 57.57, 70.27)
fx("fx1_key", "FX I key", NAVY, FX1F, [(53.80, 55.33, 54.06, 57.30)], "blue-black")
fx("fx2_key", "FX II key", ORANGE, FX2F, [(53.28, 67.74, 53.52, 69.68), (54.41, 67.74, 54.66, 69.68)], "orange")
P.part(
    "shift_key",
    "Shift key",
    "button",
    dict(w=T(9.88), d=T(4.88, tol=0.08), h=KH),
    look=dict(type="button", style="alu", cap_color="#aeaeb0"),
    dims=dict(
        opening_w=T(10.07),
        opening_d=T(5.06),
        opening_corner_r=T(0.76),
        corner_r=T(0.66),
        flat_w=T(9.50),
        flat_d=T(4.49),
        flat_r=T(0.47),
        dot_dia=T(1.42),
    ),
    profile=dict(
        kind="solids",
        base="top face of the unit",
        c="photo",
        src="TOP+LEFT",
        tol=0.05,
        solids=[
            dict(
                inset=[[0, -0.6], [0, 0.70], [0.09, 0.82], [0.14, 0.89], [0.19, 0.92]],
                w=9.88,
                d=4.88,
                r=0.66,
                metal=True,
                colour="#aeaeb0",
            ),
            dict(cyl=[1.42, 0.03], at=[0, 0.02, 0.915], colour="#e4e4e4"),
        ],
    ),
    material="aluminium coloured, metal or metallised plastic (est)",
    colour="#aeaeb0",
    finish="satin metal, soft edge, light dot in the middle",
    detail=["White-grey dot 1.42 mm in the middle."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "small dome switch", 0.2)),
    refs=[("TOP", "plan and dot"), ("SIDE_R", "real light"), ("MM_KEYS", "real close-up"), ("MR_ADAPT", "real photo")],
    build=["Rounded bar 9.88 x 4.88, 0.92 high.", "Dot in the middle."],
)
P.part(
    "edge_key",
    "Aux and cue key",
    "button",
    dict(dia=V(3.48), protrude=V(0.98, "0.97 to 1.0 out of the output edge")),
    look=dict(type="button", style="alu", cap_color="#b4b4b6"),
    dims=dict(hole_dia=V(3.70), flat_dia=V(3.18), edge=V(0.2)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="TOP+FRONT",
        tol=0.06,
        solids=[dict(rz=[[0, -0.6], [1.74, -0.6], [1.74, 0.78], [1.70, 0.88], [1.59, 0.98], [0, 0.98]])],
    ),
    material="aluminium coloured, metal or metallised plastic (est)",
    colour="#b4b4b6",
    finish="satin metal, soft edge",
    motion=dict(kind="press", axis="y", travel_mm=est(0.3, "small dome switch", 0.2)),
    refs=[
        ("FRONT", "straight on"),
        ("TOP", "how far they stand out"),
        ("MM_KEYS", "real close-up"),
        ("GN_FRONT", "real photo"),
        ("CLOSE_SW", "aux key close up"),
    ],
    build=["Pin 3.48 dia, 0.98 out of the wall, soft edge."],
)

# ---- power switch ----------------------------------------------------------------------------------------------------
P.part(
    "switch_well",
    "Well of the power switch",
    "panel",
    dict(w=L(10.85), d=est(3.0, "not visible", 1), hgt=L(3.94)),
    look=dict(type="panel"),
    dims=dict(corner_r=L(0.45, tol=0.15)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="LEFT",
        tol=0.1,
        solids=[
            dict(xy=rr(12.0, 5.0, 0.6), holes=[rr(10.85, 3.94, 0.45)], h=1.6, at=[0, 0, -2.8]),
            dict(box=[12.0, 5.0, 0.2], r=0.6, at=[0, 0, -3.0]),
        ],
    ),
    material="dark plastic behind the wall (est)",
    colour="#151517",
    finish="matt dark",
    refs=[("LEFT", "opening"), ("GN_LEFT", "real photo"), ("CLOSE_SW", "close-up")],
    build=["Dark pocket behind the opening 10.85 x 3.94."],
    unknown=["depth"],
)
P.part(
    "power_lever",
    "Power switch lever",
    "lever",
    dict(w=L(10.0, "along the side", 0.2), hgt=L(1.6, "thickness", 0.15), protrude=V(3.15)),
    look=dict(type="switch", style="lever", cap_color=IVORY),
    dims=dict(
        tip_z_on=V(9.31, "middle of its outer end, up"),
        tip_z_off=L(6.92, "middle of its outer end, down"),
        tilt_deg=V(19.5, "up or down from level", 1.5),
        outer_corner_r=T(1.0, tol=0.15),
    ),
    profile=dict(
        kind="solids",
        base="the wall face, lever level",
        c="photo",
        src="FRONT+TOP+LEFT",
        tol=0.15,
        solids=[
            dict(
                xy=[[-5.0, 3.0], [5.0, 3.0], [5.0, -2.15]]
                + [
                    [round(4.0 + math.cos(math.radians(a)), 3), round(-2.15 - math.sin(math.radians(a)), 3)]
                    for a in (15, 30, 45, 60, 75, 90)
                ]
                + [
                    [round(-4.0 - math.cos(math.radians(a)), 3), round(-2.15 - math.sin(math.radians(a)), 3)]
                    for a in (90, 75, 60, 45, 30, 15)
                ]
                + [[-5.0, -2.15]],
                h=1.6,
                at=[0, 0, 0],
            )
        ],
    ),
    material="ivory plastic",
    colour="#e4dfda",
    finish="matt, all edges softly rounded",
    detail=[
        "A flat paddle that tips up (on) or down (off) by about 19.5 degrees round a level axis just inside the wall.",
        "Its two outer corners are rounded with r 1.0, the outer edge is softly rounded.",
    ],
    motion=dict(kind="toggle", axis="y", positions=2, throw_deg=V(39, "from down to up", 3)),
    refs=[
        ("LEFT", "straight on, switched off"),
        ("FRONT", "from the end, switched on"),
        ("TOP", "outline from above"),
        ("CLOSE_SW", "close-up"),
        ("GN_LEFT", "real photo"),
        ("GUIDE", "switched on"),
    ],
    build=["Paddle 10 x 1.6, 3.15 out of the wall, outer corners r 1.0.", "Tip it up by 19.5 degrees for 'on'."],
    unknown=["how it is held inside"],
)

# ---- underside -------------------------------------------------------------------------------------------------------
P.part(
    "leather_pad",
    "Leather pad: the unit lies on it",
    "foot",
    dict(w=B(54.54), d=B(87.71), h=photo(1.45, "LEFT", "0.45 out of the metal; the rest sits in the opening (est)", 0.4)),
    look=dict(type="foot"),
    dims=dict(stands_out=L(0.45), bevel_w=B(2.0, "1.6 to 2.4 on all four sides", 0.4), corner_r=B(1.49)),
    profile=dict(
        kind="solids",
        base="the desk",
        c="photo",
        src="BOTTOM+LEFT",
        tol=0.2,
        solids=[dict(inset=[[2.0, 0], [0.5, 0.25], [0.05, 0.7], [0, 1.45]], w=54.54, d=87.71, r=1.49)],
    ),
    material="pu synthetic leather on a plate (maker: 'pu leather back')",
    colour="#0a121c",
    finish="matt, fine leather grain, soft pillow edge",
    detail=["Pillow edge: it slopes down over 1.6 to 2.4 mm on every side.", "No feet: the pad itself lies on the desk."],
    refs=[
        ("BOTTOM", "outline and edge"),
        ("GN_BOTTOM", "real photo"),
        ("OP_BOTTOM", "real photo, used"),
        ("STORE", "'pu leather back'"),
    ],
    build=["Pad 54.54 x 87.71, 0.45 out of the metal, soft edge."],
    unknown=["thickness of the plate behind it"],
)
P.part(
    "back_strip",
    "Metal strip of the back plate",
    "plate",
    dict(w=B(5.61), d=B(87.71), h=est(1.0, "only its face shows", 0.4)),
    look=dict(type="plate"),
    dims=dict(corner_r=B(1.49), screw_hole_dia=B(2.83)),
    profile=dict(
        kind="solids",
        base="its face, level with the underside of the metal",
        c="photo",
        src="BOTTOM",
        tol=0.07,
        solids=[
            dict(
                xy=arc(1.315, -42.365, 1.49, -90, 0) + arc(1.315, 42.365, 1.49, 0, 90) + [[-2.805, 43.855], [-2.805, -43.855]],
                h=1.0,
            ),
            dict(cyl=[2.83, 3], at=[-0.045, -32.185, -1], cut=True),
            dict(cyl=[2.83, 3], at=[-0.045, 32.215, -1], cut=True),
        ],
    ),
    material=ALU_M,
    colour="#b3b3b5",
    finish="satin metal, black laser print",
    printed="TE028AS001 | F2R0H1K1; designed and engineered; by teenage engineering ab; made in malaysia; TX-6; IC ID: 9915A-028A; FCC ID: Z23028A; R-C-TEB-TE028AS001; CMIIT ID: 2022DJ12054",
    detail=[
        "Carries two sunk six-lobe screws and the type print. The words run along the strip: read them with the unit's right side toward you.",
        "A dark gap of 0.14 mm runs round leather and strip.",
    ],
    refs=[
        ("BOTTOM", "strip, screws, print"),
        ("GN_BOTTOM", "real photo"),
        ("OP_BOTTOM", "real photo, older print"),
        ("OP_RIGHT", "seam and screw"),
    ],
    build=["Strip 5.61 x 87.71, flush with the rim.", "Two holes 2.83 dia."],
    unknown=["whether strip and leather plate are one plate"],
)
P.part(
    "back_screw",
    "Six-lobe screw",
    "screw",
    dict(dia=B(2.70, "head", 0.08), h=est(1.2, "head height is not visible", 0.4)),
    look=dict(type="screw"),
    dims=dict(
        drive_dia=B(1.55, "over the lobes, about T5 to T6", 0.1), sunk=est(0.25, "head sits below the strip, shaded", 0.15)
    ),
    profile=dict(
        kind="solids",
        base="the strip's face; the head points down",
        c="photo",
        src="BOTTOM",
        tol=0.1,
        solids=[dict(cyl=[2.70, 1.2], bevel=0.08, at=[0, 0, -1.45])]
        + [
            dict(
                cyl=[0.5, 1],
                at=[round(0.52 * math.cos(math.radians(60 * k)), 3), round(0.52 * math.sin(math.radians(60 * k)), 3), -0.75],
                cut=True,
            )
            for k in range(6)
        ]
        + [dict(cyl=[1.1, 1], at=[0, 0, -0.75], cut=True)],
    ),
    material="steel",
    colour="#8d8d90",
    finish="satin",
    refs=[("BOTTOM", "both screws"), ("GN_BOTTOM", "real photo"), ("OP_RIGHT", "real photo")],
    build=["Flat head 2.7 with a six-lobe socket, a little sunk."],
    unknown=["thread (M1.6 or M2, est)"],
)

# ---- adapter ---------------------------------------------------------------------------------------------------------
P.part(
    "adapter",
    "6.35 mm to 3.5 mm adapter",
    "other",
    dict(dia=photo(12.45, "TOP", "over the knurl", 0.05), h=T(12.6, "how far it stands out of the output edge")),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(
        neck_dia=T(8.94, "ivory collar against the wall"),
        neck_len=T(1.45),
        face_disc_dia=V(8.77, "ivory disc in its outer face", 0.1),
        hole_dia=V(3.67),
        plug_dia=tp(6.35, "std:jack_6_35_enclosed_switchcraft_hidjax", "nominal"),
        plug_len=est(31, "standard 6.35 mm plug; the photo of the pulled-out adapter fits", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="the output edge; its plug points into the unit",
        c="photo",
        src="TOP+FRONT",
        tol=0.06,
        solids=[
            dict(rz=[[0, 0], [4.47, 0], [4.47, 1.40], [0, 1.40]], colour=IVORY),
            dict(
                rz=[
                    [0, 1.40],
                    [4.4, 1.40],
                    [5.93, 1.52],
                    [6.14, 1.75],
                    [6.2, 1.90],
                    [6.2, 12.18],
                    [6.155, 12.27],
                    [6.035, 12.41],
                    [5.86, 12.55],
                    [4.42, 12.6],
                    [4.42, 11.4],
                    [0, 11.4],
                ],
                metal=True,
                colour=ALU,
            ),
            dict(rz=[[1.84, 0.5], [4.40, 0.5], [4.40, 12.55], [1.95, 12.55], [1.84, 12.4], [1.84, 0.5]], colour=IVORY),
            dict(
                rz=[
                    [0, -31.0],
                    [0.9, -30.95],
                    [2.1, -30.0],
                    [3.05, -28.2],
                    [2.9, -27.2],
                    [2.4, -26.4],
                    [3.15, -26.0],
                    [3.15, -21.0],
                    [0, -21.0],
                ],
                metal=True,
                colour="#b5b1a8",
            ),
            dict(cyl=[6.2, 1.2], at=[0, 0, -21.6], colour="#0c0c0d"),
            dict(cyl=[6.35, 5.2], at=[0, 0, -20.4], metal=True, colour="#b5b1a8"),
            dict(cyl=[6.2, 1.2], at=[0, 0, -15.4], colour="#0c0c0d"),
            dict(cyl=[6.35, 14.3], at=[0, 0, -14.2], metal=True, colour="#b5b1a8"),
        ],
    ),
    material="aluminium sleeve, ivory plastic core, nickel plated plug (est)",
    colour=ALU,
    finish="satin metal with a crossed diamond knurl between two smooth bevels",
    detail=[
        "Loose piece: it plugs into the 6.35 mm main output and turns it into a 3.5 mm socket.",
        "Knurl from 1.9 to 12.1 mm out of the wall.",
    ],
    refs=[
        ("FRONT", "face straight on"),
        ("TOP", "side outline"),
        ("MR_ADAPT", "pulled out, whole plug"),
        ("GN_TOP", "beside the unit"),
        ("MM_KEYS", "knurl close up"),
    ],
    build=["Turn sleeve, core and plug.", "Knurl the sleeve."],
    unknown=["exact rings of the plug"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------
P.place("body", "body", Wf / 2, Df / 2, Z0)
P.place("top_face", "body.top", Wf / 2, Df / 2, Hf - TW, parent="body")
P.place("rear_insert", "body.rear_insert", Wf / 2, Df / 2, R(INS_Z0), parent="body")
P.place("rear_bar", "body.rear_bar", R(45.335), 0, R(12.005), face="rear", parent="body.rear_insert")
P.place("front_insert", "body.front_insert", V(tocentre(*STAD[:2])), Df, V(tocentre(*STAD[2:])), face="front", parent="body")
P.place("main_ring", "body.main_ring", V(MAIN_X), Df, V(MAIN_Z), face="front", parent="body")
P.place("leather_pad", "back.leather", B(28.38), B(45.015), 0, parent="body")
P.place("back_strip", "back.strip", B(58.505), B(45.015), Z0, parent="body")
for i, y in enumerate((12.84, 77.24)):
    P.place("back_screw", f"back.screw_{i + 1}", B(58.46), B(y), Z0, face="bottom", parent="back.strip")

CH = lambda i: f"channel_{i + 1}"
ROWS = (("knob_upper", 15.25, "upper"), ("knob_middle", 26.50, "middle"), ("knob_lower", 37.75, "lower"))
for i, x in enumerate(COL):
    for part, y, word in ROWS:
        P.put(part, f"{CH(i)}.knob_{word}", (T(x), T(y)), CH(i), f"{word.capitalize()} knob, track {i + 1}")
    for k, y in enumerate((42.29, 43.79, 45.29, 46.79, 48.29)):
        P.put(
            "light_guide",
            f"{CH(i)}.level_{5 - k}",
            (T(x), T(y)),
            CH(i),
            f"Level light {5 - k} of 5, track {i + 1}",
            z_base=Hf - 1.1,
        )
    P.place("fader_slot", f"{CH(i)}.slot", T(x), T(tocentre(SL0, SL1)), Hf - TW, parent="body.top")
    P.place("slot_floor", f"{CH(i)}.slot_floor", T(x), T(tocentre(SL0, SL1)), Hf - 2.2, parent="body")
    P.place("fader_carriage", f"{CH(i)}.carriage", T(x), T(72.5), Hf - 1.85, parent=f"{CH(i)}.slot")
    P.put(
        "fader_cap",
        f"{CH(i)}.fader",
        (T(x), T(72.52)),
        CH(i),
        f"Fader, track {i + 1}",
        slot=dict(x=T(x), y0=T(SL0), y1=T(SL1), w=T(2.77)),
        travel_y=[52.48, 72.51],
    )
    P.put("light_guide", f"{CH(i)}.track_light", (T(x), T(76.50)), CH(i), f"Track light {i + 1}", z_base=Hf - 1.1)
    P.put("track_key", f"{CH(i)}.track_key", (T(x), T(82.51)), CH(i), f"Track key {i + 1}")
P.put("display_glass", "display", (T(53.99), T(20.12)), "main", "Display", z_base=Hf - 0.9)
P.place("encoder_disc", "main.encoder_disc", T(XR), T(37.75), Hf - 1.0, parent="body.top")
P.put("encoder_knob", "main.encoder", (T(XR), T(37.75)), "main", "Encoder, turn and press")
P.put("fx1_key", "fx.fx_1", (T(XR), T(56.27)), "fx", "FX I", label="FX")
P.put("fx2_key", "fx.fx_2", (T(XR), T(68.75)), "fx", "FX II")
P.put("shift_key", "main.shift", (T(XR), T(82.50)), "main", "Shift", label="shift")
P.put("edge_key", "out.aux_key", (V(16.73), V(KEYS_Z)), "outputs", "Aux key", face="front", label="aux")
P.put("edge_key", "out.cue_key", (V(24.23), V(KEYS_Z)), "outputs", "Cue key", face="front", label="cue")
P.put("jack_35", "out.aux", (V(OUT_X[0]), V(JACK_Z)), "outputs", "Aux output, 3.5 mm stereo", face="front")
P.put("jack_35", "out.cue", (V(OUT_X[1]), V(JACK_Z)), "outputs", "Cue output, headphones or headset, 3.5 mm", face="front")
P.put("jack_635", "out.main", (V(MAIN_X), V(MAIN_Z)), "outputs", "Main output, 6.35 mm", face="front")
P.place(
    "adapter",
    "out.adapter",
    V(MAIN_X),
    Df,
    V(MAIN_Z),
    face="front",
    parent="out.main",
    note="loose piece, shown plugged in as in the maker's pictures",
)
for i, x in enumerate(COL):
    P.put(
        "jack_35",
        f"in.input_{i + 1}",
        (R(x), R(JACK_Z)),
        "inputs",
        f"Input {i + 1}, 3.5 mm stereo",
        face="rear",
        label=str(i + 1),
    )
P.put("usb_c", "in.usb", (R(53.97), R(JACK_Z)), "inputs", "USB-C", face="rear", label="USB")
P.put("light_side", "power.light", (L(64.0), L(7.53)), "power", "Power light", face="left")
P.place("switch_well", "power.well", 0, L(SW_Y), L(SW_Z), face="left", parent="body")
P.put("power_lever", "power.switch", (L(SW_Y), L(SW_Z)), "power", "Power switch, up = on", face="left")

# ---- 5. printing -----------------------------------------------------------------------------------------------------
P.text("TX–6", [3.83, 5.15, 13.36, 8.24], "TOP", color=INK, font="light grotesque, thin strokes")
P.text("FX", [52.80, 47.69, 55.41, 49.47], "TOP", color=INK)
P.text("shift", [51.76, 76.73, 56.17, 78.54], "TOP", color=INK)
up = 0.06  # the output and input edge pictures start 0.06 mm above the desk
P.text("aux", [14.85, 11.66 + up, 18.71, 12.95 + up], "FRONT", face="front", color="#0b0b0c")
P.text("cue", [22.40, 11.66 + up, 26.26, 12.95 + up], "FRONT", face="front", color="#0b0b0c")
plug = [[34.71, 11.97 + up], [36.00, 11.97 + up], [36.00, 12.67 + up], [34.71, 12.67 + up]]
P.print(
    "printed_icon",
    [34.71, 11.97 + up, 36.97, 12.67 + up],
    "FRONT",
    face="front",
    color="#0b0b0c",
    icon="jack plug: a box with a pin to the right",
    outlines=[plug, [[36.00, 12.21 + up], [36.97, 12.21 + up], [36.97, 12.43 + up], [36.00, 12.43 + up]]],
    line_mm=0.1,
)
P.print(
    "printed_icon",
    [42.30, 11.42 + up, 44.31, 13.89 + up],
    "FRONT",
    face="front",
    color="#0b0b0c",
    icon="headphones with a microphone",
    outlines=[
        [[42.30, 11.9 + up], [42.86, 11.9 + up], [42.86, 12.75 + up], [42.30, 12.75 + up]],
        [[43.75, 11.9 + up], [44.31, 11.9 + up], [44.31, 12.75 + up], [43.75, 12.75 + up]],
    ],
)
FIG = ((5.30, 5.82), (12.43, 13.51), (19.91, 21.05), (27.35, 28.60), (34.90, 35.98), (42.41, 43.52))
for i, (a, b) in enumerate(FIG):
    P.text(str(i + 1), [a, 2.62 + up, b, 4.40 + up], "REAR", face="rear", color="#0b0b0c")
P.print("printed_fill", [52.26, 2.66 + up, 55.86, 4.45 + up], "REAR", face="rear", color="#0b0b0c", corner_r=0.56)
P.text("USB", [52.74, 2.96 + up, 55.38, 4.04 + up], "REAR", face="rear", color="#e6e4e2")
ENG = "#6d6b67"
P.text("CE", [76.8, 4.8, 84.4, 10.85], "SIDE_R", face="right", color=ENG, how="engraved outline letters, line 0.12 mm")
P.text(
    ["UK", "CA"],
    [68.85, 4.75, 75.05, 10.85],
    "SIDE_R",
    face="right",
    color=ENG,
    how="engraved outline letters",
    line_rects=[[68.85, 8.05, 75.05, 10.85], [68.85, 4.75, 75.05, 7.6]],
)
P.text("KC", [63.0, 4.8, 67.1, 10.85], "SIDE_R", face="right", color=ENG, how="engraved outline sign of the Korean mark")
P.text("R", [46.35, 7.3, 47.2, 8.4], "SIDE_R", face="right", color=ENG)
P.print("printed_frame", [46.0, 7.05, 47.6, 8.65], "SIDE_R", face="right", color=ENG, line_mm=0.1)
P.text("018-210455", [37.4, 7.25, 45.4, 8.4], "SIDE_R", face="right", color=ENG)

# ---- 6. proof and words ----------------------------------------------------------------------------------------------
P.gaps = [
    "right: no straight picture of the right side was found; its marks were laid flat from the maker's 6244 px photo with a camera solved on the 36 light holes (0.1 mm).",
    "inside: no picture of an opened unit was found. The FCC file Z23028A is known, but its pages show a bot check and were left alone; the links are kept.",
    "No feet, no leg and no strap exist on any picture: the unit lies on its leather pad. 'Corner piece' = the two round ends of the ivory input-edge insert.",
]
P.brief = dict(
    summary="Pocket six-channel mixer milled from one block of aluminium, 62.5 x 90 x 15 mm, with 18 small knurled knobs, six pin faders, a tiny portrait display and an ivory plastic input edge.",
    start_from="No measured device shares its shapes; start from the numbers here.",
    new_shapes=[
        "pin fader cap",
        "knob with coloured bowl and pointer groove",
        "ivory insert that wraps both rear corners",
        "split disc round the encoder",
        "paddle power switch",
    ],
)
P.play = [
    "Upper, middle and lower knob: three settings of each track (equaliser high, mid, low by default).",
    "Faders: level of each track; the five lights above show the level.",
    "Track keys: mute, or select together with shift; the light above shows the state.",
    "Encoder: turn to move, press to choose.",
    "FX I and FX II: send the selected tracks to an effect.",
    "Aux and cue keys: send tracks to the aux and cue outputs.",
    "Power switch: up = on.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
