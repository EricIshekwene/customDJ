"""Faderfox PC4 packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (from the packet folder)
It needs the private raw folder /home/user/raw/faderfox-pc4/ (see fetch.py).

How the numbers were read. The case is a bought-in enclosure, BOPLA BOPULT BP 810 (order no. 45810000): its maker's 1:1 vector drawing gives every line
of the case. Knobs, plate and printing were read on a 2,000 px shop photo from straight above (made flat: 20 px for each mm) with the camera solved on
the 24 knob places; heights and the side shapes come from four more solved photos.
Readings were taken square to the leaning face: x from the middle, y from the middle of the knob field toward the player, h up from the metal plate.
The enclosure drawing counts s from its rear edge along the face and t down from the rim. The helpers below turn both into the frame of the packet:
x from the left side, y in plan from the rearmost point of the case, z above the desk."""

import json, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "faderfox-pc4"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. SOURCES ------------------------------------------------------------------------------------------------------------------
S = P.source
D_ = dict(tag="drw", tol=0.15)
Q_ = dict(tag="photo", tol=0.15)
BOP = "https://www.bopla.de/fileadmin/product_data/Alle_Futura-Portas-Bopult/45810000_BP-810.pdf"
S(
    "CASE_D",
    "rs-online_A700000006561761.pdf",
    url=BOP,
    page=1,
    title="BOPLA drawing 2K 5190.006.05 of the enclosure BP 810, vector, true size",
    **D_,
)
S("CASE_P", "bopla_BP-810-1_B-45810000.jpg", title="BOPLA render of the bare enclosure, closed (light grey)")
S(
    "CASE_O",
    "bopla_BP-810-2_B-45810000.jpg",
    title="BOPLA render of the enclosure taken apart: lid, base, rear panel, 4 feet, 4 screws",
)
S("CASE_U", "bopla_BP-810-3_B-45810000.jpg", title="BOPLA render of the bare enclosure from below")
S("CASE_C", "bopla_futura-bopult_en.pdf", title="BOPLA catalogue pages Futura / Bopult")
S("MANUAL", "manual/PC4_Manual_V03.pdf", page=2, title="PC4 user manual V03 (2 pages): sizes, weight, contents, functions")
S("MANUAL_D", "manual/PC4_Bedienungsanleitung_V03.pdf", page=2, title="PC4 manual V03 in German")
S("ADDENDUM", "manual/PC4_addendum_V0200.pdf", title="PC4 addendum for firmware V02.00")
S(
    "TOP",
    "djdeals_faderfox-pc4-universal-rotary-midi-controller-04.jpg",
    title="Shop studio photo straight from above, 2000 px",
    **Q_,
)
S(
    "FRONT",
    "djdeals_faderfox-pc4-universal-rotary-midi-controller-05.jpg",
    title="Shop studio photo, front close-up, 2000 px",
    **Q_,
)
S(
    "KNOBS",
    "djdeals_faderfox-pc4-universal-rotary-midi-controller-06.jpg",
    title="Shop studio photo, knobs from the right, 2000 px",
    **Q_,
)
S(
    "SIDE",
    "djdeals_faderfox-pc4-universal-rotary-midi-controller-07.jpg",
    title="Shop studio photo, right side and rear, low angle, 2000 px",
    **Q_,
)
S("MAKER_TOP", "photo/faderfox_pc4_top_view_white_large.jpg", title="Maker photo straight from above, 2000 x 3001", **Q_)
S("MAKER_ANGLE", "photo/faderfox_pc4_side_view_large.jpg", title="Maker photo from the front left, 3541 x 2655", **Q_)
S("SHOP_TOP", "photo/co_Faderfox-PC4.jpg", title="Rubadub studio photo straight from above, 1600 px", **Q_)
S(
    "REAR",
    "photo/bonedo_faderfox_sc4_pc4_IMG_5745.jpg",
    title="bonedo review photo: rear walls of PC4 (left) and SC4, straight on",
    tag="photo",
    tol=0.2,
)
S(
    "REAR2",
    "photo/bonedo_faderfox_sc4_pc4_IMG_5746.jpg",
    title="bonedo review photo: rear corner of the PC4",
    tag="photo",
    tol=0.3,
)
S(
    "UNDER2",
    "photo/bonedo_faderfox_sc4_pc4_IMG_5755.jpg",
    title="bonedo review photo: undersides of SC4 (left) and PC4 (right), nearly straight on, label readable",
    tag="photo",
    tol=0.4,
)
S(
    "BOX",
    "photo/bonedo_faderfox_sc4_pc4_IMG_5742.jpg",
    title="bonedo review photo: PC4 with everything from its box",
    tag="photo",
    tol=1.0,
)
S(
    "ADAPTOR",
    "photo/bonedo_faderfox_sc4_pc4_IMG_5741.jpg",
    title="bonedo review photo: the MIDI adaptor cable",
    tag="photo",
    tol=1.0,
)
S(
    "STICKERS",
    "photo/bonedo_faderfox_sc4_pc4_IMG_5757.jpg",
    title="bonedo review photo: PC4 with its stickers",
    tag="photo",
    tol=1.0,
)
S(
    "USED_REAR",
    "photo/marktplaats_a384f00d-7df1-4397-a1d0-f8efb7a420b5.jpg",
    title="Used PC4 from the rear, 1594 px",
    tag="photo",
    tol=0.2,
)
S(
    "USED_UNDER",
    "photo/marktplaats_e2833995-8ca2-45e3-9563-4a826bf9113d.jpg",
    title="Used PC4 from below, 1594 px: label, screws, feet",
    tag="photo",
    tol=0.3,
)
S(
    "USED_FRONT",
    "photo/marktplaats_ca871dd7-53a7-4a4d-9980-2e7c720d75d0.jpg",
    title="Used PC4, front right corner close up, 1594 px",
    tag="photo",
    tol=0.2,
)
S(
    "USED_KNOBS",
    "photo/marktplaats_fb57858e-d81d-423c-bbca-9674b1c1c1fa.jpg",
    title="Used PC4, knobs and left side close up, 1594 px",
    tag="photo",
    tol=0.2,
)
S("USED_LABEL", "photo/reverb_gqcazdudvtrcb0syxmvg.jpg", title="Used PC4, the label under it", tag="photo", tol=0.5)
S(
    "EC4_UNDER",
    "photo/bonedo_05_Faderfox-EC4-2048x1205.jpg",
    title="Sister unit EC4 (same case) straight from below",
    tag="photo",
    tol=0.3,
)
S(
    "EC4_REAR",
    "photo/bonedo_06_Faderfox-EC4-2048x1205.jpg",
    title="Sister unit EC4 (same case) straight from behind",
    tag="photo",
    tol=0.2,
)
S(
    "EC4_RIGHT",
    "photo/bonedo_07_Faderfox-EC4-2048x1205.jpg",
    title="Sister unit EC4 (same case) from the right side",
    tag="photo",
    tol=0.2,
)
S(
    "EC4_LEFT",
    "photo/bonedo_08_Faderfox-EC4-2048x1205.jpg",
    title="Sister unit EC4 (same case) from the left side",
    tag="photo",
    tol=0.2,
)
S(
    "EC4_PLUG",
    "photo/bonedo_16_Faderfox-EC4-2048x1205.jpg",
    title="Sister unit EC4: rear corner with the MIDI plug in",
    tag="photo",
    tol=0.5,
)
S(
    "EC4_USB",
    "photo/bonedo_17_Faderfox-EC4-2048x1205.jpg",
    title="Sister unit EC4: rear corner with the angled USB plug in",
    tag="photo",
    tol=0.5,
)

