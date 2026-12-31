"""DJ TechTools Midi Fighter Twister packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder /home/user/raw/djtechtools-midi-fighter-twister/ (see fetch.py of the kit).

Directions: the 16 knobs are up, the USB socket is in the REAR wall, the maker's sign in the FRONT wall, three soft side buttons on each end
(this is how the manual draws it). x = 0 at the left end, y = 0 at the rear wall, z = 0 on the desk, all in mm.
The numbers were read from pictures with solved cameras. Their scale is the 34.0 mm pitch of the knobs, which follows from the 154 mm that the
shop gives for both sides, checked on the USB socket (12.0 x 10.9)."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "djtechtools-midi-fighter-twister"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
P.source(
    "TOP",
    "shopify_Midi_Fighter_Twister_-_Hero.jpg",
    title="Maker's store: black unit from straight above, 1800 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "TOPW",
    "shopify_Midi_Fighter_Twister_-_Top_White.jpg",
    title="Maker's store: white unit from straight above, 1800 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "RTOP",
    "photo/thomann_12577906.jpg",
    title="Shop photo of a real black unit from above, lamps lit, 3000 px",
    tag="photo",
    tol=0.3,
)
P.source("FB", "shopify_Midi_Fighter_Twister_Black_-_Front.jpg", title="Maker's store: black unit from the front, 3204 px")
P.source("FW", "shopify_Twister_White_Front_final.jpg", title="Maker's store: white unit from the front, 3204 px")
P.source("AB", "shopify_Twister_-_Black_34_zoomed.jpg", title="Maker's store: black unit over the front right corner, 3204 px")
P.source("AW", "shopify_Twister_white_3_4.jpg", title="Maker's store: white unit over the front right corner, 3204 px")
P.source("GOLD", "shopify_GoldTwister1.jpg", title="Maker's store: photo of a real black unit with gold caps, 3024 px")
P.source("SILVER", "shopify_SilverTwister.jpg", title="Maker's store: photo of a real black unit with silver caps")
P.source("WFRONT", "djtechtools_White_Front_final.jpg", title="Maker's launch page: white unit, level photo of the front")
P.source("UNDER", "photo/thomann_12577911.jpg", title="Shop photo of a real black unit from straight below, 3000 px")
P.source("UNDERW", "photo/thomann_8693079.jpg", title="Shop photo of a real white unit from straight below, 3000 px")
P.source("UNDERM", "djtechtools_Black_Bottom.jpg", title="Maker's launch page: black unit from straight below")
P.source("DISH", "bonedo_midi_fighter_twister_rear.jpg", title="Review: underside of a black unit from an angle")
P.source("REAR", "photo/thomann_12577921.jpg", title="Shop photo of a real black unit: rear wall with the USB socket, 3000 px")
P.source("REARW", "photo/thomann_8693064.jpg", title="Shop photo of a real white unit: rear wall with the USB socket, 3000 px")
P.source("USB", "photo/thomann_8693094.jpg", title="Shop photo, close by: USB socket in its funnel, white unit, 3000 px")
P.source("FRONT", "photo/thomann_12577916.jpg", title="Shop photo of a real black unit: front wall, 3000 px")
P.source(
    "SIGN", "photo/thomann_8693099.jpg", title="Shop photo, close by: front wall, lower edge and foot of a white unit, 3000 px"
)
P.source("KNOBS", "photo/thomann_8693084.jpg", title="Shop photo, close by: knobs and lamp rings of a white unit, 3000 px")
P.source("CORNER", "photo/thomann_12577901.jpg", title="Shop photo of a real black unit over the rear left corner, 3000 px")
P.source("CORNER2", "photo/thomann_12577891.jpg", title="Shop photo of a real black unit over a front corner, 3000 px")
P.source("SIDE", "djtechtools_Side-buttons_Midi-Fighter-TWister.jpg", title="Maker's blog: right end with the three side buttons")
P.source("LEFTEND", "djtechtools_Black_Perspective-1.jpg", title="Maker's launch page: left end of the black unit")
P.source("LAMPS", "djtechtools_LED_VIEW.jpg", title="Maker's launch page: lamp rings from straight above, some lamps off")
P.source("CIRCLES", "djtechtools_Circles-_Twister.jpg", title="Maker's launch page: lamp rings close up from above")
P.source("CAPS", "shopify_14778949-c240-4ab1-a32f-73f815d4587e.jpg", title="Maker's store: the loose knob caps from the side")
P.source("CAPGOLD", "shopify_ChromaCapsEncoder-ChromeGold.png", title="Maker's store: one loose gold cap from above and the side")
P.source("USED", "marktplaats_0c537992-aa66-4c39-8724-e2b9e6a6c5f6.jpg", title="Used unit on sale")
P.source("CABLE", "photo/thomann_12577931.jpg", title="Shop photo: black unit with the USB cable, 3000 px")
P.source(
    "MANUAL",
    "manual/download_196749.pdf",
    page=3,
    title="Maker's user guide 1.01, page 3: numbers of the knobs and side buttons",
    tag="drw",
    tol=1.5,
)
P.source(
    "STORE",
    url="https://store.djtechtools.com/products/midi-fighter-twister",
    title="Maker's store page: size, weight, connection",
    kind="page",
)
P.source(
    "SHOP",
    url="https://www.thomann.co.uk/dj_techtools_midi_fighter_twister_white.htm",
    title="Shop page: 154 x 154 x 57 mm, 550 g",
    kind="page",
)
P.source(
    "LAUNCH",
    url="https://djtechtools.com/2014/04/06/the-midi-fighter-twister-officially-lifts-off/",
    title="Maker's launch page, 6 April 2014",
    kind="page",
)

RENDERS = "FB+AB+FW+AW"
REAL = "RTOP+KNOBS+GOLD"

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W = photo(154.0, RENDERS, "over the four walls; with the 34.0 mm pitch of the knobs as scale", 0.3)
D = photo(154.0, RENDERS, "over the four walls; with the 34.0 mm pitch of the knobs as scale", 0.3)
H = photo(41.4, "WFRONT+" + RENDERS, "top of the flat plate above the desk", 0.6)
RIM = photo(1.6, "WFRONT+SIGN", "lower rim of the case above the desk", 0.25)
R_CASE = photo(11.4, "UNDER+UNDERW+" + RENDERS, "corner radius over the walls", 0.3)
hw = float(W) / 2

P.identity = dict(
    brand="DJ TechTools",
    model="Midi Fighter Twister",
    maker="DJ TechTools",
    category="pad-controller",
    decks=0,
    mixer_channels=0,
    year_released=pub(2014, "LAUNCH"),
    status="current",
    colours=["black (measured here)", "white: same shapes, white caps, silver-grey print in the discs"],
)
P.body(
    W,
    D,
    H,
    RIM,
    corner_r=R_CASE,
    published=dict(
        width_mm=tp(154, "SHOP", "the maker rounds to 6 in (152.4)"),
        depth_mm=tp(154, "SHOP", "the maker rounds to 6 in (152.4)"),
        height_mm=pub(58.4, "STORE", "2.3 in; the shop says 57"),
        weight_kg=pub(0.907, "STORE", "2.0 lb; the shop says 0.55"),
    ),
    measured=dict(
        height_to_knob_tops=photo(58.6, "WFRONT+" + RENDERS, "top of the caps above the desk", 0.5),
    ),
    feet=dict(count=4, size_mm=[26.8, 11.4], centres_mm=[[16.5, 16.5], [137.5, 16.5], [16.5, 137.5], [137.5, 137.5]]),
    engine=dict(
        body_color="#232327",
        face_color="#232327",
        top_color="#1c1c20",
        legend_color="#f0f0f0",
        top_roughness=0.5,
        body_roughness=0.75,
        top_metalness=0.0,
        edge_round_mm=0.6,
        top_plate_inset_mm=3.0,
        top_plate_color="#1c1c20",
    ),
)
P.materials = [
    dict(part="top plate", material="plastic (est)", finish="matt, very fine grain", color="#1c1c20", src="RTOP"),
    dict(part="case", material="plastic with a soft matt skin (est)", finish="matt, fine grain", color="#232327", src="CORNER"),
    dict(
        part="lamp disc",
        material="clear plastic (est acrylic), printed on its lower face",
        finish="polished",
        color="#0b0a0d",
        src="KNOBS",
    ),
    dict(part="knob cap", material="rubber-like plastic", finish="matt, soft, catches dust", color="#1f1f22", src="RTOP"),
    dict(part="bottom plate", material="plastic (est)", finish="matt, fine grain", color="#1f1f23", src="UNDER"),
    dict(part="feet", material="rubber (est)", finish="matt", color="#1a1a1d", src="UNDER"),
]
P.specs = dict(
    power="USB bus, rated 5 V 250 mA on the label",
    connection="USB 2.0 type B, class compliant MIDI",
    weight_kg=pub(0.907, "STORE", "2.0 lb; the shop says 0.55"),
    controls="16 endless knobs that can be pressed, 6 side buttons",
    lights="per knob 11 white lamps, one long RGB lamp at 6 o'clock, and a red/blue lamp in the 12 o'clock dot",
)
P.io = [dict(panel="rear", what="USB type B", count=1)]
P.check("width with the 34.0 mm knob pitch as scale", 154.0, 154.0, "SHOP", 0.5)
P.check("height to the knob tops against 2.3 in", 58.6, 58.4, "STORE", 1.5)
P.check("USB socket front, width measured on the close photo", 11.7, 12.0, "USB", 4.0)

# ---- 3. pieces -------------------------------------------------------------------------------------------------------------------
arc = lambda cx, cz, r, a0, a1, n=8: [
    [
        round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
        round(cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
    ]
    for i in range(n + 1)
]
circle = lambda x, y, r, n=48: [
    [round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]


def rounded_rect(w, d, r, n=10):
    w, d, r = float(w) / 2, float(d) / 2, float(r)
    return (
        arc(w - r, d - r, r, 0, 90, n)
        + arc(r - w, d - r, r, 90, 180, n)
        + arc(r - w, r - d, r, 180, 270, n)
        + arc(w - r, r - d, r, 270, 360, n)
    )


# case: heights count from its lower rim, 1.6 above the desk
WALL_FOOT = photo(4.6, "WFRONT+" + RENDERS, "upright wall starts, above the desk", 0.4)
WALL_TOP = photo(39.2, RENDERS, "upright wall ends, above the desk", 0.4)
LIP = photo(41.1, RENDERS, "upper rim beside the plate, above the desk", 0.6)
z = lambda v: round(float(v) - float(RIM), 2)
SIDE_Y = [photo(77 + v, "CORNER2+CORNER+SIDE", "side button", 0.4) for v in (-20.4, 0.0, 20.4)]
SIDE_Z = photo(22.75, "CORNER2+CORNER+SIDE", "middle of the side buttons above the desk", 0.5)
USB_Z = photo(21.0, "USB+REAR+REARW", "middle of the socket above the desk", 0.5)
FUNNEL_Z = photo(20.55, "USB+REAR+REARW", "middle of the funnel mouth above the desk", 0.5)
P.part(
    "case",
    "Case: four walls with a sloping upper and lower edge",
    "chassis",
    dict(w=W, d=D, h=photo(39.5, RENDERS, "lower rim to upper rim", 0.6)),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=R_CASE,
        upper_edge_inset=photo(3.0, RENDERS, "sloping upper edge, how far it runs in", 0.2),
        upper_edge_drop=photo(1.9, RENDERS, "sloping upper edge, how far it drops", 0.4),
        upper_rim_corner_r=photo(8.4, RENDERS, "corner at the plate", 0.3),
        lower_edge_inset=photo(2.05, "SIGN+UNDER+" + RENDERS, "sloping lower edge, how far it runs in", 0.3),
        lower_edge_height=photo(3.0, "SIGN+WFRONT+" + RENDERS, "sloping lower edge", 0.4),
        lower_rim_width=photo(1.45, "UNDER+UNDERW", "flat rim between the sloping edge and the bottom plate", 0.2),
        bottom_opening_w=photo(147.1, "UNDER+UNDERW", "inside of the lower rim", 0.3),
        bottom_opening_d=photo(147.1, "UNDER+UNDERW", "inside of the lower rim", 0.3),
        usb_mouth_w=photo(18.0, "USB+REAR+REARW", "mouth of the funnel round the USB socket", 0.5),
        usb_mouth_h=photo(17.3, "USB+REAR+REARW", "mouth of the funnel round the USB socket", 0.4),
        usb_funnel_depth=photo(3.1, "USB", "from the wall to the socket", 0.6),
        wall_mm=est(2.5, "usual wall of a moulded case", 0.7),
    ),
    profile=dict(
        kind="rounded box with sloping upper and lower edges, open above and below",
        base="lower rim of the case, 1.6 mm above the desk",
        c="photo",
        src="FB",
        tol=0.4,
        solids=[
            dict(inset=[[2.05, 0], [0, z(WALL_FOOT)], [0, z(WALL_TOP)], [3.0, z(LIP)]], w=154, d=154, r=11.4),
            dict(box=[148.0, 148.0, 6], r=8.4, at=[0, 0, z(LIP) - 2.0], cut=True),
            dict(box=[147.1, 147.1, 6], r=12.6, at=[0, 0, -4.0], cut=True),
            dict(
                box=[149.0, 149.0, 60], r=9.0, at=[0, 0, 2.0], cut=True, within=dict(box=[200, 200, z(LIP) - 4.0], at=[0, 0, 2.0])
            ),
            dict(
                inset=[[0, 0], [2.9, 3.1], [2.9, 8]], w=18.0, d=17.3, r=0.4, at=[0, -77.0, z(FUNNEL_Z)], axis=[0, 1, 0], cut=True
            ),
        ]
        + [
            dict(
                cyl=[11.7, 4],
                at=[s * 77.0 - (2.0 if s > 0 else -2.0) * 0 - s * 3.0, float(y) - 77, z(SIDE_Z)],
                axis=[s, 0, 0],
                cut=True,
            )
            for s in (-1, 1)
            for y in SIDE_Y
        ],
    ),
    material="plastic with a soft matt skin (est)",
    colour="#232327",
    finish="matt, very fine grain; the walls look lighter than the sloping edge because they face the light",
    detail=[
        "The upper edge slopes: 3.0 mm in and 1.9 mm down, all round. A thin dark gap separates it from the plate.",
        "The lower edge slopes in by 2.05 mm over 3 mm, then comes a flat rim and the seam of the bottom plate.",
        "Front wall: the maker's sign, 13.3 x 15.7 mm, stands in the wall as a relief. Leave that zone blank.",
        "Rear wall: a funnel with four sloping faces leads to the USB socket.",
    ],
    mount="the bottom plate is let in from below",
    refs=[
        ("FB", "front wall and sloping upper edge"),
        ("SIGN", "lower edge, seam and foot"),
        ("CORNER", "corner over the rear left"),
        ("REAR", "rear wall"),
        ("UNDER", "lower rim from below"),
    ],
    build=[
        "Rounded box 154 x 154 with corner radius 11.4 from 1.6 to 41.1 above the desk.",
        "Slope the upper edge 3.0 in and 1.9 down, the lower edge 2.05 in over 3.0.",
        "Cut the opening for the top plate (148.0, corner radius 8.4) and for the bottom plate (147.1, corner radius 12.6).",
        "Cut the USB funnel in the rear wall and the six round places of the side buttons in the ends.",
    ],
    unknown=["wall thickness", "whether the soft skin is paint or a silicone sleeve"],
)

GX = [photo(v, RENDERS, "column of knobs", 0.2) for v in (26, 60, 94, 128)]
GY = [photo(v, RENDERS, "row of knobs", 0.2) for v in (26, 60, 94, 128)]
PLATE_T = est(2.0, "usual sheet; its edge can not be seen", 0.8)
P.part(
    "top_plate",
    "Top plate with 16 round openings",
    "plate",
    dict(w=photo(147.7, RENDERS, "edge to edge", 0.3), d=photo(147.7, RENDERS, "edge to edge", 0.3), h=PLATE_T),
    look=dict(type="plate"),
    dims=dict(
        corner_r=photo(8.3, RENDERS, "corner of the plate", 0.2),
        disc_openings_dia=photo(30.3, "KNOBS+" + REAL, "round openings of the lamp discs", 0.3),
        gap_round_it=photo(0.2, "CORNER+GOLD", "dark line between plate and case", 0.1),
    ),
    profile=dict(
        kind="flat plate with 16 round holes",
        base="its underside",
        c="photo",
        src="TOP",
        tol=0.3,
        xy=rounded_rect(147.7, 147.7, 8.3),
        holes=[circle(float(x) - 77, float(y) - 77, 15.15) for y in GY for x in GX],
    ),
    material="plastic (est)",
    colour="#1c1c20",
    finish="matt, very fine grain, no printing at all",
    detail=["Nothing is printed on it.", "It stands 0.3 mm over the upper rim of the case."],
    mount="lies in the opening of the case",
    refs=[("TOP", "outline and openings from above"), ("RTOP", "real unit from above"), ("CORNER", "edge and gap")],
    build=[
        "Plate 147.7 x 147.7 with corner radius 8.3.",
        "Sixteen round openings of 30.3 mm, pitch 34.0 both ways, first one at x 26, y 26.",
    ],
    unknown=["thickness", "material"],
)

# lamp disc: heights count from its lower face
STEP = 26.3
DOTS = [round((k - 5) * STEP, 2) for k in range(11)]  # degrees from the rear, clockwise
R_DOT, D_DOT = 12.12, 2.7
BAR0, BAR1, BAR_A = 10.5, 13.75, 30.4  # the ends are half circles
polar = lambda r, a: [round(r * math.sin(math.radians(a)), 3), round(-r * math.cos(math.radians(a)), 3)]


def bar_outline(r0=BAR0, r1=BAR1, half=BAR_A, n=20):
    rm, e = (r0 + r1) / 2, (r1 - r0) / 2
    a = half - math.degrees(e / rm)  # middle of the round end
    outer = [polar(r1, 180 - a + 2 * a * i / n) for i in range(n + 1)]
    inner = [polar(r0, 180 + a - 2 * a * i / n) for i in range(n + 1)]
    end = lambda s, k: [
        [
            round(rm * math.sin(math.radians(180 + s * a)) + e * math.cos(t), 3),
            round(-rm * math.cos(math.radians(180 + s * a)) + e * math.sin(t), 3),
        ]
        for t in [math.radians(-90 + 180 + s * a) + k * math.pi * (j / 8) for j in range(1, 8)]
    ]
    return outer + end(1, 1) + inner + end(-1, 1)


HUB = est(5.0, "hole for the shaft, hidden under the knob", 2)
DISC_T = photo(1.5, "GOLD+KNOBS", "from the print on its lower face to its upper face", 0.5)
P.part(
    "lamp_disc",
    "Clear lamp disc with the print of the ring",
    "lens",
    dict(dia=photo(29.8, REAL, "outside", 0.2), h=DISC_T),
    look=dict(type="lens"),
    dims=dict(
        dot_count=photo(11, "RTOP", "white dots", 0),
        dot_dia=photo(D_DOT, "RTOP+LAMPS+CIRCLES", "clear dots in the print; lit ones look 2.8", 0.1),
        dot_circle_r=photo(R_DOT, "RTOP+LAMPS+CIRCLES", "circle through the middles of the dots", 0.05),
        dot_step_deg=photo(STEP, "RTOP+LAMPS+CIRCLES", "from dot to dot; the sixth stands exactly at the rear", 0.1),
        bar_inner_r=photo(BAR0, "RTOP+LAMPS+CIRCLES", "long lamp at the front", 0.15),
        bar_outer_r=photo(BAR1, "RTOP+LAMPS+CIRCLES", "long lamp at the front", 0.1),
        bar_half_angle_deg=photo(BAR_A, "RTOP+LAMPS+CIRCLES", "from its middle to the tip of its round end", 0.5),
        hub_hole_dia=HUB,
    ),
    profile=dict(
        kind="clear disc with a printed lower face",
        base="its lower face",
        c="photo",
        src="CIRCLES",
        tol=0.15,
        solids=[
            dict(
                xy=circle(0, 0, 14.85, 72),
                holes=[circle(*polar(R_DOT, a), D_DOT / 2, 24) for a in DOTS] + [bar_outline()],
                h=0.06,
                colour="#0b0a0d",
            ),
            *[dict(cyl=[D_DOT, 0.05], at=[*polar(R_DOT, a), 0.0], colour="#ffffff", glow=1.0) for a in DOTS],
            dict(xy=bar_outline(), h=0.05, colour="#54c8ff", glow=1.0),
            dict(cyl=[29.8, round(float(DISC_T) - 0.07, 2)], at=[0, 0, 0.07], colour="#e8eef2", alpha=0.14, bevel=0.1),
        ],
    ),
    material="clear plastic (est acrylic), printed black on its lower face; silver-grey print on the white unit",
    colour="#0b0a0d",
    finish="polished: it mirrors, and shows the dots a second time in its edge",
    light=dict(
        colour="#ffffff",
        where="11 dots light up white one after the other and show the value; the long bar at 6 o'clock takes any colour",
        note="the dot at 12 o'clock can also turn red or blue (centre mark of the detent)",
        off="unlit dots are light grey",
        bar_colours=["#54c8ff light blue on the shop photos", "any other"],
    ),
    detail=[
        "The print stops 0.05 mm before the edge of the disc; dots and bar are left clear.",
        "The dots of the ring shine through the clear side wall: every dot has a faint twin at the edge.",
        "The first units of 2013/14 on the maker's own photos had see-through discs without the black print.",
    ],
    mount="lies in a round opening of the top plate, the knob shaft goes through its middle",
    refs=[
        ("CIRCLES", "ring from close by"),
        ("LAMPS", "lit and unlit dots"),
        ("RTOP", "real unit"),
        ("KNOBS", "disc of the white unit from an angle"),
        ("GOLD", "edge of the disc"),
    ],
    build=[
        "Clear disc 29.8 wide with a black print on its lower face.",
        "Eleven clear dots of 2.7 mm on a circle of 12.12 mm radius, 26.3 degrees apart, the middle one toward the rear.",
        "One long bar toward the front: 10.5 to 13.75 mm from the middle, 30.4 degrees to each side, round ends.",
        "Put a white light under each dot and a coloured one under the bar.",
    ],
    unknown=["how the lamps are made under the disc", "size of the hole for the shaft"],
)

# knob: heights count from the top face of the plate
GAP_K = 1.5
CAP_H = photo(15.7, "CAPS+" + RENDERS, "cap alone, lower edge to top", 0.2)
RZ = [
    [0, 0],
    [8.95, 0],
    [9.2, 0.12],
    [9.25, 0.3],
    [9.17, 2.75],
    [7.85, 5.2],
    [7.36, 14.4],
    [7.31, 14.85],
    [7.15, 15.3],
    [6.95, 15.57],
    [6.7, 15.69],
    [6.45, 15.68],
    [5.6, 15.5],
    [4.5, 15.31],
    [3.53, 15.23],
    [0, 15.22],
]
UP = lambda rz, s: [[r, round(h + s, 2)] for r, h in rz]
FL_N, FL_W, FL_FOOT, FL_TOP = 18, 1.15, 0.5, 0.3
lean = math.atan2((7.85 - FL_FOOT) - (7.36 - FL_TOP), 14.4 - 5.2)
FLUTES = []
for k in range(FL_N):
    a = math.radians(10 + 20 * k)
    r0 = 7.85 - FL_FOOT + FL_W / 2  # axis of the groove at its foot
    FLUTES.append(
        dict(
            cyl=[FL_W, 9.6],
            at=[round(r0 * math.sin(a), 3), round(-r0 * math.cos(a), 3), round(GAP_K + 5.2, 2)],
            axis=[round(-math.sin(lean) * math.sin(a), 5), round(math.sin(lean) * math.cos(a), 5), round(math.cos(lean), 5)],
            cut=True,
        )
    )
P.part(
    "knob",
    "Knob cap of the push encoder",
    "encoder",
    dict(
        dia=photo(18.5, RENDERS + "+RTOP", "skirt", 0.15),
        h=photo(17.2, "WFRONT+" + RENDERS, "top of the cap over the plate", 0.4),
        top_dia=photo(13.4, RENDERS, "flat ring at the top", 0.3),
    ),
    look=dict(type="encoder", style="fluted", cap_color="#1f1f22", body_color="#1f1f22", ribs=FL_N),
    dims=dict(
        cap_h=CAP_H,
        gap_under_skirt=photo(GAP_K, "WFRONT+KNOBS", "lower edge of the cap over the plate", 0.5),
        band_h=photo(2.75, "CAPS+" + RENDERS, "upright band at the foot", 0.2),
        cone_top_h=photo(5.2, "CAPS+" + RENDERS, "end of the sloping shoulder over the lower edge", 0.15),
        body_foot_dia=photo(15.7, "CAPS+" + RENDERS, "body over the shoulder", 0.2),
        body_top_dia=photo(14.7, "CAPS+" + RENDERS, "body just under the round edge", 0.2),
        dish_floor_dia=photo(7.06, RENDERS, "flat floor of the hollow in the top", 0.15),
        dish_depth=photo(0.47, RENDERS, "hollow in the top", 0.1),
        flute_count=photo(FL_N, RENDERS + "+RTOP", "counted", 0),
        flute_w=photo(FL_W, "RTOP+KNOBS", "width of a groove at its foot", 0.2),
        flute_depth_foot=photo(FL_FOOT, "RTOP+KNOBS", "depth of a groove at its foot", 0.2),
        flute_depth_top=photo(FL_TOP, "KNOBS+CAPGOLD", "depth under the top edge", 0.2),
        shaft_dia=est(6.0, "usual encoder shaft; the caps are sold for encoders", 0.3),
    ),
    profile=dict(
        kind="revolve",
        rz=UP(RZ, GAP_K),
        base="top face of the plate; the cap itself starts 1.5 mm higher",
        c="photo",
        src="CAPS",
        tol=0.2,
        solids=[dict(rz=UP(RZ, GAP_K)), *FLUTES],
    ),
    material="rubber-like plastic, push fit",
    colour="#1f1f22",
    finish="matt and soft, dust sticks to it; no pointer line",
    detail=[
        "Wide skirt with an upright band, a sloping shoulder, then a slightly tapered body with 18 round-bottomed grooves.",
        "The grooves end square on the shoulder, where each shows a small dark pocket, and run out under the round top edge.",
        "The top has a shallow hollow with a flat floor.",
        "The cap can be pulled off; the maker sells it in many colours and in gold, silver and black chrome.",
    ],
    motion=dict(
        kind="rotate and push",
        axis="z",
        range_deg=None,
        push_mm=est(0.5, "usual push of an encoder", 0.4),
        note="turns without end",
    ),
    mount="push fit on the shaft of the encoder, floats over the lamp disc",
    refs=[
        ("CAPS", "loose caps from the side"),
        ("CAPGOLD", "loose gold cap, grooves"),
        ("KNOBS", "white caps from close by"),
        ("RTOP", "from straight above"),
        ("FB", "side view"),
    ],
    build=[
        "Turn the outline.",
        "Cut 18 round grooves 1.15 wide, 0.5 deep at the foot and 0.3 at the top, from the shoulder up to the round edge.",
        "Leave the gap to the disc open: its shadow shows.",
    ],
    unknown=["bore", "maker and type of the encoder under it"],
)

DISH_R, FACE_R = 5.85, 0.9
big = (DISH_R**2 + FACE_R**2) / (2 * FACE_R)
HOLLOW = [
    [round(DISH_R * i / 8, 3), round(-(FACE_R - (big - math.sqrt(big**2 - (DISH_R * i / 8) ** 2))), 3)] for i in range(8, -1, -1)
]
P.part(
    "side_key",
    "Side button: round hollow in the wall",
    "button",
    dict(
        dia=photo(11.7, "CORNER2+CORNER+SIDE", "edge of the hollow", 0.3),
        protrude=est(0.0, "its edge is level with the wall", 0.2),
    ),
    look=dict(type="button", style="rubber unlit", cap_color="#232327"),
    dims=dict(hollow_depth=photo(FACE_R, "CORNER2+GOLD+SIDE", "middle of the hollow behind the wall", 0.5)),
    profile=dict(
        kind="revolve", rz=[[0, -3.0], [DISH_R, -3.0]] + HOLLOW, base="outside of the wall", c="photo", src="CORNER2", tol=0.5
    ),
    material="same as the wall",
    colour="#232327",
    finish="matt like the wall, no sign on it, no light",
    detail=["No gap round it: the wall itself gives way under the finger."],
    motion=dict(kind="press", axis="toward the middle of the case", travel_mm=est(0.5, "soft wall over a small switch", 0.3)),
    mount="part of the wall; a switch sits behind it",
    refs=[
        ("CORNER2", "three hollows on an end"),
        ("CORNER", "three hollows on the left end"),
        ("SIDE", "right end"),
        ("GOLD", "right end"),
    ],
    build=[
        "Press a shallow round hollow 11.7 mm wide into the wall.",
        "Three on each end: middles 20.4 mm apart, 22.75 above the desk.",
    ],
    unknown=["the switch behind it"],
)

C163 = 1.63
OPENING = [
    [-4.225, 3.89],
    [4.225, 3.89],
    [4.225, -3.89 + C163],
    [4.225 - C163, -3.89],
    [-4.225 + C163, -3.89],
    [-4.225, -3.89 + C163],
]
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(12.0, "USB+REAR", "metal front; standard size", 0.3),
        hgt=photo(10.9, "USB+REAR", "metal front; standard size", 0.2),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_in_metal_w=tp(8.45, "std:usb_b_receptacle", "USB 2.0 standard", 0.1),
        opening_in_metal_h=tp(7.78, "std:usb_b_receptacle", "USB 2.0 standard", 0.1),
        upper_corner_cut=tp(1.63, "std:usb_b_receptacle", "both upper corners, 45 degrees", 0.05),
        tongue_w=tp(5.6, "std:usb_b_receptacle", "USB 2.0 standard", 0.1),
        tongue_h=tp(3.18, "std:usb_b_receptacle", "USB 2.0 standard", 0.05),
        front_behind_wall=photo(2.5, "USB", "metal front behind the wall", 0.6),
    ),
    profile=dict(
        kind="metal box with the type B opening",
        base="its metal front, 2.5 mm behind the wall",
        c="3p",
        src="std:usb_b_receptacle",
        tol=0.2,
        solids=[
            dict(xy=rounded_rect(12.0, 10.9, 0.5), holes=[OPENING], h=0.4, at=[0, 0, -0.4], colour="#d5d2c6", metal=True),
            dict(
                xy=rounded_rect(12.0, 10.9, 0.5),
                holes=[rounded_rect(11.3, 10.2, 0.3)],
                h=16.0,
                at=[0, 0, -16.4],
                colour="#c9c7bd",
                metal=True,
            ),
            dict(xy=rounded_rect(11.2, 10.1, 0.3), holes=[OPENING], h=8.5, at=[0, 0, -8.9], colour="#0b0b0c"),
            dict(box=[11.2, 10.1, 7.0], at=[0, 0, -15.9], colour="#0b0b0c"),
            dict(box=[5.6, 3.18, 8.4], r=0.2, at=[0, -0.8, -8.9], colour="#1d1d22"),
        ],
    ),
    material="nickel-plated steel, black plastic inside",
    colour="#d5d2c6",
    finish="bright metal front, dark inside, black tongue, four gold contacts",
    refs=[("USB", "socket in its funnel from close by"), ("REAR", "rear wall"), ("REARW", "rear wall of the white unit")],
    build=["Metal front 12.0 x 10.9 with the type B opening, cut corners up.", "Black inside, tongue 5.6 x 3.18."],
    standard="usb_b_receptacle",
    unknown=["maker of the socket"],
)

# bottom plate: heights count from its lower face, level with the rim of the case
DISH_D = photo(18.0, "UNDER+UNDERW+DISH", "label behind the lower face of the plate, from the shift of its middle", 3.0)
dd = float(DISH_D)
P.part(
    "bottom_plate",
    "Bottom plate with a round hollow",
    "plate",
    dict(
        w=photo(146.9, "UNDER+UNDERW", "to the dark seam", 0.3),
        d=photo(146.9, "UNDER+UNDERW", "to the dark seam", 0.3),
        h=photo(dd + 2.0, "UNDER+DISH", "with the hollow part that goes up into the case", 3.0),
    ),
    look=dict(type="plate"),
    dims=dict(
        corner_r=photo(12.55, "UNDER+UNDERW", "corner of the plate, larger than the corner of the case", 0.3),
        hollow_dia=photo(127.6, "UNDER+UNDERW+UNDERM", "mouth of the hollow", 0.8),
        hollow_floor_dia=photo(98.6, "UNDER+UNDERW+UNDERM", "floor of the hollow, filled by the label", 1.5),
        hollow_depth=DISH_D,
        sheet_mm=est(2.0, "usual sheet of a moulded part", 0.7),
    ),
    profile=dict(
        kind="square plate with a round hollow like a bowl",
        base="its lower face, 1.6 mm above the desk",
        c="photo",
        src="UNDER",
        tol=0.5,
        solids=[
            dict(xy=rounded_rect(146.9, 146.9, 12.55), holes=[circle(0, 0, 63.8, 96)], h=2.0),
            dict(rz=[[63.8, 0], [66.0, 2.0], [51.0, dd + 2.0], [0, dd + 2.0], [0, dd], [49.3, dd], [63.8, 0]]),
        ],
    ),
    material="plastic (est)",
    colour="#1f1f23",
    finish="matt, fine grain",
    detail=[
        "The hollow keeps the middle of the case off the desk; its wall slopes from the wide mouth to the label.",
        "No screws can be seen: they may sit under the label or the feet.",
    ],
    mount="let into the lower opening of the case",
    refs=[
        ("UNDER", "real black unit from below"),
        ("UNDERW", "real white unit from below"),
        ("UNDERM", "maker's photo from below"),
        ("DISH", "hollow from an angle"),
    ],
    build=[
        "Plate 146.9 x 146.9 with corner radius 12.55.",
        "Round hollow: mouth 127.6 wide, floor 98.6 wide.",
        "Dark seam of 0.1 to 0.2 mm to the case.",
    ],
    unknown=["screws", "exact depth and curve of the hollow"],
)
P.part(
    "label",
    "Round label in the hollow",
    "label",
    dict(dia=photo(98.4, "UNDER+UNDERW+UNDERM", "outside", 1.5), h=est(0.3, "thin film or sheet", 0.2)),
    look=dict(type="label"),
    material="printed film or thin metal (est), fine sparkling grain",
    colour="#2b2a32",
    finish="satin with a fine metallic grain; white print",
    printed=[
        "one line round the edge, the unit's name, its model number and four approval marks: see bottom_panel in dossier.json",
        "large maker's sign: blank zone",
    ],
    refs=[("UNDER", "whole label"), ("UNDERW", "label of the white unit"), ("UNDERM", "maker's photo")],
    build=["Flat disc 98.4 wide on the floor of the hollow.", "Print as listed in bottom_panel of dossier.json."],
    unknown=["material"],
)

# foot: hull of two circles on the diagonal, drawn for the front right corner
C1, R1, C2, R2 = 65.75, 5.71, 54.2, 4.73  # middles from the middle of the case, both ways
FM = round((C2 - R2 + C1 + R1) / 2, 3)


def hull(r1, r2, n=14):
    c1, c2 = (C1 - FM) * math.sqrt(2), (C2 - FM) * math.sqrt(2)
    a = math.degrees(math.acos((r1 - r2) / (c1 - c2)))
    pts = arc(c1, 0, r1, -a, a, n) + arc(c2, 0, r2, a, 360 - a, n)
    s = math.sqrt(0.5)
    return [[round(s * (u - v), 3), round(s * (u + v), 3)] for u, v in pts]


P.part(
    "foot",
    "Rubber foot, long, wider toward the corner",
    "foot",
    dict(
        w=photo(22.0, "UNDER+UNDERW", "over both ends, along the edge of the case", 0.3),
        d=photo(22.0, "UNDER+UNDERW", "the same the other way", 0.3),
        h=photo(1.6, "WFRONT+SIGN", "under the bottom plate", 0.25),
    ),
    look=dict(type="foot"),
    dims=dict(
        length=photo(26.8, "UNDER+UNDERW", "along the diagonal", 0.2),
        width_outer_end=photo(11.4, "UNDER+UNDERW", "round end toward the corner", 0.1),
        width_inner_end=photo(9.45, "UNDER+UNDERW", "round end toward the middle", 0.1),
        edge_inset=photo(1.2, "UNDER+UNDERW", "from the outline to the flat contact face", 0.2),
        middle_of_outer_end=photo(C1, "UNDER+UNDERW", "from the middle lines of the case, both ways", 0.2),
        middle_of_inner_end=photo(C2, "UNDER+UNDERW", "from the middle lines of the case, both ways", 0.2),
    ),
    profile=dict(
        kind="long foot with two round ends of different size and a rounded lower edge",
        base="the desk",
        c="photo",
        src="UNDER",
        tol=0.2,
        solids=[
            dict(xy=hull(R1 - 1.2, R2 - 1.2), h=0.25),
            dict(xy=hull(R1 - 0.6, R2 - 0.6), h=0.4, at=[0, 0, 0.1]),
            dict(xy=hull(R1 - 0.2, R2 - 0.2), h=0.6, at=[0, 0, 0.35]),
            dict(xy=hull(R1, R2), h=1.4, at=[0, 0, 0.7]),
        ],
    ),
    material="rubber (est)",
    colour="#1a1a1d",
    finish="matt, collects dust; white-grey on the white unit",
    detail=[
        "Points to the corner at 45 degrees; the wide end lies outside.",
        "A fine dark line runs round it: it sits in a shallow pocket.",
    ],
    mount="let into a pocket of the bottom plate (est: glued)",
    refs=[("UNDER", "four feet of the black unit"), ("UNDERW", "four feet of the white unit"), ("SIGN", "foot from the side")],
    build=[
        "Outline: two circles of 11.4 and 9.45 mm, middles 16.3 mm apart, joined by straight sides.",
        "Round the lower edge 1.2 mm in.",
        "This drawing is the front right foot; turn it by 90, 180 and 270 degrees for the others.",
    ],
    unknown=["depth of the pocket"],
)
P.part(
    "usb_cable",
    "USB cable, type A to type B",
    "cable",
    dict(w=est(12.0, "usual type B plug", 1.0), d=est(1500, "length not stated", 700), h=est(10.8, "usual type B plug", 1.0)),
    look=dict(type="cable"),
    material="black cable",
    colour="#141416",
    finish="satin",
    refs=[("CABLE", "unit with its cable"), ("STORE", "in the box")],
    build=["Not part of the unit: leave it out or use any USB A to B cable."],
    unknown=["length", "plug shape"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------
P.place("case", "case", hw, hw, RIM)
P.place("top_plate", "top_plate", hw, hw, round(float(H) - 2.0, 2), parent="case")
P.place("bottom_plate", "bottom_plate", hw, hw, RIM, parent="case")
P.place(
    "label",
    "label",
    photo(hw + 0.5, "UNDER+UNDERW+UNDERM", "middle of the label", 1.0),
    photo(hw, "UNDER+UNDERW+UNDERM", "middle of the label", 1.0),
    round(float(RIM) + dd, 2),
    face="bottom",
    parent="bottom_plate",
)
for name, sx, sy, turn in (
    ("front_right", 1, 1, 0),
    ("front_left", -1, 1, 90),
    ("rear_left", -1, -1, 180),
    ("rear_right", 1, -1, 270),
):
    P.place(
        "foot",
        f"foot_{name}",
        photo(hw + sx * FM, "UNDER+UNDERW", "middle of its outline", 0.3),
        photo(hw + sy * FM, "UNDER+UNDERW", "middle of its outline", 0.3),
        0,
        rot=turn,
        parent="bottom_plate",
    )
n = 0
for j, y in enumerate(GY, 1):
    for i, x in enumerate(GX, 1):
        n += 1
        P.place("lamp_disc", f"disc_{n}", x, y, round(float(H) + 1.2 - float(DISC_T), 2), parent="top_plate")
        P.put(
            "knob",
            f"knob_{n}",
            (x, y),
            "knobs",
            f"Knob {n}: row {j} from the rear, column {i} from the left",
            manual_ref=f"Encoder {n}",
        )
for face, letter in (("left", "left"), ("right", "right")):
    for i, y in enumerate(SIDE_Y, 1):
        P.put(
            "side_key",
            f"side_{letter}_{i}",
            (y, SIDE_Z),
            "side",
            f"{letter.capitalize()} side button {i}, counted from the rear",
            face=face,
            manual_ref=f"{letter.capitalize()} Side {i}",
        )
P.put(
    "usb_b", "rear.usb", (photo(hw, "USB+REAR+REARW", "middle of the socket", 0.4), USB_Z), "rear", "USB", face="rear", face_y=2.5
)
P.place("usb_cable", "usb_cable", hw, -60, 0, shown=False)

# ---- 5. printing -------------------------------------------------------------------------------------------------------------------
P.brand([hw - 7.1, 13.7, hw + 6.2, 29.6], "WFRONT", "maker's sign as a relief in the front wall", face="front")
# underside: u to the right, v down from the middle of the label, seen from below with the rear edge up; plan x = middle - u, y = middle + v
LX = hw + 0.5
under = lambda u0, v0, u1, v1: dict(x0=round(LX - u0, 2), x1=round(LX - u1, 2), y0=round(hw + v0, 2), y1=round(hw + v1, 2))
P.extra["bottom_panel"] = dict(
    reads="Seen from below with the rear edge (USB) on top, x runs to the left. x0 = left edge of the first letter, x1 = right edge of the last one, y0 = top of the capitals, y1 = their foot; unit coordinates in mm, on the label in the hollow.",
    c="photo",
    src="UNDER+UNDERM",
    tol_mm=0.5,
    colour="#e9e9ee",
    prints=[
        dict(
            kind="printed_arc_text",
            text="Designed by DJ Tech Tools in San Francisco | Assembled in China | Rated 5V 250 mA | This device is RoHS compliant",
            centre=[LX, hw],
            r_mm=44.0,
            r_top_mm=47.0,
            from_deg=-116.3,
            to_deg=118.3,
            size_mm=2.6,
            note="degrees from the rear edge, clockwise as seen from below; the tops of the letters point outward",
        ),
        dict(
            kind="printed_text",
            text="MIDI FIGHTER TWISTER",
            size_mm=2.34,
            font="plain sans serif capitals, light (Myriad kind)",
            **under(-20.65, 25.71, 20.66, 28.05),
        ),
        dict(
            kind="printed_text",
            text="MF-0007",
            size_mm=2.18,
            font="plain sans serif (Myriad kind)",
            **under(-7.6, 33.15, 7.6, 35.33),
        ),
        dict(kind="approval_mark", what="FCC mark", **under(-11.0, 38.9, -5.2, 42.4)),
        dict(kind="approval_mark", what="C-tick mark: tick in a disc", **under(-4.0, 38.9, 0.0, 42.4)),
        dict(kind="approval_mark", what="CE mark", **under(1.5, 38.9, 7.5, 42.4)),
        dict(kind="approval_mark", what="crossed-out bin", **under(8.7, 38.9, 12.6, 42.4)),
        dict(kind="brand_mark", what="large maker's sign", note="leave blank", **under(-21.5, -30.7, 19.2, 19.4)),
    ],
)

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="")
for key in ("FB", "AB", "FW", "AW", "GOLD", "RTOP", "CORNER", "CORNER2", "FRONT", "REAR", "WFRONT", "KNOBS", "UNDER"):
    if os.path.exists(f"{P.raw}/work/cam-{key.lower()}.json"):
        P.camera_file(key, f"work/cam-{key.lower()}.json")
P.gaps = [
    "inside: no picture of an opened unit was found (maker, shops, reviews, forums and used listings were searched). Not known: board, encoders, lamps, switches, screws, wall thickness.",
    "left and right end: no picture straight onto an end was found; both ends are measured on angled pictures with solved cameras.",
    "Published size: the shop says 154 x 154 x 57 mm, the maker 6 x 6 x 2.3 in (152.4 x 152.4 x 58.4). The knob pitch of 34.0 mm follows from the 154.",
    "Weight: 2.0 lb (0.907 kg) on the maker's page, 0.55 kg at the shop; the packed weight may be meant by the first.",
    "Screws: none can be seen from below; they may sit under the label or the feet.",
    "Shops: thomann.co.uk (black unit) and gear4music.ie showed a bot check to the tool and were left alone; their pictures came from the open image servers.",
]
P.brief = dict(
    summary="A flat square box, 154 mm on each side, with 16 soft fluted knobs in four rows. Under every knob lies a clear disc with a black print: eleven white dots and one long coloured bar toward the player. Three shallow round hollows in each end are the side buttons.",
    start_from="Same family as the Midi Fighter 3D, but no piece is shared: other case, no silicone band, no corner feet, hollows instead of domes on the ends. The USB socket is the same standard part.",
    new_shapes=[
        "lamp_disc: clear disc over a black print with clear dots; it needs real refraction so that the dots show again in its edge.",
        "knob: skirt, shoulder and a tapered body with 18 round grooves.",
        "side_key: a hollow in the wall instead of a key.",
        "bottom_plate: a round bowl in the underside with a label on its floor.",
        "foot: long foot with two round ends of different size.",
    ],
)
P.play = [
    "Turn a knob: the white dots of its ring light up one after the other and show the value.",
    "Press a knob: switch; the long bar at 6 o'clock changes its colour.",
    "Side buttons: change between four banks of 16 knobs, or whatever the maker's setup program gives them.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
