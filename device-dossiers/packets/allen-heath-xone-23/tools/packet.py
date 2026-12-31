"""Allen & Heath Xone:23 packet. Run from the packet folder:
     MEASURE_KIT=<kit folder> /home/user/envs/measure/bin/python tools/packet.py
Places come from the maker's panel drawing at 25.8 px per mm (guide issue 3, page 7) and the dimension drawing (page 17); heights, side
outlines, colours and small shapes come from eight maker photos with solved cameras (three of the Xone:23, five of the sister Xone:23C,
which has the same plate, pan, knobs, caps, keys and screws). x right, y toward the player, z up from the desk, h up from the top face.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "allen-heath-xone-23"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. SOURCES -----------------------------------------------------------------------------------------------------------
OLD, NEW, C, BRO = (
    "manual/AHXONE23.pdf",
    "manual/AP9250_4_X23_UG.pdf",
    "manual/AP9433_5_X23C_UG.pdf",
    "manual/Xone23-23C-Brochure-Final-Web.pdf",
)
P.source("A7", OLD, page=7, title="User guide AP9250 issue 3, p.7: panel drawing, 25.8 px per mm", tag="drw", tol=0.15)
P.source(
    "A17",
    OLD,
    page=17,
    title="User guide AP9250 issue 3, p.17: dimension drawing, rear, top and front view, 8.6 px per mm",
    tag="drw",
    tol=0.1,
)
P.source(
    "A14",
    OLD,
    page=14,
    title="User guide AP9250 issue 3, p.14: exploded view, crossfader on its own, inside photo",
    tag="drw",
    tol=0.5,
)
P.source("A3", OLD, page=3, title="User guide AP9250 issue 3, p.3: packed items (unit, power supply 12 V 2.5 A, mains lead)")
P.source("G1", NEW, page=1, title="User guide AP9250 issue 4, p.1: photo from the front left")
P.source("G7", NEW, page=7, title="User guide AP9250 issue 4, p.7: input channel controls on the panel drawing")
P.source("G8", NEW, page=8, title="User guide AP9250 issue 4, p.8: master controls, crossfader, curve switch, headphone sockets")
P.source("G9", NEW, page=9, title="User guide AP9250 issue 4, p.9: microphone and filter controls")
P.source(
    "G10",
    NEW,
    page=10,
    title="User guide AP9250 issue 4, p.10: rear panel drawing with every socket and word",
    tag="drw",
    tol=0.2,
)
P.source("G14", NEW, page=14, title="User guide AP9250 issue 4, p.14: how the plate comes off, crossfader exchange, inside photo")
P.source("G15", NEW, page=15, title="User guide AP9250 issue 4, p.15: spare parts with part numbers and counts")
P.source("G17", NEW, page=17, title="User guide AP9250 issue 4, p.17: specifications and dimensions", tag="pub")
P.source(
    "C10", C, page=10, title="Xone:23C user guide AP9433 issue 5, p.10: rear panel drawing at twice the size", tag="drw", tol=0.2
)
P.source("C19", C, page=19, title="Xone:23C user guide AP9433 issue 5, p.19: photo of the open unit")
P.source(
    "C22",
    C,
    page=22,
    title="Xone:23C user guide AP9433 issue 5, p.22: specifications, 240 x 320 x 107 mm, dimension drawing",
    tag="pub",
)
P.source("B2", BRO, page=2, title="Brochure Xone:23 and 23C, p.2: close-up of the Xone:23 panel")
P.source("B3", BRO, page=3, title="Brochure Xone:23 and 23C, p.3: the Xone:23 from above, from behind and at an angle")
P.source(
    "TOP",
    "photo/allen-heath_Xone_23C_Front-2800-scaled.jpg",
    title="Maker photo of the sister Xone:23C straight from above",
    tag="photo",
    tol=0.15,
)
P.source(
    "HERO",
    "photo/allen-heath_Xone_23C_3Quarters_Front-2800-scaled.jpg",
    title="Maker photo of the sister Xone:23C from the front",
    tag="photo",
    tol=0.2,
)
P.source(
    "HERO2",
    "photo/allen-heath_Xone_23C_3Quarters_Right-2800-scaled.jpg",
    title="Maker photo of the sister Xone:23C from the front right",
    tag="photo",
    tol=0.2,
)
P.source(
    "REAR",
    "photo/allen-heath_Xone_23C_Back-2800-1-scaled.jpg",
    title="Maker photo of the sister Xone:23C straight from behind",
    tag="photo",
    tol=0.15,
)
P.source(
    "RIGHT",
    "photo/allen-heath_Xone_23C_Right_Side-2800-scaled.jpg",
    title="Maker photo of the sister Xone:23C, right end",
    tag="photo",
    tol=0.15,
)
P.source(
    "LEFT",
    "photo/allen-heath_Xone_23C_Left_Side-2800-scaled.jpg",
    title="Maker photo of the sister Xone:23C, left end",
    tag="photo",
    tol=0.15,
)
P.source(
    "P1",
    "photo/guide23-p1-front-left.jpeg",
    title="Maker photo of the Xone:23 from the front left (guide, page 1)",
    tag="photo",
    tol=0.2,
)
P.source(
    "P3",
    "photo/brochure-p3-angle.png",
    title="Maker photo of the Xone:23 from the front right (brochure, page 3)",
    tag="photo",
    tol=0.2,
)
P.source(
    "CLOSE",
    "photo/brochure-p2-close-up.jpg",
    title="Maker close-up of the Xone:23 panel (brochure, page 2)",
    tag="photo",
    tol=0.2,
)
P.source(
    "USED",
    "photo/yimg_i-img1200x1200-1791102310925qu5w5g.jpg",
    title="Used Xone:23 from above with its power supply",
    tag="photo",
    tol=0.8,
)
P.source(
    "OPEN", "photo/guide23c-p19-inside.jpeg", title="Open Xone:23C: walls with rivets, socket blocks, boards (guide, page 19)"
)
P.source(
    "BOARD",
    "photo/guide23-p14-inside-board.jpeg",
    title="Phono board of the Xone:23 with the back of two RCA blocks (guide, page 14)",
)

T = P.drawing(
    "work/top.json", "A7"
)  # vec-like list read from the 25.8 px/mm drawing; proof: overlay of all 242 marks on the drawing
RW = P.drawing("work/rear-words.json", "G10")

# ---- helpers --------------------------------------------------------------------------------------------------------------
INK = "#e9ecec"  # one white ink for all printing on the Xone:23


def ring(x, y, r, n=40):
    return [[round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


def box(x, y, w, d, r=0.0, n=6):
    """rounded rectangle as an outline"""
    if r <= 0:
        return [[x - w / 2, y - d / 2], [x + w / 2, y - d / 2], [x + w / 2, y + d / 2], [x - w / 2, y + d / 2]]
    out = []
    for cx, cy, a0 in (
        (x + w / 2 - r, y - d / 2 + r, -90),
        (x + w / 2 - r, y + d / 2 - r, 0),
        (x - w / 2 + r, y + d / 2 - r, 90),
        (x - w / 2 + r, y - d / 2 + r, 180),
    ):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append([round(cx + r * math.cos(a), 3), round(cy + r * math.sin(a), 3)])
    return out


def inward(L, d):
    """a closed outline moved inward by d (clockwise or anticlockwise, found from its area)"""
    A = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(L, L[1:] + L[:1]))
    s = 1 if A > 0 else -1
    out = []
    for i, q in enumerate(L):
        a, b = L[i - 1], L[(i + 1) % len(L)]
        n = []
        for u, v in ((a, q), (q, b)):
            k = math.hypot(v[0] - u[0], v[1] - u[1])
            if k > 1e-6:
                n.append((-(v[1] - u[1]) / k * s, (v[0] - u[0]) / k * s))
        nx, ny = sum(p[0] for p in n), sum(p[1] for p in n)
        k = (nx * nx + ny * ny) / len(n)
        out.append([round(q[0] + d * nx / k, 3), round(q[1] + d * ny / k, 3)])
    return out


def fillet(L, R, n=6):
    """corners [x, y] with a radius each -> smooth outline"""
    out = []
    for i, (x, y) in enumerate(L):
        r = R[i] if isinstance(R, (list, tuple)) else R
        ax, ay = L[i - 1]
        bx, by = L[(i + 1) % len(L)]
        ux, uy = ax - x, ay - y
        vx, vy = bx - x, by - y
        lu, lv = math.hypot(ux, uy), math.hypot(vx, vy)
        ux, uy, vx, vy = ux / lu, uy / lu, vx / lv, vy / lv
        ang = math.acos(max(-1, min(1, ux * vx + uy * vy)))
        if r <= 0 or ang > 3.1:
            out.append([x, y])
            continue
        t = r / math.tan(ang / 2)
        cx, cy = x + (ux + vx) / math.hypot(ux + vx, uy + vy) * r / math.sin(ang / 2), y + (uy + vy) / math.hypot(
            ux + vx, uy + vy
        ) * r / math.sin(ang / 2)
        a0 = math.atan2(y + uy * t - cy, x + ux * t - cx)
        a1 = math.atan2(y + vy * t - cy, x + vx * t - cx)
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        for k in range(n + 1):
            a = a0 + d * k / n
            out.append([round(cx + r * math.cos(a), 3), round(cy + r * math.sin(a), 3)])
    return out


def between(A, B, t):
    """an outline part of the way from A to B (same number of points)"""
    return [[round(a[0] + (b[0] - a[0]) * t, 3), round(a[1] + (b[1] - a[1]) * t, 3)] for a, b in zip(A, B)]


def polar(cx, cy, r, deg):
    """degrees from the rear edge, clockwise seen from above"""
    a = math.radians(deg)
    return [round(float(cx) + r * math.sin(a), 3), round(float(cy) - r * math.cos(a), 3)]


# ---- 2. BODY --------------------------------------------------------------------------------------------------------------
W, D = pub(240, "A17"), pub(300, "A17")
FOOT = pub(4.2, "A17")
H = drw(88.2, "A17", "4.2 mm feet + 84.0 mm to the top face", 0.1)
HF = float(H)
PAN = pub(190, "A17")
P.identity = dict(
    brand="Allen & Heath",
    model="Xone:23",
    maker="Allen & Heath",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=tp(2014, "C22", "the task gives 2014; the guide's issue 3 is dated May 2015"),
    status="discontinued (listed under legacy products on the maker's site)",
    colours=["black"],
    naming="2+2 channel analogue mixer with a voltage controlled filter; the Xone:23C is the same mixer with a USB sound card",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(10, "A7", "corner of the top plate", 0.2),
    published=dict(width_mm=pub(240, "C22"), depth_mm=pub(320, "C22"), height_mm=pub(107, "C22"), weight_kg=pub(2.7, "G17")),
    measured=dict(
        pan_width_mm=PAN,
        pan_height_mm=pub(82, "A17"),
        plate_thickness_mm=drw(2.0, "A17", "84.0 to the top face, 82.0 to its underside", 0.1),
        rear_projection_mm=pub(9.6, "A17"),
        front_projection_mm=pub(4.6, "A17"),
        knob_top_above_face_mm=pub(17.93, "A17"),
    ),
    feet=dict(
        count=4,
        diameter_mm=20.8,
        floor_diameter_mm=20.0,
        centres_mm=[dict(x=55, y=30), dict(x=185, y=30), dict(x=55, y=270), dict(x=185, y=270)],
    ),
    engine=dict(
        body_color="#2b2c30",
        face_color="#2b2c30",
        top_color="#232326",
        legend_color=INK,
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
WAIST = [
    [0, 0],
    [240, 0],
    [240, 80],
    [220, 100],
    [220, 200],
    [240, 220],
    [240, 300],
    [0, 300],
    [0, 220],
    [20, 200],
    [20, 100],
    [0, 80],
]
P.bodyd["silhouette_top"] = dict(
    shape="waisted",
    corner_radius_mm=dict(v=10, c="drw", src="A7", tol=0.2),
    points=WAIST,
    mounts=[[8, 70], [8, 230], [232, 70], [232, 230]],
)
P.materials = [
    dict(
        part="top plate",
        material="steel sheet 2.0 mm, powder coated, black print and white UV sensitive ink on top",
        finish="satin black with a fine grain",
        color="#232326",
        src="CLOSE",
    ),
    dict(
        part="pan",
        material="steel sheet 1.3 mm, folded and stamped, powder coated",
        finish="fine leather-like grain, dark grey",
        color="#2b2c30",
        src="RIGHT",
    ),
    dict(part="knobs and fader caps", material="black plastic, satin", finish="satin", color="#17171a", src="HERO"),
]
P.specs = dict(
    weight_kg=2.7,
    packed_weight_kg=4.0,
    power="12 V DC, 1.25 A at the socket; supplied with a 12 V 2.5 A power supply",
    crossfader="VCA, replaceable, part 004-503JIT (standard) or 004-504JIT (Innofader), two curves",
    meters="two columns of nine lights: +10 +6 +3 0 -3 -6 -10 -15 -20",
    printing="UV sensitive ink on the top plate",
    distortion="0.01 % THD+N at the main mix output, +10 dBu",
    frequency_response="10 Hz to 50 kHz, +/-0 dB",
)
P.io = [
    dict(panel="rear", what="RCA phono input, stereo pair", count=2),
    dict(panel="rear", what="RCA line input, stereo pair", count=2),
    dict(panel="rear", what="RCA send and return of the effect loop, stereo pairs", count=2),
    dict(panel="rear", what="RCA monitor and record output, stereo pairs", count=2),
    dict(panel="rear", what="XLR male, balanced main output", count=2),
    dict(panel="rear", what="DC 12 V barrel socket, centre positive", count=1),
    dict(panel="rear", what="earth post", count=1),
    dict(panel="top", what="XLR female, balanced microphone input", count=1),
    dict(panel="front", what="headphone jack 6.35 mm", count=1),
    dict(panel="front", what="headphone jack 3.5 mm", count=1),
]
P.check("top plate width", 240.0, 240, "A17", 0.2)
P.check("front to rear with headphone nut and earth post", 300 + 4.6 + 9.6, 320, "C22", 2.0)
P.check("overall height, small knob on the drawing", 88.2 + 17.93, 107, "C22", 1.0)
P.check("overall height, small knob in the side photos", 88.2 + 18.3, 107, "C22", 1.0)
P.check("pan width, both end photos and the rear photo", 190.1, 190, "A17", 0.3)
P.check("feet, left to right, rear photo", 130.1, 130, "A17", 0.5)

# ---- 3. PIECES ------------------------------------------------------------------------------------------------------------
# 3.1 the pan: own x = x - 120, own y = y - 150, own z = z - 4.2
t = 1.3  # sheet
REARH = dict(  # sockets in the rear wall: x as on the top, z above the desk
    rca=[
        (186.96, 70.5),
        (172.94, 70.5),
        (186.96, 56.5),
        (172.94, 56.5),
        (128.94, 70.5),
        (114.94, 70.5),
        (128.94, 56.5),
        (114.94, 56.5),
        (66.93, 70.5),
        (52.93, 70.5),
        (66.93, 56.5),
        (52.93, 56.5),
        (66.93, 35.4),
        (52.93, 35.4),
        (66.93, 21.4),
        (52.93, 21.4),
    ],
    xlr=[(114.44, 26.8), (89.44, 26.8)],
)
bend = [(2.0, 0), (1.32, 0.12), (0.72, 0.45), (0.28, 1.0), (0.05, 1.6), (0, 2.0)]
flange = [
    [0, 79.6],
    [0, 80.0],
    [0.15, 80.77],
    [0.59, 81.41],
    [1.23, 81.85],
    [2.0, 82.0],
    [10.2, 82.0],
    [10.2, 80.7],
    [2.0, 80.7],
    [1.51, 80.5],
    [1.3, 80.0],
    [1.3, 79.6],
]


def rim(edge, sign):
    """section of a wall's top edge: bent inward, r 2 outside, flange 10.2 deep"""
    return [[round(edge + sign * a, 3), z] for a, z in flange]