# ---- 2. FRAME --------------------------------------------------------------------------------------------------------------------
# side outlines of the enclosure drawing, [s, t] in mm: s along the face from its rear edge, t down from the rim, square to the face
LID = [
    [0.0, 11.47],
    [0.43, 1.91],
    [0.51, 1.40],
    [0.72, 0.93],
    [1.06, 0.55],
    [1.44, 0.25],
    [1.91, 0.04],
    [2.42, 0.0],
    [164.98, 0.0],
]
LID += [
    [166.25, 0.06],
    [167.52, 0.30],
    [168.79, 0.66],
    [169.97, 1.19],
    [171.07, 1.85],
    [172.09, 2.61],
    [173.02, 3.52],
    [173.87, 4.51],
    [174.54, 5.59],
]
LID += [[175.14, 6.76], [175.56, 7.96], [175.81, 9.23], [175.98, 10.52], [176.02, 11.47]]
BASE = [
    [176.02, 12.49],
    [175.98, 13.46],
    [175.81, 14.76],
    [175.56, 16.03],
    [175.14, 17.23],
    [174.54, 18.40],
    [173.87, 19.48],
    [173.02, 20.47],
]
BASE += [
    [172.09, 21.38],
    [171.07, 22.14],
    [169.97, 22.80],
    [168.79, 23.31],
    [167.52, 23.69],
    [166.25, 23.92],
    [164.98, 24.01],
    [26.93, 24.01],
]
BASE += [
    [26.42, 24.05],
    [25.95, 24.24],
    [25.53, 24.56],
    [25.23, 24.94],
    [25.02, 25.40],
    [24.94, 25.91],
    [24.22, 42.49],
    [24.05, 43.88],
    [23.75, 45.24],
]
BASE += [
    [23.24, 46.55],
    [22.61, 47.80],
    [21.85, 48.96],
    [20.92, 50.02],
    [19.90, 50.95],
    [18.76, 51.76],
    [17.53, 52.41],
    [16.22, 52.92],
    [14.86, 53.26],
]
BASE += [
    [13.46, 53.43],
    [12.07, 53.43],
    [10.67, 53.26],
    [9.32, 52.92],
    [8.00, 52.41],
    [6.78, 51.76],
    [5.63, 50.95],
    [4.57, 50.02],
    [3.69, 48.96],
]
BASE += [[2.88, 47.80], [2.25, 46.55], [1.78, 45.24], [1.48, 43.88], [1.32, 42.49], [0.0, 12.49]]
HEEL, NOSE = (15.01, 53.425), (167.385, 23.965)  # middle of the foot faces on the drawing
A = math.atan2(HEEL[1] - NOSE[1], NOSE[0] - HEEL[0])  # 10.94 degrees: the desk touches all four feet
CT, ST = math.cos(A), math.sin(A)
FOOT = 1.1  # how far the rubber foot stands out of its boss (five readings in three pictures: 0.7 to 1.7)
PLATE = 0.0  # rim of the case above the metal plate: level (the frame line 1 mm inside the rim is fully seen in the grazing picture SIDE)
S0, X0 = 83.5, 53.0  # s of the middle of the knob field, and x of the middle
Y0 = -min(s * CT - t * ST for s, t in LID + BASE)
Z0 = HEEL[0] * ST + HEEL[1] * CT + FOOT
YY = lambda s, t: s * CT - t * ST + Y0  # plan y
ZZ = lambda s, t: Z0 - s * ST - t * CT  # above the desk
W, DP = 106.0, max(YY(s, t) for s, t in LID + BASE)
UP, OUT = [0, round(ST, 6), round(CT, 6)], [0, round(-CT, 6), round(ST, 6)]  # square to the face, and out of the rear panel
LEAN = math.degrees(A)
X = lambda x: x + X0
PY = lambda y, h=0.0: YY(y + S0, PLATE - h)
PZ = lambda y, h=0.0: ZZ(y + S0, PLATE - h)
H0 = PZ((0 - Y0 + PLATE * ST) / CT - S0)  # the face of the plate, drawn on to the rearmost point (y = 0)
r3 = lambda q: [[round(float(a), 3) for a in p] for p in q]
# side outline of the rubber knob: [radius, height above the metal plate]
KNOB = [
    [4.7, 1.5],
    [6.2, 1.5],
    [6.25, 1.75],
    [6.2, 2.1],
    [6.0, 2.6],
    [5.75, 3.05],
    [5.4, 3.75],
    [5.3, 4.1],
    [5.23, 5.1],
    [5.19, 6.1],
    [5.11, 8.1],
    [5.06, 10.1],
    [5.02, 12.1],
]
KNOB += [[4.96, 14.1], [4.9, 15.6], [4.86, 16.2], [4.7, 16.7], [4.4, 17.2], [4.0, 17.6], [3.3, 17.92], [0.01, 18.18]]
TIP = PZ(-63.125) + max(h * CT + r * ST for r, h in KNOB)  # highest point above the desk: rear edge of the tops of the rear knobs


def at(x, y, src="TOP", how=None, tol=0.1, tag=photo):
    return tag(X(x), src, how, tol), tag(PY(y), src, how, tol)


class Box:
    """the box round some letters, read along the face: x0, y0, x1, y1; cap = height of a capital"""

    def __init__(s, x0, y0, x1, y1, cap=1.8, src="TOP"):
        s.rect, s.h, s.src = [X(x0), PY(y0), X(x1), PY(y1)], cap, src


# ---- 3. BODY ---------------------------------------------------------------------------------------------------------------------
BLACK, PLATE_C, WHITE, RUBBER = "#17181a", "#141517", "#e6e8ea", "#1b1c1e"
P.slope(
    [(0, drw(H0, "CASE_D+TOP", tol=0.3)), (DP, drw(PZ((DP - Y0 + PLATE * ST) / CT - S0), "CASE_D+TOP", tol=0.3))],
    "CASE_D+TOP",
    note="face of the metal plate, drawn on over the whole depth of the case: [y, z], y in plan from the rearmost point (the heel), z above the desk; the plate itself runs from y 10.9 to 167.8",
)
P.identity = dict(
    brand="Faderfox",
    model="PC4",
    maker="Faderfox (Germany)",
    category="controller",
    decks=0,
    mixer_channels=0,
    year_released=None,
    status="current",
    colours=["black"],
)
P.body(
    drw(W, "CASE_D", "over the seam, the widest place", 0.2),
    drw(DP, "CASE_D", "in plan, rearmost point of the heel to the front of the nose", 0.3),
    drw(H0, "CASE_D+TOP", "face of the metal plate drawn on to y = 0", 0.3),
    photo(FOOT, "EC4_LEFT+EC4_RIGHT+EC4_REAR", "rubber foot below its boss", 0.4),
    corner_r=drw(2.0, "CASE_D", "corners of the case seen from above", 0.1),
    published=dict(
        width_mm=pub(105, "MANUAL"),
        depth_mm=pub(180, "MANUAL"),
        height_mm=pub(70, "MANUAL", "with knobs"),
        weight_kg=pub(0.35, "MANUAL"),
    ),
    measured=dict(
        lean_deg=drw(
            LEAN, "CASE_D", "line through the faces of the front and rear feet; the boss faces themselves are drawn at 11.0", 0.1
        ),
        length_along_face_mm=drw(176.02, "CASE_D", tol=0.2),
        depth_square_to_face_mm=drw(54.40, "CASE_D", "rim to the lowest edge of the rear boss", 0.2),
        highest_point_above_desk_mm=photo(TIP, "SIDE+CASE_D", "top of the rear knobs", 0.4),
        width_at_the_rim_mm=drw(2 * 52.5, "CASE_D", "the two sides lean out by 2.5 degrees going down to the seam", 0.2),
    ),
    feet=dict(count=4, dia_mm=8, centres_mm=None),
    engine=dict(body_color=BLACK, face_color=BLACK, top_color=PLATE_C, legend_color=WHITE, top_roughness=0.38, top_metalness=0.5),
)
P.materials = [
    dict(
        part="case",
        material="ABS (enclosure maker's data)",
        finish="fine leather-like grain on all sides, satin",
        color=BLACK,
        src="CASE_C+TOP",
    ),
    dict(
        part="top plate",
        material="aluminium sheet, black (anodised or painted)",
        finish="very fine brushed lines from front to back, satin, white print",
        color=PLATE_C,
        src="TOP+FRONT",
    ),
    dict(part="knobs", material="soft rubber", finish="matt, dust sticks to it", color=RUBBER, src="FRONT+KNOBS"),
]
P.specs = dict(
    power=pub("USB bus, less than 500 mW", "MANUAL") if False else "USB bus power, less than 500 mW, no switch",
    weight_kg=pub(0.35, "MANUAL"),
    pots="24 pots with rubber knobs, 7 bit",
    keys="2 shift keys",
    lamps="red Data LED (blinks with the data), yellow Sys LED (system mode)",
    enclosure="BOPLA BOPULT BP 810, order no. 45810000, 106 x 176 x 54.4",
)
P.io = [
    dict(panel="rear", what="3.5 mm jack: MIDI out", count=1),
    dict(panel="rear", what="3.5 mm jack: MIDI in", count=1),
    dict(panel="rear", what="USB type B, turned by 90 degrees", count=1),
]
P.check("width of the case", W, 105, "MANUAL", 1.5)
P.check("depth in plan", DP, 180, "MANUAL", 2.0)
P.check("height with knobs", TIP, 70, "MANUAL", 1.0)

# ---- 4. PIECES: case ---------------------------------------------------------------------------------------------------------------
hw, hd = W / 2, DP / 2
SM = 88.01  # middle of the case along the face
org = lambda zb, s=SM, t=0.0, x=0.0: [round(x, 3), round(YY(s, t) - hd, 3), round(ZZ(s, t) - zb, 3)]
face = lambda L: r3([[s - SM, -t] for s, t in L])
ends = lambda half: [[-half(a), -a] for a in LV] + [[half(a), -a] for a in LV[::-1]]
zl = min(ZZ(s, t) for s, t in LID)  # lowest point of the lid (its front edge at the seam)
zb = min(ZZ(s, t) for s, t in BASE)  # lowest point of the base
zb = min(zb, ZZ(*HEEL))

