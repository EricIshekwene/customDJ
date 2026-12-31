"""Intech Studio Grid: PO16, BU16, EN16, PBF4, EF44 (Series 3), five modules snapped together in one row.
     /home/user/envs/measure/bin/python tools/packet.py            (from the packet folder)
Needs the private raw folder /home/user/raw/intech-studio-grid/ (see fetch.py).
Frame of the measuring scripts: X right, Y to the rear, Z up from the top of the front plate, 0/0 = middle of one module.
Packet: x = 53.3 + 106.6 * module + X, y = D / 2 - Y, z = Z + 17.15.
"""

import math
import os
import sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "intech-studio-grid"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---------------------------------------------------------------------------------------------------------------- 1. sources
S = P.source
S("SIZE", "drawing/intech_features04.svg", title="Maker's drawing: one module 106.6 x 106.6 mm (4.19 inch)", tag="pub")
S("D_JOIN", "drawing/intech_features05.svg", title="Maker's drawing: modules joined")
S("D_PIECES", "drawing/intech_features02.svg", title="Maker's drawing of the controls: potentiometer, fader, encoder, button")
S("D_WALL", "drawing/intech_features03.svg", title="Maker's drawing of the wall: spring pins, magnets, joint between two modules")
S("D_FRONT", "drawing/intech_features06.svg", title="Maker's drawing of the front wall: utility button, pin window, magnet")
S("D_REAR", "drawing/intech_features08.svg", title="Maker's drawing of the rear wall: USB-C, two pin windows, two magnets")
for k, f, t in (
    ("PO16", "intech_po16.html", "Maker's shop page PO16"),
    ("BU16", "intech_bu16.html", "Maker's shop page BU16"),
    ("EN16", "intech_en16.html", "Maker's shop page EN16"),
    ("PBF4", "intech_pbf4.html", "Maker's shop page PBF4"),
    ("EF44", "intech_ef44.html", "Maker's shop page EF44"),
    ("SHOP", "intech_shop.html", "Maker's shop: all modules, prices, stock"),
    ("BASE", "intech_base.html", "Maker's shop page of the base (case) as a spare part"),
    ("KNOBS_E", "intech_encoder-knobs.html", "Maker's shop page: encoder knobs"),
    ("KNOBS_P", "intech_potentiometer-knobs.html", "Maker's shop page: potentiometer knobs"),
    ("CAPS", "intech_mechanical-keycaps.html", "Maker's shop page: key caps and their colours"),
    ("MIXCAP", "intech_mixer-knob.html", "Maker's shop page: optional Mixer Knob fader caps"),
    ("IFACE", "intech_interface-boards.html", "Maker's shop page: interface (side) boards, set of four"),
    ("COLPLATE", "intech_colorful-bu16-frontpanel.html", "Maker's shop page: coloured BU16 top plates"),
    ("TACT", "intech_tactile-buttons.html", "Maker's shop page: round caps of the older tactile BU16"),
):
    S(k, "page/" + f, title=t)
for k in ("po16", "bu16", "en16", "pbf4", "ef44"):
    S(
        "G_" + k.upper(),
        f"manual/{k}-assembly-guide.pdf",
        page=1,
        title=f"{k.upper()} assembly guide p.1: parts list, screws M1.6x16 and M1.6x8",
    )
S("G_SIDE", "manual/ef44-assembly-guide.pdf", page=2, title="EF44 assembly guide p.2: plate can be turned, caps, serial sticker")
PIC = dict(
    T_TOP=("thomann_20569191.jpg", "PBF4 straight from above", 0.1),
    T_FRONT=("thomann_20569216.jpg", "PBF4 from high in front: wall with the utility button", 0.1),
    T_REAR=("thomann_20569211.jpg", "PBF4 from high behind: wall with the USB-C socket", 0.1),
    T_RIGHT=("thomann_20569181.jpg", "PBF4 from the front right", 0.1),
    T_LEFT=("thomann_20569186.jpg", "PBF4 from the front left", 0.1),
    T_BOT=("thomann_20569196.jpg", "PBF4 underside: feet, label, threads, ribs", 0.1),
    T_CAPS=("thomann_20569197.jpg", "PBF4 close up: knobs, slots, fader caps", 0.2),
    T_KEYS=("thomann_20569206.jpg", "PBF4 close up: fader caps and keys", 0.2),
    E_WALL=("thomann_20396626.jpg", "EF44 left wall straight on", 0.15),
    E_REAR=("thomann_20396631.jpg", "EF44 from low behind: caps, metal levers, bushings", 0.2),
    E_CAP=("thomann_20396636.jpg", "EF44 fader caps close up", 0.2),
    E_ANG=("thomann_20396641.jpg", "EF44 from an angle: encoder knobs with white pointer lines", 0.2),
    E_CORN=("thomann_20396646.jpg", "EF44 front left corner close up", 0.2),
    E_SIDE=("thomann_20396651.jpg", "EF44 left wall and top", 0.2),
    E_REND=("thomann_20396621.jpg", "EF44 maker's render", 0.2),
    N_WALL=("thomann_20396661.jpg", "EN16 wall close up: magnet, pins, pads, clip window, screw", 0.15),
    N_CORN=("thomann_20396666.jpg", "EN16 corner close up", 0.2),
    N_TEX=("thomann_20396671.jpg", "EN16 plate texture and knob tops close up", 0.2),
    N_USB=("thomann_20396676.jpg", "EN16 USB-C plug and recess close up", 0.2),
    N_REAR=("thomann_20396681.jpg", "EN16 rear wall with the plug in", 0.2),
    N_LEFT=("thomann_20396686.jpg", "EN16 whole left wall", 0.2),
    N_TOP=("thomann_20396696.jpg", "EN16 from above", 0.2),
    N_REND=("thomann_20396701.jpg", "EN16 maker's render", 0.2),
    O_KNOB=("thomann_20396791.jpg", "PO16 knobs close up: white pointer, facets, step", 0.2),
    O_LOW=("thomann_20396801.jpg", "PO16 knobs from a low angle", 0.2),
    O_TOP=("thomann_20396806.jpg", "PO16 from above, left wall and cable", 0.2),
    O_REND=("thomann_20396786.jpg", "PO16 maker's render", 0.2),
    B_KEY=("thomann_20396596.jpg", "BU16 keys close up, green light: clear rim below the cap", 0.2),
    B_LOW=("thomann_20396606.jpg", "BU16 keys from a low angle: dished tops, clear rim", 0.2),
    B_TOP=("thomann_20396611.jpg", "BU16 from above, red light", 0.2),
    B_WALL=("thomann_20396616.jpg", "BU16 wall and keys from a low angle", 0.2),
    B_REND=("static-thomann_20396591_800.jpg", "BU16 maker's render", 0.3),
    PL_XX=("intech_frontpanel-poen16__preview.png", "PO16/EN16 top plate on its own with light pipes and long screws", 0.1),
    PL_BU=("intech_frontpanel-bu16__preview.png", "BU16 top plate on its own with long screws", 0.1),
    PL_PB=("intech_frontpanel-pbf4__preview.png", "PBF4 top plate on its own", 0.1),
    PL_EF=("intech_frontpanel-ef44__preview.png", "EF44 top plate on its own", 0.1),
    X_PO=("intech_2025-sept-16-po16-3.0-robbantott__preview.png", "PO16 exploded view by the maker", 0.3),
    X_BU=("intech_2025-sept-17-bu16-3.0-robbantott__preview.png", "BU16 exploded view by the maker", 0.3),
    X_EN=("intech_2025-sept-18-en16-3.0-robbantott__preview.png", "EN16 exploded view by the maker", 0.3),
    X_PB=("intech_2025-sept-15-pbf4-3.0-robbantott__preview.png", "PBF4 exploded view by the maker", 0.3),
    X_EF=("intech_2025-sept-17-ef44-3.0-robbantott__preview.png", "EF44 exploded view by the maker", 0.3),
    X_VS=("intech_robbantott_vns1.png", "VSN1 (sister unit) exploded view: same case, side boards, magnets, feet", 0.5),
    HOUSE=("intech_replace-kit_house_semi-transparent__preview.png", "The case on its own, empty: ribs, posts, openings", 0.2),
    SIDE=("intech_replace-kit_pcb_pogo-pin__10__preview.png", "The four side boards on their own with spring pins", 0.3),
    BD_BU=("intech_bu16_3.0__pcb_setup__preview.png", "BU16 board set", 0.4),
    BD_PB=("intech_pbf4_3.0__pcb_setup__preview.png", "PBF4 board set", 0.4),
    BD_EF=("intech_ef44_pcb-2025_tekero_shop__preview.png", "EF44 board", 0.4),
    BD_EN=("intech_en16_motherboard-2025_shop__preview.png", "EN16 board with 16 encoders", 0.3),
    BD_PO=("intech_po16_motherboard-2025_shop__preview.png", "PO16 board with 16 potentiometers", 0.3),
    KN_E=("intech_actual_encoder7_sm__preview.png", "Encoder knob from four sides", 0.2),
    KN_P=("intech_actual_potmeter5_sm__preview.png", "Potentiometer knob from four sides", 0.2),
    OFF_P=("intech_actual_potmeter-1__preview.png", "PO16 with knobs pulled off: shafts, light pipes", 0.3),
    OFF_E=("intech_actual_encoder-1__03__preview.png", "EN16 with knobs pulled off: shafts, light pipes", 0.3),
    OFF_B=("intech_actual_buttons-4__preview.png", "BU16 with key caps pulled off: switches", 0.3),
    CAP=("intech_button_black_2_sm__preview.png", "Black key cap: top, side, underside with the cross stem", 0.2),
    JOIN=("intech_2025-07-all-modules-s3-2.jpg", "Series 3 modules joined: EF44 + EN16 + BU16, PO16 + PBF4", 0.2),
    OLD_T=("marktplaats_14ee70b8-3cb2-4048-8687-633834aaac18.jpg", "Older BU16 and PBF4 in their boxes", 0.5),
    OLD_A=("marktplaats_12207043-73ed-4567-9ae3-d22d70f25caa.jpg", "Older BU16 and PBF4 side by side", 0.5),
    COL=("intech_bu16-plates-all_avocado-3.0__preview.png", "BU16 with clear case and green plate", 0.5),
)
for k, (f, t, tol) in PIC.items():
    S(k, "photo/" + f, title=t, tag="photo", tol=tol)
STD = lambda v, part, tol=0.2: Num(v, "3p", "std:" + part, tol)

# ------------------------------------------------------------------------------------------------------------------- 2. body
PITCH = pub(106.6, "SIZE", "side of one module on the maker's drawing", 0.1)
N = 5
W = PITCH * N
CASE = photo(106.18, "T_TOP", "outside of the case, corners against the white background", 0.12)
D = CASE
T0 = 17.15  # top of the front plate above the desk
FOOT = photo(0.3, "E_WALL", "gap between the case and the desk", 0.1)
H = photo(T0, "E_WALL", "desk line to the top of the front plate", 0.12)
HC = 16.85  # own height of the case up to the plate top
M = ["po16", "bu16", "en16", "pbf4", "ef44"]
NAME = dict(po16="PO16", bu16="BU16", en16="EN16", pbf4="PBF4", ef44="EF44")
CX = {k: 53.3 + 106.6 * i for i, k in enumerate(M)}
CY = float(D) / 2
Z = lambda z: round(T0 + z, 2)
at = lambda k, x, y: (round(CX[k] + x, 3), round(CY - y, 3))

