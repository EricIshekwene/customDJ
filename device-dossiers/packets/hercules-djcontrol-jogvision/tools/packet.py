"""Hercules DJControl Jogvision (2015) packet.
Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

x from the left edge, y from the rear edge toward the player, heights in the text count from the DECK face; HD turns them into heights above
the desk. No drawing of this unit was open to us, so every size is measured on pictures: four maker renders of one 3D model whose cameras were solved
together (0.03 mm), checked on four photos of a retail unit (0.3 mm). Where the retail unit differs from the render, the retail unit wins.
"""

import os, sys, json, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "hercules-djcontrol-jogvision"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- sources -------------------------------------------------------------------------------------------------------------
P.source(
    "FLAT",
    "sera_hercules-djcontrol-jogvision-top-down-xl.jpg",
    title="Serato hardware page: maker render straight from above, 1800 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "ANGLE",
    "sera_hercules-dj-control-jogvision-top-down-angle-xl.jpg",
    title="Serato hardware page: maker render from the front left above, 1800 px, with the retail lettering",
)
P.source(
    "FRONT",
    "sera_hercules-dj-control-jogvision-front-xl.jpg",
    title="Serato hardware page: level maker render of the front, 1800 px",
)
P.source(
    "REAR",
    "sera_hercules-dj-control-jogvision-reverse-xl.jpg",
    title="Serato hardware page: level maker render of the rear, 1800 px",
)
P.source(
    "BLACK", "sera_hercules-dj-control-jogvision-hero-shot-xl.jpg", title="Serato hardware page: maker render from above on black"
)
P.source(
    "R_ANGLE", "bonedo_01_Hercules_DJControl_Jogvision_22.jpg", title="bonedo review, retail unit from the front left, 3417 px"
)
P.source(
    "R_FRONT",
    "bonedo_02_Hercules_DJControl_Jogvision_07-2048x1205.jpg",
    title="bonedo review, retail unit from the front and above",
)
P.source(
    "R_REAR",
    "bonedo_03_Hercules_DJControl_Jogvision_23-2048x1205.jpg",
    title="bonedo review, retail unit from behind and above: sockets and rear lettering",
)
P.source(
    "R_TOP",
    "bonedo_04_Hercules_DJControl_Jogvision_02-2048x1205.jpg",
    title="bonedo review, retail unit from above with the box contents",
)
P.source(
    "R_MIXER",
    "bonedo_05_Hercules_DJControl_Jogvision_13-2048x1205.jpg",
    title="bonedo review: mixer knobs, browser knob and sensor window close up",
)
P.source(
    "R_FADERS",
    "bonedo_06_Hercules_DJControl_Jogvision_11-2048x1205.jpg",
    title="bonedo review: faders, mixer keys, meters, beat lights, front jack close up",
)
P.source(
    "R_FX",
    "bonedo_07_Hercules_DJControl_Jogvision_16-2048x1205.jpg",
    title="bonedo review: FX row, tempo fader and dry/wet knob close up",
)
P.source(
    "R_DARK",
    "bonedo_12_Hercules_DJControl_Jogvision_26-2048x1205.jpg",
    title="bonedo review: lit unit in the dark, right deck close up",
)
P.source("R_DARK2", "bonedo_11_Hercules_DJControl_Jogvision_24-2048x1205.jpg", title="bonedo review: lit unit in the dark")
P.source(
    "R_CORNER",
    "bonedo_13_Hercules_DJControl_Jogvision_10-2048x1205.jpg",
    title="bonedo review: right front corner, pads off, right end, bottom seam",
)
P.source(
    "R_JOG",
    "bonedo_14_Hercules_DJControl_Jogvision_34-2048x1205.jpg",
    title="bonedo review: left jog with its lit display, tab and tempo cap",
)
P.source(
    "R_AIR",
    "bonedo_15_Hercules_DJControl_Jogvision_aircontrol-2048x1205.jpg",
    title="bonedo review: hand over the air control sensor",
)
P.source("USED_TOP", "IMG_1759.webp", title="Long & McQuade: used unit from above")
P.source("USED_REAR", "IMG_1760.webp", title="Long & McQuade: used unit from behind right")
P.source("VDJ", "virtualdj_Overview.png", title="VirtualDJ manual: top with numbers")
P.source("LITFRONT", "co_hercules-dj-control-jogvision-1-9838.webp", title="i Muso shop: front view with the lights on")
P.source(
    "REVIEW",
    url="https://www.bonedo.de/artikel/hercules-djcontrol-jogvision-test/",
    title="bonedo review: line faders 47 mm, crossfader 40 mm, pitch +-8 %, 16 white segments, blue outer ring",
    kind="page",
)
P.source(
    "LMQ",
    url="https://www.long-mcquade.com/65592/Pro-Audio-Recording/DJ/Hercules/DJControl-Jogvision.htm",
    title="Long & McQuade: 17.9 x 10 in / 45.5 x 25.4 cm, jogs 5.9 in / 15 cm, 5.5 lb / 2.5 kg",
    kind="page",
)
P.source(
    "IMUSO",
    url="https://www.imuso.co.uk/itm/hercules-dj-control-jogvision",
    title="i Muso: 45.5 x 25.4 cm, 2.5 kg, 15 cm jogs, 24 bit / 96 kHz, air control 20 cm",
    kind="page",
)
P.source(
    "MMAX", url="https://musicmax.eu/p29482en/", title="Musicmax shop page: jog 5.9 in, 16/24 bit at 44.1/48/96 kHz", kind="page"
)
P.source(
    "VDJPAGE",
    url="https://virtualdj.com/manuals/hardware/hercules/jogvision/controls.html",
    title="VirtualDJ manual: what every control does",
    kind="page",
)

# ---- short ways to write a measured number -------------------------------------------------------------------------------
top = lambda v, how=None, tol=0.15: photo(v, "FLAT", how, tol)  # straight-on render, true to its own height
up = lambda v, how="silhouette on the level front and rear renders", tol=0.25: photo(v, "FRONT+REAR", how, tol)
fr = lambda v, how=None, tol=0.3: photo(v, "FRONT", how, tol)
re_ = lambda v, how=None, tol=0.3: photo(v, "REAR", how, tol)
real = lambda v, src, how=None, tol=0.4: photo(v, src, how, tol)  # on the retail unit
both = lambda v, how="two solved renders", tol=0.15: photo(v, "FLAT+ANGLE", how, tol)
WHITE, BLUE, GREY, INK = "#dcdcdc", "#4f86de", "#c9c9c9", "#17171a"
BLACKTOP, WALL, RUBBER, LITBLUE = "#1f1f21", "#18181a", "#1b1b1d", "#5f7dff"