# lid: side outline with sharp edges, pulled over the width, shared with the outline of the ends, all outer edges rounded by 2, then cut at the seam
lid_side = [[0.27, 18.0], [0.516, 0.0]] + LID[8:] + [[176.0, 13.0], [175.6, 16.0], [174.9, 18.0]]
lid_side[0], lid_side[1] = [-0.294, 18.0], [0.516, 0.0]
rear_view = [[-53.29, -18.0], [-52.497, 0.0], [52.497, 0.0], [53.29, -18.0]]
IN = [
    [4.02, 11.98],
    [5.51, 11.98],
    [5.51, 3.52],
    [165.02, 3.52],
    [166.2, 3.6],
    [167.39, 3.85],
    [168.53, 4.28],
    [169.59, 4.87],
    [170.56, 5.59],
    [171.41, 6.44],
]
IN += [[172.17, 7.41], [172.72, 8.47], [173.15, 9.61], [173.4, 10.8], [173.48, 11.98], [173.48, 16.0], [4.02, 16.0]]
o = org(zl)
lid = [
    dict(side=face(lid_side), w=112, at=o, axis=UP, within=dict(pts=rear_view, d=240, at=o, axis=UP), round=2.0),
    dict(box=[130, 200, 30], at=org(zl, SM, 41.47), axis=UP, cut=True),
    dict(side=face(IN), w=101.0, at=o, axis=UP, cut=True),
    dict(inset=[[1.27, -14.52], [0.89, -12.49], [0.76, -11.47], [0.76, -9.0]], w=106.0, d=176.02, r=2.0, at=o, axis=UP),
    dict(
        inset=[[1.77, -15.0], [1.77, -14.52], [2.1, -12.49], [2.5, -11.9], [2.5, -8.5]],
        w=106.0,
        d=176.02,
        r=0.5,
        at=o,
        axis=UP,
        cut=True,
    ),
    dict(box=[98.1, 160.1, 6], at=org(zl, 84.01, 1.02), axis=UP, cut=True),
    dict(box=[98.3, 8.0, 20], at=org(zl, 0.0, 24.70), axis=UP, cut=True),
]
for q in lid:
    if q.get("side"):
        q["side"] = r3(q["side"])
P.part(
    "case_top",
    "Upper half of the case (lid of the BP 810 enclosure)",
    "chassis",
    dict(
        w=drw(106.0, "CASE_D", "at the seam; 105.0 at the rim", 0.2),
        d=drw(max(YY(s, t) for s, t in LID) - min(YY(s, t) for s, t in LID), "CASE_D", "in plan", 0.2),
        h=drw(
            max(ZZ(s, t) for s, t in LID) - zl,
            "CASE_D",
            "lowest point of its front edge to the rear rim, as it stands on the desk",
            0.2,
        ),
    ),
    dims=dict(
        length_along_face=drw(176.02, "CASE_D", tol=0.1),
        height_square_to_face=drw(11.5, "CASE_D", tol=0.1),
        recess_w=drw(98.1, "CASE_D", "dimensioned, +0.4 / -0.2", 0.2),
        recess_d=drw(160.1, "CASE_D", "dimensioned, along the face, +0.5 / -0.3", 0.2),
        recess_depth=drw(1.02, "CASE_D", tol=0.1),
        recess_starts_at=drw(4.02, "CASE_D", "from the rear edge, along the face", 0.1),
        edge_r=drw(2.0, "CASE_D", "all outer edges and the four corners", 0.1),
        nose_r=drw(11.0, "CASE_D", "round front, from the face to the seam", 0.2),
        wall=drw(2.5, "CASE_D", tol=0.1),
        top_wall=drw(3.52, "CASE_D", "rim to the inside of the lid", 0.1),
        side_lean_deg=drw(2.5, "CASE_D", "sides and rear lean outward going down to the seam", 0.2),
        seam_tongue_inset=drw(0.76, "CASE_D", "the lid's tongue seen in the seam, behind the outer face", 0.1),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        solids=lid,
        c="drw",
        src="CASE_D",
        tol=0.15,
        base=f"{zl:.2f} above the desk",
        note="made square to the leaning face (axis), 10.94 degrees down toward the player",
    ),
    material="ABS (enclosure maker's data)",
    colour=BLACK,
    finish="satin black with a fine leather-like grain on every outer face",
    detail=[
        "One moulding: flat rim 1.5 wide round the metal plate, 2 mm rounded edges, and the nose, a quarter of a cylinder over the whole width.",
        "The nose is part of the case: the metal plate ends at it, level with the rim, with a gap of about 0.2.",
        "A seam of 1 mm runs round all four sides, 11.5 below the rim; in it you see the tongue of the lid 0.8 behind the outer face.",
        "24 holes for the pots, 2 for the keys and 2 for the lamps are drilled in it by the maker of the PC4; they are under the metal plate and can not be seen.",
    ],
    refs=[
        ("CASE_D", "side view, section, plan and rear view with sizes"),
        ("CASE_P", "the bare lid and base"),
        ("TOP", "real case from above"),
        ("SIDE", "real right side and rear"),
        ("FRONT", "grain of the nose"),
    ],
    build=[
        "Draw the side outline of the lid (LID in this file, [s, t]), pull it over 106, lean the two ends by 2.5 degrees, round all outer edges with 2.0.",
        "Cut the recess 98.1 x 160.1 x 1.02 for the metal plate and hollow it (wall 2.5).",
        "Turn the whole by 10.94 degrees so that the front is low.",
    ],
    unknown=["the holes drilled for pots, keys and lamps (hidden)"],
)

