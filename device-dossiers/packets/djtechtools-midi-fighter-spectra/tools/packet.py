"""DJ TechTools Midi Fighter Spectra packet (edition sold since 2023). Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder /home/user/raw/djtechtools-midi-fighter-spectra/ (see fetch.py of the kit).

Directions: the 16 arcade buttons are up, the USB socket is in the REAR wall, the maker's sunk sign is in the FRONT wall.
x = 0 at the left end, y = 0 at the rear wall, z = 0 on the desk, all in mm.
The numbers were read from ten 3,000 px pictures with solved cameras (error on marks that were kept out: 0.05 to 0.10 mm).
Their scale is the 30.0 mm pitch of the buttons; the 2.54 mm pads on the circuit board, the 27.5 mm Sanwa ring and the 12.04 mm legs
of the USB socket confirm it."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "djtechtools-midi-fighter-spectra"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
P.source(
    "TOP", "/thomann_19064748.jpg", title="Shop photo: black unit straight from above, rings lit, 3000 px", tag="photo", tol=0.1
)
P.source("FRONT", "/thomann_19064753.jpg", title="Shop photo: black unit, front wall and top, 3000 px")
P.source("FL", "/thomann_19064728.jpg", title="Shop photo: black unit over the front left corner, 3000 px")
P.source("FR", "/thomann_19064733.jpg", title="Shop photo: black unit over the front right corner, 3000 px")
P.source("LEFT", "/thomann_19064763.jpg", title="Shop photo: black unit, left wall with its three domes, 3000 px")
P.source("RIGHT", "/thomann_19064764.jpg", title="Shop photo: black unit, right wall with its three domes, 3000 px")
P.source("REAR", "/thomann_19064723.jpg", title="Shop photo: black unit, level view of the rear wall, 3000 px")
P.source("REARHIGH", "/thomann_19064734.jpg", title="Shop photo: black unit, rear wall and top from above, 3000 px")
P.source("UNDER", "/thomann_19064743.jpg", title="Shop photo: underside of the black unit, 3000 px")
P.source("UNDERW", "/thomann_19064063.jpg", title="Shop photo: underside of the white unit, 3000 px")
P.source("CABLE", "/thomann_19064758.jpg", title="Shop photo: black unit, unlit, with its USB cable, 3000 px")
P.source("WTOP", "/thomann_19064068.jpg", title="Shop photo: white unit straight from above, 3000 px")
P.source("WFRONT", "/thomann_19064074.jpg", title="Shop photo: white unit, front wall and top, 3000 px")
P.source("WREAR", "/thomann_19064043.jpg", title="Shop photo: white unit, level view of the rear wall, 3000 px")
P.source("WTOP2", "djtechtools_MFSpectraWhiteTop2.jpg", title="Maker's store: white unit, unlit, straight from above, 4032 px")
P.source(
    "INSIDE",
    "djtechtools_midi-fighter-spectra-rear-circuit-board.jpg",
    title="Maker's store: circuit board through the clear base plate, 2000 px",
)
P.source(
    "GOLDSIDE",
    "djtechtools_midi-fighter-spectra-gold-side.jpg",
    title="Maker's store: gold plungers, lit rings, left wall, 1700 px",
)
P.source(
    "TRIO",
    "djtechtools_midi-fighter-spectra-gold-silver-black-side.jpg",
    title="Maker's store: three units from the side, rings unlit, 1800 px",
)
P.source("USED3", "djtechtools_SpectraB-Stock3.jpg", title="Maker's store, used unit: plate, rim and gap from close by, 1800 px")
P.source("USED5", "djtechtools_SpectraB-Stock5.jpg", title="Maker's store, used unit: unlit clear rings from close by, 1800 px")
P.source("CLEARTOP", "cdm_IMG_8722.jpg", title="CDM, 2013 edition with a clear top: the inside can be seen")
P.source("WOOD", "pcdn_Contest_Top_Solo.jpg.optimal.jpg", title="Maker's blog, 2013: bare wooden top plate with its edge")
P.source(
    "TEMPLATE",
    "pcdn_MF_Spectra_Contes_Blank_Template.jpg.optimal.jpg",
    title="Maker's own 1:1 drawing of the 2013 top plate",
    tag="drw",
    tol=0.15,
)
P.source(
    "OBSC",
    next(r["file"] for r in P.saved if "OBSC-24_" in r["file"]),
    title="Sanwa catalogue drawing of the clear 24 mm button OBSC-24",
    tag="drw",
    tol=0.1,
)
P.source(
    "OBSCSIDE",
    next(r["file"] for r in P.saved if "clear-white_4c" in r["file"]),
    title="Parts shop: one Sanwa OBSC-24 button from the side",
)
P.source("GUIDE", "Midi_Fighter_Spectra_User_Guide.pdf", title="Maker's user guide", page=13)
P.source(
    "STORE",
    "djtechtools_midi-fighter-spectra.html",
    title="Maker's store page, 24 December 2026: in stock, 6 x 6 x 1.5 in, 2.02 lb",
    kind="page",
)
P.source(
    "SHOP",
    url="https://www.thomann.de/be/dj_techtools_midi_fighter_spectra_black.htm",
    title="Thomann: 150 x 150 x 38 mm, on sale",
    kind="page",
)
P.source(
    "LAUNCH",
    url="https://djtechtools.com/2013/01/20/introducing-the-midi-fighter-spectra/",
    title="Maker's launch page, 20 January 2013",
    kind="page",
)

SEVEN = "TOP+FRONT+FL+FR+LEFT+RIGHT+REARHIGH"  # the seven pictures solved together
BELOW = "UNDER+UNDERW"
BACK = "REAR+REARHIGH"


def ph(v, src, how="", tol=0.15):
    return photo(round(v, 2), src, how, tol)


def below(v, how="read on both undersides, laid flat with solved cameras", tol=0.15):
    return photo(round(v, 2), BELOW, how, tol)


# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W = ph(151.0, SEVEN, "widest place, just under the seam line", 0.15)
D = ph(151.0, SEVEN, "deepest place, just under the seam line; 150.9 read", 0.15)
H = ph(38.87, SEVEN + "+REAR", "top face of the plate above the desk", 0.2)
FOOT = ph(0.83, "REAR+LEFT+RIGHT", "underside of the case above the desk: the eight ribs stand out of it", 0.15)
R_CASE = ph(11.0, SEVEN, "upright corners", 0.15)

P.identity = dict(
    brand="DJ TechTools",
    model="Midi Fighter Spectra",
    maker="DJ TechTools",
    category="pad-controller",
    decks=0,
    mixer_channels=0,
    year_released=pub(2013, "LAUNCH", "20 January 2013; measured here: the edition with a plain top that is sold today"),
    status="on sale: in stock at the maker's store (24 December 2026) and at Thomann in black and white",
    colours=["black (measured here)", "white (measured on the underside)", "black with gold or silver plungers"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=R_CASE,
    published=dict(
        width_mm=pub(150, "SHOP", "the maker writes 6 in = 152.4"),
        depth_mm=pub(150, "SHOP", "the maker writes 6 in = 152.4"),
        height_mm=pub(38, "SHOP", "case without the buttons; the maker writes 1.5 in = 38.1"),
        weight_kg=pub(0.916, "STORE", "2.02 lb; the launch page of 2013 says 1.2 lb"),
    ),
    measured=dict(
        width_at_the_seam=ph(150.94, SEVEN, "left half 75.40, right half 75.54", 0.1),
        depth_at_the_seam=ph(150.84, SEVEN, "front half 75.45, rear half 75.39", 0.1),
        width_at_the_foot_of_the_wall=ph(150.0, "LEFT+RIGHT+REAR", "the walls lean in by 0.45 mm on their way down", 0.2),
        width_over_the_side_buttons=ph(153.1, "RIGHT+LEFT", "tops of the domes on both ends", 0.4),
        height_to_ring_tops=ph(41.67, SEVEN, "clear rings", 0.25),
        height_to_button_tops=ph(45.15, "REAR+" + SEVEN, "plungers", 0.25),
    ),
    feet=dict(
        count=8,
        size_mm=[25.0, 2.45],
        centres_mm=[
            [50.55, 7.17],
            [100.45, 7.17],
            [50.65, 143.87],
            [100.55, 143.87],
            [7.37, 50.8],
            [7.37, 100.6],
            [143.92, 50.5],
            [143.92, 100.45],
        ],
    ),
    engine=dict(
        body_color="#2a2a30",
        face_color="#2a2a30",
        top_color="#1b1d24",
        legend_color="#1b1d24",
        top_roughness=0.6,
        body_roughness=0.75,
        top_metalness=0.0,
        edge_round_mm=2.5,
        top_plate_inset_mm=3.8,
        top_plate_color="#1b1d24",
    ),
)
P.materials = [
    dict(
        part="case",
        material="silicone rubber, one piece",
        finish="matt, soft, catches dust and lint",
        color="#2a2a30",
        src="LEFT",
    ),
    dict(
        part="top plate",
        material="plastic (est)",
        finish="matt with a very fine grain, glossy cut edge",
        color="#1b1d24",
        src="FRONT",
    ),
    dict(
        part="base plate",
        material="clear plastic (acrylic, est)",
        finish="polished, fully see-through, cut edge bright",
        color="#e9eef2",
        src="UNDER",
    ),
    dict(part="arcade button ring", material="clear plastic", finish="polished, see-through", color="#e2e8ee", src="FRONT"),
    dict(
        part="arcade button plunger",
        material="plastic",
        finish="glossy black; white, gold and silver exist",
        color="#101116",
        src="TOP",
    ),
    dict(
        part="circuit board",
        material="glass fibre with white solder lacquer",
        finish="satin, slightly blue white",
        color="#c6d4e8",
        src="UNDERW",
    ),
]
P.specs = dict(
    power="USB bus",
    connection="USB 2.0 type B",
    weight_kg=pub(0.916, "STORE", "2.02 lb"),
    controls="16 Sanwa arcade buttons, 6 soft side buttons",
    lights="each arcade ring in any colour, four white LEDs on the underside light the desk through the clear base plate",
)
P.io = [dict(panel="rear", what="USB type B", count=1)]
P.check(
    "pads of the 2 x 5 programming header on the board, measured with the 30.0 mm button pitch as scale",
    2.536,
    2.54,
    "UNDER",
    1.0,
)
P.check("clear ring of the arcade button, seven pictures", 27.46, 27.5, "OBSC", 1.0)
P.check("height of the clear ring over the plate, seven pictures", 2.8, 2.8, "OBSC", 4.0)
P.check("legs of the USB socket on the board", 12.03, 12.04, "UNDERW", 1.0)
P.check("width against the size at Thomann", 151.0, 150, "SHOP", 1.0)
P.check("height without buttons against the size at Thomann (rounded down)", 38.87, 38, "SHOP", 3.0)
P.check("width against the 6 in of the maker (rounded)", 151.0, 152.4, "STORE", 1.5)

# ---- 3. outlines -----------------------------------------------------------------------------------------------------------------
arc = lambda cx, cz, r, a0, a1, n=8: [
    [
        round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
        round(cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
    ]
    for i in range(n + 1)
]


def rounded_rect(w, d, r, n=8, x=0.0, y=0.0):
    w, d, r = float(w) / 2, float(d) / 2, float(r)
    pts = (
        arc(w - r, d - r, r, 0, 90, n)
        + arc(r - w, d - r, r, 90, 180, n)
        + arc(r - w, r - d, r, 180, 270, n)
        + arc(w - r, r - d, r, 270, 360, n)
    )
    return [[round(a + x, 3), round(b + y, 3)] for a, b in pts]


def circle(x, y, r, n=28):
    return [[round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


def sector(r0, r1, mid, wide, n=8):
    """a piece of a flat ring; mid = its middle in degrees from the rear, clockwise seen from above"""
    a = [math.radians(mid - wide / 2 + wide * i / n) for i in range(n + 1)]
    return [[round(r1 * math.sin(t), 3), round(-r1 * math.cos(t), 3)] for t in a] + [
        [round(r0 * math.sin(t), 3), round(-r0 * math.cos(t), 3)] for t in a[::-1]
    ]


def crescent(mid, off=7.3, r=6.0, thick=0.35, half=62, n=14):
    """a thin arc of radius r whose centre lies off mm from the button's middle"""
    m = math.radians(mid)
    ux, uy = math.sin(m), -math.cos(m)
    out = lambda q, a: [
        round(off * ux + q * (ux * math.cos(a) - uy * math.sin(a)), 3),
        round(off * uy + q * (uy * math.cos(a) + ux * math.sin(a)), 3),
    ]
    A = [math.radians(-half + 2 * half * i / n) for i in range(n + 1)]
    return [out(r, a) for a in A] + [out(r - thick, a) for a in A[::-1]]


