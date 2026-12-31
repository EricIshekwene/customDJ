"""Omnitronic TRM-422 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Places and sizes come from the maker's own dimension drawing (a vector CAD drawing, read with vec.py at 0.83992 mm per point; the case is
410.0 x 270.0 in it). Printing, colours and the true shape of knobs, caps, levers and sockets come from the 3,000 px Thomann photos, whose
cameras were solved from the printed scale dots. x runs from the left edge as seen from the front, also for the rear wall; y from the rear
edge; z from the desk."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "omnitronic-trm-422"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
MAKER = "https://www.steinigke.de/en/mpn10355931-omnitronic-trm-422-4-channel-rotary-mixer.html"
SHOP = "https://www.thomann.de/be/omnitronic_trm_422.htm"
TEST = "https://www.bonedo.de/artikel/omnitronic-trm-422-4-kanal-rotary-dj-mixer-test/"
P.source(
    "DIM", "Masse--.pdf", page=1, title="Maker's dimension drawing: top, front and rear as vector CAD lines", tag="drw", tol=0.1
)
P.source("SPEC", url=MAKER, title="Maker's product page: size, weight, sockets, spare parts, accessories", kind="page")
P.source(
    "SHEET", "mpn10355931-omnitronic-trm-422-4-channel-rotary-mixer.pdf", page=2, title="Maker's data sheet: size, weight, power"
)
P.source("MANUAL", "rotary-mixer-de_en.p.pdf", page=22, title="User manual: controls, sockets and technical data")
P.source("SHOP", url=SHOP, title="Thomann product page: size and weight", kind="page")
P.source("TEST", url=TEST, title="bonedo review: photos and handling", kind="page")
for key, number, title in (
    ("TOP", "17056513", "straight from above"),
    ("FRONT", "17056528", "straight front"),
    ("REAR", "17056503", "straight rear"),
    ("BOTTOM", "17056508", "from below"),
    ("ANGLE_L", "17056543", "from the front left, left end"),
    ("ANGLE_R", "17056548", "from the front right, right end"),
    ("FRONT_HIGH", "17056533", "front from above"),
    ("REAR_HIGH", "17056538", "rear from above"),
    ("NEAR_CH", "17056518", "close-up from the front right, channels"),
    ("NEAR_MIC", "17056523", "close-up, microphone strip and channels"),
):
    P.source(key, f"thomann_{number}.jpg", title=f"Thomann studio photo, {title}", tag="photo", tol=0.15)
P.source(
    "BOX",
    "static-thomann_18839303_800.jpg",
    title="Thomann photo: mixer with everything that is in the box",
    tag="photo",
    tol=1.0,
)
P.source("B_FRONT", "bonedo_01_Omnitronic_TRM-422.jpg", title="bonedo review photo, whole unit", tag="photo", tol=0.3)
for key, n, title in (
    ("B_TOP", "06", "straight from above"),
    ("B_FRONT_S", "07", "front wall straight on"),
    ("B_LEFT", "08", "left end wall straight on"),
    ("B_BOTTOM", "09", "underside"),
    ("B_RIGHT", "10", "right end wall straight on"),
    ("B_CUE", "11", "CUE field, toggles and caps from above"),
    ("B_FADER", "12", "isolator knobs and crossfader from above"),
    ("B_REAR", "13", "rear wall from a little above"),
    ("B_EQ", "16", "channel knobs from above"),
    ("B_FILTER", "17", "filter section"),
    ("B_RCA", "19", "channel sockets on the rear wall"),
    ("B_AUX", "21", "AUX socket and lit meters"),
):
    P.source(key, f"bonedo_{n}_Omnitronic_TRM-422-1024x602.jpg", title=f"bonedo review photo, {title}", tag="photo", tol=0.4)
P.source(
    "B_BOX", "bonedo_66_Omnitronic_TRM-422.jpg", title="bonedo review photo, everything that is in the box", tag="photo", tol=1.0
)
for key, name, title in (
    ("M_TOP", "steinigke_zip_10355931d.jpg", "straight from above (early unit)"),
    ("M_REAR", "steinigke_zip_10355931c.jpg", "straight rear (early unit)"),
    ("M_ANGLE", "steinigke_zip_10355931a.jpg", "from the front (early unit)"),
):
    P.source(key, name, title=f"Maker photo, {title}", tag="photo", tol=0.3)
for key, name, title in (
    ("S_KNOB_L", "e6509489a.jpg", "Maker's spare E6509489: large knob, 33.5 mm"),
    ("S_KNOB_M", "e6509078a.jpg", "Maker's spare E6509078: medium knob, 26.5 mm"),
    ("S_KNOB_S", "e6509488a.jpg", "Maker's spare E6509488: small knob, 22.5 mm"),
    ("S_CAP", "e6519788a.jpg", "Maker's spare E6519788: cap of the FILTER and CUE push switches"),
    ("S_FADER", "e6519784a.jpg", "Maker's spare E6519784: crossfader, 45 mm travel"),
    ("S_TOGGLE3", "e6519786a.jpg", "Maker's spare E6519786: toggle switch crossfader assign, 3 positions"),
    ("S_TOGGLE2", "e6519787a.jpg", "Maker's spare E6519787: toggle switch input, 2 positions"),
    ("S_SLOPE", "e6519783a.jpg", "Maker's spare E6519783: crossfader slope pot"),
    ("S_PHONES", "e6510228a.jpg", "Maker's spare E6510228: headphone board with the 6.3 mm and 3.5 mm sockets"),
    ("S_CHANNEL", "e6519770a.jpg", "Maker's spare E6519770: channel board with sockets, pots, LEDs and switches"),
    ("S_FILTER", "e6519771a.jpg", "Maker's spare E6519771: filter board"),
    ("S_MASTER", "e6519772a.jpg", "Maker's spare E6519772: master board with meter LEDs and output sockets"),
    ("S_MIC", "e6519773a.jpg", "Maker's spare E6519773: microphone board with the XLR sockets"),
    ("S_LEVEL", "e6519774a.jpg", "Maker's spare E6519774: level board"),
    ("S_ISO", "e6519775a.jpg", "Maker's spare E6519775: isolator board"),
    ("S_SWITCH", "e0054062a.jpg", "Maker's spare E0054062: phono / line push switch"),
):
    P.source(key, f"steinigke_{name}", title=title, tag="photo", tol=0.3)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W = pub(410, "SPEC", "case width; the drawing is 410.0 wide as well")
D = drw(270, "DIM", "front wall to rear wall, without sockets; written in the drawing", 0.1)
FOOT = drw(6.0, "DIM", "case bottom to desk", 0.2)
H = drw(
    88.0,
    "DIM",
    "feet 6.0 + case 82.0 up to the face of the top plate (the label says 80, the lines are 82.0; photos give 81.3 to 81.5)",
    0.3,
)
PLATE = drw(2.0, "DIM", "thickness of the top plate", 0.1)
w, d, h, foot, plate = float(W), float(D), float(H), float(FOOT), float(PLATE)
P.identity = dict(
    brand="Omnitronic",
    model="TRM-422",
    maker="Steinigke Showtechnic GmbH",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=tp(2022, "TEST", "review and shop photos of 2022"),
    status="current",
    colours=["black"],
)
FEET = dict(rear_left=(35, 35), rear_right=(375, 35), front_left=(35, 240), front_right=(395, 255))
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(3.0, "DIM", "corners of the top plate", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=pub(285, "SPEC", "with sockets and slope knob"),
        height_mm=pub(105, "SPEC", "with feet and knobs"),
        weight_kg=pub(5.99, "SHEET", "data sheet; the manual says 5.7 kg"),
    ),
    measured=dict(
        case_height_mm=drw(82.0, "DIM", "case bottom to the face of the top plate", 0.2),
        depth_with_sockets_mm=drw(
            283.8, "DIM", "RCA sockets 7.3 behind the rear wall, slope knob 6.5 in front of the front wall", 0.3
        ),
        height_with_knobs_mm=photo(104.8, "ANGLE_L+NEAR_CH", "desk to the top of the large knobs; 106.0 in the drawing", 0.4),
    ),
    feet=dict(count=4, dia_mm=20.0, centres_mm=[list(v) for v in FEET.values()]),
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
    dict(part="top plate", material="steel plate, 2 mm", finish="black, satin, white screen print", color="#161718", src="TOP"),
]
P.specs = dict(
    power="100-240 V AC, 50/60 Hz, 24 W",
    weight_kg=5.99,
    isolator="3 bands, 300 Hz and 4000 Hz, off to +9 dB",
    crossfader_travel_mm=45,
)
P.io = [
    dict(panel="top", what="AUX input 3.5 mm", count=1),
    dict(panel="front", what="headphones 6.3 mm and 3.5 mm", count=2),
    dict(panel="rear", what="RCA stereo per channel: phono / line, timecode output, line", count=12),
    dict(panel="rear", what="RCA stereo: master, booth, record, insert send, insert return", count=5),
    dict(panel="rear", what="XLR outputs: master L/R, booth L/R", count=4),
    dict(panel="rear", what="XLR microphone inputs", count=2),
    dict(panel="rear", what="6.3 mm jacks: external effect in and out", count=2),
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


def ringpart(r_in, r_out, z0, z1, soft=0.3):
    """a turned ring with a hole, its front edges broken by `soft`"""
    return [[r_in, z0], [r_out, z0], [r_out, z1 - soft], [r_out - soft, z1], [r_in + soft, z1], [r_in, z1 - soft], [r_in, z0]]


ph = lambda v, src, how=None, tol=0.15: photo(v, src, how, tol)
cad = lambda v, how=None, tol=0.1: drw(v, "DIM", how, tol)
at = lambda a, b, tol=0.1: (cad(a, None, tol), cad(b, None, tol))
BLACK, WHITE, NICKEL, GOLD, HOLE, INK = "#0d0d0f", "#eceded", "#c9cbce", "#c9a24a", "#050506", "#e9eaec"

# ---- 3. pieces -------------------------------------------------------------------------------------------------------------------
CHX = (77.5, 122.5, 167.5, 212.5)
RCA_CH = [(x0 + 45 * k, z) for k in range(4) for x0 in (71.5, 85.5) for z in (64.3, 50.3, 36.3)]
RCA_REC = [(x, z) for z in (70.5, 50.5, 30.5) for x in (240.5, 254.5)]
RCA_OUT = [(297, z) for z in (72, 58, 43, 29)]
XLR_M = dict(master_r=(335, 65), master_l=(335, 40), booth_r=(276, 65), booth_l=(276, 36))
XLR_F = dict(mic_1=(30, 61.2), mic_2=(30, 36.2))

SHEET, R_SIDE, R_END, R_LOW = 1.0, 1.8, 1.8, 1.8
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


flip = lambda pts: [[-x, z] for x, z in pts][::-1]
hx, hy = w / 2, d / 2


def cut_wall(face, x, z, size, r=0.0):
    """an opening in the front or rear wall, z above the desk: size = diameter, or (width, height)"""
    s = 1 if face == "front" else -1
    shape = dict(cyl=[size, 4]) if isinstance(size, (int, float)) else dict(box=[size[0], size[1], 4], r=r)
    return dict(**shape, at=[round(x - hx, 2), s * (hy + 1), round(z, 2)], axis=[0, -s, 0], cut=True)


def corners(face):
    """the joints at both ends of the front and rear wall: notch under the top plate and the slit beside the end wall"""
    s, out = 1 if face == "front" else -1, []
    for e in (-1, 1):
        out += [
            dict(box=[9.0, 14, 1.8], at=[e * (hx - 5.5), s * (hy - 4), 84.2], cut=True),
            dict(
                pts=[
                    [e * v, z]
                    for v, z in (
                        (hx - 0.9, 18.2),
                        (hx - 1.0, 18.2),
                        (hx - 1.9, 19.2),
                        (hx - 1.9, 72.8),
                        (hx - 1.0, 73.8),
                        (hx - 0.9, 73.8),
                    )
                ],
                d=4,
                at=[0, s * hy, 0],
                cut=True,
            ),
        ]
    return out


END = folded(hy, 10.0, R_END)
CASE = [
    dict(box=[w - 2 * R_LOW, d - 2 * R_LOW, SHEET], at=[0, 0, foot]),
    dict(pts=flip(END), d=w - 2 * SHEET, turn=90),
    *[cut_wall("rear", x, z, 11.4) for x, z in RCA_CH],
    *[cut_wall("rear", x, z, 10.0) for x, z in RCA_REC + RCA_OUT],
    *[cut_wall("rear", x, z, 21.0) for x, z in XLR_M.values()],
    *[cut_wall("rear", x, z, 22.4) for x, z in XLR_F.values()],
    *[cut_wall("rear", 70.8 + 45 * k, 75.8, 7.5) for k in range(4)],
    *[cut_wall("rear", 78.5 + 45 * k, 19.5, 4.0) for k in range(4)],
    *[cut_wall("rear", 370.5, z, 9.6) for z in (72, 55)],
    cut_wall("rear", 361, 23.9, (13.0, 19.0), 0.5),
    cut_wall("rear", 390, 27.9, (27.0, 31.0), 1.0),
    *corners("rear"),
    dict(pts=END, d=w - 2 * SHEET, turn=90),
    cut_wall("front", 45.4, 26, 6.6),
    cut_wall("front", 62, 26, 9.5),
    cut_wall("front", 316, 51, 11.0),
    *corners("front"),
    dict(pts=folded(hx, 10.0, R_SIDE), d=d),
    dict(pts=flip(folded(hx, 10.0, R_SIDE)), d=d),
]
P.part(
    "case",
    "Case: folded steel sheet, bottom and four walls",
    "chassis",
    dict(w=W, d=D, h=cad(80.0, "case bottom to the underside of the top plate", 0.2)),
    look=dict(type="chassis"),
    dims=dict(
        sheet=cad(1.0, "edge of the end walls, seen at both ends of the front and rear wall"),
        bend_r_low=cad(1.8, "lower edges", 0.2),
        bend_r_top=cad(1.8, "upper edges", 0.2),
        notch_w=cad(10.0, "dark notch under the top plate at each end of the front and rear wall, x 0 to 10", 0.2),
        notch_h=cad(1.8, "z 84.2 to 86.0", 0.2),
        slit_h=cad(54.4, "slit between the end wall and the front or rear wall, z 18.8 to 73.2", 0.3),
        slit_w=ph(0.9, "FRONT+ANGLE_L+ANGLE_R", "x 1.0 to 1.9; the drawing opens it to 3.0", 0.3),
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
        c="drw",
        src="DIM",
        tol=0.2,
    ),
    material="steel sheet, 1 mm",
    colour="#17181a",
    finish="black powder coat, fine grain, half matt",
    detail=[
        "The end walls run over the whole depth and turn round the corner by about 1 mm; front and rear wall stand between them, so a joint line shows 1.0 mm from each end.",
        "The middle of that joint is an open dark slit from z 18.8 to 73.2.",
        "Below the top plate a dark notch of 10 x 1.8 mm shows at each upper corner of the front and the rear.",
        "Five threaded holes in each end wall: see end_hole.",
    ],
    refs=[
        ("DIM", "outline from the front and the rear"),
        ("ANGLE_L", "front and left end, joint and notch"),
        ("ANGLE_R", "front and right end"),
        ("REAR", "rear wall"),
        ("BOTTOM", "underside"),
    ],
    build=[
        "Bend the bottom and four walls out of 1 mm sheet with the radii given; leave the slits open at the corners.",
        "Cut the openings of the front and the rear wall.",
        "Add the grain of the paint as a fine bump map (grain about 0.5 mm, very low).",
    ],
    unknown=["inside of the case"],
)
P.part(
    "top_cover",
    "Top cover: printed steel plate",
    "plate",
    dict(w=W, d=D, h=PLATE),
    look=dict(type="plate"),
    dims=dict(corner_r=cad(3.0, None, 0.3)),
    material="steel plate",
    colour="#161718",
    finish="black, satin with a very fine grain; white screen print",
    detail=[
        "The ten plate screws and the two crossfader screws sit in pressed dimples about 8 mm wide.",
        "On the photographed unit the whole print sits 0.12 mm left of the holes and is turned by 0.12 degrees; this packet uses the intended place.",
    ],
    refs=[
        ("DIM", "outline and every opening"),
        ("TOP", "outline and printing"),
        ("FRONT_HIGH", "edge and corners"),
        ("B_FRONT", "surface in room light"),
    ],
    build=[
        "Cut one opening for every control, light, socket and screw.",
        "Press the dimples of the screws.",
        "Print the white artwork on it.",
        "Break the upper edge by 0.3 mm.",
    ],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=cad(20.0, "at the case", 0.2), h=FOOT),
    look=dict(type="foot"),
    dims=dict(ground_dia=ph(19.2, "BOTTOM+FRONT", "at the desk", 0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [4.5, 6.0],
                    [10.0, 6.0],
                    [9.6, 0.25],
                    [9.35, 0],
                    [8.0, 0],
                    [8.0, 0.4],
                    [7.6, 0.4],
                    [7.6, 0],
                    [6.2, 0],
                    [6.2, 0.4],
                    [5.8, 0.4],
                    [5.8, 0],
                    [4.65, 0],
                    [4.5, 0.15],
                    [4.5, 6.0],
                ]
            ),
            dict(cyl=[9.2, 1.0], at=[0, 0, 5.0], colour="#050506"),
            dict(rz=[[0, 6.0], [3.2, 6.0], [3.1, 1.4], [2.7, 0.95], [1.6, 1.05], [0, 1.15]]),
        ],
        base="desk",
        c="photo",
        src="BOTTOM+DIM",
        tol=0.4,
    ),
    material="rubber with a plastic push-in pin",
    colour="#101011",
    finish="matt; the pin half gloss",
    detail=["Two ring grooves in the underside.", "The foot is held by a push-in pin with a dished end."],
    refs=[("BOTTOM", "four feet from below"), ("DIM", "side outline"), ("FRONT", "side outline")],
    build=["Turn the cone with its two grooves and the hole.", "Stand the pin in the hole."],
    unknown=["depth of the grooves"],
)


def knob(id, name, number, dia, skirt, foot_z, top, ridge, low, rho, disc, sunk, hole, edge, src, page, title, drawn):
    """skirt = [lower edge, upper edge] of the flange, foot_z = where the fluted body meets it, top = upper face; all above the plate"""
    r = dia / 2
    lip = top - sunk
    solids = [
        dict(
            rz=[
                [0, skirt[0]],
                [r - 0.15, skirt[0]],
                [r, skirt[0] + 0.15],
                [r - 0.03, skirt[1] - 0.2],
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
        dict(
            box=[1.05, round(r - ridge[1], 2), 0.3], at=[0, round(-(r + ridge[1]) / 2, 2), round(foot_z - 0.32, 2)], colour=WHITE
        ),
        dict(cyl=[3.6, 3.0], at=[0, round(low - 1.2, 2), hole], axis=[0, 1, 0], cut=True),
        dict(cyl=[3.3, 1.2], at=[0, round(low - 2.6, 2), hole], axis=[0, 1, 0], colour="#a98d55", metal=True),
        dict(cyl=[6.0, round(skirt[0] + 0.2, 2)], at=[0, 0, 0], colour="#8d9094", metal=True),
    ]
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=pub(dia, src, "listed diameter of the spare part = the skirt; the drawing has the same"),
            h=ph(top, "NEAR_CH+NEAR_MIC+ANGLE_L", "upper face above the plate", 0.3),
            top_dia=ph(2 * disc, "TOP+NEAR_CH", "aluminium disc"),
        ),
        look=dict(type="knob", style="knob_pointer fluted", cap_color="#d9dadb", body_color=BLACK, ribs=7),
        dims=dict(
            body_dia=ph(2 * ridge[1], "NEAR_CH+DIM", "over two ridges, at the foot", 0.3),
            body_dia_top=ph(2 * ridge[0], "NEAR_CH+DIM", "over two ridges, at the top", 0.3),
            flute_bottom_r=ph(low, "TOP+NEAR_CH", "from the axis to the bottom of a flute", 0.3),
            flute_r=ph(rho, "TOP+NEAR_CH", "round of a flute", 0.5),
            skirt_low=ph(skirt[0], "NEAR_CH", "lower edge of the skirt above the plate", 0.4),
            skirt_up=ph(skirt[1], "NEAR_CH", "upper edge of the skirt", 0.4),
            body_foot=ph(foot_z, "NEAR_CH", "where the fluted body meets the skirt", 0.4),
            disc_below_rim=ph(sunk, "NEAR_CH", "the disc lies a little lower than the black rim", 0.2),
            pointer_w=ph(1.05, "TOP+NEAR_CH", "white line"),
            set_screw_z=ph(hole, "NEAR_CH", "middle of the set screw above the plate", 0.4),
            opening_dia=est(8.0, "hole for the shaft, hidden by the knob; 8.0 in the sister TRM-402", 0.5),
            drawn_height=cad(drawn, "upper face above the plate in the drawing: the real knob is pushed on further", 0.1),
        ),
        profile=dict(kind="solids", solids=solids, base="face of the top plate", c="photo", src="NEAR_CH+TOP+DIM", tol=0.3),
        material="hard plastic with a spun aluminium disc",
        colour=BLACK,
        finish="body high gloss black; disc bright aluminium with fine turned rings",
        detail=[
            "7 ridges and 7 round flutes, 51.4 degrees apart; a ridge at the pointer, a flute opposite.",
            "A white line runs from the disc over one ridge, down its side and over the skirt.",
            "The slotted brass set screw sits in the flute opposite the line.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=ph(300, "TOP", "from the first to the last printed dot", 3)),
        mount="round 6 mm shaft, held by the set screw",
        refs=[
            (src, "the piece on its own"),
            ("NEAR_CH", "ridges, disc, skirt and line close up"),
            ("TOP", "from above"),
            ("DIM", "outline from above, front and rear"),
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
    16.75,
    (15.25, 15.6),
    13.2,
    4.5,
    11.3,
    0.25,
    8.7,
    0.35,
    "S_KNOB_L",
    PARTS + "e6509489-knopf-poti-trm-202mk3-schwarz-innen-silber-335mm-gross.html",
    "large knob, 33.5 mm",
    18.0,
)
knob(
    "knob_medium",
    "Medium knob (channel LEVEL)",
    "E6509078",
    26.5,
    (1.45, 2.8),
    3.6,
    16.7,
    (11.85, 12.15),
    10.4,
    4.3,
    7.77,
    0.4,
    7.3,
    0.6,
    "S_KNOB_M",
    PARTS + "e6509078-knopf-poti-iso-23d-dj-isolator-schwarz-innen-silber-265mm-mittel.html",
    "medium knob, 26.5 mm",
    17.3,
)
knob(
    "knob_small",
    "Small knob (GAIN, HIGH, MID, LOW, VOL, MIX, MASTER, BOOTH, RES, FQ)",
    "E6509488",
    22.5,
    (3.2, 5.1),
    5.5,
    15.9,
    (9.25, 9.4),
    8.0,
    3.5,
    6.07,
    0.3,
    9.2,
    0.35,
    "S_KNOB_S",
    PARTS + "e6509488-knopf-poti-trm-202mk3-schwarz-innen-silber-225mm-klein.html",
    "small knob, 22.5 mm",
    15.5,
)


def cap(id, name, dia, top_d, high, pressed, hole, shape, finish, refs, build):
    P.part(
        id,
        name,
        "button",
        dict(dia=cad(dia, "widest"), h=ph(high, "NEAR_CH+FRONT_HIGH", "above the plate, not pressed", 0.4)),
        look=dict(type="button", style="round cap", cap_color="#111113"),
        dims=dict(
            top_dia=cad(top_d, "flat end inside the rounded edge"),
            h_pressed=ph(pressed, "NEAR_CH", "locked position", 0.5),
            opening_dia=cad(hole, "hole in the plate"),
        ),
        profile=dict(kind="turned", rz=shape, base="face of the top plate", c="photo", src="NEAR_CH+DIM", tol=0.3),
        material="plastic",
        colour="#111113",
        finish=finish,
        motion=dict(
            kind="press", axis="z", travel_mm=est(round(high - pressed, 2), "usual stroke of a locking push switch", 0.8)
        ),
        mount="pushed on the post of the switch",
        refs=refs,
        build=build,
    )


cap(
    "cap_small",
    "Small push cap (FILTER, CUE, SPLIT, MAIN BUS INSERT)",
    6.2,
    5.67,
    5.4,
    3.9,
    6.5,
    [[0, -1.5], [3.0, -1.5], [3.0, 0], [3.0, 1.2], [3.1, 1.6], [3.1, 4.6], [3.0, 5.0], [2.8, 5.25], [2.4, 5.4], [0, 5.4]],
    "gloss, flat end with a rounded edge",
    [("NEAR_CH", "caps in place"), ("S_CAP", "the cap on its own"), ("FRONT_HIGH", "side outline"), ("DIM", "diameters")],
    ["Turn the outline."],
)
P.spare(
    "cap_small",
    "E6519788",
    "https://media.steinigke.de/images/71600/19/e6519788a.jpg",
    PARTS + "e6519788-knopf-filter-cue-trm-422-sw.html",
    "cap of the FILTER and CUE push switches",
)
cap(
    "cap_large",
    "Large push cap (AUX ENABLE, METER SELECT)",
    7.0,
    6.0,
    3.1,
    1.6,
    7.5,
    [[0, -1.5], [3.5, -1.5], [3.5, 2.6], [3.35, 2.9], [3.0, 3.1], [0, 3.1]],
    "satin, flat end with a small chamfer",
    [("TOP", "from above"), ("ANGLE_L", "in place"), ("DIM", "diameters and height")],
    ["Turn the outline."],
)


def lever(lean, long, foot_z=0.4):
    """bat lever that leans to its own left (-x)"""
    a = math.radians(lean)
    ax = [round(-math.sin(a), 4), 0, round(math.cos(a), 4)]
    return dict(
        rz=[
            [0, 0],
            [0.8, 0],
            [0.85, 0.6],
            [1.0, 2.2],
            [1.22, long - 1.4],
            [1.25, long - 0.5],
            [1.1, long - 0.15],
            [0.8, long],
            [0, long],
        ],
        at=[0, 0, foot_z],
        axis=ax,
        colour="#bdb7ab",
        metal=True,
    )


P.part(
    "toggle",
    "Toggle switch: nickel bat lever in a threaded bush",
    "lever",
    dict(
        dia=cad(6.0, "bush", 0.2),
        h=ph(7.6, "ANGLE_R+NEAR_CH+FRONT_HIGH", "end of the leaning lever above the plate; 7.0 in the drawing", 0.6),
    ),
    look=dict(type="switch", style="toggle"),
    dims=dict(
        opening_dia=cad(6.5, "hole in the plate", 0.2),
        lever_dia_tip=cad(2.67, "ball end in the drawing; the real lever ends flat, 2.5 wide", 0.2),
        lever_dia_foot=cad(1.6, None, 0.2),
        lever_lean_deg=cad(28, "to each side of upright", 3),
        bush_above_plate=cad(0.5, "bush stands this much over the face", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[2.35, -1.5], [3.0, -1.5], [3.0, 0.3], [2.85, 0.5], [2.5, 0.5], [2.35, 0.3], [2.35, -1.5]],
                colour="#c4bfb4",
                metal=True,
            ),
            dict(cyl=[4.7, 0.4], at=[0, 0, -1.2], colour="#3b3732", metal=True),
            dict(ball=3.0, at=[0, 0, -0.9], colour="#8f897d", metal=True),
            lever(24, 7.6, 0.0),
        ],
        base="face of the top plate",
        c="photo",
        src="NEAR_CH+ANGLE_R+DIM",
        tol=0.4,
    ),
    material="nickel-plated brass",
    colour="#bdb7ab",
    finish="bright nickel",
    detail=[
        "The lever is thin at its foot and widest at its end, which is cut flat with a small chamfer.",
        "2 positions at the inputs, ON AIR and ENGAGE, 3 positions at A / THRU / B and HP / BP / LP; the switches look the same.",
    ],
    motion=dict(kind="tilt", axis="y", angle_deg=cad(28, "to each side; upright in the middle position", 4)),
    refs=[
        ("S_TOGGLE3", "3-position switch on its own"),
        ("S_TOGGLE2", "2-position switch on its own"),
        ("NEAR_CH", "levers from the side"),
        ("ANGLE_R", "lever and bush close up"),
        ("DIM", "outline from above and from the rear"),
    ],
    build=[
        "Turn the bush ring and set it into the hole.",
        "Turn the bat lever, let it lean 24 to 28 degrees to the chosen side, its foot in the ball.",
    ],
)
P.spare(
    "toggle",
    "E6519786",
    "https://media.steinigke.de/images/71600/19/e6519786a.jpg",
    PARTS + "e6519786-schalter-crossfader-trm-422-6-pin-3-stellungen.html",
    "toggle switch crossfader assign",
)
P.spare(
    "toggle",
    "E6519787",
    "https://media.steinigke.de/images/71600/19/e6519787a.jpg",
    PARTS + "e6519787-schalter-eingang-trm-422-6-pin-2-stellungen.html",
    "toggle switch input",
)


def led(id, name, off, light, refs):
    P.part(
        id,
        name,
        "led",
        dict(
            dia=cad(3.0),
            h=ph(
                2.4,
                "NEAR_CH+NEAR_MIC+FRONT_HIGH",
                "top of the dome; it differs a little from light to light; 1.0 in the drawing",
                0.6,
            ),
        ),
        look=dict(type="led", light=light),
        dims=dict(opening_dia=cad(3.2, "hole in the plate; 3.7 seen on the photos", 0.3)),
        profile=dict(
            kind="turned",
            rz=[
                [0, -2.5],
                [1.5, -2.5],
                [1.5, 0.9],
                [1.44, 1.3],
                [1.29, 1.67],
                [1.06, 1.98],
                [0.75, 2.22],
                [0.39, 2.36],
                [0, 2.4],
            ],
            base="face of the top plate",
            c="photo",
            src="NEAR_CH",
            tol=0.4,
        ),
        material="tinted clear epoxy",
        colour=off,
        finish="clear gloss dome",
        light=dict(
            colour=light, where="whole dome, brightest at its foot; a soft glow lies on the plate round it", off=f"tinted {off}"
        ),
        standard="led_3mm",
        refs=refs,
        build=["Turn the cylinder with its half-ball end.", "Glow inside when lit."],
    )


led(
    "led_yellow",
    "Yellow LED, 3 mm",
    "#a8a02c",
    "#ffb21e",
    [("TOP", "lit and unlit from above"), ("NEAR_CH", "domes close up"), ("S_MASTER", "the LEDs on their board")],
)
led(
    "led_green",
    "Green LED, 3 mm",
    "#3f8a4c",
    "#a6f032",
    [("TOP", "lit and unlit from above"), ("ANGLE_L", "meters lit"), ("S_MASTER", "the LEDs on their board")],
)
led(
    "led_red",
    "Red LED, 3 mm",
    "#8a1518",
    "#ff2a20",
    [("TOP", "unlit from above"), ("ANGLE_L", "meters"), ("S_CHANNEL", "the LEDs on their board")],
)

P.part(
    "fader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=cad(11.0, "at its foot"),
            d=cad(21.0, "at its foot"),
            h=cad(15.4, "top above the plate", 0.2),
            color="#141416",
            line=True,
            line_color="#f1f2f2",
        )
    ),
    look=dict(type="crossfader"),
    dims=dict(
        foot_z=cad(3.0, "lower edge above the plate"),
        top_w=cad(8.8, None, 0.2),
        top_d=cad(17.7, None, 0.2),
        stem_w=cad(6.0, "neck between the cap and the slot"),
        scoop_d=cad(11.3, "length of the hollow on each long side", 0.3),
        scoop_deep=cad(1.45, "depth of the hollow at the top edge", 0.2),
        line_w=cad(1.0, "white line in a groove 0.4 deep"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[-5.5, 3.0], [5.5, 3.0], [4.45, 15.2], [4.3, 15.4], [-4.3, 15.4], [-4.45, 15.2]],
                d=21.0,
                within=dict(side=[[-10.5, 3.0], [10.5, 3.0], [8.85, 15.2], [8.7, 15.4], [-8.7, 15.4], [-8.85, 15.2]], w=11.0),
            ),
            dict(cyl=[23.6, 20], at=[-14.1, 0, 0], axis=[-0.09, 0, 1], cut=True),
            dict(cyl=[23.6, 20], at=[14.1, 0, 0], axis=[0.09, 0, 1], cut=True),
            dict(box=[1.0, 17.6, 0.4], at=[0, 0, 15.02], colour="#f1f2f2"),
            dict(box=[6.0, 3.0, 5.0], at=[0, 0, -1.0]),
        ],
        base="face of the top plate",
        c="drw",
        src="DIM",
        tol=0.3,
    ),
    material="plastic",
    colour="#141416",
    finish="satin; white line across the top",
    motion=dict(kind="slide", axis="x", travel_mm=pub(45, "S_FADER", "listed travel of the spare fader")),
    refs=[
        ("DIM", "outline from above and from the front"),
        ("TOP", "from above"),
        ("ANGLE_L", "side with its hollow"),
        ("S_FADER", "the fader on its own, without the cap"),
    ],
    build=[
        "Build the block with sloping sides.",
        "Scoop out both long sides with a leaning cylinder.",
        "Lay the white line into the top.",
    ],
)
P.spare(
    "fader_cap",
    "E6519784",
    "https://media.steinigke.de/images/71600/19/e6519784a.jpg",
    PARTS + "e6519784-crossfader-b103-2x10kohm-45mm-trm-422.html",
    "crossfader without its cap",
)
P.part(
    "fader_slot",
    "Crossfader slot with the metal channel below",
    "fader_slot",
    dict(w=cad(56.4, "slot length"), d=cad(3.0, "slot width"), h=est(0.1, "lies below the face", 0.1)),
    look=dict(type="slot"),
    dims=dict(
        opening_w=cad(56.4),
        opening_d=cad(3.0),
        channel_w=ph(52.9, "TOP", "bright metal strip seen in the slot, x 289.2 to 342.1", 0.3),
        channel_below=est(2.5, "face of the metal strip under the face of the plate", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[56.4, 3.0, 0.2], at=[0, 0, -3.2], colour="#0a0a0a"),
            dict(box=[52.9, 2.2, 0.5], at=[-0.35, -0.2, -3.0], colour="#c9c8c0", metal=True),
        ],
        base="face of the top plate",
        c="photo",
        src="TOP",
        tol=0.4,
    ),
    material="steel strip of the fader",
    colour="#c9c8c0",
    finish="bright metal, slightly dull",
    refs=[("TOP", "slot from above"), ("S_FADER", "the fader on its own"), ("DIM", "slot length and width")],
    build=["Cut the slot with round ends.", "Lay the bright strip 2.5 mm below the face."],
)
P.part(
    "aux_jack",
    "AUX socket 3.5 mm on the top",
    "socket",
    dict(
        dia=cad(8.5, "hole in the plate"),
        h=cad(0.7, "collar over the plate", 0.2),
        protrude=cad(0.7, "collar over the plate", 0.2),
    ),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(collar_dia=cad(8.0), collar_inner_dia=cad(7.0), mouth_dia=cad(4.6), hole_dia=cad(3.6), opening_dia=cad(8.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=ringpart(2.3, 4.0, -2.0, 0.7, 0.35)),
            dict(cyl=[4.7, 0.4], at=[0, 0, -1.6], colour="#0a0a0b"),
            dict(cyl=[3.6, 0.1], at=[0, 0, -1.2], colour=HOLE),
        ],
        base="face of the top plate",
        c="drw",
        src="DIM+TOP",
        tol=0.3,
    ),
    material="black plastic",
    colour="#0f0f11",
    finish="gloss",
    refs=[("TOP", "from above"), ("DIM", "circles and height"), ("ANGLE_L", "in place"), ("S_MASTER", "the board")],
    build=["Turn the collar and bore it."],
    standard="jack_3_5_pcb_black",
)
P.part(
    "plate_screw",
    "Screw of the top plate",
    "screw",
    dict(dia=cad(6.2, "head", 0.3), h=ph(0.3, "ANGLE_L+NEAR_CH", "head sits in its dimple, about level with the plate", 0.4)),
    look=dict(type="screw"),
    dims=dict(
        dimple_dia=ph(8.4, "TOP+ANGLE_L", "pressed dimple round the head", 0.6),
        inner_dia=cad(5.7, "flat of the head", 0.2),
        recess=cad(3.1, "drawn as a hexagon; the photos show a Torx recess", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[8.4, 0.03], colour="#0b0b0c"),
            dict(rz=[[0, 0], [3.1, 0], [3.1, 0.1], [2.85, 0.3], [0, 0.3]]),
            dict(
                xy=[[(1.35 if k % 2 == 0 else 1.0) * v for v in p] for k, p in enumerate(circle(1.0, 12))],
                h=0.1,
                at=[0, 0, 0.23],
                colour="#040404",
            ),
        ],
        base="face of the plate",
        c="photo",
        src="ANGLE_L+TOP",
        tol=0.4,
    ),
    material="steel",
    colour="#1c1c1f",
    finish="black zinc, half gloss",
    detail=["Star recess (Torx)."],
    refs=[
        ("ANGLE_L", "front left corner close up"),
        ("ANGLE_R", "front right corner close up"),
        ("TOP", "all ten"),
        ("DIM", "places"),
    ],
    build=["Press the dimple into the plate and set the head into it.", "Cut the star recess."],
    standard="screw_countersunk_torx_iso14581",
)
P.part(
    "cross_screw",
    "Cross-recess screw (crossfader, headphone board, slope pot)",
    "screw",
    dict(dia=cad(5.7, "head", 0.3), h=est(0.2, "countersunk, about level with the face", 0.3)),
    look=dict(type="screw"),
    dims=dict(inner_dia=cad(5.2, None, 0.2), dimple_dia=ph(7.6, "TOP+FRONT", "ring of the dimple", 0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[7.6, 0.03], colour="#0b0b0c"),
            dict(rz=[[0, 0], [2.85, 0], [2.85, 0.1], [2.6, 0.2], [0, 0.2]]),
            dict(box=[2.9, 0.6, 0.1], at=[0, 0, 0.13], colour="#040404"),
            dict(box=[0.6, 2.9, 0.1], at=[0, 0, 0.13], colour="#040404"),
        ],
        base="face of the plate",
        c="photo",
        src="TOP+FRONT",
        tol=0.4,
    ),
    material="steel",
    colour="#141416",
    finish="black",
    refs=[
        ("TOP", "beside the crossfader"),
        ("FRONT", "beside the headphone sockets and the slope knob"),
        ("DIM", "places and heads"),
    ],
    build=["A flat disc about level with the plate with a cross recess, turned at random."],
    standard="screw_countersunk_phillips_iso7046",
)
P.part(
    "slope_knob",
    "CROSSFADER SLOPE knob",
    "knob",
    dict(dia=cad(10.0), h=cad(6.5, "end in front of the wall", 0.2), protrude=cad(6.5, "end in front of the wall", 0.2)),
    look=dict(type="knob", style="small knurled", cap_color="#111113"),
    dims=dict(
        wall_hole_dia=cad(11.0, "hole in the front wall"),
        grip_notches=9,
        notch_w=cad(1.3, None, 0.2),
        pointer_w=cad(1.2, "raised pointer from near the middle to the edge", 0.2),
        face_dia=cad(8.4, "flat end", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -1.0], [5.0, -1.0], [5.0, 5.9], [4.6, 6.4], [4.2, 6.5], [0, 6.5]]),
            *[
                dict(
                    cyl=[1.3, 7.0],
                    at=[round(5.0 * math.sin(math.radians(a)), 3), round(-5.0 * math.cos(math.radians(a)), 3), 0.5],
                    cut=True,
                )
                for a in range(0, 360, 36)
                if a != 180
            ],
            dict(box=[1.2, 4.0, 0.3], at=[0, 2.8, 6.4], colour="#1b1b1d"),
        ],
        base="front wall",
        c="drw",
        src="DIM+FRONT",
        tol=0.3,
    ),
    material="plastic",
    colour="#111113",
    finish="satin black",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual pot", 20)),
    refs=[
        ("FRONT", "straight on"),
        ("DIM", "outline from the front and from above"),
        ("ANGLE_L", "in place"),
        ("S_SLOPE", "the pot on its own"),
    ],
    build=["Turn the cap, cut nine notches into its rim, lay the raised pointer on it."],
)


def jack(id, name, ring, soft, hole, out, wall, refs, std, tol=0.3):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=cad(ring, "metal bush", 0.2),
            protrude=cad(out, "in front of the wall", tol),
            h=cad(out, "in front of the wall", tol),
        ),
        look=dict(type="socket", style="jack_6_35" if hole > 5 else "jack_3_5"),
        dims=dict(hole_dia=cad(hole, None, 0.2), wall_hole_dia=cad(wall, None, 0.2)),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=ringpart(hole / 2, ring / 2, -4.0, out, soft), colour="#c4c1ba", metal=True),
                dict(cyl=[hole + 0.2, 0.5], at=[0, 0, -4.0], colour=HOLE),
            ],
            base="front wall",
            c="drw",
            src="DIM+FRONT",
            tol=0.3,
        ),
        material="nickel-plated bush",
        colour="#c4c1ba",
        finish="bright nickel",
        refs=refs,
        build=["Set the bush into the hole and bore it."],
        standard=std,
    )


jack(
    "jack_35",
    "Headphone socket 3.5 mm",
    6.0,
    0.4,
    3.6,
    0.3,
    6.5,
    [("FRONT", "straight on"), ("S_PHONES", "the sockets on their board"), ("DIM", "circles")],
    "jack_3_5_thread_lumberg_1503_09",
)
jack(
    "jack_63",
    "Headphone socket 6.3 mm",
    9.0,
    0.5,
    6.4,
    0.3,
    9.5,
    [("FRONT", "straight on"), ("S_PHONES", "the sockets on their board"), ("DIM", "circles")],
    "jack_6_35_thread_neutrik_nmj6hfd2",
)


def hexagon(af):
    r = af / math.sqrt(3)
    return [[round(r * math.cos(math.radians(60 * k)), 3), round(r * math.sin(math.radians(60 * k)), 3)] for k in range(6)]


P.part(
    "jack_nut",
    "External effect jack 6.3 mm with hexagon nut",
    "socket",
    dict(
        dia=cad(14.5, "across the corners of the nut", 0.2),
        protrude=cad(6.7, "end of the bush behind the wall", 0.2),
        h=cad(6.7, "end of the bush behind the wall", 0.2),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        nut_across_flats=cad(12.6), nut_h=cad(2.6, None, 0.2), bush_dia=cad(9.7), bush_inner_dia=cad(8.4), hole_dia=cad(6.43)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=hexagon(12.6), h=2.6, bevel=0.3, colour="#c9c7c1", metal=True),
            dict(
                rz=[
                    [3.2, 2.4],
                    [4.4, 2.4],
                    [4.4, 2.9],
                    [4.85, 3.1],
                    [4.4, 3.4],
                    [4.85, 3.7],
                    [4.4, 4.0],
                    [4.85, 4.3],
                    [4.4, 4.6],
                    [4.4, 6.4],
                    [4.1, 6.7],
                    [3.5, 6.7],
                    [3.2, 6.3],
                    [3.2, 2.4],
                ],
                colour="#c9c7c1",
                metal=True,
            ),
            dict(cyl=[6.5, 0.3], at=[0, 0, 2.5], colour=HOLE),
        ],
        base="rear wall",
        c="drw",
        src="DIM+REAR",
        tol=0.3,
    ),
    material="nickel-plated brass",
    colour="#c9c7c1",
    finish="bright nickel",
    refs=[("REAR", "straight on"), ("REAR_HIGH", "from above"), ("DIM", "nut, thread and height")],
    build=["Hexagon nut with chamfered corners.", "Threaded bush with a smooth end in front, bored 6.4 mm."],
    standard="jack_6_35_nut",
)


def rca(id, name, insert, kind):
    gold = kind == "gold"
    if gold:
        solids = [
            dict(rz=ringpart(4.1, 4.85, -0.5, 1.6, 0.3), colour=NICKEL, metal=True),
            dict(box=[1.2, 11, 3], at=[0, 0, -0.4], cut=True),
            dict(rz=ringpart(3.0, 4.15, -0.5, 7.3, 0.6), colour=GOLD, metal=True),
            dict(cyl=[6.1, 6.7], at=[0, 0, -0.5], colour=insert),
            dict(cyl=[3.4, 0.2], at=[0, 0, 6.1], colour=HOLE),
        ]
    else:
        solids = [
            dict(rz=ringpart(4.1, 5.5, 0, 1.0, 0.4), colour=NICKEL, metal=True),
            dict(rz=ringpart(3.1, 4.15, 0, 7.0, 0.7), colour=GOLD, metal=True),
            dict(cyl=[6.3, 6.4], colour=insert),
            dict(cyl=[3.5, 0.2], at=[0, 0, 6.3], colour=HOLE),
        ]
    out = 7.3 if gold else 7.0
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=ph(9.7, "REAR", "nickel ring in the hole", 0.3) if gold else cad(11.0, "metal flange"),
            protrude=cad(out, "end of the barrel behind the wall", 0.2),
            h=cad(out, "end of the barrel behind the wall", 0.2),
        ),
        look=dict(type="socket", style="rca_red" if "red" in id else "rca_white"),
        dims=dict(
            barrel_dia=cad(8.3),
            insert_dia=ph(6.1 if gold else 6.3, "REAR", None, 0.3),
            hole_dia=cad(3.4),
            wall_hole_dia=cad(11.0 if gold else 10.5, None, 0.3),
        ),
        profile=dict(kind="solids", solids=solids, base="rear wall", c="photo", src="REAR+DIM", tol=0.4),
        material="gold-plated barrel, nickel-plated ring, plastic insert",
        colour=insert,
        finish="bright metal, half matt insert",
        detail=(
            ["The nickel ring round the barrel has two open notches; it stands in a slightly larger dark hole."]
            if gold
            else ["The bright flange lies on the wall and has one small pressed mark."]
        ),
        refs=[
            ("REAR", "straight on"),
            ("REAR_HIGH", "from above"),
            ("S_CHANNEL" if gold else "S_MASTER", "the sockets on their board"),
            ("DIM", "circles and height"),
        ],
        build=["Turn the barrel and its ring.", "Set the coloured insert into the mouth and bore the hole."],
        standard="rca_jack_pcb_gold" if gold else "rca_jack_pcb_nickel_flange",
    )


rca("rca_ch_red", "RCA socket of a channel, red (right)", "#b3121b", "gold")
rca("rca_ch_white", "RCA socket of a channel, white (left)", "#efeeea", "gold")
rca("rca_out_red", "RCA socket with flange, red (right)", "#b3121b", "flange")
rca("rca_out_white", "RCA socket with flange, white (left)", "#efeeea", "flange")

P.part(
    "xlr_male",
    "XLR output socket",
    "socket",
    dict(
        dia=cad(22.5, "ring on the wall"),
        protrude=cad(1.8, "ring in front of the wall", 0.2),
        h=cad(1.8, "ring in front of the wall", 0.2),
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        mouth_dia=cad(16.8, None, 0.2),
        pin_dia=cad(2.0, None, 0.4),
        pins_from_centre=cad(4.0),
        depth=est(11, "usual depth of a male XLR", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [8.4, -1.0],
                    [10.4, -1.0],
                    [10.4, 0],
                    [11.25, 0],
                    [11.25, 1.2],
                    [10.8, 1.8],
                    [8.8, 1.8],
                    [8.4, 1.4],
                    [8.4, -1.0],
                ]
            ),
            dict(cyl=[1.6, 4], at=[6.1, -6.1, -0.5], cut=True),
            dict(rz=[[8.3, -11], [8.6, -11], [8.6, -0.9], [8.3, -0.9], [8.3, -11]], colour="#08080a"),
            dict(cyl=[17.0, 0.4], at=[0, 0, -11.4], colour="#050506"),
            *[
                dict(
                    rz=[[0, -11.2], [1.15, -11.2], [1.15, -2.0], [0.7, -1.4], [0, -1.2]],
                    at=[x, y, 0],
                    colour="#d8c9a0",
                    metal=True,
                )
                for x, y in ((-4, 0), (4, 0), (0, 4))
            ],
            dict(box=[5.3, 0.6, 0.8], at=[0, -8.0, 0.6], colour="#a9a7a2", metal=True),
        ],
        base="rear wall",
        c="drw",
        src="DIM+REAR",
        tol=0.4,
    ),
    material="black plastic, gold-plated pins",
    colour="#121214",
    finish="satin",
    detail=[
        "Key groove at the upper right, a thin metal spring at the top of the mouth.",
        "The two MASTER sockets are turned a quarter: the middle pin points to the viewer's right.",
    ],
    refs=[("REAR", "four sockets straight on"), ("S_MASTER", "the sockets on their board"), ("DIM", "circles and pins")],
    build=["Turn the ring.", "Sink the mouth 11 mm and stand three pins in it."],
    standard="xlr_male_pcb_neutrik_b",
)
LATCH = [[-9.0, -5.8], [-15.5, -5.8], [-16.9, -5.2], [-17.5, -3.6], [-17.5, 3.6], [-16.9, 5.2], [-15.5, 5.8], [-9.0, 5.8]]
P.part(
    "xlr_female",
    "XLR microphone socket with PUSH latch",
    "socket",
    dict(
        dia=cad(22.3, "ring on the wall"),
        protrude=cad(5.8, "end of the latch behind the wall; the ring stands 1.7 out", 0.2),
        h=cad(1.7, "ring in front of the wall", 0.2),
    ),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(
        insert_dia=cad(15.7),
        gap_dia=cad(19.3),
        holes_dia=cad(3.0, None, 0.3),
        latch_w=cad(8.5, "from 9.0 to 17.5 left of the middle", 0.3),
        latch_h=cad(11.6),
        latch_t=cad(0.7, "sheet", 0.1),
        depth=est(12, "usual depth of a female XLR", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[9.65, -1.0], [11.15, -1.0], [11.15, 1.2], [10.8, 1.7], [10.0, 1.7], [9.65, 1.3], [9.65, -1.0]]),
            dict(cyl=[19.6, 0.4], at=[0, 0, -8.0], colour="#050506"),
            dict(rz=[[0, -8.0], [7.85, -8.0], [7.85, 0.6], [7.5, 1.0], [0, 1.0]]),
            *[dict(cyl=[3.0, 6], at=[x, y, -4.0], cut=True) for x, y in ((0, -4), (0, 4), (4, 0))],
            *[dict(cyl=[2.9, 0.3], at=[x, y, -4.0], colour="#1a1712") for x, y in ((0, -4), (0, 4), (4, 0))],
            dict(box=[1.0, 6.4, 5.8], at=[-10.6, 0, 0], colour="#c9c6be", metal=True),
            dict(xy=LATCH, h=0.7, at=[0, 0, 5.1], colour="#d5d2ca", metal=True),
        ],
        base="rear wall",
        c="drw",
        src="DIM+REAR",
        tol=0.4,
    ),
    material="black plastic, nickel latch",
    colour="#121214",
    finish="satin; latch bright nickel with PUSH pressed in, reading upward",
    refs=[
        ("REAR", "both sockets straight on"),
        ("S_MIC", "the sockets on their board"),
        ("DIM", "circles, latch and height"),
        ("REAR_HIGH", "from above"),
    ],
    build=[
        "Turn the ring and the insert, leave the ring-shaped gap between them.",
        "Bore three contact holes.",
        "Bend the PUSH latch out of 0.7 mm sheet and press the letters into it.",
    ],
    standard="xlr_female_pcb_neutrik_b",
)
P.part(
    "socket_screw",
    "Cross-recess screw beside the sockets",
    "screw",
    dict(dia=cad(5.45, "head"), h=cad(2.5, "head height", 0.2), protrude=cad(2.5, "head height", 0.2)),
    look=dict(type="screw"),
    dims=dict(head_top_dia=cad(5.1), recess_dia=cad(4.15, None, 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.72, 0], [2.6, 1.9], [2.4, 2.35], [2.1, 2.5], [0, 2.5]]),
            dict(box=[3.5, 0.75, 1.5], at=[0, 0, 1.3], cut=True),
            dict(box=[0.75, 3.5, 1.5], at=[0, 0, 1.3], cut=True),
        ],
        base="wall",
        c="drw",
        src="DIM+REAR",
        tol=0.3,
    ),
    material="steel",
    colour="#1b1b1d",
    finish="black zinc, gloss",
    refs=[("REAR", "cross recess, black heads"), ("DIM", "heads from the rear and from above"), ("REAR_HIGH", "from above")],
    build=["Turn the pan head and cut the cross recess; turn every screw at random."],
    standard="screw_pan_phillips_iso7045",
)
P.part(
    "phono_switch",
    "PHONO / LINE push switch",
    "button",
    dict(dia=cad(7.0), protrude=cad(3.8, "end behind the wall", 0.2), h=cad(3.8, "end behind the wall", 0.2)),
    look=dict(type="switch", style="push round"),
    dims=dict(hole_dia=cad(7.5), end_dia=cad(6.0, "flat end inside the chamfer")),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[7.5, 0.05], colour="#040404"), dict(rz=[[0, 0], [3.5, 0], [3.5, 3.3], [3.0, 3.8], [0, 3.8]])],
        base="rear wall",
        c="drw",
        src="DIM+REAR",
        tol=0.3,
    ),
    material="plastic",
    colour="#141416",
    finish="satin black",
    motion=dict(kind="press", axis="y", travel_mm=est(1.5, "usual stroke of a locking push switch", 0.8)),
    refs=[("REAR", "straight on"), ("S_SWITCH", "the switch on its own"), ("DIM", "circles and height")],
    build=["Turn the round cap with its chamfer."],
)
P.spare(
    "phono_switch",
    "E0054062",
    "https://media.steinigke.de/images/71600/54/e0054062a.jpg",
    PARTS + "e0054062-schalter-phono-line-eingang-12-pin.html",
    "phono / line push switch",
)
P.part(
    "ground_post",
    "Ground terminal",
    "terminal",
    dict(
        dia=cad(8.0, "over the teeth", 0.2), protrude=cad(7.0, "end behind the wall", 0.2), h=cad(7.0, "end behind the wall", 0.2)
    ),
    look=dict(type="terminal", style="ground"),
    dims=dict(face_dia=cad(7.0), teeth=cad(40, "counted in the drawing", 2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[3.0, 3.0], colour="#b9954a", metal=True),
            dict(xy=teeth(4.0, 3.75, 40), h=4.4, at=[0, 0, 2.4]),
            dict(cyl=[7.0, 0.3], at=[0, 0, 6.7]),
        ],
        base="rear wall",
        c="drw",
        src="DIM+REAR",
        tol=0.4,
    ),
    material="brass",
    colour="#b08a3e",
    finish="brass, turned end with fine rings, straight knurl",
    refs=[("REAR", "straight on"), ("REAR_HIGH", "from above"), ("DIM", "teeth and height")],
    build=["Turn the head and give it 40 fine teeth.", "The thread stands on the wall."],
)
P.part(
    "rocker",
    "Mains switch",
    "switch",
    dict(
        w=cad(15.0, "frame"),
        hgt=cad(21.0, "frame"),
        protrude=cad(6.1, "high end of the rocker behind the wall", 0.3),
        h=cad(6.1, "high end of the rocker behind the wall", 0.3),
    ),
    look=dict(type="switch", style="rocker"),
    dims=dict(frame_h=cad(2.0, None, 0.2), rocker_w=cad(10.6), rocker_h=cad(16.0, None, 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[15.0, 21.0, 2.0], r=1.0, bevel=0.5),
            dict(box=[11.4, 16.6, 3], at=[0, 0.1, 0.6], cut=True),
            dict(pts=[[-8.0, 0.3], [8.0, 0.3], [8.0, 6.1], [1.0, 3.6], [-6.0, 2.6], [-8.0, 1.2]], d=10.6, turn=90),
            dict(box=[0.6, 2.7, 0.1], at=[0, 1.3, 3.6], colour=WHITE),
        ],
        base="rear wall",
        c="photo",
        src="REAR+DIM",
        tol=0.6,
    ),
    material="black plastic",
    colour="#1d1d1f",
    finish="fine grain, half matt; white I",
    motion=dict(kind="rock", axis="x", angle_deg=est(14, "usual rocker", 5)),
    refs=[("REAR", "straight on"), ("REAR_HIGH", "from above"), ("DIM", "frame, rocker and height")],
    build=["Frame with the tilted rocker in it; the upper end is pressed in on the photo."],
    standard="rocker_13x19",
)
MOUTH = [
    [-12.2, -9.3],
    [-7.0, -14.4],
    [7.0, -14.4],
    [12.2, -9.3],
    [12.2, 2.0],
    [4.1, 2.0],
    [4.1, 3.0],
    [-4.1, 3.0],
    [-4.1, 2.0],
    [-12.2, 2.0],
]
P.part(
    "inlet",
    "Mains inlet with fuse drawer",
    "socket",
    dict(
        w=cad(31.6, "front frame"),
        hgt=cad(35.0, "front frame"),
        protrude=cad(4.1, "raised middle behind the wall", 0.2),
        h=cad(4.1, "raised middle behind the wall", 0.2),
    ),
    look=dict(type="socket", style="iec"),
    dims=dict(
        frame_h=cad(2.0, None, 0.2),
        raised_w=cad(27.0),
        raised_h=cad(31.0),
        mouth_w=cad(24.4),
        mouth_h=cad(16.4),
        drawer_w=cad(24.4),
        drawer_h=cad(9.7),
        depth=est(16, "usual depth of a C14 inlet", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[31.6, 35.0, 2.0], r=2.0, bevel=0.5),
            dict(box=[27.0, 31.0, 2.1], at=[0, 0, 2.0], r=2.0, bevel=0.5),
            dict(xy=MOUTH, h=8, at=[0, 0, 0.6], cut=True),
            dict(xy=MOUTH, h=0.1, at=[0, 0, 0.55], colour="#0a0a0b"),
            dict(box=[24.4, 9.7, 0.2], at=[0, 8.25, 4.0], colour="#1f2022"),
            dict(box=[12.3, 2.7, 0.2], at=[0, 8.4, 4.1], colour="#232427"),
            *[
                dict(box=[2.0, 4.0, 2.4], at=[x, y, 0.6], colour="#c9c7c2", metal=True)
                for x, y in ((-8, -5.1), (8, -5.1), (0, -10.1))
            ],
        ],
        base="rear wall",
        c="drw",
        src="DIM+REAR",
        tol=0.4,
    ),
    material="black plastic, nickel blades",
    colour="#1a1b1d",
    finish="fine grain, half matt",
    detail=["Raised letters on the fuse drawer: USE ONLY WITH A 250V FUSE, with a fuse sign above them."],
    refs=[("REAR", "straight on"), ("DIM", "outlines and height"), ("REAR_HIGH", "from above")],
    build=[
        "Frame with rounded corners and the raised middle.",
        "Sink the mouth 16 mm and stand three blades in it.",
        "Add the fuse drawer below with its raised fuse sign and lettering.",
    ],
    standard="iec_c14_snap_in",
)
P.part(
    "end_hole",
    "Threaded hole in the end wall for the mounting bracket",
    "other",
    dict(dia=ph(4.4, "ANGLE_L+ANGLE_R", "rim of the pressed thread", 0.6), h=est(0.05, "a hole", 0.05)),
    look=dict(type="other"),
    dims=dict(hole_dia=ph(3.2, "ANGLE_L+ANGLE_R", None, 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[4.4, 0.03], colour="#0a0a0b"), dict(cyl=[3.2, 0.05], colour="#000000")],
        base="end wall",
        c="photo",
        src="ANGLE_L",
        tol=0.6,
    ),
    material="hole in the steel sheet",
    colour="#0a0a0b",
    finish="painted",
    refs=[("ANGLE_L", "left end"), ("ANGLE_R", "right end")],
    build=["Cut a threaded hole with a sunk rim into the end wall."],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------
P.place("case", "body", w / 2, d / 2, 0)
P.place("top_cover", "cover", w / 2, d / 2, h - plate, parent="body")
for n, (x, y) in FEET.items():
    P.place("foot", f"foot_{n}", cad(x, None, 0.2), ph(y, "BOTTOM", None, 1.5), 0, parent="body")

DOTS = lambda r, dia: dict(dots=11, centre_mark=False, r_mm=r, dot_mm=dia)
SMALL, LEVEL, ISO = DOTS(13.0, 1.4), DOTS(15.0, 2.0), dict(dots=10, centre_mark=False, r_mm=19.5, dot_mm=2.6)
for id, y, label, name in (
    ("mic_1.high", 22, "HIGH", "HIGH, microphones"),
    ("mic_1.low", 51, "LOW", "LOW, microphones"),
    ("mic_1.vol", 83.5, "VOL", "VOL, MIC 1"),
    ("mic_2.vol", 129.5, "VOL", "VOL, MIC 2"),
):
    P.put("knob_small", id, at(30, y), "microphone", name, label=label, scale=SMALL)
P.put("toggle", "mic_1.on_air", at(23.95, 106, 0.2), "microphone", "ON AIR, MIC 1", label="ON AIR")
P.put("toggle", "mic_2.on_air", at(23.95, 152, 0.2), "microphone", "ON AIR, MIC 2", label="ON AIR")
P.put("led_yellow", "mic.cue_led", at(22.5, 163.5), "microphone", "CUE light, microphones")
P.put("cap_small", "mic.cue", at(22.5, 172.5), "microphone", "CUE, microphones", label="CUE")
P.put("knob_small", "phones.mix", at(30, 195.5), "phones", "Headphone MIX", label="MIX", scale=SMALL)
P.put("knob_small", "phones.vol", at(30, 224.5), "phones", "Headphone VOL", label="VOL", scale=SMALL)
P.put("cap_small", "phones.split", at(22.5, 248), "phones", "Headphone SPLIT", label="SPLIT")
for i, x in enumerate(CHX, 1):
    s_ = f"channel_{i}"
    P.put(
        "toggle",
        f"{s_}.input",
        at(x - 6.05, 29.5, 0.2),
        s_,
        f"Input switch, channel {i}",
        label=f"PHONO {i}/ LINE {2 * i - 1} - LINE {2 * i}",
    )
    P.put("knob_small", f"{s_}.gain", at(x, 50), s_, f"GAIN, channel {i}", label="GAIN", scale=SMALL)
    P.put("led_red", f"{s_}.clip_led", at(x - 7.5, 66.5), s_, f"CLIP light, channel {i}", label="CLIP")
    P.put("knob_small", f"{s_}.high", at(x, 85), s_, f"HIGH, channel {i}", label="HIGH", scale=SMALL)
    P.put("knob_small", f"{s_}.mid", at(x, 119), s_, f"MID, channel {i}", label="MID", scale=SMALL)
    P.put("knob_small", f"{s_}.low", at(x, 153), s_, f"LOW, channel {i}", label="LOW", scale=SMALL)
    P.put("led_yellow", f"{s_}.filter_led", at(x - 7.5, 170), s_, f"FILTER light, channel {i}")
    P.put("cap_small", f"{s_}.filter", at(x - 7.5, 179), s_, f"FILTER, channel {i}", label="FILTER")
    P.put("toggle", f"{s_}.crossfader", at(x - 6.05, 191.5, 0.2), s_, f"Crossfader assign, channel {i}", label="CF")
    P.put("led_yellow", f"{s_}.cue_led", at(x - 7.5, 203), s_, f"CUE light, channel {i}")
    P.put("cap_small", f"{s_}.cue", at(x - 7.5, 212), s_, f"CUE, channel {i}", label="CUE")
    P.put("knob_medium", f"{s_}.level", at(x, 238), s_, f"LEVEL, channel {i}", label="LEVEL", scale=LEVEL)
P.put("aux_jack", "aux.input", at(245.2, 40.2), "aux", "AUX input 3.5 mm", label="AUX INPUT")
P.put("cap_large", "aux.enable", at(258, 40), "aux", "AUX ENABLE", label="ENABLE")
P.put("led_yellow", "aux.enable_led", at(258, 49), "aux", "AUX ENABLE light")
P.put("cap_large", "meter.select", at(288, 40), "meter", "METER SELECT", label="METER SELECT")
P.put("led_yellow", "meter.booth_led", at(288, 49), "meter", "BOOTH light of the meter", label="BOOTH")
METER = ["CLIP", "+13", "+9", "+6", "+3", "+1", "0", "-1", "-3", "-6", "-9", "-13", "-17", "-22", "-27", "-32"]
for side, x in (("cue_left", 245.2), ("cue_right", 258.2), ("master_left", 281.8), ("master_right", 294.8)):
    for k, text in enumerate(METER):
        P.put(
            "led_red" if k < 3 else "led_yellow" if k < 7 else "led_green",
            f"meter_{side}.{k + 1:02d}",
            at(x, 63.5 + 5.5 * k),
            f"meter_{side}",
            f"Meter {side.replace('_', ' ')}, {text}",
            label=text,
        )
P.put("led_green", "power_led", at(270, 146), "master", "POWER ON light", label="POWER ON")
for id, y, label, name in (
    ("master.level", 50, "MASTER", "MASTER level"),
    ("master.booth", 80.5, "BOOTH", "BOOTH level"),
    ("master.booth_high", 109.5, "HIGH", "BOOTH HIGH"),
    ("master.booth_low", 138.5, "LOW", "BOOTH LOW"),
):
    P.put("knob_small", id, at(335, y), "outputs", name, label=label, scale=SMALL)
P.put("led_yellow", "master.insert_led", at(327.5, 157), "outputs", "MAIN BUS INSERT light")
P.put("cap_small", "master.insert", at(327.5, 166), "outputs", "MAIN BUS INSERT", label="MAIN BUS INSERT")
P.put("knob_small", "filter.resonance", at(376.5, 50), "filter", "Filter RES", label="RES", scale=SMALL)
P.put("toggle", "filter.type", at(370.45, 80.5, 0.2), "filter", "FILTER TYPE HP / BP / LP", label="FILTER TYPE")
P.put("knob_small", "filter.frequency", at(376.5, 109.5), "filter", "Filter FQ", label="FQ", scale=SMALL)
P.put("toggle", "filter.engage", at(370.45, 138.5, 0.2), "filter", "Filter ENGAGE", label="ENGAGE")
for id, x in (("bass", 256), ("mid", 316), ("high", 376)):
    P.put("knob_large", f"isolator.{id}", at(x, 196), "isolator", f"Isolator {id.upper()}", label=id.upper(), scale=ISO)
P.place("fader_slot", "crossfader_slot", *at(316, 239), h, parent="cover", face="top")
P.put(
    "fader_cap",
    "crossfader",
    at(316, 239),
    "crossfader",
    "Crossfader",
    label="A - B",
    slot=dict(y=239.0, x0=287.8, x1=344.2, w=3.0),
)
for n, (x, y) in enumerate(
    (
        (5.5, 5.5),
        (98, 5.5),
        (255, 5.5),
        (404.5, 5.5),
        (5.5, 135),
        (404.5, 135),
        (5.5, 264.5),
        (98, 264.5),
        (255, 264.5),
        (404.5, 264.5),
    ),
    1,
):
    P.place("plate_screw", f"plate_screw_{n}", *at(x, y), h, parent="cover", face="top")
for n, x in enumerate((283.5, 348.5), 1):
    P.place("cross_screw", f"crossfader_screw_{n}", *at(x, 239), h, parent="cover", face="top", rot=20 * n)

P.put("jack_35", "front.phones_35", at(45.4, 26), "front", "Headphones 3.5 mm", face="front", label="PHONES")
P.put("jack_63", "front.phones_63", at(62, 26), "front", "Headphones 6.3 mm", face="front", label="PHONES")
P.put("slope_knob", "front.slope", at(316, 51), "front", "CROSSFADER SLOPE", face="front", label="CROSSFADER SLOPE")
wall = lambda part, id, x, z, face, **kw: P.place(
    part, id, cad(x), d if face == "front" else 0, cad(z), parent="body", face=face, **kw
)
for n, (x, z) in enumerate(((34, 26), (76, 26), (298.5, 51), (333.5, 51)), 1):
    wall("cross_screw", f"front_screw_{n}", x, z, "front", rot=30 * n)

for k in range(4):
    ch = f"channel_{k + 1}"
    for z, what, id in (
        (64.3, f"PHONO {k + 1} / LINE {2 * k + 1}", "phono"),
        (50.3, "TIMECODE OUTPUT", "timecode"),
        (36.3, f"LINE {2 * k + 2}", "line"),
    ):
        P.put(
            "rca_ch_red",
            f"rear.{ch}_{id}_r",
            at(71.5 + 45 * k, z),
            "rear",
            f"{what} R, channel {k + 1}, RCA",
            face="rear",
            label=what,
        )
        P.put(
            "rca_ch_white",
            f"rear.{ch}_{id}_l",
            at(85.5 + 45 * k, z),
            "rear",
            f"{what} L, channel {k + 1}, RCA",
            face="rear",
            label=what,
        )
    P.put(
        "phono_switch",
        f"rear.{ch}_phono_line",
        at(70.8 + 45 * k, 75.8),
        "rear",
        f"PHONO / LINE, channel {k + 1}",
        face="rear",
        label=f"PHONO {k + 1} / LINE {2 * k + 1}",
    )
    P.put(
        "ground_post", f"rear.{ch}_ground", at(78.5 + 45 * k, 19.5), "rear", f"Ground, channel {k + 1}", face="rear", label="GND"
    )
    for n, z in enumerate((57.3, 43.3), 1):
        wall("socket_screw", f"rear_{ch}_screw_{n}", 78.5 + 45 * k, z, "rear", rot=15 * (k + n))
for z, id in ((70.5, "RECORD"), (50.5, "SEND"), (30.5, "RETURN")):
    P.put("rca_out_red", f"rear.{id.lower()}_r", at(240.5, z), "rear", f"{id} R, RCA", face="rear", label=id)
    P.put("rca_out_white", f"rear.{id.lower()}_l", at(254.5, z), "rear", f"{id} L, RCA", face="rear", label=id)
for n, z in enumerate((77.5, 57.5, 37.5), 1):
    wall("socket_screw", f"rear_insert_screw_{n}", 247.5, z, "rear", rot=25 * n)
for z, part, id in (
    (72, "rca_out_red", "master_r"),
    (58, "rca_out_white", "master_l"),
    (43, "rca_out_red", "booth_r"),
    (29, "rca_out_white", "booth_l"),
):
    P.put(
        part,
        f"rear.{id}_rca",
        at(297, z),
        "rear",
        f"{id.replace('_', ' ').upper()}, RCA",
        face="rear",
        label=id.split("_")[0].upper(),
    )
for n, z in enumerate((65, 36), 1):
    wall("socket_screw", f"rear_out_screw_{n}", 304, z, "rear", rot=20 * n)
for id, (x, z) in XLR_M.items():
    turn = dict(rot_deg=-90) if "master" in id else {}
    P.put(
        "xlr_male",
        f"rear.{id}_xlr",
        at(x, z),
        "rear",
        f"{id.replace('_', ' ').upper()}, XLR",
        face="rear",
        label=id.split("_")[0].upper(),
        **turn,
    )
    wall("socket_screw", f"rear_{id}_screw_1", x + 9.9, z - 9.9 if "master" in id else z + 9.9, "rear", rot=10)
    wall("socket_screw", f"rear_{id}_screw_2", x - 9.9, z + 9.9 if "master" in id else z - 9.9, "rear", rot=40)
for id, (x, z) in XLR_F.items():
    P.put(
        "xlr_female",
        f"rear.{id}",
        at(x, z),
        "rear",
        f"{id.replace('_', ' ').upper()}, XLR",
        face="rear",
        label=id.replace("_", " ").upper(),
    )
    wall("socket_screw", f"rear_{id}_screw_1", x - 9.9, z + 9.9, "rear", rot=5)
    wall("socket_screw", f"rear_{id}_screw_2", x + 9.9, z - 9.9, "rear", rot=35)
P.put("jack_nut", "rear.fx_out", at(370.5, 72), "rear", "EXT FX OUT", face="rear", label="OUT")
P.put("jack_nut", "rear.fx_in", at(370.5, 55), "rear", "EXT FX IN", face="rear", label="IN")
P.put("rocker", "rear.power", at(361, 23.9), "rear", "POWER", face="rear", label="POWER")
P.put("inlet", "rear.ac_in", at(390, 27.9), "rear", "Mains inlet", face="rear", label="AC")
for face, x in (("left", 0), ("right", w)):
    for n, (y, z) in enumerate(((17, 73.5), (135, 73.5), (253, 73.5), (39, 46), (231, 46)), 1):
        P.place(
            "end_hole",
            f"end_hole_{face}_{n}",
            x,
            ph(y, "ANGLE_L+ANGLE_R", None, 1.0),
            ph(z, "ANGLE_L+ANGLE_R", None, 1.0),
            parent="body",
            face=face,
        )


# ---- 5. printing -----------------------------------------------------------------------------------------------------------------
TOPSRC, FRONTSRC, REARSRC = "TOP", "FRONT", "REAR"


def words(face, src, rows, **kw):
    """rows of (text, x0, x1, y0, y1) on the top, (text, x0, x1, z0, z1) on the front and rear"""
    for text, x0, x1, y0, y1 in rows:
        P.text(
            text,
            [round(v, 2) for v in (x0, y0, x1, y1)],
            src,
            face=face,
            color=kw.get("color", INK),
            **{k: v for k, v in kw.items() if k != "color"},
        )


def lines(face, src, width, *runs):
    for run in runs:
        a, b = [p[0] for p in run], [p[1] for p in run]
        P.print(
            "printed_line",
            [min(a), min(b), max(a), max(b)],
            src,
            face=face,
            points=[list(p) for p in run],
            line_mm=width,
            color=INK,
        )


def soft(points, r=0.9, n=4):
    """round the corners of an open stroke"""
    out = [tuple(points[0])]
    for a, b, c in zip(points, points[1:], points[2:]):
        la, lc = math.dist(a, b), math.dist(b, c)
        q = min(r, la / 2, lc / 2)
        p0 = [b[i] + (a[i] - b[i]) * q / la for i in (0, 1)]
        p1 = [b[i] + (c[i] - b[i]) * q / lc for i in (0, 1)]
        for k in range(n + 1):
            t = k / n
            out.append(tuple(round((1 - t) ** 2 * p0[i] + 2 * t * (1 - t) * b[i] + t * t * p1[i], 2) for i in (0, 1)))
    return out + [tuple(points[-1])]


def ring(x, y, r, dia, skip=()):
    pts = [
        [round(x + r * math.sin(math.radians(a)), 2), round(y - r * math.cos(math.radians(a)), 2)]
        for a in range(-150, 151, 30)
        if a not in skip
    ]
    P.print("printed_dots", [x - r, y - r, x + r, y + r], TOPSRC, points=pts, dot_mm=dia, color=INK)


SMALLS = (
    [(30, y) for y in (22, 51, 83.5, 129.5, 195.5, 224.5)]
    + [(x, y) for x in CHX for y in (50, 85, 119, 153)]
    + [(335, y) for y in (50, 80.5, 109.5, 138.5)]
    + [(376.5, 50), (376.5, 109.5)]
)
for x, y in SMALLS:
    ring(x, y, 13.0, 1.4)
for x in CHX:
    ring(x, 238, 15.0, 2.0)
for x in (256, 316, 376):
    ring(x, 196, 19.5, 2.6, skip=(0,))
TEN = lambda x, y: [("0", x - 9.5, x - 7.95, y, y + 1.6), ("10", x + 8.0, x + 10.1, y, y + 1.6)]
SIGN = lambda x, y: [("-", x - 9.5, x - 7.85, y + 0.62, y + 1.08), ("+", x + 8.0, x + 9.6, y, y + 1.6)]
words(
    "top",
    TOPSRC,
    [
        ("HIGH", 10.42, 17.5, 32.25, 34.42),
        *SIGN(30, 32.45),
        ("LOW", 10.42, 17.25, 61.25, 63.33),
        *SIGN(30, 61.45),
        ("VOL", 11.0, 16.75, 93.75, 95.83),
        *TEN(30, 94.0),
        ("MIC 1", 25.42, 34.5, 97.58, 100.5),
        ("ON AIR", 29.42, 36.92, 105.25, 106.92),
        ("VOL", 11.58, 17.42, 139.83, 141.92),
        *TEN(30, 140.07),
        ("MIC 2", 24.67, 35.17, 143.67, 146.58),
        ("ON AIR", 29.33, 36.92, 151.33, 153.0),
        ("CUE", 27.67, 32.17, 167.08, 168.75),
        ("MIX", 11.92, 17.17, 205.67, 207.83),
        ("CUE", 18.5, 22.17, 206.0, 207.58),
        ("PGM", 37.92, 42.83, 206.0, 207.58),
        ("VOL", 11.92, 17.67, 234.67, 236.75),
        *TEN(30, 234.95),
        ("CUE", 26.33, 34.0, 240.67, 243.58),
        ("SPLIT", 29.58, 35.92, 247.17, 248.83),
    ],
)
lines(
    "top",
    TOPSRC,
    0.4,
    soft([(24.42, 163.5), (30.0, 163.5), (30.0, 166.67)]),
    soft([(30.0, 169.17), (30.0, 172.5), (26.0, 172.5)]),
    soft([(37.1, 248.2), (46.05, 248.2), (46.05, 180.02), (14.45, 180.02), (14.45, 205.3)], 1.2),
    [(14.45, 209.2), (14.45, 233.5)],
    soft([(14.45, 238.1), (14.45, 248.2), (18.5, 248.2)], 1.2),
)
IN = [
    ("PHONO 1/", 10.08, "LINE 1", 5.67, "LINE 2", 6.67),
    ("PHONO 2/", 11.08, "LINE 3", 6.58, "LINE 4", 6.75),
    ("PHONO 3/", 10.92, "LINE 5", 6.67, "LINE 6", 6.75),
    ("PHONO 4/", 11.17, "LINE 7", 6.67, "LINE 8", 6.67),
]
for i, x in enumerate(CHX):
    a, la, b, lb, c, lc = IN[i]
    words(
        "top",
        TOPSRC,
        [
            (f"CH {i + 1}", x - 3.5 if i == 0 else x - 4.45, (81.17, 126.92, 171.83, 217.08)[i], 11.67, 14.58),
            (a, x - 19.45, x - 19.45 + la, 24.62, 26.55),
            (b, x - 19.45, x - 19.45 + lb, 27.25, 28.92),
            (c, x - 1.05, x - 1.05 + lc, 24.7, 26.42),
            ("GAIN", x - 19.95, x - 12.88, 60.12, 62.33),
            *TEN(x, 60.42),
            ("CLIP", x - 3.05, x + 2.05, 65.62, 67.33),
            ("HIGH", x - 20.05, x - 12.83, 95.17, 97.42),
            *SIGN(x, 95.42),
            ("MID", x - 19.25, x - 13.67, 129.2, 131.42),
            *SIGN(x, 129.45),
            ("LOW", x - 19.97, x - 13.0, 163.25, 165.45),
            *SIGN(x, 163.5),
            ("FILTER", x - 3.67, x + 3.67, 173.58, 175.3),
            ("A", x - 13.2, x - 11.5, 185.67, 187.35),
            ("THRU", x - 9.15, x - 3.12, 185.7, 187.42),
            ("B", x - 0.75, x + 0.8, 185.62, 187.35),
            ("CF", x + 2.87, x + 6.58, 190.52, 192.78),
            ("CUE", x - 2.25, x + 2.3, 206.6, 208.3),
            ("0", x - 11.12, x - 9.3, 250.25, 252.12),
            ("10", x + 9.38, x + 11.8, 250.25, 252.17),
            ("LEVEL", x - 20.0, x - 10.5, 256.55, 258.72),
        ],
    )
    lines(
        "top",
        TOPSRC,
        0.35,
        soft([(x - 5.45, 170.0), (x + 0.07, 170.0), (x + 0.07, 173.2)]),
        soft([(x + 0.07, 175.67), (x + 0.07, 179.1), (x - 4.0, 179.1)]),
        soft([(x - 12.55, 188.25), (x - 12.55, 191.65), (x - 10.0, 191.65)]),
        soft([(x + 0.07, 188.25), (x + 0.07, 191.65), (x - 2.6, 191.65)]),
        soft([(x - 5.5, 203.1), (x + 0.07, 203.1), (x + 0.07, 206.25)]),
        soft([(x + 0.07, 208.75), (x + 0.07, 212.12), (x - 2.62, 212.12)]),
        soft([(x + 0.03, 252.3), (x + 0.03, 257.68), (x - 9.95, 257.68)], 0.6),
    )
lines(
    "top",
    TOPSRC,
    0.33,
    soft([(219.17, 25.42), (225.0, 25.42), (231.0, 40.2), (239.67, 40.2)], 1.6),
    [(250.1, 40.2), (253.75, 40.2)],
    [(257.87, 44.25), (257.87, 46.75)],
    [(287.87, 44.1), (287.87, 46.75)],
    [(269.92, 148.42), (269.92, 157.58)],
)
words(
    "top",
    TOPSRC,
    [
        ("TRM-422", 247.67, 292.17, 11.67, 18.5),
        ("ROTARY MIXER", 272.33, 292.17, 19.75, 21.75),
        ("AUX INPUT", 245.5, 257.25, 32.25, 34.0),
        ("ENABLE", 260.92, 271.0, 47.92, 49.92),
        ("METER SELECT", 279.67, 296.17, 32.08, 33.83),
        ("BOOTH", 290.92, 299.58, 47.92, 49.92),
        ("CUE LEVEL", 244.0, 259.42, 150.42, 152.75),
        ("MASTER LEVEL", 277.08, 299.42, 150.42, 152.67),
        ("POWER", 264.92, 275.0, 158.42, 160.58),
        ("ON", 267.92, 271.92, 161.42, 163.58),
    ],
)
P.print("printed_frame", [237.67, 56.25, 265.67, 156.0], TOPSRC, line_mm=0.4, corner_r=1.2, color=INK)
P.print("printed_frame", [274.17, 56.25, 302.17, 156.08], TOPSRC, line_mm=0.4, corner_r=1.2, color=INK)
HALF = [2.38, 1.71, 1.54, 1.54, 1.44, 1.04, 0.81, 0.69, 1.08, 1.17, 1.17, 1.36, 1.42, 1.85, 1.85, 1.82]
for k, text in enumerate(METER):
    y = 63.45 + 5.5 * k
    words("top", TOPSRC, [(text, m - HALF[k], m + HALF[k], y - 0.86, y + 0.86) for m in (251.68, 288.2)])
words(
    "top",
    TOPSRC,
    [
        ("OUTPUTS", 325.42, 344.42, 28.67, 31.58),
        ("MASTER", 310.33, 322.33, 60.08, 62.33),
        *TEN(335, 60.42),
        ("BOOTH", 312.42, 322.42, 90.58, 92.83),
        *TEN(335, 90.92),
        ("HIGH", 315.05, 322.35, 119.75, 121.9),
        *SIGN(335, 120.0),
        ("LOW", 315.42, 322.33, 148.67, 150.92),
        *SIGN(335, 149.0),
        ("MAIN BUS INSERT", 330.75, 350.83, 160.58, 162.33),
        ("RES", 357.75, 363.67, 60.25, 62.42),
        *TEN(376.5, 60.55),
        ("HP", 362.58, 365.83, 72.08, 74.0),
        ("BP", 368.42, 372.0, 72.08, 74.0),
        ("LP", 374.75, 378.08, 72.08, 74.0),
        ("FILTER TYPE", 375.92, 389.33, 79.75, 81.42),
        ("FQ", 359.42, 363.5, 119.75, 121.92),
        *TEN(376.5, 120.08),
        ("FILTER", 369.92, 383.17, 127.25, 130.17),
        ("ENGAGE", 376.0, 385.0, 137.75, 139.42),
    ],
)
lines(
    "top",
    TOPSRC,
    0.4,
    soft([(322.5, 93.7), (312.02, 93.7), (312.02, 149.85), (314.4, 149.85)], 1.0),
    [(312.02, 120.8), (314.4, 120.8)],
    soft([(329.42, 157.0), (334.9, 157.0), (334.9, 160.25)]),
    soft([(334.9, 162.67), (334.9, 166.15), (331.08, 166.15)]),
    soft([(360.95, 59.8), (360.95, 34.62), (392.57, 34.62), (392.57, 138.9), (386.25, 138.9)], 1.2),
    [(360.95, 63.5), (360.95, 119.3)],
    soft([(360.95, 123.2), (360.95, 138.9), (365.0, 138.9)], 1.2),
)
RISE = [
    (2.42, 185.85),
    (2.08, 187.5),
    (1.42, 190.5),
    (0.87, 193.5),
    (0.29, 196.5),
    (0.0, 197.9),
    (-0.33, 199.5),
    (-0.62, 201.0),
    (-0.87, 202.5),
    (-1.21, 204.0),
    (-1.46, 205.5),
    (-1.75, 207.0),
    (-2.13, 208.5),
    (-2.63, 210.0),
    (-3.42, 211.5),
    (-4.4, 212.45),
    (-5.3, 212.8),
    (-6.5, 212.95),
    (-11.95, 212.95),
]
for m in (285.12, 345.05):
    lines("top", TOPSRC, 0.42, [(round(m + a, 2), b) for a, b in RISE], [(round(m - a, 2), b) for a, b in RISE])
words(
    "top",
    TOPSRC,
    [
        ("0dB", 253.67, 258.92, 175.0, 176.95),
        ("0dB", 313.2, 318.5, 175.0, 177.0),
        ("0dB", 372.83, 378.17, 175.0, 177.0),
        ("BASS", 251.0, 261.25, 215.25, 217.92),
        ("MID", 312.75, 319.58, 215.25, 217.92),
        ("HIGH", 371.83, 380.17, 215.17, 217.75),
        ("300Hz", 280.75, 289.5, 215.58, 217.5),
        ("4000Hz", 339.67, 350.5, 215.58, 217.5),
        ("A", 274.58, 277.25, 237.83, 240.58),
        ("B", 354.33, 357.33, 237.67, 240.5),
    ],
)
for x in (256, 316, 376):
    words(
        "top",
        TOPSRC,
        [
            ("-", x - 18.2, x - 15.95, 212.75, 213.17),
            ("∞", x - 15.0, x - 11.8, 212.13, 213.72),
            ("+9", x + 12.05, x + 15.4, 212.0, 213.9),
        ],
    )
P.brand([327.25, 10.75, 382.42, 19.83], TOPSRC, "maker logo with its capsule and sign")

words(
    "front",
    FRONTSRC,
    [
        ("TRM-422", 28.83, 73.17, 66.33, 73.17),
        ("ROTARY MIXER", 53.5, 73.17, 63.17, 65.05),
        ("PHONES", 47.5, 62.5, 14.75, 17.25),
        ("CROSSFADER", 303.42, 328.83, 35.83, 38.42),
        ("SLOPE", 310.17, 322.08, 30.83, 33.33),
    ],
)
lines(
    "front",
    FRONTSRC,
    0.3,
    [(303.4, 43.35), (305.0, 43.2), (306.6, 42.65), (308.6, 41.9), (309.85, 41.0), (310.95, 39.85)],
    [(311.0, 43.35), (309.3, 43.2), (307.6, 42.65), (305.75, 41.9), (304.5, 41.0), (303.35, 39.85)],
    [(321.2, 43.4), (328.85, 43.4)],
    [(321.25, 39.85), (323.7, 43.3)],
    [(328.75, 39.85), (326.35, 43.3)],
)
P.brand([327.5, 66.0, 382.5, 74.92], FRONTSRC, "maker logo with its capsule and sign", face="front")

rear = lambda u0, u1, v0, v1: (
    round(w - u1, 2),
    round(w - u0, 2),
    round(h - v1, 2),
    round(h - v0, 2),
)  # viewer's left and mm below the top face -> x and z
words(
    "rear",
    REARSRC,
    [
        ("EXT FX", 390.0, 400.0, 77.3, 79.33),
        ("OUT", 379.25, 384.42, 70.92, 72.67),
        ("IN", 380.67, 383.0, 53.92, 55.67),
        ("SWITCHED", 377.7, 385.4, 51.1, 52.3),
        ("POWER", 355.42, 366.5, 10.25, 12.33),
        ("R", 344.08, 345.5, 74.08, 75.5),
        ("L", 344.25, 345.33, 49.08, 50.5),
        ("R", 303.67, 305.0, 71.0, 72.5),
        ("L", 303.83, 304.83, 57.08, 58.5),
        ("R", 303.67, 305.0, 42.0, 43.5),
        ("L", 303.83, 304.92, 28.08, 29.5),
        ("R", 265.17, 266.5, 74.0, 75.5),
        ("L", 265.33, 266.33, 45.08, 46.5),
        ("RECORD", 241.67, 253.5, 61.67, 63.75),
        ("SEND", 244.25, 250.92, 40.67, 42.33),
        ("RETURN", 242.92, 252.33, 20.67, 22.33),
        ("UNBALANCED", 240.25, 254.5, 16.75, 18.25),
        ("L", 258.33, 259.67, 24.0, 25.5),
        ("R", 235.17, 236.42, 24.0, 25.5),
        ("P2", 355.42, 357.58, 66.17, 68.0),
        ("P3", 355.33, 357.58, 63.08, 64.92),
        ("P1", 355.67, 357.58, 60.0, 61.75),
        ("+", 351.08, 352.92, 66.25, 68.0),
        ("-", 351.08, 352.92, 63.83, 64.08),
    ],
)
P.text(
    "T2A /250V • 100-240V, 50/60Hz AC~",
    [371.25, 9.5, 372.85, 45.33],
    REARSRC,
    face="rear",
    color=INK,
    rot=90,
    note="reads from top to bottom, turned a quarter clockwise",
)
for k in range(4):
    q = 45 * k
    n1, n2 = f"PHONO {k + 1}", f"LINE {2 * k + 1}"
    words(
        "rear",
        REARSRC,
        [
            (n1, (80.83, 125.9, 170.92, 215.92)[k], (90.08, 135.6, 180.67, 225.92)[k], 77.0, 78.58),
            (n2, 80.88 + q, (86.92, 132.7, 177.75, 222.75)[k], 74.0, 75.58),
            (f"LINE {2 * k + 2}", 74.4 + q, 81.2 + q, 26.5, 28.08),
            ("GND", 68.25 + q, 72.95 + q, 18.42, 20.0),
            ("L", 89.0 + q, 90.3 + q, 30.0, 31.5),
            ("R", 65.8 + q, 67.1 + q, 30.0, 31.5),
        ],
    )
    for z0, z1, cap_h in (
        (76.75, 78.88, 1.75),
        (74.08, 75.5, 1.05),
    ):  # the switch sign: a cap over a line, high = out, low = pressed
        P.print("printed_box", [76.75 + q, z1 - cap_h, 79.55 + q, z1], REARSRC, face="rear", color=INK)
        lines("rear", REARSRC, 0.3, [(76.35 + q, z0 + 0.15), (79.95 + q, z0 + 0.15)])
    P.print("printed_frame", [62.8 + q, 7.95, 93.2 + q, 82.2], REARSRC, face="rear", line_mm=0.35, corner_r=1.0, color=INK)
    P.print("printed_box", [62.6 + q, 7.95, 93.1 + q, 13.75], REARSRC, face="rear", corner_r=0.8, color=INK)
    P.text(f"CH {k + 1}", [74.6 + q, 9.7, (80.3, 126.0, 171.4, 216.8)[k], 12.0], REARSRC, face="rear", color="#141517")
    P.print(
        "printed_box",
        [60.4 + q, 44.05, 95.5 + q, 56.6],
        REARSRC,
        face="rear",
        corner_r=0.3,
        color="#9ea1a3",
        note="halftone: white field with black dots 0.35 mm wide in a 0.72 mm triangle grid between x 63 and 93; the two ends of 2.7 mm are plain white",
    )
    P.print("printed_box", [92.8 + q, 44.05, 95.5 + q, 56.6], REARSRC, face="rear", corner_r=0.3, color=INK)
    P.print("printed_box", [60.4 + q, 44.05, 63.0 + q, 56.6], REARSRC, face="rear", corner_r=0.3, color=INK)
    P.text(
        "TIMECODE",
        [93.45 + q, 45.3, 94.95 + q, 55.4],
        REARSRC,
        face="rear",
        color="#141517",
        rot=-90,
        note="reads from bottom to top",
    )
    P.text(
        "OUTPUT",
        [60.95 + q, 46.3, 62.45 + q, 54.3],
        REARSRC,
        face="rear",
        color="#141517",
        rot=90,
        note="reads from top to bottom",
    )
    for xa, xb in ((90.7, 92.1), (65.1, 63.9)):
        lines("rear", REARSRC, 0.25, [(xa + q, 65.85), (xb + q, 65.85), (xb + q, 57.6)])
        P.print(
            "printed_icon",
            [xb + q - 0.5, 57.1, xb + q + 0.5, 58.2],
            REARSRC,
            face="rear",
            icon="arrow head pointing down",
            outline=[[xb + q - 0.5, 58.2], [xb + q + 0.5, 58.2], [xb + q, 57.1]],
            color=INK,
        )
lines(
    "rear",
    REARSRC,
    0.35,
    soft([(401.7, 82.1), (361.05, 82.1), (361.05, 47.1), (386.1, 47.1), (386.1, 74.65), (401.7, 74.65), (401.7, 82.1)], 1.0),
    soft([(347.5, 13.7), (347.5, 82.1), (290.0, 82.1), (290.0, 51.55), (310.1, 51.55), (310.1, 13.7)], 1.0),
    soft([(288.6, 82.1), (263.35, 82.1), (263.35, 13.7)], 1.0),
    soft([(262.0, 82.1), (233.3, 82.1), (233.3, 13.7)], 1.0),
    soft([(262.0, 60.7), (233.3, 60.7)], 1.0),
    soft([(44.0, 77.0), (44.0, 13.7)], 0.5),
    [(13.7, 77.0), (13.7, 13.7)],
)
for text, a, b, c0, c1 in (
    ("MASTER", 62.3, 99.9, 75.4, 89.2),
    ("BOOTH", 100.7, 146.5, 118.2, 129.2),
    ("MASTER INSERT", 147.3, 176.8, 149.8, 174.0),
    ("MIC 2", 366.4, 396.8, 376.9, 385.8),
):
    x0, x1, z0, z1 = rear(a, b, 74.25, 80.1)
    P.print("printed_box", [x0, z0, x1, z1], REARSRC, face="rear", corner_r=0.8, color=INK)
    x0, x1, z0, z1 = rear(c0, c1, 76.0, 78.3)
    P.text(text, [x0, z0, x1, z1], REARSRC, face="rear", color="#141517")
x0, x1, z0, z1 = rear(366.0, 396.5, 5.8, 11.5)
P.print("printed_box", [x0, z0, x1, z1], REARSRC, face="rear", corner_r=0.8, color=INK)
x0, x1, z0, z1 = rear(377.5, 385.0, 7.3, 9.6)
P.text("MIC 1", [x0, z0, x1, z1], REARSRC, face="rear", color="#141517")
P.print("printed_box", [349.58, 68.55, 358.92, 71.92], REARSRC, face="rear", color=INK)
P.text("XLR", [352.4, 69.45, 356.2, 70.95], REARSRC, face="rear", color="#141517")
P.print("printed_frame", [349.58, 59.17, 358.92, 71.92], REARSRC, face="rear", line_mm=0.3, corner_r=0.05, color=INK)
lines("rear", REARSRC, 0.3, [(349.6, 65.55), (358.9, 65.55)], [(349.6, 62.45), (358.9, 62.45)], [(354.25, 59.2), (354.25, 68.6)])
P.print(
    "printed_lines",
    [350.92, 59.92, 353.0, 61.83],
    REARSRC,
    face="rear",
    points=[[352.3, 61.8, 351.2, 61.2], [351.0, 59.95, 351.45, 61.3], [351.75, 59.95, 352.2, 61.6], [352.5, 59.95, 352.95, 61.6]],
    line_mm=0.25,
    color=INK,
    note="ground sign",
)
P.brand([387.67, 55.75, 402.33, 68.92], REARSRC, "round maker sign", face="rear")

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------------
P.check("case width in the drawing", 410.0, 410, "SPEC", 0.5)
P.check("overall depth: rear wall to front wall 270.0, RCA sockets 7.3, slope knob 6.5", 283.8, 285, "SPEC", 1.0)
P.check("overall height: feet 6.0, case 82.0, large knob 16.75", 104.75, 105, "SPEC", 1.0)
P.gaps = [
    "inside: no photo of the open mixer was found; the maker's photos of the spare boards show the parts that carry the sockets, pots and lights.",
]
P.brief = dict(
    summary="Black steel club mixer with 35 glossy fluted knobs with aluminium discs, 12 nickel toggles, two double meters of 16 LEDs, a 45 mm crossfader, white printing and a full rear panel.",
    start_from="Omnitronic TRM-402 shares the three knobs, the sockets and the case build.",
    new_shapes=[
        "fluted knob with skirt and sunk aluminium disc in three sizes",
        "nickel bat toggle",
        "RCA field with halftone band on the rear wall",
        "XLR female with PUSH latch",
    ],
)
P.play = [
    "The toggle over each channel chooses PHONO / LINE or LINE.",
    "A / THRU / B toggles send a channel to a side of the crossfader.",
    "BASS, MID and HIGH isolator knobs cut or lift a band of the whole mix.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
