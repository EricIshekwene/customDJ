"""Mixars Primo packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("mixars-primo", raw=os.environ.get("RAW", "/home/user/raw/mixars-primo"), kit=KIT)
M = "manual/primo-manual-en-fr-d-it-es.pdf"
P.source("M5", M, page=5, title="User manual p.4: top view drawing", tag="drw", tol=0.2)
P.source("M4F", M, page=4, title="User manual p.3: front view drawing", tag="drw", tol=0.2)
P.source("M4R", M, page=4, title="User manual p.3: rear view drawing", tag="drw", tol=0.2)
P.source("M6", M, page=6, title="User manual p.5: what the controls do")
P.source("SPEC", M, page=42, title="User manual p.41: specifications")
P.source("FLAT", "photo/sera_mixars-primo-top-down-flat-xl.jpg", title="Serato hardware page, straight-on top view, 1800 px")
P.source("HERO", "photo/mixars_primo_quer_veit-1.png", title="Maker picture, three-quarter view from the front left, 3000 px")
P.source("SERA", "photo/sera_mixars-primo-top-down-angle-xl.jpg", title="Serato hardware page, three-quarter view, 1800 px")
P.source(
    "RIGHT",
    "photo/wixstatic_5a8d79_4962cba49bad4b9fbb9805a275905e8e_mv2_d_1600_1200_s_2.jpg",
    title="Shop picture, three-quarter view from the front right, 1600 px",
)
P.source("FRONT", "photo/bonedo_07_Mixars_Primo.jpg", title="Test at bonedo.de: real unit, front at desk level, 2032 px")
P.source("REAR", "photo/bonedo_09_Mixars_Primo.jpg", title="Test at bonedo.de: real unit, rear and top from behind, 2032 px")
P.source("BACKV", "photo/mixars_mixars_primo_back_veit-1024x683.png", title="Maker picture, rear, 1024 px")
P.source("DECK", "photo/bonedo_12_Mixars_Primo.jpg", title="Test at bonedo.de: real unit, deck keys and pads from above, unlit")
P.source("MIXD", "photo/bonedo_13_Mixars_Primo.jpg", title="Test at bonedo.de: real unit, lower mixer from above, unlit")
P.source("MIXA", "photo/bonedo_14_Mixars_Primo.jpg", title="Test at bonedo.de: real unit, mixer knobs at an angle")
P.source("JOG", "photo/bonedo_15_Mixars_Primo.jpg", title="Test at bonedo.de: real unit, jog wheel at an angle")
P.source("LIT", "photo/bonedo_16_Mixars_Primo.jpg", title="Test at bonedo.de: real unit, deck lit in the dark")
P.source("LIT2", "photo/bonedo_17_Mixars_Primo.jpg", title="Test at bonedo.de: real unit, right deck lit in the dark")
P.source("PADS", "photo/mixars_primo-post.jpg", title="Maker post, lit pads close up")
P.source(
    "TEST",
    url="https://www.bonedo.de/artikel/mixars-primo-test/2/",
    title="Test at bonedo.de, page 2: materials, jog 150 mm, faders 45 and 100 mm",
    kind="page",
)
T, F, R = P.drawing("work/top.json", "M5"), P.drawing("work/front.json", "M4F"), P.drawing("work/rear.json", "M4R")

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(508.4, "SPEC"), drw(318.2, "M5", "outline at the foot of the walls, without sockets and knobs", 0.4)
H, FOOT = drw(46.8, "M4F+M4R", "top edge above the lowest line: 46.82 on the front, 46.80 on the rear drawing", 0.2), drw(
    1.8, "M4F+M4R", "1.75 front, 1.90 rear", 0.15
)
w, d, h0 = float(W), float(D), float(H)
DX, DM = 304.17 * 0.9966, 75.32 * 0.9966  # right deck, second mixer channel (drawing, 131 pairs and 10 pairs, spread 0.1)
RECESS = photo(
    3.9,
    "HERO+SERA+RIGHT",
    "printed words of the front matched in three solved pictures: panel 314.3 from the rear edge, case 318.2",
    0.4,
)
P.identity = dict(
    brand="Mixars",
    model="Primo",
    maker="Mixars",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=est(2017, "shown and sold from the turn of 2016 to 2017; the maker pictures are filed under January 2017", 1),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(20.4, "M5", "outer outline", 0.6),
    published=dict(
        width_mm=pub(508.4, "SPEC"),
        depth_mm=pub(330.7, "SPEC", "includes the rear sockets and the front knobs"),
        height_mm=pub(65.6, "SPEC", "desk to knob pointer"),
        weight_kg=pub(4.2, "SPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        wall_lean_mm=drw(1.0, "M4F+M5", "every wall leans in by 1.0 mm from the foot to the top edge", 0.3),
        overall_height_mm=drw(65.5, "M4F", "pointer of the FX knobs", 0.3),
    ),
    feet=dict(
        count=6,
        dia_mm=8,
        centres_mm=[[21.6, 22], [254.1, 22], [486.8, 22], [21.6, 296], [254.1, 296], [486.8, 296]],
        note="round rubber feet, three across at the front and at the rear; y is an estimate, as in assembly.json: how deep they stand is not shown anywhere",
    ),
    engine=dict(
        body_color="#141415",
        face_color="#161617",
        top_color="#19191b",
        legend_color="#dcdce2",
        top_roughness=0.45,
        top_metalness=0.6,
    ),
)
P.materials = [
    dict(
        part="top plate", material="aluminium", finish="black, brushed, hairlines run left to right", color="#19191b", src="TEST"
    ),
    dict(part="case", material="plastic", finish="fine matt texture", color="#161617", src="TEST"),
    dict(part="jog plate", material="metal", finish="black, spun, circular hairlines", color="#1c1b1e", src="JOG"),
]
P.specs = dict(
    power="USB more than 1 A, or DC 5 V 2 A adapter",
    audio="6 inputs, 12 outputs over USB",
    weight_kg=4.2,
    jog="touch top",
    pads="16 RGB",
    software="Serato DJ",
)
P.io = [
    dict(panel="rear", what="BOOTH out, 6.35 mm TRS", count=2),
    dict(panel="rear", what="MASTER out, XLR", count=2),
    dict(panel="rear", what="MASTER out, RCA pair", count=1),
    dict(panel="rear", what="phono/line in, RCA pair", count=2),
    dict(panel="rear", what="MIC in, combo XLR and 6.35 mm", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC in 5 V", count=1),
    dict(panel="rear", what="ground screw", count=1),
    dict(panel="front", what="AUX in, RCA pair", count=1),
    dict(panel="front", what="headphones, 6.35 mm and 3.5 mm", count=2),
]
P.check("overall depth: front knobs to ground screw, top drawing at the scale of the width", 323.9 + 6.6, 330.7, "SPEC", 0.5)
P.check("overall height, front drawing at the scale of the width", 65.5, 65.6, "SPEC", 0.5)
P.check("jog plate over the light ring", T["jog_plate"].dia, 130, "TEST", 1)
P.check("jog foot", T["jog"].dia, 150, "TEST", 4)
P.check("tempo travel: slot less cap", 108.2 * 0.9966 - 8, 100, "TEST", 2)
P.check("channel fader travel, scale from end to end", 45.3 * 0.9966, 45, "TEST", 2)


# ---- chassis pieces ------------------------------------------------------------------------------------------------------
def arch(x0, x1, top, r, low=-3.0, n=6):
    """field in a wall: open below, both upper corners round; x from the middle, height from the foot of the case"""
    c = [[x0, low], [x0, top - r]] + [
        [x0 + r - r * math.cos(a), top - r + r * math.sin(a)] for a in [math.pi / 2 * i / n for i in range(1, n + 1)]
    ]
    c += [[x1 - r + r * math.sin(a), top - r + r * math.cos(a)] for a in [math.pi / 2 * i / n for i in range(0, n + 1)]] + [
        [x1, low]
    ]
    return [[round(p[0], 2), round(p[1], 2)] for p in c]


f0 = float(FOOT)
hc = h0 - f0
rec = float(RECESS)
plx, ply, plr = (
    drw(503.2, "M5", "inner line of the top"),
    drw(311.7, "M5", "inner line of the top"),
    drw(17.3, "M5", "inner line of the top", 0.6),
)
OUT, INN = arch(40.2 - w / 2, 468.0 - w / 2, 36.8 - f0, 12.5), arch(43.3 - w / 2, 465.3 - w / 2, 33.8 - f0, 9.5)
wall = lambda q: [
    dict(pts=OUT, d=2 * rec / 3, at=[0, q * d / 2, 0], cut=True),
    dict(pts=arch(41.7 - w / 2, 466.7 - w / 2, 35.3 - f0, 11), d=4 * rec / 3, at=[0, q * d / 2, 0], cut=True),
    dict(pts=INN, d=2 * rec + 5, at=[0, q * d / 2, 0], cut=True),
]


def side(q):
    """end wall: a field 3.6 mm deep with a sloping edge, in it a hand grip, together 6.2 mm deep; both open below"""
    A = ((44.5, 270.0, 36.8, 12.5, 1.2), (48.0, 267.0, 35.3, 11, 2.4), (51.5, 264.0, 33.8, 9.5, 3.6), (75.0, 245.0, 28.0, 8, 6.2))
    return [
        dict(pts=arch(y0 - d / 2, y1 - d / 2, z - f0, r), d=2 * t, turn=90, at=[q * w / 2, 0, 0], cut=True)
        for y0, y1, z, r, t in A
    ]


P.part(
    "case_shell",
    "Case shell: four leaning walls with the rim",
    "chassis",
    dict(w=W, d=D, h=H - FOOT, corner_r=drw(20.4, "M5", "outer outline", 0.6)),
    dims=dict(
        pocket_w=plx,
        pocket_d=ply,
        pocket_depth=est(1.5, "as deep as the plate is thick", 0.5),
        bottom_opening_w=est(490, "behind the hand grips", 6),
        bottom_opening_d=est(300, "wall 3 mm, a ledge and the fields", 8),
        top_edge_w=drw(506.4, "M4F", "top edge"),
        top_edge_d=drw(316.2, "M5", "top edge line"),
        top_edge_corner_r=drw(19.4, "M5", "top edge line", 0.6),
        field_x0=drw(40.2, "M4F", "outer line of the front field"),
        field_x1=drw(468.0, "M4F", "outer line of the front field"),
        field_top_z=drw(36.8, "M4F", "outer line, above the desk"),
        field_inner_x0=drw(43.3, "M4F", "inner line"),
        field_inner_x1=drw(465.3, "M4F", "inner line"),
        field_inner_top_z=drw(33.8, "M4F", "inner line"),
        field_corner_r=drw(12.5, "M4F", "outer line", 1),
        field_depth=RECESS,
        side_field_y0=photo(47, "HERO+SERA+RIGHT", "outline of both ends in three solved pictures", 4),
        side_field_y1=photo(268, "HERO+SERA+RIGHT", "outline of both ends", 4),
        side_field_depth=photo(3.6, "HERO+SERA+RIGHT", "lower edge read as lying at the foot of the case", 0.8),
        grip_y0=photo(74, "HERO+SERA+RIGHT", "outline of both ends", 3),
        grip_y1=photo(244, "HERO+SERA+RIGHT", "outline of both ends", 4),
        grip_depth_total=photo(6.2, "HERO+SERA+RIGHT", "lower edge read as lying at the foot of the case", 1),
        side_field_top_z=est(36.8, "as at the front; no picture shows it", 6),
        grip_top_z=est(28, "no picture shows it", 8),
    ),
    profile=dict(
        kind="solids",
        what="rounded box with leaning walls; a shallow field with a sloping edge in the front, the rear and both ends, open below; a deeper hand grip in the field of each end; heights from the foot of the case",
        c="drw",
        src="M4F+M5",
        tol=0.4,
        solids=[dict(inset=[[0, 0], [0.95, hc - 0.6], [1.5, hc]], w=w, d=d, r=20.4)]
        + wall(1)
        + wall(-1)
        + side(1)
        + side(-1)
        + [
            dict(box=[503.2, 311.7, 6], r=17.3, at=[0, 0, hc - 1.5], cut=True),
            dict(box=[490, 300, hc + 10], r=13, at=[0, 0, -5], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="plastic",
    colour="#161617",
    finish="fine matt texture",
    detail=[
        "The four corners stand out; between them front, rear and both ends step in.",
        "Both ends: a field 220 mm long steps in 3.6 mm, in it a hand grip 170 mm long steps in 2.6 mm more.",
        "Front and rear: the step runs over a sloping edge 3 mm wide with round upper corners; a flat metal panel closes the opening.",
        "The rim stands 2.5 mm wide round the aluminium top plate.",
    ],
    refs=[
        ("M4F", "front outline and field"),
        ("M5", "outline from above with the steps"),
        ("REAR", "rear corners and field on a real unit"),
        ("FRONT", "front corners and field on a real unit"),
        ("HERO", "left end from above"),
    ],
    build=[
        "Rounded box, corner radius 20.4 mm, walls lean in 1 mm.",
        "Cut the pocket for the top plate.",
        "Cut the front and rear fields with their sloping edge and open the wall behind the panels.",
        "Cut the field in both ends.",
        "Open it from below.",
    ],
    unknown=[
        "how high the field and the grip in both ends go: no picture shows an end straight on",
        "wall thickness",
        "draft inside",
    ],
)
P.part(
    "top_cover",
    "Top cover: brushed aluminium plate",
    "plate",
    dict(w=plx, d=ply, h=est(1.5, "usual sheet for such a panel", 0.5), corner_r=plr),
    dims=dict(rim_to_case_edge=drw(2.1, "M5", "top edge line to inner line")),
    look=dict(type="plate"),
    material="aluminium",
    colour="#19191b",
    finish="black, brushed, hairlines run left to right, satin",
    detail=["Held by 41 black cross-head screws.", "All print is on this plate."],
    refs=[("M5", "outline and every opening"), ("FLAT", "plate from above"), ("HERO", "brushed surface and rim")],
    build=["Flat rounded plate.", "Cut one opening for every control from assembly.json.", "Brushed texture along x."],
    unknown=["sheet thickness"],
)
P.part(
    "bottom_plate",
    "Bottom plate",
    "panel",
    dict(
        w=est(489, "fills the opening below", 6),
        d=est(299, "fills the opening below", 8),
        h=est(1.5, "usual sheet", 0.7),
        corner_r=est(16, "follows the case", 4),
    ),
    look=dict(type="plate"),
    material="steel sheet (est)",
    colour="#121213",
    finish="matt black",
    detail=[
        "Not shown in any picture found. The row of screws along the lower edge of front and rear suggests a sheet with folded edges."
    ],
    refs=[("M4F", "lower edge and feet"), ("M4R", "lower edge, screws and feet")],
    build=["Flat rounded plate under the case.", "Set the feet on it."],
    unknown=["everything but the lower edge: screws, vents, label"],
)
for s, nm, src, ph in (("front", "Front panel", "M4F", "FRONT"), ("rear", "Rear panel", "M4R", "REAR")):
    q = 1 if s == "front" else -1
    o = [[p[0] * q, -(p[1] - (18.1 - f0))] for p in arch(43.3 - w / 2, 465.3 - w / 2, 33.8 - f0, 9.5, low=0.1)]
    P.part(
        f"{s}_panel",
        f"{nm}: metal sheet with the sockets",
        "panel",
        dict(
            w=drw(422.0, "M4F", "inner line of the field"),
            hgt=drw(32.0, "M4F", "inner line of the field to the lower edge"),
            protrude=est(1.5, "usual sheet", 0.5),
            corner_r=drw(9.5, "M4F", "inner line", 1),
        ),
        profile=dict(
            what="outline as you look at the wall",
            c="drw",
            src=src,
            tol=0.3,
            xy=[[round(a, 2), round(b, 2)] for a, b in o],
            h=1.5,
        ),
        look=dict(type="plate"),
        material="aluminium",
        colour="#19191a",
        finish="fine matt black",
        refs=[(src, "outline and every hole"), (ph, "panel on a real unit")],
        detail=[
            "Sunk behind the front of the case; the step round it slopes.",
            "Straight at the lower edge, both upper corners round.",
        ],
        build=["Flat plate with two round corners.", "Holes for sockets, knobs and screws from assembly.json."],
        unknown=["whether it is folded into the bottom plate"],
    )
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=drw(7.9, "M4F+M4R", "width of six feet", 0.2), h=FOOT),
    dims=dict(edge_r=est(0.4, "soft edge", 0.3)),
    look=dict(type="foot"),
    material="rubber, glued on",
    colour="#0d0d0d",
    finish="matt",
    refs=[("M4F", "three feet across"), ("M4R", "three feet across"), ("TEST", "glued rubber feet")],
    build=["Low disc with a soft lower edge."],
    unknown=["round or square: only seen from the side"],
)
XH = lambda n: ["Low round head with a cross recess."] if n else []
P.part(
    "panel_screw",
    "Top plate screw",
    "screw",
    dict(dia=drw(5.5, "M5", "mean of 32", 0.15), h=photo(0.6, "HERO", "low head, sunk edge", 0.4)),
    dims=dict(cross_w=drw(2.5, "M5", "cross recess", 0.3)),
    look=dict(type="screw"),
    material="steel",
    colour="#121213",
    finish="black",
    refs=[("M5", "41 heads"), ("HERO", "heads at an angle"), ("DECK", "heads close up")],
    build=XH(1),
    unknown=["thread"],
)
P.part(
    "wall_screw",
    "Screw of the front and rear panel and of the sockets",
    "screw",
    dict(dia=drw(5.9, "M4F+M4R", "mean of 25", 0.15), h=est(1.6, "pan head", 0.5)),
    dims=dict(cross_w=drw(3.0, "M4F", "cross recess", 0.3)),
    look=dict(type="screw"),
    material="steel",
    colour="#121213",
    finish="black",
    refs=[("M4F", "11 heads"), ("M4R", "16 heads"), ("REAR", "heads on a real unit"), ("FRONT", "heads on a real unit")],
    build=XH(1),
    unknown=["thread"],
)
P.part(
    "usb_screw",
    "Small screw beside the USB socket",
    "screw",
    dict(dia=drw(3.6, "M4R", "head", 0.2), h=est(1.0, "small pan head", 0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#121213",
    finish="black",
    refs=[("M4R", "head right of the USB socket"), ("REAR", "the same head on a real unit")],
    build=XH(1),
)
P.part(
    "cable_clamp",
    "Clamp for the adapter cable",
    "other",
    dict(
        w=drw(6.7, "M4R", "strap width", 0.4),
        d=drw(12.5, "M4R", "strap from the screw to its end", 0.5),
        h=photo(4.5, "REAR", "height of the bend against the strap width", 1.2),
    ),
    dims=dict(turn_deg=drw(24, "M4R", "leans out of the upright", 2)),
    profile=dict(
        what="bent strap: flat at the screw, then a round loop; y down from the screw",
        c="photo",
        src="REAR+M4R",
        tol=1,
        solids=[
            dict(cyl=[7.2, 1.0], at=[0, -3.0, 0]),
            dict(box=[6.7, 4.5, 1.0], at=[0, -0.8, 0]),
            dict(
                side=[
                    [0.8, 0],
                    [1.6, 0],
                    [2.6, 2.6],
                    [5.0, 3.6],
                    [7.6, 3.2],
                    [9.4, 1.4],
                    [9.4, 0.2],
                    [8.4, 0.2],
                    [7.0, 2.2],
                    [5.0, 2.6],
                    [3.4, 1.9],
                    [2.0, 0],
                    [0.8, 0],
                ],
                w=6.7,
            ),
        ],
    ),
    look=dict(type="bracket"),
    material="plastic",
    colour="#101011",
    finish="matt",
    refs=[("M4R", "strap and screw"), ("REAR", "the bent strap on a real unit")],
    build=["Bend a strap 6.7 mm wide and 1 mm thick over the cable.", "Screw it at its upper end."],
    unknown=["exact bend"],
)


# ---- controls: knobs and encoders ------------------------------------------------------------------------------------------
def knob(id, name, base, cap, where, ring, **kw):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=photo(13.0, "HERO", "foot of the fluted body", 0.3),
            skirt_dia=T["trim"].w,
            h=photo(
                17.2,
                "HERO+SERA+RIGHT",
                "top edge of the FX knobs in three solved pictures; the drawing has 18.2, so the real knobs sit about 1 mm lower",
                0.5,
            ),
            top_dia=photo(10.2, "SERA", "top face; 10.8 on the drawing", 0.5),
        ),
        look=dict(
            type="knob",
            style="knob_pointer fluted",
            cap_color="#111113",
            body_color="#0e0e0f",
            ribs=12,
            base_color=ring,
            pointer_color=ring,
        ),
        dims=dict(
            opening_dia=photo(17.2, "HERO", "dark gap round the ring", 0.5),
            base_ring_h=photo(1.3, "HERO", "upper edge of the ring", 0.5),
            base_ring_top_dia=photo(13.2, "HERO", "the ring slopes up to the body", 0.4),
            base_ring_foot=photo(-0.6, "HERO+SERA+RIGHT", "the ring sits a little inside its opening", 0.4),
            pointer_w=drw(1.2, "M5", "pointer line", 0.2),
            pointer_rises_above_cap=drw(0.55, "M4F", "65.55 less 65.0", 0.15),
            drawn_height=drw(18.2, "M4F", "65.0 above the desk"),
            flute_count=drw(12, "M5", "flutes round one knob", 0),
        ),
        profile=dict(
            kind="solids",
            what="ring, body, pointer rib; heights from the top face",
            c="drw",
            src="M4F+M5",
            tol=0.3,
            solids=[
                dict(rz=[[0, -1.6], [8.05, -1.6], [8.05, -0.2], [6.6, 1.3], [0, 1.3]], colour=ring),
                dict(rz=[[0, 1.3], [6.5, 1.3], [6.45, 2.2], [5.55, 16.4], [5.15, 17.2], [0, 17.2]], colour="#111113"),
            ]
            + [
                dict(
                    cyl=[1.3, 14.6],
                    at=[6.75 * math.cos(math.radians(a + 15)), 6.75 * math.sin(math.radians(a + 15)), 2.0],
                    cut=True,
                )
                for a in range(0, 360, 30)
            ]
            + [
                dict(
                    side=[[-1.2, 16.6], [-1.2, 17.7], [-5.3, 17.7], [-5.9, 17.0], [-6.9, 1.0], [-6.0, 1.0], [-5.2, 16.6]],
                    w=1.3,
                    colour=ring,
                )
            ],
        ),
        material="plastic, metal shaft",
        colour=f"#111113, ring and pointer {ring}",
        finish="satin black, top face slightly dished",
        detail=[
            "A sloping ring 16 mm wide lies round the foot, let into the plate.",
            "The pointer is a raised rib from the middle of the top over the edge and down the side.",
            "12 flutes.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M5", "end marks at 150 degrees left and right", 4)),
        refs=where,
        build=["Lathe ring and body.", "Cut 12 flutes.", "Add the pointer rib in the ring colour."],
        unknown=["shaft bore"],
        **kw,
    )


knob(
    "knob",
    "Rotary knob, white ring",
    0,
    0,
    [("M4F", "side view"), ("M5", "plan"), ("MIXA", "knobs close up"), ("REAR", "FX knobs from behind")],
    "#e8e8ea",
)
knob(
    "knob_blue",
    "Rotary knob, blue ring (MASTER)",
    0,
    0,
    [("MIXA", "MASTER knob with blue ring and pointer on a real unit"), ("M5", "plan"), ("M4F", "side view")],
    "#2f86d6",
)


def encoder(id, name, where, **kw):
    P.part(
        id,
        name,
        "encoder",
        dict(dia=drw(15.0, "M4F", "body below the chamfer"), h=drw(17.1, "M4F", "63.9 above the desk"), skirt_dia=T["beats"].w),
        look=dict(
            type="encoder", style="encoder fluted", cap_color="#131314", body_color="#101011", ribs=18, base_color="#8f9694"
        ),
        dims=dict(
            top_dia=T["beats_cap"].w,
            body_foot_dia=drw(16.9, "M4F", "at 49.8 above the desk", 0.4),
            flute_count=drw(18, "M5", "ribs counted round the plan", 1),
            **dict(dict(opening_dia=photo(19.4, "HERO", "dark gap round the ring", 0.5)), **kw.pop("dims", {})),
        ),
        profile=dict(
            kind="solids",
            what="translucent ring and fluted body; heights from the top face",
            c="drw",
            src="M4F+M5",
            tol=0.3,
            solids=[
                dict(rz=[[0, -1.4], [9.35, -1.4], [9.35, 0.4], [8.6, 1.4], [0, 1.4]], colour="#8f9694"),
                dict(rz=[[0, 1.4], [8.45, 1.4], [8.45, 3.0], [7.5, 15.5], [6.8, 17.1], [0, 17.1]], colour="#121213"),
            ]
            + [
                dict(cyl=[1.3, 14.5], at=[8.5 * math.cos(math.radians(a)), 8.5 * math.sin(math.radians(a)), 2.4], cut=True)
                for a in range(0, 360, 20)
            ],
        ),
        material="plastic",
        colour="#121213, ring #8f9694",
        finish="satin black, no pointer; the ring is pale grey",
        detail=["Fluted all round, dished top, no pointer.", "A pale ring 18.8 mm wide lies round the foot."],
        motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
        refs=where,
        build=["Lathe ring and body.", "Cut the flutes."],
        unknown=["detents per turn"],
        **kw,
    )


encoder(
    "encoder",
    "BEATS encoder",
    [("M4F", "side view"), ("M5", "plan"), ("REAR", "encoder and pale ring from behind"), ("HERO", "encoder at an angle")],
)
encoder(
    "encoder_library",
    "LIBRARY encoder in a dished well",
    [("M5", "plan with the well"), ("MIXA", "encoder at an angle"), ("FLAT", "encoder and well from above")],
    dims=dict(opening_dia=drw(20.6, "M5", "well", 0.6), well_dia=T["library_well"].w),
)
P.part(
    "texture_knob",
    "Sound texture knob",
    "knob",
    dict(
        dia=T["texture_cap"].w,
        skirt_dia=T["texture"].w,
        h=drw(17.3, "M4F", "64.1 above the desk, behind the fader cap", 0.5),
        top_dia=drw(11.6, "M5", "inner circle"),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#101011", body_color="#0d0d0e", ribs=12, base_color="#0b0b0c"),
    dims=dict(
        opening_dia=T["texture"].w,
        body_foot_dia=drw(16.2, "M5", "middle circle", 0.5),
        pointer_w=drw(1.2, "M5", "pointer", 0.2),
        flute_count=drw(12, "M5", "ribs counted", 1),
    ),
    profile=dict(
        kind="solids",
        what="black ring in the opening, fluted body, white pointer",
        c="drw",
        src="M5+M4F",
        tol=0.4,
        solids=[
            dict(rz=[[0, -0.6], [9.3, -0.6], [9.3, 0.3], [8.6, 0.9], [0, 0.9]], colour="#0b0b0c"),
            dict(rz=[[0, 0.9], [8.0, 0.9], [7.7, 3.0], [6.5, 16.2], [5.8, 17.3], [0, 17.3]], colour="#101011"),
        ]
        + [
            dict(cyl=[1.5, 14.5], at=[8.0 * math.cos(math.radians(a + 15)), 8.0 * math.sin(math.radians(a + 15)), 1.6], cut=True)
            for a in range(0, 360, 30)
        ]
        + [dict(pts=[[-0.6, 12.0], [0.6, 12.0], [0.6, 17.6], [-0.6, 17.6]], d=6.2, at=[0, -3.2, 0], colour="#e8e8ea")],
    ),
    material="plastic",
    colour="#101011, pointer white",
    finish="satin black",
    detail=["All black, white pointer.", "It stands in a black ring; a thick blue arc is printed round it."],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M5", "ends of the printed arc", 6)),
    refs=[("M5", "plan"), ("MIXA", "knob with its blue arc close up"), ("MIXD", "from above")],
    build=["Lathe ring and body.", "Cut 12 flutes.", "White pointer rib."],
    unknown=["shaft bore"],
)
P.part(
    "wall_knob",
    "Small knob on the front",
    "knob",
    dict(dia=F["level"].dia, protrude=RECESS + drw(5.7, "M5", "knob ends 323.9 from the rear edge, case 318.2", 0.3)),
    look=dict(type="knob", style="smooth", cap_color="#121213", body_color="#0e0e0f", pointer_color="#e8e8ea"),
    dims=dict(
        cap_dia=drw(7.35, "M4F", "inner circle"),
        pointer_w=drw(1.0, "M4F", "pointer", 0.2),
        pointer_len=drw(3.0, "M4F", "pointer", 0.3),
    ),
    material="plastic",
    colour="#121213, white pointer",
    finish="gloss black, bevelled edge",
    motion=dict(kind="rotate", axis="y", range_deg=drw(290, "M4F", "ends of the printed ring", 6)),
    refs=[("M4F", "six knobs"), ("FRONT", "six knobs on a real unit"), ("M5", "how far they stand out")],
    build=["Short cylinder with a wide bevel.", "White pointer line from the edge to the cap."],
    unknown=["whether it can be pushed in"],
)

# ---- controls: keys --------------------------------------------------------------------------------------------------------
OFFT = "Off, the edge and the letters are translucent grey (about #8d8d92); all colour comes from the light."
KH = drw(1.6, "M4F", "keys end 48.4 above the desk", 0.3)


def key(
    id, name, shape, style, light, colour, refs, kind="button", h=KH, gap=0.35, detail=(), look=None, size=None, dims=None, **kw
):
    a = T[shape]
    P.part(
        id,
        name,
        kind,
        dict(
            dict(w=a.w - 2 * gap, d=a.h - 2 * gap, h=h, corner_r=drw(max(0.8, float(a.r) - gap), "M5", f"{shape}.r", 0.3)),
            **(size or {}),
        ),
        dims=dict(
            opening_w=a.w,
            opening_d=a.h,
            opening_corner_r=a.r,
            top_bevel=photo(0.6, "HERO", "bright edge of the keys", 0.3),
            **(dims or {}),
        ),
        look=dict(
            dict(type="button", style=style, cap_color=colour, hole=dict(w=plain(a.w), d=plain(a.h))),
            **({"light": light} if light else {}),
            **(look or {}),
        ),
        colour=colour,
        finish=kw.pop("finish", "soft matt top"),
        material=kw.pop("material", "translucent rubber or plastic with a printed top"),
        detail=list(detail) + [OFFT],
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber key", 0.4)),
        refs=refs,
        build=["Rounded box with a soft top edge.", "The opening in the plate is 0.3 to 0.4 mm larger all round."],
        light=dict(colour=light, where=kw.pop("where", "edge band and letters; the printed top stays dark")) if light else None,
        **kw,
    )


BLUE = "#1f4dff"
FR = dict(kind="button")
key(
    "key_assign",
    "FX assign key (DECK 1, DECK 2)",
    "assign1",
    "framed",
    BLUE,
    "#101012",
    [("M5", "plan"), ("HERO", "keys at an angle"), ("REAR", "unlit keys")],
    dims=dict(top_print_w=T["assign1p"].w, top_print_d=T["assign1p"].h),
)
key(
    "key_fx",
    "Framed key, long (FX ON, TAP, KEY LOCK, pad modes, AUTOLOOP)",
    "on1",
    "framed",
    BLUE,
    "#101012",
    [("M5", "plan"), ("HERO", "keys at an angle"), ("DECK", "unlit keys close up")],
    dims=dict(top_print_w=T["on1p"].w, top_print_d=T["on1p"].h),
)
key(
    "key_shift",
    "SHIFT key",
    "shift",
    "framed",
    "#e9ecff",
    "#101012",
    [("M5", "plan"), ("MIXD", "unlit key"), ("HERO", "key at an angle")],
    dims=dict(top_print_w=T["shiftp"].w, top_print_d=T["shiftp"].h),
    detail=["Lights white."],
)
key(
    "key_small",
    "Framed key, small (1/2, X2, PARAMETER)",
    "half",
    "framed",
    BLUE,
    "#101012",
    [("M5", "plan"), ("DECK", "unlit keys close up"), ("FLAT", "lit keys")],
)
FULL = "whole key glows, dark letters"
key(
    "key_vinyl",
    "Lit key, medium (VINYL, PFL)",
    "vinyl",
    "rect",
    BLUE,
    "#8f8f94",
    [("M5", "plan"), ("FLAT", "lit key"), ("MIXD", "unlit PFL keys")],
    look=dict(lit_full=True),
    where=FULL,
)
key(
    "key_sync",
    "Lit key, long (SYNC)",
    "sync",
    "rect",
    BLUE,
    "#8f8f94",
    [("M5", "plan"), ("DECK", "unlit key close up"), ("FLAT", "lit key")],
    look=dict(lit_full=True),
    where=FULL,
)
key(
    "key_load",
    "LOAD key",
    "load",
    "rect",
    BLUE,
    "#c9c9cc",
    [("M5", "plan"), ("FLAT", "lit key"), ("REAR", "unlit key from behind")],
    look=dict(lit_full=True),
    where="whole key glows; no letters on it",
)
key(
    "key_soft",
    "Lit key, small (ADJUST, SLIDE, PITCH BEND)",
    "adjust",
    "rect",
    BLUE,
    "#8f8f94",
    [("M5", "plan"), ("DECK", "unlit PITCH BEND keys"), ("FLAT", "lit keys")],
    look=dict(lit_full=True),
    where=FULL,
)
key(
    "key_texture",
    "Lit key, small (NOISE, FILTER, ECHO, CRUSH)",
    "noise",
    "rect",
    BLUE,
    "#8f8f94",
    [("M5", "plan"), ("MIXD", "unlit keys"), ("MIXA", "unlit keys at an angle")],
    look=dict(lit_full=True),
    where=FULL,
)
key(
    "pad",
    "Performance pad",
    "pad1",
    "rubber pad_rgb",
    "#ff4fa0",
    "#e9e9ea",
    [("M5", "plan"), ("DECK", "unlit white pads close up"), ("PADS", "lit pads close up"), ("HERO", "pads at an angle")],
    kind="pad",
    h=drw(1.9, "M4F", "pads end 48.7 above the desk", 0.3),
    gap=0.3,
    look=dict(type="performance_pad", photo_color="#ff4fa0", lit_full=True),
    where="whole pad glows in any colour",
    material="white translucent silicone (est)",
    finish="matt, slightly rough",
    profile=dict(
        kind="solids",
        what="soft pad, sides lean in to the top",
        c="photo",
        src="HERO",
        tol=0.4,
        solids=[dict(inset=[[0, -1.0], [0, 0.4], [0.45, 1.6], [0.8, 1.9]], w=24.4, d=24.4, r=2.7, colour="#e9e9ea")],
    ),
    detail=["White when off; a dark function word stands in the upper left corner."],
)
P.part(
    "key_transport",
    "CUE and PLAY key in its well",
    "button",
    dict(
        w=T["cue_key"].w,
        d=T["cue_key"].h,
        h=photo(1.8, "HERO+SERA+RIGHT", "height fitted from marks on the keys in three solved pictures: 1.9, 1.7, 1.5", 0.5),
        corner_r=T["cue_key"].r,
    ),
    look=dict(type="button", style="framed transport", cap_color="#141416", hole=dict(w=plain(T["cue"].w), d=plain(T["cue"].h))),
    dims=dict(
        opening_w=T["cue"].w,
        opening_d=T["cue"].h,
        opening_corner_r=T["cue"].r,
        well_line_w=T["cue_line"].w,
        face_w=T["cue_print"].w,
        face_sunk=photo(0.5, "HERO", "face lies below the frame", 0.4),
    ),
    profile=dict(
        kind="solids",
        what="black tray with a rim, key with a raised translucent frame and a sunk black face; heights from the top face",
        c="photo",
        src="HERO+M5",
        tol=0.6,
        solids=[
            dict(inset=[[0, -2.5], [0, 0.2], [0.5, 0.5]], w=25.4, d=25.5, r=3.8, colour="#0d0d0e"),
            dict(box=[22.4, 22.3, 3.2], r=2.2, at=[0, 0, -1.2], cut=True),
            dict(inset=[[0, -1.4], [0, 0.2], [0.6, 1.7], [0.8, 1.8]], w=20.5, d=20.3, r=1.6, colour="#77777c"),
            dict(box=[17.1, 17.1, 2.0], r=0.4, at=[0, 0, 1.2], cut=True),
            dict(box=[17.0, 17.0, 0.4], r=0.4, at=[0, 0, 0.9], colour="#141416", metal=True),
        ],
    ),
    material="translucent plastic frame, metal-look face",
    colour="#141416 face, #77777c frame",
    finish="face spun black, frame clear and glossy",
    detail=[
        "A square tray with a low rim stands in the plate.",
        "The clear frame carries the light; the face is spun black with see-through letters.",
        "CUE lights red, PLAY lights blue.",
        OFFT,
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("M5", "plan with four outlines"), ("HERO", "both keys at an angle"), ("DECK", "unlit keys close up")],
    light=dict(colour="red CUE, blue PLAY", where="frame and letters"),
    build=[
        "Tray with a low rim.",
        "Key with a clear frame 1.7 mm wide.",
        "Sunk black face with letters that let the light through.",
    ],
    unknown=["depth of the tray"],
)


def rkey(id, name, dia, h, refs, **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
        refs=refs,
        **kw,
    )


rkey(
    "key_slip",
    "SLIP key in a dished ring",
    T["slip_in"].w - 1.6,
    photo(1.2, "HERO", "top of the key", 0.5),
    [("M5", "plan"), ("FLAT", "lit key"), ("HERO", "key at an angle")],
    look=dict(type="button", style="round_icon", cap_color="#101012", hole_dia=plain(T["slip"].w), light=BLUE),
    dims=dict(opening_dia=T["slip"].w, ring_inner_dia=T["slip_in"].w, top_print_dia=T["slip_print"].w),
    profile=dict(
        kind="solids",
        what="black dished ring and a round key",
        c="drw",
        src="M5",
        tol=0.4,
        solids=[
            dict(rz=[[6.4, -1.4], [6.4, -0.9], [7.1, 0.3], [7.45, 0.3], [7.45, -1.4], [6.4, -1.4]], colour="#0d0d0e"),
            dict(rz=[[0, -1.4], [5.5, -1.4], [5.4, 0.7], [4.8, 1.2], [0, 1.2]], colour="#6f6f78"),
            dict(cyl=[7.8, 0.1], at=[0, 0, 1.18], colour="#101012"),
        ],
    ),
    material="translucent plastic with a printed top",
    colour="#101012, edge #6f6f78",
    finish="gloss print",
    light=dict(colour=BLUE, where="edge band and letters"),
    detail=[OFFT],
    build=["Dished ring 15 mm wide.", "Round key with a dark printed disc."],
    unknown=["depth of the ring"],
)
rkey(
    "key_censor",
    "CENSOR key, domed, in a dished ring",
    T["censor_in"].w - 3.0,
    photo(1.8, "HERO", "top of the dome", 0.6),
    [("M5", "plan"), ("DECK", "unlit key close up"), ("HERO", "lit key at an angle")],
    look=dict(type="button", style="round_icon", cap_color="#8f8f94", hole_dia=plain(T["censor"].w), light=BLUE, lit_full=True),
    dims=dict(opening_dia=T["censor"].w, ring_inner_dia=T["censor_in"].w, dome_dia=T["censor_ball"].dia),
    profile=dict(
        kind="solids",
        what="black dished ring and a domed key",
        c="drw",
        src="M5",
        tol=0.4,
        solids=[
            dict(rz=[[6.3, -1.4], [6.3, -0.9], [7.0, 0.3], [7.4, 0.3], [7.4, -1.4], [6.3, -1.4]], colour="#0d0d0e"),
            dict(rz=[[0, -1.4], [4.8, -1.4], [4.7, 0.2], [4.1, 1.0], [2.8, 1.55], [0, 1.8]], colour="#9a9aa0"),
        ],
    ),
    material="clear plastic",
    colour="#8f8f94",
    finish="clear, glossy",
    light=dict(colour=BLUE, where="whole dome"),
    detail=["Clear dome, no letters on it."],
    build=["Dished ring 14.8 mm wide.", "Clear dome."],
    unknown=["depth of the ring"],
)

# ---- jog -------------------------------------------------------------------------------------------------------------------
LN = math.radians(32.5)  # the side of the rim leans in by 32.5 degrees


def scoops():
    """30 three-sided dents, square to the leaning side: a wide shallow step and a narrow deep one"""
    out = []
    for i in range(30):
        a = math.radians(12 * i)
        sx, sy = math.sin(a), -math.cos(a)
        for o, t in (
            ([[-6.6, 0], [6.6, 0], [6.4, 1.9], [1.7, 12.0], [-1.7, 12.0], [-6.4, 1.9]], 1.1),
            ([[-4.0, 1.7], [4.0, 1.7], [1.1, 9.8], [-1.1, 9.8]], 2.5),
        ):
            out.append(
                dict(
                    pts=o,
                    d=2 * t,
                    at=[round(75.0 * sx, 3), round(75.0 * sy, 3), 2.8],
                    axis=[round(-math.sin(LN) * sx, 5), round(-math.sin(LN) * sy, 5), round(math.cos(LN), 5)],
                    cut=True,
                )
            )
    return out


P.part(
    "jog_rim",
    "Jog wheel, rim with 30 finger scoops",
    "jog",
    dict(
        dia=T["jog"].dia,
        top_dia=T["jog_top"].dia,
        h=drw(15.0, "M4F", "61.8 above the desk"),
        recess_dia=T["jog_recess"].dia,
        hub_dia=T["jog_hub"].dia,
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact scalloped",
        top_finish="metal",
        top_color="#1c1b1e",
        rim_color="#1a1a1c",
        hub_color="#060607",
        scallops=30,
        scallop_len_mm=13.0,
        light=BLUE,
    ),
    dims=dict(
        opening_dia=T["jog_recess"].dia,
        scoop_count=drw(30, "M5", "counted; one points to the rear and one to the player", 0),
        scoop_pitch_deg=drw(12, "M5", "360 / 30", 0.1),
        scoop_width_bottom=drw(13.2, "M4F", "middle scoop", 0.3),
        scoop_width_top=drw(3.4, "M4F", "middle scoop", 0.3),
        scoop_z0=drw(2.8, "M4F", "49.6 above the desk"),
        scoop_z1=drw(12.9, "M4F", "59.7 above the desk"),
        scoop_depth=est(2.5, "read by eye from the shading at an angle", 1),
        rim_foot_r=drw(76.4, "M4F", "at 48.3 above the desk", 0.5),
        rim_top_r=drw(66.8, "M4F", "at 61.7 above the desk", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="ring in the plate and a leaning rim with 30 scoops; heights from the top face",
        c="drw",
        src="M4F+M5",
        tol=0.4,
        solids=[
            dict(rz=[[0, -1.0], [80.3, -1.0], [80.3, 0.3], [79.3, 0.3], [78.4, -0.6], [0, -0.6]], colour="#0c0c0d"),
            dict(
                rz=[
                    [0, 0.4],
                    [76.6, 0.4],
                    [76.4, 1.5],
                    [75.0, 2.8],
                    [67.6, 14.4],
                    [66.8, 15.0],
                    [65.0, 15.0],
                    [65.0, 14.2],
                    [0, 14.2],
                ],
                colour="#1a1a1c",
            ),
        ]
        + scoops(),
    ),
    material="plastic",
    colour="#1a1a1c",
    finish="satin, dark grey to black",
    detail=[
        "The side leans in from 153 mm at the foot to 134 mm at the top.",
        "30 three-sided scoops, point up, each with a small flat in the middle.",
        "It stands in a round opening with a thin raised black ring.",
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0, "touch by capacity, the plate does not move", 0.3)
    ),
    refs=[
        ("M4F", "side view with scoops"),
        ("M5", "plan with 30 scoops"),
        ("JOG", "rim close up"),
        ("FRONT", "rim from the side on a real unit"),
        ("HERO", "rim at an angle"),
    ],
    build=[
        "Lathe the rim.",
        "Cut 30 scoops at 12 degrees.",
        "Set light ring and plate into the top.",
        "Thin ring round the opening.",
    ],
    unknown=["exact depth of a scoop", "depth of the opening"],
)
P.part(
    "jog_light",
    "Jog wheel, light ring",
    "ring",
    dict(dia=T["jog_plate"].dia, h=drw(0.5, "M4F", "ends 62.3 above the desk", 0.2)),
    dims=dict(inner_dia=T["jog_metal"].dia),
    profile=dict(kind="revolve", c="drw", src="M5", tol=0.2, rz=[[62.6, 0], [64.95, 0], [64.95, 0.5], [62.6, 0.5], [62.6, 0]]),
    look=dict(type="light_ring"),
    material="translucent plastic",
    colour="#77777c off",
    finish="frosted",
    light=dict(colour=BLUE, where="whole ring"),
    refs=[("M5", "two circles"), ("FLAT", "lit ring"), ("JOG", "unlit grey ring"), ("LIT", "ring lit in the dark")],
    build=["Flat ring 2.35 mm wide."],
    unknown=["how deep it goes"],
)
P.part(
    "jog_plate",
    "Jog wheel, top plate with hub",
    "jog",
    dict(dia=T["jog_metal"].dia, h=drw(0.5, "M4F", "ends 62.3 above the desk", 0.2)),
    dims=dict(hub_dia=T["jog_hub"].dia, logo_ring_outer_dia=T["jog_logo"].dia, logo_ring_inner_dia=T["jog_logo_in"].dia),
    profile=dict(
        kind="solids",
        what="metal plate, gloss hub",
        c="drw",
        src="M5",
        tol=0.2,
        solids=[
            dict(rz=[[22.5, 0], [62.55, 0], [62.55, 0.5], [22.5, 0.5], [22.5, 0]], colour="#1c1b1e", metal=True),
            dict(cyl=[44.7, 0.48], colour="#060607"),
            dict(rz=[[10.4, 0.47], [12.65, 0.47], [12.65, 0.5], [10.4, 0.5], [10.4, 0.47]], colour="#c8f2f4", glow=0.6),
        ],
    ),
    look=dict(type="jog_plate"),
    material="metal",
    colour="#1c1b1e, hub #060607",
    finish="spun metal with circular hairlines and fan highlights; hub gloss black",
    light=dict(colour="blue-white or red", where="sign in the hub"),
    detail=["The hub is gloss black and carries a lit round maker sign: draw only a plain lit ring."],
    refs=[("M5", "circles"), ("JOG", "spun plate and hub"), ("LIT", "hub lit red"), ("FLAT", "from above")],
    build=[
        "Flat disc with a radial anisotropic finish.",
        "Gloss disc 44.8 mm in the middle.",
        "Plain lit ring in place of the sign.",
    ],
    unknown=["thickness"],
)
P.part(
    "touch_strip",
    "Touch strip in a sunk frame",
    "strip",
    dict(w=T["strip"].w, d=T["strip"].h, h=drw(0.5, "M4F", "thin line above the face", 0.4), corner_r=T["strip"].r),
    look=dict(type="touch_strip", style="sunk", color="#0e0e10"),
    dims=dict(
        opening_w=T["strip"].w,
        opening_d=T["strip"].h,
        opening_corner_r=T["strip"].r,
        floor_w=T["strip_floor"].w,
        floor_d=T["strip_floor"].h,
        floor_below_top=photo(2.0, "HERO", "width of the sloping inner wall", 0.8),
        mark_count=drw(26, "M5", "marks counted, the two ends are triangles", 0),
    ),
    profile=dict(
        kind="solids",
        what="frame with sloping inner walls, flat floor",
        c="drw",
        src="M5",
        tol=0.4,
        solids=[
            dict(inset=[[0, -2.6], [0, 0.1], [0.5, 0.5]], w=118.6, d=16.4, r=3.6, colour="#111113"),
            dict(inset=[[2.5, -2.0], [0.9, 0.1], [0.3, 0.8]], w=116.4, d=14.2, r=2.8, cut=True),
        ],
    ),
    material="plastic",
    colour="#111113",
    finish="satin frame, matt floor",
    detail=["26 white marks on the floor, a triangle at each end."],
    refs=[("M5", "three outlines and marks"), ("DECK", "strip close up"), ("HERO", "strip at an angle")],
    build=["Frame with a small raised edge.", "Sloping walls down to a floor 111.7 x 9.4 mm.", "Print the marks on the floor."],
    unknown=["exact depth"],
)

# ---- sliders and meters ---------------------------------------------------------------------------------------------------
TC = drw(11.1, "M4F", "57.9 above the desk")
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(cap=dict(w=T["tempo"].w, d=T["tempo"].h, h=TC, color="#121213", finish="satin", line=True, line_color="#e8e8e8")),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=drw(1.4, "M4F", "48.2 above the desk"),
        ridge_d=T["tempo_ridge"].h,
        line_d=drw(0.9, "M5", "two lines in the middle", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="saddle seen from the end: a ridge in the middle, both sides scooped down; heights from the top face",
        c="drw",
        src="M5+M4F",
        tol=0.6,
        solids=[
            dict(
                side=[
                    [-9.8, 1.4],
                    [9.8, 1.4],
                    [9.8, 2.6],
                    [6.0, 3.6],
                    [3.9, 6.5],
                    [3.4, 10.4],
                    [2.6, 11.1],
                    [-2.6, 11.1],
                    [-3.4, 10.4],
                    [-3.9, 6.5],
                    [-6.0, 3.6],
                    [-9.8, 2.6],
                ],
                w=16.4,
                colour="#121213",
            ),
            dict(box=[16.45, 0.9, 0.08], at=[0, 0, 11.08], colour="#e8e8e8"),
            dict(box=[4.0, 1.2, 3], at=[0, 0, -1.5], colour="#0a0a0a"),
        ],
    ),
    material="plastic",
    colour="#121213",
    finish="satin black, white line across the ridge",
    detail=["A ridge 7 mm deep in the middle, thin lips to front and rear."],
    motion=dict(kind="slide", axis="y", travel_mm=tp(100, "TEST")),
    refs=[("M5", "plan"), ("M4F", "front view"), ("JOG", "cap at an angle"), ("LIT2", "cap at an angle")],
    build=["Extrude the saddle outline across the width.", "White line on the ridge."],
    unknown=["exact side outline"],
)
FCH = drw(15.9, "M4F", "62.7 above the desk")
WIDE, NARROW = [[-9.95, 1.3], [9.95, 1.3], [9.35, 15.3], [8.8, 15.9], [-8.8, 15.9], [-9.35, 15.3], [-9.95, 1.3]], [
    [-4.5, 1.3],
    [4.5, 1.3],
    [3.2, 15.3],
    [2.6, 15.9],
    [-2.6, 15.9],
    [-3.2, 15.3],
    [-4.5, 1.3],
]
P.part(
    "fader_cap",
    "Channel and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(19.9, "M4F", "foot of the cap"),
            d=T["fader"].h,
            h=FCH,
            color="#101011",
            finish="satin",
            line=True,
            line_color="#ececee",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=drw(1.3, "M4F", "48.1 above the desk"),
        top_w=drw(18.7, "M4F", "top edge"),
        top_d=drw(5.8, "M5", "inner lines of the plan", 0.3),
        line_w=drw(1.0, "M5", "two lines in the middle", 0.2),
    ),
    profile=dict(
        kind="two outlines", what="wedge; heights from the top face", c="drw", src="M4F+M5", tol=0.3, wide=WIDE, narrow=NARROW
    ),
    material="plastic",
    colour="#101011",
    finish="satin black, white line",
    motion=dict(kind="slide", travel_mm=tp(45, "TEST")),
    refs=[
        ("M4F", "wide view"),
        ("M5", "plan of both kinds"),
        ("MIXD", "three caps from above"),
        ("MIXA", "cap at an angle"),
        ("FRONT", "caps from the side on a real unit"),
    ],
    detail=[
        "Wedge: 9 mm deep at the foot, 5.8 mm at the top.",
        "The same cap sits on the crossfader, turned by 90 degrees.",
        "The crossfader can be changed by the user.",
    ],
    build=["Loft from the foot to the top.", "White line in a shallow groove."],
    unknown=["stem under the cap"],
)


def meter(id, name, s, n, cols, led, pitch, **kw):
    P.part(
        id,
        name,
        "lens",
        dict(w=s.w, d=s.h, h=drw(0.4, "M4F", "47.2 above the desk", 0.2), corner_r=s.r),
        look=dict(type="led_meter", style="gloss window"),
        dims=dict(
            opening_w=s.w - 0.8,
            opening_d=s.h - 0.8,
            opening_corner_r=drw(1.6, "M5", "as the window", 0.3),
            led_w=led[0],
            led_d=led[1],
            led_pitch=pitch,
        ),
        light=dict(colour=cols, count=n),
        material="smoked plastic",
        colour="#0a0a0b",
        finish="satin",
        refs=kw.pop("refs"),
        detail=[f"{n} small windows in one row; dark when off."],
        build=["Low bar with round ends.", f"{n} emissive bars behind the face."],
        unknown=["where the light sits under the face"],
        **kw,
    )


meter(
    "meter_channel",
    "Channel level meter",
    T["meter1"],
    10,
    "2 red, 2 yellow, 6 green from the rear",
    (drw(1.76, "M5", "one window", 0.15), drw(4.7, "M5", "one window", 0.15)),
    drw(7.03, "M5", "ten windows", 0.05),
    refs=[("M5", "outline and ten windows"), ("FLAT", "lit meters"), ("MIXA", "unlit meter at an angle")],
)
meter(
    "meter_master",
    "Master level meter",
    T["mm1"],
    7,
    "2 red, 5 green from the rear",
    (drw(1.64, "M5", "one window", 0.15), drw(4.8, "M5", "one window", 0.15)),
    drw(7.03, "M5", "seven windows", 0.05),
    refs=[("M5", "outline and seven windows"), ("FLAT", "lit meters"), ("MIXD", "unlit meters from above")],
)
P.part(
    "input_switch",
    "Input slide switch in a sunk frame",
    "switch",
    dict(w=T["insw"].w, d=T["insw"].h, h=photo(1.5, "HERO", "lever above the plate", 1.0), corner_r=T["insw"].r),
    look=dict(type="switch", style="slide"),
    dims=dict(
        opening_w=T["insw"].w,
        opening_d=T["insw"].h,
        window_w=T["insw_win"].w,
        window_d=T["insw_win"].h,
        lever_w=drw(4.9, "M5", "lever", 0.3),
        lever_d=drw(6.6, "M5", "lever", 0.3),
        throw=drw(5.6, "M5", "window less lever", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="frame, sunk floor, ribbed lever with a white line",
        c="drw",
        src="M5",
        tol=0.4,
        solids=[
            dict(inset=[[0, -2.2], [0, 0.1], [0.3, 0.3]], w=14.1, d=9.7, r=1.2, colour="#0e0e0f"),
            dict(box=[11.2, 7.1, 3], r=0.3, at=[0, 0, -1.6], cut=True),
            dict(box=[4.9, 6.6, 3.1], at=[0, 0, -1.6], bevel=0.3, colour="#171718"),
            dict(box=[1.0, 5.6, 0.08], at=[0, 0, 1.46], colour="#dcdce0"),
        ],
    ),
    material="plastic",
    colour="#0e0e0f, lever #171718",
    finish="satin",
    motion=dict(kind="slide", axis="x", positions=3 if False else 2),
    refs=[("M5", "frame, window and lever"), ("FLAT", "switch from above"), ("REAR", "switch from behind on a real unit")],
    build=["Frame let into the plate.", "Sunk floor.", "Ribbed lever with a white line."],
    unknown=["depth of the window"],
)

# ---- front and rear parts --------------------------------------------------------------------------------------------------
P.part(
    "slide_switch",
    "Slide switch with round silver lever",
    "switch",
    dict(
        w=F["s_aux"].w,
        hgt=F["s_aux"].h,
        protrude=photo(1.6, "FRONT", "lever stands a little out of the panel", 1.2),
        corner_r=F["s_aux"].r,
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(lever_dia=drw(5.6, "M4F", "round lever", 0.3)),
    profile=dict(
        kind="solids",
        what="sunk slot with a round lever",
        c="drw",
        src="M4F",
        tol=0.4,
        solids=[
            dict(inset=[[0, 0], [0, 0.1]], w=10.6, d=6.6, r=3.2, colour="#060607"),
            dict(cyl=[5.4, 1.6], at=[2.2, 0, 0], bevel=0.3, colour="#d8d8da", metal=True),
        ],
    ),
    material="metal lever, dark slot",
    colour="#d8d8da lever",
    finish="bright",
    motion=dict(kind="slide", axis="x", travel_mm=drw(4.9, "M4F", "slot less lever", 0.4)),
    refs=[("M4F", "three switches"), ("FRONT", "three switches on a real unit")],
    build=["Slot with round ends in the panel.", "Round lever in it."],
    unknown=["depth of the slot"],
)
P.part(
    "rca",
    "RCA socket, gold",
    "socket",
    dict(
        dia=drw(9.8, "M4R", "outer ring of the nut", 0.3),
        protrude=RECESS + drw(2.8, "M5", "rear sockets end 2.8 mm behind the case edge", 0.3),
    ),
    look=dict(type="socket", style="rca_white"),
    dims=dict(
        recess_dia=R["mas_r"].dia,
        barrel_dia=drw(8.2, "M4R", "barrel", 0.2),
        insert_dia=drw(6.3, "M4R", "coloured ring", 0.2),
        pin_hole_dia=drw(3.1, "M4R", "hole", 0.2),
        pitch=drw(14.0, "M4R", "left to right", 0.1),
    ),
    material="gold-plated barrel, plastic insert",
    colour="red R, white L",
    finish="gold",
    standard="rca-panel-jack",
    refs=[("M4R", "five rings"), ("REAR", "gold sockets on a real unit"), ("FRONT", "front pair on a real unit")],
    detail=["Round clearance hole 11.8 mm wide, gold foot, gold barrel, coloured insert."],
    build=["Gold barrel 8.2 mm wide.", "Coloured ring insert with a dark hole.", "One screw above every pair."],
    unknown=["depth of the hole behind the panel"],
)
P.part(
    "jack_635",
    "6.35 mm jack with nut and washer",
    "socket",
    dict(dia=R["booth_r"].dia, protrude=RECESS + drw(3.4, "M5", "BOOTH sockets end 3.4 mm behind the case edge", 0.3)),
    look=dict(type="socket", style="jack_6_35 hex"),
    dims=dict(
        washer_dia=R["booth_r"].dia,
        nut_across_flats=drw(13.9, "M4R", "hexagon", 0.3),
        bush_dia=drw(11.9, "M4R", "thread", 0.2),
        collar_dia=drw(8.9, "M4R", "inner collar", 0.3),
        hole_dia=drw(6.35, "M4R", "hole", 0.1),
    ),
    material="nickel washer and nut, black bush, gold inside",
    colour="#c9c4b8",
    finish="bright metal",
    standard="jack-6.35-panel",
    refs=[
        ("M4R", "washer, hexagon and circles"),
        ("REAR", "two BOOTH jacks on a real unit"),
        ("FRONT", "headphone jack on a real unit"),
    ],
    build=["Washer, hexagon nut, threaded bush, dark hole."],
)
P.part(
    "jack_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=F["jack35"].dia, protrude=est(1.0, "low black bush", 0.7)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(ring_dia=drw(5.85, "M4F", "inner ring", 0.2), hole_dia=drw(3.45, "M4F", "hole", 0.1)),
    material="black plastic",
    colour="#0c0c0d",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("M4F", "three circles"), ("FRONT", "black jack on a real unit")],
    build=["Black bush with a dark hole."],
)
P.part(
    "xlr_male",
    "XLR plug, 3 pins, male",
    "socket",
    dict(dia=R["xlr_r"].dia, protrude=photo(1.5, "REAR", "raised ring", 1.0)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        opening_dia_inner=drw(16.7, "M4R", "inside", 0.2),
        pin_dia=drw(2.3, "M4R", "pin", 0.3),
        depth=est(12, "usual depth of the shell", 3),
    ),
    material="black plastic, metal pins",
    colour="#0e0e0f",
    finish="satin",
    standard="xlr-3-male-panel",
    refs=[("M4R", "ring, inside and pins"), ("REAR", "both plugs on a real unit")],
    detail=["Black ring; two black screws hold it, upper left and lower right as you look at the wall."],
    build=["Black ring 21.2 mm wide.", "Deep black shell with three pins."],
)
P.part(
    "combo",
    "Combo socket, XLR and 6.35 mm",
    "socket",
    dict(dia=R["combo"].dia, protrude=RECESS + drw(4.6, "M5", "ends 4.6 mm behind the case edge", 0.3)),
    look=dict(type="socket", style="combo"),
    dims=dict(
        inner_ring_dia=drw(19.3, "M4R", "inner ring", 0.3),
        insert_dia=drw(17.0, "M4R", "insert", 0.3),
        latch_w=drw(5.5, "M4R", "latch at the top", 0.4),
    ),
    material="black plastic, metal latch",
    colour="#0e0e0f",
    finish="satin",
    standard="combo-xlr-635-panel",
    refs=[("M4R", "rings, latch and slots"), ("REAR", "socket on a real unit")],
    build=["Rounded black ring.", "Insert with three round slots and the middle hole.", "Metal latch at the top."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=drw(8.5, "M4R", "opening", 0.2), hgt=drw(8.0, "M4R", "opening", 0.3), protrude=est(0.5, "nearly flush", 0.5)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(shell_w=drw(11.9, "M4R", "outer frame", 0.3), shell_h=drw(11.4, "M4R", "outer frame", 0.3)),
    material="steel shell",
    colour="#d6d6d8 shell, white inside",
    finish="bright",
    standard="usb-b-receptacle",
    refs=[("M4R", "frame, opening and tongue"), ("REAR", "bright shell on a real unit")],
    build=["Shared USB-B socket with a bright shell."],
)
P.part(
    "rocker",
    "Power rocker switch",
    "switch",
    dict(w=R["rocker"].w, hgt=R["rocker"].h, protrude=photo(5.0, "REAR", "frame and rocker stand out", 1.5)),
    look=dict(type="rocker", style="rocker"),
    dims=dict(
        rocker_w=R["rocker_key"].w,
        rocker_h=drw(12.2, "M4R", "rocker", 0.5),
        guard_w=drw(1.9, "M4R", "upright guard at each side", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="guard frame round a rocker; own y runs down",
        c="drw",
        src="M4R",
        tol=0.6,
        solids=[
            dict(box=[22.8, 17.5, 2.0], r=0.6, colour="#101011"),
            dict(box=[1.9, 17.5, 5.0], at=[-10.45, 0, 0], colour="#101011"),
            dict(box=[1.9, 17.5, 5.0], at=[10.45, 0, 0], colour="#101011"),
            dict(box=[17.0, 1.2, 4.0], at=[0, -8.15, 0], colour="#101011"),
            dict(side=[[-6.1, 1.5], [6.1, 1.5], [6.1, 3.0], [0, 3.4], [-6.1, 4.8]], w=14.9, colour="#19191a"),
        ],
    ),
    material="black plastic",
    colour="#101011",
    finish="satin",
    motion=dict(kind="rock", positions=2),
    refs=[("M4R", "frame, guards and rocker"), ("REAR", "switch on a real unit")],
    build=["Frame with two upright guards and a ledge at the top.", "Rocker between them."],
    unknown=["tilt of the rocker"],
)
P.part(
    "dc_in",
    "DC input",
    "socket",
    dict(w=R["dc"].w, hgt=R["dc"].h, protrude=photo(0.5, "REAR", "nearly flush", 0.5)),
    look=dict(type="socket", style="dc"),
    dims=dict(hole_dia=drw(5.9, "M4R", "opening", 0.2), pin_dia=drw(2.1, "M4R", "pin", 0.3)),
    material="black plastic",
    colour="#0c0c0d",
    finish="satin",
    standard="dc-barrel-5.5-2.1",
    refs=[("M4R", "square body and round opening"), ("REAR", "socket on a real unit")],
    build=["Square black body with a round opening and a pin."],
)
P.part(
    "ground",
    "Ground screw",
    "terminal",
    dict(dia=R["gnd"].dia, protrude=RECESS + drw(6.6, "M5", "ends 6.6 mm behind the case edge", 0.3)),
    look=dict(type="terminal", style="ground"),
    dims=dict(knurl_len=drw(6.7, "M5", "knurled part", 0.5), slot_w=drw(0.9, "M4R", "slot", 0.3)),
    profile=dict(
        kind="solids",
        what="knurled thumb nut on a stud",
        c="drw",
        src="M5+M4R",
        tol=0.8,
        solids=[
            dict(cyl=[3.6, 5.0], colour="#d9d9da", metal=True),
            dict(cyl=[6.65, 6.7], at=[0, 0, 4.4], bevel=0.3, colour="#d9d9da", metal=True),
            dict(rz=[[0, 11.1], [3.2, 11.1], [2.4, 12.2], [0, 12.6]], colour="#d9d9da", metal=True),
            dict(box=[7, 0.9, 1.4], at=[0, 0, 11.8], cut=True),
        ],
    ),
    material="nickel-plated brass",
    colour="#d9d9da",
    finish="bright, knurled",
    refs=[("M4R", "round head with slot"), ("M5", "knurled part from above"), ("REAR", "white-metal screw on a real unit")],
    build=["Knurled thumb screw with a slot."],
    unknown=["thread"],
)
P.part(
    "phono_switch",
    "Phono/line slide switch",
    "switch",
    dict(w=R["pl1"].w, hgt=R["pl1"].h, protrude=photo(1.2, "REAR", "small lever", 0.8)),
    look=dict(type="switch", style="slide"),
    dims=dict(lever_w=drw(2.6, "M4R", "lever", 0.3)),
    profile=dict(
        kind="solids",
        what="dark slot with a small lever",
        c="drw",
        src="M4R",
        tol=0.4,
        solids=[
            dict(box=[5.2, 4.0, 0.1], colour="#050505"),
            dict(box=[2.5, 3.6, 1.2], at=[-1.3, 0, 0], bevel=0.2, colour="#161617"),
        ],
    ),
    material="black plastic",
    colour="#0a0a0b",
    finish="satin",
    motion=dict(kind="slide", axis="x", positions=2),
    refs=[("M4R", "two switches"), ("REAR", "two switches on a real unit")],
    build=["Slot with a small ribbed lever."],
    unknown=["depth of the slot"],
)

# ---- placement: chassis --------------------------------------------------------------------------------------------------
cx, cy = w / 2, d / 2
P.place("case_shell", "body", cx, cy, FOOT)
P.place("top_cover", "cover", cx, cy, H - 1.5)
P.place("bottom_plate", "bottom", cx, cy, FOOT, parent="body")
FY, RY = d - rec - 1.5, rec + 1.5  # back of the front and rear panel
P.place("front_panel", "front_panel", cx, FY, 18.1, face="front", parent="body")
P.place("rear_panel", "rear_panel", cx, RY, 18.1, face="rear", parent="body")
for i, x in enumerate((21.6, 254.1, 486.8)):
    for n, y in (("rear", 22.0), ("front", 296.0)):
        P.place(
            "foot",
            f"foot_{n}_{i + 1}",
            drw(x, "M4F+M4R", "foot", 0.2),
            est(y, "as far from the edge as the outer feet are from the ends", 8),
            0,
            parent="bottom",
        )
for i in range(41):
    s = T[f"scr{i + 1}"]
    P.place("panel_screw", f"top_screw_{i + 1}", s.x, s.y, H, face="top", parent="cover")
for n, A, k, y in (("front", F, 11, d - rec), ("rear", R, 16, rec)):
    for i in range(k):
        s = A[f"scr{i + 1}"]
        P.place("wall_screw", f"{n}_screw_{i + 1}", s.x, y, s.z, face=n, parent=f"{n}_panel")
P.place(
    "usb_screw", "usb_screw", drw(134.2, "M4R", "head", 0.2), rec, drw(18.2, "M4R", "head", 0.2), face="rear", parent="rear_panel"
)
P.place(
    "cable_clamp",
    "cable_clamp",
    drw(61.0, "M4R", "below the screw", 0.4),
    rec,
    drw(22.9, "M4R", "below the screw", 0.4),
    face="rear",
    rot=24,
    parent="rear_panel",
)

# ---- placement: decks ----------------------------------------------------------------------------------------------------
for s, dx, n in (("deck_left", 0.0, 1), ("deck_right", DX, 2)):
    at = lambda f: (T[f].x + dx, T[f].y)
    m = lambda x: dict(manual_ref=str(x))
    fx = f"FX {n}"
    for i in (1, 2):
        P.put(
            "key_assign",
            f"{s}.assign{i}",
            at(f"assign{i}"),
            s,
            f"{fx}: assign to deck {i}",
            cap_text=f"DECK {i}",
            sublabel=f"DECK {i + 2}",
            group_label="ASSIGN",
            **m(22 if i == 1 else 21),
        )
    for i in (1, 2, 3):
        P.put(
            "knob", f"{s}.fx_level{i}", at(f"fx{i}"), s, f"{fx} level {i}", label=str(i), scale=dict(ends=True, r_mm=9.8), **m(24)
        )
        P.put("key_fx", f"{s}.fx_on{i}", at(f"on{i}"), s, f"{fx} on {i}", cap_text="ON", sublabel="FX SELECT", **m(23))
    P.put("encoder", f"{s}.beats", at("beats"), s, f"{fx} beats", label="BEATS", **m(26))
    P.put("key_fx", f"{s}.tap", at("tap"), s, f"{fx} tap", cap_text="TAP", sublabel="FX MODE", **m(25))
    P.put(
        "key_vinyl",
        f"{s}.vinyl",
        at("vinyl"),
        s,
        "Vinyl mode",
        cap_text="VINYL",
        sublabel="QUANTIZE" if n == 1 else "PANEL",
        **m(63),
    )
    P.put("key_soft", f"{s}.grid_adjust", at("adjust"), s, "Grid adjust", cap_text="ADJUST", sublabel="SET", **m(36))
    P.put("key_soft", f"{s}.grid_slide", at("slide"), s, "Grid slide", cap_text="SLIDE", sublabel="CLEAR", **m(37))
    P.put("key_slip", f"{s}.slip", at("slip"), s, "Slip", cap_text="SLIP", sublabel="RANGE", **m(38))
    P.put("jog_rim", f"{s}.jog", at("jog"), s, "Jog wheel", **m(62))
    x, y = at("jog")
    P.place("jog_light", f"{s}.jog_light", x, y, H + 15.0, parent=f"{s}.jog")
    P.place("jog_plate", f"{s}.jog_plate", x, y, H + 15.0, parent=f"{s}.jog")
    q = T["tempo_slot"]
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        at("tempo"),
        s,
        "Tempo slider",
        slot=dict(x=q.x + dx, y0=q.y0, y1=q.y1, w=q.w),
        scale=dict(
            x0=round(174.0 * 0.9966 + 0.86 + dx, 2),
            x1=round(193.0 * 0.9966 + 0.86 + dx, 2),
            y0=80.6,
            y1=180.3,
            ticks=21,
            major_every=2,
        ),
        **m(39),
    )
    P.put("key_censor", f"{s}.censor", at("censor"), s, "Censor", label="CENSOR", sublabel="REVERSE", **m(61))
    P.put("touch_strip", f"{s}.strip", at("strip"), s, "Touch strip", label="TOUCH NEEDLE", **m(60))
    P.put(
        "key_soft",
        f"{s}.bend_down",
        at("bend_dn"),
        s,
        "Pitch bend down",
        cap_text="−",
        group_label="PITCH BEND",
        sublabel="KEY",
        **m(40),
    )
    P.put(
        "key_soft",
        f"{s}.bend_up",
        at("bend_up"),
        s,
        "Pitch bend up",
        cap_text="+",
        group_label="PITCH BEND",
        sublabel="KEY",
        **m(40),
    )
    P.put("key_fx", f"{s}.key_lock", at("keylock"), s, "Key lock", cap_text="KEY LOCK", sublabel="KEY SYNC", **m(41))
    P.put("key_sync", f"{s}.sync", at("sync"), s, "Sync", cap_text="SYNC", sublabel="OFF", **m(59))
    for i, a, b, q in (
        (1, "HOT CUE", "CUE LOOP", 55),
        (2, "ROLL", "MANUAL LOOP", 54),
        (3, "SLICER", "SLICER LOOP", 53),
        (4, "SAMPLER", "PITCH PLAY", 52),
    ):
        P.put("key_fx", f"{s}.mode{i}", at(f"mode{i}"), s, f"{a.title()} pads", cap_text=a, sublabel=b, **m(q))
    P.put("key_transport", f"{s}.cue", at("cue_key"), s, "Cue", cap_text="CUE", light="#ff2a2a", **m(58))
    P.put("key_transport", f"{s}.play", at("play_key"), s, "Play / pause", cap_icon="play_pause", light=BLUE, **m(57))
    for i, a, c in zip(
        range(8),
        (None, "ON/OFF", "SAVE", "SLOT ▲", "IN", "OUT", "RELOOP", "SLOT ▼"),
        ("#ff3f9b", "#ffb04a", "#22b7ff", "#ffe94a") * 2,
    ):
        P.put("pad", f"{s}.pad{i + 1}", at(f"pad{i + 1}"), s, f"Pad {i + 1}", light=c, **m(56))
    for i, t, k in (
        (2, "ON/OFF", "ON/OFF"),
        (3, "SAVE", "SAVE"),
        (4, "SLOT ▲", "SLOTu"),
        (5, "IN", "IN"),
        (6, "OUT", "OUT"),
        (7, "RELOOP", "RELOOP"),
        (8, "SLOT ▼", "SLOTd"),
    ):
        q = T["t." + k]
        P.text(
            t,
            [round(float(q.x0) + dx, 2), round(float(q.y0), 2), round(float(q.x1) + dx, 2), round(float(q.y1), 2)],
            "M5",
            color="#3a3a40",
            on=f"{s}.pad{i}",
        )
    P.put("key_fx", f"{s}.autoloop", at("autoloop"), s, "Auto loop", cap_text="AUTOLOOP", sublabel="LOOP ACTIVE", **m(42))
    P.put("key_small", f"{s}.loop_half", at("half"), s, "Loop half", cap_text="1/2", group_label="BEAT JUMP", **m(43))
    P.put("key_small", f"{s}.loop_double", at("dbl"), s, "Loop double", cap_text="X2", group_label="BEAT JUMP", **m(43))
    P.put("key_small", f"{s}.param_left", at("par_l"), s, "Parameter down", cap_text="◄", group_label="PARAMETER", **m(51))
    P.put("key_small", f"{s}.param_right", at("par_r"), s, "Parameter up", cap_text="►", group_label="PARAMETER", **m(51))
# ---- placement: mixer ----------------------------------------------------------------------------------------------------
for c, dx in ((1, 0.0), (2, DM)):
    at = lambda f: (T[f].x + dx, T[f].y)
    m = lambda x: dict(manual_ref=str(x))
    P.put("key_load", f"mixer.load{c}", at("load"), "mixer", f"Load to deck {c}", label="LOAD", **m(28))
    P.put(
        "input_switch",
        f"mixer.input{c}",
        at("insw_win"),
        "mixer",
        f"Input and deck selector {c}",
        label=f"DECK {c}",
        positions=[f"PH/LN{c}", f"DECK {c}", f"DECK {c + 2}"],
        **m(27),
    )
    for i, q in (("trim", 34), ("hi", 35), ("mid", 35), ("low", 35)):
        P.put(
            "knob",
            f"mixer.{i}{c}",
            at(i),
            "mixer",
            f"{i.upper()}, channel {c}",
            label=i.upper(),
            scale=dict(ends=True, r_mm=9.8),
            **m(q),
        )
    P.put(
        "texture_knob",
        f"mixer.texture{c}",
        at("texture"),
        "mixer",
        f"Sound texture amount, channel {c}",
        scale=dict(arc=True, arc_r_mm=11.0, color="#2f7fd0"),
        **m(50),
    )
    P.put("key_vinyl", f"mixer.pfl{c}", at("pfl"), "mixer", f"Headphone cue, channel {c}", cap_icon="headphones", **m(44))
    q = T["fader_slot"]
    P.put(
        "fader_cap",
        f"mixer.fader{c}",
        at("fader"),
        "mixer",
        f"Channel fader {c}",
        label=("UNO", "DUE")[c - 1],
        slot=dict(x=q.x + dx, y0=q.y0, y1=q.y1, w=q.w),
        scale=dict(x0=round(204.6 + dx, 2), x1=round(228.8 + dx, 2), y0=224.2, y1=269.2, ticks=21, major_every=4),
        **m(45),
    )
    P.put(
        "meter_channel",
        f"mixer.meter{c}",
        T[f"meter{c}"],
        "mixer",
        f"Channel level {c}",
        leds=dict(
            count=10, pitch=7.03, y0=88.3, w=1.76, d=4.7, colors=["#ff3a30"] * 2 + ["#ffd21f"] * 2 + ["#38e03a"] * 6, shape="rect"
        ),
        **m(29),
    )
P.put(
    "encoder_library",
    "mixer.library",
    T["library"],
    "mixer",
    "Library, press for folder",
    label="LIBRARY",
    sublabel="BACK",
    manual_ref="31",
)
P.put(
    "knob_blue",
    "mixer.master",
    T["master"],
    "mixer",
    "Master level",
    label="MASTER",
    scale=dict(ends=True, r_mm=9.8),
    manual_ref="30",
)
P.put("knob", "mixer.booth", T["booth"], "mixer", "Booth level", label="BOOTH", scale=dict(ends=True, r_mm=9.8), manual_ref="32")
P.put(
    "knob",
    "mixer.sampler",
    T["sampler"],
    "mixer",
    "Sampler level",
    label="SAMPLER",
    scale=dict(ends=True, r_mm=9.8),
    manual_ref="33",
)
for i in ("noise", "filter", "echo", "crush"):
    P.put("key_texture", f"mixer.{i}", T[i], "mixer", f"Sound texture: {i}", cap_text=i.upper(), manual_ref="49")
P.put("key_shift", "mixer.shift", T["shift"], "mixer", "Shift", cap_text="SHIFT", manual_ref="48")
for i, x in ((1, "left"), (2, "right")):
    P.put(
        "meter_master",
        f"mixer.master_meter_{x}",
        T[f"mm{i}"],
        "mixer",
        f"Master level, {x}",
        leds=dict(count=7, pitch=7.03, y0=225.6, w=1.64, d=4.8, colors=["#ff3a30"] * 2 + ["#38e03a"] * 5, shape="rect"),
        manual_ref="46",
    )
q = T["xf_slot"]
P.put(
    "fader_cap",
    "mixer.crossfader",
    T["xfader"],
    "mixer",
    "Crossfader",
    cap=dict(
        w=drw(19.9, "M4F", "foot of the cap"),
        d=T["fader"].h,
        h=FCH,
        color="#101011",
        finish="satin",
        line=True,
        line_color="#ececee",
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=q.y, x0=q.x0, x1=q.x1, w=q.h),
    manual_ref="47",
)
# ---- placement: front and rear -------------------------------------------------------------------------------------------
ff, rr = dict(face="front", face_y=round(d - rec, 2)), dict(face="rear", face_y=round(rec, 2))
for f, i, nm, lb, r in (
    ("s_aux", "mic_aux", "Mic, off, aux", None, 10),
    ("s_rev", "reverse", "Crossfader reverse", "REVERSE", 15),
    ("s_split", "split", "Split cue", "SPLIT CUE", 19),
):
    P.put(
        "slide_switch",
        f"front.{i}",
        F[f],
        "front",
        nm,
        label=lb,
        positions=["MIC", "OFF", "AUX"] if i == "mic_aux" else ["OFF", "ON"],
        manual_ref=str(r),
        **ff,
    )
P.put(
    "rca",
    "front.aux_l",
    F["rca_l"],
    "front",
    "Aux in, left",
    label="L",
    group_label="AUX",
    style="rca_white",
    manual_ref="11",
    **ff,
)
P.put(
    "rca",
    "front.aux_r",
    F["rca_r"],
    "front",
    "Aux in, right",
    label="R",
    group_label="AUX",
    style="rca_red",
    manual_ref="11",
    **ff,
)
for f, i, nm, lb, r in (
    ("level", "mic_level", "Mic and aux level", "LEVEL", 12),
    ("tone", "tone", "Mic and aux tone", "TONE", 13),
    ("echo", "echo", "Mic echo", "MIC ECHO", 14),
    ("curve", "curve", "Crossfader curve", "CF CURVE", 16),
    ("cuemix", "cue_mix", "Headphones: cue to master", "CUE MASTER", 17),
    ("phlevel", "phones_level", "Headphones level", "LEVEL", 18),
):
    P.put("wall_knob", f"front.{i}", F[f], "front", nm, label=lb, manual_ref=str(r), **ff)
P.put("jack_635", "front.phones_635", F["jack63"], "front", "Headphones 6.35 mm", label="HEADPHONES", manual_ref="20", **ff)
P.put("jack_35", "front.phones_35", F["jack35"], "front", "Headphones 3.5 mm", group_label="HEADPHONES", manual_ref="20", **ff)
for a, b in (("r", "right"), ("l", "left")):
    u = a.upper()
    P.put(
        "jack_635",
        f"rear.booth_{a}",
        R[f"booth_{a}"],
        "rear",
        f"Booth out, {b}",
        label=u,
        group_label="BOOTH",
        manual_ref="1",
        **rr,
    )
    P.put(
        "xlr_male",
        f"rear.xlr_{a}",
        R[f"xlr_{a}"],
        "rear",
        f"Master out balanced, {b}",
        label=u,
        group_label="BALANCED OUTPUT",
        manual_ref="2",
        **rr,
    )
    for g, k, nm, r in (("mas", "master", "Master out", 3), ("c2", "ch2", "Channel 2 in", 4), ("c1", "ch1", "Channel 1 in", 4)):
        P.put(
            "rca",
            f"rear.{k}_{a}",
            R[f"{g}_{a}"],
            "rear",
            f"{nm}, {b}",
            label=u,
            group_label=dict(mas="MASTER", c2="CHANNEL 2", c1="CHANNEL 1")[g],
            style=dict(r="rca_red", l="rca_white")[a],
            manual_ref=str(r),
            **rr,
        )
for i in (1, 2):
    P.put(
        "phono_switch",
        f"rear.phono{i}",
        R[f"pl{i}"],
        "rear",
        f"Phono or line, channel {i}",
        positions=["PHONO", "LINE"],
        manual_ref="5",
        **rr,
    )
P.put("ground", "rear.ground", R["gnd"], "rear", "Ground", label="GROUND", **rr)
P.put("combo", "rear.mic", R["combo"], "rear", "Microphone in", label="MIC", manual_ref="6", **rr)
P.put("usb_b", "rear.usb", R["usb"], "rear", "USB", label="USB", manual_ref="7", **rr)
P.put("rocker", "rear.power", R["rocker"], "rear", "Power", label="POWER", manual_ref="8", **rr)
P.put("dc_in", "rear.dc", R["dc"], "rear", "DC in 5 V", label="DC IN", manual_ref="9", **rr)

# ---- printing ------------------------------------------------------------------------------------------------------------
WH, DK = "#dcdce2", "#141416"
r2 = lambda q, dx=0.0: [round(float(q.x0) + dx, 2), round(float(q.y0), 2), round(float(q.x1) + dx, 2), round(float(q.y1), 2)]


def say(t, k, dx=0.0, **a):
    P.text(t, r2(T["t." + k], dx), "M5", color=a.pop("color", WH), **a)


def tag(t, b, k, dx=0.0, **a):
    P.print("printed_box", r2(T[b], dx), "M5", color=WH, corner_r=0.5, **a)
    say(t, k, dx, color=DK)


def line(pts, wd=0.35, src="M5", dx=0.0, **a):
    p = [[round((x - 254.2) * 0.9966 + 254.2 + dx, 2), round((y + 1.12) * 0.9966, 2)] for x, y in pts]
    X, Y = [q[0] for q in p], [q[1] for q in p]
    P.print(
        "printed_line" if len(p) == 2 else "printed_path",
        [
            min(X) - (wd / 2 if min(X) == max(X) else 0),
            min(Y) - (wd / 2 if min(Y) == max(Y) else 0),
            max(X) + (wd / 2 if min(X) == max(X) else 0),
            max(Y) + (wd / 2 if min(Y) == max(Y) else 0),
        ],
        src,
        points=p,
        line_mm=wd,
        color=WH,
        **a,
    )


def ends(q, dx=0.0, top=True):
    x, y = float(q.x) + dx, float(q.y)
    P.print(
        "printed_ticks",
        [round(x - 10.4, 2), round(y - 10.4, 2), round(x + 10.4, 2), round(y + 10.4, 2)],
        "M5",
        centre=[round(x, 2), round(y, 2)],
        r0=8.9,
        r1=10.4,
        marks=[[-150, 0.5], [150, 0.5]] + ([[0, 0.45]] if top else []),
        color=WH,
        note="end marks; angles from the rear, clockwise",
    )


for n, dx in ((1, 0.0), (2, float(DX))):
    for t, k in (
        ("ASSIGN", "ASSIGN"),
        ("1", "1"),
        ("2", "2"),
        ("3", "3"),
        ("BEATS", "BEATS"),
        (f"FX {n}", "FX1"),
        ("GRID", "GRID"),
        ("−", "MINUS"),
        ("+", "PLUS"),
        ("CENSOR", "CENSOR"),
        ("TOUCH", "TOUCH"),
        ("NEEDLE", "NEEDLE"),
        ("PITCH BEND", "PITCHBEND"),
        ("KEY", "KEY"),
        ("KEY SYNC", "KEYSYNC"),
        ("PITCH PLAY", "PITCHPLAY"),
        ("PARAMETER", "PARAMETER"),
        ("1", "P1"),
    ):
        say(t, k, dx)
    for t, b, k in (
        ("DECK 3", "box_d3", "DECK3"),
        ("DECK 4", "box_d4", "DECK4"),
        ("FX SELECT", "box_sel1", "FXSEL1"),
        ("FX SELECT", "box_sel2", "FXSEL2"),
        ("FX SELECT", "box_sel3", "FXSEL3"),
        ("FX MODE", "box_mode", "FXMODE"),
        ("SET", "box_set", "SET"),
        ("CLEAR", "box_clear", "CLEAR"),
        ("RANGE", "box_range", "RANGE"),
        ("REVERSE", "box_rev", "REVERSE"),
        ("OFF", "box_off", "OFF"),
        ("CUE LOOP", "box_cl", "CUELOOP"),
        ("MANUAL LOOP", "box_ml", "MANUALLOOP"),
        ("SLICER LOOP", "box_sl", "SLICERLOOP"),
        ("LOOP ACTIVE", "box_la", "LOOPACTIVE"),
        ("BEAT JUMP", "box_bj", "BEATJUMP"),
    ):
        tag(t, b, k, dx)
    if n == 1:
        tag("QUANTIZE", "box_quant", "QUANTIZE")
    else:
        P.print("printed_box", r2(T["box_quant"], dx), "M5", color=WH, corner_r=0.5)
        P.text("PANEL", r2(T["t.QUANTIZE_r"]), "M5", color=DK)
    q = T["t.P2"]
    P.print(
        "printed_box",
        [
            round(float(q.x0) + dx - 0.65, 2),
            round(float(q.y0) - 0.55, 2),
            round(float(q.x1) + dx + 0.65, 2),
            round(float(q.y1) + 0.55, 2),
        ],
        "M5",
        color=WH,
        corner_r=0.4,
    )
    say("2", "P2", dx, color=DK)
    for b in ("box_key", "box_ksync", "box_pp"):
        P.print("printed_frame", r2(T[b], dx), "M5", color=WH, line_mm=0.3, corner_r=0.5)
    for a in (T[k] for k in ("fx1", "fx2", "fx3")):
        ends(a, dx)
    line([(17.0, 9.3), (12.35, 9.3), (12.35, 49.1), (36.55, 49.1), (36.55, 9.3), (32.0, 9.3)], 0.45, dx=dx)
    line([(178.7, 39.9), (170.2, 39.9), (170.2, 55.4), (197.0, 55.4), (197.0, 39.9), (188.9, 39.9)], 0.4, dx=dx)
    for a, b in ((38.4, 49.8), (74.0, 79.0), (102.6, 107.6), (131.2, 136.2)):
        line([(a, 41.8), (b, 41.8)], 0.3, dx=dx)
    line([(159.4, 41.8), (164.1, 37.1), (164.1, 15.1), (167.7, 15.1)], 0.3, dx=dx)
    line([(165.0, 61.85), (171.8, 61.85)], 0.3, dx=dx)
    line([(153.7, 207.5), (163.4, 207.5), (163.4, 222.8), (150.7, 222.8)], 0.35, dx=dx)
    line([(159.2, 299.5), (163.0, 299.5)], 0.35, dx=dx)
    line([(167.4, 259.4), (164.1, 259.4), (164.1, 291.0), (193.0, 291.0), (193.0, 259.4), (189.7, 259.4)], 0.35, dx=dx)
    for i in range(21):
        y = 80.0 + 5.0 * i
        o = 0.4 if i % 2 == 0 else 0.25
        for a, b in ((174.0, 181.0), (186.0, 193.0)):
            line([(a, y), (b, y)], o, dx=dx)
    x0, x1, y0, y1 = float(T["strip"].x) - 50.2 + dx, float(T["strip"].x) + 50.2 + dx, 222.4, 225.4
    P.print(
        "printed_lines",
        [round(x0, 2), y0, round(x1, 2), y1],
        "M5",
        points=[[round(x0 + 4.016 * i, 2), y0, round(x0 + 4.016 * i, 2), y1] for i in range(1, 25)],
        line_mm=0.3,
        color="#c9c9ce",
        level=-2.0,
        note="marks on the floor of the strip",
    )
    for x in (x0, x1):
        P.print(
            "printed_icon",
            [round(x - 0.55, 2), y0, round(x + 0.55, 2), y1],
            "M5",
            icon="slim triangle, point to the rear",
            outline=[[round(x - 0.55, 2), y1], [round(x, 2), y0], [round(x + 0.55, 2), y1]],
            color="#c9c9ce",
            level=-2.0,
        )
    P.brand(r2(T["jog_logo"], dx), "M5", "maker sign in the hub of the jog, lit", level=15.5)
for t, k in (
    ("LOAD", "LOAD1"),
    ("LOAD", "LOAD2"),
    ("DECK 1", "DECK1b"),
    ("DECK 2", "DECK2b"),
    ("PH/LN1", "PHLNDECK3"),
    ("DECK 3", "DECK3b"),
    ("PH/LN2", "PHLNDECK4"),
    ("DECK 4", "DECK4b"),
    ("LIBRARY", "LIBRARY"),
    ("MASTER", "MASTER"),
    ("BOOTH", "BOOTH"),
    ("SAMPLER", "SAMPLER"),
    ("TRIM", "TRIM"),
    ("HI", "HI"),
    ("MID", "MID"),
    ("LOW", "LOW"),
    ("TRIM", "TRIM2"),
    ("HI", "HI2"),
    ("MID", "MID2"),
    ("LOW", "LOW2"),
    ("UNO", "UNO"),
    ("DUE", "DUE"),
):
    say(t, k)
tag("BACK", "box_back", "BACK")
for i in ("trim", "hi", "mid", "low"):
    ends(T[i])
    ends(T[i], DM)
for i in ("master", "booth", "sampler"):
    ends(T[i])
for dx in (0.0, DM):
    x, y = float(T["texture"].x) + dx, float(T["texture"].y)
    P.print(
        "printed_arc",
        [round(x - 11.8, 2), round(y - 11.8, 2), round(x + 11.8, 2), round(y + 11.8, 2)],
        "M5",
        centre=[round(x, 2), round(y, 2)],
        r_outer=11.8,
        w_centre=1.6,
        w_ends=1.6,
        arcs=[dict(a0=-150, a1=150)],
        color="#2f7fd0",
        note="blue ring, open toward the player",
    )
    for i in range(21):
        yy = 223.8 + 2.26 * i
        o = 0.35 if i % 4 == 0 else 0.22
        for a, b in ((204.6, 215.2), (218.1, 228.8)):
            line([(a, yy), (b, yy)], o, dx=dx)
for p in (
    [(226.9, 169.0), (228.9, 167.1), (240.8, 167.1)],
    [(226.9, 186.1), (228.9, 188.1), (240.8, 188.1)],
    [(281.7, 169.0), (279.7, 167.1), (267.7, 167.1)],
    [(281.7, 186.1), (279.7, 188.1), (267.7, 188.1)],
):
    line(p, 0.3)
for x, a, b, o in (
    (202.1, 12.9, 277.4, 0.55),
    (306.5, 12.9, 277.4, 0.55),
    (235.7, 48.9, 78.0, 0.4),
    (272.9, 48.9, 78.0, 0.4),
    (235.7, 193.9, 277.4, 0.4),
    (272.9, 193.9, 277.4, 0.4),
):
    line([(x, a), (x, b)], o)
for x in (231.75, 254.3, 276.9):
    line([(x, 285.2), (x, 294.5)], 0.35)
    line([(x, 298.4), (x, 308.0)], 0.35)
P.brand(r2(T["t.SERATO"]), "M5", "software partner logo above the crossfader")
P.brand(r2(T["t.MIXARS"]), "M5", "maker logo")
P.brand(r2(T["t.PRIMO"]), "M5", "model name lettering")
# front
fz = lambda k, A=F: [
    round(float(A["t." + k].x0), 2),
    round(float(A["t." + k].z0), 2),
    round(float(A["t." + k].x1), 2),
    round(float(A["t." + k].z1), 2),
]
for t, r in (("MIC", [80.8, 10.85, 85.2, 12.5]), ("OFF", [86.6, 10.85, 91.4, 12.5]), ("AUX", [93.0, 10.85, 98.1, 12.5])):
    P.text(
        t, r, "FRONT", face="front", color=WH, c="photo", tol=0.4
    )  # 2 to 3 mm further right on the real unit than on the drawing
for t, k in (
    ("L", "L"),
    ("AUX", "AUX2"),
    ("R", "R"),
    ("MIC/AUX", "MIC/AUX"),
    ("LEVEL", "LEVEL"),
    ("TONE", "TONE"),
    ("MIC ECHO", "MICECHO"),
    ("REVERSE", "REVERSE"),
    ("OFF", "OFF2"),
    ("ON", "ON2"),
    ("CF CURVE", "CFCURVE"),
    ("CUE MASTER", "CUEMASTER"),
    ("LEVEL", "LEVEL2"),
    ("SPLIT CUE", "SPLITCUE"),
    ("OFF", "OFF3"),
    ("ON", "ON3"),
    ("HEADPHONES", "HEADPHONES"),
):
    P.text(t, fz(k), "M4F", face="front", color=WH)
P.print(
    "printed_icon",
    fz("ICO1"),
    "M4F",
    face="front",
    icon="two crossing curves",
    line_mm=0.35,
    outlines=[
        [[311.9, 10.3], [313.4, 9.9], [314.8, 8.9], [316.2, 7.9]],
        [[316.2, 10.3], [314.7, 9.9], [313.3, 8.9], [311.9, 7.9]],
    ],
    color=WH,
)
P.print(
    "printed_icon",
    fz("ICO2"),
    "M4F",
    face="front",
    icon="sharp curve",
    line_mm=0.35,
    outlines=[[[322.1, 7.9], [323.7, 10.3], [325.9, 10.3], [327.5, 7.9]]],
    color=WH,
)
for k in ("level", "tone", "echo", "curve", "cuemix", "phlevel"):
    x, z = float(F[k].x), float(F[k].z)
    P.print(
        "printed_arc",
        [round(x - 7.1, 2), round(z - 7.1, 2), round(x + 7.1, 2), round(z + 7.1, 2)],
        "M4F",
        face="front",
        centre=[x, z],
        r_outer=7.1,
        w_centre=0.4,
        w_ends=0.4,
        arcs=[dict(a0=a, a1=a + 26) for a in range(-145, 145, 29)],
        ticks=11,
        color=WH,
        note="ring in ten pieces with eleven short ticks outside; angles from the top",
    )
P.print(
    "printed_path",
    [431.3, 7.6, 446.8, 14.6],
    "M4F",
    face="front",
    points=[[431.3, 9.3], [431.3, 7.6], [446.75, 7.6], [446.75, 14.5]],
    line_mm=0.35,
    color=WH,
)
P.brand(fz("SERATO"), "M4F", "software partner logo", face="front")
P.brand(fz("MIXARS"), "M4F", "maker logo", face="front")
# rear
for t, k in (
    ("R", "R1"),
    ("L", "L1"),
    ("PH/LN", "PHLN"),
    ("MIC", "MIC"),
    ("USB", "USB"),
    ("POWER", "POWER"),
    ("DC IN", "DCIN"),
    ("GROUND", "GROUND"),
    ("R", "R2"),
    ("L", "L2"),
    ("PH/LN", "PHLN2"),
    ("R", "R3"),
    ("L", "L3"),
    ("MASTER", "MASTER"),
    ("R", "R4"),
    ("L", "L4"),
    ("BALANCED OUTPUT", "BALANCEDOUTPUT"),
    ("R", "R5"),
    ("L", "L5"),
    ("BOOTH", "BOOTH"),
):
    P.text(t, fz(k, R), "M4R", face="rear", color=WH)
for t, r in (
    ("PHONO", [265.2, 12.5, 272.8, 14.0]),
    ("LINE", [258.9, 12.5, 263.7, 14.0]),
    ("PHONO", [245.0, 12.5, 252.7, 14.0]),
    ("LINE", [238.8, 12.5, 243.5, 14.0]),
):
    P.text(t, r, "REAR", face="rear", color=WH, c="photo", tol=0.5)  # real unit; the drawing has them 1 to 5 mm away
for i in ("1", "2"):
    q = R[f"box_c{i}"]
    P.print("printed_box", [q.x0, q.z0, q.x1, q.z1], "M4R", face="rear", color=WH, corner_r=0.3)
    P.text(f"CHANNEL {i}", fz(f"CHANNEL{i}", R), "M4R", face="rear", color=DK)
P.print(
    "printed_line", [234.2, 17.7, 240.0, 18.0], "M4R", face="rear", points=[[234.2, 17.85], [240.0, 17.85]], line_mm=0.3, color=WH
)
P.print(
    "printed_line", [268.6, 17.2, 274.4, 17.5], "M4R", face="rear", points=[[268.6, 17.35], [274.4, 17.35]], line_mm=0.3, color=WH
)
P.print(
    "printed_path",
    [320.2, 5.4, 368.2, 9.4],
    "M4R",
    face="rear",
    points=[[368.2, 5.5], [320.2, 5.5], [320.2, 9.4]],
    line_mm=0.35,
    color=WH,
)
P.print("printed_icon", fz("WEEE", R), "M4R", face="rear", icon="crossed-out waste bin mark", color=WH)
P.print("printed_box", fz("BAR", R), "M4R", face="rear", color=WH)
P.print("printed_icon", fz("CE", R), "M4R", face="rear", icon="approval mark: two round open letters (leave plain)", color=WH)
P.brand(fz("PRIMO", R), "M4R", "model name lettering", face="rear")

# ---- words -----------------------------------------------------------------------------------------------------------------
P.gaps = [
    "Listed size 540 x 330 x 60 mm is wrong: the manual gives 508.4 x 330.7 x 65.6 mm.",
    "No picture of the bottom, of the left or right end straight on or of the inside was found. Searched: the maker site, Serato, bonedo, digitaldjtips, virtualdj, shop pages, used-gear listings (fetch.py used, search) and the web. So the depth position of the feet, the bottom plate, vents and label, stay estimates. The two steps in both ends are read from the outline in three solved pictures; how high they go is an estimate.",
    "No service manual, exploded view or spare part list was found; how the pieces are screwed together is not known.",
    "Early pictures (2016 show, some shops) show another print: maker name and model name stand elsewhere, a lighter blue. This packet follows the manual and the unit in the test at bonedo.de.",
    "MASTER knob: blue ring on the tested unit, white on the maker and Serato pictures. The packet uses blue.",
    "FX and mixer knobs: the drawing (and the published 65.6 mm) has their pointer at 65.5 mm above the desk; in three solved pictures they end about 1 mm lower. The packet uses the pictures.",
    "The words MIC OFF AUX (front) and PHONO LINE (rear, twice) stand 1 to 5 mm away from the drawing on the tested unit; the packet uses the unit.",
    "Front knobs: length from the top drawing, which agrees with the published depth; the front picture of the test would also allow about 2 mm less.",
    "Bottom plate: width and depth only follow from the case, because no picture of the underside was found; the two references are two pages of the same manual.",
    "How deep the CUE and PLAY trays, the touch strip and the key wells go is read from pictures at an angle or estimated.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller: black brushed aluminium top in a black plastic case, blue lit keys, white-ringed knobs, 16 RGB pads.",
    start_from="Any finished two-deck controller with small jogs, such as the DDJ-SB3; the layout here is wider and carries full XLR, RCA and jack sockets at the rear.",
    new_shapes=[
        "Jog rim with 30 three-sided scoops, light ring and black spun plate.",
        "Case whose corners stand out while front, rear and ends step in.",
        "Both ends: field and hand grip as two shallow steps.",
        "CUE and PLAY: square keys with a clear raised frame in a black tray.",
        "Knobs with a flat coloured ring and a raised pointer rib in the same colour.",
    ],
    build_order=[
        "Case, panels, top plate, feet.",
        "Jog, strip, sliders.",
        "Keys and pads.",
        "Knobs.",
        "Sockets and switches.",
        "Print.",
    ],
    watch_out=[
        "All light is blue but CUE (red), SHIFT (white), pads (any colour) and the meters.",
        "The sockets stand on panels that lie behind the case corners.",
    ],
)
P.play = [
    "FX: three knobs with ON keys, BEATS encoder, TAP; ASSIGN sends the unit to a deck.",
    "Jog: scratch on the plate, nudge on the rim; VINYL switches it.",
    "Touch strip: needle search through the track.",
    "HOT CUE, ROLL, SLICER, SAMPLER choose what the eight pads do; with SHIFT the second name.",
    "NOISE, FILTER, ECHO, CRUSH choose the sound texture; the knob under the EQ sets how much.",
    "AUTOLOOP, 1/2, X2: loop on and its length. PARAMETER steps the pad setting.",
    "LOAD and LIBRARY bring tracks to a deck; the switch under LOAD chooses phono/line or a deck.",
    "SHIFT gives every key its second use.",
]
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "FLAT",
        "work/flat.json",
        note="Picture taken from only about 0.6 m above the top: raised pieces look larger and stand further out. The outlines were moved for that, with the scale taken from printed letters. The automatic edge search is misled by glowing keys, white knob rings and the leaning jog rim, so many of its misses are false; looked at by eye, key, pad, slider, meter and knob outlines lie on their edges within about 0.3 mm.",
    )
for k, f in (("HERO", "hero"), ("SERA", "sera"), ("RIGHT", "right"), ("REAR", "rear"), ("FRONT", "front")):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