# ---- 4. pieces: the case ------------------------------------------------------------------------------------------------------------
T_BASE = est(
    3.0, "usual clear plate; its cut edge can be seen but not measured. Refraction tests gave no answer between 2 and 4", 1.0
)
F = float(FOOT)
OUT = [
    [2.5, 0.0],
    [2.2, 0.4],
    [0.85, 2.3],
    [0.65, 2.85],
    [0.6, 3.7],
    [0.1, 35.4],
    [0.0, 35.65],
    [0.0, 35.95],
    [0.07, 36.02],
    [0.16, 36.15],
    [0.25, 36.3],
    [1.5, 36.94],
    [2.5, 37.67],
    [2.9, 37.83],
    [3.12, 37.95],
]
P.part(
    "case",
    "Case: one silicone moulding with walls, sloping rim, bottom flange, ribs and side buttons",
    "chassis",
    dict(w=W, d=D, h=ph(37.95, SEVEN + "+REAR", "underside of the walls to the inner edge of the rim", 0.2)),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=R_CASE,
        seam_above_desk=ph(
            36.85, "REAR+LEFT+RIGHT+FRONT", "thin dark mould line all round; rubber stands 0.05 proud just under it", 0.15
        ),
        wall_draft_mm=ph(0.5, "REAR+LEFT+RIGHT", "how far the wall leans in between the seam and its foot, on each side", 0.15),
        wall_bulge=ph(0.2, "LEFT+RIGHT+FRONT", "the middle of each soft wall stands out a little against its ends", 0.1),
        rim_top_above_desk=ph(38.78, SEVEN, "inner edge of the sloping rim", 0.15),
        rim_wide=ph(2.95, SEVEN, "seam to inner edge, seen from above", 0.15),
        rim_opening_w=ph(144.9, SEVEN, "inside of the rim", 0.15),
        rim_opening_d=ph(144.8, SEVEN, "inside of the rim", 0.15),
        rim_opening_r=ph(7.95, SEVEN, "inside of the rim", 0.15),
        foot_bevel_h=ph(2.3, "REAR", "rounded lower edge of the walls", 0.3),
        base_plate_pocket_w=below(144.8, "the clear plate lies in it with a joint of about 0.2 mm", 0.3),
        window_w=below(132.2, "opening of the bottom flange, seen through the clear plate, corrected for its depth", 0.5),
        window_r=below(29.0, "corners of that opening", 1.0),
        flange_thickness=est(2.5, "only its edge is seen through the clear plate", 1.0),
        inner_wall=est(5.0, "usual wall of a soft case; the 2013 edition with a clear top shows walls of about this size", 1.5),
        usb_funnel_w=ph(18.0, BACK, "sunk field round the socket, at the wall", 0.4),
        usb_funnel_h=ph(17.9, BACK, "sunk field round the socket, at the wall", 0.4),
        usb_funnel_depth=ph(1.3, BACK, "sight lines of two pictures cross there", 0.25),
        usb_opening_w=ph(12.0, BACK, "opening at the bottom of the sunk field", 0.2),
        usb_opening_h=ph(11.4, BACK, "opening at the bottom of the sunk field", 0.2),
        sunk_sign_w=ph(13.3, "FRONT+WFRONT", "zone of the maker's sign in the front wall", 0.4),
        sunk_sign_h=ph(16.5, "FRONT+WFRONT", "zone of the maker's sign in the front wall", 0.4),
    ),
    profile=dict(
        kind="rounded square box, walls leaning in downward, sloping rim, open top and bottom, funnel for the USB socket",
        base="underside of the walls, 0.83 mm above the desk",
        c="photo",
        src="FRONT",
        tol=0.15,
        solids=[
            dict(inset=OUT, w=151.0, d=150.9, r=11.0),
            dict(box=[144.9, 144.8, 6], r=7.95, at=[0, 0, 34.9], cut=True),
            dict(box=[133, 133, 6], r=8, at=[0, 0, 31.0], cut=True),
            dict(box=[141, 141, 26.9], r=6, at=[0, 0, 5.5], cut=True),
            dict(box=[132.2, 132.2, 4], r=29, at=[0, 0, 2.0], cut=True),
            dict(box=[144.8, 144.8, 4.0], r=12.3, at=[0, 0, -1.0], cut=True),
            dict(inset=[[0, 0], [0, 0.4], [3.0, 1.7]], w=18.0, d=17.9, r=0.6, at=[-0.2, -75.65, 18.99], axis=[0, 1, 0], cut=True),
            dict(box=[12.0, 11.4, 8], r=0.4, at=[0.1, -75.2, 18.92], axis=[0, 1, 0], cut=True),
        ],
    ),
    material="silicone rubber",
    colour="#2a2a30",
    finish="matt and soft, a little dust and lint shows on it; white edition #e9eaec, slightly see-through",
    detail=[
        "It is ONE moulding: walls, sloping rim, bottom flange, eight ribs (piece foot_rib) and six side buttons (piece side_key) are the same rubber.",
        "A thin dark mould line runs round all four sides 36.85 mm above the desk; the sloping rim starts right above it.",
        "The rim falls 1.9 mm over its width of 3 mm: steep and rounded at the outside, nearly flat for the last 0.6 mm at the plate.",
        "Front wall: the maker's sign is sunk in the middle. Leave that zone blank.",
        "Nothing is printed on it.",
    ],
    mount="the clear base plate is screwed on from below; the top plate lies in the opening of the rim",
    refs=[
        ("FRONT", "front wall, seam line, sloping rim"),
        ("FL", "corner, left wall"),
        ("REARHIGH", "rear wall with the sunk field round the USB socket"),
        ("REAR", "outline of the walls and their foot from desk level"),
        ("UNDERW", "underside of the white edition: flange, window and ribs"),
        ("CLEARTOP", "2013 edition: the same case with a clear top"),
    ],
    build=[
        "Rounded box after the outline: 151.0 wide at the seam, 149.8 at the foot of the wall, corner radius 11, underside 0.83 above the desk.",
        "Rim opening 144.9 x 144.8, corner radius 7.95, down to the plate; a ledge under it carries the plate (est).",
        "Open it from below: pocket 144.8 for the clear plate, then the window 132.2 with corner radius 29 in the flange.",
        "Rear wall: sink a four-sided funnel from 18.0 x 17.9 to 12.0 x 11.4, 1.3 deep, its middle 19.8 above the desk and x 75.3; go on straight through the wall.",
        "Add a thin dark line 0.1 mm deep at 36.85 above the desk.",
        "Give the faces a tiny bulge of 0.2 mm: rubber is never quite flat.",
    ],
    unknown=[
        "wall thickness and inner shape (no picture of a loose case was found)",
        "ledge that carries the top plate",
        "hardness and maker of the rubber",
    ],
)
P.part(
    "foot_rib",
    "Rib of the case that stands through the base plate: one of eight feet",
    "foot",
    dict(
        w=below(25.0, tol=0.15),
        d=below(2.45, tol=0.12),
        h=ph(3.83, "REAR+LEFT", "0.83 seen under the case; the rest is the thickness of the clear plate (est)", 1.0),
    ),
    look=dict(type="foot"),
    dims=dict(
        stands_out_below=ph(0.83, "REAR+LEFT+RIGHT", "desk to the underside of the walls", 0.15),
        end_r=below(1.2, "half round ends", 0.15),
        lower_edge_r=est(0.3, "the lower edge catches light, too small to measure", 0.2),
    ),
    profile=dict(
        kind="long bar with round ends",
        base="the desk",
        c="photo",
        src="UNDER",
        tol=0.15,
        solids=[dict(inset=[[0.3, 0], [0.09, 0.09], [0, 0.3], [0, 3.83]], w=25.0, d=2.45, r=1.22)],
    ),
    material="silicone rubber, one piece with the case",
    colour="#26262b",
    finish="matt, dusty where it touches the desk",
    detail=[
        "Two on each side, 50 mm apart, 7.2 mm from the wall. They are the only feet: the clear plate does not touch the desk."
    ],
    mount="grows out of the bottom flange and stands through a slot of the clear plate",
    refs=[
        ("UNDER", "all eight ribs in their slots"),
        ("UNDERW", "the same on the white edition"),
        ("REAR", "two ribs under the rear wall from desk level"),
        ("INSIDE", "ribs from close by"),
    ],
    build=[
        "Bar 25.0 x 2.45 with round ends, from the desk up through the slot into the flange.",
        "Leave 0.28 mm of clear slot on every side.",
    ],
)