P.identity = dict(
    brand="Intech Studio",
    model="Grid modules PO16, BU16, EN16, PBF4, EF44 (Series 3)",
    maker="Intech Studio",
    category="modular controller",
    decks=0,
    mixer_channels=0,
    year_released=None,
    status="current",
    colours=["black plate, smoky see-through black case"],
    article_numbers="GRID3-PO16-L, GRID3-BU16-M, GRID3-EN16-D, GRID3-PBF4-LM, GRID3-EF44-D (maker's shop)",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.4, "T_TOP", "outer corner seen from above", 0.3),
    published=dict(module_width_mm=PITCH, module_depth_mm=pub(106.6, "SIZE", "side of one module", 0.1)),
    measured=dict(
        module_case_mm=CASE,
        module_pitch_mm=photo(106.63, "JOIN", "corner screws of two joined modules", 0.15),
        height_over_knobs_mm=photo(35.6, "T_FRONT", "PO16 and PBF4: desk to the knob tops", 0.2),
        height_over_encoder_knobs_mm=photo(36.1, "E_WALL", "EN16 and EF44: desk to the knob tops", 0.2),
        height_over_keys_mm=photo(20.5, "T_FRONT", "BU16: desk to the side edges of the keys", 0.2),
        height_over_fader_caps_mm=photo(30.05, "E_WALL", "desk to the fader cap tops", 0.2),
    ),
    feet=dict(count=20, shape="L of flat rubber, four under each module"),
    engine=dict(
        body_color="#1b1d1f",
        face_color="#1d1f22",
        top_color="#15181b",
        legend_color="#e9ebee",
        legend_dim_color="#8d9297",
        top_roughness=0.38,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="case",
        material="ABS, injection moulded",
        finish="smoky see-through black, fine matt texture on the walls, glossy bevelled rim",
        color="#24272a",
        src="BASE",
    ),
    dict(
        part="front plate",
        material="fibreglass circuit-board laminate",
        finish="gloss black with a fine waffle relief; the other side is smooth",
        color="#15181b",
        src="G_BU16",
    ),
    dict(part="knobs and fader caps", material="plastic, black", finish="matt grain", color="#141416", src="O_KNOB"),
    dict(
        part="key caps",
        material="plastic, two shots: black outside, clear inside",
        finish="matt grain, clear dot",
        color="#17181a",
        src="CAP",
    ),
    dict(part="magnets and spring pins", material="metal, gold plated", finish="gloss", color="#c9a14a", src="N_WALL"),
]
P.specs = dict(
    power="USB-C, bus powered",
    current_ma=pub(250, "PO16"),
    processor="ESP32-S3 (maker's shop page)",
    joints="four sides, each with two magnets and two groups of four spring pins",
    fader_travel_pbf4_mm=pub(30, "PBF4"),
    fader_travel_ef44_mm=pub(60, "EF44"),
    encoder_detents=pub(20, "EN16"),
    screws="4 black M1.6x16 (front plate), 4 silver M1.6x8 with 4 brass spacers (board), PH0 (assembly guides)",
)
P.io = [
    dict(panel="rear", what="USB type C, one in every module", count=5),
    dict(
        panel="all four walls",
        what="module connector: two groups of four gold spring pins and two magnet rods on each wall",
        count=20,
    ),
]


# -------------------------------------------------------------------------------------------------------- 3. shapes by hand
R2 = lambda q: [round(float(q[0]), 3) + 0.0, round(float(q[1]), 3) + 0.0]


def arc(x, y, r, a0, a1, n=8):
    return [
        R2((x + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), y + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))))
        for i in range(n + 1)
    ]


def ring(x, y, dia, n=32):
    return arc(x, y, dia / 2, 0, 360 - 360 / n, n - 1)


def rr(w, d, r, x=0.0, y=0.0, n=6):
    a, b = w / 2 - r, d / 2 - r
    return (
        arc(x + a, y - b, r, -90, 0, n)
        + arc(x + a, y + b, r, 0, 90, n)
        + arc(x - a, y + b, r, 90, 180, n)
        + arc(x - a, y - b, r, 180, 270, n)
    )


def oval(x, y0, y1, w, n=10):
    """a slot with round ends, y0 and y1 are its two ends"""
    r = w / 2
    return arc(x, y0 + r, r, 180, 360, n) + arc(x, y1 - r, r, 0, 180, n)


def around(quarter):
    """a side given for the front (y = +) is turned to all four sides; points run along x"""
    out = []
    for k in range(4):
        c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]
        out += [R2((x * c - y * s, x * s + y * c)) for x, y in quarter]
    return out


# front plate: 104.16 square with eight lugs that close the tops of the magnet slots
PLATE = photo(104.16, "PL_XX", "between its long sides, scale from the 26.65 mm columns", 0.1)
LUG = photo(0.7, "PL_XX", "how far a lug stands out", 0.08)
hp, lu = float(PLATE) / 2, float(LUG)
side = [
    (hp, hp),
    (48.28, hp),
    (48.13, hp + lu),
    (46.08, hp + lu),
    (45.93, hp),
    (-45.93, hp),
    (-46.08, hp + lu),
    (-48.13, hp + lu),
    (-48.28, hp),
]
PLATE_XY = around(side)
SCREWS = [(sx * 50.05, sy * 50.05) for sy in (-1, 1) for sx in (-1, 1)]
COL = [-39.975, -13.325, 13.325, 39.975]
KEYX = [-38.72, -12.91, 12.91, 38.72]
plate_holes = lambda: [ring(x, y, 1.95, 20) for x, y in SCREWS]
T_PLATE = photo(1.0, "T_FRONT", "far ends of the fader slots seen from in front and from behind: 0.90 and 0.99", 0.1)
LED_UP = 8.58  # light window behind the middle of its knob


def plate(id, name, refs, holes, dims, detail):
    P.part(
        id,
        name,
        "plate",
        dict(w=PLATE + 2 * lu, d=PLATE + 2 * lu, h=T_PLATE),
        look=dict(type="plate"),
        dims=dict(
            width_between_sides=PLATE,
            lug_out=LUG,
            lug_w=photo(2.05, "PL_XX", "flat top of a lug", 0.1),
            lug_middle=photo(47.1, "PL_XX", "from the middle of the plate", 0.1),
            screw_hole_dia=photo(1.95, "PL_XX", "four corner holes", 0.1),
            screw_hole_from_side=photo(2.03, "PL_XX", "middle of the hole to both sides", 0.08),
            **dims,
        ),
        profile=dict(kind="outline", xy=PLATE_XY, holes=plate_holes() + holes, c="photo", src=refs[0][0], tol=0.12),
        material="fibreglass circuit-board laminate (FR4), black",
        colour="#15181b",
        finish="gloss black with a fine waffle relief on the side that is up; the other side is smooth clear black",
        detail=[
            "Waffle relief: small raised squares in diagonal rows all over the plate, about 1 mm apart; it only shows in grazing light."
        ]
        + detail,
        printed='no words or logo on the side that is up; the maker says that one side carries the words "hello hacker", their place shows on no picture',
        mount="lies in the case rim on a ledge, held by four black M1.6x16 screws",
        refs=refs,
        build=[
            "Pull the outline up by 1.0 mm, cut the holes.",
            "Give the edges a 0.1 mm bevel.",
            "Lay the waffle relief on as a bump map.",
        ],
        unknown=["place and size of the words on the other side"],
    )


xx_holes = [ring(x, -y, 10.0, 40) for y in COL for x in COL] + [ring(x, -(y + LED_UP), 3.1, 24) for y in COL for x in COL]
plate(
    "plate_xx16",
    "Front plate of the PO16 and the EN16",
    [("PL_XX", "outline, 16 knob holes, 16 light pipes"), ("N_TEX", "waffle relief"), ("X_PO", "plate in the exploded view")],
    xx_holes,
    dict(
        knob_hole_dia=photo(10.0, "PL_XX", "16 holes", 0.08),
        light_hole_dia=est(3.1, "just under the 3.3 mm head of the light pipe that covers it", 0.2),
    ),
    ["16 round holes for the knobs, 16 light pipes 8.58 mm behind them."],
)
key_hole = lambda x, y: rr(19.0, 19.0, 0.9, x, y)
plate(
    "plate_bu16",
    "Front plate of the BU16",
    [("PL_BU", "outline and 16 square openings"), ("B_TOP", "plate in place"), ("X_BU", "plate in the exploded view")],
    [key_hole(x, y) for y in KEYX for x in KEYX],
    dict(
        key_opening=photo(19.0, "PL_PB", "square openings", 0.12),
        key_pitch=photo(25.81, "PL_BU", "between the openings", 0.05),
        bridge_w=photo(6.8, "PL_BU", "bars between the openings", 0.15),
    ),
    ["16 square openings with small round corners."],
)
pb = (
    [ring(x, -39.975, 10.0, 40) for x in COL]
    + [ring(x, -y, 3.1, 24) for y in (48.55, 25.05) for x in COL]
    + [oval(x, -19.2, 19.1, 2.35) for x in COL]
    + [key_hole(x, 38.85) for x in KEYX]
)
plate(
    "plate_pbf4",
    "Front plate of the PBF4",
    [("PL_PB", "outline and openings"), ("T_TOP", "plate in place"), ("X_PB", "plate in the exploded view")],
    pb,
    dict(
        knob_hole_dia=photo(9.97, "PL_PB", "4 holes", 0.08),
        slot_w=photo(2.35, "PL_PB", "4 slots", 0.05),
        slot_len=photo(38.3, "PL_PB", "end to end", 0.1),
        key_opening=photo(19.0, "PL_PB", "4 openings", 0.12),
    ),
    ["4 knob holes, 8 light pipes, 4 slots with round ends, 4 square openings."],
)
ef = (
    [ring(x, -39.975, 10.0, 40) for x in COL]
    + [ring(x, -y, 3.1, 24) for y in (48.58, 29.53) for x in COL]
    + [oval(x, -24.13, 44.12, 2.37) for x in COL]
)
plate(
    "plate_ef44",
    "Front plate of the EF44",
    [("PL_EF", "outline and openings"), ("E_ANG", "plate in place"), ("X_EF", "plate in the exploded view")],
    ef,
    dict(
        knob_hole_dia=photo(9.97, "PL_EF", "4 holes", 0.08),
        slot_w=photo(2.37, "PL_EF", "4 slots", 0.05),
        slot_len=photo(68.25, "PL_EF", "end to end", 0.1),
    ),
    ["4 knob holes, 8 light pipes, 4 long slots with round ends."],
)

# ------------------------------------------------------------------------------------------------------------------ the case
hc = float(CASE) / 2
RI = 51.78  # inner face of the walls from the middle
MAG, MAGY = 46.95, 51.55  # magnet rods: along the wall, and their axis from the middle
SLOT = 0.95  # half width of a magnet slot


def outer_path(half, r, pocket=True):
    """outside of the case with the eight magnet slots; behind each slot the round pocket of the rod"""
    q = []
    for sx in (1, -1):
        a, b = sx * MAG + SLOT, sx * MAG - SLOT
        if pocket:
            rp = 1.6
            up = math.degrees(math.acos(SLOT / rp))
            q += [(a, half)] + arc(sx * MAG, MAGY, rp, up, up - 360 + 2 * (90 - up) + 0.0, 20) + [(b, half)]
        else:
            q += [(a, half), (a, 51.0), (b, 51.0), (b, half)]
    one = (
        arc(half - r, half - r, r, 45, 90, 4)[:-1]
        + [(half - r, half)]
        + q
        + [(-half + r, half)]
        + arc(-half + r, half - r, r, 90, 135, 4)[1:-1]
    )
    return around(one)


