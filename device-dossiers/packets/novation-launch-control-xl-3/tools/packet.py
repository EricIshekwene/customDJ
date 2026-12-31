"""Novation Launch Control XL 3 packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (from the packet folder)
It needs the private raw folder /home/user/raw/novation-launch-control-xl-3/ (see fetch.py).

How the numbers were read: one common fit of the maker's eight renders (edges found to better than 0.1 px) gives one 3D layout; the
fader scale (8 steps of 7.5 mm, 60 mm in all) sets its size. Ten real photos were then solved on the printed marks and laid over it.
Readings were taken square to the sloping printed face: x from the left, y from the rear edge along the face, h up from the face.
The helpers below turn them into the frame of the packet (y in plan, z above the desk)."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "novation-launch-control-xl-3"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. SOURCES ------------------------------------------------------------------------------------------------------------------
S = P.source
R_ = dict(tag="photo", tol=0.1)
S("TOP", "LCXL-MK3-Top-Down-2400-2400_v2__42106.1746698280.png", title="Maker render, straight above", **R_)
S("FRONT", "LCXL-MK3-Straight-Front-2400-2400__88774.1745944582.png", title="Maker render, straight front", **R_)
S("REAR", "LCXL-MK3-Straight-Back-2400-2400__29022.1745944582.png", title="Maker render, straight rear", **R_)
S("BOTTOM", "LCXL-MK3-Straight-Bottom-2400-2400__96719.1745944582.png", title="Maker render, straight below", **R_)
S("FT", "LCXL-MK3-Front-Top-2400-2400__97708.1745944582.png", title="Maker render, front and top", **R_)
S("LT", "LCXL-MK3-Left-Top-2400-2400__07652.1745944582.png", title="Maker render, from the left and above", **R_)
S("RT", "LCXL-MK3-Right-Top-2400-2400__55419.1745944582.png", title="Maker render, from the right and above", **R_)
S("BT", "LCXL-MK3-Back-Top-2400-2400__42120.1745944582.png", title="Maker render, rear and top", **R_)
G2, G1 = "manual/launch_control_xl_3-pdf-en.pdf", "manual/launch_control_xl_3_user_guide_v1_en.pdf"
S("END_L", "photo/reverb_95aada22-9520-44a1-b5f1-0edf4d6eea4c.jpg", title="Maker render, straight left end", **R_)
S("END_R", "photo/reverb_56773292-217c-4fdc-b811-b294ff2c007b.jpg", title="Maker render, straight right end", **R_)
S(
    "CORNER",
    "photo/bigcommerce_lcxl-marketing-05-sqr-built-pdp.webp",
    title="Maker render, rear right corner very close",
    tag="photo",
    tol=0.2,
)
S("GUIDE9", G2, page=9, title="User guide v2.0 p.9: what the controls are")
S("GUIDE14", G2, page=14, title="User guide v2.0 p.14: the two key rows with lit words")
S("GUIDE16", G2, page=16, title="User guide v2.0 p.16: endless encoders with RGB lamps")
S("GUIDE17", G2, page=17, title="User guide v2.0 p.17: faders and key rows from above")
S("GUIDE26", G2, page=26, title="User guide v2.0 p.26: rear and top, very large picture", **R_)
S("SPEC", G2, page=86, title="User guide v2.0 p.86: specifications")
S("SIZE", G2, page=87, title="User guide v2.0 p.87: weight, dimensions, spare parts")
S("GUIDE8", G1, page=8, title="User guide v1.0 p.8: top panel with numbers")
S("GUIDE76", G1, page=76, title="User guide v1.0 p.76: spare parts list")
Q_ = dict(tag="photo", tol=0.2)
S("T_TOP", "photo/thomann_20039360.jpg", title="Thomann photo, straight above, lit", **Q_)
S("T_OFF", "photo/thomann_20039369.jpg", title="Thomann photo, unit off, with its cable", **Q_)
S("T_LEFT", "photo/thomann_20039375.jpg", title="Thomann photo, screen and left keys", **Q_)
S("T_KNOBS", "photo/thomann_20039384.jpg", title="Thomann photo, the 24 encoders", **Q_)
S("T_CAPS", "photo/thomann_20039374.jpg", title="Thomann photo, fader caps and key rows", **Q_)
S("T_REAR", "photo/thomann_20039354.jpg", title="Thomann photo, straight rear", **Q_)
S("T_BOT", "photo/thomann_20039359.jpg", title="Thomann photo, straight below", **Q_)
S("T_LOWL", "photo/thomann_20039389.jpg", title="Thomann photo, low, left end and front", **Q_)
S("T_LOWR", "photo/thomann_20039390.jpg", title="Thomann photo, low, right end and front", **Q_)
S("T_CORNER", "photo/thomann_20039399.jpg", title="Thomann photo, low, rear corner with the sockets", **Q_)
S("T_FL", "photo/thomann_20039404.jpg", title="Thomann photo, from the front left", **Q_)
S("T_FR", "photo/thomann_20039409.jpg", title="Thomann photo, from the front right", **Q_)
S("T_BACK", "photo/thomann_20039419.jpg", title="Thomann photo, from behind and above", **Q_)
S("BONEDO", "photo/bonedo_Novation_LaunchControlXL_Test.jpg", title="bonedo review photo, 6691 px, whole unit", **Q_)
S("B_SCREEN", "photo/bonedo_Novation_LaunchControlXL_XX_display-1024x614.jpg", title="bonedo review photo, screen", **Q_)
mr = "MusicRadar review photo, "
S("M_KEYS", "photo/futurecdn_3sLuwTGEWxdujGRBTRiLjM.jpg", title=mr + "the two key rows", **Q_)
S("M_CAPS", "photo/futurecdn_6VPUxynqvyrHBzEDT96CYA.jpg", title=mr + "fader caps, slots, scale", **Q_)
S("M_SHIFT", "photo/futurecdn_ktUU58BhZtnsgqWHf7cJjM.jpg", title=mr + "Shift/Mode key, end of a slot", **Q_)
S("M_REC", "photo/futurecdn_VJFyKbgaBPUL4vFY2wk6ZA.jpg", title=mr + "Record/Play and Shift/Mode keys", **Q_)
S("M_LEFT", "photo/futurecdn_Mf2iRSSkwhNNLBuamMpbkM.jpg", title=mr + "Solo/Arm, Mute/Select and the N key, unlit", **Q_)
S("M_SCREEN", "photo/futurecdn_T2XfMRvQcXbu7uLXeVeZZA.jpg", title=mr + "screen and page keys", **Q_)
S("M_KNOBS", "photo/futurecdn_ZFsTDRcg6CQ6pSqLbuFxYA.jpg", title=mr + "encoders with their side shape", **Q_)
S("M_REAR1", "photo/futurecdn_2sngjnaS6S6swfLh5PJUnM.jpg", title=mr + "rear corner with the corner mark, USB", **Q_)
S("M_REAR2", "photo/futurecdn_ZRs2kdVTJV36TYmtbZmVkM.jpg", title=mr + "sockets on the rear", **Q_)
S("DECKS", "photo/thomann_20488446.jpg", title="Decksaver cover on a real unit, left end almost straight on", **Q_)
S("STAND", "photo/thomann_21813315.jpg", title="Unit on a third-party stand, left end almost straight on", **Q_)
S(
    "OFF",
    "photo/analogcases_P61NLCX_Novation_Launch_Control_01.jpg",
    title="Case maker's photo, unit off, from above, even light",
    **Q_,
)
S(
    "OWNER",
    "photo/dh-cdn_62a1605535e67846e4ef6c32f67a282594248b9c.jpg",
    title="Owner's photo, 5112 px; the clear green knobs are not original and show the shafts",
    **Q_,
)
S(
    "MAG_FRONT",
    "photo/exactdn_527348197_767249839013559_1249702983293557416_n.jpg",
    title="Magnetic Magazine photo, low from the front",
    **Q_,
)
S(
    "MAG_LEFT",
    "photo/exactdn_527068278_1944495996370076_6048488504721237450_n.jpg",
    title="Magnetic Magazine photo, very low, front left corner",
    **Q_,
)
S(
    "MAG_REAR",
    "photo/exactdn_526590785_1427159141890757_3888785189908337633_n.jpg",
    title="Magnetic Magazine photo, very low, rear wall",
    **Q_,
)
SHOP = "https://www.thomann.de/be/novation_launch_control_xl_3.htm"

# ---- 2. FRAME --------------------------------------------------------------------------------------------------------------------
Z0, Z1, DP = 33.0, 16.45, 237.84  # top face above the desk at the rear and at the front edge, depth in plan
A = math.atan2(Z0 - Z1, DP)
CT, ST = math.cos(A), math.sin(A)
OX, OY = 0.324, 0.321  # the left and the rear edge in the readings
X = lambda x: x + OX
PY = lambda y, h=0.0: (y + OY) * CT + h * ST  # plan y
PZ = lambda y, h=0.0: Z0 - (y + OY) * ST + h * CT  # height above the desk
WALL = dict(L=0.0235, R=0.0251, B=0.0295, F=0.0385)  # how far each wall leans out, mm for each mm down (square to the face)
RY = lambda h: WALL["B"] * h * CT + h * ST  # rear wall: plan y and desk height at h (negative) below the face
RZ = lambda h: Z0 - WALL["B"] * h * ST + h * CT
BY = lambda y, z=1.0: PY(y, (z - Z0 + (y + OY) * ST) / CT)  # plan y of a point of the underside at z above the desk


def at(x, y, src="TOP", how=None, tol=0.1, tag=photo):
    return tag(X(x), src, how, tol), tag(PY(y), src, how, tol)


class Box:
    """the box round some letters, read along the face: x0, y0, x1, y1; cap = height of a capital"""

    def __init__(s, x0, y0, x1, y1, cap=2.0, src="TOP", rear=False):
        s.rect = [X(min(x0, x1)), RZ(min(y0, y1)), X(max(x0, x1)), RZ(max(y0, y1))] if rear else [X(x0), PY(y0), X(x1), PY(y1)]
        s.h, s.src = cap, src


r2 = lambda q: [[round(float(a), 3) for a in p] for p in q]

# ---- 3. BODY ---------------------------------------------------------------------------------------------------------------------
W = photo(249.29, "TOP", "left to right edge of the top face, where the wall planes meet it", 0.15)
D = photo(DP, "LT+RT+REAR", "rear to front edge of the top face in plan; 238.41 along the face", 0.2)
H = photo(Z0, "REAR+BT", "rear edge of the top face above the desk", 0.3)
FOOT = photo(1.0, "LT+RT+FRONT", "seam between the rubber ring and the case above the desk", 0.3)
CASE, PAD, SOFT, WHITE, LAMP_OFF = "#313132", "#161618", "#4a4642", "#e2e6e5", "#454a50"
P.slope([(0, photo(Z0, "REAR+BT", tol=0.3)), (DP, photo(Z1, "FRONT+LT", tol=0.3))], "LT+RT+REAR+FRONT")
P.identity = dict(
    brand="Novation",
    model="Launch Control XL 3",
    maker="Focusrite Audio Engineering Ltd. (Novation)",
    category="controller",
    decks=0,
    mixer_channels=8,
    year_released=pub(2025, "SIZE", "guide v1.0 and launch page 2025; the unit in the photo says 02/2025"),
    status="current",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(2.7, "TOP+LT", "corner seen from above; reads 2.4 to 3.0", 0.4),
    published=dict(
        width_mm=pub(250, "SIZE"),
        depth_mm=pub(239, "SIZE"),
        height_mm=pub(43, "SIZE", "including knob caps; this is the rear wall plus a knob, square to the top face"),
        weight_kg=pub(0.902, "SIZE"),
    ),
    measured=dict(
        top_face_length_along_slope_mm=photo(238.41, "TOP", tol=0.15),
        lean_deg=photo(3.98, "LT+RT+REAR", "33.0 at the rear edge, 16.45 at the front edge", 0.1),
        highest_point_above_desk_mm=photo(47.1, "REAR+BT", "top of the knobs of the rear row", 0.4),
        rear_wall_height_square_to_face_mm=photo(27.12, "REAR", tol=0.15),
        front_wall_height_square_to_face_mm=photo(12.42, "FRONT", tol=0.15),
        rim_width_rear_mm=photo(250.6, "REAR+BOTTOM", "over the lower edge of the walls", 0.15),
        rim_width_front_mm=photo(249.9, "FRONT", "over the lower edge of the walls", 0.15),
        rim_length_along_face_mm=photo(239.7, "LT+RT", "over the lower edges of the front and rear wall", 0.2),
        wall_lean_deg=dict(
            left=photo(1.35, "REAR+FRONT", "outward going down, against the square of the top face", 0.1),
            right=photo(1.44, "REAR+FRONT", tol=0.1),
            rear=photo(1.69, "LT+RT+BT", tol=0.15),
            front=photo(2.2, "LT+RT+FT", tol=0.2),
        ),
        rear_wall_line=[[0.0, 33.0], [-2.69, 5.95]],
        front_wall_line=[[237.84, 16.45], [237.46, 4.02]],
        wall_lines_note="[y, z] in plan and above the desk, from the edge of the top face to the lower edge of the wall",
        top_edge_fillet_r_mm=photo(0.55, "LT+RT+BT", tol=0.15),
    ),
    feet=dict(count=1, dia_mm=None, centres_mm=None, shape="one rubber frame, see part rubber_ring"),
    engine=dict(
        body_color=CASE,
        face_color=CASE,
        top_color=CASE,
        legend_color=WHITE,
        top_roughness=0.62,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="case",
        material="plastic, one colour (ABS or PC/ABS, est)",
        finish="fine matt texture, no gloss",
        color=CASE,
        src="BONEDO",
    ),
    dict(
        part="keys",
        material="silicone rubber, black, letters and bars let the light through",
        finish="matt, finer than the case",
        color=PAD,
        src="M_KEYS",
    ),
    dict(
        part="knobs and fader caps",
        material="plastic with a soft, dull skin (est)",
        finish="dead matt, warmer and lighter than the case",
        color=SOFT,
        src="BONEDO",
    ),
]
P.specs = dict(
    power="USB-C bus power, no power switch",
    weight_kg=pub(0.902, "SIZE"),
    encoders="24 endless encoders with RGB lamps",
    faders="8 faders, 60 mm throw",
    keys="16 assignable keys and 11 function keys",
    screen="128 x 64 OLED, one colour (size of the lit area: 0.96 inch type)",
    inside="flat cable, 40 ways, 0.5 mm pitch, 36 mm long (spare part CBLE002141)",
)
P.io = [
    dict(panel="rear", what="USB type C", count=1),
    dict(panel="rear", what="MIDI, 5-pin DIN: In, Out, Out 2 / Thru", count=3),
    dict(panel="rear", what="Kensington lock slot", count=1),
]
P.check("width over the lower rim", 250.6, 250, "SIZE", 0.5)
P.check("depth over the lower rim, along the top face", 239.7, 239, "SIZE", 0.5)
P.check("height with knob caps: rear wall plus knob, square to the top face", 27.12 + 15.78, 43, "SIZE", 0.5)
P.check("fader scale, first to last line (sets the scale of all readings)", 60.0, 60, "SPEC", 0.5)

# ---- 4. PIECES: case ---------------------------------------------------------------------------------------------------------------
hw, hd = float(W) / 2, float(D) / 2
ZC = 4.02  # lowest edge of the walls (front)
MID = [0, 0, Z0 - hd * math.tan(A) - ZC]  # middle of the top face in the axes of the upper case
UP, OUT = [0, ST, CT], [0, -CT, ST]  # square to the top face, and out of the rear wall
TW = 1.5  # thickness of the top wall
LEAN = 0.0265  # one mean lean for the four walls of the test model; the exact four are in the dims


def on_rear(x, h, inward=0.0):
    """a point of the rear wall in the axes of the upper case, moved inward along the direction of the sockets"""
    return [round(X(x) - hw, 3), round(RY(h) - hd + inward * CT, 3), round(RZ(h) - ZC - inward * ST, 3)]


DIN = dict(out2=82.15, out=61.785, inn=41.26)
RIM = [[-20 - hd, -60], [-20 - hd, 5.95 + 0.139 - ZC], [260 - hd, 3.839 - ZC], [260 - hd, -60]]
RX0, RX1, RY0, RY1 = 236.48, 248.963, 3.25, 15.5  # recess in the rear right corner
RD = 0.47  # its depth: the outline of the right wall steps in by 0.48 seen from above and by 0.46 seen from below
shell = [
    dict(
        inset=r2([[-LEAN * 31, -31], [-LEAN * 0.55, -0.55], [0.03, -0.3], [0.16, -0.16], [0.3, -0.03], [0.55, 0]]),
        w=float(W),
        d=238.41,
        r=2.7,
        at=MID,
        axis=UP,
    ),
    dict(pts=r2(RIM), d=300, turn=90, cut=True),
    dict(inset=r2([[2.3 - LEAN * 31, -31], [2.3, -0.9]]), w=float(W), d=238.41, r=3.2, at=MID, axis=UP, cut=True),
    dict(inset=[[1.0, -TW], [1.0, 6]], w=float(W), d=238.41, r=3.7, at=MID, axis=UP, cut=True),
]
shell += [dict(cyl=[16.8, 9], at=on_rear(x, -12.15, 5), axis=OUT, cut=True) for x in DIN.values()]
shell += [
    dict(box=[9.5, 3.6, 9], r=1.79, at=on_rear(103.25, -20.4, 5), axis=OUT, cut=True),
    dict(box=[7.5, 3.6, 9], r=0.9, at=on_rear(17.4, -6.5, 5), axis=OUT, cut=True),
    dict(  # the corner recess where it runs over the edge and down the right wall
        box=[20, RY1 - RY0, 3],
        r=0.7,
        at=[X(RX0) - hw + 10, PY((RY0 + RY1) / 2, -RD) - hd, PZ((RY0 + RY1) / 2, -RD) - ZC],
        axis=UP,
        cut=True,
    ),
    dict(  # the same recess on the right wall, down to its lower edge; it follows the lean of the wall
        pts=r2(
            [
                [X(RX1) - hw - RD + 0.0251 * 35, -35],
                [X(RX1) - hw + 8, -35],
                [X(RX1) - hw + 8, 5],
                [X(RX1) - hw - RD - 0.0251 * 5, 5],
            ]
        ),
        d=RY1 - RY0,
        at=[0, round(PY((RY0 + RY1) / 2) - hd, 3), round(PZ((RY0 + RY1) / 2) - ZC, 3)],
        axis=UP,
        cut=True,
    ),
]
P.part(
    "upper_case",
    "Upper case: four walls and the rounded edge of the top (one moulding with the top cover)",
    "chassis",
    dict(
        w=photo(250.6, "REAR+BOTTOM", "over the lower edge at the rear", 0.15),
        d=photo(240.53, "LT+RT+REAR", "in plan, lower rear edge to upper front edge", 0.3),
        h=photo(28.98, "REAR+FRONT", "lower front edge (4.02 above the desk) to the rear top edge", 0.3),
    ),
    look=dict(type="chassis"),
    dims=dict(
        top_edge_fillet_r=photo(0.55, "LT+RT+BT", tol=0.15),
        plan_corner_r=photo(2.7, "TOP+LT", tol=0.4),
        lower_edge_rear_z=photo(5.95, "REAR", "above the desk", 0.3),
        lower_edge_front_z=photo(4.02, "FRONT", "above the desk", 0.3),
        lower_edge_chamfer_w=photo(0.5, "BOTTOM+T_BOT", "small rounded lip on the lower edge", 0.2),
        lower_edge_chamfer_h=photo(0.8, "BOTTOM+LT", tol=0.3),
        groove_to_tray=photo(1.6, "BOTTOM+T_BOT", "from the outside of the wall to the base tray", 0.3),
        wall=est(2.3, "the plates of the DIN sockets lie 2.6 behind the face of the rear wall", 0.5),
        din_hole_dia=photo(16.8, "REAR+T_REAR", tol=0.15),
        usb_hole_w=photo(9.5, "REAR+T_REAR", tol=0.2),
        usb_hole_hgt=photo(3.6, "REAR+T_REAR", tol=0.2),
        lock_slot_w=photo(7.5, "T_REAR", "real unit; the maker's render shows 6.9", 0.15),
        lock_slot_hgt=photo(3.6, "T_REAR", "real unit; the maker's render shows 3.05", 0.15),
        lock_slot_corner_r=photo(0.9, "T_REAR", tol=0.2),
    ),
    profile=dict(
        kind="solids",
        solids=shell,
        c="photo",
        src="LT+RT+REAR+FRONT",
        tol=0.15,
        base="4.02 above the desk = lower edge of the front wall",
        note="walls with one mean lean of 1.52 degrees; the four exact ones are in body.measured.wall_lean_deg",
    ),
    material="plastic (ABS or PC/ABS, est)",
    colour=CASE,
    finish="fine matt texture on all sides, same as the top",
    detail=[
        "A wedge: top face, both ends, front and rear have no step and no seam above the lower edge.",
        "All four walls lean outward a little going down, 1.35 to 2.2 degrees, so the lower rim is 250.6 wide at the rear.",
        "The real unit shows no gap between the walls and the top: it is one moulding. The test model splits it 1 mm inside the edge only to cut the openings.",
        "The rear right corner of the top has a shallow recess that runs on down the right wall, see part corner_recess.",
        "No vents, no screws and no printing on the front and on both ends.",
    ],
    refs=[
        ("LT", "left end, front wall and the rounded top edge"),
        ("RT", "right end with the recess strip"),
        ("REAR", "rear wall with all openings"),
        ("T_LOWL", "real left end and front, low view"),
        ("T_LOWR", "real right end and front, low view"),
        ("T_CORNER", "real rear wall and wedge shape"),
        ("DECKS", "left end almost straight on"),
    ],
    build=[
        "Draw the end outline: top line from (0, 33.0) to (237.84, 16.45), rear wall down to (-2.69, 5.95), front wall down to (237.46, 4.02), [y, z] in mm.",
        "Pull it over the width, lean both ends outward by 1.35 and 1.44 degrees, round the four upright corners with 2.7 and the top edge with 0.55.",
        "Hollow it to about 2.3 mm wall, cut the five openings of the rear wall square to the wall of the sockets (they point 3.98 degrees up).",
        "Join it with the top cover: no seam may show.",
    ],
    unknown=["exact wall thickness and ribs inside", "how the lower part is fixed: no screw is visible anywhere"],
)
P.part(
    "top_cover",
    "Top cover: the printed top face (same moulding as the upper case)",
    "plate",
    dict(
        w=photo(247.29, "TOP", "top face less 1 mm at each edge, where the test model is split", 0.2),
        d=photo(DP - 2 * CT, "TOP", "top face in plan less 1 mm at each edge", 0.2),
        h=est(TW, "the felt under the fader slots is seen about 1.4 below the face in two solved photos", 0.4),
    ),
    look=dict(type="plate"),
    material="plastic (ABS or PC/ABS, est)",
    colour=CASE,
    finish="fine matt texture, white pad print",
    detail=[
        "Flat over the whole top, 3.98 degrees down toward the player.",
        "Openings: screen, four key blocks, two long key strips, 24 lamp windows, eight fader slots, a hole under every knob.",
        "The edges of the key openings are sharp, those of the slots have a very small rounding (about 0.15).",
    ],
    refs=[
        ("TOP", "outline, openings and all printing"),
        ("T_TOP", "the same on a real unit"),
        ("BONEDO", "surface and colour, 6691 px"),
        ("GUIDE8", "numbered top"),
    ],
    build=[
        "One plate on the slope, all openings from assembly.json, printing from dossier.json.",
        "Give it the same fine texture as the walls: a very fine noise bump, roughness about 0.6.",
    ],
    unknown=["thickness"],
)

# base tray: outer rim, then four sloping facets down to the ring; the two side facets are twisted, so each is made of two planes
RC = 124.3  # middle of the rubber ring in the readings
rim = dict(x0=0.96, x1=248.37, y0=-0.92, y1=236.28, z0=5.82, z1=3.73)
ring_out = dict(y0=28.80, y1=231.35, h0=103.1, h1=118.7, z0=1.15, z1=1.27)


def frame(half0, half1, y0, y1, r0, r1, n=6):
    """rounded trapezoid seen from above, rear side first; local axes of the ring"""
    out = []
    cx = X(RC) - hw
    pts = [(cx - half0, y0, r0), (cx + half0, y0, r0), (cx + half1, y1, r1), (cx - half1, y1, r1)]
    for i, (x, y, r) in enumerate(pts):
        a, b = pts[i - 1], pts[(i + 1) % 4]
        u = [a[0] - x, a[1] - y]
        v = [b[0] - x, b[1] - y]
        lu, lv = math.hypot(*u), math.hypot(*v)
        u, v = [q / lu for q in u], [q / lv for q in v]
        ang = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1])))
        t = r / math.tan(ang / 2)
        p0 = (x + u[0] * t, y + u[1] * t)
        p1 = (x + v[0] * t, y + v[1] * t)
        w_ = [u[0] + v[0], u[1] + v[1]]
        lw = math.hypot(*w_)
        c = (x + w_[0] / lw * r / math.sin(ang / 2), y + w_[1] / lw * r / math.sin(ang / 2))
        a0, a1 = math.atan2(p0[1] - c[1], p0[0] - c[0]), math.atan2(p1[1] - c[1], p1[0] - c[0])
        da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [
            [round(c[0] + r * math.cos(a0 + da * k / n), 3), round(c[1] + r * math.sin(a0 + da * k / n), 3)] for k in range(n + 1)
        ]
    return out


ry = lambda y: y - hd
# four outlines of the rubber ring, each fitted on 2 x 23 places along the sides and 2 x 16 rays round the corners of the straight-below render (0.05 mm)
groove_edge = frame(103.38, 119.15, ry(28.52), ry(231.62), 8.5, 4.5)  # where the slope of the tray ends
top_edge = frame(102.89, 118.62, ry(29.09), ry(231.09), 8.0, 4.0)  # outer edge of the ring
low_edge = frame(99.17, 117.40, ry(34.45), ry(230.28), 10.0, 5.0)  # where its bevel meets the flat underside
inner = frame(90.52, 104.14, ry(42.26), ry(217.70), 1.5, 1.5)  # inner edge of the ring
inner_low = frame(89.52, 103.14, ry(41.26), ry(218.70), 2.2, 2.2)  # where its small inner bevel meets the flat underside
field_edge = frame(90.06, 103.60, ry(42.77), ry(217.19), 1.0, 1.0)  # the raised middle field


def facet(a, b, c_, inside):
    """a cut that takes away everything beyond the plane through three points (packet axes, local to the tray)"""
    u, v = [b[i] - a[i] for i in range(3)], [c_[i] - a[i] for i in range(3)]
    n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
    size = math.sqrt(sum(q * q for q in n))
    n = [q / size for q in n]
    if sum(n[i] * (inside[i] - a[i]) for i in range(3)) > 0:
        n = [-q for q in n]
    mid = [(a[i] + b[i] + c_[i]) / 3 for i in range(3)]
    return dict(box=[420, 420, 25], at=[round(q, 3) for q in mid], axis=[round(q, 5) for q in n], cut=True)


loc = lambda x, y, z: [x - hw, y - hd, z - 1.0]
rl, fl = loc(rim["x0"], rim["y0"], rim["z0"]), loc(rim["x0"], rim["y1"], rim["z1"])
rr, fr = loc(rim["x1"], rim["y0"], rim["z0"]), loc(rim["x1"], rim["y1"], rim["z1"])
RL, FL = loc(X(RC - ring_out["h0"]), ring_out["y0"], ring_out["z0"]), loc(X(RC - ring_out["h1"]), ring_out["y1"], ring_out["z1"])
RR, FR = loc(X(RC + ring_out["h0"]), ring_out["y0"], ring_out["z0"]), loc(X(RC + ring_out["h1"]), ring_out["y1"], ring_out["z1"])
CORE = [0, 0, 3.0]
tray = [
    dict(
        box=[rim["x1"] - rim["x0"], rim["y1"] - rim["y0"], 7.0],
        r=1.8,
        at=[(rim["x0"] + rim["x1"]) / 2 - hw, (rim["y0"] + rim["y1"]) / 2 - hd, 0],
    ),
    facet(rl, rr, RR, CORE),
    facet(fl, fr, FR, CORE),
    facet(rl, RL, FL, CORE),
    facet(rl, FL, fl, CORE),
    facet(rr, RR, FR, CORE),
    facet(rr, FR, fr, CORE),
    dict(xy=groove_edge, h=5.4, at=[0, 0, -2.0], cut=True),  # the bed of the ring
    dict(xy=field_edge, h=3.5, at=[0, 0, 0]),
]
P.part(
    "base_tray",
    "Base tray with the printed underside",
    "panel",
    dict(
        w=photo(247.4, "BOTTOM", "outer edge, inside the groove", 0.4),
        d=photo(237.2, "BOTTOM+LT", "outer edge in plan", 0.4),
        h=est(7.0, "4.7 are seen at the rear, the rest stands inside the walls", 2.0),
    ),
    dims=dict(
        rim_z_rear=photo(5.82, "END_L+END_R+REAR", "above the desk", 0.15),
        rim_z_front=photo(3.73, "END_L+END_R", "above the desk", 0.2),
        ring_seam_rear_y=photo(28.52, "BOTTOM+LT", "plan y where the slope ends at the gap round the rubber ring", 0.15),
        ring_seam_front_y=photo(231.62, "BOTTOM+LT", tol=0.15),
        ring_seam_w_rear=photo(
            206.8, "BOTTOM+T_BOT", "between the two slopes of the ends, straight sides drawn out to the rear seam", 0.2
        ),
        ring_seam_w_front=photo(238.3, "BOTTOM+T_BOT", "the same at the front seam", 0.2),
        ring_seam_corner_r_rear=photo(8.5, "BOTTOM+T_BOT", tol=0.3),
        ring_seam_corner_r_front=photo(4.5, "BOTTOM+T_BOT", tol=0.3),
        middle_field_z=est(1.0, "the field inside the ring lies a little deeper than the ring", 0.5),
        middle_field_w_rear=photo(180.1, "BOTTOM+T_BOT", "at its rear end", 0.15),
        middle_field_w_front=photo(207.2, "BOTTOM+T_BOT", "at its front end", 0.15),
        middle_field_d=photo(174.4, "BOTTOM+T_BOT", "plan y 42.77 to 217.19", 0.15),
        middle_field_corner_r=photo(1.0, "BOTTOM+T_BOT", tol=0.3),
        middle_field_edge_fillet=photo(0.3, "BOTTOM", "thin line of light along its edge", 0.1),
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=tray,
        c="photo",
        src="BOTTOM+LT+RT+T_BOT",
        tol=0.4,
        base="1.0 above the desk = the flat middle field",
        note="each side facet is twisted; here it is made of two planes that differ from it by 0.3 mm at most",
    ),
    material="plastic (ABS or PC/ABS, est)",
    colour=CASE,
    finish="same fine matt texture and colour as the upper case; glossy black print, two marks in light grey",
    detail=[
        "Four flat slopes run from the rim to the rubber ring and meet in soft mitre lines at the corners: wide at the rear (30 mm), narrow at the front (5 mm).",
        "No screws, vents or stickers can be seen; screws are most likely under the rubber ring.",
        "Below the two marks in light grey all printing is gloss black on matt dark grey: only seen when light grazes it.",
    ],
    printed=[
        dict(
            note="x as on the top (seen from below left and right are swapped), y in plan; box round the letters in mm. Letters read when the unit is turned over sideways, rear edge up.",
            items=[
                dict(
                    text="QR code (data matrix look, about 25 x 25 cells)",
                    box=[X(118.7), BY(51.8), X(128.3), BY(61.4)],
                    color="#8f9287",
                    c="photo",
                    src="T_BOT",
                    tol=0.5,
                ),
                dict(
                    text="02/2025",
                    box=[X(118.5), BY(66.2), X(128.4), BY(68.4)],
                    color="#c9ccc8",
                    c="photo",
                    src="T_BOT",
                    tol=0.5,
                    note="month of making, differs from unit to unit",
                ),
                dict(
                    brand="product name, leave blank",
                    box=[X(88.3), BY(165.3), X(162.9), BY(169.8)],
                    color="gloss black",
                    c="photo",
                    src="BOTTOM",
                    tol=0.2,
                ),
                dict(
                    text="Designed in England",
                    box=[X(117.0), BY(175.4), X(133.4), BY(176.7)],
                    color="gloss black",
                    c="photo",
                    src="BOTTOM",
                    tol=0.4,
                ),
                dict(
                    text="Made in China",
                    box=[X(119.6), BY(178.0), X(130.8), BY(179.3)],
                    color="gloss black",
                    c="photo",
                    src="BOTTOM",
                    tol=0.4,
                ),
                dict(
                    text="中国制造",
                    box=[X(120.5), BY(180.3), X(129.9), BY(182.5)],
                    color="gloss black",
                    c="photo",
                    src="BOTTOM",
                    tol=0.4,
                ),
                dict(
                    text=[
                        "Manufacturer / Fabricant / 生产商 / 제조자",
                        "Focusrite Audio Engineering Ltd.",
                        "Artisan, Hillbottom Road, High Wycombe, HP12 4HJ, UK",
                    ],
                    box=[X(129.1), BY(198.9), X(173.2), BY(204.6)],
                    color="gloss black",
                    c="photo",
                    src="BOTTOM",
                    tol=0.3,
                ),
                dict(
                    text=[
                        "This Class B digital apparatus complies with Canadian ICES-003.",
                        "Cet appareil numérique de classe B est conforme à la norme",
                        "NMB-003 du Canada.",
                    ],
                    box=[X(78.4), BY(198.9), X(126.0), BY(204.4)],
                    color="gloss black",
                    c="photo",
                    src="BOTTOM",
                    tol=0.3,
                ),
                dict(
                    text="row of approval marks: RCM, CE, crossed-out bin, EAC, N 62368-1 140798, FCC, KC with R-R-FAE-NOVLPD14",
                    box=[X(87.3), BY(209.2), X(163.3), BY(214.9)],
                    color="gloss black",
                    c="photo",
                    src="BOTTOM",
                    tol=0.3,
                ),
            ],
        )
    ],
    refs=[
        ("BOTTOM", "whole underside with the print"),
        ("T_BOT", "whole underside of a real unit"),
        ("STAND", "slopes under the case, seen from the end"),
        ("T_CORNER", "rear slope and ring from low behind"),
    ],
    build=[
        "Loft from the rim (rounded rectangle, 5.82 above the desk at the rear, 3.73 at the front) to the outline of the rubber ring, 1.15 above the desk at the rear and 1.27 at the front.",
        "Leave a dark groove of about 1 mm between it and the walls.",
        "Lay the print on as a slightly glossier black, no change of height.",
    ],
    unknown=["depth of the middle field against the ring (est 1.0)", "fixing", "whether the middle field is a plate of its own"],
)


mixin = lambda t: [[round(a[0] + (b[0] - a[0]) * t, 3), round(a[1] + (b[1] - a[1]) * t, 3)] for a, b in zip(inner_low, inner)]
mix = lambda t: [[round(a[0] + (b[0] - a[0]) * t, 3), round(a[1] + (b[1] - a[1]) * t, 3)] for a, b in zip(low_edge, top_edge)]
P.part(
    "rubber_ring",
    "Rubber frame under the case (the only foot)",
    "foot",
    dict(
        w=photo(237.2, "BOTTOM+T_BOT", "over the wide front end, straight sides drawn out to the front edge", 0.15),
        d=photo(202.0, "BOTTOM+LT", "in plan, rear edge 29.09 to front edge 231.09", 0.15),
        h=photo(1.0, "LT+RT+FRONT", "from the desk to the seam with the case", 0.3),
    ),
    dims=dict(
        rear_w=photo(205.8, "BOTTOM+T_BOT", "over the narrow rear end, straight sides drawn out to the rear edge", 0.15),
        hole_w_rear=photo(181.0, "BOTTOM+T_BOT", "opening of the frame at its rear end", 0.15),
        hole_w_front=photo(208.3, "BOTTOM+T_BOT", "at its front end", 0.15),
        hole_y0=photo(42.26, "BOTTOM", "plan y of its rear edge", 0.15),
        hole_y1=photo(217.7, "BOTTOM", "plan y of its front edge", 0.15),
        band_w_rear=photo(13.2, "BOTTOM", "outer to inner edge", 0.15),
        band_w_front=photo(13.4, "BOTTOM", tol=0.15),
        band_w_sides=photo(13.8, "BOTTOM", "13.4 at the rear end, 14.4 at the front end", 0.3),
        bevel_w_rear=photo(5.35, "BOTTOM+T_BOT", "sloping outer border", 0.15),
        bevel_w_sides=photo(2.6, "BOTTOM+T_BOT", "3.9 at the rear end, 1.1 at the front end, even taper", 0.2),
        bevel_w_front=photo(0.8, "BOTTOM", tol=0.15),
        outer_corner_r_rear=photo(8.0, "BOTTOM+T_BOT", tol=0.3),
        outer_corner_r_front=photo(4.0, "BOTTOM+T_BOT", tol=0.3),
        bevel_line_corner_r_rear=photo(
            10.0, "BOTTOM+T_BOT", "the inner line of the sloping border turns wider than the outer edge", 0.4
        ),
        bevel_line_corner_r_front=photo(5.0, "BOTTOM+T_BOT", tol=0.5),
        inner_corner_r=photo(1.5, "BOTTOM+T_BOT", tol=0.3),
        inner_edge_bevel_w=photo(
            0.9,
            "BOTTOM+T_BOT",
            "small bevel with a soft upper line along the inner edge; its height cannot be seen, 0.7 is drawn",
            0.2,
        ),
        gap_line_w=photo(
            0.45, "BOTTOM+T_BOT", "black gap all round, outside and inside: 0.51 in the maker's render, 0.4 on the real unit", 0.1
        ),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=mix((k + 0.5) / 8), holes=[mixin(min(1, (k + 0.5) / 5))], h=0.14, at=[0, 0, round(0.13 * k, 3)])
            for k in range(8)
        ]
        + [dict(xy=top_edge, holes=[inner], h=1.2, at=[0, 0, 1.0])],
        c="photo",
        src="BOTTOM+LT+RT",
        tol=0.3,
        base="desk",
        note="eight flat layers stand for the sloping outer border and the small inner bevel; the last body stands in the groove",
    ),
    material="rubber or TPE",
    colour="#38393b",
    finish="matt, a little lighter than the case, fine dust and wear marks on the real unit",
    detail=[
        "One closed frame in the shape of a trapezoid: 206 mm wide at the rear, 237 mm at the front, band 13.2 to 14.4 mm wide; it lies in a groove with a black gap of about 0.45 on both sides.",
        "Its outer border slopes: a wide, shallow bevel at the rear that runs out to almost nothing at the front; at the rear corners the flat part turns with a radius of 10, the outer edge with 8.",
        "The two long sides bow out by about 0.25 mm in the middle in the maker's render.",
    ],
    refs=[
        ("BOTTOM", "whole frame"),
        ("T_BOT", "the frame on a real unit"),
        ("T_CORNER", "how far it stands below the case"),
        ("T_LOWL", "dark gap to the desk"),
    ],
    build=[
        "Draw the outer and the inner trapezoid, extrude 1.0.",
        "Bevel the outer border: 5.35 wide at the rear, 3.9 to 1.1 along the ends, 0.8 at the front; bevel the inner edge by 0.9.",
        "Sink it into a groove of the base tray with a dark hairline on both sides.",
    ],
    unknown=["how deep it sits in the tray", "hardness"],
)
P.part(
    "logo_square",
    "Glossy square with the maker's mark on the underside",
    "label",
    dict(
        w=photo(55.3, "BOTTOM+T_BOT", tol=0.15),
        d=photo(55.3, "BOTTOM+T_BOT", tol=0.15),
        h=est(0.05, "gloss print or film: no edge height can be seen", 0.05),
    ),
    dims=dict(corner_r=photo(4.5, "BOTTOM+T_BOT", tol=0.3)),
    look=dict(type="label"),
    material="gloss print or film on the base tray (est)",
    colour="#0d1014",
    finish="high gloss black, the mark inside is matt with a thin bright outline: leave the mark blank",
    refs=[("BOTTOM", "place and size"), ("T_BOT", "real unit: gloss against the matt base")],
    build=[
        "A flat square with 4.5 corners, roughness 0.08, 0.05 above the base.",
        "Keep the middle free: the maker's mark is not drawn.",
    ],
    unknown=["thickness"],
)
P.part(
    "corner_recess",
    "Shallow recess with the maker's mark in the rear right corner",
    "panel",
    dict(
        w=photo(12.79, "TOP+BT", "from its left edge to the right edge of the top", 0.15),
        d=photo(12.3, "TOP+BT", tol=0.15),
        h=est(1.1, "floor of the recess, the rest of the top wall", 0.4),
    ),
    dims=dict(
        opening_w=photo(11.45, "TOP", "in the cover of the test model, up to its split line", 0.15),
        opening_d=photo(12.3, "TOP", tol=0.15),
        opening_corner_r=photo(0.7, "TOP+BT", tol=0.2),
        depth=photo(RD, "RT+LT+BT+CORNER", "floor below the top face; four pictures read 0.40 to 0.60", 0.12),
        wall_strip_depth=photo(
            RD,
            "TOP+BOTTOM",
            "the same recess runs down the right wall to its lower edge: the outline steps in by 0.48 from above, 0.46 from below",
            0.06,
        ),
        side_slope_w=photo(
            0.35, "TOP", "rear and left side of the step lean by this much in plan; the front side leans by 0.6", 0.15
        ),
        mark_box_w=photo(10.5, "TOP", "raised mark: blank zone", 0.3),
        mark_box_d=photo(11.0, "TOP", "raised mark: blank zone", 0.3),
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[12.2, 12.7, 1.1], at=[round((X(RX0) + X(RX1) - 0.5) / 2 - 242.545, 3), 0, round(-1.1 - RD, 3)])],
        c="photo",
        src="TOP+BT+GUIDE26",
        tol=0.15,
        base="0 = the printed face; the floor lies at -0.47",
    ),
    material="same moulding as the upper case",
    colour=CASE,
    finish="as the top face, same fine texture",
    detail=[
        "A square field 0.47 deep, open at the right edge, that goes on as a strip of the same width down the right wall.",
        "In it stands the maker's mark, raised about to the level of the top face: leave it blank.",
    ],
    refs=[
        ("TOP", "place and size"),
        ("BT", "depth, close to the camera"),
        ("M_REAR1", "real corner close up"),
        ("BONEDO", "real corner from above"),
        ("RT", "the strip on the right wall"),
        ("CORNER", "corner very close: recess, strip and raised mark"),
        ("END_R", "the strip straight on"),
    ],
    build=[
        "Cut 12.8 x 12.3 x 0.47 out of the top at the right edge, 3.25 from the rear edge, inner corners 0.7; let the sides lean by 0.35, the front one by 0.6.",
        "Cut the same strip 0.47 deep into the right wall down to its lower edge.",
    ],
    unknown=["whether the corner is a piece of its own set into the case: only the steps can be seen, no other seam"],
)

# ---- 5. PIECES: screen -------------------------------------------------------------------------------------------------------------
SX, SY = 22.25, 28.86
P.part(
    "screen_lens",
    "Screen window",
    "lens",
    dict(
        w=photo(28.2, "TOP+T_LEFT", "opening 28.45 less the hairline gap", 0.2),
        d=photo(17.2, "TOP+T_LEFT", tol=0.2),
        h=est(1.2, "the black border on its back is seen 0.7 to 1.0 below the face through the plastic", 0.4),
    ),
    dims=dict(
        opening_w=photo(28.45, "TOP+T_LEFT", "28.52 in the render, 28.4 on the real unit", 0.15),
        opening_d=photo(17.45, "TOP+T_LEFT", "17.54 in the render, 17.35 on the real unit", 0.15),
        opening_corner_r=photo(1.8, "TOP", tol=0.2),
        corner_r=photo(1.7, "TOP", tol=0.2),
        gap=photo(0.13, "T_LEFT+M_SCREEN", "hairline all round", 0.08),
        clear_w=photo(23.6, "T_LEFT+T_TOP+BONEDO", "clear field inside the black border, same middle", 0.15),
        clear_d=photo(12.5, "T_LEFT+T_TOP+BONEDO", tol=0.15),
        lit_w=photo(21.5, "TOP", "lit field in the render; the usual 0.96 inch panel has 21.74", 0.3),
        lit_d=photo(11.15, "TOP", "the usual 0.96 inch panel has 11.18", 0.2),
        top_against_face=photo(0.0, "T_LEFT+M_SCREEN", "level with the top face", 0.15),
    ),
    look=dict(type="display", style="oled", accent="#cfe0ff"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-14.1, -6.9],
                    [-13.6, -8.1],
                    [-12.4, -8.6],
                    [12.4, -8.6],
                    [13.6, -8.1],
                    [14.1, -6.9],
                    [14.1, 6.9],
                    [13.6, 8.1],
                    [12.4, 8.6],
                    [-12.4, 8.6],
                    [-13.6, 8.1],
                    [-14.1, 6.9],
                ],
                holes=[[[-11.8, -6.25], [11.8, -6.25], [11.8, 6.25], [-11.8, 6.25]]],
                h=1.1,
                at=[0, 0, -1.2],
                colour="#0c0c10",
            ),
            dict(box=[28.2, 17.2, 0.1], r=1.7, at=[0, 0, -0.1], colour="#1b1b22", alpha=0.35),
        ],
        c="photo",
        src="TOP+T_LEFT",
        tol=0.2,
        base="0 = the top face, level with the window",
    ),
    material="clear plastic, black border printed on its back",
    colour="#0c0c10",
    finish="smooth, low gloss on the real unit; no frame",
    light=dict(
        colour="#cfe0ff",
        where="pixels of the OLED behind it",
        off="clear field looks dark violet-grey, #1a1a26 in dim light and up to #6a6880 when it mirrors the room; the border is black",
    ),
    refs=[
        ("TOP", "place, border and lit field"),
        ("T_LEFT", "real window close up"),
        ("M_SCREEN", "real window, screen lit"),
        ("B_SCREEN", "real window, screen lit"),
        ("T_OFF", "how it looks when off"),
    ],
    build=[
        "Rounded pane 28.2 x 17.2 x 1.2, corners 1.7, level with the top.",
        "Black border on the back, clear field 23.6 x 12.5 in the middle.",
        "Leave a hairline of 0.13 all round.",
    ],
    unknown=["thickness"],
)
P.part(
    "oled",
    "OLED panel under the window",
    "display",
    dict(
        w=tp(24.7, "std:oled_0_96_128x64", "glass of the usual 0.96 inch panel; the lit field fits it", 0.3),
        d=tp(16.6, "std:oled_0_96_128x64", "glass of the usual 0.96 inch panel", 0.3),
        h=tp(1.3, "std:oled_0_96_128x64", tol=0.1),
    ),
    dims=dict(
        lit_w=photo(21.5, "TOP", "render; 21.74 on the usual panel", 0.3),
        lit_d=photo(11.15, "TOP", "render; 11.18 on the usual panel", 0.2),
        surface_below_face=photo(4.2, "T_LEFT+T_FL+T_FR", "lit field against the window in three solved photos", 0.7),
        pixels_w=pub(128, "SPEC", "128 x 64 is the usual count of this panel; the guide only says OLED"),
    ),
    look=dict(type="display", style="oled"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[24.7, 16.6, 1.3], colour="#0b0b10"),
            dict(box=[21.74, 11.18, 0.02], at=[0, 0, 1.3], colour="#1d1a33", glow=0.25),
            dict(
                xy=[[-13.4, -7.9], [13.4, -7.9], [13.4, 7.9], [-13.4, 7.9]],
                holes=[[[-11.9, -6.35], [11.9, -6.35], [11.9, 6.35], [-11.9, 6.35]]],
                h=2.8,
                at=[0, 0, 1.35],
                colour="#0b0b0d",
            ),
        ],
        c="photo",
        src="T_LEFT",
        tol=0.7,
        base="underside of the glass",
        note="the third body is the dark well between the window and the panel: its walls can be seen from the side",
    ),
    standard="oled_0_96_128x64",
    material="glass",
    colour="#0b0b10",
    finish="black glass; lit pixels pale blue-white on a dark violet-blue ground",
    light=dict(colour="#cfe0ff", where="pixels", off="dark violet-grey"),
    detail=[
        "The real unit shows three lines of plain pixel text: name of the control or message, channel, value. Use generic text of your own.",
        "It lies clearly deeper than the window: from an angle the dark inner walls of the well can be seen.",
    ],
    refs=[
        ("T_LEFT", "depth under the window and the lit text"),
        ("M_SCREEN", "lit pixels close up"),
        ("B_SCREEN", "lit screen"),
        ("SPEC", "OLED display"),
    ],
    build=[
        "Place the glass 4.2 below the top face, lit field 21.7 x 11.2 in the middle of the window.",
        "Close the gap between window and glass with a black frame.",
    ],
    unknown=["maker of the panel", "place of the glass round the lit field"],
)

# ---- 6. PIECES: encoders -----------------------------------------------------------------------------------------------------------
rk = lambda h: 5.92 - (h - 0.81) * 0.55 / 14.97
KR = [[0, 0.81], [5.82, 0.81], [5.92, 0.95], [round(rk(8), 3), 8.0], [round(rk(14.9), 3), 14.9]]
KR += [
    [round(rk(14.9) - 0.88 + 0.88 * math.cos(math.radians(a)), 3), round(14.9 + 0.88 * math.sin(math.radians(a)), 3)]
    for a in (15, 30, 45, 60, 75, 90)
]
KR += [[3.6, 15.7], [1.8, 15.6], [0, 15.56]]
P.part(
    "knob_cap",
    "Encoder knob",
    "encoder",
    dict(
        dia=photo(11.84, "TOP+LT+RT+BT", "at its lower edge", 0.1),
        h=photo(15.78, "LT+RT+BT+FT+REAR", "top edge above the face, square to it", 0.1),
        top_dia=photo(10.74, "TOP+LT+RT", "where the side line would meet the top", 0.1),
    ),
    dims=dict(
        bottom_gap=photo(0.81, "FT+LT+RT", "between the knob and the face", 0.1),
        top_edge_r=photo(0.88, "LT+RT+BT", tol=0.15),
        flat_top_dia=photo(8.98, "LT+RT", "inside the rounding", 0.3),
        top_dish=photo(0.22, "T_KNOBS+M_KNOBS", "the top is very slightly hollow", 0.1),
        side_lean_deg=photo(2.1, "LT+RT+BT", tol=0.2),
        opening_dia=est(8.0, "hole for the shaft, hidden under the knob: only a dark hub is seen in the gap", 1.5),
    ),
    look=dict(type="encoder", style="plain", cap_color=SOFT, body_color=SOFT),
    profile=dict(kind="revolve", rz=r2(KR), base="top face", c="photo", src="LT+RT+BT+FT", tol=0.1),
    material="plastic with a soft, dull skin (est)",
    colour=SOFT,
    finish="dead matt, warm dark grey, lighter than the case; very fine texture on the top",
    detail=[
        "Endless encoder, no pointer, no ribs, no line: a smooth cone 11.8 at the foot and 10.7 at the top.",
        "The rounded top edge catches a thin light line.",
        "The lamp in front of the knob throws a soft patch of its colour on the knob's lower front side.",
    ],
    light=None,
    motion=dict(kind="rotate", axis="square to the top face", range_deg=pub(360, "GUIDE16", "endless"), endless=True),
    mount="push fit on the encoder shaft (est)",
    maker_part="FFMB002415",
    refs=[
        ("LT", "side outline"),
        ("RT", "side outline"),
        ("TOP", "plan"),
        ("T_KNOBS", "24 real knobs"),
        ("M_KNOBS", "real side shape and surface"),
        ("GUIDE76", "spare part number"),
    ],
    build=["Revolve the outline.", "Give it roughness 0.8 and a very fine noise bump; no gloss anywhere."],
    unknown=["shaft and bore", "whether it clicks: the guide does not say"],
)
P.part(
    "knob_hub",
    "Shiny core in the gap under the knob (shaft of the encoder)",
    "ring",
    dict(
        dia=photo(
            6.0,
            "END_L+END_R+M_REAR2",
            "bright core in the gap: 4.7 wide without its dark edges in both end renders; its highlight under three real knobs reaches 2.4 to 3.5 beside the axis",
            1.0,
        ),
        h=est(1.2, "fills the gap", 0.3),
    ),
    look=dict(type="ring"),
    material="metal shaft (est)",
    colour="#8a8c90",
    finish="shiny: almost black in the shade of the knob, with one bright highlight on the side of the light",
    detail=["Seen only from less than about 15 degrees above the top face, in the 0.8 gap between the knob and the case."],
    refs=[
        ("M_REAR2", "highlight on the hub in the gap under three real knobs, camera 10 degrees above the top"),
        ("T_LOWL", "gap under the knobs from low in front"),
        ("BT", "gap under the rear row"),
        ("M_REAR1", "gap under a real knob"),
        ("OWNER", "shaft end seen through clear knobs that are not original"),
    ],
    build=["A short shiny cylinder of 6 mm that closes the hole under the knob."],
    unknown=["whether the shaft of the encoder itself or a collar of the knob is seen"],
)
P.part(
    "led_window",
    "Lamp window of an encoder",
    "light",
    dict(
        w=photo(3.4, "T_KNOBS+T_LEFT+M_KNOBS+BONEDO", "seven real photos; the maker's render shows 3.15", 0.15),
        d=photo(1.7, "T_KNOBS+T_LEFT+M_KNOBS+BONEDO", "the maker's render shows 1.36", 0.15),
        h=est(1.2, "hidden", 0.4),
    ),
    dims=dict(
        opening_w=photo(3.5, "T_KNOBS+BONEDO", tol=0.15),
        opening_d=photo(1.75, "T_KNOBS+BONEDO", tol=0.15),
        opening_corner_r=photo(0.4, "BONEDO+T_KNOBS", tol=0.1),
        corner_r=photo(0.37, "BONEDO", tol=0.1),
        top_below_face=photo(0.3, "T_KNOBS+T_LEFT+M_KNOBS", "the window lies a little sunk", 0.15),
    ),
    look=dict(type="led", style="rect"),
    material="milky plastic, smoky (est)",
    colour=LAMP_OFF,
    finish="satin; when off a smoky dark grey, hardly lighter than the case",
    light=dict(
        colour="#ffffff",
        where="whole window, even",
        off=LAMP_OFF,
        colours="RGB: any colour. Renders: rows violet #b05cff, blue #5f9bff, green #4df0b0. Real photos: red, orange and yellow-green rows (bonedo, MusicRadar)",
    ),
    refs=[
        ("T_KNOBS", "24 windows, lit"),
        ("BONEDO", "real windows, 24 px for each mm"),
        ("T_OFF", "windows when off"),
        ("TOP", "places"),
        ("GUIDE16", "encoders with RGB lamps"),
    ],
    build=[
        "Small rounded bar, top 0.3 below the face, thin dark gap round it.",
        "Lit: emission with a light bloom, and a soft patch of light on the foot of the knob behind it.",
    ],
    unknown=["depth of the light guide"],
)

# ---- 7. PIECES: faders -------------------------------------------------------------------------------------------------------------
P.part(
    "slot_felt",
    "Dust strip in the fader slot",
    "fader_slot",
    dict(
        w=est(8.0, "hidden: only the 3 mm of the slot are seen", 3.0),
        d=est(74.0, "hidden: a little longer than the slot", 3.0),
        h=est(0.5, "thin felt or flocked film", 0.3),
    ),
    dims=dict(
        slot_w=photo(3.0, "T_TOP+T_LEFT+M_CAPS", "slot in the cover; 2.95 in the render", 0.08),
        slot_length=photo(67.8, "TOP+T_TOP", "along the face, over the round ends", 0.15),
        slot_lip_r=photo(0.15, "M_CAPS+M_SHIFT", tol=0.1),
        depth_below_face=photo(1.4, "M_CAPS+M_SHIFT", "shift of the slit between two solved photos", 0.4),
        slit_w=photo(0.15, "M_CAPS+M_SHIFT", "fine line along the middle", 0.1),
    ),
    look=dict(type="fader_slot"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[3.92, 74, 0.5], at=[-2.04, 0, 0]), dict(box=[3.92, 74, 0.5], at=[2.04, 0, 0])],
        c="photo",
        src="M_CAPS+M_SHIFT",
        tol=0.4,
        base="underside of the strip",
    ),
    material="felt or flocked film",
    colour="#0a0a0b",
    finish="fibrous black, takes up all light",
    detail=[
        "The floor of every slot is black felt with a slit along its middle; the fader's metal lever comes through the slit.",
        "On real units the slit is up to 0.3 mm off the middle.",
    ],
    refs=[
        ("M_CAPS", "slots with the felt and its slit"),
        ("M_SHIFT", "end of a slot, felt close up"),
        ("BONEDO", "slots from above"),
        ("T_CAPS", "slots at the front end"),
    ],
    build=["Two flat strips with a gap of 0.15, 1.4 below the face.", "Fuzzy black: sheen or a fine fibre texture."],
    unknown=["outline under the cover"],
)
P.part(
    "fader_lever",
    "Metal lever of the fader",
    "lever",
    dict(
        w=photo(1.3, "BT", "seen from behind under fader 1, 1.2 to 1.36", 0.2),
        d=est(4.0, "usual flat lever of a 60 mm fader", 1.5),
        h=est(8.0, "from the fader up into the cap", 3.0),
    ),
    look=dict(type="lever"),
    material="steel (est)",
    colour="#8a8c90",
    finish="plain metal, almost never seen",
    refs=[
        ("BT", "seen from behind under the cap of fader 1"),
        ("BONEDO", "bright edge below a cap at the slot"),
        ("T_BACK", "caps from behind"),
    ],
    build=["A flat blade in the slit under every cap."],
    unknown=["size: hidden by the cap"],
)
half = [[8.54, 0.97], [8.50, 1.2], [8.12, 5.0], [7.73, 8.75], [7.50, 11.0], [7.25, 13.25], [7.10, 14.0]]  # half width at height
deep = [[4.35, 0.97], [4.30, 1.5], [4.05, 7.5], [3.85, 14.0], [3.78, 15.25]]  # half depth at the ends


def lin(L, h):
    for (a, p), (b, q) in zip(L, L[1:]):
        if h <= q:
            return a + (b - a) * (h - p) / (q - p) if h > p else a
    return L[-1][0]


def cap_half(h):
    """half width with the rounded upper ends"""
    if h <= 13.75:
        return lin(half, h)
    t = min(1.0, (h - 13.75) / 1.5)
    return 5.67 + 1.5 * math.sqrt(max(0.0, 1 - t * t))


def cap_slice(h, grow=0.0):
    a, b = cap_half(h) + grow, lin(deep, h) + grow
    sag = 0.92 * min(1.0, max(0.0, (h - 0.97) / 14.0))  # front and rear faces are hollow, more toward the top
    f, n = 0.4, 10
    xs = [-(a - f) + 2 * (a - f) * k / n for k in range(n + 1)]
    edge = lambda x: b - sag * (1 - (x / (a - f)) ** 2)
    front = [[x, edge(x)] for x in xs]
    return r2([[-a, -(b - f)]] + [[x, -edge(x)] for x in xs] + [[a, -(b - f)], [a, b - f]] + front[::-1] + [[-a, b - f]])


steps = [0.97 + 0.45 * k for k in range(29)] + [13.75 + 1.5 * math.sin(math.radians(a)) for a in range(8, 90, 6)]
steps = [round(q, 3) for q in steps if q < 15.24] + [15.25]
cap = [dict(xy=cap_slice((a + b) / 2), h=round(b - a, 3), at=[0, 0, a]) for a, b in zip(steps, steps[1:])]
DISH = 44.1  # radius of the hollow top: 15.25 at x = 6, 14.84 in the middle
LW, LY, GW, GD = 0.55, 0.15, 0.25, 0.4  # white line: width and place; dark groove right behind it: width and depth
line = [[cap_half(h), h] for h in (0.97, 5.0, 8.75, 11.0, 13.25, 13.8, 14.2, 14.6, 14.9, 15.1)]
plate = [[a + 0.05, b] for a, b in line] + [[5.6, 15.4], [-5.6, 15.4]] + [[-a - 0.05, b] for a, b in line[::-1]]
cap += [dict(pts=r2(plate), d=LW, at=[0, LY, 0], colour="#f1f2f1")]
cap += [dict(cyl=[2 * DISH, 20], at=[0, 10, 14.84 + DISH], axis=[0, -1, 0], cut=True)]  # the hollow top, cut through cap and line
under = [[a - GD, b] for a, b in line[:6]] + [
    [x, 14.84 + DISH - math.sqrt(DISH**2 - x * x) - GD] for x in [5.5 - k for k in range(12)]
]
under += [[GD - a, b] for a, b in line[:6][::-1]]
under = [[under[0][0], 0.5]] + under + [[under[-1][0], 0.5]]
cap += [
    dict(pts=r2([[-11, 0.5], [-11, 17], [11, 17], [11, 0.5]] + under), d=GW, at=[0, round(LY - LW / 2 - GW / 2, 3), 0], cut=True)
]
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(17.08, "FT+TOP+LT", "left to right at the lower edge", 0.1),
            d=photo(8.69, "LT+RT+TOP", "front to rear at the lower edge", 0.1),
            h=photo(15.25, "LT+RT+FT+BT", "upper ends above the face; 14.84 in the hollow middle", 0.1),
            color=SOFT,
            line=True,
            line_color="#f1f2f1",
            finish="matt",
        )
    ),
    dims=dict(
        bottom_gap=photo(0.97, "FT+LT+RT", "between the cap and the face", 0.1),
        top_w=photo(14.2, "FT+BT", "at 14.0, below the rounding", 0.15),
        width_at_5=photo(16.24, "FT", tol=0.1),
        width_at_8_75=photo(15.46, "FT", tol=0.1),
        width_at_11=photo(15.0, "FT", tol=0.1),
        top_end_r=photo(1.5, "FT+BT", "rounding of the upper ends", 0.2),
        top_hollow=photo(0.41, "FT+BT", "the middle of the top is lower than its ends", 0.1),
        top_d_ends=photo(7.5, "TOP+LT", tol=0.2),
        top_d_middle=photo(5.7, "TOP+LT", "front and rear faces are hollow", 0.25),
        upright_edge_r=photo(0.4, "LT+BONEDO", tol=0.15),
        line_w=photo(
            LW,
            "TOP+END_L+END_R+T_TOP+BONEDO",
            "white line; 0.55 on the top and 0.5 to 0.7 on the ends in the renders, 0.6 to 0.7 with its glare on five real photos",
            0.1,
        ),
        line_offset=photo(
            LY, "TOP+T_TOP+T_CAPS+M_CAPS+BONEDO", "toward the player from the middle; real caps read 0.05 to 0.35", 0.12
        ),
        groove_w=photo(
            GW, "T_TOP+T_CAPS+M_CAPS+T_LOWL", "dark groove right behind the white line, over the top and down both ends", 0.1
        ),
        groove_d=photo(GD, "M_CAPS+T_CAPS+T_TOP", "from how wide its dark rear side looks under four angles", 0.2),
        rear_half_higher=photo(0.15, "T_LOWL", "top outline of the rear half against the front half", 0.1),
    ),
    look=dict(type="channel_fader", style="flat"),
    profile=dict(
        kind="solids",
        solids=cap,
        c="photo",
        src="FT+LT+RT+BT+TOP",
        tol=0.12,
        base="top face",
        note="thin layers: the front and rear faces are straight at the lower edge and hollow by 0.9 at the top",
    ),
    material="plastic with a soft, dull skin (est)",
    colour=SOFT,
    finish="dead matt, same warm dark grey as the knobs; white line",
    detail=[
        "Seen from the front a trapezoid with rounded upper ends and a hollow top, seen from above a bow tie: the front and rear faces are hollow.",
        "The cap is made of a front half with a white layer on its back and a rear half: the edge of the white layer is the white line across the top and down both ends to the lower edge.",
        "Right behind the white line lies a dark groove, the front edge of the rear half is a little rounded there. From straight above it nearly vanishes, from the player's side it is a dark line 0.35 to 0.4 wide.",
        "Real caps show a tiny moulding flash and white crumbs at the lower end edges.",
    ],
    motion=dict(
        kind="slide",
        axis="y",
        travel_mm=pub(60, "SPEC", "60 mm throw"),
        note="along the sloping face; the white line stops on the first and the last scale line",
    ),
    mount="push fit on the fader's lever",
    maker_part="FFMB002414",
    refs=[
        ("FT", "front outline"),
        ("LT", "end outline and hollow faces"),
        ("TOP", "plan"),
        ("BONEDO", "real caps, 24 px for each mm"),
        ("M_CAPS", "real caps close up"),
        ("T_CAPS", "real caps and white line"),
        ("T_LOWL", "real caps from the left end: line, groove, flash"),
        ("T_LOWR", "real caps from the right end"),
        ("GUIDE76", "spare part number"),
    ],
    build=[
        "Loft from a straight 17.1 x 8.7 foot to a 14.2 x 7.5 top whose long sides are hollow by 0.9.",
        "Round the upper ends with 1.5 and the upright edges with 0.4, hollow the top by 0.4.",
        "Inlay the white line 0.55 wide, 0.15 in front of the middle, and cut a groove 0.25 wide and 0.4 deep right behind it, over the top and down both ends.",
    ],
    unknown=["inside of the cap"],
)

# ---- 8. PIECES: keys ---------------------------------------------------------------------------------------------------------------
GAP = 0.25
PH = 0.40  # top of the keys above the face


def rib(x, y, long, upright, h=PH):
    w, d = (1.37, long) if upright else (long, 1.37)
    return dict(
        inset=[[0, 0], [0.06, 0.13], [0.2, 0.26], [0.42, 0.36], [0.62, 0.39]],
        w=w,
        d=d,
        r=0.68,
        at=[round(x, 3), round(y, 3), h - 0.01],
    )


def pad(id, name, box, r, ribs, marks, refs, detail, src="TOP", edge=0.33, extra=None, light=None):
    ow, od = box
    solids = [
        dict(
            inset=[[0, -2.0], [0, PH - 0.33], [0.05, PH - 0.2], [0.16, PH - 0.06], [edge, PH]],
            w=round(ow - 2 * GAP, 3),
            d=round(od - 2 * GAP, 3),
            r=r - GAP,
        )
    ]
    solids += [rib(*q) for q in ribs]
    P.part(
        id,
        name,
        "pad",
        dict(
            w=photo(ow - 2 * GAP, f"{src}+T_LEFT", "opening less the gap on both sides", 0.15),
            d=photo(od - 2 * GAP, f"{src}+T_LEFT", "opening less the gap on both sides", 0.15),
            h=photo(PH, "FT+LT+RT+T_FL", "top above the face: 0.43 in the renders, 0.34 to 0.43 on the real unit", 0.07),
        ),
        dims=dict(
            opening_w=photo(ow, src, tol=0.1),
            opening_d=photo(od, src, tol=0.1),
            opening_corner_r=photo(r, src, tol=0.2),
            gap=photo(
                GAP,
                "T_LEFT+M_REC+M_KEYS",
                "dark hairline all round on the real unit; 0.5 with the rounded edge in the renders",
                0.1,
            ),
            flat_top_w=photo(ow - 2 * GAP - 2 * edge, src, tol=0.15),
            flat_top_d=photo(od - 2 * GAP - 2 * edge, src, tol=0.15),
            edge_r=photo(edge, "LT+FT", "soft upper edge", 0.1),
            rib_w=photo(1.37, "TOP+M_REC", "round ridge between the keys", 0.15),
            rib_h=photo(0.39, "LT+FT+M_REC", "above the top of the key", 0.1),
            **(extra or {}),
        ),
        look=dict(type="button", style="rubber", cap_color=PAD),
        profile=dict(
            kind="solids",
            solids=solids,
            c="photo",
            src=f"{src}+LT+FT",
            tol=0.15,
            base="0 = the top face; what lies below is hidden (est)",
        ),
        material="silicone rubber",
        colour=PAD,
        finish="dull black, finer and darker than the case, picks up dust and finger marks",
        light=light,
        detail=detail
        + ["One soft piece for all keys of the block: only the round ridge parts them, there is no gap between keys."],
        printed=marks,
        motion=dict(kind="press", axis="square to the top face", travel_mm=est(0.8, "soft silicone key over a switch", 0.5)),
        mount="silicone mat held under the top cover (est)",
        refs=refs,
        build=[
            f"Rounded block {ow - 2 * GAP:.1f} x {od - 2 * GAP:.1f}, corners {r - GAP:.2f}, top 0.4 above the face with a soft edge of {edge}.",
            "Lay the ridge on it: 1.37 wide, 0.39 high, half round, round ends.",
            "The marks are sunk by a hair and let the light through; black everywhere else.",
        ],
        unknown=["depth under the cover", "press travel"],
    )


OFFM = "etched marks: hardly visible dark blue-grey (#2f3339) when off"
pad(
    "key_page",
    "Page key block (up, down)",
    (24.6, 12.6),
    1.9,
    [(22.15 - 22.27, (54.5 + 63.1) / 2 - 58.75, 8.6, True)],
    ["arrow up on the left key, arrow down on the right key: open arrows, line 0.4"],
    [
        ("TOP", "plan and marks"),
        ("T_LEFT", "real block, lit"),
        ("M_SCREEN", "real block close up"),
        ("T_OFF", "marks when off"),
        ("GUIDE9", "what it does"),
    ],
    ["Two keys side by side: up on the left, down on the right."],
    light=dict(colour="#cfd6da", where="the arrows", off=OFFM, colours="white in the renders, cyan and white on real photos"),
)
pad(
    "key_track",
    "Track key block (left, right)",
    (24.6, 12.6),
    1.9,
    [(22.13 - 22.27, 0.0, 8.9, True)],
    ["arrow left on the left key, arrow right on the right key: open arrows, line 0.4"],
    [
        ("TOP", "plan and marks"),
        ("T_LEFT", "real block, lit"),
        ("M_KNOBS", "real block beside the encoders"),
        ("T_OFF", "marks when off"),
        ("GUIDE9", "what it does"),
    ],
    ["Two keys side by side: left and right."],
    light=dict(colour="#cfd6da", where="the arrows", off=OFFM, colours="white in the renders, cyan and white on real photos"),
)
pad(
    "key_record_play",
    "Record and Play key block",
    (24.6, 24.6),
    1.9,
    [(22.25 - 22.28, 127.75 - 128.0, 20.5, False)],
    ["filled disc 4.1 across on the rear key, filled triangle 3.5 x 3.85 on the front key"],
    [
        ("TOP", "plan and marks"),
        ("M_REC", "real block close up"),
        ("BONEDO", "real block, marks when off"),
        ("T_LEFT", "real block, lit"),
        ("T_OFF", "marks when off"),
    ],
    [
        "Record is the rear half, Play the front half.",
        "The disc and the triangle are milky: they stay clearly visible as pale grey-blue (#8f98a5) when off.",
    ],
    light=dict(
        colour="#fa2656",
        where="disc red, triangle green #5dfacf in the renders",
        off="pale grey-blue #8f98a5: milky plastic in the black skin",
    ),
)
pad(
    "key_shift_mode",
    "Shift and Mode key block",
    (24.6, 24.6),
    1.9,
    [(22.25 - 22.28, 169.2 - 169.44, 20.5, False)],
    ["word Shift on the rear key, word Mode on the front key"],
    [
        ("TOP", "plan and words"),
        ("M_SHIFT", "real block close up"),
        ("M_REC", "real block"),
        ("BONEDO", "real block, words lit white"),
        ("T_LEFT", "real block, lit"),
    ],
    ["Shift is the rear half, Mode the front half."],
    light=dict(colour="#7eacf6", where="the words", off=OFFM, colours="blue in the renders, white and cyan on real photos"),
)
STRIP = (228.45, 12.58)
# the silicone has shrunk by 0.45 % against the drawing: ridges and light bars stand 23.89 apart on two real units (24.0 in the render)
SIL = 23.89
real_x = lambda x: round(58.56 + (x - 58.31) * SIL / 24.01, 2)  # place in the render -> place on a real unit
ribs = [real_x(x) for x in [34.2, 46.2] + [70.2 + 24 * i for i in range(7)]]
for id, name, y0, y1, yc, word, more in (
    (
        "key_strip_upper",
        "Upper key strip: Solo / Arm, N key, keys 1 to 8",
        198.2,
        207.1,
        202.69,
        "word Solo / Arm on the first key; the second, narrow key has the maker's sign as an engraved square of 5.6 x 5.6 (blank zone)",
        ["Ten keys in one strip: a wide one (24), a narrow one (12) and eight of 24."],
    ),
    (
        "key_strip_lower",
        "Lower key strip: Mute / Select, keys 9 to 16",
        217.0,
        225.9,
        221.35,
        "word Mute / Select on the first key; the narrow field beside it is blank",
        ["Nine keys and a blank narrow field in one strip, same moulding as the upper one."],
    ),
):
    pad(
        id,
        name,
        STRIP,
        1.9,
        [(x - 124.2, (y0 + y1) / 2 - yc, 8.9, True) for x in ribs],
        [word],
        [
            ("TOP", "plan, ridges and marks"),
            ("M_KEYS", "real strips close up"),
            ("M_LEFT", "left ends, unlit"),
            ("GUIDE17", "strips from above"),
            ("T_CAPS", "right ends, lit"),
            ("T_OFF", "strips when off"),
        ],
        more + ["Every numbered key has a light bar 9.16 x 1.02 across its middle, see part light_bar."],
        extra=dict(
            rib_pitch=photo(
                round(24 * SIL / 24.01, 2),
                "T_TOP+T_CAPS+BONEDO",
                "keys 1 to 8, four photos of two real units read 23.86 to 23.91; the drawing has 24.0",
                0.04,
            ),
            first_rib_x=photo(X(ribs[0]), "T_TOP+BONEDO", "34.52 in the render", 0.15),
            second_rib_x=photo(X(ribs[1]), "T_TOP+BONEDO", "46.52 in the render", 0.15),
            rib_length=photo(8.9, "TOP", tol=0.15),
        ),
        edge=0.3,
        light=dict(colour="#7eacf6", where="the word and the light bars", off=OFFM, colours="any colour (RGB)"),
    )
P.part(
    "light_bar",
    "Light bar of a numbered key",
    "light",
    dict(
        w=photo(9.16, "TOP+BONEDO", tol=0.08),
        d=photo(1.02, "TOP+BONEDO", tol=0.05),
        h=est(0.02, "level with the skin of the key: the black skin is taken off there", 0.02),
    ),
    dims=dict(corner_r=photo(0.5, "TOP+M_KEYS", "round ends", 0.05)),
    look=dict(type="led", style="bar"),
    material="milky silicone, seen where the black skin is taken off",
    colour="#59636d",
    finish="matt; grey-blue when off",
    light=dict(
        colour="#7ee8ff",
        where="whole bar, even, with a small glow on the key",
        off="#59636d",
        colours="RGB, one colour for each key: renders violet, blue, green; real photos green, cyan, white-lilac, pink",
    ),
    detail=["Part of the silicone strip, not a separate piece: 16 bars, one across the middle of each numbered key."],
    refs=[
        ("TOP", "place and size"),
        ("M_KEYS", "real bars close up, lit"),
        ("BONEDO", "real bars, 24 px for each mm"),
        ("T_OFF", "bars when off"),
        ("GUIDE14", "bars lit blue and white"),
    ],
    build=["A rounded bar, level with the key top.", "Lit: emission, slightly brighter in the middle."],
)

# ---- 9. PIECES: rear wall ----------------------------------------------------------------------------------------------------------
c7 = lambda deg, r=3.5: [
    round(r * math.sin(math.radians(deg)), 3),
    round(r * math.cos(math.radians(deg)), 3),
]  # 0 = straight down, y down
PINS = [(-90, 28), (-45, 32), (0, 0), (45, -32), (90, -28)]  # place on the circle, lean of the slot
din = [dict(cyl=[11.53, 8.0], at=[0, 0, -11.0], colour="#2e3033")]
din += [dict(box=[2.6, 3.0, 9.0], at=[0, -5.6, -11.5], cut=True)]
for deg, lean in PINS:
    x, y = c7(deg)
    din += [dict(cyl=[1.65, 6.0], at=[x, y, -8.0], cut=True), dict(box=[0.55, 3.5, 6.0], at=[x, y, -8.0], turn=lean, cut=True)]
din += [
    dict(rz=[[6.975, -4.4], [10.0, -4.4], [10.0, -2.6], [6.975, -2.6], [6.975, -4.4]], colour="#303133"),
    dict(box=[5.5, 3.2, 3.0], at=[0, 7.9, -5.0], cut=True),
    dict(cyl=[19.0, 0.3], at=[0, 0, -11.6], colour="#050506"),
    dict(box=[3.5, 0.35, 5.5], at=[0, 7.75, -8.4], colour="#c3c6c4", metal=True),
]
P.part(
    "din_socket",
    "MIDI socket, 5-pin DIN",
    "socket",
    dict(
        dia=photo(16.8, "REAR+T_REAR", "round hole in the case, all of the socket that is seen", 0.1),
        h=est(12.0, "usual depth of a DIN socket for a board, seen 2.6 deep to its front plate", 3.0),
    ),
    dims=dict(
        front_plate_depth=photo(2.6, "BT+GUIDE26", "flat ring behind the face of the wall", 0.4),
        ring_gap_dia=photo(13.95, "REAR+GUIDE26", "round gap for the plug's shield, outer", 0.08),
        insulator_dia=photo(11.53, "REAR+GUIDE26", "round gap, inner", 0.08),
        pin_circle_dia=photo(7.0, "T_REAR", "five holes, 45 degrees apart, over the lower half", 0.1),
        pin_hole_dia=photo(1.65, "T_REAR", tol=0.1),
        pin_slot_w=photo(0.55, "T_REAR", "slot through every pin hole", 0.1),
        pin_slot_l=photo(3.5, "T_REAR", "3.4 to 3.65", 0.15),
        key_notch_w=photo(2.6, "T_REAR", "notch at the top of the insulator", 0.15),
        key_notch_floor=photo(4.1, "T_REAR", "above the middle", 0.15),
        shield_opening_w=photo(5.5, "T_REAR", "the ring is open at the bottom", 0.3),
        shield_spring_w=photo(3.6, "T_REAR", "bright contact at the bottom", 0.4),
    ),
    look=dict(type="socket", style="din", color="#1b1c1e"),
    profile=dict(
        kind="solids",
        solids=din,
        c="photo",
        src="T_REAR+REAR",
        tol=0.15,
        base="face of the rear wall",
        note="own x to the right and y down as you look at the wall",
    ),
    standard="din_5_pcb_samesky_sds_50j",
    material="black plastic, plated contacts",
    colour="#303133",
    finish="matt dark grey plate and insulator, black gaps, one bright spring contact at the bottom",
    detail=[
        "Real unit: five round pin holes, each with a slot through it. Slot of the bottom hole upright, the pair beside it leans 32 degrees, the outer pair 28 degrees, upper ends toward the middle.",
        "The maker's render shows another make of socket: slots of the outer pair lean 62 degrees, ring closed at the bottom, no spring contact. Follow the photo.",
        "The sockets stand square to the leaning wall: they point 3.98 degrees upward.",
    ],
    refs=[
        ("T_REAR", "three real sockets straight on"),
        ("REAR", "places and sizes"),
        ("M_REAR2", "real sockets from the side"),
        ("GUIDE26", "sockets at 13 px for each mm"),
        ("T_CORNER", "real sockets from low behind"),
    ],
    build=[
        "Hole 16.8 in the wall, flat ring 2.6 deep with a 13.95 hole.",
        "Insulator 11.53 with notch, five pin holes and slots.",
        "Bright spring contact 3.6 wide at the bottom of the gap.",
    ],
    unknown=["depth of the pin contacts"],
)
P.part(
    "usb_c_socket",
    "USB type C socket",
    "socket",
    dict(
        w=photo(8.87, "REAR+T_REAR", "metal shell; 8.94 by the standard drawing", 0.1),
        hgt=photo(3.1, "REAR+T_REAR", "metal shell; 3.16 by the standard drawing", 0.1),
        h=est(7.0, "usual depth of the socket", 1.0),
    ),
    dims=dict(
        inner_w=tp(8.34, "std:usb_c_receptacle", tol=0.05),
        inner_hgt=tp(2.56, "std:usb_c_receptacle", tol=0.05),
        tongue_w=tp(6.7, "std:usb_c_receptacle", tol=0.05),
        tongue_hgt=est(0.7, "usual tongue", 0.1),
        front_below_wall=est(0.5, "the bright rim lies just behind the face of the wall", 0.4),
    ),
    look=dict(type="socket", style="usb_c"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[8.87, 3.1, 7.0], r=1.54, at=[0, 0, -7.5], colour="#c9cccd", metal=True),
            dict(box=[8.34, 2.56, 6.8], r=1.27, at=[0, 0, -7.0], cut=True),
            dict(box=[6.7, 0.7, 5.6], r=0.3, at=[0, 0, -7.0], colour="#191a1c"),
        ],
        c="photo",
        src="REAR+T_REAR",
        tol=0.1,
        base="face of the rear wall",
    ),
    standard="usb_c_receptacle",
    material="steel shell, black tongue",
    colour="#c9cccd",
    finish="bright plated rim, dark inside",
    refs=[
        ("T_REAR", "real socket straight on"),
        ("REAR", "place and size"),
        ("M_REAR1", "real socket from the side"),
        ("GUIDE26", "large picture"),
    ],
    build=["Shell 8.87 x 3.1 with round ends, wall 0.27, in a hole of 9.5 x 3.6.", "Black tongue 6.7 wide in the middle."],
    unknown=["how deep it sits"],
)
P.part(
    "lock_slot",
    "Kensington lock slot",
    "socket",
    dict(
        w=photo(7.5, "T_REAR", "real unit; 6.9 in the render", 0.15),
        hgt=photo(3.6, "T_REAR", "real unit; 3.05 in the render", 0.15),
        h=est(2.6, "wall of the case; dark behind it", 1.0),
    ),
    dims=dict(corner_r=photo(0.9, "T_REAR", "sharp corners in the render", 0.2)),
    look=dict(type="socket", style="kensington"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[9.5, 5.6, 0.4], at=[0, 0, -3.0], colour="#0b0c0e")],
        c="photo",
        src="T_REAR",
        tol=0.15,
        base="face of the rear wall",
    ),
    standard="kensington_slot",
    material="opening in the case, dark plate behind it",
    colour="#0b0c0e",
    finish="black inside, thin light edge",
    refs=[
        ("T_REAR", "real slot straight on"),
        ("M_REAR2", "real slot from the side"),
        ("REAR", "place"),
        ("SPEC", "Kensington lock port"),
    ],
    build=["Opening 7.5 x 3.6 with 0.9 corners through the rear wall, black behind it."],
    unknown=["what lies behind the opening"],
)
coil = [
    [60 * math.cos(t * 0.35) * (1 - 0.003 * t) + 8 * math.sin(t * 0.11), 34 * math.sin(t * 0.35), 2 + 0.11 * t]
    for t in range(0, 84)
]
P.part(
    "usb_cable",
    "Supplied USB cable, type A to type C",
    "cable",
    dict(dia=photo(4.0, "T_OFF", "scaled by the unit beside it", 0.4), h=est(12.0, "height of the tied coil", 4.0)),
    dims=dict(
        length=est(1500, "Thomann and the maker's page say 1.5 m; not seen stretched out", 100),
        plug_a_w=est(12.0, "standard USB A plug", 0.1),
        plug_a_h=est(4.5, "standard USB A plug", 0.1),
        grip_a_w=photo(16.0, "T_OFF", "moulded grip of the A plug", 1.5),
        grip_a_l=photo(27.0, "T_OFF", tol=3.0),
    ),
    look=dict(type="cable"),
    profile=dict(
        kind="solids",
        solids=[
            dict(path=r2(coil), dia=4.0),
            dict(box=[27, 16, 8], r=2, at=[-75, -10, 0]),
            dict(box=[18.75, 12, 4.5], r=0.4, at=[-97, -10, 1.7], colour="#b9bbbd", metal=True),
            dict(box=[22, 11, 6.2], r=2, at=[72, 14, 0]),
            dict(box=[6.6, 8.25, 2.4], r=1.1, at=[86, 14, 1.9], colour="#b9bbbd", metal=True),
        ],
        c="photo",
        src="T_OFF",
        tol=2.0,
        base="desk",
    ),
    material="PVC cable, moulded plugs",
    colour="#121314",
    finish="satin black, small white text on the cable, tied with a black wire",
    refs=[
        ("T_OFF", "the supplied cable beside the unit"),
        ("BONEDO", "the C plug in the rear wall"),
        ("GUIDE9", "USB-C powers the unit"),
    ],
    build=["Loose accessory: a coil of 4 mm cable with an A plug and a C plug. Leave the maker's sign on the grip blank."],
    unknown=["exact plug grips"],
)

# ---- 10. PLACES --------------------------------------------------------------------------------------------------------------------
P.place("upper_case", "case", hw, hd, ZC)
P.place("top_cover", "cover", hw, hd, Z0 - TW, parent="case", note="same moulding as the case: no seam in reality")
P.place("base_tray", "tray", hw, hd, 1.0, parent="case")
P.place("rubber_ring", "ring", hw, hd, 0, parent="tray")
P.place(
    "logo_square",
    "logo_square",
    photo(X(124.45), "BOTTOM", tol=0.2),
    photo(BY(131.75), "BOTTOM", tol=0.3),
    1.0,
    face="bottom",
    parent="tray",
)
P.place(
    "corner_recess",
    "corner_recess",
    photo(242.545, "TOP", tol=0.15),
    photo(PY((RY0 + RY1) / 2), "TOP", tol=0.15),
    0,
    on_top=True,
    parent="case",
)
sx, sy = at(SX, SY)
P.put(
    "screen_lens",
    "screen",
    (sx, sy),
    "display",
    "Screen",
    screen=dict(x=sx, y=sy, w=21.74, d=11.18),
    h=0.0,
    lens=dict(w=28.2, d=17.2, clear_w=23.6, clear_d=12.5),
    manual_ref="1",
)
P.place(
    "oled", "screen_oled", sx, sy, est(-5.5, "surface about 4.2 below the face, glass 1.3 thick", 0.7), on_top=True, parent="case"
)

KX, KY, LY = [58.318 + 23.98 * i for i in range(8)], [28.85, 58.83, 88.81], [38.82, 68.78, 98.76]
for r, (ky, ly) in enumerate(zip(KY, LY), 1):
    for i, kx in enumerate(KX, 1):
        x, y = at(kx, ky, "TOP+LT+RT+FT", "axis of the knob from four renders", 0.08)
        P.put("knob_cap", f"encoder.{r}_{i}", (x, y), f"encoders_row_{r}", f"Encoder row {r}, column {i}", manual_ref="11")
        P.place("knob_hub", f"hub.{r}_{i}", x, y, 0, on_top=True, parent="case")
        lx, ly_ = at(58.33 + 23.98 * (i - 1), ly, "TOP", tol=0.08)
        P.put(
            "led_window",
            f"encoder_led.{r}_{i}",
            (lx, ly_),
            f"encoders_row_{r}",
            f"Lamp of encoder row {r}, column {i}",
            z_base=Z0 - 1.5,
            h=photo(0.0, "T_KNOBS+T_LEFT", "nothing stands out: the window is sunk by 0.3", 0.15),
            sunk_mm=0.3,
            light=("#b05cff", "#5f9bff", "#4df0b0")[r - 1],
        )
SX_ = [58.22 + 24 * i for i in range(8)]
CAPY = [172.73, 131.88, 140.42, 127.05, 164.45, 146.59, 140.06, 155.88]  # as set in the maker's renders
for i, (fx, cy) in enumerate(zip(SX_, CAPY), 1):
    x, y = at(fx, cy, "TOP", "cap as set in the maker's renders", 0.1)
    P.put(
        "fader_cap",
        f"fader.{i}",
        (x, y),
        "faders",
        f"Fader {i}",
        slot=dict(x=X(fx), y0=PY(114.87), y1=PY(182.73), w=3.0, r=1.5),
        scale=dict(
            first_line_y=PY(118.74),
            last_line_y=PY(178.74),
            lines=9,
            pitch_mm=7.5,
            note="printed lines stand between the faders, see the printing",
        ),
        travel_mm=60,
        manual_ref="12",
    )
    P.place(
        "slot_felt",
        f"slot_felt.{i}",
        x,
        photo(PY(148.8), "TOP", tol=0.2),
        est(-1.9, "top of the felt 1.4 below the face", 0.4),
        on_top=True,
        parent="case",
    )
    P.place("fader_lever", f"fader_lever.{i}", x, y, est(-3.5, "comes up through the slit", 2.0), on_top=True, parent="case")

pads = dict(
    key_page=(22.27, 58.75),
    key_track=(22.27, 88.75),
    key_record_play=(22.28, 128.0),
    key_shift_mode=(22.28, 169.44),
    key_strip_upper=(124.2, 202.69),
    key_strip_lower=(124.2, 221.35),
)
for p, (x, y) in pads.items():
    P.place(p, p, *at(x, y, "TOP", "middle of the opening", 0.1), 0, on_top=True, parent="case")
for r, y in ((0, 202.62), (1, 221.27)):
    for i in range(8):
        P.place(
            "light_bar",
            f"light_bar.{8 * r + i + 1}",
            *at(
                58.56 + SIL * i,
                y,
                "T_TOP+T_CAPS+BONEDO",
                "two real units; the render has 58.31 + 24.01 i, 0.25 nearer to the player",
                0.15,
            ),
            photo(PH, "FT", "on the top of the key", 0.07),
            on_top=True,
            parent="key_strip_lower" if r else "key_strip_upper",
        )


def key(id, piece, x, y, w, d, section, name, **kw):
    a, b = at(x, y, "TOP", "middle of the key between the ridges", 0.15)
    P.control_of(
        [piece] if isinstance(piece, str) else piece,
        id,
        (a, b),
        section,
        name,
        "button",
        c="photo",
        src="TOP",
        tol=0.15,
        w=w,
        d=d,
        h=PH,
        style="rubber",
        cap_color=PAD,
        corner_r=0.5,
        **kw,
    )


key(
    "page.up",
    "key_page",
    16.1,
    58.75,
    11.0,
    12.1,
    "left_keys",
    "Page up",
    label="Page",
    cap_icon="arrow_up",
    light="#cfd6da",
    manual_ref="2",
)
key(
    "page.down",
    "key_page",
    28.45,
    58.75,
    11.0,
    12.1,
    "left_keys",
    "Page down",
    cap_icon="arrow_down",
    light="#cfd6da",
    manual_ref="2",
)
key(
    "track.left",
    "key_track",
    16.1,
    88.75,
    11.0,
    12.1,
    "left_keys",
    "Track left",
    label="Track",
    sublabel="Settings",
    cap_icon="arrow_left",
    light="#cfd6da",
    manual_ref="3",
)
key(
    "track.right",
    "key_track",
    28.45,
    88.75,
    11.0,
    12.1,
    "left_keys",
    "Track right",
    cap_icon="arrow_right",
    light="#cfd6da",
    manual_ref="3",
)
key(
    "transport.record",
    "key_record_play",
    22.28,
    121.8,
    24.1,
    11.0,
    "left_keys",
    "Record",
    cap_icon="record",
    light="#fa2656",
    manual_ref="4",
)
key(
    "transport.play",
    "key_record_play",
    22.28,
    134.25,
    24.1,
    11.0,
    "left_keys",
    "Play",
    cap_icon="play",
    light="#5dfacf",
    manual_ref="5",
)
key("shift", "key_shift_mode", 22.28, 163.2, 24.1, 11.0, "left_keys", "Shift", cap_text="Shift", light="#7eacf6", manual_ref="6")
key(
    "mode",
    "key_shift_mode",
    22.28,
    175.7,
    24.1,
    11.0,
    "left_keys",
    "Mode",
    cap_text="Mode",
    label="Edit",
    light="#7eacf6",
    manual_ref="7",
)
key(
    "solo_arm",
    "key_strip_upper",
    22.05,
    202.69,
    23.6,
    12.08,
    "key_row_1",
    "Solo / Arm",
    cap_text="Solo / Arm",
    label="DAW Control",
    light="#7eacf6",
    manual_ref="8",
)
key("n_key", "key_strip_upper", 40.5, 202.69, 10.6, 12.08, "key_row_1", "Novation key (no function yet)", manual_ref="10")
key(
    "mute_select",
    "key_strip_lower",
    22.05,
    221.35,
    23.6,
    12.08,
    "key_row_2",
    "Mute / Select",
    cap_text="Mute / Select",
    label="DAW Mixer",
    light="#7eacf6",
    manual_ref="9",
)
for r, (y, piece) in enumerate(((202.69, "key_strip_upper"), (221.35, "key_strip_lower"))):
    for i in range(8):
        n = 8 * r + i + 1
        key(
            f"key.{n}",
            [piece, f"light_bar.{n}"],
            58.45 + 23.88 * i if i < 7 else 226.25,
            y,
            22.5 if i < 7 else 23.7,
            12.08,
            f"key_row_{r + 1}",
            f"Key {n}",
            label=str(n),
            light="#7ee8ff",
            light_bar=dict(w=9.16, d=1.02, dy=-0.07 if r == 0 else -0.08),
            manual_ref="13",
        )


def rear(part, id, x, h, name, **kw):
    P.put(
        part,
        id,
        (photo(X(x), "REAR+GUIDE26", tol=0.15), photo(RZ(h), "REAR+GUIDE26", tol=0.2)),
        "rear",
        name,
        face="rear",
        face_y=round(RY(h), 3),
        tilt_deg=round(-math.degrees(A), 2),
        **kw,
    )


rear("lock_slot", "rear.lock", 17.4, -6.5, "Kensington lock slot")
rear("din_socket", "rear.midi_in", DIN["inn"], -12.15, "MIDI In", label="In")
rear("din_socket", "rear.midi_out", DIN["out"], -12.15, "MIDI Out", label="Out")
rear("din_socket", "rear.midi_out2", DIN["out2"], -12.15, "MIDI Out 2 / Thru", label="Out 2 / Thru")
rear("usb_c_socket", "rear.usb", 103.25, -20.4, "USB-C, data and power", label="USB")
P.place("usb_cable", "usb_cable", est(hw, "loose in the box", 100), est(DP + 90, "loose in the box", 100), 0, shown=False)

# ---- 11. PRINTING ------------------------------------------------------------------------------------------------------------------
FONT = dict(font="geometric sans, round o, one-storey a (near Avenir Medium or Brandon Text Medium)")


def letters(t, box, **kw):
    """a word: the box round its letters, and the height of a capital (the box is taller when a letter hangs below the line)"""
    P.text(t, box.rect, box.src, size_mm=box.h, text_size=round(box.h / 0.716, 2), **{**dict(color=WHITE), **FONT, **kw})


def word(t, x0, y0, x1, y1, cap=2.0, real=(0.0, 0.0), tol=0.25, **kw):
    """x0..y1 read in the maker's render; real = how far the same word lies from there on two real units (their mean), + right, + to the player"""
    src = "TOP+T_TOP+BONEDO" if any(real) else "TOP"
    letters(t, Box(x0 + real[0], y0 + real[1], x1 + real[0], y1 + real[1], cap, src), tol=tol, **kw)