RIB_X, RIB_Y = [(50.55, 7.17), (100.45, 7.17), (50.65, 143.87), (100.55, 143.87)], [
    (7.37, 50.8),
    (7.37, 100.6),
    (143.92, 50.5),
    (143.92, 100.45),
]
SCREWS = [(11.75, 11.98), (139.02, 11.57), (11.94, 139.40), (138.94, 139.20)]
slot = lambda x, y, w, d: rounded_rect(w, d, min(w, d) / 2 - 0.01, 8, x - 75.55, y - 75.52)
SLOTS = [slot(x, y, 25.55, 3.0) for x, y in RIB_X] + [slot(x, y, 3.0, 25.55) for x, y in RIB_Y]
P.part(
    "base_plate",
    "Clear base plate",
    "panel",
    dict(w=below(144.4, "edge to edge", 0.2), d=below(144.5, "edge to edge", 0.2), h=T_BASE),
    look=dict(type="panel"),
    dims=dict(
        corner_r=below(12.1, "four corners of the black unit: 12.0 to 12.2", 0.1),
        slot_w=below(25.55, "eight slots for the ribs", 0.15),
        slot_d=below(3.0, "eight slots for the ribs, round ends", 0.15),
        screw_places=4,
        countersink_dia=below(6.82, "cone round each screw", 0.1),
        screw_hole_dia=est(3.4, "usual clearance hole for M3, hidden by the screw", 0.3),
    ),
    profile=dict(
        kind="flat clear plate with eight slots and four countersunk holes",
        base="its underside",
        c="photo",
        src="UNDER",
        tol=0.2,
        solids=[
            dict(xy=rounded_rect(144.4, 144.5, 12.1, 12), holes=SLOTS, h=3.0, colour="#e9eef2", alpha=0.14),
            *[
                dict(
                    rz=[[0, -0.1], [3.41, -0.1], [3.41, 0.0], [1.7, 1.71], [1.7, 3.2], [0, 3.2]],
                    at=[x - 75.55, y - 75.52, 0],
                    cut=True,
                )
                for x, y in SCREWS
            ],
        ],
    ),
    material="clear plastic, acrylic or polycarbonate (est)",
    colour="#e9eef2",
    finish="polished and fully clear; the cut edges of plate and slots shine as thin white lines; fine scratches and dust",
    detail=[
        "The circuit board, the chips and the soldering are in full view through it.",
        "Four white LEDs on the board shine through it on the desk.",
        "Nothing is printed on it; the letters across the shop pictures are a watermark.",
    ],
    mount="lies in a pocket of the case, four countersunk screws",
    refs=[
        ("UNDER", "black unit from below"),
        ("UNDERW", "white unit from below"),
        ("INSIDE", "from close by: board behind the clear plate, slots"),
    ],
    build=[
        "Plate 144.4 x 144.5 with corner radius 12.1, its underside level with the foot of the walls (about 0.85 above the desk).",
        "Use real glass with refraction 1.49; let the cut edges catch light.",
        "Cut the eight slots 25.55 x 3.0 with round ends and four 90 degree countersinks of 6.82 mm.",
    ],
    unknown=["thickness", "exact height of its underside against the walls (within 0.4 mm)"],
)
P.part(
    "screw_case",
    "Countersunk screw of the base plate",
    "screw",
    dict(
        dia=below(5.2, "head; 5.1 on the black, 5.3 on the white unit", 0.15),
        h=pub(1.65, "std:screw_countersunk_phillips_iso7046", "head of an M3 screw", 0.1),
    ),
    look=dict(type="screw"),
    dims=dict(
        recess_wide=below(3.2, "cross recess", 0.2),
        sunk=est(0.8, "a 5.2 mm head in a 6.82 mm cone of 90 degrees comes to rest this deep", 0.2),
        length=est(10, "only the head can be seen", 4),
    ),
    profile=dict(
        kind="flat countersunk head with a cross recess, thread behind it",
        base="flat face of the head",
        c="photo",
        src="UNDER",
        tol=0.2,
        solids=[
            dict(rz=[[0, -10], [1.5, -10], [1.5, -1.65], [2.6, -0.35], [2.6, 0], [0, 0]]),
            dict(box=[3.2, 0.75, 1.3], r=0.1, at=[0, 0, -1.2], cut=True),
            dict(box=[0.75, 3.2, 1.3], r=0.1, at=[0, 0, -1.2], cut=True),
        ],
    ),
    material="steel, nickel plated",
    colour="#c9c9c6",
    finish="bright, small scratches round the cross",
    detail=["A head of 5.2 mm fits an M3 screw (5.5 at most by the standard)."],
    mount="goes through the clear plate and the flange into a corner post",
    refs=[
        ("UNDER", "four screws of the black unit"),
        ("UNDERW", "four screws of the white unit"),
        ("INSIDE", "same kind of screw on the board beside it"),
    ],
    build=[
        "Four in the corners, 63.6 mm from the middle both ways, cross recess turned at random.",
        "Sink the head 0.8 mm into the clear plate.",
    ],
    unknown=["length and thread (M3 by the size of the head)"],
)
P.part(
    "corner_post",
    "Corner post behind a case screw",
    "other",
    dict(
        dia=below(8.0, "round shadow behind the clear plate and flange round each screw", 1.0),
        h=est(29.6, "from the flange to the top plate: nothing else can carry the screw in a rubber case", 3.0),
    ),
    look=dict(type="post"),
    material="plastic (est)",
    colour="#d9dadd",
    finish="hidden; only a round shadow shows",
    refs=[
        ("UNDER", "round shadow at each screw"),
        ("CLEARTOP", "2013 edition: posts in the corners under the clear top"),
        ("UNDERW", "white unit: the same shadow"),
    ],
    build=[
        "Round post 8 mm from the flange up to the top plate, one behind each case screw. Hidden: only needed for a cut view."
    ],
    unknown=["shape, material and height"],
)

# ---- 5. pieces: top plate and arcade buttons ----------------------------------------------------------------------------------------
GRID = (30.5, 60.5, 90.5, 120.5)
GX = [ph(v, SEVEN, "column of arcade buttons", 0.05) for v in GRID]
GY = [ph(v, SEVEN, "row of arcade buttons", 0.05) for v in GRID]
HOLE = drw(24.0, "OBSC", "mounting hole of the 24 mm button; hidden under the ring", 0.1)
T_TOP = est(3.0, "hidden; the wooden plate of 2013 is 3.6 mm and Sanwa allows 3.9 mm at most", 0.9)
P.part(
    "top_plate",
    "Top plate with the button holes",
    "plate",
    dict(w=ph(143.35, SEVEN, "edge to edge", 0.1), d=ph(143.35, SEVEN, "edge to edge", 0.1), h=T_TOP),
    look=dict(type="plate"),
    dims=dict(
        corner_r=ph(7.17, SEVEN, "four corners: 7.1 to 7.2", 0.1),
        gap_round_it=ph(0.75, SEVEN, "deep dark gap between plate and rim", 0.1),
        over_the_rim=ph(0.1, SEVEN, "the plate stands this much over the inner edge of the rim", 0.08),
        button_holes_dia=HOLE,
        edge_seen=ph(0.9, "FRONT+FL+FR", "glossy cut edge that shows in the gap", 0.2),
    ),
    profile=dict(
        kind="flat plate with 16 round holes",
        base="its underside",
        c="photo",
        src="TOP",
        tol=0.1,
        xy=rounded_rect(143.35, 143.35, 7.17),
        holes=[circle(x - 75.5, y - 75.5, 12.0, 36) for y in GRID for x in GRID],
    ),
    material="plastic (est)",
    colour="#1b1d24",
    finish="matt with a very fine grain, single dust specks; its cut edge is glossy; white edition #eceef0",
    detail=[
        "Nothing is printed on it.",
        "Its edge is sharp, no bevel to be seen.",
        "The gap round it is 0.75 mm wide and looks black.",
    ],
    mount="lies in the opening of the rubber rim; the sixteen buttons snap into it",
    refs=[
        ("TOP", "whole plate from above"),
        ("FRONT", "front edge, gap and rim"),
        ("USED3", "corner, gap and rim from close by"),
        ("TEMPLATE", "maker's drawing of the 2013 plate (145.0 wide, holes at the same places)"),
        ("WOOD", "loose 2013 plate"),
    ],
    build=[
        "Plate 143.35 x 143.35, corner radius 7.17; its top is the highest flat face, 38.87 above the desk.",
        "Sixteen round holes of 24 mm, pitch 30.0 both ways, the first at x 30.5, y 30.5.",
        "Keep the dark gap of 0.75 mm to the rim all round.",
    ],
    unknown=["thickness", "exact material"],
)

