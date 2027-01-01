"""Stanton SCS.4DJ packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)

Places: x from the left end, y from the rear wall of the decks toward the player, z above the desk, h above the level top face.
The screen block hangs over the rear wall (y down to -11.9) and the mixer bulges out in front (y up to 278.5).
How it was measured: seventeen pictures were solved together (cameras and marks in one fit, work/ba5.pkl in the raw folder); the scale is the
published width of 442 mm. The straight studio picture (TOP) was then laid flat on the top face and every edge snapped on it. What stands high
is shifted on that picture: true y = y + z * (190 - y) / 1376, true x = x + z * (221 - x) / 1376 (centre found from the ten white knob caps).
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "stanton-scs-4dj"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
M = "manual/119591.pdf"
P.source("SPEC", M, page=62, title="User manual p.62: specifications, 442 x 291 x 73 mm, 2.2 kg")
P.source("M10", M, page=10, title="User manual p.10: features of the front, rear and top")
P.source("M12", M, page=12, title="User manual p.12: maker render straight from above with numbers")
P.source("M13", M, page=13, title="User manual p.13: deck controls, render")
P.source("M16", M, page=16, title="User manual p.16: mixer and screen controls, render")
P.source("M19", M, page=19, title="User manual p.19: straight front and rear renders", tag="photo", tol=0.4)
P.source("M01", M, page=1, title="User manual, cover: angled maker render", tag="photo", tol=0.5)
P.source("M61", M, page=61, title="User manual p.61: the four USB sockets")
for k, f, t, tol in (
    ("TOP", "bonedo_scs4dj_front.jpg", "Maker studio photo straight from above, 2403 px", 0.25),
    ("HERO", "futurecdn_501e8c06f3d56152ef2d1fbb744fb7bd.jpg", "Maker studio photo, front left three-quarter view", 0.6),
    ("SIDE", "crossfadr_scs4dj_side-1.jpg", "Maker studio photo, front right three-quarter view", 0.6),
    ("FP", "crossfadr_scs4dj_front-1.jpg", "Maker studio photo, straight front view", 0.5),
    ("RP", "long-mcquade_xl_scs4dj-back-lg.webp", "Maker studio photo, straight rear view", 0.4),
    ("REARA", "futurecdn_295497b27ad3ab9f611700706a121596.jpg", "Maker studio photo, rear three-quarter view", 0.6),
    (
        "UNDER",
        "futurecdn_696689b82be4c7941d9f62d3dac9598e.jpg",
        "Maker studio photo, corner of the underside with the open storage bay",
        1.5,
    ),
    ("A08", "4dj-6165508.jpg", "Used unit from above, 2048 px", 0.6),
    ("A09", "4dj-6165509.jpg", "Used unit, left deck close up", 0.6),
    ("A10", "4dj-6165510.jpg", "Used unit, mixer and screen close up", 0.6),
    ("A11", "4dj-6165511.jpg", "Used unit, right deck close up with the open USB socket", 0.6),
    ("A12", "4dj-6165512.jpg", "Used unit, screen switched on", 0.6),
    ("A13", "4dj-6165513.jpg", "Used unit, rear edge from behind and above", 0.8),
    ("A889", "4dj-3176889.jpg", "Used unit from above", 0.6),
    ("CONN", "review-connections.jpg", "Review unit, rear sockets with cables", 1.0),
    ("D1", "djworx_scs4dj_1.jpg", "Screen block from the front left", 1.0),
    ("D2", "djworx_scs4dj_5.jpg", "Screen block with side keys", 1.0),
    ("D4", "djworx_scs4dj_4.jpg", "Right end of the screen block and the rubber USB flap", 1.0),
    ("D5", "djworx_scs4dj.jpg", "Mixer from the front: caps, knobs, level lights", 1.0),
    ("MIX", "review-mixer.jpg", "Review unit, mixer close up", 1.0),
    ("DECK", "review-deck.jpg", "Review unit, left deck close up", 1.0),
    ("DARK", "djworx_stanton-scs4dj_6012832512_o-scaled.jpg", "Unit in the dark: jog dots, wheel and screen", 1.0),
    ("LIT", "marktplaats_126cd1e7-77bd-4d10-ab27-2c9cd013f781.jpg", "Used unit with all lamps on", 1.0),
    ("LOGO", "djworx_scs4dj_24.jpg", "Grain of the mixer face close up", 1.0),
):
    P.source(k, f, title=t, tag="photo", tol=tol)
T = P.drawing("work/top.json", "TOP")
TX = json.load(open(os.path.join(RAW, "work/texts.json")))  # boxes round the printed words, found on the flat TOP picture

ph = lambda v, src="TOP", how=None, tol=0.25: photo(round(float(v), 2), src, how, tol)


def true(x, y, z):
    return round(x + z * (221 - x) / 1376, 2), round(y + z * (190 - y) / 1376, 2)


# ---- unit ----------------------------------------------------------------------------------------------------------------
W, D = pub(442, "SPEC"), ph(272.3, "TOP", "rear wall to front wall of the decks, joint fit of 17 pictures", 0.5)
H, FOOT = ph(54.1, "M19", "desk to the top face, straight front and rear views", 0.4), ph(2.1, "M19", "front and rear views", 0.3)
h_ = float(H)
HX, HY = 221.0, 136.15
X, Y = lambda x: round(x - HX, 2), lambda y: round(y - HY, 2)
XY, XZ, YZ = (
    (lambda L: [[X(a), Y(b)] for a, b in L]),
    (lambda L: [[X(a), round(b, 2)] for a, b in L]),
    (lambda L: [[Y(a), round(b, 2)] for a, b in L]),
)
P.identity = dict(
    brand="Stanton",
    model="SCS.4DJ",
    maker="Stanton Magnetics (Stanton DJ)",
    category="all-in-one",
    decks=2,
    mixer_channels=2,
    year_released=pub(2011, "M10", "manual (c) 2011; shown at Musikmesse 2011"),
    status="discontinued",
    colours=["black"],
    naming='Show as "in the style of a two-deck media player with a mixer"; never print the maker name or logo.',
)
OVER_R, OVER_F = est(
    11.9,
    "rear lower edge of the screen block: upper edge measured (y -8.3), the wall stands square to the 10 degree face over 22 mm; the sum agrees with the published depth to 0.6 mm",
    1.0,
), ph(6.2, "TOP", "mixer bulge before the front wall of the decks", 0.5)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=ph(5.7, "TOP", "plan corners are cut off at about 45 degrees: 4.0 x 4.0", 0.8),
    published=dict(
        width_mm=pub(442, "SPEC"),
        depth_mm=pub(291, "SPEC", "screen block at the rear to the bulge of the mixer"),
        height_mm=pub(73, "SPEC", "desk to the knob tops"),
        weight_kg=pub(2.2, "SPEC"),
    ),
    measured=dict(
        overhang_rear_mm=OVER_R,
        overhang_front_mm=OVER_F,
        height_to_knob_tops_mm=ph(72.3, "HERO", "top face 54.1 and knob 18.2", 0.6),
        screen_block_top_mm=ph(67.3, "RP", "rear edge above the desk; two rear pictures 67.2 and 67.5", 0.5),
    ),
    feet=dict(
        count=4,
        size_mm=[58.6, 45.8],
        centres_mm=[[52.5, 37.6], [389.5, 37.6], [52.5, 234.3], [389.5, 234.3]],
        note="large flat rubber pads",
    ),
    engine=dict(
        body_color="#1b1b1c",
        face_color="#191919",
        top_color="#3c3c3d",
        legend_color="#d6d8d8",
        legend_dim_color="#a9a9a9",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[7, 147.3], finish="fine leather-like grain, matt", color="#3e3e3f"),
        dict(id="mixer", x=[148.2, 293.8], finish="fine grain, matt, darker", color="#212122"),
        dict(id="deck_right", x=[294.7, 435], finish="fine leather-like grain, matt", color="#3e3e3f"),
    ],
)
P.materials = [
    dict(
        part="upper and lower case",
        material="ABS plastic (est)",
        finish="matt, fine grain, black",
        color="#1b1b1c",
        src="REARA+UNDER",
    ),
    dict(
        part="deck faces",
        material="ABS plastic (est)",
        finish="fine leather-like grain, matt, anthracite",
        color="#3e3e3f",
        src="TOP+DECK",
    ),
    dict(
        part="mixer face",
        material="ABS plastic (est)",
        finish="fine grain, matt, darker than the decks",
        color="#212122",
        src="TOP+LOGO",
    ),
    dict(
        part="knobs and fader caps",
        material="rubber-coated plastic",
        finish="satin black, white inlays",
        color="#0f0f10",
        src="A10+HERO",
    ),
    dict(part="screen cover", material="acrylic plate (est)", finish="smooth, semi-gloss black", color="#0d0d0e", src="A12+D4"),
]
P.specs = dict(
    power="DC 12 V, 2.0 A by the print on the rear (the manual render says 1.5 A)",
    weight_kg=2.2,
    display="4.3-inch colour LCD",
    audio_out="MASTER RCA pair and two 6.35 mm sockets; headphones 6.35 and 3.5 mm",
    audio_in="microphone 6.35 mm",
    usb="4 x USB A (one under a rubber flap on the top, one at the rear, two in the storage bay below), 1 x USB B",
    jog="touch-sensitive top",
)
P.io = [
    dict(panel="rear", what="MASTER out, RCA", count=2),
    dict(panel="rear", what="MASTER out, 6.35 mm", count=2),
    dict(panel="rear", what="USB type A", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC 12 V", count=1),
    dict(panel="rear", what="POWER key", count=1),
    dict(panel="rear", what="Kensington security slot", count=1),
    dict(panel="front", what="microphone, 6.35 mm", count=1),
    dict(panel="front", what="headphones, 6.35 mm", count=1),
    dict(panel="front", what="headphones, 3.5 mm", count=1),
    dict(panel="top", what="USB type A under a rubber flap", count=1),
    dict(panel="bottom", what="USB type A in the storage bay", count=2),
]
P.check("overall depth, screen block to mixer bulge", 11.9 + 272.3 + 6.2, 291, "SPEC", 1.0)
P.check("overall height, desk to knob tops", 72.3, 73, "SPEC", 1.2)
P.check("visible picture of the 4.3-inch screen, width", 95.4, 95.04, "SPEC", 1.5)
P.check("width of the unit on the rear picture (scale from the rear marks)", 441.6, 442, "SPEC", 0.5)

# ---- case ----------------------------------------------------------------------------------------------------------------
SPLIT = 23.6  # seam between the upper and the lower case
PLAN = [[4, 0], [438, 0], [442, 4], [442, 268.3], [438, 272.3], [4, 272.3], [0, 268.3], [0, 4]]
CURVE = [
    [146.0, 272.3],
    [150, 272.8],
    [153, 274.2],
    [156, 276.2],
    [159, 277.7],
    [162, 278.3],
    [166, 278.5],
]  # wall line where the mixer bulges, left half


def curve(off=0.0, mid=None):  # wall line set back by off beside the bulge and by mid on it
    mid = off if mid is None else mid
    half = [[a, round(b - off - (mid - off) * (b - 272.3) / 6.2, 2)] for a, b in CURVE]
    return half + [[442 - a, b] for a, b in reversed(half)]


def bulge(back, off=0.0, mid=None):
    return [[146.0, back]] + curve(off, mid) + [[296.0, back]]


UF = [[0, 0], [1.3, 24.6], [7.0, 30.5], [435, 30.5], [440.7, 24.6], [442, 0]]  # upper case from the front, height from the seam
US = [[0, 0], [0, 27.8], [4.5, 30.5], [267.7, 30.5], [272.3, 27.8], [272.3, 0]]  # and from its end


def slab(x0, x1, y0, y1, z0, z1, r=0, **k):
    return dict(
        box=[round(x1 - x0, 2), round(y1 - y0, 2), round(z1 - z0, 2)],
        r=r,
        at=[X((x0 + x1) / 2), Y((y0 + y1) / 2), round(z0, 2)],
        **k,
    )


U = lambda z: round(z - SPLIT, 2)
REAR_P = [[12.2, 40.9], [429.9, 40.9], [429.9, 23.0], [425.4, 23.0], [424.9, 12.3], [17.1, 12.3], [16.6, 23.0], [12.2, 23.0]]
FRONT_P = [
    [12.9, 37.2],
    [429.1, 37.2],
    [429.1, 23.6],
    [426.0, 23.6],
    [425.2, 10.9],
    [312, 10.9],
    [303, 11.5],
    [294, 13.9],
    [287, 17.0],
    [282, 18.2],
    [277, 18.4],
    [165, 18.4],
    [160, 18.2],
    [155, 17.0],
    [148, 13.9],
    [139, 11.5],
    [130, 10.9],
    [16.8, 10.9],
    [16.0, 23.6],
    [12.9, 23.6],
]


def wall(L, dz, y0, y1, **k):
    return dict(pts=[[X(a), round(b - dz, 2)] for a, b in L], d=round(y1 - y0, 2), at=[0, Y((y0 + y1) / 2), 0], **k)


upper = [
    dict(xy=XY(PLAN), h=30.5, within=[dict(pts=XZ(UF), d=700), dict(pts=YZ(US), d=700, turn=90)]),
    dict(
        xy=XY(bulge(255)),
        h=30.5,
        within=[dict(pts=YZ([[200, 0], [200, 30.5], [273.8, 30.5], [278.5, 27.8], [278.5, 0]]), d=700, turn=90)],
    ),
    slab(3.2, 438.8, 10.2, 263.5, -1, 22, cut=True),
    slab(8.6, 433.4, 10.2, 263.5, -1, 28.4, cut=True),
    slab(9, 433, 2.0, 10.4, U(40.9), U(43.4)),
    slab(9, 433, 2.5, 10.4, U(40.9), 28.4),
    wall(REAR_P, SPLIT, -2, 11, cut=True),
    dict(xy=XY(bulge(258, 2.9, 0.9)), h=13.6, cut=True),
    wall(FRONT_P, SPLIT, 262, 285, cut=True),
    slab(147.4, 294.6, -3, 64, U(40.9), 40, cut=True),
    slab(7.0, 147.3, 4.6, 267.6, 28.4, 40, cut=True),
    slab(294.7, 435.0, 4.6, 267.6, 28.4, 40, cut=True),
    slab(148.2, 293.8, 63.0, 267.6, 28.4, 40, cut=True),
    dict(xy=XY(bulge(255, 4.8)), h=12, at=[0, 0, 28.4], cut=True),
]
P.part(
    "upper_case",
    "Upper case: raised lip round the whole unit",
    "chassis",
    dict(w=W, d=ph(278.5, "TOP", "with the bulge"), h=ph(30.5, "M19", "seam to the top face", 0.4)),
    dims=dict(
        wall=est(3.2, "usual for a moulded case; the inside cannot be seen", 1.0),
        side_chamfer=[ph(5.7, "M19", "run", 0.3), ph(5.9, "M19", "drop", 0.3)],
        front_and_rear_bevel=[ph(4.6, "TOP", "run", 0.3), ph(2.7, "M19", "drop", 0.3)],
        corner_cut=ph(4.0, "TOP", "plan, all four corners", 0.5),
        bulge_x=[ph(146.0, "TOP", None, 1.0), ph(296.0, "TOP", None, 1.0)],
        front_opening_z=ph(37.2, "M19"),
        rear_opening_z=ph(40.9, "M19"),
    ),
    profile=dict(
        kind="solids", what="shell, heights from the seam 23.6 above the desk", c="photo", src="M19+TOP", tol=0.5, solids=upper
    ),
    look=dict(type="chassis"),
    material="ABS plastic (est)",
    colour="#1b1b1c",
    finish="matt, fine grain",
    detail=[
        "The end walls lean in a little toward the top (1.3 mm), then a chamfer of 5.7 x 5.9 mm runs to the top face.",
        "Front and rear edges have a flat bevel of 4.6 x 2.7 mm.",
        "The mixer part swells out by 6.2 mm at the front in a soft S-curve on both sides; the bevel follows it.",
        "Front and rear walls end above the socket panels: the panels lie behind the lip, 2.9 mm deep in front (0.9 on the bulge) and 7.6 mm deep at the rear.",
        "At both ends of each panel the lip runs down as a cheek 12 to 13 mm wide.",
    ],
    refs=[
        ("M19", "straight front and rear"),
        ("TOP", "plan"),
        ("HERO", "bulge, bevel and left end"),
        ("REARA", "rear edge and right end wall"),
    ],
    build=[
        "Pull the plan outline up and cut it to the front and the end outline.",
        "Add the bulge with its S-curves.",
        "Hollow it from below.",
        "Cut the openings for the front and rear panels, the gap for the screen block and the three fields of the top.",
    ],
    unknown=["wall thickness", "inner ribs and screw posts"],
)
P.place("upper_case", "body", HX, HY, SPLIT)

LZ = lambda z: round(z - 2.1, 2)
STRIP = [
    [120, LZ(10.9)],
    [130, LZ(10.9)],
    [139, LZ(11.5)],
    [148, LZ(13.9)],
    [155, LZ(17.0)],
    [160, LZ(18.2)],
    [165, LZ(18.4)],
    [277, LZ(18.4)],
    [282, LZ(18.2)],
    [287, LZ(17.0)],
    [294, LZ(13.9)],
    [303, LZ(11.5)],
    [312, LZ(10.9)],
    [322, LZ(10.9)],
    [312, LZ(6.6)],
    [303, LZ(7.2)],
    [294, LZ(9.6)],
    [287, LZ(12.6)],
    [282, LZ(13.8)],
    [277, LZ(14.0)],
    [165, LZ(14.0)],
    [160, LZ(13.8)],
    [155, LZ(12.6)],
    [148, LZ(9.6)],
    [139, LZ(7.2)],
    [130, LZ(6.6)],
    [120, LZ(6.6)],
]
BAY = (102.5, 339.5, 79.0, 209.0)
lower = [
    dict(
        xy=XY(PLAN),
        h=LZ(SPLIT) - 15.4,
        at=[0, 0, 15.4],
        within=[dict(pts=XZ([[3.4, 15.4], [1.2, 18.2], [0, 21.5], [442, 21.5], [440.8, 18.2], [438.6, 15.4]]), d=700)],
    ),
    slab(-5, 447, 5.5, 280, 14, 30, cut=True, r=0) if False else slab(12.7, 429.3, -5, 280, 14, 30, cut=True),
    dict(
        side=YZ(
            [
                [8.6, 0],
                [7.1, 1.6],
                [7.1, LZ(12.3)],
                [9.6, LZ(12.3)],
                [9.6, 21.5],
                [267.3, 21.5],
                [267.3, LZ(10.9)],
                [269.6, LZ(10.9)],
                [269.6, 4.5],
                [264.8, 0],
            ]
        ),
        w=416.4,
    ),
    dict(side=YZ([[255, -1], [260, -1], [269.0, 9.0], [269.0, LZ(18.4)], [278.4, LZ(18.4)], [278.4, -1]]), w=182, cut=True),
    dict(xy=XY(bulge(250, 2.9, 0.5)), h=30, at=[0, 0, -2], within=[dict(pts=XZ(STRIP), d=700)]),
    *[
        dict(xy=XY([[a, 250], [b, 250], [b, 269.4], [a, 269.4]]), h=30, at=[0, 0, -2], within=[dict(pts=XZ(STRIP), d=700)])
        for a, b in ((120, 146.5), (295.5, 322))
    ],
    *[
        dict(
            side=YZ([[250, 1.4], [b0, 1.4], [f0, LZ(z0) + 0.3], [f0 - 0.2, LZ(z0) + 1.7], [250, LZ(z0) + 3.2]]),
            w=w,
            at=[X(x), 0, 0],
        )
        for x, w, b0, f0, z0 in (
            (221, 118, 262.0, 274.5, 14.0),
            (158.5, 7.5, 262.4, 272.0, 13.0),
            (283.5, 7.5, 262.4, 272.0, 13.0),
            (151, 8, 263.0, 269.2, 10.0),
            (291, 8, 263.0, 269.2, 10.0),
            (142.5, 9.5, 264.0, 268.9, 8.0),
            (299.5, 9.5, 264.0, 268.9, 8.0),
            (134, 9, 264.6, 268.9, 6.9),
            (308, 9, 264.6, 268.9, 6.9),
        )
    ],
    slab(15.5, 426.5, 10.5, 258, 2.5, 40, cut=True),
    slab(BAY[0], BAY[1], BAY[2], BAY[3], -2, 40, r=6, cut=True),
]
for x, y in ((271.5, 39.5), (170.5, 39.5)):
    lower.append(dict(cyl=[7.0, 12], at=[X(x), Y(y), -1], cut=True))
P.part(
    "lower_case",
    "Lower case with the stepped foot",
    "chassis",
    dict(
        w=W,
        d=ph(
            278.0,
            "HERO+SIDE+M01+M19",
            "with the strip under the bulge: its lower edge read level from the front and from above",
            1.0,
        ),
        h=ph(21.5, "M19", "floor to the seam", 0.4),
    ),
    dims=dict(
        wall=est(2.5, "usual for a moulded case", 1.0),
        lip_bottom_z=ph(17.5, "M19", None, 0.3),
        foot_step_in=ph(12.7, "M19", "the part below the lip stands back by this much at both ends", 0.4),
        floor_z=ph(2.1, "M19", None, 0.3),
        strip_h=ph(4.3, "M19", "upright strip under the front panel", 0.4),
        bay_opening=[
            ph(237, "UNDER", "left edge measured at 89.5 from the end of the floor; the right edge taken as its mirror image", 8),
            est(130, "only 120 mm of the depth can be seen", 15),
        ],
        screw_hole_dia=ph(7.0, "UNDER", None, 1.0),
    ),
    profile=dict(
        kind="solids", what="tray, heights from its floor 2.1 above the desk", c="photo", src="M19+UNDER", tol=1.0, solids=lower
    ),
    look=dict(type="chassis"),
    material="ABS plastic (est)",
    colour="#171718",
    finish="matt, fine grain",
    detail=[
        "Under the lip the case steps in by 12.7 mm at both ends, so the unit seems to float.",
        "Below the front panel runs an upright strip 4.3 mm high, then the edge falls back at about 45 degrees to the floor.",
        "Under the mixer this strip rises by 7.5 mm in an S-curve and comes forward with the bulge, 0.5 mm behind the lip there.",
        "In the floor: a large storage bay with a removable cover, sunk screw holes of 7 mm, four rubber pads, a printed name plate.",
    ],
    refs=[
        ("UNDER", "floor, bay, screw hole and pad"),
        ("M19", "front and rear outline"),
        ("HERO", "strip under the front panel"),
        ("REARA", "rear lower edge"),
    ],
    build=[
        "Pull the stepped end outline along the width.",
        "Add the lip parts at both ends.",
        "Raise the strip under the mixer.",
        "Hollow it from above and cut the bay.",
    ],
    unknown=[
        "true number and places of all screw holes: only one is on a picture, its mirror image is assumed",
        "front half of the underside",
    ],
)
P.place("lower_case", "body.lower", HX, HY, 2.1, parent="body")

FY = lambda y, t=272.3 / 2: round(y - HY, 2)
P.part(
    "front_panel",
    "Front panel for sockets and knobs",
    "panel",
    dict(w=ph(416.2, "M19"), d=ph(10.2, "TOP+HERO+M19", "with the bulge", 1.0), h=ph(26.3, "M19", "z 10.9 to 37.2")),
    dims=dict(
        set_back=ph(2.9, "TOP+FP", "behind the lip beside the mixer", 0.5),
        set_back_on_bulge=ph(
            0.9,
            "HERO+SIDE+M01+M19",
            "its lower edge seen level gives z 18.4, seen from above 17.3: so it stands further forward",
            0.7,
        ),
        thickness=est(2.0, "the edge at the left slit looks about this thick", 0.6),
        middle_h=ph(18.8, "M19+FP", "over the mixer the panel is lower: z 18.4 to 37.2", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="curved plate cut to the outline seen from the front; heights from its lower edge 10.9 above the desk",
        c="photo",
        src="M19+TOP",
        tol=0.6,
        solids=[
            dict(
                xy=XY(
                    [[12.9, 267.4], [12.9, 269.4]]
                    + curve(2.9, 0.9)
                    + [[429.1, 269.4], [429.1, 267.4]]
                    + [q for q in reversed(curve(4.9, 2.9))]
                ),
                h=26.3,
                within=[dict(pts=[[X(a), round(b - 10.9, 2)] for a, b in FRONT_P], d=700)],
            )
        ]
        + [
            dict(cyl=[dd, 12], at=[X(x), Y(274), round(z - 10.9, 2)], axis=[0, -1, 0], cut=True)
            for x, z, dd in (
                (29.4, 21.9, 11.0),
                (412.6, 21.9, 11.0),
                (395.3, 17.9, 5.6),
                (74.0, 25.0, 7.0),
                (109.0, 25.0, 7.0),
                (333.0, 25.0, 7.0),
                (368.0, 25.0, 7.0),
            )
        ],
    ),
    material="ABS plastic (est)",
    colour="#30302f",
    finish="matt, smoother than the lip and plainly lighter: 1.6 times as bright in HERO, SIDE and M01; no printing on it",
    detail=[
        "Follows the bulge of the mixer.",
        "Its lower outer corners are notched 3 to 4 mm where the lower case comes up.",
        "The words for these controls are printed on the top face above them.",
    ],
    refs=[
        ("M19", "straight front"),
        ("FP", "straight front photo"),
        ("HERO", "panel, slit at the left end and notch"),
        ("SIDE", "right half"),
    ],
    build=[
        "Bend the plate along the wall line, 2.9 mm behind it.",
        "Cut it to the front outline.",
        "Drill the holes for sockets and shafts.",
    ],
)
P.place("front_panel", "body.front_panel", HX, HY, 10.9, parent="body")
P.part(
    "rear_panel",
    "Rear panel for the sockets",
    "panel",
    dict(w=ph(417.7, "M19"), d=est(2.0, "thickness, hidden", 0.7), h=ph(28.6, "M19", "z 12.3 to 40.9")),
    dims=dict(set_back=ph(7.6, "REARA+RP", "behind the rear edge of the lip", 0.8)),
    profile=dict(
        kind="solids",
        what="plate, heights from its lower edge 12.3 above the desk",
        c="photo",
        src="M19+RP",
        tol=0.5,
        solids=[dict(pts=[[X(a), round(b - 12.3, 2)] for a, b in REAR_P], d=2.0)]
        + [
            dict(box=[a, b, 12], at=[X(x), 6, round(z - 12.3, 2)], axis=[0, -1, 0], cut=True)
            for x, z, a, b in (
                (288.8, 27.3, 12.2, 11.0),
                (271.5, 29.2, 13.6, 6.2),
                (325.6, 27.9, 9.2, 11.2),
                (411.5, 35.3, 11.2, 5.4),
                (31.7, 25.3, 7.2, 3.0),
            )
        ]
        + [
            dict(cyl=[dd, 12], at=[X(x), 6, round(z - 12.3, 2)], axis=[0, -1, 0], cut=True)
            for x, z, dd in ((129.8, 26.4, 11.0), (149.8, 26.4, 11.0), (170.9, 25.3, 8.4), (190.9, 25.3, 8.4))
        ],
    ),
    material="ABS plastic (est)",
    colour="#1c1c1d",
    finish="matt, white and light blue printing",
    detail=[
        "Lies deep under the lip, so its upper part is in shadow; the screen block hangs over its middle.",
        "Lower outer corners notched like the front panel.",
    ],
    refs=[
        ("M19", "straight rear"),
        ("RP", "straight rear photo"),
        ("REARA", "depth behind the lip"),
        ("CONN", "sockets on a real unit"),
    ],
    build=["Plate cut to the rear outline.", "Cut the openings for the sockets."],
)
P.place("rear_panel", "body.rear_panel", HX, 8.6, 12.3, parent="body")


# top fields: three plates, level with the rim
def field(id, name, x0, x1, y0, y1, colour, finish, refs, det, outline=None):
    P.part(
        id,
        name,
        "plate",
        dict(
            w=ph(x1 - x0, "TOP", "edge lines"),
            d=ph(y1 - y0, "TOP", "edge lines"),
            h=est(2.1, "thickness of the modelled sheet; hidden", 0.8),
        ),
        look=dict(type="plate"),
        colour=colour,
        finish=finish,
        refs=refs,
        material="ABS plastic (est)",
        detail=det,
        build=["Flat sheet, every opening cut through.", "Print on it."],
    )
    P.place(id, "top." + id, ph((x0 + x1) / 2), ph((y0 + y1) / 2), h_ - 2.1, parent="body")


DECKREF = [("TOP", "from above"), ("DECK", "grain on a real unit"), ("A09", "left deck close up")]
field(
    "face_deck_left",
    "Face of the left deck",
    7.0,
    147.3,
    4.6,
    267.6,
    "#3e3e3f",
    "fine leather-like grain, matt",
    DECKREF,
    [
        "Given as a sheet so that openings and printing can lie on it; it runs into the bevels without a gap.",
        "Two smooth darker fields lie in it, behind the effect knobs and behind the lower half of the jog, and a lighter raised-looking strip under the pitch fader.",
    ],
)
field(
    "face_deck_right",
    "Face of the right deck",
    294.7,
    435.0,
    4.6,
    267.6,
    "#3e3e3f",
    "fine leather-like grain, matt",
    [("TOP", "from above"), ("A11", "right deck close up"), ("HERO", "grain and fields")],
    [
        "As the left deck, moved by 263 mm; the pitch strip is at the far right and the printed fields are mirrored.",
        "Rear left corner: opening of the USB socket under its rubber flap.",
    ],
)
field(
    "face_mixer",
    "Face of the mixer",
    148.2,
    293.8,
    63.4,
    267.6,
    "#212122",
    "fine grain, matt, darker than the decks",
    [("TOP", "from above"), ("A10", "real unit close up"), ("LOGO", "grain very close")],
    ["Begins at the lower edge of the screen block.", "A V-shaped groove 0.9 wide separates it from both decks."],
)
P.part(
    "mixer_tongue",
    "Front end of the mixer face on the bulge",
    "panel",
    dict(w=ph(140, "TOP"), d=ph(6.2, "TOP", "y 267.6 to 273.8"), h=est(2.1, "as the face", 0.8)),
    profile=dict(
        kind="solids",
        what="flat tongue",
        c="photo",
        src="TOP",
        tol=0.5,
        solids=[
            dict(
                xy=[
                    [a - 221, b - 267.6]
                    for a, b in [
                        [148.4, 267.6],
                        [150.5, 268.6],
                        [154, 270.8],
                        [157.5, 272.6],
                        [161, 273.6],
                        [165, 273.8],
                        [277, 273.8],
                        [281, 273.6],
                        [284.5, 272.6],
                        [288, 270.8],
                        [291.5, 268.6],
                        [293.6, 267.6],
                    ]
                ],
                h=2.1,
                at=[0, -3.1, 0],
            )
        ],
    ),
    material="one piece with the mixer face",
    colour="#212122",
    finish="as the mixer face",
    refs=[("TOP", "curved front end"), ("HERO", "line between face and bevel")],
    build=["Join it to the mixer face."],
)
P.place("mixer_tongue", "top.mixer_tongue", 221.0, 270.7, h_ - 2.1, parent="body")

# feet, storage bay
P.part(
    "foot",
    "Rubber pad",
    "foot",
    dict(
        w=ph(58.6, "RP", "x 22 to 80 and 360 to 420", 1.5),
        d=ph(45.8, "UNDER", "laid flat from its own right angles, width as in RP", 2.5),
        h=FOOT,
    ),
    look=dict(type="foot"),
    dims=dict(
        corner_r=ph(5.0, "UNDER", None, 1.0),
        from_floor_end=ph(10.0, "UNDER", None, 1.5),
        from_floor_edge=ph(7.6, "UNDER", None, 1.5),
    ),
    profile=dict(
        kind="solids",
        what="pad",
        c="photo",
        src="UNDER",
        tol=0.6,
        solids=[dict(inset=[[0.6, 0], [0, 0.6], [0, 2.1]], w=58.6, d=45.8, r=5.0)],
    ),
    material="rubber",
    colour="#262627",
    finish="matt, finely rough",
    refs=[
        ("UNDER", "pad at the rear right corner"),
        ("M19", "height and width; drawn 47 wide there, the photos show 58.6"),
        ("RP", "pads from the rear"),
    ],
    build=["Rounded pad, lower edge softened."],
)
for i, x, y in (
    ("rear_left", 52.5, 37.6),
    ("rear_right", 389.5, 37.6),
    ("front_left", 52.5, 234.3),
    ("front_right", 389.5, 234.3),
):
    P.place(
        "foot",
        "foot." + i,
        ph(x, "RP+UNDER", None, 1.5),
        ph(
            y,
            "UNDER",
            "front pads: the same distance from the front edge is assumed" if "front" in i else None,
            2.0 if "rear" in i else 4.0,
        ),
        0,
        parent="body.lower",
    )
bw, bd = BAY[1] - BAY[0], BAY[3] - BAY[2]
P.part(
    "storage_bay",
    "Storage bay for a disk with two USB sockets",
    "panel",
    dict(
        w=ph(bw + 6, "UNDER", None, 8),
        d=est(bd + 6, "see the case", 15),
        h=est(25.0, "room for a 2.5 inch disk with its plug; walls look about this deep", 5),
    ),
    dims=dict(wall=est(2.0, "moulded", 0.7), cover_ledge=ph(3.0, "UNDER", "stepped rim round the opening", 1.0)),
    profile=dict(
        kind="solids",
        what="tub open downward, heights from its rim",
        c="photo",
        src="UNDER",
        tol=4,
        solids=[
            dict(box=[bw + 6, bd + 6, 25], r=8),
            dict(box=[bw, bd, 24], r=6, at=[0, 0, -1.0], cut=True),
            dict(box=[13.2, 1.2, 5.8], at=[281 - 221, -bd / 2 + 0.5, 17.0], colour="#b9b9bb", metal=True),
            dict(box=[13.2, 1.2, 5.8], at=[252.6 - 221, -bd / 2 + 0.5, 17.0], colour="#b9b9bb", metal=True),
            dict(box=[120, 24, 9], r=4, at=[-50, -bd / 2 + 12, 14]),
            dict(box=[20, 26, 6], at=[2, -bd / 2 + 36, 17.5], colour="#2f2f30"),
        ],
    ),
    material="ABS plastic",
    colour="#1a1a1b",
    finish="satin",
    detail=[
        "Two USB type A sockets lie flat in its rear wall, 28.4 mm apart.",
        "A raised rounded block stands beside them, a foam pad next to it.",
        "Two hooks at the end take the tongues of the cover.",
        "Small Phillips screws in the roof.",
    ],
    refs=[
        ("UNDER", "the open bay"),
        ("M61", "two of the four USB sockets are in a compartment"),
        ("M10", "compartment large enough for hard disks"),
    ],
    build=["Tub with a stepped rim.", "Two sockets in the rear wall.", "Block and foam pad."],
    unknown=["depth", "front half", "exact width: right edge not on any picture"],
)
P.place("storage_bay", "body.bay", HX, (BAY[2] + BAY[3]) / 2, 5.0, parent="body.lower")
holes = []
for j in range(4):
    for i in range(18):
        x = -bw / 2 + 31 + i * 10.2 + (j % 2) * 5.1
        holes.append(dict(cyl=[6.4, 8], at=[round(x, 2), round(-bd / 2 + 16 + j * 8.8, 2), -2], cut=True))
P.part(
    "bay_cover",
    "Cover of the storage bay with round vents",
    "panel",
    dict(
        w=ph(bw - 1, "UNDER", None, 8), d=est(bd - 1, "as the bay", 15), h=est(2.6, "thickness at the edge on the picture", 0.7)
    ),
    dims=dict(
        vent_dia=ph(6.4, "UNDER", None, 1.0),
        vent_pitch=ph(10.9, "UNDER", "in the row; 9.2 to the next row", 1.5),
        lock_recess_dia=ph(26, "UNDER", None, 3),
    ),
    profile=dict(
        kind="solids",
        what="plate, heights from its outer face",
        c="photo",
        src="UNDER",
        tol=3,
        solids=[
            dict(inset=[[0.6, 0], [0, 0.6], [0, 2.6]], w=bw - 1, d=bd - 1, r=5.5),
            dict(box=[bw - 50, 38, 1.2], r=4, at=[4, -bd / 2 + 29, -0.1], cut=True),
        ]
        + holes
        + [
            q
            for s in (-1, 1)
            for q in (
                dict(cyl=[26, 1.6], at=[s * (bw / 2 - 26), 14, -0.1], cut=True),
                dict(cyl=[20, 1.0], at=[s * (bw / 2 - 26), 14, 0.6]),
                dict(box=[19, 3.2, 1.6], at=[s * (bw / 2 - 26), 14, 0]),
            )
        ],
    ),
    material="ABS plastic",
    colour="#1d1d1e",
    finish="matt",
    motion=dict(kind="remove", axis="z", note="turn the round locking tabs, lift the cover off"),
    detail=[
        "A sunk field with rows of round vents in a staggered pattern.",
        "Round sunk locking tabs that are turned with a finger or a coin; the manual says they are hard to turn.",
        "A second sunk field without vents beside it.",
    ],
    refs=[("UNDER", "the cover lies loose over the open bay"), ("M10", "removable cover")],
    build=["Plate with rounded corners.", "Sink the vent field and drill the staggered vents.", "Two sunk locks."],
    unknown=[
        "number of vents: 18 x 4 is an estimate, about a third of the field is on the picture",
        "second lock: assumed as a mirror image",
    ],
)
P.place("bay_cover", "body.bay_cover", HX, (BAY[2] + BAY[3]) / 2, 2.3, parent="body.lower")
P.part(
    "case_screw",
    "Case screw, sunk in the floor",
    "screw",
    dict(dia=est(5.6, "fits the 7 mm hole", 0.6), h=est(2.0, "usual pan head", 0.5)),
    profile=dict(
        kind="solids",
        c="est",
        src="UNDER",
        tol=0.6,
        solids=[
            dict(cyl=[5.6, 2.0], bevel=0.6),
            dict(box=[3.4, 0.8, 1.2], at=[0, 0, 1.1], cut=True),
            dict(box=[0.8, 3.4, 1.2], at=[0, 0, 1.1], cut=True),
        ],
    ),
    material="steel",
    colour="#1a1a1a",
    finish="black",
    refs=[("UNDER", "dark hole in the floor; the head itself is not visible"), ("A13", "same maker screw at the cable clamp")],
    build=["Pan head with a Phillips cross."],
    unknown=["head form"],
)
for i, x in (("a", 271.5), ("b", 170.5)):
    P.place(
        "case_screw",
        "body.screw_" + i,
        ph(x, "UNDER", "b: mirror image, assumed", 2.5),
        ph(39.5, "UNDER", None, 2.0),
        8.0,
        face="bottom",
        parent="body.lower",
    )

# ---- screen block: a slab that leans 10 degrees --------------------------------------------------------------------------
LEAN = ph(10.0, "HERO+SIDE+M01", "side keys matched between four pictures: 10.0, 9.9, 9.8 degrees", 0.5)
fz = lambda y: 65.1 - 0.17633 * y  # height of the black cover over a plan y
SN, CS = math.sin(math.radians(10)), math.cos(math.radians(10))
V0 = -6.0
P.plane(
    "screen",
    (
        ph(149.6, "TOP", "edge of the black cover", 0.4),
        ph(V0, "TOP+HERO", "edge of the black cover", 0.6),
        ph(fz(V0), "HERO+M01+RP", "marks of the side keys in two pictures; the front edge meets the mixer face at y 63.4", 0.6),
    ),
    LEAN,
    (ph(142.8, "TOP"), ph(round(68.2 / CS, 2), "TOP", "along the slope", 0.6)),
    "TOP+HERO",
    "the leaning cover plate of the screen block",
)
vv = lambda y: round((y - V0) / CS, 2)
ZB = 41.2
side = [
    [-11.9, 45.3 - ZB],
    [-8.3, 66.4 - ZB],
    [-7.4, 67.2 - ZB],
    [-6.0, round(fz(-6.0) + 0.3 - ZB, 2)],
    [63.4, round(fz(63.4) - ZB, 2)],
    [63.4, 50 - ZB],
    [9.5, 0],
]


def plan(w, y0, y1, r, n=8):
    a = [[-w / 2, y1]] + [
        [round(-w / 2 + r - r * math.cos(math.radians(90 * i / n)), 2), round(y0 + r - r * math.sin(math.radians(90 * i / n)), 2)]
        for i in range(n + 1)
    ]
    return a + [[-q[0], q[1]] for q in reversed(a)]


MY = 25.75
on_face = lambda x, y, w: [round(x - 221, 2), round(y - MY + w * SN, 3), round(fz(y) - ZB + w * CS, 3)]
NORM, INTO = [0, round(SN, 5), round(CS, 5)], [0, round(-SN, 5), round(-CS, 5)]
house = [
    dict(
        side=[[round(a - MY, 2), b] for a, b in side],
        w=160,
        within=[dict(xy=[[a, round(b - MY, 2)] for a, b in plan(146.4, -11.9, 64, 15)], h=60, at=[0, 0, -10])],
    ),
    dict(box=[142.8, round(68.2 / CS, 2), 6], r=11.5, at=on_face(221, 28.1, -1.5), axis=NORM, cut=True),
    dict(box=[142.8, 30, 6], at=on_face(221, 48.4, -1.5), axis=NORM, cut=True),
    dict(box=[104, 62, 12], at=on_face(220.9, 31.2, -9.0), axis=NORM, cut=True),
]
for x in (180.2, 262.0):
    house.append(dict(cyl=[8.0, 4], at=[x - 221, -5.0 - MY, 43.4 - ZB - 0.9], axis=[0, 0.17365, 0.98481], cut=True))
P.part(
    "screen_block",
    "Leaning screen block",
    "panel",
    dict(
        w=ph(146.4, "RP+M19", "lower edge; 145.2 at the top", 0.6),
        d=ph(75.3, "TOP", "rear lower edge to the front line", 1.0),
        h=ph(26.0, "RP", "lowest point under the deck edge to the rear upper edge", 0.8),
    ),
    dims=dict(
        lean_deg=LEAN,
        rear_upper_edge=[ph(-8.3, "TOP", "y", 0.6), ph(67.2, "RP+M19", "z", 0.5)],
        rear_lower_edge=[est(-11.9, "y; from the lean", 1.0), ph(45.3, "RP+M19", "z", 0.5)],
        rear_corner_r=ph(15, "TOP", None, 1.5),
        rim_w=ph(1.8, "TOP", "edge round the black cover", 0.3),
        front_edge_y=ph(63.4, "TOP", None, 0.4),
    ),
    profile=dict(
        kind="solids",
        what="slab seen from its end, corners rounded in plan; heights from its lowest point 41.2 above the desk",
        c="photo",
        src="RP+M19+TOP",
        tol=0.7,
        solids=house,
    ),
    material="ABS plastic (est)",
    colour="#1d1d1e",
    finish="matt, fine grain; the round rear corners catch the light",
    detail=[
        "A slab about 22 mm thick, tilted toward the player by 10 degrees: at the front it runs level into the mixer face, at the rear it stands 13.1 mm over the top face and hangs 8 to 12 mm behind the rear wall.",
        "Its underside is seen above the sockets and has two sunk screws.",
        "A narrow rim 1.8 mm wide frames the black cover at the rear and at both ends.",
    ],
    refs=[
        ("RP", "rear face, round corners and underside"),
        ("REARA", "side wedge above the right deck"),
        ("TOP", "plan"),
        ("D4", "right end on a real unit"),
        ("A12", "front edge"),
    ],
    build=[
        "Pull the end outline along the width.",
        "Round the two rear corners with 15 mm.",
        "Sink the bed for the cover 1.5 mm, cut the opening for the display.",
    ],
    unknown=["how far the rear wall leans: seen only from above and from behind"],
)
P.place("screen_block", "screen.block", 221, MY, ZB, parent="body")
KY = {0: 11.7, 1: 25.4, 2: 39.4, 3: 53.05}
KXL, KXR = 160.65, 281.35
cv = lambda y: round((y - V0) / CS - 34.63, 2)
P.part(
    "screen_cover",
    "Black cover plate with the clear screen window",
    "panel",
    dict(w=ph(142.4, "TOP"), d=ph(69.0, "TOP", "along the slope", 0.6), h=est(1.5, "usual acrylic plate", 0.5)),
    dims=dict(
        window_w=ph(98.4, "A12", "clear field round the picture", 1.0),
        window_d=ph(57.6, "A12", "clear field", 1.0),
        key_opening_w=ph(11.8, "TOP"),
        key_opening_d=ph(9.5, "TOP"),
        corner_r=ph(11.5, "TOP", "rear corners", 1.5),
    ),
    profile=dict(
        kind="solids",
        what="plate, height from its underside",
        c="photo",
        src="TOP+A12",
        tol=0.4,
        solids=[
            dict(box=[142.4, 69.0, 1.5], r=11),
            dict(box=[142.4, 30, 1.5], at=[0, 19.5, 0]),
            dict(box=[98.4, 57.6, 4], at=[-0.1, cv(31.8), -1], cut=True),
        ]
        + [dict(box=[11.8, 9.5, 4], r=1.6, at=[round(x - 221, 2), cv(y), -1], cut=True) for x in (KXL, KXR) for y in KY.values()]
        + [dict(box=[98.4, 57.6, 1.4], at=[-0.1, cv(31.8), 0], colour="#0b0c0e", alpha=0.15)],
    ),
    material="acrylic plate (est)",
    colour="#0d0d0e",
    finish="smooth, semi-gloss black; the window is clear and shiny",
    detail=[
        "One flat sheet: the window of the screen lies level in it, without a frame of its own.",
        "The switched-off screen looks dark grey behind a thin lighter margin.",
        "Eight white dashes point from the keys to the screen.",
    ],
    refs=[
        ("A12", "window and margin on a real unit"),
        ("TOP", "outline"),
        ("D4", "surface and dust on a real unit"),
        ("D2", "screen switched on"),
    ],
    build=["Plate with two round corners at the rear.", "Openings for eight keys.", "Clear window."],
)
P.place("screen_cover", "screen.cover", None, None, -1.5, on="screen", uv=(71.4, 34.63), parent="screen.block")
P.part(
    "display",
    "Colour screen, 4.3 inch",
    "display",
    dict(
        w=est(95.04, "standard picture of a 4.3 inch 480 x 272 panel; measured 95.4", 0.5),
        d=est(53.86, "standard picture; measured 54.6", 0.7),
        h=est(3.0, "hidden", 1.0),
    ),
    look=dict(type="display", style="lcd", accent="#e8501e"),
    dims=dict(diagonal_in=pub(4.3, "SPEC")),
    material="TFT LCD",
    colour="#26272a",
    finish="glossy behind the window",
    light=dict(colour="#ffffff", where="whole picture"),
    detail=[
        "Picture while playing: at both side edges four soft key fields 5.5 mm wide with upright words (Keylock, Zoom or Snap, Edit BPM, Next), the active one orange; at the top two title fields with time, tempo and BPM; in the middle two waveforms with beat lines; A and B with a position bar."
    ],
    refs=[
        ("SPEC", "4.3 inch LCD"),
        ("TOP", "picture as switched on"),
        ("A12", "real unit, start picture"),
        ("D2", "real unit, two waveforms"),
    ],
    build=["Flat glowing panel 1.5 mm under the cover."],
    unknown=["depth under the window"],
)
P.put(
    "display",
    "screen.display",
    None,
    "screen",
    "Colour display",
    on="screen",
    uv=(ph(71.3, "TOP", "middle of the picture"), ph(vv(31.8), "TOP", "middle of the picture", 0.6)),
    h_seat=-4.6,
    manual_ref="Display",
)


def keysol(w, d, h, r, src="TOP", base=-2.5, tol=0.35, crown=0.5):
    return dict(
        kind="solids",
        what="key cap, height from the top face",
        c="photo",
        src=src,
        tol=tol,
        solids=[
            dict(
                inset=[
                    [0, base],
                    [0, round(h - crown, 2)],
                    [round(crown * 0.45, 2), round(h - crown * 0.3, 2)],
                    [round(crown * 1.2, 2), h],
                ],
                w=float(w),
                d=float(d),
                r=r,
            )
        ],
    )


P.part(
    "key_screen",
    "Soft key beside the screen",
    "button",
    dict(
        w=ph(10.35, "TOP", "edge to edge"),
        d=ph(8.1, "TOP", "along the slope"),
        h=ph(2.0, "HERO+SIDE", "plane of the key tops over the plane of the dashes", 0.6),
    ),
    dims=dict(opening_w=ph(11.8, "TOP"), opening_d=ph(9.5, "TOP"), corner_r=ph(1.2, "D4", None, 0.3)),
    look=dict(type="button", style="rubber"),
    profile=keysol(10.35, 8.1, 2.0, 1.2, base=-1.5),
    material="rubber",
    colour="#232324",
    finish="matt",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber key", 0.4)),
    detail=["Plain, no lettering, no light; flat top with softly rounded edges."],
    refs=[("D4", "close up on a real unit"), ("TOP", "plan"), ("A12", "both rows"), ("HERO", "height")],
    build=["Rounded block with softened edges."],
)
for s, x in (("left", KXL), ("right", KXR)):
    for i, y in KY.items():
        P.put(
            "key_screen",
            f"screen.key_{s}_{i + 1}",
            (ph(x, "TOP"), ph(y, "TOP", "moved to the leaning face", 0.6)),
            "screen",
            f"Soft key {i + 1}, {s} row",
            on="screen",
            manual_ref="soft keys beside the display",
        )
        a, b = (166.4, 171.7) if s == "left" else (270.3, 275.6)
        w0 = vv(y - 0.5)
        P.print(
            "printed_line",
            None,
            "TOP",
            on="screen",
            uv=[round(a - 149.6, 2), round(w0 - 0.45, 2), round(b - 149.6, 2), round(w0 + 0.45, 2)],
            color="#c9cbcb",
            line_mm=0.9,
        )

# ---- keys on the top -----------------------------------------------------------------------------------------------------
RED = "#ff4a50"


def key(id, name, w, d, h, ow, od, r, refs, extra=(), src="TOP", htol=0.4, **kw):
    P.part(
        id,
        name,
        "button",
        dict(
            w=ph(w, "TOP", "edge to edge on the snapped picture"),
            d=ph(d, "TOP", "edge to edge"),
            h=ph(h, "HERO+SIDE+M01", "lettering matched between the pictures", htol),
        ),
        dims=dict(opening_w=ph(ow), opening_d=ph(od), opening_corner_r=ph(r + 0.5, "TOP", None, 0.3)),
        look=dict(type="button", style="rubber", **kw.pop("look", {})),
        profile=kw.pop("profile", None) or keysol(w, d, h, r),
        material="rubber with a clear core (est)",
        colour="#29292a",
        finish="matt; the top falls off softly toward the front edge",
        light=kw.pop("light", dict(colour=RED, where="lettering", off="light grey lettering #a5a6a6")),
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber key", 0.4)),
        refs=refs,
        detail=["Black gap of 0.7 mm all round.", "Lettering shines red when active, light grey when not."] + list(extra),
        build=["Rounded block, edges softened.", "Lettering level in the top."],
    )


key(
    "key_fx",
    "Effect and loop key",
    17.1,
    10.1,
    1.5,
    18.48,
    11.65,
    0.9,
    [("TOP", "plan"), ("A09", "close up on a real unit"), ("HERO", "height and edges"), ("A13", "from behind")],
)
key(
    "key_small",
    "TOUCH and SCRATCH key",
    17.1,
    9.15,
    1.3,
    18.48,
    10.67,
    0.9,
    [("TOP", "plan"), ("A11", "close up"), ("SIDE", "height")],
)
key(
    "key_play",
    "PLAY/PAUSE key",
    22.6,
    13.7,
    1.3,
    24.0,
    15.3,
    1.0,
    [("TOP", "plan"), ("DECK", "real unit"), ("SIDE", "lit")],
    ["Taller than its neighbours, 1.9 mm more to the rear."],
)
key(
    "key_transport",
    "CUE, SYNC and TAP key",
    22.6,
    11.75,
    1.3,
    24.0,
    13.3,
    1.0,
    [("TOP", "plan"), ("DECK", "real unit"), ("SIDE", "height")],
)
key(
    "key_menu",
    "HOME, BROWSE, PLAYLISTS and SYSTEM key",
    21.8,
    10.2,
    1.5,
    22.9,
    11.6,
    0.9,
    [("A12", "close up on a real unit"), ("TOP", "plan"), ("A10", "from above"), ("M01", "height")],
)
key(
    "key_phones",
    "Headphone cue key",
    13.0,
    9.1,
    1.35,
    14.27,
    10.45,
    0.9,
    [("TOP", "plan"), ("A10", "real unit"), ("SIDE", "height")],
)
key("key_rec", "REC key", 11.4, 7.5, 1.4, 12.74, 8.76, 0.9, [("TOP", "plan"), ("MIX", "real unit"), ("SIDE", "height")])
key(
    "key_bend",
    "PITCH BEND rocker",
    21.0,
    8.3,
    1.6,
    22.46,
    9.7,
    1.0,
    [("TOP", "plan"), ("A09", "real unit"), ("HERO", "height")],
    [
        "One piece for minus and plus with a printed line in the middle; each half rises toward its outer third and dips in the middle."
    ],
    light=None,
    profile=dict(
        kind="solids",
        what="rocker with two soft humps, height from the top face",
        c="photo",
        src="TOP+HERO",
        tol=0.5,
        solids=[
            dict(
                pts=[
                    [-10.5, -2.5],
                    [-10.5, 1.0],
                    [-9.0, 1.45],
                    [-7.0, 1.6],
                    [-4.5, 1.4],
                    [-1.5, 1.05],
                    [0, 1.0],
                    [1.5, 1.05],
                    [4.5, 1.4],
                    [7.0, 1.6],
                    [9.0, 1.45],
                    [10.5, 1.0],
                    [10.5, -2.5],
                ],
                d=8.3,
                within=[dict(box=[21.0, 8.3, 8], r=1.0, at=[0, 0, -3])],
            )
        ],
    ),
)
P.part(
    "key_round",
    "BACK and ENTER key",
    "button",
    dict(dia=ph(11.5, "TOP"), h=ph(1.35, "HERO+SIDE+M01", "lettering matched", 0.4)),
    dims=dict(opening_dia=ph(12.7, "TOP")),
    look=dict(type="button", style="rubber"),
    profile=dict(
        kind="solids",
        what="round key, height from the top face",
        c="photo",
        src="TOP+HERO",
        tol=0.4,
        solids=[dict(rz=[[0, -2.5], [5.75, -2.5], [5.75, 0.85], [5.5, 1.15], [4.9, 1.3], [0, 1.35]])],
    ),
    material="rubber with a clear core (est)",
    colour="#29292a",
    finish="matt",
    light=dict(colour="#d8d8d8", where="lettering", off="light grey"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber key", 0.4)),
    refs=[("TOP", "plan"), ("A10", "real unit"), ("A08", "from above")],
    build=["Turn the outline.", "Lettering level in the top."],
)
L, Rr = "deck_left", "deck_right"
NAMES = dict(
    filter="Effect: filter",
    flange="Effect: flange",
    slice="Effect: slice",
    delay="Effect: delay",
    loop="Loop on",
    div="Halve the loop",
    x="Double the loop",
    reloop="Reloop",
)
CAPT = dict(filter="FILTER", flange="FLANGE", slice="SLICE", delay="DELAY", loop="LOOP", div="÷", x="X", reloop="RELOOP")
for s, q in ((L, "L_"), (Rr, "R_")):
    for k, n in NAMES.items():
        P.put(
            "key_fx",
            f"{s}.{k}",
            T[q + k],
            s,
            n,
            light=RED,
            **({} if k == "div" else {"cap_text": CAPT[k]}),
            **({"group_label": "EFFECTS"} if k in ("filter", "flange", "slice", "delay") else {}),
            manual_ref=CAPT[k],
        )
    P.put(
        "key_small",
        f"{s}.touch",
        T[q + "touch"],
        s,
        "Touch: jog senses the hand",
        cap_text="TOUCH",
        light=RED,
        manual_ref="TOUCH",
    )
    P.put(
        "key_small",
        f"{s}.scratch",
        T[q + "scratch"],
        s,
        "Scratch; hold for fast search",
        cap_text="SCRATCH",
        light=RED,
        label="HOLD",
        manual_ref="SCRATCH",
    )
    P.put("key_play", f"{s}.play", T[q + "play"], s, "Play and pause", light=RED, manual_ref="PLAY/PAUSE")
    for k, n in dict(cue="Cue", sync="Sync", tap="Tap the tempo").items():
        P.put("key_transport", f"{s}.{k}", T[q + k], s, n, cap_text=k.upper(), light=RED, manual_ref=k.upper())
    P.put(
        "key_bend", f"{s}.pitch_bend", T[q + "bend"], s, "Pitch bend, minus and plus", label="PITCH BEND", manual_ref="PITCH BEND"
    )
P.put(
    "key_menu",
    "mixer.home",
    T["M_home"],
    "mixer",
    "Home and waveform view",
    cap_text=["HOME", "WAVEFORM"],
    light=RED,
    manual_ref="HOME/WAVEFORM",
)
for k in ("browse", "playlists", "system"):
    P.put("key_menu", "mixer." + k, T["M_" + k], "mixer", k.capitalize(), cap_text=k.upper(), light=RED, manual_ref=k.upper())
for k in ("back", "enter"):
    P.put(
        "key_round", "mixer." + k, T["M_" + k], "mixer", k.capitalize(), cap_text=k.upper(), light="#d8d8d8", manual_ref=k.upper()
    )
for k, q in (("a", "M_cueA"), ("b", "M_cueB")):
    P.put(
        "key_phones",
        "mixer.cue_" + k,
        T[q],
        "mixer",
        f"Headphones cue, deck {k.upper()}",
        cap_icon="headphones",
        light=RED,
        manual_ref="CUE",
    )
P.put("key_rec", "mixer.rec", T["M_rec"], "mixer", "Record", cap_text="REC", light=RED, manual_ref="REC")

# ---- knobs, wheel, faders ------------------------------------------------------------------------------------------------
KNOB = [
    [6.9, -1.6],
    [7.45, -0.6],
    [7.4, 1.0],
    [7.25, 3.6],
    [6.8, 6.4],
    [6.32, 8.7],
    [6.0, 9.9],
    [5.75, 11.1],
    [5.35, 13.5],
    [5.03, 15.9],
    [4.87, 17.1],
    [4.55, 17.7],
    [3.9, 18.0],
    [3.3, 18.05],
    [3.3, 18.2],
    [0, 18.2],
]
slots = [
    dict(
        box=[0.55, 1.6, 5.2],
        at=[round(5.6 * math.sin(math.radians(a)), 2), round(-5.6 * math.cos(math.radians(a)), 2), 11.4],
        turn=a,
        cut=True,
    )
    for a in range(30, 360, 30)
]
knob = dict(
    kind="solids",
    what="knob turned on a lathe, with slots, white line and white disc; height from the top face",
    c="photo",
    src="TOP+HERO+SIDE",
    tol=0.4,
    solids=[dict(rz=KNOB)]
    + slots
    + [dict(rz=[[0, 17.9], [3.3, 17.9], [3.3, 18.25], [0, 18.25]], colour="#e4e4e2")]
    + [
        dict(
            box=[0.9, 1.0, round(b1 - b0, 2)],
            at=[0, round(-(r0 + r1) / 2 + 0.35, 2), b0],
            axis=[0, round((r0 - r1) / math.hypot(r0 - r1, b1 - b0), 4), round((b1 - b0) / math.hypot(r0 - r1, b1 - b0), 4)],
            colour="#e4e4e2",
        )
        for (r0, b0), (r1, b1) in (((7.3, 2.5), (6.32, 8.7)), ((6.32, 8.7), (5.35, 13.5)), ((5.35, 13.5), (4.85, 17.4)))
    ],
)
for id, nm, det, rng in (
    ("knob", "Rotary knob", [], 300),
    ("knob_front", "Rotary knob on the front", ["The same knob as on the top, 18.7 mm out of the front panel."], 300),
):
    front = id != "knob"
    pr = (
        knob
        if not front
        else dict(
            knob,
            what="the same knob; height from the wall line of the lip, the panel lies 2.9 behind it",
            solids=[
                dict(s_, at=[*(s_.get("at") or [0, 0, 0])[:2], round((s_.get("at") or [0, 0, 0])[2] - 2.4, 2)])
                for s_ in knob["solids"]
            ],
        )
    )
    P.part(
        id,
        nm,
        "knob",
        dict(
            dia=ph(14.9, "TOP", "skirt", 0.4),
            **(
                dict(protrude=ph(15.8, "TOP", "tip 288.1, wall 272.3", 0.5))
                if front
                else dict(h=ph(18.2, "HERO+SIDE+M01", "white disc matched between pictures: 17.5 to 18.4", 0.5))
            ),
        ),
        dims=dict(
            top_dia=ph(9.1, "TOP", "silhouette of the front knobs"),
            disc_dia=ph(6.6, "TOP"),
            pointer_w=ph(0.9, "A10", None, 0.2),
            slot_count=est(11, "about five can be seen on a third of the way round, none at the line", 2),
            **({} if front else dict(opening_dia=ph(15.4, "TOP"))),
        ),
        look=dict(type="knob", style="pointer", cap_color="#e4e4e2", body_color="#0f0f10"),
        profile=pr,
        material="rubber-coated plastic",
        colour="#0f0f10",
        finish="satin to matt black; white disc and white line",
        motion=dict(
            kind="rotate", axis="y" if front else "z", range_deg=ph(300, "TOP", "printed scales: end marks at +-150 degrees", 2)
        ),
        mount="push fit on a shaft (est)",
        detail=[
            "Flared cone: 14.9 mm at the foot, 9.1 mm at the top, slightly hollow sides.",
            "Short slots 5 mm long run round the upper half.",
            "A white disc of 6.6 mm fills the top; a white line runs from it down to the foot.",
            "The foot stands in a round hole 15.4 mm wide.",
        ]
        + det,
        refs=[
            ("A10", "slots, line and disc on a real unit"),
            ("TOP", "plan; the front knobs show the side outline"),
            ("HERO", "front knobs close up"),
            ("RP", "cone from the rear"),
        ],
        build=["Turn the outline.", "Cut the short slots.", "Set in the white disc and the line."],
        unknown=["shaft bore", "exact number of slots"],
    )
SC = dict(ticks=21, r0=7.8, r1=9.2, from_deg=-150, to_deg=150)


def scale(cx, cy, n, wide, src="TOP", r0=7.8, r1=9.2):
    P.print(
        "printed_ticks",
        [round(cx - 9.2, 2), round(cy - 9.2, 2), round(cx + 9.2, 2), round(cy + 9.2, 2)],
        src,
        centre=[round(cx, 2), round(cy, 2)],
        r0=r0,
        r1=r1,
        marks=[[round(-150 + 300 * i / (n - 1), 2), 0.95 if i in wide else 0.55] for i in range(n)],
        color="#d6d8d8",
    )


KN = [
    ("mixer.high_a", 162.9, 95.7, "HIGH"),
    ("mixer.mid_a", 162.9, 123.7, "MID"),
    ("mixer.low_a", 162.95, 151.55, "LOW"),
    ("mixer.high_b", 278.8, 95.75, "HIGH"),
    ("mixer.mid_b", 278.8, 123.7, "MID"),
    ("mixer.low_b", 278.8, 151.55, "LOW"),
]
for i, x, y, t in KN:
    P.put(
        "knob",
        i,
        (ph(x, "TOP", "middle of the printed scale", 0.1), ph(y, "TOP", "middle of the printed scale", 0.1)),
        "mixer",
        f"{t}, deck {i[-1].upper()}",
        label=t,
        manual_ref=t,
    )
    scale(x, y, 21, (0, 5, 10, 15, 20))
for i, x, y, t, n in (
    ("deck_left.time", 69.95, 26.5, "TIME / RATE", 9),
    ("deck_left.freq", 108.35, 26.85, "FREQ / AMOUNT", 21),
    ("deck_right.time", 333.65, 27.0, "TIME / RATE", 9),
    ("deck_right.freq", 371.4, 26.75, "FREQ / AMOUNT", 21),
):
    P.put(
        "knob",
        i,
        (ph(x, "TOP", "middle of the printed scale", 0.15), ph(y, "TOP", "middle of the printed scale", 0.15)),
        i.split(".")[0],
        t,
        label=t,
        group_label="EFFECTS",
        manual_ref=t,
    )
    scale(x, y, n, range(9) if n == 9 else (0, 5, 10, 15, 20))
WH = [[27.4, -1.5], [27.4, 0.8], [26.9, 1.6], [22.6, 8.1], [21.9, 8.5], [0, 8.5]]
flute = []
for i in range(26):
    a = round(-0.6 + i * 360 / 26, 2)
    wd, dp, inr = (1.7, 0.9, 19.7) if i % 2 == 0 else (1.1, 0.55, 20.1)
    sn, cs = math.sin(math.radians(a)), math.cos(math.radians(a))
    flute += [
        dict(
            box=[wd, 3.2, 2],
            r=wd / 2 - 0.01,
            at=[round((inr + 1.6) * sn, 3), round(-(inr + 1.6) * cs, 3), round(8.5 - dp, 2)],
            turn=a,
            cut=True,
        ),
        dict(
            box=[wd, 1.6, 8.6],
            at=[round((26.6 - dp + 0.55) * sn, 3), round(-(26.6 - dp + 0.55) * cs, 3), 1.2],
            axis=[round(-0.551 * sn, 4), round(0.551 * cs, 4), 0.8345],
            turn=a,
            cut=True,
        ),
    ]
P.part(
    "browse_wheel",
    "Large browse wheel, turn and press",
    "encoder",
    dict(dia=ph(54.8, "TOP", "foot"), h=ph(8.5, "HERO+A08+D2+M01", "edge of the flat top: 8.5, 9.0, 8.2, 8.2", 0.5)),
    dims=dict(
        opening_dia=ph(56.0, "TOP"),
        flat_dia=ph(44.4, "TOP"),
        grooves=ph(26, "TOP", "unrolled picture: 13 wide and 13 narrow in turn", 0),
        groove_w=[ph(1.7, "TOP"), ph(1.1, "TOP")],
    ),
    look=dict(type="encoder", style="wheel", body_color="#2b2b2c"),
    profile=dict(
        kind="solids",
        what="wheel with grooves, height from the top face",
        c="photo",
        src="TOP+HERO+A08",
        tol=0.5,
        solids=[dict(rz=WH)] + flute,
    ),
    material="rubber-coated plastic",
    colour="#2b2b2c",
    finish="matt, soft",
    motion=dict(kind="rotate", axis="z", endless=True, press_mm=est(0.8, "manual says it can be pushed", 0.4)),
    detail=[
        "Flat top 44.4 mm wide, then a sloping side down to 54.8 mm.",
        "13 wide and 13 narrow grooves in turn run from the edge of the flat top down the side; their inner ends are round.",
    ],
    refs=[("A08", "grooves on a real unit"), ("HERO", "side"), ("TOP", "plan"), ("DARK", "edge in low light")],
    build=["Turn the outline.", "Cut 26 grooves, 13.85 degrees apart, wide and narrow in turn."],
)
P.put(
    "browse_wheel",
    "mixer.wheel",
    (ph(220.95, "TOP", "opening and flat top agree"), ph(124.7, "TOP")),
    "mixer",
    "Browse wheel, turn and press",
    manual_ref="browse wheel",
)
CAPF, CAPS = [[-9.9, 1.4], [-9.6, 15.9], [9.6, 15.9], [9.9, 1.4]], [
    [-5.6, 1.4],
    [-2.85, 15.3],
    [-2.55, 15.9],
    [2.55, 15.9],
    [2.85, 15.3],
    [5.6, 1.4],
]
capsol = [
    dict(pts=CAPF, d=12, within=[dict(pts=CAPS, d=30, turn=90)]),
    dict(box=[2.4, 0.9, 6.5], at=[0, 0, -5.0]),
    dict(box=[19.2, 1.1, 0.12], at=[0, 0, 15.85], colour="#f0f0f0"),
]
for id, nm in (("fader_cap", "Fader cap, volume and pitch"), ("crossfader_cap", "Crossfader cap")):
    P.part(
        id,
        nm,
        "fader_cap",
        dict(
            cap=dict(
                w=ph(19.8, "TOP+RP", "foot", 0.3),
                d=ph(11.2, "TOP", "foot", 0.4),
                h=ph(15.9, "HERO+SIDE+RP", "white line matched in two pictures 14.9 to 15.9; rear view 15.9", 0.6),
                color="#121213",
                line=True,
                line_color="#f0f0f0",
            )
        ),
        look=dict(type="channel_fader"),
        dims=dict(
            top_w=ph(19.2, "TOP"),
            top_d=ph(5.2, "TOP"),
            line_w=ph(1.1, "TOP", None, 0.15),
            gap_under=ph(1.4, "RP", None, 0.3),
            stem_w=est(2.4, "fits the slot", 0.4),
        ),
        profile=dict(
            kind="solids",
            what="cap seen from the front and from its end, stem and white line; height from the top face",
            c="photo",
            src="TOP+HERO+SIDE+RP",
            tol=0.5,
            solids=capsol,
        ),
        material="plastic",
        colour="#121213",
        finish="satin black, white inlaid line",
        motion=dict(
            kind="slide",
            travel_mm=(
                ph(44.9, "TOP", "scale of 13 marks")
                if id == "crossfader_cap"
                else ph(44.6, "TOP+A08", "volume; 60.0 on the pitch fader", 0.5)
            ),
        ),
        same_as=None if id == "fader_cap" else "fader_cap",
        detail=[
            "Tall wedge with a flat top 5.2 mm wide; front and rear sides fall away evenly to 11.2 mm at the foot.",
            "The white line lies in the middle of the top over its whole length.",
            "The small end faces have a faint upright ridge in the middle.",
            "All five faders carry the same cap.",
        ],
        refs=[
            ("HERO", "crossfader cap from its end"),
            ("TOP", "plan"),
            ("A08", "real unit"),
            ("D5", "real unit from the front"),
            ("RP", "pitch cap from the rear"),
        ],
        build=["Body that the front and the end outline share.", "Set in the white line.", "Stem down into the slot."],
    )
for c, x, y, x0, x1 in (("a", T["volA_slot"].x, 182.5, 160.5, 176.7), ("b", T["volB_slot"].x, 182.6, 265.2, 281.4)):
    P.put(
        "fader_cap",
        f"mixer.volume_{c}",
        (x, ph(y, "TOP", "shown at MAX", 0.4)),
        "mixer",
        f"Volume, deck {c.upper()}",
        label="VOLUME",
        slot=dict(x=x, y0=ph(178.9, "A08", None, 0.4), y1=ph(231.2), w=ph(3.0)),
        manual_ref="VOLUME",
    )
    fx = float(x)
    P.print(
        "printed_lines",
        [x0, 182.9, x1, 227.9],
        "TOP+A08",
        points=[
            p
            for i in range(13)
            for p in (
                [x0, round(183.06 + 3.72 * i, 2), round(fx - 1.85, 2), round(183.06 + 3.72 * i, 2)],
                [round(fx + 1.75, 2), round(183.06 + 3.72 * i, 2), x1, round(183.06 + 3.72 * i, 2)],
            )
        ],
        line_mm=0.4,
        color="#c9cbcb",
    )
for s, q, y, t0 in ((L, "pitchL_slot", 51.4, 21.6), (Rr, "pitchR_slot", 51.6, 22.1)):
    x = float(T[q].x) + (0.25 if s == L else 0.1)
    P.put(
        "fader_cap",
        f"{s}.pitch",
        (ph(x, "TOP"), ph(y, "TOP", "shown in the middle", 0.4)),
        s,
        "Pitch",
        label="PITCH",
        slot=dict(x=ph(x), y0=ph(18.2 if s == L else 18.6), y1=ph(85.6 if s == L else 86.0), w=ph(3.2)),
        manual_ref="PITCH",
    )
    P.print(
        "printed_lines",
        [x - 8.3, t0 - 0.2, x + 8.1, t0 + 60.2],
        "TOP",
        points=[
            p
            for i in range(21)
            for p in (
                [round(x - 8.25, 2), round(t0 + 3 * i, 2), round(x - 1.9, 2), round(t0 + 3 * i, 2)],
                [round(x + 1.9, 2), round(t0 + 3 * i, 2), round(x + 8.0, 2), round(t0 + 3 * i, 2)],
            )
        ],
        line_mm=0.3,
        color="#c9cbcb",
    )
    P.print("printed_line", [round(x - 0.95, 2), t0 - 5.75, round(x + 0.95, 2), t0 - 5.25], "TOP", color="#d6d8d8", what="minus")
    P.print(
        "printed_lines",
        [round(x - 1.35, 2), t0 + 65.1, round(x + 1.35, 2), t0 + 67.7],
        "TOP",
        points=[[round(x - 1.35, 2), t0 + 66.4, round(x + 1.35, 2), t0 + 66.4], [x, t0 + 65.1, x, t0 + 67.7]],
        line_mm=0.7,
        color="#d6d8d8",
        what="plus",
    )
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (ph(219.6, "TOP", "shown a little left of the middle 221.0", 0.3), ph(255.4)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=ph(255.4), x0=ph(194.7), x1=ph(247.2), w=ph(3.0)),
    manual_ref="Crossfader",
)
P.print(
    "printed_lines",
    [198.5, 247.3, 243.8, 263.5],
    "TOP",
    points=[
        p
        for i in range(13)
        if i != 6
        for p in (
            [round(198.7 + 3.74 * i, 2), 247.3, round(198.7 + 3.74 * i, 2), 253.5],
            [round(198.7 + 3.74 * i, 2), 257.2, round(198.7 + 3.74 * i, 2), 263.5],
        )
    ],
    line_mm=0.4,
    color="#c9cbcb",
)
P.print(
    "printed_lines",
    [220.6, 243.4, 221.7, 267.4],
    "TOP",
    points=[[221.1, 243.4, 221.1, 253.5], [221.1, 257.2, 221.1, 267.4]],
    line_mm=1.0,
    color="#d6d8d8",
)

# lettering on the keys: the word boxes found on the flat TOP picture, moved from the measured key to its twin on the other deck
OFFC = "#a5a6a6"  # not lit; RED when lit


def cap(t, box, k, ref, on):
    dx, dy = float(T[k].x) - float(T[ref].x), float(T[k].y) - float(T[ref].y)
    P.text(
        t,
        [round(box[0] + dx, 2), round(box[1] + dy, 2), round(box[2] + dx, 2), round(box[3] + dy, 2)],
        "TOP",
        color=OFFC,
        on=on,
        what="lettering in the key, lit red",
    )


def shape(what, L, ref, k, on, src="TOP+A08"):
    dx, dy = (float(T[k].x) - float(T[ref].x), float(T[k].y) - float(T[ref].y)) if ref else k
    L = [[[round(x + dx, 2), round(y + dy, 2)] for x, y in q] for q in L]
    xs, ys = [p[0] for q in L for p in q], [p[1] for q in L for p in q]
    P.print("printed_icon", [min(xs), min(ys), max(xs), max(ys)], src, icon=what, outlines=L, color=OFFC, on=on)


disc = lambda x, y, r: [[x + r * math.cos(i * math.pi / 8), y + r * math.sin(i * math.pi / 8)] for i in range(16)]
bar = lambda x0, y0, x1, y1, c=0.25: [
    [x0 + c, y0],
    [x1 - c, y0],
    [x1, y0 + c],
    [x1, y1 - c],
    [x1 - c, y1],
    [x0 + c, y1],
    [x0, y1 - c],
    [x0, y0 + c],
]
PLAY = [
    [
        [32.0, 243.6],
        [32.2, 243.25],
        [32.7, 243.25],
        [36.5, 245.55],
        [36.7, 245.85],
        [36.5, 246.2],
        [32.7, 248.45],
        [32.2, 248.45],
        [32.0, 248.1],
    ],
    bar(37.8, 243.3, 39.6, 248.7),
    bar(40.45, 243.3, 42.25, 248.7),
]
DIV = [bar(77.6, 73.85, 80.4, 74.4, 0.1), disc(79.07, 73.2, 0.45), disc(79.07, 75.1, 0.45)]
PHONES = [
    [[188.5 - 2.2 * math.cos(math.radians(a)), 169.6 - 2.2 * math.sin(math.radians(a))] for a in range(0, 181, 12)]
    + [[188.5 + 1.3 * math.cos(math.radians(a)), 169.6 - 1.3 * math.sin(math.radians(a))] for a in range(0, 181, 12)],
    bar(186.05, 169.3, 187.55, 171.5, 0.3),
    bar(189.6, 169.3, 191.05, 171.5, 0.3),
]
for s, q in ((L, "L_"), (Rr, "R_")):
    for k in ("filter", "flange", "slice", "delay", "loop", "reloop"):
        cap(k.upper(), TX[k.upper() + "|kL"], q + k, "L_" + k, f"{s}.{k}")
    for k in ("cue", "sync", "tap", "touch", "scratch"):
        cap(k.upper(), TX[k.upper() + "|kL"], q + k, "L_" + k, f"{s}.{k}")
    cap("X", [99.2, 73.0, 100.8, 75.7], q + "x", "L_x", f"{s}.x")
    shape("division sign", DIV, "L_div", q + "div", f"{s}.div")
    shape("play and pause: triangle and two bars", PLAY, "L_play", q + "play", f"{s}.play")
for t in ("HOME", "WAVEFORM"):
    cap(t, TX[t + "|kM"], "M_home", "M_home", "mixer.home")
P.print("printed_line", [174.9, 74.05, 190.3, 74.4], "TOP+A08", color=OFFC, on="mixer.home", what="line between the two words")
for k in ("browse", "playlists", "system", "enter", "rec"):
    cap(k.upper(), TX[k.upper() + "|kM"], "M_" + k, "M_" + k, "mixer." + k)
cap("BACK", [184.45, 98.45, 192.2, 101.0], "M_back", "M_back", "mixer.back")
shape("headphones", PHONES, None, (0.05, 0), "mixer.cue_a")
shape("headphones", PHONES, None, (64.7, 0), "mixer.cue_b")

# ---- jog -----------------------------------------------------------------------------------------------------------------
dots = [
    dict(r=r, count=88, dia=1.6, top_dia=0.9, z=round(8.5 - (r - 52.4) * 0.43, 2), lean_deg=23, rise=0.45, first_deg=fd)
    for r, fd in ((52.75, 0), (54.2, 2.045), (55.65, 0), (57.1, 2.045), (58.55, 0))
]
P.part(
    "jog_ring",
    "Jog wheel: rim with raised dots",
    "jog",
    dict(
        dia=ph(122.6, "TOP+HERO", "upright side, gap of 0.7 to the hole", 0.5),
        h=ph(8.8, "HERO+A08+SIDE+M01", "edge of the plate 8.5 to 8.8; front view 8.7", 0.4),
    ),
    dims=dict(
        opening_dia=ph(124.0, "TOP"),
        plate_dia=ph(94.6, "TOP"),
        dot_rows=5,
        dots_per_row=ph(88, "TOP", "counted by its period on the unrolled picture of both jogs", 0),
        upright_side_h=ph(4.8, "HERO+SIDE+M01", "edge of side and slope: 4.5 to 6.1", 0.7),
    ),
    look=dict(type="jog_wheel", style="dotted rim", body_color="#2e2e2f", dot_color="#363637"),
    profile=dict(
        kind="solids",
        what="wheel turned on a lathe with five rows of dots, height from the top face",
        c="photo",
        src="TOP+HERO+M19",
        tol=0.5,
        solids=[
            dict(
                rz=[
                    [61.0, -4],
                    [61.3, 4.4],
                    [60.8, 5.0],
                    [52.0, 8.6],
                    [51.2, 8.8],
                    [49.6, 8.8],
                    [49.4, 8.6],
                    [49.2, 8.6],
                    [49.0, 8.8],
                    [47.8, 8.8],
                    [47.5, 8.5],
                    [47.5, 7.4],
                    [0, 7.4],
                    [0, -4],
                ]
            )
        ],
        dots=dots,
    ),
    material="ABS plastic",
    colour="#2e2e2f",
    finish="matt; upright side darker and smooth",
    motion=dict(kind="rotate", axis="z", endless=True),
    detail=[
        "Upright side 4.8 mm high, then a slope of about 22 degrees with five rows of raised dots, 88 in each row, every second row moved by half a step.",
        "Above the slope a flat ring 3.7 mm wide with one fine groove.",
        "A fine dark line parts it from the touch plate.",
    ],
    refs=[
        ("A08", "dots and side on a real unit"),
        ("TOP", "plan"),
        ("SIDE", "edge"),
        ("DARK", "dots in low light"),
        ("M19", "side outline"),
    ],
    build=["Turn the outline.", "Set the dots on the slope.", "Cut the fine groove."],
    unknown=["how it runs inside"],
)
P.part(
    "jog_plate",
    "Touch plate of the jog",
    "jog",
    dict(dia=ph(94.6, "TOP"), h=ph(1.2, "HERO+A08", "level with the ring", 0.3)),
    look=dict(type="jog_wheel", style="plate"),
    profile=dict(
        kind="revolve",
        rz=[[47.3, 0], [47.3, 0.9], [47.0, 1.2], [0, 1.2]],
        c="photo",
        src="TOP+HERO",
        tol=0.3,
        base="bed in the wheel",
    ),
    material="painted metal or plastic (not known)",
    colour="#444445",
    finish="coarse leather-like grain, satin",
    light=None,
    detail=["Flat, no print, no display.", "Senses the hand."],
    refs=[("DECK", "real unit"), ("TOP", "grain"), ("A09", "close up")],
    build=["Flat disc with a small edge round."],
    unknown=["material"],
)
for s, x in ((L, 76.95), (Rr, 364.6)):
    P.put(
        "jog_ring",
        f"{s}.jog",
        (ph(x, "TOP", "hole and plate agree to 0.1", 0.15), ph(169.35, "TOP", None, 0.15)),
        s,
        "Jog wheel",
        manual_ref="Jog wheel",
    )
    P.place("jog_plate", f"{s}.jog_plate", ph(x), ph(169.35), h_ + 7.4, parent=f"{s}.jog")


# ---- lamps ---------------------------------------------------------------------------------------------------------------
def led(id, name, w, d, refs, colour="#3b3c3a", lit="#c8f000"):
    P.part(
        id,
        name,
        "led",
        dict(w=ph(w, "TOP", None, 0.3), d=ph(d, "TOP", None, 0.3), h=est(0.2, "looks almost level with the face", 0.2)),
        look=dict(type="led", style="oval"),
        dims=dict(
            opening_w=ph(w + 0.1, "TOP", None, 0.3),
            opening_d=ph(d + 0.1, "TOP", None, 0.3),
            opening_corner_r=round(min(w, d) / 2, 2),
        ),
        profile=dict(
            kind="solids",
            c="photo",
            src="TOP+A10",
            tol=0.3,
            base="top face",
            solids=[dict(box=[w, d, 2.0], r=round(min(w, d) / 2 - 0.02, 2), bevel=0.25, at=[0, 0, -1.8], colour=colour)],
        ),
        material="clear light guide",
        colour=colour,
        light=dict(
            colour=lit,
            where="whole face",
            off="dark glassy grey, as dark as the face, with a lighter glint on its rim (A08, A10, A889)",
        ),
        refs=refs,
        build=["Oval light guide, level with the face."],
    )


LR = [("TOP", "lit"), ("A10", "on a real unit"), ("LIT", "in the dark")]
led("led_level", "Level light, upright oval", 2.4, 3.3, LR)
led(
    "led_status",
    "Status light, flat oval",
    3.5,
    2.3,
    [("TOP", "KEYLOCK off, AUTO lit"), ("HERO", "beside KEYLOCK and MIC IN"), ("A09", "real unit")],
    lit="#ff9a1e",
)
GREEN, AMB, RD = "#b9f000", "#ffc400", "#ff3a1e"
for c, x in (("l", 207.1), ("r", 235.2)):
    for i in range(7):
        P.put(
            "led_level",
            f"mixer.level_{c}{7 - i}",
            (ph(x), ph(round(184.8 + 6.385 * i, 2))),
            "mixer",
            f'Master level {"left" if c == "l" else "right"}, light {7 - i}',
            light=(RD, AMB, AMB, GREEN, GREEN, GREEN, GREEN)[i],
            manual_ref="MASTER OUTPUT level",
        )
for c, x in (("a", 188.6), ("b", 253.4)):
    P.put(
        "led_level",
        f"mixer.{c}_level",
        (ph(x), ph(223.0)),
        "mixer",
        f"{c.upper()} level",
        label=f"{c.upper()} LEVEL",
        light="#ffd400",
        manual_ref="LEVEL",
        note="yellow on the studio picture, red on a used unit (A10): it changes with the level",
    )
for c, x in (("a", 180.45), ("b", 261.35)):
    P.put(
        "led_level",
        f"mixer.auto_dj_{c}",
        (ph(x), ph(255.45)),
        "mixer",
        f"Auto DJ light {c.upper()}",
        label="AUTO DJ",
        light=GREEN,
        manual_ref="AUTO DJ",
    )
for i, x, y, s, n, t in (
    ("keylock_light", 34.2, 12.4, L, "Keylock light", "KEYLOCK"),
    ("auto_light", 34.2, 51.8, L, "Auto pitch light", "AUTO"),
    ("keylock_light", 407.3, 12.7, Rr, "Keylock light", "KEYLOCK"),
    ("auto_light", 407.3, 52.0, Rr, "Auto pitch light", "AUTO"),
    ("mic_light", 22.0, 263.2, L, "Microphone light", "MIC IN"),
):
    P.put("led_status", f"{s}.{i}", (ph(x), ph(y)), s, n, label=t, light="#ff9a1e" if t == "AUTO" else RED, manual_ref=t)

# ---- USB flap ------------------------------------------------------------------------------------------------------------
P.part(
    "usb_flap",
    "Rubber flap over the upper USB socket",
    "lens",
    dict(
        w=ph(20.4, "TOP"),
        d=ph(19.0, "TOP", "rear edge to its front line"),
        h=ph(0.2, "D4", "lies almost level with the deck", 0.3),
    ),
    look=dict(type="button", style="rubber flap"),
    dims=dict(
        opening_w=ph(20.9, "TOP"),
        opening_d=ph(17.7, "TOP"),
        opening_corner_r=ph(1.6, "TOP", None, 0.4),
        flap_h=est(1.8, "rubber", 0.6),
    ),
    profile=dict(
        kind="solids",
        what="flap, height from the top face",
        c="photo",
        src="TOP+D4",
        tol=0.4,
        solids=[
            dict(inset=[[0, -1.8], [0, 0], [0.2, 0.2]], w=20.4, d=17.2, r=1.4),
            dict(box=[20.4, 5.0, 1.6], at=[0, -8.6, -2.6], axis=[0, -0.5, 0.866]),
            dict(box=[11.5, 0.5, 0.4], at=[0, 0.4, 0.05], cut=True),
            dict(cyl=[2.2, 0.4], at=[-5.8, 0.4, 0.05], cut=True),
            dict(box=[5, 0.5, 0.4], at=[-2.4, -1.2, 0.05], turn=-40, cut=True),
            dict(box=[5, 0.5, 0.4], at=[1.6, 1.8, 0.05], turn=40, cut=True),
        ],
    ),
    material="soft rubber",
    colour="#303031",
    finish="matt, a plain fork-shaped USB sign is pressed into it",
    motion=dict(kind="hinge", axis="x", range_deg=est(180, "pulls out and folds away", 40)),
    detail=[
        "Runs over the rear bevel down to the edge.",
        "Under it a USB type A socket points straight up; on the used unit the flap is missing and the socket is open.",
    ],
    refs=[("D4", "close up on a real unit"), ("TOP", "plan"), ("A11", "socket without the flap"), ("RP", "rear edge")],
    build=["Thin rounded rubber plate with a bent rear lip.", "Press in the USB sign as simple lines."],
)
P.put(
    "usb_flap",
    "deck_right.usb_flap",
    (ph(309.6, "TOP"), ph(10.4)),
    Rr,
    "USB socket under a rubber flap",
    manual_ref="USB port, top",
)
P.part(
    "usb_a_top",
    "USB type A socket pointing up",
    "socket",
    dict(
        w=est(14.5, "usual shell of an upright socket", 0.5),
        d=est(7.0, "usual shell", 0.5),
        h=est(1.0, "hidden under the flap", 0.5),
    ),
    look=dict(type="socket", style="usb_a"),
    profile=dict(
        kind="solids",
        c="est",
        src="A11",
        tol=0.6,
        solids=[
            dict(box=[14.5, 7.0, 1.0]),
            dict(box=[12.5, 5.1, 2], at=[0, 0, 0.1], cut=True),
            dict(box=[11.2, 1.9, 0.8], at=[0, -1.0, 0.1], colour="#e8e8e8"),
        ],
    ),
    material="steel shell, white tongue",
    colour="#b9b9bb",
    finish="plated",
    standard="USB type A",
    refs=[("A11", "open socket on a real unit"), ("A13", "from behind")],
    build=["Shell with tongue, 3 mm under the top face."],
)
P.place(
    "usb_a_top",
    "deck_right.usb_socket",
    est(309.6, "middle of the flap; seen in A11", 1.0),
    est(10.8, "middle of the opening; seen in A11", 1.0),
    h_ - 4.5,
    parent="body",
)

# ---- rear and front sockets (their panels lie behind the wall line: 7.6 mm at the rear, 2.9 mm in front) -----------------
r_ = lambda x, z, src="M19+RP", tol=0.4: (
    ph(x, src, "laid flat with the solved camera", tol),
    ph(z, src, "laid flat with the solved camera", tol),
)


def socket(
    id, name, size, dims, solids, refs, style, colour, finish, build, det=(), material="plastic and metal", src="M19+RP", **kw
):
    P.part(
        id,
        name,
        kw.pop("kind", "socket"),
        size,
        look=dict(type=kw.pop("type", "socket"), style=style),
        dims=dims,
        profile=dict(
            kind="solids",
            what="height out of the wall line of the lip; the panel lies behind it",
            c="photo",
            src=src,
            tol=0.6,
            solids=solids,
        ),
        material=material,
        colour=colour,
        finish=finish,
        refs=refs,
        build=build,
        detail=list(det),
        **kw,
    )


hexa = lambda s: [
    [
        round(s / math.sqrt(3) * math.cos(math.radians(60 * i + 30)), 2),
        round(s / math.sqrt(3) * math.sin(math.radians(60 * i + 30)), 2),
    ]
    for i in range(6)
]


def jack(b, out):
    return [
        dict(xy=hexa(15.2), h=2.4, at=[0, 0, b]),
        dict(cyl=[17.0, 0.8], at=[0, 0, b]),
        dict(cyl=[11.0, out - b], at=[0, 0, b], bevel=0.4),
        dict(cyl=[8.8, 0.5], at=[0, 0, out - 0.4], colour="#3a3a3b"),
        dict(cyl=[6.6, 20], at=[0, 0, b + 0.3], cut=True),
    ]


for id, nm, b, out, face in (
    ("jack_rear", "6.35 mm socket with hexagon nut, rear", -7.6, -3.4, "RP"),
    ("jack_front", "6.35 mm socket with hexagon nut, front", -2.9, 3.3, "HERO"),
):
    socket(
        id,
        nm,
        dict(
            dia=ph(17.0, "M19+RP", "nut over its corners 16.8 to 17.3", 0.4),
            protrude=ph(
                out,
                "TOP" if out > 0 else "REARA",
                "end of the bush, from the wall line" + ("" if out > 0 else "; it stays inside the recess"),
                0.6,
            ),
        ),
        dict(
            nut_across_flats=ph(15.2, face, None, 0.6),
            bush_dia=ph(11.0, face, None, 0.4),
            hole_dia=est(6.6, "standard plug", 0.15),
        ),
        jack(b, out),
        [
            ("HERO", "nut and bush at the front"),
            ("REARA", "the two at the rear"),
            ("M19", "straight views"),
            ("CONN", "real unit"),
        ],
        "jack_6_35",
        "#17171a",
        "black nut, dark bush",
        ["Washer, hexagon nut, bush, hole."],
        ["Black plastic hexagon nut on a thin washer; the bush ends a little before the nut."],
        material="black plastic nut, metal inside",
        standard="jack-6.35-panel",
    )
socket(
    "jack_mini",
    "3.5 mm headphone socket",
    dict(dia=ph(6.3, "M19", None, 0.3), protrude=est(-2.0, "ring just before the panel", 0.5)),
    dict(hole_dia=est(3.6, "standard plug", 0.1)),
    [dict(cyl=[6.3, 0.9], at=[0, 0, -2.9], colour="#c9c9cb", metal=True), dict(cyl=[3.6, 8], at=[0, 0, -4], cut=True)],
    [("M19", "front render"), ("SIDE", "front right corner"), ("FP", "front")],
    "jack_3_5",
    "#c9c9cb",
    "bright metal ring",
    ["Ring with a hole."],
    material="nickel ring",
    standard="jack-3.5-panel",
)
socket(
    "rca",
    "RCA socket",
    dict(dia=ph(8.3, "M19+RP"), protrude=est(1.4, "usual length 9 mm from a panel 7.6 mm deep; seen at an angle in REARA", 1.0)),
    dict(ring_dia=ph(8.3, "M19"), pin_hole_dia=ph(2.6, "M19", None, 0.4)),
    [
        dict(cyl=[8.3, 9.0], at=[0, 0, -7.6], bevel=0.4),
        dict(cyl=[3.2, 12], at=[0, 0, -6], cut=True),
        dict(cyl=[10.2, 0.8], at=[0, 0, -7.6], colour="#8f8f92", metal=True),
    ],
    [("REARA", "red and white socket"), ("RP", "straight"), ("CONN", "with plugs")],
    "rca_white",
    "#e6e6e6",
    "coloured plastic: red right, white left",
    ["Round body with a pin hole.", "Right one red, left one white."],
    ["The left one is white, the right one red (#c0202c)."],
    material="coloured plastic on metal",
    standard="rca-panel-jack",
)
socket(
    "usb_b",
    "USB type B socket",
    dict(w=ph(11.8, "M19+RP"), hgt=ph(9.6, "M19+RP", None, 0.5), protrude=est(-7.0, "level with the panel", 0.5)),
    dict(shell_w=ph(11.8, "M19"), hole_w=ph(8.6, "M19", None, 0.5)),
    [
        dict(box=[11.8, 10.6, 0.6], at=[0, 0, -7.6], colour="#dcdcdc"),
        dict(xy=[[-4.2, 3.9], [-4.2, -2.4], [-2.6, -3.9], [2.6, -3.9], [4.2, -2.4], [4.2, 3.9]], h=4, at=[0, 0, -8.0], cut=True),
        dict(box=[5.4, 3.2, 1.0], at=[0, 0, -8.2], colour="#2a2a2b"),
    ],
    [("M19", "straight"), ("RP", "photo"), ("REARA", "angle")],
    "usb_b",
    "#dcdcdc",
    "white frame, dark tongue",
    ["White frame with the two cut corners inside."],
    material="white plastic, steel",
    standard="usb-b-receptacle",
)
socket(
    "usb_a",
    "USB type A socket, rear",
    dict(w=ph(13.0, "M19+RP"), hgt=ph(5.8, "M19+RP"), protrude=est(-7.0, "level with the panel", 0.5)),
    dict(shell_w=ph(13.0, "M19"), shell_h=ph(5.8, "M19")),
    [
        dict(box=[13.2, 5.8, 0.7], at=[0, 0, -7.6], colour="#b9b9bb", metal=True),
        dict(box=[12.4, 5.0, 4], at=[0, 0, -8.4], cut=True),
        dict(box=[11.2, 1.8, 1.2], at=[0, -0.9, -8.4], colour="#e6e6e6"),
    ],
    [("M19", "straight"), ("RP", "photo"), ("REARA", "angle")],
    "usb_a",
    "#b9b9bb",
    "plated",
    ["Steel frame with a white tongue."],
    material="steel shell",
    standard="USB type A",
)
socket(
    "dc_jack",
    "DC socket 12 V",
    dict(w=ph(9.0, "M19+RP"), hgt=ph(11.2, "M19+RP"), protrude=est(-6.8, "a little before the panel", 0.6)),
    dict(hole_dia=ph(5.8, "RP", None, 0.5), pin_dia=est(2.0, "usual plug", 0.2)),
    [
        dict(box=[9.0, 11.2, 0.8], at=[0, 0, -7.6]),
        dict(cyl=[5.8, 6], at=[0, 0.5, -8.6], cut=True),
        dict(cyl=[2.0, 1.6], at=[0, 0.5, -8.6], colour="#c8c8ca", metal=True),
    ],
    [("REARA", "square black socket"), ("RP", "photo"), ("A13", "with its plug")],
    "dc",
    "#121213",
    "black plastic",
    ["Square body with a round hole and a pin."],
    material="black plastic",
)
socket(
    "cable_clamp",
    "Clamp for the power cable with its screw",
    dict(w=ph(9.2, "M19+RP"), hgt=ph(18.8, "M19+RP"), protrude=ph(-1.1, "REARA+A13", "front face just behind the lip", 0.8)),
    dict(screw_dia=ph(4.8, "RP", None, 0.4), screw_below_middle=ph(0.2, "M19", None, 0.4)),
    [
        dict(box=[9.2, 18.8, 6.0], r=4.55, at=[0, 0, -7.1], bevel=0.8),
        dict(cyl=[5.6, 3], at=[0, 0.2, -2.3], cut=True),
        dict(cyl=[4.8, 1.0], at=[0, 0.2, -2.3], colour="#3a3a3b", metal=True),
        dict(box=[3.2, 0.8, 2], at=[0, 0.2, -1.7], cut=True),
        dict(box=[0.8, 3.2, 2], at=[0, 0.2, -1.7], cut=True),
    ],
    [("A13", "real unit"), ("REARA", "angle"), ("RP", "straight"), ("M10", "security clamp in words")],
    "clamp",
    "#1d1d1e",
    "black plastic, dark screw",
    ["Oval block with a sunk Phillips screw."],
    ["The screw is loosened, the cable laid under the clamp and the screw tightened again."],
    material="black plastic",
    kind="terminal",
    type="terminal",
)
socket(
    "power_key",
    "POWER key",
    dict(w=ph(10.4, "M19+RP"), hgt=ph(5.0, "M19+RP"), protrude=est(-5.6, "stands about 2 mm before the panel", 0.8)),
    dict(opening_w=ph(11.2, "M19"), opening_h=ph(5.4, "M19")),
    [dict(box=[10.4, 5.0, 3.5], r=0.4, at=[0, 0, -9.1], bevel=0.4)],
    [("M19", "straight"), ("RP", "photo"), ("A13", "in the shadow of the lip")],
    "power",
    "#242425",
    "satin black",
    ["Small oblong key in an opening right under the lip."],
    material="plastic",
    kind="switch",
    type="switch",
    motion=dict(kind="press", axis="y", travel_mm=est(1.5, "latching switch", 0.6)),
)
socket(
    "kensington",
    "Security slot",
    dict(w=ph(7.2, "M19+RP"), hgt=ph(3.0, "M19+RP"), protrude=est(-7.5, "slot in the panel", 0.3)),
    dict(depth=est(4, "usual depth of the standard slot", 1.5)),
    [dict(box=[7.4, 3.2, 0.1], r=1.0, at=[0, 0, -7.6], colour="#050505")],
    [("M19", "straight"), ("RP", "photo")],
    "kensington",
    "#050505",
    "dark opening",
    ["Rounded slot cut into the panel."],
    material="opening in the panel",
    standard="kensington-slot",
)
P.put("kensington", "rear.lock", r_(31.7, 25.3), "rear", "Security slot", face="rear", manual_ref="Kensington lock")
P.put(
    "jack_rear",
    "rear.master_jack_l",
    r_(129.8, 26.4),
    "rear",
    "Master out, 6.35 mm, left",
    face="rear",
    label="L",
    manual_ref="MASTER OUTPUT",
)
P.put(
    "jack_rear",
    "rear.master_jack_r",
    r_(149.8, 26.4),
    "rear",
    "Master out, 6.35 mm, right",
    face="rear",
    label="R",
    manual_ref="MASTER OUTPUT",
)
P.put(
    "rca",
    "rear.master_rca_l",
    r_(170.9, 25.3),
    "rear",
    "Master out, RCA, left",
    face="rear",
    label="L",
    style="rca_white",
    manual_ref="MASTER OUTPUT",
)
P.put(
    "rca",
    "rear.master_rca_r",
    r_(190.9, 25.3),
    "rear",
    "Master out, RCA, right",
    face="rear",
    label="R",
    style="rca_red",
    photo_color="#c0202c",
    manual_ref="MASTER OUTPUT",
)
P.put("usb_a", "rear.usb_a", r_(271.5, 29.2), "rear", "USB type A for a disk or stick", face="rear", manual_ref="USB port")
P.put("usb_b", "rear.usb_b", r_(288.7, 27.3), "rear", "USB type B to a computer", face="rear", manual_ref="USB to computer")
P.put(
    "dc_jack", "rear.dc", r_(325.6, 27.9), "rear", "Power 12 V", face="rear", label="12V", sublabel="2.0A", manual_ref="DC input"
)
P.put("cable_clamp", "rear.clamp", r_(369.0, 25.1), "rear", "Clamp for the power cable", face="rear", manual_ref="security clamp")
P.put("power_key", "rear.power", r_(411.5, 35.3), "rear", "Power", face="rear", label="POWER", manual_ref="POWER")
P.put("jack_front", "front.mic", r_(29.4, 21.9), "front", "Microphone in", face="front", manual_ref="MIC IN")
P.put("jack_front", "front.phones", r_(412.6, 21.9), "front", "Headphones, 6.35 mm", face="front", manual_ref="HEADPHONES")
P.put("jack_mini", "front.phones_mini", r_(395.3, 17.9), "front", "Headphones, 3.5 mm", face="front", manual_ref="HEADPHONES")
for i, x, n in (
    ("mic_volume", 74.0, "Microphone volume"),
    ("master_volume", 109.0, "Master volume"),
    ("phones_mix", 333.0, "Headphones mix: cue to master"),
    ("phones_volume", 368.0, "Headphones volume"),
):
    P.put("knob_front", "front." + i, r_(x, 25.0, "M19+TOP", 0.3), "front", n, face="front", manual_ref=n.upper())
P.part(
    "block_screw",
    "Screw in the underside of the screen block",
    "screw",
    dict(dia=ph(5.0, "RP", None, 0.8), h=est(1.6, "usual pan head", 0.4)),
    profile=dict(
        kind="solids",
        c="est",
        src="RP",
        tol=0.6,
        solids=[
            dict(cyl=[5.0, 1.6], bevel=0.5),
            dict(box=[3.0, 0.7, 1], at=[0, 0, 0.9], cut=True),
            dict(box=[0.7, 3.0, 1], at=[0, 0, 0.9], cut=True),
        ],
    ),
    material="steel",
    colour="#222223",
    finish="black",
    refs=[("RP", "two under the block"), ("M19", "two ovals"), ("REARA", "left one")],
    build=["Pan head with a cross."],
)
for i, x in (("a", 180.2), ("b", 262.0)):
    P.place(
        "block_screw",
        "screen.screw_" + i,
        ph(x, "M19+RP", None, 0.6),
        est(-4.6, "in the middle of the overhang", 1.5),
        44.6,
        axis=(0, -0.17365, -0.98481),
        parent="screen.block",
    )

# ---- printing ------------------------------------------------------------------------------------------------------------
WHITE, SOFT = "#d6d8d8", "#c9cbcb"
FXR = [
    [330, 9.6],
    [391, 9.4],
    [395, 10.6],
    [397, 13.5],
    [397.9, 58],
    [396.6, 61.8],
    [393, 63.6],
    [314, 63.8],
    [309.3, 61.8],
    [307.4, 57.5],
    [307.8, 49],
    [310, 41],
    [321, 14.5],
    [325, 10.6],
]
JOGR = [
    [309.5, 194],
    [299.5, 212],
    [297.6, 220],
    [297.6, 227],
    [299.2, 230.2],
    [302.5, 231.3],
    [427, 231.3],
    [430, 230],
    [430.7, 226.5],
    [430.8, 216],
    [428.5, 209],
    [421.5, 196],
]
mir = lambda P_, c=442.0: [[round(c - a, 2), b] for a, b in P_]
box = lambda P_: [min(a for a, b in P_), min(b for a, b in P_), max(a for a, b in P_), max(b for a, b in P_)]
rr = lambda x0, y0, x1, y1, r: [
    [x0 + r, y0],
    [x1 - r, y0],
    [x1, y0 + r],
    [x1, y1 - r],
    [x1 - r, y1],
    [x0 + r, y1],
    [x0, y1 - r],
    [x0, y0 + r],
]
for nm, O, col in (
    ("effect field right", FXR, "#2c2c2d"),
    ("effect field left", mir(FXR), "#2c2c2d"),
    ("jog field right", JOGR, "#303031"),
    ("jog field left", mir(JOGR, 441.9), "#303031"),
    ("pitch strip left", rr(10.9, 9.4, 31.5, 94.2, 1.8), "#484849"),
    ("pitch strip right", rr(409.9, 9.6, 430.5, 94.3, 1.8), "#484849"),
):
    P.print(
        "printed_icon",
        box(O),
        "TOP",
        icon=nm,
        outline=O,
        color=col,
        note="smooth field, a little darker or lighter than the deck; no line round it",
    )


def say(t, key, col=WHITE, **kw):
    P.text(t, TX[key], "TOP", color=col, **kw)


for s, g in ((L, "L"), (Rr, "R")):
    for t in ("KEYLOCK", "AUTO", "EFFECTS", "TIME / RATE", "FREQ / AMOUNT", "PITCH", "PITCH BEND", "HOLD"):
        say(t, f"{t}|{g}")
    for t in ("1/16", "1/8", "1/4", "1/2", "1", "2", "4", "8", "16"):
        say(t, f"{t}|{g}")
for t in ("MIC IN", "MIC VOLUME"):
    say(t, t + "|L")
for t in ("MASTER", "VOLUME", "HEADPHONES"):
    say(t, t + "|R")
P.text("MIX", [331.4, 262.6, 336.4, 265.0], "TOP", color=WHITE)
P.print("printed_frame", [330.3, 262.0, 337.6, 265.6], "TOP", line_mm=0.35, corner_r=0.8, color=WHITE)
P.print("printed_box", [97.3, 261.3, 121.4, 264.9], "TOP", text="MASTER VOLUME", color=WHITE, text_color="#3e3e3f", corner_r=0.9)
P.print(
    "printed_box",
    [205.2, 228.3, 236.8, 231.9],
    "TOP",
    text="L  MASTER OUTPUT  R",
    color="#c4c6c6",
    text_color="#212122",
    corner_r=0.9,
)
for a, b, y in ((35.2, 65.0, 264.1), (337.6, 363.4, 264.6), (376.6, 402.6, 264.5)):
    P.print("printed_line", [a, y - 0.2, b, y + 0.2], "TOP", color=WHITE, line_mm=0.4)
for a, b, y in ((27.8, 31.2, 12.4), (409.8, 413.2, 12.7), (29.9, 31.9, 51.7), (409.4, 411.3, 52.1)):
    P.print("printed_line", [a, y - 0.2, b, y + 0.2], "TOP", color=WHITE, line_mm=0.4)
arc = [[328.4 + 5.45 * (1 - math.cos(math.radians(t))), 261.1 - 2.4 * math.sin(math.radians(t))] for t in range(0, 181, 15)]
P.print(
    "printed_path",
    [328.4, 258.7, 339.3, 261.1],
    "TOP",
    points=[[round(a, 2), round(b, 2)] for a, b in arc],
    line_mm=0.3,
    color=WHITE,
)
for x, d in ((328.4, 1), (339.3, -1)):
    P.print(
        "printed_icon",
        [x - 0.8, 260.0, x + 0.8, 261.4],
        "TOP",
        icon="arrow head",
        outline=[[round(x - 0.7 * d, 2), 261.4], [round(x + 0.8 * d, 2), 261.2], [round(x - 0.3 * d, 2), 259.9]],
        color=WHITE,
    )
P.print(
    "printed_icon",
    [325.5, 261.7, 328.5, 264.3],
    "TOP",
    icon="headphones",
    outlines=[[[round(327.0 + (x - 188.5) * 0.6, 2), round(261.7 + (y - 167.4) * 0.63, 2)] for x, y in q] for q in PHONES],
    color=WHITE,
)
for x0 in (124.9, 411.9):
    P.print(
        "printed_icon",
        [x0, 213.3, x0 + 2.8, 215.1],
        "TOP",
        icon="rewind",
        outlines=[[[x0, 214.2], [x0 + 1.4, 213.3], [x0 + 1.4, 215.1]], [[x0 + 1.4, 214.2], [x0 + 2.8, 213.3], [x0 + 2.8, 215.1]]],
        color=WHITE,
    )
for x0 in (137.2, 424.7):
    P.print(
        "printed_icon",
        [x0, 213.3, x0 + 2.8, 215.1],
        "TOP",
        icon="forward",
        outlines=[[[x0 + 1.4, 214.2], [x0, 213.3], [x0, 215.1]], [[x0 + 2.8, 214.2], [x0 + 1.4, 213.3], [x0 + 1.4, 215.1]]],
        color=WHITE,
    )
for g, d in (("A", 0), ("B", 0)):
    for t in ("HIGH", "MID", "LOW", "VOLUME", "MIN"):
        say(t, f"{t}|{g}")
P.text("MAX", [153.5, 182.1, 157.9, 184.0], "TOP+A08", color=WHITE)
P.text("MAX", [284.0, 182.0, 288.5, 183.9], "TOP", color=WHITE)
say("A LEVEL", "A LEVEL|A")
say("B LEVEL", "B LEVEL|B")
say("AUTO DJ", "AUTO DJ|A")
say("AUTO DJ", "AUTO DJ|B")
say("A", "A|X")
say("B", "B|X")
for x, dy, y in (
    (162.9, 0, 95.7),
    (162.9, 0, 123.7),
    (162.95, 0, 151.55),
    (278.8, 0, 95.75),
    (278.8, 0, 123.7),
    (278.8, 0, 151.55),
):
    P.text("OFF", [round(x - 8.3, 2), round(y + 8.15, 2), round(x - 4.85, 2), round(y + 9.95, 2)], "TOP", color=WHITE)
    P.text("+6", [round(x + 4.55, 2), round(y + 8.15, 2), round(x + 6.75, 2), round(y + 9.9, 2)], "TOP", color=WHITE)
    P.text("0", [round(x - 0.5, 2), round(y - 11.15, 2), round(x + 0.5, 2), round(y - 9.5, 2)], "TOP", color=WHITE)
for q, s in (("L_bend", L), ("R_bend", Rr)):
    x, y = float(T[q].x), float(T[q].y)
    P.print(
        "printed_lines",
        [x - 6.7, y - 2.9, x + 6.7, y + 2.9],
        "TOP",
        on=f"{s}.pitch_bend",
        points=[
            [round(x - 6.7, 2), y, round(x - 3.9, 2), y],
            [round(x + 4.0, 2), y, round(x + 6.8, 2), y],
            [round(x + 5.4, 2), round(y - 1.4, 2), round(x + 5.4, 2), round(y + 1.4, 2)],
            [round(x, 2), round(y - 2.9, 2), round(x, 2), round(y + 2.9, 2)],
        ],
        line_mm=0.6,
        color="#a5a6a6",
    )
P.print("printed_line", [174.8, 74.05, 190.3, 74.3], "TOP", on="mixer.home", color="#a5a6a6", line_mm=0.2)
P.brand([197.9, 155.7, 240.4, 164.7], "TOP", "maker logo in grey and light blue")
P.brand([206.8, 166.8, 235.1, 172.3], "TOP", "model name in the maker lettering")
P.brand([204.5, 14.2, 248.5, 34.6], "M19+RP", "maker logo and model name", face="rear")
deep = dict(face="rear", level=-7.6)
P.print(
    "printed_box",
    [88.3, 22.9, 113.3, 27.6],
    "M19+RP",
    text="MASTER OUTPUT",
    color="#d8dada",
    text_color="#1c1c1d",
    corner_r=1.0,
    **deep,
)
for a, b in ((113.3, 121.2), (138.3, 141.3), (158.4, 166.7), (175.1, 186.7)):
    P.print("printed_line", [a, 25.0, b, 25.4], "M19+RP", color="#d8dada", line_mm=0.45, **deep)
for t, x0, z0, x1, z1 in (
    ("L", 119.3, 32.0, 121.0, 34.2),
    ("R", 139.3, 32.0, 141.2, 34.2),
    ("L", 170.4, 32.2, 172.0, 34.6),
    ("R", 189.9, 32.2, 191.9, 34.6),
    ("12V", 334.6, 27.1, 340.2, 29.6),
    ("2.0A", 334.0, 23.1, 340.6, 25.6),
    ("POWER", 405.8, 26.6, 416.8, 28.9),
):
    P.text(t, [x0, z0, x1, z1], "M19+RP", color="#d8dada", **deep)


def ringpoly(x, y, r1, r0, a0=0, a1=360):
    t = [math.radians(a0 + (a1 - a0) * i / 24) for i in range(25)]
    return [[round(x + r1 * math.cos(a), 2), round(y + r1 * math.sin(a), 2)] for a in t] + [
        [round(x + r0 * math.cos(a), 2), round(y + r0 * math.sin(a), 2)] for a in reversed(t)
    ]


def stroke(L, w):  # a bent line as one thin box for each part
    q = []
    for (x0, y0), (x1, y1) in zip(L, L[1:]):
        n = math.hypot(x1 - x0, y1 - y0)
        u, v = -(y1 - y0) / n * w / 2, (x1 - x0) / n * w / 2
        q.append(
            [[round(a, 2), round(b, 2)] for a, b in ((x0 + u, y0 + v), (x1 + u, y1 + v), (x1 - u, y1 - v), (x0 - u, y0 - v))]
        )
    return q


rdisc = lambda x, y, r: [[round(a, 2), round(b, 2)] for a, b in disc(x, y, r)]
P.print(
    "printed_icon",
    [38.2, 24.1, 42.0, 29.4],
    "REARM",
    icon="padlock, solid; the letter cut out of it belongs to another maker and is left out",
    outlines=[
        [[38.2, 24.1], [42.0, 24.1], [42.0, 27.2], [38.2, 27.2]],
        ringpoly(40.1, 28.0, 1.35, 0.85, 0, 180),
        [[38.75, 27.2], [39.25, 27.2], [39.25, 28.0], [38.75, 28.0]],
        [[40.95, 27.2], [41.45, 27.2], [41.45, 28.0], [40.95, 28.0]],
    ],
    color="#d8dada",
    **deep,
)
P.print(
    "printed_icon",
    [298.2, 26.0, 307.1, 30.1],
    "REARM",
    icon="usb fork",
    outlines=[
        rdisc(306.2, 28.1, 0.9),
        rdisc(298.7, 28.1, 0.5),
        rdisc(301.9, 29.5, 0.55),
        [[299.9, 26.05], [300.9, 26.05], [300.9, 27.0], [299.9, 27.0]],
        *stroke([[305.4, 28.1], [298.7, 28.1]], 0.35),
        *stroke([[304.5, 28.1], [303.3, 29.4], [302.0, 29.5]], 0.4),
        *stroke([[303.3, 28.1], [301.9, 26.65], [300.6, 26.5]], 0.4),
    ],
    color="#d8dada",
    **deep,
)
P.print(
    "printed_icon",
    [333.0, 31.0, 342.6, 33.3],
    "REARM",
    icon="polarity sign: minus on the ring, plus inside",
    outlines=[
        ringpoly(341.4, 32.15, 1.15, 0.85),
        ringpoly(337.8, 32.15, 1.0, 0.7, 45, 315),
        rdisc(337.8, 32.15, 0.5),
        ringpoly(334.2, 32.15, 1.15, 0.85),
        *stroke([[340.25, 32.15], [338.3, 32.15]], 0.3),
        *stroke([[336.8, 32.15], [335.35, 32.15]], 0.3),
        *stroke([[341.9, 32.15], [340.9, 32.15]], 0.25),
        *stroke([[334.7, 32.15], [333.7, 32.15]], 0.25),
        *stroke([[334.2, 31.65], [334.2, 32.65]], 0.25),
    ],
    color="#d8dada",
    **deep,
)
(
    P.print(
        "printed_frame",
        [145.8, 18.9, 226.0, 61.2],
        "UNDER",
        line_mm=0.5,
        corner_r=2.0,
        color="#d8dada",
        note="ON THE UNDERSIDE, not on the top: name plate printed on the floor, x and y in plan; seen from below it is the right way up with the rear edge on top. It holds the polarity sign, 12V DC/2A, the maker name (leave blank), a conformity sign and small lines of text. Only its first 56 mm are on the picture, the width is an estimate from its centred words.",
    )
    if False
    else None
)

# ---- proof and words -----------------------------------------------------------------------------------------------------
for k, f in (("TOP", "work/flat.json"),):
    if os.path.exists(os.path.join(RAW, f)):
        P.flat_file(k, f, note="straight studio picture")
own = "camera solved from lettering matched with the straight picture and wall corners read by eye; each mark left out once"
for src, f, note in (
    ("A08", "cam-a08-s", "solved by camera.py solve on its own marks"),
    ("HERO", "cam-hero-r", own),
    ("SIDE", "cam-side-r", own),
    ("M01", "cam-m01-r", own),
):
    if os.path.exists(os.path.join(RAW, f"work/{f}.json")):
        P.camera_file(src, f"work/{f}.json", note=note)
P.gaps = [
    "Lower front edge under the mixer: height and forward reach are read from two level and three angled pictures that differ by about 1.5 mm; its underside between the strip and the floor is modelled freely.",
    "Cameras: A08 was solved by the kit on its own marks (0.38 mm). For HERO, SIDE and M01 the kit found too few marks by itself; they are solved from lettering matched with the straight picture and wall corners read by eye, whose heights come from one common solution of 17 pictures, so their error is not a fully independent proof.",
    "Bottom: no picture of the whole underside was found (searched shops, reviews, second-hand sites and auctions in several languages). One maker photo shows its rear right quarter; the front half, the other screw holes, the second lock and the depth of the storage bay are estimates or mirror images.",
    "Name plate on the underside: a printed frame, left edge at x 226, y 19 to 61, about 80 wide (width estimated), with 12V DC/2A, polarity sign and small text; the kit has no print layer for the underside.",
    "Left end and right end: no straight picture; both end walls are read from the front and rear views and from two angled photos. They carry no sockets or lettering.",
    "Inside: no teardown, service manual or parts list was found; wall thickness, boards and shafts are estimates.",
    "Spare parts: no shop with single knobs, caps or keys was found.",
    "Size: our list said 480 x 330 x 75 mm; the maker states 442 x 291 x 73 mm (manual p.62), which the pictures confirm.",
    "Power print: the product says 12V 2.0A, the render in the manual says 1.5A; the product is followed.",
    "Feet: the manual render draws them 47 mm wide, two photos show 58.6 mm; the photos are followed.",
    "Heights of keys (1.3 to 1.6 mm) are read by matching lettering between angled pictures of 850 px and less; they are good to about 0.4 mm.",
    "The words on the rear stand on a panel 7.6 mm behind the wall line (level -7.6).",
    "Pages that refused (links only): zzounds.com/item--STASCS4DJ, bhphotovideo.com product 828279, juno.co.uk review, equipboard.com, manualmachine.com, musiciansfriend.com, sweetwater.com used guide, djmag.com, ebay.co.uk/p/219531065, bax-shop.it manual pdf.",
]
P.brief = dict(
    summary="A flat black two-deck unit with two dotted jog wheels, a dark mixer strip that bulges out in front and a 4.3-inch screen in a leaning block that hangs over the rear edge.",
    start_from="pioneer-dj-xdj-rr for the leaning screen block; the case is simpler.",
    new_shapes=[
        "Screen block as a 22 mm slab tilted by 10 degrees and hanging 8 to 12 mm behind the rear wall.",
        "Mixer strip that swells out in front in an S-curve, with the front panel following it.",
        "Socket panels set back behind the lip: 2.9 mm in front, 7.6 mm at the rear.",
        "Jog rim with five rows of 88 raised dots.",
        "Browse wheel with 26 grooves, wide and narrow in turn.",
        "Storage bay with a vented cover in the floor.",
    ],
)
P.play = [
    "PLAY/PAUSE starts and stops the deck, CUE goes back to the cue point, SYNC matches the tempo, TAP takes the beat.",
    "TOUCH lets the jog sense the hand; SCRATCH changes the jog to scratching, held it searches fast.",
    "Large wheel and ENTER choose tracks on the screen, BACK goes one step up; HOME, BROWSE, PLAYLISTS and SYSTEM change the page.",
    "The eight keys beside the screen do what the words next to them say.",
    "FILTER, FLANGE, SLICE and DELAY switch the effects; TIME/RATE and FREQ/AMOUNT set them.",
    "LOOP sets a loop, the division and X keys halve and double it, RELOOP repeats it.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
