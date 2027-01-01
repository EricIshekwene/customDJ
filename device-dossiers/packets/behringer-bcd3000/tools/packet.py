"""Behringer B-CONTROL DEEJAY BCD3000 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Axes: x from the left end, y in plan from the rear wall toward the player, z above the desk (feet 6 mm).
x and y come from the vector top view on page 6 of the manual (each of the two panels is drawn square onto its own face; Y() turns that
into plan). Heights come from nine photos of used units whose cameras were solved together on about 200 marks (0.5 to 1 px = 0.2 to 0.3 mm).
"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "behringer-bcd3000"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/rukovodstvo_polzovatelya_behringer_bcd_3000_b_control_deejay.pdf"

# ---- 1. sources ---------------------------------------------------------------------------------------------------------------
P.source("TOP", MAN, page=6, title="User manual p.6: top view, vector drawing", tag="drw", tol=0.3)
P.source("REAR_D", MAN, page=7, title="User manual p.7: rear view, vector drawing", tag="drw", tol=0.5)
P.source("CTRL", MAN, page=7, title="User manual p.6 to 8: what every control does")
P.source("SPEC", MAN, page=15, title="User manual p.15: specifications")
P.source("QSG", "manual/8850233098270.pdf", title="Quick start guide of the maker: same specifications")
P.source(
    "BCD2000",
    "manual/2bd88d62-cd62-4ddd-8cfd-d82a36706b80.pdf",
    title="BCD2000 (older sister unit) specification sheet: W x H x D 330 x 100 x 300 mm",
    kind="manual",
)
u = lambda key, f, t, tol=0.4: P.source(key, f, title=t, tag="photo", tol=tol)
u("ABOVE", "photo/marktplaats_c4f4400b-bead-4628-b4b6-d46cf07104a7.jpg", "Used unit from above, whole (solved camera)")
u("FR_R", "photo/marktplaats_e429151c-b1fd-46b6-bf5b-526c37bc6653.jpg", "Used unit, front right three-quarter (solved camera)")
u("RE_A", "photo/marktplaats_57f9162b-2c7e-411c-87cf-aa70fce672fb.jpg", "Used unit, rear at an angle (solved camera)")
u("RE_S", "photo/yimg_i-img1200x900-17896151517464qes23i615.jpg", "Used unit, rear straight on (solved camera)", 0.6)
u("RE_L", "photo/marktplaats_3753f7ed-4ef5-4d9a-a205-e28d066e96bb.jpg", "Used unit, rear close: switch, mains, USB", 0.3)
u("RE_R", "photo/marktplaats_1097be9e-da32-415c-9893-6b18de437ea5.jpg", "Used unit, rear close: outputs, inputs, microphone", 0.3)
u("A0", "photo/yimg_i-img1200x900-17896151516586vqxbg741312.jpg", "Used unit, front three-quarter (solved camera)")
u("A1", "photo/yimg_i-img1200x900-178961515171360nytg016940.jpg", "Used unit, decks and mixer from above (solved camera)")
u("UPR", "photo/yimg_i-img1200x900-178961515184565m2f8i67294.jpg", "Used unit, upper right corner close")
u("UPP", "photo/yimg_i-img1200x900-17896151518521sxchvu342.jpg", "Used unit, upper panel close")
u("REP", "photo/yimg_i-img1200x900-17896151518638a3s8pz8095.jpg", "Used unit, rear printing close")
u("B0", "photo/yimg_i-img1200x1200-1783058392839819zl53v98.jpg", "Used unit, front left three-quarter (solved camera)")
u("B1", "photo/yimg_i-img1200x1200-1783058392839900kdr22b8.jpg", "Used unit, upper right knobs close")
u("B2", "photo/yimg_i-img1200x1200-1783058392839928zlo0oj8.jpg", "Used unit, left cheek and top (solved camera)")
u("B3", "photo/yimg_i-img1200x1200-1783058392839953ptxxvr8.jpg", "Used unit, rear right corner and right cheek (solved camera)")
u("FXC", "photo/yimg_i-img1200x1200-17830583928399804nueus8.jpg", "Used unit, FX knobs and keys close")
u("UNDER", "photo/yimg_i-img1200x1200-17830583928400064jhmmk8.jpg", "Used unit, underside", 0.7)
P.source(
    "M_TOP",
    "Image_BE_0700-AAB_BCD3000_Top_XL.png",
    title="Maker render, top (newer print: MAIN; heights are squashed by 0.906)",
    tag="photo",
    tol=1,
)
P.source("M_FRONT", "Image_BE_0700-AAB_BCD3000_Top-Front_XL.png", title="Maker render, front from above", tag="photo", tol=1)
P.source("M_LEFT", "Image_BE_0700-AAB_BCD3000_Left_XL.png", title="Maker render, left", tag="photo", tol=1)
P.source("M_RIGHT", "Image_BE_0700-AAB_BCD3000_Right_XL.png", title="Maker render, right", tag="photo", tol=1)
P.source("M_REAR", "Image_BE_0700-AAB_BCD3000_Rear_XL.png", title="Maker render, rear", tag="photo", tol=1)
ALL = "B0+B2+ABOVE+FR_R+A0"

ph = lambda v, s, w, t=0.4: photo(v, s, w, t)
S10, C10, T5 = math.sin(math.radians(10.7)), math.cos(math.radians(10.7)), 0.0875
FOOT = photo(6.0, "M_REAR+UNDER", "5.5 mm in the squashed maker render, 6.1 when put right", 1.0)
ZA, ZB = 72.29, 45.74  # height of the rear panel at drawing y 54 (plan 57.21), of the front panel at y 180
rearZ = lambda y: ZA - (y - 57.21) * math.tan(math.radians(10.7))
frontZ = lambda y: ZB - (y - 180) * T5


def Y(v):  # y of the manual's drawing (square onto each panel) -> plan
    v = float(v)
    return round(57.21 + (v - 54) * C10 if v < 107.6 else 180 + (v - 180) * 0.9962, 2)


dx = lambda v, w="top view": drw(v, "TOP", w, 0.3)
dy = lambda v, w="top view, turned into plan": drw(Y(v), "TOP", w, 0.35)

# ---- 2. body ------------------------------------------------------------------------------------------------------------------
W, D = pub(330, "SPEC"), photo(
    290.5, "ABOVE+A0+B2", "front edge of the case; the maker's 300 also counts the sockets at the rear", 0.8
)
H = photo(74.5, "RE_S", "where the hood starts to round over at the rear", 1.0)
STEP = 109.7
LINE = [
    (0, H),
    (1.3, 78.4),
    (4.0, 80.9),
    (8.5, 81.5),
    (57.21, ZA),
    (102.2, 63.8),
    (106.4, 62.0),
    (108.7, 58.8),
    (STEP, round(frontZ(STEP), 2)),
    (180, ZB),
    (263.5, round(frontZ(263.5), 2)),
    (D, round(frontZ(263.5) - 1.4, 2)),
]
P.slope(
    LINE,
    ALL,
    tol=0.5,
    note="middle line of the top: [y, z]. Hood with a 9 mm round at the rear, rear panel falling 10.7 degrees, round front edge of the hood and a 10 mm step at y 102 to 110, front panel falling 5.0 degrees. The last run (y 263.5 to 290.5) only closes the line: there the ribbed apron, a piece of its own, curves down to the desk.",
)
P.identity = dict(
    brand="Behringer",
    model="B-CONTROL DEEJAY BCD3000",
    maker="Behringer",
    category="controller",
    decks=2,
    mixer_channels=2,
    status="discontinued",
    colours=["black"],
    versions="Units sold from 2007 print MASTER and MASTER OUTPUT, the ear-in-a-triangle maker logo and a TRAKTOR LE ENABLED sticker (all photos of real units). The maker's present pictures show MAIN and MAIN OUTPUT and a new logo. This packet follows the real units.",
    naming="Never draw the maker's name or logo; blank zones are marked.",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(3, "the ends are bowed cheeks, not a rounded plate", 1),
    published=dict(
        width_mm=W,
        height_mm=pub(100, "SPEC", "approx., with knobs"),
        depth_mm=pub(300, "SPEC", "approx., with sockets"),
        weight_kg=pub(2.5, "SPEC", "approx."),
    ),
    measured=dict(
        knob_top_above_desk_mm=photo(92.8, ALL, "tops of the rear knob row", 1.2),
        front_panel_rear_edge_mm=photo(51.9, ALL, "front panel at the step", 0.5),
        front_panel_front_edge_mm=photo(38.45, ALL, "front panel at the apron seam", 0.5),
    ),
    feet=dict(count=4, shape="wedge, 6 x 19 mm"),
    engine=dict(
        body_color="#1b1c1e",
        face_color="#1b1c1e",
        top_color="#202124",
        legend_color="#dcd8ca",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(part="top shell and cheeks", material="ABS (est)", finish="fine matt grain", color="#202124", src="B2"),
    dict(
        part="bottom tray with rear wall",
        material="sheet steel (est: flat, folded, pressed pockets)",
        finish="black paint, matt",
        color="#1d1e20",
        src="UNDER",
    ),
    dict(part="knobs, keys, fader caps", material="ABS (est)", finish="satin silver paint", color="#c9cac8", src="B0"),
]
P.specs = dict(
    power="mains 100 to 240 V, 50/60 Hz, 7 W, IEC inlet for a two-pole cable; built-in supply",
    fuse="T 1 A H 250 V, inside",
    usb="USB 1.1 full speed, type B",
    weight_kg=2.5,
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="mains inlet, two-pole (IEC C8)", count=1),
    dict(panel="rear", what="phono (RCA) sockets: MASTER OUTPUT L R, INPUT B L R, INPUT A L R", count=6),
    dict(panel="rear", what="microphone, XLR female", count=1),
    dict(panel="rear", what="ground screw GND", count=1),
    dict(panel="front", what="headphones, 6.35 mm stereo jack in the recess of the apron", count=1),
]

# ---- 3. pieces ----------------------------------------------------------------------------------------------------------------
BLK, SIL, RED = "#202124", "#c9cac8", "#ff2a2a"
XL, XR = dx(17.17, "seam of the left cheek"), dx(312.56, "seam of the right cheek")
CW = XR - XL
CM = (float(XL) + float(XR)) / 2
RND = lambda v: round(float(v), 3)


def ring(n, r, a0=0.0):
    return [
        (r * math.sin(math.radians(a0 + 360 * i / n)), -r * math.cos(math.radians(a0 + 360 * i / n)), a0 + 360 * i / n)
        for i in range(n)
    ]


P.part(
    "top_cover",
    "Top shell: hood and control panel",
    "plate",
    dict(
        w=CW,
        d=drw(263.5, "TOP", "rear wall to the apron seam", 0.4),
        h=est(2.5, "usual wall of a moulded shell; not visible", 0.7),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=BLK,
    finish="fine matt grain, dark charcoal",
    dims=dict(seam_x0=XL, seam_x1=XR),
    detail=[
        "One moulding with the apron and the rear strip of the hood; here they are separate pieces only because they face other ways.",
        "Seams of 0.4 mm to both cheeks at x 17.2 and 312.6, straight from rear to front.",
    ],
    refs=[
        ("TOP", "outline, seams and openings"),
        ("ABOVE", "whole face"),
        ("B2", "slope, step and round edges"),
        ("A1", "front panel"),
    ],
    build=[
        "Bend a plate along the top line of the body.",
        "Round the rear edge (9 mm) and the front edge of the hood (6 mm).",
        "Cut the openings of knobs, keys, jogs, faders and lamps.",
    ],
    unknown=["wall thickness", "screw posts inside"],
)
GR = [(270.3, 33.2), (273.7, 30.8), (277.4, 28.0), (281.4, 24.7), (284.5, 20.5), (287.6, 16.2), (289.9, 11.3)]
AY = 276.0


def apron():
    pts, line = [(263.5, frontZ(263.5))], [(263.5, frontZ(263.5))] + GR + [(290.5, 8.0)]
    for i in range(1, len(line) - 1):
        (a, b), (c, d), (e, f) = line[i - 1], line[i], line[i + 1]
        L1, L2 = math.hypot(c - a, d - b), math.hypot(e - c, f - d)
        t1, t2 = ((c - a) / L1, (d - b) / L1), ((e - c) / L2, (f - d) / L2)
        n = (-(t1[1] + t2[1]) / 2, (t1[0] + t2[0]) / 2)
        pts += [
            (c - t1[0] * 0.9 + n[0] * 0.35, d - t1[1] * 0.9 + n[1] * 0.35),
            (c - n[0] * 0.65, d - n[1] * 0.65),
            (c + t2[0] * 0.45, d + t2[1] * 0.45),
        ]
    pts += [(290.4, 8.4), (289.6, float(FOOT)), (271.6, float(FOOT)), (271.6, 9), (263.5, 9)]
    return [[RND(y - AY), RND(z)] for y, z in pts]


RC = 266.4 - CM
P.part(
    "apron",
    "Ribbed front apron with the headphone recess",
    "chassis",
    dict(w=CW, d=photo(27.0, "ABOVE", "seam to front edge", 0.6), h=photo(32.5, "A0+B2+B0", "seam to the lower edge", 0.8)),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1e1f22",
    finish="as the top shell",
    dims=dict(
        grooves=7,
        groove_depth=est(0.8, "from the light on the lines in A0 and B0", 0.3),
        recess_w_front=drw(64.0, "TOP", "F728", 0.4),
        recess_w_rear=photo(44.3, "ABOVE+A0", "floor at the back wall", 1),
        recess_floor_z=photo(11.2, "ABOVE+A0", "floor", 0.8),
        recess_back_y=photo(279.6, "ABOVE+A0", "back wall at the floor", 0.8),
        recess_wall_lean_deg=photo(14, "A0+ABOVE", "back wall leans back on its way up", 4),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B2+A0+B0",
        tol=0.6,
        base="desk",
        solids=[
            dict(side=apron(), w=RND(CW)),
            dict(
                side=[
                    [RND(279.6 - AY), 11.2],
                    [RND(274.6 - AY), 31],
                    [RND(273.4 - AY), 42],
                    [22, 42],
                    [22, 9.6],
                    [RND(290 - AY), 9.9],
                ],
                w=46,
                at=[RC, 0, 0],
                cut=True,
            ),
            dict(
                xy=[
                    [-23, 3.4],
                    [23, 3.4],
                    [29, 5.0],
                    [31.4, 7.6],
                    [32, 10],
                    [32, 22],
                    [-32, 22],
                    [-32, 10],
                    [-31.4, 7.6],
                    [-29, 5.0],
                ],
                h=40,
                at=[RC, 0, 10.9],
                cut=True,
            ),
        ],
    ),
    detail=[
        "Seven sharp grooves run over the whole width between the cheeks, 3.5 to 5 mm apart on the curve.",
        "Shovel shaped recess with rounded ends for the headphone jack; its back wall faces the player and slightly up.",
    ],
    refs=[
        ("A0", "grooves and recess"),
        ("B2", "grooves at the left seam"),
        ("FR_R", "recess and jack"),
        ("ABOVE", "recess from above"),
        ("TOP", "recess outline"),
    ],
    build=["Pull the end profile over the width.", "Cut the recess, round its corners 6 mm."],
    unknown=["shape of the inside"],
)
P.part(
    "hood_back",
    "Rear strip of the hood",
    "chassis",
    dict(
        w=CW, d=est(2.5, "wall as top shell", 0.7), h=photo(12.9, "RE_S", "seam over the rear wall to the start of the round", 1)
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=BLK,
    finish="as the top shell",
    detail=["Upright face over the steel rear wall; its lower edge is the seam at z 61.6."],
    refs=[("RE_S", "strip and seam"), ("RE_A", "strip at an angle"), ("B3", "round edge")],
    build=["Upright strip, meets the round of the hood."],
)
# cheeks: bowed outline from the drawing, top falls 5 degrees, round shoulder, tucked in at the bottom; the rounded end of the hood stands on it
OUT = [
    (17.17, 0.2),
    (8.9, 0.5),
    (7.8, 1.4),
    (7.1, 3.2),
    (6.4, 14.4),
    (4.7, 28.4),
    (3.4, 47.3),
    (1.8, 76.9),
    (0.4, 109.6),
    (0.1, 139.9),
    (0.7, 158),
    (1.5, 196.9),
    (3.2, 239.4),
    (4.6, 255.7),
    (5.4, 268.4),
    (6.8, 278.7),
    (7.9, 285.8),
    (8.5, 288.7),
    (10.7, 289.6),
    (13.2, 289.7),
    (17.17, 289.7),
]  # the drawing, moved in at the ends by what the outlines in RE_S (0.7) and A0 (1.3) show
HEND = [
    (17.17, 0.2),
    (13.3, 0.2),
    (11.4, 0.5),
    (10.1, 1.6),
    (9.2, 3.7),
    (8.8, 7.6),
    (8.4, 11.8),
    (7.7, 22.7),
    (7.2, 31),
    (6.6, 42.7),
    (6.6, 52),
    (7, 67.7),
    (7.5, 84.8),
    (8.2, 98.3),
    (8.5, 102),
    (9.2, 104.7),
    (10.1, 105.9),
    (11.6, 106.9),
    (13.7, 107.5),
    (17.17, 107.5),
]
cx, cy = 8.585, 145.0
top5 = lambda y: frontZ(y)
CSIDE = [
    (0.2, 6),
    (0.2, top5(0) - 0.1),
    (263.5, top5(263.5) - 0.1),
    (270.3, 33.2),
    (277.4, 28.0),
    (284.5, 20.5),
    (287.6, 16.2),
    (289.9, 10),
    (289.5, 6),
]
S5 = math.sin(math.radians(5.0))
C5 = math.cos(math.radians(5.0))
SHOULDER = [(8.7, -70), (8.7, 0), (0.8, 0), (-1.8, -0.25), (-4.2, -1.0), (-6.3, -2.4), (-7.8, -4.2), (-8.6, -6.5), (-8.6, -70)]
TUCKZ = [
    (33, 0),
    (28, 0.35),
    (25, 0.65),
    (20, 1.3),
    (16, 1.9),
    (12, 2.5),
    (8, 3.3),
    (4, 4.1),
]  # how far the side has run inward at each height (RE_S; half of it at the front end, A0)


def facet(pts, turn):
    """a leaning cutter for the outer side: pts = [distance along its normal, height], normal turned toward the rear by turn degrees; the plan zero is the unit's rear left corner"""
    return dict(pts=[[RND(a), RND(b)] for a, b in pts], d=620, at=[-cx, -cy, 0], turn=turn)