RING = [
    [9.95, 0],
    [13.75, 0],
    [13.75, 0.3],
    [13.15, 1.57],
    [12.15, 2.37],
    [11.15, 2.75],
    [10.7, 2.8],
    [10.15, 2.8],
    [9.95, 2.6],
    [9.95, 0],
]
P.part(
    "arcade_ring",
    "Arcade button housing with the clear ring",
    "ring",
    dict(
        dia=drw(27.5, "OBSC", "flange; the pictures give 27.46", 0.1),
        h=drw(2.8, "OBSC", "flange over the panel; the pictures give 2.8 too", 0.1),
    ),
    look=dict(type="ring"),
    dims=dict(
        opening_dia=HOLE,
        top_inner_dia=ph(20.3, SEVEN, "inner edge of the ring's top", 0.1),
        inner_dia=est(19.9, "0.4 more than the plunger", 0.3),
        window_wide_deg=ph(31, "TOP", "four rough fields under the edge of the ring, 90 degrees apart, r 12.85 to 13.55", 2),
        crescent_radius=ph(
            6.0, "TOP", "four bright arcs between those fields, their centre 7.3 mm from the middle of the button", 0.6
        ),
        lit_band_outer_dia=ph(25.7, "TOP", "light from inside reaches this far, bent by the curved ring", 0.3),
        body_dia=drw(23.5, "OBSC", "body under the panel; the hole is 24", 0.3),
        body_below_panel=drw(18.2, "OBSC", "body under the panel", 0.1),
        spring_clips_wide=drw(29.2, "OBSC", "two spring clips under the panel, read off the drawing", 0.5),
        turned_deg=ph(
            -14.5,
            "TOP+UNDER+UNDERW",
            "every button stands turned counter-clockwise seen from above; the solder slots say 15.0",
            1,
        ),
    ),
    profile=dict(
        kind="turned clear ring, four rough fields and four bright arcs inside it, body under the plate",
        base="top of the plate; the body hangs below",
        c="photo",
        src="TOP",
        tol=0.15,
        solids=[
            dict(rz=RING, colour="#e2e8ee", alpha=0.28),
            *[dict(xy=sector(12.85, 13.55, 90 * i, 31), h=0.35, at=[0, 0, 0.02], colour="#d5dbe2", alpha=0.45) for i in range(4)],
            *[dict(xy=crescent(45 + 90 * i), h=0.9, at=[0, 0, 0.05], colour="#f4f6f8", alpha=0.7) for i in range(4)],
            *[
                dict(xy=sector(10.2, 11.75, 45 + 90 * i, 58), h=18.2, at=[0, 0, -18.2], colour="#d3dae1", alpha=0.42)
                for i in range(4)
            ],
            dict(rz=[[9.9, -18.2], [11.75, -18.2], [11.75, -13.5], [9.9, -13.5], [9.9, -18.2]], colour="#d3dae1", alpha=0.42),
            *[
                dict(
                    side=[
                        [s * 11.7, -13.2],
                        [s * 14.6, -4.6],
                        [s * 13.6, -1.9],
                        [s * 12.6, -1.9],
                        [s * 13.6, -4.7],
                        [s * 11.7, -10.5],
                    ],
                    w=5.0,
                    colour="#d3dae1",
                    alpha=0.42,
                )
                for s in (-1, 1)
            ],
        ],
    ),
    material="clear polycarbonate (est)",
    colour="#e2e8ee",
    finish="polished, fully see-through; light bends in its curved edge; fine upright scratches on the inner faces",
    light=dict(
        colour="#19e34a",
        where="the whole clear ring glows, brightest right (93 degrees from the rear) and left rear (298 degrees), where the two LEDs sit; any RGB colour. In the shop pictures the rows are, from the rear: red, light blue, blue, green",
        off="clear, light grey; the dark plate and the parts inside show through",
    ),
    detail=[
        "Under the edge lie four rough, milky fields 31 degrees wide, 90 degrees apart; between them four thin bright arcs.",
        "The curved top has no edge: it runs from the foot at 13.75 mm radius to a small flat at 10.7 mm and ends in a sharp inner edge at 10.15 mm.",
    ],
    mount="snaps into a 24 mm hole of the plate, its two tabs are soldered to the board",
    refs=[
        ("TOP", "sixteen rings from above, lit"),
        ("FRONT", "rings from the front, lit"),
        ("USED5", "unlit rings from close by"),
        ("OBSC", "maker's drawing with all sizes"),
        ("OBSCSIDE", "the loose button from the side: body, clips, tabs"),
        ("GOLDSIDE", "lit rings from close by"),
    ],
    build=[
        "Turn the ring profile. Use glass with refraction 1.58, not a grey plastic.",
        "Put the four rough fields and the four arcs inside it, as listed.",
        "Add the body under the plate: four wall pieces, a ring at the lower end, two clips.",
        "Turn the finished button by 14.5 degrees counter-clockwise.",
    ],
    unknown=["exact inner shape of the clear housing (seen only through its curved ring)"],
    standard="arcade_button_sanwa_obsf24",
    maker_part="Sanwa 24 mm snap-in button, clear housing (OBSC-24 size)",
)
DROP = [
    [2, 0.018],
    [4, 0.08],
    [5, 0.14],
    [6, 0.23],
    [7, 0.376],
    [7.5, 0.483],
    [8, 0.624],
    [8.4, 0.77],
    [8.8, 0.965],
    [9.1, 1.155],
    [9.3, 1.32],
    [9.45, 1.47],
    [9.55, 1.65],
    [9.62, 1.9],
    [9.65, 2.3],
]
CAP = [[0, 0], [9.65, 0]] + [[r, round(6.28 - q, 3)] for r, q in DROP[::-1]] + [[0, 6.28]]
P.part(
    "arcade_plunger",
    "Arcade button plunger",
    "button",
    dict(
        dia=ph(19.3, SEVEN + "+REAR", "upright part over the ring; Sanwa says 19.5", 0.1),
        h=ph(6.28, SEVEN + "+REAR", "middle of its top over the plate; Sanwa says 5.7", 0.1),
    ),
    look=dict(type="button", style="transport", light="#19e34a", cap_color="#101116", ring_dia=27.5, hole_dia=27.5),
    dims=dict(
        ring_top_above_plate=drw(2.8, "OBSC", "level at which it leaves the ring", 0.1),
        upright_to=ph(3.98, "REAR", "upright side over the plate, then the rounding starts", 0.15),
        dome_drop_at_r6=ph(0.23, "REAR", "how far the top has fallen 6 mm from the middle", 0.05),
        dome_drop_at_r8=ph(0.62, "REAR", "how far the top has fallen 8 mm from the middle", 0.05),
        dome_drop_at_r9=ph(1.1, "REAR", "how far the top has fallen 9 mm from the middle", 0.06),
    ),
    profile=dict(kind="revolve", rz=CAP, base="top of the plate", c="photo", src="REAR", tol=0.08),
    material="plastic; metal-coated on the gold and silver editions",
    colour="#101116",
    finish="glossy black, sharp reflections; white (#f3f4f5) on the white edition, gold or silver mirror finish on the special editions",
    detail=[
        "Soft dome with a large round shoulder, no groove (the button of the Midi Fighter 3D has one).",
        "The white plunger is a little more rounded at the shoulder (about 0.2 mm lower at 9 mm).",
        "The plunger itself never lights up.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=pub(2.0, "STORE", "the maker writes: full 2 mm of travel")),
    mount="slides in the clear housing on the switch",
    refs=[
        ("REAR", "side outline of the rear row from desk level"),
        ("TOP", "black plungers from above"),
        ("OBSC", "maker's drawing"),
        ("FL", "gloss and shoulder"),
    ],
    build=["Turn the profile; keep it smooth, no edge at the shoulder.", "Press travel 2 mm straight down."],
    unknown=["shape of the hidden lower part"],
    standard="arcade_button_sanwa_obsf24",
)
P.part(
    "arcade_switch",
    "Switch block under the arcade button",
    "switch",
    dict(
        w=drw(12.2, "OBSC", "block between body and tabs, read off the drawing", 0.6),
        d=est(8.0, "short side, not shown in the drawing", 2),
        h=drw(13.4, "OBSC", "end of the body 18.2 to the tips of the tabs 31.6 under the panel", 0.2),
    ),
    look=dict(type="switch"),
    dims=dict(
        tab_w=pub(2.8, "OBSC", "the drawing names tab size #110, which is 2.8 mm wide", 0.1),
        tab_t=pub(0.5, "OBSC", "the drawing names tab size #110", 0.05),
        tab_pitch=below(8.5, "between the two solder slots", 0.1),
        tabs_off_the_middle=below(2.6, "both tabs stand this far toward the player's side of the turned button", 0.4),
        tab_tips_below_plate=drw(31.6, "OBSC", "they pass through the board", 0.2),
    ),
    profile=dict(
        kind="block with two flat tabs that go through the board",
        base="tips of the tabs, 31.6 mm under the plate",
        c="drw",
        src="OBSC",
        tol=0.6,
        solids=[
            dict(box=[12.2, 8, 4.2], r=0.5, at=[0, 0, 9.2], colour="#1b1b1c"),
            dict(box=[11.0, 6.9, 2.4], r=0.4, at=[0, 2.0, 6.8], colour="#1b1b1c"),
            dict(box=[0.5, 2.8, 6.8], at=[-4.25, 2.6, 0], colour="#d9a850", metal=True),
            dict(box=[0.5, 2.8, 6.8], at=[4.25, 2.6, 0], colour="#d9a850", metal=True),
        ],
    ),
    material="plastic block, gold-coloured brass tabs",
    colour="#1b1b1c",
    finish="matt block, hidden; the bright yellow tabs stand out of the board and are seen from below",
    refs=[
        ("OBSC", "side view with tabs"),
        ("INSIDE", "tabs through the board, from close by"),
        ("OBSCSIDE", "the loose button from the side"),
        ("UNDERW", "32 tabs from below"),
    ],
    build=[
        "Hidden: a plain block with two tabs is enough.",
        "The tab tips stand about 4 mm out of the underside of the board and are seen through the clear plate.",
    ],
    unknown=["exact outline of the block"],
)

# ---- 6. pieces: side buttons and USB ------------------------------------------------------------------------------------------------
dome_r, dome_h = 5.75, 1.15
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
    "Side button: dome of the case wall",
    "button",
    dict(
        dia=ph(11.5, "RIGHT+LEFT+FL+FR", "edge of the dome", 0.4),
        protrude=ph(1.15, "RIGHT+LEFT", "middle of the dome over the wall", 0.15),
    ),
    look=dict(type="button", style="rubber unlit", cap_color="#2a2a30"),
    profile=dict(kind="revolve", rz=DOME, base="outside of the case wall", c="photo", src="RIGHT", tol=0.15),
    dims=dict(
        dome_radius=ph(14.9, "RIGHT+LEFT", "ball radius of the dome, from its width and height", 2),
        boss_inside=below(6.6, "round boss behind the dome that presses the switch, seen from below on the white unit", 0.3),
    ),
    material="silicone rubber, one piece with the case",
    colour="#2a2a30",
    finish="matt like the wall, no sign on it, no light",
    detail=["The edge has no gap: the dome grows out of the wall with a slight kink."],
    motion=dict(kind="press", axis="toward the middle of the case", travel_mm=est(0.5, "rubber over a tact switch", 0.3)),
    mount="part of the wall; a tact switch that lies on its side is behind it",
    refs=[
        ("RIGHT", "three domes on the right end"),
        ("LEFT", "three domes on the left end"),
        ("GOLDSIDE", "domes on the left end from close by"),
        ("GUIDE", "names of the side buttons"),
    ],
    build=[
        "Ball cap 11.5 mm wide and 1.15 mm high, joined to the wall.",
        "Three on each end: middles 20 mm apart, 18.7 above the desk.",
    ],
)
P.part(
    "side_switch",
    "Tact switch behind a side button",
    "switch",
    dict(
        w=tp(7.5, "std:tact_alps_skhh_6mm", "usual lying type on these solder points, along the wall", 0.3),
        d=est(6.8, "usual size of this type, away from the wall", 0.5),
        h=tp(7.1, "std:tact_alps_skhh_6mm", "usual height of this lying type", 0.4),
    ),
    look=dict(type="switch"),
    dims=dict(
        leg_pitch_outer=below(7.0, "two legs of the steel holder, 14.8 mm from the end of the case", 0.1),
        pin_pitch_inner=below(4.5, "two switch pins, 12.3 mm from the end of the case", 0.1),
        plunger_dia=tp(3.5, "std:tact_omron_b3f_6mm", "usual round button of this class", 0.2),
    ),
    profile=dict(
        kind="switch in a bent steel holder",
        base="the board",
        c="3p",
        src="std:tact_alps_skhh_6mm",
        tol=0.5,
        solids=[
            dict(box=[7.5, 3.45, 7.1], r=0.2, at=[0, -0.86, 0], colour="#17181b"),
            dict(box=[7.5, 0.35, 7.0], at=[0, 1.1, 0], colour="#c8c8c4", metal=True),
            dict(cyl=[3.5, 1.3], at=[0, -2.59, 4.0], axis=[0, -1, 0], colour="#17181b"),
        ],
    ),
    material="plastic and tinned steel",
    colour="#17181b",
    finish="matt black, steel holder; its edge can be seen from below beside the board",
    refs=[
        ("UNDERW", "edge and four solder points of each switch"),
        ("INSIDE", "solder points from close by"),
        ("UNDER", "the same on the black unit"),
    ],
    build=[
        "Plain body in a thin steel holder; the round button points to the outside.",
        "Its lower edge shows between board and case from below.",
    ],
    unknown=["maker and type; body sizes are those of the usual type on these solder points"],
)
CUT = 1.8
METAL = [[-4.5, 4.24], [4.5, 4.24], [4.5, -4.24 + CUT], [4.5 - CUT, -4.24], [-4.5 + CUT, -4.24], [-4.5, -4.24 + CUT]]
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
        w=ph(11.03, BACK, "bright metal front; 11.7 over the shell behind it, seen from below", 0.15),
        hgt=ph(10.35, BACK, "bright metal front as far as it can be seen over the rubber", 0.2),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_in_metal_w=ph(9.0, BACK, "opening of the metal front", 0.15),
        opening_in_metal_h=ph(8.48, BACK, "opening of the metal front", 0.15),
        upper_corner_cut=ph(1.8, "REAR", "both upper corners, 45 degrees", 0.15),
        opening_in_plastic_w=tp(8.45, "std:usb_b_receptacle", "USB 2.0 standard", 0.1),
        opening_in_plastic_h=tp(7.78, "std:usb_b_receptacle", "USB 2.0 standard", 0.1),
        tongue_w=tp(
            5.6, "std:usb_b_receptacle", "USB 2.0 standard; its flat front face reads 4.75 = 5.6 less two bevels of 0.38", 0.1
        ),
        tongue_h=tp(3.18, "std:usb_b_receptacle", "USB 2.0 standard; its flat front face reads 2.43", 0.05),
        front_behind_wall=ph(3.45, BACK, "sight lines of two pictures cross there", 0.25),
        shell_w=below(11.7, "seen from below between board and case", 0.2),
        leg_pitch=below(12.03, "two big solder points of the shell", 0.1),
        leg_behind_front=below(10.0, "solder points of the shell behind the metal front", 0.3),
        slits=ph(
            0.35,
            "REAR",
            "six thin slits in the metal front: two in the upper bar 0.96 left and right of the middle, two in each side bar 0.85 over and 3.05 under the middle",
            0.1,
        ),
        depth_on_board=tp(16.4, "std:usb_b_receptacle", "usual depth", 0.5),
    ),
    profile=dict(
        kind="metal box with the type B opening",
        base="its metal front, 3.45 mm behind the wall",
        c="photo",
        src="REAR",
        tol=0.15,
        solids=[
            dict(xy=rounded_rect(11.03, 10.35, 0.35), holes=[METAL], h=0.4, at=[0, 0, -0.4], colour="#cfd0d2", metal=True),
            dict(box=[0.35, 2.2, 1], at=[-0.96, -4.9, -0.7], cut=True),
            dict(box=[0.35, 2.2, 1], at=[0.96, -4.9, -0.7], cut=True),
            *[dict(box=[1.6, 0.35, 1], at=[s * 5.2, v, -0.7], cut=True) for s in (-1, 1) for v in (-0.85, 3.05)],
            dict(
                xy=rounded_rect(11.7, 10.9, 0.6),
                holes=[rounded_rect(11.0, 10.2, 0.5)],
                h=15.9,
                at=[0, 0, -16.4],
                colour="#bfc0c2",
                metal=True,
            ),
            dict(xy=rounded_rect(10.9, 10.1, 0.4), holes=[OPENING], h=8.4, at=[0, 0, -8.9], colour="#0b0c0f"),
            dict(box=[10.9, 10.1, 7.0], at=[0, 0, -15.9], colour="#0b0c0f"),
            dict(inset=[[0, 0], [0, 7.9], [0.38, 8.28]], w=5.6, d=3.18, r=0.1, at=[0, 0.1, -8.9], colour="#2b2d33"),
        ],
    ),
    material="nickel-plated steel, black plastic inside",
    colour="#cfd0d2",
    finish="bright metal front with thin slits, black inside, dark grey tongue with the moulded figures 1 to 4",
    refs=[
        ("REAR", "straight from the rear"),
        ("REARHIGH", "from above: depth in the case"),
        ("WREAR", "the same on the white unit"),
        ("UNDERW", "its solder points and lower edge"),
    ],
    build=[
        "Metal front 11.03 x 10.35 with the type B opening, cut corners up, 3.45 mm behind the wall.",
        "Black inside, tongue 5.6 x 3.18 with a bevelled front, in the middle of the opening.",
        "Two gold contacts over and two under the tongue.",
    ],
    standard="usb_b_receptacle",
    unknown=["maker of the socket"],
)