word("Page", 19.5, 48.7, 25.1, 51.2, real=(-0.42, -0.10))
word("Track", 19.2, 78.6, 25.1, 80.6, real=(-0.48, -0.14))
SET = (-0.50, -0.19)
word("Settings", 17.5, 96.85, 27.15, 99.5, real=SET)
mark = lambda pts, **kw: P.print(
    "printed_line",
    [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
    "TOP",
    points=[[round(a, 3), round(b, 3)] for a, b in pts],
    **kw,
)
line_ = lambda pts, real=(0.0, 0.0): [[X(a + real[0]), PY(b + real[1])] for a, b in pts]
mark(line_([[15.27, 95.9], [15.27, 98.03], [16.6, 98.03]], SET), line_mm=0.34, color=WHITE, what="corner mark left of Settings")
mark(line_([[29.33, 95.9], [29.33, 98.03], [28.0, 98.03]], SET), line_mm=0.34, color=WHITE, what="corner mark right of Settings")
word("Edit", 20.1, 184.0, 24.5, 186.0, real=(-0.71, -0.34))
word("DAW Control", 14.5, 211.0, 30.0, 213.0, real=(-0.85, -0.36))
word("DAW Mixer", 15.6, 230.0, 29.0, 231.95, real=(-0.92, -0.31))
NUM = [(0.50, -0.35), (0.45, -0.28), (0.39, -0.22), (0.34, -0.12), (0.27, -0.03), (0.21, -0.05), (0.23, -0.08), (0.24, -0.04)]
NUM += [(0.45, -0.54), (0.41, -0.53), (0.34, -0.47), (0.27, -0.39), (0.22, -0.31), (0.20, -0.25), (0.17, -0.18), (0.12, -0.11)]
# left and right end of every number as read in the render
NX = [
    (57.88, 58.55),
    (81.65, 82.90),
    (105.74, 106.91),
    (129.69, 130.96),
    (153.76, 154.88),
    (177.68, 178.97),
    (201.72, 202.87),
    (225.74, 226.96),
]
NX += [
    (57.68, 58.93),
    (81.12, 83.64),
    (105.11, 107.24),
    (129.09, 131.64),
    (153.13, 155.66),
    (177.13, 179.68),
    (201.17, 203.62),
    (225.16, 227.69),
]
for i, (a, b) in enumerate(NX):
    y = 212.05 if i < 8 else 230.89
    word(str(i + 1), a, y - 0.94, b, y + 0.94, 1.88, real=NUM[i], tol=0.3)
for i in range(7):
    for j in range(9):
        x, y, a = 70.31 + 24 * i, 118.74 + 7.5 * j, 3.0 if j % 2 == 0 else 2.0
        mark(line_([[x - a, y], [x + a, y]]), line_mm=0.44, color=WHITE, what="fader scale")
P.brand([X(8.3), PY(5.4), X(68.75), PY(9.3)], "TOP", "product name in white, heavy and light letters with a small raised XL")
P.brand([X(237.25), PY(3.8), X(247.75), PY(14.8)], "TOP", "raised maker's mark in the corner recess")
LIT = dict(level=PH + 0.02)
sym = dict(color="#cfd6da", line_mm=0.42, tol=0.25, **LIT)
mark(line_([[14.17, 59.9], [16.02, 57.85], [17.87, 59.9]], (0.2, 0.0)), what="arrow up", **sym)
mark(line_([[26.6, 57.9], [28.45, 59.95], [30.3, 57.9]], (-0.25, -0.25)), what="arrow down", **sym)
mark(line_([[17.0, 86.95], [14.98, 88.83], [17.0, 90.7]], (0.3, -0.13)), what="arrow left", **sym)
mark(line_([[27.5, 86.95], [29.52, 88.83], [27.5, 90.7]], (-0.12, -0.22)), what="arrow right", **sym)
rx, ry_, px_, py_ = (
    22.28 + 0.16,
    121.85 - 0.25,
    22.15 + 0.23,
    134.28 - 0.77,
)  # disc and triangle: render plus the mean shift of two real units
P.print(
    "printed_dots",
    [X(rx - 2.05), PY(ry_ - 2.05), X(rx + 2.05), PY(ry_ + 2.05)],
    "TOP+T_TOP+BONEDO",
    tol=0.25,
    points=[[X(rx), PY(ry_)]],
    dot_mm=4.1,
    color="#fa2656",
    what="record: filled disc",
    **LIT,
)
P.print(
    "printed_text",
    [X(px_ - 1.75), PY(py_ - 1.93), X(px_ + 1.75), PY(py_ + 1.93)],
    "TOP+T_TOP+BONEDO",
    tol=0.4,
    text="▶",
    size_mm=3.85,
    text_size=5.4,
    color="#5dfacf",
    what="play: filled triangle",
    **LIT,
)
blue = dict(color="#7eacf6", **LIT)
word("Shift", 19.67, 162.5, 24.75, 164.6, real=(0.2, -0.37), **blue)
word("Mode", 18.9, 174.75, 25.6, 176.7, 1.95, real=(0.2, -0.9), **{**blue, "tol": 0.4})
word("Solo / Arm", 16.1, 202.0, 28.5, 204.0, real=(-0.16, -0.55), **blue)
word("Mute / Select", 14.5, 220.7, 30.0, 222.7, real=(-0.05, -0.4), **blue)
P.brand(
    [X(37.65), PY(200.0), X(43.25), PY(205.6)],
    "T_TOP+BONEDO+M_LEFT",
    "maker's sign engraved in the narrow key, square of 5.6",
    level=PH + 0.02,
)
rword = lambda t, x0, x1, h0=-25.2, h1=-23.2, **kw: letters(t, Box(x0, h0, x1, h1, 2.0, "REAR", rear=True), face="rear", **kw)
rword("USB", 105.7, 100.8)
rword("Out 2 / Thru", 89.5, 75.0, -25.35, -23.05)
rword("Out", 63.83, 59.5)
rword("In", 42.2, 40.25)
P.print(
    "printed_icon",
    [X(16.0), RZ(-13.0), X(18.4), RZ(-9.5)],
    "REAR",
    face="rear",
    icon="padlock",
    color=WHITE,
    note="solid white padlock 2.4 x 3.5 with a cut-out letter K: leave the letter out",
)
P.brand([X(133.0), RZ(-19.8), X(241.5), RZ(-7.5)], "REAR", "maker's name in white, about 108 x 12", face="rear")

# ---- 12. PROOF AND WORDS -----------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note=open(f"{P.raw}/work/flat-note.txt").read().strip() if os.path.exists(f"{P.raw}/work/flat-note.txt") else "",
    )
