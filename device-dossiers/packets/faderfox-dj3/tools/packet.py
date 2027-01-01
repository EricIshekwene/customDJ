"""Faderfox DJ3 packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (from the packet folder)
It needs the private raw folder /home/user/raw/faderfox-dj3/ (see fetch.py).

How the numbers were read. The case is a bought-in enclosure, BOPLA BOPULT BP 810 (order no. 45810000), the same as on the sister units EC4 and PC4: its
maker's 1:1 vector drawing gives every line of the case. That it is this enclosure was proved on DJ3 photos: the outline of the drawing, projected with a
camera solved on the plate alone, lies on the photographed case within 0.2 mm (TOP) and 0.7 mm (MAKER_ANGLE).
The top plate was read in three pictures made flat on its four edges (TOP, MAKER_TOP, USED_TOP; 16 px for each mm), the rear plate in REAR (made flat on
the ruler of its own printed rings and frame, lens distortion taken out), and the heights from solved cameras.
Readings were taken square to the leaning face: x from the middle, y from the middle of the plate toward the player, h up from the metal plate.
The enclosure drawing counts s from its rear edge along the face and t down from the rim. The helpers below turn both into the frame of the packet:
x from the left side, y in plan from the rearmost point of the case, z above the desk."""

import json, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ID = "faderfox-dj3"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. SOURCES ------------------------------------------------------------------------------------------------------------------
S = P.source
D_ = dict(tag="drw", tol=0.15)
Q_ = dict(tag="photo", tol=0.15)
BOP = "https://www.bopla.de/fileadmin/product_data/Alle_Futura-Portas-Bopult/45810000_BP-810.pdf"
MAN = "https://www.faderfox.de/PDF/Manual%20DJ3%20V01.PDF"
SIS = "sister unit with the same enclosure, not the DJ3 itself"
S(
    "CASE_D",
    "drawing/bopla_45810000_BP-810.pdf",
    url=BOP,
    page=1,
    title="BOPLA drawing of the enclosure BP 810, vector, true size",
    **D_,
)
S("CASE_P", "bopla_BP-810-1_B-45810000.jpg", title="BOPLA render of the bare enclosure, closed (light grey)")
S(
    "CASE_O",
    "bopla_BP-810-2_B-45810000.jpg",
    title="BOPLA render of the enclosure taken apart: lid, base, rear panel, 4 feet, 4 screws",
)
S("CASE_U", "bopla_BP-810-3_B-45810000.jpg", title="BOPLA render of the bare enclosure from below")
S(
    "MANUAL",
    "manual/Manual_DJ3_V01.pdf",
    url=MAN,
    page=2,
    title="DJ3 user manual V01 (8 pages): sizes, weight, contents, functions",
)
S(
    "SHORT",
    "manual/short_description_DJ3_Traktor_Pro_V01.pdf",
    title="DJ3 short description for Traktor Pro V01: what each control does",
)
S(
    "MAKER_TOP",
    "manual/DJ3_manual_p4_top_stretched.jpg",
    url=MAN,
    page=4,
    title="Maker photo straight from above, taken out of the manual page 4 (1582 x 2583 after stretching its height back by 5.45 %: in the PDF it is squeezed)",
    **Q_,
)
S("TOP", "photo/bonedo_Faderfox_DJ3_Draufsicht.jpg", title="bonedo review photo, DJ3 from above, 2886 x 1804", **Q_)
S(
    "ROW",
    "photo/bonedo_Faderfox_Palette_korr.jpg",
    title="bonedo review photo: DJ3 (left), DX3 and DL3 side by side",
    tag="photo",
    tol=0.4,
)
S(
    "CLOSE",
    "photo/googleapis_Mikro_Befehlstasten_Faderfox_DJ3_.jpg",
    title="bonedo review photo: DJ3 encoders, black keys and lamps close up",
    **Q_,
)
S(
    "MAKER_ANGLE",
    "photo/digitaldjtips_Faderfox-Micromodul-DJ31.jpg",
    title="Maker photo from the front left, 1204 x 642",
    tag="photo",
    tol=0.3,
)
S(
    "NIGHT",
    "photo/faderfox_fb95dd1e-466b-4228-82d8-71ea779418d3.png",
    title="Maker night photo of the DJ3 with lit lamps",
    tag="photo",
    tol=0.6,
)
S(
    "REAR",
    "photo/digitaldjtips_faderfox-dj3-rear.jpg",
    title="Digital DJ Tips review photo: DJ3 from the rear right, whole rear plate, USB plug in",
    tag="photo",
    tol=0.2,
)
S(
    "KEYS",
    "photo/digitaldjtips_faderfox-dj3-transport.jpg",
    title="Digital DJ Tips review photo: deck keys, lit lamps, crossfader",
    tag="photo",
    tol=0.4,
)
S(
    "ENC",
    "photo/digitaldjtips_faderfox-dj3-v.jpg",
    title="Digital DJ Tips review photo: encoders and black keys, one lamp lit",
    tag="photo",
    tol=0.4,
)
S("HAND", "photo/digitaldjtips_faderfox-xone-dx.jpg", title="Digital DJ Tips review photo: DJ3 in a hand", tag="photo", tol=2.0)
S("USED_TOP", "photo/audiofanzine_faderfox-dj3-5750970.jpg", title="Used DJ3 from above, 900 x 1600", **Q_)
S("USED_KEYS", "photo/audiofanzine_faderfox-dj3-5750972.jpg", title="Used DJ3, front half from above", **Q_)
S("USED_ENC", "photo/audiofanzine_faderfox-dj3-5750973.jpg", title="Used DJ3, rear half from above", **Q_)
S(
    "USED_CLOSE",
    "photo/audiofanzine_faderfox-dj3-5750969.jpg",
    title="Used DJ3, fader, knob and keys close up",
    tag="photo",
    tol=0.3,
)
S("USED_FADERS", "photo/audiofanzine_faderfox-dj3-5750974.jpg", title="Used DJ3, faders at an angle", tag="photo", tol=0.4)
S("USED_ANGLE", "photo/audiofanzine_faderfox-dj3-5750968.jpg", title="Used DJ3 at an angle", tag="photo", tol=0.5)
S("USED_ANGLE2", "photo/audiofanzine_faderfox-dj3-5750977.jpg", title="Used DJ3 at an angle, second photo", tag="photo", tol=0.5)
S(
    "LABEL",
    "photo/audiofanzine_faderfox-dj3-5750975.jpg",
    title="Used DJ3 from below: the whole label, readable",
    tag="photo",
    tol=0.4,
)
S(
    "DL3_REAR",
    "photo/googleapis_Faderfox_DL3_Backpanel.jpg",
    title=f"DL3 rear plate close up, 1864 px: {SIS}; same rear plate and print",
    tag="photo",
    tol=0.25,
)
S("DL3_KEYS", "photo/bonedo_Faderfox_DL3_Transportsektion_korr.jpg", title=f"DL3 deck keys close up: {SIS}", tag="photo", tol=0.3)
S("FT3_REAR", "photo/digitaldjtips_Faderfox-FT3.png", title=f"FT3 from the rear right, socket free: {SIS}", tag="photo", tol=0.4)
S(
    "FT3_TOP",
    "photo/audiofanzine_faderfox-ft3-2669694.jpg",
    title=f"FT3 from above, 4160 px, the same fader caps: {SIS}",
    tag="photo",
    tol=0.3,
)
S(
    "FT3_SIDE",
    "photo/audiofanzine_faderfox-ft3-2669693.jpg",
    title=f"FT3 from its right side, the same fader caps: {SIS}",
    tag="photo",
    tol=0.4,
)
S(
    "DX3_FRONT",
    "photo/bonedo_Faderfox_DX3_Produktfoto.jpg",
    title=f"DX3 from the front with its feet: {SIS}",
    tag="photo",
    tol=0.4,
)
S("DX3_CABLE", "photo/audiofanzine_faderfox-dx3-1065788.jpg", title=f"DX3 with a USB cable: {SIS}", tag="photo", tol=1.0)
S(
    "PC4_UNDER",
    "photo/marktplaats_e2833995-8ca2-45e3-9563-4a826bf9113d.jpg",
    title=f"Used PC4 from below: label, screws, feet: {SIS}",
    tag="photo",
    tol=0.3,
)
S(
    "PC4_UNDER2",
    "photo/bonedo_faderfox_sc4_pc4_IMG_5755.jpg",
    title=f"Undersides of SC4 and PC4, nearly straight on: {SIS}",
    tag="photo",
    tol=0.4,
)
S("EC4_UNDER", "photo/bonedo_05_Faderfox-EC4-2048x1205.jpg", title=f"EC4 straight from below: {SIS}", tag="photo", tol=0.3)
S("EC4_REAR", "photo/bonedo_06_Faderfox-EC4-2048x1205.jpg", title=f"EC4 straight from behind: {SIS}", tag="photo", tol=0.2)
S("EC4_RIGHT", "photo/bonedo_07_Faderfox-EC4-2048x1205.jpg", title=f"EC4 from the right side: {SIS}", tag="photo", tol=0.2)
S("EC4_LEFT", "photo/bonedo_08_Faderfox-EC4-2048x1205.jpg", title=f"EC4 from the left side: {SIS}", tag="photo", tol=0.2)
S(
    "REAR_S",
    "photo/straight_dj3-rear.jpg",
    url="https://cdn.digitaldjtips.com/app/uploads/2011/03/09152555/faderfox-dj3-rear.jpg",
    title="REAR with the bend of the lens taken out and twice as large (k1 0.034 on the half width), made here for the camera proof",
    tag="photo",
    tol=0.2,
)
S(
    "USED_TOP_S",
    "photo/straight_dj3-used-top.jpg",
    url="https://medias.audiofanzine.com/images/normal/faderfox-dj3-5750970.jpg",
    title="USED_TOP with the bend of the lens taken out, made here for the camera proof",
    tag="photo",
    tol=0.15,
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
PLATE = 0.0  # rim of the case above the metal plate: level (checked on TOP and REAR)
S0, X0 = 84.0, 53.0  # s of the middle of the plate, and x of the middle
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
# side outline of the rubber knob, read on the sister unit PC4 (2,000 px side photos): [radius, height above the metal plate]
KNOB4 = [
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
KNOB4 += [[4.96, 14.1], [4.9, 15.6], [4.86, 16.2], [4.7, 16.7], [4.4, 17.2], [4.0, 17.6], [3.3, 17.92], [0.01, 18.18]]


def knob_shape(sf, sb, st, H, up):
    """side outline of the PC4 knob, fitted to the DJ3 pictures: foot and body widths, height, gap under the foot"""
    q = []
    for r, h in KNOB4:
        a = sf if h < 3.4 else sb + (st - sb) * min(max((h - 3.75) / 12.45, 0), 1)
        q.append(
            [round(r * a, 3) if r > 0.02 else r, round(h + up if h <= 4.1 else 4.1 + up + (h - 4.1) * (H - 4.1 - up) / 14.08, 3)]
        )
    return q


KNOB = knob_shape(
    0.998, 0.974, 1.026, 18.14, 0.2
)  # fitted to the outlines of eight knobs in TOP, MAKER_TOP, USED_TOP and MAKER_ANGLE: median 0.10 to 0.14 mm off
ENCK = knob_shape(1.003, 0.985, 1.025, 17.8, 0.25)
TIP = PZ(-67.4) + max(
    h * CT + r * ST for r, h in ENCK
)  # highest point above the desk: rear edge of the tops of the encoder knobs


def at(x, y, src="TOP", how=None, tol=0.1, tag=photo):
    return tag(X(x), src, how, tol), tag(PY(y), src, how, tol)


class Box:
    """the box round some letters, read along the face: x0, y0, x1, y1; cap = height of a capital"""

    def __init__(s, x0, y0, x1, y1, cap=1.45, src="MAKER_TOP"):
        s.rect, s.h, s.src = [X(x0), PY(y0), X(x1), PY(y1)], cap, src


# ---- 3. BODY ---------------------------------------------------------------------------------------------------------------------
BLACK, PLATE_C, INK, RUBBER = "#17181a", "#d3d2ce", "#17181c", "#1b1c1e"
GREY, BLUE, RED = "#626466", "#1e92da", "#d92a1e"
P.slope(
    [(0, drw(H0, "CASE_D+TOP", tol=0.3)), (DP, drw(PZ((DP - Y0 + PLATE * ST) / CT - S0), "CASE_D+TOP", tol=0.3))],
    "CASE_D+TOP",
    note="face of the metal plate, drawn on over the whole depth of the case: [y, z], y in plan from the rearmost point (the heel), z above the desk; the plate itself runs from y 10.9 to 167.9",
)
P.identity = dict(
    brand="Faderfox",
    model="DJ3",
    maker="Faderfox (Germany)",
    category="controller",
    decks=4,
    mixer_channels=2,
    year_released=2009,
    status="discontinued",
    colours=["silver plate, black case"],
)
P.body(
    drw(W, "CASE_D", "over the seam, the widest place", 0.2),
    drw(DP, "CASE_D", "in plan, rearmost point of the heel to the front of the nose", 0.3),
    drw(H0, "CASE_D+TOP", "face of the metal plate drawn on to y = 0", 0.3),
    photo(FOOT, "EC4_LEFT+EC4_RIGHT+EC4_REAR", "rubber foot below its boss, read on the sister unit EC4", 0.4),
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
        highest_point_above_desk_mm=photo(TIP, "TOP+MAKER_ANGLE+CASE_D", "top of the four encoder knobs", 0.6),
        width_at_the_rim_mm=drw(2 * 52.5, "CASE_D", "the two sides lean out by 2.5 degrees going down to the seam", 0.2),
    ),
    feet=dict(count=4, dia_mm=8, centres_mm=None),
    engine=dict(body_color=BLACK, face_color=BLACK, top_color=PLATE_C, legend_color=INK, top_roughness=0.42, top_metalness=0.6),
)
P.materials = [
    dict(
        part="case",
        material="ABS (enclosure maker's data)",
        finish="fine leather-like grain on all sides, satin, small bright points in raking light",
        color=BLACK,
        src="REAR+KEYS",
    ),
    dict(
        part="top plate and rear plate",
        material="aluminium sheet, natural silver (anodised, est)",
        finish="satin, very fine brushed lines, black print",
        color=PLATE_C,
        src="TOP+CLOSE+REAR",
    ),
    dict(part="knobs", material="soft rubber", finish="matt, dust sticks to it", color=RUBBER, src="CLOSE+TOP"),
    dict(
        part="keys",
        material="plastic, coloured through",
        finish="flat top with a fine sparkle grain, smooth rounded edge",
        color=GREY,
        src="MAKER_TOP+KEYS+DL3_KEYS",
    ),
    dict(
        part="fader caps",
        material="plastic or hard rubber (est)",
        finish="satin black, soft highlights on the rounded edges",
        color="#141415",
        src="FT3_TOP+KEYS",
    ),
]
P.specs = dict(
    power="USB bus power, less than 500 mW, 100 mA (manual), no switch",
    weight_kg=pub(0.35, "MANUAL"),
    encoders="4 endless encoders with push function (manual)",
    pots="8 pots with rubber knobs",
    faders="2 channel faders and 1 crossfader (ALPS, manual)",
    keys="20 coloured keys: 5 black, 10 grey, 4 blue, 1 red",
    lamps="16 LEDs of 3 mm: 11 green, 4 red, 1 yellow",
    enclosure="BOPLA BOPULT BP 810, order no. 45810000, 106 x 176 x 54.4",
)
P.io = [dict(panel="rear", what="USB type B, turned by 90 degrees", count=1)]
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
        "Holes for 12 shafts, 20 keys, 16 lamps and three fader slots are cut in it by the maker of the DJ3; they lie under the metal plate and can not be seen.",
    ],
    refs=[
        ("CASE_D", "side view, section, plan and rear view with sizes"),
        ("CASE_P", "the bare lid and base"),
        ("TOP", "real case from above"),
        ("REAR", "real rear corner and grain"),
        ("MAKER_ANGLE", "real left side and nose"),
        ("KEYS", "grain of the nose"),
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
        ("MAKER_ANGLE", "real leg and side outline"),
        ("REAR", "leg and notch from the rear"),
        ("LABEL", "field of the label"),
        ("EC4_UNDER", "same base on the sister unit, straight from below"),
        ("PC4_UNDER", "same base on the sister unit"),
    ],
    build=[
        "Draw the side outline of the base (BASE in this file), pull it over 106, narrow it to 102.7 at the bottom of the leg, round all outer edges with 2.0.",
        "Hollow it (wall 2.5), cut the rear opening, the notch, the label field 75 x 130.3 x 0.3 and the four screw holes.",
        "Add the four foot bosses, then turn the whole by 10.94 degrees.",
    ],
    unknown=["inside of the case: no picture of an open DJ3 was found"],
)
JACKS, RSCREW = (), (-23.53, 23.53)
RW, RH = 98.2, 37.8
PC = -(4.70 + 42.50) / 2 + PLATE  # middle of the rear panel, h from the plate
# readings on the rear plate (REAR): x to the right as you look at it, y down from the upper frame line; its edges lie at y -6.1 and 31.6
RY = lambda y: round(y - 12.75, 3)  # to the middle of the plate
RHH = lambda y: PC - RY(y)  # the same place as h from the top plate
SCY, USBC, USBS = 14.57, 18.05, (0.5, 17.6)  # screws, middle of the USB opening, middle of the socket shell
circle = lambda x, y, d, n=36: [
    [round(x + d / 2 * math.cos(2 * math.pi * i / n), 3), round(y + d / 2 * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]


def rrect(x0, y0, x1, y1, r, n=5):
    q = []
    for cx, cy, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        q += [
            [round(cx + r * math.cos(math.radians(a + 90 * i / n)), 3), round(cy + r * math.sin(math.radians(a + 90 * i / n)), 3)]
            for i in range(n + 1)
        ]
    return q


def stroke(L, w):
    """outline of a pen line with round ends"""
    L = [np.array(p, float) for p in L]
    N = []
    for i in range(len(L)):
        t = L[min(i + 1, len(L) - 1)] - L[max(i - 1, 0)]
        N.append(np.array([-t[1], t[0]]) / np.hypot(*t))
    cap = lambda c, n, s: [
        c + w / 2 * (n * math.cos(a) + s * np.array([n[1], -n[0]]) * math.sin(a))
        for a in np.linspace(math.pi / 6, math.pi * 5 / 6, 5)
    ]
    q = (
        [p + n * w / 2 for p, n in zip(L, N)]
        + cap(L[-1], N[-1], 1)
        + [p - n * w / 2 for p, n in zip(L[::-1], N[::-1])]
        + cap(L[0], -N[0], 1)
    )
    return [[round(float(a), 3), round(float(b), 3)] for a, b in q]


def glyphs(text, x0, y0, x1, y1, bold=False):
    """outlines of a printed word, stretched to its measured box (Liberation Sans, the free letterform with the widths of Arial, made a little heavier as on the photo)"""
    f = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf" % ("Bold" if bold else "Regular"), 300)
    b = f.getbbox(text, stroke_width=5)
    im = Image.new("L", (b[2] - b[0] + 20, b[3] - b[1] + 20))
    ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), text, font=f, fill=255, stroke_width=5)
    C, Hr = cv2.findContours((np.array(im) > 127).astype("u1"), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    fx, fy = (x1 - x0) / (b[2] - b[0]), (y1 - y0) / (b[3] - b[1])
    lay = lambda c: [
        [round(x0 + (float(p[0]) - 10) * fx, 3), round(y0 + (float(p[1]) - 10) * fy, 3)]
        for p in cv2.approxPolyDP(c, 1.6, True)[:, 0]
    ]
    out = []
    for i, c in enumerate(C):
        if Hr[0][i][3] < 0:
            out.append(dict(xy=lay(c), holes=[lay(C[j]) for j in range(len(C)) if Hr[0][j][3] == i]))
    return out


RT = 0.02  # thickness of the ink in the model
rink = []
rline = lambda L, w: rink.append(dict(xy=stroke([[x, RY(y)] for x, y in L], w), h=RT, at=[0, 0, 0], colour=INK))
bow = lambda cx, cy, r, a0, a1, n=6: [
    [cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))]
    for i in range(n + 1)
]
XF, YB_ = 47.95, 30.48
# the frame: four pieces, open at the maker's sign and at the two fans that cross it
rline(
    [[-24.75, 0], [-XF + 1, 0]]
    + bow(-XF + 1, 1, 1, -90, -180)
    + [[-XF, YB_ - 1]]
    + bow(-XF + 1, YB_ - 1, 1, 180, 90)
    + [[22.3, YB_]],
    0.42,
)
rline([[24.75, YB_], [XF - 1, YB_]] + bow(XF - 1, YB_ - 1, 1, 90, 0) + [[XF, 1]] + bow(XF - 1, 1, 1, 0, -90) + [[5.95, 0]], 0.42)
rline([[-22.3, 0], [-5.85, 0]], 0.42)
q = rrect(-7.72, RY(9.82), 7.72, RY(26.28), 1.3)
rink.append(dict(xy=q, holes=[rrect(-7.3, RY(10.24), 7.3, RY(25.86), 0.9)], h=RT, colour=INK))
FANV = [
    4.13,
    3.53,
    2.9,
    2.39,
    1.89,
    1.4,
    0.93,
    0.68,
    0.45,
]  # half length of each arc with its round ends: the fan that points straight up or down
FANS = [
    3.7,
    3.25,
    2.8,
    2.33,
    1.91,
    1.52,
    1.19,
    0.96,
    0.83,
    0.57,
]  # and the two that point aside, 33.6 degrees from level (their first arc 31.4)
for sx, D in ((-1, (270, 33.6, 146.4)), (1, (90, 213.6, 326.4))):
    for d in D:
        for i, hl in enumerate(FANV if d in (90, 270) else FANS):
            r = 3.98 + 1.5 * i
            a = math.degrees(max(hl - 0.23, 0.03) / r)
            c_ = d if i or d in (90, 270) else d - 2.2 * (1 if d in (33.6, 213.6) else -1)
            rline(bow(sx * 23.53, SCY, r, c_ - a, c_ + a, 8 if i < 4 else 2), 0.46)