# ---- 7. pieces: circuit board, all in view through the clear plate ----------------------------------------------------------------------
BC = (75.5, 75.05)  # middle of the outline
own = lambda x, y: [round(x - BC[0], 3), round(y - BC[1], 3)]
R13 = 13.0


def corner(cx, cy, r, a0, a1, n=8):
    return [own(x, y) for x, y in arc(cx, cy, r, a0, a1, n)]


EDGE = (
    corner(17.22 + R13, 17.31 + R13, R13, 180, 270, 12)  # rear left
    + corner(63.0, 17.31 - 3.2, 3.2, 90, 0, 6)
    + corner(66.23 + 3.0, 10.1 + 3.0, 3.0, 180, 270, 6)
    + corner(84.92 - 3.0, 10.1 + 3.0, 3.0, 270, 360, 6)
    + corner(88.1, 17.31 - 3.2, 3.2, 180, 90, 6)
    + corner(133.80 - R13, 17.31 + R13, R13, 270, 360, 12)  # rear right
    + corner(133.80 + 1.9, 49.64 - 1.9, 1.9, 180, 90, 5)
    + corner(140.0 - 1.9, 49.64 + 1.9, 1.9, 270, 360, 5)
    + corner(140.0 - 1.9, 101.6 - 1.9, 1.9, 0, 90, 5)
    + corner(133.80 + 1.9, 101.6 + 1.9, 1.9, 270, 180, 5)
    + corner(133.80 - R13, 133.85 - R13, R13, 0, 90, 12)  # front right
    + corner(101.32 + 1.9, 133.85 + 1.9, 1.9, 270, 180, 5)
    + corner(101.32 - 1.9, 140.02 - 1.9, 1.9, 0, 90, 5)
    + corner(49.33 + 1.9, 140.02 - 1.9, 1.9, 90, 180, 5)
    + corner(49.33 - 1.9, 133.72 + 1.9, 1.9, 0, -90, 5)
    + corner(17.22 + R13, 133.72 - R13, R13, 90, 180, 12)  # front left
    + corner(17.22 - 1.9, 101.4 + 1.9, 1.9, 0, -90, 5)
    + corner(10.97 + 1.9, 101.4 - 1.9, 1.9, 90, 180, 5)
    + corner(10.97 + 1.9, 49.47 + 1.9, 1.9, 180, 270, 5)
    + corner(17.22 - 1.9, 49.47 - 1.9, 1.9, 90, 0, 5)
)
BOARD = ph(
    11.4,
    BELOW,
    "underside of the board above the desk: at this level its 16 holes have the 30.0 mm pitch (black 10.9, white 11.8)",
    0.5,
)
B0 = float(BOARD)
SCREWS_B = [(45.56, 45.45), (105.55, 45.5), (45.56, 105.5), (105.5, 105.6)]
P.part(
    "pcb",
    "Circuit board",
    "other",
    dict(
        w=below(129.05, "over the two side tabs", 0.1),
        d=below(129.92, "over the USB tab and the front tab", 0.1),
        h=est(1.6, "usual board", 0.1),
    ),
    look=dict(type="panel"),
    dims=dict(
        main_field_w=below(116.58, "without the tabs", 0.08),
        main_field_d=below(116.5, "without the tabs", 0.08),
        main_field_r=below(13.0, "four corners: 12.9 to 13.1 on both units", 0.1),
        side_tabs=below(52.0, "length of the two side tabs, which stand out by 6.2", 0.08),
        front_tab_w=below(52.0, "front tab, stands out by 6.25", 0.08),
        usb_tab_w=below(18.7, "rear tab with the USB socket, stands out by 7.2", 0.1),
        tab_corner_r=below(1.9, "small corners and fillets of the tabs", 0.2),
        usb_tab_corner_r=below(3.1, "corners and fillets of the USB tab", 0.3),
        button_hole_dia=below(1.47, "one hole under the middle of every arcade button", 0.08),
        screw_ring_dia=below(9.8, "black printed ring round each board screw, 0.4 wide", 0.1),
        screw_pad_dia=below(8.8, "tinned ring inside it, 0.65 wide", 0.1),
        maker_sign_dia=below(12.8, "round zone in the middle with the maker's sign: leave it blank", 0.2),
    ),
    profile=dict(
        kind="flat board, rounded square with four tabs",
        base="its underside",
        c="photo",
        src="UNDER",
        tol=0.1,
        solids=[
            dict(xy=EDGE, holes=[circle(*own(x, y), 0.735, 16) for y in GRID for x in GRID], h=1.6, colour="#c6d4e8"),
            *[
                dict(
                    xy=circle(*own(x, y), 4.9, 40),
                    holes=[circle(*own(x, y), 4.5, 40)],
                    h=0.03,
                    at=[0, 0, -0.03],
                    colour="#14161b",
                )
                for x, y in SCREWS_B
            ],
            *[
                dict(
                    xy=circle(*own(x, y), 4.4, 40),
                    holes=[circle(*own(x, y), 3.75, 40)],
                    h=0.05,
                    at=[0, 0, -0.05],
                    colour="#d8dadb",
                    metal=True,
                )
                for x, y in SCREWS_B
            ],
        ],
    ),
    material="glass fibre board, white solder lacquer on the lower side",
    colour="#c6d4e8",
    finish="satin, white with a cool blue touch; the copper tracks show as fine raised lines under the lacquer",
    detail=[
        "All chips are on its lower side and are seen through the clear base plate; the LEDs of the rings, the side switches and the USB socket are on the upper side.",
        "Printed in pale letters on the front tab, read from below with the front edge up: MFC-MK2-6, capitals 1.6 mm high, x 68.5 to 82.4, y 136.",
        "In the middle a round metal zone of 12.8 mm with the maker's sign: leave it blank.",
        "Upper side: not to be seen in any picture.",
    ],
    mount="four pan head screws",
    refs=[("UNDER", "black unit from below"), ("UNDERW", "white unit from below"), ("INSIDE", "board from close by, 2000 px")],
    build=[
        "Outline from the list, 1.6 thick.",
        "Put the parts on its lower side: they are in full view through the clear plate.",
        "Four black rings of 9.8 mm and tinned rings of 8.8 mm round the screws.",
    ],
    unknown=["upper side of the board", "thickness", "posts that hold it from above"],
)
P.part(
    "button_solder",
    "Solder points of one arcade button on the board",
    "other",
    dict(
        w=below(11.8, "over the two oval points", 0.2),
        d=below(6.0, "with the test point", 0.3),
        h=est(0.5, "low solder hills", 0.3),
    ),
    look=dict(type="solder"),
    dims=dict(
        oval_w=below(3.3, "two oval solder points", 0.15),
        oval_l=below(5.0, "two oval solder points", 0.15),
        pitch=below(8.49, "between the two ovals", 0.1),
        off_the_middle=below(2.38, "both ovals lie toward the player's side", 0.15),
        test_point_dia=below(1.55, "round test point in front of the right oval", 0.1),
    ),
    profile=dict(
        kind="two oval solder hills and a small round pad",
        base="lower side of the board",
        c="photo",
        src="UNDERW",
        tol=0.15,
        solids=[
            *[dict(xy=rounded_rect(3.3, 5.0, 1.64, 8, s * 4.25, -2.38), h=0.06, colour="#3a3d42") for s in (-1, 1)],
            *[
                dict(
                    inset=[[0.15, 0.0], [0.35, 0.3], [0.9, 0.55]],
                    w=3.3,
                    d=5.0,
                    r=1.64,
                    at=[s * 4.25, -2.38, 0],
                    colour="#c9cdd0",
                    metal=True,
                )
                for s in (-1, 1)
            ],
            dict(cyl=[1.55, 0.05], at=[4.26, -6.11, 0], colour="#cfd2d4", metal=True),
        ],
    ),
    material="solder",
    colour="#c9cdd0",
    finish="bright, uneven, wet look; a thin dark line round each oval",
    refs=[("UNDERW", "all sixteen from below"), ("INSIDE", "solder and tabs from close by")],
    build=[
        "Two oval solder hills 3.3 x 5.0, turned 15 degrees with the button; the yellow tab of the switch stands out of each."
    ],
)
P.part(
    "screw_m3",
    "Pan head screw of the circuit board",
    "screw",
    dict(dia=below(6.35, "head", 0.1), h=est(2.4, "usual pan head of this size", 0.3)),
    look=dict(type="screw"),
    dims=dict(recess_wide=below(3.4, "cross recess", 0.15), length=est(8, "hidden", 3)),
    profile=dict(
        kind="pan head with a cross recess, thread under it",
        base="underside of the head",
        c="photo",
        src="UNDERW",
        tol=0.2,
        solids=[
            dict(rz=[[0, 0], [3.17, 0], [3.17, 0.6], [2.85, 1.35], [2.0, 2.05], [1.0, 2.35], [0, 2.4]]),
            dict(box=[3.4, 0.8, 2], r=0.1, at=[0, 0, 0.9], cut=True),
            dict(box=[0.8, 3.4, 2], r=0.1, at=[0, 0, 0.9], cut=True),
            dict(cyl=[2.9, 8], at=[0, 0, -8]),
        ],
    ),
    material="steel, nickel plated",
    colour="#b9b7b3",
    finish="bright, in full view through the clear plate",
    refs=[("UNDERW", "four screws, straight from below"), ("INSIDE", "from close by"), ("UNDER", "the same on the black unit")],
    build=["Four in a 60 mm square, in line with the gaps between the buttons."],
    unknown=["thread and length"],
)
P.part(
    "ground_led",
    "White LED for the light under the unit",
    "led",
    dict(w=below(3.4, "body with its metal ends", 0.2), d=below(1.6, "body", 0.1), h=est(0.8, "usual height of a 1206 LED", 0.3)),
    look=dict(type="led"),
    profile=dict(
        kind="yellow body between two metal ends, black printed frame round it",
        base="lower side of the board",
        c="photo",
        src="UNDERW",
        tol=0.15,
        solids=[
            dict(box=[2.0, 1.6, 0.8], at=[0, 0, 0], colour="#e9e27a", glow=0.6),
            dict(box=[1.1, 1.5, 0.35], at=[-1.55, 0, 0], colour="#c9cdd0", metal=True),
            dict(box=[1.1, 1.5, 0.35], at=[1.55, 0, 0], colour="#c9cdd0", metal=True),
            dict(xy=rounded_rect(5.4, 3.0, 0.4), holes=[rounded_rect(5.15, 2.75, 0.3)], h=0.03, colour="#14161b"),
        ],
    ),
    material="white LED with yellow phosphor",
    colour="#e9e27a",
    finish="pale lemon yellow when off",
    light=dict(
        colour="#f5f7ff", where="four LEDs shine white through the clear plate on the desk (ground light)", off="lemon yellow"
    ),
    detail=["The user guide names them ground lighting LEDs; the light can be switched off."],
    refs=[("UNDERW", "four LEDs from below"), ("INSIDE", "one from close by"), ("GUIDE", "name and use")],
    build=["One beside each board screw, turned 45 degrees."],
    unknown=["maker and type"],
)
P.part(
    "rgb_led",
    "RGB LED for the ring light",
    "led",
    dict(
        w=tp(3.5, "std:led_smd_3528", "usual size, not seen in any picture", 0.8),
        d=tp(2.8, "std:led_smd_3528", "usual size, not seen in any picture", 0.8),
        h=est(1.9, "usual height of this LED size", 0.5),
    ),
    look=dict(type="led"),
    material="white plastic with a clear window",
    colour="#e9e9e4",
    finish="hidden; only its light is seen through the ring",
    light=dict(colour="#19e34a", where="two under every arcade ring, one to the right, one to the left rear"),
    refs=[
        ("TOP", "two bright spots in every lit ring"),
        ("USED5", "unlit rings from close by: something light shows deep inside"),
        ("GUIDE", "lights and colours"),
    ],
    build=[
        "Two for each arcade button on the upper side of the board.",
        "In Blender let the ring itself glow, brighter at these two places.",
    ],
    unknown=["type and exact place: only their light is seen, through curved clear plastic"],
)
CHIP = lambda id, name, w, d, h, what, how, sources, **kw: P.part(
    id,
    name,
    "other",
    dict(w=below(w, how, 0.15), d=below(d, how, 0.15), h=est(h, "usual height of this package", 0.2)),
    look=dict(type="chip"),
    refs=sources,
    **kw,
    detail=[what],
)
SEEN = [("UNDERW", "straight from below, 3000 px"), ("INSIDE", "from close by, 2000 px"), ("UNDER", "the same on the black unit")]