def tuck(turn, share):
    c, w = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    s0 = min(x * c + y * w for x, y in OUT)
    return facet([(200, 3.9), (200, 70), (s0 - 0.05, 70)] + [(s0 - 0.05 + share * t, z) for z, t in TUCKZ], turn)


HSIDE = [(0.2, 58)] + [(max(0.2, a), float(b) - 0.05) for a, b in LINE[:8]] + [(109.0, 56.5), (109.4, 50)]
Hc = 52.0  # the hood shoulder prism is tilted 10.7 degrees; its height 0 lies on the rear panel at plan y 57.2
HSH = [
    (8.7, -60),
    (8.7, 0),
    (7.0, -0.1),
    (5.6, -0.6),
    (4.4, -1.6),
    (3.4, -3.2),
    (-2.0, -15),
    (-2.6, -60),
]  # crest of the end 4.2 mm outside the seam, then the leaning flank
HCORNER = [
    facet([(300, 45), (300, 95), (17.2, 85), (16.3, 81), (14.6, 77), (11.0, 62), (9, 45)], 45),
    facet([(300, 45), (300, 95), (21, 85), (19.4, 81), (17.5, 77), (12.7, 62), (10.5, 45)], 22),
]  # rounded rear corner (RE_S, both ends)
rel = lambda pts: [[RND(x - cx), RND(y - cy)] for x, y in pts]
P.part(
    "cheek",
    "End cheek with the end of the hood",
    "chassis",
    dict(
        w=drw(17.18, "TOP", "F724", 0.3),
        d=drw(289.6, "TOP", "F724", 0.5),
        h=photo(76.0, "RE_S+B3", "lower edge to the top of the hood end", 1.2),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=BLK,
    finish="fine matt grain",
    dims=dict(
        shelf_z_rear=photo(61.4, "RE_S", "top of the cheek at the rear", 0.6),
        shoulder_r=photo(7, "B2+B3+ABOVE", "round between top and side", 2),
        tuck_in_bottom=photo(4, "RE_S", "the side runs inward below z 34", 1),
        bow=drw(6.3, "TOP", "the outline is widest at y 140, 6.3 mm narrower at the rear and front corners", 0.4),
        screw_holes=2,
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP+RE_S+B2+B3+ABOVE",
        tol=1.0,
        base="desk",
        solids=[
            dict(
                xy=rel(OUT),
                h=60,
                at=[0, 0, 6],
                within=[
                    dict(side=[[RND(y - cy), RND(z)] for y, z in CSIDE], w=40),
                    dict(pts=[list(p) for p in SHOULDER], d=420, at=[0, 0, RND(top5(cy))], axis=[0, RND(S5), RND(C5)]),
                    tuck(3.5, 1),
                    tuck(0, 1),
                    tuck(-2.1, 0.7),
                    tuck(-7.9, 0.45),
                ],
            ),
            dict(
                xy=rel(HEND),
                h=40,
                at=[0, 0, 49],
                within=[
                    dict(side=[[RND(y - cy), RND(z)] for y, z in HSIDE], w=40),
                    dict(pts=[list(p) for p in HSH], d=420, at=[0, RND(57.21 - cy), ZA], axis=[0, RND(S10), RND(C10)]),
                    *HCORNER,
                ],
            ),
            dict(cyl=[8.4, 6], at=[-10.6, RND(42 - cy), 40.0], axis=[1, 0, 0], cut=True),
            dict(cyl=[8.4, 6], at=[-9.6, RND(242 - cy), 25.5], axis=[1, 0, 0], cut=True),
        ],
    ),
    detail=[
        "Boat shaped: widest at y 140, tucked in toward the desk.",
        "The rounded end of the hood stands on the cheek and is part of the same moulding (seam to the shell at x 17.2).",
        "The maker's name is pressed into the side in letters about 17 mm high: leave that field plain.",
        "Two round holes with a cross-head screw at the bottom of each.",
    ],
    refs=[
        ("B2", "left cheek from the side"),
        ("B3", "right cheek from the rear"),
        ("TOP", "outline F724"),
        ("RE_S", "end of the cheek and of the hood"),
        ("M_LEFT", "whole left side"),
        ("M_RIGHT", "whole right side"),
    ],
    build=[
        "Outline from above, cut to the falling top line.",
        "Round the shoulder, draw the lower side in.",
        "Add the hood end with its large outer round.",
        "Drill the two screw holes.",
    ],
    unknown=[
        "how deep the pressed letters are (est 0.6 mm)",
        "exact cross section between y 60 and 240: read on shaded photos only",
    ],
)
FL = float(FOOT)
pocket = lambda x, y: dict(box=[12, 20, 4], at=[RND(x - CM), RND(y - 136), FL - 1], cut=True)
wallcut = lambda x, z, w, h: dict(box=[w, 8, h], at=[RND(x - CM), RND(-136), RND(z - h / 2)], cut=True)
PK4 = [(77.6, 102), (79.5, 256.4), (148, 256), (233.2, 256.2)]
tray = [
    dict(box=[RND(CW - 0.5), 271.4, 1.2], at=[0, RND(271.4 / 2 - 136), FL]),
    *[pocket(x, y) for x, y in PK4],
    dict(box=[RND(CW - 0.5), 1.2, RND(61.3 - FL)], at=[0, RND(0.6 - 136), FL]),
    wallcut(282.2, 40.9, 25.4, 19.3),
    wallcut(282.2, 20.0, 20.2, 12.8),
    wallcut(231, 18.7, 11.8, 10.6),
    dict(cyl=[22, 8], at=[RND(44.8 - CM), -140, 27.4], axis=[0, 1, 0], cut=True),
]
for x, y in PK4:
    tray += [
        dict(box=[13, 21, 1.0], at=[RND(x - CM), RND(y - 136), FL + 4.0]),
        dict(box=[0.6, 21, 4], at=[RND(x - CM - 6.2), RND(y - 136), FL + 0.3]),
        dict(box=[0.6, 21, 4], at=[RND(x - CM + 6.2), RND(y - 136), FL + 0.3]),
        dict(box=[13, 0.6, 4], at=[RND(x - CM), RND(y - 136 - 10.2), FL + 0.3]),
        dict(box=[13, 0.6, 4], at=[RND(x - CM), RND(y - 136 + 10.2), FL + 0.3]),
    ]
P.part(
    "tray",
    "Bottom tray with the rear wall",
    "chassis",
    dict(
        w=CW - 0.5,
        d=photo(271.4, "UNDER", "rear edge to the seam before the front strip", 0.8),
        h=photo(55.3, "RE_S", "lower edge to the seam under the hood", 0.7),
    ),
    look=dict(type="chassis"),
    material="sheet steel (est)",
    colour="#1c1d1f",
    finish="black paint, matt, white printing on the rear wall",
    dims=dict(
        sheet=est(1.2, "usual sheet of a unit this size", 0.3),
        pockets=4,
        pocket_w=photo(11.6, "UNDER", "pressed pocket", 0.7),
        pocket_d=photo(20, "UNDER", "pressed pocket", 0.7),
        pocket_deep=est(4, "shade on the walls of the pockets", 1.5),
    ),
    profile=dict(kind="solids", c="photo", src="UNDER+RE_S", tol=0.8, base="desk", solids=tray),
    detail=[
        "Four pressed pockets, each with a cross-head screw.",
        "Two small holes at (162.4, 110.4) and (162.4, 118).",
        "Two bright rivets at the rear under the mains inlet.",
    ],
    refs=[
        ("UNDER", "floor, pockets, rivets"),
        ("RE_S", "rear wall"),
        ("RE_L", "rear wall, cable side"),
        ("RE_R", "rear wall, socket side"),
    ],
    build=["Floor plate and upright rear wall, folded.", "Press the pockets, cut the wall openings."],
    unknown=["bend radius", "inside of the unit"],
)
P.part(
    "foot",
    "Wedge foot",
    "foot",
    dict(w=photo(6.2, "M_REAR+UNDER", "width", 0.6), d=photo(19.5, "UNDER", "length", 1), h=FOOT),
    look=dict(type="foot"),
    material="plastic of the cheek with a felt or rubber face (est)",
    colour="#232427",
    finish="matt",
    profile=dict(
        kind="solids",
        c="photo",
        src="UNDER",
        tol=0.8,
        base="desk",
        solids=[dict(side=[[-6.5, 0], [6.5, 0], [9.7, FL], [-9.7, FL]], w=6.2)],
    ),
    detail=["Long wedge with sloping ends, one at each corner on the seam between cheek and floor."],
    refs=[("UNDER", "three of the four feet"), ("M_REAR", "height at the rear"), ("RE_S", "stands on the desk")],
    build=["Trapezoid 19.5 long at the top, about 13 at the desk."],
    unknown=["face material"],
)
CROSS = lambda d, h, c="#0b0b0b": [dict(cyl=[d * 0.55, 0.9], at=[0, 0, h - 0.55], cut=True)]


def screw(id, name, dia, h, col, src, refs, extra=()):
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=h),
        look=dict(type="screw"),
        material="steel",
        colour=col,
        finish="metal",
        dims=dict(cross="Phillips"),
        detail=list(extra),
        refs=refs,
        profile=dict(
            kind="solids",
            c="photo",
            src=src,
            tol=0.4,
            base="surface",
            solids=[
                dict(
                    rz=[
                        [float(dia) / 2, 0],
                        [float(dia) / 2, float(h) * 0.35],
                        [float(dia) * 0.38, float(h) * 0.85],
                        [float(dia) * 0.2, float(h)],
                        [0, float(h)],
                    ]
                ),
                dict(box=[RND(float(dia) * 0.55), 0.7, 1.4], at=[0, 0, RND(float(h) - 0.8)], cut=True),
                dict(box=[0.7, RND(float(dia) * 0.55), 1.4], at=[0, 0, RND(float(h) - 0.8)], cut=True),
            ],
        ),
        build=["Turned head, cross cut in."],
    )