for key_, file in (
    ("TOP", "cam-top"),
    ("LT", "cam-lt"),
    ("RT", "cam-rt"),
    ("FT", "cam-ft"),
    ("BT", "cam-bt"),
    ("FRONT", "cam-fr"),
    ("REAR", "cam-re"),
    ("END_L", "cam-le"),
    ("END_R", "cam-ri"),
    ("BOTTOM", "cam-bo"),
    ("T_LEFT", "cam-r75"),
    ("T_KNOBS", "cam-r84"),
    ("T_CAPS", "cam-r74"),
    ("T_TOP", "cam-r60"),
    ("M_CAPS", "cam-6vp"),
    ("M_SHIFT", "cam-ktu"),
    ("BONEDO", "cam-bon"),
):
    if os.path.exists(f"{P.raw}/work/{file}.json"):
        P.camera_file(key_, f"work/{file}.json")
P.gaps = [
    "Inside: no open unit, circuit board or repair picture was found; wall thickness, light guides, encoder and fader makers and the screws are not known. The guide lists one flat cable (40 ways, 0.5 mm pitch, 36 mm long) as a spare part.",
    "Published height 43 mm 'including knob caps' is not the height above the desk: rear wall 27.12 plus knob 15.78 makes 42.9, square to the top face. On the desk the highest knob stands 47.1 high, the rear edge 33.0, the front edge 16.45.",
    "The maker's renders and real units differ in small things, the packet follows the real unit: lamp windows 3.4 x 1.7 and sunk 0.3 (render 3.15 x 1.36, level), lock slot 7.5 x 3.6 with round corners (render 6.9 x 3.05, sharp), another make of DIN socket (ring open at the bottom with a bright spring contact, other lean of the pin slots), thinner gaps round the keys, a larger clear field over a deeper screen, black felt in the fader slots.",
    "White print and lit marks are placed as on two real units (Thomann's and bonedo's, solved on the openings of the case): against the maker's render the words of the left column lie 0.4 to 0.9 to the left, the key numbers 0.1 to 0.5 to the right, the key marks and light bars 0.1 to 0.9 toward the rear. The two units differ from each other by up to 0.4, the fader scale by 0.7 (Thomann -0.1, bonedo +0.6): the scale is kept as in the render.",
    "On the unit Thomann photographed the white words on the rear sit 0.3 to 0.4 mm to the side of the openings against the render: tolerance of the pad print. The places given are those of the render.",
    "The user guide v2.0 shows on p.19 the rear of the smaller Launch Control 3 (250 x 122 mm), not of this unit: not used.",
    "Fader caps are placed as in the maker's renders (all at different heights); on the shop photos all stand at the lower end with their white line on the last scale line.",
    "Spare parts: knob cap FFMB002415 and fader cap FFMB002414 are listed in the guide; no spare part shop with pictures of the single pieces was found.",
    "Maker's name, product name and the corner mark are blank zones; the padlock on the rear carries a lock maker's letter, also left out.",
    "Hidden under other pieces and therefore estimates: hole under the knobs, outline of the dust strips (piece slot_felt: only the 3.0 x 67.8 of the slot are seen, they run on under the cover at all four sides), lever of the faders, depth of the lamp windows and keys, thickness of the screen window.",
]
P.brief = dict(
    summary="A flat, matt charcoal wedge, 250 x 239 mm, 33 mm high at the rear and 16.5 at the front, with 24 smooth endless knobs, eight 60 mm faders, black silicone key blocks with lit marks and a small OLED at the top left.",
    start_from="No measured twin. Key silicone, matt case and rubber frame are close to the Launchpad X and Launchpad Pro MK3 packets of the same maker.",
    new_shapes=[
        "Smooth cone knob without pointer: 11.84 at the foot, 10.74 at the top, 15.78 high, floating 0.81 above the face, top edge 0.88 round.",
        "Fader cap like a bow tie: trapezoid from the front, hollow front and rear faces, hollow top, white line over the top and down both ends.",
        "Key blocks of one silicone piece with a round ridge between the keys, 0.4 above the face, with a hairline gap.",
        "One-piece rubber frame as the only foot: a trapezoid with a bevel that fades out toward the front.",
        "Corner recess 0.47 deep that runs from the top down the right wall.",
        "Everything on the top leans 3.98 degrees; the sockets in the rear wall point 3.98 degrees upward.",
    ],
)
P.play = [
    "Screen: shows the name and the value of the control you move, modes and settings.",
    "Page up / down: move through encoder pages; in the settings menu they find a setting. Lit when there is a further page.",
    "Track left / right: move through the tracks of the DAW; held together for 300 ms in a Custom Mode they open Settings.",
    "Record: switches recording in the DAW on and off.",
    "Play: starts and stops the DAW.",
    "Shift: held, gives second functions and shows a control's value without changing it; pressed twice it latches.",
    "Mode: chooses DAW Control, DAW Mixer or a Custom Mode with the 16 keys (the chosen one is white, the others blue); with Shift it opens Edit.",
    "Solo / Arm: switches the upper key row between Solo and Arm.",
    "Mute / Select: switches the lower key row between Mute and Select.",
    "Novation key: no function yet.",
    "Encoders: 24 endless encoders in three rows of eight, each with an RGB lamp in front of it. Rows 1 and 2 control plugins or sends, row 3 pan or transport.",
    "Faders 1 to 8: volume of eight tracks or free MIDI messages, 60 mm travel.",
    "Keys 1 to 16: Solo or Arm (upper row), Mute or Select (lower row), modes while Mode is held, or free MIDI messages.",
    "Rear: USB-C for data and power, MIDI In, Out and Out 2 / Thru, lock slot. There is no power switch.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