for t, x0, y0, x1, y1, b in (("micromodul", -47.95, -4.35, -24.55, -1.35, False), ("USB", -2.78, 7.1, 2.82, 9.05, False)):
    rink += [dict(g, h=RT, colour=INK) for g in glyphs(t, x0, RY(y0), x1, RY(y1), b)]
holes = [circle(x, RY(SCY), 3.4) for x in RSCREW] + [rrect(-6.2, RY(11.3), 6.2, RY(24.8), 0.6)]
P.part(
    "rear_plate",
    "Rear plate: a printed silver metal plate that fills the rear opening",
    "panel",
    dict(
        w=photo(97.9, "REAR+CASE_D", "opening of the case 98.2", 0.2),
        d=photo(37.7, "REAR+CASE_D", "opening of the case 37.8", 0.25),
        h=est(
            1.8,
            "the edge can not be seen: its face lies 1.8 further out than the plastic panel of the enclosure on the drawing, so it most likely lies on that panel",
            0.7,
        ),
    ),
    dims=dict(
        usb_opening_w=photo(12.4, "REAR", tol=0.2),
        usb_opening_h=photo(13.5, "REAR", tol=0.2),
        usb_opening_r=photo(0.6, "DL3_REAR", "same plate on the sister unit", 0.2),
        usb_opening_middle_below_plate_top=photo(24.15, "REAR", tol=0.2),
        screws_apart=photo(47.06, "REAR", tol=0.15),
        screws_below_plate_top=photo(20.67, "REAR", tol=0.15),
        frame_line_below_plate_top=photo(6.1, "REAR", tol=0.15),
        ring_r=photo(3.98, "REAR", "first printed ring round each screw", 0.05),
        ring_step=photo(1.5, "REAR", "each next arc", 0.02),
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rrect(-48.95, -18.85, 48.95, 18.85, 0.3), holes=holes, h=1.8, at=[0, 0, -1.8])] + rink,
        c="photo",
        src="REAR+DL3_REAR",
        tol=0.2,
        base="outer face of the plate; its print is a layer of 0.02 on it",
        note="x to the right and y down as you look at it from behind",
    ),
    material="aluminium sheet, natural silver (anodised, est)",
    colour=PLATE_C,
    finish="satin silver-white, black print",
    printed=[
        dict(
            text="micromodul",
            rect=[-47.95, -4.35, -24.55, -1.35],
            size_mm=2.95,
            src="REAR",
            note="places on this plate: x from its middle, y down from the upper frame line",
        ),
        dict(text="USB", rect=[-2.78, 7.1, 2.82, 9.05], size_mm=1.9, src="REAR+DL3_REAR"),
        dict(sign="maker's name, black, bold: leave blank, never draw it", rect=[31.75, -4.6, 48.0, -1.5], src="REAR"),
        dict(
            sign="maker's sign, a fox head in an open circle: leave blank, never draw it",
            rect=[-5.25, -5.25, 5.35, 6.25],
            src="REAR",
        ),
        dict(
            sign="frame with round corners r 1.0, line 0.42; open round the maker's sign and where the fans cross it",
            rect=[-47.95, 0, 47.95, 30.48],
            src="REAR",
        ),
        dict(sign="frame round the USB opening, line 0.42, corners r 1.1", rect=[-7.5, 10.03, 7.5, 26.07], src="REAR"),
        dict(
            sign="three fans of arcs round each screw, one straight up or down, two aside at 33.6 degrees from level: r 3.98 and each 1.5 more; 10 arcs, 9 where a fan points at the frame",
            half_lengths_straight=FANV,
            half_lengths_aside=FANS,
            line_mm=0.46,
            src="REAR+DL3_REAR",
        ),
    ],
    detail=[
        "The left screw has fans pointing up, down right and down left; the right screw has them down, up left and up right.",
        "The upward fan of the left screw and the downward fan of the right one cross the frame line, which is open there.",
        "The same plate with the same print sits on DL3 and FT3.",
        "Its face is level with the rear edge of the case at the seam; the round leg below begins 1.3 further in.",
    ],
    refs=[
        ("REAR", "the whole plate on the DJ3 itself"),
        ("DL3_REAR", "print, screws and socket close up, sister unit"),
        ("FT3_REAR", "socket without a plug, sister unit"),
        ("CASE_D", "size of the opening"),
        ("CASE_O", "the bare plastic panel it replaces"),
    ],
    build=[
        "Plate 97.9 x 37.7, square to the leaning top (it leans back by 10.94 degrees).",
        "Cut the USB opening 12.4 x 13.5 and two screw holes.",
        "Black print: frame, two times three fans, USB frame, the words micromodul and USB; leave the maker's name and sign blank.",
    ],
    unknown=["thickness", "if a plastic panel lies behind it"],
)
PW, PD = 98.0, 160.0
SLOTS = [(-15.7, 0.15, 2.48, 50.78), (15.7, 0.15, 2.48, 50.78), (0.0, 42.02, 35.9, 2.55)]
P.part(
    "panel_plate",
    "Printed metal plate of the panel (cover)",
    "plate",
    dict(
        w=photo(
            PW,
            "TOP+MAKER_TOP+USED_TOP",
            "97.8 if the scale of the sister unit PC4 is used; 98.0 puts the pitches of keys, knobs and rings on 12.0, 25.0 and 26.0",
            0.2,
        ),
        d=photo(PD * CT, "TOP+MAKER_TOP+USED_TOP", "in plan; 160.0 along the face", 0.25),
        h=photo(1.0, "MAKER_ANGLE+CASE_D", "recess 1.02 deep on the drawing, and the plate is level with the rim", 0.15),
    ),
    dims=dict(
        length_along_face=photo(PD, "TOP+MAKER_TOP+USED_TOP", tol=0.2),
        below_the_rim=photo(PLATE, "TOP+REAR", "level with the rim", 0.15),
        gap_round_it=est(0.1, "recess 98.1 x 160.1 on the drawing", 0.1),
        channel_slot_w=photo(2.48, "TOP+MAKER_TOP+USED_TOP", "round ends", 0.1),
        channel_slot_l=photo(50.78, "TOP+MAKER_TOP+USED_TOP", tol=0.15),
        cross_slot_w=photo(2.55, "TOP+MAKER_TOP+USED_TOP", "round ends", 0.1),
        cross_slot_l=photo(35.9, "TOP+MAKER_TOP+USED_TOP", tol=0.15),
    ),
    look=dict(type="plate"),
    material="aluminium sheet, natural silver (anodised, est)",
    colour=PLATE_C,
    finish="satin silver, very fine brushed lines, black print; warm or cold white by the light",
    detail=[
        "Lies in the recess of the lid, level with its rim.",
        "Openings for 12 shafts, 20 keys, 16 lamps and three fader slots with round ends.",
        "No screws or rivets can be seen: it is glued in (est).",
        "Bare bright metal shows at the edge of the slots (FT3_TOP, sister unit).",
    ],
    refs=[
        ("TOP", "outline, openings, printing"),
        ("MAKER_TOP", "the same, maker's photo"),
        ("USED_TOP", "a used unit"),
        ("CLOSE", "surface and print close up"),
        ("FT3_TOP", "slot edges on the sister unit, 4160 px"),
    ],
    build=[
        "One sheet on the slope, openings from assembly.json, printing from dossier.json.",
        "Round the ends of the three slots.",
        "Brushed look: very fine lines in y (front to back), roughness about 0.4, silver metal.",
    ],
    unknown=["how it is fixed (glued, est)"],
)
P.part(
    "case_screw",
    "Case screw (one of 4 from below)",
    "screw",
    dict(
        dia=photo(5.5, "PC4_UNDER+EC4_UNDER", "head", 0.4),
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
        src="PC4_UNDER",
        tol=0.4,
        base="end of the thread",
    ),
    material="steel, plated",
    colour="#b9bcbf",
    finish="bright, cross slot",
    refs=[
        ("PC4_UNDER", "four silver screws in their holes, sister unit"),
        ("CASE_O", "the four screws of the enclosure"),
        ("EC4_UNDER", "same screws on the sister unit"),
        ("CASE_D", "places"),
    ],
    build=["Pan head with a cross slot, sunk in the 7.3 holes of the base."],
    unknown=["length of the thread"],
)
P.part(
    "rear_screw",
    "Rear plate screw (one of 2): button head with hexagon socket",
    "screw",
    dict(dia=photo(5.7, "REAR+DL3_REAR", "head; an M3 button head has 5.7", 0.25), h=est(9.0, "length can not be seen", 3.0)),
    dims=dict(
        head_h=est(1.65, "standard M3 button head; looks right in DL3_REAR", 0.3),
        socket_across_flats=photo(2.2, "DL3_REAR", "an M3 button head has 2.0", 0.3),
        thread_dia=est(3.0, "usual thread for this head", 0.3),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[3.0, 7.35]),
            dict(rz=[[0.01, 7.35], [2.8, 7.35], [2.85, 7.55], [2.7, 7.95], [2.35, 8.4], [1.8, 8.75], [1.2, 8.95], [0.01, 9.0]]),
            dict(
                xy=[
                    [round(1.22 * math.cos(math.radians(60 * i + 30)), 3), round(1.22 * math.sin(math.radians(60 * i + 30)), 3)]
                    for i in range(6)
                ],
                h=2.0,
                at=[0, 0, 7.95],
                cut=True,
            ),
        ],
        c="photo",
        src="REAR+DL3_REAR",
        tol=0.3,
        base="end of the thread",
    ),
    material="stainless steel (est)",
    colour="#b9b2a8",
    finish="bright polished dome, warm reflections, dark socket",
    refs=[
        ("REAR", "both screws on the DJ3"),
        ("DL3_REAR", "close up on the sister unit"),
        ("FT3_REAR", "same screws on the sister unit"),
    ],
    build=["Dome head 5.7 x 1.65 with a hexagon socket, standing on the rear plate."],
    unknown=["what they hold inside (most likely the board with the socket)"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        dia=photo(7.8, "PC4_UNDER+EC4_UNDER+CASE_D", "fills the 8.0 recess of the boss", 0.4),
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
        ("PC4_UNDER", "feet on the sister unit PC4"),
        ("CASE_D", "place and size of the bosses"),
        ("EC4_LEFT", "feet on the desk, sister unit"),
        ("ROW", "foot under the front corner of the DJ3"),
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
    groove.append(dict(cyl=[1.15, 10.6], at=[round(5.32 * math.sin(a), 3), round(-5.32 * math.cos(a), 3), 5.4], cut=True))
rib = [
    [-0.3, 18.25],
    [-3.3, 18.2],
    [-4.55, 17.6],
    [-5.25, 16.6],
    [-5.4, 15.4],
    [-5.42, 12.0],
    [-5.42, 6.5],
    [-5.4, 4.4],
    [-5.0, 4.4],
    [-4.8, 8.0],
    [-4.6, 15.8],
    [-3.2, 17.2],
    [-0.3, 17.6],
]
for pid, nm, prof_, rc, col, h_, more in (
    (
        "knob",
        "Rubber knob with a white line (filter and EQ)",
        KNOB,
        "#f1f2f0",
        "white",
        photo(18.14, "TOP+MAKER_TOP+USED_TOP+MAKER_ANGLE", "top above the metal plate", 0.3),
        dict(
            motion=dict(
                kind="rotate",
                axis="z",
                range_deg=est(270, "the printed ring is open at the bottom from about 143 degrees on each side; usual pot", 20),
            )
        ),
    ),
    (
        "encoder_knob",
        "Rubber knob of the four encoders, all black",
        ENCK,
        RUBBER,
        "black",
        photo(17.8, "MAKER_TOP+USED_TOP+MAKER_ANGLE", "top above the metal plate", 0.5),
        dict(
            motion=dict(
                kind="rotate and press",
                axis="z",
                endless=True,
                travel_mm=est(0.5, "usual encoder with a push switch; the manual names push functions for all four", 0.3),
            )
        ),
    ),
):
    P.part(
        pid,
        nm,
        "knob",
        dict(dia=photo(round(2 * max(r for r, h in prof_), 2), "TOP+MAKER_TOP+MAKER_ANGLE", "ring at the foot", 0.25), h=h_),
        dims=dict(
            body_dia_bottom=photo(round(2 * 5.23 * 0.98, 2), "TOP+MAKER_TOP", "just above the ring", 0.25),
            body_dia_top=photo(round(2 * 4.9 * 1.026, 2), "TOP+MAKER_TOP", "at 15.6 above the plate", 0.25),
            gap_to_plate=photo(1.7, "MAKER_ANGLE+REAR", "the ring at the foot stands clear of the plate", 0.4),
            grooves=5,
            groove_w=est(
                1.1, "same knob as on the sister unit PC4, read there on 2000 px photos; seen here in REAR and CLOSE", 0.25
            ),
            rib_w=photo(1.25, "MAKER_TOP+TOP", f"{col} rib over the top and down the side", 0.15),
            rib_out=photo(0.4, "MAKER_TOP", "it stands out of the body at the top edge", 0.2),
            opening_dia=est(6.9, "hole in the metal plate, read on the sister unit PC4", 0.5),
        ),
        look=dict(type="knob", style="pointer", cap_color=RUBBER, body_color=RUBBER, pointer_color=rc),
        profile=dict(
            kind="solids",
            solids=[dict(rz=prof_)]
            + groove
            + [
                dict(rz=[[0.01, 1.4], [3.3, 1.4], [3.3, 6.0], [0.01, 6.0]], cut=True),
                dict(side=[[a, round(b - 18.14 + float(h_), 3)] for a, b in rib], w=1.25, colour=rc),
            ],
            c="photo",
            src="TOP+MAKER_TOP+MAKER_ANGLE",
            tol=0.2,
            base="face of the metal plate",
            rz=prof_,
        ),
        material=f"soft rubber with a moulded {col} rib",
        colour=RUBBER,
        finish="dead matt, slightly dusty"
        + ("; the rib is white" if col == "white" else "; the rib is black too, seen only by its shadow"),
        detail=[
            "Slightly conical body with a rounded top edge and a wider ring at the foot.",
            "Five flutes at 60 degree steps, the sixth place is taken by the rib.",
            "The rib starts at the middle of the top, bends over the edge and runs down to the ring.",
            "The knob does not touch the plate.",
        ],
        mount="push fit on the shaft",
        refs=[
            ("TOP", "plan and side"),
            ("MAKER_TOP", "plan, maker's photo"),
            ("MAKER_ANGLE", "side outline"),
            ("REAR", "flutes, ring at the foot, side view"),
            ("CLOSE", "close up"),
            ("DL3_REAR", "ring at the foot close up, sister unit"),
        ],
        build=[
            "Revolve the outline (radius, height above the plate).",
            "Cut five flutes 1.1 wide.",
            f"Lay the {col} rib 1.25 wide over the top and down the side.",
        ],
        unknown=["shaft end inside the knob"],
        **more,
    )
P.part(
    "pot_shaft",
    "Shaft of pot or encoder, seen under the knob",
    "other",
    dict(dia=est(6.0, "usual shaft; 6.1 was read on the sister unit PC4", 0.3), h=est(8.0, "it ends inside the knob", 3.0)),
    look=dict(type="shaft"),
    material="plastic or metal",
    colour="#2a2b2d",
    finish="only a dark spot under the knob",
    refs=[("REAR", "gap under the knobs"), ("MANUAL", "8 pots and 4 encoders from ALPS")],
    build=["Plain cylinder from below the plate into the knob."],
    unknown=["type of pot and encoder", "shape of the shaft end"],
)
KEYRZ = [[4.62, -1.5], [4.62, 1.05], [4.55, 1.3], [4.3, 1.5], [0.01, 1.5]]
KEYC = dict(
    black=("#161617", "5: function groups of the encoders"),
    grey=(GREY, "10: two cue, two sync and six play and cue keys"),
    blue=(BLUE, "4: bend back and forward"),
    red=(RED, "1: shift"),
)
for c, (col, what) in KEYC.items():
    P.part(
        f"key_{c}",
        f"Round key cap, {c} ({what})",
        "button",
        dict(
            dia=photo(9.25, "TOP+MAKER_TOP+USED_TOP", tol=0.15),
            h=photo(1.5, "TOP+USED_TOP+MAKER_ANGLE", "top above the metal plate; 1.2 to 1.7 in single readings", 0.4),
        ),
        dims=dict(
            opening_dia=est(
                9.6, "hole in the metal plate, as read on the sister unit PC4; the dark line round the keys fits", 0.25
            ),
            top_edge_r=photo(0.4, "MAKER_TOP+KEYS", tol=0.2),
        ),
        look=dict(type="button", style="round", cap_color=col),
        profile=dict(kind="revolve", rz=KEYRZ, base="face of the metal plate", c="photo", src="TOP+MAKER_TOP", tol=0.3),
        material="plastic, coloured through",
        colour=col,
        finish=(
            "flat top with fine sparkle grain, smooth edge, no print"
            if c != "black"
            else "flat matt black top, soft shine on the edge, no print"
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "usual tact switch", 0.3)),
        refs=[
            ("MAKER_TOP", "plan and colour"),
            ("TOP", "plan and edge"),
            ("KEYS", "colour and grain") if c != "black" else ("ENC", "black keys close up"),
            ("USED_TOP", "a used unit"),
        ]
        + ([("DL3_KEYS", "the same keys close up, sister unit")] if c != "black" else [("CLOSE", "close up")]),
        build=["Flat round cap 9.25 with a small rounded edge, 1.5 above the plate."],
        same_as=None if c == "black" else "key_black",
        unknown=["switch under it"],
    )