def inner_path():
    """inside of the walls with the corner posts, as seen from the middle of the module"""
    balls = [(MAG, MAGY, 2.35), (MAGY, MAG, 2.35), (49.95, 49.95, 2.9)]
    out = []
    for k in range(4):
        for i in range(0, 91):
            a = i if i < 36 or i > 54 else i
            for da in ([0] if i < 38 or i > 51 else [0, 0.25, 0.5, 0.75]):
                t = math.radians(a + da)
                c, s = math.cos(t), math.sin(t)
                best = RI / max(c, s)
                for x, y, r in balls:
                    b = x * c + y * s
                    g = b * b - (x * x + y * y - r * r)
                    if g > 0:
                        best = min(best, b - math.sqrt(g))
                x, y = best * c, best * s
                cc, ss = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]
                if i < 90:
                    out.append(R2((x * cc - y * ss, x * ss + y * cc)))
    return out


BODY = dict(
    w=2 * hc,
    d=2 * hc,
    r=1.4,
    inset=[[0.35, 0], [0.1, 0.12], [0, 0.4], [0, 15.95], [0.08, 16.3], [0.28, 16.6], [0.55, 16.78], [0.85, 16.85]],
)
SMOKE = dict(colour="#24272a", alpha=0.62)
LEDGE = 15.8
walls = [
    dict(
        xy=outer_path(hc, 1.4),
        holes=[inner_path()] + [ring(x, y, 2.1, 16) for x, y in SCREWS],
        h=LEDGE - 0.6,
        at=[0, 0, 0.6],
        within=BODY,
        **SMOKE,
    ),
    dict(
        xy=outer_path(hc, 1.4, False), holes=[rr(104.36, 104.36, 0.35, n=2)], h=HC - LEDGE, at=[0, 0, LEDGE], within=BODY, **SMOKE
    ),
]
floor_holes = [ring(x, y, 2.1, 16) for x, y in SCREWS] + [
    ring(sx * 26.65, sy * 26.65, 2.1, 16) for sx in (-1, 1) for sy in (-1, 1)
]
floor_holes += [rr(4.9, 1.5, 0.74, x, -20.7) for x in (-4.05, 4.95)]
walls.append(dict(xy=rr(2 * hc, 2 * hc, 1.4), holes=floor_holes, h=0.85, at=[0, 0, 0], within=BODY, **SMOKE))
cuts = []
SIDES = [
    ((0, 1, 0), lambda s, out: (s, out)),
    ((1, 0, 0), lambda s, out: (out, -s)),
    ((0, -1, 0), lambda s, out: (-s, -out)),
    ((-1, 0, 0), lambda s, out: (-out, s)),
]
ZP = HC - 7.45  # pins: height in the case's own frame
for ax, to in SIDES:  # front, right, rear, left; s counts to the right as seen from outside
    for g in (-26.65, 26.65):
        x, y = to(g, hc - 0.23)
        cuts.append(dict(box=[11.45, 3.45, 1.0], r=1.72, at=[round(x, 3), round(y, 3), round(ZP, 3)], axis=list(ax), cut=True))
        for k in range(4):
            x, y = to(g + (k - 1.5) * 2.54, 50.5)
            cuts.append(dict(cyl=[1.95, 4.0], at=[round(x, 3), round(y, 3), round(ZP, 3)], axis=list(ax), cut=True))
    x, y = to(-16.25, 50.0)
    cuts.append(dict(box=[2.95, 2.85, 5.0], r=0.45, at=[round(x, 3), round(y, 3), round(HC - 12.65, 3)], axis=list(ax), cut=True))
    x, y = to(-16.25, 50.6)
    w, d = (3.3, 1.9) if ax[0] == 0 else (1.9, 3.3)
    cuts.append(dict(box=[w, d, 2.0], r=0.3, at=[round(x, 3), round(y, 3), -0.6], cut=True))
ZU = HC - 7.75
cuts += [
    dict(box=[13.9, 6.9, 1.0], r=3.4, at=[0, round(-(hc - 0.7), 3), round(ZU, 3)], axis=[0, -1, 0], cut=True),
    dict(box=[9.7, 3.9, 6.0], r=1.9, at=[0, -49.5, round(ZU, 3)], axis=[0, -1, 0], cut=True),
    dict(cyl=[7.1, 1.0], at=[0, round(hc - 0.7, 3), round(HC - 7.85, 3)], axis=[0, 1, 0], cut=True),
    dict(cyl=[5.1, 6.0], at=[0, 49.5, round(HC - 7.85, 3)], axis=[0, 1, 0], cut=True),
]
ribs = []


def rib(x0, y0, x1, y1, top, w=0.8, z0=0.8):
    L, a = math.hypot(x1 - x0, y1 - y0), math.degrees(math.atan2(y1 - y0, x1 - x0))
    ribs.append(
        dict(
            box=[round(L, 3), w, round(top - z0, 3)],
            at=[round((x0 + x1) / 2, 3), round((y0 + y1) / 2, 3), z0],
            turn=round(a, 3),
            **SMOKE,
        )
    )


TR = HC - 13.86  # rib tops
for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
    rib(0, 0, sx * 40, sy * 40, TR)
    rib(sx * 40, sy * 40, sx * 47.6, sy * 47.6, TR)
    rib(sx * 26.7, 0, sx * 40, sy * 13.3, TR)
    rib(0, sy * 26.7, sx * 13.3, sy * 40, TR)
    rib(sx * 26.65, sy * 26.65, sx * 40, sy * 13.3, TR)
    rib(sx * 26.65, sy * 26.65, sx * 13.3, sy * 40, TR)
    rib(sx * 40, sy * 13.3, sx * 51.9, sy * 13.3, TR)
    rib(sx * 13.3, sy * 40, sx * 13.3, sy * 51.9, TR)
    rib(sx * 40, sy * 40, sx * 51.9, sy * 40, TR)
    rib(sx * 40, sy * 40, sx * 40, sy * 51.9, TR)
    rib(sx * 50.2, sy * 13.3, sx * 51.9, sy * 13.3, HC - 9.0)
    rib(sx * 13.3, sy * 50.2, sx * 13.3, sy * 51.9, HC - 9.0)
    rib(sx * 50.2, sy * 40, sx * 51.9, sy * 40, HC - 9.0)
    rib(sx * 40, sy * 50.2, sx * 40, sy * 51.9, HC - 9.0)
    ribs.append(
        dict(
            rz=[[1.05, 0.8], [2.4, 0.8], [2.4, HC - 11.47], [1.05, HC - 11.47], [1.05, 0.8]],
            at=[sx * 26.65, sy * 26.65, 0],
            **SMOKE,
        )
    )
rib(0, -26.7, 0, 26.7, TR)
rib(-26.7, 0, 26.7, 0, TR)
P.part(
    "case",
    "Case of one module (the same for all five)",
    "chassis",
    dict(w=CASE, d=CASE, h=photo(HC, "E_WALL", "bottom of the case to the top of the front plate", 0.12)),
    look=dict(type="chassis"),
    dims=dict(
        wall=photo(1.31, "HOUSE", "outside to inside of a wall", 0.15),
        floor=photo(0.85, "HOUSE", "bottom to the inside floor", 0.2),
        corner_r=photo(1.4, "T_TOP", "outer corner from above", 0.3),
        rim_bevel_h=photo(0.9, "T_REAR", "rounded glossy rim, far edge seen from behind", 0.25),
        plate_ledge_below_top=photo(1.05, "HOUSE", "step the plate lies on", 0.15),
        slot_w=photo(1.9, "N_WALL", "magnet slot, two on each wall", 0.15),
        slot_from_middle=photo(46.95, "T_FRONT", "middle of a slot along the wall", 0.05),
        pin_window_w=photo(11.45, "N_WALL", "oval recess round four pins", 0.15),
        pin_window_h=photo(3.45, "N_WALL", "oval recess round four pins", 0.15),
        pin_window_depth=photo(0.23, "HOUSE", "step in the wall", 0.1),
        pin_hole_dia=photo(1.95, "N_WALL", "eight on each wall", 0.15),
        pin_group_from_middle=photo(26.65, "T_FRONT", "middle of a group along the wall", 0.03),
        pin_below_plate_top=photo(7.45, "T_FRONT", "pin axes, five pictures", 0.06),
        usb_recess_w=photo(13.9, "T_REAR", "outer oval", 0.15),
        usb_recess_h=photo(6.9, "T_REAR", "outer oval", 0.25),
        usb_opening_w=photo(9.7, "T_REAR", "inner oval", 0.15),
        usb_opening_h=est(3.9, "the plug hides the lower edge; empty case render", 0.4),
        button_recess_dia=photo(7.1, "T_FRONT", "outer ring", 0.15),
        button_hole_dia=photo(5.1, "T_FRONT", "inner ring", 0.15),
        clip_window_w=photo(2.95, "N_WALL", "one small window low in each wall", 0.2),
        clip_window_h=photo(2.85, "N_WALL", "one small window low in each wall", 0.3),
        clip_from_middle=photo(16.25, "T_FRONT", "left of the middle as seen from outside", 0.15),
        rib_h=photo(2.14, "HOUSE", "above the inside floor", 0.2),
        rib_w=est(0.8, "seen on the angled render", 0.25),
        boss_dia=photo(4.8, "HOUSE", "four posts that carry the board", 0.2),
        boss_top_below_plate_top=photo(11.47, "HOUSE", "four posts that carry the board", 0.1),
    ),
    profile=dict(kind="solids", solids=walls + cuts + ribs, c="photo", src="HOUSE", tol=0.2),
    material="ABS, injection moulded, see-through smoky black",
    colour="#24272a",
    finish="walls and underside fine matt grain, the rounded rim and the recesses glossy; the green boards, their silver pads and the lights glow through it",
    detail=[
        "The same case for every module; each wall repeats after a quarter turn: two magnet slots, two pin windows, one clip window. The rear wall has the USB opening, the front wall the hole of the utility button.",
        "The slots run from the rim down to 0.65 mm above the bottom; behind each lies a round pocket with a gold magnet rod.",
        "Inside: a star of ribs with a lattice, four posts for the board, four corner posts with threads for the plate screws.",
    ],
    motion=None,
    mount="stands on four L-shaped rubber feet; modules hold each other with their magnets, 0.42 mm apart",
    refs=[
        ("HOUSE", "the empty case"),
        ("T_BOT", "underside"),
        ("N_LEFT", "whole left wall"),
        ("T_REAR", "rear wall"),
        ("BASE", "sold as a spare part"),
    ],
    build=[
        "Pull the wall ring up from its outline (corner posts and slots are in it), add the floor.",
        "Round the rim and the bottom edge as in the profile.",
        "Cut the pin windows, the USB opening, the button hole and the clip windows.",
        "Add ribs and posts; give the material a dark smoky tint (about 60 % dense) so the boards show faintly.",
    ],
    unknown=["exact draft of the walls", "wall thickness behind the clip windows"],
    maker_part="Grid base (spare part)",
)