def legs(n, pitch, w, reach, thick=0.2, wide=0.22, both="y"):
    """rows of n legs on two sides; reach = from the middle to the tips"""
    row = [round((i - (n - 1) / 2) * pitch, 3) for i in range(n)]
    long = reach - w / 2 + 0.3
    out = []
    for s in (-1, 1):
        for u in row:
            m = s * (reach - long / 2)
            out.append(
                dict(
                    box=[wide, long, thick] if both == "y" else [long, wide, thick],
                    at=[u, m, 0] if both == "y" else [m, u, 0],
                    colour="#c9cdd0",
                    metal=True,
                )
            )
    return out


CHIP(
    "chip_main",
    "Main chip",
    10.0,
    10.0,
    1.1,
    "Square chip with 44 legs, turned 45 degrees; it runs the unit and the USB port.",
    "body of a 44-leg square package",
    SEEN,
    profile=dict(
        kind="square body with 44 legs",
        base="lower side of the board",
        c="photo",
        src="UNDERW",
        tol=0.2,
        solids=[
            dict(inset=[[0.1, 0.1], [0, 0.55], [0.1, 1.1]], w=9.95, d=9.95, r=0.3, colour="#1b1d22"),
            *legs(11, 0.8, 10, 6.0, wide=0.37),
            *legs(11, 0.8, 10, 6.0, wide=0.37, both="x"),
        ],
    ),
    material="black epoxy, tinned legs",
    colour="#1b1d22",
    finish="matt, faint grey lettering",
    build=["Turn it by 45 degrees."],
    unknown=["full type number (the lettering is too faint)"],
)
CHIP(
    "chip_led_driver",
    "LED driver chip",
    9.75,
    4.4,
    1.1,
    "28 legs; drives the RGB LEDs. The lettering starts with TLC59.",
    "body",
    SEEN,
    profile=dict(
        kind="flat body with 28 legs",
        base="lower side of the board",
        c="photo",
        src="UNDERW",
        tol=0.2,
        solids=[
            dict(inset=[[0.08, 0.1], [0, 0.55], [0.08, 1.1]], w=9.75, d=4.4, r=0.1, colour="#1b1d22"),
            *legs(14, 0.65, 4.4, 3.65),
        ],
    ),
    material="black epoxy, tinned legs",
    colour="#1b1d22",
    finish="matt, grey lettering",
    build=["Three in a column on the right side as seen from below with the front edge up."],
    unknown=[],
)
CHIP(
    "chip_key_reader",
    "Key reader chip",
    5.15,
    4.35,
    1.1,
    "16 legs; reads the buttons. The lettering says HC165A.",
    "body",
    SEEN,
    profile=dict(
        kind="flat body with 16 legs",
        base="lower side of the board",
        c="photo",
        src="UNDERW",
        tol=0.2,
        solids=[
            dict(inset=[[0.08, 0.1], [0, 0.55], [0.08, 1.1]], w=5.15, d=4.35, r=0.1, colour="#1b1d22"),
            *legs(8, 0.65, 4.35, 3.85),
        ],
    ),
    material="black epoxy, tinned legs",
    colour="#1b1d22",
    finish="matt, grey lettering",
    build=["Three in a column on the left side as seen from below with the front edge up."],
    unknown=[],
)
CHIP(
    "chip_usb_guard",
    "Protection chip of the USB port",
    3.0,
    1.65,
    1.1,
    "Six legs, right behind the USB socket.",
    "body",
    SEEN,
    profile=dict(
        kind="small body with six legs",
        base="lower side of the board",
        c="photo",
        src="UNDERW",
        tol=0.2,
        solids=[dict(box=[3.0, 1.65, 1.1], r=0.1, colour="#1b1d22"), *legs(3, 0.95, 1.65, 1.85, wide=0.6)],
    ),
    material="black epoxy, tinned legs",
    colour="#1b1d22",
    finish="matt",
    build=["One, legs toward the front and the rear."],
    unknown=["type"],
)
CHIP(
    "chip_crystal",
    "Crystal",
    11.6,
    4.9,
    3.5,
    "Bright metal can with round ends on a black foot; its lettering says 16M0.",
    "black foot; the can is 10.9 x 4.2",
    SEEN,
    profile=dict(
        kind="oval metal can on a black foot",
        base="lower side of the board",
        c="photo",
        src="UNDERW",
        tol=0.25,
        solids=[
            dict(box=[11.6, 4.9, 0.8], r=0.1, colour="#15171c"),
            dict(
                inset=[[0, 0.8], [0, 1.2], [0.35, 1.3], [0.35, 3.2], [0.65, 3.5]],
                w=10.9,
                d=4.4,
                r=2.15,
                colour="#a9a49c",
                metal=True,
            ),
            dict(box=[13.6, 1.4, 0.2], colour="#c9cdd0", metal=True),
        ],
    ),
    material="nickel plated can, black plastic foot",
    colour="#a9a49c",
    finish="satin metal with a bright round edge",
    build=["Turn it by 45 degrees beside the main chip."],
    unknown=[],
)
CHIP(
    "reset_switch",
    "Small square switch on the board",
    5.55,
    5.55,
    1.5,
    "Tact switch with an octagonal window of 4.5 mm and a white button; it can not be reached from outside.",
    "steel cover",
    SEEN,
    profile=dict(
        kind="flat square steel cover with an octagonal window and a white button",
        base="lower side of the board",
        c="photo",
        src="UNDERW",
        tol=0.2,
        solids=[
            dict(xy=rounded_rect(5.55, 5.55, 0.5, 2), h=0.8, colour="#b9b2a4", metal=True),
            dict(
                xy=[
                    [
                        round(2.25 * math.cos(math.radians(a)) / math.cos(math.radians(22.5)), 3),
                        round(2.25 * math.sin(math.radians(a)) / math.cos(math.radians(22.5)), 3),
                    ]
                    for a in range(22, 382, 45)
                ],
                h=1.1,
                colour="#dfe3e8",
            ),
            *[
                dict(box=[1.0, 0.5, 0.15], at=[x, y, 0], colour="#c9cdd0", metal=True)
                for x in (-3.0, 3.0)
                for y in (-1.85, 0.1, 1.85)
            ],
        ],
    ),
    material="steel cover, white plastic button",
    colour="#b9b2a4",
    finish="satin steel",
    build=["Turn it by 45 degrees, in the middle line, 30.1 mm in front of the middle of the board."],
    unknown=["what the user would need it for (the guide does not name it)"],
)
CHIP(
    "resistor_net",
    "Block of four resistors",
    3.2,
    1.6,
    0.5,
    "Printed 103; one beside each key reader.",
    "body",
    SEEN,
    profile=dict(
        kind="flat black block with eight metal ends",
        base="lower side of the board",
        c="photo",
        src="UNDERW",
        tol=0.2,
        solids=[dict(box=[3.2, 1.25, 0.5], colour="#17181b"), *legs(4, 0.8, 1.25, 1.25, wide=0.5)],
    ),
    material="ceramic, black lacquer",
    colour="#17181b",
    finish="matt with white figures",
    build=["One beside each key reader."],
    unknown=[],
)


