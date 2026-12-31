"""Akai Professional MPC One packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

Scale: the maker's drawing is a true projection. Its scale comes from the flat top face, which is drawn as wide as the published 272 mm; with it
the SD card in the slot is 24.0 mm wide and the hexagon nuts 13.8 mm. The body itself is 275 mm wide, because the edges are rounded by 1.5 mm.
Drawing levels: z of the front drawing + 5.39 and z of the rear drawing + 5.595 are heights above the desk (packet: ZF, ZR)."""

import inspect, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("akai-mpc-one", raw=os.environ.get("RAW", "/home/user/raw/akai-mpc-one"), kit=KIT)
A, B, C = "MPC_Touch-UserGuide-v2.10.pdf", "Studio_mk2_Touch_-_User_Guide_-_v2.pdf", "MPC_Standalone_OS_-_User_Guide_-_v3.11.pdf"
P.source("M26", A, page=26, title="MPC user guide v2.10 p.26: MPC One, top view drawing", tag="drw", tol=0.15)


def words(key, file, page, title):
    P.source(
        key, url=next(q["url"] for q in P.saved if q["file"].endswith(file)) + f"#page={page}", title=title, kind="page"
    )  # a page with words only is no picture


words("M27", A, 27, "MPC user guide v2.10 p.27: what the controls on top do")
words("M28", A, 28, "MPC user guide v2.10 p.28: what the keys do")
P.source("M29", A, page=29, title="MPC user guide v2.10 p.29: MPC One, front and rear view drawings", tag="drw", tol=0.1)
words("M342", A, 342, "MPC user guide v2.10 p.342: specifications, controls and display")
words("M343", A, 343, "MPC user guide v2.10 p.343: specifications, size and weight")
words("S487", C, 487, "MPC standalone guide v3.11 p.487: specifications of the MPC One and MPC One+")
words("S489", C, 489, "MPC standalone guide v3.11 p.489: specifications of the MPC One G2")
P.source("V27", B, page=27, title="MPC user guide v2.15 p.27: the same top drawing for MPC One and MPC One+", tag="drw", tol=0.15)
P.source(
    "V30", B, page=30, title="MPC user guide v2.15 p.30: front and rear drawing for MPC One and MPC One+", tag="drw", tol=0.1
)
P.source(
    "S372",
    C,
    page=372,
    title="MPC standalone guide v3.11 p.372: front and rear drawing for MPC One and MPC One+",
    tag="drw",
    tol=0.1,
)
P.source("S373", C, page=373, title="MPC standalone guide v3.11 p.373: top drawing of the MPC One G2 (2026)", tag="drw", tol=0.15)
P.source(
    "S376", C, page=376, title="MPC standalone guide v3.11 p.376: front drawing of the MPC One G2 (2026)", tag="drw", tol=0.15
)
P.source("S377", C, page=377, title="MPC standalone guide v3.11 p.377: rear drawing of the MPC One G2 (2026)", tag="drw", tol=0.1)


def pic(key, n, title, **k):
    P.source(key, f"static-thomann_{n}_800.jpg", title=title, **k)


pic("BREAR", 15606195, "Shop photo: black MPC One, straight rear view")
pic("BLEFT", 15606200, "Shop photo: black MPC One, left side straight on")
pic("BFRONT", 15606205, "Shop photo: black MPC One, straight front view")
pic("BANGLE", 15606185, "Shop photo: black MPC One under a clear cover, three-quarter view")
pic("BTOP", 15606190, "Shop photo: black MPC One under a clear cover, whole top")
pic("BEDGE", 15324992, "Shop photo: black MPC One, front edge with pads and keys, natural colour")
pic("BKEYS", 15325017, "Shop photo: black MPC One, front right corner with keys, natural colour")
pic("BPADS", 15325002, "Shop photo: black MPC One, pads and lower key rows, natural colour")
pic("BWHOLE", 15324997, "Shop photo: black MPC One, whole top (picture faded by the shop)")
pic("GTOP", 21614900, "Shop photo: MPC One G2, straight top view")
pic("GTOP2", 21674208, "Shop photo: MPC One G2, straight top view, second picture")
pic("GBOT", 21614899, "Shop photo: MPC One G2, straight underside")
pic("GREAR", 21614910, "Shop photo: MPC One G2, straight rear view")
pic("GHIGH", 21614924, "Shop photo: MPC One G2, high front view")
pic("GLEFT", 21614911, "Shop photo: MPC One G2, three-quarter view from the left")
pic("GRIGHT", 21614925, "Shop photo: MPC One G2, three-quarter view from the right")
pic("GBACK", 21614859, "Shop photo: MPC One G2, from behind and above")
pic("GLOW", 21614864, "Shop photo: MPC One G2, low view from the left")
pic("GOFF", 21614880, "Shop photo: MPC One G2 switched off, with its power supply")
pic("GCORNER", 21614870, "Shop photo: MPC One G2, front left corner close up")
pic("GKNOBS", 21614871, "Shop photo: MPC One G2, Q-Link knobs and data dial close up")
pic("GDIAL", 21614885, "Shop photo: MPC One G2, data dial and keys close up")
pic("GPADS", 21614886, "Shop photo: MPC One G2, pads and left key column close up")
pic("GGLASS", 21614869, "Shop photo: MPC One G2, screen edge and pads close up")
P.source(
    "SOS", url="https://www.soundonsound.com/reviews/akai-mpc-one", title="Review of the black MPC One (May 2020)", kind="page"
)
P.source(
    "SPARE",
    url="https://www.mpcstuff.com/akai-mpc-one-mpc-key-61-mpk249-mpk261-mpk88-thick-fat-pads-custom-color",
    title="Spare pad set: fits MPC One, One+, One G2, Key 61, Key 37, MPK249, MPK261, MPK88",
    kind="page",
)
SHOP = "https://www.mpcstuff.com/"
PICS = (
    "https://cdn11.bigcommerce.com/s-dl6a9h3u/images/stencil/"  # the shop's words can be read, its pictures sit on a closed host
)
P.source(
    "PARTS",
    url=SHOP + "mpc-one-stuff/",
    title="Parts shop: list of the single pieces of the MPC One with the maker's part numbers",
    kind="page",
)
P.source(
    "WOOD",
    url=SHOP + "akai-mpc-one-wood-side-panels-walnut-cheek-panels/",
    title="Parts shop: walnut panels that go over the side walls of the MPC One; warns of its sensitive paint coating",
    kind="page",
)
T, K, X, F, R = (
    P.drawing("work/top.json", "M26"),
    P.drawing("work/top-keys.json", "M26"),
    P.drawing("work/top-print.json", "M26"),
    P.drawing("work/front.json", "M29"),
    P.drawing("work/rear.json", "M29"),
)
XR, XF = P.drawing("work/rear-print.json", "M29"), P.drawing("work/front-print.json", "M29")
t26 = lambda v, how, tol=0.15: drw(v, "M26", how, tol)
m29 = lambda v, how, tol=0.1: drw(v, "M29", how, tol)


def place(part, id, x, y, z, face=None, **k):
    if face and "face" in inspect.signature(P.place).parameters:
        k["face"] = face
    return P.place(part, id, x, y, z, **k)


# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = m29(275.0, "outer width; the flat top between the rounded edges is 272.0 = the published width", 0.3), t26(
    274.2, "depth of the top face with its rounded edges", 0.3
)
FOOT = m29(5.39, "underside of the case to the soles of the feet")
CASE = m29(46.81, "lower rim of the cover to the top face")
H = FOOT + CASE
PADH = drw(
    3.96,
    "S376",
    "top of a pad in the front drawing of the G2, which has the same pads (its 1 % vertical stretch taken out); photos of the black unit (BPADS) and of the G2 (GCORNER, GHIGH) agree within 0.15 mm; the older drawing on p.29 shows only 2.70",
    0.15,
)
ZF, ZR = 5.39, 5.595  # what to add to a height read on the front or on the rear drawing
REARY = m29(
    1.42, "the 1.94 mm screw heads of the rear panel stand 0.52 mm out of the rear edge of the cover in the top view", 0.15
)
P.identity = dict(
    brand="Akai Professional",
    model="MPC One",
    maker="inMusic Brands",
    category="pad-controller",
    decks=0,
    mixer_channels=0,
    year_released=tp(2020, "SOS", "review in the issue of May 2020"),
    status="replaced by the MPC One+ (2023) and the MPC One G2 (2026)",
    naming='Show as "in the style of a stand-alone pad sampler"; never as the maker\'s product.',
    colours=[
        "black (2020): this packet",
        "grey (Retro edition)",
        "black with a gold logo (Gold edition)",
        "red (MPC One+, 2023)",
        "blue (MPC One G2, 2026)",
    ],
)
P.extra["variants"] = [
    dict(name="MPC One", year=2020, colour="black #1f1f1e", packet="this one"),
    dict(
        name="MPC One Retro and Gold editions",
        colour="grey; black with a gold logo",
        known="words and shop links only, no picture could be opened",
    ),
    dict(
        name="MPC One+",
        year=2023,
        colour='red; known in words only ("hot red finish"), no picture could be opened, so no colour code is given',
        same="the guides print one set of drawings for both units (V27, V30, S372); size, weight, pads, knobs, buttons and display are the same in the specifications (S487); one spare pad set fits both (SPARE)",
        differs="no network socket at the rear (V30, S372), what fills its place is not known; power supply 12 V 3 A, so the words at the power socket differ; Wi-Fi and Bluetooth; 16 GB of storage (S487)",
    ),
    dict(
        name="MPC One G2",
        year=2026,
        colour="blue, #014987 to #0169ad on the straight top photo (GTOP2)",
        same="body, side walls, screen, pads, keys, knobs, feet, screws, vent, clamp and the remaining sockets: its drawings (S373, S376, S377) and 15 shop photos agree with the MPC One within the tolerances",
        differs="rear: USB type C and one blue USB type A socket, no network socket, no USB type B, MAIN VOL instead of MASTER VOL, 12 V 3.0 A; top: other words on several keys and dark printed fields",
    ),
]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t26(1.5, "corner of the outline, F-number of the body", 0.2),
    published=dict(
        width_mm=pub(272, "M343", "the flat top; the body is 3 mm wider"),
        depth_mm=pub(272, "M343", "the flat top is drawn 271.2 deep"),
        height_mm=pub(
            53, "M343", "desk to the top of the large keys; the pads stand 2.6 and the knobs 14.6 mm higher than these"
        ),
        weight_kg=pub(2.1, "M343"),
    ),
    measured=dict(
        outline_width_at_the_bottom_mm=m29(275.0, "front view"),
        outline_depth_at_the_bottom_mm=t26(274.97, "lower rim, 0.36 mm further back and 0.39 further forward than the top edge"),
        flat_top_width_mm=t26(272.0, "between the rounded edges"),
        flat_top_depth_mm=t26(271.21, "between the rounded edges"),
        edge_round_mm=t26(1.5, "edge and corners of the cover"),
        front_and_rear_lean_mm=t26(0.38, "over 43.8 mm of height: the wall leans in by 0.5 degrees", 0.1),
        desk_to_large_keys_mm=H + m29(1.37, "crest of a large key"),
        desk_to_pads_mm=H + PADH,
        desk_to_knobs_mm=H + m29(15.99, "top of a knob"),
    ),
    feet=dict(count=4, diameter_mm=20.0, centres_mm=[[25, 31], [250, 31], [25, 247], [250, 247]]),
    engine=dict(
        body_color="#1d1d1c",
        face_color="#1d1d1c",
        top_color="#1f1f1e",
        legend_color="#e6e6e6",
        legend_dim_color="#b3323f",
        top_roughness=0.5,
        top_metalness=0.0,
        edge_round_mm=1.5,
    ),
)
P.materials = [
    dict(
        part="cover (top, front and sides)",
        material="plastic (est: no source names it) with a coat of paint (WOOD)",
        finish="fine satin black paint, soft reflections, no visible grain at 2 px per mm",
        color="#1f1f1e",
        src="BKEYS",
    ),
    dict(
        part="bottom and rear panel",
        material="bent sheet metal, 1.2 mm",
        finish="satin black paint",
        color="#232326",
        src="GREAR",
    ),
    dict(part="pads", material="rubber on a clear lower layer", finish="matt", color="#1a1a1b", src="BEDGE"),
    dict(part="keys", material="hard translucent plastic", finish="smooth, half gloss", color="#bfc2c8", src="BKEYS"),
]
P.specs = dict(
    power="power supply 19 V 3.42 A",
    display="7 inch colour touch screen",
    buttons=pub(31, "M342", "velocity-free buttons with red, amber or green light"),
    pads=pub(16, "M342", "velocity- and pressure-sensitive, RGB light"),
    knobs=pub(4, "M342", "touch-sensitive, turn without end"),
    encoder=pub(1, "M342", "turn and push"),
)
P.io = [
    dict(panel="rear", what="main out, 6.35 mm TRS", count=2),
    dict(panel="rear", what="input, 6.35 mm TRS", count=2),
    dict(panel="rear", what="CV/gate out, 3.5 mm, two gates per jack", count=4),
    dict(panel="rear", what="MIDI in and out, 5-pin DIN", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="USB type A", count=1),
    dict(panel="rear", what="network (Link), RJ45", count=1),
    dict(panel="rear", what="DC in 19 V", count=1),
    dict(panel="front", what="SD card slot", count=1),
    dict(panel="front", what="phones, 3.5 mm stereo", count=1),
]
P.check("width of the flat top", 272.0, 272, "M343", 0.5)
P.check("depth of the flat top", 271.21, 272, "M343", 0.5)
P.check("desk to the top of the large keys (published 53 mm and 2.1 inch)", H + 1.37, 53, "M343", 1.5)
P.check("picture area of the screen, width", 151.52, 151, "M342", 0.6)
P.check("picture area of the screen, height", 95.0, 94, "M342", 1.2)
P.check("SD card drawn in the slot (standard width 24.0 mm)", 24.0, 24.0, "M29", 0.5)