FO = fillet(
    [[38.0, 72.2], [201.9, 72.2], [201.9, 46.3], [152.2, 17.6], [38.0, 17.6]], [10, 10, 10, 10, 10], 6
)  # wall level, x and z
FI = fillet(
    [[40.6, 69.3], [199.2, 69.3], [199.2, 47.7], [151.6, 20.2], [40.6, 20.2]], [7.5, 7.5, 7.5, 7.5, 7.5], 6
)  # floor of the panel
EO = fillet(
    [[13.7, 72.3], [286.5, 72.3], [286.5, 18.0], [210.7, 18.0], [200.0, 28.2], [100.0, 28.2], [89.3, 18.0], [13.7, 18.0]],
    [9.5, 9.5, 9.5, 4, 4, 4, 4, 9.5],
    6,
)
EI = fillet(
    [[17.1, 69.9], [283.4, 69.9], [283.4, 20.9], [211.4, 20.9], [200.5, 31.8], [99.5, 31.8], [88.6, 20.9], [17.1, 20.9]],
    [6.5, 6.5, 6.5, 4, 4, 4, 4, 6.5],
    6,
)
STEPS = 5
DEPTH = 0.8
panels = []
for i in range(STEPS):
    q = (i + 0.5) / STEPS
    deep = DEPTH * (i + 1) / STEPS
    f = [[a - 120, b - 4.2] for a, b in between(FO, FI, q)]
    e = [[a - 150, b - 4.2] for a, b in between(EO, EI, q)]
    panels.append(dict(pts=f, d=2 * deep, at=[0, 150, 0], cut=True))
    panels.append(dict(pts=e, d=2 * deep, turn=90, at=[-95, 0, 0], cut=True))
    panels.append(dict(pts=e, d=2 * deep, turn=90, at=[95, 0, 0], cut=True))
notch = [dict(box=[1.7, 306, 4], at=[x - 120, 0, 79.0], cut=True) for x in (39.15, 200.85)] + [
    dict(box=[196, 1.8, 4], at=[0, y - 150, 79.0], cut=True) for y in (16.1, 283.95)
]
seams = [dict(box=[3.0, 0.75, 84], at=[sx * 94.4, sy * 148.32, 2.2], cut=True) for sx in (-1, 1) for sy in (-1, 1)]
tops = [
    dict(box=[160.0, 304, 6], at=[0, 0, 79.6], cut=True),  # wall tops between the notches make room for the bent rims
    dict(box=[194, 266.1, 6], at=[0, 0, 79.6], cut=True),
    dict(pts=rim(-150, 1), d=159.9, turn=90, at=[0.0, 0, 0]),
    dict(pts=rim(150, -1), d=159.9, turn=90, at=[0.0, 0, 0]),
    dict(pts=rim(-95, 1), d=266.0),
    dict(pts=rim(95, -1), d=266.0),
]
PS = [
    ("S1", 55, 5),
    ("S2", 185, 5),
    ("S3", 30, 37.5),
    ("S4", 210, 37.5),
    ("S5", 30, 262.5),
    ("S6", 210, 262.5),
    ("S7", 55, 295),
    ("S8", 185, 295),
]
drill = [dict(cyl=[3.2, 4], at=[x - 120, y - 150, 79], cut=True) for _, x, y in PS]
wall = [dict(cyl=[11.0, 6], at=[x - 120, -152, z - 4.2], axis=[0, 1, 0], cut=True) for x, z in REARH["rca"]]
wall += [dict(cyl=[20.9, 6], at=[x - 120, -152, z - 4.2], axis=[0, 1, 0], cut=True) for x, z in REARH["xlr"]]
wall += [
    dict(cyl=[9.0, 6], at=[150.95 - 120, -152, 21.4 - 4.2], axis=[0, 1, 0], cut=True),
    dict(box=[13.0, 6, 19.6], at=[153.98 - 120, -150, 46.3 - 4.2], cut=True),
    dict(cyl=[6.4, 6], at=[178 - 120, 147, 16.4 - 4.2], axis=[0, 1, 0], cut=True),
    dict(cyl=[9.6, 6], at=[195 - 120, 147, 21.95 - 4.2], axis=[0, 1, 0], cut=True),
]
P.part(
    "pan",
    "Lower pan",
    "chassis",
    dict(
        w=PAN, d=drw(300, "A17", "front and rear wall flush with the plate's edges, photo y 0.1 and 300.2", 0.2), h=pub(82, "A17")
    ),
    look=dict(type="chassis"),
    dims=dict(
        sheet=photo(1.3, "RIGHT", "thickness seen in the corner seams", 0.2),
        bottom_bend_r=drw(2.0, "A17", "bend line 1.75 mm above the bottom", 0.3),
        rim_bend_r=drw(2.0, "A17", "bend line 1.75 mm below the plate, front and rear; photo 1.8 to 2.1", 0.3),
        flange_deep=drw(10.2, "A14", "inward flange, front and rear 10.2, ends 10.0 to 10.3", 0.5),
        flange_hole_dia=drw(3.2, "A14", "one hole under each plate screw", 0.5),
        notch_w=drw(
            1.7, "A17", "slots beside the rims, x 38.3 to 40.0 and 200.0 to 201.7, y 15.2 to 17.0 and 283.0 to 284.9", 0.15
        ),
        notch_bottom_z=drw(83.2, "A17", "above the desk", 0.15),
        seam_w=photo(0.75, "RIGHT", "open seam at each corner, y 1.3 to 2.1 from the outer face", 0.15),
        panel_depth=photo(0.8, "RIGHT", "sunk panels in the front and both ends", 0.2),
        panel_bevel_w=photo(2.6, "RIGHT", "slope between wall and panel floor, 2.4 to 3.5", 0.4),
        rca_hole_dia=drw(11.0, "C10", "round hole for each RCA socket, bare metal edge", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="RIGHT",
        tol=0.4,
        base="underside of the pan, 4.2 mm above the desk; x from the middle, y from the middle toward the player",
        solids=[dict(inset=[[a, z] for a, z in bend] + [[0, 82]], w=190, d=300, r=0.4)]
        + [dict(box=[190 - 2 * t, 300 - 2 * t, 90], at=[0, 0, t], cut=True)]
        + tops
        + notch
        + seams
        + panels
        + drill
        + wall,
    ),
    material="steel sheet 1.3 mm",
    colour="#2b2c30",
    finish="powder coat with a fine leather-like grain, satin; bare bright metal at the edges of the RCA holes and on small patches between L and R",
    detail=[
        "190 mm wide, 25 mm narrower than the plate on each side, as deep as the plate.",
        "Front wall: sunk panel with a cut corner (30 degrees) from x 152 to 202. Ends: sunk panel with a raised trapezoid at the bottom, y 89 to 211.",
        "The top edges are bent inward to flanges between narrow slots; the four corners are open seams.",
        "The rear wall is plain apart from the holes.",
    ],
    refs=[
        ("A17", "rear and front view with 190, 82 and 84 mm"),
        ("A14", "flanges, slots, seams and holes in the exploded view"),
        ("RIGHT", "right end: sunk panel, seams, grain"),
        ("LEFT", "left end"),
        ("HERO", "front wall"),
        ("P1", "front wall and left end of the Xone:23"),
        ("OPEN", "inside of the walls"),
    ],
    build=[
        "Fold a 1.3 mm box 190 x 300 x 82 mm with r 2 bends at the bottom, no lid.",
        "Bend the top edges inward to 10.2 mm flanges (r 2) between the slots; leave the corners open by 0.75 mm.",
        "Press the three sunk panels 0.8 mm deep with a 2.6 mm slope.",
        "Cut the socket holes and drill the eight flange holes under the plate screws.",
        "Print the brand zones and the words last (see prints).",
    ],
    unknown=[
        "underside: screws, vents and label were not seen in any picture",
        "rivets and stand-offs inside are only seen in one photo of the open 23C",
    ],
)

# 3.2 the top plate: own x = x - 120, own y = y - 150
OUT = [[round(x - 120, 3), round(y - 150, 3)] for x, y in T["PLATE"].pts]
KNOBS_S = ["INPUT1", "INPUT2", "INPUT3", "INPUT4", "MASTER", "MONITOR", "CUEMIX", "PHONES", "MICLEVEL", "MICHF", "MICLF"]
KNOBS_L = ["HF1", "MF1", "LF1", "HF2", "MF2", "LF2", "RES", "FREQ"]
KEYS = ["FILTER1", "FILTER2", "CUE1", "CUE2", "EXT", "HPF", "LPF"]
c0 = lambda q: (float(q.x) - 120, float(q.y) - 150)
HOLES = [ring(*c0(T[f"HOLE{i}"]), 2.0) for i in (1, 2, 3, 4)]
HOLES += [ring(*c0(T["K_" + k]), 3.6, 28) for k in KNOBS_S + KNOBS_L]
HOLES += [ring(*c0(T["XLR_MIC"]), 10.0, 48)]
HOLES += [box(*c0(T["KEY_" + k]), 16.4, 9.4, 0.9) for k in KEYS]
HOLES += [box(*c0(T[f"LED_{s}{i}"]), 2.87, 5.39, 0.8, 5) for s in "LR" for i in range(9)]
HOLES += [box(0, 212.02 - 150, 2.89, 52.04).copy() and box(x - 120, 212.02 - 150, 2.89, 52.04) for x in (60, 180)]
HOLES += [box(0, 281.27 - 150, 58.0, 3.49)]
HOLES += [box(*c0(T["SWITCH_CURVE"]), 9.5, 4.5, 0.9)]
HOLES += [ring(x - 120, y - 150, 1.75, 24) for _, x, y in PS] + [ring(x - 120, 281.25 - 150, 1.75, 24) for x in (70, 170)]
HOLES += [ring(x - 120, y - 150, 1.2, 20) for x, y in ((83.1, 20.85), (102.9, 40.65))]
sink = [[0, 0.32], [1.6, 0.36], [3.19, 1.96], [3.19, 2.4], [0, 2.4]]
fsink = [[0, 0.6], [2.245, 0.6], [2.245, 2.4], [0, 2.4]]
P.part(
    "top_plate",
    "Top plate",
    "plate",
    dict(w=W, d=D, h=drw(2.0, "A17", "84.0 minus 82.0; end photos 1.87 to 1.95 with paint edge", 0.1)),
    look=dict(type="plate"),
    dims=dict(
        corner_r=drw(10, "A7", "all twelve corners of the waisted outline", 0.2),
        waist_w=drw(200, "A7", "between y 100 and 200", 0.15),
        rack_hole_dia=drw(4.0, "A7", "line centre; four holes", 0.1),
        countersink_dia=drw(6.38, "A7", "ten countersunk screws", 0.1),
        edge_round=photo(0.35, "LEFT", "rounded upper edge, 0.3 to 0.5", 0.15),
        led_window_w=drw(2.87, "A7", "outside of the line", 0.1),
        led_window_d=drw(5.39, "A7", "outside of the line", 0.1),
        fader_slot_w=drw(2.89, "A7", tol=0.1),
        crossfader_slot_w=drw(3.49, "A7", tol=0.1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="A7",
        tol=0.15,
        base="underside of the plate, 86.2 mm above the desk; x and y from the middle",
        solids=[
            dict(xy=OUT, holes=HOLES, h=1.7),
            dict(xy=inward(OUT, 0.1), holes=HOLES, h=0.15, at=[0, 0, 1.7]),
            dict(xy=inward(OUT, 0.3), holes=HOLES, h=0.15, at=[0, 0, 1.85]),
        ]
        + [dict(rz=sink, at=[x - 120, y - 150, 0], cut=True) for _, x, y in PS]
        + [dict(rz=sink, at=[x - 120, 281.25 - 150, 0], cut=True) for x in (70, 170)]
        + [dict(rz=fsink, at=[x - 120, y - 150, 0], cut=True) for x in (60, 180) for y in (184, 240)],
    ),
    material="steel sheet 2.0 mm",
    colour="#232326",
    finish="satin black print on dark grey textured powder coat; the edge shows the grey coat, the black stops 0.3 mm before it",
    printed="all lettering in white UV sensitive ink; the two EQ fields and the meter field are printed in a slightly glossier black",
    detail=[
        "Waisted outline: 240 mm wide at both ends, 200 mm between y 100 and 200, 45 degree shoulders, every corner r 10.",
        "Four plain 4.0 mm rack holes in the ears.",
        "A white line 1.8 mm wide runs 3.4 mm inside the edge and stops around the four screws at the front and rear edge.",
    ],
    refs=[
        ("A7", "outline, holes, windows and printing at 25.8 px per mm"),
        ("A17", "2.0 mm thick, 240 x 300 mm"),
        ("TOP", "real plate from above"),
        ("CLOSE", "grain, print and windows"),
        ("A14", "the plate lifted off"),
    ],
    build=[
        "Cut the outline from a 2 mm sheet, round the upper edge by 0.35 mm.",
        "Cut every opening in the list, sink the ten screw holes 90 degrees to 6.4 mm.",
        "Coat dark grey, print the face black up to 0.3 mm before the edge, then the white print.",
    ],
    unknown=["size of the hidden shaft holes under the knobs (7.2 mm assumed for a 7 mm bush)"],
)

# 3.3 foot
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=drw(20.8, "A17", "at the pan; 20.0 at the floor", 0.2), h=FOOT),
    look=dict(type="foot"),
    dims=dict(floor_dia=drw(20.0, "A17", tol=0.2)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [9.7, 0], [10.0, 0.3], [10.38, 4.0], [10.38, 4.2], [0, 4.2]],
        base="desk",
        c="drw",
        src="A17",
        tol=0.2,
    ),
    material="black rubber or soft plastic (seen only from the side)",
    colour="#111113",
    finish="matt",
    refs=[("A17", "side outline, 4.2 mm high, 130 mm apart"), ("RIGHT", "both feet from the side"), ("REAR", "both rear feet")],
    build=["Turn the outline.", "Fix one at each centre: x 55 and 185, y 30 and 270."],
    unknown=["underside and fixing screw"],
)

