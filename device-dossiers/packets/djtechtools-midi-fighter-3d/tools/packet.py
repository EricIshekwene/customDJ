"""DJ TechTools Midi Fighter 3D packet. Run it from the packet folder:
     python3 tools/packet.py
It needs the private raw folder $RAW_ROOT/djtechtools-midi-fighter-3d/ (see fetch.py of the kit).

Directions: the 16 arcade buttons are up, the four long bank keys are at the REAR edge, the USB socket is in the FRONT wall (this is how
the maker's top picture shows the unit). x = 0 at the left end, y = 0 at the rear wall, z = 0 on the desk, all in mm.
The numbers were read from eleven pictures with solved cameras. Their scale is the 30.0 mm pitch of the buttons, which a published copy of
the circuit board gives, checked on the 27.2 mm Sanwa ring and the 12.0 x 10.9 mm USB socket."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

ID = "djtechtools-midi-fighter-3d"
P = Packet(ID, raw=os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), ID), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
P.source(
    "TOP",
    "shopify_3D_black_top.jpg",
    title="Maker's store: black unit from straight above, rings lit blue, USB cable at the front",
    tag="photo",
    tol=0.3,
)
P.source("GOLD", "MF3d_Gold_wide_2000px-e1519329029859.jpg", title="Maker's news page: gold edition from the front, 1980 px")
P.source("GOLD1", "cloudfront_gold3d_1.jpg", title="Maker's old store: gold edition, front and right end with feet")
P.source("GOLD2", "cloudfront_gold3d_2.jpg", title="Maker's old store: gold edition from the front with feet and USB socket")
P.source("MACRO", "MF3d_Gold_Button_2000px.jpg", title="Maker's news page: one arcade button from close by, 2000 px")
P.source("HEAD", "mf3d_gold-header.jpg", title="Maker's news page: gold edition, front corner")
P.source(
    "PRESS", "Midi_Fighter_3D_press_color_usb.jpg", title="Maker's launch page: front with the USB plug in, rings lit, 1600 px"
)
P.source("CORNER", "MD_3D_Controller_DJ.jpg", title="Maker's launch page: black unit over the front left corner")
P.source(
    "LOW", "djtechtools_Midi_Fighter_3D.jpg", title="Maker's launch page: black unit from desk level, all four feet to be seen"
)
P.source("CLOSE", "Midi_fighter_3D_Close-Up.jpg", title="Maker's launch page: close view of the buttons")
P.source("STANDING", "Midi_Fighter_3D-4.jpg", title="Maker's blog: unit standing up, rear wall with the four bank keys")
P.source("HERO", "shopify_3D_stand_product_hero.jpg", title="Maker's store: used black unit on its stand, 1800 px")
P.source(
    "STANDREAR",
    "shopify_3D_stand_rear.jpg",
    title="Maker's store: rear wall, left end and part of the underside in the stand, 1800 px",
)
P.source("STANDREAR2", "shopify_3D_stand_product_rear.jpg", title="Maker's store: rear wall and left end in the stand, 1800 px")
P.source(
    "WREAR", "Midi-Fighter-3D-White-_-DJ-TechTools-7.jpg", title="Maker's store: white edition from the rear, bank key 1 lit"
)
P.source("WSIDE", "Midi-Fighter-3D-White-Side_-DJ-TechTools.jpg", title="Maker's store: white edition, left end, level view")
P.source(
    "KICAD",
    "githubusercontent_re-mf3d.kicad_pcb.bin",
    title="Published copy of the circuit board (KiCad file of the mf3dre project)",
    tag="3p",
    tol=0.2,
)
P.source("BOARD", "githubusercontent_front.png", title="Photo of the real circuit board, upper side (mf3dre project)")
P.source("BOARDBACK", "githubusercontent_back.png", title="Photo of the real circuit board, lower side (mf3dre project)")
P.source("SCHEMATIC", "re-mf3d-schematic.pdf", title="Circuit diagram of the copied board (mf3dre project)", page=1)
P.source(
    "SANWA",
    next(r["file"] for r in P.saved if "OBSF-24" in r["file"]),
    title="Sanwa catalogue drawing of the 24 mm snap-in button OBSF-24",
    tag="drw",
    tol=0.1,
)
P.source(
    "STORE",
    url="https://store.djtechtools.com/products/midi-fighter-3d",
    title="Maker's store page: size, weight, parts, sold out",
    kind="page",
)
P.source(
    "OLDSTORE",
    url="https://oldstore.djtechtools.com/products/1767",
    title="Maker's old store page: weight, gold edition",
    kind="page",
)
P.source(
    "LAUNCH",
    url="https://djtechtools.com/2012/02/27/introducing-the-midi-fighter-3d/",
    title="Maker's launch page, 27 February 2012",
    kind="page",
)
P.source("PARTS", url="https://github.com/Zokhoi/mf3dre", title="mf3dre: photos and a copy of the circuit board", kind="page")

CAMS = "GOLD+PRESS+TOP+CORNER"  # the four pictures that carry most of the fit
SIDES = "WSIDE+LOW+CORNER"


def cad(v, how, tol=0.2):  # places on the board: x = board x - 67, y = board y - 16.9
    return tp(round(v, 2), "KICAD", how, tol)


# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W = photo(150.0, CAMS, "over the silicone skin; scale from the 30.0 mm button pitch", 0.4)
D = photo(150.0, CAMS, "over the silicone skin; scale from the 30.0 mm button pitch", 0.4)
H = photo(48.6, SIDES, "top of the flat plate above the desk", 0.4)
FOOT = photo(12.05, "LOW+WSIDE", "underside of the case above the desk", 0.4)
R_CASE = photo(12.0, CAMS, "corner radius over the skin", 0.4)
SHELL = photo(149.4, "WSIDE+GOLD+CORNER", "over the hard bands above and below the skin, which stands 0.3 proud", 0.4)
T_SKIN = est(1.5, "usual thickness of a silicone sleeve; only its outside can be seen", 0.7)
T_WALL = est(2.5, "usual wall of a moulded case", 0.7)

P.identity = dict(
    brand="DJ TechTools",
    model="Midi Fighter 3D",
    maker="DJ TechTools",
    category="pad-controller",
    decks=0,
    mixer_channels=0,
    year_released=pub(2012, "LAUNCH"),
    status="discontinued (the maker's store says sold out)",
    colours=["black (measured here)", "white, limited", "black with gold-coloured buttons, limited, 2018"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=R_CASE,
    published=dict(
        width_mm=pub(152.4, "STORE", "6 in"),
        depth_mm=pub(152.4, "STORE", "6 in"),
        height_mm=pub(38.1, "STORE", "1.5 in: agrees with the case without feet and buttons (36.6)"),
        weight_kg=pub(0.916, "STORE", "2.02 lb; the old store page says about 1 lb"),
    ),
    measured=dict(
        width_over_the_side_buttons=photo(151.7, "CORNER+WREAR", "tops of the domes on both ends", 0.5),
        height_to_ring_tops=photo(51.4, CAMS, "clear rings", 0.4),
        height_to_button_tops=photo(54.4, CAMS, "plungers", 0.4),
        case_height_without_feet=photo(36.55, "WSIDE", "underside to plate", 0.3),
    ),
    feet=dict(count=4, size_mm=[17.2, 17.2], centres_mm=[[13.17, 13.17], [136.83, 13.17], [13.17, 136.83], [136.83, 136.83]]),
    engine=dict(
        body_color="#17171a",
        face_color="#17171a",
        top_color="#252528",
        legend_color="#e6e6e6",
        top_roughness=0.55,
        body_roughness=0.7,
        top_metalness=0.0,
        edge_round_mm=3.2,
        top_plate_inset_mm=5.0,
        top_plate_color="#252528",
    ),
)
P.materials = [
    dict(part="top plate", material="plastic (est)", finish="matt, smooth", color="#252528", src="GOLD"),
    dict(
        part="upper and lower case",
        material="ABS (est)",
        finish="fine texture, satin; underside smooth and glossy",
        color="#1c1c20",
        src="GOLD",
    ),
    dict(
        part="skin with the side buttons",
        material="silicone rubber",
        finish="matt, soft, catches dust",
        color="#17171a",
        src="GOLD",
    ),
    dict(part="arcade button ring", material="clear plastic", finish="polished, see-through", color="#dfe5ec", src="MACRO"),
    dict(part="arcade button plunger", material="plastic", finish="glossy", color="#151316", src="TOP"),
    dict(part="bank keys", material="clear plastic", finish="see-through, slightly frosted", color="#c9ced2", src="TOP"),
]
P.specs = dict(
    power="USB bus",
    connection="USB 2.0 type B",
    weight_kg=pub(0.916, "STORE", "2.02 lb"),
    controls="16 Sanwa arcade buttons, 4 bank keys, 6 side buttons, motion sensors for tilt and turn",
    lights="each arcade ring in any colour from two RGB LEDs, white light in the bank key of the chosen bank",
)
P.io = [dict(panel="front", what="USB type B", count=1)]
P.check("pitch of the arcade buttons, seven pictures against the board file", 30.0, 30.0, "KICAD", 0.5)
P.check("clear ring of the arcade button, fitted on the pictures", 27.2, 27.2, "SANWA", 1.0)
P.check("USB socket front, width measured on the gold pictures", 12.1, 12.0, "KICAD", 2.0)
P.check("width over the side buttons against 6 in", 151.7, 152.4, "STORE", 1.0)
P.check("case height without feet against 1.5 in (rounded by the maker)", 36.55, 38.1, "STORE", 5.0)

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


def sector(r0, r1, mid, wide, n=6):
    """a piece of a flat ring; mid = its middle in degrees from the rear, clockwise seen from above"""
    a = [math.radians(mid - wide / 2 + wide * i / n) for i in range(n + 1)]
    return [[round(r1 * math.sin(t), 3), round(-r1 * math.cos(t), 3)] for t in a] + [
        [round(r0 * math.sin(t), 3), round(-r0 * math.cos(t), 3)] for t in a[::-1]
    ]


# lower case: heights count from its underside, 12.05 above the desk
LOW_CORNER = dict(inset=[[4.2, 0], [0, 2.25], [0, 60]], w=153.2, d=153.2, r=18.2)
P.part(
    "bottom_case",
    "Lower case",
    "chassis",
    dict(w=SHELL, d=SHELL, h=photo(31.7, "WSIDE", "underside to the upper edge of the skin", 0.3)),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=photo(11.7, CAMS, "hard band under the skin", 0.4),
        band_height=photo(1.6, "WSIDE+LOW", "upright hard band under the skin, 14.3 to 15.9 above the desk", 0.3),
        chamfer_height=photo(2.25, "WSIDE+LOW", "sloping edge between the band and the underside", 0.3),
        chamfer_inset=photo(2.3, "WSIDE+LOW", "how far the underside stands back on every side", 0.4),
        underside_w=photo(144.8, "LOW+WSIDE", "flat underside", 0.6),
        underside_corner_r=photo(14.0, "LOW+WSIDE", "corner of the underside, larger than the corner of the wall", 2.0),
        wall_mm=T_WALL,
        floor_mm=est(2.5, "usual floor of a moulded case", 0.7),
        usb_opening_w=photo(14.6, "GOLD+HEAD", "opening round the USB socket", 0.6),
        usb_opening_h=photo(14.0, "GOLD+HEAD", "opening round the USB socket", 0.6),
    ),
    profile=dict(
        kind="case with a sloping lower edge and a wall that stands back behind the skin",
        base="underside of the case, 12.05 mm above the desk",
        c="photo",
        src="WSIDE",
        tol=0.4,
        solids=[
            dict(inset=[[2.3, 0], [0, 2.25], [0, 3.85]], w=149.4, d=149.4, r=11.7, within=LOW_CORNER),
            dict(box=[146.8, 146.8, 27.85], r=10.4, at=[0, 0, 3.85]),
            dict(box=[141.8, 141.8, 40], r=7.9, at=[0, 0, 2.5], cut=True),
            dict(box=[14.6, 14.0, 12], r=1.0, at=[0, 66, 18.05], axis=[0, 1, 0], cut=True),
        ],
    ),
    material="ABS (est)",
    colour="#1c1c20",
    finish="fine texture on the sloping edge, underside flat, smooth and glossy black",
    detail=[
        "The sloping edge runs round all four sides at 45 degrees; in the corners it is flatter, because the radius grows from 11.7 at the wall to about 14 at the underside.",
        "The four corner feet belong to this moulding (piece foot).",
        "A large light grey maker graphic is printed on the underside: leave it blank.",
    ],
    mount="holds the circuit board; the skin is stretched round its wall",
    refs=[
        ("WSIDE", "level view of the left end: band, sloping edge, underside"),
        ("LOW", "from desk level: sloping edge and feet"),
        ("STANDREAR", "glossy underside"),
        ("GOLD1", "corner"),
    ],
    build=[
        "Rounded box 149.4 x 149.4, corner radius 11.7, from 12.05 to 15.9 above the desk; slope the lower 2.25 mm in by 2.3 mm on every side.",
        "Trim the corners of the slope with the second body in within= so that the underside ends in a radius of 14.",
        "Let the wall behind the skin stand back to 146.8 and run it up to 43.75 above the desk; hollow it out.",
        "Cut the USB opening through the front wall and join the four feet to the underside.",
    ],
    unknown=[
        "screws, label and openings of the underside (no straight picture from below was found)",
        "wall and floor thickness",
        "height at which the two case halves meet: hidden behind the skin",
    ],
)

P.part(
    "foot",
    "Corner foot, moulded with the lower case",
    "foot",
    dict(
        w=photo(17.2, "LOW+GOLD2", "upright inner face to upright outer face", 0.7),
        d=photo(17.2, "LOW+GOLD1", "the same on the end", 0.7),
        h=FOOT,
    ),
    look=dict(type="foot"),
    dims=dict(
        contact_w=photo(4.1, "LOW", "flat patch that touches the desk, each way", 0.7),
        upright_outer_edge=photo(1.4, "LOW", "short upright step under the case before the slope starts", 0.3),
        slope_deg=photo(44.3, "LOW", "outer faces, from upright", 1.5),
        lower_edge_r=photo(6.4, "LOW", "rounding between slope and contact patch", 1.0),
        outer_corner_r_top=photo(8.1, "LOW", "outer corner seen from above, at the case", 1.0),
        outer_corner_r_bottom=photo(5.6, "LOW", "the same near the desk", 1.0),
        inner_fillet_r=photo(5.35, "LOW", "hollow rounding where the inner faces meet the underside", 1.0),
        inner_face_from_centre=photo(53.25, "LOW+GOLD2", "from the middle lines of the case to the two upright inner faces", 0.7),
    ),
    profile=None,
    material="ABS (est), one piece with the lower case",
    colour="#1a1a1d",
    finish="fine texture, satin; no rubber pad was seen",
    detail=[
        "A square block in each corner: the two faces toward the middle of the case are upright, the two outer faces run in at 44 degrees down to a small patch 4 x 4 mm at the inner corner.",
        "The white edition reads 0.5 to 0.9 mm larger at the slope than the black one.",
    ],
    mount="joined to the underside",
    refs=[
        ("LOW", "all four feet from desk level"),
        ("GOLD2", "front pair"),
        ("GOLD1", "front right foot from the corner"),
        ("WSIDE", "slope seen from the end"),
    ],
    build=[
        "Pull the side outline along the depth, and the same outline turned by 90 degrees along the width; keep the body both share.",
        "Round the sloping corner edge with radius 10.5 (the leaning outline in the list), the upright edge above it with 8.1.",
        "Fill the two inner angles under the case with radius 5.35.",
        "This drawing is the front right foot. Turn it by 90, 180 and 270 degrees for front left, rear left and rear right.",
    ],
    unknown=["whether a thin rubber pad is glued under the contact patch"],
)
# outline of the front right foot seen from the front: x to the outside, height above the desk; block centre 61.835 from the case centre
hw, top, start, k_slope, r_edge = 8.585, 12.05, 10.65, 0.976, 6.4
lean = math.degrees(math.atan2(1, k_slope))  # slope against the desk
x_foot = hw - k_slope * start  # where the slope would meet the desk
t = r_edge * math.tan(math.radians(lean / 2))
SIDE = [[-hw, 0]] + arc(x_foot - t, r_edge, r_edge, -90, -90 + lean, 10) + [[hw, start], [hw, top], [-hw, top]]
edge = [-0.41493 * -1, 0.41493, -0.80976]  # direction in which the sloping corner edge looks
half = math.radians(59.6)
r_corner = 10.5
apex = r_corner / math.sin(half)
CORNER = (
    [[-70, -70 / math.tan(half)]]
    + [
        [round(r_corner * math.sin(a), 3), round(-apex + r_corner * math.cos(a), 3)]
        for a in [(math.pi / 2 - half) * (i / 8) for i in range(-8, 9)]
    ]
    + [[70, -70 / math.tan(half)], [70, -120], [-70, -120]]
)
fil = 5.35
HOLLOW = [[-hw + 0.2, top - fil]] + [[-hw, top - fil]] + arc(-hw - fil, top - fil, fil, 0, 90, 8)[1:] + [[-hw + 0.2, top]]
P.parts["foot"]["profile"] = dict(
    kind="corner block: two crossed outlines, a rounded sloping corner, hollow fillets on the inside",
    base="the desk",
    c="photo",
    src="LOW",
    tol=0.6,
    solids=[
        dict(
            pts=SIDE,
            d=2 * hw,
            within=[
                dict(pts=SIDE, d=60, turn=90),
                dict(pts=CORNER, d=120, axis=edge, at=[hw, hw, start]),
                dict(box=[40, 40, top], r=8.1, at=[hw - 20, hw - 20, 0]),
            ],
        ),
        dict(pts=HOLLOW, d=2 * hw, within=dict(pts=SIDE, d=60, turn=90)),
        dict(pts=HOLLOW, d=2 * hw, turn=90, within=dict(pts=SIDE, d=60)),
        dict(
            rz=[[0.01, top - fil]]
            + [
                [round(fil - fil * math.cos(math.radians(a)), 3), round(top - fil + fil * math.sin(math.radians(a)), 3)]
                for a in range(10, 91, 10)
            ]
            + [[0.01, top]],
            at=[-hw, -hw, 0],
        ),
    ],
)

SKIN_H = photo(27.85, "WSIDE+CORNER", "lower seam 15.9 to upper seam 43.75 above the desk", 0.3)
P.part(
    "skin",
    "Silicone skin round the four sides",
    "strip",
    dict(w=W, d=D, h=SKIN_H),
    look=dict(type="strip"),
    dims=dict(
        corner_r=R_CASE,
        stands_proud=photo(0.3, "WSIDE+CORNER", "over the hard bands above and below", 0.15),
        thickness=T_SKIN,
        usb_cutout_w=photo(16.7, "HEAD+GOLD", "cut-out for the hard USB frame", 0.3),
        usb_cutout_h=photo(16.0, "HEAD+GOLD", "cut-out for the hard USB frame", 0.3),
        usb_cutout_r=photo(1.8, "HEAD", "its corners", 0.4),
        edge_r=est(0.35, "upper and lower edge look slightly rounded, too small to measure", 0.2),
    ),
    profile=dict(
        kind="closed band, rounded square, with one cut-out",
        base="lower seam, 15.9 mm above the desk",
        c="photo",
        src="WSIDE",
        tol=0.3,
        solids=[
            dict(inset=[[0.35, 0], [0.1, 0.1], [0, 0.35], [0, 27.5], [0.1, 27.75], [0.35, 27.85]], w=150, d=150, r=12),
            dict(box=[147, 147, 30], r=10.5, at=[0, 0, -1], cut=True),
            dict(box=[16.7, 16.0, 8], r=1.8, at=[0, 70, 14.2], axis=[0, 1, 0], cut=True),
        ],
    ),
    material="silicone rubber",
    colour="#17171a",
    finish="matt, soft, a little dust shows on it",
    detail=[
        "One seamless band. Its upper edge is a thin, slightly uneven moulding line right under the hard band of the upper case.",
        "The six side buttons are domes of the same rubber (piece side_key).",
        "Rear wall: the maker logo is moulded in the middle, 13 mm wide and 15 mm high. Leave that zone blank.",
    ],
    mount="held between the edges of the upper and the lower case",
    refs=[
        ("WSIDE", "band with three domes, seams"),
        ("CORNER", "front left corner"),
        ("STANDREAR2", "rear wall and left end"),
        ("PRESS", "front with the USB cut-out"),
    ],
    build=[
        "Band 150 x 150, corner radius 12, 27.85 high, edges rounded by 0.35.",
        "Cut the window for the USB frame in the front wall: middle x 75, 30.1 above the desk.",
        "Put the six domes on the ends.",
    ],
    unknown=["thickness", "how it is held inside"],
)

P.part(
    "top_case",
    "Upper case: frame with the sloping upper edge",
    "chassis",
    dict(w=SHELL, d=SHELL, h=photo(4.25, "WSIDE+GOLD+CORNER", "upper seam of the skin to the flat rim", 0.3)),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=photo(11.7, CAMS, "over the hard band", 0.4),
        band_height=photo(1.05, "WSIDE+CORNER", "smooth upright band over the skin, 43.75 to 44.8 above the desk", 0.2),
        chamfer=photo(3.25, CAMS, "45 degree edge, as high as it is wide", 0.3),
        rim_width=photo(1.1, CAMS, "flat rim between the sloping edge and the gap round the plate", 0.3),
        rim_below_plate=photo(0.6, "GOLD+CORNER+MACRO", "the plate stands over the rim", 0.2),
        opening_for_plate_w=photo(140.7, CAMS, "inside of the rim", 0.4),
        opening_for_plate_r=photo(7.5, CAMS, "inside of the rim", 0.5),
    ),
    profile=dict(
        kind="square frame with a 45 degree edge and an opening for the plate",
        base="upper seam of the skin, 43.75 mm above the desk",
        c="photo",
        src="GOLD",
        tol=0.3,
        solids=[
            dict(inset=[[0, 0], [0, 1.05], [3.25, 4.25]], w=149.4, d=149.4, r=11.7),
            dict(box=[140.7, 140.7, 10], r=7.5, at=[0, 0, -1], cut=True),
            dict(xy=rounded_rect(146.8, 146.8, 10.4), holes=[rounded_rect(134, 134, 4)], h=2.0, at=[0, 0, 0.85]),
        ],
    ),
    material="ABS (est)",
    colour="#1e1d21",
    finish="fine texture on the sloping edge, smooth upright band",
    detail=["The ledge under the plate is not to be seen: est.", "Dark gap of 0.35 mm all round between rim and plate."],
    mount="closes the case from above and holds the skin",
    refs=[
        ("GOLD", "front edge, rim and plate gap"),
        ("CORNER", "corner over the front left"),
        ("MACRO", "level of plate and rim"),
        ("TOP", "rim and gap from above"),
    ],
    build=[
        "Rounded box 149.4 x 149.4, corner radius 11.7, 1.05 mm upright, then 45 degrees in by 3.25 mm.",
        "Cut the square opening 140.7 with corner radius 7.5 through it.",
        "Add a ledge 2 mm under the rim that carries the plate (est).",
    ],
    unknown=["ledge, wall and snap or screw points inside"],
)

GX = [photo(v, CAMS, "column of arcade buttons", 0.3) for v in (30, 60, 90, 120)]
GY = [photo(v, CAMS, "row of arcade buttons", 0.3) for v in (34.6, 64.6, 94.6, 124.6)]
BANK_Y = photo(13.35, "TOP+GOLD+STANDING", "middle of the bank keys", 0.3)
HOLE = photo(24.0, "SANWA", "mounting hole of the 24 mm button; hidden under the ring", 0.2)
P.part(
    "top_plate",
    "Top plate with the button holes",
    "plate",
    dict(
        w=photo(140.0, CAMS, "edge to edge", 0.3),
        d=photo(140.0, CAMS, "edge to edge", 0.3),
        h=est(2.0, "a Sanwa snap-in button takes 3.9 mm at most; the edge shows only 0.6 mm", 1.0),
    ),
    look=dict(type="plate"),
    dims=dict(
        corner_r=photo(7.15, CAMS, "corner of the plate", 0.5),
        gap_round_it=photo(0.35, "GOLD+CORNER", "dark line between plate and rim", 0.15),
        button_holes_dia=HOLE,
        bank_openings_w=photo(22.5, "TOP+GOLD", "four openings for the bank keys", 0.4),
        bank_openings_d=photo(6.8, "TOP+GOLD", "four openings for the bank keys", 0.4),
    ),
    profile=dict(
        kind="flat plate with 16 round and 4 long holes",
        base="its underside",
        c="photo",
        src="TOP",
        tol=0.3,
        xy=rounded_rect(140, 140, 7.15),
        holes=[
            [
                [
                    round(float(x) - 75 + 12 * math.cos(math.radians(a)), 3),
                    round(float(y) - 75 + 12 * math.sin(math.radians(a)), 3),
                ]
                for a in range(0, 360, 10)
            ]
            for y in GY
            for x in GX
        ]
        + [
            [[round(q[0] + float(x) - 75, 3), round(q[1] + float(BANK_Y) - 75, 3)] for q in rounded_rect(22.5, 6.8, 1.2, 4)]
            for x in GX
        ],
    ),
    material="plastic (est)",
    colour="#252528",
    finish="matt, smooth, no printing at all",
    detail=["Nothing is printed on it.", "Edges sharp, no bevel to be seen."],
    mount="lies in the opening of the upper case; the arcade buttons snap into it",
    refs=[("TOP", "outline and holes from above"), ("GOLD", "edge and gap"), ("CORNER", "corner")],
    build=[
        "Plate 140 x 140, corner radius 7.15; its top is the highest flat face, 48.6 above the desk.",
        "Sixteen round holes of 24 mm, pitch 30.0 both ways, first one at x 30, y 34.6.",
        "Four long openings 22.5 x 6.8 near the rear edge.",
    ],
    unknown=["thickness", "material (plastic or painted metal)"],
)

RING = [
    [9.9, 0],
    [13.6, 0],
    [13.6, 0.3],
    [13.0, 1.57],
    [12.0, 2.37],
    [11.0, 2.75],
    [10.6, 2.8],
    [10.1, 2.8],
    [9.9, 2.6],
    [9.9, 0],
]
P.part(
    "arcade_ring",
    "Arcade button housing with the clear ring",
    "ring",
    dict(
        dia=drw(27.2, "SANWA", "flange; the pictures give 27.2 too", 0.1),
        h=drw(2.8, "SANWA", "flange over the panel; the pictures give 2.8 too", 0.1),
    ),
    look=dict(type="ring"),
    dims=dict(
        opening_dia=HOLE,
        inner_dia=photo(19.8, "MACRO+TOP", "hole for the plunger", 0.4),
        outer_edge_height=photo(0.3, "MACRO", "upright edge on the plate before the curve starts", 0.15),
        blocks=8,
        block_pitch_deg=photo(45, "TOP+MACRO", "eight blocks inside the ring", 1),
        block_wide_deg=photo(39, "MACRO", "one block; the slot between two is 6 degrees, 1.3 to 1.9 mm", 3),
        block_height=photo(1.2, "MACRO", "over the plate", 0.4),
        body_dia=drw(23.5, "SANWA", "body under the panel", 0.1),
        body_below_panel=drw(18.2, "SANWA", "body under the panel", 0.1),
        turned_deg=tp(-15, "KICAD", "the whole button stands turned 15 degrees counter-clockwise seen from above", 1),
    ),
    profile=dict(
        kind="turned clear ring, eight blocks inside it, body under the plate",
        base="top of the plate; the body hangs below",
        c="photo",
        src="MACRO",
        tol=0.15,
        solids=[
            dict(rz=RING, colour="#dfe5ec", alpha=0.32),
            *[
                dict(xy=sector(10.4, 13.0, 22.5 + 45 * i, 39), h=1.2, at=[0, 0, 0.02], colour="#c9d2dc", alpha=0.45)
                for i in range(8)
            ],
            dict(rz=[[9.9, -18.2], [11.75, -18.2], [11.75, -0.02], [9.9, -0.02], [9.9, -18.2]], colour="#cfd6dd", alpha=0.45),
        ],
    ),
    material="clear polycarbonate (est)",
    colour="#dfe5ec",
    finish="polished, fully see-through; light bends in its curved edge",
    light=dict(
        colour="#2f7bff",
        where="the whole clear ring glows, brightest left and right where the two LEDs sit; any RGB colour, blue in the maker's pictures",
        off="clear, light grey, the dark plate and the blocks inside show through",
    ),
    detail=[
        "Eight blocks with narrow slots stand inside the ring on the plate. One slot points along the button's own axis, which is turned 15 degrees counter-clockwise on the board.",
        "The curved top has no edge: it runs from the foot at 13.6 mm radius to a small flat at 10.6 mm.",
    ],
    mount="snaps into a 24 mm hole of the plate, two pins are soldered to the board",
    refs=[
        ("MACRO", "ring from close by with the blocks inside"),
        ("SANWA", "maker's drawing with all sizes"),
        ("CLOSE", "ring lit"),
        ("TOP", "16 rings from above"),
    ],
    build=[
        "Turn the ring profile. Use glass with refraction 1.58, not a grey plastic.",
        "Put the eight blocks inside it, 39 degrees wide, 45 degrees apart, the first 22.5 degrees off the axis.",
        "Add the round body 23.5 x 18.2 under the plate.",
        "Turn the finished button by 15 degrees counter-clockwise.",
    ],
    unknown=[
        "exact Sanwa type: the store says genuine Sanwa; the clear version OBSC-24 has the same outside, its own drawing was not found"
    ],
    standard="arcade_button_sanwa_obsf24",
    maker_part="Sanwa 24 mm snap-in button (OBSF-24 size)",
)
CAP = [
    [0, 0],
    [9.75, 0],
    [9.75, 3.25],
    [9.6, 3.4],
    [9.25, 3.5],
    [9.25, 3.95],
    [9.42, 4.05],
    [9.42, 5.0],
    [9.28, 5.3],
    [9.0, 5.5],
    [8.5, 5.6],
    [6, 5.72],
    [0, 5.8],
]
P.part(
    "arcade_plunger",
    "Arcade button plunger",
    "button",
    dict(
        dia=drw(19.5, "SANWA", "plunger; the pictures give 19.5 at the foot and 18.84 at the cap", 0.1),
        h=drw(5.8, "SANWA", "over the panel; the pictures give 5.8 too", 0.1),
    ),
    look=dict(type="button", style="transport", light="#2f7bff", cap_color="#151316", ring_dia=27.2, hole_dia=27.2),
    dims=dict(
        ring_top_above_plate=drw(2.8, "SANWA", "level at which it leaves the ring", 0.1),
        groove_z0=photo(3.5, "MACRO", "narrow groove round the cap, lower edge", 0.15),
        groove_z1=photo(3.95, "MACRO", "narrow groove round the cap, upper edge", 0.15),
        groove_depth=photo(0.3, "MACRO", "seen edge-on only", 0.2),
        cap_dia=photo(18.84, "MACRO+GOLD", "cap over the groove", 0.15),
        flat_top_dia=photo(17.0, "MACRO", "nearly flat top; it rises 0.2 mm to the middle", 0.6),
    ),
    profile=dict(kind="revolve", rz=CAP, base="top of the plate", c="photo", src="MACRO", tol=0.12),
    material="plastic; metal-coated on the gold edition",
    colour="#151316",
    finish="glossy black, sharp reflections; gold mirror finish (#e0c27a) on the 2018 edition, white on the white edition",
    detail=["Very slightly domed top.", "The plunger itself never lights up."],
    motion=dict(kind="press", axis="z", travel_mm=pub(1.0, "STORE", "as the maker states it")),
    mount="slides in the clear housing on the switch SW-68",
    refs=[("MACRO", "side outline with the groove"), ("SANWA", "maker's drawing"), ("TOP", "black plungers from above")],
    build=[
        "Turn the profile.",
        "Keep the groove sharp: it catches a thin line of light all round.",
        "Press travel 1 mm straight down.",
    ],
    unknown=["shape of the hidden lower part"],
    standard="arcade_button_sanwa_obsf24",
)
P.part(
    "arcade_switch",
    "Switch block under the arcade button",
    "switch",
    dict(
        w=drw(15.0, "SANWA", "switch block between the tabs, read off the side view", 1.5),
        d=est(8.0, "short side of the block, not shown in the drawing", 2),
        h=drw(13.8, "SANWA", "end of the body 18.2 to the tips of the tabs 32 under the panel", 0.3),
    ),
    look=dict(type="switch"),
    dims=dict(
        tab_w=tp(4.4, "KICAD", "slots in the board for the two solder tabs", 0.2),
        tab_pitch=tp(8.5, "KICAD", "between the two tabs", 0.3),
        tab_t=tp(0.5, "KICAD", "slots are 0.7 wide", 0.2),
    ),
    profile=dict(
        kind="block with two flat tabs that go through the board",
        base="tips of the tabs, 32 mm under the plate",
        c="drw",
        src="SANWA",
        tol=1.0,
        solids=[
            dict(box=[15, 8, 5.4], r=0.5, at=[0, 0, 8.4], colour="#1b1b1c"),
            dict(box=[0.5, 4.4, 8.6], at=[-4.25, 1.1, 0], colour="#c8c8c4", metal=True),
            dict(box=[0.5, 4.4, 8.6], at=[4.25, -1.1, 0], colour="#c8c8c4", metal=True),
        ],
    ),
    material="plastic block, tinned brass tabs",
    colour="#1b1b1c",
    finish="matt, hidden inside the case",
    refs=[
        ("SANWA", "side view with tabs"),
        ("KICAD", "slots for the tabs, turned 15 degrees"),
        ("BOARDBACK", "solder points of the tabs"),
    ],
    build=["Hidden: a plain block with two tabs is enough.", "The tabs pass through the board."],
    unknown=["exact outline of the switch"],
)
P.part(
    "rgb_led",
    "RGB LED for the ring light",
    "led",
    dict(
        w=tp(3.5, "std:led_smd_3528", "usual body on these solder pads", 0.2),
        d=tp(2.8, "std:led_smd_3528", "usual body on these solder pads", 0.2),
        h=est(1.9, "usual height of this LED size", 0.3),
    ),
    look=dict(type="led"),
    dims=dict(
        outline_on_board_w=tp(4.0, "KICAD", "with the solder ends", 0.2),
        outline_on_board_d=tp(3.0, "KICAD", "outline on the board", 0.2),
    ),
    material="white plastic with a clear window",
    colour="#e9e9e4",
    finish="hidden; only its light is seen through the ring",
    light=dict(colour="#2f7bff", where="two under every arcade ring, one toward the left and one toward the right"),
    refs=[("KICAD", "32 places"), ("BOARD", "photo of the real board"), ("CLOSE", "light in the rings")],
    build=[
        "Two for each arcade button, 9 mm to the left and 9.5 mm to the right of its middle, on the board.",
        "In Blender let the ring itself glow, brighter at these two sides.",
    ],
    unknown=["maker and type"],
)

KEY_H = photo(1.2, "GOLD+STANDING+CORNER", "top of the clear key over the plate", 0.2)
P.part(
    "bank_key",
    "Bank key, clear",
    "button",
    dict(w=photo(22.0, "TOP+GOLD+STANDING", "clear cap", 0.3), d=photo(5.8, "TOP+GOLD+STANDING", "clear cap", 0.3), h=KEY_H),
    look=dict(type="button", style="rect lit_full", light="#f4f6ff", cap_color="#c9ced2"),
    dims=dict(
        opening_w=photo(22.5, "TOP+GOLD", "opening in the plate", 0.4),
        opening_d=photo(6.8, "TOP+GOLD", "opening in the plate", 0.4),
        opening_corner_r=photo(1.2, "TOP", "opening in the plate", 0.4),
        corner_r=photo(0.8, "TOP", "cap", 0.4),
        dish_w=photo(19.4, "TOP+GOLD", "long hollow in its top", 0.5),
        dish_d=photo(3.8, "TOP+GOLD", "long hollow in its top", 0.5),
        dish_depth=photo(0.9, "GOLD+STANDING", "long hollow in its top", 0.3),
        lever_w=tp(28.0, "KICAD", "hidden plate of the key, drawn on the board plan", 0.5),
        lever_d=tp(18.0, "KICAD", "hidden plate of the key, drawn on the board plan", 0.5),
        peg_dia=tp(2.0, "KICAD", "two pegs in the board on which it tips", 0.2),
        peg_pitch=tp(22.0, "KICAD", "between the two pegs", 0.2),
    ),
    profile=dict(
        kind="clear bar with a long hollow in its top, on a hidden lever plate",
        base="top of the plate; the hidden part goes down to the board",
        c="photo",
        src="GOLD",
        tol=0.3,
        solids=[
            dict(box=[22.0, 5.8, 20.2], r=0.8, bevel=0.2, at=[0, 0, -19.0], colour="#d3d8dc", alpha=0.42),
            dict(box=[19.4, 3.8, 5], r=0.6, at=[0, 0, 0.3], cut=True),
            dict(box=[28, 18, 1.8], r=0.8, at=[0, 2.75, -20.8], colour="#c3c9ce", alpha=0.42),
            dict(cyl=[2.0, 4.2], at=[-11, 11.75, -24.9], colour="#c3c9ce", alpha=0.42),
            dict(cyl=[2.0, 4.2], at=[11, 11.75, -24.9], colour="#c3c9ce", alpha=0.42),
        ],
    ),
    material="clear plastic (est polycarbonate)",
    colour="#c9ced2",
    finish="see-through, a little frosted",
    light=dict(
        colour="#f4f6ff",
        where="the whole key of the chosen bank shines white, brightest in the hollow",
        off="clear grey, the dark inside shows through",
    ),
    detail=["The long hollow leaves a rim of about 1.2 mm all round.", "In the pictures the first key from the left is lit."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "usual travel of a small tact switch with a lever", 0.3)),
    mount="tips on two pegs in the board and presses a tact switch",
    refs=[
        ("TOP", "four keys from above, the first one lit"),
        ("GOLD", "height and hollow"),
        ("STANDING", "keys from the rear, the fourth one lit"),
        ("KICAD", "lever, pegs, switch and LED on the board plan"),
    ],
    build=[
        "Clear bar 22.0 x 5.8 that stands 1.2 mm over the plate; sink the hollow 0.9 mm deep.",
        "Lit key: white glow from inside; the other three: glass look.",
        "The lever plate under it is hidden.",
    ],
    unknown=["exact shape of the hidden lever"],
)
P.part(
    "bank_led",
    "White LED under a bank key",
    "led",
    dict(
        w=tp(3.2, "KICAD", "solder pads of a 1206 LED, 3.2 apart", 0.2),
        d=tp(1.6, "KICAD", "1206 LED", 0.2),
        h=est(1.1, "usual height of a 1206 LED", 0.3),
    ),
    look=dict(type="led"),
    material="white and clear plastic",
    colour="#eceade",
    finish="hidden under the clear key",
    light=dict(colour="#f4f6ff", where="shines up through the bank key"),
    refs=[("KICAD", "four places"), ("BOARD", "photo of the real board"), ("STANDING", "lit key")],
    build=["One under each bank key; let the key glow instead of the LED."],
    unknown=["type"],
)
P.part(
    "tact_switch",
    "Tact switch under a bank key",
    "switch",
    dict(
        w=tp(6.0, "KICAD", "PTS645 body", 0.1),
        d=tp(6.0, "KICAD", "PTS645 body", 0.1),
        h=est(4.3, "lowest version of this 6 mm switch", 1.0),
    ),
    look=dict(type="switch"),
    dims=dict(plunger_dia=tp(3.5, "KICAD", "round button on it", 0.1)),
    profile=dict(
        kind="square body with a round button",
        base="the board",
        c="3p",
        src="KICAD",
        tol=0.3,
        solids=[
            dict(box=[6, 6, 3.5], r=0.2, colour="#1a1a1a"),
            dict(cyl=[3.5, 0.8], at=[0, 0, 3.5], colour="#2a2a2a"),
            dict(box=[9.5, 0.7, 0.2], at=[0, -2.25, 0], colour="#c8c8c4", metal=True),
            dict(box=[9.5, 0.7, 0.2], at=[0, 2.25, 0], colour="#c8c8c4", metal=True),
        ],
    ),
    material="plastic and tinned steel",
    colour="#1a1a1a",
    finish="matt, hidden",
    refs=[("KICAD", "four places, type C&K PTS645"), ("BOARD", "photo of the real board")],
    build=["Hidden: plain body with a round button."],
    unknown=["height version"],
)

dome_r, dome_h = 6.15, 0.85
big = (dome_r**2 + dome_h**2) / (2 * dome_h)
DOME = [[0, 0]] + [
    [
        round(dome_r * math.cos(math.radians(a)), 3),
        round(math.sqrt(big**2 - (dome_r * math.cos(math.radians(a))) ** 2) - (big - dome_h), 3),
    ]
    for a in range(0, 91, 9)
]
DOME[-1][0] = 0
P.part(
    "side_key",
    "Side button: dome of the skin",
    "button",
    dict(
        dia=photo(12.3, "WSIDE+CORNER+STANDREAR2", "edge of the dome", 0.6),
        protrude=photo(0.85, "CORNER+WREAR+STANDREAR2", "middle of the dome over the skin", 0.15),
    ),
    look=dict(type="button", style="rubber unlit", cap_color="#17171a"),
    profile=dict(kind="revolve", rz=DOME, base="outside of the skin", c="photo", src="WSIDE", tol=0.15),
    dims=dict(dome_radius=photo(22.7, "WSIDE+CORNER", "ball radius of the dome, from its width and height", 3)),
    material="silicone rubber, one piece with the skin",
    colour="#17171a",
    finish="matt like the skin, no sign on it, no light",
    detail=["The edge has no gap: the dome grows out of the band with a very slight kink."],
    motion=dict(kind="press", axis="toward the middle of the case", travel_mm=est(0.5, "rubber over a tact switch", 0.3)),
    mount="part of the skin; a tact switch that lies on its side is behind it",
    refs=[
        ("WSIDE", "three domes on the left end"),
        ("CORNER", "domes from the front left"),
        ("STANDREAR2", "domes against the light"),
        ("GOLD1", "right end"),
    ],
    build=[
        "Ball cap 12.3 mm wide and 0.85 mm high, joined to the skin.",
        "Three on each end: middles 20 mm apart, 29.8 above the desk.",
    ],
)
P.part(
    "side_switch",
    "Tact switch behind a side button",
    "switch",
    dict(
        w=tp(7.5, "KICAD", "PTS645 lying type, along the wall", 0.2),
        d=tp(6.8, "KICAD", "PTS645 lying type, away from the wall", 0.3),
        h=est(7.2, "usual height of this lying switch", 0.8),
    ),
    look=dict(type="switch"),
    dims=dict(plunger_dia=tp(3.5, "KICAD", "round button on it", 0.1)),
    profile=dict(
        kind="switch in a bent steel holder",
        base="the board",
        c="3p",
        src="KICAD",
        tol=0.4,
        solids=[
            dict(box=[7.5, 3.45, 7.2], r=0.2, at=[0, -0.86, 0], colour="#1a1a1a"),
            dict(box=[7.5, 0.3, 7.0], at=[0, 1.1, 0], colour="#c8c8c4", metal=True),
            dict(cyl=[3.5, 1.3], at=[0, -2.59, 4.0], axis=[0, -1, 0], colour="#2a2a2a"),
        ],
    ),
    material="plastic and tinned steel",
    colour="#1a1a1a",
    finish="matt, hidden",
    refs=[("KICAD", "six places, type C&K PTS645, lying"), ("BOARD", "photo of the real board")],
    build=["Hidden: plain body; the round button points to the outside."],
    unknown=["length version of the button"],
)

USB_Z = photo(29.2, "HEAD+GOLD", "middle of the socket above the desk", 0.4)
P.part(
    "usb_frame",
    "Hard frame round the USB socket",
    "bezel",
    dict(
        w=photo(16.4, "HEAD+GOLD", "outside, 0.15 less than the cut-out on every side", 0.3),
        d=photo(15.7, "HEAD+GOLD", "outside height", 0.3),
        h=photo(3.0, "PRESS+HEAD", "as deep as one can see into it, at least", 0.8),
    ),
    look=dict(type="bezel"),
    dims=dict(
        inner_w=photo(14.6, "HEAD+GOLD", "opening", 0.6),
        inner_h=photo(14.0, "HEAD+GOLD", "opening", 0.6),
        corner_r=photo(1.65, "HEAD", "outside corners", 0.4),
        gap_line=photo(0.15, "HEAD+PRESS", "fine dark line between frame and skin", 0.1),
    ),
    profile=dict(
        kind="square frame with an opening",
        base="3 mm behind the front wall; its face is level with the skin",
        c="photo",
        src="HEAD",
        tol=0.3,
        xy=rounded_rect(16.4, 15.7, 1.65),
        holes=[rounded_rect(14.6, 14.0, 0.8)],
    ),
    material="ABS (est), part of the case",
    colour="#1a1a1d",
    finish="satin, a little smoother than the skin",
    detail=["Its face is level with the skin; a fine dark line runs round it."],
    mount="grows out of the front wall of the case through the window of the skin (which half it belongs to is not known)",
    refs=[
        ("HEAD", "frame and socket from the front corner"),
        ("PRESS", "frame with the plug in it"),
        ("GOLD2", "straight from the front"),
    ],
    build=["Frame 16.4 x 15.7 with an opening 14.6 x 14.0, level with the skin.", "Leave 0.15 mm of dark gap to the skin."],
    unknown=["how deep the opening goes"],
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
        w=photo(12.0, "HEAD+GOLD", "metal front; standard size", 0.15),
        hgt=photo(10.9, "HEAD+GOLD", "metal front; standard size", 0.2),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_in_metal_w=tp(8.45, "std:usb_b_receptacle", "USB 2.0 standard; the pictures give 8.5", 0.1),
        opening_in_metal_h=tp(7.78, "std:usb_b_receptacle", "USB 2.0 standard; the pictures give 8.0", 0.1),
        upper_corner_cut=tp(1.63, "std:usb_b_receptacle", "both upper corners, 45 degrees", 0.05),
        tongue_w=tp(5.6, "std:usb_b_receptacle", "USB 2.0 standard; the pictures give 5.8", 0.1),
        tongue_h=tp(3.18, "std:usb_b_receptacle", "USB 2.0 standard; the pictures give 3.3", 0.05),
        front_behind_wall=photo(1.4, "HEAD+GOLD", "metal front behind the face of the skin", 0.5),
        depth_on_board=tp(16.4, "KICAD", "Lumberg 2411 02 outline", 0.3),
        side_notches=photo(0.4, "HEAD", "two small notches on each side of the opening, 1.2 over and 2.4 under the middle", 0.2),
    ),
    profile=dict(
        kind="metal box with the type B opening",
        base="its metal front, 1.4 mm behind the wall",
        c="3p",
        src="std:usb_b_receptacle",
        tol=0.2,
        solids=[
            dict(xy=rounded_rect(12.0, 10.9, 0.9), holes=[OPENING], h=0.4, at=[0, 0, -0.4], colour="#d5d2c6", metal=True),
            dict(
                xy=rounded_rect(12.0, 10.9, 0.9),
                holes=[rounded_rect(11.3, 10.2, 0.6)],
                h=16.0,
                at=[0, 0, -16.4],
                colour="#c9c7bd",
                metal=True,
            ),
            dict(xy=rounded_rect(11.2, 10.1, 0.5), holes=[OPENING], h=8.5, at=[0, 0, -8.9], colour="#0b0b0c"),
            dict(box=[11.2, 10.1, 7.0], at=[0, 0, -15.9], colour="#0b0b0c"),
            dict(box=[5.6, 3.18, 8.4], r=0.2, at=[0, -0.8, -8.9], colour="#5a5a5e"),
        ],
    ),
    material="nickel-plated steel, black plastic inside",
    colour="#d5d2c6",
    finish="bright metal front, dark inside, grey tongue; the shell looks pale gold on the gold edition",
    refs=[
        ("HEAD", "front of the socket"),
        ("GOLD2", "straight from the front"),
        ("GOLD", "colour of the metal"),
        ("KICAD", "type and place on the board"),
    ],
    build=[
        "Metal front 12.0 x 10.9 with the type B opening, cut corners up.",
        "Black inside, grey tongue 5.6 x 3.18, its middle 0.8 over the middle of the opening.",
    ],
    standard="usb_b_receptacle",
    unknown=["maker of the socket"],
)

X0, X1 = 7, 143  # board: 136 x 135, packet coordinates
EDGE = [[82, 24]]
for a in (88, 103, 118, 133, 148, 163, 178, 193):
    EDGE += [[a, 24], [a, 25], [a + 3, 25], [a + 3, 24]]
EDGE += [[202, 24], [202, 34], [210, 34], [210, 148], [202, 148], [202, 159], [82, 159], [82, 148], [74, 148], [74, 34], [82, 34]]
own = lambda bx, by: [round(bx - 142, 3), round(by - 91.5, 3)]  # from the middle of the board
circle = lambda bx, by, r, n=20: [
    [round(own(bx, by)[0] + r * math.cos(2 * math.pi * i / n), 3), round(own(bx, by)[1] + r * math.sin(2 * math.pi * i / n), 3)]
    for i in range(n)
]
PCB_TOP = photo(23.75, "HEAD+GOLD", "from the middle of the USB socket, which stands 5.45 over the board", 0.6)
P.part(
    "pcb",
    "Circuit board",
    "other",
    dict(w=cad(136, "board outline"), d=cad(135, "board outline"), h=est(1.6, "usual board", 0.1)),
    look=dict(type="panel"),
    dims=dict(
        corner_notch_rear=cad(10, "8 wide, 10 deep"),
        corner_notch_front=cad(11, "8 wide, 11 deep"),
        mounting_hole_dia=cad(3.2, "four holes for M3 screws, 60 mm square"),
        mounting_hole_pitch=cad(60, "both ways"),
        rear_slots_w=cad(3, "eight slots 3 x 1 in the rear edge"),
    ),
    profile=dict(
        kind="flat board with cut corners",
        base="its underside",
        c="3p",
        src="KICAD",
        tol=0.2,
        xy=[own(*q) for q in EDGE],
        holes=[circle(x, y, 1.6) for x in (112, 172) for y in (68, 128)]
        + [[own(bx + a, 33 + b) for a, b in ((-1.5, 7.5), (1.5, 7.5), (1.5, 10.5), (-1.5, 10.5))] for bx in (97, 127, 157, 187)]
        + [circle(bx + s, 42, 1.0) for bx in (97, 127, 157, 187) for s in (-11, 11)],
    ),
    material="glass fibre board",
    colour="#101418",
    finish="solder lacquer, hidden inside the case",
    mount="screwed to the case with four M3 screws",
    refs=[
        ("KICAD", "outline, holes and all places"),
        ("BOARD", "photo of the upper side"),
        ("BOARDBACK", "photo of the lower side"),
        ("SCHEMATIC", "circuit"),
    ],
    build=["Outline from the list, 1.6 thick, all parts on the upper side.", "Hidden: only needed for an exploded or cut view."],
    unknown=["colour under the case edge: the photos show one board only"],
)
CHIP = lambda id, name, w, d, h, why, what, places: P.part(
    id,
    name,
    "other",
    dict(w=cad(w, why, 0.1), d=cad(d, why, 0.1), h=est(h, "usual height of this package", 0.2)),
    look=dict(type="chip"),
    material="black epoxy, tinned legs",
    colour="#18181a" if "crystal" not in id else "#c8c8c4",
    finish="matt, hidden inside the case",
    detail=[what],
    refs=[("KICAD", "place, size and type"), ("BOARD", "photo of the real board"), ("SCHEMATIC", "what it does")],
    build=[f"Plain block on the board, {places}. Only needed for an exploded view."],
)
CHIP("chip_main", "Main chip ATmega32U4", 10, 10, 1.1, "TQFP-44 body", "Runs the unit and the USB port.", "one")
CHIP("chip_led_driver", "LED driver TLC59461", 9.7, 4.4, 1.1, "HTSSOP-28 body", "Drives the RGB LEDs.", "three")
CHIP("chip_key_reader", "Key reader 74HC165", 5.0, 4.4, 1.1, "TSSOP-16 body", "Reads the buttons.", "three")
CHIP("chip_gyro", "Turn sensor ITG-3200", 4, 4, 0.9, "QFN-24 body", "Feels turning.", "one")
CHIP(
    "chip_motion",
    "Tilt sensor MMA8453Q",
    3,
    3,
    0.9,
    "QFN-16 body; a second chip of the same size is the compass",
    "Feels tilting.",
    "two",
)
CHIP("chip_crystal", "16 MHz crystal", 11.4, 4.7, 4.0, "HC49 body", "Clock of the main chip.", "one")
P.part(
    "screw_m3",
    "Screw M3 for the circuit board",
    "screw",
    dict(
        dia=pub(5.6, "std:screw_pan_phillips_iso7045", "pan head, largest", 0.3),
        h=pub(2.4, "std:screw_pan_phillips_iso7045", "pan head", 0.2),
    ),
    look=dict(type="screw"),
    dims=dict(hole_in_board=cad(3.2, "clearance hole for M3"), length=est(8, "through a 1.6 mm board into the case", 3)),
    profile=dict(
        kind="pan head with a thread under it",
        base="underside of the head",
        c="est",
        src="KICAD",
        tol=0.5,
        solids=[
            dict(rz=[[0, 0], [2.8, 0], [2.8, 0.7], [2.45, 1.5], [1.5, 2.2], [0, 2.4]]),
            dict(box=[3.0, 0.5, 2], at=[0, 0, 1.0], cut=True),
            dict(box=[0.5, 3.0, 2], at=[0, 0, 1.0], cut=True),
            dict(cyl=[2.9, 8], at=[0, 0, -8]),
        ],
    ),
    material="steel, zinc plated (est)",
    colour="#b9bbbd",
    finish="bright, hidden",
    refs=[("KICAD", "four holes of 3.2 mm"), ("BOARD", "the holes on the real board")],
    build=["Four in a 60 mm square through the board. Hidden."],
    unknown=["head type and length; whether the case halves are screwed from below as well"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------
P.place("bottom_case", "bottom_case", W / 2, D / 2, FOOT)
P.place("skin", "skin", W / 2, D / 2, photo(15.9, "WSIDE", "lower seam", 0.3), parent="bottom_case")
P.place("top_case", "top_case", W / 2, D / 2, photo(43.75, "WSIDE", "upper seam", 0.3), parent="bottom_case")
P.place("top_plate", "top_plate", W / 2, D / 2, H - 2.0, parent="top_case")
for name, sx, sy, turn in (
    ("front_right", 1, 1, 0),
    ("front_left", -1, 1, 90),
    ("rear_left", -1, -1, 180),
    ("rear_right", 1, -1, 270),
):
    P.place(
        "foot",
        f"foot_{name}",
        photo(75 + sx * 61.835, "LOW+GOLD2", "middle of the block", 0.6),
        photo(75 + sy * 61.835, "LOW+GOLD1", "middle of the block", 0.6),
        0,
        rot=turn,
        parent="bottom_case",
    )
P.place("pcb", "pcb", cad(75, "middle of the board"), cad(74.6, "middle of the board"), PCB_TOP - 1.6, parent="bottom_case")

for j, y in enumerate(GY, 1):
    for i, x in enumerate(GX, 1):
        n = f"r{j}c{i}"
        P.place(
            "arcade_ring",
            f"ring_{n}",
            x,
            y,
            H,
            rot=-15,
            parent="top_plate",
            note="z = top of the plate; the body hangs 18.2 mm below it",
        )
        P.put("arcade_plunger", f"arcade_{n}", (x, y), "pads", f"Arcade button, row {j} from the rear, column {i} from the left")
        P.place("arcade_switch", f"switch_{n}", x, y, H - 32, rot=-15, parent=f"ring_{n}")
        P.place("rgb_led", f"led_{n}_left", x - 9, y - 2, PCB_TOP, rot=-105, parent="pcb")
        P.place("rgb_led", f"led_{n}_right", x + 9.5, y + 3.5, PCB_TOP, rot=-105, parent="pcb")
for i, x in enumerate(GX, 1):
    P.put("bank_key", f"bank_{i}", (x, BANK_Y), "banks", f"Bank {i}", lit=i == 1)
    P.place("tact_switch", f"bank_switch_{i}", cad(float(x), "bank switch"), cad(10.6, "bank switch"), PCB_TOP, parent="pcb")
    P.place("bank_led", f"bank_led_{i}", cad(float(x), "bank LED"), cad(15.64, "bank LED"), PCB_TOP, parent="pcb")
SIDE_Z = photo(29.8, "WSIDE+CORNER", "middle of the domes above the desk", 0.3)
for face, letter, out in (("left", "left", 9.7), ("right", "right", 140.3)):
    for i, y in enumerate((54.6, 74.6, 94.6), 1):
        P.put(
            "side_key",
            f"side_{letter}_{i}",
            (photo(y, "KICAD+WSIDE", "switch on the board; the pictures give 55, 75, 95 within 0.4", 0.4), SIDE_Z),
            "side",
            f"Side button {letter} {i}, counted from the rear",
            face=face,
        )
        P.place(
            "side_switch",
            f"side_switch_{letter}_{i}",
            cad(out, "side switch"),
            cad(y, "side switch"),
            PCB_TOP,
            rot=270 if face == "left" else 90,
            parent="pcb",
        )
P.place(
    "usb_frame",
    "usb_frame",
    photo(75, "HEAD+GOLD", "middle of the frame", 0.3),
    D - 3.0,
    photo(30.1, "HEAD+GOLD", "middle of the frame above the desk", 0.3),
    face="front",
    parent="bottom_case",
)
P.put(
    "usb_b", "front.usb", (photo(75, "HEAD+GOLD", "middle of the socket", 0.3), USB_Z), "front", "USB", face="front", face_y=148.6
)
for id, part, bx, by, turn in (
    ("chip_main", "chip_main", 140.494, 129, 0),
    ("chip_led_driver_1", "chip_led_driver", 95.25, 68, 90),
    ("chip_led_driver_2", "chip_led_driver", 95.25, 98, 90),
    ("chip_led_driver_3", "chip_led_driver", 95.25, 128, 90),
    ("chip_key_reader_1", "chip_key_reader", 138.906, 68, 90),
    ("chip_key_reader_2", "chip_key_reader", 185.738, 68, 90),
    ("chip_key_reader_3", "chip_key_reader", 187.325, 128, 90),
    ("chip_gyro", "chip_gyro", 138.113, 96.838, 0),
    ("chip_tilt", "chip_motion", 148.431, 96.838, 0),
    ("chip_compass", "chip_motion", 131.763, 97.631, 0),
    ("chip_crystal", "chip_crystal", 154.781, 127, 90),
):
    P.place(part, id, cad(bx - 67, "place on the board"), cad(by - 16.9, "place on the board"), PCB_TOP, rot=turn, parent="pcb")
for i, (bx, by) in enumerate(((112, 68), (172, 68), (112, 128), (172, 128)), 1):
    P.place(
        "screw_m3",
        f"screw_board_{i}",
        cad(bx - 67, "hole in the board"),
        cad(by - 16.9, "hole in the board"),
        PCB_TOP,
        face="top",
        parent="pcb",
    )

# ---- 5. printing: the top is plain; only blank zones for the maker's marks ----------------------------------------------------------
P.brand([68, 22.6, 81, 37.6], "STANDREAR2", "maker's sign moulded in the skin of the rear wall", face="rear")

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="")
for key in (
    "GOLD",
    "PRESS",
    "CORNER",
    "LOW",
    "HEAD",
    "TOP",
    "WSIDE",
    "WREAR",
    "STANDING",
    "HERO",
    "STANDREAR2",
    "GOLD1",
    "GOLD2",
):
    if os.path.exists(f"{P.raw}/work/cam-{key.lower()}.json"):
        P.camera_file(key, f"work/cam-{key.lower()}.json")
P.gaps = [
    "bottom: no straight picture of the underside was found (maker, shops, used units, repair pages were searched). Not known: screws, label, vents, any openings. What is seen in the stand picture: a flat, glossy black floor with a large light grey maker graphic between about x 58 and 108, y 35 and 67.",
    "inside: photos of the bare circuit board only, none of the open case.",
    "Published size: the catalogue says 154 x 154 x 50 mm, the maker 6 x 6 x 1.5 in. The pictures give 150.0 x 150.0 over the skin (151.7 over the side buttons) and 48.6 to the plate (51.4 to the rings, 54.4 to the plungers). The pictures are used.",
    "Scale: all sizes hang on the 30.0 mm button pitch of the published board copy. The Sanwa ring (27.2) and the USB socket (12.0) agree with it to 0.5 %.",
    "Thickness of the top plate, the case walls and the skin can not be seen.",
    "The place where upper and lower case meet is hidden behind the skin.",
    "No spare parts are sold for this unit (maker's store searched): no picture of a loose case, plate or bank key.",
    "Printing: none on the top, the front and the ends; nothing was seen beside the USB socket.",
    "The two small buttons for reset and boot on the board copy are not fitted and not reachable from outside.",
]
P.brief = dict(
    summary="A flat black box, 150 mm square, with 16 round Sanwa arcade buttons in clear rings that light up in any colour, four long clear bank keys at the rear, a silicone skin with three soft side buttons on each end, and four sloping corner feet.",
    start_from="Nothing measured before shares this case. The Midi Fighter Spectra uses the same Sanwa 24 mm buttons, but another case: one flat clear bottom, no sloping edges, no corner feet. Take over only arcade_ring, arcade_plunger and arcade_switch.",
    new_shapes=[
        "arcade_ring: clear ring with eight blocks inside; it needs real refraction to look right.",
        "foot: a corner block with two upright inner and two sloping outer faces.",
        "skin: a rubber band round the case that stands 0.3 mm proud, with six domes in one piece.",
        "bank_key: clear bar with a long hollow, one of the four lit.",
    ],
)
P.play = [
    "Arcade button: press 1 mm down, its clear ring lights up; the plunger stays black.",
    "Bank key: changes the bank; the key of the chosen bank is white, the other three are clear.",
    "Side button: press the soft dome toward the middle.",
    "Tilting and turning the whole unit sends movements.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
