"""Omnitronic TRM-202 MK3 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Places come from the vector drawings of the maker's manual (p.6 top and front, p.7 rear). Ten cameras solved on the 154 printed scale dots of
the 3,000 px Thomann photos show that the printing of the real unit is that drawing (0.02 mm median). Heights and everything the drawing
simplifies come from those photos. x runs from the left edge as seen from the front, also for the rear wall; y from the rear edge.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "omnitronic-trm-202-mk3"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
MANUAL = "10355922-Anleitung-117409-1.1000-omnitronic-trm-202mk3-2-kanal-rotary-mixer-de_e.pdf"
P.source(
    "SPEC",
    "mpn10355922-omnitronic-trm-202mk3-2-channel-rotary-mixer.pdf",
    page=2,
    title="Maker's data sheet p.2: size, weight, sockets",
)
P.source(
    "PAGE",
    "steinigke_mpn10355922-omnitronic-trm-202mk3-2-kanal-rotary-mixer.html",
    title="Maker's product page with the spare parts",
    kind="page",
)
P.source("MAN_SPEC", MANUAL, page=19, title="User manual 2023 p.19: technical data (width and depth are swapped there)")
P.source(
    "MAN_OLD",
    "4a0c1f545e5c4feada1160aa0b79c8be09d3.pdf",
    page=19,
    title="User manual 2017 p.19: technical data, 235 x 190 x 95 mm",
)
P.source("D_TOP", MANUAL, page=6, title="User manual p.6: drawing of the top with all printing", tag="drw", tol=0.15)
P.source("D_FRONT", MANUAL, page=6, title="User manual p.6: drawing of the front", tag="drw", tol=0.2)
P.source("D_REAR", MANUAL, page=7, title="User manual p.7: drawing of the rear with all printing", tag="drw", tol=0.2)
for key, number, title in (
    ("TOP", "25", "straight from above"),
    ("NEAR_ISO", "30", "close-up from the rear right, HIGH isolator and channel 2"),
    ("NEAR_MIX", "35", "close-up, MIX, SPLIT and headphone LEVEL"),
    ("NEAR_MID", "40", "close-up, MASTER, BOOTH and the meters"),
    ("FRONT_HIGH", "45", "front from above"),
    ("REAR_HIGH", "50", "rear from above"),
    ("BOTTOM", "55", "from below"),
    ("FRONT", "60", "straight front"),
    ("REAR", "65", "straight rear"),
    ("ANGLE_L", "70", "from the front left, left end"),
    ("ANGLE_R", "75", "from the front right, right end"),
):
    P.source(key, f"photo/thomann_157187{number}.jpg", title=f"Thomann studio photo, {title}", tag="photo", tol=0.15)
for key, name, title in (
    ("M_ANGLE_L", "steinigke_10355922a.jpg", "from the front left"),
    ("M_ANGLE_R", "steinigke_10355922b.jpg", "from the front right"),
    ("M_TOP", "steinigke_10355922c.jpg", "straight from above"),
    ("M_REAR", "steinigke_10355922d.jpg", "rear with the four short-circuit plugs in the phono sockets"),
    ("M_REAR_HIGH", "steinigke_10355922e.jpg", "rear from above"),
    ("M_FRONT_HIGH", "steinigke_10355922f.jpg", "front from above"),
):
    P.source(key, name, title=f"Maker photo, {title}", tag="photo", tol=0.2)
for key, name, title in (
    ("S_PLATE", "photo/steinigke_e6509669a.jpg", "Maker's spare E6509669: the bare front plate with its printing and openings"),
    ("S_KNOB_L", "photo/steinigke_e6509489a.jpg", "Maker's spare E6509489: large knob, 33.5 mm"),
    ("S_KNOB_M", "photo/steinigke_e6509078a.jpg", "Maker's spare E6509078: medium knob, 26.5 mm"),
    ("S_KNOB_S", "photo/steinigke_e6509488a.jpg", "Maker's spare E6509488: small knob, 22.5 mm"),
    ("S_CAP", "photo/steinigke_e6519788a.jpg", "Maker's spare E6519788: cap of the small push switches"),
    ("S_SWITCH", "photo/steinigke_e0054062a.jpg", "Maker's spare E0054062: phono / line push switch"),
    ("S_INLET", "photo/steinigke_e4001175a.jpg", "Maker's spare E4001175: mains inlet with fuse drawer"),
    ("S_JACK", "photo/steinigke_e0197931a.jpg", "Maker's spare E0197931: 6.3 mm headphone socket with its hexagon nut"),
    ("S_JACK_B", "photo/steinigke_e0197931b.jpg", "Maker's spare E0197931: 6.3 mm headphone socket, second view"),
    ("S_MIC", "photo/steinigke_e6510089a.jpg", "Maker's spare E6510089: XLR microphone socket"),
    (
        "S_INPUT",
        "photo/steinigke_e6509674a.jpg",
        "Maker's spare E6509674: input board with the RCA blocks, XLR sockets, trimmers and push switches",
    ),
    ("S_INPUT_B", "photo/steinigke_e6509674b.jpg", "Maker's spare E6509674: input board, second view"),
    (
        "S_MASTER",
        "photo/steinigke_e6509673a.jpg",
        "Maker's spare E6509673: master board with the meter LEDs, pots and push switches",
    ),
    ("S_MASTER_B", "photo/steinigke_e6509673b.jpg", "Maker's spare E6509673: master board, second view"),
    ("S_CHANNEL", "photo/steinigke_e6509664a.jpg", "Maker's spare E6509664: channel board with LEDs, pots and push switches"),
    ("S_ISO", "photo/steinigke_e6509672a.jpg", "Maker's spare E6509672: isolator board"),
):
    P.source(key, name, title=title, tag="photo", tol=0.3)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W = pub(190, "SPEC", "19 cm; the plate measures 189.8 between its broken edges on the photo from above")
D = pub(235, "MAN_OLD", "case without sockets; the drawing and two photos give 235.0 as well")
CASE_H = drw(80, "D_FRONT", "bottom to upper edge of the case; the straight photos give 80.1", 0.2)
PLATE = photo(2.0, "FRONT+REAR", "edge of the steel plate", 0.15)
FOOT = photo(6.5, "FRONT+REAR+BOTTOM", "case bottom to desk", 0.5)
H = photo(88.5, "FRONT+REAR+FRONT_HIGH", "feet 6.5 + case 80 + plate 2", 0.5)
w, d, h, foot, plate, case_h = float(W), float(D), float(H), float(FOOT), float(PLATE), float(CASE_H)
P.identity = dict(
    brand="Omnitronic",
    model="TRM-202 MK3",
    maker="Steinigke Showtechnic GmbH",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=pub(2017, "MAN_OLD", "date of the first manual"),
    status="current",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(3.0, "D_TOP", "corners of the top plate", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=pub(250, "SPEC", "with the sockets"),
        height_mm=pub(107, "SPEC", "with feet and knobs"),
        weight_kg=pub(2.68, "SPEC"),
    ),
    measured=dict(
        case_height_mm=photo(82.0, "FRONT+REAR", "case bottom to the face of the top plate", 0.2),
        height_with_knobs_mm=photo(105.7, "FRONT+REAR", "desk to the top of the LEVEL knobs", 0.6),
    ),
    feet=dict(count=4, dia_mm=20.6, centres_mm=[[18, 34.4], [172, 34.4], [18, 203], [172, 203]]),
    engine=dict(
        body_color="#17181a",
        face_color="#17181a",
        top_color="#161718",
        legend_color="#e9eaec",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="case",
        material="folded steel sheet, 1 mm",
        finish="black powder coat with a fine grain",
        color="#17181a",
        src="REAR",
    ),
    dict(
        part="top plate",
        material="steel plate, 2 mm",
        finish="black, smooth satin, white screen print",
        color="#161718",
        src="TOP",
    ),
]
P.specs = dict(
    power="100-240 V AC, 50/60 Hz, 6.5 W",
    weight_kg=2.68,
    isolator="3 bands, 300 Hz and 4000 Hz, off to +9 dB",
    output_max="+22 dBu",
)
P.io = [
    dict(panel="front", what="XLR microphone input", count=1),
    dict(panel="front", what="headphones 6.3 mm", count=1),
    dict(panel="rear", what="RCA stereo inputs: 2 line, 2 phono / line", count=4),
    dict(panel="rear", what="RCA stereo outputs: master, booth, record", count=3),
    dict(panel="rear", what="XLR outputs: master L/R, booth L/R", count=4),
    dict(panel="rear", what="ground terminals", count=2),
    dict(panel="rear", what="mains inlet with fuse", count=1),
]


# ---- helpers ---------------------------------------------------------------------------------------------------------------------
def circle(r, n=48, x=0.0, y=0.0):
    return [[round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


def arc(cx, cy, r, a0, a1, n=5):
    """points on a corner, angles in degrees from the first axis to the second"""
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def fluted(ridge, low, rho, first=0.0, count=7, fine=6):
    """outline of a knob body from above: ridges on the circle `ridge`, round flutes of radius rho that reach down to `low`; a ridge at 0
    degrees (toward the pointer = the rear edge)"""
    c = low + rho
    half = math.degrees(math.acos((ridge**2 + c**2 - rho**2) / (2 * ridge * c)))
    step, out = 360 / count, []
    for i in range(count):
        a0, a1 = first + i * step - step / 2 + half, first + i * step + step / 2 - half
        out += [(a0 + (a1 - a0) * k / fine, ridge) for k in range(fine + 1)]
        mid = first + i * step + step / 2
        for k in range(1, 2 * fine):
            b = mid - half + half * k / fine
            u = math.radians(b - mid)
            out.append((b, c * math.cos(u) - math.sqrt(rho**2 - (c * math.sin(u)) ** 2)))
    return [[round(r * math.sin(math.radians(a)), 3), round(-r * math.cos(math.radians(a)), 3)] for a, r in out]


def teeth(r_out, r_in, count):
    """outline of a knurled head: `count` pointed teeth"""
    return [
        [round(r * math.sin(math.pi * k / count), 3), round(-r * math.cos(math.pi * k / count), 3)]
        for k in range(2 * count)
        for r in [r_out if k % 2 == 0 else r_in]
    ]


def hexagon(flats, turn=0.0):
    r = flats / math.sqrt(3)
    return [
        [round(r * math.sin(math.radians(60 * k + turn)), 3), round(-r * math.cos(math.radians(60 * k + turn)), 3)]
        for k in range(6)
    ]


ph = lambda v, src, how=None, tol=0.15: photo(v, src, how, tol)
xy = lambda x, y, tol=0.15: (drw(x, "D_TOP", None, tol), drw(y, "D_TOP", None, tol))
fz = lambda x, z, tol=0.2: (
    drw(x, "D_FRONT", None, tol),
    drw(round(foot + z, 2), "D_FRONT", f"feet + {z:g} above the bottom of the case", tol + 0.5),
)
rz = lambda x, z, tol=0.2: (
    drw(x, "D_REAR", None, tol),
    drw(round(foot + z, 2), "D_REAR", f"feet + {z:g} above the bottom of the case", tol + 0.5),
)
BLACK, STEEL, WHITE, NICKEL, HOLE = "#0d0d0f", "#b9bcc0", "#eceded", "#c9cbce", "#050506"

# ---- 3. pieces -------------------------------------------------------------------------------------------------------------------
# places on the walls: x from the left edge as seen from the front, z above the bottom of the case
CH1, CH2, OUT = (17, 31), (128, 142), (45, 59)
RED_Z, WHITE_Z = 29.5, 15.5
RCA_AT = [(x, z) for x in CH1 + CH2 + OUT for z in (RED_Z, WHITE_Z)] + [(59, 47.0), (45, 47.0)]
XLR_AT = dict(master_r=(105.5, 47.0), master_l=(80.5, 47.0), booth_r=(105.5, 20.5), booth_l=(80.5, 20.5))
SENS_AT, LINE_AT, POST_AT = ((17, 47), (142, 47)), ((31, 47), (128, 47)), ((17, 63), (142, 63))
ROCKER_AT, INLET_AT = (168.5, 53.0), (168.5, 23.0)
MIC_AT, JACK_AT = (30.15, 20.0), (160.0, 20.0)

SHEET, R_SIDE, R_END, R_LOW = 1.0, 1.9, 1.6, 1.6
under = h - plate


def folded(half, lip, r_top):
    """one wall of the box as seen from its end: bottom bend, wall, top bend and the lip that carries the top plate (outer face at `half`)"""
    a, b, s = half - R_LOW, half - r_top, SHEET
    return (
        [[a, foot]]
        + arc(a, foot + R_LOW, R_LOW, -90, 0)
        + arc(b, under - r_top, r_top, 0, 90)
        + [[half - lip, under], [half - lip, under - s]]
        + arc(b, under - r_top, r_top - s, 90, 0)
        + arc(a, foot + R_LOW, R_LOW - s, 0, -90)
        + [[a, foot + s]]
    )


mirror = lambda pts: [[-x, z] for x, z in pts][::-1]
hx, hy = w / 2, d / 2


def cut_wall(face, x, z, size, r=0.0):
    """an opening in the front or rear wall: size = diameter, or (width, height); z above the bottom of the case"""
    s = 1 if face == "front" else -1
    shape = dict(cyl=[size, 4]) if isinstance(size, (int, float)) else dict(box=[size[0], size[1], 4], r=r)
    return dict(**shape, at=[round(x - hx, 2), s * (hy + 1), round(foot + z, 2)], axis=[0, -s, 0], cut=True)


def corners(face):
    """the joints at both ends of the front and rear wall: gap under the lip of the side wall, wide joint, round relief at the bottom"""
    s, out = 1 if face == "front" else -1, []
    for e in (-1, 1):
        out += [
            dict(box=[9.4, 14, 3.0], at=[e * (hx - 5.2), s * (hy - 4), round(h - 3.7, 2)], cut=True),
            dict(
                pts=[
                    [e * v, z]
                    for v, z in (
                        (hx - 0.5, h - 70.3),
                        (hx - 1.05, h - 69.9),
                        (hx - 1.9, h - 69.1),
                        (hx - 1.9, h - 14.4),
                        (hx - 1.05, h - 13.6),
                        (hx - 0.5, h - 13.2),
                    )
                ],
                d=4,
                at=[0, s * hy, 0],
                cut=True,
            ),
            dict(cyl=[2.2, 4], at=[e * (hx - 1.9), s * (hy + 1), round(h - 80.6, 2)], axis=[0, -s, 0], cut=True),
        ]
    return out


END = folded(hy, 10.0, R_END)
CASE = [
    dict(box=[w - 2 * R_LOW, d - 2 * R_LOW, SHEET], at=[0, 0, foot]),
    dict(pts=mirror(END), d=w - 2 * SHEET - 0.16, turn=90),
    *[cut_wall("rear", x, z, 12.1) for x, z in RCA_AT],
    *[cut_wall("rear", x, z, 21.6) for x, z in XLR_AT.values()],
    *[cut_wall("rear", x, z, 7.0) for x, z in SENS_AT],
    *[cut_wall("rear", x, z, (10.0, 7.0), 0.7) for x, z in LINE_AT],
    cut_wall("rear", *ROCKER_AT, (13.0, 19.2), 0.5),
    cut_wall("rear", *INLET_AT, (27.0, 30.0), 1.0),
    *corners("rear"),
    dict(pts=END, d=w - 2 * SHEET - 0.16, turn=90),
    cut_wall("front", *MIC_AT, 23.0),
    cut_wall("front", *JACK_AT, 9.8),
    *corners("front"),
    dict(pts=folded(hx, 8.9, R_SIDE), d=d),
    dict(pts=mirror(folded(hx, 8.9, R_SIDE)), d=d),
]
P.part(
    "case",
    "Case: one folded steel sheet, bottom and four walls",
    "chassis",
    dict(w=W, d=D, h=CASE_H),
    look=dict(type="chassis"),
    dims=dict(
        sheet=ph(SHEET, "FRONT+REAR", "edge of the side walls, seen at both ends of the front and rear wall", 0.15),
        bend_r_low=ph(R_LOW, "BOTTOM+FRONT", "lower edges", 0.4),
        bend_r_side=ph(R_SIDE, "FRONT+REAR", "upper edge of the side walls", 0.4),
        bend_r_front=ph(R_END, "FRONT+REAR", "upper edge of the front and rear wall", 0.4),
        side_lip=ph(8.9, "FRONT+REAR", "lip of the side walls under the top plate", 0.3),
        front_lip=est(10, "as wide as the lip of the side walls, hidden by the top plate", 3),
        lip_gap=ph(0.75, "FRONT+REAR", "dark gap under the lip, x 1.0 to 9.9 from each end", 0.2),
        joint=ph(0.9, "FRONT+REAR", "wide part of the joint, x 1.0 to 1.9, from 13.6 to 69.9 below the top face", 0.2),
        relief_dia=ph(2.2, "REAR+BOTTOM", "round relief at each lower corner", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=CASE,
        front_outline=[
            *arc(R_LOW, foot + R_LOW, R_LOW, 180, 270),
            *arc(w - R_LOW, foot + R_LOW, R_LOW, -90, 0),
            *arc(w - R_SIDE, under - R_SIDE, R_SIDE, 0, 90),
            *arc(R_SIDE, under - R_SIDE, R_SIDE, 90, 180),
        ],
        end_outline=[
            *arc(R_LOW, foot + R_LOW, R_LOW, 180, 270),
            *arc(d - R_LOW, foot + R_LOW, R_LOW, -90, 0),
            *arc(d - R_END, under - R_END, R_END, 0, 90),
            *arc(R_END, under - R_END, R_END, 90, 180),
        ],
        base="desk",
        c="photo",
        src="FRONT+REAR+BOTTOM",
        tol=0.3,
    ),
    material="steel sheet, 1 mm",
    colour="#17181a",
    finish="black powder coat, fine grain, half matt; the lower bends mirror the table as a thin light line",
    detail=[
        "The side walls run over the whole depth; front and rear wall stand between them, so a joint line shows 1.0 mm from each end of the front and the rear.",
        "The lips of the side walls carry the top plate; below them a dark gap of 0.75 mm shows at each upper corner of the front and the rear.",
        "The bottom belongs to the same sheet: there is no bottom plate and there are no vents.",
    ],
    refs=[
        ("REAR", "rear wall, grain of the paint, joints at both ends"),
        ("FRONT", "front wall and joints"),
        ("ANGLE_L", "front and left end"),
        ("ANGLE_R", "front and right end"),
        ("BOTTOM", "underside"),
    ],
    build=[
        "Bend the bottom and four walls out of 1 mm sheet with the radii given; leave the joints open at the corners.",
        "Cut the openings of the front and the rear wall.",
        "Add the grain of the paint as a fine bump map (grain about 0.5 to 1 mm, very low).",
    ],
    unknown=["inside of the case", "width of the lips of the front and rear wall"],
)
P.part(
    "top_cover",
    "Top cover: printed steel plate",
    "plate",
    dict(w=W, d=D, h=PLATE),
    look=dict(type="plate"),
    dims=dict(corner_r=drw(3.0, "D_TOP", None, 0.3)),
    material="steel plate",
    colour="#161718",
    finish="black, smooth satin with a very fine grain; white screen print",
    detail=[
        "The printing of the unit in the shop photos sits 0.4 mm further left and 0.5 mm further to the front than the openings, turned by 0.1 degree. This packet uses the drawn place: every ring of dots round the middle of its knob.",
    ],
    refs=[
        ("S_PLATE", "the plate on its own with every opening"),
        ("TOP", "outline and printing"),
        ("D_TOP", "outline and printing as a drawing"),
        ("FRONT_HIGH", "edge and corners"),
    ],
    build=[
        "Cut one opening for every control, light and screw.",
        "Sink the eight screw holes.",
        "Print the white artwork on it.",
        "Break the upper edge by 0.2 mm.",
    ],
    maker_part="E6509669",
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=ph(20.6, "FRONT+REAR+BOTTOM", "at the case", 0.3), h=FOOT),
    look=dict(type="foot"),
    dims=dict(
        ground_dia=ph(19.6, "BOTTOM+FRONT", "at the desk", 0.3),
        groove_1_r=ph(6.0, "BOTTOM", "middle of the inner ring groove", 0.3),
        groove_2_r=ph(7.85, "BOTTOM", "middle of the outer ring groove", 0.3),
        groove_w=ph(0.45, "BOTTOM", "both ring grooves", 0.2),
        hole_dia=ph(9.0, "BOTTOM", "round the pin", 0.3),
        pin_dia=ph(6.3, "BOTTOM", "dished end of the pin", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [4.5, foot],
                    [10.3, foot],
                    [9.85, 0.25],
                    [9.6, 0],
                    [8.08, 0],
                    [8.08, 0.4],
                    [7.62, 0.4],
                    [7.62, 0],
                    [6.23, 0],
                    [6.23, 0.4],
                    [5.77, 0.4],
                    [5.77, 0],
                    [4.65, 0],
                    [4.5, 0.15],
                    [4.5, foot],
                ]
            ),
            dict(cyl=[9.2, 1.0], at=[0, 0, foot - 1], colour="#050506"),
            dict(rz=[[0, foot], [3.3, foot], [3.15, 1.4], [2.7, 0.95], [1.6, 1.05], [0, 1.15]]),
        ],
        base="desk",
        c="photo",
        src="BOTTOM+FRONT+REAR",
        tol=0.4,
    ),
    material="rubber with a plastic push-in pin",
    colour="#101011",
    finish="matt, slightly dusty; the pin half gloss",
    detail=["Two ring grooves in the underside.", "The foot is held by a push-in pin with a dished end; there is no screw."],
    refs=[("BOTTOM", "four feet from below"), ("FRONT", "side outline"), ("REAR", "side outline")],
    build=["Turn the cone with its two grooves and the hole.", "Stand the pin in the hole."],
    unknown=["depth of the grooves and of the hole round the pin"],
)


def knob(id, name, number, dia, skirt, foot_z, top, ridge, low, rho, disc, sunk, hole, edge, src, page, title):
    """skirt = [lower edge, upper edge] of the flange, foot_z = where the fluted body meets it, top = upper face; all above the plate"""
    r = dia / 2
    lip = top - sunk
    solids = [
        dict(
            rz=[
                [0, skirt[0]],
                [r - 0.15, skirt[0]],
                [r, skirt[0] + 0.15],
                [r, skirt[1] - 0.2],
                [r - 0.25, skirt[1]],
                [ridge[1] + 0.2, foot_z],
                [0, foot_z],
            ]
        ),
        dict(xy=fluted(ridge[1], low + 0.15, rho), h=round(top - foot_z + 0.3, 2), at=[0, 0, round(foot_z - 0.3, 2)], round=edge),
        dict(cyl=[2 * disc + 0.3, sunk + 1], at=[0, 0, round(lip, 2)], cut=True),
        dict(cyl=[2 * disc, 0.4], at=[0, 0, round(lip - 0.4 + 0.02, 2)], colour="#d9dadb", metal=True),
        dict(
            box=[1.05, round(ridge[1] - disc + 0.12, 2), 0.3],
            at=[0, round(-(disc + ridge[1] + 0.12) / 2, 2), round(top - 0.28, 2)],
            colour=WHITE,
        ),
        dict(box=[1.05, 0.5, round(top - foot_z, 2)], at=[0, round(-(ridge[1] - 0.16), 2), round(foot_z, 2)], colour=WHITE),
        dict(cyl=[3.6, 3.0], at=[0, round(low - 1.2, 2), hole], axis=[0, 1, 0], cut=True),
        dict(cyl=[3.3, 1.2], at=[0, round(low - 2.6, 2), hole], axis=[0, 1, 0], colour="#5a514c", metal=True),
        dict(cyl=[6.0, round(skirt[0] + 0.2, 2)], at=[0, 0, 0], colour="#8d9094", metal=True),
    ]
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=pub(dia, src, "listed diameter of the spare part = the skirt"),
            h=ph(top, "NEAR_MID+NEAR_ISO+FRONT", "upper face above the plate", 0.2),
            top_dia=ph(2 * disc, "FRONT_HIGH+REAR_HIGH", "aluminium disc"),
        ),
        look=dict(type="knob", style="knob_pointer fluted", cap_color="#d9dadb", body_color=BLACK, ribs=7),
        dims=dict(
            body_dia=ph(2 * ridge[1], "NEAR_MID+NEAR_ISO", "over two ridges, at the foot", 0.3),
            body_dia_top=ph(2 * ridge[0], "NEAR_MID+TOP", "over two ridges, at the top", 0.3),
            flute_bottom_r=ph(low, "TOP+NEAR_MID", "from the axis to the bottom of a flute", 0.3),
            flute_r=ph(rho, "TOP+NEAR_MID", "round of a flute", 0.4),
            skirt_low=ph(skirt[0], "NEAR_ISO+NEAR_MID", "lower edge of the skirt above the plate", 0.3),
            skirt_up=ph(skirt[1], "NEAR_ISO+NEAR_MID", "upper edge of the skirt", 0.3),
            body_foot=ph(foot_z, "NEAR_ISO+NEAR_MID", "where the fluted body meets the skirt", 0.3),
            disc_below_rim=ph(sunk, "NEAR_MID", "the disc lies a little lower than the black rim", 0.2),
            top_edge_r=ph(edge, "NEAR_MID", "round of the upper edge", 0.2),
            pointer_w=ph(1.05, "NEAR_MID+TOP", "white line"),
            set_screw_z=ph(hole, "FRONT+NEAR_ISO", "middle of the set screw above the plate", 0.3),
            opening_dia=ph(8.7 if dia > 30 else 8.0, "S_PLATE", "hole for the shaft in the bare plate", 0.3),
        ),
        profile=dict(kind="solids", solids=solids, base="face of the top plate", c="photo", src="NEAR_MID+NEAR_ISO+TOP", tol=0.3),
        material="hard plastic with a spun aluminium disc",
        colour=BLACK,
        finish="body high gloss black; disc bright aluminium with fine turned rings (about 0.28 mm apart)",
        detail=[
            "7 ridges and 7 round flutes, 51.4 degrees apart.",
            "A white line runs from the disc over one ridge, down its side and over the skirt.",
            "The set screw (hexagon socket) sits in the flute opposite the line, in a brown-grey steel thread.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=drw(300, "D_TOP", "from the first to the last printed dot", 3)),
        mount="round 6 mm shaft, held by the set screw",
        refs=[
            (src, "the piece on its own"),
            ("NEAR_MID", "ridges, disc and line close up"),
            ("NEAR_ISO", "skirt and flutes from the side"),
            ("TOP", "from above"),
            ("FRONT", "side outline and set screws"),
        ],
        build=[
            "Turn the skirt.",
            "Pull the fluted outline up and round its upper edges.",
            "Sink the disc into the top and give it a circular brushed normal map.",
            "Lay the white line into the ridge and over the rim.",
            "Cut the hole for the set screw.",
        ],
        unknown=["underside"],
    )
    P.spare(id, number, f"https://media.steinigke.de/images/71600/09/{number.lower()}a.jpg", page, title)


PARTS = "https://www.steinigke.de/mpn"
knob(
    "knob_large",
    "Large knob (BASS, MID, HIGH)",
    "E6509489",
    33.5,
    (1.1, 3.0),
    3.75,
    16.3,
    (15.2, 15.6),
    13.2,
    4.5,
    11.2,
    0.25,
    8.7,
    0.35,
    "S_KNOB_L",
    PARTS + "e6509489-knopf-poti-trm-202mk3-schwarz-innen-silber-335mm-gross.html",
    "large knob, 33.5 mm",
)
knob(
    "knob_medium",
    "Medium knob (channel LEVEL, MASTER)",
    "E6509078",
    26.5,
    (1.45, 2.8),
    3.6,
    15.9,
    (11.85, 12.15),
    10.4,
    4.3,
    7.8,
    0.5,
    7.3,
    0.6,
    "S_KNOB_M",
    PARTS + "e6509078-knopf-poti-iso-23d-dj-isolator-schwarz-innen-silber-265mm-mittel.html",
    "medium knob, 26.5 mm",
)
knob(
    "knob_small",
    "Small knob (HIGH, LOW, MIC, BOOTH, MIX, LEVEL)",
    "E6509488",
    22.5,
    (3.05, 4.95),
    5.35,
    15.5,
    (9.25, 9.4),
    8.0,
    3.5,
    6.15,
    0.35,
    9.0,
    0.35,
    "S_KNOB_S",
    PARTS + "e6509488-knopf-poti-trm-202mk3-schwarz-innen-silber-225mm-klein.html",
    "small knob, 22.5 mm",
)


def cap(id, name, foot_d, top_d, high, pressed, hole, shape, finish, src):
    P.part(
        id,
        name,
        "button",
        dict(
            dia=ph(foot_d, src, "at the plate", 0.2),
            h=ph(high, "NEAR_ISO+NEAR_MIX+NEAR_MID", "above the plate, not pressed", 0.3),
        ),
        look=dict(type="button", style="round cap", cap_color="#111113"),
        dims=dict(
            top_dia=ph(top_d, src, "flat end inside the rounded edge", 0.3),
            h_pressed=ph(pressed, "NEAR_ISO+NEAR_MID", "locked position", 0.3),
            opening_dia=ph(hole, "S_PLATE", "hole in the plate", 0.3),
        ),
        profile=dict(kind="turned", rz=shape, base="face of the top plate", c="photo", src=src, tol=0.3),
        material="plastic",
        colour="#111113",
        finish=finish,
        motion=dict(
            kind="press",
            axis="z",
            travel_mm=ph(round(high - pressed, 2), "NEAR_ISO+NEAR_MID", "locks in the lower position", 0.4),
        ),
        mount="pushed on the white post of the switch",
        refs=[
            ("NEAR_ISO" if id == "cap_small" else "NEAR_MIX", "the cap in place"),
            ("S_CAP", "the cap on its own" if id == "cap_small" else "the smaller sister cap on its own"),
            ("NEAR_MID", "close up"),
            ("TOP", "from above"),
        ],
        build=["Turn the outline."],
    )


cap(
    "cap_small",
    "Small push cap (phono / line, CUE)",
    5.8,
    4.8,
    3.65,
    2.65,
    6.8,
    [[0, -1.5], [2.9, -1.5], [2.9, 0], [2.88, 3.0], [2.8, 3.35], [2.62, 3.55], [2.4, 3.65], [0, 3.65]],
    "gloss, flat end with a rounded edge",
    "NEAR_ISO",
)
P.spare(
    "cap_small",
    "E6519788",
    "https://media.steinigke.de/images/71600/19/e6519788a.jpg",
    PARTS + "e6519788-knopf-filter-cue-trm-422-sw.html",
    "cap of the small push switches",
)
cap(
    "cap_large",
    "Large push cap (ON, SPLIT)",
    7.0,
    5.9,
    3.3,
    1.9,
    7.95,
    [[0, -1.5], [3.5, -1.5], [3.5, 0], [3.35, 2.7], [3.2, 3.08], [2.95, 3.3], [0, 3.3]],
    "satin, flat end with a rounded edge",
    "NEAR_MIX",
)


def led(id, name, off, light, use):
    P.part(
        id,
        name,
        "led",
        dict(
            dia=ph(3.05, "NEAR_MID+NEAR_ISO", None, 0.15),
            h=ph(2.0, "NEAR_MID+NEAR_ISO", "top of the dome above the plate; it differs a little from light to light", 0.6),
        ),
        look=dict(type="led", light=light),
        dims=dict(opening_dia=ph(3.7, "S_PLATE+NEAR_ISO", "hole in the plate", 0.2)),
        profile=dict(
            kind="turned",
            rz=[
                [0, -2.5],
                [1.52, -2.5],
                [1.52, 0.5],
                [1.46, 0.9],
                [1.3, 1.27],
                [1.06, 1.58],
                [0.75, 1.82],
                [0.39, 1.96],
                [0, 2.0],
            ],
            base="face of the top plate",
            c="photo",
            src="NEAR_ISO+NEAR_MID",
            tol=0.3,
        ),
        material="clear tinted epoxy",
        colour=off,
        finish="clear gloss dome; the lead frame shows faintly inside",
        detail=[
            "The light stands free in a slightly larger hole, often 0.1 to 0.3 mm off its middle.",
            "Lit: the foot of the dome glows brightest, a soft glow lies on the plate round it.",
        ],
        light=dict(colour=light, where="whole dome, brightest at its foot", off=f"tinted {off}"),
        standard="led_3mm",
        refs=[
            ("NEAR_MID", "domes close up"),
            ("NEAR_ISO", "side outline in the hole"),
            ("S_MASTER" if use == "meter" else "S_CHANNEL", "the LEDs on their board"),
            ("TOP", "in place"),
        ],
        build=["Turn the cylinder with its half-ball end.", "Glow inside when lit."],
    )


led("led_yellow", "Yellow LED, 3 mm", "#b98a1c", "#ffe23a", "channel")
led("led_green", "Green LED, 3 mm", "#5f9a52", "#a6ee32", "meter")
led("led_red", "Red LED, 3 mm", "#8a1518", "#ff2a20", "meter")

P.part(
    "xlr_female",
    "XLR microphone socket",
    "socket",
    dict(
        dia=ph(22.3, "FRONT+ANGLE_L", "round front of the socket in the opening", 0.4),
        recess=est(9, "usual depth of a female XLR", 1.5),
        protrude=est(0.3, "about level with the wall", 0.4),
        h=est(0.3, "about level with the wall", 0.4),
    ),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(insert_dia=ph(15.4, "FRONT+ANGLE_L", None, 0.4), latch_w=ph(10.3, "FRONT", "PUSH tab", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[22.3, 0.3]),
            dict(cyl=[19.0, 1.0], at=[0, 0, -0.4], cut=True),
            dict(cyl=[19.0, 0.4], at=[0, 0, -0.4], colour="#050506"),
            dict(cyl=[15.4, 0.6], at=[0, 0, -0.4]),
            dict(cyl=[2.6, 1.0], at=[-4.0, 0, 0], colour="#000000"),
            dict(cyl=[2.6, 1.0], at=[4.0, 0, 0], colour="#000000"),
            dict(cyl=[2.6, 1.0], at=[0, 4.0, 0], colour="#000000"),
            dict(
                xy=[[-5.1, -11.9], [5.1, -11.9], [5.1, -9.6], [3.3, -8.4], [-3.3, -8.4], [-5.1, -9.6]],
                h=0.8,
                at=[0, 0, 0.2],
                colour="#8f9296",
                metal=True,
            ),
        ],
        base="front wall",
        c="photo",
        src="FRONT+ANGLE_L",
        tol=0.4,
    ),
    material="black plastic, nickel latch",
    colour="#121214",
    finish="satin; latch bright nickel with PUSH pressed in",
    refs=[("S_MIC", "the socket on its own"), ("FRONT", "straight on"), ("ANGLE_L", "from the left")],
    build=[
        "Set the socket behind the opening.",
        "Sink the ring-shaped gap 9 mm deep and add three contact holes.",
        "Bend the PUSH tab out of 0.8 mm sheet.",
    ],
    standard="xlr_female_pcb_neutrik_b",
    maker_part="E6510089",
)
P.part(
    "xlr_male",
    "XLR output socket",
    "socket",
    dict(
        dia=ph(23.0, "REAR", "black ring in front of the wall", 0.4),
        protrude=ph(1.0, "REAR_HIGH", "ring in front of the wall", 0.6),
        h=ph(1.0, "REAR_HIGH", "ring in front of the wall", 0.6),
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        mouth_dia=ph(17.0, "REAR", None, 0.4),
        pin_dia=ph(2.4, "REAR", None, 0.3),
        pins_from_centre=ph(4.0, "REAR", None, 0.3),
        depth=est(11, "usual depth of a male XLR", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [11.5, 0], [11.5, 0.6], [11.0, 1.0], [8.6, 1.0], [8.3, 0.7], [0, 0.7]]),
            dict(cyl=[17.0, 0.6], at=[0, 0, 0.45], colour="#050506"),
            dict(cyl=[2.4, 0.5], at=[-4.0, 0, 0.8], colour="#d8d2c4", metal=True),
            dict(cyl=[2.4, 0.5], at=[4.0, 0, 0.8], colour="#d8d2c4", metal=True),
            dict(cyl=[2.4, 0.5], at=[0, 4.0, 0.8], colour="#d8d2c4", metal=True),
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="black plastic, silvered pins",
    colour="#121214",
    finish="satin",
    refs=[("REAR", "four sockets straight on"), ("S_INPUT", "the sockets on their board"), ("REAR_HIGH", "from above")],
    build=["Turn the ring.", "Sink the mouth 11 mm and stand three pins in it."],
    standard="xlr_male_pcb_neutrik_b",
)
P.part(
    "wall_screw",
    "Screw beside an XLR or RCA socket",
    "screw",
    dict(dia=ph(5.4, "REAR", "head", 0.4), h=ph(1.6, "REAR_HIGH", "head height", 0.5)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.7, 0], [2.7, 0.7], [2.2, 1.3], [1.3, 1.6], [0, 1.6]]),
            dict(box=[3.0, 0.7, 1.2], at=[0, 0, 0.8], cut=True),
            dict(box=[0.7, 3.0, 1.2], at=[0, 0, 0.8], cut=True),
        ],
        base="wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="steel",
    colour="#1b1b1d",
    finish="black zinc, half gloss",
    refs=[("REAR", "cross recess, black heads"), ("FRONT", "beside the microphone socket"), ("REAR_HIGH", "from above")],
    build=["Turn the pan head and cut the cross recess."],
    standard="screw_pan_phillips_iso7045",
)


def rca(id, name, ring):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=ph(10.4, "REAR", "metal flange", 0.3),
            protrude=ph(7.3, "REAR_HIGH", "end of the barrel behind the wall", 0.8),
            h=ph(7.3, "REAR_HIGH", "end of the barrel behind the wall", 0.8),
        ),
        look=dict(type="socket", style=id),
        dims=dict(
            barrel_dia=ph(8.4, "REAR", None, 0.3), insulator_dia=ph(6.0, "REAR", None, 0.3), hole_dia=ph(3.35, "REAR", None, 0.3)
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[10.4, 0.8], colour="#c9cbce", metal=True),
                dict(cyl=[8.4, 7.3], colour="#c9cbce", metal=True),
                dict(cyl=[6.0, 0.6], at=[0, 0, 6.8], colour=ring),
                dict(cyl=[3.35, 0.7], at=[0, 0, 6.85], colour="#070708"),
            ],
            base="rear wall",
            c="photo",
            src="REAR",
            tol=0.4,
        ),
        material="nickel-plated brass, plastic insert",
        colour=ring,
        finish="bright nickel, matt insert",
        refs=[("REAR", "straight on"), ("S_INPUT", "the blocks on their board"), ("REAR_HIGH", "from above")],
        build=["Turn the barrel with its flange.", "Set the coloured insert into the mouth and bore the hole."],
        standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
    )


rca("rca_red", "RCA socket, red (right)", "#b3121b")
rca("rca_white", "RCA socket, white (left)", "#efeeea")
P.part(
    "jack_63",
    "Headphone socket 6.3 mm with its hexagon nut",
    "socket",
    dict(
        dia=ph(16.0, "FRONT", "over the flats of the nut", 0.6),
        protrude=ph(4.0, "FRONT_HIGH", "end of the bush in front of the wall", 1.0),
        h=ph(4.0, "FRONT_HIGH", "end of the bush in front of the wall", 1.0),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        hole_dia=ph(6.5, "FRONT", None, 0.3),
        bush_dia=ph(11.5, "FRONT", "threaded bush", 0.5),
        nut_h=ph(2.5, "FRONT_HIGH", None, 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=hexagon(16.0, 30), h=2.5),
            dict(cyl=[11.5, 4.0]),
            dict(cyl=[6.5, 0.1], at=[0, 0, 3.95], colour="#030303"),
        ],
        base="front wall",
        c="photo",
        src="FRONT+S_JACK",
        tol=0.6,
    ),
    material="black plastic",
    colour="#121213",
    finish="satin black",
    refs=[
        ("FRONT", "straight on"),
        ("S_JACK", "the socket on its own with its nut"),
        ("S_JACK_B", "second view"),
        ("ANGLE_R", "from the right"),
    ],
    build=["Pull up the hexagon nut and stand the threaded bush in it.", "Bore it 6.5 mm wide."],
    maker_part="E0197931",
)
P.part(
    "plate_screw",
    "Screw of the top plate",
    "screw",
    dict(dia=ph(5.8, "TOP+NEAR_MIX", "head", 0.3), h=est(0.1, "lies in the countersink, a little below the face", 0.2)),
    look=dict(type="screw"),
    dims=dict(countersink_dia=ph(7.0, "TOP+NEAR_MIX", "rim of the countersink", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[7.0, 0.04], colour="#0a0a0b"),
            dict(cyl=[5.8, 0.1]),
            dict(xy=circle(1.35, 6), h=0.12, colour="#040404"),
        ],
        base="face of the plate",
        c="photo",
        src="NEAR_MIX",
        tol=0.3,
    ),
    material="steel",
    colour="#1c1c1f",
    finish="black zinc",
    detail=["Star recess (Torx)."],
    refs=[("NEAR_MIX", "close up beside SPLIT"), ("TOP", "all eight"), ("FRONT_HIGH", "front row")],
    build=["Sink a cone into the plate and set the screw head into it.", "Cut the star recess."],
    standard="screw_countersunk_torx_iso14581",
)
P.part(
    "bottom_screw",
    "Screw in the underside",
    "screw",
    dict(dia=ph(5.4, "BOTTOM", "head", 0.5), h=est(1.0, "as on the TRM-402 of the same maker, seen from the rear there", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1d",
    finish="black zinc",
    refs=[("BOTTOM", "five of them"), ("REAR", "under the case")],
    build=["Flat pan head with a cross recess."],
    standard="screw_pan_phillips_iso7045",
)
P.part(
    "ground_post",
    "Ground terminal",
    "terminal",
    dict(
        dia=ph(8.0, "REAR", "knurled head", 0.4),
        protrude=ph(8.0, "REAR_HIGH", "end behind the wall", 0.8),
        h=ph(8.0, "REAR_HIGH", "end behind the wall", 0.8),
    ),
    look=dict(type="terminal", style="ground"),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[3.0, 4.0]), dict(xy=teeth(4.0, 3.75, 40), h=4.6, at=[0, 0, 3.4])],
        base="rear wall",
        c="photo",
        src="REAR_HIGH",
        tol=0.6,
    ),
    material="brass",
    colour="#c39a3e",
    finish="bright brass, fine straight knurl",
    refs=[("REAR", "straight on"), ("REAR_HIGH", "from above"), ("M_REAR_HIGH", "from above, maker photo")],
    build=["Turn the head and give it its fine teeth.", "The thread stands on the wall."],
    unknown=["number of teeth"],
)
P.part(
    "trimmer",
    "PH SENS trimmer",
    "knob",
    dict(
        dia=ph(6.6, "REAR", None, 0.4),
        protrude=est(0.3, "shaft end about level with the wall", 0.5),
        h=est(0.3, "shaft end about level with the wall", 0.5),
    ),
    look=dict(type="knob", style="trimmer slotted", cap_color="#141416"),
    dims=dict(slot_w=ph(0.9, "REAR", None, 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[6.6, 0.3]), dict(box=[5.6, 0.9, 0.3], at=[0, 0, 0.1], colour="#030303")],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="black plastic",
    colour="#141416",
    finish="satin",
    motion=dict(kind="rotate", axis="y", range_deg=drw(300, "D_REAR", "ten steps of 30 degrees between the printed marks", 10)),
    refs=[("REAR", "straight on with its marks"), ("S_INPUT", "the trimmers on their board"), ("D_REAR", "place and marks")],
    build=["A short round shaft end with a screwdriver slot."],
)
P.part(
    "line_switch",
    "Phono / line push switch",
    "button",
    dict(
        w=ph(9.0, "REAR", None, 0.3),
        hgt=ph(5.9, "REAR", None, 0.3),
        protrude=ph(1.5, "REAR_HIGH", "cap in front of the wall", 0.8),
        h=ph(1.5, "REAR_HIGH", "cap in front of the wall", 0.8),
    ),
    look=dict(type="switch", style="push"),
    dims=dict(hole_w=ph(10.0, "REAR", None, 0.3), hole_h=ph(7.0, "REAR", None, 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[10.0, 7.0, 0.05], colour="#040404"), dict(box=[9.0, 5.9, 1.5], r=0.5, bevel=0.3)],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="plastic",
    colour="#1c1c1e",
    finish="satin black",
    motion=dict(kind="press", axis="y", travel_mm=est(1.5, "usual stroke of a locking push switch", 0.8)),
    refs=[("REAR", "straight on"), ("S_INPUT", "white posts on the board"), ("S_SWITCH", "the switch on its own")],
    build=["Rounded rectangular cap in a slightly larger hole."],
)
P.part(
    "rocker",
    "Mains switch",
    "switch",
    dict(
        w=ph(21.0, "REAR", "frame", 0.4),
        hgt=ph(14.7, "REAR", "frame", 0.4),
        protrude=ph(3.0, "REAR_HIGH", "high end of the rocker", 0.8),
        h=ph(3.0, "REAR_HIGH", "high end of the rocker", 0.8),
    ),
    look=dict(type="switch", style="rocker"),
    dims=dict(rocker_w=ph(15.9, "REAR", None, 0.3), rocker_h=ph(10.2, "REAR", None, 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[21.0, 14.7, 1.6], r=0.8, bevel=0.4),
            dict(box=[15.9, 10.2, 3], at=[0, 0, 0.8], cut=True),
            dict(pts=[[-7.9, 0.4], [7.9, 0.4], [7.9, 1.0], [5.8, 2.2], [-7.9, 3.0]], d=9.8),
            dict(box=[3.2, 0.7, 0.1], at=[-4.6, 0, 2.75], colour=WHITE),
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    material="black plastic",
    colour="#1d1d1f",
    finish="fine grain, half matt; white I",
    motion=dict(kind="rock", axis="z", angle_deg=est(14, "usual rocker", 5)),
    refs=[("REAR", "straight on"), ("REAR_HIGH", "from above"), ("D_REAR", "place")],
    build=["Frame with the tilted rocker in it."],
    standard="rocker_13x19",
)
P.part(
    "inlet",
    "Mains inlet with fuse drawer",
    "socket",
    dict(
        w=ph(30.1, "REAR", "front frame", 0.4),
        hgt=ph(33.2, "REAR", "front frame", 0.4),
        protrude=ph(3.7, "REAR_HIGH", "frame in front of the wall", 0.8),
        h=ph(3.7, "REAR_HIGH", "frame in front of the wall", 0.8),
    ),
    look=dict(type="socket", style="iec"),
    dims=dict(
        mouth_w=ph(24.8, "REAR", None, 0.3),
        mouth_h=ph(16.2, "REAR", None, 0.3),
        drawer_w=ph(24.1, "REAR", None, 0.3),
        drawer_h=ph(9.3, "REAR", None, 0.3),
        depth=est(16, "usual depth of a C14 inlet", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.2], [0.8, 3.7]], w=30.1, d=33.2, r=3.0),
            dict(
                xy=[
                    [-12.4, -9.0],
                    [-7.9, -13.5],
                    [7.9, -13.5],
                    [12.4, -9.0],
                    [12.4, 1.3],
                    [11.0, 2.7],
                    [-11.0, 2.7],
                    [-12.4, 1.3],
                ],
                h=4,
                at=[0, 0, 1.0],
                cut=True,
            ),
            dict(
                xy=[
                    [-12.4, -9.0],
                    [-7.9, -13.5],
                    [7.9, -13.5],
                    [12.4, -9.0],
                    [12.4, 1.3],
                    [11.0, 2.7],
                    [-11.0, 2.7],
                    [-12.4, 1.3],
                ],
                h=0.1,
                at=[0, 0, 0.95],
                colour="#0a0a0b",
            ),
            dict(box=[24.1, 9.3, 0.15], at=[0, 9.0, 3.6], colour="#1f2022"),
            dict(box=[1.9, 5.0, 2.0], at=[-6.6, -3.4, 1.0], colour="#c9c7c2", metal=True),
            dict(box=[1.9, 5.0, 2.0], at=[6.6, -3.4, 1.0], colour="#c9c7c2", metal=True),
            dict(box=[1.9, 5.0, 2.0], at=[0.4, -7.9, 1.0], colour="#c9c7c2", metal=True),
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    material="black plastic, nickel blades",
    colour="#1a1b1d",
    finish="fine grain, half matt",
    refs=[("REAR", "straight on"), ("S_INLET", "the inlet on its own"), ("REAR_HIGH", "from above")],
    build=[
        "Frame with rounded corners and a sloping edge.",
        "Sink the mouth 16 mm and stand three blades in it.",
        "Add the fuse drawer below with its raised fuse sign and lettering.",
    ],
    standard="iec_c14_snap_in",
    maker_part="E4001175",
)
P.part(
    "end_hole",
    "Threaded hole in the end wall",
    "other",
    dict(dia=ph(5.0, "ANGLE_L+ANGLE_R", "countersink", 0.6), h=est(0.05, "a hole", 0.05)),
    look=dict(type="other"),
    dims=dict(hole_dia=ph(3.0, "ANGLE_L+ANGLE_R", None, 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[5.0, 0.03], colour="#0a0a0b"), dict(cyl=[3.0, 0.05], colour="#000000")],
        base="end wall",
        c="photo",
        src="ANGLE_L",
        tol=0.6,
    ),
    material="hole in the steel sheet",
    colour="#0a0a0b",
    finish="painted",
    refs=[("ANGLE_L", "left end"), ("ANGLE_R", "right end")],
    build=["Cut a countersunk hole into the end wall."],
)
P.part(
    "label_code",
    "White sticker with the bar code",
    "label",
    dict(w=ph(70.9, "BOTTOM", None, 0.6), d=ph(20.3, "BOTTOM", None, 0.6), h=est(0.1, "paper sticker", 0.05)),
    look=dict(type="label"),
    material="paper",
    colour="#eceae6",
    finish="matt white with black print",
    refs=[("BOTTOM", "place and size"), ("PAGE", "product page of the maker")],
    build=["Flat sticker; leave the code and the number blank."],
)
P.part(
    "label_type",
    "Black type sticker",
    "label",
    dict(w=ph(63.8, "BOTTOM", None, 0.6), d=ph(44.6, "BOTTOM", None, 0.6), h=est(0.1, "foil sticker", 0.05)),
    look=dict(type="label"),
    material="plastic foil",
    colour="#101011",
    finish="satin black with white print",
    refs=[("BOTTOM", "place and size"), ("PAGE", "product page of the maker")],
    build=["Flat sticker; leave company data and signs blank."],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------
P.place("case", "body", w / 2, d / 2, 0)
P.place("top_cover", "cover", w / 2, d / 2, h - plate, parent="body")
for n, (x, y) in dict(
    rear_left=(18.0, 34.4), rear_right=(172.0, 34.4), front_left=(18.0, 203.0), front_right=(172.0, 203.0)
).items():
    P.place("foot", f"foot_{n}", ph(x, "BOTTOM", None, 0.6), ph(y, "BOTTOM", None, 0.6), 0, parent="body")

DOTS = lambda r, dia: dict(dots=11, centre_mark=False, r_mm=r, dot_mm=dia)
CH = (35, 155)
for id, x, y, name, label in (
    ("bass", 35, 46, "Isolator BASS", "BASS"),
    ("mid", 95, 46, "Isolator MID", "MID"),
    ("high", 155, 46, "Isolator HIGH", "HIGH"),
):
    P.put("knob_large", f"isolator.{id}", xy(x, y), "isolator", name, label=label, scale=DOTS(19.5, 2.5))
for i, x in enumerate(CH, 1):
    P.put(
        "knob_small", f"channel_{i}.high", xy(x, 117), f"channel_{i}", f"HIGH, channel {i}", label="HIGH", scale=DOTS(13.0, 1.25)
    )
    P.put("knob_small", f"channel_{i}.low", xy(x, 152), f"channel_{i}", f"LOW, channel {i}", label="LOW", scale=DOTS(13.0, 1.25))
    P.put(
        "knob_medium",
        f"channel_{i}.level",
        xy(x, 207),
        f"channel_{i}",
        f"LEVEL, channel {i}",
        label="LEVEL",
        scale=DOTS(15.0, 1.5),
    )
P.put("knob_small", "mic.level", xy(95, 88), "microphone", "Microphone LEVEL", label="LEVEL", scale=DOTS(13.0, 1.25))
P.put("knob_medium", "master.level", xy(95, 125), "master", "MASTER level", label="MASTER", scale=DOTS(15.0, 1.5))
P.put("knob_small", "master.booth", xy(95, 161), "master", "BOOTH level", label="BOOTH", scale=DOTS(13.0, 1.25))
P.put("knob_small", "cue.mix", xy(77.5, 196), "cue", "CUE / PGM MIX", label="MIX", scale=DOTS(13.0, 1.25))
P.put("knob_small", "cue.level", xy(112.5, 196), "cue", "Headphone LEVEL", label="LEVEL", scale=DOTS(13.0, 1.25))
LEDX = (27.5, 162.5)
for i, x in enumerate(LEDX, 1):
    P.put("led_yellow", f"channel_{i}.phono_led", xy(x, 88), f"channel_{i}", f"Input light, channel {i}")
    P.put("cap_small", f"channel_{i}.input", xy(x, 97), f"channel_{i}", f"Input switch, channel {i}")
    P.put("led_green", f"channel_{i}.cue_led", xy(x, 169), f"channel_{i}", f"CUE light, channel {i}")
    P.put("cap_small", f"channel_{i}.cue", xy(x, 178), f"channel_{i}", f"CUE, channel {i}", label="CUE")
P.put("led_green", "mic.led", xy(116, 88), "microphone", "Microphone light")
P.put("cap_large", "mic.on", xy(116, 97), "microphone", "Microphone ON", label="ON")
P.put("led_green", "power_led", xy(95, 181), "master", "POWER light", label="POWER")
P.put("cap_large", "cue.split", xy(95, 211), "cue", "Headphone SPLIT", label="SPLIT")
METER = ["+18", "+12", "+9", "+6", "+3", "0", "-3", "-6", "-11", "-16", "-21", "-25"]
for side_, x in (("left", 74), ("right", 116)):
    for k, text in enumerate(METER):
        P.put(
            "led_red" if k < 2 else "led_yellow" if k < 5 else "led_green",
            f"meter_{side_}.{k + 1:02d}",
            xy(x, 108.5 + 5.5 * k),
            f"meter_{side_}",
            f"Meter {side_}, {text}",
            label=text,
        )
for n, (x, y) in enumerate(
    ((5.3, 5.3), (95, 5.3), (184.7, 5.3), (5.3, 117), (184.7, 117), (5.3, 229.7), (95, 229.7), (184.7, 229.7)), 1
):
    P.place("plate_screw", f"plate_screw_{n}", ph(x, "TOP", None, 0.4), ph(y, "TOP", None, 0.4), h, parent="cover", face="top")

P.put("xlr_female", "front.mic", fz(*MIC_AT), "front", "Microphone input", face="front", label="DJ MIC")
P.put("jack_63", "front.phones", fz(*JACK_AT), "front", "Headphones 6.3 mm", face="front", label="PHONES")


def side(part, id, x, z, face, src, tol=0.3):
    P.place(
        part,
        id,
        photo(x, src, None, tol),
        d if face == "front" else 0,
        photo(round(foot + z, 2), src, "above the desk", tol + 0.4),
        parent="body",
        face=face,
    )


for n, (x, z) in enumerate(((19.7, 30.3), (40.3, 10.2)), 1):
    side("wall_screw", f"front_mic_screw_{n}", x, z, "front", "FRONT")
for n, (x, z) in XLR_AT.items():
    out, s_ = n.split("_")
    P.put("xlr_male", f"rear.{n}_xlr", rz(x, z), "rear", f"{out.upper()} {s_.upper()}, XLR", face="rear", label=out.upper())
    side("wall_screw", f"rear_{n}_screw_1", x + 9.9, z + 9.9, "rear", "REAR")
    side("wall_screw", f"rear_{n}_screw_2", x - 9.9, z - 9.9, "rear", "REAR")
for x, id, label in (
    (17, "ch1_phono", "PH 1 / LINE 1"),
    (31, "ch1_line", "LINE 2"),
    (45, "rec", "REC"),
    (59, "booth", "BOOTH"),
    (128, "ch2_line", "LINE 4"),
    (142, "ch2_phono", "PH 2 / LINE 3"),
):
    P.put("rca_red", f"rear.{id}_r", rz(x, RED_Z), "rear", f"{label} R, RCA", face="rear", label=label)
    P.put("rca_white", f"rear.{id}_l", rz(x, WHITE_Z), "rear", f"{label} L, RCA", face="rear", label=label)
P.put("rca_red", "rear.master_r_rca", rz(59, 47), "rear", "MASTER R, RCA", face="rear", label="MASTER")
P.put("rca_white", "rear.master_l_rca", rz(45, 47), "rear", "MASTER L, RCA", face="rear", label="MASTER")
for n, (x, z) in enumerate(((24, 22.5), (52, 22.5), (135, 22.5), (52, 39.5)), 1):
    side("wall_screw", f"rear_rca_screw_{n}", x, z, "rear", "REAR")
for ch in (1, 2):
    P.put("ground_post", f"rear.ground_{ch}", rz(*POST_AT[ch - 1]), "rear", f"Ground, channel {ch}", face="rear")
    P.put("trimmer", f"rear.sens_{ch}", rz(*SENS_AT[ch - 1]), "rear", f"PH SENS, channel {ch}", face="rear", label="PH SENS")
    P.put(
        "line_switch",
        f"rear.phono_line_{ch}",
        rz(*LINE_AT[ch - 1]),
        "rear",
        f"PH / LINE, channel {ch}",
        face="rear",
        label="PH / LINE",
    )
P.put("rocker", "rear.power", rz(*ROCKER_AT), "rear", "Mains switch", face="rear")
P.put("inlet", "rear.ac_in", rz(*INLET_AT), "rear", "Mains inlet", face="rear")
for n, (x, y) in enumerate(((71.4, 198.3), (123.1, 197.9), (123.0, 118.8), (71.2, 68.9), (147.0, 39.3)), 1):
    P.place(
        "bottom_screw",
        f"bottom_screw_{n}",
        ph(x, "BOTTOM", None, 0.6),
        ph(y, "BOTTOM", None, 0.6),
        foot,
        parent="body",
        face="bottom",
    )
for n, face, x in ((1, "left", 0), (2, "left", 0), (1, "right", w), (2, "right", w)):
    y = 22.4 if n == 1 else 212.4
    P.place(
        "end_hole",
        f"end_hole_{face}_{n}",
        x,
        ph(y, "ANGLE_L+ANGLE_R", None, 0.6),
        ph(round(h - 41.3, 2), "ANGLE_L+ANGLE_R", None, 0.6),
        parent="body",
        face=face,
    )
P.place(
    "label_code", "label_code", ph(99.3, "BOTTOM", None, 0.6), ph(54.4, "BOTTOM", None, 0.6), foot, parent="body", face="bottom"
)
P.place(
    "label_type", "label_type", ph(96.8, "BOTTOM", None, 0.6), ph(22.4, "BOTTOM", None, 0.6), foot, parent="body", face="bottom"
)

# ---- 5. printing -----------------------------------------------------------------------------------------------------------------
INK = "#e9eaec"
DX, DY = -0.10, 0.02  # the printed group of the drawing sits 0.10 right and 0.02 behind the whole-millimetre grid of its knobs


def words(face, src, rows):
    """rows of (text, x0, x1, low, high): on the top y from the rear edge, on front and rear z above the bottom of the case"""
    for text, x0, x1, a, b in rows:
        rect = [x0 + DX, a + DY, x1 + DX, b + DY] if face == "top" else [x0, foot + a, x1, foot + b]
        P.text(text, [round(v, 2) for v in rect], src, face=face, color=INK)


def lines(face, src, width, *runs):
    for run in runs:
        pts = [[round(x + DX, 2), round(y + DY, 2)] if face == "top" else [x, round(foot + y, 2)] for x, y in run]
        a, b = [p[0] for p in pts], [p[1] for p in pts]
        P.print("printed_line", [min(a), min(b), max(a), max(b)], src, face=face, points=pts, line_mm=width, color=INK)


def ring(x, y, r, dia, face="top", src="D_TOP", count=11, step=30, start=-150):
    pts = [
        [round(x + r * math.sin(math.radians(start + step * k)), 2), round(y - r * math.cos(math.radians(start + step * k)), 2)]
        for k in range(count)
    ]
    P.print("printed_dots", [x - r, y - r, x + r, y + r], src, face=face, points=pts, dot_mm=dia, color=INK)


for x in (35, 95, 155):
    ring(x, 46, 19.5, 2.5)
for x in CH:
    ring(x, 117, 13.0, 1.25)
    ring(x, 152, 13.0, 1.25)
    ring(x, 207, 15.0, 1.5)
for x, y, r, dia in ((95, 88, 13, 1.25), (95, 125, 15, 1.5), (95, 161, 13, 1.25), (77.5, 196, 13, 1.25), (112.5, 196, 13, 1.25)):
    ring(x, y, r, dia)
words(
    "top",
    "D_TOP",
    [
        ("TRM-202", 15.10, 50.76, 7.47, 12.90),
        ("MK3", 51.85, 60.16, 10.22, 12.90),
        ("TABLE TOP ROTARY MIXER", 29.22, 60.05, 13.98, 15.60),
        ("0dB", 32.95, 37.65, 20.60, 22.40),
        ("0dB", 92.46, 97.16, 20.60, 22.40),
        ("0dB", 152.20, 156.90, 20.60, 22.40),
        ("300Hz", 61.36, 68.89, 24.18, 25.99),
        ("4000Hz", 120.23, 129.31, 24.18, 25.99),
        ("-∞", 20.01, 26.0, 62.11, 63.61),
        ("-∞", 80.01, 86.0, 62.11, 63.61),
        ("-∞", 140.01, 146.0, 62.11, 63.61),
        ("+9 dB", 47.87, 55.54, 61.76, 63.66),
        ("+9 dB", 107.81, 115.47, 61.76, 63.66),
        ("+9 dB", 167.74, 175.41, 61.76, 63.66),
        ("BASS", 30.34, 39.87, 65.22, 67.72),
        ("MID", 91.92, 98.29, 65.22, 67.72),
        ("HIGH", 150.85, 159.35, 65.22, 67.72),
        ("PH 1 / LINE 1", 30.78, 52.11, 84.82, 87.43),
        ("PH 2 / LINE 3", 135.20, 159.47, 84.65, 87.25),
        ("LINE 2", 30.79, 37.57, 89.72, 91.25),
        ("LINE 4", 135.97, 142.87, 89.54, 91.07),
        ("CH 1", 48.62, 55.85, 97.11, 99.93),
        ("CH 2", 133.47, 142.47, 96.96, 99.79),
        ("MIC", 71.88, 77.80, 86.80, 89.15),
        ("ON", 118.92, 123.65, 86.78, 89.17),
        ("0", 85.71, 87.10, 98.51, 99.94),
        ("10", 103.10, 105.00, 98.51, 99.94),
        ("LEVEL", 90.40, 99.80, 101.47, 103.47),
        ("MASTER", 86.63, 103.58, 140.98, 143.72),
        ("0", 84.39, 86.10, 137.35, 139.10),
        ("10", 104.10, 106.44, 137.35, 139.10),
        ("BOOTH", 89.98, 100.23, 174.48, 176.48),
        ("0", 85.71, 87.10, 171.51, 172.94),
        ("10", 103.10, 105.00, 171.51, 172.94),
        ("dB", 72.87, 75.45, 172.86, 174.29),
        ("dB", 114.87, 117.45, 172.86, 174.29),
        ("POWER", 90.81, 99.39, 184.73, 186.23),
        ("SPLIT", 92.03, 98.18, 201.73, 203.23),
        ("CUE", 91.33, 98.88, 218.85, 221.60),
        ("CUE", 65.49, 69.60, 206.5, 207.98),
        ("PGM", 85.63, 90.15, 206.5, 207.98),
        ("0", 103.21, 104.60, 206.5, 207.98),
        ("10", 120.60, 122.50, 206.5, 207.98),
        ("MIX", 75.01, 80.20, 209.97, 211.97),
        ("LEVEL", 107.90, 117.30, 209.97, 211.97),
        ("HIGH", 15.10, 22.11, 127.23, 129.23),
        ("HIGH", 168.09, 175.10, 127.23, 129.23),
        ("LOW", 15.10, 21.89, 162.23, 164.23),
        ("LOW", 168.31, 175.10, 162.23, 164.23),
        ("LEVEL", 15.10, 24.50, 223.98, 225.98),
        ("LEVEL", 166.35, 175.75, 223.98, 225.98),
        ("CUE", 32.93, 37.27, 172.58, 174.08),
        ("CUE", 152.93, 157.28, 172.58, 174.08),
    ],
)
for x in CH:
    for y in (127.5, 162.48):
        words("top", "D_TOP", [("-10", x - 10.44, x - 7.90, y, y + 1.48), ("10", x + 8.10, x + 10.10, y, y + 1.48)])
    words("top", "D_TOP", [("0", x - 10.61, x - 8.90, 219.35, 221.10), ("10", x + 9.10, x + 11.44, 219.35, 221.10)])
for k, text in enumerate(METER):
    y = 108.5 + 5.5 * k
    long = 3.2 if len(text) == 3 else 2.1 if len(text) == 2 else 1.2
    words(
        "top",
        "D_TOP",
        [(text, round(70.8 - long, 2), 70.8, y - 0.72, y + 0.70), (text, 119.7, round(119.7 + long, 2), y - 0.72, y + 0.70)],
    )
P.print("printed_frame", [30.27 + DX, 89.31 + DY, 38.09 + DX, 91.66 + DY], "D_TOP", line_mm=0.08, corner_r=0.0, color=INK)
P.print("printed_frame", [135.27 + DX, 89.06 + DY, 143.57 + DX, 91.56 + DY], "D_TOP", line_mm=0.08, corner_r=0.0, color=INK)
BASS_CURVE = [
    (38.14, 21.54),
    (51.15, 21.51),
    (52.57, 21.6),
    (53.87, 21.86),
    (55.04, 22.29),
    (56.1, 22.87),
    (57.05, 23.61),
    (57.91, 24.5),
    (58.68, 25.53),
    (59.38, 26.71),
    (60.01, 28.03),
    (60.57, 29.49),
    (61.09, 31.07),
    (65.03, 45.3),
    (68.67, 58.48),
]
MID_LEFT = [(round(130.07 - x, 2), y) for x, y in BASS_CURVE]
lines(
    "top",
    "D_TOP",
    0.39,
    BASS_CURVE,
    MID_LEFT,
    [(round(x + 59.57, 2), y) for x, y in BASS_CURVE],
    [(round(x + 59.57, 2), y) for x, y in MID_LEFT],
)
FRAME = [
    (58.1, 94.82),
    (49.36, 94.82),
    (48.57, 94.92),
    (47.86, 95.22),
    (47.24, 95.7),
    (46.77, 96.31),
    (46.47, 97.02),
    (46.36, 97.82),
    (46.36, 99.23),
    (46.47, 100.02),
    (46.77, 100.74),
    (47.24, 101.35),
    (47.86, 101.83),
    (48.57, 102.12),
    (49.36, 102.23),
    (58.1, 102.23),
]
lines("top", "D_TOP", 0.35, [*FRAME, (58.1, 94.82)], [(round(190.2 - x, 2), y) for x, y in [*FRAME, (58.1, 94.82)]])
lines("top", "D_TOP", 0.35, [(58.1, 103.98), (58.1, 178.48)], [(132.1, 103.98), (132.1, 178.48)])
lines("top", "D_TOP", 0.35, [(27.6, 89.9), (27.6, 93.6)], [(116.1, 89.9), (116.1, 93.2)], [(162.6, 89.9), (162.6, 93.6)])
CUE_LOW, CUE_UP = [(33.45, 177.98), (34.74, 177.96), (34.91, 177.87), (35.03, 177.73), (35.1, 177.54), (35.1, 174.73)], [
    (31.45, 168.98),
    (34.67, 168.98),
    (34.96, 169.12),
    (35.1, 169.41),
    (35.1, 171.98),
]
LEVEL_LINE = [(25.2, 224.98), (34.6, 224.98), (34.8, 224.94), (35.0, 224.78), (35.1, 224.54), (35.1, 221.23)]
lines(
    "top",
    "D_TOP",
    0.2,
    CUE_LOW,
    CUE_UP,
    LEVEL_LINE,
    *[[(round(190.2 - x, 2), y) for x, y in run] for run in (CUE_LOW, CUE_UP, LEVEL_LINE)],
    [(95.1, 203.98), (95.1, 206.48)],
)
P.brand([129.4, 7.5, 175.1, 15.0], "D_TOP", "maker logo with its capsule and sign")

words(
    "front",
    "D_FRONT",
    [
        ("TRM-202", 12.50, 50.0, 64.09, 69.52),
        ("MK3", 51.5, 60.28, 64.09, 66.8),
        ("TABLE TOP ROTARY MIXER", 29.67, 60.50, 61.65, 63.27),
        ("DJ MIC", 25.25, 34.75, 41.51, 43.51),
        ("PHONES", 154.07, 165.93, 31.51, 33.51),
    ],
)
P.brand([129.5, foot + 61.8, 177.5, foot + 69.3], "D_FRONT", "maker logo with its capsule and sign", face="front")

words(
    "rear",
    "D_REAR",
    [
        ("PH 1 / LINE 1", 11.45, 23.00, 5.27, 7.07),
        ("LINE 2", 27.26, 33.52, 5.27, 7.07),
        ("REC", 42.24, 47.76, 5.10, 7.10),
        ("BOOTH", 108.28, 118.03, 5.10, 7.10),
        ("LINE 4", 124.65, 131.02, 5.27, 7.07),
        ("PH 2 / LINE 3", 135.26, 148.41, 5.27, 7.07),
        ("R", 8.5, 10.3, 28.4, 30.4),
        ("L", 8.7, 10.1, 14.4, 16.4),
        ("R", 65.6, 67.4, 28.4, 30.4),
        ("L", 65.8, 67.2, 14.4, 16.4),
        ("R", 148.5, 150.3, 28.4, 30.4),
        ("L", 148.7, 150.1, 14.4, 16.4),
        ("R", 58.49, 60.29, 53.91, 55.91),
        ("L", 44.26, 45.68, 53.91, 55.91),
        ("R", 104.80, 106.60, 60.18, 62.18),
        ("L", 79.99, 81.41, 60.18, 62.18),
        ("MASTER", 105.67, 118.03, 64.01, 66.01),
        ("PH SENS", 12.24, 21.76, 54.77, 56.27),
        ("PH SENS", 137.24, 146.76, 54.77, 56.27),
        ("PH / LINE", 26.15, 35.52, 51.85, 53.65),
        ("PH / LINE", 123.15, 132.52, 51.85, 53.65),
        ("T2A/250V • 100-240V, 50/60Hz AC~", 152.4, 184.6, 42.23, 43.65),
        ("TRM-202", 161.90, 182.50, 65.73, 68.87),
        ("MK3", 154.44, 160.87, 65.73, 67.8),
        ("TABLE TOP ROTARY MIXER", 154.37, 174.83, 63.82, 64.89),
    ],
)
for x in (17, 142):
    words("rear", "D_REAR", [("MIN", x - 6.8, x - 3.0, 51.88, 53.39), ("MAX", x + 2.8, x + 7.2, 51.88, 53.39)])
    for k in range(11):
        a = math.radians(30 + 30 * k)
        lines(
            "rear",
            "D_REAR",
            0.3,
            [(x + 3.77 * math.sin(a), 47.03 + 3.77 * math.cos(a)), (x + 4.77 * math.sin(a), 47.03 + 4.77 * math.cos(a))],
        )
for x in (31, 128):
    P.print(
        "printed_frame",
        [x - 3.2, foot + 59.8, x + 3.2, foot + 66.2],
        "D_REAR",
        face="rear",
        line_mm=0.25,
        corner_r=3.2,
        color=INK,
    )
    lines(
        "rear",
        "D_REAR",
        0.25,
        [(x, 63.67), (x, 65.46)],
        [(x - 2.48, 63.67), (x + 2.48, 63.67)],
        [(x - 1.91, 62.42), (x + 1.91, 62.42)],
        [(x - 1.12, 61.1), (x + 1.12, 61.1)],
    )
P.print("printed_frame", [7.54, foot + 3.25, 37.49, foot + 72.02], "D_REAR", face="rear", line_mm=0.27, corner_r=3.2, color=INK)
P.print("printed_frame", [37.99, foot + 3.25, 119.99, foot + 72.02], "D_REAR", face="rear", line_mm=0.27, corner_r=0, color=INK)
P.print(
    "printed_frame", [120.61, foot + 3.25, 151.15, foot + 72.02], "D_REAR", face="rear", line_mm=0.27, corner_r=3.2, color=INK
)
P.print("printed_box", [7.54, foot + 68.02, 37.49, foot + 72.02], "D_REAR", face="rear", color=INK)
P.print("printed_box", [37.99, foot + 68.02, 119.99, foot + 72.02], "D_REAR", face="rear", color=INK)
P.print("printed_box", [120.61, foot + 68.02, 151.15, foot + 72.02], "D_REAR", face="rear", color=INK)
for text, x0, x1 in (("CH 1", 20.0, 25.0), ("OUTPUT", 73.2, 84.8), ("CH 2", 132.6, 139.2)):
    P.text(text, [x0, round(foot + 69.0, 2), x1, round(foot + 71.0, 2)], "D_REAR", face="rear", color="#141517")
lines(
    "rear",
    "D_REAR",
    0.35,
    [(66.55, 33.71), (118.95, 33.71)],
    [(30.91, 41.68), (30.91, 39.0), (17.15, 39.0), (17.12, 36.14)],
    [(128.0, 42.12), (128.0, 39.26), (141.79, 39.26), (141.79, 36.58)],
)
lines(
    "rear",
    "D_REAR",
    0.27,
    [
        (38.03, 37.97),
        (47.04, 37.97),
        (48.36, 37.79),
        (49.54, 37.3),
        (50.56, 36.52),
        (51.35, 35.49),
        (51.86, 34.3),
        (52.04, 32.97),
        (52.04, 3.25),
    ],
)
P.print("printed_frame", [39.4, foot + 63.1, 75.5, foot + 66.2], "D_REAR", face="rear", line_mm=0.25, corner_r=0, color=INK)
P.brand([153.5, foot + 69.6, 182.7, foot + 75.0], "D_REAR", "maker logo with its capsule and sign", face="rear")

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------------
P.check("width of the top plate on the photo from above", 189.84, 190, "SPEC", 0.5)
P.check("depth of the case, rear wall to front wall, photos from the front and the rear", 235.1, 235, "MAN_OLD", 0.5)
P.gaps = [
    "First version: overlays, cameras and pictures are still being added.",
]
P.brief = dict(
    summary="Small black steel table-top rotary mixer with 14 glossy fluted knobs with aluminium discs, two rows of 12 LEDs, white printing and a full rear panel.",
    start_from="Omnitronic TRM-402 and TRM-422 share the knobs, caps, sockets and the case shape.",
    new_shapes=[
        "fluted knob with skirt and sunk aluminium disc in three sizes",
        "XLR and RCA field on the rear wall",
        "ground terminal",
    ],
)
P.play = [
    "PH / LINE push caps choose the input of a channel.",
    "BASS, MID and HIGH isolator knobs cut or lift a band of the whole mix.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