# 3.4 knobs
SMALL = [
    [0, 2.09],
    [6.02, 2.09],
    [6.22, 2.26],
    [6.26, 2.43],
    [6.25, 2.6],
    [6.11, 2.94],
    [5.89, 3.28],
    [5.62, 3.62],
    [5.47, 3.95],
    [5.4, 4.46],
    [5.37, 5.14],
    [5.32, 6.84],
    [5.29, 8.54],
    [5.24, 10.24],
    [5.2, 11.94],
    [5.16, 13.64],
    [5.13, 15.34],
    [5.08, 16.35],
    [4.95, 17.03],
    [4.76, 17.37],
    [4.34, 17.71],
    [3.92, 17.88],
    [3.25, 18.05],
    [2.1, 18.22],
    [0, 18.3],
]
LARGE = [
    [0, 0.95],
    [7.7, 0.95],
    [7.82, 1.1],
    [7.84, 1.65],
    [7.81, 2.34],
    [7.77, 3.02],
    [7.73, 3.37],
    [7.62, 3.71],
    [7.4, 4.06],
    [7.26, 4.23],
    [7.05, 4.4],
    [6.86, 4.57],
    [6.63, 4.74],
    [6.38, 4.92],
    [6.23, 5.09],
    [6.18, 5.26],
    [6.14, 5.78],
    [6.04, 7.15],
    [5.94, 8.87],
    [5.84, 10.59],
    [5.74, 12.31],
    [5.7, 13.0],
    [5.57, 13.68],
    [5.39, 14.03],
    [5.26, 14.2],
    [5.09, 14.37],
    [4.68, 14.54],
    [4.24, 14.72],
    [3.1, 14.83],
    [2.0, 14.95],
    [0, 15.05],
]


def knob_solids(L, low, pointer_low, pointer_w, r_low, r_top, top, flute=1.3, deep=0.5):
    """the turned body, five flutes 60 degrees apart, the white pointer in the sixth place (toward the rear)"""
    S = [dict(rz=L)]
    lean = (r_low - r_top) / (top - low)
    for k in range(1, 6):
        a = math.radians(60 * k)
        ux, uy = math.sin(a), -math.cos(a)
        r0 = r_low + flute / 2 - deep
        S.append(dict(ball=flute, at=[r0 * ux, r0 * uy, low + flute / 2], cut=True))
        S.append(
            dict(cyl=[flute, top - low + 3], at=[r0 * ux, r0 * uy, low + flute / 2], axis=[-lean * ux, -lean * uy, 1], cut=True)
        )
    fat = [[r + (0.1 if r else 0), z + (0.1 if z > top - 1.5 else 0)] for r, z in L]
    S.append(dict(rz=fat, within=dict(box=[pointer_w, 9.0, top + 2 - pointer_low], at=[0, -4.6, pointer_low]), colour=INK))
    return S


P.part(
    "knob_small",
    "Small knob",
    "knob",
    dict(
        dia=photo(12.52, "RIGHT", "skirt; drawing 12.48", 0.1),
        h=photo(18.3, "RIGHT", "above the plate; drawing 17.93", 0.15),
        top_dia=photo(9.5, "RIGHT", "where the top starts to round", 0.3),
    ),
    look=dict(type="knob", style="pointer", cap_color="#17171a", body_color="#17171a", pointer_color=INK),
    dims=dict(
        body_dia_low=photo(10.8, "RIGHT", "4.5 mm above the plate", 0.1),
        body_dia_high=photo(10.16, "RIGHT", "16.4 mm above the plate", 0.1),
        skirt_gap=photo(2.09, "RIGHT", "underside of the skirt above the plate; the nut shows here", 0.15),
        pointer_w=photo(1.33, "TOP", "white line", 0.1),
        pointer_low=photo(3.5, "HERO", "the line ends at the top of the skirt", 0.3),
        flute_w=photo(1.3, "RIGHT", "five round-ended grooves", 0.2),
        flute_low=photo(6.2, "RIGHT", "lower end above the plate", 0.2),
        flute_deep=est(0.5, "read from the notch in the outline of the top, 0.3 to 0.7", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=SMALL,
        solids=knob_solids(SMALL, 6.2, 3.5, 1.33, 5.33, 5.08, 18.3),
        base="top face of the plate",
        c="photo",
        src="RIGHT",
        tol=0.1,
    ),
    material="black plastic",
    colour="#17171a",
    finish="satin, white pointer line let in flush",
    detail=[
        "Five grooves 60 degrees apart, the white pointer takes the sixth place (the drawing shows them 72 degrees apart, the photos do not).",
        "The pointer runs from near the centre over the edge down to the skirt.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "A7", "end marks at 150 degrees left and right", 3)),
    mount="push fit on the shaft of a potentiometer (shaft not seen)",
    maker_part="AJ7304",
    refs=[
        ("A17", "side outline from the rear and the front"),
        ("A7", "from above"),
        ("G15", "part AJ7304, 11 places"),
        ("RIGHT", "real side outline, grooves and nut"),
        ("REAR", "from behind"),
        ("TOP", "from above"),
    ],
    build=[
        "Turn the outline.",
        "Cut five 1.3 mm grooves with round lower ends, 0.5 mm deep.",
        "Inlay the white line 1.33 mm wide.",
    ],
    unknown=["shape of the shaft hole"],
)
P.part(
    "knob_large",
    "Large knob",
    "knob",
    dict(
        dia=photo(15.68, "HERO", "skirt; drawing 15.84", 0.15),
        h=photo(15.05, "HERO", "above the plate; drawing 14.2 to 15.3", 0.3),
        top_dia=photo(10.8, "HERO", "where the top starts to round", 0.3),
    ),
    look=dict(type="knob", style="pointer", cap_color="#17171a", body_color="#17171a", pointer_color=INK),
    dims=dict(
        body_dia_low=photo(12.28, "HERO", "5.8 mm above the plate", 0.15),
        body_dia_high=photo(11.4, "HERO", "13 mm above the plate", 0.15),
        skirt_gap=photo(0.95, "HERO", "underside of the skirt above the plate", 0.2),
        pointer_w=photo(1.33, "TOP", "white line", 0.1),
        pointer_low=photo(4.5, "HERO", "the line ends on the shoulder of the skirt", 0.3),
        flute_w=photo(1.3, "HERO", "five round-ended grooves", 0.2),
        flute_low=photo(7.8, "HERO", "lower end above the plate", 0.3),
        flute_deep=est(0.5, "same as on the small knob", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=LARGE,
        solids=knob_solids(LARGE, 7.8, 4.5, 1.33, 6.0, 5.7, 15.05),
        base="top face of the plate",
        c="photo",
        src="HERO",
        tol=0.15,
    ),
    material="black plastic",
    colour="#17171a",
    finish="satin, white pointer line let in flush",
    detail=["Same family as the small knob, wide round shoulder, same grooves and pointer."],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "A7", "end marks at 150 degrees left and right", 3)),
    mount="push fit on the shaft of a potentiometer (shaft not seen)",
    maker_part="AJ7305",
    refs=[
        ("A17", "side outline"),
        ("A7", "from above"),
        ("G15", "part AJ7305, 8 places"),
        ("HERO", "real outline"),
        ("HERO2", "real outline"),
        ("CLOSE", "close-up"),
    ],
    build=[
        "Turn the outline.",
        "Cut five 1.3 mm grooves with round lower ends, 0.5 mm deep.",
        "Inlay the white line 1.33 mm wide.",
    ],
    unknown=["shape of the shaft hole"],
)
hexa = lambda af, turn=0: [
    [
        round(af / math.sqrt(3) * math.cos(math.radians(60 * k + turn)), 3),
        round(af / math.sqrt(3) * math.sin(math.radians(60 * k + turn)), 3),
    ]
    for k in range(6)
]
P.part(
    "pot_nut",
    "Potentiometer nut",
    "screw",
    dict(
        dia=photo(12.7, "RIGHT", "across the corners", 0.3),
        h=photo(1.9, "RIGHT", "above the plate, just under the skirt of the small knob", 0.2),
    ),
    look=dict(type="screw", style="hex_nut"),
    dims=dict(
        across_flats=photo(11.0, "RIGHT", "two faces seen from the side; drawing 11.1", 0.3),
        hole_dia=est(7.0, "usual thread M7 of a 9 mm potentiometer; hidden under the knob", 0.6),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="RIGHT",
        tol=0.3,
        base="top face of the plate",
        solids=[
            dict(
                xy=hexa(11.0),
                holes=[ring(0, 0, 3.5, 32)],
                h=1.9,
                within=dict(rz=[[0, 0], [6.6, 0], [6.6, 1.35], [5.5, 1.9], [0, 1.9]]),
                metal=True,
                colour="#2f3032",
            )
        ],
    ),
    material="steel, blackened",
    colour="#2f3032",
    finish="blackened metal, bright on the edges (the parts list calls it BK, black)",
    detail=["Shows as a dark ring under the small knobs, hidden under the large ones."],
    maker_part="AB8172",
    refs=[
        ("G15", "part AB8172 pot nut BK, 19 places, under the knobs"),
        ("A17", "nuts in the rear view"),
        ("RIGHT", "nut under the small knob"),
        ("REAR", "nuts under the rear row of knobs"),
    ],
    build=["Hexagon 11 mm across flats, 1.9 mm high, upper corners chamfered."],
)

# 3.5 fader cap, levers, crossfader
WIDE = [
    [-10.05, 0],
    [-9.75, 5.75],
    [-9.45, 11.5],
    [-9.38, 13.0],
    [-9.2, 13.8],
    [-8.85, 14.4],
    [-8.3, 14.8],
    [-7.5, 15.0],
    [-5.0, 14.82],
    [-2.5, 14.63],
    [0, 14.55],
    [2.5, 14.63],
    [5.0, 14.82],
    [7.5, 15.0],
    [8.3, 14.8],
    [8.85, 14.4],
    [9.2, 13.8],
    [9.38, 13.0],
    [9.45, 11.5],
    [9.75, 5.75],
    [10.05, 0],
]
half = [
    [4.8, 0],
    [4.77, 0.2],
    [4.67, 0.7],
    [4.57, 1.2],
    [4.41, 2.1],
    [4.13, 3.8],
    [3.89, 5.5],
    [3.7, 7.2],
    [3.55, 8.9],
    [3.42, 10.6],
    [3.34, 11.5],
    [3.27, 12.3],
    [3.2, 12.9],
    [3.06, 13.4],
    [2.9, 13.7],
    [2.6, 14.05],
    [2.4, 14.25],
    [2.0, 14.6],
    [1.6, 14.75],
    [0.9, 15.0],
]
NARROW = [[-a, z] for a, z in half] + [[a, z] for a, z in half[::-1]]
shrink = lambda L, dx, dz: [
    [round(x - math.copysign(min(abs(x), dx), x), 3), round(max(0, z - (dz if z > 1 else 0)), 3)] for x, z in L
]
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(20.1, "HERO", "along the line; drawing 20.2", 0.15),
            d=photo(9.6, "RIGHT", "at the base; drawing 9.8 to 9.9", 0.2),
            h=photo(15.0, "RIGHT", "the cap itself; the drawing agrees", 0.2),
            color="#17171a",
            line=True,
            line_color=INK,
        )
    ),
    look=dict(type="channel_fader", style="white_line"),
    dims=dict(
        top_w=photo(18.9, "HERO", "11.5 mm above its base", 0.2),
        top_sag=photo(0.45, "HERO", "the top is hollow along the line; drawing 0.5", 0.15),
        line_w=photo(1.4, "HERO", "white line over the top and down both ends", 0.2),
        groove_deep=est(0.3, "the line lies a little lower than the two halves in the exploded view", 0.2),
        end_corner_r=photo(1.8, "HERO", "upper corners seen from the front", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="HERO",
        tol=0.2,
        base="lower edge of the cap",
        wide=WIDE,
        narrow=NARROW,
        solids=[
            dict(pts=WIDE, d=14, within=dict(pts=NARROW, d=24, turn=90)),
            dict(box=[24, 1.5, 20], at=[0, 0, -2], cut=True),
            dict(pts=shrink(WIDE, 0.3, 0.3), d=1.4, colour=INK),
            dict(pts=shrink(WIDE, 0.9, 0.9), d=1.6, colour="#17171a"),
        ],
    ),
    material="black plastic, two halves with a white line between them",
    colour="#17171a",
    finish="satin black",
    detail=[
        "Two black halves with a white line let in between them: over the top and down both ends (orange on the Xone:23C).",
        "The long sides are slightly hollow (0.27 mm on the drawing) and lean inward; the shoulder under the top edge is round.",
        "One face carries a raised maker star 9 mm wide: leave it blank. It looks toward the player on the channel faders and to the left on the crossfader.",
    ],
    motion=dict(kind="slide", travel_mm=est(45, "scale from y 189.7 to 234.4, 44.6 mm; end stops not seen", 1.5)),
    mount="push fit on a flat metal lever",
    maker_part="AJ5320",
    refs=[
        ("A17", "front view with both outlines"),
        ("A7", "from above, 20.2 x 9.8 mm, hollow sides"),
        ("A14", "in the exploded view: two halves and the groove"),
        ("G15", "part AJ5320, 3 places"),
        ("HERO", "face with the star"),
        ("P1", "white line on the Xone:23"),
    ],
    build=[
        "Pull the front outline along the depth and keep what it shares with the side outline.",
        "Cut the 1.5 mm groove, set the white line 0.3 mm lower.",
        "Round the four upright edges by about 1 mm.",
    ],
)
P.part(
    "fader_lever",
    "Lever of a channel fader",
    "other",
    dict(
        w=photo(1.5, "HERO", "seen from the front between cap and plate", 0.3),
        d=est(5.0, "a flat lever, seen only from the front", 1.5),
        h=est(22, "from inside the fader up into the cap", 4),
    ),
    look=dict(type="lever"),
    profile=dict(
        kind="solids",
        c="photo",
        src="HERO",
        tol=0.4,
        base="10 mm below the top face",
        solids=[dict(box=[1.5, 5.0, 22], bevel=0.2, metal=True, colour="#b9bcbe")],
    ),
    material="steel (est)",
    colour="#b9bcbe",
    finish="bright metal",
    refs=[("HERO", "bright lever under both caps"), ("P1", "lever under the left cap"), ("HERO2", "lever from the right")],
    build=["Flat bar 1.5 mm wide, standing in the middle of the slot."],
    unknown=["depth and lower end"],
)
s_ = 9.595  # px per mm on every axis of the isometric drawing: the two screw holes are 100 mm apart
P.part(
    "crossfader_unit",
    "Crossfader on its circuit board",
    "other",
    dict(
        w=drw(130.8, "A14", "circuit board; the two screw holes 100 mm apart give the scale", 0.6),
        d=drw(29.2, "A14", "circuit board", 0.4),
        h=drw(18.0, "A14", "board, rim and body", 0.6),
    ),
    look=dict(type="fader_body"),
    dims=dict(
        body_w=drw(110.7, "A14", tol=0.5),
        body_d=drw(24.5, "A14", tol=0.4),
        body_h=drw(13.0, "A14", tol=0.4),
        board_h=drw(2.5, "A14", tol=0.4),
        lever_w=drw(6.0, "A14", "4.5 at the tip, 7.6 at the foot", 0.4),
        lever_t=photo(1.0, "HERO", "seen from the front right; drawing 1.7", 0.2),
        hole_pitch=drw(100, "A7", "screws at x 70 and 170", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="A14",
        tol=0.6,
        base="underside of its circuit board, 18 mm below the plate",
        solids=[
            dict(box=[130.8, 29.2, 2.5], at=[-7.5, 0, 0], colour="#1d4a30"),
            dict(box=[112.4, 26.0, 2.5], at=[0, 0, 2.5], colour="#2a2a2c"),
            dict(box=[110.7, 24.5, 13.0], at=[0, 0, 5.0], colour="#2a2a2c"),
            dict(box=[60, 3.8, 9], at=[0, 0, 10.5], cut=True),
            dict(cyl=[3.0, 20], at=[-50, 0, 0], cut=True),
            dict(cyl=[3.0, 20], at=[50, 0, 0], cut=True),
            dict(box=[22, 24, 12], at=[-68, 0, 2.5], bevel=0.6, colour="#d9d6cc"),
            dict(box=[12, 1.8, 6], at=[0, 0, 12.2], colour="#2f3032"),
            dict(pts=[[-3.0, 12], [3.0, 12], [2.4, 34], [-2.4, 34]], d=1.0, metal=True, colour="#b9bcbe"),
        ],
    ),
    material="metal body on a circuit board, metal lever",
    colour="#2a2a2c",
    finish="black body, bright lever",
    detail=[
        "Hangs on two countersunk screws under the plate; a four-pole lead goes to the main board.",
        "Only the slot, its dark slider and the bright lever can be seen from outside.",
    ],
    maker_part="004-503JIT",
    refs=[
        ("A14", "the crossfader on its own"),
        ("G14", "how it is changed, part 004-503JIT or 004-504JIT"),
        ("A7", "slot and slider from above"),
        ("HERO", "bright lever under the cap"),
    ],
    build=[
        "Body with a long slot on a wider circuit board, plug at the left end.",
        "Bright flat lever, 1 mm thick, up into the cap.",
    ],
    unknown=["the mounting plate between fader and top plate is only mentioned in the text", "colours of the hidden parts"],
)

# 3.6 screws
TORX = lambda r, z, deep: dict(
    xy=[
        [
            round((r if k % 2 == 0 else r * 0.72) * math.cos(math.radians(30 * k)), 3),
            round((r if k % 2 == 0 else r * 0.72) * math.sin(math.radians(30 * k)), 3),
        ]
        for k in range(12)
    ],
    h=deep + 1,
    at=[0, 0, z - deep],
    cut=True,
)
SILVER = "#c3c5c6"
P.part(
    "screw_plate",
    "Countersunk Torx screw of the plate",
    "screw",
    dict(
        dia=photo(5.6, "TOP", "bright head in the 6.4 mm countersink", 0.2),
        h=est(8.5, "M3 x 8.5 in the parts list (printed M3 x 85)", 0.5),
    ),
    look=dict(type="screw", style="countersunk_torx"),
    dims=dict(thread=pub(3.0, "G15", "M3"), socket_dia=drw(2.98, "A7", "inner circle; Torx T8", 0.3)),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP",
        tol=0.2,
        base="tip of the screw; the head is flush with the top face",
        solids=[
            dict(
                rz=[[0, 0], [1.2, 0], [1.5, 0.4], [1.5, 6.9], [2.8, 8.2], [2.8, 8.4], [2.7, 8.5], [0, 8.5]],
                metal=True,
                colour=SILVER,
            ),
            dict(TORX(1.2, 8.5, 1.1)),
        ],
    ),
    material="steel, zinc plated",
    colour=SILVER,
    finish="bright zinc",
    detail=["Torx T8. Eight hold the plate to the pan, two hold the crossfader."],
    standard="screw_countersunk_torx_iso14581",
    maker_part="AB9037",
    refs=[
        ("G15", "part AB9037, 12 places"),
        ("G14", "eight T8 screws hold the plate"),
        ("TOP", "all ten heads"),
        ("A14", "drawn beside their holes"),
        ("CLOSE", "head in the plate"),
    ],
    build=["Turn head and shank, cut a six-lobed socket."],
)
P.part(
    "screw_fader",
    "Screw of a channel fader",
    "screw",
    dict(
        dia=photo(4.0, "TOP", "bright head at both ends of the slot; drawing 3.0 in a 4.5 mm hole", 0.4),
        h=est(5, "short screw into the fader under the plate", 1.5),
    ),
    look=dict(type="screw", style="pan"),
    dims=dict(hole_dia=drw(4.49, "A7", "round hole at the end of the slot", 0.1)),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP",
        tol=0.4,
        base="tip of the screw, head just below the top face",
        solids=[
            dict(
                rz=[[0, 0], [1.0, 0], [1.25, 0.4], [1.25, 3.6], [2.0, 3.6], [2.0, 4.6], [1.6, 4.95], [0, 5.0]],
                metal=True,
                colour=SILVER,
            ),
            dict(TORX(0.95, 5.0, 0.8)),
        ],
    ),
    material="steel, zinc plated",
    colour=SILVER,
    finish="bright zinc",
    refs=[("A7", "at y 184 and 240, 56 mm apart"), ("TOP", "all four heads"), ("P1", "front pair on the Xone:23")],
    build=["Small pan head, 4 mm, sunk in the 4.5 mm hole."],
    unknown=["thread and driver"],
)
P.part(
    "screw_socket",
    "Torx screw of the sockets",
    "screw",
    dict(dia=photo(5.44, "REAR", "head", 0.15), h=pub(11.0, "G15", "2.5 x 9 mm screw with a 2 mm head", 0.4)),
    look=dict(type="screw", style="button_torx"),
    dims=dict(head_h=photo(2.0, "HERO", "1.8 to 2.0 above the plate", 0.2), thread=pub(2.5, "G15"), length=pub(9, "G15")),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.2,
        base="tip of the screw; the head stands 2.0 mm out",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [0.8, 0.6],
                    [1.25, 1.2],
                    [1.25, 9.0],
                    [2.72, 9.0],
                    [2.72, 9.9],
                    [2.55, 10.5],
                    [2.1, 10.85],
                    [1.4, 11.0],
                    [0, 11.0],
                ],
                metal=True,
                colour=SILVER,
            ),
            dict(TORX(1.35, 11.0, 1.2)),
        ],
    ),
    material="steel, zinc plated",
    colour=SILVER,
    finish="bright zinc",
    detail=[
        "Self-tapping, Torx T10: two at the microphone socket, four at the main outputs, one in the middle of each RCA block."
    ],
    standard="screw_pan_torx_iso14583",
    maker_part="AB9256",
    refs=[
        ("G15", "part AB9256 2.5 x 9 TORX, 10 places"),
        ("REAR", "eight heads at the rear"),
        ("TOP", "two at the microphone socket"),
        ("A17", "round heads in the front and rear view"),
    ],
    build=["Low round head 5.44 mm with a six-lobed socket."],
)
P.part(
    "screw_clip",
    "Screw of the cable clip",
    "screw",
    dict(dia=drw(7.6, "C10", "washer head", 0.3), h=est(10, "same length as the other socket screws", 2)),
    look=dict(type="screw", style="washer_head_torx"),
    dims=dict(
        head_out=photo(2.2, "LEFT", "in front of the clip, 3.7 from the wall", 0.4),
        inner_dia=drw(4.2, "C10", "raised middle of the head", 0.4),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="C10",
        tol=0.4,
        base="tip of the screw",
        solids=[
            dict(
                rz=[[0, 0], [1.4, 0.8], [1.4, 7.8], [3.8, 7.8], [3.8, 8.6], [2.1, 9.0], [2.1, 9.7], [1.7, 10.0], [0, 10.0]],
                metal=True,
                colour=SILVER,
            ),
            dict(TORX(1.3, 10.0, 1.1)),
        ],
    ),
    material="steel, zinc plated",
    colour=SILVER,
    finish="bright zinc",
    refs=[("C10", "washer head on the clip"), ("REAR", "real head"), ("A17", "same head in the dimension drawing")],
    build=["Washer head 7.6 mm with a raised six-lobed middle."],
)

