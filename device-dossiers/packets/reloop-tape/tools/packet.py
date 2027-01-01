"""Reloop Tape (the first one, article 227739) packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder /home/user/raw/reloop-tape/ (see fetch.py of the kit).

Directions: the recorder lies flat, its A side up. x = the long side (103 mm) from the left end, y = the short side (65 mm) from the rear edge
toward the player, z = the thickness (16.2 mm) above the desk; z 0 is the smooth plate of the B side's trapezoid. The edge with the trapezoid,
USB, THRU and INPUT is the FRONT. Right end: ground screw, PHN/LINE, 192/320, DC IN. Left end: one raised block, nothing else. Rear: plain.
The B side is written as it looks from below with the trapezoid toward you: u = 103 - x.

The best source is hidden in the shop copy of the manual (Full Compass): under its numbers lie three straight computer views of the unit, 1440 px wide
(13.4 px per mm), one from above, one onto the front, one onto the right end. Their outlines measure 107.4 x 65.5 x 16.2 mm, exactly the size in
the manual. Read with sub-pixel edges, good to about 0.1 mm. The printed sheets come from the photos."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "reloop-tape"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
MAN = "manual/18245-TAPEInstructionManual.pdf"
P.source("TOP_D", MAN, page=1, title="Manual p.1: straight computer view of the A side, 1440 px", tag="drw", tol=0.1)
P.source(
    "FRONT_D",
    MAN,
    page=1,
    title="Manual p.1: straight computer view of the front with USB, THRU and INPUT, 1440 px",
    tag="drw",
    tol=0.1,
)
P.source("RIGHT_D", MAN, page=1, title="Manual p.1: straight computer view of the right end, 877 px high", tag="drw", tol=0.1)
P.source(
    "SPEC",
    "manual/Reloop-227739_Reloop_IM.pdf",
    page=1,
    title="Manual p.1: technical data, box contents, names of the 12 numbered parts",
)
P.source(
    "PAGE", url="https://www.reloop.com/reloop-tape", title="Maker's product page: 103 x 65 x 14 mm, 59 g, contents", kind="page"
)
P.source(
    "TP",
    "reloop_227739_Reloop_TP.jpg",
    title="Maker's studio photo: A side straight on, C60 sheet, 11.2 px per mm",
    tag="photo",
    tol=0.15,
)
P.source(
    "PP",
    "reloop_227739_Reloop_PP.jpg",
    title="Maker's studio photo: A side and right end, C60 sheet, lamps lit",
    tag="photo",
    tol=0.25,
)
P.source("FR", "reloop_227739_Reloop_FR.jpg", title="Maker's studio photo: front, 23 px per mm", tag="photo", tol=0.2)
P.source(
    "BA",
    "reloop_227739_Reloop_BA.jpg",
    title="Maker's studio photo: right end with ground screw, switches and DC IN",
    tag="photo",
    tol=0.2,
)
P.source(
    "AB1",
    "reloop_227739_Reloop_AB1.jpg",
    title="Maker's studio photo from the front right corner, white sheet, lamps lit",
    tag="photo",
    tol=0.25,
)
P.source(
    "AB2", "reloop_227739_Reloop_AB2.jpg", title="Maker's studio photo: B side, white and green sheet", tag="photo", tol=0.25
)
P.source("AB3", "reloop_227739_Reloop_AB3.jpg", title="Maker's studio photo: B side, blue C90 sheet", tag="photo", tol=0.25)
P.source("AB4", "reloop_227739_Reloop_AB4.jpg", title="Maker's studio photo: B side, black C60 sheet", tag="photo", tol=0.25)
P.source(
    "BLUE",
    "djworx_Reloop_Tape_Blau.jpg",
    title="Maker's studio photo (DJWORX copy, 2048 px): A side, blue C90 sheet",
    tag="photo",
    tol=0.25,
)
P.source("T_BOX", "bonedo_Reloop_Tape_02-2048x1205.jpg", title="Test photo (Bonedo): all that is in the box")
P.source("T_PACK", "bonedo_Reloop_Tape_01-2048x1205.jpg", title="Test photo (Bonedo): the pack")
P.source(
    "T_SHEET",
    "bonedo_Reloop_Tape_03-2048x1205.jpg",
    title="Test photo (Bonedo): the loose C60 sheets on their backing, one lamp hole pulled out",
)
P.source(
    "T_TOP",
    "bonedo_Reloop_Tape_04-2048x1205.jpg",
    title="Test photo (Bonedo): real unit, A side straight on, white sheet, lamps off",
    tag="photo",
    tol=0.3,
)
P.source(
    "T_END",
    "bonedo_Reloop_Tape_07_korr-2048x1205.jpg",
    title="Test photo (Bonedo): real unit from its right end",
    tag="photo",
    tol=0.3,
)
P.source(
    "T_LEFT",
    "bonedo_Reloop_Tape_09a_korr-2048x1205.jpg",
    title="Test photo (Bonedo): real unit from the front left corner: left end, parting line, sockets",
    tag="photo",
    tol=0.3,
)
P.source(
    "T_GND",
    "bonedo_Reloop_Tape_10-2048x1205.jpg",
    title="Test photo (Bonedo): ground lug of the cable under the screw, mains plug in DC IN",
)
P.source("T_PLUG", "bonedo_Reloop_Tape_12-2048x1205.jpg", title="Test photo (Bonedo): plugs in INPUT and DC IN")
P.source("T_STICK", "bonedo_Reloop_Tape_13-2048x1205.jpg", title="Test photo (Bonedo): USB stick and plugs in place")
P.source(
    "W_USB", "djworx_reloop-tape_11.jpg", title="Test photo (DJWORX): close-up of the USB socket and the pattern of the case"
)
P.source("W_HAND", "djworx_DSC02250.jpg", title="Show photo (DJWORX, October 2012): in the hand, C60 sheet")

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W = pub(103.0, "PAGE", "width of the case without the ground screw; sets the scale of the views")
D = pub(65.0, "PAGE", "their depth; the view gives 65.0 with the same scale")
H = drw(14.85, "RIGHT_D", "face of the A side above the B side's plate", 0.1)
FOOT = 0.0
FACE_B, PART = drw(1.35, "RIGHT_D", "face of the B side", 0.1), drw(8.10, "RIGHT_D", "parting line of the two halves", 0.1)
TOP_T, TOP_P = drw(16.10, "FRONT_D", "top of the A trapezoid", 0.1), drw(16.20, "FRONT_D", "smooth plate on the A trapezoid", 0.1)
FOIL = photo(
    -0.5,
    "AB1",
    "level of the sheet left free when the camera is solved from wells, sockets, lamps and window: 14.32 here, 14.44 in the PP photo, 14.53 on the blue sheet; the A face is 14.85",
    0.2,
)

P.identity = dict(
    brand="Reloop",
    model="Tape",
    maker="Global Distribution GmbH & Co. KG",
    category="standalone pocket recorder (other)",
    kind="USB mixtape recorder in the shape of a compact cassette",
    decks=0,
    mixer_channels=0,
    year_released=tp(2013, "W_HAND", "shown October 2012, tested by DJ TechTools in February 2013; our list said 2014"),
    status="discontinued",
    colours=["black, with three sets of sheets: white and green (on the unit when it is unpacked), black and red C60, blue C90"],
    maker_article="227739",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(3.0, "TOP_D", "corner of the outline", 0.15),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(16.2, "SPEC", "manual: 16.2 over both trapezoids; the product page says 14"),
        weight_kg=pub(0.059, "PAGE", "manual: 0.06 kg"),
        width_over_ground_screw_mm=pub(
            107.4, "SPEC", "manual: 107.4 x 65.5 x 16.2 mm, over the screw, the left block and the jack rings"
        ),
    ),
    measured=dict(
        height_over_both_trapezoids=drw(16.2, "RIGHT_D", "over both smooth plates", 0.1),
        thickness_between_the_faces=drw(13.5, "RIGHT_D", "A face to B face", 0.1),
        depth_over_the_jack_rings=drw(65.5, "TOP_D", "rings stand 0.5 out of the front", 0.1),
        width_over_block_and_screw=drw(107.5, "TOP_D", "block 1.05 out on the left, screw 3.5 on the right", 0.1),
        parting_line_above_desk=PART,
    ),
    feet=dict(count=0, note="no feet; on a desk the unit rests on the B side's trapezoid and leans back by about 1.6 degrees"),
    engine=dict(
        body_color="#1b1b1d",
        face_color="#1d1d1e",
        top_color="#1f1f20",
        legend_color="#f4f4f4",
        top_roughness=0.38,
        body_roughness=0.28,
        top_metalness=0.0,
        edge_round_mm=0.2,
    ),
)
P.materials = [
    dict(
        part="case halves",
        material="ABS (est)",
        finish="faces satin with a fine raised pattern, sides and flanks smooth and glossy",
        color="#1b1b1d",
        src="T_LEFT",
    ),
    dict(part="hubs and record key", material="plastic", finish="smooth, glossy hubs, satin key", color="#161617", src="TP"),
    dict(part="sheets", material="printed plastic film, self-adhesive", finish="semi-matt", color="#20201e", src="T_SHEET"),
    dict(part="lamp lenses", material="milky plastic", finish="white when off", color="#e0e4e1", src="TP"),
    dict(
        part="ground screw and plate", material="steel, nickel-plated", finish="bright, brushed plate", color="#c9c8c4", src="BA"
    ),
    dict(part="case screws", material="steel, blackened", finish="semi-gloss", color="#1c1c1e", src="TP"),
]
P.specs = dict(
    power="mains adapter DC 5 V 1 A 5 W with changeable plugs; no battery",
    recording="MP3 192 or 320 kbps on a USB stick or hard disk",
    inputs="phono -50 dB or line 0 dB on one 3.5 mm stereo socket; THRU 3.5 mm stereo",
    weight_kg=pub(0.059, "PAGE"),
    in_the_box="unit, recording cable (RCA to 3.5 mm stereo plug with ground wire), mains adapter with three plug heads (EU, UK, US), two loose sheet sets beside the one on the unit, manual",
)
P.io = [
    dict(panel="front", what="USB type A socket for sticks and hard disks", count=1),
    dict(panel="front", what="3.5 mm stereo socket THRU", count=1),
    dict(panel="front", what="3.5 mm stereo socket INPUT (phono or line)", count=1),
    dict(panel="right", what="DC IN 5 V", count=1),
    dict(panel="right", what="ground screw GND", count=1),
]
P.check("width over the left block and the ground screw, 1440 px at 13.394 px per mm", 107.51, 107.4, "SPEC", 0.5)
P.check("depth of the case in the view, scale from the 103 mm width", 64.98, 65.0, "PAGE", 0.5)
P.check("depth over the jack rings, 877 px", 65.48, 65.5, "SPEC", 0.5)
P.check("thickness over both trapezoids, 218 px", 16.28, 16.2, "SPEC", 1.0)

# ---- helpers ---------------------------------------------------------------------------------------------------------------------
r2 = lambda v: round(float(v), 3)
CX, CY = 51.5, 32.5  # middle of the case; the pieces' own zero
at = lambda x, y, z: [r2(x) - CX, r2(y) - CY, r2(z)]


def rrect(w, d, r, cx=0.0, cy=0.0, n=6):
    """rounded rectangle as a list of points, y toward the player"""
    out = []
    for qx, qy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append([r2(cx + qx * (w / 2 - r) + r * math.cos(a)), r2(cy + qy * (d / 2 - r) + r * math.sin(a))])
    return out


def circle(cx, cy, dia, n=40):
    return [
        [r2(cx + dia / 2 * math.cos(2 * math.pi * i / n)), r2(cy + dia / 2 * math.sin(2 * math.pi * i / n))] for i in range(n)
    ]


def flank(p, q, up, big=40.0, deep=14.0):
    """a block that cuts away all that lies outside the plane through p, q (foot line) and up (a point of the upper edge)"""
    a, b = [q[i] - p[i] for i in range(3)], [up[i] - p[i] for i in range(3)]
    n = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    m = [(p[i] + q[i]) / 2 for i in range(3)]
    s = math.sqrt(sum(v * v for v in n))
    n = [v / s for v in n]
    if n[0] * (m[0] - CX) + n[1] * (m[1] - 57) < 0:  # outward = away from the middle of the trapezoid
        n = [-v for v in n]
    return dict(box=[big, big, deep], at=at(*m), axis=[r2(v) for v in n], cut=True)


# the trapezoid: foot line on the face, upper edge 1.17 higher and 0.85 further in, rounded 0.2; corners r 1.6 at the foot, 0.77 above
FOOT_T = [[16.64, 64.60], [19.45, 49.99], [21.02, 48.69], [81.97, 48.69], [83.54, 49.99], [86.35, 64.60]]
EDGE_T = [[17.49, 64.56], [20.26, 50.15], [21.02, 49.52], [81.97, 49.52], [82.72, 50.15], [85.49, 64.56]]


def trapezoid(z0, up):
    """the trapezoid of one side as solids: z0 = the face it stands on, up = +1 for the A side, -1 for the B side"""
    z = lambda h: r2(z0 + up * h)
    low, high = min(z(0), z(1.25)), max(z(0), z(1.25))
    out = [dict(box=[69.71, 16.12, r2(high - low)], at=at(51.495, 48.69 + 8.06, low))]
    p = lambda q, h: (q[0], q[1], z(h))
    out.append(flank(p([16.64, 64.60], 0), p([19.45, 49.99], 0), p([17.49, 64.56], 1.17)))
    out.append(flank(p([86.35, 64.60], 0), p([83.54, 49.99], 0), p([85.49, 64.56], 1.17)))
    out.append(flank(p([21.02, 48.69], 0), p([81.97, 48.69], 0), p([21.02, 49.52], 1.17), big=90))
    for cx, s in ((21.02, -1), (81.97, 1)):  # the two rounded corners as flat cuts that touch the cone
        for a in (22, 45, 68):
            u = (s * math.sin(math.radians(a)), -math.cos(math.radians(a)))
            t = (-u[1], u[0])
            f, g = [cx + 1.6 * u[0], 50.29 + 1.6 * u[1]], [cx + 0.77 * u[0], 50.29 + 0.77 * u[1]]
            out.append(flank(p(f, 0), (f[0] + t[0], f[1] + t[1], z(0)), p(g, 1.17), big=12, deep=5))
    return out


HOLES = [
    ("round", 27.23, 61.08, 4.70),
    ("round", 75.76, 61.08, 4.70),
    ("square", 37.40, 59.52, 4.10, 3.60),
    ("square", 65.64, 59.52, 3.50, 3.60),
]
PLATE = [[22.56, 64.08], [24.09, 56.18], [78.83, 56.18], [80.36, 64.08]]  # smooth plate on the trapezoid
WELLS = [(2.93, 2.96), (51.42, 2.96), (99.92, 2.96), (2.93, 61.90), (99.92, 61.90), (51.40, 54.37)]
MID = [51.50, 29.30, 59.03, 17.01]  # the raised field that carries both hubs and the key: middle, width, depth
HUBS = [(30.50, 29.30), (72.49, 29.30)]
HOLE_DEEP = est(1.2, "dark floor seen in the flat holes of the test photos", 0.6)
WELL_DIA = photo(3.95, "AB1", "best round on six rims in the solved picture; bright rim on TP 4.05", 0.15)
WELL_DEEP = est(6.0, "the screw heads sit deep in the wells, below half the case in the angled photos", 2.0)
REC_DEEP = est(0.75, "depth of the label recess: sheet 0.5 below the face (measured), film and glue about 0.25", 0.3)

HUB_SINK = 1.0  # the hub sits in a square pocket that goes this far below the floor of the label recess (est; its lower end is never seen)


def side_a(z):  # all that is cut out of the A half; z = height above the desk
    cut = [
        dict(box=[86.98, 38.99, 5], r=2.0, at=at(51.46, 26.18, float(H) - float(REC_DEEP)), cut=True),
        dict(inset=[[0.7, 0], [0, 0.45], [0, 3]], w=88.39, d=40.39, r=2.71, at=at(51.46, 26.18, float(H) - 0.45), cut=True),
        dict(box=[17.2, 12.2, 9], r=1.6, at=at(51.50, 29.30, 11.5), cut=True),
    ]
    cut += [dict(box=[16.1, 16.1, 5], r=1.55, at=at(x, y, float(H) - float(REC_DEEP) - HUB_SINK), cut=True) for x, y in HUBS]
    cut += [dict(cyl=[float(WELL_DIA), 12], at=at(x, y, (TOP_T if y == 54.37 else H) - WELL_DEEP), cut=True) for x, y in WELLS]
    for q in HOLES:
        s = dict(cyl=[q[3], 5]) if q[0] == "round" else dict(box=[q[3], q[4], 5], r=1.2)
        cut.append(dict(s, at=at(q[1], q[2], float(TOP_P) - float(HOLE_DEEP)), cut=True))
    return cut


WALL = 1.8
# ---- 3. pieces -------------------------------------------------------------------------------------------------------------------
TEXTURE = [
    "The satin fields of both faces carry a fine raised pattern: small upright rectangles in straight rows, pitch 0.845 mm across and deep "
    "(measured on the straight studio photo over 40 to 75 repeats; the computer view in the manual shows it coarser, at 1.0 mm), each about 0.5 x 0.6 mm "
    "and about 0.05 mm high (est). Rows and columns run on through the whole face, also on the trapezoid.",
    "The pattern stops 0.6 mm before the outer edge, 0.6 mm before the label recess, round every screw well (smooth ring to dia 5.6) and at the flank of "
    "the trapezoid. Smooth without pattern: the plate with the four holes, the 6.5 mm square with the letter, all side walls.",
]
# openings in the walls, as [x0, x1, z0, z1] on the front and [y0, y1, z0, z1] on the right end
USB_HOLE = [28.65, 43.35, 4.85, 12.15]
GND_HOLE = [37.95, 47.00, 3.85, 11.35]
SW_HOLES = [[18.15, 22.89, 8.61, 11.20], [28.61, 33.37, 8.61, 11.20]]
JACKS = [(61.00, 9.85), (77.00, 9.85)]
DC_AT = (10.53, 8.62)
STEP_L, STEP_R = (56.19, 81.81), 9.85  # tongue of the lower half between the jacks
TONG_R = (6.02, 42.0, 8.65)  # low tongue on the right end, from the step near the rear to the ground screw


def front_cut(b, deep, bevel=0.0):
    x0, x1, z0, z1 = b
    v = bevel
    q = (
        [[x0 + v, z0], [x1 - v, z0], [x1, z0 + v], [x1, z1 - v], [x1 - v, z1], [x0 + v, z1], [x0, z1 - v], [x0, z0 + v]]
        if v
        else [[x0, z0], [x1, z0], [x1, z1], [x0, z1]]
    )
    return dict(pts=[[r2(x - CX), r2(z)] for x, z in q], d=2 * deep, at=[0, 32.5, 0], cut=True)


def right_cut(b, deep):
    y0, y1, z0, z1 = b
    return dict(
        pts=[[r2(y - CY), r2(z)] for y, z in ((y0, z0), (y1, z0), (y1, z1), (y0, z1))],
        d=2 * deep,
        turn=90,
        at=[51.5, 0, 0],
        cut=True,
    )


def wall_cuts(upper):
    out = [front_cut(USB_HOLE, 14.0, 1.1), right_cut(GND_HOLE, 3.0)]
    out += [dict(cyl=[5.25, 12], at=[r2(x - CX), 21.5, z], axis=[0, 1, 0], cut=True) for x, z in JACKS]
    out += [dict(cyl=[4.25, 10], at=[42.5, r2(DC_AT[0] - CY), DC_AT[1]], axis=[1, 0, 0], cut=True)]
    if upper:
        out += [right_cut(b, 2.2) for b in SW_HOLES]
    return out


# the raised blocks on both ends: [x, y] seen from above; the parting line runs through them
BLOCK_L = [[0.3, 41.65], [0, 41.70], [-1.05, 42.85], [-1.05, 58.00], [0, 59.30], [0.3, 59.45]]
BLOCK_R = [[102.7, 50.12], [104.0, 50.12], [104.0, 58.05], [103.0, 59.12], [102.7, 59.30]]
BLOCK_Z = [6.69, 9.46]
block = lambda q, z0, z1: dict(xy=[[r2(x - CX), r2(y - CY)] for x, y in q], h=r2(z1 - z0), at=[0, 0, r2(z0)])

LETTER_B = [
    [[-1.7, -2.25], [0.7, -2.25], [1.4, -1.75], [1.4, -0.6], [1.0, -0.15], [1.7, 0.4], [1.7, 1.7], [1.0, 2.25], [-1.7, 2.25]],
    [[-1.0, -1.65], [0.7, -1.65], [0.7, -0.45], [-1.0, -0.45]],
    [[-1.0, 0.15], [1.0, 0.15], [1.0, 1.65], [-1.0, 1.65]],
]  # raised letter B, right and down as seen from below

P.part(
    "case_a",
    "Upper case half (A side)",
    "chassis",
    dict(w=W, d=D, h=drw(8.10, "RIGHT_D", "parting line 8.10 to the smooth plate 16.20", 0.1)),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=drw(3.0, "TOP_D", "outline seen from above", 0.15),
        draft_mm=est(
            0.17,
            "each wall leans in by about this from the parting line to the upper edge: seen on the ends of the straight views",
            0.08,
        ),
        edge_r=est(0.2, "small rounding of the upper edge in the photos", 0.1),
        recess_w=drw(88.4, "TOP_D", "upper rim, x 7.3 to 95.7", 0.15),
        recess_d=drw(40.4, "TOP_D", "upper rim, y 6.0 to 46.4", 0.15),
        recess_r=drw(2.7, "TOP_D", "corner of the rim", 0.3),
        recess_floor_w=drw(87.0, "TOP_D", "inside the bevel", 0.15),
        recess_floor_d=drw(39.0, "TOP_D", "inside the bevel", 0.15),
        recess_depth=REC_DEEP,
        field_w=drw(59.03, "TOP_D", "raised field that carries hubs and key, x 21.99 to 81.02", 0.1),
        field_d=drw(17.01, "TOP_D", "y 20.79 to 37.80", 0.1),
        field_h=est(0.25, "about as high as the sheet round it", 0.15),
        well_dia=WELL_DIA,
        well_depth=WELL_DEEP,
        lamp_hole_dia=drw(3.05, "TOP_D", "white lens", 0.1),
        trapezoid_foot_front_w=drw(69.7, "TOP_D", "at the front edge", 0.15),
        trapezoid_foot_rear_w=drw(61.0, "TOP_D", "straight part of the rear flank between the corners", 0.2),
        trapezoid_height=drw(1.35, "RIGHT_D", "above the face, with the smooth plate", 0.1),
        key_opening_w=photo(17.2, "TP", "dark gap round the key", 0.2),
        key_opening_d=photo(12.2, "TP", "dark gap round the key", 0.2),
        texture_pitch=photo(0.845, "TP", "strongest repeat over 75 mm across and 50 mm deep", 0.01),
        usb_opening_w=drw(14.7, "FRONT_D", "397.2 to 594.0 px", 0.1),
        usb_opening_h=drw(7.3, "FRONT_D", "55.0 to 152.7 px", 0.1),
        ground_opening_w=drw(9.05, "RIGHT_D", "dark frame round the plate", 0.15),
        ground_opening_h=drw(7.5, "RIGHT_D", "dark frame round the plate", 0.2),
        switch_opening_w=drw(4.75, "RIGHT_D", "242.7 to 306.3 px", 0.1),
        switch_opening_h=drw(2.6, "RIGHT_D", "parting line to 11.2", 0.1),
        block_out=drw(1.0, "TOP_D", "raised blocks on both ends: 1.05 left, 1.0 right", 0.1),
        block_h=drw(2.77, "FRONT_D", "z 6.7 to 9.45", 0.1),
        block_left_len=drw(17.6, "TOP_D", "foot y 41.7 to 59.3, flat top 42.9 to 58.0", 0.15),
        block_right_len=drw(9.0, "TOP_D", "foot y 50.1 to 59.1, flat top 50.1 to 58.0", 0.15),
        wall=est(WALL, "usual wall of a small moulded case; no picture of the inside was found", 0.6),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP_D+RIGHT_D+FRONT_D",
        tol=0.15,
        base="the desk (z 0 = plate of the B side)",
        solids=trapezoid(float(H), 1)
        + [
            dict(xy=[[r2(x - CX), r2(y - CY)] for x, y in PLATE], h=0.10, at=[0, 0, 16.10]),
            dict(inset=[[0, 0], [0.17, 6.56], [0.23, 6.69], [0.37, 6.75]], w=103.0, d=65.0, r=3.0, at=[0, 0, 8.10]),
            block(BLOCK_L, 8.10, BLOCK_Z[1]),
            block(BLOCK_R, 8.10, BLOCK_Z[1]),
            dict(
                box=[STEP_L[1] - STEP_L[0] + 0.06, 6, 3.5],
                at=at((STEP_L[0] + STEP_L[1]) / 2, 65.0, STEP_R + 0.03 - 3.5),
                cut=True,
            ),
            dict(
                box=[4.0, TONG_R[1] - TONG_R[0], 3.5], at=at(103.0, (TONG_R[0] + TONG_R[1]) / 2, TONG_R[2] + 0.03 - 3.5), cut=True
            ),
        ]
        + side_a(0)
        + wall_cuts(True)
        + [
            dict(
                xy=[[r2(x - CX), r2(y - CY)] for x, y in rrect(MID[2], MID[3], 1.7, MID[0], MID[1])],
                holes=[
                    [[r2(x - CX), r2(y - CY)] for x, y in q]
                    for q in [rrect(17.2, 12.2, 1.6, 51.50, 29.30)] + [rrect(16.1, 16.1, 1.55, *h) for h in HUBS]
                ],
                h=0.30,
                at=[0, 0, r2(float(H) - float(REC_DEEP) - 0.05)],
            ),
        ]
        + [
            dict(xy=[[r2(x - CX), r2(y - CY)] for x, y in q], h=0.25, at=[0, 0, 14.80])
            for q in (
                [
                    [91.58, 58.99],
                    [92.55, 58.99],
                    [92.84, 58.07],
                    [94.58, 58.07],
                    [94.88, 58.99],
                    [95.85, 58.99],
                    [94.23, 54.49],
                    [93.17, 54.49],
                ],
            )
        ],
    ),
    material="ABS (est)",
    colour="#1d1d1e",
    finish="face satin with a fine raised pattern, walls and trapezoid flanks smooth and glossy",
    detail=TEXTURE
    + [
        "Label recess: upper rim 88.4 x 40.4 mm (r 2.7), bevelled inwards by 0.7 mm to 87.0 x 39.0 mm (r 2.0), then straight down to the floor.",
        "In the recess lies one raised smooth field, 59.0 x 17.0 mm with round corners, glossy black: both hubs and the key stand in it, REC/STOP is printed on it, and the sheet is cut out round it.",
        "Trapezoid: foot line 69.7 mm wide at the front edge, 61.0 mm between the rear corners; its flanks rise 1.17 mm while they move in 0.85 mm and end in a 0.2 mm rounding; corners r 1.6 at the foot, 0.77 at the upper edge, same centre.",
        "Smooth plate on the trapezoid, 0.10 mm proud: corners (22.56, 64.08) (24.09, 56.18) (78.83, 56.18) (80.36, 64.08).",
        "Four blind holes in that plate: two round, dia 4.70, at x 27.23 and 75.76, y 61.08; two rounded squares, 4.10 x 3.60 at (37.40, 59.52) and 3.50 x 3.60 at (65.64, 59.52), r 1.2.",
        "Letter A, 4.3 x 4.5 mm, raised 0.25 mm, in a smooth square of 6.5 mm (90.50 to 97.00, 53.46 to 59.98) without pattern.",
        "Both ends carry one raised block with a slanted front end (left: both ends slanted), 2.8 mm high and 1 mm out; the parting line runs through it, the upper half of the block is glossy.",
        "First press photos show a unit without the step in the parting line between the jacks; the unit that was sold has it (test photo from the front left corner), as the manual's view.",
    ],
    refs=[
        ("TOP_D", "outline, recess, wells, trapezoid"),
        ("RIGHT_D", "heights"),
        ("TP", "pattern, bevels, wells"),
        ("T_LEFT", "gloss of the walls, step between the jacks, left block"),
        ("AB1", "right end, right block, openings"),
    ],
    build=[
        "Rounded box 103 x 65 mm, r 3.0, from the parting line 8.10 to 14.85, each wall leaning in 0.17 mm, upper edge rounded 0.2 mm.",
        "Add the trapezoid with its leaning flanks, the 0.10 mm smooth plate and the two blocks on the ends.",
        "Cut the label recess with its bevel, the key opening, the six screw wells and the four blind holes; add the raised field.",
        "Cut the openings of the walls: USB with slanted corners, two jacks, ground plate, two switches, DC IN.",
        "Pattern: repeat one raised rectangle at 0.845 mm as geometry or as a height map, masked by the smooth fields.",
        "Add the raised letter A.",
    ],
    unknown=["inside: bosses, ribs and circuit board were not found on any picture", "true height of the pattern"],
)
P.part(
    "case_b",
    "Lower case half (B side)",
    "chassis",
    dict(w=W, d=D, h=drw(9.85, "FRONT_D", "desk to the tongue between the jacks", 0.1)),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=drw(3.0, "TOP_D", "outline seen from above", 0.15),
        face_to_parting_line=drw(6.75, "RIGHT_D", "1.35 to 8.10", 0.1),
        tongue_x0=drw(56.19, "FRONT_D", "left end of the tongue between the jacks", 0.1),
        tongue_x1=drw(81.81, "FRONT_D", "right end of the tongue", 0.1),
        tongue_h=drw(1.75, "FRONT_D", "above the parting line", 0.1),
        right_tongue_y0=drw(6.0, "RIGHT_D", "step near the rear", 0.1),
        right_tongue_h=drw(0.55, "RIGHT_D", "parting line at 8.65 from there to the ground screw", 0.1),
        recess_w=drw(88.4, "TOP_D", "same mould shape as on the A side; its rim is seen in the photos of the B side", 0.3),
        recess_d=drw(40.4, "TOP_D", "as above", 0.3),
        recess_depth=REC_DEEP,
        trapezoid_height=drw(1.35, "RIGHT_D", "below the B face, with the smooth plate", 0.1),
        texture_pitch=photo(0.845, "TP", "same pattern as on the A side", 0.02),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="RIGHT_D+FRONT_D+TOP_D",
        tol=0.15,
        base="the desk (z 0 = plate of this side)",
        solids=trapezoid(float(FACE_B), -1)
        + [
            dict(xy=[[r2(x - CX), r2(y - CY)] for x, y in PLATE], h=0.12, at=[0, 0, 0]),
            dict(inset=[[0.37, 0], [0.23, 0.06], [0.17, 0.19], [0, 6.75]], w=103.0, d=65.0, r=3.0, at=[0, 0, 1.35]),
            dict(
                xy=[[r2(9.25 - a - CX), r2(56.75 + b - CY)] for a, b in LETTER_B[0]],
                holes=[[[r2(9.25 - a - CX), r2(56.75 + b - CY)] for a, b in h] for h in LETTER_B[1:]],
                h=0.25,
                at=[0, 0, 1.15],
            ),
            block(BLOCK_L, BLOCK_Z[0], 8.10),
            block(BLOCK_R, BLOCK_Z[0], 8.10),
            dict(box=[r2(STEP_L[1] - STEP_L[0]), 2.2, 1.95], at=at((STEP_L[0] + STEP_L[1]) / 2, 63.75, 7.90)),
            dict(box=[1.7, r2(TONG_R[1] - TONG_R[0]), 0.75], at=at(102.0, (TONG_R[0] + TONG_R[1]) / 2, 7.90)),
            dict(box=[86.98, 38.99, 3 + float(REC_DEEP)], r=2.0, at=at(51.46, 26.18, 1.35 - 3), cut=True),
            *[
                dict(box=[16.1, 16.1, 3 + float(REC_DEEP) + HUB_SINK], r=1.55, at=at(103 - x, y, 1.35 - 3), cut=True)
                for x, y in HUBS
            ],
        ]
        + wall_cuts(False)
        + [
            dict(
                dict(cyl=[q[3], 5]) if q[0] == "round" else dict(box=[q[3], q[4], 5], r=1.2),
                at=at(103 - q[1], q[2], float(HOLE_DEEP) - 5),
                cut=True,
            )
            for q in HOLES
        ],
    ),
    material="ABS (est)",
    colour="#1d1d1e",
    finish="face satin with a fine raised pattern, walls and trapezoid flanks smooth and glossy",
    detail=TEXTURE
    + [
        "The B face has the same recess, trapezoid, plate and four holes as the A face, but no screw wells, no key, no raised field and no lamps; the sheet fits round each hub on its own.",
        "Tongue: between x 56.2 and 81.8 the front wall rises 1.75 mm above the parting line to the middle line of both jacks. On the right end the parting line lies 0.55 mm higher from y 6.0 to the ground screw.",
        "Letter B, 3.4 x 4.5 mm, raised 0.2 mm, in a smooth square of 6.5 mm near the front left corner of the unit (x 6.0 to 12.5, y 53.5 to 60.0), upright as seen from below with the trapezoid toward you.",
    ],
    refs=[
        ("RIGHT_D", "heights"),
        ("FRONT_D", "tongue and step"),
        ("AB2", "face, trapezoid, letter B"),
        ("AB4", "the same with the black sheet"),
        ("T_LEFT", "left wall and step"),
    ],
    build=[
        "Rounded box 103 x 65 mm, r 3.0, from 1.35 to 8.10, walls leaning in 0.17 mm toward the face.",
        "Mirror the trapezoid, plate, holes and recess of the A half to this face.",
        "Raise the tongue between the jacks and the low one on the right end.",
        "Cut the lower halves of the wall openings.",
    ],
    unknown=["inside", "whether the upper and lower half meet in a lip"],
)
HUB_H = est(
    1.60,
    "rim measured 0.15 below the A face in the solved pictures; the part under the floor of the recess, 1.0 mm, is never seen",
    0.4,
)
P.part(
    "hub",
    "Square hub cap",
    "other",
    dict(w=drw(16.0, "TOP_D", "outer square", 0.1), d=drw(16.0, "TOP_D", "outer square", 0.1), h=HUB_H),
    dims=dict(
        corner_r=drw(1.5, "TOP_D", "outer corner", 0.2),
        inner_w=drw(14.0, "TOP_D", "inside the rim", 0.15),
        inner_r=drw(0.5, "TOP_D", "F20", 0.1),
        ring_dia=photo(10.75, "TP", "bright line round the raised disc", 0.2),
        hollow_dia=photo(12.4, "TP", "dark circle where the dished faces meet the floor round the disc", 0.3),
        disc_dia=photo(11.1, "TP", "raised disc", 0.2),
        rim_level=photo(
            -0.15,
            "AB1",
            "inner edge of the rim against the A face: -0.25 and -0.15 here, -0.15 on the blue one; the manual shows nothing above the face",
            0.2,
        ),
        disc_level=photo(-0.95, "AB1", "top of the round disc against the A face: -1.00 and -0.90; -1.15 on the blue one", 0.25),
        rim_w=photo(0.95, "TP", "flat top of the rim, between its two bright edges", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="est",
        src="TOP_D+TP+T_LEFT",
        tol=0.3,
        base="1.0 mm below the floor of the label recess",
        solids=[
            dict(inset=[[0, 0], [0, 1.1], [0.15, 1.4], [0.5, 1.6], [0.9, 1.6]], w=16.0, d=16.0, r=1.5),
            dict(inset=[[1.8, 0], [0.9, 0.35], [0, 1.0], [0, 2]], w=14.2, d=14.2, r=0.8, at=[0, 0, 0.60], cut=True),
            dict(cyl=[10.75, 0.40], bevel=0.12, at=[0, 0, 0.40]),
        ],
    ),
    material="plastic, ABS (est)",
    colour="#111113",
    finish="glossy",
    detail=[
        "Square cap with a rounded rim; inside the rim four curved faces fall to a hollow of 12.4 mm diameter; in it stands a flat round disc of 10.75 mm.",
        "On the disc lies the maker's round sign in low relief (9.08 mm): keep a blank zone, never draw it.",
        "The same cap sits twice on each side of the unit, at the same places.",
    ],
    refs=[
        ("TOP_D", "square, inner square, disc"),
        ("TP", "bright edges of rim, dish and disc"),
        ("T_LEFT", "gloss and depth"),
        ("T_LEFT", "height against the foil"),
    ],
    build=[
        "Rounded square 16 x 16 mm, rim rounded.",
        "Dish the inside with four curved faces.",
        "Add the round disc; leave its sign blank.",
    ],
    unknown=["whether the cap is a piece of its own or moulded with the case half"],
)
RIBS = [45.08 + 1.80 * i for i in range(8)]
KEY_H = drw(0.65, "RIGHT_D", "key top 0.66, ribs 0.90 above the A face", 0.1)
P.part(
    "rec_key",
    "REC/STOP key",
    "button",
    dict(w=drw(15.85, "TOP_D", "key", 0.1), d=drw(10.95, "RIGHT_D", "key, 146.7 px", 0.1), h=KEY_H),
    look=dict(type="button", style="ribbed", cap_color="#121214"),
    dims=dict(
        corner_r=drw(1.0, "TOP_D", "corner of the key", 0.2),
        top_w=photo(15.5, "TP", "inside the rounded edge", 0.15),
        top_d=photo(10.6, "TP", "inside the rounded edge", 0.15),
        rib_w=drw(0.5, "TOP_D", "dark and light edge of each rib", 0.1),
        rib_len=drw(7.0, "RIGHT_D", "345.4 to 439.3 px", 0.1),
        rib_h=drw(0.24, "RIGHT_D", "ribs end 0.90 above the A face", 0.05),
        rib_pitch=drw(1.80, "TOP_D", "eight ribs", 0.03),
        opening_w=photo(17.2, "TP", "dark gap round the key: x 42.7 to 60.0", 0.2),
        opening_d=photo(12.2, "TP", "dark gap round the key: y 23.1 to 35.4", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP_D+RIGHT_D",
        tol=0.15,
        base="the A face; the key reaches down through its opening",
        solids=[dict(inset=[[0, -3.0], [0, 0.45], [0.06, 0.59], [0.2, 0.65]], w=15.85, d=10.95, r=1.0)]
        + [dict(box=[0.50, 7.00, 0.26], bevel=0.1, r=0.24, at=[r2(x - 51.50), 0, 0.63]) for x in RIBS],
    ),
    material="plastic, ABS (est)",
    colour="#121214",
    finish="satin, a little less glossy than the hubs",
    detail=["One key in the middle with eight upright ribs. A press starts the recording, the next press ends it."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "small tact switch under the key", 0.3)),
    refs=[("TOP_D", "plan and ribs"), ("RIGHT_D", "heights"), ("TP", "ribs and rounding"), ("T_LEFT", "close-up")],
    build=[
        "Rounded block 15.85 x 10.95 mm, r 1.0, upper edge rounded 0.2 mm.",
        "Eight ribs 0.50 x 7.00 x 0.24 mm at 1.80 mm, ends rounded.",
        "Leave a gap of about 0.6 mm to the opening.",
    ],
    unknown=["how it is guided inside"],
)
LAMPS = [(15.98, 24.30), (15.98, 34.29), (87.0, 24.30), (87.0, 34.29)]
LED_DIA = drw(3.0, "TOP_D", "white lens, 14.51 to 17.49; the studio photo gives 3.03", 0.1)
P.part(
    "lamp",
    "Lamp lens",
    "led",
    dict(
        dia=LED_DIA,
        h=est(
            0.35,
            "end of a light guide that stands in the round hole of the sheet, a little lower than the sheet in the angled photos",
            0.25,
        ),
    ),
    look=dict(type="led", style="round"),
    dims=dict(hole_in_sheet_dia=drw(4.95, "TOP_D", "dark ring, 13.57 to 18.54", 0.15)),
    material="milky light guide",
    colour="#e0e4e1",
    finish="white and matt when off; lit from the middle outward",
    light=dict(colour="#c8e020", where="whole disc, brightest in the middle"),
    detail=[
        "A white round lens, 3 mm, in the middle of a round hole of 5 mm in the sheet: between them a dark ring of 1 mm, the floor of the recess, is seen."
    ],
    refs=[
        ("TOP_D", "places and sizes"),
        ("TP", "white lens, dark ring"),
        ("T_LEFT", "lamps off, from the side"),
        ("PP", "lamps on"),
        ("T_SHEET", "round holes in the loose sheet"),
    ],
    build=["Flat milky disc in the middle of the hole, with an emitting face behind it."],
)

# ---- the sheets: three sets, each an A and a B sheet ---------------------------------------------------------------------------------
# all marks in mm as on the unit, seen from the front of the sheet with the trapezoid toward you: x from the left edge of the case, y from the rear edge
SHEET = [8.66, 7.15, 94.26, 45.05]  # outline of every sheet


class Sheet:
    """the printing of one sheet: kept as data of the piece; the C60 A sheet is printed on the top face as well"""

    def __init__(s, src, top=False):
        s.src, s.top, s.out = src, top, []

    def text(s, words, r, color, **kw):
        s.out.append(dict(kind="printed_text", text=words, rect=list(r), size_mm=round(r[3] - r[1], 2), color=color, **kw))
        if s.top:
            P.text(words, list(r), s.src, color=color, level=float(FOIL), **kw)

    def add(s, kind, r, color=None, **kw):
        s.out.append(dict(kind=kind, rect=list(r), color=color, **kw))
        if s.top:
            P.print(kind, list(r), s.src, color=color, level=float(FOIL), **kw)

    def box(s, r, color, r_mm=0.02, what=None):
        if (
            s.top and list(r) == SHEET
        ):  # the ground is the colour of the sheet itself; printed as one box it would close the openings
            s.out.append(dict(kind="printed_box", rect=list(r), color=color, corner_r=r_mm, what=what))
            return
        s.add("printed_box", r, color, corner_r=r_mm, what=what)

    def line(s, x0, y0, x1, y1, mm, color, what=None):
        s.add(
            "printed_line",
            [min(x0, x1), min(y0, y1) - mm / 2, max(x0, x1), max(y0, y1) + mm / 2],
            color,
            line_mm=mm,
            points=[[x0, y0], [x1, y1]],
            **(dict(what=what) if what else {}),
        )

    def path(s, pts, mm, color, what=None):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        s.add("printed_path", [min(xs), min(ys), max(xs), max(ys)], color, points=[list(p) for p in pts], line_mm=mm, what=what)

    def brand(s, r, what):
        s.out.append(dict(kind="brand_mark", rect=list(r), what=what, note="leave blank"))
        if s.top:
            P.brand(list(r), s.src, what, level=float(FOIL))

    def compact(s, x, y, k, color, tail=True):
        """the words Compact / Mixtape in their slanted frame; x, y = upper left corner of the frame, k = its size against the C60 A sheet"""
        q = lambda *p: [[round(x + k * (a - 15.8), 2), round(y + k * (b - 11.5), 2)] for a, b in p]
        s.path(
            q((20.75, 15.45), (15.8, 15.45), (18.1, 11.5), (32.5, 11.5), (31.25, 13.7)),
            round(0.28 * k, 2),
            color,
            "slanted frame round the words, open at the lower right",
        )
        for w, b in (("Compact", ((18.6, 12.1), (29.85, 14.25))), ("Mixtape", ((20.9, 14.4), (31.4, 16.45)))):
            (x0, y0), (x1, y1) = q(*b)
            s.text(w, [x0, y0, x1, y1], color, font="heavy italic sans, first letter larger")


CREAM, KHAKI, STRAW, ORANGE, BLACK, WHITE = "#e9e7ce", "#e0daa4", "#eae3b1", "#e04a24", "#20201e", "#fafafa"


def lamp_words(s, color, small=False):
    if small:
        return
    s.text("POWER", [12.9, 27.3, 18.5, 28.5], color, font="bold sans")
    s.text("USB", [14.1, 37.35, 17.35, 38.55], color, font="bold sans")
    s.text("REC", [85.7, 27.15, 88.7, 28.3], color, font="bold sans")
    s.text("SIGNAL/PEAK", [81.6, 37.3, 92.8, 38.55], color, font="bold sans")


def c60(s, side):
    """black C60 sheet: cream title field, straw and red stripe at the front"""
    s.box(SHEET, BLACK, 1.3, "black ground, whole sheet")
    if side == "A":
        s.box([10.43, 10.09, 92.41, 20.15], CREAM, 1.0, "cream title field, round corners")
        s.box([10.43, 17.2, 92.41, 20.15], KHAKI, 0.9, "darker band at its front; only the two front corners are round")
        s.box([10.43, 17.2, 92.41, 18.4], KHAKI, 0.02, "rear part of that band, square corners")
        s.text("A", [11.45, 11.7, 14.8, 15.65], BLACK, font="regular sans")
        s.compact(15.8, 11.5, 1.0, BLACK)
        s.line(31.8, 15.42, 87.6, 15.42, 0.30, BLACK)
        s.text("NOISE RED :", [72.45, 13.6, 81.2, 14.85], BLACK, font="light sans")
        s.box([10.53, 38.85, 92.43, 42.62], STRAW, 0.02, "straw stripe")
        s.box([10.53, 42.92, 92.43, 44.55], ORANGE, 0.02, "red stripe")
        s.brand([21.4, 39.4, 39.0, 42.1], "maker's mark, black outline on straw")
        s.text("TAPE", [66.1, 39.1, 79.0, 42.35], ORANGE, font="heavy sans")
        s.brand([82.6, 39.2, 91.1, 42.2], "slanted USB sign, black")
        lamp_words(s, WHITE)
    else:
        s.box([10.7, 9.85, 91.7, 19.9], CREAM_B, 0.9, "cream title field, round corners")
        s.box([10.7, 17.0, 91.7, 19.9], KHAKI_B, 0.9, "darker band at its front; only the two front corners are round")
        s.box([10.7, 17.0, 91.7, 18.1], KHAKI_B, 0.02, "rear part of that band, square corners")
        s.text("B", [12.2, 11.3, 15.0, 15.3], BLACK, font="regular sans")
        s.line(15.8, 15.15, 86.9, 15.15, 0.22, BLACK)
        s.text("NOISE RED :", [72.05, 13.4, 80.5, 14.65], BLACK, font="light sans")
        s.text("HI-FI", [12.7, 25.7, 19.4, 28.05], CREAM_B, font="bold sans")
        s.text("C60", [11.7, 28.55, 20.6, 32.65], RED_B, font="regular sans")
        s.brand([12.4, 33.5, 14.9, 37.0], "crossed-out bin with bar, cream, thin lines")
        s.brand([15.6, 34.35, 18.0, 36.2], "CE sign, cream")
        s.compact(41.55, 26.4, 1.18, CREAM_B)
        s.text("LOW", [84.45, 25.4, 90.05, 27.35], CREAM_B, font="bold sans")
        s.text("NOISE", [83.65, 27.85, 91.0, 29.8], CREAM_B, font="bold sans")
        s.brand([83.4, 32.4, 91.5, 35.3], "slanted USB sign, cream")
        s.box([11.1, 38.1, 92.3, 42.45], KHAKI_B, 0.02, "straw stripe")
        s.box([11.1, 42.75, 92.4, 44.6], RED_B, 0.02, "red stripe")
        s.brand([21.9, 38.95, 39.3, 41.75], "maker's mark, black on straw")
        s.text("TAPE", [64.9, 38.35, 80.4, 42.35], RED_B, font="heavy sans")


CREAM_B, KHAKI_B, RED_B = "#f8f1d5", "#cdc7a3", "#c2352e"  # straight from the picture of the B sheet
GREEN, BROWN, INK = "#96ca44", "#5b4c39", "#181a19"
SKY_A, SKY_B = "#55c2e9", "#95cbe5"


def white(s, side):
    """white sheet with green words, brown and black stripe; the B side has a green band across the middle"""
    a = side == "A"
    dy = 0 if a else 0.2
    s.box(SHEET, WHITE, 1.3, "white ground, whole sheet")
    s.compact(12.15, 10.95 if a else 10.7, 1.13, INK)
    s.line(18.4, 13.7, 84.6, 13.7, 0.25, INK, "0.25 on the sold unit, 0.4 in the press photo")
    s.line(18.5, 18.85, 84.7, 18.85, 0.25, INK, "as above")
    grey = "#7d7d7d"  # light grey on the sold unit (test photo from straight above); the press photo shows them black
    if a:
        s.text("Power", [13.15, 27.35, 18.6, 28.75], grey, font="regular sans")
        s.text("USB", [14.0, 37.3, 17.9, 38.75], grey, font="regular sans")
        s.text("REC", [84.9, 19.6, 88.75, 20.95], grey, font="regular sans")
        s.text("Signal", [84.2, 27.7, 89.35, 29.4], grey, font="regular sans")
        s.text("/Peak", [84.4, 29.6, 89.35, 31.0], grey, font="regular sans")
    else:
        s.box([SHEET[0], 19.9, SHEET[2], 38.95], GREEN, 0.02, "green band from edge to edge")
        s.brand([15.4, 23.5, 19.45, 26.7], "CE sign, white")
        s.brand([15.5, 29.3, 19.5, 35.05], "crossed-out bin with bar, white, thin lines")
    s.box([SHEET[0], 40.2 + dy, 27.65, 41.5 + dy], BROWN, 0.02, "brown stripe, starts at the left edge of the sheet")
    s.box([SHEET[0], 41.5 + dy, 27.65, 42.95 + dy], INK, 0.02, "black stripe right in front of it")
    s.text("RELOOP", [27.95, 40.1 + dy, 45.0, 42.9 + dy], INK, font="heavy sans")
    s.text("TAPE", [46.4, 40.1 + dy, 57.2, 42.85 + dy], GREEN, font="heavy sans")
    s.brand([62.8, 40.0 + dy, 80.3, 42.8 + dy], "maker's mark, brown on white")
    s.brand([82.8, 40.0 + dy, 90.4, 42.8 + dy], "slanted USB sign, brown")


def field(s, pts, color, what):
    s.add(
        "printed_field",
        [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
        color,
        points=pts,
        filled=True,
        what=what,
    )


def blue(s, side):
    """light blue sheet with white index field and black band"""
    ink = SKY_A if side == "A" else SKY_B
    s.box(SHEET, ink, 1.3, "blue ground, whole sheet")
    if side == "A":
        field(
            s,
            [[14.5, 10.35], [89.2, 10.35], [92.5, 13.45], [92.5, 20.3], [11.4, 20.3], [11.4, 13.55]],
            WHITE,
            "white index field, the two rear corners cut off",
        )
        s.text("A", [16.5, 11.5, 19.4, 14.9], BLACK, font="regular sans")
        s.brand([19.6, 11.4, 29.5, 15.0], "slanted USB sign, blue")
        s.line(16.4, 15.55, 87.55, 15.55, 0.32, ink)
        s.text("INDEX", [16.4, 16.25, 22.45, 17.85], BLACK, font="medium sans")
        s.text("POWER", [13.4, 27.2, 18.95, 28.3], WHITE, font="bold sans")
        s.text("USB", [14.5, 37.2, 17.7, 38.3], WHITE, font="bold sans")
        s.text("REC", [85.55, 27.05, 88.6, 28.15], WHITE, font="bold sans")
        s.text("SIGNAL/PEAK", [81.4, 37.15, 92.6, 38.25], WHITE, font="bold sans")
        s.box([SHEET[0], 38.8, SHEET[2], 43.7], BLACK, 0.02, "black band from edge to edge; a blue strip stays in front of it")
        s.brand([22.6, 39.85, 40.0, 42.55], "maker's mark, white on black")
        s.text("TAPE", [42.3, 39.85, 53.2, 42.5], ink, font="heavy sans")
        s.compact(72.1, 39.2, 0.95, ink)
    else:
        field(
            s,
            [[13.8, 9.9], [87.6, 9.9], [91.8, 13.1], [91.85, 20.05], [10.8, 20.05], [10.8, 13.1]],
            WHITE,
            "white index field, the two rear corners cut off",
        )
        s.text("B", [15.85, 11.0, 18.25, 14.45], BLACK, font="regular sans")
        s.line(15.9, 15.25, 87.0, 15.25, 0.32, ink)
        s.text("INDEX", [15.9, 15.85, 21.95, 17.45], BLACK, font="medium sans")
        s.brand([10.85, 23.1, 20.8, 26.7], "slanted USB sign, white")
        s.text("HI-FI", [12.5, 27.9, 19.4, 30.35], WHITE, font="bold sans")
        s.brand([12.6, 31.25, 15.5, 35.55], "crossed-out bin with bar, white, thin lines")
        s.brand([16.4, 32.15, 19.45, 34.55], "CE sign, white")
        s.text("C90", [45.55, 26.2, 57.6, 31.8], WHITE, font="medium sans")
        s.text("LOW", [84.0, 26.5, 90.65, 29.0], WHITE, font="bold sans")
        s.text("NOISE", [83.0, 29.4, 91.85, 31.8], WHITE, font="bold sans")
        s.box(
            [SHEET[0], 38.5, SHEET[2], SHEET[3]],
            BLACK,
            1.3,
            "black band, reaches the front edge of the sheet; its rear corners are square",
        )
        s.box([SHEET[0], 38.5, SHEET[2], 41.0], BLACK, 0.02, "rear part of the black band, square corners")
        s.brand([22.8, 39.35, 40.3, 42.1], "maker's mark, white on black")
        s.text("TAPE", [42.6, 39.4, 53.5, 42.1], ink, font="heavy sans")
        s.compact(64.95, 39.35, 0.95, WHITE)


SHEETS = {}
for key, name, art, src, side, more in (
    ("sheet_a_c60", "Sheet A, black C60 (shown on the unit)", c60, "TP", "A", "T_SHEET"),
    ("sheet_b_c60", "Sheet B, black C60 (shown on the unit)", c60, "AB4", "B", "T_SHEET"),
    ("sheet_a_white", "Sheet A, white and green", white, "AB1", "A", "T_TOP"),
    ("sheet_b_white", "Sheet B, white and green", white, "AB2", "B", "T_SHEET"),
    ("sheet_a_blue", "Sheet A, blue", blue, "BLUE", "A", "T_BOX"),
    ("sheet_b_blue", "Sheet B, blue C90", blue, "AB3", "B", "T_BOX"),
):
    S = Sheet(src, top=key == "sheet_a_c60")
    art(S, side)
    q = SHEET
    fw, fd = round(q[2] - q[0], 2), round(q[3] - q[1], 2)
    way = (
        1 if side == "A" else -1
    )  # a piece on the underside is turned over about its x axis: its plan is the sheet turned by 180 degrees
    own = lambda pts: [[r2(way * (x - (q[0] + q[2]) / 2)), r2(way * (y - (q[1] + q[3]) / 2))] for x, y in pts]
    if side == "A":
        cut = [rrect(MID[2] + 0.3, MID[3] + 0.3, 1.8, MID[0], MID[1])] + [circle(x, y, 4.95) for x, y in LAMPS]
    else:
        cut = [rrect(17.0, 17.0, 1.9, *h) for h in HUBS]
    P.part(
        key,
        name,
        "label",
        dict(
            w=photo(fw, "T_TOP", "white edge on the black case", 0.3),
            d=photo(fd, "T_TOP", "white edge on the black case", 0.3),
            h=est(0.2, "printed sticker film", 0.1),
        ),
        dims=dict(
            corner_r=photo(1.3, "T_SHEET", "corner of the loose sheet", 0.3),
            **(
                dict(
                    field_cut_w=drw(59.3, "TOP_D", "one large opening round hubs and key", 0.2),
                    field_cut_d=drw(17.3, "TOP_D", "as above", 0.2),
                    lamp_hole_dia=drw(4.95, "TOP_D", "round holes for the lamps", 0.15),
                )
                if side == "A"
                else dict(
                    hub_cut_w=photo(17.0, src, "opening round the hub", 0.3),
                    hub_cut_d=photo(17.0, src, "opening round the hub", 0.3),
                )
            ),
        ),
        profile=dict(
            kind="solids",
            c="photo",
            src=src,
            tol=0.4,
            base="floor of the label recess",
            solids=[dict(xy=own(rrect(fw, fd, 1.3, (q[0] + q[2]) / 2, (q[1] + q[3]) / 2)), holes=[own(c) for c in cut], h=0.2)],
        ),
        printed=dict(
            frame="x and y in mm as on the unit, seen from the front of this sheet with the trapezoid toward you, x from the left edge of the case, y from the rear edge",
            marks=S.out,
        ),
        material="printed plastic film, self-adhesive",
        colour=S.out[0]["color"],
        finish="semi-matt",
        detail=[
            art.__doc__,
            (
                "Openings: one of 59.3 x 17.3 mm round hubs and key and four round holes of 5 mm for the lamps."
                if side == "A"
                else "Openings: two rounded squares for the hubs."
            ),
            *(
                []
                if side == "A"
                else [
                    "The outline in profile is turned by 180 degrees against the frame of the printed marks, because the piece lies upside down on the B side."
                ]
            ),
            "The full list of printed marks with places, sizes and colours is under printed.marks.",
        ],
        refs=[(src, "artwork"), (more, "real sheet"), ("PAGE", "three sets belong to the unit")],
        build=[
            "Flat sheet with rounded corners, openings cut out.",
            "Print from printed.marks: grounds first, then stripes, fields, lines, words.",
            "Leave every brand_mark zone blank.",
        ],
    )
    SHEETS[key] = S

P.part(
    "screw",
    "Case screw",
    "screw",
    dict(
        dia=drw(3.28, "TOP_D", "head of the six screws", 0.1), h=est(1.6, "pan head of a self-tapping screw of about 2 mm", 0.5)
    ),
    dims=dict(
        cross=drw(2.46, "TOP_D", "width of the cross slot", 0.1), cross_w=est(0.55, "Phillips cross as seen in the photo", 0.15)
    ),
    profile=dict(
        kind="solids",
        c="est",
        src="TOP_D+TP",
        tol=0.4,
        base="seat of the head in the well",
        solids=[
            dict(rz=[[0, 0], [1.64, 0], [1.64, 0.7], [1.45, 1.2], [1.0, 1.5], [0, 1.6]]),
            dict(box=[2.46, 0.55, 1.2], at=[0, 0, 0.9], cut=True),
            dict(box=[0.55, 2.46, 1.2], at=[0, 0, 0.9], cut=True),
        ],
    ),
    material="steel, blackened",
    colour="#1c1c1e",
    finish="semi-gloss, the cross slot worn a little brighter",
    refs=[("TOP_D", "six places, head and cross"), ("TP", "heads in their wells"), ("T_LEFT", "screw in its well")],
    build=["Pan head with Phillips cross.", "Seat it deep in the well; only the cross catches light from above."],
    unknown=["thread and length"],
)


def lever(id, name, w, h, out, opening, travel, src, extra, refs, positions):
    P.part(
        id,
        name,
        "switch",
        dict(w=w, hgt=h, protrude=out),
        look=dict(type="switch", style="slide", cap_color="#29292b", positions=positions),
        dims=dict(opening_w=opening[0], opening_h=opening[1], travel=travel),
        profile=dict(
            kind="solids",
            c="drw",
            src=src,
            tol=0.2,
            base="the wall; the lever comes out of a slide switch about 2 mm behind it",
            solids=[dict(box=[float(w), float(h), float(out) + 2.0], bevel=0.12, r=0.12, at=[0, 0, -2.0])],
        ),
        material="plastic",
        colour="#29292b",
        finish="matt, fine grain",
        motion=dict(kind="slide", axis="x", travel_mm=travel),
        refs=refs,
        build=[
            "Small square lever with a fine grain on its end.",
            "Cut the opening in the wall; the slide switch behind it is black.",
        ],
        detail=extra,
    )


GND_TURN = 30  # the slot of the ground screw as in the studio photo
b_ = lambda x, z, r: [[r2(x + r * math.cos(math.pi * i / 10)), r2(z + r * math.sin(math.pi * i / 10))] for i in range(20)]
TRIDENT = [
    b_(36.52, 13.97, 0.42),
    [[36.6, 13.86], [40.2, 13.86], [40.2, 14.08], [36.6, 14.08]],
    [[40.15, 13.52], [41.05, 13.97], [40.15, 14.42]],
    [[37.45, 13.97], [38.2, 14.63], [38.9, 14.63], [38.9, 14.83], [38.12, 14.83], [37.2, 14.05]],
    b_(39.02, 14.73, 0.40),
    [[38.1, 13.97], [38.75, 13.30], [39.3, 13.30], [39.3, 13.12], [38.65, 13.12], [37.85, 13.92]],
    [[39.15, 12.86], [39.85, 12.86], [39.85, 13.54], [39.15, 13.54]],
]
lever(
    "slide_lever",
    "Slide switch lever (PHN/LINE and 192/320)",
    drw(1.51, "RIGHT_D", "278.0 to 298.2 px", 0.08),
    drw(1.50, "RIGHT_D", "75.5 to 95.6 px", 0.08),
    drw(1.0, "TOP_D", "stands out of the wall in the view from above", 0.1),
    (drw(4.75, "RIGHT_D", "opening", 0.1), drw(2.6, "RIGHT_D", "opening", 0.1)),
    est(2.0, "the lever stands 1.0 mm in front of the middle of its opening; the other place is taken as far behind it", 0.3),
    "RIGHT_D+TOP_D",
    [
        "Two equal switches with two positions each: PHN and 192 toward the front, LINE and 320 toward the rear. Behind the opening the black body of the switch is seen."
    ],
    [
        ("RIGHT_D", "openings and levers"),
        ("BA", "close view from the end"),
        ("AB1", "levers from the side"),
        ("T_END", "real unit"),
    ],
    ["front", "rear"],
)
P.part(
    "usb_a",
    "USB type A socket",
    "socket",
    dict(
        w=photo(14.2, "FR", "over the bent side lips: 952 to 1281 px at 23 px per mm", 0.2),
        hgt=photo(7.1, "FR", "over the upper and lower lip", 0.2),
        protrude=est(0.0, "the lips end level with the wall in the angled photos", 0.3),
    ),
    look=dict(type="socket", style="usb_a"),
    dims=dict(
        opening_w=drw(14.7, "FRONT_D", "opening in the case, corners cut at 45 degrees by 1.1 mm", 0.1),
        opening_h=drw(7.3, "FRONT_D", "opening in the case", 0.1),
        mouth_w=drw(12.6, "FRONT_D", "inside the shell, x 29.6 to 42.4 less the wall", 0.3),
        mouth_h=drw(5.2, "FRONT_D", "inside the shell", 0.3),
        tongue_w=photo(11.1, "FR", "white contact block", 0.2),
        tongue_h=photo(1.9, "FR", "white contact block", 0.2),
        lip_w=photo(11.3, "FR", "upper and lower lip", 0.2),
        side_lip_h=photo(3.9, "FR", "left and right lip", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="FR+FRONT_D",
        tol=0.3,
        base="the wall; the socket reaches 12 mm into the case; own y down",
        solids=[
            dict(box=[14.6, 7.2, 0.4], at=[0, 0, -13.0], colour="#08080a"),
            dict(xy=rrect(13.2, 5.8, 0.5), holes=[rrect(12.6, 5.2, 0.4)], h=12.1, at=[0, 0, -12.6], colour="#c4c2bd", metal=True),
            dict(box=[11.3, 0.9, 0.45], bevel=0.1, at=[0, -3.1, -0.6], colour="#cfcdc8", metal=True),
            dict(box=[11.3, 0.9, 0.45], bevel=0.1, at=[0, 3.1, -0.6], colour="#cfcdc8", metal=True),
            dict(box=[0.9, 3.9, 0.45], bevel=0.1, at=[-6.65, -0.1, -0.6], colour="#cfcdc8", metal=True),
            dict(box=[0.9, 3.9, 0.45], bevel=0.1, at=[6.65, -0.1, -0.6], colour="#cfcdc8", metal=True),
            dict(box=[11.1, 1.9, 9.6], bevel=0.3, at=[0, -1.1, -11.0], colour="#f1f0ec"),
        ]
        + [dict(box=[1.1, 0.12, 7.0], at=[x, -0.1, -9.5], colour="#b99b5a", metal=True) for x in (-3.5, -1.0, 1.0, 3.5)]
        + [dict(box=[1.5, 0.15, 3.0], at=[x, 2.4, -4.0], colour="#a99a80", metal=True) for x in (-3.0, 3.0)],
    ),
    standard="usb_a_receptacle",
    material="steel shell, white contact block",
    colour="#cfcdc8",
    finish="bright metal, white plastic",
    detail=[
        "Shell with four lips bent outward; the lower one has the seam of the folded sheet in its middle. The opening of the case round it is black with slanted corners.",
        "The white contact block is in the upper half (A side up), its four contacts look down.",
    ],
    refs=[
        ("FR", "straight close view"),
        ("FRONT_D", "opening, shell, contacts"),
        ("W_USB", "close-up of a real unit"),
        ("T_STICK", "with a stick in it"),
    ],
    build=[
        "Cut the opening through the wall across the parting line, corners slanted.",
        "Metal tube with four lips, open to the front.",
        "White contact block in the upper half with four contacts on its lower side.",
    ],
)
P.part(
    "gnd_plate",
    "Ground terminal plate",
    "terminal",
    dict(
        w=drw(8.48, "RIGHT_D", "512.2 to 625.8 px", 0.1),
        hgt=drw(7.03, "RIGHT_D", "68.7 to 162.8 px", 0.1),
        protrude=drw(0.47, "TOP_D", "stands out of the wall in the view from above", 0.1),
    ),
    dims=dict(
        opening_w=drw(9.05, "RIGHT_D", "dark frame round the plate", 0.15),
        opening_h=drw(7.5, "RIGHT_D", "dark frame round the plate", 0.2),
        bend_r=est(0.8, "round left and right edge in the photos", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="RIGHT_D+TOP_D",
        tol=0.2,
        base="the wall",
        solids=[
            dict(
                pts=[
                    [-4.24, -2.5],
                    [4.24, -2.5],
                    [4.24, -0.15],
                    [4.05, 0.28],
                    [3.6, 0.47],
                    [-3.6, 0.47],
                    [-4.05, 0.28],
                    [-4.24, -0.15],
                ],
                d=7.03,
                colour="#c2c1bc",
                metal=True,
            )
        ],
    ),
    material="steel sheet, nickel-plated",
    colour="#c2c1bc",
    finish="metal, brushed from top to bottom",
    detail=["A sheet metal clip whose front and rear edges are bent back into the case."],
    refs=[
        ("RIGHT_D", "size and place"),
        ("BA", "from the end"),
        ("AB1", "bent edges"),
        ("T_GND", "with the cable lug under the screw"),
    ],
    build=["Square plate with rounded left and right edge, let into its opening with a dark gap of about 0.3 mm."],
    unknown=["how it is held inside"],
)
P.part(
    "gnd_screw",
    "Ground screw GND",
    "screw",
    dict(
        dia=drw(6.9, "TOP_D", "522.6 to 615.3 px in two views", 0.1),
        h=drw(3.03, "TOP_D", "plate to the top of the dome: 1399.4 to 1440 px", 0.1),
    ),
    dims=dict(
        rim_h=drw(1.6, "TOP_D", "straight knurled rim", 0.15),
        dome_h=drw(1.43, "TOP_D", "dome above the rim", 0.15),
        slot_w=photo(1.7, "BA", "between its two bright edges", 0.3),
        slot_depth=est(1.5, "the slot reaches down to about the rim in the view from above", 0.4),
        teeth=est(40, "counted on the visible half in the close photo: about 20", 4),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP_D+BA",
        tol=0.2,
        base="the plate",
        solids=[
            dict(cyl=[3.6, 3.0], at=[0, 0, -2.9], colour="#a9a8a3", metal=True),
            dict(
                xy=[
                    [
                        r2((3.45 if i % 2 else 3.18) * math.cos(math.pi * i / 40)),
                        r2((3.45 if i % 2 else 3.18) * math.sin(math.pi * i / 40)),
                    ]
                    for i in range(80)
                ],
                h=1.45,
                at=[0, 0, 0.1],
                metal=True,
            ),
            dict(
                rz=[
                    [0, 0.05],
                    [3.0, 0.05],
                    [3.0, 1.5],
                    [3.22, 1.6],
                    [3.05, 1.95],
                    [2.65, 2.35],
                    [2.0, 2.72],
                    [1.1, 2.96],
                    [0, 3.03],
                ],
                metal=True,
            ),
            dict(box=[1.7, 9, 3], at=[0, 0, 1.55], cut=True),
        ],
    ),
    material="steel, nickel-plated",
    colour="#d2d1cd",
    finish="polished, mirror-like dome",
    motion=dict(kind="rotate", axis="x", note="turned by hand or with a coin"),
    refs=[
        ("TOP_D", "side outline"),
        ("RIGHT_D", "round head and slot"),
        ("BA", "close view, slot and teeth"),
        ("AB1", "from the side"),
        ("T_GND", "in use"),
    ],
    build=[
        "Knurled disc 6.9 mm, 1.6 mm high, with a dome of 1.4 mm.",
        "One straight slot across it, 1.7 mm wide, down to the rim.",
        "Its angle differs from photo to photo; in the studio photo it leans about 30 degrees from upright.",
    ],
    unknown=["thread"],
)
P.part(
    "jack_35",
    "3.5 mm stereo socket",
    "socket",
    dict(dia=drw(5.0, "FRONT_D", "797.1 to 864.1 px", 0.1), h=drw(0.5, "TOP_D", "ring stands out of the front wall", 0.1)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(
        ring_inner=drw(4.0, "FRONT_D", "inner edge of the bevel", 0.15),
        bore=drw(3.5, "FRONT_D", "807.1 to 853.8 px", 0.1),
        opening_dia=drw(5.25, "FRONT_D", "dark line round the ring", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="FRONT_D+TOP_D",
        tol=0.15,
        base="the wall; the tube reaches 10 mm into the case",
        solids=[
            dict(rz=[[1.75, -10], [2.5, -10], [2.5, 0.40], [2.35, 0.5], [2.0, 0.5], [1.75, 0.3], [1.75, -10]]),
            dict(cyl=[3.6, 0.5], at=[0, 0, -10.5], colour="#020202"),
        ],
    ),
    standard="jack_3_5_plain_samesky_sj1_353",
    material="black plastic nose",
    colour="#1c1c1e",
    finish="satin",
    refs=[
        ("FRONT_D", "ring and bore"),
        ("TOP_D", "stands 0.5 out"),
        ("FR", "straight photo"),
        ("T_LEFT", "real unit"),
        ("T_PLUG", "with the plug in"),
    ],
    build=["Ring 5.0 mm outside, 3.5 mm bore, front edge bevelled.", "Bore dark, contacts deep inside."],
)
P.part(
    "dc_jack",
    "DC IN socket",
    "socket",
    dict(
        dia=drw(4.15, "RIGHT_D", "black ring: 112.4 to 169.5 px, less its dark gap", 0.2),
        h=est(0.1, "about level with the wall in the angled photos", 0.15),
    ),
    look=dict(type="socket", style="dc_barrel"),
    dims=dict(
        bore=photo(2.9, "BA", "70 px at 23.7 px per mm; the manual's view shows 2.5 white", 0.3),
        pin_dia=est(0.7, "thin bright pin in the bore", 0.3),
        opening_dia=drw(4.25, "RIGHT_D", "outer edge of the dark ring", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="RIGHT_D+BA",
        tol=0.25,
        base="the wall; the socket reaches 9 mm into the case",
        solids=[
            dict(rz=[[1.45, -9], [2.07, -9], [2.07, 0.02], [1.98, 0.1], [1.6, 0.1], [1.45, -0.05], [1.45, -9]]),
            dict(cyl=[3.0, 0.5], at=[0, 0, -9.4], colour="#040405"),
            dict(cyl=[0.7, 7.5], bevel=0.2, at=[0, 0, -9.0], colour="#b9b7b0", metal=True),
        ],
    ),
    standard="dc_barrel",
    material="black plastic, metal pin",
    colour="#202022",
    finish="satin",
    refs=[("RIGHT_D", "place and ring"), ("BA", "bore and pin"), ("T_END", "real unit"), ("T_GND", "with the plug in")],
    build=["Black ring in a round hole across the parting line, bore 2.9 mm, bright pin about 1.5 mm behind the wall."],
    unknown=["exact plug size: the manual only says DC 5 V, 1 A"],
)
P.part(
    "rec_cable",
    "Recording cable, RCA to 3.5 mm stereo plug with ground wire",
    "cable",
    dict(dia=est(3.0, "usual twin audio cable", 0.7)),
    dims=dict(length=est(1500, "coil in the picture of the box contents", 500)),
    profile=dict(kind="path", path=[[0, -40, 1.5], [0, 0, 1.5], [0, 40, 1.5]], dia=3.0, c="est", src="T_BOX", tol=1.0),
    material="black cable, moulded plugs",
    colour="#141416",
    finish="matt",
    detail=[
        "Two phono plugs, red and white, and a thin black wire with a bright fork lug at one end; one 3.5 mm stereo plug and the same ground wire with lug at the other."
    ],
    refs=[("T_BOX", "box contents"), ("T_GND", "plug and lug close up"), ("PAGE", "supplied")],
    build=["Twin cable with two phono plugs and one 3.5 mm plug, ground wire beside it with a fork lug."],
)
P.part(
    "mains_adapter",
    "Mains adapter 5 V 1 A with three plug heads",
    "other",
    dict(
        w=est(60.0, "beside the 103 mm unit in the picture of the box contents", 8),
        d=est(45.0, "as above", 8),
        h=est(35.0, "as above", 10),
    ),
    profile=dict(
        kind="solids",
        c="est",
        src="T_BOX",
        tol=8.0,
        base="the desk",
        solids=[dict(inset=[[1.5, 0], [0, 3], [0, 32], [1.5, 35]], w=60, d=45, r=4)],
    ),
    material="black plastic, printed type plate",
    colour="#18181a",
    finish="satin",
    detail=[
        "Block with a sliding seat for a European, a British or an American plug head and a thin cable with a small round DC plug. No name plate is described: keep it blank."
    ],
    refs=[("T_BOX", "adapter and three plug heads"), ("T_GND", "its plug in the unit"), ("PAGE", "supplied")],
    build=[
        "Rounded block, seat for the plug head at one end, cable with DC plug. Only a rough stand-in: it was never photographed on its own."
    ],
    unknown=["true size of the adapter and its plug heads"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------
P.place("case_b", "lower_case", CX, CY, 0)
P.place("case_a", "upper_case", CX, CY, 0)
FLOOR_A, FLOOR_B = float(H) - float(REC_DEEP), float(FACE_B) + float(REC_DEEP)
mx, my = (SHEET[0] + SHEET[2]) / 2, (SHEET[1] + SHEET[3]) / 2
P.place("sheet_a_c60", "sheet_a", photo(mx, "T_TOP", tol=0.3), photo(my, "T_TOP", tol=0.3), FLOOR_A)
P.place(
    "sheet_b_c60",
    "sheet_b",
    photo(103 - mx, "AB4", "same recess as on the A side", 0.3),
    photo(my, "AB4", tol=0.3),
    FLOOR_B,
    face="bottom",
)
for i, k in enumerate(("sheet_a_white", "sheet_b_white", "sheet_a_blue", "sheet_b_blue")):
    P.place(k, k, 160, 90 + 45 * i, 0, shown=False, note="loose in the box; goes into the same recess instead of the C60 sheet")
for (x, y), n in zip(HUBS, ("left", "right")):
    P.place("hub", f"hub_a_{n}", drw(x, "TOP_D", tol=0.1), drw(y, "TOP_D", tol=0.1), FLOOR_A - HUB_SINK)
    P.place(
        "hub",
        f"hub_b_{n}",
        photo(103 - x, "AB2", "same places as on the A side", 0.3),
        photo(y, "AB2", tol=0.3),
        FLOOR_B + HUB_SINK,
        face="bottom",
    )
P.put(
    "rec_key",
    "top.rec_stop",
    (drw(51.50, "TOP_D", "43.6 to 59.4", 0.1), drw(29.30, "TOP_D", "23.8 to 34.8", 0.1)),
    "recorder",
    "REC/STOP key",
    label="REC/STOP",
    manual_ref="1",
)
for (x, y), key, name, col, ref in zip(
    LAMPS,
    ("power", "usb", "rec", "signal"),
    ("POWER", "USB", "REC", "SIGNAL/PEAK"),
    ("#c8e020", "#ffa640", "#ff4a2a", "#c8e020"),
    "2345",
):
    P.put(
        "lamp",
        f"top.led_{key}",
        (drw(x, "TOP_D", "white lens", 0.15), drw(y, "TOP_D", "white lens", 0.1)),
        "recorder",
        name + " lamp",
        label=name,
        light=col,
        base_z=float(FOIL) - 0.25,
        z_base=float(H) + float(FOIL) - 0.25,
        manual_ref=ref,
    )
for i, (x, y) in enumerate(WELLS):
    top = float(TOP_T if y == 54.37 else H)
    P.place(
        "screw",
        f"screw_{i + 1}",
        drw(x, "TOP_D", tol=0.1),
        drw(y, "TOP_D", tol=0.1),
        top - float(WELL_DEEP),
        face="top",
        rot=[20, 5, 50, 12, 35, 0][i],
    )
P.put(
    "usb_a",
    "front.usb",
    (drw(36.0, "FRONT_D", "middle of the opening", 0.1), drw(8.50, "FRONT_D", "middle of the opening", 0.1)),
    "front",
    "USB socket",
    face="front",
    label="USB",
    manual_ref="10",
)
P.put(
    "jack_35",
    "front.thru",
    (drw(JACKS[0][0], "FRONT_D", tol=0.1), drw(JACKS[0][1], "FRONT_D", tol=0.1)),
    "front",
    "THRU socket",
    face="front",
    label="THRU",
    manual_ref="11",
)
P.put(
    "jack_35",
    "front.input",
    (drw(JACKS[1][0], "FRONT_D", tol=0.1), drw(JACKS[1][1], "FRONT_D", tol=0.1)),
    "front",
    "INPUT socket",
    face="front",
    label="INPUT",
    manual_ref="12",
)
P.place(
    "gnd_plate",
    "gnd_plate",
    float(W),
    drw(42.48, "RIGHT_D", "512.2 to 625.8 px", 0.1),
    drw(7.57, "RIGHT_D", "68.7 to 162.8 px", 0.1),
    face="right",
)
P.place(
    "gnd_screw",
    "gnd_screw",
    float(W) + 0.47,
    drw(42.47, "TOP_D", tol=0.1),
    drw(7.57, "RIGHT_D", tol=0.15),
    face="right",
    rot=GND_TURN,
)
P.put(
    "slide_lever",
    "right.input",
    (drw(32.00, "RIGHT_D", "418.4 to 438.6 px, at PHN", 0.1), drw(9.83, "RIGHT_D", "75.5 to 95.6 px", 0.1)),
    "right end",
    "PHN/LINE switch, at PHN",
    face="right",
    label="PHN LINE",
    position="front",
    manual_ref="7",
)
P.put(
    "slide_lever",
    "right.rate",
    (drw(21.52, "RIGHT_D", "278.0 to 298.2 px, at 192", 0.1), drw(9.83, "RIGHT_D", "75.5 to 95.6 px", 0.1)),
    "right end",
    "192/320 kbps switch, at 192",
    face="right",
    label="192 kbps 320",
    position="front",
    manual_ref="8",
)
P.put(
    "dc_jack",
    "right.dc_in",
    (drw(DC_AT[0], "RIGHT_D", tol=0.1), drw(DC_AT[1], "RIGHT_D", tol=0.15)),
    "right end",
    "DC IN socket",
    face="right",
    label="DC IN",
    manual_ref="9",
)
P.place("rec_cable", "rec_cable", 130, 32, 0, shown=False, note="in the box")
P.place("mains_adapter", "mains_adapter", 170, 32, 0, shown=False, note="in the box")

# ---- 5. printing on the case (white) -------------------------------------------------------------------------------------------------
IV = "#f4f4f4"
P.text("REC/STOP", [47.4, 21.65, 55.35, 22.85], "TP", color=IV, level=float(FOIL), font="bold sans")
P.text("USB", [30.84, 13.15, 35.44, 14.80], "FRONT_D", face="front", color=IV, font="bold sans")
P.print(
    "printed_icon",
    [36.10, 12.85, 41.05, 15.13],
    "FRONT_D",
    face="front",
    color=IV,
    icon="USB trident pointing right: ball, stem, branch up with a ball, branch down with a square, arrow head",
    outlines=TRIDENT,
)
P.text("THRU", [56.86, 13.15, 63.10, 14.77], "FRONT_D", face="front", color=IV, font="bold sans")
P.text("INPUT", [74.65, 13.15, 81.60, 14.77], "FRONT_D", face="front", color=IV, font="bold sans")
for x, w in ((64.45, "THRU"), (73.40, "INPUT")):
    P.print(
        "printed_arc",
        [x - 0.83, 13.14, x + 0.83, 14.80],
        "FRONT_D",
        face="front",
        color=IV,
        centre=[x, 13.97],
        r_outer=0.83,
        arcs=[dict(a0=0, a1=360, w0=0.15, w1=0.15)],
        what=f"ring of the arrow sign beside {w}",
    )
    P.print(
        "printed_icon",
        [x - 0.45, 13.52, x + 0.45, 14.42],
        "FRONT_D",
        face="front",
        color=IV,
        icon="arrow to the right inside the ring",
        outlines=[
            [[x - 0.45, 13.89], [x + 0.2, 13.89], [x + 0.2, 14.05], [x - 0.45, 14.05]],
            [[x + 0.02, 13.52], [x + 0.45, 13.97], [x + 0.02, 14.42], [x - 0.08, 14.32], [x + 0.24, 13.97], [x - 0.08, 13.62]],
        ],
    )
P.text("GND", [40.05, 11.95, 44.70, 13.50], "RIGHT_D", face="right", color=IV, font="bold sans")
P.text("PHN", [31.70, 12.10, 35.05, 13.27], "RIGHT_D", face="right", color=IV, font="bold sans")
P.text("LINE", [26.65, 12.10, 30.25, 13.27], "RIGHT_D", face="right", color=IV, font="bold sans")
P.text("192", [22.90, 12.10, 25.45, 13.27], "RIGHT_D", face="right", color=IV, font="bold sans")
P.text(
    "kbps",
    [18.95, 12.10, 22.05, 13.27],
    "RIGHT_D",
    face="right",
    color=IV,
    font="light sans in the manual, regular on the real unit; capitals KBPS on the first press photos",
)
P.text("320", [15.25, 12.10, 18.35, 13.27], "RIGHT_D", face="right", color=IV, font="bold sans")
P.text("DC IN", [7.45, 11.45, 13.50, 13.07], "RIGHT_D", face="right", color=IV, font="bold sans")
for y0, y1, w in ((34.95, 33.65, "PHN"), (27.15, 28.45, "LINE"), (24.45, 23.15, "192"), (16.70, 18.00, "320")):
    s = 1 if y1 > y0 else -1
    P.print(
        "printed_path",
        [min(y0, y1), 9.98, max(y0, y1), 11.65],
        "RIGHT_D",
        face="right",
        color=IV,
        line_mm=0.19,
        points=[[y0, 11.65], [y0, 10.4], [y0 + s * 0.12, 10.1], [y0 + s * 0.42, 9.98], [y1, 9.98]],
        what=f"hook from {w} to its position",
    )
P.brand([16.95, 4.10, 34.60, 6.90], "RIGHT_D", "maker's mark, white", face="right")

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------------
P.flat_file("TP", "work/flat.json", note="the packet laid on the maker's straight picture")
P.camera_file("AB1", "work/cam-ab1.json", "from the front right corner")
P.camera_file("PP", "work/cam-pp.json", "A side and right end")
P.camera_file("BLUE", "work/cam-bl.json", "A side, blue sheet")
for k in "234":
    P.camera_file(f"AB{k}", f"work/cam-ab{k}.json", "B side, set " + k)
P.gaps = [
    "Size: the product page says 103 x 65 x 14 mm, the manual 107.4 x 65.5 x 16.2 mm. Both are right: 103 x 65 is the case, 13.5 mm its thickness between the faces; 107.4 goes over the left block and the ground screw, 65.5 over the jack rings, 16.2 over both trapezoids.",
    "Not the Tape 2: same case shape (every edge of the A side agrees within 0.1 mm), but mains power instead of a battery, a USB A socket for sticks where the Tape 2 has its card slot, ground screw, two slide switches and DC IN on the right end, a plain block on the left end, lamps beside the hubs in two rows instead of one row in front, other sheets, no gain wheel, no lock slot, no reset.",
    "The first press photos (October 2012) show a pre-series unit: parting line without the step between the jacks, KBPS in capitals. The unit that was sold (Bonedo test) and the manual have the step and kbps in small letters; the packet describes that one.",
    "Which sheet: the maker's straight photo shows the black C60 sheet, so it is the one printed here; the tested unit came with the white and green sheet on it and the other two loose in the box.",
    "The marks of the five other sheets were read by eye from angled press photos laid flat with a solved camera: good to about 0.3 mm. Only the white A sheet could be held against a straight photo of the sold unit: same marks, thinner lines, grey lamp words.",
    "The Blender check build shows all four lamps in one colour and leaves the marks of the B side out: colours and marks are in the piece data.",
    "No foot piece: the unit has no feet, no strap and no clip on any picture.",
    "No inside picture was found (looked for teardown, repair): circuit board, bosses and light guides are not described.",
    "Rear: no straight picture; the angled photos show its upper edge only and the manual names nothing on it: taken as smooth with the parting line.",
    "Left end: no straight picture; the block on it is read from the view from above, the front view and one test photo.",
    "Measured in solved pictures: level of the sheet, rim and disc of the hubs. Estimates: the floor under the sheet, the hidden lower part of the hubs, the depth of the screw wells and of the four holes.",
    "Mains adapter and cable: seen only in one picture of the box contents; sizes are rough estimates.",
    "Looked for pictures on Reloop, Bonedo, DJWORX, Digital DJ Tips, DJ TechTools, Energyson, Audiofanzine, MusicRadar, Full Compass, Thomann, Musicstore, zZounds, Adorama, B&H, Kraft Music, digitec, Hifitest, Reverb, Yahoo Auctions, Hard Off, marktplaats, hifishark, Wikimedia, iFixit. Several of them turned the tool away.",
]
P.brief = dict(
    summary="A recorder that looks like a compact cassette: glossy black case of 103 x 65 mm, 13.5 mm thick between its faces, a trapezoid on both sides, a printed sheet in a sunk window, two square hubs and one ribbed key on a raised black field, four round white lamps in dark rings, a USB socket and two jacks on the front, a polished ground screw, two slide switches and DC IN on the right end.",
    start_from="reloop-tape-2: the same case shape. Change the walls, the lamps, the field round the key and the sheets.",
    new_shapes=[
        "cassette trapezoid with leaning flanks on both faces",
        "fine raised pattern at 0.845 mm",
        "square hub cap with a dished inside and a round disc",
        "knurled ground screw with a dome and a slot on a bent metal plate",
        "raised blocks on both ends",
    ],
    note="Place the unit level for the build. On a real desk it rests on the trapezoid of its B side and its rear edge.",
)
P.play = [
    "Plug in the adapter: POWER lights. Put in a stick: USB lights when it is ready.",
    "Press the key: recording starts and REC blinks; press again: it stops.",
    "SIGNAL/PEAK is green with a signal and red when it is too loud.",
    "PHN or LINE chooses the input, 192 or 320 the quality of the MP3 file.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