base_side = [[174.9, 6.0], [175.7, 9.0]] + BASE + [[-0.25, 6.0]]
base_view = [[-49.31, -53.55], [-51.4, -53.55], [-53.29, -6.0], [53.29, -6.0], [51.4, -53.55]]
base_view = [[-51.4, -53.6], [-53.28, -6.0], [53.28, -6.0], [51.4, -53.6]]
BIN = [
    [4.02, 5.0],
    [4.02, 41.0],
    [10.5, 42.76],
    [12.28, 51.0],
    [14.14, 50.8],
    [15.62, 50.51],
    [16.68, 50.04],
    [17.74, 49.45],
    [18.67, 48.73],
    [19.52, 47.88],
]
BIN += [
    [20.24, 46.95],
    [20.79, 45.93],
    [21.25, 44.83],
    [21.55, 43.69],
    [21.68, 42.51],
    [22.44, 25.83],
    [22.57, 24.94],
    [22.82, 24.13],
    [23.24, 23.41],
    [23.79, 22.74],
]
BIN += [
    [24.47, 22.23],
    [25.23, 21.85],
    [26.08, 21.59],
    [26.93, 21.51],
    [32.39, 21.51],
    [32.73, 21.21],
    [167.01, 21.21],
    [168.19, 20.87],
    [169.29, 20.32],
    [170.27, 19.65],
]
BIN += [[171.16, 18.84], [171.92, 17.91], [172.55, 16.85], [173.02, 15.75], [173.32, 14.57], [173.48, 13.38], [173.48, 5.0]]
o = org(zb)
DN = [0, round(-ST, 6), round(-CT, 6)]
SCREWS = [(x, s) for s in (31.0, 132.2) for x in (-45.7, 45.7)]
FEET = [(x, q) for q in (HEEL, NOSE) for x in (-43.0, 43.0)]
base = [
    dict(side=face(base_side), w=112, at=o, axis=UP, within=dict(pts=base_view, d=240, at=o, axis=UP), round=2.0),
    dict(box=[130, 200, 30], at=org(zb, SM, 12.49), axis=UP, cut=True),
    dict(side=face(BIN), w=101.0, at=o, axis=UP, cut=True),
    dict(box=[98.2, 8.0, 44.0], at=org(zb, 0.0, 42.5), axis=UP, cut=True),
    dict(box=[14.98, 21.0, 14.0], at=org(zb, 0.0, 56.5), axis=UP, cut=True),
    dict(box=[14.98, 1.2, 9.2], at=org(zb, 11.1, 52.0), axis=UP),
    dict(box=[75.0, 130.3, 0.6], at=org(zb, 99.87, 24.31), axis=UP, cut=True),
]
base += [dict(cyl=[10.0, 2.2], at=[x, round(YY(*q) - hd, 3), round(ZZ(*q) - zb, 3)], axis=[0, 0, 1]) for x, q in FEET]
base += [
    dict(cyl=[8.0, 1.0], at=[x, round(YY(*q) - hd, 3), round(ZZ(*q) - zb - 0.48, 3)], axis=[0, 0, 1], cut=True) for x, q in FEET
]
base += [dict(cyl=[7.3, 6.0], at=org(zb, s, 25.0, x), axis=UP, cut=True) for x, s in SCREWS]
base += [dict(cyl=[11.4, 2.0], at=org(zb, s, 20.7, x), axis=UP) for x, s in SCREWS]
P.part(
    "case_bottom",
    "Lower half of the case with the rear leg (base of the BP 810 enclosure)",
    "chassis",
    dict(
        w=drw(106.0, "CASE_D", "at the seam; 102.7 at the bottom of the leg", 0.2),
        d=drw(max(YY(s, t) for s, t in BASE) - min(YY(s, t) for s, t in BASE), "CASE_D", "in plan", 0.2),
        h=drw(
            max(ZZ(s, t) for s, t in BASE) - zb,
            "CASE_D",
            "lowest point to its rear edge at the seam, as it stands on the desk",
            0.3,
        ),
    ),
    dims=dict(
        length_along_face=drw(176.02, "CASE_D", tol=0.1),
        seam_gap=drw(1.02, "CASE_D", tol=0.1),
        underside_below_rim=drw(24.01, "CASE_D", tol=0.1),
        leg_bottom_below_rim=drw(53.43, "CASE_D", tol=0.1),
        leg_length_along_face=drw(24.94, "CASE_D", "rear edge to the front of the leg at the underside", 0.1),
        leg_bottom_r=drw(11.4, "CASE_D", "round bottom of the leg", 0.2),
        leg_inner_r=drw(1.98, "CASE_D", "hollow between the leg and the underside", 0.1),
        nose_r=drw(11.0, "CASE_D", tol=0.2),
        edge_r=drw(2.0, "CASE_D", "all outer edges", 0.1),
        wall=drw(2.5, "CASE_D", tol=0.1),
        rear_opening_w=drw(98.2, "CASE_D", tol=0.1),
        rear_opening_h=drw(37.8, "CASE_D", "together with the lid", 0.1),
        notch_w=drw(14.98, "CASE_D", "notch in the middle of the leg, for the tongue of the rear panel", 0.1),
        notch_d=drw(10.5, "CASE_D", "from the rear edge", 0.1),
        label_recess_w=drw(75.0, "CASE_D", "field for a label in the underside", 0.1),
        label_recess_d=drw(130.3, "CASE_D", tol=0.1),
        label_recess_depth=drw(0.30, "CASE_D", tol=0.05),
        screw_hole_dia=drw(7.3, "CASE_D", "four, 91.4 x 101.2 apart, the rear pair 31.0 from the rear edge", 0.15),
        foot_boss_dia=drw(10.0, "CASE_D", "four flat round bosses, 86 apart", 0.1),
        foot_boss_recess_dia=drw(8.0, "CASE_D", "0.5 deep, for the rubber foot", 0.1),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        solids=base,
        c="drw",
        src="CASE_D",
        tol=0.15,
        base=f"{zb:.2f} above the desk",
        note="made square to the leaning face (axis)",
    ),
    material="ABS (enclosure maker's data)",
    colour=BLACK,
    finish="satin black with the same fine grain as the lid",
    detail=[
        "The leg is a hollow bar over the whole width at the rear: flat front, half round bottom; it lifts the rear by 10.94 degrees.",
        "The rear panel stands 0.5 to 1.5 behind the rear edges of the case.",
        "Four screws in deep round holes, a shallow field for the label, four bosses with rubber feet.",
    ],
    refs=[
        ("CASE_D", "side view, section, view from below with sizes"),
        ("CASE_U", "bare base from below"),
        ("USED_UNDER", "real base from below"),
        ("SIDE", "real side outline"),
        ("EC4_UNDER", "same base on the sister unit, straight from below"),
        ("USED_REAR", "leg and notch from the rear"),
    ],
    build=[
        "Draw the side outline of the base (BASE in this file), pull it over 106, narrow it to 102.7 at the bottom of the leg, round all outer edges with 2.0.",
        "Hollow it (wall 2.5), cut the rear opening, the notch, the label field 75 x 130.3 x 0.3 and the four screw holes.",
        "Add the four foot bosses, then turn the whole by 10.94 degrees.",
    ],
    unknown=["inside of the case: no picture of an open PC4 was found"],
)
JACKS, RSCREW, USBZ = (-25.96, 25.96), (-23.6, 23.6), -28.6
RW, RH = 98.2, 37.8
PC = -(4.70 + 42.50) / 2 + PLATE  # middle of the rear panel, h from the plate
circle = lambda x, y, d, n=36: [
    [round(x + d / 2 * math.cos(2 * math.pi * i / n), 3), round(y + d / 2 * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]
rect = lambda x, y, w, d: [[x - w / 2, y - d / 2], [x + w / 2, y - d / 2], [x + w / 2, y + d / 2], [x - w / 2, y + d / 2]]
holes = (
    [circle(-x, -(-10.42 - PC), 5.3) for x in JACKS]
    + [circle(-x, -(-25.14 - PC), 3.4) for x in RSCREW]
    + [rect(0, -(USBZ - PC), 11.4, 12.7)]
)
P.part(
    "rear_plate",
    "Rear panel, a separate plate slid between lid and base",
    "panel",
    dict(
        w=drw(RW, "CASE_D", "visible opening 98.2", 0.15),
        d=drw(RH, "CASE_D", "visible opening 37.8", 0.15),
        h=drw(2.2, "CASE_D", "thickness", 0.1),
    ),
    dims=dict(
        jack_hole_dia=photo(5.3, "REAR+EC4_REAR", tol=0.25),
        usb_opening_w=photo(11.4, "USED_REAR+EC4_REAR", "a gap of about 0.3 round the socket", 0.3),
        usb_opening_h=photo(12.7, "USED_REAR+EC4_REAR", tol=0.3),
        tongue_w=drw(14.98, "CASE_D", "tongue at the bottom, in the notch of the base", 0.2),
        tongue_length=drw(6.5, "CASE_D", "runs into the case", 0.2),
        edge_step=drw(1.2, "CASE_D", "its edges are 1.0 thick and lie behind the edges of the case", 0.15),
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rect(0, 0, RW, RH), holes=holes, h=2.2, at=[0, 0, -2.2]),
            dict(box=[14.9, 2.0, 1.0], at=[0, RH / 2 + 0.95, -2.2]),
        ],
        c="drw",
        src="CASE_D+REAR",
        tol=0.2,
        base="outer face of the panel",
    ),
    material="ABS (enclosure maker's data)",
    colour="#1a1b1d",
    finish="fine even grain, a little finer than the case",
    detail=[
        "Holes for two jacks, two screws and the USB socket.",
        "No printing on it: the words Midi out and Midi in stand on the top plate above the jacks.",
    ],
    refs=[
        ("CASE_D", "size, step and tongue"),
        ("REAR", "real panel straight on"),
        ("USED_REAR", "real panel at an angle"),
        ("CASE_O", "the bare panel on its own"),
        ("EC4_REAR", "same panel on the sister unit"),
    ],
    build=[
        "Plate 98.2 x 37.8 x 2.2, square to the leaning top (it leans back by 10.94 degrees).",
        "Cut the five openings.",
        "Its face lies 1.8 inside the rear edge of the seam.",
    ],
    unknown=["exact width of the gap round the USB socket"],
)
PW, PD = 97.77, 159.79
P.part(
    "panel_plate",
    "Printed metal plate of the panel (cover)",
    "plate",
    dict(
        w=photo(PW, "TOP", tol=0.15),
        d=photo(PD * CT, "TOP", "in plan; 159.8 along the face", 0.2),
        h=photo(1.0, "SIDE+CASE_D", "recess 1.02 deep on the drawing, and the plate is level with the rim", 0.15),
    ),
    dims=dict(
        length_along_face=photo(PD, "TOP", tol=0.15),
        below_the_rim=photo(
            PLATE, "SIDE", "level with the rim: the white frame 1 mm inside the rim is fully seen at a grazing angle", 0.1
        ),
        gap_round_it=photo(0.2, "TOP+USED_FRONT", "dark line round the plate", 0.1),
    ),
    look=dict(type="plate"),
    material="aluminium sheet, black",
    colour=PLATE_C,
    finish="satin with very fine brushed lines from front to back (2 to 5 mm long), white print",
    detail=[
        "Lies in the recess of the lid with a gap of about 0.2 all round.",
        "Holes for 24 pot shafts, two keys and two lamps.",
        "No screws or rivets can be seen: it is glued in (est).",
        "The edges of its holes are bare bright metal; seen as a thin silver arc in the gap under the knobs.",
        "Two editions of the lettering exist with the same places and sizes: slim letters of one stroke width with round ends (shop photos TOP, FRONT, KNOBS, SIDE and a unit sold as 2023: the newer one, used here) and bold Arial-like letters (maker photos and older used units).",
    ],
    refs=[
        ("TOP", "outline, holes, printing"),
        ("MAKER_TOP", "the same, maker's photo"),
        ("FRONT", "surface close up"),
        ("USED_FRONT", "edge of the plate on a real unit"),
    ],
    build=[
        "One sheet on the slope, openings from assembly.json, printing from dossier.json.",
        "Brushed look: very fine lines in y (front to back), roughness about 0.4, black with a little metal.",
        "Bevel the edges of the 28 holes by 0.1 and give them bare bright metal: a thin silver arc shows under the front of the knobs.",
    ],
    unknown=["how it is fixed (glued, est)"],
)
P.part(
    "case_screw",
    "Case screw (one of 4 from below)",
    "screw",
    dict(
        dia=photo(5.5, "USED_UNDER+EC4_UNDER", "head", 0.4),
        h=est(16.0, "BOPLA's render shows a screw about three times as long as its head is wide", 4.0),
    ),
    dims=dict(
        head_h=est(2.0, "usual pan head", 0.5), thread_dia=est(3.0, "BOPLA posts have a hole of 2.8 to 3.6 in the drawing", 0.4)
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[3.0, 14.0]),
            dict(rz=[[0.01, 14.0], [2.75, 14.0], [2.75, 15.0], [2.2, 15.7], [0.01, 16.0]]),
            dict(box=[2.9, 0.8, 2.0], at=[0, 0, 14.6], cut=True),
            dict(box=[0.8, 2.9, 2.0], at=[0, 0, 14.6], cut=True),
        ],
        c="photo",
        src="USED_UNDER",
        tol=0.4,
        base="end of the thread",
    ),
    material="steel, plated",
    colour="#b9bcbf",
    finish="bright, cross slot",
    refs=[
        ("USED_UNDER", "four silver screws in their holes"),
        ("CASE_O", "the four screws of the enclosure"),
        ("EC4_UNDER", "same screws on the sister unit"),
        ("CASE_D", "places"),
    ],
    build=["Pan head with a cross slot, sunk in the 7.3 holes of the base."],
    unknown=["length of the thread"],
)
P.part(
    "rear_screw",
    "Rear panel screw (one of 2)",
    "screw",
    dict(dia=photo(5.5, "REAR+EC4_REAR", "head", 0.25), h=est(9.0, "length can not be seen", 3.0)),
    dims=dict(
        head_h=est(2.1, "round head, seen at an angle on the used unit", 0.4),
        thread_dia=est(3.0, "usual thread for this head", 0.3),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[3.0, 6.9]),
            dict(rz=[[0.01, 6.9], [2.75, 6.9], [2.72, 7.6], [2.45, 8.2], [1.9, 8.65], [1.0, 8.93], [0.01, 9.0]]),
            dict(box=[2.9, 0.75, 2.0], at=[0, 0, 7.3], cut=True),
            dict(box=[0.75, 2.9, 2.0], at=[0, 0, 7.3], cut=True),
        ],
        c="photo",
        src="REAR+USED_REAR",
        tol=0.3,
        base="end of the thread",
    ),
    material="steel, black",
    colour="#1d1d1f",
    finish="black, glossy round head, Pozidriv cross slot",
    refs=[("REAR", "straight on"), ("USED_REAR", "round head at an angle"), ("EC4_REAR", "same screws on the sister unit")],
    build=["Round head 5.5 with a cross slot, standing on the rear panel."],
    unknown=["what they hold inside (most likely the board with the sockets)"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        dia=photo(7.8, "USED_UNDER+EC4_UNDER+CASE_D", "fills the 8.0 recess of the boss", 0.4),
        h=photo(FOOT + 0.52, "EC4_LEFT+EC4_RIGHT+EC4_REAR+CASE_D", "1.1 seen below the boss and 0.52 in its recess", 0.4),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve",
        rz=[
            [0.01, 0.0],
            [0.9, 0.03],
            [1.7, 0.14],
            [2.4, 0.34],
            [3.0, 0.62],
            [3.45, 0.94],
            [3.75, 1.3],
            [3.9, 1.62],
            [0.01, 1.62],
        ],
        base="desk",
        c="photo",
        src="EC4_LEFT+EC4_RIGHT",
        tol=0.3,
    ),
    material="clear soft plastic (polyurethane, est), self-adhesive (est)",
    colour="#3a3c3f",
    finish="clear and glossy like a lens: on the black case it looks black with one bright spot of light",
    refs=[
        ("USED_UNDER", "real feet on the used PC4"),
        ("CASE_D", "place and size of the bosses"),
        ("EC4_LEFT", "feet on the desk, sister unit"),
        ("CASE_U", "the four feet on the bare case"),
    ],
    build=["Clear low dome 7.8 wide in the 8.0 recess of the boss, 1.1 of it below the boss."],
    unknown=[
        "maker and type",
        "its height to better than 0.4: the readings in three pictures lie between 0.7 and 1.7 below the boss",
    ],
)