# ---- case pieces ---------------------------------------------------------------------------------------------------------
arc = lambda cx, cz, a0, a1, r=1.5, n=5: [
    [
        round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
        round(cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
    ]
    for i in range(n + 1)
]
OUT = arc(1.5, 6.89, 270, 180) + arc(1.5, 50.7, 180, 90) + arc(273.5, 50.7, 90, 0) + arc(273.5, 6.89, 360, 270)
P.part(
    "top_cover",
    "Top cover: flat top face",
    "plate",
    dict(
        w=t26(272.0, "between the rounded edges"),
        d=t26(271.21, "between the rounded edges"),
        h=est(2.0, "the top was not seen from below; taken as thick as the side walls", 1.0),
    ),
    look=dict(type="plate"),
    material="plastic (est: no source names it) with a coat of paint",
    colour="#1f1f1e",
    finish="satin black paint, fine and even; front, sides and top share it",
    detail=[
        "In the real unit this is one moulding with cover_walls: the line where both bodies meet, at the foot of the round edges, must not show.",
        'The surface is painted: a parts shop warns that its "sensitive paint coating" can rub off at the edges of the side walls (WOOD).',
        "Round the data dial it is dished: 39.8 mm wide outside, 29.8 at the hole.",
    ],
    refs=[
        ("M26", "plan with every opening"),
        ("BKEYS", "natural colour"),
        ("GTOP", "straight on"),
        ("WOOD", "words: the case has a sensitive paint coating"),
    ],
    build=[
        "Flat plate, set flush into the walls (cover_walls) and joined with them.",
        "Cut one opening for every pad, key, lamp and knob (opening_ values of each piece) and for the screen.",
        "Dish it round the data dial.",
    ],
    unknown=["thickness", "depth of the dish"],
)
P.part(
    "cover_walls",
    "Top cover: front wall, both side walls and the round edges",
    "chassis",
    dict(w=W, d=t26(274.97, "lower rim"), h=CASE),
    look=dict(type="chassis"),
    dims=dict(
        edge_round=m29(
            1.5,
            "all outer edges and corners, the lower rim too; straight photos of the black unit from the side (BLEFT) and of the G2 from behind (GREAR) show the same round corners",
        ),
        wall_thickness=photo(2.0, "GBOT", "rim seen from below on both sides", 0.4),
        front_wall_thickness=photo(2.4, "GBOT", "rim seen from below", 0.4),
        flange_thickness=photo(1.9, "GBOT", "rim of the two flanges at the rear corners, seen from below", 0.4),
        flange_end_z=photo(
            6.67,
            "GREAR",
            "sharp lower edge of both flanges above the desk: 1.04 and 1.12 mm above the underside of the sheet; the drawing lets them run down to the rim",
            0.2,
        ),
        rear_opening_x0=m29(9.96, "edge of the opening for the rear panel"),
        rear_opening_x1=m29(265.04, "edge of the opening for the rear panel"),
        rear_opening_top_z=m29(42.5, "rear view") + ZR,
        lean_front_and_rear=t26(0.38, "the front and rear faces lean in by this over 43.8 mm", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="front_outline: the cover from the front, x from the left edge, z above its own lower rim (which is 5.39 mm above the desk)",
        front_outline=[[x, round(z - 5.39, 2)] for x, z in OUT],
        c="drw",
        src="M29",
        tol=0.1,
    ),
    material="plastic (est: no source names it) with a coat of paint",
    colour="#1f1f1e",
    finish="satin black paint, fine and even; front, sides and top share it",
    detail=[
        "One moulding with top_cover, described as a second body because the flat top carries all openings and printing.",
        "The top runs over 1.5 mm round edges into the front wall. Along each side wall a fine dark line, about 0.4 mm wide, runs where the round edges end: 50.5 mm above the desk and, at the front corner, at y 273: the side wall inside it is a separate panel or a step in the moulding (side_grille).",
        "At the rear it turns 9.6 to 10 mm round both corners; between these flanges and under a 5 mm high upper lip lies the opening for the metal rear panel. Both flanges end 1.3 mm above the lower rim; under them one sees the dark edge of the bottom sheet (GREAR; the black unit shows the same small nick beside the rim).",
        "The rear edge of the top is drawn at y 0; the lower rim reaches y -0.36.",
    ],
    refs=[
        ("M26", "plan"),
        ("M29", "front and rear outline"),
        ("BKEYS", "round front edge and corner, natural colour"),
        ("GBOT", "walls and rear flanges from below"),
        ("GCORNER", "front left corner close up"),
    ],
    build=[
        "Box 275.0 x 274.97 x 46.81 with 1.5 mm round edges at the top, at the four corners and along the lower rim, open at the bottom and at the rear, and with a window in each side wall for side_grille.",
        "Front and rear wall lean in by 0.38 mm toward the top.",
        "Card slot with its finger scoop and the hole for the phones jack in the front wall.",
        "Fine dark line 0.4 mm wide along the upper edge and the front corner of both side walls (line_ values of side_grille).",
    ],
    unknown=[
        "whether each side wall is its own panel",
        "ribs and screw posts inside",
        "draft of the side walls: the front drawing shows them upright, the rear drawing leaning by 0.38 mm, the straight photos of the black unit by less than 0.1 mm",
    ],
)
P.part(
    "bottom_panel",
    "Bottom and rear panel, one bent metal sheet",
    "chassis",
    dict(
        w=m29(270.6, "x 2.2 to 272.8"),
        d=m29(270.88, "y 1.42 to 272.3", 0.3),
        h=m29(42.2, "underside of the sheet to the upper edge of the rear panel"),
    ),
    look=dict(type="chassis"),
    dims=dict(
        sheet_thickness=m29(1.2, "edge of the sheet in the front view"),
        rear_panel_w=m29(254.02, "x 10.49 to 264.51"),
        rear_panel_x0=m29(10.49, "rear view"),
        rear_panel_x1=m29(264.51, "rear view"),
        rear_panel_top_z=m29(42.0, "rear view") + ZR,
        rear_panel_corner_r=m29(3.0, "upper corners"),
        rear_panel_set_back=REARY,
        gap_to_cover=m29(0.53, "all round the rear panel"),
        underside_above_desk=m29(0.2, "the sheet lies 0.2 mm above the rim of the cover") + ZF,
        bend_relief_slot_w=photo(1.2, "GBOT", "slot at each end of the bend", 0.3),
        bend_relief_slot_l=photo(1.8, "GBOT", "from the rear edge of the sheet toward the player", 0.5),
        rear_edge_beside_the_bend=photo(1.65, "GBOT", "y of the sheet where it lies behind the two flanges of the cover", 0.4),
    ),
    profile=dict(
        kind="section_yz",
        what="cut through the middle: y from the rear edge of the top face, z above the desk",
        section_yz=[[1.42, 5.59], [272.3, 5.59], [272.3, 6.79], [2.62, 6.79], [2.62, 47.6], [1.42, 47.6]],
        c="drw",
        src="M29",
        tol=0.3,
    ),
    material="sheet steel or aluminium (est: the pictures show thin bent metal, not which one)",
    colour="#232326",
    finish="satin black paint",
    detail=[
        "Flat plate under the whole unit and the rear panel are one sheet with a sharp bend at the rear lower edge.",
        "It is set 0.2 mm inside the rim of the cover, so the rim makes a thin shadow line all round.",
        "The rear panel lies 1.4 mm deeper than the rear edge of the cover.",
    ],
    refs=[
        ("GBOT", "whole underside"),
        ("GREAR", "rear panel straight on"),
        ("BREAR", "rear panel of the black unit"),
        ("M29", "rear outline and sheet edge"),
    ],
    build=[
        "Bend the section_yz outline and pull it along x: 270.6 mm for the bottom, 254.0 mm for the rear panel.",
        "Round the upper corners of the rear panel by 3 mm.",
        "Cut the sockets, the vent and the screw holes.",
    ],
    unknown=["which metal", "embossed ribs or threads inside"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=photo(20.0, "GBOT", "outline on the straight underside picture", 0.4), h=FOOT + 0.2),
    look=dict(type="foot"),
    dims=dict(
        body_h=m29(4.39, "body without the soles", 0.15),
        lower_edge_r=m29(1.0, "round lower edge of the body", 0.2),
        sole_h=m29(1.2, "four soles under the body", 0.15),
        sole_count=photo(4, "GBOT", "counted", 0),
        sole_inner_r=photo(5.5, "GBOT", "fitted on all four feet: 5.4 to 5.6", 0.3),
        sole_outer_r=photo(8.5, "GBOT", "fitted on all four feet: 8.4 to 8.6", 0.3),
        sole_width_deg=photo(63, "GBOT", "angle that one sole covers, its ends are round", 4),
        sole_turn_deg=photo(
            51.5,
            "GBOT",
            "middle of a sole, from the line to the left edge toward the player, seen from above; the others follow every 90 degrees; the same on all four feet",
            2,
        ),
        screw_well_dia=photo(8.2, "GBOT", "dark round well round the screw", 0.6),
        screw_head_dia=photo(4.3, "GBOT", "cross-head screw sunk in the middle", 0.4),
    ),
    profile=dict(
        kind="revolve",
        rz=[[9.0, 1.2], [9.71, 1.49], [10.0, 2.2], [10.0, 5.59]],
        base="desk; the soles fill the space from 0 to 1.2 mm",
        c="drw",
        src="M29",
        tol=0.2,
    ),
    material="rubber",
    colour="#0e0e0f",
    finish="matt",
    detail=[
        "Round body with a soft lower edge and a sunk screw in the middle.",
        "Four kidney-shaped soles stand 1.2 mm out of its underside, evenly round the screw; all four feet are turned alike.",
    ],
    refs=[("GBOT", "all four feet from below"), ("M29", "feet in the front and rear view"), ("BLEFT", "feet from the side")],
    build=[
        "Revolve the profile.",
        "Add four soles 1.2 mm high: arcs from r 5.5 to 8.5, 63 degrees long with round ends, 90 degrees apart.",
        "Sink a 4.3 mm screw head into the middle.",
    ],
)

# ---- screen --------------------------------------------------------------------------------------------------------------
P.part(
    "screen",
    "Touch screen glass",
    "display",
    dict(
        w=t26(175.58, "edge of the glass"),
        d=t26(110.35, "edge of the glass"),
        h=est(0.0, "the glass looks flush with the top face on every picture", 0.3),
    ),
    look=dict(type="display", style="lcd", screen=dict(x=93.95, y=75.63, w=151.52, d=95.0), accent="#d33a44"),
    dims=dict(
        opening_w=T["F846"].w,
        opening_d=T["F846"].h,
        opening_corner_r=t26(1.05, "F846.r"),
        glass_corner_r=t26(1.0, "corner of the glass"),
        edge_bevel=t26(0.15, "fine line inside the edge"),
        window_w=K["window"].w,
        window_d=K["window"].h,
        window_x=K["window"].x,
        window_y=K["window"].y,
        published_window_w=pub(151, "M342", "display 151 x 94 mm"),
        published_window_d=pub(94, "M342", "display 151 x 94 mm"),
        diagonal=pub(177.8, "M342", "7.0 inch"),
        glass_thickness=est(1.1, "usual cover glass of a 7 inch touch screen", 0.5),
    ),
    material="glass, printed black behind the border",
    colour="#08090a",
    finish="high gloss; off it is one black mirror, the picture area is not visible",
    light=dict(where="picture area only", note="show our own generic picture, never the maker's screen"),
    refs=[
        ("M26", "opening, glass and picture area"),
        ("GTOP", "straight on, switched on"),
        ("GGLASS", "edge of the glass close up"),
        ("BTOP", "black unit"),
    ],
    build=[
        "Cut the opening in the cover.",
        "Glass plate with a 0.15 mm bevel, 0.35 mm gap all round, flush with the top.",
        "Emissive picture area behind it.",
    ],
    unknown=["thickness of the glass"],
)


# ---- pads and keys -------------------------------------------------------------------------------------------------------
def key(id, name, like, h, crest, wall, crown, edge_r, colour, look_colour, finish, refs, detail=(), travel=0.5, **kw):
    a, b = K[f"{like}.opening"], K[f"{like}.base"]
    tw, td = (
        (K[f"{like}.top"].w, K[f"{like}.top"].h)
        if f"{like}.top" in K.F
        else (t26(12.28, "inner lines of the key"), t26(9.38, "inner lines of the key"))
    )
    P.part(
        id,
        name,
        "button",
        dict(w=b.w, d=b.h, h=m29(crest, "front view, highest line"), corner_r=b.r),
        look=dict(type="button", style="rect", cap_color=look_colour, hole=dict(w=plain(a.w), d=plain(a.h))),
        dims=dict(
            opening_w=a.w,
            opening_d=a.h,
            opening_corner_r=a.r,
            top_w=tw,
            top_d=td,
            edge_h=m29(h, "front view, height of the front and rear edge of the top"),
            wall_h=m29(wall, "front view, end of the upright wall"),
            top_bevel=m29(edge_r, "front view, round upper edge"),
            crown=m29(crown, "the top is higher in its middle line than at its front and rear edge"),
        ),
        profile=dict(
            kind="outline_xz",
            what="key seen from the front: x from its centre, z above the top face",
            pts=[
                [-float(b.w) / 2, 0],
                [-float(b.w) / 2, wall],
                [-float(tw) / 2, crest],
                [float(tw) / 2, crest],
                [float(b.w) / 2, wall],
                [float(b.w) / 2, 0],
            ],
            c="drw",
            src="M29",
            tol=0.15,
        ),
        material="hard translucent plastic",
        colour=colour,
        finish=finish,
        detail=["Tile with a barrel-shaped top: bent from front to rear, straight from left to right.", *detail],
        light=dict(where="the whole cap glows", states=["red", "amber", "green"], src="M342"),
        motion=dict(kind="press", axis="z", travel_mm=est(travel, "short click of a tact switch", 0.3)),
        refs=refs,
        build=[
            "Rounded box with the base size, upright to wall_h.",
            "Round the upper edge (top_bevel) and bend the top by crown along the depth.",
            "Opening in the cover 0.5 mm larger on every side.",
        ],
        **kw,
    )


SMALL, LARGE = (1.03, 1.24, 0.64, 0.21, 0.4), (1.19, 1.37, 0.70, 0.18, 0.5)
OFF = "Off, the cap is milky light grey, a little darker toward its edges."
TRY = "Height tested on photos with a solved camera: "
key(
    "key_small",
    "Small key, light grey",
    "full_level",
    *SMALL,
    "#bfc2c8 in good light, #757e84 in the shade",
    "#aeb2b8",
    "smooth, half gloss",
    [
        ("M26", "plan, three outlines"),
        ("M29", "height in the front view"),
        ("BKEYS", "keys of the black unit, natural colour"),
        ("GKNOBS", "small keys close up"),
        ("PARTS", 'listed as "Button, Clear, Small Rectangle", part number 1APT15106301'),
    ],
    [
        OFF,
        'The parts shop calls it "clear": the plastic itself is not grey, the grey is most likely what shows through it.',
        TRY + "five keys of the black unit (BKEYS) differ from the drawing by 0.01 mm on average, 0.15 mm at most.",
    ],
    maker_part="1APT15106301",
)
key(
    "key_small_dark",
    "Small key, blue-grey (Q-LINK)",
    "q_link",
    *SMALL,
    "#606a70",
    "#606a70",
    "smooth, half gloss",
    [
        ("M26", "plan"),
        ("BTOP", "darker than the other small keys"),
        ("GKNOBS", "the key under the first knob"),
        ("PARTS", 'listed as "Button, Small, Q-Link, Grey", part number 1APT15106344'),
    ],
    ["Same shape as key_small, darker blue-grey plastic."],
    same_as="key_small",
    maker_part="1APT15106344",
)
key(
    "key_large",
    "Large key, light grey",
    "step_seq",
    *LARGE,
    "#bfc2c8 in good light, #757e84 in the shade",
    "#aeb2b8",
    "smooth, half gloss",
    [
        ("M26", "plan, three outlines"),
        ("M29", "height in the front view"),
        ("BKEYS", "NOTE REPEAT and the mode keys, natural colour"),
        ("GDIAL", "large keys close up"),
    ],
    [OFF, TRY + "the drawn height fits within 0.15 mm."],
)
key(
    "key_large_red",
    "Large key, red (REC, OVER DUB)",
    "rec",
    *LARGE,
    "#a92a31",
    "#a92a31",
    "smooth, half gloss",
    [
        ("M26", "plan"),
        ("BKEYS", "both red keys, natural colour"),
        ("BEDGE", "red keys from the front"),
        ("PARTS", 'listed as "Button, Rec/Over-Dub, Red", part number 1APT15106343'),
    ],
    ["Same shape as key_large in red plastic."],
    same_as="key_large",
    maker_part="1APT15106343",
)
key(
    "key_large_dark",
    "Large key, blue-grey (STOP, PLAY, PLAY START)",
    "stop",
    *LARGE,
    "#606a70",
    "#606a70",
    "smooth, half gloss",
    [
        ("M26", "plan"),
        ("BKEYS", "three dark keys, natural colour"),
        ("BEDGE", "dark keys from the front"),
        ("PARTS", 'listed as "Button, Transport, Grey", part number 1APT15106346'),
    ],
    ["Same shape as key_large, darker blue-grey plastic."],
    same_as="key_large",
    maker_part="1APT15106346",
)
key(
    "key_step",
    "Narrow raised key (minus, plus)",
    "minus",
    1.64,
    1.98,
    1.41,
    0.34,
    0.23,
    "#606a70",
    "#606a70",
    "smooth, half gloss",
    [
        ("M26", "plan, three outlines"),
        ("M29", "height in the front view"),
        ("BKEYS", "minus and plus beside the dial"),
        ("GDIAL", "both keys close up"),
        ("PARTS", 'listed as "Button, Small,+/-, Grey", part number 1APT15106345'),
    ],
    ["Narrower than the small keys and 0.7 mm higher.", TRY + "the drawn height fits (GHIGH)."],
    maker_part="1APT15106345",
)
PAD = K["pad_1.base"]
g2 = lambda v, how, tol=0.15: drw(v, "S376", how, tol)
PO = [
    [-12.25, 0],
    [-12.25, 3.53],
    [-12.18, 3.74],
    [-12.0, 3.9],
    [-11.75, 3.96],
    [11.75, 3.96],
    [12.0, 3.9],
    [12.18, 3.74],
    [12.25, 3.53],
    [12.25, 0],
]
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=PAD.w, d=PAD.h, h=PADH, corner_r=PAD.r),
    look=dict(type="performance_pad", style="unlit rubber_grey", cap_color="#1a1a1b", photo_color="#606a70"),
    dims=dict(
        opening_w=K["pad_1.opening"].w,
        opening_d=K["pad_1.opening"].h,
        opening_corner_r=K["pad_1.opening"].r,
        top_w=K["pad_1.top"].w,
        top_d=K["pad_1.top"].h,
        top_corner_r=K["pad_1.top"].r,
        clear_layer_h=g2(
            1.95, "line in the front drawing: the clear lower layer ends and the black skin begins; the photos read 1.90 to 2.04"
        ),
        wall_h=g2(3.53, "end of the upright wall; the photos read 3.52 to 3.63"),
        top_bevel=g2(0.45, "round upper edge"),
        pitch=t26(30.0, "centre to centre, both ways"),
        gap_between_pads=t26(5.5, "pitch minus pad"),
    ),
    profile=dict(
        kind="outline_xz",
        what="pad seen from the front: x from its centre, z above the top face; the same from the side",
        outline=PO,
        split_z=1.95,
        c="drw",
        src="S376",
        tol=0.15,
    ),
    material="rubber: a dark upper layer on a translucent lower layer",
    colour="#1a1a1b upper layer, #606a70 lower layer",
    finish="matt, fine grain; the lower layer is milky",
    detail=[
        "Two layers: a black rubber skin lies on a translucent light-grey body; from the side the lower part of the wall is the clear body, the upper part the black skin.",
        "Lit, only the clear band round the foot of the pad glows; the top stays dark.",
        "All sixteen are the same. The set has the part number 1ARU1510686 and is also in the MPC Key 61; the shop does not list it for the MPC Live II or the Force.",
        "The top is flat; the photos show no dish or bulge.",
        TRY
        + "3.96 fits on the black unit (BPADS) and on the G2 (GCORNER, GHIGH). The drawing of the MPC One itself (M29) shows a simplified pad of 2.70 mm: do not use that number.",
    ],
    light=dict(where="clear lower part of the wall, all round", states=["any RGB colour"], src="M342"),
    motion=dict(
        kind="press",
        axis="z",
        travel_mm=est(0.5, "rubber over a pressure sensor, moves very little", 0.4),
        note="sends how hard it is hit and pressed",
    ),
    refs=[
        ("M26", "plan, three outlines"),
        ("S376", "side outline with both layers"),
        ("BPADS", "front walls of the pads of the black unit"),
        ("BEDGE", "pads of the black unit from the front"),
        ("GCORNER", "pads from the side, clear lower layer lit"),
        ("SPARE", "spare pad set: the same pads as the MPC One+, One G2, Key 61 and MPK249"),
    ],
    build=[
        "Rounded box with the base size, upright to wall_h, then the round edge of the outline.",
        "Split the wall at clear_layer_h into two materials: clear below, black above.",
        "Opening in the cover 0.5 mm larger on every side.",
    ],
    maker_part=None,
)

