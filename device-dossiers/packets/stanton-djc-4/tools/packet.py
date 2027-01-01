"""Stanton DJC.4 packet. Run:  python packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

RAW = os.environ.get("RAW", "/home/user/raw/stanton-djc-4")
P = Packet("stanton-djc-4", raw=RAW, kit=KIT)
S = P.source
S("MAN", "manual/djc-4_user-manual_1361464005.webp", page=5, title="User manual p.5: specifications")
S("MAN6", "manual/djc-4_user-manual_1361464006.webp", page=6, title="User manual p.6: line drawing with numbers")
S("MAN7", "manual/djc-4_user-manual_1361464007.webp", page=7, title="User manual p.7: what the controls do")
S("TOP", "pcdn_djc4_top.jpg", title="Maker picture, straight-on top view, 2000 px class", tag="photo", tol=0.25)
S("HERO", "djworx_djc4_4.jpg", title="Review photo, whole unit from the front left, 2048 px")
S("FRONT", "djworx_djc4_8.jpg", title="Review photo, front wall straight on, 2048 px")
S("REAR", "djworx_djc4_8_1.jpg", title="Review photo, rear wall straight on, 2048 px")
S("REARC", "djworx_djc4_15.jpg", title="Review photo, rear sockets at an angle")
S("REARD", "djworx_djc4_14.jpg", title="Review photo, rear sockets at an angle, other end")
S("FRONTC", "djworx_djc4_12.jpg", title="Review photo, front wall close up")
S("FRONTD", "djworx_djc4_13.jpg", title="Review photo, front wall close up, headphones end")
S("KEYS", "djworx_djc4_25.jpg", title="Review photo, loop, hot cue and sampler keys close up")
S("KNOBS", "djworx_djc4_23.jpg", title="Review photo, rear left knobs and keys close up")
S("XF", "djworx_djc4_27.jpg", title="Review photo, crossfader plate close up")
S("SMART", "djworx_djc4_29.jpg", title="Review photo, SMART FADE key close up")
S("EQ", "djworx_djc4_31.jpg", title="Review photo, LOW knob, LOAD and CUE keys close up")
S("JOGA", "djworx_djc4_18.jpg", title="Review photo, jog wheel close up")
S("JOGB", "djworx_djc4_21.jpg", title="Review photo, jog wheel edge")
S("B26", "bonedo_IMG_3626.jpg", title="Review photo, whole unit from the front, 1280 px")
S("B30", "bonedo_IMG_3630.jpg", title="Review photo, underside with the right end and the front wall, 1280 px")
S("B33", "bonedo_IMG_3633.jpg", title="Review photo, whole unit from the front right, 1280 px")
S("B48", "bonedo_IMG_3648.jpg", title="Review photo, whole unit from above, 1280 px")
S("B52", "bonedo_IMG_3652.jpg", title="Review photo, mixer knobs close up")
S("B56", "bonedo_IMG_3656.jpg", title="Review photo, right end")
S("USED", "audiofanzine_stanton-magnetics-djc-4-1139232.jpg", title="Used unit from above, 2500 px")
S("DT", "digitaldjtips_Stanton-DJC4-copy.jpg", title="Maker picture, from the front right, 1200 px")
S("MR", "futurecdn_ffd1c7d78e541d3d59f90e6116dd4b71.jpg", title="Magazine photo, whole unit from the front right")
S(
    "SHOP",
    url="https://www.long-mcquade.com/59816/Guitars/Parts/Stanton/USB-Audio-Interface-with-Midi-Controller-and-Virtual-DJ-LE.htm",
    title="Shop page: user-replaceable 45 mm crossfader",
    kind="page",
)
T = P.drawing("work/top3.json", "TOP")
WORDS = json.load(open(f"{RAW}/work/words.json"))

# ---- body ----------------------------------------------------------------------------------------------------------------
W = pub(410, "MAN", "width; read as the outermost ledge at both ends")
D = photo(276.1, "HERO+B26+B33", "front print plane solved in five pictures, 276.08 +-0.03, rear face from the top picture", 0.5)
H = photo(46.8, "FRONT+B30", "body 43.9 high on the straight front photo, scaled by the 410 mm width, plus the foot", 0.6)
FOOT = photo(2.9, "FRONT+REAR+B30", "2.6 to 3.1 in three pictures", 0.5)
w, d, h = 410.0, 276.1, 46.8
ph = lambda v, src, how=None, tol=0.3: photo(v, src, how, tol)
X0 = lambda v: 205 + (v - 205) * 0.99463  # first ruler readings on the top picture -> final mm
Y0 = lambda v: v * 0.99459
P.identity = dict(
    brand="Stanton",
    model="DJC.4",
    maker="Stanton Magnetics",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2012, "HERO", "reviews of June to September 2012"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller with four-deck switching"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=ph(4.0, "B30+HERO", "upright edges seen from below and from the front", 1.5),
    published=dict(
        width_mm=pub(410, "MAN"),
        depth_mm=pub(297, "MAN", "with the front knobs and the ground screw"),
        height_mm=pub(65, "MAN", "desk to knob top"),
        weight_kg=pub(2.9, "MAN"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=ph(65.0, "HERO", "top face plus the tallest knob, 18.2", 0.7),
        overall_depth_mm=ph(295.4, "REARC+FRONTC", "body 276.1, front knob 10.3, ground screw 9.0", 1.5),
    ),
    feet=dict(
        count=4,
        dia_mm=20.2,
        centres_mm=[[35.8, 24.8], [374.2, 24.8], [35.8, 250.2], [374.2, 250.2]],
        note="round; the two at the right end are measured from below, the two at the left end are seen on the front and rear photos",
    ),
    engine=dict(
        body_color="#222226",
        face_color="#2c2b31",
        top_color="#2a2b2d",
        legend_color="#e6e6e6",
        legend_dim_color="#8d8d8f",
        top_roughness=0.5,
        top_metalness=0.15,
    ),
    modules=[],
    seams=[],
)
P.materials = [
    dict(
        part="top cover and its folded ends",
        material="sheet metal",
        finish="fine matt black paint, white and grey print",
        color="#2a2b2d",
        src="HERO",
    ),
    dict(part="case halves", material="ABS (est)", finish="fine matt texture", color="#222226", src="B56"),
    dict(
        part="jog plate", material="spun metal", finish="circular hairlines, bright fan highlights", color="#6f6c68", src="JOGA"
    ),
]
P.specs = dict(
    power="DC 6 V 2.0 A in the manual, 6V/1.5A printed at the socket; USB",
    weight_kg=pub(2.9, "MAN"),
    jog="touch top, sensitivity knob for each deck on the front",
    software="Virtual DJ LE",
    crossfader="user-replaceable, 45 mm travel (shop page)",
)
P.io = [
    dict(panel="rear", what="DC input", count=1),
    dict(panel="rear", what="POWER push switch", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MASTER OUT balanced, 6.35 mm TRS", count=2),
    dict(panel="rear", what="MASTER OUT, RCA", count=2),
    dict(panel="rear", what="INPUT 1 and INPUT 2, RCA pairs with PHONO/LINE switch", count=4),
    dict(panel="rear", what="AUX INPUT, 3.5 mm", count=1),
    dict(panel="rear", what="ground screw", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="front", what="MIC in, 6.35 mm", count=1),
    dict(panel="front", what="headphones 6.35 mm and 3.5 mm", count=2),
]
P.check("overall height: top face 46.8 + tallest knob 18.2", 65.0, 65, "MAN", 1.2)
P.check("overall depth: body, front knob and ground screw", 295.4, 297, "MAN", 1.0)
P.check("body depth on the review photo against the maker top picture", 275.9 * 1.0038, 276.1, "HERO", 0.5)


# ---- helpers for shapes --------------------------------------------------------------------------------------------------
def rrect(x0, y0, x1, y1, r, n=5):
    out = []
    for cx, cy, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        out += [
            [round(cx + r * math.cos(math.radians(a + 90 * i / n)), 3), round(cy + r * math.sin(math.radians(a + 90 * i / n)), 3)]
            for i in range(n + 1)
        ]
    return out


def arc(cx, cy, r, a0, a1, n=6):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def circle(x, y, dia, n=24):
    return arc(x, y, dia / 2, 0, 360 - 360 / n, n - 1)


plus = lambda s=1.0, z=0.0, deep=0.7: [
    dict(box=[2.9 * s, 0.85 * s, 2], at=[0, 0, z - deep], cut=True),
    dict(box=[0.85 * s, 2.9 * s, 2], at=[0, 0, z - deep], cut=True),
]


def flutes(n, ra, ha, rb, hb, dia, deep, first=0.0):  # round grooves along a leaning side
    out = []
    for i in range(n):
        a = math.radians(first + 360 * i / n)
        s, c = math.sin(a), -math.cos(a)
        k = dia / 2 - deep
        A, B = [(ra + k) * s, (ra + k) * c, ha], [(rb + k) * s, (rb + k) * c, hb + 1.5]
        L = math.dist(A, B)
        out.append(dict(cyl=[dia, L], at=[round(v, 3) for v in A], axis=[round((q - p) / L, 5) for p, q in zip(A, B)], cut=True))
    return out


# ---- case ----------------------------------------------------------------------------------------------------------------
UP = 38.3  # lowest point of the upper half, below the top face
zu = lambda t: UP - t  # heights inside the upper half
tongue = [
    [-196.9, zu(23.4)],
    [-196.3, zu(26.5)],
    [-194.8, zu(30.0)],
    [-192.6, zu(33.6)],
    [-190, zu(36.4)],
    [-187.8, zu(38.0)],
    [188, zu(38.0)],
    [190.2, zu(36.4)],
    [192.8, zu(33.6)],
    [195, zu(30.0)],
    [196.4, zu(26.5)],
    [196.6, zu(23.4)],
]
R37 = 3.7
upper = (
    [[-205, zu(23.5)], [205, zu(23.5)], [205, zu(17.8)], [203.9, zu(17.4)]]
    + [[x, z] for x, z in arc(203.9 - R37, zu(R37), R37, 0, 90)]
    + [[x, z] for x, z in arc(-203.9 + R37, zu(R37), R37, 90, 180)]
    + [[-203.9, zu(17.4)], [-205, zu(17.8)]]
)
wall = lambda x, t, dia, side: dict(cyl=[dia, 4.0], at=[x - 205, side * (d / 2 + 0.5), zu(t)], axis=[0, -side, 0], cut=True)
slit = lambda x, t, a, b, side, r=0.3: dict(
    pts=[[u + x - 205, v + zu(t)] for u, v in rrect(-a / 2, -b / 2, a / 2, b / 2, r)], d=8, at=[0, side * d / 2, 0], cut=True
)
u = lambda v: 410 - v  # rear photo counts from the viewer's left
CUTS = [
    wall(25, 26, 11, 1),
    wall(384.6, 26.5, 11, 1),
    wall(366.7, 26.5, 7.6, 1),
    wall(152.3, 26.2, 7.6, 1),
    wall(257.3, 26.3, 7.6, 1),
    wall(279.4, 26.3, 7.6, 1),
    slit(123.35, 28, 8.7, 6, 1, 2.9),
]
CUTS += [
    slit(u(45.75), 27.4, 9.7, 11.8, -1),
    wall(u(60), 26.2, 11.6, -1),
    slit(u(76.6), 27.25, 12, 10.9, -1),
    wall(u(100), 26, 11, -1),
    wall(u(118), 26, 11, -1),
    wall(u(350.2), 26.1, 7.7, -1),
    wall(u(366.4), 26, 7.6, -1),
    slit(u(390.8), 22.7, 3.0, 7.2, -1),
]
CUTS += [wall(u(q), 26, 10, -1) for q in (140.5, 155, 214.7, 229.9, 290.9, 304.9)] + [
    slit(u(q), 27.7, 5.9, 4.6, -1) for q in (244.8, 275.1, 327.6)
]
panel = lambda x0, x1, t0, t1, side: dict(
    pts=rrect(x0 - 205, zu(t1), x1 - 205, zu(t0), 4.5), d=0.7, at=[0, side * d / 2, 0], cut=True
)
corner = dict(
    within=[
        dict(box=[w, d, 60], r=4.0, at=[0, 0, -5]),
        dict(
            side=[[-d / 2, -20], [d / 2, -20], [d / 2, zu(2.6)]]
            + arc(d / 2 - 2.6, zu(2.6), 2.6, 0, 90)[1:]
            + arc(-d / 2 + 2.6, zu(2.6), 2.6, 90, 180),
            w=430,
        ),
    ]
)
P.part(
    "upper_case",
    "Upper case half: front and rear wall, the ledge at both ends, and a rim round the metal top",
    "chassis",
    dict(w=W, d=D, h=ph(UP, "FRONT", "top edge to the lowest point of the step on the front wall", 0.4)),
    dims=dict(
        upper_width=ph(407.8, "FRONT", "above the ledge", 0.4),
        ledge_out=ph(1.1, "FRONT+B56", "the ledge stands out at both ends", 0.3),
        ledge_t0=ph(17.8, "FRONT", "below the top face", 0.4),
        ledge_t1=ph(23.5, "FRONT", "below the top face", 0.4),
        top_edge_r=ph(3.7, "FRONT", "rounded top edge of the ends", 0.5),
        front_and_rear_top_edge_r=ph(2.6, "REARC", "soft highlight along the plastic rim", 1.0),
        top_rim_depth=ph(4.4, "TOP", "plastic strip in front of and behind the metal sheet", 0.3),
        step_down_t=ph(38.0, "FRONT", "step line on the front wall below the top face", 0.4),
        step_x0=ph(8.0, "FRONT", "where the step leaves the seam, from the end", 0.6),
        step_flat_x0=ph(17.0, "FRONT", "where the step becomes level", 0.8),
        sunk_panel_x0=ph(14.6, "FRONT", None, 0.4),
        sunk_panel_x1=ph(395.6, "FRONT", None, 0.4),
        sunk_panel_t0=ph(9.6, "FRONT", "below the top face; 10.3 on the rear", 0.4),
        sunk_panel_t1=ph(35.0, "FRONT", "below the top face", 0.4),
        sunk_panel_corner_r=ph(4.5, "FRONT", None, 0.6),
        sunk_panel_depth=est(0.35, "a thin line of light round the field, no picture shows the depth", 0.2),
        wall=est(2.5, "usual wall of a moulded case", 0.7),
    ),
    profile=dict(
        what="front outline pulled along the depth, hollow, with the step on both long walls, sunk fields and every wall opening; heights from the lowest point of the step",
        c="photo",
        src="FRONT",
        tol=0.4,
        solids=[
            dict(pts=upper, d=d, **corner),
            dict(box=[401.8, 271.1, 60], at=[0, 0, -20 - 4.4], cut=True),
            dict(box=[399, 262, 20], at=[0, 0, zu(8)], cut=True),
            dict(box=[405.6, 267.5, 8], at=[0, 0, zu(1.0)], cut=True),
            dict(box=[2, 260, 30], at=[203.9, 0, zu(18.5)], cut=True),
            dict(box=[2, 260, 30], at=[-203.9, 0, zu(18.5)], cut=True),
            dict(pts=tongue, d=2.5, at=[0, d / 2 - 1.25, 0]),
            dict(pts=tongue, d=2.5, at=[0, -d / 2 + 1.25, 0]),
            panel(14.6, 395.6, 9.6, 35, 1),
            panel(15, 395, 10.3, 35, -1),
        ]
        + CUTS,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#2c2b31",
    finish="fine matt texture",
    detail=[
        "The case splits at mid height. At the ends the split is a dark line 23.5 to 24.4 mm below the top; on the front and rear the upper half dips down in a soft curve to 38 mm, so all sockets sit in the upper half.",
        "Front and rear carry a thin sunk field with rounded corners; all lettering stands in it.",
    ],
    refs=[
        ("FRONT", "front outline, step and sunk field"),
        ("REAR", "rear wall"),
        ("B56", "right end with ledge and split"),
        ("B30", "front wall and right end from below"),
        ("MAN6", "line drawing of the unit"),
    ],
    build=[
        "Pull the front outline along the depth, hollow it, round the upright edges.",
        "Add the two walls that dip down on the front and rear.",
        "Sink the two fields and cut the openings of the sockets.",
        "Leave the rim that takes the metal top.",
    ],
    unknown=["wall thickness", "inside ribs"],
)

zl = lambda t: 43.9 - t
lower = (
    [[-203.1, zl(24.4)], [-202.6, zl(38.5)]]
    + arc(-198.0, zl(39.4), 4.5, 180, 270)
    + arc(198.0, zl(39.4), 4.5, 270, 360)
    + [[202.6, zl(38.5)], [203.1, zl(24.4)]]
)
wide = [[x + (-0.35 if x < 0 else 0.35), z + zl(0) - zu(0) - (0.35 if z < zu(37) else 0)] for x, z in tongue]
wide[0][1] = wide[-1][1] = zl(20)
GR = [[-20, -61.0], [33.5, 63.0]]  # hand grip in plan: from the end to 33.5, y 77 to 201 (about y 138)
grip = lambda q: dict(
    inset=[[0, -3], [0, 0.2], [1.5, 3], [6.5, 11], [8.5, 13.2], [10.5, 13.7]],
    w=53.5,
    d=124,
    r=14,
    at=[q * (205 - 6.75), 139 - d / 2, 0],
)
lining = lambda q: dict(box=[29.2, 129, 16.2], r=3, at=[q * (198.1 - 14.6), 139 - d / 2, 0.02])
GWELL = [[q * 192.7, 148 - d / 2] for q in (1, -1)]  # screw well in the roof of each grip
SL = dict(rear=[(71.8 + 10 * i, 34.0) for i in range(6)], front=[(71.3 + 10 * i, 249.0) for i in range(6)])
side_slots = [(44.5, 93.8 + 10 * i) for i in range(10)]
both_sides = lambda L: [(x, y) for x, y in L] + [(410 - x, y) for x, y in L]
WELLS = [(12.2, 26.5), (12.2, 240.2), (148.6, 147.0), (397.8, 26.5), (397.8, 240.2), (261.4, 147.0), (266.0, 30.3), (150.5, 31.0)]
pit = lambda x, y, ww, dd: dict(box=[ww, dd, 6], at=[x - 205, y - d / 2, -2], cut=True)
RAMPS = [([57, 136.6], [22, 41.5]), ([273.4, 353], [22, 41.5]), ([57, 136.6], [236, 257.5]), ([273.4, 353], [236, 257.5])]
wedge = lambda x, y, rear: dict(
    side=[
        [-(y[1] - y[0]) / 2, 2.4 if rear == 0 else 2.4],
        [-(y[1] - y[0]) / 2, 4.4],
        [(y[1] - y[0]) / 2, 4.4],
        [(y[1] - y[0]) / 2, 0],
    ],
    w=x[1] - x[0],
    at=[(x[0] + x[1]) / 2 - 205, (y[0] + y[1]) / 2 - d / 2, 0],
)
MID = dict(
    pts=[[-(222 - 186) / 2, 2.5], [-(222 - 186) / 2, 4.4], [(222 - 186) / 2, 4.4], [(222 - 186) / 2, 0]],
    d=190,
    at=[206 - 205, 138 - d / 2, 0],
)

hole = lambda x, y, ww, dd, r=0.3: rrect(x - ww / 2 - 205, y - dd / 2 - d / 2, x + ww / 2 - 205, y + dd / 2 - d / 2, r, 4)
HOLES = (
    [circle(x - 205, y - d / 2, 8.8) for x, y in WELLS]
    + [hole((a[0] + a[1]) / 2, (b[0] + b[1]) / 2, a[1] - a[0], b[1] - b[0]) for a, b in RAMPS]
    + [hole(206, 138, 36, 190)]
)
HOLES += [hole(x, y, 12.5, 2.6, 1.2) for x, y in both_sides(side_slots)]
OUT = rrect(-198.2, -134.1, 198.2, 134.1, 3)
gx = 205 - 33.5
gy0, gy1 = 77 - d / 2, 201 - d / 2


def notch(L):  # the plate runs round the two hand grips
    q = 198.2
    r = 14
    right = (
        [[q, -134.1]] + [[q, gy0]] + arc(gx + r, gy0 + r, r, 270, 180) + arc(gx + r, gy1 - r, r, 180, 90) + [[q, gy1], [q, 134.1]]
    )
    return right + [[-x, y] for x, y in reversed(right)]


P.part(
    "lower_case",
    "Lower case half: tub with two hand grips, vents and screw wells",
    "chassis",
    dict(
        w=ph(406.2, "FRONT", "just under the split; 405.2 near the bottom", 0.5),
        d=D,
        h=ph(43.9 - 24.4, "FRONT", "split line to the underside", 0.5),
    ),
    dims=dict(
        bottom_edge_r=ph(4.5, "FRONT", "lower edge of the ends", 0.6),
        grip_y0=ph(77, "B30", "underside laid flat", 1.2),
        grip_y1=ph(201, "B30", "underside laid flat", 1.2),
        grip_reach=ph(33.5, "B30", "from the end of the unit", 1.0),
        grip_wall_run=ph(8.5, "B30", "the inner walls lean: foot of the wall at the roof 25 mm from the end, y 86 to 189", 1.5),
        grip_screw_well_y=ph(148, "B30", "round hole in the roof of the grip, 12.3 from the end", 2),
        front_and_rear_edge_r=ph(4, "B30", "rounded lower edge", 1.5),
        grip_corner_r=ph(14, "B30", None, 2.0),
        grip_roof_t=ph(30.2, "B30", "roof of the grip below the top face; its mouth on the end wall runs y 80 to 203", 1.2),
        slot_w=ph(2.6, "B30", None, 0.4),
        slot_len=ph(12.5, "B30", None, 0.5),
        slot_pitch=ph(10.0, "B30", None, 0.2),
        slots_front_and_rear=est(6, "five or six can be counted in each row, the last ones lie in the dark", 1),
        slots_side=ph(10, "B30", "counted", 0),
        ramp_depth=ph(2.4, "B30", "deep edge of the vent fields", 0.6),
        well_dia=ph(7.8, "B30", "8.8 at the bevel", 0.4),
        well_depth=est(10, "black in the photo", 4),
        wall=est(2.5, "usual wall of a moulded case", 0.7),
    ),
    profile=dict(
        what="tub: front outline pulled along the depth, open above; bottom plate with sloped vent fields; heights from the underside",
        c="photo",
        src="B30",
        tol=1.0,
        solids=[
            dict(
                pts=lower,
                d=d,
                within=[
                    dict(box=[w, d, 60], r=4.0, at=[0, 0, -5]),
                    dict(
                        side=[[-d / 2, 70], [-d / 2, 4]]
                        + arc(-d / 2 + 4, 4, 4, 180, 270)[1:]
                        + arc(d / 2 - 4, 4, 4, 270, 360)
                        + [[d / 2, 70]],
                        w=430,
                    ),
                ],
            ),
            dict(box=[396.2, 268.0, 60], at=[0, 0, -10], cut=True),
        ]
        + [wedge(a, b, i // 2) for i, (a, b) in enumerate(RAMPS)]
        + [
            dict(box=[2.6, 12.5, 9], r=1.2, at=[x - 205, y - d / 2, -2], cut=True)
            for x, y in both_sides(SL["rear"]) + both_sides(SL["front"])
        ]
        + [
            MID,
            lining(1),
            lining(-1),
            dict(grip(1), cut=True),
            dict(grip(-1), cut=True),
            *[dict(cyl=[7.8, 9], at=[x, y, 9], cut=True) for x, y in GWELL],
            dict(pts=wide, d=5.8, at=[0, d / 2, 0], cut=True),
            dict(pts=wide, d=5.8, at=[0, -d / 2, 0], cut=True),
            dict(xy=notch(OUT), holes=HOLES, h=2.5),
        ]
        + [
            dict(
                rz=[[3.9, 1.0], [4.4, 0.0], [4.9, 0.0], [4.9, 11], [0, 11], [0, 10], [3.9, 10], [3.9, 1.0]],
                at=[x - 205, y - d / 2, 0],
            )
            for x, y in WELLS
        ]
        + [
            dict(rz=[[3.9, 15.5], [4.9, 15.5], [4.9, 24], [0, 24], [0, 23], [3.9, 23], [3.9, 15.5]], at=[x, y, 0])
            for x, y in GWELL
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1d1d20",
    finish="fine matt texture",
    detail=[
        "A hand grip is cut into each end, open to the side and to the bottom; its walls lean and run into the roof in a soft curve.",
        "Vents: a sloped field with a row of short slots near the rear edge and near the front edge on each side, ten slots along each hand grip, and one long sloped groove along the middle.",
        "White rating plate without readable text on the photo.",
    ],
    refs=[
        ("B30", "underside, right part, with grip, vents, wells and feet"),
        ("B56", "right end with the mouth of the grip"),
        ("FRONT", "lower outline and split line"),
        ("REAR", "lower outline from behind"),
    ],
    build=[
        "Pull the outline along the depth, round the upright edges and hollow it.",
        "Cut the two grips and line them.",
        "Slope the vent fields and cut the slots.",
        "Eight screw wells.",
    ],
    unknown=["the left half of the underside: no picture shows it, it is built as the mirror image of the right half", "inside"],
)
P.part(
    "foot",
    "Rubber foot, round",
    "foot",
    dict(dia=ph(20.2, "B30", "two feet, laid flat through the solved camera", 0.4), h=FOOT),
    dims=dict(top_bevel=est(0.5, "edge of the sole", 0.3)),
    look=dict(type="foot"),
    profile=dict(kind="revolve", rz=[[0, 0], [9.6, 0], [10.1, 0.5], [10.1, 2.9], [0, 2.9]], c="photo", src="B30", tol=0.4),
    material="rubber",
    colour="#0d0d0d",
    finish="matt",
    refs=[("B30", "two feet from below"), ("FRONT", "two feet from the front"), ("REAR", "two feet from behind")],
    build=["Low cylinder with a small bevel round the sole."],
    unknown=["whether the sole has a hollow"],
)
P.part(
    "rating_label",
    "Rating plate (sticker)",
    "label",
    dict(
        w=ph(79, "B30", "from u 102 to at least 179, the far edge lies in the dark", 5),
        d=ph(41, "B30", "y 188 to 229", 1),
        h=est(0.15, "paper sticker", 0.1),
    ),
    look=dict(type="label"),
    material="paper",
    colour="#d9d9d9",
    finish="matt white",
    refs=[("B30", "white sticker near the front edge"), ("B56", "same end")],
    build=["White rectangle; leave the text blank."],
    unknown=["its text"],
)
P.part(
    "top_cover",
    "Top cover, sheet metal",
    "plate",
    dict(
        w=ph(407.8, "FRONT+TOP", "flat part and both bends", 0.4),
        d=ph(267.5, "TOP", "between the plastic rims, y 4.4 to 271.9", 0.4),
        h=est(1.0, "sheet metal, usual thickness", 0.3),
    ),
    dims=dict(
        seam_rear_y=ph(4.4, "TOP", None, 0.2),
        seam_front_y=ph(271.9, "TOP", None, 0.2),
        bend_r=ph(3.7, "FRONT", "outer radius at both ends", 0.5),
    ),
    look=dict(type="plate"),
    material="sheet metal",
    colour="#2a2b2d",
    finish="fine matt black paint; print in white and grey",
    detail=[
        "One sheet folded down over both ends; the folded parts are the piece end_fold.",
        "Only the field from 4.4 to 271.9 mm is metal; the strips in front and behind belong to the plastic case.",
    ],
    refs=[
        ("TOP", "outline and every opening"),
        ("HERO", "sheet folded over the left end"),
        ("B56", "fold at the right end"),
        ("USED", "the same top on a used unit"),
    ],
    build=[
        "Flat sheet; cut one opening for every control from assembly.json.",
        "Bend both ends down with a 3.7 mm outer radius.",
    ],
    unknown=["true thickness"],
)
fold = (
    [[x, z] for x, z in arc(0, 18.5 - 3.7, 3.7, 90, 0, 8)]
    + [[3.7, 0], [2.7, 0]]
    + [[x, z] for x, z in arc(0, 18.5 - 3.7, 2.7, 0, 90, 8)]
)
P.part(
    "end_fold",
    "Top cover, folded end",
    "panel",
    dict(
        w=ph(3.7, "FRONT", "bend radius", 0.5),
        d=ph(260, "B56+HERO", "y 8 to 268", 1.5),
        h=ph(18.5, "B56", "from the top face down to the ledge", 0.6),
    ),
    profile=dict(
        what="bend and upright part, heights from its lower edge, x outward from the start of the bend",
        c="photo",
        src="B56",
        tol=0.6,
        solids=[
            dict(
                pts=fold,
                d=260,
                within=dict(
                    side=[[-126, 0], [-128.8, 1.2], [-130, 4], [-130, 19], [130, 19], [130, 4], [128.8, 1.2], [126, 0]], w=20
                ),
            )
        ],
    ),
    look=dict(type="panel"),
    dims=dict(lower_corner_r=ph(4, "B56", None, 1)),
    material="sheet metal",
    colour="#2a2b2d",
    finish="fine matt black paint",
    refs=[("B56", "right end"), ("HERO", "left end from the front"), ("KNOBS", "left rear corner")],
    build=["Part of the top sheet: bend down, round the two lower corners."],
    unknown=["how it is fixed below"],
)
P.part(
    "xf_plate",
    "Crossfader cover plate",
    "plate",
    dict(w=T["xf_plate"].w, d=T["xf_plate"].h, h=est(1.0, "same sheet as the top", 0.3)),
    dims=dict(
        opening_w=ph(97.6, "TOP+XF", None, 0.3),
        opening_d=ph(25.8, "TOP+XF", None, 0.3),
        opening_corner_r=ph(
            0.8,
            "XF",
            "kept small so that the opening clears the plate all round; on the photo both corners look 1.6 to 1.9 round",
            1.1,
        ),
        corner_r=ph(1.6, "XF", None, 0.5),
    ),
    look=dict(type="plate"),
    material="sheet metal",
    colour="#2a2b2d",
    finish="as the top cover",
    refs=[("XF", "plate with two screws"), ("TOP", "outline"), ("SHOP", "the crossfader can be changed by the user")],
    build=["Loose plate let into the top, flush; two screws; slot for the crossfader."],
    unknown=["thickness"],
)
P.part(
    "panel_screw",
    "Countersunk screw in the top",
    "screw",
    dict(dia=T["L_s1"].dia, h=est(1.0, "head sits flush", 0.4)),
    dims=dict(opening_dia=ph(5.8, "EQ", "dark ring round the head", 0.3)),
    profile=dict(
        what="flat head with a cross recess",
        c="photo",
        src="EQ",
        tol=0.3,
        solids=[dict(cyl=[5.36, 1.0], bevel=0.15)] + plus(1, 1.0),
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#18181a",
    finish="black; worn heads show bright metal",
    refs=[
        ("EQ", "screw beside the LOW knob"),
        ("XF", "two screws of the crossfader plate and two of the top"),
        ("TOP", "places"),
    ],
    build=["Flat disc with a cross recess, flush with the sheet."],
    unknown=["thread"],
)
P.part(
    "wall_screw",
    "Pan head screw in the front and rear wall",
    "screw",
    dict(dia=ph(6.2, "FRONT+REAR", "heads of 6.0 to 6.4", 0.3), protrude=ph(1.8, "REARC", "low round head", 0.5)),
    profile=dict(
        what="low round head with a cross recess",
        c="photo",
        src="FRONT",
        tol=0.4,
        solids=[dict(rz=[[0, -0.4], [3.1, -0.4], [3.1, 0.5], [2.7, 1.2], [1.7, 1.7], [0, 1.8]])] + plus(1.05, 1.8, 1.0),
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#101012",
    finish="black",
    refs=[("FRONT", "three on the front"), ("REAR", "four on the rear"), ("FRONTC", "close up")],
    build=["Low round head with a cross recess."],
    unknown=["thread"],
)
P.part(
    "usb_screw",
    "Small screw beside the USB socket",
    "screw",
    dict(dia=ph(4.0, "REAR", None, 0.3), protrude=ph(1.2, "REARC", "low round head", 0.5)),
    profile=dict(
        what="low round head with a cross recess",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[dict(rz=[[0, -0.4], [2, -0.4], [2, 0.4], [1.6, 0.9], [0, 1.2]])] + plus(0.7, 1.2, 0.7),
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#101012",
    finish="black",
    refs=[("REAR", "beside the USB socket"), ("REARC", "the same screw at an angle")],
    build=["Low round head with a cross recess."],
    unknown=["thread"],
)


# ---- knobs ---------------------------------------------------------------------------------------------------------------
def knob(id, name, src, dia, base, top, tall, n, groove, pointer, dish, kind="knob", refs=(), **kw):
    r0, r1 = dia / 2, top / 2
    body = [[0, base - 0.6], [r0 - 0.3, base - 0.6], [r0, base], [r0 - (r0 - r1) * 0.93, tall - 0.9], [r1 - 0.55, tall]] + (
        [[r1 - 1.3, tall], [r1 - 2.6, tall - dish * 0.7], [0, tall - dish]] if dish else [[0, tall + 0.05]]
    )
    sol = (
        [dict(rz=body)]
        + flutes(n, r0 - (r0 - r1) * 0.1, base + 1.4, r1, tall, groove, 0.5, kw.pop("first", 0.0))
        + [dict(cyl=[6, base + 1.0], at=[0, 0, -2.0])]
    )
    if pointer:  # one bar over the top and down the whole side
        A, B = [0, -(r0 - 0.05), base + 0.1], [0, -(r1 + 0.05), tall - 0.2]
        L = math.dist(A, B)
        sol += [
            dict(box=[1.3, r1 + 0.3, 0.75], at=[0, -(r1 + 0.3) / 2, tall - 0.4], colour=pointer),
            dict(box=[1.3, 0.7, L], at=A, axis=[round((q_ - p_) / L, 5) for p_, q_ in zip(A, B)], colour=pointer),
        ]
    P.part(
        id,
        name,
        kind,
        dict(
            dia=ph(dia, src, "lower edge of the knob", 0.3),
            top_dia=ph(top, src, None, 0.3),
            h=ph(tall, "HERO+" + src, "circles of the lower and upper edge fitted in the solved pictures", 0.4),
        ),
        dims=dict(
            underside_above_panel=ph(base - 0.6, src, None, 0.5),
            groove_count=ph(n, "EQ+B52+KNOBS", "spacing read on the unrolled side of the knob", 1 if n < 15 else 2),
            groove_w=ph(groove, "EQ", None, 0.4),
            groove_depth=est(0.5, "soft shadow in the grooves", 0.2),
            groove_starts_above_panel=ph(base + 1.4, "EQ+B52", "round lower ends of the grooves", 0.4),
            **(
                dict(dish_depth=est(dish, "the top is hollowed; the depth is read by eye", 0.4))
                if dish
                else dict(pointer_w=ph(1.3, "TOP", None, 0.2))
            ),
        ),
        profile=dict(what="turned body with round grooves, heights from the panel", c="photo", src=src, tol=0.4, solids=sol),
        look=dict(
            type="encoder" if kind == "encoder" else "knob",
            style="smooth no_pointer" if dish else "knob_pointer fluted",
            cap_color="#1a1a1c",
            body_color="#151517",
            ribs=n,
        ),
        material="plastic with a soft matt skin (est)",
        colour="#161618",
        finish="satin black",
        refs=list(refs),
        build=[
            "Turn the body.",
            f"Cut {n} round grooves that end above a smooth foot.",
            "Hollow the top." if dish else "Add the raised pointer: from the middle over the edge and down the side to the foot.",
        ],
        unknown=["shaft"],
        **kw,
    )


turn = lambda a=300: dict(kind="rotate", axis="z", range_deg=est(a, "usual travel; end marks at the lower left and right", 10))
knob(
    "knob_big",
    "Large knob with a hollow top (BEAT MULTIPLIER, FX SELECT, BROWSER)",
    "HERO",
    16.4,
    2.9,
    13.9,
    18.2,
    15,
    2.1,
    None,
    0.9,
    kind="encoder",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[
        ("KNOBS", "two of them close up"),
        ("HERO", "two of them on the solved picture"),
        ("TOP", "from above"),
        ("MAN7", "what they do"),
    ],
)
knob(
    "knob_small",
    "Small knob with a white pointer (FX 1-3, MASTER, SAMPLER VOLUME)",
    "HERO",
    12.8,
    2.0,
    10.9,
    17.3,
    12,
    1.7,
    "#ececea",
    0,
    motion=turn(),
    refs=[
        ("KNOBS", "FX knobs close up"),
        ("HERO", "three in a row"),
        ("REARC", "pointer from the top down to the foot"),
        ("TOP", "from above"),
    ],
    first=15.0,
)
knob(
    "knob_eq",
    "Mixer knob with a grey pointer (GAIN, HIGH, MID, LOW)",
    "EQ",
    12.8,
    2.5,
    10.7,
    17.0,
    12,
    1.7,
    "#9a9a9c",
    0,
    motion=dict(
        kind="rotate and push",
        axis="z",
        range_deg=est(300, "usual travel", 10),
        push_mm=est(0.6, "HIGH, MID and LOW are pushed to kill the band", 0.4),
    ),
    refs=[
        ("EQ", "LOW knob close up"),
        ("B52", "mixer knobs close up"),
        ("REARC", "pointer down the side"),
        ("TOP", "from above"),
    ],
    first=15.0,
)


def ring(id, name, recess, outer, r0, z0, r1, z1, colour, lit, src, refs, seat=1.0):
    P.part(
        id,
        name,
        "ring",
        dict(dia=ph(r0 * 2, src, None, 0.3), h=ph(z1, src, "inner edge above the panel", 0.4)),
        dims=dict(
            opening_dia=ph(recess, "TOP", "dark gap round the ring", 0.25),
            recess_bevel_dia=ph(outer, "TOP", "light edge of the opening", 0.3),
            top_dia=ph(r1 * 2, src, None, 0.4),
            floor_below_panel=est(1.2, "black gap, depth not visible", 0.6),
        ),
        profile=dict(
            what="ring in a dished opening, heights from the panel",
            c="photo",
            src=src,
            tol=0.4,
            solids=[
                dict(rz=[[0, -1.4], [recess / 2 + 0.3, -1.4], [recess / 2 + 0.3, -1.1], [0, -1.1]], colour="#08080a"),
                dict(rz=[[r1 - 1.0, -1.1], [r0, -1.1], [r0, z0], [r1, z1], [r1 - 1.0, z1], [r1 - 1.0, -1.1]]),
            ],
        ),
        look=dict(type="ring"),
        material="translucent plastic (est)" if lit else "plastic",
        colour=colour,
        finish="satin",
        refs=refs,
        build=["Sloped ring that stands in a round opening with a black gap round it."],
        unknown=["whether the ring is lit" if lit else "fixing"],
    )


ring(
    "ring_big",
    "White ring under a large knob",
    22.23,
    23.6,
    9.6,
    0,
    8.6,
    2.0,
    "#e7e6e4",
    True,
    "HERO",
    [("KNOBS", "white ring in its dished opening"), ("TOP", "from above"), ("HERO", "at an angle")],
)
ring(
    "ring_small",
    "White ring under a small knob",
    19.21,
    20.5,
    8.1,
    0,
    7.0,
    1.6,
    "#e7e6e4",
    True,
    "HERO",
    [("KNOBS", "FX knobs"), ("TOP", "from above"), ("HERO", "at an angle")],
)
ring(
    "ring_browser",
    "White ring and wide black dish under the BROWSER knob",
    28.9,
    30.14,
    9.65,
    0,
    8.6,
    2.0,
    "#e7e6e4",
    True,
    "TOP",
    [("TOP", "from above"), ("B52", "BROWSER knob"), ("EQ", "edge of the dish")],
)
ring(
    "ring_eq",
    "Grey collar under a mixer knob",
    17.33,
    18.2,
    8.05,
    0.7,
    7.0,
    1.6,
    "#5f6269",
    False,
    "EQ",
    [("EQ", "grey collar of the LOW knob"), ("B52", "mixer knobs"), ("TOP", "from above")],
)
P.part(
    "knob_select",
    "SELECT / ACTION knob, flat, finely ribbed",
    "encoder",
    dict(dia=ph(17.4, "EQ", "foot", 0.5), top_dia=ph(14.6, "EQ", None, 0.5), h=ph(9.8, "EQ+B33", None, 0.5)),
    dims=dict(opening_dia=ph(17.8, "EQ", None, 0.5), rib_count=est(48, "fine ribs, not countable", 12)),
    profile=dict(
        what="turned body with a rounded top edge and a soft hollow; heights from the panel",
        c="photo",
        src="EQ",
        tol=0.5,
        solids=[dict(rz=[[0, -1], [8.6, -1], [8.7, 0.3], [7.9, 7.2], [7.3, 9.1], [6.3, 9.8], [5.0, 9.75], [0, 9.2]])]
        + [
            dict(box=[0.35, 0.9, 6.2], at=[8.25 * math.sin(math.radians(a)), -8.25 * math.cos(math.radians(a)), 0.6], turn=a)
            for a in range(0, 360, 10)
        ],
    ),
    look=dict(type="encoder", style="rubber no_pointer", cap_color="#161618", ribs=48),
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    material="rubber-like plastic (est)",
    colour="#151517",
    finish="matt",
    refs=[("EQ", "close up"), ("TOP", "from above"), ("B52", "beside the mixer knobs")],
    build=["Turn the body with a round top edge.", "Fine upright ribs on the side."],
    unknown=["number of ribs"],
)
P.part(
    "input_switch",
    "Input selector, metal toggle in a rounded slot",
    "switch",
    dict(w=ph(10.3, "TOP", "slot", 0.3), d=ph(6.5, "TOP", "slot", 0.3), h=ph(6.5, "B33+HERO", "tip of the lever", 1.5)),
    dims=dict(
        opening_w=ph(10.3, "TOP", None, 0.3),
        opening_d=ph(6.5, "TOP", None, 0.3),
        opening_corner_r=ph(3.2, "TOP", None, 0.2),
        lever_dia=ph(5.2, "TOP", "metal tip", 0.3),
        lever_off_centre=ph(2.5, "TOP", "lever at the end of its slot", 0.4),
    ),
    profile=dict(
        what="black floor and round metal lever, heights from the panel",
        c="photo",
        src="TOP",
        tol=1.0,
        solids=[
            dict(box=[10.9, 7.1, 0.4], r=3.4, at=[0, 0, -2.0], colour="#050506"),
            dict(rz=[[0, -1.8], [2.6, -1.8], [2.6, 6.1], [2.2, 6.5], [0, 6.5]], at=[-2.5, 0, 0], colour="#c6c7c9", metal=True),
        ],
    ),
    look=dict(type="switch", style="metal lever", cap_color="#c6c7c9"),
    material="nickel-plated metal",
    colour="#c6c7c9",
    finish="polished",
    motion=dict(kind="slide", axis="x", travel_mm=ph(5, "TOP", "slot length less the lever", 0.6)),
    refs=[("TOP", "both selectors from above"), ("B33", "at an angle"), ("MR", "at an angle")],
    build=["Straight round metal pin in a rounded slot."],
    unknown=["how the pin is held"],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
AMBER, RED, GREY, BLUE, GREEN = "#ffb52e", "#ff5a5a", "#8e918a", "#2f62ff", "#9dff6a"
OFF = "Unlit, the key is milky light grey (about #8e918a); the colour comes only from the light. The light is stronger in the sunk window."


def key(id, name, a, dd, ow, od, win, r, colour, light, refs, tall=0.95):
    sol = [
        dict(inset=[[0.25, -1.6], [0, -1.2], [0, tall - 0.6], [0.25, tall - 0.22]], w=a, d=dd, r=r),
        dict(
            xy=rrect(-a / 2 + 0.25, -dd / 2 + 0.25, a / 2 - 0.25, dd / 2 - 0.25, r - 0.2),
            holes=[rrect(-win[0] / 2, -win[1] / 2, win[0] / 2, win[1] / 2, 0.6)],
            h=0.22,
            at=[0, 0, tall - 0.22],
        ),
    ]
    if light:
        sol += [dict(box=[win[0] - 0.05, win[1] - 0.05, 0.02], r=0.5, at=[0, 0, tall - 0.22], colour=light, glow=0.9)]
    P.part(
        id,
        name,
        "button",
        dict(
            w=ph(a, "TOP+EQ", "cap", 0.3),
            d=ph(dd, "TOP+EQ", "cap", 0.3),
            h=ph(tall, "EQ+SMART", "cap above the panel, solved close-ups: 0.8 to 1.0", 0.4),
            corner_r=ph(r, "TOP", None, 0.4),
        ),
        dims=dict(
            opening_w=ph(ow, "TOP", "mean of all keys of this kind", 0.2),
            opening_d=ph(od, "TOP", None, 0.2),
            opening_corner_r=ph(r + 0.4, "TOP", None, 0.4),
            window_w=ph(win[0], "TOP", "brighter sunk window", 0.4),
            window_d=ph(win[1], "TOP", None, 0.4),
            window_depth=est(0.22, "fine edge on the close-up", 0.15),
        ),
        profile=dict(what="low cap with a sunk window, heights from the panel", c="photo", src="EQ", tol=0.4, solids=sol),
        look=dict(
            type="button",
            style="rubber" if not light else "translucent lit",
            hole=dict(w=ow, d=od),
            cap_color=colour,
            photo_color=light or colour,
            **(dict(light=light) if light else {}),
        ),
        material="translucent silicone rubber (est)",
        colour=colour,
        finish="satin, slightly glossy",
        detail=[OFF],
        light=dict(colour=light, where="the whole cap glows, the window most") if light else None,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "contact under the key", 0.3)),
        refs=refs,
        build=["Rounded cap with a sunk window.", "Opening in the sheet about half a millimetre larger all round."],
        unknown=["how far the cap goes down"],
    )


KR = [("KEYS", "keys close up, lit and unlit"), ("KNOBS", "keys close up"), ("TOP", "from above"), ("MAN7", "what they do")]
for c, light in (("amber", AMBER), ("red", RED)):
    key(
        f"key_wide_{c}",
        f"Wide key, {c} light",
        13.9,
        8.0,
        15.0,
        9.2,
        (9.6, 5.2),
        2.0,
        "#e0a238" if c == "amber" else "#e65356",
        light,
        KR,
    )
    key(
        f"key_square_{c}",
        f"Square key, {c} light",
        8.8,
        8.0,
        9.95,
        9.05,
        (6.1, 5.3),
        2.0,
        "#e0a238" if c == "amber" else "#e65356",
        light,
        [("EQ", "LOAD key close up"), ("SMART", "SMART FADE key close up"), ("TOP", "from above")],
    )
key(
    "key_square_grey",
    "Square key without light (DECK SELECT)",
    8.8,
    8.0,
    9.95,
    9.05,
    (6.1, 5.3),
    2.0,
    GREY,
    None,
    [("KEYS", "DECK SELECT key, grey"), ("HERO", "grey key"), ("TOP", "from above")],
)
P.part(
    "key_transport",
    "TAP, CUE and PLAY key",
    "button",
    dict(
        w=ph(26.2, "TOP+HERO", "foot of the cap; its top is 25.4 wide", 0.5),
        d=ph(16.3, "TOP+HERO", "foot of the cap; its top is 15.6 deep", 0.5),
        h=ph(2.5, "HERO+B33", None, 0.5),
        corner_r=ph(1.8, "TOP", None, 0.4),
    ),
    dims=dict(
        opening_w=T["L_tap"].w,
        opening_d=T["L_tap"].h,
        opening_corner_r=ph(2.1, "TOP", None, 0.4),
        top_w=ph(25.4, "TOP", None, 0.3),
        top_d=ph(15.6, "TOP", None, 0.3),
    ),
    profile=dict(
        what="low cap with a soft edge, heights from the panel",
        c="photo",
        src="HERO",
        tol=0.5,
        solids=[dict(inset=[[0.2, -1.8], [0, -1.2], [0.05, 1.5], [0.25, 2.2], [0.65, 2.5]], w=26.2, d=16.3, r=1.8)],
    ),
    look=dict(type="button", style="rubber", cap_color="#19191b", hole=dict(w=27.09, d=17.11)),
    material="rubber or soft plastic with a cut-out letter (est)",
    colour="#19191b",
    finish="matt black",
    detail=["Only the letters light: TAP pale amber, CUE pale red, the PLAY sign (a bar and a triangle) green."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "contact under the key", 0.3)),
    refs=[("HERO", "six keys at an angle, lit"), ("B33", "three keys at an angle"), ("TOP", "from above"), ("MR", "at an angle")],
    build=["Low cap with a soft edge.", "Letters as light."],
    unknown=["travel"],
)


# ---- faders --------------------------------------------------------------------------------------------------------------
def cap(id, name, top_h, under, look, refs):
    line = lambda g: [
        [-9.8 - g, under + 0.3],
        [-9.55 - g, 12.5 + top_h - 16.4],
        [-9.22 - g, top_h - 0.5],
        [-8.7, top_h + g],
        [8.7, top_h + g],
        [9.22 + g, top_h - 0.5],
        [9.55 + g, 12.5 + top_h - 16.4],
        [9.8 + g, under + 0.3],
    ]
    wide_ = [[-9.8, under]] + [q for q in line(0)][1:-1] + [[9.8, under]]
    narrow = [
        [-4.1, under],
        [-3.6, 5],
        [-2.75, top_h - 2],
        [-2.45, top_h - 0.3],
        [-2.2, top_h],
        [2.2, top_h],
        [2.45, top_h - 0.3],
        [2.75, top_h - 2],
        [3.6, 5],
        [4.1, under],
    ]
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=ph(19.6, "HERO+B33", "foot; 18.45 at the top", 0.3),
                d=ph(8.2, "HERO+B33", "foot; 4.9 at the top", 0.4),
                h=ph(top_h, "HERO+B33", None, 0.4),
                color="#121214",
                finish="satin",
                line=True,
                line_color="#e9e9e9",
            )
        ),
        look=dict(type=look),
        dims=dict(
            top_w=ph(18.45, "TOP", None, 0.3),
            top_d=ph(4.9, "HERO", None, 0.4),
            underside_above_panel=ph(under, "HERO+B33", None, 0.5),
            line_w=ph(18.5, "TOP", "white line from end to end", 0.3),
            line_d=ph(1.3, "TOP", "white line", 0.3),
            stem_w=est(6, "hidden in the slot", 3),
        ),
        profile=dict(
            what="cap seen from the front and from the side, heights from the panel",
            c="photo",
            src="HERO",
            tol=0.4,
            solids=[
                dict(pts=wide_, d=9, within=dict(side=narrow, w=22)),
                dict(pts=line(0.06), d=1.3, colour="#e9e9e9"),
                dict(box=[1.2, 6, under + 4], at=[0, 0, -3.8], colour="#1c1c1e"),
            ],
        ),
        material="plastic",
        colour="#121214",
        finish="satin black",
        motion=dict(
            kind="slide", axis="y", travel_mm=est(45, "slot length less the stem; the shop page gives 45 for the crossfader", 3)
        ),
        refs=refs,
        build=["Common body of the two outlines.", "White line over the top and down both ends.", "Stem through the slot."],
        unknown=["underside", "stem"],
    )


cap(
    "fader_cap",
    "Fader cap (pitch and channel)",
    16.4,
    1.3,
    "channel_fader",
    [
        ("HERO", "pitch and channel caps on the solved picture"),
        ("XF", "channel cap close up"),
        ("B33", "four caps at an angle"),
        ("TOP", "from above"),
    ],
)
cap(
    "crossfader_cap",
    "Crossfader cap: the same cap turned, sits 1 mm higher",
    17.6,
    2.3,
    "crossfader",
    [("XF", "crossfader close up"), ("HERO", "at an angle"), ("B33", "at an angle")],
)
P.part(
    "meter_window",
    "Level meter, one column of ten lights",
    "lens",
    dict(w=T["mslotL"].w, d=T["mslotL"].h, h=est(0.1, "flush", 0.2)),
    dims=dict(
        opening_w=T["mslotL"].w,
        opening_d=T["mslotL"].h,
        opening_corner_r=ph(0.4, "TOP", None, 0.3),
        led_w=ph(1.8, "TOP", None, 0.3),
        led_len=ph(4.8, "TOP", None, 0.4),
        led_pitch=ph(7.09, "TOP", "ten lights, checked against the ten numbers between the columns", 0.08),
        leds_below_window_top=est(0.02, "lights seem flush", 0.3),
    ),
    look=dict(type="led_meter"),
    profile=dict(what="dark strip", c="photo", src="TOP", tol=0.3, solids=[dict(box=[2.5, 69.9, 0.6], r=0.4, at=[0, 0, -0.5])]),
    material="clear plastic",
    colour="#0a0a0b",
    finish="gloss",
    refs=[("TOP", "both columns"), ("XF", "green and red lights close up"), ("HERO", "at an angle")],
    build=["Dark strip with ten lights: three red at the top, seven green."],
    unknown=["depth"],
)
P.part(
    "display_lens",
    "Display window at the rear edge",
    "display",
    dict(w=T["lens"].w, d=T["lens"].h, h=est(0.2, "nearly flush", 0.3), corner_r=ph(1.2, "TOP", None, 0.4)),
    dims=dict(
        opening_w=ph(103.8, "TOP", None, 0.3), opening_d=ph(11.6, "TOP", None, 0.3), opening_corner_r=ph(1.5, "TOP", None, 0.4)
    ),
    look=dict(type="display", style="gloss black window"),
    profile=dict(
        what="flat window",
        c="photo",
        src="TOP",
        tol=0.3,
        solids=[dict(box=[103.2, 10.9, 1.4], r=1.2, bevel=0.2, at=[0, 0, -1.2])],
    ),
    material="tinted plastic",
    colour="#0b0b0f",
    finish="high gloss",
    detail=[
        "No graphic display: lit signs behind black plastic. White: INPUT1, THRU, PEAK with a line and a dot light, microphone sign with a dot light. The maker lettering in the middle glows blue: leave it blank."
    ],
    refs=[("TOP", "window with the lit signs"), ("USED", "window on a used unit"), ("MR", "at an angle")],
    build=["Gloss black strip, flush in the sheet; lit signs under it."],
    unknown=["thickness"],
)
for c, code, what in (
    ("red", "#ff4a38", "KILL, C, D and FX lights"),
    ("green", "#a6f020", "KEY, FILT and TX lights"),
    ("blue", "#2f62ff", "deck A and deck B lights"),
):
    P.part(
        f"led_{c}",
        f"Small round light, {c}",
        "led",
        dict(dia=T["L_killled1"].dia, h=est(0.2, "nearly flush", 0.2)),
        dims=dict(opening_dia=ph(1.95, "EQ", None, 0.2)),
        profile=dict(kind="revolve", rz=[[0, -1], [0.9, -1], [0.9, 0], [0.6, 0.15], [0, 0.2]], c="photo", src="EQ", tol=0.2),
        look=dict(type="led", color=code),
        material="clear plastic",
        colour=code,
        finish="satin",
        light=dict(colour=code, where="the whole dome"),
        refs=[("EQ", "lights beside the LOW knob"), ("TOP", what), ("B52", "lights beside the mixer knobs")],
        build=["Tiny dome in a round hole."],
    )

# ---- jog wheel -----------------------------------------------------------------------------------------------------------
P.part(
    "jog_ring",
    "Fixed ring round the jog wheel",
    "ring",
    dict(dia=ph(118, "TOP+HERO", "outer edge on the sheet", 0.5), h=ph(1.75, "HERO", None, 0.4)),
    dims=dict(
        inner_dia=ph(112.2, "HERO", None, 0.6),
        top_dia=ph(113.6, "HERO", "upper edge", 0.6),
        opening_dia=est(113, "the sheet must be open under the wheel; not visible", 3),
    ),
    profile=dict(
        kind="revolve",
        rz=[[56.1, 0], [59.0, 0], [57.6, 1.0], [56.8, 1.7], [56.3, 1.75], [56.1, 1.5], [56.1, 0]],
        c="photo",
        src="HERO",
        tol=0.5,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#1b1b1d",
    finish="satin black, sloped",
    refs=[("HERO", "ring in front of the wheel"), ("JOGB", "edge close up"), ("TOP", "from above")],
    build=["Low sloped ring on the sheet."],
    unknown=["opening under the wheel"],
)
pads = [
    dict(
        box=[5.2, 4.4, 10.5],
        at=[round(55.4 * math.sin(math.radians(7.5 + 15 * i)), 3), round(-55.4 * math.cos(math.radians(7.5 + 15 * i)), 3), 2.6],
        turn=7.5 + 15 * i,
        cut=True,
    )
    for i in range(24)
]
P.part(
    "jog_rim",
    "Jog wheel body with 24 raised finger pads",
    "jog",
    dict(
        dia=ph(111.6, "HERO+B33", "foot of the rim", 0.6),
        top_dia=ph(107.6, "HERO", "upper edge", 0.6),
        h=ph(13.5, "HERO+B33", "plate above the panel", 0.6),
    ),
    dims=dict(
        pad_count=ph(24, "TOP+JOGB", "counted", 0),
        pad_pitch_deg=ph(15, "TOP", None, 0.1),
        pad_deg=ph(9.5, "TOP+JOGB", "width of a pad", 0.8),
        gap_deg=ph(5.5, "TOP+JOGB", None, 0.8),
        gap_depth=ph(2.0, "JOGB+TOP", None, 0.5),
        first_gap_deg=est(7.5, "the wheel turns, any position is right", 7.5),
        rim_top_h=ph(12.6, "HERO", "outer edge of the top", 0.5),
        underside_h=ph(1.5, "HERO", None, 0.4),
    ),
    profile=dict(
        what="turned body with 24 gaps, heights from the panel",
        c="photo",
        src="HERO",
        tol=0.6,
        solids=[
            dict(
                rz=[
                    [0, 1.5],
                    [55.8, 1.5],
                    [55.4, 4],
                    [54.3, 11],
                    [53.7, 12.2],
                    [52.8, 12.6],
                    [51.8, 12.7],
                    [47.9, 13.2],
                    [47.8, 12.9],
                    [0, 12.9],
                ]
            )
        ]
        + pads,
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact scalloped",
        rim_color="#17171a",
        top_finish="metal",
        top_color="#6f6c68",
        hub_color="#6f6c68",
        scallops=24,
    ),
    material="soft plastic (est)",
    colour="#17171a",
    finish="satin black",
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("JOGB", "edge with pads"),
        ("JOGA", "wheel close up"),
        ("HERO", "left wheel at an angle"),
        ("B33", "both wheels at an angle"),
        ("TOP", "from above"),
    ],
    build=["Turn the body.", "Cut 24 gaps.", "Set the metal plate into the top."],
    unknown=["bearing"],
)
P.part(
    "jog_plate",
    "Jog wheel, metal top plate",
    "jog",
    dict(dia=ph(95.5, "HERO+TOP", "at its height in the solved pictures", 0.6), h=est(0.6, "thin plate let into the top", 0.3)),
    look=dict(type="jog_plate"),
    profile=dict(kind="revolve", rz=[[0, 0], [47.75, 0], [47.75, 0.45], [47.5, 0.6], [0, 0.6]], c="photo", src="HERO", tol=0.4),
    material="aluminium (est)",
    colour="#777370",
    finish="spun metal, circular hairlines, four bright fans",
    refs=[("JOGA", "plate close up"), ("HERO", "plate at an angle"), ("MR", "right plate at an angle")],
    build=["Flat disc; circular brush lines with a radial anisotropic finish."],
    unknown=["thickness"],
)

# ---- wall pieces ---------------------------------------------------------------------------------------------------------
P.part(
    "front_knob",
    "Front knob with a white pointer (MIC LEVEL, HEADPHONES MIX and LEVEL)",
    "knob",
    dict(
        dia=ph(11.5, "FRONT+FRONTD", "foot", 0.3), top_dia=ph(9.4, "FRONT", "tip", 0.3), protrude=ph(10.3, "B26+B30", None, 0.5)
    ),
    dims=dict(pointer_w=ph(1.1, "FRONT", None, 0.2), pointer_len=ph(3.6, "FRONT", None, 0.4)),
    profile=dict(
        what="turned body, heights from the wall",
        c="photo",
        src="FRONT",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0.4], [5.6, 0.4], [5.75, 0.9], [5.65, 2.2], [5.1, 2.6], [4.75, 9.4], [4.3, 10.2], [0, 10.3]]),
            dict(box=[1.1, 3.6, 0.3], at=[0, -2.9, 10.1], colour="#ededeb"),
            dict(box=[1.1, 0.3, 3.5], at=[0, -4.85, 6.8], colour="#ededeb"),
            dict(cyl=[5, 3], at=[0, 0, -2]),
        ],
    ),
    look=dict(type="knob", style="knob_pointer", cap_color="#121214", body_color="#101012"),
    material="plastic",
    colour="#111113",
    finish="gloss to satin black",
    motion=turn(),
    refs=[("FRONTC", "MIC LEVEL close up"), ("FRONTD", "headphones knobs close up"), ("FRONT", "straight on")],
    build=["Turn the body with a wider foot.", "White line on the tip and down the side."],
    unknown=["shaft"],
)


def small(id, name, prot, refs):
    P.part(
        id,
        name,
        "knob",
        dict(dia=ph(6.1, "FRONT+REAR", None, 0.3), protrude=ph(prot, "FRONTC+B26", None, 0.8)),
        dims=dict(hole_dia=ph(7.6, "FRONT", None, 0.3)),
        profile=dict(
            what="short shaft in a round hole, heights from the wall",
            c="photo",
            src="FRONT",
            tol=0.6,
            solids=[
                dict(rz=[[0, -2.8], [3.05, -2.8], [3.05, prot - 0.6], [2.5, prot], [0, prot]]),
                dict(rz=[[0, -3.2], [3.75, -3.2], [3.75, -2.8], [0, -2.8]], colour="#060607"),
            ]
            + [dict(box=[0.45, 7, 1.2], at=[0, 0, prot - 0.7], cut=True)],
        ),
        look=dict(type="knob", style="smooth no_pointer", cap_color="#1b1b1d"),
        material="plastic",
        colour="#1b1b1d",
        finish="satin, ribbed side",
        motion=turn(),
        refs=refs,
        build=["Short round shaft with fine ribs and a slot in its end, in a round hole."],
        unknown=["ribs", "slot shape"],
    )


small(
    "trim_knob",
    "Small knob (TOUCH SENSITIVITY, INPUT 1 GAIN)",
    3.5,
    [("FRONT", "two on the front"), ("REAR", "one on the rear"), ("XF", "left one at an angle")],
)
small(
    "curve_knob",
    "Small knob (CROSS FADER CURVE)",
    5.8,
    [("FRONT", "straight on"), ("HERO", "at an angle"), ("MR", "at an angle")],
)
P.part(
    "front_switch",
    "OFF / ON switch on the front wall, metal toggle",
    "switch",
    dict(
        w=ph(8.7, "FRONT", "slot", 0.3),
        hgt=ph(6.0, "FRONT", "slot", 0.3),
        protrude=ph(5.2, "B26+FRONTC", "tip of the lever", 0.8),
    ),
    dims=dict(lever_dia=ph(5.2, "FRONT", None, 0.3)),
    profile=dict(
        what="black floor and round metal lever, heights from the wall",
        c="photo",
        src="FRONT",
        tol=0.8,
        solids=[
            dict(box=[9.0, 6.3, 0.4], r=3, at=[0, 0, -2.5], colour="#050506"),
            dict(rz=[[0, -2.3], [2.6, -2.3], [2.6, 4.8], [2.2, 5.2], [0, 5.2]], at=[0.35, 0, 0], colour="#c6c7c9", metal=True),
        ],
    ),
    look=dict(type="switch", style="metal lever", cap_color="#c6c7c9"),
    material="nickel-plated metal",
    colour="#c6c7c9",
    finish="polished",
    motion=dict(kind="slide", axis="x", travel_mm=ph(3.5, "FRONT", "slot less the lever", 0.6)),
    refs=[("FRONT", "straight on"), ("HERO", "at an angle"), ("FRONTC", "close up")],
    build=["Straight round metal pin in a rounded slot."],
    unknown=["its job: only OFF and ON are printed beside it"],
)


def jack(id, name, dia, bore, prot, bright, refs, rec):
    P.part(
        id,
        name,
        "socket",
        dict(dia=ph(dia, "FRONT+REAR", "visible ring", 0.3), protrude=ph(prot, "FRONTC+REARC", "nearly flush", 0.4)),
        dims=dict(
            bore_dia=(
                ph(bore, "FRONT+REAR", "read as 6.3; the plug standard is 6.35", 0.3)
                if bore > 5
                else est(3.5, "standard 3.5 mm plug; the edge is too dark to read", 0.2)
            ),
            recess_dia=ph(rec, "FRONT+REAR", "round hole in the wall", 0.3),
        ),
        profile=dict(
            what="ring with a deep bore, heights from the wall",
            c="photo",
            src="FRONT",
            tol=0.4,
            solids=[
                dict(
                    rz=[
                        [bore / 2, -3],
                        [dia / 2, -3],
                        [dia / 2, prot - 0.4],
                        [dia / 2 - 0.4, prot],
                        [bore / 2 + 0.35, prot],
                        [bore / 2, prot - 0.4],
                        [bore / 2, -3],
                    ]
                ),
                dict(rz=[[0, -3.4], [rec / 2, -3.4], [rec / 2, -3], [0, -3]], colour="#030304"),
            ],
        ),
        look=dict(type="socket", style="jack_6_35" if bore > 5 else "jack_3_5"),
        material="nickel-plated metal" if bright else "black plastic",
        colour="#a9a99c" if bright else "#111113",
        finish="polished" if bright else "satin",
        refs=refs,
        build=["Ring in a round hole, deep black bore."],
        unknown=["depth"],
    )


jack(
    "jack_635",
    "Jack 6.35 mm (MIC, headphones, balanced MASTER OUT)",
    9.3,
    6.35,
    0.5,
    True,
    [("FRONTC", "MIC close up"), ("FRONTD", "headphones close up"), ("REAR", "two on the rear")],
    11,
)
jack(
    "jack_35",
    "Jack 3.5 mm (headphones, AUX INPUT)",
    7.45,
    3.5,
    0.4,
    False,
    [("FRONTD", "headphones close up"), ("REAR", "AUX INPUT"), ("REARC", "at an angle")],
    7.6,
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=ph(8.4, "REAR", "metal shell", 0.2), protrude=ph(3.3, "REARC", None, 0.5)),
    dims=dict(hole_dia=ph(10, "REAR", None, 0.3), centre_dia=ph(3.4, "REAR", "dark hole", 0.3)),
    profile=dict(
        what="metal shell, coloured inside, heights from the wall; the shell stands on a black disc",
        c="photo",
        src="REARC",
        tol=0.4,
        solids=[
            dict(rz=[[1.7, -3], [3.75, -3], [3.75, 2.9], [1.7, 2.9], [1.7, -3]]),
            dict(rz=[[3.7, -3], [4.2, -3], [4.2, 3.0], [4.0, 3.3], [3.7, 3.3], [3.7, -3]], colour="#c2c3c5", metal=True),
            dict(rz=[[0, -3.4], [5, -3.4], [5, -3], [0, -3]], colour="#050506"),
        ],
    ),
    look=dict(type="socket", style="rca_white"),
    material="plastic with a nickel-plated shell",
    colour="#e8e8e4",
    finish="gloss; right sockets red, left sockets white",
    refs=[("REARC", "at an angle"), ("REAR", "six sockets straight on"), ("REARD", "at an angle")],
    build=["Coloured plastic core with a dark hole in a thin metal shell."],
    unknown=["depth"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=ph(12.0, "REAR", None, 0.2), hgt=ph(10.9, "REAR", None, 0.2), protrude=ph(0.4, "REARC", "nearly flush", 0.3)),
    profile=dict(
        what="metal frame with a chamfered opening and a white tongue, heights from the wall",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[
            dict(
                xy=rrect(-5.9, -5.35, 5.9, 5.35, 0.4),
                holes=[[[-4.2, 3.9], [-4.2, -2.0], [-2.5, -3.9], [2.5, -3.9], [4.2, -2.0], [4.2, 3.9]]],
                h=3.4,
                at=[0, 0, -3.0],
            ),
            dict(box=[5.6, 3.2, 2.9], at=[0, 0.2, -3.0], colour="#e8e8e4"),
            dict(box=[11.8, 10.7, 0.4], at=[0, 0, -3.4], colour="#060607"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(tongue_w=ph(5.6, "REAR", None, 0.4)),
    material="nickel-plated metal",
    colour="#b4b5b3",
    finish="satin",
    refs=[("REAR", "straight on"), ("REARC", "at an angle")],
    build=["Metal frame, opening with two cut corners at the top, white tongue."],
    unknown=["depth"],
)
P.part(
    "dc_socket",
    "DC input socket",
    "socket",
    dict(w=ph(9.7, "REAR", None, 0.2), hgt=ph(11.8, "REAR", None, 0.3), protrude=ph(0.3, "REARC", "nearly flush", 0.3)),
    dims=dict(hole_dia=ph(6.0, "REAR", None, 0.3), pin_dia=est(2.0, "bright pin in the hole", 0.5)),
    profile=dict(
        what="black block with a round hole and a metal pin, heights from the wall",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[
            dict(xy=rrect(-4.8, -5.8, 4.8, 5.8, 0.3), holes=[circle(0, -0.9, 6.0)], h=3.3, at=[0, 0, -3.0]),
            dict(cyl=[2.0, 2.6], at=[0, -0.9, -3.0], colour="#b9babc", metal=True),
            dict(box=[9.6, 11.6, 0.4], at=[0, 0, -3.4], colour="#030304"),
        ],
    ),
    look=dict(type="socket", style="dc_barrel"),
    material="black plastic",
    colour="#141416",
    finish="satin",
    refs=[("REAR", "straight on"), ("REARC", "at an angle"), ("MAN", "6 V DC")],
    build=["Black block, round hole, metal pin."],
    unknown=["depth"],
)
P.part(
    "power_button",
    "POWER push switch",
    "button",
    dict(dia=ph(10.5, "REAR", None, 0.3), protrude=ph(1.5, "REARC", None, 0.6)),
    dims=dict(hole_dia=ph(11.6, "REAR", None, 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[0, -3], [5.7, -3], [5.7, -2.6], [5.25, -2.6], [5.25, 1.1], [4.8, 1.5], [0, 1.5]],
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="button", style="round", cap_color="#0e0e10"),
    material="plastic",
    colour="#0e0e10",
    finish="satin black",
    motion=dict(kind="push, stays in when on", axis="y", travel_mm=est(2.5, "drawn sign: flat is ON, raised is OFF", 1)),
    refs=[("REAR", "straight on"), ("REARC", "at an angle")],
    build=["Round black key in a round hole."],
    unknown=["travel"],
)
P.part(
    "slide_switch",
    "Small slide switch (PHONO/LINE, PC/THRU)",
    "switch",
    dict(w=ph(5.9, "REAR", "opening", 0.3), hgt=ph(4.6, "REAR", "opening", 0.3), protrude=ph(0.8, "REARC", None, 0.6)),
    dims=dict(slider_w=ph(2.6, "REAR", None, 0.5)),
    profile=dict(
        what="dark opening with a ribbed slider, heights from the wall",
        c="photo",
        src="REAR",
        tol=0.5,
        solids=[dict(box=[5.8, 4.5, 0.4], at=[0, 0, -2.6], colour="#050506"), dict(box=[2.6, 4.1, 3.0], at=[-1.4, 0, -2.2])]
        + [dict(box=[0.35, 5, 0.6], at=[-1.4 + q, 0, 0.5], cut=True) for q in (-0.6, 0.1, 0.8)],
    ),
    look=dict(type="switch", style="slide", cap_color="#1c1c1f"),
    material="plastic",
    colour="#1c1c1f",
    finish="satin black",
    motion=dict(kind="slide", axis="x", travel_mm=ph(2.8, "REAR", "opening less the slider", 0.6)),
    refs=[("REAR", "three of them"), ("REARC", "at an angle")],
    build=["Ribbed slider in a rectangular opening."],
    unknown=["ribs"],
)
P.part(
    "ground_screw",
    "GROUND terminal, slotted thumb screw",
    "terminal",
    dict(dia=ph(8.5, "REAR", None, 0.3), protrude=ph(9.0, "REARC", None, 1.0)),
    dims=dict(slot_w=ph(1.4, "REAR", None, 0.3)),
    profile=dict(
        what="head on a threaded post, heights from the wall",
        c="photo",
        src="REARC",
        tol=1.0,
        solids=[
            dict(cyl=[4, 6.5], at=[0, 0, -1]),
            dict(rz=[[0, 4.6], [4.25, 4.6], [4.25, 8.4], [3.7, 9.0], [0, 9.0]]),
            dict(box=[1.4, 10, 2], at=[0, 0, 7.6], cut=True),
            dict(rz=[[0, 0], [3.7, 0], [3.7, 0.7], [0, 0.7]]),
        ],
    ),
    look=dict(type="terminal", style="ground"),
    material="nickel-plated metal",
    colour="#bdbebd",
    finish="polished, ribbed edge",
    refs=[("REAR", "straight on"), ("REARC", "at an angle"), ("REARD", "at an angle")],
    build=["Round head with an upright slot on a post."],
    unknown=["thread"],
)
clip = arc(0, 0, 3.7, 180, 360, 10) + [[3.7, -8.8], [3.0, -8.8], [-3.7, -8.8]]
P.part(
    "cable_clip",
    "Cable clip, white plastic loop with its screw",
    "other",
    dict(w=ph(7.4, "REAR", None, 0.3), hgt=ph(13.5, "REAR", None, 0.4), protrude=ph(4.7, "REARC", None, 0.8)),
    profile=dict(
        what="tongue with a round end under a screw, heights from the wall",
        c="photo",
        src="REAR",
        tol=0.6,
        solids=[
            dict(xy=rrect(-3.7, -6.75, 3.7, 6.75, 3.0), h=1.0),
            dict(xy=rrect(-3.7, -6.75, 3.7, 1.0, 0.6), h=0.9, at=[0, 0, 2.2]),
            dict(box=[7.4, 0.9, 3.1], at=[0, -6.3, 0]),
            dict(rz=[[0, 0.9], [2.9, 0.9], [2.9, 2.9], [2.2, 4.0], [0, 4.7]], at=[0, 2.45, 0], colour="#101012"),
        ],
    ),
    look=dict(type="other"),
    dims=dict(screw_dia=ph(5.8, "REAR", None, 0.3)),
    material="nylon (est)",
    colour="#e9e9e7",
    finish="satin white, black screw",
    refs=[("REAR", "straight on"), ("REARC", "at an angle")],
    build=["White loop that holds the power cable, black screw through its lower end."],
    unknown=["exact bend of the loop"],
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(w=ph(3.0, "REAR", None, 0.2), hgt=ph(7.2, "REAR", None, 0.2), protrude=est(0.05, "a hole in the wall", 0.05)),
    profile=dict(
        what="dark floor behind the slot", c="photo", src="REAR", tol=0.3, solids=[dict(box=[3.0, 7.2, 0.4], at=[0, 0, -3.2])]
    ),
    look=dict(type="socket", style="kensington"),
    material="opening in the case",
    colour="#040405",
    finish="black",
    refs=[("REAR", "straight on"), ("REARD", "at an angle")],
    build=["Upright slot 3 x 7 mm through the wall."],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
P.place("lower_case", "lower_case", w / 2, d / 2, 2.9)
P.place("upper_case", "upper_case", w / 2, d / 2, h - UP)
P.place("top_cover", "top_cover", w / 2, 138.15, h - 1.0, parent="upper_case")
P.place("xf_plate", "xf_plate", T["xf_plate"].x, T["xf_plate"].y, h - 1.0, parent="top_cover")
P.place("end_fold", "end_fold.right", 408.9 - 3.7, d / 2, h - 18.5, parent="top_cover")
P.place("end_fold", "end_fold.left", 1.1 + 3.7, d / 2, h - 18.5, parent="top_cover", mirror=True)
for n, x, y in (
    ("rear_left", 35.8, 24.8),
    ("rear_right", 374.2, 24.8),
    ("front_left", 35.8, 250.2),
    ("front_right", 374.2, 250.2),
):
    P.place(
        "foot",
        f"foot.{n}",
        photo(x, "B30" if x > 205 else "FRONT+REAR", None, 0.8),
        photo(y, "B30", None, 0.8),
        0,
        parent="lower_case",
    )
P.place(
    "rating_label",
    "rating_label",
    photo(410 - 141.5, "B30", None, 3),
    photo(208.5, "B30", None, 1),
    2.9,
    face="bottom",
    parent="lower_case",
)
for s in "LR":
    for i in range(1, 7):
        P.place("panel_screw", f"screw.{s}{i}", T[f"{s}_s{i}"].x, T[f"{s}_s{i}"].y, h - 1.0, face="top")
P.place("panel_screw", "screw.mid", T["mid_screw"].x, T["mid_screw"].y, h - 1.0, face="top")
for i in (1, 2):
    P.place("panel_screw", f"screw.xf{i}", T[f"xf_s{i}"].x, T[f"xf_s{i}"].y, h - 1.0, face="top", parent="xf_plate")
for i, (x, t) in enumerate(((60.1, 28.5), (86.2, 28.5), (330.5, 28.6))):
    P.place("wall_screw", f"front.screw{i + 1}", photo(x, "FRONT", None, 0.2), d, photo(h - t, "FRONT", None, 0.3), face="front")
for i, (q, t) in enumerate(((34.6, 28), (148, 19.2), (297.8, 18.9), (378.3, 28))):
    P.place("wall_screw", f"rear.screw{i + 1}", photo(u(q), "REAR", None, 0.3), 0, photo(h - t, "REAR", None, 0.3), face="rear")
P.place("usb_screw", "rear.usb_screw", photo(u(86.4), "REAR", None, 0.3), 0, photo(h - 27.2, "REAR", None, 0.3), face="rear")
P.place("cable_clip", "rear.cable_clip", photo(u(21.3), "REAR", None, 0.3), 0, photo(h - 23.8, "REAR", None, 0.4), face="rear")

# ---- placement: decks ----------------------------------------------------------------------------------------------------
JOG = dict(L=82.5, R=327.5)
for s, sec, fx in (("L", "deck_left", "FX1"), ("R", "deck_right", "FX2")):
    at = lambda f: T[f"{s}_{f}"]
    P.put(
        "knob_big",
        f"{sec}.beat",
        at("beat_recess"),
        sec,
        "Beat multiplier, push for mode",
        label="BEAT MULTIPLIER",
        sublabel="MODE",
    )
    P.place("ring_big", f"{sec}.beat_ring", at("beat_recess").x, at("beat_recess").y, h)
    P.put(
        "knob_big",
        f"{sec}.fx_select",
        at("fxsel_recess"),
        sec,
        f"{fx} select, push to switch on",
        label="FX SELECT",
        sublabel="ON",
    )
    P.place("ring_big", f"{sec}.fx_select_ring", at("fxsel_recess").x, at("fxsel_recess").y, h)
    for i in (1, 2, 3):
        P.put(
            "knob_small",
            f"{sec}.fx_knob{i}",
            at(f"fx{i}_recess"),
            sec,
            f"{fx} control {i}",
            label=f"{fx} CONTROL" if i == 1 else None,
            sublabel="MIN MAX",
            type="knob",
        )
        P.place("ring_small", f"{sec}.fx_ring{i}", at(f"fx{i}_recess").x, at(f"fx{i}_recess").y, h)
    FXK = [("on", "ON"), ("1", "FADER FX"), ("2", "2"), ("3", "3")]
    for i, (n, l) in enumerate(FXK if s == "L" else FXK[1:] + FXK[:1]):
        P.put(
            "key_wide_amber",
            f"{sec}.fx_key_{n}",
            at(f"fx{i + 1}"),
            sec,
            f"{fx} " + ("on" if n == "on" else f"effect key {n}"),
            label=l,
        )
    for i, (n, l) in enumerate((("in", "IN"), ("out", "OUT"), ("on", "ON"), ("delete", "DELETE"))):
        P.put(
            "key_wide_amber" if i < 2 else "key_wide_red",
            f"{sec}.loop_{n}",
            at(f"loop{i + 1}"),
            sec,
            f"Loop {n}",
            label=l,
            group_label="LOOP",
        )
    for i in (1, 2, 3, 4):
        P.put("key_wide_red", f"{sec}.hot_cue{i}", at(f"hot{i}"), sec, f"Hot cue {i}", label=str(i), group_label="HOT CUE")
        P.put("key_wide_red", f"{sec}.sampler{i}", at(f"smp{i}"), sec, f"Sampler {i}", label=str(i), group_label="SAMPLER")
    P.put("key_square_red", f"{sec}.loop_half", at("div"), sec, "Loop length, half", label="÷", group_label="LOOP LENGTH")
    P.put("key_square_amber", f"{sec}.loop_double", at("mul"), sec, "Loop length, double", label="X", group_label="LOOP LENGTH")
    P.put(
        "key_square_red",
        f"{sec}.bend_minus",
        at("pbm"),
        sec,
        "Pitch bend down",
        label="−",
        group_label="PITCH BEND",
        sublabel="PITCH RANGE",
    )
    P.put(
        "key_square_red",
        f"{sec}.bend_plus",
        at("pbp"),
        sec,
        "Pitch bend up",
        label="+",
        group_label="PITCH BEND",
        sublabel="PITCH RANGE",
    )
    P.put("key_square_red", f"{sec}.key_lock", at("keylock"), sec, "Key lock", label="KEY LOCK", sublabel="BEAT LOCK")
    P.put("key_square_grey", f"{sec}.deck_select", at("decksel"), sec, "Deck select", label="DECK SELECT")
    P.put("key_square_amber", f"{sec}.sync", at("sync"), sec, "Sync", label="SYNC", sublabel="REVERSE")
    P.put("key_square_red", f"{sec}.scratch", at("scratch"), sec, "Scratch", label="SCRATCH", sublabel="SMART")
    P.put("key_square_red", f"{sec}.shift", at("shift"), sec, "Shift", label="SHIFT")
    b = T[f"shiftbox{s}"]
    P.put("key_transport", f"{sec}.tap", at("tap"), sec, "Tap", label="TAP", light="#f3dcb8")
    P.put("key_transport", f"{sec}.cue", at("tcue"), sec, "Cue", label="CUE", light="#ffb0b8")
    P.put("key_transport", f"{sec}.play", at("play"), sec, "Play / pause", light=GREEN)
    P.put(
        "fader_cap",
        f"{sec}.pitch",
        (T[f"pslot{s}"].x, ph(88.0, "HERO+TOP", "cap in the middle", 0.4)),
        sec,
        "Pitch fader",
        type="pitch_fader",
        slot=dict(x=T[f"pslot{s}"].x, y0=T[f"pslot{s}"].y0, y1=T[f"pslot{s}"].y1, w=T[f"pslot{s}"].w),
    )
    x = ph(JOG[s], "TOP+HERO", "mean of four fitted circles", 0.3)
    y = ph(188.5, "TOP+HERO", None, 0.3)
    P.put("jog_rim", f"{sec}.jog", (x, y), sec, "Jog wheel, touch top")
    P.place("jog_ring", f"{sec}.jog_ring", x, y, h)
    P.place("jog_plate", f"{sec}.jog_plate", x, y, h + 12.9, parent=f"{sec}.jog")
    bx = (77.2, 87.3) if s == "L" else (322.9, 333.1)
    for n, q, c in zip(("A", "C") if s == "L" else ("B", "D"), bx, ("blue", "red")):
        P.put(f"led_{c}", f"{sec}.deck_light_{n}", (ph(X0(q), "TOP"), ph(Y0(120.5), "TOP")), sec, f"Deck {n} light", label=n)
# ---- placement: mixer ----------------------------------------------------------------------------------------------------
for s, c, xs in (("L", 1, 169.8), ("R", 2, 240.2)):
    at = lambda f: T[f"{s}_{f}"]
    P.put(
        "input_switch",
        f"mixer.input_{c}",
        (ph(xs, "TOP", None, 0.3), ph(24.7, "TOP", None, 0.3)),
        "mixer",
        f"Input selector, channel {c}",
        label=f"INPUT {c}",
        sublabel="AUX 1/2" if c == 1 else "MIC 3/4",
        position=0,
    )
    for n, l in (("gain", "GAIN"), ("hi", "HIGH"), ("mid", "MID"), ("low", "LOW")):
        P.put(
            "knob_eq",
            f"mixer.{n}_{c}",
            at(f"{n}_recess"),
            "mixer",
            f"{l.title()}, channel {c}" + ("" if n == "gain" else ", push to kill"),
            label=l,
        )
        P.place("ring_eq", f"mixer.{n}_ring_{c}", at(f"{n}_recess").x, at(f"{n}_recess").y, h)
    for i, n in enumerate(("hi", "mid", "low")):
        P.put("led_red", f"mixer.kill_{n}_{c}", at(f"killled{i + 1}"), "mixer", f"Kill light, {n}, channel {c}", label="KILL")
    for i, n in enumerate(("key", "filter")):
        P.put(
            "led_green",
            f"mixer.{n}_light_{c}",
            at(f"setled{i + 1}"),
            "mixer",
            f"{n.title()} light, channel {c}",
            label=("KEY", "FILT")[i],
        )
    P.put("key_wide_amber", f"mixer.cue_{c}", at("cue"), "mixer", f"Headphones cue, channel {c}", label="CUE")
    f = T[f"fslot{s}"]
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (f.x, ph(195.8, "HERO+TOP", "cap as parked on the maker picture", 0.4)),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=f.x, y0=f.y0, y1=f.y1, w=f.w),
        label="A/C" if c == 1 else "B/D",
    )
    m = T[f"mslot{s}"]
    P.put(
        "meter_window",
        f"mixer.meter_{c}",
        m,
        "mixer",
        f"Level meter {c}",
        label="LEFT" if c == 1 else "RIGHT",
        sublabel="A/C" if c == 1 else "B/D",
        leds=dict(
            count=10,
            pitch=7.09,
            y0=164.8,
            columns=[plain(m.x)],
            w=1.8,
            d=4.8,
            colors=["#fe4c58"] * 3 + ["#cffa0f"] * 7,
            shape="rect",
        ),
    )
    P.put(
        "key_square_red",
        f"mixer.load_{c}",
        T["loadA" if c == 1 else "loadB"],
        "mixer",
        f'Load, deck {"A or C" if c == 1 else "B or D"}',
        label="LOAD",
        sublabel="A C" if c == 1 else "B D",
    )
P.put("knob_small", "mixer.master", T["master_ring"], "mixer", "Master level", label="MASTER")
P.place("ring_small", "mixer.master_ring", T["master_ring"].x, T["master_ring"].y, h)
P.put("knob_small", "mixer.sampler_volume", T["samp_ring"], "mixer", "Sampler volume", label="SAMPLER VOLUME")
P.place("ring_small", "mixer.sampler_ring", T["samp_ring"].x, T["samp_ring"].y, h)
P.put("knob_big", "mixer.browser", T["brow_recess"], "mixer", "Browser", label="BROWSER")
P.place("ring_browser", "mixer.browser_ring", T["brow_recess"].x, T["brow_recess"].y, h)
P.put(
    "knob_select", "mixer.select", T["sel_recess"], "mixer", "Effect select, push for action", label="SELECT", sublabel="ACTION"
)
P.put("led_green", "mixer.tx_light", (ph(X0(190), "TOP"), ph(Y0(134.7), "TOP")), "mixer", "TX light", label="TX")
P.put("led_red", "mixer.fx_light", (ph(X0(220.2), "TOP"), ph(Y0(134.7), "TOP")), "mixer", "FX light", label="FX")
P.put("key_square_red", "mixer.smart_fade", T["L_fade"], "mixer", "Smart fade", label="SMART FADE", sublabel="VIDEO")
P.put("key_square_red", "mixer.xfader_link", T["R_fade"], "mixer", "Crossfader link", label="X-FADER LINK")
P.put("display_lens", "mixer.display", T["lens"], "mixer", "Sign window")
q = T["xslot"]
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (q.x, q.y),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=q.y, x0=q.x0, x1=q.x1, w=q.h),
)
# ---- placement: walls ----------------------------------------------------------------------------------------------------
F = lambda x, t: (ph(x, "FRONT", None, 0.2), ph(h - t, "FRONT", None, 0.3))
B = lambda q, t: (ph(u(q), "REAR", None, 0.3), ph(h - t, "REAR", None, 0.3))
P.put("jack_635", "front.mic", F(25, 26), "front", "Microphone in", face="front", label="MIC")
P.put("front_knob", "front.mic_level", F(73, 26.3), "front", "Microphone level", face="front", label="MIC LEVEL")
P.put("front_switch", "front.switch", F(123.35, 28), "front", "Switch OFF / ON", face="front", label="OFF ON")
P.put(
    "trim_knob",
    "front.touch_left",
    F(152.3, 26.2),
    "front",
    "Touch sensitivity, left jog",
    face="front",
    label="TOUCH SENSITIVITY",
)
P.put(
    "trim_knob",
    "front.touch_right",
    F(257.3, 26.3),
    "front",
    "Touch sensitivity, right jog",
    face="front",
    label="TOUCH SENSITIVITY",
)
P.put("curve_knob", "front.curve", F(279.4, 26.3), "front", "Crossfader curve", face="front", label="CROSS FADER CURVE")
P.put(
    "front_knob",
    "front.phones_mix",
    F(316.7, 26.4),
    "front",
    "Headphones mix",
    face="front",
    label="HEADPHONES MIX",
    sublabel="CUE MASTER",
)
P.put("front_knob", "front.phones_level", F(344.8, 26.4), "front", "Headphones level", face="front", label="HEADPHONES LEVEL")
P.put("jack_35", "front.phones_35", F(366.7, 26.5), "front", "Headphones 3.5 mm", face="front")
P.put("jack_635", "front.phones_635", F(384.6, 26.5), "front", "Headphones 6.35 mm", face="front")
P.put("dc_socket", "rear.dc", B(45.75, 27.4), "rear", "DC input", face="rear", label="DC INPUT", sublabel="6V/1.5A")
P.put("power_button", "rear.power", B(60, 26.2), "rear", "Power", face="rear", label="POWER", sublabel="ON OFF")
P.put("usb_b", "rear.usb", B(76.6, 27.25), "rear", "USB", face="rear", label="USB")
P.put(
    "jack_635",
    "rear.master_trs_r",
    B(100, 26),
    "rear",
    "Master out balanced, right",
    face="rear",
    label="RIGHT",
    group_label="MASTER OUT (BALANCED)",
)
P.put(
    "jack_635",
    "rear.master_trs_l",
    B(118, 26),
    "rear",
    "Master out balanced, left",
    face="rear",
    label="LEFT",
    group_label="MASTER OUT (BALANCED)",
)
for id, q, t, name, lab, grp, red in (
    ("master_rca_r", 140.5, 26, "Master out, right", "RIGHT", "MASTER OUT", 1),
    ("master_rca_l", 155, 26, "Master out, left", "LEFT", "MASTER OUT", 0),
    ("in2_r", 214.7, 26, "Input 2, right (3)", "RIGHT", "INPUT 2", 1),
    ("in2_l", 229.9, 26, "Input 2, left (4)", "LEFT", "INPUT 2", 0),
    ("in1_r", 290.9, 25.8, "Input 1, right (1)", "RIGHT", "INPUT 1", 1),
    ("in1_l", 304.9, 25.8, "Input 1, left (2)", "LEFT", "INPUT 1", 0),
):
    P.put(
        "rca",
        f"rear.{id}",
        B(q, t),
        "rear",
        name,
        face="rear",
        label=lab,
        group_label=grp,
        style="rca_red" if red else "rca_white",
    )
P.put("slide_switch", "rear.phono2", B(244.8, 27.7), "rear", "Input 2: line / phono", face="rear", label="LINE PHONO")
P.put("slide_switch", "rear.phono1", B(275.1, 27.7), "rear", "Input 1: phono / line", face="rear", label="PHONO LINE")
P.put("slide_switch", "rear.thru", B(327.6, 27.7), "rear", "Input 1: PC / thru", face="rear", label="PC THRU")
P.put("ground_screw", "rear.ground", B(260.3, 25.8), "rear", "Ground", face="rear", label="GROUND")
P.put("jack_35", "rear.aux", B(350.2, 26.1), "rear", "Aux in", face="rear", label="AUX INPUT")
P.put("trim_knob", "rear.gain", B(366.4, 26), "rear", "Input 1 gain", face="rear", label="INPUT 1 GAIN")
P.put("lock_slot", "rear.lock", B(390.8, 22.7), "rear", "Security slot", face="rear")

# ---- printing: top -------------------------------------------------------------------------------------------------------
WHITE, FIELD, DARK = "#e6e6e6", "#7d8287", "#17171a"
Q = lambda x0, y0, x1, y1: [round(X0(x0), 2), round(Y0(y0), 2), round(X0(x1), 2), round(Y0(y1), 2)]
pt = lambda x, y: [round(X0(x), 2), round(Y0(y), 2)]


def stroke(pts, mm=0.55, color=WHITE, face="top", src="TOP"):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print("printed_path", [min(xs), min(ys), max(xs), max(ys)], src, face=face, points=pts, line_mm=mm, color=color)


def solid_(pts, what, color, **k):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_icon",
        [min(xs), min(ys), max(xs), max(ys)],
        "TOP",
        icon=what,
        outline=[[round(a, 2), round(b, 2)] for a, b in pts],
        color=color,
        **k,
    )


def round_poly(pts, r, tight=(), r2=1.0):  # corners of a drawn outline rounded
    out, n = [], len(pts)
    for i, (x, y) in enumerate(pts):
        a, b = pts[i - 1], pts[(i + 1) % n]
        da, db = math.dist(a, (x, y)), math.dist(b, (x, y))
        k = min(r2 if i in tight else r, da / 2, db / 2)
        p, q = [x + (a[0] - x) * k / da, y + (a[1] - y) * k / da], [x + (b[0] - x) * k / db, y + (b[1] - y) * k / db]
        out += [
            [(1 - t) ** 2 * p[0] + 2 * t * (1 - t) * x + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * y + t * t * q[1]]
            for t in (0, 0.25, 0.5, 0.75, 1)
        ]
    return out


ringed = lambda x, y, r=1.35, dot=False: (
    P.print(
        "printed_arc",
        [x - r, y - r, x + r, y + r],
        "TOP",
        centre=[round(x, 2), round(y, 2)],
        r_outer=r,
        w_centre=0.45,
        w_ends=0.45,
        arcs=[dict(a0=0, a1=360, w0=0.45, w1=0.45)],
        color=WHITE,
    ),
    dot
    and P.print(
        "printed_dots", [x - 0.5, y - 0.5, x + 0.5, y + 0.5], "TOP", points=[[round(x, 2), round(y, 2)]], dot_mm=1.0, color=WHITE
    ),
)
mix = [(151.8, 16.9), (182.2, 16.9), (182.2, 59), (187.2, 64), (187.2, 159.4), (151.8, 159.4)]
for right in (False, True):
    m = (lambda x: X0(409.8 - x)) if right else X0
    solid_(round_poly([[m(x), Y0(y)] for x, y in mix], 4, (2, 3)), "mixer field, filled", FIELD, note="print this field first")
dk = lambda x, right: x + 219.9 if right else x
for right in (False, True):
    g = lambda x: X0(dk(x, right))
    e = (262.8, 367) if right else (42.8, 147)
    solid_(
        round_poly(
            [
                [X0(e[0]), Y0(94)],
                [g(84.9), Y0(94)],
                [g(88.2), Y0(90.5)],
                [g(101.6), Y0(90.5)],
                [g(104.6), Y0(94)],
                [X0(e[1]), Y0(94)],
                [X0(e[1]), Y0(107.7)],
                [X0(e[0]), Y0(107.7)],
            ],
            4,
        ),
        "sampler field, filled",
        "#8f9498",
        note="print this field first",
    )
    side = [q for q in WORDS if (q["box"][0] > 205) == right]
    for dy, names, row in (
        (0.0, ("IN", "OUT", "ON", "DELETE"), 54.2),
        (18.55, ("1", "2", "3", "4"), 72.7),
    ):  # the frame is open at its words
        gaps = [
            next(
                ((q["box"][0] - 0.9 - X0(219.9 if right else 0) + X0(0)), (q["box"][2] + 0.9 - X0(219.9 if right else 0) + X0(0)))
                for q in side
                if q["text"] == n and abs(q["box"][1] - row) < 0.5
            )
            for n in names
        ]
        gaps = [[205 + (v - 205) / 0.99463 for v in g_] for g_ in gaps]
        x0, x1, y0, y1, r = 43.1, 146.9, 56.8 + dy, 70.2 + dy, 5.0
        if right:
            x0, x1 = 263 - 219.9, 366.9 - 219.9
        seg = [
            [[x0 + r, y0], [gaps[0][0], y0]],
            [[gaps[0][1], y0], [gaps[1][0], y0]],
            [[gaps[1][1], y0], [86.8, y0], [90.0, y0 - 3.4], [99.4, y0 - 3.4], [102.7, y0], [gaps[2][0], y0]],
            [[gaps[2][1], y0], [gaps[3][0], y0]],
            [[gaps[3][1], y0], [x1 - r, y0]],
        ]
        a = (
            arc(x0 + r, y0 + r, r, 270, 180)
            + arc(x0 + r, y1 - r, r, 180, 90)
            + arc(x1 - r, y1 - r, r, 90, 0)
            + arc(x1 - r, y0 + r, r, 0, -90)
        )
        for s_ in seg + [a]:
            stroke([[round(g(x), 2), round(Y0(y), 2)] for x, y in s_ if s_], 0.6)
    for q in WORDS:  # dark notch round each number at the upper edge of the sampler field
        if q["text"] in "1234" and 90 < q["box"][1] < 92 and (q["box"][0] > 205) == right:
            c_ = (q["box"][0] + q["box"][2]) / 2
            solid_([[c_ - 2.6, 93.3], [c_ + 2.6, 93.3], [c_ + 1.7, 95.2], [c_ - 1.7, 95.2]], "notch in the field", "#2a2b2d")
    kx = [T[f'{"R" if right else "L"}_fx{i}'].x for i in (1, 2, 3, 4)]
    for a_, b_ in zip(kx, kx[1:]):
        stroke([[round(float(a_) + 7.9, 2), 42.75], [round(float(b_) - 7.9, 2), 42.75]], 0.5)
    # pitch scale
    c0, c1 = ((378.5, 383.4), (386, 391.2)) if right else ((18.7, 24.2), (26.7, 31.4))
    rows = []
    for i in range(31):
        yy, k_ = Y0(66.5 + 1.525 * i), min(i, 30 - i)
        rows += [
            [round(X0(c0[0] + (1.3, 0.8, 0)[min(k_, 2)]), 2), round(yy, 2), round(X0(c0[1]), 2), round(yy, 2)],
            [round(X0(c1[0]), 2), round(yy, 2), round(X0(c1[1] - (1.4, 0.6, 0)[min(k_, 2)]), 2), round(yy, 2)],
        ]
    P.print(
        "printed_lines",
        Q(c0[0], 66.5, c1[1], 112.25),
        "TOP",
        points=rows,
        line_mm=0.45,
        color="#5e6062",
        note="dim grey lines, half hidden by the cap",
    )
    stroke([pt(372, 88.8), pt(375, 88.8)] if right else [pt(34.6, 89.3), pt(37.9, 89.3)], 0.5)
    for sign, bx in (
        ("−", (383.1, 57.6, 386.8, 61.2) if right else (23, 57.7, 26.7, 61.4)),
        ("+", (383.1, 117, 386.8, 120.7) if right else (23, 117.3, 26.7, 121)),
    ):
        r_ = Q(*bx)
        P.print("printed_box", r_, "TOP", color=WHITE, corner_r=0.7)
        cx_, cy_ = (r_[0] + r_[2]) / 2, (r_[1] + r_[3]) / 2
        stroke([[cx_ - 1.05, cy_], [cx_ + 1.05, cy_]], 0.5, DARK)
        if sign == "+":
            stroke([[cx_, cy_ - 1.05], [cx_, cy_ + 1.05]], 0.5, DARK)
    for bx in (
        ((374.6, 140.9, 395.3, 147.9), (347.3, 126.1, 362, 130.7), (269.4, 125.9, 281.4, 130), (270.4, 144.4, 280.6, 148.6))
        if right
        else ((14.7, 140.9, 35.4, 147.9), (48.2, 126.1, 62.8, 130.7), (128.5, 125.9, 140.7, 130), (129.5, 144.4, 139.7, 148.6))
    ):
        stroke(
            round_poly([pt(bx[0], bx[1]), pt(bx[2], bx[1]), pt(bx[2], bx[3]), pt(bx[0], bx[3])], 0.9)
            + [round_poly([pt(bx[0], bx[1]), pt(bx[2], bx[1]), pt(bx[2], bx[3]), pt(bx[0], bx[3])], 0.9)[0]],
            0.45,
        )
    for a_, b_ in (((308.9, 317.2), (325.7, 330.4)) if right else ((79.7, 84.4), (92.7, 101.3))):
        stroke([pt(a_, 120.5), pt(b_, 120.5)], 0.5)
    for bx in (
        ((248.7, 110.2, 255.7, 114.6), (248.7, 139.5, 255.7, 143.9), (252.7, 172.7, 264.6, 177))
        if right
        else ((154.3, 110.2, 161.4, 114.6), (154.3, 139.5, 161.4, 143.9), (145, 172.7, 157, 177))
    ):
        c_ = round_poly([pt(bx[0], bx[1]), pt(bx[2], bx[1]), pt(bx[2], bx[3]), pt(bx[0], bx[3])], 0.9)
        stroke(c_ + [c_[0]], 0.45)
    xk = 253.1 if right else 156.9
    stroke([pt(xk, 96.8), pt(xk, 110)], 0.45)
    stroke([pt(xk, 124.8), pt(xk, 139.3)], 0.45)
    stroke([pt(242.7, 174.9), pt(252.7, 174.9)] if right else [pt(157, 174.9), pt(167.5, 174.9)], 0.45)
    t0, t1 = ((230.8, 238.4), (242.7, 250.2)) if right else ((159.9, 167.5), (171.8, 179.4))
    P.print(
        "printed_lines",
        Q(t0[0], 174.9, t1[1], 220.5),
        "TOP",
        points=[[*pt(a_, 174.9 + 3.8 * i), *pt(b_, 174.9 + 3.8 * i)] for i in (0,) for a_, b_ in (t0, t1)],
        line_mm=0.5,
        color=WHITE,
    )
    P.print(
        "printed_lines",
        Q(t0[0], 178.7, t1[1], 220.5),
        "TOP",
        points=[[*pt(a_, 174.9 + 3.8 * i), *pt(b_, 174.9 + 3.8 * i)] for i in range(1, 13) for a_, b_ in (t0, t1)],
        line_mm=0.45,
        color="#7c7d80",
    )
    for n in ("hi", "mid", "low"):
        q = T[f'{"R" if right else "L"}_{n}_recess']
        cx, cy = float(q.x), float(q.y)
        P.print(
            "printed_ticks",
            [cx - 11.8, cy - 11.8, cx + 11.8, cy + 11.8],
            "TOP",
            centre=[round(cx, 2), round(cy, 2)],
            r0=9.5,
            r1=11.6,
            marks=[[0, 1.3], [148, 1.3], [212, 1.3]],
            color=WHITE,
        )
    s_ = T["shiftboxR" if right else "shiftboxL"]
    P.print("printed_box", s_.rect, "TOP", color="#d8d8da", corner_r=1.0)
    for x_, y_, dt in (
        ((344.6, 10, 0), (368.2, 10, 0), (348.4, 6.7, 1), (375.1, 6.7, 1))
        if right
        else ((41.4, 10.2, 0), (65, 10.2, 0), (34.5, 6.8, 1), (49.3, 6.9, 1))
    ):
        ringed(X0(x_), Y0(y_), 1.35, dt)
for x_, y_, dt in ((198.3, 74.5, 0), (189.8, 131.1, 1), (200.3, 144.7, 0), (209.7, 144.7, 1)):
    ringed(X0(x_), Y0(y_), 1.4, dt)
cx, cy = pt(220.1, 131)
P.print("printed_dots", [cx - 1.5, cy - 1.5, cx + 1.5, cy + 1.5], "TOP", points=[[cx, cy]], dot_mm=3.0, color=WHITE)
solid_([[cx - 0.55, cy - 0.85], [cx + 0.95, cy], [cx - 0.55, cy + 0.85]], "play sign, dark in a white disc", DARK)
P.print("printed_box", Q(218.2, 136.5, 222.4, 140.3), "TOP", color=WHITE, corner_r=0.8)
P.print("printed_text", Q(218.9, 137.1, 221.7, 139.7), "TOP", text="FX", size_mm=2.6, color=DARK)
stroke([pt(200.9, 114), pt(209, 114)], 0.5)
c_ = round_poly([pt(135.2, 255), pt(145.5, 255), pt(145.5, 259), pt(135.2, 259)], 0.9)
stroke(c_ + [c_[0]], 0.45)
P.print(
    "printed_lines",
    Q(183, 245.6, 228.5, 265.2),
    "TOP",
    points=[[*pt(183 + 3.5 * i, 247.5 if i in (0, 13) else 245.6), *pt(183 + 3.5 * i, 253.1)] for i in range(14)]
    + [[*pt(183 + 3.5 * i, 257.7), *pt(183 + 3.5 * i, 263.8 if i in (0, 13) else 265.2)] for i in range(14)],
    line_mm=0.5,
    color=WHITE,
)
BIG = {"A/C": 5, "B/D": 5}
for q in WORDS:
    t, b = q["text"], [round(v, 2) for v in q["box"]]
    if t == "TAP" or t == "CUE" and b[1] > 200:
        s_ = "deck_left" if b[0] < 205 else "deck_right"
        P.text(t, b, "TOP", on=f"{s_}.{t.lower()}", color="#f3dcb8" if t == "TAP" else "#ffb0b8")
        continue
    P.text(t, b, "TOP", color="#2a2a2c" if t == "SHIFT" else WHITE)
for s_, x in (("deck_left", float(T["L_play"].x)), ("deck_right", float(T["R_play"].x))):  # play sign: a bar and a triangle
    y = 260.6
    [
        solid_(p, "play sign: " + n, GREEN, on=f"{s_}.play")
        for n, p in (
            ("bar", [[x - 3.6, y - 2.1], [x - 2.4, y - 2.1], [x - 2.4, y + 2.1], [x - 3.6, y + 2.1]]),
            ("triangle", [[x - 1.6, y - 2.2], [x + 3.2, y], [x - 1.6, y + 2.2]]),
        )
    ]
LEN = dict(level=0.25)
for t, *b, c in (
    ("INPUT1", 155.4, 6.6, 163.7, 8.2, WHITE),
    ("PEAK", 175.0, 6.6, 181.8, 8.2, WHITE),
    ("THRU", 155.6, 11.1, 163.6, 12.7, "#4a4a4e"),
):
    P.text(t, b, "TOP", color=c, note="lit sign behind the black window", **LEN)
stroke_l = dict(line_mm=0.45, color=WHITE, **LEN)
P.print("printed_path", [165.8, 7.4, 173.0, 7.5], "TOP", points=[[165.8, 7.45], [173.0, 7.45]], **stroke_l)
P.print(
    "printed_dots",
    [177.4, 10.9, 230.6, 13],
    "TOP",
    points=[[178.5, 11.95], [230.5, 11.95]],
    dot_mm=2.0,
    color="#5a5a5f",
    note="two dot lights, off",
    **LEN,
)
P.print(
    "printed_icon",
    [228.4, 5.9, 232.5, 8.9],
    "TOP",
    icon="microphone with its cable",
    outline=[[228.4, 6.6], [229.4, 5.9], [230.4, 6.9], [231.2, 8.1], [230.7, 8.5], [229.4, 7.8]],
    color=WHITE,
    **LEN,
)
P.brand([193, 7.0, 217, 12.6], "TOP", "maker lettering behind the window, glows blue")


# ---- printing: front and rear --------------------------------------------------------------------------------------------
def fs(t, x0, x1, t0, t1, color="#d2d2d4", src="FRONT"):
    P.text(t, [x0, round(h - t1, 2), x1, round(h - t0, 2)], src, face="front", color=color)


def rs(t, u0, u1, t0, t1, color="#c9c9cb"):
    P.text(t, [round(410 - u1, 2), round(h - t1, 2), round(410 - u0, 2), round(h - t0, 2)], "REAR", face="rear", color=color)


for a in (
    ("MIC", 22.5, 27.4, 15, 18),
    ("MIC LEVEL", 66.2, 79.5, 15, 18),
    ("-INF", 62.5, 67, 32, 34.5),
    ("0", 79.0, 80.2, 32, 34.5),
    ("OFF", 112, 116.3, 26.5, 29.6),
    ("ON", 130, 133.6, 26.5, 29.6),
    ("CROSS FADER", 271, 289, 12.9, 16),
    ("CURVE", 275.5, 284, 16.9, 19.8),
    ("HEADPHONES", 308.4, 325.6, 10.8, 13.8),
    ("MIX", 314.5, 319.4, 14.7, 17.6),
    ("CUE", 302.5, 306.6, 18.7, 21.3),
    ("MASTER", 324.7, 333.1, 18.7, 21.3),
    ("HEADPHONES", 336.5, 353.7, 10.8, 13.8),
    ("LEVEL", 341.3, 348.8, 14.7, 17.6),
    ("-INF", 334, 338.5, 32, 34.4),
    ("0", 350.6, 351.8, 32, 34.4),
):
    fs(*a)
for dx in (0, 105.0):
    for a in (
        ("TOUCH", 147.5, 156.1, 12.9, 16),
        ("SENSITIVITY", 144.2, 159.7, 16.9, 19.8),
        ("MIN", 145, 149, 32, 34.5),
        ("MAX", 156, 160.6, 32, 34.5),
    ):
        fs(a[0], round(a[1] + dx, 2), round(a[2] + dx, 2), *a[3:])


def dial(x, t, r, face, src, n=10, a=145, long=0.9, mm=0.4, ends=True):  # broken ring with a small tick at every break
    z, st = h - t, 2 * a / n
    P.print(
        "printed_arc",
        [x - r - long, z - r - long, x + r + long, z + r + long],
        src,
        face=face,
        centre=[round(x, 2), round(z, 2)],
        r_outer=r,
        arcs=[dict(a0=round(-a + st * i + 2, 1), a1=round(-a + st * (i + 1) - 2, 1), w0=mm, w1=mm) for i in range(n)],
        color="#d2d2d4",
        note="angles from the top",
    )
    P.print(
        "printed_ticks",
        [x - r - long, z - r - long, x + r + long, z + r + long],
        src,
        face=face,
        centre=[round(x, 2), round(z, 2)],
        r0=r - 0.2,
        r1=r + long,
        marks=[[round(-a + st * i, 1), 0.35] for i in range(1, n)] + [[-a, 0.5], [a, 0.5]],
        color="#d2d2d4",
    )


for x in (73, 316.7, 344.8):
    dial(x, 26.35, 6.9, "front", "FRONT")
for x in (152.3, 257.3, 279.4):
    dial(x, 26.25, 4.8, "front", "FRONT", long=0.7)
dial(u(366.4), 26, 4.8, "rear", "REAR", long=0.7)
P.print(
    "printed_arc",
    [308, h - 26.4, 325.4, h - 17.6],
    "FRONT",
    face="front",
    centre=[316.7, round(h - 26.4, 2)],
    r_outer=8.8,
    arcs=[dict(a0=-44, a1=44, w0=0.35, w1=0.35)],
    color="#d2d2d4",
    arrow_head="at both ends",
)
stroke([[352.2, h - 26.3], [362.8, h - 26.3]], 0.4, "#d2d2d4", "front", "FRONT")
stroke([[370.5, h - 26.3], [378.8, h - 26.3]], 0.4, "#d2d2d4", "front", "FRONT")
for x, n in ((274.8, "crossing curves"), (284.2, "flat-topped curve")):
    stroke([[x - 1.1, h - 33], [x + 1.1, h - 31.2]], 0.3, "#d2d2d4", "front", "FRONT")
    stroke([[x - 1.1, h - 31.2], [x + 1.1, h - 33]], 0.3, "#d2d2d4", "front", "FRONT")
P.print(
    "printed_arc",
    [372, h - 21.5, 378.9, h - 16],
    "FRONT",
    face="front",
    centre=[375.45, round(h - 19.0, 2)],
    r_outer=3.0,
    arcs=[dict(a0=-90, a1=90, w0=0.7, w1=0.7)],
    color="#d2d2d4",
    note="headphones sign, bow",
)
[
    P.print(
        "printed_box",
        [a, h - 21.5, a + 1.7, h - 18.6],
        "FRONT",
        face="front",
        color="#d2d2d4",
        corner_r=0.4,
        note="headphones sign, ear cup",
    )
    for a in (372.0, 377.2)
]
P.print(
    "printed_icon",
    [30, h - 21.5, 34, h - 15],
    "FRONT",
    face="front",
    icon="microphone with its cable",
    outline=[[30.2, h - 15.8], [31.5, h - 15.0], [33.2, h - 17.4], [33.6, h - 19.0], [32.6, h - 18.8], [31.2, h - 17.2]],
    color="#d2d2d4",
)
P.text("DJC.4", [195.2, round(h - 28.7, 2), 216, round(h - 19.5, 2)], "FRONT", face="front", color="#d8d8da")
P.brand([196, h - 17, 214.8, h - 13.2], "FRONT", "maker lettering", face="front")
P.brand([410 - 221.7, h - 8.5, 410 - 188.8, h - 2], "REAR", "maker lettering", face="rear")
zone = lambda u0, u1, t0, t1: [round(410 - u1, 2), round(h - t1, 2), round(410 - u0, 2), round(h - t0, 2)]
for a in ((90.3, 131.6), (132.7, 163.3)):
    P.print("printed_box", zone(*a, 11.1, 34.6), "REAR", face="rear", color="#d9d9d9", corner_r=3.0)
P.print(
    "printed_dots",
    zone(94.5, 123.5, 20.5, 31.5),
    "REAR",
    face="rear",
    points=[[410 - q, h - 26] for q in (100, 118)],
    dot_mm=11.0,
    color="#070708",
    note="not a print: the round holes of the sockets in the white field",
)
P.print(
    "printed_dots",
    zone(135.5, 160, 21, 31),
    "REAR",
    face="rear",
    points=[[410 - q, h - 26] for q in (140.5, 155)],
    dot_mm=10.0,
    color="#070708",
    note="not a print: the round holes of the sockets in the white field",
)
for a in (
    ("MASTER OUT (BALANCED)", 94.8, 127.7, 12.2, 15.2),
    ("RIGHT", 96.6, 102.3, 17.4, 19.8),
    ("LEFT", 115.5, 119.8, 17.4, 19.8),
    ("MASTER OUT", 140, 156, 12.2, 15.2),
    ("RIGHT", 138, 143.7, 17.4, 19.8),
    ("LEFT", 152.7, 157, 17.4, 19.8),
):
    rs(*a, color="#2b2b2d")
for a in (
    ("DC INPUT", 40.7, 50.3, 11.5, 14),
    ("6V/1.5A", 41.3, 49.6, 14.3, 16.8),
    ("POWER", 57, 64, 12, 14.4),
    ("ON", 55.3, 58, 17.8, 20.2),
    ("OFF", 62.6, 66.2, 17.8, 20.2),
    ("USB", 74.5, 78.5, 17.8, 20.2),
    ("INPUT 2", 217.5, 227.5, 12, 15),
    ("INPUT 1", 293.3, 302.6, 12, 15),
    ("RIGHT", 212, 217.7, 17.4, 19.8),
    ("LEFT", 227.7, 232, 17.4, 19.8),
    ("RIGHT", 287.9, 293.7, 17.4, 19.8),
    ("LEFT", 302.7, 307, 17.4, 19.8),
    ("LINE", 239, 243.3, 31, 33.4),
    ("PHONO", 246.9, 253.7, 31, 33.4),
    ("PHONO", 266.7, 273.6, 31, 33.4),
    ("LINE", 277.1, 281.4, 31, 33.4),
    ("PC", 322.7, 325.1, 31, 33.4),
    ("THRU", 329.6, 334.7, 31, 33.4),
    ("GROUND", 261.9, 270.2, 18.8, 21.2),
    ("3", 209.3, 210.5, 29, 31.4),
    ("4", 234.2, 235.6, 29.1, 31.5),
    ("1", 284.6, 285.4, 29.8, 32.2),
    ("2", 309.9, 311.1, 29.8, 32.2),
    ("AUX", 347.9, 352.7, 12, 15),
    ("INPUT", 346.6, 354.1, 16.6, 19.6),
    ("INPUT 1", 361.8, 371.1, 12, 15),
    ("GAIN", 363.3, 369.3, 16.6, 19.6),
    ("MIN", 358.9, 362.8, 31.5, 34),
    ("MAX", 369.8, 374.2, 31.5, 34),
):
    rs(*a)


def frame(u0, u1, t0, t1, r, skip):
    z = [[410 - x, h - t] for x, t in rrect(u0, t0, u1, t1, r)]
    stroke([[round(a, 2), round(b, 2)] for a, b in z + z[:1]], 0.4, "#c9c9cb", "rear", "REAR")


frame(206.9, 259.8, 11.3, 34.2, 3, None)
frame(260.9, 384.6, 11.3, 34.2, 3, None)
for a, b in ((234.8, 241.9), (278.4, 286)):
    stroke([[410 - a, h - 27.8], [410 - b, h - 27.8]], 0.4, "#c9c9cb", "rear", "REAR")
P.print(
    "printed_icon",
    zone(195, 202.6, 13.6, 18.5),
    "REAR",
    face="rear",
    icon="CE mark",
    outlines=[
        [[410 - a - dx, h - 16.05 - q] for a, q in arc(197.3, 0, 2.45, 60, 300, 12) + arc(197.3, 0, 1.75, 300, 60, 12)]
        for dx in (0, 4.6)
    ],
    color="#b9b9bb",
)
P.print(
    "printed_icon",
    zone(194, 203.8, 19.5, 29.7),
    "REAR",
    face="rear",
    icon="crossed-out bin",
    outlines=[
        [[410 - 197, h - 21.8], [410 - 201, h - 21.8], [410 - 200.5, h - 27.6], [410 - 197.5, h - 27.6]],
        [[410 - 194, h - 19.6], [410 - 203.8, h - 29.5], [410 - 203.8, h - 29.7]],
        [[410 - 203.8, h - 19.6], [410 - 194, h - 29.5], [410 - 194, h - 29.7]],
    ],
    line_mm=0.35,
    color="#b9b9bb",
)
P.print("printed_box", zone(194.7, 203.3, 31.5, 33.7), "REAR", face="rear", color="#b9b9bb", corner_r=0.1)
stroke([[410 - 40.6, h - 18.4], [410 - 50.6, h - 18.4]], 0.3, "#c9c9cb", "rear", "REAR")
P.print(
    "printed_dots",
    zone(39.5, 52, 17, 20),
    "REAR",
    face="rear",
    points=[[410 - 40.7, h - 18.4], [410 - 45.6, h - 18.4], [410 - 50.4, h - 18.4]],
    dot_mm=2.6,
    color="#c9c9cb",
    note="polarity sign: minus disc, open centre ring, plus disc: plus in the middle",
)
stroke([[410 - 72, h - 14], [410 - 80.6, h - 14]], 0.35, "#c9c9cb", "rear", "REAR")
stroke([[410 - 74, h - 14], [410 - 75.6, h - 12.5], [410 - 78, h - 12.5]], 0.35, "#c9c9cb", "rear", "REAR")
stroke([[410 - 75, h - 14], [410 - 76.6, h - 15.5], [410 - 78.6, h - 15.5]], 0.35, "#c9c9cb", "rear", "REAR")
P.print(
    "printed_dots",
    zone(71.5, 79, 12, 16),
    "REAR",
    face="rear",
    points=[[410 - 72.2, h - 14], [410 - 78.2, h - 12.5], [410 - 78.8, h - 15.5]],
    dot_mm=1.1,
    color="#c9c9cb",
    note="USB sign",
)
for a, hh in ((56.5, 0.5), (64.4, 1.6)):
    P.print("printed_box", zone(a - 1.9, a + 1.9, 16.7, 17.1), "REAR", face="rear", color="#c9c9cb", corner_r=0.05)
    P.print(
        "printed_box",
        zone(a - 1.1, a + 1.1, 16.7 - hh, 16.7),
        "REAR",
        face="rear",
        color="#c9c9cb",
        corner_r=0.05,
        note="sign of the push switch",
    )
P.print(
    "printed_box",
    zone(389.8, 392.5, 29.7, 32.2),
    "REAR",
    face="rear",
    color="#c9c9cb",
    corner_r=0.2,
    note="padlock sign, body with a cut-out K; draw a plain padlock",
)
P.print(
    "printed_arc",
    zone(389.8, 392.5, 28.5, 30.5),
    "REAR",
    face="rear",
    centre=[round(410 - 391.15, 2), round(h - 29.8, 2)],
    r_outer=1.05,
    arcs=[dict(a0=-90, a1=90, w0=0.4, w1=0.4)],
    color="#c9c9cb",
)

# ---- cameras, gaps, words ------------------------------------------------------------------------------------------------
P.gaps = [
    "Left end: looked for, no straight picture; it is seen at an angle on HERO and KNOBS. The right end (B56, B30) is measured, the left is built as its mirror image.",
    "Underside: one photo at a steep angle (B30), its left half lies outside the picture or in the dark. Vents, grip and screw wells of the left half are mirrored; the two left feet are confirmed by the front and rear photos.",
    "Inside: no inside picture, exploded view, service manual or spare part of this unit was found (searched: manual sites, spare part shops, reviews, forums, auction and classified pages). Wall and sheet thickness, bearings and shafts are estimates.",
    "Depth of the holes behind sockets, switches and vents is not visible.",
    "The switch OFF / ON on the front wall has no name on the unit, and the page of the manual that would name it was not found readable.",
    "Rating plate text is not readable.",
    "The size 305 x 50 mm of our own list is wrong: the manual says 297 deep and 65 high.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller with four-deck switching: black sheet-metal top, plastic tub, two black jog wheels with spun metal plates, translucent keys lit amber and red, knobs on white rings.",
    start_from="Numark Mixtrack Pro II or American Audio VMS4.1: same class of unit, similar deck layout.",
    new_shapes=[
        "Metal top folded down over both ends, held between two plastic rims.",
        "Front and rear wall that dip below the split line in a soft curve.",
        "White sloped rings under the large and small knobs, grey collars under the mixer knobs.",
        "Jog rim with 24 raised pads.",
        "Hand grips cut into both ends from below.",
    ],
)
P.play = [
    "BEAT MULTIPLIER, FX SELECT: turn to choose, push for mode or on.",
    "FX CONTROL 1-3: effect amounts; the amber keys below switch the effects.",
    "LOOP: IN, OUT, ON, DELETE; LENGTH halves or doubles.",
    "HOT CUE 1-4 and SAMPLER 1-4: one key each.",
    "DECK SELECT: left side A or C, right side B or D.",
    "Jog: scratch on the metal plate, bend on the rim; sensitivity on the front.",
    "HIGH, MID, LOW: turn, push to kill the band.",
    "BROWSER turns through the library, LOAD puts the track on a deck.",
    "SMART FADE and X-FADER LINK: automatic fade and video fade.",
]
P.flat_file(
    "USED",
    "work/flat.json",
    note="A used unit from above, laid flat on its printed words with the lens bend taken out first; the places themselves were measured on another picture (TOP). Tall pieces lean outward on it.",
)
for k, f in (("HERO", "hero"), ("B33", "3633"), ("B26", "3626"), ("DT", "dt"), ("B30", "3630"), ("REARC", "rear15")):
    P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