LEDZ = [[1.5, -4.0], [1.5, 0.2], [1.42, 0.62], [1.2, 1.05], [0.85, 1.38], [0.45, 1.56], [0.01, 1.62]]
for id_, nm, on, off, src in (
    ("led_green", "Green 3 mm LED (11)", "#4dff3a", "#147a38", "CLOSE"),
    ("led_red", "Red 3 mm LED (4)", "#ff3a14", "#8f0f12", "KEYS"),
    ("led_yellow", "Yellow 3 mm LED (1): system mode", "#ffd21a", "#8d7a1c", "KEYS"),
):
    P.part(
        id_,
        nm,
        "led",
        dict(
            dia=photo(3.0, "MAKER_TOP+TOP+USED_TOP", "fits the usual 3 mm LED", 0.15),
            h=est(1.62, "dome above the plate as read on the sister unit PC4; the domes in ENC and KEYS look the same", 0.4),
        ),
        dims=dict(opening_dia=est(3.2, "hole for a 3 mm LED", 0.2)),
        look=dict(type="led", light=on, cap_color=off),
        profile=dict(kind="revolve", rz=LEDZ, base="face of the metal plate", c="photo", src=src, tol=0.4),
        light=dict(colour=on, where="the whole dome", unlit=off),
        material="clear tinted epoxy",
        colour=off,
        finish="glossy dome, clear tinted; one bright spot of light in it"
        + ("; lit it looks yellow-white in the middle" if id_ != "led_yellow" else ""),
        refs=[
            (src, "close up"),
            ("MAKER_TOP", "places and unlit colour"),
            ("NIGHT", "lit lamps in the dark"),
            ("MANUAL", "what it shows"),
        ],
        build=["Half ball of a 3 mm LED standing out of the plate."],
        unknown=["exact height", "the yellow lamp when lit: no picture"] if id_ == "led_yellow" else ["exact height"],
    )