# 3.7 keys: one cap shape, 16 x 9 mm
KEYOUT = [[0.0, 0], [0.0, 2.95], [0.12, 3.3], [0.4, 3.62], [0.85, 3.8]]


def key(id, name, places, off, lit, light, words):
    P.part(
        id,
        name,
        "button",
        dict(
            w=drw(16.0, "A7", "photo 16.0", 0.12),
            d=drw(8.95, "A7", "photo 8.9", 0.12),
            h=photo(1.35, "HERO", "top of the key above the plate, 1.2 to 1.5", 0.2),
        ),
        look=dict(type="button", style="lit_full", light=light, cap_color=off),
        dims=dict(
            opening_w=est(16.4, "the cap has a 0.2 mm gap all round in the close-up", 0.15),
            opening_d=est(9.4, "the cap has a 0.2 mm gap all round in the close-up", 0.15),
            corner_r=drw(0.8, "A7", tol=0.2),
            edge_round=photo(0.85, "CLOSE", "bevelled upper edge", 0.2),
        ),
        profile=dict(
            kind="solids",
            c="photo",
            src="CLOSE",
            tol=0.2,
            base="2.45 mm below the top face",
            inset=None,
            solids=[dict(inset=KEYOUT, w=16.0, d=8.95, r=0.8)],
        ),
        material="translucent plastic cap",
        colour=off,
        finish=f"satin; grey-green white when off, evenly lit when on (looks {lit} in the maker's photo)",
        light=dict(colour=light, where="the whole cap"),
        printed=words,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "short stroke of a small key switch", 0.3)),
        refs=[
            ("A7", "16 x 9 mm with r 0.8 corners and its lettering"),
            ("CLOSE", "real key, lit and unlit"),
            ("P1", "lit colour on the Xone:23"),
            ("A14", "bevelled cap in the exploded view"),
            ("G9" if id in ("key_ext", "key_hpf", "key_lpf") else "G7", "what it does"),
        ],
        build=["Rounded box 16 x 8.95 mm, upper edge bevelled 0.85 mm.", "Print the black lettering on top."],
    )


key("key_filter", "FILTER key", 2, "#a8b1ae", "#a9bdfb", "#3f63ff", "black FILTER")
key("key_cue", "CUE key", 2, "#a8b1ae", "#ffa0b0", "#ff3b55", "black CUE")
key("key_ext", "EXT-ON key", 1, "#a8b1ae", "#ffa0b0", "#ff3b55", "black EXT-ON")
key("key_hpf", "HPF key", 1, "#a8b1ae", "#e3a76e", "#ffb054", "black HPF over a high-pass curve")
key("key_lpf", "LPF key", 1, "#a8b1ae", "#d5e4ea", "#e8f1ff", "black LPF over a low-pass curve")
for q in P.parts.values():
    if q["kind"] == "button":
        q["profile"].pop("inset", None)

# 3.8 meter lights
for id, name, light, count in (
    ("led_white_blue", "Meter window, +10", "#9cc8ff", 2),
    ("led_red", "Meter window, +6 to 0", "#ff3a14", 6),
    ("led_green", "Meter window, -3 to -20", "#9be800", 10),
):
    P.part(
        id,
        name,
        "led",
        dict(
            w=drw(2.87, "A7", "opening, outside of the line", 0.1),
            d=drw(5.39, "A7", "opening, outside of the line", 0.1),
            h=est(2.0, "flush with the plate, as thick as the plate", 0.3),
        ),
        look=dict(type="led", light=light),
        dims=dict(corner_r=photo(0.8, "CLOSE", "corners of the window", 0.2)),
        profile=dict(
            kind="solids",
            c="drw",
            src="A7",
            tol=0.15,
            base="underside of the plate",
            solids=[dict(inset=[[0.02, 0], [0.02, 1.98]], w=2.87, d=5.39, r=0.8)],
        ),
        material="translucent grey plastic",
        colour="#7d8287",
        finish="smooth, flush with the plate; grey when off",
        light=dict(colour=light, where="the whole window"),
        refs=[
            ("A7", "2 x 9 windows, 7.5 mm apart"),
            ("CLOSE", "real windows, lit and unlit"),
            ("TOP", "all eighteen lit"),
            ("G8", "meter in the guide"),
        ],
        build=["Rounded window 2.87 x 5.39 mm, flush with the plate."],
    )