# ------------------------------------------------------------------------------------------------------------ screws and metal
HEAD = photo(2.55, "T_TOP", "black screw head seen from above", 0.12)


def screw(id, name, dia, hh, L, colour, finish, refs, n):
    r = float(dia) / 2
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=hh + L),
        look=dict(type="screw"),
        dims=dict(
            head_h=hh,
            thread_dia=pub(1.6, "G_PO16", "M1.6"),
            length_under_head=L,
            recess_w=est(1.5, "cross for a PH0 driver on this small head", 0.3),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[1.6, round(float(L), 2)], at=[0, 0, 0], bevel=0.2),
                dict(
                    rz=[
                        [0, float(L)],
                        [r - 0.1, float(L)],
                        [r, float(L) + 0.12],
                        [r, float(L) + 0.6 * float(hh)],
                        [r - 0.35, float(L) + 0.9 * float(hh)],
                        [0.35, float(L) + float(hh)],
                        [0, float(L) + float(hh)],
                    ]
                ),
                dict(box=[1.5, 0.36, 1.0], at=[0, 0, round(float(L) + float(hh) - 0.55, 3)], cut=True),
                dict(box=[0.36, 1.5, 1.0], at=[0, 0, round(float(L) + float(hh) - 0.55, 3)], cut=True),
            ],
            c="photo",
            src="T_TOP",
            tol=0.15,
        ),
        material="steel",
        colour=colour,
        finish=finish,
        detail=["Cross recess PH0."],
        mount=n,
        refs=refs,
        build=["Turn head and shank, cut the cross."],
        unknown=["exact standard of the small head"],
    )


screw(
    "plate_screw",
    "Black screw M1.6x16 of the front plate",
    HEAD,
    est(1.05, "head beside the plate on the wall pictures", 0.2),
    pub(16, "G_PO16", "M1.6x16"),
    "#16171a",
    "black, satin",
    [("N_WALL", "head close up"), ("X_PO", "whole screw"), ("G_PO16", "size")],
    "goes through the plate and the corner spacer into the brass thread of the case corner",
)
screw(
    "board_screw",
    "Silver screw M1.6x8 of the board",
    est(2.55, "same head as the black screw", 0.4),
    est(1.05, "same head as the black screw", 0.3),
    pub(8, "G_PO16", "M1.6x8"),
    "#b9bcc0",
    "bright steel",
    [("G_PO16", "size and number"), ("T_BOT", "tips in the four inner threads")],
    "goes through the brass spacer and the board into the post of the case",
)
P.part(
    "insert",
    "Brass thread in the case",
    "terminal",
    dict(dia=photo(2.35, "T_BOT", "knurled brass ring, eight in the underside", 0.15), h=est(3.0, "usual length for M1.6", 1.0)),
    look=dict(type="terminal"),
    dims=dict(bore=est(1.6, "thread of the screw", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0.75, 0], [1.05, 0], [1.175, 0.2], [1.175, 2.8], [1.05, 3.0], [0.75, 3.0], [0.75, 0]])],
        c="photo",
        src="T_BOT",
        tol=0.2,
    ),
    material="brass",
    colour="#c9a14a",
    finish="gloss, fine knurl",
    refs=[("T_BOT", "eight brass rings"), ("HOUSE", "holes in the corner posts and the inner posts")],
    build=["Turn the ring.", "Add a fine straight knurl."],
    unknown=["length"],
)
P.part(
    "magnet",
    "Magnet rod",
    "other",
    dict(dia=photo(3.0, "X_PO", "gold rod beside the case", 0.15), h=photo(13.9, "X_PO", "gold rod beside the case", 0.3)),
    look=dict(type="magnet"),
    dims=dict(shows_w=photo(1.55, "T_FRONT", "gold strip in the slot", 0.12)),
    profile=dict(kind="solids", solids=[dict(cyl=[3.0, 13.9], at=[0, 0, 0], bevel=0.25)], c="photo", src="X_PO", tol=0.2),
    material="neodymium magnet, gold plated",
    colour="#c9a14a",
    finish="gloss gold",
    detail=["Stands loose in its pocket, so it turns to the pole it needs and leans out a little when a neighbour comes near."],
    motion=dict(kind="rotate", axis="z", range_deg=360),
    refs=[("X_PO", "two rods beside each corner"), ("N_WALL", "rod in its slot"), ("D_WALL", "maker's drawing")],
    build=["Cylinder with small bevels."],
    unknown=["poles"],
)
P.part(
    "pogo_pin",
    "Spring contact pin",
    "terminal",
    dict(dia=photo(1.62, "N_WALL", "barrel", 0.12), h=est(4.2, "barrel and tip above the side board", 0.5)),
    look=dict(type="terminal"),
    dims=dict(
        tip_dia=photo(1.05, "N_WALL", "round tip", 0.1),
        tip_out_of_wall=photo(0.2, "T_TOP", "tips in front of the wall", 0.1),
        pitch=photo(2.54, "N_WALL", "four in a group", 0.03),
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [0.81, 0], [0.81, 2.95], [0.72, 3.1], [0.53, 3.1], [0.53, 3.8], [0.45, 4.02], [0.28, 4.15], [0, 4.2]],
        c="photo",
        src="N_WALL",
        tol=0.2,
    ),
    material="brass, gold plated",
    colour="#c9a14a",
    finish="gloss gold",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "common spring pin of this size", 0.5)),
    refs=[("N_WALL", "four pins close up"), ("SIDE", "pins on the side boards"), ("D_WALL", "maker's drawing")],
    build=["Turn the profile."],
    unknown=["spring travel"],
)
P.part(
    "corner_spacer",
    "Black corner spacer",
    "other",
    dict(w=est(7.0, "exploded view", 0.8), d=est(7.0, "exploded view", 0.8), h=est(1.6, "exploded view", 0.4)),
    look=dict(type="spacer"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-3.4, -3.4], [1.2, -3.4], [1.2, -1.4], [3.4, -1.4], [3.4, 3.4], [-1.4, 3.4], [-1.4, 1.2], [-3.4, 1.2]],
                holes=[ring(-0.9, -0.9, 2.0, 16)],
                h=1.6,
            )
        ],
        c="est",
        src="X_PO",
        tol=0.8,
    ),
    material="plastic, black",
    colour="#121214",
    finish="matt",
    detail=["Sits on the corner post round the black screw and closes the tops of both magnet pockets."],
    refs=[("X_PO", "at the four corners"), ("X_BU", "at the four corners")],
    build=["Small plate with a hole and two ears."],
    unknown=["exact outline"],
)
P.part(
    "board_spacer",
    "Brass spacer under the silver screw",
    "other",
    dict(dia=est(3.2, "silver pad on the board pictures", 0.6), h=est(2.0, "8 mm screw through board and spacer", 0.8)),
    look=dict(type="spacer"),
    profile=dict(
        kind="solids", solids=[dict(rz=[[0.85, 0], [1.6, 0], [1.6, 2.0], [0.85, 2.0], [0.85, 0]])], c="est", src="G_PO16", tol=0.8
    ),
    material="brass",
    colour="#c9a14a",
    finish="plain",
    refs=[("G_PO16", "four brass spacers in the parts list"), ("BD_PO", "silver pads they stand on")],
    build=["Turn the ring."],
    unknown=["size: no picture shows it"],
)

# ----------------------------------------------------------------------------------------------------------- walls: small pieces
P.part(
    "side_board",
    "Side board (interface board)",
    "other",
    dict(
        w=photo(89.5, "SIDE", "length, scale from the 53.3 mm between the pin groups", 0.8),
        d=photo(1.6, "SIDE", "thickness", 0.2),
        h=photo(13.4, "SIDE", "height", 0.5),
    ),
    look=dict(type="board"),
    dims=dict(slot_w=est(7.4, "middle hole", 0.8), slot_h=est(3.6, "middle hole", 0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[89.5, 1.6, 13.4], at=[0, 0, 0], colour="#1d7a45"),
            dict(box=[7.6, 4.0, 3.8], at=[0, 0, 5.2], cut=True),
            dict(box=[1.2, 4.0, 5.0], at=[-40, 0, -0.5], cut=True),
            dict(box=[1.2, 4.0, 5.0], at=[40, 0, -0.5], cut=True),
            dict(box=[1.2, 4.0, 5.0], at=[-13.3, 0, -0.5], cut=True),
            dict(box=[1.2, 4.0, 5.0], at=[13.3, 0, -0.5], cut=True),
        ]
        + [
            dict(box=[0.9, 0.08, 0.9], at=[g + u, 0.84, 9.0 + v], colour="#c9ccc9", metal=True)
            for g in (-37.9, -15.4, 15.4, 37.9)
            for u in (-0.95, 0.95)
            for v in (0, 1.9)
        ],
        c="photo",
        src="SIDE",
        tol=0.8,
    ),
    material="green circuit board, 1.6 mm",
    colour="#1d7a45",
    finish="solder mask gloss, silver square pads",
    detail=[
        "Stands upright against the inside of the wall, its pins reach through the holes of the case.",
        "Groups of four square pads show through the case as small grey rings.",
    ],
    refs=[("SIDE", "all four boards"), ("X_PB", "in the exploded view"), ("IFACE", "sold as a set of four")],
    build=["Cut the outline with its notches.", "Add pads, pins and the parts behind."],
    unknown=["small parts on the rear side"],
)
P.part(
    "utility_key",
    "Utility button",
    "button",
    dict(
        dia=photo(3.05, "T_FRONT", "round button in the front wall", 0.12),
        h=est(2.4, "from the switch to its face", 0.5),
        protrude=photo(0.4, "T_FRONT", "face in front of the wall", 0.3),
    ),
    look=dict(type="button", style="round"),
    dims=dict(opening_dia=photo(5.1, "T_FRONT", "hole of the case", 0.15)),
    profile=dict(kind="solids", solids=[dict(cyl=[3.05, 2.4], at=[0, 0, 0], bevel=0.15)], c="photo", src="T_FRONT", tol=0.2),
    material="plastic",
    colour="#3a3e42",
    finish="matt",
    detail=["Actuator of a side switch on the main board; it stands in a round dished recess of the front wall."],
    motion=dict(kind="press", axis="y", travel_mm=est(0.3, "small side switch", 0.2)),
    refs=[("T_FRONT", "button in its recess"), ("D_FRONT", "maker's drawing"), ("X_BU", "recess in the front wall")],
    build=["Cylinder with a small bevel."],
    unknown=["travel"],
)
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(w=STD(8.94, "usb_c_receptacle", 0.1), hgt=STD(3.16, "usb_c_receptacle", 0.1), h=STD(7.8, "usb_c_receptacle", 0.4)),
    look=dict(type="socket", style="usb_c"),
    dims=dict(
        opening_w=STD(8.34, "usb_c_receptacle", 0.1),
        opening_h=STD(2.56, "usb_c_receptacle", 0.1),
        tongue_w=STD(6.7, "usb_c_receptacle", 0.1),
        tongue_t=STD(0.7, "usb_c_receptacle", 0.05),
        behind_wall=photo(0.9, "T_REAR", "front edge of the metal shell behind the wall", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[8.94, 3.16, 7.8], r=1.55, at=[0, 0, 0], colour="#b9bcc0", metal=True),
            dict(box=[8.34, 2.56, 5.2], r=1.27, at=[0, 0, 3.0], cut=True),
            dict(box=[6.7, 0.7, 4.4], at=[0, 0, 3.0], colour="#17181a"),
        ],
        c="3p",
        src="std:usb_c_receptacle",
        tol=0.2,
    ),
    material="steel shell, black plastic tongue",
    colour="#b9bcc0",
    finish="bright metal",
    mount="soldered to the main board, sits behind the oval opening of the rear wall",
    standard="usb_c_receptacle",
    refs=[("T_REAR", "socket in the rear wall"), ("N_USB", "recess and plug"), ("BD_PO", "socket on the board")],
    build=["Oval metal shell with a hole and a flat tongue."],
    unknown=["maker of the socket"],
)
foot_xy = (
    arc(-50.0 + 7.6, -50.0 + 7.6, 7.6, 180, 270, 12)
    + arc(-32.27 - 3.875, -50.0 + 3.875, 3.875, -90, 90, 14)
    + arc(-50.0 + 7.75 + 3.85, -50.0 + 7.75 + 3.85, 3.85, 270, 180, 10)
    + arc(-50.0 + 3.875, -32.27 - 3.875, 3.875, 0, 180, 14)
)
fc = -41.135  # middle of the foot's box
P.part(
    "foot",
    "Rubber foot, L-shaped",
    "foot",
    dict(
        w=photo(17.73, "T_BOT", "long side of the L", 0.12),
        d=photo(17.73, "T_BOT", "long side of the L", 0.12),
        h=est(0.8, "0.3 mm stands out of its recess in the floor", 0.4),
    ),
    look=dict(type="foot"),
    dims=dict(
        arm_w=photo(7.75, "T_BOT", "width of an arm", 0.1),
        outer_r=photo(7.6, "T_BOT", "outer corner", 0.3),
        inner_r=photo(3.85, "T_BOT", "inner corner", 0.2),
        end_r=photo(3.88, "T_BOT", "round ends", 0.1),
    ),
    profile=dict(
        kind="solids", solids=[dict(xy=[R2((x - fc, y - fc)) for x, y in foot_xy], h=0.8)], c="photo", src="T_BOT", tol=0.15
    ),
    material="rubber, self-adhesive",
    colour="#3b3e40",
    finish="matt, fine grain, dark grey",
    mount="stuck into a shallow recess of the floor, outer sides 3.1 mm inside the case",
    refs=[("T_BOT", "all four feet"), ("X_VS", "feet in the exploded view of the sister unit")],
    build=["Pull the L outline up, tiny bevel at the lower edge."],
    unknown=["whole thickness"],
)

