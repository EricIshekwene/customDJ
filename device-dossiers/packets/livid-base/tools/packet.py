"""Livid Instruments Base (version I, 2013) packet.
Run:  /home/user/envs/measure/bin/python tools/packet.py      (from the packet folder; needs the private raw folder)

Where the numbers come from
  TOP, HERO   two maker pictures of the same lit unit, straight from above and high from the front right, 2,560 px
  BON, SIDE   two bonedo photos of one real unit, high from the front left (5,564 px) and square on the left end (5,920 px)
              All four cameras were solved together on pad middles, letters, light spots, screws and the outline: 0.5, 1.7, 1.3 and 1.3 px
              (0.1 to 0.3 mm). Scale: the best fit between the published width and depth (0.3 % each way).
  BOTTOM      photo of a used unit from below: feet, rails with grooves, plate, label (about 1 mm)
x runs right from the player's left end plate, y from the rear edge toward the player, z up from the desk; "level" = against the rubber top.
Base II (June 2014) is a different case: see P.extra['base_ii']."""

import os, sys, json, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "livid-base"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ==== sources =========================================================================================================
af, bo, dj = "audiofanzine_livid-instruments-base-", "bonedo_Livid_Instruments_Base_", "djworx_livid-base-review_"
P.source(
    "TOP",
    af + "ii-2029194.png",
    title="Maker picture, straight from above, lit, 2,560 px (filed under Base II, shows version I)",
    tag="photo",
    tol=0.3,
)
P.source("HERO", af + "ii-2029174.png", title="Maker picture, high from the front right, lit, 2,560 px", tag="photo", tol=0.3)
P.source(
    "BON",
    bo + "01_Frontal.jpg",
    title="bonedo photo: real unit switched off, high from the front left, 5,564 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "LIT",
    bo + "02_LightsOn.jpg",
    title="bonedo photo: real unit with every light on, nearly straight from above, 2,462 px",
    tag="photo",
    tol=0.4,
)
P.source("SIDE", bo + "03_Side.jpg", title="bonedo photo: left end square on, 5,920 px", tag="photo", tol=0.2)
P.source("CORNER", bo + "04_Corner.jpg", title="bonedo photo: rear right corner, wells, window, buttons, right end plate")
P.source("STRIPS", "bonedo_Base2.jpg", title="bonedo close-up: light spots in the slider wells")
P.source("BOTTOM", af + "5639034.jpg", title="Used unit from below: feet, rails, bottom plate, label", tag="photo", tol=1.0)
P.source("USED_TOP", af + "5639033.jpg", title="Used unit switched off, from above")
P.source("DW_FRONT", dj + "1.jpg", title="DJWORX photo: unit from the front, switched off")
P.source("DW_NAME", dj + "2.jpg", title="DJWORX close-up: film in the master well, rubber grain")
P.source("DW_USB", dj + "3.jpg", title="DJWORX photo: left end with USB-B socket, screw and rail end")
P.source("DW_LIT", dj + "4.jpg", title="DJWORX close-up: wells, light spots, display, lit pads")
P.source("DW_KEYS", dj + "5.jpg", title="DJWORX close-up: pads and buttons, switched off", tag="photo", tol=0.4)
P.source("DW_FILM", dj + "7.jpg", title="DJWORX close-up: film, display window, button 1")
P.source("CDM", "cdm_baseangle.jpg", title="Create Digital Music photo: lit unit on a table")
P.source("CDM_USB", "cdm_base2.jpg", title="Create Digital Music photo: USB cable in the left end")
P.source("DJTT_FRONT", "pcdn_livid-base-front2.jpg", title="DJ TechTools photo: unit upright, straight on, every light on")
P.source("BOARD", "pcdn_livid-base-circuit-board.jpg", title="DJ TechTools photo: the bare main board")
P.source("MAKER_FRONT", "earmilk_base_01_front-copy.jpg", title="Maker picture, low from the front: front rail")
P.source("B2_TOP", "djworx_BASE_front_02_highres.jpg", title="Base II, maker picture straight from above")
P.source("B2_SOCKETS", "amazona_BaseII_Buchsen.jpg", title="Amazona photo: Base II, end with USB-B and power socket")
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/einzelansicht/livid-instruments-base-test.html",
    kind="page",
    title="bonedo review: 260 x 279 x 19 mm, 30 mm with feet, 1.4 kg; functions",
)
P.source(
    "DJTT",
    url="https://djtechtools.com/2013/10/01/review-livid-instruments-base-controller",
    kind="page",
    title="DJ TechTools review: 11 x 10.25 x 0.75 in, 3 lb, controls, 7 banks",
)
P.source(
    "DJWORX",
    url="https://djworx.com/review-livid-base-grid-controller/",
    kind="page",
    title="DJWORX review: aluminium frame, four rubber feet, one USB socket",
)
P.source(
    "SOS",
    url="https://www.soundonsound.com/reviews/livid-instruments-base",
    kind="page",
    title="Sound on Sound review: about 27 mm thick without the feet, only the silicone buttons stand proud",
)
P.source(
    "AMAZONA",
    url="https://www.amazona.de/test-livid-instruments-base-controller/",
    kind="page",
    title="Amazona review: 26 x 28 cm, pads about 25 x 25 mm",
)
P.source(
    "MR2",
    url="https://www.musicradar.com/reviews/tech/livid-instruments-base-ii-626499",
    kind="page",
    title="MusicRadar review of Base II: one inch wider and deeper, raised pads, mains socket",
)
P.source(
    "NAMM",
    url="https://musicradar.com/news/tech/namm-2013-video-livid-instruments-base-announced-569943",
    kind="page",
    title="MusicRadar news, January 2013: Base announced",
)

J = lambda v, how=None, tol=0.3, src="TOP+HERO+BON+SIDE": photo(v, src, how, tol)
T = lambda v, how=None, tol=0.3, src="TOP": photo(v, src, how, tol)
S = lambda v, how=None, tol=0.2, src="SIDE": photo(v, src, how, tol)
B = lambda v, how=None, tol=1.0, src="BOTTOM": photo(v, src, how, tol)

# ==== colours, read off the pictures ===================================================================================
ALU, RUB, WELL, FILM, PADC, KEYC, WIN, FOOTC, INK = (
    "#141415",
    "#1d1d1e",
    "#19191a",
    "#202023",
    "#e7eeee",
    "#d5dce1",
    "#131113",
    "#0e0e10",
    "#f2f2ee",
)