def small(id, name, l, w, h, colour, what, src=SEEN):
    CHIP(
        id,
        name,
        l,
        w,
        h,
        what,
        "with its metal ends",
        src,
        profile=dict(
            kind="tiny block between two metal ends",
            base="lower side of the board",
            c="photo",
            src="UNDERW",
            tol=0.2,
            solids=[
                dict(box=[round(l * 0.5, 2), w, h], colour=colour),
                *[
                    dict(
                        box=[round(l * 0.25, 2), round(w * 1.05, 2), round(h * 0.8, 2)],
                        at=[round(s * l * 0.37, 2), 0, 0],
                        colour="#c9cdd0",
                        metal=True,
                    )
                    for s in (-1, 1)
                ],
            ],
        ),
        material="ceramic with tinned ends",
        colour=colour,
        finish="tiny, bright ends",
        build=["Places in the list; the long side is turned as given."],
        unknown=[],
    )


small("smd_resistor", "Small resistor", 2.5, 0.95, 0.45, "#17181b", "Black with white figures (220, 472, 104, 4701).")
small("smd_capacitor", "Small capacitor", 2.5, 0.95, 0.8, "#a08a72", "Brown grey, no lettering.")
small("smd_capacitor_big", "Large capacitor beside the USB socket", 4.1, 1.7, 1.6, "#a5694a", "Red brown, no lettering.")
small("smd_filter", "Small filter beside the USB socket", 2.8, 1.35, 0.9, "#23262c", "Dark grey, no lettering.")
P.part(
    "header_pads",
    "Ten open solder holes for a plug",
    "other",
    dict(
        w=below(11.7, "2 x 5 holes, pitch 2.54", 0.1),
        d=below(4.1, "2 x 5 holes, pitch 2.54", 0.1),
        h=est(0.05, "flat pads", 0.03),
    ),
    look=dict(type="pads"),
    dims=dict(pitch=below(2.54, "2.536 measured", 0.02), pad_dia=below(1.55, "nine round pads, the first one square", 0.1)),
    profile=dict(
        kind="ten flat metal pads with holes",
        base="lower side of the board",
        c="photo",
        src="UNDERW",
        tol=0.1,
        solids=[
            dict(
                xy=(
                    circle(2.54 * i - 5.08, 2.54 * j - 1.27, 0.78, 20)
                    if (i, j) != (0, 1)
                    else rounded_rect(1.55, 1.55, 0.05, 2, -5.08, 1.27)
                ),
                holes=[circle(2.54 * i - 5.08, 2.54 * j - 1.27, 0.45, 14)],
                h=0.05,
                colour="#cfd2d4",
                metal=True,
            )
            for i in range(5)
            for j in range(2)
        ],
    ),
    material="tinned copper",
    colour="#cfd2d4",
    finish="bright rings",
    refs=[("UNDERW", "straight from below"), ("INSIDE", "from close by")],
    build=["Turn it by 45 degrees beside the main chip; no plug is fitted."],
)
P.part(
    "usb_solder",
    "Solder points of the USB socket",
    "other",
    dict(
        w=below(15.5, "over the two big points", 0.2), d=below(7.2, "over all six points", 0.2), h=est(0.9, "solder hills", 0.4)
    ),
    look=dict(type="solder"),
    dims=dict(
        shell_points_dia=below(3.5, "two big points, 12.03 apart", 0.15),
        pin_points_dia=below(1.55, "four small points, 2.51 x 2.04 apart", 0.1),
    ),
    profile=dict(
        kind="two big and four small solder hills",
        base="lower side of the board; the middle lies between the two big points",
        c="photo",
        src="UNDERW",
        tol=0.15,
        solids=[
            *[
                dict(rz=[[0, 0], [1.75, 0], [1.3, 0.35], [0.7, 0.9], [0, 1.1]], at=[s * 6.0, 0, 0], colour="#c9cdd0", metal=True)
                for s in (-1, 1)
            ],
            *[
                dict(rz=[[0, 0], [0.78, 0], [0.55, 0.4], [0, 0.6]], at=[s * 1.255, y, 0], colour="#c9cdd0", metal=True)
                for s in (-1, 1)
                for y in (-2.7, -4.74)
            ],
        ],
    ),
    material="solder",
    colour="#c9cdd0",
    finish="bright cones",
    refs=[("UNDERW", "straight from below"), ("UNDER", "the same on the black unit")],
    build=["Two cones of 3.5 mm and four of 1.55 mm on the USB tab."],
)
P.part(
    "usb_cable",
    "USB cable that comes with the unit",
    "cable",
    dict(dia=est(4.5, "usual cable of this kind; the picture was not measured", 1.0)),
    look=dict(type="cable"),
    profile=dict(
        kind="lead from a right-angle plug",
        base="middle of the cable",
        c="est",
        src="CABLE",
        tol=5,
        path=[[0, 0, 2.3], [0, -60, 2.3], [40, -140, 2.3], [140, -160, 2.3], [230, -120, 2.3], [250, -20, 2.3]],
        dia=4.5,
    ),
    material="black rubber",
    colour="#17181b",
    finish="matt",
    detail=["Black, right-angle type B plug, two thick ferrite sleeves, straight type A plug."],
    refs=[("CABLE", "cable beside the black unit"), ("TRIO", "units with the socket free")],
    build=["Loose piece in the box; leave it off in the normal view."],
    unknown=["length and thickness"],
)

# ---- 8. places -------------------------------------------------------------------------------------------------------------------
P.place("case", "case", W / 2, D / 2, FOOT)
P.place("top_plate", "top_plate", 75.5, 75.5, H - 3.0, parent="case")
P.place(
    "base_plate",
    "base_plate",
    below(75.55, "middle of the plate", 0.15),
    below(75.52, "middle of the plate", 0.15),
    est(0.85, "its underside looks level with the foot of the walls", 0.4),
    parent="case",
)
for i, (x, y) in enumerate(RIB_X, 1):
    P.place(
        "foot_rib",
        f"rib_{'rear' if y < 75 else 'front'}_{'left' if x < 75 else 'right'}",
        below(x, "middle of the rib"),
        below(y, "middle of the rib"),
        0,
        parent="case",
    )
