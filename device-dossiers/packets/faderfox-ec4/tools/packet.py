"""Faderfox EC4 packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (from the packet folder)
It needs the private raw folder /home/user/raw/faderfox-ec4/ (see fetch.py).

How the numbers were read: one common fit of seven pictures (the maker's two large photos and five review photos: right end, left end, rear,
rear corner, underside) gives one 3D outline of the case. The knob pitch of 26.0 mm sets the size; the key pitches 15.0 and 22.0, the row pitch
27.5 and the USB socket (11.0 x 12.1) come out right with it. All readings were taken square to the leaning panel:
    X from the middle of knob 1 to the right, U from the middle of knob 1 toward the player along the panel, N square up from the panel.
px, py, pz below turn them into the frame of the packet (x from the left edge, y in plan from the rear edge of the top, z above the desk).
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "faderfox-ec4"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. SOURCES -------------------------------------------------------------------------------------------------------------------
S = P.source
M_ = dict(tag="photo", tol=0.1)
R_ = dict(tag="photo", tol=0.2)
S("TOP", "photo/faderfox_EC4_top_view_white_large.jpg", title="Maker photo, straight above, 2000 x 3000", **M_)
S("ANGLE", "photo/faderfox_EC4_side_view_large.jpg", title="Maker photo, three-quarter view, 4320 x 3240", **M_)
b = "bonedo review photo, "
S("B_ANGLE", "photo/bonedo_02_Faderfox-EC4-2048x1205.jpg", title=b + "from the front right, display off", **R_)
S("B_TOP", "photo/bonedo_04_Faderfox-EC4-2048x1205.jpg", title=b + "straight above, display and LEDs off", **R_)
S("B_BOTTOM", "photo/bonedo_05_Faderfox-EC4-2048x1205.jpg", title=b + "whole underside", **R_)
S("B_REAR", "photo/bonedo_06_Faderfox-EC4-2048x1205.jpg", title=b + "rear, straight on", **R_)
S("B_RIGHT", "photo/bonedo_07_Faderfox-EC4-2048x1205.jpg", title=b + "right end, straight on", **R_)
S("B_LEFT", "photo/bonedo_08_Faderfox-EC4-2048x1205.jpg", title=b + "left end, straight on", **R_)
S("B_SETUP", "photo/bonedo_10_Faderfox-EC4-2048x1205.jpg", title=b + "keys, LEDs and display, Setup lit", **R_)
S("B_BARS", "photo/bonedo_11_Faderfox-EC4-2048x1205.jpg", title=b + "keys, LEDs and display, Bar lit", **R_)
S("B_NUM", "photo/bonedo_12_Faderfox-EC4-2048x1205.jpg", title=b + "keys, LEDs and display, Num lit", **R_)
S("B_P13", "photo/bonedo_13_Faderfox-EC4-2048x1205.jpg", title=b + "upper panel from above, Setup lit", **R_)
S("B_P15", "photo/bonedo_15_Faderfox-EC4-2048x1205.jpg", title=b + "upper panel from above, Name lit", **R_)
S("B_CORNER_L", "photo/bonedo_16_Faderfox-EC4-2048x1205.jpg", title=b + "rear left corner with both adapters plugged in", **R_)
S("B_CORNER_R", "photo/bonedo_17_Faderfox-EC4-2048x1205.jpg", title=b + "rear right corner with the angled USB plug", **R_)
S("B_KNOBS", "photo/bonedo_24_Faderfox-EC4-2048x1205.jpg", title=b + "encoder knobs close up", **R_)
S("B_BOX", "photo/bonedo_03_Faderfox-EC4-2048x1205.jpg", title=b + "open box with everything supplied", **R_)
S(
    "USED_TOP",
    "photo/marktplaats_3a7dd19f-878e-4741-89b3-e1e0136f1131.jpg",
    title="Used unit from above in daylight, unit off",
    **R_,
)
S("USED_REAR", "photo/marktplaats_74883b89-46ab-494f-af8a-7a43c0f7f705.jpg", title="Used unit, rear", **R_)
S("USED_BOTTOM", "photo/reverb_14984206-addd-4372-8637-e3396ad9bdca.jpg", title="Second used unit, whole underside", **R_)
S(
    "USED_FEET",
    "photo/reverb_645438de-c1cb-4dec-aa9a-49502405a5ef.jpg",
    title="Third used unit, underside at an angle, feet",
    **R_,
)
S("USED_CABLES", "photo/reverb_95381e74-3b8b-493a-bdf3-67e874f4f327.jpg", title="Second used unit, both cables", **R_)
S("SC4_BELOW", "photo/bonedo_faderfox_sc4_pc4_IMG_5755.jpg", title="Sister units PC4 and SC4 (same case) from below", **R_)
S("SC4_REAR", "photo/bonedo_faderfox_sc4_pc4_IMG_5745.jpg", title="Sister units PC4 and SC4 (same case) from behind", **R_)
S("SC4_DIN", "photo/bonedo_faderfox_sc4_pc4_IMG_5741.jpg", title="Sister units: MIDI adapter cable", **R_)
S("MAN2", "manual/EC4_Manual_V03.pdf", page=2, title="Manual V03: what is supplied, technical data")
S("MAN4", "manual/EC4_Manual_V03.pdf", page=4, title="Manual V03: overview of the controls")
S("QUICK", "manual/EC4_quick_start_guide.pdf", page=1, title="Quick start guide")

# ---- 2. FRAME ---------------------------------------------------------------------------------------------------------------------
LEAN = 11.08  # degrees the panel leans toward the player when the unit stands on its four feet
C, SN = math.cos(math.radians(LEAN)), math.sin(math.radians(LEAN))
XL, XR = -13.159, 91.669  # left and right edge of the top face
UR = -64.971  # rear edge of the top face
Z_REAR = 56.70  # rear edge of the top face above the desk
px = lambda X: X - XL
py = lambda U, N=0.0: (U - UR) * C + N * SN
pz = lambda U, N=0.0: Z_REAR - (U - UR) * SN + N * C
UP, DOWN = [0, SN, C], [0, -SN, -C]  # square out of the panel, square into the underside
OUT = [0, -C, SN]  # out of the rear plate (it stands square to the panel)
XC = (XL + XR) / 2
r3 = lambda q: [[round(float(a), 3) for a in p] for p in q]
arc = lambda c, r, a0, a1, n=16: [
    [c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))]
    for i in range(n + 1)
]


def at(X, U, src="TOP", how=None, tol=0.1):
    """a place on the panel, in plan"""
    return photo(px(X), src, how, tol), photo(py(U), src, how, tol)


def rect(X0, U0, X1, U1):
    return [px(X0), py(U0), px(X1), py(U1)]


def rear(X, N, src="B_REAR", how=None, tol=0.15, u=-63.388):
    """a place on the rear plate: x and height above the desk"""
    return photo(px(X), src, how, tol), photo(pz(u, N), src, how, tol)


def text(words, X0, U0, X1, U1, cap=None, src="TOP", **kw):
    P.text(words, rect(X0, U0, X1, U1), src, color=WHITE, **(dict(size_mm=cap) if cap else {}), **kw)


# ---- 3. BODY ----------------------------------------------------------------------------------------------------------------------
UC1, NC1, R1 = 99.80, -10.60, 10.60  # upper half of the rounded nose
UC2, NC2, R2 = 98.72, -11.90, 11.40  # lower half
UN = UC1 + R1  # tip of the nose
ULEG, NLEG, RLEG = -52.782, -42.229, 11.138  # round end of the rear leg
UIN, NB = -41.463, -23.297  # inner wall of the leg, underside
W = photo(XR - XL, "TOP", "left to right edge of the top face; five review photos fitted together with it", 0.15)
D = photo(py(UN, NC1), "B_RIGHT", "rear edge of the top face to the tip of the rounded nose, in plan", 0.3)
H = photo(Z_REAR, "B_RIGHT", "rear edge of the top face above the desk, both ends and the feet", 0.25)
FOOT = photo(1.9, "B_RIGHT", "case above the desk at the feet: 1.8 at the leg, 2.0 at the front", 0.3)
CASE, PLATE, KNOB, WHITE = "#1d1e20", "#1f2126", "#161617", "#eceef0"
GREY, GREEN, RED, BLUE = "#8d8b87", "#35b07a", "#d9432c", "#2f86d6"
P.slope([(0, H), (float(D), photo(Z_REAR - float(D) * SN / C, "B_RIGHT", tol=0.3))], "B_RIGHT")
P.identity = dict(
    brand="Faderfox",
    model="EC4",
    maker="Faderfox",
    category="controller",
    kind="MIDI encoder controller (the batch list calls it other)",
    decks=0,
    mixer_channels=0,
    status="current",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.63, "B_REAR", "upright corners, both ends and rear", 0.2),
    published=dict(
        width_mm=pub(105, "MAN2"),
        depth_mm=pub(180, "MAN2", "rear of the leg to the nose, on the desk"),
        height_mm=pub(70, "MAN2", "with the knobs, square to the panel"),
        weight_kg=pub(0.35, "MAN2"),
    ),
    measured=dict(
        lean_deg=photo(LEAN, "B_RIGHT", "from the four feet; panel toward the player", 0.15),
        width_over_the_joint_mm=photo(XR - XL + 2 * 0.778, "B_REAR", "widest place, at the lower edge of the upper case", 0.15),
        flat_top_length_along_panel_mm=photo(UC1 - UR, "ANGLE", "rear edge to where the nose begins to round", 0.3),
        length_along_panel_mm=photo(UN - UR, "B_LEFT", "rear edge to the tip of the nose", 0.3),
        rearmost_point_behind_top_edge_mm=photo(7.3, "B_RIGHT", "back of the leg, in plan behind the rear edge of the top", 0.3),
        knob_tops_above_desk_mm=photo(pz(0, 16.07), "B_RIGHT", "rear row, the highest points of the unit", 0.3),
        nose_tip_above_desk_mm=photo(pz(UN, NC1), "B_LEFT", tol=0.3),
        underside_square_to_panel_mm=photo(NB, "B_RIGHT", "flat underside below the top face", 0.15),
        leg_bottom_square_to_panel_mm=photo(NLEG - RLEG, "B_RIGHT", "lowest place of the leg below the top face", 0.2),
    ),
    feet=dict(
        count=4,
        dia_mm=8.0,
        centres_mm=[
            [round(px(x), 2), round(py(u, n), 2)]
            for x, u, n in ((-2.21, -50.0, -54.85), (80.45, -50.0, -54.85), (-3.80, 101.67, -25.15), (82.6, 101.67, -25.15))
        ],
    ),
    engine=dict(
        body_color=CASE,
        face_color=CASE,
        top_color=PLATE,
        legend_color=WHITE,
        top_roughness=0.5,
        top_metalness=0.3,
    ),
)
P.materials = [
    dict(
        part="case",
        material="ABS, black (est: moulded plastic case with a fine spark texture)",
        finish="fine matt grain",
        color=CASE,
        src="B_CORNER_R",
    ),
    dict(
        part="top and rear plate",
        material="aluminium sheet, black (est: anodised), printed white",
        finish="fine brushed grain, satin",
        color=PLATE,
        src="B_P13",
    ),
    dict(part="knobs", material="plastic, black (est)", finish="top matt and grainy, flutes glossy", color=KNOB, src="B_KNOBS"),
    dict(part="keys", material="plastic caps, dyed through (est)", finish="matt", color=GREY, src="B_KNOBS"),
]
P.specs = dict(
    power="USB bus power, less than 500 mW",
    weight_kg=pub(0.35, "MAN2"),
    encoders="16 endless push encoders without notches, 72 pulses for each turn",
    keys="7 function keys",
    screen="4 x 20 character OLED, yellow",
    midi="1 in, 1 out, 3.5 mm TRS type B; USB class compliant",
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MIDI in, 3.5 mm stereo jack, type B", count=1),
    dict(panel="rear", what="MIDI out, 3.5 mm stereo jack, type B", count=1),
]
back = py(ULEG, NLEG) - RLEG
P.check("width of the top face", float(W), 105, "MAN2", 0.5)
P.check("depth on the desk, back of the leg to the tip of the nose", py(UN, NC1) - back, 180, "MAN2", 2.0)
P.check("height square to the panel, bottom of the leg to the knob tops", 16.065 - NLEG + RLEG, 70, "MAN2", 1.5)
P.check("knob pitch, 3 steps of 26 mm (sets the scale of all readings)", 78.0, 78, "TOP", 0.5)

# ---- 4. PIECES: case --------------------------------------------------------------------------------------------------------------
# Own axes of both halves: x right from the middle, y along the panel toward the player from U = 17, z square to the panel, 0 = top face.
U0 = 17.0
yy = lambda q: r3([[u - U0, n] for u, n in q])  # [u, n] -> own [y, z]
JT, JB = -10.996, -11.701  # lower edge of the upper half, upper edge of the lower half
WALL = 2.5  # est
SIDE_T = yy([[UR, -18], [UN, -18]] + arc((UC1, NC1), R1, 0, 90) + [[UR, 0]])  # upper half seen from the end, longer than needed
FRONT_T = r3([[XL - XC - 0.778 * 18 / 10.996, -18], [XR - XC + 0.778 * 18 / 10.996, -18], [XR - XC, 0], [XL - XC, 0]])
TOP_OPEN = (98.2, 160.3)  # opening for the metal plate
UPL, XPL = (-61.65 + 98.44) / 2, (-9.9 + 88.12) / 2  # its middle
REAR_OPEN = dict(x0=-10.16, x1=88.54, n0=-4.08, n1=-42.37)
lean2 = math.tan(math.radians(2.66))
lowrear = lambda n: -65.196 + (JB - n) * lean2  # rear wall of the lower half
a_leg = 180 - 2.66  # where the straight rear wall runs into the round leg
SIDE_B = yy(
    [[lowrear(-5), -5]]
    + [
        [ULEG + RLEG * math.cos(math.radians(t)), NLEG + RLEG * math.sin(math.radians(t))]
        for t in [180 + 2.66 + (360 - 182.66) * i / 28 for i in range(29)]
    ]
    + [[UIN, NB - 2.5]]
    + arc((UIN + 2.5, NB - 2.5), 2.5, 180, 90, 6)
    + arc((UC2, NC2), R2, -90, 0, 14)
    + [[UC2 + R2, -5]]
)
side_x = lambda n, s: (XR + 0.603 - (JB - n) * 1.578 / 39.3 if s > 0 else XL - 0.603 + (JB - n) * 1.578 / 39.3) - XC
FRONT_B = r3([[side_x(-60, -1), -60], [side_x(-60, 1), -60], [side_x(-5, 1), -5], [side_x(-5, -1), -5]])
inner = lambda pts, k: r3([[x - math.copysign(k, x), z] for x, z in pts])
rear_cut = dict(
    box=[REAR_OPEN["x1"] - REAR_OPEN["x0"], 12, REAR_OPEN["n0"] - REAR_OPEN["n1"]],
    r=0.3,
    at=[round((REAR_OPEN["x0"] + REAR_OPEN["x1"]) / 2 - XC, 3), round(-64 - U0, 3), REAR_OPEN["n1"]],
    cut=True,
)
P.part(
    "case_top",
    "Upper half of the case",
    "chassis",
    dict(
        w=photo(XR - XL + 2 * 0.778, "B_REAR", "over its lower edge; 104.83 at the top face", 0.15),
        d=photo(UN - UR, "B_LEFT", "along the panel, rear wall to the tip of the nose", 0.3),
        h=photo(-JT, "B_RIGHT", "top face to its lower edge, square to the panel", 0.1),
    ),
    look=dict(type="chassis"),
    dims=dict(
        top_width=photo(XR - XL, "TOP", tol=0.15),
        walls_flare_out_each_side=photo(0.778, "B_REAR", "from the top face down to the joint, each end", 0.05),
        nose_r=photo(R1, "B_LEFT", "seen from the end; its middle lies 10.6 below the top face and 99.8 in front of knob 1", 0.3),
        top_edge_r=photo(1.40, "B_LEFT", "edges of the top face along both ends and the rear", 0.15),
        corner_r=photo(1.63, "B_REAR", "upright rear corners", 0.2),
        nose_end_r=photo(1.51, "B_RIGHT", "where the nose meets the ends", 0.2),
        plate_opening_w=photo(TOP_OPEN[0], "TOP", tol=0.15),
        plate_opening_len=photo(TOP_OPEN[1], "TOP", tol=0.2),
        rear_opening_w=photo(98.79, "B_REAR", "at the upper edge; 98.61 at the lower edge", 0.15),
        rear_opening_h=photo(38.3, "B_REAR", "through both halves", 0.15),
        rear_wall_t=photo(1.58, "B_CORNER_R", "from the rear edge of the top face forward to the rear plate", 0.2),
        wall_t=est(WALL, "usual wall of a moulded case this size; the inside is not on any picture", 0.7),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_RIGHT+B_LEFT+B_REAR+TOP",
        tol=0.2,
        base="the top face; heights below it are negative; y counts along the panel from a line 17.0 mm in front of the middle of the rear knob row",
        solids=[
            dict(pts=FRONT_T, d=400, within=dict(side=SIDE_T, w=200), round=1.4),
            dict(box=[300, 400, 20], at=[0, 0, JT - 20], cut=True),
            dict(pts=inner(FRONT_T, WALL), d=round(UN - UR - 2 * WALL, 3), at=[0, round((UN + UR) / 2 - U0, 3), -WALL], cut=True),
            dict(box=[TOP_OPEN[0], TOP_OPEN[1], 1.6], r=0.6, at=[round(XPL - XC, 3), round(UPL - U0, 3), -1.5], cut=True),
            dict(box=[TOP_OPEN[0] - 4, TOP_OPEN[1] - 4, 6], r=0.6, at=[round(XPL - XC, 3), round(UPL - U0, 3), -5], cut=True),
            rear_cut,
        ],
    ),
    material="ABS (est)",
    colour=CASE,
    finish="fine matt grain, a little shine on the rounded edges",
    detail=[
        "The ends flare out by 0.78 mm on each side from the top face down to the joint, so the unit is 106.4 mm wide at the joint.",
        "The rear wall is square to the panel. The front has no wall: the top face rolls over in one curve into the nose.",
        "Its rear wall is only a frame round the opening for the rear plate: 4.1 mm high above it.",
    ],
    mount="screwed to the lower half from below",
    refs=[
        ("B_RIGHT", "end outline, joint"),
        ("B_LEFT", "end outline"),
        ("B_REAR", "width, corners, opening"),
        ("ANGLE", "nose and edges"),
        ("B_ANGLE", "nose from the front right"),
    ],
    build=[
        "Pull the end outline across the width and keep only what the front outline shares with it.",
        "Round every edge by 1.4 mm (rear corners 1.6, nose ends 1.5), then cut it off flat at the joint.",
        "Cut the seat for the metal plate and the opening for the rear plate.",
    ],
    unknown=["wall thickness, ribs and screw posts inside", "how the metal plate is held"],
)
NOTCH = dict(x0=31.357, x1=46.672)
P.part(
    "case_bottom",
    "Lower half of the case with the rear leg",
    "chassis",
    dict(
        w=photo(XR - XL + 2 * 0.603, "B_REAR", "over its upper edge; 102.9 at the bottom of the leg", 0.15),
        d=photo(UC2 + R2 + 65.196, "B_LEFT", "along the panel, rear wall to nose", 0.3),
        h=photo(JB - NLEG + RLEG, "B_RIGHT", "upper edge to the bottom of the leg, square to the panel", 0.2),
    ),
    look=dict(type="chassis"),
    dims=dict(
        ends_lean_in_total=photo(
            1.578, "B_REAR", "each end moves in by this much from the joint down to the bottom of the leg", 0.1
        ),
        rear_wall_leans_in_deg=photo(2.66, "B_LEFT", "going down", 0.15),
        leg_end_r=photo(
            RLEG, "B_LEFT", "round end of the leg seen from the end; middle 52.78 behind knob 1 and 42.23 below the top face", 0.1
        ),
        leg_thickness=photo(UIN - ULEG + RLEG, "B_RIGHT", "outside of the rear wall to the inner wall", 0.2),
        leg_below_underside=photo(NB - NLEG + RLEG, "B_RIGHT", "square to the panel", 0.2),
        inner_corner_r=photo(2.5, "B_RIGHT", "between the underside and the leg", 0.7),
        underside_below_top_face=photo(-NB, "B_RIGHT", tol=0.15),
        nose_r=photo(R2, "B_LEFT", "lower half of the nose", 0.3),
        bottom_edge_r=photo(1.22, "B_RIGHT", "edges of the underside along both ends", 0.2),
        leg_side_edge_r=photo(2.05, "B_REAR", "edges between the leg and both ends", 0.3),
        front_lower_edge_r=photo(0.85, "B_RIGHT", tol=0.3),
        joint_gap=photo(JT - JB, "B_LEFT", "groove round the whole case between both halves", 0.1),
        joint_depth=photo(0.95, "B_RIGHT", "a thin lip closes it", 0.2),
        notch_w=photo(NOTCH["x1"] - NOTCH["x0"], "B_REAR", "room for the USB plug, cut through the rear wall of the leg", 0.15),
        wall_t=est(WALL, "usual wall of a moulded case this size; the inside is not on any picture", 0.7),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_RIGHT+B_LEFT+B_REAR+B_BOTTOM",
        tol=0.25,
        base="the top face; heights below it are negative; same axes as the upper half",
        solids=[
            dict(pts=FRONT_B, d=400, within=dict(side=SIDE_B, w=200), round=1.4),
            dict(box=[300, 400, 20], at=[0, 0, JB], cut=True),
            dict(  # room for the electronics: the flat part
                box=[100, 160, 30],
                r=3,
                at=[0, round((UR + UN) / 2 - U0, 3), NB + WALL],
                cut=True,
            ),
            rear_cut,
            dict(
                box=[round(NOTCH["x1"] - NOTCH["x0"], 3), 10, 3.1],
                at=[round((NOTCH["x0"] + NOTCH["x1"]) / 2 - XC, 3), round(-60.9 - 5 - U0, 3), -45.0],
                cut=True,
            ),
            dict(
                box=[round(NOTCH["x1"] - NOTCH["x0"], 3), 14, 14],
                at=[round((NOTCH["x0"] + NOTCH["x1"]) / 2 - XC, 3), round(-54.7 - 7 - U0, 3), -59.0],
                cut=True,
            ),
            dict(
                box=[69.0 + 7, 134, 0.6],
                r=2.0,
                at=[round((1.04 + 77.0) / 2 - XC, 3), round(-32.56 + 67 - U0, 3), NB - 0.3],
                cut=True,
            ),
        ]
        + [
            dict(cyl=[7.2, 2.3], at=[round(x - XC, 3), round(u - U0, 3), NB - 0.3], cut=True)
            for x in (85.5, -6.9)
            for u in (-36.2, 65.5)
        ],
    ),
    material="ABS (est)",
    colour=CASE,
    finish="fine matt grain",
    detail=[
        "The rear leg is part of this half: it lifts the rear edge so that the panel leans 11.1 degrees toward the player.",
        "Shallow field with the paper label, four round pockets for the case screws, a notch in the leg right under the USB socket.",
    ],
    refs=[
        ("B_RIGHT", "end outline with the leg"),
        ("B_LEFT", "end outline"),
        ("B_BOTTOM", "underside"),
        ("B_REAR", "leg, notch, opening"),
        ("B_CORNER_R", "notch and leg"),
        ("USED_BOTTOM", "underside of another unit"),
    ],
    build=[
        "Pull the end outline across the width, keep what the front outline shares with it, round the edges, cut it flat at the joint.",
        "Cut the label field, the four screw pockets, the opening for the rear plate and the notch.",
        "Add the thin lip that closes the joint 0.95 mm behind the outside.",
    ],
    unknown=[
        "inside: ribs, posts, whether the leg is hollow",
        "depth of the screw pockets (2 mm est) and of the label field (0.3 mm est)",
    ],
)
lip = lambda q, k: r3([[x - math.copysign(k, x), z] for x, z in q])
P.part(
    "joint_lip",
    "Thin lip that closes the joint",
    "ring",
    dict(
        w=photo(XR - XL + 2 * (0.69 - 0.95), "B_LEFT", "0.95 behind the outside of the case", 0.3),
        d=photo(UN - UR - 2 * 0.95, "B_LEFT", tol=0.4),
        h=photo(1.5, "B_RIGHT", "0.705 of it shows in the joint", 0.4),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_RIGHT+B_LEFT",
        tol=0.3,
        base="1.1 mm below the lower edge of the upper half",
        solids=[
            dict(box=[round(XR - XL + 2 * (0.69 - 0.95), 3), round(UN - UR - 2 * 0.95, 3), 1.5], r=1.5),
            dict(
                box=[round(XR - XL + 2 * (0.69 - 0.95) - 3, 3), round(UN - UR - 2 * 0.95 - 3, 3), 4],
                r=1.0,
                at=[0, 0, -1],
                cut=True,
            ),
            dict(
                box=[98.6, 8, 4],
                at=[round((REAR_OPEN["x0"] + REAR_OPEN["x1"]) / 2 - XC, 3), round(-(UN - UR) / 2 + 1, 3), -1],
                cut=True,
            ),
        ],
    ),
    material="ABS (est), part of the lower half (est)",
    colour="#2b2c2e",
    finish="matt",
    refs=[("B_RIGHT", "grey line inside the joint"), ("B_LEFT", "grey line inside the joint")],
    build=["A ring 0.95 mm behind the outside of the case; only 0.7 mm of its height shows."],
    unknown=["which half it belongs to"],
)
PLATE_T = 1.5
P.part(
    "panel_plate",
    "Printed metal plate of the panel",
    "plate",
    dict(
        w=photo(97.9, "TOP", "between the middles of the gaps 98.02", 0.15),
        d=photo(160.0 * C, "TOP", "in plan; 160.0 along the panel", 0.2),
        h=est(PLATE_T, "aluminium sheet let in flush; its edge is not on any picture", 0.5),
        corner_r=photo(0.5, "TOP", "corners look sharp", 0.3),
    ),
    look=dict(type="plate"),
    dims=dict(
        length_along_panel=photo(160.0, "TOP", "between the middles of the gaps 160.09", 0.2),
        gap_round_it=photo(0.15, "TOP", "dark line round the plate", 0.08),
        dish=photo(
            0.4, "ANGLE", "the plate is not quite flat: its middle lies up to this much off its edges on the maker's unit", 0.2
        ),
    ),
    printed="white screen print, all strokes with round ends",
    material="aluminium, black (est: anodised)",
    colour=PLATE,
    finish="satin with a very fine brushed grain along the width",
    detail=["Holes: 16 for the knobs, 7 for the keys, 5 for the LEDs, one window for the display."],
    mount="let into the upper half, flush with its rim; no screw to be seen",
    refs=[("TOP", "outline and print"), ("B_P13", "grain and print"), ("USED_TOP", "colour in daylight"), ("B_KNOBS", "holes")],
    build=["Lay it along the leaning top face. Cut one opening for every control (see opening_* in the pieces)."],
    unknown=["thickness", "how it is fixed"],
)
UPLATE, NPLATE = -63.388, (-4.467 - 41.945) / 2
XRP = (-9.826 + 88.170) / 2
RT = 1.5
rp = lambda X, N: [round(-(X - XRP), 3), round(-(N - NPLATE), 3)]  # own x (to the right as seen from behind) and y (down)
circle = lambda c, dia, n=40: r3(
    [[c[0] + dia / 2 * math.cos(2 * math.pi * i / n), c[1] + dia / 2 * math.sin(2 * math.pi * i / n)] for i in range(n)]
)
box4 = lambda c, w, h: r3(
    [[c[0] - w / 2, c[1] - h / 2], [c[0] + w / 2, c[1] - h / 2], [c[0] + w / 2, c[1] + h / 2], [c[0] - w / 2, c[1] + h / 2]]
)
P.part(
    "rear_plate",
    "Rear plate",
    "panel",
    dict(
        w=photo(98.0, "B_REAR", tol=0.12),
        d=photo(37.48, "B_REAR", "its height", 0.12),
        h=est(RT, "same sheet as the top plate; its edge is not on any picture", 0.5),
    ),
    look=dict(type="plate"),
    dims=dict(
        gap_round_it=photo(0.39, "B_REAR", "dark line round the plate; the opening is 98.7 x 38.3", 0.1),
        behind_rear_edge_of_top=photo(
            1.58, "B_CORNER_R", "let in by this much at the top, 0.4 at the bottom where the wall leans in", 0.2
        ),
        jack_hole_dia=photo(5.1, "B_REAR", tol=0.15),
        usb_opening_w=photo(12.2, "B_REAR", tol=0.2),
        usb_opening_h=photo(13.0, "B_REAR", tol=0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_REAR",
        tol=0.15,
        base="its inner face",
        solids=[
            dict(
                xy=box4([0, 0], 98.0, 37.48),
                holes=[circle(rp(12.644, -10.35), 5.1), circle(rp(65.681, -10.35), 5.1), box4(rp(39.2, -28.7), 12.2, 13.0)],
                h=RT,
            )
        ],
    ),
    material="aluminium, black (est: anodised)",
    colour="#232428",
    finish="satin, grainy, no print",
    detail=["No words on it: Midi in and Midi out are printed on the panel above the sockets."],
    mount="two screws",
    refs=[
        ("B_REAR", "outline and openings"),
        ("B_CORNER_R", "how deep it sits"),
        ("USED_REAR", "another unit"),
        ("SC4_REAR", "same plate on the sister units"),
    ],
    build=["Cut the plate with its three openings, let it in 1.58 mm behind the rear edge of the top."],
    unknown=["thickness", "diameter of the two screw holes (hidden)"],
)
P.part(
    "foot",
    "Clear rubber foot",
    "foot",
    dict(dia=photo(8.0, "B_BOTTOM", "round dome", 0.4), h=photo(2.2, "B_RIGHT", "1.8 to 2.1 stand out of the case", 0.4)),
    look=dict(type="foot"),
    dims=dict(seat_dia=photo(9.0, "B_BOTTOM", "round seat in the case", 0.4)),
    profile=dict(
        kind="revolve",
        rz=r3([[1.6, 0], [2.6, 0.12], [3.3, 0.45], [3.75, 0.95], [3.95, 1.5], [4.0, 2.2]]),
        c="photo",
        src="B_BOTTOM+B_RIGHT",
        tol=0.4,
        base="the desk",
    ),
    material="clear rubber (polyurethane, est), self-adhesive (est)",
    colour="#b9bcc0",
    finish="clear, glossy: the dark case shows through",
    mount="stuck into a round seat",
    refs=[("B_BOTTOM", "all four"), ("B_RIGHT", "height"), ("USED_FEET", "shape"), ("USED_BOTTOM", "places")],
    build=["A low dome of clear rubber (alpha about 0.4); it stands square to the desk."],
    unknown=["maker and type"],
)
P.part(
    "case_screw",
    "Case screw, underside",
    "screw",
    dict(dia=photo(5.0, "B_BOTTOM", "head", 0.3), h=est(2.0, "pan head of that width", 0.5)),
    look=dict(type="screw"),
    dims=dict(
        pocket_dia=photo(7.2, "B_BOTTOM", "round pocket in the case", 0.3),
        cross_w=est(2.8, "cross recess for a head of 5 mm", 0.4),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_BOTTOM",
        tol=0.4,
        base="the floor of the pocket",
        solids=[
            dict(rz=[[2.5, 0], [2.5, 0.9], [2.2, 1.5], [1.5, 1.9], [0, 2.0]]),
            dict(box=[2.8, 0.7, 2], at=[0, 0, 0.8], cut=True),
            dict(box=[0.7, 2.8, 2], at=[0, 0, 0.8], cut=True),
        ],
    ),
    material="steel, nickel plated (est)",
    colour="#b9bbbd",
    finish="bright metal",
    refs=[("B_BOTTOM", "all four"), ("USED_BOTTOM", "another unit"), ("SC4_BELOW", "same screws on the sister units")],
    build=["Pan head with a cross recess, sunk into its pocket."],
    unknown=["thread and length"],
)
P.part(
    "rear_screw",
    "Screw of the rear plate",
    "screw",
    dict(dia=photo(5.4, "B_REAR", "head", 0.2), h=photo(2.4, "B_REAR", "head stands 2.68 out of the plate in the fit", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(3.0, "B_REAR", "cross recess", 0.2)),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_REAR",
        tol=0.3,
        base="the plate",
        solids=[
            dict(rz=[[2.7, 0], [2.7, 0.9], [2.45, 1.5], [1.9, 2.05], [1.2, 2.35], [0, 2.4]]),
            dict(box=[3.0, 0.8, 2], at=[0, 0, 0.9], cut=True),
            dict(box=[0.8, 3.0, 2], at=[0, 0, 0.9], cut=True),
        ],
    ),
    standard="screw_pan_phillips_iso7045",
    material="steel, black",
    colour="#2a2826",
    finish="black, glossy",
    detail=[
        "The review unit has a pan head with a cross recess, the used unit of 2 other photos a socket head: the maker changed them."
    ],
    refs=[("B_REAR", "both"), ("B_CORNER_R", "how far they stand out"), ("USED_REAR", "other screws on another unit")],
    build=["M3 pan head (est from the head), cross recess."],
    unknown=["length"],
)
P.part(
    "minijack",
    "3.5 mm jack socket (MIDI)",
    "socket",
    dict(dia=photo(4.7, "B_REAR", "ring that shows in the hole", 0.2), protrude=est(0.0, "ends level with the plate", 0.4)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(bore_dia=photo(3.65, "B_REAR", tol=0.12), plate_hole_dia=photo(5.1, "B_REAR", tol=0.15)),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_REAR",
        tol=0.2,
        base="10 mm behind the outside of the plate",
        solids=[dict(cyl=[4.7, 10]), dict(cyl=[3.65, 9.5], at=[0, 0, 0.6], cut=True)],
    ),
    standard="jack_3_5_plain_samesky_sj1_353",
    material="black plastic (est)",
    colour="#1a1a1b",
    finish="glossy ring, black bore",
    detail=["Midi out lies on the left (on the right when you look at the rear), Midi in on the right."],
    refs=[("B_REAR", "both"), ("B_CORNER_L", "with a plug in it"), ("USED_REAR", "another unit")],
    build=["Ring in the hole of the plate with a deep black bore."],
    unknown=["maker and type of the socket"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(11.0, "B_REAR", "turned by 90 degrees: the short side lies across", 0.12),
        hgt=photo(12.1, "B_REAR", tol=0.12),
        protrude=photo(-0.13, "B_REAR", "ends just behind the outside of the plate", 0.15),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_long=est(8.45, "shared part usb_b_receptacle", 0.1),
        opening_short=est(7.78, "shared part usb_b_receptacle", 0.1),
        tongue=photo(3.2, "B_REAR", "width of the white tongue", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_REAR",
        tol=0.2,
        base="16 mm behind its open end",
        solids=[
            dict(box=[11.0, 12.1, 16], r=0.5, metal=True, colour="#c9cbcd"),
            dict(
                xy=r3([[-3.89, -4.225], [3.89, -4.225], [3.89, 4.225], [-2.26, 4.225], [-3.89, 2.6]]),
                h=9.5,
                at=[0, 0, 7],
                cut=True,
            ),
            dict(
                xy=r3([[-3.88, -4.215], [3.88, -4.215], [3.88, 4.215], [-2.26, 4.215], [-3.88, 2.6]]),
                h=1.0,
                at=[0, 0, 7],
                colour="#e9e7df",
            ),
            dict(box=[3.18, 5.6, 8.5], r=0.2, at=[0, 0.4, 7.0], colour="#f0eee6"),
        ],
    ),
    standard="usb_b_receptacle",
    material="nickel plated steel shell, white insert",
    colour="#c9cbcd",
    finish="bright metal, white plastic inside",
    refs=[("B_REAR", "socket"), ("USED_REAR", "socket of another unit"), ("B_CORNER_R", "with its angled plug")],
    build=[
        "Take the shared USB B socket and turn it by 90 degrees; the chamfered corners of the opening lie on the left as you look at the rear."
    ],
)
P.part(
    "bottom_label",
    "Paper label on the underside",
    "label",
    dict(w=photo(65.4, "B_BOTTOM", tol=0.4), d=photo(90.3, "B_BOTTOM", tol=0.4), h=est(0.1, "paper sticker", 0.05)),
    look=dict(type="label"),
    dims=dict(corner_r=photo(1.5, "B_BOTTOM", tol=0.7)),
    material="white paper or film, black print",
    colour="#e6e7e8",
    finish="matt",
    printed="black",
    detail=[
        "From top to bottom: 'Setup / Edit / Name / Learn functions:' (underlined); 'hold blue FUNC key and press one of the following encoders:'; 'encoder 4 to start setup mode', 8 edit, 12 name, 16 learn; "
        "'MIDI Routings in setup mode:' with the lines no, UM, MM, MU, MUUM, MMMU; two framed boxes with hardware and software version and with the serial number (differs from unit to unit); the FCC part 15 text; "
        "'For home or studio use'; CE and crossed-out bin; 'Made in Germany by Faderfox'; maker's name and address, two lines.",
    ],
    refs=[("B_BOTTOM", "whole label"), ("USED_BOTTOM", "label of another unit")],
    build=["A flat sheet; its small print can be a picture or lines of text."],
    unknown=["exact places of its lines"],
)

# ---- 5. PIECES: controls ----------------------------------------------------------------------------------------------------------
HK, RT_, RB_ = 16.065, 6.036, 6.301
fl = [30.0 * k for k in range(12)]
P.part(
    "encoder_knob",
    "Encoder knob",
    "encoder",
    dict(
        dia=photo(2 * RB_, "ANGLE", "at the panel; 12.07 at the top", 0.1),
        h=photo(HK, "B_RIGHT", "above the panel", 0.08),
        top_dia=photo(2 * RT_, "ANGLE", "over the ribs", 0.08),
    ),
    look=dict(type="encoder", style="fluted", cap_color=KNOB, body_color=KNOB),
    dims=dict(
        flutes=12,
        flute_depth=photo(0.4, "B_KNOBS", tol=0.15),
        flute_w=photo(1.6, "B_KNOBS", tol=0.3),
        flutes_end_above_panel=photo(2.5, "B_KNOBS", "with a round end; smooth ring below", 0.5),
        opening_dia=photo(13.6, "B_KNOBS", "hole in the plate", 0.4),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="ANGLE+B_KNOBS+B_RIGHT",
        tol=0.12,
        base="2 mm below the panel",
        solids=[
            dict(rz=r3([[0.01, -2], [RB_ + 0.03, -2], [RB_, 0], [RT_ + 0.02, HK - 0.3], [RT_ - 0.25, HK], [0.01, HK]])),
        ]
        + [
            dict(
                path=r3(
                    [
                        [(6.17 + 0.42) * math.cos(math.radians(t + 15)), (6.17 + 0.42) * math.sin(math.radians(t + 15)), 3.3],
                        [(6.17 + 0.29) * math.cos(math.radians(t + 15)), (6.17 + 0.29) * math.sin(math.radians(t + 15)), HK + 1],
                    ]
                ),
                dia=1.6,
                cut=True,
            )
            for t in fl
        ],
    ),
    material="plastic, black (est)",
    colour=KNOB,
    finish="top flat, matt and grainy; ribs and flutes smooth and glossy",
    detail=[
        "12 flutes with round lower ends; no pointer and no mark: the encoder is endless.",
        "The knob goes down into a round hole of the panel; a thin dark gap shows round it.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, endless=True, press_mm=est(0.5, "push switch of the encoder", 0.3)),
    mount="pushed onto the shaft of the encoder",
    refs=[("B_KNOBS", "shape of the flutes"), ("ANGLE", "all 16"), ("B_RIGHT", "height"), ("TOP", "ribs from above")],
    build=[
        "Turn the cone, cut 12 flutes with round ends, round the upper edge by 0.25 mm.",
        "Matt top, glossy side: two materials.",
    ],
    unknown=["shaft"],
)


def key(id, name, colour, words):
    P.part(
        id,
        name,
        "button",
        dict(dia=photo(9.0, "TOP", "all seven 9.00 to 9.12", 0.08), h=photo(1.57, "B_RIGHT", "above the panel", 0.12)),
        look=dict(type="button", style="round", cap_color=colour),
        dims=dict(opening_dia=photo(9.5, "B_KNOBS", "hole in the plate", 0.25), top_bevel=photo(0.2, "B_KNOBS", tol=0.1)),
        profile=dict(
            kind="revolve",
            rz=r3([[0.01, -2.0], [4.5, -2.0], [4.5, 1.37], [4.3, 1.57], [0.01, 1.57]]),
            c="photo",
            src="B_RIGHT+TOP",
            tol=0.12,
            base="2 mm below the panel",
        ),
        material="plastic, dyed through (est)",
        colour=colour,
        finish="matt, fine grain, flat top",
        detail=[words],
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "small push switch", 0.3)),
        refs=[
            ("B_KNOBS", "shape and colour"),
            ("TOP", "place and width"),
            ("USED_TOP", "colour in daylight"),
            ("ANGLE", "height"),
        ],
        build=["Flat disc with a small bevel, no print on it."],
        unknown=["switch under it"],
    )


key("key_grey", "Function key, grey", GREY, "Setup and Group.")
key("key_green", "Function key, green", GREEN, "Name, Bar and Num.")
key("key_red", "Function key, red", RED, "Shift.")
key("key_blue", "Function key, blue", BLUE, "Func.")


def led(id, name, off, lit):
    P.part(
        id,
        name,
        "led",
        dict(dia=photo(3.0, "TOP", tol=0.2), h=photo(1.1, "ANGLE", "round top above the panel", 0.25)),
        look=dict(type="led", color=lit),
        dims=dict(opening_dia=photo(3.1, "TOP", tol=0.2)),
        profile=dict(
            kind="revolve",
            rz=r3(
                [[0.01, -1.0], [1.5, -1.0], [1.5, 0.0]]
                + [[1.5 * math.cos(math.radians(a)), 1.1 * math.sin(math.radians(a))] for a in range(15, 90, 15)]
                + [[0.01, 1.1]]
            ),
            c="photo",
            src="TOP+ANGLE",
            tol=0.25,
            base="1 mm below the panel",
        ),
        material="LED, 3 mm, tinted lens",
        colour=off,
        finish="clear and glossy when off",
        light=dict(colour=lit, where="the whole dome"),
        refs=[("TOP", "place and width"), ("B_SETUP", "one of them lit"), ("USED_TOP", "off, in daylight")],
        build=["A 3 mm LED that looks out of the plate with its dome."],
    )


led("led_red", "LED, red", "#7d1415", "#ff2a1c")
led("led_green", "LED, green", "#2f5a33", "#8dff1e")
YEL = "#ffd31a"
rows = ["V01 V02 V03 V04 ", "V05 V06 V07 V08 ", "V09 V10 V11 V12 ", "V13 V14 V15 V16 "]
DEEP = 1.5
P.part(
    "display",
    "OLED character display, 4 x 20",
    "display",
    dict(
        w=photo(49.4, "TOP", "window in the plate", 0.15),
        d=photo(19.8, "TOP", "window in the plate, along the panel", 0.15),
        h=est(0.1, "the glass itself is not seen from the side", 0.1),
    ),
    look=dict(type="display", style="oled", accent=YEL, screen_color="#0b0a08", text_color=YEL),
    dims=dict(
        opening_w=photo(49.4, "TOP", tol=0.15),
        opening_d=photo(19.8, "TOP", tol=0.15),
        corner_r=photo(0.5, "TOP", tol=0.2),
        glass_below_panel=est(DEEP, "the glass lies under the plate", 0.8),
        char_pitch_x=photo(2.37, "TOP", tol=0.02),
        char_pitch_y=photo(4.236, "TOP", tol=0.03),
        char_w=photo(2.19, "TOP", "5 dots", 0.05),
        char_h=photo(3.92, "TOP", "7 dots", 0.08),
        rows=4,
        columns=20,
    ),
    material="glass, black behind it",
    colour="#0b0a08",
    finish="glossy glass, a little darker field round the characters",
    light=dict(colour=YEL, where="characters of 5 x 7 dots on black"),
    detail=["In normal use it shows 16 names or values in four rows of four, in the order of the 16 knobs."],
    refs=[("TOP", "lit, values"), ("B_SETUP", "lit, setup page"), ("B_BARS", "lit, bars"), ("USED_TOP", "off")],
    build=["A black glass under the window with 4 x 20 characters of yellow light."],
    unknown=["maker and type of the display", "exact depth of the glass below the panel"],
)
# loose pieces in the box
P.part(
    "usb_cable",
    "USB cable, type A to angled type B",
    "cable",
    dict(dia=est(4.0, "usual USB cable", 0.7), h=est(1500, "length is not written anywhere", 700)),
    look=dict(type="other"),
    profile=dict(kind="path", path=[[0, 0, 0], [0, 0, 60]], dia=4.0, c="est", src="USED_CABLES", tol=1),
    material="PVC",
    colour="#161616",
    finish="black, satin",
    detail=["The B plug is angled, so that the cable leaves downward through the notch of the leg."],
    refs=[("B_CORNER_R", "its plug in the socket"), ("USED_CABLES", "whole cable"), ("MAN2", "supplied")],
    build=["Only needed for a picture of the box."],
    unknown=["length"],
)
P.part(
    "midi_adapter",
    "MIDI adapter cable, angled 3.5 mm plug to 5-pin DIN socket",
    "cable",
    dict(dia=est(3.5, "thin round cable", 0.7), h=est(200, "short adapter; length is not written anywhere", 100)),
    look=dict(type="other"),
    profile=dict(kind="path", path=[[0, 0, 0], [0, 0, 60]], dia=3.5, c="est", src="SC4_DIN", tol=1),
    material="PVC",
    colour="#151515",
    finish="black, satin",
    refs=[("SC4_DIN", "whole adapter"), ("B_CORNER_L", "plugged in"), ("MAN2", "supplied, TRS type B")],
    build=["Only needed for a picture of the box."],
    unknown=["length"],
)

# ---- 6. PLACES --------------------------------------------------------------------------------------------------------------------
P.place(
    "case_bottom",
    "case_bottom",
    photo(px(XC), "B_BOTTOM", tol=0.1),
    photo(py(U0), "B_RIGHT", tol=0.2),
    photo(pz(U0), "B_RIGHT", tol=0.25),
    axis=UP,
    note="own zero = the top face at that place; the piece hangs below it",
)
P.place(
    "case_top",
    "case_top",
    photo(px(XC), "TOP", tol=0.1),
    photo(py(U0), "B_RIGHT", tol=0.2),
    photo(pz(U0), "B_RIGHT", tol=0.25),
    axis=UP,
    parent="case_bottom",
    note="own zero = the top face at that place; the piece hangs below it",
)
um = (UN + UR) / 2
P.place(
    "joint_lip",
    "joint_lip",
    photo(px(XC), "TOP", tol=0.2),
    photo(py(um, JT - 1.1), "B_RIGHT", tol=0.3),
    photo(pz(um, JT - 1.1), "B_RIGHT", tol=0.3),
    axis=UP,
    parent="case_bottom",
)
P.place(
    "panel_plate",
    "panel_plate",
    photo(px(XPL), "TOP", tol=0.1),
    photo(py(UPL), "TOP", tol=0.1),
    photo(pz(UPL, -PLATE_T), "B_RIGHT", tol=0.3),
    parent="case_top",
)
P.place(
    "rear_plate",
    "rear_plate",
    photo(px(XRP), "B_REAR", tol=0.1),
    photo(py(UPLATE + RT, NPLATE), "B_CORNER_R", tol=0.25),
    photo(pz(UPLATE + RT, NPLATE), "B_REAR", tol=0.2),
    axis=OUT,
    parent="case_bottom",
)
for n, X, U, N in (
    ("rear_left", -2.21, -50.0, -54.85),
    ("rear_right", 80.45, -50.0, -54.85),
    ("front_left", -3.80, 101.67, -25.15),
    ("front_right", 82.6, 101.67, -25.15),
):
    P.place("foot", f"foot.{n}", photo(px(X), "B_BOTTOM", tol=0.4), photo(py(U, N), "B_BOTTOM", tol=0.6), 0, parent="case_bottom")
for n, X, U in (("rear_right", 85.5, -36.2), ("rear_left", -6.9, -36.2), ("front_right", 85.5, 65.5), ("front_left", -6.9, 65.5)):
    P.place(
        "case_screw",
        f"case_screw.{n}",
        photo(px(X), "B_BOTTOM", tol=0.4),
        photo(py(U, NB + 2.0), "B_BOTTOM", tol=0.5),
        photo(pz(U, NB + 2.0), "B_BOTTOM", tol=0.6),
        axis=DOWN,
        parent="case_bottom",
    )
for n, X in (("left", 15.366), ("right", 62.916)):
    P.place(
        "rear_screw",
        f"rear_screw.{n}",
        photo(px(X), "B_REAR", tol=0.1),
        photo(py(UPLATE, -25.208), "B_CORNER_R", tol=0.25),
        photo(pz(UPLATE, -25.208), "B_REAR", tol=0.15),
        axis=OUT,
        parent="rear_plate",
    )
P.place(
    "bottom_label",
    "bottom_label",
    photo(px((7.3 + 72.65) / 2), "B_BOTTOM", tol=0.4),
    photo(py((-31.3 + 59.0) / 2, NB + 0.3), "B_BOTTOM", tol=0.5),
    photo(pz((-31.3 + 59.0) / 2, NB + 0.3), "B_BOTTOM", tol=0.4),
    axis=DOWN,
    parent="case_bottom",
)
for q, y in (("usb_cable", 260), ("midi_adapter", 290)):
    P.place(q, q, est(40, "loose piece from the box", 1), est(y, "loose piece from the box", 1), 0, shown=False)

NAMES = "ABC DEF GHI JKL MNO PQR STU VWX".split() + ["YZ0", "123", "456", "789"]
turn = [28.19, 29.94, 11.32, 1.6, 21.0, 14.68, 22.9, 28.38, 3.31, 17.82, 18.76, 27.02, 18.76, 7.79, 12.48, 20.18]
for k in range(16):
    j, i = divmod(k, 4)
    P.put(
        "encoder_knob",
        f"encoder.{k + 1}",
        at(26.0 * i, 27.5 * j, "TOP", "26.0 x 27.5 mm grid, fitted to 0.03", 0.06),
        "encoders",
        f"Push encoder {k + 1}",
        label=str(k + 1),
        rot_deg=turn[k],
        manual_ref="encoders 1-16",
    )
KEYS = dict(
    setup=("key_grey", -2.481, -44.146, "Setup"),
    group=("key_grey", -2.569, -22.175, "Group"),
    name=("key_green", 23.940, -50.291, "Name"),
    bar=("key_green", 38.947, -50.342, "Bar"),
    num=("key_green", 53.946, -50.341, "Num"),
    shift=("key_red", 80.325, -44.275, "Shift"),
    func=("key_blue", 80.386, -22.317, "Func"),
)
for k, (part, X, U, word) in KEYS.items():
    P.put(
        part,
        f"key.{k}",
        at(X, U, "TOP", "circle fitted in both maker photos", 0.08),
        "function keys",
        f"{word} key",
        label=word,
        manual_ref=f"{word.upper()} key",
    )
LEDS = dict(
    setup=("led_red", 1.30, -51.98),
    group=("led_red", 1.26, -30.04),
    name=("led_green", 20.19, -58.08),
    bar=("led_green", 35.28, -58.12),
    num=("led_green", 50.32, -58.10),
)
for k, (part, X, U) in LEDS.items():
    P.put(part, f"led.{k}", at(X, U, "TOP", "circle", 0.12), "function keys", f"{k.capitalize()} LED", h=1.1)
P.put(
    "display",
    "display",
    at((14.44 + 63.82) / 2, (-39.5 - 19.74) / 2, "TOP", "middle of the window", 0.1),
    "display",
    "OLED display, 4 rows of 20 characters",
    z_base=float(H) - DEEP,
    base_z=-DEEP,
    rows=rows,
    manual_ref="display",
)
tilt = dict(face="rear", tilt_deg=-LEAN)
P.put(
    "minijack",
    "rear.midi_out",
    rear(12.644, -10.35),
    "rear",
    "MIDI out, 3.5 mm jack",
    face_y=py(UPLATE + 10, -10.35),
    note="the words Midi out are printed on the panel above it",
    **tilt,
)
P.put(
    "minijack",
    "rear.midi_in",
    rear(65.681, -10.35),
    "rear",
    "MIDI in, 3.5 mm jack",
    face_y=py(UPLATE + 10, -10.35),
    note="the words Midi in are printed on the panel above it",
    **tilt,
)
P.put("usb_b", "rear.usb", rear(38.861, -28.874), "rear", "USB type B", face_y=py(UPLATE + 16.13, -28.874), **tilt)

# ---- 7. PRINTING ------------------------------------------------------------------------------------------------------------------
LINE = 0.62


def path(points, line, src="TOP", **kw):
    P.print(
        "printed_path",
        rect(min(p[0] for p in points), min(p[1] for p in points), max(p[0] for p in points), max(p[1] for p in points)),
        src,
        points=[[round(px(a), 3), round(py(b), 3)] for a, b in points],
        line_mm=line,
        color=WHITE,
        **kw,
    )


def rounded_path(corners, r, closed=True, n=6):
    """corner points with their radius -> a line with round corners"""
    out, m = [], len(corners)
    for k, (x, y) in enumerate(corners):
        if not closed and k in (0, m - 1):
            out.append([x, y])
            continue
        a, c = corners[k - 1], corners[(k + 1) % m]
        rr = r[k] if isinstance(r, (list, tuple)) else r
        u = [a[0] - x, a[1] - y]
        v = [c[0] - x, c[1] - y]
        lu, lv = math.hypot(*u), math.hypot(*v)
        p, q = [x + u[0] / lu * rr, y + u[1] / lu * rr], [x + v[0] / lv * rr, y + v[1] / lv * rr]
        if rr < 0.05:
            out.append([x, y])
            continue
        o = [p[0] + v[0] / lv * rr, p[1] + v[1] / lv * rr]
        a0, a1 = math.atan2(p[1] - o[1], p[0] - o[0]), math.atan2(q[1] - o[1], q[0] - o[0])
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [[o[0] + rr * math.cos(a0 + d * i / n), o[1] + rr * math.sin(a0 + d * i / n)] for i in range(n + 1)]
    return out + ([out[0]] if closed else [])


# upper frame with its two tabs, lower frame
h_ = LINE / 2
x0, x1, u0, u1 = -9.35 + h_, 87.40 - h_, -60.85 + h_, -9.70 - h_
tab = lambda a, b: [(a, u0, 0.25), (a, -57.7 - h_, 1.2), (b, -57.7 - h_, 1.2), (b, u0, 0.25)]
F1 = [(x0, u0, 1.0)] + tab(7.75 + h_, 18.35 - h_) + tab(59.75 + h_, 70.35 - h_) + [(x1, u0, 1.0), (x1, u1, 1.0), (x0, u1, 1.0)]
path(
    rounded_path([q[:2] for q in F1], [q[2] for q in F1]),
    LINE,
    title="upper frame with the tabs for the words Midi out and Midi in",
)
y0, y1 = -9.35 + h_, 94.4 - h_
path(rounded_path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 1.0), LINE, title="lower frame round the 16 encoders")
for X, a, e in ((12.97, -8.25, 93.15), (39.02, -2.65, 93.2), (65.02, -8.2, 93.25)):
    P.print(
        "printed_line",
        rect(X - 0.225, a, X + 0.225, e),
        "TOP",
        points=[[px(X), py(a)], [px(X), py(e)]],
        line_mm=0.45,
        color=WHITE,
        title="line between two columns",
    )
# frame of the display with four arrows on its right side
fx0, fx1, fu0, fu1, ar = 12.83, 65.30, -41.10, -18.05, 0.8
right = [(fx1, fu0)]
for ua in (-36.3, -32.1, -27.84, -23.57):
    right += [(fx1, ua - ar), (fx1 + 0.8, ua), (fx1, ua + ar)]
pts = [(fx0, fu0)] + right + [(fx1, fu1), (fx0, fu1)]
path(
    rounded_path(pts, [1.2, 1.2] + [0.0] * 12 + [1.2, 1.2]),
    0.42,
    title="frame of the display, with four small arrows toward Setup, Edit, Name, Learn",
)
text("Midi out", 9.15, -60.8, 17.4, -58.85, 1.95)
text("Midi in", 61.65, -60.85, 68.3, -58.85, 1.95)
text("Name", 22.65, -59.35, 30.55, -56.9, 2.4, on=None)
text("Bar", 37.65, -59.35, 42.35, -56.9, 2.4)
text("Num", 52.65, -59.35, 58.65, -56.9, 2.4)
text("Setup", -8.35, -53.5, -0.8, -51.05, 2.4)
text("Group", -8.4, -31.55, -0.8, -29.15, 2.4)
text("Shift", 77.35, -52.3, 83.7, -49.9, 2.4)
text("Func", 77.6, -16.3, 83.75, -13.85, 2.4)
for w, a, b_, c_, d_ in (
    ("Setup", 66.9, -37.3, 72.65, -35.4),
    ("Edit", 66.85, -33.05, 70.85, -31.1),
    ("Name", 66.85, -28.8, 72.9, -26.85),
    ("Learn", 66.85, -24.55, 72.5, -22.6),
):
    text(w, a, b_, c_, d_, 1.9)
text("Monitor", 79.4, -37.1, 81.25, -29.4, 1.85, turn_deg=-90)
P.print(
    "printed_lines",
    rect(80.45, -38.8, 80.69, -27.4),
    "TOP",
    points=[[px(80.57), py(-38.8), px(80.57), py(-37.2)], [px(80.57), py(-29.05), px(80.57), py(-27.4)]],
    line_mm=0.25,
    color=WHITE,
    title="two strokes that tie Monitor to the Shift and Func keys",
)
CAPS = [
    ("ABC", -3.0, 2.7), ("DEF", 23.6, 28.65), ("GHI", 49.3, 53.7), ("JKL", 75.85, 80.65),
    ("MNO", -3.05, 3.0), ("PQR", 23.35, 28.85), ("STU", 49.3, 54.75), ("VWX", 75.3, 81.35),
    ("YZ0", -2.8, 2.85), ("123", 23.6, 28.55), ("456", 49.3, 54.45), ("789", 75.55, 80.8),
]  # fmt: skip
for k, (w, a, e) in enumerate(CAPS):
    u = 8.8 + 27.5 * (k // 4)
    text(w, a, u, e, u + 2.4, 2.4, **(dict(note="the zero has a slash through it") if w == "YZ0" else {}))
text("A\u2013a", 75.1, 91.05, 80.95, 93.4, 2.35)
text("\u2423./\u2013", -3.3, 91.0, 3.3, 93.4, 2.4)
for w, a, e in (("arrow left", 23.25, 28.8), ("arrow right", 49.25, 54.75)):
    m, s_ = 92.25, 1 if "right" in w else -1
    tip, tail = (e, a) if s_ > 0 else (a, e)
    P.print(
        "printed_lines",
        rect(a, 91.2, e, 93.3),
        "TOP",
        points=[
            [px(tail), py(m), px(tip - s_ * 0.2), py(m)],
            [px(tip - s_ * 1.2), py(m - 0.95), px(tip - s_ * 0.2), py(m)],
            [px(tip - s_ * 1.2), py(m + 0.95), px(tip - s_ * 0.2), py(m)],
        ],
        line_mm=0.33,
        color=WHITE,
        title=w,
    )
text("EC4", -9.15, 94.6, -1.85, 97.85, 3.25)
for k in range(16):
    j, i = divmod(k, 4)
    X, U = 26.0 * i, 27.5 * j
    P.print(
        "printed_arc",
        rect(X - 8.22, U - 8.22, X + 8.22, U + 8.22),
        "TOP",
        centre=[px(X), py(U)],
        r_outer=8.22,
        arcs=[dict(a0=0, a1=360, w0=0.5, w1=0.5)],
        color=WHITE,
        title=f"ring round encoder {k + 1}",
    )
    cx, cu = X + 6.519, U + 8.258
    P.print(
        "printed_arc",
        rect(cx - 1.9, cu - 1.9, cx + 1.9, cu + 1.9),
        "TOP",
        centre=[px(cx), py(cu)],
        r_outer=1.9,
        arcs=[dict(a0=0, a1=360, w0=0.35, w1=0.35)],
        color=WHITE,
        title=f"ring round the number {k + 1}",
    )
    wd = 0.62 if k < 9 else 1.25
    text(str(k + 1), cx - wd, cu - 0.93, cx + wd, cu + 0.93, 1.85)
P.brand(rect(73.0, 94.7, 87.3, 97.8), "TOP", "maker's name")
P.brand(rect(33.7, -14.6, 44.4, -2.85), "TOP", "maker's sign, a round picture between the two frames, white")

# ---- 8. PROOF AND WORDS -----------------------------------------------------------------------------------------------------------
for k, s_ in CAMERAS if "CAMERAS" in globals() else ():
    P.camera_file(k, s_)
P.gaps = [
    "Inside: no picture of the opened unit was found (maker's site, five manuals, two reviews, used units), so boards, ribs, posts and the wall thickness are not known; the walls are estimates.",
    "Length of both cables: not written in the manual or on any page.",
]
P.brief = dict(
    summary="A small black wedge of plastic, 105 x 170 mm, on a rounded rear leg, with a black brushed metal panel: 16 tall fluted knobs in four rows, seven flat round keys in grey, green, red and blue, and a yellow OLED text display.",
    start_from="The Faderfox PC4 has the same case, plates, feet, screws and sockets.",
    new_shapes=[
        "Wedge case with a rolled front edge and a round rear leg, two halves with a joint groove.",
        "Fluted cylinder knob without pointer.",
    ],
)
P.play = [
    "Turn an encoder: the value of its field on the display changes. Push it: the push function of the preset.",
    "SETUP or GROUP: the display shows 16 names; push one of the 16 encoders to choose. Their red LED is lit meanwhile.",
    "NAME, BAR, NUM: what the display shows for the 16 encoders (names, bars, numbers); the green LED beside the key is lit.",
    "SHIFT held: fine turning. SHIFT with FUNC: monitor. FUNC held with encoder 4, 8, 12, 16: setup, edit, name, learn.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