# fader cap: four hollow sides that lean outward to the foot, and a dished top
CTX, CTY, CFX, CFY, CH = 5.75, 3.8, 6.2, 4.5, 11.8  # half sizes at the top and at the foot, and the height


CAPW = [[-CFX, 0.5], [-CTX, CH], [CTX, CH], [CFX, 0.5]]
CAPN = [[-CFY, 0.5], [-CTY, CH], [CTY, CH], [CFY, 0.5]]
SAG, DISH = 0.45, 0.5  # how deep the four sides and the top are hollowed
bowl = [[0.01, 0.0], [9.0, 0.0]] + [
    [round(r, 2), round(CH - DISH + DISH * (r / 6.6) ** 2, 3)] for r in (9.0, 7.5, 6.6, 5.5, 4.4, 3.3, 2.2, 1.1, 0.01)
]
cap = [dict(pts=CAPW, d=2 * CFY + 4, within=[dict(side=CAPN, w=30), dict(rz=bowl)], round=0.7)]
for a, foot, half in (("x", CFX, CFX - CTX), ("y", CFY, CFY - CTY)):
    t = math.atan(half / (CH - 0.5))
    long_ = (CFY if a == "x" else CFX) - 1.0  # half the length of the hollow
    R = (long_**2 + SAG**2) / 2 / SAG
    for s_ in (-1, 1):
        out = s_ * (
            foot + (R - SAG) * math.cos(t) + 3 * math.sin(t)
        )  # the cylinder stands along the leaning side, 3 below its foot
        up, lean = 0.5 + (R - SAG) * math.sin(t) - 3 * math.cos(t), -s_ * math.sin(t)
        cap.append(
            dict(
                cyl=[round(2 * R, 2), 20.0],
                at=[round(out, 3) if a == "x" else 0, round(out, 3) if a == "y" else 0, round(up, 3)],
                axis=[round(lean, 5) if a == "x" else 0, round(lean, 5) if a == "y" else 0, round(math.cos(t), 5)],
                cut=True,
            )
        )