# ---- knobs ---------------------------------------------------------------------------------------------------------------
QRZ = [
    [9.0, 0],
    [8.94, 1.82],
    [8.82, 2.12],
    [8.69, 2.30],
    [8.33, 2.86],
    [7.98, 3.59],
    [7.61, 4.66],
    [7.28, 5.75],
    [6.99, 6.85],
    [6.75, 8.03],
    [6.52, 9.49],
    [6.42, 10.23],
    [6.24, 11.69],
    [6.14, 12.80],
    [6.07, 14.05],
    [6.03, 14.67],
    [5.73, 15.17],
    [5.08, 15.99],
]
P.part(
    "qlink_knob",
    "Q-Link knob",
    "encoder",
    dict(
        dia=m29(18.0, "widest at the foot"),
        h=m29(15.99, "front view, flat top", 0.3),
        top_dia=m29(10.16, "flat top inside the chamfer", 0.2),
    ),
    look=dict(type="encoder", style="large fluted", cap_color="#1b1b1c", body_color="#121213", ribs=18),
    dims=dict(
        opening_dia=t26(19.5, "F1037"),
        opening_outer_edge_dia=t26(19.76, "F980"),
        upper_rim_dia=m29(12.06, "widest near the top, at 14.7 mm", 0.15),
        chamfer_h=m29(1.32, "from the rim to the flat top", 0.15),
        flute_count=t26(18, "counted in the plan", 0),
        flute_pitch_deg=t26(20, "360 / 18, the first one at the right", 0.5),
        flute_w_at_top=t26(0.66, "at 15.2 mm height", 0.1),
        flute_floor_r_at_top=t26(5.73, "at 15.2 mm height", 0.1),
        flute_end_r=t26(7.98, "the flute runs out to a point here, 3.6 mm above the top face", 0.15),
        flute_end_h=m29(3.59, "height of that point", 0.2),
    ),
    profile=dict(kind="revolve", rz=QRZ, base="top face", c="drw", src="M29", tol=0.1),
    material="plastic with a conductive skin (est: the guide only says that it feels the finger)",
    colour="#141415",
    finish="satin black; flat top spun in fine rings",
    detail=[
        "Bell shape: wide foot, slim waist, almost upright upper part, 45 degree chamfer.",
        "18 fine V-shaped grooves run from the chamfer down the side and fade out on the foot.",
        "The foot stands in a dark gap ring: the hole is 19.5 mm wide, the foot 18.0.",
        "Part number 1APT15106213: the parts shop lists the same knob for MPC Live, Live II, X, Touch, Key 61, Force and Fire.",
        "No pointer line.",
        TRY + "close-ups read 16.14 (GKNOBS) and 16.22 mm (GDIAL).",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, note="turns without end, feels the finger"),
    refs=[("M29", "side outline"), ("M26", "plan with 18 grooves"), ("GKNOBS", "three knobs close up"), ("BTOP", "black unit")],
    build=[
        "Revolve the profile.",
        "Cut 18 V-shaped grooves that narrow from 0.66 mm at the top to a point.",
        "Round hole of opening_dia in the cover.",
    ],
    unknown=["shaft", "height at which the knob starts below the top face"],
)
DRZ = [
    [14.0, 0],
    [13.05, 1.98],
    [12.88, 3.05],
    [12.72, 4.11],
    [12.58, 5.18],
    [12.46, 6.25],
    [12.26, 8.84],
    [12.06, 10.53],
    [11.93, 12.53],
    [11.86, 14.27],
    [10.59, 15.99],
]
P.part(
    "data_dial",
    "Data dial",
    "encoder",
    dict(dia=m29(28.0, "widest at the foot"), h=m29(15.99, "front view, flat top", 0.3), top_dia=T["F3906"].w),
    look=dict(type="encoder", style="large fluted", cap_color="#1b1b1c", body_color="#121213", ribs=15),
    dims=dict(
        opening_dia=T["F1530"].w,
        dish_dia=T["F847"].w,
        upper_rim_dia=m29(23.72, "at 14.3 mm height", 0.15),
        chamfer_h=m29(1.72, "from the rim to the flat top", 0.15),
        flute_count=t26(15, "counted in the plan", 0),
        flute_pitch_deg=t26(24, "360 / 15, one groove points to the player", 0.5),
        flute_half_width=t26(1.23, "at the rim", 0.1),
        flute_half_width_low=m29(1.15, "front view, 3.6 mm above the top face", 0.1),
        flute_end_h=m29(1.39, "front view, round lower end of the groove", 0.15),
        flute_floor_r_at_top=t26(11.12, "at 15.3 mm height", 0.1),
        flute_end_r=t26(13.36, "runs out near the foot", 0.2),
    ),
    profile=dict(kind="revolve", rz=DRZ, base="top face", c="drw", src="M29", tol=0.1),
    material="plastic",
    colour="#141415",
    finish="satin black; flat top spun in fine rings",
    detail=[
        "15 round finger grooves down the side.",
        "It stands in a dished ring of the cover: 39.8 mm wide outside, 29.8 mm at the hole.",
        "Part number 1APT15106214: the parts shop lists the same dial for MPC Live, Live II, Key 61, Key 37 and Force.",
        "No pointer line.",
        TRY + "close-ups read 15.67 (GKNOBS), 15.83 (GDIAL), 16.01 (GRIGHT) and 16.12 mm (GLEFT).",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual push of an encoder", 0.4)),
    refs=[
        ("M29", "side outline"),
        ("M26", "plan with 15 grooves and the ring"),
        ("GDIAL", "dial and ring close up"),
        ("GKNOBS", "dial from the left"),
        ("BKEYS", "dial of the black unit"),
    ],
    build=["Revolve the profile.", "Cut 15 round grooves.", "Dish the cover from dish_dia down to opening_dia."],
    unknown=["steps per turn"],
)
P.part(
    "led_lens",
    "Lamp",
    "led",
    dict(dia=t26(2.0, "lens"), h=est(0.0, "looks flush on the pictures", 0.2)),
    look=dict(type="led", light="#ff2a2a"),
    dims=dict(opening_dia=t26(2.2, "hole in the cover")),
    material="clear plastic",
    colour="#2b2b2c off, #ff2a2a on",
    finish="smooth",
    light=dict(
        colour="#ff2a2a",
        where="whole lens",
        note="colour of the G2 lamps on the pictures; the black unit was only seen switched off",
    ),
    refs=[
        ("M26", "four lamps beside the Q-LINK key, three above REC, OVER DUB and PLAY"),
        ("GKNOBS", "first lamp lit red"),
        ("M27", "what the lamps show"),
    ],
    build=["Round lens 2.0 mm in a 2.2 mm hole."],
)

# ---- rear ----------------------------------------------------------------------------------------------------------------
out_ = lambda v, how, tol=0.2: m29(v, how, tol) + REARY  # drawn from the rear edge of the cover; the panel lies 1.42 mm deeper
P.part(
    "volume_knob",
    "Volume knob at the rear",
    "knob",
    dict(dia=m29(10.55, "plan, the grip", 0.2), protrude=out_(4.95, "plan, knob behind the rear edge")),
    look=dict(type="knob", style="smooth", body_color="#121213", cap_color="#1b1b1c"),
    dims=dict(
        hole_dia=m29(11.5, "hole in the panel"),
        rim_dia=photo(
            9.6,
            "GREAR+BREAR+GBACK",
            "front edge of the grip: 9.2 to 10.2 on six readings; the plan draws 10.5 over the whole length",
            0.4,
        ),
        face_dia=photo(7.6, "GREAR", "flat face inside the chamfer; the rear drawing has 8.5", 0.4),
        chamfer=m29(0.95, "edge of the face, 45 degrees"),
        knurl_count=m29(120, "plan: one tooth every 3 degrees", 0),
        pointer_slot_w=m29(1.0, "slot from near the centre to the rim"),
        pointer_w=photo(1.1, "BREAR", "white line", 0.2),
        pointer_len=photo(3.6, "BREAR", "white line", 0.3),
    ),
    profile=dict(
        kind="revolve", rz=[[5.28, 0], [4.8, 5.42], [3.8, 6.37]], base="rear panel", c="photo", src="GREAR+GBACK+M29", tol=0.4
    ),
    material="plastic",
    colour="#121213",
    finish="satin black, fine knurl on the side, white pointer line on the face",
    detail=[
        "On the photos the front edge is narrower than the drawn grip, so the knob tapers a little: 10.55 mm at the foot (drawn), 9.6 at the rim (photos).",
        "Seen from above (GBACK) the rim stands 4.4 and 5.2 mm out of the panel; drawn are 5.4 at the rim and 6.4 at the face.",
    ],
    motion=dict(
        kind="rotate",
        axis="y",
        range_deg=est(270, "the MIN and MAX marks stand about 45 degrees left and right of the lower end", 15),
    ),
    refs=[
        ("M29", "rear view"),
        ("M26", "stands 5 mm behind the edge"),
        ("GREAR", "both knobs straight on"),
        ("GBACK", "both knobs from above"),
        ("BREAR", "black unit"),
    ],
    build=["Revolve the profile.", "Fine straight knurl on the side, 120 teeth.", "White pointer line from r 1 mm to the rim."],
)
P.part(
    "jack_635",
    "6.35 mm jack",
    "socket",
    dict(dia=m29(13.8, "hexagon nut, across the flats"), protrude=out_(6.30, "plan, end of the nose", 0.5)),
    look=dict(type="socket", style="jack_6_35 hex black"),
    dims=dict(
        washer_dia=photo(
            15.9, "BREAR+GREAR+GBACK", "round flat washer on the panel, 15.70 to 15.95; the drawing has a circle of 15.6", 0.2
        ),
        washer_h=est(1.0, "the plan shows nothing of it behind the edge, so it is thinner than 1.4 mm", 0.4),
        nut_face_dia=m29(13.5, "flat ring at the face of the nut; from there the corners slope down by 0.95 mm"),
        nut_corner_dia=m29(15.62, "across the cut-off corners"),
        collar_dia=m29(11.8, "outer edge of the funnel between nut and thread"),
        thread_dia=m29(10.75, "thread"),
        thread_depth=m29(0.77, "V of the thread", 0.1),
        thread_pitch=m29(1.15, "one turn and a half show in front of the nut", 0.15),
        nose_dia=m29(7.5, "nose, 7.1 at its end"),
        bore_dia=m29(6.5, "plug hole; the photos read 6.5 to 6.8"),
        notch_count=m29(6, "one in the middle of every flat", 0),
        notch_w=m29(2.4, "U-shaped notch in the flat"),
        notch_floor_r=m29(6.25, "from the middle of the jack to the floor of a notch: 0.65 mm behind the flat"),
        notch_end=out_(-0.15, "round lower end of the notch, from the panel", 0.3),
        nut_end=out_(3.35, "plan, face of the nut"),
        thread_end=out_(4.85, "plan, end of the thread"),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [7.95, 0],
            [7.95, 1.0],
            [6.9, 1.0],
            [6.9, 4.77],
            [5.38, 4.77],
            [5.38, 6.27],
            [3.75, 6.27],
            [3.75, 7.52],
            [3.55, 7.72],
        ],
        base="rear panel; from 1.0 to 4.77 mm it is a hexagon, 6.9 mm from the middle to a flat",
        c="drw",
        src="M29",
        tol=0.3,
    ),
    material="black plastic, metal contacts inside",
    colour="#101011",
    finish="satin",
    detail=[
        "A round flat washer lies on the panel, on it the hexagon nut, then the thread and a narrower nose.",
        "Each flat of the nut has a U-shaped notch in its middle, open toward the face; the dark notches show on the straight rear photos too (GREAR, input jacks).",
        "Every nut is turned differently.",
        "Seen from above (GBACK) the mouth of the plug hole lies 7.0 to 7.4 mm in front of the panel, a little inside the drawn end of the nose at 7.7.",
    ],
    refs=[
        ("M29", "rear view"),
        ("M26", "plan: nut, thread and nose behind the edge"),
        ("GREAR", "four jacks straight on"),
        ("GBACK", "washer, nut, thread and nose from above"),
        ("BREAR", "black unit"),
    ],
    build=[
        "Washer 15.9 mm wide on the panel.",
        "Hexagon nut 13.8 mm across the flats up to 4.8 mm, corners sloped toward the face, six U-shaped notches.",
        "Thread and nose after the profile.",
        "Plug hole 6.5 mm.",
    ],
)
P.part(
    "cv_jack",
    "3.5 mm CV/gate jack",
    "socket",
    dict(
        dia=m29(7.0, "outer ring"),
        protrude=photo(
            0.0,
            "GBACK",
            "seen from above, the edge of the bush of all four lies level with the edge of the hole, 0.2 mm apart at most",
            0.4,
        ),
    ),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(
        hole_dia=m29(7.5, "hole in the panel"),
        ring_inner_dia=m29(6.6, "inner edge of the ring"),
        collar_dia=m29(5.1, "inner step"),
        bore_dia=m29(3.6, "plug hole"),
    ),
    material="black plastic bush, metal contacts inside",
    colour="#141415",
    finish="satin black",
    detail=[
        "Black bush, level with the panel, with a dark gap round it.",
        "Two bright contact springs show in the lower half of the plug hole when it is seen from above.",
    ],
    refs=[
        ("M29", "rear view, four circles"),
        ("GREAR", "four jacks straight on"),
        ("GBACK", "four jacks from above, bright contacts inside"),
        ("BREAR", "black unit"),
    ],
    build=["Hole 7.5 mm, bush 7.0 mm level with the panel, plug hole 3.6 mm."],
)
P.part(
    "midi_din",
    "MIDI socket, 5-pin DIN",
    "socket",
    dict(
        dia=m29(13.7, "round opening of the metal ring; the photos read 13.8 to 14.0"),
        recess=photo(1.8, "GBACK", "metal ring behind the face of the panel, seen from above: 1.4 to 2.1 on both sockets", 0.5),
    ),
    look=dict(type="socket", style="din"),
    dims=dict(
        hole_dia=m29(18.0, "round hole in the panel"),
        ring_dia=photo(16.8, "BREAR", "outer edge of the bright metal ring: 16.80 and 16.87", 0.2),
        insert_dia=m29(11.69, "black insert; the photos read 11.72 to 11.76"),
        insert_depth=photo(2.7, "GBACK", "face of the black insert behind the panel", 0.6),
        insert_drop=m29(0.25, "the insert and its contacts sit this much lower than the hole"),
        key_w=m29(2.6, "coding notch at the upper side"),
        key_h=m29(3.2, "coding notch at the upper side", 0.2),
        pin_count=m29(5, "counted", 0),
        pin_circle_dia=m29(7.0, "middle of the five contacts"),
        pin_hole_dia=m29(1.7, "round middle of the lower three contact openings, 1.5 at the outer two"),
        pin_slot_w=m29(0.8, "slot through each contact opening"),
        pin_slot_l=m29(3.6, "slot of the lower three contacts"),
        pin_slot_l_outer=m29(4.16, "slot of the outer two contacts"),
        tab_w=photo(1.5, "GREAR", "four bright tabs on the inner edge of the ring", 0.4),
    ),
    material="bright metal ring, black plastic insert",
    colour="#c4c6c9 metal ring, #101011 insert",
    finish="bright metal round a dull black insert",
    detail=[
        "Through the 18 mm hole one sees a bright metal ring; at 45, 135, 225 and 315 degrees a short flat tab stands from its inner edge into the black gap round the insert.",
        "The coding notch is at the top. The five contacts lie in the lower half on a 7.0 mm circle at 0, 45, 90, 135 and 180 degrees, each a round hole with a slot through it: the slots of the outer two are drawn at 30 degrees to the level, those of the next two at 45, the lowest one upright.",
    ],
    standard="din_5_pcb_lumberg_0105_05",
    refs=[
        ("M29", "rear view"),
        ("GREAR", "both sockets straight on, tabs and contacts"),
        ("GBACK", "both sockets from above: depth of ring and insert"),
        ("BREAR", "black unit, bright ring"),
    ],
    build=[
        "Hole 18 mm in the panel, bright ring 16.8 mm outside and 13.7 mm inside, 1.8 mm behind the panel face, with four tabs.",
        "Black insert 11.7 mm, 0.9 mm deeper than the ring, with the notch at the top and five keyhole contacts.",
    ],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(10.75, "BREAR", "bright metal frame from edge to edge", 0.3),
        hgt=photo(9.5, "BREAR", "bright metal frame from edge to edge", 0.3),
        recess=photo(
            1.7, "BREAR", "its frame looks moved up by 0.42 mm on the straight photo; the MIDI ring, 1.8 mm deep, by 0.50", 0.9
        ),
    ),
    look=dict(type="socket", style="usb_b orange"),
    dims=dict(
        cutout_w=m29(11.05, "opening in the panel"),
        cutout_h=m29(9.80, "opening in the panel"),
        mouth_w=m29(9.25, "opening of the frame"),
        mouth_h=m29(8.65, "opening of the frame"),
        mouth_corner_cut=m29(1.0, "both upper corners are cut at 45 degrees", 0.2),
        corner_r=m29(0.5, "opening in the panel"),
        tongue_w=m29(5.9, "plastic tongue in the middle of the mouth"),
        tongue_h=m29(3.7, "plastic tongue in the middle of the mouth"),
    ),
    material="metal frame, orange plastic inside",
    colour="#c4c6c9 frame, #e07a2c inside and tongue",
    finish="bright metal",
    detail=["The bright metal frame fills the opening of the panel up to a narrow gap; everything inside it is orange plastic."],
    refs=[
        ("M29", "rear view"),
        ("BREAR", "bright frame and orange inside of the black unit"),
        ("V30", "same socket on the MPC One+"),
    ],
    build=[
        "Opening 11.05 x 9.8 mm in the panel.",
        "Metal frame with a mouth of 9.25 x 8.65 mm, both upper corners cut.",
        "Orange walls and tongue inside.",
    ],
)
P.part(
    "usb_a",
    "USB type A socket",
    "socket",
    dict(
        w=m29(13.55, "metal shell"),
        hgt=m29(6.20, "metal shell"),
        recess=photo(
            0.4,
            "BREAR",
            "its lower and left edge look moved by 0.1 mm on the straight photo; the MIDI ring, 1.8 mm deep, by 0.5",
            0.8,
        ),
    ),
    look=dict(type="socket", style="usb_a"),
    dims=dict(
        corner_r=m29(0.5, "shell"),
        inner_w=m29(12.5, "opening of the shell"),
        inner_h=m29(5.12, "opening of the shell"),
        tongue_w=m29(10.5, "plastic tongue"),
        tongue_h=m29(1.2, "plastic tongue"),
        tongue_up=m29(0.66, "middle of the tongue above the middle of the shell"),
        lip_w=m29(11.2, "bent lip at the upper and at the lower side"),
        lip_side_h=m29(4.0, "bent lip at the left and at the right side"),
    ),
    material="metal shell, black plastic tongue, gold contacts",
    colour="#9b9da1 shell, #101011 tongue",
    finish="bright metal",
    detail=[
        "The lips of the shell are bent outward on all four sides, with cut corners.",
        "The black tongue is in the upper half; its gold contacts look down.",
    ],
    refs=[("M29", "rear view"), ("BREAR", "black tongue, gold contacts"), ("V30", "same socket on the MPC One+")],
    build=["Shell in a tight opening, lips flared outward, black tongue at the upper side."],
)
P.part(
    "rj45",
    "Network socket (Link)",
    "socket",
    dict(
        w=m29(15.14, "metal frame; the photo reads 15.15"),
        hgt=m29(12.85, "metal frame; the photo reads 12.83"),
        recess=photo(
            1.0, "BREAR", "its frame looks moved up by 0.26 mm on the straight photo; the MIDI ring, 1.8 mm deep, by 0.50", 0.8
        ),
    ),
    look=dict(type="socket", style="rj45"),
    dims=dict(
        mouth_w=m29(11.94, "opening for the plug, its upper and widest part"),
        mouth_h=m29(10.35, "opening for the plug with both steps of the latch notch"),
        notch_w=m29(6.26, "first step of the latch notch, 1.64 mm high"),
        notch_end_w=m29(4.06, "second step of the latch notch, 1.85 mm high"),
        contact_slot_count=m29(
            10, "slots at the upper side of the plug opening, counted; how many of them carry a contact was not seen", 0
        ),
        contact_pitch=m29(1.02, "centre to centre"),
        contact_slot_w=m29(0.6, "one slot"),
        contact_slot_h=m29(2.86, "one slot, from the upper edge of the plug opening down"),
        front_w=m29(13.0, "opening of the metal frame round the plug, 14.46 at the lamps"),
        front_h=m29(11.06, "opening of the metal frame in the middle, 10.26 at the sides"),
        corner_r=m29(0.5, "metal frame"),
        lamp_w=m29(3.07, "lamp in each lower corner"),
        lamp_h=m29(1.95, "lamp in each lower corner"),
        lamp_middle_x=m29(5.36, "from the middle of the socket to the middle of a lamp"),
        lamp_middle_down=m29(4.61, "middle of the lamps below the middle of the frame"),
    ),
    material="bright metal shield, black plastic inside",
    colour="#c4c6c9 rim, #1a1a1b inside",
    finish="bright metal rim, satin black inside",
    standard="rj45_jack_bare",
    detail=[
        "Seen from behind, a green lamp sits in the lower left corner of the opening and a yellow one in the lower right corner.",
        "The MPC One+ and the G2 have no such socket.",
    ],
    refs=[
        ("M29", "rear view"),
        ("BREAR", "black unit, two lamps"),
        ("V30", "drawn for both units; the words say that the MPC One+ has none"),
    ],
    build=[
        "Housing in a tight cut-out, plug opening with the latch notch.",
        "Ten narrow upright slots at the upper side of the plug opening, 1.02 mm apart, with gold contacts behind them (eight are used by this kind of plug: est); two small lamps in the lower corners.",
    ],
)
P.part(
    "dc_in",
    "DC power socket",
    "socket",
    dict(
        w=m29(9.40, "opening in the panel; the housing is 9.0"),
        hgt=m29(11.40, "opening in the panel; the housing is 11.0"),
        recess=photo(0.9, "GBACK", "face of the housing behind the panel, seen from above: 0.7 to 1.2", 0.4),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        housing_w=m29(9.0, "inner line of the drawing"),
        housing_h=m29(11.0, "inner line of the drawing"),
        hole_dia=m29(6.3, "plug opening; the photos read 6.05 to 6.26"),
        pin_dia=m29(2.0, "centre pin"),
        hole_up=m29(1.0, "middle of the plug opening and of the pin above the middle of the housing"),
        corner_r=m29(0.7, "housing"),
    ),
    material="black plastic, metal pin",
    colour="#121213",
    finish="satin",
    refs=[
        ("M29", "rear view"),
        ("BREAR", "black unit"),
        ("GREAR", "same socket on the G2"),
        ("GBACK", "from above"),
        dict(
            source="spare part",
            url=PICS + "1280x1280/products/4429/5738/AK-MPC-PWRINPT__54469.1720548997.png?c=2",
            found_on=SHOP + "akai-mpc-live-mpc-x-live-ii-one-force-power-adapter-input-jack/",
            shows="the socket on its own, for soldering in; the same one fits MPC Live, Live II, X, Key 37 and Force (shop number AK-MPC-PWRINPT, no maker number given; picture not opened)",
        ),
    ],
    build=[
        "Opening 9.4 x 11.4 mm in the panel, housing 9.0 x 11.0 mm 0.9 mm behind its face, round opening 6.3 mm with a pin of 2 mm, both 1.0 mm above the middle of the housing."
    ],
)
P.part(
    "power_button",
    "Power button",
    "button",
    dict(dia=m29(9.24, "at the panel"), protrude=out_(3.85, "plan, face of the button")),
    look=dict(type="button", style="round_icon", cap_color="#c9cbce", cap_icon="power", body_color="#1a1a1b"),
    dims=dict(
        hole_dia=m29(9.99, "hole in the panel"),
        end_dia=m29(9.02, "just before the edge; the photos read 8.8 to 9.0"),
        face_dia=m29(8.0, "flat face"),
        chamfer=m29(0.5, "edge of the face"),
        icon_w=m29(4.8, "power sign on the face"),
        icon_line_w=m29(0.5, "lines of the sign, round ends"),
        icon_gap_deg=m29(66, "opening of the ring at the top, between the middles of its round ends", 3),
        icon_bar_l=m29(2.69, "upright bar, from 0.17 mm above the middle to 2.86", 0.15),
        rim_when_on=photo(3.7, "GBACK", "edge of the face in front of the panel on a running G2; drawn are 4.8", 0.4),
    ),
    profile=dict(kind="revolve", rz=[[4.62, 0], [4.51, 4.77], [4.0, 5.27]], base="rear panel", c="drw", src="M29", tol=0.2),
    material="plastic",
    colour="#c9cbce face, #1a1a1b side",
    finish="face light silver with a bright edge, side satin black",
    detail=[
        "Only the face with its chamfer is silver; the round side is black (GBACK, and a dark rim on BREAR).",
        "The power sign is a fine relief in the same silver.",
        "On the running G2 the button stands about 1 mm less far out than drawn: it may lock in when it is on.",
    ],
    motion=dict(kind="press", axis="y", travel_mm=est(2.0, "usual push switch", 1.0)),
    refs=[
        ("M29", "rear view"),
        ("M26", "stands 3.9 mm behind the edge"),
        ("BREAR", "bright face of the black unit"),
        ("GREAR", "face with the power sign"),
        ("GBACK", "button from above, black side"),
    ],
    build=[
        "Revolve the profile: black up to the rim, silver from there.",
        "Power sign 4.8 mm wide on the face, silver on silver.",
    ],
)
P.part(
    "cable_clamp",
    "Strain relief for the power cable",
    "other",
    dict(w=m29(9.10, "rear view"), hgt=m29(18.35, "rear view"), protrude=out_(3.57, "plan")),
    look=dict(type="other"),
    dims=dict(
        top_r=m29(4.55, "the upper end is a half circle"),
        plate_h=out_(0.47, "plan, front of the plate"),
        block_h=m29(5.17, "height of the thick lower end"),
        fillet=m29(0.99, "slope between plate and block", 0.2),
    ),
    profile=dict(
        kind="section_yz",
        what="cut through the middle: y from the panel outward, z from the lower end; z 0 is 27.96 mm above the desk",
        section=dict(points=[[0, 0], [4.99, 0], [4.99, 5.17], [2.75, 5.17], [1.89, 6.16], [1.89, 18.35], [0, 18.35]]),
        c="drw",
        src="M29",
        tol=0.3,
    ),
    material="plastic",
    colour="#141415",
    finish="black, half gloss",
    detail=[
        "Upright plate with a half-round upper end; its lower end is a block that stands 5.0 mm out of the panel.",
        "The thumb screw goes through the plate. The cable is held by it so that the plug can not slip out.",
        "On the G2 a bright edge runs across the block 31.2 mm above the desk, so its front is not quite flat; its exact form and the way of the cable were not found.",
    ],
    refs=[
        ("M29", "rear view"),
        ("M26", "plan"),
        ("GREAR", "clamp straight on"),
        ("GBACK", "clamp from above"),
        ("BREAR", "black unit"),
    ],
    build=["Pull the section 9.1 mm wide and round its upper end with r 4.55.", "Hole for clamp_screw."],
    unknown=["form of its rear side and the channel for the cable"],
)
P.part(
    "clamp_screw",
    "Thumb screw of the clamp",
    "screw",
    dict(dia=m29(8.0, "plan and rear view, knurled head"), h=out_(8.47, "plan, face of the head", 0.5)),
    look=dict(type="screw"),
    dims=dict(
        face_dia=m29(7.0, "flat face"),
        chamfer=m29(0.5, "edge of the face"),
        knurl_count=m29(40, "teeth counted in the rear view", 0),
        knurl_depth=m29(0.25, "tips at r 4.01, floors at 3.76"),
        collar_dia=m29(7.0, "plan, neck between clamp and head"),
        head_starts=out_(2.47, "plan, foot of the head"),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.5, 1.89], [3.5, 3.89], [4.0, 3.89], [4.0, 9.39], [3.5, 9.89]],
        base="rear panel; the neck starts on the plate of the clamp",
        c="drw",
        src="M29",
        tol=0.4,
    ),
    material="metal",
    colour="#c9cbce",
    finish="bright, spun face, knurled side",
    detail=["Seen from above (GBACK) the face stands 9.4 mm out of the panel, 9.9 are drawn."],
    refs=[
        ("M29", "rear view"),
        ("M26", "plan"),
        ("BREAR", "bright screw of the black unit"),
        ("GREAR", "spun face"),
        ("GBACK", "knurled side from above"),
    ],
    build=["Revolve the profile, 40 straight teeth on the head, spun face.", "It stands on the clamp."],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(
        w=m29(8.33, "edge of the pocket"),
        hgt=m29(12.33, "edge of the pocket"),
        recess=photo(1.8, "GBACK", "floor with the slot behind the face of the panel, seen from above", 0.4),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(
        floor_w=m29(6.21, "flat floor of the pocket"),
        floor_h=m29(10.2, "flat floor of the pocket"),
        slot_w=m29(3.0, "the slot stands upright"),
        slot_h=m29(7.0, "the slot stands upright"),
    ),
    material="the sheet itself, pressed in (est: the edge of the pocket is round and painted like the panel)",
    colour="#1a1a1b",
    finish="satin black as the panel",
    standard="kensington_slot",
    detail=[
        "A pocket with half-round ends, a soft round edge and a flat floor 1.8 mm deep; the upright slot is cut in the floor. All outlines have half-round ends."
    ],
    refs=[
        ("M29", "rear view, nested outlines"),
        ("GREAR", "slot straight on"),
        ("GBACK", "pocket from above"),
        ("BREAR", "black unit"),
    ],
    build=[
        "Press the pocket 8.33 x 12.33 mm in, floor 6.21 x 10.2 mm, 1.8 mm deep, sides sloped with round edges.",
        "Upright slot 3 x 7 mm in its floor.",
    ],
)
V0, V1, VZ0, VZ1, TAN = 25.67, 118.94, 27.40, 39.40, 6.93