for x, y in RIB_Y:
    P.place(
        "foot_rib",
        f"rib_{'left' if x < 75 else 'right'}_{'rear' if y < 75 else 'front'}",
        below(x, "middle of the rib"),
        below(y, "middle of the rib"),
        0,
        rot=90,
        parent="case",
    )
for (x, y), n, a in zip(SCREWS, ("rear_left", "rear_right", "front_left", "front_right"), (12, 70, 33, 58)):
    P.place(
        "screw_case",
        f"screw_{n}",
        below(x, "middle of the head"),
        below(y, "middle of the head"),
        0.85 + 0.8,
        rot=a,
        face="bottom",
        parent="base_plate",
    )
    P.place(
        "corner_post", f"post_{n}", below(x, "behind the screw", 0.5), below(y, "behind the screw", 0.5), F + 5.5, parent="case"
    )

for j, y in enumerate(GY, 1):
    for i, x in enumerate(GX, 1):
        n = f"r{j}c{i}"
        P.place(
            "arcade_ring",
            f"ring_{n}",
            x,
            y,
            H,
            rot=-14.5,
            parent="top_plate",
            note="z = top of the plate; the body hangs 18.2 mm below it",
        )
        P.put(
            "arcade_plunger",
            f"arcade_{n}",
            (x, y),
            "pads",
            f"Arcade button {4 * (j - 1) + i}: row {j} from the rear, column {i} from the left",
        )
        P.place("arcade_switch", f"switch_{n}", x, y, H - 31.6, rot=-15, parent=f"ring_{n}")
        P.place("button_solder", f"solder_{n}", x, y, BOARD, rot=15, face="bottom", parent="pcb")
        P.place(
            "rgb_led",
            f"led_{n}_right",
            est(float(x) + 11.0, "brightest place in the lit ring", 1.5),
            est(float(y) + 0.6, "brightest place in the lit ring", 1.5),
            BOARD + 1.6,
            parent="pcb",
        )
        P.place(
            "rgb_led",
            f"led_{n}_left",
            est(float(x) - 9.4, "brightest place in the lit ring", 1.5),
            est(float(y) - 5.0, "brightest place in the lit ring", 1.5),
            BOARD + 1.6,
            parent="pcb",
        )
SIDE_Z = ph(18.7, "RIGHT+LEFT+FL+FR", "middle of the domes above the desk", 0.3)
for face, letter in (("left", "left"), ("right", "right")):
    for i, y in enumerate((54.7, 74.7, 94.7), 1):
        P.put(
            "side_key",
            f"side_{letter}_{i}",
            (ph(y, "RIGHT+LEFT+UNDERW", "middle of the dome and of the boss behind it", 0.3), SIDE_Z),
            "side",
            f"{letter.capitalize()} side {i}, counted from the rear",
            face=face,
        )
        P.place(
            "side_switch",
            f"side_switch_{letter}_{i}",
            below(14.0 if face == "left" else 136.95, "between its solder points", 0.4),
            below(y + (0.7 if face == "left" else 0.95), "middle of its four solder points", 0.1),
            BOARD + 1.6,
            rot=270 if face == "left" else 90,
            parent="pcb",
        )
P.put(
    "usb_b",
    "rear.usb",
    (ph(75.6, BACK, "middle of the socket", 0.1), ph(19.3, BACK, "middle of the metal front above the desk", 0.2)),
    "rear",
    "USB",
    face="rear",
    face_y=3.7,
)

P.place(
    "pcb",
    "pcb",
    below(BC[0], "middle of its outline", 0.1),
    below(BC[1], "middle of its outline", 0.1),
    BOARD,
    parent="top_plate",
)
on = dict(face="bottom", parent="pcb")
spot = lambda v: below(v, "read on the underside, laid flat at the level of the board", 0.2)
for (x, y), n in zip(SCREWS_B, ("rear_left", "rear_right", "front_left", "front_right")):
    P.place(
        "screw_m3",
        f"screw_board_{n}",
        below(x, "middle of the head", 0.1),
        below(y, "middle of the head", 0.1),
        BOARD,
        rot=8,
        **on,
    )
for n, x, y, a in (
    ("front_left", 40.3, 110.4, -45),
    ("front_right", 110.4, 110.6, 45),
    ("rear_left", 40.6, 40.4, 45),
    ("rear_right", 110.75, 40.6, -45),
):
    P.place("ground_led", f"ground_led_{n}", spot(x), spot(y), BOARD, rot=a, **on)
for part, rows in dict(
    chip_main=[("chip_main", 75.5, 35.97, 45)],
    chip_led_driver=[
        ("chip_led_driver_1", 123.7, 45.6, 0),
        ("chip_led_driver_2", 123.6, 75.7, 0),
        ("chip_led_driver_3", 123.5, 105.8, 0),
    ],
    chip_key_reader=[
        ("chip_key_reader_1", 29.3, 45.8, 0),
        ("chip_key_reader_2", 29.25, 75.6, 0),
        ("chip_key_reader_3", 29.15, 105.2, 0),
    ],
    chip_usb_guard=[("chip_usb_guard", 75.9, 22.6, 0)],
    chip_crystal=[("chip_crystal", 83.75, 46.4, 45)],
    reset_switch=[("reset_switch", 75.4, 105.6, 45)],
    resistor_net=[("resistor_net_1", 36.7, 45.75, 0), ("resistor_net_2", 36.6, 75.6, 0), ("resistor_net_3", 36.6, 105.2, 0)],
    smd_resistor=[
        ("r1", 75.4, 97.9, 0),
        ("r2", 74.4, 95.06, 90),
        ("r3", 126.8, 99.7, 90),
        ("r4", 126.8, 69.6, 90),
        ("r5", 126.9, 39.7, 90),
        ("r6", 130.6, 39.9, 90),
        ("r7", 74.8, 26.06, 90),
        ("r8", 76.9, 26.06, 90),
    ],
    smd_capacitor=[
        ("c1", 25.0, 105.2, 90),
        ("c2", 25.1, 75.4, 90),
        ("c3", 25.1, 45.75, 90),
        ("c4", 76.5, 95.06, 90),
        ("c5", 128.75, 99.9, 90),
        ("c6", 128.8, 69.8, 90),
        ("c7", 128.9, 39.9, 90),
        ("c8", 73.06, 44.0, -45),
        ("c9", 68.9, 31.1, 45),
        ("c10", 78.7, 46.25, 45),
        ("c11", 80.8, 44.06, 45),
        ("c12", 83.1, 41.75, 45),
        ("c13", 82.7, 39.8, 45),
        ("c14", 83.5, 30.3, -45),
        ("c15", 81.25, 28.0, -45),
    ],
    smd_capacitor_big=[("c16", 69.75, 26.2, 90)],
    smd_filter=[("l1", 72.2, 26.9, 90)],
    header_pads=[("header_pads", 68.5, 46.8, -45)],
    usb_solder=[("usb_solder", 75.6, 13.7, 0)],
).items():
    for id, x, y, a in rows:
        P.place(part, id, spot(x), spot(y), BOARD, rot=a, **on)
P.place("usb_cable", "usb_cable", 75, -40, 0, shown=False)

# ---- 9. printing: nothing is printed on the case; only a blank zone for the maker's sunk sign ---------------------------------------
P.brand([69.0, 10.7, 82.3, 27.2], "FRONT+WFRONT", "maker's sign sunk into the front wall", face="front")

# ---- 10. proof and words ---------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="")
for key, name in (
    ("TOP", "top"),
    ("FRONT", "front"),
    ("FL", "front-left"),
    ("FR", "front-right"),
    ("LEFT", "left-side"),
    ("RIGHT", "right-side"),
    ("REAR", "rear"),
    ("REARHIGH", "rear-high"),
    ("UNDER", "underside"),
    ("UNDERW", "underside-white"),
):
    P.camera_file(key, f"work/cam-{name}.json")
P.gaps = [
    "Published size: Thomann's 150 x 150 x 38 mm is right (case without buttons, rounded down): the pictures give 151.0 x 151.0 at the widest line, 150.0 at the foot of the walls, 38.87 to the plate. The 154 x 154 x 50 mm of the catalogue list is wrong: the launch page turned 6 x 6 x 1.5 in into 154 x 154 x 38 mm (6 in is 152.4), and 50 mm is no height of this unit; with buttons it is 45.15.",
    "Scale: all sizes hang on the 30.0 mm button pitch. Four standard sizes agree with it to 0.3 %: the 2.54 mm pads and the 12.04 mm USB legs on the board, the Sanwa ring 27.5 wide and 2.8 high.",
    "Not found: a picture of the open case. Not known: wall thickness, ledge under the top plate, corner posts, upper side of the board, type of the RGB LEDs.",
    "Thickness of the clear base plate and of the top plate can not be seen (both est 3.0).",
    "Weight: the store says 2.02 lb (0.916 kg), the launch page of 2013 said 1.2 lb. The first is probably with the box; a scale would settle it.",
    "The edition of 2013 had loose tops of wood, mirror and coloured plastic (145.0 mm wide by the maker's drawing) and a frosted case; the measures here are those of the plain edition sold since 2023.",
    "Printing: none on the top, the walls and the clear plate. The letters across the shop pictures are a watermark, not on the unit.",
    "No spare parts are sold for this unit (maker's store searched).",
]
P.brief = dict(
    summary="A flat soft square, 151 mm wide: one black silicone case with a sloping rim, a plain matt plate with 16 round Sanwa arcade buttons in clear rings that light up in any colour, three soft domes on each end, and a clear bottom through which the white circuit board can be seen.",
    start_from="The Midi Fighter 3D shares only the family of the arcade button (its ring is 27.2, here 27.5; its plunger has a groove, here none). The case is another one: no hard frame, no corner feet, no bank keys, USB at the rear.",
    new_shapes=[
        "case: one soft moulding, sloping rim, walls that lean in downward by 0.5 mm, funnel round the USB socket.",
        "base_plate: clear plate with eight slots; the ribs of the case stand through them and are the feet.",
        "arcade_ring: clear ring with four rough fields and four bright arcs inside; it needs real refraction to look right.",
        "pcb: white board in full view from below with chips, solder and yellow tabs.",
    ],
)
P.play = [
    "Arcade button: press 2 mm down, its clear ring lights up; the plunger stays black.",
    "Side button: press the soft dome toward the middle.",
    "Four white LEDs light the desk under the unit.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