# ==== body =============================================================================================================
W = J(280.3, "over both end plates; scale fitted to width and depth together", 0.6)
D = J(259.5, "end plate, rear to front", 0.6)
HT = 31.5
H = S(HT, "rubber top above the desk: 23.6 above the lower edge of the end plate, feet 7.95 below that", 0.7)
FOOT = S(
    7.95,
    "from the desk to the lower edge of the end plate: near edge of the contact ring of both feet against the build; the underside photo gives 7.6",
    0.6,
)
LOWZ, LIPZ, TOPZ = -23.57, -24.98, 1.81  # levels of the end plate: lower edge, lower lip, upper lip
P.identity = dict(
    brand="Livid Instruments",
    model="Base",
    maker="Livid Instruments, Austin, Texas (label on the underside)",
    category="pad controller",
    version="version I; the packet describes this one",
    year_released=tp(2013, "NAMM", "announced January 2013"),
    status="discontinued",
    colours=["black"],
    naming='Show as "in the style of a flat 32-pad touch controller"; never as the maker\'s product.',
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=J(2.6, "corner of the end plates seen from the end is larger; seen from above the corners are nearly square", 1.0),
    published=dict(
        width_mm=tp(279.4, "DJTT", "11 in"),
        depth_mm=tp(260.35, "DJTT", "10.25 in"),
        thickness_mm=tp(27, "SOS", "about, without the feet"),
        height_mm=tp(30, "BONEDO", "with feet; 19 without. Both disagree with the photos"),
        weight_kg=tp(1.4, "BONEDO", "3 lb at DJ TechTools"),
    ),
    measured=dict(
        total_height_mm=S(33.3, "upper lip of the end plates above the desk", 0.7),
        thickness_without_feet_mm=S(26.8, "end plate, lower lip to upper lip", 0.4),
    ),
    feet=dict(count=4, dia_mm=17.4, centres_mm=[[27.9, 38.5], [252.4, 38.5], [27.9, 220.0], [252.4, 220.0]]),
    engine=dict(
        body_color=ALU, face_color=ALU, top_color=RUB, legend_color=INK, top_roughness=0.75, top_metalness=0.0, body_roughness=0.4
    ),
    note="An aluminium frame: two flat end plates with rounded noses, a round-nosed rail along the rear and one along the front, a bottom plate, and one moulded rubber sheet as the top. The sheet lies level with the end plates; rails and noses rise about 1 to 2 mm above it.",
)
P.materials = [
    dict(
        part="end plates, rails",
        material="aluminium (SOS, DJTT)",
        finish="black, satin, fine even grain; edges and the round of the rails shine",
        color=ALU,
        src="SIDE+DW_USB+DW_FRONT",
    ),
    dict(part="bottom plate", material="aluminium (est)", finish="black, matt, fine grain", color="#1b1b1e", src="BOTTOM"),
    dict(
        part="top",
        material="rubber or silicone (SOS: rubberised)",
        finish="matt, soft, very fine grain, shows dust",
        color=RUB,
        src="BON+DW_NAME",
        note="#212224 in BON, #1d1d1c in TOP",
    ),
    dict(
        part="pads and buttons",
        material="translucent silicone",
        finish="milky white, satin",
        color=PADC,
        src="BON+DW_KEYS",
        note="buttons slightly bluish #c1c9cf to #e0e4e8; grey #76797a on the dark maker picture",
    ),
    dict(
        part="film in the wells",
        material="dark translucent plastic film (est)",
        finish="coarse sparkling grain",
        color=FILM,
        src="DW_NAME+DW_FILM",
        note="#2e2e2a lit from above",
    ),
]
P.specs = dict(
    pads="32, velocity and polyphonic aftertouch, do not move (BONEDO, SOS)",
    sliders="9 touch sliders with 8 lights each (SOS)",
    touch_buttons="8, two lights each (SOS, DJWORX)",
    buttons="8 silicone buttons that move, two lights each (SOS, DJWORX)",
    display="2-digit red 7-segment (SOS)",
    banks="7 (DJTT)",
    power="USB bus, no socket for a power supply (SOS)",
    weight_kg=1.4,
    in_the_box="unit, USB cable, registration card, card of the final check, stickers (SOS, DJWORX)",
)
P.io = [dict(panel="left", what="USB type B, near the rear edge", count=1)]
P.check("Width", W, 279.4, "DJTT", 0.5)
P.check("Depth", D, 260.35, "DJTT", 0.5)
P.check("Thickness without the feet", TOPZ - LIPZ, 27, "SOS", 3)
P.check("Pads, edge to edge (about 25 mm)", 25.4, 25, "AMAZONA", 4)
P.check("Lights in one slider", 8, 8, "SOS", 0)
P.check("Controls: pads, sliders, touch buttons, buttons", 32 + 9 + 8 + 8, 57, "DJTT", 0)


# ==== outlines =========================================================================================================
def at(*a, **k):
    return dict(at=[round(float(v), 3) for v in a], **k)


def cham(w, d, c):
    return [
        [-w / 2 + c, -d / 2],
        [w / 2 - c, -d / 2],
        [w / 2, -d / 2 + c],
        [w / 2, d / 2 - c],
        [w / 2 - c, d / 2],
        [-w / 2 + c, d / 2],
        [-w / 2, d / 2 - c],
        [-w / 2, -d / 2 + c],
    ]


def soft(poly, t):
    """every corner cut once more by t: the soft ends of the cut corners"""
    out = []
    for i, (x, y) in enumerate(poly):
        for a, b in (poly[i - 1], poly[(i + 1) % len(poly)]):
            n = math.hypot(a - x, b - y)
            out.append([round(x + (a - x) * t / n, 3), round(y + (b - y) * t / n, 3)])
    return out


def moved(poly, x, y):
    return [[round(a + x, 3), round(b + y, 3)] for a, b in poly]


# end plate: [mm from its rear or front tip, level]; mean of the rear and the front half (they agree within 0.5)
UP = [
    [0, -5.6],
    [0.1, -3.91],
    [0.25, -2.66],
    [0.5, -2.07],
    [0.75, -1.64],
    [1.25, -0.97],
    [1.75, -0.46],
    [2.5, 0.11],
    [3.25, 0.57],
    [4.25, 1.05],
    [5.5, 1.4],
    [7, 1.69],
    [8.5, 1.79],
    [9.6, 1.81],
    [10.2, 1.56],
    [10.7, 0.91],
    [11.2, 0.55],
    [11.8, 0.37],
    [12.5, 0.3],
]
LO = [
    [0.1, -7.11],
    [0.25, -8.38],
    [0.5, -9.81],
    [0.75, -10.96],
    [1.25, -12.74],
    [1.75, -14.15],
    [2.5, -15.84],
    [3.25, -17.24],
    [4.25, -18.76],
    [5.5, -20.23],
    [7, -21.66],
    [8.5, -22.81],
    [9.6, -23.4],
    [10.7, -23.98],
    [11.8, -24.41],
    [12.5, -24.62],
    [13.5, -24.81],
    [15, -24.93],
    [17, -24.96],
    [19, -24.98],
    [20.3, -24.9],
    [20.8, -24.7],
    [21.2, -24.33],
    [21.8, -23.89],
    [22.5, -23.67],
    [24, -23.57],
]
hd = float(D) / 2
END = [[round(y - hd, 2), round(z - LIPZ, 2)] for y, z in LO[::-1] + UP] + [
    [round(hd - y, 2), round(z - LIPZ, 2)] for y, z in UP[::-1] + LO
]


def inward(L, off):
    out = []
    for i, (y, z) in enumerate(L):
        a, b = L[max(i - 1, 0)], L[min(i + 1, len(L) - 1)]
        ty, tz = b[0] - a[0], b[1] - a[1]
        n = math.hypot(ty, tz)
        out.append([y + off * tz / n, z - off * ty / n])
    return out