def cut(q, lo, hi):  # the part of an outline between two upright lines
    for lim, s in ((lo, 1), (hi, -1)):
        n = []
        for (x0, z0), (x1, z1) in zip(q, q[1:] + q[:1]):
            i0, i1 = s * (x0 - lim) >= 0, s * (x1 - lim) >= 0
            if i0:
                n.append((x0, z0))
            if i0 != i1:
                t = (lim - x0) / (x1 - x0)
                n.append((lim, z0 + t * (z1 - z0)))
        q = n
        if not q:
            return None
    return [[round(x, 2), round(z, 2)] for x, z in q]


slot = lambda a: cut([(a, VZ0 + ZR), (a + 1.94, VZ0 + ZR), (a + 1.94 + TAN, VZ1 + ZR), (a + TAN, VZ1 + ZR)], V0, V1)
SLOTS = [q for q in (slot(V0 + 4.25 * i) for i in range(-1, 22)) if q]
P.part(
    "rear_vent",
    "Vent field in the rear panel",
    "grille",
    dict(w=m29(93.27, "field from end to end"), hgt=m29(12.0, "height of the slots"), recess=m29(1.2, "cut through the sheet")),
    look=dict(type="vent", style="slanted slots"),
    dims=dict(
        slot_w=m29(1.94, "measured along x"),
        slot_pitch=m29(4.25, "along x"),
        slot_count=m29(23, "counted, the first is only a corner", 0),
        slant_deg=m29(30.0, "from upright; the upper end lies further to the left seen from behind", 0.3),
    ),
    profile=dict(
        kind="openings",
        what="each slot as x, z (above the desk)",
        slots={f"slot_{n}": q for n, q in enumerate(SLOTS, 1)},
        c="drw",
        src="M29",
        tol=0.1,
    ),
    material="opening in the sheet",
    colour="#050505",
    finish="dark; a black edge of the inside shows behind the slots",
    detail=["The clamp covers a part of the slots at x 32 to 41."],
    refs=[("M29", "rear view"), ("GREAR", "slots straight on"), ("BREAR", "black unit")],
    build=["Cut every outline of profile.slots through the rear panel."],
)
PAN = [[2.98, 0], [3.0, 0.46], [2.93, 0.9], [2.6, 1.4], [2.0, 1.78], [1.2, 1.94]]
P.part(
    "case_screw",
    "Case screw, pan head",
    "screw",
    dict(dia=m29(6.0, "side view in the front and rear drawing"), h=m29(1.94, "head height")),
    look=dict(type="screw"),
    dims=dict(
        wall_h=m29(0.46, "upright edge of the head"),
        edge_round=m29(0.87, "round shoulder"),
        cross_slot_w=m29(0.97, "cross recess", 0.2),
    ),
    profile=dict(kind="revolve", rz=PAN, base="metal sheet", c="drw", src="M29", tol=0.15),
    material="steel",
    colour="#18181a",
    finish="black, half gloss",
    standard="screw_pan_phillips_iso7045",
    detail=["On the photos only the dome, 4.3 to 5 mm wide, is bright; the round shoulder round it is as dark as the sheet."],
    refs=[
        ("GBOT", "fourteen on the underside"),
        ("GREAR", "four on the rear panel"),
        ("M29", "heads from the side"),
        ("BREAR", "four on the rear panel of the black unit"),
    ],
    build=["Revolve the profile.", "Cross recess in the middle."],
)
P.part(
    "case_screw_wide",
    "Case screw, wide flat head",
    "screw",
    dict(dia=m29(6.26, "side view", 0.15), h=m29(1.5, "head height", 0.15)),
    look=dict(type="screw"),
    material="steel",
    colour="#18181a",
    finish="black, half gloss",
    refs=[("GBOT", "two on the underside, at x 13.7 and 122.7"), ("M29", "heads from the side")],
    build=["Flat round head 6.3 x 1.5 mm with a cross recess."],
)