P.part(
    "fader_cap",
    "Fader cap, the same on both channel faders and on the crossfader",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(2 * CFX, "TOP+MAKER_TOP+MAKER_ANGLE", "long side at the foot", 0.4),
            d=photo(2 * CFY, "TOP+MAKER_TOP+MAKER_ANGLE", "short side at the foot", 0.4),
            h=photo(CH, "TOP+MAKER_TOP+MAKER_ANGLE", "top corners above the plate", 0.5),
            color="#141415",
            finish="satin",
            line=False,
        )
    ),
    dims=dict(
        top_w=photo(2 * CTX, "TOP+MAKER_TOP+MAKER_ANGLE", "over the corners", 0.3),
        top_d=photo(2 * CTY, "TOP+MAKER_TOP+MAKER_ANGLE", "over the corners", 0.3),
        hollow_sides=photo(0.45, "TOP+FT3_TOP", "each of the four sides is hollow by this much in its middle", 0.15),
        hollow_top=est(0.5, "the top is dished: seen in FT3_TOP and KEYS, depth not measured", 0.3),
        corner_r=photo(0.9, "TOP+FT3_TOP", tol=0.3),
        gap_to_plate=est(0.5, "the cap runs free over the plate; its lower edge lies in shadow", 0.4),
    ),
    look=dict(type="channel_fader"),
    profile=dict(kind="solids", solids=cap, c="photo", src="TOP+MAKER_TOP+MAKER_ANGLE+FT3_TOP", tol=0.4, base="top plate"),
    material="plastic or hard rubber (est)",
    colour="#141415",
    finish="satin black with soft highlights along the rounded top edge; no line on it",
    motion=dict(kind="slide", travel_mm=est(45, "channel slots 50.8 long minus the lever; crossfader slot 35.9: about 30", 2)),
    detail=[
        "Four hollow sides that lean outward to the foot, four rounded corner ribs, a dished top.",
        "No white line: that is the normal cap (maker's photos, bonedo, Digital DJ Tips and the sister unit FT3).",
        "The used unit (USED_* photos) carries other caps, angular with a white line, 12.2 x 10: not original, or a later change. Its two Filter knobs are other ones too: wider, with fine ribs at the foot. Do not copy them.",
    ],
    refs=[
        ("FT3_TOP", "best close up of the shape, sister unit"),
        ("FT3_SIDE", "from the side, sister unit"),
        ("TOP", "on the DJ3 from above"),
        ("MAKER_ANGLE", "on the DJ3 at an angle"),
        ("KEYS", "crossfader cap close up"),
        ("MAKER_TOP", "plan"),
    ],
    build=[
        "Outline 12.4 x 9.0 with hollow sides at the foot, 11.5 x 7.6 at the top, 11.8 high.",
        "Dish the top by 0.5 and round all edges by 0.6.",
    ],
    unknown=["how deep the top is dished"],
)
P.part(
    "slide_pot",
    "Slide pot below the plate, seen only as a dark slot",
    "other",
    dict(
        w=est(9.0, "body of a small ALPS slide pot", 2.0),
        d=est(60.0, "45 mm of travel plus the ends", 4.0),
        h=est(7.0, "body of a small slide pot", 2.0),
    ),
    dims=dict(lever_w=est(4.0, "hidden by the cap", 1.5), lever_t=est(1.2, "usual metal lever", 0.4)),
    look=dict(type="fader"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[9.0, 60.0, 7.0], r=0.4, at=[0, 0, -7.0]), dict(box=[1.5, 48.0, 0.2], at=[0, 0, 0.0], colour="#050506")],
        c="est",
        src="MANUAL",
        tol=2.0,
        base="its own upper face, 3.6 below the top plate",
    ),
    material="steel cover, plastic lever",
    colour="#26282a",
    finish="dark in the slot; FT3_TOP shows a bright metal edge and small parts in it",
    refs=[("FT3_TOP", "a look into the slots, sister unit"), ("USED_FADERS", "slots on the DJ3"), ("MANUAL", "faders from ALPS")],
    build=["Dark body under the slot; nothing else can be seen."],
    unknown=["ALPS type number", "lever"],
)
P.part(
    "usb_b",
    "USB type B socket, turned by 90 degrees",
    "socket",
    dict(
        w=photo(10.8, "DL3_REAR+EC4_REAR", "metal shell, sister units", 0.3),
        hgt=photo(12.0, "DL3_REAR+EC4_REAR", "metal shell, sister units", 0.4),
        h=est(16.0, "usual depth of this socket", 1.0),
    ),
    dims=dict(
        plug_opening_w=photo(8.3, "DL3_REAR", tol=0.4),
        plug_opening_h=photo(9.0, "DL3_REAR", tol=0.4),
        tongue_w=photo(3.2, "DL3_REAR+EC4_REAR", tol=0.4),
        tongue_h=photo(5.6, "DL3_REAR+EC4_REAR", tol=0.4),
        recess=photo(
            0.7, "REAR+DL3_REAR", "front of the shell behind the face of the plate: two pictures from different sides", 0.6
        ),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[10.8, 12.0, 16.0], r=0.3, at=[0, 0, -16.7], colour="#cbbd9c", metal=True),
            dict(
                xy=[[4.15, -4.5], [4.15, 4.5], [-2.4, 4.5], [-4.15, 2.8], [-4.15, -2.8], [-2.4, -4.5]],
                h=12.0,
                at=[0, 0, -10.2],
                cut=True,
            ),
            dict(box=[3.2, 5.6, 8.0], r=0.2, at=[0.3, 0, -10.2], colour="#e9e9e6"),
        ],
        c="photo",
        src="DL3_REAR+EC4_REAR",
        tol=0.4,
        base="face of the rear plate",
    ),
    standard="usb-b-receptacle",
    material="plated steel shell, white insulator, gold contacts",
    colour="#cbbd9c",
    finish="dull silver, warm in these photos; white inside",
    detail=[
        "The two cut corners of the plug opening are on the left, seen from behind; the tongue stands upright.",
        "A dark gap shows left of and below the shell: the opening of the plate is larger than the shell and not in line with it.",
    ],
    refs=[
        ("REAR", "on the DJ3, with a plug in it"),
        ("DL3_REAR", "close up on the sister unit"),
        ("FT3_REAR", "free socket on the sister unit"),
        ("EC4_REAR", "same socket straight on"),
    ],
    build=[
        "Shell 10.8 x 12.0, 0.7 behind the face of the plate.",
        "White insulator with the opening of the B plug, two corners cut on the left.",
        "White tongue 3.2 x 5.6.",
    ],
    unknown=["exact depth of the tongue", "its middle to better than 0.4"],
)
# label: read in LABEL (px), laid flat on its four corners; size as on the sister unit PC4 (65.1 x 90.4; here only its proportion can be read: 0.727 against 0.720)
LH = cv2.getPerspectiveTransform(
    np.array([[12, 224], [795, 216], [817, 1311], [15, 1314]], "f4"), np.array([[0, 0], [65.1, 0], [65.1, 90.4], [0, 90.4]], "f4")
)


def lp(x, y):
    v = LH @ [x, y, 1.0]
    return round(float(v[0] / v[2]), 1), round(float(v[1] / v[2]), 1)


