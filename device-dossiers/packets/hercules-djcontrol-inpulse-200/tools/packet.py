"""Hercules DJControl Inpulse 200, first version of 2018: packet.
Run:  MEASURE_KIT=<kit folder> python tools/packet.py [out folder]     (needs the private raw folder, see sources.json)

  1 SOURCES   2 READING and SHAPES (helpers for profile.solids, words: SHAPES.md of the kit)   3 BODY AND CASE PIECES   4 JOG   5 KNOBS
  6 KEYS AND PADS   7 SLIDERS   8 LAMPS   9 REAR, FRONT, CABLE   10 PLACES   11 PRINTING   12 PROOF AND WORDS
Places: x from the left, y from the rear edge of the top face, both in mm; heights z count from the top face unless a line says "desk".
The right deck is the left deck moved by DECK mm, channel 2 is channel 1 moved by CHANNEL mm: the same mouldings, not mirrored.
Shell, jog cone, sockets, feet and screws are the same mouldings as on the Inpulse 200 MK3. That was tested here, not assumed: ten pictures of this
first version were solved with that layout (key centres and jog rings off by 0.07 to 0.23 mm), the underside photo with its ten screws (0.35 mm).
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "hercules-djcontrol-inpulse-200"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1 SOURCES ---------------------------------------------------------------------------------------------------------------
STUDIO = {  # studio pictures of the maker
    "FLAT": ("sera_top-down-flat-xl.jpg", "straight-on top view, 1800 px, lights on", 0.2),
    "LEFT": ("sera_top-left-angle-xl.jpg", "front and left end, 1800 px", 0.25),
    "RIGHT": ("co_inpulse200_3-4right-1.png", "front and right end", 0.3),
    "FRONT": ("sera_front-xl.jpg", "straight front, 1800 px", 0.3),
    "REAR": ("sera_back-xl.jpg", "straight rear, 1800 px", 0.3),
    "BLACK": ("sera_hero-xl.jpg", "top view on black", 0.4),
    "S_BROWSE": ("sonovente_63955_6.jpg", "straight-on close up: browser, ASSISTANT, LOAD, GAIN, HIGH", 0.1),
    "S_ALIGN": ("sonovente_63955_11.jpg", "straight-on close up: beat align arrows, mode keys, pads", 0.1),
    "S_GUIDE": ("sonovente_63955_12.jpg", "straight-on close up: MASTER and BEATMATCH GUIDE keys", 0.1),
    "S_TEMPO": ("sonovente_63955_13.jpg", "straight-on close up: tempo tray, scale and arrows", 0.1),
    "S_LEFT": ("djuced_inpulse200_3-4_left.png", "front and left end", 0.5),
    "D_MIXER": ("djuced_Inpulse-200-mixer.png", "mixer with numbers", 0.5),
    "D_DECK": ("djuced_Inpulse-200-deck.png", "deck with numbers", 0.5),
}
for k, (f, what, tol) in STUDIO.items():
    P.source(k, f, title=f"Studio picture: {what}", tag="photo", tol=tol)
CC = "cashconverters_hercules-djcontrol-inpulse-200_CC049_E734560-0_"
UNIT = {  # photos of real units
    "U_TOP": (CC + "0.jpg", "used unit from the front and above, lights off, 3264 px"),
    "U_REAR": (CC + "1.jpg", "used unit from behind, 3264 px"),
    "U_LEFT": (CC + "2.jpg", "used unit, left end and front, low camera, 3264 px"),
    "U_BOTTOM": (CC + "3.jpg", "used unit, underside with feet, screws, label, cable and plug, 3264 px"),
    "M_TOP": ("marktplaats_e5937e5d-10ed-4f65-9cd6-a64ce8dff223.jpg", "second used unit from above, lights off"),
    "M_TOP2": ("marktplaats_8b59c07f-4e17-4220-bf37-a2495371c566.jpg", "third used unit from above, lights off"),
    "M_CABLE": (
        "marktplaats_04cf161b-8b2e-40fc-8e13-df1b852d700d.jpg",
        "used unit with its red braided cable and first ferrite core",
    ),
}
for n, what in (
    ("04", "on its box"),
    ("05", "beside its box"),
    ("06", "from high in front"),
    ("07", "from high behind: rear wall, cable with two ferrite cores, plug"),
    ("09", "deck close up: pads, keys, tempo fader, lit"),
    ("11", "mixer close up: knobs, browser, ASSISTANT key"),
    ("12", "from above, lit"),
    ("20", "in a set-up"),
):
    UNIT[
        dict(
            [
                ("04", "B_BOX"),
                ("05", "B_BOX2"),
                ("06", "B_FRONT"),
                ("07", "B_REAR"),
                ("09", "B_DECK"),
                ("11", "B_MIXER"),
                ("12", "B_TOP"),
                ("20", "B_SET"),
            ]
        )[n]
    ] = (f"bonedo_{n}_Hercules_DJControl_INPULSE_200.jpg", "tested unit " + what)
for k, (f, what) in UNIT.items():
    P.source(k, f, title=f"Photo of a real unit: {what}", tag="photo", tol=0.4)
UM = "manual/hercules-djcontrol-inpulse-200.pdf"
P.source("UM_SPEC", UM, page=3, title="User manual, PDF page 3: specifications")
P.source("M6", UM, page=6, title="User manual, PDF page 6: rear line drawing", tag="drw", tol=0.8)
for n, what in (
    (9, "overview"),
    (10, "overview"),
    (11, "mixer"),
    (12, "deck"),
    (14, "pads and jog wheel"),
    (15, "sockets and sound card"),
):
    P.source(f"M{n}", UM, page=n, title=f"User manual, PDF page {n}: {what}")
P.source(
    "DATA",
    "manual/34101-HerculesDJDJControlInpulse200Datasheet.pdf",
    page=1,
    title="Maker datasheet 2018: size, weight, jog wheel",
)
P.source(
    "SHEET",
    "manual/DJControl_Inpulse_200_ProductSheet_IT.pdf",
    page=1,
    title="Maker product sheet 2018: size, weight, jog wheel, USB cable",
)
P.source(
    "MK3",
    url="https://shop.hercules.com/en_ie/djcontrol-inpulse-200-mk3.html",
    title="Sister unit Inpulse 200 MK3 at the maker shop: same shell, only for comparison",
    kind="page",
)

# ---- 2 READING: v = value, how = where on the picture, tol = +- mm --------------------------------------------------------------
flat = lambda v, how=None, tol=0.2: photo(v, "FLAT", how, tol)  # laid flat with its solved camera
tri = lambda v, how=None, tol=0.25: photo(v, "U_TOP+RIGHT+LEFT", how, tol)  # the same edge seen by three solved cameras or more
front = lambda v, how=None, tol=0.3: photo(v, "FRONT", how, tol)  # side outline on the straight front picture
rear = lambda v, how=None, tol=0.35: photo(v, "REAR", how, tol)  # side outline or place on the straight rear picture
under = lambda v, how=None, tol=0.6: photo(v, "U_BOTTOM", how, tol)  # underside photo laid flat with its ten screws
close = lambda v, src, how=None, tol=0.15: photo(v, src, how, tol)  # straight-on close ups, 11 to 16 px for each mm
UNITS = "FLAT+U_TOP+M_TOP+B_TOP+LEFT"
unit = lambda v, how=None, tol=0.25: photo(v, UNITS, how, tol)  # read on several pictures laid flat, real units among them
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
    "FLAT+LEFT+RIGHT",
    "outer edge of the top face; the cameras of ten pictures fit this width; base 320.3 measured, 320 published",
    0.35,
)
D = photo(189.68, "FLAT+LEFT+RIGHT", "outer edge of the top face, rear to front", 0.35)
H = photo(26.7, "FRONT+REAR", "desk to the top face", 0.3)
FOOT = photo(2.1, "FRONT+REAR", "gap between desk and base", 0.2)
BASE_X, BASE_Y = 158.785, 96.15  # centre of the base, seen from above
P.identity = dict(
    brand="Hercules",
    model="DJControl Inpulse 200",
    maker="Guillemot Corporation (Hercules)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2018, "DATA", "date of the datasheet"),
    status="followed by the MK2 and MK3",
    colours=["black (measured)"],
    naming='Show as "in the style of a 2-channel beginner DJ controller"; never as the maker\'s product.',
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=tri(3.2, "round corner with the same area as the 45 degree bevels (2.7 rear, 1.5 front)", 1.0),
    published=dict(
        width_mm=pub(320, "UM_SPEC"),
        depth_mm=pub(195, "UM_SPEC"),
        height_mm=pub(49, "UM_SPEC", "nothing on the unit reaches it, see gaps"),
        weight_kg=pub(0.9, "UM_SPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        base_width_mm=photo(320.3, "FRONT+LEFT+RIGHT+REAR", "lower edge", 0.3),
        base_depth_mm=photo(194.9, "FLAT+LEFT+RIGHT+U_TOP", "lower edge", 0.5),
        base_starts_left_of_top_face_mm=tri(1.2, "the ends lean outward to the desk", 0.3),
        base_starts_behind_top_face_mm=tri(1.3, "the rear wall leans outward to the desk", 0.3),
        highest_point_above_desk_mm=photo(44.4, "REAR+U_TOP+LEFT+RIGHT", "top of the browser knob", 0.4),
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
    seams=[dict(x=107.98, y0=5.6, y1=183.2, w=0.65), dict(x=210.03, y0=5.6, y1=183.2, w=0.75)],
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
        w=pub(320, "UM_SPEC", "320.3 +-0.3 measured on four pictures"),
        d=photo(194.9, "FLAT+U_TOP+RIGHT+LEFT", "base, rear to front", 0.4),
        h=H - FOOT,
    ),
    dims=dict(
        lean_ends=tri(
            1.2, "each end leans out by this much from the top edge to the base; the pictures scatter by 0.8 to either side", 0.6
        ),
        lean_rear=tri(1.3, "3.25 degrees", 0.3),
        lean_front=photo(3.9, "FLAT+U_TOP+RIGHT+LEFT", "about 9.7 degrees", 0.4),
        chamfer_front_run=flat(1.2),
        chamfer_front_drop=front(0.8, "0.57 at the middle", 0.2),
        chamfer_rear_run=flat(1.65),
        chamfer_rear_drop=rear(1.73),
        chamfer_end_run=flat(1.75),
        chamfer_end_drop=front(1.2, tol=0.3),
        corner_bevel_rear=flat(2.7, "45 degree bevel", 0.3),
        corner_bevel_front=flat(1.5, "45 degree bevel", 0.3),
        bottom_edge_r=photo(0.4, "FRONT+REAR+B_FRONT", "nearly sharp lower edge", 0.3),
        front_middle_x0=front(104.0, "the middle of the front wall starts; the step runs from 101.3 to 106.9", 1),
        front_middle_x1=front(215.0, "it ends; the step runs from 212.5 to 217.8", 1),
        front_middle_set_back=photo(
            0.55,
            "FLAT+U_TOP+RIGHT+LEFT",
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
        src="FRONT+REAR+U_TOP+RIGHT+LEFT",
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
        ("U_LEFT", "crease under a low camera"),
        ("M6", "front and rear line drawings"),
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
        groove_left_x0=flat(107.65),
        groove_left_x1=flat(108.3),
        groove_right_x0=flat(209.65),
        groove_right_x1=flat(210.4),
        groove_y0=flat(5.6, "starts in a round point"),
        groove_y1=flat(183.2, "ends in a small round point"),
        groove_depth=est(0.6, "dark line with one bright flank; about half as deep as wide", 0.3),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#1d1d1f",
    finish="matt black, fine grain",
    detail=[
        "Two long grooves divide deck, mixer, deck.",
        "Lettering: capitals of the Arial / Helvetica kind, bold, white ink; the words on SHIFT, IN, OUT, ROLL and the pads are lighter. Stretch each word to its measured box.",
        "Around the browser and the BEATMATCH GUIDE key lie fields of fine white dots, 0.69 mm apart.",
    ],
    refs=[
        ("FLAT", "every opening, groove and word"),
        ("BLACK", "grain and gloss"),
        ("U_TOP", "a real unit from above"),
        ("M9", "numbered line drawing of the top"),
    ],
    build=[
        "In the real unit this plate and the shell are one piece: join them after cutting.",
        "Cut one opening for every control from assembly.json.",
        "Cut the two grooves.",
        "Add the grain as a fine bump map.",
    ],
    unknown=["true thickness"],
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
    refs=[("U_BOTTOM", "whole underside with joint, feet, screws and label"), ("U_LEFT", "lower edge of the shell")],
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
    refs=[("U_BOTTOM", "ten screws")],
    build=["Use the shared pan head screw, sunk below the plate."],
    unknown=["how deep the holes are", "thread size"],
)
P.part(
    "underside_label",
    "Underside label",
    "label",
    dict(
        w=under(78.4, "corners read on the underside photo laid flat with its ten screws"),
        d=under(49.3),
        h=est(0.1, "paper or foil sticker", 0.05),
    ),
    look=dict(type="label"),
    material="foil sticker",
    colour="#e9e9e6",
    finish="matt white",
    detail=["Maker, legal text, a line across at 43 % of its depth and a bar code: leave it blank."],
    refs=[("U_BOTTOM", "label between the feet"), ("UM_SPEC", "the specifications it repeats")],
    build=["Plain white sticker, no text."],
)


# ---- 4 JOG ----------------------------------------------------------------------------------------------------------------------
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
        src="U_TOP+RIGHT+LEFT+FRONT",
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
        ("U_TOP", "facets of both jogs"),
        ("B_DECK", "facets close up"),
        ("RIGHT", "cone from the side"),
        ("FRONT", "side outline"),
        ("M14", "what it does"),
        ("UM_SPEC", "published: 90 mm"),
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
        ring_above_deck=tri(12.8, "white outer ring, 12.5 to 13.2 on ten pictures", 0.3),
        ring_outer_dia=flat(72.3, tol=0.3),
        ring_inner_dia=flat(70.1, tol=0.3),
        second_ring_outer_dia=flat(40.6, tol=0.4),
        second_ring_inner_dia=flat(37.6, tol=0.4),
        centre_ring_outer_dia=flat(19.6, tol=0.3),
        centre_ring_inner_dia=flat(11.1, tol=0.3),
        mark_notch_deg=flat(0, "where the notch points on the straight-on picture, from the rear, clockwise", 2),
        mark_notch_tip_r=flat(8.5, "the notch starts at the hole, 28 degrees wide, and ends in a point", 0.3),
        groove_pitch=est(0.55, "fine grooves between the two outer rings, like a record", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[36.2, 0], [36.2, 0.5], [0, 0.5]],
        base="12.45 above the top face",
        c="photo",
        src="U_TOP+RIGHT+LEFT",
        tol=0.3,
    ),
    look=dict(type="jog_plate"),
    material="printed plastic sheet (est)",
    colour="#1a1a1b",
    finish="fine record grooves between the rings, smooth in the middle",
    detail=[
        "Three white rings, not lit: 1.1 mm wide at the edge, 1.5 mm at radius 19.5, 4.2 mm round the centre.",
        "The centre ring has a pointed notch cut into its hole. It may be a maker emblem: draw a plain ring.",
        "Groove field like a record between the outer and the second ring; smooth black inside.",
    ],
    refs=[
        ("FLAT", "plate from above"),
        ("BLACK", "grooves in the light"),
        ("S_ALIGN", "front edge of the wheel"),
        ("M_TOP", "on a used unit"),
        ("U_TOP", "at an angle"),
        ("B_MIXER", "grooves and rings close up"),
    ],
    build=["Flat disc with a normal map of concentric grooves.", "Three white rings, smooth black inside the second."],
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
    refs=[("FLAT", "dark ring and bright lip"), ("B_DECK", "slope seen at an angle"), ("U_TOP", "front half of the well")],
    build=["Lathe the dish and join it to the deck face."],
    unknown=["exact depth"],
)

# ---- 5 KNOBS --------------------------------------------------------------------------------------------------------------------
TURN = dict(kind="rotate", axis="z", range_deg=close(278, "S_BROWSE", "first to last scale dot", 3))
SKIRT_Z = 1.8


def small_knob(id, name, pointer, r_top, r_body, r_foot, h, r_skirt, hole, ink0, refs):
    """fluted cone on a flared skirt that stands in a round hole; r_* = radii, h = flat top above the deck, ink0 = where the pointer starts on the top"""
    z0 = 3.2
    rz = [
        [r_skirt - 0.15, -3.0],
        [r_skirt, -2.8],
        [r_skirt, SKIRT_Z - 0.15],
        [r_skirt - 0.15, SKIRT_Z],
        [r_foot + 0.35, z0 - 0.15],
        [r_foot, z0],
        [r_body, h - 0.55],
        [r_body - 0.2, h - 0.15],
        [r_top, h],
        [0, h],
    ]
    grooves = [
        dict(
            cyl=[0.55, round(math.hypot(r_foot - r_body, h - 0.2 - 4.4), 2)],
            at=[round((r_foot - 0.02) * math.sin(a), 3), round(-(r_foot - 0.02) * math.cos(a), 3), 4.4],
            axis=[round((r_body - r_foot) * math.sin(a), 4), round((r_foot - r_body) * math.cos(a), 4), round(h - 4.6, 3)],
            cut=True,
        )
        for a in [math.radians(36 * i) for i in range(1, 10)]
    ]
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=photo(2 * r_foot, "REAR+S_BROWSE+U_TOP", "fluted body at its foot", 0.3),
            h=photo(h, "REAR+FRONT+U_TOP+LEFT+RIGHT", "flat top", 0.3),
            top_dia=photo(2 * r_top, "FLAT+M_TOP+S_BROWSE", "flat top", 0.3),
            skirt_dia=close(2 * r_skirt, "S_BROWSE", "flared skirt", 0.25),
        ),
        dims=dict(
            opening_dia=close(hole, "S_BROWSE", "round hole in the deck, the skirt stands in it", 0.25),
            body_dia_top=photo(2 * r_body, "REAR+FRONT", "under the soft edge of the top", 0.3),
            foot_z=photo(z0, "REAR+LEFT+RIGHT", "where the body meets the skirt", 0.3),
            skirt_edge_z=photo(SKIRT_Z, "LEFT+RIGHT", "upper edge of the skirt above the deck", 0.4),
            skirt_below_deck=est(3.0, "it goes on down into the hole", 1),
            pointer_w=close(2.0, "S_BROWSE+REAR", None, 0.15),
            pointer_start_r=flat(ink0, "distance from the middle where the pointer starts", 0.3),
            pointer_foot_z=rear(2.4, "it runs down the side to the skirt"),
            pointer_rise=rear(0.45, "its top lies 0.4 to 0.5 mm above the flat top, with round ends", 0.2),
            grooves=photo(9, "REAR+B_MIXER", "36 degrees apart, the pointer takes the tenth place", 0),
            groove_w=est(0.55, "narrow grooves", 0.2),
            groove_foot_z=rear(4.4, "they end in a round point"),
        ),
        profile=dict(
            kind="solids",
            rz=rz,
            base="top face",
            c="photo",
            src="REAR+FRONT+S_BROWSE+U_TOP",
            tol=0.3,
            solids=[
                dict(rz=rz),
                *grooves,
                line_over(
                    [[ink0, h], [r_top - 0.1, h], [r_body, h - 0.6], [r_foot, z0], [r_foot + 0.1, 2.4]], 2.0, pointer, up=0.45
                ),
            ],
        ),
        look=dict(
            type="knob",
            style="pointer fluted flared skirt",
            cap_color="#2a2a2c",
            body_color="#161618",
            skirt_color="#1b1b1d",
            pointer_color=pointer,
            ribs=10,
        ),
        material="plastic",
        colour="#161618",
        finish="satin black side, matt fine grain on the top and the skirt",
        detail=[
            "All black: a slightly tapered body with nine narrow grooves, a flared skirt under it.",
            "The skirt stands in a round hole of the deck with a dark gap all round.",
            "Thick pointer line with round ends, over the edge of the top and down the side to the skirt.",
        ],
        motion=TURN,
        mount="push fit on a pot shaft",
        refs=refs,
        build=["Lathe the outline.", "Cut nine narrow grooves.", "Lay the pointer over the edge, 0.45 mm proud, round its ends."],
        unknown=["shaft bore", "how deep the skirt goes"],
    )


EQ_REFS = [
    ("B_MIXER", "close up, lights off"),
    ("REAR", "side outline"),
    ("U_TOP", "used unit"),
    ("S_BROWSE", "from above"),
    ("LEFT", "skirts from the side"),
    ("FRONT", "height"),
    ("M11", "what they do"),
]
small_knob("knob_gain", "GAIN knob, small", "#f1f1ee", 3.6, 4.0, 4.5, 14.5, 6.7, 16.3, 1.0, EQ_REFS)
small_knob("knob_eq", "HIGH and LOW knob", "#f1f1ee", 4.3, 4.75, 5.35, 16.5, 7.35, 18.5, 1.9, EQ_REFS)
small_knob("knob_level", "MASTER and HEADPHONES knob", "#e3262b", 4.3, 4.75, 5.35, 16.5, 7.35, 18.5, 1.9, EQ_REFS)
FILTER = [[7.4, -3.0], [7.6, -2.8], [7.6, 1.0], [6.95, 13.3], [6.75, 14.0], [6.5, 14.3], [0, 14.3]]
P.part(
    "knob_filter",
    "FILTER knob",
    "knob",
    dict(
        dia=photo(15.2, "REAR+U_TOP", "at deck level", 0.4),
        h=photo(14.3, "U_TOP+LEFT+RIGHT+FLAT", "flat top; 14.1 at its edge on the straight rear picture", 0.35),
        top_dia=flat(13.1, "flat top inside its bright edge", 0.3),
    ),
    dims=dict(
        opening_dia=flat(18.0, "round hole in the deck", 0.3),
        body_dia_top=photo(13.9, "LEFT+RIGHT+REAR", "under the soft edge", 0.3),
        foot_below_deck=est(3.0, "it goes on down into the hole", 1),
        pointer_w=flat(1.95, tol=0.2),
        pointer_start_r=flat(3.6, "distance from the middle where the pointer starts", 0.3),
        pointer_foot_z=photo(1.0, "U_TOP", "it runs down the whole side", 0.6),
        pointer_rise=est(0.45, "as on the small knobs", 0.2),
    ),
    profile=dict(
        kind="solids",
        rz=FILTER,
        base="top face",
        c="photo",
        src="REAR+U_TOP+LEFT+RIGHT",
        tol=0.35,
        solids=[dict(rz=FILTER), line_over([[3.6, 14.3], [6.5, 14.3], [6.95, 13.3], [7.55, 1.0]], 1.95, "#f1f1ee", up=0.45)],
    ),
    look=dict(type="knob", style="smooth gloss", cap_color="#1d1d1f", body_color="#0b0b0c", pointer_color="#f1f1ee"),
    material="plastic",
    colour="#0b0b0c",
    finish="mirror gloss side, matt top",
    detail=[
        "Wider and lower than the other knobs, smooth without grooves; its gloss side mirrors the word FILTER.",
        "White pointer line with round ends over the edge and down the side.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=flat(273, "first to last end of the printed bars", 4)),
    mount="push fit on a pot shaft",
    refs=[
        ("B_MIXER", "gloss side close up"),
        ("U_TOP", "side and pointer"),
        ("FLAT", "from above"),
        ("REAR", "side outline"),
        ("LEFT", "side"),
        ("M11", "what it does"),
    ],
    build=["Lathe the outline.", "Lay the pointer over the edge.", "Gloss on the side, matt on the top."],
    unknown=["shaft bore", "how deep it goes"],
)
BROWSE = [[10.45, -2.0], [10.45, 0.5], [9.2, 16.2], [9.0, 16.7], [8.65, 16.95], [8.4, 17.0], [8.3, 17.5], [8.1, 17.7], [0, 17.7]]
P.part(
    "knob_browse",
    "Browser encoder knob",
    "encoder",
    dict(
        dia=photo(20.9, "REAR", "at the foot", 0.3),
        h=photo(17.7, "REAR+U_TOP+LEFT+RIGHT", "flat top; its rounded shoulder is at 16.7", 0.35),
        top_dia=photo(16.4, "REAR+FLAT", "raised flat disc", 0.3),
    ),
    dims=dict(
        opening_dia=flat(26.9, "round opening of the deck, holds the lit ring"),
        body_dia_top=photo(18.5, "REAR+FLAT+M_TOP+U_TOP", "under the shoulder", 0.3),
        shoulder_z=photo(16.7, "REAR+U_TOP+LEFT+RIGHT", "outer edge of the top", 0.3),
        step_h=photo(0.8, "REAR", "the disc stands above the shoulder", 0.3),
    ),
    profile=dict(kind="revolve", rz=BROWSE, base="top face", c="photo", src="REAR+U_TOP+LEFT+RIGHT", tol=0.35),
    look=dict(
        type="encoder",
        style="large lit_ring smooth",
        light="#f3e79a",
        cap_color="#1b1b1d",
        body_color="#0b0b0c",
        lit_ring=dict(inner_dia=21.2, outer_dia=26.9),
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="mirror gloss side and shoulder, matt disc on top",
    detail=["Smooth tapered cap without grooves or pointer.", "Rounded gloss shoulder, then a small step up to a matt disc."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel of an encoder", 0.4)),
    refs=[
        ("B_MIXER", "close up"),
        ("B_REAR", "from behind"),
        ("REAR", "side outline"),
        ("S_BROWSE", "from above"),
        ("U_TOP", "used unit"),
        ("M11", "what it does"),
    ],
    build=["Lathe the outline.", "Gloss on side and shoulder, matt on the disc.", "It stands in the lit ring."],
    unknown=["detents for each turn", "shaft bore"],
)
P.part(
    "browse_light_ring",
    "Lit energy ring round the browser knob",
    "light",
    dict(dia=close(26.9, "S_BROWSE", "outer edge"), h=est(1.5, "clear ring let into the deck", 0.7)),
    dims=dict(inner_dia=close(21.2, "S_BROWSE", "inner edge of the bright band"), above_deck=tri(0.0, "flush", 0.3)),
    profile=dict(
        kind="revolve", rz=ring(10.6, 13.45, 0, 1.5), base="1.5 below the top face", c="photo", src="S_BROWSE+FLAT", tol=0.3
    ),
    look=dict(type="lamp", light="#f3e79a"),
    light=dict(
        colour="#f3e79a",
        where="whole ring, four colours by the manual; seen in the pictures: pale yellow #f3e79a, blue #7f9cf5, red #f4445c",
        off="milky blue-grey, #7e8a99",
    ),
    material="milky clear plastic",
    colour="#7e8a99",
    finish="satin",
    detail=["Flush with the deck. Shows the energy level of suggested tracks."],
    refs=[
        ("S_BROWSE", "ring in yellow"),
        ("FLAT", "ring in blue"),
        ("B_TOP", "ring in red"),
        ("B_MIXER", "switched off"),
        ("M6", "four colours"),
        ("M11", "what it shows"),
    ],
    build=["Flat ring in the opening, emissive."],
    unknown=["thickness"],
)


def knob_well(id, name, dia, refs):
    P.part(
        id,
        name,
        "strip",
        dict(dia=close(dia, "S_BROWSE+FLAT", "hole in the deck", 0.25), h=est(4.0, "dark gap, its floor is not in sight", 1.5)),
        profile=dict(
            kind="revolve",
            rz=[[dia / 2, 0], [dia / 2, 4.0], [dia / 2 - 0.4, 4.0], [dia / 2 - 0.4, 0.5], [0, 0.5], [0, 0]],
            base="4 below the top face",
            c="est",
            how="diameter measured, depth estimated",
            tol=1.5,
        ),
        look=dict(type="recess"),
        material="part of the shell moulding (built as its own cup)",
        colour="#0a0a0b",
        finish="matt black",
        detail=["A thin wall with a dark gap of about 1.6 mm round the knob."],
        refs=refs,
        build=["Lathe a thin cup and join it to the deck face."],
        unknown=["depth"],
    )


WELL_REFS = [("S_BROWSE", "gap round GAIN and HIGH"), ("B_MIXER", "gaps close up"), ("LEFT", "far walls of the holes")]
knob_well("knob_well_gain", "Hole of a GAIN knob", 16.3, WELL_REFS)
knob_well("knob_well_eq", "Hole of a HIGH, LOW, MASTER or HEADPHONES knob", 18.5, WELL_REFS)
knob_well("knob_well_filter", "Hole of a FILTER knob", 18.0, WELL_REFS)

# ---- 6 KEYS AND PADS --------------------------------------------------------------------------------------------------------------
RED, ICE, ORANGE, GREEN = "#ff3b36", "#dcebff", "#ff9a3c", "#35e58a"
OFF = "Off, the block is a light blue-grey (#cdd7e2 on a bright photo whose white plates read #e3e0db) and the letters are the same grey."
RIM = "the clear block glows: the rim round the black top, the side walls and the letters"
RIM_NOTE = "The rim round the black field is 1.3 mm wide, the same on studio pictures and used units."
PRESS = dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3))


def lit(body, top, h, light):
    """a clear block that glows and the black printed field on it"""
    return dict(
        kind="solids",
        base="top face",
        c="photo",
        src="FLAT+U_TOP+RIGHT+LEFT",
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
            top_print_w=unit(top_w, "black field, read on ten pictures", 0.15),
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
    "key_loop",
    "Loop key (IN, OUT)",
    11.5,
    6.55,
    2.12,
    8.66,
    3.74,
    RED,
    [
        ("FLAT", "size and letters, OUT lit"),
        ("B_DECK", "close up"),
        ("U_TOP", "switched off"),
        ("LEFT", "height"),
        ("M12", "what they do"),
    ],
)
key(
    "key_mode",
    "Pad mode key (HOT CUE, ROLL)",
    20.4,
    6.55,
    2.15,
    17.55,
    3.8,
    ICE,
    [
        ("S_ALIGN", "both, one lit"),
        ("B_DECK", "close up"),
        ("U_TOP", "switched off"),
        ("LEFT", "height"),
        ("M12", "what they do"),
    ],
)
key(
    "key_sync",
    "SYNC key",
    20.2,
    10.4,
    2.15,
    17.6,
    7.8,
    RED,
    [
        ("FLAT", "size and letters"),
        ("B_DECK", "close up"),
        ("U_TOP", "switched off"),
        ("LEFT", "height"),
        ("M12", "what it does"),
    ],
    ["Weakly lit on the studio pictures: then the letters are dull red."],
)
key(
    "key_cue",
    "CUE key",
    20.3,
    13.0,
    2.15,
    17.6,
    10.25,
    ORANGE,
    [
        ("FLAT", "size and letters"),
        ("B_DECK", "close up"),
        ("U_TOP", "switched off"),
        ("LEFT", "height"),
        ("M12", "what it does"),
    ],
)
key(
    "key_play",
    "PLAY / PAUSE key",
    20.45,
    13.15,
    2.17,
    17.6,
    10.25,
    GREEN,
    [
        ("FLAT", "size and icon, lit"),
        ("B_DECK", "close up"),
        ("U_TOP", "switched off"),
        ("LEFT", "height"),
        ("M12", "what it does"),
    ],
)
key(
    "key_monitor",
    "Headphone cue key (channel 1, channel 2, MASTER)",
    18.5,
    7.57,
    2.0,
    15.6,
    4.8,
    RED,
    [
        ("S_GUIDE", "MASTER close up"),
        ("FLAT", "three keys, two lit"),
        ("B_MIXER", "lit, close up"),
        ("U_TOP", "switched off"),
        ("LEFT", "height"),
        ("M11", "what they do"),
    ],
)
key(
    "key_guide",
    "BEATMATCH GUIDE key",
    18.5,
    7.57,
    2.0,
    15.6,
    4.8,
    "#a9cdfb",
    [("S_GUIDE", "lit, close up"), ("FLAT", "lit"), ("U_TOP", "switched off"), ("LEFT", "height"), ("M11", "what it does")],
    ["Same block as the headphone cue keys, white-blue light, stands in a printed white frame."],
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
    "key_vinyl",
    "VINYL key",
    10.3,
    2.1,
    7.5,
    "#bcd6fa",
    [
        ("FLAT", "size and letters, lit"),
        ("B_DECK", "close up"),
        ("U_TOP", "switched off"),
        ("LEFT", "height"),
        ("M12", "what it does"),
    ],
    RIM_NOTE,
)
round_key(
    "key_assistant",
    "ASSISTANT key",
    10.2,
    2.0,
    8.8,
    "#bfe3ff",
    [
        ("S_BROWSE", "size and list icon, lit"),
        ("B_MIXER", "switched off, close up"),
        ("U_TOP", "used unit"),
        ("M11", "what it does"),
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
    profile=dict(kind="solids", inset=[[0, 0], [0, 1.25], [0.6, 1.85]], base="top face", c="photo", src="FLAT+U_TOP", tol=0.3),
    look=dict(type="button", style="rubber unlit", cap_color="#1c1d20", hole=dict(w=20.6, d=6.8)),
    material="black plastic",
    colour="#1c1d20",
    finish="satin black",
    detail=[
        "Not lit. The black frame is bevelled; a white plate with the word stands out of it.",
        "The word SHIFT stands in thin dark capitals on the white plate.",
    ],
    motion=PRESS,
    refs=[("FLAT", "size"), ("B_DECK", "close up"), ("U_TOP", "height"), ("M12", "what it does")],
    build=["Low block with a bevelled frame.", "Set the white plate into it."],
)
P.part(
    "shift_plate",
    "SHIFT key, white plate",
    "button",
    dict(w=flat(17.85), d=unit(4.2, "white plate", 0.2), h=tri(0.32, "from 1.85 to 2.17", 0.1), corner_r=flat(0.3, tol=0.2)),
    profile=dict(
        kind="solids",
        inset=[[0, 0], [0, 0.17], [0.15, 0.32]],
        base="1.85 above the top face",
        c="photo",
        src="FLAT+U_TOP",
        tol=0.2,
    ),
    look=dict(type="button_cap"),
    material="white plastic or printed plate",
    colour="#fafdfe",
    finish="satin white",
    detail=["Thin dark capitals, 2.4 mm high."],
    refs=[("FLAT", "plate"), ("B_DECK", "plate and word"), ("U_TOP", "height")],
    build=["Thin plate with a 0.15 mm edge radius, word printed dark."],
)

P.part(
    "key_load",
    "LOAD key",
    "button",
    dict(
        w=close(17.7, "S_BROWSE+REAR", "black key", 0.3),
        d=close(7.3, "S_BROWSE", "black key", 0.3),
        h=rear(1.8, "its top on the straight rear picture", 0.3),
        corner_r=close(0.6, "S_BROWSE", None, 0.3),
    ),
    dims=dict(
        opening_w=close(18.65, "S_BROWSE", "dark hole round the key"),
        opening_d=close(8.2, "S_BROWSE", "dark hole round the key"),
        frame_bevel=close(0.7, "S_BROWSE", "sloping edge round the flat top", 0.2),
    ),
    profile=dict(
        kind="solids",
        inset=[[0, 0], [0, 0.9], [0.2, 1.1], [0.7, 1.75], [0.9, 1.8]],
        base="top face",
        c="photo",
        src="S_BROWSE+REAR+U_TOP",
        tol=0.3,
    ),
    look=dict(type="button", style="rubber unlit", cap_color="#29292b", hole=dict(w=18.65, d=8.2)),
    material="black plastic",
    colour="#232325",
    finish="satin with a fine grain",
    detail=[
        "Not lit; white printed word.",
        "Flat top with a sloping edge on all four sides; stands in a hole that is 0.5 mm wider all round.",
    ],
    motion=PRESS,
    refs=[
        ("S_BROWSE", "both keys and holes"),
        ("B_MIXER", "close up"),
        ("U_TOP", "front side"),
        ("REAR", "height"),
        ("M11", "what it does"),
    ],
    build=["Low block with sloping edges.", "White word on the top."],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=flat(20.4), d=flat(20.3), h=tri(2.07, "flat top", 0.15), corner_r=flat(0.9, tol=0.3)),
    dims=dict(
        opening_w=flat(20.8),
        opening_d=flat(20.7),
        top_print_w=unit(17.6, "black field, read on ten pictures", 0.15),
        top_print_d=unit(17.6, "black field", 0.15),
        rim_w=unit(1.4, "clear rim", 0.15),
        top_edge_r=tri(0.5, "soft edge", 0.2),
    ),
    profile=lit(dict(inset=[[0, 0], *soft(0.5, 2.07)], w=20.4, d=20.3, r=0.9), dict(box=[17.6, 17.6, 0.08], r=0.25), 2.07, RED),
    look=dict(type="performance_pad", style="framed", photo_color=RED, cap_color=KEYTOP, hole=dict(w=20.8, d=20.7)),
    material="clear plastic with a black printed top",
    colour=f"{RED} rim when lit, #999ea6 when off, {KEYTOP} top",
    finish="satin, slightly milky sides and rim, satin top",
    light=dict(colour=RED, where=RIM, off=OFF),
    detail=[
        "Hard pad like the keys: a clear block with a black top.",
        "Thin number 1 to 4 in the upper left corner of the black field; it glows with the rim.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch or contact under the pad", 0.3)),
    refs=[
        ("S_ALIGN", "pads 1 and 2, one lit"),
        ("B_DECK", "close up"),
        ("U_TOP", "switched off"),
        ("LEFT", "side walls"),
        ("FLAT", "eight pads"),
        ("M14", "what they do"),
    ],
    build=[
        "Rounded block with a 0.5 mm soft top edge, clear material.",
        "Black printed field on the top, the number left open so that it glows.",
    ],
)

# ---- 7 SLIDERS ----------------------------------------------------------------------------------------------------------------------
both_sides = lambda half: [[-x, z] for x, z in half] + [[x, z] for x, z in half[::-1]]
TEMPO_WIDE = [
    [8.75, -0.3],
    [8.7, 1.9],
    [8.35, 2.4],
    [7.75, 11.6],
    [7.55, 12.0],
    [7.2, 12.15],
]  # half outlines: [from the middle, height]
TEMPO_NARROW = [
    [8.85, -0.3],
    [8.8, 2.0],
    [8.3, 2.3],
    [6.9, 2.75],
    [5.6, 3.8],
    [4.6, 5.3],
    [3.9, 7.2],
    [3.45, 9.2],
    [3.1, 11.3],
    [2.95, 11.9],
    [2.6, 12.15],
]
CAP_WIDE, CAP_NARROW = [[8.9, 0.6], [8.75, 3.4], [8.25, 12.7], [8.05, 13.2], [7.6, 13.4]], [
    [4.95, 0.6],
    [4.75, 3.4],
    [4.15, 5.8],
    [3.6, 8.5],
    [3.15, 11.8],
    [3.0, 13.0],
    [2.6, 13.4],
]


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
            w=photo(17.5, "S_TEMPO+FRONT", "left to right at the foot", 0.3),
            d=close(17.7, "S_TEMPO", "rear to front at the foot", 0.3),
            h=front(12.15, "top above the deck face", 0.4),
            color="#232325",
            finish="satin",
            line="over the ridge and down both ends",
            line_color="#f4f5f4",
        )
    ),
    dims=dict(
        opening_w=flat(19.35, "opening of the sunk tray"),
        opening_d=flat(62.55, "opening of the sunk tray"),
        base_above_deck=est(-0.3, "its foot ends about level with the deck, hidden by the tray edge", 0.6),
        lip_h=front(2.3, "low upright lip all round", 0.4),
        line_w=close(16.0, "S_TEMPO", "white line across the ridge", 0.4),
        line_d=close(1.0, "S_TEMPO"),
        line_h=est(0.05, "level with the cap", 0.1),
        ridge_d=close(5.8, "S_TEMPO", "flat ridge, rear to front"),
    ),
    profile=dict(
        kind="two outlines",
        what="wide = seen from the front, narrow = seen from the end; heights from the deck face",
        **cap_shape(TEMPO_WIDE, TEMPO_NARROW, 1.0),
        c="photo",
        src="S_TEMPO+FRONT+U_LEFT+RIGHT",
        tol=0.5,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#232325",
    finish="satin black",
    detail=[
        "Large cap, almost square from above. A ridge runs left to right; front and rear are scooped down in a hollow curve to low lips.",
        "White line 1 mm wide along the ridge and down both ends.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=close(36.0, "S_TEMPO", "first to last scale line", 1)),
    refs=[
        ("U_LEFT", "end outline"),
        ("S_TEMPO", "from above"),
        ("RIGHT", "scooped front"),
        ("LEFT", "end outline"),
        ("U_TOP", "used unit"),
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
            w=photo(17.8, "FRONT+FLAT", "long side at the foot", 0.3),
            d=photo(9.9, "FRONT+FLAT", "short side at the foot", 0.3),
            h=front(13.4, "top above the deck face", 0.4),
            color="#232325",
            finish="satin",
            line="over the top and down both ends",
            line_color="#f4f5f4",
        )
    ),
    dims=dict(
        base_above_deck=front(0.6, "small gap under the cap", 0.4),
        body_h=front(12.8, "foot to top", 0.4),
        line_w=flat(16.4, "white line along the long side", 0.4),
        line_d=flat(1.0, "white line"),
        line_h=est(0.05, "level with the cap", 0.1),
        top_d=front(6.0, "flat top, short side"),
        knee_z=front(3.4, "below it the sides stand nearly upright", 0.5),
    ),
    profile=dict(
        kind="two outlines",
        what="wide = seen across the long side, narrow = seen across the short side; heights from the deck face",
        **cap_shape(CAP_WIDE, CAP_NARROW, 1.0),
        c="photo",
        src="FRONT+FLAT+LEFT+RIGHT",
        tol=0.4,
    ),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#232325",
    finish="satin black",
    detail=[
        "One moulding for three faders: on the crossfader it is turned by 90 degrees and sits 0.5 mm lower.",
        "The long sides are slightly hollow above a nearly upright foot band.",
        "White line 1 mm wide over the top and down both short ends.",
    ],
    motion=dict(kind="slide", travel_mm=flat(36.5, "first to last scale line", 1)),
    refs=[
        ("FRONT", "outlines of three caps"),
        ("LEFT", "crossfader cap"),
        ("U_LEFT", "volume cap on a used unit"),
        ("RIGHT", "crossfader cap"),
        ("U_TOP", "three caps on a used unit"),
        ("M11", "what they do"),
    ],
    build=[
        "Loft from the foot rectangle to the top rectangle with hollow long sides.",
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
        ("S_TEMPO", "in the slot of a volume fader"),
        ("U_TOP", "gap between cap and deck"),
        ("B_MIXER", "on a real unit"),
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
        src="FLAT+U_TOP+RIGHT+LEFT",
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
    detail=["Sunk, not raised; its upper edge catches the light. The scale lines and the word TEMPO are printed on its floor."],
    refs=[
        ("FLAT", "tray"),
        ("B_DECK", "scale on a real unit"),
        ("B_DECK", "depth on a real unit"),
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


OFFGREY = "#7c8b9a"
BEAT_L, BEAT_R = [(37.5, 114.5), (44.2, 117.3), (45.05, 121.5), (44.6, 121.6)], [
    (69.2, 114.4),
    (62.35, 117.2),
    (61.5, 121.3),
    (61.9, 121.45),
]  # corners on the left deck
TEMPO_UP, TEMPO_DOWN = [(101.05, 145.8), (101.4, 145.8), (103.0, 149.8), (102.7, 150.25), (100.9, 148.95)], [
    (102.75, 154.95),
    (103.0, 155.3),
    (101.3, 159.3),
    (100.9, 159.35),
    (100.9, 156.3),
]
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
    ("S_ALIGN", "both arrows, one lit"),
    ("FLAT", "both arrows of a deck"),
    ("U_TOP", "switched off"),
    ("B_DECK", "close up"),
    ("M12", "what they show"),
], [
    ("S_TEMPO", "arrows beside the tray, one lit"),
    ("RIGHT", "with the green lamp"),
    ("U_TOP", "switched off"),
    ("M12", "what they show"),
]
arrow(
    "led_beat_left",
    "Beat align arrow, left",
    BEAT_L,
    OFFGREY,
    "Long pointed triangle; the tip points to the rear left.",
    BEAT_REFS,
)
arrow(
    "led_beat_right",
    "Beat align arrow, right",
    BEAT_R,
    OFFGREY,
    "Long pointed triangle; the tip points to the rear right.",
    BEAT_REFS,
)
arrow(
    "led_tempo_up",
    "Tempo arrow, up",
    TEMPO_UP,
    OFFGREY,
    "Small pointed triangle with an upright left side; the tip points to the rear.",
    TEMPO_REFS,
)
arrow(
    "led_tempo_down",
    "Tempo arrow, down",
    TEMPO_DOWN,
    OFFGREY,
    "Small pointed triangle with an upright left side; the tip points to the player.",
    TEMPO_REFS,
)
window(
    "led_tempo_centre",
    "Tempo centre lamp",
    2.88,
    1.05,
    "#3fe07a",
    OFFGREY,
    "Small bar with soft corners.",
    [
        ("RIGHT", "lit green"),
        ("S_TEMPO", "switched off, close up"),
        ("B_DECK", "on a real unit"),
        ("M12", "lit when the fader is in the middle"),
    ],
)
P.part(
    "led_dot",
    "Round white dot beside the tempo tray",
    "led",
    dict(dia=flat(1.36, tol=0.15)),
    dims=dict(depth_of_insert=est(0.6, "clear insert in the deck", 0.3)),
    look=dict(type="lamp", style="round", light="#f0f0f0"),
    light=dict(colour="#f0f0f0", where="whole dot", off="white in every picture: it may be plain ink and no lamp"),
    material="frosted clear plastic",
    colour="#e6e6e6",
    finish="satin",
    detail=["On the line of the tempo centre. The manual does not name it."],
    refs=[
        ("FLAT", "white dot between pad 2 and the tray"),
        ("B_DECK", "on a real unit"),
        ("B_DECK", "on a real unit"),
        ("M9", "in the line drawing"),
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
        src="REAR+U_REAR",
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
        ("U_REAR", "pair close up"),
        ("B_REAR", "how far they stand out"),
        ("M6", "rear line drawing"),
        ("M15", "what they are for"),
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
            src="REAR+U_REAR",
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
        refs=[("REAR", "straight on"), ("U_REAR", "close up")],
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
    refs=[("REAR", "joint lines"), ("U_REAR", "panel close up"), ("U_REAR", "whole rear wall"), ("M6", "rear line drawing")],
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
    refs=[("REAR", "straight on"), ("U_REAR", "close up")],
    build=["Shared pan head screw, 4.4 mm head."],
    unknown=["thread size"],
)
BOOT = [[5.4, 0], [5.0, 6.0], [4.65, 11.5], [4.4, 12.0], [0, 12.0]]
P.part(
    "cable_boot",
    "Cable boot",
    "other",
    dict(dia=rear(10.8, "at the wall", 0.4), protrude=photo(12.0, "B_REAR+U_REAR", "from the wall to the end", 0.8)),
    dims=dict(
        end_dia=rear(9.2, "free end", 0.4),
        slot_rows=photo(4, "U_REAR", "counted on the brightened picture", 0),
        slot_width=photo(1.2, "U_REAR", "along the boot; the rows start 2.7, 4.75, 7.45 and 9.5 from the wall", 0.4),
        bridge_width=photo(3.0, "U_REAR", "between the two slots of a row, about 35 degrees", 1),
    ),
    profile=dict(
        kind="revolve",
        rz=BOOT,
        base="rear wall",
        c="photo",
        src="REAR+U_REAR+B_REAR",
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
    refs=[("U_REAR", "boot close up"), ("B_REAR", "from above"), ("REAR", "place and diameter"), ("B_REAR", "length")],
    build=[
        "Lathe the cone.",
        "Cut each row of slots from two sides, 1.2 mm wide, so that a 3 mm bridge stands in the middle; turn every row by 90 degrees against the one before.",
    ],
)
STUB, TO_CORE = 150, 30  # the cable of the model: straight, 30 mm to the first ferrite core, 36 mm through it, then to the plug
P.part(
    "usb_cable",
    "Fixed USB cable (short piece)",
    "other",
    dict(
        dia=photo(3.9, "REAR+U_BOTTOM+B_REAR", "3.6 to 4.1", 0.4),
        protrude=est(STUB, "only a stub for the model, see total_length", 40),
    ),
    dims=dict(
        total_length=est(1300, "judged from the loops of the bundled cable on two photos; no text states it", 400),
        boot_to_core=photo(
            TO_CORE, "U_BOTTOM+B_REAR", "15 to 35 on two units, about 100 on M_CABLE: the core seems to be able to move", 20
        ),
        fleck_pitch=photo(2.0, "B_REAR", "dark V marks along the cable", 0.5),
    ),
    look=dict(type="cable"),
    material="braided sleeve",
    colour="#d3222a",
    finish="red fabric braid with black V marks in two rows",
    detail=[
        "Red and black braid, the most visible colour of the unit.",
        "Not detachable. Two ferrite cores sit on it: one near the unit, one near the plug.",
    ],
    refs=[
        ("B_REAR", "whole cable, braid close up"),
        ("U_BOTTOM", "whole cable with plug"),
        ("M_CABLE", "cable at the first core"),
        ("REAR", "cable at the boot"),
        ("SHEET", "braided USB cable attached"),
    ],
    build=[
        "Sweep a 3.9 mm tube along any curve from the boot, through both ferrite cores, to the plug.",
        "Braid as a colour and normal map.",
    ],
    unknown=["exact length"],
)
CORE_L = 36.0
CORE = [
    [2.0, 0],
    [3.5, 0],
    [3.6, 0.3],
    [3.6, 5.2],
    [5.0, 5.2],
    [5.7, 6.2],
    [5.7, 29.8],
    [5.0, 30.8],
    [3.6, 30.8],
    [3.6, 35.7],
    [3.5, CORE_L],
    [2.0, CORE_L],
    [2.0, 0],
]
P.part(
    "cable_ferrite",
    "Ferrite core on the USB cable",
    "other",
    dict(
        dia=photo(11.4, "U_BOTTOM+B_REAR", "barrel, scaled by the metal shell of the plug", 1.2),
        protrude=photo(CORE_L, "U_BOTTOM+B_REAR", "along the cable, necks included: 38 and 32", 3),
    ),
    dims=dict(
        neck_dia=photo(7.2, "U_BOTTOM+B_REAR", tol=0.8),
        neck_len=photo(5.2, "U_BOTTOM+B_REAR", tol=1),
        barrel_len=photo(25.6, "U_BOTTOM+B_REAR", tol=2),
    ),
    profile=dict(
        kind="solids",
        base="end toward the boot, along the cable",
        c="photo",
        src="U_BOTTOM+B_REAR",
        tol=1.2,
        solids=[dict(rz=CORE)],
    ),
    look=dict(type="cable_core"),
    material="black moulded plastic round a ferrite sleeve",
    colour="#1b1b1d",
    finish="satin black",
    detail=["Moulded barrel with a short neck at both ends; a few pin holes from the mould.", "Two of them, the same."],
    refs=[("B_REAR", "both cores"), ("U_BOTTOM", "both cores"), ("M_CABLE", "first core")],
    build=["Lathe the barrel with its two necks."],
    unknown=["maker and type of the core"],
)
P.part(
    "usb_a_plug",
    "USB-A plug of the cable",
    "other",
    dict(
        w=photo(15.5, "U_BOTTOM", "body, scaled by the metal shell", 1.5),
        hgt=est(8.0, "usual height of a moulded plug; it lies flat on both photos", 1),
        protrude=photo(58.0, "U_BOTTOM+B_REAR", "relief 10, body 36, metal shell 12", 4),
    ),
    dims=dict(
        body_len=photo(36, "U_BOTTOM", tol=3),
        relief_len=photo(10, "B_REAR", "ringed strain relief", 2),
        relief_dia=photo(6.5, "B_REAR", tol=1),
        grip_ribs=photo(6, "B_REAR", "fine ribs across both narrow sides near the metal", 1),
        shell_w=est(12.0, "USB-A standard plug 12.0 x 4.5", 0.1),
        shell_h=est(4.5, "the same", 0.1),
        shell_len=est(12.0, "the same", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="where the cable enters the relief",
        c="photo",
        src="U_BOTTOM+B_REAR",
        tol=1.5,
        solids=[
            dict(cyl=[6.5, 10.5]),
            *[dict(cyl=[7.6, 1.2], at=[0, 0, z]) for z in (1.0, 3.6, 6.2)],
            dict(inset=[[1.2, 0], [0, 1.2], [0, 35.4], [0.6, 36]], w=15.5, d=8.0, r=1.6, at=[0, 0, 10]),
            dict(box=[12.0, 4.5, 12.0], r=0.4, at=[0, 0, 46], colour="#c9c6bd", metal=True),
            dict(box=[11.2, 1.9, 9], at=[0, 0.9, 49.2], cut=True),
            *[dict(box=[2.4, 0.6, 2.2], at=[x, -2.2, 52], cut=True) for x in (-2.9, 2.9)],
        ],
    ),
    look=dict(type="usb_a_plug"),
    material="soft plastic, steel shell",
    colour="#1b1b1d body, #c9c6bd shell",
    finish="matt body, bright metal",
    detail=["Flat body with ribbed narrow sides, ringed strain relief."],
    refs=[("U_BOTTOM", "plug beside the unit"), ("B_REAR", "plug from the other side"), ("M6", "USB drawing")],
    build=["Rounded slab with relief.", "Standard USB-A plug shell."],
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
    refs=[("FRONT", "straight on"), ("U_LEFT", "on a real unit"), ("M6", "front line drawing"), ("M15", "what it is for")],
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
P.place("underside_label", "underside_label", under(157.7), under(61.8), FOOT, parent="bottom_plate", face="bottom")
P.part(
    "qc_sticker",
    "Oval check sticker on the underside",
    "label",
    dict(w=under(12.2), d=under(8.8), h=est(0.1, "paper sticker", 0.05)),
    profile=dict(
        kind="plan",
        what="oval",
        xy=[[round(6.1 * math.cos(math.radians(a)), 2), round(4.4 * math.sin(math.radians(a)), 2)] for a in range(0, 360, 15)],
        h=0.1,
        base="2.1 above the desk",
        c="photo",
        src="U_BOTTOM",
        tol=0.6,
    ),
    look=dict(type="label"),
    material="paper sticker",
    colour="#ecebe7",
    finish="matt white",
    detail=["Small oval sticker of the factory check: leave it blank."],
    refs=[("U_BOTTOM", "between the label and the middle of the plate")],
    build=["Plain white oval."],
)
P.place("qc_sticker", "qc_sticker", under(158.5), under(92.0), FOOT, parent="bottom_plate", face="bottom")

mean = "mean of both decks on up to ten pictures"
DECK_KEYS = (  # piece, id, x and y on the left deck, name, extra
    ("key_vinyl", "vinyl", 9.2, 104.5, "Vinyl mode", dict(cap_text="VINYL", manual_ref=1)),
    ("key_loop", "loop_in", 9.25, 118.34, "Loop in", dict(cap_text="IN", sublabel="4BEAT", group_label="LOOP", manual_ref=2)),
    ("key_loop", "loop_out", 22.97, 118.36, "Loop out", dict(cap_text="OUT", group_label="LOOP", manual_ref=2)),
    ("key_shift", "shift", 16.08, 131.6, "Shift", dict(cap_text="SHIFT", manual_ref=3)),
    ("key_mode", "hot_cue", 40.68, 131.53, "Pad mode: hot cue", dict(cap_text="HOT CUE", sublabel="FX", manual_ref=4)),
    ("key_mode", "roll", 65.32, 131.67, "Pad mode: roll", dict(cap_text="ROLL", sublabel="SAMPLER", manual_ref=4)),
    ("key_sync", "sync", 16.22, 144.48, "Sync", dict(cap_text="SYNC", sublabel="MASTER", manual_ref=5)),
    ("key_cue", "cue", 16.23, 160.45, "Cue", dict(cap_text="CUE", manual_ref=6)),
    ("key_play", "play", 16.12, 177.71, "Play / pause", dict(cap_icon="play_pause", manual_ref=7)),
    ("pad", "pad_1", 40.73, 149.37, "Pad 1", dict(corner_text="1", manual_ref=8)),
    ("pad", "pad_2", 65.27, 149.31, "Pad 2", dict(corner_text="2", manual_ref=8)),
    ("pad", "pad_3", 40.76, 173.95, "Pad 3", dict(corner_text="3", manual_ref=8)),
    ("pad", "pad_4", 65.23, 174.0, "Pad 4", dict(corner_text="4", manual_ref=8)),
)
TEMPO_X = dict(deck_left=89.05, deck_right=300.9)  # slot, tray and cap
TEMPO_Y = dict(deck_left=152.35, deck_right=152.8)  # caps as they stand on the studio pictures
for s, dx in (("deck_left", 0.0), ("deck_right", DECK)):
    jx, jy = 52.95 + dx, 63.35
    turn = 22 if dx == 0 else 15.5  # facets on the straight-on picture
    P.put("jog_cone", f"{s}.jog", (tri(jx, mean), tri(jy, mean)), s, "Jog wheel", rot_deg=turn, manual_ref=9)
    P.place("jog_plate", f"{s}.jog_plate", tri(jx, mean), tri(jy, mean), H + 12.45, parent=f"{s}.jog", rot=0)
    P.place("jog_well", f"{s}.jog_well", flat(jx, mean), flat(jy, mean), H - 2.05, parent="shell")
    for part, id, x, y, name, kw in DECK_KEYS:
        P.put(part, f"{s}.{id}", (unit(x + dx, mean, 0.15), unit(y, mean, 0.15)), s, name, **kw)
    P.place("shift_plate", f"{s}.shift_plate", unit(16.08 + dx, mean), unit(131.6, mean), H + 1.85, parent=f"{s}.shift")
    tx = TEMPO_X[s]
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        (flat(tx), flat(TEMPO_Y[s], "place of its slide on the pictures")),
        s,
        "Tempo fader",
        label="TEMPO",
        slot=dict(x=tx, y0=132.25, y1=173.2, w=2.95),
        orientation="vertical",
        manual_ref=10,
    )
    P.place("tempo_stem", f"{s}.tempo_stem", flat(tx), flat(TEMPO_Y[s]), H - 5.2, parent=f"{s}.tempo")
    P.place("tempo_tray", f"{s}.tempo_tray", flat(tx), flat(152.8, mean), H - 4.05, parent="shell")
    shift = lambda pts: [[round(x + dx, 2), y] for x, y in pts]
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
            leds=dict(count=1, pitch=1, y0=round(y, 2), colors=["#fb3b35"], lit=0, shape="triangle"),
            manual_ref=11,
        )
    P.put(
        "led_tempo_centre",
        f"{s}.tempo_centre",
        (flat(102.05 + dx, mean), flat(152.6, mean)),
        s,
        "Tempo centre lamp",
        z_base=H - 0.65,
        leds=dict(count=1, pitch=1, y0=152.6, colors=["#3fe07a"], lit=1, shape="rect", w=2.88, d=1.05),
        manual_ref=10,
    )
    P.put("led_dot", f"{s}.lamp_dot", (flat(77.2 + dx, mean), flat(152.95, mean)), s, "Round white dot", z_base=H - 0.65)

mean = "mean of both channels on up to ten pictures"
KNOBS = (
    (
        "knob_gain",
        "gain",
        122.35,
        25.1,
        "GAIN",
        dict(dots=9, r_mm=9.25, first_deg=-138, step_deg=34.5, dot_mm=0.9, end_dot_mm=1.2),
        "knob_well_gain",
        122.7,
        24.8,
    ),
    (
        "knob_eq",
        "high",
        122.2,
        48.9,
        "HIGH",
        dict(dots=9, r_mm=10.2, first_deg=-138, step_deg=34.5, dot_mm=0.9, end_dot_mm=1.3),
        "knob_well_eq",
        122.55,
        48.35,
    ),
    (
        "knob_eq",
        "low",
        122.2,
        72.35,
        "LOW",
        dict(dots=9, r_mm=10.2, first_deg=-138, step_deg=34.5, dot_mm=0.9, end_dot_mm=1.3),
        "knob_well_eq",
        122.45,
        72.0,
    ),
    (
        "knob_filter",
        "filter",
        122.4,
        96.12,
        "FILTER",
        dict(dots=8, r_mm=10.9, first_deg=-136, step_deg=34, dot_mm=1.4),
        "knob_well_filter",
        122.4,
        96.15,
    ),
)
for n, dx in ((1, 0.0), (2, CHANNEL)):
    P.put(
        "key_load",
        f"mixer.load_{n}",
        (unit(122.35 + dx, mean), unit(8.45, mean, 0.35)),
        "mixer",
        f"Load to deck {n}",
        cap_text="LOAD",
        manual_ref=12,
    )
    for part, id, x, y, name, scale, well, wx, wy in KNOBS:
        P.put(
            part,
            f"mixer.{id}_{n}",
            (tri(x + dx, mean), tri(y, mean)),
            "mixer",
            f"{name}, channel {n}",
            sublabel=name,
            scale=scale,
            manual_ref=13,
        )
        P.place(well, f"mixer.{id}_{n}_hole", flat(wx + dx), flat(wy), H - 4.0, parent="shell")
    P.put(
        "key_monitor",
        f"mixer.cue_{n}",
        (unit(122.25 + dx, mean, 0.15), unit(113.63, mean, 0.15)),
        "mixer",
        f"Headphone cue, channel {n}",
        cap_icon="headphones",
        manual_ref=14,
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{n}",
        (flat(122.45 + dx), flat(150.05, "place of its slide on the pictures")),
        "mixer",
        f"Volume fader, channel {n}",
        slot=dict(x=122.45 + dx, y0=129.92, y1=170.8, w=3.1),
        orientation="vertical",
        manual_ref=15,
    )
    P.place("fader_stem", f"mixer.fader_{n}_stem", flat(122.45 + dx), flat(150.05), H - 4.5, parent=f"mixer.fader_{n}")
P.put(
    "knob_browse", "mixer.browse", (tri(158.75), tri(24.7)), "mixer", "Browser: turn and push", sublabel="BROWSER", manual_ref=16
)
P.place("browse_light_ring", "mixer.browse_light_ring", flat(158.95), flat(24.6), H - 1.5, parent="shell")
P.put(
    "key_assistant",
    "mixer.assistant",
    (unit(158.95), unit(48.2)),
    "mixer",
    "Assistant",
    cap_mark="list icon: four dots and four lines",
    sublabel="ASSISTANT",
    manual_ref=17,
)
for id, y, wy, name, word_ in (
    ("master", 72.35, 72.0, "Master level", "MASTER"),
    ("headphones", 95.9, 95.6, "Headphones level", "HEADPHONES"),
):
    P.put("knob_level", f"mixer.{id}", (tri(158.95), tri(y)), "mixer", name, sublabel=word_, scale=KNOBS[1][5], manual_ref=18)
    P.place("knob_well_eq", f"mixer.{id}_hole", flat(159.05), flat(wy), H - 4.0, parent="shell")
P.put(
    "key_monitor",
    "mixer.cue_master",
    (unit(158.74, None, 0.15), unit(113.64, None, 0.15)),
    "mixer",
    "Headphone cue, master",
    cap_text="MASTER",
    manual_ref=14,
)
P.put(
    "key_guide",
    "mixer.guide",
    (unit(158.73, None, 0.15), unit(129.74, None, 0.15)),
    "mixer",
    "Beatmatch guide on / off",
    cap_mark="lying eight with an open hand",
    sublabel="BEATMATCH GUIDE",
    manual_ref=19,
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    (flat(158.85, "place of its slide on the pictures"), flat(179.0)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    z_base=H - 0.5,
    manual_ref=20,
    slot=dict(y=178.75, x0=139.05, x1=178.65, w=2.85),
    cap=dict(
        w=front(9.9, "short side now lies left to right"),
        d=flat(17.8, "long side now lies rear to front", 0.3),
        h=front(12.9, "top above the deck face", 0.4),
        color="#232325",
        finish="satin",
        line="over the top and down both ends",
        line_color="#f4f5f4",
    ),
)
P.place("fader_stem", "mixer.crossfader_stem", flat(158.85), flat(178.75), H - 5.0, rot=90, parent="mixer.crossfader")

wall_y = lambda z: round(-1.3 * (24.97 - z) / 22.87, 2)  # the rear wall leans: 1.3 mm behind the top edge at the base
for side, colour in (("r", "red"), ("l", "white")):
    x = RCA[side]
    P.put(
        "rca_socket",
        f"rear.master_{side}",
        (rear(x, "174.9 and 160.0 on the straight picture", 0.6), rear(16.5)),
        "rear",
        f"Master out, {'right' if side == 'r' else 'left'}",
        face="rear",
        face_y=wall_y(16.5),
        label=side.upper(),
        group_label="MASTER",
        style=f"rca_{colour}",
        manual_ref=21,
    )
    P.place(
        f"rca_insert_{colour}",
        f"rear.insert_{side}",
        rear(x),
        wall_y(16.5),
        rear(16.5),
        face="rear",
        parent=f"rear.master_{side}",
    )
P.place("rca_screw", "rear.rca_screw", rear(168.0), wall_y(16.7), rear(16.7), face="rear", parent="shell")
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
P.place("cable_boot", "rear.cable_boot", rear(99.7), wall_y(8), rear(7.9), face="rear", parent="shell")
P.place(
    "usb_cable",
    "rear.usb_cable",
    rear(99.7),
    wall_y(8) - 12.0,
    rear(7.9),
    face="rear",
    parent="rear.cable_boot",
    note="short straight piece; bend it as you like",
)
P.place(
    "cable_ferrite",
    "rear.cable_ferrite_1",
    rear(99.7),
    wall_y(8) - 12.0 - TO_CORE,
    rear(7.9),
    face="rear",
    parent="rear.usb_cable",
    note="the cable runs through it",
)
P.place(
    "cable_ferrite",
    "rear.cable_ferrite_2",
    rear(99.7),
    wall_y(8) - 12.0 - 105,
    rear(7.9),
    face="rear",
    parent="rear.usb_cable",
    note="on the real cable it sits near the plug",
)
P.place(
    "usb_a_plug",
    "rear.usb_plug",
    rear(99.7),
    wall_y(8) - 12.0 - STUB,
    rear(7.9),
    face="rear",
    parent="rear.usb_cable",
    note="at the free end of the cable, wherever that lies",
)
P.put(
    "phones_jack",
    "front.phones",
    (photo(205.7, "FRONT+U_TOP+LEFT+RIGHT", None, 0.3), front(15.3)),
    "front",
    "Headphones",
    face="front",
    face_y=191.05,
    cap_icon="headphones",
    manual_ref=22,
)

# ---- 11 PRINTING: rect = [x0, y0, x1, y1] round the ink; level = height above the deck of the surface that carries it -------
# Read on the straight-on studio picture and four straight-on close ups, laid flat with solved cameras; the same words on two used units and one tested unit
# lie within 0.1 to 0.6 mm of them (median 0.35), which is the spread of the printing pads and of the cameras together.
CLOSE = "FLAT+S_BROWSE+S_ALIGN+S_GUIDE+S_TEMPO"


def word(text, x0, y0, x1, y1, src=CLOSE, face="top", color=WHITE, **k):
    """rect = the ink of the whole word, all capitals or figures"""
    P.print(
        "printed_text",
        [round(x0, 2), y0, round(x1, 2), y1],
        src,
        face,
        text=text,
        size_mm=round(y1 - y0, 2),
        text_size=round((y1 - y0) / 0.716, 2),
        color=color,
        **k,
    )


def bar(x0, y0, x1, y1, color=WHITE, src=CLOSE, **k):
    P.print("printed_line", [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], src, color=color, **k)


def stroke(pts, w, color=WHITE, src=CLOSE, **k):
    P.print(
        "printed_line" if len(pts) == 2 else "printed_path",
        [
            round(min(p[0] for p in pts) - w / 2, 2),
            round(min(p[1] for p in pts) - w / 2, 2),
            round(max(p[0] for p in pts) + w / 2, 2),
            round(max(p[1] for p in pts) + w / 2, 2),
        ],
        src,
        points=[[round(x, 2), round(y, 2)] for x, y in pts],
        line_mm=w,
        color=color,
        **k,
    )


def shape(pts, color, src=CLOSE, icon="triangle", **k):
    P.print(
        "printed_icon",
        [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
        src,
        icon=icon,
        outline=pts,
        color=color,
        **k,
    )


def dot(x, y, dia, color=WHITE, **k):
    P.print(
        "printed_dots",
        [round(x - dia / 2, 2), round(y - dia / 2, 2), round(x + dia / 2, 2), round(y + dia / 2, 2)],
        CLOSE,
        points=[[round(x, 2), y]],
        dot_mm=dia,
        color=color,
        **k,
    )


SIGNS = {  # outlines of the printed signs, mm on the top face, read at half brightness on pictures laid flat
    "energy": [
        "166.10,9.51 164.71,9.03 162.98,8.61 161.40,8.40 160.04,8.34 158.42,8.40 157.23,8.55 155.96,8.80 154.25,9.32 152.88,9.88 151.38,10.68 150.52,11.28 150.25,11.40 149.29,12.22 148.94,12.45 147.77,13.59 146.71,14.88 145.88,16.11 145.08,17.59 144.52,18.92 144.17,20.03 143.75,22.03 143.60,23.65 143.62,25.11 143.85,27.03 144.04,27.95 144.58,29.68 145.38,31.42 146.19,32.78 146.98,33.84 147.94,34.92 148.71,35.72 150.17,36.90 151.10,37.53 152.54,38.30 152.75,38.34 153.27,38.61 154.46,39.01 154.75,38.97 154.65,38.86 154.52,38.90 154.33,38.76 154.21,38.76 153.75,38.51 152.85,38.17 150.79,36.99 149.12,35.67 147.96,34.49 147.08,33.40 145.92,31.53 145.08,29.61 144.67,28.26 144.46,27.26 144.25,25.51 144.23,24.05 144.33,22.82 144.52,21.72 144.75,20.78 145.17,19.51 145.98,17.68 147.08,15.90 148.17,14.59 149.58,13.22 151.29,12.01 153.35,10.92 154.54,10.51 156.54,10.01 157.21,9.97 157.67,9.86 159.98,9.84 161.35,9.99 163.33,10.45 164.06,10.68 165.15,11.13 166.31,11.72 166.96,12.11 168.38,13.13 169.77,14.40 170.42,15.11 170.60,15.42 171.08,15.99 172.06,17.51 172.08,17.65 172.67,18.72 172.98,19.63 173.10,19.82 173.62,21.78 173.83,23.18 173.92,23.20 174.71,22.86 175.29,22.86 175.96,23.18 176.19,23.36 176.29,23.34 176.21,22.36 176.02,21.22 175.73,19.99 175.33,18.78 174.52,16.99 173.40,15.18 172.62,14.26 172.46,13.97 171.21,12.72 170.06,11.74 168.19,10.51"
    ],
    "swirl": [
        "164.48,41.53 164.42,41.61 164.58,41.90 164.98,42.22 165.50,42.82 165.60,43.07 166.04,43.63 166.44,44.36 166.94,45.70 167.21,47.13 167.25,48.18 167.08,49.51 166.88,50.36 166.50,51.34 166.06,52.15 165.73,52.59 165.71,52.80 165.90,52.88 166.15,52.63 166.52,52.01 166.98,51.07 167.23,50.28 167.42,49.47 167.46,48.92 167.52,48.82 167.54,47.51 167.44,46.51 167.04,45.05 166.60,44.09 166.21,43.51 166.17,43.34 164.75,41.72"
    ],
    "lines": [
        "143.79,16.30 142.94,18.03 142.46,19.36 142.12,20.55 141.77,22.47 141.65,24.28 141.69,25.88 141.83,27.30 142.02,28.36 142.46,29.97 143.04,31.53 143.65,32.78 144.73,34.55 145.71,35.82 147.08,37.28 148.60,38.57 150.12,39.57 151.44,40.28 151.56,40.28 151.56,40.15 150.04,39.36 149.23,38.76 149.04,38.70 148.40,38.13 148.19,38.03 147.42,37.30 147.19,37.15 145.90,35.76 144.90,34.47 144.00,33.03 143.23,31.47 142.75,30.22 142.29,28.63 141.98,26.95 141.83,25.05 141.88,23.34 142.08,21.76 142.40,20.28 142.92,18.65 143.48,17.30 143.90,16.49 143.92,16.34",
        "142.54,24.74 142.50,25.51 142.67,27.18 142.81,28.03 143.23,29.65 143.52,30.49 144.31,32.26 145.31,33.92 145.67,34.32 145.73,34.26 145.69,34.11 145.40,33.74 144.67,32.53 144.02,31.22 143.35,29.45 142.88,27.36 142.71,26.11 142.67,24.80",
        "169.42,44.24 169.35,44.28 169.35,44.38 169.67,45.34 169.92,46.68 169.98,48.07 169.81,49.86 169.69,50.49 169.44,51.24 169.46,51.36 169.56,51.40 169.98,49.90 170.12,48.36 170.12,47.42 170.06,46.63 169.85,45.47 169.54,44.36",
        "169.08,47.92 168.98,48.03 168.92,49.13 168.77,50.03 168.27,51.63 168.00,52.26 167.33,53.40 166.42,54.59 166.02,54.97 166.04,55.09 166.21,55.03 167.27,53.80 167.94,52.76 168.56,51.36 168.88,50.30 169.12,48.45 169.15,48.01",
        "149.62,53.57 149.60,53.68 149.81,54.05 150.46,54.92 151.04,55.57 151.21,55.61 151.12,55.42 150.42,54.63 150.31,54.38 149.94,53.95 149.77,53.61",
    ],
    "zig_circle": [
        "174.75,23.13 174.19,23.32 173.67,23.80 173.44,24.34 173.42,24.88 173.69,25.59 173.90,25.82 174.50,26.20 175.02,26.24 175.60,26.11 175.88,25.97 176.21,25.68 176.46,25.15 176.52,24.59 176.46,24.24 176.31,23.90 175.98,23.49 175.60,23.26 175.25,23.13"
    ],
    "zig": [
        "174.56,23.57 174.71,23.59 174.81,23.74 175.23,24.95 175.33,24.95 175.52,24.70 175.73,24.63 176.10,24.65 176.25,24.76 176.25,24.88 176.15,24.99 175.67,25.03 175.52,25.55 175.38,25.80 175.23,25.80 175.15,25.72 174.65,24.38 174.52,24.59 174.35,24.72 173.75,24.70 173.65,24.57 173.79,24.38 174.21,24.36 174.27,24.30 174.44,23.72"
    ],
    "hand": [
        "151.04,47.61 150.83,47.45 150.60,47.47 150.46,47.59 150.06,48.24 149.98,48.24 149.69,48.03 149.35,48.13 149.08,47.90 148.94,47.90 148.71,48.09 148.44,47.86 148.15,47.90 147.85,48.34 147.42,49.22 147.40,49.68 147.60,50.18 148.00,50.57 148.48,50.76 148.85,50.76 149.79,50.49 150.00,50.49 150.12,50.40 150.92,50.20 151.08,50.03 151.10,49.82 150.90,49.59 150.60,49.57 150.15,49.70 150.04,49.59 151.02,47.92",
        "151.79,46.84 151.69,46.90 151.65,47.07 151.81,47.45 151.81,47.88 151.71,48.13 151.40,48.55 151.42,48.68 151.52,48.78 151.60,48.76 152.00,48.30 152.15,47.82 152.12,47.36 152.04,47.09",
        "152.21,46.38 152.06,46.45 152.04,46.59 152.33,47.09 152.44,47.63 152.42,47.92 152.15,48.57 151.69,49.07 151.69,49.20 151.83,49.30 152.06,49.18 152.40,48.82 152.65,48.30 152.73,47.97 152.69,47.20 152.54,46.80",
        "150.98,46.40 150.88,46.30 150.42,46.32 150.15,46.40 149.88,46.59 149.52,47.09 149.44,47.32 149.48,47.57 149.56,47.63 149.71,47.57 149.85,47.20 150.21,46.78 150.56,46.63 150.85,46.63 151.00,46.51",
        "151.19,45.80 151.08,45.72 150.52,45.70 149.96,45.84 149.62,46.07 149.15,46.51 148.85,47.13 148.83,47.57 149.00,47.65 149.12,47.55 149.29,46.95 149.42,46.72 149.75,46.36 150.23,46.11 150.56,46.03 151.06,46.03 151.17,45.95",
    ],
    "guide": [
        "159.11,130.29 159.22,130.50 159.57,130.68 160.05,130.75 160.36,130.66 159.84,130.08 159.43,129.87 159.34,129.89",
        "161.45,129.12 161.30,129.20 161.28,129.33 161.61,129.72 161.59,129.81 160.95,129.22 160.80,129.20 160.70,129.29 160.74,129.45 161.26,130.02 161.24,130.10 160.40,129.33 160.30,129.29 160.18,129.41 160.22,129.60 160.97,130.37 160.86,130.41 160.26,129.85 160.05,129.95 160.09,130.12 161.05,131.10 160.99,131.18 160.49,131.20 160.38,131.43 160.51,131.58 160.93,131.64 162.18,131.58 162.38,131.50 162.70,131.10 162.76,130.70 162.68,130.35",
        "161.34,128.87 161.05,128.39 160.61,128.06 160.01,127.91 159.49,128.02 159.13,128.22 158.72,128.72 158.61,129.39 158.45,129.79 158.18,130.02 157.70,130.10 157.36,129.95 157.09,129.62 157.03,129.29 157.13,128.95 157.57,128.58 158.07,128.58 158.43,128.79 158.74,128.29 158.43,128.04 158.18,127.95 157.61,127.93 157.05,128.12 156.72,128.45 156.47,128.95 156.47,129.64 156.65,130.08 157.09,130.52 157.34,130.66 158.03,130.72 158.51,130.56 158.95,130.16 159.20,129.64 159.28,129.06 159.59,128.66 159.93,128.56 160.28,128.60 160.72,129.02 161.07,129.10 161.30,128.98",
    ],
    "phones": [
        "121.96,111.75 121.31,112.12 121.00,112.50 120.81,112.88 120.73,113.27 120.73,114.40 120.81,114.83 121.21,115.35 121.46,115.48 121.65,115.42 121.73,115.23 121.69,114.02 121.08,113.67 121.04,113.15 121.25,112.67 121.75,112.21 122.27,112.04 122.77,112.10 123.15,112.29 123.56,112.73 123.77,113.21 123.73,113.65 123.27,113.90 123.15,114.12 123.15,115.29 123.25,115.46 123.46,115.44 123.83,115.15 124.12,114.52 124.15,113.25 124.04,112.79 123.54,112.12 123.02,111.81 122.75,111.73"
    ],
    "play": [
        "13.69,178.25 12.21,177.35 11.88,177.31 11.75,177.52 11.77,179.43 11.90,179.48 12.17,179.37 13.69,178.43",
        "18.02,177.10 17.60,177.10 17.33,177.31 17.29,177.43 17.29,179.41 17.48,179.64 17.90,179.62 18.08,179.48 18.15,179.31 18.19,177.39",
        "19.38,177.06 19.15,177.12 18.98,177.35 19.00,179.48 19.10,179.60 19.52,179.64 19.71,179.54 19.83,179.29 19.88,177.41 19.79,177.10",
        "15.98,176.81 15.75,176.93 15.62,177.20 14.94,179.68 15.00,179.85 15.19,179.77 15.33,179.43 15.62,178.29 16.06,177.02 16.06,176.87",
    ],
    "num1": [
        "96.81,16.02 96.66,16.06 96.64,16.25 96.87,17.21 96.95,18.92 96.87,19.75 96.43,21.42 96.54,21.62 96.72,21.54 96.89,21.19 97.31,19.02 97.22,17.21 97.04,16.48",
        "88.85,14.88 88.52,15.04 88.37,15.38 87.81,15.96 86.89,16.48 86.64,16.71 86.58,17.60 86.70,17.83 86.89,17.85 87.72,17.50 88.06,17.25 88.25,17.31 88.25,21.77 88.45,22.02 89.48,22.04 89.64,21.94 89.72,21.67 89.87,15.21 89.79,15.02 89.64,14.92",
        "91.91,13.50 91.72,13.58 91.75,13.83 92.70,14.69 93.37,15.58 93.66,16.10 94.08,17.46 94.16,18.62 94.04,19.67 93.68,20.85 92.93,22.04 92.29,22.73 91.56,23.33 91.52,23.50 91.66,23.67 92.04,23.56 92.64,23.08 93.60,22.00 94.25,20.77 94.43,20.21 94.66,19.10 94.68,18.48 94.48,17.04 94.25,16.17 93.58,15.04 92.98,14.31 92.22,13.65",
        "85.52,13.33 85.25,13.42 84.45,14.04 83.50,15.19 82.87,16.44 82.64,17.27 82.56,18.15 82.64,19.75 83.06,21.02 83.72,22.19 84.14,22.69 84.85,23.33 85.20,23.54 85.43,23.46 85.39,23.10 84.22,22.00 83.48,20.79 83.02,19.15 83.00,18.25 83.20,17.02 83.68,15.79 84.33,14.85 85.08,14.08 85.66,13.67 85.70,13.46",
        "94.25,13.19 94.18,13.23 94.20,13.40 94.93,14.33 95.60,15.54 95.98,16.65 96.18,17.62 96.22,18.69 96.31,18.83 96.41,18.85 96.56,18.60 96.54,17.85 96.16,16.00 95.56,14.73 94.93,13.77 94.45,13.25",
        "83.27,12.52 83.04,12.50 82.37,13.25 81.95,13.81 81.95,14.04 82.12,14.06 82.83,13.17 83.25,12.75 83.31,12.62",
    ],
    "num2": [
        "291.52,18.35 291.42,18.50 291.42,19.96 291.48,20.23 291.65,20.25 291.79,20.02 291.73,19.60 291.75,18.50 291.67,18.38",
        "298.40,15.52 297.98,15.77 297.54,16.27 297.31,16.77 297.25,17.06 297.29,17.31 297.44,17.40 298.50,17.48 298.81,16.85 299.06,16.60 299.35,16.50 299.67,16.50 300.00,16.60 300.31,16.92 300.35,17.73 299.90,18.42 298.46,19.67 297.35,20.83 296.92,21.73 296.85,22.19 297.04,22.29 301.46,22.46 301.60,22.29 301.62,21.27 301.56,21.17 299.31,21.02 299.19,20.94 299.19,20.83 300.96,19.25 301.56,18.44 301.83,17.48 301.83,17.10 301.65,16.40 301.23,15.88 300.60,15.48 299.90,15.31 299.23,15.31",
        "303.10,14.04 302.96,14.04 302.83,14.15 302.83,14.35 303.42,14.83 304.06,15.56 304.83,16.94 305.10,18.02 305.12,19.48 304.90,20.65 304.65,21.27 303.75,22.62 302.35,23.81 302.31,24.00 302.46,24.12 302.96,23.90 304.15,22.85 305.06,21.35 305.44,20.25 305.54,19.65 305.56,18.71 305.48,17.67 304.90,16.08 304.15,15.00 303.69,14.50",
        "296.56,13.75 296.27,13.81 295.52,14.35 294.73,15.17 294.31,15.77 293.69,17.10 293.48,17.81 293.40,18.50 293.44,19.90 293.85,21.29 294.06,21.75 294.77,22.81 295.50,23.56 295.92,23.83 296.06,23.83 296.19,23.73 296.15,23.50 295.54,22.98 294.92,22.27 294.44,21.50 294.08,20.69 293.83,19.52 293.83,18.40 294.08,17.15 294.73,15.83 295.56,14.85 296.04,14.42 296.60,14.04 296.65,13.83",
        "304.33,12.02 304.25,12.12 304.33,12.33 305.38,13.12 306.44,14.31 307.00,15.21 307.50,16.31 307.71,16.38 307.79,16.17 307.52,15.48 306.77,14.21 305.38,12.69 304.46,12.02",
        "300.60,11.54 300.58,11.71 300.65,11.77 302.12,12.08 303.54,12.71 304.79,13.58 305.56,14.35 305.75,14.31 305.75,14.19 305.58,13.94 304.88,13.25 304.15,12.69 303.48,12.29 302.42,11.83 301.71,11.62 300.77,11.46",
    ],
    "searchL": [
        "30.13,15.16 29.65,15.02 25.90,14.58 24.96,14.68 23.50,15.52 20.92,17.23 18.29,19.20 15.05,22.02 11.77,25.39 11.46,26.10 11.05,30.64 11.29,30.68 11.61,30.39 13.61,27.89 16.96,24.41 19.92,21.81 22.23,20.06 24.50,18.50 27.38,16.77 30.09,15.39"
    ],
    "searchL_arrow": [
        "31.00,16.37 30.11,16.31 29.90,16.70 27.40,17.91 26.88,18.33 24.34,19.89 20.75,22.52 18.44,24.45 16.11,26.70 14.11,28.85 12.75,30.58 12.21,30.91 12.09,31.31 12.11,31.75 12.40,31.83 13.02,31.56 13.09,31.41 12.94,31.16 13.02,30.95 15.21,28.39 17.61,25.91 20.77,23.08 23.02,21.33 26.23,19.16 30.07,17.04 30.52,17.23 30.65,17.18 31.02,16.58"
    ],
    "searchR": [
        "243.33,14.62 243.10,14.52 239.21,13.98 238.48,13.96 238.00,14.10 234.35,16.25 230.69,18.88 227.67,21.44 225.33,23.69 224.71,24.42 224.48,24.92 224.33,25.56 223.96,29.60 224.10,29.65 225.96,27.44 229.31,24.04 233.10,20.83 236.90,18.19 237.35,18.00 238.00,17.52 240.25,16.27 243.27,14.83"
    ],
    "searchR_arrow": [
        "244.21,15.85 243.42,15.73 243.25,15.85 243.12,16.12 241.38,16.94 238.96,18.25 235.88,20.21 233.21,22.15 230.83,24.12 229.23,25.62 227.33,27.56 225.56,29.67 225.08,29.85 224.96,30.17 224.92,30.73 225.17,30.79 225.73,30.54 225.81,30.44 225.73,30.00 228.42,27.02 231.56,24.04 233.92,22.10 236.29,20.40 239.81,18.21 243.27,16.44 243.46,16.44 243.75,16.65 244.21,16.00"
    ],
    "fwd": [
        "28.33,107.64 28.35,107.85 28.71,108.35 29.25,108.35 31.75,109.60 34.77,110.85 37.33,111.72 37.52,111.70 37.62,111.58 37.52,111.39 34.23,110.25 30.90,108.81 29.35,108.02 29.21,107.83 29.29,107.66 29.23,107.54 28.46,107.54"
    ],
    "rev": [
        "77.84,107.50 77.61,107.37 76.99,107.35 76.86,107.48 76.88,107.81 76.47,108.06 73.20,109.60 69.97,110.87 68.99,111.16 68.80,111.31 68.76,111.48 68.90,111.56 69.11,111.54 70.97,110.87 72.24,110.31 72.63,110.22 75.49,108.93 76.97,108.16 77.38,108.25 77.80,107.66"
    ],
}


def sign(name, what, dx=0.0, dy=0.0, face="top", color=WHITE, src=CLOSE, **k):
    """a printed sign from SIGNS; every outline is filled"""
    for o in SIGNS[name]:
        q = [[round(float(a) + dx, 2), round(float(b) + dy, 2)] for a, b in (p.split(",") for p in o.split())]
        X, Y = [p[0] for p in q], [p[1] for p in q]
        P.print("printed_icon", [min(X), min(Y), max(X), max(Y)], src, face, icon=what, outline=q, color=color, **k)


DOTS_BROWSE = "1: 0-17 40-55 / 1: 0-16 41-55 / 1: 0-14 43-55 / 1: 0-13 45-55 / 1: 0-12 46-55 / 1: 0-11 47-55 / 1: 0-10 48-55 / 1: 0-9 49-55 / 1: 0-8 50-55 / 1: 0-7 50-55 / 1: 0-4 51-55 / 1: 0-3 51-55 / 1: 0-3 52-55 / 1: 0-2 52-55 / 1: 0-2 53-55 / 2: 0-1 53-55 / 3: 0-1 54-55 / 3: 0-0 54-55 / 1: 0-0 55-55 / 2: 0-0 54-55 / 1: 0-0 53-55 / 4: 0-1 53-55 / 1: 0-1 52-55 / 2: 0-2 52-55 / 2: 0-3 51-55 / 2: 0-4 50-55 / 1: 0-5 49-55 / 1: 0-6 48-55 / 1: 0-6 41-41 47-55 / 1: 0-7 39-42 46-55 / 1: 0-8 37-43 45-55 / 1: 0-9 35-55 / 1: 0-10 34-55 / 1: 0-12 35-55 / 1: 0-13 19-22 37-55 / 1: 0-15 18-30 38-55 / 1: 0-32 39-55 / 1: 0-24 27-27 31-34 39-55 / 1: 0-22 33-35 40-41 44-55 / 1: 0-21 34-35 44-55 / 1: 0-20 35-36 45-55 / 1: 0-12 19-19 35-36 45-55 / 2: 0-11 36-37 45-55 / 1: 0-10 36-37 45-55 / 3: 0-9 36-37 45-55 / 2: 0-9 45-55 / 1: 0-11 14-14 44-55 / 1: 0-15 44-55 / 1: 0-15 42-55 / 1: 0-12 42-55 / 1: 0-12 41-55 / 1: 0-13 18-19 40-55 / 1: 0-14 18-20 35-36 39-55 / 1: 0-15 17-21 34-55"
DOTS_GUIDE = "13: 0-12 43-55 / 1: 0-13 43-55 / 1: 0-55 / 3: 0-15 40-55 / 4: 0-21 34-55"


def dot_field(rows, x0, y0, pitch_x, pitch_y, dia):
    """rows: '<how many rows>: <first>-<last dot> <first>-<last dot> / ...', read dot by dot on the close ups"""
    pts, j = [], 0
    for part in rows.split(" / "):
        n, spans = part.split(": ")
        for _ in range(int(n)):
            for a, b in (q.split("-") for q in spans.split()):
                pts += [[round(x0 + i * pitch_x, 2), round(y0 + j * pitch_y, 2)] for i in range(int(a), int(b) + 1)]
            j += 1
    X, Y = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_dots",
        [round(min(X) - dia / 2, 2), round(min(Y) - dia / 2, 2), round(max(X) + dia / 2, 2), round(max(Y) + dia / 2, 2)],
        "S_BROWSE+S_GUIDE",
        points=pts,
        dot_mm=dia,
        color="#dfe0de",
        note=f"{len(pts)} dots, {pitch_x} mm apart",
    )


polar = lambda cx, cy, r, a: [round(cx + r * math.sin(math.radians(a)), 2), round(cy - r * math.cos(math.radians(a)), 2)]


def knob_scale(cx, cy, r, tick, dot_r, dot_d, top_r):
    """ring, ticks every 34.5 degrees, a pin with a dot at the top and at both ends"""
    P.print(
        "printed_arc",
        [round(cx - r - 0.15, 2), round(cy - r - 0.15, 2), round(cx + r + 0.15, 2), round(cy + r + 0.15, 2)],
        CLOSE,
        centre=[round(cx, 2), cy],
        r_inner=round(r - 0.15, 2),
        r_outer=round(r + 0.15, 2),
        w_centre=0.3,
        w_ends=0.3,
        arcs=[dict(a0=-139, a1=139)],
        color=WHITE,
        note="scale ring, open at the front; degrees from the rear, clockwise",
    )
    for a in (-103.5, -69, -34.5, 34.5, 69, 103.5):
        stroke([polar(cx, cy, r, a), polar(cx, cy, tick, a)], 0.32, note="scale tick")
    stroke([polar(cx, cy, r + 0.3, 0), polar(cx, cy, top_r, 0)], 0.25, note="top pin")
    dot(*polar(cx, cy, top_r, 0), 0.85)
    for a in (-139, 139):
        stroke([polar(cx, cy, r + 0.25, a), polar(cx, cy, dot_r, a)], 0.32, note="end pin")
        dot(*polar(cx, cy, dot_r, a), dot_d)


ON = lambda what, level: dict(on=what, level=level)

for x0, x1 in ((107.65, 108.3), (209.65, 210.4)):
    P.print("recess", [x0, 5.6, x1, 183.2], "FLAT", color="#040405", note="groove, not ink: see body.seams")
for s, dx in (("deck_left", 0.0), ("deck_right", DECK)):  # both decks; x as on the left deck
    X = lambda v: round(v + dx, 2)
    w = lambda t, x0, y0, x1, y1, **k: word(t, x0 + dx, y0, x1 + dx, y1, **k)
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
    for r0, r1, what in (
        (35.05, 36.15, "outer white ring"),
        (18.8, 20.3, "second white ring"),
        (5.55, 9.8, "centre ring, without the notch of the mark"),
    ):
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
            **ON(f"{s}.jog", 12.95),
        )
    w("VINYL", 5.95, 103.65, 11.85, 105.6, color="#e8f2ff", **ON(f"{s}.vinyl", 2.1))
    dot(X(4.8), 99.4, 1.15, note="percent-like sign at the upper left of VINYL")
    stroke([(X(2.64), 99.35), (X(4.72), 101.6)], 0.4)
    dot(X(3.4), 103.15, 1.05)
    stroke([(X(3.4), 103.15), (X(4.35), 102.3)], 0.35)
    stroke([(X(12.26), 108.9), (X(14.6), 110.8), (X(15.8), 109.8)], 0.35, note="hook at the lower right of VINYL")
    stroke([(X(4.15), 113.55), (X(6.05), 113.55)], 0.5)
    w("4BEAT", 6.4, 112.5, 14.7, 114.4, note="long press of IN")
    w("LOOP", 10.6, 123.3, 21.6, 126.2)
    w("IN", 8.1, 117.45, 10.4, 119.7, color="#c3a69d", **ON(f"{s}.loop_in", 2.12))
    w("OUT", 20.3, 117.1, 25.65, 119.55, color="#ffb46a", **ON(f"{s}.loop_out", 2.12))
    w("SHIFT", 11.1, 130.6, 20.5, 133.0, color="#2a2a2c", weight="light", **ON(f"{s}.shift", 2.17))
    w("HOT CUE", 34.6, 130.35, 46.25, 132.9, color="#ffffff", **ON(f"{s}.hot_cue", 2.15))
    w("ROLL", 61.85, 130.6, 68.75, 133.0, color="#aab0cf", **ON(f"{s}.roll", 2.15))
    stroke([(X(31.85), 137.1), (X(33.75), 137.1)], 0.5)
    w("FX", 34.1, 136.1, 37.3, 138.0, note="long press of HOT CUE")
    stroke([(X(56.45), 137.1), (X(58.25), 137.1)], 0.5)
    w("SAMPLER", 58.6, 136.1, 71.1, 138.0, note="long press of ROLL")
    sign("fwd", "arrow toward the front left", dx)
    sign("rev", "arrow toward the front right", dx)
    for t, a0, a1, r in (("FWD +", 206.1, 198.1, 53.7), ("REV -", 159.8, 152.6, 53.5)):
        P.print(
            "printed_arc_text",
            [X(29.6 if t[0] == "F" else 71.4), 110.0, X(36.7 if t[0] == "F" else 77.9), 113.8],
            CLOSE,
            centre=[jx, jy],
            r_mm=r,
            from_deg=a0,
            to_deg=a1,
            size_mm=1.85,
            reads="from outside",
            text=t,
            color=WHITE,
        )
    for pts in (BEAT_L, BEAT_R):
        shape([[X(x), y] for x, y in pts], OFFGREY, note="not ink: window of a beat align arrow, shown unlit; lit #fb3b35")
    for y in (113.1, 125.1):
        bar(X(45.0), y - 0.2, X(61.4), y + 0.2, "#ee3a3a")
    for ys in ((113.87, 114.6), (117.3, 117.96), (123.6, 124.4)):
        P.print(
            "printed_dots",
            [X(45.35), ys[0] - 0.12, X(61.2), ys[1] + 0.12],
            "S_ALIGN",
            points=[[X(45.46 + 0.7 * i), y] for y in ys for i in range(23)],
            dot_mm=0.24,
            color="#dfe0de",
        )
    w("BEAT ALIGN", 46.1, 115.1, 60.4, 116.95)
    bar(X(48.45), 120.25, X(59.25), 120.55)
    bar(X(47.2), 120.98, X(57.95), 121.28)
    for i in range(5):
        t = 0.45 if i in (0, 4) else 0.25
        bar(X(48.68 + 2.58 * i) - t / 2, 118.75, X(48.68 + 2.58 * i) + t / 2, 120.4, note="upper ruler")
        bar(X(47.45 + 2.56 * i) - t / 2, 121.1, X(47.45 + 2.56 * i) + t / 2, 122.75, note="lower ruler")
    w("SYNC", 12.55, 143.55, 19.55, 146.15, color="#d9564e", **ON(f"{s}.sync", 2.15))
    w("CUE", 13.3, 159.5, 18.6, 162.15, color="#ff9a3c", **ON(f"{s}.cue", 2.15))
    for y, t in ((150.65, "MASTER"), (167.95, "back to start")):
        P.print(
            "printed_box",
            [X(7.0), y, X(25.3), round(y + 2.55, 2)],
            CLOSE,
            color="#eceeec",
            corner_r=0.1,
            note=f"white printed plate, dark sign on it: {t}, with SHIFT",
        )
    w("MASTER", 11.2, 151.1, 21.2, 152.8, color="#1d1d1f")
    bar(X(15.0), 168.5, X(15.4), 169.95, "#1d1d1f", note="back to start: bar")
    shape([[X(17.25), 168.5], [X(17.25), 169.95], [X(15.6), 169.22]], "#1d1d1f", note="back to start: arrow head")
    sign("play", "play / pause", dx, color="#35e58a", **ON(f"{s}.play", 2.17))
    for t, x0, y0, x1, y1 in (
        ("1", 33.0, 141.95, 34.3, 145.75),
        ("2", 57.45, 141.75, 59.8, 145.6),
        ("3", 33.0, 166.55, 35.3, 170.4),
        ("4", 57.5, 166.5, 60.05, 170.25),
    ):
        w(t, x0, y0, x1, y1, color="#d98b92", weight="light", **ON(f"{s}.pad_{t}", 2.07))
    w("TEMPO", 82.65, 124.6, 96.7, 127.45, level=-2.55)
    tx = TEMPO_X[s]
    P.print(
        "recess",
        [round(tx - 1.47, 2), 132.25, round(tx + 1.47, 2), 173.2],
        "FLAT",
        color="#020203",
        note="not ink: slot in the tray floor",
        level=-2.55,
    )
    for i, y in enumerate((134.69, 138.33, 141.84, 145.35, 148.86, 152.6, 156.2, 159.75, 163.35, 166.85, 170.55)):
        t = 0.5 if i in (0, 5, 10) else 0.28
        for a, b in ((-7.95, -1.65), (1.65, 7.95)):
            bar(tx + a, y - t / 2, tx + b, y + t / 2, level=-2.55)
    bar(X(101.0), 134.3, X(103.6), 134.88, "#ee3a3a", note="minus")
    bar(X(100.6), 170.65, X(103.25), 171.2, "#ee3a3a", note="plus, lying arm")
    bar(X(101.62), 169.65, X(102.2), 172.2, "#ee3a3a", note="plus, upright arm")
    small, large = [], []
    for j in range(18):
        (large if j in (4, 9) else small).extend(
            [
                [X(100.8 + 0.702 * i), round(135.8 + 0.706 * j, 2)]
                for i in range(0 if j < 13 else 2 if j == 13 else 3 if j == 14 else 4, 5)
            ]
        )
    for j in range(16):
        (large if j in (8, 13) else small).extend(
            [
                [X(100.5 + 0.7 * i), round(158.4 + 0.7035 * j, 2)]
                for i in range(4 if j < 3 else 3 if j == 3 else 2 if j == 4 else 0, 5)
            ]
        )
    for pts, d in ((small, 0.24), (large, 0.36)):
        P.print(
            "printed_dots",
            [X(100.3), min(p[1] for p in pts) - d / 2, X(103.8), max(p[1] for p in pts) + d / 2],
            "S_TEMPO",
            points=pts,
            dot_mm=d,
            color="#e6e4d8",
            note="dot strips above and below the tempo arrows",
        )
    for pts in (TEMPO_UP, TEMPO_DOWN):
        shape([[X(x), y] for x, y in pts], OFFGREY, note="not ink: window of a tempo arrow, shown unlit; lit #fb3b35")
    P.print(
        "printed_fill",
        [X(100.61), 152.08, X(103.49), 153.13],
        "S_TEMPO",
        color="#3fe07a",
        corner_r=0.3,
        note="not ink: tempo centre lamp",
    )
    sign("searchL" if dx == 0 else "searchR", "white band along the jog, its ends cut slanting")
    sign("searchL_arrow" if dx == 0 else "searchR_arrow", "double arrow along the jog")
    bx, by = (
        (jx + 0.17, jy - 0.65) if dx == 0 else (jx + 1.5, jy - 1.35)
    )  # the band of the right deck lies 1.3 mm farther right and 0.7 mm farther back, on every picture
    more, r = (0, 52.9) if dx == 0 else (0.8, 53.2)
    for t, a0, a1 in (("-", -48.6, -47.2), ("SEARCH", -46.1, -33.4), ("+", -32.8, -31.0)):
        ends = [polar(bx, by, q, a + more) for q in (r, r + 1.9) for a in (a0, a1)]
        P.print(
            "printed_arc_text",
            [min(e[0] for e in ends), min(e[1] for e in ends), max(e[0] for e in ends), max(e[1] for e in ends)],
            CLOSE,
            centre=[round(bx, 2), round(by, 2)],
            r_mm=r,
            from_deg=a0 + more,
            to_deg=a1 + more,
            size_mm=1.9,
            text=t,
            color="#1a1a1c",
            weight="light",
            note="thin dark letters on the white band",
        )
sign("num1", "deck number 1 between curved marks")
sign("num2", "deck number 2 between curved marks")

for n, dx in ((1, 0.0), (2, CHANNEL)):
    w = lambda t, x0, y0, x1, y1, **k: word(t, x0 + dx, y0, x1 + dx, y1, **k)
    w("LOAD", 116.9, 6.75, 127.75, 9.7, **ON(f"mixer.load_{n}", 1.8))
    knob_scale(122.7 + dx, 24.8, 9.25, 10.85, 10.85, 1.2, 10.75)
    knob_scale(122.6 + dx, 48.2, 10.2, 11.8, 12.1, 1.3, 11.5)
    knob_scale(122.5 + dx, 72.0, 10.2, 11.8, 12.1, 1.3, 11.5)
    w("GAIN", 119.55, 33.2, 125.8, 35.1)
    w("HIGH", 119.4, 57.85, 125.7, 59.8)
    w("LOW", 119.55, 81.35, 125.4, 83.3)
    w("FILTER", 118.2, 105.2, 126.8, 107.1)
    segs = ((3.8, 24, 0.9, 1.05), (31, 54.5, 1.1, 1.35), (60.5, 91.5, 1.35, 1.6), (98.5, 136.4, 1.6, 1.9))
    P.print(
        "printed_arc",
        [round(110.65 + dx, 2), 84.4, round(134.25 + dx, 2), 104.8],
        "FLAT",
        centre=[round(122.45 + dx, 2), 96.2],
        r_outer=11.8,
        w_centre=0.9,
        w_ends=1.9,
        arcs=[dict(a0=a, a1=b, w0=c, w1=e) for a, b, c, e in segs] + [dict(a0=-b, a1=-a, w0=e, w1=c) for a, b, c, e in segs],
        color="#e9e8e3",
        note="eight bars with square ends, the outer edge of all on one circle, wider toward the front",
    )
    sign("phones", "headphones", dx, color="#ff9d42", **ON(f"mixer.cue_{n}", 2.0))
    P.print("recess", [120.9 + dx, 129.92, 124.0 + dx, 170.8], "FLAT", color="#020203", note="not ink: slot")
    for y, ends in ((132.3, ((112.2, 120.9), (124.1, 132.75))), (168.8, ((112.4, 120.9), (124.3, 133.0)))):
        [bar(p + dx, y - 0.3, q + dx, y + 0.3) for p, q in ends]
    for y in (136.9, 141.4, 146.0, 150.5, 155.05, 159.55, 164.1):
        [bar(p + dx, y - 0.19, q + dx, y + 0.19) for p, q in ((115.4, 117.8), (127.3, 129.65))]
for x0, x1, x2, x3 in ((138.55, 141.7, 135.2, 138.55), (179.55, 176.4, 182.75, 179.55)):
    stroke(
        [(x1, 6.95), (x0, 6.95), (x0, 132.3), (x2, 132.3)], 0.36, note="long bracket from the browser down to the volume faders"
    )
word("BROWSER", 152.4, 5.15, 165.6, 7.05)
for a, b in ((142.4, 151.7), (166.5, 175.8)):
    bar(a, 6.95, b, 7.25, "#d8323a")
bar(139.4, 57.7, 178.6, 58.0, "#d8323a")
bar(139.45, 123.9, 178.3, 124.2, "#d8323a")
bar(139.45, 140.95, 178.3, 141.25, "#d8323a")
for x, y, x1 in ((135.55, 10.8, 137.2), (182.55, 10.8, 180.8), (141.35, 115.2, 139.65), (176.7, 115.25, 178.35)):
    dot(x, y, 1.35, note="pin head")
    stroke([(x, y), (x1, y)], 0.32, note="pin")
dot_field(DOTS_BROWSE, 140.07, 8.62, 0.6951, 0.6935, 0.26)
dot_field(DOTS_GUIDE, 140.1, 125.6, 0.6909, 0.6915, 0.26)
sign("energy", "energy band: it widens clockwise and runs on as a thin line toward ASSISTANT", color="#e6e4de")
sign("swirl", "thin line round ASSISTANT")
stroke(
    [(154.2, 38.6), (155.7, 39.12), (157.3, 39.5), (159.15, 39.7), (160.3, 39.76), (161.6, 40.05), (163.4, 40.95), (164.9, 42.2)],
    0.42,
    color="#efeee8",
    note="the same line between the energy band and ASSISTANT",
)
sign("lines", "thin arc")
sign("zig_circle", "round badge of the energy scale", color="#e6e4de")
sign("zig", "pulse line in the badge", color="#1d1d1f")
sign("hand", "tapping hand", color="#dcdad5")
P.print(
    "printed_arc_text",
    [169.3, 26.8, 175.6, 36.9],
    "S_BROWSE",
    centre=[159.0, 24.6],
    r_mm=17.0,
    from_deg=136.3,
    to_deg=99.5,
    size_mm=1.85,
    reads="from outside",
    text="ENERGY",
    color=WHITE,
)
stroke([(151.35, 51.05), (151.85, 52.1)], 0.42, note="dash before ASSISTANT")
P.print(
    "printed_arc_text",
    [152.1, 51.5, 165.6, 56.3],
    "S_BROWSE",
    centre=[158.95, 48.2],
    r_mm=8.0,
    from_deg=238.5,
    to_deg=122,
    size_mm=1.9,
    reads="from outside",
    text="ASSISTANT",
    color=WHITE,
)
for y in (46.1, 47.7, 49.2, 50.85):
    dot(156.85, y, 0.72, "#ffffff", **ON("mixer.assistant", 2.0))
    bar(157.6, y - 0.25, 161.55, y + 0.25, "#ffffff", **ON("mixer.assistant", 2.0))
knob_scale(159.05, 72.0, 10.15, 11.75, 12.1, 1.3, 11.5)
knob_scale(159.05, 95.6, 10.15, 11.75, 12.1, 1.3, 11.5)
word("MASTER", 153.7, 81.45, 164.4, 83.3)
word("HEADPHONES", 150.1, 105.9, 168.0, 107.85)
word("MASTER", 152.6, 112.45, 165.1, 114.6, color="#c98a94", **ON("mixer.cue_master", 2.0))
P.print(
    "printed_box",
    [149.1, 125.4, 168.8, 134.45],
    "S_GUIDE",
    color="#cfcdc8",
    corner_r=0.9,
    note="white printed frame, 0.55 mm wide round the hole of the BEATMATCH GUIDE key; the key covers its middle",
)
word("BEATMATCH", 151.2, 135.75, 166.65, 137.6)
word("GUIDE", 154.95, 138.25, 162.85, 140.15)
sign("guide", "lying eight with an open hand", color="#ffffff", **ON("mixer.guide", 2.0))
P.print("recess", [139.05, 177.33, 178.65, 180.18], "FLAT", color="#020203", note="not ink: slot of the crossfader")
for x, y0, y1, t in (
    (141.0, 168.5, 185.7, 0.5),
    (159.0, 168.6, 185.7, 0.5),
    (176.85, 168.5, 185.7, 0.5),
    (145.6, 172.2, 185.5, 0.34),
    (150.0, 172.2, 185.5, 0.34),
    (167.9, 172.2, 185.5, 0.34),
    (172.35, 172.2, 185.5, 0.34),
):
    bar(x - t / 2, y0, x + t / 2, 177.33)
    bar(x - t / 2, 180.18, x + t / 2, y1)
P.brand([145.7, 148.3, 172.4, 160.6], "FLAT", "maker logo")
P.brand([114.4, 178.1, 131.3, 183.2], "FLAT", "software logo")
P.brand([182.9, 177.1, 205.8, 183.9], "FLAT", "product name on two lines, capitals 2.8 mm high")
for t, x0, z0, x1, z1 in (("MASTER", 162.5, 22.8, 173.2, 24.6), ("R", 182.0, 18.0, 183.6, 19.8), ("L", 153.4, 17.9, 154.7, 19.7)):
    word(t, x0, z0, x1, z1, "REAR+U_REAR", "rear")
P.brand(
    [250.2, 8.1, 288.4, 19.6],
    "REAR+U_REAR",
    "software logo, +-2 mm sideways: the studio picture has it 3.5 mm farther to larger x than the used unit",
    face="rear",
)
P.brand([27.0, 6.0, 62.5, 21.9], "REAR+U_REAR", "maker logo", face="rear")


def on_front(pts, color=WHITE, **k):
    P.print(
        "printed_icon",
        [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
        "FRONT+U_TOP+LEFT",
        "front",
        icon="headphones",
        outline=pts,
        color=color,
        **k,
    )


def bow(cx, cz, r, a0, a1, n=14):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
            round(cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
        ]
        for i in range(n + 1)
    ]


on_front(
    bow(196.35, 16.75, 2.65, 180, 0)
    + [[199.0, 14.9], [198.6, 13.9], [197.65, 13.7], [197.45, 13.9], [197.45, 16.1], [198.35, 16.75]]
    + bow(196.35, 16.75, 2.0, 0, 180)
    + [[195.25, 16.1], [195.25, 13.9], [195.05, 13.7], [194.1, 13.9], [193.7, 14.9]],
    note="headphone sign beside the socket",
)
RUN = [[196.65, 12.25], *bow(206.9, 16.1, 3.85, -90, 90), *bow(196.65, 16.1, 3.85, 90, 270)]
P.print(
    "printed_path",
    [192.65, 12.1, 210.9, 20.1],
    "FRONT+U_TOP+LEFT",
    "front",
    points=RUN,
    line_mm=0.35,
    color=WHITE,
    note="rounded outline round the headphone sign and the socket",
)
P.brand([142.0, 7.7, 177.3, 23.0], "FRONT+U_TOP+LEFT+RIGHT", "maker logo", face="front")
P.brand(
    [77.6, 5.6, 115.7, 23.2],
    "LEFT+U_LEFT",
    "maker logo; places as [y from the rear edge, height above the desk], +-0.8 mm",
    face="left",
)
P.brand(
    [78.5, 5.8, 114.6, 23.5],
    "RIGHT",
    "maker logo; places as [y from the rear edge, height above the desk], +-1.2 mm",
    face="right",
)

# ---- 12 PROOF AND WORDS -----------------------------------------------------------------------------------------------------------------
P.materials = [
    dict(part="shell and deck face", material="ABS (est)", finish="matt black, fine dense grain", color="#1d1d1f", src="FLAT"),
    dict(part="jog cone", material="plastic", finish="satin graphite metallic paint", color="#2b2b2d", src="LEFT"),
    dict(
        part="browser and filter knob",
        material="gloss plastic",
        finish="mirror gloss side, matt top",
        color="#0b0b0c",
        src="B_MIXER",
    ),
    dict(part="small knobs", material="plastic", finish="satin side, matt grained skirt", color="#161618", src="B_MIXER"),
    dict(
        part="lit keys and pads",
        material="clear plastic with a printed top",
        finish="satin",
        color="#cdd7e2 off, on a bright photo",
        src="U_TOP",
    ),
    dict(part="USB cable", material="fabric braid", finish="red with black V marks", color="#d3222a", src="B_REAR+U_BOTTOM"),
]
P.specs = dict(
    power="USB bus, 5 V 0.5 A (label)",
    audio="24 bit / 44.1 kHz, two outputs",
    weight_kg=pub(0.9, "UM_SPEC"),
    software="DJUCED",
    pads="4 for each deck",
    jog="touch-sensitive top, 90 mm",
)
P.io = [
    dict(panel="rear", what="master out, RCA pair (output 1-2)", count=1),
    dict(panel="rear", what="fixed braided USB cable with a USB-A plug", count=1),
    dict(panel="front", what="headphones, 3.5 mm stereo mini jack (output 3-4)", count=1),
]
P.check("width of the base", 320.3, 320, "UM_SPEC", 0.5)
P.check("depth of the base", 194.9, 195, "UM_SPEC", 0.5)
P.check("foot of the jog against the published 90 mm", 88.7, 90, "UM_SPEC", 2)
P.check("overall height, desk to the browser knob", 44.4, 49, "UM_SPEC", 1)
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
    lit_state="The straight-on studio picture shows OUT, HOT CUE, VINYL, PLAY, pads, both headphone cues, ASSISTANT and BEATMATCH GUIDE lit, SYNC weak, MASTER off, the energy ring blue.",
    reference_links=[dict(url=r["url"], shows=r["shows"], reached=False) for r in P.found if r.get("kind") == "page"],
)
P.gaps = [
    "Depth: our list said 196 mm; manual, datasheet and product sheet of the maker all state 195 mm (7.7 inch), and the pictures give 194.9.",
    "Height: the maker states 49 mm; the highest knob ends 44.4 mm above the desk on five pictures (check 'overall height'). The MK3 shows the same difference. Why the published figure is larger is not known.",
    "Shell, feet, screws, jog cone, tempo tray, RCA pair and cable boot are the same mouldings as on the MK3. Their numbers were read first on pictures of that unit and then tested here: ten pictures of the first version fit with 0.07 to 0.23 mm on key centres and jog rings, the straight front with 0.3 mm, the straight rear with 0.25 mm, the underside with 0.35 mm.",
    "Right end: only a studio picture at an angle was found, no photo of a used unit; the logo there is known to +-1.2 mm.",
    "No inside picture, service manual, exploded view or parts list was found: walls, ribs, shafts and boards are not known. No single spares are sold.",
    "The length of the USB cable is not stated anywhere: about 1.3 m, judged from the loops on two photos (+-0.4 m). The first ferrite core sits 15 to 100 mm behind the boot on different units.",
    "Estimates that no picture could settle: depth of the jog well and of the holes round the knobs, foot of the tempo cap in its tray, depth of the hollow in the front wall, thickness of deck and bottom plate, depth of the grooves in the knobs.",
    "Case screws and the oval check sticker are seen on one photo only, the underside of one used unit; no second underside photo of this version was found.",
    "The manual does not say what the round white dot beside pad 2 is; it is white on every picture, lit or not, so it may be plain ink.",
    "Printing differs from unit to unit by up to 0.6 mm; the SEARCH band and deck number of the right deck lie 1.3 to 1.5 mm off the left deck's pattern on all pictures and are placed as seen. The rear software logo lies 3.5 mm elsewhere on the studio picture than on the used unit.",
    "Several shop and software sites refused their pages or pictures; the links are kept in sources.json.",
]
P.brief = dict(
    summary="Small two-deck controller: matt black shell with leaning walls, faceted graphite jog cones with white rings, clear keys and pads with black tops that glow red, white and green at the rim, tall gloss browser knob in a lit ring, fields of fine white dots, red braided cable.",
    start_from="The Inpulse 200 MK3 packet (`hercules-djcontrol-inpulse-200-mk3`): same shell, feet, jog cone, tempo tray, rear panel and key blocks. Different here: all knobs and fader caps, two EQ bands instead of three, IN / OUT / VINYL keys, framed pads, all printing, no gloss inlays and no chrome rings, USB-A cable in red braid with two ferrite cores.",
    new_shapes=[
        "Jog cone with 24 twisted facets.",
        "Black grooved knob on a flared skirt that stands in a round hole.",
        "Smooth gloss browser knob with a rounded shoulder and a small step up to a matt disc.",
        "Clear key and pad blocks with a black printed top: a rim 1.3 mm wide and the letters glow.",
        "Large square tempo cap, scooped front and rear, in a sunk tray.",
        "Volume caps with hollow long sides.",
        "Two fields of fine dots with the printing left out.",
    ],
)
P.play = [
    "PLAY/PAUSE, CUE, SYNC, SHIFT: transport of a deck; SHIFT gives the second use printed on the white plates (MASTER, back to start).",
    "VINYL: scratch mode on or off.",
    "IN and OUT set a loop; a long press on IN makes a loop of 4 beats; with SHIFT they halve or double it.",
    "Jog: touch the top to scratch, turn the edge to nudge; with SHIFT search through the track.",
    "HOT CUE and ROLL choose what the four pads do; a long press gives FX and SAMPLER.",
    "Tempo fader: the green lamp marks the middle.",
    "Red arrows (BEATMATCH GUIDE): which way to move the tempo fader and to turn the jog.",
    "Browser: turn to scroll, push to open. LOAD puts the track on a deck. ASSISTANT shows suggested tracks; with the browser it sets their energy level, shown by the ring.",
    "GAIN, HIGH, LOW, FILTER, headphone key and volume fader for each channel; MASTER and HEADPHONES levels; crossfader between the decks.",
    "All lights run a short show when the USB cable is plugged in.",
]
if os.path.exists(f"{P.raw}/work/flat-check.json"):  # made by camera.py flat, after a first run of this file
    P.flat_file(
        "FLAT",
        "work/flat-check.json",
        note="This quick comparison knows no heights: tops of tall caps and knobs look shifted outward. Their places were read with solved cameras at the height of the piece.",
    )
for k, f, name in (
    ("FLAT", "F", "Straight top"),
    ("LEFT", "A", "Front and left end"),
    ("RIGHT", "C", "Front and right end"),
    ("FRONT", "front", "Straight front"),
    ("REAR", "rear", "Straight rear"),
    ("U_TOP", "K0", "Used unit from the front"),
    ("U_REAR", "K1", "Used unit from behind"),
    ("U_LEFT", "K2", "Used unit, left end"),
    ("M_TOP", "M5", "Second used unit from above"),
    ("B_TOP", "T", "Tested unit from above"),
    ("B_FRONT", "B6", "Tested unit from high in front"),
    ("B_DECK", "B9", "Tested unit, deck close up"),
):
    P.camera_file(k, f"work/cam-{f}.json", name=name)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