# ---- side walls ----------------------------------------------------------------------------------------------------------
Y0, Y1, Z0, Z1, HALF = 2.84, 271.35, 8.45, 48.4, 6.825  # window inside the flat frame; half the width of a channel
mid = (
    lambda k, z: 1.95 + 22.329 * (k - 1) - math.tan(math.radians(30)) * (z - 10.8)
)  # middle of channel k (1 = at the rear) at the height z above the desk
CHANNELS, HOLES = {}, {}
for k in range(1, 15):
    for word, a, b in ((("_low", Z0, 20.2), ("_high", 36.2, Z1)) if k in (7, 8) else (("", Z0, Z1),)):
        q = cut([(mid(k, a) - HALF, a), (mid(k, a) + HALF, a), (mid(k, b) + HALF, b), (mid(k, b) - HALF, b)], Y0, Y1)
        if q:
            CHANNELS[f"channel_{k}{word}"] = q
for n in range(15):
    z = 10.8 + 2.578 * n
    HOLES[f"row_{n + 1}"] = [
        [round(y, 2), round(z, 2)]
        for k in range(1, 15)
        if not (k in (7, 8) and 4 <= n <= 10)
        for y in (mid(k, z) - 2.977, mid(k, z), mid(k, z) + 2.977)
        if Y0 + 0.85 <= y <= Y1 - 0.85
    ]
P.part(
    "side_grille",
    "Side wall with slanted bars",
    "grille",
    dict(
        w=photo(
            273.1, "GCORNER", "along the depth, from the rear edge to the fine line where the round front corner begins", 1.0
        ),
        hgt=photo(
            45.1, "GCORNER", "from the lower rim to the fine line 50.5 mm above the desk, just under the round upper edge", 0.5
        ),
        recess=photo(
            1.4,
            "GCORNER+GDIAL+GKNOBS",
            "floor of the channels behind the flat frame: 1.40, 1.32 and 1.54 from the shift of the holes against the frame",
            0.3,
        ),
    ),
    look=dict(type="grille", style="slanted bars with holes"),
    dims=dict(
        window_y0=photo(Y0, "BLEFT", "inner edge of the flat frame at the rear", 0.3),
        window_y1=photo(
            Y1,
            "BLEFT",
            "inner edge of the frame at the front, 3.2 mm from the end as at the rear; a slanting close-up of the G2 reads 270.0",
            0.5,
        ),
        window_z0=photo(Z0, "BLEFT", "lower inner edge above the desk, 3.1 mm from the rim", 0.3),
        window_z1=photo(Z1, "GCORNER", "upper inner edge above the desk; on the black unit it is hidden by the clear cover", 0.4),
        bars_below_frame=photo(0.5, "GCORNER+GDIAL+GKNOBS", "depth of the holes minus the next number", 0.2),
        floor_below_bars=photo(
            0.9,
            "GCORNER+GDIAL+GKNOBS",
            "holes against bar edges, slanting close-ups against the straight picture: 0.90, 1.00 and 0.86",
            0.2,
        ),
        slant_deg=photo(30.0, "BLEFT", "from upright; the upper end lies further to the rear", 0.3),
        channel_pitch=photo(22.33, "BLEFT", "along the depth", 0.05),
        frame_w=photo(3.2, "BLEFT", "flat frame at the rear, the front and the bottom", 0.3),
        channel_w=photo(13.65, "GCORNER+BLEFT", "along the depth, at the face of the bars", 0.4),
        floor_w=photo(10.9, "GCORNER+BLEFT", "along the depth, flat floor", 0.4),
        bar_w=photo(8.7, "GCORNER+BLEFT", "along the depth, flat face between two channels", 0.4),
        hole_dia=photo(1.7, "GCORNER+GDIAL+GKNOBS", "1.59, 1.63 and 1.65 at half contrast, about 1.8 by eye", 0.2),
        hole_pitch=photo(2.977, "BLEFT", "three holes side by side, along the depth", 0.02),
        row_pitch=photo(2.578, "BLEFT", "upward; each row lies 1.489 mm further to the rear", 0.02),
        row_1_z=photo(10.8, "BLEFT", "lowest row above the desk", 0.3),
        hole_count=photo(
            sum(map(len, HOLES.values())), "BLEFT", "whole holes of the pattern; cut ones at the frame are left out", 6
        ),
        blank_z0=photo(20.2, "BLEFT+GCORNER", "lower edge of the blank field", 0.5),
        blank_z1=photo(36.2, "BLEFT+GCORNER", "upper edge of the blank field", 0.5),
        line_w=photo(0.4, "GCORNER", "fine dark line along the upper edge and the front corner", 0.2),
        line_z=photo(50.5, "GCORNER", "the fine line above the desk", 0.4),
        line_y=photo(273.1, "GCORNER", "the fine line at the front corner", 0.7),
    ),
    profile=dict(
        kind="openings",
        what="left side wall: y from the rear edge of the top face, z above the desk; the right one is its mirror image with the same y and z",
        frame=dict(window=[[Y0, Z0], [Y1, Z0], [Y1, Z1], [Y0, Z1]]),
        channels=CHANNELS,
        holes=HOLES,
        c="photo",
        src="BLEFT+GCORNER+GDIAL",
        tol=0.4,
    ),
    material="plastic (est: no source names it)",
    colour="#1f1f1e",
    finish="satin black as the cover",
    detail=[
        "A flat frame runs all round, level with the full width of 275.0 mm: 3.2 mm wide at both ends and at the bottom, 2.1 mm between the window and the fine line at the top.",
        "Inside it 14 channels slant by 30 degrees; the flat bars between them lie 0.5 mm behind the frame, the flat floors of the channels 0.9 mm deeper, with sloped sides between both.",
        "Each floor carries small round holes, three side by side in 15 rows.",
        "Channels 7 and 8, counted from the rear, stop at a blank field from 20.2 to 36.2 mm above the desk; it carries the maker emblem in relief, which stays blank here.",
        "Both side walls are alike, as mirror images.",
    ],
    refs=[
        ("BLEFT", "left side of the black unit straight on"),
        ("GCORNER", "left wall and front corner close up"),
        ("GDIAL", "right wall close up"),
        ("GKNOBS", "right wall from above"),
        ("GLEFT", "whole left wall"),
        ("GRIGHT", "whole right wall"),
    ],
    build=[
        "Flat wall, sunk by 0.5 mm inside profile.frame.window.",
        "Cut every outline of profile.channels 0.9 mm deeper, with sides that slope from 13.65 mm at the bars to 10.9 mm at the floor.",
        "Cut a round hole of hole_dia at every point of profile.holes.",
        "Mirror it for the right side; leave the field in the middle blank.",
        "Its x in the assembly is the face of the bars.",
    ],
    unknown=["whether it is a panel of its own or a step in the cover", "whether the holes go through"],
)

q = P.parts["side_grille"]
P.parts["side_grille_right"] = dict(
    q,
    id="side_grille_right",
    name="Side wall with slanted bars, right",
    same_as="side_grille",
    profile=dict(q["profile"], what="the same y and z as on the left wall; seen from its own side it is the mirror image"),
    detail=["Mirror image of side_grille."] + q["detail"],
)
q["name"] += ", left"

# ---- front ---------------------------------------------------------------------------------------------------------------
P.part(
    "sd_slot",
    "SD card slot",
    "socket",
    dict(w=m29(25.10, "slot"), hgt=m29(3.20, "slot"), recess=est(24.0, "depth of a full-size card slot", 6)),
    look=dict(type="socket", style="sd"),
    dims=dict(
        scoop_w=m29(12.2, "finger scoop above and below the slot"),
        scoop_h=m29(7.5, "whole height of the scoop with the slot"),
        scoop_depth=est(1.8, "the drawn card stands out 1.8 mm and is gripped here", 0.8),
        card_w=m29(24.0, "card drawn in the slot"),
        card_stands_out=m29(1.8, "top view: the card in front of the wall", 0.2),
    ),
    material="opening in the front wall, card guide behind it",
    colour="#050505",
    finish="dark; the scoop is an ellipse in the wall colour",
    refs=[("M29", "front view"), ("GHIGH", "slot in the front wall"), ("BFRONT", "black unit")],
    build=["Slot 25.1 x 3.2 mm through the front wall.", "Elliptical finger scoop over its middle."],
)
P.part(
    "phones_jack",
    "3.5 mm phones jack",
    "socket",
    dict(dia=m29(6.0, "bush"), protrude=m29(0.31, "top view", 0.15)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(hole_dia=m29(6.4, "hole in the front wall"), bore_dia=m29(3.6, "plug hole")),
    material="metal bush",
    colour="#b8babd",
    finish="bright metal ring round a dark hole",
    refs=[("M29", "front view, three circles"), ("BFRONT", "black unit"), ("GHIGH", "jack in the front wall")],
    build=["Hole 6.4 mm, bush 6.0 mm, plug hole 3.6 mm."],
)


# ---- the pieces on their own (parts shop; links only, the pictures were not opened) ----------------------------------------
def spare(parts, number, page, shows, *pics):
    if not hasattr(P, "spare"):
        return print("kit older than 24 December 2026, 20:25: spare part", number, "left out")
    for i, p in enumerate(pics, 1):
        P.spare(
            parts,
            number,
            PICS + p,
            SHOP + page,
            shows + (f", picture {i} of {len(pics)}" if len(pics) > 1 else "") + " (link only, not opened)",
        )


spare(
    "qlink_knob",
    "1APT15106213",
    "rotary-knob-akai-1apt15106213/",
    "Q-Link knob on its own",
    "1280x1280/products/1760/5559/1APT15106213__97786.1712184103.jpg?c=2",
    "500x659/products/1760/5561/MPCLIVEIIKnobs_2__59398.1712184103.jpg?c=2",
    "500x659/products/1760/2632/1APT15106213__97447.1685476317.JPG?c=2",
)
spare(
    "data_dial",
    "1APT15106214",
    "rotary-knob-akai-1apt15106214/",
    "data dial on its own; the shop now sells a 3D-printed copy under this number",
    "1280x1280/products/1597/5558/1APT15106214__81604.1793375967.jpg?c=2",
    "500x659/products/1597/5560/MPCLIVEIIKnobs_1__60964.1793375967.jpg?c=2",
    "500x659/products/1597/2494/1APT15106214__48938.1685476146.jpg?c=2",
)
spare(
    "pad",
    "1ARU1510686",
    "mpc-one-mpc-key-61-standard-black-pad-set-oem-akai-1aru1510686/",
    "original set of black pads",
    "1280x1280/products/2081/5520/1ARU1510686__88511.1677094215.jpg?c=2",
)
spare(
    "foot",
    "1ABACR-0012",
    "foot-akai-1abacr-0012/",
    "foot on its own",
    "1280x1280/products/477/5789/photo-shot.png_-_2024-09-06T120836.987__94804.1725638939.png?c=2",
    "500x659/products/477/5790/photo-shot.png_-_2024-09-06T120838.686__55767.1725638939.png?c=2",
)
spare(
    "volume_knob",
    "1ABART-K00701",
    "knob-rotary-akai-1abart-k00701/",
    'listed as "Knob, Rotary"; it is the only knob of the unit without another number',
    "1280x1280/products/1561/4950/BART-K00701__09842.1793456073.jpg?c=2",
)
spare(
    "power_button",
    "1APT1510611001",
    "button-power-akai-1apt1510611001/",
    "power button on its own",
    "1280x1280/products/519/5580/1APT1510611001__94155.1689608160.png?c=2",
)
spare(
    "screen",
    "1AOTUMOH9418MD-T",
    "7-inch-ctptft-assembly-akai-1aotumoh9418md-t/",
    "touch glass and display as one block; the same in MPC One, One+ and Key 37",
    "1280x1280/products/2032/4016/1AOTUMOH9418MD-T__74689.1612928555.jpg?c=2",
)
P.extra["inside_parts"] = [
    dict(name=a, maker_part_no=b, page=SHOP + c, picture=PICS + d, note="seen in words only, no size given")
    for a, b, c, d in (
        (
            "main board",
            "1ATWPC18A00401",
            "pcb-main-assembly-akai-1atwpc18a00401/",
            "1280x1280/products/2082/5997/1ATWPC18A00401__40399.1755883253.png?c=2",
        ),
        (
            "carrier board",
            "1AAL9-79-075212",
            "pcb-carrier-assembly-akai-1aal9-79-075212/",
            "1280x1280/products/2031/5664/photo-shot.png_29__56407.1706196594.png?c=2",
        ),
        (
            "pad sensor board",
            "1ATWPC18A00501",
            "pcb-fsr-pad-assembly-sensor-board-mpc-one-akai-1atwpc18a00501/",
            "1280x1280/products/2069/5741/TWPC18A00501__62113.1720621055.jpg?c=2",
        ),
        (
            "foil with 16 pressure sensors under the pads",
            "1AOTFSR16KEY-AD4A",
            "fsr-16-key-akai-1aotfsr16key-ad4a/",
            "1280x1280/products/1456/2880/1AOTFSR16KEY-AD4A__42759.1504257830.png?c=2",
        ),
        (
            "flat cable of the screen, 31 contacts",
            "1AOT7459135110",
            "mpc-live-live-ii-one-x-31-pin-ffc-ribbon-cable-for-led-screen-1aot7459135110/",
            "1280x1280/products/2169/5620/OT7459135110__22245__33288.1698090763.jpg?c=2",
        ),
    )
]

# ---- real shapes: the pieces as bodies, in the words of SHAPES.md (every piece in its own axes: x right, y toward the player or down the wall, z out) ----
sin, cos = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))
r2 = lambda L: [[round(v, 2) for v in q] for q in L]


