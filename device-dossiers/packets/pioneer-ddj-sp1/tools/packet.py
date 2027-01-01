"""Pioneer DDJ-SP1 (2013) packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-ddj-sp1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/DDJ-SP1_DRI1145_manual.pdf"
P.source(
    "M4",
    MAN,
    page=4,
    title="Operating instructions DRI1145 p.4: the whole top from above (vector drawing, 1.645 mm per pt)",
    tag="drw",
    tol=0.15,
)
P.source("M6", MAN, page=6, title="Operating instructions p.6: deck section, words beside the numbers", tag="drw", tol=0.2)
P.source("S1", "service/ddjsp1.pdf", page=1, title="Service manual p.36: exploded view")
P.source("S2", "service/ddjsp1.pdf", page=2, title="Service manual p.37: parts list")
P.source(
    "SPEC",
    url="https://djworx.com/pioneer-ddj-sp1-serato-dj-for-mixers/",
    title="Maker's press text with specifications: 328 x 178.7 x 47.4 mm, 1.4 kg",
)
for k, f, t in (
    ("TOP", "photo/pioneerdj_ddj-sp1_1.png", "Maker picture from straight above, 7.305 px per mm"),
    ("LEFT", "photo/pioneerdj_ddj-sp1_3.png", "Maker picture, left end straight on, 14.135 px per mm"),
    ("ANG", "photo/pioneerdj_ddj-sp1_2.png", "Maker picture, three-quarter view with the right end, 3096 px"),
    ("ANG2", "photo/pioneerdj_ddj-sp1_4.png", "Maker picture, high front view, 3686 px"),
    ("RANG", "photo/pioneerdj_ddj-sp1_5.webp", "Studio photo of a real unit, three-quarter view, 4778 px"),
    ("DIAG", "photo/diagram_DDJ-SP1_p1.jpg", "Straight-on picture of the hardware diagram"),
    ("CFX", "photo/microcms-assets_E0884838-A518-4762-925D-96C7F3D57B39.jpg", "Maker close-up: FX keys, SYNC, SLIP, mode keys"),
    ("CFAD", "photo/microcms-assets_B2B904D0-2541-45C3-B0CF-539BA908D68B.jpg", "Maker close-up: SAMPLER VOL fader"),
    (
        "UTOP",
        "photo/audiofanzine_pioneer-ddj-sp1-6627896.jpg",
        "Owner's photo from above, off: colour of keys and pads without light",
    ),
    ("ULIT", "photo/audiofanzine_pioneer-ddj-sp1-7034716.jpg", "Owner's photo from above, lit"),
    ("UEND", "photo/audiofanzine_pioneer-ddj-sp1-7034718.jpg", "Owner's photo: left end wall and part of the underside"),
    ("UU", "photo/audiofanzine_pioneer-ddj-sp1-7034719.png", "Owner's photo: underside with label, foot and screw"),
    ("UFRONT", "photo/audiofanzine_pioneer-ddj-sp1-6954259.jpg", "Owner's photo: front wall held up"),
    ("UCASE", "photo/audiofanzine_pioneer-ddj-sp1-6954258.jpg", "Owner's photo: unit in a flight case"),
    ("UBOX", "photo/marktplaats_df7e7840-a6ad-491d-ade4-9b6aa4727dd2.jpg", "Used unit in its box from above"),
    ("RDECK", "photo/pcdn_ddj-sp1-deck-controls.jpg", "Review photo: SYNC, SLIP, CENSOR, PARAM, AUTO LOOP"),
    ("RPAD", "photo/pcdn_ddj-sp1-pad-controls.jpg", "Review photo: pads and mode keys"),
    ("RFX", "photo/pcdn_fx-controls-ddj-sp1.jpg", "Review photo: FX knobs and keys"),
    ("RBRO", "photo/pcdn_browse-load-ddj-sp1.jpg", "Review photo: browse knob and LOAD keys"),
):
    P.source(k, f, title=t, **(dict(tag="photo", tol=0.2) if k in ("TOP", "LEFT") else {}))
P.source(
    "SX2",
    url="https://www.pioneerdj.com/en/product/dj-controllers/ddj-sx2/",
    title="Operating instructions of the DDJ-SX2, outlines of the FX knobs: the same maker parts 100-S1-3006 and 100-S1-3007 as in the parts list of this unit (see the packet pioneer-dj-ddj-sx2)",
    tag="drw",
    tol=0.2,
)
T = P.drawing("work/p4.json", "M4")
F = lambda n: T[f"F{n}"]

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(328, "SPEC"), pub(178.7, "SPEC")
L = lambda v, how, tol=0.1: photo(v, "LEFT", how, tol)  # heights above the desk and places on the left end wall
H, FOOT = L(
    26.9,
    "top edge of the case; the FX knob, whose skirt floats 1.2 mm over the sheet, puts the sheet at the same height (28.2 less 1.2)",
), L(2.05, "lower edge of the case")
BLACK, WHITE, TAG, INK, RED = "#262627", "#e9e9e7", "#9d9d9b", "#161617", "#b8202a"
OFF = "#8b8e94"  # milky plastic of the keys without light
P.identity = dict(
    brand="Pioneer",
    model="DDJ-SP1",
    maker="Pioneer Corporation (now AlphaTheta)",
    category="pad controller",
    decks=4,
    mixer_channels=0,
    year_released=pub(2013, "SPEC", "announced September 2013"),
    status="discontinued",
    naming='Show as "in the style of a 16-pad DJ sub controller"; never as the maker\'s product.',
    colours=["black"],
)
FEET = [(39.7, 12.8), (288.3, 12.8), (39.7, 165.7), (288.3, 165.7), (165.0, 78.9)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(F(0).r, "M4", "F0.r", 0.3),
    published=dict(
        width_mm=W, depth_mm=D, height_mm=pub(47.4, "SPEC", "desk to the top of the FX knobs"), weight_kg=pub(1.4, "SPEC")
    ),
    measured=dict(
        overall_height_mm=L(47.3, "whole picture, desk to the pointer of the FX knob"),
        wall_lean_mm=L(0.5, "front and rear wall lean in from z 5 to z 26", 0.1),
        end_shape=dict(
            lower_round_mm=L(4.3, "the round lower end begins at z 6.35", 0.3),
            upper_round_mm=photo(3.0, "RANG", "wide shine along the right end", 0.7),
        ),
    ),
    feet=dict(
        count=5,
        shape="flat rubber strips 53 x 14.9 mm; the four outer ones have a round notch for a screw in their outer long side, the middle one a round hole near its right end",
        centres_mm=[list(v) for v in FEET],
        note="y and depth from the straight picture of the left end; x and length from the exploded view, 1 mm",
    ),
    underside=dict(
        shape="black plastic tray with about 28 shallow fields and ribs between them",
        screws=10,
        printed="maker words and a serial label in the field behind the left front foot",
        src="S1+UU",
    ),
    engine=dict(
        body_color="#1b1b1c",
        face_color="#1b1b1c",
        top_color=BLACK,
        legend_color=WHITE,
        legend_dim_color=TAG,
        top_roughness=0.4,
        top_metalness=0.6,
    ),
)
P.materials = [
    dict(
        part="front panel", material="metal sheet (est aluminium)", finish="black, brushed left to right", color=BLACK, src="RANG"
    ),
    dict(part="chassis", material="ABS (est)", finish="fine grain, satin black", color="#1b1b1c", src="RANG"),
    dict(part="pads", material='silicone rubber ("Pad Soft Knob")', finish="milky, satin", color="#e4e3da", src="UTOP"),
]
P.specs = dict(power="USB bus, DC 5 V", weight_kg=1.4, pads="16 on pressure plates, blue light", software="Serato DJ")
P.io = [
    dict(panel="left", what="USB type B", count=1),
    dict(panel="left", what="security slot", count=1),
    dict(panel="left", what="DIMMER MODE switch", count=1),
]
P.check("depth of the drawing at the published width (outline 199.4 x 108.7 pt)", 178.8, 178.7, "SPEC", 0.5)
P.check("height of the left picture (668 px) at the scale of its depth (2526 px = 178.7)", 47.3, 47.4, "SPEC", 0.5)
P.check("FX knobs on the left picture (y 20.55) against the drawing", 20.55, 20.5, "M4", 0.3)
P.check("front pads on the left picture (y 141.3 to 167.1, middle 154.2) against the drawing", 154.2, 154.2, "M4", 0.3)

# ---- outlines ------------------------------------------------------------------------------------------------------------
HW, HD = 164.0, 89.35
CH = float(H) - float(FOOT)  # 24.85
END = [
    [4.3, 0],
    [2.65, 0.33],
    [1.26, 1.26],
    [0.33, 2.65],
    [0, 4.3],
    [0, 21.85],
    [0.23, 23.0],
    [0.88, 23.97],
    [1.85, 24.62],
    [3.0, 24.85],
]
OUT = [[-HW + x, z] for x, z in END] + [[HW - x, z] for x, z in END[::-1]]
LEAN = [[0.15, 0], [0, 0.5], [0, 3], [0.5, 23.6], [0.68, 24.3], [1.0, 24.7], [1.4, 24.85]]


def rr(w, d, r, x=0, y=0, k=5):
    r = min(r, w / 2 - 1e-3, d / 2 - 1e-3)
    return [
        [
            round(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / k)), 3),
            round(y + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / k)), 3),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(k + 1)
    ]


def box4(x0, y0, x1, y1, r):
    return rr(x1 - x0, y1 - y0, r, (x0 + x1) / 2 - HW, (y0 + y1) / 2 - HD)


cx, cy = lambda x: round(float(x) - HW, 2), lambda y: round(float(y) - HD, 2)
und = lambda v, how, tol=1.5: drw(v, "S1", how, tol)
USB, LOCK, DIM = (20.57, 16.0), (41.15, 15.8), (61.65, 15.65)  # y and z on the left end
SCREWS = [
    (42.7, 9.7),
    (285.3, 9.7),
    (134.2, 9.5),
    (11.6, 78.8),
    (110.0, 79.1),
    (220.1, 78.5),
    (316.9, 76.9),
    (42.7, 169.0),
    (182.1, 167.5),
    (285.3, 169.0),
]
FIELDS = [
    (73, 3, 194, 19.5),
    (199, 3, 257, 19.5),
    (9.5, 23.5, 69, 43.5),
    (72.5, 23.5, 99.5, 43.5),
    (103.5, 23.5, 194, 43.5),
    (198, 23.5, 226, 43.5),
    (229, 23.5, 319, 43.5),
    (9.5, 47, 99.5, 66),
    (103.5, 47, 132, 66),
    (135, 47, 194, 66),
    (198, 47, 319, 65.5),
    (9.5, 69, 37.5, 88.5),
    (41, 69, 131, 88.5),
    (198, 69, 319, 88),
    (9.5, 91, 68, 110.5),
    (72, 91, 99.5, 110.5),
    (103, 91, 193, 109.5),
    (197.5, 91, 225, 109.5),
    (229, 91, 319, 109.5),
    (9.5, 114, 68, 155.5),
    (72, 113, 256, 155.5),
    (260, 112.5, 319, 131.5),
    (260, 135, 287, 154.5),
    (291, 135, 319, 154.5),
    (72, 158.5, 99.5, 172.5),
    (103, 158.5, 161, 172.5),
    (165, 158.5, 256, 172.5),
]
INNER = [
    (234, 28, 316, 38),
    (202.5, 50.5, 316, 60.5),
    (202.5, 73, 316, 83),
    (13, 95, 65, 105.5),
    (232.5, 94, 315, 104.5),
    (263.5, 117, 315, 127),
]

# ---- case pieces ---------------------------------------------------------------------------------------------------------
P.part(
    "chassis",
    "Case: walls and the face under the front panel in one piece",
    "chassis",
    dict(w=W, d=D, h=CH),
    dims=dict(
        panel_pocket_w=photo(317.6, "TOP", "dark line round the panel", 0.3),
        panel_pocket_d=photo(174.2, "TOP", "dark line round the panel", 0.3),
        usb_well_w=L(14.4, "y 13.4 to 27.8"),
        usb_well_h=L(12.6, "z 10.2 to 22.8"),
        dimmer_well_w=L(14.3, "y 54.5 to 68.8"),
        dimmer_well_h=L(8.95, "z 10.55 to 19.5"),
        well_deep=est(1.5, "thin bright edge only", 1),
        room_under_panel=est(9, "enough to make the openings look deep", 4),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="LEFT+M4+RANG",
        tol=0.3,
        base="lower edge of the case, 2.05 above the desk",
        solids=[
            dict(pts=OUT, d=178.7, within=dict(inset=LEAN, w=330.0, d=178.7, r=1.6)),
            dict(cut=True, box=[332, 175.7, 4.31], at=[0, 0, -0.01]),
            dict(cut=True, xy=rr(317.6, 174.2, 1.9, 0, 0.4), h=10, at=[0, 0, CH - 9.0]),
            dict(cut=True, box=[14.4, 12.6, 6], r=1.0, at=[-HW + 1.5, cy(USB[0]), 16.5 - 2.05], axis=[-1, 0, 0]),
            dict(cut=True, box=[12.4, 11.0, 14], at=[-HW + 14, cy(USB[0]), USB[1] - 2.05], axis=[-1, 0, 0]),
            dict(cut=True, box=[3.2, 7.15, 9], r=0.5, at=[-HW + 6, cy(LOCK[0]), LOCK[1] - 2.05], axis=[-1, 0, 0]),
            dict(cut=True, box=[14.3, 8.95, 6], r=1.8, at=[-HW + 1.5, cy(DIM[0]), 15.03 - 2.05], axis=[-1, 0, 0]),
            dict(cut=True, box=[8.3, 5.5, 9], at=[-HW + 5, cy(DIM[0]), DIM[1] - 2.05], axis=[-1, 0, 0]),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1b1b1c",
    finish="fine grain, satin black",
    detail=[
        "Front and rear wall lean in by 0.5 mm; both ends are round above and below.",
        "A rim about 5.5 mm wide at the ends and 2.5 to 2.9 mm at front and rear stands level round the metal panel, with a fine dark gap.",
        "USB socket, security slot and dimmer switch in the left end.",
        "Two logos on the front wall: places kept as blank zones.",
        "The lower round part of both ends belongs to the bottom tray: a fine seam at z 6.35.",
    ],
    refs=[
        ("LEFT", "left end, front and rear outline"),
        ("M4", "outline from above"),
        ("RANG", "right end and front of a real unit"),
        ("ANG2", "front wall"),
        ("UEND", "left end of a used unit"),
        ("S1", "the piece called Chassis"),
    ],
    build=[
        "Pull the front outline along the depth, cut it with the leaning box.",
        "Cut the pocket for the panel and the wells in the left end.",
        "Fine grain on all faces.",
    ],
    unknown=["wall thickness", "ribs inside"],
)
P.part(
    "top_cover",
    "Front panel (metal sheet)",
    "plate",
    dict(w=F(1).w, d=F(1).h, h=est(1.5, "usual sheet", 0.5), corner_r=F(1).r),
    dims=dict(screws=10),
    look=dict(type="plate"),
    material="metal sheet (est aluminium)",
    colour=BLACK,
    finish="black, brushed left to right, fine strokes",
    maker_part="300-SN-2079",
    detail=[
        "Held by ten black countersunk screws.",
        "White, grey and red print; a field of fine light dots behind SYNC to AUTO LOOP.",
        "Level with the rim of the case.",
    ],
    refs=[
        ("M4", "outline and openings"),
        ("TOP", "finish and print"),
        ("UTOP", "real unit"),
        ("RANG", "brushed surface close"),
        ("S1", "number 24"),
    ],
    build=["Flat sheet, cut the openings from assembly.json.", "Brush from left to right.", "Print."],
    unknown=["thickness"],
)
P.part(
    "base",
    "Bottom tray",
    "panel",
    dict(
        w=W,
        d=und(175.7, "fits between front and rear wall; seam 1.5 from the rear on the left picture", 0.8),
        h=L(4.3, "z 2.05 to 6.35", 0.3),
    ),
    dims=dict(
        field_deep=est(0.5, "thin bright edges on the photo", 0.3),
        screw_well_dia=photo(10.2, "UU", "dark round field round the screw", 0.8),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="S1+UU+LEFT",
        tol=1.5,
        base="underside of the tray, 2.05 above the desk",
        solids=[
            dict(pts=[[-HW + x, z] for x, z in END[:5]] + [[HW - x, z] for x, z in END[:5][::-1]], d=175.7),
            dict(cut=True, box=[318, 170, 4], at=[0, 0, 2.0]),
        ]
        + [dict(cut=True, xy=box4(*q, 2.0), h=1.0, at=[0, 0, -0.5]) for q in FIELDS]
        + [dict(cut=True, xy=box4(*q, 1.0), h=1.0, at=[0, 0, -0.2]) for q in INNER]
        + [dict(cut=True, cyl=[9.6, 2.2], at=[cx(x), cy(y), -0.6]) for x, y in SCREWS],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#171718",
    finish="satin black, smooth",
    maker_part="100-SNA-3029 or 100-SNB-3029 (by country)",
    detail=[
        "Shallow fields with round corners, ribs 3 to 4 mm wide between them; six fields have a second, deeper oblong inside.",
        "Its two ends are round and make the lower edge of the ends of the case.",
        "Print and label: bottom_panel in dossier.json.",
    ],
    refs=[
        ("S1", "number 18, seen from inside"),
        ("UU", "field with label"),
        ("UEND", "fields, feet and screws at an angle"),
        ("LEFT", "seam and lower edge"),
    ],
    build=["Tray with round ends.", "Cut the fields.", "Print seen from below."],
    unknown=["depth of the fields", "front to back places within 1.5 mm"],
)
NOTCH = (
    lambda o: [[-26.5, -7.45], [o - 5.1, -7.45]]
    + [
        [round(o + 5.1 * math.cos(math.radians(a)), 2), round(-4.55 + 5.1 * math.sin(math.radians(a)), 2)]
        for a in range(180, -1, -15)
    ]
    + [[o + 5.1, -7.45], [26.5, -7.45], [26.5, 7.45], [-26.5, 7.45]]
)
for pid, o in (("foot", 3.0), ("foot_mirrored", -3.0)):
    P.part(
        pid,
        "Rubber strip foot with a screw notch" + ("" if o > 0 else ", notch on the other side of the middle"),
        "foot",
        dict(
            w=und(53.0, "loose foot in the exploded view", 1),
            d=L(14.9, "y 5.35 to 20.25 and 158.2 to 173.2"),
            h=L(2.05, "desk to the case; it lies on the tray", 0.15),
        ),
        dims=dict(
            notch_w=photo(10.2, "UU", "round notch open to the outer long side", 0.5),
            notch_deep=photo(8.0, "UU", "from the outer edge", 0.6),
            notch_off_middle=photo(3.0, "UU", "towards the middle of the unit", 0.4),
        ),
        profile=dict(kind="solids", c="photo", src="UU+LEFT", tol=0.6, base="desk", solids=[dict(xy=NOTCH(o), h=2.05)]),
        look=dict(type="foot"),
        material="rubber",
        colour="#101011",
        finish="matt",
        maker_part="701-SN-5314 (set of five)",
        refs=[
            ("UU", "foot with its notch, scale from its own length"),
            ("S1", "number 32, five pieces"),
            ("LEFT", "from the side"),
        ],
        build=["Strip with small round corners and a round notch."],
    )
P.part(
    "foot_mid",
    "Rubber strip foot, middle, with a hole",
    "foot",
    dict(
        w=und(53.0, "loose foot in the exploded view", 1),
        d=L(14.9, "y 71.45 to 86.35"),
        h=L(1.75, "it ends 0.3 above the desk", 0.15),
    ),
    dims=dict(hole_dia=und(10.0, "round hole near its right end", 1.5)),
    profile=dict(
        kind="solids",
        c="drw",
        src="S1+LEFT",
        tol=1.0,
        base=".3 above the desk",
        solids=[dict(xy=rr(53.0, 14.9, 1.5), holes=[rr(10.0, 10.0, 5.0, 17.5, 0, k=8)], h=1.75)],
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#101011",
    finish="matt",
    maker_part="701-SN-5314 (set of five)",
    refs=[("S1", "number 32, 3/5"), ("LEFT", "from the side")],
    build=["Strip with a round hole."],
)


def flat_screw(pid, name, dia, h, src, refs, maker, col, n):
    P.part(
        pid,
        name,
        "screw",
        dict(dia=dia, h=h),
        dims=dict(cross_w=est(0.9, "cross head", 0.3), cross_len=photo(2.5, src, "cross", 0.4)),
        profile=dict(
            kind="solids",
            c="photo",
            src=src,
            tol=0.4,
            solids=[
                dict(rz=[[0, 0], [float(dia) / 2, 0], [float(dia) / 2, 0.35], [float(dia) / 2 - 0.4, float(h)], [0, float(h)]]),
                dict(cut=True, box=[2.5, 0.9, 2], at=[0, 0, 0.1]),
                dict(cut=True, box=[0.9, 2.5, 2], at=[0, 0, 0.1]),
            ],
        ),
        look=dict(type="screw"),
        material="steel, black",
        colour=col,
        finish="black, satin",
        maker_part=maker,
        refs=refs,
        build=[n],
    )


flat_screw(
    "screw_top",
    "Screw of the front panel, 2.6 x 9 mm, countersunk",
    photo(5.1, "TOP", "head inside its dark ring", 0.3),
    est(0.5, "head level with the sheet", 0.3),
    "TOP",
    [("TOP", "ten heads"), ("RANG", "front corner close"), ("S1", "number 35")],
    "602-BTF2609-685B",
    "#2a2a2b",
    "Flat head with a cross, in a dark ring.",
)
flat_screw(
    "screw_bottom",
    "Screw of the bottom tray, 2.6 x 10 mm",
    photo(5.3, "UU", "head", 0.5),
    est(1.4, "pan head", 0.4),
    "UU",
    [("UU", "screw in the notch of a foot"), ("S1", "number 36")],
    "602-CDN88-563",
    "#1a1a1b",
    "Pan head with a cross.",
)
P.part(
    "rating_label",
    "Serial number label",
    "label",
    dict(
        w=photo(46.8, "UU", "white foil, scaled by the foot of 53", 1.5),
        d=photo(18.5, "UU", "white foil", 1),
        h=est(0.1, "foil", 0.05),
        corner_r=0.5,
    ),
    look=dict(type="label"),
    material="white foil",
    colour="#e6dfd0",
    finish="satin",
    refs=[("UU", "in its field"), ("S1", "the field")],
    build=["White label with a bar code: write neutral text."],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
KEYH = L(1.5, "keys end at z 28.4", 0.1)
BEV = [[0, 0], [0, 1.0], [0.12, 1.2], [0.5, 1.5]]
LRED, LBLUE, LGREEN, LWHITE = "#ff2a40", "#1a3cff", "#a8d840", "#f4f8ff"
DARK = "#131314"


def key(pid, name, f, w, d, lit, label, maker, refs, detail, opening=None, ow=None, h=1.5):
    o = F(f)
    lw = (
        []
        if not label
        else label if isinstance(label, list) else [dict(xy=rr(*label, 0.3), h=0.03, at=[0, 0, h - 0.01], colour=DARK)]
    )
    P.part(
        pid,
        name,
        "button",
        dict(w=photo(w, "TOP", "opening less 0.5 at each side", 0.3), d=L(d, "side of the keys", 0.15), h=KEYH, corner_r=0.7),
        dims=dict(
            opening_w=ow or o.w,
            opening_d=o.h,
            opening_corner_r=o.r or 0.7,
            bevel_w=drw(0.5, "M4", "inner outline", 0.2),
            bevel_h=L(0.4, "slope at the key edge", 0.15),
        ),
        look=dict(type="button", style="plain", **({"light": lit} if lit else {})),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    inset=BEV,
                    w=w,
                    d=d,
                    r=0.7,
                    colour=lit if lit and label else "#3a3a3c",
                    **(dict(glow=0.5) if lit and label else {}),
                )
            ]
            + lw,
            c="photo",
            src="LEFT+TOP",
            tol=0.2,
            base="top face",
        ),
        material="plastic, milky" if label else "plastic, black",
        colour=lit if lit and label else "#3a3a3c",
        finish="satin",
        light=(
            dict(
                colour=lit,
                where="rim and signs; the black field stays dark" if label else "only the sign",
                off="grey rim (#8b8e94), dark field, light grey letters" if label else "the sign hardly shows",
            )
            if lit
            else None
        ),
        maker_part=maker,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key over a contact", 0.3)),
        detail=detail,
        refs=[("M4", "opening and top face"), ("TOP", "seen from above"), *refs],
        build=["Rounded box with a sloped edge.", "Dark printed field on the top." if label else "Plain top."],
    )


# the FX key: a lit field with a slanted edge at the upper left, the rest dark
FXDARK = [[-12.5, 0.5], [-3.2, 0.5], [-2.6, 0.15], [1.0, -4.5], [12.5, -4.5], [12.5, 4.5], [-12.5, 4.5]]
key(
    "key_fx",
    "FX ON and TAP key",
    492,
    26.0,
    10.05,
    LRED,
    [dict(xy=[[x * 0.985, y * 0.97] for x, y in FXDARK], h=0.03, at=[0, 0, 1.49], colour=DARK)],
    "100-SN-3036 (four keys in one piece)",
    [("LEFT", "side, y 41.55 to 51.6"), ("CFX", "close"), ("UTOP", "off")],
    ["The upper left field is lit and carries ON or TAP in dark letters; the rest is dark with lit words FX SELECT or FX MODE."],
)
key(
    "key_small",
    "FX ASSIGN key",
    11,
    10.0,
    6.0,
    LRED,
    None,
    "100-SN-3034 (four keys in one piece)",
    [("LEFT", "side"), ("RFX", "off"), ("UTOP", "off")],
    ["Black key, its figure shines red."],
)
key(
    "key_deck",
    "DECK 3 and 4 key",
    12,
    10.0,
    6.0,
    LGREEN,
    (9.0, 5.0),
    "100-SNA-3039 (two keys in one piece)",
    [("TOP", "lit rim"), ("UTOP", "off")],
    ["Yellow-green rim and figure round a dark field."],
)
key(
    "key_plain",
    "BACK and LOAD PREPARE key",
    121,
    10.0,
    6.0,
    None,
    None,
    "100-SN-3040S (two keys in one piece)",
    [("UTOP", "real unit"), ("RBRO", "close")],
    ["Black key without a sign."],
)
key(
    "key_load",
    "LOAD key",
    123,
    10.0,
    6.0,
    LRED,
    (9.0, 5.0),
    "100-SNB-3039 (two keys in one piece)",
    [("RBRO", "off"), ("UTOP", "off")],
    ["Red rim and word round a dark field."],
)
key(
    "key_shift",
    "SHIFT key",
    122,
    29.0,
    6.0,
    None,
    None,
    "100-SN-3041",
    [("UTOP", "white field"), ("RANG", "close")],
    ["White field 26.8 x 3.4 mm with dark letters, no light."],
)
key(
    "key_slip",
    "SLIP and CENSOR key",
    677,
    10.0,
    6.0,
    LRED,
    (9.0, 5.0),
    "100-SN-3042 (two keys in one piece)",
    [("CFX", "close"), ("RDECK", "off")],
    ["Red rim and a short bar on a dark field."],
    ow=drw(11.0, "M4", "lines at both sides of the key", 0.2),
)
key(
    "key_param",
    "PARAM key",
    694,
    10.0,
    6.0,
    LRED,
    None,
    "100-SN-3035 (two keys in one piece)",
    [("CFX", "close"), ("RDECK", "off")],
    ["Black key; its triangle shines red."],
    ow=drw(11.0, "M4", "lines at both sides of the key", 0.2),
)
for k in ("key_slip", "key_param"):
    P.parts[k]["dims"] = dict(P.parts[k].get("dims") or {}, opening_d=drw(7.0, "M4", "F674, F691", 0.15))
key(
    "key_mode",
    "Pad mode key",
    760,
    26.0,
    6.0,
    LBLUE,
    (24.8, 4.9),
    "100-SNA-2993 and 100-SNB-2993 (two keys in one piece)",
    [("LEFT", "side, y 91.3 to 97.2"), ("CFX", "close"), ("RPAD", "off")],
    ["Blue rim, light blue word on a dark field."],
)
P.part(
    "key_bridge",
    "Bridge between two paired keys",
    "other",
    dict(
        w=drw(5.0, "M4", "between the lines beside the keys", 0.3),
        d=drw(6.9, "M4", "F674", 0.2),
        h=est(1.4, "about level with the panel, its middle lower", 0.5),
    ),
    dims=dict(
        opening_w=drw(5.1, "M4", "the opening runs through both keys, F674", 0.3),
        opening_d=drw(7.0, "M4", "F674", 0.15),
        opening_corner_r=est(0.1, "the key openings carry on", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP",
        tol=0.4,
        base="1.2 below the panel",
        solids=[
            dict(
                side=[
                    [-3.45, 0],
                    [3.45, 0],
                    [3.45, 1.35],
                    [2.6, 1.3],
                    [1.6, 0.8],
                    [0.6, 0.5],
                    [0, 0.45],
                    [-0.6, 0.5],
                    [-1.6, 0.8],
                    [-2.6, 1.3],
                    [-3.45, 1.35],
                ],
                w=5.0,
            )
        ],
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#1b1b1c",
    finish="high gloss",
    refs=[
        ("TOP", "bright and dark bands of the hollow"),
        ("ANG2", "between the keys"),
        ("RDECK", "on a real unit"),
        ("M4", "lines"),
    ],
    build=["Bar with a shallow hollow across, high gloss."],
    unknown=["depth of the hollow"],
)
P.part(
    "key_sync",
    "SYNC key, round",
    "button",
    dict(
        dia=L(14.4, "y 63.5 to 77.7 at the panel, a little wider below", 0.3),
        h=photo(
            1.2,
            "ANG",
            "plane sweep on its word: 0.3 under the tops of the keys on two solved pictures; the rim ends 1.0 up on the left picture",
            0.2,
        ),
    ),
    dims=dict(opening_dia=F(629).dia, top_dia=F(630).dia),
    look=dict(type="button", style="dome", light=LWHITE),
    light=dict(colour=LWHITE, where="sloped rim and signs", off="grey rim, dark field, light grey letters"),
    profile=dict(
        kind="solids",
        c="photo",
        src="LEFT+TOP",
        tol=0.25,
        base="top face",
        solids=[
            dict(rz=[[0, 0], [7.2, 0], [7.2, 0.2], [6.9, 0.6], [6.1, 1.0], [5.95, 1.2], [0, 1.2]], colour=LWHITE, glow=0.8),
            dict(cyl=[11.9, 0.03], at=[0, 0, 1.19], colour=DARK),
        ],
    ),
    material="plastic, milky, dark printed top",
    colour=LWHITE,
    finish="satin",
    maker_part="100-SN-3037 (left), 100-SN-3038 (right)",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key over a contact", 0.3)),
    refs=[("M4", "four circles"), ("LEFT", "from the side"), ("CFX", "close"), ("RDECK", "off"), ("RANG", "at an angle")],
    build=["Round key with a sloped lit rim.", "Dark round field with SYNC and OFF."],
    detail=["The word OFF stands dark in a small light field."],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=drw(26.0, "M4", "F850", 0.15), d=L(25.85, "y 109.25 to 135.1", 0.15), h=L(1.75, "z 28.65", 0.1), corner_r=1.3),
    dims=dict(opening_w=F(849).w, opening_d=F(849).h, opening_corner_r=F(849).r, edge_r=L(0.6, "round edge", 0.15)),
    look=dict(type="performance_pad", style="rubber_flat", photo_color="#38a8ff", light="#38a8ff"),
    light=dict(colour="#38a8ff", where="whole pad", off="milky, warm white (#e4e3da)"),
    profile=dict(
        kind="inset",
        inset=[[0, 0], [0.05, 1.1], [0.2, 1.4], [0.4, 1.62], [0.7, 1.75]],
        c="photo",
        src="LEFT",
        tol=0.12,
        base="top face",
    ),
    material="silicone rubber, 8 pads in one mat",
    colour="#e4e3da",
    finish="milky, satin",
    maker_part="604-SN-612 (8 pads)",
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "rubber pad over a pressure sheet", 0.4)),
    detail=["Eight pads hang together in one mat; under it lies a pressure plate (FSR)."],
    refs=[
        ("M4", "opening and outline"),
        ("LEFT", "two pads from the side"),
        ("RANG", "lit"),
        ("UTOP", "off"),
        ("RPAD", "off, close"),
        ("S1", "number 28"),
    ],
    build=["Rounded square 26 mm, edge 0.6 mm round.", "Milky material, light from below."],
)
P.part(
    "led",
    "FX ASSIGN lamp for decks 3 and 4",
    "led",
    dict(w=F(1578).w, d=F(1578).h, h=est(0.3, "level lens", 0.2), corner_r=0.3),
    dims=dict(opening_w=F(1578).w, opening_d=F(1578).h, opening_corner_r=0.3),
    look=dict(type="led", light=LRED),
    light=dict(colour=LRED, where="whole lens", off="grey lens (#6d7078)"),
    material="clear plastic",
    colour="#ff5a68",
    finish="satin",
    maker_part="100-SN-3032",
    refs=[("M4", "F1578"), ("TOP", "lit"), ("RFX", "off"), ("UTOP", "off")],
    build=["Small lens in a light field."],
)

# ---- knobs ---------------------------------------------------------------------------------------------------------------
X2 = lambda v, how, tol=0.2: drw(v, "SX2", how + "; same part number as here", tol)


def fluted(rz, r0, z0, r1, z1, dia, turn=0.0, n=12, colour="#0b0b0c", skip=()):
    q_ = math.hypot(r1 - r0, z1 - z0)
    s = [dict(rz=rz, colour=colour)]
    for i in range(n):
        if i in skip:
            continue
        a = math.radians(turn + 360 / n * i)
        q = r0 + dia / 2
        s.append(
            dict(
                cut=True,
                cyl=[dia, round(q_ + 3, 2)],
                at=[round(q * math.sin(a), 3), round(-q * math.cos(a), 3), z0],
                axis=[round((r1 - r0) / q_ * math.sin(a), 4), round(-(r1 - r0) / q_ * math.cos(a), 4), round((z1 - z0) / q_, 4)],
            )
        )
    return s


rib = lambda pts, w=1.2: dict(pts=[[round(-a, 2), b] for a, b in pts], d=w, at=[0, 0, 0], turn=90, colour="#f2f2f2")
SKIRT = [[0, 1.2], [8.0, 1.2], [7.98, 2.39], [6.78, 3.0]]
BODY = [
    [6.68, 4.0],
    [6.51, 5.0],
    [6.41, 6.0],
    [6.26, 8.0],
    [6.12, 10.0],
    [5.99, 12.0],
    [5.88, 14.0],
    [5.71, 17.43],
    [5.62, 19.40],
    [5.10, 19.89],
    [0, 19.89],
]
kd = dict(
    shaft_dia=L(5.9, "shaft between knob and panel"),
    skirt_bottom_h=X2(1.2, "gap under the skirt"),
    skirt_h=X2(2.39, "skirt"),
    groove_count=drw(12, "M4", "one every 30 degrees", 0),
    groove_w=X2(2.05, "groove"),
    groove_start_h=X2(4.15, "lower end of the grooves"),
    body_dia_bottom=L(13.95, "under the grooves", 0.3),
    body_dia_top=L(11.8, "at z 46.6, over the points between the grooves", 0.5),
)
KR = [("LEFT", "FX knob from the side"), ("M4", "plan"), ("TOP", "from above"), ("RANG", "close, real unit")]
P.part(
    "knob_fx",
    "FX parameter knob",
    "knob",
    dict(
        dia=X2(12.24, "at 10 mm height"),
        skirt_dia=F(272).dia,
        h=X2(19.89, "flat top; 19.95 on the left picture"),
        top_dia=X2(10.2, "flat top"),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2a2a2a", body_color="#0b0b0c", ribs=12),
    dims=dict(kd, pointer_w=F(326).w, pointer_len=F(326).h),
    profile=dict(
        kind="solids",
        solids=fluted(SKIRT + BODY, 6.28, 4.15, 4.62, 19.89, 2.1, skip=(0,))
        + [
            dict(cyl=[5.9, 2.0], at=[0, 0, 0], colour="#a9a9a9", metal=True),
            rib(
                [
                    (6.4, 2.9),
                    (6.95, 2.9),
                    (6.75, 4.2),
                    (6.3, 8),
                    (6.0, 13),
                    (5.78, 19.5),
                    (5.45, 20.2),
                    (5.1, 20.39),
                    (-0.8, 20.39),
                    (-0.8, 19.7),
                    (4.6, 19.7),
                    (5.2, 12),
                ]
            ),
        ],
        c="drw",
        src="SX2+LEFT",
        tol=0.2,
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="satin black, white pointer",
    maker_part="100-S1-3006",
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M4", "gap of the scale at the front", 5)),
    detail=[
        "Skirt 16.0 mm wide that floats 1.2 mm above the panel on a bright shaft.",
        "12 grooves; the white pointer stands in place of one and runs over the top edge.",
    ],
    refs=KR + [("S1", "number 22")],
    build=["Turn the outline.", "Cut 11 grooves with round lower ends.", "Add the pointer."],
    unknown=["bore"],
)
P.part(
    "knob_beats",
    "BEATS knob, turns without end",
    "encoder",
    dict(dia=X2(12.4, "at 10 mm height"), skirt_dia=F(550).dia, h=X2(19.88, "flat top"), top_dia=X2(10.4, "flat top")),
    look=dict(type="encoder", style="encoder fluted", cap_color="#2a2a2a", ribs=12),
    dims=kd,
    profile=dict(
        kind="solids",
        solids=fluted(
            SKIRT
            + [
                [6.66, 4.0],
                [6.49, 6.0],
                [6.34, 8.0],
                [6.20, 10.0],
                [6.07, 12.0],
                [5.96, 14.0],
                [5.79, 17.5],
                [5.73, 19.38],
                [5.20, 19.88],
                [0, 19.88],
            ],
            6.28,
            4.15,
            4.62,
            19.88,
            2.1,
            turn=15,
        )
        + [dict(cyl=[5.9, 2.0], at=[0, 0, 0], colour="#a9a9a9", metal=True)],
        c="drw",
        src="SX2+M4",
        tol=0.2,
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="satin black, plain top",
    maker_part="100-S1-3007",
    motion=dict(kind="rotate", axis="z", range_deg=None),
    detail=["As the FX knob, without a pointer, with 12 grooves."],
    refs=KR[1:] + [("S1", "number 23"), ("RFX", "real unit")],
    build=["Turn the outline.", "Cut 12 grooves."],
)
P.part(
    "knob_loop",
    "AUTO LOOP knob, turns and pushes",
    "encoder",
    dict(
        dia=photo(12.0, "TOP+LEFT", "11.8 from above, 11.3 at z 28 from the side", 0.5),
        h=L(13.5, "top at z 40.4, in front of the browse knob"),
        top_dia=L(10.6, "at z 39.5", 0.4),
    ),
    dims=dict(groove_count=drw(12, "M4", "one every 30 degrees", 0), groove_w=photo(1.7, "TOP", "at the rim", 0.4)),
    look=dict(type="encoder", style="encoder fluted", cap_color="#2a2a2a", ribs=12),
    profile=dict(
        kind="solids",
        solids=fluted(
            [[0, 0.2], [6.0, 0.2], [5.85, 3], [5.45, 11.8], [5.3, 13.0], [4.8, 13.5], [0, 13.5]], 5.7, 1.5, 4.75, 13.5, 1.7
        ),
        c="photo",
        src="LEFT+TOP",
        tol=0.35,
        base="top face",
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="satin black",
    maker_part="100-SN-3030",
    motion=dict(kind="rotate", axis="z", range_deg=None, pushes=True),
    refs=[
        ("LEFT", "from the side"),
        ("TOP", "from above"),
        ("ANG2", "in its lit ring"),
        ("RDECK", "real unit"),
        ("S1", "number 5"),
    ],
    build=["Turn the outline.", "Cut 12 grooves."],
    unknown=["length inside the ring"],
)
P.part(
    "ring_loop",
    "Light ring round the AUTO LOOP knob",
    "ring",
    dict(
        dia=F(632).dia, h=est(1.7, "flat milky ring, its inner collar stands a little above the panel", 0.6), inner_dia=F(631).dia
    ),
    dims=dict(opening_dia=F(632).dia),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[6.75, 0], [8.4, 0], [8.4, 1.25], [7.2, 1.45], [7.0, 1.7], [6.75, 1.7]], colour=LWHITE, glow=0.8),
            dict(cyl=[13.4, 0.1], at=[0, 0, 0], colour="#050505"),
        ],
        c="drw",
        src="M4+TOP",
        tol=0.4,
        base="1.3 below the panel",
    ),
    look=dict(type="ring", light=LWHITE),
    light=dict(colour=LWHITE, where="whole ring", off="milky grey (#9fa0a2)"),
    material='milky plastic ("LIMPID Lens")',
    colour=LWHITE,
    finish="satin",
    maker_part="100-SN-3033",
    refs=[("TOP", "lit"), ("RANG", "at an angle"), ("UTOP", "off"), ("S1", "number 7"), ("M4", "two circles")],
    build=["Milky ring in the opening."],
    unknown=["height above the panel"],
)
P.part(
    "browse_knob",
    "Browse knob, turns and pushes",
    "encoder",
    dict(dia=F(101).dia, h=L(14.1, "z 41.0"), top_dia=F(100).dia),
    dims=dict(
        flutes=photo(12, "TOP", "counted round the rim", 0),
        flute_w=L(2.6, "z 28 to 39, seen from the side", 0.4),
        flute_deep=photo(0.8, "TOP", "at the rim", 0.2),
        body_dia_bottom=L(18.4, "y 61.4 to 79.8"),
        body_dia_top=L(17.85, "z 39.9"),
        chamfer_h=L(1.1, "z 39.9 to 41.0", 0.2),
    ),
    look=dict(type="encoder", style="encoder fluted metal_top", cap_color="#c8c8c6", ribs=12),
    profile=dict(
        kind="solids",
        c="photo",
        src="LEFT+TOP",
        tol=0.2,
        base="top face; the knob runs on into its dish",
        solids=[dict(rz=[[0, 0], [9.25, 0], [8.95, 12.9], [7.6, 14.1], [0, 14.1]])]
        + [
            dict(
                cut=True,
                cyl=[2.7, 14.2],
                at=[round(9.75 * math.sin(math.radians(30 * i)), 3), round(-9.75 * math.cos(math.radians(30 * i)), 3), -1],
            )
            for i in range(12)
        ],
    ),
    material="plastic with a metal coat (est)",
    colour="#b4b4b2",
    finish="silver, satin sides, circular hairlines on the flat top",
    maker_part="100-SN-3010A",
    motion=dict(kind="rotate", axis="z", range_deg=360, pushes=True),
    detail=["12 rounded flutes; bevel round the flat top.", "The top shines in rays (circular hairlines)."],
    refs=[
        ("LEFT", "side"),
        ("TOP", "flutes and top"),
        ("M4", "plan"),
        ("RANG", "in its dish"),
        ("RBRO", "real unit"),
        ("S1", "number 4"),
    ],
    build=["Revolve the outline.", "Cut 12 flutes.", "Circular hairlines on the top."],
    unknown=["length below the panel"],
)
P.part(
    "knob_dish",
    "Dish round the browse knob",
    "ring",
    dict(dia=F(70).dia, h=est(2.6, "sloped dark wall", 1.2), inner_dia=F(71).dia),
    dims=dict(opening_dia=F(70).dia, step_dia=F(72).dia),
    profile=dict(
        kind="solids",
        c="drw",
        src="M4+TOP",
        tol=0.4,
        base="2.6 below the panel",
        solids=[
            dict(rz=[[10.3, 0], [12.28, 0], [12.28, 2.55], [11.9, 2.6], [11.4, 2.3], [10.5, 0.3], [10.3, 0]]),
            dict(cyl=[20.7, 0.3], at=[0, 0, 0], colour="#060606"),
            dict(cyl=[17.4, 2.58], at=[0, 0, 0], colour="#8c8c8a"),
        ],
    ),
    look=dict(type="ring"),
    material="plastic, part of the case (est)",
    colour="#1c1c1d",
    finish="gloss",
    refs=[("TOP", "shine on the sloped wall"), ("M4", "three circles"), ("RANG", "real unit")],
    build=["Ring with a sloped inner wall round the knob."],
    unknown=["depth"],
)
CAPX = [[-7.55, 0], [7.55, 0], [6.85, 9.15], [-6.85, 9.15]]
P.part(
    "fader_cap",
    "SAMPLER VOL cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(15.1, "M4", "x 156.65 to 171.8", 0.15),
            d=L(8.3, "y 151.9 to 160.1; 8.5 in the drawing", 0.2),
            h=L(11.2, "top at z 38.1"),
            color="#1a1a1b",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    dims=dict(
        lower_edge_h=L(2.05, "lower edge at z 28.95"),
        top_w=photo(13.6, "TOP", "flat top", 0.3),
        top_d=L(5.65, "y 153.2 to 158.85"),
        line_w=L(1.05, "white line", 0.1),
        stem_w=est(2.0, "plate in the slot of 2.5", 0.4),
    ),
    look=dict(type="channel_fader", style="tall", cap_color="#1a1a1b"),
    profile=dict(
        kind="solids",
        c="photo",
        src="LEFT+TOP+M4",
        tol=0.25,
        base="panel",
        solids=[
            dict(
                pts=[[x, z + 2.05] for x, z in CAPX],
                d=8.3,
                within=dict(inset=[[0, 2.05], [1.2, 10.9], [1.45, 11.2]], w=17.0, d=8.3, r=0.8),
            ),
            dict(pts=[[x * 1.02, z + (2.05 if z == 0 else 2.12)] for x, z in CAPX], d=1.05, colour="#f2f2f2"),
            dict(box=[8.0, 2.0, 4], at=[0, 0, -1.8], colour="#101011"),
        ],
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, white line",
    maker_part="100-SN-3083",
    motion=dict(kind="slide", axis="y", travel_mm=drw(20.0, "M4", "between the outer lines of the scale", 0.3)),
    detail=[
        "Both long sides lean in and are hollow by about 0.3 mm (seen from above).",
        "The white line runs over the top and down both narrow ends and stands out by a hair.",
        "The cap floats 2 mm above the panel on a flat stem.",
    ],
    refs=[
        ("LEFT", "from its narrow end"),
        ("CFAD", "from above, close"),
        ("RANG", "at an angle, real unit"),
        ("M4", "plan"),
        ("S1", "number 16"),
    ],
    build=["Wedge from the front outline and the side outline.", "White line 1.05 mm wide."],
)

# ---- left end ------------------------------------------------------------------------------------------------------------
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=L(12.1, "steel shell, y 14.5 to 26.6"),
        hgt=L(10.8, "steel shell, z 10.6 to 21.4"),
        recess=est(1.5, "shell ends level with the floor of its well", 0.8),
    ),
    dims=dict(
        plug_w=L(8.7, "orange insert, y 16.1 to 24.9"),
        plug_h=L(7.8, "z 12.5 to 20.3"),
        plug_corner=L(1.6, "cut upper corners"),
        tongue_w=L(5.5, "y 17.8 to 23.3"),
        tongue_h=L(3.3, "z 14.6 to 17.9"),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="LEFT",
        tol=0.12,
        base="outer face of the end wall",
        solids=[
            dict(
                xy=rr(12.1, 10.8, 0.3),
                holes=[[[-4.35, 3.7], [4.35, 3.7], [4.35, -2.6], [2.75, -4.1], [-2.75, -4.1], [-4.35, -2.6]]],
                h=9.0,
                at=[0, 0, -10.5],
                colour="#b9b9b6",
                metal=True,
            ),
            dict(box=[11.6, 10.4, 0.4], at=[0, 0, -10.5], colour="#d56a00"),
            dict(box=[5.5, 3.3, 7.5], at=[0, 0, -10.3], colour="#f08a10"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="steel shell, orange insert",
    colour="#b9b9b6",
    finish="nickel",
    refs=[("LEFT", "socket straight on"), ("UEND", "on a used unit"), ("S1", "on the main board, number 1")],
    build=["Shell with cut upper corners, orange tongue in the middle."],
    unknown=["depth"],
    detail=["Orange on the maker picture, red on the photo of a used unit."],
)
P.part(
    "kensington_slot",
    "Security slot",
    "socket",
    dict(w=L(3.2, "y 39.55 to 42.75"), hgt=L(7.15, "z 12.2 to 19.35"), recess=est(4, "usual depth of such a slot", 1.5)),
    profile=dict(
        kind="solids",
        c="photo",
        src="LEFT",
        tol=0.1,
        solids=[
            dict(xy=rr(3.4, 7.35, 0.5), holes=[rr(3.2, 7.15, 0.45)], h=1.0, at=[0, 0, -1.6], colour="#1a1a1b"),
            dict(box=[3.1, 7.0, 0.2], at=[0, 0, -4.4], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="kensington"),
    standard="std: security slot 3 x 7 mm",
    material="opening in the wall",
    colour="#141415",
    finish="matt",
    refs=[("LEFT", "straight on"), ("UEND", "on a used unit")],
    build=["Slot with round corners."],
    unknown=["depth"],
)
P.part(
    "dimmer_switch",
    "DIMMER MODE switch, slides between ON and OFF",
    "switch",
    dict(w=L(8.3, "dark window, y 57.5 to 65.8"), hgt=L(5.5, "window, z 12.9 to 18.4"), recess=est(1.6, "lies in its well", 0.8)),
    dims=dict(knob_w=L(2.65, "y 61.3 to 63.95"), knob_h=L(3.1, "z 14.1 to 17.2"), throw=est(2.5, "room left in the window", 1)),
    look=dict(type="switch", style="slide_horizontal", positions=2),
    profile=dict(
        kind="solids",
        c="photo",
        src="LEFT",
        tol=0.2,
        base="outer face of the end wall",
        solids=[
            dict(box=[8.2, 5.4, 0.3], at=[0, 0, -3.8], colour="#070708"),
            dict(box=[2.65, 3.1, 2.4], at=[0.95, 0, -3.6], colour="#2e2e30"),
            *[dict(cut=True, box=[0.25, 4, 0.6], at=[0.95 + i * 0.55, 0, -1.4]) for i in (-1.5, -0.5, 0.5, 1.5)],
        ],
    ),
    material="plastic",
    colour="#2e2e30",
    finish="satin, fine ribs",
    motion=dict(kind="slide", axis="y", positions=["ON", "OFF"]),
    refs=[("LEFT", "straight on"), ("UEND", "on a used unit")],
    build=["Small ribbed slider in a dark window."],
)

# ---- places --------------------------------------------------------------------------------------------------------------
P.place("chassis", "case", HW, HD, FOOT)
P.place("base", "base", HW, HD, FOOT, parent="case")
P.place("top_cover", "top_cover", F(1).x, F(1).y, H - 1.5, parent="case")
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot_mid" if i == 4 else ("foot", "foot_mirrored", "foot_mirrored", "foot")[i],
        f"foot_{i + 1}",
        und(x, "middle of the dotted place, left and right averaged", 1.0),
        L(y, "middle of the foot"),
        L(0.3, "the middle foot ends above the desk", 0.15) if i == 4 else 0,
        parent="base",
        **(dict(rot=180) if i in (2, 3) else {}),
    )
for i, (x, y) in enumerate(
    (
        (10.4, 7.4),
        (106.0, 7.5),
        (222.5, 7.5),
        (317.9, 7.4),
        (73.7, 100.9),
        (254.9, 100.8),
        (9.6, 171.9),
        (106.1, 171.9),
        (222.6, 171.9),
        (319.1, 171.9),
    )
):
    P.place(
        "screw_top",
        f"screw_top_{i + 1}",
        photo(x, "TOP", "middle of the head", 0.3),
        photo(y, "TOP", "middle of the head", 0.3),
        H - 0.45,
        rot=(31 * i) % 90,
        parent="top_cover",
        face="top",
    )
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "screw_bottom",
        f"screw_bottom_{i + 1}",
        und(x, "boss in the tray", 2),
        und(y, "boss in the tray", 2),
        est(3.6, "the head lies in a well", 1),
        rot=(23 * i) % 90,
        parent="base",
        face="bottom",
    )
P.place(
    "rating_label",
    "rating_label",
    und(38.5, "middle of its field", 2),
    photo(142.5, "UU", "15.7 mm in front of the foot", 2),
    FOOT + 0.45,
    parent="base",
    face="bottom",
)
MODES, SECOND = ("HOT CUE", "ROLL", "SLICER", "SAMPLER"), ("HOT LOOP", "AUTO LOOP", "MANUAL LOOP", "VELOCITY")
DECK = {
    "left": dict(
        fx=(272, 349, 426),
        beats=550,
        on=(492, 506, 520, 534),
        sync=627,
        slip=(677, 678),
        param=(694, 695),
        loop=632,
        mode=(760, 781, 802, 827),
        pads=((849, 855, 877, 908), (851, 857, 879, 901)),
        pair=(674, 691),
    ),
    "right": dict(
        fx=(1224, 1301, 1378),
        beats=1502,
        on=(1444, 1458, 1472, 1486),
        sync=928,
        slip=(978, 979),
        param=(995, 996),
        loop=933,
        mode=(1046, 1067, 1088, 1113),
        pads=((1135, 1141, 1163, 1194), (1137, 1143, 1165, 1187)),
        pair=(975, 992),
    ),
}
for n, (s, d) in enumerate(DECK.items(), 1):
    S = f"deck_{s}"
    X = f"fx{n}"
    for i, f in enumerate(d["fx"]):
        P.put(
            "knob_fx",
            f"{X}.param{i + 1}",
            F(f),
            X,
            f"FX{n} parameter {i + 1}",
            label=str(i + 1),
            group_label=f"FX{n}",
            manual_ref=f"effect {i + 1}",
            scale=dict(dots=6, r_mm=11.4),
        )
    P.put(
        "knob_beats",
        f"{X}.beats",
        F(d["beats"]),
        X,
        f"FX{n} beats",
        label="BEATS",
        manual_ref="effect 4",
        scale=dict(dots=8, r_mm=11.4),
    )
    for i, f in enumerate(d["on"]):
        P.put(
            "key_fx",
            f"{X}.on{i + 1}" if i < 3 else f"{X}.tap",
            F(f),
            X,
            f"FX{n} on {i + 1}" if i < 3 else f"FX{n} tap",
            label="ON" if i < 3 else "TAP",
            sublabel="FX SELECT" if i < 3 else "FX MODE",
            manual_ref=f"effect {10 - i}",
        )
    P.put("key_sync", f"{S}.sync", F(d["sync"]), S, "Sync", cap_text="SYNC", sublabel="OFF", manual_ref="deck 1")
    P.put("key_slip", f"{S}.slip", F(d["slip"][0]), S, "Slip", cap_icon="bar", label="SLIP", sublabel="REL.", manual_ref="deck 2")
    P.put(
        "key_slip",
        f"{S}.censor",
        F(d["slip"][1]),
        S,
        "Censor",
        cap_icon="bar",
        label="CENSOR",
        sublabel="INT.",
        manual_ref="deck 3",
    )
    P.put(
        "key_param",
        f"{S}.param_minus",
        F(d["param"][0]),
        S,
        "Parameter back",
        cap_icon="triangle left",
        group_label="PARAM.1",
        sublabel="PARAM.2",
        manual_ref="deck 4",
    )
    P.put(
        "key_param",
        f"{S}.param_plus",
        F(d["param"][1]),
        S,
        "Parameter on",
        cap_icon="triangle right",
        group_label="PARAM.1",
        sublabel="PARAM.2",
        manual_ref="deck 4",
    )
    for f, nm in zip(d["pair"], ("slip", "param")):
        P.place("key_bridge", f"{S}.{nm}_bridge", F(f).x, F(f).y, H - 1.2)
    P.place("ring_loop", f"{S}.auto_loop_ring", F(d["loop"]).x, F(d["loop"]).y, H - 1.3)
    P.put(
        "knob_loop",
        f"{S}.auto_loop",
        F(d["loop"]),
        S,
        "Auto loop, turn and push",
        label="AUTO LOOP",
        sublabel="PUSH VIDEO",
        manual_ref="deck 5",
    )
    for i, f in enumerate(d["mode"]):
        P.put(
            "key_mode",
            f'{S}.mode_{MODES[i].lower().replace(" ", "_")}',
            F(f),
            S,
            f"{MODES[i].capitalize()} mode",
            cap_text=MODES[i],
            sublabel=SECOND[i],
            manual_ref=f"deck {(11, 10, 7, 6)[i]}",
        )
    for r_, row in enumerate(d["pads"]):
        for c, f in enumerate(row):
            P.put(
                "pad",
                f"{S}.pad{r_ * 4 + c + 1}",
                F(f),
                S,
                f"Pad {r_ * 4 + c + 1}",
                label=(("", "LOOP ACTIVE", "SAVE", "SLOT ▲"), ("IN", "OUT", "RELOOP/EXIT", "SLOT ▼"))[r_][c] or None,
                manual_ref="deck 9",
            )
C = "browser"
for f, i, t in (
    (11, "assign_1_deck1", "1"),
    (14, "assign_2_deck1", "1"),
    (10, "assign_1_deck2", "2"),
    (13, "assign_2_deck2", "2"),
):
    P.put(
        "key_small",
        f"fx_assign.{i}",
        F(f),
        "fx_assign",
        f"FX{i[7]} to deck {t}",
        cap_text=t,
        group_label="FX ASSIGN",
        manual_ref="effect 5" if t == "1" else "effect 6",
    )
for f, i, t in (
    (1578, "lamp_1_deck3", "3"),
    (1580, "lamp_2_deck3", "3"),
    (1582, "lamp_1_deck4", "4"),
    (1584, "lamp_2_deck4", "4"),
):
    P.put("led", f"fx_assign.{i}", F(f), "fx_assign", f"FX{i[5]} on deck {t}", type="led", z_base=H - 0.25)
P.put(
    "key_deck",
    "browser.deck3",
    F(12),
    C,
    "Deck 3",
    cap_text="3",
    group_label="DECK",
    sublabel="PANEL SELECT",
    manual_ref="browser",
)
P.put(
    "key_deck",
    "browser.deck4",
    F(9),
    C,
    "Deck 4",
    cap_text="4",
    group_label="DECK",
    sublabel="PANEL SELECT",
    manual_ref="browser",
)
P.place("knob_dish", "browser.knob_dish", F(70).x, F(70).y, H - 2.6)
P.put("browse_knob", "browser.browse", F(101), C, "Browse, turn and push", manual_ref="browser")
P.put("key_plain", "browser.back", F(121), C, "Back / utility", label="BACK UTILITY", sublabel="VIEW")
P.put("key_plain", "browser.load_prepare", F(124), C, "Load prepare", label="LOAD PREPARE", sublabel="AREA")
P.put("key_load", "browser.load_left", F(123), C, "Load left", cap_text="LOAD")
P.put("key_load", "browser.load_right", F(119), C, "Load right", cap_text="LOAD")
P.put("key_shift", "browser.shift", F(122), C, "Shift", cap_text="SHIFT")
q = F(120)
P.put(
    "fader_cap",
    "browser.sampler_vol",
    q,
    C,
    "Sampler volume",
    type="channel_fader",
    orientation="vertical",
    label="SAMPLER VOL",
    slot=dict(x=q.x, y0=drw(142.94, "M4", "F120", 0.15), y1=drw(168.96, "M4", "F120", 0.15), w=q.w),
    manual_ref="deck 8",
)
P.put(
    "usb_b",
    "left.usb",
    (L(USB[0], "middle of the shell"), L(USB[1], "middle of the shell")),
    "left",
    "USB",
    face="left",
    label="USB",
)
P.put(
    "kensington_slot",
    "left.lock",
    (L(LOCK[0], "middle of the slot"), L(LOCK[1], "middle of the slot")),
    "left",
    "Security slot",
    face="left",
)
P.put(
    "dimmer_switch",
    "left.dimmer",
    (L(DIM[0], "middle of the window"), L(DIM[1], "middle of the window")),
    "left",
    "Dimmer mode",
    face="left",
    label="DIMMER MODE",
    sublabel="ON / OFF",
)


# ---- printing ------------------------------------------------------------------------------------------------------------
def say(t, x0, y0, x1, y1, **k):
    P.text(t, T.box(x0 - 0.3, y0 - 0.3, x1 + 0.3, y1 + 0.3), color=k.pop("color", WHITE), **k)


R2 = lambda *v: [round(float(a), 2) for a in v]


def pic(t, x0, y0, x1, y1, **k):
    P.text(t, R2(x0 + 0.2, y0 + 0.28, x1 + 0.2, y1 + 0.28), "TOP", color=k.pop("color", WHITE), **k)


def tag(f, color=TAG):
    P.print("printed_box", F(f).rect, "M4", color=color, corner_r=0.2, note="light field")


def tri(x0, y0, x1, y1, way, color, **k):
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    P.print(
        "printed_icon",
        R2(x0, y0, x1, y1),
        "M4",
        icon=f"triangle {way}",
        outline=[
            R2(*v)
            for v in dict(
                left=[[x1, y0], [x1, y1], [x0, ym]],
                right=[[x0, y0], [x0, y1], [x1, ym]],
                up=[[x0, y1], [x1, y1], [xm, y0]],
                down=[[x0, y0], [x1, y0], [xm, y1]],
            )[way]
        ],
        color=color,
        **k,
    )


def line(x0, y0, x1, y1, mm, color, src="M4", **k):
    P.print(
        "printed_line",
        R2(min(x0, x1) - mm / 2, min(y0, y1) - mm / 2, max(x0, x1) + mm / 2, max(y0, y1) + mm / 2),
        src,
        points=[R2(x0, y0), R2(x1, y1)],
        line_mm=mm,
        color=color,
        **k,
    )


PINK, SKY = "#ff7a88", "#7cc8ff"
for n, o in ((1, 0.0), (2, 180.1)):
    S, d, L1, X = ("deck_left", "deck_right")[n - 1], DECK[("left", "right")[n - 1]], DECK["left"], f"fx{n}"
    say(f"FX{n}", 71.3 + o, 5.9, 77.3 + o + 0.3, 8.8)
    a, b = ((609, 608), (1572, 1573))[n - 1]
    for f in (a, b):
        line(F(f).x - 2.5, F(f).y, F(f).x + 2.5, F(f).y, 0.4, RED)
    for i in range(3):
        k = F(d["fx"][i])
        x, y = float(k.x), float(k.y)
        g = 1.6
        P.print(
            "printed_arc",
            R2(x - 11.6, y - 11.6, x + 11.6, y + 11.6),
            "M4",
            centre=R2(x, y),
            r_outer=11.6,
            arcs=[
                dict(a0=a0, a1=a1, w0=0.55, w1=0.55)
                for a0, a1 in ((-150, -91.6), (-88.4, -46.6), (-43.4, -1.6), (1.6, 43.4), (46.6, 88.4), (91.6, 150))
            ],
            color=WHITE,
            note="six strokes round the knob",
        )
        P.print(
            "printed_arc",
            R2(x - 10.5, y - 10.5, x + 10.5, y + 10.5),
            "M4",
            centre=R2(x, y),
            r_outer=10.5,
            arcs=[dict(a0=-150, a1=150, w0=3.6, w1=3.6)],
            color="#8f8f8e",
            note="grey field under the knob",
        )
        P.print(
            "printed_dots",
            R2(x - 7.5, y + 11.3, x + 7.5, y + 12.8),
            "M4",
            points=[R2(x - 6.88, y + 11.86), R2(x + 6.88, y + 11.86)],
            dot_mm=1.6,
            color="#b9b9b7",
        )
        w = ((36.4, 38.9), (68.4, 71.2), (100.5, 103.3))[i]
        say(str(i + 1), w[0] + o, 35.3, w[1] + o, 39.1)
        k = f"{X}.on{i + 1}"
        e = 32.03 * i + o
        say("ON", 16.0 + e, 43.2, 20.9 + e, 46.0, color="#1b0c0e", on=k)
        say("FX", 33.6 + e, 44.1, 37.4 + e, 46.5, color=PINK, on=k)
        say("SELECT", 26.7 + e, 47.0, 37.5 + e, 49.5, color=PINK, on=k)
        x0 = float(F(d["on"][i]).x)
        line(x0 + 13.55, 46.6, x0 + 18.5, 46.6, 0.5, RED, note="joins the FX keys")
    k = F(d["beats"])
    x, y = float(k.x), float(k.y)
    P.print(
        "printed_arc",
        R2(x - 11.6, y - 11.6, x + 11.6, y + 11.6),
        "M4",
        centre=R2(x, y),
        r_outer=11.6,
        arcs=[dict(a0=45 * i + 1.6, a1=45 * i + 43.4, w0=0.55, w1=0.55) for i in range(8)],
        color=WHITE,
        note="eight strokes round the knob",
    )
    P.print(
        "printed_arc",
        R2(x - 10.5, y - 10.5, x + 10.5, y + 10.5),
        "M4",
        centre=R2(x, y),
        r_outer=10.5,
        arcs=[dict(a0=0, a1=360, w0=3.6, w1=3.6)],
        color="#8f8f8e",
        note="grey field under the knob",
    )
    say("BEATS", 121.9 + o, 35.8, 135.3 + o, 39.1)
    say("TAP", 111.1 + o, 43.2, 117.8 + o, 46.0, color="#1b0c0e", on=f"{X}.tap")
    say("FX", 129.7 + o, 44.1, 133.5 + o, 46.5, color=PINK, on=f"{X}.tap")
    say("MODE", 125.2 + o, 47.0, 133.6 + o, 49.5, color=PINK, on=f"{X}.tap")
    # dotted field: rows 0.713 mm apart, every second one moved by half a step; places under keys, words and tags left out
    dx0, keep = 12.0 + o, []
    holes = [
        (float(F(q_).x), float(F(q_).y), float(F(q_).w) / 2 + 0.3, float(F(q_).h) / 2 + 0.3, rnd)
        for q_, rnd in (
            [(d["sync"], 1), (d["loop"], 1), (d["pair"][0], 0), (d["pair"][1], 0)]
            + [((672, 973), 0), ((673, 974), 0), ((688, 989), 0), ((707, 1585), 0)]
        )
        for q_ in [q_ if isinstance(q_, int) else q_[n - 1]]
    ]
    for j in range(42):
        yy = 56.25 + 0.713 * j
        for i in range(87):
            xx = dx0 + 1.43 * i + (0.715 if j % 2 else 0)
            if xx > 136.0 + o or any(
                (math.hypot(xx - hx, yy - hy) < hw + 0.3) if rd else (abs(xx - hx) < hw and abs(yy - hy) < hh)
                for hx, hy, hw, hh, rd in holes
            ):
                continue
            keep.append(R2(xx, yy))
    P.print(
        "printed_dots",
        R2(dx0 - 0.2, 56.0, 135.9 + o, 86.0),
        "TOP",
        points=keep,
        dot_mm=0.42,
        color="#8d8d8c",
        note="field of fine dots, 1.43 mm apart in a row, rows 0.713 mm apart and moved by half a step",
    )
    k = F(d["sync"])
    P.print(
        "printed_arc",
        R2(k.x - 10.5, k.y - 10.5, k.x + 10.5, k.y + 10.5),
        "M4",
        centre=R2(k.x, k.y),
        r_outer=10.5,
        arcs=[dict(a0=0, a1=360, w0=0.6, w1=0.6)],
        color=RED,
        note="red ring round SYNC",
    )
    say("SYNC", 21.5 + o, 67.5, 30.3 + o, 70.4, on=f"{S}.sync")
    P.print("printed_box", F((925, 1211)[n - 1]).rect, "M4", color=WHITE, corner_r=0.2, on=f"{S}.sync", note="light field")
    say("OFF", 23.9 + o, 71.9, 28.0 + o, 73.4, color=INK, on=f"{S}.sync")
    say("SLIP", 46.6 + o, 62.8, 53.7 + o, 65.5)
    say("CENSOR", 59.0 + o, 62.8, 72.3 + o, 65.5)
    say("PARAM.1", 83.2 + o, 62.8, 97.0 + o, 65.5)
    pic("AUTO LOOP", 112.5 + o - 0.1, 57.9, 131.05 + o - 0.1, 60.5)
    for f in ((672, 673, 688, 707, 759, 780, 848, 826), (973, 974, 989, 1585, 1045, 1066, 1134, 1112))[n - 1]:
        tag(f)
    say("REL.", 47.0 + o, 76.6, 53.4 + o, 79.0, color=INK)
    say("INT.", 63.4 + o, 76.6, 69.2 + o, 79.0, color=INK)
    say("PARAM.2", 84.0 + o, 76.6, 96.7 + o, 79.0, color=INK)
    (
        say("PUSH", 114.4 + o, 81.2, 121.5 + o, 83.2, color=INK)
        if n == 1
        else P.text("PUSH", R2(114.4 + o, 81.2, 121.5 + o, 83.2), "TOP", color=INK)
    )
    say("VIDEO", 122.1 + o, 80.8, 132.1 + o, 83.4, color=INK)
    P.print(
        "printed_arc",
        R2(111.7 + o, 81.15, 113.7 + o, 83.15),
        "M4",
        centre=R2(112.7 + o, 82.15),
        r_outer=1.0,
        arcs=[dict(a0=0, a1=360, w0=0.28, w1=0.28)],
        color=INK,
    )
    for k, f in zip(("slip", "censor"), ((670, 671), (971, 972))[n - 1]):
        q = F(f)
        line(q.x - 1.4, q.y, q.x + 1.4, q.y, 0.75, PINK, on=f"{S}.{k}")
    tri(80.3 + o, 69.5, 83.1 + o, 71.8, "left", PINK, on=f"{S}.param_minus")
    tri(97.0 + o, 69.5, 99.8 + o, 71.8, "right", PINK, on=f"{S}.param_plus")
    for t, a, b in zip(MODES, (18.4, 54.1, 84.1, 114.5), (32.6, 62.8, 95.7, 129.8)):
        say(t, a + o, 92.8, b + o, 95.6, color=SKY, on=f'{S}.mode_{t.lower().replace(" ", "_")}')
    for t, a, b in zip(SECOND, (18.8, 50.2, 82.2, 114.9), (33.3, 66.9, 102.8, 129.0)):
        say(t, a + o, 99.5, b + o, 101.9, color=INK)
    P.print(
        "printed_box",
        R2(77.9 + o, 99.9, 80.3 + o, 102.15),
        "M4",
        color=TAG,
        corner_r=0.1,
        note="small sign: a field with a bar over it",
    )
    line(77.9 + o, 99.3, 80.3 + o, 99.3, 0.35, TAG)
    for t, a, y, b in (
        ("LOOP ACTIVE", 44.5, 105.8, 62.8),
        ("SAVE", 76.5, 105.8, 83.9),
        ("SLOT", 108.5, 105.8, 116.0),
        ("IN", 12.5, 137.8, 15.6),
        ("OUT", 44.5, 137.8, 50.6),
        ("RELOOP/EXIT", 76.5, 137.8, 95.7),
        ("SLOT", 108.5, 137.8, 116.0),
    ):
        say(t, a + o, y, b + o, y + 2.3, color="#c4c4c2")
    tri(116.4 + o, 105.9, 118.2 + o, 107.9, "up", "#c4c4c2")
    tri(116.4 + o, 137.9, 118.2 + o, 139.9, "down", "#c4c4c2")
for x in (141.9, 186.34):
    line(x, 8.0, x, 168.1, 0.4, "#b4b4b2")
say("FX ASSIGN", 155.7, 6.9, 172.2, 9.5)
[line(F(f).x - 2.75, F(f).y, F(f).x + 2.75, F(f).y, 0.4, RED) for f in (21, 22)]
say("DECK", 161.2, 13.6, 167.0, 16.1, color="#c4c4c2")
say("DECK", 161.2, 28.7, 167.0, 31.2, color="#c4c4c2")
say("3", 163.1, 20.8, 165.1, 23.1, color="#c4c4c2")
pic("4", 163.0, 35.3, 164.6, 37.4, color="#c4c4c2")
for a, x in (("1", 154.62), ("2", 173.63)):
    say("1", x - 1.2, 13.4, x + 1.0, 16.2, color=PINK, on=f"fx_assign.assign_{a}_deck1")
    say("2", x - 1.2, 28.5, x + 1.2, 31.3, color=PINK, on=f"fx_assign.assign_{a}_deck2")
for f in (1577, 1579, 1581, 1583, 6, 105, 106):
    tag(f)
say("3", 153.5, 47.2, 155.8, 50.0, color="#d8f27a", on="browser.deck3")
say("4", 172.5, 47.2, 174.9, 50.0, color="#d8f27a", on="browser.deck4")
pic("DECK", 159.85, 40.95, 168.35, 43.2)
line(149.6, 42.3, 158.5, 42.3, 0.4, "#c4c4c2", "TOP")
line(170.0, 42.3, 178.8, 42.3, 0.4, "#c4c4c2", "TOP")
say("PANEL SELECT", 154.3, 54.1, 173.9, 56.4, color=INK)
tri(150.3, 54.4, 152.2, 56.0, "left", INK)
tri(175.9, 54.4, 177.8, 56.0, "right", INK)
P.print(
    "printed_dots", R2(148.2, 84.5, 149.3, 85.6), "TOP", points=[[148.75, 85.05]], dot_mm=0.95, color=WHITE, note="short press"
)
line(147.5, 88.15, 149.8, 88.15, 0.75, WHITE, "TOP", note="long press")
pic("BACK", 150.3, 83.75, 158.2, 85.95)
pic("UTILITY", 150.4, 86.75, 161.0, 88.95)
pic("LOAD", 169.5, 83.75, 177.25, 85.95)
pic("PREPARE", 166.9, 86.75, 180.0, 88.95)
say("VIEW", 150.9, 99.5, 158.4, 101.9, color=INK)
say("AREA", 169.8, 99.5, 177.4, 101.9, color=INK)
say("LOAD", 150.8, 107.9, 158.6, 110.4, color=PINK, on="browser.load_left")
say("LOAD", 169.8, 107.9, 177.6, 110.4, color=PINK, on="browser.load_right")
P.print(
    "printed_box",
    R2(150.75, 120.75, 177.5, 124.25),
    "TOP",
    color="#e6e6e4",
    corner_r=0.1,
    on="browser.shift",
    note="white field on the SHIFT key",
)
say("SHIFT", 159.6, 121.1, 168.6, 123.8, color=INK, on="browser.shift")
P.brand([146.9, 129.3, 182.3, 134.8], "TOP", "maker logo above the fader")
pic("SAMPLER VOL", 153.8, 139.3, 174.2, 141.35)
for y, m, c in ((145.95, 0.8, WHITE), (150.96, 0.45, RED), (155.96, 0.45, RED), (160.96, 0.45, RED), (165.97, 0.8, WHITE)):
    line(153.35, y, 162.7, y, m, c, note="scale line, left of the slot")
    line(165.5, y, 174.9, y, m, c, note="scale line, right of the slot")
say("DJ CONTROLLER", 258.0, 171.8, 284.1, 174.4)
P.brand([288.9, 169.8, 312.8, 174.5], "M4", "product name: write the neutral name of your model here")
# left end: rect is y0, z0, y1, z1
e = dict(face="left", color="#e4e4e2")
P.text("USB", [20.85, 7.5, 26.4, 9.5], "LEFT", **e)
P.text("DIMMER MODE", [51.75, 20.0, 71.85, 22.0], "LEFT", **e)
P.text("ON", [55.2, 7.5, 59.1, 9.5], "LEFT", **e)
P.text("OFF", [64.45, 7.5, 69.65, 9.5], "LEFT", **e)
P.print("printed_dots", [60.1, 7.9, 63.2, 9.1], "LEFT", points=[[60.7, 8.5], [62.65, 8.5]], dot_mm=0.95, **e)
P.print("printed_dots", [13.95, 7.9, 15.1, 9.1], "LEFT", points=[[14.5, 8.5]], dot_mm=1.05, note="USB sign: round end", **e)
P.print(
    "printed_line", [14.5, 8.4, 18.9, 8.65], "LEFT", points=[[14.5, 8.5], [18.9, 8.5]], line_mm=0.25, note="USB sign: stem", **e
)
P.print("printed_icon", [18.6, 8.1, 19.4, 8.9], "LEFT", icon="arrow head", outline=[[18.6, 8.1], [18.6, 8.9], [19.4, 8.5]], **e)
P.print(
    "printed_line",
    [15.3, 8.5, 17.3, 9.4],
    "LEFT",
    points=[[15.3, 8.5], [16.2, 9.4], [17.3, 9.4]],
    line_mm=0.25,
    note="USB sign: upper branch",
    **e,
)
P.print("printed_dots", [17.0, 9.0, 17.8, 9.8], "LEFT", points=[[17.4, 9.4]], dot_mm=0.6, **e)
P.print(
    "printed_line",
    [16.0, 7.6, 17.8, 8.5],
    "LEFT",
    points=[[16.0, 8.5], [16.9, 7.6], [17.8, 7.6]],
    line_mm=0.25,
    note="USB sign: lower branch",
    **e,
)
P.print("printed_fill", [17.6, 7.35, 18.2, 7.95], "LEFT", **e)
P.print("printed_fill", [39.8, 7.55, 42.45, 9.8], "LEFT", note="body of a padlock sign", **e)
P.print(
    "printed_arc",
    [40.15, 9.5, 42.1, 11.2],
    "LEFT",
    centre=[41.13, 10.15],
    r_outer=0.98,
    arcs=[dict(a0=-90, a1=90, w0=0.45, w1=0.45)],
    note="bow of the padlock sign",
    **e,
)
pass

# ---- underside print -----------------------------------------------------------------------------------------------------
BINK = "#8e8b86"
P.extra["bottom_panel"] = dict(
    reads="from below with the front edge down: x then falls to the right",
    coordinates="x and y as on the top",
    tol_mm=2.0,
    colour="grey",
    prints=[
        dict(kind="printed_text", text="[MAKER NAME]", rect=[21.2, 127.0, 52.0, 129.2], size_mm=2.0, color=BINK, src="UU"),
        dict(
            kind="printed_text",
            text="DESIGNED BY [maker] IN JAPAN",
            rect=[22.5, 130.2, 50.6, 132.0],
            size_mm=1.7,
            color=BINK,
            src="UU",
        ),
        dict(
            kind="printed_text",
            text="CONÇU PAR [maker] AU JAPON",
            rect=[22.6, 132.3, 50.3, 134.1],
            size_mm=1.7,
            color=BINK,
            src="UU",
        ),
    ],
    label_text=["MFD. month year", "SER.NO. ...", "bar code", "/letters of the country version"],
    unknown="the large field in the middle and the approval marks were not seen on a photo; the exploded view shows a small plate with a sign at x 153.5 to 174, y 136 to 156",
)

# ---- proof and words -----------------------------------------------------------------------------------------------------
P.gaps = [
    "Rear wall: no picture; the exploded view and the picture of the left end show it plain, leaning in like the front wall.",
    "Right end: seen at an angle on two pictures, plain. Radius of the round edges of both ends: read from their shine, 0.7 mm.",
    "Underside: one close photo shows one foot, one screw and the label field, another shows the left third at an angle. The rest of the tray (fields, screws, feet) comes from the exploded view, straightened to a plan, 1.5 mm; bottom pictures of the whole were looked for on three sites, none found.",
    "Height of the light ring round AUTO LOOP and depth of the dish round the browse knob: estimates.",
    "The outline of the FX and BEATS knobs is that of the DDJ-SX2 drawing: same maker part numbers in this unit's parts list, and the left picture agrees (skirt 16.0, top 19.95 above the panel).",
    "The cameras ANG and ANG2 hold to 0.07 mm on prints and keys, but nearly all marks lie within 1.5 mm of one plane: the tops of the outer FX knobs come out about 0.7 mm further in than on the picture. Knob heights are taken from the left picture, not from these cameras.",
    "Inside: exploded view only (board, pressure plates, ground plate); nothing of it was measured.",
]
P.brief = dict(
    summary="Small black pad controller, 328 x 179 mm: brushed metal panel level with a plastic rim, 16 square pads, eight tall FX knobs, keys with a lit rim round a dark field, a silver browse knob and one short fader in the middle.",
    start_from="chassis, base and top_cover, then the four rows of each deck",
    new_shapes=["key_fx", "key_sync", "ring_loop", "fader_cap", "base"],
)
P.play = [
    "HOT CUE, ROLL, SLICER, SAMPLER (SHIFT: HOT LOOP, AUTO LOOP, MANUAL LOOP, VELOCITY) choose what the eight pads of a deck do.",
    "FX knobs 1 to 3 set the effects, ON switches each, BEATS sets the time, TAP beats it in by hand.",
    "FX ASSIGN sends FX1 or FX2 to a deck; the small lamps show decks 3 and 4.",
    "DECK 3 and 4 change what both halves control.",
    "Browse knob: turn to move, press to open; LOAD puts the track on a deck.",
    "AUTO LOOP: turn for the length, press to start; SHIFT and press: video mode.",
    "SAMPLER VOL sets the level of all samples.",
]
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="straight-on maker picture, 7.3 px per mm")
for src, name in (("ANG", "ang"), ("ANG2", "ang2"), ("RANG", "rang")):
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(src, f"work/cam-{name}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