# --------------------------------------------------------------------------------------------------------------------- label
LW, LD = photo(44.6, "T_BOT", "label", 0.15), photo(33.05, "T_BOT", "label", 0.15)
lab = []  # own frame: x right and y toward the player seen from above; printed on the lower side, so x is mirrored
LCX, LCY = -0.15, -5.5
INK = "#e9ebee"


def ink(x0, y0, x1, y1, r=0.0, colour=INK):
    """a box of ink given as read on the picture from below (x right, y down, label upright)"""
    lab.append(
        dict(
            box=[round(x1 - x0, 3), round(y1 - y0, 3), 0.02],
            r=r,
            at=[round(-((x0 + x1) / 2 - LCX), 3), round((y0 + y1) / 2 - LCY, 3), -0.012],
            colour=colour,
        )
    )


for x0, y0, x1, y1 in (
    (-19.8, -7.55, -11.3, -7.05),
    (-19.8, -3.2, -9.4, -2.7),
    (-19.8, -7.55, -19.3, -2.7),
    (-9.9, -7.55, -9.4, -2.7),
):
    ink(x0, y0, x1, y1)
ink(-6.8, -8.55, 4.2, 2.35)
for x0, y0 in ((-6.4, -8.15), (1.35, -8.15), (-6.4, -0.45)):
    ink(x0, y0, x0 + 2.45, y0 + 2.45, colour="#24272b")
    ink(x0 + 0.38, y0 + 0.38, x0 + 2.07, y0 + 2.07)
    ink(x0 + 0.72, y0 + 0.72, x0 + 1.73, y0 + 1.73, colour="#24272b")
ink(14.75, 6.2, 18.9, 7.2)
P.part(
    "label",
    "Label under the module",
    "label",
    dict(w=LW, d=LD, h=est(0.15, "usual film label", 0.08)),
    look=dict(type="label"),
    dims=dict(
        corner_r=photo(3.4, "T_BOT", "label corners", 0.3),
        x_from_middle=photo(0.15, "T_BOT", "nearly in the middle", 0.15),
        toward_rear=photo(5.5, "T_BOT", "middle of the label behind the middle of the module", 0.15),
    ),
    profile=dict(
        kind="solids", solids=[dict(xy=rr(44.6, 33.05, 3.4), h=0.15, colour="#30343a")] + lab, c="photo", src="T_BOT", tol=0.15
    ),
    material="printed film, dark grey",
    colour="#30343a",
    finish="matt film, white print",
    printed='Read from below with the rear edge up, mm from the middle of the module, x to the right, y down: maker\'s sign and name x -20.0 to 19.2, y -16.85 to -14.05 (leave blank); OSHW frame x -19.8 to -9.4, y -7.55 to -2.7; QR code x -6.8 to 4.2, y -8.55 to 2.35 (white field, dark dots); CE x 5.5 to 12.6, y -3.1 to 1.9; recycling triangle x 14.4 to 19.3, y -8.2 to -3.6; crossed bin x 14.4 to 19.3, y 0.3 to 5.2, bar under it y 6.2 to 7.2; words, white, capitals 1.2 mm high: "Certified / Open-Source / Hardware" from x -20.0, foot lines y 3.3, 5.3, 7.3; "Intech Studio Ltd. / Made in EU" from x -6.5, foot lines y 5.3, 7.3',
    refs=[("T_BOT", "the whole label"), ("G_BU16", "a serial number sticker belongs under it")],
    build=["Rounded film, print the words and signs at their places.", "Leave the maker's sign blank."],
    unknown=["what the QR code says"],
)

# --------------------------------------------------------------------------------------------------------------- light pipes
P.part(
    "light_pipe",
    "Light pipe beside a control",
    "led",
    dict(dia=photo(3.32, "PL_XX", "head seen from above", 0.08), h=photo(0.45, "N_WALL", "dome above the plate", 0.15)),
    look=dict(type="led", style="round", lens_color="#dfe4ea", light="#ffffff"),
    dims=dict(stem_dia=est(3.0, "fits the hole of the plate", 0.2), length_below=est(5.6, "exploded view", 0.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, -5.6],
                    [1.4, -5.6],
                    [1.5, -5.4],
                    [1.5, 0],
                    [1.66, 0],
                    [1.66, 0.12],
                    [1.45, 0.27],
                    [1.0, 0.39],
                    [0.5, 0.44],
                    [0, 0.45],
                ],
                colour="#dfe4ea",
                alpha=0.75,
            )
        ],
        c="photo",
        src="N_WALL",
        tol=0.2,
    ),
    light=dict(colour="any (RGB)", where="the whole dome glows; blue after start"),
    material="clear plastic, slightly milky",
    colour="#dfe4ea",
    finish="gloss dome",
    mount="pushed into the plate from above, its foot ends over an RGB LED on the board",
    refs=[("N_CORN", "domes close up"), ("PL_XX", "all 16 on the plate"), ("X_PO", "whole pipes in the exploded view")],
    build=["Turn the profile, clear material.", "Put a small coloured light under it."],
    unknown=["exact length"],
)
P.part(
    "rgb_led",
    "RGB LED on the board",
    "lamp",
    dict(
        w=est(3.5, "small square LED on the board pictures", 0.6),
        d=est(3.5, "small square LED on the board pictures", 0.6),
        h=est(1.4, "small square LED", 0.5),
    ),
    look=dict(type="lamp"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[3.5, 3.5, 1.4], at=[0, 0, 0], colour="#eceff2"),
            dict(cyl=[2.6, 0.04], at=[0, 0, 1.4], colour="#f6e9a8"),
        ],
        c="est",
        src="BD_BU",
        tol=0.5,
    ),
    light=dict(colour="any (RGB)", where="face"),
    material="white plastic, clear filling",
    colour="#eceff2",
    finish="matt",
    refs=[("BD_BU", "LEDs on the board"), ("X_BU", "LEDs under the keys")],
    build=["Small box with a round window."],
    unknown=["exact type"],
)

# --------------------------------------------------------------------------------------------------------------------- knobs
FACETS = 18


def knob(id, name, rz, pointer, refs, extra, colour_note):
    top = max(z for _, z in rz)
    foot = rz[2][0]
    sol = [dict(rz=rz)]
    if pointer:
        sol += [dict(box=[0.75, 2.6, 0.3], at=[0, -(4.2 - 1.3), round(top - 0.27, 3)], colour="#eef0f2")]
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=photo(2 * foot, "E_WALL" if id == "knob_enc" else "T_LEFT", "widest, at the foot", 0.12),
            h=photo(top, "E_WALL" if id == "knob_enc" else "T_FRONT", "foot to top", 0.2),
            top_dia=photo(8.63, "T_FRONT", "flat top disc", 0.05),
        ),
        look=dict(
            type="knob" if id == "knob_pot" else "encoder",
            style="pointer" if pointer else "plain",
            cap_color="#141416",
            body_color="#141416",
        ),
        dims=dict(
            shoulder_dia=photo(10.08, "T_FRONT", "step under the top disc", 0.1),
            step_h=photo(1.03, "T_FRONT", "top disc above the shoulder", 0.12),
            opening_dia=photo(10.0, "PL_XX", "hole of the plate below", 0.08),
            facets=est(FACETS, "flat facets counted on the close-ups", 2),
            **extra,
        ),
        profile=dict(
            kind="solids",
            solids=sol,
            base="lower rim of the knob, 0.6 mm above the plate",
            c="photo",
            src="E_WALL" if id == "knob_enc" else "T_FRONT",
            tol=0.12,
        ),
        material="plastic, black",
        colour="#141416",
        finish="matt with a leather-like grain on the sides, smooth top disc" + colour_note,
        detail=[
            "Tapered body with flat facets from foot to shoulder, then a 0.7 mm shoulder and a thin round top disc.",
            "Hollow below: ring wall about 1 mm, socket for a 6 mm shaft with a flat.",
        ],
        motion=(
            dict(kind="rotate", axis="z", range_deg=est(280, "usual 9 mm potentiometer", 20))
            if id == "knob_pot"
            else dict(
                kind="rotate",
                axis="z",
                endless=True,
                detents=pub(20, "EN16"),
                push=True,
                push_mm=est(0.5, "encoder with push switch", 0.3),
            )
        ),
        mount="pushed on a 6 mm metal shaft with a flat",
        refs=refs,
        build=["Turn the profile, then flatten the side into facets.", "Add the grain as a bump map."]
        + (["Lay the white pointer into the top disc, flush."] if pointer else []),
        unknown=["depth of the hollow foot"],
    )