def bodies(id, solids, assumed=(), **k):
    """assumed: the numbers in these bodies that nobody measured; they only give the model a depth"""
    f = P.parts[id]["profile"] = P.parts[id]["profile"] or dict(kind="solids", c="drw", src="M29", tol=0.2)
    f.update(solids=solids, **k)
    if assumed:
        f["assumed"] = list(assumed)


def oval(w, h, n=32):
    return r2([w / 2 * sin(360 * i / n), -h / 2 * cos(360 * i / n)] for i in range(n))


def run(a0, a1, r0, r1, n=10):
    return r2(
        [[r1 * sin(a0 + (a1 - a0) * i / n), -r1 * cos(a0 + (a1 - a0) * i / n)] for i in range(n + 1)]
        + [[r0 * sin(a1 + (a0 - a1) * i / n), -r0 * cos(a1 + (a0 - a1) * i / n)] for i in range(n + 1)]
    )  # piece of a ring, degrees clockwise from the upper end


GREY, BLACK = "#606a70", "#1a1a1b"

bodies(
    "pad",
    [
        dict(inset=[[0, 0], [0, 1.95]], w=24.5, d=24.5, r=1.0, colour=GREY),
        dict(inset=[[0, 1.95], [0, 3.53], [0.07, 3.74], [0.25, 3.9], [0.5, 3.96]], w=24.5, d=24.5, r=1.0, colour=BLACK),
    ],
)
for id in (
    "key_small",
    "key_small_dark",
    "key_large",
    "key_large_red",
    "key_large_dark",
    "key_step",
):  # base box, cut to the outline from the front and to the outline from the side (both a little wider than the key, so that no faces coincide)
    q = P.parts[id]
    w, d, r, top, tw, td, edge, wall = (
        plain(q[a][b])
        for a, b in (
            ("size", "w"),
            ("size", "d"),
            ("size", "corner_r"),
            ("size", "h"),
            ("dims", "top_w"),
            ("dims", "top_d"),
            ("dims", "edge_h"),
            ("dims", "wall_h"),
        )
    )
    side = lambda full, flat, z: r2(
        [[-full / 2 - 0.3, -1], [-full / 2 - 0.3, wall - 0.6 * (z - wall) / (full - flat)], [-flat / 2, z]]
    )
    a, b = side(w, tw, top), side(d, td, edge)
    crown = r2([[td * i / 10, top - (top - edge) * (i / 5) ** 2] for i in range(-4, 5)])
    flip = lambda L: [[-x, z] for x, z in L[::-1]]
    bodies(
        id,
        [
            dict(
                box=[w, d, round(top + 0.5, 2)],
                r=r,
                within=[dict(pts=a + flip(a), d=d + 4), dict(pts=b + crown + flip(b), d=w + 4, turn=90)],
            )
        ],
    )
bodies(
    "screen",
    [dict(inset=[[0, -1.1], [0, -0.15], [0.15, 0]], w=175.58, d=110.35, r=1.0)],
    ["thickness of the glass 1.1"],
    c="drw",
    src="M26",
    tol=0.15,
)
bodies(
    "led_lens",
    [dict(cyl=[2.0, 1.0], at=[0, 0, -1.0], colour="#2b2b2c")],
    ["length of the lens 1.0"],
    c="drw",
    src="M26",
    tol=0.15,
)

at_ = lambda rz, z: next(
    a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(rz, rz[1:]) if a[1] <= z <= b[1]
)  # radius of a turned outline at a height


def groove(rz, dia, heights, depth, end=()):  # centre line of a round cutter that leaves the given depth
    return (
        [(at_(rz, heights[0]) - depth(heights[0]) + dia / 2, 17)]
        + [(at_(rz, z) - depth(z) + dia / 2, z) for z in heights]
        + list(end)
    )


QW = lambda z: 0.68 * min(1, max(0, (7.98 - at_(QRZ, z)) / 1.95))
QG = groove(QRZ, 0.69, [14.6, 12.8, 10.23, 8.03, 5.75, 4.66, 3.59], lambda z: 0.345 - math.sqrt(0.345**2 - QW(z) ** 2 / 4))
bodies(
    "qlink_knob",
    [dict(rz=QRZ)] + [dict(path=r2([r * cos(20 * k), r * sin(20 * k), z] for r, z in QG), dia=0.69, cut=True) for k in range(18)],
    how="grooves: a round cutter of 0.69 mm gives the drawn width (0.68 at the rim, 0 at the foot) and the drawn depth of 0.30 mm; the drawing has a V",
)
DG = groove(DRZ, 2.78, [14.27, 10.53, 6.25, 2.6], lambda z: 0.6 + 0.14 * (z - 2.6) / 11.67)
bodies(
    "data_dial",
    [dict(rz=DRZ)]
    + [
        q
        for k in range(15)
        for q in (
            dict(path=r2([r * sin(24 * k), r * cos(24 * k), z] for r, z in DG), dia=2.78, cut=True),
            dict(ball=2.78, at=r2([[DG[-1][0] * sin(24 * k), DG[-1][0] * cos(24 * k), 2.6 - 1.39]])[0], cut=True),
        )
    ],
    how="grooves: a round cutter of 2.78 mm gives the drawn floor (r 11.12 at the top) and the drawn widths, 2.46 mm at the rim and 2.30 near the foot; its round end reaches down to 1.4 mm",
)

# feet and screws
SOLE = (lambda h: run(-h, h, 5.5, 8.5))(31.5 - 12.4)
CAP = lambda s: r2([[7 * sin(s * 19.1) + 1.5 * sin(a), -7 * cos(s * 19.1) - 1.5 * cos(a)] for a in range(0, 360, 30)])
bodies(
    "foot",
    [
        dict(rz=[[9.0, 1.2], [9.71, 1.49], [10.0, 2.2], [10.0, 5.59]]),
        dict(cyl=[8.2, 2.0], at=[0, 0, 1.0], cut=True),
        dict(cyl=[4.3, 0.6], at=[0, 0, 2.4], colour="#18181a"),
    ]
    + [dict(xy=q, h=1.25, turn=a) for a in (218.5, 308.5, 38.5, 128.5) for q in (SOLE, CAP(-1), CAP(1))],
    ["depth of the screw well 1.8"],
)
bodies(
    "case_screw",
    [
        dict(rz=PAN),
        dict(box=[0.97, 3.0, 2], r=0.3, at=[0, 0, 0.9], cut=True),
        dict(box=[3.0, 0.97, 2], r=0.3, at=[0, 0, 0.9], cut=True),
    ],
    ["length 3.0 and depth 1.0 of the cross recess"],
)
bodies(
    "case_screw_wide",
    [
        dict(cyl=[6.26, 1.5], bevel=0.4),
        dict(box=[0.97, 3.0, 2], r=0.3, at=[0, 0, 0.6], cut=True),
        dict(box=[3.0, 0.97, 2], r=0.3, at=[0, 0, 0.6], cut=True),
    ],
    ["cross recess as on the other screw", "bevel 0.4"],
)

# rear pieces; height 0 is the face of the rear panel
HEX = r2([6.9 * cos(a) - u * sin(a), 6.9 * sin(a) + u * cos(a)] for a in range(0, 360, 60) for u in (-3.65, 3.65))
U = r2([[-1.2, 5.3]] + [[-1.2 * cos(a), 2.47 - 1.2 * sin(a)] for a in range(0, 181, 20)] + [[1.2, 5.3]])
bodies(
    "jack_635",
    [
        dict(cyl=[15.9, 1.0], bevel=0.2),
        dict(xy=HEX, h=4.5, at=[0, 0, 1.0], within=dict(rz=[[7.81, 0.5], [7.81, 3.82], [6.75, 4.77]])),
    ]
    + [dict(pts=U, d=2.0, at=r2([[7.25 * sin(a), -7.25 * cos(a), 0]])[0], turn=a, cut=True) for a in range(30, 360, 60)]
    + [
        dict(rz=[[5.2, 4.0], [5.2, 4.07], [5.9, 4.77], [6.1, 4.97]], cut=True),
        dict(rz=[[5.38, 1.0], [5.38, 5.11], [4.61, 5.56], [5.38, 6.02], [5.38, 6.27]]),
        dict(rz=[[3.75, 6.0], [3.75, 7.52], [3.55, 7.72]]),
        dict(cyl=[6.5, 9.0], at=[0, 0, -0.5], cut=True),
    ],
    ["thickness of the washer 1.0", "the one turn of the thread that shows is made as a ring"],
)
bodies(
    "cv_jack",
    [dict(rz=[[3.5, -3.0], [3.5, -0.2], [3.3, 0]]), dict(rz=[[1.8, -4.0], [1.8, -0.75], [2.55, 0], [2.6, 0.05]], cut=True)],
    ["the step from 5.1 to 3.6 mm is made as a 45 degree funnel"],
)
CON = (
    (-90, 120, 1.5),
    (-45, 135, 1.7),
    (0, 0, 1.7),
    (45, 45, 1.7),
    (90, 60, 1.5),
)  # contacts: place from the lower end, turn of the slot, hole
bodies(
    "midi_din",
    [dict(rz=[[6.85, -4.0], [8.4, -4.0], [8.4, -1.8], [6.85, -1.8], [6.85, -4.0]], colour="#c4c6c9", metal=True)]
    + [
        dict(box=[1.5, 0.8, 0.4], at=r2([[6.55 * sin(a), -6.55 * cos(a), -2.2]])[0], turn=a, colour="#c4c6c9", metal=True)
        for a in (45, 135, 225, 315)
    ]
    + [dict(cyl=[11.69, 6.0], at=[0, 0.25, -8.7], colour="#101011"), dict(box=[2.6, 3.0, 6.0], at=[0, -5.0, -8.0], cut=True)]
    + [
        q
        for a, t, dia in CON
        for q in (
            dict(cyl=[dia, 5.0], at=r2([[-3.5 * sin(a), 0.25 + 3.5 * cos(a), -7.5]])[0], cut=True),
            dict(
                box=[0.8, 4.16 if abs(a) == 90 else 3.6, 5.0],
                at=r2([[-3.5 * sin(a), 0.25 + 3.5 * cos(a), -7.5]])[0],
                turn=t,
                cut=True,
            ),
        )
    ],
    ["length of the tabs 0.8", "depth of notch and contact holes 4.8"],
)
MOUTH = [[-4.62, -3.32], [-3.62, -4.32], [3.62, -4.32], [4.62, -3.32], [4.62, 4.32], [-4.62, 4.32]]
bodies(
    "usb_b",
    [
        dict(box=[10.75, 9.5, 0.5], r=0.5, at=[0, 0, -2.2], colour="#c4c6c9", metal=True),
        dict(box=[10.7, 9.45, 8.0], r=0.5, at=[0, 0, -10.2], colour="#e07a2c"),
        dict(xy=MOUTH, h=8.5, at=[0, 0, -9.7], cut=True),
        dict(box=[5.9, 3.7, 6.5], r=0.2, at=[0, 0, -9.7], colour="#e07a2c"),
    ],
    ["metal front 0.5 thick", "depth of the mouth 8.0", "end of the tongue 1.5 behind the metal front"],
)
bodies(
    "usb_a",
    [
        dict(box=[13.55, 6.2, 9.0], r=0.5, at=[0, 0, -9.4], colour="#9b9da1", metal=True),
        dict(box=[12.5, 5.12, 9.0], r=0.3, at=[0, 0, -8.9], cut=True),
        dict(inset=[[0.55, -1.1], [0.04, -0.39]], w=13.55, d=6.2, r=0.5, cut=True),
        dict(box=[10.5, 1.2, 7.7], r=0.1, at=[0, -0.66, -8.9], colour="#101011"),
    ],
    [
        "depth of the shell 8.5",
        "end of the tongue 0.8 behind the lip",
        "the bent lips are made as one slope, 0.7 deep, without their cut corners",
    ],
)
PLUG = [
    [-5.97, -4.13],
    [5.97, -4.13],
    [5.97, 2.74],
    [3.13, 2.74],
    [3.13, 4.38],
    [2.03, 4.38],
    [2.03, 6.23],
    [-2.03, 6.23],
    [-2.03, 4.38],
    [-3.13, 4.38],
    [-3.13, 2.74],
    [-5.97, 2.74],
]
RIM = (lambda L: L + [[-x, y] for x, y in L[::-1]])(
    [
        [6.5, -4.64],
        [6.5, 3.42],
        [6.98, 3.42],
        [7.23, 3.67],
        [7.23, 5.37],
        [6.98, 5.62],
        [3.23, 5.62],
        [3.23, 4.92],
        [2.63, 4.92],
        [2.63, 6.42],
    ]
)
bodies(
    "rj45",
    [
        dict(box=[15.14, 12.85, 0.4], r=0.5, at=[0, 0, -1.4], colour="#c4c6c9", metal=True),
        dict(xy=RIM, h=1, at=[0, 0, -1.7], cut=True),
        dict(box=[15.0, 12.7, 8.6], r=0.4, at=[0, 0, -10.0], colour=BLACK),
        dict(xy=PLUG, h=9.0, at=[0, 0, -9.5], cut=True),
        dict(box=[10.4, 2.86, 3.0], at=[0, -2.7, -9.6], colour="#101011"),
    ]
    + [dict(box=[0.6, 3.0, 1.0], at=[round(1.02 * i - 4.59, 2), -2.7, -7.0], cut=True) for i in range(10)]
    + [
        dict(box=[3.07, 1.95, 0.3], r=0.2, at=[x, 4.61, -1.6], colour=c, glow=0.5)
        for x, c in ((-5.36, "#3fae49"), (5.36, "#d9b23a"))
    ],
    [
        "plastic front 0.4 behind the metal frame",
        "depth of the plug opening 8.1",
        "the contact slots are shown 5.6 mm behind the front",
    ],
)
bodies(
    "dc_in",
    [
        dict(box=[9.0, 11.0, 9.0], r=0.7, at=[0, 0, -9.9]),
        dict(cyl=[6.3, 9.5], at=[0, -1.0, -9.4], cut=True),
        dict(cyl=[2.0, 7.5], at=[0, -1.0, -9.4], bevel=0.4, colour="#c4c6c9", metal=True),
    ],
    ["depth of the plug opening 8.5", "end of the pin 1.0 behind the housing"],
)
bodies(
    "power_button",
    [
        dict(rz=[[4.62, 0], [4.51, 4.77]], colour=BLACK),
        dict(rz=[[4.51, 4.77], [4.0, 5.27]], colour="#c9cbce", metal=True),
        dict(
            path=r2([2.15 * sin(a), -0.06 - 2.15 * cos(a), 5.12] for a in range(33, 328, 14)),
            dia=0.5,
            colour="#dcdee0",
            metal=True,
        ),
        dict(path=[[0, -2.6, 5.12], [0, -0.42, 5.12]], dia=0.5, colour="#dcdee0", metal=True),
    ],
    ["the power sign stands out 0.1"],
)
ARCH = r2(
    [[-4.55, 10.2], [-4.55, -4.62]]
    + [[-4.55 * cos(a), -4.62 - 4.55 * sin(a)] for a in range(15, 180, 15)]
    + [[4.55, -4.62], [4.55, 10.2]]
)
bodies(
    "cable_clamp",
    [
        dict(
            pts=[[9.18, 0], [9.18, 4.99], [4.01, 4.99], [4.01, 2.75], [3.02, 1.89], [-10, 1.89], [-10, 0]],
            d=12,
            turn=90,
            within=dict(xy=ARCH, h=8, at=[0, 0, -1]),
        )
    ],
)
bodies(
    "clamp_screw",
    [
        dict(cyl=[7.0, 2.2], at=[0, 0, 1.79]),
        dict(
            xy=r2([(4.01 if i % 2 else 3.76) * sin(4.5 * i), -(4.01 if i % 2 else 3.76) * cos(4.5 * i)] for i in range(80)),
            h=5.5,
            at=[0, 0, 3.89],
        ),
        dict(rz=[[3.76, 9.3], [3.76, 9.6], [3.5, 9.89]]),
    ],
)
bodies(
    "kensington",
    [
        dict(box=[10.4, 14.4, 2.0], r=1, at=[0, 0, -3.2]),
        dict(inset=[[1.06, -1.8], [0.7, -1.19]], w=8.33, d=12.33, r=4.16, cut=True),
        dict(box=[3.0, 7.0, 3.0], r=1.5, at=[0, 0, -4.0], cut=True),
    ],
    ["the slope of the pocket is straight"],
    c="drw",
    src="M29+GBACK",
    tol=0.4,
)
bodies(
    "rear_vent",
    [dict(box=[93.27, 12.0, 0.2], at=[0, 0, -1.6])],
    ["a dark sheet 0.2 mm behind the panel stands for what is seen in the slots"],
)
bodies(
    "sd_slot",
    [dict(box=[25.1, 3.2, 0.2], at=[0, 0, -8.0])],
    ["a dark sheet 8 mm behind the wall stands for the inside of the slot; slot and scoop are cut in cover_walls"],
)
bodies(
    "phones_jack",
    [dict(rz=[[1.8, -4.0], [3.0, -4.0], [3.0, 0.21], [2.9, 0.31], [1.8, 0.31], [1.8, -4.0]])],
    c="drw",
    src="M29",
    tol=0.15,
)
P.parts["volume_knob"]["profile"]["how"] = "the white pointer line is pointer_w wide and pointer_len long and starts at the rim"