LABEL = [  # words, left end, baseline, right end in the photo, height of a capital in mm
    ("System mode:", 41, 302, 226, 2.6),
    ("(hold both gray cue buttons for 1 sec to enter/leave)", 235, 296, 776, 2.1),
    ("- set midi channel by pushing one of the two FX select buttons,", 47, 344, 695, 2.1),
    ("the green FX leds above show the current selected channel 1 to 4", 60, 386, 732, 2.1),
    ("(channel 4 is used for the current TRAKTOR setup file)", 60, 424, 622, 2.1),
    ("- press both L.Deck & R.Deck buttons to reset settings (factory reset)", 47, 466, 755, 2.1),
    ("Special functions:", 41, 543, 273, 2.6),
    ("- press both L.Deck & R.Deck buttons to get TRAKTOR's monitor state", 48, 585, 775, 2.1),
    ("- hold both L.Deck & R.Deck buttons for about 2 seconds to send the", 48, 626, 762, 2.1),
    ("current values of all EQ & filter pots", 62, 669, 436, 2.1),
    ("- hold shift and press play/sync buttons to select deck A,B,C,D", 48, 709, 690, 2.1),
    ("- hold shift and turn/move any encoder/pot/fader for second function", 48, 750, 777, 2.1),
    ("- hold shift and press any button for second function", 48, 791, 595, 2.1),
    ("HV:MMDJ3D1A", 97, 884, 335, 2.0),
    ("SV:MMDJ3S02", 101, 932, 328, 2.0),
    ("SN: and six digits (differs from unit to unit)", 478, 906, 689, 2.4),
    ("This device complies with Part 15 of the FCC Rules.", 41, 1037, 576, 2.1),
    ("Operation is subject to the following two conditions:", 41, 1078, 588, 2.1),
    ("(1) this device may not cause harmful interference, and", 41, 1118, 627, 2.1),
    ("(2) this device must accept any interference received,", 41, 1160, 600, 2.1),
    ("including interference that may cause undesired Operations.", 41, 1202, 683, 2.1),
    ("For home or studio use", 41, 1243, 285, 2.1),
    ("Made in Germany by Faderfox", 101, 1299, 711, 1.8),
]
seg = lambda x0, y0, x1, y1: [*lp(x0, y0), *lp(x1, y1)]
LINES = [seg(30, 489, 770, 481), seg(35, 802, 777, 796), seg(33, 976, 782, 971)]
FRAMES = [seg(57, 822, 375, 954), seg(425, 817, 744, 951)]
lab = [dict(box=[65.1, 90.4, 0.1], r=1.6)]
ink = lambda x0, y0, x1, y1: dict(
    box=[round(abs(x1 - x0), 2), round(abs(y1 - y0), 2), 0.02],
    at=[round((x0 + x1) / 2 - 32.55, 2), round((y0 + y1) / 2 - 45.2, 2), 0.1],
    colour="#2a2a2b",
)
level = lambda q: [q[0], (q[1] + q[3]) / 2 - 0.13, q[2], (q[1] + q[3]) / 2 + 0.13]
lab += [ink(*level(q)) for q in LINES + [seg(41, 308, 226, 307), seg(41, 549, 273, 547)]]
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
    "Label on the underside",
    "label",
    dict(
        w=est(
            65.1,
            "size of the label on the sister units PC4 and EC4; the DJ3 photo has the same proportion and leaves the same border in the 75 wide field",
            0.8,
        ),
        d=est(90.4, "as the width", 1.0),
        h=est(0.1, "usual label", 0.05),
    ),
    dims=dict(corner_r=photo(1.6, "LABEL", tol=0.4), proportion=photo(0.727, "LABEL", "width by length", 0.015)),
    look=dict(type="label"),
    profile=dict(kind="solids", solids=lab, c="photo", src="LABEL", tol=0.6, base="floor of the label field"),
    material="silvery film, black print",
    colour="#b9b6af",
    finish="silver-grey satin with a slight metal sheen",
    printed=[
        dict(text=t, x0=lp(a, b)[0], baseline=lp(a, b)[1], x1=lp(c, b)[0], size_mm=d, c="photo", src="LABEL", tol=0.5)
        for t, a, b, c, d in LABEL
    ]
    + [
        dict(sign="lines under both titles", rects=[seg(41, 306, 226, 309), seg(41, 547, 273, 550)], src="LABEL"),
        dict(sign="three lines over the whole width, 0.26 thick", lines=LINES, src="LABEL"),
        dict(
            sign="two frames with round corners r 1.0, line 0.24: versions on the left, serial number on the right",
            rects=FRAMES,
            src="LABEL",
        ),
        dict(sign="CE sign", rect=seg(683, 1008, 775, 1074), src="LABEL"),
        dict(sign="crossed-out bin", rect=seg(685, 1095, 775, 1187), src="LABEL"),
    ],
    detail=[
        "Narrow geometric letters (like Futura Condensed) for the lines, Arial for versions and serial number, a wide heavy face for the last line; both titles are underlined.",
        "You read it from below with the rear edge of the unit up.",
    ],
    refs=[
        ("LABEL", "the whole label on a DJ3, readable"),
        ("PC4_UNDER", "same kind of label on the sister unit"),
        ("EC4_UNDER", "size on the sister unit"),
    ],
    build=[
        "Thin sheet with round corners in the shallow field of the underside.",
        "Its print: see printed (places from its upper left corner).",
    ],
    unknown=["its size by itself: no ruler in the photo", "exact typefaces"],
)
coil = [[52 * math.cos(t * 0.35) * (1 - 0.003 * t), 30 * math.sin(t * 0.35), 2 + 0.09 * t] for t in range(0, 70)]
P.part(
    "usb_cable",
    "Supplied USB cable with an angled B plug",
    "cable",
    dict(dia=est(4.5, "usual USB cable; no picture of the supplied one", 1.0), h=est(10.0, "height of the coil", 3.0)),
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
        c="est",
        src="MANUAL",
        tol=5.0,
        base="desk",
    ),
    material="PVC cable, moulded plugs",
    colour="#17181a",
    finish="satin black",
    refs=[
        ("MANUAL", "package contents: USB cable with angle plug"),
        ("DX3_CABLE", "a black cable beside the sister unit (straight plugs)"),
        ("REAR", "a straight plug in the socket"),
    ],
    build=["Loose accessory, not shown in the normal view."],
    unknown=["length, plug shape: no picture of the angled one"],
)

# ---- 6. PLACES ---------------------------------------------------------------------------------------------------------------------
P.place("case_top", "case_top", hw, hd, zl)
P.place("case_bottom", "case_bottom", hw, hd, zb, parent="case_top")
SR = 0.0  # face of the rear plate: solved in REAR on marks of both plates, s -0.1 +- 0.2 and parallel to 0.1 (the plastic panel of the PC4 lies at 1.82)
yr, zr = YY(SR, PLATE - PC), ZZ(SR, PLATE - PC)
P.place(
    "rear_plate",
    "rear_plate",
    hw,
    photo(
        yr,
        "REAR",
        "middle of its outer face: level with the rear edge of the case at the seam, solved on 25 marks of both plates",
        0.3,
    ),
    photo(zr, "REAR+CASE_D", "middle of its outer face", 0.3),
    axis=OUT,
    parent="case_bottom",
)
P.place("panel_plate", "panel_plate", X(0), photo(PY(0), "TOP+CASE_D", tol=0.2), H0 - 1.0, parent="case_top")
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
T3 = "TOP+MAKER_TOP+USED_TOP"
ENC4 = (
    ("tree", -37.5, "Tree", "List / Load", "Browse encoder: track list and tree, push to load"),
    ("mix", -12.5, "Monitor Mix", "Seek / Cues", "Seek encoder, monitor mix"),
    ("vol", 12.5, "Monitor Vol", "Pitch / Key", "Key and pitch encoder, monitor volume"),
    ("master", 37.5, "Master", "Loop", "Loop encoder, master volume"),
)
for i, x_, up_, lo_, nm in ENC4:
    x, y = at(x_, -67.4, T3, "middle of its printed ring; 25.0 apart", 0.1)
    P.put(
        "encoder_knob",
        f"enc.{i}",
        (x, y),
        "encoders",
        nm,
        label=lo_,
        sublabel=up_,
        manual_ref="page 4, upper four multifunctional encoders",
    )
    P.place("pot_shaft", f"shaft.enc.{i}", x, y, -4.0, on_top=True, parent="case_top")
for side, x_ in (("left", -37.5), ("right", 37.5)):
    for i, y_ in (("Filter", -38.95), ("High", -12.95), ("Mid", 13.05), ("Low", 39.05)):
        x, y = at(x_, y_, T3, "middle of its printed ring; 26.0 apart", 0.1)
        P.put(
            "knob",
            f"{side}.{i.lower()}",
            (x, y),
            f"channel_{side}",
            f"{i} knob, {side} deck",
            label=i,
            scale=dict(
                marks=1, from_deg=-143, to_deg=143, note="printed ring, open at the bottom, with a small triangle at the middle"
            ),
            manual_ref="page 4, " + ("Filter frequency" if i == "Filter" else "EQ " + i),
        )
        P.place("pot_shaft", f"shaft.{side}.{i.lower()}", x, y, -4.0, on_top=True, parent="case_top")
key = lambda c, i, x, y, grp, nm, lab_=None, **kw: P.put(
    f"key_{c}", i, at(x, y, T3, tol=0.12), grp, nm, **(dict(label=lab_) if lab_ else {}), **kw
)
key("black", "sel.fx13", -25.2, -53.05, "select", "FX 1 / 3 select key", "FX", manual_ref="page 4, FX 1 / 3 button")
key("black", "sel.fx24", 25.2, -53.05, "select", "FX 2 / 4 select key", "FX", manual_ref="page 4, FX 2 / 4 button")
key("black", "sel.ldeck", -12.7, -46.1, "select", "Left deck select key", "L.Deck", manual_ref="page 4, L.Deck button")
key("black", "sel.rdeck", 12.7, -46.1, "select", "Right deck select key", "R.Deck", manual_ref="page 4, R.Deck button")
key("black", "sel.global", 0.0, -38.9, "select", "Global select key", "Global", manual_ref="page 4, Global button")
key(
    "grey",
    "cue.left",
    -22.75,
    -36.15,
    "channel_left",
    "Prelisten key, left deck",
    "Cue",
    manual_ref="page 4, Prelisten; both together 1 s: system mode",
)
key(
    "grey",
    "cue.right",
    22.75,
    -36.15,
    "channel_right",
    "Prelisten key, right deck",
    "Cue",
    manual_ref="page 4, Prelisten; both together 1 s: system mode",
)
for side, xs, a_, c_ in (("left", (-37.75, -25.75, -13.75), "A", "C"), ("right", (18.5, 30.5, 42.5), "B", "D")):
    g = f"deck_{side}"
    key(
        "grey",
        f"{side}.sync",
        xs[0],
        57.6,
        g,
        f"Sync key, {side} deck",
        "Sync",
        sublabel=a_,
        manual_ref=f"page 4, Sync; with shift: deck {a_}",
    )
    key(
        "blue",
        f"{side}.bend_back",
        xs[1],
        57.6,
        g,
        f"Bend backward key, {side} deck",
        manual_ref="page 4, Bend backward; with shift: FX slot 1",
    )
    key(
        "blue",
        f"{side}.bend_fwd",
        xs[2],
        57.6,
        g,
        f"Bend forward key, {side} deck",
        manual_ref="page 4, Bend forward; with shift: FX slot 2",
    )
    key(
        "grey",
        f"{side}.play",
        xs[0],
        70.1,
        g,
        f"Play key, {side} deck",
        "Play",
        sublabel=c_,
        manual_ref=f"page 4, Play / pause; with shift: deck {c_}",
    )
    key(
        "grey",
        f"{side}.cue",
        xs[1],
        70.1,
        g,
        f"Cue play key, {side} deck",
        "Cue",
        manual_ref="page 4, Cue play; with shift: FX slot 3",
    )
    key(
        "grey",
        f"{side}.cup",
        xs[2],
        70.1,
        g,
        f"Cue pause (Cup) key, {side} deck",
        "Cup",
        manual_ref="page 4, Cup; with shift: FX slot 4",
    )