# ---- frame ---------------------------------------------------------------------------------------------------------------
W = tp(455.0, "LMQ", "also i Muso; the scale of all pictures", 0.5)
D = photo(
    255.7,
    "FLAT",
    "straight-on render with the width set to 455; the round jog plate is round on the retail photos at this depth",
    0.5,
)
FOOT = up(3.2, "case bottom to the lowest point of the feet", 0.4)
HD = photo(36.75, "FRONT+REAR", "desk to the deck face: 33.55 case height below the deck face + 3.2 feet", 0.4)
H = HD
hd, w_, d_ = float(HD), float(W), float(D)
Z = lambda z: round(hd + z, 2)  # height above the desk of something z above the deck face
MZ = 2.0  # the mixer face lies 2.0 above the decks
P.identity = dict(
    brand="Hercules",
    model="DJControl Jogvision",
    maker="Guillemot Corporation S.A.",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2015, "REVIEW", "review pictures of September 2015"),
    status="discontinued",
    naming='Show as "in the style of a 2-deck DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(3.0, "upright corners seen from above", 0.7),
    published=dict(width_mm=W, depth_mm=tp(254, "LMQ", "10 in; the pictures give 255.7"), weight_kg=tp(2.5, "LMQ")),
    measured=dict(
        deck_face_above_desk_mm=HD,
        mixer_face_above_desk_mm=photo(38.75, "FLAT+ANGLE", "2.0 above the decks; 2.2 on the retail photos", 0.4),
        overall_height_mm=up(hd + 21.5, "desk to the top of the browser knob", 0.5),
        case_bottom_below_deck_mm=up(33.55, "on three solved renders", 0.15),
        front_recess_depth_mm=top(12.55, "the wall under the mixer lies this far behind the deck fronts"),
    ),
    feet=dict(
        count=6,
        dia_mm=31.5,
        centres_mm=[[38, 27], [227.5, 27], [417, 27], [38, 229], [227.5, 216], [417, 229]],
        note="x from the silhouettes on the level renders; y is a guess, no picture shows the underside",
    ),
    engine=dict(
        body_color=WALL,
        face_color=WALL,
        top_color=BLACKTOP,
        legend_color=WHITE,
        legend_dim_color=GREY,
        top_roughness=0.38,
        top_metalness=0.35,
    ),
    modules=[
        dict(id="deck_left", x=[0, 168.2], finish="brushed"),
        dict(id="mixer", x=[169.6, 285.4], finish="brushed, 2 mm higher"),
        dict(id="deck_right", x=[286.8, 455], finish="brushed"),
    ],
    seams=[dict(x=168.9, y0=0, y1=243.1), dict(x=286.1, y0=0, y1=243.1)],
)
P.materials = [
    dict(
        part="top face",
        material="plastic with a brushed metal look (est)",
        finish="fine brush lines from left to right, black, satin; over the mixer shoulders the light runs in soft waves",
        color=BLACKTOP,
        src="R_FADERS",
    ),
    dict(part="walls", material="ABS (est)", finish="black, smooth satin with a fine grain", color=WALL, src="R_CORNER"),
    dict(part="jog plate", material="brushed aluminium", finish="turned circles, silver", color="#c4c4c2", src="R_DARK"),
    dict(part="jog rim", material="plastic", finish="satin black, chrome dots and rings", color="#18181a", src="R_CORNER"),
    dict(part="pads", material="milky silicone", finish="matt white when off", color="#eceff2", src="R_CORNER"),
]
P.specs = dict(
    power="mains adapter 7.5 V, 1 A (retail lettering), USB",
    audio="24 bit / 96 kHz (shops)",
    weight_kg=2.5,
    pitch="+-8 % by default (review)",
    air_control="infrared hand sensor, 20 cm range",
    software="Serato DJ Intro",
    in_the_box=["unit", "USB cable with a ferrite", "mains adapter with EU and UK plugs", "CD", "leaflet and quick guide"],
)
P.io = [
    dict(panel="rear", what="AUX in, 3.5 mm", count=1),
    dict(panel="rear", what="BOOTH out, RCA pair with level knob", count=1),
    dict(panel="rear", what="MASTER out, RCA pair", count=1),
    dict(panel="rear", what="MASTER out, 3.5 mm", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC in 7.5 V 1 A", count=1),
    dict(panel="rear", what="security lock slot under a rubber cover", count=1),
    dict(panel="front", what="headphones 6.35 mm", count=1),
    dict(panel="front", what="headphones 3.5 mm", count=1),
    dict(panel="front", what="microphone 6.35 mm with level knob", count=1),
]
P.check("depth against the published 25.4 cm (a rounded 10 in)", 255.7, 254, "LMQ", 1)
P.check("jog wheel: outside of the lower silver ring against the published 15 cm", 150.2, 150, "LMQ", 1)
P.check("line fader: length of the scale plus its end lines (46.1) against 47 mm in the review", 46.1, 47, "REVIEW", 3)
P.check("crossfader: slot 41.2 against 40 mm travel in the review; the scale is 38.1", 41.2, 40, "REVIEW", 4)

# ---- case pieces ---------------------------------------------------------------------------------------------------------
YF, XL, XR = 243.15, 122.6, 332.4  # recessed front wall under the mixer; where the slanted sides start at the deck fronts


def rim_of(o):  # outline of the unit from above, o mm inside the wall
    q = [
        [3, 0],
        [452, 0],
        [454.1, 0.9],
        [455, 3],
        [455, 252.7],
        [454.1, 254.8],
        [452, 255.7],
        [333.5, 255.7],
        [329.5, 254.4],
        [320.9, 245.6],
        [315.5, 243.15],
        [139.5, 243.15],
        [134.1, 245.6],
        [125.5, 254.4],
        [121.5, 255.7],
        [3, 255.7],
        [0.9, 254.8],
        [0, 252.7],
        [0, 3],
        [0.9, 0.9],
    ]
    if not o:
        return q
    out = []
    for x, y in q:
        x2 = x + (o if x < 50 else -o if x > 405 else 0)
        y2 = y + (o if y < 50 else -o)
        if 100 < x < 200:
            x2 = x - o * (0.4 if y > 245 else 0)
        if 250 < x < 350:
            x2 = x + o * (0.4 if y > 245 else 0)
        out.append([round(x2, 2), round(y2, 2)])
    return out


ctr = lambda q: [[round(x - w_ / 2, 2), round(y - d_ / 2, 2)] for x, y in q]
P.part(
    "case",
    "Case: walls and floor",
    "chassis",
    dict(w=W, d=D, h=up(31.55, "floor to the underside of the top cover", 0.4)),
    dims=dict(
        recess_wall_y=top(243.15, "front wall under the mixer"),
        recess_left_x=top(121.5, "the deck front ends here", 0.4),
        recess_left_x_in=top(139.5, "the slanted side meets the recessed wall", 0.4),
        recess_right_x_in=top(315.5, None, 0.4),
        recess_right_x=top(333.5, None, 0.4),
        corner_r=top(3.0, None, 0.7),
        wall_thickness=est(2.4, "usual wall of a moulded case", 0.7),
        bottom_seam_above_case_bottom=photo(
            2.75, "ANGLE+FRONT+REAR", "dark line round all walls: above it the wall, below it the edge of the bottom shell", 0.25
        ),
        bottom_seam_h=photo(0.4, "ANGLE", "dark line", 0.15),
    ),
    profile=dict(
        kind="solids",
        base="underside of the case, 3.2 above the desk",
        c="photo",
        src="FLAT+FRONT+REAR+ANGLE",
        tol=0.4,
        solids=[
            dict(xy=ctr(rim_of(0)), holes=[ctr(rim_of(2.4))], h=2.55),
            dict(xy=ctr(rim_of(0.4)), holes=[ctr(rim_of(2.4))], h=0.4, at=[0, 0, 2.55], colour="#050506"),
            dict(xy=ctr(rim_of(0)), holes=[ctr(rim_of(2.4))], h=28.6, at=[0, 0, 2.95]),
            dict(xy=ctr(rim_of(1.0)), h=2.2, at=[0, 0, 0.05]),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=WALL,
    finish="satin black with a fine grain",
    detail=[
        "Upright walls, corners rounded about 3 mm. Under the mixer the front steps back 12.5 mm; both sides of the step run slanted with soft bends.",
        "A thin dark line runs round all walls 2.75 mm above the lower edge: there the bottom shell meets the walls.",
        "Maker lettering on both ends, on both deck fronts and on the rear: leave these zones blank.",
    ],
    refs=[
        ("R_CORNER", "right end, front corner and bottom seam"),
        ("FLAT", "outline from above"),
        ("FRONT", "front with the step"),
        ("REAR", "rear"),
    ],
    build=[
        "Pull the outline (first entry of profile.solids) up, hollow it.",
        "Cut the thin line 2.75 mm above the lower edge.",
        "Round the long upper edge about 0.5 mm.",
    ],
    unknown=["the whole underside: screws, vents, label", "wall thickness", "how the shells are joined"],
)
P.part(
    "top_cover",
    "Top cover: brushed face of both decks",
    "plate",
    dict(
        w=W,
        d=top(243.15, "up to the recessed front wall; the two deck fronts go on with deck_front_left and _right"),
        h=est(2.0, "usual thickness of a moulded cover", 0.7),
    ),
    dims=dict(
        groove_x_left=top(168.9),
        groove_x_right=top(286.1),
        groove_w=top(1.4, "dark groove between deck and mixer", 0.2),
        groove_depth=est(2.0, "black to the bottom on the photos", 1),
    ),
    look=dict(type="plate"),
    material="plastic with a brushed metal look (est)",
    colour=BLACKTOP,
    finish="brushed from left to right, satin black",
    detail=[
        "One face with the two deck fronts: model top_cover, deck_front_left and deck_front_right as ONE plate with the outline of the case; the packet only parts them so that the openings can be cut.",
        "It reaches the outer edge of the case; its edge is rounded a little.",
        "Two grooves 1.4 mm wide part the decks from the raised mixer face.",
    ],
    refs=[("FLAT", "whole face"), ("R_FADERS", "brushed finish and groove close up"), ("R_FX", "brushed finish")],
    build=[
        "Plate with the outline of the case, 2 mm thick.",
        "Cut the openings of all deck keys, pads, lights, slots and jogs.",
        "Brushed normal map with long lines from left to right, roughness 0.35 to 0.45.",
        "Cut the two grooves.",
    ],
    unknown=["true thickness", "whether it is a metal sheet or a film on plastic"],
)
FL = [
    [0, 240.16],
    [0.23, 241.31],
    [0.88, 242.29],
    [1.85, 242.94],
    [3, 243.17],
    [139.5, 243.1],
    [134.1, 245.6],
    [125.5, 254.4],
    [121.5, 255.7],
    [3, 255.7],
    [0.9, 254.8],
    [0, 252.7],
]
for s, q in (("left", FL), ("right", [[w_ - x, y] for x, y in FL[::-1]])):
    P.part(
        f"deck_front_{s}",
        f"Front end of the {s} deck face",
        "plate",
        dict(w=top(139.5, None, 0.4), d=top(12.55), h=est(2.0, "as the cover", 0.7)),
        profile=dict(
            kind="solids",
            base="underside of the cover",
            c="photo",
            src="FLAT",
            tol=0.3,
            solids=[dict(xy=[[round(x - (69.75 if s == "left" else w_ - 69.75), 2), round(y - 249.4, 2)] for x, y in q], h=2.0)],
        ),
        look=dict(type="plate"),
        material="as top_cover",
        colour=BLACKTOP,
        finish="brushed, satin black",
        detail=["Part of the one top face, see top_cover."],
        refs=[("FLAT", "outline"), ("R_ANGLE", "left one"), ("R_CORNER", "right one")],
        build=["Join it with top_cover, no seam."],
    )
MW, MX = 115.8, 227.5  # mixer face: from groove to groove
P.plane("mixer", (178.5, 0.0, Z(MZ)), 0, (98.0, 243.15), "FLAT+ANGLE", "the raised flat face of the mixer", tol=0.3)
KEYSM = dict(
    phones_l=(195.25, 129.35),
    load_a=(216.65, 129.35),
    load_b=(238.2, 129.35),
    phones_r=(259.75, 129.35),
    vinyl=(216.65, 173.25),
    mic=(238.2, 173.25),
    view=(216.65, 191.7),
    prepare=(238.2, 191.7),
)
KW, KD = 13.7, 10.9
LVL = [192.0, 199.97, 208.0, 247.0, 255.0, 263.0]
BEAT = [214.5, 223.17, 231.82, 240.5]
SEGY = [147.45, 156.36, 165.4, 174.4, 183.4, 192.3]
METX = [180.43, 274.57]
cutm = lambda x, y, w, d, r=0.4: dict(box=[w, d, 8], r=r, at=[round(x - MX, 2), round(y - YF / 2, 2), -3], cut=True)
SHOULDER = [
    [-57.9, 0],
    [57.9, 0],
    [55.5, 0.35],
    [53.0, 0.95],
    [50.5, 1.65],
    [49.0, 1.93],
    [47.5, 2.0],
    [-47.5, 2.0],
    [-49.0, 1.93],
    [-50.5, 1.65],
    [-53.0, 0.95],
    [-55.5, 0.35],
]
P.part(
    "mixer_face",
    "Raised mixer face with soft shoulders",
    "plate",
    dict(
        w=top(115.8, "groove to groove"),
        d=top(243.15),
        h=photo(2.0, "FLAT+ANGLE", "two solved renders; 2.18 on the four retail photos", 0.2),
    ),
    dims=dict(
        flat_w=top(97, "between the shoulders", 1.5),
        shoulder_w=photo(9.4, "FRONT+FLAT", "soft S-shaped slope on both sides", 1.0),
    ),
    profile=dict(
        kind="solids",
        base="deck face",
        c="photo",
        src="FLAT+ANGLE+FRONT",
        tol=0.3,
        solids=[dict(pts=SHOULDER, d=243.1)]
        + [cutm(x, y, KW + 0.6, KD + 0.5) for x, y in KEYSM.values()]
        + [
            cutm(192.88, 169.9, 2.75, 52.7),
            cutm(262.17, 169.9, 2.75, 52.7),
            cutm(227.6, 217.75, 41.2, 2.7),
            cutm(227.6, 17.82, 20.2, 9.1, 0.8),
        ]
        + [cutm(x, 17.7, 5.35, 3.35, 0.15) for x in LVL]
        + [cutm(x, y, 5.3, 3.3, 0.15) for x in BEAT for y in (150.6, 156.6)]
        + [cutm(x, y, 2.8, 8.0, 0.15) for x in METX for y in SEGY],
    ),
    look=dict(type="plate"),
    material="as top_cover",
    colour="#232325",
    finish="brushed from left to right; the shoulders catch a soft wavy band of light",
    detail=[
        "The mixer stands 2 mm higher than the decks. At both sides it swings down in a soft S over about 9 mm to the groove.",
        "Seen from the front and the rear the wall under it follows the same line.",
    ],
    refs=[
        ("ANGLE", "step and shoulders"),
        ("R_FADERS", "left shoulder close up"),
        ("R_FX", "shoulder at the rear edge"),
        ("FRONT", "line of the shoulders"),
    ],
    build=[
        "Pull the shoulder outline along the depth.",
        "Cut the openings.",
        "Same brushed finish as the decks, run over the shoulders.",
    ],
    unknown=["whether it is one piece with the decks"],
)
FRP = [
    [-87.15, 13.6],
    [87.15, 13.6],
    [87.15, -13.6],
    [54.5, -13.6],
    [47.5, -15.5],
    [-47.5, -15.5],
    [-54.5, -13.6],
    [-87.15, -13.6],
]
P.part(
    "front_panel",
    "Front socket panel",
    "panel",
    dict(
        w=fr(174.3, "x 140.35 to 314.6"),
        hgt=fr(29.1, "middle part; 27.2 at the ends"),
        h=est(0.04, "its face is level with the wall: only the dark line shows", 0.3),
    ),
    dims=dict(
        gap_w=fr(0.45, "dark line round it", 0.15),
        top_below_deck_ends=fr(2.8),
        top_below_deck_middle=fr(0.9),
        bottom_below_deck=fr(30.0),
    ),
    profile=dict(
        kind="solids",
        base="wall",
        c="photo",
        src="FRONT",
        tol=0.3,
        solids=[
            dict(xy=[[round(x * 1.003, 2), round(y * 1.02, 2)] for x, y in FRP], h=0.02, colour="#050506"),
            dict(xy=FRP, h=0.04),
        ],
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour=WALL,
    finish="satin black like the wall",
    detail=[
        "A panel of its own in the recessed front wall; its upper edge follows the raised mixer face. Only a thin dark line parts it from the wall."
    ],
    refs=[("FRONT", "panel with all sockets"), ("R_ANGLE", "the same on the retail unit")],
    build=["Flat panel with that outline, thin dark gap round it."],
    unknown=["how it is held"],
)
RRP = [
    [-225.0, 14.05],
    [225.0, 14.05],
    [225.0, -14.05],
    [54.5, -14.05],
    [47.5, -15.95],
    [-47.5, -15.95],
    [-54.5, -14.05],
    [-225.0, -14.05],
]
P.part(
    "rear_panel",
    "Rear socket panel",
    "panel",
    dict(
        w=re_(450.0, "x 2.4 to 452.6", 0.5),
        hgt=re_(30.0, "middle part; 28.1 at the ends"),
        h=est(0.04, "its face is level with the wall: only the dark line shows", 0.3),
    ),
    dims=dict(
        gap_w=re_(0.45, "dark line round it", 0.15),
        top_below_deck_ends=re_(2.8),
        top_below_deck_middle=re_(0.9),
        bottom_below_deck=re_(30.9),
    ),
    profile=dict(
        kind="solids",
        base="wall",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[
            dict(xy=[[round(x * 1.0015, 2), round(y * 1.02, 2)] for x, y in RRP], h=0.02, colour="#050506"),
            dict(xy=RRP, h=0.04),
        ],
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour=WALL,
    finish="satin black like the wall",
    detail=["Nearly as wide as the unit; its upper edge follows the raised mixer face."],
    refs=[("REAR", "whole rear"), ("R_REAR", "the same on the retail unit"), ("USED_REAR", "used unit")],
    build=["Flat panel with that outline, thin dark gap round it."],
    unknown=["how it is held"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=up(31.5, "silhouette of the corner feet", 1.0), h=FOOT),
    profile=dict(
        kind="revolve",
        base="the desk",
        c="photo",
        src="FRONT+REAR",
        tol=0.6,
        rz=[[0, 0], [13.6, 0], [14.6, 0.5], [15.75, 3.2], [0, 3.2]],
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#0d0d0e",
    finish="matt",
    detail=["Large low round foot, sides lean in toward the desk."],
    refs=[("FRONT", "corner feet and the middle foot under the front"), ("REAR", "corner feet and the middle foot from behind")],
    build=["Low cone 31.5 mm wide at the case, 29 mm below, edge rounded."],
    unknown=[
        "its shape seen from below",
        "its distance from the front and rear edge (between 15 and 40 mm)",
        "whether there are one or two middle feet",
    ],
)

# ---- knobs ---------------------------------------------------------------------------------------------------------------
EQ = [[7.85, 0.2], [7.85, 1.8], [7.6, 2.4], [6.1, 3.7], [5.8, 4.4], [5.1, 17.4], [4.9, 17.8], [4.5, 18.1]]
DW = [[7.85, 0.2], [7.85, 1.8], [7.6, 2.4], [5.9, 3.6], [5.5, 4.2], [5.0, 17.5], [4.8, 17.9], [4.5, 18.2]]
WK = [[7.2, 0.8], [7.2, 3.3], [6.6, 4.5], [6.3, 5.5], [5.75, 15.2], [5.2, 16.1]]
BR = [
    [13.3, 0.5],
    [13.2, 1.5],
    [13.0, 3.0],
    [13.0, 8.5],
    [12.85, 10.0],
    [12.3, 13.0],
    [11.7, 15.0],
    [11.05, 17.2],
    [10.95, 17.25],
    [10.55, 18.4],
    [10.2, 19.2],
    [9.7, 19.5],
]


def knob(id, name, rz, how, refs, pointer=True, wall=False, detail=(), src="REAR", **kw):
    size = dict(dia=photo(2 * rz[0][0], src, "skirt", 0.4), top_dia=photo(2 * rz[-1][0], src, "flat top", 0.4))
    size["protrude" if wall else "h"] = photo(rz[-1][1], src if not wall else "FLAT", how, 0.3 if not wall else 0.6)
    P.part(
        id,
        name,
        "knob",
        size,
        look=dict(
            type="knob",
            style="knob_pointer fluted" if pointer else "no_pointer fluted",
            cap_color="#242426",
            body_color="#161618",
            pointer_color="#f2f2f0",
            ribs=11,
        ),
        dims=dict(
            gap_under=photo(rz[0][1], src, "the skirt stands this far off the face", 0.3),
            flute_w=photo(0.5, src, "dark lines", 0.2),
            flute_foot=photo(5.5 if not wall else 6, src, "height where the flutes end above the skirt", 0.5),
            **(
                dict(
                    pointer_w=photo(1.6, src, "white bar", 0.2),
                    pointer_len=photo(5.4, "FLAT", "on the flat top, from near the middle to the edge", 0.4),
                    pointer_side_foot=photo(4.3, src, "the bar runs down the side to this height", 0.4),
                    pointer_rises_above_cap=est(0.15, "hardly raised", 0.15),
                )
                if pointer
                else {}
            ),
        ),
        profile=dict(kind="revolve", rz=rz, base="the face it stands on", c="photo", src=src, tol=0.3),
        material="plastic with a soft satin feel",
        colour="#1a1a1c",
        finish="satin black" + (", white pointer" if pointer else ""),
        detail=["Round body that narrows toward the top, with narrow straight flutes; a wide smooth skirt below."]
        + (
            ["The white bar starts near the middle of the top, runs over the edge and down the side to the skirt."]
            if pointer
            else ["No pointer: it turns without end."]
        )
        + list(detail),
        motion=dict(
            kind="rotate", axis="z", range_deg=top(300, "long marks at 150 degrees to both sides", 3) if pointer else None
        ),
        mount="push fit on a pot shaft (est)",
        refs=refs,
        build=["Revolve the outline.", "Cut 11 narrow flutes (est) from the top down to just above the skirt."]
        + (["Add the white bar, 1.6 mm wide, over the top and down the side."] if pointer else []),
        unknown=["shaft bore", "number of flutes: about 11 by eye"],
        **kw,
    )


knob(
    "knob_eq",
    "EQ knob with white pointer (TREBLE, MEDIUM, BASS)",
    EQ,
    "above the mixer face; the render shows a slightly bigger knob, 19.1 high with a skirt of 16.8",
    [
        ("R_ANGLE", "side outline"),
        ("R_FRONT", "side outline"),
        ("R_REAR", "side outline"),
        ("R_MIXER", "six of them close up"),
        ("FLAT", "from above"),
    ],
    src="R_ANGLE+R_FRONT+R_REAR",
)
knob(
    "knob_fx",
    "DRY / WET and loop size knob, no pointer",
    DW,
    "above the deck face; the render shows 19.1",
    [
        ("R_ANGLE", "side outline"),
        ("R_FRONT", "side outline"),
        ("R_REAR", "side outline"),
        ("R_FX", "close up"),
        ("FLAT", "from above"),
    ],
    pointer=False,
    src="R_ANGLE+R_FRONT+R_REAR",
)
knob(
    "knob_wall",
    "Level knob on the front and rear wall",
    WK,
    "seen from above beyond the edge of the case",
    [
        ("FLAT", "side outline from above: both front knobs and the booth knob"),
        ("R_ANGLE", "both front knobs"),
        ("R_REAR", "booth knob"),
        ("USED_REAR", "booth knob"),
    ],
    wall=True,
    src="FLAT",
    detail=["Same knob at the front (headphones, microphone) and at the rear (booth)."],
)
P.part(
    "browser_knob",
    "Browser knob with chrome cap (push encoder)",
    "encoder",
    dict(
        dia=up(26.3, "foot", 0.5), h=up(19.5, "top at 21.5 above the deck face", 0.3), top_dia=both(20.4, "flat chrome top", 0.4)
    ),
    dims=dict(
        chrome_from=up(17.2, "the chrome cap starts here", 0.2),
        chrome_dia_low=up(22.1, "at its lower edge", 0.3),
        gap_under=est(0.5, "thin dark line", 0.3),
    ),
    look=dict(type="encoder", style="large smooth no_pointer chrome", cap_color="#d9d8d4", body_color="#19191b"),
    profile=dict(
        kind="solids",
        base="mixer face",
        c="photo",
        src="FRONT+FLAT",
        tol=0.3,
        solids=[
            dict(rz=[[0, 0.5]] + BR[:8] + [[0, 17.2]], colour="#19191b"),
            dict(rz=[[0, 17.2]] + BR[8:] + [[0, 19.55]], colour="#d9d8d4", metal=True),
        ],
    ),
    material="soft black plastic, chromed cap",
    colour="#19191b",
    finish="black part matt and smooth; cap mirror chrome",
    detail=[
        "Barrel shape: straight in the lower half, then it curves in toward the top.",
        "A chromed cap closes the top; its rounded side is 2 mm high, its face flat like a mirror. On the used unit a raised maker ring can be seen on the cap: leave it blank.",
    ],
    motion=dict(kind="rotate and press", axis="z", range_deg=None),
    refs=[("R_MIXER", "close up"), ("FRONT", "side outline"), ("FLAT", "from above"), ("R_DARK", "chrome cap in the dark")],
    build=["Revolve both outlines.", "Chrome: roughness 0.05, metal."],
    unknown=["number of steps per turn"],
)

# ---- keys and pads -------------------------------------------------------------------------------------------------------
TACT = dict(kind="press", axis="z", travel_mm=est(0.6, "rubber key over a contact or small switch", 0.4))


def key(id, name, w, d, refs, light=True, wall=False, src="FLAT", bar=None, same_as=None, detail=(), h=None):
    b = bar or (10.6, 2.0, 3.5)
    size = dict(w=photo(w, src, "key body", 0.25), corner_r=photo(0.7, src, None, 0.3))
    size["d"] = photo(d, src, "key body", 0.25)
    if wall:
        size["hgt"] = photo(d, src, "the same as d: height of the key on the wall", 0.25)
    size["protrude" if wall else "h"] = h or both(2.0, "above the face it stands in; 1.9 and 2.15 on the retail photos", 0.2)
    iw, idp = w / 2 - 0.45, d / 2 - 0.45
    sol = [dict(inset=[[0, 0], [0, 1.25], [0.15, 1.65], [0.45, 2.0]], w=w, d=d, r=0.7)] + (
        [dict(box=[b[0], b[1], 0.06], r=0.9, at=[0, b[2], 1.98], colour="#6b7884")] if light else []
    )
    P.part(
        id,
        name,
        "button",
        size,
        dims=dict(
            opening_w=photo(w + 0.6, src, "dark line round the key", 0.3),
            opening_d=photo(d + 0.5, src, "dark line round the key", 0.3),
            opening_corner_r=est(0.8, "follows the key", 0.3),
            top_edge_r=real(0.45, "R_FADERS", "soft edge all round", 0.2),
            **(
                dict(
                    bar_w=photo(b[0], src, "light bar", 0.15),
                    bar_d=photo(b[1], src, "light bar", 0.15),
                    bar_below_middle=photo(b[2], src, "middle of the bar, toward the player", 0.15),
                    bar_end_r=est(0.9, "round ends", 0.2),
                )
                if light
                else {}
            ),
        ),
        look=dict(
            type="button", style="rubber unlit", cap_color=RUBBER, print_color="#f0f0f0", **({"light": LITBLUE} if light else {})
        ),
        light=dict(colour=LITBLUE, where="only the bar", off="#6b7884") if light else None,
        profile=dict(
            kind="solids", base="the face it stands in", c="photo", src=src + "+ANGLE" if not wall else src, tol=0.25, solids=sol
        ),
        material="rubber or soft-coated plastic (est)",
        colour=RUBBER,
        finish="matt black, soft edges, white printed letters",
        motion=TACT,
        refs=refs,
        detail=(
            [
                "A bar with round ends lies level with the top near the edge toward the player. Off it is dull blue-grey (#6b7884); lit it is blue with a touch of violet."
            ]
            if light
            else ["No light."]
        )
        + list(detail),
        build=["Low rounded box with a soft top edge."]
        + (["Let the light bar in level with the top."] if light else [])
        + ["Print the word on top."],
        unknown=["how far the key moves"],
        same_as=same_as,
    )


KREF = [("FLAT", "from above"), ("R_FADERS", "close up"), ("R_FX", "close up"), ("ANGLE", "sides")]
key("key", "Small key with light bar", KW, KD, KREF)
key(
    "key_plain",
    "Small key without light (MODE, LOAD A, LOAD B)",
    KW,
    KD,
    [("FLAT", "from above"), ("R_MIXER", "LOAD keys close up"), ("R_CORNER", "MODE close up")],
    light=False,
    same_as="key",
    detail=["Same body as the small key, without the bar."],
)
key(
    "key_big",
    "CUE and PLAY key",
    20.6,
    16.2,
    [("FLAT", "from above"), ("R_CORNER", "both close up"), ("R_DARK", "lit")],
    bar=(17.5, 1.75, 6.05),
)
key(
    "key_wall",
    "Front key (CUE, MIX)",
    13.4,
    9.9,
    [("FRONT", "straight on"), ("R_ANGLE", "retail lettering"), ("R_FADERS", "MIX close up")],
    wall=True,
    src="FRONT",
    bar=(10.9, 1.8, 3.5),
    h=real(1.9, "R_ANGLE", "how far its face stands out of the wall", 0.4),
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=top(23.6, "foot"),
        d=top(23.4, "foot"),
        h=photo(1.3, "FRONT+ANGLE", "front edge on the level render 1.2; between 0.9 and 1.6 on the angled one", 0.4),
        corner_r=top(0.9, None, 0.3),
    ),
    dims=dict(
        opening_w=top(23.9, None, 0.3),
        opening_d=top(23.7, None, 0.3),
        opening_corner_r=top(1.0, None, 0.3),
        top_inset=photo(0.45, "ANGLE", "the top is this much smaller on every side", 0.3),
    ),
    profile=dict(
        kind="inset", inset=[[0, 0], [0.1, 0.8], [0.45, 1.3]], base="deck face", c="photo", src="FLAT+ANGLE+FRONT", tol=0.4
    ),
    look=dict(type="performance_pad", style="pad_rgb", cap_color="#eceff2", photo_color="#eceff2"),
    light=dict(
        colour="#ffffff",
        where="the whole pad, any colour (RGB)",
        modes=dict(cues_1_4="yellow", samples="red", cues_5_8="blue", sample_bank="green"),
    ),
    material="milky silicone",
    colour="#eceff2",
    finish="matt, off it is milky white",
    motion=TACT,
    detail=[
        "No printing on the pad; its number stands beside it in a printed frame that the pad partly covers.",
        "Render: lit from below, brighter in the middle.",
    ],
    refs=[
        ("R_CORNER", "four pads, off"),
        ("FLAT", "from above, lit"),
        ("ANGLE", "four colours, sides"),
        ("R_DARK", "lit warm white"),
    ],
    build=["Flat rounded square with a small bevel.", "Emission brightest in the middle."],
    unknown=["depth below the face"],
)

# ---- jog wheel -----------------------------------------------------------------------------------------------------------
JX, JY, JR = 92.34, 114.15, 362.74
PLATE = real(
    17.5, "FRONT+REAR+R_ANGLE+R_FRONT+R_REAR+R_TOP", "four retail photos solved together give 17.55, the renders 17.5", 0.2
)
ring = lambda r0, r1, z0, z1: [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]
MOVE = dict(kind="rotate", axis="z", range_deg=None)
P.part(
    "jog_collar",
    "Collar round the jog wheel",
    "ring",
    dict(dia=photo(157.6, "FRONT+REAR", "silhouette, 78.8 radius", 0.4), h=up(2.3, "above the deck face", 0.2)),
    dims=dict(inner_dia=both(151.2, "black gap to the wheel", 0.5)),
    profile=dict(
        kind="revolve",
        rz=[
            [75.6, -2.0],
            [79.0, -2.0],
            [79.0, 1.2],
            [78.6, 1.8],
            [78.2, 2.1],
            [77.6, 2.3],
            [76.2, 2.3],
            [75.6, 1.9],
            [75.6, -2.0],
        ],
        base="deck face",
        c="photo",
        src="FRONT+REAR",
        tol=0.25,
    ),
    look=dict(type="ring", color="#121214"),
    material="plastic",
    colour="#121214",
    finish="smooth satin black",
    detail=[
        "A low black ring that stands on the deck round the wheel, outer edge rounded.",
        "At its outer rear side the clear tab cuts through it.",
    ],
    refs=[("R_CORNER", "collar in front of the right jog"), ("FRONT", "outline"), ("R_MIXER", "close up beside the mixer")],
    build=["Revolve the outline.", "Open it where the tab lies."],
    unknown=["whether it is part of the top cover"],
)
DOTS = [
    dict(r=72.88, count=60, dia=2.0, top_dia=1.0, z=5.60, lean_deg=57, rise=0.75, first_deg=3),
    dict(r=70.99, count=60, dia=3.1, top_dia=2.0, z=8.52, lean_deg=57, rise=0.85, first_deg=0),
    dict(r=69.09, count=60, dia=2.0, top_dia=1.0, z=11.43, lean_deg=57, rise=0.75, first_deg=3),
    dict(r=67.19, count=60, dia=2.0, top_dia=1.0, z=14.35, lean_deg=57, rise=0.75, first_deg=0),
]
P.part(
    "jog_rim",
    "Jog wheel: black cone with four rows of dots",
    "jog",
    dict(
        dia=photo(150.2, "FRONT+REAR+FLAT", "outside of the lower silver ring, the widest place", 0.3),
        top_dia=photo(131.6, "FRONT+REAR", "outside of the upper silver ring", 0.2),
        h=PLATE,
        hub_dia=both(68.1, "edge of the hole in the plate", 0.3),
    ),
    look=dict(
        type="jog_wheel",
        style="metal display_centre dots",
        top_finish="metal",
        top_color="#c4c4c2",
        rim_color="#18181a",
        hub_color="#0c0c0e",
        dot_color="#cfcfd2",
    ),
    dims=dict(
        opening_dia=both(151.2, "hole in the deck", 0.5),
        rows=both(4, "counted", 0),
        dots_per_row=both(60, "counted", 0),
        dot_dia_small=both(2.0, None, 0.3),
        dot_dia_large=both(3.1, "second row from below", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="deck face; it goes on down into the well",
        c="photo",
        src="FRONT+REAR+FLAT+ANGLE",
        tol=0.3,
        solids=[dict(rz=ring(60, 73.6, -2, 3.7)), dict(rz=[[60, 3.6], [73.5, 3.6], [66.0, 15.3], [60, 15.3], [60, 3.6]])],
        dots=DOTS,
    ),
    material="plastic; dots chromed",
    colour="#18181a",
    finish="black part satin, dots bright chrome",
    motion=MOVE,
    detail=[
        "A steep black cone between two bright rings. Four rows of 60 raised round dots; the second row from below has larger dots. Rows 1 and 3 stand half a step beside rows 2 and 4.",
        "Every dot is a small polished button; its place is known to 0.1 mm (profile.dots: radius, height, first angle).",
        "The light under the clear tab makes the dots beside it flash like the strobe of a turntable.",
    ],
    refs=[("R_CORNER", "dots and rings close up"), ("R_MIXER", "dots close up"), ("FRONT", "outline"), ("FLAT", "from above")],
    build=["Revolve the cone.", "Set the four rows of dots.", "Add the two rings, the plate and the display pieces."],
    unknown=["how far it goes down into its well"],
)
P.part(
    "jog_ring_low",
    "Jog wheel: lower silver ring",
    "ring",
    dict(dia=photo(150.2, "FRONT+REAR", None, 0.3), h=up(3.4, "from the gap to the cone", 0.5)),
    profile=dict(
        kind="revolve",
        rz=[[73.0, 0.4], [75.1, 0.4], [75.1, 2.5], [74.75, 3.0], [74.3, 3.5], [73.6, 3.8], [73.0, 3.8], [73.0, 0.4]],
        base="deck face",
        c="photo",
        src="FRONT+REAR",
        tol=0.25,
    ),
    look=dict(type="ring", color="#d8d8da"),
    material="chromed plastic (est)",
    colour="#d8d8da",
    finish="bright chrome",
    motion=MOVE,
    refs=[("R_CORNER", "bright ring at the foot"), ("FRONT", "outline"), ("FLAT", "from above")],
    detail=["Rounded bright ring at the foot of the cone."],
    build=["Revolve the outline, chrome."],
    unknown=["its lower edge"],
)
P.part(
    "jog_ring_top",
    "Jog wheel: upper silver ring",
    "ring",
    dict(dia=photo(131.6, "FRONT+REAR", None, 0.2), h=up(2.2, None, 0.3)),
    profile=dict(
        kind="revolve",
        rz=[
            [63.7, 0],
            [65.8, 0],
            [65.8, 0.8],
            [65.6, 1.2],
            [65.3, 1.65],
            [65.05, 2.2],
            [64.0, 2.2],
            [63.8, 2.1],
            [63.7, 1.8],
            [63.7, 0],
        ],
        base="its lower edge, 15.3 above the deck face",
        c="photo",
        src="FRONT+REAR+R_ANGLE",
        tol=0.4,
    ),
    look=dict(type="ring", color="#d8d8da"),
    material="chromed plastic (est)",
    colour="#d8d8da",
    finish="bright chrome",
    motion=MOVE,
    refs=[("R_CORNER", "bright ring round the plate"), ("REAR", "outline"), ("FLAT", "from above")],
    detail=["Bright ring with a slanted outer edge; the plate lies inside it, level with it."],
    build=["Revolve the outline, chrome."],
    unknown=["whether there is a step between ring and plate; none is seen above 0.2 mm"],
)
P.part(
    "jog_plate",
    "Jog wheel: brushed metal plate (touch surface)",
    "jog",
    dict(dia=real(127.5, "R_ANGLE+R_FRONT+R_REAR+R_TOP", "edge; 128.2 on the render", 0.3), h=est(1.0, "thin sheet", 0.5)),
    dims=dict(hole_dia=both(68.1, "round opening over the display", 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[34.05, 0], [63.7, 0], [63.7, 1.0], [34.3, 1.0], [34.05, 0.75], [34.05, 0]],
        base="its underside, 16.5 above the deck face",
        c="photo",
        src="R_ANGLE+R_FRONT+R_REAR+R_TOP",
        tol=0.5,
    ),
    look=dict(type="jog_plate", top_color="#c4c4c2"),
    material="aluminium",
    colour="#c4c4c2",
    finish="fine turned circles; two bright and two dark fans of light turn round the middle",
    motion=MOVE,
    refs=[("R_DARK", "grain close up"), ("R_FX", "plate from above"), ("FLAT", "from above")],
    detail=["Flat ring from radius 34 to 63.9; touch it to scratch."],
    build=["Flat ring.", "Circular brushed normal map, strong anisotropy, roughness 0.3."],
    unknown=["thickness"],
)
P.part(
    "display_well",
    "Jog display: black bevel ring round the window",
    "bezel",
    dict(dia=both(68.1, None, 0.3), h=est(2.4, "from below the glass to the plate", 0.7)),
    dims=dict(inner_dia=both(59.0, "edge of the glass", 0.6)),
    profile=dict(
        kind="revolve",
        rz=[[29.5, 0], [34.05, 0], [34.05, 2.4], [33.4, 2.4], [32.6, 2.1], [29.5, 1.1], [29.5, 0]],
        base="its underside, 15.0 above the deck face",
        c="est",
        src="FLAT+R_MIXER",
        tol=0.7,
    ),
    look=dict(type="ring", color="#0c0c0e"),
    material="plastic",
    colour="#0c0c0e",
    finish="satin black",
    refs=[
        ("R_MIXER", "black ring round the display close up"),
        ("R_FX", "the same from above"),
        ("FLAT", "from above: a faint step at radius 32.7"),
    ],
    detail=["A black ring that slopes down from the plate to the glass. A narrow step 1.4 mm wide runs along its outer edge."],
    build=["Revolve the outline."],
    unknown=["whether it turns with the plate"],
)
P.part(
    "display_glass",
    "Jog display: clear window",
    "display",
    dict(dia=both(59.0, None, 0.6), h=est(0.6, "thin clear sheet", 0.4)),
    look=dict(type="display", style="glass", color="#101114"),
    dims=dict(glass_above_print=est(0.25, "the lights seem to lie just behind the glass", 0.3)),
    profile=dict(
        kind="solids",
        base="its underside",
        c="est",
        src="R_JOG",
        tol=0.5,
        solids=[dict(cyl=[59.0, 0.6], colour="#20242c", alpha=0.12)],
    ),
    material="clear plastic",
    colour="#20242c",
    finish="high gloss, mirrors the room",
    refs=[("R_JOG", "glass with the lights behind it"), ("R_DARK", "mirror images at its edge")],
    detail=["Smoked clear window; the lights mirror once more in the wall of the well."],
    build=["Thin clear disc, gloss, slight smoke tint."],
    unknown=["thickness"],
)
P.part(
    "display_face",
    "Jog display: black printed face under the glass",
    "display",
    dict(dia=both(59.0, None, 0.6), h=est(0.4, "printed film", 0.3)),
    look=dict(type="display", style="printed", color="#0e0f12"),
    profile=dict(
        kind="solids",
        base="its underside",
        c="photo",
        src="FLAT+R_ANGLE",
        tol=0.3,
        solids=[dict(cyl=[59.0, 0.4], colour="#0e0f12")]
        + [
            dict(
                xy=[[-0.17, -28.6], [0.17, -28.6], [0.17, -25.5], [-0.17, -25.5]],
                h=0.03,
                at=[0, 0, 0.4],
                turn=22.5 * i,
                colour="#e6e6e6",
            )
            for i in range(16)
        ]
        + [dict(rz=ring(28.6, 29.0, 0.4, 0.43), colour="#e6e6e6")]
        + [
            dict(
                xy=[[0, -20.05], [0.62, -18.8], [-0.62, -18.8]] if k in (0, 2) else [[0, -20.05], [0.62, -18.8], [-0.62, -18.8]],
                h=0.03,
                at=[0, 0, 0.4],
                turn=90 * k,
                colour="#e6e6e6",
            )
            for k in range(4)
        ],
    ),
    dims=dict(
        print_above_deck=real(
            15.6,
            "R_ANGLE+R_FRONT+R_REAR+R_TOP",
            "where the lights seem to lie on four retail photos; the render has them at 17.1",
            0.4,
        ),
        tick_r0=both(25.5, None, 0.15),
        tick_r1=both(28.6, None, 0.15),
        tick_w=both(0.35, None, 0.1),
        circle_r=both(28.8, "thin white circle round everything", 0.15),
        circle_w=both(0.4, None, 0.1),
        triangle_tip_r=both(20.05, "four small triangles that point outward", 0.2),
    ),
    material="printed film (est)",
    colour="#0e0f12",
    finish="matt black behind the glass, white printing",
    refs=[("FLAT", "straight from above, 0.1 mm"), ("R_JOG", "retail unit, lit"), ("R_DARK", "retail unit, lit")],
    detail=[
        "Printed in white: a thin circle, 16 straight ticks that part the outer lights in groups of two, and four small triangles with 1, 1/4, 1/2 and 3/4 (rear, right, front, left).",
        "In the middle a round maker emblem, radius 8.6: leave it blank.",
        "It stands still while the wheel turns (est).",
    ],
    build=["Black disc 1.9 mm below the plate.", "Print ticks, circle, triangles and figures.", "Leave the middle blank."],
    unknown=["whether the display is one lit film or single LEDs behind windows"],
)
arcs = lambda r0, r1, a0, a1, n: [
    [
        round(r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        round(-r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
    ]
    for i in range(n + 1)
] + [
    [
        round(r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n)), 3),
        round(-r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n)), 3),
    ]
    for i in range(n + 1)
]
P.part(
    "display_ring_outer",
    "Jog display: outer light ring, 32 blue segments",
    "led",
    dict(dia=both(56.1, "outer edge", 0.15), h=est(0.1, "lights behind the film", 0.1)),
    look=dict(type="led", style="ring", light="#3a62ff"),
    dims=dict(
        count=both(32, "counted: two between every two ticks", 0),
        r0=both(25.95),
        r1=both(28.05),
        segment_deg=both(7.0, "width of one segment", 0.3),
        first_deg=both(5.6, "middle of the first; then 11.25 on average: 5.6 and 16.9 in every group of 22.5", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="the printed face",
        c="photo",
        src="FLAT",
        tol=0.15,
        solids=[
            dict(
                xy=[[-1.65, -28.05], [1.65, -28.05], [1.65, -25.95], [-1.65, -25.95]],
                h=0.06,
                turn=22.5 * i + o,
                colour="#3a62ff",
                glow=1.6,
            )
            for i in range(16)
            for o in (5.6, 16.9)
        ],
    ),
    light=dict(colour="#3a62ff", off="#5a5f66", where="each segment on its own; shows the turning platter (33 or 45 turns)"),
    material="LED behind the film",
    colour="#3a62ff",
    finish="bright, white-blue core on the retail unit",
    refs=[("R_JOG", "lit blue on the retail unit"), ("R_DARK", "lit blue"), ("FLAT", "straight from above; two of them off")],
    detail=[
        "32 nearly square blocks, 3.3 wide and 2.1 deep. A few dark ones run round like the mark on a record.",
        "Cyan on the renders, blue on the retail unit: use blue.",
    ],
    build=["32 flat blocks with emission, two of them off."],
)
P.part(
    "display_ring_inner",
    "Jog display: inner light ring, 16 white arcs",
    "led",
    dict(dia=both(45.5, "outer edge", 0.15), h=est(0.1, "lights behind the film", 0.1)),
    look=dict(type="led", style="ring", light="#fff6e0"),
    dims=dict(
        count=both(16, "counted", 0),
        r0=both(21.4),
        r1=both(22.75),
        arc_from_deg=both(2.0, "first arc; then every 22.5", 0.3),
        arc_to_deg=both(19.6, None, 0.3),
    ),
    profile=dict(
        kind="solids",
        base="the printed face",
        c="photo",
        src="FLAT",
        tol=0.15,
        solids=[
            dict(
                xy=arcs(21.4, 22.75, 2.0, 19.6, 6),
                h=0.06,
                turn=22.5 * i,
                colour="#fff6e0" if i < 8 else "#6a6c70",
                glow=1.4 if i < 8 else 0.0,
            )
            for i in range(16)
        ],
    ),
    light=dict(colour="#fff6e0", off="#6a6c70", where="each arc on its own; fills up clockwise with the place in the track"),
    material="LED behind the film",
    colour="#fff6e0",
    finish="warm white; grey when off",
    refs=[("R_JOG", "warm white on the retail unit"), ("R_DARK", "half of them lit"), ("FLAT", "straight from above")],
    detail=["16 thin arcs of 17.6 degrees with gaps of 4.9 degrees; the gaps stand at 1, 1/4, 1/2 and 3/4."],
    build=["16 flat arcs, half of them lit."],
)
TAB = [
    [round(-1.6 + 6.0 * math.cos(math.radians(a)), 2), round(6.0 * math.sin(math.radians(a)), 2)] for a in range(90, 271, 12)
] + [[4.6, -5.9], [4.6, 5.9]]
P.part(
    "strobe_tab",
    "Clear light tab beside the jog",
    "lens",
    dict(
        w=top(12.2, "from its round end to the wheel", 0.4),
        d=top(12.0, None, 0.3),
        h=photo(2.4, "REAR+R_JOG", "rises to the height of the collar beside the wheel", 0.5),
    ),
    dims=dict(end_r=top(6.0, "half round end", 0.3), low_h=re_(0.9, "thickness of the round end above the deck", 0.4)),
    look=dict(type="lens", style="clear", color="#c9ccd0"),
    profile=dict(
        kind="solids",
        base="deck face",
        c="photo",
        src="FLAT+REAR",
        tol=0.5,
        solids=[
            dict(xy=TAB, h=0.9, colour="#c9ccd0", alpha=0.75),
            dict(box=[3.6, 11.8, 2.5], r=0.3, at=[2.8, 0, 0], colour="#d4d7da", alpha=0.75),
        ],
    ),
    light=None,
    material="clear frosted plastic",
    colour="#c9ccd0",
    finish="frosted, glossy at the edge",
    refs=[
        ("R_JOG", "left tab close up"),
        ("R_DARK", "right tab"),
        ("R_CORNER", "right tab with its upright part"),
        ("FLAT", "from above"),
    ],
    detail=[
        "A half-round clear tongue lies on the deck at the outer rear side of the wheel. Next to the wheel it bends up to the height of the collar and fills a gap in it.",
        "It guides light from below onto the dots (the strobe of a turntable).",
    ],
    build=["Half-round flat tongue.", "Upright block against the wheel.", "Frosted glass look."],
    unknown=["colour of its light: it is off on every photo"],
)


# ---- faders --------------------------------------------------------------------------------------------------------------
def capshape(w, wt, h0, h1, half):
    a, b = w / 2, wt / 2
    return dict(
        kind="two outlines",
        wide=[[-a, h0], [a, h0], [b + 0.1, h1 - 0.9], [b - 0.6, h1], [-b + 0.6, h1], [-b - 0.1, h1 - 0.9]],
        narrow=half + [[-x, z] for x, z in half[::-1]],
        c="photo",
        src="FRONT+REAR",
        tol=0.3,
    )


HALF = [[4.1, 1.1], [4.05, 3.3], [3.7, 5.0], [3.25, 7.0], [2.8, 9.0], [2.5, 11.0], [2.3, 12.9], [2.0, 13.6]]
P.part(
    "fader_cap",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=up(18.9, "at its foot", 0.3),
            d=fr(8.2, "at its foot", 0.3),
            h=up(13.6, "top at 15.6 above the deck face", 0.25),
            color="#19191b",
            finish="satin",
            line=True,
            line_color="#f4f4f2",
        )
    ),
    dims=dict(
        gap_under=up(1.1, None, 0.3),
        top_w=up(17.0, None, 0.3),
        top_d=fr(4.6, None, 0.3),
        line_w=fr(17.0, "over the top and down both ends"),
        line_d=fr(1.15, "white line", 0.15),
        line_h=est(0.05, "level with the cap", 0.05),
        stem_w=fr(1.3, "dark lever under the cap", 0.4),
    ),
    look=dict(type="channel_fader", cap_shape="fin"),
    profile=capshape(18.9, 17.0, 1.1, 13.6, HALF),
    material="plastic",
    colour="#19191b",
    finish="satin black, one white line over the top and down both ends",
    motion=dict(kind="slide", travel_mm=top(45.0, "between the end lines of the scale")),
    detail=[
        "Upright fin: wide at the foot, narrow at the top, both flat sides curve in a little, edges rounded about 1 mm.",
        "The crossfader has the same cap turned by 90 degrees. A small maker emblem is moulded on its side: leave it out.",
    ],
    refs=[("R_FADERS", "three caps close up"), ("FRONT", "front and side outline"), ("FLAT", "from above")],
    build=["Body both outlines share.", "Round the edges.", "White line 1.15 mm wide over the top and down both ends."],
    unknown=["stem under the cap"],
)
HALFT = [[4.4, 0.9], [4.35, 3.3], [4.0, 5.0], [3.5, 7.0], [3.05, 9.0], [2.7, 11.0], [2.45, 12.9], [2.1, 13.7]]
P.part(
    "tempo_cap",
    "Tempo fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=re_(20.0, "at its foot", 0.4),
            d=top(8.8, "at its foot", 0.6),
            h=re_(13.7, None, 0.3),
            color="#19191b",
            finish="satin",
            line=True,
            line_color="#f4f4f2",
        )
    ),
    dims=dict(
        gap_under=re_(0.9, None, 0.3),
        top_w=re_(17.3, None, 0.3),
        top_d=top(4.9, None, 0.5),
        line_w=top(17.3),
        line_d=top(1.15, "white line", 0.2),
        line_h=est(0.05, "level with the cap", 0.05),
    ),
    look=dict(type="pitch_fader", cap_shape="fin"),
    profile=capshape(20.0, 17.3, 0.9, 13.7, HALFT),
    material="plastic",
    colour="#19191b",
    finish="satin black, one white line over the top and down both ends",
    motion=dict(kind="slide", axis="y", travel_mm=top(45.0, "between the end lines of the scale")),
    detail=["Same shape as the channel fader cap, about 1 mm wider at the foot."],
    refs=[("REAR", "outline from behind"), ("R_FX", "close up"), ("R_JOG", "close up"), ("FLAT", "from above")],
    build=["As the channel fader cap."],
    unknown=["whether it is the very same part as the channel cap"],
)


# ---- lights and window ---------------------------------------------------------------------------------------------------
def lamp(id, name, w, d, colour, off, refs, detail=(), sol=None, dims=None, r=0.15, where="the whole field", **kw):
    P.part(
        id,
        name,
        "led",
        dict(w=top(w), d=top(d), h=est(0.3, "thin lens", 0.2)),
        dims=dims or dict(opening_w=top(w + 0.05), opening_d=top(d + 0.05)),
        look=dict(type="led", style="bar", light=colour),
        profile=dict(
            kind="solids",
            base="just under the face",
            c="photo",
            src="FLAT",
            tol=0.15,
            solids=sol or [dict(box=[w, d, 0.3], r=r, colour=colour, glow=1.0)],
        ),
        light=dict(colour=colour, off=off, where=where),
        material="milky plastic",
        colour=colour,
        finish=f"smooth and level with the face; {off} when off",
        refs=refs,
        detail=list(detail),
        build=["Flat lens level with the face, emission when lit."],
        **kw,
    )


lamp(
    "level_led",
    "Air control level light (blue)",
    5.3,
    3.3,
    "#2f8cff",
    "#aeb0b8",
    [("FLAT", "three on each side of the sensor, lit"), ("R_MIXER", "off, close up"), ("ANGLE", "lit")],
    ["Three on each side of the sensor window between MIN and MAX."],
)
lamp(
    "beat_led_red",
    "Beat light, rear row (red)",
    5.25,
    3.3,
    "#ff5a50",
    "#b0b2b8",
    [("FLAT", "four in a row, lit"), ("R_FADERS", "off, close up"), ("R_DARK", "one lit")],
    ["Off they are light grey."],
)
lamp(
    "beat_led_blue",
    "Beat light, front row (blue)",
    5.25,
    3.3,
    "#3f86ff",
    "#b0b2b8",
    [("FLAT", "four in a row, lit"), ("R_FADERS", "off, close up"), ("R_DARK", "one lit")],
    ["Same lens as the rear row."],
    same_as="beat_led_red",
)
SEG = lambda c: [dict(box=[2.8, 8.0, 0.2], colour="#060607"), dict(box=[1.2, 7.6, 0.28], r=0.1, colour=c, glow=1.0)]
for id, n, c in (
    ("meter_led_green", "green", "#35e04a"),
    ("meter_led_yellow", "yellow", "#ffc31a"),
    ("meter_led_red", "red", "#ff4a3c"),
):
    lamp(
        id,
        f"Level meter light, {n}",
        2.8,
        8.0,
        c,
        "#c6c8cc",
        [("FLAT", "six in a column, lit on the right"), ("R_FADERS", "off, close up"), ("R_DARK", "three lit green")],
        [
            "A light bar 1.2 mm wide lies in the middle of a black slot 2.8 mm wide. Six in a column: four green, one yellow, one red at the rear."
        ],
        sol=SEG(c),
        dims=dict(bar_w=top(1.2, None, 0.1), bar_d=top(7.6), opening_w=top(2.85), opening_d=top(8.05)),
        where="the bar in the middle",
        **({} if n == "green" else dict(same_as="meter_led_green")),
    )
for n, c in (("yellow", "#ffb81c"), ("red", "#ff4f4f"), ("blue", "#3f9cff"), ("green", "#4fe06a")):
    lamp(
        f"mode_led_{n}",
        f"Pad mode light, {n} (round)",
        2.1,
        2.1,
        c,
        "#2a2a2c",
        [
            ("FLAT", "four in a column, lit in four colours"),
            ("R_CORNER", "off: small dark holes"),
            ("R_DARK", "first one lit orange"),
        ],
        ["Four small round lights beside the pads: 1 yellow, 2 red, 3 blue, 4 green.", "Off they look like small dark holes."],
        sol=[dict(cyl=[2.1, 0.3], colour=c, glow=1.0)],
        dims=dict(opening_dia=top(2.1, None, 0.1)),
        **({} if n == "yellow" else dict(same_as="mode_led_yellow")),
    )
TARC = [
    [round(x, 2), round(y, 2)]
    for x, y in [
        (
            87.0 * math.sin(math.radians(a)) - 87 * math.sin(math.radians(144.85)),
            -87.0 * math.cos(math.radians(a)) + 87 * math.cos(math.radians(144.85)),
        )
        for a in [137.3 + 15.1 * i / 12 for i in range(13)]
    ]
]


def band(P_, r):
    o = []
    for s in (1, -1):
        Q = P_ if s == 1 else P_[::-1]
        for i, (x, y) in enumerate(Q):
            a, b = Q[max(0, i - 1)], Q[min(len(Q) - 1, i + 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            n = math.hypot(dx, dy)
            o.append([round(x - dy / n * r, 2), round(y + dx / n * r, 2)])
        x, y = Q[-1]
        a = Q[-2]
        t = math.atan2(y - a[1], x - a[0])
        o += [
            [round(x + r * math.cos(t + math.radians(q)), 2), round(y + r * math.sin(t + math.radians(q)), 2)]
            for q in (60, 30, 0, -30, -60)
        ]
    return o


for s in ("left", "right"):
    m = 1 if s == "left" else -1
    out = [[round(x * m, 2), y] for x, y in band(TARC, 1.15)]
    P.part(
        f"track_led_{s}",
        f"TRACK light, {s} deck (curved)",
        "led",
        dict(w=top(22.6, "box round it", 0.3), d=top(16.7, "box round it", 0.3), h=est(0.3, "thin lens", 0.2)),
        dims=dict(
            arc_r=top(87.0, "middle line, same centre as the jog", 0.2),
            bar_w=top(2.3, None, 0.15),
            from_deg=top(136.6, "from the rear edge, clockwise; round ends included", 0.4),
            to_deg=top(153.1, None, 0.4),
        ),
        look=dict(type="led", style="bar", outline_xy=out, light="#35e04a"),
        profile=dict(
            kind="solids",
            base="just under the face",
            c="photo",
            src="FLAT",
            tol=0.2,
            solids=[dict(xy=out, h=0.3, colour="#35e04a", glow=1.0)],
        ),
        light=dict(colour="#35e04a", off="#a9adb2", where="the whole bar"),
        material="milky plastic",
        colour="#35e04a",
        finish="smooth, level with the face; #a9adb2 when off",
        refs=[("FLAT", "lit green"), ("R_FADERS", "off, close up"), ("R_DARK", "lit on both decks")],
        detail=["A bent bar with round ends that runs along the jog wheel."],
        build=["Bent bar level with the face."],
        same_as=None if s == "left" else "track_led_left",
    )
P.part(
    "air_window",
    "Air control sensor window",
    "lens",
    dict(w=top(19.9, None, 0.25), d=top(8.8, None, 0.3), h=est(1.0, "dark clear plate", 0.5)),
    dims=dict(
        opening_w=top(20.2),
        opening_d=top(9.1),
        opening_corner_r=top(0.8, None, 0.3),
        window_below_face=real(0.6, "R_MIXER", "a thin edge shows all round, by eye", 0.4),
    ),
    look=dict(type="display", style="smoked", color="#140d0c"),
    material="infrared-clear dark plastic",
    colour="#140d0c",
    finish="glossy, dark red-brown in the light",
    refs=[("R_MIXER", "dark red-brown window close up"), ("FLAT", "from above"), ("R_AIR", "hand above it")],
    detail=["Rounded rectangle let in a little below the mixer face.", "Two infrared parts lie behind it; they do not show."],
    build=["Sunk smoked plate, gloss, very dark red-brown."],
    unknown=["depth below the face"],
)

# ---- sockets -------------------------------------------------------------------------------------------------------------
WALLP = lambda src: dict(kind="solids", base="the wall; negative heights lie behind it", c="photo", src=src, tol=0.4)
for n, c in (("red", "#d2302c"), ("white", "#ecebe6")):
    P.part(
        f"rca_{n}",
        f"RCA socket, {n}",
        "socket",
        dict(dia=re_(9.0, "barrel", 0.3), protrude=photo(6.8, "R_REAR+FLAT", "6.7 on the retail photo, 7.0 from above", 0.4)),
        look=dict(type="socket", style=f"rca_{n}"),
        dims=dict(insert_dia=re_(6.0, "coloured ring", 0.3), hole_dia=re_(3.3, None, 0.2)),
        profile=dict(
            **WALLP("REAR+R_REAR"),
            solids=[
                dict(rz=ring(3.05, 4.5, -2, 6.8), colour="#d9d9da" if n == "red" else "#d9d9da", metal=True),
                dict(rz=ring(1.65, 3.0, -2, 6.0), colour=c),
                dict(cyl=[3.3, 0.5], at=[0, 0, -2], colour="#b08a2e", metal=True),
            ],
        ),
        material="nickel barrel, plastic insert, gold contact",
        colour=c,
        finish="bright nickel; insert glossy",
        standard="rca_jack_pcb_single_kycon_klpx",
        refs=[("R_REAR", "retail unit"), ("REAR", "straight on"), ("USED_REAR", "used unit"), ("FLAT", "how far they stand out")],
        detail=["The body behind the bright ring is black on the retail unit."],
        build=["Barrel, coloured ring, dark hole with a gold contact."],
    )
P.part(
    "rca_screw",
    "Screw between the RCA sockets",
    "screw",
    dict(dia=re_(3.6, "head", 0.4), h=est(1.0, "low pan head", 0.5)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        base="the wall",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [1.8, 0], [1.8, 0.4], [1.5, 0.8], [0, 1.0]]),
            dict(box=[2.0, 0.5, 2], at=[0, 0, 0.55], cut=True),
            dict(box=[0.5, 2.0, 2], at=[0, 0, 0.55], cut=True),
        ],
    ),
    material="steel",
    colour="#1a1a1c",
    finish="black",
    refs=[("R_REAR", "both screws"), ("REAR", "straight on")],
    build=["Pan head with a cross."],
    unknown=["thread and length"],
)
P.part(
    "jack_35",
    "3.5 mm jack",
    "socket",
    dict(dia=re_(6.0, "bright ring", 0.3), protrude=real(0.3, "R_REAR+R_ANGLE", "about level with the wall", 0.4)),
    look=dict(type="socket", style="jack_3_5 metal"),
    dims=dict(hole_dia=re_(3.6, None, 0.3)),
    profile=dict(
        **WALLP("REAR+FRONT"),
        solids=[
            dict(rz=ring(2.05, 3.0, -1, 0.3), colour="#d5d6d8", metal=True),
            dict(cyl=[4.1, 0.5], at=[0, 0, -1.6], colour="#060607"),
        ],
    ),
    material="nickel ring",
    colour="#d5d6d8",
    finish="bright",
    refs=[("R_REAR", "AUX IN and master"), ("REAR", "straight on"), ("FRONT", "headphones"), ("R_ANGLE", "headphones")],
    build=["Bright ring 0.95 mm wide round a dark hole."],
    detail=["Used three times: AUX in and master at the rear, headphones in front."],
)
HEX = [[round(8.2 * math.cos(math.radians(60 * i)), 2), round(8.2 * math.sin(math.radians(60 * i)), 2)] for i in range(6)]
P.part(
    "jack_635",
    "6.35 mm jack with nut and washer",
    "socket",
    dict(dia=fr(18.3, "washer", 0.4), protrude=photo(8.0, "FLAT+R_ANGLE", "8.4 from above, 7.5 on the retail photo", 0.6)),
    look=dict(type="socket", style="jack_6_35 hex"),
    dims=dict(
        nut_across_flats=fr(14.2, None, 0.4),
        nut_h=est(2.4, "usual ring nut", 0.7),
        washer_h=est(0.8, "usual washer", 0.3),
        nose_dia=fr(10.0, None, 0.3),
        hole_dia=fr(6.4, None, 0.3),
        lip_w=fr(1.8, "gold-coloured inner ring at the mouth", 0.3),
    ),
    profile=dict(
        **WALLP("FRONT+FLAT+R_ANGLE"),
        solids=[
            dict(cyl=[18.3, 0.8], bevel=0.2, colour="#cfd0d2", metal=True),
            dict(xy=HEX, h=2.4, at=[0, 0, 0.8], colour="#d9dadc", metal=True),
            dict(rz=ring(3.4, 5.0, 0, 7.6), colour="#161618"),
            dict(rz=ring(3.2, 4.75, 7.6, 8.0), colour="#c9ab62", metal=True),
            dict(cyl=[6.6, 0.5], at=[0, 0, 0], colour="#050506"),
        ],
    ),
    material="black nose, chromed nut and washer, gold-coloured mouth",
    colour="#d9dadc",
    finish="nut and washer mirror bright, nose black and smooth",
    standard="jack_6_35_panel",
    refs=[("R_FADERS", "microphone jack close up"), ("R_ANGLE", "both"), ("FRONT", "straight on")],
    detail=["Washer, six-sided nut, then a black tube with a gold-coloured lip."],
    build=["Washer, nut, tube, lip."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=real(11.9, "R_REAR", "outside of the bright shell", 0.3),
        hgt=real(10.0, "R_REAR", "outside of the bright shell", 0.4),
        recess=est(0.4, "about level with the wall", 0.4),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_w=real(9.3, "R_REAR", "dark opening", 0.4),
        opening_h=real(7.8, "R_REAR", "dark opening", 0.4),
        dish_w=re_(16.7, "shallow dish round it on the render", 0.5),
    ),
    profile=dict(
        **WALLP("R_REAR"),
        solids=[
            dict(
                xy=[[-5.95, -5], [5.95, -5], [5.95, 5], [-5.95, 5]],
                holes=[[[-4.65, -3.9], [4.65, -3.9], [4.65, 2.3], [3.1, 3.9], [-3.1, 3.9], [-4.65, 2.3]]],
                h=8,
                at=[0, 0, -7.7],
                colour="#d3d3cf",
                metal=True,
            ),
            dict(box=[9.4, 7.9, 0.4], at=[0, 0, -7.7], colour="#060607"),
            dict(box=[5.6, 3.0, 6], at=[0, -0.6, -7.5], colour="#1c1c1f"),
        ],
    ),
    material="steel shell, black tongue",
    colour="#d3d3cf",
    finish="bright shell, dark inside",
    standard="usb_b_receptacle",
    refs=[("R_REAR", "retail unit: slanted corners at the bottom"), ("USED_REAR", "used unit"), ("REAR", "render")],
    detail=[
        "On the retail unit it sits 3.6 mm lower than on the maker render, with its two cut corners at the bottom. The retail place is used."
    ],
    build=["Bright frame, dark opening with two cut corners below, tongue."],
)
P.part(
    "dc_in",
    "Power socket",
    "socket",
    dict(
        w=real(9.3, "R_REAR", "square black face", 0.3),
        hgt=real(11.0, "R_REAR", None, 0.4),
        protrude=est(0.1, "level with the wall", 0.3),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=real(5.9, "R_REAR", None, 0.4),
        hole_below_middle=real(1.2, "R_REAR", None, 0.5),
        pin_dia=re_(2.0, "bright pin", 0.4),
    ),
    profile=dict(
        **WALLP("R_REAR"),
        solids=[
            dict(box=[9.3, 11.0, 2], at=[0, 0, -1.9], colour="#0e0e10"),
            dict(cyl=[5.9, 5], at=[0, 1.2, -1.2], cut=True),
            dict(cyl=[5.9, 0.3], at=[0, 1.2, -2.1], colour="#030304"),
            dict(cyl=[2.0, 1.6], at=[0, 1.2, -1.9], colour="#cfcfcf", metal=True),
        ],
    ),
    material="black plastic, steel pin",
    colour="#0e0e10",
    finish="satin",
    refs=[("R_REAR", "retail unit"), ("USED_REAR", "used unit"), ("REAR", "render")],
    detail=["7.5 V, 1 A on the retail unit, plus in the middle.", "Like the USB socket it sits lower than on the render."],
    build=["Black block level with the wall, round hole, pin."],
)
P.part(
    "lock_cover",
    "Rubber cover of the lock slot",
    "socket",
    dict(
        w=re_(17.0, "x 327.5 to 344.5", 0.4),
        hgt=re_(5.4, "wide end", 0.4),
        protrude=est(0.4, "thin rubber, level or a little proud", 0.3),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(head_w=re_(8.8, "oval end", 0.4), tail_h=re_(1.9, "thin strip", 0.3)),
    profile=dict(
        **WALLP("REAR"),
        solids=[dict(box=[8.8, 5.4, 0.4], r=2.3, at=[4.1, 0, 0]), dict(box=[10.0, 1.9, 0.4], r=0.5, at=[-3.5, 0.1, 0])],
    ),
    material="rubber",
    colour="#101012",
    finish="matt",
    refs=[("REAR", "straight on"), ("R_REAR", "retail unit"), ("USED_REAR", "oval end")],
    detail=["An oval cap with a thin strip that holds it to the case. The lock slot lies under the oval end."],
    build=["Oval 8.8 x 5.4 mm with a strip 1.9 mm high to its left, seen from behind."],
    unknown=["slot under the cover"],
)
P.part(
    "mains_adapter",
    "Mains adapter with exchangeable plugs",
    "other",
    dict(w=est(45, "by eye beside the unit", 10), d=est(75, "by eye", 15), h=est(30, "by eye", 10)),
    look=dict(type="other"),
    material="black plastic",
    colour="#151517",
    finish="satin",
    refs=[("R_TOP", "adapter with EU and UK plugs beside the unit")],
    build=["Only for a picture of the box contents."],
    unknown=["true size"],
)
P.part(
    "usb_cable",
    "USB cable with ferrite",
    "cable",
    dict(dia=est(4.5, "usual USB cable", 1)),
    profile=dict(kind="path", path=[[0, 0, 2.3], [60, 15, 2.3], [120, 0, 2.3]], c="est", src="R_TOP", tol=5),
    look=dict(type="cable"),
    material="black PVC",
    colour="#141416",
    finish="satin",
    refs=[("R_TOP", "coiled beside the unit")],
    build=["Only for a picture of the box contents."],
    unknown=["length"],
)

# ---- places --------------------------------------------------------------------------------------------------------------
P.place("case", "body", w_ / 2, d_ / 2, FOOT)
P.place("top_cover", "cover", w_ / 2, YF / 2, Z(-2.0))
P.place("deck_front_left", "deck_front.left", 69.75, 249.4, Z(-2.0))
P.place("deck_front_right", "deck_front.right", w_ - 69.75, 249.4, Z(-2.0))
P.place("mixer_face", "mixer.face", MX, YF / 2, Z(0))
P.place("front_panel", "front.panel", fr(227.5), YF, Z(-16.4), face="front")
P.place("rear_panel", "rear.panel", re_(227.5), 0, Z(-16.85), face="rear")
for n, x, y in (
    ("rear_left", 38, 27),
    ("rear_right", 417, 27),
    ("front_left", 38, 229),
    ("front_right", 417, 229),
    ("rear_middle", 227.5, 27),
    ("front_middle", 227.5, 216),
):
    P.place(
        "foot",
        f"foot_{n}",
        up(x, "silhouette on the level renders", 1.0),
        est(y, "the level renders allow 15 to 40 mm from the edge", 12),
        0,
        parent="body",
    )
XM = lambda x, r: round(w_ - x, 2) if r else x  # mirrored on the right deck
SHR = 227.05  # transport keys move by this much instead
for s, r in (("deck_left", 0), ("deck_right", 1)):
    jx = (JX, JR)[r]
    n = r + 1
    P.put("jog_rim", f"{s}.jog", (both(jx, None, 0.1), both(JY, None, 0.1)), s, "Jog wheel", manual_ref="jog")
    P.place("jog_collar", f"{s}.jog_collar", jx, JY, Z(0))
    P.place("jog_ring_low", f"{s}.jog_ring_low", jx, JY, Z(0), parent=f"{s}.jog")
    P.place("jog_ring_top", f"{s}.jog_ring_top", jx, JY, Z(15.3), parent=f"{s}.jog")
    P.place("jog_plate", f"{s}.jog_plate", jx, JY, Z(16.5), parent=f"{s}.jog")
    P.place("display_well", f"{s}.display_well", jx, JY, Z(15.0))
    P.place("display_face", f"{s}.display_face", jx, JY, Z(15.2))
    P.place("display_ring_outer", f"{s}.display_ring_outer", jx, JY, Z(15.61))
    P.place("display_ring_inner", f"{s}.display_ring_inner", jx, JY, Z(15.61))
    P.place("display_glass", f"{s}.display_glass", jx, JY, Z(15.75))
    a = 290.6 if not r else 69.4  # the tab points away from the wheel, a little to the rear
    P.place("strobe_tab", f"{s}.strobe_tab", top(XM(19.95, r), None, 0.4), top(87.9, None, 0.4), Z(0), rot=20 if not r else 160)
    P.put(
        "key",
        f"{s}.fx_mode",
        (top(XM(39.35, r)), top(18.9)),
        s,
        "FX or loop mode of the four keys",
        cap_text="FX",
        group_label="FX / LOOP MODE",
        manual_ref="FX",
    )
    P.put(
        "key",
        f"{s}.keylock",
        (top(XM(39.35, r)), top(37.4)),
        s,
        "Key lock, with SHIFT: slip mode",
        cap_text="KEY-LOCK",
        sublabel="SLIP",
    )
    for i, (x, t, l, sub) in enumerate(
        (
            (63.4, "LOOP X 1/2", "FX1", "FX SELECT"),
            (84.95, "LOOP ON", "FX2", "FX SELECT"),
            (106.45, "LOOP X 2", "FX3", "FX SELECT"),
            (128.0, "AIR FX", "AIR FX", "TAP"),
        )
    ):
        xx = x if not r else round(w_ - (128.0, 106.45, 84.95, 63.4)[i] - 0.05, 2)
        P.put("key", f"{s}.loop_{i + 1}", (top(xx), top(23.4)), s, f"{l}: {t.title()}", cap_text=t, label=l, label_2=sub)
    P.put(
        "knob_fx",
        f"{s}.dry_wet",
        (top(154.6 if not r else 300.4, "skirt circle", 0.3), top(21.2, "skirt circle", 0.3)),
        s,
        "Effect amount, with SHIFT: beats; in loop mode: loop size",
        label="FX: DRY WET",
        sublabel="LOOP: SIZE",
    )
    P.put(
        "key",
        f"{s}.multi_fx",
        (top(XM(154.55, r)), top(42.45)),
        s,
        "Single or multi effects",
        cap_text="MULTI FX",
        sublabel="OFF=SINGLE FX",
    )
    P.put("key_plain", f"{s}.mode", (top(XM(19.45, r)), top(176.75)), s, "Pad mode", cap_text="MODE")
    dx = SHR if r else 0
    P.put("key", f"{s}.shift", (top(74.6 + dx), top(216.05)), s, "Shift: second use, printed in blue", cap_text="SHIFT")
    P.put("key", f"{s}.sync", (top(96.2 + dx), top(216.05)), s, "Sync, with SHIFT: off", cap_text="SYNC", sublabel="SYNC OFF")
    P.put("key_big", f"{s}.cue", (top(121.15 + dx), top(215.95)), s, "Cue, with SHIFT: back to the start", cap_text="CUE")
    P.put(
        "key_big",
        f"{s}.play",
        (top(149.75 + dx), top(215.95)),
        s,
        "Play / pause, with SHIFT: stutter",
        cap_icon="play_pause",
        sublabel="STUTTER",
    )
    for i in range(4):
        x = (19.55, 48.2)[i % 2] if not r else (406.85, 435.5)[i % 2]
        P.put("pad", f"{s}.pad{i + 1}", (top(x), top((201.87, 230.45)[i // 2])), s, f"Pad {i + 1}", label=str(i + 1))
    for i, c in enumerate(("yellow", "red", "blue", "green")):
        P.put(
            f"mode_led_{c}",
            f"{s}.mode_led_{i + 1}",
            (top(XM(5.3, r)), top(148.27 + 5.02 * i)),
            s,
            f"Pad mode light {i + 1}: {c}",
            z_base=Z(-0.28),
        )
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        (top(XM(15.25, r)), top(41.3, "drawn at zero; the caps stand at 37 and 47 on the render")),
        s,
        "Tempo",
        slot=dict(x=top(XM(15.25, r)), y0=top(15.1), y1=top(67.7), w=top(2.5)),
        scale=dict(
            x0=XM(2.44, r) if not r else 427.24,
            x1=27.76 if not r else 452.56,
            y0=18.8,
            y1=63.8,
            ticks=15,
            major_every=7,
            line_mm=0.5,
            major_line_mm=1.05,
        ),
    )
    P.put(
        f"track_led_{s[5:]}",
        f"{s}.track_light",
        (
            top((92.34 + 87 * math.sin(math.radians(144.85))) if not r else 362.74 - 87 * math.sin(math.radians(144.85))),
            top(114.15 - 87 * math.cos(math.radians(144.85))),
        ),
        s,
        "Track light: green when a track is loaded or in time",
        z_base=Z(-0.28),
        label="TRACK",
    )
m_ = lambda x, y, h=None: dict(on="mixer")
for c, x, l in (("a", 192.2, "l"), ("b", 262.6, "r")):
    for t, y in (("treble", 36.5), ("medium", 71.5), ("bass", 106.5)):
        P.put(
            "knob_eq",
            f"mixer.{t}_{c}",
            (top(x, None, 0.2), top(y, None, 0.2)),
            "mixer",
            f"{t.title()}, deck {c.upper()}",
            label=t.upper(),
            on="mixer",
        )
    P.put(
        "key",
        f"mixer.phones_{c}",
        tuple(top(v) for v in KEYSM[f"phones_{l}"]),
        "mixer",
        f"Headphones, deck {c.upper()}",
        cap_icon="headphones",
        on="mixer",
    )
    P.put(
        "key_plain",
        f"mixer.load_{c}",
        tuple(top(v) for v in KEYSM[f"load_{c}"]),
        "mixer",
        f"Load on deck {c.upper()}",
        cap_text=f"LOAD {c.upper()}",
        on="mixer",
    )
    fx = 192.88 if c == "a" else 262.17
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (top(fx), top(169.7, "drawn in the middle; the caps stand at 174.5 and 147.5 on the render")),
        "mixer",
        f"Volume, deck {c.upper()}",
        on="mixer",
        slot=dict(x=top(fx), y0=top(143.55), y1=top(196.25), w=top(2.72)),
    )
    for i, y in enumerate(SEGY):
        P.put(
            ("meter_led_red", "meter_led_yellow", "meter_led_green")[min(i, 2)],
            f"mixer.meter_{c}_{6 - i}",
            (top(METX[0] if c == "a" else METX[1]), top(y)),
            "mixer",
            f"Level of deck {c.upper()}, step {6 - i}",
            on="mixer",
            h_seat=-0.28,
        )
for k, t, nm in (
    ("vinyl", "VINYL", "Vinyl (scratch) mode"),
    ("mic", "MIC", "Microphone on / off"),
    ("view", "VIEW", "View of the software, with SHIFT: panel"),
    ("prepare", "LOAD PREPARE", "Load into prepare, with SHIFT: area"),
):
    P.put(
        "key",
        f"mixer.{k}",
        tuple(top(v) for v in KEYSM[k]),
        "mixer",
        nm,
        cap_text=t,
        on="mixer",
        **(dict(sublabel="PANEL") if k == "view" else dict(sublabel="AREA") if k == "prepare" else {}),
    )
P.put(
    "browser_knob",
    "mixer.browser",
    (top(227.45), top(97.55)),
    "mixer",
    "Browser: turn to move, press to open, with SHIFT: deck gain",
    label="BROWSER",
    on="mixer",
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    (top(227.45, "drawn in the middle; it stands at 226.35 on the render"), top(217.75)),
    "mixer",
    "Crossfader",
    cap=dict(
        w=fr(8.2, None, 0.3),
        d=up(18.9, None, 0.3),
        h=up(13.6, None, 0.25),
        color="#19191b",
        finish="satin",
        line=True,
        line_color="#f4f4f2",
    ),
    type="crossfader",
    orientation="horizontal",
    on="mixer",
    slot=dict(y=top(217.75), x0=top(207.0), x1=top(248.2), w=top(2.7)),
)
P.put(
    "air_window",
    "mixer.air_sensor",
    (top(227.6), top(17.82)),
    "mixer",
    "Air control: hand sensor",
    label="AIR CONTROL",
    on="mixer",
    h_seat=-1.6,
)
for i, x in enumerate(LVL):
    P.put(
        "level_led",
        f"mixer.air_led_{i + 1}",
        (top(x), top(17.7)),
        "mixer",
        f"Air control level {i + 1}",
        on="mixer",
        h_seat=-0.28,
    )
for i, x in enumerate(BEAT):
    P.put(
        "beat_led_red",
        f"mixer.beat_a_{i + 1}",
        (top(x), top(150.6)),
        "mixer",
        f"Beat {i + 1}, rear row",
        on="mixer",
        h_seat=-0.28,
    )
    P.put(
        "beat_led_blue",
        f"mixer.beat_b_{i + 1}",
        (top(x), top(156.62)),
        "mixer",
        f"Beat {i + 1}, front row",
        on="mixer",
        h_seat=-0.28,
    )
# front wall (recessed: y 243.15) and rear
SF = dict(face="front", y_surface=YF)
F_ = lambda x, z, t=0.4: (fr(x, None, t), fr(Z(z), None, 0.4))


def wall_front(part, id, x, z, name, t=0.4, **k):
    P.put(part, id, F_(x, z, t), "front", name, face="front", face_y=YF, surface_set_back=top(round(d_ - YF, 2)), **k)


wall_front("knob_wall", "front.phones_level", 152.1, -14.6, "Headphone volume")
wall_front("jack_635", "front.phones_635", 173.1, -14.2, "Headphones, 6.35 mm")
wall_front("jack_35", "front.phones_35", 190.6, -14.1, "Headphones, 3.5 mm")
wall_front("key_wall", "front.cue", 216.8, -20.05, "Headphones: cue", cap_text="CUE")
wall_front("key_wall", "front.mix", 238.25, -20.05, "Headphones: mix", cap_text="MIX")
wall_front("jack_635", "front.mic", 281.4, -14.2, "Microphone, 6.35 mm", 0.6)
wall_front("knob_wall", "front.mic_level", 302.7, -14.6, "Microphone volume")
R_ = lambda x, z, t=0.3: (re_(x, None, t), re_(Z(z), None, 0.4))


def rear(part, id, x, z, name, t=0.3, **k):
    P.put(part, id, R_(x, z, t), "rear", name, face="rear", **k)


rear("lock_cover", "rear.lock", 336.0, -14.6, "Security lock slot under its cover", 0.5)
rear("jack_35", "rear.aux", 289.1, -14.3, "Aux in", label="AUX IN")
rear("rca_red", "rear.booth_r", 273.2, -14.75, "Booth out, right", group_label="BOOTH")
rear("rca_white", "rear.booth_l", 258.15, -14.75, "Booth out, left", group_label="BOOTH")
rear("knob_wall", "rear.booth_level", 242.95, -14.75, "Booth volume")
rear("rca_red", "rear.master_r", 212.6, -14.75, "Master out, right", group_label="MASTER")
rear("rca_white", "rear.master_l", 197.55, -14.75, "Master out, left", group_label="MASTER")
rear("jack_35", "rear.master_35", 184.3, -14.3, "Master out, 3.5 mm", group_label="MASTER")
P.put("usb_b", "rear.usb", (real(165.0, "R_REAR"), real(Z(-19.5), "R_REAR", None, 0.5)), "rear", "USB", face="rear")
P.put(
    "dc_in",
    "rear.dc",
    (real(147.4, "R_REAR"), real(Z(-18.9), "R_REAR", None, 0.5)),
    "rear",
    "Power in, 7.5 V 1 A",
    face="rear",
    label="DC IN",
)
P.place("rca_screw", "rear.screw_booth", re_(265.5), 0, re_(Z(-14.6)), face="rear")
P.place("rca_screw", "rear.screw_master", re_(205.0), 0, re_(Z(-14.6)), face="rear")
P.place("mains_adapter", "box.adapter", 520, 60, 0, shown=False)
P.place("usb_cable", "box.usb_cable", 520, 180, 0, shown=False)


# ---- printing ------------------------------------------------------------------------------------------------------------
def say(t, b, color=WHITE, src="FLAT", **k):
    P.text(t, [round(float(v), 2) for v in b], src, color=color, **k)


def lines(pts, mm=0.55, color=WHITE, src="FLAT", **k):
    X = [q for p in pts for q in p[::2]]
    Y = [q for p in pts for q in p[1::2]]
    P.print(
        "printed_lines",
        [min(X), min(Y), max(X), max(Y)],
        src,
        points=[[round(float(v), 2) for v in p] for p in pts],
        line_mm=mm,
        color=color,
        **k,
    )


def path(pts, mm=0.55, color=WHITE, src="FLAT", **k):
    X = [p[0] for p in pts]
    Y = [p[1] for p in pts]
    P.print(
        "printed_path",
        [round(min(X), 2), round(min(Y), 2), round(max(X), 2), round(max(Y), 2)],
        src,
        points=[[round(float(v), 2) for v in p] for p in pts],
        line_mm=mm,
        color=color,
        **k,
    )


def tag(t, b, tb, color=BLUE, **k):
    P.print(
        "printed_fill",
        b,
        "FLAT",
        color=color,
        corner_r=0.45,
        note="coloured field with dark letters: second use with SHIFT" if color == BLUE else "light grey field with dark letters",
        **k,
    )
    say(t, tb, INK, **k)


def corner(x0, y0, x1, y1, r=0.8, n=3):  # bend from (x0,y0)'s direction into (x1,y1): a rounded L; the bend point is (x0,y1)
    cx, cy = (x0 + (r if x1 > x0 else -r)), (y1 + (r if y0 > y1 else -r))
    out = [[x0, y0], [x0, cy]]
    for i in range(1, n + 1):
        a = math.pi / 2 * i / n
        out.append([cx + (x0 - cx) * math.cos(a), cy + (y1 - cy) * math.sin(a)])
    return out + [[x1, y1]]


def signed(o, s, y, w, h, d=None):
    pass


PLAYSIGN = lambda x, y: [
    [[x - 4.72, y - 2.25], [x - 3.2, y - 2.25], [x - 3.2, y + 2.25], [x - 4.72, y + 2.25]],
    [[x - 2.55, y - 2.25], [x - 1.0, y - 2.25], [x - 1.0, y + 2.25], [x - 2.55, y + 2.25]],
    [[x - 0.35, y - 2.25], [x + 4.72, y], [x - 0.35, y + 2.25]],
]


def phones(x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0
    cx = (x0 + x1) / 2
    r = w * 0.42
    cy = y0 + h * 0.50
    arc = [[cx + r * math.cos(math.radians(a)), cy + (cy - y0 - 0.25) * math.sin(math.radians(a))] for a in range(180, 361, 15)]
    ins = [
        [cx + (r - 0.75) * math.cos(math.radians(a)), cy + (cy - y0 - 1.0) * math.sin(math.radians(a))]
        for a in range(360, 179, -15)
    ]
    cup = lambda a, b: [[a, y0 + h * 0.52], [b, y0 + h * 0.52], [b, y1], [a + (b - a) * 0.3, y1], [a, y0 + h * 0.85]]
    return [[[round(u, 2), round(v, 2)] for u, v in q] for q in (arc + ins, cup(x0, x0 + w * 0.33), cup(x1, x1 - w * 0.33))]


def sign(what, o, src="FLAT", color=WHITE, **k):
    X = [p[0] for q in o for p in q]
    Y = [p[1] for q in o for p in q]
    P.print(
        "printed_icon",
        [round(min(X), 2), round(min(Y), 2), round(max(X), 2), round(max(Y), 2)],
        src,
        icon=what,
        outlines=[[[round(float(a), 2), round(float(b), 2)] for a, b in q] for q in o],
        color=color,
        **k,
    )


for r in (0, 1):
    s = ("deck_left", "deck_right")[r]
    M = lambda b: [round(w_ - b[2], 2), b[1], round(w_ - b[0], 2), b[3]] if r else b  # box mirrored on the right
    MP = lambda pts: [[w_ - x, y] for x, y in pts] if r else pts
    ML = lambda pts: [[w_ - a, b, w_ - c, d] for a, b, c, d in pts] if r else pts
    dx = SHR if r else 0
    X = lambda b: [round(b[0] + dx, 2), b[1], round(b[2] + dx, 2), b[3]]
    say("-", M([14.56, 11.25, 15.75, 12.06]))
    lines(ML([[15.03, 70.65, 15.03, 72.88], [14.0, 71.77, 16.06, 71.77]]), 0.6)
    P.print("printed_frame", M([30.2, 4.6, 48.5, 30.65]), "FLAT", line_mm=0.55, corner_r=0.9, color=WHITE)
    P.print("printed_fill", M([29.95, 4.35, 48.75, 12.1]), "FLAT", color=GREY, corner_r=0.8, note="light grey head of the frame")
    say("FX / LOOP", M([32.41, 5.38, 46.23, 7.69]), INK)
    say("MODE", M([35.19, 8.86, 43.31, 11.18]), INK)
    say("OFF=LOOP", M([32.61, 25.5, 45.99, 27.45]))
    say("ON=FX", M([35.19, 28.0, 43.5, 29.95]))
    tag("SLIP", M([31.5, 43.95, 47.19, 48.14]), M([36.31, 44.95, 42.25, 47.15]), GREY)
    lines(ML([[48.8, 18.55, 53.0, 18.55]]), 0.5)
    path(
        MP(
            [[141.4, 4.6]]
            + corner(56.0, 23.5, 53.3, 23.5)[::-1][:0]
            + [[54.1, 4.6], [53.55, 4.8], [53.33, 5.4], [53.33, 22.7], [53.55, 23.3], [54.1, 23.5], [56.0, 23.5]]
        )
    )
    lines(ML([[70.9, 23.5, 77.5, 23.5], [92.4, 23.5, 99.05, 23.5], [113.95, 23.5, 120.6, 23.5], [135.45, 23.5, 141.4, 23.5]]))
    for i, (x, t, u) in enumerate(
        ((63.4, "FX1", "FX SELECT"), (84.95, "FX2", "FX SELECT"), (106.45, "FX3", "FX SELECT"), (128.0, "AIR FX", "TAP"))
    ):
        if r:
            x = round(w_ - (128.0, 106.45, 84.95, 63.4)[i] - 0.05, 2)
        hw = 5.0 if t == "AIR FX" else 2.65
        say(t, [x - hw, 8.62, x + hw, 11.31])
        hw = 2.75 if u == "TAP" else 7.1
        tag(u, [round(x - 7.68, 2), 12.68, round(x + 7.68, 2), 16.91], [x - hw, 13.55, x + hw, 15.9])
        for t2, b in {
            0: (("LOOP", (-3.05, -3.85, 3.05, -2.0)), ("X \u00bd", (-3.05, -0.95, 3.05, 1.6))),
            1: (("LOOP", (-3.05, -3.85, 3.05, -2.0)), ("ON", (-2.35, -0.95, 2.35, 1.5))),
            2: (("LOOP", (-3.05, -3.85, 3.05, -2.0)), ("X 2", (-2.5, -0.95, 2.5, 1.5))),
            3: (("AIR FX", (-5.4, -2.0, 5.4, 0.6)),),
        }[i]:
            say(t2, [x + b[0], 23.4 + b[1], x + b[2], 23.4 + b[3]], "#f0f0f0", on=f"{s}.loop_{i + 1}")
    fx = XM(39.35, r)
    say("FX", [fx - 2.05, 16.7, fx + 2.05, 19.34], "#f0f0f0", on=f"{s}.fx_mode")
    say("KEY-", [fx - 3.9, 33.2, fx + 3.9, 35.7], "#f0f0f0", on=f"{s}.keylock")
    say("LOCK", [fx - 4.55, 36.75, fx + 4.55, 39.3], "#f0f0f0", on=f"{s}.keylock")
    path(
        MP(
            [
                [143.95, 4.6],
                [164.0, 4.6],
                [164.57, 4.8],
                [164.8, 5.4],
                [164.8, 41.2],
                [164.57, 41.8],
                [164.0, 42.0],
                [163.4, 42.0],
            ]
        )
    )
    path(
        MP(
            [
                [146.9, 23.5],
                [145.0, 23.5],
                [144.43, 23.75],
                [144.2, 24.3],
                [144.2, 41.2],
                [144.43, 41.8],
                [145.0, 42.0],
                [147.0, 42.0],
            ]
        )
    )
    q = [145.5, 5.55, 163.56, 7.74] if not r else [291.35, 5.55, 309.4, 7.74]
    say("FX: DRY", [q[0], q[1], q[0] + 10.1, q[3]])
    sign("small arrow to the right", [[[q[0] + 10.7, q[1] + 0.1], [q[0] + 12.7, 6.65], [q[0] + 10.7, q[3] - 0.1]]])
    say("WET", [q[2] - 5.0, q[1], q[2], q[3]])
    tag("BEATS", M([146.82, 8.39, 162.14, 12.64]), M([149.88, 9.2, 159.06, 11.51]))
    say("LOOP: SIZE", M([147.62, 30.86, 161.5, 32.99]))
    say("OFF=SINGLE FX", M([144.78, 49.27, 164.28, 51.4]))
    say("ON=MULTI FX", M([146.25, 52.2, 162.81, 54.33]))
    x = XM(154.55, r)
    say("MULTI", [x - 4.95, 38.3, x + 4.95, 40.75], "#f0f0f0", on=f"{s}.multi_fx")
    say("FX", [x - 2.05, 41.75, x + 2.05, 44.15], "#f0f0f0", on=f"{s}.multi_fx")
    # pad side
    for t, b in (
        (("1 = CUES 1- 4", "2 = SAMPLES"), ((4.44, 149.95, 18.06, 151.95), (4.31, 154.8, 18.19, 156.8)))
        if not r
        else (("CUES 1- 4 = 1", "SAMPLES = 2"), ((436.7, 149.95, 450.25, 151.95), (436.6, 154.8, 450.3, 156.8)))
    ) and zip(
        *(
            (("1 = CUES 1- 4", "2 = SAMPLES"), ((4.44, 149.95, 18.06, 151.95), (4.31, 154.8, 18.19, 156.8)))
            if not r
            else (("CUES 1- 4 = 1", "SAMPLES = 2"), ((436.7, 149.95, 450.25, 151.95), (436.6, 154.8, 450.3, 156.8)))
        )
    ):
        say(t, b)
    path(MP([[5.03, 159.6], [5.03, 176.8], [5.25, 177.35], [5.8, 177.55], [12.0, 177.55]]))
    lines(ML([[5.9, 159.3, 6.9, 160.3], [5.9, 164.3, 6.9, 165.2]]), 0.6)
    tag("3 = CUES 5-8" if not r else "CUES 5-8 = 3", M([6.6, 159.05, 20.6, 162.1]), M([7.1, 159.75, 20.0, 161.5]), GREY)
    tag("4 = SAMPLE BANK" if not r else "SAMPLE BANK = 4", M([6.6, 164.05, 26.7, 167.1]), M([7.1, 164.75, 26.0, 166.5]), GREY)
    x = XM(19.45, r)
    say("MODE", [x - 4.8, 175.05, x + 4.8, 177.7], "#f0f0f0", on=f"{s}.mode")
    lines(
        ML(
            [
                [19.37, 182.5, 19.37, 190.0],
                [19.37, 213.7, 19.37, 218.7],
                [47.8, 213.7, 47.8, 218.7],
                [31.6, 202.28, 36.3, 202.28],
                [31.6, 230.7, 36.3, 230.7],
            ]
        ),
        0.7,
    )
    P.print("printed_dots", M([17.72, 184.5, 21.02, 187.8]), "FLAT", points=[[XM(19.37, r), 186.15]], dot_mm=3.3, color=GREY)
    lines(ML([[18.6, 186.15, 20.15, 186.15], [19.37, 185.4, 19.37, 186.9]]), 0.3, "#3a3a3c")
    for i, (x, y) in enumerate(((3.65, 186.3), (32.35, 186.3), (3.65, 214.85), (32.35, 214.85))):
        px = [
            [x + 7.3, y + 3.7],
            [x + 7.3, y + 0.8],
            [x + 7.05, y + 0.25],
            [x + 6.5, y],
            [x + 0.8, y],
            [x + 0.25, y + 0.25],
            [x, y + 0.8],
            [x, y + 6.4],
            [x + 0.25, y + 6.95],
            [x + 0.8, y + 7.2],
            [x + 4.0, y + 7.2],
        ]
        j = (1, 0, 3, 2)[i] if r else i
        path(MP(px))
        b = [x + 1.75, y + 1.4, x + 3.45, y + 4.05]
        b = [w_ - b[2], b[1], w_ - b[0], b[3]] if r else b
        say(str(j + 1), b)
    P.print(
        "printed_frame",
        X([66.4, 209.45, 82.7, 222.85]),
        "FLAT",
        line_mm=1.2,
        corner_r=1.7,
        color=BLUE,
        note="blue frame of the SHIFT key",
    )
    say("SHIFT", X([70.0, 213.6, 79.2, 216.3]), "#f0f0f0", on=f"{s}.shift")
    say("SYNC", X([91.75, 213.6, 100.4, 216.3]), "#f0f0f0", on=f"{s}.sync")
    say("CUE", X([116.4, 212.9, 125.75, 216.6]), "#f0f0f0", on=f"{s}.cue")
    sign("pause and play", PLAYSIGN(149.65 + dx, 214.78), color="#f0f0f0", on=f"{s}.play", text="pause / play")
    tag("SYNC OFF", X([88.12, 222.75, 104.0, 227.0]), X([89.25, 223.85, 102.75, 226.05]))
    P.print("printed_fill", X([110.25, 225.41, 132.0, 229.6]), "FLAT", color=BLUE, corner_r=0.45)
    sign(
        "back to start",
        [
            [[119.1 + dx, 226.4], [119.75 + dx, 226.4], [119.75 + dx, 228.65], [119.1 + dx, 228.65]],
            [[120.6 + dx, 227.5], [123.1 + dx, 226.4], [123.1 + dx, 228.65]],
        ],
        color=INK,
    )
    tag("STUTTER", X([138.85, 225.44, 160.54, 229.6]), X([143.3, 226.5, 155.9, 228.7]))
    lines([[103.6 + dx, 216.2, 110.6 + dx, 216.2], [131.9 + dx, 216.2, 139.1 + dx, 216.2]])
    a = 144.85 if not r else 215.15
    P.print(
        "printed_arc_text",
        M([139.9, 183.9, 150.5, 193.4]),
        "FLAT",
        text="TRACK",
        centre=[(JX, JR)[r], JY],
        r_mm=92.6,
        from_deg=a + 3.15,
        to_deg=a - 3.15,
        size_mm=2.3,
        reads="from outside",
        color=GREY,
        note="follows the curved light",
    )
path([[289.75, 0.3], [289.75, 2.4], [290.0, 2.95], [290.5, 3.12], [295.3, 3.12]])
say("AUX IN", [295.65, 1.19, 304.19, 3.38])
sign(
    "microphone",
    [
        [[299.25, 240.6], [302.5, 238.3], [303.6, 239.6], [300.0, 241.38]],
        [[302.3, 238.4], [302.9, 237.5], [304.0, 237.31], [304.75, 238.1], [304.6, 239.2], [303.6, 239.75]],
    ],
    line_mm=0.4,
)
# grooves
for x in (168.9, 286.1):
    P.print(
        "recess",
        [round(x - 0.7, 2), 0, round(x + 0.7, 2), 243.1],
        "FLAT",
        depth_mm=2.0,
        corner_r=0.05,
        color="#050506",
        note="groove between deck and mixer",
    )
# mixer
mx = dict(on="mixer")
for t, b in (
    ("MASTER OUT", (188.0, 3.95, 206.81, 6.3)),
    ("BOOTH OUT", (249.5, 3.95, 266.5, 6.3)),
    ("AIR CONTROL", (218.19, 9.25, 236.62, 11.65)),
    ("AIR FX MUST BE ON", (213.31, 24.5, 241.31, 26.85)),
    ("MIN", (183.06, 16.15, 188.06, 18.45)),
    ("MAX", (266.62, 16.15, 272.81, 18.45)),
    ("BROWSER", (220.12, 70.55, 234.94, 72.95)),
    ("FOLDER / TRACK", (215.69, 73.95, 239.5, 76.4)),
    ("FOLDER EXPAND", (204.56, 136.5, 228.88, 138.85)),
    ("BEATS", (222.75, 145.05, 232.25, 147.5)),
):
    say(t, b, **mx, **(dict(style="italic, thin") if "TRACK" in t else {}))
lines([[197.3, 1.7, 197.3, 3.2], [257.9, 1.7, 257.9, 3.2]], 0.5, **mx)
tag("DECK GAIN", [218.38, 77.36, 236.25, 81.61], [219.75, 78.3, 234.95, 80.6], **mx)
for x in (192.2, 262.6):
    for t, y, hw in (("TREBLE", 36.5, 5.7), ("MEDIUM", 71.5, 5.7), ("BASS", 106.5, 3.87)):
        say(t, (x - hw, y - 14.35, x + hw, y - 12.0), **mx)
        P.print(
            "printed_ticks",
            [round(x - 12.1, 2), y - 10.6, round(x + 12.1, 2), y + 10.7],
            "FLAT",
            centre=[x, y],
            r0=8.85,
            r1=10.35,
            marks=[[a, 0.45] for a in (30, 60, 90, 120, 240, 270, 300, 330)] + [[0, 0.7]],
            color=WHITE,
            **mx,
        )
        P.print(
            "printed_ticks",
            [round(x - 6.2, 2), y + 6, round(x + 6.2, 2), y + 10.7],
            "FLAT",
            centre=[x, y],
            r0=8.3,
            r1=10.7,
            marks=[[150, 0.75], [210, 0.75]],
            color=WHITE,
            **mx,
        )
        lines(
            [
                [x - 5.9, y + 10.2, x - 4.95, y + 10.2],
                [x + 4.9, y + 9.95, x + 6.5, y + 9.95],
                [x + 5.7, y + 9.15, x + 5.7, y + 10.75],
            ],
            0.6,
            **mx,
        )
P.print(
    "printed_arc",
    [212.6, 82.8, 242.3, 109.5],
    "FLAT",
    centre=[227.45, 97.65],
    r_outer=14.8,
    arcs=[dict(a0=-116, a1=116, w0=1.4, w1=1.4)],
    color=GREY,
    note="band round the browser knob; ends in two arrow heads",
    **mx,
)
sign(
    "two arrow heads of the band",
    [
        [[214.2, 104.2], [211.4, 106.85], [219.6, 108.4], [216.5, 105.4]],
        [[240.7, 104.2], [243.5, 106.85], [235.3, 108.4], [238.4, 105.4]],
    ],
    color=GREY,
    **mx,
)
lines([[227.5, 110.8, 227.5, 117.4]], 0.6, **mx)
path(
    [
        [214.3, 123.5],
        [214.3, 118.6],
        [214.6, 117.75],
        [215.4, 117.45],
        [239.6, 117.45],
        [240.4, 117.75],
        [240.7, 118.6],
        [240.7, 123.5],
    ],
    0.6,
    **mx,
)
for k, ws in dict(
    load_a=(("LOAD", -4.65, -3.05, 4.65, -0.55), ("A", -1.35, 0.85, 1.35, 3.35)),
    load_b=(("LOAD", -4.65, -3.05, 4.65, -0.55), ("B", -1.0, 0.85, 1.0, 3.35)),
    vinyl=(("VINYL", -4.9, -2.4, 4.8, 0.15),),
    mic=(("MIC", -2.95, -2.4, 2.85, 0.2),),
    view=(("VIEW", -4.3, -2.3, 4.1, 0.2),),
    prepare=(("LOAD", -3.85, -5.0, 3.85, -2.4), ("PREPARE", -6.5, -1.4, 6.5, 1.1)),
).items():
    x, y = KEYSM[k]
    for t, a, b, c, d in ws:
        say(t, [x + a, y + b, x + c, y + d], "#f0f0f0", level=4.03, piece=f"mixer.{k}")
for k in ("phones_l", "phones_r"):
    x, y = KEYSM[k]
    sign(
        "headphones",
        phones(x - 2.7, y - 3.86, x + 2.7, y + 1.64),
        color="#f0f0f0",
        level=4.03,
        piece=f'mixer.phones_{"a" if k[-1] == "l" else "b"}',
    )
Y0 = [147.2, 150.62, 153.75, 156.9, 160.0, 163.12, 166.22, 169.7, 173.1, 176.25, 179.4, 182.57, 185.67, 188.77, 192.22]
xr = lambda y: 204.25 - (y - 147.2) * 4.0 / 45.02
major = lambda i: i in (0, 7, 14)
for big in (True, False):
    lines(
        [q for i, y in enumerate(Y0) if major(i) == big for q in ([183.94, y, 191.5, y], [194.25, y, round(xr(y), 2), y])],
        1.05 if big else 0.5,
        **mx,
    )
    lines(
        [q for i, y in enumerate(Y0) if major(i) == big for q in ([round(455 - xr(y), 2), y, 260.8, y], [263.5, y, 270.6, y])],
        1.05 if big else 0.5,
        **mx,
    )
XF = [208.42, 211.35, 214.02, 216.65, 219.25, 221.88, 224.5, 227.5, 230.4, 233.05, 235.65, 238.3, 240.92, 243.55, 246.48]
for big in (True, False):
    lines(
        [
            q
            for i, x in enumerate(XF)
            if major(i) == big
            for q in ([x, 205.62 if big else 207.12, x, 216.4], [x, 219.1, x, 230.72 if big else 229.22])
        ],
        1.0 if big else 0.5,
        **mx,
    )
lines(
    [[217.2, y, 220.5, y] for y in (150.6, 156.62)]
    + [[225.85, y, 229.2, y] for y in (150.6, 156.62)]
    + [[234.5, y, 237.85, y] for y in (150.6, 156.62)]
    + [[214.4, 152.3, 214.4, 154.95], [240.55, 152.3, 240.55, 154.95]],
    0.55,
    **mx,
)
tag("PANEL", [209.0, 198.3, 224.19, 202.55], [212.0, 199.35, 221.2, 201.6], **mx)
tag("AREA", [230.18, 198.3, 245.99, 202.55], [234.15, 199.35, 242.0, 201.6], **mx)
sign("headphones", phones(187.56, 235.88, 192.94, 241.44), **mx)
# figures of the display: placed prints that lie 15.6 above the deck
for cx in (JX, JR):
    for t, x, y, w, h in (
        ("1", 0, -17.3, 0.5, 1.5),
        ("1/2", 0, 17.3, 2.9, 1.3),
        ("1/4", 16.2, 0, 3.0, 1.3),
        ("3/4", -16.2, 0, 3.2, 1.3),
    ):
        say(t, [cx + x - w / 2, JY + y - h / 2, cx + x + w / 2, JY + y + h / 2], "#e6e6e6", level=15.62)
    P.brand([cx - 8.7, JY - 8.7, cx + 8.7, JY + 8.7], "FLAT", "maker emblem in the middle of the display")
# front, rear, ends: x as on the top, heights above the desk
fz = lambda x0, z0, x1, z1: [x0, round(Z(z0), 2), x1, round(Z(z1), 2)]
for t, b in (("CUE", (213.5, -21.1, 220.6, -18.2)), ("MIX", (236.0, -21.1, 241.9, -18.2))):
    say(
        t,
        fz(*b),
        "#f0f0f0",
        "FRONT+R_ANGLE",
        face="front",
        level=-10.6,
        piece=f"front.{t.lower()}",
        note="letters stand on the key; capitals on the retail unit",
    )
lines(
    [
        fz(159.6, -14.5, 163.7, -14.5),
        fz(182.3, -14.5, 187.4, -14.5),
        fz(295.7 - 5.2, -14.4, 295.1, -14.4),
        fz(223.7, -20.05, 231.4, -20.05),
    ],
    0.7,
    src="FRONT",
    face="front",
    level=-12.5,
)
path(
    [
        [193.8, Z(-14.5)],
        [200.4, Z(-14.5)],
        [201.1, Z(-14.8)],
        [201.4, Z(-15.5)],
        [201.4, Z(-19.1)],
        [201.7, Z(-19.8)],
        [202.4, Z(-20.05)],
        [209.9, Z(-20.05)],
    ],
    0.7,
    src="FRONT",
    face="front",
    level=-12.5,
)
hp = phones(187.5, 0, 193.1, 5.7)
sign("headphones", [[[x, Z(-18.8 - y)] for x, y in q] for q in hp], "FRONT", face="front", level=-12.5)
sign(
    "microphone",
    [
        [[299.4, Z(-27.0)], [302.6, Z(-24.6)], [303.7, Z(-25.8)], [300.1, Z(-27.8)]],
        [[302.4, Z(-24.7)], [303.2, Z(-23.6)], [304.5, Z(-23.4)], [305.2, Z(-24.3)], [304.9, Z(-25.5)], [303.7, Z(-26.0)]],
    ],
    "FRONT",
    face="front",
    level=-12.5,
    line_mm=0.4,
)
P.brand(fz(39.4, -19.5, 84.0, -8.6), "R_ANGLE", "partner logo on the left deck front, large as on the retail unit", face="front")
P.brand(fz(366.5, -25.5, 412.5, -4.0), "R_ANGLE", "maker logo on the right deck front", face="front")
say("AUX IN", fz(284.3, -10.0, 293.9, -7.5), src="R_REAR", face="rear")
say("BOOTH", fz(252.8, -7.1, 263.0, -4.8), src="R_REAR", face="rear")
say("MASTER", fz(192.3, -7.8, 204.4, -5.3), src="R_REAR", face="rear")
path([[273.2, Z(-10.4)], [273.2, Z(-7.6)], [272.9, Z(-7.1)], [272.3, Z(-6.9)], [264.0, Z(-6.9)]], 0.6, src="R_REAR", face="rear")
path([[251.7, Z(-6.9)], [242.95, Z(-6.9)]], 0.6, src="R_REAR", face="rear")
path([[212.7, Z(-10.4)], [212.7, Z(-8.0)], [212.4, Z(-7.5)], [211.8, Z(-7.3)], [205.4, Z(-7.3)]], 0.6, src="R_REAR", face="rear")
path([[191.2, Z(-7.3)], [184.7, Z(-7.3)], [184.1, Z(-7.5)], [183.8, Z(-8.0)], [183.8, Z(-10.9)]], 0.6, src="R_REAR", face="rear")
say("DC IN", fz(133.0, -16.2, 140.7, -13.9), src="R_REAR", face="rear")
say("7.5V \u2013 1A", fz(128.0, -19.6, 140.7, -17.3), src="R_REAR", face="rear")
circ = lambda x, z, r: [
    [round(x + r * math.cos(math.radians(a)), 2), round(Z(z) + r * math.sin(math.radians(a)), 2)] for a in range(0, 361, 30)
]
for x in (139.3, 131.5):
    path(circ(x, -22.1, 1.25), 0.45, src="R_REAR", face="rear", note="polarity sign: minus outside, plus in the middle")
path(circ(135.4, -22.1, 1.25)[2:12], 0.5, src="R_REAR", face="rear")
lines(
    [
        fz(138.0, -22.1, 136.7, -22.1),
        fz(135.4, -22.1, 132.8, -22.1),
        fz(139.9, -22.1, 138.7, -22.1),
        fz(132.1, -22.1, 130.9, -22.1),
        fz(131.5, -22.7, 131.5, -21.5),
    ],
    0.4,
    src="R_REAR",
    face="rear",
)
lines(
    [
        fz(168.3, -8.1, 162.9, -8.1),
        fz(166.9, -8.1, 165.2, -6.9),
        fz(165.2, -6.9, 164.3, -6.9),
        fz(166.0, -8.1, 164.6, -9.3),
        fz(164.6, -9.3, 163.7, -9.3),
    ],
    0.4,
    src="R_REAR",
    face="rear",
    note="USB sign, above the socket",
)
P.print(
    "printed_dots",
    fz(162.4, -9.6, 168.7, -6.6),
    "R_REAR",
    points=[[167.9, Z(-8.1)], [164.0, Z(-6.9)], [163.6, Z(-9.3)]],
    dot_mm=1.0,
    color=WHITE,
    face="rear",
)
P.brand(fz(376.5, -26.8, 420.0, -5.0), "R_REAR", "maker logo", face="rear")
P.brand(fz(16.0, -25.0, 109.5, -13.5), "R_REAR", "maker product logo", face="rear")
P.brand([101.5, Z(-26.0), 149.0, Z(-3.0)], "ANGLE", "maker logo on the left end", face="left")
P.brand(
    [104, Z(-26.0), 153, Z(-3.0)],
    "R_CORNER",
    "maker logo on the right end; its place along the wall is read by eye",
    face="right",
)
P.brand([213.8, 31.8, 241.2, 45.2], "FLAT", "maker logo", **mx)
P.brand([204.8, 48.9, 249.6, 65.9], "FLAT", "maker product logo in two lines", **mx)
P.brand([348.5, 237.9, 376.5, 245.3], "FLAT", "partner logo in front of the right CUE and PLAY keys")

# ---- proof ---------------------------------------------------------------------------------------------------------------
P.camera_file("ANGLE", "work/cam-A.json", note="Half of 1247 matched patches solved the camera, the other half tests it.")
P.camera_file(
    "FLAT",
    "work/cam-T.json",
    note="Looks straight down from 521 mm above the deck face: strong perspective, so nothing above the deck may be scaled flat.",
)
P.camera_file("FRONT", "work/cam-F.json", note="Solved on the raised dots of the jog wheels; tested on case edges.")
P.camera_file(
    "REAR", "work/cam-R.json", note="As the front; the lower edge of the case reads 0.4 mm lower than on the other renders."
)
for a, b in (("R_ANGLE", "B1"), ("R_FRONT", "B2"), ("R_REAR", "B3"), ("R_TOP", "B4")):
    P.camera_file(
        a,
        f"work/cam-{b}.json",
        note="Photo of a retail unit, no lens correction. Focal length and crop come from the camera data in the file, the height from the round jog plates; with a lens term the test marks read 0.19 to 0.29 mm.",
    )
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "FLAT",
        "work/flat.json",
        note="This render has strong perspective (camera 521 mm above the deck), so tall pieces show further out than their foot; the tool lays the layout flat and knows nothing of that.",
    )
P.gaps = [
    "Mains adapter and USB cable: seen on one photo only, sizes by eye; they are not shown in the normal view.",
    "Total height is not published anywhere that we could open. It is measured: desk to deck face 36.75, to the mixer face 38.75, to the top of the browser knob 58.25 mm, each +-0.4.",
    "Published depth 25.4 cm is a rounded 10 inch; all pictures give 255.7 mm.",
    "No picture of the bottom was found: screws, vents, label, the shape of the feet from below and their distance from the front and rear edge are open. The feet show only as silhouettes on the level renders; the two middle feet are read from the same silhouettes.",
    "No picture of the inside was found.",
    "No picture looks straight at the left or right end: the left end is laid flat from the solved three-quarter render, the right end is seen on one close-up only. The place of its lettering along the wall is by eye.",
    "The maker renders show an earlier state: the USB and power sockets sit about 4 mm higher, the knobs are 1 mm taller with a wider skirt, the power lettering says 5V and front and rear words are in small letters. The packet follows the retail unit of the bonedo review.",
    "The display lies level with the jog plate on the renders and about 1.9 mm deeper on the retail unit; 15.6 mm above the deck is where its lights seem to lie, the glass over them may lift them a little.",
    "Pad height 1.3 mm +-0.4: the pictures disagree a little.",
    "Lower wall edge, sockets and keys of the front and rear wall read 0.3 to 0.6 mm lower on the retail photos than on the level renders; inside the tolerance, the renders are used except for USB, power and the retail words.",
    "Colour of the light under the clear tabs: off on every photo.",
    "Manuals: the maker support site, serato.com downloads and juno.co.uk turned the tool away; the links are kept. No spare part pages for this unit.",
    "Searched for used units: 17 shops with the search tool (it timed out twice), Long & McQuade (2 photos used), Reverb and eBay seen only as search results.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller with a brushed black top, tall turntable-like jog wheels with chrome dots and silver plates, and a round light display in the middle of each wheel.",
    start_from="The DJControl Mix or Inpulse packets share no shape with it; take RCA, USB-B, 3.5 mm and 6.35 mm sockets from the shared parts, and the platter dots recipe from the PLX-500.",
    new_shapes=[
        "Jog wheel: black cone between two chrome rings, four rows of 60 chrome dots, brushed plate with a 68 mm round window.",
        "Jog display in pieces of its own: black bevel ring, clear glass, printed face, ring of 32 blue blocks, ring of 16 white arcs.",
        "Clear half-round light tab that breaks through the collar beside each wheel.",
        "Mixer face raised 2 mm with soft S-shaped shoulders.",
        "Front wall set back 12.5 mm under the mixer with slanted sides.",
        "Barrel-shaped browser knob with a mirror chrome cap.",
    ],
)
P.play = [
    "Jog: touch the plate to scratch (VINYL lit), turn the rim to nudge. The blue ring turns with the record, the white ring shows the place in the track.",
    "FX key: switches the four keys between effects and loops; KEY-LOCK keeps the pitch, with SHIFT it is slip mode.",
    "FX1 to FX3 / LOOP X 1/2, ON, X 2 and AIR FX: effects or loops. DRY / WET knob: amount or loop size. MULTI FX: one or several effects.",
    "AIR CONTROL: hold a hand up to 20 cm above the window to play the effect; six lights show its height. AIR FX must be on.",
    "SHIFT, SYNC, CUE, PLAY / PAUSE: transport. Blue words are the second use with SHIFT.",
    "MODE: chooses cues 1-4, samples, cues 5-8 or the sample bank for the four pads.",
    "TEMPO fader: speed.",
    "TREBLE, MEDIUM, BASS, volume faders, crossfader, headphone keys: mixer. LOAD A and B load the track, BROWSER turns through the library.",
    "VINYL, MIC, VIEW, LOAD PREPARE: scratch mode, microphone, view of the software, prepare list.",
    "Front: headphone volume with CUE and MIX, microphone volume. Rear: booth volume.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