CREST = [q for q in UP if q[0] <= 9.6]
NOSE = inward(
    [q for q in LO[::-1] if q[0] <= 13] + CREST, 0.95
)  # from below the nose up and over to the crest, 0.95 inside the end plate
RAIL_LOW = LIPZ + 0.95
groove = lambda y: [[y + 0.4, RAIL_LOW], [y + 0.3, RAIL_LOW + 0.5], [y - 0.3, RAIL_LOW + 0.5], [y - 0.4, RAIL_LOW]]
RAIL = (
    NOSE
    + [[10.0, 0.6], [10.0, -3.4], [9.0, -3.4], [9.0, -21.5], [22.3, -21.5], [22.3, RAIL_LOW]]
    + groove(20.3)
    + groove(17.9)
    + groove(14.6)
)
RAIL_Y = (0.95 + 22.3) / 2
RAILP = [[round(y - RAIL_Y, 2), round(z - RAIL_LOW, 2)] for y, z in RAIL]
T_END, GAP = 3.6, 0.4
SCREW_Y, SCREW_Z = (7.8, 128.9, 250.7), -10.9
USB_Y, USB_Z = 27.4, -11.1
HOLES = lambda s: [
    dict(cyl=[9.0, 1.5], axis=[s, 0, 0], cut=True, **at(-s * (T_END / 2 + 0.3), y - hd, SCREW_Z - LIPZ)) for y in SCREW_Y
]
USBH = dict(box=[13.1, 12.1, 9], r=1.5, axis=[1, 0, 0], cut=True, **at(-4.5, USB_Y + 0.15 - hd, USB_Z + 0.05 - LIPZ))

ends = [
    ("SIDE", "outline"),
    ("DW_USB", "nose, screw and grain, close"),
    ("CORNER", "right end plate with two screws"),
    ("HERO", "right end plate"),
]
edims = dict(
    thickness=J(T_END, "x 0 to 3.2 ... 4.0; a dark line follows", 0.4, "TOP+BON"),
    nose_above_rubber=S(1.81, "upper lip; 2.1 at the rear and 1.5 at the front", 0.4),
    middle_edge_above_rubber=S(0.3, "between the noses the edge is level with the rubber", 0.3),
    lower_lip=S(1.4, "the nose reaches this much below the straight lower edge, y 10 to 22 from each tip", 0.2),
    screw_hole_dia=S(9.0, "ring round each screw", 0.2),
    screw_hole_depth=est(1.2, "head lies just below the face", 0.5),
    edge_r=est(0.5, "edges broken: a thin bright line all round", 0.3),
)


def endplate(id, name, s, extra, ref, note):
    P.part(
        id,
        name,
        "chassis",
        dict(w=edims["thickness"], d=D, h=S(26.8, "lower lip to upper lip", 0.4)),
        dims=dict(
            edims,
            **(
                dict(
                    usb_hole_w=S(13.1, "y 21.0 to 34.1"),
                    usb_hole_h=S(12.1, "level -5.0 to -17.1"),
                    usb_hole_r=S(1.5, "corners", 0.4),
                )
                if extra
                else {}
            ),
        ),
        profile=dict(
            kind="solids",
            what="flat plate cut out along the measured outline; heights count from its lower lip",
            base="lower lip",
            c="photo",
            src="SIDE",
            tol=0.2,
            solids=[dict(pts=END, d=T_END, turn=90, round=0.45)] + extra + HOLES(s),
        ),
        look=dict(type="chassis"),
        material="aluminium",
        colour=ALU,
        finish="black, satin, very fine grain, thin bright line on the edges",
        detail=[
            "Long flat middle, both ends grow into a round nose: 1.8 above the rubber, 1.4 below the lower edge.",
            "The step from nose to middle is a small hollow curve 10 to 12 mm from the tip.",
            note,
        ],
        mount="three countersunk Phillips screws into the rails and the frame",
        refs=ref,
        build=[
            "Extrude the outline by the thickness.",
            "Break the edges.",
            "Countersink the three screw holes." + (" Cut the USB hole." if extra else ""),
        ],
        unknown=["true thickness (seen only from above)"],
    )