key("red", "shift", 0.0, 63.8, "shift", "Shift key", "Shift", manual_ref="page 4, Hold shift button for 2nd functions")
led = lambda c, i, x, y, grp, nm, lab_: P.put(
    f"led_{c}", f"led.{i}", at(x, y, T3, tol=0.1), grp, nm, label=lab_, manual_ref="page 4"
)
for n_, x_, y_ in ((1, -25.2, -66.15), (3, -25.2, -61.6), (2, 25.2, -66.15), (4, 25.2, -61.6)):
    led("green", f"fx{n_}", x_, y_, "select", f"FX {n_} lamp", str(n_))
led("green", "ldeck", -6.55, -52.3, "select", "Left deck lamp", "L.Deck")
led("green", "rdeck", 6.55, -52.3, "select", "Right deck lamp", "R.Deck")
led("green", "global", 0.0, -47.5, "select", "Global lamp", "Global")
for side, x_, a_, c_ in (("left", -45.6, "A", "C"), ("right", 10.5, "B", "D")):
    led("green", f"{side}.sync", x_, 54.9, f"deck_{side}", f"Sync lamp, {side} deck", "Sync")
    led("red", f"{side}.{a_}", x_, 61.5, f"deck_{side}", f"Deck {a_} lamp", a_)
    led("red", f"{side}.{c_}", x_, 66.05, f"deck_{side}", f"Deck {c_} lamp", c_)
    led("green", f"{side}.play", x_, 72.85, f"deck_{side}", f"Play lamp, {side} deck", "Play")
led("yellow", "sys", 0.0, 55.05, "shift", "System lamp", "Sys")
for side, x_, cy_ in (("left", -15.7, -11.6), ("right", 15.7, 4.0)):
    P.put(
        "fader_cap",
        f"{side}.fader",
        (
            photo(X(x_), T3, "middle of its slot", 0.1),
            photo(PY(cy_), "TOP", "where the cap stands in the picture TOP; it may stand anywhere on its way", 0.4),
        ),
        f"channel_{side}",
        f"Volume fader, {side} deck",
        slot=dict(x=X(x_), y0=PY(-25.24), y1=PY(25.54), w=2.48),
        manual_ref="page 4, Deck volume",
    )
    P.place("slide_pot", f"slide_pot.{side}", X(x_), est(PY(0.15), "below its slot", 1.0), -3.7, on_top=True, parent="case_top")
P.put(
    "fader_cap",
    "crossfader",
    (
        photo(X(-0.36), "TOP", "where the cap stands in the picture TOP; it may stand anywhere on its way", 0.3),
        photo(PY(42.02), T3, "middle of its slot", 0.1),
    ),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=PY(42.02), x0=X(-17.95), x1=X(17.95), w=2.55),
    manual_ref="page 4, Crossfader",
)
P.place(
    "slide_pot",
    "slide_pot.cross",
    X(0),
    est(PY(42.02), "below its slot; the crossfader's body is shorter (about 45)", 1.0),
    -3.7,
    rot=90,
    on_top=True,
    parent="case_top",
)


def rear(part, id, x, h, name, tol=0.2, **kw):
    P.put(
        part,
        id,
        (photo(X(x), "REAR+DL3_REAR", tol=tol), photo(ZZ(SR, PLATE - h), "REAR+DL3_REAR", tol=tol + 0.1)),
        "rear",
        name,
        face="rear",
        face_y=round(YY(SR, PLATE - h), 3),
        tilt_deg=round(-LEAN, 2),
        **kw,
    )


rear("usb_b", "rear.usb", -USBS[0], RHH(USBS[1]), "USB, data and power (the word USB is printed above it: see rear_plate)", 0.4)
back = lambda h, d: (YY(SR, PLATE - h) + d * CT, ZZ(SR, PLATE - h) - d * ST)
for i, x in zip(("left", "right"), RSCREW):
    y, z = back(RHH(SCY), 7.35)
    P.place(
        "rear_screw",
        f"rear_screw.{i}",
        photo(X(x), "REAR", tol=0.15),
        photo(y, "REAR", "end of the thread; the head stands on the plate", 0.3),
        photo(z, "REAR", tol=0.3),
        axis=OUT,
        parent="rear_plate",
    )
y, z = YY(82.1, 23.71), ZZ(82.1, 23.71)
P.place(
    "bottom_label",
    "bottom_label",
    photo(X(0.4), "LABEL", "stuck on by hand", 0.8),
    photo(y, "LABEL", "its rear edge about 2.2 in front of the rear edge of the field", 1.0),
    photo(z, "CASE_D", "floor of the 0.3 deep field", 0.2),
    axis=DN,
    parent="case_bottom",
)
P.place("usb_cable", "usb_cable", est(hw, "loose in the box", 100), est(DP + 90, "loose in the box", 100), 0, shown=False)

# ---- 7. PRINTING -------------------------------------------------------------------------------------------------------------------
M = "MAKER_TOP"
F1, F2 = 0.46, 0.24
KX_, KY_ = 1.0024, 1.0014  # the pictures were flattened to a plate of 97.77 x 159.79; it is 98.0 x 160.0


def word(t, x0, y0, x1, y1, cap=1.45, src=M, **kw):
    q = Box(x0 * KX_, y0 * KY_, x1 * KX_, y1 * KY_, cap, src)
    P.text(t, q.rect, src, size_mm=q.h, text_size=round(q.h / 0.716, 2), **{**dict(color=INK), **kw})


pt = lambda L: [[round(X(x), 3), round(PY(y), 3)] for x, y in L]


def path(L, w, what, src=M, **kw):
    q = pt(L)
    P.print(
        "printed_path" if len(L) > 2 else "printed_line",
        [min(p[0] for p in q) - w / 2, min(p[1] for p in q) - w / 2, max(p[0] for p in q) + w / 2, max(p[1] for p in q) + w / 2],
        src,
        points=q,
        line_mm=w,
        color=INK,
        what=what,
        **kw,
    )


def fillet(L, r, n=6):
    """a bent line with every inner corner rounded; r: one radius, or one for each corner"""
    r = r if isinstance(r, (list, tuple)) else [r] * (len(L) - 2)
    out = [L[0]]
    for i, ri in enumerate(r, 1):
        a, b, c = (np.array(L[j], float) for j in (i - 1, i, i + 1))
        u, v = (a - b) / np.linalg.norm(a - b), (c - b) / np.linalg.norm(c - b)
        half = math.acos(max(-1, min(1, float(u @ v)))) / 2
        d = ri / math.tan(half)
        m = b + (u + v) / np.linalg.norm(u + v) * ri / math.sin(half)
        p0, p1 = b + u * d - m, b + v * d - m
        whole = math.acos(max(-1, min(1, float(p0 @ p1) / ri**2)))
        for k in range(n + 1):
            f = k / n
            q = (p0 * math.sin((1 - f) * whole) + p1 * math.sin(f * whole)) / math.sin(whole) + m
            out.append((round(float(q[0]), 3), round(float(q[1]), 3)))
    return out + [L[-1]]


# words
CP = 1.45
word("Tree", -39.6, -77.6, -35.4, -76.1)
word("Monitor Mix", -18.1, -77.6, -7.4, -76.1)
word("Monitor Vol", 6.8, -77.6, 17.2, -76.1)
word(
    "Master",
    34.15,
    -77.6,
    40.5,
    -76.1,
    note="its end is hidden by the knob in every picture: width from the letter widths of the other words",
)
for t, x0, x1, low in (
    ("List / Load", -42.0, -32.4, -57.05),
    ("Seek / Cues", -18.5, -7.1, -57.05),
    ("Pitch / Key", 7.3, 17.3, -56.65),
    ("Loop", 35.0, 39.5, -56.65),
):
    word(t, x0, -58.55, x1, low)
word("FX", -26.6, -69.8, -24.0, -68.3)
word("FX", 23.75, -69.8, 26.35, -68.3)
word("1", -28.05, -66.85, -27.35, -65.3)
word("3", -28.4, -62.35, -27.4, -60.8)
word("2", 21.9, -66.95, 22.9, -65.45)
word("4", 21.9, -62.35, 22.9, -60.85)
word("L.Deck", -16.1, -53.35, -9.7, -51.85)
word("R.Deck", 9.2, -53.35, 15.9, -51.85)
word("Global", -3.05, -45.65, 2.9, -44.05)
word("Cue", -17.0, -37.15, -13.2, -35.65)
word("Cue", 13.2, -37.15, 17.0, -35.65)
word("System", -3.0, -28.7, 2.75, -26.95)
for s_ in (0, 1):
    d = 75.0 if s_ else 0.0
    word("Filter", -39.65 + d, -30.35, -35.05 + d, -28.85)
    word("High", -39.35 + d, -4.45, -35.15 + d, -2.4)
    word("Mid", -39.1 + d, 21.55, -35.75 + d, 23.05)
    word("Low", -39.2 + d, 47.4, -35.45 + d, 48.9)
    e = 56.1 if s_ else 0.0
    word("Sync", -46.95 + e, 56.6, -43.1 + e, 58.5)
    word("Play", -47.0 + e, 68.95, -43.6 + e, 70.75)
    word("Deck", -43.95 + e, 62.9, -40.05 + e, 64.1, 1.25)
    word("FX assign", -23.1 + e, 62.9, -15.6 + e, 64.5, 1.25)
    word("1", -21.15 + e, 60.6, -20.6 + e, 61.8, 1.2)
    word("2", -18.6 + e, 60.6, -17.7 + e, 61.8, 1.2)
    word("3", -21.3 + e, 65.35, -20.4 + e, 66.55, 1.2)
    word("4", -18.6 + e, 65.35, -17.7 + e, 66.55, 1.2)
    word("Cue", -33.15 + e, 72.75, -29.35 + e, 74.25)
    word("Cup", -21.1 + e, 72.75, -17.35 + e, 74.75)
    for t, y in zip("BD" if s_ else "AC", (60.4, 65.15)):
        word(t, (-43.2 if t != "A" else -43.25) + e, y, -41.6 + e, y + 1.65, 1.65, bold=True)
    path([(-30.35 + e, 52.6), (-30.35 + e, 54.6)], 0.32, "bar of the bend back sign")
    path([(-19.65 + e, 52.6), (-19.65 + e, 54.6)], 0.32, "bar of the bend forward sign")
    for a_, b_, nm in (
        (-31.05, -32.15, "bend back sign: open triangle to the left, with a bar"),
        (-18.95, -17.85, "bend forward sign: open triangle to the right, with a bar"),
    ):
        q = pt([(a_ + e, 52.65), (a_ + e, 54.55), (b_ + e, 53.6), (a_ + e, 52.65)])
        P.print(
            "printed_icon",
            [min(p[0] for p in q) - 0.17, q[0][1] - 0.17, max(p[0] for p in q) + 0.17, q[1][1] + 0.17],
            M,
            icon=nm,
            outline=q,
            line_mm=0.34,
            color=INK,
        )
    q = pt([(-43.2 + e, 72.5), (-43.2 + e, 74.7), (-41.8 + e, 73.6)])
    P.print(
        "printed_icon",
        [q[0][0], q[0][1], q[2][0], q[1][1]],
        M,
        icon="play sign: filled triangle to the right",
        outline=q,
        color=INK,
    )
