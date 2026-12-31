"""Reloop Tape 2 packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder /home/user/raw/reloop-tape-2/ (see fetch.py of the kit).

Directions: the recorder lies flat, its A side up. x = the long side (103 mm) from the left end, y = the short side (65 mm) from the rear edge
toward the player, z = the thickness (16.2 mm) above the desk; z 0 is the smooth plate of the B side's trapezoid. The edge with the trapezoid
and the jacks is the FRONT. Left end: lock slot, INPUT GAIN, REC FORMAT. Right end: LOCK switch, RESET, USB. The rear edge is plain.
The B side is written as it looks from below with the trapezoid toward you: u = 103 - x."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "reloop-tape-2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
MAN = "manual/234073_Reloop_IM.pdf"
P.source("TOP_D", MAN, page=1, title="Manual p.1: vector drawing of the A side", tag="drw", tol=0.15)
P.source("JACK_D", MAN, page=1, title="Manual p.1: vector drawing of the jack side (our front)", tag="drw", tol=0.15)
P.source(
    "LEFT_D", MAN, page=1, title="Manual p.1: vector drawing of the end with lock slot, gain and format", tag="drw", tol=0.15
)
P.source(
    "RIGHT_D", MAN, page=1, title="Manual p.1: vector drawing of the end with lock switch, reset and USB", tag="drw", tol=0.15
)
P.source(
    "COVER_D",
    MAN,
    page=1,
    title="Manual p.1: vector drawing on the cover, with the pieces that stand out of the sides",
    tag="drw",
    tol=0.15,
)
P.source("SPEC", MAN, page=1, title="Manual p.1: technical data, box contents, names of the 15 numbered parts")
P.source(
    "PAGE",
    url="https://www.reloop.com/reloop-tape-2",
    title="Maker's product page: 103 x 14 x 65 mm, 82 g, contents",
    kind="page",
)
P.source(
    "FR",
    "reloop_234073_Reloop_FR.jpg",
    title="Maker's studio photo: A side straight on, standard foil laid on",
    tag="photo",
    tol=0.4,
)
P.source(
    "BA",
    "reloop_234073_Reloop_BA.jpg",
    title="Maker's studio photo: B side straight on, standard foil laid on",
    tag="photo",
    tol=0.4,
)
P.source(
    "C60A", "reloop_234073_Reloop_AB1.jpg", title="Maker's studio photo: A side with the C60 HiFi foil", tag="photo", tol=0.4
)
P.source(
    "C60B", "reloop_234073_Reloop_AB2.jpg", title="Maker's studio photo: B side with the C60 HiFi foil", tag="photo", tol=0.4
)
P.source(
    "NAVYA",
    "reloop_234073_Reloop_AB3.jpg",
    title="Maker's studio photo: A side with the navy 90 HI-FI foil",
    tag="photo",
    tol=0.4,
)
P.source(
    "NAVYB",
    "reloop_234073_Reloop_AB4.jpg",
    title="Maker's studio photo: B side with the navy 90 HI-FI foil",
    tag="photo",
    tol=0.4,
)
P.source(
    "LEFT", "reloop_234073_Reloop_AB5.jpg", title="Maker's studio photo: left end straight on, 1800 px", tag="photo", tol=0.15
)
P.source(
    "RIGHT",
    "korn_264299_8_0aa9a7.jpg",
    title="Studio photo: right end straight on, 1500 px (music shop's copy)",
    tag="photo",
    tol=0.15,
)
P.source(
    "JACKS",
    "korn_264299_9_7b6fee.jpg",
    title="Studio photo: jack side straight on, 1500 px (music shop's copy)",
    tag="photo",
    tol=0.15,
)
P.source("CARD", "reloop_234073_Reloop_AB8.jpg", title="Maker's studio photo from the front left corner, card half in its slot")
P.source("REN_L", "reloop_234073_Reloop_AB6.jpg", title="Maker's render from the front left corner below, card beside the slot")
P.source("REN_R", "reloop_234073_Reloop_AB7.jpg", title="Maker's render from the front right corner, 1800 px")
P.source("REN_G", "stars-music_tape-2-hd-151542.jpg", title="Maker's render from the front left corner, 1900 px (shop's copy)")
P.source(
    "REN_TOP",
    "co_RDJETAPE2_Front.jpg",
    title="Maker's render: A side straight on, 1800 px (distributor's copy)",
    tag="photo",
    tol=0.2,
)
P.source(
    "REN_JACK",
    "co_RDJETAPE2_Back.jpg",
    title="Maker's render: jack side straight on, 1800 px (distributor's copy)",
    tag="photo",
    tol=0.2,
)
P.source(
    "REN_LEFT",
    "co_RDJETAPE2_SideOne.jpg",
    title="Maker's render: left end straight on, 1800 px (distributor's copy)",
    tag="photo",
    tol=0.2,
)
P.source(
    "REN_RIGHT",
    "co_RDJETAPE2_SideTwo.jpg",
    title="Maker's render: right end straight on, 1800 px (distributor's copy)",
    tag="photo",
    tol=0.2,
)
P.source("USE", "reloop_234073_Reloop_AB9.jpg", title="Maker's picture: on the cable to a laptop, card beside it")
P.source(
    "T_BOX",
    "bonedo_03_Reloop_Tape_2.jpg",
    title="Test photo (Bonedo): box contents, unit with its B side up, extra foil sheets, cables",
)
P.source("T_LEFT", "bonedo_05_Reloop_Tape_2.jpg", title="Test photo (Bonedo): A side from the left end")
P.source("T_JACK", "bonedo_06_Reloop_Tape_2.jpg", title="Test photo (Bonedo): jack side from above")
P.source("T_RIGHT", "bonedo_07_Reloop_Tape_2.jpg", title="Test photo (Bonedo): right end from above, serial label")
P.source("T_REAR", "bonedo_09_Reloop_Tape_2.jpg", title="Test photo (Bonedo): standing on its jack side, rear edge")
P.source("T_KEY", "bonedo_10_Reloop_Tape_2.jpg", title="Test photo (Bonedo): close-up of key, hubs, foil and lamps")
P.source("T_LEFT2", "bonedo_13_Reloop_Tape_2.jpg", title="Test photo (Bonedo): close-up of the left end from the B side")
P.source("T_LIT", "bonedo_14_Reloop_Tape_2.jpg", title="Test photo (Bonedo): plugs in both jacks, lamps lit")
P.source("T_CARD", "bonedo_15_Reloop_Tape_2.jpg", title="Test photo (Bonedo): micro SD card going in")
P.source("T_USB", "bonedo_16_Reloop_Tape_2.jpg", title="Test photo (Bonedo): USB cable plugged in, texture of the case")
P.source("T_PACK", "bonedo_01_Reloop_Tape_2-2048x1365.jpg", title="Test photo (Bonedo): the pack")
P.source("DDJT", "digitaldjtips_Tape-2_2.jpg", title="Test photo (Digital DJ Tips): left end and jack side")

T, C = P.drawing("work/top.json", "TOP_D"), P.drawing("work/cover.json", "COVER_D")
J, L, R = P.drawing("work/jacks.json", "JACK_D"), P.drawing("work/left.json", "LEFT_D"), P.drawing("work/right.json", "RIGHT_D")

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W = pub(103.0, "PAGE", "width; the drawing's scale is set by it")
D = pub(65.0, "PAGE", "their height, our depth; the drawing gives 64.99 with the same scale")
H = drw(14.85, "LEFT_D", "face of the A side above the B side's plate", 0.15)
FOOT = 0.0
FACE_B, PART = drw(1.55, "LEFT_D", "face of the B side", 0.15), drw(8.10, "LEFT_D", "parting line of the two halves", 0.1)
TOP_T, TOP_P = drw(16.10, "LEFT_D", "top of the A trapezoid", 0.1), drw(16.20, "LEFT_D", "smooth plate on the A trapezoid", 0.1)
FOIL = est(-0.75, "the foil lies a little below the face in every angled photo; to be measured", 0.35)

P.identity = dict(
    brand="Reloop",
    model="Tape 2",
    maker="Global Distribution GmbH & Co. KG",
    category="standalone pocket recorder (other)",
    kind="pocket mixtape recorder in the shape of a compact cassette",
    decks=0,
    mixer_channels=0,
    year_released=pub(2018, "SPEC", "manual printed July 2018, in the shops since September 2018"),
    status="discontinued",
    colours=["black, with three sets of exchangeable foils: black and blue 90 (standard), grey C60 HiFi, navy 90 HI-FI"],
    maker_article="234073",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(3.0, "TOP_D", "corner of the outline at the parting line", 0.1),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(16.2, "SPEC", "manual: 16.2 over both trapezoids; the product page says 14"),
        weight_kg=pub(0.082, "PAGE", "manual: 85 g"),
    ),
    measured=dict(
        height_over_both_trapezoids=drw(16.2, "LEFT_D", "over both smooth plates", 0.1),
        thickness_between_the_faces=drw(13.3, "LEFT_D", "A face to B face", 0.1),
        depth_over_the_jack_rings=drw(65.5, "COVER_D", "rings stand 0.5 out of the front", 0.1),
        width_over_wheel_and_lock_lever=drw(104.48, "COVER_D", "wheel 1.03 out on the left, lever 0.45 on the right", 0.15),
        parting_line_above_desk=PART,
    ),
    feet=dict(count=0, note="no feet; on a desk the unit rests on the B side's trapezoid and leans back by about 1.7 degrees"),
    engine=dict(
        body_color="#131316",
        face_color="#131316",
        top_color="#17171a",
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
        color="#131316",
        src="CARD",
    ),
    dict(part="hubs and record key", material="plastic", finish="smooth, glossy", color="#111113", src="T_KEY"),
    dict(
        part="foil",
        material="printed plastic film, self-adhesive",
        finish="matt with a fine woven surface",
        color="#1c1c1d",
        src="T_KEY",
    ),
    dict(
        part="lamp windows", material="clear film over a light guide", finish="pale grey when off", color="#b9b4ae", src="T_KEY"
    ),
    dict(part="screws", material="steel, blackened", finish="semi-gloss", color="#1c1c1e", src="FR"),
]
P.specs = dict(
    power="lithium battery 1200 mAh, 5 to 6 hours; charged over micro USB, DC 5 V 1 A 5 W",
    recording="MP3 320 kbps or WAVE 24 bit 48 kHz (2304 kbps) on a micro SD card up to 128 GB, FAT32",
    consumption="210 mA, 0.1 mA standby",
    weight_kg=pub(0.082, "PAGE"),
    in_the_box="unit, cable RCA to 3.5 mm stereo plug, micro USB cable, stickers: 3 sets with the one on the unit",
)
P.io = [
    dict(panel="front", what="micro SD card slot", count=1),
    dict(panel="front", what="3.5 mm stereo socket THRU (headphones or line out)", count=1),
    dict(panel="front", what="3.5 mm stereo socket INPUT (line or mic)", count=1),
    dict(panel="right", what="micro USB type B (5 V DC in, card reader)", count=1),
]
P.check("width of the drawing's body at the scale of its own depth (65 mm)", 65.0 * 1.58487, 103.0, "PAGE", 0.5)
P.check("depth of the body in the drawing, scale from the 103 mm width", 64.99, 65.0, "PAGE", 0.5)
P.check("thickness over both trapezoids in the end views", 16.20, 16.2, "SPEC", 1.0)
P.check("depth over the jack rings in the cover drawing", 65.49, 65.5, "SPEC", 0.5)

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
    ("round", 27.20, 61.10, 4.70),
    ("round", 75.72, 61.10, 4.70),
    ("square", 37.37, 59.54, 4.10, 3.60),
    ("square", 65.59, 59.54, 3.50, 3.60),
]
PLATE = [[22.56, 64.08], [24.09, 56.18], [78.83, 56.18], [80.36, 64.08]]  # smooth plate on the trapezoid
WELLS = [(2.99, 3.00), (51.46, 3.00), (99.95, 3.00), (2.99, 62.01), (99.95, 62.01), (51.46, 54.49)]
HUBS = [(30.46, 29.30), (72.39, 29.30)]
HOLE_DEEP = est(1.2, "dark floor seen in the flat holes of the test photos", 0.6)
WELL_DIA = photo(4.05, "FR", "bright rim of the wells", 0.2)
WELL_DEEP = est(6.0, "the screw heads sit deep in the wells, below half the case in the angled photos", 2.0)
REC_DEEP = est(1.0, "depth of the label recess: foil 0.75 below the face, foil and glue 0.25", 0.4)


def side_a(z):  # all that is cut out of the A half; z = height above the desk
    cut = [
        dict(box=[86.98, 38.99, 5], r=2.0, at=at(51.46, 26.18, float(H) - float(REC_DEEP)), cut=True),
        dict(inset=[[0.7, 0], [0, 0.45], [0, 3]], w=88.39, d=40.39, r=2.71, at=at(51.46, 26.18, float(H) - 0.45), cut=True),
        dict(box=[17.2, 12.2, 9], r=1.6, at=at(51.46, 29.30, 11.5), cut=True),
    ]
    cut += [dict(cyl=[float(WELL_DIA), 12], at=at(x, y, (TOP_T if y == 54.49 else H) - WELL_DEEP), cut=True) for x, y in WELLS]
    for q in HOLES:
        s = dict(cyl=[q[3], 5]) if q[0] == "round" else dict(box=[q[3], q[4], 5], r=1.2)
        cut.append(dict(s, at=at(q[1], q[2], float(TOP_P) - float(HOLE_DEEP)), cut=True))
    return cut


WALL = 1.8
# ---- 3. pieces -------------------------------------------------------------------------------------------------------------------
TEXTURE = [
    "The satin fields of both faces carry a fine raised pattern: small upright rectangles in straight rows, pitch 0.83 mm across and 0.83 mm deep "
    "(measured on the studio photo over 60 to 90 repeats), each about 0.45 x 0.62 mm and about 0.05 mm high (est), 0.38 mm of flat ground between "
    "the columns and 0.2 mm between the rows. Rows and columns run on through the whole face, also on the trapezoid.",
    "The pattern stops 0.6 mm before the outer edge, 0.6 mm before the label recess, round every screw well (smooth ring to dia 5.3) and at the flank of "
    "the trapezoid. Smooth without pattern: the plate with the four holes, the 6.5 mm square with the letter, all side walls.",
]
P.part(
    "case_a",
    "Upper case half (A side)",
    "chassis",
    dict(w=W, d=D, h=drw(8.10, "LEFT_D", "parting line 8.10 to the smooth plate 16.20", 0.1)),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=drw(3.0, "TOP_D", "outline at the parting line", 0.1),
        draft_mm=drw(0.17, "LEFT_D", "each wall leans in by this from the parting line to the upper edge", 0.05),
        edge_r=drw(0.2, "LEFT_D", "rounding of the upper edge", 0.05),
        recess_w=T["F14"].w,
        recess_d=T["F14"].h,
        recess_r=T["F14"].r,
        recess_floor_w=T["F16"].w,
        recess_floor_d=T["F16"].h,
        recess_depth=REC_DEEP,
        well_dia=WELL_DIA,
        well_depth=WELL_DEEP,
        trapezoid_foot_front_w=drw(69.71, "TOP_D", "F8 at the front edge", 0.15),
        trapezoid_foot_rear_w=drw(60.95, "TOP_D", "straight part of the rear flank between the corners", 0.15),
        trapezoid_height=drw(1.25, "LEFT_D", "above the face", 0.1),
        key_opening_w=T["F33"].w,
        key_opening_d=T["F33"].h,
        key_opening_r=T["F33"].r,
        texture_pitch=photo(0.83, "FR", "12.73 px across and 12.57 px deep in the straight picture", 0.02),
        wall=est(WALL, "usual wall of a small moulded case; no picture of the inside was found", 0.6),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP_D+LEFT_D+JACK_D",
        tol=0.15,
        base="the desk (z 0 = plate of the B side)",
        solids=trapezoid(float(H), 1)
        + [
            dict(xy=[[r2(x - CX), r2(y - CY)] for x, y in PLATE], h=0.10, at=[0, 0, 16.10]),
            dict(inset=[[0, 0], [0.17, 6.56], [0.23, 6.69], [0.37, 6.75]], w=103.0, d=65.0, r=3.0, at=[0, 0, 8.10]),
            dict(box=[26.4, 6, 3.5], at=at(69.2, 65.0, 6.35), cut=True),  # the lower half's tongue between the jacks
        ]
        + side_a(0)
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
    colour="#131316",
    finish="face satin with a fine raised pattern, walls and trapezoid flanks smooth and glossy",
    detail=TEXTURE
    + [
        "Label recess: upper rim 88.39 x 40.39 mm (r 2.71), bevelled inwards by 0.7 mm to 86.98 x 38.99 mm (r 2.0), then straight down to the floor.",
        "Trapezoid: foot line 69.71 mm wide at the front edge, 60.95 mm between the rear corners; its flanks rise 1.17 mm while they move in 0.85 mm and end in a 0.2 mm rounding; corners r 1.6 at the foot, 0.77 at the upper edge, same centre.",
        "Smooth plate on the trapezoid, 0.10 mm proud: corners (22.56, 64.08) (24.09, 56.18) (78.83, 56.18) (80.36, 64.08); it leaves out a ring of 2.64 mm radius round the screw well at (51.46, 54.49).",
        "Four blind holes in that plate: two round, dia 4.70, at x 27.20 and 75.72, y 61.10; two rounded squares, 4.10 x 3.60 at (37.37, 59.54) and 3.50 x 3.60 at (65.59, 59.54), r 1.2.",
        "Letter A, 4.27 x 4.50 mm, raised 0.25 mm, in a smooth square of 6.5 mm (90.49 to 96.99, 53.49 to 59.99) without pattern.",
    ],
    refs=[
        ("TOP_D", "outline, recess, wells, trapezoid"),
        ("LEFT_D", "heights and draft of the walls"),
        ("FR", "pattern, bevels, wells"),
        ("CARD", "gloss of the walls, step for the jacks"),
        ("T_LEFT", "depth of the recess and the holes"),
    ],
    build=[
        "Rounded box 103 x 65 mm, r 3.0, from the parting line 8.10 to 14.85, each wall leaning in 0.17 mm, upper edge rounded 0.2 mm.",
        "Add the trapezoid with its leaning flanks and the 0.10 mm smooth plate.",
        "Cut the label recess with its bevel, the key opening, the six screw wells and the four blind holes.",
        "Cut the openings of the walls (see the sockets and switches) and the step for the tongue of the lower half.",
        "Pattern: repeat one raised rectangle at 0.83 mm as geometry or as a height map, masked by the smooth fields.",
        "Add the raised letter A.",
    ],
    unknown=["inside: bosses, ribs, battery and circuit board were not found on any picture", "true height of the pattern"],
)
B_LETTER = [[7.43, 54.50], [10.84, 54.50], [10.84, 59.00], [7.43, 59.00]]
P.part(
    "case_b",
    "Lower case half (B side)",
    "chassis",
    dict(w=W, d=D, h=drw(9.85, "JACK_D", "desk to the tongue between the jacks", 0.1)),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=drw(3.0, "TOP_D", "outline at the parting line", 0.1),
        face_to_parting_line=drw(6.55, "LEFT_D", "1.55 to 8.10", 0.1),
        tongue_x0=drw(55.95, "JACK_D", "left end of the tongue", 0.1),
        tongue_x1=drw(82.01, "JACK_D", "right end of the tongue", 0.1),
        tongue_h=drw(1.75, "JACK_D", "above the parting line", 0.1),
        step_h=drw(0.38, "JACK_D", "low step from the tongue to x 91.5, under the LINE/MIC switch", 0.1),
        recess_w=T["F14"].w,
        recess_d=T["F14"].h,
        recess_depth=REC_DEEP,
        trapezoid_height=drw(1.45, "LEFT_D", "below the B face", 0.1),
        texture_pitch=photo(0.83, "FR", "same pattern as on the A side", 0.02),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="LEFT_D+JACK_D+TOP_D",
        tol=0.15,
        base="the desk (z 0 = plate of this side)",
        solids=trapezoid(float(FACE_B) - 0.20, -1)
        + [
            dict(xy=[[r2(x - CX), r2(y - CY)] for x, y in PLATE], h=0.12, at=[0, 0, 0]),
            dict(inset=[[0.37, 0], [0.23, 0.06], [0.17, 0.19], [0, 6.55]], w=103.0, d=65.0, r=3.0, at=[0, 0, 1.55]),
            dict(box=[26.05, 2.2, 1.95], at=at(68.98, 63.75, 7.90)),
            dict(box=[9.5, 2.2, 0.58], at=at(86.76, 63.75, 7.90)),
            dict(box=[86.98, 38.99, 3 + float(REC_DEEP)], r=2.0, at=at(51.46, 26.18, 1.55 - 3), cut=True),
        ]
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
    colour="#131316",
    finish="face satin with a fine raised pattern, walls and trapezoid flanks smooth and glossy",
    detail=TEXTURE
    + [
        "The B face has the same recess, trapezoid, plate and four holes as the A face, but no screw wells, no key opening and no lamps.",
        "Tongue: between x 55.95 and 82.01 the front wall rises 1.75 mm above the parting line to the middle line of both jacks; its strip between the jacks is rough and matt in the studio photo. A low step of 0.38 mm goes on to x 91.5.",
        "Letter B, 3.40 x 4.50 mm, raised 0.2 mm, in a smooth square of 6.5 mm near the corner under the REC FORMAT switch (x 6.0 to 12.5, y 53.5 to 60.0), upright as seen from below with the trapezoid toward you.",
    ],
    refs=[
        ("LEFT_D", "heights and draft"),
        ("JACK_D", "tongue and step"),
        ("BA", "face"),
        ("T_LEFT2", "wall, pattern, trapezoid and letter B"),
        ("T_BOX", "B side up"),
    ],
    build=[
        "Rounded box 103 x 65 mm, r 3.0, from 1.55 to 8.10, walls leaning in 0.17 mm toward the face.",
        "Mirror the trapezoid, plate, holes and recess of the A half to this face.",
        "Raise the tongue between the jacks.",
        "Cut the lower halves of the wall openings.",
    ],
    unknown=["inside", "whether the upper and lower half meet in a lip"],
)
HUB_H = est(1.35, "rim of the hub above the floor of the recess; it ends about level with the face in the angled photos", 0.4)
P.part(
    "hub",
    "Square hub cap",
    "other",
    dict(w=T["F19"].w, d=T["F19"].h, h=HUB_H),
    dims=dict(
        corner_r=T["F19"].r,
        inner_w=T["F20"].w,
        inner_r=drw(0.5, "TOP_D", "F20", 0.1),
        ring_dia=photo(10.75, "FR", "bright line round the raised disc", 0.2),
        hollow_dia=photo(12.4, "FR", "dark circle where the dished faces meet the floor round the disc", 0.3),
        disc_dia=T["F22"].w,
        rim_w=photo(0.95, "FR", "flat top of the rim, between its two bright edges", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="est",
        src="TOP_D+FR+T_KEY",
        tol=0.3,
        base="floor of the label recess",
        solids=[
            dict(inset=[[0, 0], [0, 0.85], [0.15, 1.15], [0.5, 1.35], [0.9, 1.35]], w=16.0, d=16.0, r=1.5),
            dict(inset=[[1.8, 0], [0.9, 0.35], [0, 0.95], [0, 2]], w=14.2, d=14.2, r=0.8, at=[0, 0, 0.40], cut=True),
            dict(cyl=[10.75, 0.55], bevel=0.12, at=[0, 0, 0.35]),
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
        ("FR", "bright edges of rim, dish and disc"),
        ("T_KEY", "gloss and depth"),
        ("T_LEFT", "height against the foil"),
    ],
    build=[
        "Rounded square 16 x 16 mm, rim rounded.",
        "Dish the inside with four curved faces.",
        "Add the round disc; leave its sign blank.",
    ],
    unknown=["whether the cap is a piece of its own or moulded with the case half"],
)
RIBS = [45.16 + 1.80 * i for i in range(8)]
KEY_H = drw(0.65, "LEFT_D", "key top 15.50 above the A face 14.85", 0.1)
P.part(
    "rec_key",
    "REC/STOP key",
    "button",
    dict(w=T["F34"].w, d=T["F34"].h, h=KEY_H),
    look=dict(type="button", style="ribbed", cap_color="#121214"),
    dims=dict(
        corner_r=T["F34"].r,
        top_w=T["F35"].w,
        top_d=T["F35"].h,
        rib_w=T["F36"].w,
        rib_len=T["F36"].h,
        rib_h=drw(0.24, "LEFT_D", "ribs 15.51 to 15.75", 0.05),
        rib_pitch=drw(1.80, "TOP_D", "eight ribs", 0.03),
        opening_w=T["F33"].w,
        opening_d=T["F33"].h,
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP_D+LEFT_D",
        tol=0.15,
        base="the A face; the key reaches down through its opening",
        solids=[dict(inset=[[0, -3.0], [0, 0.45], [0.06, 0.59], [0.2, 0.65]], w=15.89, d=10.97, r=1.0)]
        + [dict(box=[0.50, 7.00, 0.26], bevel=0.1, r=0.24, at=[r2(x - 51.46), 0, 0.63]) for x in RIBS],
    ),
    material="plastic, ABS (est)",
    colour="#121214",
    finish="satin, a little less glossy than the hubs",
    detail=[
        "One key across the middle with eight upright ribs. HOLD (2 s) switches the unit on and off, a short press starts and stops the recording."
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "small tact switch under the key", 0.3)),
    refs=[("TOP_D", "plan and ribs"), ("LEFT_D", "heights"), ("FR", "ribs and rounding"), ("T_KEY", "close-up")],
    build=[
        "Rounded block 15.89 x 10.97 mm, r 1.0, upper edge rounded 0.2 mm.",
        "Eight ribs 0.50 x 7.00 x 0.24 mm at 1.80 mm, ends rounded.",
        "Leave a gap of about 0.6 mm to the opening.",
    ],
    unknown=["how it is guided inside"],
)
LED_DIA = photo(3.8, "FR", "pale windows of the foil; the drawing shows 3.0 mm for the hole behind", 0.3)
P.part(
    "lamp",
    "Lamp window",
    "led",
    dict(dia=LED_DIA, h=est(0.1, "flat film window", 0.08)),
    look=dict(type="led", style="round"),
    dims=dict(hole_dia=T["F110"].w),
    material="clear film with a light guide behind it",
    colour="#b9b4ae",
    finish="matt, pale grey when off; lit from the middle outward",
    light=dict(colour="#ff3b2a", where="whole disc, brightest in the middle"),
    detail=["The foil has a round clear window; the light guide behind it ends flat. When off it looks pale grey, not dark."],
    refs=[("TOP_D", "places"), ("FR", "size of the window"), ("T_KEY", "lamps off"), ("T_LIT", "lamps on")],
    build=["Flat disc in the plane of the foil, pale and slightly see-through, with an emitting face behind it."],
)

# ---- the foils: three sets, each an A and a B sheet ------------------------------------------------------------------------------------
# all six straight pictures are the same photograph with the foil's artwork laid on: px -> mm on the foil. The picture is 1.5 % lower than wide
# (seen on the 0.83 mm pattern, the lamps and the case), so both directions have their own scale
SX, SY, X0, Y0, PX0, PY0 = 15.33, 15.07, 51.46, 26.18, 895.6, 821.3
fx, fy = lambda p: round(X0 + (p - PX0) / SX, 2), lambda p: round(Y0 + (p - PY0) / SY, 2)
fbox = lambda x0, y0, x1, y1: [fx(x0), fy(y0), fx(x1), fy(y1)]
WHITE, BLUE, BLACK = "#fafafa", "#68acbf", "#1c1c1d"


class Sheet:
    """the printing of one foil: kept as data of the piece; the standard A foil is printed on the top face as well"""

    def __init__(s, src, top=False):
        s.src, s.top, s.out = src, top, []

    def text(s, words, px, color, **kw):
        r = fbox(*px)
        s.out.append(dict(kind="printed_text", text=words, rect=r, size_mm=round(r[3] - r[1], 2), color=color, **kw))
        if s.top:
            P.text(words, r, s.src, color=color, level=float(FOIL), **kw)

    def add(s, kind, px, color=None, **kw):
        r = fbox(*px)
        s.out.append(dict(kind=kind, rect=r, color=color, **kw))
        if s.top:
            P.print(kind, r, s.src, color=color, level=float(FOIL), **kw)

    def brand(s, px, what):
        r = fbox(*px)
        s.out.append(dict(kind="brand_mark", rect=r, what=what, note="leave blank"))
        if s.top:
            P.brand(r, s.src, what, level=float(FOIL))

    def round(s, x, y, dia, color, line=None, what=None):
        """a printed disc or ring, centre and diameter in px of the picture (across)"""
        c, r = [fx(x), fy(y)], dia / 2 / SX
        box = [round(c[0] - r, 2), round(c[1] - r, 2), round(c[0] + r, 2), round(c[1] + r, 2)]
        if line:
            q = dict(
                kind="printed_arc",
                centre=c,
                r_outer=round(r, 2),
                arcs=[dict(a0=0, a1=360, w0=round(line / SX, 2), w1=round(line / SX, 2))],
            )
        else:
            q = dict(kind="printed_dots", points=[c], dot_mm=round(2 * r, 2))
        q.update(rect=box, color=color, what=what)
        s.out.append(q)
        if s.top:
            P.print(
                q["kind"],
                box,
                s.src,
                color=color,
                level=float(FOIL),
                what=what,
                **{k: v for k, v in q.items() if k in ("centre", "r_outer", "arcs", "points", "dot_mm")},
            )


HUB_CUT, KEY_CUT = [447, 738, 706, 998], [770, 780, 1022, 955]
STRIPES = [(740.5, 749.5), (781.5, 794.5), (826.5, 845.5), (872, 895.5), (917.5, 945.5), (962.5, 995.5)]
LAMPS_PX = [499, 651.5, 1140, 1293.5]


def key_words(s, color, dy=0.0, slash=True):
    s.add("printed_icon", (838, 760 + dy, 860, 780 + dy), color, icon="power sign: ring open at the top with a stroke")
    s.text("HOLD", (873, 764.5 + dy, 935, 779.5 + dy), color)
    s.add(
        "printed_path",
        (943, 769.5 + dy, 955, 779.5 + dy),
        color,
        points=[[fx(943), fy(771 + dy)], [fx(953.7), fy(771 + dy)], [fx(953.7), fy(779.5 + dy)]],
        line_mm=0.2,
    )


def lamp_words(s, color, dy=0.0, slash=True):
    s.text("POWER/REC", (450.5, 1005 + dy, 555, 1017 + dy), color)
    s.text("SD CARD/FULL" if slash else "SD CARD FULL", (591.5, 1005 + dy, 716, 1017 + dy), color)
    s.text("SIGNAL/PEAK", (1080, 1005 + dy, 1196, 1017 + dy), color)
    s.text("BATTERY", (1251, 1005 + dy, 1328, 1017 + dy), color)


def standard(s, side):
    """black and blue foil, called Tape 2.0 / 90"""
    s.add("printed_box", (240, 536, 1552, 1107), BLUE, corner_r=1.3, what="blue ground, whole foil")
    s.add("printed_box", (240, 536, 1552, 721), BLACK, corner_r=1.3, what="black head; only its two rear corners are round")
    s.add("printed_box", (240, 690, 1552, 721), BLACK, corner_r=0.05, what="lower part of the black head, square corners")
    for y0, y1 in STRIPES:
        s.add("printed_box", (240, y0, 440, y1), WHITE, corner_r=0.02, what="white stripe, left")
        s.add("printed_box", (1352, y0, 1552, y1), WHITE, corner_r=0.02, what="white stripe, right")
    s.add("printed_box", (428, 740.5, 1364, 995.5), BLACK, corner_r=1.2, what="black field round hubs and key")
    s.text("Tape", (283, 589, 453, 691), BLUE, font="brush script")
    s.text("2.0", (468, 607, 568, 668), BLUE, font="brush script")
    s.text("NOISE RED.", (1138, 585, 1225, 597), WHITE, font="light sans")
    s.add("printed_line", (593, 601, 1225, 604.5), WHITE, line_mm=0.23, points=[[fx(593), fy(602.7)], [fx(1225), fy(602.7)]])
    s.add("printed_line", (593, 663.5, 1225, 667), WHITE, line_mm=0.23, points=[[fx(593), fy(665.2)], [fx(1225), fy(665.2)]])
    s.text("90", (1294, 566, 1509, 689), WHITE, font="heavy sans")
    x = 311
    s.round(x, 1054, 68, WHITE, what="tape reel sign, left: solid disc with the letter of the side")
    s.text(side, (297, 1038, 326, 1069), BLUE, font="heavy sans")
    s.round(385, 1054, 68, WHITE, line=4, what="tape reel sign, right: ring")
    s.round(385, 1054, 29, WHITE, line=5, what="tape reel sign, right: hub ring")
    s.add(
        "printed_line",
        (311, 1083, 385, 1087),
        WHITE,
        line_mm=0.26,
        points=[[fx(311), fy(1085.2)], [fx(385), fy(1085.2)]],
        what="tape between the two reels",
    )
    s.brand((759, 1032, 1033, 1076) if side == "A" else (755.5, 1032, 1030, 1076), "maker's mark, white outline")
    s.brand((1389, 1032, 1514, 1076), "slanted USB sign, white")
    if side == "A":
        key_words(s, WHITE)
        s.text("REC/STOP", (838, 970, 955, 986), WHITE)
        lamp_words(s, WHITE)
    else:
        s.add(
            "printed_path",
            (751, 825, 1041, 896),
            WHITE,
            points=[[fx(840), fy(894)], [fx(753), fy(894)], [fx(795), fy(828)], [fx(1038), fy(828)], [fx(1020), fy(860)]],
            line_mm=0.35,
            what="slanted frame round the words, open at the lower right",
        )
        s.text("Compact", (799, 838, 992, 872), WHITE, font="heavy italic serif")
        s.text("Mixtape", (842, 875, 1019, 912), WHITE, font="heavy italic serif")
        s.add("printed_frame", (508, 1021.5, 537, 1050), WHITE, line_mm=0.2, corner_r=0.05, what="tick box STEREO")
        s.text("STEREO", (550, 1026, 650, 1044.5), WHITE, font="regular sans")
        s.add("printed_frame", (508, 1059.5, 537, 1087.5), WHITE, line_mm=0.2, corner_r=0.05, what="tick box MONO")
        s.text("MONO", (551, 1063.5, 633, 1081.5), WHITE, font="regular sans")
        s.brand((1084, 1028, 1122, 1080), "crossed-out wheeled bin with bar, white")
        s.brand((1132, 1040, 1170, 1069), "CE sign, white")
        s.text("LOW", (1232, 1018, 1317, 1048), WHITE, font="bold sans")
        s.text("NOISE", (1218.5, 1052, 1329, 1082.5), WHITE, font="bold sans")


COPPER, GREY1, GREY2, REEL, DARK = "#c99c68", "#444444", "#5c5c5c", "#848484", "#171717"


def c60(s, side):
    """grey C60 HiFi foil: a picture of two tape reels behind a window, copper lettering"""
    s.add("printed_box", (240, 536, 1552, 1107), GREY1, corner_r=1.3, what="dark grey ground, whole foil")
    for x, a in ((578, "left"), (1211, "right")):
        s.round(
            x,
            867.5,
            606,
            GREY2,
            what=f"{a} reel, big disc: #5c5c5c outside the window, #848484 inside it (window x 7.5 to 95.4 of the picture field)",
        )
    s.add(
        "printed_frame",
        (275, 717, 1516, 1003),
        "#8c8c8c",
        line_mm=0.25,
        corner_r=0.0,
        what="bevel round the window: light at the left and below, dark above; inside it the reels are lighter",
    )
    for x, a in ((578, "left"), (1211, "right")):
        s.round(x, 867.5, 302, DARK, what=f"{a} reel, black hub behind the square cap")
    s.add(
        "printed_box",
        (273, 563, 1519, 686),
        WHITE,
        corner_r=1.0,
        what="white title field, rear corners round, front corners square",
    )
    s.brand((308, 587, 493, 616), "maker's mark, copper")
    s.text("TAPE", (308, 624.5, 428, 662), COPPER, font="heavy sans")
    s.text("2.0", (434, 624.5, 493, 662), COPPER, font="thin sans")
    s.add("printed_line", (532, 623, 1381, 626), COPPER, line_mm=0.2, points=[[fx(532), fy(624.5)], [fx(1381), fy(624.5)]])
    s.text("NOISE RED.", (532, 630.5, 619, 642.5), COPPER, font="light sans")
    s.add("printed_frame", (1392, 582.5, 1428, 618.5), COPPER, line_mm=0.2, corner_r=0.0, what="tick box mp3")
    s.text("mp3", (1440, 590, 1493, 613), COPPER, font="light sans")
    s.add("printed_frame", (1392, 631, 1428, 667), COPPER, line_mm=0.2, corner_r=0.0, what="tick box wav")
    s.text("wav", (1440, 640, 1486, 655.5), COPPER, font="light sans")
    s.brand((1392, 1025, 1517, 1069), "slanted USB sign, copper")
    if side == "A":
        key_words(s, COPPER, dy=-8)
        s.text("REC/STOP", (838, 972, 955, 988), COPPER)
        lamp_words(s, COPPER, dy=2)
        s.text("C60", (273, 1042, 350, 1073), COPPER, font="thin sans")
        s.text("HiFi", (353, 1042, 431, 1073), COPPER, font="heavy sans")
        s.add(
            "printed_icon",
            (780, 1068, 1009, 1095),
            COPPER,
            icon="tape direction: long bar with half an arrow head at its right end",
            outline=[[fx(780), fy(1085)], [fx(933), fy(1085)], [fx(933), fy(1068)], [fx(1009), fy(1095)], [fx(780), fy(1095)]],
        )
    else:
        s.text("C60", (273, 1030, 356, 1064), COPPER, font="thin sans")
        s.text("HiFi", (359, 1030, 448, 1064), COPPER, font="heavy sans")
        s.add(
            "printed_path",
            (786, 1022, 1006, 1076),
            COPPER,
            points=[[fx(850), fy(1074)], [fx(788), fy(1074)], [fx(820), fy(1024)], [fx(1004), fy(1024)], [fx(990), fy(1050)]],
            line_mm=0.3,
            what="slanted frame round the words",
        )
        s.text("Compact", (824, 1032, 970, 1057), COPPER, font="heavy italic serif")
        s.text("Mixtape", (855, 1060, 990, 1088), COPPER, font="heavy italic serif")
        s.brand((300, 932, 333, 982), "crossed-out wheeled bin with bar, copper")
        s.brand((345, 942, 382, 971), "CE sign, copper")


NAVY, RED, GOLD = "#323361", "#eb4746", "#987a5e"


def navy(s, side):
    """navy 90 HI-FI foil: white title field, red, white and gold stripe"""
    s.add("printed_box", (240, 536, 1552, 1107), NAVY, corner_r=1.3, what="navy ground, whole foil")
    s.add("printed_box", (256, 552, 1536, 862), WHITE, corner_r=0.9, what="white field, rear corners round")
    s.add("printed_box", (256, 803, 1536, 827), RED, corner_r=0.02, what="red stripe")
    s.add("printed_box", (256, 838, 1536, 862), GOLD, corner_r=0.02, what="gold stripe")
    s.text(side, (283, 588, 389, 678) if side == "A" else (291, 588, 392, 678), NAVY, font="heavy italic sans")
    s.brand((422, 587, 573, 611), "maker's mark, navy")
    s.text("TAPE 2.0", (579, 589, 696, 608.5), NAVY, font="heavy italic sans")
    s.add("printed_line", (423, 620.5, 1498, 625.5), NAVY, line_mm=0.33, points=[[fx(423), fy(623)], [fx(1498), fy(623)]])
    s.add("printed_line", (423, 676, 1498, 681), NAVY, line_mm=0.33, points=[[fx(423), fy(678.5)], [fx(1498), fy(678.5)]])
    s.text("NOISE RED.", (1216, 599, 1304, 611) if side == "A" else (1191, 599, 1278, 611), "#3a3a3c", font="light sans")
    s.round(350.5, 852, 148, WHITE, what="white ring round the 90")
    s.round(350.5, 852, 138, NAVY, what="navy disc")
    s.text("90", (300, 818, 401, 887.5), WHITE, font="light sans")
    s.text("HI-FI", (319.5, 939.5, 379, 960), WHITE, font="bold sans")
    s.text("LOW", (1401, 887, 1485, 918), WHITE, font="bold sans")
    s.text("NOISE", (1387, 921.5, 1498, 953), WHITE, font="bold sans")
    s.brand((1388, 978, 1497, 1015), "slanted USB sign, white")
    if side == "A":
        key_words(s, NAVY, dy=-18)
        s.text("REC/STOP", (838, 973.5, 954, 989), WHITE)
        lamp_words(s, WHITE, dy=-0.5, slash=False)
    else:
        s.add(
            "printed_path",
            (769, 892, 1021, 953),
            WHITE,
            points=[[fx(845), fy(951)], [fx(771), fy(951)], [fx(807), fy(894)], [fx(1019), fy(894)], [fx(1003), fy(923)]],
            line_mm=0.3,
            what="slanted frame round the words",
        )
        s.text("Compact", (812, 903, 978, 932), WHITE, font="heavy italic serif")
        s.text("Mixtape", (849, 935, 1003, 966), WHITE, font="heavy italic serif")
        s.brand((805, 1033, 987, 1062), "maker's mark, white")
        s.text("TAPE 2.0", (806, 1067, 987, 1096), WHITE, font="heavy italic sans")
        s.brand((308, 1024, 346, 1070), "crossed-out wheeled bin with bar, white")
        s.brand((356, 1034, 394, 1060), "CE sign, white")


SHEETS = {}
for key, name, art, src, side, more in (
    ("foil_a", "Foil sheet A, black and blue 90 (on the unit)", standard, "FR", "A", "T_KEY"),
    ("foil_b", "Foil sheet B, black and blue 90 (on the unit)", standard, "BA", "B", "T_BOX"),
    ("foil_a_c60", "Foil sheet A, grey C60 HiFi (in the box)", c60, "C60A", "A", "T_BOX"),
    ("foil_b_c60", "Foil sheet B, grey C60 HiFi (in the box)", c60, "C60B", "B", "T_BOX"),
    ("foil_a_navy", "Foil sheet A, navy 90 HI-FI (in the box)", navy, "NAVYA", "A", "T_BOX"),
    ("foil_b_navy", "Foil sheet B, navy 90 HI-FI (in the box)", navy, "NAVYB", "B", "T_BOX"),
):
    S = Sheet(src, top=key == "foil_a")
    art(S, side)
    q = fbox(239.6, 535.7, 1551.5, 1107.0)
    fw, fd = round(q[2] - q[0], 2), round(q[3] - q[1], 2)
    own = lambda pts: [[r2(x - (q[0] + q[2]) / 2), r2(y - (q[1] + q[3]) / 2)] for x, y in pts]
    cut = [rrect(17.0, 17.3, 1.9, *h) for h in HUBS] + ([rrect(16.5, 11.7, 1.4, 51.46, 29.30)] if side == "A" else [])
    P.part(
        key,
        name,
        "label",
        dict(
            w=photo(fw, src, "edge of the artwork", 0.4),
            d=photo(fd, src, "edge of the artwork", 0.4),
            h=est(0.2, "printed sticker film", 0.1),
        ),
        dims=dict(
            corner_r=photo(1.3, src, "corner of the artwork", 0.3),
            hub_cut_w=photo(17.0, src, "opening round the hub", 0.3),
            hub_cut_d=photo(17.3, src, "opening round the hub", 0.3),
            **(
                dict(
                    key_cut_w=photo(16.5, src, "opening round the key", 0.3),
                    key_cut_d=photo(11.7, src, "opening round the key", 0.3),
                    window_dia=LED_DIA,
                )
                if side == "A"
                else {}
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
        colour={"standard": "#1c1c1d", "c60": GREY1, "navy": NAVY}[art.__name__],
        finish="matt with a fine woven surface",
        detail=[
            art.__doc__,
            "Openings: two rounded squares for the hubs"
            + (", one for the key, four clear round windows for the lamps." if side == "A" else "."),
            "The full list of printed marks with places, sizes and colours is under printed.marks.",
        ],
        refs=[(src, "artwork straight on"), (more, "real foil"), ("PAGE", "three sets belong to the unit")],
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
        dia=T["F110"].w * 0 + drw(3.28, "TOP_D", "head of the six screws", 0.1),
        h=est(1.6, "pan head of a self-tapping screw of about 2 mm", 0.5),
    ),
    dims=dict(
        cross=drw(2.46, "TOP_D", "width of the cross slot", 0.1), cross_w=est(0.55, "Phillips cross as seen in the photo", 0.15)
    ),
    profile=dict(
        kind="solids",
        c="est",
        src="TOP_D+FR",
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
    refs=[("TOP_D", "six places, head and cross"), ("FR", "heads in their wells"), ("T_KEY", "screw in its well")],
    build=["Pan head with Phillips cross.", "Seat it deep in the well; only the cross catches light from above."],
    unknown=["thread and length"],
)
WHEEL_OUT = C["F20"]
P.part(
    "gain_wheel",
    "INPUT GAIN thumb wheel",
    "wheel",
    dict(
        w=photo(9.0, "LEFT", "visible part of the rim", 0.3),
        hgt=photo(1.0, "LEFT", "visible height of the rim", 0.15),
        protrude=drw(1.03, "COVER_D", "highest point of the rim in front of the wall", 0.1),
    ),
    look=dict(type="wheel", style="thumb", cap_color="#1b1b1d"),
    dims=dict(
        wheel_dia=est(12.0, "chord 6.65 mm and rise 1.03 mm in the cover drawing give a radius of 5.9 mm", 1.0),
        thickness=drw(0.90, "LEFT_D", "marks of the rim 8.45 to 9.35", 0.1),
        opening_w=L["F44"].w,
        opening_h=L["F44"].h,
        knurl_pitch=est(0.3, "fine ribs of the rim in the studio photo", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="COVER_D+LEFT_D",
        tol=0.3,
        base="the wall; the wheel's axis stands upright, 4.9 mm behind the wall",
        solids=[dict(cyl=[11.8, 0.9], bevel=0.05, at=[0, 0.45, -4.87], axis=[0, -1, 0])]
        + [
            dict(box=[0.12, 0.9, 0.12], at=[r2(5.9 * math.sin(a)), 0, r2(-4.87 + 5.9 * math.cos(a) - 0.03)], colour="#0c0c0d")
            for a in [math.radians(3 * i) for i in range(-16, 17)]
        ],
    ),
    material="plastic",
    colour="#1b1b1d",
    finish="matt, finely knurled rim",
    motion=dict(kind="rotate", axis="z", range_deg=est(270, "thumb wheel potentiometer", 60)),
    refs=[("LEFT_D", "opening and rim"), ("COVER_D", "how far it stands out"), ("LEFT", "knurl"), ("T_LEFT2", "close-up")],
    build=[
        "Flat disc on an upright axis inside the wall.",
        "Fine upright ribs all round.",
        "Only a segment of 6.65 mm chord stands out of the wall.",
    ],
    unknown=["whole diameter: only the segment outside the wall is seen"],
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


lever(
    "format_lever",
    "REC FORMAT slide lever",
    L["F14"].w,
    L["F14"].h,
    drw(1.0, "JACK_D", "F0: 1.0 mm in front of the wall", 0.1),
    (L["F13"].w, L["F13"].h),
    drw(1.97, "LEFT_D", "both positions are drawn: y 53.33 and 55.30", 0.1),
    "LEFT_D+JACK_D",
    ["Two positions: MP3 toward the rear, WAV toward the front."],
    [("LEFT_D", "both positions"), ("LEFT", "opening and lever"), ("T_LEFT2", "close-up")],
    ["MP3", "WAV"],
)
lever(
    "lock_lever",
    "LOCK / UNLOCK / TRANSFER slide lever",
    photo(1.25, "RIGHT", "29 px", 0.1),
    photo(1.30, "RIGHT", "30 px", 0.1),
    drw(0.45, "COVER_D", "F23: 0.45 mm in front of the wall", 0.1),
    (photo(5.2, "RIGHT", "121 px", 0.15), photo(2.1, "RIGHT", "49 px", 0.15)),
    photo(3.0, "RIGHT", "three marks 1.5 mm apart", 0.2),
    "COVER_D+RIGHT",
    ["Three positions 1.5 mm apart: LOCK toward the front, UNLOCK in the middle, TRANSFER toward the rear."],
    [("RIGHT", "opening and lever at LOCK"), ("COVER_D", "how far it stands out"), ("T_RIGHT", "close view")],
    ["LOCK", "UNLOCK", "TRANSFER"],
)
lever(
    "line_mic_lever",
    "LINE/MIC slide lever",
    photo(1.55, "JACKS", "23 px", 0.12),
    photo(1.45, "JACKS", "21 px", 0.12),
    drw(1.0, "COVER_D", "F24: 1.0 mm in front of the wall", 0.1),
    (photo(4.7, "JACKS", "69 px", 0.15), photo(2.5, "JACKS", "36 px", 0.2)),
    drw(1.97, "LEFT_D", "same slide switch as REC FORMAT", 0.15),
    "COVER_D+JACKS",
    ["Two positions: LINE toward the left, MIC toward the right."],
    [("JACKS", "opening and lever at LINE"), ("COVER_D", "how far it stands out"), ("T_JACK", "real photo")],
    ["LINE", "MIC"],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(w=L["F16"].w, hgt=L["F16"].h),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=L["F16"].r, depth=est(3.0, "only darkness is seen behind the wall", 1.5)),
    profile=dict(
        kind="solids",
        c="drw",
        src="LEFT_D",
        tol=0.2,
        base="the wall",
        solids=[dict(box=[7.03, 3.09, 0.06], r=1.0, colour="#050506")],
    ),
    standard="kensington_slot",
    material="opening in both case halves",
    colour="#050506",
    finish="dark",
    refs=[("LEFT_D", "size and place"), ("LEFT", "straight photo"), ("T_LEFT2", "close-up")],
    build=["Cut a rounded slot through the wall across the parting line."],
)
P.part(
    "reset_piece",
    "RESET insert with pin hole",
    "button",
    dict(
        w=photo(4.2, "RIGHT", "98 px", 0.15),
        hgt=photo(1.0, "RIGHT", "23 px", 0.15),
        protrude=est(0.02, "flush with the wall", 0.1),
    ),
    look=dict(type="button", style="recessed", d=1.0),
    dims=dict(hole_dia=R["F8"].w),
    profile=dict(
        kind="solids",
        c="photo",
        src="RIGHT+RIGHT_D",
        tol=0.2,
        base="the wall",
        solids=[dict(box=[4.2, 0.98, 0.05], colour="#1f1f21"), dict(cyl=[1.2, 0.08], at=[0, -0.42, 0], colour="#040404")],
    ),
    material="plastic, rough",
    colour="#1f1f21",
    finish="matt, rougher than the wall",
    motion=dict(kind="press", axis="inward", travel_mm=est(0.3, "tact switch behind a pin hole", 0.2)),
    detail=[
        "A small insert sits on the parting line; the pin hole of 1.2 mm lies half in the upper case and half in the insert, whose edge runs down to it from both sides."
    ],
    refs=[("RIGHT", "straight photo"), ("RIGHT_D", "pin hole"), ("T_RIGHT", "real photo")],
    build=["Cut the opening 4.2 x 1.0 mm on the parting line, fill it with the insert.", "Drill the pin hole 1.2 mm."],
)
P.part(
    "micro_usb",
    "Micro USB socket",
    "socket",
    dict(w=R["F7"].w, hgt=R["F7"].h, h=est(-0.5, "the shell ends a little behind the wall", 0.4)),
    look=dict(type="socket", style="micro_usb"),
    dims=dict(opening_w=R["F6"].w, opening_h=R["F6"].h, corner_r=R["F7"].r),
    profile=dict(
        kind="solids",
        c="drw",
        src="RIGHT_D+RIGHT",
        tol=0.2,
        base="the wall",
        solids=[
            dict(
                xy=[[-3.8, -1.31], [3.8, -1.31], [3.8, 0.45], [2.75, 1.31], [-2.75, 1.31], [-3.8, 0.45]],
                h=0.06,
                colour="#a9abae",
                metal=True,
            ),
            dict(xy=[[-3.4, -0.95], [3.4, -0.95], [3.4, 0.3], [2.5, 0.98], [-2.5, 0.98], [-3.4, 0.3]], h=0.08, colour="#0a0a0b"),
            dict(box=[3.6, 0.45, 0.10], at=[0, -0.25, 0], colour="#1c1c1e"),
        ],
    ),
    material="steel shell, black tongue",
    colour="#a9abae",
    finish="bright metal",
    refs=[
        ("RIGHT_D", "opening and shell"),
        ("RIGHT", "straight photo"),
        ("T_RIGHT", "real photo"),
        ("T_USB", "with the plug in"),
    ],
    build=[
        "Opening with two bevelled lower corners across the parting line.",
        "Metal shell with the same shape inside it, rolled front edge, black tongue in its upper half.",
    ],
)
P.part(
    "micro_sd",
    "Micro SD card slot with finger dishes",
    "socket",
    dict(w=photo(12.1, "JACKS", "178 px", 0.2), hgt=photo(2.0, "JACKS", "29 px", 0.2)),
    look=dict(type="socket", style="sd"),
    dims=dict(
        dish_w=J["F17"].w,
        dish_h=J["F17"].h,
        dish_depth=est(2.2, "hollow round the slot in the angled pictures", 0.8),
        dish_x=drw(24.71, "JACK_D", "middle of the ellipse", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="JACK_D+JACKS",
        tol=0.3,
        base="the wall",
        solids=[
            dict(
                xy=[[r2(5.2 * math.cos(a)), r2(4.16 * math.sin(a))] for a in [2 * math.pi * i / 48 for i in range(48)]],
                h=0.04,
                colour="#1d1d20",
            ),
            dict(box=[12.1, 2.0, 0.06], r=0.2, colour="#060607"),
            dict(box=[11.2, 0.35, 0.07], at=[0, 0.75, 0], colour="#8f9194", metal=True),
        ],
    ),
    material="opening in both case halves; metal card holder behind it",
    colour="#060607",
    finish="dishes finely grained, slot dark",
    detail=[
        "Above and below the slot the front wall is hollowed out for a finger: one ellipse of 10.40 x 8.33 mm, cut by the slot. The card goes in with its printed side up."
    ],
    refs=[
        ("JACK_D", "ellipse"),
        ("JACKS", "slot and dishes straight on"),
        ("CARD", "card half in"),
        ("T_CARD", "real photo with a card"),
    ],
    build=[
        "Hollow the wall with a flattened ball so that its edge is the ellipse.",
        "Cut the slot across the parting line, show the metal card holder behind it.",
    ],
)
P.part(
    "jack_35",
    "3.5 mm stereo socket",
    "socket",
    dict(dia=J["F8"].w, h=drw(0.5, "COVER_D", "ring stands out of the front wall", 0.1)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(ring_inner=J["F10"].w, bore=J["F11"].w, opening_dia=drw(5.3, "JACK_D", "half circles of both case halves", 0.1)),
    profile=dict(
        kind="solids",
        c="drw",
        src="JACK_D+COVER_D",
        tol=0.15,
        base="the wall",
        solids=[
            dict(rz=[[1.75, 0], [2.5, 0], [2.5, 0.40], [2.25, 0.5], [1.95, 0.5], [1.75, 0.35], [1.75, 0]]),
            dict(cyl=[3.5, 0.03], colour="#020202"),
        ],
    ),
    standard="jack_3_5_plain_samesky_sj1_353",
    material="black plastic nose",
    colour="#141416",
    finish="satin",
    refs=[("JACK_D", "ring and bore"), ("COVER_D", "stands 0.5 out"), ("JACKS", "straight photo"), ("T_JACK", "real photo")],
    build=["Ring 5.0 mm outside, 3.5 mm bore, front edge bevelled.", "Bore dark, contacts deep inside."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(
        w=est(17.0, "white sticker below the maker's mark on the right end in one test photo", 2.0),
        d=est(4.0, "as above", 1.0),
        h=est(0.1, "paper sticker", 0.05),
    ),
    dims=dict(corner_r=est(0.5, "rounded corners", 0.3)),
    material="printed sticker",
    colour="#e9e9e6",
    finish="matt white, black lettering",
    detail=["One line of black type: RLP-T2-yy/mm-nnnn. Not on the maker's pictures."],
    refs=[("T_RIGHT", "sticker on the right end"), ("T_CARD", "the same sticker")],
    build=["Thin white sticker with rounded corners; use a made-up number."],
)
P.part(
    "sd_card",
    "Micro SD card (not supplied)",
    "other",
    dict(
        w=est(11.0, "size of the card standard; source still to be added", 0.1),
        d=est(15.0, "size of the card standard; source still to be added", 0.1),
        h=est(0.7, "size of the card standard; source still to be added", 0.1),
    ),
    dims=dict(rib_h=est(1.0, "thickness at the grip edge", 0.1)),
    profile=dict(
        kind="solids",
        c="est",
        src="CARD",
        tol=0.3,
        base="its lower side",
        solids=[
            dict(
                xy=[[-4.85, -7.5], [2.4, -7.5], [4.85, -5.0], [4.85, 0.9], [5.5, 1.6], [5.5, 7.5], [-5.5, 7.5], [-5.5, -6.8]],
                h=0.7,
            ),
            dict(box=[11.0, 0.8, 0.3], at=[0, 7.1, 0.7]),
        ],
    ),
    material="plastic",
    colour="#17171a",
    finish="satin",
    refs=[("CARD", "card half in the slot"), ("T_CARD", "real card")],
    build=["Thin card with its notches and grip edge; no maker's print."],
)
P.part(
    "rec_cable",
    "Recording cable, RCA to 3.5 mm stereo plug",
    "cable",
    dict(dia=est(3.0, "usual twin audio cable", 0.7)),
    dims=dict(length=est(1000, "coil in the picture of the box contents", 400)),
    profile=dict(kind="path", path=[[0, -40, 1.5], [0, 0, 1.5], [0, 40, 1.5]], dia=3.0, c="est", src="T_BOX", tol=1.0),
    material="black cable, moulded plugs",
    colour="#141416",
    finish="matt",
    detail=["Two phono plugs, red and white, at one end, one 3.5 mm stereo plug at the other."],
    refs=[("T_BOX", "box contents"), ("PAGE", "supplied")],
    build=["Twin cable with two phono plugs and one 3.5 mm plug."],
)
P.part(
    "usb_cable",
    "Micro USB cable",
    "cable",
    dict(dia=est(3.2, "usual USB cable", 0.7)),
    dims=dict(length=est(1000, "coil in the picture of the box contents", 400)),
    profile=dict(kind="path", path=[[0, -40, 1.6], [0, 0, 1.6], [0, 40, 1.6]], dia=3.2, c="est", src="T_BOX", tol=1.0),
    material="black cable, moulded plugs",
    colour="#141416",
    finish="matt",
    refs=[("T_BOX", "box contents"), ("USE", "in use")],
    build=["Round cable with a USB type A plug and a micro USB plug."],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------
P.place("case_b", "lower_case", CX, CY, 0)
P.place("case_a", "upper_case", CX, CY, 0)
FLOOR_A, FLOOR_B = float(H) - float(REC_DEEP), float(FACE_B) + float(REC_DEEP)
q = fbox(239.6, 535.7, 1551.5, 1107.0)
mx, my = (q[0] + q[2]) / 2, (q[1] + q[3]) / 2
P.place("foil_a", "foil_a", photo(mx, "FR", tol=0.3), photo(my, "FR", tol=0.3), FLOOR_A)
P.place("foil_b", "foil_b", photo(103 - mx, "BA", tol=0.3), photo(my, "BA", tol=0.3), FLOOR_B, face="bottom")
for k in ("c60", "navy"):
    P.place(f"foil_a_{k}", f"foil_a_{k}", mx, my, FLOOR_A, shown=False)
    P.place(f"foil_b_{k}", f"foil_b_{k}", 103 - mx, my, FLOOR_B, face="bottom", shown=False)
for (x, y), n, f in zip(HUBS, ("left", "right"), ("F19", "F26")):
    P.place("hub", f"hub_a_{n}", T[f].x, T[f].y, FLOOR_A)
    P.place("hub", f"hub_b_{n}", 103 - T[f].x, T[f].y, FLOOR_B, face="bottom")
P.put(
    "rec_key", "top.rec_stop", T["F34"], "recorder", "POWER and REC/STOP key", label="REC/STOP", sublabel="HOLD", manual_ref="1"
)
for key, name, px, f, col, ref in (
    ("power", "POWER/REC", LAMPS_PX[0], "F110", "#ff3b2a", "2"),
    ("card", "SD CARD/FULL", LAMPS_PX[1], "F109", "#ffd84a", "3"),
    ("signal", "SIGNAL/PEAK", LAMPS_PX[2], "F112", "#e4f07a", "4"),
    ("battery", "BATTERY", LAMPS_PX[3], "F111", "#ffd84a", "5"),
):
    P.put(
        "lamp",
        f"top.led_{key}",
        (
            photo(fx(px), "FR", "window in the artwork", 0.4),
            photo(fy(1051.5), "FR", "window in the artwork; the drawing has 42.32", 0.5),
        ),
        "recorder",
        name + " lamp",
        label=name,
        light=col,
        base_z=float(FOIL),
        z_base=float(H) + float(FOIL),
        manual_ref=ref,
    )
for i, (x, y) in enumerate(WELLS):
    top = float(TOP_T if y == 54.49 else H)
    P.place(
        "screw",
        f"screw_{i + 1}",
        drw(x, "TOP_D", tol=0.1),
        drw(y, "TOP_D", tol=0.1),
        top - float(WELL_DEEP),
        face="top",
        rot=[20, 5, 50, 12, 35, 0][i],
    )
P.put("lock_slot", "left.lock_slot", L["F16"], "left end", "Security lock slot", face="left", manual_ref="9")
P.put(
    "gain_wheel",
    "left.gain",
    (L["F44"].x, drw(8.98, "LEFT_D", "middle of the opening", 0.1)),
    "left end",
    "INPUT GAIN wheel",
    face="left",
    label="INPUT GAIN",
    manual_ref="10",
)
P.put(
    "format_lever",
    "left.format",
    (L["F23"].x, L["F23"].y),
    "left end",
    "REC FORMAT switch, at WAV",
    face="left",
    label="REC FORMAT",
    position="WAV",
    manual_ref="11",
)
P.put(
    "lock_lever",
    "right.lock",
    (photo(54.6, "RIGHT", "at LOCK", 0.15), photo(8.05, "RIGHT", "middle of the lever", 0.15)),
    "right end",
    "LOCK / UNLOCK / TRANSFER switch, at LOCK",
    face="right",
    label="LOCK",
    position="LOCK",
    manual_ref="6",
)
P.put(
    "reset_piece",
    "right.reset",
    (R["F8"].x, photo(8.55, "RIGHT", "353 to 376 px", 0.15)),
    "right end",
    "RESET",
    face="right",
    label="RESET",
    manual_ref="7",
)
P.put("micro_usb", "right.usb", R["F7"], "right end", "Micro USB socket", face="right", label="USB / 5V DC IN", manual_ref="8")
P.put(
    "micro_sd",
    "front.card",
    (photo(24.8, "JACKS", "263 to 441 px", 0.2), photo(8.06, "JACKS", "360 to 391 px", 0.2)),
    "jack side",
    "Micro SD card slot",
    face="front",
    manual_ref="12",
)
P.put("jack_35", "front.thru", J["F8"], "jack side", "THRU socket", face="front", label="THRU", manual_ref="13")
P.put("jack_35", "front.input", J["F13"], "jack side", "INPUT socket", face="front", label="INPUT", manual_ref="14")
P.put(
    "line_mic_lever",
    "front.line_mic",
    (photo(88.33, "JACKS", "at LINE", 0.15), photo(9.7, "JACKS", "middle of the lever", 0.15)),
    "jack side",
    "LINE/MIC switch, at LINE",
    face="front",
    label="LINE/MIC",
    position="LINE",
    manual_ref="15",
)
P.place(
    "serial_label",
    "serial_label",
    float(W),
    est(12.0, "below the maker's mark", 2.0),
    est(4.6, "between parting line and lower edge", 1.0),
    face="right",
)
P.place("sd_card", "sd_card", 24.8, 80.0, 0, shown=False, note="loose, goes into the slot of the front")
P.place("rec_cable", "rec_cable", 130, 32, 0, shown=False, note="in the box")
P.place("usb_cable", "usb_cable", 140, 32, 0, shown=False, note="in the box")

# ---- 5. printing on the walls (white, printed on the glossy case) ------------------------------------------------------------------------
IV = "#f4f4f4"
P.brand([2.82, 10.09, 20.38, 12.87], "LEFT_D", "maker's mark, white", face="left")
P.brand([29.25, 10.29, 32.05, 13.79], "LEFT_D", "white padlock with the letter K cut out", face="left")
P.print(
    "printed_icon",
    [38.10, 11.36, 39.16, 12.44],
    "LEFT_D",
    face="left",
    color=IV,
    icon="plus",
    outlines=[
        [[38.10, 11.75], [39.16, 11.75], [39.16, 12.05], [38.10, 12.05]],
        [[38.48, 11.36], [38.78, 11.36], [38.78, 12.44], [38.48, 12.44]],
    ],
)
P.print(
    "printed_icon",
    [40.33, 11.41, 45.21, 12.40],
    "LEFT_D",
    face="left",
    color=IV,
    icon="wedge, high at the rear",
    outline=[[40.42, 12.31], [44.7, 11.50], [40.42, 11.50]],
    line_mm=0.17,
)
P.print("printed_line", [46.38, 11.76, 46.98, 12.05], "LEFT_D", face="left", color=IV, what="minus")
P.text("REC FORMAT", [50.67, 11.58, 57.97, 12.36], "LEFT_D", face="left", color=IV)
P.text("INPUT GAIN", [39.35, 5.03, 45.73, 5.81], "LEFT_D", face="left", color=IV)
P.text("MP3", [51.12, 5.03, 53.48, 5.80], "LEFT_D", face="left", color=IV)
P.text("WAV", [54.97, 5.04, 57.38, 5.80], "LEFT_D", face="left", color=IV)
P.print(
    "printed_lines",
    [42.61, 6.38, 55.28, 7.64],
    "LEFT_D",
    face="left",
    color=IV,
    line_mm=0.09,
    points=[[42.66, 6.38, 42.66, 7.64], [53.33, 6.38, 53.33, 7.64], [55.24, 6.38, 55.24, 7.64]],
)
P.brand([2.82, 9.96, 20.38, 12.74], "RIGHT_D", "maker's mark, white", face="right")
P.text("LOCK", [56.91, 11.02, 60.00, 11.81], "RIGHT_D", face="right", color=IV)
P.text("UNLOCK", [50.76, 11.02, 55.47, 11.81], "RIGHT_D", face="right", color=IV)
P.text("TRANSFER", [43.59, 11.02, 49.52, 11.81], "RIGHT_D", face="right", color=IV)
P.text("POWER / TRANSFER", [27.90, 11.02, 39.08, 11.81], "RIGHT_D", face="right", color=IV)
P.text("RESET", [40.89, 4.81, 44.03, 5.60], "RIGHT_D", face="right", color=IV, font="light sans")
P.text("USB / 5V DC IN", [29.93, 4.81, 37.08, 5.60], "RIGHT_D", face="right", color=IV, font="light sans")
P.print(
    "printed_path",
    [54.65, 9.42, 58.49, 10.69],
    "RIGHT_D",
    face="right",
    color=IV,
    line_mm=0.09,
    points=[[58.49, 10.69], [58.49, 10.05], [54.65, 10.05], [54.65, 9.42]],
    what="line from LOCK to its position",
)
P.print(
    "printed_line",
    [53.10, 9.42, 53.20, 10.69],
    "RIGHT_D",
    face="right",
    color=IV,
    line_mm=0.09,
    points=[[53.15, 9.42], [53.15, 10.69]],
    what="line from UNLOCK to its position",
)
P.print(
    "printed_path",
    [47.81, 9.42, 51.65, 10.69],
    "RIGHT_D",
    face="right",
    color=IV,
    line_mm=0.09,
    points=[[47.81, 10.69], [47.81, 10.05], [51.65, 10.05], [51.65, 9.42]],
    what="line from TRANSFER to its position",
)
P.print(
    "printed_line",
    [42.45, 6.10, 42.55, 7.36],
    "RIGHT_D",
    face="right",
    color=IV,
    line_mm=0.09,
    points=[[42.50, 6.10], [42.50, 7.36]],
    what="line from RESET to the pin hole",
)
P.brand([22.11, 12.78, 27.31, 15.29], "JACK_D", "micro SD sign, white", face="front")
P.text("THRU", [58.74, 13.54, 63.21, 14.69], "JACK_D", face="front", color=IV)
P.text("INPUT", [74.56, 13.54, 79.49, 14.69], "JACK_D", face="front", color=IV)
P.text("LINE/MIC", [85.54, 12.32, 93.08, 13.50], "JACK_D", face="front", color=IV)
P.print(
    "printed_path",
    [80.15, 12.95, 85.00, 14.10],
    "JACK_D",
    face="front",
    color=IV,
    line_mm=0.1,
    points=[[80.15, 14.10], [82.15, 14.10], [82.85, 12.95], [85.00, 12.95]],
    what="line from INPUT to LINE/MIC",
)
P.print(
    "printed_icon", [59.18, 2.29, 62.82, 6.14], "JACK_D", face="front", color=IV, icon="headphones: open ring with two ear pads"
)

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------------
P.gaps = [
    "Size: the product page says 103 x 14 x 65 mm (width, thickness, short side), the manual 107.4 x 65.5 x 16.2 mm. The drawing fits 103 x 65.0 at the case, 65.5 over the jack rings and 16.2 over both trapezoids; the case between its two faces is 13.3 mm thick. 107.4 fits nothing in the drawing (104.5 over wheel and lever); it may be a slip for 104.7.",
    "No foot piece: the unit has no feet, no strap and no clip on any picture.",
    "No inside picture was found (looked for teardown, repair, battery change): circuit board, battery, bosses and light guides are not described.",
    "Rear: no straight picture; one test photo shows the rear edge at an angle: smooth, with the parting line, nothing on it.",
    "The heights of the hubs, the depth of the label recess, the screw wells and the four holes are first estimates.",
    "Bottom: the maker's straight picture of the B side is the A photo retouched (wells filled in); the real B side is seen in two test photos.",
    "Looked for pictures on Reloop, Bonedo, Digital DJ Tips, DJ TechTools, Henley Audio, Musikhaus Korn, Stars Music, Long & McQuade, thedjshop.co.uk, Thomann, Musicstore, Juno, B&H, Sweetwater, Full Compass, eBay, Reverb, Yahoo Auctions, hifishark, Wikimedia, iFixit. Some of them turned the tool away.",
]
P.brief = dict(
    summary="A pocket recorder that looks like a compact cassette: glossy black case of 103 x 65 mm, 13.3 mm thick between its faces, a trapezoid on both sides, a printed foil in a sunk window, two square hubs, one ribbed key between them and four pale lamp windows.",
    start_from="Nothing measured before has this shape. The first model (reloop-tape) has a similar cassette body.",
    new_shapes=[
        "cassette trapezoid with leaning flanks on both faces",
        "fine raised pattern at 0.83 mm",
        "square hub cap with a dished inside and a round disc",
        "thumb wheel that shows only a segment",
        "card slot in an elliptic finger dish",
    ],
    note="Place the unit level for the build. On a real desk it rests on the trapezoid of its B side and its rear edge.",
)
P.play = [
    "HOLD the key for two seconds: the unit goes on or off.",
    "Press the key: recording starts, the POWER/REC lamp turns red; press again: it stops.",
    "INPUT GAIN sets the level; SIGNAL/PEAK is green with a signal and red when it is too loud.",
    "LOCK keeps the key from being pressed in the pocket; TRANSFER makes the unit a card reader on USB.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