screw(
    "screw_wall",
    "Black cross-head screw of the rear wall",
    ph(5.5, "RE_R", "five heads", 0.4),
    est(1.6, "pan head, seen at an angle", 0.5),
    "#26272a",
    "RE_R",
    [("RE_R", "screws by the sockets"), ("RE_S", "all five")],
)
screw(
    "screw_floor",
    "Cross-head screw in a pocket of the floor",
    ph(5.6, "UNDER", "four heads", 0.6),
    est(1.8, "pan head", 0.5),
    "#3a3b3d",
    "UNDER",
    [("UNDER", "four pockets"), ("M_REAR", "same kind at the rear")],
)
screw(
    "screw_strip",
    "Bright cross-head screw of the front strip and the cheeks",
    ph(6.0, "UNDER", "three heads in the front strip", 0.6),
    est(1.6, "pan head", 0.5),
    "#8f9092",
    "UNDER",
    [("UNDER", "front strip"), ("B2", "holes in the cheek")],
)
P.part(
    "rivet",
    "Bright rivet of the floor",
    "screw",
    dict(dia=ph(6.2, "UNDER", "two heads", 0.7), h=est(0.8, "flat head", 0.3)),
    look=dict(type="screw"),
    material="steel",
    colour="#c4c5c6",
    finish="bright metal",
    refs=[("UNDER", "two rivets at the rear"), ("M_REAR", "seen under the case")],
    build=["Flat round head."],
    unknown=["what it holds inside: probably the mains socket board"],
)

TK = [210 + 20 * i for i in range(16)]
P.part(
    "dial_ring",
    "Sunk scale ring round a knob",
    "dial",
    dict(dia=drw(27.7, "TOP", "outer ring", 0.3), h=est(1.3, "floor about 1 to 1.2 mm below the panel in B0, C1 and A0", 0.4)),
    look=dict(type="label"),
    material="part of the top shell",
    colour="#1b1c1f",
    finish="satin, a little smoother than the shell",
    dims=dict(
        opening_dia=drw(27.6, "TOP", "outer ring", 0.3),
        inner_ring_dia=drw(20.4, "TOP", "inner ring", 0.3),
        ticks=16,
        tick_step_deg=ph(20, "B1", "from 210 round to 150 degrees", 1),
        depth=est(1.1, "shift of the ring in three photos", 0.4),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B1+B0+TOP",
        tol=0.4,
        base="floor of the ring",
        solids=[dict(rz=[[0, 0], [13.85, 0], [13.85, 1.3], [13.35, 1.3], [13.1, 0.45], [10.3, 0.45], [10.1, 0.2], [0, 0.2]])]
        + [
            dict(
                box=[0.35, 3.0, 0.12],
                at=[RND(11.7 * math.sin(math.radians(a))), RND(-11.7 * math.cos(math.radians(a))), 0.42],
                turn=a,
                colour="#77766f",
            )
            for a in TK
        ],
    ),
    detail=[
        "16 fine radial marks, 20 degrees apart, none in the 60 degree gap toward the player; worn units show them light grey, new ones nearly black."
    ],
    refs=[
        ("B1", "ring and marks close"),
        ("UPR", "ring and marks, second unit"),
        ("ABOVE", "all 15"),
        ("TOP", "both ring diameters"),
    ],
    build=["Turn the shallow dish.", "Sixteen fine marks 3 mm long."],
)
KRZ = [[0, 0], [7.5, 0], [7.55, 0.5], [6.9, 6], [6.1, 12], [5.45, 16.1], [5.1, 16.6], [3.1, 17.0], [3.05, 16.75], [0, 16.75]]


def flutes():
    out = []
    for x, y, a in ring(10, 1, 18):
        out.append(dict(path=[[RND(x * 9.0), RND(y * 9.0), -1], [RND(x * 6.85), RND(y * 6.85), 17.6]], dia=3.4, cut=True))
    return out


P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=ph(15.1, "B0+B2+ABOVE", "over the ribs at the bottom; the drawing has 14.7", 0.4),
        h=ph(17.0, "B0+A0+ABOVE", "0.8 below the panel to the top", 0.5),
        top_dia=ph(10.6, "B0+A0+FR_R", "edge of the flat top", 0.3),
    ),
    look=dict(type="knob", style="pointer", cap_color=SIL, body_color=SIL, pointer_color=SIL),
    dims=dict(
        opening_dia=drw(27.6, "TOP", "ring", 0.3),
        pointer_w=ph(1.1, "B1", "ridge", 0.2),
        pointer_len=ph(3.0, "B1", "ridge on the top", 0.4),
        ribs=10,
        top_disc_dia=ph(6.2, "B0+FR_R", "round field in the middle", 0.4),
        top_above_panel=ph(16.2, "B0+A0+ABOVE", "highest point over the panel", 0.5),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B0+A0+FR_R+B1",
        tol=0.4,
        base="lower edge of the knob, 0.8 below the panel",
        solids=[dict(rz=KRZ)] + flutes() + [dict(box=[1.1, 3.0, 1.0], at=[0, -4.6, 16.2])],
    ),
    material="ABS (est)",
    colour=SIL,
    finish="satin silver paint",
    detail=[
        "Ten broad ribs with hollows between them, deeper at the bottom.",
        "Flat bevelled top with a slightly sunk round field.",
        "The pointer is a raised ridge that runs over the edge of the top and sticks out 0.8 mm; it has no colour of its own.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "marks of the ring from 210 to 150 degrees", 10)),
    mount="push fit on a pot shaft (est)",
    refs=[
        ("B1", "top, ribs and pointer close"),
        ("UPR", "side and top close"),
        ("FR_R", "side outline"),
        ("B0", "eight knobs"),
        ("FXC", "FX knobs"),
    ],
    build=["Turn the cone.", "Cut ten hollows.", "Bevel the top, sink the middle field, add the ridge."],
    unknown=["shaft"],
)
SIDEK = lambda a, r, f: [[-9, 0], [-9, a - 0.3], [-a * 0 - 8, a], [0, a - 0.1], [r, f + 0.35], [9, f], [9, 0]]


def key(id, name, w, d, r, hr, hf, op, extra, det, refs, led):
    wx, dy_ = float(w), float(d)
    side = [
        [-dy_ / 2 - 0.2, 0],
        [-dy_ / 2 - 0.2, hr - 0.35],
        [-dy_ / 2 + 0.9, hr],
        [0, hr - 0.15],
        [dy_ / 2 - 1.2, hf + 0.3],
        [dy_ / 2 + 0.2, hf - 0.35],
        [dy_ / 2 + 0.2, 0],
    ]
    sol = [
        dict(
            inset=[[0, 0], [0, hr - 0.9], [0.35, hr - 0.25], [0.9, hr + 0.05]],
            w=wx,
            d=dy_,
            r=float(r),
            within=dict(side=side, w=40),
        )
    ]
    if led:
        sol += [dict(inset=[[0, 0], [0, 1.5]], w=5.04, d=2.02, r=1.0, at=[0, 2.55, 0.15], colour="#4a1a1c")]
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=ph(hr, "B0+B2+FR_R+A0", "rear edge of the cap over the panel", 0.4)),
        look=dict(type="button", style="led_window" if led else "plain", cap_color=SIL, **(dict(light=RED) if led else {})),
        dims=dict(
            corner_r=r,
            front_edge_h=ph(hf, "B0+B2+FR_R+A0", "front edge of the cap over the panel", 0.4),
            opening_w=op[0],
            opening_d=op[1],
            opening_r=op[2],
            **extra,
        ),
        profile=dict(kind="solids", c="photo", src="B0+B2+FR_R", tol=0.4, base="panel", solids=sol),
        light=dict(colour=RED, where="small window in the cap; dark grey when off") if led else None,
        material="ABS (est)",
        colour=SIL,
        finish="satin silver paint",
        detail=det,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "short travel of a tact switch", 0.3)),
        refs=refs,
        build=["Rounded cap, its top falls toward the player.", "Black gap round it."]
        + (["Let the window in near the front edge."] if led else []),
        unknown=["switch below"],
    )


