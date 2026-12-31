"""Yaeltex Turn packet (the custom MIDI controllers of Yaeltex, with the Turn as the unit to build).
Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Heights written as zr(...) were measured from the top of the wooden rim; the kit counts from the desk."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "yaeltex-custom"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ==== 1. SOURCES ===================================================================================================
PH, PG = "photo/yaeltex_", "page/yaeltex_"
P.source("PAGE", PG + "turn.html", title="Maker's product page: Turn")
P.source("PARTS", PG + "parts.html", title="Maker's page: spare parts, codes, prices, how a swap goes")
P.source("SYSTEM", PG + "system.html", title="Maker's page: cases, elements, front panels, Kilomux")
P.source(
    "TOP",
    PH + "Turn_LayFlat_Top.webp",
    title="Turn straight from above, no perspective (maker render, 1080 px)",
    tag="photo",
    tol=0.2,
)
P.source(
    "SIDE",
    PH + "Turn_Lay_Persp_90_right.webp",
    title="Turn from the right, with perspective (maker render, camera solved)",
    tag="photo",
    tol=0.2,
)
P.source(
    "SIDE0",
    PH + "Connector_Panel_Live15_LayFlatSide_Right_1-1.webp",
    title="Right side of the Big case with the connector plate, no perspective (maker render of the LIVE15, same case and plate)",
    tag="photo",
    tol=0.2,
)
P.source(
    "CU120",
    PH + "Turn_LayCU_BCV_120mm_CAM_01_BC_V_CU_120mm.webp",
    title="Turn, close-up of encoders and knobs (maker render, camera solved)",
    tag="photo",
    tol=0.15,
)
P.source(
    "CU200",
    PH + "Turn_LayCU_BCV_200mm_CAM_01_BC_V_CU_200mm.webp",
    title="Turn, close-up of the connector corner (maker render, camera solved)",
    tag="photo",
    tol=0.2,
)
P.source(
    "FR15",
    PH + "Turn_StaHMidBCH_FrontRight_15.webp",
    title="Turn standing, from the front right (maker render)",
    tag="photo",
    tol=0.3,
)
P.source(
    "FL30",
    PH + "Turn_StaHMidBCH_FrontLeft_-30.webp",
    title="Turn standing, from the front left (maker render)",
    tag="photo",
    tol=0.3,
)
P.source("HF0", PH + "Turn_Lay_High_Front_0.webp", title="Turn from the front and above (maker render)", tag="photo", tol=0.3)
P.source(
    "LFR30",
    PH + "Turn_Lay_Low_FrontRight_30.webp",
    title="Turn, low view from the front right (maker render)",
    tag="photo",
    tol=0.4,
)
P.source(
    "RR150",
    PH + "Turn_Lay_Low_RearRight_150.webp",
    title="Turn, low view from the rear right (maker render)",
    tag="photo",
    tol=0.4,
)
P.source("ISO", "drawing/yaeltex_Turn_Iso.webp", title="Turn, dimension drawing of the maker", tag="drw", tol=0.5)
P.source(
    "REAL5",
    "photo/cdm_Turn-5-hardware-example.jpg",
    title="Real Turn, close-up of buttons, knobs and faders, lights on (camera solved)",
    tag="photo",
    tol=0.25,
)
P.source(
    "REAL4", "photo/cdm_Turn-4-hardware-example.jpg", title="Real Turn, encoders and knobs at an angle, lights on", tag="photo"
)
P.source("REAL2", "photo/cdm_Turn-2-hardware-example.jpg", title="Real Turn from above in the dark, lights on", tag="photo")
P.source("MA1", "photo/musicarms_Yaeltex-Turn_01.jpg", title="Real Turn straight from above", tag="photo", tol=0.6)
P.source("MA2", "photo/musicarms_Yaeltex-Turn_02.jpg", title="Real Turn, encoder corner at an angle", tag="photo")
P.source(
    "MA3",
    "photo/musicarms_Yaeltex-Turn_03.jpg",
    title="Older dimension drawing of the maker: 45 cm, 35.5 cm, 3.5 cm case height",
    tag="drw",
)
P.source(
    "MA4",
    "photo/musicarms_Yaeltex-Turn_04.jpg",
    title="Older connector drawing of the maker: DIN MIDI, 5 V 3 A, USB B",
    tag="drw",
)
P.source(
    "SUP1",
    "photo/supabase_Yaeltex_TURN_MIDI_Controller__1___1_.jpg",
    title="Real Turn at an angle, whole unit with the wood",
    tag="photo",
)
P.source("AF", "photo/audiofanzine_yaeltex-turn-325026.jpg", title="Real Turn from above", tag="photo")
P.source("DETENC", "photo/cdm_Detail-Encoders", title="Real encoders close up", tag="photo") if False else None
P.source(
    "BARE",
    PH + "3-SYS-400_Front_Panels3.jpg",
    title="Bare aluminium front panels of the maker, two sheets at an angle (camera solved)",
    tag="photo",
    tol=0.15,
)
F_ = PH + "3-SYS-300_Hw_Element_"
for k, f, t in (
    ("F_ENC", "ENC41V", "encoder board EE-41"),
    ("F_POT", "P41", "potentiometer board PT-41"),
    ("F_FAD", "F41", "fader board FD-41-45"),
    ("F_RB82", "RB82", "button board RB-82M"),
    ("F_RB42", "RB42_1", "button board RB-42"),
):
    P.source(k, F_ + f + ".webm.bin", title=f"Maker's film of the {t}, turning", tag="photo", tol=0.4)
P.source(
    "F_EXP",
    PH + "3-SYS-300_Exploded_KMXV3.webm.bin",
    title="Maker's film: a controller comes apart (panel, boards, Kilomux board, wood frame, base plate)",
    tag="photo",
    tol=2,
)

# ==== 2. BODY ======================================================================================================
W, D = pub(345, "PAGE", "width"), pub(450, "PAGE", "length")
CASE = photo(34.4, "SIDE0", "rim to underside, rows 98.07 to 155.33 at 1.6647 px/mm", 0.15)
FOOT = photo(2.83, "SIDE0", "underside of the wood to the desk, rows 155.33 to 160.05", 0.2)
H = photo(37.23, "SIDE0", "top of the wooden rim above the desk: 2.83 + 34.40", 0.25)
fz = float(H)
zr = lambda v: round(fz + v, 2)  # a height measured from the rim, above the desk
t2 = lambda v, how=None, tol=0.15: photo(v, "TOP", how, tol)
P.identity = dict(
    brand="Yaeltex",
    model="Turn (custom MIDI controllers)",
    maker="Yaeltex, Buenos Aires, Argentina",
    category="custom controller",
    decks=0,
    mixer_channels=8,
    year_released=est(2020, "oldest dated page that shows it is of 2020; the maker gives no launch date", 1),
    status="current: Order now, $1,386, Batch 57, shipping late February 2027 (maker's page, 31 December 2026)",
    colours=["wood, artwork of the surface of Mars"],
    naming="Yaeltex builds custom controllers; the Turn is its ready-made 8-channel model in the Big case, vertical.",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(4.7, "TOP", "circle fitted to three corners: 4.69, 4.59, 4.52; the side view gives 5.0", 0.4),
    published=dict(
        width_mm=pub(345, "PAGE"),
        depth_mm=pub(450, "PAGE"),
        height_mm=pub(58, "PAGE", "the same figure stands on the page of every model"),
        weight_kg=pub(4.5, "PAGE"),
    ),
    measured=dict(
        case_height_mm=CASE,
        overall_height_mm=photo(57.03, "SIDE0+CU120", "desk to the top of the encoder caps", 0.3),
        edge_radius_mm=photo(5.0, "SIDE0", "quarter circle on all outer edges, top and bottom", 0.3),
        top_slope_deg=photo(
            0, "SIDE0", "the rim is level within 0.03 mm over 450 mm: the case is a flat box, it does not lean", 0.02
        ),
        frame_rim_mm=photo(6.95, "TOP", "wood left and right of the panel; 6.6 at the rear, 7.3 at the front", 0.2),
    ),
    feet=dict(count=4, dia_mm=16.1, centres_mm=[[35.0, 25.2], [310.0, 25.2], [35.0, 424.8], [310.0, 424.8]]),
    engine=dict(
        body_color="#cfae86",
        face_color="#cfae86",
        top_color="#8e1a20",
        legend_color="#f0ecec",
        top_roughness=0.45,
        top_metalness=0.1,
    ),
)
P.materials = [
    dict(
        part="case",
        material="solid lenga wood (Patagonian beech)",
        finish="sanded, satin oil or lacquer, grain along the long walls; new renders show pale honey, real units a darker brown",
        color="#cfae86",
        src="SYSTEM",
    ),
    dict(
        part="front panel",
        material="aluminium, 2 mm, laser cut, anodised",
        finish="printed over the whole face with a picture of the surface of Mars, satin",
        color="#8e1a20",
        src="SYSTEM",
    ),
    dict(part="buttons, light pipes", material="silicone rubber, milky", finish="matt", color="#e8e9ea", src="PARTS"),
    dict(
        part="potentiometer knobs",
        material="aluminium, black anodised",
        finish="spun top, two bright lines, broad ribs",
        color="#15151a",
        src="REAL5",
    ),
]
P.specs = dict(
    controls="32 RGB endless encoders with push, 36 potentiometers, 8 faders of 45 mm, 48 RGB mini buttons, 16 long RGB buttons",
    maker_count="the maker writes 124 controls: that leaves out the 16 long mute and select buttons which every picture shows; all together 140",
    power="USB-C, with a second USB-C for extra power",
    midi="USB, 3.5 mm TRS in, out and thru",
    weight_kg=4.5,
    made="by hand in Buenos Aires",
    price_usd=1386,
)
P.io = [
    dict(panel="right", what=w, count=n)
    for w, n in (("USB-C, extra power", 1), ("3.5 mm TRS jack, MIDI THRU, OUT, IN", 3), ("USB-C, USB 2 and USB 1", 2))
]
P.check("ratio of case length to width on the straight top view", 450.46 / 344.92, 450 / 345, "PAGE", 0.5)
P.check("case length on the straight side view, scale from the encoder pitch of 35 mm", 450.0, 450, "PAGE", 0.5)
P.check("overall height, desk to the encoder caps", 57.03, 58, "PAGE", 2)
P.check("case height against the older drawing (3.5 cm)", 34.4, 35, "MA3", 2)


# ==== helpers ======================================================================================================
def rr(w, d, r, cx=0.0, cy=0.0, n=8):
    """rounded rectangle as points, clockwise"""
    out = []
    for x, y, a0 in (
        (w / 2 - r, -d / 2 + r, -90),
        (w / 2 - r, d / 2 - r, 0),
        (-w / 2 + r, d / 2 - r, 90),
        (-w / 2 + r, -d / 2 + r, 180),
    ):
        out += [
            [
                round(cx + x + r * math.cos(math.radians(a0 + 90 * i / n)), 3),
                round(cy + y + r * math.sin(math.radians(a0 + 90 * i / n)), 3),
            ]
            for i in range(n + 1)
        ]
    return out


def polar(r, a):  # degrees clockwise from the rear
    return [round(r * math.sin(math.radians(a)), 3), round(-r * math.cos(math.radians(a)), 3)]


def fluted(r, n, w, depth, first):
    """outline of a round cap with n narrow grooves of width w (mm)"""
    half, out = math.degrees(w / 2 / r), []
    for k in range(n):
        a = first + 360 / n * k
        out += [polar(r, a - half), polar(r - depth, a - half * 0.5), polar(r - depth, a + half * 0.5), polar(r, a + half)]
        step = (360 / n - 2 * half) / 5
        out += [polar(r, a + half + step * i) for i in range(1, 5)]
    return out


def slot_outline(a, r0, r1, w):
    """a radial slot with round ends"""
    pts, c0, c1 = [], r0 + w / 2, r1 - w / 2
    u, n = (math.sin(math.radians(a)), -math.cos(math.radians(a))), (math.cos(math.radians(a)), math.sin(math.radians(a)))
    for c, s in ((c1, 1), (c0, -1)):
        for i in range(7):
            t = math.pi * i / 6
            pts.append(
                [
                    round(c * u[0] + w / 2 * (math.cos(t) * n[0] * s + math.sin(t) * u[0] * s), 3),
                    round(c * u[1] + w / 2 * (math.cos(t) * n[1] * s + math.sin(t) * u[1] * s), 3),
                ]
            )
    return pts


def bar_outline(r0, r1, half, mid=180, n=10):
    """the wide light at the front of the ring: a piece of a ring"""
    return [polar(r1, mid - half + 2 * half * i / n) for i in range(n + 1)] + [
        polar(r0, mid + half - 2 * half * i / n) for i in range(n + 1)
    ]


# ==== 3. CASE ======================================================================================================
R5 = [[5 - 5 * math.sin(math.radians(a)), 5 - 5 * math.cos(math.radians(a))] for a in range(0, 91, 15)]
EDGE = [[round(a, 2), round(b, 2)] for a, b in R5] + [[round(a, 2), round(34.4 - b, 2)] for a, b in reversed(R5)]
WALL = 13.9
P.part(
    "wood_case",
    "Wooden case (frame with recess for the connectors)",
    "chassis",
    dict(w=W, d=D, h=CASE),
    dims=dict(
        edge_r=photo(5.0, "SIDE0", "all outer edges, top and bottom", 0.3),
        rim_side=photo(6.95, "TOP", "wood beside the panel, left and right", 0.2),
        rim_rear=photo(6.6, "TOP", "wood behind the panel", 0.2),
        rim_front=photo(7.3, "TOP", "wood in front of the panel", 0.2),
        window_w=photo(109.6, "SIDE0", "opening in the right wall, y 30.3 to 139.9", 0.3),
        window_hgt=photo(21.9, "SIDE0", "opening in the right wall, 6.06 to 28.0 below the rim", 0.2),
        window_corner_r=photo(5.0, "SIDE0", "corners of the opening", 0.6),
        window_depth=photo(13.9, "CU200", "from the outer face to the black plate", 0.3),
        wall=est(13.9, "the connector plate sits behind the wall, so the wall is about as thick as the recess is deep", 2),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        base="underside of the wood",
        c="photo",
        src="SIDE0+TOP",
        tol=0.3,
        solids=[
            dict(inset=EDGE, w=345, d=450, r=5.0),
            dict(box=[331.7, 437.2, 2.1], r=1.0, at=[0.02, -0.35, 32.35], cut=True),
            dict(box=[345 - 2 * WALL, 450 - 2 * WALL, 40], r=3.0, at=[0, 0, 3.0], cut=True),
            dict(box=[331.7, 437.2, 3.1], r=1.0, at=[0, 0, -0.1], cut=True),
            dict(
                pts=[[round(u, 3), round(v, 3)] for u, v in rr(109.6, 21.9, 5.0, 85.1 - 225, 34.4 - 17.03)],
                d=40,
                at=[172.5, 0, 0],
                turn=90,
                cut=True,
            ),
        ],
    ),
    material="solid lenga wood",
    colour="#cfae86",
    finish="sanded, satin; fine straight grain along the long walls, end grain cut across at the short walls",
    detail=[
        "A flat box: the top does not lean toward the player.",
        "Front, rear and left wall are plain wood. The right wall has the connector recess near the rear and the maker's sign burnt in near the front.",
        "The corner joints show as fine vertical lines on the rear face, 7 mm from the edge.",
        "Every case is built to order: colour runs from pale honey (new maker pictures) to a warm brown (real units).",
    ],
    refs=[
        ("TOP", "outline, rim and corners"),
        ("SIDE0", "height, edge rounding, opening"),
        ("RR150", "rear and right wall"),
        ("FL30", "left wall"),
        ("SUP1", "wood of a real unit"),
    ],
    build=[
        "Box 345 x 450 x 34.4 mm, all outer edges rounded with 5 mm.",
        "Sink the pocket for the 2 mm panel into the top: rim 6.95 mm left and right, 6.6 mm rear, 7.3 mm front.",
        "Hollow it out: walls about 14 mm, open below for the base plate.",
        "Mill the opening for the connector plate through the right wall, y 30.3 to 139.9, corners 5 mm.",
        "Wood texture along the walls, sharp change of the grain at the four corner joints.",
    ],
    unknown=["wall thickness inside", "how the corners are joined"],
)
P.part(
    "front_panel",
    "Front panel (printed cover plate)",
    "plate",
    dict(w=t2(331.1, "x 6.97 to 338.07", 0.2), d=t2(436.6, "y 6.34 to 442.96", 0.2), h=pub(2, "SYSTEM", "2 mm aluminium")),
    dims=dict(
        corner_r=est(0.5, "the corners look sharp on the close-up", 0.5),
        hole_edge_screw=photo(4.4, "BARE", "clear holes for the eight edge screws; 3.9 and 4.5 measured", 0.5),
        hole_fader_screw=photo(3.0, "BARE", "for the fader boards", 0.2),
        hole_button_screw=photo(2.1, "BARE", "for the button boards", 0.2),
        hole_encoder=photo(7.15, "BARE", "for the threaded neck", 0.15),
        light_slot_w=photo(2.02, "BARE", "13 slots round every encoder", 0.1),
        light_slot_len=photo(3.76, "BARE", "with round ends", 0.1),
    ),
    look=dict(type="plate"),
    material="aluminium, 2 mm, laser cut, anodised",
    colour="#8e1a20",
    finish="satin, printed edge to edge",
    printed="whole face: picture of the surface of Mars, dark brown-red at the rear, bright red at the front; see extra.artwork for the colours",
    detail=[
        "Lies level with the wooden rim (within 0.3 mm), with a hairline of shadow all round.",
        "All boards hang on this panel; it lifts off as one piece after eight Torx T10 screws.",
        "White lines, scales and words are printed; the light slots, screw holes and openings are cut.",
    ],
    refs=[
        ("TOP", "outline, print, places"),
        ("CU120", "surface and edge"),
        ("BARE", "bare panels with their holes"),
        ("REAL5", "print on a real unit"),
        ("PARTS", "2 mm anodised aluminium, big size, YTX-PNL-BIG"),
    ],
    maker_part="YTX-PNL-BIG",
    build=[
        "Sheet 331.1 x 436.6 x 2 mm.",
        "Cut the holes and slots listed in extra.panel_holes and the openings of the buttons and faders.",
        "Paint the red artwork, then the three coloured fields, the lines and the words.",
    ],
    unknown=["exact corner radius"],
)
P.part(
    "base_plate",
    "Base plate",
    "panel",
    dict(
        w=est(331, "let into the wood like the front panel; no picture from below was found", 6),
        d=est(436.6, "let into the wood like the front panel", 6),
        h=est(3, "looks like a thin board in the film", 1),
    ),
    look=dict(type="panel"),
    material="white or natural board (est)",
    colour="#d9d4c8",
    finish="matt",
    detail=["A plate of its own that closes the wooden frame from below: it can be seen in the maker's film."],
    refs=[("F_EXP", "white plate below the wooden frame"), ("SYSTEM", "film on the page of the system")],
    build=["Plain sheet, level with the underside of the wood.", "Four rubber feet."],
    unknown=["size, thickness, screws and label: no picture from below exists online"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=photo(16.1, "SIDE0", "upper edge, 16.96 to 33.13 mm from the end", 0.3), h=FOOT),
    dims=dict(bottom_dia=photo(14.4, "SIDE0", "at the desk", 0.3)),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [7.15, 0], [7.75, 0.5], [7.95, 1.2], [8.05, 2.83], [0, 2.83]],
        base="desk",
        c="photo",
        src="SIDE0",
        tol=0.3,
    ),
    material="rubber",
    colour="#0d0d0d",
    finish="matt",
    refs=[("SIDE0", "width and height"), ("SIDE", "both feet of the right side")],
    build=["Revolve the profile."],
)

# ==== 4. SCREWS ====================================================================================================
P.part(
    "screw_panel",
    "Torx screw T10, black, round head",
    "screw",
    dict(dia=photo(5.6, "REAL5", "head", 0.2), h=photo(1.55, "SIDE0", "top of the head above the panel", 0.15)),
    dims=dict(
        recess_dia=photo(2.8, "REAL5", "six-pointed recess", 0.3),
        hole=photo(3.0, "BARE", "fader boards; 4.4 at the edge of the panel", 0.2),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        base="panel",
        c="photo",
        src="REAL5+SIDE0",
        tol=0.2,
        solids=[
            dict(rz=[[0, 0], [2.8, 0], [2.8, 0.55], [2.62, 1.0], [2.15, 1.38], [1.5, 1.55], [0, 1.55]]),
            dict(xy=[polar(1.4 if k % 2 == 0 else 1.05, 30 * k) for k in range(12)], h=2, at=[0, 0, 0.75], cut=True),
        ],
    ),
    material="steel, black",
    colour="#17171a",
    finish="satin black",
    refs=[("REAL5", "head with its recess at the fader"), ("TOP", "places"), ("PARTS", "eight perimeter screws, Torx T10")],
    build=["Revolve the head.", "Cut a six-pointed recess, 0.8 mm deep."],
)
P.part(
    "screw_board",
    "Small screw of the button boards, black",
    "screw",
    dict(dia=photo(3.9, "REAL5", "head", 0.2), h=photo(0.9, "SIDE", "top of the head above the panel", 0.15)),
    dims=dict(recess_dia=photo(1.6, "REAL5", "recess", 0.3), hole=photo(2.1, "BARE", "clear hole", 0.2)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        base="panel",
        c="photo",
        src="REAL5+SIDE",
        tol=0.2,
        solids=[
            dict(rz=[[0, 0], [1.95, 0], [1.95, 0.6], [1.75, 0.82], [1.4, 0.9], [0, 0.9]]),
            dict(xy=[polar(0.8 if k % 2 == 0 else 0.6, 30 * k) for k in range(12)], h=2, at=[0, 0, 0.35], cut=True),
        ],
    ),
    material="steel, black",
    colour="#17171a",
    finish="satin black",
    refs=[("REAL5", "between the buttons"), ("TOP", "places"), ("F_RB82", "five screws of a button board")],
    build=["Revolve the flat head.", "Cut a small six-pointed recess."],
)

# ==== 5. ENCODERS ==================================================================================================
P.part(
    "encoder_cap",
    "Encoder knob, turn and push",
    "encoder",
    dict(dia=photo(12.25, "SIDE0+CU120", "outside of the ribs", 0.2), h=photo(19.8, "SIDE0", "top above the panel", 0.1)),
    dims=dict(
        opening_dia=photo(7.15, "BARE", "hole for the threaded neck", 0.15),
        skirt_gap=photo(3.9, "SIDE0", "lower edge above the panel", 0.15),
        groove_count=photo(12, "CU120+CU200", "grooves at 15, 45, 75 ... degrees", 0),
        groove_w=photo(0.65, "CU120", "about 6 degrees", 0.2),
        groove_depth=photo(0.35, "CU120", "from the rim of the top", 0.15),
    ),
    look=dict(type="encoder", style="fluted rubber no_pointer", cap_color="#3b3b3d", body_color="#141416", ribs=12),
    profile=dict(
        kind="solids",
        base="panel",
        c="photo",
        src="SIDE0+CU120",
        tol=0.15,
        solids=[
            dict(xy=fluted(6.12, 12, 0.65, 0.35, 15), h=14.9, at=[0, 0, 3.9]),
            dict(rz=[[0, 18.8], [6.1, 18.8], [6.0, 19.25], [5.65, 19.6], [5.0, 19.75], [2.5, 19.8], [0, 19.8]], colour="#46474a"),
        ],
    ),
    material="plastic with a soft-touch skin",
    colour="#141416",
    finish="side satin black with 12 fine grooves, top matt dark grey, slightly domed",
    light=None,
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=None,
        push_mm=est(0.5, "usual travel of an encoder with push", 0.3),
        detents=est(24, "usual for this kind of encoder; the maker only says it clicks", 6),
    ),
    mount="push fit on a D-shaft of 6 mm",
    refs=[("CU120", "shape and grooves"), ("SIDE0", "side outline"), ("MA2", "real knobs"), ("F_ENC", "on its board")],
    build=["Extrude the round outline with 12 grooves from 3.9 to 18.8 mm.", "Close it with the rounded top."],
    unknown=["shaft bore"],
)
HEX = [polar(5.77, 60 * k + 30) for k in range(6)]
P.part(
    "encoder_nut",
    "Nut, washer and shaft of the encoder",
    "ring",
    dict(dia=photo(11.4, "SIDE0+CU120", "across the washer", 0.5), h=photo(4.4, "SIDE0", "shaft up to the knob", 0.3)),
    dims=dict(
        nut_across_flats=photo(10.0, "SIDE0", "5.0 to each side", 0.3),
        nut_h=photo(2.1, "SIDE0", "top above the panel", 0.15),
        neck_dia=photo(6.9, "SIDE0", "threaded neck above the nut", 0.3),
        shaft_dia=photo(4.4, "SIDE0", "seen between neck and knob", 0.4),
    ),
    look=dict(type="ring"),
    profile=dict(
        kind="solids",
        base="panel",
        c="photo",
        src="SIDE0+CU120",
        tol=0.3,
        solids=[
            dict(cyl=[11.4, 0.4]),
            dict(xy=HEX, h=1.7, at=[0, 0, 0.4], round=0.25),
            dict(cyl=[6.9, 2.9]),
            dict(cyl=[4.4, 5.0]),
        ],
    ),
    material="steel, nickel plated",
    colour="#c9cbce",
    finish="bright metal",
    refs=[
        ("CU120", "bright nut under every knob"),
        ("SIDE0", "outline between knob and panel"),
        ("PARTS", "nuts and washers, undone with a printed hex key"),
    ],
    build=["Washer, hexagon nut, neck and shaft on one axis."],
)
RING = [round(-135 + 22.5 * k, 1) for k in range(13)]
P.part(
    "encoder_light",
    "Light ring of the encoder (rubber light pipe: 13 dots and 1 bar)",
    "light",
    dict(dia=photo(28.2, "CU120", "outer edge of the dots", 0.2), h=photo(0.42, "SIDE0", "stands above the panel", 0.15)),
    dims=dict(
        dot_count=photo(13, "TOP", "counted", 0),
        dot_pitch_deg=photo(22.5, "CU120", "from -135 to 135 degrees, 0 = toward the rear", 0.2),
        dot_r0=photo(9.95, "CU120", "inner end", 0.1),
        dot_r1=photo(14.1, "CU120", "outer end", 0.1),
        dot_w=photo(2.3, "CU120", "width, round ends; 2.02 in the bare panel", 0.15),
        bar_r0=photo(9.75, "CU120", "inner edge", 0.1),
        bar_r1=photo(14.15, "CU120", "outer edge", 0.1),
        bar_half_deg=photo(27, "CU120", "each side of the middle at the front", 0.7),
    ),
    look=dict(type="led_ring", style="dots with a wide bar at the front"),
    profile=dict(
        kind="solids",
        base="panel",
        c="photo",
        src="CU120",
        tol=0.15,
        solids=[dict(xy=slot_outline(a, 9.95, 14.1, 2.3), h=0.42) for a in RING]
        + [dict(xy=bar_outline(9.75, 14.15, 27), h=0.42, round=0.3)],
    ),
    material="silicone rubber, milky",
    colour="#ecedee",
    finish="matt, glows evenly",
    light=dict(colour="#ecedee", where="each dot by itself and the bar, any RGB colour; the bar belongs to the push switch"),
    refs=[
        ("CU120", "shape"),
        ("BARE", "the slots without the rubber"),
        ("REAL4", "lit"),
        ("MA2", "lit, real unit"),
        ("PARTS", "rubber light pipe sits flat in its bezel"),
    ],
    build=[
        "13 round-ended dots on a circle, one every 22.5 degrees, none at the front.",
        "One bar from 153 to 207 degrees at the front.",
        "Slight glow, colour by state.",
    ],
)


# ==== 6. POTENTIOMETERS ============================================================================================
def pot(id, name, r, n, what, refs, extra_dims, note):
    k = r / 7.6
    foot, band, ring, top = r - 0.4, r - 0.2, r - 0.42, r - 0.75
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=photo(2 * r, "REAL5", "over the ribs", 0.25),
            h=photo(19.5, "REAL5+SIDE", "19.1 to 19.5 on the real unit, 19.77 in the maker's side view", 0.35),
            top_dia=photo(round(2 * top, 1), "REAL5", "dark top inside the bright line", 0.25),
        ),
        dims=dict(
            opening_dia=est(7.15, "same neck as the encoder", 0.5),
            lower_edge=photo(3.0, "REAL5+SIDE", "above the panel", 0.2),
            foot_dia=photo(round(2 * foot, 1), "REAL5", "plain foot from 3.0 to 6.0", 0.25),
            ribs_from=photo(6.0, "REAL5", "ribs start", 0.3),
            ribs_to=photo(17.2, "REAL5", "ribs end", 0.3),
            groove_count=photo(n, "REAL5", what, 1),
            groove_w=photo(0.6, "REAL5", "narrow dark grooves between broad ribs", 0.2),
            ring_h=photo(0.35, "REAL5", "bright cut line round the top", 0.15),
            pointer_w=photo(0.8, "REAL5", "white groove", 0.15),
            pointer_len=photo(round(3.2 * k + 0.4, 1), "REAL5", "from the rim inward", 0.4),
            **extra_dims,
        ),
        look=dict(
            type="knob",
            style="knob_pointer fluted metal",
            cap_color="#1b1b1f",
            body_color="#141418",
            ring_color="#d5d3d0",
            ribs=n,
        ),
        profile=dict(
            kind="solids",
            base="panel",
            c="photo",
            src="REAL5",
            tol=0.3,
            solids=[
                dict(rz=[[0, 3.0], [foot, 3.0], [foot, 6.0], [0, 6.0]]),
                dict(
                    rz=[[foot - 0.05, 3.0], [foot + 0.03, 3.0], [foot + 0.03, 3.3], [foot - 0.05, 3.3], [foot - 0.05, 3.0]],
                    colour="#d5d3d0",
                    metal=True,
                ),
                dict(xy=fluted(r, n, 0.6, 0.35, 180 / n), h=11.2, at=[0, 0, 6.0]),
                dict(rz=[[0, 17.2], [band, 17.2], [band, 18.95], [0, 18.95]]),
                dict(
                    rz=[
                        [band - 0.02, 17.2],
                        [band + 0.02, 17.2],
                        [band + 0.02, 17.35],
                        [band - 0.02, 17.35],
                        [band - 0.02, 17.2],
                    ],
                    colour="#8c8a90",
                    metal=True,
                ),
                dict(rz=[[top, 19.2], [band, 18.95], [ring, 19.25], [top, 19.5], [top, 19.2]], colour="#e2e0dc", metal=True),
                dict(rz=[[0, 18.9], [top, 18.9], [top, 19.48], [0, 19.48]]),
                dict(
                    box=[0.8, round(3.2 * k + 0.4, 1), 0.06],
                    at=[0, round(-(top - (3.2 * k + 0.4) / 2 + 0.2), 2), 19.46],
                    r=0.35,
                    colour="#f2f2f0",
                ),
            ],
        ),
        material="aluminium, black anodised",
        colour="#141418",
        finish="satin black side, fine circular lathe marks on the top, bright line where the edge is cut",
        detail=[note, "White pointer groove on the top, from the bright line inward; it does not run down the side."],
        motion=dict(kind="rotate", axis="z", range_deg=photo(300, "TOP", "scale from -150 to 150 degrees", 5)),
        mount="push fit on the shaft",
        refs=refs,
        build=[
            "Revolve foot, band and top.",
            f"Extrude the ribbed part with {n} narrow grooves from 6.0 to 17.2 mm.",
            "Add the bright line at the top edge and at the foot.",
            "Add the white pointer.",
        ],
        unknown=["shaft bore"],
    )


pot(
    "pot_knob",
    "Potentiometer knob, black aluminium",
    7.6,
    16,
    "one every 22 degrees on the unrolled side",
    [
        ("REAL5", "real knobs beside the buttons"),
        ("CU120", "maker close-up"),
        ("REAL4", "rows of real knobs"),
        ("F_POT", "on its board"),
    ],
    dict(dia_in_maker_render=photo(14.64, "SIDE", "a little thinner than the real one", 0.1)),
    "The maker's current pictures show the same knob 14.6 mm thick.",
)
pot(
    "pot_knob_master",
    "Master knob, black aluminium, large",
    10.35,
    22,
    "one every 16.5 degrees on the unrolled side",
    [
        ("REAL5", "real master knob"),
        ("SUP1", "bigger than its neighbours"),
        ("MA1", "from above"),
        ("SYSTEM", "two cap sizes to choose from"),
    ],
    dict(),
    "Real units carry this larger knob at MASTER, and the printed scale there is larger too (13.0 instead of 11.6 mm). The maker's newest pictures show the small knob.",
)
P.part(
    "pot_nut",
    "Nut and washer of the potentiometer",
    "ring",
    dict(dia=photo(12.0, "CU120+REAL5", "bright ring below the knob", 0.8), h=est(3.2, "neck up to the knob, hidden by it", 0.5)),
    dims=dict(nut_h=photo(2.2, "SIDE", "top above the panel", 0.3), nut_across_flats=est(10.0, "same thread as the encoder", 1)),
    look=dict(type="ring"),
    profile=dict(
        kind="solids",
        base="panel",
        c="photo",
        src="SIDE+REAL5",
        tol=0.5,
        solids=[dict(cyl=[12.0, 0.5]), dict(xy=HEX, h=1.7, at=[0, 0, 0.5], round=0.25), dict(cyl=[6.9, 3.2])],
    ),
    material="steel, nickel plated",
    colour="#c9cbce",
    finish="bright metal",
    refs=[("CU120", "bright edge under the knobs"), ("REAL5", "under a real knob"), ("PARTS", "nuts and washers are reused")],
    build=["Washer, hexagon nut and neck on one axis."],
)

# ==== 7. FADERS ====================================================================================================
SIDE_CAP = [
    [-4.7, 2.8],
    [4.7, 2.8],
    [4.7, 6.0],
    [4.42, 6.5],
    [3.84, 7.57],
    [3.4, 8.62],
    [3.09, 9.67],
    [2.8, 10.73],
    [2.58, 11.78],
    [2.36, 12.83],
    [2.26, 14.0],
    [2.25, 14.95],
    [2.0, 15.2],
]
SIDE_CAP = SIDE_CAP + [[-y, z] for y, z in reversed(SIDE_CAP[2:])]
P.part(
    "fader_cap",
    "Fader cap with white line",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(12.8, "CU120+LFR30", "across", 0.2),
            d=photo(9.4, "SIDE", "at the foot", 0.2),
            h=photo(15.2, "SIDE", "top above the panel", 0.2),
            color="#151517",
            line=True,
            line_color="#f3f3f3",
        )
    ),
    dims=dict(
        top_d=photo(4.5, "SIDE", "flat top", 0.2),
        lower_edge=photo(2.8, "SIDE", "above the panel", 0.3),
        line_w=photo(1.1, "TOP", "white line across the top", 0.2),
        steep_from=photo(6.0, "SIDE", "straight foot, then the sides curve in", 0.3),
    ),
    look=dict(type="channel_fader", style="narrow black cap with white line"),
    profile=dict(
        kind="solids",
        base="panel",
        c="photo",
        src="SIDE",
        tol=0.25,
        solids=[
            dict(side=SIDE_CAP, w=12.8, round=0.3),
            dict(box=[12.4, 1.1, 0.05], at=[0, 0, 15.19], colour="#f3f3f3"),
            dict(box=[1.2, 4.0, 5.0], at=[0, 0, -2.0], colour="#8c8d90", metal=True),
        ],
    ),
    material="plastic",
    colour="#151517",
    finish="satin black",
    detail=[
        "Seen from the end it is a wedge with hollow flanks: straight foot, then both sides curve in to the narrow top.",
        "The white line runs across the top and a little way down both ends.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=pub(45, "PAGE")),
    mount="push fit on a flat metal lever",
    refs=[("SIDE", "side outline"), ("REAL5", "real caps close up"), ("F_FAD", "on its board"), ("LFR30", "at an angle")],
    build=["Extrude the side outline over 12.8 mm.", "Round the edges 0.3 mm.", "Add the white line."],
    unknown=["shape of the hollow below"],
)


# ==== 8. BUTTONS ===================================================================================================
def key(id, name, w, d, r, ow, od, board, count, led):
    P.part(
        id,
        name,
        "button",
        dict(
            w=photo(w, "TOP", "edge to edge", 0.2),
            d=photo(d, "TOP+REAL5", "edge to edge", 0.2),
            h=photo(2.22, "SIDE0", "top above the panel", 0.15),
        ),
        dims=dict(
            opening_w=photo(ow, "REAL5+TOP", "opening in the panel", 0.3),
            opening_d=photo(od, "REAL5+TOP", "opening in the panel", 0.3),
            opening_corner_r=photo(1.0, "REAL5", "corners of the opening", 0.4),
            corner_r=photo(r, "TOP", "from the area of the bright field", 0.3),
            edge_r=photo(0.9, "REAL5", "soft upper edge", 0.3),
            flange_seen=photo(0.7, "REAL5", "the wider foot of the rubber shows in the corners of the opening", 0.3),
        ),
        look=dict(type="button", style="rubber rgb", shape="rect", corner_r=r, cap_color="#dfe0e4"),
        profile=dict(
            kind="solids",
            base="panel",
            c="photo",
            src="TOP+REAL5",
            tol=0.25,
            solids=[
                dict(inset=[[0, 0], [0, 1.25], [0.12, 1.65], [0.42, 1.98], [0.9, 2.15], [1.6, 2.22]], w=w, d=d, r=r),
                dict(inset=[[0, 0], [0, 0.4]], w=ow - 0.3, d=od - 0.3, r=1.2, at=[0, 0, -1.2]),
            ],
        ),
        material="silicone rubber, milky",
        colour="#dfe0e4",
        finish="matt, slightly see-through; lights up as a whole, brightest in the middle",
        light=dict(colour="#dfe0e4", where="the whole key, any RGB colour" + led),
        motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual for rubber keys", 0.5)),
        detail=[f"Part of a rubber mat with {count} keys on the board {board}."],
        refs=[
            ("TOP", "plan"),
            ("REAL5", "real keys, lit and unlit"),
            ("F_RB82" if "small" in id else "F_RB42", "on its board"),
            ("SUP1", "real unit"),
        ],
        build=["Rounded box with a soft upper edge.", "A wider foot below the panel.", "Slight glow, colour by state."],
    )


key("button_small", "Small RGB rubber button", 10.8, 10.8, 1.5, 12.2, 12.2, "RB-82M", 16, "")
key("button_long", "Long RGB rubber button", 28.4, 10.9, 1.95, 30.2, 12.2, "RB-42", 8, "; two lights side by side")

# ==== 9. CONNECTORS AND STATUS LIGHT ===============================================================================
P.part(
    "connector_plate",
    "Connector plate, black with white print",
    "panel",
    dict(
        w=photo(109.4, "SIDE0", "as wide as the opening", 0.4),
        hgt=photo(21.8, "SIDE0", "as high as the opening", 0.3),
        d=est(1.6, "usual thickness of a printed board used as a plate", 0.6),
    ),
    dims=dict(
        corner_r=photo(5.0, "SIDE0", "corners", 0.6),
        behind_wall=photo(13.9, "CU200", "its face behind the outer face of the wood", 0.3),
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="solids", base="back of the plate", c="photo", src="SIDE0", tol=0.4, solids=[dict(xy=rr(109.4, 21.8, 5.0), h=1.6)]
    ),
    material="black sheet or board",
    colour="#121213",
    finish="matt black, white print",
    refs=[("SIDE0", "straight view"), ("CU200", "in its recess"), ("SIDE", "on the Turn itself")],
    build=[
        "Plate with 5 mm corners, 13.9 mm behind the wall.",
        "Three USB-C openings and three round holes.",
        "White words, bracket and hatched frame.",
    ],
    unknown=["whether it reaches further behind the wood"],
)
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(
        w=est(8.94, "shared part: USB-C receptacle", 0.1),
        hgt=est(3.26, "shared part: USB-C receptacle", 0.1),
        protrude=photo(0.3, "CU200", "shell level with the plate", 0.3),
    ),
    dims=dict(seen_w=photo(9.6, "SIDE0", "bright rim", 0.5), seen_hgt=photo(4.0, "SIDE0", "bright rim", 0.5)),
    look=dict(type="socket", style="usb_c"),
    profile=dict(
        kind="solids",
        base="face of the plate",
        c="est",
        src="SIDE0",
        tol=0.3,
        solids=[
            dict(xy=rr(8.94, 3.26, 1.6), holes=[rr(8.34, 2.56, 1.25)], h=0.3),
            dict(xy=rr(8.3, 2.5, 1.2), h=0.05, colour="#050506"),
            dict(box=[6.6, 0.7, 0.2], colour="#1a1a1c"),
        ],
    ),
    standard="usb-c-receptacle",
    material="steel shell",
    colour="#c5c7ca",
    finish="bright metal",
    refs=[("SIDE0", "three of them, straight view"), ("CU200", "at an angle")],
    build=["Take the shared part."],
)
P.part(
    "jack_trs",
    "3.5 mm jack, MIDI",
    "socket",
    dict(dia=photo(8.0, "SIDE0+CU200", "round nut", 0.4), h=photo(2.3, "CU200", "nut and neck in front of the plate", 0.5)),
    dims=dict(hole_dia=est(3.6, "shared part: 3.5 mm jack", 0.1), notch_count=photo(2, "CU200", "slots in the nut", 0)),
    look=dict(type="socket", style="jack_35"),
    profile=dict(
        kind="solids",
        base="face of the plate",
        c="photo",
        src="SIDE0+CU200",
        tol=0.4,
        solids=[
            dict(rz=[[1.8, 0], [4.0, 0], [4.0, 1.7], [3.75, 1.95], [2.9, 1.95], [2.9, 2.3], [1.8, 2.3], [1.8, 0]]),
            dict(cyl=[3.6, 0.1], colour="#060607"),
            dict(box=[9, 0.9, 1.4], at=[0, 0, 1.2], turn=40, cut=True),
        ],
    ),
    standard="jack-3.5mm",
    material="metal, nickel plated",
    colour="#d2d4d6",
    finish="bright metal, nut with slots",
    refs=[("SIDE0", "straight view"), ("CU200", "at an angle, with the slots of the nut")],
    build=["Turned nut with a 3.6 mm hole.", "Two slots in the edge."],
)
P.part(
    "status_light",
    "Status light in the maker's sign",
    "light",
    dict(dia=photo(3.7, "CU120", "glowing dot, x 314.0 to 317.9", 0.4), h=photo(0.4, "CU120", "as the light pipes", 0.2)),
    dims=dict(opening_dia=est(3.8, "the pipe fills its hole", 0.4)),
    look=dict(type="led", style="round", light="#ee7155"),
    material="silicone rubber, milky",
    colour="#ee7155",
    finish="matt, glows orange-red",
    light=dict(colour="#ee7155", where="whole dot"),
    refs=[("CU120", "glowing dot in the sign"), ("CU200", "same dot"), ("TOP", "place")],
    build=["Small round dome."],
)

# ==== 10. PLACES ===================================================================================================
CX, CY = t2(172.52, "middle of the panel", 0.2), t2(224.65, "middle of the panel", 0.2)
P.place("wood_case", "case", W / 2, D / 2, FOOT)
P.place(
    "front_panel",
    "panel",
    CX,
    CY,
    photo(fz - 2, "SIDE0+CU120", "2 mm below the rim: the panel is level with the wood", 0.3),
    parent="case",
)
P.place("base_plate", "case.base", W / 2, D / 2, FOOT, parent="case")
P.place(
    "connector_plate",
    "case.connector_plate",
    photo(331.1 - 1.6, "CU200", "back of the plate; its face is at x 331.1", 0.3),
    photo(85.1, "SIDE0", "middle of the opening", 0.3),
    photo(zr(-17.03), "SIDE0", "middle of the opening", 0.2),
    face="right",
    parent="case",
)
for s, x in (
    ("left", est(35, "mirror of the right side; no picture shows the left feet", 8)),
    ("right", photo(310, "SIDE+SIDE0", "from the perspective of the side view, both feet agree within 2 mm", 4)),
):
    for e, y in (("rear", 25.2), ("front", 424.8)):
        P.place(
            "foot",
            f"case.foot_{e}_{s}",
            x,
            photo(y, "SIDE0", "middle of the foot; the Turn's own side view agrees", 0.4),
            0,
            parent="case",
        )

n = 0
EDGE_SCREWS = [(11, 11), (172.5, 11), (334, 11), (11, 225), (334, 225), (11, 439), (172.5, 439), (334, 439)]
FADER_SCREWS = [(m + s * 64, y) for m in (85, 225) for s in (-1, 1) for y in (375, 425)] + [(85, 400), (225, 400)]
for k, L in (("panel.screw_edge", EDGE_SCREWS), ("panel.screw_fader", FADER_SCREWS)):
    for i, (x, y) in enumerate(L):
        P.place("screw_panel", f"{k}_{i + 1}", t2(x), t2(y), H, face="top", parent="panel")
SMALL = [(m + s * 52.5, 312.5 + q * 8.75) for m in (85, 225) for s in (-1, 1) for q in (-1, 1)] + [(85, 312.5), (225, 312.5)]
SMALL += [(m + s, 347.5) for m in (85, 225) for s in (-60, 0, 60)] + [
    (m + s * 35, 347.5 + q * 10.35) for m in (85, 225) for s in (-1, 1) for q in (-1, 1)
]
SMALL += [(312.5 + s * 8.75, 365 + q * 52.5) for s in (-1, 1) for q in (-1, 1)] + [(312.5, 365)]
for i, (x, y) in enumerate(SMALL):
    P.place("screw_board", f"panel.screw_small_{i + 1}", t2(x), t2(y), H, face="top", parent="panel")

enc = lambda c, r: (round(32.5 + 35 * c, 2), round(32.5 + 35 * r, 2))
for r in range(4):
    for c in range(8):
        x, y = enc(c, r)
        i = f"enc_{r + 1}_{c + 1}"
        P.put(
            "encoder_cap",
            i,
            (t2(x), t2(y)),
            "encoders",
            f"Encoder, row {r + 1}, channel {c + 1}",
            led_ring=dict(
                dots=13,
                first_deg=-135,
                step_deg=22.5,
                r0=9.95,
                r1=14.1,
                w=2.3,
                bar=dict(r0=9.75, r1=14.15, from_deg=153, to_deg=207),
            ),
        )
        P.place("encoder_nut", i + ".nut", t2(x), t2(y), H, parent=i)
        P.place("encoder_light", i + ".light", t2(x), t2(y), H, parent=i)
SCALE = [round(-150 + 30 * k) for k in range(11)]
for r in range(4):
    for c in range(8):
        x, y = 32.5 + 35 * c, 172.5 + 35 * r
        i = f"pot_{r + 1}_{c + 1}"
        P.put(
            "pot_knob",
            i,
            (t2(x), t2(y)),
            "channel knobs",
            f"Knob, row {r + 1}, channel {c + 1}",
            rot_deg=0,
            scale=dict(marks_deg=SCALE, r0=7.5, r1=11.6, line_mm=0.7),
        )
        P.place("pot_nut", i + ".nut", t2(x), t2(y), H, parent=i)
for r, (i, nm, lab) in enumerate(
    (
        ("tempo", "Tempo", "tempo"),
        ("crossfade", "Crossfade a to b", "a b"),
        ("cue", "Cue level", "cue"),
        ("master", "Master level", "master"),
    )
):
    x, y = 312.5, 172.5 + 35 * r
    big = i == "master"
    P.put(
        "pot_knob_master" if big else "pot_knob",
        i,
        (t2(x), t2(y)),
        "global knobs",
        nm,
        label=lab,
        scale=dict(
            marks_deg=[-150, 0, 150] if i == "crossfade" else SCALE, r0=8.8 if big else 7.5, r1=13.0 if big else 11.6, line_mm=0.7
        ),
    )
    P.place("pot_nut", i + ".nut", t2(x), t2(y), H, parent=i)
for c in range(8):
    x = 32.5 + 35 * c
    for q, (i, nm, lab, dx, y) in enumerate(
        (
            ("ab", "Crossfader side a or b", "a / b", -8.75, 303.75),
            ("stop", "Stop clip", "stop", 8.75, 303.75),
            ("arm", "Arm recording", "arm", -8.75, 321.25),
            ("solo", "Cue or solo", "cue / solo", 8.75, 321.25),
        )
    ):
        P.put("button_small", f"ch{c + 1}.{i}", (t2(x + dx), t2(y)), "channel buttons", f"{nm}, channel {c + 1}", label=lab)
    P.put("button_long", f"ch{c + 1}.mute", (t2(x), t2(338.75)), "mute and select", f"Mute, channel {c + 1}", group_label="mute")
    P.put(
        "button_long",
        f"ch{c + 1}.select",
        (t2(x), t2(356.25)),
        "mute and select",
        f"Select, channel {c + 1}",
        group_label="select",
    )
    P.put(
        "fader_cap",
        f"ch{c + 1}.fader",
        (t2(x), t2(400)),
        "faders",
        f"Fader, channel {c + 1}",
        label=str(c + 1),
        slot=dict(x=x, y0=374.95, y1=425.7, w=2.0),
        shown_in_maker_picture_y=[397.0, 400.9, 408.7, 415.6, 418.0, 414.1, 406.6, 399.3][c],
    )
BLOCK = [
    ("clips", "Clips", "clips", 0, 0, "session"),
    ("session", "Session view", "session", 1, 0, "session"),
    ("usr", "Encoder mode: user", "usr", 0, 1, "session"),
    ("trk", "Encoder mode: track", "trk", 1, 1, "session"),
    ("play", "Play", "play", 0, 2, "transport"),
    ("stop", "Stop", "stop", 1, 2, "transport"),
    ("rec", "Record", "rec", 0, 3, "transport"),
    ("overdub", "Overdub", "overdub", 1, 3, "transport"),
    ("loop", "Loop", "loop", 0, 4, "transport"),
    ("tap", "Tap tempo", "tap tempo", 1, 4, "transport"),
    ("nav_left", "Navigate left", None, 0, 5, "navigation"),
    ("nav_right", "Navigate right", None, 1, 5, "navigation"),
    ("free_1", "Free button, no print", None, 0, 6, "navigation"),
    ("nav_up", "Navigate up", None, 1, 6, "navigation"),
    ("free_2", "Free button, no print", None, 0, 7, "navigation"),
    ("nav_down", "Navigate down", None, 1, 7, "navigation"),
]
for i, nm, lab, cx, ry, sec in BLOCK:
    P.put(
        "button_small",
        "block." + i,
        (t2(303.75 + 17.5 * cx), t2(303.75 + 17.5 * ry)),
        sec,
        nm,
        **(dict(label=lab) if lab else {}),
    )
P.put(
    "status_light",
    "status_light",
    (photo(315.95, "CU120", "middle of the glowing dot", 0.3), photo(32.7, "CU120", "middle of the glowing dot", 0.3)),
    "case",
    "Status light",
)
s0 = lambda v, how=None, tol=0.2: photo(v, "SIDE0", how, tol)
for i, nm, y, lab in (
    ("extra_power", "Extra power, USB-C", 127.95, "EXTRA POWER"),
    ("usb_2", "USB 2, USB-C", 58.0, "USB 2"),
    ("usb_1", "USB 1, USB-C (to the computer)", 41.9, "USB 1"),
):
    P.put(
        "usb_c",
        "right." + i,
        (s0(y), s0(zr(-22.4))),
        "connectors",
        nm,
        face="right",
        face_x=331.1,
        label=lab,
        note="on the plate, 13.9 mm behind the wood",
    )
for i, nm, y in (("midi_thru", "MIDI THRU", 109.05), ("midi_out", "MIDI OUT", 93.1), ("midi_in", "MIDI IN", 77.1)):
    P.put(
        "jack_trs",
        "right." + i,
        (s0(y), s0(zr(-20.95))),
        "connectors",
        nm + ", 3.5 mm TRS",
        face="right",
        face_x=331.1,
        label=nm.split()[1],
        note="on the plate, 13.9 mm behind the wood",
    )

# ==== 11. PRINT ====================================================================================================
INK = "#efe9e9"
P.print("printed_fill", [6.97, 6.34, 338.07, 442.96], "TOP", title="artwork: surface of Mars", color="#8e1a20", corner_r=0.5)
P.print("printed_fill", [295.3, 294.8, 338.07, 329.4], "TOP", title="field: grey rock", color="#7f7f7d", corner_r=0.05)
P.print("printed_fill", [295.3, 329.4, 338.07, 383.8], "TOP", title="field: ochre rock", color="#9e7441", corner_r=0.05)
P.print("printed_fill", [295.3, 383.8, 338.07, 399.1], "TOP", title="field: dark grey rock", color="#5c5b59", corner_r=0.05)
P.print(
    "printed_fill",
    [313.0, 399.0, 338.07, 435.3],
    "TOP",
    title="field: dark grey rock, lower part",
    color="#5c5b59",
    corner_r=0.05,
)
for x in range(50, 261, 35):
    P.print("printed_line", None, "TOP", points=[[x + 0.1, 172.2], [x + 0.1, 356.5]], line_mm=0.5, color=INK)
P.print("printed_line", None, "TOP", points=[[295.0, 172.2], [295.0, 398.8]], line_mm=0.5, color=INK)
for r in range(4):
    for c in range(8):
        P.print(
            "printed_ticks",
            None,
            "TOP+CU120",
            centre=[32.5 + 35 * c, 172.5 + 35 * r],
            r0=7.5,
            r1=11.6,
            marks=[[a, 0.7] for a in SCALE],
            color=INK,
        )
for r, marks, r0, r1 in ((0, SCALE, 7.5, 11.6), (1, [-150, 0, 150], 7.5, 11.6), (2, SCALE, 7.5, 11.6), (3, SCALE, 8.8, 13.0)):
    P.print(
        "printed_ticks",
        None,
        "TOP+REAL5",
        centre=[312.5, 172.5 + 35 * r],
        r0=r0,
        r1=r1,
        marks=[[a, 0.7] for a in marks],
        color=INK,
    )
word = lambda t, box, **kw: P.text(t, [round(float(v), 2) for v in box], "TOP+REAL5", color=INK, **kw)
for c in range(8):
    x = 32.5 + 35 * c
    word("a / b", (x - 11.65, 294.8, x - 5.75, 297.1))
    word("stop", (x + 6.0, 294.9, x + 11.65, 297.4))
    word("arm", (x - 11.3, 312.5, x - 6.15, 314.4))
    word("cue / solo", (x + 2.35, 312.3, x + 15.15, 314.45))
    word(str(c + 1), (x - (0.55 if c == 0 else 1.4), 428.35, x + 1.3, 432.3))
    L = [6.0, 5.4, 4.8, 4.15, 3.5, 3.0, 2.4, 1.85, 1.2, 0.65, 0.3]
    P.print(
        "printed_lines",
        None,
        "TOP+REAL5",
        points=[[x + 1.55, round(380.14 + 4.0 * k, 2), round(x + 1.55 + L[k], 2), round(380.14 + 4.0 * k, 2)] for k in range(11)],
        line_mm=0.75,
        color=INK,
        title=f"scale of fader {c + 1}",
    )
word("mute", (9.98, 337.8, 16.66, 340.0))
word("select", (8.93, 355.1, 16.66, 357.45))
word("tempo", (306.75, 184.55, 317.9, 188.1))
word("a", (306.6, 219.1, 308.95, 221.6))
word("b", (316.15, 218.4, 318.45, 221.6))
word("cue", (309.15, 254.65, 315.8, 257.35))
word("master", (304.75, 289.9, 319.75, 293.7))
for t, b in (
    ("clips", (304.4, 295.2, 310.1, 297.6)),
    ("session", (319.2, 295.2, 328.0, 297.2)),
    ("usr", (306.4, 313.0, 310.0, 314.6)),
    ("trk", (324.6, 312.6, 327.8, 314.6)),
    ("encoder", (328.0, 309.9, 337.4, 311.9)),
    ("mode", (331.0, 312.9, 337.4, 315.0)),
    ("play", (305.5, 330.1, 310.2, 332.5)),
    ("stop", (322.7, 329.9, 327.9, 332.2)),
    ("rec", (306.8, 348.0, 310.1, 349.6)),
    ("overdub", (318.3, 347.4, 327.9, 349.5)),
    ("loop", (305.2, 364.9, 310.1, 367.3)),
    ("tap", (323.4, 362.4, 327.7, 364.6)),
    ("tempo", (319.6, 364.6, 327.6, 367.0)),
    ("nav.", (331.5, 408.4, 336.2, 410.0)),
):
    word(t, b)
W3 = "#efeeee"
P.print(
    "printed_icon",
    [295.5, 389.2, 297.6, 393.2],
    "TOP",
    icon="arrow left",
    outline=[[295.5, 391.2], [297.55, 389.15], [297.55, 393.25]],
    color=W3,
)
P.print(
    "printed_icon",
    [327.4, 389.2, 329.7, 393.2],
    "TOP",
    icon="arrow right",
    outline=[[329.65, 391.2], [327.45, 389.1], [327.45, 393.3]],
    color=W3,
)
P.print(
    "printed_icon",
    [319.1, 400.4, 323.2, 402.7],
    "TOP",
    icon="arrow up",
    outline=[[321.15, 400.4], [323.2, 402.65], [319.1, 402.65]],
    color=W3,
)
P.print(
    "printed_icon",
    [319.1, 432.4, 323.2, 434.8],
    "TOP",
    icon="arrow down",
    outline=[[321.15, 434.75], [323.2, 432.4], [319.1, 432.4]],
    color=W3,
)
P.print(
    "printed_line",
    None,
    "TOP",
    points=[[309.8, 391.2], [315.2, 391.2]],
    line_mm=1.75,
    color=W3,
    title="bar between left and right",
)
P.print(
    "printed_line",
    None,
    "TOP",
    points=[[321.15, 414.7], [321.15, 420.4]],
    line_mm=1.75,
    color=W3,
    title="bar between up and down, behind the screw",
)
P.brand([306.8, 23.4, 325.05, 41.55], "TOP+CU120", "maker's sign, white")
P.brand([307.1, 50.05, 312.2, 78.8], "TOP+CU120", "maker's name, white capitals 5.1 mm high, reads downward")
P.brand([315.7, 49.3, 324.15, 82.2], "TOP+CU120", "model name TURN, white capitals 8.4 mm high, reads downward")
# right wall: y from the rear edge, z above the desk; everything lies on the plate at x 331.1
W2 = "#dcdcdc"
plate = lambda t, y, z, w, h=1.6: P.text(
    t,
    [round(y - w / 2, 2), round(zr(z) - h / 2, 2), round(y + w / 2, 2), round(zr(z) + h / 2, 2)],
    "SIDE0+CU200",
    face="right",
    color=W2,
    on_piece="case.connector_plate",
    tol=0.4,
)
plate("EXTRA", 128.6, -14.1, 7.2)
plate("POWER", 128.6, -16.7, 8.4)
plate("MIDI", 93.2, -7.7, 5.0)
plate("THRU", 109.2, -14.1, 5.8)
plate("OUT", 93.6, -14.1, 4.9)
plate("IN", 77.3, -14.1, 2.6)
plate("USB 2", 58.4, -14.1, 6.2)
plate("USB 1", 42.2, -14.1, 6.0)
P.print(
    "printed_path",
    None,
    "SIDE0",
    face="right",
    points=[[109.2, zr(-12.4)], [109.2, zr(-10.3)], [108.4, zr(-9.5)], [77.5, zr(-9.5)], [76.7, zr(-10.3)], [76.7, zr(-12.4)]],
    line_mm=0.8,
    color="#9a9a9a",
    title="bracket under MIDI",
    on_piece="case.connector_plate",
)
hatch = []
for k in range(0, 34):
    y0 = 33.5 + k * 1.2
    a, b = [y0, zr(-28.0)], [y0 + 16.8, zr(-6.1)]
    for lo, hi in ((zr(-28.0), zr(-24.6)), (zr(-10.1), zr(-6.1))):  # the strips below and above the free field
        g = lambda z: y0 - 16.8 + (z - zr(-28.0)) * 16.8 / 21.9 + 0.0
        p, q = g(lo), g(hi)
        if 33.5 <= p and q <= 50.3:
            hatch.append([round(p, 2), round(lo, 2), round(q, 2), round(hi, 2)])
P.print(
    "printed_lines",
    None,
    "SIDE0+CU200",
    face="right",
    points=hatch,
    line_mm=0.55,
    color="#a9a9a9",
    title="hatched frame round USB 1, y 33.5 to 50.3, free field y 37.0 to 47.3",
    on_piece="case.connector_plate",
)
P.brand(
    [400.2, round(zr(-29.9), 2), 424.5, round(zr(-4.8), 2)], "SIDE+LFR30", "maker's sign burnt into the wood, brown", face="right"
)

# ==== 12. EXTRA ====================================================================================================
holes = (
    [dict(what="edge screw", dia=4.4, x=x, y=y) for x, y in EDGE_SCREWS]
    + [dict(what="screw of a fader board", dia=3.0, x=x, y=y) for x, y in FADER_SCREWS]
    + [dict(what="screw of a button board", dia=2.1, x=round(x, 2), y=round(y, 2)) for x, y in SMALL]
)
P.extra["panel_holes"] = dict(
    note="round holes of the front panel; the light slots repeat round every encoder, the openings of buttons and faders stand in assembly.json",
    holes=holes,
    encoder=dict(
        centres=[list(enc(c, r)) for r in range(4) for c in range(8)],
        neck_dia=7.15,
        slots=dict(count=13, first_deg=-135, step_deg=22.5, middle_r=12.01, length=3.76, width=2.02),
        bar=dict(r0=9.9, r1=13.99, half_deg=26.6),
    ),
    source="BARE",
)
P.gaps = [
    "No picture from below was found (maker's pages and films, Audiofanzine, MusicTech, Music Arms, CDM, bonedo, Sound on Sound, Synthtopia): size, screws and label of the base plate are unknown.",
    "The left feet are placed as a mirror of the right ones.",
]
P.brief = dict(
    summary="A flat box of pale solid wood, 345 x 450 mm, with a printed red aluminium panel: four rows of black encoders with white light dots, four rows of black aluminium knobs, milky rubber buttons and eight short faders.",
    start_from="djtechtools-midi-fighter-twister for encoders with a light ring; everything else is new.",
    new_shapes=[
        "Wooden frame with a milled connector recess",
        "Light ring of 13 round-ended dots and one wide bar",
        "Black aluminium knob with 16 broad ribs and a bright cut line",
    ],
)
P.play = [
    "Encoders turn without end and can be pushed; the ring shows the value, the bar the push.",
    "Pots turn 300 degrees.",
    "Faders slide 45 mm.",
    "All buttons light up in any colour.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