# ---- 5. PIECES: controls -----------------------------------------------------------------------------------------------------------
groove = []
for k in range(1, 6):
    a = math.radians(60 * k)
    groove.append(dict(cyl=[1.15, 10.6], at=[round(5.32 * math.sin(a), 3), round(-5.32 * math.cos(a), 3), 5.3], cut=True))
line_side = [
    [-0.6, 17.95],
    [-3.35, 17.80],
    [-4.45, 17.10],
    [-4.9, 16.2],
    [-5.0, 14.1],
    [-5.12, 10.1],
    [-5.23, 6.1],
    [-5.3, 4.2],
    [-5.0, 4.2],
    [-4.8, 8.0],
    [-4.6, 15.8],
    [-3.2, 17.3],
    [-0.6, 17.6],
]
P.part(
    "knob",
    "Rubber knob",
    "knob",
    dict(
        dia=photo(12.5, "KNOBS+FRONT+TOP", "ring at the foot", 0.2),
        h=photo(18.18, "KNOBS+FRONT+SIDE", "top above the metal plate", 0.2),
    ),
    dims=dict(
        body_dia_bottom=photo(10.5, "KNOBS+FRONT", "just above the ring", 0.15),
        body_dia_top=photo(9.8, "KNOBS+FRONT", "at 15.6 above the plate", 0.15),
        gap_to_plate=photo(1.5, "KNOBS+FRONT", "the shaft is seen in it", 0.2),
        grooves=5,
        groove_w=photo(1.1, "KNOBS+FRONT", tol=0.25),
        groove_from_h=photo(5.4, "KNOBS+FRONT", tol=0.4),
        groove_to_h=photo(15.9, "KNOBS+FRONT", tol=0.4),
        line_w=photo(1.4, "KNOBS+FRONT+TOP", "white line over the top and down the side", 0.15),
        opening_dia=photo(
            6.9, "SIDE", "hole in the metal plate, seen under the knobs of the front row, with a thin bright edge", 0.4
        ),
    ),
    look=dict(type="knob", style="pointer", cap_color=RUBBER, body_color=RUBBER, pointer_color="#f2f3f3"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=KNOB)]
        + groove
        + [dict(rz=[[0.01, 1.4], [3.3, 1.4], [3.3, 6.0], [0.01, 6.0]], cut=True), dict(side=line_side, w=1.4, colour="#f2f3f3")],
        c="photo",
        src="KNOBS+FRONT+SIDE",
        tol=0.15,
        base="face of the metal plate",
        rz=KNOB,
    ),
    material="soft rubber with a white moulded line",
    colour=RUBBER,
    finish="dead matt, slightly dusty; the line is white and a little raised",
    detail=[
        "Slightly conical body with a rounded top edge and a ring at the foot.",
        "Five flutes at 60 degree steps, the sixth place is taken by the white line.",
        "The white line starts near the middle of the top, bends over the edge and runs down to the ring.",
        "The knob does not touch the plate: 1.5 of the shaft can be seen.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=photo(270, "TOP", "printed scale from -135 to +135 degrees", 5)),
    mount="push fit on the 6.1 shaft",
    refs=[
        ("KNOBS", "side shape, flutes, ring, gap"),
        ("FRONT", "side shape and white line"),
        ("TOP", "plan"),
        ("USED_FRONT", "real used knobs close up"),
        ("USED_KNOBS", "white line over the top edge"),
        ("SIDE", "outline against the light"),
    ],
    build=[
        "Revolve the outline (radius, height above the plate).",
        "Cut five flutes 1.1 wide.",
        "Lay the white line 1.4 wide over the top and down the side.",
    ],
    unknown=["shaft end inside the knob"],
)
P.part(
    "pot_shaft",
    "Pot shaft, seen under the knob",
    "other",
    dict(dia=photo(6.1, "SIDE", "seen against the light under the knobs", 0.2), h=est(8.0, "it ends inside the knob", 3.0)),
    look=dict(type="shaft"),
    material="plastic",
    colour="#17181a",
    finish="glossy black, round",
    refs=[
        ("SIDE", "seen against the light under the knobs"),
        ("KNOBS", "seen in the gap under the knobs"),
        ("FRONT", "seen in the gap under the knobs"),
        ("MANUAL", "24 pots"),
    ],
    build=["Plain cylinder from below the plate into the knob."],
    unknown=["maker and type of the pot", "shape of the shaft end inside the knob (round, D or splined)"],
)
P.part(
    "shift_key",
    "Shift key cap",
    "button",
    dict(dia=photo(9.2, "TOP", tol=0.15), h=photo(2.4, "FRONT", "top above the metal plate", 0.4)),
    dims=dict(
        opening_dia=photo(9.6, "TOP+FRONT", "hole in the metal plate", 0.25), top_edge_r=photo(0.4, "FRONT+USED_FRONT", tol=0.2)
    ),
    look=dict(type="button", style="round", cap_color="#1c1d1f"),
    profile=dict(
        kind="revolve",
        rz=[[4.6, -1.5], [4.6, 2.0], [4.48, 2.28], [4.2, 2.4], [0.01, 2.4]],
        base="face of the metal plate",
        c="photo",
        src="FRONT+TOP",
        tol=0.3,
    ),
    material="plastic",
    colour="#1c1d1f",
    finish="fine grain on the flat top, matt black, no print",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "usual tact switch", 0.3)),
    refs=[("FRONT", "side and grain"), ("TOP", "plan"), ("USED_FRONT", "real used key"), ("MAKER_ANGLE", "both keys")],
    build=["Flat round cap 9.2 with a small rounded edge.", "Same grain as the case on its top."],
    unknown=["switch under it"],
)
LEDZ = [[1.5, -4.0], [1.5, 0.2], [1.42, 0.62], [1.2, 1.05], [0.85, 1.38], [0.45, 1.56], [0.01, 1.62]]
for id_, nm, on, off, src, seen in (
    ("led_data", "Data lamp, red 3 mm LED", "#ff2a1a", "#5a1014", "USED_REAR", "red, unlit: dark red"),
    ("led_sys", "Sys lamp, yellow 3 mm LED", "#ffd21a", "#8f8a14", "FRONT", "yellow, unlit: olive yellow"),
):
    P.part(
        id_,
        nm,
        "led",
        dict(
            dia=photo(3.0, "TOP", "fits the usual 3 mm LED", 0.2), h=photo(1.62, "FRONT+USED_REAR", "dome above the plate", 0.4)
        ),
        dims=dict(opening_dia=est(3.2, "hole for a 3 mm LED", 0.2)),
        look=dict(type="led", light=on, cap_color=off),
        profile=dict(kind="revolve", rz=LEDZ, base="face of the metal plate", c="photo", src=src, tol=0.4),
        light=dict(colour=on, where="the whole dome", unlit=off),
        material="clear tinted epoxy",
        colour=off,
        finish="glossy dome, " + seen,
        refs=[(src, "the lamp close up"), ("TOP", "place"), ("MAKER_ANGLE", "both lamps unlit"), ("MANUAL", "what it shows")],
        build=["Half ball of a 3 mm LED standing out of the plate."],
        unknown=["exact height"],
    )