opS = (drw(15.75, "TOP", "opening", 0.3), drw(10.35, "TOP", "opening", 0.3), drw(3.3, "TOP", "opening", 0.3))
KW, KD, KR = drw(15.05, "TOP", "cap", 0.3), drw(9.79, "TOP", "cap", 0.3), drw(3.1, "TOP", "cap", 0.3)
well = dict(well_w=drw(17.47, "TOP", "shallow well", 0.3), well_d=drw(12.16, "TOP", "shallow well", 0.3))
KREF = [("TOP", "outline and opening"), ("B0", "cap close"), ("FR_R", "cap from the side"), ("FXC", "FX keys close")]
key(
    "key_led",
    "Small key with a lamp window",
    KW,
    KD,
    KR,
    2.1,
    0.8,
    opS,
    dict(
        window_w=drw(5.04, "TOP", "window", 0.2),
        window_d=drw(2.02, "TOP", "window", 0.2),
        window_y=ph(2.55, "ABOVE", "window centre before the middle of the key", 0.2),
        **well,
    ),
    ["The lamp window is a small lying oval close to the front edge of the cap."],
    KREF,
    True,
)
key(
    "key_plain",
    "Small key without a lamp",
    KW,
    KD,
    KR,
    2.1,
    0.8,
    opS,
    well,
    ["Same cap without a window: SET CUE and SET LOOP plain, SEARCH and BEND with a dark printed sign."],
    KREF,
    False,
)
key(
    "key_big",
    "PLAY and CUE key",
    drw(20.16, "TOP", "cap", 0.3),
    drw(13.7, "TOP", "cap", 0.3),
    drw(5.0, "TOP", "cap", 0.3),
    2.5,
    1.0,
    (
        drw(21.2, "TOP", "between cap and black ring", 0.5),
        drw(14.6, "TOP", "between cap and black ring", 0.5),
        drw(5.4, "TOP", "opening", 0.4),
    ),
    dict(well_w=drw(23.9, "TOP", "shallow well", 0.3), well_d=drw(17.25, "TOP", "shallow well", 0.3)),
    ["Plain cap with a dark grey sign; its lamp is a separate window in the panel above it."],
    [("TOP", "outline"), ("B0", "cap and sign"), ("B2", "cap from the left"), ("FR_R", "cap from the front")],
    False,
)
P.part(
    "lamp",
    "Lamp window in the panel",
    "led",
    dict(w=drw(7.8, "TOP", "dish", 0.3), d=drw(4.8, "TOP", "dish", 0.3), h=est(0.9, "depth of the dish, from its shade", 0.4)),
    look=dict(type="led", color=RED),
    light=dict(colour=RED, where="slit in the dish; POWER and CLIP red, PLAY and CUE red or green (see gaps)"),
    dims=dict(
        opening_w=drw(7.8, "TOP", "dish", 0.3),
        opening_d=drw(4.8, "TOP", "dish", 0.3),
        opening_r=1.6,
        lens_w=ph(4.9, "B0+ABOVE", "slit", 0.3),
        lens_d=ph(1.5, "B0+ABOVE", "slit", 0.2),
    ),
    material="clear plastic in the shell",
    colour="#6e2023",
    finish="glossy",
    profile=dict(
        kind="solids",
        c="photo",
        src="B0+ABOVE",
        tol=0.4,
        base="floor of the dish, 0.9 below the panel",
        solids=[
            dict(inset=[[0, 0], [0, 0.25]], w=7.9, d=4.9, r=1.6, colour="#17181a"),
            dict(inset=[[0, 0], [0, 0.35], [0.2, 0.5]], w=4.9, d=1.5, r=0.7, at=[0, 0, 0.25], colour="#7a2326"),
            dict(inset=[[0, 0], [0, 0.9]], w=7.8, d=0.5, r=0.2, at=[0, -2.2, 0], colour="#1d1e20"),
        ],
    ),
    refs=[("B0", "lamp over PLAY close"), ("UPR", "POWER lamp lit red"), ("ABOVE", "all six"), ("TOP", "dish outline")],
    build=["Shallow oval dish with sloping walls.", "Slit with a clear lens in its floor."],
)
JRZ = [[0, 0], [30.35, 0], [30.35, 2.1], [30.0, 2.6], [28, 3.05], [24, 4.0], [20.5, 4.9], [18, 5.15], [10, 5.3], [0, 5.35]]


def jogcuts():
    out, t = [], math.atan2(3.95 - 3.0, 4.4) * 1.0
    for x, y, a in ring(12, 1, 15):  # finger slots
        r, z = 23.6, 4.1
        out.append(
            dict(
                box=[0.95, 8.6, 3],
                at=[RND(x * r), RND(y * r), RND(z - 0.9)],
                axis=[RND(x * math.sin(t)), RND(y * math.sin(t)), RND(math.cos(t))],
                cut=True,
            )
        )
    for x, y, a in ring(12, 1, 0):  # tongue shaped finger hollows between them
        out.append(dict(path=[[RND(x * 17), RND(y * 17), 12.45], [RND(x * 34), RND(y * 34), 7.6]], dia=14, cut=True))
    return out