rz_pot = [
    [4.9, 0.0],
    [5.9, 0.0],
    [6.05, 0.15],
    [5.95, 1.0],
    [5.62, 6.0],
    [5.42, 8.8],
    [5.2, 13.0],
    [5.05, 16.6],
    [4.95, 16.8],
    [4.45, 16.85],
    [4.315, 16.95],
    [4.315, 17.68],
    [4.17, 17.83],
    [0, 17.83],
    [0, 15.8],
    [3.0, 15.8],
    [3.0, 5.0],
    [4.9, 4.0],
    [4.9, 0.0],
]
rz_enc = [
    [4.9, 0.0],
    [5.95, 0.0],
    [6.1, 0.15],
    [6.05, 1.4],
    [5.83, 3.9],
    [5.45, 7.9],
    [5.25, 11.5],
    [5.1, 14.9],
    [5.02, 16.9],
    [4.95, 17.1],
    [4.45, 17.15],
    [4.315, 17.25],
    [4.315, 18.2],
    [4.17, 18.35],
    [0, 18.35],
    [0, 16.2],
    [3.0, 16.2],
    [3.0, 5.0],
    [4.9, 4.0],
    [4.9, 0.0],
]
knob(
    "knob_pot",
    "Potentiometer knob with a white pointer",
    rz_pot,
    True,
    [("O_KNOB", "close up"), ("KN_P", "from four sides"), ("T_TOP", "from above"), ("KNOBS_P", "sold as a spare part")],
    dict(
        pointer_w=photo(0.75, "T_TOP", "white line", 0.08),
        pointer_len=photo(2.6, "T_TOP", "white line, starts at the rim of the disc", 0.15),
    ),
    "; white pointer line let into the top",
)
knob(
    "knob_enc",
    "Encoder knob without a pointer",
    rz_enc,
    False,
    [
        ("N_CORN", "close up"),
        ("KN_E", "from four sides"),
        ("E_WALL", "straight from the side"),
        ("KNOBS_E", "sold as a spare part"),
    ],
    dict(),
    "",
)
P.part(
    "pot",
    "Potentiometer",
    "other",
    dict(
        w=photo(9.8, "BD_PO", "body", 0.4),
        d=photo(11.4, "BD_PO", "body", 0.6),
        h=photo(20.1, "BD_PO", "board to the tip of the shaft", 0.4),
    ),
    look=dict(type="potentiometer"),
    dims=dict(
        body_h=est(6.8, "body on the board picture", 0.6),
        bushing_dia=STD(7.0, "pot_9mm_m7", 0.1),
        shaft_dia=STD(6.0, "pot_9mm_m7", 0.1),
        flat=est(4.5, "D shaft", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9.8, 11.4, 6.8], at=[0, 0.8, 0], colour="#1a1b1d"),
            dict(cyl=[7.0, 5.0], at=[0, 0, 6.8], bevel=0.3, colour="#2a2c2e", metal=True),
            dict(cyl=[6.0, 8.3], at=[0, 0, 11.8], bevel=0.6, colour="#c3c6ca", metal=True),
            dict(box=[7, 3, 8.0], at=[0, 3.0, 13.0], cut=True),
        ],
        c="photo",
        src="BD_PO",
        tol=0.5,
    ),
    material="black plastic body, metal bushing and shaft",
    colour="#1a1b1d",
    finish="matt body, bright shaft",
    standard="pot_9mm_m7",
    refs=[("BD_PO", "16 on the board"), ("X_PO", "in the exploded view"), ("OFF_P", "shaft without knob")],
    build=["Box, threaded bushing, D shaft."],
    unknown=["maker of the potentiometer"],
)
P.part(
    "encoder",
    "Encoder with push switch",
    "other",
    dict(
        w=photo(11.7, "BD_EN", "body", 0.4),
        d=photo(12.0, "BD_EN", "body", 0.4),
        h=photo(20.1, "BD_EN", "board to the tip of the shaft", 0.4),
    ),
    look=dict(type="encoder_body"),
    dims=dict(
        body_h=photo(6.7, "BD_EN", "body", 0.4),
        bushing_dia=photo(7.0, "BD_EN", "bushing", 0.2),
        shaft_dia=photo(6.0, "BD_EN", "shaft", 0.2),
        flat=est(4.5, "D shaft", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[11.7, 12.0, 6.7], at=[0, 0, 0], colour="#8f9296", metal=True),
            dict(box=[11.9, 9.0, 3.0], at=[0, 0, 0], colour="#1a1b1d"),
            dict(cyl=[7.0, 5.0], at=[0, 0, 6.7], bevel=0.3, colour="#9b9da1", metal=True),
            dict(cyl=[6.0, 8.4], at=[0, 0, 11.7], bevel=0.6, colour="#c3c6ca", metal=True),
            dict(box=[7, 3, 8.0], at=[0, 3.0, 13.0], cut=True),
        ],
        c="photo",
        src="BD_EN",
        tol=0.4,
    ),
    material="metal cover over black plastic, metal bushing and shaft",
    colour="#8f9296",
    finish="bright metal",
    standard="encoder_alps_ec11_vertical",
    motion=dict(kind="rotate", axis="z", endless=True, detents=pub(20, "EN16")),
    refs=[("BD_EN", "16 on the board"), ("X_EN", "in the exploded view"), ("OFF_E", "shaft without knob")],
    build=["Metal box, bushing, D shaft."],
    unknown=["maker of the encoder"],
)

# ---------------------------------------------------------------------------------------------------------------------- keys
KF = 17.85  # foot of the cap
P.part(
    "key_cap",
    "Key cap with a clear dot",
    "button",
    dict(
        w=photo(KF, "T_TOP", "widest, five pictures together", 0.12),
        d=photo(KF, "T_TOP", "widest, five pictures together", 0.12),
        h=photo(4.35, "T_FRONT", "lower rim to the side edges of the upper face", 0.4),
    ),
    look=dict(type="button", style="keycap", cap_color="#17181a", light="#ffffff"),
    dims=dict(
        opening_w=photo(19.0, "PL_PB", "square opening of the plate", 0.12),
        opening_d=photo(19.0, "PL_PB", "square opening of the plate", 0.12),
        face_w=photo(13.65, "T_TOP", "upper face, left to right", 0.12),
        face_d=photo(15.25, "T_TOP", "upper face in the middle, front to rear", 0.15),
        dish=photo(0.8, "T_FRONT", "side edges above the middle of the face", 0.12),
        dot_dia=photo(3.1, "T_TOP", "clear dot", 0.12),
        dot_behind_middle=photo(4.62, "T_TOP", "middle of the dot to the middle of the cap", 0.08),
        foot_corner_r=photo(1.2, "T_TOP", "corners from above", 0.25),
        clear_rim_h=photo(0.6, "B_LOW", "clear inner cap below the black shell", 0.25),
        stem_dia=photo(5.4, "CAP", "round stem below", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0.0, 0.6], [0.0, 2.75], [1.45, 4.1], [2.1, 4.35]], w=KF, d=KF, r=1.2, colour="#17181a"),
            dict(cyl=[72, 22], at=[0, 11, 3.55 + 36], axis=[0, -1, 0], cut=True),
            dict(inset=[[0.35, 0.0], [0.25, 0.65]], w=KF, d=KF, r=1.1, colour="#dfe4ea", alpha=0.6),
            dict(cyl=[3.1, 0.6], at=[0, -4.62, 3.06], colour="#e9ecef"),
            dict(cyl=[5.4, 3.0], at=[0, 0, -2.4], colour="#17181a"),
        ],
        c="photo",
        src="T_TOP",
        tol=0.2,
    ),
    light=dict(colour="any (RGB)", where="the clear dot and the clear rim under the cap"),
    material="plastic, two shots: black shell over a clear inner cap",
    colour="#17181a",
    finish="matt grain on the face, the dot flush and clear",
    detail=[
        "The face is a hollow cylinder: its left and right edges stand higher than the middle.",
        "Four wide bevels round the face, corners rounded.",
        "A clear rim shows below the black shell and lets the light out on all four sides.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=STD(4.0, "keyswitch_cherry_mx", 0.5)),
    mount="cross stem, MX style",
    refs=[
        ("CAP", "top, side and underside"),
        ("B_KEY", "close up with green light"),
        ("B_LOW", "low angle"),
        ("T_TOP", "from above"),
        ("CAPS", "colours sold"),
    ],
    build=[
        "Pull the foot up, draw the sides in to the bevels, scoop the face with a wide cylinder.",
        "Set the clear dot flush.",
        "Add the clear inner cap below.",
    ],
    unknown=["thickness of the shell"],
)
P.part(
    "key_switch",
    "Hall key switch",
    "switch",
    dict(w=STD(15.6, "keyswitch_cherry_mx", 0.3), d=STD(15.6, "keyswitch_cherry_mx", 0.3), h=est(12.0, "housing and stem", 1.0)),
    look=dict(type="switch_body"),
    dims=dict(
        plate_cut=STD(14.0, "keyswitch_cherry_mx", 0.1),
        cross_arm=STD(4.0, "keyswitch_cherry_mx", 0.1),
        cross_w=STD(1.3, "keyswitch_cherry_mx", 0.05),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[13.9, 13.9, 5.0], at=[0, 0, 0], r=0.6, colour="#7fb5a8", alpha=0.8),
            dict(box=[15.6, 15.6, 0.9], at=[0, 0, 5.0], r=0.8, colour="#9fd3c6", alpha=0.85),
            dict(inset=[[0, 0], [0.4, 0.8], [2.3, 5.0]], w=15.0, d=15.0, r=1.2, at=[0, 0, 5.9], colour="#a9dccf", alpha=0.6),
            dict(cyl=[5.6, 1.0], at=[0, 0, 10.6], colour="#bfe8dd"),
            dict(box=[4.0, 1.25, 3.0], at=[0, 0, 11.0], colour="#bfe8dd"),
            dict(box=[1.25, 4.0, 3.0], at=[0, 0, 11.0], colour="#bfe8dd"),
        ],
        c="3p",
        src="std:keyswitch_cherry_mx",
        tol=0.5,
    ),
    material="plastic, clear mint green",
    colour="#9fd3c6",
    finish="gloss, see-through",
    standard="keyswitch_cherry_mx",
    motion=dict(kind="press", axis="z", travel_mm=STD(4.0, "keyswitch_cherry_mx", 0.5)),
    refs=[("X_BU", "16 in the exploded view"), ("BD_BU", "on the board set"), ("OFF_B", "with the caps off")],
    build=["Two-part housing with a cross stem."],
    unknown=["exact housing of this Gateron type"],
)

