"""Gemini MDJ-900 packet. Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
x and y of everything on the top were read on the maker's straight picture (TOP, 2500 px) after its lens distortion was taken out, heights with
six more pictures whose cameras were solved together (HERO, FRONT, RIGHT, REAR: maker; B06, B07: a real unit). Fit scripts are not part of the packet.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "gemini-mdj-900"


# small signs as polygons in a unit square (x right, y down), read on the straight pictures
def bar(x0, y0, x1, y1):
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


def ringbox(x0, y0, x1, y1, a):
    return [bar(x0, y0, x1, y0 + a), bar(x0, y1 - a, x1, y1), bar(x0, y0, x0 + a, y1), bar(x1 - a, y0, x1, y1)]


def ball(x, y, rx, ry):
    return [[x + rx * math.cos(k * math.pi / 8), y + ry * math.sin(k * math.pi / 8)] for k in range(16)]


NETWORK = (
    ringbox(0.29, 0, 0.68, 0.36, 0.13)
    + [bar(0.42, 0.34, 0.55, 0.44), bar(0, 0.42, 1, 0.55), bar(0.19, 0.53, 0.32, 0.63), bar(0.68, 0.53, 0.81, 0.63)]
    + ringbox(0.06, 0.61, 0.45, 1, 0.13)
    + ringbox(0.55, 0.61, 0.94, 1, 0.13)
)
TRIDENT = [
    [[0.47, 0], [0.72, 0.2], [0.22, 0.2]],
    bar(0.39, 0.19, 0.55, 0.8),
    ball(0.45, 0.88, 0.25, 0.12),
    ball(0.18, 0.37, 0.18, 0.09),
    bar(0.64, 0.2, 1, 0.39),
    [[0.11, 0.42], [0.25, 0.42], [0.3, 0.58], [0.47, 0.67], [0.47, 0.76], [0.2, 0.64]],
    [[0.75, 0.38], [0.89, 0.38], [0.83, 0.52], [0.53, 0.66], [0.53, 0.57], [0.72, 0.48]],
]
LYING = [[[1 - y, x] for x, y in q] for q in TRIDENT]
PADLOCK = [bar(0, 0.45, 1, 1), bar(0.15, 0.1, 0.32, 0.5), bar(0.68, 0.1, 0.85, 0.5), bar(0.15, 0, 0.85, 0.15)]


def sign(shape, x0, y0, x1, y1, up=False):
    return [
        [[round(x0 + x * (x1 - x0), 2), round((y1 - y * (y1 - y0)) if up else (y0 + y * (y1 - y0)), 2)] for x, y in q]
        for q in shape
    ]


P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
DJC = "com_Gemini-MDJ-900-Professional-DJ-Deck-CDMedia-Player000"
P.source(
    "SPEC",
    url="https://www.farnell.com/datasheets/3774876.pdf",
    title="Maker's manual, MDJ-900: specifications, control list",
    kind="page",
)
P.source("TOP", DJC + "12.jpg", title="Maker picture, straight from above, 2500 px", tag="photo", tol=0.3)
P.source("HERO", DJC + "13.jpg", title="Maker picture, three-quarter view, 2500 px", tag="photo", tol=0.4)
P.source("RIGHT", DJC + "14.jpg", title="Maker picture, right end, 2500 px", tag="photo", tol=0.4)
P.source("FRONT", DJC + "15.jpg", title="Maker picture, front, 2500 px", tag="photo", tol=0.4)
P.source("REAR", DJC + "16.jpg", title="Maker picture, rear, 2500 px", tag="photo", tol=0.4)
P.source(
    "B06", "bonedo_06_Gemini_MDJ-900.jpg", title="Bonedo test, a real unit from the left front, 4064 px", tag="photo", tol=0.5
)
P.source("B07", "bonedo_07_Gemini_MDJ-900.jpg", title="Bonedo test, a real unit from behind, 2032 px", tag="photo", tol=0.5)
P.source("B09", "bonedo_Gemini_MDJ-Test_09.jpg", title="Bonedo test, close-up of knobs and lit keys")
P.source("D02", DJC + "02.jpg", title="Display and BROWSE knob in use, 1000 px")
P.source("D03", DJC + "03.jpg", title="Jog plate and its centre window in use, 1000 px")
P.source("D04", DJC + "04.jpg", title="CUE and PLAY/PAUSE close, 1000 px")
P.source("D08", DJC + "08.jpg", title="Display housing with a USB stick in the port, 1000 px")
P.source("D09", DJC + "09.jpg", title="Tempo cap and right end wall close, 1000 px")
P.source("D11", DJC + "11.jpg", title="REV and search keys close, 1000 px")
P.source("DELA", "delamar_gemini_mdj-900_test.jpg", title="Delamar test, a real unit, 1687 px")
P.source("DFADER", "delamar_gemini_mdj-900_test__fader.jpg", title="Delamar test, tempo slider close")
P.source("USED", "marktplaats_3d5a82d8-2569-4d3d-abbf-79fef529c0a1.jpg", title="Used unit, left front")
P.source("USEDR", "marktplaats_5839be39-82bc-4256-aaf6-8815be1fba3a.jpg", title="Used unit, rear")
P.source("D01", DJC + "01.jpg", title="Rear panel in use, 1000 px")

t = lambda v, how=None, tol=0.3: photo(v, "TOP", how, tol)  # read on the undistorted straight picture
m = lambda v, how=None, tol=0.4: photo(v, "TOP+HERO+B06+B07", how or "outline fitted in four solved pictures at once", tol)
rt = lambda v, how=None, tol=0.4: photo(v, "RIGHT", how, tol)
fr = lambda v, how=None, tol=0.4: photo(v, "FRONT", how, tol)
rr = lambda v, how=None, tol=0.3: photo(v, "REAR+B07", how or "both rear pictures, laid flat on the sunk panel", tol)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(304.8, "SPEC", "12 in, printed as 304 mm"), photo(
    334.0, "TOP+RIGHT", "seam line at the front to the rear corner posts", 0.6
)
H = photo(85.3, "FRONT+RIGHT+HERO+B06", "desk under the rubber feet to the flat top face", 0.8)
FOOT = photo(10.0, "REAR+RIGHT+FRONT", "desk to the lowest flat face of the bottom case", 0.8)
P.identity = dict(
    brand="Gemini",
    model="MDJ-900",
    maker="Gemini Sound (Innovative Concepts and Design)",
    category="media-player",
    decks=1,
    mixer_channels=0,
    year_released=tp(2015, "B06", "year of the reviews"),
    status="discontinued",
    naming='Show as "in the style of a tabletop media player"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t(6.0, "rear corners, seen from above; the front corners are almost sharp (about 1)", 1.5),
    published=dict(
        width_mm=pub(304.0, "SPEC", "12 in = 304.8; the manual prints 304"),
        depth_mm=pub(333.4, "SPEC", "13.125 in"),
        height_mm=pub(114.3, "SPEC", "4.5 in, desk to the top of the BROWSE knob"),
        weight_kg=pub(3.3, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=photo(114.9, "RIGHT", "highest point: rear edge of the BROWSE knob", 0.6),
        front_bevel=dict(from_y=t(322.4), to_y=t(333.0), z_rear=85.3, z_front=rt(81.7)),
        seam_z=photo(29.6, "FRONT+RIGHT+REAR", "joint line of the two case halves", 0.4),
    ),
    feet=dict(
        count=4,
        dia_mm=42.5,
        centres_mm=[[35.2, 50.7], [268.7, 50.7], [35.2, 294.5], [268.6, 295.8]],
        note="round pots with a rubber disc under them",
    ),
    engine=dict(
        body_color="#1c1c1e",
        face_color="#1d1d1f",
        top_color="#212227",
        legend_color="#dfe3e6",
        legend_dim_color="#a9adb0",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="left_strip", x=[0.8, 45.0], finish="fine leather grain"),
        dict(id="centre", x=[45.8, 258.6], finish="fine leather grain"),
        dict(id="right_strip", x=[259.4, 303.5], finish="fine leather grain"),
    ],
    seams=[dict(x=45.4), dict(x=259.0)],
)
P.materials = [
    dict(
        part="upper case",
        material="ABS (est)",
        finish="matt black with a fine leather grain; the front bevel and the walls have a coarser grain",
        color="#212227",
        src="TOP",
    ),
    dict(part="bottom case", material="ABS (est)", finish="matt black, fine grain", color="#1c1c1e", src="FRONT"),
    dict(
        part="jog plate",
        material="metal or metal-look sheet",
        finish="fine concentric grooves, grey-blue",
        color="#4a5a6b",
        src="TOP",
    ),
]
P.specs = dict(
    power=pub(10, "SPEC", "about 10 W, 100-240 V 50/60 Hz"),
    weight_kg=pub(3.3, "SPEC"),
    display=pub(4.3, "SPEC", "inch, colour LCD"),
    line_out="about 1.0 V",
    media="USB stick (no CD)",
    link="Ethernet",
)
P.io = [
    dict(panel="rear", what="AC inlet, 2-pole (C8)", count=1),
    dict(panel="rear", what="LINK, RJ45", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="LINE OUT, RCA pair", count=1),
    dict(panel="rear", what="DIGITAL OUT, RCA", count=1),
    dict(panel="top", what="USB type A under a hinged cover", count=1),
]
P.check("depth over everything", 334.0, 333.4, "SPEC", 0.5)
P.check("width at the joint line", 304.7, 304.8, "SPEC", 0.5)
P.check("overall height, desk to the top of the BROWSE knob (this height was not used for the scale)", 114.9, 114.3, "SPEC", 1.0)
P.check(
    "display window diagonal against the published 4.3 in (109.2 mm lit): lit field 95.7 x 53.9",
    math.hypot(95.7, 53.9),
    109.2,
    "SPEC",
    1.5,
)

# ---- case pieces -----------------------------------------------------------------------------------------------------------
hw, hd = 152.4, 167.0
rear_round = [
    [-hw, hd],
    [hw, hd],
    [hw, -hd + 6],
    [hw - 0.5, -hd + 3.6],
    [hw - 1.8, -hd + 1.8],
    [hw - 3.6, -hd + 0.5],
    [hw - 6, -hd],
    [-hw + 6, -hd],
    [-hw + 3.6, -hd + 0.5],
    [-hw + 1.8, -hd + 1.8],
    [-hw + 0.5, -hd + 3.6],
    [-hw, -hd + 6],
]
P.part(
    "upper_case",
    "Upper case: walls, front bevel and rear corner posts",
    "chassis",
    dict(w=W, d=D, h=H - photo(29.6, "FRONT+RIGHT+REAR", "joint line", 0.4)),
    dims=dict(
        top_edge_x0=t(0.8),
        top_edge_x1=t(303.5),
        bevel_run=t(10.6),
        bevel_drop=rt(3.6),
        side_draft=fr(1.1, "each end leans in from the joint line to the top"),
        rear_recess_x0=rr(26.3),
        rear_recess_x1=rr(277.3),
        rear_recess_top_z=rr(59.5, None, 0.6),
        rear_recess_depth=rr(7.1, "8.0 at its top, 6.0 at its foot", 1.0),
        wall=est(2.5, "usual wall of a moulded case", 0.8),
        end_lettering_depth=est(0.8, "narrow lit edges on the straight end picture", 0.4),
    ),
    profile=dict(
        what="outline seen from the right end, narrowed upward, rear corners rounded, sunk field in the rear wall; heights from the desk",
        c="photo",
        src="RIGHT",
        tol=0.5,
        solids=[
            dict(
                side=[[-hd, 29.6], [-hd, 85.3], [155.4, 85.3], [166.0, 81.7], [hd, 29.6]],
                w=304.8,
                within=[
                    dict(pts=[[-hw, 29.5], [-hw + 1.1, 85.4], [hw - 1.1, 85.4], [hw, 29.5]], d=400),
                    dict(xy=rear_round, h=100),
                ],
            ),
            dict(box=[251.0, 18.6, 49.9], at=[-0.6, -hd, 9.6], cut=True),
            dict(box=[299.8, 314.0, 60], at=[0, 1.0, 28.0], cut=True),
            dict(box=[301.4, 321.2, 10], at=[-0.25, -hd + 161.4, 83.3], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1d1d1f",
    finish="matt, fine leather grain",
    detail=[
        "The top is level; only the front edge is bevelled: 10.6 mm long, 3.6 mm down.",
        "Each end wall carries large sunk lettering of the maker, y 100.8 to 233.4, z 38 to 77.7: a blank zone.",
        "The rear wall is sunk 7 mm between two corner posts, from z 59.5 down.",
        "In the real unit the top is one moulding with these walls; the three plates of this packet are only cut out of it so that the openings can be made.",
    ],
    refs=[
        ("RIGHT", "end wall and bevel"),
        ("FRONT", "front wall"),
        ("REAR", "rear wall and posts"),
        ("B06", "left end and front"),
        ("USED", "wear and gloss"),
    ],
    build=[
        "Extrude the side outline along the width, 1.1 mm draft on both ends.",
        "Round the two rear upright edges 6 mm, all others 0.5 to 1 mm.",
        "Cut the sunk field into the rear wall.",
    ],
    unknown=["wall thickness", "depth of the sunk end lettering"],
)
bx = lambda q, x: q * (x - 152.4)
belly_z = lambda x: 10 + (x - 280) * 0.635  # right-hand slope of the belly, x as on the top
ny, nz = 0.536, 0.844
vents = []
for y0, y1 in ((171.4, 219.5), (86.9, 134.8)):
    for i in range(17):
        y = y0 + (y1 - y0) * i / 16
        for q in (1, -1):
            vents.append(
                dict(
                    box=[1.1, 14.5, 0.3],
                    at=[round(q * (291.2 - 152.4), 2), round(y - hd, 2), round(belly_z(291.2) - 0.05, 2)],
                    axis=[q * ny, 0, -nz],
                    colour="#030303",
                )
            )
P.part(
    "bottom_case",
    "Bottom case: band, sloping belly, notched front corners",
    "panel",
    dict(w=W, d=D, h=photo(19.6, "FRONT+RIGHT+REAR", "joint line to the flat underside", 0.8)),
    dims=dict(
        band_h_front=fr(6.6),
        band_h_side=rt(5.0),
        flat_x0=rr(24.5, "rear view", 0.8),
        flat_x1=rr(279.5, "rear view", 0.8),
        flat_front_y=photo(315, "FRONT", "front edge of the flat underside", 3),
        notch_y=rt(263.5, "front corners are cut back to z 23 from here to the front, for the front feet", 1.5),
        belly_front_x0=fr(64.4, None, 1.0),
        belly_front_x1=fr(239.7, None, 1.0),
        step_y=rt(243.3, "the underside steps 0.8 mm lower behind this line", 1),
        vent_slots_per_side=rt(34, "counted: two groups of 17", 0),
        vent_pitch=rt(3.0, None, 0.05),
        vent_w=rt(1.1, None, 0.3),
        vent_len=rt(14.5, "along the slope", 1.5),
        vent_y=[rt(86.9, None, 1), rt(134.8, None, 1), rt(171.4, None, 1), rt(219.5, None, 1)],
        screw_hole_y=[rt(48.5, None, 1.5), rt(146.4, None, 1.5)],
        screw_hole_dia=rt(8.0, None, 1),
        wall=est(2.5, "usual wall of a moulded chassis", 0.8),
    ),
    profile=dict(
        what="heights from the flat underside (10 mm above the desk)",
        c="photo",
        src="FRONT",
        tol=0.8,
        solids=[
            dict(
                pts=[[-152.4, 19.6], [-152.4, 15.6], [-147.2, 13.0], [147.2, 13.0], [152.4, 15.6], [152.4, 19.6]],
                d=323.7,
                at=[0, 9.3 + 161.85 - hd, 0],
                within=dict(box=[400, 334, 100], at=[0, 0, -20]),
            ),
            dict(pts=[[-150.4, 14.6], [-127.9, 0], [127.1, 0], [149.6, 14.6]], d=252.7, at=[0, 9.3 + 126.35 - hd, 0]),
            dict(
                side=[[90, 13.4], [95, 0], [148, 0], [165.5, 13.4]],
                w=184,
                within=dict(pts=[[-91.9, 13.4], [-88.0, 0], [87.3, 0], [91.4, 13.4]], d=400),
            ),
            dict(
                pts=[[-152.4, 19.6], [-152.4, 15.2], [-149, 12.0], [-128.4, 0], [-126.1, 0], [-126.1, 19.6]],
                d=9.3,
                at=[0, 4.65 - hd, 0],
            ),
            dict(
                pts=[[152.4, 19.6], [152.4, 15.2], [149, 12.0], [127.2, 0], [124.9, 0], [124.9, 19.6]],
                d=9.3,
                at=[0, 4.65 - hd, 0],
            ),
        ]
        + [dict(v, at=[v["at"][0], v["at"][1], round(v["at"][2] - 10.0, 2)]) for v in vents]
        + [
            dict(
                cyl=[8.0, 0.3], at=[q * 144.5, y - hd, round(belly_z(296.9) - 10.05, 2)], axis=[q * ny, 0, -nz], colour="#050505"
            )
            for q in (1, -1)
            for y in (48.5, 146.4)
        ],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#1c1c1e",
    finish="matt, fine grain",
    detail=[
        "Right slope: two groups of 17 slots and two round screw holes, seen on the straight end picture. The left slope is hidden in every picture and is taken as its mirror image (estimate).",
        "No picture shows the underside: its flat middle, screws, ribs and rating plate are not known.",
    ],
    refs=[
        ("FRONT", "band, corners, belly from the front"),
        ("RIGHT", "vents, screw holes, belly from the right"),
        ("REAR", "sloping ends from behind"),
        ("B06", "left band"),
    ],
    build=[
        "Prisms as in the profile.",
        "Cut the vent slots and screw holes into both slopes.",
        "Feet stand in pockets of the belly.",
    ],
    unknown=["whole underside", "left slope"],
)
for k, x0, x1, nm in (
    ("left", 0.8, 45.0, "Top face, left strip"),
    ("centre", 45.8, 258.6, "Top face, centre"),
    ("right", 259.4, 303.3, "Top face, right strip"),
):
    P.part(
        f"top_{k}",
        nm,
        "plate",
        dict(w=t(x1 - x0), d=t(321.2, "rear edge to the front bevel"), h=est(2.0, "usual wall of a moulded cover", 0.7)),
        dims=dict(
            groove_w=t(0.8, "dark groove between the strips", 0.3), groove_depth=est(0.8, "dark line, depth not visible", 0.5)
        ),
        look=dict(type="plate"),
        material="ABS (est), one moulding with the walls",
        colour="#212227",
        finish="matt, fine leather grain, lead-white print",
        refs=[("TOP", "outline, openings and print"), ("HERO", "grooves and gloss"), ("D11", "grain close up")],
        build=["Flat plate; cut one opening for every control.", "A groove 0.8 mm wide separates it from the next strip."],
        unknown=["true thickness"],
    )
A14 = 14.03
sn, cs = math.sin(math.radians(A14)), math.cos(math.radians(A14))
P.plane(
    "screen",
    (photo(51.5, "TOP", None, 0.3), photo(4.33, "TOP+RIGHT", None, 0.4), photo(105.87, "TOP+HERO+B06+RIGHT", None, 0.4)),
    photo(A14, "TOP+HERO+B06", "plane fitted to 159 and 176 marks", 0.3),
    (photo(201.2, "TOP", None, 0.4), photo(85.3, "TOP+RIGHT", None, 0.5)),
    "TOP",
    "the raised display housing",
)
U = lambda x: round(x - 51.5, 2)
V = lambda v: round(v + 0.9, 2)  # v was read from the line y = 5.2


def on_face(
    u, v, h
):  # a place on the leaning face -> the housing piece's own x, y (from its middle, toward the player) and height
    return [round(u - 100.6, 2), round(4.33 + v * cs + h * sn - 43.7, 2), round(105.87 - 85.3 - v * sn + h * cs, 2)]


cut = lambda x, v, w, d, deep, r=0.8: dict(
    box=[w, d, deep + 5], r=r, at=on_face(U(x), V(v), -deep), axis=[0, round(sn, 4), round(cs, 4)], cut=True
)
slit = lambda u, v, w, d, turn=0: dict(
    box=[w, d, 5.4], at=on_face(u, v, -0.4), axis=[0, round(sn, 4), round(cs, 4)], turn=turn, cut=True
)
joint = [
    slit(100.7, 1.6, 197.7, 0.5),
    slit(100.5, 84.9, 201.4, 0.5),
    slit(0.55, 43.2, 0.5, 83.4, 1.5),
    slit(200.7, 43.2, 0.5, 83.4, -1.13),
]
P.part(
    "screen_housing",
    "Raised display housing",
    "panel",
    dict(
        w=t(204.6, "at its foot; 201.3 along the upper edge", 0.5),
        d=t(86.8),
        h=photo(20.6, "RIGHT+HERO", "rear edge above the top face", 0.5),
    ),
    dims=dict(
        lean_deg=photo(A14, "TOP+HERO+B06", None, 0.3),
        rear_wall_lean=rt(4.0, "its top edge stands 4 mm in front of its foot", 0.6),
        side_draft=photo(1.6, "TOP+HERO", "each side, foot wider than the upper edge", 0.4),
        joint_rear=t(1.6, "a joint line runs round the face, this far inside the rear edge", 0.4),
        joint_side=t(1.7, "the same line inside the two sloping edges", 0.4),
        joint_front=t(0.6, "the same line at the front edge", 0.3),
        joint_w=t(0.5, None, 0.2),
        joint_depth=est(0.4, "dark line, depth not visible", 0.3),
        edge_r=est(0.6, "thin light line along the edges", 0.3),
        window_w=t(97.0),
        window_d=t(55.8),
    ),
    profile=dict(
        what="wedge seen from its end, with the openings for window, port, knob and two keys",
        c="photo",
        src="RIGHT",
        tol=0.5,
        solids=[
            dict(
                side=[[-43.4, -0.3], [43.39, -0.3], [43.39, -0.13], [4.33 - 43.7, 20.55]],
                w=204.6,
                within=dict(pts=[[-102.3, -0.4], [-102.3, 0], [-100.65, 20.6], [100.65, 20.6], [102.3, 0], [102.3, -0.4]], d=100),
            ),
            *joint,
            cut(152.5, 46.1, 97.0, 55.8, 1.0, 0.3),
            cut(71.9, 22.1, 19.8, 15.4, 9.0),
            cut(72.1, 59.6, 15.4, 12.0, 5.0),
            cut(232.6, 59.6, 14.8, 11.6, 5.0),
            dict(cyl=[27.2, 9.0], at=on_face(U(232.6), V(25.9), -4.0), axis=[0, round(sn, 4), round(cs, 4)], cut=True),
        ],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#212227",
    finish="matt, fine grain like the top",
    refs=[("TOP", "face"), ("RIGHT", "end outline"), ("REAR", "rear wall"), ("D08", "housing close up"), ("USED", "wear")],
    build=[
        "Wedge from the end outline, both ends drawn in by 1.6 mm toward the upper edge.",
        "Fine joint line all round the face: the face is a panel let into the housing.",
        "Cut the openings square to the leaning face.",
    ],
    unknown=["whether it is one moulding with the upper case"],
)
P.part(
    "display",
    "Display window",
    "display",
    dict(w=t(97.0), d=t(55.8), h=est(0.8, "thin window", 0.4)),
    dims=dict(
        lit_w=t(95.7),
        lit_d=t(53.9, "first to last lit line; a 4.3 in panel is 95.0 x 53.9", 0.6),
        sunk=est(0.3, "a thin dark edge on the angled pictures", 0.3),
    ),
    look=dict(type="display"),
    material="clear window over an LCD",
    colour="#04060a",
    finish="gloss",
    light=dict(colour="#1f6fff", where="colour LCD, 4.3 in"),
    detail=[
        "Lit content, from the top: title bar (dark blue), time in large white figures with range, BPM and tempo, a green and orange progress strip, a second blue bar, the wave form in blue and orange."
    ],
    refs=[("TOP", "window and content"), ("D02", "display close"), ("D08", "display at an angle")],
    build=["Flat dark glass, flush in its opening.", "Draw your own screen content; do not copy the maker's."],
)
ring = lambda w0, d0, w1, d1, z, h: dict(
    xy=[[-w0 / 2, -d0 / 2], [w0 / 2, -d0 / 2], [w0 / 2, d0 / 2], [-w0 / 2, d0 / 2]],
    holes=[[[-w1 / 2, -d1 / 2], [w1 / 2, -d1 / 2], [w1 / 2, d1 / 2], [-w1 / 2, d1 / 2]]],
    h=h,
    at=[0, 0, z],
)
P.part(
    "rear_panel",
    "Sunk rear panel",
    "panel",
    dict(w=rr(251.0), d=rr(49.1, "its height: z 10.4 to 59.5", 0.6), h=est(2.0, "usual wall", 0.7)),
    dims=dict(
        vent_slots=rr(12, "counted", 0),
        vent_pitch=rr(4.0, None, 0.05),
        vent_slot_w=rr(1.5, None, 0.2),
        vent_slot_h=rr(20.0, "z 22 to 42", 0.4),
        lean_deg=rr(2.7, "its foot stands 2 mm further out than its top; built upright here", 1.5),
    ),
    profile=dict(
        what="flat plate with 12 slots, seen from behind",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(
                xy=[[-125.5, -24.55], [125.5, -24.55], [125.5, 24.55], [-125.5, 24.55]],
                holes=[
                    [
                        [round(151.8 - (143.6 + 4.0 * i) + a, 2), b]
                        for a, b in (
                            (-0.75, -6.6),
                            (-0.4, -7.05),
                            (0.4, -7.05),
                            (0.75, -6.6),
                            (0.75, 12.5),
                            (0.4, 12.95),
                            (-0.4, 12.95),
                            (-0.75, 12.5),
                        )
                    ]
                    for i in range(12)
                ],
                h=2.0,
            ),
            dict(box=[52, 22, 0.4], at=[-13.8, 3.0, -1.5], colour="#020202"),
        ],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#1d1d1f",
    finish="matt, fine grain, white print",
    refs=[("REAR", "panel straight on"), ("B07", "panel at an angle"), ("USEDR", "a used unit"), ("D01", "panel in use")],
    build=["Set it 7 mm deep between the corner posts.", "Cut 12 slots with round ends, black behind."],
)
P.part(
    "foot",
    "Foot: round pot with a rubber disc",
    "foot",
    dict(
        dia=photo(42.5, "FRONT+RIGHT", None, 0.6),
        h=photo(23.0, "FRONT+RIGHT", "desk to the bottom of the band; the rear ones disappear in the belly", 1.0),
    ),
    dims=dict(
        rubber_dia=photo(28.5, "FRONT+RIGHT", None, 0.8),
        chamfer_from_z=photo(3.4, "FRONT+RIGHT", None, 0.8),
        rubber_h=est(1.8, "black edge under the pot", 0.6),
    ),
    profile=dict(
        rz=[[0, 0], [14.0, 0], [14.25, 0.4], [14.25, 1.8], [17.6, 1.8], [21.25, 3.6], [21.25, 23.0], [0, 23.0]],
        c="photo",
        src="FRONT",
        tol=0.8,
        base="desk",
    ),
    look=dict(type="foot"),
    material="ABS pot, rubber disc",
    colour="#1a1a1b",
    finish="matt; the disc is deep black",
    refs=[("FRONT", "two front feet"), ("RIGHT", "two right feet"), ("REAR", "rear feet")],
    build=["Turned pot with a chamfer.", "Rubber disc 28.5 mm wide under it."],
    unknown=["screw in the middle"],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
tact = est(0.5, "tact switch under the key", 0.3)
press = dict(kind="press", axis="z", travel_mm=tact)
arch = lambda w, d, h, c, **look: [
    dict(
        look,
        side=[[-d / 2, 0], [-d / 2, h - c], [-d / 4, h - 0.28 * c], [0, h], [d / 4, h - 0.28 * c], [d / 2, h - c], [d / 2, 0]],
        w=w,
        round=0.3,
    )
]
FRM = "The rim round the black field and the lettering light up; the field is glossy black."
P.part(
    "key_hotcue",
    "HOT CUE key",
    "button",
    dict(w=m(20.6), d=m(11.0), h=photo(1.6, "REAR+HERO", "rear edge above the top face", 0.4), corner_r=t(0.8)),
    dims=dict(
        opening_w=m(21.5),
        opening_d=m(11.8),
        opening_corner_r=t(1.0),
        field_w=t(17.9),
        field_d=t(7.7),
        top_bevel=est(0.4, "soft edge", 0.2),
    ),
    look=dict(type="button", style="framed", light="#00c03e"),
    light=dict(colour="#00c03e", where="rim and figure"),
    material="translucent plastic with a printed field",
    colour="#c9d0cf",
    finish="satin rim, gloss black field",
    detail=[FRM, "Figures 1 to 4."],
    motion=press,
    refs=[("TOP", "plan"), ("HERO", "side"), ("REAR", "height"), ("D11", "key 4 close up")],
    build=["Rounded box, milky rim, black inlay 17.9 x 7.7."],
)
P.part(
    "key_source",
    "Source key (SETTINGS, USB, MIDI, LINK)",
    "button",
    dict(w=m(20.7), d=m(7.9), h=photo(1.5, "RIGHT+HERO", None, 0.5), corner_r=t(1.0)),
    dims=dict(
        opening_w=m(21.5),
        opening_d=m(8.7),
        opening_corner_r=t(1.2),
        field_w=t(18.8),
        field_d=t(5.8),
        top_bevel=est(0.4, "soft edge", 0.2),
    ),
    look=dict(type="button", style="framed", light="#00c03e"),
    light=dict(colour="#00c03e", where="rim and lettering"),
    material="translucent plastic with a printed field",
    colour="#c9d0cf",
    finish="satin rim, gloss black field",
    detail=[FRM],
    motion=press,
    refs=[("TOP", "plan"), ("HERO", "side"), ("RIGHT", "near edges"), ("B09", "LINK close up")],
    build=["Rounded box, milky rim, black inlay."],
)
P.part(
    "key_well",
    "Large key in a sunken frame (REV, VINYL, EJECT)",
    "button",
    dict(
        w=m(19.9),
        d=m(13.2),
        h=est(0.1, "its top is level with the panel within 0.5 mm on the solved pictures", 0.5),
        corner_r=t(0.8),
    ),
    dims=dict(
        opening_w=m(24.5, None, 0.4),
        opening_d=m(18.0, None, 0.4),
        opening_corner_r=t(0.8),
        frame_depth=photo(1.6, "HERO+B06", "dark rear wall of the frame", 0.6),
        gap=t(0.5, "black joint round the key", 0.2),
    ),
    profile=dict(
        what="key and the sunken frame round it, heights from the top face",
        c="photo",
        src="HERO",
        tol=0.6,
        solids=[
            dict(box=[19.9, 13.2, 3.1], r=0.8, bevel=0.35, at=[0, 0, -3.0]),
            dict(ring(24.5, 18.0, 20.9, 14.2, -3.0, 1.4), colour="#1f2024"),
            dict(box=[24.5, 18.0, 0.3], at=[0, 0, -3.3], colour="#030303"),
        ],
    ),
    look=dict(type="button", style="rubber", cap_color="#26272b"),
    material="ABS",
    colour="#26272b",
    finish="satin black",
    motion=press,
    refs=[("TOP", "plan"), ("D11", "REV close up"), ("HERO", "VINYL key"), ("RIGHT", "frames of VINYL and EJECT")],
    build=[
        "Sink a frame 24.5 x 18 by 1.6 mm.",
        "Key level with the panel, lettering lit from behind (REV red, VINYL blue; the EJECT sign is white print).",
    ],
    unknown=["depth of the joint"],
)
P.part(
    "key_small",
    "Small arched key",
    "button",
    dict(w=m(13.6), d=m(10.1), h=rt(1.75, "its middle; the front and rear edge are 0.95 lower", 0.3), corner_r=t(0.6)),
    dims=dict(opening_w=m(14.9), opening_d=m(11.0), opening_corner_r=t(0.8), edge_h=rt(0.75, None, 0.3)),
    profile=dict(what="arched from the rear to the front", c="photo", src="RIGHT", tol=0.3, solids=arch(13.6, 10.1, 1.75, 0.95)),
    look=dict(type="button", style="rubber", cap_color="#26272b"),
    material="ABS",
    colour="#26272b",
    finish="satin black, white sign",
    motion=press,
    refs=[("RIGHT", "PITCH BEND keys from the end"), ("TOP", "plan"), ("D11", "four keys close up"), ("B06", "keys at an angle")],
    build=["Box with an arched top (arc along the depth).", "Opening 0.5 to 0.7 mm larger all round."],
)
P.part(
    "key_keylock",
    "KEYLOCK key, lit",
    "button",
    dict(w=m(14.0), d=m(10.4), h=photo(1.75, "HERO+B09", "same shape as the small keys", 0.5), corner_r=t(0.6)),
    dims=dict(opening_w=m(14.9), opening_d=m(11.0), opening_corner_r=t(0.8)),
    profile=dict(
        what="arched from the rear to the front",
        c="photo",
        src="RIGHT",
        tol=0.4,
        solids=arch(14.0, 10.4, 1.75, 0.95, colour="#009dfd", glow=0.5),
    ),
    look=dict(type="button", style="rubber", light="#009dfd"),
    light=dict(colour="#009dfd", where="the whole key"),
    material="translucent plastic",
    colour="#cfd6da",
    finish="satin",
    motion=press,
    refs=[("TOP", "plan, lit"), ("HERO", "lit"), ("DFADER", "lit")],
    build=["As the small key, in milky plastic."],
)
P.part(
    "key_loop",
    "AUTO LOOP key, lit",
    "button",
    dict(w=m(13.9), d=m(10.3), h=photo(1.7, "HERO+B06", None, 0.6), corner_r=t(0.8)),
    dims=dict(opening_w=m(14.4), opening_d=m(10.8), opening_corner_r=t(1.0)),
    profile=dict(
        what="arched from the rear to the front",
        c="photo",
        src="HERO",
        tol=0.5,
        solids=arch(13.9, 10.3, 1.7, 0.8, colour="#00f934", glow=0.5),
    ),
    look=dict(type="button", style="rubber", light="#00f934"),
    light=dict(colour="#00f934", where="the whole key"),
    material="translucent plastic",
    colour="#d3d8d6",
    finish="satin",
    motion=press,
    refs=[("TOP", "plan, lit"), ("HERO", "lit"), ("D02", "four keys")],
    build=["As the small key, in milky plastic."],
)
dome = lambda r, h: [
    [0, 0],
    [r, 0],
    [r, round(h * 0.5, 2)],
    [round(r - 0.35, 2), round(h * 0.72, 2)],
    [round(r * 0.6, 2), round(h * 0.93, 2)],
    [0, h],
]
P.part(
    "key_round",
    "Round loop key (IN, OUT)",
    "button",
    dict(dia=m(11.9), h=photo(1.9, "B06+HERO", None, 0.6)),
    dims=dict(opening_dia=m(12.4)),
    profile=dict(kind="revolve", rz=dome(5.95, 1.9), base="top face", c="photo", src="B06", tol=0.5),
    look=dict(type="button", style="round", light="#ff2122"),
    light=dict(colour="#ff2122", where="the whole key"),
    material="translucent plastic",
    colour="#d8cfce",
    finish="satin",
    motion=press,
    refs=[("TOP", "plan"), ("HERO", "keys lit")],
    build=["Low dome in a round opening."],
)
P.part(
    "key_reloop",
    "RELOOP/EXIT key",
    "button",
    dict(dia=m(11.8), h=photo(1.9, "B06+HERO", "same shape as IN and OUT", 0.6)),
    dims=dict(opening_dia=m(12.4)),
    profile=dict(kind="revolve", rz=dome(5.9, 1.9), base="top face", c="photo", src="B06", tol=0.5),
    look=dict(type="button", style="round", cap_color="#26272b"),
    material="plastic; whether it can light is not shown",
    colour="#26272b",
    finish="satin black",
    motion=press,
    detail=["Black in every picture, while IN and OUT are red."],
    refs=[("TOP", "plan"), ("B06", "from the side"), ("HERO", "at an angle")],
    build=["The same low dome, in black."],
)
P.part(
    "key_slip",
    "SLIP key",
    "button",
    dict(dia=m(11.8), h=photo(1.6, "HERO+B07", None, 0.6)),
    dims=dict(opening_dia=m(12.3), field_dia=t(9.4), dot_dia=t(3.7)),
    profile=dict(
        what="low cylinder, black ring field, lit dot",
        c="photo",
        src="TOP",
        tol=0.5,
        solids=[
            dict(cyl=[11.8, 1.6], bevel=0.35, colour="#ff2122", glow=0.5),
            dict(cyl=[9.4, 0.08], at=[0, 0, 1.58], colour="#070707"),
            dict(cyl=[3.7, 0.08], at=[0, 0, 1.64], colour="#ff3a30", glow=1.0),
        ],
    ),
    look=dict(type="button", style="round_icon", light="#ff2122"),
    light=dict(colour="#ff2122", where="rim and middle dot"),
    material="translucent plastic with a printed field",
    colour="#d8cfce",
    finish="gloss field",
    motion=press,
    refs=[("TOP", "plan"), ("B09", "close up"), ("B07", "from behind")],
    build=["Low cylinder, black ring print, open dot in the middle."],
)
P.part(
    "key_transport",
    "CUE and PLAY/PAUSE key",
    "button",
    dict(dia=m(28.2, None, 0.5), h=fr(2.6, "near rim 2.1 above the top face, flat face a little higher", 0.5)),
    dims=dict(opening_dia=m(29.2), rim_h=fr(2.1, None, 0.3), chamfer_run=t(0.9, "bright edge", 0.4)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [14.1, 0], [14.1, 2.0], [13.2, 2.6], [0, 2.6]],
        base="top face",
        c="photo",
        src="FRONT",
        tol=0.5,
    ),
    look=dict(type="button", style="transport metal", cap_color="#3b3f46"),
    material="plastic with a spun metal-look face",
    colour="#3b3f46",
    finish="spun metal: fan-shaped highlights that turn with the light",
    detail=["Only the sign lights: CUE red, play/pause green."],
    motion=press,
    light=None,
    refs=[("TOP", "plan"), ("FRONT", "side height"), ("D04", "both keys close up"), ("B06", "both keys at an angle")],
    build=["Low disc with a bright bevel.", "Radial anisotropic finish on the face."],
)
P.part(
    "key_screen",
    "SHIFT and BACK key on the display housing",
    "button",
    dict(w=m(13.8), d=m(10.5), h=photo(2.1, "RIGHT+HERO", "its middle above the leaning face", 0.4), corner_r=t(0.6)),
    dims=dict(opening_w=m(14.8), opening_d=m(11.6), frame_w=t(18.1), frame_d=t(13.9), edge_h=photo(1.1, "RIGHT", None, 0.4)),
    profile=dict(what="arched from the rear to the front", c="photo", src="RIGHT", tol=0.4, solids=arch(13.8, 10.5, 2.1, 1.0)),
    look=dict(type="button", style="rubber", cap_color="#26272b"),
    material="ABS",
    colour="#26272b",
    finish="satin black",
    detail=["A fine line 18.1 x 13.9 runs round it in the housing: the edge of a shallow frame, about 0.3 deep (estimate)."],
    motion=press,
    refs=[("TOP", "plan"), ("B06", "both at an angle"), ("HERO", "both"), ("RIGHT", "BACK sticks out of the face")],
    build=["Arched key in a shallow frame."],
)


# ---- knobs, slider, port --------------------------------------------------------------------------------------------------
def flutes(r, n, h0, h1, dia):
    return [
        dict(
            cyl=[dia, h1 - h0],
            at=[
                round((r + dia * 0.36) * math.sin(math.radians(22.5 + i * 360 / n)), 2),
                round(-(r + dia * 0.36) * math.cos(math.radians(22.5 + i * 360 / n)), 2),
                h0,
            ],
            cut=True,
        )
        for i in range(n)
    ]


def knob(id, name, top_r, foot_r, skirt_r, h, hole, refs):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=m(2 * foot_r),
            skirt_dia=m(2 * skirt_r, None, 0.6),
            h=photo(h, "RIGHT+HERO+B06+TOP", "flat top above the top face", 0.5),
            top_dia=m(2 * top_r),
        ),
        dims=dict(
            opening_dia=t(hole, "dark ring round the skirt", 0.6),
            pointer_w=t(1.2),
            pointer_len=t(
                5.4 if top_r > 6 else 4.3, "on the top, from the rim inward; it runs on down the side to the skirt", 0.4
            ),
            flutes=t(8, "counted on the straight picture: 8 fine ribs with flat faces between them", 1),
            skirt_h=est(1.6, "seen from the end", 0.6),
        ),
        profile=dict(
            what="heights from the top face; white pointer over the top and down the rear side",
            c="photo",
            src="RIGHT",
            tol=0.5,
            solids=[
                dict(
                    rz=[
                        [0, -1.0],
                        [skirt_r, -1.0],
                        [skirt_r, 0.3],
                        [skirt_r - 0.5, 0.9],
                        [foot_r + 0.2, 1.6],
                        [foot_r, 2.4],
                        [top_r + 0.1, h - 0.9],
                        [top_r - 0.5, h],
                        [0, h],
                    ]
                )
            ]
            + flutes(foot_r, 8, 2.8, h + 1, 5.0 if top_r > 6 else 3.8)
            + [
                dict(
                    box=[1.2, 5.4 if top_r > 6 else 4.3, 0.25],
                    at=[0, -(top_r - (2.55 if top_r > 6 else 2.0)), h - 0.1],
                    colour="#eef0f0",
                )
            ]
            + [
                dict(
                    side=[[-foot_r - 0.15, 2.4], [-top_r - 0.2, h - 0.6], [-top_r + 0.8, h + 0.1], [-top_r + 0.8, 2.4]],
                    w=1.2,
                    colour="#eef0f0",
                )
            ],
        ),
        look=dict(type="knob", style="knob_pointer fluted", cap_color="#2c2d32", body_color="#141416", ribs=8),
        material="plastic",
        colour="#17171a",
        finish="satin black, top face a little lighter, white pointer",
        motion=dict(kind="rotate", axis="z", range_deg=t(298, "ends of the printed arc", 4)),
        refs=refs,
        build=[
            "Turned body with a flared skirt that stands in a round opening.",
            "Eight shallow flutes.",
            "White pointer on the top and down one side.",
        ],
        unknown=["shaft"],
    )


knob(
    "knob_large",
    "Large knob (JOG ADJUST, FILTER)",
    6.65,
    7.5,
    8.7,
    17.2,
    19.6,
    [("RIGHT", "FILTER from the end"), ("TOP", "plan"), ("B06", "both at an angle"), ("B09", "FILTER close up")],
)
knob(
    "knob_small",
    "Small knob (START TIME, STOP TIME)",
    5.15,
    5.8,
    7.5,
    15.6,
    16.4,
    [("RIGHT", "both from the end"), ("TOP", "plan"), ("HERO", "both"), ("B09", "both close up")],
)
P.part(
    "browse_knob",
    "BROWSE/SELECT knob",
    "encoder",
    dict(
        dia=photo(25.0, "RIGHT+REAR+TOP", "at the foot; 23.8 at the rim", 0.4),
        h=photo(13.6, "RIGHT+REAR", "square to the leaning face", 0.5),
        ring_dia=m(30.3),
    ),
    dims=dict(
        top_dia=m(20.2),
        opening_dia=est(27.2, "black gap round the knob", 0.8),
        rib_count=t(12, "counted: every 30 degrees", 0),
        rib_w=photo(0.9, "REAR", None, 0.2),
        chamfer_h=photo(1.8, "RIGHT+REAR", None, 0.3),
    ),
    profile=dict(
        what="heights square to the leaning face",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[dict(rz=[[0, -2.0], [12.55, -2.0], [12.5, 1.0], [11.9, 11.8], [10.1, 13.6], [0, 13.6]])]
        + [
            dict(side=[[-12.75, 3.0], [-12.35, 11.8], [-11.4, 12.9], [-10.8, 11.0], [-10.8, 3.0]], w=0.8, turn=30 * i)
            for i in range(12)
        ],
    ),
    look=dict(type="encoder", style="encoder ribbed", cap_color="#2c2d32", ribs=12),
    material="plastic",
    colour="#1c1c1f",
    finish="satin black, side finely grained",
    detail=[
        "Twelve thin raised ribs, narrow at the foot, wider at the top.",
        "A fine ring 30.3 mm wide lies round it in the housing.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[("RIGHT", "side"), ("REAR", "side from behind, ribs"), ("TOP", "plan"), ("D02", "in use")],
    build=["Turned body with a wide chamfer.", "Twelve ribs."],
    unknown=["detents per turn"],
)
CAP = [
    [-10.25, 2.4],
    [-10.15, 5.05],
    [-8.7, 5.9],
    [-5.55, 8.1],
    [-4.2, 10.6],
    [-3.6, 13.5],
    [-2.5, 14.3],
    [2.4, 14.3],
    [3.5, 13.4],
    [4.15, 10.7],
    [5.85, 7.9],
    [8.9, 5.9],
    [10.1, 5.2],
    [10.1, 2.4],
]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(15.8, "TOP+HERO+B06", None, 0.3),
            d=rt(20.4, None, 0.3),
            h=rt(14.3, "above the top face", 0.4),
            color="#1b1c1f",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    dims=dict(
        base_above_panel=rt(2.4, None, 0.3),
        foot_h=rt(2.7, None, 0.3),
        head_d=rt(7.4, None, 0.4),
        line_w=t(15.6),
        line_d=t(1.2, None, 0.2),
        line_h=est(0.05, "flush paint", 0.05),
        stem_d=rt(8.6, "black stem under the cap", 0.8),
        top_groove_w=rt(1.2, "a small notch along the middle of the ridge", 0.4),
    ),
    profile=dict(
        what="cap seen from the end, y toward the player from its middle, heights from the top face",
        c="photo",
        src="RIGHT",
        tol=0.3,
        solids=[
            dict(side=CAP, w=15.8, round=0.35),
            dict(box=[3.0, 8.6, 6.0], at=[0, 0, -3.0], colour="#050505"),
            dict(box=[15.7, 1.2, 0.12], at=[0, 0, 14.25], colour="#f2f2f2"),
            dict(box=[0.12, 1.2, 11.9], at=[7.93, 0, 2.4], colour="#f2f2f2"),
            dict(box=[0.12, 1.2, 11.9], at=[-7.93, 0, 2.4], colour="#f2f2f2"),
        ],
    ),
    look=dict(type="pitch_fader"),
    material="ABS",
    colour="#1b1c1f",
    finish="satin black, white line over the ridge and down both ends",
    motion=dict(kind="slide", axis="y", travel_mm=t(103.6, "first to last scale line", 1.0)),
    refs=[("RIGHT", "outline from the end"), ("TOP", "plan"), ("D09", "close up"), ("DFADER", "from above")],
    build=["Extrude the saddle outline along x.", "White line round it."],
)
P.part(
    "usb_cover",
    "USB port with its hinged cover",
    "socket",
    dict(w=m(19.4), d=m(14.9), h=est(0.2, "level with its frame", 0.3)),
    dims=dict(
        opening_w=t(19.8),
        opening_d=t(15.4),
        frame_w=t(22.1),
        frame_d=t(16.6),
        notch_r=t(5.6, "round finger notch at the front edge", 0.4),
        notch_h=t(4.1, None, 0.4),
    ),
    profile=dict(
        what="cover with a finger notch, black hollow behind it",
        c="photo",
        src="TOP",
        tol=0.4,
        solids=[
            dict(box=[19.4, 14.9, 1.4], r=0.6, bevel=0.25, at=[0, 0, -1.2]),
            dict(cyl=[11.4, 6], at=[0, 9.0, -3.0], cut=True),
            dict(box=[19.4, 14.9, 0.3], at=[0, 0, -4.0], colour="#040404"),
        ],
    ),
    look=dict(type="socket", style="usb_a cover"),
    standard="usb-a-receptacle",
    material="ABS cover, steel socket below",
    colour="#26272b",
    finish="satin black",
    detail=["The cover hinges at its rear edge; a USB stick then stands square to the leaning face (picture D08)."],
    motion=dict(kind="hinge", axis="x", range_deg=est(100, "seen open only with a stick in it", 30)),
    refs=[("TOP", "closed"), ("B06", "closed, at an angle"), ("D08", "a stick in the port")],
    build=["Thin flap with a round notch.", "USB type A socket below it."],
    unknown=["socket behind the cover"],
)

# ---- jog -----------------------------------------------------------------------------------------------------------------
JX, JY = photo(152.5, "TOP+HERO+B06", "rim, plate and window agree", 0.3), photo(
    217.3, "TOP+HERO+B06", "rim, plate and window agree", 0.3
)
R0, SL = 15.6, (0.729, 0.684)
dimple = [
    dict(
        ball=2 * R0,
        at=[
            round((93.65 + SL[0] * (R0 - 1.2)) * math.sin(math.radians(7.1 + 15 * i)), 2),
            round(-(93.65 + SL[0] * (R0 - 1.2)) * math.cos(math.radians(7.1 + 15 * i)), 2),
            round(6.9 + SL[1] * (R0 - 1.2) - R0, 2),
        ],
        cut=True,
    )
    for i in range(24)
]
P.part(
    "jog_rim",
    "Jog wheel, rubber rim",
    "jog",
    dict(
        dia=m(198.6),
        top_dia=m(174.0),
        h=photo(14.0, "TOP+HERO+B06+RIGHT", "shoulder above the top face", 0.4),
        recess_dia=m(207.6),
        hub_dia=m(56.3),
    ),
    dims=dict(
        opening_dia=m(207.6),
        shoulder_to_plate=m(1.8, "flat ring between the shoulder and the plate, r 83.7 to 87", 0.4),
        rim_foot_above_panel=m(0.9, None, 0.5),
        dimple_count=photo(24, "TOP+HERO+B06", "counted on the unrolled rim", 0),
        dimple_pitch_deg=t(15, None, 0.1),
        first_dimple_deg=t(7.1, "from the rear edge, clockwise seen from above", 0.4),
        dimple_dia=photo(12.0, "TOP+HERO", "on the slope", 0.6),
        dimple_depth=est(1.2, "shading", 0.5),
        stud_count=photo(72, "TOP+HERO+B06", "three between two dimples, in a slanting row", 0),
        stud_dia=photo(2.8, "TOP+B06", None, 0.4),
        stud_h=est(0.6, "shading", 0.3),
        slope_deg=m(46.8, "from the desk", 1.5),
    ),
    profile=dict(
        what="cone with 24 round dimples and 72 studs, heights from the top face",
        c="photo",
        src="HERO",
        tol=0.5,
        solids=[
            dict(
                rz=[
                    [0, 0.4],
                    [98.6, 0.4],
                    [99.3, 0.9],
                    [99.0, 1.6],
                    [87.4, 13.7],
                    [86.8, 14.0],
                    [83.9, 14.0],
                    [83.9, 13.3],
                    [0, 13.3],
                ]
            )
        ]
        + dimple
        + [dict(cyl=[56.3, 12.0], at=[0, 0, 8.9], cut=True)],
        dots=[
            dict(r=90.3, count=24, dia=2.8, top_dia=2.0, z=10.46, lean_deg=46.8, rise=0.6, first_deg=1.4),
            dict(r=93.4, count=24, dia=2.8, top_dia=2.0, z=7.19, lean_deg=46.8, rise=0.6, first_deg=-0.3),
            dict(r=97.0, count=24, dia=2.8, top_dia=2.0, z=3.36, lean_deg=46.8, rise=0.6, first_deg=-1.8),
        ],
    ),
    look=dict(
        type="jog_wheel",
        style="jog rubber dimples",
        top_finish="metal",
        top_color="#4a5a6b",
        rim_color="#1f2125",
        hub_color="#26262a",
        dot_color="#232529",
    ),
    material="rubber-coated plastic (est)",
    colour="#1f2125",
    finish="matt black",
    detail=[
        "The rim leans in at 47 degrees.",
        "It stands in a round opening 207.6 mm wide; a black ring 201.4 mm wide lies under it, 1.3 mm below the top face.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.4, "touch top moves slightly", 0.4)),
    refs=[("TOP", "plan"), ("RIGHT", "dimples and studs from the end"), ("B06", "rim at an angle"), ("USED", "a used rim")],
    build=["Turn the cone.", "24 round dimples, 72 studs in slanting threes.", "Drop the plate and the window into it."],
    unknown=["gap under the rim"],
)
P.part(
    "jog_base",
    "Black ring under the jog wheel",
    "ring",
    dict(dia=m(201.4, None, 0.6), h=est(1.5, "only its edge is seen", 0.8)),
    look=dict(type="label"),
    material="ABS (est)",
    colour="#080808",
    finish="gloss black",
    refs=[("TOP", "ring between rim and opening"), ("HERO", "the same ring")],
    build=["Flat ring, its top 1.3 mm below the top face."],
)
P.part(
    "jog_plate",
    "Jog wheel, touch plate",
    "jog",
    dict(dia=m(167.4), h=est(0.6, "thin sheet", 0.4)),
    profile=dict(
        what="thin disc with the round opening of the window",
        c="photo",
        src="TOP",
        tol=0.4,
        solids=[dict(cyl=[167.4, 0.6]), dict(cyl=[56.3, 3.0], at=[0, 0, -1.0], cut=True)],
    ),
    dims=dict(groove_pitch=t(0.6, "fine concentric grooves", 0.2), hub_dia=m(56.3)),
    look=dict(type="jog_plate"),
    material="metal-look sheet (aluminium, est)",
    colour="#4a5a6b",
    finish="fine concentric grooves like a record; grey-blue",
    refs=[("TOP", "plate"), ("B06", "plate at an angle"), ("D03", "plate in use")],
    build=["Flat disc; groove texture as a bump map with 0.6 mm pitch."],
    unknown=["thickness"],
)
led = [
    dict(
        xy=[[-0.75, -3.45], [0.75, -3.45], [1.2, 3.45], [-1.2, 3.45]],
        h=0.06,
        at=[round(20.55 * math.sin(math.radians(10 * i)), 2), round(-20.55 * math.cos(math.radians(10 * i)), 2), -4.1],
        turn=10 * i + 180,
        colour="#ff4a3c",
        glow=1.2,
    )
    for i in range(36)
]
P.part(
    "jog_window",
    "Jog wheel, centre window with 36 lights",
    "lens",
    dict(dia=m(56.3), h=photo(1.1, "HERO+B06+TOP", "0.9 above the plate, seated 0.2 deep", 0.3)),
    dims=dict(
        led_count=t(36, "counted, every 10 degrees", 0),
        led_r_inner=t(17.1),
        led_r_outer=t(24.0),
        led_w_outer=t(2.4),
        led_w_inner=t(1.5),
        ring_r=t(12.2, "middle of the line"),
        ring_w=t(0.7),
        layer_below_glass=photo(
            5.1,
            "TOP+HERO",
            "lights, ring and VINYL lie this far under the glass surface as seen; if the window is one thick block of acrylic the true depth is about half as much again",
            0.8,
        ),
    ),
    profile=dict(
        what="smoked window over a dark floor that carries the lights, heights from the seat",
        c="photo",
        src="TOP",
        tol=0.3,
        solids=[dict(cyl=[56.2, 0.6], at=[0, 0, -4.7], colour="#1b1b1f")]
        + led
        + [dict(cyl=[56.2, 1.1], bevel=0.3, alpha=0.3, colour="#2a2a2f")],
    ),
    look=dict(type="lens"),
    light=dict(colour="#ff3a30", where="36 position lights; VINYL in blue", count=36),
    material="smoked acrylic",
    colour="#26262a",
    finish="gloss",
    detail=[
        "White ring of four arcs, r 12.2, gaps at 0, 90, 180 and 270 degrees.",
        "VINYL lights blue in the middle; in use only one or a few of the 36 lights are on.",
    ],
    refs=[("TOP", "all lights on"), ("D03", "one light on"), ("B06", "off")],
    build=[
        "Round well in the jog wheel, dark floor 5 mm under the glass.",
        "36 wedge-shaped lights, the white ring and VINYL on that floor.",
        "Smoked clear disc on top: at an angle the lights shift against its edge, and a faint red reflection shows round them.",
    ],
)

# ---- rear ----------------------------------------------------------------------------------------------------------------
FY = 7.1
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=rr(8.2), protrude=rr(6.4, None, 0.7)),
    dims=dict(collar_dia=rr(11.3), insert_dia=rr(5.9), pin_hole_dia=rr(3.3)),
    profile=dict(
        what="from the panel outward",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(cyl=[5.9, 6.45]),
            dict(rz=[[3.0, 0], [4.1, 0], [4.1, 6.4], [3.0, 6.4], [3.0, 0]], colour="#d9dadb", metal=True),
            dict(cyl=[11.3, 1.6], bevel=0.4, colour="#0c0c0d"),
            dict(cyl=[3.3, 0.1], at=[0, 0, 6.42], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="rca_white"),
    standard="rca-panel-jack",
    material="nickel barrel, plastic insert",
    colour="#e8e8e4",
    finish="nickel",
    refs=[("REAR", "three sockets"), ("B07", "how far they stand out"), ("USEDR", "a used unit")],
    build=["Black stepped collar, nickel barrel, coloured insert (L white, R red, DIGITAL OUT orange-yellow)."],
    detail=["The bore of all three looks dark red to brown inside, also in the white one."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=rr(12.1), hgt=rr(10.9), recess=est(0.5, "shell sits about level with the panel", 0.5)),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    profile=dict(
        what="shell, dark throat, tongue",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(box=[12.1, 10.9, 0.5], r=0.3),
            dict(box=[8.6, 7.6, 0.1], r=1.2, at=[0, -0.2, 0.46], colour="#101014"),
            dict(box=[5.6, 3.6, 0.12], at=[0, 0.4, 0.5], colour="#e2e4e6"),
        ],
    ),
    material="steel shell, white tongue",
    colour="#b9bbbd",
    finish="plated",
    refs=[("REAR", "socket"), ("B07", "socket at an angle")],
    build=["Shared USB-B socket, level with the panel."],
)
P.part(
    "rj45",
    "LINK network socket",
    "socket",
    dict(w=rr(16.4), hgt=rr(13.3), recess=est(0.5, "shell sits about level with the panel", 0.5)),
    dims=dict(throat_w=rr(12.6), led_w=rr(3.2)),
    look=dict(type="socket", style="rj45"),
    standard="rj45-jack",
    profile=dict(
        what="shell, throat, two lights below",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(box=[16.4, 13.3, 0.5], r=0.4),
            dict(box=[12.6, 7.0, 0.1], at=[0, -0.6, 0.46], colour="#060606"),
            dict(box=[6.2, 3.6, 0.1], at=[0, 4.2, 0.46], colour="#060606"),
            dict(box=[3.2, 1.9, 0.12], at=[4.9, 4.7, 0.47], colour="#c9c24a", glow=0.3),
            dict(box=[3.2, 1.9, 0.12], at=[-5.1, 4.7, 0.47], colour="#5fbf8a", glow=0.3),
        ],
    ),
    material="steel shell",
    colour="#b9bbbd",
    finish="plated",
    light=None,
    detail=["Seen from behind, the green light is on the left and the yellow one on the right."],
    refs=[("REAR", "socket"), ("B07", "socket at an angle"), ("D01", "in use")],
    build=["Shared RJ45 socket, latch side down."],
)
P.part(
    "ac_inlet",
    "AC inlet, 2-pole (C8)",
    "socket",
    dict(w=rr(21.2), hgt=rr(12.2), protrude=rr(5.2, None, 0.8)),
    dims=dict(
        cavity_w=rr(17.6, None, 0.5), cavity_h=rr(9.4, None, 0.5), pin_pitch=rr(8.6, None, 0.4), flange_screw_pitch=rr(28.3)
    ),
    look=dict(type="socket", style="iec c8"),
    standard="iec-c8-inlet",
    profile=dict(
        what="rounded shroud with two pins",
        c="photo",
        src="REAR",
        tol=0.5,
        solids=[
            dict(box=[21.2, 12.2, 5.2], r=5.4, bevel=0.6),
            dict(box=[17.6, 9.4, 8.0], r=4.4, at=[0, 0, 0.4], cut=True),
            dict(cyl=[2.4, 3.6], at=[-4.3, 0, 0.4], colour="#c8c9ca", metal=True),
            dict(cyl=[2.4, 3.6], at=[4.3, 0, 0.4], colour="#c8c9ca", metal=True),
        ],
    ),
    material="black plastic, plated pins",
    colour="#111112",
    finish="satin",
    refs=[("REAR", "inlet"), ("B07", "inlet at an angle")],
    build=["Shared C8 inlet with two flange screws beside it."],
)
P.part(
    "power_switch",
    "POWER rocker switch",
    "switch",
    dict(w=rr(20.7), hgt=rr(15.4), protrude=rr(4.7, None, 0.7)),
    dims=dict(rocker_w=rr(14.4), rocker_h=rr(9.4, "seen height", 0.6)),
    look=dict(type="switch", style="rocker"),
    profile=dict(
        what="frame and rocker",
        c="photo",
        src="REAR",
        tol=0.5,
        solids=[
            dict(inset=[[0, 0], [0, 3.6], [1.0, 4.7]], w=20.7, d=15.4, r=1.0),
            dict(box=[16.8, 12.0, 6], at=[0, 0, 1.0], cut=True),
            dict(side=[[-5.6, 1.0], [-5.6, 2.6], [0, 3.6], [5.6, 5.6], [5.6, 1.0]], w=14.4, colour="#25262a"),
        ],
    ),
    material="black plastic",
    colour="#141415",
    finish="satin",
    motion=dict(kind="rock", axis="x", range_deg=est(20, "usual rocker", 6)),
    refs=[("REAR", "switch"), ("B07", "switch at an angle"), ("USEDR", "a used unit")],
    build=["Bevelled frame, rocker leaning in it."],
    unknown=["marks on the rocker: none seen"],
)
scr = lambda id, name, dia, k: P.part(
    id,
    name,
    "screw",
    dict(dia=rr(dia, "head", 0.2), h=est(1.8, "usual pan head", 0.5)),
    dims=dict(cross_w=rr(0.55 * dia, "cross recess", 0.3)),
    profile=dict(
        what="pan head with a cross recess",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [dia / 2, 0], [dia / 2, 0.7], [dia * 0.36, 1.6], [0, 1.8]]),
            dict(box=[0.55 * dia, 0.9, 1.2], at=[0, 0, 1.2], cut=True),
            dict(box=[0.9, 0.55 * dia, 1.2], at=[0, 0, 1.2], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#2a2b2d",
    finish="black, slightly glossy",
    refs=[("REAR", k), ("B07", "the same screws at an angle")],
    build=["Pan head with a cross recess."],
    unknown=["length"],
)
scr("screw_large", "Case and socket screw, large", 5.5, "seven large screws")
scr("screw_small", "Screw above the USB socket", 4.6, "the smaller screw above the USB socket")

# ---- places: case --------------------------------------------------------------------------------------------------------
P.place("upper_case", "case", 152.4, 167.0, 0)
P.place("bottom_case", "bottom", 152.4, 167.0, 10.0, parent="case")
P.place("top_left", "top_left", 22.9, 161.4, 83.3, parent="case")
P.place("top_centre", "top_centre", 152.2, 161.4, 83.3, parent="case")
P.place("top_right", "top_right", 281.35, 161.4, 83.3, parent="case")
P.place("screen_housing", "screen_housing", 152.1, 43.7, 85.3, parent="case")
P.place("rear_panel", "rear_panel", 151.8, FY + 2.0, 34.95, parent="bottom", face="rear")
for n, x, y in (("rl", 35.2, 50.7), ("rr", 268.7, 50.7), ("fl", 35.2, 294.5), ("fr", 268.6, 295.8)):
    P.place(
        "foot",
        f"foot_{n}",
        photo(x, "FRONT+RIGHT+REAR", "rear left foot by symmetry" if n == "rl" else None, 1.0),
        photo(y, "FRONT+RIGHT+REAR", None, 1.0),
        0,
        parent="bottom",
    )
P.place("jog_base", "jog_base", JX, JY, photo(82.5, "TOP+HERO", None, 1.0), parent="case")
P.place("jog_plate", "jog_plate", JX, JY, photo(98.6, "TOP+HERO+B06", None, 0.4), parent="deck.jog")
P.place("jog_window", "jog_window", JX, JY, photo(99.0, "TOP+HERO+B06", None, 0.4), parent="deck.jog")
for i, (x, z) in enumerate(
    ((39.4, 39.0), (59.3, 39.0), (104.5, 46.1), (204.0, 51.7), (269.0, 51.3), (195.9, 30.3), (224.2, 30.3))
):
    P.place("screw_large", f"rear_screw_{i + 1}", rr(x), FY, rr(z), face="rear")
P.place("screw_small", "rear_screw_usb", rr(89.8), FY, rr(41.6), face="rear")

# ---- places: controls ---------------------------------------------------------------------------------------------------
for i, y in enumerate((32.8, 53.8, 74.5, 95.4)):
    P.put(
        "key_hotcue",
        f"deck.hotcue_{i + 1}",
        (m(24.6), m(y)),
        "hot cue",
        f"Hot cue {i + 1}",
        cap_text=str(i + 1),
        label="HOT CUE",
        sublabel="DELETE",
        light="#00c03e",
        manual_ref="9",
    )
P.put(
    "key_well",
    "deck.rev",
    (m(24.6), m(136.2)),
    "transport",
    "Reverse",
    cap_text="REV",
    label="DIRECTION",
    sublabel="WAVE",
    light="#f01c1c",
    manual_ref="6",
)
for n, x, y, nm, lab, sub, ref in (
    ("track_prev", 14.4, 160.8, "Previous track", "TRACK SEARCH", "TIME", "5"),
    ("track_next", 34.4, 160.8, "Next track", "TRACK SEARCH", "TEXT", "5"),
    ("search_back", 14.3, 181.8, "Search backward", "SEARCH", "SYNC", "4"),
    ("search_fwd", 34.4, 181.9, "Search forward", "SEARCH", "MASTER", "4"),
    ("bpm_tap", 289.8, 161.1, "BPM tap", "BPM TAP", "LOCK", "23"),
    ("bend_minus", 269.7, 182.5, "Pitch bend minus", "PITCH BEND", "RANGE", "25"),
    ("bend_plus", 289.8, 182.5, "Pitch bend plus", "PITCH BEND", "BPM MODE", "25"),
):
    P.put("key_small", f"deck.{n}", (m(x), m(y)), "transport" if x < 60 else "tempo", nm, label=lab, sublabel=sub, manual_ref=ref)
P.put(
    "key_keylock",
    "deck.keylock",
    (m(269.6), m(161.4)),
    "tempo",
    "Key lock",
    label="KEYLOCK",
    sublabel="AUTO CUE",
    light="#009dfd",
    manual_ref="19",
)
P.put(
    "key_transport",
    "deck.cue",
    (m(24.85), m(243.5)),
    "transport",
    "Cue",
    cap_text="CUE",
    light="#f00001",
    manual_ref="3",
    sublabel="BEAT OFFSET",
)
P.put("key_transport", "deck.play", (m(24.85), m(286.4)), "transport", "Play / pause", light="#00ef00", manual_ref="2")
P.put("key_well", "deck.eject", (m(279.45), m(18.8)), "source", "Eject USB", label="EJECT", manual_ref="16")
for n, y, txt, nm in (
    ("settings", 39.0, "SETTINGS", "Settings"),
    ("usb", 56.0, "USB", "Source: USB"),
    ("midi", 73.2, "MIDI", "Source: MIDI"),
    ("link", 89.7, "LINK", "Source: LINK"),
):
    P.put(
        "key_source",
        f"source.{n}",
        (m(279.6), m(y)),
        "source",
        nm,
        cap_text=txt,
        light="#00c03e",
        manual_ref="17",
        **({} if n == "settings" else dict(label="SOURCE SELECT")),
    )
P.put(
    "key_well",
    "deck.vinyl",
    (m(279.5), m(137.0)),
    "jog",
    "Vinyl mode",
    cap_text="VINYL",
    label="JOG MODE",
    sublabel="QUANTIZE",
    light="#1c8cff",
    manual_ref="21",
)
P.put("key_round", "loop.in", (m(67.6), m(100.6)), "loop", "Loop in", label="IN", sublabel="/2", light="#ff2122", manual_ref="8")
P.put(
    "key_round",
    "loop.out",
    (m(90.7), m(100.7)),
    "loop",
    "Loop out / adjust",
    label="OUT/ADJUST",
    sublabel="X2",
    light="#ff2122",
    manual_ref="8",
)
P.put(
    "key_reloop",
    "loop.reloop",
    (m(113.8), m(100.7)),
    "loop",
    "Reloop / exit",
    label="RELOOP/EXIT",
    sublabel="LOOP ROLL",
    manual_ref="8",
)
for n, x, sub in (("2", 167.6, "1/8"), ("4", 188.7, "1/4"), ("8", 209.8, "1/2"), ("16", 231.0, "1")):
    P.put(
        "key_loop",
        f"loop.auto_{n}",
        (m(x), m(101.2)),
        "loop",
        f"Auto loop {n}",
        label=n,
        sublabel=sub,
        group_label="AUTO LOOP",
        light="#00f934",
        manual_ref="13",
    )
P.put("knob_large", "deck.jog_adjust", (m(66.3), m(129.9)), "jog", "Jog adjust", label="JOG ADJUST", manual_ref="7")
P.put("knob_large", "deck.filter", (m(231.2), m(128.9)), "filter", "Filter", label="FILTER", manual_ref="12")
P.put("knob_small", "deck.start_time", (m(269.8), m(111.7)), "jog", "Start time", label="START TIME", manual_ref="18")
P.put("knob_small", "deck.stop_time", (m(289.9), m(111.7)), "jog", "Stop time", label="STOP TIME", manual_ref="18")
P.put("key_slip", "deck.slip", (m(247.8), m(151.1)), "jog", "Slip", label="SLIP", light="#ff2122", manual_ref="22")
P.put("jog_rim", "deck.jog", (JX, JY), "jog", "Jog wheel", manual_ref="27")
P.put(
    "tempo_cap",
    "deck.tempo",
    (
        photo(280.0, "TOP+HERO+B06", None, 0.3),
        rt(253.9, "where the cap stands in the maker's pictures; the middle of the scale is y 256.2", 0.4),
    ),
    "tempo",
    "Tempo slider",
    slot=dict(x=t(279.95), y0=t(201.3), y1=t(310.4), w=t(4.0)),
    orientation="vertical",
    scale=dict(x0=271.1, x1=287.9, y0=204.4, y1=308.0, ticks=43, major_every=42),
    manual_ref="20, 26",
)
P.put("display", "screen.display", None, "screen", "Display", on="screen", uv=(t(101.0), t(47.0)), h_seat=-1.0)
P.put(
    "browse_knob",
    "screen.browse",
    None,
    "screen",
    "Browse / select",
    on="screen",
    uv=(m(181.1), m(26.8)),
    label="BROWSE/SELECT",
    sublabel="SEARCH WINDOW",
    manual_ref="14",
)
P.put("key_screen", "screen.shift", None, "screen", "Shift", on="screen", uv=(m(20.6), m(60.5)), label="SHIFT", manual_ref="10")
P.put("key_screen", "screen.back", None, "screen", "Back", on="screen", uv=(m(181.1), m(60.5)), label="BACK", manual_ref="15")
P.put("usb_cover", "screen.usb", None, "screen", "USB port", on="screen", uv=(t(20.4), t(23.0)), label="USB")
for n, x, z, nm, lab, st in (
    ("line_l", 66.8, 46.05, "Line out, left", "L", "rca_white"),
    ("line_r", 66.9, 32.3, "Line out, right", "R", "rca_red"),
    ("digital", 46.8, 32.1, "Digital out (S/PDIF)", "DIGITAL OUT", "rca_yellow"),
):
    P.put(
        "rca",
        f"rear.{n}",
        (rr(x), rr(z)),
        "rear",
        nm,
        face="rear",
        label=lab,
        style=st,
        face_y=FY,
        manual_ref="E" if n == "digital" else "D",
    )
P.put("usb_b", "rear.usb", (rr(90.1), rr(31.4)), "rear", "USB to computer", face="rear", label="USB", face_y=FY, manual_ref="C")
P.put("rj45", "rear.link", (rr(127.3), rr(32.3)), "rear", "LINK, network", face="rear", label="LINK", face_y=FY, manual_ref="B")
P.put(
    "ac_inlet", "rear.ac_in", (rr(210.2), rr(30.6)), "rear", "Mains inlet", face="rear", label="AC IN", face_y=FY, manual_ref="A"
)
P.put(
    "power_switch",
    "rear.power",
    (rr(258.4), rr(35.4)),
    "rear",
    "Power",
    face="rear",
    label="POWER",
    sublabel="ON/OFF",
    face_y=FY,
    manual_ref="1",
)

# ---- printing -----------------------------------------------------------------------------------------------------------
WHT, INK = "#dfe3e6", "#1f2024"
say = lambda s, x0, y0, x1, y1, **k: P.text(s, [x0, y0, x1, y1], "TOP", color=WHT, **k)


def tab(s, x0, y0, x1, y1, tx0, tx1, face="top", **k):  # dark word on a white rounded field
    P.print("printed_box", [x0, y0, x1, y1], "TOP", color=WHT, fill=WHT, corner_r=0.8, **k)
    mid = (y0 + y1) / 2
    P.text(s, [tx0, round(mid - 1.0, 2), tx1, round(mid + 1.0, 2)], "TOP", color=INK, **k)


say("HOT CUE", 19.2, 23.7, 31.6, 25.8)
for y in (40.2, 61.2, 82.2, 103.2):
    tab("DELETE", 18.3, y, 32.6, y + 3.8, 20.4, 30.4)
P.print(
    "printed_path",
    [32.6, 41.6, 39.8, 105.6],
    "TOP",
    points=[[32.6, 42.0], [39.4, 42.0], [39.4, 105.2], [32.6, 105.2]],
    line_mm=0.7,
    color=WHT,
)
say("DIRECTION", 17.8, 123.8, 32.6, 125.9)
tab("WAVE", 19.8, 146.4, 30.5, 150.2, 21.3, 29.0)
say("TRACK SEARCH", 14.7, 151.7, 35.6, 153.9)
tab("TIME", 10.2, 167.5, 20.1, 171.2, 12.2, 18.3)
tab("TEXT", 30.1, 167.5, 40.8, 171.3, 32.2, 38.8)
say("SEARCH", 19.5, 172.7, 30.7, 174.8)
tab("SYNC", 8.2, 188.8, 21.9, 192.6, 11.4, 18.8)
tab("MASTER", 28.3, 188.9, 42.0, 192.7, 29.8, 40.7)
tab("BEAT OFFSET", 15.8, 262.0, 34.4, 265.8, 16.6, 33.6)
say("EJECT", 275.4, 6.5, 283.8, 8.6)
say("SOURCE SELECT", 268.7, 48.2, 289.9, 50.4)
say("START TIME", 261.6, 99.4, 277.3, 101.5)
say("STOP TIME", 282.7, 99.5, 297.2, 101.7)
for x0, x1, y, s in (
    (261.4, 263.9, 120.4, "−"),
    (281.4, 284.0, 120.5, "−"),
    (275.4, 277.8, 120.4, "+"),
    (295.5, 297.9, 120.6, "+"),
):
    P.text(s, [x0, y - (0.35 if s == "−" else 1.2), x1, y + (0.35 if s == "−" else 1.2)], "TOP", color=WHT)
say("JOG MODE", 272.3, 124.7, 286.8, 126.9)
tab("QUANTIZE", 271.2, 147.1, 287.9, 150.9, 272.7, 285.9)
say("KEYLOCK", 261.9, 152.3, 274.2, 154.4)
P.print(
    "printed_icon",
    [274.7, 152.1, 277.1, 154.8],
    "TOP",
    icon="padlock",
    outlines=sign(PADLOCK, 274.7, 152.1, 277.1, 154.8),
    note="outline simplified",
    color=WHT,
)
say("BPM TAP", 283.9, 152.4, 295.3, 154.6)
tab("AUTO CUE", 261.4, 168.2, 278.0, 172.0, 262.8, 276.2)
tab("LOCK", 283.7, 168.3, 298.0, 172.1, 285.7, 292.6)
P.print(
    "printed_icon",
    [294.2, 168.8, 296.0, 171.5],
    "TOP",
    icon="padlock",
    outlines=sign(PADLOCK, 294.2, 168.8, 296.0, 171.5),
    note="outline simplified",
    color=INK,
)
say("PITCH BEND", 271.8, 173.5, 287.2, 175.6)
tab("RANGE", 263.5, 189.5, 275.6, 193.3, 265.1, 274.1)
tab("BPM MODE", 281.3, 189.6, 298.3, 193.4, 282.6, 296.6)
P.print(
    "printed_path",
    [260.9, 190.9, 270.0, 204.8],
    "TOP",
    points=[[263.5, 191.4], [261.2, 191.4], [261.2, 204.4], [270.0, 204.4]],
    line_mm=0.7,
    color=WHT,
)
# loop row
P.print(
    "printed_path",
    [57.2, 89.4, 190.4, 101.3],
    "TOP",
    points=[[60.8, 100.9], [57.6, 100.9], [57.6, 89.8], [190.4, 89.8]],
    line_mm=0.7,
    color=WHT,
)
P.print("printed_line", [74.0, 100.7, 83.7, 101.3], "TOP", points=[[74.0, 101.0], [83.7, 101.0]], line_mm=0.6, color=WHT)
say("AUTO LOOP", 191.4, 88.8, 207.3, 90.9)
P.print(
    "printed_path",
    [208.3, 89.8, 245.7, 101.7],
    "TOP",
    points=[[208.3, 90.0], [245.3, 90.2], [245.3, 101.4], [238.4, 101.4]],
    line_mm=0.7,
    color=WHT,
)
say("IN", 66.0, 91.4, 69.0, 93.5)
say("OUT/ADJUST", 82.0, 91.4, 99.3, 93.5)
say("RELOOP/EXIT", 104.8, 91.4, 122.7, 93.5)
tab("/2", 62.7, 108.6, 72.3, 112.3, 66.2, 68.8)
tab("X2", 86.0, 108.6, 95.5, 112.3, 89.0, 92.4)
tab("LOOP ROLL", 104.2, 108.7, 123.5, 112.5, 106.2, 121.4)
P.print("printed_line", [123.5, 110.3, 145.0, 111.0], "TOP", points=[[123.5, 110.65], [145.0, 110.65]], line_mm=0.7, color=WHT)
P.print(
    "printed_icon",
    [144.2, 100.9, 157.2, 110.9],
    "TOP",
    icon="slanting stroke that joins the two lines",
    outline=[[144.2, 110.3], [153.6, 100.9], [157.2, 100.9], [147.4, 110.9], [144.2, 110.9]],
    color=WHT,
)
P.print("printed_line", [155.0, 100.9, 159.8, 101.5], "TOP", points=[[155.0, 101.2], [159.8, 101.2]], line_mm=0.6, color=WHT)
for s, x0, x1 in (("2", 166.8, 168.6), ("4", 187.8, 189.5), ("8", 208.8, 210.7), ("16", 229.2, 232.6)):
    say(s, x0, 92.1, x1, 94.2)
for s, x0, x1 in (("1/8", 160.6, 174.9), ("1/4", 181.6, 195.8), ("1/2", 202.8, 217.0), ("1", 223.9, 238.0)):
    c = (x0 + x1) / 2
    e = 1.9 if len(s) > 1 else 0.4
    tab(s, x0, 108.7, x1, 112.5, c - e, c + e)
say("JOG ADJUST", 58.0, 116.5, 75.0, 118.7)
say("HEAVY", 55.6, 141.5, 65.0, 143.6)
say("LIGHT", 70.0, 141.5, 78.0, 143.6)
say("FILTER", 238.7, 117.3, 247.8, 119.5)
say("LPF", 223.0, 139.2, 227.9, 141.3)
say("HPF", 234.7, 139.2, 240.0, 141.3)
arc = lambda cx, cy, r, arcs: P.print(
    "printed_arc",
    [round(cx - r, 2), round(cy - r, 2), round(cx + r, 2), round(cy + r, 2)],
    "TOP",
    centre=[cx, cy],
    r_outer=r,
    arcs=arcs,
    color=WHT,
)
arc(
    66.3,
    130.2,
    11.2,
    [
        dict(a0=a, a1=b, w0=1.8, w1=1.8)
        for a, b in (
            (-150, -124),
            (-121, -95),
            (-91, -64),
            (-60, -33),
            (-29, -1),
            (2, 30),
            (34, 61),
            (79.5, 86.5),
            (95.5, 102.5),
            (111, 118),
            (126.5, 133.5),
        )
    ],
)
arc(231.1, 128.9, 11.0, [dict(a0=-149.5, a1=-5, w0=1.4, w1=0.8), dict(a0=5, a1=149, w0=0.8, w1=1.6)])
arc(269.7, 112.0, 9.5, [dict(a0=-147.5, a1=-6, w0=1.3, w1=0.7), dict(a0=6, a1=150, w0=0.7, w1=1.4)])
arc(289.8, 112.0, 9.5, [dict(a0=-149, a1=-6, w0=1.3, w1=0.7), dict(a0=6, a1=150, w0=0.7, w1=1.4)])
say("SLIP", 233.7, 149.9, 239.3, 152.2)
half = [
    [round(247.6 + 8.9 * math.sin(math.radians(a)), 2), round(151.6 - 8.9 * math.cos(math.radians(a)), 2)]
    for a in range(0, 181, 12)
]
P.print(
    "printed_path", [221.5, 142.3, 256.9, 160.9], "TOP", points=[[221.5, 142.7]] + half + [[238.4, 160.5]], line_mm=0.7, color=WHT
)
# dotted stripes, tempo scale, arrows
for x0, y0 in ((46.75, 88.0), (253.2, 88.3)):
    dx = (
        0.35 if x0 > 100 else 0.0
    )  # the right-hand stripe leans 0.35 mm over its length on the picture, which is within the error: kept upright
    P.print(
        "printed_dots",
        [x0 - 0.5, 87.6, x0 + 4.4, 322.6],
        "TOP",
        points=[
            [round(x0 + dx + 1.4 * i + (0.7 if j % 2 else 0), 2), round(y0 + 0.73 * j, 2)] for j in range(322) for i in range(3)
        ],
        dot_mm=0.95,
        color=WHT,
        note="slanting diamonds 0.95 x 0.75 in the original, rows 0.73 apart, every other row moved by 0.7",
    )
P.print(
    "printed_lines",
    [271.1, 204.0, 287.9, 308.4],
    "TOP",
    points=[
        [a, round(204.4 + 2.467 * i, 2), b, round(204.4 + 2.467 * i, 2)]
        for i in range(43)
        for a, b in ((271.1, 277.5), (282.0, 287.9))
    ],
    line_mm=0.6,
    color=WHT,
    note="43 lines on each side; the first and the last are 0.9 thick",
)
P.print("printed_line", [290.4, 203.9, 294.1, 204.8], "TOP", points=[[290.4, 204.4], [294.1, 204.4]], line_mm=0.9, color=WHT)
P.text("+", [290.6, 306.8, 293.8, 309.8], "TOP", color=WHT)
P.print(
    "printed_dots",
    [291.6, 207.1, 292.8, 305.6],
    "TOP",
    points=[[292.1, round(207.6 + 1.9 * i, 2)] for i in range(21)] + [[292.2, round(267.1 + 1.9 * i, 2)] for i in range(21)],
    dot_mm=0.9,
    color=WHT,
)
P.print(
    "printed_icon",
    [291.1, 248.4, 293.2, 251.2],
    "TOP",
    icon="triangle, tip to the rear",
    outline=[[292.15, 248.4], [293.2, 251.2], [291.1, 251.2]],
    color=WHT,
)
P.print(
    "printed_icon",
    [291.1, 261.5, 293.2, 264.3],
    "TOP",
    icon="triangle, tip to the player",
    outline=[[291.1, 261.5], [293.2, 261.5], [292.15, 264.3]],
    color=WHT,
)
P.print(
    "printed_arc",
    [290.8, 254.9, 293.5, 257.7],
    "TOP",
    centre=[292.15, 256.3],
    r_outer=1.4,
    arcs=[dict(a0=0, a1=359.9, w0=0.5, w1=0.5)],
    color=WHT,
)
bow = lambda a0, a1, r=106.0: [
    [
        round(152.5 + r * math.sin(math.radians(a0 + (a1 - a0) * i / 10)), 2),
        round(217.3 - r * math.cos(math.radians(a0 + (a1 - a0) * i / 10)), 2),
    ]
    for i in range(11)
]
for a0, a1, tip in (
    (241.4, 232.8, [[65.4, 277.6], [68.2, 281.3], [64.7, 279.3]]),
    (118.6, 127.4, [[239.0, 278.9], [236.4, 281.6], [240.2, 279.9]]),
):
    q = bow(a0, a1)
    P.print(
        "printed_path",
        [min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)],
        "TOP",
        points=q,
        line_mm=0.8,
        color=WHT,
    )
    P.print(
        "printed_icon",
        [min(p[0] for p in tip), min(p[1] for p in tip), max(p[0] for p in tip), max(p[1] for p in tip)],
        "TOP",
        icon="arrow head",
        outline=tip,
        color=WHT,
    )
say("− REV", 55.3, 279.4, 63.1, 281.6)
say("+ FWD", 240.7, 279.9, 249.0, 282.1)
P.brand([54.3, 307.5, 83.5, 319.3], "TOP", "partner logo (audio technology)")
# on the keys
for i, y in enumerate((32.3, 53.3, 74.0, 94.8)):
    y = (32.6, 53.6, 74.3, 95.2)[i]
    P.print(
        "printed_box",
        [15.6, y - 3.85, 33.5, y + 3.85],
        "TOP",
        on=f"deck.hotcue_{i + 1}",
        color="#070b0b",
        fill="#070b0b",
        corner_r=0.2,
    )
    P.text(str(i + 1), [23.2, y - 1.85, 25.8, y + 1.85], "TOP", on=f"deck.hotcue_{i + 1}", color="#00c03e")
for n, y, x0, x1, hh in (
    ("settings", 39.0, 271.4, 288.0, 1.35),
    ("usb", 56.0, 275.7, 284.0, 1.65),
    ("midi", 73.2, 275.8, 284.2, 1.65),
    ("link", 89.7, 273.6, 282.0, 1.4),
):
    P.print(
        "printed_box", [270.3, y - 2.9, 289.1, y + 2.9], "TOP", on=f"source.{n}", color="#070b0b", fill="#070b0b", corner_r=0.2
    )
    P.text(n.upper(), [x0, y - hh, x1, y + hh], "TOP", on=f"source.{n}", color="#00c03e")
P.print(
    "printed_icon",
    [282.6, 87.6, 286.7, 91.8],
    "TOP",
    on="source.link",
    icon="network: one box above two",
    outlines=sign(NETWORK, 282.6, 87.6, 286.7, 91.8),
    color="#00c03e",
)
P.text("REV", [20.0, 134.7, 29.4, 138.0], "TOP", on="deck.rev", color="#f01c1c")
P.text("VINYL", [273.9, 135.0, 285.9, 138.3], "TOP", on="deck.vinyl", color="#1c8cff")
P.print(
    "printed_icon",
    [277.0, 15.4, 281.9, 21.1],
    "TOP",
    on="deck.eject",
    icon="eject",
    outlines=[[[279.45, 15.4], [281.8, 19.2], [277.1, 19.2]], [[277.0, 19.6], [281.9, 19.6], [281.9, 21.1], [277.0, 21.1]]],
    color=WHT,
)
tri = lambda x, y, q, w=3.2, h=3.9: [[x, y], [x + q * w, y - h / 2], [x + q * w, y + h / 2]]
for n, x, y, q, bar in (
    ("track_prev", 11.5, 160.8, 1, True),
    ("track_next", 37.4, 160.8, -1, True),
    ("search_back", 10.9, 181.8, 1, False),
    ("search_fwd", 37.6, 181.9, -1, False),
):
    o = [tri(x, y, q), tri(x + q * 3.3, y, q)] + (
        [[[x - 0.9 * (q > 0), y - 1.9], [x + 0.9 * (q < 0), y - 1.9], [x + 0.9 * (q < 0), y + 1.9], [x - 0.9 * (q > 0), y + 1.9]]]
        if bar
        else []
    )
    xs = [p[0] for a in o for p in a]
    P.print(
        "printed_icon",
        [min(xs), y - 2.0, max(xs), y + 2.0],
        "TOP",
        on=f"deck.{n}",
        icon="skip" if bar else "fast search",
        outlines=o,
        color=WHT,
    )
P.text("−", [267.6, 181.9, 272.0, 183.0], "TOP", on="deck.bend_minus", color=WHT)
P.text("+", [287.5, 180.2, 292.1, 184.8], "TOP", on="deck.bend_plus", color=WHT)
P.text("CUE", [15.2, 239.9, 34.4, 247.2], "TOP", on="deck.cue", color="#f00001")
P.print(
    "printed_icon",
    [17.6, 282.2, 30.8, 290.6],
    "TOP",
    on="deck.play",
    icon="play and pause",
    outlines=[
        [[17.6, 282.4], [25.0, 286.5], [17.8, 290.4]],
        [[26.2, 282.3], [27.8, 282.3], [27.8, 290.6], [26.2, 290.6]],
        [[29.0, 282.3], [30.7, 282.3], [30.7, 290.6], [29.0, 290.6]],
    ],
    color="#00ef00",
)
P.text("VINYL", [145.9, 215.8, 159.3, 218.9], "TOP", level=9.75, color="#0a5cff", note="lit from below, in the centre window")
P.print(
    "printed_arc",
    [139.95, 204.75, 165.05, 229.85],
    "TOP",
    centre=[152.5, 217.3],
    r_outer=12.55,
    arcs=[dict(a0=a + 2.5, a1=a + 87.5, w0=0.7, w1=0.7) for a in (0, 90, 180, 270)],
    level=9.75,
    color="#a9a7b8",
)
# on the display housing (measured on the leaning face)
face = lambda x0, v0, x1, v1: [U(x0), V(v0), U(x1), V(v1)]
sc = lambda s, *q, **k: P.text(s, None, "TOP", on="screen", uv=face(*q), color=k.get("color", WHT))
P.print(
    "printed_icon",
    None,
    "TOP",
    on="screen",
    uv=face(65.7, 6.0, 71.3, 8.3),
    icon="USB trident",
    outlines_uv=sign(LYING, *face(65.7, 6.0, 71.3, 8.3)),
    color=WHT,
)
sc("USB", 72.3, 6.0, 78.0, 8.2)
P.print(
    "printed_path",
    None,
    "TOP",
    on="screen",
    uv=face(61.8, 10.2, 81.8, 12.3),
    points_uv=[[U(62.1), V(12.3)], [U(62.1), V(10.5)], [U(81.5), V(10.5)], [U(81.5), V(12.3)]],
    line_mm=0.6,
    color=WHT,
)
P.print("printed_box", None, "TOP", on="screen", uv=face(64.5, 68.3, 78.7, 72.0), color=WHT, fill=WHT, corner_r=0.8)
sc("SHIFT", 67.6, 69.2, 75.3, 71.2, color=INK)
P.brand(None, "TOP", "maker logo above the display", on="screen", uv=face(134.0, 5.3, 171.2, 14.4))
sc("MDJ-900", 104.6, 76.1, 132.0, 80.5)
sc("PROFESSIONAL MEDIA PLAYER", 135.8, 76.8, 199.3, 79.9)
sc("BROWSE/SELECT", 221.3, 5.8, 244.0, 7.9)
P.print("printed_box", None, "TOP", on="screen", uv=face(220.7, 43.8, 246.0, 47.5), color=WHT, fill=WHT, corner_r=0.8)
sc("SEARCH WINDOW", 222.0, 44.7, 244.7, 46.7, color=INK)
sc("BACK", 229.6, 49.7, 237.0, 51.8)
P.print(
    "printed_frame",
    None,
    "TOP",
    on="screen",
    uv=face(60.7, 14.0, 82.7, 30.6),
    line_mm=0.25,
    corner_r=0.8,
    color="#0c0c0e",
    note="edge of the shallow frame round the port, not print",
)
P.print(
    "printed_frame",
    None,
    "TOP",
    on="screen",
    uv=face(62.6, 52.5, 80.9, 66.8),
    line_mm=0.25,
    corner_r=0.6,
    color="#0c0c0e",
    note="edge of the shallow frame round SHIFT, not print",
)
P.print(
    "printed_frame",
    None,
    "TOP",
    on="screen",
    uv=face(223.6, 53.1, 241.5, 66.7),
    line_mm=0.25,
    corner_r=0.6,
    color="#0c0c0e",
    note="edge of the shallow frame round BACK, not print",
)
# rear: x as on the top, z above the desk; everything lies on the sunk panel (7.1 mm inside the rear edge)
rear = lambda s, x0, z0, x1, z1: P.text(s, [x0, z0, x1, z1], "REAR", face="rear", color=WHT, plane_y=FY)
P.print(
    "printed_frame",
    [35.1, 19.8, 77.2, 52.6],
    "REAR",
    face="rear",
    title="AUDIO OUTPUT",
    line_mm=0.6,
    corner_r=0.2,
    color=WHT,
    gaps_top=[[44.0, 67.0]],
    note="z grows upward here: the upper line (z 52.6) is open for the title, the lower one is whole",
    plane_y=FY,
)
rear("AUDIO OUTPUT", 44.2, 51.6, 66.0, 53.5)
rear("L", 74.2, 44.0, 75.6, 46.0)
rear("R", 74.2, 30.3, 75.8, 32.4)
rear("LINE OUT", 59.9, 21.4, 73.4, 23.4)
rear("DIGITAL OUT", 37.2, 21.3, 55.6, 23.3)
rear("USB", 85.7, 20.2, 90.6, 22.1)
P.print(
    "printed_icon",
    [91.5, 19.2, 93.9, 23.8],
    "REAR",
    face="rear",
    icon="USB trident, upright",
    outlines=sign(TRIDENT, 93.9, 19.2, 91.5, 23.8, True),
    color=WHT,
    plane_y=FY,
)
P.print("printed_frame", [116.6, 22.1, 138.0, 45.7], "REAR", face="rear", line_mm=0.6, corner_r=0.2, color=WHT, plane_y=FY)
rear("LINK", 127.6, 41.8, 133.6, 43.7)
P.print(
    "printed_icon",
    [121.5, 40.7, 125.3, 44.6],
    "REAR",
    face="rear",
    icon="network: one box above two",
    outlines=sign(NETWORK, 125.3, 40.7, 121.5, 44.6, True),
    color=WHT,
    plane_y=FY,
)
P.brand([149.0, 43.7, 176.3, 51.7], "REAR", "maker logo", face="rear")
rear("DESIGNED AND ENGINEERED IN THE USA BY GEMINI, PRODUCED IN CHINA", 105.0, 14.8, 202.2, 16.7)
rear("POWER SUPPLY", 203.7, 44.6, 219.3, 46.2)
rear("AC 100-240V 60/50Hz", 200.6, 42.4, 222.4, 44.0)
rear("POWER CONSUMPTION: 10W", 197.2, 40.3, 225.6, 41.9)
rear("AC IN", 207.0, 20.0, 214.0, 22.0)
rear("POWER", 253.6, 45.7, 263.1, 47.6)
rear("ON/OFF", 252.6, 22.8, 262.7, 24.7)
P.brand([100.8, 38.0, 233.4, 77.7], "RIGHT", "large sunk maker lettering in the right end wall", face="right")
P.brand(
    [100.8, 38.0, 233.4, 77.7],
    "B06",
    "large sunk maker lettering in the left end wall (taken as high as on the right end)",
    face="left",
)

# ---- proof and words ----------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note="Laid on the undistorted copy of the straight picture. Pieces that stand up (knobs, slider cap, jog) lean outward on it.",
    )
for k, f in (
    ("HERO", "hero"),
    ("B06", "b06"),
    ("FRONT", "front"),
    ("RIGHT", "right"),
    ("REAR", "rear"),
    ("B07", "b07"),
    ("TOP", "top"),
):
    P.camera_file(
        k,
        f"work/cam-{f}.json",
        note="Seven pictures solved together with one lens term each. Test: key outlines fitted in the other pictures only, then looked for in this one.",
    )
P.gaps = [
    "Bottom: no picture of the underside was found (looked for pictures on: fetch.py search and used, WebSearch, Marktplaats, Bonedo, Delamar, LDLC, Woodbrass, Star's Music, Sonovente, DJ City; eBay and Reverb pages refuse the tool, their links are kept). Flat middle, screws, rating plate and the place of the rear left foot are not known.",
    "Left end: no straight picture; it is seen at an angle on B06 only. The vents and screw holes of the left belly slope are taken as the mirror image of the right one (estimate).",
    "Inside: no inside picture, exploded view, service manual or spare part was found for this unit.",
    "The manual was read as text only (stored copy at Farnell; the tool could not save the file). Its drawings were not measured.",
    "The listed size 320 x 380 x 105 mm is wrong: the maker states 304.8 x 333.4 x 114.3 mm.",
    "Not visible, so estimated: thickness of cover and walls, depth of the key frames, dimples, studs and grooves, thickness of the jog plate, travel of the keys.",
    "The top cover is one moulding with the case; it is split into three plates here only at the two real grooves.",
    "The rear print lies on the sunk panel 7.1 mm inside the rear edge (plane_y); the Blender check draws it on the outer rear edge.",
    "The lights, white ring and VINYL of the jog window were found 5 mm under the glass from two pictures, without allowing for refraction in the glass.",
    "The cameras here carry no lens term, so in the Blender overlay things near the picture corners sit up to 1.5 mm off; the measured places were read with the lens term.",
    "Key heights are good to about 0.5 mm: PITCH BEND, CUE, PLAY and HOT CUE were read from the end, front and rear, the others only at an angle.",
]
P.brief = dict(
    summary="One-deck tabletop media player in matt black: a level top with a large rubber-rimmed jog wheel, a raised display wedge behind it, a control strip on each side.",
    start_from="No Gemini unit has been measured before; the case is a plain box like a CDJ, the display wedge is a leaning face of its own.",
    new_shapes=[
        "Display wedge that leans 14 degrees, with port, two keys and a ribbed encoder square to its face.",
        "Jog rim: a 47 degree cone with 24 round dimples and 72 studs in slanting threes.",
        "Jog centre window with 36 wedge lights.",
        "Spun-metal CUE and PLAY keys.",
        "Two stripes of slanting diamond dots along the grooves.",
        "Belly that slopes in at both ends, with round pot feet.",
    ],
)
P.play = [
    "CUE and PLAY/PAUSE: transport. REV: plays backward.",
    "Jog: scratch on the plate when VINYL is on, pitch bend on the rim. JOG ADJUST sets how heavy it feels.",
    "START TIME, STOP TIME: how fast the platter starts and stops.",
    "HOT CUE 1-4: set and jump; with SHIFT they are deleted.",
    "IN, OUT, RELOOP and AUTO LOOP 2-16: loops; with SHIFT the short loop rolls.",
    "Tempo slider: speed; the cap has no lock in the middle that the pictures would show.",
    "FILTER: low pass to the left, high pass to the right.",
    "BROWSE turns through the library, press to load; BACK goes back.",
    "SETTINGS, USB, MIDI, LINK: source and menu. EJECT: before a stick is pulled out.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