P.part(
    "minijack",
    "3.5 mm jack socket",
    "socket",
    dict(dia=photo(5.0, "REAR+EC4_REAR", "outer edge of the black collar", 0.25), h=est(12.0, "depth can not be seen", 3.0)),
    dims=dict(
        bore_dia=photo(3.7, "REAR+EC4_REAR", "for a 3.5 mm plug", 0.15),
        collar_out=photo(0.0, "USED_REAR", "level with the panel", 0.3),
    ),
    look=dict(type="socket", style="jack_35"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[1.85, -12.0], [2.5, -12.0], [2.5, -0.15], [2.4, 0.0], [1.95, 0.0], [1.85, -0.1], [1.85, -12.0]]),
            dict(cyl=[3.7, 0.5], at=[0, 0, -12.0], colour="#060607"),
        ],
        c="photo",
        src="REAR+EC4_REAR",
        tol=0.25,
        base="face of the rear panel",
    ),
    material="black plastic, spring contact inside",
    colour="#0d0d0e",
    finish="glossy black ring in the matt panel",
    refs=[
        ("REAR", "both jacks straight on"),
        ("USED_REAR", "both jacks at an angle"),
        ("EC4_REAR", "same jacks on the sister unit"),
        ("MANUAL", "MIDI in and out on 3.5 mm jacks"),
    ],
    build=["Ring 5.0 outside, 3.7 inside, level with the panel, dark inside."],
    unknown=["maker of the jack"],
)
P.part(
    "usb_b",
    "USB type B socket, turned by 90 degrees",
    "socket",
    dict(
        w=photo(10.8, "REAR+EC4_REAR", "metal shell", 0.2),
        hgt=photo(12.0, "REAR+EC4_REAR", "metal shell", 0.2),
        h=est(16.0, "usual depth of this socket", 1.0),
    ),
    dims=dict(
        plug_opening_w=photo(7.9, "REAR+EC4_REAR", tol=0.3),
        plug_opening_h=photo(9.2, "REAR+EC4_REAR", tol=0.3),
        tongue_w=photo(3.2, "REAR+EC4_REAR", tol=0.3),
        tongue_h=photo(5.6, "REAR+EC4_REAR", tol=0.3),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[10.8, 12.0, 16.0], r=0.3, at=[0, 0, -16.0], colour="#c8c6c0", metal=True),
            dict(
                xy=[[4.0, -4.6], [4.0, 4.6], [-2.3, 4.6], [-4.0, 2.9], [-4.0, -2.9], [-2.3, -4.6]],
                h=12.0,
                at=[0, 0, -9.5],
                cut=True,
            ),
            dict(box=[3.2, 5.6, 8.0], r=0.2, at=[0.3, 0, -9.5], colour="#e9e9e6"),
        ],
        c="photo",
        src="REAR+EC4_REAR",
        tol=0.3,
        base="face of the rear panel",
    ),
    standard="usb-b-receptacle",
    material="plated steel shell, white insulator",
    colour="#c8c6c0",
    finish="dull silver frame, white inside",
    detail=[
        "Turned so that the two cut corners of the plug opening are on the left, seen from behind; the tongue stands upright."
    ],
    refs=[
        ("REAR", "straight on"),
        ("USED_REAR", "at an angle"),
        ("EC4_REAR", "same socket on the sister unit, 2048 px"),
        ("EC4_USB", "with the angled plug in"),
    ],
    build=[
        "Shell 10.8 x 12.0, level with the panel.",
        "White insulator with the opening of the B plug, two corners cut on the left.",
        "White tongue 3.2 x 5.6.",
    ],
    unknown=["exact depth of the tongue"],
)
LABEL = [  # words, left end and baseline from the label's own upper left corner (reading from below, rear edge of the unit up), right end, height of a capital
    ("Edit mode functions:", 2.1, 5.9, 24.6, 2.6),
    ("- start / leave edit mode by pressing both shift keys > Sys-LED lit", 1.7, 10.1, 58.8, 2.1),
    ("- left shift key + pot 1 to 16 to right end = selects setup 1 to 16", 1.7, 13.4, 56.2, 2.1),
    ("- left shift key + pot 17 to left/right end = routing USB>Midi off/on", 1.7, 16.7, 61.2, 2.1),
    ("- left shift key + pot 18 to left/right end = routing Midi>Midi off/on", 1.7, 20.1, 61.3, 2.1),
    ("- left shift key + pot 19 to left/right end = routing Midi>USB off/on", 1.7, 23.4, 61.1, 2.1),
    ("- left shift key + pot 20 to left end = pot jump mode", 1.7, 26.8, 46.9, 2.1),
    ("- left shift key + pot 20 to right end = pot snap mode", 1.7, 30.1, 47.9, 2.1),
    ("- left shift key + pot 22 to right and than to left end = factory reset", 1.7, 33.5, 59.5, 2.1),
    ("- left shift key + pot 23 to right end = send current setup", 1.7, 36.8, 50.9, 2.1),
    ("- left shift key + pot 24 to right end = send all setups", 1.7, 40.2, 47.8, 2.1),
    ("- device is ready to receive setup data while in sys-mode", 1.7, 43.5, 50.2, 2.1),
    ("- setup data will be stored automatically by leaving sys-mode", 1.7, 46.9, 54.8, 2.1),
    ("HV:MMPC4D1A", 6.7, 55.0, 26.3, 2.0),
    ("SV:MMPC4B01", 6.7, 59.2, 25.8, 2.0),
    ("SN: and six digits (differs from unit to unit)", 38.2, 57.3, 55.0, 2.4),
    ("This device complies with Part 15 of the FCC Rules.", 2.4, 68.0, 45.7, 2.1),
    ("Operation is subject to the following two conditions:", 2.4, 71.4, 46.6, 2.1),
    ("(1) this device may not cause harmful interference, and", 2.4, 74.7, 49.8, 2.1),
    ("(2) this device must accept any interference received,", 2.4, 78.1, 47.6, 2.1),
    ("including interference that may cause undesired Operations.", 2.4, 81.5, 54.1, 2.1),
    ("For home or studio use", 2.3, 84.9, 22.1, 2.1),
    ("Made in Germany by Faderfox", 7.1, 89.3, 56.4, 1.8),
]
LINES = [[1.7, 48.5, 62.7, 48.5], [1.5, 63.2, 62.6, 63.2]]
FRAMES = [[3.4, 50.1, 29.6, 61.5], [33.5, 50.1, 59.7, 61.6]]
lab = [dict(box=[65.1, 90.4, 0.1], r=1.6)]
ink = lambda x0, y0, x1, y1: dict(
    box=[round(x1 - x0, 2), round(y1 - y0, 2), 0.02],
    at=[round((x0 + x1) / 2 - 32.55, 2), round((y0 + y1) / 2 - 45.2, 2), 0.1],
    colour="#2a2a2b",
)
lab += [ink(x0, y0 - 0.13, x1, y1 + 0.13) for x0, y0, x1, y1 in LINES + [[2.1, 6.45, 24.7, 6.45]]]
lab += [
    ink(*q)
    for x0, y0, x1, y1 in FRAMES
    for q in (
        [x0, y0 - 0.12, x1, y0 + 0.12],
        [x0, y1 - 0.12, x1, y1 + 0.12],
        [x0 - 0.12, y0, x0 + 0.12, y1],
        [x1 - 0.12, y0, x1 + 0.12, y1],
    )
]
P.part(
    "bottom_label",
    "Paper label on the underside",
    "label",
    dict(
        w=photo(65.1, "UNDER2", "65.4 on the EC4", 0.4),
        d=photo(90.4, "UNDER2", "90.3 on the EC4", 0.4),
        h=est(0.1, "usual paper label", 0.05),
    ),
    dims=dict(corner_r=photo(1.6, "UNDER2", tol=0.4)),
    look=dict(type="label"),
    profile=dict(kind="solids", solids=lab, c="photo", src="UNDER2", tol=0.4, base="floor of the label field"),
    material="white paper or film, black print",
    colour="#e6e7e8",
    finish="matt white; silvery sheen on some units",
    printed=[dict(text=t, x0=a, baseline=b, x1=c, size_mm=d, c="photo", src="UNDER2", tol=0.3) for t, a, b, c, d in LABEL]
    + [
        dict(sign="line under the title", rect=[2.1, 6.3, 24.7, 6.6], src="UNDER2"),
        dict(sign="two lines over the whole width, 0.26 thick", lines=LINES, src="UNDER2"),
        dict(
            sign="two frames with round corners r 1.2, line 0.24: versions on the left, serial number on the right",
            rects=FRAMES,
            src="UNDER2",
        ),
        dict(sign="CE sign", rect=[54.6, 65.9, 62.0, 71.2], src="UNDER2"),
        dict(sign="crossed-out bin", rect=[55.0, 73.1, 62.0, 80.7], src="UNDER2"),
    ],
    detail=[
        "Narrow geometric letters (like Futura Condensed) for the lines, Arial for versions and serial number, a wide heavy face for the last line; the title is underlined.",
        "You read it from below with the rear edge of the unit up.",
        "Later units carry the maker's name and address in two more lines at the bottom.",
    ],
    refs=[
        ("UNDER2", "the whole label, readable"),
        ("USED_UNDER", "label of a later unit"),
        ("USED_LABEL", "the label close up"),
        ("EC4_UNDER", "same size of label on the sister unit"),
    ],
    build=[
        "Thin sheet with round corners in the shallow field of the underside, rear edge 1.6 in front of the edge of the field.",
        "Its print: see printed (places from its upper left corner).",
    ],
    unknown=["exact typefaces"],
)
coil = [[52 * math.cos(t * 0.35) * (1 - 0.003 * t), 30 * math.sin(t * 0.35), 2 + 0.09 * t] for t in range(0, 70)]
P.part(
    "usb_cable",
    "Supplied USB cable with an angled B plug",
    "cable",
    dict(dia=photo(4.5, "BOX", "scaled by the unit beside it", 0.6), h=est(10.0, "height of the coil", 3.0)),
    dims=dict(plug_a_w=est(12.0, "standard USB A plug", 0.1), plug_a_h=est(4.5, "standard USB A plug", 0.1)),
    look=dict(type="cable"),
    profile=dict(
        kind="solids",
        solids=[
            dict(path=r3(coil), dia=4.5),
            dict(box=[20, 15, 9], r=2, at=[62, 0, 0]),
            dict(box=[18.7, 12.0, 4.5], r=0.3, at=[81, 0, 2.2], colour="#b9bbbd", metal=True),
            dict(box=[16, 18, 11], r=2, at=[-60, 6, 0]),
        ],
        c="photo",
        src="BOX",
        tol=3.0,
        base="desk",
    ),
    material="PVC cable, moulded plugs",
    colour="#17181a",
    finish="satin black",
    refs=[
        ("BOX", "the supplied cable"),
        ("EC4_USB", "the angled plug in the socket of the sister unit"),
        ("MANUAL", "package contents"),
    ],
    build=["Loose accessory, not shown in the normal view."],
    unknown=["length of the cable"],
)
P.part(
    "midi_adapter",
    "Supplied MIDI adaptor cable: angled 3.5 mm plug to 5-pin DIN socket",
    "cable",
    dict(dia=photo(4.0, "ADAPTOR", tol=0.8), h=est(16.0, "outer width of the DIN socket", 2.0)),
    look=dict(type="cable"),
    profile=dict(
        kind="solids",
        solids=[
            dict(path=[[-60, 0, 8], [-30, 8, 5], [0, 0, 3], [30, -8, 5], [60, 0, 8]], dia=4.0),
            dict(cyl=[16.0, 38.0], at=[60, 0, 8], axis=[1, 0, 0]),
            dict(cyl=[8.0, 16.0], at=[-60, 0, 0], axis=[0, 0, 1]),
        ],
        c="photo",
        src="ADAPTOR",
        tol=3.0,
        base="desk",
    ),
    material="PVC cable, moulded plugs",
    colour="#17181a",
    finish="satin black",
    refs=[
        ("ADAPTOR", "the adaptor"),
        ("EC4_PLUG", "its angled plug in a jack of the sister unit"),
        ("MANUAL", "package contents"),
    ],
    build=["Loose accessory, not shown in the normal view."],
    unknown=["length of the cable"],
)

