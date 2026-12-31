"""Hercules DJControl Inpulse 200 MK3 packet.
Run:  MEASURE_KIT=<kit folder> python tools/packet.py [out folder]     (needs the private raw folder, see sources.json)

How to read or copy this file (a sibling such as the Inpulse 200 of 2018 only needs new numbers in the tables):
  1 SOURCES   2 READING (how a number was read) and SHAPES (helpers for profile.solids, words: SHAPES.md of the kit)   3 BODY AND CASE PIECES
  4 JOG   5 KNOBS   6 KEYS AND PADS   7 SLIDERS   8 LAMPS
  9 REAR, FRONT, CABLE   10 PLACES (one table for a deck, one for a mixer channel)   11 PRINTING   12 PROOF AND WORDS
Places: x from the left, y from the rear edge of the top face, both in mm; heights z count from the top face unless a line says "desk".
The right deck is the left deck moved by DECK mm, channel 2 is channel 1 moved by CHANNEL mm: the same mouldings, not mirrored."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "hercules-djcontrol-inpulse-200-mk3"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1 SOURCES ---------------------------------------------------------------------------------------------------------------
SERATO = {  # studio pictures of the maker on the Serato hardware page, 1800 px
    "FLAT": ("top-down-flat", "straight-on top view"),
    "HIGH": ("top-down-angle", "high view from the front"),
    "RIGHT": ("top-left-angle", "front and right end"),
    "LEFT": ("top-right-angle", "front and left end"),
    "FRONT": ("front", "straight front view"),
    "REAR": ("back", "straight rear view"),
    "BLACK": ("hero", "top view on black"),
}
for k, (f, what) in SERATO.items():
    P.source(k, f"sera_{f}-xl.jpg", title=f"Studio picture, {what}, 1800 px", tag="photo", tol=0.2)
THOMANN = {  # shop photos of a real unit, 800 px
    "U_LEFT": (20994476, "front and left end"),
    "U_RIGHT": (20994481, "front and right end"),
    "U_LOW": (20994486, "low from the front left"),
    "U_END": (20994491, "right end"),
    "U_SOCKETS": (20994496, "rear close up: RCA pair and cable boot"),
    "U_DECK": (20994506, "right deck close up"),
    "U_MIXER": (20994511, "mixer close up"),
    "U_TOP": (20994516, "top view"),
    "U_BOTTOM": (20994521, "underside"),
    "U_REAR": (20994526, "straight rear"),
    "U_PLUG": (20994531, "USB-C plug and cable"),
    "U_HIGHFRONT": (20994536, "high from the front"),
    "U_HIGHREAR": (20994541, "high from the rear"),
    "C_FADER": (21625853, "crossfader cap close up"),
    "C_KEYS": (21625858, "loop, stem and shift keys close up"),
    "C_GUIDE": (21625863, "beatmatch guide key close up"),
}
for k, (n, what) in THOMANN.items():
    P.source(k, f"static-thomann_{n}_800.jpg", title=f"Photo of a real unit: {what}", tag="photo", tol=0.6)
N = "_Hercules_DJControl_200_MK3_Test_Review-1024x614"
T = "Hercules-DJControl-Inpulse-200-MK3-DJ-Controller"
REVIEW = {  # photos of a second real unit from a printed test: 1024 px, B_TITLE 2032 px; lights off unless the text says lit
    "B_REAR": ("01" + N, "rear wall from above, boot, braided cable with its ferrite core"),
    "B_SET": ("04" + N, "from above, with the coiled cable"),
    "B_FADERS": ("05" + N, "mixer and right deck close up: keys, pads and arrows switched off"),
    "B_JOG": ("06" + N, "left jog, SEARCH band, LOAD key and EQ knobs"),
    "B_BOX": ("08" + N, "in its box: whole cable with ferrite core and plug"),
    "B_ANGLE": ("09" + N, "front and left end"),
    "B_TOP": ("12" + N, "from above, everything lit"),
    "B_KNOBS": ("13" + N, "knobs close up"),
    "B_PADS": ("Effektpads__" + T + "-Test-1024x614", "pads, transport keys and tempo tray, lit"),
    "B_BROWSE": ("Encoder_" + T + "-Test-1024x614", "browser knob with a red ring"),
    "B_DARK": ("IMG_5361-1024x614", "right deck, lit, one red arrow on"),
    "B_TEMPO": ("Pitch_" + T + "-Test-1024x614", "tempo tray and volume fader, stem in its slot"),
    "B_TITLE": (T + "-Test", "from above, lit"),
}
for k, (f, what) in REVIEW.items():
    P.source(k, f"bonedo_{f}.jpg", title=f"Test photo of a second real unit: {what}", tag="photo", tol=0.4)
for k, f, what in (
    ("R_FRONT", "", "front and left end, 2032 px"),
    ("R_REAR", "-1-1024x614", "rear"),
    ("R_TOP", "2-1024x614", "top"),
):
    P.source(k, f"bonedo_{T}-ist-da{f}.jpg", title=f"Launch picture of the maker: {what}", tag="photo", tol=0.6)
UM = "manual/DJControl_Inpulse_200_MK3_User_Manual_-_21_Languages.pdf"
LEAF = "manual/DJControl_Inpulse_200_MK3_Instruction_Manual.pdf"
P.source("L1", LEAF, page=1, title="Quick start leaflet: front and rear line drawings", tag="drw", tol=0.6)
P.source("L2", LEAF, page=2, title="Quick start leaflet: top line drawing", tag="drw", tol=0.6)
for n, what in (
    (7, "specifications"),
    (8, "overview"),
    (9, "SHIFT and SYNC"),
    (10, "CUE"),
    (11, "PLAY / PAUSE"),
    (12, "tempo fader"),
    (14, "loop and stems"),
    (15, "jog wheel and beat align arrows"),
    (19, "pads and modes"),
    (20, "LOAD and browser"),
    (21, "lit ring and ASSIST./PREP."),
    (22, "HIGH / GAIN, MID, LOW, FILTER"),
    (23, "MASTER, HEADPHONES and monitoring keys"),
    (24, "BEATMATCH GUIDE"),
    (25, "tempo arrows"),
    (26, "beat align arrows"),
    (27, "volume faders and crossfader"),
    (28, "connectors"),
):
    P.source(f"M{n}", UM, page=n, title=f"User manual, PDF page {n}: {what}")
P.source(
    "SIB",
    "hercules_img1.jpg",
    title="Sibling Inpulse 200 MK2, top view (same shell size; for comparison only)",
    tag="photo",
    tol=0.3,
)
P.source(
    "SIB_F",
    "hercules_img5.jpg",
    title="Sibling Inpulse 200 MK2, straight front, 8940 px (for comparison only)",
    tag="photo",
    tol=0.1,
)
P.source(
    "SHOP",
    url="https://shop.hercules.com/en_ie/djcontrol-inpulse-200-mk3.html",
    title="Maker shop: sizes, weight, features",
    kind="page",
)
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/hercules-djcontrol-inpulse-200-mk3-dj-controller-test-2/",
    title="Test at bonedo: jog wheel diameter",
    kind="page",
)
P.source(
    "XFADER",
    url="https://wearecrossfader.co.uk/blog/hercules-inpulse-200-mk3/",
    title="Crossfader review: jog size and features",
    kind="page",
)

# ---- 2 READING: v = value, how = where on the picture, tol = +- mm --------------------------------------------------------------
flat = lambda v, how=None, tol=0.2: photo(v, "FLAT", how, tol)  # laid flat, 14.8 px for each mm
tri = lambda v, how=None, tol=0.25: photo(
    v, "HIGH+RIGHT+LEFT", how, tol
)  # the same edge seen by three solved cameras (test error 0.13 mm)
front = lambda v, how=None, tol=0.2: photo(v, "FRONT", how, tol)  # side outline on the straight front picture
rear = lambda v, how=None, tol=0.35: photo(v, "REAR", how, tol)  # side outline or place on the straight rear picture
under = lambda v, how=None, tol=0.6: photo(v, "U_BOTTOM", how, tol)  # underside photo laid flat to the base size
UNITS = "B_ANGLE+B_TOP+B_TITLE+B_FADERS+B_KNOBS"
unit = lambda v, how=None, tol=0.25: photo(v, UNITS, how, tol)  # read on photos of a real unit, laid flat with solved cameras
DECK, CHANNEL = 211.55, 73.0
WHITE, DARK, KEYTOP = "#f6f7f5", "#0e0e10", "#050409"


# SHAPES: profile.solids lists shapes that together make one piece; cut = taken away from all that stand before it
def soft(r, h):
    """soft top edge: [how far the side moves in, height] along a quarter round that ends at height h"""
    return [
        [round(r * (1 - math.cos(a)), 3), round(h - r + r * math.sin(a), 3)] for a in (0, math.pi / 6, math.pi / 3, math.pi / 2)
    ]


def circle(x, y, dia, n=32):
    return [
        [round(x + dia / 2 * math.sin(2 * math.pi * i / n), 3), round(y - dia / 2 * math.cos(2 * math.pi * i / n), 3)]
        for i in range(n)
    ]


def ring(r0, r1, z0, z1):
    return [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]  # turned outline with a hole


def flutes(n, foot, top, wide_deg, deep):
    """n hollow grooves down the side of a knob, cut with leaning round bars; foot, top = [radius, height] of the side; a rib stays at the rear"""
    (r0, z0), (r1, z1), mid, half = foot, top, (foot[0] + top[0]) / 2, math.radians(wide_deg / 2)
    chord, sag = mid * math.sin(half), deep - mid * (1 - math.cos(half))
    bar = (chord**2 + sag**2) / (2 * sag)
    far = r0 - deep + bar
    return [
        dict(
            cyl=[round(2 * bar, 2), round(math.hypot(r0 - r1, z1 - z0), 2)],
            at=[round(far * math.sin(a), 3), round(-far * math.cos(a), 3), z0],
            axis=[round((r1 - r0) * math.sin(a), 4), round((r0 - r1) * math.cos(a), 4), round(z1 - z0, 3)],
            cut=True,
        )
        for a in [2 * math.pi * (i + 0.5) / n for i in range(n)]
    ]


def line_over(way, wide, colour, up=0.04, deep=0.4, turn=-90, **k):
    """a coloured line in a surface: way = [[distance from the middle, height], ...] along the outline; turn -90 = from the middle to the rear"""

    def moved(by):
        out = []
        for i, (x, z) in enumerate(way):
            (x0, z0), (x1, z1) = way[max(i - 1, 0)], way[min(i + 1, len(way) - 1)]
            n = math.hypot(x1 - x0, z1 - z0)
            out.append([round(x - (z1 - z0) / n * by, 3), round(z + (x1 - x0) / n * by, 3)])
        return out

    return dict(pts=moved(up) + moved(-deep)[::-1], d=wide, turn=turn, colour=colour, **k)


# ---- 3 BODY AND CASE PIECES -----------------------------------------------------------------------------------------------------
W = photo(
    317.57,
    "FLAT+SIB",
    "outer edge of the top face; same shell size as the sibling, proved by the base width: 320.3 measured, 320 published",
    0.35,
)
D = photo(189.68, "FLAT+SIB", "outer edge of the top face, rear to front", 0.35)
H = photo(26.7, "FRONT+REAR", "desk to the top face", 0.3)
FOOT = photo(2.1, "FRONT+REAR", "gap between desk and base", 0.2)
BASE_X, BASE_Y = 158.785, 96.15  # centre of the base, seen from above
P.identity = dict(
    brand="Hercules",
    model="DJControl Inpulse 200 MK3",
    maker="Guillemot Corporation (Hercules)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=est(2026, "the pages that announce it are from March 2026; the maker gives no date", 1),
    status="current",
    colours=["black (measured)", "white (sold too, no picture could be opened)"],
    naming='Show as "in the style of a 2-channel beginner DJ controller"; never as the maker\'s product.',
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=tri(3.2, "round corner with the same area as the 45 degree bevels (2.7 rear, 1.5 front)", 1.0),
    published=dict(
        width_mm=pub(320, "SHOP"),
        depth_mm=pub(195, "SHOP"),
        height_mm=pub(49, "SHOP", "nothing on the unit reaches it, see gaps"),
        weight_kg=pub(0.9, "SHOP"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        base_width_mm=tri(320.3, "lower edge: 320.55 at the front, 320.16 at the rear", 0.3),
        base_depth_mm=photo(
            194.9, "FLAT+HIGH+RIGHT+LEFT", "lower edge: 194.5 from straight above, 195.2 on the three angled pictures", 0.4
        ),
        base_starts_left_of_top_face_mm=tri(1.2, "the ends lean outward to the desk", 0.3),
        base_starts_behind_top_face_mm=tri(1.3, "the rear wall leans outward to the desk", 0.3),
        highest_point_above_desk_mm=tri(43.5, "top of the filter and browse knobs", 0.4),
    ),
    feet=dict(count=4, dia_mm=12.3, centres_mm=[[22.3, 18.1], [295.1, 18.1], [20.7, 169.5], [296.8, 169.5]]),
    engine=dict(
        body_color="#1c1c1e",
        face_color="#1a1b1d",
        top_color="#1d1d1f",
        legend_color=WHITE,
        legend_dim_color="#b9b9b9",
        top_roughness=0.62,
        body_roughness=0.7,
        top_metalness=0.0,
        profile_yz=[[-1.3, 2.1], [0, 24.97], [1.65, 26.7], [188.48, 26.7], [189.68, 25.9], [193.6, 2.1]],
        edge_round_mm=0.5,
    ),
    seams=[
        dict(x=107.7, y0=1.4, y1=183.6, w=1.0),
        dict(x=209.85, y0=1.4, y1=183.6, w=1.1),
        dict(x=136.95, y0=1.4, y1=84.0, w=1.1),
        dict(x=180.25, y0=1.4, y1=84.0, w=1.5),
    ],
)

SHELL_XZ = [
    [0.4, 2.1],
    [0.1, 2.2],
    [0, 2.5],
    [1.2, 25.5],
    [2.95, 26.7],
    [317.05, 26.7],
    [318.8, 25.5],
    [320.0, 2.5],
    [319.9, 2.2],
    [319.6, 2.1],
]
SHELL_YZ = [
    [0.4, 2.1],
    [0.1, 2.2],
    [0, 2.5],
    [1.3, 24.97],
    [2.95, 26.7],
    [189.78, 26.7],
    [190.98, 25.9],
    [194.9, 2.5],
    [194.8, 2.2],
    [194.5, 2.1],
]
from_mid = lambda pts, mid: [[round(p - mid, 2), z] for p, z in pts]
corner = lambda cut: round(
    (257.45 - cut) / math.sqrt(2), 2
)  # 257.45 = half width + half depth of the base; cut = what is missing at a corner, x + y
CORNERS = [
    [-corner(2.7), 2],
    [-corner(5.2), 25.3],
    [-corner(7.6), 26.8],
    [corner(9.0), 26.8],
    [corner(6.6), 25.3],
    [corner(1.5), 2],
]  # seen along a diagonal, rear corner first
PANEL_X, PANEL_Z = 167.9, 9.03  # middle of the socket panel in the rear wall
RCA = dict(r=175.5, l=160.6)
SCREWS = (
    (112.1, 18.4),
    (205.0, 18.4),
    (9.9, 93.45),
    (112.15, 93.45),
    (205.05, 93.4),
    (307.5, 93.35),
    (52.65, 163.0),
    (264.6, 162.95),
    (128.95, 171.6),
    (188.35, 171.55),
)  # middle of each screw in the underside


def under_outline(w, d, step):
    """opening for the bottom plate and the plate itself: corners cut, front edge set back between x 104 and 215"""
    a, b, l, r = w / 2, d / 2, 104 - 158.9, 215 - 158.9
    return [
        [-a + 2, -b],
        [a - 2, -b],
        [a, -b + 2],
        [a, b - 1.5],
        [a - 1.5, b],
        [r, b],
        [r, b - step],
        [l, b - step],
        [l, b],
        [-a + 1.5, b],
        [-a, b - 1.5],
        [-a, -b + 2],
    ]


SHELL_SOLIDS = [
    dict(
        pts=from_mid(SHELL_XZ, 160),
        d=240,
        within=[
            dict(pts=from_mid(SHELL_YZ, 97.45), d=360, turn=90),
            dict(pts=CORNERS, d=500, turn=45),
            dict(pts=[[-u, z] for u, z in CORNERS[::-1]], d=500, turn=-45),
        ],
    ),
    dict(
        inset=[[2.75, 0], [0, 0.55], [0, 6]], w=116.5, d=60, r=0, at=[0.77, 94.95, 14.4], axis=[0, 0.9855, 0.1694], cut=True
    ),  # middle of the front wall, soft steps
    dict(
        inset=[[2.75, 0], [0, 0.305], [0, 3]], w=116.5, d=60, r=0, at=[0.77, 92.18, 26.04], axis=[0, 0.5547, 0.8321], cut=True
    ),  # the same along its upper chamfer
    dict(
        inset=[[0, 0], [0, 40]], w=314.07, d=186.4, r=3.2, at=[0, -1.31, 4.1], cut=True
    ),  # room inside, open to the top for the deck face
    dict(xy=under_outline(316.5, 192.6, 0.65), h=3, at=[0.115, 0.1, 1.1], cut=True),  # opening for the bottom plate
    dict(
        pts=[
            [round(x - 158.785, 2), z]
            for x, z in (
                (153.9, 1),
                (154.46, 16.4),
                (165.2, 16.4),
                (165.2, 13.3),
                (170.5, 13.3),
                (170.5, 16.4),
                (181.39, 16.4),
                (182.0, 1),
            )
        ],
        d=12,
        at=[0, -97.45, 0],
        cut=True,
    ),  # socket panel; a tongue with the screw stays
    *[dict(cyl=[9.0, 12], at=[round(x - 158.785, 2), -91.45, 16.7], axis=[0, -1, 0], cut=True) for x in RCA.values()],
    dict(cyl=[6.5, 14], at=[round(205.9 - 158.785, 2), 85, 15.3], axis=[0, 1, 0], cut=True),
]  # headphone socket
P.part(
    "shell",
    "Shell: walls and deck face, one moulding",
    "chassis",
    dict(
        w=pub(320, "SHOP", "320.3 +-0.3 measured on four pictures"),
        d=photo(194.9, "FLAT+HIGH+RIGHT+LEFT", "base, rear to front", 0.4),
        h=H - FOOT,
    ),
    dims=dict(
        lean_ends=tri(
            1.2, "each end leans out by this much from the top edge to the base; the pictures scatter by 0.8 to either side", 0.6
        ),
        lean_rear=tri(1.3, "3.25 degrees", 0.3),
        lean_front=photo(3.9, "FLAT+HIGH+RIGHT+LEFT", "about 9.7 degrees", 0.4),
        chamfer_front_run=flat(1.2),
        chamfer_front_drop=front(0.8, "0.57 at the middle", 0.2),
        chamfer_rear_run=flat(1.65),
        chamfer_rear_drop=rear(1.73),
        chamfer_end_run=flat(1.75),
        chamfer_end_drop=front(1.2, tol=0.3),
        corner_bevel_rear=flat(2.7, "45 degree bevel", 0.3),
        corner_bevel_front=flat(1.5, "45 degree bevel", 0.3),
        bottom_edge_r=photo(0.4, "FRONT+REAR+B_ANGLE", "nearly sharp lower edge", 0.3),
        front_middle_x0=front(104.0, "the middle of the front wall starts; the step runs from 101.3 to 106.9", 1),
        front_middle_x1=front(215.0, "it ends; the step runs from 212.5 to 217.8", 1),
        front_middle_set_back=photo(
            0.55,
            "FLAT+HIGH+RIGHT+LEFT",
            "the same from top to bottom: .5 at the upper edge, .56 at the printing, .55 at the lower edge",
            0.2,
        ),
        front_hollow_depth=est(1.0, "the sweep under the crease only shows as a shade", 0.7),
        rim_width_front_rear=under(1.4, "edge of the shell round the bottom plate", 0.4),
        rim_width_ends=under(2.0, "edge of the shell round the bottom plate", 0.4),
        floor_opening_w=under(316.5, "opening for the bottom plate"),
        floor_opening_d=under(192.6, "opening for the bottom plate"),
        pocket_w=flat(314.07, "modelling cut only: the deck face is built as its own plate"),
        pocket_d=flat(186.4, "modelling cut only, the same"),
        pocket_depth=est(22.6, "modelling cut only: the shell is hollow down to the bottom plate", 1),
    ),
    profile=dict(
        kind="solids",
        front_outline=SHELL_XZ,
        side_outline=SHELL_YZ,
        what="front_outline: [x from the left end of the base, height above the desk]; side_outline: [y from the rear edge of the base (1.3 behind the top face), height]. solids: the body is what both outlines and the two diagonal outlines (45 degree corners) share; then the set-back middle of the front wall, the room inside and the openings are cut out. x and y count from the middle of the base, z from the desk",
        solids=SHELL_SOLIDS,
        c="photo",
        src="FRONT+REAR+HIGH+RIGHT+LEFT",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1c1c1e",
    finish="matt black with a fine, dense grain",
    detail=[
        "Walls and deck face are one moulding: there is no joint round the top. Only the underside is a separate plate.",
        "All four walls lean outward to the desk; the top edge carries a chamfer on every side, widest at the rear and the ends.",
        "The front wall has a set-back middle section between x 104 and 215 with a soft step on both sides (103 to 107 and 212 to 218).",
        "A crease sweeps from each front corner down to the middle section; below it the wall is slightly hollow. See front_wall in dossier.json for its points.",
        "Vertical corners are cut at 45 degrees (2.7 mm at the rear, 1.5 mm at the front) and softly rounded.",
    ],
    refs=[
        ("FRONT", "front wall, crease and middle section"),
        ("REAR", "rear wall and both ends of it"),
        ("RIGHT", "right end"),
        ("LEFT", "left end"),
        ("U_LOW", "crease under a low camera"),
        ("L1", "front and rear line drawings"),
    ],
    build=[
        "Intersect the front outline and the side outline.",
        "Bevel the four vertical edges at 45 degrees, then round the bevels 0.5 mm.",
        "Set the middle of the front wall back and blend it in over about 5 mm on both sides.",
        "Model the crease from its points and hollow the wall below it.",
        "Open the underside for the bottom plate and leave the rim standing.",
        "Cut the opening of the socket panel, two holes of 9 mm for the RCA sockets and one of 6.5 mm for the headphone socket.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside"],
)
P.part(
    "top_cover",
    "Deck face (part of the shell moulding, built as its own plate)",
    "plate",
    dict(
        w=flat(314.07, "flat area between the end chamfers"),
        d=flat(186.4, "flat area between the front and rear chamfers: 186.8, taken 0.4 smaller so that it is centred"),
        h=est(2.0, "usual wall of a moulded cover", 0.7),
    ),
    dims=dict(
        flat_y0=flat(1.65),
        flat_y1=flat(188.48),
        groove_outer_left_x0=flat(107.2),
        groove_outer_left_x1=flat(108.2),
        groove_outer_right_x0=flat(209.3),
        groove_outer_right_x1=flat(210.4),
        groove_outer_y0=flat(1.4, "from the rear chamfer"),
        groove_outer_y1=flat(183.6, "ends in a small round point"),
        groove_inner_left_x0=flat(136.4),
        groove_inner_left_x1=flat(137.5),
        groove_inner_right_x0=flat(179.5),
        groove_inner_right_x1=flat(181.0),
        groove_inner_y1=flat(84.0, "ends at the lower lip of the gloss inlay"),
        groove_depth=est(0.6, "dark line with one bright flank; about half as deep as wide", 0.3),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#1d1d1f",
    finish="matt black, fine grain; the two inlays beside the browser are gloss",
    detail=[
        "Four grooves run from the rear chamfer to the front: two long ones divide deck, mixer, deck; two short ones frame the gloss inlays.",
        "Lettering: small letters in a plain grotesque of the Arial / Helvetica kind, medium weight, white ink. Set each word and stretch it to its measured box (Arial needs 0.82 to 1.08 of its width, 0.96 in the middle). The two deck numbers are bold. Letters on lit keys only look bold because they glow.",
        "The studio light makes the rear half look grey (#5d5d5d); the paint is the same black everywhere.",
    ],
    refs=[
        ("FLAT", "every opening, groove and word"),
        ("BLACK", "grain and gloss"),
        ("U_TOP", "a real unit from above"),
        ("L2", "line drawing of the top"),
    ],
    build=[
        "In the real unit this plate and the shell are one piece: join them after cutting.",
        "Cut one opening for every control from assembly.json.",
        "Cut the four grooves.",
        "Add the grain as a fine bump map.",
    ],
    unknown=["true thickness"],
)
P.part(
    "gloss_inlay",
    "Gloss inlay beside the browser",
    "panel",
    dict(
        w=flat(28.4, "groove to groove"),
        d=flat(82.1, "rear chamfer to the lower lip"),
        h=est(1.0, "thin inlay or a polished field of the moulding; the edge does not show it", 0.5),
    ),
    dims=dict(
        lower_lip_d=flat(0.8, "bright bevelled strip at the front end, y 83.8 to 84.6"),
        below_face=est(0.05, "flush: no step shows on the angled pictures", 0.1),
    ),
    look=dict(type="plate"),
    material="gloss plastic (est)",
    colour="#0c0c0d",
    finish="mirror gloss",
    detail=["Carries LOAD, HIGH, MID and LOW of one channel.", "A bright bevelled strip closes it at the front."],
    refs=[("FLAT", "both inlays with their grooves"), ("U_MIXER", "reflections on the gloss"), ("HIGH", "flush with the deck")],
    build=[
        "Flat plate, flush with the deck.",
        "Cut the openings of the LOAD key and the three knobs through it.",
        "Bevel the front edge and make it bright.",
    ],
    unknown=["whether it is a separate piece or a polished field"],
)
P.part(
    "bottom_plate",
    "Bottom plate",
    "plate",
    dict(w=under(315.5), d=under(191.6), h=est(2.0, "usual wall of a moulded cover", 0.7)),
    dims=dict(
        joint_gap=under(0.5, "dark line all round", 0.3),
        front_middle_set_back=under(0.65, "its front edge follows the middle section of the shell", 0.3),
    ),
    profile=dict(
        kind="plan",
        what="outline and screw holes seen from above, from the middle of the plate",
        xy=under_outline(315.5, 191.6, 0.65),
        holes=[circle(x - 158.9, y - 96.25, 5.25) for x, y in SCREWS],
        h=2.0,
        base="2.1 above the desk",
        c="photo",
        src="U_BOTTOM",
        tol=0.6,
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#232326",
    finish="fine texture, dark grey",
    detail=["Lies flush inside the rim of the shell and is held by ten screws."],
    refs=[("U_BOTTOM", "whole underside with joint, feet, screws and label"), ("U_LOW", "lower edge of the shell")],
    build=[
        "Flat plate that follows the opening of the shell with a 0.5 mm joint.",
        "Ten round recesses for the screws, four feet, one label.",
    ],
    unknown=["thickness", "ribs inside"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=under(12.3, "at the base", 0.4), h=FOOT),
    dims=dict(bottom_dia=under(10.9, "flat face on the desk", 0.4)),
    profile=dict(
        kind="revolve",
        rz=[[5.45, 0], [5.95, 0.2], [6.15, 0.7], [6.15, 2.1]],
        base="desk",
        c="photo",
        src="U_BOTTOM+FRONT",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#101011",
    finish="matt",
    detail=["Round pad with a soft lower edge."],
    refs=[("U_BOTTOM", "four feet"), ("FRONT", "height of the feet")],
    build=["Lathe the outline."],
)


def PAN_HEAD(dia, h):
    r = dia / 2
    return dict(
        kind="solids",
        base="seat of the head",
        c="est",
        src="U_BOTTOM",
        tol=0.3,
        rz=[[r - 0.1, 0], [r, 0.3 * h], [0.86 * r, 0.72 * h], [0.5 * r, 0.94 * h], [0, h]],
        solids=[
            dict(rz=[[r - 0.1, 0], [r, 0.3 * h], [0.86 * r, 0.72 * h], [0.5 * r, 0.94 * h], [0, h]]),
            dict(box=[0.52 * dia, 0.16 * dia, h], at=[0, 0, 0.45 * h], cut=True),
            dict(box=[0.16 * dia, 0.52 * dia, h], at=[0, 0, 0.45 * h], cut=True),
        ],
    )


P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(
        dia=under(
            5.0,
            "the head fills the hole of 5.25; an M2.5 pan head has 4.7 to 5.0 (standard-parts screw_pan_phillips_iso7045)",
            0.4,
        ),
        h=est(2.1, "M2.5 pan head, the same standard", 0.2),
    ),
    dims=dict(recess_dia=under(5.25, "round hole in the plate with the head in it", 0.4)),
    profile=PAN_HEAD(5.0, 2.1),
    look=dict(type="screw"),
    material="steel",
    colour="#3a3b3e",
    finish="black or dark zinc",
    detail=["Cross recess, sunk in a round hole of the bottom plate."],
    standard="screw_pan_phillips_iso7045",
    refs=[("U_BOTTOM", "ten screws"), ("SIB", "same shell family")],
    build=["Use the shared pan head screw, sunk below the plate."],
    unknown=["how deep the holes are", "thread size"],
)
P.part(
    "underside_label",
    "Underside label",
    "label",
    dict(w=under(78.4), d=under(49.3), h=est(0.1, "paper or foil sticker", 0.05)),
    look=dict(type="label"),
    material="foil sticker",
    colour="#e9e9e6",
    finish="matt white",
    detail=["Maker, legal text and bar code: leave it blank."],
    refs=[("U_BOTTOM", "label between the feet"), ("M7", "the specifications it repeats")],
    build=["Plain white sticker, no text."],
)

# ---- 4 JOG ----------------------------------------------------------------------------------------------------------------------
P.part(
    "jog_cone",
    "Jog wheel, faceted cone with its flat rim",
    "jog",
    dict(
        dia=tri(88.7, "foot of the cone", 0.3),
        top_dia=tri(77.2, "rim edge", 0.3),
        h=tri(12.95, "rim edge at 12.9; 12.8 left, 13.1 right", 0.25),
        recess_dia=flat(96.1, "outer edge of the dark well", 0.3),
        hub_dia=flat(41.6, "smooth black centre"),
    ),
    dims=dict(
        opening_dia=flat(96.1, tol=0.3),
        rim_inner_dia=flat(72.4, "the grey band runs from the rim edge to the plate", 0.3),
        plate_recess=est(0.5, "the plate lies level with the band", 0.3),
        facet_repeats=tri(12, "every 30 degrees", 0),
        facet_base_angle_deg=tri(17.5, "a tip at the foot, from the right, clockwise from above", 1.5),
        facet_steep_edge_deg=tri(6, "from the tip this edge climbs nearly straight, 4 to 8 degrees on", 2),
        facet_slant_edge_deg=tri(26.5, "from the tip this edge slants to the rim, 25 to 28 degrees on", 2),
    ),
    look=dict(
        type="jog_wheel",
        style="cone jog_cone_twisted",
        top_finish="grooved",
        top_color="#1a1a1b",
        rim_color="#3b3b3b",
        hub_color="#161617",
        top_ring=dict(inner_dia=70.0, outer_dia=72.4, color="#f2f2f2", lit=False),
        facets=dict(count=24, repeat_deg=30),
    ),
    profile=dict(
        kind="revolve",
        facets=dict(
            what="foot and rim are true circles joined by straight lines. In each 30 degree repeat the lines first fan out from one foot point to the rim between steep_deg and slant_deg: a flat triangle on its tip. Then the foot runs on to the next foot point while the rim runs to its next steep point: a twisted four-sided face. Angles from the right, clockwise from above",
            repeats=12,
            foot_deg=17.5,
            steep_deg=6,
            slant_deg=26.5,
            foot_r=44.35,
            foot_z=0,
            rim_r=38.6,
            rim_z=12.75,
        ),
        rz=[[44.35, 0], [38.6, 12.75], [38.45, 12.95], [36.3, 12.95], [36.3, 12.45], [0, 12.45]],
        base="top face",
        c="photo",
        src="HIGH+RIGHT+LEFT+FRONT",
        tol=0.3,
    ),
    material="plastic, satin metallic paint",
    colour="#2b2b2d",
    finish="satin graphite, metallic: facets run from #151515 in the shade to #999999 in the light",
    detail=[
        "The cone shows 24 faces, 12 repeats of 30 degrees. In each repeat a triangle stands on its tip: tip at the foot of the cone, its two other corners on the rim 6 and 26.5 degrees further on.",
        "Between two triangles lies a twisted four-sided face: a full 30 degrees wide at the foot, about 9.5 degrees at the rim.",
        "Foot and rim stay true circles: the radius of the foot is the same within 0.1 mm at every angle.",
        "Flat grey band (#3b3b3b) between the rim edge and the white ring; a thin bright line marks the edge.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the top plate senses the hand"),
    refs=[
        ("HIGH", "facets of both jogs"),
        ("U_DECK", "facets close up"),
        ("RIGHT", "cone from the side"),
        ("FRONT", "side outline"),
        ("M15", "what it does"),
        ("BONEDO", "tested: 90 mm"),
    ],
    build=[
        "Lathe the outline as a guide.",
        "Join foot circle and rim circle by straight lines as profile.facets tells: fan of lines for a triangle, then twisted face, 12 times. Keep the edges between them sharp.",
        "Drop the plate into the top.",
        "Bevel the rim edge 0.15 mm.",
    ],
    unknown=["what lies under the wheel"],
)
P.part(
    "jog_plate",
    "Jog wheel, top plate",
    "jog",
    dict(dia=flat(72.4, "outer edge of the white ring", 0.3), h=est(0.5, "thin sheet, level with the band", 0.3)),
    dims=dict(
        ring_above_deck=tri(13.0, "white ring: 12.9 left, 13.2 right", 0.2),
        middle_below_ring=tri(0.25, "the centre mark lies lower than the white ring on both decks", 0.1),
        ring_outer_dia=flat(72.4, tol=0.3),
        ring_inner_dia=flat(70.0, tol=0.3),
        groove_field_outer_dia=flat(70.0, tol=0.3),
        groove_field_inner_dia=flat(41.6, tol=0.3),
        centre_ring_outer_dia=flat(9.6, tol=0.15),
        centre_ring_inner_dia=flat(5.5, tol=0.15),
        mark_notch_deg=flat(166, "where the notch points, from the right, clockwise from above, wheel turned by 0", 2),
        mark_notch_tip_r=flat(4.1, "the notch starts at the hole, 24 degrees wide, and ends in a point", 0.2),
        groove_pitch=est(0.55, "fine grooves in bands, like a record; the sibling measured 0.59", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[36.2, 0], [36.2, 0.5], [35.0, 0.5], [34.8, 0.25], [0, 0.25]],
        base="12.5 above the top face",
        c="photo",
        src="HIGH+RIGHT+LEFT",
        tol=0.2,
    ),
    look=dict(type="jog_plate"),
    material="printed plastic sheet (est)",
    colour="#1a1a1b",
    finish="fine record grooves in uneven bands, smooth in the middle",
    detail=[
        "White ring 1.2 mm wide at the edge, not lit: the manual names no lamp there. The field inside it lies 0.25 mm lower.",
        "Groove field like a record, then a smooth black centre 41.6 mm wide.",
        "In the centre a white ring mark; its hole has a pointed notch, 148 degrees after a tip of the facets. It may be a maker emblem: draw a plain ring.",
    ],
    refs=[
        ("FLAT", "plate from above"),
        ("BLACK", "grooves in the light"),
        ("U_TOP", "the same on a real unit"),
        ("U_DECK", "at an angle"),
    ],
    build=["Flat disc with a normal map of concentric grooves.", "White ring, smooth black centre, plain white centre ring."],
    unknown=["thickness"],
)
P.part(
    "jog_well",
    "Dark well round the jog wheel",
    "strip",
    dict(
        dia=flat(96.06, "inside the edge of the hole", 0.3), h=est(2.05, "the ring slopes down 1.5 to 2 mm toward the cone", 0.7)
    ),
    dims=dict(
        slope_inner_dia=flat(90.0, "where the slope ends in the dark gap under the cone", 0.6),
        lip_width=flat(0.5, "thin bright lip at the outer edge", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[48.03, 0], [48.03, 2.05], [47.5, 2.0], [45.0, 0.3], [0, 0.3]],
        base="its own lowest point, 2.05 below the top face",
        c="est",
        how="diameters measured, depth estimated",
        tol=0.7,
    ),
    look=dict(type="recess"),
    material="part of the shell moulding (built as its own dish)",
    colour="#0f0f0f",
    finish="satin black, thin bright lip",
    detail=["The ring between the hole edge and the cone slopes inward and down; it is sunk, not raised."],
    refs=[("FLAT", "dark ring and bright lip"), ("U_DECK", "slope seen at an angle"), ("HIGH", "front half of the well")],
    build=["Lathe the dish and join it to the deck face."],
    unknown=["exact depth"],
)

# ---- 5 KNOBS --------------------------------------------------------------------------------------------------------------------
SHAFT = dict(opening_dia=est(8.0, "hidden under the knob; usual clearance round a 6 mm shaft", 1.5))
TURN = dict(kind="rotate", axis="z", range_deg=flat(280, "first to last scale dot", 4))
SMALL = [[5.3, 2.0], [5.45, 3.0], [5.0, 15.4], [4.95, 15.5], [3.7, 16.4]]


def small_knob(id, name, colour, top, refs):
    """black EQ knob and grey level knob: one shape, two colours; the white core is its own piece"""
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=tri(10.9, "body just above the skirt"),
            h=tri(16.4, "flat top"),
            top_dia=tri(7.4, "flat top"),
            skirt_dia=flat(12.9, "white skirt under it"),
        ),
        dims=dict(
            SHAFT,
            body_dia_top=tri(10.0, "under the shoulder"),
            shoulder_z=tri(15.5),
            pointer_w=flat(0.95, tol=0.1),
            pointer_len=flat(4.1, "from the centre over the edge"),
            pointer_foot_z=tri(3.0, "it runs on down the side to the white skirt"),
            flutes=tri(12, "30 degrees apart, one rib under the pointer", 0),
            flute_width_deg=tri(17, "ribs 13 degrees", 2),
            flute_depth=flat(0.2, "the border of the white skirt follows them", 0.1),
        ),
        profile=dict(
            kind="revolve",
            rz=SMALL,
            base="top face; the body starts inside the skirt",
            c="photo",
            src="HIGH+RIGHT+LEFT+FRONT",
            tol=0.25,
            solids=[
                dict(rz=SMALL),
                *flutes(12, [5.49, 2.0], [5.0, 15.5], 17, 0.2),
                dict(cyl=[7.4, 0.03], at=[0, 0, 16.39], colour=top),
                line_over([[0, 16.4], [3.7, 16.4], [4.95, 15.5], [5.45, 3.0]], 0.95, "#ebebeb", up=0.05),
            ],
        ),
        look=dict(
            type="knob", style="pointer fluted white skirt", cap_color=top, body_color=colour, skirt_color="#ebebeb", ribs=12
        ),
        material="plastic, two-shot with the white core (est)",
        colour=colour,
        finish="matt, fine grain on the top",
        detail=[
            "12 shallow flutes, softened at the shoulder.",
            "Body and white core pull off as one cap: on B_TITLE a grey one sits on MID and a black one on MASTER.",
            "White pointer line from the centre over the edge and down the side to the skirt.",
        ],
        motion=TURN,
        mount="push fit on a pot shaft",
        refs=refs,
        build=[
            "Lathe the outline.",
            "Cut 12 flutes 17 degrees wide and 0.2 mm deep, a rib under the pointer.",
            "Set in the white pointer and place the white core under it.",
        ],
        unknown=["shaft bore"],
    )


small_knob(
    "knob_eq",
    "EQ knob (HIGH/GAIN, MID, LOW)",
    "#141415",
    "#313332",
    [
        ("HIGH", "side outline"),
        ("B_KNOBS", "close up, lights off"),
        ("U_MIXER", "six knobs close up"),
        ("FLAT", "from above"),
        ("FRONT", "height"),
        ("M22", "what they do"),
    ],
)
small_knob(
    "knob_level",
    "Level knob (MASTER, HEADPHONES)",
    "#68757f",
    "#74818b",
    [
        ("HIGH", "side outline"),
        ("B_KNOBS", "close up"),
        ("U_MIXER", "grey knobs close up"),
        ("FLAT", "from above"),
        ("M23", "what they do"),
    ],
)
P.part(
    "knob_core",
    "White core of the small knobs: skirt and pointer",
    "knob",
    dict(dia=flat(12.9, "white skirt"), h=tri(3.0, "where the cone meets the body")),
    dims=dict(
        gap_under=tri(0.3, "shadow under the skirt", 0.2),
        edge_top_z=tri(1.05),
        cone_top_dia=tri(11.0),
        pointer_w=flat(0.95, tol=0.1),
    ),
    profile=dict(
        kind="revolve", rz=[[6.45, 0.3], [6.45, 1.05], [5.5, 3.0]], base="top face", c="photo", src="HIGH+RIGHT+LEFT", tol=0.25
    ),
    look=dict(type="knob_skirt"),
    material="white plastic",
    colour="#ebebeb",
    finish="satin",
    detail=[
        "Flat ring, then a cone up to the knob body; the inner border shows the 12 flutes.",
        "The pointer line belongs to it.",
    ],
    refs=[
        ("FLAT", "white rings from above"),
        ("B_KNOBS", "white cores close up"),
        ("U_MIXER", "skirts close up"),
        ("HIGH", "height of the skirt"),
    ],
    build=["Lathe the outline and join the pointer to it."],
)
FILTER = [[7.5, 0.4], [7.8, 1.0], [7.8, 2.0], [7.6, 13.25], [7.35, 14.3], [7.35, 14.5], [6.0, 14.5], [5.3, 16.55], [0, 16.5]]
P.part(
    "knob_filter",
    "FILTER knob body",
    "knob",
    dict(
        dia=tri(15.6, "at the foot"),
        h=tri(16.8, "highest edge of the metal ring", 0.25),
        top_dia=tri(10.46, "dark disc inside the ring"),
    ),
    dims=dict(
        SHAFT,
        body_dia_top=tri(15.2, "where the ribs end"),
        rib_end_z=tri(13.25, "the tops of the ribs show there as light dots; a plain neck follows"),
        neck_dia=tri(14.7, "right under the metal ring"),
        body_top_z=tri(14.5, tol=0.15),
        flutes=tri(20, "18 degrees apart", 0),
        edge_width=tri(0.5, "narrow edge between two flutes", 0.2),
        flute_depth=est(0.15, "the foot still looks round on three pictures, so under 0.2; flat faces alone would give 0.1", 0.1),
        pointer_w=flat(0.5, "thin chrome line", 0.15),
        pointer_len=flat(7.0, "from the centre over the ring", 0.3),
        pointer_rises_above_cap=tri(0.3, "it climbs over the metal ring, which stands 0.25 higher than the disc", 0.15),
    ),
    profile=dict(
        kind="revolve",
        rz=FILTER,
        base="top face",
        c="photo",
        src="HIGH+RIGHT+LEFT+FRONT",
        tol=0.25,
        solids=[
            dict(rz=FILTER),
            *flutes(20, [7.84, 0.4], [7.6, 13.25], 14.3, 0.15),
            dict(cyl=[10.4, 0.04], at=[0, 0, 16.52], colour="#2d2d2d"),
            line_over([[0, 16.56], [4.9, 16.56], [5.4, 16.78], [6.3, 16.82], [7.0, 16.32]], 0.5, "#d9d2d0", up=0.08, metal=True),
        ],
    ),
    look=dict(type="knob", style="chrome cap ring fluted top_pointer_only", cap_color="#2d2d2d", body_color="#141415", ribs=20),
    material="plastic",
    colour="#141415",
    finish="satin black side, dark spun top",
    detail=[
        "20 wide shallow flutes; they end 1.2 mm under the metal ring, where a plain neck slopes in.",
        "The top is a dark disc with fine rings like a spun plate; a thin chrome pointer runs from its centre over the metal ring.",
        "No white skirt.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=flat(300, "first to last scale dot", 4)),
    mount="push fit on a pot shaft",
    refs=[
        ("HIGH", "side outline"),
        ("B_KNOBS", "ring, neck and pointer close up"),
        ("U_MIXER", "close up"),
        ("FLAT", "spun top and pointer"),
        ("FRONT", "height"),
        ("M22", "what it does"),
    ],
    build=["Lathe the outline.", "Cut 20 flutes.", "Spun normal map on the disc.", "Add the metal ring and the chrome pointer."],
    unknown=["shaft bore"],
)
P.part(
    "filter_ring",
    "Metal ring on the FILTER knob",
    "knob",
    dict(dia=tri(15.1, "widest just below the top"), h=tri(2.3, "from 14.5 to 16.8")),
    dims=dict(inner_dia=tri(10.46, "edge to the dark disc"), lower_edge_z=tri(14.5, tol=0.15)),
    profile=dict(
        kind="revolve",
        rz=[[7.5, 0], [7.55, 1.0], [7.1, 1.7], [6.3, 2.3], [5.5, 2.2], [5.23, 2.0], [5.23, 0], [7.5, 0]],
        base="14.5 above the top face",
        c="photo",
        src="HIGH+RIGHT+LEFT+FRONT",
        tol=0.25,
    ),
    look=dict(type="bezel"),
    material="plastic with copper-coloured chrome",
    colour="#b98b82",
    finish="polished metal, rosy copper tone (highlights #aa7a76)",
    detail=["Rounded over the top edge."],
    refs=[
        ("FLAT", "ring from above"),
        ("B_KNOBS", "reflections in the ring"),
        ("U_MIXER", "colour on a real unit"),
        ("HIGH", "ring from the front"),
    ],
    build=["Lathe the ring round the dark disc."],
)
BROWSE = [[10.5, 0], [10.7, 0.3], [10.3, 12.7], [10.1, 13.1], [10.1, 13.75], [8.4, 13.75], [7.9, 16.45], [0, 16.4]]
P.part(
    "knob_browse",
    "Browser encoder knob body",
    "encoder",
    dict(
        dia=tri(21.4, "at the foot"),
        h=tri(16.75, "highest edge of the metal ring", 0.25),
        top_dia=tri(15.72, "dark disc inside the ring"),
        ring_dia=flat(26.6, "lit ring in the deck round it"),
    ),
    dims=dict(
        opening_dia=flat(26.7, "round opening of the deck, holds the lit ring"),
        body_dia_top=tri(20.6, "where the ribs end"),
        rib_end_z=tri(12.7, "a plain neck follows"),
        neck_dia=tri(20.2, "right under the metal ring"),
        body_top_z=tri(13.75),
        flutes=tri(20, "18 degrees apart", 0),
        edge_width=tri(0.7, "narrow edge between two flutes", 0.2),
        flute_depth=est(
            0.15, "the foot still looks round on three pictures, so under 0.2; flat faces alone would give 0.13", 0.1
        ),
    ),
    profile=dict(
        kind="revolve",
        rz=BROWSE,
        base="top face",
        c="photo",
        src="HIGH+RIGHT+LEFT+FRONT",
        tol=0.25,
        solids=[
            dict(rz=BROWSE),
            *flutes(20, [10.71, 0], [10.3, 12.7], 14.2, 0.15),
            dict(cyl=[15.7, 0.04], at=[0, 0, 16.42], colour="#2d2d2d"),
        ],
    ),
    look=dict(
        type="encoder",
        style="large lit_ring fluted",
        light="#eeeeee",
        cap_color="#2d2d2d",
        body_color="#141415",
        ribs=20,
        lit_ring=dict(inner_dia=21.4, outer_dia=26.6),
    ),
    material="plastic",
    colour="#141415",
    finish="satin black side, dark spun top",
    detail=[
        "20 wide shallow flutes, no pointer; they end 1 mm under the metal ring.",
        "The top is a dark disc with fine rings like a spun plate.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel of an encoder", 0.4)),
    refs=[
        ("HIGH", "side outline"),
        ("B_BROWSE", "close up"),
        ("U_SOCKETS", "browse knob close up"),
        ("FLAT", "spun top"),
        ("FRONT", "height"),
        ("M20", "what it does"),
    ],
    build=[
        "Lathe the outline.",
        "Cut 20 flutes.",
        "Spun normal map on the disc.",
        "Add the metal ring; it stands in the lit ring.",
    ],
    unknown=["detents for each turn", "shaft bore"],
)
P.part(
    "browse_metal_ring",
    "Metal ring on the browser knob",
    "knob",
    dict(dia=tri(20.4, "widest just above its lower edge"), h=tri(2.9, "from 13.75 to 16.65")),
    dims=dict(inner_dia=tri(15.72, "edge to the dark disc"), lower_edge_z=tri(13.75), outer_dia_at_1_15=tri(20.26, "z 14.9")),
    profile=dict(
        kind="revolve",
        rz=[[10.2, 0], [10.13, 1.15], [9.7, 2.1], [8.7, 2.85], [8.2, 2.9], [7.86, 2.7], [7.86, 0], [10.2, 0]],
        base="13.75 above the top face",
        c="photo",
        src="HIGH+RIGHT+LEFT+FRONT",
        tol=0.25,
    ),
    look=dict(type="bezel"),
    material="plastic with copper-coloured chrome",
    colour="#b98b82",
    finish="polished metal, rosy copper tone",
    detail=["Rounded over the top edge."],
    refs=[
        ("FLAT", "ring from above"),
        ("B_BROWSE", "reflections in the ring"),
        ("U_SOCKETS", "colour on a real unit"),
        ("HIGH", "ring from the front"),
    ],
    build=["Lathe the ring round the dark disc."],
)
P.part(
    "browse_light_ring",
    "Lit ring round the browser knob",
    "light",
    dict(dia=flat(26.6, "outer edge"), h=est(1.5, "clear ring let into the deck", 0.7)),
    dims=dict(inner_dia=flat(21.4, "it goes on under the knob"), above_deck=tri(0.0, "flush", 0.2)),
    profile=dict(kind="revolve", rz=ring(10.7, 13.3, 0, 1.5), base="1.5 below the top face", c="photo", src="FLAT", tol=0.3),
    look=dict(type="lamp", light="#eeeeee"),
    light=dict(
        colour="#eeeeee",
        where="whole ring, any colour: white, cyan #00fdfe, magenta #fd8df9 and blue on the pictures",
        off="milky light grey, about #a6a6a6",
    ),
    material="milky clear plastic",
    colour="#a9a9ab",
    finish="satin",
    detail=["Flush with the deck; shows energy or beat in any colour."],
    refs=[
        ("FLAT", "ring in white"),
        ("B_BROWSE", "ring in red"),
        ("B_TITLE", "ring in yellow"),
        ("U_TOP", "ring on a real unit"),
        ("U_SOCKETS", "ring from the rear"),
        ("M21", "what it shows"),
    ],
    build=["Flat ring in the opening, emissive."],
    unknown=["thickness"],
)

# ---- 6 KEYS AND PADS --------------------------------------------------------------------------------------------------------------
OFF = "Off, the block is a light blue-grey, #999ea6 on a photo whose white plates read #f7f7f6, and the letters are the same grey (#aeb5bd)."
RIM = "the clear block glows: the rim round the black top, the side walls and the letters"
RIM_NOTE = "The rim is 1.3 mm wide on both photographed units; the studio pictures show only 0.5 to 0.8 mm and 1.2 times larger signs. The packet follows the real units."
PRESS = dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3))


def lit(body, top, h, light):
    """a clear block that glows and the black printed field on it"""
    return dict(
        kind="solids",
        base="top face",
        c="photo",
        src="FLAT+HIGH+RIGHT+LEFT",
        tol=0.2,
        solids=[dict(body, colour=light, glow=0.5), dict(top, at=[0, 0, round(h - 0.06, 2)], colour=KEYTOP)],
    )


def key(id, name, w, d, h, top_w, top_d, light, refs, detail=(), **kw):
    """rectangular lit key: a clear block with a black printed top (its field top_w x top_d read on two real units)"""
    P.part(
        id,
        name,
        "button",
        dict(
            w=flat(w, "clear block"),
            d=flat(d, "clear block"),
            h=tri(h, "the printed top, found by its letters in three pictures", 0.1),
            corner_r=flat(0.9, "seen from above", 0.3),
        ),
        dims=dict(
            opening_w=flat(w + 0.4, "a dark line 0.1 to 0.2 mm wide runs round the key"),
            opening_d=flat(d + 0.4, "the same"),
            top_print_w=unit(top_w, "black field, the same on eight photos of two units", 0.15),
            top_print_d=unit(top_d, "black field", 0.15),
            rim_w=unit(round((w - top_w) / 2, 2), "clear rim", 0.15),
            top_edge_r=tri(0.5, "soft edge", 0.2),
        ),
        profile=lit(dict(inset=[[0, 0], *soft(0.5, h)], w=w, d=d, r=0.9), dict(box=[top_w, top_d, 0.08], r=0.25), h, light),
        look=dict(
            type="button",
            style="framed",
            light=light,
            cap_color=KEYTOP,
            hole=dict(w=round(w + 0.4, 2), d=round(d + 0.4, 2)),
            **kw,
        ),
        material="clear plastic with a black printed top",
        colour=f"{light} rim when lit, #999ea6 when off, {KEYTOP} top",
        finish="satin, slightly milky sides and rim, satin top",
        light=dict(colour=light, where=RIM, off=OFF),
        detail=["Walls are nearly upright.", RIM_NOTE, *detail],
        motion=PRESS,
        refs=refs,
        build=[
            "Rounded block with a 0.5 mm soft top edge, clear material.",
            "Black printed field on the top, the letters left open so that they glow.",
            "Opening in the deck 0.2 mm larger all round.",
        ],
    )


key(
    "key_stem",
    "Stem key (instrumental, vocals)",
    11.5,
    6.55,
    2.12,
    8.85,
    3.9,
    "#12a8ff",
    [
        ("FLAT", "size and icons"),
        ("B_FADERS", "switched off, close up"),
        ("C_KEYS", "close up"),
        ("HIGH", "height"),
        ("M14", "what they do"),
    ],
)
key(
    "key_mode",
    "Pad mode key (hot cue, fx)",
    20.4,
    6.5,
    2.15,
    17.8,
    3.95,
    "#f2fafc",
    [
        ("FLAT", "size and letters"),
        ("B_PADS", "both lit, close up"),
        ("U_DECK", "lit on a real unit"),
        ("HIGH", "height"),
        ("M19", "what they do"),
    ],
)
key(
    "key_sync",
    "SYNC key",
    20.2,
    10.4,
    2.15,
    17.7,
    7.95,
    "#fb065d",
    [
        ("FLAT", "size and letters"),
        ("B_FADERS", "switched off, close up"),
        ("B_PADS", "lit"),
        ("U_DECK", "on a real unit"),
        ("HIGH", "height"),
        ("M9", "what it does"),
    ],
    ["Weakly lit on some pictures: then the letters are dull red."],
)
key(
    "key_cue",
    "CUE key",
    20.3,
    13.0,
    2.15,
    17.75,
    10.4,
    "#fd7d4d",
    [
        ("FLAT", "size and letters"),
        ("B_FADERS", "switched off, close up"),
        ("B_PADS", "lit"),
        ("U_DECK", "on a real unit"),
        ("HIGH", "height"),
        ("M10", "what it does"),
    ],
)
key(
    "key_play",
    "PLAY / PAUSE key",
    20.45,
    13.15,
    2.17,
    17.65,
    10.3,
    "#02e08f",
    [
        ("FLAT", "size and icon"),
        ("B_TOP", "lit, both decks"),
        ("U_DECK", "on a real unit"),
        ("HIGH", "height"),
        ("M11", "what it does"),
    ],
)
key(
    "key_mixer",
    "Mixer key (headphone cue 1 and 2, master, beatmatch guide)",
    18.5,
    7.57,
    2.0,
    15.8,
    5.05,
    "#f2fafc",
    [
        ("FLAT", "four keys, size and print"),
        ("B_FADERS", "three of them switched off"),
        ("C_GUIDE", "guide key close up"),
        ("U_MIXER", "on a real unit"),
        ("HIGH", "height"),
        ("M23", "what they do"),
    ],
    ["One moulding with three different prints: headphones (twice), the word master, two arrow heads."],
)


def round_key(id, name, dia, h, top, light, refs, note, **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=flat(dia, "clear body"), h=tri(h, "the printed top, found by its letters in three pictures", 0.1)),
        dims=dict(
            opening_dia=flat(dia + 0.4, "thin dark line round it"),
            top_print_dia=unit(top, "black disc", 0.2),
            rim_w=unit(round((dia - top) / 2, 2), "clear rim", 0.15),
            top_edge_r=tri(0.5, "soft edge", 0.2),
        ),
        profile=lit(
            dict(rz=[[dia / 2, 0]] + [[round(dia / 2 - i, 3), z] for i, z in soft(0.5, h)]), dict(cyl=[top, 0.08]), h, light
        ),
        look=dict(type="button", style="round_icon", light=light, cap_color=KEYTOP, hole_dia=round(dia + 0.4, 2), **kw),
        material="clear plastic with a black printed top",
        colour=f"{light} rim when lit, #999ea6 when off, {KEYTOP} top",
        finish="satin, slightly milky side and rim, satin top",
        light=dict(colour=light, where=RIM, off=OFF),
        detail=[note],
        motion=PRESS,
        refs=refs,
        build=[
            "Low cylinder with a 0.5 mm soft top edge, clear material.",
            "Black printed disc on the top, the letters or lines left open.",
        ],
    )


round_key(
    "key_loop",
    "LOOP key",
    10.04,
    2.1,
    7.4,
    "#12a8ff",
    [
        ("FLAT", "size and letters"),
        ("B_FADERS", "switched off, close up"),
        ("C_KEYS", "close up"),
        ("HIGH", "height"),
        ("M14", "what it does"),
    ],
    RIM_NOTE,
)
round_key(
    "key_assist",
    "ASSIST. / PREP. key",
    9.72,
    1.9,
    8.3,
    "#f2fafc",
    [
        ("FLAT", "size and list icon"),
        ("B_KNOBS", "switched off, close up"),
        ("U_MIXER", "on a real unit"),
        ("HIGH", "height"),
        ("M21", "what it does"),
    ],
    "Its rim is narrower than on the other lit keys: 0.7 mm.",
)
P.part(
    "key_shift",
    "SHIFT key, black body",
    "button",
    dict(
        w=flat(20.2, "body"),
        d=flat(6.4, "body"),
        h=tri(1.85, "edge of the bevelled frame", 0.2),
        corner_r=flat(0.6, "seen from above", 0.3),
    ),
    dims=dict(opening_w=flat(20.6), opening_d=flat(6.8), frame_bevel=tri(0.6, "the frame slopes up to the white plate", 0.3)),
    profile=dict(kind="solids", inset=[[0, 0], [0, 1.25], [0.6, 1.85]], base="top face", c="photo", src="FLAT+HIGH", tol=0.3),
    look=dict(type="button", style="rubber unlit", cap_color="#1c1d20", hole=dict(w=20.6, d=6.8)),
    material="black plastic",
    colour="#1c1d20",
    finish="satin black",
    detail=[
        "Not lit. The black frame is bevelled; a white plate with the word stands out of it.",
        "Both photographed units print shift in small letters; the studio pictures print SHIFT.",
    ],
    motion=PRESS,
    refs=[("FLAT", "size"), ("B_FADERS", "close up"), ("C_KEYS", "close up"), ("HIGH", "height"), ("M9", "what it does")],
    build=["Low block with a bevelled frame.", "Set the white plate into it."],
)
P.part(
    "shift_plate",
    "SHIFT key, white plate",
    "button",
    dict(
        w=flat(17.85),
        d=unit(4.3, "4.1 on the studio picture", 0.2),
        h=tri(0.32, "from 1.85 to 2.17", 0.1),
        corner_r=flat(0.3, tol=0.2),
    ),
    profile=dict(
        kind="solids",
        inset=[[0, 0], [0, 0.17], [0.15, 0.32]],
        base="1.85 above the top face",
        c="photo",
        src="FLAT+HIGH",
        tol=0.2,
    ),
    look=dict(type="button_cap"),
    material="white plastic or printed plate",
    colour="#fafdfe",
    finish="satin white",
    detail=["Dark grey word shift, 1.9 mm high over all."],
    refs=[("FLAT", "plate"), ("B_FADERS", "plate and word"), ("C_KEYS", "plate stands out of the frame"), ("HIGH", "height")],
    build=["Thin plate with a 0.15 mm edge radius, word printed dark."],
)
P.part(
    "key_load",
    "LOAD key",
    "button",
    dict(
        w=flat(17.8, "black key"),
        d=flat(6.9, "black key"),
        h=tri(1.65, "middle; its edge is at 1.45", 0.2),
        corner_r=flat(0.8, tol=0.3),
    ),
    dims=dict(
        opening_w=flat(18.9, "dark hole round the key"), opening_d=flat(7.8, "dark hole round the key"), edge_h=tri(1.45, tol=0.2)
    ),
    profile=dict(
        kind="solids",
        inset=[[0, 0], [0, 1.2], [0.25, 1.45], [1.6, 1.6], [3.0, 1.65]],
        base="top face",
        c="photo",
        src="FLAT+HIGH",
        tol=0.3,
    ),
    look=dict(type="button", style="rubber unlit", cap_color="#3b3d3c", hole=dict(w=18.9, d=7.8)),
    material="black plastic",
    colour="#2c2d2d",
    finish="satin, slightly domed",
    detail=["Not lit; white printed word.", "Stands in a hole that is 0.5 mm wider all round, unlike the lit keys."],
    motion=PRESS,
    refs=[
        ("FLAT", "key and hole"),
        ("B_JOG", "on a real unit"),
        ("U_MIXER", "on a real unit"),
        ("HIGH", "height"),
        ("M20", "what it does"),
    ],
    build=["Low block, top domed by 0.2 mm, soft edges.", "White word on the top."],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=flat(20.4),
        d=flat(20.3),
        h=tri(2.07, "flat top: the printed numbers of eight pads in three pictures", 0.1),
        corner_r=flat(0.9, tol=0.3),
    ),
    dims=dict(
        opening_w=flat(20.8),
        opening_d=flat(20.7),
        side_h=tri(1.3, "upright side wall up to the rounding", 0.2),
        top_edge_r=tri(0.75, "round top edge, from the far edges in three pictures", 0.25),
    ),
    profile=dict(
        kind="solids", inset=[[0, 0], *soft(0.75, 2.07)], base="top face", c="photo", src="FLAT+HIGH+RIGHT+LEFT", tol=0.2
    ),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#22ccfe"),
    material="milky translucent rubber or plastic",
    colour="#22ccfe lit in the pictures, light grey-white #d8dee2 when off",
    finish="satin",
    light=dict(
        colour="#22ccfe",
        where="whole pad, any colour; a soft brighter spot in the middle",
        off="milky grey-white, #d8dee2 on a photo whose white plates read #f7f7f6",
    ),
    detail=["Small dark number 1 to 4 in the lower right corner."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber pad over a contact", 0.3)),
    refs=[
        ("FLAT", "eight pads"),
        ("B_ANGLE", "switched off"),
        ("B_PADS", "lit in two colours, close up"),
        ("U_DECK", "on a real unit"),
        ("HIGH", "height"),
        ("RIGHT", "side walls"),
        ("M19", "what they do"),
    ],
    build=[
        "Block 2.07 mm high with a round top edge, radius 0.75 mm.",
        "Emissive milky material with a soft hot spot.",
        "Number printed dark in the corner.",
    ],
)

# ---- 7 SLIDERS ----------------------------------------------------------------------------------------------------------------------
both_sides = lambda half: [[-x, z] for x, z in half] + [[x, z] for x, z in half[::-1]]
TEMPO_WIDE = [[7.4, 1.4], [7.0, 4.65], [6.5, 12.75], [6.2, 13.3], [5.6, 13.65]]  # half outlines: [from the middle, height]
TEMPO_NARROW = [
    [5.85, 1.4],
    [5.3, 4.65],
    [4.7, 5.5],
    [4.15, 6.5],
    [3.65, 8.0],
    [3.15, 10.0],
    [2.8, 12.0],
    [2.65, 13.3],
    [2.45, 13.65],
]
CAP_WIDE, CAP_NARROW = [[7.55, 3.75], [6.6, 15.5], [5.9, 16.05]], [[3.95, 3.75], [3.43, 15.5], [2.72, 16.05]]


def cap_shape(wide, narrow, line):
    """the body that both outlines share, with a white line over the top and down both ends"""
    wide, narrow = both_sides(wide), both_sides(narrow)
    return dict(
        wide=wide,
        narrow=narrow,
        solids=[dict(pts=wide, d=20, within=dict(pts=narrow, d=20, turn=90)), line_over(wide, line, "#f4f5f4", up=0.03, turn=0)],
    )


P.part(
    "tempo_cap",
    "Tempo fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=tri(14.8, "left to right at the foot"),
            d=tri(11.7, "rear to front at the foot"),
            h=tri(13.65, "top above the deck face: 13.4 left, 13.9 right", 0.3),
            color="#2a2a2c",
            finish="matt",
            line="over the ridge and down both ends",
            line_color="#f4f5f4",
        )
    ),
    dims=dict(
        opening_w=flat(19.35, "opening of the sunk tray"),
        opening_d=flat(62.55, "opening of the sunk tray"),
        base_above_deck=tri(1.4, "foot of the cap above the deck face"),
        line_w=tri(12.0, "white line across the ridge"),
        line_d=flat(1.0),
        line_h=est(0.05, "level with the cap", 0.1),
        ridge_d=tri(4.9, "flat ridge, rear to front"),
    ),
    profile=dict(
        kind="two outlines",
        what="wide = seen from the front, narrow = seen from the end; heights from the deck face",
        **cap_shape(TEMPO_WIDE, TEMPO_NARROW, 1.0),
        c="photo",
        src="HIGH+RIGHT+LEFT+FRONT",
        tol=0.3,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#2a2a2c",
    finish="matt black with a fine grain",
    detail=[
        "A ridge runs left to right; front and rear are scooped down to low lips.",
        "White line 1 mm wide along the ridge and down both ends.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=flat(36.5, "first to last scale line", 1)),
    refs=[
        ("HIGH", "scooped front"),
        ("RIGHT", "end outline"),
        ("B_TEMPO", "in its tray"),
        ("U_DECK", "close up"),
        ("FRONT", "wide outline"),
        ("M12", "what it does"),
    ],
    build=[
        "Pull the narrow outline along x, taper the ends to the wide outline.",
        "Round the edges 0.4 mm.",
        "White line over the ridge and both ends.",
    ],
    unknown=["how the cap grips its stem"],
)
P.part(
    "fader_cap",
    "Volume fader and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=tri(15.1, "long side at the foot"),
            d=tri(7.9, "short side at the foot"),
            h=tri(16.05, "top above the deck face on the volume faders: 16.35 on channel 1, 15.8 on channel 2", 0.3),
            color="#2a2a2c",
            finish="satin",
            line="over the top and down both ends",
            line_color="#f4f5f4",
        )
    ),
    dims=dict(
        base_above_deck=tri(3.75, "foot of a volume cap above the deck face"),
        body_h=tri(12.3, "foot to top"),
        line_w=tri(12.7, "white line along the long side"),
        line_d=flat(1.15, "white line"),
        line_h=est(0.05, "level with the cap", 0.1),
    ),
    profile=dict(
        kind="two outlines",
        what="wide = seen across the long side, narrow = seen across the short side; heights from the deck face at a volume fader",
        **cap_shape(CAP_WIDE, CAP_NARROW, 1.15),
        c="photo",
        src="HIGH+RIGHT+LEFT+FRONT",
        tol=0.3,
    ),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#2a2a2c",
    finish="satin black",
    detail=[
        "One moulding for three faders: on the crossfader it is turned by 90 degrees and sits 1.85 mm lower.",
        "White line 1.15 mm wide over the top and down both short ends.",
    ],
    motion=dict(kind="slide", travel_mm=flat(36.5, "first to last scale line", 1)),
    refs=[
        ("HIGH", "outlines"),
        ("B_FADERS", "three caps close up"),
        ("C_FADER", "crossfader cap close up"),
        ("U_MIXER", "three caps on a real unit"),
        ("FRONT", "crossfader cap outline"),
        ("M27", "what they do"),
    ],
    build=[
        "Loft from the foot rectangle to the top rectangle.",
        "Bevel the top edges.",
        "White line over the top and both ends.",
    ],
    unknown=["how the cap grips its stem"],
)
P.part(
    "fader_stem",
    "Stem of a volume fader or the crossfader",
    "lever",
    dict(w=flat(1.05, "thin side", 0.15), d=flat(3.6, "along the slot", 0.3), h=est(7.0, "from below the deck into the cap", 2)),
    look=dict(type="stem"),
    material="steel or grey plastic",
    colour="#8f9092",
    finish="plain metal look",
    detail=["Shows as a light grey tongue between cap and slot."],
    refs=[
        ("FLAT", "stem behind the volume caps"),
        ("B_TEMPO", "in the slot of a volume fader"),
        ("HIGH", "gap between cap and deck"),
        ("U_MIXER", "on a real unit"),
    ],
    build=["Flat tongue standing in the slot, long side along the slot."],
    unknown=["full length"],
)
P.part(
    "tempo_stem",
    "Stem of a tempo fader",
    "lever",
    dict(
        w=tri(1.25, "thin side", 0.3),
        d=est(3.6, "as on the other faders; it is not in sight", 0.8),
        h=est(7.0, "from below the tray into the cap", 2),
    ),
    look=dict(type="stem"),
    material="steel or grey plastic",
    colour="#8f9092",
    finish="plain metal look",
    refs=[("FRONT", "gap under the cap"), ("RIGHT", "gap under the cap")],
    build=["Flat tongue standing in the slot, long side along the slot."],
    unknown=["full length"],
)
P.part(
    "tempo_tray",
    "Sunk tray of the tempo fader",
    "panel",
    dict(w=flat(19.35, "opening"), d=flat(62.55, "opening"), h=est(4.05, "2.55 deep, and a floor of about 1.5", 0.5)),
    dims=dict(
        depth=tri(2.55, "floor below the deck face: 2.70 left, 2.36 right", 0.2),
        wall_lean=flat(0.4, "the walls lean in by this much", 0.2),
        corner_r=flat(0.6, tol=0.3),
        floor=est(1.5, "usual wall", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="4.05 below the top face",
        c="photo",
        src="FLAT+HIGH+RIGHT+LEFT",
        tol=0.3,
        solids=[
            dict(box=[19.33, 62.53, 4.05], r=0.6),
            dict(inset=[[0.4, 0], [0.02, 2.55], [0.02, 4]], w=19.33, d=62.53, r=0.6, at=[0, 0, 1.5], cut=True),
            dict(box=[2.86, 41.49, 4], r=0.3, at=[0, 0.2, -1], cut=True),
        ],
    ),
    look=dict(type="recess"),
    material="part of the shell moulding (built as its own piece)",
    colour="#1a1a1b",
    finish="matt black, smooth",
    detail=["Sunk, not raised; its upper edge catches the light. The scale lines and the word tempo are printed on its floor."],
    refs=[
        ("FLAT", "tray"),
        ("B_TOP", "scale on a real unit"),
        ("U_DECK", "depth on a real unit"),
        ("RIGHT", "walls of the tray"),
    ],
    build=["Cut the opening, add walls that lean in 0.4 mm and a floor 2.55 mm down.", "Cut the slot through the floor."],
)


# ---- 8 LAMPS ------------------------------------------------------------------------------------------------------------------------
def window(id, name, w, d, colour, off, shape, refs, corners=None):
    """a clear insert, flush with the deck; corners: seen from above, x right, y toward the player, from the middle of w x d"""
    P.part(
        id,
        name,
        "led",
        dict(w=flat(w, "over all"), d=flat(d, "over all")),
        dims=dict(
            depth_of_insert=est(0.6, "clear insert in the deck", 0.3),
            **({} if corners else dict(corner_r=flat(0.57, "round ends", 0.1))),
        ),
        profile=(
            dict(kind="plan", xy=corners, h=0.6, base=".6 below the top face", c="photo", src="FLAT", tol=0.2)
            if corners
            else dict(kind="solids", inset=[[0, 0], [0, 0.6]], base=".6 below the top face", c="photo", src="FLAT", tol=0.2)
        ),
        look=dict(type="led_meter", style="indicator_triangle" if corners else "indicator", light=colour),
        light=dict(colour=colour, where="whole window", off=off),
        material="frosted clear plastic",
        colour=off,
        finish="satin, bright edge",
        detail=[shape, "Flush with the deck."],
        refs=refs,
        build=["Clear insert with this outline, flush with the deck, emissive when lit."],
        unknown=["depth of the insert"],
    )


BEAT_L, BEAT_R = [(248.95, 114.85), (255.4, 117.3), (256.35, 121.9)], [
    (280.0, 114.9),
    (273.65, 117.5),
    (272.8, 121.9),
]  # corners on the right deck
TEMPO_UP, TEMPO_DOWN = [(312.0, 146.15), (314.25, 150.75), (312.0, 149.5)], [(314.15, 155.3), (312.05, 156.6), (312.35, 159.95)]
middle = lambda pts: tuple((min(p[i] for p in pts) + max(p[i] for p in pts)) / 2 for i in (0, 1))


def arrow(id, name, pts, off, shape, refs):
    (x, y), size = middle(pts), [max(p[i] for p in pts) - min(p[i] for p in pts) for i in (0, 1)]
    window(
        id,
        name,
        round(size[0], 2),
        round(size[1], 2),
        "#f8021c",
        off,
        shape,
        refs,
        [[round(a - x, 3), round(b - y, 3)] for a, b in pts],
    )


BEAT_REFS, TEMPO_REFS = [
    ("FLAT", "both arrows of a deck"),
    ("B_ANGLE", "switched off"),
    ("B_TOP", "lit red"),
    ("U_DECK", "on a real unit"),
    ("M26", "what they show"),
], [
    ("FLAT", "arrows beside the tray"),
    ("B_TEMPO", "dark beside the green lamp"),
    ("B_TOP", "lit red"),
    ("U_DECK", "on a real unit"),
    ("M25", "what they show"),
]
arrow(
    "led_beat_left",
    "Beat align arrow, left",
    BEAT_L,
    "#8a8a8a",
    "Long pointed triangle; the tip points to the rear left.",
    BEAT_REFS,
)
arrow(
    "led_beat_right",
    "Beat align arrow, right",
    BEAT_R,
    "#8a8a8a",
    "Long pointed triangle; the tip points to the rear right.",
    BEAT_REFS,
)
arrow("led_tempo_up", "Tempo arrow, up", TEMPO_UP, "#576e74", "Small pointed triangle; the tip points to the rear.", TEMPO_REFS)
arrow(
    "led_tempo_down",
    "Tempo arrow, down",
    TEMPO_DOWN,
    "#576e74",
    "Small pointed triangle; the tip points to the player.",
    TEMPO_REFS,
)
window(
    "led_tempo_centre",
    "Tempo centre lamp",
    2.85,
    1.15,
    "#05fc73",
    "#8a8a8a",
    "Small pill with round ends.",
    [
        ("FLAT", "green lamp"),
        ("B_TEMPO", "lit, close up"),
        ("U_DECK", "on a real unit"),
        ("M12", "lit when the fader is in the middle"),
    ],
)
P.part(
    "led_dot",
    "Round lamp beside the tempo tray",
    "led",
    dict(dia=flat(1.45, tol=0.15)),
    dims=dict(depth_of_insert=est(0.6, "clear insert in the deck", 0.3)),
    look=dict(type="lamp", style="round", light="#f0f0f0"),
    light=dict(colour="#f0f0f0", where="whole dot", off="dark blue-black, #06084c next to lit pads"),
    material="frosted clear plastic",
    colour="#e6e6e6",
    finish="satin",
    detail=["On the line of the tempo centre. The manual does not name it."],
    refs=[
        ("FLAT", "white dot between pad 2 and the tray"),
        ("B_PADS", "on a real unit"),
        ("U_DECK", "on a real unit"),
        ("L2", "in the line drawing"),
    ],
    build=["Round clear insert, flush with the deck."],
    unknown=["what it shows"],
)

# ---- 9 REAR, FRONT, CABLE -----------------------------------------------------------------------------------------------------------
P.part(
    "rca_socket",
    "RCA socket, metal barrel",
    "socket",
    dict(dia=rear(8.4, "metal barrel", 0.3), protrude=tri(6.8, "stands out of the rear wall", 0.5)),
    dims=dict(
        insert_dia=rear(5.9, "coloured ring", 0.3),
        hole_dia=rear(3.3, "pin hole", 0.3),
        front_edge_r=pub(1.25, "std:rca_jack_pcb_single_kycon_klpx", "full round front edge of this class of socket"),
        pitch=rear(14.9, "centre to centre", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="rear wall; it goes on 3 mm inside",
        c="photo",
        src="REAR+U_SOCKETS",
        tol=0.3,
        solids=[
            dict(
                rz=[
                    [2.95, -3],
                    [4.2, -3],
                    [4.2, 6.2],
                    [4.05, 6.55],
                    [3.7, 6.8],
                    [3.4, 6.8],
                    [3.05, 6.55],
                    [2.95, 6.2],
                    [2.95, -3],
                ]
            )
        ],
    ),
    look=dict(type="socket", style="rca_white"),
    material="nickel-plated brass",
    colour="#717274",
    finish="polished nickel",
    standard="rca_jack_pcb_single_kycon_klpx",
    detail=[
        "Barrel, coloured ring and hole agree with the shared Kycon KLPX socket (8.3 / 5.8 / 3.3).",
        "Each barrel stands in a half-round cut-out of the socket panel.",
    ],
    refs=[
        ("REAR", "straight on"),
        ("B_REAR", "from above"),
        ("U_SOCKETS", "pair close up"),
        ("U_HIGHREAR", "how far they stand out"),
        ("L1", "rear line drawing"),
        ("M28", "what they are for"),
    ],
    build=["Shared RCA socket, 6.8 mm out of the wall.", "Coloured insert inside the barrel."],
)


def insert(id, name, colour):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=rear(5.9, "coloured ring", 0.3),
            protrude=est(6.4, "its face lies a little behind the rounded edge of the barrel", 0.3),
        ),
        dims=dict(hole_dia=rear(3.3, "pin hole", 0.3)),
        profile=dict(
            kind="solids",
            base="rear wall",
            c="photo",
            src="REAR+U_SOCKETS",
            tol=0.3,
            solids=[
                dict(rz=[[1.65, -3], [2.95, -3], [2.95, 6.4], [1.95, 6.4], [1.65, 6.0], [1.65, -3]]),
                dict(cyl=[3.3, 0.5], colour="#050506"),
            ],
        ),
        look=dict(type="socket_insert"),
        material="plastic",
        colour=colour,
        finish="gloss",
        refs=[("REAR", "straight on"), ("U_SOCKETS", "close up")],
        build=["Ring with a 3.3 mm hole inside the barrel, its mouth opened to 3.9 mm."],
    )


insert("rca_insert_red", "Red insert of the right RCA socket", "#aa0207")
insert("rca_insert_white", "White insert of the left RCA socket", "#e8e8e6")
arc_down = lambda cx, cy, r, a0, a1, n=12: [
    [
        round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
        round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
    ]
    for i in range(n + 1)
]
PANEL = [
    [-13.2, 6.93],
    [13.2, 6.93],
    [12.5, -6.92],
    *arc_down(7.3, -7.67, 4.75, 9.1, 154.8),
    [3.0, -3.84],
    [-3.1, -3.84],
    *arc_down(-7.6, -7.67, 4.75, 18.7, 170.9),
    [-12.5, -6.92],
]  # seen from the rear: x right, y down, from its middle
P.part(
    "socket_panel",
    "Separate wall panel under the RCA sockets",
    "panel",
    dict(
        w=rear(26.4, "at the base, x 154.7 to 181.1; 25.0 at its upper edge", 0.3),
        hgt=rear(13.85, "from the base up to z 15.95", 0.3),
        protrude=est(2.0, "wall thickness; its face is flush with the wall", 0.7),
    ),
    dims=dict(
        joint_width=rear(0.9, "dark line at both sides; .5 along the upper edge", 0.3),
        notch_dia=rear(9.5, "half-round notch under each socket, z 11.96 at its lowest", 0.3),
        step_w=rear(6.1, "square step between the sockets, x 164.9 to 171", 0.4),
        step_z=rear(12.87, "floor of that step above the desk; the tongue of the shell with the screw ends .4 above it", 0.2),
    ),
    profile=dict(
        kind="plan",
        what="seen from outside: x right, y down, from its middle",
        xy=PANEL,
        h=2.0,
        base="2 mm inside the wall",
        c="photo",
        src="REAR",
        tol=0.3,
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour="#1a1b1d",
    finish="as the shell",
    detail=[
        "Flush with the wall: neither raised nor sunk, only a dark joint shows it.",
        "Its sides spread toward the base by 0.7 mm each.",
        "Upper edge: a half-round notch under each socket and a square step between them, into which a tongue of the shell with the screw reaches down.",
    ],
    refs=[("REAR", "joint lines"), ("U_SOCKETS", "panel close up"), ("U_REAR", "whole rear wall"), ("L1", "rear line drawing")],
    build=[
        "Cut the wall along the joint and set the panel in flush, leaning with the wall.",
        "Keep the dark joint open: 0.9 mm at the sides, 0.5 mm above.",
    ],
    unknown=["whether it is moulded on the bottom plate"],
)
P.part(
    "rca_screw",
    "Screw between the RCA sockets",
    "screw",
    dict(dia=rear(4.4, "head", 0.3), h=rear(2.3, "seen from above", 0.4)),
    profile=PAN_HEAD(4.4, 2.3),
    look=dict(type="screw"),
    material="steel",
    colour="#17171a",
    finish="black",
    detail=["Pan head with a cross recess; holds the socket block."],
    standard="screw_pan_phillips_iso7045",
    refs=[("REAR", "straight on"), ("U_SOCKETS", "close up")],
    build=["Shared pan head screw, 4.4 mm head."],
    unknown=["thread size"],
)
BOOT = [[5.4, 0], [5.0, 6.0], [4.65, 11.5], [4.4, 12.0], [0, 12.0]]
P.part(
    "cable_boot",
    "Cable boot",
    "other",
    dict(dia=rear(10.8, "at the wall", 0.4), protrude=photo(12.0, "U_HIGHREAR+U_SOCKETS", "from the wall to the end", 0.8)),
    dims=dict(
        end_dia=rear(9.2, "free end", 0.4),
        slot_rows=photo(4, "U_SOCKETS", "counted on the brightened picture", 0),
        slot_width=photo(1.2, "U_SOCKETS", "along the boot; the rows start 2.7, 4.75, 7.45 and 9.5 from the wall", 0.4),
        bridge_width=photo(3.0, "U_SOCKETS", "between the two slots of a row, about 35 degrees", 1),
    ),
    profile=dict(
        kind="revolve",
        rz=BOOT,
        base="rear wall",
        c="photo",
        src="REAR+U_SOCKETS+U_HIGHREAR",
        tol=0.5,
        solids=[dict(rz=BOOT)]
        + [
            dict(box=[9, 14, 1.2] if upright else [14, 9, 1.2], at=[side * 6, 0, z] if upright else [0, side * 6, z], cut=True)
            for z, upright in ((2.7, False), (4.75, True), (7.45, False), (9.5, True))
            for side in (-1, 1)
        ]
        + [dict(cyl=[4.4, 12], colour="#0a0a0b")],
    ),
    look=dict(type="cable_boot"),
    material="soft rubber",
    colour="#1c1d1f",
    finish="matt",
    detail=[
        "Strain relief: a cone with four rows of slots, two slots in each row with a bridge between them.",
        "Rows 1 and 3 from the wall have their bridges left and right, rows 2 and 4 above and below.",
        "The cable leaves through the middle of the flat end.",
    ],
    refs=[("U_SOCKETS", "boot close up"), ("B_REAR", "from above"), ("REAR", "place and diameter"), ("U_HIGHREAR", "length")],
    build=[
        "Lathe the cone.",
        "Cut each row of slots from two sides, 1.2 mm wide, so that a 3 mm bridge stands in the middle; turn every row by 90 degrees against the one before.",
    ],
)
STUB, TO_CORE = 130, 83  # the cable of the model: straight, 83 mm to the ferrite core, 27.5 mm through it, 19.5 mm to the plug
P.part(
    "usb_cable",
    "Fixed USB cable (short piece)",
    "other",
    dict(
        dia=photo(4.75, "U_PLUG+U_SOCKETS", "4.5 to 5.0", 0.3),
        protrude=est(STUB, "only a stub for the model, see total_length", 40),
    ),
    dims=dict(
        total_length=est(
            1200, "4 to 5 turns of about 67 mm in the coil on B_BOX, plus the straight ends; no text states it", 300
        ),
        boot_to_core=photo(TO_CORE, "B_REAR", "along the cable, which lies on the desk there; solved camera", 10),
        fleck_pitch=photo(2.75, "U_PLUG", "along the cable, 0.58 of its diameter at five places", 0.3),
    ),
    look=dict(type="cable"),
    material="braided sleeve",
    colour="#1a1a1c",
    finish="black braid with white flecks on all photos of real units (the studio picture of the rear shows a light grey braid)",
    detail=[
        "Black fabric braid with a regular pattern of white flecks in rows along the cable.",
        "In a row one fleck follows the other every 2.75 mm (0.58 of the diameter); a fleck is about 1 mm wide along the cable, 2 mm long across it and leans about 20 degrees. Two rows show at a time.",
        "Not detachable.",
    ],
    refs=[
        ("U_PLUG", "braid close up"),
        ("B_REAR", "from the boot to the coil"),
        ("B_BOX", "whole cable"),
        ("U_HIGHREAR", "cable at the boot"),
        ("M28", "USB-C 2.0 cable"),
    ],
    build=[
        "Sweep a 4.75 mm tube along any curve from the boot, through the ferrite core, to the plug.",
        "Braid as a normal and colour map.",
    ],
    unknown=["exact length"],
)
CORE_L, HOLES_DEG = 27.5, 57
CORE = (
    [[2.4, 0], [5.0, 0], [5.0, 1.2], [6.35, 1.2], [6.75, 1.6]]
    + [q for z in (10.1, 12.2, 14.3, 16.4) for q in ([6.75, z], [6.15, z + 0.15], [6.15, z + 0.85], [6.75, z + 1.0])]
    + [[6.75, 25.9], [6.35, 26.3], [5.0, 26.3], [5.0, CORE_L], [2.4, CORE_L], [2.4, 0]]
)
P.part(
    "cable_ferrite",
    "Ferrite core on the USB cable",
    "other",
    dict(
        dia=photo(13.5, "B_REAR+B_BOX", "barrel; 14.7 over the two raised ribs", 1.0),
        protrude=photo(CORE_L, "B_REAR+B_BOX", "along the cable: 26 with the solved camera of B_REAR, up to 30 on B_BOX", 2.5),
    ),
    dims=dict(
        rib_h=photo(0.65, "B_REAR", "raised ribs along both sides, broken by the grooves", 0.3),
        rib_w=est(4.0, "seen only from the side", 1.5),
        groove_count=photo(4, "B_REAR", "round the middle", 0),
        groove_w=photo(1.0, "B_REAR", tol=0.3),
        groove_pitch=photo(2.1, "B_REAR", tol=0.3),
        hole_dia=photo(1.4, "B_REAR", "two small dark holes in a line along the barrel", 0.4),
        hole_spacing=photo(11.5, "B_REAR", tol=1.0),
        collar_dia=photo(10.0, "B_REAR", "short step at both ends", 1.0),
        collar_len=photo(1.2, "B_REAR", tol=0.5),
        boot_to_core=photo(TO_CORE, "B_REAR", "along the cable", 10),
    ),
    profile=dict(
        kind="solids",
        base="end toward the boot, along the cable",
        c="photo",
        src="B_REAR+B_BOX",
        tol=1.0,
        solids=[
            dict(rz=CORE),
            *[
                dict(inset=[[0.7, 0], [0, 1.1], [0, 6.4], [0.7, 7.5]], w=2.4, d=4.0, r=0.3, at=[side * 6.2, 0, z])
                for side in (-1, 1)
                for z in (2.0, 18.0)
            ],
            *[
                dict(
                    cyl=[1.4, 3],
                    at=[
                        round(5.4 * math.cos(math.radians(HOLES_DEG)), 2),
                        round(-5.4 * math.sin(math.radians(HOLES_DEG)), 2),
                        CORE_L / 2 + dz,
                    ],
                    axis=[round(math.cos(math.radians(HOLES_DEG)), 4), round(-math.sin(math.radians(HOLES_DEG)), 4), 0],
                    cut=True,
                )
                for dz in (-5.75, 5.75)
            ],
        ],
    ),
    look=dict(type="cable_core"),
    material="black plastic housing round a ferrite sleeve",
    colour="#1b1b1d",
    finish="satin black",
    detail=[
        "Snap-on type: two half shells, their joint runs along the raised ribs.",
        "Four fine grooves round the middle, a short collar at both ends, two small holes in a line.",
    ],
    refs=[("B_REAR", "close to the boot, best view"), ("B_BOX", "whole cable"), ("B_SET", "cable from above")],
    build=[
        "Lathe the barrel with its grooves and collars.",
        "Add two ribs along the barrel, broken by the grooves.",
        "Two small round holes.",
    ],
    unknown=["maker and type of the core"],
)
P.part(
    "usb_c_plug",
    "USB-C plug of the cable",
    "other",
    dict(
        w=photo(13.1, "U_PLUG", "body, scaled by the metal shell", 0.5),
        hgt=photo(6.0, "U_PLUG", "read from the round side at both ends of the body, scaled by the metal shell", 0.8),
        protrude=photo(32.3, "U_PLUG", "neck 7.0, body 16.8, collar 2.0, metal shell 6.5", 1.5),
    ),
    dims=dict(
        body_len=photo(16.8, "U_PLUG", tol=0.6),
        body_edge_r=photo(2.4, "U_PLUG", "nearly full round sides", 0.5),
        collar_len=photo(2.0, "U_PLUG", "same outline as the body, 0.1 to 0.2 smaller, behind a fine dark joint", 0.3),
        neck_dia=photo(6.4, "U_PLUG", "smooth neck", 0.4),
        neck_len=photo(7.0, "U_PLUG", "smooth neck", 0.5),
        shell_w=est(8.25, "slides into the standard opening of 8.34 x 2.56, standard-parts usb_c_receptacle", 0.05),
        shell_h=est(2.45, "the same", 0.05),
        shell_len=photo(6.5, "U_PLUG", "metal in sight", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="where the cable enters the neck",
        c="photo",
        src="U_PLUG",
        tol=0.6,
        solids=[
            dict(cyl=[6.4, 7.5]),
            dict(inset=[[0.3, 0], [0, 0.3], [0, 16.5], [0.2, 16.8]], w=13.1, d=6.0, r=2.4, at=[0, 0, 7.0]),
            dict(inset=[[0.15, 0], [0.15, 1.2], [0.9, 2.0]], w=13.1, d=6.0, r=2.4, at=[0, 0, 23.8]),
            dict(inset=[[0, 0], [0, 6.3], [0.2, 6.5]], w=8.25, d=2.45, r=1.2, at=[0, 0, 25.8], colour="#a9abae", metal=True),
            dict(inset=[[0, 0], [0, 9]], w=7.65, d=1.85, r=0.92, at=[0, 0, 27.2], cut=True),
        ],
    ),
    look=dict(type="usb_c_plug"),
    material="soft plastic, steel shell",
    colour="#1b1b1d body, #a9abae shell",
    finish="matt",
    detail=[
        "Flat body with nearly full round sides, a fine dark joint, a short collar toward the metal shell and a smooth round neck toward the cable."
    ],
    refs=[("U_PLUG", "plug close up"), ("M28", "USB-C 2.0 cable")],
    build=["Rounded slab with collar and neck.", "Standard USB-C plug shell, hollow."],
)
P.part(
    "phones_jack",
    "3.5 mm headphone socket",
    "socket",
    dict(
        dia=pub(6.0, "std:jack_3_5_plain_low_kycon_stx3000", "nose of the plain socket; the wall hole shows 6.5"),
        protrude=tri(0.55, "its face stands upright while the wall leans: level with the lower lip of the hole", 0.25),
    ),
    dims=dict(
        recess_dia=front(6.5, "dark round hole in the wall", 0.3),
        metal_ring_dia=front(4.6, "lead-in; 4.8 on the shared socket", 0.3),
        hole_dia=front(3.3, "bore; 3.6 on the shared socket", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="front wall; it goes on 4 mm inside",
        c="photo",
        src="FRONT",
        tol=0.3,
        solids=[
            dict(rz=ring(2.3, 3.0, -4, 0.55)),
            dict(rz=ring(1.65, 2.3, -4, 0.35), colour="#8d8e92", metal=True),
            dict(cyl=[3.3, 0.5], at=[0, 0, -3.5], colour="#050506"),
        ],
    ),
    look=dict(type="socket", style="jack_3_5"),
    material="black plastic nose, metal contact ring",
    colour="#0c0c0d",
    finish="satin",
    standard="jack_3_5_plain_low_kycon_stx3000",
    detail=["No nut: a plain upright nose in a round hole of the leaning wall."],
    refs=[("FRONT", "straight on"), ("U_LOW", "on a real unit"), ("L1", "front line drawing"), ("M28", "what it is for")],
    build=["Hole 6.5 mm in the front wall, shared 3.5 mm socket behind it."],
)

# ---- 10 PLACES ----------------------------------------------------------------------------------------------------------------------
P.place("shell", "shell", BASE_X, BASE_Y, 0, note="the outline already counts from the desk")
P.place("top_cover", "deck_face", W / 2, D / 2, H - 2.0)
P.place(
    "bottom_plate",
    "bottom_plate",
    under(158.9, "middle of the opening"),
    under(96.25, "middle of the opening"),
    FOOT,
    parent="shell",
)
for n, x in ((1, 122.3), (2, 195.2)):
    P.place("gloss_inlay", f"gloss_inlay_{n}", flat(x), flat(42.65), H - 1.05, parent="shell")
for n, (x, y) in enumerate(((22.3, 18.1), (295.1, 18.1), (20.7, 169.5), (296.8, 169.5)), 1):
    P.place("foot", f"foot_{n}", under(x), under(y), 0, parent="bottom_plate")
for n, (x, y) in enumerate(SCREWS, 1):
    P.place(
        "case_screw",
        f"case_screw_{n}",
        under(x),
        under(y),
        FOOT + 2.4,
        parent="bottom_plate",
        face="bottom",
        note="head sunk 0.3 mm (est)",
    )
P.place("underside_label", "underside_label", under(158.4), under(59.9), FOOT, parent="bottom_plate", face="bottom")

mean = "mean of both decks"
DECK_KEYS = (  # piece, id, x and y on the left deck, name, extra
    ("key_loop", "loop", 9.25, 104.6, "Loop on / off", dict(cap_text="loop", sublabel="vinyl", manual_ref=3)),
    ("key_stem", "instrumental", 9.21, 118.4, "Instrumental stem", dict(cap_icon="note", manual_ref=3)),
    ("key_stem", "vocals", 23.02, 118.42, "Vocals stem", dict(cap_icon="mic", manual_ref=3)),
    ("key_shift", "shift", 16.08, 131.78, "Shift", dict(cap_text="shift", manual_ref=1)),
    ("key_mode", "hot_cue", 40.67, 131.62, "Pad mode: hot cue", dict(cap_text="hot cue", sublabel="loop", manual_ref=5)),
    ("key_mode", "fx", 65.27, 131.68, "Pad mode: fx", dict(cap_text="fx", sublabel="sampler", manual_ref=5)),
    ("key_sync", "sync", 16.09, 144.55, "Sync", dict(cap_text="sync", manual_ref=1)),
    ("key_cue", "cue", 16.08, 160.5, "Cue", dict(cap_text="cue", manual_ref=1)),
    ("key_play", "play", 16.13, 177.7, "Play / pause", dict(cap_icon="play_pause", manual_ref=1)),
    ("pad", "pad_1", 40.75, 149.4, "Pad 1", dict(corner_text="1", manual_ref=5)),
    ("pad", "pad_2", 65.33, 149.4, "Pad 2", dict(corner_text="2", manual_ref=5)),
    ("pad", "pad_3", 40.75, 174.05, "Pad 3", dict(corner_text="3", manual_ref=5)),
    ("pad", "pad_4", 65.33, 174.05, "Pad 4", dict(corner_text="4", manual_ref=5)),
)
TEMPO_X = dict(deck_left=89.05, deck_right=300.9)  # slot, tray and cap: the only pieces that lie .3 farther apart than DECK
TEMPO_Y = dict(deck_left=152.35, deck_right=152.8)  # caps as they stand on the studio pictures; the middle of the slot is 152.99
for s, dx in (("deck_left", 0.0), ("deck_right", DECK)):
    jx, jy = 52.95 + dx, 63.35
    turn = (
        249 if dx == 0 else 0
    )  # the wheels stand like this on the straight-on picture (read from the centre mark; the facets agree within 1.5 degrees)
    P.put("jog_cone", f"{s}.jog", (tri(jx, mean), tri(jy, mean)), s, "Jog wheel", rot_deg=turn, manual_ref=4)
    P.place("jog_plate", f"{s}.jog_plate", tri(jx, mean), tri(jy, mean), H + 12.5, parent=f"{s}.jog", rot=turn)
    P.place("jog_well", f"{s}.jog_well", flat(jx, mean), flat(jy, mean), H - 2.05, parent="shell")
    for part, id, x, y, name, kw in DECK_KEYS:
        P.put(part, f"{s}.{id}", (flat(x + dx, mean), flat(y, mean)), s, name, **kw)
    P.place("shift_plate", f"{s}.shift_plate", flat(16.08 + dx, mean), flat(131.78, mean), H + 1.85, parent=f"{s}.shift")
    tx = TEMPO_X[s]
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        (flat(tx), flat(TEMPO_Y[s], "place of its slide on the pictures")),
        s,
        "Tempo fader",
        label="tempo",
        slot=dict(x=tx, y0=132.25, y1=173.74, w=2.86),
        orientation="vertical",
        manual_ref=2,
    )
    P.place("tempo_stem", f"{s}.tempo_stem", flat(tx), flat(TEMPO_Y[s]), H - 5.2, parent=f"{s}.tempo")
    P.place("tempo_tray", f"{s}.tempo_tray", flat(tx), flat(152.8, mean), H - 4.05, parent="shell")
    shift = lambda pts: [[round(x - DECK + dx, 2), y] for x, y in pts]
    for id, part, pts, name, lamp in (
        ("align_left", "led_beat_left", BEAT_L, "Beat align, left arrow", "turn the jog clockwise"),
        ("align_right", "led_beat_right", BEAT_R, "Beat align, right arrow", "turn the jog counterclockwise"),
        ("tempo_up", "led_tempo_up", TEMPO_UP, "Tempo arrow up", "move the fader up"),
        ("tempo_down", "led_tempo_down", TEMPO_DOWN, "Tempo arrow down", "move the fader down"),
    ):
        q = shift(pts)
        x, y = middle(q)
        P.put(
            part,
            f"{s}.{id}",
            (flat(x), flat(y)),
            s,
            name,
            z_base=H - 0.65,
            triangle_mm=q,
            function=lamp,
            leds=dict(count=1, pitch=1, y0=round(y, 2), colors=["#f8021c"], lit=0, shape="triangle"),
            manual_ref=8,
        )
    P.put(
        "led_tempo_centre",
        f"{s}.tempo_centre",
        (flat(101.75 + dx, mean), flat(152.97, mean)),
        s,
        "Tempo centre lamp",
        z_base=H - 0.65,
        leds=dict(count=1, pitch=1, y0=152.97, colors=["#05fc73"], lit=1, shape="rect", w=2.85, d=1.15),
        manual_ref=2,
    )
    P.put("led_dot", f"{s}.lamp_dot", (flat(77.15 + dx, mean), flat(153.0, mean)), s, "Round lamp", z_base=H - 0.65)

mean = "mean of both channels"
DOTS = dict(dots=11, r_mm=8.47, first_deg=-140, step_deg=28, dot_mm=0.85, end_dot_mm=1.1)
FDOTS = dict(dots=11, r_mm=9.65, first_deg=-150, step_deg=30, dot_mm=0.9)
KNOBS = (
    ("knob_eq", "high", 122.08, 25.22, "HIGH; with SHIFT gain", "high / gain", DOTS, 7),
    ("knob_eq", "mid", 122.05, 48.88, "MID", "mid", DOTS, 7),
    ("knob_eq", "low", 122.06, 72.32, "LOW", "low", DOTS, 7),
    ("knob_filter", "filter", 121.98, 96.08, "FILTER", "filter", FDOTS, 7),
)


def white_core(id, x, y):
    P.place("knob_core", f"{id}_core", flat(x), flat(y), H, parent=id)


for n, dx in ((1, 0.0), (2, CHANNEL)):
    P.put(
        "key_load",
        f"mixer.load_{n}",
        (flat(122.2 + dx, mean), flat(9.2, mean)),
        "mixer",
        f"Load to deck {n}",
        cap_text="load",
        manual_ref=6,
    )
    for part, id, x, y, name, word_, scale, ref in KNOBS:
        P.put(
            part,
            f"mixer.{id}_{n}",
            (tri(x + dx, mean), tri(y, mean)),
            "mixer",
            f"{name}, channel {n}",
            sublabel=word_,
            scale=scale,
            manual_ref=ref,
        )
        if part == "knob_eq":
            white_core(f"mixer.{id}_{n}", x + dx, y)
    P.place("filter_ring", f"mixer.filter_{n}_ring", tri(121.98 + dx), tri(96.08), H + 14.5, parent=f"mixer.filter_{n}")
    P.put(
        "key_mixer",
        f"mixer.cue_{n}",
        (flat(122.25 + dx, mean), flat(113.6, mean)),
        "mixer",
        f"Headphone cue, channel {n}",
        cap_icon="headphones",
        manual_ref=8,
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{n}",
        (flat(121.96 + dx, "0.3 beside the middle of the slot"), flat(150.05, "place of its slide on the pictures")),
        "mixer",
        f"Volume fader, channel {n}",
        slot=dict(x=122.25 + dx, y0=129.92, y1=171.32, w=2.82),
        orientation="vertical",
        manual_ref=9,
    )
    P.place("fader_stem", f"mixer.fader_{n}_stem", flat(122.25 + dx), flat(150.05), H - 2.5, parent=f"mixer.fader_{n}")
P.put(
    "knob_browse", "mixer.browse", (tri(158.83), tri(24.75)), "mixer", "Browser: turn and push", sublabel="browser", manual_ref=6
)
P.place("browse_metal_ring", "mixer.browse_metal_ring", tri(158.83), tri(24.75), H + 13.75, parent="mixer.browse")
P.place("browse_light_ring", "mixer.browse_light_ring", flat(158.83), flat(24.75), H - 1.5, parent="shell")
P.put(
    "key_assist",
    "mixer.assist",
    (flat(158.72), flat(48.4)),
    "mixer",
    "Assist. / Prep.",
    cap_mark="list icon: four dots and four lines",
    sublabel="assist. / prep.",
    manual_ref=6,
)
for id, x, y, name, word_ in (
    ("master", 158.85, 72.44, "Master level", "master"),
    ("headphones", 158.89, 95.92, "Headphones level", "headphones"),
):
    P.put("knob_level", f"mixer.{id}", (tri(x), tri(y)), "mixer", name, sublabel=word_, scale=DOTS, manual_ref=8)
    white_core(f"mixer.{id}", x, y)
P.put(
    "key_mixer",
    "mixer.cue_master",
    (flat(158.72), flat(113.7)),
    "mixer",
    "Headphone cue, master",
    cap_text="master",
    manual_ref=8,
)
P.put(
    "key_mixer",
    "mixer.guide",
    (flat(158.71), flat(129.9)),
    "mixer",
    "Beatmatch guide on / off",
    cap_mark="two arrow heads that point outward",
    sublabel="beatmatch guide",
    manual_ref=8,
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    (flat(158.45, "place of its slide on the pictures"), flat(179.43, "0.3 beside the middle of the slot")),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    z_base=H - 1.85,
    manual_ref=9,
    slot=dict(y=179.1, x0=138.9, x1=178.5, w=2.8),
    cap=dict(
        w=tri(7.9, "short side now lies left to right"),
        d=tri(15.1, "long side now lies rear to front"),
        h=front(14.2, "top above the deck face: 13.85 on the straight front, 14.2 to 14.5 on the angled pictures", 0.3),
        color="#2a2a2c",
        finish="satin",
        line="over the top and down both ends",
        line_color="#f4f5f4",
    ),
)
P.place("fader_stem", "mixer.crossfader_stem", flat(158.45), flat(179.1), H - 4.5, rot=90, parent="mixer.crossfader")

wall_y = lambda z: round(-1.3 * (24.97 - z) / 22.87, 2)  # the rear wall leans: 1.3 mm behind the top edge at the base
for side, colour in (("r", "red"), ("l", "white")):
    x = RCA[side]
    P.put(
        "rca_socket",
        f"rear.master_{side}",
        (rear(x), rear(16.7)),
        "rear",
        f"Master out, {'right' if side == 'r' else 'left'}",
        face="rear",
        face_y=wall_y(16.7),
        label=side.upper(),
        group_label="MASTER",
        style=f"rca_{colour}",
        manual_ref=10,
    )
    P.place(
        f"rca_insert_{colour}",
        f"rear.insert_{side}",
        rear(x),
        wall_y(16.7),
        rear(16.7),
        face="rear",
        parent=f"rear.master_{side}",
    )
P.place("rca_screw", "rear.rca_screw", rear(168.2), wall_y(16.75), rear(16.75), face="rear", parent="shell")
P.place(
    "socket_panel",
    "rear.socket_panel",
    rear(PANEL_X),
    round(wall_y(PANEL_Z) + 1.997, 2),
    rear(PANEL_Z - 0.11),
    face="rear",
    axis=(0, -0.9984, 0.0567),
    parent="shell",
    note="leans with the wall; its base lies 2 mm inside, so that its face is flush",
)
P.place("cable_boot", "rear.cable_boot", rear(99.9), wall_y(8), rear(8.0), face="rear", parent="shell")
P.place(
    "usb_cable",
    "rear.usb_cable",
    rear(99.9),
    wall_y(8) - 12.0,
    rear(8.0),
    face="rear",
    parent="rear.cable_boot",
    note="short straight piece; bend it as you like",
)
P.place(
    "cable_ferrite",
    "rear.cable_ferrite",
    rear(99.9),
    wall_y(8) - 12.0 - TO_CORE,
    rear(8.0),
    face="rear",
    parent="rear.usb_cable",
    note="the cable runs through it; on the desk it lies 7 mm high",
)
P.place(
    "usb_c_plug",
    "rear.usb_plug",
    rear(99.9),
    wall_y(8) - 12.0 - STUB,
    rear(8.0),
    face="rear",
    parent="rear.usb_cable",
    note="at the free end of the cable, wherever that lies",
)
P.put(
    "phones_jack", "front.phones", (front(205.9), front(15.3)), "front", "Headphones", face="front", face_y=191.05, manual_ref=12
)


# ---- 11 PRINTING: rect = [x0, y0, x1, y1] round the ink; level = height above the deck of the surface that carries it -------
# Places and sizes are those of real units: five photos laid flat with solved cameras, each print searched for with its picture from the straight studio view
# (median of 2 to 9 readings, +-0.2 mm). On real units both decks and both channels carry the same printing. The studio pictures of the maker differ: larger
# signs on the keys, a tempo scale 18.5 instead of 14.9 mm wide, smaller deck numbers, single words up to 0.8 mm elsewhere (see gaps).
def word(text, x0, y0, x1, y1, src=UNITS, face="top", color=WHITE, **k):
    """rect = the ink of the whole word; size_mm = height of a capital, text_size = font size, both worked out from the letters that the word has (Arial proportions)"""
    up = 0.716 if any(c in "bdfhikl/" or c.isupper() or c.isdigit() for c in text) else 0.66 if "t" in text else 0.53
    em = (y1 - y0) / (up + (0.21 if any(c in "gjpqy" for c in text) else 0.01))
    P.print(
        "printed_text",
        [x0, y0, x1, y1],
        src,
        face,
        text=text,
        size_mm=round(0.716 * em, 2),
        text_size=round(em, 2),
        color=color,
        **k,
    )


def bar(x0, y0, x1, y1, color=WHITE, src=UNITS, **k):
    P.print("printed_line", [x0, y0, x1, y1], src, color=color, **k)


def shape(pts, color, src=UNITS, **k):
    P.print(
        "printed_shape",
        [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
        src,
        points=pts,
        color=color,
        **k,
    )


ICONS = dict(  # outlines read at half brightness, mm from the upper left corner of the icon; the first one is the edge, the others are holes in it
    note=[
        "3.22,0.06 3.07,0.00 2.87,0.00 1.22,0.23 1.05,0.35 1.02,0.66 1.07,2.35 0.95,2.50 0.62,2.50 0.45,2.56 0.12,2.88 0.00,3.16 0.00,3.36 0.09,3.58 0.24,3.75 0.49,3.88 0.74,3.88 0.99,3.80 1.19,3.66 1.30,3.51 1.42,3.18 1.44,1.76 1.40,1.55 1.45,1.36 1.64,1.26 2.19,1.21 2.75,1.08 2.94,1.11 3.02,1.25 3.00,1.81 3.04,2.08 2.90,2.21 2.57,2.21 2.19,2.48 1.99,2.85 1.99,3.15 2.24,3.48 2.54,3.63 2.75,3.61 3.10,3.45 3.24,3.31 3.39,3.01 3.35,1.95 3.39,0.35 3.34,0.20",
        "0.87,2.88 1.05,3.06 1.04,3.25 0.75,3.51 0.50,3.50 0.37,3.31 0.40,3.11 0.59,2.93 0.75,2.86",
        "2.80,2.56 2.99,2.71 3.00,2.95 2.77,3.21 2.55,3.25 2.35,3.08 2.35,2.86 2.52,2.66 2.65,2.58",
        "3.00,0.45 2.99,0.61 2.82,0.71 1.67,0.91 1.49,0.90 1.39,0.80 1.42,0.65 1.52,0.56 2.39,0.45 2.74,0.35 2.89,0.35",
    ],
    mic=[
        "6.39,0.90 6.22,0.59 6.00,0.35 5.77,0.19 5.37,0.07 4.95,0.07 4.59,0.00 4.30,0.20 3.84,0.87 3.72,0.97 1.09,2.29 0.34,2.60 0.05,2.87 0.00,3.00 0.04,3.34 0.17,3.57 0.34,3.75 0.49,3.84 0.67,3.87 1.04,3.72 1.64,3.59 4.20,2.74 4.50,2.59 4.64,2.59 4.99,2.70 5.35,2.70 5.52,2.77 5.70,2.75 5.85,2.65 6.22,2.17 6.39,1.80 6.47,1.49 6.47,1.19",
        "0.47,2.94 0.60,2.99 0.80,3.35 0.82,3.50 0.74,3.59 0.52,3.55 0.34,3.32 0.34,3.05",
        "4.24,2.15 4.20,2.30 4.07,2.39 1.60,3.22 1.35,3.35 1.20,3.34 1.12,3.27 0.90,2.87 0.92,2.74 1.04,2.64 3.72,1.37 3.89,1.47",
        "4.29,0.87 4.37,0.87 4.49,1.00 4.52,1.14 5.02,2.14 5.02,2.27 4.95,2.32 4.75,2.29 4.59,2.12 4.15,1.24 4.14,1.04",
        "4.70,0.50 4.77,0.50 4.99,0.80 5.47,1.89 5.65,2.15 5.65,2.29 5.59,2.35 5.50,2.34 5.34,2.14 5.27,1.90 4.69,0.77 4.65,0.55",
        "5.30,0.49 5.44,0.49 5.75,0.67 6.07,1.07 6.14,1.47 6.07,1.80 5.99,1.90 5.85,1.89 5.74,1.75 5.47,1.05 5.25,0.69 5.24,0.55",
    ],
    phones=[
        "0.00,2.95 0.00,3.15 0.10,3.57 0.50,4.07 0.74,4.20 1.04,4.22 1.24,4.38 1.39,4.43 1.57,4.40 1.70,4.28 1.75,4.15 1.75,2.80 1.79,2.47 1.64,2.05 1.55,1.98 1.32,1.97 1.24,1.92 1.20,1.70 1.25,1.47 1.47,1.12 1.74,0.85 2.14,0.63 2.69,0.50 3.15,0.55 3.52,0.68 3.95,0.95 4.22,1.25 4.30,1.43 4.39,1.88 4.34,1.93 4.10,1.92 3.95,1.98 3.80,2.32 3.77,3.32 3.84,4.20 3.89,4.32 4.02,4.42 4.22,4.43 4.59,4.22 4.80,4.25 5.17,4.05 5.40,3.82 5.62,3.30 5.60,2.80 5.44,2.42 5.09,1.97 4.87,1.17 4.64,0.82 4.34,0.50 4.07,0.30 3.72,0.15 2.89,0.00 2.52,0.02 2.05,0.12 1.62,0.28 1.37,0.45 1.15,0.68 0.89,1.10 0.69,1.58 0.64,1.95 0.29,2.32 0.12,2.57"
    ],
    front=[
        "3.38,0.18 2.72,0.00 2.38,0.00 1.65,0.15 1.23,0.35 0.82,0.65 0.38,1.20 0.13,1.67 0.00,2.47 0.03,3.90 0.08,4.32 0.32,4.87 0.58,5.15 0.83,5.33 1.27,5.52 1.37,5.52 1.45,5.43 1.43,3.28 1.32,3.15 0.88,3.13 0.53,2.87 0.42,2.57 0.48,1.98 0.73,1.48 1.22,0.92 1.58,0.68 2.33,0.43 3.00,0.53 3.43,0.72 3.67,0.88 4.13,1.40 4.33,1.75 4.43,2.08 4.47,2.55 4.32,2.83 3.98,3.05 3.58,3.10 3.47,3.27 3.47,5.23 3.52,5.37 3.70,5.43 4.05,5.30 4.48,4.93 4.70,4.63 4.88,3.97 4.90,2.78 4.83,1.92 4.67,1.42 4.28,0.85 4.03,0.57"
    ],
)


def icon(name, x, y, what, size=1.0, face="top", src=UNITS, color=WHITE, **k):
    """a printed sign from ICONS with its upper left corner at x, y (on the front wall y is a height above the desk); size: 1 = as large as on the studio picture"""
    up = -1 if face != "top" else 1
    lines = [
        [[round(x + size * float(a), 2), round(y + up * size * float(b), 2)] for a, b in (q.split(",") for q in o.split())]
        for o in ICONS[name]
    ]
    X, Y = [p[0] for o in lines for p in o], [p[1] for o in lines for p in o]
    P.print(
        "printed_icon",
        [min(X), min(Y), max(X), max(Y)],
        src,
        face,
        icon=what,
        outlines=lines,
        color=color,
        note="closed outlines: the first is the edge, the others are holes in it",
        **k,
    )


def dots(cx, cy, r, dot, angles, color=WHITE):
    P.print(
        "printed_dots",
        [cx - r, cy - r, cx + r, cy + r],
        UNITS,
        centre=[cx, cy],
        r_mm=r,
        dot_mm=dot,
        angles_deg=angles,
        color=color,
        note="angles from the rear, clockwise seen from above",
    )


arc = lambda cx, cy, r, a0, a1: [
    [round(cx + r * math.sin(math.radians(a)), 2), round(cy - r * math.cos(math.radians(a)), 2)]
    for a in [a0 + (a1 - a0) * i / 8 for i in range(9)]
]
ON = lambda what, level: dict(on=what, level=level)

for x0, x1, y1 in ((107.2, 108.2, 183.6), (209.3, 210.4, 183.6), (136.4, 137.5, 84.0), (179.5, 181.0, 84.0)):
    P.print("recess", [x0, 1.4, x1, y1], "FLAT", color="#040405", note="groove, not ink: see body.seams")
for x in (122.3, 195.2):
    P.print(
        "printed_fill",
        [x - 14.2, 1.6, x + 14.2, 83.7],
        "FLAT",
        color="#0c0c0d",
        corner_r=0.2,
        finish="gloss",
        note="not ink: the gloss_inlay piece",
    )
    bar(x - 14.2, 83.8, x + 14.2, 84.6, "#77787a", note="not ink: bright lower lip of the inlay")
for s, dx in (("deck_left", 0.0), ("deck_right", DECK)):  # both decks; x as on the right deck
    X = lambda v: round(v - DECK + dx, 2)
    w = lambda t, x0, y0, x1, y1, **k: word(t, X(x0), y0, X(x1), y1, **k)
    jx, jy = 52.95 + dx, 63.35
    P.print(
        "recess_ring",
        [jx - 48.05, jy - 48.05, jx + 48.05, jy + 48.05],
        "FLAT",
        dia=96.1,
        inner_dia=88.7,
        color="#0f0f0f",
        note="the jog_well piece",
    )
    for r0, r1, z, what in ((35.0, 36.2, 13.0, "white ring"), (2.75, 4.8, 12.75, "centre ring, without the notch of the mark")):
        P.print(
            "printed_arc",
            [jx - r1, jy - r1, jx + r1, jy + r1],
            "FLAT",
            centre=[jx, jy],
            r_inner=r0,
            r_outer=r1,
            w_centre=round(r1 - r0, 2),
            w_ends=round(r1 - r0, 2),
            arcs=[dict(a0=0, a1=360)],
            color="#f2f2f2",
            note=what,
            **ON(f"{s}.jog", z),
        )
    w("loop", 218.0, 103.15, 223.6, 105.65, color="#12a8ff", **ON(f"{s}.loop", 2.1))
    P.print(
        "printed_box",
        [X(215.25), 110.4, X(225.5), 113.5],
        UNITS,
        color="#eceeec",
        corner_r=0.1,
        note="white printed plate with a dark word: second use of LOOP with SHIFT",
    )
    w("vinyl", 217.65, 110.6, 222.95, 113.2, color="#3a3a3c")
    icon("note", X(219.35), 116.58, "two joined notes", 0.81, color="#12a8ff", **ON(f"{s}.instrumental", 2.12))
    icon("mic", X(231.45), 116.72, "hand microphone, head at the upper right", 0.79, color="#12a8ff", **ON(f"{s}.vocals", 2.12))
    for pts in (BEAT_L, BEAT_R):
        shape([[X(x), y] for x, y in pts], "#8a8a8a", note="not ink: window of a beat align arrow, shown unlit; lit #f8021c")
    w("beat align", 257.95, 117.9, 271.2, 121.05)
    w("shift", 225.4, 131.15, 229.8, 133.05, color="#5a5a5c", note="capitals on the studio pictures", **ON(f"{s}.shift", 2.17))
    w("hot cue", 247.5, 130.55, 256.4, 132.65, **ON(f"{s}.hot_cue", 2.15))
    w("fx", 275.55, 130.57, 277.75, 132.62, **ON(f"{s}.fx", 2.15))
    bar(X(242.9), 136.6, X(245.6), 136.95)
    w("loop", 245.8, 135.55, 250.85, 138.2, note="second use of hot cue with SHIFT")
    bar(X(267.5), 136.75, X(270.2), 137.1)
    w("sampler", 270.3, 135.65, 280.25, 138.3, note="second use of fx with SHIFT")
    w("sync", 224.4, 143.83, 230.4, 145.93, color="#fb065d", **ON(f"{s}.sync", 2.15))
    w("cue", 225.07, 159.71, 229.77, 161.33, color="#fd7d4d", **ON(f"{s}.cue", 2.15))
    lit = dict(color="#02e08f", **ON(f"{s}.play", 2.17))
    shape(
        [[X(223.95), 176.85], [X(226.05), 177.93], [X(223.95), 179.0]],
        text="play/pause",
        note="play triangle; slash and two bars beside it",
        **lit,
    )
    shape([[X(227.42), 176.5], [X(227.92), 176.5], [X(227.15), 179.35], [X(226.65), 179.35]], note="slash", **lit)
    for a, b in ((228.72, 229.68), (230.1, 231.05)):
        bar(X(a), 176.78, X(b), 179.12, note="pause bar", **lit)
    for t, x0, y0, x1, y1 in (
        ("1", 259.2, 155.05, 259.95, 157.7),
        ("2", 283.15, 154.9, 284.8, 157.65),
        ("3", 258.65, 179.55, 260.25, 182.2),
        ("4", 282.9, 179.45, 284.9, 182.15),
    ):
        w(t, x0, y0, x1, y1, color="#10304a", **ON(f"{s}.pad_{t}", 2.07))
    w("tempo", 296.35, 124.9, 305.15, 127.9, level=-2.55)
    tx = TEMPO_X[s]
    P.print(
        "recess",
        [round(tx - 1.43, 2), 132.25, round(tx + 1.43, 2), 173.74],
        "FLAT",
        color="#020203",
        note="not ink: slot in the tray floor",
        level=-2.55,
    )
    for i, y in enumerate((134.69, 138.33, 141.84, 145.35, 148.86, 152.73, 156.48, 159.99, 163.53, 167.08, 170.75)):
        t = 1.0 if i == 5 else 0.65 if i in (0, 10) else 0.42
        for a, b in ((-7.45, -1.8), (1.75, 7.45)):
            bar(round(tx + a, 2), round(y - t / 2, 2), round(tx + b, 2), round(y + t / 2, 2), level=-2.55)
    bar(X(312.05), 134.13, X(314.85), 134.93, note="minus")
    bar(X(311.97), 170.32, X(314.74), 171.08, note="plus, lying arm")
    bar(X(312.98), 169.33, X(313.72), 172.07, note="plus, upright arm")
    for pts in (TEMPO_UP, TEMPO_DOWN):
        shape([[X(x), y] for x, y in pts], "#576e74", note="not ink: window of a tempo arrow, shown unlit; lit #f8021c")
    P.print(
        "printed_fill",
        [X(311.88), 152.39, X(314.73), 153.55],
        "FLAT",
        color="#05fc73",
        corner_r=0.57,
        note="not ink: tempo centre lamp",
    )
    P.print(
        "printed_dots",
        [X(287.97), 152.27, X(289.42), 153.73],
        "FLAT",
        points=[[X(288.7), 153.0]],
        dot_mm=1.45,
        color="#f0f0f0",
        note="not ink: round lamp",
    )
    band = arc(jx, jy, 50.2, 25.2, 53.3) + arc(jx, jy, 53.3, 48.2, 29.6)
    P.print(
        "printed_arc",
        [min(p[0] for p in band), min(p[1] for p in band), max(p[0] for p in band), max(p[1] for p in band)],
        UNITS,
        centre=[jx, jy],
        r_inner=50.2,
        r_outer=53.3,
        w_centre=3.1,
        w_ends=3.1,
        arcs=[dict(a0=27.4, a1=50.75)],
        outline=band,
        color="#f4f5f4",
        note="white band along the jog; its ends are cut slanting, outline gives the true corners",
    )
    P.print(
        "printed_arc_text",
        [min(p[0] for p in band), min(p[1] for p in band), max(p[0] for p in band), max(p[1] for p in band)],
        UNITS,
        centre=[jx, jy],
        r_mm=50.9,
        from_deg=31.5,
        to_deg=47.5,
        size_mm=1.8,
        text="- SEARCH +",
        color="#121214",
        note="dark letters on the white band",
    )
for t, x0, y0, x1, y1 in (("1", 11.05, 15.3, 14.35, 22.5), ("2", 221.3, 15.5, 226.2, 22.9)):
    word(t, x0, y0, x1, y1, color="#c6c8ca", note="deck number", weight="bold", stroke_mm=1.45)
P.brand(
    [260.6, 5.45, 311.85, 8.65],
    UNITS,
    "product name in capitals, 3 mm high; the studio picture has it 1.7 mm nearer to the rear edge",
)

RINGS = (
    (122.5, 24.85),
    (122.48, 48.73),
    (122.35, 72.55),
    (122.3, 96.02),
)  # middle of each printed scale of channel 1 (up to 0.4 mm beside the knob axis)


def small_scale(cx, cy):
    dots(cx, cy, 8.47, 0.85, [28 * i for i in range(-4, 5)])
    dots(cx, cy, 8.47, 1.1, [-140, 140])


for n, dx in ((1, 0.0), (2, CHANNEL)):
    w = lambda t, x0, y0, x1, y1, **k: word(t, round(x0 + dx, 2), y0, round(x1 + dx, 2), y1, **k)
    w("load", 119.5, 7.35, 125.15, 9.85, **ON(f"mixer.load_{n}", 1.65))
    for cx, cy in RINGS[:3]:
        small_scale(round(cx + dx, 2), cy)
    dots(round(RINGS[3][0] + dx, 2), RINGS[3][1], 9.65, 0.9, [30 * i for i in range(-5, 6)])
    w("high / gain", 115.3, 32.8, 129.4, 35.8)
    w("mid", 120.05, 56.6, 124.75, 58.9)
    w("low", 120.2, 80.1, 124.7, 82.4)
    w("filter", 119.3, 105.6, 125.3, 108.05)
    icon("phones", 119.87 + dx, 111.98, "headphones", 0.82, color="#f2fafc", **ON(f"mixer.cue_{n}", 2.0))
    P.print("recess", [120.84 + dx, 129.92, 123.66 + dx, 171.32], "FLAT", color="#020203", note="not ink: slot")
    for y, ends in ((132.64, ((112.13, 120.3), (123.75, 132.65))), (169.05, ((111.97, 120.2), (123.87, 132.75)))):
        [bar(round(p + dx, 2), round(y - 0.34, 2), round(q + dx, 2), round(y + 0.34, 2)) for p, q in ends]
    for y in (137.3, 141.8, 146.3, 150.8, 155.35, 159.85, 164.35):
        [
            bar(round(p + dx, 2), round(y - 0.19, 2), round(q + dx, 2), round(y + 0.19, 2))
            for p, q in ((115.15, 117.7), (126.93, 129.5))
        ]
word("browser", 153.55, 39.45, 164.6, 41.85)
word("assist. / prep.", 149.8, 56.9, 168.2, 59.95)
LIST = (46.54, 47.85, 49.15, 50.46)
P.print(
    "printed_dots",
    [156.58, 46.15, 157.36, 50.85],
    UNITS,
    points=[[156.97, y] for y in LIST],
    dot_mm=0.78,
    color="#f2fafc",
    **ON("mixer.assist", 1.9),
)
for y in LIST:
    bar(157.6, round(y - 0.2, 2), 161.02, round(y + 0.2, 2), "#f2fafc", **ON("mixer.assist", 1.9))
small_scale(158.91, 72.72)
small_scale(158.81, 96.17)
word("master", 154.2, 80.55, 163.7, 82.85)
word("headphones", 150.35, 105.55, 167.45, 108.65)
word("master", 154.6, 113.03, 163.05, 114.96, color="#f2fafc", **ON("mixer.cue_master", 2.0))
word("beatmatch guide", 147.3, 135.3, 170.2, 138.45)
for pts in ([[153.35, 129.3], [157.45, 129.2], [157.05, 130.9]], [[164.0, 129.25], [159.85, 129.2], [160.35, 130.9]]):
    shape(pts, "#f2fafc", note="arrow head", **ON("mixer.guide", 2.0))
for x in (140.62, 158.58, 176.5):
    bar(round(x - 0.34, 2), 168.5, round(x + 0.34, 2), 177.6)
    bar(round(x - 0.34, 2), 180.6, round(x + 0.34, 2), 185.9)
P.print("recess", [138.9, 177.7, 178.5, 180.5], "FLAT", color="#020203", note="not ink: slot of the crossfader")
P.brand([144.9, 146.6, 172.2, 162.8], "FLAT", "maker logo")
P.brand([110.7, 177.3, 133.2, 184.0], "FLAT", "software logo")
P.brand([183.75, 177.85, 206.45, 183.45], UNITS, "software partner logo")
for t, x0, z0, x1, z1 in (
    ("MASTER", 162.7, 21.0, 173.5, 23.0),
    ("R", 181.1, 18.3, 183.0, 20.3),
    ("L", 153.4, 17.95, 154.9, 20.0),
):
    word(t, x0, z0, x1, z1, "REAR", "rear")
OUTER = "+-1.2 mm; the studio picture has it 5 to 6 mm farther to the right (larger x)"
P.brand([269.9, 9.8, 302.2, 17.7], "B_REAR+U_REAR", "software partner logo, " + OUTER, face="rear")
P.brand([199.9, 9.4, 231.7, 18.5], "B_REAR+U_REAR", "software logo, +-1 mm", face="rear")
P.brand([32.3, 5.6, 58.4, 21.8], "B_REAR+U_REAR", "maker logo, " + OUTER, face="rear")
icon("front", 194.15, 18.5, "headphones", face="front", src="FRONT")
P.brand(
    [144.7, 5.5, 171.9, 22.0],
    "FRONT",
    "maker logo with its row of triangles; the straight picture shows it .85 farther left than the four others",
    face="front",
)
P.brand(
    [80.8, 4.9, 110.8, 22.6],
    "B_ANGLE",
    "maker logo; places as [y from the rear edge, height above the desk], +-1 mm; the studio picture has it 6 mm nearer to the rear",
    face="left",
)
P.brand(
    [80.5, 4.5, 111.3, 22.3],
    "RIGHT+U_RIGHT",
    "maker logo; places as [y from the rear edge, height above the desk], +-1.5 mm",
    face="right",
)

# ---- 12 PROOF AND WORDS -----------------------------------------------------------------------------------------------------------------
P.materials = [
    dict(part="shell and deck face", material="ABS (est)", finish="matt black, fine dense grain", color="#1d1d1f", src="FLAT"),
    dict(part="gloss inlays", material="gloss plastic (est)", finish="mirror gloss black", color="#0c0c0d", src="FLAT"),
    dict(part="jog cone", material="plastic", finish="satin graphite metallic paint", color="#2b2b2d", src="RIGHT"),
    dict(part="knob rings", material="chromed plastic", finish="polished, rosy copper tone", color="#b98b82", src="FLAT"),
    dict(
        part="lit keys",
        material="clear plastic with a printed top",
        finish="gloss sides, satin top",
        color="#999ea6 off",
        src="B_DARK+U_MIXER",
    ),
    dict(
        part="printing on the keys", material="ink that lets the light through", finish="satin", color="#aeb5bd off", src="B_DARK"
    ),
]
P.specs = dict(
    power="USB bus, 5 V 0.5 A (label)",
    audio="24 bit / 44.1 kHz, master 5 dBU at 1 kOhm, headphones 5 dBU at 32 Ohm",
    weight_kg=pub(0.9, "SHOP"),
    software="DJUCED, Serato DJ Lite",
    pads="4 for each deck, any colour",
    jog="touch-sensitive top",
)
P.io = [
    dict(panel="rear", what="master out, RCA pair (output 1-2)", count=1),
    dict(panel="rear", what="fixed USB-C 2.0 cable", count=1),
    dict(panel="front", what="headphones, 3.5 mm stereo mini jack (output 3-4)", count=1),
]
P.check("width of the base", 320.3, 320, "SHOP", 0.5)
P.check("depth of the base", 194.9, 195, "SHOP", 0.5)
P.check("foot of the jog against a test that measured 90 mm", 88.7, 90, "BONEDO", 2)
P.check("foot of the jog against the 3.5 inch of a review", 88.7, 88.9, "XFADER", 1)
P.check("overall height, desk to the highest knob", 43.5, 49, "SHOP", 1)
P.extra = dict(
    top_panel=dict(
        wells=[
            dict(id=f"{s}.tempo_tray", rect=[round(x - 9.67, 2), 121.5, round(x + 9.67, 2), 184.05], r=0.6, depth_mm=2.55)
            for s, x in TEMPO_X.items()
        ]
    ),
    front_wall=dict(
        note="points as [x, height above the desk]; the wall is slightly hollow below the crease",
        crease_left=[[14.8, 18.5], [24.9, 16.0], [35.1, 13.8], [47.2, 12.6], [53.3, 12.0], [98.0, 9.0]],
        crease_right=[[264.3, 11.8], [280.5, 13.6], [292.7, 16.0], [300.8, 17.7], [311.0, 19.1]],
        middle=dict(
            x0=104,
            x1=215,
            set_back_mm=0.55,
            face_y_at_z={"3.1": 193.05, "15.3": 191.05, "25.9": 189.13},
            steps=[[101.3, 106.9], [212.5, 217.8]],
        ),
        src="FRONT",
    ),
    lit_state="The studio pictures show the lights on. Pads and keys hot cue, headphone cues and guide are bright, sync is weak, master is off.",
    reference_links=[dict(url=r["url"], shows=r["shows"], reached=False) for r in P.found if r.get("kind") == "page"],
)
P.gaps = [
    "Height: the maker states 49 mm; the highest knob ends 43.5 mm above the desk on five pictures (check 'overall height'). The sibling MK2 shows the same difference, so the published figure must include something else, such as the packing height.",
    "No straight picture of the left or the right end was found: both ends are read from angled pictures, so the logo there is only known to +-1.5 mm.",
    "No inside picture, service manual, exploded view or parts list was found: walls, ribs, shafts and boards are not known.",
    "The white version (M29316000000000) is sold, but every shop picture of it refused to open from here; links are in images.json.",
    "The length of the USB cable is not stated anywhere: about 1.2 m, counted from the turns of the coil on a photo of the box (+-0.3 m). Maker and type of its ferrite core are not known.",
    "Estimates that no picture could settle: depth of the jog well, depth of the hollow in the front wall, thickness of deck, bottom plate and inlays, the hole under each knob.",
    "The manual does not say what the round lamp beside the tempo tray shows.",
    "The studio pictures of the maker and of the software partner differ from the units that shops and reviewers photographed. Real units have narrower clear rims round the black fields of the keys (1.3 mm), signs on the keys only 0.81 to 0.87 times as large, a tempo scale 15 instead of 18.5 mm wide, larger deck numbers, a SEARCH band 1 mm nearer to the jog, the product name 1.7 mm farther forward and the outer logos of the rear and the left end 5 to 6 mm elsewhere. Two different units agree with each other, so the packet follows them. Shapes and places of all moving pieces are the same on both.",
    "The vector drawings in the leaflet are simplified by hand (several keys are off by 1 mm), so every number comes from pictures and the drawings only confirm what exists.",
]
P.brief = dict(
    summary="Small two-deck controller: matt black shell with leaning walls, faceted graphite jog cones with a white ring, clear keys that glow round black tops, sky-blue pads and copper-chrome rings on three knobs.",
    start_from="The Inpulse 200 MK2 (`djcontrol-inpulse-200-mk2`): same shell (317.57 x 189.68 top face, same feet, same jog size). New on the MK3: black centre instead of a grey plate, two gloss inlays, three-band EQ, new knobs and caps, clear blue keys, stem keys, one LOAD key for each deck in a wider hole.",
    new_shapes=[
        "Jog cone with 24 twisted facets: 12 triangles on their tips and 12 four-sided faces between them.",
        "Knob with a white core: skirt and pointer in one, black or grey fluted body over it.",
        "Copper-chrome rings over dark spun discs on the browser and filter knobs.",
        "Clear key blocks with a black printed top: a rim 1.3 mm wide and the letters glow.",
        "Scooped tempo cap with a white line over the ridge, in a sunk tray.",
        "Front wall with a set-back middle section and a crease that sweeps to both corners.",
        "USB cable with a ferrite core 83 mm behind the rear wall boot.",
    ],
)
P.play = [
    "PLAY/PAUSE, CUE, SYNC, SHIFT: transport of a deck; SHIFT gives the second use of a control.",
    "LOOP: loop on or off; with SHIFT vinyl mode for the jog.",
    "Stem keys: only instruments (note) or only vocals (microphone); with SHIFT they halve or double the loop.",
    "Jog: touch the top to scratch, turn the edge to nudge; with SHIFT search through the track.",
    "hot cue / fx choose what the four pads do; with SHIFT loop and sampler.",
    "Tempo fader: up is slower, down is faster; the green lamp marks the middle.",
    "Red arrows (beatmatch guide): which way to move the tempo fader and to turn the jog.",
    "Browser: turn to scroll, push to open; its ring shows energy or beat. LOAD puts the track on a deck. ASSIST./PREP.: track suggestions or the prepare list.",
    "HIGH/GAIN, MID, LOW, FILTER, headphone key and volume fader for each channel; MASTER and HEADPHONES levels; crossfader between the decks.",
    "All lights run a short show when the USB cable is plugged in.",
]
if os.path.exists(f"{P.raw}/work/flat-check.json"):  # made by camera.py flat, after a first run of this file
    P.flat_file(
        "FLAT",
        "work/flat-check.json",
        note="This quick comparison knows no heights. The ten pieces above 0.5 mm are tall caps and knobs whose tops the camera sees shifted outward, SHIFT where the search locks on the white plate on the key, and LOAD where it locks on the dark hole. Their places in the packet were read with solved cameras at the height of the piece; the Blender test lies on the pictures.",
    )
for k, f, name in (
    ("HIGH", "high", "High front view"),
    ("FLAT", "flat", "Straight top"),
    ("RIGHT", "right", "Front and right end"),
    ("LEFT", "left", "Front and left end"),
    ("FRONT", "front", "Straight front"),
    ("REAR", "rear", "Straight rear"),
    ("U_LEFT", "photo-left", "Photo of a real unit, left"),
    ("U_RIGHT", "photo-right", "Photo of a real unit, right"),
    ("B_TOP", "b12", "Photo of a real unit, nearly from above"),
    ("B_ANGLE", "b09", "Photo of a real unit, front and left end"),
    ("B_TITLE", "b00", "Photo of a real unit, low from the front"),
    ("B_REAR", "b01", "Photo of a real unit, rear with cable"),
):
    P.camera_file(k, f"work/cam-{f}.json", name=name)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