# rear panel with its holes: x from the middle of the unit, height above the underside of the sheet
hole = lambda X, Z, w, h=None, r=0: (
    dict(cyl=[w, 5], at=[round(X - 137.5, 2), -131.0, round(Z - 5.59, 2)], axis=[0, -1, 0], cut=True)
    if h is None
    else dict(box=[w, h, 5], r=r, at=[round(X - 137.5, 2), -131.0, round(Z - 5.59, 2)], axis=[0, -1, 0], cut=True)
)
SHEET = r2(
    [[-127.01, 0], [127.01, 0]]
    + [[124.01 + 3 * cos(a), 39.01 + 3 * sin(a)] for a in range(0, 91, 15)]
    + [[-124.01 - 3 * sin(a), 39.01 + 3 * cos(a)] for a in range(0, 91, 15)]
)
bodies(
    "bottom_panel",
    [dict(pts=SHEET, d=1.2, at=[0, -134.84, 0])]
    + [hole(x, 18.89, 11.5) for x in (256.51, 205.51)]
    + [hole(x, 41.99, 7.5) for x in (197.51, 185.51, 173.5, 161.5)]
    + [hole(x, 22.64, 18.0) for x in (183.4, 161.4)]
    + [
        hole(91.9, 18.2, 11.05, 9.8, 0.5),
        hole(73.77, 16.7, 13.55, 6.2, 0.5),
        hole(53.76, 19.66, 15.14, 12.85, 0.5),
        hole(36.69, 18.29, 9.4, 11.4, 0.7),
        hole(24.14, 18.2, 9.99),
        dict(inset=[[0.76, -1.3], [0, 0], [0, 2]], w=8.33, d=12.33, r=4.16, at=[-4.5, -135.44, 19.8], axis=[0, -1, 0], cut=True),
    ]
    + [dict(pts=r2([x - 137.5, z - 5.59] for x, z in q), d=5, at=[0, -134.84, 0], cut=True) for q in SLOTS]
    + [dict(box=[2.4, 5, 3.6], at=[s * 127.01, -134.84, -1.8], cut=True) for s in (-1, 1)]
    + [
        dict(
            xy=(lambda L: L + [[-x, y] for x, y in L[::-1]])(
                [[125.81, -135.44], [125.81, -133.64], [127.75, -133.64], [127.75, -135.21], [135.3, -135.21], [135.3, 135.44]]
            ),
            h=1.2,
        )
    ],
    [
        "screw holes, and the holes under the washers of the four jacks, are left out",
        "height 1.8 of the slot at each end of the bend",
    ],
)

# walls of the cover: x, y from the middle of the unit, height above its lower rim
LEAN = r2(
    [[-135.7, -0.5]]
    + [[-135.96 - 1.5 * sin(a), 1.5 - 1.5 * cos(a)] for a in range(0, 91, 15)]
    + [[-137.1, 43.8]]
    + [[-135.6 - 1.5 * cos(a), 45.31 + 1.5 * sin(a)] for a in range(15, 91, 15)]
    + [[-135.4, 47.2], [135.4, 47.2]]
    + [[135.6 + 1.5 * sin(a), 45.31 + 1.5 * cos(a)] for a in range(0, 76, 15)]
    + [[137.1, 43.8]]
    + [[135.99 + 1.5 * cos(a), 1.5 - 1.5 * sin(a)] for a in range(0, 91, 15)]
    + [[135.7, -0.5]]
)
SCOOP = lambda k, d: dict(pts=oval(12.2 * k, 7.5 * k), d=2 * d, at=[92.63, 137.3, 18.9], cut=True)
bodies(
    "cover_walls",
    [
        dict(
            pts=r2([x - 137.5, z - 5.39] for x, z in OUT),
            d=290,
            within=[dict(pts=LEAN, d=290, turn=90), dict(box=[275.02, 274.97, 60], r=1.5, at=[0, 0.03, -2])],
        ),
        dict(box=[271.0, 270.7, 46.0], r=1, at=[0, -0.25, -1], cut=True),
        dict(box=[272.0, 271.21, 5], r=1.5, at=[0, 0, 44.81], cut=True),
        dict(
            pts=r2(
                [[-127.54, -2], [127.54, -2]]
                + [[124.04 + 3.5 * cos(a), 39.2 + 3.5 * sin(a)] for a in range(0, 91, 15)]
                + [[-124.04 - 3.5 * sin(a), 39.2 + 3.5 * cos(a)] for a in range(0, 91, 15)]
            ),
            d=8,
            at=[0, -137.1, 0],
            cut=True,
        ),
    ]
    + [
        q
        for s in (-1, 1)
        for q in (
            dict(box=[8, 268.51, 39.95], at=[s * 137.5, 0, 3.06], cut=True),
            dict(box=[8.6, 6, 2.28], at=[s * 131.2, -137.1, -1], cut=True),
        )
    ]
    + [
        dict(box=[25.1, 10, 3.2], at=[92.63, 137.1, 17.3], cut=True),
        SCOOP(1, 0.6),
        SCOOP(0.85, 1.2),
        SCOOP(0.55, 1.8),
        dict(cyl=[6.4, 10], at=[115.0, 132, 23.91], axis=[0, 1, 0], cut=True),
    ],
    ["thickness of the top 2.0", "depth of the finger scoop 1.8"],
    c="drw",
    src="M29+M26+GBOT",
    tol=0.4,
)


def wall(s):  # s = 1: left wall, x toward the player; s = -1: right wall, x toward the rear. Height 0 is the face of the bars
    X, Z = (lambda y: round(s * (y - 136.5), 2)), (lambda z: round(27.95 - z, 2))
    win = dict(box=[268.51, 39.95, 4], at=[X((Y0 + Y1) / 2), Z((Z0 + Z1) / 2), -2.5])
    blank = [
        [X(mid(7, 20.2) - HALF), Z(20.2)],
        [X(mid(8, 20.2) + HALF), Z(20.2)],
        [X(mid(8, 36.2) + HALF), Z(36.2)],
        [X(mid(7, 36.2) - HALF), Z(36.2)],
    ]
    return (
        [dict(box=[268.51, 39.95, 0.6], at=[win["at"][0], win["at"][1], -1.5])]
        + [
            dict(
                pts=[[-5.21, -0.2], [-3.77, 0.9], [3.77, 0.9], [5.21, -0.2]],
                d=66,
                at=[X(mid(k, 27.95) + 11.165), 0, -0.9],
                turn=-30 * s,
                within=win,
            )
            for k in range(0, 15)
        ]
        + [dict(xy=blank, h=1.2, at=[0, 0, -1.21])]
    )


for id, s in (("side_grille", 1), ("side_grille_right", -1)):
    bodies(
        id,
        wall(s),
        ["0.6 mm of material under the floors"],
        how="the holes are not in the bodies: cut one of hole_dia at every point of profile.holes. The flat frame round the window is a part of cover_walls",
    )

# ---- placement -----------------------------------------------------------------------------------------------------------
place("top_cover", "case.cover", W / 2, D / 2, H - 2.0)
place("cover_walls", "case.walls", W / 2, D / 2, FOOT)
place("bottom_panel", "case.bottom", W / 2, m29(136.86, "y 1.42 to 272.3"), m29(5.59, "underside of the sheet"))
for n, (x, y) in enumerate(((25, 31), (250, 31), (25, 247), (250, 247)), 1):
    place(
        "foot",
        f"foot.{n}",
        photo(x, "GBOT", "straight underside picture", 0.4),
        photo(y, "GBOT", "straight underside picture", 0.4),
        m29(0, "desk"),
    )
for n, (x, y) in enumerate(
    (
        (6.5, 11.6),
        (267.5, 11.6),
        (172.0, 59.0),
        (137.5, 128.4),
        (6.5, 128.9),
        (267.5, 131.5),
        (94.0, 159.65),
        (214.0, 192.0),
        (49.0, 201.0),
        (139.0, 201.0),
        (94.0, 246.4),
        (7.5, 267.9),
        (137.5, 268.9),
        (267.5, 267.5),
    ),
    1,
):
    place(
        "case_screw",
        f"bottom.screw_{n}",
        m29(x, "front drawing", 0.4),
        photo(y, "GBOT", "straight underside picture", 0.5),
        m29(5.59, "underside of the sheet"),
        face="bottom",
    )
for n, (x, y) in enumerate(((13.66, 139.8), (122.73, 139.5)), 1):
    place(
        "case_screw_wide",
        f"bottom.screw_wide_{n}",
        m29(x, "front drawing", 0.4),
        photo(y, "GBOT", "straight underside picture", 0.5),
        m29(5.59, "underside of the sheet"),
        face="bottom",
    )
for n, (x, z) in enumerate(((20.7, 33.25), (137.5, 33.25), (144.7, 11.6), (254.3, 33.25)), 1):
    place(
        "case_screw",
        f"rear.screw_{n}",
        photo(x, "BREAR+GREAR", "both straight rear pictures", 0.3),
        REARY,
        photo(z + ZR, "BREAR+GREAR", "both straight rear pictures", 0.3),
        face="rear",
    )
P.put("screen", "screen", T["F846"], "screen", "Touch screen", manual_ref="top 1")
for n in range(1, 17):
    P.put("pad", f"pad.{n}", K[f"pad_{n}.base"], "pads", f"Pad {n}", label=f"PAD {n}")
for part, names in (
    (
        "key_small",
        dict(
            full_level=("FULL LEVEL", "HALF LEVEL"),
            levels_16=("16 LEVELS", "NOTES"),
            copy=("COPY", "DELETE"),
            main=("MAIN", "GRID"),
            browse=("BROWSE", "SAVE"),
            track_mix=("TRACK MIX", "PAD MIX"),
            track_mute=("TRACK MUTE", "PAD MUTE"),
            next_seq=("NEXT SEQ", "XYFX"),
            menu=("MENU", "PREFS"),
            tap_tempo=("TAP TEMPO", "MASTER"),
            shift=("SHIFT", None),
            undo=("UNDO", "REDO"),
            bank_a=("A", "E"),
            bank_b=("B", "F"),
            bank_c=("C", "G"),
            bank_d=("D", "H"),
        ),
    ),
    ("key_small_dark", dict(q_link=("Q-LINK", None))),
    (
        "key_large",
        dict(
            erase=("ERASE", None),
            note_repeat=("NOTE REPEAT", "LATCH"),
            step_seq=("STEP SEQ", "AUTOMATION"),
            tc=("TC", "ON/OFF"),
            sampler=("SAMPLER", "LOOPER"),
            sample_edit=("SAMPLE EDIT", "Q-LINK EDIT"),
            program_edit=("PROGRAM EDIT", "MIDI CONTROL"),
        ),
    ),
    ("key_large_red", dict(rec=("REC", None), over_dub=("OVER DUB", None))),
    ("key_large_dark", dict(stop=("STOP", None), play=("PLAY", None), play_start=("PLAY START", None))),
    ("key_step", dict(minus=("−", None), plus=("+", None))),
):
    for k, (word, red) in names.items():
        sec = (
            "q-link"
            if k == "q_link"
            else (
                "bank"
                if k.startswith("bank")
                else (
                    "pad keys"
                    if k in ("full_level", "levels_16", "copy", "erase", "note_repeat")
                    else "transport" if part in ("key_large_red", "key_large_dark") else "data" if part == "key_step" else "modes"
                )
            )
        )
        P.put(
            part,
            f"key.{k}",
            K[f"{k}.base"],
            sec,
            {
                "minus": "Minus",
                "plus": "Plus",
                "bank_a": "Pad bank A or E",
                "bank_b": "Pad bank B or F",
                "bank_c": "Pad bank C or G",
                "bank_d": "Pad bank D or H",
            }.get(k, word.capitalize() if word not in ("TC",) else "TC (timing correct)"),
            label=word,
            **({"sublabel": red} if red else {}),
        )