# ---- 6. PLACES ---------------------------------------------------------------------------------------------------------------------
P.place("case_top", "case_top", hw, hd, zl)
P.place("case_bottom", "case_bottom", hw, hd, zb, parent="case_top")
yr, zr = YY(1.82, PLATE - PC), ZZ(1.82, PLATE - PC)
P.place(
    "rear_plate",
    "rear_plate",
    hw,
    photo(yr, "CASE_D", "middle of its outer face", 0.2),
    photo(zr, "CASE_D", "middle of its outer face", 0.2),
    axis=OUT,
    parent="case_bottom",
)
P.place("panel_plate", "panel_plate", X(-0.015), photo(PY(0.465), "TOP", tol=0.15), H0 - 1.0, parent="case_top")
CORNER = ["rear_left", "rear_right", "front_left", "front_right"]
for i, (x, s) in zip(CORNER, SCREWS):
    P.place(
        "case_screw",
        f"case_screw.{i}",
        drw(X(x), "CASE_D", tol=0.15),
        drw(YY(s, 7.0), "CASE_D", "end of the thread", 0.3),
        ZZ(s, 7.0),
        axis=DN,
        parent="case_bottom",
    )
for i, (x, q) in zip(CORNER, FEET):
    P.place("foot", f"foot.{i}", drw(X(x), "CASE_D", tol=0.15), drw(YY(*q), "CASE_D", tol=0.2), 0, parent="case_bottom")
KX, KY = [-39.0, -13.0, 13.0, 39.0], [-63.125, -37.875, -12.625, 12.625, 37.875, 63.125]
under = {
    17: "USB→Midi",
    18: "Midi→Midi",
    19: "Midi→USB",
    20: "Pot mode",
    21: "Clear",
    22: "Reset",
    23: "Send curr.",
    24: "Send all",
}
n = 0
for r, ky in enumerate(KY, 1):
    for kx in KX:
        n += 1
        x, y = at(kx, ky, "TOP+MAKER_TOP", "axis of the knob; 26.0 and 25.25 apart", 0.08)
        more = dict(sublabel=under[n]) if n in under else {}
        P.put(
            "knob",
            f"pot.{n}",
            (x, y),
            f"row_{r}",
            f"Pot {n}",
            label=str(n),
            scale=dict(marks=13, from_deg=-135, to_deg=135, note="see the printed ticks"),
            manual_ref=f"pot {n}",
            **more,
        )
        P.place("pot_shaft", f"shaft.{n}", x, y, -4.0, on_top=True, parent="case_top")
P.put(
    "shift_key",
    "shift.left",
    at(-26.0, 73.6, "TOP", tol=0.15),
    "shift",
    "Left shift key",
    label="Setting",
    sublabel="Shift",
    manual_ref="left shift key",
)
P.put(
    "shift_key",
    "shift.right",
    at(26.0, 73.6, "TOP", tol=0.15),
    "shift",
    "Right shift key",
    label="Assign",
    sublabel="Shift",
    manual_ref="right shift key",
)
P.put("led_data", "led.data", at(0.0, -76.1, "TOP", tol=0.1), "lamps", "Data lamp", label="Data", manual_ref="Data-LED")
P.put("led_sys", "led.sys", at(0.0, 74.38, "TOP", tol=0.1), "lamps", "Sys lamp", label="Sys", manual_ref="sys-LED")


def rear(part, id, x, h, name, tol=0.2, **kw):
    P.put(
        part,
        id,
        (photo(X(x), "REAR+EC4_REAR", tol=tol), photo(ZZ(1.82, PLATE - h), "REAR+EC4_REAR", tol=tol + 0.1)),
        "rear",
        name,
        face="rear",
        face_y=round(YY(1.82, PLATE - h), 3),
        tilt_deg=round(-LEAN, 2),
        **kw,
    )


rear("minijack", "rear.midi_out", -25.96, -10.42, "MIDI out")
rear("minijack", "rear.midi_in", 25.96, -10.42, "MIDI in")
rear("usb_b", "rear.usb", 0.0, USBZ, "USB, data and power")
back = lambda h, d: (YY(1.82, PLATE - h) + d * CT, ZZ(1.82, PLATE - h) - d * ST)
for i, x in zip(("left", "right"), RSCREW):
    y, z = back(-25.14, 6.9)
    P.place(
        "rear_screw",
        f"rear_screw.{i}",
        photo(X(x), "REAR+EC4_REAR", tol=0.2),
        photo(y, "REAR", "end of the thread; the head stands on the panel", 0.3),
        photo(z, "REAR", tol=0.3),
        axis=OUT,
        parent="rear_plate",
    )