# -------------------------------------------------------------------------------------------------------------------- faders
cap_side = [
    [0.95, 4.8],
    [3.4, 4.8],
    [4.4, 4.4],
    [5.5, 3.97],
    [6.5, 3.65],
    [7.5, 3.3],
    [8.5, 3.0],
    [9.5, 2.77],
    [10.5, 2.6],
    [11.5, 2.47],
    [12.75, 2.38],
]
half = [[d_, round(z_ - 0.85, 3)] for z_, d_ in cap_side]
outline = (
    [[4.75, 0.0]]
    + half
    + [[0.45, round(12.9 - 0.85, 3)], [0.45, 11.75], [-0.45, 11.75], [-0.45, round(12.9 - 0.85, 3)]]
    + [[-d_, z_] for d_, z_ in reversed(half)]
    + [[-4.75, 0.0]]
)
P.part(
    "fader_cap",
    "Fader cap with a white line",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(11.95, "T_TOP", "left to right", 0.1),
            d=photo(9.7, "E_WALL", "at the foot", 0.12),
            h=photo(12.05, "E_WALL", "foot to top", 0.15),
            color="#141416",
            line=True,
            line_color="#eef0f2",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        top_d=photo(4.76, "E_WALL", "upper face, front to rear", 0.15),
        line_w=photo(0.86, "T_TOP", "white line", 0.05),
        line_len=photo(11.75, "T_TOP", "white line", 0.1),
        gap_below=photo(0.85, "E_WALL", "foot of the cap above the plate", 0.12),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                side=outline,
                w=11.95,
                at=[0, 0, 0],
                colour="#141416",
                within=[
                    dict(
                        pts=[
                            [-5.98, 0],
                            [5.98, 0],
                            [5.98, 3.2],
                            [5.88, 11.8],
                            [5.7, 12.05],
                            [-5.7, 12.05],
                            [-5.88, 11.8],
                            [-5.98, 3.2],
                        ],
                        d=12,
                    )
                ],
            ),
            dict(box=[11.75, 0.86, 0.35], at=[0, 0, 11.65], colour="#eef0f2"),
        ],
        c="photo",
        src="E_WALL",
        tol=0.15,
    ),
    material="plastic, black, white insert",
    colour="#141416",
    finish="matt grain",
    detail=[
        "Seen from the end the sides sweep out in a soft curve to a wide foot with an upright rim.",
        "The white line lies in a groove across the narrow top, a little below the edges.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=pub(30, "PBF4", "PBF4; 60 on the EF44")),
    mount="pushed on the flat metal lever",
    refs=[
        ("E_CAP", "close up"),
        ("T_CAPS", "close up on the PBF4"),
        ("E_WALL", "outline from the end"),
        ("X_PB", "in the exploded view"),
    ],
    build=["Pull the end outline along the width, draw the ends in a touch, set the white line into its groove."],
    unknown=["hollow inside"],
)


def slide(id, name, body, travel, refs, board):
    P.part(
        id,
        name,
        "other",
        dict(
            w=photo(9.0, board, "metal housing", 0.5),
            d=est(body, "metal housing on the board picture", 1.5),
            h=est(16.5, "board to the tip of the lever", 1.0),
        ),
        look=dict(type="slide_pot"),
        dims=dict(
            housing_h=est(6.8, "metal housing", 0.6),
            lever_w=photo(4.0, "E_REAR", "flat metal lever", 0.4),
            lever_t=est(1.2, "flat metal lever", 0.3),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(box=[9.0, body, 6.8], at=[0, 0, 0], colour="#b4b7ba", metal=True),
                dict(box=[2.2, travel + 6, 1.0], at=[0, 0, 6.2], cut=True),
                dict(box=[4.0, 1.2, 10.5], at=[0, 0, 6.0], colour="#c3c6ca", metal=True),
            ],
            c="est",
            src=board,
            tol=1.0,
        ),
        material="steel housing, metal lever",
        colour="#b4b7ba",
        finish="bright metal",
        motion=dict(kind="slide", axis="y", travel_mm=pub(travel, "PBF4" if travel == 30 else "EF44")),
        refs=refs,
        build=["Metal box with a slot, flat lever."],
        unknown=["maker of the fader"],
        standard=None,
    )


slide(
    "slide_30",
    "Slide potentiometer, 30 mm",
    45.0,
    30,
    [("BD_PB", "four on the board"), ("X_PB", "in the exploded view")],
    "BD_PB",
)
slide(
    "slide_60",
    "Slide potentiometer, 60 mm",
    75.0,
    60,
    [("BD_EF", "four on the board"), ("X_EF", "in the exploded view")],
    "BD_EF",
)


# -------------------------------------------------------------------------------------------------------------------- boards
def board(id, name, refs, h=1.6, holes=(), size=99.5):
    c = 5.2
    xy = [
        [size / 2 - c, -size / 2],
        [size / 2, -size / 2 + c],
        [size / 2, size / 2 - c],
        [size / 2 - c, size / 2],
        [-size / 2 + c, size / 2],
        [-size / 2, size / 2 - c],
        [-size / 2, -size / 2 + c],
        [-size / 2 + c, -size / 2],
    ]
    P.part(
        id,
        name,
        "other",
        dict(
            w=est(size, "fits between the side boards", 1.0),
            d=est(size, "fits between the side boards", 1.0),
            h=est(h, "usual circuit board", 0.2),
        ),
        look=dict(type="board"),
        profile=dict(
            kind="solids",
            solids=[
                dict(xy=xy, holes=[ring(sx * 26.65, sy * 26.65, 3.0, 16) for sx in (-1, 1) for sy in (-1, 1)] + list(holes), h=h)
            ],
            c="est",
            src=refs[0][0],
            tol=1.0,
        ),
        material="green circuit board",
        colour="#1d7a45",
        finish="gloss solder mask, white legend, silver pads",
        detail=["Hidden inside; its green shows faintly through the smoky case."],
        refs=refs,
        build=["Plate with cut corners and four screw holes."],
        unknown=["parts and legend on it"],
    )


board("board_po16", "Main board of the PO16", [("BD_PO", "board with 16 potentiometers"), ("X_PO", "exploded view")])
board("board_bu16", "Main board of the BU16", [("BD_BU", "board set"), ("X_BU", "exploded view")])
board("board_en16", "Main board of the EN16", [("BD_EN", "board with 16 encoders"), ("X_EN", "exploded view")])
board("board_pbf4", "Main board of the PBF4", [("BD_PB", "board set"), ("X_PB", "exploded view")])
board("board_ef44", "Main board of the EF44", [("BD_EF", "board"), ("X_EF", "exploded view")])
sw = lambda ys: [rr(14.0, 14.0, 0.4, x, y, 2) for y in ys for x in KEYX]
board(
    "switch_board_bu16",
    "Switch plate board of the BU16",
    [("BD_BU", "upper board with 16 square holes"), ("X_BU", "exploded view")],
    1.6,
    sw(KEYX),
)

