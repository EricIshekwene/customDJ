"""Omnitronic TRM-402 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Places come from the printed rings, letters, sockets and openings of the 3,000 px Thomann photos and of the maker's photo of the bare
front plate, solved together as one set of cameras; heights from two or more of those photos at once. The case width of 330 mm is the
maker's number and sets the scale. x runs from the left edge as seen from the front, also for the rear wall."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "omnitronic-trm-402"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
MAKER = "https://steinigke.de/en/mpn10355930-omnitronic-trm-402-4-channel-rotary-mixer.html"
SHOP = "https://www.thomann.de/be/omnitronic_trm_402.htm"
TEST = "https://www.bonedo.de/artikel/omnitronic-trm-402-rotary-mixer-test/"
P.source("SPEC", url=MAKER, title="Maker's product page: size, weight, sockets, spare parts", kind="page")
P.source(
    "SHEET",
    "mpn10355930-omnitronic-trm-402-4-kanal-rotary-mixer.pdf",
    page=2,
    title="Maker's data sheet p.2: size, weight, colour, sockets",
)
P.source("SHOP", url=SHOP, title="Thomann product page: size and weight", kind="page")
P.source("TEST", url=TEST, title="bonedo review 2018: own measurements and weight", kind="page")
for key, number, title in (
    ("TOP", "83", "straight from above"),
    ("FRONT", "98", "straight front"),
    ("REAR", "93", "straight rear"),
    ("BOTTOM", "88", "from below"),
    ("ANGLE_R", "48", "from the front right, right end"),
    ("ANGLE_L", "53", "from the front left, left end"),
    ("FRONT_HIGH", "63", "front from above"),
    ("REAR_HIGH", "68", "rear from above"),
    ("NEAR_CH", "58", "close-up, channels 1 and 2"),
    ("NEAR_MID", "73", "close-up, middle section, lights on"),
    ("NEAR_ISO", "78", "close-up, isolator and channels 3 and 4"),
):
    P.source(key, f"thomann_151886{number}.jpg", title=f"Thomann studio photo, {title}", tag="photo", tol=0.15)
for key, name, title in (
    ("B_FRONT", "bonedo_01_Omnitronic_TRM-402.jpg", "whole unit from the front"),
    ("B_TOP", "googleapis_02_Omnitronic_TRM-402-1024x614.jpg", "from above"),
    ("B_KNOBS", "bonedo_03_Omnitronic_TRM-402-1024x576.jpg", "isolator knobs from above"),
    ("B_MASTER", "googleapis_07_Omnitronic_TRM-402--1024x614.jpg", "master section and meters"),
    ("B_CORNER", "bonedo_02_Omnitronic_TRM-402--1024x614.jpg", "headphone sockets on the top"),
    ("B_FRONT_R", "bonedo_09_Omnitronic_TRM-402--1024x614.jpg", "headphone sockets on the front"),
    ("B_MIC", "bonedo_09_Omnitronic_TRM-402-1024x576.jpg", "microphone socket on the top"),
    ("B_FRONT_L", "bonedo_10_Omnitronic_TRM-402--1024x614.jpg", "microphone socket on the front"),
    ("B_REAR", "googleapis_15_Omnitronic_TRM-402-1024x614.jpg", "rear"),
    ("B_LOW", "googleapis_011_Omnitronic_TRM-402--1024x614.jpg", "left end, front and feet from a low angle"),
):
    P.source(key, name, title=f"bonedo review photo, {title}", tag="photo", tol=0.3)
for key, name, title in (
    ("M_LEFT", "zip_10355930g.jpg", "from the rear left, left end"),
    ("M_REAR", "zip_10355930d.jpg", "straight rear (earlier version)"),
    ("M_TOP", "zip_10355930c.jpg", "straight from above (earlier version)"),
    ("M_NEAR", "zip_10355930f.jpg", "close-up from the front right (earlier version)"),
    ("M_WOOD", "zip_10355930i.jpg", "close-up with the wooden end panels of the accessory kit"),
):
    P.source(key, name, title=f"Maker photo, {title}", tag="photo", tol=0.2)
for key, name, title in (
    ("S_PLATE", "e6509670a.jpg", "Maker's spare E6509670: the bare front plate with its printing and openings"),
    ("S_KNOB_L", "e6509489a.jpg", "Maker's spare E6509489: large knob, 33.5 mm"),
    ("S_KNOB_M", "e6509078a.jpg", "Maker's spare E6509078: medium knob, 26.5 mm"),
    ("S_KNOB_S", "e6509488a.jpg", "Maker's spare E6509488: small knob, 22.5 mm"),
    ("S_CAP", "e6519788a.jpg", "Maker's spare E6519788: cap of the small push switches"),
    ("S_SWITCH", "e0054062a.jpg", "Maker's spare E0054062: phono / line push switch"),
    ("S_INLET", "e4001175a.jpg", "Maker's spare E4001175: mains inlet with fuse drawer"),
    (
        "S_INPUT",
        "e6510222a.jpg",
        "Maker's spare E6510222: input board with the RCA blocks, XLR sockets, trimmers and push switches",
    ),
    ("S_ISO", "e6510223a.jpg", "Maker's spare E6510223: isolator boards"),
    ("S_CHANNEL", "e6510224a.jpg", "Maker's spare E6510224: channel board with LEDs, pots and push switches"),
    ("S_MASTER", "e6510226a.jpg", "Maker's spare E6510226: master board with the meter LEDs, pots and push switches"),
    ("S_MIC", "e6510227a.jpg", "Maker's spare E6510227: XLR microphone socket on its board"),
    ("S_PHONES", "e6510228a.jpg", "Maker's spare E6510228: headphone board with the 6.3 mm and 3.5 mm sockets"),
):
    P.source(key, name, title=title, tag="photo", tol=0.3)

P.source(
    "ART",
    "10355930-Anleitung-117411-1.0000-omnitronic-trm-402-4-kanal-rotary-mixer-de_en.p.pdf",
    page=5,
    title="Maker's manual p.5: top, front and rear drawn straight on with all their printing",
    tag="drw",
    tol=0.2,
)
P.source(
    "D422",
    "10355931-Anleitung-138197-1.0000-omnitronic-trm-422-4-kanal-rotary-mixer-Masse--.pdf",
    page=1,
    title="Maker's dimension drawing of the sister TRM-422: same knobs, feet, sheet metal, sockets and screws",
    tag="drw",
    tol=0.2,
)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W = pub(330, "SPEC", "case width; six photos give 329.4 to 330.3")
D = photo(
    235, "BOTTOM+TOP+FRONT_HIGH+REAR_HIGH", "front wall to rear wall, without sockets: 235.0 from below, 234.9 from above", 0.3
)
FOOT = photo(6.0, "FRONT+REAR+BOTTOM", "case bottom to desk", 0.2)
H = photo(88.0, "FRONT+REAR+D422", "feet 6.0 + case 80.0 + top plate 2.0; photos give 88.1 to 88.4, the sister drawing 88.0", 0.3)
PLATE = photo(2.0, "FRONT+REAR+TOP", "edge of the steel plate: 1.85 to 2.0", 0.15)
w, d, h, foot, plate = float(W), float(D), float(H), float(FOOT), float(PLATE)
P.identity = dict(
    brand="Omnitronic",
    model="TRM-402",
    maker="Steinigke Showtechnic GmbH",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=tp(2018, "TEST", "review photos and text of May 2018"),
    status="current",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(2.5, "TOP", "corners of the top plate", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=pub(247, "SPEC", "with the sockets"),
        height_mm=pub(107, "SPEC", "with feet and knobs"),
        weight_kg=pub(4.05, "SPEC"),
    ),
    measured=dict(
        case_height_mm=photo(82.0, "FRONT+REAR+D422", "case bottom to the face of the top plate; photos 81.8 to 82.3", 0.2),
        depth_with_sockets_mm=photo(
            241.9, "REAR_HIGH+REAR", "front wall to the end of the ground terminals; the inlet and the sockets are shorter", 0.4
        ),
        height_with_knobs_mm=photo(104.5, "FRONT+REAR", "desk to the top of the large knobs", 0.4),
    ),
    feet=dict(count=4, dia_mm=20.6, centres_mm=[[25, 35.9], [305, 35.9], [25, 202.8], [305, 202.8]]),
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
        src="S_PLATE",
    ),
]
P.specs = dict(
    power="100-240 V AC, 50/60 Hz, 7.2 W",
    weight_kg=4.05,
    isolator="3 bands, 300 Hz and 4000 Hz, 18 dB/oct, off to +9 dB",
    output_max="+22 dBu",
)
P.io = [
    dict(panel="top", what="XLR microphone input", count=1),
    dict(panel="top", what="headphones 6.3 mm and 3.5 mm", count=2),
    dict(panel="front", what="XLR microphone input", count=1),
    dict(panel="front", what="headphones 6.3 mm and 3.5 mm", count=2),
    dict(panel="rear", what="RCA stereo inputs: 4 line, 4 phono / line", count=8),
    dict(panel="rear", what="RCA stereo outputs: master, booth, record", count=3),
    dict(panel="rear", what="XLR outputs: master L/R, booth L/R", count=4),
    dict(panel="rear", what="ground terminals", count=4),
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


def tube(r_in, r_out, z0, z1, soft=0.3):
    """a turned ring with a hole, its front edges broken by `soft`"""
    return [[r_in, z0], [r_out, z0], [r_out, z1 - soft], [r_out - soft, z1], [r_in + soft, z1], [r_in, z1 - soft], [r_in, z0]]


ph = lambda v, src, how=None, tol=0.15: photo(v, src, how, tol)
TOPSRC, FRONTSRC, REARSRC = "TOP+S_PLATE+NEAR_MID", "FRONT+FRONT_HIGH+ANGLE_L", "REAR+REAR_HIGH"
xy = lambda x, y, tol=0.15: (photo(x, TOPSRC, None, tol), photo(y, TOPSRC, None, tol))
fz = lambda x, z, tol=0.15: (photo(x, FRONTSRC, None, tol), photo(round(h - z, 2), FRONTSRC, "height above the desk", tol))
rz = lambda x, z, tol=0.15: (photo(x, REARSRC, None, tol), photo(round(h - z, 2), REARSRC, "height above the desk", tol))
BLACK, STEEL, WHITE, NICKEL, HOLE = "#0d0d0f", "#b9bcc0", "#eceded", "#c9cbce", "#050506"


# ---- 3. pieces -------------------------------------------------------------------------------------------------------------------
# openings in the walls: middle x, distance below the top face, size
RCAX = (60.2, 74.2, 88.2, 102.2, 116.2, 130.2, 199.2, 213.2, 227.2, 241.2)
RED_Z, WHITE_Z = 52.5, 66.5
RCA_AT = [(x, z) for x in RCAX for z in (RED_Z, WHITE_Z)] + [(130.25, 34.5), (116.35, 35.0)]
XLR_AT = dict(master_r=(176.7, 35.2), master_l=(151.7, 35.15), booth_r=(176.7, 61.45), booth_l=(151.7, 61.5))
SENSX, LINEX, POSTX = (60.2, 88.2, 213.2, 241.2), (74.2, 102.2, 199.2, 227.2), (60.0, 88.0, 213.0, 241.0)
ROCKER_AT, INLET_AT = (278.03, 55.13), (305.85, 55.15)
MIC_F, J35_F, J63_F = (30.2, 62.2), (265.55, 62.25), (281.95, 62.3)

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
    """an opening in the front or rear wall: size = diameter, or (width, height)"""
    s = 1 if face == "front" else -1
    shape = dict(cyl=[size, 4]) if isinstance(size, (int, float)) else dict(box=[size[0], size[1], 4], r=r)
    return dict(**shape, at=[round(x - hx, 2), s * (hy + 1), round(h - z, 2)], axis=[0, -s, 0], cut=True)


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
    dict(cyl=[4.8, 1], at=[141.6 - hx, 208.4 - hy, foot - 0.5], cut=True),
    dict(cyl=[4.8, 1], at=[191.9 - hx, 208.5 - hy, foot - 0.5], cut=True),
    dict(pts=mirror(END), d=w - 2 * SHEET - 0.16, turn=90),
    *[cut_wall("rear", x, z, 12.1) for x, z in RCA_AT],
    *[cut_wall("rear", x, z, 21.6) for x, z in XLR_AT.values()],
    *[cut_wall("rear", x, 34.85, 7.0) for x in SENSX],
    *[cut_wall("rear", x, 35.0, (10.0, 7.0), 0.7) for x in LINEX],
    cut_wall("rear", *ROCKER_AT, (13.0, 19.2), 0.5),
    cut_wall("rear", *INLET_AT, (27.0, 30.0), 1.0),
    *corners("rear"),
    dict(pts=END, d=w - 2 * SHEET - 0.16, turn=90),
    cut_wall("front", *MIC_F, 23.0),
    cut_wall("front", *J35_F, 6.7),
    cut_wall("front", *J63_F, 9.8),
    *corners("front"),
    dict(pts=folded(hx, 8.9, R_SIDE), d=d),
    dict(pts=mirror(folded(hx, 8.9, R_SIDE)), d=d),
]
P.part(
    "case",
    "Case: one folded steel sheet, bottom and four walls",
    "chassis",
    dict(w=W, d=D, h=photo(round(under - foot, 2), "FRONT+REAR", "case bottom to the underside of the top plate", 0.3)),
    look=dict(type="chassis"),
    dims=dict(
        sheet=ph(SHEET, "FRONT+REAR", "edge of the side walls, seen at both ends of the front and rear wall", 0.1),
        bend_r_low=ph(R_LOW, "BOTTOM+FRONT", "lower edges", 0.4),
        bend_r_side=ph(R_SIDE, "FRONT+REAR", "upper edge of the side walls", 0.3),
        bend_r_front=ph(R_END, "FRONT+REAR", "upper edge of the front and rear wall", 0.3),
        side_lip=ph(8.9, "FRONT+REAR", "lip of the side walls under the top plate", 0.2),
        front_lip=est(10, "as wide as the lip of the side walls, hidden by the top plate", 3),
        lip_gap=ph(0.75, "FRONT+REAR", "dark gap under the lip, x 1.0 to 9.9 from each end", 0.15),
        joint=ph(0.9, "FRONT+REAR", "wide part of the joint, x 1.0 to 1.9, from 13.6 to 69.9 below the top face", 0.15),
        relief_dia=ph(2.2, "REAR+BOTTOM", "round relief at each lower corner", 0.4),
        round_mark_dia=ph(4.8, "BOTTOM", "two shallow round marks in the bottom, x 141.6 and 191.9, y 208.4", 0.2),
        round_mark_depth=est(0.5, "half-pressed marks; the lit edge shows that they are sunk", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=CASE,
        front_outline=[
            [0, foot + R_LOW],
            *[[round(v - 165 + 165, 3), z] for v, z in arc(R_LOW, foot + R_LOW, R_LOW, 180, 270)],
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
        "White printing on the underside: see print_bottom.",
    ],
    refs=[
        ("REAR", "rear wall, grain of the paint, joints at both ends"),
        ("FRONT", "front wall and joints"),
        ("ANGLE_L", "front and left end"),
        ("ANGLE_R", "front and right end"),
        ("BOTTOM", "underside"),
        ("M_LEFT", "left end"),
    ],
    build=[
        "Bend the bottom and four walls out of 1 mm sheet with the radii given; leave the joints open at the corners.",
        "Cut the openings of the front and the rear wall.",
        "Press the two round marks into the bottom.",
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
    dims=dict(
        corner_r=ph(2.5, "TOP", None, 0.3),
        locating_hole_dia=ph(3.7, "S_PLATE", "one beside every shaft hole, hidden by the knob", 0.15),
    ),
    material="steel plate",
    colour="#161718",
    finish="black, smooth satin with a very fine grain; white screen print",
    detail=[
        "Shaft holes: 8.7 mm for the three large knobs, 8.0 mm for the others.",
        "Hidden by the knobs: 3.7 mm locating holes, 7.8 mm from the shaft: left of it in the middle column, behind it on channels 1 and 2, in front of it on channels 3 and 4; 10 mm left of the shaft for the large knobs.",
        "LED holes 3.7 mm, small caps 6.8 mm, large caps 7.95 mm, microphone socket 22.8 mm.",
        "The printing of the unit in the shop photos sits 0.9 mm further left than the openings; the bare plate shows 0.2 to 0.45 mm. This packet uses the intended place: every ring of dots round the middle of its knob.",
    ],
    refs=[
        ("S_PLATE", "the plate on its own with every opening"),
        ("TOP", "outline and printing"),
        ("B_TOP", "outline and printing"),
        ("FRONT_HIGH", "edge and corners"),
    ],
    build=[
        "Cut one opening for every control, light, socket and screw.",
        "Sink the eight screw holes and the two beside the headphone sockets.",
        "Print the white artwork on it.",
        "Break the upper edge by 0.2 mm.",
    ],
    maker_part="E6509670",
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=ph(20.6, "FRONT+REAR+BOTTOM", "at the case", 0.3), h=FOOT),
    look=dict(type="foot"),
    dims=dict(
        ground_dia=ph(19.6, "BOTTOM+FRONT", "at the desk", 0.2),
        groove_1_r=ph(6.0, "BOTTOM", "middle of the inner ring groove", 0.15),
        groove_2_r=ph(7.85, "BOTTOM", "middle of the outer ring groove", 0.15),
        groove_w=ph(0.45, "BOTTOM", "both ring grooves", 0.15),
        hole_dia=ph(9.0, "BOTTOM", "round the pin", 0.2),
        pin_dia=ph(6.3, "BOTTOM", "dished end of the pin", 0.3),
        pin_above_desk=ph(0.9, "BOTTOM", "from its shift against the rim", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [4.5, 6.0],
                    [10.3, 6.0],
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
                    [4.5, 6.0],
                ]
            ),
            dict(cyl=[9.2, 1.0], at=[0, 0, 5.0], colour="#050506"),
            dict(rz=[[0, 6.0], [3.3, 6.0], [3.15, 1.4], [2.7, 0.95], [1.6, 1.05], [0, 1.15]]),
        ],
        base="desk",
        c="photo",
        src="BOTTOM+FRONT+REAR",
        tol=0.3,
    ),
    material="rubber with a plastic push-in pin",
    colour="#101011",
    finish="matt, slightly dusty; the pin half gloss",
    detail=["Two ring grooves in the underside.", "The foot is held by a push-in pin with a dished end; there is no screw."],
    refs=[("BOTTOM", "four feet from below"), ("FRONT", "side outline"), ("REAR", "side outline"), ("B_LOW", "side outline")],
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
            h=ph(top, "NEAR_MID+NEAR_CH+FRONT", "upper face above the plate", 0.2),
            top_dia=ph(2 * disc, "TOP+NEAR_MID", "aluminium disc"),
        ),
        look=dict(type="knob", style="knob_pointer fluted", cap_color="#d9dadb", body_color=BLACK, ribs=7),
        dims=dict(
            body_dia=ph(2 * ridge[1], "NEAR_MID+NEAR_CH", "over two ridges, at the foot", 0.2),
            body_dia_top=ph(2 * ridge[0], "NEAR_MID+TOP", "over two ridges, at the top", 0.2),
            flute_bottom_r=ph(low, "TOP+NEAR_MID", "from the axis to the bottom of a flute"),
            flute_r=ph(rho, "TOP+NEAR_MID", "round of a flute", 0.4),
            skirt_low=ph(skirt[0], "NEAR_CH+NEAR_MID", "lower edge of the skirt above the plate", 0.2),
            skirt_up=ph(skirt[1], "NEAR_CH+NEAR_MID", "upper edge of the skirt", 0.2),
            body_foot=ph(foot_z, "NEAR_CH+NEAR_MID", "where the fluted body meets the skirt", 0.2),
            disc_below_rim=ph(sunk, "NEAR_MID", "the disc lies a little lower than the black rim", 0.15),
            top_edge_r=ph(edge, "NEAR_MID", "round of the upper edge", 0.2),
            pointer_w=ph(1.05, "NEAR_MID+TOP", "white line"),
            set_screw_z=ph(hole, "FRONT+NEAR_CH", "middle of the set screw above the plate", 0.2),
            opening_dia=ph(8.7 if dia > 30 else 8.0, "S_PLATE", "hole for the shaft in the bare plate", 0.1),
        ),
        profile=dict(kind="solids", solids=solids, base="face of the top plate", c="photo", src="NEAR_MID+NEAR_CH+TOP", tol=0.2),
        material="hard plastic with a spun aluminium disc",
        colour=BLACK,
        finish="body high gloss black; disc bright aluminium with fine turned rings (about 0.28 mm apart)",
        detail=[
            "7 ridges and 7 round flutes, 51.4 degrees apart.",
            "A white line runs from the disc over one ridge, down its side and over the skirt.",
            "The set screw (hexagon socket) sits in the flute opposite the line, in a brown-grey steel thread.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=ph(300, "TOP", "from the first to the last printed dot", 3)),
        mount="round 6 mm shaft, held by the set screw",
        refs=[
            (src, "the piece on its own"),
            ("NEAR_MID", "ridges, disc and line close up"),
            ("NEAR_CH", "skirt and flutes from the side"),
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
    16.5,
    (15.2, 15.6),
    13.2,
    4.5,
    11.15,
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
    16.35,
    (11.85, 12.15),
    10.4,
    4.3,
    7.67,
    0.5,
    7.3,
    0.6,
    "S_KNOB_M",
    PARTS + "e6509078-knopf-poti-iso-23d-dj-isolator-schwarz-innen-silber-265mm-mittel.html",
    "medium knob, 26.5 mm",
)
knob(
    "knob_small",
    "Small knob (HIGH, LOW, MIC, BOOTH, CUE)",
    "E6509488",
    22.5,
    (3.05, 4.95),
    5.35,
    15.3,
    (9.25, 9.4),
    8.0,
    3.5,
    6.02,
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
            dia=ph(foot_d, src, "at the plate", 0.15),
            h=ph(high, "NEAR_CH+NEAR_ISO+NEAR_MID", "above the plate, not pressed", 0.2),
        ),
        look=dict(type="button", style="round cap", cap_color="#111113"),
        dims=dict(
            top_dia=ph(top_d, src, "flat end inside the rounded edge", 0.2),
            h_pressed=ph(pressed, "NEAR_ISO+NEAR_MID", "locked position", 0.2),
            opening_dia=ph(hole, "S_PLATE", "hole in the plate", 0.1),
        ),
        profile=dict(kind="turned", rz=shape, base="face of the top plate", c="photo", src=src, tol=0.2),
        material="plastic",
        colour="#111113",
        finish=finish,
        motion=dict(
            kind="press",
            axis="z",
            travel_mm=ph(round(high - pressed, 2), "NEAR_CH+NEAR_ISO+NEAR_MID", "locks in the lower position", 0.3),
        ),
        mount="pushed on the white post of the switch",
        refs=[
            ("NEAR_CH" if id == "cap_small" else "NEAR_MID", "the cap in place"),
            ("S_CAP", "the cap on its own" if id == "cap_small" else "the smaller sister cap on its own"),
            ("NEAR_ISO", "pressed caps with the light on"),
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
    "NEAR_CH",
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
    "NEAR_MID",
)


def led(id, name, off, light, use):
    P.part(
        id,
        name,
        "led",
        dict(
            dia=ph(3.05, "NEAR_MID+NEAR_CH+NEAR_ISO", None, 0.1),
            h=ph(2.0, "NEAR_MID+NEAR_CH+NEAR_ISO", "top of the dome; it differs from light to light, see h of each place", 0.6),
        ),
        look=dict(type="led", light=light),
        dims=dict(opening_dia=ph(3.7, "S_PLATE+NEAR_ISO", "hole in the plate", 0.1)),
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
            src="NEAR_ISO+NEAR_CH",
            tol=0.2,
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
            ("NEAR_MID", "lit and unlit domes close up"),
            ("NEAR_ISO", "side outline in the hole"),
            ("S_MASTER" if use == "meter" else "S_CHANNEL", "the LEDs on their board"),
            ("B_MASTER", "in place"),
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
        dia=ph(22.4, "ANGLE_L+B_MIC", "round front of the socket in the opening", 0.4),
        recess=est(9, "usual depth of a female XLR", 1.5),
        h=est(0.3, "level with the plate", 0.3),
    ),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(
        insert_dia=ph(15.4, "B_MIC+ANGLE_L", None, 0.4),
        opening_dia=ph(23.4, "S_PLATE", "round hole in the plate", 0.6),
        latch_w=ph(10.3, "ANGLE_L", "PUSH tab", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[22.4, 0.3]),
            dict(cyl=[19.0, 1.0], at=[0, 0, -0.4], cut=True),
            dict(cyl=[19.0, 0.4], at=[0, 0, -0.4], colour="#050506"),
            dict(cyl=[15.4, 0.6], at=[0, 0, -0.4]),
            dict(cyl=[2.6, 1.0], at=[-4.0, 0, 0], colour="#000000"),
            dict(cyl=[2.6, 1.0], at=[4.0, 0, 0], colour="#000000"),
            dict(cyl=[2.6, 1.0], at=[0, 4.0, 0], colour="#000000"),
            dict(
                xy=[
                    [-5.1, -17.7],
                    [5.1, -17.7],
                    [5.1, -13.4],
                    [3.3, -12.0],
                    [2.7, -11.2],
                    [-2.7, -11.2],
                    [-3.3, -12.0],
                    [-5.1, -13.4],
                ],
                h=0.8,
                at=[0, 0, 0.2],
                colour="#8f9296",
                metal=True,
            ),
        ],
        base="face of the plate",
        c="photo",
        src="ANGLE_L+B_MIC",
        tol=0.4,
    ),
    material="black plastic, nickel latch",
    colour="#121214",
    finish="satin; latch bright nickel with PUSH pressed in",
    refs=[
        ("S_MIC", "the socket on its own"),
        ("B_MIC", "on the top plate"),
        ("ANGLE_L", "on the front and the top"),
        ("B_FRONT_L", "on the front"),
    ],
    build=[
        "Set the socket behind the opening.",
        "Sink the ring-shaped gap 9 mm deep and add three contact holes.",
        "Bend the PUSH tab out of 0.8 mm sheet.",
    ],
    standard="xlr_female_pcb_neutrik_b",
)
P.part(
    "xlr_male",
    "XLR output socket",
    "socket",
    dict(
        dia=ph(23.0, "REAR", "black ring in front of the wall", 0.3),
        protrude=ph(1.0, "REAR_HIGH+M_LEFT", "ring in front of the wall", 0.5),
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
    refs=[("REAR", "four sockets straight on"), ("S_INPUT", "the sockets on their board"), ("B_REAR", "in place")],
    build=["Turn the ring.", "Sink the mouth 11 mm and stand three pins in it."],
    standard="xlr_male_pcb_neutrik_b",
)
P.part(
    "xlr_screw",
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
    refs=[("REAR", "cross recess, black heads"), ("B_REAR", "in place"), ("ANGLE_L", "beside the front microphone socket")],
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
            protrude=ph(7.3, "REAR_HIGH+M_LEFT", "end of the barrel behind the wall", 0.6),
        ),
        look=dict(type="socket", style=id),
        dims=dict(
            barrel_dia=ph(8.4, "REAR", None, 0.2), insulator_dia=ph(6.0, "REAR", None, 0.3), hole_dia=ph(3.35, "REAR", None, 0.3)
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
        refs=[("REAR", "straight on"), ("S_INPUT", "the blocks on their board"), ("B_REAR", "in place")],
        build=["Turn the barrel with its flange.", "Set the coloured insert into the mouth and bore the hole."],
        standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
    )


rca("rca_red", "RCA socket, red (right)", "#b3121b")
rca("rca_white", "RCA socket, white (left)", "#efeeea")
P.part(
    "jack_63",
    "Headphone socket 6.3 mm",
    "socket",
    dict(
        dia=ph(8.2, "ANGLE_R+B_CORNER", "metal bush", 0.3),
        protrude=est(0.2, "about level with the plate", 0.3),
        h=est(0.2, "about level with the plate", 0.3),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(hole_dia=ph(6.7, "ANGLE_R+B_CORNER", None, 0.3), opening_dia=ph(9.8, "B_CORNER", "hole in the plate", 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[8.2, 0.2], colour="#b9b2a4", metal=True), dict(cyl=[6.7, 0.25], colour="#060607")],
        base="face of the plate",
        c="photo",
        src="B_CORNER",
        tol=0.4,
    ),
    material="nickel-plated bush",
    colour="#b9b2a4",
    finish="bright nickel",
    refs=[("B_CORNER", "on the top plate"), ("B_FRONT_R", "on the front"), ("S_PHONES", "the sockets on their board")],
    build=["Set the threaded bush into the hole.", "Bore it 6.5 mm wide."],
    standard="jack_6_35_thread_neutrik_nmj6hfd2",
)
P.part(
    "jack_35",
    "Headphone socket 3.5 mm",
    "socket",
    dict(
        dia=ph(6.0, "ANGLE_R+B_CORNER", "metal bush", 0.3),
        protrude=est(0.2, "about level with the plate", 0.3),
        h=est(0.2, "about level with the plate", 0.3),
    ),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(hole_dia=ph(3.6, "ANGLE_R+B_CORNER", None, 0.3), opening_dia=ph(7.0, "B_CORNER", "hole in the plate", 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[6.0, 0.2], colour="#b9b2a4", metal=True), dict(cyl=[3.6, 0.25], colour="#060607")],
        base="face of the plate",
        c="photo",
        src="B_CORNER",
        tol=0.4,
    ),
    material="nickel-plated bush",
    colour="#b9b2a4",
    finish="bright nickel",
    refs=[("B_CORNER", "on the top plate"), ("B_FRONT_R", "on the front"), ("S_PHONES", "the sockets on their board")],
    build=["Set the bush into the hole.", "Bore it 3.6 mm wide."],
    standard="jack_3_5_thread_lumberg_1503_09",
)
P.part(
    "flat_screw",
    "Countersunk screw of the headphone boards",
    "screw",
    dict(dia=ph(5.4, "B_CORNER", "head", 0.4), h=est(0.1, "level with the plate", 0.2)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[5.4, 0.1]),
            dict(box=[2.8, 0.6, 0.4], at=[0, 0, 0.02], colour="#050505"),
            dict(box=[0.6, 2.8, 0.4], at=[0, 0, 0.02], colour="#050505"),
        ],
        base="face of the plate",
        c="photo",
        src="B_CORNER",
        tol=0.4,
    ),
    material="steel",
    colour="#141416",
    finish="black",
    refs=[("B_CORNER", "on the top plate"), ("B_FRONT_R", "on the front")],
    build=["A flat disc level with the plate with a cross recess."],
    standard="screw_countersunk_phillips_iso7046",
)
P.part(
    "plate_screw",
    "Screw of the top plate",
    "screw",
    dict(dia=ph(5.8, "TOP+NEAR_MID", "head", 0.3), h=est(0.1, "lies in the countersink, a little below the face", 0.2)),
    look=dict(type="screw"),
    dims=dict(countersink_dia=ph(7.0, "TOP+NEAR_MID", "rim of the countersink", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[7.0, 0.04], colour="#0a0a0b"),
            dict(cyl=[5.8, 0.1]),
            dict(xy=circle(1.35, 6), h=0.12, colour="#040404"),
        ],
        base="face of the plate",
        c="photo",
        src="NEAR_MID",
        tol=0.3,
    ),
    material="steel",
    colour="#1c1c1f",
    finish="black zinc",
    detail=["Star recess (Torx)."],
    refs=[("NEAR_MID", "two of them behind the large knobs"), ("B_FRONT_R", "front right corner"), ("TOP", "all eight")],
    build=["Sink a cone into the plate and set the screw head into it.", "Cut the star recess."],
    standard="screw_countersunk_torx_iso14581",
)
P.part(
    "rear_screw",
    "Screw in the rear wall",
    "screw",
    dict(dia=ph(5.4, "REAR", "head", 0.4), h=est(1.6, "pan head like the socket screws", 0.5)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.7, 0], [2.7, 0.7], [2.2, 1.3], [1.3, 1.6], [0, 1.6]]),
            dict(box=[3.0, 0.7, 1.2], at=[0, 0, 0.8], cut=True),
            dict(box=[0.7, 3.0, 1.2], at=[0, 0, 0.8], cut=True),
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="steel",
    colour="#1b1b1d",
    finish="black zinc",
    refs=[("REAR", "beside the socket field"), ("B_REAR", "in place")],
    build=["Same shape as the socket screws."],
    standard="screw_pan_phillips_iso7045",
)
P.part(
    "bottom_screw",
    "Screw in the underside",
    "screw",
    dict(dia=ph(5.4, "BOTTOM", "head", 0.5), h=ph(1.0, "REAR", "below the case, seen from the rear", 0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1d",
    finish="black zinc",
    refs=[("BOTTOM", "five of them"), ("REAR", "two heads below the case")],
    build=["Flat pan head with a cross recess."],
    standard="screw_pan_phillips_iso7045",
)
P.part(
    "ground_post",
    "Ground terminal",
    "terminal",
    dict(dia=ph(8.0, "REAR", "knurled head", 0.3), protrude=ph(8.0, "REAR_HIGH+M_LEFT", "end behind the wall", 0.6)),
    look=dict(type="terminal", style="ground"),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[3.0, 4.0]), dict(cyl=[8.0, 4.6], at=[0, 0, 3.4], bevel=0.4)],
        base="rear wall",
        c="photo",
        src="REAR_HIGH",
        tol=0.6,
    ),
    material="brass",
    colour="#c39a3e",
    finish="bright brass, fine straight knurl",
    refs=[("REAR", "straight on"), ("REAR_HIGH", "from above"), ("B_REAR", "in place")],
    build=["Turn the head and give it about 40 fine teeth.", "The thread stands on the wall."],
    unknown=["number of teeth"],
)
P.part(
    "trimmer",
    "PH SENS trimmer",
    "knob",
    dict(
        dia=ph(6.6, "REAR", None, 0.3),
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
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "ten steps of 30 degrees between the printed marks", 10)),
    refs=[("REAR", "straight on with its marks"), ("S_INPUT", "the trimmers on their board"), ("B_REAR", "in place")],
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
    refs=[("REAR", "straight on"), ("S_INPUT", "white posts on the board"), ("B_REAR", "in place")],
    build=["Rounded rectangular cap in a slightly larger hole."],
)
P.part(
    "rocker",
    "Mains switch",
    "switch",
    dict(
        w=ph(14.7, "REAR", "frame", 0.3),
        hgt=ph(21.0, "REAR", "frame", 0.3),
        protrude=ph(3.0, "REAR_HIGH", "high end of the rocker", 0.8),
    ),
    look=dict(type="switch", style="rocker"),
    dims=dict(rocker_w=ph(10.2, "REAR"), rocker_h=ph(15.9, "REAR")),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[14.7, 21.0, 1.6], r=0.8, bevel=0.4),
            dict(box=[10.2, 15.9, 3], at=[0, 0, 0.8], cut=True),
            dict(pts=[[-7.9, 0.4], [7.9, 0.4], [7.9, 1.0], [5.8, 2.2], [-7.9, 3.0]], d=9.8, turn=90),
            dict(box=[0.7, 3.2, 0.1], at=[0, -4.6, 2.55], colour=WHITE),
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    material="black plastic",
    colour="#1d1d1f",
    finish="fine grain, half matt; white I",
    motion=dict(kind="rock", axis="x", angle_deg=est(14, "usual rocker", 5)),
    refs=[("REAR", "straight on"), ("REAR_HIGH", "from above"), ("B_REAR", "in place")],
    build=["Frame with the tilted rocker in it; the lower end is pressed in on the photo."],
    standard="rocker_13x19",
)
P.part(
    "inlet",
    "Mains inlet with fuse drawer",
    "socket",
    dict(
        w=ph(30.1, "REAR", "front frame", 0.3),
        hgt=ph(33.2, "REAR", "front frame", 0.3),
        protrude=ph(3.7, "REAR_HIGH", "frame in front of the wall", 0.8),
    ),
    look=dict(type="socket", style="iec"),
    dims=dict(
        mouth_w=ph(24.8, "REAR"),
        mouth_h=ph(16.2, "REAR"),
        drawer_w=ph(24.1, "REAR"),
        drawer_h=ph(9.3, "REAR"),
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
)
P.part(
    "end_hole",
    "Threaded hole for the wooden end panels",
    "other",
    dict(dia=ph(5.0, "B_LOW+ANGLE_L", "countersink", 0.6), h=est(0.05, "a hole", 0.05)),
    look=dict(type="other"),
    dims=dict(hole_dia=ph(3.0, "B_LOW+ANGLE_L", None, 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[5.0, 0.03], colour="#0a0a0b"), dict(cyl=[3.0, 0.05], colour="#000000")],
        base="end wall",
        c="photo",
        src="B_LOW",
        tol=0.6,
    ),
    material="hole in the steel sheet",
    colour="#0a0a0b",
    finish="painted",
    refs=[("ANGLE_L", "left end"), ("ANGLE_R", "right end"), ("B_LOW", "left end")],
    build=["Cut a countersunk hole into the end wall."],
)
P.part(
    "label_code",
    "White sticker with the bar code",
    "label",
    dict(w=ph(69.9, "BOTTOM", None, 0.6), d=ph(19.5, "BOTTOM", None, 0.6), h=est(0.1, "paper sticker", 0.05)),
    look=dict(type="label"),
    material="paper",
    colour="#eceae6",
    finish="matt white with black print",
    refs=[("BOTTOM", "place and size"), ("SHOP", "product page with this photo")],
    build=["Flat sticker; leave the code and the number blank."],
)
P.part(
    "label_type",
    "Black type sticker",
    "label",
    dict(w=ph(61.4, "BOTTOM", None, 0.6), d=ph(43.2, "BOTTOM", None, 0.6), h=est(0.1, "foil sticker", 0.05)),
    look=dict(type="label"),
    material="plastic foil",
    colour="#101011",
    finish="satin black with white print",
    refs=[("BOTTOM", "place and size"), ("SHOP", "product page with this photo")],
    build=["Flat sticker; leave company data and signs blank."],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------
P.place("case", "body", w / 2, d / 2, 0)
P.place("top_cover", "cover", w / 2, d / 2, h - plate, parent="body")
for n, (x, y) in dict(
    rear_left=(25.0, 35.9), rear_right=(305.0, 35.9), front_left=(25.0, 202.8), front_right=(305.0, 202.8)
).items():
    P.place("foot", f"foot_{n}", ph(x, "BOTTOM", None, 0.4), ph(y, "BOTTOM", None, 0.4), 0, parent="body")

DOTS = lambda r, dia: dict(dots=11, centre_mark=False, r_mm=r, dot_mm=dia)
CH = (40.0, 95.0, 235.0, 290.0)
for id, x, y, name, label in (
    ("bass", 105, 46, "Isolator BASS", "BASS"),
    ("mid", 165, 46, "Isolator MID", "MID"),
    ("high", 225, 46, "Isolator HIGH", "HIGH"),
):
    P.put("knob_large", f"isolator.{id}", xy(x, y), "isolator", name, label=label, scale=DOTS(19.5, 2.55))
for i, x in enumerate(CH, 1):
    P.put(
        "knob_small", f"channel_{i}.high", xy(x, 117), f"channel_{i}", f"HIGH, channel {i}", label="HIGH", scale=DOTS(13.0, 1.35)
    )
    P.put("knob_small", f"channel_{i}.low", xy(x, 152), f"channel_{i}", f"LOW, channel {i}", label="LOW", scale=DOTS(13.0, 1.35))
    P.put(
        "knob_medium",
        f"channel_{i}.level",
        xy(x, 207),
        f"channel_{i}",
        f"LEVEL, channel {i}",
        label="LEVEL",
        scale=DOTS(15.0, 1.6),
    )
P.put("knob_small", "mic.level", xy(165, 88), "microphone", "Microphone LEVEL", label="LEVEL", scale=DOTS(13.0, 1.35))
P.put("knob_medium", "master.level", xy(165, 125), "master", "MASTER level", label="MASTER", scale=DOTS(15.0, 1.6))
P.put("knob_small", "master.booth", xy(165, 161), "master", "BOOTH level", label="BOOTH", scale=DOTS(13.0, 1.35))
P.put("knob_small", "cue.mix", xy(147.5, 196), "cue", "CUE / PGM MIX", label="MIX", scale=DOTS(13.0, 1.35))
P.put("knob_small", "cue.level", xy(182.5, 196), "cue", "Headphone LEVEL", label="LEVEL", scale=DOTS(13.0, 1.35))
LEDX = (32.5, 87.5, 242.5, 297.5)
for i, x in enumerate(LEDX, 1):
    P.put("led_yellow", f"channel_{i}.phono_led", xy(x, 88), f"channel_{i}", f"Input light, channel {i}")
    P.put("cap_small", f"channel_{i}.input", xy(x, 96.5), f"channel_{i}", f"Input switch, channel {i}")
    P.put("led_green", f"channel_{i}.cue_led", xy(x, 168.7), f"channel_{i}", f"CUE light, channel {i}")
    P.put("cap_small", f"channel_{i}.cue", xy(x, 178), f"channel_{i}", f"CUE, channel {i}", label="CUE")
P.put("led_green", "mic.led", xy(186, 87.8), "microphone", "Microphone light")
P.put("cap_large", "mic.on", xy(186, 96.4), "microphone", "Microphone ON", label="ON")
P.put("led_green", "power_led", xy(165, 180.5), "master", "POWER light", label="POWER")
P.put("cap_large", "cue.split", xy(165, 210.9), "cue", "Headphone SPLIT", label="SPLIT")
METER = ["+18", "+12", "+9", "+6", "+3", "0", "-3", "-6", "-11", "-16", "-21", "-25"]
for side, x in (("left", 144.0), ("right", 186.0)):
    for k, text in enumerate(METER):
        P.put(
            "led_red" if k < 2 else "led_yellow" if k < 5 else "led_green",
            f"meter_{side}.{k + 1:02d}",
            xy(x, 108.2 + 5.5 * k),
            f"meter_{side}",
            f"Meter {side}, {text}",
            label=text,
        )
P.put("xlr_female", "top.mic", xy(30.8, 34.2, 0.3), "microphone", "Microphone input, top", label="MIC")
P.put("jack_35", "top.phones_35", xy(270.3, 37.4, 0.3), "phones", "Headphones 3.5 mm, top", label="PHONES")
P.put("jack_63", "top.phones_63", xy(286.8, 37.4, 0.3), "phones", "Headphones 6.3 mm, top", label="PHONES")
for n, (x, y) in enumerate(((20.9, 23.4), (40.6, 43.8)), 1):
    P.place("xlr_screw", f"top_mic_screw_{n}", *xy(x, y, 0.3), h, parent="cover", face="top")
for n, x in enumerate((259.2, 301.2), 1):
    P.place("flat_screw", f"top_phones_screw_{n}", *xy(x, 37.4, 0.3), h, parent="cover", face="top")
for n, (x, y) in enumerate(
    ((5.3, 5.1), (165, 5.1), (324.8, 4.9), (5.4, 117.3), (324.7, 117.3), (5.6, 229.4), (165, 229.3), (324.8, 229.3)), 1
):
    P.place("plate_screw", f"plate_screw_{n}", *xy(x, y, 0.2), h, parent="cover", face="top")

P.put("xlr_female", "front.mic", fz(*MIC_F), "front", "Microphone input, front", face="front", label="MIC")
P.put("jack_35", "front.phones_35", fz(*J35_F), "front", "Headphones 3.5 mm, front", face="front", label="PHONES")
P.put("jack_63", "front.phones_63", fz(*J63_F), "front", "Headphones 6.3 mm, front", face="front", label="PHONES")
side = lambda part, id, x, z, face, src, tol=0.3: P.place(
    part, id, photo(x, src, None, tol), d if face == "front" else 0, photo(h - z, src, None, tol), parent="body", face=face
)
for n, (x, z) in enumerate(((20.2, 51.4), (40.1, 72.2)), 1):
    side("xlr_screw", f"front_mic_screw_{n}", x, z, "front", FRONTSRC)
for n, x in enumerate((253.8, 296.0), 1):
    side("flat_screw", f"front_phones_screw_{n}", x, 62.1, "front", FRONTSRC)

for n, (x, z) in XLR_AT.items():
    out, s_ = n.split("_")
    P.put("xlr_male", f"rear.{n}_xlr", rz(x, z), "rear", f"{out.upper()} {s_.upper()}, XLR", face="rear", label=out.upper())
    side("xlr_screw", f"rear_{n}_screw_1", x + 10, z - 10, "rear", REARSRC)
    side("xlr_screw", f"rear_{n}_screw_2", x - 10, z + 10, "rear", REARSRC)
RCA = (
    (241.2, "ch4_phono", "PH 4 / LINE 7"),
    (227.2, "ch4_line", "LINE 8"),
    (213.2, "ch3_phono", "PH 3 / LINE 5"),
    (199.2, "ch3_line", "LINE 6"),
    (130.2, "booth", "BOOTH"),
    (116.2, "rec", "REC"),
    (102.2, "ch2_line", "LINE 4"),
    (88.2, "ch2_phono", "PH 2 / LINE 3"),
    (74.2, "ch1_line", "LINE 2"),
    (60.2, "ch1_phono", "PH 1 / LINE 1"),
)
for x, id, label in RCA:
    P.put("rca_red", f"rear.{id}_r", rz(x, RED_Z), "rear", f"{label} R, RCA", face="rear", label=label)
    P.put("rca_white", f"rear.{id}_l", rz(x, WHITE_Z), "rear", f"{label} L, RCA", face="rear", label=label)
P.put("rca_red", "rear.master_r_rca", rz(130.25, 34.5), "rear", "MASTER R, RCA", face="rear", label="MASTER")
P.put("rca_white", "rear.master_l_rca", rz(116.35, 35.0), "rear", "MASTER L, RCA", face="rear", label="MASTER")
for n, (x, z) in enumerate(((234.4, 59), (206.5, 59), (123.1, 59.2), (95, 59.4), (67, 59.3), (123.1, 41.7)), 1):
    side("xlr_screw", f"rear_rca_screw_{n}", x, z, "rear", REARSRC)
for ch, xp, xt, xs in zip((1, 2, 3, 4), POSTX, SENSX, LINEX):
    P.put("ground_post", f"rear.ground_{ch}", rz(xp, 19.2), "rear", f"Ground, channel {ch}", face="rear")
    P.put("trimmer", f"rear.sens_{ch}", rz(xt, 34.85), "rear", f"PH SENS, channel {ch}", face="rear", label="PH SENS")
    P.put(
        "line_switch", f"rear.phono_line_{ch}", rz(xs, 35.0), "rear", f"PH / LINE, channel {ch}", face="rear", label="PH / LINE"
    )
P.put("rocker", "rear.power", rz(*ROCKER_AT), "rear", "POWER", face="rear", label="POWER")
P.put("inlet", "rear.ac_in", rz(*INLET_AT), "rear", "AC IN", face="rear", label="AC IN")
side("rear_screw", "rear_screw_1", 256.5, 18.5, "rear", REARSRC)
for n, (x, y) in enumerate(((141.2, 198.8), (192.3, 198.8), (192.3, 120), (141.2, 70.7), (255.2, 41.1)), 1):
    P.place(
        "bottom_screw",
        f"bottom_screw_{n}",
        ph(x, "BOTTOM", None, 0.4),
        ph(y, "BOTTOM", None, 0.4),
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
        ph(y, "B_LOW+ANGLE_L+ANGLE_R", None, 0.4),
        ph(h - 41.3, "B_LOW+ANGLE_L+ANGLE_R", None, 0.4),
        parent="body",
        face=face,
    )
P.place(
    "label_code",
    "label_code",
    ph(165.85, "BOTTOM", None, 0.5),
    ph(55.05, "BOTTOM", None, 0.5),
    foot,
    parent="body",
    face="bottom",
)
P.place(
    "label_type", "label_type", ph(166.3, "BOTTOM", None, 0.5), ph(22.3, "BOTTOM", None, 0.5), foot, parent="body", face="bottom"
)

# ---- 5. printing -----------------------------------------------------------------------------------------------------------------
INK = "#e9eaec"


def words(face, src, rows):
    """rows of (text, x0, x1, y0, y1); on front and rear y counts down from the top face"""
    for text, x0, x1, y0, y1 in rows:
        rect = [x0, y0, x1, y1] if face == "top" else [x0, h - y1, x1, h - y0]
        P.text(text, [round(v, 2) for v in rect], src, face=face, color=INK)


def lines(face, src, width, *runs):
    for run in runs:
        pts = [[x, y if face == "top" else round(h - y, 2)] for x, y in run]
        a, b = [p[0] for p in pts], [p[1] for p in pts]
        P.print("printed_line", [min(a), min(b), max(a), max(b)], src, face=face, points=pts, line_mm=width, color=INK)


def ring(x, y, r, dia, face="top", src=TOPSRC, count=11, step=30, start=-150):
    pts = [
        [round(x + r * math.sin(math.radians(start + step * k)), 2), round(y - r * math.cos(math.radians(start + step * k)), 2)]
        for k in range(count)
    ]
    P.print("printed_dots", [x - r, y - r, x + r, y + r], src, face=face, points=pts, dot_mm=dia, color=INK)


for x in (105, 165, 225):
    ring(x, 46, 19.5, 2.55)
for x in CH:
    ring(x, 117, 13.0, 1.35)
    ring(x, 152, 13.0, 1.35)
    ring(x, 207, 15.0, 1.6)
for x, y, r, dia in (
    (165, 88, 13, 1.35),
    (165, 125, 15, 1.6),
    (165, 161, 13, 1.35),
    (147.5, 196, 13, 1.35),
    (182.5, 196, 13, 1.35),
):
    ring(x, y, r, dia)
words(
    "top",
    TOPSRC,
    [
        ("TRM-402", 19.8, 55.5, 7.3, 13.3),
        ("TABLE TOP ROTARY MIXER", 24.4, 55.5, 14.0, 15.8),
        ("0dB", 102.6, 107.6, 20.4, 22.5),
        ("0dB", 162, 167, 20.4, 22.5),
        ("0dB", 221.7, 226.7, 20.4, 22.5),
        ("300Hz", 131, 138.6, 24.1, 26.1),
        ("4000Hz", 189.9, 199.1, 24.1, 26.1),
        ("-∞", 86.5, 93, 62, 63.7),
        ("-∞", 146.3, 152.9, 62, 63.7),
        ("-∞", 206.3, 212.9, 62, 63.7),
        ("+9 dB", 117.5, 125.4, 61.9, 63.9),
        ("+9 dB", 177.4, 185.4, 61.9, 63.9),
        ("+9 dB", 237.2, 245.1, 61.9, 63.9),
        ("BASS", 99.9, 109.7, 65.2, 67.6),
        ("MID", 161.4, 168, 65.2, 67.6),
        ("HIGH", 220.3, 229.2, 65.2, 67.6),
        ("MIC", 27.5, 34.4, 53.5, 56.1),
        ("PHONES", 271.9, 287.9, 53.5, 56.1),
        ("PH 1 / LINE 1", 35.4, 57.2, 84.6, 87.4),
        ("PH 2 / LINE 3", 90.5, 115.2, 84.6, 87.4),
        ("PH 3 / LINE 5", 215, 239.6, 84.6, 87.4),
        ("PH 4 / LINE 7", 270, 295, 84.6, 87.4),
        ("LINE 2", 35.6, 42.4, 89.6, 91.1),
        ("LINE 4", 90.7, 97.6, 89.6, 91.1),
        ("LINE 6", 232.3, 239.2, 89.6, 91.1),
        ("LINE 8", 287.5, 294.3, 89.6, 91.1),
        ("CH 1", 53.4, 61, 96.8, 100),
        ("CH 2", 108.6, 116.8, 96.8, 100),
        ("CH 3", 213.2, 221.4, 96.8, 100),
        ("CH 4", 268.3, 276.6, 96.8, 100),
        ("MIC", 141.6, 147.7, 86.6, 89.2),
        ("ON", 188.6, 193.6, 86.6, 89.2),
        ("0", 155.4, 157, 98.3, 100),
        ("10", 172.8, 174.9, 98.3, 100),
        ("LEVEL", 160, 169.7, 101.4, 103.4),
        ("MASTER", 156.1, 173.3, 140.9, 143.9),
        ("0", 154, 155.9, 137.3, 139.2),
        ("10", 173.6, 176.2, 137.3, 139.2),
        ("BOOTH", 159.6, 170, 174.5, 176.8),
        ("0", 155.4, 157, 171.4, 173.1),
        ("10", 172.8, 174.9, 171.4, 173.1),
        ("POWER", 160.5, 169.2, 184.7, 186.3),
        ("CUE", 135.3, 139.5, 206.5, 208.3),
        ("PGM", 155.5, 160, 206.5, 208.3),
        ("0", 173.1, 174.6, 206.5, 208.3),
        ("10", 190.4, 192.4, 206.5, 208.3),
        ("MIX", 144.8, 149.9, 210.1, 212.2),
        ("LEVEL", 177.7, 187.2, 210.1, 212.2),
        ("SPLIT", 161.8, 168, 201.9, 203.6),
        ("CUE", 161.2, 169, 219, 221.8),
    ],
)
for i, x in enumerate(CH):
    left = i < 2
    words(
        "top",
        TOPSRC,
        [
            ("HIGH", x - 20.1 if left else x + 12.6, x - 12.7 if left else x + 20, 127.1, 129.2),
            ("LOW", x - 20.1 if left else x + 12.6, x - 12.7 if left else x + 20, 162.1, 164.2),
        ],
    )
    for y in (127.1, 162.1):
        words("top", TOPSRC, [("-10", x - 10.4, x - 7.7, y, y + 1.9), ("10", x + 8.1, x + 10.3, y, y + 1.9)])
    words(
        "top",
        TOPSRC,
        [
            ("0", x - 11.0, x - 9.0, 219.3, 221.3),
            ("10", x + 8.6, x + 11.2, 219.3, 221.3),
            ("LEVEL", x - 20.1 if left else x + 10.3, x - 10.5 if left else x + 20, 224.1, 226.2),
        ],
    )
    lines("top", TOPSRC, 0.5, [(x - 10, 225), (x, 225), (x, 221.2)] if left else [(x, 221.2), (x, 225), (x + 9.8, 225)])
    u = LEDX[i]
    lines("top", TOPSRC, 0.7, [(u - 0.1 if left else u + 0.1, 90), (u - 0.1 if left else u + 0.1, 93.5)])
    s_ = 1 if left else -1
    lines(
        "top",
        TOPSRC,
        0.5,
        [(u + s_ * 3.7, 168.9), (u + s_ * 7.5, 168.9), (u + s_ * 7.5, 171.5)],
        [(u + s_ * 7.5, 174.8), (u + s_ * 7.5, 178), (u + s_ * 5.8, 178)],
    )
    words("top", TOPSRC, [("CUE", (37.6, 92.6, 232.6, 287.6)[i], (42.2, 97.2, 237.2, 292.2)[i], 172.3, 174.1)])
for x0, x1, left in ((51, 63.2, True), (106, 118.2, True), (211.8, 224, False), (266.9, 279, False)):
    y0, y1, r = 94.5, 102.4, 3.95
    turn = [(r * math.sin(math.radians(a)), r * (1 - math.cos(math.radians(a)))) for a in range(0, 181, 15)]
    pts = (
        [(x1, y0)] + [(x0 + r - a, y0 + b) for a, b in turn] + [(x1, y1), (x1, y0)]
        if left
        else [(x0, y0)] + [(x1 - r + a, y0 + b) for a, b in turn] + [(x0, y1), (x0, y0)]
    )
    lines("top", TOPSRC, 0.5, [(round(a, 2), round(b, 2)) for a, b in pts])
lines("top", TOPSRC, 0.6, *[[(x, 103.9), (x, 178.5)] for x in (63, 118, 211.8, 266.9)])
lines("top", TOPSRC, 0.6, [(186, 89.7), (186, 92.8)], [(165, 204), (165, 206.8)])
for x0, x1 in ((34.9, 43.1), (90, 98.3), (231.6, 239.9), (286.8, 295)):
    P.print("printed_frame", [x0, 88.8, x1, 91.8], TOPSRC, line_mm=0.25, corner_r=0.1, color=INK)
lines(
    "top",
    TOPSRC,
    0.5,
    [(107.9, 21.6), (121.5, 21.6), (125, 22.4), (128, 25), (130, 29), (132.5, 37), (134.7, 45.3), (138.3, 58.3)],
    [(161.6, 21.6), (147.5, 21.6), (144, 22.5), (141.2, 25), (139.2, 29), (137, 37), (134.7, 45.3), (131.2, 58.3)],
    [(167.5, 21.6), (181.5, 21.6), (185, 22.4), (188, 25), (190, 29), (192, 36), (194.2, 45.3), (197.9, 58.2)],
    [(221.2, 21.6), (207, 21.6), (203.7, 22.3), (200.7, 25), (198.7, 29), (196.5, 37), (194.2, 45.3), (190.6, 58.2)],
)
for k, text in enumerate(METER):
    long = 1.05 * len(text.replace("1", "")) + 0.55 * text.count("1")
    y = 108.2 + 5.5 * k
    words(
        "top",
        TOPSRC,
        [(text, round(140.6 - long, 2), 140.6, y - 0.75, y + 0.75), (text, 189.6, round(189.6 + long, 2), y - 0.75, y + 0.75)],
    )
P.brand([262.3, 7.8, 311, 15.7], TOPSRC, "maker logo with its capsule and sign")

words(
    "front",
    FRONTSRC,
    [
        ("TRM-402", 11.7, 47.2, 17.5, 23.4),
        ("TABLE TOP ROTARY MIXER", 16.3, 47.2, 24.1, 26.0),
        ("MIC", 26, 32.6, 38, 40.8),
        ("PHONES", 266, 281.3, 48, 50.7),
    ],
)
P.brand([249.9, h - 25.7, 298.4, h - 18.1], FRONTSRC, "maker logo with its capsule and sign", face="front")
for x0, x1 in ((1.0, 10.3), (w - 10.3, w - 1.0)):
    for face in ("front", "rear"):
        P.print("recess", [x0, h - 4.3, x1, h - 2.2], "REAR+FRONT_HIGH", face=face, corner_r=0.2)

words(
    "rear",
    REARSRC,
    [
        ("TRM-402", 286.7, 324.7, 15.7, 21.7),
        ("TABLE TOP ROTARY MIXER", 286.9, 313.2, 22.2, 23.8),
        ("AC IN", 302.6, 309.8, 33.2, 35.3),
        ("POWER", 273, 283.6, 39.8, 42.2),
        ("T2A /250V • 100-240V, 50/60Hz AC~", 289.4, 321.5, 74.2, 75.6),
        ("MASTER", 176.7, 189, 15.9, 18.0),
        ("R", 175.8, 177.6, 19.7, 21.7),
        ("L", 151, 152.4, 19.7, 21.7),
        ("BOOTH", 179.2, 189, 74.4, 76.7),
        ("REC", 113, 118.8, 74.4, 76.7),
        ("R", 137.5, 139.3, 51.4, 53.4),
        ("L", 137.8, 139.2, 65.4, 67.4),
        ("R", 129.4, 131.2, 26, 28),
        ("L", 115.3, 116.7, 26, 28),
        ("PH 4 / LINE 7", 234.9, 248.3, 74, 75.8),
        ("LINE 8", 224.2, 230.7, 74, 75.8),
        ("PH 3 / LINE 5", 206.7, 220, 74, 75.8),
        ("LINE 6", 196, 202.7, 74, 75.8),
        ("LINE 4", 99, 105.4, 74, 75.8),
        ("PH 2 / LINE 3", 81.6, 94.8, 74, 75.8),
        ("LINE 2", 71, 77.3, 74, 75.8),
        ("PH 1 / LINE 1", 54.3, 65.8, 74, 75.8),
    ],
)
for x in (234.3, 206.3, 95.3, 67.3):
    words("rear", REARSRC, [("R", x - 0.9, x + 0.9, 51.5, 53.5), ("L", x - 0.7, x + 0.7, 65.7, 67.7)])
for xt, xs in ((241.4, 227.5), (213.4, 199.4), (88.2, 102.2), (60.0, 74.2)):
    words(
        "rear",
        REARSRC,
        [
            ("PH SENS", xt - 4.7, xt + 4.8, 25.4, 27.3),
            ("MAX", xt + 1.9, xt + 6.6, 28, 29.7),
            ("MIN", xt - 5.4, xt - 1.6, 28, 29.7),
            ("PH / LINE", xs - 4.8, xs + 4.9, 28, 29.7),
        ],
    )
    for k in range(11):
        a = math.radians(30 + 30 * k)
        lines(
            "rear",
            REARSRC,
            0.35,
            [(xt + 3.9 * math.sin(a), 35 - 3.9 * math.cos(a)), (xt + 4.9 * math.sin(a), 35 - 4.9 * math.cos(a))],
        )
    lines("rear", REARSRC, 0.35, [(xs, 39.8), (xs, 42.7), (xt, 42.7), (xt, 45.3)])
P.print("printed_box", [49.8, h - 13.9, 251.7, h - 9.4], REARSRC, face="rear", color=INK)
P.print("printed_frame", [49.8, h - 78.6, 251.7, h - 9.4], REARSRC, face="rear", line_mm=0.45, corner_r=5, color=INK)
for text, x0, x1 in (
    ("CH 4", 231.5, 237.6),
    ("CH 3", 203.6, 209.7),
    ("OUTPUT", 143.9, 155.7),
    ("CH 2", 92, 98.1),
    ("CH 1", 64.5, 69.8),
):
    P.text(text, [x0, round(h - 13.0, 2), x1, round(h - 10.6, 2)], REARSRC, face="rear", color="#141517")
lines(
    "rear",
    REARSRC,
    0.4,
    [(220.6, 13.9), (220.6, 72)],
    [(81.3, 13.9), (81.3, 72)],
    [(191, 13.9), (191, 78.6)],
    [(108.8, 13.9), (108.8, 78.6)],
    [(137.4, 47.9), (189.9, 47.9)],
    [(108.8, 43.8), (118.9, 43.8), (121.7, 45), (122.9, 47.8), (122.9, 78.6)],
)
for x in (227.4, 199.4, 102.2, 74.2):
    P.print("printed_frame", [x - 3.4, h - 22.2, x + 3.4, h - 15.4], REARSRC, face="rear", line_mm=0.35, corner_r=3.4, color=INK)
    lines(
        "rear",
        REARSRC,
        0.35,
        [(x, 16.2), (x, 19.0)],
        [(x - 2.4, 19.0), (x + 2.4, 19.0)],
        [(x - 1.6, 20.1), (x + 1.6, 20.1)],
        [(x - 0.8, 21.2), (x + 0.8, 21.2)],
    )
P.print("printed_frame", [110.3, h - 19.2, 146.7, h - 15.4], REARSRC, face="rear", line_mm=0.3, corner_r=0.1, color=INK)
P.brand([286.0, h - 13.9, 325.0, h - 6.4], REARSRC, "maker logo with its capsule and sign", face="rear")

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------------
P.check("case width, mean of six photos", 329.9, 330, "SPEC", 0.5)
P.check("large knob, skirt over two photos", 33.45, 33.5, "S_KNOB_L", 1.0)
P.check("medium knob, skirt over two photos", 26.45, 26.5, "S_KNOB_M", 1.0)
P.check("small knob, skirt over two photos", 22.45, 22.5, "S_KNOB_S", 1.0)
P.check("height with feet and knobs: desk to the top of the large knobs", 104.5, 107, "SPEC", 3.0)
P.check("depth with the ground terminals and RCA sockets behind the wall", 242.2, 247, "SPEC", 3.0)
for key, number in (
    ("TOP", "83"),
    ("FRONT", "98"),
    ("REAR", "93"),
    ("FRONT_HIGH", "63"),
    ("REAR_HIGH", "68"),
    ("ANGLE_R", "48"),
    ("ANGLE_L", "53"),
    ("NEAR_MID", "73"),
    ("NEAR_ISO", "78"),
    ("NEAR_CH", "58"),
):
    P.camera_file(
        key,
        f"work/cam-{number}.json",
        name=f"Thomann photo {number}",
        note="plain pinhole; the photographed unit has its printing 0.9 mm further left than its openings, so printed lines of the packet lie that much to the right of the photo",
    )
P.gaps = [
    "Inside: no picture of an opened unit was found (maker's spare part pages, shops, tests, forums, repair sites and videos searched). The maker's photos of the bare boards show the parts behind the openings; the inside of the case is not measured.",
    "Left and right end: both ends are plain folded steel with two threaded holes each; they are measured from the angled shop photos 48 and 53, and an owner's photos show both ends straight on.",
    "Bottom: one shop photo (88) shows it from below; the text on the black type sticker is not copied.",
    "Published depth 247 mm: front wall to rear wall is 235, and the longest pieces behind the wall end 7 mm behind it, so photos give 242. The maker's drawing of the sister TRM-422 counts the sockets and front knobs in the published depth; 247 is not reproduced and may include a plug or be rounded up.",
    "Published height 107 mm counts the feet and the knobs: the photos give 104.5 to the top of the large knobs, the sister drawing mounts the same knob 1.5 mm higher (106).",
    "The white printing of the photographed unit sits 0.9 mm further left than the openings (bare spare plate: 0.2 to 0.45 mm). The packet uses the intended place of the maker's artwork: every ring of dots round the middle of its knob.",
]
P.brief = dict(
    summary="Black steel table-top rotary mixer with 20 glossy fluted knobs with aluminium discs, two rows of 12 LEDs, white printing and a full rear panel.",
    start_from="Omnitronic TRM-202 MK3 and TRM-422 share the knobs, caps, sockets and the case shape.",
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