for n, i in enumerate(("F1037", None, None, None), 1):
    P.put(
        "qlink_knob",
        f"qlink.{n}",
        T[i] if i else (t26(203.8, "four knobs in one column"), t26((60.38, 91.37, 122.37)[n - 2], "circle of the knob hole")),
        "q-link",
        f"Q-Link knob {n}",
    )
P.put("data_dial", "dial", T["F1530"], "data", "Data dial: turn, push = enter")
for n, i in enumerate(("F985", "F984", "F983", "F982"), 1):
    P.put("led_lens", f"led.qlink_{n}", T[i], "q-link", f"Q-Link bank lamp {n}")
for k, x in (("rec", 169.0), ("over_dub", 191.5), ("play", 236.5)):
    P.put(
        "led_lens",
        f"led.{k}",
        (t26(x, "lamp above the key"), t26(239.63, "lamp above the key")),
        "transport",
        f'Lamp above {k.replace("_", " ").upper()}',
    )


def rear(part, id, x, z, name, how="rear view", **k):
    P.put(part, id, (m29(x, how), m29(z, how) + ZR), "rear", name, face="rear", face_y=1.42, **k)


rear("volume_knob", "rear.master_vol", 256.51, 13.30, "Main volume", label="MASTER VOL")
rear("volume_knob", "rear.rec_vol", 205.51, 13.30, "Record volume", label="REC VOL")
for id, x, z, dz, name, group in (
    ("main_l", 240.01, 35.6, 35.2, "Main out, left", "MAIN"),
    ("main_r", 240.01, 18.8, 19.2, "Main out, right", "MAIN"),
    ("in_l", 222.01, 35.6, 35.2, "Input, left", "INPUT"),
    ("in_r", 222.01, 18.8, 19.2, "Input, right", "INPUT"),
):  # 16.8 mm apart on all three rear photos, 16.0 in the drawing
    P.put(
        "jack_635",
        f"rear.{id}",
        (
            m29(x, "rear view"),
            photo(
                z,
                "BREAR+GREAR+GBACK",
                f"middle of the round washers: 35.63, 35.63, 35.47 and 18.78, 18.84, 18.52; the drawing has {dz}",
                0.3,
            ),
        ),
        "rear",
        name,
        face="rear",
        face_y=1.42,
        label=id[-1].upper(),
        group_label=group,
    )
for t, x in (("4/8", 197.51), ("3/7", 185.51), ("2/6", 173.50), ("1/5", 161.50)):
    rear("cv_jack", f"rear.cv_{t[0]}", x, 36.40, f"CV/gate out {t}", label=t, group_label="CV/GATE")
rear("midi_din", "rear.midi_out", 183.40, 17.05, "MIDI out", label="MIDI OUT")
rear("midi_din", "rear.midi_in", 161.40, 17.05, "MIDI in", label="MIDI IN")
rear("kensington", "rear.lock", 133.00, 19.80, "Security slot")
rear("usb_b", "rear.usb_b", 91.90, 12.60, "USB to the computer", label="USB")
rear("usb_a", "rear.usb_a", 73.77, 11.10, "USB for drives and keyboards", label="USB")
rear("rj45", "rear.link", 53.76, 14.07, "Network socket", label="LINK")
rear("dc_in", "rear.dc", 36.69, 12.70, "Power supply 19 V", label="19V ⎓ 3.42A")
rear("power_button", "rear.power", 24.14, 12.60, "Power", label="POWER")
place(
    "cable_clamp",
    "rear.clamp",
    m29(36.69, "rear view"),
    REARY,
    m29(31.54, "rear view") + ZR,
    face="rear",
    note="covers part of the vent",
)
place("clamp_screw", "rear.clamp_screw", m29(36.69, "rear view"), REARY, m29(34.20, "rear view") + ZR, face="rear")
rear("rear_vent", "rear.vent", 72.30, 33.40, "Vent")
P.put(
    "sd_slot",
    "front.sd",
    (m29(230.13, "front view"), m29(18.90, "front view") + ZF),
    "front",
    "SD card slot",
    face="front",
    face_y=274.4,
    label="SD CARD",
)
P.put(
    "phones_jack",
    "front.phones",
    (m29(252.50, "front view"), m29(23.91, "front view") + ZF),
    "front",
    "Headphones",
    face="front",
    face_y=274.4,
    label="PHONES",
)

for side, x in (("left", 0.5), ("right", 274.5)):
    P.place(
        "side_grille" if side == "left" else "side_grille_right",
        f"{side}.wall",
        x,
        photo(136.5, "GCORNER", "middle between the rear edge and the front line", 1.0),
        photo(27.95, "GCORNER", "middle between the rim and the upper line", 0.5),
        face=side,
    )
    P.brand([117, 22.5, 158.5, 35.3], "BLEFT+GCORNER+GDIAL", "maker emblem in relief on the side wall", face=side)

# ---- printing ------------------------------------------------------------------------------------------------------------
WHITE, RED = "#e6e6e6", "#b3323f"
for f in X.data["features"]:
    q = X[f["id"]]
    if f["text"]:
        P.text(f["text"], q, color=RED if f["colour"] == "red" else WHITE)
for i, xs in (("line_bank_l", [[229.47, 92.6], [241.99, 92.6]]), ("line_bank_r", [[253.81, 92.6], [266.33, 92.6]])):
    P.print("printed_line", X[i].rect, "M26", color=WHITE, line_mm=0.53, note="line beside the word BANK")
P.print(
    "recess_ring",
    T["F847"].rect,
    "M26",
    dia=39.8,
    inner_dia=29.8,
    finish="as the top face",
    note="dish round the data dial; slopes down toward the hole",
)
P.brand([71.78, 7.52, 115.78, 13.02], "M26", "model name above the screen")
P.brand([223.6, 20.12, 265.61, 31.78], "M26", "maker logo beside the Q-Link knobs")
P.brand([17.7, 21.7, 71.0, 36.5], "M29", "maker logo and lettering on the front wall", face="front")
P.brand([99.39, 20.05, 127.35, 27.82], "M29", "maker lettering on the rear panel", face="rear")
P.brand([99.42, 12.41, 127.32, 15.9], "M29", "model name on the rear panel", face="rear")
P.print(
    "printed_fill",
    [231.4, 2.6 + ZR, 248.6, 41.9 + ZR],
    "BREAR",
    face="rear",
    color=WHITE,
    corner_r=1.0,
    note="white field behind both main outputs of the black unit; its words are dark",
)
for f in XR.data["features"]:
    if f["text"]:
        P.text(f["text"], XR[f["id"]], face="rear", color="#141415" if f["id"].startswith("main_") else WHITE)
for i, n in (
    ("cv_line_r", "line beside CV/GATE"),
    ("cv_line_l", "line beside CV/GATE"),
    ("tick_min_master", "mark at MIN"),
    ("tick_max_master", "mark at MAX"),
    ("tick_min_rec", "mark at MIN"),
    ("tick_max_rec", "mark at MAX"),
):
    P.print("printed_line", XR[i].rect, "M29", face="rear", color=WHITE, line_mm=0.5, note=n)
P.print("printed_icon", XR["polarity"].rect, "M29", face="rear", icon="plug polarity: minus outside, plus inside", color=WHITE)
P.print("printed_icon", XR["padlock"].rect, "M29", face="rear", icon="padlock", color=WHITE)
for i in ("sd_card", "phones"):
    P.text(XF[i].d["text"], XF[i], face="front", color=WHITE)
P.print("printed_icon", XF["sd_icon"].rect, "M29", face="front", icon="card outline", color=WHITE)

# ---- cameras, gaps, brief ------------------------------------------------------------------------------------------------
P.flat_file(
    "GTOP2",
    "work/flat2.json",
    note="The others are light keys and lit pads whose glow moves the edge that the search takes; seen by eye at full zoom every outline sits on its edge. A second straight picture (GTOP) gives the same places.",
)
for k, f, note in (
    ("GHIGH", "high", None),
    ("GLEFT", "left", None),
    ("GRIGHT", "right", None),
    ("GCORNER", "corner", "the left wall stands 0.5 mm further out than drawn"),
    ("GDIAL", "dial", "the right wall stands 0.1 mm further out than drawn"),
    ("GKNOBS", "knobs", "the right wall stands 0.5 mm further out than drawn"),
    ("GBACK", "back", "solved on the words of the top face and of the rear panel; every depth of the rear pieces was read on it"),
    ("BPADS", "black", "black unit; soft picture, no words left out as a test"),
    ("BKEYS", "black-corner", "black unit; soft picture, no words left out as a test"),
):
    P.camera_file(k, f"work/cam-{f}.json", note=note)
P.gaps = [
    'No teardown or service manual was found and no inside picture could be opened. A parts shop shows the main board, the carrier board, the pad sensor board, the sensor foil and the cable of the screen on their own (inside_parts in dossier.json, links with the view "inside" in images.json). Ribs, screw posts, shafts and what lies under pads and keys are not known.',
    'The parts shop\'s pictures sit on a closed host, so every spare part is a link that was not seen: undersides, shafts and clips are not described. The large light-grey key has no number there, and a "USB port jack" 420-S1-377 is listed without saying which of the two sockets it is.',
    "No straight picture of the right side was found. It was read from three angled pictures (GRIGHT, GDIAL, GKNOBS): it is the mirror image of the left side, hole by hole.",
    "The underside of the black unit was not seen. Feet, screws and sheet come from the underside of the G2 (GBOT); their places across the width agree with the front drawing of the MPC One to 0.2 mm on average. The labels of the black unit are not known; the G2 has a grey one of about 76 x 50 mm at x 90 to 166 and a black one of 20 x 16 mm at x 70 to 90.",
    "The front drawing of the MPC One shows one more flat piece under the case, 50.0 mm wide and 1.2 mm thick at x 65.2 to 115.2; the G2 does not have it. Its depth and purpose are not known, so it is left out.",
    "The rear drawing shows two screw heads under the case at x 119.5 and 206.5 that neither the front drawing nor the underside picture has; they are left out.",
    "The guides draw the pads of the MPC One 2.70 mm high (p.29) and those of the G2 3.96 mm (p.376). Photos of both units show 3.96, which is used.",
    "Both big knobs are drawn 15.99 mm high; the four sharp close-ups read 15.7 to 16.2 and the wider views up to 0.8 mm more, where the soft rim of the top is hard to place. The drawing is used; take 0.3 mm as its tolerance.",
    "Side walls: the front drawing shows them upright, the rear drawing leaning in by 0.38 mm, the straight photos by less than 0.1 mm on the black unit; they are built upright. The G2 is up to 0.6 mm wider than drawn.",
    "Side walls: whether each is a panel of its own, whether the small holes go through and how the maker emblem is shaped is not known. The steps of the relief (0.5 and 0.9 mm) are good to 0.2 mm.",
    "Rear jacks: the drawing sets the upper and the lower 6.35 mm jacks 16.0 mm apart, all three rear photos (black unit and G2) show 16.5 to 16.9. The photos are used: 0.4 mm higher for the upper and 0.4 mm lower for the lower ones than drawn. The words round them sit where they are drawn.",
    "Rear volume knobs: the plan draws the grip 10.5 mm wide, the photos read about 9.6 at its front edge. Built as a taper; the foot was not seen.",
    "Front wall: card slot and phones jack sit 0.3 to 0.5 mm lower against their printed words on the photos than in the drawing, which is the tolerance of the printing.",
    "No source names a material: plastic, rubber and metal are judged from the pictures. The thickness of the glass and the travel of keys and pads are estimates. How deep the sockets lie was read on the G2 from above (GBACK, good to 0.5 mm); the USB and network sockets are only on the black unit, seen straight on, so their depth is good to 0.9 mm.",
    "The red printing is an estimate (#b3323f): on the sharpest picture its thin letters are blurred with the black round them and read #672834.",
    "The lamps of the black unit were seen switched off only; their light colour is that of the G2.",
    "MPC One+ (red, 2023): its pictures sit on closed hosts (links in images.json, reached false), so its colour is known in words only. That it shares the body rests on the maker: one set of drawings, the same size and weight, and one spare pad set for both. What fills the place of the network socket is not known.",
    'The shop page called "g2" shows the third unit, the blue MPC One G2 of 2026, not the MPC One+.',
    "Published 272 x 272 x 53 mm is the flat top and the height of the large keys. The body is 275.0 mm wide and 274.2 mm deep along its upper edge, 275.0 mm along its lower rim; from the desk it is 52.2 mm to the top face, 56.2 to the pads and 68.2 to the knobs. Behind the rear edge the power button stands out 3.9 mm, the knobs 5, the jacks 6.3 and the clamp screw 8.5; all of that is outside the published depth.",
    "Rear corners: the drawing lets both flanges of the cover run down to the lower rim. The photos of the G2 show them ending 1.3 mm higher, with the edge of the bottom sheet under them, and the black unit shows the same nick beside the rim; the photos are used. How high the slots at the ends of the bend reach is not known.",
    "Every piece is also given as bodies (profile.solids in parts.json, words in SHAPES.md of the kit). profile.assumed names the numbers in them that nobody measured, mostly depths inside sockets. The top cover is one moulding in reality; it is given as two bodies (top_cover and cover_walls), because the flat top carries all openings.",
    "The test assembly in Blender (assemble.py) was not run: its Python environment is missing on this machine. Instead a small script asked every body point by point what is inside. Seen from the rear, the front, both sides and below the pieces sit where they should, and the lines of the drawing lie on the edges of the dial, the Q-Link knob, the jacks, the MIDI, USB, network and power sockets, the security slot, the clamp and the power button.",
]
P.brief = dict(
    summary="Square black stand-alone pad sampler: a 7 inch touch screen in the middle at the rear, 16 rubber pads in front of it, four big fluted knobs and a data dial at the right, 31 glowing keys, sockets at the rear, card slot and phones in the front wall, slanted grilles in both side walls.",
    start_from="The measured DJS-1000 (djs-1000) has the same idea: 16 rubber pads and a touch screen on a flat black top with sockets at the rear. Take its pad, screen and socket builders, and the sizes from here.",
    new_shapes=[
        "Two-layer pad: clear milky foot up to 1.95 mm, black skin above, flat top with a 0.45 mm round edge; only the clear band glows.",
        "Bell-shaped knob with 18 fine V-shaped grooves that run out on the wide foot, 45 degree chamfer and a spun flat top.",
        "Data dial with 15 round finger grooves in a dished ring of the cover.",
        "Keys with a top that is bent from front to rear like a slice of a barrel, straight from left to right, milky plastic that glows all over.",
        "Side walls with 14 slanted channels, sloped sides and 15 rows of three small holes in each floor.",
        "Rear panel set 1.4 mm deep under an upper lip, with 23 slanted slots.",
        "Card slot with an elliptical finger scoop.",
        "All of these are written out as bodies in parts.json (profile.solids); start from them.",
    ],
)
P.play = [
    "Touch screen: shows and controls the chosen mode.",
    "Pads 1 to 16: play sounds, feel how hard they are hit and pressed; they light from yellow (soft) to red (hard) or in a chosen colour. Pad 1 is front left, pad 16 rear right.",
    "A, B, C, D: pad banks; with SHIFT banks E to H.",
    "FULL LEVEL: every hit counts as the hardest; 16 LEVELS: one sound over all pads in 16 steps; COPY: copies a pad; ERASE: takes notes out while it plays; NOTE REPEAT: repeats a held pad in time.",
    "Q-Link knobs: four parameters at a time; Q-LINK steps through the four columns, the four lamps beside it show which one.",
    "Data dial with minus and plus: changes the marked value; pressing the dial means enter.",
    "MENU, MAIN, BROWSE, TRACK MIX, TRACK MUTE, NEXT SEQ, STEP SEQ, TC, SAMPLER, SAMPLE EDIT, PROGRAM EDIT: open that page; the red word under each key is its second page with SHIFT.",
    "UNDO: takes the last step back. TAP TEMPO: sets the speed by tapping.",
    "REC: arms recording; OVER DUB: adds without erasing; STOP, PLAY, PLAY START: transport. The lamps above REC, OVER DUB and PLAY show what is on.",
    "Rear: MASTER VOL for the outputs and phones, REC VOL for the inputs, power button.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
