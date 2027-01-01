"""Reloop Beatpad 2 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("reloop-beatpad-2", raw=os.environ.get("RAW", "/home/user/raw/reloop-beatpad-2"), kit=KIT)
MAN = "manual/Reloop-234963_Reloop_IM.pdf"
P.source("SITE", url="https://www.reloop.com/reloop-beatpad-2", title="Maker page: size, weight, features", kind="page")
P.source("MAN", MAN, title="Quick start guide V2, 28 pages", tag="pub")
P.source("MAN5", MAN, page=5, title="Quick start guide p.5: straight-on top pictures, 1.6 times as fine as the maker page")
P.source("MAN7", MAN, page=7, title="Quick start guide p.7: front and rear panel, 2743 and 2861 px wide")
P.source("MIDI", "manual/Reloop-Beatpad2_MIDI-Map.pdf", title="MIDI map: names of all controls", tag="pub")
P.source("TOP", "reloop_234963_Reloop_TP.jpg", title="Maker page, straight-on top view with a tablet in the slot")
P.source("KORN", "korn_246441.jpg", title="Musikhaus Korn, straight-on top view without tablet")
P.source("FRM", "reloop_234963_Reloop_FR.jpg", title="Maker page, front view")
P.source("REM", "reloop_234963_Reloop_BA.jpg", title="Maker page, rear view")
P.source("CLOSE", "reloop_234963_Reloop_AB10.jpg", title="Maker page, close-up of jog wheel and keys")
P.source("MHERO", "bonedo_Reloop_Beatpad_2_1.jpg", title="Maker render, three-quarter view, 2953 px")
P.source("HERO", "bonedo_Reloop_Beatpad2_5_n.jpg", title="bonedo review, real unit, three-quarter view, 5035 px")
P.source("RTOP", "bonedo_Reloop_Beatpad2_3-2048x1204.jpg", title="bonedo review, real unit, from above")
P.source("RMIX", "bonedo_Reloop_Beatpad2_6-2048x1204.jpg", title="bonedo review, real unit, mixer knobs from above")
P.source("RFAD", "bonedo_Reloop_Beatpad2_7-2048x1204.jpg", title="bonedo review, real unit, faders from above")
P.source("RDECK", "bonedo_Reloop_Beatpad2_8-2048x1204.jpg", title="bonedo review, real unit, left deck at an angle")
P.source("RPAD", "bonedo_Reloop_Beatpad2_9-2048x1204.jpg", title="bonedo review, real unit, pads and mode keys, lights off")
P.source("RLIT", "bonedo_Reloop_Beatpad2_12-2048x1204.jpg", title="bonedo review, real unit, all lights on")
P.source("RFRONT", "bonedo_Reloop_Beatpad2_10-2048x1204.jpg", title="bonedo review, real unit, front")
P.source("RREAR", "bonedo_Reloop_Beatpad2_2-2048x1204.jpg", title="bonedo review, real unit, rear")
P.source(
    "REVIEW",
    url="https://www.bonedo.de/artikel/reloop-beatpad-2-test/",
    title="bonedo review: size, weight, jog 155 mm, pitch travel 100 mm",
    kind="page",
)
P.source("UNDER", "IMG_5902.webp", title="Used unit, underside, Long & McQuade")
P.source("UNDER2", "marktplaats_38e3739b-73d9-424f-8468-5853f7029374.jpg", title="Another used unit, underside, Marktplaats")
P.source("LEFT", "reloop_234963_Reloop_AB6.jpg", title="Maker page, low view of the left end and left front corner")
P.source("UANGLE", "IMG_5899.webp", title="Used unit, at an angle with the left end, Long & McQuade")
P.source("UFRONT", "IMG_5900.webp", title="Used unit, front, Long & McQuade")
P.source("UREAR", "IMG_5901.webp", title="Used unit, rear, Long & McQuade")


import math

# ---- scale -------------------------------------------------------------------------------------------------------------
# Places were read on the straight-on pictures laid flat so that their outline is 460 x 325 mm (x right from the left edge, y from the rear edge).
# The end walls and the front and rear lips lean: the unit is 460 mm wide at its foot and narrower above. Four pictures solved together (three of the
# real unit, one maker render; 23 case screws and the feet of the end walls, 0.2 to 0.3 mm) say how the top face lies between those walls:
S, SX, SY = (
    0.985,
    -0.02,
    -1.30,
)  # +- 0.0015; 0.2 mm; 0.4 mm: the screws alone give .984, the edge of the cover and the printed circles .987
X = lambda x: 230 + (x - 230) * S + SX
Y = lambda y: 162.5 + (y - 162.5) * S + SY
JOINT = "HERO+RFRONT+RREAR+MHERO"


def q(x, y, src="TOP", tol=0.35):
    return (
        photo(X(x), src, "middle, straight-on picture, scale from four solved pictures", tol),
        photo(Y(y), src, "middle, straight-on picture, scale from four solved pictures", tol),
    )


def sz(v, src="TOP", tol=0.25, how="width on the straight-on picture"):
    return photo(round(v * S, 2), src, how, tol)


def hh(v, tol=0.3, src="HERO", how="top edge matched at this height on the solved three-quarter picture"):
    return photo(v, src, how, tol)


WHITE, DIM, TAG, CYAN = "#e6e6e6", "#8b9298", "#8e979e", "#22a7d0"
INK = "#1a1b1d"

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D, H = pub(460, "SITE"), pub(325, "SITE"), pub(42, "SITE")
CHEEK = photo(0.7, JOINT, "lower edge of the end walls; the top face is 41.3 mm above it, 42 mm are published", 0.5)
FOOT = photo(2.3, "HERO+MHERO", "lower edge of the front wall", 0.6)
LEAN = photo(
    1.3,
    "RFRONT+RREAR",
    "outline of the end walls read every 4 mm: 1.3 mm in at the front, 0.6 mm at the rear; front and rear lip taken alike",
    0.6,
)
WF, WR = photo(321.5, "RFRONT+HERO", "front wall, the same marks met in two solved pictures", 0.3), photo(
    3.5, "RREAR", "rear wall, as deep behind the lip as the front wall", 0.8
)
P.identity = dict(
    brand="Reloop",
    model="Beatpad 2",
    maker="Global Distribution GmbH (Reloop)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2015, "REVIEW", "year of the review"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(1.5, "corner of the end walls seen from above looks sharp", 0.8),
    published=dict(
        width_mm=pub(460, "SITE"),
        depth_mm=pub(325, "SITE"),
        height_mm=pub(42, "SITE", "desk to top face; the knobs stand 15 mm higher"),
        weight_kg=pub(4.0, "SITE"),
    ),
    measured=dict(
        end_wall_bottom_above_desk_mm=CHEEK,
        width_at_top_mm=W - LEAN * 2,
        depth_at_top_mm=D - LEAN * 2,
        front_wall_y_mm=WF,
        rear_wall_y_mm=WR,
        wall_top_edge_z_mm=photo(37.6, "RFRONT", "lower edge of the lip over the front wall", 0.3),
        end_wall_w_mm=photo(5.6, "RFRONT", "width of the end wall seen from the front, at half height", 0.4),
    ),
    feet=dict(
        count=4,
        dia_mm=19.8,
        centres_mm=[[52, 80], [408, 80], [52, 241], [408, 241]],
        note="round flat rubber feet, well inside the bottom",
    ),
    engine=dict(
        body_color="#161617",
        face_color="#19191b",
        top_color="#242427",
        legend_color="#e6e6e6",
        legend_dim_color="#8b9298",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[0, 184.7], finish="fine matt texture"),
        dict(id="mixer", x=[184.7, 275.3], finish="fine matt texture"),
        dict(id="deck_right", x=[275.3, 460], finish="fine matt texture"),
    ],
    seams=[],
)
P.materials = [
    dict(part="shell with end walls", material="ABS (est)", finish="satin black, smooth", color="#161617", src="HERO"),
    dict(
        part="top cover",
        material="plastic or painted metal, not told apart",
        finish="matt black with a fine sparkle",
        color="#242427",
        src="CLOSE",
    ),
    dict(
        part="bottom tray",
        material="sheet steel, painted (est; the review names metal and plastic)",
        finish="satin black",
        color="#1c1c1d",
        src="UNDER",
    ),
    dict(
        part="jog rim",
        material="translucent plastic, smoke grey",
        finish="satin; glows in colour from inside",
        color="#4a4b4e",
        src="CLOSE",
    ),
]
P.specs = dict(
    power="mains adapter 12 V DC, 1.5 A on the rating label, 2.5 A printed beside the socket",
    weight_kg=4.0,
    jog="touch, 155 mm",
    pads="16, velocity sensitive, RGB",
    software="djay on iPad, iPhone, Android tablet, Mac and PC",
    tablet_slot="243 x 13 mm",
)
P.io = [
    dict(panel="rear", what="AUX in, RCA pair, phono or line", count=1),
    dict(panel="rear", what="ground post", count=1),
    dict(panel="rear", what="MASTER unbalanced out, RCA pair", count=1),
    dict(panel="rear", what="MASTER balanced out, XLR male", count=2),
    dict(panel="rear", what="iOS connection, 9-pin mini DIN", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC in 12 V", count=1),
    dict(panel="front", what="MIC in, 6.35 mm jack", count=1),
    dict(panel="front", what="PHONES, 3.5 mm and 6.35 mm jack", count=2),
]
P.check("pitch scale, first to last line, against the 100 mm pitch travel in the review", 101.18 * S, 100, "REVIEW", 1.5)
P.check("tablet slot opening, length, against the published 243 mm", 248.7 * S, 243, "SITE", 1.5)
P.check("jog rim, largest width on two solved pictures, against 155 mm in the review", 153.6, 155, "REVIEW", 1.5)
P.check(
    "top face above the lower edge of the end walls plus the gap below them, against the height", 41.32 + 0.7, 42, "SITE", 1.0
)

# ---- chassis pieces -------------------------------------------------------------------------------------------------------
_h = float(H - CHEEK)
OUT = [[-230, 0], [-228.7, 33.4], [-228.4, 35.3], [-227.9, 37.1], [-226.7, 38.7], [-225.2, 40.0], [-223.0, 40.9], [-219.7, _h]]
INN = [[-224.4, -5], [-223.1, 33.0], [-222.2, 35.4], [-219.8, 36.9]]
wrap = lambda half: half + [[-a, b] for a, b in reversed(half)]
P.part(
    "case_shell",
    "Case shell: both end walls and the frame round the top",
    "chassis",
    dict(w=W, d=D, h=H - CHEEK),
    dims=dict(
        end_wall_lean=LEAN,
        end_wall_w=photo(5.6, "RFRONT", "seen from the front", 0.4),
        top_edge_radius=photo(9, "RFRONT", "both long upper edges of the ends are rounded", 1),
        lip_h=photo(4.4, "RFRONT", "bright lip above the front wall", 0.3),
        inner_corner_r=photo(3.5, "RFRONT", "inner corner of the lip", 0.8),
        pocket_w=sz(446.0),
        pocket_d=sz(318.5),
        pocket_depth=est(2.0, "as deep as the cover is thick", 0.8),
        end_wall_bottom_r=photo(1.0, "RFRONT+MHERO", "corners of the lower edge", 0.5),
        wall_thickness=photo(2.4, "UNDER", "light edge of the end wall seen from below", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="a bridge: front outline pulled along the depth, front and rear lip lean like the ends; hollow from front to rear; pocket for the top cover. Heights from its own lower edge, 0.7 mm above the desk",
        c="photo",
        src="RFRONT",
        tol=0.4,
        solids=[
            dict(
                pts=wrap(OUT),
                d=325,
                within=dict(side=[[-162.5, 0], [-161.3, 40.3], [-160.5, _h], [160.5, _h], [161.3, 40.3], [162.5, 0]], w=470),
            ),
            dict(pts=wrap(INN), d=400, cut=True),
            dict(box=[439.3, 313.7, 9], r=2.9, at=[-0.36, -0.76, _h - 2.0], cut=True),
            dict(box=[425, 300, 20], r=3, at=[-0.36, -0.76, 30], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#161617",
    finish="satin black, smooth",
    detail=[
        "Seen from the front it is a bridge: two end walls 5.6 mm wide and a 4.4 mm lip joined by round corners; the front and rear wall sit 2.5 to 3 mm behind it.",
        "The end walls reach 1.6 mm lower than the front and rear wall.",
        "The sides lean in by about 1.3 mm from foot to top, hardly to be seen.",
        "Long upper edge of both ends rounded, radius about 9 mm.",
        "Each end carries raised maker lettering in a frame: blank zone, see side_badge.",
    ],
    refs=[
        ("RFRONT", "front of the end walls, lip and round corners"),
        ("HERO", "front right corner and right end wall"),
        ("MHERO", "step between end wall and front wall at the foot"),
        ("RREAR", "the same from behind"),
        ("UNDER", "thickness of the end walls, bent in at the corners"),
        ("LEFT", "left end wall, its front edge and its foot"),
        ("UANGLE", "left end"),
    ],
    build=[
        "Front outline pulled along the depth, sides leaning 1.3 mm.",
        "Hollow it from front to rear with the inner outline.",
        "Cut the pocket for the top cover.",
        "Round the lower corners of the end walls 1 mm.",
    ],
    unknown=["inner ribs", "how the shell is fixed to the tray"],
)
TW, TD = sz(444.3, tol=0.5), sz(316.9, tol=0.5)
P.part(
    "top_cover",
    "Top cover",
    "plate",
    dict(
        w=TW, d=TD, h=est(2.0, "usual sheet of a moulded cover", 0.8), corner_r=photo(2.5, "RTOP", "corner of the thin gap", 0.5)
    ),
    dims=dict(
        gap_w=photo(0.8, "RTOP", "dark gap round it", 0.2),
        frame_left=photo(10.4, "TOP+HERO", "from the foot of the end wall to the cover", 0.5),
        frame_front=photo(7.2, "TOP", "from the foot of the front lip to the cover", 0.5),
    ),
    look=dict(type="plate"),
    material="plastic or painted metal, not told apart",
    colour="#242427",
    finish="matt black, fine texture with a slight sparkle",
    detail=[
        "One plate from end to end; the fields are only printed lines.",
        "Every key opening has a black bevelled rim about 1.3 mm wide.",
    ],
    refs=[
        ("TOP", "outline and every opening"),
        ("RTOP", "real unit from above"),
        ("CLOSE", "texture and gap at the front edge"),
        ("HERO", "gap and frame at the corner"),
    ],
    build=["Flat plate, corners 2.5 mm.", "Cut one opening for every control from assembly.json."],
    unknown=["true thickness", "material"],
)
P.part(
    "slot_panel",
    "Gloss panel round the tablet slot",
    "plate",
    dict(w=sz(377.4), d=sz(27.6), h=est(1.2, "thin insert, level with the cover", 0.6), corner_r=sz(4.5, tol=0.5)),
    dims=dict(),
    look=dict(type="plate"),
    material="plastic",
    colour="#0c0c10",
    finish="gloss black",
    detail=[
        "It lies level with the cover; only a fine line shows its edge.",
        "Eight short white dashes at both ends of the slot.",
        "Maker mark on the left, software partner mark on the right: blank zones.",
    ],
    refs=[("KORN", "panel without a tablet"), ("RTOP", "gloss field on the real unit"), ("HERO", "fine edge line")],
    build=["Flat gloss plate, round corners.", "Cut the slot."],
    unknown=["whether it is a piece of its own or gloss paint"],
)
SLW, SLD = sz(248.7, "KORN", 0.5), sz(14.9, "KORN", 0.5)
P.part(
    "slot_tray",
    "Tablet slot",
    "other",
    dict(w=SLW, d=SLD, h=est(16, "the floor is hidden in every picture; more than 10 mm deep on the three-quarter picture", 5)),
    dims=dict(
        opening_w=SLW,
        opening_d=SLD,
        opening_corner_r=photo(7.0, "HERO", "rear corners are quarter circles, front corners nearly sharp", 2),
        clear_w=pub(243, "SITE"),
        clear_d=pub(13, "SITE"),
    ),
    profile=dict(
        kind="solids",
        what="open trough, heights from its floor",
        c="est",
        src="HERO",
        tol=5,
        solids=[
            dict(box=[float(SLW) + 3, float(SLD) + 3, 15.2], r=7.5),
            dict(box=[float(SLW), float(SLD), 20], r=7.0, at=[0, 0, 1.5], cut=True),
        ],
    ),
    look=dict(type="recess"),
    material="black plastic",
    colour="#08080a",
    finish="gloss, inner end walls curved",
    detail=["Holds a tablet upright; clear space 243 x 13 mm.", "Two rubber pads on the rear wall."],
    refs=[("KORN", "slot from above"), ("HERO", "rear wall, curved ends and rubber pads"), ("SITE", "published clear size")],
    build=["Trough with round rear corners.", "Rubber pads on the rear wall."],
    unknown=["depth of the floor"],
)
P.part(
    "slot_rubber",
    "Rubber pad in the tablet slot",
    "other",
    dict(w=sz(28.2, "RTOP", 0.5), d=photo(1.2, "HERO", "step at its end", 0.5), h=est(13, "runs down out of sight", 5)),
    look=dict(type="rubber_pad"),
    dims=dict(),
    material="rubber",
    colour="#3a3a3c",
    finish="matt dark grey",
    refs=[("RTOP", "two grey pads"), ("HERO", "pads on the rear wall")],
    build=["Thin block on the rear wall of the slot."],
    unknown=["lower end"],
)
P.part(
    "cover_screw",
    "Top cover screw",
    "screw",
    dict(dia=photo(5.6, "HERO", "head inside its hole", 0.3), h=est(1.4, "low head", 0.4)),
    dims=dict(opening_dia=sz(6.5, "RMIX", 0.3), socket_dia=photo(2.6, "HERO", "star-shaped socket", 0.3)),
    profile=dict(
        kind="solids",
        what="low domed head with a star socket",
        c="photo",
        src="HERO",
        tol=0.3,
        solids=[
            dict(rz=[[0, 0], [2.8, 0], [2.8, 0.8], [2.3, 1.2], [1.6, 1.4], [0, 1.4]]),
            dict(cyl=[2.6, 1.2], at=[0, 0, 0.6], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1c",
    finish="black, glossy",
    detail=["23 of them; each sits in a round hole 6.4 mm wide, its top about 0.4 mm below the cover."],
    refs=[("CLOSE", "two screws close up"), ("HERO", "23 screws"), ("RFAD", "from above")],
    build=["Low domed head, star socket.", "Hole 6.4 mm in the cover."],
    unknown=["thread"],
)

# bottom tray: floor, front wall and rear wall
TX0, TX1 = 7.0, 453.0
trayw = 446.0
WELL = [
    (13, 24.6),
    (178.3, 13.4),
    (13.1, 174.8),
    (75.6, 183.8),
    (171.2, 156.3),
    (146.3, 212.6),
    (75.6, 241.9),
    (134.4, 241.7),
    (167.5, 277),
    (12.8, 311.6),
    (178.3, 311),
    (321.5, 21.6),
    (447.9, 24.7),
    (291, 156.3),
    (327.7, 183.8),
    (386.3, 183.8),
    (447.9, 174.8),
    (327.7, 241.8),
    (386.3, 242),
    (294, 277),
    (284.3, 311.1),
    (447.9, 311.5),
]
HOLES = [
    (57.4, 21.4),
    (101.7, 23.8),
    (26.6, 55.6),
    (28.6, 281.3),
    (76, 281.3),
    (59.7, 310.4),
    (227.1, 22.1),
    (341, 21.7),
    (415.2, 16.4),
    (339, 105.7),
    (435, 105.4),
    (385.2, 281.2),
    (432.8, 281.2),
    (403.8, 310.4),
    (417.4, 309.6),
]
rel = lambda pts: [(round(x - 230, 2), round(y - 162.5, 2)) for x, y in pts]
band = lambda x0, x1, y0, y1: [
    [round(x0 - 230, 2), round(y0 - 162.5, 2)],
    [round(x1 - 230, 2), round(y0 - 162.5, 2)],
    [round(x1 - 230, 2), round(y1 - 162.5, 2)],
    [round(x0 - 230, 2), round(y1 - 162.5, 2)],
]


def pill(x0, x1, y0, y1, ends, r=5.0):  # a pressed band with its round corners
    a, b, c, e = x0 - 230, x1 - 230, y0 - 162.5, y1 - 162.5
    arc = lambda cx, cy, t0: [
        [round(cx + r * math.cos(math.radians(t0 + 15 * i)), 2), round(cy + r * math.sin(math.radians(t0 + 15 * i)), 2)]
        for i in range(7)
    ]
    low = [[b, e], [a, e]] if ends == "top" else arc(b - r, e - r, 0) + arc(a + r, e - r, 90)
    return arc(a + r, c + r, 180) + arc(b - r, c + r, 270) + [[round(p, 2), round(q, 2)] for p, q in low]


dish = lambda a: 7.25 if abs(a) < 210 else 5.8  # the six at the ends run into the end wall, so they are cut smaller here
UB = "read on the straight photo of the underside, laid flat on the feet of the end walls"
P.part(
    "bottom_tray",
    "Bottom tray with front and rear wall",
    "panel",
    dict(
        w=photo(446.0, "RFRONT", "between the end walls", 0.8),
        d=WF - WR,
        h=photo(35.2, "RFRONT", "from its lower edge up to the lip", 0.5),
    ),
    dims=dict(
        sheet=est(1.0, "usual steel sheet", 0.3),
        well_dia=photo(14.5, "UNDER", "outer edge of the dished screw places", 0.8),
        well_floor_dia=photo(9.0, "UNDER", "flat floor", 0.6),
        well_depth=est(3.0, "deep shade in the photo", 1),
        rib_w_y=photo(15.4, "UNDER", "bands along the depth, width", 0.5),
        rib_w_x=photo(12.3, "UNDER", "bands along the width, width", 0.5),
        rib_step=est(0.5, "fine shade line", 0.3),
        hole_dia=photo(2.8, "UNDER", "small plain holes", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="open box without ends: floor with 22 dished screw places, pressed bands and 15 small holes, front and rear wall. Heights from its own lower face",
        c="photo",
        src="UNDER",
        tol=0.8,
        solids=[dict(xy=band(7, 453, 3.5, 321.5), h=1.0)]
        + [dict(cyl=[2 * dish(a), 2], at=[a, b, -0.5], cut=True) for a, b in rel(WELL)]
        + [
            dict(
                rz=[[0, 3.0], [4.5, 3.0], [dish(a) - 0.1, 0], [dish(a) + 0.1, 0], [dish(a) + 0.1, 1.0], [5.4, 4.0], [0, 4.0]],
                at=[a, b, 0],
            )
            for a, b in rel(WELL)
        ]
        + [dict(cyl=[2.8, 3], at=[a, b, -0.5], cut=True) for a, b in rel(HOLES)]
        + [
            dict(xy=q, h=0.35, at=[0, 0, -0.3])
            for q in [
                pill(92.6, 108.2, 33, 114.5, "top"),
                pill(223.8, 238.6, 33, 114.5, "top"),
                pill(353.8, 369.2, 33, 114.5, "top"),
                pill(52.6, 409.6, 114.5, 126.9, "ends"),
                band(92.6, 108.2, 126.9, 288.6),
                band(223.8, 238.6, 126.9, 288.6),
                band(353.8, 369.2, 126.9, 288.6),
                pill(52.4, 409.4, 288.6, 300.5, "ends"),
            ]
        ]
        + [dict(box=[446, 1.0, 35.2], r=0.1, at=[0, 158.5, 0]), dict(box=[446, 1.0, 35.2], r=0.1, at=[0, -158.5, 0])],
    ),
    look=dict(type="plate"),
    material="sheet steel, painted (est)",
    colour="#1c1c1d",
    finish="satin black",
    detail=[
        "Front and rear wall are upright and carry all sockets.",
        "22 dished screw places, each with a cross-head screw.",
        "Three pressed bands along the depth and two along the width, ends rounded; their step is very low.",
        "White rating plate and white caution plate behind the middle line.",
        "Vents: none.",
    ],
    refs=[
        ("UNDER", "whole underside"),
        ("UNDER2", "pressed bands, dished screw places and edges"),
        ("RFRONT", "front wall"),
        ("RREAR", "rear wall"),
    ],
    build=["Floor with the dished screw places and small holes.", "Bands 0.3 mm lower.", "Front and rear wall 1 mm sheet."],
    unknown=["whether the walls and the floor are one sheet or two", "depth of the screw places"],
)
P.part(
    "foot",
    "Rubber foot, round",
    "foot",
    dict(dia=photo(19.8, "UNDER", "sole, mean of four", 0.5), h=FOOT),
    dims=dict(height_from_photo=photo(3.8, "UNDER", "the sole is shifted 1.1 mm against its base", 1.2)),
    profile=dict(
        kind="revolve", rz=[[0, 0], [9.6, 0], [9.9, 0.3], [9.9, 2.3], [0, 2.3]], base="desk", c="photo", src="UNDER", tol=0.6
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#111112",
    finish="matt",
    detail=["Flat round disc, no screw and no hollow."],
    refs=[("UNDER", "four feet"), ("UNDER2", "four feet; one has slipped and shows that they are only glued on")],
    build=["Flat disc with a small edge."],
    unknown=["exact height: 2.3 mm from the published height, 3.8 +- 1.2 mm from the photo"],
)
P.part(
    "tray_screw",
    "Bottom screw",
    "screw",
    dict(dia=photo(6.0, "UNDER", "head", 0.6), h=est(1.8, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=est(3.0, "cross recess", 0.5)),
    material="steel",
    colour="#1b1b1c",
    finish="black",
    refs=[("UNDER", "22 cross-head screws"), ("UNDER2", "the same 22 screws")],
    build=["Pan head with a cross recess, on the floor of the dished place."],
    unknown=["thread"],
)
P.part(
    "label_rating",
    "Rating plate",
    "label",
    dict(
        w=photo(72.6, "UNDER", UB, 0.8),
        d=photo(42.6, "UNDER", UB, 0.8),
        h=est(0.15, "sticker", 0.1),
        corner_r=est(1, "small", 0.5),
    ),
    look=dict(type="label"),
    material="sticker",
    colour="#dcdcda",
    finish="white, grey print",
    detail=[
        "Reads: company address, name, article number, DC IN 12V / 1.5A, serial number with bar code, FCC, CE and bin marks. Draw grey lines instead of the address and leave the maker mark blank."
    ],
    refs=[("UNDER", "sticker near the middle"), ("UNDER2", "the same sticker")],
    build=["Thin sticker."],
)
P.part(
    "label_caution",
    "Caution plate",
    "label",
    dict(
        w=photo(81.2, "UNDER", UB, 0.8),
        d=photo(70.9, "UNDER", UB, 0.8),
        h=est(0.15, "sticker", 0.1),
        corner_r=photo(3, "UNDER", "round corners", 1),
    ),
    look=dict(type="label"),
    material="sticker",
    colour="#dcdcda",
    finish="white, black print",
    detail=["FCC text in eight lines, a framed CAUTION box with two triangles, CE, bin and FCC marks, MADE IN CHINA."],
    refs=[("UNDER", "sticker"), ("UNDER2", "the same sticker")],
    build=["Thin sticker."],
)
P.part(
    "side_badge",
    "Raised lettering in a frame, each end",
    "label",
    dict(
        w=photo(115.8, "HERO+MHERO", "right end laid flat, the same in both pictures", 0.8),
        hgt=photo(18.4, "HERO+MHERO", "right end laid flat", 0.5),
        protrude=est(0.8, "height of the raised lines", 0.4),
    ),
    look=dict(type="label"),
    material="moulded into the shell",
    colour="#161617",
    finish="as the shell",
    detail=["Lines and letters about 1.5 mm wide stand out of the wall; frame corners about 4 mm."],
    refs=[("HERO", "right end"), ("MHERO", "right end of the render"), ("LEFT", "left end, the same lettering")],
    build=["Leave as a blank zone: it is maker lettering."],
)

# ---- controls ------------------------------------------------------------------------------------------------------------
KNOB = [[0, 0], [6.6, 0], [7.1, 0.3], [7.1, 2.7], [6.95, 3.0], [6.65, 13.6], [6.3, 14.5], [5.9, 14.8], [0, 15.0]]
flutes = [
    dict(
        cyl=[1.3, 30], at=[round(7.45 * math.sin(math.radians(a)), 3), round(-7.45 * math.cos(math.radians(a)), 3), 2.8], cut=True
    )
    for a in [22.5 * i + 11.25 for i in range(16)]
]


def knob(id, name, line, what):
    P.part(
        id,
        name,
        "knob",
        dict(dia=photo(13.3, "HERO", "top", 0.3), skirt_dia=photo(14.2, "HERO", "foot of the knob", 0.3), h=hh(15.0, 0.4)),
        look=dict(
            type="knob", style="knob_pointer fluted", cap_color="#2a2a2c", body_color="#0a0a0b", pointer_color=line, ribs=16
        ),
        dims=dict(
            pointer_w=sz(1.25, "RMIX", 0.15),
            pointer_len=sz(6.6, "RMIX", 0.3),
            pointer_rises_above_cap=est(0.1, "printed or flush", 0.1),
            flute_count=photo(16, "HERO+RREAR", "light spots at their lower ends, 22.5 to 23 degrees apart on six knobs", 1),
            flute_bottom_h=photo(2.8, "HERO", "light spots", 0.4),
            base_ring_dia=sz(21.4),
            base_ring_inner=sz(17.6, "RMIX", 0.4),
        ),
        profile=dict(
            kind="solids",
            what="turned body with 16 flutes, the line over the top and down the side",
            base="top face",
            c="photo",
            src="HERO",
            tol=0.4,
            solids=[dict(rz=KNOB)]
            + flutes
            + [
                dict(box=[1.25, 6.5, 0.12], r=0.2, at=[0, -3.35, 14.93], colour=line),
                dict(box=[1.2, 0.35, 11.6], r=0.1, at=[0, -6.75, 2.8], colour=line),
            ],
        ),
        material="plastic",
        colour="#0a0a0b",
        finish="gloss black sides, matt dark grey top",
        motion=dict(
            kind="rotate",
            axis="z",
            range_deg=photo(300, "RMIX", "scale dots from -150 to 150 degrees", 3),
            range_from_deg=-150,
            range_to_deg=150,
        ),
        detail=[
            "16 narrow flutes from 2.8 mm up to the top edge.",
            "The line runs from the middle over the edge and down the side.",
            "A black ring 21 mm wide lies in the cover round it.",
            what,
        ],
        refs=[
            ("HERO", "nine knobs at an angle"),
            ("RMIX", "twelve knobs from above"),
            ("RREAR", "line down the side"),
            ("RFRONT", "front of the knobs"),
        ],
        build=["Turn the body.", "Cut 16 flutes.", "Add the line over top and side.", "Set knob_ring under it."],
        unknown=["shaft", "gap under the knob"],
    )


knob("knob", "Mixer knob, white line", "#ececec", "White line: all but the two filter knobs.")
knob("knob_filter", "Filter knob, blue line", "#25a3cf", "Blue line: only the two filter knobs.")
P.part(
    "knob_ring",
    "Black ring under a knob",
    "ring",
    dict(dia=sz(21.4), h=est(0.5, "low step with a bright edge", 0.3)),
    dims=dict(),
    profile=dict(
        kind="revolve",
        rz=[[7.6, 0], [10.53, 0], [10.53, 0.15], [10.2, 0.5], [9.2, 0.5], [8.7, 0.1], [7.6, 0.1], [7.6, 0]],
        base="top face",
        c="photo",
        src="RMIX",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="black plastic",
    colour="#0b0b0c",
    finish="gloss",
    refs=[("RMIX", "two black rings round each knob"), ("HERO", "ring at an angle")],
    build=["Flat ring with a raised outer edge."],
    unknown=["true height"],
)
P.part(
    "encoder",
    "Track encoder, push",
    "encoder",
    dict(dia=photo(23.3, "HERO", "top edge", 0.3), h=hh(11.2, 0.4), ring_dia=sz(28.15, tol=0.3)),
    dims=dict(well_dia=sz(28.15, tol=0.3), top_edge=est(0.4, "fine edge", 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [11.75, 0], [11.75, 10.7], [11.3, 11.2], [0, 10.9]],
        base="top face",
        c="photo",
        src="HERO",
        tol=0.4,
    ),
    look=dict(type="encoder", style="encoder smooth", cap_color="#6a6a6c", body_color="#0a0a0b", top_finish="spun metal look"),
    material="plastic with a spun metal-look top",
    colour="#0d0d0e",
    finish="gloss black side without flutes, top spun with a fan of light",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    detail=["Smooth side, no line.", "It stands in a round well 27.7 mm wide with a black edge."],
    refs=[("HERO", "knob at an angle"), ("RFRONT", "side"), ("KORN", "spun top from above")],
    build=["Plain cylinder with a fine edge.", "Radial anisotropic top.", "Ring well round it."],
    unknown=["depth of the well", "detents per turn"],
)
P.part(
    "encoder_ring",
    "Well edge round the encoder",
    "ring",
    dict(dia=sz(28.15, tol=0.3), h=est(0.4, "low step", 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[12.2, 0], [13.85, 0], [13.85, 0.15], [13.6, 0.4], [12.9, 0.4], [12.6, 0.1], [12.2, 0.1], [12.2, 0]],
        base="top face",
        c="photo",
        src="HERO",
        tol=0.4,
    ),
    dims=dict(),
    look=dict(type="ring"),
    material="black plastic",
    colour="#0b0b0c",
    finish="gloss",
    refs=[("HERO", "black edge round the encoder"), ("RFAD", "front half from above")],
    build=["Low black ring."],
)

FRAME, TOPC = "#c3cdd6", "#4b4e52"
OFF = "Off, the frame is pale blue-grey (about #c3cdd6) and the top a dark grey print with light letters; on, frame and letters glow."


def rim(id, name, hole, cap, r, src):
    w, d, a, b = hole[0] * S, hole[1] * S, cap[0] * S + 0.5, cap[1] * S + 0.5
    P.part(
        id + "_rim",
        f"Black rim in the opening of {name}",
        "ring",
        dict(w=sz(hole[0]), d=sz(hole[1]), h=est(2.1, "goes down into the opening", 1)),
        dims=dict(
            rim_w=photo(round((w - a) / 2, 2), src, "black edge between cover and key", 0.3),
            stands_above_cover=est(0.15, "a thin bright edge line in the close-up", 0.1),
        ),
        look=dict(type="ring"),
        profile=dict(
            kind="solids",
            what="frame that fills the opening round the key",
            c="photo",
            src=src,
            tol=0.3,
            solids=[
                dict(inset=[[0, 0], [0, 1.95], [0.2, 2.1]], w=w, d=d, r=r),
                dict(box=[a, b, 6], r=max(0.6, r - 1), at=[0, 0, -1], cut=True),
            ],
        ),
        material="black plastic",
        colour="#0a0a0b",
        finish="gloss black",
        refs=[("RPAD", "rims close up"), ("CLOSE", "rims round the keys")],
        build=["Thin frame in the opening, 0.15 mm above the cover, inner edge sloping."],
        unknown=["whether it is a loose frame or part of the key sheet"],
    )


def key(id, name, w, d, h, hole, edge, light, what, kind="button", src="RTOP", bezel=1.0, **kw):
    w0, d0 = w * S, d * S
    tw, td = w0 - 2 * edge[0], d0 - 2 * edge[1]
    rim(id, name[0].lower() + name[1:] if name[1:2].islower() else name, hole, (w, d), 2.0, src)
    P.part(
        id,
        name,
        kind,
        dict(w=sz(w), d=sz(d), h=h, corner_r=est(kw.get("r", 0.9), "small round corners", 0.4)),
        dims=dict(
            opening_w=sz(hole[0]),
            opening_d=sz(hole[1]),
            opening_corner_r=photo(2.0, src, "black rim round the key", 0.5),
            top_bevel=est(0.4, "soft edge", 0.2),
            top_print_w=photo(round(tw, 2), src, "dark print on the top", 0.3),
            top_print_d=photo(round(td, 2), src, "dark print on the top", 0.3),
        ),
        profile=dict(
            kind="solids",
            what="pale frame with a dark printed plate",
            base="top face",
            c="photo",
            src="HERO",
            tol=0.3,
            solids=[
                dict(inset=[[0, 0], [0, float(h) - 0.5], [0.35, float(h)]], w=w0, d=d0, r=0.9),
                dict(box=[tw, td, 0.06], r=0.3, at=[0, 0, float(h) - 0.02], colour=TOPC),
            ],
        ),
        look=dict(
            type="button",
            style="framed",
            cap_color=TOPC,
            frame_color=FRAME,
            light=light,
            hole=dict(w=plain(sz(hole[0])), d=plain(sz(hole[1]))),
        ),
        colour=FRAME,
        finish="satin translucent frame, printed top",
        material="translucent plastic with a printed top",
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        light=dict(colour=light, where="frame and letters glow, the printed top stays dark"),
        detail=[what, OFF],
        refs=[
            ("RTOP", "from above, lights off"),
            ("HERO", "side and top at an angle"),
            ("CLOSE", "lit keys close up"),
            ("RLIT", "all lights on"),
        ],
        build=["Rounded box with a soft edge.", "Dark plate on top.", "Black bevelled rim in the opening."],
        unknown=["depth of the key below the cover"],
    )


key(
    "key_mode",
    "Performance mode key",
    27.0,
    9.6,
    hh(1.8),
    (29.4, 12.0),
    (1.45, 1.35),
    "#2f6bff",
    "Colours when lit: HOT CUE blue, AUTO LOOP magenta, TOUCH FX violet, SLICER orange.",
)
key("key_transport", "Transport key", 23.9, 13.8, hh(2.0), (26.6, 16.4), (1.35, 1.25), "#4d7dff", "Lit blue.", src="RFAD")
key("key_mixer", "CUE and LOAD key", 15.75, 8.7, hh(1.6), (18.3, 11.2), (1.35, 1.25), "#4d7dff", "Lit blue.")
key("key_rec", "REC key", 8.6, 8.4, hh(1.5), (11.0, 10.8), (1.1, 1.1), "#4d7dff", "A music note on its top, lit blue.")
key("key_pitch", "Pitch bend key", 9.0, 8.9, hh(1.5), (11.4, 11.2), (1.7, 1.7), "#4d7dff", "Lit blue.")
key("key_shift", "SHIFT key", 14.9, 8.6, hh(1.6), (17.6, 11.3), (1.35, 1.25), "#ffffff", "Lit white.")
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=sz(25.8, "RPAD", 0.3), d=sz(24.7, "RPAD", 0.3), h=hh(1.5), corner_r=photo(2.0, "RPAD", "corner", 0.5)),
    dims=dict(
        opening_w=sz(29.0),
        opening_d=sz(28.2),
        opening_corner_r=photo(3.0, "RPAD", "black rim", 0.5),
        top_bevel=photo(0.7, "RPAD", "soft edge", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="soft-edged rubber block",
        base="top face",
        c="photo",
        src="HERO",
        tol=0.3,
        solids=[dict(inset=[[0, 0], [0, 0.8], [0.25, 1.2], [0.7, 1.5]], w=25.8 * S, d=24.7 * S, r=2.0)],
    ),
    look=dict(
        type="performance_pad",
        style="pad_rgb",
        cap_color="#e9edf0",
        photo_color="#e9edf0",
        light="#58b6ff",
        hole=dict(w=plain(sz(29.0)), d=plain(sz(28.2))),
    ),
    material="translucent silicone rubber",
    colour="#e4e9ec",
    finish="matt milky white when off",
    light=dict(colour="any colour (RGB)", where="the whole pad glows"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber pad", 0.5), velocity=True),
    detail=["Nothing is printed on the pads.", "Black bevelled rim 1.5 mm wide round each pad."],
    refs=[("RPAD", "pads off, close up"), ("HERO", "side of the pads"), ("RLIT", "pads lit")],
    build=["Rounded block with a soft edge.", "Emissive body in any colour."],
    unknown=["depth below the cover"],
)
rim("pad", "a pad", (29.0, 28.2), (25.8, 24.7), 3.0, "RPAD")
# jog wheel: 28 finger scoops, read on the unrolled rim in two solved pictures
RIM = [
    [60, 0.3],
    [75.6, 0.3],
    [76.4, 1.2],
    [76.8, 2.0],
    [76.5, 2.6],
    [72.9, 7.9],
    [72.3, 8.4],
    [71.4, 8.5],
    [69.7, 8.5],
    [69.7, 7.5],
    [60, 7.5],
    [60, 0.3],
]
SCOOP = [
    dict(
        ball=28.8,
        at=[
            round(87.0 * math.sin(math.radians(360 / 28 * i)), 3),
            round(-87.0 * math.cos(math.radians(360 / 28 * i)), 3),
            round(10.0 - 14.4, 2),
        ],
        cut=True,
    )
    for i in range(28)
]  # at = lowest point of the ball
P.part(
    "jog_rim",
    "Jog wheel, translucent rim",
    "jog",
    dict(
        dia=photo(153.6, "HERO", "largest width of the rim; the review says 155 mm", 1.0),
        top_dia=photo(145.0, "HERO", "upper edge of the slope", 0.5),
        h=hh(8.5, 0.4),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact scalloped",
        top_finish="grooved",
        top_color="#1d1d1f",
        rim_color="#4a4b4e",
        hub_color="#c9c9c9",
        scallops=28,
        scallop_len_mm=11.5,
    ),
    dims=dict(
        opening_dia=sz(165.5, tol=0.5),
        scallop_count=photo(28, "HERO+RFRONT", "12.86 degrees apart on both wheels in two pictures", 0),
        scallop_w=photo(11.5, "HERO", "width at the lower edge", 0.6),
        scallop_z0=photo(2.0, "HERO", "lower edge", 0.4),
        scallop_z1=photo(7.4, "HERO", "top of the arch", 0.4),
        scallop_depth=est(1.2, "soft shade in every picture", 0.5),
        led_ring_outer=sz(141.6, tol=0.4),
        led_ring_inner=sz(137.6, tol=0.4),
    ),
    profile=dict(
        kind="solids",
        what="sloping rim with 28 round finger scoops",
        base="top face",
        c="photo",
        src="HERO",
        tol=0.5,
        solids=[dict(rz=RIM)] + SCOOP,
    ),
    material="translucent plastic, smoke grey",
    colour="#4a4b4e",
    finish="satin; the lower edge is wavy where the scoops end",
    light=dict(colour="RGB, turns with the record", where="the whole rim glows from inside"),
    motion=dict(kind="rotate", axis="z", range_deg=None, touch=True),
    detail=[
        "The side leans from 76.8 mm radius at the bottom to 72.5 mm at the top.",
        "28 finger scoops, wide at the bottom, round arch at the top.",
        "It turns in a black round well 163 mm wide with a bright inner lip.",
        "Unlit it looks dark metallic grey.",
    ],
    refs=[
        ("HERO", "rim unlit at an angle"),
        ("CLOSE", "rim lit, close up"),
        ("RFRONT", "rim from the front"),
        ("RDECK", "left deck"),
    ],
    build=["Turn the rim.", "Cut 28 scoops with a ball.", "Set light ring, grooved top and hub into it."],
    unknown=["depth of a scoop", "gap below the rim"],
)
P.part(
    "jog_light",
    "Jog wheel, light ring",
    "lens",
    dict(dia=sz(141.6, tol=0.4), h=est(1.0, "level with the top", 0.4)),
    dims=dict(inner_dia=sz(137.6, tol=0.4)),
    profile=dict(
        kind="revolve",
        rz=[[67.7, 0], [69.66, 0], [69.66, 0.95], [69.5, 1.0], [67.9, 1.0], [67.7, 0.95], [67.7, 0]],
        base="own foot",
        c="photo",
        src="TOP",
        tol=0.4,
    ),
    look=dict(type="lens"),
    material="milky plastic",
    colour="#cfd8e2",
    finish="satin; pale when off",
    light=dict(colour="RGB", where="the whole ring"),
    refs=[("CLOSE", "lit ring"), ("HERO", "ring unlit")],
    build=["Flat ring, emissive."],
)
GRO = []
for i in range(31):
    r = 22.6 + 1.4576 * i
    GRO += [[round(r, 2), 0.95], [round(r + 0.25, 2), 0.65], [round(r + 0.5, 2), 0.65], [round(r + 0.75, 2), 0.95]]
P.part(
    "jog_plate",
    "Jog wheel, grooved top",
    "jog",
    dict(dia=sz(137.6, tol=0.4), h=est(1.0, "plate let into the rim", 0.4)),
    dims=dict(
        groove_pitch=photo(1.46, "HERO", "mean of 85 lines from the middle outward", 0.02),
        groove_count=photo(31, "HERO", "width of the field over the pitch", 1),
        groove_depth=est(0.3, "fine lines", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [67.6, 0], [67.6, 0.95]] + [p for p in reversed(GRO) if p[0] < 67.4] + [[21.0, 0.95], [20.6, 0.5], [0, 0.5]],
        base="own foot",
        c="photo",
        src="HERO",
        tol=0.3,
    ),
    look=dict(type="jog_plate"),
    material="rubberised plastic (est)",
    colour="#1d1d1f",
    finish="matt black with fine round grooves",
    refs=[("CLOSE", "grooves close up"), ("HERO", "top at an angle"), ("RDECK", "left deck")],
    build=["Turn the plate with its grooves."],
    unknown=["depth of the grooves"],
)
P.part(
    "jog_hub",
    "Jog wheel, metal disc in the middle",
    "plate",
    dict(dia=sz(41.75, tol=0.3), h=est(0.4, "thin disc in a shallow dish", 0.2)),
    dims=dict(),
    look=dict(type="jog_hub"),
    material="aluminium, spun",
    colour="#c9c9c9",
    finish="bright, spun, fan of light",
    detail=["A maker mark in black fills the disc: leave it blank."],
    refs=[("CLOSE", "disc close up"), ("KORN", "disc from above")],
    build=["Thin spun disc."],
    unknown=["thickness"],
)
P.part(
    "jog_well",
    "Well round the jog wheel",
    "ring",
    dict(dia=sz(167.0, tol=0.5), h=est(6, "black gap, floor out of sight", 3)),
    dims=dict(lip_r_inner=photo(78.5, "HERO", "bright round lip", 0.5)),
    profile=dict(
        kind="revolve",
        rz=[
            [60, 0],
            [81.3, 0],
            [81.3, 5.75],
            [82.2, 5.8],
            [82.2, 6.05],
            [81.4, 6.2],
            [80.2, 6.0],
            [79.3, 5.2],
            [78.6, 3.6],
            [78.4, 0.8],
            [60, 0.8],
            [60, 0],
        ],
        base="own foot, 6 mm below the top face",
        c="photo",
        src="HERO",
        tol=0.8,
    ),
    look=dict(type="ring"),
    material="black plastic",
    colour="#0b0b0c",
    finish="gloss; its round lip catches the light",
    refs=[("HERO", "bright lip and black gap"), ("RFRONT", "lip from the front")],
    build=["Turn the well with its round lip."],
    unknown=["depth"],
)
# faders: outlines from the solved three-quarter picture
P.part(
    "fader_cap",
    "Channel and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(22.0, "HERO", "foot, on the cap of channel 2", 0.4),
            d=photo(8.2, "HERO", "foot", 0.5),
            h=hh(17.2, 0.5),
            color="#141416",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=hh(1.8, 0.5),
        top_w=photo(19.7, "HERO", "top", 0.4),
        top_d=photo(4.2, "HERO", "top", 0.5),
        line_w=photo(1.2, "RFAD", "white line", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="wedge with a white line over the top and down both ends, on a flat metal stem",
        base="top face",
        c="photo",
        src="HERO",
        tol=0.5,
        solids=[
            dict(
                pts=[[-11, 1.8], [-10.1, 15.9], [-9.4, 16.9], [9.4, 16.9], [10.1, 15.9], [11, 1.8]],
                d=12,
                within=dict(side=[[-4.1, 1.8], [-2.2, 16.2], [-1.5, 16.9], [1.5, 16.9], [2.2, 16.2], [4.1, 1.8]], w=40),
            ),
            dict(
                pts=[[-11.15, 1.8], [-10.25, 16.0], [-9.4, 17.15], [9.4, 17.15], [10.25, 16.0], [11.15, 1.8]],
                d=1.2,
                colour="#f2f2f2",
            ),
            dict(box=[1.2, 4, 3], at=[0, 0, -1], r=0.2, colour="#8a8a8a", metal=True),
        ],
    ),
    material="plastic",
    colour="#141416",
    finish="satin black, white line",
    motion=dict(kind="slide", travel_mm=photo(44.7, "RFAD", "length of the printed scale", 0.4)),
    detail=[
        "A maker mark is pressed into the front face: leave it smooth.",
        "The crossfader cap is the same piece turned by 90 degrees.",
    ],
    refs=[("HERO", "two caps at an angle"), ("RFRONT", "three caps from the front"), ("RFAD", "caps from above")],
    build=["Wedge from the two outlines.", "White line 1.2 mm over the top and both ends.", "Stem below."],
    unknown=["stem"],
)
SAD = [
    [-10.2, 2.2],
    [-10.2, 3.4],
    [-9.4, 3.8],
    [-7.6, 4.2],
    [-5.2, 6.0],
    [-3.4, 9.0],
    [-2.7, 12.0],
    [-2.0, 13.3],
    [2.0, 13.3],
    [2.7, 12.0],
    [3.4, 9.0],
    [5.2, 6.0],
    [7.6, 4.2],
    [9.4, 3.8],
    [10.2, 3.4],
    [10.2, 2.2],
]
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(17.4, "HERO+RTOP", "width of the lips", 0.5),
            d=photo(20.4, "HERO", "from lip to lip", 0.6),
            h=hh(13.8, 0.4),
            color="#1a1a1c",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=hh(2.2, 0.5),
        ridge_w=photo(16.6, "HERO", "ridge", 0.3),
        ridge_d=photo(4.0, "HERO", "ridge", 0.4),
        lip_h=hh(3.5, 0.5),
        line_w=photo(1.2, "RTOP", "white line", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="saddle: narrow ridge in the middle, both sides scooped down to thin lips",
        base="top face",
        c="photo",
        src="HERO",
        tol=0.5,
        solids=[
            dict(side=SAD, w=17.0),
            dict(box=[16.6, 1.2, 0.5], r=0.15, at=[0, 0, 13.3], colour="#f2f2f2"),
            dict(box=[1.2, 4, 3.4], r=0.2, at=[0, 0, -1], colour="#8a8a8a", metal=True),
        ],
    ),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black, white line",
    motion=dict(kind="slide", axis="y", travel_mm=pub(100, "REVIEW")),
    detail=["The white line is a raised rib on the ridge."],
    refs=[("HERO", "cap of the right deck"), ("RTOP", "both caps from above"), ("RREAR", "caps from behind")],
    build=["Pull the saddle outline along the width.", "White rib on the ridge."],
    unknown=["whether the lower lip is hollow"],
)
P.part(
    "led_window",
    "Status light in a black frame",
    "led",
    dict(w=sz(8.2, "RFAD", 0.3), d=sz(5.4, "RFAD", 0.3), h=est(0.4, "low frame", 0.3)),
    dims=dict(
        opening_w=sz(7.6, "RFAD", 0.3), opening_d=sz(4.8, "RFAD", 0.3), lens_w=sz(4.9, "RFAD", 0.2), lens_d=sz(2.0, "RFAD", 0.2)
    ),
    profile=dict(
        kind="solids",
        what="black frame with a pale lens",
        c="photo",
        src="RFAD",
        tol=0.3,
        solids=[
            dict(box=[8.2 * S, 5.4 * S, 0.35], r=0.5),
            dict(box=[4.9 * S, 2.0 * S, 0.1], r=0.2, at=[0, 0, 0.33], colour="#a9b9cc", glow=0.4),
        ],
    ),
    look=dict(type="led", style="rect"),
    material="plastic",
    colour="#0b0b0c",
    finish="gloss frame, milky lens",
    light=dict(colour="#7fb4ff", where="lens"),
    refs=[("RFAD", "both windows from above"), ("HERO", "both windows at an angle")],
    build=["Black frame, pale lens in it."],
)

# ---- front and rear parts --------------------------------------------------------------------------------------------------
FR, RE = "RFRONT", "RREAR"
fz = lambda v, src, how="laid flat through the solved camera", tol=0.3: photo(v, src, how, tol)


def jack(id, name, ring, hole, out, collar, col, std, refs, what):
    P.part(
        id,
        name,
        "socket",
        dict(dia=fz(collar, FR), protrude=fz(out, "RFRONT+HERO", "shift of its end between two pictures", 0.4)),
        dims=dict(ring_dia=fz(ring, FR), hole_dia=fz(hole, FR)),
        profile=dict(
            kind="solids",
            what="collar, bush, hole",
            c="photo",
            src=FR,
            tol=0.3,
            solids=[
                dict(cyl=[collar, 0.5], colour="#0d0d0e"),
                dict(cyl=[ring, out], bevel=0.3),
                dict(cyl=[hole, 20], at=[0, 0, 0.3], cut=True),
                dict(cyl=[hole, 0.2], colour="#030303", at=[0, 0, 0.25]),
            ],
        ),
        look=dict(type="socket", style=std),
        material="metal bush" if "c" in col[1:3] or "d" in col[1:3] else "black plastic",
        colour=col,
        finish="bright nickel" if hole > 5 else "satin black",
        standard=std,
        detail=[what],
        refs=refs,
        build=["Collar, bush and dark hole."],
        unknown=["depth"],
    )


jack(
    "jack_635",
    "6.35 mm jack",
    9.1,
    6.3,
    1.5,
    9.9,
    "#cfcfcc",
    "jack-6.35-panel",
    [("RFRONT", "MIC and PHONES jacks"), ("HERO", "PHONES jack"), ("MAN7", "both jacks")],
    "Bright metal ring in a thin black collar.",
)
jack(
    "jack_35",
    "3.5 mm jack",
    6.8,
    3.6,
    0.7,
    7.2,
    "#2a2a2b",
    "jack-3.5-panel",
    [("RFRONT", "small PHONES jack"), ("HERO", "the same at an angle"), ("MAN7", "the same")],
    "Black ring with a flat face.",
)
P.part(
    "mic_knob",
    "MIC LEVEL knob",
    "knob",
    dict(dia=fz(10.4, FR), protrude=fz(6.8, FR, "its face is shifted against the printed line above it", 0.8)),
    dims=dict(dot_dia=fz(1.7, FR), dot_r=fz(3.6, FR)),
    profile=dict(
        kind="solids",
        what="smooth cylinder with a bright edge and a white dot",
        c="photo",
        src=FR,
        tol=0.4,
        solids=[
            dict(cyl=[10.4, 6.8], bevel=0.3),
            dict(cyl=[9.7, 0.06], at=[0, 0, 6.76], colour="#5c5c5e", metal=True),
            dict(cyl=[1.7, 0.1], at=[2.2, 2.9, 6.8], colour="#f0f0f0"),
        ],
    ),
    look=dict(type="knob", style="smooth dot", cap_color="#5c5c5e", body_color="#0d0d0e", dot_color="#f0f0f0"),
    material="plastic with a spun metal-look face",
    colour="#0d0d0e",
    finish="gloss black side, spun dark face, fine bright edge",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "marks 0 and 10 at the lower left and right", 15)),
    refs=[("RFRONT", "knob from the front"), ("HERO", "knob from the side"), ("MAN7", "knob from the front")],
    build=["Cylinder, spun face, white dot."],
    unknown=["shaft"],
)
P.part(
    "wall_screw",
    "Black cross-head screw",
    "screw",
    dict(dia=fz(5.4, FR), h=est(2.0, "round head", 0.5)),
    dims=dict(cross_w=est(2.8, "cross recess", 0.4)),
    profile=dict(
        kind="solids",
        what="round head with a cross recess",
        c="photo",
        src=FR,
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [2.7, 0], [2.6, 0.8], [1.9, 1.6], [0, 2.0]]),
            dict(box=[2.8, 0.7, 2], at=[0, 0, 1.0], cut=True),
            dict(box=[0.7, 2.8, 2], at=[0, 0, 1.0], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#161617",
    finish="black, glossy",
    refs=[("RFRONT", "two screws beside the MIC group"), ("RREAR", "two screws at each XLR socket")],
    build=["Round head with a cross recess."],
    unknown=["thread"],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=fz(9.4, RE), protrude=fz(7.3, RE, "its end is shifted against its foot", 0.8)),
    dims=dict(barrel_dia=fz(8.3, RE), insert_dia=fz(6.6, RE), pin_hole_dia=fz(2.9, RE), pitch=fz(14.9, RE)),
    profile=dict(
        kind="solids",
        what="foot ring, gold barrel, coloured insert, pin hole",
        c="photo",
        src=RE,
        tol=0.4,
        solids=[
            dict(cyl=[9.4, 0.8]),
            dict(cyl=[8.3, 7.3], bevel=0.3),
            dict(cyl=[6.7, 3], at=[0, 0, 5.9], cut=True),
            dict(cyl=[6.6, 1.0], at=[0, 0, 5.8], colour="#e8e8e4"),
            dict(cyl=[2.9, 0.2], at=[0, 0, 6.75], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="rca_white"),
    material="gold-plated barrel, plastic insert",
    colour="#c8ab62",
    finish="gold",
    standard="rca-panel-jack",
    detail=["Red insert for R, white for L."],
    refs=[("RREAR", "four sockets"), ("MAN7", "four sockets from behind"), ("UREAR", "used unit")],
    build=["Shared RCA socket, gold."],
)
P.part(
    "ground_post",
    "Ground post",
    "terminal",
    dict(dia=fz(7.8, RE), protrude=fz(11, RE, "its face is shifted against its foot", 1.5)),
    dims=dict(slot_w=est(1.2, "cross slot in the face", 0.4)),
    profile=dict(
        kind="solids",
        what="thumb screw with a knurled side and a slotted face",
        c="photo",
        src=RE,
        tol=0.8,
        solids=[dict(cyl=[6.0, 3.5]), dict(cyl=[7.8, 8.0], at=[0, 0, 3.0], bevel=0.5)]
        + [
            dict(
                box=[0.5, 0.8, 7],
                at=[round(3.95 * math.sin(math.radians(20 * i)), 2), round(3.95 * math.cos(math.radians(20 * i)), 2), 3.2],
                turn=20 * i,
                cut=True,
            )
            for i in range(18)
        ]
        + [dict(box=[9, 1.2, 2], at=[0, 0, 9.8], cut=True)],
    ),
    look=dict(type="terminal", style="ground_post"),
    material="nickel-plated metal",
    colour="#c9c9c6",
    finish="bright",
    standard="ground-post",
    refs=[("RREAR", "bright thumb screw"), ("MAN7", "the same")],
    build=["Thumb screw: knurl the side, slot the face."],
)
P.part(
    "slide_switch",
    "Slide switch",
    "switch",
    dict(w=fz(9.8, RE), hgt=fz(6.4, RE), protrude=est(2.8, "the grip stands out", 1)),
    dims=dict(grip_w=fz(5.8, RE), travel=fz(3.6, RE)),
    profile=dict(
        kind="solids",
        what="black opening with a ribbed grip, shown at the right",
        c="photo",
        src=RE,
        tol=0.4,
        solids=[dict(box=[9.8, 6.4, 0.15], r=0.4, colour="#050506"), dict(box=[5.8, 5.6, 2.8], r=0.3, at=[1.8, 0, 0])]
        + [dict(box=[0.45, 7, 1], at=[1.8 + e, 0, 2.3], cut=True) for e in (-1.8, -0.9, 0, 0.9, 1.8)],
    ),
    look=dict(type="switch", style="slide"),
    material="black plastic",
    colour="#19191a",
    finish="satin",
    motion=dict(kind="slide", axis="x", travel_mm=fz(3.6, RE), positions=2),
    refs=[("RREAR", "PH/LN and EQ PRESET switches"), ("MAN7", "both switches")],
    build=["Dark opening with a ribbed grip."],
)
P.part(
    "xlr_male",
    "XLR socket, male",
    "socket",
    dict(dia=fz(22.2, RE), protrude=fz(2.5, RE, "width of the rim on the far side", 0.7)),
    dims=dict(inner_dia=fz(17.0, RE), pin_dia=est(2.4, "standard pin", 0.1), pin_circle_r=fz(4.3, RE)),
    profile=dict(
        kind="solids",
        what="round flange, deep cup, three pins",
        c="photo",
        src=RE,
        tol=0.4,
        solids=[
            dict(cyl=[22.2, 2.5], bevel=0.8),
            dict(cyl=[17.0, 6], at=[0, 0, 0.2], cut=True),
            dict(cyl=[16.9, 0.1], at=[0, 0, 0.1], colour="#040404"),
        ]
        + [
            dict(cyl=[2.4, 1.8], bevel=0.5, at=[a, b, 0.2], colour="#d9bd70", metal=True)
            for a, b in ((-3.75, -0.8), (3.75, -0.8), (0, 3.2))
        ],
    ),
    look=dict(type="socket", style="xlr_male"),
    material="black plastic, gold pins",
    colour="#1d1d1f",
    finish="satin black",
    standard="xlr-3-male-panel",
    detail=["No square plate: a round flange and two screws, one at the upper left and one at the lower right."],
    refs=[("RREAR", "both sockets"), ("MAN7", "both sockets from behind"), ("UREAR", "used unit")],
    build=["Shared male XLR insert with a round flange."],
    unknown=["depth"],
)
P.part(
    "dimmer_knob",
    "LED DIMMER knob",
    "knob",
    dict(dia=fz(6.6, RE), protrude=fz(6.4, RE, "its face is shifted against its foot", 0.8)),
    dims=dict(face_dia=fz(5.4, RE), notch=est(1.2, "small mark at its edge", 0.5)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [3.3, 0], [3.2, 1.5], [2.75, 6.1], [2.5, 6.4], [0, 6.4]],
        base="rear wall",
        c="photo",
        src=RE,
        tol=0.4,
    ),
    look=dict(type="knob", style="smooth", body_color="#101011"),
    material="black plastic",
    colour="#101011",
    finish="satin",
    motion=dict(kind="rotate", axis="y", range_deg=est(280, "marks 0 and 10", 20)),
    refs=[("RREAR", "small knob under the white label"), ("MAN7", "the same")],
    build=["Small tapered knob."],
)
P.part(
    "mini_din",
    "iOS connection, 9-pin mini DIN",
    "socket",
    dict(w=fz(14.1, RE), hgt=fz(13.3, RE), protrude=est(0.6, "face of the block near the wall", 0.6)),
    dims=dict(ring_dia=fz(10.4, RE), inner_dia=fz(9.0, RE), pin_holes=fz(9, RE, "counted: rows of 3, 4 and 2", 1)),
    profile=dict(
        kind="solids",
        what="black block, bright ring, nine pin holes",
        c="photo",
        src=RE,
        tol=0.4,
        solids=[
            dict(box=[14.1, 13.3, 0.6], r=0.3),
            dict(cyl=[10.4, 0.2], at=[0, 0.3, 0.55], colour="#c9c9c6", metal=True),
            dict(cyl=[9.0, 0.1], at=[0, 0.3, 0.72], colour="#0c0c0d"),
            dict(cyl=[7.9, 0.06], at=[0, 0.3, 0.8], colour="#2b2b2d"),
        ]
        + [
            dict(cyl=[0.8, 0.06], at=[a, b, 0.85], colour="#030303")
            for a, b in ((-2, -1), (0, -1), (2, -1), (-2.6, 1.1), (-0.9, 1.1), (0.9, 1.1), (2.6, 1.1), (-0.9, 3), (0.9, 3))
        ],
    ),
    look=dict(type="socket", style="mini_din"),
    material="black plastic, metal ring",
    colour="#19191a",
    finish="satin",
    standard="mini-din-9",
    refs=[("RREAR", "socket marked iOS Connection"), ("MAN7", "socket close up")],
    build=["Block, ring, dark insert with nine holes."],
    unknown=["depth"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=fz(12.3, RE), hgt=fz(11.4, RE), protrude=est(0.5, "shell just in front of the wall", 0.5)),
    dims=dict(opening_w=fz(8.4, RE), opening_h=fz(7.8, RE)),
    profile=dict(
        kind="solids",
        what="white block with the usual opening and tongue",
        c="photo",
        src=RE,
        tol=0.4,
        solids=[
            dict(box=[12.3, 11.4, 0.5], r=0.5),
            dict(
                xy=[[-4.2, 3.9], [-4.2, -2.2], [-2.6, -3.9], [2.6, -3.9], [4.2, -2.2], [4.2, 3.9]],
                h=0.06,
                at=[0, 0, 0.48],
                colour="#8c8c86",
            ),
            dict(box=[5.6, 3.2, 0.3], r=0.2, at=[0, 0, 0.5], colour="#eeeeea"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="white plastic in a metal shell",
    colour="#e4e3dc",
    finish="satin",
    standard="usb-b-receptacle",
    refs=[("RREAR", "socket"), ("MAN7", "socket close up")],
    build=["Shared USB-B socket, white."],
)
P.part(
    "cable_clamp",
    "Cable clamp",
    "other",
    dict(w=fz(10.3, RE), hgt=fz(17.0, RE), protrude=est(5, "the lower half bends away from the wall", 2)),
    dims=dict(sheet=est(1.2, "sheet", 0.4), upper_end_r=fz(5.0, RE)),
    profile=dict(
        kind="solids",
        what="metal strap: flat upper half with a round end, lower half bent out",
        c="photo",
        src=RE,
        tol=0.8,
        solids=[
            dict(
                xy=[[-5.0, 1.0]]
                + [
                    [round(-5.0 * math.cos(math.radians(a)), 2), round(-3.5 - 5.0 * math.sin(math.radians(a)), 2)]
                    for a in range(0, 181, 15)
                ]
                + [[5.0, 1.0]],
                h=1.2,
            ),
            dict(side=[[0.8, 0], [0.8, 1.2], [2.6, 4.6], [8.5, 4.6], [8.5, 3.4], [3.4, 3.4], [2.0, 0]], w=10.3),
        ],
    ),
    look=dict(type="clip"),
    material="steel, zinc-plated",
    colour="#c4c4c2",
    finish="bright grey",
    detail=["Holds the plugged cables; one cross-head screw."],
    refs=[("RREAR", "clamp between USB and DC"), ("MAN7", "clamp and screw close up")],
    build=["Strap with a round upper end, bent out below."],
    unknown=["true bend"],
)
P.part(
    "clamp_screw",
    "Screw of the cable clamp",
    "screw",
    dict(dia=fz(5.2, RE), h=est(1.8, "pan head", 0.5)),
    dims=dict(cross_w=est(2.8, "cross recess", 0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#c9c4b4",
    finish="bright",
    refs=[("RREAR", "bright screw"), ("MAN7", "the same")],
    build=["Pan head with a cross recess."],
)
P.part(
    "dc_in",
    "DC socket",
    "socket",
    dict(w=fz(9.4, RE), hgt=fz(11.4, RE), protrude=est(0.5, "block near the wall", 0.5)),
    dims=dict(hole_dia=fz(6.2, RE), pin_dia=fz(2.1, RE)),
    profile=dict(
        kind="solids",
        what="black block with a round hole and a pin",
        c="photo",
        src=RE,
        tol=0.4,
        solids=[
            dict(box=[9.4, 11.4, 0.5], r=0.3),
            dict(cyl=[6.2, 0.06], at=[0, -0.3, 0.48], colour="#040404"),
            dict(cyl=[2.1, 0.3], at=[0, -0.3, 0.5], colour="#d4c9a8", metal=True),
        ],
    ),
    look=dict(type="socket", style="dc"),
    material="black plastic",
    colour="#1b1b1c",
    finish="satin",
    standard="dc-barrel",
    refs=[("RREAR", "socket marked DC IN"), ("MAN7", "socket close up")],
    build=["Block with hole and pin."],
)
P.part(
    "power_button",
    "POWER push switch",
    "button",
    dict(dia=fz(9.8, RE), protrude=fz(5.0, RE, "its face is shifted against its foot; drawn in the off position", 1)),
    dims=dict(opening_dia=fz(10.6, RE), edge=est(0.5, "round edge", 0.2)),
    look=dict(type="button", style="round"),
    profile=dict(
        kind="revolve", rz=[[0, 0], [4.9, 0], [4.9, 4.5], [4.4, 5.0], [0, 5.0]], base="rear wall", c="photo", src=RE, tol=0.5
    ),
    material="black plastic",
    colour="#131314",
    finish="satin",
    motion=dict(kind="push on, push off", axis="y", travel_mm=est(2.5, "latching switch", 1)),
    refs=[("RREAR", "round button"), ("MAN7", "the same")],
    build=["Round cap with a soft edge."],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=fz(7.0, RE), hgt=fz(3.5, RE), recess=est(2, "dark opening", 1)),
    dims=dict(),
    profile=dict(kind="solids", what="dark rounded slot", c="photo", src=RE, tol=0.3, solids=[dict(box=[7.0, 3.5, 0.05], r=0.8)]),
    look=dict(type="socket", style="kensington"),
    material="opening in the rear wall",
    colour="#030303",
    finish="dark",
    standard="kensington-slot",
    refs=[("RREAR", "slot under the lock mark"), ("MAN7", "the same")],
    build=["Rounded slot cut into the wall."],
)

# ---- case pieces in place ------------------------------------------------------------------------------------------------
U = lambda v, how="centre, on the straight photo of the underside": photo(v, "UNDER", how, 0.8)
P.place("case_shell", "body", 230, 162.5, CHEEK)
P.place("top_cover", "cover", *q(229.65, 163.05, tol=0.4), H - 2.0, parent="body")
P.place("slot_panel", "slot_panel", *q(229.9, 27.2), H - 1.15, parent="cover")
P.place("slot_tray", "tablet_slot", *q(230.15, 29.25, "KORN"), H - 16.0, parent="slot_panel")
for n, x in (("l", 169.25), ("r", 292.0)):
    P.place("slot_rubber", f"slot_rubber_{n}", *q(x, 22.6, "RTOP", 0.6), H - 13.6, parent="tablet_slot")
P.place("bottom_tray", "tray", 230, 162.5, FOOT, parent="body")
for n, x, y in (("lr", 51.7, 80.3), ("rr", 408.3, 80.3), ("lf", 51.7, 241.3), ("rf", 408.3, 241.3)):
    P.place("foot", f"foot_{n}", U(x, "sole, moved to its true place"), U(y, "sole, moved to its true place"), 0, parent="tray")
for i, (x, y) in enumerate(WELL):
    P.place("tray_screw", f"tray_screw_{i + 1}", U(x), U(y), FOOT + 3.0, parent="tray", face="bottom")
P.place("label_caution", "label_caution", U(149.7), U(79.4), FOOT, parent="tray", face="bottom")
P.place("label_rating", "label_rating", U(275.3), U(93.9), FOOT, parent="tray", face="bottom")
SC = [
    (15, 11.7),
    (40, 46.6),
    (15.2, 129.6),
    (58.9, 134.8),
    (151.8, 134.6),
    (186.3, 53.6),
    (14, 216.5),
    (20.5, 308.8),
    (70, 296.8),
    (135, 297),
    (174.9, 303.7),
    (230, 271.5),
    (274, 54),
    (283.7, 303.5),
    (308.4, 135),
    (401.4, 135),
    (325.5, 296.7),
    (389.5, 296.6),
    (439.4, 308.5),
    (446.5, 216.5),
    (445, 129.5),
    (420.5, 47),
    (445, 11.7),
]
for i, (x, y) in enumerate(SC):
    P.place("cover_screw", f"cover_screw_{i + 1}", *q(x, y, "HERO+TOP", 0.3), H - 1.8, parent="cover", face="top")
P.put(
    "side_badge",
    "right.badge",
    (photo(161.0, "HERO+MHERO", "middle of the frame", 1), photo(15.3, "HERO+MHERO", "middle of the frame", 0.5)),
    "case",
    "Raised lettering, right end",
    face="right",
    face_x=459,
)
P.put(
    "side_badge",
    "left.badge",
    (
        photo(162.0, "LEFT", "middle of the frame, seen at a steep angle", 3),
        photo(15.3, "HERO+MHERO", "as on the right end", 0.8),
    ),
    "case",
    "Raised lettering, left end",
    face="left",
)

_put = P.put


def put(part, id, at, *a, **k):  # every key and pad stands in its black rim
    r = _put(part, id, at, *a, **k)
    if part + "_rim" in P.parts and "face" not in k:
        P.place(part + "_rim", id + "_rim", at[0], at[1], H - 1.95, parent="cover")
    return r


P.put = put

# ---- controls on the top ---------------------------------------------------------------------------------------------------
v = lambda n: round(float(n), 2)
PX = [82.8, 113.2]
for s, n, modes, padsx, slotx, kl, sh, tr, jx in (
    (
        "left",
        1,
        (61.5, 95.0, 128.6, 162.2),
        (61.5, 95.0, 128.6, 162.2),
        24.6,
        (16.0, 32.95),
        (24.7, 278.6),
        (53.8, 85.75, 118.1, 150.5),
        101.35,
    ),
    (
        "right",
        2,
        (297.7, 331.3, 364.9, 398.3),
        (297.7, 331.3, 364.9, 398.3),
        435.3,
        (426.3, 443.3),
        (434.7, 278.3),
        (309.0, 341.1, 373.4, 405.6),
        358.6,
    ),
):
    for i, (t, u, c) in enumerate(
        (
            ("HOT CUE", "SAMPLER", "#2f6bff"),
            ("AUTO LOOP", "BOUNCE LOOP", "#d43cff"),
            ("TOUCH FX", "JOG FX", "#8a5cff"),
            ("SLICER", "SLICE LOOP", "#ff8a1e"),
        )
    ):
        P.put(
            "key_mode",
            f'{s}.mode_{t.lower().replace(" ", "_")}',
            q(modes[i], 55.9),
            s,
            f"{t.title()} mode, deck {n}",
            cap_text=t,
            sublabel=u,
            light=c,
            manual_ref="performance modes",
        )
    for i in range(8):
        P.put("pad", f"{s}.pad{i + 1}", q(padsx[i % 4], PX[i // 4]), s, f"Pad {i + 1}, deck {n}")
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        q(slotx, 72.6),
        s,
        f"Pitch fader, deck {n}",
        label="PITCH",
        slot=dict(x=q(slotx, 0)[0], y0=q(0, 15.0)[1], y1=q(0, 130.0)[1], w=sz(5.2)),
        scale=dict(
            x0=v(X(slotx - 13.6)),
            x1=v(X(slotx + 13.5)),
            y0=v(Y(22.02)),
            y1=v(Y(123.2)),
            ticks=21,
            major_every=2,
            line_mm=0.35,
            major_line_mm=0.4,
            color="#8b9298",
        ),
        manual_ref="pitch",
    )
    P.put(
        "key_pitch",
        f"{s}.pitch_minus",
        q(kl[0], 146.55),
        s,
        f"Pitch bend minus, deck {n}",
        cap_text="−",
        sublabel="KEY LOCK",
        light="#4d7dff",
    )
    P.put(
        "key_pitch",
        f"{s}.pitch_plus",
        q(kl[1], 146.55),
        s,
        f"Pitch bend plus, deck {n}",
        cap_text="+",
        sublabel="KEY MATCH",
        light="#4d7dff",
    )
    P.put("jog_rim", f"{s}.jog", q(jx, 214.2, tol=0.3), s, f"Jog wheel, deck {n}", light="any colour")
    J = q(jx, 214.2, tol=0.3)
    P.place("jog_plate", f"{s}.jog_plate", *J, H + 7.5, parent=f"{s}.jog")
    P.place("jog_light", f"{s}.jog_light", *J, H + 7.55, parent=f"{s}.jog")
    P.place("jog_hub", f"{s}.jog_hub", *J, H + 7.95, parent=f"{s}.jog")
    P.place("jog_well", f"{s}.jog_well", *J, H - 6.0, parent="cover")
    P.put("key_shift", f"{s}.shift", q(*sh), s, f"Shift, deck {n}", cap_text="SHIFT", light="#ffffff")
    for x, t, u, i in zip(
        tr, ("SYNC", "SET O", "JUMP O", "▷II"), ("SET GRID", "SLIP", "|◁", "BRAKE"), ("sync", "set", "jump", "play")
    ):
        P.put(
            "key_transport",
            f"{s}.{i}",
            q(x, 308.4, "RFAD" if n == 1 else "TOP"),
            s,
            {"sync": "Sync", "set": "Set cue point", "jump": "Jump to cue point", "play": "Play / pause"}[i] + f", deck {n}",
            sublabel=u,
            light="#4d7dff",
            **(dict(cap_icon="play_pause") if i == "play" else dict(cap_text=t)),
        )
KX, KY = (199.42, 230.0, 260.6), (66.6, 97.0, 127.33, 157.6)
for c, x, col in ((1, KX[0], 0), (2, KX[2], 2)):
    for y, i, t in zip(KY, ("gain", "high", "low", "filter"), ("GAIN", "HIGH", "LOW", "FILTER")):
        P.put(
            "knob_filter" if i == "filter" else "knob",
            f"mixer.{i}_{c}",
            q(x, y, "RMIX"),
            "mixer",
            f"{t.title()}, channel {c}",
            label=t,
            sublabel={"low": "[MID]", "filter": "[LOW]"}.get(i),
            scale=dict(arc=True, arc_r_mm=11.7, color=WHITE) if i == "filter" else dict(dots=11, r_mm=11.2),
        )
        P.place("knob_ring", f"mixer.{i}_{c}_ring", *q(x, y, "RMIX"), H, parent="cover")
    P.put(
        "key_mixer",
        f"mixer.cue_{c}",
        q((199.2, 260.4)[c - 1], 184.1, "RFAD"),
        "mixer",
        f"Headphones cue, channel {c}",
        cap_text="CUE",
        light="#4d7dff",
    )
    P.put(
        "key_mixer",
        f"mixer.load_{c}",
        q((199.2, 260.4)[c - 1], 206.1, "RFAD"),
        "mixer",
        f"Load, deck {c}",
        cap_text=str(c),
        light="#4d7dff",
    )
    x = (199.6, 260.5)[c - 1]
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        q(x, 253.67, "RFAD"),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=q(x, 0)[0], y0=q(0, 223.6)[1], y1=q(0, 283.0)[1], w=sz(5.9)),
        scale=dict(
            x0=v(X(x - 14.4)),
            x1=v(X(x + 14.2)),
            y0=v(Y(230.97)),
            y1=v(Y(276.36)),
            ticks=11,
            major_every=1,
            line_mm=0.35,
            major_line_mm=0.4,
            color="#8b9298",
        ),
    )
for y, i, t in zip(KY, ("master", "phones", "cue_mix", "aux"), ("MASTER", "PHONES", "CUE MIX", "AUX")):
    P.put(
        "knob",
        f"mixer.{i}",
        q(KX[1], y, "RMIX"),
        "mixer",
        {"master": "Master level", "phones": "Headphones level", "cue_mix": "Headphones mix", "aux": "Aux level"}[i],
        label=t,
        **(dict(scale=dict(arc=True, arc_r_mm=12.1, color=WHITE)) if i == "master" else {}),
    )
    P.place("knob_ring", f"mixer.{i}_ring", *q(KX[1], y, "RMIX"), H, parent="cover")
P.put("key_rec", "mixer.rec", q(229.85, 178.95, "RFAD"), "mixer", "Record", cap_text="♪", label="REC", light="#4d7dff")
P.put("encoder", "mixer.browse", q(229.8, 206.0, "RFAD"), "mixer", "Track selection, press to open", style="encoder smooth")
P.place("encoder_ring", "mixer.browse_ring", *q(229.8, 206.0, "RFAD"), H, parent="cover")
P.put("led_window", "mixer.led_ios", q(229.9, 233.4, "RFAD"), "mixer", "Status light iOS / USB", label="iOS/USB")
P.put("led_window", "mixer.led_cntrl", q(229.9, 249.8, "RFAD"), "mixer", "Status light control", label="CNTRL")
P.put(
    "fader_cap",
    "mixer.crossfader",
    q(229.8, 301.8, "RFAD"),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=q(0, 301.8)[1], x0=q(203.0, 0)[0], x1=q(257.3, 0)[0], w=sz(6.2)),
    scale=dict(
        x0=v(X(207)),
        x1=v(X(252.4)),
        y0=v(Y(288.2)),
        y1=v(Y(315.8)),
        ticks=5,
        major_every=2,
        line_mm=0.35,
        major_line_mm=0.4,
        color="#8b9298",
    ),
)

# ---- front wall ------------------------------------------------------------------------------------------------------------
f_ = lambda x, z, t=0.3: (
    photo(x, FR, "laid flat through the solved camera", t),
    photo(z, FR, "laid flat through the solved camera", t),
)
FY = dict(face="front", face_y=WF)
P.put("jack_635", "front.mic", f_(26.1, 15.2), "front", "Microphone in", label="MIC", **FY)
P.put("mic_knob", "front.mic_level", f_(46.0, 15.0), "front", "Microphone level", label="LEVEL", **FY)
P.put("jack_35", "front.phones_35", f_(413.7, 15.25), "front", "Headphones 3.5 mm", **FY)
P.put("jack_635", "front.phones_635", f_(433.3, 15.2), "front", "Headphones 6.35 mm", label="PHONES", **FY)
for i, (x, z) in enumerate(((13.9, 15.2), (59.3, 15.2))):
    P.place(
        "wall_screw",
        f"front_screw_{i + 1}",
        photo(x, FR, "middle", 0.3),
        WF,
        photo(z, FR, "middle", 0.3),
        face="front",
        parent="tray",
    )
# ---- rear wall: r = distance from the left as you look at the rear; x = 460 - r -------------------------------------------------
r_ = lambda r, z, t=0.4: (
    photo(round(460 - r, 2), RE, "laid flat through the solved camera", t),
    photo(z, RE, "laid flat through the solved camera", t),
)
RY = dict(face="rear", face_y=WR)


def back(part, id, r, z, name, **k):
    P.put(part, id, r_(r, z), "rear", name, **RY, **k)


back("kensington", "rear.lock", 22.2, 14.5, "Security slot")
back("ground_post", "rear.ground", 46.0, 28.6, "Ground post", label="GND")
back("rca", "rear.aux_r", 60.0, 17.0, "Aux in, right", label="R", style="rca_red")
back("rca", "rear.aux_l", 74.8, 17.0, "Aux in, left", label="L", style="rca_white")
back("slide_switch", "rear.aux_switch", 92.4, 13.4, "Aux in: phono or line", label="PH", sublabel="LN")
back("rca", "rear.master_rca_r", 113.7, 17.0, "Master out unbalanced, right", label="R", style="rca_red")
back("rca", "rear.master_rca_l", 128.6, 17.0, "Master out unbalanced, left", label="L", style="rca_white")
back("xlr_male", "rear.master_xlr_r", 160.0, 22.1, "Master out balanced, right", label="R")
back("xlr_male", "rear.master_xlr_l", 193.9, 22.1, "Master out balanced, left", label="L")
back("slide_switch", "rear.eq_preset", 223.2, 13.5, "EQ preset: filter or classic", label="EQ PRESET")
back("dimmer_knob", "rear.led_dimmer", 246.1, 15.5, "LED dimmer", label="LED DIMMER")
back("mini_din", "rear.ios", 346.3, 15.1, "iOS connection", label="iOS Connection")
back("usb_b", "rear.usb", 370.7, 14.1, "USB to computer", label="USB (PC/MAC)")
back("dc_in", "rear.dc_in", 396.2, 14.2, "Mains adapter", label="DC IN")
back("power_button", "rear.power", 411.0, 15.4, "Power", label="POWER")
for i, (r, z) in enumerate(((150.1, 31.9), (169.6, 11.9), (184.0, 31.9), (203.4, 11.9))):
    x, z = r_(r, z)
    P.place("wall_screw", f"xlr_screw_{i + 1}", x, WR, z, face="rear", parent="tray")
x, z = r_(385.5, 28.35)
P.place("cable_clamp", "cable_clamp", x, WR, z, face="rear", parent="tray")
x, z = r_(385.0, 32.3)
P.place("clamp_screw", "clamp_screw", x, WR - 1.2, z, face="rear", parent="cable_clamp")


# ---- print on the top ------------------------------------------------------------------------------------------------------
def B(x0, y0, x1, y1):
    return [v(X(x0)), v(Y(y0)), v(X(x1)), v(Y(y1))]


def say(t, x0, x1, y0, y1, src="RMIX", color=WHITE, **k):
    P.print("printed_text", B(x0, y0, x1, y1), src, text=t, size_mm=round((y1 - y0) * S, 2), color=color, **k)


def phones(x, y, r, w, leg, up=-1):  # band and two ear pads as filled outlines
    arc = lambda q, a0, a1: [
        [v(x + q * math.sin(math.radians(a))), v(y + up * q * math.cos(math.radians(a)))] for a in range(a0, a1 + 1, 15)
    ]
    pad = lambda e: [
        [v(x + e * a), v(y - up * b)]
        for a, b in (
            (r + 0.1, -0.3),
            (r + 0.1, leg),
            (r - 1.1 * w, leg + 0.3),
            (r - 1.7 * w, leg - 0.3),
            (r - 1.4 * w, 0.5),
            (r - w, -0.3),
        )
    ]
    return [arc(r, -90, 90) + arc(r - w, -90, 90)[::-1], pad(-1), pad(1)]


def tag(t, x0, x1, y0, y1, src="RFAD", **k):
    P.print(
        "printed_box",
        B(x0, y0, x1, y1),
        src,
        text=t,
        text_color=INK,
        color=TAG,
        corner_r=0,
        note="grey field, dark letters: second use with SHIFT",
        **k,
    )


def bar(x0, y0, x1, y1, src="TOP", w=0.4, color=DIM, **k):
    P.print("printed_line", B(x0, y0, x1, y1), src, color=color, line_mm=w, **k)


def dots(x0, y0, x1, y1, src="RMIX", skip=lambda x, y: False, step=0.795, **k):
    nx, ny = round((x1 - x0) / step), round((y1 - y0) / step)
    P.print(
        "printed_dots",
        B(x0, y0, x1, y1),
        src,
        points=[
            [v(X(x0 + (x1 - x0) * i / nx)), v(Y(y0 + (y1 - y0) * j / ny))]
            for j in range(ny + 1)
            for i in range(nx + 1)
            if not skip(x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny)
        ],
        dot_mm=0.42,
        color="#6f7a82",
        note="field of fine dots, 0.78 mm apart",
        **k,
    )


inside = lambda x0, x1, y0, y1: (lambda x, y: x0 - 0.3 < x < x1 + 0.3 and y0 - 0.3 < y < y1 + 0.3)
for x in (184.0, 276.1):
    bar(x - 0.22, 42, x + 0.22, 321.5, w=0.43, note="line between deck and mixer")
for x in (214.8, 245.2):
    bar(x - 0.2, 42, x + 0.2, 94, w=0.4)
    bar(x - 0.2, 131.5, x + 0.2, 170, w=0.4)
for t, x0, x1, f in (
    ("CH-1", 195.6, 203.6, (185.4, 213.2)),
    ("MASTER", 222.5, 237.5, (215.4, 243.8)),
    ("CH-2", 256.5, 264.8, (246.4, 273.8)),
):
    dots(f[0], 42.3, f[1], 48.7, skip=inside(x0, x1, 44.3, 46.8))
    say(t, x0, x1, 44.3, 46.8, bold=True)
for i, dx in enumerate((0, 61.2)):
    say("GAIN", 196 + dx, 203 + dx, 52, 53.9)
    say("HIGH", 196 + dx, 203 + dx, 82.3, 84.3)
    say("LOW", 192.9 + dx, 198.9 + dx, 112.5, 114.7)
    say("[MID]", 199.6 + dx, 206.1 + dx, 112.5, 114.7, weight="light")
    x = KX[0] + dx if i == 0 else KX[2]

    def off(a, b, x=x, dx=dx):
        return (
            math.hypot(a - x, b - KY[3]) < 12.5
            or inside(190.2 + dx, 208.8 + dx, 142.3, 144.8)(a, b)
            or inside(188.3 + dx, 193.5 + dx, 168.8, 170.7)(a, b)
            or inside(205.3 + dx, 210.9 + dx, 168.8, 170.7)(a, b)
        )

    dots(185.4 + dx, 142.0, 213.2 + dx, 171.2, skip=off)
    say("FILTER", 190.2 + dx, 201.1 + dx, 142.3, 144.8, bold=True)
    say("[LOW]", 201.9 + dx, 208.8 + dx, 142.3, 144.8, weight="light")
    say("LPF", 188.3 + dx, 193.5 + dx, 168.8, 170.7)
    say("HPF", 205.3 + dx, 210.9 + dx, 168.8, 170.7)
    say("−∞", 189.7 + dx, 194.3 + dx, 77.7, 79.5)
    say("max", 204.6 + dx, 209.8 + dx, 77.7, 79.5)
    for y in (107.9, 138.1):
        say("min", 189.7 + dx, 194.3 + dx, y, y + 2)
        say("max", 204.6 + dx, 209.8 + dx, y, y + 2)
for t, x0, x1, y in (("PHONES", 224.2, 235.9, 82.3), ("CUE MIX", 224, 236, 112.5), ("AUX", 227.1, 232.9, 142.7)):
    say(t, x0, x1, y, y + 2)
for y in (77.7, 107.9, 168.8):
    say("−∞", 220.2, 224.8, y, y + 1.9)
    say("max", 235.1, 240.4, y, y + 1.9)
say("cue", 220.2, 224.8, 138.1, 140.2)
say("mst", 235.4, 240, 138.1, 140.2)
for x, y in [(KX[j], KY[i]) for i in range(4) for j in range(3)]:
    a, b = v(X(x)), v(Y(y))
    r = 11.5
    if (x, y) in ((KX[1], KY[0]), (KX[0], KY[3]), (KX[2], KY[3])):
        r = 11.8 if y == KY[3] else 12.1
        P.print(
            "printed_arc",
            [v(a - r), v(b - r), v(a + r), v(b + r)],
            "RMIX",
            centre=[a, b],
            r_outer=r,
            arcs=[dict(a0=-149, a1=149, w0=0.4, w1=0.4)],
            color=WHITE,
        )
    elif x != KX[1]:
        P.print(
            "printed_dots",
            [v(a - r), v(b - r), v(a + r), v(b + r)],
            "RMIX",
            centre=[a, b],
            r_mm=11.2,
            dot_mm=0.75,
            angles_deg=list(range(-150, 151, 30)),
            color=WHITE,
        )
for x0, x1, c in ((213, 216.3, 214.8), (243.5, 246.8, 245.2)):
    say("EQ", x0, x1, 111.2, 113.3, color=DIM)
    o = 1 if c < 230 else -1  # bracket that ties HIGH and LOW: from the last dot to the line between the columns, round corner
    for y0, y1, e in ((97.0, 110.4, 1), (127.33, 114.1, -1)):
        pts = [
            [v(X(c - o * 2.6)), v(Y(y0))],
            [v(X(c - o * 1.0)), v(Y(y0))],
            [v(X(c - o * 0.3)), v(Y(y0 + e * 0.3))],
            [v(X(c)), v(Y(y0 + e))],
            [v(X(c)), v(Y(y1))],
        ]
        xs, ys = [a for a, _ in pts], [b for _, b in pts]
        P.print(
            "printed_path",
            [v(min(xs) - 0.2), v(min(ys) - 0.2), v(max(xs) + 0.2), v(max(ys) + 0.2)],
            "RMIX",
            points=pts,
            line_mm=0.35,
            color=DIM,
            note="bracket that ties HIGH and LOW",
        )
# mixer keys
for x in (199.2, 260.4):
    tag("PREVIEW", x - 7.8, x + 7.8, 190.3, 194) if x < 230 else tag("QUEUE", x - 7.8, x + 7.8, 190.3, 194)
tag("REC", 225.6, 234.1, 184.7, 187.4)
for x in (214.7, 245.4):
    P.print(
        "printed_icon",
        B(x - 2.1, 181.8, x + 2.1, 186.2),
        "RFAD",
        icon="headphones",
        color=WHITE,
        outlines=phones(X(x), Y(183.9), 2.0, 0.55, 2.0),
    )
P.print(
    "printed_arc",
    B(229.8 - 17.4, 206 - 17.4, 229.8 + 17.4, 206 + 17.4),
    "RFAD",
    centre=[v(X(229.8)), v(Y(206.0))],
    r_outer=17.12,
    arcs=[dict(a0=-180, a1=180, w0=2.6, w1=2.6)],
    color=TAG,
    note="grey ring round the encoder; a grey band joins it to both LOAD keys",
)
P.print(
    "printed_fill",
    B(184.4, 197.4, 275.7, 214.7),
    "RFAD",
    color=TAG,
    corner_r=0,
    note="grey band from jog well to jog well, under both LOAD keys and the encoder",
)
for t0, t1, rot in ((186.1, 189.2, -90), (270.4, 273.5, 90)):
    P.print(
        "printed_box",
        B(t0, 203.0, t1, 209.2),
        "RTOP",
        text="TAB",
        text_color=TAG,
        color=INK,
        corner_r=0,
        rot_deg=rot,
        note="dark field with grey letters, read from the bottom up on the left and from the top down on the right; a tiny arrow points to the jog",
    )
for x0, x1 in ((208.8, 210.2), (249.9, 251.3)):
    bar(x0, 183.95, x1, 184.25, "RTOP", w=0.3)
# faders
for x, nx in ((199.6, 216.8), (260.5, 242.8)):
    tag("FADER START", x - 14.3, x + 14.2, 219, 222.5)
    for i in range(11):
        y = 230.97 + 4.539 * i
        say(str(10 - i), nx - (1.5 if i == 0 else 0.75), nx + (1.5 if i == 0 else 0.75), y - 0.85, y + 0.85, "RFAD", color=DIM)
say("iOS/USB", 225.2, 234.7, 227.8, 229.6, "RFAD")
say("CNTRL", 226.2, 233.7, 244.7, 246.3, "RFAD")
say("<A", 190.5, 195.5, 299.7, 304, "RFAD")
say("B>", 264, 269, 299.7, 304, "RFAD")
P.brand(B(216, 280.3, 243.8, 284), "RFAD", "model name under the status lights")
# decks
for s, n, slotx, heads, mx, tr, jx, dash, pw in (
    (
        "left",
        1,
        24.6,
        ((50, 91), (132.5, 173.5), (92.3, 131)),
        (61.5, 95.0, 128.6, 162.2),
        (53.8, 85.75, 118.1, 150.5),
        101.35,
        1,
        11,
    ),
    (
        "right",
        2,
        435.3,
        ((286, 327), (368, 409), (328.5, 367)),
        (297.7, 331.3, 364.9, 398.3),
        (309.0, 341.1, 373.4, 405.6),
        358.6,
        -1,
        420.8,
    ),
):
    for x0, x1 in heads[:2]:
        bar(x0, 46.5, x1, 47.5, "RPAD", w=0.98, color=WHITE)
    say("PERFORMANCE MODES", *heads[2], 45.7, 48.6, "RPAD", bold=True)
    for x, t in zip(mx, ("SAMPLER", "BOUNCE LOOP", "JOG FX", "SLICE LOOP")):
        P.print(
            "printed_frame",
            B(x - 13.85, 62.75, x + 13.85, 66.7),
            "RPAD",
            color=WHITE,
            line_mm=0.3,
            note="thin frame, second use with SHIFT",
        )
        half = {"SAMPLER": 7.4, "BOUNCE LOOP": 11.2, "JOG FX": 5.6, "SLICE LOOP": 9.4}[t]
        say(t, x - half, x + half, 63.6, 65.9, "RPAD")
    tag("VEL", *((76.5, 79.5) if n == 1 else (313, 316)), 52.3, 60, "RPAD", rot_deg=-90)
    dots(pw + 0.3, 134, pw + 27.8, 140, "TOP", skip=inside(slotx - 4.2, slotx + 4.2, 135.7, 138.4))
    say("PITCH", slotx - 4.2, slotx + 4.2, 135.7, 138.4, "TOP", bold=True)
    for k, t in zip(((16.0, 32.95), (426.3, 443.3))[n - 1], ("LOCK", "MATCH")):
        P.print(
            "printed_fill",
            B(k - 5.25, 152.5, k + 5.25, 158.7),
            "TOP",
            color=TAG,
            corner_r=0,
            note="grey field, dark letters on two lines: second use with SHIFT",
        )
        say("KEY", k - 2.7, k + 2.7, 153.2, 155.2, "TOP", color=INK)
        half = 3.6 if t == "LOCK" else 4.4
        say(t, k - half, k + half, 156.1, 158.1, "TOP", color=INK)
    sx = (11.7, 447.8)[n - 1]
    P.print(
        "printed_dots",
        B(sx - 1.75, 20.27, sx + 1.75, 124.95),
        "TOP",
        points=[[v(X(sx)), v(Y(22.02))], [v(X(sx)), v(Y(123.2))]],
        dot_mm=3.4,
        color=WHITE,
        note="filled circles with a dark minus and plus at the ends of the pitch scale",
    )
    P.print(
        "printed_lines",
        B(sx - 1.1, 21.85, sx + 1.1, 124.3),
        "TOP",
        points=[
            [v(X(sx - 1.1)), v(Y(22.02)), v(X(sx + 1.1)), v(Y(22.02))],
            [v(X(sx - 1.1)), v(Y(123.2)), v(X(sx + 1.1)), v(Y(123.2))],
            [v(X(sx)), v(Y(122.1)), v(X(sx)), v(Y(124.3))],
        ],
        line_mm=0.4,
        color=INK,
    )
    zx = (38.2, 421.5)[n - 1]
    P.print(
        "printed_dots",
        B(zx - 0.9, 71.5, zx + 0.9, 73.3),
        "TOP",
        points=[[v(X(zx)), v(Y(72.4))]],
        dot_mm=1.7,
        color=WHITE,
        note="middle of the pitch scale",
    )
    for x, t in zip(tr, ("SET GRID", "SLIP", "|◁", "BRAKE")):
        tag(t, x - 7.75, x + 7.75, 317.3, 320.3)
    a, b = v(X(jx)), v(Y(214.2))
    a0, a1 = ((243, 253), (107, 117))[n - 1]
    P.print(
        "printed_arc",
        [v(a - 87.1) if n == 1 else v(a + 74), v(b + 24), v(a - 74) if n == 1 else v(a + 87.1), v(b + 40)],
        "TOP",
        centre=[a, b],
        r_outer=87.1,
        arcs=[dict(a0=a0, a1=a1, w0=3.4, w1=3.4)],
        color=TAG,
        note="grey field that follows the jog, dark letters SEEK",
    )
    P.print(
        "printed_arc_text",
        [v(a - 86.5) if n == 1 else v(a + 75), v(b + 24), v(a - 75) if n == 1 else v(a + 86.5), v(b + 40)],
        "TOP",
        text="SEEK",
        centre=[a, b],
        r_mm=84.6,
        from_deg=a0 + 1.5,
        to_deg=a1 - 1.5,
        size_mm=1.9,
        color=INK,
    )
    for q0, q1 in (((228, 242), (254, 262)), ((98, 106), (118, 132)))[n - 1]:
        P.print(
            "printed_arc",
            [v(a - 82.4) if n == 1 else v(a + 60), v(b + 11), v(a - 60) if n == 1 else v(a + 82.4), v(b + 56)],
            "TOP",
            centre=[a, b],
            r_outer=82.4,
            arcs=[dict(a0=q0, a1=q1, w0=0.35, w1=0.35)],
            color=DIM,
            arrow_head="at the end away from SEEK",
            note="thin arrow of the SEEK field",
        )
    for i in range(8):
        x = (44.6, 360.3)[n - 1] + i * 6.957
        P.print(
            "printed_line",
            B(x, 34.35, x + 6.2, 34.85),
            "KORN",
            color=WHITE,
            line_mm=0.5,
            note="short dash beside the tablet slot",
            level=0.1,
        )
P.brand(B(47.7, 21.3, 97.7, 29.8), "KORN", "maker logo left of the tablet slot")
P.brand(B(363, 19.7, 412, 30), "KORN", "software partner logo right of the tablet slot")
P.brand(B(9.5, 293, 40.5, 297.5), "TOP", "product line name, left front corner")
P.brand(B(424.5, 290.7, 444.8, 298.5), "TOP", "software partner logo, right front corner")
for s, jx in (("left", 101.35), ("right", 358.6)):
    P.brand(B(jx - 20, 194.2, jx + 20, 234.2), "CLOSE", f"maker logo on the metal disc of the {s} jog wheel", level=8.4)
say("POWER", 39, 49, 7.3, 9.5, "TOP")
bar(44.2, 3.6, 44.6, 6.4, "TOP", color=WHITE)

# ---- print on the front and rear wall ---------------------------------------------------------------------------------------
LEVEL = dict(front=round(float(WF) - float(D), 2), rear=-float(WR))  # mm behind the outer edge of the unit: the walls stand back


def wall(t, x0, x1, z0, z1, face="front", color=WHITE, **k):
    if face == "rear":
        x0, x1 = 460 - x1, 460 - x0
    P.print(
        "printed_text",
        [v(x0), z0, v(x1), z1],
        FR if face == "front" else RE,
        face=face,
        level=LEVEL[face],
        text=t,
        size_mm=round(z1 - z0, 2),
        color=color,
        **k,
    )


def path(pts, face="front", w=0.4, color=WHITE, **k):
    if face == "rear":
        pts = [[v(460 - x), z] for x, z in pts]
    xs, zs = [a for a, _ in pts], [b for _, b in pts]
    P.print(
        "printed_line" if len(pts) == 2 else "printed_path",
        [v(min(xs) - w / 2), v(min(zs) - w / 2), v(max(xs) + w / 2), v(max(zs) + w / 2)],
        FR if face == "front" else RE,
        face=face,
        level=LEVEL[face],
        points=pts,
        line_mm=w,
        color=color,
        **k,
    )


def spots(pts, face="front", d=0.9, **k):
    if face == "rear":
        pts = [[v(460 - x), z] for x, z in pts]
    xs, zs = [a for a, _ in pts], [b for _, b in pts]
    P.print(
        "printed_dots",
        [v(min(xs) - d / 2), v(min(zs) - d / 2), v(max(xs) + d / 2), v(max(zs) + d / 2)],
        FR if face == "front" else RE,
        face=face,
        level=LEVEL[face],
        points=pts,
        dot_mm=d,
        color=k.pop("color", WHITE),
        **k,
    )


def grid(x0, x1, z0, z1, no):
    spots(
        [
            [v(x0 + 0.79 * i), v(z0 + 0.79 * j)]
            for i in range(int((x1 - x0) / 0.79) + 1)
            for j in range(int((z1 - z0) / 0.79) + 1)
            if not (no[0] - 0.3 < x0 + 0.79 * i < no[1] + 0.3 and no[2] - 0.3 < z0 + 0.79 * j < no[3] + 0.3)
        ],
        d=0.42,
        color="#6f7a82",
        note="field of fine dots",
    )


grid(22.6, 51.0, 30.1, 34.8, (33.2, 39.7, 31.0, 33.7))
wall("MIC", 33.2, 39.7, 31.0, 33.7, bold=True)
wall("MIC", 24.2, 28.2, 25.7, 27.7)
wall("LEVEL", 42.5, 49.6, 25.7, 27.7)
path([[31.0, 26.8], [39.7, 26.8]])
path([[46.0, 21.6], [46.0, 25.4]])
wall("0", 40.7, 42.2, 6.3, 8.0)
wall("10", 49.0, 51.4, 6.3, 8.0)
spots([[42.9, 8.7], [49.1, 8.7]])
grid(408.4, 437.4, 30.4, 35.0, (415.4, 429.2, 31.3, 34.2))
wall("PHONES", 415.4, 429.2, 31.3, 34.2, bold=True)
path([[417.2, 15.5], [428.7, 15.5]])
P.print(
    "printed_icon",
    [419.3, 22.2, 425.6, 28.5],
    FR,
    face="front",
    level=LEVEL["front"],
    icon="headphones",
    color=WHITE,
    outlines=phones(422.45, 25.4, 3.05, 0.8, 3.0, up=1),
)
P.brand([205, 20, 254, 28.6], FR, "maker logo", face="front", level=LEVEL["front"])
P.brand([207, 11.5, 252, 19], FR, "model name", face="front", level=LEVEL["front"])
for a in (
    ("GND", 40, 48, 21, 23),
    ("AUX IN", 63, 71.6, 27.3, 29.7),
    ("R", 59.2, 60.9, 23.3, 25.3),
    ("L", 74.1, 75.5, 23.3, 25.3),
    ("PH", 88, 90.8, 18.2, 20),
    ("LN", 94, 96.6, 18.2, 20),
    ("MASTER UNBALANCED", 107.3, 134.5, 29.1, 31.2),
    ("R", 112.9, 114.6, 23.3, 25.3),
    ("L", 127.9, 129.3, 23.3, 25.3),
    ("MASTER BALANCED", 164.4, 189, 34.6, 36.8),
    ("R", 149, 151, 11.2, 13.3),
    ("L", 183.3, 184.7, 11.2, 13.3),
    ("FILTER EQ", 211.7, 221, 6.6, 8.8),
    ("[CLASSIC EQ]", 224.5, 237, 6.6, 8.8),
    ("0", 242.0, 243.5, 9.1, 10.9),
    ("10", 248.6, 251, 9.1, 10.9),
    ("iOS Connection", 337.2, 355, 4.2, 6.6),
    ("USB (PC/MAC)", 362, 379.5, 4, 6.5),
    ("DC IN", 392.8, 400, 20.4, 22.6),
    ("12V", 388.1, 392.5, 3.9, 6.0),
    ("2.5A", 399.8, 404.9, 3.9, 6.0),
    ("ON", 419.8, 423.3, 18.5, 20.5),
    ("OFF", 419.2, 423.7, 13.8, 15.8),
    ("POWER", 407.8, 416.6, 5, 7.2),
):
    wall(*a, face="rear")
wall("EQ PRESET", 216.5, 230, 17.7, 19.8, "rear", color=CYAN)
path([[73.8, 28.5], [91.8, 28.5], [91.8, 20.5]], "rear")
spots([[89.5, 17.3], [95.4, 17.3]], "rear", 0.8)
spots([[218.6, 9.9], [228, 9.9]], "rear", 0.8)
spots([[243.7, 11.4], [249, 11.4]], "rear", 0.8)
P.print(
    "printed_fill",
    [v(460 - 253), 20.4, v(460 - 239.3), 25.1],
    RE,
    face="rear",
    level=LEVEL["rear"],
    color=WHITE,
    corner_r=0.8,
    note="white field, upper corners round",
)
wall("LED", 244.1, 248.1, 22.8, 24.3, "rear", color="#8d8d8d")
wall("DIMMER", 242.4, 250.1, 21.0, 22.5, "rear", color="#8d8d8d")
path([[246.15, 19.4], [246.15, 20.4]], "rear")
path([[392.9, 5.5], [399.3, 5.5]], "rear", 0.4)
[path([[a, 4.3], [a + 1.6, 4.3]], "rear", 0.4) for a in (392.9, 395.3, 397.7)]  # sign for direct current
path([[391.0, 7.4], [392.8, 7.4]], "rear", 0.4)
path([[393.4, 7.4], [399.1, 7.4]], "rear", 0.4)
spots([[396.4, 7.4]], "rear", 1.9)
path([[399.6, 7.4], [401.4, 7.4]], "rear", 0.4)
path([[400.5, 6.5], [400.5, 8.3]], "rear", 0.4)  # polarity: plus on the pin
P.print(
    "printed_icon",
    [v(460 - 423.7), 10.9, v(460 - 419.2), 18.2],
    RE,
    face="rear",
    level=LEVEL["rear"],
    icon="button in (upper) and button out (lower)",
    color=WHITE,
    outlines=[
        [
            [v(460 - a), b]
            for a, b in (
                (419.2, z),
                (423.7, z),
                (423.7, z + 0.65),
                (422.7, z + 0.65),
                (422.7, z + t),
                (420.2, z + t),
                (420.2, z + 0.65),
                (419.2, z + 0.65),
            )
        ]
        for z, t in ((16.75, 1.45), (10.9, 2.6))
    ],
)
P.print(
    "printed_icon",
    [v(460 - 24.2), 19.0, v(460 - 20.2), 23.3],
    RE,
    face="rear",
    level=LEVEL["rear"],
    icon="padlock (draw a plain one)",
    color=WHITE,
    outline=[
        [v(460 - 24.2), 19.0],
        [v(460 - 20.2), 19.0],
        [v(460 - 20.2), 21.6],
        [v(460 - 20.9), 21.6],
        [v(460 - 20.9), 23.0],
        [v(460 - 23.5), 23.0],
        [v(460 - 23.5), 21.6],
        [v(460 - 24.2), 21.6],
    ],
)
for r0, r1, z0, z1, w in (
    (256, 306.5, 26.3, 34.8, "maker logo"),
    (308, 361, 26, 34.7, "software partner logo"),
    (257, 307, 16.5, 25.5, "three lines with name and address of the maker"),
    (418, 446, 24, 34.5, "approval marks (CE, FCC, bin)"),
    (364.5, 377.5, 21.8, 26.7, "USB certification logo"),
):
    P.brand([v(460 - r1), z0, v(460 - r0), z1], RE, w, face="rear", level=LEVEL["rear"])

# ---- supplied, spares, words --------------------------------------------------------------------------------------------------
P.spare(
    "fader_cap",
    "236827",
    "https://www.fullcompass.com/prod/519641-reloop-236827-crossfader-knob-for-beatpad-2",
    "https://www.fullcompass.com/prod/519641-reloop-236827-crossfader-knob-for-beatpad-2",
    "crossfader knob for the Beatpad 2; the shop turned the tool away, link only",
)
P.gaps = [
    "Inside: no picture of an open unit and no exploded view was found (maker page, manuals, review, spare part shops, used listings searched).",
    "Left and right end: no straight picture was found. The right end was laid flat from two solved three-quarter pictures; the left end is only seen at a steep angle and is taken as its mirror image.",
    "Height: 42 mm is the published height; taken as desk to top face, because the feet and walls then come out at 2.3 mm and 0.7 mm. A photo of the feet gives 3.8 +- 1.2 mm.",
    "Depth of the tablet slot (more than 10 mm, 16 mm taken), of the jog well, of the finger scoops and of the screw places: estimated.",
    "Thickness and material of the top cover and of the bottom tray: estimated. The review only says that metal and plastic are used.",
    "Maker pictures and real unit differ: early renders show other GAIN scales, other names beside the two status lights, and 1.5 A in place of 2.5 A at the DC socket. The packet follows the real unit.",
    "The mains adapter, the USB cable and the iPad and iPhone cables that come in the box were not measured.",
    "Front and rear lettering lies on the set-back walls, 3.5 mm behind the outer edge (level -3.5). The front depth is measured; the rear depth is taken as equal to the front, +- 0.8 mm.",
    "Exact colours: read from photos, not from a colour chart.",
]
P.brief = dict(
    summary="Black two-deck controller with a tablet slot at the rear, two large glowing jog wheels with 28 finger scoops, 16 RGB pads and a two-channel mixer in the middle.",
    start_from="Any two-deck build with a flat top; no measured sister unit of this maker with the same parts exists yet.",
    new_shapes=[
        "Bridge-shaped shell: the end walls reach lower than the front and rear wall, long upper edges of the ends rounded 9 mm.",
        "Jog wheel: sloping translucent rim with 28 round scoops, light ring, grooved plate, spun metal disc, all in a black well with a round lip.",
        "Pitch cap: a saddle with a narrow ridge.",
        "Keys: pale translucent frame with a dark printed plate, in a black bevelled opening.",
        "Gloss black panel with an 245 mm long tablet slot.",
    ],
    look_first=[
        "HERO: the best real picture, 5035 px.",
        "CLOSE: surface of jog wheel, keys and cover.",
        "RREAR and RFRONT: sockets.",
    ],
    watch=[
        "Unlit keys are pale blue-grey, not white.",
        "Never draw the maker or software logo; zones are blank.",
        "Straight-on shop pictures show the outline of the foot (460 mm) at the scale of the foot; the top face lies nearer to the camera, so its places come out 1.5 % smaller than such a picture seems to say.",
        "The black bevel round the pads (pad_rim) also runs round every key, 1.3 mm wide.",
    ],
)
P.play = [
    "HOT CUE, AUTO LOOP, TOUCH FX, SLICER: choose what the eight pads do; with SHIFT the second use printed below.",
    "Pads: velocity sensitive.",
    "Jog: scratch on the top, nudge on the rim; with SHIFT seek.",
    "PITCH fader and − / + keys: tempo and pitch bend; with SHIFT key lock and key match.",
    "SYNC, SET, JUMP, play / pause: transport; with SHIFT set grid, slip, back to start, brake.",
    "GAIN, HIGH, LOW, FILTER: channel sound; the names in brackets are for the classic EQ setting at the rear.",
    "Encoder: choose a track; LOAD 1 and 2 load it.",
    "Channel faders and crossfader: mix.",
    "LED DIMMER at the rear: brightness of the lights.",
]
P.flat_file(
    "TOP",
    "work/flat.json",
    note="The picture is squeezed sideways differently from its height; its box is therefore the outline at the foot of the walls, see the scale note in packet.py.",
)
for k, f in (("HERO", "hero"), ("MHERO", "mhero"), ("RFRONT", "front"), ("RREAR", "rear")):
    if os.path.exists(os.path.join(str(P.raw), f"work/cam-{f}.json")):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