endplate(
    "end_left",
    "Left end plate with the USB hole",
    1,
    [USBH],
    ends,
    "One rounded square hole for the USB socket, 21 to 34 mm from the rear tip. No print.",
)
endplate(
    "end_right",
    "Right end plate",
    -1,
    [],
    [("CORNER", "right end plate with two screws"), ("HERO", "right end plate"), ("CDM", "right end plate")],
    "Plain, no opening, no print.",
)
RAILW = float(W) - 2 * T_END - 0.1
P.part(
    "rail",
    "Rail with a round nose (rear and front, mirrored)",
    "chassis",
    dict(
        w=J(RAILW, "between the end plates", 0.6),
        d=J(21.35, "nose tip to the seam of the bottom plate", 0.8, "SIDE+BOTTOM"),
        h=S(round(max(z for _, z in RAIL) - RAIL_LOW, 2), "0.95 inside the outline of the end plate all round", 0.4),
    ),
    dims=dict(
        inset_from_end_plate=T(0.95, "all round", 0.2, "TOP+BON"),
        top_width=T(9.0, "seen from above, nose tip to the dark line before the rubber", 0.4),
        groove_w=B(0.8, "three grooves in the underside", 0.4),
        groove_depth=est(0.5, "dark lines", 0.3),
        groove_from_edge=[B(14.6), B(17.9), B(20.3)],
        wall=est(2.0, "extruded profile; the inside is hidden", 1.0),
    ),
    profile=dict(
        kind="solids",
        what="cross-section seen from the end, y toward the middle of the unit; heights count from its lowest face",
        base="lowest face of the rail",
        c="photo",
        src="SIDE+TOP+BOTTOM",
        tol=0.4,
        solids=[dict(side=RAILP, w=round(RAILW, 2))],
    ),
    look=dict(type="chassis"),
    material="aluminium extrusion",
    colour=ALU,
    finish="black, satin; one long soft highlight on the round",
    detail=[
        "Plain nose, no print, no opening at the rear or the front.",
        "Three fine grooves run along the underside between the nose and the bottom plate.",
        "A dark line about 0.6 wide separates it from the rubber top.",
    ],
    mount="held by the end plates (screws near both tips)",
    refs=[
        ("DW_FRONT", "front rail, whole length"),
        ("MAKER_FRONT", "front rail from the front"),
        ("BOTTOM", "grooves"),
        ("DW_USB", "rear rail from its end"),
    ],
    build=["Extrude the cross-section between the end plates.", "Mirror it for the front."],
    unknown=["inside of the profile"],
)
P.part(
    "bottom_plate",
    "Bottom plate",
    "plate",
    dict(
        w=J(RAILW, "between the end plates", 0.8, "BOTTOM"),
        d=B(214.9, "seam to seam, 22.3 from each edge"),
        h=est(1.5, "usual sheet", 0.7),
    ),
    look=dict(type="plate"),
    material="aluminium (est)",
    colour="#1b1b1e",
    finish="matt black, fine grain",
    detail=[
        "Flat, no vents, no screws except those of the four feet.",
        "Its outside lies level with the lower edge of the end plates.",
    ],
    refs=[("BOTTOM", "whole underside"), ("SIDE", "lower edge")],
    build=["Flat sheet between the rails.", "Four holes for the foot screws."],
    unknown=["thickness"],
)
FR = [
    [0, 2.8],
    [3.2, 2.8],
    [3.4, 0.3],
    [4.3, 0],
    [5.6, 0.35],
    [7.2, 1.5],
    [8.3, 3.3],
    [8.7, 5.0],
    [8.6, 6.8],
    [8.4, 7.95],
    [0, 7.95],
]
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=B(17.4, "widest place"), h=FOOT),
    dims=dict(
        hole_dia=B(6.6, "hole for the screw"),
        contact_dia=B(8.6, "ring that touches the desk"),
        hole_depth=est(3.0, "screw head lies deep inside", 1.0),
    ),
    profile=dict(kind="revolve", rz=FR, base="desk", c="photo", src="BOTTOM+SIDE", tol=0.8),
    look=dict(type="foot"),
    material="rubber",
    colour=FOOTC,
    finish="satin black",
    detail=["A round dome that gets narrower toward the desk, with a screw in the middle."],
    mount="screw through the middle",
    refs=[("BOTTOM", "all four"), ("SIDE", "two feet from the side"), ("B2_SOCKETS", "same kind of foot on Base II, close")],
    build=["Revolve the outline."],
)
cross = lambda z: [dict(box=[4.4, 1.0, 1.2], cut=True, **at(0, 0, z)), dict(box=[1.0, 4.4, 1.2], cut=True, **at(0, 0, z))]
P.part(
    "foot_screw",
    "Screw in the foot",
    "screw",
    dict(dia=B(5.6, "head seen in the hole"), h=est(2.0, "pan head", 0.7)),
    profile=dict(
        kind="solids", base="head seat", c="est", src="BOTTOM", tol=0.7, solids=[dict(cyl=[5.6, 2.0], bevel=0.7)] + cross(1.1)
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#8d8f92",
    finish="bright zinc, Phillips cross",
    refs=[("BOTTOM", "all four"), ("SIDE", "feet")],
    build=["Pan head with a Phillips cross."],
)
P.part(
    "end_screw",
    "Countersunk screw of the end plates",
    "screw",
    dict(dia=S(7.4, "head", 0.2), h=est(1.0, "visible part of the head", 0.4)),
    dims=dict(cross_len=S(4.4, "Phillips cross", 0.3), cross_w=S(1.0, "arms", 0.3)),
    profile=dict(
        kind="solids",
        base="seat 0.2 mm above the floor of the recess",
        c="photo",
        src="SIDE",
        tol=0.3,
        solids=[dict(cyl=[7.4, 1.0], bevel=0.25)] + cross(0.3),
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#101011",
    finish="black oxide, satin; cross worn to bare metal in places",
    refs=[("SIDE", "three on the left end"), ("DW_USB", "one, very close"), ("CORNER", "two on the right end")],
    build=["Flat head with a Phillips cross."],
)

# ==== the rubber top ====================================================================================================
PX, PY_, X0, Y0 = 27.51, 27.59, 28.15, 137.25
WX, WP, TY, SY = 28.8, 27.42, 35.6, 84.9
MX, MY, DX, DY, BX, BY, BP = 252.35, 57.8, 252.45, 108.65, 252.45, 129.5, 14.23
OP, OPC, WELLD = 25.7, 3.4, 3.0
RW, RD, RT = 272.5, 238.3, 4.0
cx, cy = float(W) / 2, hd
loc = lambda x, y: (x - cx, y - cy)
holes = [moved(soft(cham(OP, OP, OPC), 0.8), *loc(X0 + PX * i, Y0 + PY_ * j)) for j in range(4) for i in range(8)] + [
    moved(cham(18.6, 9.1, 1.3), *loc(BX, BY + BP * n)) for n in range(8)
]
SOL = [dict(xy=[[-RW / 2, -RD / 2], [RW / 2, -RD / 2], [RW / 2, RD / 2], [-RW / 2, RD / 2]], holes=holes, h=RT)]
well = lambda x, y, w, d, run, deep: dict(
    inset=[[run + 0.02, -0.02], [run, 0], [0, deep], [0, deep + 1]], w=w, d=d, r=0.4, cut=True, **at(*loc(x, y), RT - deep)
)
thru = lambda x, y, w, d: dict(box=[w, d, RT + 2], r=0.4, cut=True, **at(*loc(x, y), -1))
for i in range(8):
    x = WX + WP * i
    SOL += [
        well(x, TY, 24.9, 24.8, 3.0, WELLD),
        thru(x, TY + 0.1, 18.9, 18.8),
        well(x, SY, 24.9, 68.8, 3.0, WELLD),
        thru(x, SY + 0.05, 18.9, 62.7),
    ]
SOL += [
    well(MX, MY, 24.9, 68.7, 3.0, WELLD),
    thru(MX, MY, 18.7, 62.5),
    well(DX, DY, 26.4, 23.4, 2.4, 1.4),
    thru(DX, DY, 21.5, 18.7),
]
SOL += [dict(box=[1.8, 101.6, 1], cut=True, **at(*loc(X0 + PX * (i + 0.5), Y0 + 1.5 * PY_), RT - 0.4)) for i in range(7)] + [
    dict(box=[211.5, 1.8, 1], cut=True, **at(*loc(X0 + 3.5 * PX, Y0 + PY_ * (j + 0.5)), RT - 0.4)) for j in range(3)
]
SOL += [
    dict(
        inset=[[0, -0.5], [0, -0.35], [1.2, 0.45]],
        w=7.2,
        d=7.2,
        r=0.4,
        turn=45,
        **at(*loc(X0 + PX * (i + 0.5), Y0 + PY_ * (j + 0.5)), RT),
    )
    for i in range(7)
    for j in range(3)
]
M = lambda v, how, tol=0.4: photo(v, "TOP+BON", how, tol)
P.part(
    "rubber_top",
    "Rubber top, one moulded sheet",
    "plate",
    dict(
        w=T(RW, "x 3.9 to 276.4", 0.5),
        d=T(RD, "y 10.6 to 248.9", 0.4),
        h=est(RT, "hidden; the wells are 3.0 deep and end on the film", 1.0),
    ),
    dims=dict(
        pad_opening_w=M(OP, "opening of a pad, square with cut corners", 0.3),
        pad_opening_cut=M(OPC, "leg of the cut corner"),
        web_w=M(1.85, "bar between two pads", 0.3),
        web_below_top=photo(0.4, "SIDE+BON", "bars lie a little lower than the panel: 0.15 and 0.5 to 0.8", 0.3),
        pitch_x=J(PX, "pad columns", 0.03),
        pitch_y=J(PY_, "pad rows", 0.05),
        stud_top_side=photo(4.8, "SIDE+BON", "raised square standing on its tip at each of the 21 crossings", 0.4),
        stud_foot_side=photo(7.2, "SIDE+BON", "its sloped sides reach the cut corners of the pads", 0.6),
        stud_above_top=photo(
            0.45, "SIDE+BON", "0.5 in SIDE, where they stand clear of the pads; 0.0 in BON, which sees heights poorly", 0.35
        ),
        stud_above_web=photo(0.85, "SIDE+BON", "sloped sides", 0.3),
        well_depth=M(WELLD, "rubber wall ends on the film: 2.4 to 3.3 in ten corners seen in two pictures", 0.5),
        well_rim_w=M(24.9, "upper edge of every well"),
        well_floor_w=M(18.9, "visible film", 0.3),
        touch_rim_d=M(24.8, "upper edge"),
        touch_floor_d=M(18.8, "visible film", 0.3),
        slider_rim_d=M(68.8, "upper edge"),
        slider_floor_d=M(62.7, "visible film", 0.3),
        well_pitch=M(WP, "columns; 0.09 less than the pads", 0.05),
        rib_w=M(2.5, "bar between two wells, at the top"),
        display_rim_w=M(26.4, "bevel round the window"),
        display_rim_d=M(23.4, "bevel round the window"),
        display_open_w=M(21.5, "straight opening below the bevel", 0.3),
        display_open_d=M(18.7, "straight opening below the bevel", 0.3),
        display_bevel_depth=M(1.4, "three corners in two pictures", 0.4),
        button_opening_w=photo(18.6, "BON", "x 243.3 to 261.8", 0.4),
        button_opening_d=photo(9.1, "BON+DW_KEYS", "narrow gap on the long sides", 0.5),
        button_opening_cut=photo(1.3, "BON+DW_KEYS", "corners", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="sheet with 32 pad and 8 button openings, 17 wells with sides sloping at 45 degrees, the bevelled display opening and 21 studs; heights count from its underside",
        base="underside",
        c="photo",
        src="TOP+BON+SIDE",
        tol=0.4,
        solids=SOL,
    ),
    look=dict(type="plate"),
    material="rubber or silicone",
    colour=RUB,
    finish="matt, soft, very fine grain",
    printed=["numerals 1 to 8 twice", "one diamond, two triangles", "two names: leave blank"],
    detail=[
        "The sides of all wells slope at about 45 degrees; the front and right sides catch the light and look lighter.",
        "Pads lie in cut-cornered openings; the bars between them lie 0.4 below the top.",
        "21 raised four-sided studs with sloped flanks mark the crossings of the pad field.",
        "A thin bright line at the front edge (DW_KEYS) shows where the sheet ends in front of the rail.",
    ],
    mount="let in between rails and end plates",
    refs=[
        ("BON", "whole top"),
        ("CORNER", "wells and studs from the side"),
        ("DW_KEYS", "pad field close"),
        ("DW_NAME", "grain"),
        ("TOP", "plan"),
    ],
    build=[
        "Sheet with the pad and button openings.",
        "Cut the 17 wells and the display opening with sloped sides.",
        "Lower the bars, add the 21 studs.",
    ],
    unknown=["true thickness", "whether a carrier plate lies under it"],
)

# ==== pads and buttons ===================================================================================================
PAD_IN = [[0, 0], [0, 2.55], [0.3, 2.85], [0.8, 3.1], [1.5, 3.2]]  # its top is 0.2 above the rubber, its rim 0.45 below
pad_poly = soft(cham(25.4, 25.4, 3.4), 0.8)
P.part(
    "pad",
    "Pad",
    "pad",
    dict(
        w=M(25.4, "visible part; 25.3 to 25.6 on both pictures", 0.3),
        d=M(25.4, "visible part", 0.3),
        h=photo(
            0.2,
            "SIDE",
            "flat middle: seen at 9 degrees the pads hide the bars behind them, so it stands at least 0.5 above the bars; MusicRadar calls the pads flush",
            0.3,
        ),
    ),
    dims=dict(
        corner_cut=M(3.4, "leg of the cut corner, its ends softened"),
        rim_below_top=photo(0.45, "BON+SIDE", "the soft edge runs down into the opening; 0.8 in BON, 0.2 to 0.5 in SIDE", 0.4),
        edge_round_w=photo(1.5, "DW_KEYS", "soft edge", 0.4),
        opening_w=M(OP, "in the rubber top", 0.3),
        opening_d=M(OP, "in the rubber top", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="cut-cornered block, wide soft top edge; height 0 is the rubber top, the block goes on below it",
        base="rubber top",
        c="photo",
        src="BON+DW_KEYS",
        tol=0.4,
        solids=[
            dict(
                xy=pad_poly,
                h=3.2,
                within=dict(inset=PAD_IN, w=25.4, d=25.4, r=1.2, **at(0, 0, -3.0)),
                glow=0.12,
                **at(0, 0, -3.0),
            )
        ],
    ),
    look=dict(type="performance_pad", style="pad_rgb"),
    light=dict(
        colour="#e8f4ff", where="one RGB light under the middle: a bright spot of about 8 mm that fades toward the edge", off=PADC
    ),
    material="translucent silicone",
    colour=PADC,
    finish="milky white, satin",
    detail=[
        "The four corners are cut at 45 degrees with soft ends; the sides are almost straight.",
        "Seen from low down the soft edges hide the bars between the columns: row after row of white cushions.",
        "Off: even milky white. On: a bright round spot in the middle, the rest glows weakly in the same colour.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=tp(0, "SOS", "the pads do not move, they feel pressure", 0.2)),
    refs=[("DW_KEYS", "twelve pads, very close"), ("BON", "switched off"), ("LIT", "lit in three colours"), ("TOP", "plan")],
    build=["Extrude the cut-cornered outline.", "Round the top edge."],
)
KEY_H = 1.8
key_poly = cham(17.7, 8.4, 1.0)
P.part(
    "button",
    "Function button",
    "button",
    dict(
        w=T(17.7, "buttons 7 and 8, unlit", 0.3),
        d=T(8.4, "buttons 7 and 8, unlit", 0.3),
        h=photo(KEY_H, "BON+DW_KEYS", "two solved photos: 1.6 and 2.2, bevel of 0.9 allowed for", 0.5),
    ),
    dims=dict(
        opening_w=photo(18.6, "BON", None, 0.4),
        opening_d=photo(9.1, "BON+DW_KEYS", None, 0.5),
        top_bevel=photo(0.9, "DW_KEYS", "sloped edge all round", 0.3),
        corner_cut=T(1.0, "corners", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="block with a bevel all round; height 0 is the rubber top",
        base="rubber top",
        c="photo",
        src="BON+DW_KEYS",
        tol=0.6,
        solids=[
            dict(
                xy=key_poly,
                h=KEY_H + 3,
                within=dict(inset=[[0, 0], [0, KEY_H + 2.1], [0.9, KEY_H + 3]], w=17.7, d=8.4, r=0.8, **at(0, 0, -3)),
                glow=0.12,
                **at(0, 0, -3),
            )
        ],
    ),
    look=dict(type="button", style="lit_full", light="#7bff9a"),
    light=dict(colour="#e8f4ff", where="two RGB lights, one under each end; the middle stays darker", off=KEYC),
    material="translucent silicone",
    colour=KEYC,
    finish="milky, slightly bluish, satin",
    detail=["A flat bar with bevelled edges and cut corners in a slightly larger opening; a dark gap shows at both ends."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "real buttons that move (SOS); a silicone dome", 0.5)),
    refs=[("DW_KEYS", "all eight, very close"), ("BON", "switched off"), ("LIT", "both lights on"), ("TOP", "lit in colours")],
    build=["Extrude the outline.", "Bevel the top edge."],
    unknown=["true height above the rubber: read from two pictures only"],
)

# ==== films, lights, display, board =======================================================================================
film = lambda id, name, d, h_, refs, what, look: P.part(
    id,
    name,
    "strip",
    dict(
        w=M(18.9, "visible between the rubber walls", 0.3),
        d=M(d, "visible between the rubber walls", 0.3),
        h=est(0.2, "a film; its edge is hidden", 0.1),
    ),
    look=look,
    light=None,
    material="dark translucent plastic film (est)",
    colour=FILM,
    finish="sparkling coarse grain",
    profile=dict(
        kind="solids",
        base="underside",
        c="photo",
        src="DW_NAME+TOP+BON",
        tol=0.4,
        solids=[dict(box=[18.9, d, 0.2], r=0.3, alpha=0.8)],
    ),
    detail=what,
    refs=refs,
    build=["Thin dark film, half transparent, on the floor of the well."],
)
film(
    "touch_film",
    "Touch button: film on the floor of the well",
    18.8,
    0.2,
    [("DW_LIT", "five lit"), ("BON", "off"), ("CORNER", "from the side"), ("TOP", "plan")],
    [
        "The film itself is the touch surface; no mark, no print.",
        "Two lights below: one in the middle, one toward the rear right corner.",
    ],
    dict(type="touch_strip", style="touch button", light="#e8f4ff"),
)
film(
    "slider_film",
    "Touch slider: film on the floor of the well",
    62.7,
    0.2,
    [("STRIPS", "eight strips close"), ("DW_LIT", "lit"), ("DW_NAME", "grain"), ("TOP", "plan")],
    ["The film itself is the touch surface; no scale, no print.", "Eight lights in one line, right of the middle."],
    dict(type="touch_strip", style="sunk touch slider", light="#4a7dff", leds=dict(count=8)),
)
P.part(
    "led",
    "Light: RGB LED",
    "led",
    dict(
        w=photo(2.9, "STRIPS", "square light spot, 0.41 of the pitch", 0.4),
        d=photo(2.9, "STRIPS", "square light spot", 0.4),
        h=est(1.0, "usual flat LED", 0.4),
    ),
    look=dict(type="led"),
    profile=dict(
        kind="solids",
        base="board",
        c="photo",
        src="STRIPS+BOARD",
        tol=0.4,
        solids=[
            dict(box=[3.2, 2.9, 0.9], r=0.2, colour="#d8d8d4"),
            dict(box=[2.6, 2.4, 0.1], r=0.4, colour="#dff1ff", glow=1.0, **at(0, 0, 0.9)),
        ],
    ),
    light=dict(colour="#e8f4ff", where="whole top; seven colours (SOS: each of the three colours on or off)"),
    material="white LED case",
    colour="#d8d8d4",
    finish="matt",
    detail=[
        "Through the film it shows as a small square with soft corners; when off its outline is just visible as a grey frame (DW_LIT)."
    ],
    refs=[("STRIPS", "lit, close"), ("DW_LIT", "lit and off"), ("BOARD", "on the bare board")],
    build=["Small white block with a glowing face."],
)
P.part(
    "display_window",
    "Window over the display",
    "display",
    dict(w=M(21.5, "opening", 0.3), d=M(18.7, "opening", 0.3), h=est(1.0, "clear sheet", 0.5)),
    profile=dict(kind="solids", base="underside", c="photo", src="BON", tol=0.5, solids=[dict(box=[21.5, 18.7, 1.0], alpha=0.4)]),
    look=dict(type="display", style="segment", accent="#ff2a20"),
    material="dark clear plastic (est)",
    colour=WIN,
    finish="gloss, black when off",
    detail=["Lies 1.8 below the lower end of the bevel."],
    refs=[("BON", "off"), ("DW_FILM", "off, close"), ("DW_LIT", "showing 01"), ("LIT", "showing 00")],
    build=["Gloss dark sheet in the opening."],
)
LEAN = math.tan(math.radians(7.4))


def digit(on, x0):
    hh, hw, t = 4.45, 2.8, 1.25  # middle lines of the segments
    lean = lambda x, y: [round(x0 + x - y * LEAN, 3), round(y, 3)]
    bar = lambda y: [
        lean(-hw + 0.2, y),
        lean(-hw + 0.75, y - t / 2),
        lean(hw - 0.75, y - t / 2),
        lean(hw - 0.2, y),
        lean(hw - 0.75, y + t / 2),
        lean(-hw + 0.75, y + t / 2),
    ]
    post = lambda x, y: [
        lean(x, y - 2.05),
        lean(x + t / 2, y - 1.5),
        lean(x + t / 2, y + 1.5),
        lean(x, y + 2.05),
        lean(x - t / 2, y + 1.5),
        lean(x - t / 2, y - 1.5),
    ]
    seg = dict(
        a=bar(-hh), g=bar(0), d=bar(hh), f=post(-hw, -hh / 2), b=post(hw, -hh / 2), e=post(-hw, hh / 2), c=post(hw, hh / 2)
    )
    return [
        dict(
            xy=seg[k], h=0.05, colour="#ff4a30" if k in on else "#2a1614", **(dict(glow=1.2) if k in on else {}), **at(0, 0, 7.0)
        )
        for k in "abcdefg"
    ]


P.part(
    "display_module",
    "Two-digit 7-segment module",
    "display",
    dict(
        w=est(20.0, "usual module with 10 mm digits; hidden by the window frame", 1.0),
        d=est(12.8, "usual module with 10 mm digits", 1.0),
        h=est(7.05, "usual module", 1.0),
    ),
    dims=dict(
        digit_h=T(10.0, "outer edges of the lit 0", 0.4),
        digit_w=T(6.9, "outer edges without the lean", 0.4),
        digit_pitch=T(9.9, "0 to 1", 0.2),
        stroke=T(1.25, "lit bars", 0.25),
        lean_deg=T(7.4, "slant to the right", 1.0),
    ),
    profile=dict(
        kind="solids",
        base="board",
        c="photo",
        src="TOP",
        tol=0.4,
        solids=[dict(box=[20.0, 12.8, 7.0], r=0.2, colour="#161213")] + digit("abcdef", -4.95) + digit("bc", 4.95),
    ),
    look=dict(type="display", style="segment"),
    light=dict(colour="#ff2a20", where="segments; shows the bank or mode, 01 after switching on"),
    material="black module, red LEDs",
    colour="#161213",
    finish="matt",
    refs=[("DW_LIT", "01"), ("LIT", "00"), ("BOARD", "module on the bare board"), ("TOP", "01")],
    build=["Black block, seven slanted segments for each digit."],
)
P.part(
    "main_board",
    "Main board",
    "other",
    dict(
        w=est(262, "photo of the bare board: 9.5 times the pad pitch", 5),
        d=est(226, "same photo", 6),
        h=est(1.6, "usual board", 0.2),
    ),
    look=dict(type="other"),
    material="fibreglass board, black mask, gold pads",
    colour="#0c0d0f",
    finish="satin",
    detail=[
        "Carries every light, the display, 32 gold sensor fields with cut corners (one light in the middle of each) and 8 oval button contacts."
    ],
    refs=[("BOARD", "bare board in hand"), ("DJTT", "the review with that photo")],
    build=["Plain dark board under the films; it can not be seen in the finished unit."],
    unknown=["true size and height"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=S(11.9, "metal shell, y 21.35 to 33.25", 0.2), hgt=S(10.75, "metal shell", 0.2)),
    dims=dict(
        mouth_w=S(8.6, "light opening", 0.4),
        mouth_h=S(7.9, "light opening", 0.4),
        mouth_cut=S(1.6, "two lower corners", 0.4),
        tongue_w=S(5.8, "white tongue", 0.4),
        tongue_h=S(3.4, "white tongue", 0.4),
        behind_face=est(0.6, "black gap round it, shell just behind the plate", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="shell with the mouth, tongue inside; x to the right and y down as you look at the wall",
        base="outer face of the end plate",
        c="photo",
        src="SIDE",
        tol=0.4,
        solids=[
            dict(
                xy=[[-5.95, -5.37], [5.95, -5.37], [5.95, 5.37], [-5.95, 5.37]],
                holes=[[[-4.3, -4.0], [4.3, -4.0], [4.3, 2.3], [2.7, 3.9], [-2.7, 3.9], [-4.3, 2.3]]],
                h=8.0,
                **at(0, 0, -8.6),
            ),
            dict(box=[11.9, 10.7, 1.0], colour="#cfc9b8", **at(0, 0, -9.6)),
            dict(box=[5.8, 3.4, 7.2], r=0.2, colour="#e4e0d2", **at(0, -0.4, -8.6)),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="tinned steel shell, light inside",
    colour="#b9bab8",
    finish="bright metal",
    detail=[
        "Seen from outside: the tongue with the contacts hangs from the top, the two cut corners of the mouth are at the bottom."
    ],
    refs=[("SIDE", "square on"), ("DW_USB", "close"), ("CDM_USB", "with a cable in it")],
    build=["Standard USB-B socket behind the rounded square hole, turned with its cut corners down."],
)
P.part(
    "label",
    "Label on the underside",
    "label",
    dict(w=B(50, "x 115 to 165.5"), d=B(18.5, "distance along the depth"), h=est(0.1, "sticker", 0.05)),
    look=dict(type="label"),
    material="white paper or film sticker",
    colour="#dfe1ea",
    finish="satin, rounded corners r 2",
    printed=["four lines: maker's name (bold), serial number, town, web address"],
    detail=["Do not copy the serial number."],
    refs=[("BOTTOM", "in place"), ("USED_TOP", "the same unit from above")],
    build=["White rounded sticker; four grey text lines without a real number."],
)

# ==== places ===============================================================================================================
z = lambda level: round(HT + level, 3)
P.place("end_left", "end_left", S(T_END / 2, "middle of the plate"), D / 2, z(LIPZ))
P.place("end_right", "end_right", J(float(W) - T_END / 2, "middle of the plate"), D / 2, z(LIPZ))
P.place("rail", "rail_rear", W / 2, J(RAIL_Y, "0.95 to 22.3 from the rear edge"), z(RAIL_LOW))
P.place("rail", "rail_front", W / 2, J(float(D) - RAIL_Y, "mirrored"), z(RAIL_LOW), rot=180)
P.place("bottom_plate", "bottom_plate", W / 2, D / 2, z(LOWZ))
P.place("rubber_top", "rubber_top", W / 2, D / 2, z(-RT))
P.place("main_board", "main_board", W / 2, est(128, "under the pads and wells", 4), z(-7.0))
for i, x in enumerate((27.9, 252.4)):
    for j, y in enumerate((38.5, 220.0)):
        P.place("foot", f"foot_{i}{j}", B(x, "middle of the hole"), B(y, "middle of the hole"), 0, parent="bottom_plate")
        P.place("foot_screw", f"foot_screw_{i}{j}", B(x), B(y), 2.8, face="bottom", parent=f"foot_{i}{j}")
for k, y in enumerate(SCREW_Y):
    P.place(
        "end_screw",
        f"screw_left_{k + 1}",
        1.2,
        S(y, "middle of the head"),
        S(z(SCREW_Z), "10.9 below the rubber"),
        face="left",
        parent="end_left",
    )
    P.place(
        "end_screw",
        f"screw_right_{k + 1}",
        float(W) - 1.2,
        J(y, "as on the left end; two of the three seen in CORNER", 0.6),
        J(z(SCREW_Z), "as on the left end", 0.6),
        face="right",
        parent="end_right",
    )
P.place(
    "label",
    "label",
    B(140.3),
    B(219.8, "or 39.7: the photo does not tell the front from the rear"),
    z(LOWZ),
    face="bottom",
    parent="bottom_plate",
)

COL = [
    "1fd6a0 e9dd8a 8f8f8f 4f7bff 4f7bff 4f7bff 4f7bff 5a86ff",
    "1fd6a0 e9dd8a 8f8f8f ff6a55 ff6a55 ff6a55 ff6a55 a9b4ff",
    "1fd6a0 e9dd8a 8f8f8f 8f8f8f 8f8f8f 8f8f8f 8f8f8f 8f8f8f",
    "1fd6a0 e9dd8a 8f8f8f b06bff b06bff b06bff b06bff a9b4ff",
]
LZ = -4.5  # level of the light spots
for j in range(4):
    for i in range(8):
        x, y = J(X0 + PX * i, f"grid {X0} + {i} x {PX}", 0.2), J(Y0 + PY_ * j, f"grid {Y0} + {j} x {PY_}", 0.2)
        P.put(
            "pad",
            f"pad.{j + 1}_{i + 1}",
            (x, y),
            "pads",
            f"Pad, row {j + 1} from the rear, column {i + 1}",
            scene="colour in the maker's pictures: #" + COL[j].split()[i],
        )
        P.place("led", f"led.pad_{j + 1}_{i + 1}", x, y, z(-5.5), parent="main_board")
yl = [58.2 + 7.0 * k for k in range(8)]
for i in range(8):
    x = M(WX + WP * i, f"wells {WX} + {i} x {WP}", 0.3)
    P.put(
        "touch_film",
        f"touch.{i + 1}",
        (x, M(TY + 0.1, "middle of the film", 0.3)),
        "touch buttons",
        f"Touch button {i + 1}",
        z_base=z(-WELLD - 0.2),
        does="sends a note or a controller; nothing moves",
    )
    P.put(
        "slider_film",
        f"slider.{i + 1}",
        (x, M(SY + 0.05, "middle of the film", 0.3)),
        "touch sliders",
        f"Touch slider {i + 1}",
        z_base=z(-WELLD - 0.2),
        lights=dict(count=8, x=round(34.2 + 27.43 * i, 2), y0=58.2, pitch=7.0),
        does="sends its position; may also send a note",
    )
    P.place(
        "led",
        f"led.touch_{i + 1}_middle",
        photo(28.5 + 27.43 * i, "TOP+HERO", "light spot in two pictures", 0.2),
        photo(35.0, "TOP+HERO", "light spot", 0.2),
        z(-5.5),
        parent="main_board",
    )
    P.place(
        "led",
        f"led.touch_{i + 1}_corner",
        photo(34.1 + 27.44 * i, "TOP+HERO", "light spot in two pictures", 0.2),
        photo(29.6, "TOP+HERO", "light spot", 0.2),
        z(-5.5),
        parent="main_board",
    )
    for k, y in enumerate(yl):
        P.place(
            "led",
            f"led.slider_{i + 1}_{k + 1}",
            photo(34.2 + 27.43 * i, "TOP+HERO", "light spots in two pictures", 0.2),
            photo(y, "TOP+HERO", "14 spots in two pictures, pitch 7.0", 0.2),
            z(-5.5),
            parent="main_board",
        )
P.put(
    "slider_film",
    "slider.master",
    (M(MX, "middle of the film", 0.3), M(MY, "middle of the film", 0.3)),
    "touch sliders",
    "Touch slider 9, master by convention",
    z_base=z(-WELLD - 0.2),
    lights=dict(count=8, x=258.1, y0=31.5, pitch=7.0),
)
for k in range(8):
    P.place(
        "led",
        f"led.master_{k + 1}",
        photo(258.1, "TOP+HERO", "light spots 2 and 3 in two pictures", 0.2),
        photo(31.5 + 7.0 * k, "TOP+HERO+LIT", "spots 2 and 3 measured, all eight counted in LIT", 0.4),
        z(-5.5),
        parent="main_board",
    )
P.put(
    "display_window",
    "display",
    (M(DX, "middle of the opening", 0.3), M(DY, "middle of the opening", 0.3)),
    "display",
    "Two-digit display",
    z_base=z(-4.2),
    does="shows the bank",
)
P.place(
    "display_module",
    "display_module",
    T(252.4, "middle between the two digits"),
    T(108.35, "middle of the digits"),
    z(-11.4),
    parent="main_board",
)
for n in range(8):
    x, y = T(BX, "middle of the button", 0.2), T(BY + BP * n, f"{BY} + {n} x {BP}", 0.2)
    P.put(
        "button",
        f"button.{n + 1}",
        (x, y),
        "buttons",
        f"Function button {n + 1}",
        label=str(n + 1),
        photo_color=["#ff8f80", "#35e08a", "#f0e58a", "#f0f5a0", "#5a7dff", "#3f62ff", "#76797a", "#76797a"][n],
        does="sends a note with fixed velocity",
    )
    for s in (-1, 1):
        P.place(
            "led",
            f"led.button_{n + 1}_{'l' if s < 0 else 'r'}",
            T(BX + 7.8 * s, "bright spot in the end of the button", 0.8),
            y,
            z(-5.5),
            parent="main_board",
        )
P.put(
    "usb_b", "usb", (S(USB_Y, "y 21.35 to 33.25"), S(z(USB_Z), "middle 11.1 below the rubber")), "left", "USB socket", face="left"
)

# ==== printing ==============================================================================================================
PR = json.load(open(f"{P.raw}/work/prints.json"))
for i, r in enumerate(PR["col"]):
    P.text(
        str(i + 1), r, "TOP", level=0.02, color=INK, what="number of the column", font="square techno figures, stroke about 0.55"
    )
for i, r in enumerate(PR["but"]):
    P.text(str(i + 1), r, "TOP", level=0.02, color=INK, what="number of the button")
xm = 124.42
P.print(
    "printed_icon",
    [xm - 2.05, 124.3, xm + 2.05, 126.55],
    "TOP",
    icon="triangle pointing to the player",
    outline=[[xm - 2.05, 124.3], [xm + 2.05, 124.3], [xm, 126.55]],
    color=INK,
    level=0.02,
)
P.print(
    "printed_icon",
    [xm - 2.05, 230.95, xm + 2.05, 233.25],
    "TOP",
    icon="triangle pointing to the rear",
    outline=[[xm - 2.05, 233.25], [xm + 2.05, 233.25], [xm, 230.95]],
    color=INK,
    level=0.02,
)
P.print(
    "printed_icon",
    [xm - 2.25, 176.45, xm + 2.25, 180.95],
    "TOP",
    icon="diamond on the stud in the middle of the pad field",
    outline=[[xm - 2.25, 178.7], [xm, 176.45], [xm + 2.25, 178.7], [xm, 180.95]],
    color=INK,
    level=0.47,
)
P.brand(PR["livid"], "TOP", "maker's name, white, letters 5.5 high")
P.brand(PR["base"], "TOP", "model name in the maker's lettering, white, letters 7.4 high")

# ==== version II, proof and words ===========================================================================================
P.extra["base_ii"] = dict(
    why_version_i="The year 2013, the published 260 x 279 mm and nearly all large pictures and photos belong to version I. Version II came out in June 2014.",
    differs=[
        "Case: about 305 x 292 mm (12 x 11.5 in), one inch wider and deeper (MR2); 'redesigned aluminium chassis'.",
        "No end plates with round noses: the ends are plain, the front is a wide rail that slopes down for the wrist (B2_TOP, B2_SOCKETS).",
        "Pads are raised above the top; on version I they are flush (MR2).",
        "Lights are much brighter, brighter still with an optional power supply (MR2).",
        "Sockets: USB-B and a round power socket side by side on one end; version I has USB-B only (B2_SOCKETS).",
        "Print: the model name carries two slashes; the maker's name stands on the end wall instead of the top left corner (pictures of both ends).",
        "Bottom plate held by countersunk screws of its own (B2_SOCKETS); version I shows none.",
    ],
    same=["layout: 8 x 4 pads, 8 touch buttons, 9 sliders with 8 lights, 8 buttons, two-digit display"],
    note="Read from pictures and reviews, not measured.",
)
for key, f, note in (
    ("HERO", "hero", "maker picture"),
    ("BON", "bon", "real unit, photo"),
    ("SIDE", "side", "real unit, photo of the left end"),
    ("LIT", "lit", "real unit, photo, nearly straight on"),
    ("DW_KEYS", "keys", "real unit, photo close-up"),
):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(key, f"work/cam-{f}.json", note=note)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="maker picture laid flat")
P.gaps = [
    "No manual and no drawing: the maker's site shows a bot check and its wiki does not answer. Every size comes from pictures.",
    "Thickness: bonedo and DJ TechTools give 19 mm (30 with feet); Sound on Sound measured about 27 mm without feet, and the square side photo gives 26.8. The photo is used; total height 33.3 instead of 30.",
    "Width and depth: 280.3 x 259.5 on the pictures against 279.4 x 260.35 published. The proportion differs by 0.6 %, so both keep +-0.6.",
    "No straight picture of the rear, the front or the right end: rear pictures were looked for at bonedo, DJWORX, DJ TechTools, SOS, Amazona, Audiofanzine, shops. HERO, CORNER, DW_FRONT and MAKER_FRONT show plain rails and a plain right end; the rear rail is seen from above and from its end only.",
    "Button height (1.8 +- 0.5) and the levels of pads, studs and bars (+-0.3 to 0.4) come from differences of a few pixels in two photos. SIDE wants the flat middle of the pads level with the top or a little above it; BON alone would also fit pads 0.8 lower.",
    "A metallic blue edition of July 2013 is named by a file on Wikimedia Commons; the picture was not opened, so its colour is not given.",
    "Hidden: thickness of end plates, rubber, films and bottom plate, inside of the rails, width, depth and height of the main board (estimates from one small photo of the bare board), width, depth and level of the display module (estimates), travel of the buttons.",
    "Underside: one tilted photo (about 1 mm). It does not tell the rear from the front, so the label can also lie at the rear edge (y 39.7); the feet stand the same distance from both edges.",
    "Right end plate screws: two of three are seen, the third is taken from the left end.",
    "Pictures on Wikimedia Commons, B&H, Adorama, Thomann, zZounds, gear4music, KVR and others could not be fetched (limits, bot checks): links kept in images.json.",
]
P.brief = dict(
    summary="A flat black aluminium pad controller with a one-piece matt rubber top: eight touch buttons and nine long touch sliders in sloped wells above 32 milky cut-cornered pads, eight small milky buttons and a red two-digit display on the right.",
    start_from="The pad grids of the measured pad controllers; nothing in the frame is shared with another packet.",
    new_shapes=[
        "End plate with a round nose at both tips.",
        "Rubber sheet with 45-degree wells and 21 pyramid studs.",
        "Pads with cut corners.",
        "Dark sparkling film with light spots under it.",
    ],
)
P.play = [
    "Pads: strike and press; they send velocity and pressure for each pad and do not move.",
    "Touch sliders: touch or slide a finger along the film; the value jumps to that place and the lights follow.",
    "Touch buttons: touch; the light in the corner answers, the one in the middle is set by the computer.",
    "Function buttons: press; one of the two lights comes on.",
    "Display: shows 01 after switching on; seven banks can be stored.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
