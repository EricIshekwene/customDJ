"""Monster GO-DJ (made by JD Sound, Korea, 2013; also sold as GODJ and PDJ) packet.
     /home/user/envs/measure/bin/python tools/packet.py            (from the packet folder)
Frame: 250 x 66 mm (maker) fixed on the outline; places of the top were read on five photos laid flat with that frame, walls and
underside on photos with a solved camera. Not the later GODJ Plus.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "monster-go-dj"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------
pic = lambda key, name, title, tol=None: P.source(key, "photo/" + name, title=title, tag="photo", tol=tol)
Y = "yimg_i-img1200x1200-"
pic("TOP", Y + "178730593018018qxlv934.jpg", "Used unit from above, laid flat with 40 printed marks (0.65 px)", 0.2)
pic(
    "TOPMAKER",
    "hktdc_aad4aca1e39d11ea883f06c82c63b760.jpg",
    "Maker render straight from above (its glass areas are drawn 1.5 % too long; corrected)",
    0.2,
)
pic("FIELD", "digitaldjtips_pdj_07c.jpg", "Maker render straight from above: control field and all its print", 0.15)
pic("HANDS", "djworx_pdj_10.jpg", "Review photo straight from above, 2048 px", 0.2)
pic("HERO", "digitaldjtips_godj_cut-862x353.jpg", "Maker picture, three-quarter view, 1204 px", 0.3)
pic("HERO2", "uncrate_monster-dj-go.jpg", "Maker picture, three-quarter view, 960 px", 0.3)
pic("CLOSE", "djworx_pdj_14.jpg", "Review photo, control field at an angle, 2048 px", 0.2)
pic("MSCLOSE", "musicstorelive_monster-godj_3.jpg", "Maker picture, control field close up", 0.2)
pic("KNOB", "djworx_pdj_6.jpg", "Review photo, FX SELECT knob from straight above, 59 px per mm", 0.05)
pic("KEYS", "djworx_pdj_8.jpg", "Review photo, right key bar from straight above, 59 px per mm", 0.05)
pic("LOW", "djworx_pdj_15.jpg", "Review photo, very low from the front: fader cap and knobs from the side", 0.3)
pic("USED_FIELD", Y + "17873059719157rponpc163581.jpg", "Used unit: control field from above, lights off", 0.2)
pic("REAR", "mercdn_m40189700283_5.jpg", "Used unit: whole rear wall, camera solved on the marks of the top (0.85 px)", 0.3)
pic(
    "REARMAKER",
    "digitaldjtips_pdj_07b.jpg",
    "Maker render almost side on: rear wall and front wall, right halves, 4.67 px per mm",
    0.25,
)
pic("REARCLOSE", "musicstorelive_monster-godj_2.jpg", "Maker picture: rear wall close up", 0.3)
pic("REARPHOTO", "djworx_pdj_40.jpg", "Review photo: LINE IN, LINE OUT, USB close up")
pic("FRONTCLOSE", "musicstorelive_monster-godj_4.jpg", "Maker picture: front wall with MIC and PHONES", 0.4)
pic("FRONTPHOTO", "djworx_pdj_39.jpg", "Review photo: MIC and PHONES close up")
pic("FRONTUSED", Y + "17873059741344chnbgg35.jpg", "Used unit: MIC and PHONES wall, black case edge")
pic("END", Y + "17873059173978yudzkx68050.jpg", "Used unit: right end nearly straight on, 11.1 px per mm", 0.4)
pic("ENDMAKER", "digitaldjtips_pdj_07a.jpg", "Maker render: right end, camera solved on the glass corners", 0.5)
pic("ENDPHOTO", "djworx_pdj_38.jpg", "Review photo: right end close up, SD card in the slot")
pic("ENDUSED", "mercdn_m40189700283_6.jpg", "Used unit: right end with power key and SD card slot", 0.5)
pic("UNDER", Y + "17873059719372bqhvl9163581.jpg", "Used unit: whole underside, camera solved (about 1 px = 0.2 mm)", 0.3)
pic("UNDER2", "mercdn_m32448636341_6.jpg", "Used unit: underside, centre plate and badge close up")
pic("UNDER3", "mercdn_m40189700283_7.jpg", "Used unit: whole underside in its zip case")
pic("UCORNER", Y + "178730599999252nyqf31060.jpg", "Used unit: underside corner with screw, foot, reset hole and SD card slot")
pic("LABEL", Y + "17873059584634hmunsq27.jpg", "Used unit: type label close up")
pic(
    "OPEN",
    "st-note_picture_pc_f8dc1e189472a3fde73ba3f019eb955e.jpg",
    "Repair article: centre plate taken off, black bottom case with its round opening",
)
pic("BOARD", "ascii_173c0c62b6772ee7.jpg", "Magazine photo: unit and its main board side by side", 2.0)
pic("BOX", "mercdn_m32448636341_8.jpg", "Used unit: charger, plug adapters and USB cable in the box")
pic("CABLE", "mercdn_m40189700283_11.jpg", "Used unit: USB cable")
pic("CABLE2", "mercdn_m40189700283_12.jpg", "Used unit: plugs of the USB cable")
pic("PLUGS", Y + "17873059174261gjonik68050.jpg", "Used unit: papers and charger plugs")
P.source(
    "MANUAL",
    "manual/GODJ_users_manual_EN.pdf",
    page=6,
    title="User manual (English) p.6 to 7: every side, names of all controls; p.11, 18, 20: light colours",
    tag="drw",
    tol=0.7,
)
P.source(
    "MANUALJP",
    "manual/GODJ_users_manual_JP.pdf",
    page=9,
    title="User manual (Japanese) p.9 to 10: every side",
    tag="drw",
    tol=0.7,
)
P.source(
    "SPEC",
    url="https://sourcing.hktdc.com/en/Product-Detail/MonsterGODJ-1X1PKWA2",
    title="Maker's listing (JD Sound Inc.): 250 x 66 x 16.8 mm, 286 g, displays, battery, sockets",
    kind="page",
)
P.source(
    "SPEC2",
    url="https://www.tradeindia.com/products/pocket-sized-dj-system-5929307.html",
    title="Maker's second listing with the same size",
    kind="page",
)
P.source("REVIEW", url="https://www.digitaldjtips.com/pdj-review-video/", title="Review: display area 65 x 50 mm", kind="page")
P.source(
    "DJWORX",
    url="https://djworx.com/review-jd-sound-pdj-personal-dj-player",
    title="Review with 36 photos: plastic everywhere except glass and sockets, soft rubber-like pads on the back",
    kind="page",
)

T = lambda v, how=None, tol=0.2: photo(v, "TOP", how, tol)
F = lambda v, how=None, tol=0.15: photo(v, "FIELD", how, tol)
K = lambda v, how=None, tol=0.05: photo(v, "KNOB", how, tol)
KY = lambda v, how=None, tol=0.1: photo(v, "KEYS", how, tol)
C = lambda v, how=None, tol=0.3: photo(v, "CLOSE", how, tol)
R = lambda v, how=None, tol=0.3: photo(v, "REAR", how, tol)
RM = lambda v, how=None, tol=0.25: photo(v, "REARMAKER", how, tol)
E = lambda v, how=None, tol=0.4: photo(v, "END", how, tol)
U = lambda v, how=None, tol=0.3: photo(v, "UNDER", how, tol)

SILVER, BLACKCASE, INK, GLASS = "#b9b9b6", "#23262e", "#2a2a2c", "#060709"
PLASTIC = "ABS or PC/ABS plastic (est; the review says everything but glass and sockets is plastic)"

# ---- 2. body ---------------------------------------------------------------------------------------------------------
W, D, H = pub(250, "SPEC"), pub(66, "SPEC"), pub(16.8, "SPEC", "desk to the top face")
FOOT = E(0.7, "rubber feet stand 0.6 to 0.8 out of the black case", 0.3)
Wf, Df, Hf, Z0 = 250.0, 66.0, 16.8, 0.7
ZS = 5.95  # lower edge of the silver walls
P.identity = dict(
    brand="Monster",
    model="GO-DJ (GODJ MIXER PTBL)",
    maker="JD Sound Inc., Korea",
    category="all-in-one",
    decks=2,
    mixer_channels=2,
    year_released=tp(2013, "DJWORX", "review of 2013"),
    status="discontinued",
    colours=["silver with black"],
    also_sold_as=["GODJ (Japan, Korea)", "PDJ (first edition, same hardware, other badge)"],
    not_to_be_mixed_up_with="GODJ Plus, a later and larger unit",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=T(9.0, "outline from above, best fit", 0.5),
    published=dict(width_mm=W, depth_mm=D, height_mm=H, weight_kg=pub(0.286, "SPEC")),
    measured=dict(
        silver_wall_lower_edge_mm=RM(ZS, "10.85 mm of silver wall", 0.2),
        height_to_knob_tops_mm=C(24.3, "7.5 above the top face"),
        height_to_fader_cap_mm=C(24.1, "7.3 above the top face", 0.4),
    ),
    feet=dict(count=4, dia_mm=U(3.8), centres_mm=[[10.6, 10.9], [239.4, 10.9], [10.6, 55.1], [239.4, 55.1]]),
    engine=dict(body_color=SILVER, face_color=SILVER, top_color=SILVER, legend_color=INK, top_roughness=0.42, top_metalness=0.65),
)
P.materials = [
    dict(
        part="top shell, key bars",
        material=PLASTIC,
        finish="silver metallic paint with coarse sparkle, satin",
        color=SILVER,
        src="CLOSE",
    ),
    dict(
        part="bottom case",
        material=PLASTIC,
        finish="matt, soft-touch, blue-black with very fine silver sparkle",
        color=BLACKCASE,
        src="UCORNER",
    ),
    dict(
        part="screen windows",
        material="glass (review)",
        finish="glossy black, clear over the displays",
        color=GLASS,
        src="DJWORX",
    ),
    dict(
        part="centre plate below",
        material="aluminium sheet, silver (est from the photo of the loose plate)",
        finish="satin silver",
        color="#c3c5c8",
        src="OPEN",
    ),
    dict(
        part="knobs",
        material="black ribbed plastic with dark polished chrome cap and flange",
        finish="gloss chrome, turned rings on top",
        color="#141416",
        src="KNOB",
    ),
]
P.specs = dict(
    power="Li-polymer battery, charged by mini USB 5 V 1 A",
    battery_h=pub(12, "SPEC"),
    weight_kg=pub(0.286, "SPEC"),
    display="2 touch displays, 320 x 240 pixel, colour",
    storage="SD card and internal memory",
)
P.io = [
    dict(panel="rear", what="3.5 mm stereo LINE IN", count=1),
    dict(panel="rear", what="3.5 mm stereo LINE OUT", count=1),
    dict(panel="rear", what="USB mini-B", count=1),
    dict(panel="front", what="3.5 mm MIC", count=1),
    dict(panel="front", what="3.5 mm PHONES", count=1),
    dict(panel="right", what="SD card slot", count=1),
    dict(panel="right", what="power key", count=1),
]
P.check("display width", 65.0, 65, "REVIEW", 1.5)
P.check("display depth", 48.5, 50, "REVIEW", 4.0)
P.check("width to depth of the outline (photo HANDS: 3.75)", 3.75, 250 / 66, "SPEC", 1.5)
P.check("height: feet 0.7 + black case 5.25 + silver wall 10.85", 0.7 + 5.25 + 10.85, 16.8, "SPEC", 2.0)

# ---- helpers ---------------------------------------------------------------------------------------------------------
rnd = lambda pts: [[round(a, 3), round(b, 3)] for a, b in pts]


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


XA, XB = (
    92.35,
    157.65,
)  # inner edges of the two glass panels (measured 92.35 and 157.15 +- 0.3; taken symmetric about 125 within that)
XB = 157.4
GY0, GY1, GX0, GX1 = 1.75, 64.4, 1.45, 248.55
JACKR, JACKF, JZ, USBX, USBZ = (206.9, 192.85), (210.5, 224.4), 8.6, 177.0, 8.05
SEAM = [
    (158.0, 5.95),
    (160.0, 5.87),
    (162.0, 5.6),
    (163.5, 5.2),
    (165.0, 4.55),
    (166.2, 3.88),
]  # upper edge of the centre plate, right half
SWOOP = [
    (166.2, 3.88),
    (167.0, 4.35),
    (168.4, 4.85),
    (169.5, 5.35),
    (170.6, 5.65),
    (172.0, 5.88),
    (173.6, 5.95),
]  # upper edge of the black case


def scallop(x):
    k = [(-6.0, ZS), (-5.0, 6.1), (-4.2, 6.6), (-3.6, 7.3), (-3.25, 8.3)]
    return (
        [(x + a, z) for a, z in k]
        + [(x + 3.2 * math.cos(math.radians(a)), JZ + 3.2 * math.sin(math.radians(a))) for a in range(172, 7, -15)]
        + [(x - a, z) for a, z in reversed(k)]
    )


def usb_scallop(x):
    k = [(-6.0, ZS), (-5.0, 6.15), (-4.4, 6.8), (-4.15, 7.6), (-4.1, 9.9), (-3.8, 10.2)]
    return [(x + a, z) for a, z in k] + [(x - a, z) for a, z in reversed(k)]


def edge(bumps):
    "lower edge of the silver wall from left to right, x right from the left edge, z above the desk"
    left = [(250 - x, z) for x, z in reversed(SWOOP)] + [(250 - x, z) for x, z in reversed(SEAM[:-1])]
    return [(-1, ZS)] + left + SEAM + SWOOP[1:] + [p for b in bumps for p in b] + [(251, ZS)]


REAR_EDGE = edge([usb_scallop(USBX + 0), scallop(JACKR[1]), scallop(JACKR[0])])
FRONT_EDGE = edge([scallop(JACKF[0]), scallop(JACKF[1])])
below = lambda e, z0: rnd([(x - 125, z - 0) for x, z in e] + [(126, z0), (-126, z0)])

# ---- 3. pieces: case -------------------------------------------------------------------------------------------------
up = lambda pts, dz: [[a, round(b - dz, 3)] for a, b in pts]
ZW = 3.8  # lowest point of the silver shell: the cusps at x 83.8 and 166.2
P.part(
    "top_shell",
    "Top shell: silver walls, rim and control field",
    "chassis",
    dict(w=W, d=D, h=RM(13.0, "cusp of the wall to the top face; the straight wall is 10.85", 0.3)),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=T(9.0, tol=0.5),
        rim_w=T(1.6, "silver rim round the glass, 1.45 at the ends, 1.6 to 1.75 front and rear"),
        top_edge_round=photo(0.7, "HERO", "bright rounded and chamfered edge", 0.2),
        wall=est(1.5, "usual wall of a moulded shell", 0.5),
        wall_h=RM(10.85),
        scallop_r=R(3.2, "round notch at each jack"),
        slot_notch_w=photo(24.6, "ENDMAKER", "SD card notch in the right wall", 0.6),
        slot_notch_h=E(3.05, "from the lower edge up to 9.0 above the desk"),
    ),
    profile=dict(
        kind="solids",
        base="cusps of the lower edge, 3.8 above the desk",
        c="photo",
        src="REAR+REARMAKER+TOP",
        tol=0.3,
        solids=[
            dict(inset=[[0, 0], [0, 12.3], [0.12, 12.65], [0.38, 12.9], [0.75, 13.0]], w=250, d=66, r=9.0),
            dict(xy=rr(247, 63, 7.5), h=9.6, at=[0, 0, -1], cut=True),  # inside
            dict(xy=rr(242.5, 58.5, 5.5), h=9, at=[0, 0, 6], cut=True),  # open under the glass and the control field
            dict(xy=rr(GX1 - GX0, GY1 - GY0, 7.5, 0, (GY0 + GY1) / 2 - 33), h=3, at=[0, 0, 13.0 - 1.3], cut=True),
            dict(box=[XB - XA, 64.5, 3], at=[(XA + XB) / 2 - 125, 0, 13.0 - 1.3], cut=True),
            dict(pts=up(below(REAR_EDGE, 0), ZW), d=8, at=[0, -33, 0], cut=True),
            dict(pts=up(below(FRONT_EDGE, 0), ZW), d=8, at=[0, 33, 0], cut=True),
            dict(xy=[[-126, -30], [126, -30], [126, 30], [-126, 30]], h=ZS - ZW + 1, at=[0, 0, -1], cut=True),
            dict(
                side=[
                    [-21.4, 2.1],
                    [-20.5, 2.35],
                    [-20.0, 2.9],
                    [-19.9, 3.6],
                    [-19.9, 5.2],
                    [4.7, 5.2],
                    [4.7, 3.6],
                    [4.8, 2.9],
                    [5.3, 2.35],
                    [6.2, 2.1],
                    [6.2, -2],
                    [-21.4, -2],
                ],
                w=8,
                at=[125, 0, 0],
                cut=True,
            ),
            dict(box=[10.1, 3.1, 6], r=1.54, at=[122.5, 49.2 - 33, 8.3 - ZW], axis=[1, 0, 0], cut=True),
        ],
    ),
    material=PLASTIC,
    colour=SILVER,
    finish="silver metallic paint, coarse bright sparkle, satin; the upper edge catches a thin bright line",
    detail=[
        "One moulding: rim, both bars round the glass, the whole control field and all four walls. The control field is a plate of its own ('control_field') only for the test build.",
        "The lower edge is straight 5.95 above the desk and runs down in a soft S to a pointed cusp at x 83.8 and 166.2, front and rear; between the cusps the centre plate closes it.",
        "Round notches stand over each jack and a square one with round corners over the USB socket; black case shows there.",
        "A notch in the right wall, square above and with rounded corners at the lower edge, is the mouth of the SD card slot; the power key sits in a stadium hole in front of it.",
        "Left end: plain, no controls.",
    ],
    refs=[
        ("TOP", "outline, rim, corner radius"),
        ("REAR", "whole rear wall"),
        ("REARMAKER", "wall height, S curves and notches"),
        ("END", "right end"),
        ("CLOSE", "grain of the paint"),
        ("MANUAL", "every side"),
    ],
    build=[
        "Rounded box 250 x 66, r 9, height 5.95 to 16.8, wall about 1.5.",
        "Round the upper edge 0.7.",
        "Cut the lower edge along the S curves, cusps and notches.",
        "Cut the two glass windows, the openings of the control field, the SD notch and the hole of the power key.",
    ],
    unknown=["wall thickness", "inside ribs and bosses"],
)
P.part(
    "control_field",
    "Control field (part of the top shell)",
    "plate",
    dict(
        w=T(XB - XA, "between the glass panels", 0.4),
        d=T(64.4, "test build only: from bevel to bevel"),
        h=est(1.3, "usual wall of a moulded shell", 0.4),
    ),
    look=dict(type="plate"),
    material=PLASTIC,
    colour=SILVER,
    finish="silver metallic paint, coarse sparkle; dark grey print",
    detail=["One piece with 'top_shell' on the real unit, no seam at the front and rear edge."],
    refs=[("FIELD", "every opening and word"), ("CLOSE", "surface"), ("MSCLOSE", "surface")],
    build=["Cut one opening for every control as listed in the places."],
)
PLATE_IN = 87.1 - 125, 162.7 - 125  # edges of the centre plate on the flat underside
plate_pts = (
    [[PLATE_IN[0], 0.0], [PLATE_IN[0], 2.2], [PLATE_IN[0] - 0.4, 2.8], [-41.2, 3.88]]
    + [[125 - x, z] for x, z in reversed(SEAM[:-1])]
    + [[x - 125, z] for x, z in SEAM]
    + [[PLATE_IN[1] + 0.4, 2.8], [PLATE_IN[1], 2.2], [PLATE_IN[1], 0.0]]
)
CURVE = [(6.3, 0.7), (4.4, 1.3), (3.0, 2.2), (2.0, 3.2), (1.4, 4.2), (1.2, 5.95)]  # inset from the outline, height above the desk
OUTER = [(6.3, 0.7), (4.2, 1.05), (2.4, 1.9), (1.0, 3.1), (0.25, 4.5), (0.05, 5.95)]  # the centre plate runs out to the wall
sidel = lambda c, inn=0.0, dz=0.0, top=None: [[-(33 - i - inn), z + dz] for i, z in reversed(c)] + [
    [33 - i - inn, z + dz] for i, z in c
]
grow = lambda pts, g: [[p[0] + (g if p[0] > 0 else -g), p[1]] for p in pts]
fill = lambda pts: rnd([(x - 125, z - Z0) for x, z in pts] + [(pts[-1][0] - 125, 4.8), (pts[0][0] - 125, 4.8)])
P.part(
    "bottom_case",
    "Black bottom case",
    "chassis",
    dict(
        w=photo(247.6, "UNDER", "1.2 inside the silver wall all round", 0.5),
        d=photo(63.6, "UNDER", None, 0.5),
        h=RM(ZS - Z0 + 0.0, "underside to its straight upper edge; round the jacks it runs up to 11.8 above the desk", 0.3),
    ),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=U(7.8, tol=0.6),
        edge_curve_w=E(5.6, "the lower edge is one big soft curve, 5.6 wide and 3.6 high"),
        edge_curve_h=E(3.6),
        wall=est(1.6, "usual wall", 0.5),
        recess_w=U(75.6, "middle part, set back for the centre plate"),
        recess_depth=est(1.0, "as thick as the plate that covers it", 0.4),
        window_dia=photo(40, "OPEN", "round opening in the middle, just inside the badge", 2),
        screw_hole_dia=U(3.2, "deep holes in the four corners"),
        reset_hole_dia=U(2.0),
    ),
    profile=dict(
        kind="solids",
        base="its underside, 0.7 above the desk",
        c="photo",
        src="UNDER+END+REARMAKER",
        tol=0.4,
        solids=[
            dict(inset=[[i, round(z - Z0, 3)] for i, z in CURVE], w=250, d=66, r=9.0, colour=BLACKCASE),
            dict(xy=rr(240, 56, 4), h=6, at=[0, 0, 2.0], cut=True),
            dict(
                pts=[
                    [-37.95, -1],
                    [-37.95, 1.5],
                    [-38.4, 2.15],
                    [-41.35, 3.2],
                    [-41.35, 7],
                    [41.35, 7],
                    [41.35, 3.2],
                    [38.4, 2.15],
                    [37.95, 1.5],
                    [37.95, -1],
                ],
                d=80,
                cut=True,
            ),
            dict(side=sidel([(7.2, 1.0), (5.0, 1.5), (3.4, 2.4), (2.4, 3.4), (1.8, 4.4), (1.7, 5.2)]), w=80, colour="#0e0e10"),
            dict(xy=rr(76, 54, 2), h=6, at=[0, 0, 2.6], cut=True),
            dict(cyl=[40, 6], at=[0, 0, -1], cut=True),
        ]
        + [
            dict(pts=fill(q), d=1.0, at=[0, s * 31.9, 0], colour=BLACKCASE)
            for q, s in (
                (scallop(JACKR[0]), -1),
                (scallop(JACKR[1]), -1),
                (usb_scallop(USBX), -1),
                (scallop(JACKF[0]), 1),
                (scallop(JACKF[1]), 1),
            )
        ]
        + [
            dict(cyl=[6.02, 14], at=[x - 125, s * 34.0, JZ - Z0], axis=[0, -s, 0], cut=True)
            for x, s in ((JACKR[0], -1), (JACKR[1], -1), (JACKF[0], 1), (JACKF[1], 1))
        ]
        + [dict(box=[7.75, 3.95, 8], at=[USBX - 125, -34.0, USBZ - Z0], axis=[0, 1, 0], cut=True)]
        + [dict(cyl=[3.2, 2.6], at=[sx * 119.2, sy * 27.7, -0.2], cut=True) for sx in (-1, 1) for sy in (-1, 1)]
        + [dict(cyl=[2.0, 5], at=[229.4 - 125, 14.9 - 33, -1], cut=True)]
        + [dict(box=[8, 24.6, 1.2], at=[122, 25.4 - 33, 5.25], cut=True)],
    ),
    material=PLASTIC,
    colour=BLACKCASE,
    finish="matt soft-touch paint, blue-black with very fine silver sparkle; middle part under the plate glossy black",
    detail=[
        "One moulding: both dark end fields and the middle part under the centre plate (seen on the opened unit).",
        "The dark end fields run x 1.2 to 87.1 and 162.7 to 248.8.",
        "It stands about 1.2 back from the silver wall; a thin dark step shows round it.",
        "Round the jacks and the USB socket it fills the notches of the silver wall, a little behind the wall face.",
        "Four corner holes with a screw deep inside; the holes break through the soft edge curve.",
        "Reset hole on the right half near the rear.",
    ],
    refs=[
        ("UNDER", "whole underside"),
        ("UCORNER", "edge curve, holes, surface"),
        ("OPEN", "middle part without the plate"),
        ("END", "side outline of the edge curve"),
        ("REARMAKER", "edge from the side"),
        ("UNDER3", "second unit"),
    ],
    build=[
        "Rounded box 247.6 x 63.6, r 7.8, lower edge curved 5.6 x 3.6.",
        "Set the middle 75.6 mm back by the thickness of the plate and cut the 40 mm round window.",
        "Add the fillings of the notches at the sockets.",
        "Drill the screw holes and the reset hole.",
    ],
    unknown=["wall thickness", "inside ribs"],
)
P.part(
    "centre_plate",
    "Centre plate of the underside",
    "panel",
    dict(
        w=U(82.4, "between the cusps; 75.6 on the flat underside"),
        d=U(65.9, "from wall to wall"),
        h=est(5.25, "it bends up at the front and rear to the seam in the silver wall", 0.4),
    ),
    look=dict(type="panel"),
    dims=dict(
        flat_w=U(75.6),
        sheet=est(1.0, "thin sheet on the photo of the loose plate", 0.4),
        hole_dia=U(2.9, "countersink round each screw"),
        ring_dia=U(40.8, "formed ring for the badge"),
    ),
    profile=dict(
        kind="solids",
        base="its flat underside, 0.7 above the desk",
        c="photo",
        src="UNDER+REAR+OPEN",
        tol=0.4,
        solids=[
            dict(
                side=[[s * (33 - i), round(z - Z0, 3)] for s, c in ((-1, list(reversed(OUTER))), (1, OUTER)) for i, z in c]
                + [
                    [s * (33 - i - 1.0 if k else 33 - i - 1.0), round(z - Z0 + (1.0 if i > 1.2 else 0), 3)]
                    for s, c, k in ((1, list(reversed(OUTER)), 0), (-1, OUTER, 0))
                    for i, z in c
                ],
                w=84,
                within=dict(pts=up(plate_pts, Z0), d=80),
                metal=True,
                colour="#c3c5c8",
            ),
            *[dict(cyl=[2.9, 0.75], at=[sx * 33.8, sy * 21.8, -0.05], cut=True) for sx in (-1, 1) for sy in (-1, 1)],
        ],
    ),
    material="aluminium sheet (est), formed",
    colour="#c3c5c8",
    finish="satin silver, very fine grain, matches the paint of the walls",
    detail=[
        "Its two long edges are straight on the flat underside and flare out in a soft curve to the cusps of the wall.",
        "Front and rear edge end in a fine, slightly curved seam in the silver wall, 5.95 above the desk in the middle.",
        "Held by four small screws; a round badge sits in a formed ring in its middle.",
    ],
    refs=[("UNDER", "whole plate"), ("UNDER2", "close up"), ("OPEN", "the plate on its own"), ("REAR", "seam in the rear wall")],
    build=["Bend a 1 mm sheet to the side outline.", "Trim it to the front outline.", "Sink four screw holes and form the ring."],
    unknown=["how its front and rear edges hook into the shell"],
)
P.part(
    "badge",
    "Round badge",
    "label",
    dict(dia=U(40.8, "outer edge of its bright ring"), h=est(0.5, "it stands a hair out of the plate; no side view", 0.3)),
    look=dict(type="label"),
    dims=dict(ring_w=U(0.8, "bright bevelled ring"), field_dia=U(39.2)),
    profile=dict(
        kind="solids",
        base="the face of the centre plate",
        c="photo",
        src="UNDER",
        tol=0.3,
        solids=[
            dict(rz=[[19.6, 0], [20.4, 0], [20.4, 0.1], [19.9, 0.5], [19.6, 0.5], [19.6, 0]], colour="#d9dbde", metal=True),
            dict(cyl=[39.25, 0.38], colour="#15181d"),
        ],
    ),
    material="black plate with a bright metal ring (est)",
    colour="#15181d",
    finish="fine matt black field, bright bevelled ring",
    detail=[
        "The silver emblem and word of the partner on it are a blank zone.",
        "On the PDJ edition a turned metal disc sits here.",
    ],
    refs=[("UNDER", "size and place"), ("UNDER2", "close up"), ("UNDER3", "second unit")],
    build=["Disc 40.8 with a bevelled ring, blank black field."],
)
P.part(
    "type_label",
    "Type label",
    "label",
    dict(w=U(39.0), d=U(21.6), h=est(0.12, "printed film", 0.05)),
    look=dict(type="label"),
    dims=dict(cut_corner=U(2.8, "the rear corner toward the left end of the unit is cut")),
    profile=dict(
        kind="solids",
        base="the underside of the black case",
        c="photo",
        src="UNDER",
        tol=0.4,
        solids=[dict(xy=[[-19.5, -10.8], [16.7, -10.8], [19.5, -8.7], [19.5, 10.8], [-19.5, 10.8]], h=0.12)],
    ),
    material="black film",
    colour="#1b1e25",
    finish="matt black, white print",
    detail=[
        "Print, white: model line, input line, designer line, white field for the serial number, approval signs, country line. The partner's logo in its first line stays blank.",
        "Lines from the rear to the front (y on the unit, capitals about 1.0 high, each starts at x 63.5 and reads toward the left end of the unit): model 29.3, input 31.3, designer 33.4, S/N 36.2 with a white field x 59.0 to 43.5, y 34.7 to 37.8, approval signs x 42 to 28.5 beside it, country 39.5 (0.4).",
    ],
    printed="Model : GODJ MIXER PTBL / Input : 5V 1A(MAX), USB(MINI-B) Type / Designed by JD SOUND Inc. / S/N / Made in Korea",
    refs=[("LABEL", "close up"), ("UNDER", "place"), ("UNDER2", "second print of the label")],
    build=["Film 39.0 x 21.6 with one cut corner."],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=U(3.8, tol=0.4), h=E(1.0, "0.7 stands out", 0.4)),
    look=dict(type="foot"),
    profile=dict(
        kind="rz",
        rz=[[0, 0], [1.1, 0.04], [1.6, 0.22], [1.9, 0.6], [1.9, 1.0], [0, 1.0]],
        base="desk",
        c="photo",
        src="UCORNER",
        tol=0.3,
    ),
    material="rubber",
    colour="#1a1c22",
    finish="matt, slightly domed",
    detail=["Sits in a shallow round hollow."],
    refs=[("UCORNER", "close up"), ("UNDER", "all four"), ("END", "from the side")],
    build=["Turn the domed button."],
)
P.part(
    "plate_screw",
    "Small cross-head screw",
    "screw",
    dict(dia=U(2.4, "head", 0.3), h=est(0.7, "head height not visible", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        base="bottom of its countersink",
        c="photo",
        src="UNDER",
        tol=0.3,
        solids=[
            dict(rz=[[0, 0], [1.2, 0], [1.2, 0.3], [0.8, 0.55], [0, 0.6]], metal=True),
            dict(box=[1.3, 0.28, 0.5], at=[0, 0, 0.3], cut=True),
            dict(box=[0.28, 1.3, 0.5], at=[0, 0, 0.3], cut=True),
        ],
    ),
    material="nickel plated steel (est)",
    colour="#b8b9ba",
    finish="bright",
    refs=[("UNDER2", "close up"), ("UNDER", "all four")],
    build=["Pan head 2.4 with a Phillips cross, sunk flush."],
    unknown=["thread (about M1.6, est)"],
)
P.part(
    "case_screw",
    "Case screw, deep in the corner hole",
    "screw",
    dict(dia=est(2.8, "fills the 3.2 hole", 0.3), h=est(0.8, "head height not visible", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        base="bottom of the hole",
        c="photo",
        src="UCORNER",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [1.4, 0], [1.4, 0.4], [1.0, 0.75], [0, 0.8]], metal=True),
            dict(box=[1.6, 0.32, 0.6], at=[0, 0, 0.4], cut=True),
            dict(box=[0.32, 1.6, 0.6], at=[0, 0, 0.4], cut=True),
        ],
    ),
    material="nickel plated steel (est)",
    colour="#b9b29e",
    finish="bright, slightly yellow",
    refs=[("UCORNER", "in its hole"), ("UNDER", "all four"), ("OPEN", "a second set under the plate")],
    build=["Pan head 2.8 with a Phillips cross."],
    unknown=["thread and length"],
)
P.part(
    "main_board",
    "Main circuit board",
    "other",
    dict(
        w=photo(242, "BOARD", "scaled with the unit beside it", 3), d=photo(60, "BOARD", None, 3), h=est(1.6, "usual board", 0.3)
    ),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        base="its underside",
        c="photo",
        src="BOARD",
        tol=3,
        solids=[dict(xy=[[-121, -30], [-100, -30], [-100, 11], [-39, 11], [-39, -30], [121, -30], [121, 30], [-121, 30]], h=1.6)],
    ),
    material="glass fibre board, green lacquer",
    colour="#2f8a3c",
    finish="satin green",
    detail=[
        "U-shaped: a wide field under the control field and the right screen, and a narrow arm round the left screen (battery side, est).",
        "Carries six encoders, the crossfader, four jacks, mini USB, the SD card holder and the tact switches.",
    ],
    refs=[("BOARD", "from above, beside the unit"), ("OPEN", "seen through the round window")],
    build=["Hidden piece: only needed for an open view."],
    unknown=["exact outline and height inside the case", "battery and display modules: no picture"],
)

# ---- glass and displays ----------------------------------------------------------------------------------------------
for side, x0, x1, l0, l1 in (("left", GX0, XA, 14.55, 79.55), ("right", XB, GX1, 170.0, 235.0)):
    cx, cy, w, d = (x0 + x1) / 2, (GY0 + GY1) / 2, x1 - x0, GY1 - GY0
    s = 1 if side == "left" else -1
    outer = [[p[0], p[1]] for p in rr(w, d, 7.4)]
    # only the two outer corners are round
    sq = [[w / 2, -d / 2], [w / 2, d / 2]] if side == "left" else [[-w / 2, d / 2], [-w / 2, -d / 2]]
    out = (
        (sq + arc(-w / 2 + 7.4, d / 2 - 7.4, 7.4, 90, 180) + arc(-w / 2 + 7.4, -d / 2 + 7.4, 7.4, 180, 270))
        if side == "left"
        else (sq + arc(w / 2 - 7.4, -d / 2 + 7.4, 7.4, -90, 0) + arc(w / 2 - 7.4, d / 2 - 7.4, 7.4, 0, 90))
    )
    win = [[l0 - cx, 8.95 - cy], [l1 - cx, 8.95 - cy], [l1 - cx, 57.45 - cy], [l0 - cx, 57.45 - cy]]
    P.part(
        f"glass_{side}",
        f"Glass of the {side} touch screen",
        "plate",
        dict(w=T(w, None, 0.3), d=T(d, None, 0.3), h=est(1.1, "usual cover glass of a touch screen", 0.4)),
        look=dict(type="plate"),
        dims=dict(
            outer_corner_r=T(7.4, "the two corners at the end of the unit; the inner corners are sharp", 0.5),
            window_w=T(65.0),
            window_d=T(48.5),
        ),
        profile=dict(
            kind="solids", base="its underside", c="photo", src="TOP", tol=0.3, solids=[dict(xy=out, holes=[win], h=1.1)]
        ),
        material="glass (review), black printed on its back",
        colour=GLASS,
        finish="deep glossy black, clear over the display",
        detail=[
            "One unbroken sheet on the real unit: the window is only left out in the test build so that the display can be seen.",
            "Lies flush in the silver rim, thin dark gap round it.",
            "Grey 'Track' and a grey box with the deck letter near the control field, at the rear.",
        ],
        refs=[
            ("TOP", "outline and window"),
            ("ENDPHOTO", "gloss and edge"),
            ("HANDS", "with the screen on"),
            ("CLOSE", "inner edge and print"),
        ],
        build=["Sheet with two round corners r 7.4 at the outer end.", "Print the black border behind it."],
        unknown=["true thickness"],
        same_as=None if side == "left" else "glass_left",
    )
P.part(
    "lcd",
    "Colour display",
    "display",
    dict(
        w=T(65.0, "lit area; the review says 65"),
        d=T(48.5, "lit area; the review says 50"),
        h=est(1.0, "only its face shows", 0.5),
    ),
    look=dict(type="display", style="lcd", screen="tft_colour"),
    dims=dict(pixels_w=pub(320, "SPEC"), pixels_h=pub(240, "SPEC"), behind_glass=est(1.0, "behind the cover glass", 0.5)),
    profile=dict(
        kind="solids",
        base="its underside",
        c="photo",
        src="TOP",
        tol=0.3,
        solids=[dict(box=[64.95, 48.45, 1.0], colour="#0b0f14")],
    ),
    material="TFT display behind the touch glass",
    colour="#0b0f14",
    finish="black when off, blue-grey glow when on",
    light=dict(colour="#7fb8d8", where="whole face, adjustable backlight"),
    detail=[
        "320 x 240 pixel, landscape. The pixel grid can be seen close up.",
        "It shows our own generic deck picture, never the maker's screens.",
    ],
    refs=[("TOP", "place and size"), ("HANDS", "lit"), ("HERO", "lit"), ("REVIEW", "65 x 50 mm")],
    build=["Flat panel behind the clear part of the glass, with our own picture."],
)

# ---- knob ------------------------------------------------------------------------------------------------------------
gear = []
for i in range(16):
    for a, r in ((-11.25, 4.22), (-7.0, 4.28), (-4.6, 4.5), (0, 4.6), (4.6, 4.5), (7.0, 4.28)):
        t = math.radians(22.5 * i + a)
        gear.append([round(r * math.sin(t), 3), round(-r * math.cos(t), 3)])
rings = [[0, 7.44]]
for i in range(19):
    r0 = i * 0.2
    rings += [[round(r0 + 0.10, 3), 7.5], [round(r0 + 0.2, 3), 7.44]]
top_rz = [[0, 6.2], [4.3, 6.2], [4.38, 6.3], [4.38, 6.85], [3.95, 7.42], [3.84, 7.46]] + list(reversed(rings))
CHROME = "#a4a5a9"
P.part(
    "knob",
    "Endless knob with push",
    "encoder",
    dict(
        dia=K(9.94, "flange", 0.15),
        h=C(7.5, "top face to the flat top; four cameras agree", 0.3),
        top_dia=K(7.7, "turned face", 0.1),
    ),
    look=dict(type="encoder", style="alu", cap_color=CHROME, body_color="#0d0d0e"),
    dims=dict(
        flange_dia=K(9.94, tol=0.15),
        flange_h=C(1.1, "with its sloping shoulder", 0.2),
        ribs=16,
        rib_circle_dia=K(9.2, tol=0.1),
        cap_dia=K(8.75, tol=0.1),
        cap_h=C(1.2, "chrome cap with its wide bevel", 0.2),
        ring_pitch=K(0.2, "19 turned rings", 0.02),
        opening_dia=est(7.0, "hidden under the flange", 1.0),
    ),
    profile=dict(
        kind="solids",
        base="top face of the unit",
        c="photo",
        src="KNOB+CLOSE+MSCLOSE",
        tol=0.2,
        solids=[
            dict(rz=[[0, 0.05], [4.97, 0.05], [4.97, 0.55], [4.75, 1.0], [4.5, 1.2], [0, 1.2]], colour=CHROME, metal=True),
            dict(xy=gear, h=4.95, at=[0, 0, 1.1], colour="#0d0d0e"),
            dict(rz=[[0, 5.9], [4.2, 5.9], [4.2, 6.35], [0, 6.35]], colour="#0a0a0b"),
            dict(rz=top_rz, colour=CHROME, metal=True),
        ],
    ),
    material="black plastic sleeve, chrome plated cap and flange",
    colour="#0d0d0e",
    finish="satin black ribs; dark polished chrome flange, bevel and turned top",
    detail=[
        "16 rounded ribs, 22.5 degrees apart, run from the flange almost to the cap.",
        "A narrow dark groove divides ribs and cap.",
        "The top is turned in 19 fine rings 0.2 mm apart: light makes a bow-tie shine.",
        "No pointer line. All six knobs are the same piece.",
    ],
    motion=dict(kind="rotate", axis="z", endless=True, press_mm=est(0.5, "usual push of a small encoder", 0.3)),
    mount="on the shaft of an encoder on the main board",
    refs=[
        ("KNOB", "from straight above"),
        ("CLOSE", "from the side"),
        ("MSCLOSE", "from the side"),
        ("BOARD", "the encoders without knobs"),
        ("MANUAL", "turn and push functions"),
    ],
    build=["Turn flange and cap.", "Make the ribbed sleeve with 16 ribs.", "Cut the rings into the top."],
    unknown=["shaft and bore", "steps per turn"],
)
P.part(
    "light_guide",
    "Light hole of a ring or beat light",
    "led",
    dict(dia=F(1.53, "30 holes", 0.08), h=est(1.3, "as deep as the wall", 0.4)),
    look=dict(type="led"),
    dims=dict(opening_dia=F(1.53, tol=0.08)),
    profile=dict(
        kind="solids",
        base="its underside, its face flush with the top",
        c="photo",
        src="FIELD",
        tol=0.08,
        solids=[dict(cyl=[1.52, 1.27])],
    ),
    material="grey clear plastic",
    colour="#4a4a4c",
    finish="dull dark grey when off",
    light=dict(
        colour="#4d5cff",
        where="whole face; blue round the volume and FX LEVEL knobs; red, yellow or green round FX SELECT; blue, red or purple for BEAT",
    ),
    detail=["Off = dark grey dot, flush."],
    refs=[("KNOB", "close up"), ("FIELD", "all 30"), ("CLOSE", "lit and unlit"), ("MANUAL", "colours, p.11 and 20")],
    build=["Plug 1.53, flush."],
)

# ---- keys ------------------------------------------------------------------------------------------------------------
KX0, KX1, KY0, KY1 = XA + 0.15, 118.7, 40.75, 53.0
kw, kd, kcx, kcy = KX1 - KX0, KY1 - KY0, (KX0 + KX1) / 2, (KY0 + KY1) / 2
bar = (
    arc(kw / 2 - 1.7, -kd / 2 + 1.7, 1.7, -90, 0)
    + arc(kw / 2 - 1.7, kd / 2 - 1.7, 1.7, 0, 90)
    + [[-kw / 2, kd / 2], [-kw / 2, -kd / 2]]
)
circ = lambda x, y, d, n=40: [
    [round(x + d / 2 * math.cos(2 * math.pi * i / n), 3), round(y + d / 2 * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]
PLAYX, CUEX, KEYY = 99.45, 111.4, 46.9
P.part(
    "key_bar",
    "Key bar with two keys",
    "panel",
    dict(w=T(kw, None, 0.3), d=T(kd, None, 0.2), h=est(1.5, "only its face shows", 0.5)),
    look=dict(type="panel"),
    dims=dict(
        opening_w=T(26.55, "with the dark groove", 0.3),
        opening_d=T(12.6, "with the dark groove", 0.3),
        corner_r=KY(1.7, "the two corners toward the middle; the others end square at the glass", 0.3),
        groove_w=KY(0.35, tol=0.1),
        dish_dia=KY(8.1, "7.95 to 8.2 in three photos", 0.2),
        stands_out=C(0.3, "its front side shows in the tilted photo, the groove behind it is half hidden", 0.12),
    ),
    profile=dict(
        kind="solids",
        base="its underside",
        c="photo",
        src="KEYS+FIELD",
        tol=0.2,
        solids=[dict(xy=bar, holes=[circ(PLAYX - kcx, KEYY - kcy, 8.15), circ(CUEX - kcx, KEYY - kcy, 8.15)], h=1.5)],
    ),
    material=PLASTIC,
    colour="#bdbdba",
    finish="silver like the shell but with a coarser, leather-like grain",
    detail=[
        "One flexing piece per deck: its outer half is play, its inner half CUE. The two round dishes are part of it; they are separate pieces only in the test build.",
        "The right bar is the mirror image.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "tact switches on the board", 0.2)),
    refs=[
        ("KEYS", "right bar from straight above"),
        ("CLOSE", "both at an angle"),
        ("FIELD", "both from above"),
        ("BOARD", "the switches below"),
    ],
    build=["Bar 26.2 x 12.25 with two round corners, 0.35 groove round it.", "Press two dishes 8.1 mm wide into it."],
    unknown=["how it is held"],
)
dish = [[0, 0], [4.06, 0], [4.06, 1.4], [3.85, 1.34], [3.2, 1.2], [2.4, 1.08], [1.4, 1.0], [0, 0.98]]
for kid, name, col, off in (
    ("key_play", "Play / pause dish of the key bar", "#35c26a", "#4b4b4c"),
    ("key_cue", "CUE dish of the key bar", "#d22a3c", "#4b4b4c"),
):
    P.part(
        kid,
        name,
        "button",
        dict(
            dia=KY(8.1, "7.95 to 8.2 in three photos", 0.2), h=C(0.3, "its rim is level with the bar, 0.3 above the field", 0.15)
        ),
        look=dict(type="button", style="transport", light=col),
        dims=dict(dish_depth=est(0.45, "shaded like a shallow bowl; no side view into it", 0.25)),
        profile=dict(
            kind="solids", base="1.1 below the top face of the unit", c="photo", src="KEYS", tol=0.25, solids=[dict(rz=dish)]
        ),
        material=PLASTIC + ", clear sign",
        colour="#b5b5b2",
        finish="silver like the bar, grained, shallow round bowl",
        light=dict(colour=col, where="sign only"),
        detail=[
            "The sign is a clear window in the paint: dark grey when off, "
            + ("green when playing (blinks when pausing)" if kid == "key_play" else "red when a cue is set")
            + "."
        ],
        motion=dict(kind="press", axis="z", travel_mm=est(0.3, "tact switch on the board", 0.2)),
        refs=[("KEYS", "lit, from above"), ("CLOSE", "bowl at an angle"), ("MANUAL", "light states, p.18")],
        build=["Shallow bowl 8.1 wide in the bar, sign in clear plastic."],
        same_as=None if kid == "key_play" else "key_play",
    )

# ---- crossfader ------------------------------------------------------------------------------------------------------
SLY, SX0, SX1 = 58.8, 98.1, 151.9
P.part(
    "fader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=C(11.8, "along the slot, at its base", 0.3),
            d=C(5.1, None, 0.3),
            h=C(7.3, "above the top face; fit of 45 corner marks in five pictures", 0.4),
            color="#0f0f10",
            line=True,
            line_color="#ececea",
        )
    ),
    look=dict(type="crossfader"),
    dims=dict(top_w=C(8.5, tol=0.3), top_d=C(4.4, tol=0.3), line_w=C(0.8, tol=0.15)),
    profile=dict(
        kind="solids",
        base="top face of the unit",
        c="photo",
        src="CLOSE+MSCLOSE+HERO2",
        tol=0.3,
        solids=[
            dict(
                pts=[
                    [-5.9, 0.25],
                    [5.9, 0.25],
                    [5.9, 0.9],
                    [4.55, 6.75],
                    [4.35, 7.12],
                    [3.95, 7.3],
                    [-3.95, 7.3],
                    [-4.35, 7.12],
                    [-4.55, 6.75],
                    [-5.9, 0.9],
                ],
                d=6,
                colour="#0f0f10",
                within=dict(
                    side=[[-2.55, 0], [2.55, 0], [2.5, 1.0], [2.2, 7.0], [2.05, 7.3], [-2.05, 7.3], [-2.2, 7.0], [-2.5, 1.0]],
                    w=20,
                ),
            ),
            dict(box=[0.8, 4.2, 0.05], at=[0, 0, 7.28], colour="#ececea"),
            dict(pts=[[-0.4, 6.0], [0.4, 6.0], [0.4, 7.3], [-0.4, 7.3]], d=0.04, at=[0, 2.24, 0], colour="#ececea"),
        ],
    ),
    material="plastic",
    colour="#0f0f10",
    finish="fine matt black, white line across the top",
    detail=[
        "Its long side lies along the slot, unlike most crossfader caps.",
        "Seen from the front it is a trapezoid 11.8 below and 8.5 above; the upper edges are softly rounded.",
        "White line 0.8 wide over the top from rear to front and a short way down the front.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=T(45, "from the left stop at x 102.1 to the right stop", 0.8)),
    mount="pushed on the lever of the fader below",
    refs=[
        ("CLOSE", "at an angle"),
        ("LOW", "from the front"),
        ("MSCLOSE", "at an angle"),
        ("TOP", "at its left stop"),
        ("FIELD", "from above"),
    ],
    build=["Trapezoid from the front, slight taper from the side.", "Round the upper edges 0.4.", "White line."],
    unknown=["bore for the lever"],
)
P.part(
    "fader_slot",
    "Crossfader slot",
    "fader_slot",
    dict(w=T(SX1 - SX0, None, 0.4), d=T(1.5, None, 0.15), h=est(1.3, "wall thickness", 0.4)),
    look=dict(type="fader_slot"),
    profile=dict(
        kind="solids",
        base="its floor, 2.6 below the top face",
        c="photo",
        src="TOP",
        tol=0.3,
        solids=[
            dict(box=[56, 5, 0.3], colour="#0a0a0b"),
            dict(box=[52, 0.5, 0.25], at=[0, 0, 0.3], colour="#3c3c3e", metal=True),
        ],
    ),
    material="dark opening; black fader body below",
    colour="#0a0a0b",
    finish="matt black",
    refs=[("TOP", "place and size"), ("CLOSE", "close up"), ("BOARD", "fader body on the board")],
    build=["Straight slot 53.8 x 1.5 with square ends in the control field, black below."],
    unknown=["fader type"],
)

# ---- sockets and keys on the walls -----------------------------------------------------------------------------------
P.part(
    "jack",
    "3.5 mm jack with metal ring",
    "socket",
    dict(dia=RM(6.0, "outer edge of the ring", 0.2), protrude=est(0.0, "ring about level with the silver wall", 0.2)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(
        ring_dia=RM(6.0, tol=0.2),
        mouth_dia=RM(4.2, "outer edge of its wide bevel"),
        bore_dia=tp(3.6, "std:jack_3_5_plain_samesky_sj1_353", "usual bore"),
        depth_seen=est(12, "a 3.5 mm plug is 14 mm long", 2),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="REARMAKER+REARPHOTO",
        tol=0.2,
        solids=[
            dict(
                rz=[[1.8, -2.5], [3.0, -2.5], [3.0, -0.1], [2.9, 0], [2.25, 0], [1.8, -0.75], [1.8, -2.5]],
                colour="#a59f8c",
                metal=True,
            ),
            dict(rz=[[1.8, -12], [2.9, -12], [2.9, -2.5], [1.8, -2.5], [1.8, -12]], colour="#0b0b0c"),
            dict(cyl=[5.8, 0.4], at=[0, 0, -12.4], colour="#050506"),
        ],
    ),
    material="nickel or pale gold plated ring, black socket behind it",
    colour="#a59f8c",
    finish="satin metal face with fine turning marks, bright wide bevel into the bore",
    detail=[
        "The ring sits in the round notch of the silver wall; its lower half lies in the black case.",
        "Same piece four times.",
    ],
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[
        ("REARPHOTO", "close up"),
        ("FRONTPHOTO", "close up"),
        ("REARMAKER", "straight on"),
        ("REARCLOSE", "close up"),
        ("BOARD", "the four jacks on the board"),
    ],
    build=["Turn the ring with its bevel, black tube behind it."],
    unknown=["maker and type"],
)
P.part(
    "usb_mini",
    "USB mini-B socket",
    "socket",
    dict(w=R(7.7, "outer edge of the steel shell", 0.3), hgt=R(3.9, None, 0.3), protrude=est(0.0, "level with the wall", 0.2)),
    look=dict(type="socket", style="usb_mini_b"),
    dims=dict(shell_t=est(0.35, "usual sheet", 0.1), tongue_w=est(4.0, "usual plug face", 0.5)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="REAR+REARCLOSE",
        tol=0.3,
        solids=[
            dict(
                xy=[
                    [-3.85, -1.95],
                    [3.85, -1.95],
                    [3.85, 0.1],
                    [3.25, 1.0],
                    [3.25, 1.95],
                    [-3.25, 1.95],
                    [-3.25, 1.0],
                    [-3.85, 0.1],
                ],
                holes=[[[-3.5, -1.6], [3.5, -1.6], [3.5, 0.0], [2.9, 0.85], [2.9, 1.6], [-2.9, 1.6], [-2.9, 0.85], [-3.5, 0.0]]],
                h=6,
                at=[0, 0, -6],
                colour="#b5b3ad",
                metal=True,
            ),
            dict(box=[7.4, 3.6, 0.3], at=[0, 0, -6.2], colour="#0a0a0b"),
            dict(box=[4.4, 1.0, 4.6], at=[0, -0.25, -6], colour="#c9c9c6"),
            *[dict(box=[0.3, 0.1, 4.2], at=[-1.6 + 0.8 * i, 0.3, -5.9], colour="#c8a24a", metal=True) for i in range(5)],
        ],
    ),
    material="steel shell, light grey tongue, five gold contacts",
    colour="#b5b3ad",
    finish="bright",
    detail=["The narrower side of the shell points down to the desk."],
    refs=[("REARCLOSE", "close up"), ("REARPHOTO", "close up"), ("REAR", "place and size")],
    build=["Shell outline, tongue and contacts."],
    unknown=["maker and type"],
)
P.part(
    "sd_slot",
    "SD card slot",
    "socket",
    dict(
        w=photo(24.6, "ENDMAKER", None, 0.6),
        hgt=E(3.05, "opening between the black case and the silver wall"),
        protrude=est(0.0, "open notch", 0.1),
    ),
    look=dict(type="socket", style="sd_card"),
    dims=dict(card_w=est(24.0, "standard width of an SD card", 0.1), depth_seen=est(4, "ribs show inside", 2)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="END+UCORNER",
        tol=0.4,
        solids=[
            dict(box=[24.5, 3.0, 0.4], at=[0, 0, -4.5], colour="#060607"),
            dict(box=[24.5, 0.3, 4], at=[0, -1.35, -4.4], colour="#101012"),
            *[dict(box=[0.8, 2.6, 0.6], at=[x, 0.1, -4.1], colour="#2d3a44") for x in (-6.5, 5.0)],
        ],
    ),
    material="black opening, holder on the board behind it",
    colour="#0b0b0c",
    finish="dark",
    detail=["The card goes in with its label up and stands out about 11 mm in the review photo when not pushed in."],
    refs=[
        ("END", "straight on"),
        ("ENDPHOTO", "with a card"),
        ("UCORNER", "from below, with ribs inside"),
        ("ENDUSED", "second unit"),
    ],
    build=["Notch 24.6 x 3.05 at the lower edge of the right wall, dark inside."],
    unknown=["how deep a pushed-in card sits"],
)
P.part(
    "power_key",
    "Power key",
    "switch",
    dict(
        w=photo(9.7, "ENDMAKER", "10.0 with its gap", 0.4),
        hgt=E(2.8, "3.1 with its gap"),
        protrude=photo(0.8, "ENDPHOTO", "stands out of the wall", 0.3),
    ),
    look=dict(type="switch", style="push", cap_color="#b8b2a6"),
    dims=dict(opening_w=photo(10.1, "ENDMAKER", None, 0.4), opening_h=E(3.1), end_r=E(1.4)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="END+ENDPHOTO",
        tol=0.3,
        solids=[dict(box=[9.7, 2.8, 2.6], r=1.395, bevel=0.35, at=[0, 0, -1.8])],
    ),
    material="metal or metallised plastic",
    colour="#b8b2a6",
    finish="smooth satin metal, softly rounded edge",
    detail=["Stadium shape. Also wakes and locks the unit."],
    motion=dict(kind="press", axis="x", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("END", "straight on"), ("ENDPHOTO", "close up"), ("ENDUSED", "second unit"), ("MANUAL", "right side, p.6")],
    build=["Stadium 9.7 x 2.8 with a 0.35 rounded edge."],
)

# ---- loose pieces ----------------------------------------------------------------------------------------------------
P.part(
    "usb_cable",
    "USB cable, A to mini-B",
    "cable",
    dict(w=est(1000, "coiled in every picture; a usual length", 400), d=est(16, "usual A plug", 2), h=est(8, "usual A plug", 1)),
    look=dict(type="cable"),
    profile=dict(
        kind="solids",
        base="desk",
        c="est",
        src="CABLE",
        tol=5,
        solids=[
            dict(path=[[-60, 0, 4], [-20, 18, 4], [20, -18, 4], [60, 0, 4]], dia=3.5, colour="#141415"),
            dict(box=[34, 16, 8], r=1, at=[-76, 0, 0], colour="#141415"),
            dict(box=[19, 12, 4.5], at=[-102, 0, 1.7], colour="#b9b9ba", metal=True),
            dict(box=[24, 11, 8], r=1, at=[71, 0, 0], colour="#141415"),
            dict(box=[7, 6.8, 3], at=[86, 0, 2.5], colour="#b9b9ba", metal=True),
        ],
    ),
    material="black PVC cable, steel plugs",
    colour="#141415",
    finish="matt black",
    refs=[("CABLE", "whole cable"), ("CABLE2", "plugs"), ("BOX", "in the box")],
    build=["Loose piece in the box; sizes are estimates."],
    unknown=["length and plug housings: no picture with a scale"],
)
P.part(
    "charger",
    "USB charger with exchangeable mains plug",
    "other",
    dict(w=est(60, "beside other pieces in the box photo", 15), d=est(40, "same", 12), h=est(28, "same", 10)),
    look=dict(type="other"),
    profile=dict(
        kind="solids", base="desk", c="est", src="BOX", tol=15, solids=[dict(box=[60, 40, 28], r=5, bevel=1.5, colour="#161617")]
    ),
    material="black plastic",
    colour="#161617",
    finish="satin black",
    detail=["Lies in the box with slide-on plugs for several countries."],
    refs=[("BOX", "in the box"), ("PLUGS", "plugs")],
    build=["Loose piece in the box; shape only roughly known."],
    unknown=["true shape and size, output socket"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------
P.place("top_shell", "case.shell", 125, 33, ZW)
P.place("control_field", "case.control_field", T((XA + XB) / 2), 33, Hf - 1.3, parent="case.shell")
P.place("bottom_case", "case.bottom", 125, 33, Z0, parent="case.shell")
P.place("centre_plate", "under.plate", U(124.9), 33, Z0, parent="case.bottom")
P.place("badge", "under.badge", U(125), U(33), Z0, face="bottom", parent="under.plate")
P.place("type_label", "under.label", U(47.05), U(32.4), Z0, face="bottom", parent="case.bottom")
P.place(
    "main_board",
    "inside.board",
    photo(125, "BOARD", None, 3),
    photo(33, "BOARD", None, 3),
    est(4.5, "the jacks and the USB socket stand on its upper side and their middles lie 8.05 to 8.6 above the desk", 0.8),
    parent="case.bottom",
)
for i, x in enumerate((10.6, 239.4)):
    for j, y in enumerate((10.9, 55.1)):
        P.place("foot", f"under.foot_{i}{j}", U(x), U(y), 0, parent="case.bottom")
for i, x in enumerate((5.8, 244.2)):
    for j, y in enumerate((5.3, 60.7)):
        P.place("case_screw", f"under.case_screw_{i}{j}", U(x), U(y), 2.9, face="bottom", parent="case.bottom")
for i, x in enumerate((91.2, 158.8)):
    for j, y in enumerate((11.2, 54.8)):
        P.place("plate_screw", f"under.plate_screw_{i}{j}", U(x), U(y), 1.4, face="bottom", parent="under.plate")
P.place("glass_left", "deck_a.glass", T((GX0 + XA) / 2), T((GY0 + GY1) / 2), Hf - 1.1, parent="case.shell")
P.place("glass_right", "deck_b.glass", T((GX1 + XB) / 2), T((GY0 + GY1) / 2), Hf - 1.1, parent="case.shell")
for s, x in (("a", 47.05), ("b", 202.5)):
    P.put("lcd", f"deck_{s}.screen", (T(x), T(33.2)), f"deck_{s}", f"Touch screen {s.upper()}", z_base=Hf - 1.05)
XK = (103.2, 124.95, 146.65)
KN = [
    ("deck_a.volume", 0, 12.33, "VOLUME-A", "deck_a"),
    ("fx.level", 1, 12.33, "FX LEVEL", "fx"),
    ("deck_b.volume", 2, 12.33, "VOLUME-B", "deck_b"),
    ("deck_a.function", 0, 30.62, "FUNCTION-A", "deck_a"),
    ("fx.select", 1, 30.62, "FX SELECT", "fx"),
    ("deck_b.function", 2, 30.62, "FUNCTION-B", "deck_b"),
]
for id, i, y, word, sec in KN:
    P.put("knob", id, (F(XK[i], tol=0.25), F(y)), sec, word.title() + " knob, turn and push", label=word)
for id, i, y, word, sec in KN:
    if "function" in id:
        continue
    for k in range(7):
        a = math.radians(-108 + 36 * k)
        P.put(
            "light_guide",
            f"{id}_light_{k + 1}",
            (
                F(round(XK[i] + 8.15 * math.sin(a), 2), "ring radius 8.15, one light every 36 degrees"),
                F(round(y - 8.15 * math.cos(a), 2)),
            ),
            sec,
            f"{word.title()} light {k + 1} of 7",
            z_base=Hf - 1.29,
        )
for s, x in (("a", 122.95), ("b", 127.05)):
    P.put("light_guide", f"deck_{s}.beat", (F(x), F(46.9)), f"deck_{s}", f"Beat light {s.upper()}", z_base=Hf - 1.29)
P.place("key_bar", "deck_a.key_bar", T(kcx), T(kcy), Hf - 1.2, parent="case.shell")
P.place("key_bar", "deck_b.key_bar", T(250 - kcx), T(kcy), Hf - 1.2, parent="case.shell", mirror=True)
for s, px, cx_ in (("a", PLAYX, CUEX), ("b", 250.0 - PLAYX, 250.0 - CUEX)):
    P.put("key_play", f"deck_{s}.play", (F(px), F(KEYY)), f"deck_{s}", f"Play / pause {s.upper()}", z_base=Hf - 1.1)
    P.put("key_cue", f"deck_{s}.cue", (F(cx_), F(KEYY)), f"deck_{s}", f"Cue {s.upper()}", z_base=Hf - 1.1, label="CUE")
P.place("fader_slot", "mixer.slot", T(125), T(SLY), Hf - 2.6, parent="case.shell")
P.put(
    "fader_cap",
    "mixer.crossfader",
    (T(125), C(58.7)),
    "mixer",
    "Crossfader",
    type="crossfader",
    slot=dict(y=T(SLY), x0=T(SX0), x1=T(SX1), w=T(1.5)),
)
for id, x, word in (("rear.line_in", JACKR[0], "LINE IN"), ("rear.line_out", JACKR[1], "LINE OUT")):
    P.put("jack", id, (R(x), R(JZ)), "rear", word.title() + ", 3.5 mm stereo", face="rear", label=word)
P.put("usb_mini", "rear.usb", (R(USBX), R(USBZ)), "rear", "USB mini-B, charge and data", face="rear")
for id, x, word in (("front.mic", JACKF[0], "MIC"), ("front.phones", JACKF[1], "PHONES")):
    P.put(
        "jack",
        id,
        (photo(x, "FRONTCLOSE", None, 0.5), RM(JZ, tol=0.3)),
        "front",
        word.title() + ", 3.5 mm",
        face="front",
        label=word,
    )
P.put(
    "sd_slot", "right.sd", (photo(25.4, "ENDMAKER", None, 0.6), E(7.47)), "right", "SD card slot", face="right", label="SD CARD"
)
P.put("power_key", "right.power", (photo(49.2, "ENDMAKER", None, 0.6), E(8.3)), "right", "Power", face="right")
P.place("usb_cable", "box.usb_cable", 125, 150, 0, shown=False)
P.place("charger", "box.charger", 125, 220, 0, shown=False)

# ---- 5. print --------------------------------------------------------------------------------------------------------
for word, x, w, y in (
    ("VOLUME-A", 103.05, 9.8, 19.55),
    ("FX LEVEL", 124.9, 8.6, 19.55),
    ("VOLUME-B", 146.6, 9.8, 19.5),
    ("FUNCTION-A", 103.05, 12.0, 38.0),
    ("FX SELECT", 124.9, 9.7, 38.0),
    ("FUNCTION-B", 146.6, 12.0, 38.0),
    ("BEAT", 124.95, 4.5, 49.9),
):
    P.text(word, [x - w / 2, y - 0.73, x + w / 2, y + 0.73], "FIELD", color=INK, font="humanist sans (like Segoe or Frutiger)")
for s, px, cx_ in (("a", PLAYX, CUEX), ("b", 250.0 - PLAYX, 250.0 - CUEX)):
    P.text("CUE", [cx_ - 2.5, KEYY - 0.97, cx_ + 2.5, KEYY + 0.97], "KEYS", color="#4b4b4c", lit="#d22a3c", level=-0.06)
    P.print(
        "printed_icon",
        [px - 1.75, KEYY - 0.95, px + 1.75, KEYY + 0.95],
        "KEYS",
        color="#4b4b4c",
        lit="#35c26a",
        level=-0.06,
        icon="play triangle and two pause bars",
        outlines=[
            [[px - 1.75, KEYY - 0.85], [px - 0.3, KEYY], [px - 1.75, KEYY + 0.85]],
            [[px + 0.35, KEYY - 0.95], [px + 0.8, KEYY - 0.95], [px + 0.8, KEYY + 0.95], [px + 0.35, KEYY + 0.95]],
            [[px + 1.25, KEYY - 0.95], [px + 1.7, KEYY - 0.95], [px + 1.7, KEYY + 0.95], [px + 1.25, KEYY + 0.95]],
        ],
    )
for i, n in enumerate((30, 20, 10, 0, 10, 20, 30)):
    x = 124.95 + (i - 3) * 7.47
    w = 0.95 if n == 0 else 2.0
    P.text(str(n), [x - w / 2, 55.7, x + w / 2, 57.1], "TOP", color="#4a4a4b")
    P.print(
        "printed_icon",
        [x - 0.32, 61.0, x + 0.32, 61.95],
        "TOP",
        color=INK,
        icon="small triangle pointing to the player",
        outline=[[x - 0.32, 61.0], [x + 0.32, 61.0], [x, 61.95]],
    )
for s, x in (("A", 86.1), ("B", 163.6)):
    P.text("Track", [x - 2.45, 8.55, x + 2.45, 10.15], "TOP", color="#6f7072", font="humanist sans")
    P.print("printed_fill", [x - 1.8, 11.65, x + 1.8, 15.1], "TOP", color="#7a7b7d", corner_r=0.35)
    P.text(s, [x - 0.9, 12.2, x + 0.9, 14.5], "TOP", color="#101112")
for word, x, w, face, src in (
    ("LINE IN", 207.2, 6.7, "rear", "REAR"),
    ("LINE OUT", 193.3, 9.1, "rear", "REAR"),
    ("MIC", 210.7, 3.7, "front", "FRONTUSED"),
    ("PHONES", 224.8, 8.4, "front", "FRONTUSED"),
):
    P.text(
        word,
        [x - w / 2, 13.15 if face == "rear" else 12.9, x + w / 2, 14.75 if face == "rear" else 14.5],
        src,
        face=face,
        color=INK,
        font="humanist sans",
    )
ux, uz = 177.1, 12.95
PX = 3.5 / 49  # the sign was read on REARCLOSE, 49 px long; its own axis leans 5 px


def usb_sign(px, py):
    return [round(ux + 1.75 - (px - 561) * PX, 3), round(uz + (490 - (px - 561) * 5 / 49 - py) * PX, 3)]


def stroke(pts, w=2.4):
    "a band w px wide along the points"
    a, b = [], []
    for k, (x, y) in enumerate(pts):
        (x0, y0), (x1, y1) = pts[max(k - 1, 0)], pts[min(k + 1, len(pts) - 1)]
        n = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / n * w / 2, (x1 - x0) / n * w / 2
        a.append(usb_sign(x + nx, y + ny))
        b.append(usb_sign(x - nx, y - ny))
    return a + b[::-1]


dot = lambda x, y, r: [
    usb_sign(x + r * math.cos(2 * math.pi * k / 20), y + r * math.sin(2 * math.pi * k / 20)) for k in range(20)
]
P.print(
    "printed_icon",
    [ux - 1.75, uz - 0.9, ux + 1.75, uz + 0.9],
    "REARCLOSE",
    face="rear",
    color=INK,
    icon="USB trident: arrow toward the right end of the unit, round dot at the other end, a branch with a square above and one with a round dot below",
    outlines=[
        stroke([(566, 489.5), (606, 485.4)]),
        [usb_sign(561, 490), usb_sign(568, 486.6), usb_sign(568, 492.6)],
        dot(606, 485.4, 3.4),
        stroke([(591, 487), (588, 484), (584, 481.3), (580, 480.3), (574, 480.2)]),
        [usb_sign(571, 478), usb_sign(576, 477.8), usb_sign(576, 482.8), usb_sign(571, 483)],
        stroke([(596, 487), (593, 491), (589, 494.5), (583, 497.3), (576, 498.8)]),
        dot(575.5, 499, 2.9),
    ],
)
P.brand([97.3, 7.4, 152.0, 12.3], "REAR", "emblem and name of the partner, engraved and filled dark", face="rear")
P.text("SD CARD", [19.1, 10.2, 27.3, 11.75], "ENDMAKER", face="right", color=INK, font="humanist sans")
P.print(
    "printed_icon",
    [28.4, 10.15, 31.3, 11.85],
    "ENDPHOTO",
    face="right",
    color=INK,
    icon="SD card lying on its side: the corner at the lower left is cut, a line for the contacts near its right edge",
    line_mm=0.2,
    outlines=[
        [[28.4, 10.15], [30.9, 10.15], [31.3, 10.6], [31.3, 11.85], [28.4, 11.85]],
        [[28.4, 10.15], [28.9, 10.15], [28.9, 11.85], [28.4, 11.85]],
    ],
)
ring = [
    [round(49.2 + q * math.sin(math.radians(a)), 3), round(11.7 + q * math.cos(math.radians(a)), 3)]
    for q, seq in ((0.95, range(35, 326, 10)), (0.7, range(325, 34, -10)))
    for a in seq
]
P.print(
    "printed_icon",
    [48.25, 10.75, 50.15, 12.85],
    "ENDMAKER",
    face="right",
    color=INK,
    icon="power sign: an open ring with a short bar through the gap",
    outlines=[ring, [[49.08, 11.75], [49.32, 11.75], [49.32, 12.85], [49.08, 12.85]]],
)


# ---- 6. proof and words ----------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="used unit laid flat with the frame of the printed marks")
for k, n in (
    ("HERO", "hero"),
    ("HERO2", "hero2"),
    ("CLOSE", "close"),
    ("MSCLOSE", "msclose"),
    ("REAR", "rear"),
    ("USED_FIELD", "usedfield"),
):
    if os.path.exists(f"{P.raw}/work/cam-{n}.json"):
        P.camera_file(k, f"work/cam-{n}.json")
P.gaps = [
    "The size 240 x 115 x 22 mm of the device list is wrong: the maker's listings say 250 x 66 x 16.8 mm and the photos agree.",
    "left: no picture straight on the left end was found; it is plain in every angled picture (review photo djworx 49, maker photos) and in the manual, no controls.",
    "No drawing with sizes and no service manual was found. The pictures of the sides in the manual are renders of only 1.4 px per mm: used for the layout, not for sizes.",
    "inside: only the main board from above and the opened middle of the underside are on pictures; battery, displays and their holders are not.",
    "Not visible, so estimated: wall thickness, glass thickness, depth of the round dishes in the keys (0.45 +- 0.25), thickness of plate and badge, screw threads, board height, shaft of the knobs.",
    "Checks not done: camera.py solve (the cameras are solved from printed marks found by an own script, then camera.py points); no camera for the front wall alone: MIC and PHONES come from an almost side-on render, one photo and the manual (0.3 to 0.5 mm). Right end: 0.6 mm.",
    "In the Blender test build the words Track and A / B are not shown, because the kit prints only on the plate of the control field; their places are in the print list.",
    "The fader cap and play / CUE signs were measured on the PDJ edition and the Monster edition alike; no difference was seen except the partner's marks and the badge.",
    "Charger, plug adapters and USB cable are only seen in the box: their sizes are estimates. The zip case and pouch of some sales are not modelled.",
    "Type label: its words and the place of each line are in the piece 'type_label' (the kit has no print list for the underside). The emblem on badge, label, rear wall and screens stays blank.",
    "Yahoo Auctions Japan gave one listing, Hard Off had none, the used-photo search found none. eBay, Reverb and several shops turn the tool away; links kept.",
]
P.brief = dict(
    summary="Pocket two-screen DJ system, a flat silver bar of 250 x 66 x 16.8 mm: two glossy black touch screens, between them a silver field with six chrome-capped ribbed knobs in light rings, two key bars with round dished keys and a short crossfader; blue-black soft-touch bottom case with a silver centre plate.",
    start_from="No measured device shares its shapes; start from the numbers here.",
    new_shapes=[
        "silver wall whose lower edge runs in S curves to a cusp",
        "round notches of the wall over ringed jacks",
        "bent centre plate with round badge",
        "key bar with two round dishes",
        "ribbed knob with 16 ribs, chrome flange and turned top",
        "crossfader cap lying along its slot",
    ],
)
P.play = [
    "VOLUME-A and VOLUME-B: turn = level of the track, the ring of seven blue lights shows it; push and turn = microphone (A) or headphone (B) level.",
    "FUNCTION-A and FUNCTION-B: turn and push to move and choose on the screen of that side.",
    "FX SELECT: turn to one of six effects, the light shows it; the rightmost place is Kill. FX LEVEL: strength of the effect, or master level.",
    "Play and CUE keys: start, pause and cue of each track; the signs light green and red.",
    "BEAT lights: blink with the beat; also show charging and analysis.",
    "Crossfader: from track A to track B.",
    "Screens: touch turntable, mixer, pads and settings; we show our own picture.",
    "Power key: hold to switch on and off.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
