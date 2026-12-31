"""Numark NS6II packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

x counts from the left end of the case, y from its rear edge toward the player, z up from the desk, h up from the top face.
The right deck is the left one mirrored about x = 284, only the FX group, the pad mode keys and the pads are shifted instead."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-ns6ii"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
G, Q = "manual/NS6II-UserGuide-v1.1.pdf", "manual/NS6II_-_Quickstart_Guide_-_v1.1.pdf"
P.source("G6", G, page=6, title="User guide v1.1 p.6: top view drawing", tag="drw", tol=0.25)
P.source("G15", G, page=15, title="User guide v1.1 p.15: front view drawing and the jog display", tag="drw", tol=0.15)
P.source("G16", G, page=16, title="User guide v1.1 p.16: rear view drawing", tag="drw", tol=0.15)
P.source("G7", G, page=7, title="User guide v1.1 p.7: mixer controls")
P.source("G8", G, page=8, title="User guide v1.1 p.8: playback controls")
P.source("G9", G, page=9, title="User guide v1.1 p.9: pads")
P.source("G13", G, page=13, title="User guide v1.1 p.13: navigation and pitch controls")
P.source("G14", G, page=14, title="User guide v1.1 p.14: effect controls")
P.source("G73", G, page=73, title="User guide v1.1 p.73: technical specifications (no sizes)")
P.source("QS", Q, title="Quickstart guide v1.1")
for k, f, t in (
    ("ORTHO", "ortho", "straight from above"),
    ("HERO", "angle", "three-quarter view"),
    ("FRONT", "front", "front"),
    ("REAR", "rear", "rear"),
):
    P.source(k, f"numark_NS6II_{f}_3000x1875_web.jpg", title=f"Maker render, {t}, 3000 px", tag="photo", tol=0.3)
for k, f, t in (
    ("SFLAT", "top-down-flat", "straight from above"),
    ("SANGLE", "top-down-angle", "three-quarter view"),
    ("SHERO", "hero-shot", "straight from above on dark ground"),
    ("SFRONT", "front", "front"),
    ("SREAR", "reverse", "rear"),
):
    P.source(k, f"sera_numark-ns6II-{f}-xl.jpg", title=f"Serato hardware page, {t}, 1800 px", tag="photo", tol=0.4)
P.source("VDJ", "virtualdj_Layout.png", title="VirtualDJ manual, numbered top view")
BON = {
    1: "whole unit from the front, high",
    2: "whole unit from the front left corner",
    3: "mixer and both jogs",
    4: "left jog with its finger grooves and display",
    5: "crossfader plate and fader caps",
    6: "left pads and transport keys",
    7: "whole rear side",
    8: "rear, microphone, booth and master sockets",
    9: "rear, power, USB and line sockets",
    10: "whole front side",
    11: "front, headphone side and right roll bar",
    12: "front, microphone knobs and left roll bar",
    20: "browse knob, load keys, A and B keys",
    21: "mixer and right jog",
    22: "middle of the top, both displays lit",
    23: "pitch fader of the left deck",
    24: "filter knobs and assign switches",
    25: "mixer with a hand",
    26: "rear left corner of the top",
    27: "rear right corner of the top",
    30: "whole unit from the front, middle height",
}
for n, t in BON.items():
    P.source(f"B{n:02}", f"bonedo_{n:02}_Numark_NS6II.jpg", title=f"Bonedo test, photo: {t}", tag="photo", tol=0.5)
YT = dict(
    UNDER=("maxres2_930498", "bottom", "unboxing video, still: the whole underside held up"),
    INSIDE=("maxres1", "inside", "fader repair video, still: rear side with the case sheet taken off"),
    FADER=("maxres2_e93f38", "inside", "fader repair video, still: a channel fader taken apart"),
    XF1=("maxres1_b6e74f", "detail", "fader swap video, still: crossfader plate and fader caps"),
    XF2=("maxres2_e61a55", "inside", "fader swap video, still: crossfader hanging under its plate"),
    XF3=("maxres3_59d7ed", "inside", "fader swap video, still: opening under the crossfader plate"),
    YLEFT=("maxres2_889fa9", "angle", "review video, still: whole unit from the front left corner, silver left end"),
    YLEFT2=("maxresdefault_e23251", "angle", "review video, still: left deck and left end, pads lit"),
    YTOP=("maxres2_5c9bda", "top", "review video, still: whole real unit straight from above, lit"),
    YEND=("maxres3_9a4657", "angle", "maker mix video, still: rear right corner, right end with its screws"),
    YFRONT=("maxres3", "detail", "maker overview video, still: left pads and front panel close up (early unit)"),
    YPADS=("maxres2_b694aa", "detail", "review video, still: left pads and front panel"),
    YPADR=("maxres3_6902f2", "detail", "review video, still: right pads in several colours"),
    YMIX=("maxresdefault", "top", "maker overview video, still: middle of the unit from above, meters lit"),
)
for k, (f, _, t) in YT.items():
    P.source(k, f"ytimg_{f}.jpg", title=t[0].upper() + t[1:], tag="photo", tol=1.0)
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/numark-ns6-ii-test/3",
    title="Bonedo test: 568 x 350 x 65 mm, 4.2 kg, jog 15 cm, pitch fader 10 cm, channel fader 4.5 cm",
    kind="page",
)

T, F, R, L = (
    P.drawing("work/top.json", "G6"),
    P.drawing("work/front.json", "G15"),
    P.drawing("work/rear.json", "G16"),
    P.drawing("work/display.json", "G15"),
)


def S(d, x, y, w, h=None, e=0.6, q=0.22):
    """the drawn shape of this size at this place (y is z on the front and rear); stops when the drawing has none there"""
    h = w if h is None else h
    near = [
        f for f in d.F.values() if abs(f["x"] - x) < e and abs(f["y"] - y) < e and abs(f["w"] - w) < q and abs(f["h"] - h) < q
    ]
    if not near:
        raise SystemExit(f"nothing drawn at {x}, {y} with {w} x {h} in {d.path}")
    return d[min(near, key=lambda f: math.hypot(f["x"] - x, f["y"] - y) + abs(f["w"] - w) + abs(f["h"] - h))["id"]]


t6 = lambda v, how, tol=0.2: drw(v, "G6", how, tol)  # read on the top view drawing
f15 = lambda v, how, tol=0.12: drw(v, "G15", how, tol)  # read on the front view drawing
r16 = lambda v, how, tol=0.12: drw(v, "G16", how, tol)  # read on the rear view drawing
circle = lambda x, y, d, n=48: [
    [round(x + d / 2 * math.cos(2 * math.pi * i / n), 3), round(y + d / 2 * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]


def rrect(x, y, w, h, r, n=8):
    r = min(r, w / 2 - 0.001, h / 2 - 0.001)
    return [
        [
            round(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / n)), 3),
            round(y + sy * (h / 2 - r) + r * math.sin(math.radians(a + 90 * i / n)), 3),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W = tp(
    568,
    "BONEDO",
    "test report 568 x 350 x 65 mm; it also makes the drawn depth, height, fader travels and socket pitches fit",
    0.5,
)
D = t6(320.0, "rear and front edge of the case, F20027 and F20021 (568 wide on the same drawing)", 0.3)
H, FOOT = f15(45.92, "upper edge of the case, F-lines at z 45.92 (45.70 on the rear drawing)"), f15(
    2.01, "underside of the case above the desk"
)
P.identity = dict(
    brand="Numark",
    model="NS6II",
    maker="inMusic Brands",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=tp(2017, "BONEDO", "test of 2017/2018"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black with a silver frame"],
)
FEET = [(51.25, 18.2), (516.75, 18.2), (181.15, 160.0), (386.85, 160.0), (51.25, 301.8), (516.75, 301.8)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.0, "ORTHO", "corner of the frame seen from above", 0.5),
    published=dict(
        width_mm=tp(568, "BONEDO"),
        depth_mm=tp(350, "BONEDO", "with the sockets behind and the roll bars in front"),
        height_mm=tp(65, "BONEDO", "desk to the top of the browse knob"),
        weight_kg=tp(4.2, "BONEDO"),
    ),
    measured=dict(
        overall_height_mm=f15(65.14, "top of the browse knob, F284"),
        overall_depth_mm=photo(
            348.4, "ORTHO", "end of the ground screw behind (12.4 mm) to the roll bars in front (336.0 mm)", 0.8
        ),
        lower_ends=dict(
            run_mm=f15(28.2, "outer outline"),
            rise_mm=f15(27.0, "outer outline"),
            note="both ends are cut away below at 45 degrees; in the middle (x 200 to 368) the underside is 15 mm higher",
        ),
    ),
    feet=dict(
        count=6, size_mm=[25.9, 25.9], centres_mm=[list(q) for q in FEET], note="square rubber feet, read on a picture from below"
    ),
    engine=dict(
        body_color="#17181a",
        face_color="#1b1c1e",
        top_color="#1b1c1e",
        legend_color="#f2f2f2",
        legend_dim_color="#d8d8d8",
        top_roughness=0.45,
        top_metalness=0.6,
    ),
)
P.materials = [
    dict(
        part="faceplate",
        material="aluminium (looks like it on every photo)",
        finish="black, brushed: hairlines run left to right",
        color="#1b1c1e",
        src="B05",
    ),
    dict(
        part="frame round the underside and both ends",
        material="aluminium (est)",
        finish="satin silver outside, brighter cut edges (the maker render shows the ends dark grey, every real photo silver)",
        color="#c4c7ca",
        src="B02",
    ),
    dict(
        part="front and rear rail",
        material="metal or plastic (not known)",
        finish="satin black, fine texture",
        color="#161617",
        src="B05",
    ),
]
P.specs = dict(
    power="adapter 12 V DC, 2 A, centre positive",
    usb="2 x USB type B, two computers at once",
    channels=4,
    software="Serato DJ",
    outputs="2 x XLR male balanced, 2 pairs RCA (master, booth), headphones 6.35 and 3.5 mm",
    inputs="2 pairs RCA line/phono, 2 x microphone 6.35 mm",
    weight_kg=4.2,
    note="user guide p.73 and 74 give no sizes and no weight",
)
P.io = [
    dict(panel="rear", what="POWER key", count=1),
    dict(panel="rear", what="DC socket 12 V 2 A", count=1),
    dict(panel="rear", what="USB type B", count=2),
    dict(panel="rear", what="INPUT 3 and 4, RCA pairs, each with a LINE/PHONO switch", count=2),
    dict(panel="rear", what="ground screw", count=1),
    dict(panel="rear", what="MIC 1 and MIC 2, 6.35 mm jack", count=2),
    dict(panel="rear", what="BOOTH and MASTER out, RCA pairs", count=2),
    dict(panel="rear", what="balanced out, XLR male", count=2),
    dict(panel="front", what="headphones, 3.5 and 6.35 mm jack", count=2),
]


# ---- 3. case pieces --------------------------------------------------------------------------------------------------------
SET = photo(
    1.0, "B12+B11", "the front and rear panel lie a little behind the cut edge of the frame", 0.7
)  # setback of both panels
OUTER = [
    (0, 45.92),
    (0.04, 43.27),
    (0.07, 41.9),
    (0.21, 34.12),
    (0.35, 32.95),
    (0.67, 31.86),
    (1.23, 30.88),
    (1.97, 29.96),
    (28.23, 3.73),
    (28.76, 3.27),
    (29.36, 2.85),
    (30.0, 2.53),
    (30.67, 2.26),
    (31.37, 2.08),
    (32.11, 2.01),
    (196.6, 2.01),
    (198.01, 2.17),
    (199.84, 2.94),
    (200.82, 3.73),
    (210.52, 13.45),
    (212.78, 15.67),
    (214.54, 16.62),
    (216.55, 16.97),
]
INNER = [
    (2.43, 45.92),
    (2.47, 43.27),
    (2.5, 41.9),
    (2.64, 34.22),
    (3.66, 31.83),
    (30.0, 5.53),
    (30.63, 5.0),
    (31.73, 4.58),
    (32.47, 4.51),
    (196.6, 4.51),
    (197.41, 4.58),
    (198.46, 5.04),
    (199.06, 5.52),
    (210.52, 16.97),
    (212.11, 18.21),
    (214.75, 19.26),
    (216.55, 19.47),
]
PANEL = [
    (3.03, 41.41),
    (3.13, 34.23),
    (4.02, 32.18),
    (30.35, 5.88),
    (30.81, 5.49),
    (31.3, 5.21),
    (31.86, 5.07),
    (32.46, 5.0),
    (196.6, 5.0),
    (198.71, 5.88),
    (210.2, 17.36),
    (210.83, 17.92),
    (211.54, 18.45),
    (212.31, 18.91),
    (213.09, 19.26),
    (213.9, 19.58),
    (214.75, 19.79),
    (215.63, 19.93),
    (216.55, 19.97),
]
PANEL_R = [
    (3.03, 41.22),
    (3.14, 34.07),
    (4.02, 32.03),
    (30.35, 5.85),
    (31.3, 5.18),
    (32.46, 4.97),
    (196.6, 4.97),
    (198.71, 5.85),
    (210.17, 17.24),
    (212.31, 18.79),
    (214.75, 19.68),
    (216.55, 19.87),
]
whole = lambda half: [list(q) for q in half] + [[round(568 - x, 2), z] for x, z in half[::-1]]  # both halves are mirror images
off = lambda line: [[round(x - 284, 2), z] for x, z in line]  # x counted from the middle of the case
BAND = off(whole(OUTER) + whole(INNER)[::-1])
ENDY = [
    photo(16.47, "HERO+YEND", "middle of the screw", 0.6),
    photo(111.3, "HERO+YEND", "middle of the screw", 0.6),
    photo(220.63, "HERO+YEND", "middle of the screw", 0.6),
    photo(303.51, "HERO+YEND", "middle of the screw", 0.6),
]
DIMPLES = [
    (35.7, 49.8, 2.01),
    (45.7, 277.5, 2.01),
    (75.6, 180.0, 2.01),
    (160.8, 160.0, 2.01),
    (193.5, 39.5, 2.01),
    (233.0, 30.0, 16.97),
    (247.0, 26.0, 16.97),
    (325.0, 26.0, 16.97),
    (287.0, 143.5, 16.97),
    (376.0, 38.0, 2.01),
    (414.4, 180.0, 2.01),
    (499.6, 160.0, 2.01),
]  # +-2 mm
P.part(
    "case_frame",
    "Frame: one bent sheet round the underside and both ends",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        thickness=f15(2.45, "outer to inner outline, the same at the ends and below"),
        lower_end_run=f15(28.2, "cut-away end"),
        lower_end_rise=f15(27.0, "cut-away end"),
        raised_middle_x0=f15(200.8, "the underside steps up here"),
        raised_middle_x1=f15(367.2, "and down again here"),
        raised_middle_z=f15(16.97, "underside in the middle"),
        bright_edge_w=f15(2.45, "cut edge seen from the front"),
    ),
    profile=dict(
        kind="solids",
        what="front outline of the sheet pulled along the depth, heights from the desk; the bright cut edges are thin layers of their own",
        c="drw",
        src="G15",
        tol=0.12,
        solids=[
            dict(pts=BAND, d=319.6),
            dict(pts=BAND, d=0.2, at=[0, 159.9, 0], colour="#e2e4e6", metal=True),
            dict(pts=BAND, d=0.2, at=[0, -159.9, 0], colour="#e2e4e6", metal=True),
        ]
        + [dict(box=[2.4, 320, 0.06], at=[s * 282.78, 0, 45.88], colour="#e2e4e6", metal=True) for s in (-1, 1)]
        + [dict(cyl=[9.5, 1.61], at=[round(x - 284, 2), round(y - 160, 2), z - 0.01], cut=True) for x, y, z in DIMPLES]
        + [
            dict(cyl=[7.0, 1.0], at=[s * 283.94, round(float(y) - 160, 2), 40.2], axis=[-s, 0, 0], cut=True)
            for s in (-1, 1)
            for y in ENDY
        ],
    ),
    look=dict(type="chassis"),
    material="aluminium sheet (est)",
    colour="#c4c7ca",
    finish="satin silver, fine blasted; the cut edges at the front, the rear and on top are brighter and slightly bevelled",
    detail=[
        "One bent sheet: both ends, the 45 degree cuts, the underside and its raised middle. Seen from the front it is a 2.45 mm wide silver line.",
        "The maker render shows the two ends dark grey; every photo of a real unit shows them silver.",
        "Eight countersunk screws (end_screw) hold it at the ends, screws in round pressed dimples (base_screw) from below.",
        "Taken off, the black upper body with the front and rear panel stays in one piece (seen on a repair video).",
        "Under each jog there is a round field of vent slots about 50 mm wide, and a row of slots about 110 mm long in the raised middle; their exact pattern is not readable.",
    ],
    refs=[
        ("G15", "outer and inner outline"),
        ("FRONT", "silver edge from the front"),
        ("HERO", "right end and front edge"),
        ("B02", "real unit: left end and front edge"),
        ("B10", "real unit: the whole edge from the front"),
        ("UNDER", "whole underside: colour, feet, screws, labels, slots"),
        ("INSIDE", "the bent sheet taken off"),
    ],
    build=[
        "Pull the outline along the depth (320 mm).",
        "Round the four vertical corners about 1 mm.",
        "Give the cut edges at the front, rear and top their own brighter metal.",
        "Countersink four screw holes in each end, press round dimples into the underside for its screws.",
    ],
    unknown=[
        "pattern of the vent slots on the underside: only their bright edges are visible on the one picture from below",
        "some screws of the underside are hidden by a hand on that picture",
    ],
)
TRAY = [[round(284 + (x - 284) * 0.996, 2), round(23.2 + (z - 23.2) * 0.985, 2)] for x, z in whole(PANEL)]
P.part(
    "inner_body",
    "Inner body (dark filling behind the panels)",
    "chassis",
    dict(
        w=est(559.6, "fills the case between the panels", 2),
        d=est(312.0, "fills the case between the front and the rear panel", 4),
        h=est(35.9, "from the inside of the frame to the panels", 2),
    ),
    dims=dict(
        pocket_w=est(556, "room for everything that goes down through the faceplate", 4),
        pocket_d=est(308, "room for everything that goes down through the faceplate", 4),
        pocket_depth=est(12.0, "deep enough for the wells and the display", 4),
    ),
    profile=dict(
        kind="front outline",
        pts=TRAY,
        c="est",
        src="G15",
        tol=1.0,
        what="stands in for the unseen inside, so that gaps and slots look dark",
    ),
    look=dict(type="chassis"),
    material="not seen (est)",
    colour="#08080a",
    finish="matt black",
    refs=[
        ("INSIDE", "black upper body and green boards with the case sheet taken off"),
        ("G15", "outline of the panel it stands behind"),
        ("XF3", "what lies under the crossfader plate"),
    ],
    build=["Only a dark body behind the panels; the inside is not needed for the outside view."],
    unknown=["the boards and their places: the videos show only parts of the inside"],
)
RAIL = [[-1.99, 0], [-1.99, 4.02], [-1.6, 4.02]] + [
    [round(-1.99 + 3.98 * math.sin(math.radians(a)), 2), round(4.02 * math.cos(math.radians(a)), 2)] for a in range(12, 91, 6)
]
P.part(
    "edge_rail",
    "Rounded rail along the front and rear edge",
    "panel",
    dict(
        w=t6(562.57, "F20027", 0.2),
        d=t6(3.98, "edge of the case to the seam of the faceplate"),
        h=f15(4.02, "top face 45.92 to the seam at 41.90"),
    ),
    dims=dict(
        edge_r=f15(4.0, "quarter round from the top face to the front", 0.4),
        seam_below=f15(0.49, "double line at z 41.41 and 41.90"),
    ),
    profile=dict(kind="solids", c="drw", src="G15+G6", tol=0.3, solids=[dict(pts=RAIL, d=562.57, turn=90)]),
    look=dict(type="panel"),
    material="metal or hard plastic (not known)",
    colour="#19191b",
    finish="satin black, fine texture",
    detail=["A fine seam parts it from the faceplate, a double seam from the front panel."],
    refs=[
        ("B05", "rail between faceplate and front panel, close up"),
        ("G6", "seam at 3.98 mm"),
        ("HERO", "front rail"),
        ("B12", "rail with its light line"),
    ],
    build=[
        "Quarter round of 4 mm radius pulled along the width.",
        "Leave a 0.2 mm dark gap to the faceplate and 0.5 mm to the panel below.",
        "The rear one is the same piece turned round.",
    ],
)
P.part(
    "top_cover",
    "Top cover (brushed faceplate)",
    "plate",
    dict(
        w=t6(562.72, "x 2.64 to 565.36"),
        d=t6(312.02, "y 3.98 to 316.0"),
        h=est(1.5, "usual thickness of an aluminium faceplate; its edge is not visible", 0.7),
    ),
    dims=dict(gap_w=photo(0.25, "B05", "fine dark line round the plate", 0.15)),
    look=dict(type="plate"),
    material="aluminium, black anodised (looks like it on the photos)",
    colour="#1b1c1e",
    finish="brushed: fine hairlines from left to right, satin",
    detail=[
        "Flat over the whole face; 28 countersunk hexagon socket screws hold it.",
        "The crossfader has its own small plate that lies level in a cut-out.",
    ],
    refs=[
        ("G6", "outline, screws and every opening"),
        ("ORTHO", "brushed face from above"),
        ("B05", "hairlines close up"),
        ("B26", "rear left corner with its seam"),
    ],
    build=[
        "Flat plate, cut one opening for every control from assembly.json and one for the crossfader plate.",
        "Edges sharp, about 0.2 mm bevel.",
        "Brushed texture runs along x.",
    ],
    unknown=["true thickness"],
)
P.part(
    "crossfader_plate",
    "Crossfader plate",
    "panel",
    dict(
        w=S(T, 284, 298.53, 104.03, 22.08).w,
        d=S(T, 284, 298.53, 104.03, 22.08).h,
        h=est(1.5, "level with the faceplate, so as thick as that", 0.7),
    ),
    dims=dict(
        opening_w=t6(104.4, "plate and a gap of 0.2 mm all round"),
        opening_d=t6(22.45, "plate and a gap of 0.2 mm all round"),
        opening_corner_r=photo(3.0, "B05", "corner of the plate", 0.5),
        corner_r=t6(2.8, "corner of F18831", 0.4),
        slot_w=t6(3.42, "slot of the crossfader, y 296.82 to 300.23"),
        slot_len=t6(55.94, "x 256.03 to 311.97"),
        screw_pitch=t6(13.95, "x 237.55 and 251.5"),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G6",
        tol=0.2,
        solids=[dict(xy=rrect(0, 0, 104.03, 22.08, 2.8), holes=[rrect(0, 0, 55.94, 3.42, 0.4)], h=1.5)],
    ),
    look=dict(type="panel"),
    material="aluminium, black anodised",
    colour="#1b1c1e",
    finish="brushed like the faceplate, hairlines from left to right",
    detail=[
        "Comes off with four screws, so that the crossfader can be changed (user guide, control 15).",
        "Two or three white marks cross it, see the printing.",
    ],
    refs=[
        ("B05", "plate, slot and four screws close up"),
        ("XF1", "plate with its marks from the front"),
        ("XF2", "plate lifted out with the slider under it"),
        ("XF3", "ledges and brass inserts that hold it"),
        ("G6", "outline and screws"),
        ("ORTHO", "from above"),
        ("G7", "the crossfader is replaceable"),
    ],
    build=["Rounded plate, top level with the faceplate, thin dark gap round it.", "Cut the slot, countersink four holes."],
)
P.part(
    "slot_brush",
    "Dust strip under the crossfader slot",
    "strip",
    dict(
        w=est(62.0, "a little longer than the slot", 4),
        d=est(8.0, "a little wider than the slot", 3),
        h=est(0.8, "thin felt", 0.4),
    ),
    dims=dict(
        opening_w=est(56.1, "the slot plus 0.1 mm: keeps the slot open in the test build", 0.2),
        opening_d=est(3.55, "the slot plus 0.1 mm: keeps the slot open in the test build", 0.2),
        cut_w=est(1.0, "slit for the lever", 0.5),
    ),
    look=dict(type="strip"),
    profile=dict(kind="solids", c="est", src="B05", tol=2, solids=[dict(box=[62, 8, 0.8], r=0.4)]),
    material="black felt or fibre",
    colour="#0a0a0b",
    finish="fuzzy, matt",
    refs=[("B05", "fuzzy strip inside the crossfader slot"), ("G6", "the slot itself")],
    build=["Thin black fibre strip 2 mm under the plate, slit along the middle."],
    unknown=["its real size: only what the slot shows is visible"],
)

ZC = 23.2  # height that the outline of both wall panels counts from
wall = lambda line, s=1: [[round(s * (x - 284), 2), round(ZC - z, 2)] for x, z in line]
FX = dict(
    mic1_low=46.2,
    mic1_high=70.13,
    mic1_level=94.12,
    mic2_low=118.15,
    mic2_high=142.13,
    mic2_level=166.07,
    contour=192.04,
    cue_mix=409.88,
    cue_gain=463.4,
)
fhole = lambda x, d, z=19.97: circle(x - 284, ZC - z, d)
F_HOLES = (
    [fhole(x, 11.45 if k == "contour" else 13.38) for k, x in FX.items()]
    + [rrect(436.88 - 284, ZC - 18.96, 11.52, 7.57, 3.78), fhole(491.84, 7.6), fhole(509.8, 9.8)]
    + [fhole(x, 4.2, z) for x, z in ((11.58, 36.2), (37.19, 10.56), (556.42, 36.2), (530.81, 10.56))]
)
rhole = lambda x, d, z: circle(284 - x, ZC - z, d)
RCA = [
    (434.37, 20.38),
    (419.35, 20.38),
    (400.4, 20.38),
    (385.4, 20.38),
    (162.06, 19.36),
    (147.1, 19.36),
    (128.1, 19.36),
    (113.1, 19.36),
]
R_HOLES = (
    [rhole(532.3, 17.7, 18.87), rrect(284 - 512.32, ZC - 17.89, 9.69, 11.6, 0.88)]
    + [rrect(284 - x, ZC - 17.84, 12.7, 11.28, 0.9) for x in (484.35, 464.35)]
    + [rrect(284 - x, ZC - 18.77, 7.68, 10.06, 3.83) for x in (449.04, 371.93)]
    + [rhole(x, 9.75, z) for x, z in RCA]
    + [rhole(x, 9.77, 17.91) for x in (195.07, 177.08)]
    + [rhole(x, 16.6, 16.89) for x in (86.15, 48.17)]
)
P.part(
    "front_panel",
    "Front panel",
    "panel",
    dict(
        w=f15(561.94, "x 3.03 to 564.97"),
        hgt=f15(36.41, "z 5.00 to 41.41"),
        protrude=est(1.5, "sheet metal, its edge is not visible", 0.7),
    ),
    dims=dict(knob_hole_dia=S(F, 94.12, 19.97, 13.38).w, contour_hole_dia=S(F, 192.04, 19.97, 11.45).w, setback=SET),
    profile=dict(
        kind="solids",
        c="drw",
        src="G15",
        tol=0.15,
        what="outline and openings seen from the front, own zero in the middle of the case at z 23.2",
        solids=[dict(xy=wall(whole(PANEL)), holes=F_HOLES, h=1.5)],
    ),
    look=dict(type="panel"),
    material="sheet metal (est)",
    colour="#1b1c1e",
    finish="satin black, smooth",
    detail=["Follows the inside of the silver frame with a dark gap of 0.5 mm.", "Nine black hexagon socket screws hold it."],
    refs=[
        ("G15", "outline and openings"),
        ("FRONT", "printing"),
        ("B10", "real unit, straight on"),
        ("B12", "left part with its screws"),
    ],
    build=[
        "Cut the outline and the openings from the profile.",
        "Lay it a little behind the bright edge of the frame.",
        "Print the words on it, see the front printing.",
    ],
    unknown=["true thickness"],
)
P.part(
    "rear_panel",
    "Rear panel",
    "panel",
    dict(
        w=r16(561.94, "x 3.03 to 564.97"),
        hgt=r16(36.25, "z 4.97 to 41.22"),
        protrude=est(1.5, "sheet metal, its edge is not visible", 0.7),
    ),
    dims=dict(
        rca_hole_dia=S(R, 434.37, 20.38, 9.73).w, xlr_hole_dia=est(16.6, "hidden under the flange of the socket", 2), setback=SET
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G16",
        tol=0.15,
        what="outline and openings seen from behind, own zero in the middle of the case at z 23.2",
        solids=[dict(xy=wall(whole(PANEL_R)), holes=R_HOLES, h=1.5)],
    ),
    look=dict(type="panel"),
    material="sheet metal (est)",
    colour="#1b1c1e",
    finish="satin black, smooth",
    refs=[
        ("G16", "outline and openings"),
        ("REAR", "printing and sockets"),
        ("B07", "real unit, whole rear"),
        ("B09", "power side close up"),
    ],
    build=[
        "Cut the outline and the openings from the profile.",
        "Lay it a little behind the bright edge of the frame.",
        "Print the words on it, see the rear printing.",
    ],
    unknown=["true thickness"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(w=f15(25.9, "x 38.3 to 64.2", 0.2), d=photo(25.9, "UNDER", "square within 1 mm", 1.0), h=FOOT),
    dims=dict(corner_r=photo(2.5, "UNDER", "corner", 1.0)),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0e",
    finish="matt",
    profile=dict(kind="rounded box", inset=[[0.3, 0], [0, 0.3], [0, 2.01]], r=2.5, c="drw", src="G15", tol=0.3),
    refs=[
        ("UNDER", "all six from below"),
        ("G15", "four across the front view, the two inner ones farther back"),
        ("G16", "the same from behind"),
        ("FRONT", "left and right foot on the render"),
    ],
    detail=["Six: one near each corner and one on each side of the raised middle.", "Glued on; no screw is visible in them."],
    build=["Square block 2 mm high with small rounded corners."],
    unknown=["whether a thin sheet of foam or solid rubber"],
)
P.part(
    "roll_bar",
    "Roll bar at the lower front corner",
    "other",
    dict(
        w=f15(40.24, "over both legs"),
        d=f15(4.0, "thickness of the rod", 0.1),
        protrude=photo(17.0, "ORTHO+HERO", "outermost line 336 mm from the rear edge", 0.7),
    ),
    dims=dict(
        rod_dia=f15(4.0, "thickness of the rod", 0.1),
        leg_pitch=f15(36.24, "from (11.58, 36.2) to (37.19, 10.56)"),
        bend_r=photo(5.6, "ORTHO", "middle line of the bend", 1.0),
        hole_dia=f15(4.2, "hole in the front panel", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G15+ORTHO",
        tol=0.6,
        what="rod in the shape of a flat U, own x along the bar, height out of the front panel",
        solids=[
            dict(
                path=[[-18.12, 0, -4], [-18.12, 0, 9.4]]
                + [
                    [round(-18.12 + 5.6 * (1 - math.cos(math.radians(a))), 2), 0, round(9.4 + 5.6 * math.sin(math.radians(a)), 2)]
                    for a in range(15, 91, 15)
                ]
                + [
                    [round(18.12 - 5.6 * (1 - math.cos(math.radians(a))), 2), 0, round(9.4 + 5.6 * math.sin(math.radians(a)), 2)]
                    for a in range(90, 14, -15)
                ]
                + [[18.12, 0, 9.4], [18.12, 0, -4]],
                dia=4.0,
            )
        ],
    ),
    look=dict(type="handle"),
    material="aluminium or steel rod",
    colour="#c3c5c8",
    finish="satin silver",
    detail=[
        "Runs parallel to the 45 degree cut of the case, both legs go through the front panel.",
        "It protects the knobs of the front panel and carries nothing.",
    ],
    refs=[
        ("B12", "left bar"),
        ("B11", "right bar"),
        ("G15", "both bars from the front"),
        ("HERO", "right bar"),
        ("ORTHO", "how far it stands out"),
    ],
    build=[
        "Bend a 4 mm rod into a flat U.",
        "Left one turned 45 degrees clockwise seen from the front, right one 45 degrees the other way.",
    ],
)

HEX = lambda d: [
    [
        round(d / 2 / math.cos(math.radians(30)) * math.cos(math.radians(a)), 3),
        round(d / 2 / math.cos(math.radians(30)) * math.sin(math.radians(a)), 3),
    ]
    for a in range(0, 360, 60)
]


def hexscrew(id, name, dia, tag, h, sock, refs, **kw):
    """countersunk screw with a hexagon socket, its head level with the plate"""
    r = float(dia) / 2
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=h),
        dims=dict(socket_across_flats=sock, **kw.pop("dims", {})),
        profile=dict(
            kind="solids",
            c="photo",
            src=tag,
            tol=0.3,
            solids=[
                dict(rz=[[r * 0.55, -1.2], [r - 0.25, -0.3], [r - 0.05, -0.05], [r - 0.12, float(h)], [r - 0.5, float(h)]]),
                dict(xy=HEX(float(sock)), h=1.5, at=[0, 0, -0.9], cut=True),
                dict(xy=HEX(float(sock) - 0.02), h=0.1, at=[0, 0, -0.95], colour="#020202"),
            ],
        ),
        look=dict(type="screw"),
        material="steel",
        colour=kw.pop("colour", "#1c1c1e"),
        finish=kw.pop("finish", "black, satin"),
        refs=refs,
        build=[
            "Countersunk head, top level with the plate, hexagon socket about 1 mm deep.",
            "It sits in a shallow round countersink that shows as a thin dark ring.",
        ],
        **kw,
    )


hexscrew(
    "cover_screw",
    "Screw of the faceplate and of the crossfader plate",
    S(T, 237.54, 298.51, 5.89, 5.99).w,
    "B05",
    est(0.1, "head about level with the plate", 0.15),
    photo(2.1, "B05", "hexagon socket", 0.3),
    [("B05", "four of them close up"), ("G6", "ring 6.2, head 5.9 mm"), ("B26", "rear left corner"), ("ORTHO", "all 28 places")],
    dims=dict(ring_dia=S(T, 237.52, 298.52, 6.2, 6.3).w),
)
hexscrew(
    "panel_screw",
    "Screw of the front panel",
    photo(6.2, "B12+B10", "compared with the 13.4 mm knob holes", 0.5),
    "B12",
    est(0.1, "head about level with the panel", 0.15),
    photo(2.2, "B12", "hexagon socket", 0.4),
    [("B12", "seven of them"), ("B11", "the two on the right"), ("B10", "all nine places")],
)
hexscrew(
    "end_screw",
    "Screw in the end of the frame",
    photo(6.2, "HERO", "taken as the screw of the faceplate", 0.6),
    "HERO",
    est(0.1, "head about level with the frame", 0.15),
    photo(2.1, "HERO", "hexagon socket", 0.5),
    [
        ("YEND", "the right end with its screws"),
        ("HERO", "four in the right end"),
        ("B02", "four in the left end"),
        ("G6", "their y places: notches in the edge line"),
    ],
)


# ---- 4. knobs --------------------------------------------------------------------------------------------------------------
def groove(a, w, floor, out):
    """one flute: a channel w wide; floor = [(radius, height) below, (radius, height) above]"""
    (r0, z0), (r1, z1) = floor
    return dict(pts=[[r0, z0], [out, z0], [out, z1], [r1, z1]], d=w, turn=round(a - 90, 2), cut=True)


def knob(
    id,
    name,
    rz,
    n,
    first,
    floor,
    gw,
    refs,
    insert=None,
    pointer=None,
    colour="#111113",
    cap="#c9cacc",
    kind="knob",
    style="knob_pointer fluted",
    dims=None,
    detail=(),
    tag="G15",
    **kw,
):
    top, foot = max(z for _, z in rz), max(r for r, _ in rz)
    solids = [dict(rz=[list(q) for q in rz])] + [groove(first + 360 / n * i, gw, floor, foot + 1) for i in range(n)]
    if insert:
        solids.append(dict(cyl=[2 * insert, 0.06], at=[0, 0, top - 0.02], colour=cap, metal=cap != colour))
    if pointer:
        solids.append(dict(pts=[list(q) for q in pointer["line"]], d=pointer["w"], turn=-90, colour="#f2f2f2"))
    d = dict(
        skirt_dia=drw(2 * foot, tag, "widest line at the foot", 0.1),
        body_dia_bottom=drw(2 * rz[2][0], tag, "side outline above the skirt", 0.1),
        body_dia_top=drw(2 * rz[-2][0], tag, "side outline below the bevel", 0.1),
        flute_count=drw(n, "G6", "counted from above", 0),
        flute_pitch_deg=drw(round(360 / n, 2), "G6", "360 / count", 0.2),
        first_flute_deg=drw(first, "G6", "clockwise from the rear", 1),
        flute_w=t6(gw, "channel seen from above", 0.15),
        flute_floor_dia_top=t6(2 * floor[1][0], "floor of the channel at the top", 0.15),
    )
    if insert:
        d["insert_dia"] = t6(2 * insert, "ring on the top", 0.15)
    if pointer:
        d.update(pointer_w=t6(pointer["w"], "white bar", 0.1), pointer_len=t6(pointer["len"], "white bar", 0.3))
    P.part(
        id,
        name,
        kind,
        dict(
            dia=drw(2 * foot, tag, "widest line at the foot", 0.1),
            h=drw(top, tag, "side outline, top face to the top", 0.1),
            top_dia=drw(2 * rz[-1][0], tag, "flat top", 0.1),
        ),
        dims=dict(d, **(dims or {})),
        profile=dict(
            kind="solids", what="turned body with its flutes, insert and white bar", c="drw", src=tag, tol=0.15, solids=solids
        ),
        look=dict(type="encoder" if kind == "encoder" else "knob", style=style, cap_color=cap, body_color=colour, ribs=n),
        material="plastic",
        colour=colour,
        detail=list(detail),
        refs=refs,
        **kw,
    )


TURN = dict(kind="rotate", axis="z", range_deg=t6(300, "scale ticks at 150 degrees to both sides", 3))
ENDLESS = dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual tact travel", 0.3))
bar = lambda rz, r_in, up=0.18: [
    [r_in, rz[-1][1] - 0.3],
    [r_in, rz[-1][1] + up],
    [rz[-1][0] + 0.1, rz[-1][1] + up],
    [rz[-2][0] + 0.22, rz[-2][1] + 0.1],
    [rz[2][0] + 0.22, rz[2][1] + 0.1],
    [rz[1][0] + 0.2, rz[1][1]],
    [rz[1][0] - 0.6, rz[1][1]],
    [rz[2][0] - 0.7, rz[2][1]],
    [rz[-2][0] - 0.7, rz[-2][1] - 0.3],
]
EQ = [(6.69, 0), (6.66, 2.56), (5.75, 4.81), (5.19, 17.66), (4.45, 18.21)]
HOLE = lambda s: dict(opening_dia=s.w)
knob(
    "knob_eq",
    "Knob of GAIN, HIGH, MID, LOW and FX 1 to 3",
    EQ,
    13,
    0,
    [(5.4, 4.6), (4.8, 18.3)],
    1.2,
    [
        ("G15", "side outline"),
        ("G6", "thirteen flutes, insert and bar"),
        ("B26", "FX 1 and FX 2 knob close up"),
        ("B03", "sixteen of them in the mixer"),
        ("B20", "GAIN knobs from the front"),
    ],
    insert=3.95,
    pointer=dict(w=1.0, len=7.0, line=bar(EQ, 3.9)),
    dims=dict(HOLE(S(T, 227.04, 98.34, 14.8)), pointer_rises=est(0.18, "looks slightly proud on the photo", 0.15)),
    finish="satin black; round insert of spun aluminium on top",
    detail=[
        "Thirteen narrow channels, the wide faces between them stay round.",
        "White bar from the edge of the insert over the rim and down the side, a fine cut line goes on across the insert.",
        "Smooth conical skirt below, it stands in a hole 0.7 mm larger all round, dark inside.",
    ],
    motion=TURN,
    mount="push fit on a potentiometer shaft",
    build=[
        "Turn the outline.",
        "Cut 13 channels, one of them under the bar.",
        "Lay the aluminium disc in the top, fine rings.",
        "Add the white bar.",
    ],
    unknown=["shaft bore"],
)
BEAT = [(5.95, 0), (5.91, 2.96), (4.99, 5.26), (4.69, 16.61), (3.99, 17.11)]
knob(
    "knob_beat",
    "BEAT knob",
    BEAT,
    11,
    18.3,
    [(4.62, 5.1), (4.32, 17.3)],
    1.1,
    [
        ("G15", "side outline"),
        ("G6", "eleven flutes and insert"),
        ("B03", "last of the four knobs of the left deck"),
        ("HERO", "right deck"),
    ],
    insert=3.5,
    kind="encoder",
    style="encoder_small fluted no_pointer",
    dims=HOLE(S(T, 152.62, 20.46, 12.94)),
    finish="satin black; insert of spun aluminium, no white bar",
    detail=["Slimmer than the three knobs beside it and without a bar: it turns without end and can be pressed."],
    motion=ENDLESS,
    mount="push fit on the encoder",
    build=["Turn the outline.", "Cut 11 channels.", "Aluminium disc in the top."],
    unknown=["steps per turn"],
)
LEVEL = [(5.95, 0), (5.9, 2.56), (4.98, 4.9), (4.69, 16.2), (3.96, 16.71)]
knob(
    "knob_level",
    "BOOTH and MASTER knob",
    LEVEL,
    11,
    0,
    [(4.62, 4.7), (4.32, 16.9)],
    1.1,
    [("G15", "side outline"), ("G6", "eleven flutes, bar and ring"), ("B03", "both red knobs"), ("ORTHO", "from above")],
    insert=3.4,
    colour="#d81f26",
    cap="#d81f26",
    pointer=dict(w=0.74, len=5.6, line=[[0, 16.4], [0, 17.22], [4.1, 17.22], [5.1, 16.4], [5.55, 5.2], [4.4, 5.2], [4.2, 16.0]]),
    style="knob_pointer fluted",
    finish="satin red all over, white bar",
    detail=["The whole knob is red plastic, no metal insert.", "It stands in a sunk black ring, see ring_level."],
    motion=TURN,
    mount="push fit on a potentiometer shaft",
    build=["Turn the outline.", "Cut 11 channels, one of them under the bar.", "Add the white bar from the middle over the rim."],
    unknown=["shaft bore"],
)
BROWSE = [(9.68, 0), (9.63, 3.47), (8.23, 5.8), (7.35, 18.6), (6.6, 19.15)]
knob(
    "knob_browse",
    "BROWSE knob",
    BROWSE,
    18,
    10,
    [(7.75, 5.6), (6.95, 19.3)],
    1.15,
    [
        ("G15", "side outline, the highest piece of the unit"),
        ("G6", "eighteen flutes and insert"),
        ("B20", "straight from the front"),
        ("HERO", "at an angle"),
    ],
    insert=5.6,
    kind="encoder",
    style="encoder fluted no_pointer",
    dims=dict(ring_dia=S(T, 283.98, 20.46, 28.48).w),
    finish="satin black; insert of spun aluminium, no bar",
    detail=["Turns in steps and can be pressed.", "Stands in a sunk black ring, see ring_browse."],
    motion=ENDLESS,
    mount="push fit on the encoder",
    build=["Turn the outline.", "Cut 18 channels.", "Aluminium disc in the top."],
    unknown=["steps per turn"],
)
FILT = [(8.95, 0), (8.86, 1.81), (8.74, 4.51), (8.66, 13.7), (8.65, 16.1), (7.5, 16.7)]
knob(
    "knob_filter",
    "FILTER knob",
    FILT,
    11,
    14.6,
    [(8.24, 4.4), (8.17, 16.9)],
    2.4,
    [("G15", "side outline"), ("G6", "eleven flutes, insert and bar"), ("B24", "close up"), ("B03", "four in a row")],
    insert=6.4,
    pointer=dict(
        w=1.52, len=9.1, line=[[0, 16.4], [0, 16.88], [7.6, 16.88], [8.85, 16.2], [8.9, 14.2], [8.0, 14.2], [7.8, 16.0]]
    ),
    dims=HOLE(S(T, 227.05, 173.24, 19.46)),
    finish="satin black; large insert of spun aluminium",
    detail=["Eleven shallow, wide flutes that begin 4.4 mm above the foot.", "White bar from the middle over the rim."],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=t6(289, "last bars of the scale at 144.6 degrees to both sides", 4),
        detent="middle (est)",
    ),
    mount="push fit on a potentiometer shaft",
    build=["Turn the outline.", "Cut 11 shallow flutes.", "Aluminium disc and white bar."],
    unknown=["shaft bore"],
)
# front panel: own height points out of the wall
FK = [(5.99, -0.9), (5.91, 2.05), (4.99, 4.35), (4.72, 13.5), (3.95, 14.4)]
knob(
    "knob_front",
    "Fluted front knob (LEVEL, CUE MIX, CUE GAIN)",
    FK,
    11,
    0,
    [(4.62, 4.2), (4.35, 14.6)],
    1.1,
    [
        ("B11", "CUE MIX and GAIN close up"),
        ("B12", "both LEVEL knobs"),
        ("ORTHO", "its side outline, seen from above"),
        ("G15", "rings from the front"),
    ],
    insert=3.4,
    cap="#151517",
    pointer=dict(
        w=0.8,
        len=5.6,
        line=[[0, 14.1], [0, 14.85], [4.1, 14.85], [5.0, 13.9], [5.35, 4.6], [6.15, 2.2], [5.4, 2.2], [4.4, 4.6], [4.2, 13.6]],
    ),
    tag="G15",
    finish="satin black all over, white bar over the rim and down the side",
    detail=[
        "The BEAT knob with a shorter body and a white bar.",
        "Conical skirt at the wall, 12 mm wide; its foot goes a little into the hole.",
    ],
    motion=TURN,
    mount="push fit on a potentiometer shaft",
    build=["Turn the outline.", "Cut 11 channels.", "White bar from the middle of the end over the rim and down the side."],
    unknown=["shaft bore"],
)
P.parts["knob_front"]["size"] = dict(
    dia=S(F, 94.12, 19.97, 11.98).w,
    protrude=photo(14.4, "ORTHO", "ends 333.4 mm from the rear edge, wall at 319", 0.7),
    top_dia=f15(8.0, "end face"),
)
RIB = [(5.22, -0.9), (5.22, 8.5), (4.25, 9.6)]
P.part(
    "knob_mic",
    "Ribbed front knob (MIC LOW, MIC HIGH, CF CONTOUR)",
    "knob",
    dict(
        dia=photo(10.44, "ORTHO", "48.5 px, height corrected; CF CONTOUR is drawn 10.46", 0.2),
        protrude=photo(9.6, "ORTHO", "ends 328.6 mm from the rear edge, wall at 319", 0.7),
        top_dia=photo(8.5, "ORTHO", "end of the bevel", 0.3),
    ),
    dims=dict(
        rib_count=est(36, "fine ribs, not countable on the photos", 12),
        bevel=photo(1.05, "ORTHO", "bevel at the end", 0.2),
        mark_w=photo(0.9, "B12", "white mark", 0.2),
        mark_len=photo(3.0, "B12", "from the rim toward the middle", 0.5),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="ORTHO+B12",
        tol=0.4,
        solids=[dict(rz=[list(q) for q in RIB])]
        + [dict(pts=[[5.07, 0], [6, 0], [6, 8.6], [5.07, 8.6]], d=0.35, turn=10 * i - 90, cut=True) for i in range(36)]
        + [
            dict(
                pts=[[2.2, 9.4], [2.2, 9.66], [4.3, 9.66], [5.28, 8.56], [5.28, 8.1], [4.9, 8.1], [4.1, 9.2]],
                d=0.9,
                turn=-90,
                colour="#f2f2f2",
            )
        ],
    ),
    look=dict(type="knob", style="ribs", body_color="#0e0e0f", cap_color="#1a1a1c"),
    material="plastic",
    colour="#0e0e0f",
    finish="fine lengthwise ribs, smooth bevel and end face, satin black",
    detail=[
        "The manual drawing shows the fluted knob here; the real unit has this plain ribbed cylinder.",
        "White mark on the bevel and the end face.",
    ],
    motion=TURN,
    mount="push fit on a potentiometer shaft",
    refs=[
        ("B12", "five of them close up"),
        ("ORTHO", "side outline, seen from above"),
        ("FRONT", "LOW and HIGH on the render"),
        ("B10", "real unit, straight on"),
    ],
    build=[
        "Cylinder with a 45 degree bevel at its end.",
        "Cut fine ribs all round.",
        "White mark from the rim toward the middle.",
    ],
    unknown=["exact number of ribs", "shaft bore"],
)


# ---- 5. sunk rings round knobs and keys ------------------------------------------------------------------------------------
def sunk(id, name, r, depth, refs, colour="#101012", detail=(), **kw):
    """ring let into the faceplate: r = [edge, inner edge of the fine groove, start of the slope, hole]"""
    a, b, c, e = r
    P.part(
        id,
        name,
        "ring",
        dict(dia=t6(2 * a, "outer circle", 0.15), h=est(0.05, "its rim is level with the faceplate", 0.2)),
        dims=dict(
            opening_dia=t6(2 * a, "outer circle", 0.15),
            groove_inner_dia=t6(2 * b, "second circle", 0.15),
            slope_outer_dia=t6(2 * c, "third circle", 0.15),
            hole_dia=t6(2 * e, "inner circle", 0.15),
            depth=depth,
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="G6",
            tol=0.3,
            what="diameters from the drawing, the depth is estimated",
            solids=[
                dict(
                    rz=[
                        [e, -float(depth) - 1],
                        [a, -float(depth) - 1],
                        [a, -0.15],
                        [b, -0.15],
                        [b, 0.02],
                        [c, 0.02],
                        [e, -float(depth)],
                        [e, -float(depth) - 1],
                    ]
                )
            ],
        ),
        look=dict(type="ring"),
        material="plastic",
        colour=colour,
        finish="satin black",
        detail=list(detail),
        refs=refs,
        build=["Ring let into the faceplate: fine groove, level rim, then a slope down to the hole."],
        unknown=["true depth"],
        **kw,
    )


DEEP = lambda v, tol=1.0: est(v, "only its slope and shadow are visible", tol)
sunk(
    "ring_level",
    "Sunk ring round BOOTH and MASTER",
    (10.45, 10.0, 8.13, 6.7),
    DEEP(1.6),
    [("G6", "four circles"), ("B20", "both rings at the edge of the photo"), ("B03", "BOOTH and MASTER")],
)
sunk(
    "ring_browse",
    "Sunk ring round the BROWSE knob",
    (14.24, 13.72, 11.42, 10.4),
    DEEP(1.6),
    [("G6", "four circles"), ("B20", "ring from the front"), ("B03", "ring at an angle")],
)
sunk(
    "dish_deck",
    "Dish round the DECK key",
    (12.0, 11.5, 8.6, 6.53),
    DEEP(2.0),
    [("G6", "four circles"), ("B03", "DECK 3 and DECK 4"), ("HERO", "DECK 4")],
)
sunk(
    "dish_shift",
    "Dish round the SHIFT key",
    (13.0, 12.5, 9.6, 7.49),
    DEEP(2.0),
    [("G6", "four circles"), ("B03", "both SHIFT keys"), ("B12", "left SHIFT key")],
)

# ---- 6. keys ---------------------------------------------------------------------------------------------------------------
RED, WHITE, GREY, INK = "#ff2a30", "#f2f2f2", "#9a9c9f", "#161617"
OFF = "Off, the key is milky grey, its printed top black and the letters grey; the colour comes only from the light."
PRESS = lambda v=0.4: dict(kind="press", axis="z", travel_mm=est(v, "tact switch under the key", 0.3))


def key(
    id,
    name,
    w,
    d,
    h,
    bevel,
    opening,
    window,
    tag,
    refs,
    light=RED,
    style="framed",
    colour=GREY,
    top=INK,
    r=1.0,
    kind="button",
    type="button",
    look=None,
    detail=(),
    glow=0.35,
    **kw,
):
    """key with a bevelled edge that lights up; h and the lower edge of the bevel are drawn, bevel = [inwards, height where it begins]"""
    lit = light or colour
    body = dict(
        inset=[[0, -1.5], [0, bevel[1]], [bevel[0], float(h)]],
        w=float(w),
        d=float(d),
        r=r,
        colour=lit,
        **({"glow": glow} if light else {}),
    )
    solids = [body] + (
        [dict(box=[window[0], window[1], 0.05], r=window[2] if len(window) > 2 else 0.3, at=[0, 0, float(h) - 0.02], colour=top)]
        if window
        else []
    )
    P.part(
        id,
        name,
        kind,
        dict(w=w, d=d, h=h, corner_r=t6(r, "corner", 0.3)),
        dims=dict(
            opening_w=opening[0],
            opening_d=opening[1],
            opening_corner_r=t6(opening[2], "corner of the opening", 0.2),
            bevel_in=t6(bevel[0], "base line to top line", 0.1),
            bevel_from_h=drw(bevel[1], tag, "lower line of the bevel", 0.1),
            **(
                {"window_w": t6(window[0], "printed top", 0.15), "window_d": t6(window[1], "printed top", 0.15)} if window else {}
            ),
        ),
        profile=dict(kind="solids", c="drw", src="G6+" + tag, tol=0.2, solids=solids),
        look=dict(
            dict(type=type, style=style, hole=dict(w=plain(opening[0]), d=plain(opening[1]))),
            **({"light": light} if light else {}),
            **(look or {}),
        ),
        material=kw.pop("material", "translucent plastic with a printed top"),
        colour=colour,
        finish=kw.pop("finish", "satin"),
        motion=kw.pop("motion", PRESS()),
        detail=([OFF] if light else []) + list(detail),
        light=dict(colour=light, where=kw.pop("where", "edge and letters; the printed top stays black")) if light else None,
        refs=refs,
        build=kw.pop(
            "build",
            [
                "Rounded box, bevelled all round.",
                "Printed top with clear letters, light from below.",
                "Opening 0.4 mm larger all round, dark inside.",
            ],
        ),
        **kw,
    )


o = S(T, 219.56, 20.46, 12.8, 8.8)
BOXK = (o.w, o.h, 1.43)
Z16 = lambda v, how: r16(v, how, 0.15)
key(
    "key_rect",
    "Rectangular key (VIEW, BACK, AREA, L.PREP, LOAD, FX, TAP, BLEEP)",
    t6(12.0, "outline of the key"),
    t6(8.0, "y 298.51 to 306.50 on the same key"),
    Z16(1.69, "F6554, top line above the top face"),
    [0.5, 1.23],
    BOXK,
    [10.2, 6.2],
    "G16",
    [
        ("B20", "eight of them close up, lit"),
        ("B26", "FX 1 and FX 2 close up"),
        ("G6", "plan"),
        ("G16", "height"),
        ("ORTHO", "from above"),
    ],
)
key(
    "key_bend",
    "PITCH BEND key",
    t6(12.0, "outline of the key"),
    t6(8.0, "y 298.51 to 306.50"),
    f15(1.69, "F7008, top line above the top face"),
    [0.5, 1.19],
    BOXK,
    None,
    "G15",
    [("G6", "plan"), ("G15", "height, F7008 and F7019"), ("ORTHO", "black key with a white sign"), ("B06", "beside the pads")],
    light=None,
    style="rubber unlit",
    colour="#121213",
    look=dict(cap_color="#121213"),
    material="black plastic",
    build=["Rounded box, bevelled all round, black.", "White printed sign.", "Opening 0.4 mm larger all round."],
)
MO = (t6(20.8, "opening"), t6(8.77, "y 256.70 to 265.47"), 1.43)
key(
    "key_mode",
    "Pad mode key",
    t6(19.98, "x 55.17 to 75.15"),
    t6(7.99, "y 257.09 to 265.08"),
    f15(2.0, "top line above the top face"),
    [0.5, 1.47],
    MO,
    [19.0, 7.08],
    "G15",
    [("G6", "plan"), ("G15", "height"), ("B12", "SAMPLER and SLICER lit"), ("B06", "all five")],
)
PO = (t6(26.8, "opening"), t6(17.65, "y 269.72 to 287.37"), 1.43)
key(
    "pad",
    "Performance pad",
    t6(26.0, "x 55.17 to 81.15"),
    t6(16.98, "y 270.05 to 287.03"),
    f15(2.5, "F7056, top line above the top face"),
    [0.52, 2.0],
    PO,
    [24.99, 15.95],
    "G15",
    [
        ("G6", "plan"),
        ("G15", "height, F7056 and F7069"),
        ("B12", "pads close up, unlit"),
        ("B11", "pads of the right deck"),
        ("B06", "pads of the left deck"),
    ],
    light="#ff553a",
    style="framed pad_rgb",
    kind="pad",
    type="performance_pad",
    colour="#c3c8cf",
    top="#17181a",
    look=dict(photo_color="#ff553a"),
    material="translucent rubber or plastic with a black top",
    where="only the edge; any colour (RGB)",
    motion=PRESS(0.5),
    detail=["Velocity sensitive (user guide p.9).", "Off, the edge is milky white with a blue touch."],
)
SO = (t6(26.8, "opening"), t6(8.77, "y 256.70 to 265.47"), 1.43)
key(
    "key_sync",
    "SYNC key",
    t6(26.0, "x 182.07 to 208.05"),
    t6(7.99, "y 257.09 to 265.08"),
    f15(2.0, "F7061, top line above the top face"),
    [0.5, 1.48],
    SO,
    None,
    "G15",
    [("G6", "plan"), ("G15", "height"), ("B12", "lit, close up"), ("ORTHO", "from above")],
    light="#fe3d3f",
    style="rect lit_full",
    colour="#ececec",
    where="the whole key, the letters stay dark",
    glow=0.8,
    detail=["The whole cap is milky white and lights up; the letters are printed black."],
    build=[
        "Rounded box, bevelled all round, all of it translucent.",
        "Black printed letters.",
        "Opening 0.4 mm larger all round.",
    ],
)
for id, name, light, b in (
    ("key_cue", "CUE key", "#fe3c3e", "CUE"),
    ("key_play", "PLAY / PAUSE key", "#32fe43", "triangle and two bars"),
):
    key(
        id,
        name,
        t6(26.0, "x 182.07 to 208.05"),
        t6(16.98, "y 270.05 to 287.03"),
        f15(2.0, "F7061, top line above the top face"),
        [0.5, 1.48],
        PO,
        None,
        "G15",
        [("G6", "plan"), ("G15", "height"), ("B12", "lit, close up"), ("ORTHO", "from above")],
        light=light,
        style="rect lit_full",
        colour="#ececec",
        where="the whole key, the print stays dark",
        glow=0.8,
        detail=["The whole cap is milky white and lights up; " + b + " printed black."],
        build=["Rounded box, bevelled all round, all of it translucent.", "Black print.", "Opening 0.4 mm larger all round."],
    )


def round_key(
    id,
    name,
    dia,
    h,
    bev,
    top_dia,
    disc,
    hole,
    tag,
    refs,
    light=RED,
    colour=GREY,
    top=INK,
    crown=0.0,
    style="round_icon",
    opening=True,
    detail=(),
    glow=0.35,
    foot=-1.5,
    **kw,
):
    r, t = float(dia) / 2, float(h)
    solids = [
        dict(
            rz=[[r, foot], [r, bev], [top_dia / 2, t - crown], [0, t - crown]],
            colour=light or colour,
            **({"glow": glow} if light else {}),
        )
    ] + (
        [
            dict(
                rz=[
                    [disc / 2, t - crown - 0.02],
                    [disc / 2, t - crown + 0.03],
                    [disc / 4, t - crown * 0.3 + 0.03],
                    [0, t + 0.03],
                ],
                colour=top,
            )
        ]
        if disc
        else []
    )
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(
            ({"opening_dia": hole} if opening else {"well_hole_dia": hole}),
            top_dia=t6(top_dia, "top edge", 0.15),
            bevel_from_h=drw(bev, tag, "lower line of the bevel", 0.1),
            **({"top_print_dia": t6(disc, "printed disc", 0.15)} if disc else {}),
        ),
        profile=dict(kind="solids", c="drw", src="G6+" + tag, tol=0.2, solids=solids),
        look=dict(
            dict(type="button", style=style, hole_dia=plain(hole)), **({"light": light} if light else {}), **kw.pop("look", {})
        ),
        material=kw.pop("material", "translucent plastic with a printed top"),
        colour=colour,
        finish="satin",
        motion=PRESS(),
        detail=([OFF] if light and disc else []) + list(detail),
        light=dict(colour=light, where=kw.pop("where", "edge and letters; the printed top stays black")) if light else None,
        refs=refs,
        build=kw.pop(
            "build",
            [
                "Low cylinder with a bevelled edge.",
                "Printed disc with clear letters on top, light from below.",
                "Round opening 0.5 mm larger, dark inside.",
            ],
        ),
        **kw,
    )


o13 = S(T, 19.71, 20.48, 12.97)
round_key(
    "key_round",
    "Round key (USB, TOUCH FX, FILTER ROLL, SLIP, SCRATCH)",
    S(T, 19.7, 20.44, 11.99).w,
    Z16(2.0, "F242, middle of its slightly domed top; the edge is at 1.83"),
    1.34,
    11.4,
    10.79,
    o13.w,
    "G16",
    [
        ("B26", "USB and TOUCH FX close up"),
        ("G6", "plan"),
        ("G16", "height, F242 and F6653"),
        ("B27", "USB, FILTER ROLL and SLIP"),
        ("ORTHO", "from above"),
    ],
    crown=0.17,
    detail=["USB lights white, the others red."],
)
round_key(
    "key_ab",
    "FX assign key A and B",
    S(T, 220.03, 56.37, 8.18).w,
    Z16(1.79, "top line above the top face"),
    1.3,
    7.4,
    7.0,
    S(T, 220.06, 56.4, 8.99).w,
    "G16",
    [("B20", "eight of them, lit"), ("G6", "plan"), ("B03", "unlit and lit"), ("ORTHO", "from above")],
    light="#ff4a4e",
)
S8 = t6(8.0, "outline of the key, read inside its 9 mm opening")
round_key(
    "key_cue_hp",
    "Headphone CUE key",
    S8,
    f15(1.58, "top line above the top face"),
    1.09,
    7.5,
    7.0,
    S(T, 217.55, 196.68, 8.92, 9.02).w,
    "G15",
    [("B24", "close up"), ("G6", "plan"), ("B03", "four of them, unlit"), ("ORTHO", "lit red")],
    detail=["Shows a headphone sign, no letters."],
)
round_key(
    "key_param",
    "PARAMETER ADJUST key",
    S8,
    f15(1.58, "top line above the top face"),
    1.09,
    7.5,
    None,
    S(T, 19.68, 282.55, 8.99, 8.88).w,
    "G15",
    [("G6", "plan"), ("ORTHO", "black key with a white triangle"), ("B06", "beside the pads")],
    light=None,
    colour="#111112",
    style="rubber unlit",
    look=dict(cap_color="#111112"),
    material="black plastic",
    build=["Low black cylinder with a bevelled edge.", "White printed triangle.", "Round opening 0.5 mm larger."],
)
DK = est(1.6, "about as high as the round keys; the dish hides its foot", 0.8)
round_key(
    "key_deck",
    "DECK key",
    S(T, 186.56, 63.38, 11.95).w,
    DK,
    1.0,
    11.4,
    10.7,
    S(T, 186.57, 63.36, 13.08).w,
    "G6",
    [("B03", "DECK 3 and DECK 4"), ("G6", "plan with its dish"), ("ORTHO", "lit white"), ("HERO", "DECK 4")],
    light="#eef2f6",
    colour="#b9bcc1",
    opening=False,
    foot=-4,
    detail=["Lights white; the large figure changes with the layer, here 3 on the left and 4 on the right are printed."],
)
round_key(
    "key_shift",
    "SHIFT key",
    S(T, 186.56, 238.61, 14.0).w,
    DK,
    1.0,
    12.55,
    None,
    S(T, 186.59, 238.61, 14.95).w,
    "G6",
    [("B03", "both SHIFT keys"), ("G6", "plan with its dish"), ("B12", "left key close up"), ("ORTHO", "from above")],
    light=None,
    colour="#e6e6e8",
    style="rubber_grey",
    look=dict(cap_color="#e6e6e8"),
    material="white plastic",
    opening=False,
    foot=-4,
    detail=["White cap with red letters, no light seen.", "Its edge slopes from 13.6 to 12.6 mm."],
    build=["Low white cylinder, bevelled edge.", "Red printed word SHIFT.", "Stands in a sunk dish 26 mm wide."],
)


# ---- 7. touch strip and jog ------------------------------------------------------------------------------------------------
so = S(T, 114.62, 63.38, 94.93, 18.99)
SUNK = est(1.8, "the dark step at the inner edge and the slope above it", 0.8)
FL = dict(w=t6(87.95, "x 70.64 to 158.6", 0.1), d=t6(12.02, "y 57.37 to 69.39", 0.1))
P.part(
    "strip",
    "STRIP SEARCH touch strip",
    "strip",
    dict(
        w=so.w,
        d=so.h,
        h=est(0.05, "its rim is level with the faceplate", 0.2),
        corner_r=t6(5.58, "corner of the outer line", 0.1),
    ),
    dims=dict(
        opening_w=so.w,
        opening_d=so.h,
        opening_corner_r=t6(5.58, "corner of the outer line", 0.1),
        rim_w=t6(94.3, "second line: edge of the frame", 0.15),
        rim_d=t6(18.32, "second line: edge of the frame", 0.15),
        slope_w=t6(92.2, "third line: here the slope begins", 0.15),
        slope_d=t6(16.27, "third line, y 55.27 to 71.54", 0.15),
        floor_w=FL["w"],
        floor_d=FL["d"],
        floor_corner_r=t6(2.0, "corner of the floor", 0.3),
        step_at_floor=est(0.9, "dark upright step between slope and floor", 0.5),
        depth=SUNK,
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G6",
        tol=0.3,
        what="plan from the drawing, the heights are estimated",
        solids=[
            dict(inset=[[0, -3.4], [0, -0.2], [0.32, 0.05]], w=94.93, d=18.99, r=5.58),
            dict(inset=[[2.125, -1.8], [2.125, -0.9], [0, 0.08]], w=92.2, d=16.27, r=4.15, cut=True),
            dict(box=[87.9, 11.98, 0.04], r=2.0, at=[0, 0, -1.8], colour="#1b1c1f"),
        ],
    ),
    look=dict(type="touch_strip", style="recess"),
    material="plastic frame round a flat touch field",
    colour="#141416",
    finish="satin black frame, smooth floor",
    detail=[
        "Frame with a narrow level rim, then a slope 2.1 mm wide, then an upright step down to the flat floor.",
        "The floor carries the white marks MIN to MAX and is the touch field itself: it does not move.",
    ],
    motion=dict(kind="touch", axis="x", travel_mm=FL["w"]),
    refs=[
        ("G6", "four outlines"),
        ("B08", "frame, step and marks close up"),
        ("B26", "corner of the frame"),
        ("ORTHO", "from above"),
    ],
    build=[
        "Frame with rounded corners, level rim, slope and step.",
        "Flat floor with the printed scale.",
        "Fine dark groove to the faceplate all round.",
    ],
    unknown=["true depth"],
)
jr, jm = S(T, 114.62, 160.74, 162.3, q=0.4), S(T, 114.62, 160.74, 152.8, q=0.4)
JOGH = f15(16.45, "top of the plate above the top face")
P.part(
    "jog_ring",
    "Ring round the jog",
    "ring",
    dict(dia=jr.w, h=f15(1.37, "its top line in front of the jog")),
    dims=dict(
        opening_dia=jr.w,
        inner_dia=t6(154.8, "inner circle", 0.2),
        crest_outer_dia=t6(159.4, "third circle", 0.2),
        crest_inner_dia=t6(155.2, "fourth circle", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G6+G15",
        tol=0.4,
        solids=[
            dict(
                rz=[
                    [77.4, -5],
                    [81.05, -5],
                    [81.05, 0.15],
                    [80.6, 0.8],
                    [79.7, 1.27],
                    [78.6, 1.37],
                    [77.85, 1.2],
                    [77.45, 0.7],
                    [77.4, -5],
                ]
            )
        ],
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black, slightly glossy",
    detail=["Rounded bead that stands 1.4 mm above the faceplate, a fine dark gap outside, a 1 mm gap to the jog inside."],
    refs=[
        ("B04", "ring at the front of the left jog"),
        ("G6", "five circles"),
        ("G15", "its height"),
        ("B09", "ring from behind"),
    ],
    build=["Turn the rounded bead.", "Let it into a round opening of the faceplate."],
)
GROOVE = [[75.2, 3.85], [74.15, 3.85], [73.6, 4.0], [73.3, 4.3], [66.99, 13.4], [79, 13.4], [79, 3.85]]
P.part(
    "jog_rim",
    "Jog wheel, metal rim with 32 finger grooves",
    "jog",
    dict(dia=jm.w, h=JOGH, top_dia=f15(128.2, "flat top of the plate")),
    dims=dict(
        stands_in_ring_dia=t6(154.8, "inner circle of the ring", 0.2),
        rim_h=f15(12.94, "edge between the leaning side and the flat step"),
        rim_top_dia=f15(136.0, "flat step on top"),
        wall_dia_low=f15(152.4, "at 1.7 mm above the top face"),
        wall_dia_high=f15(137.2, "at 12.66 mm above the top face"),
        groove_count=drw(32, "G6", "counted", 0),
        groove_pitch_deg=drw(11.25, "G6", "360 / 32", 0.1),
        first_groove_deg=drw(0, "G6", "one groove points to the rear", 0.5),
        groove_w=t6(4.56, "mouth of the groove"),
        groove_floor_w=t6(3.72, "its floor"),
        groove_depth=f15(0.9, "square to the leaning side", 0.3),
        groove_foot_h=f15(4.0, "its rounded lower end above the top face", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G15+G6",
        tol=0.2,
        what="turned rim, 32 grooves cut into its leaning side",
        solids=[
            dict(
                rz=[[66.2, 0.3], [76.35, 0.3], [76.4, 0.9], [76.2, 1.7], [68.6, 12.66], [68.0, 12.94], [66.0, 12.94], [66.2, 0.3]]
            )
        ]
        + [dict(pts=GROOVE, d=4.14, turn=round(11.25 * i - 90, 2), cut=True) for i in range(32)]
        + [
            dict(
                rz=[[60, 10], [65.95, 10], [65.95, 14.72], [64.1, 16.35], [63.35, 16.35], [60, 10]], colour="#dddee0", metal=True
            )
        ],
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped metal",
        scallops=32,
        scallop_len_mm=10.5,
        top_finish="grooved black sheet",
        top_color="#141416",
        rim_color="#c3c4c6",
        hub_color="#0b0b0c",
        hub_dia=68.2,
        display_dia=54.7,
        photo_color="#c3c4c6",
    ),
    material="aluminium",
    colour="#c3c4c6",
    finish="satin, fine blasted; the step and the bevel of the plate are bright turned",
    detail=[
        "The leaning side is 14 mm long and leans inward by 35 degrees.",
        "32 round-bottomed grooves run from the top edge down to 4 mm above the faceplate; the lower end is round, the top end open.",
        "On top a flat step 2 mm wide, then the plate with a bright 45 degree bevel.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the plate is touch sensitive"),
    mount="on a bearing under the faceplate; three or more screws from below",
    refs=[
        ("B04", "rim and grooves close up"),
        ("G15", "side outline"),
        ("G6", "32 grooves"),
        ("B21", "right jog"),
        ("HERO", "rim at an angle"),
    ],
    build=[
        "Turn the rim.",
        "Cut 32 grooves with a round cutter 4.5 mm wide, 0.9 mm deep.",
        "Add the bright bevelled edge of the plate.",
    ],
    unknown=["its foot below the ring"],
)
P.part(
    "jog_plate",
    "Jog wheel, black grooved sheet",
    "jog",
    dict(dia=t6(126.6, "edge of the black sheet", 0.2), h=est(0.1, "thin sheet, its thickness is not visible", 0.1)),
    dims=dict(hub_dia=S(T, 114.62, 160.74, 68.2).w, inner_dia=photo(54.7, "B04", "window compared with the 68.2 mm disc", 0.7)),
    profile=dict(
        kind="solids",
        c="drw",
        src="G6",
        tol=0.2,
        solids=[
            dict(rz=[[34.15, -2], [63.3, -2], [63.3, 0.1], [34.15, 0.1], [34.15, -2]]),
            dict(rz=[[27.35, -4], [34.05, -4], [34.05, 0.1], [27.35, 0.1], [27.35, -4]], colour="#0a0a0b"),
            dict(rz=[[27.35, -7.5], [30, -7.5], [30, -3.9], [27.35, -3.9], [27.35, -7.5]], colour="#8c8e90"),
        ],
    ),
    look=dict(type="jog_plate"),
    material="printed or anodised metal sheet",
    colour="#17171a",
    finish="black with fine concentric grooves like a record, fan-shaped highlights; middle ring gloss black",
    detail=[
        "The middle disc, 68.2 mm wide, is a clear window that is printed gloss black except for a round field of 54.7 mm.",
        "A hairline parts it from the grooved sheet.",
    ],
    refs=[
        ("B04", "sheet, hairline and window"),
        ("ORTHO", "fan-shaped highlights"),
        ("G6", "both circles"),
        ("B22", "window from above"),
    ],
    build=[
        "Flat ring with a radial anisotropic finish and very fine grooves.",
        "Gloss black ring 54.7 to 68.2 mm.",
        "Clear round window over the display.",
    ],
)

# display: every segment as drawn on page 15; the left deck of the maker's render tells which ones are lit there
SEG = {
    "0": "abcdef",
    "1": "bc",
    "2": "abged",
    "3": "abgcd",
    "4": "fgbc",
    "5": "afgcd",
    "6": "afgedc",
    "7": "abc",
    "8": "abcdefg",
    "9": "abcdfg",
    " ": "",
    "-": "g",
}
DIGITS = [
    ((23.6, 26.3, 7.5, 12.6), "1", "red"),
    ((13.7, 15.4, 14.4, 25.1), "1", "white"),
    ((16.5, 22.0, 14.4, 25.1), "2", "white"),
    ((23.3, 28.8, 14.4, 25.1), "6", "white"),
    ((30.2, 35.7, 14.4, 25.1), "3", "white"),
    ((12.9, 16.4, 26.6, 33.5), " ", "white"),
    ((17.1, 20.6, 26.6, 33.5), "3", "white"),
    ((21.4, 24.9, 26.6, 33.5), "3", "white"),
    ((25.6, 29.1, 26.6, 33.5), "7", "white"),
    ((29.9, 32.7, 27.9, 33.5), "8", "white"),
    ((18.8, 19.9, 35.7, 41.8), " ", "red"),
    ((20.0, 23.3, 35.7, 41.8), " ", "red"),
    ((23.4, 26.7, 35.7, 41.8), "3", "red"),
    ((27.1, 29.8, 36.9, 41.8), "2", "red"),
    ((31.9, 32.5, 35.8, 39.1), " ", "red"),
    ((32.6, 34.45, 35.8, 39.1), " ", "red"),
    ((34.46, 36.2, 35.8, 39.1), "8", "red"),
]
LCD_RED, LCD_WHITE, LCD_OFF = "#ff1a14", "#f6f8ff", "#141417"


def half(f):
    """the letters D and B: square corners on the left, round ones on the right"""
    q = [p for p in rrect(f["x"], f["y"], f["w"], f["h"], f["corner_r"], 3) if p[0] > f["x"]]
    up, low = sorted((p for p in q if p[1] < f["y"]), key=lambda p: p[0]), sorted(
        (p for p in q if p[1] >= f["y"]), key=lambda p: -p[0]
    )
    return [[f["x0"], f["y0"]]] + up + low + [[f["x0"], f["y1"]]]


def lcd():
    out, by = [], {}
    for f in L.F.values():
        if (
            f["fill"] == "#231f20"
            and f["kind"] != "open"
            and math.hypot(f["x"] - 25, f["y"] - 25) < 18
            and max(f["w"], f["h"]) < 5.4
        ):
            by.setdefault(f["path"], []).append(f)
    outline = lambda f: [
        [round(x - 25, 2), round(y - 25, 2)]
        for x, y in (simplify([list(q) for q in f["pts"]], 0.025) if f.get("pts") else half(f))
    ]
    for shapes in by.values():
        shapes.sort(key=lambda f: -f["w"] * f["h"])
        while shapes:  # one letter with its holes
            f = shapes.pop(0)
            inner = [g for g in shapes if g["x0"] >= f["x0"] and g["x1"] <= f["x1"] and g["y0"] >= f["y0"] and g["y1"] <= f["y1"]]
            shapes = [g for g in shapes if g not in inner]
            x, y = f["x"], f["y"]
            hue, on = "red" if y < 13 or y > 34 else "white", True
            for (x0, x1, y0, y1), n, _ in DIGITS:
                if x0 <= x <= x1 and y0 <= y <= y1:
                    u, v = (x - x0) / (x1 - x0), (y - y0) / (y1 - y0)
                    if x1 - x0 < 2 and n in "1 " and y0 < 36 and x1 - x0 != 1.85:
                        seg = "b" if v < 0.5 else "c"
                    else:
                        seg = (
                            ("a" if v < 0.16 else "g" if 0.4 < v < 0.6 else "d" if v > 0.84 else "")
                            if 0.25 < u < 0.75
                            else ("b" if v < 0.5 else "c") if u > 0.5 else ("f" if v < 0.5 else "e")
                        )
                    on = seg in SEG[n]
            if 13 < x < 17.5 and 36.1 < y < 38.3:
                on = False  # arrow down
            if 9 < x < 12.2 and 29 < y < 31:
                on = False  # minus of the time
            out.append(
                dict(
                    xy=outline(f),
                    h=0.05,
                    at=[0, 0, 0],
                    colour=(LCD_RED if hue == "red" else LCD_WHITE) if on else LCD_OFF,
                    **({"holes": [outline(g) for g in inner]} if inner else {}),
                    **({"glow": 1.0} if on else {}),
                )
            )

    def cell(r0, r1, a0, a1, colour, on):
        turn = lambda r, a: [round(r * math.sin(math.radians(a)), 2), round(-r * math.cos(math.radians(a)), 2)]
        return dict(
            xy=[turn(r1, a0), turn(r1, (a0 + a1) / 2), turn(r1, a1), turn(r0, a1), turn(r0, (a0 + a1) / 2), turn(r0, a0)],
            h=0.05,
            colour=colour if on else LCD_OFF,
            **({"glow": 1.0} if on else {}),
        )

    step = 360 / 52
    out += [cell(20.55, 25.0, step * k + 0.35, step * (k + 1) - 0.35, LCD_RED, k != 5) for k in range(52)] + [
        cell(18.28, 19.86, step * k + 0.45, step * (k + 1) - 0.45, LCD_WHITE, k < 40) for k in range(52)
    ]
    return out


P.part(
    "jog_display",
    "Round LCD in the middle of the jog",
    "display",
    dict(dia=photo(54.6, "B04", "fills the round window", 0.7), h=est(0.6, "glass of the LCD", 0.4)),
    dims=dict(
        outer_ring_dia=f15(50.0, "outer ends of the 52 red bars"),
        outer_ring_inner_dia=f15(41.1, "their inner ends"),
        outer_segments=f15(52, "counted", 0),
        inner_ring_dia=f15(39.7, "outer edge of the 52 white cells"),
        inner_ring_inner_dia=f15(36.6, "their inner edge"),
        inner_segments=f15(52, "counted", 0),
        bpm_digit_h=f15(10.4, "y 14.6 to 25.0"),
        time_digit_h=f15(6.5, "y 26.8 to 33.3"),
        pitch_digit_h=f15(5.8, "y 35.9 to 41.7"),
        depth_below_plate=est(6.0, "seen on B04: the grey wall of the window shows above the picture", 2.5),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G15",
        tol=0.15,
        what="every segment of the display as the user guide draws it, own zero in the middle; lit as on the left deck of the maker render",
        solids=[dict(cyl=[54.6, 0.6], at=[0, 0, -0.6], colour="#050507")] + lcd(),
    ),
    look=dict(type="display", style="lcd round", display_dia=54.7),
    material="LCD behind a clear window",
    colour="#050507",
    finish="gloss",
    detail=[
        "Black picture: outer ring of 52 red bars (position), inner ring of 52 white cells (track progress), DECK and its number red, BPM, time, KEY and lock white, pitch arrows, pitch value and range red.",
        "Real photos show it blue-black with light grey ground when seen from the side.",
        "Off, the field is dark grey.",
    ],
    light=dict(colour="#ff1a14", where="bars, deck and pitch; the figures of BPM and time are white"),
    refs=[
        ("G15", "all nine display fields"),
        ("ORTHO", "both displays lit"),
        ("B04", "real display close up"),
        ("B22", "both real displays lit"),
    ],
    build=[
        "Black disc under the clear window.",
        "Lay the segments on it as given in the profile, each its own light.",
        "Grey cylinder wall between the window and the display.",
    ],
    unknown=["exact depth below the window"],
)


# ---- 8. faders, switches, meters and small lights ---------------------------------------------------------------------------
def capline(top, w, base, end, lower, slope=0.26):
    """groove and white line at both ends of a fader cap: over the top edge and down the end face; end = half length at the top"""
    out = []
    for s in (-1, 1):
        out += [
            dict(box=[4.4, 2.01, 1.2], at=[s * (end - 1.55), 0, top - 0.5], cut=True),
            dict(
                pts=[
                    [s * (lower - 0.45), base - 0.1],
                    [s * (lower + 1), base - 0.1],
                    [s * (end + 1.5), top + 0.5],
                    [s * (end - 0.35), top + 0.5],
                ],
                d=2.01,
                cut=True,
            ),
        ]
    for s in (-1, 1):
        out += [
            dict(box=[3.9, 1.0, 0.5], at=[s * (end - 1.95), 0, top - 0.85], colour="#f4f4f4"),
            dict(
                pts=[
                    [s * (lower - 0.7), base + 0.3],
                    [s * (lower - 0.3), base + 0.3],
                    [s * (end - 0.12), top - 0.4],
                    [s * (end - 0.6), top - 0.4],
                ],
                d=1.0,
                colour="#f4f4f4",
            ),
        ]
    return out


B0 = f15(2.18, "gap between faceplate and cap")
FT = f15(17.14, "F-line at z 63.06, top of the cap above the top face")
WIDE = [[-10.0, 2.18], [10.0, 2.18], [9.745, 15.35], [9.62, 16.2], [9.36, 17.14], [-9.36, 17.14], [-9.62, 16.2], [-9.745, 15.35]]
NARROW = [
    [-4.49, 2.18],
    [4.49, 2.18],
    [3.15, 15.35],
    [2.95, 16.05],
    [2.49, 16.62],
    [1.9, 17.0],
    [1.18, 17.14],
    [-1.18, 17.14],
    [-1.9, 17.0],
    [-2.49, 16.62],
    [-2.95, 16.05],
    [-3.15, 15.35],
]
LEVER = lambda x, z: dict(box=[x, 4.0, z + 6], at=[0, 0, -6], colour="#8d8f92", metal=True)
P.part(
    "fader_cap",
    "Cap of the channel faders and the crossfader",
    "fader_cap",
    dict(
        cap=dict(
            w=f15(20.0, "foot of the wide side"),
            d=f15(8.98, "foot of the narrow side"),
            h=FT,
            color="#0f0f10",
            finish="satin",
            line=True,
            line_color="#f4f4f4",
        )
    ),
    dims=dict(
        base_above_panel=B0,
        body_h=f15(14.96, "foot to top"),
        top_w=f15(18.72, "wide side at the top"),
        top_d=f15(6.3, "narrow side below its rounded top"),
        top_flat_d=f15(2.36, "flat strip on the very top"),
        groove_w=t6(2.01, "groove at both ends"),
        line_w=t6(1.0, "white line in it"),
        line_len_top=t6(3.9, "from each end over the top", 0.4),
        lever_w=f15(1.2, "lever under the cap"),
        lever_d=est(4.0, "flat metal lever, seen on a video still", 1.5),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G15",
        tol=0.15,
        what="body that the wide and the narrow outline share, grooves with white lines at both ends, lever below; heights from the faceplate",
        solids=[dict(pts=WIDE, d=12, within=dict(pts=NARROW, d=24, turn=90))]
        + capline(17.14, 20, 2.18, 9.36, 10.0)
        + [LEVER(1.2, 9.5)],
    ),
    look=dict(type="channel_fader", style="wedge white_end_lines"),
    material="ABS plastic",
    colour="#0f0f10",
    finish="satin black, fine texture",
    detail=[
        "Wedge with a rounded top, 9.0 mm deep at its foot.",
        "A white line lies in a small groove at each end: 3.9 mm over the top and all the way down the end face. The middle of the top is plain.",
        "The same cap sits on the crossfader, turned by 90 degrees and 0.9 mm higher.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=t6(44.8, "scale from y 222.62 to 267.45")),
    mount="push fit on the slider lever",
    refs=[
        ("B05", "three caps and the crossfader close up"),
        ("G15", "both outlines"),
        ("B21", "channel caps"),
        ("ORTHO", "five caps from above"),
    ],
    build=[
        "Cross the wide and the narrow outline.",
        "Cut a groove 2 mm wide into both ends.",
        "Lay the white line in it.",
        "Thin metal lever from the slot into the cap.",
    ],
)
PB, PT = f15(0.98, "gap between faceplate and cap"), f15(10.98, "ridge of the cap")
SIDE = [
    [-8.7, 0.98],
    [8.7, 0.98],
    [8.7, 3.15],
    [8.25, 3.45],
    [7.95, 3.8],
    [6.6, 4.3],
    [5.2, 5.4],
    [4.1, 6.9],
    [3.45, 8.3],
    [3.0, 9.3],
    [2.2, 10.45],
    [1.2, 10.98],
]
P.part(
    "pitch_cap",
    "Cap of the pitch fader",
    "fader_cap",
    dict(
        cap=dict(
            w=t6(19.95, "x 9.71 to 29.66"),
            d=t6(17.4, "y extent of the cap"),
            h=PT,
            color="#0f0f10",
            finish="satin",
            line=True,
            line_color="#f4f4f4",
        )
    ),
    dims=dict(
        base_above_panel=PB,
        top_w=f15(19.0, "ridge, x 10.19 to 29.19"),
        ridge_flat_d=t6(2.4, "flat strip on the ridge", 0.3),
        lip_h=f15(3.8, "line at the foot of the hollow side"),
        hollow_line_h=f15(8.33, "second line"),
        groove_w=t6(2.0, "groove at both ends"),
        line_w=t6(1.0, "white line in it"),
        lever_w=f15(1.2, "lever under the cap"),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G15+G6",
        tol=0.3,
        what="front outline crossed with the hollow side outline",
        solids=[
            dict(
                pts=[[-9.98, 0.98], [9.98, 0.98], [9.95, 3.4], [9.5, 10.98], [-9.5, 10.98], [-9.95, 3.4]],
                d=18,
                within=dict(pts=SIDE + [[-y, z] for y, z in SIDE[2:][::-1]], d=24, turn=90),
            )
        ]
        + capline(10.98, 20, 0.98, 9.5, 9.98)
        + [LEVER(1.2, 5)],
    ),
    look=dict(type="pitch_fader", style="saddle white_end_lines"),
    material="ABS plastic",
    colour="#0f0f10",
    finish="satin black, fine texture",
    detail=[
        "A ridge across the middle, both sides hollowed out for the fingers and ending in a low lip.",
        "White line in a groove at both ends, over the ridge and down the end face.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=t6(99.7, "scale from y 157.73 to 257.41"), detent="middle (0 %), est"),
    mount="push fit on the slider lever",
    refs=[
        ("B23", "left pitch fader close up"),
        ("B04", "cap at an angle"),
        ("G15", "front outline and its lines"),
        ("HERO", "right cap"),
    ],
    build=["Cross the front and the side outline.", "Soften the hollow sides.", "Groove and white line at both ends."],
)
STEEL = dict(material="metal", colour="#c9cbce", finish="bright satin, fine turned end")


def lever(
    id,
    name,
    open_w,
    open_d,
    r,
    dia,
    top_dia,
    h,
    tag,
    refs,
    face="top",
    kind="switch",
    size=None,
    detail=(),
    motion=None,
    src="G6",
    off=(0, 0),
    **kw,
):
    """round metal lever in a dark oval opening; the part stands in the middle of the opening, off = where the lever stands in the position shown"""
    P.part(
        id,
        name,
        kind,
        size,
        dims=dict(
            opening_w=open_w,
            opening_d=open_d,
            opening_corner_r=t6(r, "round ends", 0.2) if face == "top" else f15(r, "round ends", 0.2),
            lever_dia=dia,
            lever_top_dia=top_dia,
            **kw,
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src=src,
            tol=0.3,
            solids=[
                dict(
                    rz=[[float(dia) / 2, -5], [float(dia) / 2, float(h) - 0.35], [float(top_dia) / 2, float(h)]],
                    at=[off[0], off[1], 0],
                ),
                dict(box=[float(open_w) + 3, float(open_d) + 3, 0.5], at=[0, 0, -5.4], colour="#060607"),
            ],
        ),
        look=dict(type="switch", style="slide", lever="round post", lever_color="#c9cbce"),
        detail=list(detail),
        motion=motion,
        refs=refs,
        build=["Oval opening, dark inside.", "Round metal post with a small bevel, moves along the opening."],
        unknown=["the slide switch itself under the plate"],
        **STEEL,
    )


a1, a2 = S(T, 236.53, 196.68, 12.41, 6.48), S(T, 212.56, 74.37, 6.49, 8.91)
lever(
    "toggle_assign",
    "Crossfader assign switch A / OFF / B",
    a1.w,
    a1.h,
    3.23,
    t6(5.11, "lever"),
    t6(4.58, "its flat end"),
    f15(5.48, "F-line above the top face"),
    "G15",
    [("B24", "four of them close up"), ("G6", "opening and lever"), ("B25", "at an angle"), ("B05", "two of them")],
    size=dict(dia=t6(5.11, "lever"), h=f15(5.48, "highest line above the top face")),
    src="G6+G15",
    detail=["Three positions, 3.0 mm apart; the lever stands 5.5 mm above the faceplate."],
    motion=dict(kind="slide", axis="x", positions=3, travel_mm=t6(5.94, "x 233.55 to 239.49")),
    position_pitch=t6(2.97, "x 233.55, 236.53 and 239.49"),
)
lever(
    "toggle_source",
    "LINE / PC switch",
    a2.w,
    a2.h,
    3.24,
    t6(5.15, "lever"),
    t6(4.55, "its flat end"),
    r16(0.49, "its end is almost level with the faceplate"),
    "G16",
    [("B20", "left one close up"), ("G6", "opening and lever"), ("B04", "left one at an angle"), ("B22", "both")],
    size=dict(dia=t6(5.15, "lever"), h=r16(0.49, "line above the top face")),
    src="G6+G16",
    detail=["Two positions, 2.4 mm apart; the lever ends about level with the faceplate, so that nobody moves it by accident."],
    motion=dict(kind="slide", axis="y", positions=2, travel_mm=t6(2.42, "y 73.16 and 75.58")),
    position_pitch=t6(2.42, "y 73.16 and 75.58"),
    off=(0, -1.21),
)
lever(
    "switch_split",
    "SPLIT switch",
    f15(11.52, "opening"),
    f15(7.57, "opening"),
    3.78,
    f15(4.93, "lever"),
    f15(4.3, "its flat end", 0.4),
    photo(3.2, "ORTHO", "ends 322.2 mm from the rear edge, wall at 319", 0.7),
    "G15",
    [
        ("B11", "silver lever between MIX and GAIN"),
        ("G15", "opening and lever"),
        ("FRONT", "maker render"),
        ("B10", "real unit, straight on"),
    ],
    face="front",
    size=dict(dia=f15(4.93, "lever"), protrude=photo(3.2, "ORTHO", "ends 322.2 mm from the rear edge, wall at 319", 0.7)),
    src="G15",
    detail=["Two positions: left OFF, right ON; shown at OFF as on the photos."],
    motion=dict(kind="slide", axis="x", positions=2, travel_mm=f15(4.45, "x 434.65 and 439.1")),
    position_pitch=f15(4.45, "x 434.65 and 439.1"),
    off=(-2.23, 0),
)


def meter(id, name, w, cols, refs, count):
    fr, D1 = 39.17, est(1.6, "only the slope and its shadow are visible", 0.7)
    pocket = [q for x in cols for q in (dict(inset=[[0.5, -1.6], [0, 0.06]], w=4.55, d=37.48, r=0.2, at=[x, 0, 0], cut=True),)]
    floor = [dict(box=[3.55, 36.4, 0.04], at=[x, 0, -1.6], colour="#0c0c0e") for x in cols]
    cells = [dict(box=[2.12, 5.04, 0.05], at=[x, -13.98 + 6.99 * i, -1.57], colour="#5b6068") for x in cols for i in range(5)]
    P.part(
        id,
        name,
        "lens",
        dict(w=w, d=t6(39.17, "F18823", 0.1), h=est(0.05, "its rim is level with the faceplate", 0.2)),
        dims=dict(
            opening_w=w,
            opening_d=t6(39.17, "F18823", 0.1),
            opening_corner_r=t6(0.3, "corner", 0.2),
            well_w=t6(4.55, "upper edge of the slope", 0.1),
            well_d=t6(37.48, "upper edge of the slope", 0.1),
            floor_w=t6(3.55, "floor", 0.1),
            floor_d=t6(35.43, "floor", 0.1),
            depth=D1,
            led_w=t6(1.83, "inner line of a window", 0.1),
            led_d=t6(4.8, "inner line of a window", 0.1),
            window_w=t6(2.12, "outer line of a window", 0.1),
            window_d=t6(5.04, "outer line of a window", 0.1),
            led_pitch=t6(6.99, "y 96.34 to 124.30", 0.05),
            leds_below_window_top=D1 - 0.1,
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="G6",
            tol=0.3,
            what="plan from the drawing, the depth is estimated",
            solids=[dict(inset=[[0, -3], [0, 0.05]], w=float(w), d=fr, r=0.3)] + pocket + floor + cells,
        ),
        look=dict(type="led_meter", style="segments", columns=len(cols)),
        material="black plastic frame, smoked windows",
        colour="#0e0e10",
        finish="satin frame, glossy windows",
        light=dict(colour="white (first from the rear) and red (the other four)", count=count),
        detail=[
            "Tray with sloping sides; in its floor five oblong windows in a row.",
            "Off, the windows are bluish grey. The one nearest the rear lights white, the other four red (maker render and maker video).",
        ],
        refs=refs,
        build=["Shallow tray.", "Five windows, each with its own light."],
        unknown=["true depth"],
    )


meter(
    "meter_channel",
    "Channel level meter",
    S(T, 214.05, 110.32, 6.2, 39.17).w,
    [0],
    [("B20", "left ones close up"), ("G6", "frame and five windows"), ("B22", "four of them"), ("B04", "left one at an angle")],
    5,
)
meter(
    "meter_master",
    "MASTER level meter",
    S(T, 284.0, 110.31, 11.18, 39.17).w,
    [-2.5, 2.5],
    [("B20", "close up"), ("G6", "frame with two rows of five windows"), ("B22", "middle of the unit")],
    10,
)
LED = dict(material="clear plastic light guide", colour="#c6cad2", finish="smooth, slightly raised")
tri = [[-2.52, 2.17], [2.52, 2.17], [0, -2.17]]
P.part(
    "led_arrow",
    "Pitch arrow light (points up; the lower one is turned round)",
    "led",
    dict(w=S(T, 35.69, 196.98, 5.04, 4.33).w, d=S(T, 35.69, 196.98, 5.04, 4.33).h, h=f15(0.49, "line above the top face")),
    dims=dict(hole_gap=t6(0.35, "line round the triangle", 0.1)),
    profile=dict(kind="solids", c="drw", src="G6+G15", tol=0.2, solids=[dict(xy=tri, h=1.49, at=[0, 0, -1.0])]),
    look=dict(type="led", style="triangle"),
    light=dict(colour="#ffffff", where="whole triangle (user guide: pitch takeover arrows)"),
    refs=[("B04", "both arrows close up"), ("G6", "triangles"), ("B23", "beside the pitch fader"), ("G13", "what they show")],
    detail=["Milky white when off."],
    build=["Triangle 0.5 mm above the faceplate."],
    **LED,
)
P.part(
    "led_zero",
    "Light of the 0 % position",
    "led",
    dict(
        w=t6(5.04, "x 33.1 to 38.2"),
        d=t6(2.17, "y 206.4 to 208.6"),
        h=f15(0.49, "line above the top face"),
        corner_r=t6(0.2, "corner", 0.2),
    ),
    dims=dict(hole_gap=t6(0.35, "line round the bar", 0.1)),
    look=dict(type="led", style="bar"),
    light=dict(colour="#ffffff", where="whole bar"),
    refs=[("B04", "bar close up"), ("G6", "bar"), ("B23", "beside the pitch fader"), ("ORTHO", "lit on the right deck")],
    detail=["Milky white when off, lights white at 0 %."],
    build=["Bar 0.5 mm above the faceplate."],
    **LED,
)


# ---- 9. pieces of the front and rear wall (height = out of the wall, x to the right and y down as one looks at that wall) ----
GOLD, NICKEL = "#d9b45f", "#cfd1d3"
out = lambda v, src, how, tol=0.8: photo(
    round(v + float(SET), 2), src, how + "; plus the 1.0 mm that the wall lies behind the case edge", tol
)


def rca(id, name, ink, word, same=None):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=r16(8.28, "gold barrel, F1142 and F1144"),
            protrude=out(6.6, "ORTHO", "ends 6.6 mm behind the rear edge of the case"),
        ),
        dims=dict(
            opening_dia=S(R, 434.37, 20.38, 9.73).w,
            insert_dia=S(R, 434.38, 20.38, 6.31, 6.21).w,
            pin_hole_dia=S(R, 434.38, 20.36, 3.99).w,
            base_dia=est(12.0, "black socket block behind the wall, dark in the gap", 2),
            base_recess=est(2.6, "dark behind the wall", 1.5),
            rim_bevel=photo(0.6, "B09", "bright rounded front edge", 0.3),
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="G16+B09",
            tol=0.3,
            solids=[
                dict(cyl=[12.0, 1.6], at=[0, 0, -4.2], colour="#070707"),
                dict(
                    rz=[
                        [1.99, -4],
                        [4.14, -4],
                        [4.14, 6.9],
                        [4.0, 7.3],
                        [3.65, 7.6],
                        [3.12, 7.6],
                        [3.12, 5],
                        [1.99, 5],
                        [1.99, -4],
                    ],
                    colour=GOLD,
                    metal=True,
                ),
                dict(rz=[[1.99, 3], [3.12, 3], [3.12, 7.55], [2.5, 7.55], [2.15, 7.3], [1.99, 6.6], [1.99, 3]], colour=ink),
                dict(cyl=[3.98, 0.3], at=[0, 0, 0.5], colour="#030303"),
            ],
        ),
        look=dict(type="socket", style=f"rca_{word}"),
        material="gold-plated barrel, plastic insert",
        colour=f"{GOLD} barrel, {ink} insert",
        finish="polished gold, glossy plastic",
        standard="rca-panel-jack",
        refs=[
            ("B09", "four of them close up"),
            ("G16", "four circles"),
            ("B08", "BOOTH and MASTER"),
            ("ORTHO", "how far they stand out"),
        ],
        detail=[
            "Plain gold barrel with a rounded front edge, the coloured insert is level with it, its hole has a rounded edge.",
            "It comes through a hole in the wall that is 0.7 mm larger all round; behind it everything is black.",
            "Red = right, white = left. Seen from behind, red is the left one of each pair.",
        ],
        build=[
            "Gold tube with a rounded rim.",
            f"{word.capitalize()} insert level with the rim, dark hole in it.",
            "Dark ring round it in the wall.",
        ],
        same_as=same,
    )


rca("rca_red", "RCA socket, red (right)", "#d7262b", "red")
rca("rca_white", "RCA socket, white (left)", "#f1f0ec", "white", "rca_red")
for id, name, p in (("usb_b", "USB type B socket", None),):
    P.part(
        id,
        name,
        "socket",
        dict(
            w=r16(11.9, "x 478.39 to 490.31, plate"),
            hgt=r16(10.7, "z 12.51 to 23.17, plate"),
            protrude=photo(0.1, "B09", "its bright rim is level with the wall", 0.3),
        ),
        dims=dict(
            opening_w=r16(12.7, "x 478.0 to 490.7"),
            opening_d=r16(11.28, "z 12.20 to 23.48"),
            inner_w=r16(8.49, "x 480.08 to 488.58"),
            inner_h=r16(7.75, "z 14.12 to 21.87"),
            corner_cut=r16(1.98, "the two upper corners are cut at 45 degrees"),
            tongue_w=r16(5.57, "x 481.56 to 487.13"),
            tongue_h=r16(3.16, "z 16.37 to 19.52"),
            depth=est(8.5, "usual depth of this socket", 2),
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="G16",
            tol=0.2,
            solids=[
                dict(box=[11.9, 10.7, 9], r=0.9, at=[0, 0, -8.9]),
                dict(
                    xy=[[-4.25, 3.72], [4.25, 3.72], [4.25, -2.03], [2.27, -4.03], [-2.27, -4.03], [-4.25, -2.03]],
                    h=9,
                    at=[0, 0, -8.5],
                    cut=True,
                ),
                dict(
                    xy=[[-4.24, 3.71], [4.24, 3.71], [4.24, -2.02], [2.26, -4.02], [-2.26, -4.02], [-4.24, -2.02]],
                    h=0.2,
                    at=[0, 0, -8.5],
                    colour="#0a0a0b",
                ),
                dict(box=[5.57, 3.16, 7.6], r=0.2, at=[0, -0.1, -8.4], colour="#151516"),
            ],
        ),
        look=dict(type="socket", style="usb_b"),
        material="nickel-plated steel shell, black tongue",
        colour=NICKEL,
        finish="satin nickel",
        standard="usb-b-receptacle",
        refs=[("B09", "both sockets close up"), ("G16", "plate, opening and tongue"), ("REAR", "maker render")],
        detail=[
            "The front of the shell is a flat plate that fills the hole in the wall except for a gap of 0.4 mm.",
            "The two upper corners of the hole are cut at 45 degrees.",
        ],
        build=["Plate level with the wall.", "House-shaped hole, black tongue a little below its middle."],
    )
P.part(
    "dc_jack",
    "DC socket 12 V",
    "socket",
    dict(
        w=r16(8.99, "x 507.83 to 516.82"),
        hgt=r16(10.92, "z 12.41 to 23.34"),
        protrude=photo(0, "B09", "level with the wall", 0.3),
    ),
    dims=dict(
        opening_w=r16(9.69, "x 507.47 to 517.17"),
        opening_d=r16(11.6, "z 12.09 to 23.69"),
        opening_corner_r=r16(0.88, "corner of the hole"),
        hole_dia=S(R, 512.32, 18.89, 6.31, 6.17).w,
        hole_above_middle=r16(1.0, "centre z 18.89 against 17.89"),
        pin_dia=r16(2.22, "x 511.21 to 513.43"),
        depth=est(9, "usual depth of this socket", 2),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G16",
        tol=0.2,
        solids=[
            dict(box=[8.99, 10.92, 9.5], r=0.6, at=[0, 0, -9.5]),
            dict(cyl=[6.24, 9], at=[0, -1.0, -8.5], cut=True),
            dict(cyl=[2.22, 7.0], at=[0, -1.0, -8.5], colour=NICKEL, metal=True),
        ],
    ),
    look=dict(type="socket", style="dc"),
    material="black plastic, bright pin",
    colour="#101011",
    finish="satin",
    standard="dc-barrel-jack",
    refs=[("B09", "close up"), ("G16", "block, hole and pin"), ("REAR", "maker render")],
    detail=[
        "A plain black block fills the rectangular hole; the round hole sits 1 mm above its middle.",
        "Centre pin, plus pole inside (sign above it).",
    ],
    build=["Block level with the wall.", "Round hole with a bright pin."],
    unknown=["pin size of the plug is not given in the guide"],
)
P.part(
    "power_bezel",
    "Ring round the POWER key",
    "bezel",
    dict(dia=S(R, 532.31, 18.87, 16.46).w, protrude=out(1.6, "ORTHO", "stands 1.6 mm behind the rear edge of the case", 0.7)),
    dims=dict(
        opening_dia=S(R, 532.29, 18.87, 17.7).w,
        inner_dia=r16(15.3, "circle F702"),
        lip_w=photo(1.1, "B09", "raised black ring", 0.4),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G16+B09",
        tol=0.4,
        solids=[
            dict(
                rz=[
                    [7.65, -4],
                    [8.82, -4],
                    [8.82, -0.1],
                    [8.23, 0.1],
                    [8.23, 2.0],
                    [8.0, 2.45],
                    [7.8, 2.6],
                    [7.65, 2.45],
                    [7.65, -4],
                ]
            )
        ],
    ),
    look=dict(type="bezel"),
    material="black plastic",
    colour="#0d0d0e",
    finish="glossy",
    refs=[("B09", "ring and key close up"), ("G16", "circles"), ("REAR", "maker render")],
    build=["Black ring with a rounded front edge, let into a round hole."],
)


def arc_band(r0, r1, a0, a1, n=20):
    turn = lambda r, a: [round(r * math.sin(math.radians(a)), 3), round(-r * math.cos(math.radians(a)), 3)]
    A = [a0 + (a1 - a0) * i / n for i in range(n + 1)]
    return [turn(r1, a) for a in A] + [turn(r0, a) for a in A[::-1]]


P.part(
    "power_key",
    "POWER key",
    "button",
    dict(dia=r16(15.13, "circle F704"), protrude=out(1.0, "B09", "its face lies a little behind the edge of the ring", 0.8)),
    dims=dict(
        cap_dia=r16(14.28, "metal face, F1949 and F1969"),
        icon_dia=r16(8.5, "outer edge of the sign, F1960"),
        icon_line=r16(1.13, "width of its line", 0.15),
        icon_bar_h=photo(4.6, "B09", "upright bar of the sign", 0.5),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G16+B09",
        tol=0.4,
        solids=[
            dict(rz=[[7.56, -4], [7.56, 1.4], [7.14, 1.8]], colour="#0f0f10"),
            dict(rz=[[7.1, 1.2], [7.1, 1.85], [6.8, 2.0]], colour="#d4d6d8", metal=True),
            dict(xy=arc_band(3.12, 4.25, 32, 328), h=0.05, at=[0, 0, 1.99], colour="#0a0a0b"),
            dict(box=[1.13, 4.6, 0.05], at=[0, -2.0, 1.99], colour="#0a0a0b"),
        ],
    ),
    look=dict(type="button", style="metal_bezel round_icon", cap_icon="power"),
    material="metal-coated cap",
    colour="#d4d6d8",
    finish="spun silver, black power sign",
    motion=dict(kind="press", axis="z", travel_mm=est(2.5, "usual push switch that stays in", 1)),
    refs=[("B09", "key close up"), ("G16", "cap and sign"), ("REAR", "maker render")],
    detail=["Bright silver cap, the power sign is black and thick."],
    build=["Round cap with a small bevel.", "Black ring with a gap at the top and an upright bar."],
    unknown=["whether it lights"],
)
lever(
    "switch_phono",
    "LINE / PHONO switch",
    S(R, 448.89, 18.77, 7.69, 10.06).w,
    S(R, 448.89, 18.77, 7.69, 10.06).h,
    3.84,
    r16(5.99, "outer arcs F1160 to F1162"),
    S(R, 448.87, 20.01, 4.97).w,
    out(3.4, "ORTHO", "ends 3.4 mm behind the rear edge of the case"),
    "G16",
    [("B09", "both, close up"), ("G16", "opening and lever"), ("REAR", "maker render")],
    face="rear",
    size=dict(
        dia=r16(5.99, "outer arcs F1160 to F1162"), protrude=out(3.4, "ORTHO", "ends 3.4 mm behind the rear edge of the case")
    ),
    src="G16",
    detail=[
        "Two positions: up LINE, down PHONO; drawn and photographed at LINE.",
        "Turned metal post with a flat end and a small bevel.",
    ],
    motion=dict(kind="slide", axis="z", positions=2, travel_mm=r16(2.49, "z 17.52 and 20.01")),
    position_pitch=r16(2.49, "z 17.52 and 20.01"),
    off=(0, -1.24),
)
P.part(
    "jack_635",
    "6.35 mm jack (microphones, headphones)",
    "socket",
    dict(dia=S(R, 195.06, 17.88, 9.2, 9.04).w, protrude=photo(0.15, "B08", "bright ring about level with the wall", 0.3)),
    dims=dict(
        opening_dia=S(R, 195.06, 17.91, 9.77, 9.67).w,
        bush_dia=S(R, 195.06, 17.89, 8.78, 8.66).w,
        step_dia=S(R, 195.08, 17.89, 6.84).w,
        hole_dia=S(R, 195.06, 17.88, 6.31, 6.17).w,
        ring_w=r16(0.97, "8.78 to 6.84, half", 0.15),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G16",
        tol=0.2,
        solids=[
            dict(
                rz=[[3.42, -6], [4.6, -6], [4.6, 0.0], [4.39, 0.15], [3.6, 0.15], [3.42, -0.1], [3.42, -6]],
                colour=NICKEL,
                metal=True,
            ),
            dict(rz=[[3.13, -6], [3.42, -6], [3.42, -0.6], [3.13, -0.9], [3.13, -6]], colour="#0c0c0d"),
            dict(cyl=[6.8, 0.3], at=[0, 0, -6], colour="#030303"),
        ],
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="nickel-plated bush",
    colour=NICKEL,
    finish="satin nickel",
    standard="jack-6.35-panel",
    refs=[
        ("B08", "both microphone jacks close up"),
        ("G16", "five circles"),
        ("B11", "headphone jack on the front"),
        ("G15", "the same circles on the front"),
    ],
    detail=["Bright ring about 1 mm wide, level with the wall; no nut."],
    build=["Bright ring, dark hole."],
)
P.part(
    "jack_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=f15(6.97, "outer circle", 0.1), protrude=photo(0.1, "B11", "level with the wall", 0.3)),
    dims=dict(
        opening_dia=f15(7.6, "hole in the wall", 0.1), step_dia=f15(4.0, "inner circle", 0.1), hole_dia=f15(3.6, "hole", 0.1)
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G15",
        tol=0.2,
        solids=[
            dict(rz=[[1.8, -6], [3.485, -6], [3.485, 0], [3.3, 0.1], [2.1, 0.1], [1.8, -0.2], [1.8, -6]]),
            dict(cyl=[3.6, 0.3], at=[0, 0, -6], colour="#030303"),
        ],
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    material="black plastic bush",
    colour="#101011",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("B11", "beside the large jack"), ("G15", "four circles"), ("FRONT", "maker render")],
    build=["Black bush level with the wall, hole 3.6 mm."],
)
XREC = photo(2.0, "B08", "the ring lies behind the edge of the opening", 1.0)
P.part(
    "xlr_male",
    "Balanced output, XLR male",
    "socket",
    dict(
        dia=S(R, 86.15, 16.89, 20.16, 20.05).w,
        protrude=photo(0.05, "B08", "the opening itself is level with the wall, the socket lies in it", 0.3),
    ),
    dims=dict(
        ears_w=r16(32.89, "x 69.71 to 102.6 over both screw ears", 0.2),
        ears_h=r16(6.07, "z 13.84 to 19.91"),
        cavity_dia=S(R, 86.15, 16.89, 16.07, 15.91).w,
        pin_dia=S(R, 86.15, 12.86, 2.4, 2.38).w,
        pin_circle_r=r16(4.0, "pins 4.03 above and below the middle and 3.94 to the right, seen from behind"),
        screw_pitch=r16(26.86, "x 72.72 to 99.58", 0.15),
        face_recess=XREC,
        cavity_depth=est(13, "usual depth of this socket", 3),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G16+B08",
        tol=0.4,
        what="opening with two ears, black ring behind it, three pins",
        solids=[
            dict(rz=[[8.03, -15], [10.07, -15], [10.07, -2.3], [9.8, -2.0], [8.03, -2.0], [8.03, -15]]),
            dict(cyl=[16.1, 0.5], at=[0, 0, -15], colour="#050506"),
        ]
        + [dict(box=[7.2, 6.0, 1.2], at=[s * 12.85, 0, -4.6], colour="#0d0d0e") for s in (-1, 1)]
        + [
            dict(rz=[[1.2, -14.8], [1.2, -5.2], [0.75, -4.6], [0, -4.4]], at=[x, y, 0], colour="#d9dadb", metal=True)
            for x, y in ((0, -4.03), (0, 4.03), (3.94, 0))
        ],
    ),
    look=dict(type="socket", style="xlr_male"),
    material="black plastic, bright pins",
    colour="#17171a",
    finish="satin black",
    standard="xlr-panel-male",
    refs=[("B08", "both sockets close up"), ("G16", "opening, ears, cavity, pins and screws"), ("REAR", "maker render")],
    detail=[
        "Round opening with an ear on each side, a black cross head screw in each ear.",
        "Three pins: one above, one below and one to the right of the middle, seen from behind.",
    ],
    build=[
        "Cut the opening with both ears.",
        "Black ring about 2 mm behind the wall, deep dark cavity.",
        "Three round-ended pins.",
        "Two screws xlr_screw.",
    ],
    unknown=["exact depth of the cavity"],
)
P.part(
    "xlr_screw",
    "Screw of the XLR sockets",
    "screw",
    dict(dia=S(R, 99.58, 16.89, 5.99, 5.89).w, protrude=est(1.4, "usual pan head", 0.5)),
    dims=dict(cross_w=photo(3.6, "B08", "cross recess", 0.5)),
    profile=dict(
        kind="solids",
        c="drw",
        src="G16+B08",
        tol=0.4,
        solids=[
            dict(rz=[[3.0, 0], [3.0, 0.5], [2.5, 1.1], [1.6, 1.4], [0, 1.4]]),
            dict(box=[3.6, 0.8, 1], at=[0, 0, 0.6], cut=True),
            dict(box=[0.8, 3.6, 1], at=[0, 0, 0.6], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#19191b",
    finish="black, satin",
    refs=[("B08", "four of them"), ("G16", "circles in the ears"), ("REAR", "maker render")],
    build=["Pan head with a cross recess, about 2 mm behind the wall."],
)
STRAP = [
    [-9.0, 0],
    [-9.0, 0.8],
    [4.4, 0.8],
    [5.2, 1.0],
    [5.7, 1.6],
    [5.75, 2.3],
    [5.3, 2.75],
    [4.6, 2.9],
    [1.0, 2.9],
    [0.6, 3.0],
    [0.35, 3.3],
    [0.35, 3.7],
    [5.0, 3.7],
    [5.9, 3.45],
    [6.4, 2.8],
    [6.55, 1.9],
    [6.35, 0.9],
    [5.8, 0.3],
    [4.9, 0],
]
P.part(
    "clamp_bracket",
    "Cable hook beside the DC socket",
    "other",
    dict(
        w=r16(9.09, "x 494.78 to 503.88"),
        hgt=r16(15.21, "z 6.66 to 21.87"),
        protrude=photo(3.7, "B09", "hook compared with its width", 0.8),
    ),
    dims=dict(
        sheet=photo(0.8, "B09", "edge of the strap", 0.3),
        hook_h=r16(6.13, "front lip, z 6.66 to 12.79"),
        top_r=r16(4.53, "round upper end"),
        hook_inside=est(2.1, "takes the lead of the adapter", 0.7),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="G16+B09",
        tol=0.6,
        what="bent strap seen from the side, its round upper end cut from the plan; own zero in the middle of its height",
        solids=[
            dict(
                pts=[[round(y + 1.05, 2), h] for y, h in STRAP],
                d=9.09,
                turn=90,
                within=dict(
                    xy=[[4.545, 7.7], [-4.545, 7.7]]
                    + [
                        [round(-4.545 * math.cos(math.radians(a)), 2), round(-3.06 - 4.545 * math.sin(math.radians(a)), 2)]
                        for a in range(0, 181, 10)
                    ],
                    h=6,
                    at=[0, 0, -1],
                ),
            )
        ],
    ),
    look=dict(type="bracket"),
    material="steel strap (est)",
    colour="#121213",
    finish="black, glossy",
    refs=[("B09", "hook and screw close up"), ("G16", "outline"), ("REAR", "maker render")],
    detail=["Strap screwed to the wall, bent at its lower end to an open hook: it holds the lead of the power adapter."],
    build=["Bend a strap 9 mm wide and 0.8 mm thick to a hook.", "Round upper end with the knurled screw."],
)


def thumbscrew(id, name, dia, how, head, total, n, refs, washer=False, **kw):
    r, t, L0 = float(dia) / 2, float(total), float(total) - float(head)
    solids = (
        [dict(cyl=[3.0, L0 + 1], at=[0, 0, -1])]
        + (
            [
                dict(
                    xy=[
                        [
                            round((4.55 if i % 2 else 3.7) * math.cos(math.pi * i / 18), 2),
                            round((4.55 if i % 2 else 3.7) * math.sin(math.pi * i / 18), 2),
                        ]
                        for i in range(36)
                    ],
                    h=0.6,
                    at=[0, 0, L0 - 0.7],
                )
            ]
            if washer
            else []
        )
        + [dict(rz=[[r - 0.35, L0], [r, L0 + 0.3], [r, t - 0.3], [r - 0.3, t]])]
        + [
            dict(
                pts=[[r - 0.28, L0 - 0.1], [r + 1, L0 - 0.1], [r + 1, t + 0.1], [r - 0.28, t + 0.1]],
                d=0.38,
                turn=round(360 / n * i, 2),
                cut=True,
            )
            for i in range(n)
        ]
        + [dict(rz=[[1.15, t - 0.25], [1.5, t - 0.25], [1.5, t + 1], [1.15, t + 1], [1.15, t - 0.25]], cut=True)]
    )
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, protrude=total),
        dims=dict(
            head_len=head,
            thread_dia=est(3.0, "usual M3 screw", 0.5),
            knurl_count=photo(n, "B09", "teeth on the visible half, doubled", 4),
            **({"washer_dia": photo(9.1, "B09", "toothed washer behind the head", 0.6)} if washer else {}),
        ),
        profile=dict(kind="solids", c="photo", src="B09+" + how, tol=0.6, solids=solids),
        look=dict(type="screw", style="thumb knurled"),
        material="steel or brass, nickel-plated",
        colour="#cdced0",
        finish="bright nickel, straight knurl",
        refs=refs,
        build=["Round head with a straight knurl and a flat end.", "A fine ring in the middle of the end face."]
        + (["Toothed washer behind the head."] if washer else []),
        **kw,
    )


thumbscrew(
    "clamp_screw",
    "Knurled screw of the cable hook",
    S(R, 499.33, 17.38, 6.98).w,
    "ORTHO",
    photo(6.0, "ORTHO", "length of the head", 0.5),
    out(10.5, "ORTHO", "ends 10.5 mm behind the rear edge of the case"),
    32,
    [("B09", "close up"), ("G16", "circle"), ("ORTHO", "from above"), ("REAR", "maker render")],
)
thumbscrew(
    "ground_screw",
    "Ground screw (GND) with toothed washer",
    photo(8.1, "B09+ORTHO", "compared with the LINE/PHONO lever", 0.4),
    "ORTHO",
    photo(4.2, "ORTHO", "length of the head", 0.5),
    out(12.4, "ORTHO", "ends 12.4 mm behind the rear edge of the case"),
    32,
    [("B09", "close up"), ("ORTHO", "from above"), ("REAR", "maker render"), ("SREAR", "Serato picture")],
    washer=True,
)
P.parts["ground_screw"]["standard"] = "gnd-terminal"

# ---- 10. underside ---------------------------------------------------------------------------------------------------------
P.part(
    "base_screw",
    "Screw of the underside in its pressed dimple",
    "screw",
    dict(
        dia=photo(5.6, "UNDER", "head compared with the 25.9 mm foot", 0.8),
        h=est(1.6, "level with the sheet: as deep as the dimple", 0.6),
    ),
    dims=dict(
        dimple_dia=photo(9.5, "UNDER", "round pressed dimple", 1.0),
        dimple_depth=est(1.6, "so that the head does not stand out", 0.6),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="UNDER",
        tol=0.8,
        solids=[
            dict(rz=[[2.8, 0], [2.8, 0.7], [2.2, 1.4], [0, 1.6]]),
            dict(box=[3.0, 0.7, 1], at=[0, 0, 0.9], cut=True),
            dict(box=[0.7, 3.0, 1], at=[0, 0, 0.9], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1d",
    finish="black, satin",
    refs=[("UNDER", "twelve of them on the underside"), ("G15", "none stands out below: the underside is a plain line")],
    build=["Pan head with a cross recess in a round dimple of the sheet."],
    unknown=["kind of recess, only a dark point is visible", "the places that the hand hides on the only picture"],
)
P.part(
    "rating_label",
    "Rating label under the raised middle",
    "other",
    dict(w=photo(81.0, "UNDER", "x 242 to 323", 3), d=photo(68.0, "UNDER", "y 45 to 113", 3), h=est(0.1, "printed film", 0.05)),
    look=dict(type="label"),
    material="printed film",
    colour="#b9bcbe",
    finish="satin silver grey, black print",
    refs=[("UNDER", "large label"), ("INSIDE", "the case sheet it is stuck on")],
    build=["Flat label; leave its text and marks out, only fine grey lines of text."],
    unknown=["its text is not readable on the picture"],
)
P.part(
    "serial_label",
    "Serial number label under the raised middle",
    "other",
    dict(
        w=photo(71.5, "UNDER", "x 249.5 to 321", 3), d=photo(15.5, "UNDER", "y 119 to 134.5", 2), h=est(0.1, "printed film", 0.05)
    ),
    look=dict(type="label"),
    material="printed film",
    colour="#f0f0ee",
    finish="white, black bar code",
    refs=[("UNDER", "white label with a bar code"), ("INSIDE", "the case sheet it is stuck on")],
    build=["White label with a made-up bar code."],
    unknown=["its text is not readable on the picture"],
)


# ---- 11. where every piece goes --------------------------------------------------------------------------------------------
MID_X, MID_Y = float(W) / 2, float(D) / 2
P.place("case_frame", "case", MID_X, MID_Y, 0)
P.place("inner_body", "inner", MID_X, MID_Y, 0, parent="case")
P.place("edge_rail", "rail_rear", MID_X, 1.99, H - 4.02, parent="case", rot=180)
P.place("edge_rail", "rail_front", MID_X, D - 1.99, H - 4.02, parent="case")
P.place("top_cover", "cover", MID_X, MID_Y, H - 1.5, parent="case")
P.place("crossfader_plate", "crossfader_plate", 284.0, t6(298.53, "middle of F18831"), H - 1.5, parent="cover")
P.place("slot_brush", "crossfader_brush", 284.0, 298.53, H - 2.8, parent="crossfader_plate")
SHEET = 1.5  # the panels are built from their back: their printed face lies at D - SET and at SET
P.place("front_panel", "front", MID_X, D - SET - SHEET, ZC, face="front", parent="case")
P.place("rear_panel", "rear", MID_X, SET + SHEET, ZC, face="rear", parent="case")
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{i + 1}",
        photo(x, "UNDER+G15", "x also on the front drawing", 0.3 if i in (0, 1, 4, 5) else 1.0),
        photo(y, "UNDER", "middle of the foot", 1.5),
        0,
        parent="case",
    )
for i, (x, y, z) in enumerate(DIMPLES):
    P.place(
        "base_screw",
        f"base_screw_{i + 1}",
        photo(x, "UNDER", "middle of the dimple", 2),
        photo(y, "UNDER", "middle of the dimple", 2),
        z + 1.6,
        face="bottom",
        parent="case",
    )
P.place(
    "rating_label",
    "rating_label",
    photo(282.5, "UNDER", "middle", 2),
    photo(79.0, "UNDER", "middle", 2),
    16.95,
    face="bottom",
    parent="case",
)
P.place(
    "serial_label",
    "serial_label",
    photo(285.2, "UNDER", "middle", 2),
    photo(126.8, "UNDER", "middle", 2),
    16.95,
    face="bottom",
    parent="case",
)
P.place(
    "roll_bar",
    "roll_bar_left",
    f15(24.39, "middle between both legs"),
    D - SET,
    f15(23.38, "middle between both legs"),
    face="front",
    rot=45,
    parent="front",
)
P.place(
    "roll_bar",
    "roll_bar_right",
    f15(543.61, "middle between both legs"),
    D - SET,
    f15(23.38, "middle between both legs"),
    face="front",
    rot=-45,
    parent="front",
)
COVER = [
    (7.8, 9.2),
    (131.2, 9.2),
    (245.0, 9.2),
    (54.0, 99.8),
    (175.5, 99.8),
    (246.0, 86.6),
    (8.2, 129.6),
    (200.6, 160.5),
    (246.0, 186.56),
    (54.0, 221.4),
    (175.4, 221.4),
    (8.1, 235.65),
    (7.8, 310.6),
    (219.05, 298.45),
]
for i, (x, y) in enumerate(COVER):
    for s, X in (("l", x), ("r", 568 - x)):
        P.place(
            "cover_screw",
            f"cover_screw_{i + 1}{s}",
            photo(X, "ORTHO", "middle of the ring", 0.3),
            photo(y, "ORTHO", "middle of the ring", 0.3),
            H,
            face="top",
            parent="cover",
        )
for i, x in enumerate((237.55, 251.5, 316.5, 330.45)):
    P.place(
        "cover_screw",
        f"plate_screw_{i + 1}",
        t6(x, "middle of the ring"),
        t6(298.5, "middle of the ring"),
        H,
        face="top",
        parent="crossfader_plate",
    )
for i, x in enumerate((59.8, 84.0, 107.5, 131.1, 156.3, 179.2, 205.1, 422.4, 475.9)):
    P.place(
        "panel_screw",
        f"panel_screw_{i + 1}",
        photo(x, "B10+B12", "middle of the screw", 1.0),
        D - SET,
        photo(20.0, "B10+B12", "middle of the screw", 1.0),
        face="front",
        parent="front",
    )
for i, y in enumerate(ENDY):
    for s, X in (("left", 0.35), ("right", 567.65)):
        P.place(
            "end_screw",
            f"end_screw_{s}_{i + 1}",
            X,
            y,
            photo(40.2, "YEND+UNDER", "middle of the screw", 0.8),
            face=s,
            parent="case",
        )

HAND = dict(manual_ref="user guide p.8")
FADERS = {3: (227.05, 260.3), 1: (265.0, 238.4), 2: (303.0, 248.2), 4: (340.95, 262.1)}
for s, n, up in (("deck_left", 1, 3), ("deck_right", 2, 4)):
    left = s == "deck_left"
    X = (lambda x: x) if left else (lambda x: round(568 - x, 2))
    FXX = lambda x: round(x + (0 if left else 361.72), 2)
    PX = lambda x: round(x + (0 if left else 338.72), 2)
    g = lambda x, y, how="middle of its circle", tol=0.2: (t6(x, how, tol), t6(y, how, tol))
    a = lambda x, y: g(X(x), y)
    # effects
    for i, x in enumerate((53.67, 86.65, 119.62)):
        P.put(
            "knob_eq",
            f"{s}.fx_knob_{i + 1}",
            g(FXX(x), 20.46),
            s,
            f"Effect {i + 1} level",
            scale=dict(ticks=2, from_deg=-151.2, to_deg=151.9),
            manual_ref="p.14: 1",
        )
        P.put(
            "key_rect",
            f"{s}.fx_key_{i + 1}",
            g(FXX(x), 42.4),
            s,
            f"Effect {i + 1} on / off",
            cap_text=f"FX {i + 1}",
            sublabel="FX SELECT",
            manual_ref="p.14: 2",
        )
    P.put("knob_beat", f"{s}.fx_beat", g(FXX(152.62), 20.46), s, "Effect beat length, press", manual_ref="p.14: 3")
    P.put("key_rect", f"{s}.fx_tap", g(FXX(152.52), 42.4), s, "Tap", cap_text="TAP", sublabel="MODE", manual_ref="p.14: 4")
    # keys at the outer edge
    P.put(
        "key_round",
        f"{s}.usb",
        a(19.71, 20.48),
        s,
        f"USB port select, deck {n}/{up}",
        light="#e8ecf2",
        cap_text="USB",
        label="BROWSE FOCUS",
        sublabel="PC 1  PC 2",
        manual_ref="p.13: 6",
    )
    P.put(
        "key_round",
        f"{s}.touch" if left else f"{s}.filter_roll",
        a(19.71, 63.41),
        s,
        "Touch FX" if left else "Filter roll",
        cap_icon="hand",
        label="TOUCH FX" if left else "FILTER ROLL",
        sublabel="TOUCH ALL" if left else "FILTER FX",
        manual_ref="p.14: 5" if left else "p.14: 6",
    )
    P.put("key_round", f"{s}.slip", a(19.7, 92.6), s, "Slip mode", cap_text="SLIP", sublabel="QUANTIZE", **HAND)
    P.put("key_rect", f"{s}.bleep", a(19.7, 121.3), s, "Bleep (censor)", cap_text="BLEEP", sublabel="KEYLOCK", **HAND)
    P.put("key_round", f"{s}.scratch", a(53.67, 238.65), s, "Scratch mode", cap_text="SCRATCH", **HAND)
    # pitch
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        (t6(X(19.69), "middle of its slot"), photo(205.9, "ORTHO", "where the maker render shows it", 0.3)),
        s,
        "Pitch fader",
        slot=dict(
            x=t6(X(19.69), "middle of the slot"),
            y0=t6(152.7, "end of the slot"),
            y1=t6(262.5, "end of the slot"),
            w=t6(2.79, "width of the slot"),
        ),
        scale=dict(x0=min(X(8.5), X(31.5)), x1=max(X(8.5), X(31.5)), y0=157.73, y1=257.41, ticks=19, major_every=9, line_mm=0.27),
        manual_ref="p.13: 9",
    )
    P.put("led_arrow", f"{s}.pitch_up", a(35.69, 196.98), s, "Pitch takeover arrow, up", manual_ref="p.13: 11")
    P.put("led_zero", f"{s}.pitch_zero", a(35.69, 207.67), s, "Light of 0 % pitch", label="0%")
    P.put("led_arrow", f"{s}.pitch_down", a(35.69, 218.35), s, "Pitch takeover arrow, down", rot_deg=180, manual_ref="p.13: 11")
    P.put(
        "key_param",
        f"{s}.param_left",
        a(19.68 if left else 37.38, 282.55),
        s,
        "Parameter down",
        cap_icon="arrow_left",
        label="PARAMETER ADJUST",
        manual_ref="p.9: 3",
    )
    P.put(
        "key_param",
        f"{s}.param_right",
        a(37.38 if left else 19.68, 282.55),
        s,
        "Parameter up",
        cap_icon="arrow_right",
        manual_ref="p.9: 3",
    )
    P.put(
        "key_bend",
        f"{s}.bend_minus",
        a(19.7 if left else 37.38, 302.5),
        s,
        "Pitch bend slower",
        cap_text="−",
        label="PITCH BEND",
        manual_ref="p.13: 10",
    )
    P.put(
        "key_bend",
        f"{s}.bend_plus",
        a(37.38 if left else 19.7, 302.5),
        s,
        "Pitch bend faster",
        cap_text="+",
        manual_ref="p.13: 10",
    )
    # strip, deck, shift, jog
    P.put(
        "strip",
        f"{s}.strip",
        a(114.62, 63.38),
        s,
        "Strip search",
        label="STRIP SEARCH",
        scale=dict(ticks=17, major_every=8),
        **HAND,
    )
    P.place(
        "dish_deck",
        f"{s}.deck_dish",
        t6(X(186.57), "middle of its circles"),
        t6(63.39, "middle of its circles"),
        H - 0.05,
        parent="cover",
    )
    P.put(
        "key_deck", f"{s}.deck", a(186.57, 63.39), s, f"Deck {n} / {up}", cap_text=str(up), sublabel="DECK", manual_ref="p.13: 5"
    )
    P.place(
        "dish_shift",
        f"{s}.shift_dish",
        t6(X(186.56), "middle of its circles"),
        t6(238.61, "middle of its circles"),
        H - 0.05,
        parent="cover",
    )
    P.put("key_shift", f"{s}.shift", a(186.56, 238.61), s, "Shift", cap_text="SHIFT", **HAND)
    jx, jy = t6(X(114.62), "middle of all its circles", 0.1), t6(160.74, "middle of all its circles", 0.1)
    P.place("jog_ring", f"{s}.jog_ring", jx, jy, H, parent="cover")
    P.put("jog_rim", f"{s}.jog", (jx, jy), s, "Jog wheel", label="SEARCH", **HAND)
    P.place("jog_plate", f"{s}.jog_plate", jx, jy, H + JOGH - 0.1, parent=f"{s}.jog")
    P.place(
        "jog_display",
        f"{s}.jog_display",
        jx,
        jy,
        H + JOGH - 6.0,
        parent=f"{s}.jog",
        note="the display stands still, only the rim and the sheet turn",
    )
    # pads and transport
    for i, x in enumerate((65.16, 89.96, 114.75, 139.55, 164.35)):
        P.put(
            "key_mode",
            f"{s}.mode_{i + 1}",
            g(PX(x), 261.12),
            s,
            ("Cues", "Auto", "Loop", "Sampler", "Slicer")[i] + " pad mode",
            cap_text=("CUES", "AUTO", "LOOP", "SAMPLER", "SLICER")[i],
            sublabel=("CUE LOOPS", "ROLL", None, "VELOCITY", "SLICER LOOP")[i],
            manual_ref="p.9: 2",
        )
    for i in range(8):
        P.put(
            "pad",
            f"{s}.pad_{i + 1}",
            g(PX((68.15, 99.15, 130.1, 161.1)[i % 4]), 278.55 if i < 4 else 300.5),
            s,
            f"Pad {i + 1}",
            light=(
                ("#fa6044", "#41c2f6", "#fa52f7", "#ff3b30", "#38efe1", "#f13014", "#41c2f6", "#ed3bcd")
                if left
                else ("#ff3b30", "#a94cf7", "#41c2f6", "#ff3b30", "#ed3bcd", "#41c2f6", "#ff3b30", "#38efe1")
            )[i],
            manual_ref="p.9: 1",
        )
    P.put("key_sync", f"{s}.sync", a(195.07, 261.1), s, "Sync", cap_text="SYNC", **HAND)
    P.put("key_cue", f"{s}.cue", a(195.07, 278.55), s, "Cue", cap_text="CUE", **HAND)
    P.put("key_play", f"{s}.play", a(195.07, 300.5), s, "Play / pause", cap_icon="play_pause", **HAND)

MX = {3: 227.04, 1: 265.02, 2: 302.99, 4: 340.95}
at6 = lambda x, y: (t6(x, "middle of its outline"), t6(y, "middle of its outline"))
for i, (n, x) in enumerate(MX.items()):
    x0 = 37.97 * i
    m = lambda k: dict(manual_ref=f"p.7: {k}")
    for w, y in (("GAIN", 74.37), ("HIGH", 98.34), ("MID", 122.29), ("LOW", 146.26)):
        P.put(
            "knob_eq",
            f"mixer.{w.lower()}_{n}",
            at6(x, y),
            "mixer",
            f"{w.title()}, channel {n}",
            label=w,
            scale=dict(ticks=3, from_deg=-150, to_deg=150.5),
            **m(5 if w == "GAIN" else 6),
        )
    P.put(
        "knob_filter",
        f"mixer.filter_{n}",
        at6(x, 173.24),
        "mixer",
        f"Filter, channel {n}",
        label="FILTER",
        scale=dict(arc=True, arc_r_mm=13.2, ticks=54),
        **m(7),
    )
    for k, dx in (("a", 220.06), ("b", 234.05)):
        P.put(
            "key_ab",
            f"mixer.fx_{k}_{n}",
            at6(round(dx + x0, 2), 56.4),
            "mixer",
            f"Effect {k.upper()} on channel {n}",
            cap_text=k.upper(),
            manual_ref="p.14: 7",
        )
    P.put("key_rect", f"mixer.load_{n}", at6(x, 38.43), "mixer", f"Load to deck {n}", cap_text="LOAD", manual_ref="p.13: 2")
    P.put(
        "key_cue_hp",
        f"mixer.cue_{n}",
        at6(round(217.55 + x0, 2), 196.68),
        "mixer",
        f"Headphone cue, channel {n}",
        cap_icon="headphones",
        label="CUE",
        **m(11),
    )
    P.put(
        "toggle_assign",
        f"mixer.assign_{n}",
        at6(round(236.53 + x0, 2), 196.68),
        "mixer",
        f"Crossfader assign, channel {n}",
        label="OFF",
        scale=dict(words=["A", "OFF", "B"]),
        positions=3,
        position=1,
        **m(16),
    )
    fx, fy = FADERS[n]
    P.put(
        "fader_cap",
        f"mixer.fader_{n}",
        (t6(fx, "middle of its slot"), photo(fy, "ORTHO", "where the maker render shows it", 0.3)),
        "mixer",
        f"Channel fader {n}",
        slot=dict(
            x=t6(fx, "middle of the slot"),
            y0=t6(219.6, "end of the slot"),
            y1=t6(270.6, "end of the slot"),
            w=t6(3.0, "width of the slot"),
        ),
        scale=dict(
            x0=round(215.32 + x0, 2), x1=round(239.3 + x0, 2), y0=222.62, y1=267.45, ticks=10, line_mm=0.36, major_line_mm=0.71
        ),
        **m(10),
    )
for n, x in ((3, 214.05), (1, 252.0), (2, 316.0), (4, 353.95)):
    P.put(
        "meter_channel",
        f"mixer.meter_{n}",
        at6(x, 110.32),
        "mixer",
        f"Level, channel {n}",
        leds=dict(
            count=5,
            pitch=6.99,
            y0=96.34,
            columns=[x],
            w=1.83,
            d=4.8,
            colors=["#f4f6ff", "#ff2a24", "#ff2a24", "#ff2a24", "#ff2a24"],
            shape="rect",
        ),
        manual_ref="p.7: 9",
    )
P.put(
    "meter_master",
    "mixer.meter_master",
    at6(284.0, 110.31),
    "mixer",
    "Master level",
    label="MASTER",
    leds=dict(
        count=5,
        pitch=6.99,
        y0=96.34,
        columns=[281.5, 286.5],
        w=1.83,
        d=4.8,
        colors=["#f4f6ff", "#ff2a24", "#ff2a24", "#ff2a24", "#ff2a24"],
        shape="rect",
    ),
    manual_ref="p.7: 3",
)
for n, x in ((3, 212.56), (4, 355.2)):
    P.put(
        "toggle_source",
        f"mixer.source_{n}",
        (t6(x, "middle of its opening"), t6(74.37, "middle of its opening")),
        "mixer",
        f"Line / PC, channel {n}",
        label="LINE",
        sublabel="PC",
        positions=2,
        position=0,
        manual_ref="p.7: 4",
    )
for k, x, r in (("booth", 186.57, 1), ("master", 381.43, 2)):
    P.place(
        "ring_level",
        f"mixer.{k}_ring",
        t6(x, "middle of its circles"),
        t6(20.46, "middle of its circles"),
        H - 0.05,
        parent="cover",
    )
    P.put(
        "knob_level",
        f"mixer.{k}_level",
        at6(x, 20.46),
        "mixer",
        f"{k.title()} level",
        label=k.upper(),
        scale=dict(ticks=2, from_deg=-149.7, to_deg=151.9),
        manual_ref=f"p.7: {r}",
    )
P.place(
    "ring_browse",
    "mixer.browse_ring",
    t6(283.98, "middle of its circles"),
    t6(20.46, "middle of its circles"),
    H - 0.05,
    parent="cover",
)
P.put("knob_browse", "mixer.browse", at6(283.98, 20.46), "mixer", "Browse, press to load", label="BROWSE", manual_ref="p.13: 1")
for k, x, w, sub, q in (
    ("view", 219.56, "VIEW", "SORT BY BPM", 4),
    ("back", 257.53, "BACK", "SORT BY SONG", 3),
    ("area", 310.47, "AREA", "SORT BY KEY", 4),
    ("prep", 348.44, "L.PREP", "SORT BY ARTIST", 4),
):
    P.put("key_rect", f"mixer.{k}", at6(x, 20.46), "mixer", w.title(), cap_text=w, sublabel=sub, manual_ref=f"p.13: {q}")
P.put(
    "fader_cap",
    "mixer.crossfader",
    (photo(271.55, "ORTHO", "where the maker render shows it", 0.3), t6(298.53, "middle of its slot")),
    "mixer",
    "Crossfader",
    cap=dict(
        w=f15(8.98, "foot of the narrow side"),
        d=f15(20.0, "foot of the wide side"),
        h=f15(18.05, "top at z 63.97"),
        color="#0f0f10",
        finish="satin",
        line=True,
        line_color="#f4f4f4",
    ),
    type="crossfader",
    orientation="horizontal",
    z_base=round(float(H) + 0.91, 2),
    slot=dict(
        y=t6(298.53, "middle of the slot"),
        x0=t6(256.03, "end of the slot"),
        x1=t6(311.97, "end of the slot"),
        w=t6(3.42, "width of the slot"),
    ),
    scale=dict(x0=261.72, x1=306.8, y0=289.2, y1=307.9, ticks=3),
    manual_ref="p.7: 15",
)
# front: x, height
ff = lambda x, z=19.97: (f15(x, "middle of its circles"), f15(z, "middle of its circles"))
FR = D - SET
for k, n, lo, hi, lv in (("mic1", 1, 46.2, 70.13, 94.12), ("mic2", 2, 118.15, 142.13, 166.07)):
    P.put(
        "knob_mic",
        f"front.{k}_low",
        ff(lo),
        "front",
        f"Microphone {n} low",
        face="front",
        face_y=FR,
        label="LOW",
        group_label=f"MIC {n}",
        manual_ref=f"p.15: {n}",
    )
    P.put(
        "knob_mic",
        f"front.{k}_high",
        ff(hi),
        "front",
        f"Microphone {n} high",
        face="front",
        face_y=FR,
        label="HIGH",
        manual_ref=f"p.15: {n}",
    )
    P.put(
        "knob_front",
        f"front.{k}_level",
        ff(lv),
        "front",
        f"Microphone {n} level",
        face="front",
        face_y=FR,
        label="LEVEL",
        manual_ref=f"p.15: {n}",
    )
P.put(
    "knob_mic",
    "front.contour",
    ff(192.04),
    "front",
    "Crossfader curve",
    face="front",
    face_y=FR,
    label="CONTOUR",
    group_label="CF",
    manual_ref="p.15: 3",
)
P.put(
    "knob_front",
    "front.cue_mix",
    ff(409.88),
    "front",
    "Headphones mix",
    face="front",
    face_y=FR,
    label="MIX",
    group_label="CUE",
    manual_ref="p.15: 4",
)
P.put(
    "knob_front",
    "front.cue_gain",
    ff(463.4),
    "front",
    "Headphones gain",
    face="front",
    face_y=FR,
    label="GAIN",
    manual_ref="p.15: 6",
)
P.put(
    "switch_split",
    "front.split",
    ff(436.88, 18.96),
    "front",
    "Split cue",
    face="front",
    face_y=FR,
    label="SPLIT",
    scale=dict(words=["OFF", "ON"]),
    positions=2,
    position=0,
    manual_ref="p.15: 5",
)
P.put("jack_35", "front.phones_35", ff(491.84), "front", "Headphones 3.5 mm", face="front", face_y=FR, manual_ref="p.15: 7")
P.put("jack_635", "front.phones_635", ff(509.8), "front", "Headphones 6.35 mm", face="front", face_y=FR, manual_ref="p.15: 7")
# rear: x from the left end of the top view, height
rr = lambda x, z: (r16(x, "middle of its circles"), r16(z, "middle of its circles"))
RE = dict(face="rear", face_y=SET)
P.place(
    "power_bezel",
    "rear.power_ring",
    r16(532.31, "middle of its circles"),
    SET,
    r16(18.87, "middle of its circles"),
    face="rear",
    parent="rear",
)
P.put("power_key", "rear.power", rr(532.31, 18.87), "rear", "Power", label="POWER", manual_ref="p.16: 2", **RE)
P.put("dc_jack", "rear.dc", rr(512.32, 17.89), "rear", "Power adapter 12 V", label="12V ⎓ 2A", manual_ref="p.16: 1", **RE)
P.place("clamp_bracket", "rear.clamp", r16(499.33, "middle"), SET, r16(14.27, "middle of its height"), face="rear", parent="rear")
P.place("clamp_screw", "rear.clamp_screw", r16(499.33, "middle"), SET, r16(17.38, "middle"), face="rear", parent="rear.clamp")
for n, x in ((2, 484.35), (1, 464.35)):
    P.put("usb_b", f"rear.usb_{n}", rr(x, 17.84), "rear", f"USB {n}", label=f"USB {n}", manual_ref="p.16: 3", **RE)
for n, x in ((4, 448.89), (3, 371.93)):
    P.put(
        "switch_phono",
        f"rear.phono_{n}",
        rr(x, 18.77),
        "rear",
        f"Line / phono, input {n}",
        label="LINE",
        sublabel="PHONO",
        positions=2,
        position=0,
        manual_ref="p.16: 5",
        **RE,
    )
for k, g_, xr, xl, z, q in (
    ("input_4", "INPUT 4", 434.37, 419.35, 20.38, 4),
    ("input_3", "INPUT 3", 400.4, 385.4, 20.38, 4),
    ("booth", "BOOTH", 162.06, 147.1, 19.36, 9),
    ("master", "MASTER", 128.1, 113.1, 19.36, 10),
):
    P.put(
        "rca_red",
        f"rear.{k}_r",
        rr(xr, z),
        "rear",
        f"{g_.title()}, right",
        label="R",
        group_label=g_,
        manual_ref=f"p.16: {q}",
        **RE,
    )
    P.put(
        "rca_white",
        f"rear.{k}_l",
        rr(xl, z),
        "rear",
        f"{g_.title()}, left",
        label="L",
        group_label=g_,
        manual_ref=f"p.16: {q}",
        **RE,
    )
P.put(
    "ground_screw",
    "rear.ground",
    rr(372.18, 33.7),
    "rear",
    "Ground screw for a turntable",
    type="terminal",
    style="ground",
    manual_ref="p.16: 6",
    **RE,
)
for n, x in ((2, 195.06), (1, 177.08)):
    P.put("jack_635", f"rear.mic_{n}", rr(x, 17.91), "rear", f"Microphone {n}", label=f"MIC {n}", manual_ref="p.16: 7", **RE)
for k, x in (("r", 86.15), ("l", 48.17)):
    P.put(
        "xlr_male",
        f"rear.balanced_{k}",
        rr(x, 16.89),
        "rear",
        "Balanced output, " + ("right" if k == "r" else "left"),
        label=k.upper(),
        group_label="BALANCED OUTPUT",
        manual_ref="p.16: 8",
        **RE,
    )
    for i, q in enumerate((13.43, -13.43)):
        P.place(
            "xlr_screw",
            f"rear.xlr_{k}_screw_{i + 1}",
            r16(round(x + q, 2), "middle of its circle"),
            float(SET) + 3.4,
            r16(16.89, "middle of its circle"),
            face="rear",
            parent=f"rear.balanced_{k}",
        )


# ---- 12. printing ----------------------------------------------------------------------------------------------------------
INKW, INKR, KEYT = "#f2f2f2", "#ff343a", "#b9bbbe"


def say(t, x0, y0, x1, y1, src="G6", face="top", color=INKW, **k):
    P.print(
        "printed_text",
        [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)],
        src,
        face=face,
        text=t,
        size_mm=round(y1 - y0, 2),
        text_size=round((y1 - y0) / 0.716, 2),
        color=color,
        **k,
    )


W_TOP = [
    ("BROWSE", 15.16, 8.06, 24.11, 10.02),
    ("BROWSE", 543.75, 8.06, 552.7, 10.02),
    ("FOCUS", 16.21, 10.53, 23.05, 12.49),
    ("FOCUS", 544.81, 10.53, 551.64, 12.49),
    ("PC 1", 13.31, 29.77, 18.25, 32.23),
    ("PC 1", 541.91, 29.77, 546.84, 32.23),
    ("MIN", 369.49, 32.25, 374.23, 34.49),
    ("MAX", 389.41, 32.25, 395.03, 34.49),
    ("BOOTH", 180.54, 34.78, 192.28, 38.22),
    ("BROWSE", 279.26, 37.49, 289.0, 39.68),
    ("MASTER", 374.4, 35.87, 389.25, 39.29),
    ("TOUCH FX", 13.33, 53.19, 26.09, 55.64),
    ("FILTER ROLL", 540.73, 53.19, 556.36, 55.64),
    ("LINE", 209.93, 65.9, 215.46, 68.25),
    ("LINE", 352.81, 65.9, 358.34, 68.25),
    ("TOUCH ALL", 12.53, 71.1, 26.86, 73.56),
    ("FILTER FX", 542.03, 71.15, 554.39, 73.5),
    ("STRIP SEARCH", 103.77, 74.83, 125.68, 77.68),
    ("STRIP SEARCH", 442.75, 74.83, 464.67, 77.68),
    ("PC", 211.06, 80.42, 214.29, 82.87),
    ("PC", 353.94, 80.42, 357.17, 82.87),
    ("MASTER", 279.0, 86.92, 289.6, 89.36),
    ("−%", 17.44, 145.19, 21.63, 147.02),
    ("−%", 546.08, 145.19, 550.26, 147.02),
    ("FILTER", 223.13, 188.31, 231.16, 190.6),
    ("FILTER", 261.1, 188.31, 269.13, 190.6),
    ("FILTER", 298.89, 188.31, 306.93, 190.6),
    ("FILTER", 336.86, 188.31, 344.9, 190.6),
    ("CUE", 214.65, 202.59, 220.17, 205.2),
    ("A", 231.02, 202.85, 232.71, 205.14),
    ("OFF", 234.67, 202.81, 239.02, 205.17),
    ("B", 241.05, 202.84, 242.46, 205.13),
    ("CUE", 252.72, 202.59, 258.24, 205.2),
    ("A", 268.73, 202.85, 270.42, 205.14),
    ("OFF", 272.38, 202.81, 276.73, 205.17),
    ("B", 278.76, 202.84, 280.17, 205.13),
    ("CUE", 290.79, 202.59, 296.31, 205.2),
    ("A", 306.81, 202.85, 308.49, 205.14),
    ("OFF", 310.46, 202.81, 314.81, 205.17),
    ("B", 316.84, 202.84, 318.25, 205.13),
    ("CUE", 328.86, 202.59, 334.38, 205.2),
    ("A", 344.52, 202.85, 346.2, 205.14),
    ("OFF", 348.17, 202.81, 352.52, 205.17),
    ("B", 354.55, 202.84, 355.96, 205.13),
    ("0%", 40.43, 206.05, 45.28, 208.66),
    ("0%", 522.74, 206.05, 527.59, 208.66),
    ("+%", 17.62, 267.84, 21.8, 269.67),
    ("CUE LOOPS", 58.21, 266.19, 72.12, 268.48),
    ("ROLL", 87.18, 266.19, 93.1, 268.48),
    ("VELOCITY", 133.43, 266.19, 145.53, 268.48),
    ("SLICER LOOP", 156.02, 266.19, 172.12, 268.48),
    ("CUE LOOPS", 397.02, 266.2, 410.93, 268.49),
    ("ROLL", 425.99, 266.2, 431.9, 268.49),
    ("VELOCITY", 472.23, 266.2, 484.33, 268.49),
    ("SLICER LOOP", 494.83, 266.2, 510.93, 268.49),
    ("+%", 546.25, 267.84, 550.43, 269.67),
    ("PARAMETER ADJUST", 16.49, 273.87, 40.55, 276.07),
    ("PARAMETER ADJUST", 527.34, 274.02, 551.4, 276.22),
    ("PITCH BEND", 21.63, 294.21, 35.3, 296.41),
    ("PITCH BEND", 532.53, 294.21, 546.19, 296.41),
    ("MIN", 220.18, 83.37, 223.1, 84.78),
    ("GAIN", 224.13, 83.36, 229.65, 85.56),
    ("MAX", 230.79, 83.37, 234.35, 84.78),
    ("MIN", 258.29, 83.37, 261.2, 84.78),
    ("GAIN", 262.24, 83.36, 267.75, 85.56),
    ("MAX", 268.89, 83.37, 272.46, 84.78),
    ("MIN", 296.22, 83.37, 299.14, 84.78),
    ("GAIN", 300.17, 83.36, 305.69, 85.56),
    ("MAX", 306.83, 83.37, 310.39, 84.78),
    ("MIN", 334.18, 83.37, 337.1, 84.78),
    ("GAIN", 338.13, 83.36, 343.64, 85.56),
    ("MAX", 344.79, 83.37, 348.35, 84.78),
    ("MIN", 220.18, 107.32, 223.1, 108.73),
    ("HIGH", 224.23, 107.31, 229.59, 109.51),
    ("MAX", 230.79, 107.32, 234.35, 108.73),
    ("MIN", 258.29, 107.32, 261.2, 108.73),
    ("HIGH", 262.33, 107.31, 267.7, 109.51),
    ("MAX", 268.89, 107.32, 272.46, 108.73),
    ("MIN", 296.22, 107.32, 299.14, 108.73),
    ("HIGH", 300.27, 107.31, 305.63, 109.51),
    ("MAX", 306.83, 107.32, 310.39, 108.73),
    ("MIN", 334.18, 107.32, 337.1, 108.73),
    ("HIGH", 338.22, 107.31, 343.59, 109.51),
    ("MAX", 344.79, 107.32, 348.35, 108.73),
    ("MIN", 220.18, 131.41, 223.1, 132.81),
    ("MID", 224.74, 131.44, 229.11, 133.55),
    ("MAX", 230.79, 131.41, 234.35, 132.81),
    ("MIN", 258.29, 131.41, 261.2, 132.81),
    ("MID", 262.85, 131.44, 267.22, 133.55),
    ("MAX", 268.89, 131.41, 272.46, 132.81),
    ("MIN", 296.22, 131.41, 299.14, 132.81),
    ("MID", 300.79, 131.44, 305.16, 133.55),
    ("MAX", 306.83, 131.41, 310.39, 132.81),
    ("MIN", 334.18, 131.41, 337.1, 132.81),
    ("MID", 338.74, 131.44, 343.11, 133.55),
    ("MAX", 344.79, 131.41, 348.35, 132.81),
    ("MIN", 220.18, 155.45, 223.1, 156.85),
    ("LOW", 224.42, 155.43, 229.51, 157.64),
    ("MAX", 230.79, 155.45, 234.35, 156.85),
    ("MIN", 258.29, 155.45, 261.2, 156.85),
    ("LOW", 262.53, 155.43, 267.61, 157.64),
    ("MAX", 268.89, 155.45, 272.46, 156.85),
    ("MIN", 296.22, 155.45, 299.14, 156.85),
    ("LOW", 300.47, 155.43, 305.55, 157.64),
    ("MAX", 306.83, 155.45, 310.39, 156.85),
    ("MIN", 334.18, 155.45, 337.1, 156.85),
    ("LOW", 338.42, 155.43, 343.5, 157.64),
    ("MAX", 344.79, 155.45, 348.35, 156.85),
]
R_TOP = [
    ("SORT BY BPM", 212.29, 26.52, 226.84, 28.48),
    ("SORT BY SONG", 249.74, 26.52, 265.32, 28.48),
    ("SORT BY KEY", 303.37, 26.52, 317.35, 28.48),
    ("SORT BY ARTIST", 339.95, 26.52, 357.32, 28.48),
    ("PC 2", 20.69, 29.77, 26.05, 32.23),
    ("PC 2", 549.29, 29.77, 554.65, 32.23),
    ("FX SELECT", 46.99, 48.2, 60.44, 50.65),
    ("FX SELECT", 80.14, 48.2, 93.58, 50.65),
    ("FX SELECT", 112.99, 48.2, 126.44, 50.65),
    ("MODE", 148.76, 48.2, 156.21, 50.65),
    ("FX SELECT", 408.75, 48.2, 422.19, 50.65),
    ("FX SELECT", 441.9, 48.2, 455.34, 50.65),
    ("FX SELECT", 474.75, 48.2, 488.19, 50.65),
    ("MODE", 510.52, 48.2, 517.96, 50.65),
    ("QUANTIZE", 13.54, 100.23, 25.99, 102.97),
    ("QUANTIZE", 542.07, 100.34, 554.52, 103.08),
    ("KEYLOCK", 13.91, 127.3, 25.69, 129.75),
    ("KEYLOCK", 542.32, 127.45, 554.1, 129.9),
]
K_RECT = [
    ("VIEW", 215.62, 19.23, 223.56, 22.05),
    ("BACK", 253.47, 18.99, 262.0, 21.93),
    ("AREA", 306.29, 18.94, 314.97, 21.76),
    ("L.PREP", 344.34, 19.58, 353.07, 21.93),
    ("LOAD", 223.71, 36.98, 230.75, 39.59),
    ("LOAD", 261.61, 36.98, 268.66, 39.59),
    ("LOAD", 299.73, 36.98, 306.77, 39.59),
    ("LOAD", 337.78, 36.98, 344.83, 39.59),
    ("FX 1", 50.9, 40.97, 56.51, 43.85),
    ("FX 2", 83.74, 40.99, 89.92, 43.86),
    ("FX 3", 116.68, 40.92, 122.79, 43.8),
    ("TAP", 148.73, 40.64, 156.24, 44.16),
    ("FX 1", 412.69, 41.08, 418.31, 43.96),
    ("FX 2", 445.53, 41.1, 451.71, 43.98),
    ("FX 3", 478.48, 41.04, 484.59, 43.92),
    ("TAP", 510.52, 40.76, 518.04, 44.28),
    ("BLEEP", 15.83, 120.12, 23.7, 122.47),
    ("BLEEP", 544.23, 120.28, 552.11, 122.62),
    ("+", 35.73, 300.72, 39.29, 304.29),
    ("+", 546.62, 300.72, 550.19, 304.29),
    ("−", 18.1, 302.07, 21.71, 303.15),
    ("−", 529.0, 302.07, 532.61, 303.15),
]
K_ROUND = [
    ("USB", 16.22, 18.98, 23.47, 22.41),
    ("USB", 544.82, 18.98, 552.07, 22.41),
    ("SLIP", 16.19, 91.07, 22.9, 94.0),
    ("SLIP", 545.14, 90.88, 551.86, 93.81),
    ("SCRATCH", 49.08, 237.6, 58.35, 239.53),
    ("SCRATCH", 509.72, 237.6, 518.99, 239.53),
]
K_SHIFT = [("SHIFT", 181.82, 236.86, 191.95, 240.28), ("SHIFT", 376.67, 236.77, 386.8, 240.19)]
K_MODE = [
    ("CUES", 61.15, 259.72, 69.24, 262.6),
    ("AUTO", 85.78, 259.61, 94.08, 262.45),
    ("LOOP", 110.92, 259.72, 118.63, 262.6),
    ("SAMPLER", 132.66, 259.84, 146.32, 262.48),
    ("SLICER", 158.74, 259.72, 169.54, 262.6),
    ("CUES", 399.96, 259.74, 408.05, 262.61),
    ("AUTO", 424.59, 259.62, 432.88, 262.47),
    ("LOOP", 449.73, 259.74, 457.43, 262.61),
    ("SAMPLER", 471.47, 259.85, 485.13, 262.5),
    ("SLICER", 497.55, 259.74, 508.35, 262.61),
]
K_SYNC = [("SYNC", 189.43, 258.77, 201.47, 262.96), ("SYNC", 367.43, 258.77, 379.46, 262.96)]
K_AB = [
    ("A", 218.61, 54.46, 221.4, 58.25),
    ("B", 233.0, 54.46, 235.33, 58.25),
    ("A", 256.59, 54.46, 259.38, 58.25),
    ("B", 270.97, 54.46, 273.31, 58.25),
    ("A", 294.6, 54.46, 297.38, 58.25),
    ("B", 308.98, 54.46, 311.31, 58.25),
    ("A", 332.55, 54.46, 335.34, 58.25),
    ("B", 346.93, 54.46, 349.26, 58.25),
]
K_PARAM = [("◄", 17.76, 280.64, 21.05, 284.43), ("◄", 528.61, 280.79, 531.89, 284.58)]
W_FRONT = [
    ("MIN", 40.35, 9.71, 43.27, 11.12),
    ("MAX", 48.49, 9.71, 52.06, 11.12),
    ("MIN", 63.17, 9.71, 66.09, 11.12),
    ("MAX", 73.78, 9.71, 77.34, 11.12),
    ("MIN", 87.0, 9.71, 89.92, 11.12),
    ("MAX", 97.61, 9.71, 101.17, 11.12),
    ("MIN", 111.16, 9.71, 114.08, 11.12),
    ("MAX", 121.78, 9.71, 125.34, 11.12),
    ("MIN", 135.0, 9.71, 137.91, 11.12),
    ("MAX", 145.61, 9.71, 149.17, 11.12),
    ("MIN", 159.08, 9.71, 162.0, 11.12),
    ("MAX", 168.28, 9.71, 171.84, 11.12),
    ("CUE", 402.91, 9.68, 405.87, 11.15),
    ("PROGRAM", 411.24, 9.68, 418.94, 11.15),
    ("MIN", 456.41, 9.71, 459.33, 11.12),
    ("MAX", 466.85, 9.71, 470.41, 11.12),
    ("OFF", 427.15, 18.35, 429.95, 19.82),
    ("ON", 443.78, 18.35, 445.85, 19.82),
    ("LOW", 43.71, 28.86, 48.8, 31.06),
    ("HIGH", 67.57, 28.86, 72.94, 31.06),
    ("LEVEL", 90.46, 28.91, 97.57, 31.02),
    ("LOW", 115.76, 28.86, 120.84, 31.06),
    ("HIGH", 139.39, 28.86, 144.76, 31.06),
    ("LEVEL", 162.61, 28.91, 169.71, 31.02),
    ("CONTOUR", 186.63, 28.86, 197.54, 31.06),
    ("MIX", 407.86, 28.91, 412.27, 31.02),
    ("SPLIT", 433.32, 28.86, 439.97, 31.06),
    ("GAIN", 460.72, 28.86, 466.23, 31.06),
    ("MIC 1", 66.92, 34.18, 73.34, 36.39),
    ("MIC 2", 138.93, 34.18, 145.67, 36.39),
    ("CF", 190.69, 32.03, 193.51, 34.23),
    ("CUE", 434.35, 34.18, 439.98, 36.39),
]
W_REAR = [
    ("L", 57.93, 7.46, 58.95, 9.48),
    ("R", 75.05, 7.46, 76.38, 9.48),
    ("PHONO", 367.19, 9.69, 376.95, 12.29),
    ("PHONO", 444.26, 9.69, 454.03, 12.29),
    ("L", 112.64, 11.19, 113.66, 13.21),
    ("R", 127.45, 11.22, 128.78, 13.24),
    ("L", 147.6, 11.19, 148.62, 13.21),
    ("R", 162.41, 11.22, 163.74, 13.24),
    ("L", 385.31, 10.94, 386.33, 12.96),
    ("R", 400.12, 10.97, 401.45, 12.99),
    ("L", 418.4, 10.94, 419.42, 12.96),
    ("R", 433.39, 10.97, 434.72, 12.99),
    ("MASTER", 115.55, 28.24, 125.01, 30.32),
    ("BOOTH", 151.11, 28.24, 158.46, 30.32),
    ("MIC 1", 173.65, 27.24, 180.4, 29.43),
    ("MIC 2", 190.99, 27.24, 197.4, 29.43),
    ("LINE", 368.93, 26.06, 374.99, 28.59),
    ("LINE", 446.06, 26.06, 452.12, 28.59),
    ("USB 1", 461.01, 26.18, 468.39, 28.62),
    ("USB 2", 479.85, 26.18, 487.61, 28.62),
    ("12V ⎓ 2A", 507.71, 28.46, 517.41, 30.0),
    ("BALANCED OUTPUT", 55.63, 29.97, 77.81, 32.05),
    ("INPUT 3", 388.23, 30.12, 397.15, 32.28),
    ("INPUT 4", 422.56, 30.12, 431.53, 32.28),
    ("POWER", 528.18, 31.97, 536.38, 34.05),
]
for q in W_TOP:
    say(*q)
for q in R_TOP:
    say(*q, color="#d9474f" if "SORT" in q[0] else INKR)
near = lambda q, kinds: min(
    (i for i in P.items if i["face"] == "top" and i["part"] in kinds),
    key=lambda i: math.hypot(float(i["a"]) - (q[1] + q[3]) / 2, float(i["b"]) - (q[2] + q[4]) / 2),
)["id"]
for q in K_RECT + K_ROUND + K_AB + K_MODE:
    say(
        *q,
        color=INKW if q[0] in "+−" else KEYT,
        on=near(q, ("key_rect", "key_bend", "key_round", "key_ab", "key_mode")),
        lit="letters light in the colour of the key",
    )
for q in K_SHIFT:
    say(*q, color="#d60000", on=near(q, ("key_shift",)))
for q in K_SYNC:
    say(*q, color="#1a1a1b", on=near(q, ("key_sync",)))


def line(x0, y0, x1, y1, w, src="ORTHO", color=INKW, **k):
    P.print(
        "printed_line",
        [
            round(min(x0, x1) - (w / 2 if x0 == x1 else 0), 2),
            round(min(y0, y1) - (w / 2 if y0 == y1 else 0), 2),
            round(max(x0, x1) + (w / 2 if x0 == x1 else 0), 2),
            round(max(y0, y1) + (w / 2 if y0 == y1 else 0), 2),
        ],
        src,
        points=[[x0, y0], [x1, y1]],
        line_mm=w,
        color=color,
        **k,
    )


def strokes(L, w, src, color=INKW, **k):
    P.print(
        "printed_lines",
        [
            min(min(q[0], q[2]) for q in L),
            min(min(q[1], q[3]) for q in L),
            max(max(q[0], q[2]) for q in L),
            max(max(q[1], q[3]) for q in L),
        ],
        src,
        points=[[round(v, 2) for v in q] for q in L],
        line_mm=w,
        color=color,
        **k,
    )


def frame(x0, y0, x1, y1, w, r, src="ORTHO", color=INKW, **k):
    P.print("printed_frame", [x0, y0, x1, y1], src, line_mm=w, corner_r=r, color=color, **k)


ray = lambda cx, cy, deg, r0, r1: [
    round(cx + r0 * math.sin(math.radians(deg)), 2),
    round(cy - r0 * math.cos(math.radians(deg)), 2),
    round(cx + r1 * math.sin(math.radians(deg)), 2),
    round(cy - r1 * math.cos(math.radians(deg)), 2),
]


# scales round the knobs: angles from the rear edge, clockwise
def scale_marks(cx, cy, lo, hi, top=None):
    strokes([ray(cx, cy, *lo)], 0.6, "ORTHO", note="MIN mark")
    strokes([ray(cx, cy, *hi)], 1.6, "ORTHO", note="MAX mark, a thick short bar")
    if top:
        strokes([ray(cx, cy, 0, *top)], 0.7, "ORTHO", note="middle mark")


for n, x in MX.items():
    for y in (74.37, 98.34, 122.29, 146.26):
        scale_marks(x, y, (-150, 6.5, 9.2), (150.5, 6.65, 8.9), (6.63, 8.62))
    r_out = lambda a: 12.33 + (a - 5.3) * (14.52 - 12.33) / (144.6 - 5.3)
    strokes(
        [ray(x, 173.24, s * (5.33 + 5.33 * i), 11.7, r_out(5.33 + 5.33 * i)) for s in (-1, 1) for i in range(27)],
        0.5,
        "ORTHO",
        note="54 short strokes that grow longer from the middle to both ends",
    )
    for w, a in (("LO", -156), ("HI", 156)):
        P.print(
            "printed_arc_text",
            (
                [round(x - 15, 2), 184.0, round(x + 15, 2), 188.0]
                if w == "LO"
                else [round(x - 14.9, 2), 184.0, round(x + 14.9, 2), 188.0]
            ),
            "ORTHO",
            text=w,
            centre=[x, 173.24],
            r_mm=12.2,
            from_deg=a - 5,
            to_deg=a + 5,
            size_mm=1.5,
            reads="from outside",
            color=INKW,
        )
for dx in (0, 361.72):
    for x in (53.67, 86.65, 119.62):
        scale_marks(round(x + dx, 2), 20.46, (-151.2, 6.9, 9.6), (151.9, 7.1, 9.4))
for x in (186.57, 381.43):
    scale_marks(x, 20.46, (-149.7, 9.7, 13.0), (151.9, 9.5, 13.2))
say("MIN", 174.16, 32.25, 178.9, 34.49)
say("MAX", 194.07, 32.25, 199.69, 34.49)

for left in (True, False):
    X = (lambda x: x) if left else (lambda x: round(568 - x, 2))
    FXX = lambda x: round(x + (0 if left else 361.72), 2)
    PX = lambda x: round(x + (0 if left else 338.72), 2)
    s = "deck_left" if left else "deck_right"
    # frames of PC 1 / PC 2 and of the effect keys
    frame(*((11.8, 28.4, 27.4, 33.3) if left else (540.4, 28.4, 556.3, 33.3)), 0.35, 1.2, color=INKR)
    strokes(
        [
            [FXX(a), y, FXX(b), y]
            for y in (39.6, 45.0)
            for a, b in ((42.7, 47.3), (60.0, 80.3), (93.0, 113.2), (126.0, 146.2), (158.9, 162.8))
        ]
        + [[FXX(x), 39.6, FXX(x), 45.0] for x in (42.9, 162.6)],
        0.4,
        "ORTHO",
        note="frame that ties the four keys together; it ends at each key",
    )
    # touch strip: on its sunk floor
    L0, big, mid, small = (
        -float(SUNK),
        (72.6, 114.8, 157.0),
        (93.7, 135.9),
        (81.1, 85.1, 89.2, 98.1, 102.2, 106.3, 110.3, 119.1, 123.3, 127.4, 131.4, 140.3, 144.3, 148.5),
    )
    strokes([[PX(x), 60.5, PX(x), 66.0] for x in big], 1.1, "ORTHO", level=L0)
    strokes([[PX(x), 61.3, PX(x), 65.2] for x in mid], 0.75, "ORTHO", level=L0)
    strokes([[PX(x), 62.3, PX(x), 64.3] for x in small], 0.75, "ORTHO", level=L0)
    say("MIN", PX(74.5), 62.45, PX(79.0), 64.2, "ORTHO", level=L0)
    say("MAX", PX(150.1), 62.45, PX(155.3), 64.2, "ORTHO", level=L0)
    # pitch scale
    ys = [round(157.73 + 5.538 * i, 2) for i in range(19)]
    strokes([[X(8.5), y, X(31.5), y] for y in (ys[0], ys[9], ys[18])], 0.27, "G6")
    strokes(
        [[X(9.74), y, X(30.24), y] for i, y in enumerate(ys) if i not in (0, 9, 18)],
        0.27,
        "G6",
        note="the slot and the cap interrupt the lines",
    )
    # parameter keys and pads: line and brackets
    strokes(
        (
            [[42, 282.6, 47, 282.6], [47, 261.2, 47, 282.6], [47, 261.2, 50.8, 261.2]]
            if left
            else [[526, 282.6, 521, 282.6], [521, 261.2, 521, 282.6], [517.2, 261.2, 521, 261.2]]
        ),
        0.36,
        "ORTHO",
        note="line from the parameter keys to the pad modes",
    )
    strokes(
        [[x, 258.5, x, 263.9] for x in ((50.8, 178.3) if left else (389.5, 517.2))],
        0.36,
        "ORTHO",
        note="bracket at both ends of the mode keys",
    )
    strokes(
        [
            [PX(a), y, PX(b), y]
            for a, b in ((75.3, 79.71), (100.07, 104.5), (124.86, 129.18), (149.55, 153.97))
            for y in (258.37, 263.75)
        ]
        + [[PX(a), y, PX(b), y] for a, b in ((50.8, 55.0), (174.5, 178.3)) for y in (258.5, 263.9)],
        0.36,
        "G6",
        note="two thin lines join the mode keys",
    )
    for x, d, on in ((17.76, -1, "param_left"), (36.36, 1, "param_right")):
        q = x + (0 if left else 510.85)
        x0, x1, y0, y1 = round(q, 2), round(q + 3.29, 2), 280.72, 284.5
        say(
            "◄" if d < 0 else "►",
            x0,
            y0,
            x1,
            y1,
            on=f"{s}.{on}",
            points=[[x1, y0], [x1, y1], [x0, 282.61]] if d < 0 else [[x0, y0], [x0, y1], [x1, 282.61]],
            note="white triangle",
        )
    x = 0 if left else 510.84
    strokes([[23.09 + x, 280.44, 26.86 + x, 280.44], [30.09 + x, 280.44, 33.86 + x, 280.44]], 0.9, "G6")
    say("1", 28.04 + x, 279.33, 28.78 + x, 281.62)
    strokes([[22.79 + x, 284.73, 26.87 + x, 284.73], [30.09 + x, 284.73, 34.16 + x, 284.73]], 0.9, "G6", color=INKR)
    say("2", 27.90 + x, 283.45, 29.32 + x, 285.67, color=INKR)
    # deck key, touch key, cue and play
    say("DECK", *((182.64, 62.38, 187.28, 64.65) if left else (377.42, 62.34, 382.09, 64.62)), on=f"{s}.deck", color="#4b4d50")
    say(
        "3" if left else "4",
        *((187.77, 60.24, 190.62, 66.26) if left else (382.53, 60.24, 385.57, 66.19)),
        on=f"{s}.deck",
        color="#4b4d50",
    )
    k = f"{s}.touch" if left else f"{s}.filter_roll"
    P.print(
        "printed_icon",
        [15.69, 60.68, 21.27, 67.03] if left else [546.67, 60.57, 552.25, 67.09],
        "G6",
        icon="hand with one finger stretched out, small waves at its tip",
        color=KEYT,
        on=k,
    )
    say(*(("T", 21.51, 63.07, 22.62, 64.81) if left else ("FX", 544.98, 62.97, 547.21, 64.70)), on=k, color=KEYT)
    say("CUE", *((189.76, 275.51, 201.14, 281.0) if left else (367.76, 275.51, 379.14, 281.0)), on=f"{s}.cue", color="#1a1a1b")
    q = 189.84 if left else 367.83
    y0, y1 = 297.23, 303.72
    say(
        "►",
        q,
        y0,
        q + 4.34,
        y1,
        on=f"{s}.play",
        color="#1a1a1b",
        points=[[q, y0], [q, y1], [round(q + 4.34, 2), round((y0 + y1) / 2, 2)]],
        note="triangle",
    )
    for a, b in ((7.21, 8.7), (9.73, 11.22)):
        P.print(
            "printed_line",
            [round(q + a, 2), y0, round(q + b, 2), y1],
            "G6",
            points=[[round(q + (a + b) / 2, 2), y0], [round(q + (a + b) / 2, 2), y1]],
            line_mm=1.49,
            color="#1a1a1b",
            on=f"{s}.play",
            note="bar",
        )
    # word and stripes round the jog
    cx, d = X(114.62), 1 if left else -1
    P.print(
        "printed_arc_text",
        [round(cx + min(d * 79.0, d * 88.5), 2), 130.0, round(cx + max(d * 79.0, d * 88.5), 2), 157.0],
        "ORTHO",
        text="SEARCH",
        centre=[cx, 160.74],
        r_mm=84.5,
        from_deg=69.5 if left else -87.2,
        to_deg=87.2 if left else -69.5,
        size_mm=3.9,
        color=INKR,
        style="thin square letters",
        note="letter tops point away from the jog",
    )
    P.print(
        "printed_arc",
        [round(cx + min(d * 55.0, d * 88.0), 2), 166.0, round(cx + max(d * 55.0, d * 88.0), 2), 216.8],
        "ORTHO",
        centre=[cx, 160.74],
        r_inner=84.8,
        color=INKR,
        arcs=[
            dict(a0=min(d * a, d * b), a1=max(d * a, d * b), w0=w0, w1=w1)
            for a, b, w0, w1 in [
                (a, b, wa if left else wb, wb if left else wa)
                for a, b, wa, wb in (
                    (94.0, 95.4, 2.9, 2.9),
                    (96.1, 97.5, 2.9, 2.9),
                    (98.2, 99.7, 2.9, 2.85),
                    (100.2, 131.0, 2.8, 0.3),
                )
            ]
        ],
        note="three short slanted stripes, then a band that grows thinner along the jog",
    )
# mixer
for i, (n, x) in enumerate(MX.items()):
    d = 37.97 * i
    P.print(
        "printed_icon",
        [round(215.14 + d, 2), 194.38, round(219.95 + d, 2), 198.88],
        "G6",
        icon="headphones",
        color=KEYT,
        on=f"mixer.cue_{n}",
    )
    frame(round(x - 3.9, 2), 208.05, round(x + 3.9, 2), 215.75, 0.5, 1.2)
    say(
        str(n),
        *{
            3: (225.53, 209.65, 228.43, 214.08),
            1: (264.08, 209.65, 265.6, 214.08),
            2: (301.63, 209.65, 304.51, 214.08),
            4: (339.47, 209.65, 342.85, 214.08),
        }[n],
    )
    ys = [round(222.62 + 4.981 * i, 2) for i in range(10)]
    for k, w in ((0, 0.71), (2, 0.71), (9, 0.71)):
        strokes([[215.32 + d, ys[k], 239.3 + d, ys[k]]], w, "G6")
    strokes(
        [[215.32 + d, y, 239.3 + d, y] for k, y in enumerate(ys) if k not in (0, 2, 9)],
        0.36,
        "G6",
        note="the slot interrupts the lines",
    )
for x in (261.72, 284.21, 306.8):
    line(x, 289.2, x, 307.9, 0.9, "G6", note="mark across the crossfader slot")
P.brand([274.7, 62.2, 295.5, 72.9], "ORTHO", "model name")
P.brand([258.9, 274.6, 309.3, 283.7], "ORTHO", "maker name")

# ---- front wall ----
for q in W_FRONT:
    say(*q[:5], "G15", face="front")
for x0, x1, n in ((66.0, 74.3, 1), (138.0, 146.6, 2), (433.4, 441.0, 0)):
    frame(
        round(x0 - 0.9, 2),
        33.2,
        round(x1 + 0.9, 2),
        37.4,
        0.35,
        0.7,
        "FRONT",
        face="front",
        note="black field with a white outline round MIC 1, MIC 2 or CUE",
    )
strokes(
    [[a, 35.3, b, 35.3] for a, b in ((48.2, 65.1), (75.2, 92.1), (120.1, 137.1), (147.5, 164.1), (411.9, 432.5), (441.9, 461.4))]
    + [[x, 32.4, x, 33.5] for x in (46.2, 94.12, 118.15, 166.07, 409.88, 463.4)]
    + [
        q
        for x, s in ((46.2, 1), (94.12, -1), (118.15, 1), (166.07, -1), (409.88, 1), (463.4, -1))
        for q in ([x, 33.5, x + s * 0.55, 34.7], [x + s * 0.55, 34.7, x + s * 2.0, 35.3])
    ],
    0.4,
    "FRONT",
    face="front",
    note="bracket from the box to the outer words LOW and LEVEL, MIX and GAIN, with round corners",
)
P.brand([239.0, 14.0, 327.0, 30.0], "FRONT", "maker and software partner names", face="front")
P.print("printed_icon", [497.6, 17.61, 502.82, 22.48], "G15", icon="headphones", face="front", color=INKW)
for x0, x1, w in (
    (184.08, 187.93, "crossfader curve: steep steps at both ends"),
    (196.01, 199.86, "crossfader curve: one even cross"),
):
    P.print("printed_icon", [x0, 12.51, x1, 14.3], "G15", icon=w, face="front", color=INKW)
for x in (94.12, 166.07, 409.88, 463.4):
    P.print(
        "printed_arc",
        [round(x - 9.6, 2), 11.5, round(x + 9.6, 2), 29.0],
        "B12",
        centre=[x, 19.97],
        r_inner=8.6,
        color=INKW,
        arcs=[dict(a0=-140, a1=140, w0=0.15, w1=0.9)],
        face="front",
        note="white line round the knob, grows wider toward MAX",
    )
# ---- rear wall ----
for q in W_REAR:
    say(*q[:5], "G16", face="rear")
P.print(
    "printed_icon",
    [507.75, 25.47, 517.1, 27.46],
    "G16",
    icon="polarity: minus, ring open to the right with a dot in it, plus (centre positive)",
    face="rear",
    color=INKW,
)
strokes(
    [
        q
        for x0, x1, a, b in (
            (382.0, 403.8, 387.0, 398.4),
            (416.0, 437.8, 421.3, 432.8),
            (143.7, 165.5, 149.9, 159.7),
            (109.7, 131.5, 114.3, 126.3),
        )
        for zt, zb in ((31.2 if x0 > 300 else 29.3, 27.4 if x0 > 300 else 25.6),)
        for q in (
            [x0, zb, x0, zt - 1.2],
            [x0, zt - 1.2, x0 + 1.2, zt],
            [x0 + 1.2, zt, a, zt],
            [b, zt, x1 - 1.2, zt],
            [x1 - 1.2, zt, x1, zt - 1.2],
            [x1, zt - 1.2, x1, zb],
        )
    ],
    0.4,
    "REAR",
    face="rear",
    note="brackets over each pair of sockets, open at their word",
)
P.brand([255.0, 22.0, 313.0, 36.0], "REAR", "maker name", face="rear")


# ---- 13. each piece on its own: a spare part shop's pictures (the numbers are the maker's) ----------------------------------
C, I = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/", "https://instrumentalparts.com/"
for part, number, pic, page, shows in (
    (
        "fader_cap",
        "PT11106163",
        "358962/116295/PT11106163__28116.1651762357.jpg",
        "slide-knob-crossfader-channel-volume",
        "cap of the channel faders and the crossfader",
    ),
    (
        "fader_cap",
        "PT11106163",
        "358962/108467/yhst-15436568105612_2269_36769992__51095.1544683871.jpg",
        "slide-knob-crossfader-channel-volume",
        "the same cap, second picture",
    ),
    (
        "pitch_cap",
        "PT1110612401",
        "358952/108458/yhst-15436568105612_2269_103204088__35185.1544683868.jpg",
        "slide-knob-pitch",
        "cap of the pitch fader",
    ),
    (
        "knob_front",
        "PT0710621101",
        "358880/108430/yhst-15436568105612_2269_2893884__20068.1544683849.jpg",
        "knob-start-time-stop-time-all-knobs-on-the-front-of-the-unit",
        "small fluted knob of the front panel",
    ),
    (
        "knob_mic",
        "BART-K00701",
        "376192/110993/yhst-15436568105612_2268_2506027__00794.1544686060.jpg",
        "knob-mic-volume",
        "ribbed microphone knob",
    ),
    (
        "knob_eq",
        "TWPT11106502",
        "379786/111956/knob-gain-treble-mid-bass-3__47673.1544686566.jpg",
        "knob-gain-treble-mid-bass",
        "GAIN, HIGH, MID and LOW knob",
    ),
    ("knob_eq", "TWPT11106504", "379787/116468/TWPT11106504__55442.1663338968.png", "knob-fx1-fx2-fx3-beat", "FX 1 to 3 knob"),
    (
        "knob_beat",
        "TWPT11106504",
        "379787/116468/TWPT11106504__55442.1663338968.png",
        "knob-fx1-fx2-fx3-beat",
        "the shop lists one number for the FX and the BEAT knob",
    ),
    (
        "knob_beat",
        "SWDC11B2021434",
        "379873/111986/rotary-encoder-beat-2__13691.1544686583.jpg",
        "rotary-encoder-beat",
        "encoder under the BEAT knob: shaft and thread",
    ),
    (
        "knob_filter",
        "TWPT1110649801",
        "379784/111954/knob-filter-18mm-3__43542.1544686565.jpg",
        "knob-filter-18mm",
        "FILTER knob, 18 mm",
    ),
    (
        "key_rect",
        "PT1110619507",
        "379844/111984/button-fx1-printing-2__99104.1544686581.jpg",
        "button-fx1-printing",
        "cap of the FX 1 key",
    ),
    (
        "knob_level",
        "VRR10301708",
        "379898/113653/VRR10301708__36925.1550653430.jpg",
        "rotary-pot-booth-master-volume-gain",
        "potentiometer under BOOTH, MASTER and GAIN",
    ),
    (
        "knob_eq",
        "VRR10301707",
        "379897/111998/rotary-pot-treb-mid-bass-filter-2__88876.1544686589.jpg",
        "rotary-pot-treb-mid-bass-filter",
        "potentiometer under HIGH, MID, LOW and FILTER",
    ),
    (
        "pitch_cap",
        "VRS10310013",
        "377178/111152/yhst-15436568105612_2268_9997721__45680.1544686183.jpg",
        "slide-pot-pitch-fader-1",
        "slider under the pitch cap: lever and travel",
    ),
    (
        "fader_cap",
        "VRS50304524",
        "377183/116145/VRS50304524__51819.1640877494.jpg",
        "slide-pot-for-numark-channel-faders-and-others",
        "slider under the channel fader cap",
    ),
    (
        "fader_cap",
        "VRS10304535",
        "364717/113654/VRS10304535__15986.1550653492.jpg",
        "slide-pot-crossfader-numark",
        "slider under the crossfader cap",
    ),
    (
        "usb_b",
        "TWPC16A02001",
        "364635/116934/TWPC16A02001__78329.1680719271.png",
        "pcb-rear-right-assembly-numark",
        "rear circuit board with its sockets",
    ),
):
    P.spare(part, number, C + pic + "?c=2", I + page + "/", shows)

# ---- 14. checks ------------------------------------------------------------------------------------------------------------
P.check("width of the case", 2 * (284 - 0.0), 568, "G6+G15", 1)
P.check("height, desk to the top of the browse knob", f15(65.14, "F284"), 65, "G15", 1)
P.check("depth with the ground screw behind and the roll bars in front", 348.4, 350, "ORTHO", 1)
P.check("jog wheel, 15 cm in the test", jm.w, 150, "G6", 2.5)
P.check("pitch fader, 10 cm in the test: length of its scale", 257.41 - 157.73, 100, "G6", 1)
P.check("channel fader, 4.5 cm in the test: length of its scale", 267.45 - 222.62, 45, "G6", 1)
P.check("distance of two jacks of a RCA pair (standard 15 mm)", 434.37 - 419.35, 15, "G16", 1)
P.check("FILTER knob, sold as 18 mm", 2 * 8.95, 18, "G15", 1)

# ---- 15. what is not known, and notes for the builder ----------------------------------------------------------------------
P.gaps = [
    "No drawing with sizes was found. All sizes come from the vector drawings of the user guide, set to the width of 568 mm that a magazine measured; the depth (320 mm case), the height (65.1 mm), both fader travels and the socket distances then agree.",
    "Our batch list had 607 x 345 x 74 mm for this unit. That is not this unit: two sources give 568 x 350 x 65 mm (bonedo) and 570 x 350 x 65 mm (a shop).",
    "One spare part picture, the rear circuit board TWPC16A02001, shows sockets 21 mm apart and does not match the 20 mm of the drawing; the shop may show the board of another unit.",
    "Left and right end: no picture looks straight at them. They are plain bent sheet with four screws each; the screws are read on angled pictures.",
    "Underside: one picture, partly hidden by a hand. Feet and visible screws are placed to about 2 mm; the vent slots under the jogs and in the raised middle are not drawn.",
    "Depths that no picture shows straight on are estimated: the floor of the touch strip and of the level meters, the slopes of the sunk rings, the display below its window.",
    "The user guide draws fluted knobs for MIC LOW, MIC HIGH and CF CONTOUR; the real unit and the maker render have plain ribbed ones, so they are written that way.",
    "An early unit in the maker overview video has MIC 2 on the left and MIC 1 on the right of the front panel; the unit of the test, the renders and the guide have MIC 1 on the left.",
    "Looked for pictures on: numark.com, serato.com, virtualdj.com, bonedo, Digital DJ Tips, DJ TechTools, DJworx, Audiofanzine, instrumentalparts.com, YouTube stills, Thomann, Hard Off, Marktplaats, Hifishark, Yahoo Auctions Japan, Flickr, Commons, archive.org search; adorama.com, zzounds.com, guitarcenter.com, sweetwater.com and musicstore.de turned the tool away.",
]
P.brief = dict(
    summary="Four-channel, four-deck-layer controller: flat brushed black top, silver bent frame that is cut away at 45 degrees at both lower ends, two metal jog wheels with a round display.",
    start_from="Build case_frame, top_cover, the two rails and the two wall panels first, then the jog (ring, rim, sheet, display), then the knobs: knob_eq (22 times), knob_filter and the caps cover most of the mixer.",
    new_shapes=[
        "Jog rim that leans inward by 35 degrees with 32 open grooves and a black grooved sheet with a round window.",
        "Round LCD drawn segment by segment.",
        "Fader cap as a wedge with white lines only at its two ends.",
        "Pitch cap as a saddle with a narrow ridge.",
        "Roll bars of 4 mm rod at 45 degrees at both lower front corners.",
        "Cable hook with a knurled screw beside the DC socket.",
    ],
)
P.play = [
    "LINE / PC: picks what channels 3 and 4 play. GAIN, HIGH, MID, LOW, FILTER and the channel fader work per channel; A / OFF / B puts the channel on a side of the crossfader.",
    "DECK 3 and DECK 4: switch the side to its second deck layer.",
    "Jog: scratch on the top sheet, nudge on the rim. SCRATCH turns the scratch mode on or off, SLIP keeps the track running below.",
    "STRIP SEARCH: touch to jump to a place in the track.",
    "CUES, AUTO, LOOP, SAMPLER, SLICER choose what the eight pads do; with SHIFT the red or white second word.",
    "FX 1 to 3: effect on or off, the knob above sets its amount; BEAT sets the beat length, TAP the tempo.",
    "BROWSE turns through the library, LOAD puts the track on that channel.",
    "PITCH fader and PITCH BEND keys: speed. Arrows light when the fader has to be moved to pick up a deck.",
    "Front: microphone tone and level, crossfader curve, headphone mix, split and gain.",
]

# ---- 16. proofs ------------------------------------------------------------------------------------------------------------
P.flat_file(
    "ORTHO",
    "work/flat.json",
    "the maker render looks down from a little in front of the unit, so the tops of high knobs stand 1 mm nearer the rear edge than their feet",
)
P.camera_file("HERO", "work/cam-hero.json")
P.camera_file("SANGLE", "work/cam-sangle.json")

if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