y, z = YY(81.4, 23.71), ZZ(81.4, 23.71)
P.place(
    "bottom_label",
    "bottom_label",
    photo(X(0.3), "UNDER2", "stuck on by hand", 0.6),
    photo(y, "UNDER2", "from 36.2 to 126.6 along the underside, counted from the rear edge", 0.7),
    photo(z, "CASE_D", "floor of the 0.3 deep field", 0.2),
    axis=DN,
    parent="case_bottom",
)
P.place("usb_cable", "usb_cable", est(hw, "loose in the box", 100), est(DP + 90, "loose in the box", 100), 0, shown=False)
P.place("midi_adapter", "midi_adapter", est(hw, "loose in the box", 100), est(DP + 170, "loose in the box", 100), 0, shown=False)

# ---- 7. PRINTING -------------------------------------------------------------------------------------------------------------------
T, F1, F2 = "TOP", 0.47, 0.24


def letters(t, x0, y0, x1, y1, cap=1.8, **kw):
    q = Box(x0, y0, x1, y1, cap)
    P.text(t, q.rect, T, size_mm=q.h, text_size=round(q.h / 0.716, 2), **{**dict(color=WHITE), **kw})


pt = lambda L: [[round(X(x), 3), round(PY(y), 3)] for x, y in L]


def path(L, w, what, **kw):
    q = pt(L)
    P.print(
        "printed_path" if len(L) > 2 else "printed_line",
        [min(p[0] for p in q) - w / 2, min(p[1] for p in q) - w / 2, max(p[0] for p in q) + w / 2, max(p[1] for p in q) + w / 2],
        T,
        points=q,
        line_mm=w,
        color=WHITE,
        what=what,
        **kw,
    )


n = 0
for ky in KY:
    for kx in KX:
        n += 1
        c = pt([(kx, ky)])[0]
        marks = [[-135 + 22.5 * i, 0.475] for i in range(13)]
        cut = -90 if kx == -39.0 else 90 if kx == 39.0 else None
        full = [m for m in marks if m[0] != cut]
        P.print(
            "printed_ticks",
            [c[0] - 9.23, c[1] - 9.23, c[0] + 9.23, c[1] + 6.6],
            T,
            centre=c,
            r0=6.85,
            r1=9.23,
            marks=full,
            color=WHITE,
            round_ends=True,
        )
        if cut:
            x0, x1 = (-47.49, -45.81) if cut < 0 else (45.78, 47.6)
            path([(x0, ky), (x1, ky)], 0.475, "scale line, shorter because the frame stands there")
        ring = [(kx + 1.76 * math.sin(math.radians(a)), ky + 9.0 - 1.76 * math.cos(math.radians(a))) for a in range(0, 361, 15)]
        q = pt(ring)
        P.print(
            "printed_icon",
            [min(p[0] for p in q) - 0.12, min(p[1] for p in q) - 0.12, max(p[0] for p in q) + 0.12, max(p[1] for p in q) + 0.12],
            T,
            icon="circle round the number",
            outline=q,
            line_mm=0.24,
            color=WHITE,
        )
        wide = 0.62 if n < 10 else 1.05
        letters(str(n), kx - wide, ky + 9.0 - 0.85, kx + wide, ky + 9.0 + 0.85, 1.7)
word = letters
word("Midi out", -29.85, -78.75, -21.80, -76.90)
word("Midi in", 22.65, -78.75, 29.25, -76.90)
word("Data", -2.35, -73.45, 2.20, -71.70)
for x in (-44.85, -18.85, 7.15):
    word("off", x, 46.00, x + 2.95, 47.80)
for x in (-35.85, -9.85, 16.15):
    word("on", x, 46.50, x + 2.35, 47.80)
word("Jump", 30.65, 46.00, 36.20, 48.30)
word("Snap", 41.90, 46.00, 46.90, 48.30)
word("USB→Midi", -44.05, 49.20, -33.85, 51.05)
word("Midi→Midi", -17.90, 49.15, -7.60, 51.05)
word("Midi→USB", 8.15, 49.15, 18.50, 51.05)
word("Pot mode", 34.15, 49.25, 44.40, 51.05)
word("Setting", -29.35, 62.95, -22.35, 65.30)
word("Shift", -28.35, 65.65, -23.60, 67.55)
word("Assign", 22.70, 62.95, 29.30, 65.25)
word("Shift", 23.65, 65.70, 28.40, 67.50)
word("Clear", -36.60, 71.25, -31.45, 73.05)
word("Reset", -10.60, 71.25, -4.90, 73.05)
word("Send", 15.15, 70.20, 20.05, 72.05)
word("curr.", 15.65, 72.70, 19.90, 74.05)
word("Send", 41.15, 70.25, 46.05, 72.05)
word("all", 42.40, 72.30, 44.45, 74.05)
word("Sys", -1.85, 69.95, 1.75, 72.25)
word("PC4", -48.20, 76.65, -40.85, 79.70, 3.05)
P.brand([X(34.00), PY(76.65), X(48.25), PY(79.70)], T, "maker's name in white, letters 3.05 high")
P.brand([X(-5.30), PY(-5.25), X(5.35), PY(6.40)], T, "maker's sign: a fox head in line work inside an open circle, white")
# frame: one line with tabs under the words at the rear and bulges round keys and lamp at the front
XL, XR, YT, YB, YM = -48.04, 48.07, -78.6, 75.9, -76.1
bulge = lambda cx, cy, r, y: [
    (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    for a in [
        180 - math.degrees(math.asin((y - cy) / r)) - i * (180 - 2 * math.degrees(math.asin((y - cy) / r))) / 14
        for i in range(15)
    ]
]
frame = [
    (XL, YB - 1),
    (XL, YT + 1),
    (XL + 0.3, YT + 0.3),
    (XL + 1, YT),
    (-31.69, YT),
    (-31.09, YT + 0.6),
    (-31.09, YM - 0.62),
    (-30.49, YM - 0.02),
    (-21.7, YM - 0.02),
    (-21.1, YM - 0.62),
    (-21.1, YT + 0.6),
    (-20.5, YT),
]
frame += [
    (20.36, YT),
    (20.96, YT + 0.6),
    (20.96, YM - 0.62),
    (21.56, YM - 0.02),
    (30.4, YM - 0.02),
    (31.0, YM - 0.62),
    (31.0, YT + 0.6),
    (31.6, YT),
    (XR - 1, YT),
    (XR - 0.3, YT + 0.3),
    (XR, YT + 1),
    (XR, YB - 1),
    (XR - 0.3, YB - 0.3),
    (XR - 1, YB),
]
frame += (
    bulge(26.0, 73.635, 5.785, YB)[::-1]
    + bulge(0.0, 74.38, 2.48, YB)[::-1]
    + bulge(-26.0, 73.635, 5.785, YB)[::-1]
    + [(XL + 1, YB), (XL + 0.3, YB - 0.3), (XL, YB - 1)]
)
path(frame, F1, "frame round the whole field")
path([(-47.62, -25.37), (47.57, -25.37)], F2, "divider behind knobs 9 to 12")
path([(-47.62, 25.13), (47.57, 25.13)], F2, "divider behind knobs 17 to 20")
path([(-20.36, 74.37), (-2.15, 74.37)], F2, "thin line beside the Sys lamp")
path([(2.15, 74.37), (20.34, 74.37)], F2, "thin line beside the Sys lamp")
q = pt([(2.0125 * math.sin(math.radians(a)), -76.1 - 2.0125 * math.cos(math.radians(a))) for a in range(0, 361, 12)])
P.print(
    "printed_icon",
    [min(p[0] for p in q) - 0.12, min(p[1] for p in q) - 0.12, max(p[0] for p in q) + 0.12, max(p[1] for p in q) + 0.12],
    T,
    icon="ring round the Data lamp",
    outline=q,
    line_mm=0.245,
    color=WHITE,
)

# ---- 8. PROOF AND WORDS ------------------------------------------------------------------------------------------------------------
for key, file in (
    ("TOP", "cam-c04"),
    ("MAKER_ANGLE", "cam-ang"),
    ("MAKER_TOP", "cam-top"),
    ("FRONT", "cam-c05"),
    ("KNOBS", "cam-c06"),
):
    P.camera_file(key, f"work/{file}.json")
P.gaps = [
    "Front: no picture straight from the front was found; the nose was measured on angled pictures and on the enclosure drawing.",
    "Inside: no picture of an open PC4 was found; board, pots, switches and wiring are not described. The enclosure drawing gives room for a board of 100 x 165 with four 5.4 holes 91.4 x 101.2 apart.",
    "Spare parts: no shop with single spare parts of this unit was found.",
]
P.brief = dict(
    summary="Small black desk console that leans toward the player: 24 tall rubber knobs with white lines in a 4 x 6 field on a black metal plate with white printing, two round shift keys and two small lamps.",
    start_from="Same case as the Faderfox EC4 (BOPLA BP 810 enclosure).",
    new_shapes=["Enclosure with a round nose at the front and a round leg over the whole width at the rear."],
)
P.play = [
    "Turn a pot: sends a MIDI value.",
    "Hold a shift key and turn a pot: temporary change of the pot mode.",
    "Both shift keys together: system mode, the Sys lamp lights.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