# 3.9 curve switch
P.part(
    "curve_switch",
    "Crossfader curve switch",
    "switch",
    dict(
        w=photo(4.6, "TOP", "the slider itself; drawing 5.2", 0.25),
        d=drw(4.23, "A7", tol=0.15),
        h=photo(2.6, "HERO", "2.3 to 2.9 above the plate", 0.4),
    ),
    look=dict(type="switch", style="slide", positions=2),
    dims=dict(
        opening_w=drw(9.5, "A7", "slot in the plate", 0.12),
        opening_d=drw(4.5, "A7", "slot in the plate", 0.12),
        opening_r=drw(0.9, "A7", tol=0.2),
        travel=photo(4.3, "TOP", "slot minus slider minus the gaps", 0.5),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP",
        tol=0.4,
        base="2 mm below the top face",
        solids=[dict(box=[4.6, 4.2, 4.1], bevel=0.15)]
        + [dict(box=[0.42, 4.2, 0.5], at=[-1.84 + 0.92 * k, 0, 4.1], bevel=0.12) for k in range(5)]
        + [dict(box=[9.4, 4.4, 0.6], colour="#0b0b0c")],
    ),
    material="black plastic",
    colour="#1a1a1c",
    finish="satin, five ribs across",
    detail=["Left: soft curve (XFADE), right: sharp curve (CURVE)."],
    motion=dict(kind="slide", axis="x", travel_mm=photo(4.3, "TOP", "between the two ends", 0.5)),
    standard="slide_switch_small",
    refs=[
        ("A7", "slot 9.5 x 4.5 mm and slider"),
        ("G8", "what it does"),
        ("TOP", "real slider at the left stop"),
        ("P1", "on the Xone:23"),
    ],
    build=["Block with five ribs in a 9.5 x 4.5 mm slot."],
)

# 3.10 microphone socket in the plate (XLR female, turned so that its latch points to the rear)
P.part(
    "mic_xlr",
    "Microphone socket, XLR female",
    "socket",
    dict(dia=drw(22.5, "A7", "collar, line centre; photo 22.4", 0.15), h=photo(0.9, "HERO", "rim above the plate", 0.3)),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(
        inner_rim_dia=photo(21.4, "TOP", "highest ring", 0.2),
        ring_gap_outer_dia=photo(20.8, "TOP", "outer edge of the dark gap for the plug", 0.3),
        insert_dia=photo(15.0, "TOP", "insert with the three contacts; drawing 15.7", 0.3),
        contact_hole_dia=drw(2.54, "A7", tol=0.2),
        contact_radius=drw(4.0, "A7", "contacts from the middle", 0.15),
        depth=est(12, "the gap goes deep and looks black", 4),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP",
        tol=0.4,
        base="top face of the plate",
        solids=[
            dict(
                rz=[
                    [9.0, -12],
                    [9.95, -12],
                    [9.95, 0],
                    [11.2, 0],
                    [11.2, 0.35],
                    [10.75, 0.8],
                    [10.55, 0.9],
                    [10.4, 0.8],
                    [10.4, -11],
                    [9.0, -11],
                ],
                colour="#1b1b1d",
            ),
            dict(cyl=[19.5, 1], at=[0, 0, -12], colour="#0b0b0c"),
            dict(rz=[[0, -11], [7.5, -11], [7.5, -0.6], [7.2, -0.2], [0, -0.2]], colour="#3a3b3d"),
            dict(cyl=[2.5, 14], at=[-4.0, 0, -9], cut=True),
            dict(cyl=[2.5, 14], at=[4.0, 0, -9], cut=True),
            dict(cyl=[2.5, 14], at=[0, 4.1, -9], cut=True),
            dict(box=[3.2, 2.6, 10.6], at=[0, -8.7, -11], colour="#2a2a2c"),
        ],
    ),
    material="black plastic",
    colour="#1b1b1d",
    finish="satin black, dark grey insert",
    detail=[
        "The maker's name of the socket is moulded into the insert: leave it blank.",
        "Two bright round-head screws at 45 degrees hold it.",
    ],
    standard="xlr_female_pcb_neutrik_a",
    refs=[
        ("A7", "from above with latch and contacts"),
        ("G9", "microphone input"),
        ("TOP", "real socket"),
        ("HERO", "rim height"),
        ("CLOSE", "close-up"),
    ],
    build=["Collar 22.4 mm, dark ring gap, insert 15 mm with three 2.5 mm holes, latch toward the rear."],
)