# ----------------------------------------------------------------------------------------------------------------- 4. places
ZB = -11.47  # underside of the main board: tops of the four posts
MAIN = round(ZB + 1.6, 2)
for i, k in enumerate(M):
    c = lambda x, y: at(k, x, y)
    x0, y0 = c(0, 0)
    P.place("case", f"{k}.case", photo(x0, "SIZE", "row of modules at 106.6 mm", 0.1), photo(y0, "T_TOP", "", 0.1), FOOT)
    P.place(
        f"plate_{'xx16' if k in ('po16', 'en16') else k}",
        f"{k}.plate",
        photo(x0, "T_TOP", "in the middle of the case", 0.1),
        photo(y0, "T_TOP", "in the middle of the case", 0.1),
        Z(-1.0),
        parent=f"{k}.case",
    )
    P.place(f"board_{k}", f"{k}.board", x0, y0, est(Z(ZB), "rests on the four posts of the case", 0.3), parent=f"{k}.case")
    if k == "bu16":
        P.place(
            "switch_board_bu16", f"{k}.switch_board", x0, y0, est(Z(-4.6), "5 mm above the lower board", 0.6), parent=f"{k}.case"
        )
    n = 0
    for sy in (1, -1):
        for sx in (-1, 1):
            n += 1
            x, y = c(sx * 50.05, sy * 50.05)
            P.place(
                "plate_screw",
                f"{k}.plate_screw_{n}",
                photo(x, "T_TOP", "corner screw", 0.1),
                photo(y, "T_TOP", "corner screw", 0.1),
                Z(-16.0),
                parent=f"{k}.plate",
                axis=(0, 0, 1),
            )
            P.place(
                "corner_spacer",
                f"{k}.corner_spacer_{n}",
                est(x, "round the corner screw", 0.5),
                est(y, "round the corner screw", 0.5),
                Z(-2.65),
                rot={(-1, 1): 0, (1, 1): 90, (1, -1): 180, (-1, -1): 270}[(sx, sy)],
                parent=f"{k}.case",
            )
            P.place(
                "insert",
                f"{k}.insert_{n}",
                photo(x, "T_BOT", "brass ring", 0.15),
                photo(y, "T_BOT", "brass ring", 0.15),
                0.35,
                parent=f"{k}.case",
            )
            x, y = c(sx * 26.65, sy * 26.65)
            P.place(
                "insert",
                f"{k}.insert_{n + 4}",
                photo(x, "T_BOT", "brass ring", 0.1),
                photo(y, "T_BOT", "brass ring", 0.1),
                0.35,
                parent=f"{k}.case",
            )
            P.place(
                "board_spacer",
                f"{k}.board_spacer_{n}",
                photo(x, "T_BOT", "over the post", 0.15),
                photo(y, "T_BOT", "over the post", 0.15),
                Z(MAIN),
                parent=f"{k}.board",
            )
            P.place(
                "board_screw",
                f"{k}.board_screw_{n}",
                photo(x, "T_BOT", "tip in the brass ring", 0.15),
                photo(y, "T_BOT", "tip in the brass ring", 0.15),
                Z(MAIN + 2.0 - 8.0),
                parent=f"{k}.board",
                axis=(0, 0, 1),
            )
            x, y = c(sx * 41.135, sy * 41.135)
            P.place(
                "foot",
                f"{k}.foot_{n}",
                photo(x, "T_BOT", "fitted outline", 0.1),
                photo(y, "T_BOT", "fitted outline", 0.1),
                0.0,
                rot={(-1, 1): 0, (1, 1): 90, (1, -1): 180, (-1, -1): 270}[(sx, sy)],
                parent=f"{k}.case",
            )
    # walls: front, right, rear, left; s counts to the right as seen from outside
    for face, (ax, to) in zip(("front", "right", "rear", "left"), SIDES):
        turn = {"front": 0, "right": 270, "rear": 180, "left": 90}[face]
        bx, by = to(0, 50.95)
        P.place(
            "side_board",
            f"{k}.{face}.side_board",
            est(x0 + bx, "against the inside of the wall", 0.4),
            est(y0 + by, "against the inside of the wall", 0.4),
            Z(-15.6),
            rot=turn,
            parent=f"{k}.case",
        )
        joined = face == "right" and i < 4 or face == "left" and i > 0
        for j, s in enumerate((-MAG, MAG)):
            u, v = to(s, 51.8 if joined else MAGY)
            P.place(
                "magnet",
                f"{k}.{face}.magnet_{j + 1}",
                photo(
                    round(x0 + u, 3),
                    "T_BOT",
                    "gold rod in its slot" + ("; pulled out against the rod of the neighbour" if joined else ""),
                    0.15,
                ),
                photo(round(y0 + v, 3), "T_FRONT", "gold rod in its slot", 0.1),
                Z(-16.0),
                parent=f"{k}.case",
            )
        for j in range(8):
            s = (-26.65 if j < 4 else 26.65) + (j % 4 - 1.5) * 2.54
            u, v = to(s, 53.09 + 0.2 - 4.2)
            P.place(
                "pogo_pin",
                f"{k}.{face}.pin_{j + 1}",
                photo(round(x0 + u, 3), "T_FRONT", "pin axes", 0.05),
                photo(round(y0 + v, 3), "T_FRONT", "pin axes", 0.05),
                photo(Z(-7.45), "T_FRONT", "pin axes, five pictures", 0.06),
                axis=ax,
                parent=f"{k}.{face}.side_board",
            )
    P.place(
        "label",
        f"{k}.label",
        photo(x0 + 0.15, "T_BOT", "", 0.15),
        photo(y0 - 5.5, "T_BOT", "", 0.15),
        est(0.17, "stuck on the floor, print downwards", 0.05),
        parent=f"{k}.case",
    )
    # controls
    sec = k
    P.put(
        "usb_c",
        f"{k}.usb",
        (photo(x0, "T_REAR", "middle of the socket", 0.1), photo(Z(-7.55), "T_REAR", "middle of the socket", 0.3)),
        sec,
        f"USB-C socket of the {NAME[k]}",
        face="rear",
        face_y=round(y0 - CY + 0.9 + 7.8, 2),
    )
    P.put(
        "utility_key",
        f"{k}.utility",
        (photo(x0, "T_FRONT", "middle of the button", 0.1), photo(Z(-7.63), "T_FRONT", "middle of the button", 0.15)),
        sec,
        f"Utility button of the {NAME[k]}",
        face="front",
        face_y=round(y0 + CY + 0.4 - 2.4, 2),
    )
    led = lambda n, X, Y, src, what: (
        P.put(
            "light_pipe",
            f"{k}.light_{n}",
            (photo(c(X, Y)[0], src, "light pipe", 0.08), photo(c(X, Y)[1], src, "light pipe", 0.08)),
            sec,
            what,
        ),
        P.place(
            "rgb_led",
            f"{k}.led_{n}",
            est(c(X, Y)[0], "under its light pipe", 0.5),
            est(c(X, Y)[1], "under its light pipe", 0.5),
            Z(MAIN),
            parent=f"{k}.board",
        ),
    )
    n = 0
    if k in ("po16", "en16"):
        for r, Y in enumerate(reversed(COL)):
            for q, X in enumerate(COL):
                n += 1
                xy = (
                    photo(c(X, Y)[0], "PL_XX", "middle of the plate hole", 0.06),
                    photo(c(X, Y)[1], "PL_XX", "middle of the plate hole", 0.06),
                )
                if k == "po16":
                    P.put("knob_pot", f"po16.knob_{n}", xy, sec, f"Potentiometer {n}", rot_deg=0, z_base=0.6)
                    P.place("pot", f"po16.pot_{n}", xy[0], xy[1], Z(MAIN), parent="po16.board")
                else:
                    P.put("knob_enc", f"en16.encoder_{n}", xy, sec, f"Encoder {n}, turns and presses", z_base=0.6)
                    P.place("encoder", f"en16.encoder_body_{n}", xy[0], xy[1], Z(MAIN), parent="en16.board")
                led(n, X, Y + LED_UP, "PL_XX", f"RGB light behind {'potentiometer' if k == 'po16' else 'encoder'} {n}")
    elif k == "bu16":
        for r, Y in enumerate(reversed(KEYX)):
            for q, X in enumerate(KEYX):
                n += 1
                xy = (
                    photo(c(X, Y)[0], "PL_BU", "middle of the opening", 0.08),
                    photo(c(X, Y)[1], "PL_BU", "middle of the opening", 0.08),
                )
                P.put("key_cap", f"bu16.key_{n}", xy, sec, f"Key {n}")
                P.place(
                    "key_switch",
                    f"bu16.switch_{n}",
                    xy[0],
                    xy[1],
                    est(Z(-9.6), "stem reaches into the cap", 0.8),
                    parent="bu16.switch_board",
                )
                P.place(
                    "rgb_led",
                    f"bu16.led_{n}",
                    est(c(X, Y)[0], "under the dot of the cap", 0.5),
                    est(c(X, Y)[1] - 4.7, "under the dot of the cap", 0.8),
                    Z(MAIN),
                    parent="bu16.board",
                )
    else:
        for q, X in enumerate(COL):
            n = q + 1
            src = "PL_PB" if k == "pbf4" else "PL_EF"
            xy = (
                photo(c(X, 39.975)[0], src, "middle of the plate hole", 0.06),
                photo(c(X, 39.975)[1], src, "middle of the plate hole", 0.06),
            )
            if k == "pbf4":
                P.put("knob_pot", f"pbf4.knob_{n}", xy, sec, f"Potentiometer {n}", rot_deg=0, z_base=0.6)
                P.place("pot", f"pbf4.pot_{n}", xy[0], xy[1], Z(MAIN), parent="pbf4.board")
            else:
                P.put("knob_enc", f"ef44.encoder_{n}", xy, sec, f"Encoder {n}, turns and presses", z_base=0.6)
                P.place("encoder", f"ef44.encoder_body_{n}", xy[0], xy[1], Z(MAIN), parent="ef44.board")
        for q, X in enumerate(COL):
            led(
                q + 1,
                X,
                48.56,
                "PL_PB" if k == "pbf4" else "PL_EF",
                f"RGB light behind {'potentiometer' if k == 'pbf4' else 'encoder'} {q + 1}",
            )
        for q, X in enumerate(COL):
            led(q + 5, X, 25.05 if k == "pbf4" else 29.53, "PL_PB" if k == "pbf4" else "PL_EF", f"RGB light behind fader {q + 1}")
        for q, X in enumerate(COL):
            y0s, y1s, w = (-19.2, 19.1, 2.35) if k == "pbf4" else (-24.13, 44.12, 2.37)
            src = "PL_PB" if k == "pbf4" else "PL_EF"
            mid = (y0s + y1s) / 2
            P.put(
                "fader_cap",
                f"{k}.fader_{q + 1}",
                (photo(c(X, 0)[0], src, "middle of the slot", 0.06), photo(round(CY + mid, 3), src, "drawn at half travel", 0.1)),
                sec,
                f"Fader {q + 1}",
                z_base=0.85,
                travel_mm=30 if k == "pbf4" else 60,
                slot=dict(
                    x=photo(c(X, 0)[0], src, "", 0.06),
                    y0=photo(round(CY + y0s, 3), src, "rear end", 0.1),
                    y1=photo(round(CY + y1s, 3), src, "front end", 0.1),
                    w=photo(w, src, "", 0.05),
                ),
            )
            P.place(
                "slide_30" if k == "pbf4" else "slide_60",
                f"{k}.slide_{q + 1}",
                photo(c(X, 0)[0], src, "under its slot", 0.1),
                est(round(CY + mid, 3), "under the middle of its slot", 0.6),
                Z(MAIN),
                parent=f"{k}.board",
            )
        if k == "pbf4":
            for q, X in enumerate(KEYX):
                xy = (
                    photo(c(X, 0)[0], "PL_PB", "middle of the opening", 0.08),
                    photo(round(CY + 38.85, 3), "PL_PB", "middle of the opening", 0.08),
                )
                P.put("key_cap", f"pbf4.key_{q + 1}", xy, sec, f"Key {q + 1}")
                P.place(
                    "key_switch",
                    f"pbf4.switch_{q + 1}",
                    xy[0],
                    xy[1],
                    est(Z(-9.6), "stem reaches into the cap", 0.8),
                    parent="pbf4.board",
                )
                P.place(
                    "rgb_led",
                    f"pbf4.led_{q + 9}",
                    est(c(X, 0)[0], "under the dot of the cap", 0.5),
                    est(round(CY + 38.85 - 4.7, 3), "under the dot of the cap", 0.8),
                    Z(MAIN),
                    parent="pbf4.board",
                )

# ------------------------------------------------------------------------------------------------------------ 5. proof and words
P.check("module pitch", 106.63, 106.6, "SIZE", 0.3)
P.check("travel of the EF44 faders: slot length less the lever", 68.25 - 2.37 - 5.6, 60, "EF44", 2)
P.check("travel of the PBF4 faders: slot length less the lever", 38.3 - 2.35 - 5.6, 30, "PBF4", 3)
for key, path in (
    ("T_FRONT", "work/cam-t-front.json"),
    ("T_REAR", "work/cam-t-rear.json"),
    ("T_LEFT", "work/cam-t-left.json"),
    ("T_RIGHT", "work/cam-t-right.json"),
    ("O_REND", "work/cam-o-rend.json"),
    ("N_REND", "work/cam-n-rend.json"),
    ("E_REND", "work/cam-e-rend.json"),
    ("E_WALL", "work/cam-e-wall.json"),
):
    if os.path.exists(f"{P.raw}/{path}"):
        P.camera_file(key, path)
P.gaps = [
    "No picture of the right-hand wall was found; the case repeats after a quarter turn (underside picture, empty case), so the right wall is the left one turned.",
    "No drawing with heights or a weight is published; heights come from solved pictures.",
    'The words "hello hacker" on the plate are named in the assembly guides, but their place and size show on no picture.',
    "The serial number sticker is named in the guides and shows on no picture.",
    "Sizes of the parts on the main boards come from the maker's renders and are estimates where they are tagged est.",
]
P.brief = dict(
    summary="Five square modules (106.6 mm pitch) of smoky see-through black plastic with a gloss black, waffled front plate, joined by gold magnet rods and spring pins: 16 knobs, 16 keys, 16 encoders, 4 knobs + 4 faders + 4 keys, 4 encoders + 4 long faders.",
    start_from="Nothing we have; the case, the feet, the walls and the knobs are shared by all five modules.",
    new_shapes=[
        "Faceted slim knob with a thin top disc",
        "Low key cap with a hollow face, a clear dot and a clear rim",
        "Fader cap with swept sides",
        "Case walls with magnet slots and oval pin windows",
    ],
    one_module="Take every piece whose id starts with the module's name and a dot (po16., bu16., en16., pbf4., ef44.). Its own origin is x0, y0 in the table units; subtract x0 from x. Put the magnet rods of a free wall back to 51.55 mm from the middle.",
    row="Left to right PO16, BU16, EN16, PBF4, EF44; rear walls with USB in one line at y = 0.",
)
P.extra["units"] = [
    dict(
        id=k,
        name=NAME[k] + " (Series 3)",
        pieces=f"every id that starts with {k}.",
        x0=round(CX[k] - 53.3, 2),
        y0=0.0,
        w=106.6,
        d=round(float(D), 2),
        h=dict(po16=35.6, bu16=20.5, en16=36.1, pbf4=35.6, ef44=36.1)[k],
    )
    for k in M
]
P.extra["versions"] = [
    dict(
        name="Series 3 (measured here)",
        since="2025",
        look="waffled black plate, metal shafts, magnetic (Hall) keys with black caps and a clear dot, USB-C, smoky see-through case",
        src="SHOP",
    ),
    dict(
        name="Older BU16 with tactile buttons",
        look="16 round flat silicone-like caps (yellowish clear) in round holes instead of keys, the same case and wall layout",
        src="OLD_A",
    ),
    dict(name="Older boards", look="black plastic shafts on the potentiometers and encoders instead of metal ones", src="SHOP"),
    dict(
        name="Coloured BU16 plates",
        look="Avocado, Blueberry, Grape, Icy, Lemon and Strawberry plates, shown with a clear case",
        src="COLPLATE",
    ),
    dict(
        name="Key cap colours",
        look="Default Black, Cream Vanilla, Smoky Quartz, Baby Blue, Neon Orange, Frosted Glass",
        src="CAPS",
    ),
    dict(
        name="Encoder knobs",
        look="sold without a pointer; the shop pictures of one EF44 show knobs with white pointer lines",
        src="E_ANG",
    ),
    dict(name="Fader caps", look="optional larger Mixer Knob caps", src="MIXCAP"),
]
P.play = [
    "Every control can send any MIDI note, control change, key stroke or mouse move: nothing is fixed.",
    "Utility button on the front wall: changes the page of settings.",
    "Lights: RGB, any colour, one beside each control; the keys glow through their dot and rim.",
]

if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
