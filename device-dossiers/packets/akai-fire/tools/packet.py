"""Akai Professional Fire (the FL Studio controller) packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py            (needs the private raw folder; see sources.json)
x, y and plan sizes come from the vector drawing on page 4 of the maker's guide, heights from the rear drawing on page 5, checked
and corrected on straight pictures of the production unit (its feet are 0.6 mm lower than drawn). How each number was read from
the drawing: the scripts in tools/helpers/."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "akai-fire"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
sin, cos = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))
r2 = lambda L: [[round(float(v), 2) for v in q] for q in L]

# ---- 1. sources ----------------------------------------------------------------------------------------------------------
G = "manual/Fire-UserGuide-v1.0.pdf"
P.source("G3", G, page=3, title="User guide p.3: what is in the box, how it is connected")
P.source(
    "G4", G, page=4, title="User guide p.4: top view drawing with numbers, and what the controls 1 to 20 do", tag="drw", tol=0.1
)
P.source(
    "G5",
    G,
    page=5,
    title="User guide p.5: rear view drawing, and what the controls 21, 22 and both rear openings are",
    tag="drw",
    tol=0.1,
)
P.source("G18", G, page=18, title="User guide p.18: technical specifications")
P.source("MAKER", url="https://www.akaipro.com/fire/", title="Maker product page", kind="page")
DJW = "djworx_Akai-Fire-Alpha-Render-"
P.source(
    "TOP", DJW + "Top-V1-Post-6000px-w.jpg", title="Maker press picture, straight-on top view, 2048 px", tag="photo", tol=0.3
)
P.source("HERO_L", DJW + "Hero-Left-V1-Post.jpg", title="Maker press picture, three-quarter view from the front left, 2048 px")
P.source("HERO_R", DJW + "Hero-Right-V3-Post.jpg", title="Maker press picture, three-quarter view from the front right, 2048 px")
P.source(
    "BACK_R",
    DJW + "Back-V1-Post.jpg",
    title="Maker press picture, straight rear view, 2048 px (early model with red rings round the feet)",
    tag="photo",
    tol=0.3,
)
P.source(
    "TEST",
    "bonedo_AKAI_Fire_Bild_01_Test2.jpg",
    title="Magazine photo of the test unit from the front left, 4200 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "TEST_F",
    "bonedo_AKAI_Fire_Bild_03_Front-2048x1229.jpg",
    title="Magazine photo of the test unit from the front and above, 2048 px",
)
P.source(
    "TEST_B",
    "bonedo_AKAI_Fire_Bild_04_Back-2048x1229.jpg",
    title="Magazine photo of the test unit from the rear and above, 2048 px",
)
P.source(
    "TEST_C",
    "googleapis_AKAI_Fire_Bild_02_Interface-2048x1229.jpg",
    title="Magazine photo of the test unit, close, lit pads, 2048 px",
)
P.source(
    "TEST_K",
    "googleapis_AKAI_Fire_Bild_06_Step_Sequencer-2048x1229.jpg",
    title="Magazine photo, left two thirds of the top close up, 2048 px",
)
P.source(
    "TEST_N",
    "googleapis_AKAI_Fire_Bild_07_Note_Mode-2048x1229.jpg",
    title="Magazine photo, pads, track lamps and lower keys close up, NOTE lit, 2048 px",
)
P.source(
    "TEST_D",
    "googleapis_AKAI_Fire_Bild_08_Drum_Mode-2048x1229.jpg",
    title="Magazine photo, pads lit blue and cyan, DRUM lit, 2048 px",
)
P.source(
    "BOX",
    "googleapis_AKAI_Fire_Bild_05_Lieferumfang-2048x1229.jpg",
    title="Magazine photo of the unit switched off with cable, guide and cards, 2048 px",
)
P.source("S_ANG", "sonovente_69853_1.jpg", title="Shop copy of a maker picture, three-quarter view from the front right, 1200 px")
P.source(
    "S_TOP", "sonovente_69853_2.jpg", title="Shop copy of a maker picture, straight-on top view, 1200 px", tag="photo", tol=0.4
)
P.source(
    "S_FRONT", "sonovente_69853_3.jpg", title="Shop copy of a maker picture, straight front view, 1200 px", tag="photo", tol=0.3
)
P.source(
    "S_REAR", "sonovente_69853_4.jpg", title="Shop copy of a maker picture, straight rear view, 1200 px", tag="photo", tol=0.3
)
P.source(
    "S_END",
    "sonovente_69853_5.jpg",
    title="Shop copy of a maker picture, straight view of the right end, 1200 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "UNDER",
    "long-mcquade_lg_3_fe31953ffe86cae9c493c572f7981f51_PXL_20261221_161815537_2.webp",
    title="Used unit, whole underside, 1100 px",
    tag="photo",
    tol=0.5,
)
P.source(
    "USED_F",
    "long-mcquade_lg_3_fe31953ffe86cae9c493c572f7981f51_PXL_20261221_161808435_2.webp",
    title="Used unit switched off, from the front and above, 1100 px",
)
MK = "marktplaats_"
P.source(
    "CORNER_L", MK + "09e08a5b-4b37-4379-8e55-065842bb5745.jpg", title="Unit switched off, front left corner very close, 900 px"
)
P.source(
    "CORNER_R", MK + "a9a56810-ade4-49bb-9bee-16f3bd418361.jpg", title="Unit switched off, front right corner very close, 900 px"
)
P.source(
    "PADS",
    MK + "9dda8a71-7719-4508-b0b6-ce951dd34abc.jpg",
    title="Unit switched off, five pads and the front edge very close, 900 px",
)
P.source("USED_T", MK + "2d13b91c-7292-4471-86d6-7267b8a5fdba.jpg", title="Used unit switched off, from above, 1600 px")
P.source("LIT", MK + "ffc1d8d8-6763-46bd-bffa-3fa3046071fb.jpg", title="Used unit with every lamp on, from above, 1600 px")
P.source("LIT2", MK + "c251054f-9a2c-4db4-a6f2-752ab630c9f4.jpg", title="The same with every lamp on, from above, 1600 px")
P.source("CABLE", MK + "d15a70f4-8d69-43ce-abe8-b230588c7830.jpg", title="The USB cable of a used unit, 1600 px")
P.source(
    "SCREEN",
    "renoise_1a2963fc397d6e9ea60bc9d4348ba2692ef42f98.jpg",
    title="User photo, upper right part close up: display, keys lit red, SELECT knob, 2560 px",
)
P.source("END_L", "sonovente_66489_4.jpg", title="Shop photo, left end of a unit under a clear cover, 1200 px")
P.source("REAR_C", "sonovente_66489_5.jpg", title="Shop photo, rear of a unit under a clear cover, 1200 px")

T4 = lambda v, how, tol=0.1: drw(v, "G4", how, tol)  # read off the top drawing
R5 = lambda v, how, tol=0.1: drw(v, "G5", how, tol)  # read off the rear drawing (a size or a height difference)
DOWN = 0.60  # the drawing stands on 3.80 mm feet, the production unit on 3.20
Z5 = lambda z, how, tol=0.3: drw(
    round(z - DOWN, 3), "G5+S_END", how + f"; drawn at {z:g}, 0.60 mm lower here because the feet are lower than drawn", tol
)
E = lambda v, how, tol=0.2: photo(v, "S_END", how, tol)  # read on the straight picture of the right end

# ---- 2. body -------------------------------------------------------------------------------------------------------------
W, D = pub(316, "G18", "12.44 in; the outline of the drawing without the knobs"), pub(
    166, "G18", "6.55 in; the outline of the drawing without the knobs"
)
FOOT = photo(
    3.2,
    "S_END+S_FRONT+UNDER",
    "sole to flat underside: 3.1 to 3.2 on the end picture, 3.0 to 3.3 on the front picture, 3.2 fits the photo from below; the drawing shows other feet, 3.80 mm high",
    0.3,
)
RISE = R5(23.02, "flat underside z 3.80 to top face z 26.82; the end picture confirms pads, keys and knobs over it within 0.1 mm")
H = FOOT + RISE  # desk to top face
JOINT, LOWTOP = Z5(10.31, "lower edge of the black upper half"), Z5(9.81, "upper edge of the red lower half")
KNOB_H = R5(16.21, "top face to the flat top of a knob")
FEET = [("rear_left", 25.0, 25.0), ("rear_right", 291.0, 25.0), ("front_left", 25.0, 141.0), ("front_right", 291.0, 141.0)]
SCREWS = [
    (17.1, 8.1),
    (117.2, 8.1),
    (200.8, 8.1),
    (308.7, 8.2),
    (81.5, 43.0),
    (235.3, 43.0),
    (7.5, 92.3),
    (308.8, 91.7),
    (81.9, 134.5),
    (235.6, 134.5),
    (7.6, 159.9),
    (117.6, 159.2),
    (209.1, 159.2),
    (309.1, 160.0),
]
P.identity = dict(
    brand="Akai Professional",
    model="Fire",
    maker="inMusic Brands",
    category="pad-controller",
    decks=0,
    mixer_channels=0,
    year_released=tp(2018, "TOP", "date of the news page that carries the press pictures"),
    status="product page of the maker still open in December 2026; some shops list it as no longer available",
    colours=["black over red"],
    made_for="the music program FL Studio",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=T4(2.0, "plan corner of the outer body line"),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(43, "G18", "1.69 in; desk to the top of the knobs, feet included"),
        weight_kg=pub(0.76, "G18", "1.68 lb"),
    ),
    measured=dict(
        flat_underside_above_desk_mm=FOOT,
        lower_half_top_edge_above_desk_mm=LOWTOP,
        upper_half_lower_edge_above_desk_mm=JOINT,
        knob_top_above_desk_mm=H + KNOB_H,
        pad_top_above_desk_mm=H + R5(2.20, "pads"),
        wall_taper_mm=R5(0.25, "the upper walls lean in by this much from the joint to the edge round", 0.05),
        top_edge_radius_mm=R5(2.0, "round between wall and top face"),
    ),
    feet=dict(
        count=4,
        dia_mm=11.3,
        centres_mm=[[x, y] for _, x, y in FEET],
        note="read on the photo from below with a solved camera, +-0.5 mm; the end and front pictures agree",
    ),
    engine=dict(
        body_color="#161617",
        face_color="#161617",
        top_color="#19191b",
        legend_color="#e6e8ec",
        legend_dim_color="#17181a",
        top_roughness=0.55,
        top_metalness=0.0,
        lower_case_color="#c5161d",
        edge_round_mm=2.0,
    ),
)
P.materials = [
    dict(
        part="upper half",
        material="ABS (est)",
        finish="satin black, very fine even grain; front, sides and top share it",
        color="#19191b",
        src="TEST",
        note="colour judged by eye; one evenly lit patch reads #151618 on PADS",
    ),
    dict(part="lower half", material="ABS (est)", finish="satin red, coloured through", color="#c5161d", src="CORNER_L"),
    dict(
        part="pads",
        material="translucent silicone rubber (est)",
        finish="matt milky white, soft edges",
        color="#d9dde1",
        src="PADS",
    ),
    dict(
        part="keys",
        material="translucent plastic (est)",
        finish="satin, light grey, brighter along the edges",
        color="#c3c8cb",
        src="CORNER_L",
    ),
]
P.specs = dict(
    power="over USB, no other supply",
    pads="64 in 4 rows of 16, each with its own light in any colour",
    knobs="4 knobs and 1 select knob that can be pressed",
    keys="16 keys, 4 round mute/solo keys",
    display="small OLED, white on black",
    weight_kg=0.76,
    in_the_box="Fire, USB cable, software card, user guide, safety booklet",
)
P.io = [dict(panel="rear", what="USB type B", count=1), dict(panel="rear", what="security lock slot", count=1)]
P.check(
    "depth of the drawn outline, with the scale set by the width of 316 mm",
    T4(165.91, "outer line, before the 0.05 % correction"),
    166,
    "G18",
    0.5,
)
P.check("height of the drawn unit, sole to knob top", R5(43.03, "rear drawing"), 43, "G18", 0.5)
P.check("height of the production unit, desk to knob top (its feet are 0.6 mm lower than drawn)", H + KNOB_H, 43, "G18", 1.5)
P.check(
    "width against depth of the body on the straight press picture",
    photo(
        1774.52 / 931.01,
        "TOP",
        "outline found as the steepest edge along 84 rows and 112 columns: 135.8, 115.9 to 1910.3, 1046.9 px (tools/helpers/topbox.py)",
        0.01,
    ),
    316 / 166,
    "G18",
    0.6,
)

# ---- 3. pieces -----------------------------------------------------------------------------------------------------------
WHITE, BLACK, RED, FACE = "#e6e8ec", "#0c0c0d", "#c5161d", "#19191b"


def bodies(id, solids, assumed=(), **k):
    """the piece as bodies in the words of SHAPES.md; assumed: numbers in them that nobody measured, they only give the model a depth"""
    f = P.parts[id]["profile"] = P.parts[id]["profile"] or dict(kind="solids", c="drw", src="G4+G5", tol=0.15)
    f.update(solids=solids, **k)
    if assumed:
        f["assumed"] = list(assumed)


flip = lambda L: [[-a, b] for a, b in L[::-1]]
cx, cy = lambda x: round(float(x) - 158, 3), lambda y: round(float(y) - 83, 3)
h, jt, lt, ft = float(H), float(JOINT), float(LOWTOP), float(FOOT)

P.part(
    "lower_case",
    "Lower half of the case, red",
    "chassis",
    dict(
        w=photo(315.4, "S_FRONT+S_END", "red band, 0.3 mm inside the black wall on every side; drawn 316.0", 0.3),
        d=photo(165.4, "S_END", "red band, 0.3 mm inside the black wall", 0.3),
        h=LOWTOP - FOOT,
    ),
    dims=dict(
        band_h=R5(1.80, "upright red band under the joint, z 8.01 to 9.81"),
        slope_deg=R5(45, "the sides turn in to the flat underside at 45 degrees", 1),
        slope_run=R5(3.71, "from the band to the flat underside"),
        slope_rise=R5(3.71, "from the band to the flat underside"),
        corner_r=T4(2.0, "plan corner"),
        lip_inset=R5(0.89, "red rim seen in the joint, this far inside the band"),
        joint_gap=R5(0.50, "dark line between both halves, z 9.81 to 10.31"),
        foot_recess_dia=photo(13.4, "UNDER", "round seat of a foot", 0.5),
        foot_recess_rim_dia=photo(14.8, "UNDER", "light rim round the seat", 0.5),
        foot_recess_depth=est(0.8, "the rim throws a thin shadow only", 0.5),
        screw_well_dia=photo(5.2, "UNDER", "14 round wells", 0.5),
        screw_well_depth=est(6, "dark wells, the screw heads are hardly seen", 3),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=RED,
    finish="satin, coloured through",
    detail=[
        "Seen from the side only a thin red line shows under the black half: a band 1.8 mm high, then the case turns in at 45 degrees to the flat underside.",
        "The flat underside carries four feet in round seats, 14 screw wells and three labels. It has no vents and no handle.",
        "Between both halves runs a 0.5 mm shadow line; in it one sees the red rim that locates the halves.",
        "The maker's early press pictures show red rings round thinner feet; every photo of a real unit shows them without rings.",
    ],
    refs=[
        ("UNDER", "the whole underside"),
        ("G5", "rear view: band, slope and flat underside"),
        ("S_END", "right end"),
        ("CORNER_L", "red band and slope at the front left corner"),
        ("TEST_B", "slope at the rear"),
    ],
    build=[
        "Rounded rectangle 315.4 x 165.4 mm, corner radius 2, from z 7.4 to 9.2.",
        "Turn the sides in at 45 degrees down to the flat underside at z 3.2.",
        "Rim 0.9 mm further inside, up into the upper half.",
        "Four round seats for the feet, 14 screw wells, three label beds.",
    ],
    unknown=["wall thickness", "ribs and posts inside", "depth of the screw wells"],
)
WELL = lambda x, y: dict(cyl=[5.2, 7.0], at=[cx(x), cy(y), round(ft - 1, 2)], cut=True)
SEAT = lambda x, y: dict(
    rz=r2([[0, ft - 0.5], [7.4, ft - 0.5], [7.4, ft], [6.7, ft + 0.4], [6.7, ft + 0.8], [0, ft + 0.8]]),
    at=[cx(x), cy(y), 0],
    cut=True,
)
bodies(
    "lower_case",
    [
        dict(inset=r2([[4.5, ft], [4.15, ft + 0.15], [0.44, ft + 3.86], [0.3, ft + 4.2], [0.3, lt]]), w=316, d=166, r=2.0),
        dict(inset=r2([[0.89, lt - 0.1], [0.89, jt + 0.05]]), w=316, d=166, r=2.0),
    ]
    + [SEAT(x, y) for _, x, y in FEET]
    + [WELL(x, y) for x, y in SCREWS],
    ["depth of the seats 0.8", "depth of the screw wells 6"],
    what="heights from the desk, x and y from the middle of the unit: the case, the rim in the joint, then four seats and 14 wells cut from below",
    section_xz=r2([[4.5, ft], [4.15, ft + 0.15], [0.44, ft + 3.86], [0.3, ft + 4.2], [0.3, lt], [0.89, lt], [0.89, jt]]),
)

P.part(
    "upper_walls",
    "Upper half of the case, black: the four walls and the round top edge",
    "chassis",
    dict(w=W, d=D, h=H - JOINT),
    dims=dict(
        corner_r=T4(2.0, "plan corner"),
        edge_r=R5(2.0, "round between wall and top face; drawn 2.0 in both views"),
        taper=R5(0.25, "the walls lean in by this much from the joint to the edge round, 1 degree", 0.05),
        wall_thickness=est(2.0, "usual wall of a moulded case", 0.7),
        usb_cutout_w=R5(12.86, "at the joint; 12.67 at its upper edge"),
        usb_cutout_top_z=Z5(21.52, "upper edge of the opening"),
        usb_cutout_corner_r=R5(0.5, "upper corners"),
        lock_slot_w=R5(7.0, "opening"),
        lock_slot_h=R5(3.0, "opening"),
        lock_slot_r=R5(0.7, "corners"),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#161617",
    finish="satin black, very fine even grain",
    detail=[
        "In the real unit one moulding with top_cover: the line where both bodies meet, at the foot of the round edge, must not show.",
        "No screw, vent or seam is visible on the top, front or ends.",
        "The front wall carries two groups of silver-white lettering: maker name at the left, partner name at the right (leave both blank).",
        "The rear wall has only the USB socket and the lock slot.",
    ],
    refs=[
        ("G5", "rear wall, taper and edge round"),
        ("G4", "plan"),
        ("S_END", "right end wall"),
        ("S_FRONT", "front wall"),
        ("CORNER_L", "front left corner, grain and gloss"),
        ("CORNER_R", "front right corner"),
        ("TEST_B", "rear wall"),
    ],
    build=[
        "Rounded rectangle 316 x 166 mm, corner radius 2, from the joint up; lean the walls in by 0.25 mm.",
        "Round the upper edge with radius 2.",
        "Open below; hollow with 2 mm walls.",
        "Cut the USB opening (open to the joint) and the lock slot in the rear wall.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside"],
)
EDGE = [[0.25 + 2.0 * (1 - cos(a)), h - 2.0 + 2.0 * sin(a)] for a in (0, 15, 30, 45, 60, 75, 90)]
UZ0, UZ1 = float(Z5(10.515, "")), float(Z5(21.515, ""))
bodies(
    "upper_walls",
    [
        dict(inset=r2([[0, jt]] + EDGE), w=316, d=166, r=2.0),
        dict(box=[312, 162, 30], r=2.0, at=[0, 0, round(jt - 1, 2)], cut=True),
        dict(
            pts=r2(
                [
                    [-6.43, jt - 1],
                    [-6.43, jt],
                    [-6.34, UZ1 - 0.5],
                    [-5.84, UZ1],
                    [5.84, UZ1],
                    [6.34, UZ1 - 0.5],
                    [6.43, jt],
                    [6.43, jt - 1],
                ]
            ),
            d=8,
            at=[cx(287.37), -83, 0],
            cut=True,
        ),
        dict(box=[7.0, 3.0, 8], r=0.7, at=[cx(59.08), -79, round(17.58 - DOWN, 2)], axis=[0, -1, 0], cut=True),
    ],
    ["wall thickness 2.0"],
    what="heights from the desk, x and y from the middle of the unit: the walls with their round edge, hollowed; then the USB opening and the lock slot",
)

P.part(
    "top_cover",
    "Top face of the upper case (flat part, one moulding with upper_walls)",
    "plate",
    dict(
        w=T4(312, "flat part between the round edges"),
        d=T4(162, "flat part between the round edges"),
        h=est(2.0, "usual wall of a moulded case", 0.7),
    ),
    dims=dict(
        groove_w=T4(1.0, "five decorative V grooves with round ends"),
        groove_floor_w=T4(0.08, "flat strip at the bottom of the V", 0.05),
        groove_depth=est(0.45, "a V of about 90 degrees; the drawing shows only its width", 0.25),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=FACE,
    finish="satin black, very fine even grain; white silk-screen print",
    detail=[
        "One opening for each pad, key, lamp and knob and for the display window.",
        "Five shallow V grooves, 1.0 mm wide with round ends: one through the knob labels (y 10.75, x 12.3 to 155.5), one left of the mute keys in two pieces (x 6.0), three upright ones that part the pads into groups of four (x 98.2, 167.0 and 235.8, y 50.6 to 131.0).",
        "In the real unit it runs over the 2 mm round edge into the walls without a line.",
    ],
    refs=[
        ("G4", "outline, openings, grooves and print"),
        ("TEST", "natural finish"),
        ("TOP", "straight on"),
        ("PADS", "print and grain close up"),
        ("TEST_K", "grooves and print close up"),
    ],
    build=[
        "Flat plate, flush in upper_walls and joined with them.",
        "Cut one opening per control from assembly.json.",
        "Cut the five V grooves (recess entries of the printed layer).",
        "Print the white lettering.",
    ],
    unknown=["thickness", "depth of the grooves"],
)

P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=E(11.35, "widest at the case; the photo from below reads 11.3", 0.3), h=FOOT),
    dims=dict(
        low_dia=E(10.2, "near the desk"),
        sole_dia=E(8.75, "flat sole", 0.3),
        edge_r=est(0.6, "round lower edge, judged from the difference between sole and side", 0.4),
    ),
    profile=dict(
        kind="turned",
        what="heights from the desk; the root sits in the seat of the lower half",
        rz=[[0, 0], [4.38, 0], [4.85, 0.2], [5.1, 0.65], [5.65, 3.2], [0, 3.2]],
        solids=[dict(rz=[[0, 0], [4.38, 0], [4.85, 0.2], [5.1, 0.65], [5.65, 3.2], [5.65, 3.9], [0, 3.9]])],
        assumed=["the root reaches 0.7 into its seat"],
        c="photo",
        src="S_END",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#121213",
    finish="matt black",
    detail=[
        "A short cone with a round lower edge, 11.3 mm at the case and 8.8 mm on the desk.",
        "Sits in a round seat; no screw is visible in it.",
        "The drawing in the guide shows another, 3.8 mm high foot with a red ring: it belongs to the early model.",
    ],
    refs=[("UNDER", "all four feet from below"), ("S_END", "side outline"), ("S_FRONT", "side outline from the front")],
    build=["Revolve the profile.", "Place it in the seats of the lower half."],
    unknown=["depth of the seat", "how it is fixed"],
)
P.part(
    "case_screw",
    "Case screw in its well",
    "screw",
    dict(
        dia=est(4.8, "as the case screws of the APC40 MKII of the same maker; here only the dark wells are seen", 1.0),
        h=est(2.0, "as on the APC40 MKII", 0.6),
    ),
    dims=dict(well_dia=photo(5.2, "UNDER", "round wells in the underside", 0.5)),
    look=dict(type="screw"),
    material="black steel (est)",
    colour="#17171a",
    finish="black",
    detail=["14 of them hold both halves together. Their heads lie deep in the wells and are hardly seen."],
    refs=[("UNDER", "all 14 wells"), ("MAKER", "product page")],
    build=["Pan head with a cross recess, 6 mm deep in its well."],
    unknown=["head size", "length", "kind of cross recess"],
)
bodies(
    "case_screw",
    [
        dict(rz=[[0, 0], [2.4, 0], [2.4, 1.2], [1.8, 1.8], [0, 2.0]]),
        dict(box=[0.9, 2.8, 2], r=0.3, at=[0, 0, 1.0], cut=True),
        dict(box=[2.8, 0.9, 2], r=0.3, at=[0, 0, 1.0], cut=True),
    ],
    ["every number: only the wells are seen"],
    c="est",
    src=None,
)


def label(id, name, w, d, colour, finish, detail, tol=0.7):
    P.part(
        id,
        name,
        "label",
        dict(
            w=photo(w, "UNDER", "label laid flat", tol),
            d=photo(d, "UNDER", "label laid flat", tol),
            h=est(0.1, "thin foil or paper", 0.05),
        ),
        dims=dict(corner_r=est(0.8, "small round corners, too soft on the photo to read", 0.6)),
        look=dict(type="label"),
        material="printed foil or paper (est)",
        colour=colour,
        finish=finish,
        detail=detail,
        refs=[("UNDER", "the only photo that shows it"), ("G3", "the guide says the serial number is on the bottom panel")],
        build=[
            "Flat label with small round corners. Print only neutral text blocks: no maker mark, no approval marks, no serial number."
        ],
    )


label(
    "label_barcode",
    "Bar code and serial number label",
    70.1,
    15.3,
    "#e9e9e6",
    "white, black print",
    ["White label, 70 x 15 mm, with a bar code and small black print. Use a made-up bar pattern."],
)
label(
    "label_caution",
    "Maker and caution label",
    75.3,
    49.9,
    "#aab4bf",
    "silver-grey foil, dark print",
    ["Silver-grey foil, 75 x 50 mm, with fine print and approval marks. Leave maker mark and approval marks blank."],
)
label(
    "label_small",
    "Small white label",
    29.9,
    7.9,
    "#ecece8",
    "white, black print",
    ["Small white label, 30 x 8 mm, one line of small print."],
)

# pads and keys
PM = [
    [38.03, 54.54],
    [38.74, 54.55],
    [38.87, 54.64],
    [38.93, 54.82],
    [38.98, 54.86],
    [40.07, 54.86],
    [40.18, 54.83],
    [40.3, 54.74],
    [40.36, 54.6],
    [40.37, 53.87],
    [40.33, 53.67],
    [40.22, 53.51],
    [40.12, 53.44],
    [39.87, 53.37],
    [36.18, 53.37],
    [35.99, 53.41],
    [35.79, 53.56],
    [35.69, 53.8],
    [35.69, 54.6],
    [35.73, 54.71],
    [35.83, 54.82],
    [35.98, 54.86],
    [37.08, 54.86],
    [37.12, 54.82],
    [37.18, 54.64],
    [37.31, 54.55],
]
MARK = r2([x - 38.0, y - 57.753] for x, y in PM)
P.part(
    "pad",
    "Pad",
    "pad",
    dict(
        w=T4(11.0, "foot of the pad"),
        d=T4(15.5, "foot of the pad"),
        h=R5(2.20, "flat top above the top face; the end picture reads 2.18 to 2.23 on four rows"),
        corner_r=T4(1.08, "foot"),
    ),
    dims=dict(
        opening_w=T4(12.0, "opening in the top"),
        opening_d=T4(16.5, "opening in the top"),
        opening_corner_r=T4(1.2, "opening in the top"),
        foot_h=R5(0.30, "upright foot"),
        wall_h=R5(1.80, "end of the leaning wall, start of the round edge"),
        top_w_rear=T4(9.46, "flat top at its rear edge"),
        top_w_front=T4(8.71, "flat top at its front edge"),
        top_d=T4(13.53, "flat top"),
        wall_top_w_rear=T4(10.44, "upper end of the wall, rear"),
        wall_top_w_front=T4(9.62, "upper end of the wall, front"),
        pitch_x=T4(17.2, "centre to centre"),
        pitch_y=T4(22.0, "centre to centre"),
        front_lean=T4(0.73, "the front wall leans in by this much, the rear wall by 0.30"),
        mark_w=T4(4.68, "black mark"),
        mark_h=T4(1.49, "black mark"),
    ),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#d9dde1", hole=dict(w=12.0, d=16.5)),
    material="translucent silicone rubber (est)",
    colour="#d9dde1 off, any colour lit",
    finish="matt milky white, soft edges",
    light=dict(colour="RGB", where="the whole pad glows evenly, a little brighter in the middle", source="TEST"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "soft pad, not measured", 0.4)),
    detail=[
        "Off, the pad is milky white. Dim lights look pale blue-grey, pink or green, full light nearly white with a coloured rim.",
        "The top is flat and level. It is a little narrower at the front than at the rear, and the front wall leans more than the rear wall.",
        "Every pad carries the same black mark near its rear edge: a flat bar with two short feet, 4.7 x 1.5 mm, printed on.",
        "Rows and columns are evenly spaced; the grooves of the cover part them into groups of four.",
    ],
    refs=[
        ("G4", "plan with three outlines and the mark"),
        ("PADS", "five pads off, very close"),
        ("S_END", "height and front slope"),
        ("CORNER_L", "off, at an angle"),
        ("TEST", "lit in several colours"),
        ("LIT", "lit white and red"),
    ],
    build=[
        "Loft the plan outlines in profile.sections, foot to top.",
        "Round the upper edge by about 0.45 mm.",
        "Add the black mark (profile.mark) 0.02 mm above the top.",
        "Translucent white with an area light under it.",
    ],
    unknown=["whether all 64 pads are one mat (likely)", "shape below the cover"],
)
PXZ = [[-5.5, -2.0], [-5.5, 0.3], [-5.1, 1.8], [-4.95, 2.07], [-4.6, 2.2]]
bodies(
    "pad",
    [
        dict(
            box=[11.0, 15.5, 5],
            r=1.08,
            at=[0, 0, -2.0],
            within=[
                dict(pts=PXZ + flip(PXZ), d=20),
                dict(
                    side=[
                        [-7.75, -2.0],
                        [-7.75, 0.3],
                        [-7.46, 1.8],
                        [-7.31, 2.07],
                        [-6.96, 2.2],
                        [6.56, 2.2],
                        [6.88, 2.07],
                        [7.02, 1.8],
                        [7.75, 0.3],
                        [7.75, -2.0],
                    ],
                    w=20,
                ),
            ],
        ),
        dict(xy=MARK, h=0.04, at=[0, 0, 2.19], colour="#111214"),
    ],
    ["reaches 2.0 below the top face"],
    mark=dict(
        outline=MARK, note="x, y from the middle of the pad, y toward the player; the lower edge has a notch between the two feet"
    ),
    sections=[
        dict(h=0, w=11.0, y0=-7.75, y1=7.75, corner_r=1.08),
        dict(h=0.30, w=11.0, y0=-7.75, y1=7.75, corner_r=1.08),
        dict(h=1.80, w_rear=10.44, w_middle=10.25, w_front=9.62, y0=-7.46, y1=7.02, corner_r=0.6),
        dict(h=2.20, w_rear=9.46, w_middle=9.28, w_front=8.71, y0=-6.96, y1=6.56, corner_r=0.4),
    ],
    note="sections: plan outlines at four heights, y from the middle of the pad toward the player; the solids are a simpler body with the mean widths",
)


def key(id, name, opening, foot, face_size, wall, edge, crest, end_r, deep, refs, detail, keys):
    """a tile with a barrel-shaped top (bent from rear to front, straight from left to right). opening and foot: w, d, r on the drawing; face_size: w, d where it leaves the cover; heights over the top face"""
    (ow, od, orr), (fw, fd, fr), (w, d) = opening, foot, face_size
    tw, td = (12.28, 9.38) if id == "key_large" else (11.82, 4.97)
    P.part(
        id,
        name,
        "button",
        dict(
            w=T4(fw, "foot of the key, below the cover"),
            d=T4(fd, "foot of the key, below the cover"),
            h=R5(crest, "crown, the highest line; confirmed on the end picture within 0.1 mm"),
            corner_r=T4(fr, "foot"),
        ),
        dims=dict(
            opening_w=T4(ow, "opening in the top"),
            opening_d=T4(od, "opening in the top"),
            opening_corner_r=T4(orr, "opening in the top"),
            face_w=R5(w, "width where it leaves the cover"),
            top_w=T4(tw, "inner line"),
            top_d=T4(td, "inner line"),
            wall_h=R5(wall, "end of the upright wall at the front and rear"),
            edge_h=R5(edge, "front and rear edge of the top"),
            end_edge_r=R5(end_r, "round edge at both ends"),
        ),
        look=dict(type="button", style="rect", cap_color="#c3c8cb", hole=dict(w=ow, d=od)),
        material="translucent plastic (est)",
        colour="#c3c8cb off",
        finish="satin, light grey, a brighter line along the edges",
        light=dict(where="the whole cap glows", states=keys, source="LIT"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "short click of a tact switch", 0.3)),
        detail=["Tile with a barrel-shaped top: bent from rear to front, straight from left to right."] + detail,
        refs=refs,
        build=[
            "Rounded box with the foot size, sides leaning in slightly (draft).",
            "Bend the top: highest in its middle line.",
            "Round the upper edges.",
            "Opening in the cover 0.3 to 0.4 mm larger on every side.",
        ],
        unknown=["switch under it", "shape below the cover"],
    )
    a = [
        [-fw / 2, -deep],
        [-w / 2, 0],
        [-tw / 2 - end_r, round(crest - end_r, 2)],
        [-tw / 2 - 0.3 * end_r, round(crest - 0.3 * end_r, 2)],
        [-tw / 2, crest],
    ]
    R = ((td / 2) ** 2 + (crest - edge) ** 2) / (2 * (crest - edge))
    crown = [
        [u * td / 2, crest - R + math.sqrt(R * R - (u * td / 2) ** 2)] for u in (-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1)
    ]
    b = [
        [-fd / 2, -deep],
        [-d / 2, 0],
        [-(d / 2 - (d - td) / 2 * 0.12), wall],
        [-(td / 2 + (d - td) / 2 * 0.35), round((wall + 2 * edge) / 3, 2)],
    ]
    bodies(
        id,
        [
            dict(
                box=[fw, fd, deep + 3],
                r=fr,
                at=[0, 0, -deep],
                within=[dict(pts=r2(a + flip(a)), d=fd + 6), dict(side=r2(b + crown + flip(b)), w=fw + 6)],
            )
        ],
        crown_r=round(R, 1),
    )


OFF = "Off, it is an even milky light grey."
key(
    "key_small",
    "Small key (MODE, PATTERN up and down, GRID left and right)",
    (13.7, 6.7, 1.2),
    (13.07, 6.07, 0.7),
    (12.78, 5.73),
    0.94,
    1.26,
    1.47,
    0.4,
    3.3,
    [
        ("G4", "plan with four outlines"),
        ("G5", "height and crown"),
        ("TEST", "both PATTERN keys and MODE"),
        ("SCREEN", "PATTERN keys lit red"),
        ("CORNER_R", "GRID keys off"),
        ("S_END", "side outline"),
    ],
    [OFF, "The upper edges are round, the corners tight."],
    dict(PATTERN="red", GRID="red", MODE="no light seen"),
)
key(
    "key_large",
    "Large key (BROWSER and the ten keys along the front)",
    (14.3, 11.3, 1.3),
    (13.5, 10.5, 0.8),
    (13.33, 10.33),
    0.91,
    1.39,
    1.59,
    0.5,
    3.3,
    [
        ("G4", "plan with four outlines"),
        ("G5", "BROWSER in the rear view: height and crown"),
        ("CORNER_L", "STEP, NOTE and DRUM off, very close"),
        ("S_END", "side outline"),
        ("TEST", "lower keys, three of them lit"),
        ("LIT", "every key lit"),
    ],
    [OFF, "A thin bright line runs along the upper edges and the corners."],
    dict(
        BROWSER="red",
        STEP_to_ALT="yellow or amber",
        PATTERN_SONG="yellow or green",
        PLAY="green or amber",
        STOP="amber",
        REC="red or orange",
    ),
)
P.part(
    "mute_key",
    "Mute / solo key, round",
    "button",
    dict(dia=T4(8.21, "foot of the key"), h=R5(2.20, "flat top above the top face")),
    dims=dict(
        opening_dia=T4(9.10, "opening in the top"),
        wall_h=R5(1.71, "end of the wall, start of the round edge"),
        wall_top_dia=T4(8.04, "upper end of the wall"),
        top_dia=T4(7.04, "flat top"),
        disc_dia=T4(6.20, "black printed disc"),
    ),
    look=dict(type="button", style="round", cap_color="#9da1a2", hole_dia=9.1),
    material="translucent plastic (est), black print",
    colour="#9da1a2 ring off, #1f1f20 disc",
    finish="satin ring, flat black disc",
    light=dict(
        colour="#6fbf3f",
        where="only the ring round the black disc and the side wall glow",
        states=["green", "off"],
        source="TEST",
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "short click of a tact switch", 0.3)),
    detail=[
        "A round cap with a flat top. A black disc 6.2 mm wide covers the middle, so the light shows as a thin ring.",
        "Off, the ring is clear grey.",
    ],
    refs=[
        ("G4", "plan"),
        ("G5", "height"),
        ("CORNER_L", "off, very close"),
        ("TEST", "lit green"),
        ("LIT", "lit green, from above"),
    ],
    build=["Revolve the profile.", "Black disc on the flat top.", "Opening 9.1 mm."],
    unknown=["switch under it"],
)
bodies(
    "mute_key",
    [
        dict(rz=[[4.1, -2.0], [4.1, 0], [4.02, 1.71], [3.88, 2.05], [3.52, 2.20]]),
        dict(cyl=[6.2, 0.04], at=[0, 0, 2.19], colour="#1a1a1b"),
    ],
    ["reaches 2.0 below the top face"],
)
P.part(
    "track_lamp",
    "Track lamp, upright bar",
    "led",
    dict(
        w=T4(3.0, "lens"),
        d=T4(8.4, "lens"),
        h=est(0.02, "looks flush with the top face on every picture", 0.15),
        corner_r=T4(0.5, "lens"),
    ),
    dims=dict(
        opening_w=T4(3.4, "hole in the cover"),
        opening_d=T4(8.8, "hole in the cover"),
        opening_corner_r=T4(0.7, "hole in the cover"),
    ),
    look=dict(type="led", light="#6fbf3f"),
    material="translucent plastic (est)",
    colour="#5a5d68 off",
    finish="smooth, flush",
    light=dict(colour="#6fbf3f", where="the whole bar", states=["green", "orange-red", "off"], source="TEST"),
    detail=["Off, it is a dark smoky grey bar, lighter than the cover."],
    refs=[("G4", "plan"), ("CORNER_L", "off, very close"), ("TEST_N", "close up"), ("TEST", "lamp of row 4 lit green")],
    build=["Rounded bar 3.0 x 8.4 mm, flush in an opening 3.4 x 8.8 mm."],
    unknown=["thickness"],
)
bodies("track_lamp", [dict(box=[3.0, 8.4, 1.5], r=0.5, at=[0, 0, -1.48])], ["thickness 1.5"])
P.part(
    "mode_lamp",
    "Mode lamp, round",
    "led",
    dict(dia=T4(3.0, "lens"), h=est(0.02, "looks flush with the top face on every picture", 0.15)),
    dims=dict(opening_dia=T4(3.2, "hole in the cover")),
    look=dict(type="led", light="#ff2a48"),
    material="translucent plastic (est)",
    colour="#57585a off",
    finish="smooth, flush",
    light=dict(colour="#ff2a48", where="the whole lens", states=["red", "off"], source="TEST"),
    detail=["Off, it is a dull grey disc.", "One or two of the four are lit, they show the knob mode."],
    refs=[("G4", "plan"), ("TEST", "CHANNEL lit red, three lamps off"), ("TEST_K", "close up")],
    build=["Round lens 3.0 mm, flush in a hole 3.2 mm."],
    unknown=["thickness"],
)
bodies("mode_lamp", [dict(cyl=[3.0, 1.5], at=[0, 0, -1.48])], ["thickness 1.5"])

# knobs: outline from the rear drawing, 18 grooves from the plan
KRZ = [
    [0, 0.20],
    [9.0, 0.20],
    [8.94, 2.02],
    [8.85, 2.33],
    [8.55, 2.79],
    [8.27, 3.26],
    [8.02, 3.75],
    [7.75, 4.40],
    [7.53, 5.07],
    [7.34, 5.76],
    [7.13, 6.57],
    [6.95, 7.38],
    [6.79, 8.20],
    [6.61, 9.27],
    [6.46, 10.35],
    [6.33, 11.44],
    [6.23, 12.57],
    [6.15, 13.70],
    [6.07, 14.83],
    [5.93, 15.12],
    [5.06, 16.20],
    [0, 16.21],
]


def rad(z):
    return next(
        a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(KRZ[1:], KRZ[2:]) if a[1] <= z <= b[1] and b[1] > a[1]
    )


GR = (
    [[8.02 + 0.33, 3.75], [rad(4.2) + 0.12, 4.2]] + [[rad(z), z] for z in (4.8, 6, 8, 10, 12, 14)] + [[6.07, 15.1], [5.95, 16.6]]
)  # middle line of a groove: radius, height


def knob(id, name, kind, look, motion, refs, detail, **k):
    P.part(
        id,
        name,
        kind,
        dict(dia=R5(18.0, "skirt, lower edge; 17.9 where it starts to narrow"), h=KNOB_H, top_dia=R5(10.12, "flat top")),
        dims=dict(
            skirt_h=R5(1.82, "upright skirt, h 0.20 to 2.02"),
            gap_below=R5(0.20, "lower edge above the top face"),
            grip_dia_low=R5(13.9, "at h 7.4"),
            grip_dia_high=R5(12.14, "at h 14.8"),
            top_chamfer_h=R5(1.08, "chamfer round the flat top"),
            groove_count=T4(18, "counted, every 20 degrees, the first toward the rear", 0),
            groove_w=T4(0.66, "width in the plan"),
            groove_depth=est(
                0.33,
                "half the drawn width, as for a round cutter; the plan shows the groove floor at radius 5.66 at the top, where the grip has about 5.95",
                0.15,
            ),
            spin_groove_pitch=T4(0.14, "36 fine rings on the flat top", 0.02),
        ),
        profile=dict(kind="revolve", what="height over the top face", rz=KRZ, c="drw", src="G5", tol=0.1),
        look=look,
        material="plastic (est)",
        colour="#141416 body, #3d3f42 top",
        finish="satin black; the flat top has a fine spun sheen, dark grey",
        motion=motion,
        mount="push fit on a shaft (est)",
        detail=[
            "A wide skirt narrows in a soft curve to a slender grip with 18 upright grooves that fade out above the skirt.",
            "The top is flat with a chamfer; the grooves notch the chamfer. It is covered by a grey face with fine rings that shine like a fan. No pointer and no dots.",
            "It stands in a round recess of the cover, see knob_well.",
        ]
        + detail,
        refs=refs,
        build=[
            "Revolve the profile.",
            "Cut 18 grooves with a round cutter of 0.66 mm along profile.grooves.",
            "Grey spun face on the flat top.",
        ],
        unknown=["shaft", "underside"],
        **k,
    )
    bodies(
        id,
        [dict(rz=KRZ)]
        + [dict(path=r2([r * sin(20 * n), -r * cos(20 * n), z] for r, z in GR), dia=0.66, cut=True) for n in range(18)]
        + [dict(cyl=[10.0, 0.03], at=[0, 0, 16.2], colour="#3d3f42", metal=True)],
        grooves=dict(middle_line_radius_height=r2(GR), count=18, first_deg=0, cutter_dia=0.66),
    )


knob(
    "knob",
    "Knob",
    "knob",
    dict(type="knob", style="no_pointer", cap_color="#3d3f42", body_color="#141416"),
    dict(kind="rotate", axis="z", range_deg=est(360, "turns without end: it has no pointer and no end marks", 0)),
    [
        ("G5", "side outline"),
        ("G4", "plan with 18 grooves and the rings of the top"),
        ("TEST", "natural look"),
        ("CORNER_L", "four knobs from the front"),
        ("S_END", "side outline"),
    ],
    [],
)
knob(
    "select_knob",
    "Select knob, turn and press",
    "encoder",
    dict(type="knob", style="no_pointer", cap_color="#3d3f42", body_color="#141416"),
    dict(
        kind="rotate and press",
        axis="z",
        range_deg=est(360, "endless: it scrolls through lists", 0),
        travel_mm=est(0.5, "usual push encoder", 0.3),
    ),
    [("G5", "side outline"), ("G4", "plan"), ("SCREEN", "close up"), ("TEST", "natural look")],
    ["The same cap as the other four; this one can be pressed."],
    same_as="knob",
)
P.part(
    "knob_well",
    "Round recess in the cover for a knob (part of the top moulding)",
    "ring",
    dict(dia=T4(20.07, "outer line round the knob"), h=est(1.2, "only a dark ring shows", 0.7)),
    dims=dict(
        opening_dia=T4(20.07, "outer line round the knob"),
        inner_dia=T4(19.05, "second line round the knob"),
        bevel_w=T4(0.51, "between both lines"),
    ),
    look=dict(type="ring"),
    material="part of the upper case",
    colour="#101011",
    finish="as the cover; reads as a dark ring 1 mm wide round the skirt",
    detail=[
        "Two lines round every knob: a bevel 0.5 mm wide, then a gap of 0.5 mm to the skirt.",
        "Listed by itself only so that it is not forgotten: there is no joint.",
    ],
    refs=[("G4", "both rings round every knob"), ("TEST", "dark ring round the skirts")],
    build=["Bevel 0.5 mm wide from 20.07 to 19.05 mm, then a flat floor below the skirt."],
    unknown=["depth", "hole for the shaft"],
)
bodies(
    "knob_well",
    [dict(cyl=[20.07, 0.2]), dict(rz=[[9.52, 0.2], [9.52, 0.69], [10.03, 1.2], [10.03, 0.2], [9.52, 0.2]])],
    ["depth 1.0", "the bevel is taken as 45 degrees"],
)

# display
P.part(
    "display_window",
    "Display window: black plate with a bevelled opening",
    "bezel",
    dict(w=T4(32.5, "plate"), d=T4(24.0, "plate"), h=est(1.6, "only its face is seen", 0.7), corner_r=T4(1.75, "plate")),
    dims=dict(
        opening_w=T4(33.12, "opening in the top"),
        opening_d=T4(24.62, "opening in the top"),
        opening_corner_r=T4(2.02, "opening in the top"),
        gap=T4(0.31, "dark line all round"),
        bevel_outer_w=T4(24.89, "upper edge of the bevel"),
        bevel_outer_d=T4(13.53, "upper edge of the bevel"),
        bevel_inner_w=T4(22.85, "lower edge of the bevel"),
        bevel_inner_d=T4(11.48, "lower edge of the bevel"),
        bevel_depth=est(1.0, "taken as 45 degrees", 0.5),
    ),
    look=dict(type="bezel"),
    material="black plastic (est)",
    colour="#1b1b1d",
    finish="satin black like the cover, set off by a thin dark line",
    detail=[
        "Flush with the cover; only the fine gap round it shows.",
        "The opening has a bevel 1.0 mm wide on all four sides that catches the light at the rear and right.",
    ],
    refs=[("G4", "plate, bevel and picture area"), ("TEST", "natural look"), ("SCREEN", "close up, switched on")],
    build=[
        "Plate 32.5 x 24.0 mm, corner radius 1.75, flush in an opening 0.3 mm larger on every side.",
        "Bevelled opening 24.9 x 13.5 mm narrowing to 22.9 x 11.5 mm.",
    ],
    unknown=["depth of the bevel", "thickness"],
)
bodies(
    "display_window",
    [
        dict(inset=[[0, 0], [0, 1.5], [0.1, 1.6]], w=32.5, d=24.0, r=1.75),
        dict(inset=[[1.12, 0.5], [1.02, 0.6], [0, 1.62]], w=24.89, d=13.53, r=0.1, cut=True),
        dict(box=[22.85, 11.48, 1.0], at=[0, 0, -0.2], cut=True),
    ],
    ["thickness 1.6", "bevel 1.0 deep"],
)
P.part(
    "display",
    "Display",
    "display",
    dict(
        w=T4(22.85, "glass seen in the window"),
        d=T4(11.48, "glass seen in the window"),
        h=est(-1.0, "lies at the lower edge of the bevel", 0.5),
    ),
    dims=dict(
        picture_w=T4(21.74, "picture area"),
        picture_d=T4(10.86, "picture area"),
        glass_below_top_face=est(1.1, "at the lower edge of the bevel", 0.5),
    ),
    look=dict(type="display", style="oled", screen=dict(x=200.6, y=27.0, w=21.74, d=10.86), accent="#e8f0ff"),
    material="glass",
    colour="#0c0c12",
    finish="gloss; off it is black, lit it shows white dots on black that look slightly blue",
    light=dict(colour="#e8f0ff", where="picture area only", note="show our own generic lines, never the maker's start picture"),
    detail=[
        "One colour, white on black.",
        "Shows the value that is being changed, the name of the pattern, bars and small graphs.",
    ],
    refs=[("G4", "picture area"), ("SCREEN", "switched on, close up"), ("TEST", "switched on")],
    build=["Glass sheet below the bevelled opening.", "Emissive picture area 21.7 x 10.9 mm with our own picture."],
    unknown=["how deep the glass lies"],
)
bodies(
    "display",
    [
        dict(box=[22.85, 11.48, 0.1], at=[0, 0, 0]),
        dict(box=[21.74, 10.86, 0.02], at=[0, 0, 0.1], colour="#171a2a"),
        dict(box=[12.0, 1.7, 0.02], at=[-4.0, -3.6, 0.12], colour="#e8f0ff", glow=1.0),
        dict(box=[19.0, 0.5, 0.02], at=[0, 1.0, 0.12], colour="#e8f0ff", glow=1.0),
        dict(box=[11.0, 1.4, 0.02], at=[-4.0, 3.2, 0.12], colour="#e8f0ff", glow=1.0),
    ],
    ["the bright bars stand for our own picture"],
)

# rear
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=R5(12.0, "metal shell"), hgt=R5(10.7, "metal shell"), recess=est(0.6, "its frame looks a little behind the wall", 0.5)
    ),
    dims=dict(
        cutout_w=R5(12.86, "opening in the case at the joint"),
        mouth_w=R5(9.25, "opening for the plug"),
        mouth_h=R5(7.70, "opening for the plug"),
        tongue_w=R5(5.5, "black tongue"),
        tongue_h=R5(3.0, "black tongue"),
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="metal shell, black plastic inside",
    colour="#b9bcc0 shell, #0f0f10 inside",
    finish="bright metal frame, black mouth",
    detail=[
        "The plug opening has its two upper corners cut at 45 degrees; the tongue stands in its middle.",
        "The opening in the case is open at the bottom: the lower half closes it.",
    ],
    refs=[
        ("G5", "front face of the socket"),
        ("BACK_R", "straight on"),
        ("TEST_B", "with a plug in it"),
        ("REAR_C", "photo of a real unit"),
    ],
    build=["Metal frame 12.0 x 10.7 mm, black insert, plug opening 9.25 x 7.7 mm with cut upper corners, tongue 5.5 x 3.0 mm."],
    unknown=["how deep it lies"],
)
MOUTH = [[-4.62, 3.85], [-4.62, -2.2], [-3.0, -3.85], [3.0, -3.85], [4.62, -2.2], [4.62, 3.85]]
bodies(
    "usb_b",
    [
        dict(box=[12.0, 10.7, 0.4], r=0.4, at=[0, 0, -1.0], colour="#b9bcc0", metal=True),
        dict(box=[11.9, 10.6, 9.0], r=0.4, at=[0, 0, -10.0], colour="#0f0f10"),
        dict(xy=MOUTH, h=9.0, at=[0, 0, -9.5], cut=True),
        dict(box=[5.5, 3.0, 7.0], r=0.2, at=[0, 0, -9.6], colour="#0f0f10"),
    ],
    ["depth of the mouth 8.9", "frame 0.6 behind the wall"],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(w=R5(7.0, "opening"), hgt=R5(3.0, "opening"), recess=est(4, "usual depth behind such a slot", 1.5)),
    dims=dict(corner_r=R5(0.7, "corners")),
    look=dict(type="socket", style="kensington"),
    standard="kensington_slot",
    material="opening in the upper half",
    colour="#050505",
    finish="dark opening",
    detail=[
        "A plain lying slot with round corners. The small lock sign to its left is moulded or printed black on black and can hardly be seen: leave it blank."
    ],
    refs=[("G5", "place and size"), ("BACK_R", "straight on"), ("TEST_B", "photo of a real unit")],
    build=["Slot 7.0 x 3.0 mm, corner radius 0.7, cut in the rear wall."],
    unknown=["what lies behind it"],
)
bodies(
    "lock_slot", [dict(box=[7.0, 3.0, 0.2], r=0.7, at=[0, 0, -4.0])], ["a dark sheet 4 mm behind the wall stands for the inside"]
)

# ---- 4. places -----------------------------------------------------------------------------------------------------------
P.place("lower_case", "case.lower", W / 2, D / 2, 0)
P.place("upper_walls", "case.upper", W / 2, D / 2, 0)
P.place("top_cover", "case.top", W / 2, D / 2, H - 2.0)
U = lambda v, tol=0.5: photo(v, "UNDER", "photo from below, camera solved on the outline", tol)
for n, x, y in FEET:
    P.place("foot", f"foot.{n}", U(x), U(y), 0)
for i, (x, y) in enumerate(SCREWS, 1):
    P.place("case_screw", f"bottom.screw_{i:02d}", U(x), U(y), FOOT + est(5.0, "deep in its well", 2.0), face="bottom")
P.place("label_barcode", "bottom.label_barcode", U(155.35), U(48.05), FOOT, face="bottom")
P.place("label_caution", "bottom.label_caution", U(157.45), U(83.15), FOOT, face="bottom")
P.place("label_small", "bottom.label_small", U(180.45), U(113.45), FOOT, face="bottom")
ROWS = [57.75, 79.75, 101.76, 123.76]
for r, y in enumerate(ROWS, 1):
    for c in range(16):
        P.put(
            "pad",
            f"pad.{r}_{c + 1:02d}",
            (T4(38.0 + 17.2 * c, "middle of the foot"), T4(y, "middle of the foot")),
            "pads",
            f"Pad row {r}, column {c + 1}",
            manual_ref="12",
        )
    P.put(
        "mute_key",
        f"mute.{r}",
        (T4(16.0, "middle"), T4(y, "middle")),
        "mute",
        f"Mute / solo, row {r}",
        manual_ref="11",
        **(dict(group_label="MUTE", sublabel="SOLO") if r == 2 else {}),
    )
    P.put("track_lamp", f"lamp.track_{r}", (T4(26.0, "middle"), T4(y, "middle")), "mute", f"Track lamp, row {r}")
for k, y, word in (("channel", 8.0, "CHANNEL"), ("mixer", 13.5, "MIXER"), ("user_1", 19.0, "USER 1"), ("user_2", 24.5, "USER 2")):
    P.put(
        "mode_lamp",
        f"lamp.{k}",
        (T4(10.0, "middle"), T4(y, "middle")),
        "knobs",
        f"Knob mode lamp {word}",
        side_label=word,
        manual_ref="1",
    )
for k, x, y, word, sec, ref, more in (
    ("mode", 16.0, 38.55, "Knob mode", "knobs", "1", {}),
    ("pattern_up", 169.0, 18.45, "Pattern up", "pattern", "7", dict(cap_icon=None)),
    ("pattern_down", 169.0, 35.55, "Pattern down", "pattern", "7", dict(label="PATTERN")),
    ("grid_left", 276.1, 27.0, "Grid left", "grid", "10", dict(side_label="GRID")),
    ("grid_right", 298.7, 27.0, "Grid right", "grid", "10", dict(side_label="GRID")),
):
    P.put(
        "key_small",
        f"key.{k}",
        (T4(x, "middle"), T4(y, "middle")),
        sec,
        word,
        manual_ref=ref,
        **{a: b for a, b in more.items() if b},
    )
P.put(
    "key_large",
    "key.browser",
    (T4(231.6, "middle"), T4(27.0, "middle")),
    "browser",
    "Browser",
    sublabel="BROWSER",
    manual_ref="8",
    light="#ff2a2a",
)
AMBER = "#ffb01e"
for k, x, a, b, name, ref, light in (
    ("step", 16.0, "STEP", "ACCENT", "Step mode / accent", "13", AMBER),
    ("note", 39.3, "NOTE", "SNAP", "Note mode / snap", "14", AMBER),
    ("drum", 62.6, "DRUM", "TAP", "Drum mode / tap tempo", "15", AMBER),
    ("perform", 85.9, "PERFORM", "OVERVIEW", "Performance mode / overview", "16", AMBER),
    ("shift", 109.2, None, "SHIFT", "Shift", "17", AMBER),
    ("alt", 132.5, None, "ALT", "Alt", "18", AMBER),
    ("pattern_song", 228.85, "PATTERN/SONG", "METRONOME", "Pattern or song / metronome", "19", AMBER),
    ("play", 252.15, None, "WAIT", "Play / wait for input", "20", "#52d63a"),
    ("stop", 275.45, None, "COUNTDOWN", "Stop / countdown", "21", AMBER),
    ("rec", 298.75, None, "LOOP REC", "Record / loop record", "22", "#ff3b1e"),
):
    P.put(
        "key_large",
        f"key.{k}",
        (T4(x, "middle"), T4(149.51, "middle")),
        "modes" if x < 200 else "transport",
        name,
        manual_ref=ref,
        light=light,
        **({"label": a} if a else {}),
        **({"sublabel": b} if b else {}),
    )
KX = [
    ("volume", 41.6, "VOLUME", "VOLUME", "Channel volume"),
    ("pan", 76.6, "PAN", "PAN", "Channel pan"),
    ("filter", 111.6, "FILTER", "LOW EQ", "Filter / low EQ"),
    ("resonance", 146.6, "RESONANCE", "HIGH EQ", "Resonance / high EQ"),
]
for n, (k, x, a, b, name) in enumerate(KX, 3):
    P.put("knob", f"knob.{k}", (T4(x, "middle"), T4(27.0, "middle")), "knobs", name, label=a, sublabel=b, manual_ref=str(n))
    P.place("knob_well", f"well.{k}", T4(x, "middle"), T4(27.0, "middle"), H - 1.2)
P.put(
    "select_knob",
    "knob.select",
    (T4(253.6, "middle"), T4(27.0, "middle")),
    "browser",
    "Select: turn, push = enter",
    sublabel="SELECT",
    manual_ref="9",
)
P.place("knob_well", "well.select", T4(253.6, "middle"), T4(27.0, "middle"), H - 1.2)
P.place("display_window", "display.window", T4(200.6, "middle"), T4(27.0, "middle"), H - 1.6)
P.put("display", "display", (T4(200.6, "middle"), T4(27.0, "middle")), "display", "Display", manual_ref="2", h_seat=-1.1)
P.put(
    "usb_b",
    "rear.usb",
    (R5(287.37, "middle of the shell"), Z5(15.87, "middle of the shell")),
    "rear",
    "USB to the computer, also the power supply",
    face="rear",
    manual_ref="rear 1",
)
P.put(
    "lock_slot",
    "rear.lock",
    (R5(59.08, "middle of the slot"), Z5(17.58, "middle of the slot")),
    "rear",
    "Security lock slot",
    face="rear",
    manual_ref="rear 2",
)

# ---- 5. printing: boxes round the letters, read from the letter outlines of the drawing ---------------------------------------
t = lambda s, *b, **k: P.text(s, list(b), "G4", color=k.pop("color", WHITE), **k)
for s, *b in (
    ("CHANNEL", 12.53, 6.99, 24.73, 8.90),
    ("MIXER", 12.53, 12.46, 20.46, 14.38),
    ("USER 1", 12.53, 18.22, 20.98, 20.13),
    ("USER 2", 12.53, 23.72, 21.35, 25.63),
    ("VOLUME", 36.24, 6.99, 46.96, 8.90),
    ("VOLUME", 36.24, 12.47, 46.96, 14.38),
    ("PAN", 74.01, 6.93, 79.19, 8.92),
    ("PAN", 74.01, 12.38, 79.19, 14.37),
    ("FILTER", 107.35, 6.92, 115.86, 8.92),
    ("LOW EQ", 106.89, 12.41, 116.32, 14.21),
    ("RESONANCE", 138.69, 6.96, 154.51, 8.88),
    ("HIGH EQ", 141.72, 12.41, 151.48, 14.21),
    ("PATTERN", 163.01, 25.72, 175.00, 27.68),
    ("BROWSER", 225.31, 34.02, 237.97, 35.90),
    ("SELECT", 248.85, 38.50, 258.32, 40.39),
    ("GRID", 284.05, 25.76, 290.75, 27.87),
    ("MUTE", 5.12, 88.23, 11.41, 89.96),
    ("STEP", 12.89, 139.96, 19.11, 141.84),
    ("NOTE", 35.97, 139.96, 42.63, 141.84),
    ("DRUM", 58.95, 139.94, 66.25, 141.82),
    ("PERFORM", 79.87, 139.96, 91.93, 141.84),
    ("ALT", 130.37, 157.86, 134.63, 159.63),
    ("PATTERN/", 222.66, 138.16, 235.11, 140.04),
    ("SONG", 225.18, 140.63, 232.42, 142.51),
):
    t(s, *b)
for s, box, letters in (
    ("SOLO", [4.61, 90.86, 11.83, 93.32], [5.21, 91.27, 11.22, 92.92]),
    ("ACCENT", [10.33, 157.31, 21.67, 160.19], [11.17, 157.86, 20.83, 159.63]),
    ("SNAP", [34.81, 157.31, 43.78, 160.19], [36.09, 157.86, 42.51, 159.63]),
    ("TAP", [58.91, 157.31, 66.29, 160.19], [60.39, 157.86, 64.81, 159.63]),
    ("OVERVIEW", [78.84, 157.31, 92.96, 160.19], [79.74, 157.86, 92.06, 159.63]),
    ("SHIFT", [103.53, 157.31, 114.87, 160.19], [105.91, 157.86, 112.49, 159.63]),
    ("METRONOME", [220.21, 157.31, 237.50, 160.19], [221.11, 157.86, 236.60, 159.63]),
    ("WAIT", [248.26, 157.31, 256.04, 160.19], [249.21, 157.86, 255.09, 159.63]),
    ("COUNTDOWN", [266.80, 157.31, 284.10, 160.19], [267.60, 157.86, 283.30, 159.63]),
    ("LOOP REC", [291.69, 157.31, 305.81, 160.19], [292.78, 157.86, 304.72, 159.63]),
):
    P.print(
        "printed_fill",
        box,
        "G4",
        color=WHITE,
        corner_r=0.37,
        note="white box; the word is left free in it, so it shows the black of the cover",
    )
    t(s, *letters, color="#17181a")
P.print(
    "printed_path",
    [6.02, 7.80, 9.15, 38.64],
    "G4",
    points=[
        [7.91, 7.92],
        [7.14, 7.92],
        [6.76, 8.0],
        [6.43, 8.21],
        [6.22, 8.54],
        [6.14, 8.92],
        [6.14, 37.52],
        [6.22, 37.9],
        [6.43, 38.23],
        [6.76, 38.44],
        [7.14, 38.52],
        [9.15, 38.52],
    ],
    line_mm=0.25,
    color=WHITE,
    note="bracket from the MODE key to its four lamps",
)
P.print(
    "printed_lines",
    [6.14, 13.37, 7.91, 24.83],
    "G4",
    points=[[6.14, 13.5, 7.91, 13.5], [6.14, 19.12, 7.91, 19.12], [6.14, 24.7, 7.91, 24.7]],
    line_mm=0.25,
    color=WHITE,
    note="three short arms of the bracket",
)
for icon, L in (
    ("triangle, up", [[168.78, 11.72], [167.66, 13.72], [169.91, 13.72]]),
    ("triangle, down", [[168.78, 42.28], [169.91, 40.28], [167.66, 40.28]]),
    ("triangle, left", [[265.05, 27.16], [267.91, 28.78], [267.91, 25.55]]),
    ("triangle, right", [[309.75, 27.16], [306.89, 25.55], [306.89, 28.78]]),
    ("play", [[253.93, 140.42], [250.37, 138.36], [250.37, 142.48]]),
    ("stop", [[273.69, 138.66], [277.21, 138.66], [277.21, 142.18], [273.69, 142.18]]),
    ("record", r2([298.75 + 2.01 * sin(a), 140.445 + 2.01 * cos(a)] for a in range(0, 360, 15))),
):
    P.print(
        "printed_icon",
        [min(p[0] for p in L), min(p[1] for p in L), max(p[0] for p in L), max(p[1] for p in L)],
        "G4",
        icon=icon,
        outline=L,
        color=WHITE,
    )
for b, note in (
    ([12.27, 10.25, 155.50, 11.25], "V groove between both rows of knob labels"),
    ([5.5, 50.75, 6.5, 86.75], "V groove left of mute keys 1 and 2"),
    ([5.5, 94.76, 6.5, 130.76], "V groove left of mute keys 3 and 4"),
    ([97.7, 50.55, 98.7, 130.96], "V groove after pad column 4"),
    ([166.5, 50.55, 167.5, 130.96], "V groove after pad column 8"),
    ([235.3, 50.55, 236.3, 130.96], "V groove after pad column 12"),
):
    P.print(
        "recess",
        b,
        "G4",
        corner_r=0.5,
        shape="V groove 1.0 mm wide with round ends, about 0.45 mm deep (est), same colour as the cover",
        note=note,
    )
P.brand([161.7, 144.2, 199.7, 154.8], "G4", "maker logo and lettering in front of the pads")
P.brand([270.6, 4.6, 306.0, 18.9], "G4", "model name with the partner's fruit sign")
P.brand([7.5, 12.3, 37.0, 20.8], "S_FRONT", "maker logo and lettering on the front wall, silver-white", face="front")
P.brand([262.2, 12.6, 308.0, 22.0], "S_FRONT", "partner name with its fruit sign on the front wall, silver-white", face="front")
P.brand([51.6, 15.9, 54.0, 19.3], "G5", "small lock sign, black on black", face="rear")

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json")
for k, f in (("HERO_L", "cam-hero-l"), ("HERO_R", "cam-hero-r"), ("TEST", "cam-test"), ("S_ANG", "cam-s-ang")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "Inside: no teardown, service manual or inside picture was found (looked at: the maker, shops, magazines and the second-hand listings named in images.json). Boards, ribs, posts, switches and wall thickness are not known.",
    "The kit has no spare part page for this unit, and no single spare part was found.",
    "Colours: the hex values were judged by eye on the pictures named with each piece; they are not yet read from patches.",
]
P.brief = dict(summary="", start_from="", new_shapes=[])
P.play = []
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