# 3.11 rear sockets. Own x to the right and own y down as seen from behind, own z out of the wall
GOLD = "#c9a552"
P.part(
    "rca_socket",
    "RCA socket",
    "socket",
    dict(dia=photo(8.25, "REAR", "gold shell; drawing 8.24", 0.2), protrude=drw(7.1, "A7", "in front of the rear wall", 0.2)),
    look=dict(type="socket", style="rca_black"),
    dims=dict(
        recess_dia=drw(11.0, "C10", "hole in the wall", 0.2),
        bush_dia=drw(10.0, "C10", "black bush in the hole", 0.2),
        shell_inner_dia=photo(6.2, "REAR", "dark inside of the shell", 0.3),
        contact_hole_dia=drw(3.3, "C10", tol=0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.3,
        base="outer face of the rear wall",
        rz=[[0, 0], [4.12, 0], [4.12, 6.8], [3.95, 7.1], [3.3, 7.1], [3.1, 6.8], [3.1, 5.0], [0, 5.0]],
        solids=[
            dict(rz=[[0, -3], [5.0, -3], [5.0, -0.25], [0, -0.25]], colour="#161618"),
            dict(
                rz=[[3.1, -0.3], [4.12, -0.3], [4.12, 6.8], [3.95, 7.1], [3.3, 7.1], [3.1, 6.8], [3.1, -0.3]],
                metal=True,
                colour=GOLD,
            ),
            dict(rz=[[1.65, -0.3], [3.12, -0.3], [3.12, 5.4], [1.65, 5.4], [1.65, -0.3]], colour="#1a1a1c"),
        ],
    ),
    material="gold plated shell, black plastic",
    colour=GOLD,
    finish="bright gold, black bush and insulator",
    detail=["All sixteen look the same: no red and white rings.", "Four sockets form one block with a Torx screw in the middle."],
    standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
    refs=[
        ("C10", "rings of every socket at 5.7 px per mm"),
        ("A7", "shells from above, 7.1 mm long"),
        ("REAR", "real sockets"),
        ("LEFT", "shells from the side"),
        ("BOARD", "the block from inside"),
        ("G10", "which socket is which"),
    ],
    build=["11 mm hole with a bare metal edge, 10 mm black bush, gold shell 8.25 mm outside and 6.2 mm inside, 7.1 mm long."],
    unknown=["depth of the insulator in the shell"],
)
P.part(
    "xlr_male",
    "Main output socket, XLR male",
    "socket",
    dict(dia=drw(22.4, "C10", "flange", 0.2), protrude=drw(1.85, "A7", "1.75 to 1.9 in front of the wall", 0.2)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        ring_inner_dia=drw(16.7, "C10", "opening for the plug", 0.3),
        pin_dia=photo(2.5, "REAR", "three gold pins", 0.2),
        pin_radius=drw(4.03, "C10", "left, right and below the middle", 0.15),
        depth=est(13, "the pins stand in a deep dark cup", 3),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="C10",
        tol=0.4,
        base="outer face of the rear wall",
        solids=[
            dict(
                rz=[
                    [8.35, -13],
                    [9.6, -13],
                    [9.6, 0],
                    [11.2, 0],
                    [11.2, 1.3],
                    [10.7, 1.85],
                    [8.75, 1.85],
                    [8.35, 1.4],
                    [8.35, -13],
                ],
                colour="#2c2d2f",
            ),
            dict(cyl=[17.5, 1], at=[0, 0, -13.5], colour="#0e0e0f"),
        ]
        + [
            dict(rz=[[0, 0], [1.25, 0], [1.25, 10.8], [0.9, 11.6], [0, 11.9]], at=[x, y, -12.5], metal=True, colour=GOLD)
            for x, y in ((-4.03, 0), (4.03, 0), (0, 4.03))
        ]
        + [dict(box=[1.4, 0.4, 10], at=[-0.75, 7.6, -12.5], metal=True, colour="#b9bcbe")],
    ),
    material="dark grey plastic ring, gold plated pins",
    colour="#2c2d2f",
    finish="satin plastic, gold pins",
    detail=[
        "A maker's word is moulded into the bottom of the cup: leave it blank.",
        "Two Torx screws at 45 degrees: upper left and lower right as seen from behind.",
    ],
    standard="xlr_male_pcb_neutrik_a",
    refs=[
        ("C10", "rings, pins and screws"),
        ("A17", "the same in the dimension drawing"),
        ("REAR", "real sockets"),
        ("G10", "MASTER L and R"),
    ],
    build=["Flange 22.4 mm, 1.85 mm out, cup 16.7 mm, three gold pins 2.5 mm."],
)
P.part(
    "rocker_switch",
    "Power switch",
    "switch",
    dict(
        w=drw(15.15, "C10", "frame", 0.2),
        hgt=drw(21.0, "C10", "frame", 0.2),
        protrude=photo(7.35, "LEFT", "raised end of the rocker; frame 1.9", 0.4),
    ),
    look=dict(type="switch", style="rocker"),
    dims=dict(
        frame_out=drw(1.9, "A7", "frame in front of the wall", 0.2),
        key_w=photo(9.6, "REAR", "rocker", 0.2),
        key_hgt=photo(16.0, "REAR", "rocker", 0.2),
        opening_hgt=drw(17.55, "C10", "hole in the frame", 0.2),
        opening_w_frame=drw(11.1, "C10", "hole in the frame", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.5,
        base="outer face of the rear wall",
        solids=[
            dict(inset=[[0.15, 0], [0, 0.2], [0, 1.4], [0.5, 1.9]], w=15.15, d=21.0, r=0.6),
            dict(box=[11.1, 17.55, 12], at=[0, -0.4, 0.4], cut=True),
            dict(
                pts=[[-8.0, 0.4], [-8.0, 1.7], [-7.4, 2.0], [3.75, 7.35], [4.6, 7.0], [7.4, 2.4], [8.0, 0.4]],
                d=9.6,
                turn=90,
                at=[0, -0.4, 0],
                round=0.3,
            ),
        ],
    ),
    material="black plastic",
    colour="#19191b",
    finish="satin black",
    detail=["Drawn in the OFF position: the lower end stands out.", "The sides of the rocker are slightly rounded outward."],
    motion=dict(kind="rock", axis="x", travel_deg=est(20, "two positions, seen only in one", 6)),
    standard="rocker_13x19",
    refs=[
        ("C10", "frame and rocker"),
        ("REAR", "real switch, OFF"),
        ("A7", "from above: frame and raised end"),
        ("G10", "power switch"),
        ("LEFT", "from the side"),
    ],
    build=["Frame 15.15 x 21 mm, 1.9 mm out.", "Rocker 9.6 x 16 mm, ridge near its lower end."],
)
P.part(
    "dc_jack",
    "Power input socket",
    "socket",
    dict(dia=drw(8.98, "C10", "round face", 0.2), protrude=est(0.3, "looks flush with the wall in the rear photo", 0.4)),
    look=dict(type="socket", style="dc"),
    dims=dict(hole_dia=drw(6.38, "C10", "opening for the plug", 0.2), pin_dia=drw(1.94, "C10", "centre pin", 0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="C10",
        tol=0.3,
        base="outer face of the rear wall",
        solids=[
            dict(rz=[[3.19, -9], [4.45, -9], [4.45, 0.15], [4.3, 0.3], [3.35, 0.3], [3.19, 0.1], [3.19, -9]], colour="#151517"),
            dict(cyl=[8, 1], at=[0, 0, -9.5], colour="#0b0b0c"),
            dict(rz=[[0, 0], [0.97, 0], [0.97, 7.2], [0.7, 7.6], [0, 7.6]], at=[0, 0, -9], metal=True, colour="#c7c9ca"),
            dict(box=[1.6, 0.3, 7], at=[0, 2.9, -8.5], metal=True, colour="#c7c9ca"),
        ],
    ),
    material="black plastic, metal pin",
    colour="#151517",
    finish="satin black",
    standard="dc_jack_pcb_5_5x2_1",
    refs=[
        ("C10", "rings of the socket"),
        ("A17", "the same in the dimension drawing"),
        ("REAR", "real socket"),
        ("G10", "PSU connection"),
    ],
    build=["Black ring 9 mm with a 6.4 mm hole and a 1.9 mm pin."],
)
P.part(
    "cable_clip",
    "Cable clip for the power lead",
    "other",
    dict(
        w=drw(8.45, "C10", "width of the strip", 0.2),
        hgt=drw(19.85, "C10", "z 10.35 to 30.2", 0.2),
        protrude=photo(6.2, "LEFT", "loop in front of the wall; drawing from above 6.1", 0.4),
    ),
    look=dict(type="cord_hook", style="cord_hook"),
    dims=dict(
        strip_t=photo(1.5, "LEFT", "two layers under the screw", 0.4),
        loop_hgt=drw(7.55, "C10", "z 10.35 to 17.9", 0.3),
        loop_hole=est(4.2, "holds the thin DC lead; seen only from the front and the side", 0.8),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="C10",
        tol=0.5,
        base="outer face of the rear wall",
        solids=[
            dict(box=[8.45, 13.6, 1.5], at=[0, -3.1, 0], bevel=0.2),
            dict(pts=[[2.0, 0], [3.2, 0], [3.2, 1.5], [2.0, 1.5]], d=8.45, turn=90),
            dict(rz=[[2.1, 0], [3.1, 0], [3.1, 8.45], [2.1, 8.45], [2.1, 0]], at=[-4.225, 6.4, 3.1], axis=[1, 0, 0]),
        ],
    ),
    material="black plastic strap, bent round to a loop",
    colour="#19191b",
    finish="satin black",
    detail=[
        "A P-clip: one strip folded over a loop at its lower end, held by one screw. The loop keeps the plug of the power lead from being pulled out."
    ],
    refs=[
        ("C10", "clip with its loop and screw"),
        ("REAR", "real clip"),
        ("LEFT", "clip from the side"),
        ("A7", "from above"),
        ("G10", "beside the power input"),
    ],
    build=["Strip 8.45 mm wide, loop at the lower end, screw through both layers at z 24.1."],
)
P.part(
    "ground_post",
    "Earth post",
    "terminal",
    dict(dia=drw(16.0, "A17", "knurled disc", 0.15), protrude=pub(9.6, "A17")),
    look=dict(type="terminal", style="ground"),
    dims=dict(neck_dia=drw(7.8, "A7", "between wall and disc", 0.2), disc_t=drw(2.9, "A7", tol=0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="A7",
        tol=0.25,
        base="outer face of the rear wall",
        rz=[[0, 0], [3.9, 0], [3.9, 6.6], [7.6, 6.6], [8.0, 7.0], [8.0, 9.1], [7.5, 9.6], [0, 9.6]],
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [3.9, 0],
                    [3.9, 6.6],
                    [7.6, 6.6],
                    [8.0, 7.0],
                    [8.0, 9.1],
                    [7.5, 9.6],
                    [6.6, 9.6],
                    [6.4, 9.45],
                    [0, 9.45],
                ],
                metal=True,
                colour="#c2c3c2",
            )
        ],
    ),
    material="nickel plated brass",
    colour="#c2c3c2",
    finish="bright metal, fine knurl on the rim, turned face",
    standard="ground_terminal_knurled_din464_m4",
    refs=[
        ("A17", "9.6 mm out, 16 mm round"),
        ("A7", "side view of neck and disc at the rear edge"),
        ("LEFT", "real post from the side"),
        ("REAR", "from behind"),
        ("G10", "grounding post"),
    ],
    build=["Turn neck and disc, knurl the rim finely (about 60 ridges)."],
    unknown=["number of ridges"],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(w=drw(31.88, "G10", tol=0.3), hgt=drw(7.35, "G10", tol=0.3), protrude=est(0.1, "a paper or foil label", 0.05)),
    look=dict(type="label"),
    dims=dict(area=drw(31.88, "G10", "white field under the words SERIAL No:", 0.3)),
    profile=dict(
        kind="solids",
        c="drw",
        src="G10",
        tol=0.3,
        base="outer face of the rear wall",
        solids=[dict(box=[31.88, 7.35, 0.1], colour="#e6e7e4")],
    ),
    material="white label",
    colour="#e6e7e4",
    finish="matt; the number itself is not copied",
    refs=[("G10", "white field"), ("REAR", "label on the sister unit"), ("B3", "rear of the Xone:23")],
    build=["Thin white rectangle without a number."],
)

# 3.12 front sockets
P.part(
    "jack_6_35",
    "Headphone socket 6.35 mm",
    "socket",
    dict(dia=drw(15.6, "A7", "washer", 0.15), protrude=pub(4.6, "A17")),
    look=dict(type="socket", style="jack_6_35_hex"),
    dims=dict(
        washer_t=drw(1.28, "A7", tol=0.1),
        cone_top_dia=drw(13.2, "A7", tol=0.15),
        nut_across_flats=drw(11.2, "A17", "guide: 11 mm socket", 0.15),
        hole_dia=drw(6.4, "A17", tol=0.2),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="A7",
        tol=0.15,
        base="outer face of the front wall",
        solids=[
            dict(
                rz=[[3.2, -4], [4.5, -4], [4.5, 0], [7.8, 0], [7.8, 1.28], [6.6, 2.5], [3.2, 2.5], [3.2, -4]],
                metal=True,
                colour="#b4b6b8",
            ),
            dict(
                xy=hexa(11.2),
                holes=[ring(0, 0, 3.2, 40)],
                h=2.15,
                at=[0, 0, 2.5],
                within=dict(rz=[[0, 2], [6.5, 2], [6.5, 3.35], [5.9, 3.75], [3.1, 4.65], [0, 4.65]]),
                metal=True,
                colour="#b4b6b8",
            ),
            dict(cyl=[8.8, 0.8], at=[0, 0, -4.4], colour="#0b0b0c"),
        ],
    ),
    material="nickel plated metal",
    colour="#b4b6b8",
    finish="bright metal, dark hole",
    detail=["Washer, cone and hexagon in one turned nut (the guide calls it the headphone bezel, 11 mm across flats)."],
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
    refs=[
        ("A7", "side view at the front edge"),
        ("A17", "from the front, 4.6 mm out"),
        ("G14", "bezel, 11 mm socket"),
        ("HERO", "real nut"),
        ("P1", "on the Xone:23"),
    ],
    build=["Washer 15.6 mm, cone, hexagon 11.2 mm with a chamfered front, 6.4 mm hole."],
)
P.part(
    "jack_3_5",
    "Headphone socket 3.5 mm",
    "socket",
    dict(dia=photo(6.3, "HERO", "ring; drawing 6.0 to 6.3", 0.2), protrude=drw(1.15, "A7", tol=0.1)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(hole_dia=drw(3.5, "A17", tol=0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="A7",
        tol=0.2,
        base="outer face of the front wall",
        solids=[
            dict(
                rz=[[1.75, -6], [3.15, -6], [3.15, 0.85], [2.9, 1.15], [1.95, 1.15], [1.75, 0.95], [1.75, -6]],
                metal=True,
                colour="#b4b6b8",
            ),
            dict(cyl=[5, 0.8], at=[0, 0, -6.5], colour="#0b0b0c"),
        ],
    ),
    material="nickel plated metal ring",
    colour="#b4b6b8",
    finish="bright metal, dark hole",
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[
        ("A17", "from the front"),
        ("A7", "side view at the front edge, 1.15 mm out"),
        ("G8", "headphone socket for both plugs"),
        ("HERO", "real ring"),
        ("P1", "on the Xone:23"),
    ],
    build=["Plain ring 6.3 mm, 1.15 mm out, 3.5 mm hole."],
)

# 3.13 power supply (in the box, not on the unit)
P.part(
    "power_supply",
    "Power supply 12 V 2.5 A",
    "other",
    dict(
        w=photo(96, "USED", "length; the drawing gives length : width = 2.25", 5),
        d=photo(43, "USED", "width", 3),
        h=est(28, "never seen from the side", 6),
    ),
    look=dict(type="power_supply"),
    dims=dict(
        ferrite_len=drw(25.4, "A3", "drawn at the same scale as the case", 2),
        ferrite_dia=drw(14.1, "A3", "drawn at the same scale as the case", 2),
        lead_dia=drw(3.7, "A3", "drawn at the same scale as the case", 1),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="USED",
        tol=5,
        base="desk",
        solids=[
            dict(inset=[[1.5, 0], [0, 1.5], [0, 26.5], [1.5, 28]], w=96, d=43, r=3),
            dict(cyl=[9.5, 7], at=[48, 0, 14], axis=[1, 0, 0]),
            dict(cyl=[7.5, 14], at=[55, 0, 14], axis=[1, 0, 0]),
            dict(path=[[69, 0, 14], [85, 0, 6], [110, 5, 2], [150, 8, 2], [175, 5, 7]], dia=3.7),
            dict(cyl=[14.1, 25.4], at=[175, 5, 7.05], axis=[1, 0, 0], bevel=0.8),
            dict(path=[[200, 5, 7], [225, 2, 2], [255, 0, 3], [268, 0, 5]], dia=3.7),
            dict(cyl=[10.5, 11], at=[268, 0, 5.3], axis=[1, 0, 0], bevel=1),
            dict(cyl=[8.5, 5], at=[279, 0, 5.3], axis=[1, 0, 0]),
            dict(cyl=[5.5, 10.5], at=[284, 0, 5.3], axis=[1, 0, 0], metal=True, colour="#c7c9ca"),
        ],
    ),
    material="black plastic",
    colour="#141415",
    finish="satin black",
    detail=[
        "Separate mains lead with a three-pole plug, different for each country (guide page 3).",
        "The lead is shortened here: its length is not known.",
    ],
    refs=[("A3", "power supply with lead, ferrite and plug"), ("USED", "real power supply beside a used Xone:23")],
    build=["Box with a strain relief, lead, ferrite and barrel plug.", "Supplied with the unit, left off in the normal view."],
    unknown=["height, exact length, label"],
)

# ---- 4. PLACES --------------------------------------------------------------------------------------------------------------
P.place("pan", "pan", drw(120, "A17", tol=0.1), drw(150, "A17", tol=0.1), FOOT)
P.place("top_plate", "top_plate", drw(120, "A17", tol=0.1), drw(150, "A17", tol=0.1), pub(86.2, "A17"), parent="pan")
for i, (x, y) in enumerate(((55, 30), (185, 30), (55, 270), (185, 270)), 1):
    P.place("foot", f"foot_{i}", drw(x, "A17", "130 mm apart", 0.15), photo(y, "RIGHT", "both end photos", 0.4), 0, parent="pan")
for n, x, y in PS + [("X1", 70, 281.25), ("X2", 170, 281.25)]:
    P.place(
        "screw_plate",
        f"screw_{n.lower()}",
        drw(x, "A7", tol=0.1),
        drw(y, "A7", tol=0.1),
        drw(79.7, "A7", "head flush with the top face", 0.2),
        parent="top_plate",
        face="top",
    )
for n, x, y in (("a1", 60, 184), ("a2", 60, 240), ("b1", 180, 184), ("b2", 180, 240)):
    P.place(
        "screw_fader",
        f"screw_fader_{n}",
        drw(x, "A7", tol=0.1),
        drw(y, "A7", tol=0.1),
        est(83.0, "head just below the top face in the hole", 0.3),
        parent="top_plate",
        face="top",
    )
for n, x, y in (("m1", 83.1, 20.85), ("m2", 102.9, 40.65)):
    P.place(
        "screw_socket",
        f"screw_mic_{n}",
        drw(x, "A7", tol=0.1),
        drw(y, "A7", tol=0.1),
        photo(79.2, "HERO", "head stands 2.0 above the plate", 0.2),
        parent="top_plate",
        face="top",
    )
# rear screws: the point is the tip side; the head stands on the wall
for n, x, z in (
    ("rca_34", 179.95, 63.5),
    ("rca_fx", 121.95, 63.5),
    ("rca_12", 59.95, 63.5),
    ("rca_mon", 59.95, 28.4),
    ("xlr_l1", 124.34, 36.7),
    ("xlr_l2", 104.54, 16.9),
    ("xlr_r1", 99.34, 36.7),
    ("xlr_r2", 79.54, 16.9),
):
    out = 0.0 if n.startswith("rca") else -1.4
    P.place("screw_socket", f"screw_{n}", drw(x, "C10", tol=0.15), 9.0 + out, drw(z, "C10", tol=0.15), parent="pan", face="rear")
P.place("screw_clip", "screw_clip", drw(134.95, "C10", tol=0.15), 6.3, drw(24.09, "C10", tol=0.15), parent="pan", face="rear")
P.place("serial_label", "label_serial", RW["LABEL_SERIAL"].x, 0, RW["LABEL_SERIAL"].y, parent="pan", face="rear")
P.place(
    "crossfader_unit",
    "crossfader_unit",
    drw(120, "A7", tol=0.1),
    drw(281.25, "A7", tol=0.1),
    est(68.2, "its body touches the underside of the plate", 1.0),
    parent="top_plate",
)
for n, x in (("ch1", 60), ("ch2", 180)):
    P.place(
        "fader_lever",
        f"lever_{n}",
        drw(x, "A7", tol=0.1),
        drw(212.0, "A7", "drawn in the middle of the slot", 0.1),
        est(78.2, "hidden below the plate", 3),
        parent="top_plate",
    )
P.place("power_supply", "power_supply", 330, 150, 0, shown=False)

A_ = "mixer"
BIG = dict(
    HF1=("mixer.ch1_high", "Channel 1 HF"),
    MF1=("mixer.ch1_mid", "Channel 1 MF"),
    LF1=("mixer.ch1_low", "Channel 1 LF"),
    HF2=("mixer.ch2_high", "Channel 2 HF"),
    MF2=("mixer.ch2_mid", "Channel 2 MF"),
    LF2=("mixer.ch2_low", "Channel 2 LF"),
    RES=("fx.resonance", "Filter resonance"),
    FREQ=("fx.frequency", "Filter frequency"),
)
LIT = dict(
    INPUT1=("mixer.ch1_level", "Input 1 level (phono)", "INPUT 1"),
    INPUT2=("mixer.line2_level", "Input 2 level (line)", "INPUT 2"),
    INPUT3=("mixer.ch2_level", "Input 3 level (phono)", "INPUT 3"),
    INPUT4=("mixer.line4_level", "Input 4 level (line)", "INPUT 4"),
    MASTER=("mixer.main_level", "Master level", "MASTER"),
    MONITOR=("mixer.booth", "Monitor level", "MONITOR"),
    CUEMIX=("mixer.cue_mix", "Headphone cue/mix", "CUE MIX"),
    PHONES=("mixer.cue_level", "Headphone level", "PHONES"),
    MICLEVEL=("mic.level", "Microphone level", "MIC LEVEL"),
    MICHF=("mic.high", "Microphone HF", "HF"),
    MICLF=("mic.low", "Microphone LF", "LF"),
)
NAMES = {}
for k, (id, name, label) in LIT.items():
    sec = "mic" if k.startswith("MIC") else A_
    ticks = 0 if k in ("MASTER", "MONITOR", "PHONES") else 9 if k in ("MICHF", "MICLF") else 11
    P.put(
        "knob_small",
        id,
        T["K_" + k],
        sec,
        name,
        label=label,
        scale=(
            dict(ticks=ticks, range_deg=300, r_mm=8.15)
            if ticks
            else dict(numbers="0 to 11" if k == "PHONES" else "0 to 10", range_deg=300, r_mm=8.5)
        ),
    )
    P.place("pot_nut", "nut_" + k.lower(), T["K_" + k].x, T["K_" + k].y, H, parent=id, face="top")
    NAMES[k] = id
for k, (id, name) in BIG.items():
    lab = dict(RES="RESONANCE", FREQ="FREQ").get(k, k[:2])
    P.put(
        "knob_large",
        id,
        T["K_" + k],
        "fx" if id.startswith("fx") else A_,
        name,
        label=lab,
        scale=dict(dots=7, range_deg=270, r_mm=10.4) if k == "FREQ" else dict(ticks=9, range_deg=300, r_mm=11.2),
    )
    P.place("pot_nut", "nut_" + k.lower(), T["K_" + k].x, T["K_" + k].y, H, parent=id, face="top")
    NAMES[k] = id
KEY = dict(
    FILTER1=("key_filter", "mixer.ch1_filter", "Channel 1 filter and effect send", "FILTER"),
    FILTER2=("key_filter", "mixer.ch2_filter", "Channel 2 filter and effect send", "FILTER"),
    CUE1=("key_cue", "mixer.cue_ch1", "Channel 1 headphone cue", "CUE"),
    CUE2=("key_cue", "mixer.cue_ch2", "Channel 2 headphone cue", "CUE"),
    EXT=("key_ext", "fx.external", "External effect loop on", "EXT-ON"),
    HPF=("key_hpf", "fx.hpf", "High-pass filter", "HPF"),
    LPF=("key_lpf", "fx.lpf", "Low-pass filter", "LPF"),
)
for k, (part, id, name, word) in KEY.items():
    P.put(part, id, T["KEY_" + k], "fx" if id.startswith("fx") else A_, name, cap_text=word, z_base=HF - 2.45)
for n, x in (("ch1", 60), ("ch2", 180)):
    s = T["SLOT_F1" if n == "ch1" else "SLOT_F2"]
    P.put(
        "fader_cap",
        f"mixer.fader_{n}",
        (drw(x, "A7", tol=0.1), drw(212.03, "A7", "drawn in the middle", 0.1)),
        A_,
        f"Channel {n[-1]} fader",
        slot=dict(x=x, y0=s.y0, y1=s.y1, w=2.89),
        scale=dict(x0=67.41 if n == "ch1" else 167.41, x1=72.53 if n == "ch1" else 172.53, y0=189.74, y1=234.35, ticks=12),
        orientation="vertical",
        h=15.0,
        z_base=HF + 3.05,
    )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (drw(120, "A7", tol=0.1), drw(281.25, "A7", tol=0.1)),
    A_,
    "Crossfader",
    slot=dict(y=281.27, x0=90.99, x1=148.99, w=3.49),
    rot_deg=90,
    type="crossfader",
    travel_mm=45,
    z_base=HF + 1.95,
)
P.put(
    "curve_switch",
    "mixer.xf_curve",
    (photo(145.0, "TOP", "slider at its left stop", 0.3), T["SWITCH_CURVE"].y),
    A_,
    "Crossfader curve",
    label="XFADE CURVE",
    z_base=HF - 2.0,
)
P.put("mic_xlr", "mic.socket", T["XLR_MIC"], "mic", "Microphone input", label="MIC")
for s, x, side in (("L", 113.48, "l"), ("R", 126.48, "r")):
    row = []
    for i in range(9):
        part = "led_white_blue" if i == 0 else "led_red" if i < 4 else "led_green"
        P.place(
            part,
            f"led_{side}{i}",
            drw(x, "A7", tol=0.1),
            drw(39.75 + 7.5 * i, "A7", tol=0.1),
            pub(86.2, "A17"),
            parent="top_plate",
        )
        row.append(f"led_{side}{i}")
    P.control_of(
        row,
        f"mixer.main_meter_{side}",
        (x, 69.75),
        A_,
        f"Mix {s}",
        "led_meter",
        src="A7",
        tol=0.1,
        w=2.87,
        d=65.39,
        h=0.0,
        style="led_9",
        label=s,
        leds=dict(
            count=9, w=2.87, d=5.39, pitch=7.5, y0=39.75, columns=[x], colors=["#9cc8ff"] + ["#ff3a14"] * 3 + ["#9be800"] * 5
        ),
    )

# rear: x as on the top, z above the desk
R_ = "rear"
rca = [
    ("rear.ch2_phono_l", 186.96, 70.5, "Input 3 phono L", "L"),
    ("rear.ch2_phono_r", 172.94, 70.5, "Input 3 phono R", "R"),
    ("rear.ch2_line_l", 186.96, 56.5, "Input 4 line L", "L"),
    ("rear.ch2_line_r", 172.94, 56.5, "Input 4 line R", "R"),
    ("rear.snd_l", 128.94, 70.5, "Effect send L", "L"),
    ("rear.snd_r", 114.94, 70.5, "Effect send R", "R"),
    ("rear.rtn_l", 128.94, 56.5, "Effect return L", "L"),
    ("rear.rtn_r", 114.94, 56.5, "Effect return R", "R"),
    ("rear.ch1_phono_l", 66.93, 70.5, "Input 1 phono L", "L"),
    ("rear.ch1_phono_r", 52.93, 70.5, "Input 1 phono R", "R"),
    ("rear.ch1_line_l", 66.93, 56.5, "Input 2 line L", "L"),
    ("rear.ch1_line_r", 52.93, 56.5, "Input 2 line R", "R"),
    ("rear.monitor_l", 66.93, 35.4, "Monitor L", "L"),
    ("rear.monitor_r", 66.93, 21.4, "Monitor R", "R"),
    ("rear.record_l", 52.93, 35.4, "Record L", "L"),
    ("rear.record_r", 52.93, 21.4, "Record R", "R"),
]
for id, x, z, name, lab in rca:
    P.put("rca_socket", id, (drw(x, "C10", tol=0.15), drw(z, "C10", tol=0.15)), R_, name, face="rear", label=lab)
P.put(
    "xlr_male",
    "rear.master_l",
    (drw(114.44, "C10", tol=0.15), drw(26.8, "C10", tol=0.15)),
    R_,
    "Master output L",
    face="rear",
    label="MASTER",
)
P.put(
    "xlr_male",
    "rear.master_r",
    (drw(89.44, "C10", tol=0.15), drw(26.8, "C10", tol=0.15)),
    R_,
    "Master output R",
    face="rear",
    label="MASTER",
)
P.put(
    "rocker_switch",
    "rear.power",
    (drw(153.98, "C10", tol=0.15), drw(56.1, "C10", tol=0.15)),
    R_,
    "Power switch",
    face="rear",
    label="OFF ON",
)
P.put(
    "dc_jack",
    "rear.dc",
    (drw(150.95, "C10", tol=0.15), drw(21.39, "C10", tol=0.15)),
    R_,
    "Power input",
    face="rear",
    label="DC 12V",
)
P.put("cable_clip", "rear.hook", (drw(134.97, "C10", tol=0.15), drw(20.28, "C10", tol=0.15)), R_, "Cable clip", face="rear")
P.put("ground_post", "rear.ground", (drw(34.95, "C10", tol=0.15), drw(36.1, "C10", tol=0.15)), R_, "Earth post", face="rear")
P.put(
    "jack_6_35",
    "front.phones_6_35",
    (drw(195.0, "A17", tol=0.1), drw(21.95, "A17", "photo 22.0", 0.15)),
    "front",
    "Headphones 6.35 mm",
    face="front",
    label="PHONES",
)
P.put(
    "jack_3_5",
    "front.phones_3_5",
    (drw(178.0, "A17", tol=0.1), drw(16.4, "A17", "photo 16.4", 0.15)),
    "front",
    "Headphones 3.5 mm",
    face="front",
    label="PHONES",
)

# ---- 5. PRINTING -------------------------------------------------------------------------------------------------------------
REAL = dict(  # words that the real print sets in another place or width than the drawing (photo from above, tested on the brochure's Xone:23)
    T_MASTER=[141.2, 41.0, 152.65, 43.1],
    T_MONITOR=[140.3, 70.95, 153.7, 73.15],
    T_ML_MAX=[98.9, 66.9, 103.2, 68.5],
    T_MILD=[107.35, 206.65, 113.6, 208.6],
    T_WILD=[125.55, 206.65, 131.95, 208.6],
    T_FREQ=[107.35, 211.1, 114.5, 213.6],
    T_XFADE=[137.15, 189.6, 145.1, 191.55],
    T_CURVE=[148.25, 189.6, 156.5, 191.6],
    T_MICHF=[97.9, 79.4, 101.35, 81.5],
    T_MICLF=[97.9, 109.4, 100.8, 111.55],
)
SHIFT = {
    "T_PHONES_FRONT": (0.26, 0.71),
    "I_PHONES": (0.3, 0.74),
    "BRAND_XONE": (0.04, 0.38),
    "T_PHONES_4": (0, -0.2),
    "T_PHONES_7": (0, -0.2),
}
for k in ("HF1", "MF1", "LF1", "HF2", "MF2", "LF2"):
    SHIFT[f"T_{k}_MIN"], SHIFT[f"T_{k}_MAX"] = (-0.33, 0), (-0.2, 0)


def spot(id):
    q = T[id]
    if id in REAL:
        a, b, c, d = REAL[id]
        return Shape(dict(x0=a, y0=b, x1=c, y1=d, x=(a + c) / 2, y=(b + d) / 2, w=c - a, h=d - b), "TOP", "photo", 0.15, id)
    dx, dy = SHIFT.get(id, (0, 0))
    e = {
        k: q.d[k] + (dx if k in ("x", "x0", "x1") else dy if k in ("y", "y0", "y1") else 0)
        for k in ("x", "y", "x0", "x1", "y0", "y1", "w", "h")
    }
    return Shape(e, "A7" if (dx, dy) == (0, 0) else "TOP", "drw" if (dx, dy) == (0, 0) else "photo", 0.15, id)


def word(id, text, **kw):
    P.text(text, spot(id), color=kw.pop("color", INK), **kw)


# 5.1 fields, border and lines
P.print("printed_line", T["BORDER"].rect, "A7", points=[], line_mm=1.82, color=INK) if False else None


def border():
    """the white line round the plate stops round the four screws at the front and rear edge"""
    L = T["BORDER"].pts
    gaps = {5: [(50.75, 59.0), (180.8, 189.05)], 295: [(50.95, 59.0), (180.95, 189.05)]}
    top = [q for q in L if q[1] < 3.6]
    x0, x1 = min(q[0] for q in top), max(q[0] for q in top)
    yt, yb = min(q[1] for q in L), max(q[1] for q in L)
    i0 = max(range(len(L)), key=lambda i: (abs(L[i][1] - yt) < 0.03, -L[i][0]))  # rear edge, left end
    i1 = max(range(len(L)), key=lambda i: (abs(L[i][1] - yt) < 0.03, L[i][0]))  # rear edge, right end
    j0 = max(range(len(L)), key=lambda i: (abs(L[i][1] - yb) < 0.03, L[i][0]))  # front edge, right end
    j1 = max(range(len(L)), key=lambda i: (abs(L[i][1] - yb) < 0.03, -L[i][0]))  # front edge, left end
    g = gaps[5]
    f = gaps[295]
    right = L[i1 : j0 + 1] if i1 < j0 else L[i1:] + L[: j0 + 1]
    left = L[j1 : i0 + 1] if j1 < i0 else L[j1:] + L[: i0 + 1]
    return [
        [[g[1][1], yt]] + right + [[f[1][1], yb]],
        [[f[0][0], yb]] + left + [[g[0][0], yt]],
        [[g[0][1], yt], [g[1][0], yt]],
        [[f[1][0], yb], [f[0][1], yb]],
    ]


def rect_of(L, w=0):
    return [
        min(q[0] for q in L) - w / 2,
        min(q[1] for q in L) - w / 2,
        max(q[0] for q in L) + w / 2,
        max(q[1] for q in L) + w / 2,
    ]


def line(L, src="A7", mm=0.39, face="top", color=INK, **kw):
    P.print(
        "printed_line",
        rect_of(L, mm),
        src,
        face=face,
        points=[[round(a, 2), round(b, 2)] for a, b in L],
        line_mm=mm,
        color=color,
        **kw,
    )


def strokes(L, src="A7", mm=0.39, face="top", color=INK, **kw):
    """several separate strokes [x0, y0, x1, y1]"""
    Q = [[a, b] for a, b, _, _ in L] + [[c, d] for _, _, c, d in L]
    for a, b, c, d in L:
        P.print(
            "printed_line",
            rect_of([[a, b], [c, d]], mm),
            src,
            face=face,
            points=[[round(a, 2), round(b, 2)], [round(c, 2), round(d, 2)]],
            line_mm=mm,
            color=color,
            **kw,
        )


shine = "#1b1b1d"
P.print(
    "printed_fill",
    [33.33, 43.78, 78.04, 134.41],
    "CLOSE",
    points=[[round(a, 2), round(b, 2)] for a, b in T["FRAME_EQ1"].pts],
    color=shine,
    gloss=0.35,
    note="field of the EQ: black ink, a little glossier than the panel",
)
P.print(
    "printed_fill",
    [162.44, 43.78, 206.45, 134.41],
    "CLOSE",
    points=[[round(a, 2), round(b, 2)] for a, b in T["FRAME_EQ2"].pts],
    color=shine,
    gloss=0.35,
    note="field of the EQ: black ink, a little glossier than the panel",
)
P.print(
    "printed_fill",
    [110.14, 28.6, 129.76, 110.61],
    "CLOSE",
    corner_r=2.6,
    color=shine,
    gloss=0.35,
    note="field of the meter: black ink, a little glossier than the panel",
)
for L in border():
    line(L, mm=1.82)
line(T["FRAME_EQ1"].pts + T["FRAME_EQ1"].pts[:1])
line(T["FRAME_EQ2"].pts + T["FRAME_EQ2"].pts[:1])
P.print("printed_frame", [109.95, 28.41, 129.95, 110.8], "A7", line_mm=0.39, corner_r=2.8, color=INK)
line(T["LINE_CH1"].pts)
line(T["LINE_CH2"].pts)
line(T["LINE_CUE"].pts)
strokes(
    [
        [115.88, 34.1, 124.03, 34.1],
        [146.97, 44.19, 146.97, 50.97],
        [146.97, 98.39, 146.97, 110.57],
        [92.97, 68.03, 92.97, 78.2],
        [92.97, 98.93, 92.97, 108.0],
    ]
)
strokes(
    [
        [x + 0.19, y, x + 4.93, y]
        for x in (67.414, 167.408)
        for y in (194.279, 198.272, 202.266, 206.26, 210.292, 214.286, 218.28, 222.273, 226.267, 230.261)
    ]
)
strokes([[x + 0.38, y, x + 4.74, y] for x in (67.414, 167.408) for y in (189.742, 234.351)], mm=0.76)


# 5.2 scales round the knobs
def ticks(k, angles, r0, r1, mm=0.38):
    c = T["K_" + k]
    y = float(c.y) + (0.09 if k == "RES" else 0)
    strokes([polar(c.x, y, r0 + mm / 2, a) + polar(c.x, y, r1 - mm / 2, a) for a in angles], mm=mm)


for k in ("INPUT1", "INPUT2", "INPUT3", "INPUT4", "MICLEVEL"):
    ticks(k, [a for a in range(-120, 121, 30) if a or k == "MICLEVEL"], 6.3, 8.14)
    x, y = float(T["K_" + k].x), float(T["K_" + k].y)
    line([[x - 3.15, y + 5.45], [x - 4.1, y + 7.15], [x - 5.85, y + 7.15]])
    line([[x + 3.15, y + 5.45], [x + 4.1, y + 7.15], [x + 5.75, y + 7.15]])
    if k != "MICLEVEL":
        line([[x, y - 6.35], [x, y - 7.2]])
        P.print(
            "printed_icon",
            [x - 1.0, y - 8.55, x + 1.0, y - 6.1],
            "A7",
            icon="triangle_down",
            points=[[x - 1.0, y - 8.55], [x + 1.0, y - 8.55], [x, y - 6.1]],
            color=INK,
        )
ticks("CUEMIX", range(-150, 151, 30), 6.3, 8.14)
FULL = lambda c, r, w, dy=0.0: P.print(
    "printed_arc",
    [float(c.x) - r, float(c.y) + dy - r, float(c.x) + r, float(c.y) + dy + r],
    "A7",
    centre=[float(c.x), float(c.y) + dy],
    r_outer=r,
    arcs=[dict(a0=0, a1=360, w0=w, w1=w)],
    color=INK,
)
N9 = [-150, -112.5, -75, -37.5, 0, 37.5, 75, 112.5, 150]
for k in ("MICHF", "MICLF"):
    FULL(T["K_" + k], 7.21, 1.72)
    ticks(k, N9, 7.1, 8.97, 0.34)
for k in ("HF1", "MF1", "LF1", "HF2", "MF2", "LF2", "RES"):
    FULL(T["K_" + k], 9.01, 2.04, 0.09 if k == "RES" else 0.0)
    ticks(k, N9, 8.9, 11.2)
for k in ("HF1", "MF1", "LF1", "HF2", "MF2", "LF2", "MICHF", "MICLF"):
    q = T["TRI_" + k]
    P.print("printed_icon", q.rect, "A7", icon="triangle_down", points=[[q.x0, q.y0], [q.x1, q.y0], [q.x, q.y1]], color=INK)
for i in range(7):
    q = T[f"DOT_FREQ{i}"]
    P.print("printed_dots", q.rect, "A7", points=[[q.x, q.y]], dot_mm=(q.w + q.h) / 2, color=INK)

# 5.3 words
for k in "1234":
    word("T_INPUT" + k, "INPUT " + k)
    word(f"T_I{k}_MIN", "∞")
    word(f"T_I{k}_MAX", "+10")
for id, w in dict(
    T_MIC="MIC",
    T_L="L",
    T_MIX="MIX",
    T_R="R",
    T_MASTER="MASTER",
    T_MONITOR="MONITOR",
    T_CUE_KNOB="CUE",
    T_MIX_KNOB="MIX",
    T_PHONES="PHONES",
    T_MICLEVEL="MIC LEVEL",
    T_MICHF="HF",
    T_MICLF="LF",
    T_CUE_METER="CUE",
    T_RES="RESONANCE",
    T_MILD="MILD",
    T_WILD="WILD",
    T_FREQ="FREQ",
    T_20HZ="20Hz",
    T_20KHZ="20kHz",
    T_XFADE="XFADE",
    T_CURVE="CURVE",
    T_PHONES_FRONT="PHONES",
    T_ML_MIN="∞",
    T_ML_MAX="MAX",
    T_MHF_MIN="-10",
    T_MHF_MAX="+10",
    T_MLF_MIN="-10",
    T_MLF_MAX="+10",
).items():
    word(id, w)
for c in "12":
    for b in ("HF", "MF", "LF"):
        word(f"T_{b}{c}", b)
        word(f"T_{b}{c}_MIN", "∞")
        word(f"T_{b}{c}_MAX", "+8")
    q = T["T_KILL" + c]
    P.text(
        "Total Kill EQ",
        Shape(dict(q.d, h=2.2), "A7", "drw", 0.15, "T_KILL" + c),
        rot=-90 if c == "1" else 90,
        small_caps=True,
        color=INK,
    )
    P.prints["top"][-1]["rect"] = plain(q.rect)
for i, w in enumerate(("+10", "+6", "+3", "0", "-3", "-6", "-10", "-15", "-20")):
    word(f"T_LED{i}", w)
for k, n in (("MASTER", 11), ("MONITOR", 11), ("PHONES", 12)):
    for i in range(n):
        word(f"T_{k}_{i}", str(i))
BLACK = "#121315"
for k, (part, id, name, w) in KEY.items():
    word("T_K_" + k, w, color=BLACK, on=id)
line(
    [[117.45, 146.13], [118.7, 143.62], [118.95, 143.4], [119.2, 143.5], [119.55, 143.95], [119.8, 144.0], [122.35, 144.0]],
    color=BLACK,
    on="fx.hpf",
)
line(
    [[117.42, 166.65], [120.05, 166.65], [120.35, 166.5], [120.65, 166.05], [120.9, 165.95], [121.15, 166.1], [122.43, 168.68]],
    color=BLACK,
    on="fx.lpf",
)
strokes([[139.19, 187.06, 143.86, 188.33], [139.19, 188.33, 143.86, 187.06]])
line([[150.35, 188.64], [150.35, 186.94], [154.81, 186.94], [154.81, 188.64]])
dx, dy = SHIFT["I_PHONES"]
P.print(
    "printed_arc",
    [191.57 + dx, 288.66 + dy, 198.42 + dx, 292.05 + dy],
    "TOP",
    centre=[195.0 + dx, 292.05 + dy],
    r_outer=3.42,
    arcs=[dict(a0=-90, a1=90, w0=0.57, w1=0.57)],
    color=INK,
    note="headphone sign: band",
)
for a, b in ((191.0, 192.17), (192.39, 192.8), (197.16, 197.57), (197.79, 198.98)):
    P.print(
        "printed_fill",
        [a + dx, 291.98 + dy, b + dx, 294.5 + dy],
        "TOP",
        corner_r=0.15 if b - a < 0.6 else 0.5,
        color=INK,
        note="headphone sign: cushion",
    )
P.brand(spot("BRAND_AH").rect, "A7", "maker's name")
P.brand(spot("BRAND_XONE").rect, "TOP", "star and model logo")


# 5.4 front: x as on the top, z above the desk
def fword(text, x0, z0, x1, z1, src, face="front", tol=0.2, **kw):
    P.text(
        text,
        Shape(dict(x0=x0, y0=z0, x1=x1, y1=z1, x=(x0 + x1) / 2, y=(z0 + z1) / 2, w=x1 - x0, h=z1 - z0), src, "photo", tol, text),
        face=face,
        color=INK,
        **kw,
    )


P.brand([54.3, 47.5, 186.0, 65.5], "P1", "star and model logo", face="front")
fword("PROFESSIONAL DJ MIXER", 78.6, 40.0, 161.2, 44.3, "P1", spacing=1.0)
fword("PHONES", 180.0, 7.6, 190.5, 9.9, "P1")
line(
    [[177.6, 12.0], [177.6, 11.4], [177.9, 10.85], [178.5, 10.65], [193.9, 10.65], [194.5, 10.85], [194.8, 11.4], [194.8, 12.0]],
    "P1",
    0.9,
    "front",
)
P.print(
    "printed_icon",
    [181.0, 11.4, 189.4, 17.7],
    "P1",
    face="front",
    icon="headphones",
    color=INK,
    note="same sign as on the top plate",
)
P.brand([39.0 + 22, 38.0, 238.0, 62.0], "P1", "maker's name", face="left")
P.brand([60.0, 38.0, 237.5, 62.0], "P3", "maker's name", face="right")


# 5.5 rear
def rword(id, text, **kw):
    q = RW[id]
    x0, z0, x1, z1 = kw.pop("rect", None) or [float(v) for v in q.rect]
    P.text(
        text,
        Shape(dict(x0=x0, y0=z0, x1=x1, y1=z1, x=(x0 + x1) / 2, y=(z0 + z1) / 2, w=x1 - x0, h=z1 - z0), "G10", "drw", 0.2, id),
        face="rear",
        color=INK,
        **kw,
    )


for id, w in dict(
    T34_PL="L",
    T34_PHONO="PHONO",
    T34_PR="R",
    T34_LL="L",
    T34_LINE="LINE",
    T34_LR="R",
    T_OFF="OFF",
    T_ON="ON",
    T_FX="FX",
    T_LOOP="LOOP",
    TFX_SL="L",
    TFX_SND="SND",
    TFX_SR="R",
    TFX_RL="L",
    TFX_RTN="RTN",
    TFX_RR="R",
    T12_PL="L",
    T12_PHONO="PHONO",
    T12_PR="R",
    T12_LL="L",
    T12_LINE="LINE",
    T12_LR="R",
    T_SERIAL="SERIAL No:",
    T_ENGINEERED="ENGINEERED IN THE UK BY ALLEN & HEATH LIMITED",
    T_DC12V="DC 12V",
    T_125A="1.25A",
    T_ML="L",
    T_MR="R",
    T_MONL="L",
    T_MONITOR="MONITOR",
    T_MONR="R",
    T_RECL="L",
    T_RECORD="RECORD",
    T_RECR="R",
).items():
    rword(id, w)
rword("T34_INPUT3", "INPUT 3", rect=[191.85, 64.68, 200.05, 66.6])
rword("T34_INPUT4", "INPUT 4", rect=[191.7, 60.27, 200.05, 62.21])
rword("T12_INPUT1", "INPUT 1", rect=[71.8, 64.68, 79.73, 66.6])
rword("T12_INPUT2", "INPUT 2")
rword("T_MASTER", "MASTER", rect=[96.9, 40.34, 107.3, 42.4])
rword("T_MADEIN", "MADE IN CHINA", rect=[25.9, 6.83, 40.56, 8.93])
for a, b in ((191.87, 199.91), (71.63, 79.67)):
    line([[a, 63.47], [b, 63.47]], "G10", 0.4, "rear")
FCC = [
    "This device complies with Part",
    "15 of the FCC Rules. Operation",
    "is subject to the following two",
    "conditions: (1) this device may",
    "not cause harmful interference,",
    "and (2) this device must accept",
    "any interference received, including",
    "interference that may cause",
    "undesired operation.",
    "CAN ICES-3 (B)/NMB-3 (B)",
]
ENDS = [157.2, 157.35, 156.6, 157.4, 157.6, 157.9, 161.0, 154.9, 148.85, 154.6]
for i, (w, u1) in enumerate(zip(FCC, ENDS)):
    z1 = 71.35 - 2.522 * i
    fword(w, 240 - u1, z1 - 1.65, 240 - 132.65, z1, "REAR", face="rear", narrow=True)
for id, icon in dict(
    I_WEEE="weee_bin",
    I_BAR="weee_bar",
    I_CE="ce",
    I_TREE="mountain_2000m",
    I_HOT="no_tropics",
    I_DC="dc_line",
    I_MINUS="minus_ring",
    I_CENTRE="centre_positive",
    I_GROUND="ground",
).items():
    P.print("printed_icon", RW[id].rect, "G10", face="rear", icon=icon, color=INK)
P.brand(RW["BRAND_AH"].rect, "G10", "maker's name", face="rear")
P.brand(RW["BRAND_XONE"].rect, "G10", "star and model logo", face="rear")
U = lambda L: [[round(240 - u, 2), z] for u, z in L]
P.print(
    "printed_frame", [75.67, 10.0, 128.07, 43.16], "G10", face="rear", line_mm=0.4, corner_r=1.1, color=INK, note="round MASTER"
)
for u, z0, z1 in (
    (165.74, 10.0, 43.16),
    (180.1, 10.0, 43.16),
    (44.01, 48.27, 78.96),
    (102.23, 48.27, 78.96),
    (164.33, 48.27, 78.96),
):
    line(U([(u, z0), (u, z1)]), "G10", 0.4, "rear")
for u0 in (57.95, 115.97, 177.98):
    for z0, z1 in ((68.4, 73.2), (54.4, 59.2)):
        P.print(
            "printed_fill",
            [240 - u0 - 4.2, z0, 240 - u0, z1],
            "REAR",
            face="rear",
            color="#8f8d87",
            corner_r=0.3,
            note="bare brushed metal between L and R, no paint",
        )
for u0 in (169.7, 183.8):
    P.print(
        "printed_fill",
        [240 - u0 - 6.1, 26.0, 240 - u0, 30.4],
        "REAR",
        face="rear",
        color="#8f8d87",
        corner_r=0.3,
        note="bare brushed metal between L and R, no paint",
    )

# ---- 6. PROOF AND WORDS --------------------------------------------------------------------------------------------------------
for key_, f, name in (
    ("TOP", "cam-c0", "sister 23C from above"),
    ("HERO", "cam-c1", "sister 23C from the front"),
    ("HERO2", "cam-c2", "sister 23C from the front right"),
    ("P1", "cam-p1", "Xone:23 from the front left"),
    ("P3", "cam-p3c", "Xone:23 from the front right"),
    ("REAR", "cam-B", "sister 23C from behind"),
    ("LEFT", "cam-L", "sister 23C, left end"),
    ("RIGHT", "cam-R", "sister 23C, right end"),
):
    P.camera_file(key_, f"work/{f}.json", name=name)
P.gaps = [
    "Bottom view: no picture of the underside of a Xone:23 or 23C was found; feet screws, vents and the type label are not known.",
    "Rear, left and right end of the Xone:23 itself exist only in small size (brochure pages 1 and 3, guide page 10); shapes were measured on the sister Xone:23C, which has the same pan, plate and sockets. USB and X:LINK of the 23C are not on the Xone:23.",
    "Inside: only the exploded view, one photo of the phono board and one of the open 23C. Boards, rivets and stand-offs are not measured.",
    "The end stops of the three faders are not visible in any picture; the travel is taken from the printed scale and the slots.",
    "The maximum of the EQ knobs is printed +8 on the maker's photos and drawings, +6 on a later used unit; +8 is used here.",
    "The dimension drawing of both guides shows the sister's rear with USB; the Xone:23 has a plain wall there.",
]
P.brief = dict(
    summary="Small two-channel club mixer of black sheet steel: a waisted 2 mm top plate with rack ears over a narrower, 82 mm high pan with sunk panels, tall black knobs with white lines, black fader caps with a white line, seven lit keys and two rows of nine meter lights.",
    start_from="The Xone:23C dossier has the same places. New here: real side outlines of both knobs, cap and sockets, the pan with flanges and sunk panels, every printed word, and corrected heights of the front sockets.",
    new_shapes=[
        "Top plate with a waisted outline (12 corners, all r 10) and rack holes.",
        "Pan 190 mm wide under a 240 mm plate: open corner seams, slots, bent rims, three pressed panels.",
        "Fader cap: two black halves with a line between them, hollow top.",
        "Knobs with five grooves and a white line in the sixth place, black nut visible below the small ones.",
        "Cable clip (P-clip) beside the power input.",
    ],
)
P.play = [
    "INPUT 1 to 4: level of each input; 1 and 3 are phono, 2 and 4 are line, two inputs feed one channel.",
    "HF, MF, LF: total kill EQ, minus infinity to +8 dB.",
    "FILTER: sends the channel to the filter and to the effect loop (SND). Lights blue.",
    "CUE: listen to the channel before the fader. Lights red.",
    "Channel faders and crossfader: VCA; the crossfader curve switch has a soft (left) and a sharp (right) setting.",
    "MIC LEVEL, HF, LF: microphone level and tone.",
    "EXT-ON: switches the external effect loop on. Lights red.",
    "HPF, LPF: filter type; both together make a band-pass or notch. HPF lights amber, LPF white.",
    "RESONANCE: MILD to WILD. FREQ: 20 Hz to 20 kHz.",
    "MASTER, MONITOR: level of the main and the booth output. CUE/MIX: headphone balance. PHONES: headphone level.",
    "Meter: mix left and right, or the cue signal; +10 to -20.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
