"""Numark M6 USB packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
Version: the current black one with light grey EQ knobs and red level lamps. The older grey and all-black ones have the same case and places.
"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-m6-usb"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/M6_USB_Quickstart_v1.0.pdf"
P.source("TOP", MAN, page=5, title="Quickstart guide p.5: top view drawing", tag="drw", tol=0.3)
P.source("GR", MAN, page=4, title="Quickstart guide p.4: rear view drawing", tag="drw", tol=0.3)
P.source("GC", MAN, page=3, title="Quickstart guide p.3: connection diagram")
P.source("GS", MAN, page=23, title="Quickstart guide p.23: specifications")
P.source("SPEC", url="https://www.numark.com/product/m6usb", title="Maker's product page: size and weight", kind="page")
for k, f, t in (
    ("ORTHO", "co_Numark-M6-USB.jpg", "Maker pictures joined by a shop: straight from above and straight rear, 1920 px"),
    ("ANGLE", "numark_M6usb_Angle_WEB.jpg", "Maker picture, three-quarter view, 1200 px"),
    ("ORTHO2", "numark_M6usb_ortho_WEB.jpg", "Maker picture, straight from above, 1200 px"),
    ("REAR", "numark_M6usb_Back_WEB.jpg", "Maker picture, straight rear, 1200 px"),
    ("ANGLE2", "co_Numark20M620USB-2-1200x1200-1.jpg", "Maker picture at a shop, three-quarter view, 1200 px"),
    ("REAR2", "co_Numark20M620USB-1-1200x1200-1.jpg", "Maker picture at a shop, rear, 1200 px"),
    ("OLDREAR", "co_m6_back_lg.jpg", "Maker picture of the grey version, rear"),
    ("OLDTOP", "co_m6_ortho_1200x750_web2.png", "Maker picture of the all-black version, straight from above"),
    ("OLDANG", "audiofanzine_numark-m6-usb-107883.jpg", "Maker picture of the grey version, three-quarter view"),
    ("U70", "audiofanzine_numark-m6-usb-6847870.jpg", "Used all-black unit from the front, 3072 px"),
    ("U72", "audiofanzine_numark-m6-usb-6847872.jpg", "Used all-black unit from the front left, 8160 px"),
    ("U77", "audiofanzine_numark-m6-usb-6847877.jpg", "Used all-black unit, rear, 8160 px"),
    ("U78", "audiofanzine_numark-m6-usb-6847878.jpg", "Used all-black unit from above, 8160 px"),
    ("G1", "marktplaats_60937702-819e-44e8-80c3-062ea765304b.jpg", "Used grey unit"),
    ("G2", "marktplaats_a03f5e08-1600-4a4b-a696-0aab6fd12bba.jpg", "Used grey unit"),
    ("GREAR", "marktplaats_c2a9948c-6088-42b9-a307-44ec6142b892.jpg", "Used grey unit, rear"),
):
    P.source(k, f, title=t)
T = P.drawing("work/top.json", "TOP")
top = lambda v, how=None, tol=0.3: drw(v, "TOP", how, tol)
gr = lambda v, how=None, tol=0.4: drw(v, "GR", how, tol)
pic = lambda v, how, tol=0.4: photo(v, "ORTHO", how + " (3.98 px a mm)", tol)
rea = lambda v, how, tol=0.4: photo(v, "REAR", how + " (4.0 px a mm on the larger copy)", tol)
use = lambda v, how, tol=0.5, s="U72": photo(v, s, how, tol)
R2 = lambda v: round(v, 2)
W, D = pub(320.7, "SPEC", "12.625 in", 0.5), top(
    360.06, "panel outline; the straight-on picture gives 360.1, the maker says 362", 0.6
)
FOOT, PLATE = gr(2.47, "foot under the case"), gr(1.2, "edge of the top plate", 0.3)
H = gr(83.82, "top face above the desk", 0.5)
w, d, h, foot, plate = map(float, (W, D, H, FOOT, PLATE))
XC, YC = w / 2, d / 2
under = R2(h - plate)
BX, BY, BF = 1.46, 3.8, 2.8  # case walls stand back from the edge of the plate
P.identity = dict(
    brand="Numark",
    model="M6 USB",
    maker="Numark (inMusic Brands)",
    category="mixer",
    decks=0,
    mixer_channels=4,
    status="current",
    naming='Show as "in the style of a 4-channel club mixer"; never as the maker\'s product.',
    colours=["black", "grey and black (older version)"],
)
FEET = [(23.0, 24.0), (297.6, 24.0), (23.0, 336.0), (297.6, 336.0)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=pic(1.0, "corners of the plate look sharp", 0.5),
    wall_y=dict(rear=BY, front=R2(d - BF)),
    published=dict(
        width_mm=W,
        depth_mm=pub(361.95, "SPEC", "14.25 in"),
        height_mm=pub(101.6, "SPEC", "4 in, over the knobs"),
        weight_kg=pub(4.35, "SPEC", "9.6 lb"),
    ),
    measured=dict(
        case_width_mm=gr(317.7, "walls stand 1.46 back on each side"), plate_edge_z_mm=gr(82.62, "underside of the plate")
    ),
    feet=dict(
        count=4,
        dia_mm=20.0,
        centres_mm=[list(q) for q in FEET],
        note="x from the rear drawing; the depth of the places is an estimate, no picture from below was found",
    ),
    engine=dict(
        body_color="#1a1a1b",
        face_color="#1a1a1b",
        top_color="#1b1b1c",
        legend_color="#e6e7e9",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="case and top plate",
        material="steel sheet",
        finish="black powder coat, fine grain, half matt",
        color="#1b1b1c",
        src="U72+ANGLE",
    ),
    dict(part="EQ knobs", material="plastic", finish="light grey, satin", color="#c9ccce", src="ANGLE"),
    dict(part="other knobs and caps", material="plastic", finish="black, half gloss", color="#121213", src="U72"),
]
P.specs = dict(
    power="115/230 V AC, inlet with fuse, 12 W",
    weight_kg=4.35,
    usb="class-compliant sound card, channel 3",
    eq="3 bands a channel, -30 to +10 dB",
)
P.io = [
    dict(panel="top", what="MIC 1, XLR", count=1),
    dict(panel="top", what="headphones 6.35 mm", count=1),
    dict(panel="rear", what="RCA stereo inputs", count=6),
    dict(panel="rear", what="RCA stereo outputs: master, booth, record", count=3),
    dict(panel="rear", what="MIC 2, 6.35 mm", count=1),
    dict(panel="rear", what="balanced XLR outputs", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="ground post", count=1),
    dict(panel="rear", what="mains inlet, power switch, voltage selector", count=1),
]
P.check("depth on the drawing against the published 14.25 in", D, 361.95, "SPEC", 1.0)
P.check("depth on the straight-on picture (width 1277 px = 320.7 mm)", 1434 / 1277 * 320.7, 360.06, "ORTHO", 0.6)
P.check("RCA pitch on the drawing against the usual 14 mm", 14.03, 14.0, "GR", 1.5)

KN = dict(big=17.4, small=16.9)  # heights above the panel, see the solved cameras
P.check("overall height, desk to the top of the large knobs", h + KN["big"], 101.6, "SPEC", 1.5)
# ---- case ----------------------------------------------------------------------------------------------------------------
CW, CD, CH = w - 2 * BX, R2(d - BY - BF), under - foot
RX = lambda x: R2(x - XC)
YREAR = BY
RCA = [(x, z) for x in (13.49, 27.52, 41.55, 55.58, 69.61, 83.64, 115.71, 129.74, 143.77) for z in (33.53, 19.50)]
hole = lambda x, z, dia, dep=3: dict(cyl=[dia, dep], at=[RX(x), -CD / 2 - 1, R2(z - foot)], axis=[0, 1, 0], cut=True)
sq = lambda x, z, a, b: dict(box=[a, b, 3], at=[RX(x), -CD / 2 - 1, R2(z - foot)], axis=[0, 1, 0], cut=True)
case = (
    [dict(box=[CW, CD, CH], r=0.8), dict(box=[CW - 2, CD - 2, CH], at=[0, 0, 1.0], cut=True)]
    + [hole(x, z, 9.6) for x, z in RCA]
    + [
        hole(168.83, 25.31, 21),
        hole(196.89, 25.31, 21),
        hole(99.7, 19.5, 11),
        sq(182.86, 48.55, 12.4, 11),
        sq(283.08, 49.56, 18.6, 12.6),
        sq(283.08, 23.51, 27, 31),
        sq(308.1, 28.5, 6.6, 13.6),
    ]
)
P.part(
    "case",
    "Case: folded steel sheet, bottom and four walls",
    "chassis",
    dict(
        w=gr(CW, "wall to wall"),
        d=photo(CD, "ANGLE", "both ends of the left wall on the solved picture", 1.0),
        h=gr(CH, "case bottom to the underside of the plate"),
    ),
    dims=dict(
        sheet=est(1.0, "usual sheet", 0.3),
        wall_back_x=gr(BX, "the plate stands over the end walls", 0.2),
        wall_back_rear=photo(BY, "ANGLE", "left wall on the solved picture: 3.4 to 4.5", 0.8),
        wall_back_front=photo(BF, "ANGLE", "left wall on the solved picture", 0.8),
    ),
    profile=dict(kind="solids", c="drw", src="GR", tol=0.5, base="case bottom, 2.47 above the desk", solids=case),
    look=dict(type="chassis"),
    material="steel sheet",
    colour="#1a1a1b",
    finish="black powder coat, fine grain",
    detail=[
        "Front wall and both end walls are plain; no sockets and no print.",
        "The left end wall has five black screws: four in a row 13 mm under the top, one lower down near the rear edge.",
        "A thin dark line shows under the edge of the top plate all round.",
    ],
    refs=[
        ("ANGLE", "left end with its screws and the front"),
        ("U72", "front wall and right end"),
        ("REAR", "rear wall"),
        ("GR", "outline and openings of the rear"),
        ("ANGLE2", "left end"),
    ],
    build=["Open box with 1 mm walls.", "Cut the openings for the sockets in the rear wall.", "Fine grain as a bump map."],
    unknown=["underside: vents, labels and the exact places of the feet", "inside"],
)
P.place("case", "case", XC, R2((BY + d - BF) / 2), foot)
P.part(
    "top_plate",
    "Top plate",
    "plate",
    dict(w=W, d=D, h=PLATE),
    dims=dict(corner_r=pic(1.0, "nearly sharp", 0.5), edge_round=est(0.4, "soft edge on the close-ups", 0.2)),
    look=dict(type="plate"),
    material="steel sheet",
    colour="#1b1b1c",
    finish="black powder coat, fine grain; white screen print",
    detail=[
        "Stands over the walls: 1.5 mm at the ends, about 4 at the rear and 3 at the front.",
        "The crossfader sits in a plate of its own, let in flush.",
    ],
    refs=[
        ("TOP", "outline and openings"),
        ("ORTHO", "outline and print"),
        ("U78", "grain and openings"),
        ("OLDTOP", "the all-black version"),
    ],
    build=["One opening for every control.", "White print, see the list."],
)
P.place("top_plate", "top_plate", top(XC, "middle"), top(YC, "middle"), under, parent="case")
CFX, CFY = R2((111.23 + 209.55) / 2), R2((308.82 + 339.01) / 2)
P.part(
    "crossfader_plate",
    "Crossfader cover plate, let in flush",
    "plate",
    dict(w=top(98.0, "outline less the gap"), d=top(29.9, "outline less the gap"), h=PLATE),
    dims=dict(
        groove_outer_w=top(98.32, "line round the plate"),
        groove_outer_d=top(30.19, "line round the plate"),
        corner_r=use(1.0, "rounded corners", 0.4),
    ),
    look=dict(type="plate"),
    material="steel sheet",
    colour="#1b1b1c",
    finish="as the top plate",
    detail=["Four black countersunk screws in a row; the fader comes out with this plate."],
    refs=[("TOP", "outline"), ("U72", "plate, gap and screws close up"), ("U78", "plate from above")],
    build=["Cut its outline out of the top plate, groove 0.15 to 0.3 mm.", "Rounded sheet level with the top."],
)
P.place("crossfader_plate", "crossfader_plate", top(CFX, "middle"), top(CFY, "middle"), R2(under + 0.05), parent="top_plate")
P.print(
    "printed_frame",
    [111.23, 308.82, 209.55, 339.01],
    "TOP",
    corner_r=1.0,
    line_mm=0.3,
    color="#050505",
    note="not print: the open groove round the crossfader plate",
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=gr(20.0, "x 13.0 to 33.0"), h=FOOT),
    look=dict(type="foot"),
    profile=dict(kind="turned", c="drw", src="GR", tol=0.4, rz=[[9.6, 0], [10, 0.4], [10, 2.47], [0, 2.47], [0, 0]][::-1]),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    refs=[("GR", "width and height from behind"), ("REAR", "foot at both ends of the rear")],
    build=["Flat disc."],
    unknown=["round or square: only seen from behind"],
)
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{i + 1}",
        gr(x, "middle"),
        est(y, "no picture from below; as far from the edge as in x", 12),
        0,
        parent="case",
    )
cross = lambda r, z, wd=0.7: [
    dict(box=[2 * r, wd, 2], at=[0, 0, z - 0.9], cut=True),
    dict(box=[wd, 2 * r, 2], at=[0, 0, z - 0.9], cut=True),
]
P.part(
    "panel_screw",
    "Black countersunk screw",
    "screw",
    dict(dia=use(6.0, "head", 0.3, "U78"), h=est(1.6, "cone of a 3 mm screw", 0.5)),
    dims=dict(cross_w=use(3.2, "cross recess", 0.4, "U78"), opening_dia=use(6.3, "dark ring round the head", 0.4, "U78")),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="U78",
        tol=0.4,
        base="1.6 under the panel face",
        solids=[dict(rz=[[0, 0], [1.6, 0], [3.0, 1.45], [2.9, 1.55], [0, 1.6]])] + cross(1.6, 1.6),
    ),
    material="steel, black",
    colour="#161617",
    finish="black, half gloss; worn to grey on the used unit",
    refs=[("U78", "screws from above"), ("U72", "close up"), ("ORTHO", "places")],
    build=["Flat head with a cross recess, level with the panel."],
)
for i, (x, y) in enumerate(
    (
        (15.7, 12.9),
        (160.3, 12.7),
        (304.6, 12.5),
        (12.1, 178.5),
        (160.3, 178.5),
        (308.8, 178.6),
        (12.3, 339.3),
        (309.0, 339.5),
        (160.4, 345.0),
        (116.3, 324.0),
        (128.0, 324.0),
        (193.0, 324.0),
        (204.7, 324.0),
    )
):
    P.place(
        "panel_screw",
        f"panel_screw_{i + 1}",
        pic(x, "middle"),
        pic(y, "middle"),
        h - 1.6,
        face="top",
        parent="crossfader_plate" if i > 8 else "top_plate",
    )
P.part(
    "wall_screw",
    "Black pan head screw",
    "screw",
    dict(dia=rea(6.0, "head", 0.4), h=est(2.0, "usual pan head", 0.5)),
    dims=dict(cross_w=rea(3.2, "cross recess", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[dict(rz=[[3.0, 0], [3.0, 0.7], [2.6, 1.5], [1.5, 2.0], [0, 2.05], [0, 0]][::-1])] + cross(1.6, 2.0),
    ),
    material="steel, black",
    colour="#121213",
    finish="black, glossy",
    refs=[("REAR", "all rear screws"), ("U77", "the same on a used unit"), ("ANGLE", "screws of the left end")],
    build=["Round head with a cross recess."],
)
SCR = [
    (37, 71),
    (160.3, 71),
    (282.5, 71),
    (214.5, 27.8),
    (260, 27.8),
    (196, 46.7),
    (168.8, 46.7),
    (206.0, 35.3),
    (178.0, 35.3),
    (187.6, 15.3),
    (159.6, 15.3),
    (19.8, 25.9),
    (48, 25.9),
    (76.5, 25.9),
    (123, 26.1),
    (137, 26.1),
    (306.8, 47.2),
    (306.8, 13),
]
for i, (x, z) in enumerate(SCR):
    P.place("wall_screw", f"rear_screw_{i + 1}", rea(x, "middle"), YREAR, rea(z, "middle"), face="rear")
SIDE = [(32.3, 70.9), (7.6, 38.1), (178.7, 70.8), (325.6, 70.7), (351.2, 66.7)]
for s, f, x in (("left", "left", BX), ("right", "right", w - BX)):
    for i, (y, z) in enumerate(SIDE):
        P.place(
            "wall_screw",
            f"{s}_screw_{i + 1}",
            x,
            photo(
                y,
                "ANGLE",
                "solved picture" + ("" if s == "left" else " of the left end; the right end is taken as its mirror image"),
                1.0,
            ),
            photo(z, "ANGLE", "solved picture", 1.0),
            face=f,
        )

# ---- controls ------------------------------------------------------------------------------------------------------------
BLK, LG, WHT = "#121213", "#c9ccce", "#eceded"


def knob(id, name, k, opening, colour, refs, pointer=WHT, **kw):
    H_, sk, b0, b1 = (KN["big"], 8.45, 7.7, 6.2) if k == "big" else (KN["small"], 6.7, 5.65, 4.55)
    e = lambda t: R2(b1 + (b0 - b1) * (1 - t) ** 1.3)
    rz = (
        [[0, -2], [sk, -2], [sk, 0], [R2(sk - 0.3), 1.0], [R2(b0 + 0.15), 2.6], [b0, 3.6]]
        + [[e(t), R2(3.6 + t * (H_ - 4.7))] for t in (0.25, 0.5, 0.75, 1)]
        + [[R2(b1 - 0.3), R2(H_ - 0.75)], [R2(b1 * 0.5), R2(H_ - 0.15)], [0, H_]]
    )
    z0 = R2(H_ * 0.42)
    r0 = e((z0 - 3.6) / (H_ - 4.7))
    LL = math.hypot(H_ - z0, r0 - b1)
    a = math.atan2(r0 - b1, H_ - z0)
    cut = []
    for i in range(16):
        t = 2 * math.pi * (i + 0.5) / 16
        c, s = math.sin(t), -math.cos(t)
        cut.append(
            dict(
                rz=[[0, 0], [0.62, R2(LL)], [0, R2(LL)]],
                at=[R2(r0 * c), R2(r0 * s), z0],
                axis=[R2(-math.sin(a) * c), R2(-math.sin(a) * s), R2(math.cos(a))],
                cut=True,
            )
        )
    ps = math.atan2(sk - 0.7 - b1, H_ - 1.4)
    pl = math.hypot(sk - 0.7 - b1, H_ - 1.4)
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=use(2 * b0, "body above the flared foot", 0.5),
            skirt_dia=use(2 * sk, "foot against its opening", 0.4),
            h=photo(H_, "U72+ANGLE", "top above the panel, solved pictures", 0.5),
            top_dia=pic(2 * b1, "upper edge", 0.5),
        ),
        look=dict(type="knob", style="notched", cap_color=colour, body_color=colour, ribs=16),
        dims=dict(
            opening_dia=opening,
            pointer_w=use(1.5, "widest at the upper edge", 0.3),
            pointer_len=pic(R2(b1 * 0.65), "from the edge toward the middle", 0.6),
            notch_count=photo(16, "ANGLE", "five seen on a quarter; the same knob on the Numark M4 shows sixteen", 2),
            notch_len=est(R2(H_ - z0), "the same knob on the Numark M4: from the top down, running out to a point", 1.0),
            notch_w=use(1.2, "at the top", 0.3),
        ),
        profile=dict(
            kind="solids",
            c="photo",
            src="U72+ANGLE+REAR",
            tol=0.5,
            base="panel face",
            solids=[dict(rz=rz)]
            + cut
            + [
                dict(
                    xy=[
                        [0, R2(-b1 * 0.36)],
                        [0.42, R2(-b1 * 0.55)],
                        [0.72, R2(-b1 * 0.85)],
                        [0.75, R2(-b1 - 0.15)],
                        [-0.75, R2(-b1 - 0.15)],
                        [-0.72, R2(-b1 * 0.85)],
                        [-0.42, R2(-b1 * 0.55)],
                    ],
                    h=1.0,
                    at=[0, 0, R2(H_ - 1.25)],
                    colour=pointer,
                ),
                dict(
                    rz=[[0, 0], [0.3, 0], [0.78, R2(pl * 0.8)], [0.75, R2(pl)], [0, R2(pl)]],
                    at=[0, R2(-sk + 0.6), 0.8],
                    axis=[0, R2(math.sin(ps)), R2(math.cos(ps))],
                    colour=pointer,
                ),
            ],
        ),
        material="plastic",
        colour=colour,
        finish="satin light grey, white pointer" if colour == LG else "black, half gloss, white pointer",
        detail=[
            "Slim cone that flares out softly at the foot and stands down in its opening; nearly flat top with a crisp edge.",
            "Sixteen V notches start at the top edge and run out to a point a little below half height.",
            "Raised white pointer: a drop on the top, widest at the edge, then a thin tapering rib down the whole side.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=pic(300, "end marks at about 207 and 153 degrees", 10)),
        refs=refs,
        build=["Revolve the outline.", "Cut 16 pointed notches.", "Add the white drop and rib."],
        **kw,
    )


C = [35.12, 85.23, 135.34, 185.45, 235.56, 285.67]
rf = [("TOP", "opening"), ("ANGLE", "side and top"), ("U72", "used unit close up"), ("REAR", "outline from behind")]
knob("knob_eq", "EQ knob, light grey", "big", top(18.24, "opening"), LG, rf)
knob("knob_assign", "ASSIGN selector knob, black", "big", top(18.24, "opening"), BLK, rf)
knob("knob_small", "Small knob, black", "small", top(14.23, "opening"), BLK, rf)
P.part(
    "cue_key",
    "CUE push button",
    "button",
    dict(
        dia=photo(6.6, "ANGLE", "rim, solved picture", 0.4),
        h=photo(3.3, "ANGLE+U72", "rim above the panel, solved pictures; about 1 mm lower when pushed in", 0.5),
    ),
    dims=dict(
        opening_dia=top(8.12, "opening"),
        base_dia=use(7.8, "the side widens to the opening", 0.4),
        dish_depth=est(0.6, "shine in the hollow top", 0.3),
    ),
    look=dict(type="button", style="round", cap_color=BLK, hole_dia=8.12),
    profile=dict(
        kind="solids",
        c="photo",
        src="U72",
        tol=0.5,
        solids=[dict(rz=[[0, -5], [3.9, -5], [3.9, 0.2], [3.35, 3.05], [3.2, 3.3], [3.0, 3.25], [2.2, 2.8], [0, 2.65]])],
    ),
    material="black plastic",
    colour=BLK,
    finish="half gloss, hollow top",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "latching push switch", 0.5)),
    refs=[("U72", "four keys close up"), ("ANGLE", "keys from the side"), ("TOP", "opening")],
    build=["Cylinder with a dished top in a round opening."],
)
P.part(
    "led",
    "Level or status lamp, 3 mm",
    "led",
    dict(dia=top(3.3, "opening"), h=use(1.2, "dome above the panel", 0.5)),
    look=dict(type="led", style="dome"),
    profile=dict(
        kind="turned", c="photo", src="U72", tol=0.4, rz=[[0, -2], [1.5, -2], [1.5, 0], [1.25, 0.75], [0.7, 1.1], [0, 1.2]]
    ),
    dims=dict(opening_dia=top(3.31, "opening")),
    material="tinted plastic",
    colour="#ff2a30",
    finish="gloss",
    light=dict(colour="red"),
    refs=[("ORTHO", "lamps lit"), ("U72", "domes seen from the side"), ("TOP", "places")],
    build=["Small dome."],
)
P.part(
    "led_pale",
    "Top level lamp, pale",
    "led",
    dict(dia=top(3.3, "opening"), h=use(1.2, "dome above the panel", 0.5)),
    look=dict(type="led", style="dome"),
    profile=dict(
        kind="turned", c="photo", src="U72", tol=0.4, rz=[[0, -2], [1.5, -2], [1.5, 0], [1.25, 0.75], [0.7, 1.1], [0, 1.2]]
    ),
    dims=dict(opening_dia=top(3.31, "opening")),
    material="clear plastic",
    colour="#f4efd6",
    finish="gloss",
    light=dict(colour="warm white"),
    refs=[("ORTHO", "top lamp of each row, pale yellow white"), ("ANGLE", "the same"), ("TOP", "places")],
    build=["Small dome."],
)
LV = dict(h=14.6, lean=13.0, dx=3.0)


def toggle(id, name, wd, sgn, n):
    a = math.radians(LV["lean"]) * sgn
    LL = (LV["h"] + 5) / math.cos(a)
    hw = [(0, 3.3), (4.6, 3.3), (6.2, 2.75), (8.0, 2.05), (10.5, 1.5), (14, 1.2), (LL - 0.7, 1.05), (LL, 0.6)]
    dx = LV["dx"] * sgn - math.tan(a) * 5
    pt = lambda t, u: [R2(dx + math.sin(a) * t + math.cos(a) * u), R2(-5 + math.cos(a) * t - math.sin(a) * u)]
    front = [pt(t, u) for t, u in hw] + [pt(t, -u) for t, u in hw[::-1]]
    q = LV["h"]
    blade = [
        [-3.2, -5.6],
        [3.2, -5.6],
        [3.1, 0],
        [2.85, R2(q - 1.2)],
        [2.5, R2(q - 0.3)],
        [1.7, R2(q + 0.1)],
        [-1.7, R2(q + 0.1)],
        [-2.5, R2(q - 0.3)],
        [-2.85, R2(q - 1.2)],
        [-3.1, 0],
    ]
    P.part(
        id,
        name,
        "switch",
        dict(w=top(wd, "opening"), d=top(8.02, "opening"), h=photo(LV["h"], "REAR+ANGLE", "tip above the panel", 0.8)),
        dims=dict(
            opening_w=top(wd, "opening, round ends"),
            opening_d=top(8.02, "opening"),
            opening_corner_r=top(4.0, "round ends"),
            blade_w=photo(5.6, "ANGLE", "flat blade; the same lever is close up on Numark M4 pictures", 0.7),
            lever_tip=rea(2.1, "thickness at the tip", 0.4),
            lean_deg=rea(LV["lean"], "lever leans to its side" if sgn else "the lever stands straight in the middle place", 3),
            foot_dia=pic(6.4, "round foot of the lever", 0.5),
        ),
        look=dict(type="switch", style="paddle"),
        profile=dict(
            kind="solids",
            c="photo",
            src="REAR+ANGLE",
            tol=0.7,
            base="panel face",
            solids=[
                dict(pts=front, d=8, within=dict(pts=blade, d=40, turn=90), round=0.35),
                dict(box=[wd + 1, 9.6, 0.8], at=[0, 0, -5.8], colour="#0b0b0c"),
            ],
        ),
        material="black plastic",
        colour="#0d0d0e",
        finish="black, half gloss",
        detail=[
            "Flat paddle lever: thin when seen from the front, 5.6 mm wide from the side, with a blunt tip that has round corners.",
            "The foot swells in a curve to a round collar deep in an opening with round ends.",
        ],
        motion=dict(kind="tilt", axis="y", positions=n),
        refs=[
            ("U72", "four levers, DJ MIC lever close up"),
            ("REAR", "levers from behind"),
            ("ANGLE", "broad side of the levers"),
            ("TOP", "opening"),
        ],
        build=[
            "Extrude the front outline, trim it with the side outline.",
            "Tilt it round a point 5 mm under the panel.",
            "Dark floor under the opening.",
        ],
    )


toggle("toggle_input", "Input lever, two places", 16.0, -1, 2)
toggle("toggle_mic", "DJ MIC lever, three places", 21.0, 0, 3)
P.part(
    "slide_switch",
    "Small slide switch",
    "switch",
    dict(w=top(11.73, "opening"), d=top(5.0, "opening"), h=est(0.2, "about level with the panel", 0.5)),
    dims=dict(
        opening_w=top(11.73, "opening"),
        opening_d=top(5.0, "opening"),
        handle_w=use(7.3, "ribbed handle", 0.4, "U78"),
        handle_d=use(4.2, "ribbed handle", 0.3, "U78"),
        rib_count=use(7, "ribs", 1),
    ),
    look=dict(type="switch", style="slide"),
    profile=dict(
        kind="solids",
        c="photo",
        src="U72+U78",
        tol=0.5,
        solids=[dict(box=[12.6, 6, 0.6], at=[0, 0, -3], colour="#070708"), dict(box=[7.3, 4.2, 2.7], at=[-1.9, 0, -2.6])]
        + [dict(box=[0.45, 5, 1], at=[-1.9 - 3 + i, 0, -0.3], cut=True) for i in range(7)],
    ),
    material="black plastic",
    colour="#2a2a2b",
    finish="satin, ribbed",
    motion=dict(kind="slide", axis="x", travel_mm=use(3.9, "opening less handle", 0.5, "U78")),
    refs=[("U72", "two switches close up"), ("U78", "three switches from above"), ("TOP", "opening")],
    build=["Ribbed block in a dark opening."],
)
NAR = [[-5.2, 2.8], [-3.6, 16.0], [-0.55, 16.6], [0.55, 16.6], [3.6, 16.0], [5.2, 2.8]]
WID = [[-10.4, 2.8], [-9.1, 15.8], [-8.6, 16.6], [8.6, 16.6], [9.1, 15.8], [10.4, 2.8]]


def cap(id, name, turn):
    b = [
        dict(pts=WID, d=24, within=dict(pts=NAR, d=24, turn=90), round=0.25),
        dict(box=[17.6, 1.1, 0.2], at=[0, 0, 16.45], colour=WHT),
        dict(box=[0.5, 1.1, 11.6], at=[9.98, 0, 4.6], axis=[-0.0995, 0, 0.995], colour=WHT),
        dict(box=[0.5, 1.1, 11.6], at=[-9.98, 0, 4.6], axis=[0.0995, 0, 0.995], colour=WHT),
        dict(box=[4.0, 1.4, 8], at=[0, 0, -4.5], colour="#1b1b1c"),
    ]
    if turn:
        b[0] = dict(pts=NAR, d=24, within=dict(pts=WID, d=24, turn=90), round=0.25)
        for q in b[1:]:
            q["box"] = [q["box"][1], q["box"][0], q["box"][2]]
            q["at"] = [q["at"][1], q["at"][0], q["at"][2]]
            if "axis" in q:
                q["axis"] = [0, q["axis"][0], q["axis"][2]]
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=photo(20.8 if not turn else 10.4, "ANGLE+U72", "lower edge, solved pictures", 0.5),
                d=photo(10.4 if not turn else 20.8, "ANGLE+U72", "lower edge, solved pictures", 0.5),
                h=photo(16.6, "ANGLE+U72", "ridge above the panel, solved pictures: 16.6 and 16.65", 0.4),
                color=BLK,
                line=True,
                line_color=WHT,
            )
        ),
        dims=dict(
            top_long=pic(18.1, "white line x 277.9 to 296", 0.5),
            top_short=use(7.2, "across the flat roof", 0.4),
            shoulder_z=use(16.0, "the steep sides break to the flat roof here", 0.4),
            line_w=pic(1.1, "white line", 0.2),
            air_under=use(2.8, "gap to the panel", 0.8),
        ),
        look=dict(type="channel_fader" if not turn else "crossfader"),
        profile=dict(kind="solids", c="photo", src="U72+ANGLE", tol=0.7, base="panel face", solids=b),
        material="plastic",
        colour=BLK,
        finish="satin black, white line",
        detail=[
            "Wedge: two steep long sides and a very flat roof whose ridge carries the white line.",
            "White line along the top and down both short ends.",
        ],
        motion=dict(kind="slide", axis="along the slot", travel_mm=top(45, "first to last scale line", 1.5)),
        refs=[
            ("U72", "four caps and the crossfader close up"),
            ("ANGLE", "caps on the current version"),
            ("ORTHO", "from above"),
            ("REAR", "outline from behind"),
        ],
        build=["Body both outlines share.", "White strip over the top and down the ends."],
    )


cap("fader_cap", "Channel and master fader cap", False)
cap("crossfader_cap", "Crossfader cap", True)
P.part(
    "xlr_female",
    "MIC 1 socket, XLR female",
    "socket",
    dict(dia=top(24.56, "opening ring"), h=est(0.3, "about level with the panel", 0.5)),
    dims=dict(
        opening_dia=top(24.56, "opening ring"),
        ring_inner_dia=pic(17.6, "inner edge of the ring", 0.7),
        insert_dia=pic(15.0, "round insert", 0.7),
        pin_hole_dia=photo(2.6, "ANGLE", "dark holes", 0.5),
        pin_circle_r=est(4.0, "usual XLR", 0.3),
    ),
    look=dict(type="socket", style="xlr_female"),
    profile=dict(
        kind="solids",
        c="photo",
        src="ANGLE+ORTHO",
        tol=0.6,
        solids=[
            dict(rz=[[8.8, -6], [12.2, -6], [12.2, 0.1], [11.9, 0.3], [9.1, 0.3], [8.8, 0], [8.8, -6]], colour="#101011"),
            dict(cyl=[18, 1], at=[0, 0, -6], colour="#050506"),
            dict(cyl=[15, 5.2], at=[0, 0, -5.4], colour="#17171a"),
        ]
        + [dict(cyl=[2.6, 3], at=[x, y, -1.5], cut=True) for x, y in ((-4, 0), (4, 0), (0, 4))]
        + [dict(cyl=[2.5, 0.1], at=[x, y, -1.5], colour="#030303") for x, y in ((-4, 0), (4, 0), (0, 4))],
    ),
    standard="xlr-3-female",
    material="black plastic",
    colour="#121213",
    finish="satin black",
    refs=[("ANGLE", "ring, insert and holes"), ("TOP", "opening"), ("U78", "from above")],
    build=["Black ring, dark gap, round insert with three holes."],
    unknown=["which way the holes point: read off the small picture"],
)
P.part(
    "phones_jack",
    "Headphone jack, 6.35 mm",
    "socket",
    dict(dia=top(10.8, "opening"), h=use(0.4, "bush about level with the panel", 0.4)),
    dims=dict(
        opening_dia=top(10.8, "opening"),
        bush_dia=use(9.2, "bright metal bush", 0.3, "U78"),
        hole_dia=use(6.4, "hole", 0.3, "U78"),
    ),
    look=dict(type="socket", style="jack_6_35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="U72",
        tol=0.4,
        solids=[
            dict(rz=[[4.6, -3], [5.3, -3], [5.3, -0.6], [4.6, -0.5], [4.6, -3]], colour="#0d0d0e"),
            dict(
                rz=[[3.2, -6], [4.6, -6], [4.6, 0.2], [4.3, 0.4], [3.9, 0.4], [3.2, -0.8], [3.2, -6]],
                metal=True,
                colour="#cfc6b2",
            ),
            dict(cyl=[6.6, 0.2], at=[0, 0, -6], colour="#030303"),
        ],
    ),
    standard="jack-6.35-panel",
    material="nickel bush",
    colour="#cfc6b2",
    finish="bright metal",
    refs=[("U72", "close up"), ("ORTHO", "from above"), ("TOP", "opening")],
    build=["Metal bush with a cone, dark hole."],
)

# ---- rear pieces ---------------------------------------------------------------------------------------------------------
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=gr(11.0, "black round foot"), protrude=est(8.0, "the usual barrel; no straight side view", 1.5)),
    dims=dict(
        barrel_dia=rea(8.3, "nickel ring", 0.3), pin_hole_dia=rea(3.2, "dark hole", 0.4), pitch=gr(14.03, "both ways", 0.1)
    ),
    look=dict(type="socket", style="rca_white"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        base="wall",
        what="the insert has the colour of the channel: white L, red R",
        solids=[
            dict(rz=[[1.6, 1], [3.55, 1], [3.55, 7.7], [1.6, 7.7], [1.6, 1]]),
            dict(rz=[[3.5, 0], [4.15, 0], [4.15, 7.8], [3.95, 8.0], [3.5, 8.0], [3.5, 0]], metal=True, colour="#c9c3b8"),
            dict(rz=[[0, 0], [5.5, 0], [5.5, 1.2], [4.9, 1.8], [0, 1.8]], colour="#0f0f10"),
        ],
    ),
    standard="rca-panel-jack",
    material="nickel barrel, plastic insert, black foot",
    colour="white L, red R",
    finish="nickel",
    refs=[("REAR", "all eighteen"), ("U77", "the same on a used unit"), ("GR", "places"), ("OLDREAR", "grey version")],
    build=["Black foot, nickel barrel, coloured ring, dark hole."],
)
P.part(
    "jack_mic2",
    "MIC 2 jack, 6.35 mm, with a wide metal nut",
    "socket",
    dict(dia=rea(17.5, "metal washer and nut", 0.5), protrude=est(4.5, "nut and thread", 1.5)),
    dims=dict(nut_dia=rea(12.0, "nut", 0.5), hole_dia=rea(6.4, "hole", 0.4)),
    look=dict(type="socket", style="jack_6_35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        solids=[
            dict(rz=[[4.6, 0], [8.75, 0], [8.75, 0.6], [8.2, 1.4], [4.6, 1.4], [4.6, 0]], metal=True, colour="#b9b2a6"),
            dict(rz=[[3.2, 0], [5.6, 0], [5.6, 3.6], [4.7, 4.5], [3.2, 4.5], [3.2, 0]], metal=True, colour="#cbc5bb"),
            dict(cyl=[6.6, 0.3], at=[0, 0, 0], colour="#030303"),
        ],
    ),
    standard="jack-6.35-panel",
    material="nickel",
    colour="#b9b2a6",
    finish="bright metal",
    refs=[("REAR", "nut and hole"), ("U77", "on a used unit"), ("GR", "place")],
    build=["Wide round washer, nut, hole."],
)
P.part(
    "xlr_male",
    "Balanced output, XLR male",
    "socket",
    dict(dia=gr(22.6, "round body"), protrude=est(1.5, "thin flange", 0.8)),
    dims=dict(
        cup_dia=rea(17.0, "inside of the cup", 0.5),
        pin_dia=rea(2.0, "gold pin", 0.4),
        pin_circle_r=rea(4.1, "from the middle", 0.4),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        base="wall",
        solids=[
            dict(
                rz=[[8.5, -9], [10.3, -9], [10.3, 0], [11.3, 0], [11.3, 1.1], [10.9, 1.5], [8.9, 1.5], [8.5, 1.1], [8.5, -9]],
                colour="#2a2a2c",
            ),
            dict(cyl=[17.4, 0.5], at=[0, 0, -9], colour="#0a0a0b"),
        ]
        + [dict(cyl=[2.2, 8], at=[x, y, -8.8], metal=True, colour="#c9a357") for x, y in ((-4.0, 0.1), (4.0, 0.1), (0, 4.1))]
        + [dict(box=[5, 0.6, 1], at=[0, -8.2, 0.2], metal=True, colour="#c9b98f")],
    ),
    standard="xlr-3-male",
    material="black plastic, gold pins",
    colour="#2a2a2c",
    finish="satin",
    refs=[("REAR", "both sockets"), ("U77", "on a used unit"), ("GR", "place")],
    build=["Ring with a deep cup and three gold pins."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=gr(13.0, "opening"), hgt=gr(11.5, "opening"), recess=est(0.5, "set back a little behind the wall", 0.5)),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        base="wall",
        solids=[
            dict(box=[12.0, 10.8, 9], at=[0, 0, -9.2], metal=True),
            dict(
                xy=[[-4.9, 4.6], [4.9, 4.6], [4.9, -2.2], [2.6, -4.5], [-2.6, -4.5], [-4.9, -2.2]], h=9, at=[0, 0, -8.2], cut=True
            ),
            dict(box=[5.4, 3.4, 8], at=[0, 0, -8.8], colour="#f1f1ee"),
        ],
    ),
    standard="usb-b-receptacle",
    material="steel shell, white tongue",
    colour="#b9bbbd",
    finish="plated",
    refs=[("REAR", "socket"), ("U77", "on a used unit"), ("GR", "place")],
    build=["Shared USB-B socket."],
)
P.part(
    "ground_post",
    "Ground post, thumb nut",
    "terminal",
    dict(dia=rea(9.0, "nut", 0.5), protrude=est(9.0, "the maker picture shows it from a slant", 2.5)),
    look=dict(type="terminal", style="knurled thumb nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=1.0,
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [4.0, 0],
                    [4.0, 2.5],
                    [2.6, 2.8],
                    [2.6, 3.4],
                    [4.5, 3.6],
                    [4.5, 8.0],
                    [4.1, 8.4],
                    [1.9, 8.4],
                    [1.9, 9.0],
                    [0, 9.0],
                ]
            )
        ]
        + [
            dict(
                box=[0.35, 0.5, 4.2],
                at=[R2(4.55 * math.sin(2 * math.pi * i / 24)), R2(4.55 * math.cos(2 * math.pi * i / 24)), 3.7],
                turn=R2(-15 * i),
                cut=True,
            )
            for i in range(24)
        ],
    ),
    material="nickel-plated brass",
    colour="#b5ad9f",
    finish="bright, knurled",
    refs=[("REAR", "nut"), ("U77", "on a used unit"), ("GR", "place")],
    build=["Turned nut with a knurled edge."],
)
P.part(
    "power_switch",
    "Power rocker switch",
    "switch",
    dict(w=rea(21.5, "frame", 0.5), hgt=rea(14.6, "frame", 0.5), protrude=est(2.0, "frame", 0.7)),
    dims=dict(
        rocker_w=rea(15.3, "rocker", 0.5), rocker_h=rea(10.2, "rocker", 0.5), cut_w=gr(19.0, "opening"), cut_h=gr(13.0, "opening")
    ),
    look=dict(type="switch", style="rocker"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        solids=[
            dict(inset=[[0, 0], [0, 1.4], [0.6, 2.0]], w=21.5, d=14.6, r=0.8),
            dict(box=[15.7, 10.6, 3], at=[0, 0, 0.8], cut=True),
            dict(side=[[-7.6, 0.4], [7.6, 0.4], [7.6, 1.2], [0, 1.9], [-7.6, 4.2]], w=10.2, turn=-90),
            dict(cyl=[1.6, 0.3], at=[-2.6, 0, 2.5], colour="#e9e9ea"),
        ],
    ),
    material="black plastic",
    colour="#19191a",
    finish="satin, white dot",
    refs=[("REAR", "frame, rocker, dot"), ("U77", "on a used unit"), ("GR", "place")],
    build=["Frame with a tilted rocker."],
)
P.part(
    "mains_inlet",
    "Mains inlet with fuse drawer",
    "socket",
    dict(w=gr(27.3, "frame"), hgt=gr(31.7, "frame"), protrude=est(2.5, "frame", 0.8)),
    dims=dict(
        mouth_w=rea(24.6, "opening for the plug", 0.6),
        mouth_h=rea(16.4, "opening for the plug", 0.6),
        drawer_h=rea(12.5, "fuse drawer", 0.7),
        pin_pitch=est(14.0, "IEC 60320", 0.2),
    ),
    look=dict(type="socket", style="iec_c14"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        solids=[
            dict(box=[27.3, 31.7, 2.5], r=1.4, bevel=0.5),
            dict(
                xy=[[-12.3, -9.6], [-7.6, -14.2], [7.6, -14.2], [12.3, -9.6], [12.3, 2.2], [-12.3, 2.2]],
                h=20,
                at=[0, 0, -10],
                cut=True,
            ),
            dict(box=[25, 17, 0.5], at=[0, -6, -10.3], colour="#060607"),
            dict(box=[2, 4, 10], at=[-7, -4.6, -10], metal=True, colour="#c9c6bf"),
            dict(box=[2, 4, 10], at=[7, -4.6, -10], metal=True, colour="#c9c6bf"),
            dict(box=[2, 4, 10], at=[0, -8.6, -10], metal=True, colour="#c9c6bf"),
            dict(box=[24.6, 11.6, 0.5], at=[0, 9, 2.2], r=0.5, cut=True),
            dict(box=[24, 11, 0.4], at=[0, 9, 2.0], r=0.5),
            dict(box=[8, 2.4, 0.5], at=[0, 9.4, 2.3], r=0.3),
        ],
    ),
    standard="IEC 60320 C14 inlet",
    material="black plastic",
    colour="#161617",
    finish="satin",
    refs=[("REAR", "inlet and drawer"), ("U77", "on a used unit"), ("GR", "place")],
    build=["Frame, deep mouth with three pins, fuse drawer below."],
)
P.part(
    "voltage_plate",
    "Clear cover over the voltage selector",
    "panel",
    dict(w=rea(12.3, "edge line", 0.6), hgt=rea(48.5, "edge line", 1.0), h=est(1.0, "clear sheet", 0.4)),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.8,
        solids=[
            dict(box=[12.3, 48.5, 1.0], r=2.0, alpha=0.25, colour="#8b8a84"),
            dict(box=[7.2, 14.4, 3], at=[-1.6, 1.8, -1], cut=True),
        ],
    ),
    material="clear plastic",
    colour="#8b8a84",
    finish="gloss, clear",
    detail=["Held by two black screws; a round bite of about 5 mm is cut from its edge beside the upper screw."],
    refs=[("REAR", "outline"), ("U77", "on a used unit")],
    build=["Thin clear sheet."],
    unknown=["whether the sheet is open over the red slide or runs over it: modelled open"],
)
P.part(
    "voltage_switch",
    "Voltage selector, red",
    "switch",
    dict(w=gr(6.6, "opening"), hgt=gr(13.6, "opening"), protrude=est(0.3, "about level with the wall", 0.5)),
    look=dict(type="switch", style="slide"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        solids=[dict(box=[6.4, 13.4, 1.6], at=[0, 0, -1.4]), dict(box=[5.4, 1.2, 0.6], at=[0, 2.4, -0.2], colour="#a3262b")],
    ),
    material="red plastic",
    colour="#d8393c",
    finish="satin; 115 in white",
    refs=[("REAR", "red slide"), ("GR", "opening"), ("U77", "on a used unit")],
    build=["Red block with a finger groove."],
)

# ---- placement: top ------------------------------------------------------------------------------------------------------
CH_ = {2: "1", 3: "2", 4: "3", 5: "4"}
ty = lambda y: top(y, "middle")
P.put("xlr_female", "mic.input", (top(C[0]), ty(26.07)), "mic", "Mic 1 input", label="MIC1 INPUT", manual_ref="1")
P.put("knob_small", "mic.gain", (top(C[0]), ty(56.15)), "mic", "Mic gain", label="MIC GAIN")
for y, n in ((86.24, "TREBLE"), (116.33, "MID"), (146.41, "BASS")):
    P.put("knob_eq", f"mic.{n.lower()}", (top(C[0]), ty(y)), "mic", f"Mic {n.lower()}", label=n)
P.put("toggle_mic", "mic.dj_mic", (top(C[0]), ty(179.0)), "mic", "DJ mic: on, off, talkover", label="DJ MIC")
PAIR = {2: ("PHONO", "LINE"), 3: ("PHONO", "LINE"), 4: ("LINE", "USB"), 5: ("LINE", "MIC2")}
for i in (2, 3, 4, 5):
    x, c = C[i - 1], CH_[i]
    g = f"channel_{c}"
    P.put("toggle_input", f"{g}.input", (top(x), ty(26.07)), g, f"Input, channel {c}", label=" / ".join(PAIR[i]))
    P.put("knob_small", f"{g}.gain", (top(x), ty(56.15)), g, f"Gain, channel {c}", label="GAIN")
    for y, n in ((86.24, "TREBLE"), (116.33, "MID"), (146.41, "BASS")):
        P.put("knob_eq", f"{g}.{n.lower()}", (top(x), ty(y)), g, f"{n.title()}, channel {c}", label=n)
    P.put("led", f"{g}.cue_lamp", (top(x), ty(168.97)), g, f"Cue lamp, channel {c}")
    P.put("cue_key", f"{g}.cue", (top(x), ty(179.0)), g, f"Headphone cue, channel {c}")
    P.put(
        "fader_cap",
        f"{g}.fader",
        (top(x), pic(214.8, "cap as on the maker picture", 0.5)),
        g,
        f"Channel fader {c}",
        type="channel_fader",
        slot=dict(x=x, y0=197.55, y1=257.7, w=3.0),
        scale=dict(x0=R2(x - 11.4), x1=R2(x + 11.4), y0=205.0, y1=250.2, ticks=10, major_every=9),
    )
    for k, y in enumerate((47.13, 53.15, 59.16, 65.18)):
        P.put(
            "led_pale" if k == 0 else "led",
            f"{g}.level_{4 - k}",
            (top(R2(x - 16.04)), ty(y)),
            g,
            f'Level lamp {("+", "0 dB", "-10 dB", "-20 dB")[k]}, channel {c}',
            **(dict(photo_color="#f4efd6") if k == 0 else {}),
        )
P.put("led", "master.power", (top(C[5]), ty(26.07)), "master", "Power lamp", label="POWER")
for s, x in (("l", 280.66), ("r", 290.68)):
    for k in range(10):
        P.put(
            "led_pale" if k == 0 else "led",
            f"master.level_{s}{10 - k}",
            (top(x), ty(R2(38.10 + 6.02 * k))),
            "master",
            f'Master level {s.upper()} {("+10", "+4", "+2", "0", "-2", "-4", "-7", "-10", "-20", "-30")[k]} dB',
            **(dict(photo_color="#f4efd6") if k == 0 else {}),
        )
P.put("knob_small", "master.booth", (top(C[5]), ty(116.33)), "master", "Booth level", label="BOOTH")
P.put("knob_small", "master.balance", (top(C[5]), ty(146.41)), "master", "Balance", label="BALANCE")
P.put("slide_switch", "master.mono_stereo", (top(C[5]), ty(179.0)), "master", "Mono or stereo", label="MONO / STEREO")
P.put(
    "fader_cap",
    "master.fader",
    (top(C[5]), pic(214.8, "cap as on the maker picture", 0.5)),
    "master",
    "Master fader",
    label="MASTER",
    type="channel_fader",
    slot=dict(x=C[5], y0=197.55, y1=257.7, w=3.0),
    scale=dict(x0=R2(C[5] - 11.4), x1=R2(C[5] + 11.4), y0=205.0, y1=250.2, ticks=10, major_every=9),
)
P.put("slide_switch", "cue.mode", (top(C[0]), ty(227.6)), "cue", "Cue: mix or split", label="CUE")
P.put("knob_small", "cue.mix", (top(C[0]), ty(262.74)), "cue", "Cue mix", label="CUE MIX")
P.put("knob_small", "cue.gain", (top(C[0]), ty(292.83)), "cue", "Cue gain", label="CUE GAIN")
P.put("phones_jack", "cue.phones", (top(C[0]), ty(323.92)), "cue", "Headphones")
P.put("knob_assign", "crossfader.assign_a", (top(C[1]), ty(292.82)), "crossfader", "Assign, left side", label="ASSIGN")
P.put("knob_assign", "crossfader.assign_b", (top(C[4]), ty(292.82)), "crossfader", "Assign, right side", label="ASSIGN")
P.put("slide_switch", "crossfader.slope", (top(160.4), ty(292.8)), "crossfader", "Crossfader slope", label="SLOPE")
P.put(
    "crossfader_cap",
    "crossfader.fader",
    (top(160.4), ty(324.8)),
    "crossfader",
    "Crossfader",
    type="crossfader",
    slot=dict(y=324.8, x0=132.0, x1=188.6, w=3.0),
    scale=dict(x0=137.4, x1=183.0, y0=311.5, y1=336.7, ticks=3, major_every=1),
)
# ---- placement: rear -----------------------------------------------------------------------------------------------------
RY = dict(face="rear", face_y=YREAR)
gz = lambda z: gr(z, "height above the desk")
RN = (
    (13.49, "ch1.phono", "PHONO"),
    (27.52, "ch1.line", "LINE"),
    (41.55, "ch2.phono", "PHONO"),
    (55.58, "ch2.line", "LINE"),
    (69.61, "ch3.line", "LINE"),
    (83.64, "ch4.line", "LINE"),
    (115.71, "out.record", "RECORD"),
    (129.74, "out.booth", "BOOTH"),
    (143.77, "out.master", "MASTER"),
)
for x, i, l in RN:
    for z, s, c in ((33.53, "l", "rca_white"), (19.50, "r", "rca_red")):
        P.put(
            "rca",
            f"rear.{i}_{s}",
            (gr(x, "middle"), gz(z)),
            "rear",
            f'{i.replace(".", " ").title()} {s.upper()}',
            label=l,
            style=c,
            **RY,
        )
P.put("jack_mic2", "rear.mic2", (gr(99.7, "middle"), gz(19.5)), "rear", "Mic 2 input", label="MIC 2", **RY)
P.put("xlr_male", "rear.xlr_l", (gr(168.83, "middle"), gz(25.31)), "rear", "Balanced output, left", label="L", **RY)
P.put("xlr_male", "rear.xlr_r", (gr(196.89, "middle"), gz(25.31)), "rear", "Balanced output, right", label="R", **RY)
P.put("usb_b", "rear.usb", (gr(182.86, "middle"), gz(48.55)), "rear", "USB, channel 3", label="CH3 USB", **RY)
P.put("ground_post", "rear.ground", (gr(13.49, "middle"), gz(50.56)), "rear", "Phono ground", label="GND", **RY)
P.put("power_switch", "rear.power", (gr(283.08, "middle"), gz(49.56)), "rear", "Power", label="POWER", **RY)
P.put("mains_inlet", "rear.inlet", (gr(283.08, "middle"), gz(23.51)), "rear", "Mains inlet with fuse", **RY)
P.put(
    "voltage_switch",
    "rear.voltage",
    (gr(308.1, "middle"), gz(28.5)),
    "rear",
    "Input voltage selector",
    label="INPUT VOLTAGE",
    **RY,
)
P.place("voltage_plate", "rear.voltage_plate", rea(306.5, "middle"), YREAR, rea(30.3, "middle"), face="rear")

# ---- printing ------------------------------------------------------------------------------------------------------------
INK = "#e6e7e9"


def say(t, cx, cy, hh, wd=None, **k):
    wd = wd or len(t) * hh * 0.72
    P.text(t, [R2(cx - wd / 2), R2(cy - hh / 2), R2(cx + wd / 2), R2(cy + hh / 2)], "ORTHO", color=INK, **k)


def bar(x0, y0, x1, y1):
    P.print("printed_line", [x0, y0, x1, y1], "ORTHO", color=INK)


def path(pts, m=0.7):
    P.print(
        "printed_path" if len(pts) > 2 else "printed_line",
        [
            R2(min(p[0] for p in pts) - m / 2),
            R2(min(p[1] for p in pts) - m / 2),
            R2(max(p[0] for p in pts) + m / 2),
            R2(max(p[1] for p in pts) + m / 2),
        ],
        "ORTHO",
        points=pts,
        line_mm=m,
        color=INK,
    )


def lines(L, m=0.7):
    P.print(
        "printed_lines",
        [
            R2(min(min(q[0], q[2]) for q in L)),
            R2(min(min(q[1], q[3]) for q in L) - m / 2),
            R2(max(max(q[0], q[2]) for q in L)),
            R2(max(max(q[1], q[3]) for q in L) + m / 2),
        ],
        "ORTHO",
        points=[[R2(v) for v in q] for q in L],
        line_mm=m,
        color=INK,
    )


for x in (57.3, 259.3):
    bar(x, 32.0, R2(x + 2.6), 250.3)
for x in (110.35, 160.4, 210.55):
    path([[x, 32.0], [x, 173.0 if x == 160.4 else 250.3]], 1.25)
path([[160.4, 184.0], [160.4, 250.3]], 1.25)


def ring(cx, cy, r0, r1, marks):
    P.print(
        "printed_ticks",
        [R2(cx - r1), R2(cy - r1), R2(cx + r1), R2(cy + r1)],
        "ORTHO",
        centre=[cx, cy],
        r0=r0,
        r1=r1,
        marks=marks,
        color=INK,
    )


for i, x in enumerate(C[:5]):
    say("MIC GAIN" if i == 0 else "GAIN", x, 67.5, 2.3, 13.2 if i == 0 else 6.6)
    say("MIN", x - 8.6, 64.2, 1.7, 3.6)
    say("MAX", x + 9.0, 64.2, 1.7, 4.4)
    ring(x, 56.15, 7.6, 10.0, [[0, 0.7], [212, 0.9], [148, 0.9]])
    for y, n, wd in ((86.24, "TREBLE", 10.4), (116.33, "MID", 4.8), (146.41, "BASS", 6.6)):
        say(n, x, R2(y + 12.8), 2.3, wd)
        say("-10dB" if i == 0 else "-30dB", x - 10.0, y + 9.6, 1.6, 5.4)
        say("+10dB", x + 10.0, y + 9.6, 1.6, 5.6)
        ring(x, y, 9.4, 11.8, [[0, 0.9], [214, 0.9], [146, 0.9]])
for x, y, n, a, b, wd in (
    (C[5], 116.33, "BOOTH", "MIN", "MAX", 8.6),
    (C[5], 146.41, "BALANCE", "L", "R", 11.6),
    (C[0], 262.74, "CUE MIX", "CUE", "PGM", 11.4),
    (C[0], 292.83, "CUE GAIN", "MIN", "MAX", 13.0),
):
    say(n, x, R2(y + 11.4), 2.3, wd)
    say(a, x - 8.8, R2(y + 8.1), 1.7, 3.6 if len(a) > 1 else 1.3)
    say(b, x + 9.0, R2(y + 8.1), 1.7, 4.2 if len(b) > 1 else 1.4)
    ring(x, y, 7.6, 10.0, [[0, 0.7], [212, 0.9], [148, 0.9]] if n != "CUE MIX" else [[212, 0.9], [148, 0.9]])
for i in (2, 3, 4, 5):
    x = C[i - 1]
    a, b = PAIR[i]
    say(a, x - 4.0 if a == "PHONO" else x - 4.6, 33.0, 2.4, 8.5 if a == "PHONO" else 5.5)
    say(b, x + 6.0, 33.0, 2.4, {"LINE": 5.5, "USB": 4.8, "MIC2": 6.0}[b])
    for y, t, wd in ((47.0, "+4", 2.8), (53.0, "0", 1.4), (59.0, "-10", 3.2), (65.0, "-20", 3.4)):
        say(t, R2(x - 19.6), y, 1.6, wd)
    P.print("printed_frame", [R2(x - 4.0), 186.8, R2(x + 4.0), 194.6], "ORTHO", corner_r=1.5, line_mm=0.8, color=INK)
    say(CH_[i], x, 190.7, 4.0, 1.7 if i == 2 else 2.7)
for x in C[1:]:
    for m, ks in ((1.0, (0, 9)), (0.7, range(1, 9))):
        lines([[x + a, 204.9 + 5.02 * k, x + b, 204.9 + 5.02 * k] for k in ks for a, b in ((-11.4, -1.7), (1.7, 11.4))], m)
say("MIC1 INPUT", C[0], 41.0, 2.3, 14.5)
say("DJ MIC", C[0], 171.0, 4.0, 13.7)
for t, x, wd in (("ON", 27.7, 3.4), ("OFF", 35.0, 4.2), ("TALKOVER", 46.3, 11.5)):
    say(t, x, 186.1, 2.3, wd)
say("CUE", 35.5, 220.7, 4.2, 8.3)
say("MIX", 30.2, 233.2, 2.3, 4.5)
say("SPLIT", 41.2, 233.2, 2.3, 6.3)
path([[35.12, 237.3], [35.12, 250.6]], 0.8)
say("POWER", 286.0, 21.2, 2.3, 9.0)
for k, t in enumerate(("+10", "+4", "+2", "0", "-2", "-4", "-7", "-10", "-20", "-30")):
    say(t, C[5], R2(38.1 + 6.02 * k), 1.6, 1.3 if t == "0" else len(t) * 1.25)
say("L", 280.6, 97.0, 2.2, 1.4)
say("R", 290.7, 97.0, 2.2, 1.6)
path([[C[5], 130.3], [C[5], 135.7]], 0.8)
say("MONO", 277.0, 173.6, 2.5, 8.0)
say("STEREO", 295.0, 173.6, 2.5, 10.0)
path([[276.8, 176.2], [276.8, 178.8], [279.3, 178.8]], 0.6)
path([[295.0, 176.2], [295.0, 178.8], [292.5, 178.8]], 0.6)
say("MASTER", 286.0, 190.8, 4.0, 17.4)
for x in (C[1], C[4]):
    say("ASSIGN", x, 305.3, 2.7, 11.0)
    ring(x, 292.82, 9.6, 12.2, [[-60, 0.9], [-30, 0.9], [0, 0.9], [30, 0.9], [60, 0.9]])
    for a, t, wd in ((-63, "OFF", 4.4), (-30, "1", 1.2), (0, "2", 1.6), (30, "3", 1.6), (62, "4", 1.8)):
        say(t, R2(x + 14.4 * math.sin(math.radians(a))), R2(292.82 - 14.4 * math.cos(math.radians(a))), 2.3, wd)
path([[97.0, 292.8], [125.2, 292.8], [137.4, 305.0]], 0.9)
path([[223.8, 292.8], [196.4, 292.8], [183.1, 305.0]], 0.9)
say("SLOPE", 160.6, 297.8, 2.4, 7.3)
P.print(
    "printed_icon",
    [148.3, 291.3, 152.9, 294.4],
    "ORTHO",
    icon="slow crossfade: two crossing lines",
    line_mm=0.6,
    color=INK,
    outlines=[
        [
            [148.3, 291.4],
            [149.6, 291.7],
            [151.6, 294.0],
            [152.9, 294.3],
            [152.9, 294.0],
            [151.8, 293.7],
            [149.8, 291.4],
            [148.3, 291.1],
        ],
        [
            [148.3, 294.3],
            [149.6, 294.0],
            [151.6, 291.7],
            [152.9, 291.4],
            [152.9, 291.1],
            [151.4, 291.4],
            [149.4, 293.7],
            [148.3, 294.0],
        ],
    ],
)
P.print(
    "printed_icon",
    [168.4, 291.3, 172.9, 294.4],
    "ORTHO",
    icon="sharp cut: flat top with two steep feet",
    line_mm=0.6,
    color=INK,
    outlines=[
        [[168.4, 291.3], [172.9, 291.3], [172.9, 291.9], [168.4, 291.9]],
        [[169.6, 291.9], [170.2, 291.9], [169.2, 294.4], [168.6, 294.4]],
        [[171.1, 291.9], [171.7, 291.9], [172.7, 294.4], [172.1, 294.4]],
    ],
)
P.print(
    "printed_lines",
    [136.8, 311.5, 183.6, 336.7],
    "ORTHO",
    points=[[x, a, x, b] for x in (137.4, 160.4, 183.0) for a, b in ((311.5, 322.0), (325.2 + 0.8, 336.7))],
    line_mm=1.2,
    color=INK,
)
hp = [[R2(35.0 + 3.3 * math.sin(math.radians(a))), R2(334.4 - 3.3 * math.cos(math.radians(a)))] for a in range(-118, 119, 12)]
hq = [[R2(35.0 + 2.5 * math.sin(math.radians(a))), R2(334.4 - 2.5 * math.cos(math.radians(a)))] for a in range(118, -119, -12)]
P.print(
    "printed_icon",
    [31.3, 331.0, 38.7, 337.9],
    "ORTHO",
    icon="headphones",
    color=INK,
    outlines=[
        hp + hq,
        [[32.2, 335.6], [34.2, 334.6], [34.4, 337.8], [33.2, 337.6]],
        [[37.8, 335.6], [35.8, 334.6], [35.6, 337.8], [36.8, 337.6]],
    ],
)
P.brand([109.5, 264.4, 211.0, 282.4], "ORTHO", "maker logo")
P.brand([277.8, 264.5, 296.3, 282.5], "ORTHO", "model name")


def rsay(t, x0, z0, x1, z1, c=INK, **k):
    P.print("printed_text", [x0, z0, x1, z1], "REAR", face="rear", text=t, size_mm=R2(z1 - z0), color=c, **k)


def rl(L, m=0.6):
    P.print(
        "printed_lines",
        [
            R2(min(min(q[0], q[2]) for q in L)),
            R2(min(min(q[1], q[3]) for q in L)),
            R2(max(max(q[0], q[2]) for q in L)),
            R2(max(max(q[1], q[3]) for q in L)),
        ],
        "REAR",
        face="rear",
        points=L,
        line_mm=m,
        color=INK,
    )


P.print("printed_fill", [3.0, 56.4, 107.7, 59.9], "REAR", face="rear", color=INK, corner_r=0.6)
P.print("printed_fill", [108.8, 43.3, 153.8, 46.7], "REAR", face="rear", color=INK, corner_r=0.6)
rl(
    [
        [3.1, 8.0, 3.1, 56.4],
        [107.6, 8.0, 107.6, 56.4],
        [3.1, 8.0, 107.6, 8.0],
        [3.1, 12.0, 107.6, 12.0],
        [76.2, 12.0, 76.2, 56.4],
        [62.0, 12.0, 62.0, 56.4],
        [33.7, 12.0, 33.7, 56.4],
        [17.2, 45.6, 17.2, 56.4],
        [3.1, 45.6, 17.2, 45.6],
    ]
)
rl([[108.9, 8.0, 108.9, 43.3], [153.7, 8.0, 153.7, 43.3], [108.9, 8.0, 153.7, 8.0], [108.9, 12.0, 153.7, 12.0]])
DK = "#1a1a1b"
for t, a, b in (("CH 4", 89.0, 94.5), ("CH 3", 66.2, 71.8), ("CH 2", 45.0, 50.6), ("CH 1", 23.8, 29.2), ("GND", 9.8, 14.6)):
    rsay(t, a, 57.1, b, 59.2, DK, level=0.02)
for t, a, b in (("MASTER", 138.8, 148.2), ("BOOTH", 125.6, 133.4), ("RECORD", 110.8, 119.9)):
    rsay(t, a, 44.0, b, 46.1, DK, level=0.02)
for t, x, wd in (
    ("PHONO", 12.5, 8.2),
    ("LINE", 26.6, 5.0),
    ("PHONO", 40.8, 8.2),
    ("LINE", 55.0, 5.0),
    ("LINE", 69.2, 5.0),
    ("LINE", 83.2, 5.0),
):
    rsay(t, R2(x - wd / 2), 41.0, R2(x + wd / 2), 43.1)
for x in (5.4, 150.7):
    rsay("L", x - 0.6, 32.4, x + 0.6, 34.4)
    rsay("R", x - 0.7, 18.4, x + 0.7, 20.4)
rsay("MIC 2", 95.8, 30.3, 102.6, 32.4)
rsay("INPUTS", 55.8, 9.0, 64.6, 11.0)
rsay("OUTPUTS", 126.0, 9.0, 136.6, 11.0)
rsay("BALANCED OUTPUT", 171.0, 9.5, 193.0, 11.5)
rsay("R", 195.9, 38.3, 197.6, 40.5)
rsay("L", 168.1, 38.3, 169.4, 40.5)
rsay("CH3 USB", 177.4, 55.9, 187.8, 58.1)
rsay("POWER", 279.0, 58.7, 287.3, 60.6)
rsay("INPUT", 304.8, 40.0, 311.6, 42.0)
rsay("VOLTAGE", 303.4, 37.2, 313.2, 39.3)
rsay("115", 304.9, 30.4, 309.0, 32.6, level=0.4)
P.brand([199.0, 66.0, 273.0, 79.0], "REAR", "maker logo", face="rear")
P.brand([177.0, 66.0, 189.0, 79.0], "REAR", "model name", face="rear")
P.brand([227.0, 12.0, 270.0, 56.0], "REAR", "power figures, approval marks and the caution box", face="rear")
P.brand([137.0, 67.5, 153.0, 78.5], "REAR", "maker address", face="rear")

P.gaps = [
    "The crossfader slot is 60.2 long on the drawing and 56.6 between the inner screws on the used unit; the photo is used.",
    "Bottom: no picture from below was found; the feet are seen from behind only, their depth and any vents or labels are not known.",
    "Left and right: no straight picture of the ends; the left end is on both three-quarter maker pictures (five screws), the right end on the used photo and plain as far as it is seen.",
    "Front: no straight picture; the used photo from the front left shows a plain wall.",
    "Inside: no service manual or inside picture was found. The spare part shop lists this mixer without any products.",
    "Older versions differ in colour and print: grey plate with black knobs, or all black with CH1 to CH4 in words and five scale lines beside the crossfader; the sheet metal and every place are the same.",
    "Looked for pictures on numark.com, Audiofanzine, Marktplaats, Long & McQuade, promenademusic and other shops.",
]
P.brief = dict(
    summary="Four-channel club mixer in black steel with light grey EQ knobs, black wedge faders with white lines and red level lamps.",
    start_from="Numark M4 (same knobs, caps, toggles, lamps and rear sockets).",
    new_shapes=[
        "Slim conical knobs with pointed notches from the top edge and a foot that flares into the opening.",
        "Wedge fader caps with a white line over the top and down both ends.",
        "Flat paddle levers with a swelling foot in long openings.",
        "Top plate that stands 1.5 mm over the walls.",
    ],
)
P.play = [
    "The toggle over each channel picks its source; channel 3 takes USB, channel 4 the second mic.",
    "GAIN, TREBLE, MID, BASS and a fader for each channel; the round key sends it to the headphones.",
    "ASSIGN picks which channel each side of the crossfader plays; SLOPE sets its curve.",
    "DJ MIC: on, off or talkover.",
    "CUE MIX blends headphones between cue and program; MIX / SPLIT puts them on one ear each.",
]
R = P.raw
for k, f in (("ANGLE", "angle"), ("ANGLE2", "angle2"), ("U72", "u72"), ("U70", "u70"), ("U78", "u78")):
    if os.path.exists(f"{R}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if os.path.exists(f"{R}/work/flat.json"):
    P.flat_file("ORTHO", "work/flat.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