word("Sys", -5.6, 54.05, -2.2, 55.85)
word("Shift", -2.05, 70.55, 2.05, 72.05)
word("DJ3", -48.2, 76.35, -42.0, 78.85, 2.5, bold=True)
P.brand([X(34.5), PY(76.2), X(48.3), PY(78.95)], M, "maker's name in black, bold, letters 2.5 high")
P.brand([X(-5.35), PY(-5.3), X(5.4), PY(6.4)], M, "maker's sign: a fox head in line work inside an open circle, black")

# rings: full ones round the encoders and the shift key, open ones with a triangle round the eight pots
ring = lambda cx, cy, r, a0=0, a1=360, n=72: [
    (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
    for a in [a0 + (a1 - a0) * i / n for i in range(n + 1)]
]


def closed(L, w, what):
    q = pt(L)
    P.print(
        "printed_icon",
        [min(p[0] for p in q) - w / 2, min(p[1] for p in q) - w / 2, max(p[0] for p in q) + w / 2, max(p[1] for p in q) + w / 2],
        T3,
        icon=what,
        outline=q,
        line_mm=w,
        color=INK,
    )


for x_ in (-37.5, -12.5, 12.5, 37.5):
    closed(ring(x_, -67.4, 7.49), 0.47, "ring round an encoder")
closed(ring(0, 63.8, 5.48), 0.45, "ring round the shift key")
for x_ in (-37.5, 37.5):
    for y_ in (-38.95, -12.95, 13.05, 39.05):
        path(ring(x_, y_, 7.49, 8.6, 149, 30), 0.47, "right half of the ring round a pot", T3)
        path(ring(x_, y_, 7.49, -8.6, -149, 30), 0.47, "left half of the ring round a pot", T3)
        closed(
            [(x_ - 0.93, y_ - 7.62), (x_ + 0.93, y_ - 7.62), (x_, y_ - 6.6), (x_ - 0.93, y_ - 7.62)],
            0.24,
            "small open triangle that marks the middle",
        )

# frames
XE, k_ = 47.98, math.tan(math.radians(30.27))
d1 = lambda x: -31.78 - k_ * abs(x)  # line over the V, d2 the one under it
d2 = lambda x: -30.63 - k_ * abs(x)
top_ = [(-1, d1(1)), (-XE, d1(XE)), (-XE, -78.93), (XE, -78.93), (XE, d1(XE)), (0, d1(0)), (-XE + 10, d1(XE - 10))]
path(fillet(top_, [1.0, 1.0, 1.0, 1.0, 3.9]), F1, "frame of the encoder field: a V below")
for s_ in (-1, 1):
    L = [
        (s_ * 0.5, -29.25),
        (s_ * 0.5, d2(0.5)),
        (s_ * XE, d2(XE)),
        (s_ * XE, 50.98),
        (s_ * 24.98, 50.98),
        (s_ * 24.98, 33.05),
        (s_ * 0.5, 33.05),
        (s_ * 0.5, 29.45),
    ]
    path(fillet(L, [1.0, 0.8, 1.0, 1.0, 1.0, 1.0]), F1, "frame of the mixer field, " + ("left" if s_ < 0 else "right") + " half")
    path(
        fillet([(s_ * 3.93, -27.9), (s_ * 26.98, -27.9), (s_ * 26.98, -31.95)], 0.12, 2),
        F2,
        "bracket System between the two cue keys",
    )
path([(-34.75, -76.95), (-19.25, -76.95)], F2, "thin line between the words")
path([(-5.8, -76.95), (5.7, -76.95)], F2, "thin line between the words")
path([(18.85, -76.95), (33.15, -76.95)], F2, "thin line between the words")
path([(0, -76.95), (0, -49.85)], F2, "thin line in the middle of the encoder field")
for s_, x0, x1, tab in ((0, -47.98, -8.22, -42.7), (1, 8.27, 47.98, 13.4)):
    e = 56.25 if s_ else 0.0
    if s_:
        path(
            fillet([(tab, 59.2), (x0, 59.2), (x0, 52.0), (x1, 52.0), (x1, 75.41), (x0, 75.41), (x0, 68.18), (tab, 68.18)], 1.0),
            F1,
            "frame of the right deck keys, open on the left at the deck lamps",
        )
    else:
        path(
            fillet([(tab, 59.2), (x0, 59.2), (x0, 52.0), (x1, 52.0), (x1, 62.9)], 1.0),
            F1,
            "frame of the left deck keys, rear part",
        )
        path(
            fillet([(tab, 68.18), (x0, 68.18), (x0, 75.41), (x1, 75.41), (x1, 64.4)], 1.0),
            F1,
            "frame of the left deck keys, front part",
        )
for x0, x1 in ((-39.85, -23.85), (-14.95, -5.5), (5.5, 11.6), (16.25, 32.3)):
    path([(x0, 63.7), (x1, 63.7)], F2, "thin line beside Deck and FX assign")

# ripples round the maker's sign: four fans of arcs
HN = [5.5, 4.85, 4.4, 3.95, 3.5, 2.97, 2.72, 2.2, 1.74, 1.47, 1.22, 0.98, 0.72, 0.48]
RE = [8.45, 9.95, 11.45, 13.1, 18.45, 19.95, 21.45, 22.95, 24.45, 25.95, 27.45, 28.95, 30.45, 31.95, 33.45, 34.95, 36.45]
HE = [5.5, 4.85, 4.38, 3.97, 3.45, 3.2, 2.95, 2.7, 2.45, 2.2, 1.95, 1.72, 1.45, 1.2, 0.97, 0.7, 0.46]
fans = [(d, 8.42 + 1.503 * i, HN[i]) for d, n_ in ((0, 13), (180, 14)) for i in range(n_)] + [
    (d, r, h) for d in (90, 270) for r, h in zip(RE, HE)
]
for d, r, hl in fans:
    a = math.degrees(math.asin(max(hl - 0.23, 0.05) / r))
    path(ring(0, 0.03, r, d - a, d + a, 10 if hl > 2.5 else 4), F1, "ripple", T3)

# ---- 8. PROOF AND WORDS ------------------------------------------------------------------------------------------------------------
for key_, file in (("TOP", "cam-B"), ("MAKER_ANGLE", "cam-P"), ("USED_TOP_S", "cam-A"), ("REAR_S", "cam-R")):
    if os.path.exists(f"{P.raw}/work/{file}.json"):
        P.camera_file(key_, f"work/{file}.json")
P.flat_file(
    "MAKER_TOP",
    "work/flat-M.json",
    "the picture was first made flat on the four edges of the plate; the caps of the three faders stand elsewhere in it, and three knobs look 0.5 to 0.6 off because they stand up",
)
P.gaps = [
    "Underside: the only DJ3 photo from below shows the label. Leg, screws and feet come from the drawing of the enclosure and from photos of the sister units EC4 and PC4 (same enclosure).",
    "Left and right side: no picture straight onto a side of the DJ3 was found; the side outline is the one of the enclosure drawing, proved on the angled maker photo of the DJ3. EC4_LEFT and EC4_RIGHT show the sister unit.",
    "Front: no picture straight from the front of the DJ3 was found; ROW shows it from the front and above, DX3_FRONT the sister unit.",
    "Inside: no picture of an open DJ3 was found; board, pots, encoders, faders and wiring are not described.",
    "Spare parts: no shop with single spare parts of this unit was found.",
    "Height with knobs: 71.1 here against 70 in the manual, which gives round numbers; the clear rubber feet (1.1 +- 0.4, sister unit) and the encoder knobs (17.8 +- 0.5) are the least sure steps in it.",
    "Only estimates, because no picture shows them with a ruler beside them: shafts under the knobs, slide pots under the plate, size of the label (proportion read, size from the sister units) and the USB cable. A look into an open unit would settle the first two, a ruler on the label the third.",
    "Height of the lamps above the plate and the depth of the dish in the top of the fader caps: estimates; a side view close up of a real unit would settle them.",
    "Yellow Sys lamp: no picture of it lit; its lit colour is an estimate.",
    "Reverb item 101301267, a listing on ebay and shop pages of thomann, musicstore and tonecontrol turned the tool away; they were left alone.",
]
P.brief = dict(
    summary="Small desk console that leans toward the player: silver metal plate with black print in a black grained case, 12 tall black rubber knobs, two short channel faders and a crossfader with hollow-sided black caps, 20 round keys (black, grey, blue, one red) and 16 small lamps.",
    start_from="Same case and knobs as the Faderfox PC4 (BOPLA BP 810 enclosure).",
    new_shapes=[
        "Fader cap with four hollow sides and a dished top.",
        "Silver rear plate with printed ripple fans and dome head hexagon screws.",
    ],
)
P.play = [
    "Four encoders turn without an end and can be pushed; five black keys choose what they do.",
    "Hold shift and press sync or play: the left side works on deck A or C, the right side on B or D; the red lamps show it.",
    "Hold both grey cue keys for one second: system mode, the yellow Sys lamp lights.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
