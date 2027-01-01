"""Portablism Gear SC1000MK3 packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder /home/user/raw/portablism-gear-sc1000mk3/ (see fetch.py of the kit).

Directions: the unit stands upright on the desk plan, sockets in the REAR wall, fader and display toward the player.
x = 0 at the left edge, y = 0 at the outside of the clear rear plate, z = 0 at the underside, all in mm.
There is no drawing and no straight-on picture. All places come from six maker photos (black and transparent pre-series units) whose cameras
were adjusted together; the only given number in that adjustment is the published width of 131. Published depth (198) and height (35) came
out as independent checks. Older versions (SC1000, SC1000MK2) are named only where a piece looks the same; no number of theirs is used as the MK3's.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "portablism-gear-sc1000mk3"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
P.source(
    "B1",
    "photo/portablismgear_black_1.png",
    title="Maker's shop: real photo, matt black MK3 over the front right corner, 1500 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "B2",
    "photo/portablismgear_black_2.png",
    title="Maker's shop: real photo, matt black MK3, rear panel from above behind, 1500 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "B3",
    "photo/portablismgear_black_3.png",
    title="Maker's shop: real photo, matt black MK3 nearly from above, display lit, 1500 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "T1",
    "photo/portablismgear_transparent_1.png",
    title="Maker's shop: real photo, transparent MK3 over the front corner, 1500 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "T2",
    "photo/portablismgear_transparent_2.png",
    title="Maker's shop: real photo, transparent MK3, rear panel from above behind, 1500 px",
    tag="photo",
    tol=0.8,
)
P.source(
    "T3",
    "photo/portablismgear_trans_3.png",
    title="Maker's shop: real photo, transparent MK3 from high in front, 1500 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "PAGE",
    url="https://www.portablismgear.com/products/sc1000mk3",
    title="Maker's product page: size, functions, sockets, colours",
    kind="page",
)
P.source(
    "CAPGOLD",
    "portablismgear_gold_chroma_cap_1_1_e1841aea-8b32-462e-b565-e603521708dc.jpg",
    title="Maker's shop: gold chrome fader cap on its own",
)
P.source("CAPMK2", "portablismgear_chrome_caps_2_1.jpg", title="Maker's shop: Chrome Fader Cap MK2 with inlaid line")
P.source("INNO", "portablismgear_innofader_sc1000.jpg", title="Maker's shop: mini Innofader for SC1000 and SC500")
P.source("INNOU", "cloudfront_5550400660.jpg", title="Fader maker's shop: mini Innofader Ultra Lite on its own")
P.source(
    "OLEDSIZE",
    "drawing/waveshare_1.5inch-OLED-Module-details-size.jpg",
    title="Waveshare: dimension drawing of the 1.5inch OLED Module",
    tag="drw",
    tol=0.2,
)
P.source("OLEDPIC", "waveshare_1.5inch-oled-module-1_4.jpg", title="Waveshare: 1.5inch OLED Module, front")
P.source("OLEDPIC2", "waveshare_1.5inch-oled-module-2_4.jpg", title="Waveshare: 1.5inch OLED Module, other side")
P.source(
    "OLEDPAGE",
    url="https://www.waveshare.com/1.5inch-oled-module.htm",
    title="Waveshare: page of the 1.5inch OLED Module",
    kind="page",
)
P.source(
    "BEARING", "portablismgear_bearing_kit.jpg", title="Maker's shop: jog bearing kit of the OLDER SC1000 / MK2 (not the MK3)"
)
P.source("MK2TOP", "portablismgear_sc1000_m2_se_neon_4.jpg", title="Maker's shop: OLDER SC1000MK2 SE from above (not the MK3)")

ALL = "B1+B2+B3+T1+T2+T3"
TOPS = "B1+B2+B3+T1+T3"
DZ = 3.7  # the adjustment had the top face at 30.0 and found the underside at 3.7

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W = pub(131.0, "PAGE", "stated 198 x 131 x 35 mm; the scale of all photo numbers", 0.5)
D = photo(
    198.0, ALL, "outside of the rear plate to the front edge; came out as 198.01 with only the width given; stated 198", 0.2
)
H = photo(26.3, "B1+B2+T1+T3", "top face over the lowest edge of the bottom plate", 0.5)
hw, hd = float(W) / 2, float(D) / 2
Hf = float(H)
RY = 1.98  # inside of the rear plate
T_TOP = photo(2.8, "B1+T1+T3", "edge of the top plate: 2.5 on the clear unit, 3.3 on the black one; 3 mm sheet is likely", 0.5)
T_BOT = photo(2.2, "B1+B2+T1", "joint above the underside", 0.6)
T_REAR = photo(1.98, "B1+B2+B3+T1", "edge of the clear rear plate seen from above", 0.2)
R_FRONT = photo(12.1, TOPS, "both front corners", 0.2)

P.identity = dict(
    brand="Portablism Gear",
    model="SC1000MK3",
    maker="ScratchLife GmbH / PortablismGear, Hannover, Germany",
    category="standalone scratch instrument (other)",
    decks=1,
    mixer_channels=0,
    year_released=pub(2027, "PAGE", "pre-order; shipping stated for the end of January 2027"),
    status="announced",
    colours=["matt black (measured here)", "transparent: same shapes, clear plates over a white translucent printed shell"],
)
P.body(
    W,
    D,
    H,
    0,
    corner_r=R_FRONT,
    published=dict(
        width_mm=pub(131, "PAGE"),
        depth_mm=pub(198, "PAGE"),
        height_mm=pub(35, "PAGE", "agrees with the top of the jog bolt, not with the fader cap"),
        weight_kg=None,
    ),
    measured=dict(
        height_to_jog_bolt=photo(34.7, "B1+B2+B3+T1+T3", "top of the bolt above the underside", 0.5),
        height_to_fader_cap=photo(43.3, "T1+T3+B1+B3", "top of the fader cap above the underside", 1.0),
    ),
    feet=dict(
        count=None,
        note="no foot can be seen; a dark line of about 1 mm under the front edge on B1 is a shadow or very low feet; the underside is not shown",
    ),
    engine=dict(
        body_color="#1c1c1e",
        face_color="#1c1c1e",
        top_color="#1b1a1b",
        legend_color="#eceef2",
        top_roughness=0.55,
        body_roughness=0.7,
        top_metalness=0.0,
        edge_round_mm=0.2,
    ),
)
P.materials = [
    dict(
        part="top and bottom plate",
        material="acrylic sheet (est), cut",
        finish="matt black; clear and polished on the transparent unit",
        color="#1b1a1b",
        src="B1",
    ),
    dict(
        part="shell",
        material="3D printed plastic (est PLA)",
        finish="matt, fine level layer lines on the walls",
        color="#1c1c1e",
        src="B1",
    ),
    dict(
        part="rear plate",
        material="clear acrylic (est)",
        finish="polished, white print on its inner face",
        color="#e9eef0",
        src="B2",
    ),
    dict(part="jog disc", material="plastic or anodised metal, not stated", finish="gloss, plain", color="#0f0f10", src="B3"),
    dict(part="fader cap", material="plastic with gold chrome (est)", finish="mirror gold", color="#c98a2e", src="CAPGOLD"),
]
P.specs = dict(
    power="USB-C, 5 V / 2 A; no battery",
    display='1.5" OLED with live waveform, 1.5 s window',
    jog="touch sensitive, magnetic 14-bit sensor, 16,384 positions per turn",
    fader="mini innoFADER ULTRA LITE",
    audio="WAV, MP3, AIFF; 48 kHz 16 bit; pitch +-100 %",
    weight_kg=None,
    in_the_box="unit and USB stick",
)
P.io = [
    dict(panel="rear", what="USB-C, power", count=1),
    dict(panel="rear", what="3.5 mm stereo jack, line / headphones", count=1),
    dict(panel="rear", what="USB-A for a stick or a hub", count=1),
]
P.check("depth over the rear plate, with only the width given", 198.01, 198, "PAGE", 0.5)
P.check("underside to the top of the jog bolt", 34.7, 35, "PAGE", 1.5)
P.check(
    "display screws, pitch across (39.6 was read off the pixels of the board drawing, it is not printed there)",
    39.95,
    39.6,
    "OLEDSIZE",
    1.5,
)
P.check("display screws, pitch front to back (31.9 read off the board drawing in the same way)", 32.4, 31.9, "OLEDSIZE", 2.0)

# ---- 3. pieces -------------------------------------------------------------------------------------------------------------------
rd = lambda v: round(v, 3)
arc = lambda cx, cy, r, a0, a1, n=10: [
    [rd(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n))), rd(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]
    for i in range(n + 1)
]
circle = lambda x, y, r, n=48: [
    [rd(x + r * math.cos(2 * math.pi * i / n)), rd(y + r * math.sin(2 * math.pi * i / n))] for i in range(n)
]
hexagon = lambda af: [
    [rd(af / math.sqrt(3) * math.cos(math.radians(60 * i))), rd(af / math.sqrt(3) * math.sin(math.radians(60 * i)))]
    for i in range(6)
]


def rounded_rect(w, d, r, n=8, x=0.0, y=0.0):
    w, d, r = float(w) / 2, float(d) / 2, float(r)
    q = (
        arc(w - r, d - r, r, 0, 90, n)
        + arc(r - w, d - r, r, 90, 180, n)
        + arc(r - w, r - d, r, 180, 270, n)
        + arc(w - r, r - d, r, 270, 360, n)
    )
    return [[rd(a + x), rd(b + y)] for a, b in q]


# plates and shell all share one outline: square at the rear plate, R 12.1 at the front
PD = float(D) - RY
CY = RY + PD / 2  # its middle in unit y
RF = float(R_FRONT)
OUT = [[-hw, -PD / 2], [hw, -PD / 2]] + arc(hw - RF, PD / 2 - RF, RF, 0, 90, 14) + arc(RF - hw, PD / 2 - RF, RF, 90, 180, 14)
at_y = lambda y: rd(y - CY)
at_x = lambda x: rd(x - hw)

WALL = photo(9.0, "T3+T1", "side wall of the printed shell, seen through the clear plate", 0.8)
FWALL = photo(12.0, "T3+T1", "front wall of the printed shell, seen through the clear plate", 1.2)
SH_H = round(Hf - float(T_TOP) - float(T_BOT), 2)
FB_X = [photo(17.4, "T1+T3+B1+B3", "middle of the cap, left", 0.5), photo(113.7, "T1+T3+B1", "middle of the cap, right", 0.5)]
FB_Z = photo(12.6, "T1+T3+B1", "middle of the cap above the underside", 1.0)
i0, i1, iy = float(WALL) - hw, hw - float(WALL), PD / 2 - float(FWALL)
SHELL = [[-hw, -PD / 2], [i0, -PD / 2], [i0, iy], [i1, iy], [i1, -PD / 2], [hw, -PD / 2]] + OUT[2:]
P.part(
    "shell",
    "Printed shell: two side walls and the front wall in one piece",
    "chassis",
    dict(w=W, d=photo(196.0, ALL, "behind the rear plate", 0.3), h=photo(SH_H, "B1+T1+T3", "between the two plates", 0.8)),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=R_FRONT,
        side_wall=WALL,
        front_wall=FWALL,
        front_opening_w=photo(13.2, "T3+T1+B1", "openings of the two front buttons", 0.8),
        front_opening_h=photo(13.5, "T3+T1+B1", "openings of the two front buttons", 1.0),
        layer_height=est(0.2, "usual layer of a printer; the lines show on the black unit but can not be counted", 0.1),
    ),
    profile=dict(
        kind="U-shaped wall, open to the rear, with two square openings in the front",
        base="its lower face, on the bottom plate, 2.2 above the underside",
        c="photo",
        src="T3",
        tol=0.8,
        solids=[dict(xy=SHELL, h=SH_H)]
        + [
            dict(
                box=[13.2, 30, 13.5],
                r=0.4,
                at=[at_x(float(x)), rd(PD / 2), rd(float(FB_Z) + 0.95 - 6.75 - float(T_BOT))],
                cut=True,
            )
            for x in FB_X
        ],
    ),
    material="3D printed plastic (est PLA, as the maker's printed shell of the older MK2)",
    colour="#1c1c1e",
    finish="matt; the walls show fine level printing lines. Transparent unit: white, translucent, frosted",
    detail=[
        "Level layer lines run round the walls; the top of the walls shows the zigzag of the print through the clear plate of the transparent unit.",
        "Open toward the rear: the clear rear plate closes it.",
        "Inside of the front wall: a shallow recess for the fader, about x 30 to 101 (transparent unit).",
        "Two square openings in the front wall for the start/stop buttons.",
    ],
    mount="clamped between top and bottom plate by six screws",
    refs=[("B1", "front and right wall"), ("T3", "walls seen through the clear plate"), ("T1", "front wall and openings")],
    build=[
        "Pull the U outline up between the plates.",
        "Round both front corners with 12.1.",
        "Cut the two front openings.",
        "Give the walls a very fine level relief of layer lines.",
    ],
    unknown=["exact wall thickness", "screw bosses inside", "vents"],
)

SLOT = dict(
    x0=photo(37.7, TOPS, "left end", 0.3),
    x1=photo(93.5, TOPS, "right end", 0.3),
    y=photo(183.5, TOPS, "middle", 0.25),
    w=photo(4.0, TOPS, "width", 0.3),
)
P.part(
    "top_plate",
    "Top plate",
    "plate",
    dict(w=W, d=photo(196.0, ALL, "behind the rear plate", 0.3), h=T_TOP),
    look=dict(type="plate"),
    dims=dict(
        corner_r=R_FRONT,
        slot_length=photo(55.8, TOPS, "fader slot", 0.4),
        slot_w=SLOT["w"],
        cue_opening_w=photo(13.2, "B3+T3+T1", "openings of the cue buttons", 0.3),
        cue_opening_d=photo(13.7, "B3+T3+T1", "openings of the cue buttons", 0.3),
        window_w=photo(27.9, "B3+B1", "square window for the display, black unit", 0.4),
        window_d=photo(27.6, "B3+B1", "square window for the display, black unit", 0.4),
    ),
    profile=dict(
        kind="flat plate",
        base="its lower face",
        c="photo",
        src="B3",
        tol=0.3,
        xy=OUT,
        holes=[
            rounded_rect(55.8, 4.0, 0.8, 6, at_x((37.7 + 93.5) / 2), at_y(183.5)),
            rounded_rect(27.9, 27.6, 0.4, 3, at_x(65.6), at_y(141.4)),
        ]
        + [
            rounded_rect(13.2, 13.7, 0.4, 3, at_x(x), at_y(y))
            for x, y in ((16.85, 121.45), (17.2, 10.1), (113.9, 10.2), (114.3, 121.55))
        ],
        h=float(T_TOP),
    ),
    material="acrylic sheet (est)",
    colour="#1b1a1b",
    finish="matt black, white print; transparent unit: clear and polished, white print on its lower face",
    detail=[
        "The openings of the cue buttons have small teeth at two sides (snap-in marks of the switch), about 0.5 deep.",
        "White dust and hair-fine scratches show on the maker's photos; the edge is a little lighter than the face.",
        "Rear edge square and straight, it butts against the clear rear plate.",
    ],
    mount="six black button-head screws",
    refs=[("B3", "plan, openings and print"), ("B1", "edge and finish"), ("T1", "clear plate of the transparent unit")],
    build=[
        "Plate 131 x 196 with R 12.1 at the two front corners, square at the rear.",
        "Cut slot, display window and four square openings.",
        "White print on top.",
    ],
    unknown=["exact thickness (2.5 to 3.3 read)", "material"],
)
P.part(
    "bottom_plate",
    "Bottom plate",
    "plate",
    dict(w=W, d=photo(196.0, "B1+T1+T3", "same outline as the top plate", 0.6), h=T_BOT),
    look=dict(type="plate"),
    dims=dict(corner_r=R_FRONT),
    profile=dict(kind="flat plate", base="its lower face", c="photo", src="B1", tol=0.6, xy=OUT, h=float(T_BOT)),
    material="acrylic sheet (est)",
    colour="#171718",
    finish="matt black; clear on the transparent unit",
    detail=["Only its edge can be seen: a dark joint runs round the unit about 2.2 mm above the desk."],
    mount="screwed from below (not shown)",
    refs=[
        ("B1", "joint line on the front and right wall"),
        ("T1", "clear edge of the transparent unit"),
        ("T3", "seen through the unit"),
    ],
    build=["Same outline as the top plate."],
    unknown=["underside: feet, screws, label, vents (no photo)"],
)

# rear plate: seen from the rear, own x runs to the right = unit x runs to the left; own y down
RW = photo(130.9, "B2+B3+B1", "clear rear plate, edge to edge", 0.3)
RX = 65.92  # its middle in unit x
rp = lambda x, z: [rd(RX - x), rd(Hf / 2 - z)]


def slot_hole(x, z, w, h):
    r = min(w, h) / 2
    return rounded_rect(w, h, r - 0.001, 12, *rp(x, z))


PWR_X, PWR_Z = photo(94.7, "B2+T2", "middle of the power button", 0.3), photo(
    13.8, "B2", "middle of the power button above the underside", 0.6
)
JK_X, JK_Z = photo(81.4, "B2+T2", "middle of the jack", 0.3), photo(10.6, "B2", "middle of the jack above the underside", 0.6)
VB_X, VS_X, V_Z = (
    photo(45.0, "B2+T2", "middle of BEAT VOL", 0.3),
    photo(30.3, "B2+T2", "middle of SAMPLE VOL", 0.3),
    photo(16.9, "B2", "middle of the volume knobs above the underside", 0.6),
)
SB_X, SS_X, SW_Z = (
    photo(57.2, "B2+T2", "middle of BEAT SW", 0.4),
    photo(19.3, "B2+T2", "middle of SAMPLE SW", 0.4),
    photo(13.2, "B2", "middle between the two keys above the underside", 0.7),
)
UC_X, UC_Z = photo(109.8, "B2+T2", "middle of the opening", 0.3), photo(
    9.1, "B2", "middle of the opening above the underside", 0.6
)
UA_X, UA_Z = photo(69.5, "B2+T2", "middle of the opening", 0.3), photo(
    14.4, "B2", "middle of the opening above the underside", 0.7
)
RS = [
    (photo(124.4, "B2+T2", "rear screw", 0.4), photo(19.7, "B2", "upper rear screw above the underside", 0.7)),
    (photo(124.4, "B2+T2", "rear screw", 0.4), photo(6.4, "B2", "lower rear screw above the underside", 0.7)),
    (photo(6.5, "B2+T2", "rear screw", 0.4), photo(19.6, "B2", "upper rear screw above the underside", 0.7)),
    (photo(6.4, "B2+T2", "rear screw", 0.4), photo(6.2, "B2", "lower rear screw, empty hole on the black unit", 0.6)),
]
f = float
HOLES = [
    circle(*rp(f(PWR_X), f(PWR_Z)), 5.4),
    circle(*rp(f(JK_X), f(JK_Z)), 3.7),
    circle(*rp(f(VB_X), f(V_Z)), 3.9),
    circle(*rp(f(VS_X), f(V_Z)), 3.9),
    slot_hole(f(UC_X), f(UC_Z), 12.5, 6.4),
    slot_hole(f(SB_X), f(SW_Z), 4.0, 10.4),
    slot_hole(f(SS_X), f(SW_Z), 4.0, 10.4),
    rounded_rect(9.1, 16.7, 1.0, 6, *rp(f(UA_X), f(UA_Z))),
] + [circle(*rp(f(x), f(z)), 1.75, 24) for x, z in RS]
P.part(
    "rear_plate",
    "Clear rear plate",
    "plate",
    dict(w=RW, d=photo(Hf, "B2+B1", "from the underside to the top face", 0.5), h=T_REAR),
    look=dict(type="plate"),
    dims=dict(
        power_button_hole_dia=photo(10.8, "B2", "bright ring round the power button", 0.4),
        jack_hole_dia=photo(7.4, "B2", "bright ring round the jack", 0.4),
        volume_hole_dia=photo(7.8, "B2", "bright rings round the volume knobs", 0.4),
        usb_c_opening_w=photo(12.5, "B2+T2", "long hole with round ends", 0.4),
        usb_c_opening_h=photo(6.4, "B2", "long hole with round ends", 0.7),
        usb_a_opening_w=photo(9.1, "B2+T2", "upright opening", 0.4),
        usb_a_opening_h=photo(16.7, "B2", "upright opening; its lower end is behind the stick", 0.9),
        switch_hole_w=photo(4.0, "B2+T2", "upright long holes round the switch keys", 0.5),
        switch_hole_h=photo(10.4, "B2", "upright long holes round the switch keys", 1.0),
        screw_hole_dia=photo(3.5, "B2", "empty hole, lower left on the black unit", 0.3),
        refraction_index=est(1.49, "usual value of acrylic; the double view of the letters on B2 fits it", 0.02),
    ),
    profile=dict(
        kind="flat clear plate with its holes, as seen from the rear",
        base="its inner face, 2.0 behind the outside",
        c="photo",
        src="B2",
        tol=0.6,
        solids=[dict(xy=rounded_rect(130.9, Hf, 0.1, 1), holes=HOLES, h=f(T_REAR), alpha=0.22, colour="#e9eef0")],
    ),
    material="clear acrylic (est)",
    colour="#e9eef0",
    finish="polished and clear, edges bright; the hole walls shine as white rings",
    detail=[
        "Clear on BOTH versions. Everything behind it can be seen, and pieces show a second time in its upper edge.",
        "The white print lies on its INNER face: B2 and T2 show the upper words a second time through the upper edge of the plate, which only that face allows.",
        "It covers the whole rear: shell, both plates and the inside end behind it.",
    ],
    mount="four black Phillips screws into the ends of the side walls",
    refs=[("B2", "black unit"), ("T2", "transparent unit"), ("B3", "its edge from above")],
    build=[
        "Clear plate 130.9 x 26.3 x 2.0 as real glass with n = 1.49, not as plain see-through: refraction moves all that lies behind it by up to 1.6 mm on the photos.",
        "Cut the holes; keep their walls polished.",
        "White print on the inner face.",
    ],
    unknown=["word under the jack, hidden by the bush"],
)
P.part(
    "rear_backing",
    "Grey fine-grained layer behind the clear rear plate",
    "plate",
    dict(
        w=photo(104.0, "B2+T2", "grey field between the side walls", 1.5),
        d=photo(21.0, "B2+T2", "from the bottom plate to the top plate", 1.5),
        h=est(0.5, "only its face is seen; it may be a film, paper or a sheet", 0.4),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="thin sheet with the same openings",
        base="its inner face",
        c="photo",
        src="B2",
        tol=1.0,
        xy=rounded_rect(104.0, 21.0, 0.2, 1),
        holes=[[[rd(a - (66.4 - RX) * -1), b] for a, b in h] for h in HOLES[:4] + HOLES[4:5]]
        + [rounded_rect(9.1, 15.0, 0.6, 4, rd(66.4 - f(UA_X)), rd(12.7 - f(UA_Z) - 0.4))]
        + [rounded_rect(7.0, 10.0, 0.2, 2, rd(66.4 - x), rd(12.7 - 12.9)) for x in (57.3, 19.3)],
        h=0.5,
    ),
    material="unknown",
    colour="#8a9198",
    finish="reads grey with a fine leather-like grain on both versions; on B2 the ends of the BLACK side walls beside it read just as grey, so it is probably black printed plastic with light on the clear plate in front",
    detail=[
        "Seen through the clear plate on both units. The light edge of the main board crosses in front of it as a beige line, 7.5 above the underside.",
        "Under each pair of keys a white field of 7 x 10 with tiny dark marks shows instead.",
    ],
    mount="behind the clear plate",
    refs=[("B2", "black unit"), ("T2", "transparent unit")],
    build=["Thin grey sheet just behind the clear plate, with the openings of the sockets."],
    unknown=["what it is: film, printed part or the frosted inner face of the plate itself"],
)

# screws -----------------------------------------------------------------------------------------------------------------------------


def button_head(dia, h, sock):
    # dome from the rim to a flat of 0.55 of the diameter
    k = [[dia / 2, 0], [dia / 2, 0.25], [dia * 0.475, h * 0.45], [dia * 0.42, h * 0.75], [dia * 0.345, h * 0.94], [dia * 0.28, h]]
    return [
        dict(rz=[[0, 0]] + [[rd(a), rd(b)] for a, b in k] + [[0, h]]),
        dict(xy=hexagon(sock), h=3, at=[0, 0, rd(h - 1.1)], cut=True),
    ]


P.part(
    "cover_screw",
    "Black button-head screw with hexagon socket (top plate)",
    "screw",
    dict(dia=photo(5.65, "B3+T3+T1", "head", 0.2), h=photo(1.7, TOPS, "head above the plate", 0.25)),
    look=dict(type="screw"),
    dims=dict(
        socket_af=est(2.0, "usual hexagon of an M3 button head of this size; it reads 1.9 to 2.3 on the photos", 0.3),
        thread="M3 (est, from the head)",
    ),
    profile=dict(
        kind="button head", base="top face of the plate", c="photo", src="T1", tol=0.25, solids=button_head(5.65, 1.7, 2.0)
    ),
    material="black steel",
    colour="#242426",
    finish="black, satin gloss",
    mount="through the top plate into the shell",
    refs=[("T1", "heads on the clear plate"), ("B3", "places"), ("B1", "heads on the black plate")],
    build=["Turn the head.", "Cut a 2 mm hexagon 1.1 deep."],
    unknown=["length", "what it is screwed into"],
)
P.part(
    "display_screw",
    "Gold button-head screw (display cover)",
    "screw",
    dict(dia=photo(5.73, "B3+T3+T1", "head", 0.15), h=photo(2.0, TOPS, "head above the cover", 0.3)),
    look=dict(type="screw"),
    dims=dict(socket_af=est(2.0, "usual hexagon of an M3 button head of this size", 0.3), thread="M3 (est, from the head)"),
    profile=dict(
        kind="button head",
        base="upper face of the display cover",
        c="photo",
        src="T3",
        tol=0.3,
        solids=button_head(5.73, 2.0, 2.0),
    ),
    material="steel or brass, gold coloured",
    colour="#c9962f",
    finish="shiny gold",
    mount="through the clear cover and the top plate into the display board",
    refs=[("T3", "four gold heads"), ("B1", "on the black unit"), ("T1", "with the hexagon pillars under them")],
    build=["Same head as cover_screw, 0.3 higher, gold."],
    unknown=["length"],
)
P.part(
    "fader_screw",
    "Countersunk Phillips screw (fader)",
    "screw",
    dict(dia=photo(5.5, "B1+B3+T3", "head", 0.3), h=photo(0.3, "B1+B3+T1+T3", "head above the plate", 0.25)),
    look=dict(type="screw"),
    dims=dict(
        countersink_dia=photo(6.2, "B1+T3+T1", "rim of the countersink in the plate", 0.4),
        cross_w=est(2.8, "cross of a PH1 screw of this size", 0.5),
    ),
    profile=dict(
        kind="flat head with a cross",
        base="top face of the plate",
        c="photo",
        src="B1",
        tol=0.3,
        solids=[
            dict(rz=[[0, -1.5], [1.3, -1.5], [2.75, -0.1], [2.75, 0.1], [2.5, 0.3], [0, 0.3]]),
            dict(box=[2.8, 0.6, 2], at=[0, 0, -0.9], cut=True),
            dict(box=[0.6, 2.8, 2], at=[0, 0, -0.9], cut=True),
        ],
    ),
    material="black steel",
    colour="#3a3839",
    finish="black, worn to grey",
    mount="holds the fader from above",
    refs=[("B1", "both screws beside the slot"), ("T3", "on the clear plate"), ("T1", "countersink in the clear plate")],
    build=["Countersunk head level with the plate, cross slot."],
    unknown=["length"],
)
P.part(
    "rear_screw",
    "Pan-head Phillips screw (rear plate)",
    "screw",
    dict(dia=photo(5.6, "B2+T2", "head", 0.3), h=photo(2.0, "B2", "head in front of the plate", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross_w=est(2.6, "cross of a PH1 screw of this size", 0.5)),
    profile=dict(
        kind="pan head with a cross",
        base="outside of the rear plate",
        c="photo",
        src="B2",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [2.8, 0], [2.8, 0.7], [2.55, 1.3], [1.9, 1.75], [1.0, 1.96], [0, 2.0]]),
            dict(box=[2.6, 0.6, 2], at=[0, 0, 0.9], cut=True),
            dict(box=[0.6, 2.6, 2], at=[0, 0, 0.9], cut=True),
        ],
    ),
    material="black steel",
    colour="#2b2a2c",
    finish="black, shiny, mirrored in the clear plate",
    mount="through the clear plate into the ends of the side walls",
    refs=[("B2", "three screws, one empty hole"), ("T2", "all four screws")],
    build=["Pan head 5.6 x 2.0 with a cross."],
    unknown=["thread and length"],
)

# jog --------------------------------------------------------------------------------------------------------------------------------
J_X, J_Y = photo(65.39, TOPS, "middle of the disc", 0.1), photo(66.62, TOPS, "middle of the disc", 0.15)
J_TOP = 7.2
J_T = photo(0.9, TOPS, "bright edge of the disc; 0.6 in the fit of its two rims, about 1 by eye", 0.5)
P.part(
    "jog_disc",
    "Jog disc",
    "jog",
    dict(dia=photo(120.5, TOPS, "rim fitted in five photos", 0.2), h=photo(J_TOP, TOPS, "upper face over the top plate", 0.3)),
    look=dict(type="jog_plate"),
    dims=dict(
        thickness=J_T,
        gap_under_it=photo(6.3, TOPS, "from the top plate to its lower face", 0.6),
        post_dia=est(
            16.0, "bearing post under the disc: never seen; a bearing kit with a post is sold for the older versions", 6
        ),
    ),
    profile=dict(
        kind="flat disc on a post",
        base="top face of the plate; the post up to 6.3 is an estimate",
        c="photo",
        src="B3",
        tol=0.3,
        rz=[[0, 0], [8.0, 0], [8.0, 6.3], [60.05, 6.3], [60.25, 6.45], [60.25, 7.05], [60.1, 7.2], [0, 7.2]],
    ),
    material="black plastic or anodised aluminium, not stated",
    colour="#0f0f10",
    finish="high gloss, plain: no print, no mark, no dimples; shows dust and soft reflections; the rim is a thin bright line",
    detail=[
        "It hides the rear edge of the display cover and part of the words CUE 2 and CUE 3.",
        "It is smaller than the unit is wide: 5.1 mm stay free at the left, 5.4 at the right.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, note="turns without end, touch sensitive"),
    mount="one bolt in the middle, on a bearing",
    refs=[
        ("B3", "from above"),
        ("B1", "height and bright rim"),
        ("T1", "on the transparent unit"),
        ("BEARING", "bearing kit of the older versions"),
    ],
    build=["Flat disc 120.5 wide, its upper face 7.2 over the plate.", "Tiny bevel at the rim for the bright line."],
    unknown=["exact thickness", "material", "bearing and post under it (no photo)", "how the touch is read"],
)
P.part(
    "jog_bolt",
    "Jog bolt with a wide flat head",
    "screw",
    dict(
        dia=photo(13.0, "B1+B3+T1+T3", "lower rim of the head", 0.3), h=photo(1.2, "B1+B2+B3+T1+T3", "head above the disc", 0.3)
    ),
    look=dict(type="screw"),
    dims=dict(
        top_dia=photo(11.3, "B3+T3", "flat top inside the bevel", 0.3),
        socket_af=photo(4.0, "B3+T3+T1", "hexagon socket", 0.3),
        socket_ring_dia=photo(5.1, "B3+T3", "sunk ring round the hexagon", 0.3),
    ),
    profile=dict(
        kind="low flat head with a bevel",
        base="upper face of the disc",
        c="photo",
        src="T3",
        tol=0.3,
        solids=[
            dict(rz=[[0, 0], [6.5, 0], [6.5, 0.45], [5.65, 1.2], [2.55, 1.2], [2.3, 0.9], [0, 0.9]]),
            dict(xy=hexagon(4.0), h=3, at=[0, 0, -0.6 + 0.65], cut=True),
        ],
    ),
    material="black steel",
    colour="#4a494b",
    finish="satin dark grey, fine turned look",
    mount="holds the disc on its bearing",
    refs=[("T3", "head from above"), ("B1", "head from the side"), ("B3", "head from above")],
    build=["Turn the low head, bevel 0.85 x 0.75.", "Hexagon 4.0 across flats."],
    unknown=["thread"],
)
# buttons ----------------------------------------------------------------------------------------------------------------------------
P.part(
    "cue_button",
    "Cue button: square cap",
    "button",
    dict(
        w=photo(9.75, "B3+T3+T1", "cap", 0.2),
        d=photo(9.75, "B3+T3+T1", "cap", 0.2),
        h=photo(4.4, "B1+B3+T1+T3", "top of the cap over the plate", 0.4),
    ),
    look=dict(type="button", style="unlit", cap_color="#303033"),
    dims=dict(
        cap_corner_r=photo(0.8, "B3+T3", "corner of the cap", 0.3),
        dish_dia=photo(7.7, "B3+T3+T1", "round hollow in the top", 0.4),
        dish_depth=est(0.35, "seen as a soft shade only", 0.25),
        skirt_w=photo(12.35, "B3+B2+B1", "black frame round the cap", 0.4),
        skirt_h=photo(1.5, "B1+T1", "frame over the plate", 0.6),
        opening_w=photo(13.2, "B3+T3+T1", "opening in the plate", 0.3),
        opening_d=photo(13.7, "B3+T3+T1", "opening in the plate", 0.3),
    ),
    profile=dict(
        kind="square cap with a round hollow on a square frame",
        base="top face of the plate",
        c="photo",
        src="B3",
        tol=0.4,
        solids=[
            dict(inset=[[0, -2.6], [0, 1.2], [0.25, 1.5]], w=12.35, d=12.35, r=0.5),
            dict(inset=[[0, 1.4], [0, 4.1], [0.3, 4.4]], w=9.75, d=9.75, r=0.8),
            dict(rz=[[0, 4.05], [1.9, 4.1], [3.1, 4.25], [3.85, 4.4], [3.85, 5.2], [0, 5.2]], cut=True),
        ],
    ),
    material="black plastic (est ABS)",
    colour="#303033",
    finish="satin black, fine grain, soft light in the round hollow; no print, no lamp",
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "usual travel of a 12 mm tact switch", 0.2)),
    mount="pressed on a square tact switch that is snapped into the plate",
    refs=[
        ("B3", "from above"),
        ("B1", "from the side"),
        ("T1", "with the switch under the clear plate"),
        ("T2", "from the rear"),
    ],
    build=[
        "Frame 12.35 square, 1.5 over the plate.",
        "Cap 9.75 square to 4.4, edges rounded 0.3.",
        "Press a round hollow of 7.7 mm into the top.",
    ],
    unknown=["maker and type of the switch"],
)
P.part(
    "tact_switch",
    "Square tact switch under a cue or front button",
    "switch",
    dict(
        w=est(12.0, "a switch of the 12 mm kind fits the 13.2 x 13.7 opening and the 9.75 cap", 0.5),
        d=est(12.0, "see w", 0.5),
        h=est(4.0, "body under the cap", 1.0),
    ),
    look=dict(type="switch"),
    profile=dict(
        kind="box with a bright metal cover",
        base="its lower face",
        c="est",
        src=None,
        tol=1,
        solids=[
            dict(box=[12, 12, 3.6], r=0.3, colour="#19191a"),
            dict(box=[12.2, 12.2, 0.4], r=0.3, at=[0, 0, 3.6], colour="#c8c9cb", metal=True),
        ],
    ),
    material="black plastic, steel cover",
    colour="#c8c9cb",
    finish="bright metal frame, seen at the front edge of each cap on the transparent unit",
    mount="snapped or glued into the opening, wires soldered to it",
    refs=[
        ("T1", "metal frame and wires at CUE 1 and CUE 4"),
        ("T3", "metal frame under the caps"),
        ("T2", "CUE 2 and CUE 3 from the rear"),
    ],
    build=["Plain switch body under each cap."],
    unknown=["exact type and size"],
)
P.part(
    "front_button",
    "Start / stop button in the front wall",
    "button",
    dict(
        w=photo(9.75, "T3+T1+B1+B3", "cap, 9.6 to 10.1 read", 0.4),
        hgt=photo(9.75, "T1+B1", "same cap as the cue buttons", 0.6),
        protrude=photo(
            2.3, "T3+T1+B1+B3", "face of the cap in front of the wall: 2.0 on the clear unit, 2.6 on the black one", 0.6
        ),
    ),
    look=dict(type="button", style="unlit", cap_color="#303033"),
    dims=dict(
        opening_front_w=photo(13.2, "T3+T1", "opening in the wall", 0.8),
        opening_front_h=photo(13.5, "T1+B1", "opening in the wall", 1.0),
        dish_dia=photo(7.7, "B3+T3", "round hollow, as on the cue buttons", 0.5),
    ),
    profile=dict(
        kind="same cap as cue_button, set 2.1 deeper",
        base="outside of the front wall",
        c="photo",
        src="T1",
        tol=0.8,
        solids=[
            dict(inset=[[0, -5.0], [0, -0.9], [0.25, -0.6]], w=12.35, d=12.35, r=0.5),
            dict(inset=[[0, -0.7], [0, 2.0], [0.3, 2.3]], w=9.75, d=9.75, r=0.8),
            dict(rz=[[0, 1.95], [1.9, 2.0], [3.1, 2.15], [3.85, 2.3], [3.85, 3.1], [0, 3.1]], cut=True),
        ],
    ),
    material="black plastic (est ABS)",
    colour="#303033",
    finish="satin black, as the cue buttons",
    motion=dict(kind="press", axis="y", travel_mm=est(0.3, "usual travel of a 12 mm tact switch", 0.2)),
    mount="tact switch behind the front wall",
    refs=[
        ("T1", "both buttons in the front wall"),
        ("T3", "from above"),
        ("B1", "black unit"),
        ("PAGE", "separate start/stop for sample and beat"),
    ],
    build=["Use cue_button, 2.1 deeper, facing the player."],
    unknown=["which one is SAMPLE and which one BEAT (no word is printed)"],
)

# display ----------------------------------------------------------------------------------------------------------------------------
C_X, C_Y = photo(65.53, TOPS, "middle of the cover", 0.3), photo(144.75, TOPS, "middle of the cover", 0.4)
SCR_X, SCR_Y = [45.45, 85.33], [127.66, 160.03]
COVER_T = photo(1.5, "B1+T1+T3", "clear cover on the top plate", 0.3)
P.part(
    "display_cover",
    "Clear display cover",
    "lens",
    dict(w=photo(46.5, "B3+T3+T1", "edge to edge", 0.4), d=photo(40.3, "B3+T3+T1", "edge to edge", 0.5), h=COVER_T),
    look=dict(type="lens"),
    dims=dict(corner_r=photo(3.0, "B1+T3", "corners", 0.5)),
    profile=dict(
        kind="clear plate",
        base="top face of the plate",
        c="photo",
        src="B3",
        tol=0.4,
        solids=[dict(xy=rounded_rect(46.5, 40.3, 3.0), h=f(COVER_T), colour="#eef2f4", alpha=0.12)],
    ),
    material="clear acrylic (est)",
    colour="#eef2f4",
    finish="polished, bright edges, SC1000MK3 printed white near its front edge",
    mount="four gold screws",
    refs=[("B1", "cover on the black unit"), ("T3", "cover with its print"), ("B3", "from above")],
    build=["Clear plate 46.5 x 40.3 x 1.5, R 3.", "Four gold screws 39.9 x 32.4 apart."],
    unknown=["exact thickness"],
)
P.part(
    "oled_glass",
    "OLED display",
    "display",
    dict(
        w=drw(33.0, "OLEDSIZE", "glass 33.00 x 32.80", 0.2),
        d=drw(32.8, "OLEDSIZE", "glass", 0.2),
        h=est(1.4, "usual glass of a small OLED", 0.4),
    ),
    look=dict(type="display", style="oled", accent="#8fb4f5", screen=dict(w=26.86, d=26.86)),
    dims=dict(
        active_w=drw(26.86, "OLEDSIZE", "lit field, 128 pixels", 0.05),
        active_d=drw(26.86, "OLEDSIZE", "lit field, 128 pixels", 0.05),
        opening_w=photo(27.9, "B3+B1", "square window in the black top plate", 0.4),
        opening_d=photo(27.6, "B3+B1", "square window in the black top plate", 0.4),
        behind_top_face=est(3.2, "the glass lies right under the top plate", 1.0),
    ),
    profile=dict(
        kind="glass with the lit field",
        base="its lower face",
        c="drw",
        src="OLEDSIZE",
        tol=0.4,
        solids=[
            dict(box=[33.0, 32.8, 1.4], r=0.2, colour="#08080c"),
            dict(box=[26.86, 26.86, 0.02], at=[0, 0, 1.4], colour="#05060a"),
        ],
    ),
    material="glass",
    colour="#08080c",
    finish="gloss, black with a violet sheen when off",
    light=dict(
        colour="#8fb4f5",
        where="pixels",
        note="light blue on black, the upright line nearly white; 128 x 128 pixels of 0.185 mm; upper part text of the sample, middle the waveform with an upright line, lower part text of the beat",
    ),
    detail=[
        "Lit picture on B3, from the rear to the front. Sample: dark S on a light square, 0, -- BPM; next line P +0.0%, --:--. Then a filled waveform over the whole width with one thicker upright line just left of the middle. Beat: dark B on a light square, EAZYCUT, 89 BPM; next line P +0.0%, -2:06. All in one fixed-width pixel font.",
    ],
    mount="on the display board, behind a square window in the black plate",
    refs=[
        ("OLEDSIZE", "sizes"),
        ("B3", "lit in the black unit"),
        ("T3", "in the transparent unit"),
        ("OLEDPIC", "module on its own"),
    ],
    build=["Glass under the window; emission texture with the text and waveform in pixels of 0.185 mm."],
    unknown=["exact depth under the plate"],
)
P.part(
    "oled_board",
    "Display board: Waveshare 1.5inch OLED Module",
    "other",
    dict(w=drw(44.5, "OLEDSIZE", "board", 0.2), d=drw(37.0, "OLEDSIZE", "board", 0.2), h=est(1.6, "usual board thickness", 0.2)),
    look=dict(type="board"),
    dims=dict(
        corner_r=drw(2.5, "OLEDSIZE", "corners", 0.1),
        hole_pitch_w=drw(39.6, "OLEDSIZE", "read from the pixels of the drawing", 0.3),
        hole_pitch_d=drw(31.9, "OLEDSIZE", "read from the pixels of the drawing", 0.3),
        hole_dia=est(3.0, "for the M3 screws", 0.3),
    ),
    profile=dict(
        kind="blue circuit board",
        base="its lower face",
        c="drw",
        src="OLEDSIZE",
        tol=0.3,
        solids=[
            dict(
                xy=rounded_rect(44.5, 37.0, 2.5),
                holes=[circle(a * 19.8, b * 15.95, 1.5, 20) for a in (-1, 1) for b in (-1, 1)],
                h=1.6,
            ),
            *[dict(cyl=[1.6, 0.1], at=[-19.6, rd(-8.9 + 2.54 * i), 1.6], colour="#cfcfcf", metal=True) for i in range(8)],
        ],
    ),
    material="fibreglass board, blue",
    colour="#1f4f86",
    finish="blue solder mask, white words, a row of seven or eight solder points at the left",
    detail=[
        "White words along its right edge: 1.5inch OLED Module (reads from the front to the rear).",
        "Seen only on the transparent unit; the black plate hides it.",
        "The name on the board and the pitch of the screws show that it is this module.",
    ],
    mount="hexagon pillars under the top plate",
    refs=[
        ("T3", "in the transparent unit"),
        ("T1", "with its wires"),
        ("OLEDPIC", "module on its own"),
        ("OLEDPIC2", "other side"),
        ("OLEDSIZE", "sizes"),
    ],
    build=["Board 44.5 x 37.0 with R 2.5.", "Wires leave to the right: blue, green, white, orange, yellow, red, black."],
    unknown=["exact depth in the unit"],
)
P.part(
    "pillar",
    "Gold hexagon pillar at the display board",
    "other",
    dict(
        w=est(5.0, "usual hexagon of an M3 pillar; gold corners show under the cover on the transparent unit", 0.7),
        d=est(5.0, "see w", 0.7),
        h=est(8.0, "seen only as a gold shade under the board", 4),
    ),
    look=dict(type="standoff"),
    profile=dict(kind="hexagon", base="its lower end", c="est", src=None, tol=1, xy=hexagon(5.0), h=8.0),
    material="brass (est)",
    colour="#b98a35",
    finish="gold, bright",
    mount="under the display board",
    refs=[("T1", "front right pillar under the cover"), ("T3", "under the front right screw")],
    build=["Hexagon 5 mm across flats."],
    unknown=["length"],
)

# fader ------------------------------------------------------------------------------------------------------------------------------
CAP_B, CAP_T = 2.6, 17.0
P.part(
    "fader_cap",
    "Crossfader cap, gold chrome",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(11.9, "T1+T3+B1+B3", "foot of the cap along the slot", 0.4),
            d=photo(21.2, "T1+T3+B1+B3", "foot of the cap across the slot", 0.4),
            h=photo(CAP_T, "T1+T3+B1+B3", "top of the cap over the plate", 0.8),
            color="#c98a2e",
            line=True,
            line_color="#17120c",
        )
    ),
    look=dict(type="crossfader"),
    dims=dict(
        top_w=photo(8.9, "T1+T3+B3", "top face along the slot", 0.3),
        top_d=photo(20.6, "T1+T3+B3", "top face across the slot", 0.3),
        own_h=photo(14.4, "T1+T3", "foot to top", 1.0),
        gap_under_it=photo(CAP_B, "T1+T3+B1", "foot over the plate", 0.7),
        line_w=photo(1.45, "T3+B3+B1", "black inlaid line", 0.2),
        line_len=photo(18.2, "T3+B3+B1", "black inlaid line", 0.4),
        foot_notch=photo(1.5, "T3+B1", "small black notch in the middle of the foot, front and rear", 0.6),
    ),
    profile=dict(
        kind="cap with leaning sides",
        base="top face of the plate",
        c="photo",
        src="T3",
        tol=0.6,
        solids=[
            dict(
                pts=[
                    [-5.95, CAP_B],
                    [5.95, CAP_B],
                    [5.95, CAP_B + 0.8],
                    [4.65, CAP_T - 0.4],
                    [4.45, CAP_T],
                    [-4.45, CAP_T],
                    [-4.65, CAP_T - 0.4],
                    [-5.95, CAP_B + 0.8],
                ],
                d=30,
                within=dict(
                    w=30,
                    side=[
                        [-10.6, CAP_B],
                        [10.6, CAP_B],
                        [10.4, CAP_T - 0.4],
                        [10.3, CAP_T],
                        [-10.3, CAP_T],
                        [-10.4, CAP_T - 0.4],
                    ],
                ),
            ),
            dict(box=[1.45, 18.2, 0.12], r=0.7, at=[0, 0, CAP_T - 0.06], colour="#17120c"),
            dict(box=[1.5, 21.6, 1.3], at=[0, 0, CAP_B], colour="#0c0a08", within=dict(box=[1.5, 21.6, 1.3], at=[0, 0, CAP_B])),
            dict(box=[3.0, 1.2, CAP_B + 3], at=[0, 0, -1.5], colour="#9b9ca0", metal=True),
        ],
    ),
    material="plastic with gold chrome (est)",
    colour="#c98a2e",
    finish="mirror gold, throws a warm light on the black plate; black line let into the top",
    motion=dict(kind="slide", axis="x", travel_mm=photo(43.9, "B1+B3+T3", "slot length less the foot of the cap", 3)),
    mount="push fit on the flat metal lever of the fader",
    refs=[
        ("CAPMK2", "caps of this kind on their own"),
        ("CAPGOLD", "gold cap"),
        ("B1", "on the black unit"),
        ("T3", "on the transparent unit"),
        ("T1", "side view"),
    ],
    build=[
        "Body with leaning ends: 11.9 at the foot, 8.9 at the top.",
        "Long sides nearly upright: 21.2 to 20.6.",
        "Black line 1.45 x 18.2 let into the top.",
    ],
    unknown=["bore", "whether the sides are flat or slightly curved"],
)
P.part(
    "fader_body",
    "Crossfader: mini innoFADER ULTRA LITE",
    "other",
    dict(
        w=photo(72.0, "T3+T1", "black body under the clear plate", 1.2),
        d=photo(16.0, "T3+T1", "black body under the clear plate", 1.2),
        h=est(12.0, "its depth can not be seen; it has to fit in the 21 mm between the plates", 4),
    ),
    look=dict(type="fader_body"),
    profile=dict(
        kind="box with a slot",
        base="its lower face",
        c="photo",
        src="T3",
        tol=1.2,
        solids=[dict(box=[72, 16, 12], r=0.4), dict(box=[56, 2.4, 6], at=[0, -0.4, 9], cut=True)],
    ),
    material="black metal plate on a small board (est)",
    colour="#131314",
    finish="black gloss; the fader maker's name is printed on its front half (leave blank)",
    detail=[
        "Seen only on the transparent unit; on the black one only the slot shows it.",
        "A white line runs beside its slot under the clear plate: the polished wall of the slot in the plate.",
    ],
    mount="two countersunk screws from above, 65.3 apart",
    refs=[
        ("T3", "in the transparent unit"),
        ("T1", "in the transparent unit"),
        ("INNOU", "fader on its own"),
        ("INNO", "fader for the older versions"),
        ("PAGE", "names the type"),
    ],
    build=["Black box under the slot."],
    unknown=["depth", "board under it"],
)

# rear pieces ------------------------------------------------------------------------------------------------------------------------
P.part(
    "power_button",
    "Power button: round push knob",
    "button",
    dict(dia=photo(8.8, "B2+T2", "knob", 0.25), protrude=photo(4.2, "B2", "in front of the rear plate", 0.6)),
    look=dict(type="button", style="round", cap_color="#0e0e10"),
    dims=dict(
        hole_dia=photo(10.8, "B2", "hole in the clear plate", 0.4),
        length_seen=photo(8.0, "B2+T2", "it goes on behind the plate", 2.0),
    ),
    profile=dict(
        kind="revolve",
        base="outside of the rear plate",
        c="photo",
        src="B2",
        tol=0.6,
        rz=[[0, -5.0], [4.4, -5.0], [4.4, 4.05], [4.25, 4.2], [0, 4.2]],
    ),
    material="plastic",
    colour="#0e0e10",
    finish="side gloss black, end face satin and flat",
    motion=dict(kind="press", axis="y", travel_mm=est(2.0, "usual travel of a latching push switch", 1)),
    mount="on a push switch on the main board",
    refs=[("B2", "black unit"), ("T2", "transparent unit"), ("PAGE", "power input beside it")],
    build=["Plain round knob 8.8 wide, 4.2 in front of the plate."],
    unknown=["whether it is out or in when on (photos show one position)"],
)
P.part(
    "volume_knob",
    "Volume knob: narrow ribbed shaft knob",
    "knob",
    dict(
        dia=photo(5.9, "B2+T2", "ribbed body", 0.25),
        protrude=photo(5.5, "B2+B3", "in front of the rear plate: 5.2 on B2, 5.7 on B3", 0.4),
    ),
    look=dict(type="knob", style="pointer", cap_color="#1a1a1c", body_color="#0e0e10"),
    dims=dict(
        hole_dia=photo(7.8, "B2", "hole in the clear plate", 0.4),
        pointer_w=photo(0.6, "B2", "dark groove across half of the end face", 0.2),
        rib_count=est(18, "as many as the visible ones suggest; the far side is not seen", 3),
    ),
    profile=dict(
        kind="ribbed round shaft with a groove as pointer",
        base="outside of the rear plate",
        c="photo",
        src="B2",
        tol=0.6,
        solids=[
            dict(rz=[[0, -5.0], [2.75, -5.0], [2.75, 4.9], [2.6, 5.5], [0, 5.5]]),
            *[
                dict(
                    cyl=[0.62, 10.0],
                    at=[rd(2.66 * math.cos(math.radians(20 * i))), rd(2.66 * math.sin(math.radians(20 * i))), -5.0],
                )
                for i in range(18)
            ],
            dict(box=[0.6, 5.0, 1.0], at=[0, -0.6, 5.0], cut=True),
        ],
    ),
    material="black plastic",
    colour="#0e0e10",
    finish="ribs satin black, end face grey-black with a dark pointer groove",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual turn of a small potentiometer", 30)),
    mount="shaft of a small upright potentiometer on the main board (metal housings show on the transparent unit)",
    refs=[
        ("B2", "both knobs"),
        ("T2", "both knobs and the metal housings behind the plate"),
        ("PAGE", "separate volume for samples and beats"),
    ],
    build=["Round body with 18 fine ribs.", "Groove as pointer in the end face."],
    unknown=["maker of the potentiometer", "pointer angle at zero"],
)
P.part(
    "switch_field",
    "White body of the next / previous keys",
    "switch",
    dict(
        w=photo(7.0, "B2+T2", "white field behind the clear plate", 0.4),
        d=photo(10.0, "B2", "white field behind the clear plate", 0.8),
        h=est(3.0, "only its face is seen", 2),
    ),
    look=dict(type="switch"),
    profile=dict(
        kind="flat white box", base="its inner side", c="photo", src="B2", tol=0.8, solids=[dict(box=[7.0, 10.0, 3.0], r=0.2)]
    ),
    material="white plastic or white print on a small board, not sure",
    colour="#e8eaec",
    finish="matt white with tiny dark marks at the edges",
    mount="behind the rear plate",
    refs=[("B2", "both fields"), ("T2", "both fields")],
    build=["White field right behind the clear plate, two keys in its middle line."],
    unknown=["what the small marks are"],
)
P.part(
    "switch_key",
    "Next / previous key: thin round plunger",
    "button",
    dict(dia=photo(2.7, "B2+T2", "plunger", 0.25), protrude=photo(2.0, "B2", "in front of the rear plate", 0.7)),
    look=dict(type="button", style="round", cap_color="#1b1b1d"),
    profile=dict(
        kind="revolve",
        base="outside of the rear plate",
        c="photo",
        src="B2",
        tol=0.6,
        rz=[[0, -2.4], [1.35, -2.4], [1.35, 1.8], [1.15, 2.0], [0, 2.0]],
    ),
    material="black plastic",
    colour="#1b1b1d",
    finish="gloss side, satin end face",
    motion=dict(kind="press", axis="y", travel_mm=est(0.3, "usual travel of a small tact switch", 0.2)),
    mount="plunger of a small tact switch",
    refs=[
        ("B2", "both pairs"),
        ("T2", "both pairs"),
        ("PAGE", "keys for next and previous sample or beat, pitch mode and recording"),
    ],
    build=["Two plungers one above the other, 4.0 apart, in one upright long hole."],
    unknown=["which of the two is next and which is previous"],
)
P.part(
    "jack_35",
    "3.5 mm stereo jack",
    "socket",
    dict(dia=photo(5.0, "B2", "threaded metal bush", 0.4), protrude=photo(1.6, "B2", "bush in front of the plate", 0.6)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(
        bore_dia=est(3.6, "for the stated 3.5 mm plug, with a little play", 0.2),
        plate_hole_dia=photo(7.4, "B2", "hole in the clear plate", 0.4),
    ),
    profile=dict(
        kind="threaded bush",
        base="outside of the rear plate",
        c="photo",
        src="B2",
        tol=0.5,
        solids=[
            dict(
                rz=[[1.8, -5], [2.5, -5]]
                + [[2.5 - 0.16 * (i % 2), rd(-4.6 + 0.35 * i)] for i in range(17)]
                + [[2.35, 1.4], [2.15, 1.6], [1.8, 1.6], [1.8, -5]]
            ),
            dict(cyl=[3.6, 0.3], at=[0, 0, -5.2], colour="#060607"),
        ],
    ),
    material="nickel-plated metal",
    colour="#c7c9cc",
    finish="bright chrome with a fine thread",
    mount="on the main board, stands free in its hole",
    refs=[("B2", "black unit"), ("T2", "transparent unit"), ("PAGE", "3.5 mm stereo jack")],
    build=["Bush 5.0 wide with a fine thread, bore 3.6."],
    unknown=["maker of the jack"],
)
UAW, UAH = 5.72, 13.1
P.part(
    "usb_a",
    "USB type A socket, upright",
    "socket",
    dict(
        w=tp(UAW, "std:usb_a_receptacle", "standing on its side: opening 5.12 and the shell", 0.3),
        hgt=tp(UAH, "std:usb_a_receptacle", "opening 12.5 and the shell", 0.3),
        protrude=est(0.0, "its front lies about level with the clear plate", 1.0),
    ),
    look=dict(type="socket", style="usb_a"),
    dims=dict(
        plate_opening_w=photo(9.1, "B2+T2", "opening in the clear plate", 0.4),
        plate_opening_h=photo(16.7, "B2", "opening in the clear plate", 0.9),
        inner_w=tp(5.12, "std:usb_a_receptacle", "USB standard", 0.1),
        inner_h=tp(12.5, "std:usb_a_receptacle", "USB standard", 0.1),
    ),
    profile=dict(
        kind="metal box standing on its side",
        base="outside of the rear plate",
        c="3p",
        src="std:usb_a_receptacle",
        tol=0.4,
        solids=[
            dict(xy=rounded_rect(UAW, UAH, 0.4), holes=[rounded_rect(5.12, 12.5, 0.3)], h=13, at=[0, 0, -13], metal=True),
            dict(box=[5.12, 12.5, 0.4], at=[0, 0, -13], colour="#050506"),
            dict(box=[1.9, 11.1, 9.0], at=[-1.3, 0, -10], colour="#f2f2f2"),
        ],
    ),
    material="steel shell, plastic tongue",
    colour="#c4c5c8",
    finish="bright metal",
    detail=["On the maker's photos a black USB stick is plugged in; it is an extra and is not modelled."],
    standard="usb_a_receptacle",
    mount="upright on the main board",
    refs=[("B2", "with a stick in it"), ("T2", "with a stick in it, metal shell above"), ("PAGE", "USB-A for a stick or a hub")],
    build=["Standard socket turned on its side, long side upright, in an opening of 9.1 x 16.7."],
    unknown=["which way the tongue faces", "colour of the tongue"],
)
P.part(
    "usb_c",
    "USB type C power socket",
    "socket",
    dict(
        w=tp(8.94, "std:usb_c_receptacle", "shell of the standard part", 0.1),
        hgt=tp(3.16, "std:usb_c_receptacle", "shell of the standard part", 0.1),
        protrude=est(-3.0, "it lies behind the clear plate; only a shadow is seen in the opening", 1.5),
    ),
    look=dict(type="socket", style="usb_c"),
    dims=dict(
        plate_opening_w=photo(12.5, "B2+T2", "long hole in the clear plate", 0.4),
        plate_opening_h=photo(6.4, "B2", "long hole in the clear plate", 0.7),
        inner_w=tp(8.34, "std:usb_c_receptacle", "USB standard", 0.05),
        inner_h=tp(2.56, "std:usb_c_receptacle", "USB standard", 0.05),
        tongue_w=tp(6.7, "std:usb_c_receptacle", "USB standard", 0.05),
        tongue_h=tp(0.7, "std:usb_c_receptacle", "USB standard", 0.05),
    ),
    profile=dict(
        kind="flat metal ring with a tongue",
        base="outside of the rear plate",
        c="3p",
        src="std:usb_c_receptacle",
        tol=0.4,
        solids=[
            dict(xy=rounded_rect(8.94, 3.16, 1.57), holes=[rounded_rect(8.34, 2.56, 1.27)], h=7, at=[0, 0, -10], metal=True),
            dict(box=[8.3, 2.5, 0.3], r=1.2, at=[0, 0, -10], colour="#050506"),
            dict(box=[6.7, 0.7, 5], at=[0, 0, -9.5], colour="#151517"),
        ],
    ),
    material="steel shell",
    colour="#b9bbbe",
    finish="metal",
    standard="usb_c_receptacle",
    mount="on the main board",
    refs=[("B2", "opening over the word POWER"), ("T2", "opening and the shell above it"), ("PAGE", "USB-C 5 V / 2 A")],
    build=["Standard socket 3 mm behind the outside of the clear plate."],
    unknown=["exact depth"],
)
P.part(
    "main_board",
    "Main board",
    "other",
    dict(
        w=photo(105.5, "B2+T2", "its light edge behind the rear plate, x 13.5 to 119", 1.0),
        d=est(60.0, "its front end lies under the disc; the board is seen at the rear corners of the transparent unit", 25),
        h=photo(1.6, "B2", "light edge behind the rear plate", 0.4),
    ),
    look=dict(type="board"),
    profile=dict(
        kind="flat board",
        base="its lower face",
        c="photo",
        src="B2",
        tol=1,
        solids=[dict(box=[105.5, 60, 1.6]), dict(box=[105.5, 0.05, 1.6], at=[0, -30, 0], colour="#c9c2a4")],
    ),
    material="fibreglass board",
    colour="#14161a",
    finish="black solder mask, white part numbers, light beige edge",
    detail=[
        "Seen on the transparent unit at the rear: small parts with numbers such as R19, R37, R39, C118, metal housings of the two potentiometers.",
        "A second, red board shows under CUE 2.",
    ],
    mount="inside, level",
    refs=[("T2", "board between CUE 3 and the disc"), ("B2", "its edge as a beige line"), ("T3", "at the rear corners")],
    build=["Black board, its upper face 8.3 above the underside; needed for the transparent unit."],
    unknown=["depth, mounting, second board, all wiring"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------
P.place("bottom_plate", "bottom_plate", hw, CY, 0)
P.place("shell", "shell", hw, CY, T_BOT, parent="bottom_plate")
P.place("top_plate", "top_plate", hw, CY, rd(Hf - f(T_TOP)), parent="shell")
P.place("rear_plate", "rear_plate", RX, T_REAR, rd(Hf / 2), face="rear", parent="shell")
P.place("rear_backing", "rear_backing", 66.4, 2.6, 12.7, face="rear", parent="rear_plate")
P.place(
    "main_board",
    "main_board",
    photo(66.2, "B2+T2", "middle of its edge", 0.8),
    est(33.0, "its rear edge lies behind the rear plate, about y 3", 13),
    photo(6.7, "B2", "its lower face; the light edge reads 6.7 to 8.3", 0.6),
    parent="bottom_plate",
)
for n, x, y in (
    ("rear_left", 6.26, 10.91),
    ("rear_right", 124.75, 10.95),
    ("mid_left", 6.14, 98.66),
    ("mid_right", 125.15, 98.57),
    ("front_left", 6.23, 183.0),
    ("front_right", 125.18, 183.08),
):
    P.place(
        "cover_screw",
        f"cover_screw_{n}",
        photo(x, ALL, "socket of the screw", 0.15),
        photo(y, ALL, "socket of the screw", 0.25),
        H,
        face="top",
        parent="top_plate",
    )
for i, x in enumerate((32.95, 98.24), 1):
    P.place(
        "fader_screw",
        f"fader_screw_{i}",
        photo(x, ALL, "cross of the screw", 0.15),
        photo(183.07, ALL, "cross of the screw", 0.25),
        H,
        face="top",
        parent="top_plate",
    )
for n, (x, z) in zip(("upper_right", "lower_right", "upper_left", "lower_left"), RS):
    P.place(
        "rear_screw",
        f"rear_screw_{n}",
        x,
        0,
        z,
        face="rear",
        parent="rear_plate",
        note="missing on the black unit of the photos, present on the transparent one" if n == "lower_left" else None,
    )

P.put("jog_disc", "jog", (J_X, J_Y), "deck", "Jog disc, touch sensitive", type="jog_wheel", top_dia=120.5, hub_dia=13.0)
P.place(
    "jog_bolt",
    "jog_bolt",
    photo(65.4, ALL, "hexagon of the bolt", 0.15),
    photo(66.35, ALL, "hexagon of the bolt", 0.25),
    rd(Hf + J_TOP),
    face="top",
    parent="jog",
)

CUES = [(1, 16.8, 122.1), (2, 17.1, 10.8), (3, 113.9, 10.9), (4, 114.2, 122.0)]
for n, x, y in CUES:
    P.put(
        "cue_button",
        f"cue_{n}",
        (photo(x, "B3+T3+T1+B1", "middle of the cap", 0.3), photo(y, "B3+T3+T1+B1", "middle of the cap", 0.35)),
        "cues",
        f"Cue {n}",
        label=f"CUE {n}",
        h_seat=0,
    )
    P.place("tact_switch", f"tact_cue_{n}", x, y, rd(Hf - 2.6 - 4.0), parent="top_plate")
for n, x in zip(("left", "right"), FB_X):
    P.put(
        "front_button",
        f"front.start_stop_{n}",
        (x, FB_Z),
        "front",
        f"Start / stop, {n} (sample or beat, not marked)",
        face="front",
    )
    P.place("tact_switch", f"tact_front_{n}", x, rd(float(D) - 9.0), FB_Z, face="front", parent="shell")

P.place("display_cover", "display_cover", C_X, C_Y, H, parent="top_plate")
OX, OY = photo(65.6, "B3+B1", "middle of the window", 0.3), photo(141.4, "B3+B1", "middle of the window", 0.3)
GZ = rd(Hf - f(T_TOP) - 0.2 - 1.42)
P.put("oled_glass", "display", (OX, OY), "display", '1.5" OLED: waveform, tempo, pitch, time', z_base=GZ, h_seat=rd(GZ - Hf))
P.place(
    "oled_board",
    "oled_board",
    photo(65.4, TOPS, "middle of the four screws", 0.2),
    photo(143.85, TOPS, "middle of the four screws", 0.3),
    rd(GZ - 1.65),
    parent="top_plate",
)
for j, y in enumerate(SCR_Y):
    for i, x in enumerate(SCR_X):
        s = ("rear", "front")[j] + "_" + ("left", "right")[i]
        P.place(
            "display_screw",
            f"display_screw_{s}",
            photo(x, ALL, "socket of the screw", 0.12),
            photo(y, ALL, "socket of the screw", 0.2),
            rd(Hf + f(COVER_T)),
            face="top",
            parent="display_cover",
        )
        P.place("pillar", f"pillar_{s}", x, y, rd(GZ - 1.65 - 8.0), parent="oled_board")

P.place(
    "fader_body",
    "fader_body",
    photo(65.6, "T3+T1", "middle between its screws", 0.5),
    photo(184.0, "T3+T1", "middle of the black body", 1.0),
    rd(Hf - f(T_TOP) - 12.0),
    parent="top_plate",
)
P.put(
    "fader_cap",
    "crossfader",
    (
        photo(86.7, "B3", "as it stands on this photo; it can stand anywhere in the slot", 0.4),
        photo(182.9, "T1+T3+B3", "middle of the cap", 0.4),
    ),
    "fader",
    "Crossfader",
    slot=dict(x0=f(SLOT["x0"]), x1=f(SLOT["x1"]), y=f(SLOT["y"]), w=f(SLOT["w"])),
)

P.put("usb_c", "rear.power_in", (UC_X, UC_Z), "rear", "Power in, USB-C 5 V / 2 A", face="rear", label="POWER")
P.put("power_button", "rear.power", (PWR_X, PWR_Z), "rear", "Power button", face="rear")
P.put("jack_35", "rear.audio", (JK_X, JK_Z), "rear", "Audio out, 3.5 mm stereo", face="rear")
P.put("usb_a", "rear.usb", (UA_X, UA_Z), "rear", "USB-A for a stick or a hub", face="rear")
P.put("volume_knob", "rear.beat_vol", (VB_X, V_Z), "rear", "Beat volume", face="rear", label="BEAT VOL")
P.put("volume_knob", "rear.sample_vol", (VS_X, V_Z), "rear", "Sample volume", face="rear", label="SAMPLE VOL")
for word, k, x in (("Beat", "beat", SB_X), ("Sample", "sample", SS_X)):
    P.place("switch_field", f"rear.{k}_field", rd(f(x)), 5.7, 12.9, face="rear", parent="rear_plate")
    for n, dz in (("upper", 2.0), ("lower", -2.0)):
        P.put(
            "switch_key",
            f"rear.{k}_sw_{n}",
            (x, photo(f(SW_Z) + dz, "B2", "plunger, 4.0 apart", 0.7)),
            "rear",
            f"{word} switch, {n} key (next or previous)",
            face="rear",
            **({"label": f"{word.upper()} SW"} if n == "lower" else {}),
        )

# ---- 5. printing -------------------------------------------------------------------------------------------------------------------
WHITE = "#eceef2"
IMP = dict(color=WHITE, font="heavy narrow sans serif capitals (Impact kind)")
for n, x, y in ((1, 16.6, 132.05), (2, 16.9, 20.35), (3, 113.5, 20.3), (4, 113.65, 131.95)):
    P.text(
        f"CUE {n}",
        [rd(x - 4.65), rd(y - 1.72), rd(x + 4.65), rd(y + 1.72)],
        "B3+B1+T3",
        level=0.05,
        **IMP,
        **(dict(note="partly under the jog disc as seen from above") if n in (2, 3) else {}),
    )
P.text(
    "SC1000MK3",
    [56.7, 159.1, 74.15, 161.4],
    "B3+T3+B1",
    color=WHITE,
    font="bold round sans serif capitals (Montserrat kind)",
    level=1.5,
    note="on the clear display cover",
)
# Depth of these words: B2 and T2 look from only 2.3 degrees apart, so camera.py meet can not tell it. But each photo shows the same letters twice, through
# the outside face and, steeper, through the upper edge of the plate; both views meet at 1.5 to 1.8 behind the outside (plate 1.98), so: the inner face.
# On the outside no second row could be seen, on the grey layer behind an air gap neither. Heights were read on B2 and corrected for n = 1.49 (1.6 mm).
BACK = dict(
    face="rear",
    level=-1.98,
    **IMP,
    note="on the INNER face of the clear plate, true place (+-0.6). Seen from above behind (B2) refraction lifts it by 1.6. Give the plate n = 1.49; a draft that draws the plate without refraction shows the words 3 mm too high from that angle (level -0.67 would look right there)",
)
P.text("SC1000MK3", [99.0, 21.05, 119.5, 24.6], "B2+T2", **BACK)
P.text("DIGITAL SCRATCH INSTRUMENT", [89.65, 18.15, 119.5, 20.65], "B2+T2", **BACK)
P.text("POWER", [106.2, 1.5, 114.35, 3.9], "B2+T2", **BACK)
P.text("BEAT SW", [51.5, 1.2, 61.35, 3.65], "B2+T2", **BACK)
P.text("SAMPLE SW", [12.0, 0.7, 24.4, 3.4], "B2+T2", **BACK)
P.text("BEAT VOL", [40.2, 8.8, 50.4, 11.4], "B2+T2", **BACK)
P.text("SAMPLE VOL", [23.95, 8.75, 37.2, 11.35], "B2+T2", **BACK)
# the fader maker's name on the fader body shows only through the clear plate of the transparent unit: nothing of it is drawn

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------------
for key in ("B1", "B2", "B3", "T1", "T2", "T3"):
    if os.path.exists(f"{P.raw}/work/cam-{key.lower()}.json"):
        P.camera_file(key, f"work/cam-{key.lower()}.json")
P.gaps = [
    "Only six real photos of the MK3 exist so far (maker's shop, pre-order; two pre-series units). The unit that ships at the end of January 2027 may differ: check again when shops and owners show it.",
    "bottom: no picture. Feet, screws, label, vents and the colour of the underside are unknown; the bottom plate is known only by its edge.",
    "left and right: no straight picture of an end. Heights were measured on the angled photos with solved cameras; the walls look plain.",
    "inside: no picture of an opened unit; what is said comes from looking through the clear plate of the transparent unit. Wiring, main board, second red board, bearing and sensor are not measured.",
    "No straight-on picture exists, so the usual flat check was not possible; the layout was checked on all six angled photos with their solved cameras instead. No drawing, no manual, no parts list and no weight was found.",
    "Under the 3.5 mm jack stands a short white word (about x 79.8 to 84.2); the bush hides it, so it is not in the prints.",
    "The black unit of the photos has no screw in the lower left hole of the rear plate; the transparent one has all four.",
    "Which start/stop button is SAMPLE and which is BEAT, and which switch key is next or previous, is not marked and not stated.",
    "One more maker picture (black and transparent side by side) was altered by an image generator (garbled words on display and board) and was not used.",
    "No foot piece is given, because no foot can be seen. Estimates: bearing post under the disc, depth of the fader body, tact switches, pillars, depth of display and USB-C behind the surface, front end of the main board, rib count of the volume knobs.",
    "Plate thickness reads 2.5 on the clear unit and 3.3 on the black one; disc thickness 0.6 to 1.0. A calliper would settle both.",
    "Older versions: the maker's MK2 (stated 160 x 130 x 28 mm, 120 mm jog) and the first SC1000 were looked at to understand pieces; none of their sizes is given as a size of the MK3.",
    "looked for pictures on: the maker's shop, WebSearch, the kit's search over shops, magazines and used gear (SC1000MK3, SC1000 MK2, SC1000, SC500), used listings (none). Thomann showed a bot check and the open-source SC1000 project page refused this machine: both left alone.",
]
P.brief = dict(
    summary="A flat, upright scratch instrument, 131 x 198 mm: a large plain glossy disc at the rear, a small square OLED under a clear cover with gold screws, a mirror-gold crossfader cap at the front, four square cue buttons, and a clear rear plate through which knobs and sockets come out.",
    start_from="No measured device shares its case. Socket pieces are the standard parts; the fader is a mini innoFADER.",
    new_shapes=[
        "Sandwich case: two sheets with a printed U-shaped wall between them, closed at the rear by a clear plate that needs real refraction.",
        "jog_disc: thin plain disc that floats 6.3 mm over the plate on one wide bolt.",
        "display_cover: small clear plate with four gold button heads.",
        "Transparent version: same shapes; plates clear, shell white translucent print, wires in many colours, blue display board, black fader body visible.",
    ],
)
P.play = [
    "Turn the disc: scratches the sample; it is touch sensitive.",
    "Crossfader: cuts the sample in and out.",
    "CUE 1 to 4: hot cues.",
    "Front buttons: start and stop for sample and beat.",
    "BEAT SW, SAMPLE SW: next or previous file; also pitch mode and recording.",
    "BEAT VOL, SAMPLE VOL: volume of the two players.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
