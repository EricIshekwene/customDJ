"""DJ TechTools Midi Fighter 64 packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder /home/user/raw/djtechtools-midi-fighter-64/ (see fetch.py of the kit).

Directions: the 64 arcade buttons are up, the USB socket is in the REAR wall. x = 0 at the left end, y = 0 at the rear wall, z = 0 on the
desk, all in mm. The middle of the button grid is the middle of the case (127.7 / 127.7).
Scale: the 30.0 mm pitch of the buttons. It is the pitch of the maker's own board for the Midi Fighter 3D; with it the Sanwa ring, the
plunger and the USB socket of this unit come out at their catalogue sizes within 1 to 2 %, and the case at 255.4 mm (published 10 in = 254).
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "djtechtools-midi-fighter-64"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
TH = "Shop photo (Thomann, 3000 px), black unit: "
P.source("T657", "photo/thomann_14057657.jpg", title=TH + "from the front and above, rings lit")
P.source("T662", "photo/thomann_14057662.jpg", title=TH + "from the rear and above, with the USB socket")
P.source("T667", "photo/thomann_14057667.jpg", title=TH + "over the front right corner")
P.source("T672", "photo/thomann_14057672.jpg", title=TH + "over the front left corner")
P.source("T677", "photo/thomann_14057677.jpg", title=TH + "lit buttons from close by")
P.source("T682", "photo/thomann_14057682.jpg", title=TH + "low view over the front right corner")
P.source("T687", "photo/thomann_14057687.jpg", title=TH + "straight from above, rings lit")
P.source("T692", "photo/thomann_14057692.jpg", title=TH + "straight from the rear at desk level, USB socket and feet")
P.source("T697", "photo/thomann_14057697.jpg", title=TH + "unlit, over the rear left corner, with the USB cable beside it")
P.source("USEDTOP", "photo/imageflux_2025_07_18_16_59_46.jpg", title="Used black unit in a second-hand shop, unlit, from above")
P.source(
    "USEDREAR",
    "photo/imageflux_2025_07_18_17_00_19.jpg",
    title="Used black unit in a second-hand shop: rear wall and USB socket from close by",
)
P.source(
    "USEDUNDER",
    "photo/imageflux_2025_07_18_17_01_35.jpg",
    title="Used black unit in a second-hand shop: whole underside, 16 screws, four feet",
)
P.source(
    "SHOPTOP", "musicstorelive_20240816-dsc01464.jpg", title="Shop photo of a real black unit (2024), unlit, straight from above"
)
P.source(
    "SHOPCLOSE",
    "musicstorelive_20240816-dsc01465.jpg",
    title="Shop photo of a real black unit (2024): six unlit buttons from close by, 24 px per mm",
)
P.source(
    "SHOPUNDER",
    "musicstorelive_20240816-dsc01469.jpg",
    title="Shop photo of a real black unit (2024): whole underside straight from below",
)
P.source("SHOPCABLE", "musicstorelive_20240816-dsc01471.jpg", title="Shop photo of the USB cable in its bag (2024)")
P.source(
    "GHOST",
    "djtechtools_64_stand_rear_ghost.jpg",
    title="Maker's store: white unit in its stand, rear wall and underside with screws and feet, 3000 px",
)
P.source(
    "STANDHERO", "djtechtools_64_stand_right_hero.jpg", title="Maker's store: white unit in its stand from the right, 3000 px"
)
P.source(
    "CLEARBACK",
    "shopify_mf64_Clear-Backs.jpg",
    title="Maker's store: units with a clear bottom, board and posts to be seen from below",
)
P.source(
    "REARCASES",
    "pcdn_midi-fighter-64-rear-cases.jpg",
    title="Maker's news page: black and white unit from below, black bottom plate with 16 screws",
)
P.source("BOARD", "pcdn_IMG_8900.jpg", title="Maker's news page: upper side of the real circuit board, red LEDs lit")
P.source("WORKSHOP", "djtechtools_IMG_8811.jpg", title="Maker's news page: open black cases while the buttons are soldered")
P.source(
    "BOXES", "pcdn_IMG_8907.jpg", title="Maker's news page: the Sanwa boxes OBSC-24-CW/W and OBSC-24-CW/K beside loose buttons"
)
P.source("CORNER", "pcdn_IMG_8890.jpg", title="Maker's news page: corner of a black unit, red rings")
P.source("WTOP", "shopify_MidiFighter64-HeroWhite.jpg", title="Maker's store: white unit from above")
P.source("WANGLE", "shopify_MidiFighter64-HeroWhiteAngle.jpg", title="Maker's store: white unit from the front")
P.source("WREAR", "reverb_ymslsifsszjgyknqjbzc.jpg", title="Used white unit, rear wall with the USB socket")
P.source(
    "OBSC",
    "paradisearcadeshop_OBSC-24_965824eb-df32-45b9-b5e8-532eecaa3bed_1024x.jpg",
    title="Sanwa catalogue drawing of the clear 24 mm snap-in button OBSC-24",
    tag="drw",
    tol=0.1,
)
P.source(
    "OBSF",
    "shopify_OBSF-24_54f4b26d-fdb2-48d4-839c-6c7cfeba24bf.jpg",
    title="Sanwa catalogue drawing of the solid sister OBSF-24",
    tag="drw",
    tol=0.1,
)
P.source(
    "LOOSE",
    "arcadeshock_12_81e84bd9-c3f1-4519-943b-6fa89d467742.jpg",
    title="Loose Sanwa OBSC-24 from a parts shop, 1000 px: clear housing, latch and switch from the side",
)
P.source(
    "LOOSEBLACK",
    "arcadeshock_black_0e017de3-9d93-449a-94df-cd86c6cdd8e1.jpg",
    title="Loose Sanwa OBSC-24 with black plunger from a parts shop",
)
P.source(
    "LOOSEWHITE",
    "bigcommerce_image_6161__17296.1773433615_f835ae.jpg",
    title="Loose Sanwa OBSC-24 with white plunger from a parts shop, 1024 px",
)
P.source("LOOSEALL", "arcadeshock_24_mm_group.jpg", title="Loose Sanwa OBSC-24 buttons of all colours side by side")
P.source(
    "GUIDE",
    "manual/Midi_Fighter_64_-_User_Guide_2017.pdf",
    title="Maker's user guide, 24 July 2017: numbers of the buttons (figure 1), 128 ring colours (figure 2)",
    kind="manual",
)
P.source(
    "STORE",
    url="https://store.djtechtools.com/products/midi-fighter-64",
    title="Maker's store page: size, weight, travel, parts",
    kind="page",
)
P.source(
    "LAUNCH",
    url="https://djtechtools.com/2017/05/17/midi-fighter-64-update-theyre-close/",
    title="Maker's launch page, 17 May 2017: materials, board, buttons",
    kind="page",
)
P.source(
    "TEARDOWN",
    url="https://forum.djtechtools.com/t/midi-fighter-64-disassembly-teardown/154777",
    title="Maker's forum: how the unit comes apart",
    kind="page",
)

LIT = "T657+T662+T667+T672+T682"  # the five angled pictures of one bundle of cameras
LOW = "T692+T667+T672+T682"

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
SIDE = 255.4
W = photo(
    SIDE,
    LOW,
    "widest line of the case, 6.9 above the desk; scale from the 30.0 mm button pitch; 255.0 to 255.7 on four pictures",
    0.4,
)
D = photo(
    SIDE,
    LOW,
    "widest line of the case, 6.9 above the desk; scale from the 30.0 mm button pitch; 255.0 to 255.7 on four pictures",
    0.4,
)
H = photo(35.7, "T692+T682", "flat top plate above the desk", 0.2)
FOOT = photo(3.25, "T692", "lower face of the bottom plate above the desk", 0.15)
CX = CY = SIDE / 2
FEET = 109.8  # rubber feet from the middle, both ways

P.identity = dict(
    brand="DJ TechTools",
    model="Midi Fighter 64",
    maker="DJ TechTools",
    category="pad-controller",
    decks=0,
    mixer_channels=0,
    year_released=pub(2017, "LAUNCH", "on sale from 1 June 2017"),
    status="in production (the maker's store sells it)",
    colours=["black (measured here)", "white, same shape", "limited runs with coloured buttons (purple, gold)"],
    editions="Bottom plate black and solid on the black unit, white and solid on the white one; early units also came with a clear bottom through which the board can be seen. A used older black unit has screw pockets of 8.6 mm, the unit of 2024 has 7.6 mm.",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(15.9, LOW, "corner of the widest line", 0.4),
    published=dict(
        width_mm=pub(254.0, "STORE", "10 in"),
        depth_mm=pub(254.0, "STORE", "10 in"),
        height_mm=pub(44.45, "STORE", "1.75 in, also written as 4.45 cm; the pictures give 41.2 to the top of the plungers"),
        weight_kg=pub(2.087, "STORE", "4.6 lb"),
    ),
    measured=dict(
        height_to_ring_tops=photo(38.5, "T692+T682", "clear rings", 0.2),
        height_to_plunger_tops=photo(41.2, "T692+T682", "plungers at rest", 0.3),
        rim_above_desk=photo(34.9, LOW, "narrow rim round the top plate", 0.15),
        upper_crease_above_desk=photo(32.6, LOW, "where the 45 degree edge meets the wall", 0.2),
        lower_crease_above_desk=photo(6.5, "T692", "where the grained wall ends", 0.2),
        case_lower_edge_above_desk=photo(4.25, "T692", "lowest land of the case round the bottom plate", 0.2),
        width_at_upper_crease=photo(252.5, LOW, "wall under the 45 degree edge", 0.4),
    ),
    feet=dict(
        count=4,
        size_mm=[12.7, 12.7],
        centres_mm=[[round(CX + a * FEET, 1), round(CY + b * FEET, 1)] for b in (-1, 1) for a in (-1, 1)],
    ),
    engine=dict(
        body_color="#1d1d1f",
        face_color="#1d1d1f",
        top_color="#18181a",
        legend_color="#e6e6e6",
        top_roughness=0.6,
        body_roughness=0.55,
        top_metalness=0.0,
        edge_round_mm=2.2,
        top_plate_inset_mm=4.7,
        top_plate_color="#18181a",
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="acrylic (the maker's launch page names it)",
        finish="matt, very fine grain, no printing",
        color="#18181a",
        src="T657",
    ),
    dict(
        part="case",
        material="moulded plastic (ABS est)",
        finish="walls and corners with a fine leather grain, satin; 45 degree edge and lower edge smooth",
        color="#1d1d1f",
        src="USEDREAR",
    ),
    dict(
        part="bottom plate",
        material="acrylic (est)",
        finish="matt black with the same very fine grain as the top plate; clear on early units",
        color="#19191b",
        src="SHOPUNDER",
    ),
    dict(part="arcade button ring", material="clear plastic", finish="polished, see-through", color="#dfe5ec", src="SHOPCLOSE"),
    dict(
        part="arcade button plunger",
        material="plastic",
        finish="glossy like piano lacquer, mirrors lamps sharply",
        color="#0d0d0f",
        src="SHOPCLOSE",
    ),
]
P.specs = dict(
    power="USB bus",
    connection="USB 2.0 type B, cable in the box (maker's store)",
    weight_kg=pub(2.087, "STORE", "4.6 lb"),
    controls="64 genuine Sanwa arcade buttons (maker's store)",
    button_travel_mm=pub(2.0, "STORE", "full 2 mm of travel"),
    lights="each clear ring in any colour from two RGB LEDs on the board",
)
P.io = [dict(panel="rear", what="USB type B", count=1)]
P.check("width of the case against 10 in", SIDE, 254.0, "STORE", 1.0)
P.check("clear ring of the arcade button, fitted on the pictures", 27.2, 27.5, "OBSC", 1.5)
P.check("plunger of the arcade button, fitted on the pictures", 19.46, 19.5, "OBSC", 1.0)
P.check("USB socket, metal front, height on the rear picture against the standard part", 10.84, 10.9, "std:usb_b_receptacle", 2.5)
P.check("height to the plungers against 1.75 in (the maker's number is rounded up)", 41.2, 44.45, "STORE", 8.0)

# ---- 3. pieces -------------------------------------------------------------------------------------------------------------------
arc = lambda cx, cz, r, a0, a1, n=8: [
    [
        round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
        round(cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
    ]
    for i in range(n + 1)
]


def rounded_rect(w, d, r, n=8):
    w, d, r = float(w) / 2, float(d) / 2, float(r)
    return (
        arc(w - r, d - r, r, 0, 90, n)
        + arc(r - w, d - r, r, 90, 180, n)
        + arc(r - w, r - d, r, 180, 270, n)
        + arc(w - r, r - d, r, 270, 360, n)
    )


circle = lambda x, y, r, n=36: [
    [round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]
hexagon = lambda across: [
    [round(across / math.sqrt(3) * math.cos(math.radians(a)), 3), round(across / math.sqrt(3) * math.sin(math.radians(a)), 3)]
    for a in range(0, 360, 60)
]


def slot(x, y, long, wide, deg, n=6):
    """a slot with round ends, long axis deg counter-clockwise from x as seen from above (y runs to the player)"""
    a, h, r = math.radians(deg), (long - wide) / 2, wide / 2
    p = [(h + r * math.cos(t), r * math.sin(t)) for t in (math.radians(-90 + 180 * i / n) for i in range(n + 1))]
    p += [(-u, -v) for u, v in p]
    return [[round(x + u * math.cos(a) - v * math.sin(a), 3), round(y - u * math.sin(a) - v * math.cos(a), 3)] for u, v in p]


GRID = [30.0 * i - 105.0 for i in range(8)]  # button centres from the middle
POSTS = [-90.0, -30.0, 30.0, 90.0]
HOLE = photo(24.0, "OBSC", "mounting hole of the 24 mm button, hidden under the ring", 0.2)

T_PLATE = est(
    1.5, "a Sanwa button takes 3.9 mm of panel at most, plate and case floor together; only 0.8 mm of the edge can be seen", 0.7
)
T_DECK = est(2.0, "floor of the case under the plate: 3.9 mm at most together with the plate", 0.7)
LOW_EDGE = 4.25  # lowest land of the case above the desk
PLATE_Z = 34.2  # underside of the top plate above the desk
FLOOR_Z = PLATE_Z - 2.0
up = lambda z: round(z - LOW_EDGE, 3)  # height in the case piece's own axes
CASE_H = photo(30.65, LOW, "lowest land of the case to the rim", 0.3)

# outside of the wall: [how far it stands in from the widest line, height over the lowest land], read off the silhouette of the rear picture
WALL = [
    [1.75, 0],
    [1.59, 0.1],
    [1.44, 0.4],
    [1.15, 0.78],
    [0.89, 1.18],
    [0.53, 1.73],
    [0.27, 2.1],
    [0.11, 2.3],
    [0, 2.68],
    [0.02, 3.08],
    [0.21, 6.98],
    [0.54, 12.58],
    [0.83, 18.28],
    [0.99, 21.98],
    [1.2, 25.78],
    [1.33, 27.64],
    [1.44, 28.4],
    [1.78, 28.77],
    [2.32, 29.34],
    [2.87, 29.91],
    [3.45, 30.48],
    [3.75, 30.65],
]
P.part(
    "case",
    "Case: walls, floor under the top plate and 16 posts, one moulding",
    "chassis",
    dict(w=W, d=D, h=CASE_H),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=photo(15.9, LOW, "corner of the widest line", 0.4),
        corner_r_upper_crease=photo(14.75, LOW, "corner under the 45 degree edge", 0.4),
        corner_r_rim=photo(12.25, LOW, "corner of the rim", 0.4),
        wall_lean_deg=photo(3.05, "T692", "the walls lean in toward the top", 0.2),
        upper_edge=photo(2.25, "T692+T667", "45 degree edge, as high as it is wide", 0.15),
        lower_edge_w=photo(1.6, "T692", "smooth rounded edge under the grained wall runs in by this", 0.2),
        lower_edge_h=photo(2.3, "T692", "and is this high, down to the lowest land", 0.2),
        lower_land_w=photo(0.8, "SHOPUNDER", "flat land between the lower edge and the gap round the bottom plate", 0.2),
        rim_width=photo(0.4, LOW, "flat rim between the 45 degree edge and the gap round the top plate", 0.15),
        rim_below_plate=photo(0.8, LOW, "the plate stands over the rim", 0.1),
        opening_for_plate=photo(246.95, LOW, "inside of the rim, both ways", 0.2),
        opening_for_plate_r=photo(11.8, LOW, "its corners", 0.4),
        opening_below=photo(250.4, "SHOPUNDER", "open underside, both ways", 0.4),
        opening_below_r=photo(12.5, "SHOPUNDER", "its corners", 0.2),
        floor_mm=T_DECK,
        wall_mm=photo(2.5, "SHOPUNDER+T692", "wall at the open underside, widest line less opening", 0.4),
        post_grid=photo(60.0, "CLEARBACK+SHOPUNDER", "16 posts, 4 x 4, in the middle between four buttons", 0.3),
        post_end_dia=photo(8.1, "CLEARBACK", "end of a post, slightly thicker toward the floor", 0.5),
        usb_opening_w=photo(12.6, "T692", "opening in the rear wall", 0.3),
        usb_opening_h=photo(11.6, "T692", "opening in the rear wall", 0.3),
    ),
    profile=dict(
        kind="square case with rounded corners: rounded smooth lower edge, leaning grained wall, 45 degree upper edge; open from below",
        base="lowest land of the case, 4.25 mm above the desk",
        c="photo",
        src="T692",
        tol=0.2,
        solids=[
            dict(inset=WALL, w=SIDE, d=SIDE, r=15.9),
            dict(inset=[[0, -3], [0, 2.5], [1.3, up(FLOOR_Z)]], w=250.4, d=250.4, r=12.5, cut=True),
            dict(box=[246.95, 246.95, 20], r=11.8, at=[0, 0, up(FLOOR_Z) - 1], cut=True),
            dict(box=[12.6, 11.6, 20], r=0.6, at=[0.07, -118, up(16.5)], axis=[0, -1, 0], cut=True),
            dict(
                xy=rounded_rect(247.4, 247.4, 12.0),
                holes=[circle(x, y, 12.0) for x in GRID for y in GRID],
                h=2.0,
                at=[0, 0, up(FLOOR_Z)],
            ),
            *[
                dict(
                    rz=[
                        [1.35, up(5.9)],
                        [3.9, up(5.9)],
                        [4.05, up(6.05)],
                        [4.6, up(FLOOR_Z)],
                        [1.35, up(FLOOR_Z)],
                        [1.35, up(5.9)],
                    ],
                    at=[x, y, 0],
                )
                for x in POSTS
                for y in POSTS
            ],
        ],
    ),
    material="moulded plastic (ABS est)",
    colour="#1d1d1f",
    finish="walls and corners with a fine leather grain, satin; the 45 degree edge and the lower edge are smooth",
    detail=[
        "The outline of every height is the same rounded square moved inward: corner radius 15.9 at the widest line, 14.75 under the upper edge, 12.25 at the rim.",
        "The crease between the grained wall and the smooth lower edge lies 6.5 mm above the desk and runs round all four sides.",
        "No screws, no vents, no printing and no logo on the outside of the walls.",
        "A faint shallow arc, a mark of the mould about 13 mm long, stands 3.5 mm above the USB opening; it shows only in light from the side (USEDREAR).",
        "White edition: the same shape in #ebecea.",
    ],
    mount="stands on the bottom plate; 16 screws from below go through the plate into the posts",
    refs=[
        ("T692", "outline of the wall against the light background, USB opening"),
        ("USEDREAR", "real unit: grain of the rear wall, smooth upper edge, USB opening"),
        ("T667", "front right corner: rim, 45 degree edge, grain"),
        ("T682", "corner at desk level: lower edge"),
        ("SHOPUNDER", "lower land and gap round the bottom plate"),
        ("WORKSHOP", "open case from below with the posts"),
        ("CLEARBACK", "posts through the board"),
    ],
    build=[
        "Rounded box 255.4 x 255.4, corner radius 15.9; move the sides in as the inset list says (3 degrees of lean, then 45 degrees).",
        "Hollow it from below, 250.4 wide at the open underside; the wall is about 2.5 thick.",
        "Cut the square opening 246.95 with corner radius 11.8 for the top plate; leave the floor with 64 round holes of 24 mm under it.",
        "Put 16 posts under the floor on a 60 mm grid; their ends stand on the bottom plate.",
        "Cut the USB opening 12.6 x 11.6 into the rear wall, middle 16.5 above the desk.",
        "Fine grain only on the upright walls and corners, not on the two sloping edges.",
    ],
    unknown=["thickness of the floor under the plate", "ribs inside"],
)

P.part(
    "top_plate",
    "Top plate with 64 button holes",
    "plate",
    dict(w=photo(245.9, LOW, "edge to edge", 0.2), d=photo(245.9, LOW, "edge to edge", 0.2), h=T_PLATE),
    look=dict(type="plate"),
    dims=dict(
        corner_r=photo(11.3, LOW, "corner of the plate", 0.4),
        gap_round_it=photo(0.5, LOW, "dark line between plate and rim", 0.1),
        stands_over_rim=photo(0.8, LOW, "upper face over the rim of the case", 0.1),
        edge_round=photo(0.75, LOW, "the flat face ends this far inside the edge and falls by 0.4", 0.2),
        button_holes_dia=HOLE,
    ),
    profile=dict(
        kind="flat plate with 64 round holes",
        base="its underside, 34.2 above the desk",
        c="photo",
        src="T667",
        tol=0.2,
        xy=rounded_rect(245.9, 245.9, 11.3),
        holes=[circle(x, y, 12.0) for x in GRID for y in GRID],
    ),
    material="acrylic",
    colour="#18181a",
    finish="matt with a very fine grain, no printing at all; warm grey shine at flat angles",
    detail=["Nothing is printed on it.", "White edition: #dfe0e4."],
    mount="lies in the case; every arcade button snaps through plate and floor and holds it",
    refs=[
        ("T687", "outline and holes from above"),
        ("SHOPCLOSE", "grain of the face and its left edge, real unit"),
        ("T667", "edge, gap and rim"),
        ("LAUNCH", "the maker names the material"),
        ("SHOPTOP", "real unit, unlit, from above"),
    ],
    build=[
        "Plate 245.9 x 245.9, corner radius 11.3; its face is the highest flat face, 35.7 above the desk, 0.8 over the rim.",
        "Leave a dark gap of 0.5 mm all round.",
        "64 round holes of 24 mm, pitch 30.0 both ways, the first one at x 22.7, y 22.7.",
    ],
    unknown=["thickness"],
)

POCKET = photo(7.62, "SHOPUNDER", "round pocket round every screw head, 16 fitted; an older used unit has 8.6", 0.05)
SINK = photo(
    1.1, "USEDUNDER", "face of the screw head under the face of the plate, from the shift of 16 heads in their pockets", 0.15
)
P.part(
    "bottom_plate",
    "Bottom plate",
    "plate",
    dict(
        w=photo(248.0, "SHOPUNDER", "edge to edge; the older used unit gives 248.9", 0.5),
        d=photo(248.0, "SHOPUNDER", "edge to edge; the older used unit gives 248.9", 0.5),
        h=photo(2.6, "CLEARBACK", "from the mirror pictures of the posts in both faces", 0.2),
    ),
    look=dict(type="plate"),
    dims=dict(
        corner_r=photo(11.4, "SHOPUNDER", "corner, four fitted", 0.2),
        gap_round_it=photo(1.2, "SHOPUNDER", "black gap between its edge and the case", 0.3),
        stands_under_case=photo(1.0, "T692", "its face lies this much lower than the lowest land of the case", 0.2),
        screw_pocket_dia=POCKET,
        screw_pocket_depth=SINK,
        screw_hole_dia=est(3.2, "for a thread of about 3 mm, hidden under the head", 0.3),
    ),
    profile=dict(
        kind="flat plate with 16 round pockets for the screw heads",
        base="its lower face, 3.25 above the desk",
        c="photo",
        src="SHOPUNDER",
        tol=0.3,
        solids=[
            dict(xy=rounded_rect(248.0, 248.0, 11.4), holes=[circle(x, y, 3.81, 40) for x in POSTS for y in POSTS], h=1.5),
            dict(
                xy=rounded_rect(248.0, 248.0, 11.4),
                holes=[circle(x, y, 1.6, 20) for x in POSTS for y in POSTS],
                h=1.1,
                at=[0, 0, 1.5],
            ),
        ],
    ),
    material="acrylic (est)",
    colour="#19191b",
    finish="matt black with a very fine grain, like the top plate; nothing printed on it, no label",
    detail=[
        "Early units and some special ones have the same plate in clear acrylic: the board, its parts and the 16 posts can then be seen.",
        "White edition: solid white plate, dark screws.",
        "On the older used unit fine cracks run out from some screw heads (USEDUNDER): wear, leave them out.",
    ],
    mount="16 screws with a hexagon socket into the posts of the case",
    refs=[
        ("SHOPUNDER", "whole plate straight from below, real unit of 2024"),
        ("USEDUNDER", "whole plate from below, older used unit"),
        ("REARCASES", "black plate with screws and feet"),
        ("GHOST", "white plate from below, edge against the case"),
        ("CLEARBACK", "clear plate"),
        ("TEARDOWN", "16 hex screws hold it"),
    ],
    build=[
        "Plate 248.0 x 248.0, corner radius 11.4, 2.6 thick, lower face 3.25 above the desk; it stands 1 mm out of the case.",
        "Leave a black gap of 1.2 mm between its edge and the case.",
        "16 round pockets of 7.62 mm on the 60 mm grid, the first one 37.7 from the edges of the case.",
    ],
)

P.part(
    "bottom_screw",
    "Screw of the bottom plate, flat head with a hexagon socket",
    "screw",
    dict(
        dia=photo(5.67, "SHOPUNDER", "flat head, 16 fitted; the older used unit gives 5.45", 0.05),
        h=est(8.5, "head and thread together", 2),
    ),
    look=dict(type="screw"),
    dims=dict(
        face_dia=photo(5.1, "SHOPUNDER", "flat face inside a narrow bright bevel", 0.2),
        face_below_plate=SINK,
        socket_across_flats=photo(1.55, "SHOPUNDER+USEDUNDER", "small hexagon in the middle", 0.1),
        thread_dia=est(2.9, "largest thread that fits a head of 5.67 of this kind", 0.3),
        length=est(8, "through the 2.6 mm plate into the post", 3),
    ),
    profile=dict(
        kind="flat head sunk in its pocket",
        base="lower face of the bottom plate; the head stands 1.1 deeper",
        c="photo",
        src="SHOPUNDER",
        tol=0.2,
        solids=[
            dict(rz=[[0, -9.6], [1.45, -9.6], [1.45, -2.85], [2.835, -1.5], [2.835, -1.38], [2.55, -1.1], [0, -1.1]]),
            dict(xy=hexagon(1.55), h=3, at=[0, 0, -2.4], cut=True),
        ],
    ),
    material="steel, dark plated",
    colour="#6e675f",
    finish="satin grey-brown, turned face, thin bright bevel round it; bright metal on the first black units (REARCASES), black on the white unit",
    detail=[
        "All 16 heads are flat, not domed: a lamp lights the whole face at once (USEDUNDER).",
        "The small hexagon fits neither a dome head nor a countersunk head of size M3 (both 2.0 mm); an inch size of about 2.8 mm thread would fit. The type is not known.",
    ],
    mount="from below through the bottom plate into a post",
    refs=[
        ("SHOPUNDER", "16 heads straight from below"),
        ("USEDUNDER", "heads from the side: how deep they sit"),
        ("REARCASES", "bright heads on the first black units"),
        ("GHOST", "dark heads on the white plate"),
        ("TEARDOWN", "16 hex screws"),
    ],
    build=["Sixteen on the 60 mm grid, heads down, each in the middle of its pocket."],
    unknown=["type and length", "shape under the head"],
)

FOOT_RZ = [[0, 0], [4.5, 0], [4.8, 0.25], [5.25, 2.5], [5.5, 2.72], [6.1, 2.95], [6.35, 3.15], [6.35, 3.25], [0, 3.25]]
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=photo(12.7, "SHOPUNDER+USEDUNDER", "thin flared skirt at the plate", 0.2), h=FOOT),
    look=dict(type="foot"),
    dims=dict(
        neck_dia=photo(10.5, "T692", "just under the skirt", 0.3),
        contact_dia=photo(9.6, "T692+SHOPUNDER", "flat face on the desk, 9.5 to 9.9", 0.3),
        edge_r=photo(0.4, "T692", "small round at the desk", 0.2),
    ),
    profile=dict(
        kind="low cone with a thin flared skirt at the plate",
        base="the desk",
        c="photo",
        src="T692",
        tol=0.25,
        solids=[dict(rz=FOOT_RZ, colour="#c4c6c2", alpha=0.5)],
    ),
    material="clear rubber, self-adhesive (est)",
    colour="#c4c6c2",
    finish="milky, see-through: light against a bright ground (T692), nearly black in front of the black plate (USEDUNDER); smooth sides, dull flat face",
    mount="glued to the bottom plate in the four corners by hand",
    refs=[
        ("USEDUNDER", "four feet from the side, real unit"),
        ("SHOPUNDER", "four feet from below"),
        ("T692", "two feet from the rear"),
        ("GHOST", "foot from the side on the white unit"),
        ("REARCASES", "places of the feet"),
    ],
    build=["Turn the profile; the unit rests 3.25 mm over the desk."],
    unknown=["maker"],
)

# the clear housing: outline of the skirt read off 64 rings on five pictures; its hollow underside and the tube off loose buttons
RING = [
    [10.45, -18.2],
    [11.75, -18.2],
    [11.75, 1.35],
    [12.05, 1.05],
    [12.4, 0.5],
    [12.6, 0],
    [13.6, 0],
    [13.6, 0.3],
    [13.36, 1.0],
    [13.0, 1.57],
    [12.5, 2.03],
    [12.0, 2.37],
    [11.5, 2.6],
    [11.0, 2.75],
    [10.6, 2.8],
    [10.35, 2.78],
    [10.2, 2.62],
    [10.2, 1.9],
    [10.45, 1.65],
    [10.45, -18.2],
]
LATCH = [[10.7, -16], [11.7, -16], [14.2, -5.4], [14.0, -3.8], [11.9, -3.65], [11.9, -2.0], [10.7, -2.0]]  # y outward, height
CLEAR = "#dfe5ec"
P.part(
    "arcade_ring",
    "Arcade button housing with the clear ring",
    "ring",
    dict(
        dia=photo(27.2, LIT, "outer edge, 64 rings on five pictures; Sanwa's drawing gives 27.5", 0.2),
        h=drw(2.8, "OBSC", "flange over the panel", 0.1),
    ),
    look=dict(type="ring"),
    dims=dict(
        opening_dia=HOLE,
        inner_dia=photo(20.4, "SHOPCLOSE+T687", "hole for the plunger", 0.3),
        skirt_mm=photo(1.0, "LOOSE", "thickness of the curved skirt at the panel", 0.3),
        body_dia=drw(23.5, "OBSF", "tube under the panel; the sister button has the same hole", 0.2),
        body_below_panel=drw(18.2, "OBSC", "tube under the panel", 0.1),
        body_wall=est(1.3, "wall of the tube, seen through two clear walls", 0.4),
        rib_windows_deg=[
            photo(a, "SHOPCLOSE+T687", "windows on the button's own axis, the ribs of the plunger stand in them", 2)
            for a in (0, 180)
        ],
        latch_windows_deg=[
            photo(a, "SHOPCLOSE+T687", "windows with the two spring latches, each about 40 degrees wide", 3) for a in (94, 273)
        ],
        latch_reach_r=photo(14.2, "LOOSE", "latches, under the floor of the case", 0.5),
        turned_deg=photo(
            -65.0,
            "BOARD+T687",
            "the button's own axis, on which its two solder tabs lie, points 65 degrees from the x axis toward the rear",
            1.0,
        ),
    ),
    profile=dict(
        kind="thin curved skirt that touches the plate only at its outer edge, one piece with the clear tube under it",
        base="top of the plate; the tube hangs below",
        c="photo",
        src="SHOPCLOSE",
        tol=0.2,
        solids=[
            dict(rz=RING, colour=CLEAR, alpha=0.32),
            dict(box=[1.75, 4.6, 4.8], at=[11.05, 0, -9.4], cut=True),
            dict(box=[1.75, 4.6, 4.8], at=[-11.05, 0, -9.4], cut=True),
            dict(box=[8.1, 1.75, 17.2], at=[0, 11.05, -16.2], cut=True),
            dict(box=[8.1, 1.75, 17.2], at=[0, -11.05, -16.2], cut=True),
            dict(side=LATCH, w=4.0, colour=CLEAR, alpha=0.45),
            dict(side=[[-a, b] for a, b in LATCH], w=4.0, colour=CLEAR, alpha=0.45),
        ],
    ),
    material="clear polycarbonate (est)",
    colour=CLEAR,
    finish="polished, fully see-through; its curved skirt works like a lens and shows bent, broken pictures of the black plunger, of the windows below it and of the lamps in the room",
    light=dict(
        colour="#2f7bff",
        where="the whole clear ring glows in the colour of its two LEDs, brightest beside the two black ribs toward the rear right (65 degrees) and the front left (245 degrees); the ribs themselves stay dark",
        off="clear: light and dark patches, a bright outer edge all round",
    ),
    detail=[
        "The curved top has no edge: it runs from the foot at 13.6 mm radius to a small flat at 10.6 mm.",
        "All 64 buttons are turned the same way.",
        "Seen from above in the unit (degrees counter-clockwise from the right): dark ribs 3.3 mm wide at 65 and 245; straight edges of the latch windows at about 138, 180, 320 and 357; four long bright arcs between them.",
    ],
    mount="snaps through the top plate and the floor of the case; its switch is soldered to the board",
    refs=[
        ("SHOPCLOSE", "six real unlit rings from close by: the best picture of what is seen in them"),
        ("T677", "lit rings from close by"),
        ("USEDREAR", "real unlit ring from the side"),
        ("T687", "64 rings from above"),
        ("OBSC", "Sanwa's drawing with all sizes"),
        ("LOOSE", "loose button from the side: skirt, tube, latch, switch"),
        ("LOOSEWHITE", "loose button from the front"),
        ("BOXES", "boxes with the type name OBSC-24"),
    ],
    build=[
        "Turn the ring profile as one clear solid: skirt 1 mm thick, hollow under it, tube 23.5 below. Use glass with refraction 1.58, not a grey plastic.",
        "Cut the four windows into the tube; they are what breaks the light in the ring.",
        "Add the two spring latches; in the unit they stand under the floor of the case.",
        "Turn the finished button by 65 degrees counter-clockwise.",
        "For the lit state put the two LEDs under it and let the light run through the clear part; the plunger stays black.",
    ],
    standard="arcade_button_sanwa_obsf24",
    maker_part="Sanwa OBSC-24-CW/K (black plunger), OBSC-24-CW/W (white plunger)",
    unknown=["inside of the tube"],
)
CAP = [
    [8.6, -9.6],
    [9.7, -9.6],
    [9.75, 0],
    [9.75, 3.25],
    [9.6, 3.4],
    [9.25, 3.5],
    [9.25, 3.95],
    [9.42, 4.05],
    [9.42, 4.85],
    [9.3, 5.08],
    [9.1, 5.25],
    [8.7, 5.36],
    [6, 5.43],
    [0, 5.45],
    [0, 4.2],
    [8.6, 4.2],
    [8.6, -9.6],
]
P.part(
    "arcade_plunger",
    "Arcade button plunger",
    "button",
    dict(
        dia=drw(19.5, "OBSC", "plunger; the pictures give 19.46", 0.1),
        h=photo(5.45, LOW, "top over the plate, 5.32 to 5.55 on the pictures; Sanwa's drawing gives 5.7", 0.15),
    ),
    look=dict(type="button", style="transport", light="#2f7bff", cap_color="#0d0d0f", ring_dia=27.2, hole_dia=27.2),
    dims=dict(
        ring_top_above_plate=drw(2.8, "OBSC", "level at which it leaves the ring", 0.1),
        flat_top_dia=photo(18.2, LIT, "flat top face", 0.4),
        groove_z0=photo(3.5, "T677", "narrow groove round the cap, lower edge", 0.3),
        groove_z1=photo(3.95, "T677", "narrow groove round the cap, upper edge", 0.3),
        rib_w=photo(3.3, "T687+SHOPCLOSE", "two black ribs on the button's own axis, seen dark through the ring", 0.3),
        rib_reach_r=photo(12.0, "T687", "outer face of the ribs", 0.3),
        skirt_below_plate=photo(9.6, "LOOSEWHITE", "lower edge of the hollow plunger, seen through the clear tube", 1.5),
    ),
    profile=dict(
        kind="hollow turned cap with two ribs",
        base="top of the plate",
        c="photo",
        src="T677",
        tol=0.15,
        solids=[
            dict(rz=CAP),
            dict(box=[2.6, 3.3, 4.4], at=[10.7, 0, -9.2]),
            dict(box=[2.6, 3.3, 4.4], at=[-10.7, 0, -9.2]),
        ],
    ),
    material="plastic",
    colour="#0d0d0f",
    finish="glossy all over like piano lacquer, the flat top mirrors lamps with sharp edges; white on the white edition (#e3e3e1)",
    detail=["The plunger itself never lights up."],
    motion=dict(kind="press", axis="z", travel_mm=pub(2.0, "STORE", "full 2 mm of travel")),
    mount="slides in the clear housing on the switch SW-68",
    refs=[
        ("SHOPCLOSE", "six real plungers from close by"),
        ("USEDTOP", "64 real plungers with mirrored lamps"),
        ("T677", "lit buttons from close by"),
        ("OBSC", "Sanwa's drawing"),
        ("T687", "black plungers from above"),
        ("LOOSEBLACK", "loose button with a black plunger"),
    ],
    build=[
        "Turn the profile; the edge between side and top has a radius of about 0.6.",
        "Keep the groove sharp: it catches a thin line of light all round.",
        "Gloss like lacquer: roughness about 0.05 on top and side.",
        "Press travel 2 mm straight down.",
    ],
    unknown=["shape of the hidden lower part"],
    standard="arcade_button_sanwa_obsf24",
    maker_part="Sanwa OBSC-24-CW/K",
)
TAB = lambda x: [
    dict(box=[0.5, 2.8, 5.0], at=[x, 2.14, 0], colour="#c9b27a", metal=True),
    dict(xy=slot(x, 2.14, 5.0, 2.3, 90), h=0.06, at=[0, 0, 1.84], colour="#cfcfca", metal=True),
    dict(xy=slot(x, 2.14, 3.9, 1.5, 90), h=1.1, at=[0, 0, 0.75], colour="#cfcfca", metal=True),
]
SWITCH_Z = 6.9  # cut ends of the tabs above the desk
P.part(
    "arcade_switch",
    "Switch block SW-68 under the arcade button",
    "switch",
    dict(
        w=photo(12.7, "LOOSEALL", "along the line of its two tabs; read on the 30 mm sister, which has the same switch", 0.5),
        d=drw(7.5, "OBSC", "across, read off the side view", 0.6),
        h=photo(17.8, "OBSC+BOARD", "cut ends of the tabs to the top of the block inside the clear tube", 2.0),
    ),
    look=dict(type="switch"),
    dims=dict(
        end_below_plate=photo(24.95, "LOOSEALL", "lower end of the block; it sits on the board", 0.4),
        tab_w=drw(2.8, "OBSC", "tab of size 110", 0.1),
        tab_t=pub(0.5, "OBSC", "tab of size 110", 0.05),
        tab_pitch=photo(8.95, "BOARD", "between the two slots of the board", 0.3),
        tab_off_axis=photo(2.14, "BOARD+OBSC", "both tabs stand this far beside the middle of the button", 0.3),
        slot_l=photo(5.0, "BOARD", "slot with silver rim in the board, outside", 0.3),
        slot_w=photo(2.3, "BOARD", "slot with silver rim in the board, outside", 0.3),
        tabs_under_board=est(1.9, "cut after soldering; nobody shows the underside from the side", 1.0),
    ),
    profile=dict(
        kind="block with two flat tabs that go through the board and are soldered below",
        base="cut ends of the tabs, 6.9 mm above the desk",
        c="drw",
        src="OBSC",
        tol=0.8,
        solids=[dict(box=[12.7, 7.5, 13.95], r=0.6, at=[0, 1.25, 3.85], colour="#141415"), *TAB(4.73), *TAB(-4.22)],
    ),
    material="plastic block, gold-plated tabs, tin solder",
    colour="#141415",
    finish="matt black, hidden inside the case",
    refs=[
        ("LOOSE", "switch and gold tabs from the side"),
        ("OBSC", "side view with tabs, switch SW-68"),
        ("BOARD", "slots for the tabs"),
        ("CLEARBACK", "solder joints from below"),
    ],
    build=[
        "Hidden: a plain block with two tabs is enough.",
        "The tabs pass through the board; under it sits a small silver solder joint on each (to be seen with the clear bottom).",
    ],
    unknown=["exact outline of the switch"],
    maker_part="Sanwa SW-68",
)

PCB_TOP = photo(
    10.4,
    "CLEARBACK+T692",
    "upper face: bottom plate 5.85 + gap 2.6 + board 1.6, checked on the USB socket that stands on it",
    0.4,
)
BOARD_W = photo(243.6, "BOARD", "printed edge line, 16.6 to 16.9 outside the outer button centres", 0.5)
P.part(
    "pcb",
    "Circuit board",
    "other",
    dict(w=BOARD_W, d=BOARD_W, h=est(1.6, "usual board", 0.1)),
    look=dict(type="panel"),
    dims=dict(
        post_hole_dia=photo(11.66, "BOARD", "16 holes for the posts", 0.15),
        post_hole_grid=photo(60.0, "BOARD+CLEARBACK", "both ways", 0.3),
        silver_line_inset=photo(4.75, "BOARD", "silver line that runs round the board, from its edge", 0.3),
        silver_line_w=photo(0.9, "BOARD", "that line", 0.3),
        corner_r=photo(8.0, "BOARD", "rounded corner, dark on the picture", 3.0),
        slot_l=est(3.4, "slot for a tab of 2.8, inside its silver rim of 5.0 x 2.3", 0.4),
        slot_w=est(0.9, "slot for a tab of 0.5", 0.3),
    ),
    profile=dict(
        kind="flat board with 16 round holes and 128 slots",
        base="its underside",
        c="photo",
        src="BOARD",
        tol=0.5,
        xy=rounded_rect(243.6, 243.6, 8.0),
        holes=[circle(x, y, 5.83, 28) for x in POSTS for y in POSTS]
        + [slot(x + a, y + b, 3.4, 0.9, -25) for x in GRID for y in GRID for a, b in ((3.94, -3.38), (0.16, 4.73))],
    ),
    material="glass fibre board",
    colour="#0c0b10",
    finish="glossy black solder lacquer with bare silver lines 0.5 to 0.9 wide; hidden with the solid bottom, to be seen with the clear one",
    detail=[
        "Silver lines round every button, mm from its middle (right, toward the rear): 7.8/6.8 to 7.8/-3.8; 8.6/8.0 to 22.5/-7.2; the pair -3.2/4.8 to -6.0/-0.9 and -1.3/4.6 to -4.1/-1.3; -4.5/-2.8 to -1.5/-3.9 (0.3 mm).",
        "Between the rows run long straight lines, 13.6 and 11.4 toward the rear and 10.4 toward the player from the middle of a row; near a post hole they go round it at 45 degrees.",
        "On the lower side a maker's sign in white, 36 mm wide and 41 deep, stands in the middle, 17.6 left to 18.6 right and 23.1 rear to 17.9 front of the middle: leave this zone blank.",
        "Lower side also: 2 x 3 pads for a plug 77 mm behind the middle, small parts round the main chip and one small part by the right wall at every second row.",
    ],
    mount="held by the 128 soldered tabs of the buttons; the 16 posts go through it",
    refs=[
        ("BOARD", "upper side with LEDs, slots and holes"),
        ("CLEARBACK", "lower side through the clear plate"),
        ("LAUNCH", "1,000 black boards"),
    ],
    build=["Outline and holes from the list, 1.6 thick. The LEDs sit on the upper side, the chips on the lower side."],
    unknown=["traces of the lower side"],
)
P.part(
    "rgb_led",
    "RGB LED for the ring light",
    "led",
    dict(
        w=photo(5.0, "BOARD", "body; the usual 5050 size", 0.2),
        d=photo(5.0, "BOARD", "body; the usual 5050 size", 0.2),
        h=photo(1.8, "BOARD", "top over the board; the 5050 type has 1.6", 0.2),
    ),
    look=dict(type="led"),
    dims=dict(window_dia=tp(3.8, "std:led_smd_5050", "round window of the plain RGB type", 0.2)),
    profile=dict(
        kind="square body with a round window",
        base="the board",
        c="photo",
        src="BOARD",
        tol=0.2,
        solids=[
            dict(box=[5.0, 5.0, 1.6], r=0.1, colour="#e9e9e4"),
            dict(cyl=[3.8, 0.05], at=[0, 0, 1.58], colour="#fff6ee", glow=1.0),
        ],
    ),
    material="white plastic with a clear window",
    colour="#e9e9e4",
    finish="hidden; only its light is seen through the ring",
    light=dict(colour="#2f7bff", where="two under every arcade ring: one toward the rear right, one toward the front left"),
    refs=[("BOARD", "all LEDs lit red"), ("T677", "light in the rings")],
    build=[
        "Two for each arcade button on the board, 9.07 mm from its middle.",
        "In Blender let the ring itself glow, brighter at these two sides.",
    ],
    standard="led_smd_5050",
    unknown=["maker and type"],
)
P.part(
    "smd_small",
    "Small part beside each LED",
    "other",
    dict(
        w=photo(2.2, "BOARD", "with its two bright solder ends", 0.3),
        d=photo(1.5, "BOARD", "across", 0.3),
        h=est(0.8, "usual height of a part of this size", 0.3),
    ),
    look=dict(type="chip"),
    profile=dict(
        kind="flat block with bright ends",
        base="the board",
        c="photo",
        src="BOARD",
        tol=0.3,
        solids=[
            dict(box=[1.2, 1.3, 0.8], colour="#a08d74"),
            dict(box=[0.5, 1.5, 0.75], at=[0.85, 0, 0], colour="#cfcfca", metal=True),
            dict(box=[0.5, 1.5, 0.75], at=[-0.85, 0, 0], colour="#cfcfca", metal=True),
        ],
    ),
    material="ceramic with tinned ends",
    colour="#a08d74",
    finish="hidden",
    refs=[("BOARD", "two of them at every button"), ("CLEARBACK", "lower side of the same board")],
    build=["Two at each arcade button on the upper side of the board. Only needed for an exploded view."],
    unknown=["what it is: capacitor or diode"],
)
CHIP = lambda id, name, w, d, h, what, look="matt black, to be seen only with the clear bottom", colour="#18181a", tol=1.0, **kw: P.part(
    id,
    name,
    "other",
    dict(
        w=photo(w, "CLEARBACK", "read off the flattened underside", tol),
        d=photo(d, "CLEARBACK", "read off the flattened underside", tol),
        h=est(h, "usual height of such a part", 0.4),
    ),
    look=dict(type="chip"),
    material="black epoxy, tinned legs" if colour == "#18181a" else "ceramic with tinned ends",
    colour=colour,
    finish=look,
    detail=[what],
    refs=[("CLEARBACK", "lower side of the board through the clear plate"), ("LAUNCH", "the maker's page with the boards")],
    build=["Plain block on the lower side of the board. Only needed for the clear bottom or an exploded view."],
    **kw,
)
CHIP(
    "chip_led_driver",
    "LED driver chip",
    11.0,
    6.2,
    1.2,
    "Drives the RGB LEDs of one eighth of the unit.",
    unknown=["type number"],
)
CHIP(
    "chip_main",
    "Main chip",
    10.0,
    10.0,
    1.1,
    "Runs the unit and the USB port; about 12.7 x 11.1 over its legs.",
    unknown=["type number"],
)
CHIP(
    "part_end",
    "Larger part beside each driver chip",
    6.0,
    4.5,
    2.0,
    "One on each short side of a driver chip, bright ends.",
    colour="#b9a98c",
    unknown=["what it is"],
)

# metal front of the USB socket, read off the straight rear picture at 10.84 px per mm: x to the right, y down, from the middle of the front
C163 = 1.63
OPENING = [
    [-4.225, 3.89],
    [4.225, 3.89],
    [4.225, -3.89 + C163],
    [4.225 - C163, -3.89],
    [-4.225 + C163, -3.89],
    [-4.225, -3.89 + C163],
]
FLAP = [[-5.73, -5.42], [-1.21, -5.42], [-1.21, -4.04], [-2.62, -4.04], [-4.45, -2.24], [-4.45, -1.2], [-5.73, -1.2]]
FRONT = [
    FLAP,
    [[-x, y] for x, y in FLAP[::-1]],
    [[-0.78, -5.42], [0.78, -5.42], [0.78, -3.85], [-0.78, -3.85]],
    [[-5.57, -0.85], [-4.65, -0.85], [-4.65, 2.72], [-5.57, 2.72]],
    [[4.65, -0.85], [5.57, -0.85], [5.57, 2.72], [4.65, 2.72]],
    [[-5.73, 3.18], [-4.5, 3.18], [-4.5, 4.33], [4.5, 4.33], [4.5, 3.18], [5.73, 3.18], [5.73, 5.42], [-5.73, 5.42]],
]
METAL = "#d5d2c6"
USB_Z = photo(16.1, "T692", "middle of the metal front above the desk", 0.2)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(11.46, "T692", "metal front, outside; 11.5 on the used unit", 0.15),
        hgt=photo(10.84, "T692", "metal front, outside; the standard part has 10.9", 0.15),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        front_opening_w=photo(8.9, "T692", "between the metal flaps of the front", 0.2),
        front_opening_h=photo(8.37, "T692", "between the metal flaps of the front", 0.2),
        upper_corner_cut=photo(1.8, "T692", "both upper corners, 45 degrees", 0.1),
        slits=photo(0.36, "T692", "two beside the small tongue in the middle of the upper edge, two at each side", 0.1),
        opening_in_plastic_w=pub(8.45, "std:usb_b_receptacle", "USB 2.0 standard", 0.1),
        opening_in_plastic_h=pub(7.78, "std:usb_b_receptacle", "USB 2.0 standard", 0.1),
        tongue_w=pub(5.6, "std:usb_b_receptacle", "USB 2.0 standard", 0.1),
        tongue_h=pub(3.18, "std:usb_b_receptacle", "USB 2.0 standard", 0.05),
        tongue_front_w=photo(4.75, "T692", "flat front of the tongue inside its sloped edges", 0.15),
        tongue_front_h=photo(2.2, "T692", "flat front of the tongue inside its sloped edges", 0.15),
        front_behind_wall=photo(0.8, "T662+T692", "metal front behind the face of the wall", 0.6),
        depth_on_board=tp(16.4, "std:usb_b_receptacle", "usual part", 0.5),
    ),
    profile=dict(
        kind="folded metal box: its front is made of seven flaps with thin slits between them",
        base="its metal front",
        c="photo",
        src="T692",
        tol=0.15,
        solids=[
            *[dict(xy=f, h=0.3, at=[0, 0, -0.3], colour=METAL, metal=True) for f in FRONT],
            dict(
                xy=rounded_rect(11.46, 10.84, 0.5),
                holes=[rounded_rect(10.86, 10.24, 0.3)],
                h=16.0,
                at=[0, 0, -16.35],
                colour="#c9c7bd",
                metal=True,
            ),
            dict(xy=rounded_rect(10.8, 10.2, 0.3), holes=[OPENING], h=8.4, at=[0, 0, -8.8], colour="#0b0b0c"),
            dict(box=[10.8, 10.2, 7.0], at=[0, 0, -15.8], colour="#0b0b0c"),
            dict(box=[5.6, 3.18, 7.4], at=[0, 0.13, -8.8], colour="#4a4a4e"),
            dict(inset=[[0, 0], [0.45, 0.6]], w=5.6, d=3.18, r=0.05, at=[0, 0.13, -1.4], colour="#4a4a4e"),
            *[
                dict(box=[1.0, 0.3, 6.6], at=[x, y, -8.8], colour="#c8a24a", metal=True)
                for x in (-1.1, 1.1)
                for y in (-1.62, 1.88)
            ],
        ],
    ),
    material="nickel-plated steel, black plastic inside, gold-plated contacts",
    colour=METAL,
    finish="bright metal front, dark inside; moulded figures on the tongue are not needed",
    refs=[
        ("USEDREAR", "real socket from close by: flaps, slits, tongue, contacts"),
        ("T692", "straight from the rear"),
        ("T662", "rear wall from above"),
        ("GHOST", "white unit from below"),
        ("WREAR", "used white unit"),
    ],
    build=[
        "Metal front 11.46 x 10.84 made of flaps: two large upper ones with 45 degree corners, a small tongue between them, one at each side, one U below; slits of 0.36 between them.",
        "Cut corners up. Black plastic behind the front, a tongue with sloped edges and four thin contacts in it.",
        "It stands on the board and shows in the opening 12.6 x 11.6 of the rear wall, so a dark gap of 0.4 to 0.6 runs round it.",
    ],
    standard="usb_b_receptacle",
    unknown=["maker of the socket"],
)

# the cable of the black unit, coiled as on the shop picture; ends straight
COIL = [
    [round(47 * math.cos(math.radians(a)), 2), round(47 * math.sin(math.radians(a)), 2), round(2.4 + 4.9 * a / 360, 2)]
    for a in range(0, 1081, 20)
]
GOLD = "#c9a552"
P.part(
    "usb_cable",
    "USB cable, type A to type B",
    "cable",
    dict(dia=photo(4.8, "T697", "round cable, 4.6 to 5.1", 0.2)),
    look=dict(type="cable"),
    dims=dict(
        ferrite_dia=photo(11.2, "T697", "two thick sleeves, one near each plug", 0.4),
        ferrite_l=photo(25.7, "T697", "their length", 0.5),
        ferrite_collar_dia=photo(7.7, "T697", "narrow collar at each end of a sleeve", 0.4),
        plug_a_w=pub(12.0, "std:usb_a_receptacle", "USB standard, metal shell of the A plug", 0.1),
        plug_a_h=pub(4.5, "std:usb_a_receptacle", "USB standard, metal shell of the A plug", 0.1),
        plug_a_body_l=photo(41.9, "T697", "moulded body of the A plug with its neck", 2.0),
        plug_b_body_l=photo(38.5, "T697", "moulded body of the B plug with its neck", 2.0),
        coil_dia=photo(94.0, "T697", "middle of the coil as it lies in the picture", 8.0),
    ),
    profile=dict(
        kind="coiled round cable with two sleeves and two plugs",
        base="the desk",
        c="photo",
        src="T697",
        tol=1.0,
        solids=[
            dict(path=COIL, dia=4.8, colour="#121213"),
            dict(path=[[47, 0, 17.1], [62, 14, 8], [70, 40, 5.6], [70, 62, 5.6]], dia=4.8, colour="#121213"),
            dict(cyl=[11.2, 25.7], at=[70, 36, 5.6], axis=[0, 1, 0], colour="#121213"),
            dict(box=[15.4, 8.5, 41.9], r=1.5, at=[70, 62, 5.6], axis=[0, 1, 0], colour="#121213"),
            dict(box=[12.0, 4.5, 18.7], r=0.3, at=[70, 103.9, 5.6], axis=[0, 1, 0], colour=GOLD, metal=True),
            dict(path=[[47, 0, 2.4], [58, -14, 4], [66, -40, 5.6], [66, -62, 5.6]], dia=4.8, colour="#121213"),
            dict(cyl=[11.2, 25.7], at=[66, -36, 5.6], axis=[0, -1, 0], colour="#121213"),
            dict(box=[11.6, 10.6, 38.5], r=1.5, at=[66, -62, 5.6], axis=[0, -1, 0], colour="#121213"),
            dict(box=[8.45, 7.78, 9.0], r=0.3, at=[66, -100.5, 5.6], axis=[0, -1, 0], colour=GOLD, metal=True),
        ],
    ),
    material="soft plastic, gold-plated plugs",
    colour="#121213",
    finish="satin black, round; a black hook-and-loop strap and a black wire tie hold the coil",
    detail=["The unit sold in 2024 came with an orange-yellow cable of the same kind, its B plug at a right angle (SHOPCABLE)."],
    mount="loose in the box; the B plug goes into the rear wall",
    refs=[("T697", "whole cable beside the unit"), ("SHOPCABLE", "yellow cable of 2024 in its bag")],
    build=["Loose piece, not part of the normal view. Coil it beside the unit or plug it in."],
    unknown=["length of the cable"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------
at = lambda v, src="T692+T687", how="grid of 30.0 mm round the middle of the case", tol=0.2: photo(round(v, 2), src, how, tol)
P.place("case", "case", W / 2, D / 2, photo(LOW_EDGE, "T692", "lowest land of the case", 0.2))
P.place("top_plate", "top_plate", W / 2, D / 2, H - 1.5, parent="case")
P.place("bottom_plate", "bottom_plate", W / 2, D / 2, FOOT, parent="case")
P.place("pcb", "pcb", W / 2, D / 2, PCB_TOP - 1.6, parent="case")
for j, y in enumerate(POSTS, 1):
    for i, x in enumerate(POSTS, 1):
        P.place(
            "bottom_screw",
            f"screw_r{j}c{i}",
            at(CX + x, "SHOPUNDER+CLEARBACK", "60 mm grid of the posts", 0.3),
            at(CY + y, "SHOPUNDER+CLEARBACK", "60 mm grid of the posts", 0.3),
            FOOT,
            face="bottom",
            parent="bottom_plate",
        )
for name, a, b in (("rear_left", -1, -1), ("rear_right", 1, -1), ("front_left", -1, 1), ("front_right", 1, 1)):
    glued = "glued by hand: 109.5 to 111.2 from the middle on the shop unit and the white unit, 105.4 on the units of 2024 and the used one"
    P.place(
        "foot",
        f"foot_{name}",
        at(CX + a * FEET, "T692+GHOST", glued, 1.0),
        at(CY + b * FEET, "T692+GHOST", glued, 1.0),
        0,
        parent="bottom_plate",
    )

# colours of the rings in the shop picture T687, rows from the rear: R red, P purple, G green, B blue, W white
PATTERN = "RRPPPPRR RGPBBPGR GGPBBPGG GGBBBBGG GGPBBPGG GGPBBPGG RGWBBBGR RRPBBPRR".split()
GLOW = dict(R="#ff2a1a", P="#7a3cff", G="#19d455", B="#12a8ff", W="#e8f0ff")
for j, y in enumerate(GRID, 1):
    for i, x in enumerate(GRID, 1):
        n = f"r{j}c{i}"
        number = (
            (8 - j) * 4 + i + (28 if i > 4 else 0)
        )  # figure 1 of the guide: 1 to 32 left half, 33 to 64 right half, both from the front
        X, Y = at(CX + x, LIT + "+T687"), at(CY + y, LIT + "+T687")
        P.place(
            "arcade_ring",
            f"ring_{n}",
            X,
            Y,
            H,
            rot=-65,
            parent="top_plate",
            note="z = top of the plate; the tube hangs 18.2 mm below it",
        )
        P.put(
            "arcade_plunger",
            f"arcade_{n}",
            (X, Y),
            "pads",
            f"Arcade button {number}: row {j} from the rear, column {i} from the left",
            rot_deg=-65,
            light=GLOW[PATTERN[j - 1][i - 1]],
            guide_number=number,
            midi_note=35 + number,
        )
        P.place("arcade_switch", f"switch_{n}", X, Y, SWITCH_Z, rot=-65, parent=f"ring_{n}")
        P.place(
            "rgb_led",
            f"led_{n}_rear",
            at(CX + x + 3.81, "BOARD", "3.81 right and 8.23 toward the rear", 0.2),
            at(CY + y - 8.23, "BOARD", "3.81 right and 8.23 toward the rear", 0.2),
            PCB_TOP,
            rot=-65,
            parent="pcb",
        )
        P.place(
            "rgb_led",
            f"led_{n}_front",
            at(CX + x - 3.81, "BOARD", "3.81 left and 8.23 toward the player", 0.2),
            at(CY + y + 8.23, "BOARD", "3.81 left and 8.23 toward the player", 0.2),
            PCB_TOP,
            rot=-65,
            parent="pcb",
        )
        P.place(
            "smd_small",
            f"smd_{n}_rear",
            at(CX + x - 0.8, "BOARD", "0.8 left and 7.5 toward the rear", 0.5),
            at(CY + y - 7.5, "BOARD", "0.8 left and 7.5 toward the rear", 0.5),
            PCB_TOP,
            rot=25,
            parent="pcb",
        )
        P.place(
            "smd_small",
            f"smd_{n}_front",
            at(CX + x - 5.05, "BOARD", "5.05 left and 1.65 toward the player", 0.5),
            at(CY + y + 1.65, "BOARD", "5.05 left and 1.65 toward the player", 0.5),
            PCB_TOP,
            rot=25,
            parent="pcb",
        )
P.put("usb_b", "rear.usb", (at(CX + 0.07, "T692", "middle of the socket", 0.2), USB_Z), "rear", "USB", face="rear", face_y=1.6)
P.place("usb_cable", "usb_cable", CX, -120.0, 0, shown=False, note="loose in the box; lay it behind the unit or leave it off")

below = float(PCB_TOP) - 1.6
seen = lambda v: at(v, "CLEARBACK", "read off the flattened underside", 1.0)
for i, y in enumerate((90, 30, -30, -90), 1):
    for side, x in (("right", 60.4), ("left", -59.6)):
        hidden = "outside the picture: placed like the row beside it" if side == "left" and abs(y) == 90 else None
        P.place(
            "chip_led_driver",
            f"chip_led_driver_{side}_{i}",
            seen(CX + x),
            seen(CY - y),
            below,
            face="bottom",
            parent="pcb",
            note=hidden,
        )
        for k, dx in (("a", -9.1), ("b", 9.5)):
            P.place(
                "part_end",
                f"part_end_{side}_{i}{k}",
                seen(CX + x + dx),
                seen(CY - y),
                below,
                face="bottom",
                parent="pcb",
                note=hidden,
            )
P.place("chip_main", "chip_main", seen(CX + 0.3), seen(CY - 92.3), below, face="bottom", parent="pcb")

# ---- 5. printing: none on the outside --------------------------------------------------------------------------------------------

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("T687", "work/flat.json", note="")
for key in (
    "T657",
    "T662",
    "T667",
    "T672",
    "T682",
    "T687",
    "T692",
    "T697",
    "USEDTOP",
    "USEDUNDER",
    "SHOPUNDER",
    "GHOST",
    "CLEARBACK",
    "BOARD",
):
    if os.path.exists(f"{P.raw}/work/cam-{key.lower()}.json"):
        P.camera_file(key, f"work/cam-{key.lower()}.json")
P.gaps = [
    "front, left and right: no straight picture was found (looked for pictures on the maker's store, blog and forum, Thomann, Gear4music, Music Store Live, Westend DJ, Audiofanzine, Reverb, Hard Off, YouTube). The three walls carry nothing; their outline is the one measured on the rear picture, checked on four angled pictures.",
    "Thickness of the top plate and of the case floor under it can not be seen: est. Together they are 3.9 mm at most (Sanwa's limit for the button).",
    "Published height 1.75 in (44.45 mm) against 41.2 measured from the desk to the top of the plungers: the maker's number seems rounded up. The pictures are used.",
    "Type and length of the 16 bottom screws: only their flat heads (5.67 mm) and small hexagon (1.55 mm) can be seen.",
    "Lower side of the board: chips and larger parts are placed from one low picture through a clear bottom (1 mm); its thin lines and the small parts are not listed. Hidden in the black unit.",
    "Length of the USB cable is not stated by the maker.",
    "The maker's support has posted a 3D file of the board in the forum. It was not used: every number here is measured on pictures.",
]
P.brief = dict(
    summary="A flat black box, 255 mm square and 36 mm high, with 64 round Sanwa arcade buttons (8 x 8, 30 mm apart) in clear rings that light up in any colour. Nothing is printed on it. One USB type B socket in the middle of the rear wall.",
    start_from="Take arcade_ring, arcade_plunger and arcade_switch from the Midi Fighter 3D and correct the inside of the ring with the shapes of this packet; the case is new.",
    new_shapes=[
        "case: rounded square with 3 degrees of lean, a 45 degree upper edge and a smooth rounded lower edge; every height is the same outline moved inward.",
        "arcade_ring: thin clear skirt, hollow below, in one piece with a clear tube; it needs real refraction to look right.",
    ],
)
PALETTE = json.load(open(f"{P.raw}/work/palette.json")) if os.path.exists(f"{P.raw}/work/palette.json") else []
P.play = [
    "Arcade button: press 2 mm down, its clear ring changes colour; the plunger stays black.",
    "Each ring has two colours that are set in the maker's program: one at rest, one while the button is down. Each button sends its own note (midi_note of the control) on channel 3, a second bank on channel 2.",
    "The host can set each ring to one of 128 colours; the number is the velocity of the note. The list ring_palette holds them as the guide shows them (figure 2).",
    "Movements of the light: 16 steps of brightness, flashing and pulsing at 8 speeds each, and patterns that run out from the pressed button: square, circle, star, triangle.",
    "The colours of the rings in this packet are those of the shop picture from above.",
]
if PALETTE:
    P.extra["ring_palette"] = PALETTE
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