P.part(
    "jog",
    "Scratch wheel",
    "jog",
    dict(
        dia=drw(60.7, "TOP", "wheel; B0, B2 and A0 agree within 0.3", 0.3), h=ph(5.4, "B2+FR_R+A0", "middle over the panel", 0.6)
    ),
    look=dict(type="jog_wheel", style="solid", cap_color="#26282b"),
    material="ABS (est)",
    colour="#26282b",
    finish="satin black, brighter than the shell",
    dims=dict(
        opening_dia=drw(61.8, "TOP", "well", 0.3),
        rim_h=ph(2.4, "B0+B2+A0", "rim over the panel", 0.4),
        flat_dia=ph(40, "B2+FR_R+A0", "flat middle, 5 mm over the panel", 1),
        slots=12,
        slot_w=ph(0.95, "B0", "slot", 0.2),
        slot_r0=ph(19.4, "B0+ABOVE", "inner end", 0.4),
        slot_r1=ph(27.8, "B0+ABOVE", "outer end", 0.5),
        hollows=12,
        hollow_w=ph(6.5, "ABOVE", "finger hollow at the rim", 0.6),
    ),
    profile=dict(kind="solids", c="photo", src="B2+FR_R+A0+ABOVE", tol=0.5, base="panel", solids=[dict(rz=JRZ)] + jogcuts()),
    detail=[
        "One piece, no display and no touch plate: flat middle, sloping edge zone with 12 cut slots and 12 tongue shaped finger hollows between them (the manual draws the hollows only).",
        "Turns without end, so the slots stand at any angle.",
    ],
    motion=dict(kind="rotate", axis="z", endless=True),
    refs=[("ABOVE", "slots and hollows"), ("B0", "left wheel close"), ("A0", "height of the rim"), ("TOP", "diameter")],
    build=["Turn the disc.", "Cut the 12 slots and 12 hollows.", "Leave a 0.5 mm dark gap to the well."],
    unknown=["bearing and encoder below"],
)
WIDE = [
    [-8.3, 1.3],
    [-8.55, 2.2],
    [-8.4, 6],
    [-8.05, 10.5],
    [-7.85, 12.4],
    [-7.4, 12.9],
    [7.4, 12.9],
    [7.85, 12.4],
    [8.05, 10.5],
    [8.4, 6],
    [8.55, 2.2],
    [8.3, 1.3],
]
NARR = [
    [-6.7, 1.3],
    [-6.95, 2.2],
    [-6.3, 4.2],
    [-5.0, 7.2],
    [-3.9, 10],
    [-3.1, 12],
    [-2.7, 12.75],
    [-0.3, 12.9],
    [-0.2, 12.3],
    [0.2, 12.3],
    [0.3, 12.9],
    [2.7, 12.75],
    [3.1, 12],
    [3.9, 10],
    [5.0, 7.2],
    [6.3, 4.2],
    [6.95, 2.2],
    [6.7, 1.3],
]
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(17.1, "TOP", "over the base", 0.4),
            d=ph(13.9, "B0+B2", "over the base", 0.5),
            h=ph(12.9, "B0+B2", "top over the panel", 0.5),
            color=SIL,
            line=False,
        )
    ),
    look=dict(type="channel_fader"),
    material="ABS (est)",
    colour=SIL,
    finish="satin silver paint",
    dims=dict(
        ridge_w=ph(15.7, "B0+B2", "top ridge", 0.3),
        ridge_d=ph(5.6, "ABOVE", "6.0 at its ends, 5.2 in the middle", 0.3),
        groove_w=ph(0.4, "B0", "line on the ridge", 0.15),
        under_edge=est(1.3, "gap under the cap in B0 and FR_R", 0.5),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B0+B2+ABOVE+FR_R",
        tol=0.5,
        base="panel",
        solids=[dict(pts=WIDE, d=30, within=dict(side=NARR, w=40)), dict(box=[1.6, 6.5, 2.2], at=[0, 0, 0], colour="#17181a")],
    ),
    detail=[
        "Tent with hollow long sides and a narrow top ridge; a fine groove runs over the middle of the ridge.",
        "The same cap on all five faders; on the crossfader it is turned by 90 degrees.",
    ],
    motion=dict(kind="slide", travel_mm=drw(59.8, "TOP", "scale from end to end", 0.4)),
    mount="push fit on the fader lever (est)",
    refs=[
        ("B0", "cap from the front"),
        ("B2", "cap from the left"),
        ("FR_R", "cap from the front right"),
        ("ABOVE", "ridge from above"),
        ("TOP", "outline"),
    ],
    build=["Shape the front outline and the end outline, keep what they share.", "Cut the 0.4 mm groove."],
    unknown=["lever inside"],
)
# rear pieces: own x to the right and y down as you look at the wall, height out of the wall
P.part(
    "switch_well",
    "Power switch well",
    "bezel",
    dict(
        w=ph(25.3, "RE_L+RE_S", "outer edge", 0.5),
        hgt=ph(19.4, "RE_L+RE_S", "outer edge", 0.4),
        h=est(4, "sloping walls seen from both sides", 1.5),
    ),
    look=dict(type="label"),
    material="ABS (est)",
    colour="#232427",
    finish="matt",
    profile=dict(
        kind="solids",
        c="photo",
        src="RE_L+RE_S",
        tol=0.6,
        base="4 mm behind the wall",
        solids=[
            dict(box=[25.3, 19.4, 4]),
            dict(inset=[[4.8, 0], [4.8, 0.6], [0.4, 5]], w=25.3, d=19.4, r=0.6, at=[0, 0, 0.5], cut=True),
        ],
    ),
    detail=["Square funnel sunk into the wall round the switch key; the walls slope inward."],
    refs=[("RE_L", "well close"), ("RE_A", "sloping walls"), ("RE_S", "place")],
    build=["Frame with sloping inner walls."],
)
P.part(
    "power_key",
    "POWER push switch",
    "switch",
    dict(
        w=ph(14.4, "RE_L+RE_S", "key", 0.6),
        hgt=ph(14.4, "RE_L+RE_S", "key", 0.6),
        protrude=est(3, "stands a little out of the wall when off", 1.5),
    ),
    look=dict(type="switch", style="push"),
    material="plastic",
    colour="#1a1b1d",
    finish="matt",
    motion=dict(kind="press latch", axis="y", travel_mm=est(3, "manual: out = off", 1.5)),
    detail=["Plain square key with a slightly rounded edge. Off = out."],
    refs=[("RE_L", "key close"), ("RE_S", "key straight on"), ("CTRL", "OFF position is out")],
    build=["Rounded block in the well."],
)
P.part(
    "inlet",
    "Mains inlet, two-pole",
    "socket",
    dict(
        w=ph(20.2, "RE_L+RE_S", "face", 0.5),
        hgt=ph(12.8, "RE_L+RE_S", "face", 0.4),
        protrude=est(0.6, "face almost level with the wall", 0.4),
    ),
    look=dict(type="socket", style="iec_c8"),
    standard="iec-c8-inlet",
    material="black plastic, nickel pins",
    colour="#121314",
    finish="matt",
    dims=dict(
        opening=ph(16.2, "RE_S", "figure-eight hole, wide", 0.5),
        opening_h=ph(7.7, "RE_S", "figure-eight hole, high", 0.5),
        pin_pitch=ph(8.5, "RE_S", "two pins", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="RE_L+RE_S",
        tol=0.4,
        base="wall",
        solids=[
            dict(inset=[[0, -9], [0, 0.5], [0.4, 0.6]], w=20.2, d=12.8, r=2),
            dict(cyl=[7.7, 9], at=[-4.25, 0, -8], cut=True),
            dict(cyl=[7.7, 9], at=[4.25, 0, -8], cut=True),
            dict(box=[8, 5, 9], at=[0, 0, -8], cut=True),
            dict(cyl=[2.4, 6.5], at=[-4.25, 0, -8], colour="#d5d5d2", metal=True),
            dict(cyl=[2.4, 6.5], at=[4.25, 0, -8], colour="#d5d5d2", metal=True),
        ],
    ),
    refs=[("RE_L", "inlet close"), ("RE_S", "place, pins"), ("SPEC", "standard IEC receptacle")],
    build=["Block with a figure-eight hole and two pins."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=ph(11.8, "RE_L+RE_S", "shell", 0.4),
        hgt=ph(10.6, "RE_L+RE_S", "shell", 0.4),
        protrude=est(0.3, "level with the wall", 0.3),
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="nickel plated steel, black insert",
    colour="#cfc7ae",
    finish="metal",
    profile=dict(
        kind="solids",
        c="photo",
        src="RE_L+RE_S",
        tol=0.4,
        base="wall",
        solids=[
            dict(box=[11.8, 10.6, 8.3], at=[0, 0, -8]),
            dict(
                pts=[[-4.2, -3.9], [4.2, -3.9], [4.2, 2.2], [2.6, 3.9], [-2.6, 3.9], [-4.2, 2.2]],
                d=20,
                at=[0, 0, 3],
                axis=[0, -1, 0],
                cut=True,
            ),
            dict(box=[5.6, 3.2, 7], at=[0, 0, -8], colour="#1a1a1b"),
            dict(box=[11.2, 10, 0.8], at=[0, 0, -8], colour="#101011"),
        ],
    ),
    refs=[("RE_L", "socket close"), ("RE_S", "place"), ("RE_A", "socket at an angle")],
    build=["Metal shell with the two cut corners on top.", "Black tongue."],
)


def rca(id, col, word):
    P.part(
        id,
        f"Phono socket, {word}",
        "socket",
        dict(
            dia=ph(8.3, "RE_R+RE_S", "gold shell: 98 px where 14.0 mm between two sockets are 165 px (RE_S); 8.1 in RE_R", 0.3),
            protrude=ph(8.8, "RE_S+RE_A", "case 290.5 plus this gives the published 300", 1.5),
        ),
        look=dict(type="socket", style="rca_white" if word == "white" else "rca_red"),
        standard="rca-phono-socket",
        material="gold coloured metal, plastic insert",
        colour="#c9ad6a",
        finish="gold metal",
        dims=dict(insert_colour=col, wall_hole_dia=ph(10.9, "RE_R", "dark hole round it", 0.4)),
        profile=dict(
            kind="solids",
            c="photo",
            src="RE_R+RE_S",
            tol=0.5,
            base="wall",
            solids=[
                dict(rz=[[4.15, 0], [4.15, 8.5], [3.9, 8.8], [0, 8.8]]),
                dict(cyl=[6.6, 5], at=[0, 0, 7.4], cut=True),
                dict(cyl=[6.5, 0.9], at=[0, 0, 7.2], colour=col),
                dict(cyl=[3.4, 1.0], at=[0, 0, 7.15], colour="#1b1b1b"),
                dict(cyl=[10.9, 0.12], at=[0, 0, 0], colour="#0a0a0b"),
            ],
        ),
        refs=[("RE_R", "socket close"), ("RE_S", "place"), ("RE_A", "how far it stands out")],
        build=["Gold tube with a coloured insert and a centre hole."],
    )


rca("rca_white", "#f1efe8", "white")
rca("rca_red", "#d9303a", "red")
P.part(
    "rca_washer",
    "Metal ring round the foot of the two output sockets",
    "ring",
    dict(
        dia=ph(10.6, "RE_R", "fills the 10.9 mm hole of the wall", 0.4), h=est(0.3, "thin sheet, about level with the wall", 0.3)
    ),
    look=dict(type="ring"),
    material="nickel plated steel (est)",
    colour="#cfcbb8",
    finish="bright metal",
    profile=dict(
        kind="rz", c="photo", src="RE_R+RE_S", tol=0.5, base="wall", rz=[[4.2, 0], [5.3, 0], [5.3, 0.3], [4.2, 0.3], [4.2, 0]]
    ),
    detail=["Only at MASTER OUTPUT L and R: the hole shows bright metal with small slits; round the four inputs it is dark."],
    refs=[("RE_R", "bright ring in the hole, close"), ("RE_S", "ring round both output sockets")],
    build=["Thin ring round the foot of the socket."],
)
P.part(
    "line_switch",
    "PHONO / LINE slide or push switch",
    "switch",
    dict(
        w=ph(9.3, "RE_R+RE_S", "cap", 0.4), hgt=ph(5.4, "RE_R+RE_S", "cap", 0.4), protrude=est(3, "seen at an angle in RE_A", 1)
    ),
    look=dict(type="switch", style="push"),
    material="plastic",
    colour="#121314",
    finish="satin",
    motion=dict(kind="press latch", axis="y", travel_mm=est(2.5, "push switch", 1)),
    refs=[("RE_R", "cap close"), ("RE_S", "place"), ("CTRL", "what it does")],
    detail=["A triangle outline that points up is moulded in the middle of the cap."],
    build=["Small rounded block in a tight opening."],
    unknown=["pressed = LINE or PHONO: the arrows say up and down"],
)
XH = lambda: [dict(cyl=[2.9, 14], at=[x, y, -8.7], cut=True) for x, y in ((-3.9, -0.6), (3.9, -0.6), (0, 3.4))]
P.part(
    "xlr",
    "Microphone socket, XLR female",
    "socket",
    dict(dia=ph(23.6, "RE_R+RE_S", "outer ring", 0.6), protrude=est(2.2, "round collar seen at an angle", 1)),
    look=dict(type="socket", style="xlr_f"),
    standard="xlr-female-round",
    material="black plastic",
    colour="#121314",
    finish="satin",
    profile=dict(
        kind="solids",
        c="photo",
        src="RE_R+RE_S",
        tol=0.6,
        base="wall",
        solids=[dict(rz=[[0, -9], [11.8, -9], [11.8, 1.4], [11.0, 2.2], [9.6, 2.2], [9.6, -4], [8.1, -4], [8.1, 1.2], [0, 1.2]])]
        + XH()
        + [dict(cyl=[2.0, 5], at=[x, y, -8.6], colour="#c8b26a", metal=True) for x, y in ((-3.9, -0.6), (3.9, -0.6), (0, 3.4))],
    ),
    refs=[("RE_R", "socket close"), ("RE_S", "place"), ("RE_A", "collar at an angle")],
    build=["Collar, ring gap, insert with three holes; no release lever seen."],
)
P.part(
    "gnd",
    "GND knurled screw",
    "terminal",
    dict(
        dia=ph(7.7, "RE_R+RE_S", "head: 7.5 in RE_R, 7.8 in RE_S", 0.4),
        protrude=ph(8.0, "RE_S+UNDER", "stands out of the wall", 1.5),
    ),
    look=dict(type="terminal"),
    material="brass",
    colour="#a8965c",
    finish="brushed brass",
    dims=dict(knurl="fine straight"),
    profile=dict(
        kind="solids",
        c="photo",
        src="RE_R+UNDER",
        tol=0.6,
        base="wall",
        solids=[dict(cyl=[4, 3]), dict(rz=[[0, 2.5], [3.6, 2.5], [3.85, 2.8], [3.85, 7.7], [3.6, 8.0], [0, 8.0]])],
    ),
    refs=[("RE_R", "head close"), ("RE_S", "place"), ("UNDER", "how far it stands out")],
    build=["Knurled head on a short thread."],
)
P.part(
    "phones_jack",
    "Headphone jack, 6.35 mm",
    "socket",
    dict(dia=ph(9.6, "A0+B0+FR_R", "threaded tube", 0.5), h=ph(6.0, "ABOVE+A0+B0", "back wall to the mouth of the tube", 1)),
    look=dict(type="socket", style="trs"),
    standard="jack-6-35-panel",
    material="nickel plated brass",
    colour="#c2bfae",
    finish="bright metal",
    dims=dict(
        nut_across_flats=ph(12.7, "A0+B0+FR_R", "hexagonal nut", 0.8),
        nut_h=est(2.2, "seen at an angle", 0.5),
        hole_dia=pub(6.35, "SPEC", "1/4 inch"),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="A0+B0+FR_R",
        tol=0.6,
        base="back wall of the recess",
        solids=[
            dict(cyl=[14.6, 0.5]),
            dict(
                xy=[[RND(7.3 * math.cos(math.radians(a))), RND(7.3 * math.sin(math.radians(a)))] for a in range(0, 360, 60)],
                h=2.3,
                at=[0, 0, 0.4],
            ),
            dict(rz=[[4.8, 0], [4.8, 5.6], [4.4, 6.0], [0, 6.0]]),
            dict(cyl=[6.4, 7], at=[0, 0, 0.6], cut=True),
            dict(cyl=[6.3, 0.3], at=[0, 0, 0.5], colour="#0a0a0a"),
        ],
    ),
    refs=[
        ("A0", "jack from the front"),
        ("FR_R", "jack from the right"),
        ("ABOVE", "jack from above"),
        ("SPEC", "1/4 inch stereo"),
    ],
    build=["Washer, hexagonal nut, threaded tube with the hole."],
)

# ---- 4. places ----------------------------------------------------------------------------------------------------------------
P.place("tray", "body", CM, 136, 0)
P.place("top_cover", "cover", CM, 131.75, H - 2.5)
P.place("apron", "apron", CM, AY, 0)
P.place("hood_back", "hood_back", CM, 1.2, 61.6)
P.place("cheek", "cheek_left", cx, cy, 0)
P.place("cheek", "cheek_right", 330 - cx, cy, 0, mirror=True)
for n, x, y in (("rl", 314.6, 23.8), ("rr", 15.4, 23.8), ("fr", 14.6, 267.4), ("fl", 315.4, 267.4)):
    P.place(
        "foot",
        "foot_" + n,
        ph(x, "UNDER", "foot; front left one mirrored from the front right", 1),
        ph(y, "UNDER", "foot", 1),
        0,
        parent="body",
    )
for i, (x, y) in enumerate(PK4):
    P.place(
        "screw_floor",
        f"screw_floor_{i+1}",
        ph(x, "UNDER", "pocket screw", 0.6),
        ph(y + 0.8, "UNDER", "pocket screw", 0.6),
        FL + 4.0,
        face="bottom",
        parent="body",
    )
for i, x in enumerate((21.5, 164.9, 308.0)):
    P.place(
        "screw_strip",
        f"screw_strip_{i+1}",
        ph(x, "UNDER", "front strip", 0.7),
        ph(278.8, "UNDER", "front strip", 0.7),
        FL,
        face="bottom",
        parent="apron",
    )
for i, x in enumerate((268.5, 296.9)):
    P.place(
        "rivet", f"rivet_{i+1}", ph(x, "UNDER", "rivet", 0.7), ph(12.8, "UNDER", "rivet", 0.7), FL, face="bottom", parent="body"
    )
for f, X in (("left", 4.0), ("right", 326.0)):
    for i, (y, z) in enumerate(((42, 40.0), (242, 25.5))):
        P.place(
            "screw_strip",
            f"screw_{f}_{i+1}",
            est(X, "bottom of the hole", 1.5),
            ph(y, "B2", "hole in the cheek", 1.5),
            ph(z, "B2", "hole in the cheek", 2),
            face=f,
            parent=f"cheek_{f}",
        )
for i, (x, z) in enumerate(((53.3, 39.2), (34.5, 15.1), (23.7, 44.2), (105.6, 27.5), (80.7, 27.0))):
    P.place(
        "screw_wall", f"screw_wall_{i+1}", ph(x, "RE_S", "head", 0.6), 0, ph(z, "RE_S", "head", 0.6), face="rear", parent="body"
    )


def knob(id, x, yd, sec, name, label, **k):
    P.place("dial_ring", "ring." + id, dx(x), dy(yd), -1.2, on_top=True, parent="cover")
    P.put("knob", id, (dx(x), dy(yd)), sec, name, h_seat=-0.8, label=label, **k)


knob("mic.high", 38.16, 29.9, "mic", "Microphone high EQ", "HIGH", manual_ref="3")
knob("mic.level", 78.6, 29.9, "mic", "Microphone level", "MIC LEVEL", manual_ref="1")
knob("mic.low", 38.2, 74.1, "mic", "Microphone low EQ", "LOW", manual_ref="3")
for i, x in enumerate((119.2, 149.5, 179.8, 210.3)):
    knob(f"fx.knob_{i+1}", x, 29.9, "fx", f"FX control {i+1}", str(i + 1), manual_ref=str(5 + i))
knob("output.master", 291.1, 29.9, "output", "Master output level", "MASTER", manual_ref="18")
knob("output.phones_vol", 250.7, 74.1, "output", "Headphone level", "PHONES VOL", manual_ref="15")
knob("output.phones_mix", 291.1, 74.1, "output", "Headphone mix", "PHONES MIX", manual_ref="16")
EQ = [
    ("deck_a.low", 58.4, "LOW"),
    ("deck_a.mid", 88.7, "MID"),
    ("deck_a.high", 119.2, "HIGH"),
    ("deck_a.gain", 149.5, "GAIN"),
    ("deck_b.gain", 179.8, "GAIN"),
    ("deck_b.low", 210.3, "LOW"),
    ("deck_b.mid", 240.6, "MID"),
    ("deck_b.high", 270.9, "HIGH"),
]
for id, x, l in EQ:
    knob(
        id,
        x,
        127.6,
        id.split(".")[0],
        ("Gain" if l == "GAIN" else l.capitalize() + " EQ") + ", deck " + id[5].upper(),
        l,
        manual_ref="21" if l == "GAIN" else "22",
    )


def small(part, id, x, yd, name, label=None, ref=None, **k):
    P.put(
        part,
        id,
        (dx(x), dy(yd)),
        id.split(".")[0],
        name,
        **({"label": label} if label else {}),
        **({"manual_ref": ref} if ref else {}),
        **k,
    )


small("key_led", "output.key_lock", 250.7, 30, "Key lock, both decks", "KEY DECK A+B", "17")
for id, x, n, l, r in (
    ("fx.on", 118.9, "FX on", "ON", "9"),
    ("fx.down", 149.5, "Previous effect", "FX ▼", "10"),
    ("fx.up", 180, "Next effect", "FX ▲", "11"),
    ("fx.action", 210.3, "FX action", "ACTION", "12"),
):
    small("key_led", id, x, 54, n, l, r)
small("key_led", "mic.ext_in_a", 78.7, 64.3, "External input to deck A", "EXT IN A", "4")
small("key_led", "mic.ext_in_b", 78.7, 84.7, "External input to deck B", "EXT IN B", "4")
small("key_led", "output.cue_a", 149.5, 84.5, "Headphone cue, deck A", "CUE A", "13")
small("key_led", "output.cue_b", 180, 84.5, "Headphone cue, deck B", "CUE B", "13")
for id, x, l in EQ:
    if l != "GAIN":
        small("key_led", id + "_kill", x, 151.7, f"Kill {l.lower()}, deck {id[5].upper()}", "KILL", "22")
for d, x, xs in (("deck_a", 149.7, 33.1), ("deck_b", 180.0, 296.2)):
    L = d[-1].upper()
    for part, n, yd, l, r in (
        ("key_plain", "set_cue", 157.8, "SET CUE", "23"),
        ("key_plain", "set_loop", 173.6, "SET LOOP", "24"),
        ("key_led", "reloop", 189.4, "RELOOP", "25"),
        ("key_led", "sync", 205.2, "SYNC", "26"),
        ("key_led", "scratch", 221.1, "SCRATCH", "27"),
    ):
        small(part, f"{d}.{n}", x, yd, f"{l.capitalize()}, deck {L}", l, r)
    for n, yd, nm, ic, r in (
        ("search_back", 120.2, "Search back", "rewind", "33"),
        ("search_forward", 136.05, "Search forward", "forward", "33"),
        ("bend_minus", 230.5, "Pitch bend slower", "minus", "31"),
        ("bend_plus", 246.4, "Pitch bend faster", "plus", "31"),
    ):
        small("key_plain", f"{d}.{n}", xs, yd, f"{nm}, deck {L}", None, r, cap_icon=ic)
for d, xp, xc in (("deck_a", 61.3, 91.64), ("deck_b", 238.36, 268.73)):
    L = d[-1].upper()
    P.put("key_big", f"{d}.play", (dx(xp), dy(244.13)), d, f"Play, deck {L}", cap_icon="play", manual_ref="29")
    P.put("key_big", f"{d}.cue", (dx(xc), dy(244.13)), d, f"Cue, deck {L}", manual_ref="30")
    for n, x in (("play_lamp", xp - 7.0), ("cue_lamp", xc - 6.9)):
        P.put(
            "lamp",
            f"{d}.{n}",
            (ph(x, "ABOVE", "dish", 0.4), dy(232.5)),
            d,
            f"Lamp over {'PLAY' if n[0]=='p' else 'CUE'}, deck {L}",
            h_seat=-0.9,
        )
P.put("lamp", "mic.clip", (dx(58.4), dy(19.42)), "mic", "Microphone clip lamp", label="CLIP", manual_ref="2", h_seat=-0.9)
P.put("lamp", "output.power", (dx(271.0), dy(19.4)), "output", "Power lamp", label="POWER ON", manual_ref="19", h_seat=-0.9)
P.put("jog", "deck_a.jog", (dx(76.39), dy(194.76)), "deck_a", "Scratch wheel, deck A", manual_ref="34")
P.put("jog", "deck_b.jog", (dx(253.4), dy(194.76)), "deck_b", "Scratch wheel, deck B", manual_ref="34")
slot = lambda x, a, b: dict(x=dx(x), y0=dy(a), y1=dy(b), w=dx(3.68))
P.put(
    "fader_cap",
    "deck_a.pitch",
    (dx(33.26), dy(183.24)),
    "deck_a",
    "Pitch fader, deck A",
    type="pitch_fader",
    slot=slot(33.26, 146.66, 219.83),
    manual_ref="32",
)
P.put(
    "fader_cap",
    "deck_b.pitch",
    (dx(296.33), dy(183.24)),
    "deck_b",
    "Pitch fader, deck B",
    type="pitch_fader",
    slot=slot(296.33, 146.66, 219.83),
    manual_ref="32",
)
P.put(
    "fader_cap",
    "deck_a.volume",
    (dx(119.26), dy(202.2)),
    "deck_a",
    "Volume, deck A",
    slot=slot(119.26, 165.65, 238.82),
    label="VOLUME",
    manual_ref="28",
)
P.put(
    "fader_cap",
    "deck_b.volume",
    (dx(210.33), dy(202.2)),
    "deck_b",
    "Volume, deck B",
    slot=slot(210.33, 165.65, 238.82),
    label="VOLUME",
    manual_ref="28",
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    (dx(164.8), dy(246.48)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=dy(246.48), x0=dx(136.49), x1=dx(193.10), w=dx(3.68)),
    manual_ref="20",
    note="The drawing has the slot at 56.6 mm, the others at 73.2: the travel is about 45 mm between the end marks.",
)
rr = lambda p, id, x, z, n, t=0.6, **k: P.put(
    p,
    id,
    (ph(x, "RE_S", "rear straight on, solved camera", t), ph(z, "RE_S", "rear straight on, solved camera", t)),
    "rear",
    n,
    face="rear",
    **k,
)
for n, x, z in (("l", 113.5, 35.2), ("r", 113.4, 21.4)):
    P.place(
        "rca_washer",
        f"rca_washer_{n}",
        ph(x, "RE_S", "socket centre", 0.6),
        0,
        ph(z, "RE_S", "socket centre", 0.6),
        face="rear",
        parent="body",
    )
P.place(
    "switch_well", "switch_well", ph(282.2, "RE_S", "well", 0.6), 4.0, ph(40.9, "RE_S", "well", 0.6), face="rear", parent="body"
)
rr("power_key", "rear.power", 282.3, 41.0, "Power switch", label="POWER", manual_ref="43")
rr("inlet", "rear.mains", 282.2, 20.0, "Mains inlet", manual_ref="42")
rr("usb_b", "rear.usb", 231.0, 18.7, "USB", label="USB", manual_ref="41")
for id, x, z, c, n in (
    ("rear.master_l", 113.5, 35.2, "white", "Master output, left"),
    ("rear.master_r", 113.4, 21.4, "red", "Master output, right"),
    ("rear.in_b_l", 88.2, 34.7, "white", "Input B, left"),
    ("rear.in_b_r", 88.0, 20.8, "red", "Input B, right"),
    ("rear.in_a_l", 74.2, 34.6, "white", "Input A, left"),
    ("rear.in_a_r", 74.3, 20.9, "red", "Input A, right"),
):
    rr(
        "rca_" + c,
        id,
        x,
        z,
        n,
        label=n[-5:].strip()[0].upper(),
        manual_ref="39" if "master" in id else "36" if "_a_" in id else "38",
    )
rr("line_switch", "rear.phono_line", 87.2, 49.6, "Input B: PHONO or LINE", manual_ref="38")
rr("xlr", "rear.mic", 44.8, 27.4, "Microphone input", label="MIC INPUT", manual_ref="35")
rr("gnd", "rear.gnd", 80.2, 10.4, "Ground screw", label="GND", manual_ref="37")
JX, JY, JZ = (
    ph(266.6, "A0+B0+ABOVE", "jack", 0.6),
    ph(278.0, "ABOVE+A0", "back wall of the recess at the jack", 0.8),
    ph(18.6, "A0+B0+ABOVE", "jack on the back wall", 0.8),
)
P.place(
    "phones_jack",
    "phones_jack",
    JX,
    JY,
    JZ,
    axis=(0, math.cos(math.radians(14)), math.sin(math.radians(14))),
    parent="apron",
    note="stands on the back wall of the recess and points 14 degrees up",
)
P.control_of(
    ["phones_jack"],
    "front.phones",
    (JX, 290.5),
    "front",
    "Headphones",
    "socket",
    face="front",
    c="photo",
    src="A0+B0+ABOVE",
    tol=0.8,
    z=JZ,
    style="trs",
    dia=9.6,
    protrude=0.1,
    manual_ref="14",
    recessed_mm=round(290.5 - 278.0, 1),
)

# ---- 5. printing (white on black; read off the flat photo ABOVE, frames and scales off the drawing) ----------------------------------
WH, DK = "#dcd8ca", "#2a2b2d"
tx = lambda t, x0, y0, x1, y1, **k: P.text(t, [x0, y0, x1, y1], "ABOVE", color=k.pop("color", WH), **k)
ln = lambda pts, w=0.8, src="TOP", **k: P.print(
    "printed_path" if len(pts) > 2 else "printed_line", None, src, points=[list(p) for p in pts], line_mm=w, color=WH, **k
)


def box_(pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return [min(xs), min(ys), max(xs), max(ys)]


def path(pts, w=0.8, src="TOP"):
    P.print("printed_path", box_(pts), src, points=[[RND(a), RND(b)] for a, b in pts], line_mm=w, color=WH)


def arc(cx_, cy_, r, a0, a1, n=5):
    return [
        (cx_ + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), cy_ - r * math.cos(math.radians(a0 + (a1 - a0) * i / n)))
        for i in range(n + 1)
    ]


def cup(x0, y0, x1, y1, r=1.6):
    path([(x0, y0)] + arc(x0 + r, y1 - r, r, 270, 180) + arc(x1 - r, y1 - r, r, 180, 90) + [(x1, y0)])


def frame(x0, y0, x1, y1, **k):
    P.print("printed_frame", [x0, y0, x1, y1], "TOP", line_mm=0.8, corner_r=1.6, color=WH, **k)


R1, R2 = Y(18.07) + 0.1, Y(97.06)
cup(19.4, R1, 96, R2)
cup(102, R1, 227.44, Y(70.34))
frame(102, Y(76.32), 227.44, R2)
cup(234, R1, 310, R2)
frame(67.7, Y(55.02), 89.83, Y(95.5))
frame(239.5, 26.0, 262.0, 47.9)
for x in (23.26, 286.31):
    frame(x, Y(112.69), x + 19.95, Y(143.12))
    frame(x, Y(223.34), x + 19.95, Y(253.76))
for x, a, b in ((134.29, 110.58, 145.0), (195.11, 110.58, 145.0), (164.76, 110.58, 229.4)):
    P.print("printed_line", [x - 0.4, Y(a), x + 0.4, Y(b)], "TOP", points=[[x, Y(a)], [x, Y(b)]], line_mm=0.8, color=WH)


def pill(t, x, y, w=8.6, h=2.8):
    P.print(
        "printed_box",
        [RND(x - w / 2), RND(y - h / 2), RND(x + w / 2), RND(y + h / 2)],
        "ABOVE",
        color=WH,
        corner_r=1.3,
        what=f"light field behind {t}",
    )
    k = dict(HIGH=3.1, LOW=2.8, MID=2.4, GAIN=3.1)[t]
    tx(t, RND(x - k), RND(y - 0.95), RND(x + k), RND(y + 0.95), color=DK)


def pm(x, y):
    tx("–", RND(x - 9.1), RND(y - 0.3), RND(x - 7.3), RND(y + 0.3))
    P.print(
        "printed_icon",
        [RND(x + 7.4), RND(y - 0.95), RND(x + 9.3), RND(y + 0.95)],
        "ABOVE",
        icon="plus",
        color=WH,
        outlines=[
            [[x + 7.4, y - 0.3], [x + 9.3, y - 0.3], [x + 9.3, y + 0.3], [x + 7.4, y + 0.3]],
            [[x + 8.05, y - 0.95], [x + 8.65, y - 0.95], [x + 8.65, y + 0.95], [x + 8.05, y + 0.95]],
        ],
    )


pm(38.2, 48.0)
pill("HIGH", 38.2, 52.0)
tx("MIC INPUT", 28.6, 56.5, 47.7, 58.9, bold=True)
pm(38.2, 91.3)
pill("LOW", 38.2, 95.5)
tx("CLIP", 55.7, 26.3, 61.3, 28.1)
pm(78.6, 48.1)
tx("MIC LEVEL", 72.1, 51.2, 85.2, 53.0)
tx("EXT IN A", 73.1, 74.9, 84.0, 76.7)
tx("EXT IN B", 73.0, 94.7, 84.0, 96.5)
for i, x in enumerate((119.4, 149.7, 179.8, 210.2)):
    tx(str(i + 1), x - 0.65, 48.6, x + 0.65, 50.4)
tx("ON", 117.4, 65.1, 121.3, 66.9)
tx("FX ▼", 146.4, 65.1, 152.6, 66.9)
tx("FX ▲", 176.7, 65.2, 182.7, 67.0)
tx("ACTION", 205.4, 65.3, 214.5, 67.1)
tx("FX CONTROL", 153.3, 68.3, 175.7, 70.7, bold=True)
tx("CUE A", 145.5, 95.0, 153.2, 96.8)
tx("CUE B", 175.6, 95.0, 183.3, 96.8)
tx("BCD3000", 103.3, 93.9, 123.8, 96.3)
P.brand([103.2, 80.8, 139.9, 89.2], "ABOVE", "wordmark B-CONTROL DEEJAY (maker's own lettering, two lines)")
P.brand([194.6, 80.6, 220.6, 98.3], "ABOVE", "maker logo, ear in a triangle")
P.brand([265.0, 51.4, 277.0, 66.6], "ABOVE+UPR", "partner sticker TRAKTOR LE ENABLED, white, 12 x 15 mm")
tx("POWER", 266.3, 26.6, 275.8, 28.3)
tx("ON", 269.3, 28.8, 272.6, 30.5)
tx("KEY", 248.2, 41.8, 253.0, 43.5)
tx("DECK A+B", 244.3, 44.3, 257.0, 46.0)
pm(291.1, 48.3)
tx("MASTER", 286.1, 51.3, 296.4, 53.1)
tx("OUTPUT", 284.2, 56.7, 298.2, 59.1, bold=True)
pm(250.5, 91.5)
tx("PHONES VOL", 242.2, 95.0, 258.3, 96.8)
pm(291.1, 91.5)
tx("PHONES MIX", 283.0, 95.0, 299.0, 96.8)
for id, x, l in EQ:
    if l == "GAIN":
        P.print("printed_dots", [x - 0.8, 110.7, x + 0.8, 112.3], "ABOVE", points=[[x, 111.5]], dot_mm=1.6, color=WH)
    else:
        tx("0", x - 0.9, 110.6, x + 0.9, 112.5)
        tx("KILL", x - 2.6, 158.3, x + 2.6, 160.0)
    pm(x, 142.4)
    pill(l, x, 143.9, 8.4, 2.6)
for x in (33.1, 296.4):
    tx("SEARCH", x - 5.0, 127.1, x + 5.0, 128.9)
    tx("BEND", x - 3.4, 237.1, x + 3.4, 238.9)
KY = lambda yd: Y(yd)


def on_key(id, outlines, icon, col=DK):
    xs, ys = [p[0] for o in outlines for p in o], [p[1] for o in outlines for p in o]
    P.print(
        "printed_icon",
        [RND(min(xs)), RND(min(ys)), RND(max(xs)), RND(max(ys))],
        "ABOVE+B2",
        icon=icon,
        on=id,
        color=col,
        outlines=[[[RND(a), RND(b)] for a, b in o] for o in outlines],
    )


for d, xs, xp, xc in (("deck_a", 33.1, 61.3, 91.64), ("deck_b", 296.2, 238.36, 268.73)):
    y1, y2, y3, y4, y5 = KY(120.2), KY(136.05), KY(230.5), KY(246.4), KY(244.13)
    on_key(
        d + ".search_back", [[(xs + a, y1), (xs + a + 2.1, y1 - 1.3), (xs + a + 2.1, y1 + 1.3)] for a in (-2.6, 0.2)], "rewind"
    )
    on_key(d + ".search_forward", [[(xs + a + 2.1, y2), (xs + a, y2 - 1.3), (xs + a, y2 + 1.3)] for a in (-2.4, 0.4)], "forward")
    on_key(d + ".bend_minus", [[(xs - 1.5, y3 - 0.4), (xs + 1.5, y3 - 0.4), (xs + 1.5, y3 + 0.4), (xs - 1.5, y3 + 0.4)]], "minus")
    on_key(
        d + ".bend_plus",
        [
            [(xs - 1.5, y4 - 0.3), (xs + 1.5, y4 - 0.3), (xs + 1.5, y4 + 0.3), (xs - 1.5, y4 + 0.3)],
            [(xs - 0.3, y4 - 1.5), (xs + 0.3, y4 - 1.5), (xs + 0.3, y4 + 1.5), (xs - 0.3, y4 + 1.5)],
        ],
        "plus",
    )
    on_key(d + ".play", [[(xp - 1.6, y5 - 1.95), (xp + 1.9, y5), (xp - 1.6, y5 + 1.95)]], "play")
    tx("CUE", RND(xc - 5.2), RND(y5 - 1.7), RND(xc + 5.2), RND(y5 + 1.7), color=DK, on=d + ".cue", bold=True)
for x in (76.39, 253.4):
    P.print(
        "printed_arc_text",
        [x - 18, 160.7, x + 18, 167.5],
        "ABOVE",
        text="PITCH BEND/CUE SEARCH",
        centre=[x, Y(194.76)],
        r_mm=32.0,
        from_deg=-31,
        to_deg=31,
        size_mm=1.9,
        color=WH,
    )


def ticks(rows, w=0.5, src="TOP"):
    b = box_([p for r in rows for p in ((r[0], r[1]), (r[2], r[3]))])
    P.print("printed_lines", b, src, points=[[RND(v) for v in r] for r in rows], line_mm=w, color=WH)


YP = [Y(153.36 + 5.974 * i) for i in range(11)]
YV = [Y(172.0 + 6.0 * i) for i in range(11)]
for x, y0, big in ((33.26, YP, (0, 5, 10)), (296.33, YP, (0, 5, 10)), (119.26, YV, ()), (210.33, YV, ())):
    for w, keep in ((0.75, [i for i in range(11) if i in big]), (0.5, [i for i in range(11) if i not in big])):
        if keep:
            ticks(
                [(x + s * a, y0[i], x + s * b, y0[i]) for i in keep for s, a, b in ((-1, 8.14, 2.87), (1, 2.82, 8.09))],
                w,
                "TOP" if y0 is YP else "ABOVE",
            )
ticks([(142.1 + 4.5 * i, a, 142.1 + 4.5 * i, b) for i in range(11) for a, b in ((238.2, 243.5), (249.2, 254.4))], 0.55, "ABOVE")
for x in (21.3, 308.0):
    tx("–", x - 1.1, 153.1, x + 1.1, 153.8)
    tx("0", x - 1.0, 182.3, x + 1.0, 184.3)
    tx("+", x - 1.0, 212.0, x + 1.0, 213.9)
for x, s in ((119.0, -1), (210.4, 1)):
    tx("VOLUME", x - 5.2, 240.6, x + 5.2, 242.4)
tx("A", 117.1, 244.6, 121.0, 248.1, bold=True)
tx("B", 208.3, 244.6, 212.0, 248.1, bold=True)
for o in ([[113.3, 246.3], [116.1, 244.6], [116.1, 248.1]], [[215.9, 246.3], [213.1, 244.6], [213.1, 248.1]]):
    P.print("printed_icon", box_(o), "ABOVE", icon="triangle", outline=o, color=WH)
for x, dxl in ((149.5, 0), (179.9, 0)):
    for t, w, y in (
        ("SET CUE", 5.2, 164.1),
        ("SET LOOP", 5.9, 179.9),
        ("RELOOP", 4.8, 195.8),
        ("SYNC", 3.5, 211.8),
        ("SCRATCH", 5.8, 227.7),
    ):
        tx(t, x - w, y, x + w, y + 1.8)
for x, s in ((134.3, 1), (195.0, -1)):
    path([(x + s * 4.3, 166.2), (x + s * 2.0, 166.2), (x + s * 0.6, 166.8), (x, 168.2), (x, 178.7)], 0.6, "ABOVE")
    path([(x, 183.1), (x, 193.7), (x + s * 0.6, 195.1), (x + s * 2.0, 195.7), (x + s * 4.2, 195.7)], 0.6, "ABOVE")
    P.print(
        "printed_arc",
        [x - 1.6, 179.2, x + 1.6, 182.4],
        "ABOVE",
        centre=[x, 180.8],
        r_outer=1.6,
        arcs=[dict(a0=-60, a1=230, w0=0.55, w1=0.55)],
        color=WH,
        what="loop sign, open ring with an arrow head at its upper left",
    )
P.print("printed_frame", [260.1, 254.2, 273.8, 257.0], "ABOVE", line_mm=0.5, corner_r=1.4, color=WH)
tx("PHONES", 262.0, 254.8, 271.9, 256.5)
P.print(
    "printed_icon",
    [265.7, 257.0, 268.3, 258.6],
    "ABOVE",
    icon="arrow down",
    outline=[[265.7, 257.0], [268.3, 257.0], [267.0, 258.6]],
    color=WH,
)
# rear wall: x as on the top, z above the desk
rt = lambda t, x0, z0, x1, z1, **k: P.text(
    t, [min(x0, x1), z0, max(x0, x1), z1], "RE_S", face="rear", color=k.pop("color", "#e2e2de"), **k
)
rf = lambda x0, z0, x1, z1, **k: P.print(
    "printed_frame", [x0, z0, x1, z1], "RE_S", face="rear", line_mm=k.pop("line", 0.5), corner_r=1.2, color="#e2e2de", **k
)
rb = lambda x0, z0, x1, z1, what: P.print(
    "printed_box", [x0, z0, x1, z1], "RE_S", face="rear", color="#dfe3e2", corner_r=1.2, what=what
)
rf(101.1, 7.8, 124.4, 58.9)
rb(101.9, 53.7, 123.8, 58.3, "light field")
rt("MASTER OUTPUT", 103.4, 55.0, 122.9, 57.0, color=DK)
rf(62.5, 7.7, 99.2, 58.9)
rf(63.4, 53.8, 98.3, 58.3, line=0.35)
rt("ANALOG INPUTS", 70.2, 55.0, 92.4, 57.0)
rf(28.2, 7.8, 60.6, 58.9)
rf(29.2, 53.5, 59.6, 58.3, line=0.35)
rt("MIC INPUT", 37.5, 55.0, 52.2, 57.0)
rf(220.7, 7.6, 241.3, 36.0)
rb(221.6, 31.4, 240.5, 35.4, "light field")
rt("USB", 228.1, 32.5, 233.6, 34.3, color=DK)
rt("POWER", 278.1, 27.4, 286.5, 29.1)
P.print(
    "printed_arc_text",
    [38.4, 38.9, 51.2, 42.6],
    "RE_R",
    face="rear",
    text="INVISIBLE MIC PRE",
    centre=[44.8, 27.4],
    r_mm=12.4,
    from_deg=-28,
    to_deg=28,
    size_mm=1.7,
    color="#e2e2de",
    what="curved over the microphone socket; 0 degrees = straight up, read from the left to the right by someone who looks at the rear",
)
rt("PHONO", 86.0, 43.6, 92.8, 45.4)
rt("LINE", 86.1, 40.5, 90.5, 42.3)
P.print(
    "printed_line",
    [83.8, 42.7, 92.9, 43.1],
    "RE_S",
    face="rear",
    points=[[83.8, 42.9], [92.9, 42.9]],
    line_mm=0.4,
    color="#e2e2de",
)
for o in ([[83.8, 43.6], [85.6, 43.6], [84.7, 45.4]], [[83.8, 42.3], [85.6, 42.3], [84.7, 40.5]]):
    P.print("printed_icon", box_(o), "RE_S", face="rear", icon="arrow", outline=o, color="#e2e2de")
rt("PHONO", 70.7, 42.0, 77.7, 43.8)
rt("L", 119.8, 33.9, 120.9, 35.7)
rt("R", 119.6, 19.6, 120.9, 21.4)
rt("L", 94.7, 33.9, 95.8, 35.7)
rt("R", 94.6, 19.7, 95.9, 21.5)
rt("R", 66.8, 20.4, 68.1, 22.2)
rt("GND", 85.9, 9.8, 91.3, 11.6)
rb(93.9, 25.7, 98.2, 29.9, "badge B")
rt("B", 95.2, 26.8, 96.9, 28.8, color=DK)
rb(63.5, 26.1, 67.8, 30.4, "badge A")
rt("A", 64.7, 27.2, 66.6, 29.2, color=DK)
for x, z0, z1 in ((81.4, 30.9, 53.7), (81.2, 17.5, 25.5), (88.1, 26.1, 29.1), (74.3, 26.1, 29.1)):
    P.print(
        "printed_line",
        [x - 0.2, z0, x + 0.2, z1],
        "RE_R+RE_S",
        face="rear",
        points=[[x, z0], [x, z1]],
        line_mm=0.4,
        color="#e2e2de",
    )
rt("L", 66.9, 33.9, 68.0, 35.7)
P.brand([183.0, 54.4, 266.8, 60.0], "RE_S", "wordmark B-CONTROL DEEJAY in one line", face="rear")
rt("BCD3000", 242.5, 50.8, 266.3, 54.1)
rt("USB•MIDI•DJ CONTROLLER", 200.7, 45.2, 266.3, 48.6)
rt("CONCEIVED AND DESIGNED BY BEHRINGER GERMANY.", 205.0, 41.5, 266.1, 43.3)
rt("MADE IN CHINA.", 246.9, 38.7, 266.0, 40.5)
rt("CAUTION", 251.6, 33.7, 265.6, 36.0, bold=True)
for i, (t, x) in enumerate(
    (
        ("TO REDUCE THE RISK OF", 243.6),
        ("FIRE OR ELECTRIC SHOCK", 243.0),
        ("DO NOT EXPOSE THIS", 246.0),
        ("EQUIPMENT TO RAIN", 246.4),
        ("OR MOISTURE.", 252.0),
    )
):
    rt(t, x, 31.1 - 2.25 * i, 265.5, 32.7 - 2.25 * i)
rt("CAUTION", 204.6, 34.5, 218.1, 36.8, bold=True)
for i, (t, x) in enumerate(
    (
        ("TO REDUCE THE RISK OF ELECTRIC SHOCK DO", 175.5),
        ("NOT REMOVE COVER. NO USER-SERVICEABLE", 176.0),
        ("PARTS INSIDE: REFER SERVICING TO", 183.9),
        ("QUALIFIED PERSONNEL.", 195.5),
    )
):
    rt(t, x, 32.3 - 2.55 * i, 218.0, 33.9 - 2.55 * i)
rb(126.2, 42.0, 173.0, 59.2, "warning label")
for t, x0, z0, x1, z1 in (
    ("CAUTION", 142.7, 54.9, 156.6, 57.3),
    ("RISK OF ELECTRIC SHOCK!", 139.1, 52.9, 160.4, 54.1),
    ("DO NOT OPEN!", 143.9, 51.2, 155.7, 52.4),
    ("ATTENTION", 140.9, 47.5, 158.8, 49.9),
    ("RISQUE DE CHOC ELECTRIQUE!", 137.7, 45.7, 162.3, 46.9),
    ("NE PAS OUVRIR!", 143.3, 44.0, 156.7, 45.2),
):
    rt(t, x0, z0, x1, z1, color=DK)
for a, b, w in ((163.9, 169.9, "warning triangle with a flash"), (130.1, 135.9, "warning triangle with an exclamation mark")):
    P.print(
        "printed_icon",
        [a, 47.0, b, 53.2],
        "RE_S",
        face="rear",
        icon=w,
        outline=[[a, 47.0], [b, 47.0], [(a + b) / 2, 53.2]],
        color=DK,
    )
P.brand([126.0, 32.9, 173.1, 38.1], "RE_S", "web address of the maker", face="rear")
rf(126.2, 16.6, 172.9, 27.8, title=None)
rf(126.2, 7.6, 172.8, 14.8)
rb(127.6, 17.6, 171.4, 26.6, "serial number label with bar code: different on every unit, leave without text")
rb(128.0, 8.6, 166.0, 13.8, "date code label: different on every unit, leave without text")
P.brand([184.2, 8.1, 210.6, 18.5], "RE_S", "approval marks (CE, C-tick) between four corner angles", face="rear")
P.brand([287.0, 52.4, 307.6, 61.4], "RE_S+RE_L", "RoHS sticker, oval; a sticker, not on every unit", face="rear")
rf(252.0, 9.9, 258.0, 16.4, line=0.4)
rf(253.7, 11.6, 256.3, 14.7, line=0.4)
rb(267.4, 7.4, 297.0, 11.9, "voltage label")
rt("100 - 240 V~ 50/60 Hz 7 W", 269.5, 8.7, 294.8, 10.6, color=DK)
P.print(
    "printed_arc",
    [280.0, 52.3, 284.4, 56.7],
    "RE_S",
    face="rear",
    centre=[282.2, 54.3],
    r_outer=2.1,
    arcs=[dict(a0=35, a1=325, w0=0.5, w1=0.5)],
    color="#e2e2de",
    what="power sign",
)
P.print(
    "printed_line",
    [282.0, 54.4, 282.4, 57.0],
    "RE_S",
    face="rear",
    points=[[282.2, 54.4], [282.2, 57.0]],
    line_mm=0.5,
    color="#e2e2de",
)
for f in ("left", "right"):
    P.brand(
        [58, 18, 225, 44], "B2" if f == "left" else "B3", "maker's name pressed into the cheek, about 17 mm high letters", face=f
    )

# ---- 6. proof and words -------------------------------------------------------------------------------------------------------
P.check("depth: case 290.5 and phono sockets 8.8 against the published 300 (approx.)", 299.3, 300, "SPEC", 1.0)
P.check("case depth in the photos against the drawing in the manual (scaled by its 330 mm width)", 290.5, 289.6, "TOP", 1.0)
P.check("height: tops of the rear knobs over the desk against the published 100 (approx., one digit)", 92.8, 100, "SPEC", 8.0)
P.check(
    "width: bottom tray and both cheeks in the straight rear photo (y 0, 310.4) against the outline in the manual at the rear corners (317.4)",
    310.4,
    317.4,
    "TOP",
    2.5,
)
RAW = P.raw
for k, t in (
    ("ABOVE", "from above"),
    ("B0", "front left"),
    ("B2", "left"),
    ("B3", "rear right"),
    ("A0", "front"),
    ("A1", "from above, second unit"),
    ("FR_R", "front right"),
    ("RE_S", "rear"),
):
    if os.path.exists(f"{RAW}/work/cam-{k}.json"):
        P.camera_file(k, f"work/cam-{k}.json", name=t)
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file(
        "ABOVE",
        "work/flat.json",
        note="Photo laid flat in plan with its solved camera, so knobs and keys that stand above the panel lean outward in it and the search often finds their tops; by eye the scale rings, slots, frames and words sit on the drawn places within a few tenths of a millimetre.",
    )
P.gaps = [
    "Size: the task's 410 x 300 x 90 mm has no source. The maker prints 330 x 100 x 300 mm (approx.) under the label H x W x D; the BCD2000 sheet and every photo show that it is width 330, height 100, depth 300.",
    "Height: nine solved photos give 92.8 mm to the knob tops, 7 mm less than the published approx. 100. The feet (6 mm, plus or minus 1) are the weakest number. A real unit with a ruler would settle it.",
    "The maker's own renders are squashed in height by 0.906 (width and depth are right): no height was taken from them, only the look of both ends.",
    "Front view: no straight photo; the apron, its grooves and the recess come from three solved angled photos (about 0.6 mm).",
    "Ends: only angled photos and the maker's renders; the cross section of the cheeks and of the hood ends comes from their outlines in RE_S, A0, B3 and ABOVE and is good to about 1 mm (rounded corners are given as flat facets: smooth them), the depth of the pressed letters is an estimate.",
    "Underside: one photo, front left foot cut off (mirrored from the right one). It was laid flat by the two seams, the rear and the front edge: about 0.7 mm.",
    "Inside: no photo and no service manual found, so wall thickness, sheet thickness, screw posts, boards and switches are unknown or estimated.",
    "Lamps: POWER is seen lit red. The colour of the PLAY and CUE lamps was not seen on a real unit; the maker's render shows PLAY green. Key windows: red glass when off in close photos, lit colour not seen.",
    "Small rear lettering (L, R, PHONO, LINE, GND, badges): places read by eye, good to about 0.8 mm.",
    "Labels: the PHONO and LINE arrows, the sticker with the partner's name, RoHS, WEEE and PSE stickers differ from unit to unit; serial number and date are left blank on purpose.",
    "Spare parts: no shop with single caps or knobs of this unit was found. eBay, Reverb, Guitar Center, zZounds and Equipboard turn our tool away; their links are kept.",
    "Sister unit BCD2000: only its specification sheet was used, for the order of width, height and depth.",
]
P.brief = dict(
    summary="Compact black two-deck DJ controller with a raised, steeper mixer hood at the rear, bowed end cheeks, silver knobs, keys and tent shaped fader caps, two flat 61 mm scratch wheels and a ribbed front apron.",
    start_from="Nothing measured shares its shapes; for the way a stepped slope is built see native-instruments-traktor-kontrol-s4-mk1.",
    new_shapes=[
        "bowed end cheek with the end of the hood on it",
        "ribbed apron with a shovel shaped jack recess",
        "ten-rib silver knob in a sunk scale ring",
        "tent shaped fader cap with a grooved ridge",
        "scratch wheel with 12 slots and 12 finger hollows",
        "wedge feet",
    ],
)
P.play = [
    "PLAY: starts and stops the deck.",
    "CUE: back to the cue point, plays while held.",
    "Scratch wheel: bends the pitch while playing, searches in pause, scratches when SCRATCH is lit.",
    "EXT IN A and B: send the analog input to the deck.",
    "KILL: cuts a band of the EQ.",
    "KEY DECK A+B: keeps the key when the tempo changes.",
    "CUE A and B: deck into the headphones; PHONES MIX blends them with the master.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
