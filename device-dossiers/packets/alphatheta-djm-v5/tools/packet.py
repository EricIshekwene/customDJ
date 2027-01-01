"""AlphaTheta DJM-V5 packet. Run:  /home/user/envs/measure/bin/python tools/packet.py [out folder]   (needs the private raw folder; see sources.json)
x right, y toward the player (0 = rear edge of the top plate), z above the desk, h above the top face.
Kinds of numbers: drw = the manual's own vector drawing (302.0 x 437.5 x 107.9 mm come out of it exactly), photo = the maker's straight 3300 px pictures laid flat
at 6.9 px per mm (top) and 9.9 px per mm (front, rear), or an angled picture with a solved camera, pub = printed by the maker, est = my guess with its reason.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "alphatheta-djm-v5"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ==== 1. sources ==========================================================================================================
M = "manual/AlphaTheta_DJM-V5_User_Manual.pdf"
P.source("TOP_D", M, page=9, title="User manual p.9: top panel drawing", tag="drw", tol=0.1)
P.source("FRONT_D", M, page=10, title="User manual p.10: front panel drawing", tag="drw", tol=0.1)
P.source("REAR_D", M, page=11, title="User manual p.11: rear panel drawing", tag="drw", tol=0.1)
P.source("SPEC", M, page=58, title="User manual p.58: specifications")
P.source("TERM", M, page=61, title="User manual p.61-62: terminals")
P.source("CTRL", M, page=26, title="User manual p.26-47: what every control does")
for k, n, t in (
    ("HERO", "02", "three-quarter view from the front right, 3300 px"),
    ("HERO2", "01", "from the front and above, 3300 px"),
    ("TOP", "03", "straight from above, 3300 px"),
    ("FRONT", "04", "straight from the front, 3300 px"),
    ("REAR", "05", "straight from behind, 3300 px"),
):
    P.source(k, f"alphatheta_djmv5-product-specification-image-{n}.webp", title=f"Maker render, {t}", tag="photo", tol=0.1)
for k, f, t in (
    ("R_REAR", "futurecdn_4TJWapwkke96eN3FKXUgdL.jpg", "rear and left wall"),
    ("R_FILTER", "futurecdn_EiwPuLeq7yAyyp7rrSzUsS.jpg", "FILTER and SEND knobs, CUE keys"),
    ("R_MIX", "futurecdn_NdGbghTiNjuJ3wYTNwmxDG.jpg", "TIME, SIZE and PARAMETER knobs, MASTER MIX fader"),
    ("R_BOOTH", "futurecdn_S78kWuE4JxtKm3Q6SPKdbS.jpg", "BOOTH part, CH FADER switch"),
    ("R_PHONES", "futurecdn_YaznrzAURK286sP75JEEQS.jpg", "HEADPHONES part"),
    ("R_INPUT", "futurecdn_dikbP485kkcS3VGR8riXsS.jpg", "input switches, TRIM, COMP"),
    ("R_EQ", "futurecdn_dxMS32B8w9JJZzWAzmzHEG.jpg", "channel strips"),
    ("R_FADER", "futurecdn_efJGQQqLXnXB954wJPVQsS.jpg", "channel faders"),
    ("R_METER", "futurecdn_g6YQK69Y3q9vLNNbXQgWsS.jpg", "master meter, SOURCE window, CH SELECT"),
    ("R_MIC", "futurecdn_msTyKWVJHMJoMVZS77ZqEG.jpg", "MIC part"),
    ("R_SEND", "futurecdn_vunStjTbk9TPFkBMidurEG.jpg", "SEND keys and display"),
    ("R_USB", "futurecdn_wpPmmmMTHkimaY4fm3NcEG.jpg", "MULTI I/O socket"),
    ("R_EQ2", "futurecdn_z6hj8fNaVs8AMPrYqEZ3tS.jpg", "EQ knobs and meters"),
):
    P.source(k, f, title=f"Magazine photo of a review unit: {t}", tag="photo", tol=0.3)
P.source(
    "L_PHONES",
    "exactdn_DJM-V5_LifestyleImages_03_HR_7818x5215-2048x1366.jpg",
    title="Maker photo of a real unit: HEADPHONES part, SonicLink field lit, front edge",
    tag="photo",
    tol=0.3,
)
P.source(
    "L_FRONT",
    "alphatheta_DJM-V5-news-04.jpg",
    title="Maker photo of a real unit: front face with the touch area",
    tag="photo",
    tol=0.5,
)
P.source(
    "L_SEND", "alphatheta_DJM-V5-news-03.jpg", title="Maker photo of a real unit: SEND keys and display lit", tag="photo", tol=0.5
)
P.source(
    "USED",
    "marktplaats_cb65cda3-bf44-472b-a4aa-b13dedf975cf.jpg",
    title="Listing photo of a used unit from above, switched off",
    tag="photo",
    tol=0.6,
)
P.source(
    "XRAY",
    "alphatheta_DJM-V5_News_01_LR_1440x1440.jpg",
    title="Maker picture, see-through case: boards and wells inside",
    tag="photo",
    tol=2,
)
T, F, R = P.drawing("work/top.json", "TOP_D"), P.drawing("work/front.json", "FRONT_D"), P.drawing("work/rear.json", "REAR_D")
WT, WR = [
    json.load(open(f"{P.raw}/work/words-{f}.json")) for f in ("top", "rear")
]  # exact bounds of every printed letter group on the straight pictures, by number

# ---- small helpers -------------------------------------------------------------------------------------------------------
dt = lambda v, how, tol=0.1: drw(v, "TOP_D", how, tol)
df = lambda v, how, tol=0.1: drw(v, "FRONT_D", how, tol)
dr = lambda v, how, tol=0.1: drw(v, "REAR_D", how, tol)
top = lambda v, how, tol=0.1: photo(v, "TOP", how, tol)  # read on the straight top picture
fro = lambda v, how, tol=0.1: photo(v, "FRONT", how, tol)  # ... front picture
rea = lambda v, how, tol=0.15: photo(v, "REAR", how, tol)  # ... rear picture
her = lambda v, how, tol=0.2: photo(v, "HERO", how, tol)  # ... angled picture, through its solved camera
r2 = lambda v: round(float(v), 2)
SIN, COS = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))


def circ(x, y, dia, n=40):
    return [[r2(x + dia / 2 * math.sin(2 * math.pi * i / n)), r2(y - dia / 2 * math.cos(2 * math.pi * i / n))] for i in range(n)]


def rr(x, y, w, d, r, n=5):
    """rounded rectangle round (x, y)"""
    r = min(r, w / 2 - 0.01, d / 2 - 0.01)
    return [
        [r2(x + sx * (w / 2 - r) + r * COS(a + 90 * i / n)), r2(y + sy * (d / 2 - r) + r * SIN(a + 90 * i / n))]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


def moved(points, dx, dy):
    return [[r2(x + dx), r2(y + dy)] for x, y in points]


def rows(*q):
    return [[float(a), r2(b)] for a, b in q]


def flutes(angles, cutter_r, z0, v0, z1, v1):
    """round grooves down the side of a knob: v0, v1 = distance of the groove's floor from the axis at the heights z0 and z1"""
    out = []
    for a in angles:
        s, c = SIN(a), -COS(a)
        a0, a1 = v0 + cutter_r, v1 + cutter_r
        L = math.hypot(z1 - z0, a1 - a0)
        out.append(
            dict(
                cyl=[r2(2 * cutter_r), r2(L)],
                at=[r2(a0 * s), r2(a0 * c), r2(z0)],
                axis=[round((a1 - a0) * s, 4), round((a1 - a0) * c, 4), r2(z1 - z0)],
                cut=True,
            )
        )
    return out


def pointer(line, w, colour="#f2f2f2", angle=0):
    """a raised white line: its side view [distance from the axis, height], as wide as w, turned to its angle"""
    return dict(pts=[[r2(-a), r2(b)] for a, b in line], d=w, turn=90 + angle, colour=colour)


ALL11 = [30 * i for i in range(1, 12)]  # eleven grooves: the twelfth place belongs to the pointer


def cross(a, w, z, deep, turn=0):
    return [
        dict(box=[a, w, deep + 1], at=[0, 0, r2(z - deep)], turn=turn, cut=True),
        dict(box=[w, a, deep + 1], at=[0, 0, r2(z - deep)], turn=turn, cut=True),
    ]


# ==== 2. body =============================================================================================================
W, D = pub(302.0, "SPEC", "the drawing gives 302.0"), dt(
    423.8, "rear edge of the top plate to the face of the front panel; with the ground posts 437.5 as published", 0.15
)
H, FOOT = fro(87.5, "desk to the top face, on the front and the rear picture"), fro(2.1, "desk to the underside of the case")
Hf, Df, Wf = float(H), float(D), float(W)
PL = 2.0
HB = Hf - PL  # thickness of the two top plates, height of their underside
P.identity = dict(
    brand="AlphaTheta",
    model="DJM-V5",
    maker="AlphaTheta Corporation (formerly Pioneer DJ)",
    category="mixer",
    decks=0,
    mixer_channels=3,
    year_released=pub(2026, "SPEC", "pictures dated November and December 2025, reviews of January 2026"),
    status="current",
    sister_units=["DJM-V10", "DJM-V10-LF"],
    naming='Show as "in the style of a compact 3-channel club mixer"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(2.0, "rear corners of the top plate; the front corners belong to the front panel (3.6)", 0.3),
    published=dict(
        width_mm=pub(302.0, "SPEC"),
        depth_mm=pub(437.5, "SPEC", "with the ground posts at the rear"),
        height_mm=pub(107.9, "SPEC", "desk to the pointer of the EQ knobs"),
        weight_kg=pub(8.0, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=fro(107.9, "desk to the pointer of the EQ knobs"),
        depth_with_ground_posts_mm=dt(437.5, "outer face of the posts to the front face"),
        case_underside_above_desk_mm=FOOT,
        top_plate_thickness_mm=fro(PL, "edge of the plate on the front and rear picture"),
        top_plate_depth_mm=top(418.4, "rear edge to the joint with the front panel"),
    ),
    feet=dict(count=4),
    engine=dict(
        body_color="#0d0d0e",
        face_color="#111112",
        top_color="#18181a",
        legend_color="#e6e6e6",
        legend_dim_color="#b9b9b9",
        top_roughness=0.5,
        top_metalness=0.25,
    ),
    seams=[dict(y=286.5, x0=89.1, x1=222.9)],
)
P.materials = [
    dict(
        part="top panel and fader panel",
        material="aluminium or steel plate, 2.0 mm (est)",
        finish="black paint with a fine grain and small bright metal flakes, satin",
        color="#18181a",
        src="HERO",
    ),
    dict(part="case", material="sheet steel, painted", finish="satin black, smooth", color="#0d0d0e", src="R_REAR"),
    dict(
        part="front panel",
        material="thick aluminium or plastic part with rounded corners (est)",
        finish="satin black, printed logo, one gloss window",
        color="#0d0d0e",
        src="HERO",
    ),
    dict(
        part="rear panel",
        material="sheet steel, painted",
        finish="satin black with light grey printed frames",
        color="#101011",
        src="R_REAR",
    ),
    dict(
        part="SEND field and SonicLink field",
        material="acrylic or polycarbonate, printed from behind (est)",
        finish="high gloss black",
        color="#050506",
        src="R_SEND",
    ),
]
P.specs = dict(
    power_w=pub(47, "SPEC"),
    standby_w=pub(0.3, "SPEC", "switched off"),
    mains="AC 110 to 240 V, 50/60 Hz",
    weight_kg=8.0,
    channels="3 stereo channels plus MIC and MULTI I/O",
    multi_io="USB type C on the top, 5 V / 3 A",
    computer="USB type C at the rear",
    network="LAN socket for PRO DJ LINK",
    wireless="SonicLink headphones, 2.4 GHz; touch area on the front to pair",
    phones="6.35 mm and 3.5 mm on the top",
)
P.io = [
    dict(panel="rear", what=w, count=n)
    for w, n in (
        ("CH PHONO in, RCA pair", 3),
        ("CH LINE in, RCA pair", 3),
        ("MIC in, XLR and 6.35 mm combination socket", 1),
        ("MULTI I/O RETURN, 6.35 mm TS", 2),
        ("MULTI I/O SEND, 6.35 mm TS", 2),
        ("REC OUT, RCA pair", 1),
        ("MASTER out, XLR", 2),
        ("BOOTH out, 6.35 mm TRS", 2),
        ("LINK, RJ45", 1),
        ("USB type C for a computer", 1),
        ("SIGNAL GND post", 2),
        ("AC IN, IEC", 1),
    )
] + [
    dict(panel="top", what="PHONES 6.35 mm", count=1),
    dict(panel="top", what="PHONES 3.5 mm", count=1),
    dict(panel="top", what="MULTI I/O, USB type C under a lid", count=1),
]
P.check("width, drawing", 302.0, 302.0, "SPEC", 0.3)
P.check("depth with ground posts, drawing", 437.5, 437.5, "SPEC", 0.3)
P.check("depth with ground posts, straight top picture scaled by the width", 437.7, 437.5, "SPEC", 0.3)
P.check("overall height, front picture scaled by the width", 107.8, 107.9, "SPEC", 0.3)
P.check("overall height, front drawing", 107.9, 107.9, "SPEC", 0.3)

# ==== 3. case =============================================================================================================
MAIN_HOLES, FAD_HOLES, FRONT_HOLES, REAR_HOLES = (
    [],
    [],
    [],
    [],
)  # filled by hole(), window() and rhole(): every opening of the panels
SX0, SX1, SY = 89.35, 222.65, 286.2  # joint round the fader panel
MAIN_OUT = [
    [2, 0],
    [300, 0],
    [301.4, 0.6],
    [302, 2],
    [302, 418.4],
    [SX1 + 0.25, 418.4],
    [SX1 + 0.25, SY - 0.25],
    [SX0 - 0.25, SY - 0.25],
    [SX0 - 0.25, 418.4],
    [0, 418.4],
    [0, 2],
    [0.6, 0.6],
]
FAD_OUT = [[SX0, SY], [SX1, SY], [SX1, 418.4], [SX0, 418.4]]
MC, FC = (151.0, 209.2), (156.0, 352.3)  # own zero points of the two plates


def hole(points, fader=False):
    (FAD_HOLES if fader else MAIN_HOLES).append(moved(points, -(FC if fader else MC)[0], -(FC if fader else MC)[1]))


SIDE = (
    json.load(open(f"{P.raw}/work/side.json"))
    if os.path.exists(f"{P.raw}/work/side.json")
    else dict(right=[[100, 70]], left=[[100, 70]], vents=[])
)
REAR_Y = SIDE.get("rear_y", 1.5)  # face of the rear panel behind the edge of the top plate
CD = 417.8
CY = r2(0.5 + CD / 2)  # case: rear flange to the joint with the front panel
SLITS = [
    dict(box=[8, SIDE.get("vent_w", 0.8), r2(z1 - z0)], at=[s * 150.5, r2(y - CY), r2(z0)], cut=True)
    for s in (1, -1)
    for y, z0, z1 in SIDE["vents"]
]
P.part(
    "case",
    "Case: bottom and both side walls",
    "chassis",
    dict(
        w=fro(301.0, "walls at x 0.5 and 301.5"),
        d=top(CD, "rear flange to the joint with the front panel", 0.6),
        h=fro(83.4, "underside at 2.1 to the plate edge at 85.5"),
    ),
    dims=dict(
        lower_edge_r=rea(0.6, "round lower edges", 0.2),
        rear_flange_w=rea(4.5, "the walls are folded round the rear corners: x 0.5 to 5"),
        rear_tab_w=rea(13.0, "tab beside the flange, x 5 to 18"),
        rear_tab_h=rea(7.3, "tab, z 78 to 85.3"),
        wall=rea(0.65, "folded edge at the lower rear corners", 0.15),
        slit_count=photo(18, "R_REAR", "upright slits in each wall, counted", 1),
        slit_pitch=photo(4.6, "R_REAR", "laid onto the screw places of the wall", 0.15),
        slit_h=photo(13.8, "R_REAR", "z 12.5 to 26.3", 2),
        slit_w=est(0.8, "dark line about as wide as the drawn gap on the photo, too thin to measure", 0.3),
        screw_rim_dia=her(10.0, "dished hole round each wall screw", 0.6),
    ),
    profile=dict(
        kind="solids",
        what="tray: bottom, two walls, flanges round the rear corners; heights count from the desk",
        solids=[
            dict(
                pts=[
                    [-150.5, 85.5],
                    [-150.5, 2.7],
                    [-150.32, 2.28],
                    [-149.9, 2.1],
                    [149.9, 2.1],
                    [150.32, 2.28],
                    [150.5, 2.7],
                    [150.5, 85.5],
                ],
                d=CD,
            ),
            dict(box=[299.7, CD - 0.65, 90], at=[0, 0.65, 2.75], cut=True),
        ]
        + [dict(box=[292.0, 6, 90], at=[0, r2(-CD / 2), 2.6], cut=True)]
        + [dict(box=[13.0, 0.65, 7.4], at=[s * 139.5, r2(-CD / 2 + 0.33), 78.0]) for s in (1, -1)]
        + [
            dict(cyl=[11.4, 2.95], at=[s * 147.5, r2(y - CY), r2(z)], axis=[s, 0, 0])
            for s, k in ((1, "right"), (-1, "left"))
            for y, z in SIDE[k]
        ]
        + [
            dict(
                rz=[[0, -2.5], [3.4, -2.5], [3.4, -1.0], [5.0, 0], [5.0, 1.0], [0, 1.0]],
                at=[s * 150.5, r2(y - CY), r2(z)],
                axis=[s, 0, 0],
                cut=True,
            )
            for s, k in ((1, "right"), (-1, "left"))
            for y, z in SIDE[k]
        ]
        + SLITS,
        c="photo",
        src="FRONT",
        tol=0.2,
        base="the desk; zero point = x 151, y " + str(CY),
    ),
    look=dict(type="chassis"),
    material="sheet steel, painted",
    colour="#0d0d0e",
    finish="satin black, smooth",
    detail=[
        "One folded sheet: bottom and both side walls.",
        "Six screws in each side wall: a pair near the rear, in the middle and near the front, each in a dished hole 10 mm wide; the heads lie only about 0.5 mm under the wall.",
        "A row of 18 thin upright slits for air in the lower rear part of each wall.",
        "At the rear the walls turn round the corner and carry a small tab at the top.",
    ],
    refs=[
        ("HERO", "right wall with its sunk screws"),
        ("R_REAR", "left wall with slits and rear corner"),
        ("FRONT", "outline"),
        ("REAR", "flanges and tabs"),
        ("XRAY", "thin walls"),
    ],
    build=["Fold a tray out of 0.65 mm sheet.", "Round the two lower long edges.", "Dished screw holes.", "Cut the slits."],
    unknown=["underside: vents, screws and label (no picture of the bottom was found)", "exact width of the slits"],
)
SPLIT = [
    [-151, 40.6],
    [-77.77, 40.6],
    [-76.9, 40.3],
    [-52.0, 26.0],
    [-51.0, 25.7],
    [51.0, 25.7],
    [52.0, 26.0],
    [76.9, 40.3],
    [77.77, 40.6],
    [151, 40.6],
]
STEP = SIDE.get("step", 0.5)
FP = [[-151, 5.4], [-151, 3.6]] + [[r2(-151 + 3.6 - 3.6 * COS(a)), r2(3.6 - 3.6 * SIN(a))] for a in (22.5, 45, 67.5, 90)]
FPLAN = (
    lambda w, y0: [[-w, min(0, r2(5.3 + y0 - 3.6))], [-w, r2(5.4 + y0 - 3.6)]]
    + [[r2(-w + 3.6 - 3.6 * COS(a)), r2(5.4 + y0 - 3.6 + 3.6 * SIN(a))] for a in (22.5, 45, 67.5, 90)]
    + [[r2(w - 3.6 + 3.6 * SIN(a)), r2(5.4 + y0 - 3.6 + 3.6 * COS(a))] for a in (0, 22.5, 45, 67.5, 90)]
    + [[w, min(0, r2(5.3 + y0 - 3.6))]]
)
WEDGE = [
    [2.7, 0.05],
    [2.7, 0],
    [r2(2.7 - STEP), -1.4],
    [r2(2.0 - STEP), -1.4],
    [r2(2.0 - STEP), 0.05],
]  # the sloping step in section: [y, height], from the upper part down to the lower one
SL_ = (SIN(29.9), COS(29.9))
WEDGES = (
    [dict(pts=WEDGE, d=102.8, turn=90, at=[0, 0, 25.7])]
    + [
        dict(pts=WEDGE, d=73.6, turn=90, at=[s * 114.1, 0, 40.6], within=dict(xy=FPLAN(150.6, 0), h=90, at=[0, -2.7, 0]))
        for s in (1, -1)
    ]
    + [dict(pts=WEDGE, d=30.2, turn=90 - 90 * s, at=[s * 64.4, 0, 33.15], axis=[r2(-s * SL_[0]), 0, r2(SL_[1])]) for s in (1, -1)]
)
FHOLE = [
    dict(cyl=[9.2, 12], at=[r2(x - 151), -1.3, z], axis=[0, 1, 0], cut=True)
    for x in (19.0, 75.0, 227.0, 283.0)
    for z in (69.4, 17.5)
]
P.part(
    "front_panel",
    "Front panel",
    "panel",
    dict(w=fro(301.2, "x 0.4 to 301.6"), d=top(5.4, "y 418.4 to 423.8"), h=fro(83.4, "z 2.1 to 85.5")),
    look=dict(type="panel"),
    dims=dict(
        corner_r=top(3.6, "upright corners seen from above", 0.3),
        upper_bevel_h=fro(3.7, "sloping edge from z 87.1 at the plate down to z 83.4"),
        step_z_ends=df(40.6, "upper edge of the step left and right"),
        step_z_middle=df(25.7, "upper edge of the step in the middle"),
        step_h=df(1.4, "height of the sloping step: two drawn lines 40.6 and 39.2"),
        step_depth=her(STEP, "the lower part lies behind the upper part", 0.5),
        step_bend_x=[df(73.5, "where the step turns down"), df(99.6, "where it runs level again")],
        screw_hole_dia=fro(9.2, "eight round holes"),
        screw_hole_z=[fro(69.4, "upper row"), fro(17.5, "lower row")],
    ),
    profile=dict(
        kind="solids",
        what="plan outline pulled up; upper part stands proud of the lower part with a sloping step between them",
        solids=[
            dict(xy=FPLAN(150.6, -STEP), h=45.0, at=[0, -2.7, 2.1], round=0.6),
            dict(xy=FPLAN(150.6, 0), h=83.4, at=[0, -2.7, 2.1], within=dict(pts=SPLIT + [[151, 85.5], [-151, 85.5]], d=30)),
        ]
        + [dict(pts=[[2.7, 83.4], [4, 83.4], [4, 90], [0.4, 90], [0.4, 85.7]], d=310, turn=90, cut=True)]
        + WEDGES
        + FHOLE,
        base="the desk; zero point = x 151, y 421.1",
        c="photo",
        src="FRONT",
        tol=0.2,
    ),
    material="plastic or aluminium (est)",
    colour="#0d0d0e",
    finish="satin black",
    detail=[
        "The upper part stands proud of the lower part; the step runs level at both ends, falls at 30 degrees and is 15 mm lower in the middle.",
        "Its upright corners are round, its upper edge slopes down from the top plate.",
        "Eight sunk cross-head screws, a gloss window 18.5 mm wide for the headphone touch area, one printed logo (blank zone).",
    ],
    refs=[
        ("FRONT", "straight on"),
        ("FRONT_D", "step and window"),
        ("HERO", "corner, bevel and step"),
        ("L_FRONT", "real unit"),
        ("L_PHONES", "bevel and holes"),
    ],
    build=["Pull the plan outline up.", "Set the lower part back.", "Slope the step and the upper edge.", "Eight round holes."],
    unknown=["whether upper and lower part are one piece: the joint line runs round both corners"],
)
P.part(
    "top_panel",
    "Top panel",
    "plate",
    dict(w=pub(302.0, "SPEC"), d=top(418.4, "rear edge to the joint with the front panel"), h=fro(PL, "z 85.5 to 87.5")),
    look=dict(type="panel"),
    dims=dict(
        rear_corner_r=top(2.0, "both rear corners", 0.3),
        cutout_w=top(133.8, "opening for the fader panel, x 89.1 to 222.9", 0.2),
        cutout_d=top(132.5, "opening for the fader panel, y 285.9 to the front edge", 0.2),
    ),
    profile=dict(
        kind="outline",
        xy=moved(MAIN_OUT, -MC[0], -MC[1]),
        holes=MAIN_HOLES,
        base="z 85.5; zero point = x 151, y 209.2",
        c="drw",
        src="TOP_D",
        tol=0.15,
    ),
    material="metal plate, painted",
    colour="#18181a",
    finish="black, satin, fine grain with small bright flakes",
    detail=[
        "One plate that surrounds the fader panel on three sides.",
        "White printing, thick and thin section lines.",
        "17 sunk screws hold it.",
    ],
    refs=[
        ("TOP", "whole plate straight on"),
        ("TOP_D", "every opening"),
        ("HERO", "edge and finish"),
        ("R_FILTER", "joint with the fader panel"),
        ("USED", "real unit switched off"),
    ],
    build=["Extrude the outline 2 mm.", "Cut every opening from this list.", "Fine flake noise in the paint."],
)
P.part(
    "fader_panel",
    "Fader panel",
    "plate",
    dict(w=top(133.3, "x 89.35 to 222.65", 0.15), d=top(132.2, "y 286.2 to 418.4", 0.15), h=fro(PL, "z 85.5 to 87.5")),
    look=dict(type="panel"),
    dims=dict(joint_w=top(0.5, "dark joint to the top panel", 0.15)),
    profile=dict(
        kind="outline",
        xy=moved(FAD_OUT, -FC[0], -FC[1]),
        holes=FAD_HOLES,
        base="z 85.5; zero point = x 156, y 352.3",
        c="photo",
        src="TOP",
        tol=0.15,
    ),
    material="metal plate, painted",
    colour="#18181a",
    finish="same as the top panel",
    detail=[
        "A plate of its own with four screws: the three channel faders can be changed after it is taken off.",
        "Its front edge is level with the top panel.",
    ],
    refs=[
        ("TOP", "straight on"),
        ("R_FILTER", "joint and corner screws"),
        ("R_FADER", "whole plate"),
        ("R_MIX", "left joint"),
        ("L_PHONES", "right joint"),
    ],
    build=["Rectangle 2 mm thick.", "Three slots, four screw holes."],
)
RC = (151.0, 43.8)


def rhole(points):
    REAR_HOLES.append([[r2(-(x - RC[0])), r2(RC[1] - z)] for x, z in points])


P.part(
    "rear_panel",
    "Rear panel",
    "panel",
    dict(
        w=rea(298.0, "between the side walls; its ends lie behind the flanges", 0.5),
        d=rea(81.0, "z 3.3 to 84.3", 0.6),
        h=est(1.0, "usual sheet steel", 0.3),
    ),
    look=dict(type="panel"),
    dims=dict(vent_dia=rea(2.0, "28 round holes beside the power switch"), vent_pitch=rea(2.3, "rows and columns")),
    profile=dict(
        kind="outline",
        xy=[[-149, -40.5], [149, -40.5], [149, 40.5], [-149, 40.5]],
        holes=REAR_HOLES,
        base="x to the right and y down as seen from behind; zero point = x 151, z 43.8",
        c="photo",
        src="REAR",
        tol=0.2,
    ),
    material="painted steel",
    colour="#101011",
    finish="satin black, light grey frames and headers with black words",
    detail=[
        "Holds all sockets; light grey frames group them.",
        "The top panel stands out over it.",
        "A field of 28 air holes beside the power switch.",
    ],
    refs=[("REAR", "whole panel straight on"), ("REAR_D", "sockets"), ("R_REAR", "real unit at an angle")],
    build=["Plate with the holes of the sockets.", "Air holes.", "Print frames and words."],
    unknown=["thickness"],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(
        w=fro(18.7, "x 23.3 to 41.9 at the case"),
        d=est(18.7, "taken as round: only its front view is known", 6),
        h=fro(2.1, "z 0 to 2.1"),
    ),
    look=dict(type="foot"),
    dims=dict(bottom_w=fro(17.6, "at the desk", 0.3)),
    profile=dict(kind="revolve", rz=rows((8.6, 0), (8.8, 0.2), (9.3, 2.1)), c="photo", src="FRONT", tol=0.3, base="the desk"),
    material="rubber (est)",
    colour="#0a0a0a",
    finish="matt",
    refs=[("FRONT", "two feet from the front"), ("REAR", "two feet from behind"), ("REAR_D", "their outline")],
    build=["Flat rubber disc, its side leans in."],
    unknown=["shape from below", "places in depth"],
)
SCREWS = (
    (
        "top_screw",
        "Screw of the top panels",
        5.0,
        1.5,
        7.3,
        top,
        "TOP",
        "sunk in a round hole",
        [("TOP", "22 screws straight on"), ("R_USB", "one close up"), ("R_MIX", "three close up")],
    ),
    (
        "rear_screw",
        "Screw of the rear panel, large",
        6.2,
        2.0,
        None,
        rea,
        "REAR",
        "pan head on the panel",
        [("REAR", "eleven screws straight on"), ("R_REAR", "real unit")],
    ),
    (
        "rear_screw_small",
        "Screw of the rear sockets, small",
        5.3,
        1.7,
        None,
        rea,
        "REAR",
        "pan head on the panel",
        [("REAR", "twelve screws straight on"), ("R_REAR", "real unit")],
    ),
    (
        "wall_screw",
        "Sunk screw of the front panel and the side walls",
        6.4,
        2.0,
        None,
        fro,
        "FRONT",
        "at the floor of a round hole 9.2 mm wide in the front, of a flat dish 10 mm wide in the walls",
        [("FRONT", "eight in the front"), ("HERO", "front and right wall"), ("L_PHONES", "holes of the real unit")],
    ),
)
for id, name, dia, h, op, f, src, how, refs in SCREWS:
    P.part(
        id,
        name,
        "screw",
        dict(dia=f(dia, "head", 0.3), h=est(h, "head height is not visible", 0.5)),
        look=dict(type="screw"),
        dims=dict(
            cross_len=f(r2(dia * 0.56), "cross recess", 0.3),
            cross_w=f(0.95, "cross recess", 0.2),
            **(dict(hole_dia=f(op, "round hole in the plate")) if op else {}),
        ),
        profile=dict(
            kind="solids",
            solids=[dict(cyl=[dia, h], bevel=r2(h * 0.4))] + cross(r2(dia * 0.56), 0.95, h, 1.0),
            c="photo",
            src=src,
            tol=0.2,
            base="its seat",
        ),
        material="steel",
        colour="#1d1d1e" if id != "rear_screw_small" else "#1a1a1b",
        finish="black, satin",
        detail=[how + "."],
        refs=refs,
        build=["Round head with a cross recess."],
        unknown=["length and thread"],
    )

# ==== 4. knobs ============================================================================================================
WHITE, GREY, INK = "#e8e8e8", "#b4b4b4", "#141415"
ROT = dict(kind="rotate", axis="z", range_deg=top(300, "end marks at 210 and 150 degrees", 1))
BLACK = "#1d1d1f"


def knob(
    id,
    name,
    skirt,
    height,
    neck,
    body,
    cuts,
    line,
    refs,
    colour=BLACK,
    line_colour="#f2f2f2",
    style="knob_pointer",
    extra=(),
    dims=None,
    detail=(),
    **kw,
):
    """body: outline [radius, height above the top face] from the lower edge of the skirt up; neck = radius of the shaft part under it"""
    full = [[neck, 0], [neck, body[0][1]]] + body
    P.part(
        id,
        name,
        "knob",
        dict(dia=skirt, h=height),
        look=dict(type="knob", style=style, cap_color=colour, body_color=colour, ribs=len(cuts), line_color=line_colour),
        dims=dict(
            dict(gap_under_skirt=fro(1.2, "lower edge at z 88.7"), top_dia=fro(r2(2 * body[-1][0]), "flat top")), **(dims or {})
        ),
        profile=dict(
            kind="revolve",
            rz=full,
            solids=[dict(rz=full, colour=colour)] + cuts + list(extra) + [line],
            base="top face",
            c="photo",
            src="FRONT",
            tol=0.1,
        ),
        colour=colour,
        motion=kw.pop("motion", ROT),
        refs=refs,
        detail=list(detail),
        unknown=["bore of the shaft"],
        mount="push fit on a shaft",
        material="plastic",
        finish="satin black, soft sheen",
        **kw,
    )


SKB = [(8.0, 1.2), (8.0, 2.3), (7.55, 2.5), (6.95, 2.9), (6.85, 3.6), (6.7, 4.6), (6.55, 6.4), (6.4, 8.5)]
BIGR = dict(
    groove_w_deg=top(20, "width of a groove", 2),
    groove_depth=top(0.4, "depth of a groove", 0.1),
    pointer_w=top(1.2, "white line"),
    groove_count=top(11, "counted", 0),
)
GR = [
    "A wide flat skirt, then a slim body with eleven soft grooves every 30 degrees.",
    "The raised white line begins near the middle of the top and runs down the side to the skirt.",
]
knob(
    "knob_big",
    "Large knob (TIME, SIZE/FB, PARAMETER, SEND, headphones MIX and LEVEL)",
    dt(16.0, "skirt"),
    fro(16.0, "flat top at z 103.5; its white line at 104.1"),
    3.6,
    rows(*SKB, (6.2, 11.3), (6.05, 14.0), (5.95, 15.4), (5.72, 15.8), (5.4, 16.0)),
    flutes(ALL11, 1.45, 4.3, 6.25, 16.2, 5.45),
    pointer([(-0.45, 15.8), (-0.45, 16.55), (5.1, 16.6), (5.8, 16.0), (6.5, 9.0), (7.05, 2.7), (6.4, 2.7), (5.2, 15.6)], 1.2),
    [
        ("TOP_D", "plan"),
        ("FRONT", "side outline"),
        ("R_MIX", "three knobs close up"),
        ("L_PHONES", "MIX and LEVEL close up"),
        ("HERO", "at an angle"),
    ],
    dims=BIGR,
    detail=GR,
    build=["Revolve the outline.", "Cut eleven grooves.", "White line."],
)
knob(
    "knob_level",
    "Low knob (MASTER LEVEL, BOOTH LEVEL)",
    dt(16.0, "skirt"),
    fro(11.2, "flat top at z 98.7; its white line at 99.2"),
    3.6,
    rows(*SKB, (6.32, 10.0), (6.2, 10.7), (5.95, 11.05), (5.65, 11.2)),
    flutes(ALL11, 1.45, 4.3, 6.25, 11.4, 5.8),
    pointer([(-0.45, 11.0), (-0.45, 11.7), (5.4, 11.75), (6.15, 11.1), (6.5, 8.0), (7.05, 2.7), (6.4, 2.7), (5.4, 10.8)], 1.2),
    [("TOP_D", "plan"), ("REAR", "side outline"), ("R_USB", "MASTER LEVEL close up"), ("R_BOOTH", "BOOTH LEVEL close up")],
    dims=BIGR,
    detail=GR + ["4.8 mm lower than the large knob beside it."],
    build=["Revolve the outline.", "Cut eleven grooves.", "White line."],
)
knob(
    "knob_eq",
    "EQ knob (HI, HI MID, LOW MID, LOW)",
    dt(16.0, "skirt"),
    fro(19.8, "flat top at z 107.3; its white line at 107.9"),
    3.6,
    rows(*SKB, (6.2, 11.3), (6.05, 14.0), (5.91, 17.5), (5.7, 18.5), (5.65, 19.0), (5.4, 19.5), (5.17, 19.8)),
    flutes(ALL11, 1.45, 4.3, 6.25, 20.0, 5.2),
    pointer(
        [(-0.45, 19.6), (-0.45, 20.35), (4.9, 20.4), (5.6, 19.8), (6.1, 14.0), (6.5, 9.0), (7.05, 2.7), (6.4, 2.7), (5.0, 19.4)],
        1.2,
    ),
    [
        ("TOP_D", "plan"),
        ("FRONT", "side outline, tallest piece of the unit"),
        ("R_EQ2", "close up"),
        ("R_INPUT", "close up"),
        ("HERO", "at an angle"),
    ],
    dims=BIGR,
    detail=GR,
    build=["Revolve the outline.", "Cut eleven grooves.", "White line."],
)
knob(
    "knob_filter",
    "FILTER and RESONANCE knob",
    top(14.4, "foot of the knob", 0.15),
    fro(17.7, "top at z 105.2; its white line at 105.7"),
    3.6,
    rows((7.2, 1.2), (7.0, 4.9), (6.68, 10.9), (6.36, 16.9), (6.1, 17.3), (5.2, 17.7), (4.2, 17.7)),
    flutes([15 + 30 * i for i in range(12)], 1.3, 1.2, 6.8, 17.9, 5.75),
    pointer([(3.45, 17.55), (3.45, 18.15), (5.6, 18.2), (6.25, 17.4), (6.95, 5.0), (7.2, 2.0), (6.5, 2.0), (5.3, 17.3)], 1.2),
    [
        ("TOP_D", "plan"),
        ("FRONT", "side outline"),
        ("R_FILTER", "four knobs close up"),
        ("R_SEND", "RESONANCE close up"),
        ("HERO", "at an angle"),
    ],
    extra=[
        dict(
            rz=rows((3.95, 17.5), (5.2, 17.5), (5.2, 17.72), (4.95, 17.82), (4.1, 17.82), (3.95, 17.62), (3.95, 17.5)),
            colour="#c9cbcc",
            metal=True,
        ),
        dict(cyl=[7.9, 0.06], at=[0, 0, 17.66], colour="#1a1a1b"),
    ],
    dims=dict(
        ring_outer_dia=top(10.4, "bright ring on the top", 0.2),
        ring_inner_dia=top(7.9, "dark disc inside the ring", 0.15),
        groove_count=top(12, "grooves at 15, 45 ... degrees", 0),
        pointer_w=top(1.2, "white line"),
    ),
    detail=[
        "No skirt: the side runs down nearly straight to the panel.",
        "A bright silver ring lies in the top round a dark disc.",
        "The white line begins at the inner edge of the ring and runs over it and down the side.",
    ],
    build=["Revolve the outline.", "Twelve grooves.", "Silver ring and dark disc.", "White line."],
)
TRB = rows(
    (7.0, 1.2),
    (7.0, 1.6),
    (6.78, 2.1),
    (6.17, 2.5),
    (5.51, 2.9),
    (5.46, 4.1),
    (5.4, 4.5),
    (5.2, 8.5),
    (5.0, 12.3),
    (4.87, 14.9),
    (4.76, 16.9),
    (4.62, 17.3),
    (4.3, 17.7),
)
TRL = [(-0.45, 17.5), (-0.45, 18.15), (4.0, 18.2), (4.65, 17.5), (5.1, 12.0), (5.75, 2.8), (5.2, 2.8), (4.1, 17.3)]
for id, name, c, lc, ref in (
    ("knob_trim", "TRIM and MIC LEVEL knob, grey", "#77787a", "#ffffff", ("R_INPUT", "three TRIM knobs close up")),
    ("knob_mic", "MIC HI and LOW knob, black", BLACK, "#f2f2f2", ("R_MIC", "both knobs close up")),
):
    knob(
        id,
        name,
        dt(13.82, "skirt; 14.0 on the picture"),
        fro(17.7, "flat top at z 105.2; its white line at 105.7"),
        3.0,
        TRB,
        flutes(ALL11, 0.55, 4.3, 5.05, 17.9, 4.35),
        pointer(TRL, 1.1, lc),
        [("TOP_D", "plan"), ("REAR", "side outline"), ref, ("HERO", "at an angle")],
        colour=c,
        line_colour=lc,
        dims=dict(
            groove_w_deg=top(11.7, "width of a groove", 2),
            groove_depth=top(0.35, "depth of a groove", 0.1),
            groove_count=top(11, "counted", 0),
            pointer_w=top(1.1, "white line"),
        ),
        detail=["Slim body with eleven narrow grooves on a wide skirt."]
        + (["Light grey, top and side."] if c != BLACK else ["Same shape as the grey TRIM knob."]),
        build=["Revolve the outline.", "Eleven narrow grooves.", "White line."],
    )
SMB = rows((5.55, 1.2), (5.55, 1.9), (5.16, 2.2), (4.74, 2.5), (4.6, 4.0), (4.45, 6.7), (4.35, 8.5), (4.1, 8.8), (3.85, 9.0))
for id, name, lc, uses, ref in (
    ("knob_comp", "COMP knob, yellow line", "#ffd20a", "COMP", ("R_INPUT", "three COMP knobs close up")),
    (
        "knob_small",
        "Small knob, white line (BOOTH HI and LOW, LINK CUE)",
        "#f2f2f2",
        "BOOTH and LINK CUE",
        ("L_PHONES", "LINK CUE close up"),
    ),
):
    knob(
        id,
        name,
        top(11.1, "skirt", 0.15),
        fro(9.0, "flat top at z 96.5; its line at 97.0"),
        3.05,
        SMB,
        flutes(ALL11, 0.8, 3.8, 4.35, 9.2, 4.0),
        pointer([(-0.4, 8.85), (-0.4, 9.45), (3.7, 9.5), (4.3, 8.9), (4.6, 5.5), (4.85, 2.6), (4.4, 2.6), (3.75, 8.7)], 0.95, lc),
        [("TOP_D", "plan"), ("REAR", "side outline"), ref, ("HERO", "at an angle")],
        line_colour=lc,
        dims=dict(
            groove_w_deg=top(12, "width of a groove", 2),
            groove_depth=top(0.25, "depth of a groove", 0.1),
            groove_count=top(11, "counted", 0),
            pointer_w=top(0.95, "line"),
        ),
        detail=[f"Used for {uses}.", "Low body with eleven fine grooves on a thin skirt."],
        build=["Revolve the outline.", "Eleven fine grooves.", "Line."],
    )
SELH = her(15.2, "top of the blade", 0.3)
P.part(
    "knob_select",
    "CH SELECT switch knob",
    "knob",
    dict(dia=dt(13.2, "round foot"), h=SELH),
    look=dict(type="rotary_switch", style="blade", cap_color=BLACK, line_color="#f2f2f2"),
    dims=dict(
        foot_h=her(3.0, "height of the straight part of the foot", 0.8),
        blade_w=top(4.3, "blade on the top", 0.4),
        blade_len=top(8.4, "blade on the top", 0.4),
        pointer_w=top(1.1, "white line"),
        pointer_len=top(6.8, "white line from the middle to the rim, seen from above", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=rows((3.6, 0), (3.6, 1.2), (6.6, 1.2), (6.6, 2.4), (6.2, 3.2), (5.4, 6.0), (4.9, 10.0), (4.35, 15.2)),
                colour=BLACK,
            ),
            dict(pts=[[2.1, 16], [2.3, 12.5], [3.0, 8.5], [4.4, 5.6], [6.2, 4.4], [9, 4.2], [9, 20], [2.1, 20]], d=30, cut=True),
            dict(
                pts=[[-2.1, 16], [-2.3, 12.5], [-3.0, 8.5], [-4.4, 5.6], [-6.2, 4.4], [-9, 4.2], [-9, 20], [-2.1, 20]],
                d=30,
                cut=True,
            ),
            dict(
                pointer(
                    [
                        (-0.3, 15.0),
                        (-0.3, 15.35),
                        (4.1, 15.35),
                        (4.6, 14.7),
                        (5.1, 10.0),
                        (5.6, 6.0),
                        (6.35, 3.3),
                        (5.9, 3.3),
                        (5.2, 6.0),
                        (4.1, 14.9),
                    ],
                    1.1,
                )
            ),
        ],
        c="photo",
        src="HERO",
        tol=0.4,
        base="top face; the line points to the rear at 0 degrees",
    ),
    material="plastic",
    colour=BLACK,
    finish="satin black",
    motion=dict(kind="rotate", axis="z", steps_deg=[top(a, "printed mark", 2) for a in (-77, -45, -14, 14, 45)]),
    detail=[
        "A round foot carries a flat blade; the white line runs from the middle over the front end down to the foot.",
        "Five click positions: MIC, 1, 2, 3, MASTER.",
    ],
    refs=[("R_METER", "close up"), ("R_USB", "close up from the other side"), ("TOP", "straight on"), ("HERO", "at an angle")],
    build=["Turned cone.", "Cut both flanks to a blade with a round fillet.", "White line."],
    unknown=["exact fillet of the flanks"],
)

# ==== 5. keys, switches, faders ===========================================================================================
KH, KS = her(1.4, "top of the round keys above the panel, same in both cameras", 0.2), her(1.4, "top of the small keys", 0.25)


def round_key(id, name, dia, flat, hole_dia, h, refs, colour="#2b2b2d", light=None, more=(), detail=(), **kw):
    hf = float(h)
    e = (dia - flat) / 2
    P.part(
        id,
        name,
        "button",
        dict(dia=top(dia, "cap"), h=h),
        look=dict(type="button", style="round", cap_color=colour, light=light or WHITE),
        dims=dict(flat_dia=top(flat, "flat top inside the round edge"), hole_dia=top(hole_dia, "opening in the plate")),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=rows((dia / 2, -2.5), (dia / 2, hf - 0.55), (dia / 2 - e * 0.3, hf - 0.18), (flat / 2, hf)), colour=colour
                )
            ]
            + list(more),
            c="photo",
            src="TOP",
            tol=0.15,
            base="top face",
        ),
        light=dict(colour=light, zone=kw.pop("zone", "lettering")) if light else None,
        material="plastic, lit from below (est)",
        colour=colour,
        finish="satin, slightly crowned edge",
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.2)),
        refs=refs,
        detail=list(detail) + [f"A black gap {r2((hole_dia - dia) / 2)} mm wide runs round the cap."],
        build=["Turned cap with a soft edge."],
        unknown=["length under the panel"],
        **kw,
    )


RING = lambda ro, ri, h, c: [
    dict(rz=[[ri, h - 0.1], [ro, h - 0.1], [ro, h + 0.015], [ri, h + 0.015], [ri, h - 0.1]], colour=c, glow=1.0)
]
round_key(
    "key_round",
    "Round key with white lettering (FILTER, SEND, TAP)",
    12.15,
    11.0,
    13.45,
    KH,
    [("TOP", "ten keys straight on"), ("R_SEND", "keys close up"), ("TOP_D", "openings"), ("HERO", "at an angle")],
    light="#ffffff",
    detail=["The letters shine white when the effect is on."],
)
round_key(
    "key_mic_on",
    "MIC ON key",
    12.15,
    11.0,
    13.45,
    KH,
    [("TOP", "straight on"), ("R_MIC", "close up"), ("TOP_D", "opening")],
    light="#ffb755",
    zone="the word ON",
    detail=["Only the word ON, amber when lit; no ring."],
)
round_key(
    "key_cue",
    "CUE key",
    12.15,
    11.0,
    13.45,
    KH,
    [("TOP", "four keys straight on"), ("R_FILTER", "switched off, close up"), ("TOP_D", "openings")],
    light="#ffb54a",
    more=RING(4.745, 3.945, 1.4, "#ffb54a"),
    zone="ring and the word CUE",
    detail=["A ring 0.8 mm wide with the word CUE inside, amber when lit.", "Switched off the ring can hardly be seen."],
)
round_key(
    "key_onoff",
    "MULTI I/O ON/OFF key",
    12.15,
    11.0,
    13.45,
    KH,
    [("TOP", "straight on"), ("R_METER", "switched off, close up"), ("TOP_D", "opening")],
    light="#ffffff",
    more=RING(4.745, 3.945, 1.4, "#ffffff"),
    zone="ring",
    detail=["A white ring without a word."],
)
round_key(
    "key_small",
    "SOURCE select key",
    7.9,
    7.0,
    9.5,
    KS,
    [("TOP", "straight on"), ("R_METER", "close up"), ("TOP_D", "opening")],
    detail=["Plain cap without print."],
)
for id, name, c, off, ref in (
    ("key_talkover", "TALKOVER key", "#ff3b30", "red", ("R_MIC", "close up")),
    ("key_mono", "MONO SPLIT key", "#ffb54a", "amber", ("L_PHONES", "lit, close up")),
):
    round_key(
        id,
        name,
        7.9,
        7.0,
        9.5,
        KS,
        [("TOP", "straight on"), ref, ("TOP_D", "opening")],
        light=c,
        more=[dict(cyl=[3.0, 0.12], at=[0, 0, 1.3], colour=c, glow=1.0)],
        zone="round dot 3.0 mm in the middle",
        detail=[f"A round window in the middle lights up {off}."],
    )
PH = her(2.0, "top of the key above the panel", 0.3)
P.part(
    "key_pairing",
    "PAIRING key",
    "button",
    dict(w=top(11.5, "foot of the cap", 0.15), d=top(8.6, "foot of the cap", 0.15), h=PH),
    look=dict(type="button", style="rect", cap_color="#1c1c1d", light=WHITE, corner_r=1.0),
    dims=dict(
        flat_w=top(10.4, "flat top", 0.2),
        flat_d=top(7.6, "flat top", 0.2),
        hole_w=dt(12.5, "opening in the gloss field"),
        hole_d=dt(9.5, "opening in the gloss field"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -2], [0, 1.4], [0.2, 1.8], [0.55, 2.0]], w=11.5, d=8.6, r=1.0)],
        c="photo",
        src="TOP",
        tol=0.2,
        base="top face",
    ),
    material="plastic",
    colour="#1c1c1d",
    finish="satin black with a grey bevel",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.2)),
    refs=[("TOP", "straight on"), ("L_PHONES", "close up"), ("R_PHONES", "close up"), ("TOP_D", "opening")],
    detail=["A pale line 0.4 mm wide runs round the opening."],
    build=["Rounded block with a bevel."],
    unknown=["length under the panel"],
)

FW = [
    [-10.4, 1.2],
    [10.4, 1.2],
    [9.91, 12.5],
    [9.8, 14.9],
    [9.62, 15.5],
    [9.1, 15.95],
    [8.4, 16.1],
    [-8.4, 16.1],
    [-9.1, 15.95],
    [-9.62, 15.5],
    [-9.8, 14.9],
    [-9.91, 12.5],
]
FN = [
    [-4.5, 1.2],
    [4.5, 1.2],
    [4.2, 4.0],
    [2.9, 15.5],
    [2.6, 15.95],
    [2.2, 16.1],
    [-2.2, 16.1],
    [-2.6, 15.95],
    [-2.9, 15.5],
    [-4.2, 4.0],
]
P.part(
    "fader_cap",
    "Channel fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=dt(20.8, "long side"),
            d=dt(9.0, "short side at the foot"),
            h=fro(16.1, "top at z 103.6"),
            color="#1d1d1f",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    look=dict(type="channel_fader", style="black cap"),
    dims=dict(
        gap_under_cap=fro(1.2, "lower edge at z 88.7"),
        top_w=fro(19.6, "long side just under the top"),
        top_d=top(5.7, "short side at the top", 0.2),
        line_w=top(1.5, "raised white line over the whole width"),
        edge_r=fro(1.4, "round upper corners", 0.3),
    ),
    profile=dict(
        kind="solids",
        wide=FW,
        narrow=FN,
        solids=[
            dict(pts=FW, d=9.0, within=dict(pts=FN, d=24, turn=90)),
            dict(pts=[[a * 1.004, b + (0.12 if b > 15 else 0)] for a, b in FW if b > 9] + [], d=1.5, colour="#f2f2f2"),
        ],
        c="photo",
        src="FRONT",
        tol=0.15,
        base="top face; x = long side of the cap",
    ),
    material="plastic",
    colour="#1d1d1f",
    finish="satin black, soft sheen on the sloping faces",
    motion=dict(kind="slide", travel_mm=top(59.0, "first to last scale line", 0.2)),
    detail=[
        "Seen from the side a steep roof: 9 mm at the foot, 5.7 mm at the top.",
        "The white line lies in the middle and stands a little proud; it can also be seen at both ends of the ridge.",
    ],
    refs=[
        ("TOP", "three caps straight on"),
        ("FRONT", "long side"),
        ("R_FADER", "three caps close up"),
        ("L_PHONES", "one cap close up"),
        ("TOP_D", "outline"),
    ],
    build=["Intersect the two outlines.", "Round the upper edges.", "White line."],
    unknown=["hollow inside"],
)
MW = [
    [-5.5, 1.3],
    [5.5, 1.3],
    [6.2, 2.2],
    [5.97, 6.7],
    [5.75, 7.3],
    [5.66, 8.8],
    [5.3, 9.4],
    [4.69, 9.8],
    [-4.69, 9.8],
    [-5.3, 9.4],
    [-5.66, 8.8],
    [-5.75, 7.3],
    [-5.97, 6.7],
    [-6.2, 2.2],
]
VAL = SIDE.get("valley", 7.6)
MN = [
    [-11.9, 1.3],
    [11.9, 1.3],
    [12.5, 2.2],
    [12.1, 6.7],
    [11.9, 7.3],
    [11.6, 9.3],
    [11.0, 9.9],
    [10.2, 9.8],
    [7.6, 8.9],
    [4.5, r2(VAL + 0.45)],
    [1.6, r2(VAL + 0.06)],
    [0, VAL],
    [-1.6, r2(VAL + 0.06)],
    [-4.5, r2(VAL + 0.45)],
    [-7.6, 8.9],
    [-10.2, 9.8],
    [-11.0, 9.9],
    [-11.6, 9.3],
    [-11.9, 7.3],
    [-12.1, 6.7],
    [-12.5, 2.2],
]
P.part(
    "mix_cap",
    "MASTER MIX LEVEL fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=dt(12.4, "across the slot"),
            d=dt(25.0, "along the slot"),
            h=fro(9.9, "both raised ends at z 97.4"),
            color="#8d8f92",
            finish="metal",
            line=True,
            line_color="#f4f4f4",
        )
    ),
    look=dict(type="channel_fader", style="metal saddle cap"),
    dims=dict(
        base_h=fro(6.7, "black lower part up to z 94.2", 0.3),
        valley_h=her(VAL, "lowest point of the saddle", 0.4),
        line_w=top(1.6, "white line across the valley"),
        top_face_w=top(10.2, "inner field of the saddle", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=MN, d=12.4, turn=90, within=dict(pts=MW, d=40), colour="#8d8f92", metal=True),
            dict(
                pts=[[-12.5, 1.3], [12.5, 1.3], [12.6, 2.2], [12.15, 6.9], [-12.15, 6.9], [-12.6, 2.2]],
                d=12.46,
                turn=90,
                within=dict(pts=[[-5.55, 1.25], [5.55, 1.25], [6.25, 2.2], [6.0, 6.9], [-6.0, 6.9], [-6.25, 2.2]], d=40),
                colour="#1a1a1b",
            ),
            dict(
                pts=[
                    [-6.0, 6.5],
                    [6.0, 6.5],
                    [5.85, r2(VAL + 0.1)],
                    [5.4, r2(VAL + 0.35)],
                    [-5.4, r2(VAL + 0.35)],
                    [-5.85, r2(VAL + 0.1)],
                ],
                d=1.6,
                colour="#f4f4f4",
            ),
        ],
        c="photo",
        src="FRONT",
        tol=0.25,
        base="top face; x across the slot, y along it",
    ),
    material="plastic with a bright metal coat on a black base",
    colour="#8d8f92",
    finish="polished dark chrome that mirrors the light, black satin base",
    motion=dict(kind="slide", travel_mm=top(59.0, "first to last scale line", 0.2)),
    detail=[
        "A hollow saddle: both ends rise, the middle is lower.",
        "A raised white line crosses the valley and turns down at both sides.",
        "The upper shell is bright metal, the lower 5 mm are black.",
        "A cap of its own shape: not the channel fader cap.",
    ],
    refs=[
        ("TOP", "straight on"),
        ("R_MIX", "close up"),
        ("R_SEND", "close up from the front"),
        ("FRONT", "end view"),
        ("HERO", "at an angle"),
    ],
    build=["Side outline with the saddle, cut to the end outline.", "Black base.", "White line in the valley."],
    unknown=["hollow inside"],
)
P.part(
    "fader_stem",
    "Stem under a fader cap",
    "lever",
    dict(
        w=fro(1.6, "thin side, seen under the caps", 0.3),
        d=est(6.0, "hidden by the cap", 2),
        h=fro(1.3, "part between the panel and the cap"),
    ),
    look=dict(type="lever"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[1.6, 6.0, 5.3], at=[0, 0, -4.0], bevel=0.1)],
        c="photo",
        src="FRONT",
        tol=0.4,
        base="top face; it goes on down through the slot",
    ),
    material="metal (est)",
    colour="#3c3c3e",
    finish="satin",
    refs=[("FRONT", "under the caps"), ("REAR", "under the caps")],
    build=["Upright strip in the slot."],
    unknown=["depth under the panel"],
)
for id, name, w_, l_ in (
    ("slot_lining", "Soft lining of a channel fader slot", 3.1, 66.2),
    ("slot_lining_mix", "Soft lining of the MASTER MIX slot", 3.2, 68.8),
):
    P.part(
        id,
        name,
        "other",
        dict(
            w=top(w_, "part in the slot; it goes on under the plate", 0.15),
            d=top(l_, "part in the slot", 0.3),
            h=est(2.6, "thickness not visible", 1),
        ),
        look=dict(type="plate"),
        dims=dict(
            under_panel=her(0.25, "its face lies just under the face of the plate", 0.3),
            slit_w=est(0.5, "the dark middle of the slot; the stem of the cap goes through", 0.3),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(xy=rr(0, 0, 8.0, l_ + 3, 0.5), holes=[rr(0, 0, 0.5, 61.5, 0.2)], h=0.8),
                dict(xy=rr(0, 0, w_ - 0.1, l_ - 0.1, 0.45), holes=[rr(0, 0, 0.5, 61.5, 0.2)], h=1.75, at=[0, 0, 0.8]),
            ],
            c="photo",
            src="TOP",
            tol=0.3,
            base="2.8 mm under the top face",
        ),
        material="flock or foam strip (est)",
        colour="#0c0c0c",
        finish="rough, dull black",
        detail=["In the slot a dull grainy strip can be seen nearly level with the plate, not an open hole."],
        refs=[
            ("TOP", "grain in the four slots"),
            (
                ("R_SEND", "slot of the MASTER MIX fader close up")
                if "mix" in id
                else ("L_PHONES", "slot of a channel fader close up")
            ),
        ],
        build=["Dull strip with a slit that fills the slot."],
        unknown=["true material and thickness", "width of the slit"],
    )

SW = her(4.0, "top of the nub at z 91.5; the same on the front picture", 0.15)
P.part(
    "input_switch",
    "Input switch nub",
    "switch",
    dict(w=top(9.8, "foot"), d=top(6.4, "foot, y 24.3 to 30.7"), h=SW),
    look=dict(type="switch", style="lever", cap_color="#1c1c1e"),
    dims=dict(
        top_w=top(3.4, "flat top", 0.2),
        top_d=top(4.6, "flat top", 0.2),
        line_w=top(1.1, "white line"),
        line_len=top(3.7, "white line"),
        well_w=top(17.0, "opening in the plate"),
        well_d=top(7.7, "opening in the plate"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[-4.9, -1.5], [4.9, -1.5], [4.9, 0.3], [1.9, 3.75], [1.6, 4.0], [-1.6, 4.0], [-1.9, 3.75], [-4.9, 0.3]],
                d=6.4,
                within=dict(
                    pts=[[-3.2, -1.5], [3.2, -1.5], [3.1, 1.0], [2.5, 3.7], [2.2, 4.0], [-2.2, 4.0], [-2.5, 3.7], [-3.1, 1.0]],
                    d=20,
                    turn=90,
                ),
            ),
            dict(box=[1.1, 3.7, 0.06], at=[0, 0, 3.97], colour="#f2f2f2"),
        ],
        c="photo",
        src="TOP",
        tol=0.2,
        base="top face",
    ),
    material="plastic",
    colour="#1c1c1e",
    finish="satin black",
    motion=dict(kind="slide", axis="x", positions=["computer", "LINE", "PHONO"], travel_mm=top(6.0, "three dots 3 mm apart")),
    detail=["A roof-shaped nub that slides on a white plate.", "Three positions 3 mm apart, marked by three dots."],
    refs=[("R_INPUT", "three switches close up"), ("TOP", "straight on"), ("REAR", "side outline"), ("HERO", "at an angle")],
    build=["Roof-shaped block.", "White line on the ridge."],
    unknown=["lower end"],
)
P.part(
    "switch_plate",
    "White slide plate of an input switch",
    "other",
    dict(
        w=est(24.0, "longer than the opening of 17.0 so that it closes it in every position", 3),
        d=est(8.6, "wider than the opening of 7.7", 0.6),
        h=est(0.4, "thickness not visible", 0.2),
    ),
    look=dict(type="plate"),
    dims=dict(depth_under_top=her(1.5, "its face lies under the face of the panel", 0.6)),
    profile=dict(kind="solids", solids=[dict(box=[24.0, 8.6, 0.4])], c="est", src="TOP", tol=3, base="its underside"),
    material="white plastic",
    colour="#d9d9d6",
    finish="satin",
    detail=["On real units it is nearly white; the straight picture shows it in shade."],
    refs=[("R_INPUT", "three plates close up"), ("TOP", "straight on")],
    build=["Flat plate under the opening."],
    unknown=["true length"],
)
P.part(
    "ch_fader_bezel",
    "Frame of the CH FADER switch",
    "bezel",
    dict(w=dt(16.0, "outer edge"), d=dt(10.0, "outer edge"), h=her(0.4, "stands a little proud of the plate", 0.25)),
    look=dict(type="bezel"),
    dims=dict(
        corner_r=dt(1.2, "outer corners", 0.2),
        window_w=top(13.0, "opening"),
        window_d=top(7.6, "opening"),
        floor_under_top=her(1.45, "light floor", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(0, 0, 16.0, 10.0, 1.2), holes=[rr(0, 0, 13.0, 7.6, 0.6)], h=2.4),
            dict(xy=rr(0, 0, 13.6, 8.2, 0.6), h=0.55, colour="#cfcfcc"),
        ],
        c="photo",
        src="TOP",
        tol=0.2,
        base="2.0 mm under the top face",
    ),
    material="plastic",
    colour="#1b1b1c",
    finish="satin black, light grey floor",
    detail=["Its floor is a light plate like that of the input switches."],
    refs=[("TOP", "straight on"), ("R_BOOTH", "close up"), ("TOP_D", "outline")],
    build=["Rounded frame.", "Light floor."],
    unknown=["depth of the floor"],
)
P.part(
    "ch_fader_nub",
    "CH FADER curve switch nub",
    "switch",
    dict(
        w=top(5.9, "along the travel"),
        d=top(6.9, "across the travel"),
        h=her(0.7, "from the light floor to its top, which lies 0.75 mm under the panel", 0.3),
    ),
    look=dict(type="switch", style="slide", cap_color="#1c1c1e"),
    dims=dict(ridge_w=top(1.0, "light line in the middle", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -0.3], [0, 0.45], [0.25, 0.7]], w=5.9, d=6.9, r=0.4),
            dict(box=[1.0, 5.6, 0.08], at=[0, 0, 0.65], colour="#dcdcdc"),
        ],
        c="photo",
        src="TOP",
        tol=0.3,
        base="light floor, 1.45 mm under the top face",
    ),
    material="plastic",
    colour="#1c1c1e",
    finish="satin black",
    motion=dict(kind="slide", axis="x", positions=["late rise", "middle", "SOFT"], travel_mm=top(6.0, "three dots 3 mm apart")),
    detail=[
        "The whole switch is sunk: it does not reach the face of the panel.",
        "Three positions; the maker picture shows the right one.",
    ],
    refs=[("TOP", "straight on"), ("R_BOOTH", "close up"), ("HERO", "at an angle")],
    build=["Small block with a light line."],
    unknown=["exact height"],
)

# ==== 6. windows, meters, sockets of the top ==============================================================================
RED, LWHITE, AMBER = "#ff5254", "#f1ecf4", "#ffb755"
CHC = [RED] + [LWHITE] * 4 + [AMBER] * 10
MAC = [RED] * 2 + [LWHITE] * 4 + [AMBER] * 9
LEDY = [76.0 + 6.1 * i for i in range(15)]
MY = 118.7


def meter(id, name, colours, pitch_ref):
    dots = [dict(cyl=[2.6, 0.5], at=[0, r2(y - MY), 0], colour=c, glow=1.0, bevel=0.1) for y, c in zip(LEDY, colours)]
    P.part(
        id,
        name,
        "led",
        dict(
            w=dt(3.69, "window"), d=dt(96.09, "window"), h=est(0.5, "a dark strip in its own opening, thickness not visible", 0.5)
        ),
        look=dict(type="led_meter", bezel_color="#070708"),
        dims=dict(
            led_dia=top(2.6, "round lights"),
            led_pitch=top(6.1, "fifteen lights in a row", 0.03),
            led_count=top(15, "counted", 0),
            window_end_r=dt(1.84, "both ends are half circles"),
            under_panel=her(1.6, "face of the strip under the face of the panel; the lights at 1.5", 0.3),
        ),
        profile=dict(
            kind="solids",
            solids=[dict(xy=rr(0, 0, 3.69, 96.09, 1.84, 8), h=0.4, colour="#070708")] + dots,
            c="photo",
            src="TOP",
            tol=0.1,
            base="2.0 mm under the top face; zero point = middle of the window",
        ),
        light=dict(colour="red, white, amber", hex=f"{RED}, {LWHITE}, {AMBER}", zone="fifteen round lights"),
        material="black plastic with round light guides",
        colour="#070708",
        finish="gloss black; the lights are milky grey when off",
        detail=[
            "Slot with round ends; the plate edge round it shines a little.",
            "Switched off each light is a pale grey round spot.",
        ],
        refs=[("TOP", "straight on, lit"), pitch_ref, ("R_INPUT", "switched off, close up"), ("TOP_D", "window")],
        build=["Dark strip in the slot.", "Fifteen round lights."],
        unknown=["depth of the lights"],
    )


meter("meter_channel", "Channel level meter", CHC, ("R_EQ2", "switched off, close up"))
meter("meter_master", "Master level meter", MAC, ("R_METER", "switched off, close up"))


def glass(id, name, w, d, r, h, under, colour, refs, detail, solids=(), kind="panel", **kw):
    P.part(
        id,
        name,
        kind,
        dict(w=w, d=d, h=est(h, "thickness not visible", 0.5)),
        look=kw.pop("look", dict(type="panel")),
        dims=dict(
            dict(corner_r=top(r, "corners", 0.2), under_panel=her(under, "its face lies under the face of the plate", 0.3)),
            **kw.pop("dims", {}),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(xy=rr(0, 0, float(w), float(d), r), h=r2(h + under - 1.5), colour=colour),
                dict(
                    xy=rr(0, 0, float(w), float(d), r),
                    h=r2(1.5 - under),
                    at=[0, 0, r2(h + under - 1.5)],
                    colour="#101012",
                    alpha=0.12,
                ),
            ]
            + list(solids),
            c="photo",
            src="TOP",
            tol=0.15,
            base=f"{r2(h + under)} mm under the top face",
            **({"holes": kw.pop("holes")} if "holes" in kw else {}),
        ),
        colour=colour,
        finish="high gloss black",
        material="acrylic or polycarbonate, printed from behind (est)",
        refs=refs,
        detail=detail,
        build=["Clear gloss plate let into its opening, black behind; the words lie 1.5 mm under the top face."],
        unknown=["thickness"],
        **kw,
    )


glass(
    "clip_window",
    "CLIP lamp window",
    dt(12.0, "opening"),
    dt(4.3, "opening"),
    0.3,
    2.4,
    0.1,
    "#070708",
    [("TOP", "lit, straight on"), ("R_USB", "switched off, close up"), ("TOP_D", "opening")],
    ["The word CLIP lights up red.", "Switched off the word is grey."],
    kind="led",
    look=dict(type="led", shape="rect", color=RED),
    light=dict(colour="red", hex=RED, zone="the word CLIP"),
)
glass(
    "source_window",
    "SOURCE window",
    dt(16.06, "opening"),
    dt(14.06, "opening"),
    0.4,
    2.4,
    0.1,
    "#070708",
    [("TOP", "lit, straight on"), ("R_METER", "switched off, close up"), ("TOP_D", "opening")],
    [
        "Two words, one above the other: the chosen source is bright.",
        'The maker picture shows 1/4"JACK in amber and USB in white.',
    ],
    kind="display",
    look=dict(type="display", style="lamp_window", screen_color="#070708", light="#ffb755"),
    light=dict(colour="amber and white", zone="two words"),
)
SPX, SPY, SPW, SPD = 48.93, 264.5, 69.0, 60.8
SENDH = [moved(circ(x, y, 13.45), -SPX, -SPY) for x, y in ((27.8, 245.1), (48.0, 245.1), (68.2, 245.1), (26.8, 278.6))]
P.part(
    "send_field",
    "Gloss field of the SEND keys and the display",
    "panel",
    dict(w=top(SPW, "x 14.43 to 83.43"), d=top(SPD, "y 234.1 to 294.9"), h=est(2.0, "thickness not visible", 0.5)),
    look=dict(type="panel"),
    dims=dict(
        corner_r=top(0.4, "corners", 0.2),
        under_panel=her(0.1, "edge of the field under the face of the plate", 0.2),
        print_under_panel=her(0.5, "white print and black colour lie behind a clear layer", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rr(0, 0, SPW, SPD, 0.4),
                holes=SENDH + [moved(rr(60.2, 279.3, 34.0, 17.1, 0.1), -SPX, -SPY)],
                h=1.6,
                colour="#060607",
            ),
            dict(xy=rr(0, 0, SPW, SPD, 0.4), holes=SENDH, h=0.4, at=[0, 0, 1.6], colour="#101012", alpha=0.12),
        ],
        c="photo",
        src="TOP",
        tol=0.15,
        base="2.1 mm under the top face; zero point = x 48.93, y 264.5",
    ),
    material="acrylic or polycarbonate, printed from behind (est)",
    colour="#060607",
    finish="mirror gloss black",
    detail=[
        "Four round keys go through it, the display lies behind it.",
        "White printed words and thin grey lines that lead from the three keys to the display.",
    ],
    refs=[
        ("TOP", "straight on"),
        ("R_SEND", "close up"),
        ("L_SEND", "lit, at an angle"),
        ("TOP_D", "outline"),
        ("HERO", "gloss"),
    ],
    build=["Flat gloss plate with four round holes."],
    unknown=["thickness"],
)
P.part(
    "display",
    "BPM display",
    "display",
    dict(
        w=top(34.0, "lit field, x 43.2 to 77.2; the drawing gives the same window", 0.15),
        d=top(17.1, "lit field, y 270.75 to 287.85", 0.15),
        h=est(0.06, "only its lit field shows through the gloss plate", 0.3),
    ),
    look=dict(type="display", style="oled", screen_color="#0d0e24", light="#ffffff"),
    dims=dict(
        inner_frame_w=dt(29.4, "inner frame in the drawing: the part that carries text"),
        inner_frame_d=dt(14.2, "inner frame in the drawing"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[34.0, 17.1, 0.06], colour="#0d0e24", glow=0.5)],
        c="photo",
        src="TOP",
        tol=0.15,
        base="2.06 mm under the top face: the picture lies about 2 mm deep behind the clear plate (cameras, 0.3)",
    ),
    light=dict(colour="white dots on dark blue", zone="text"),
    material="small LCD or OLED module behind the gloss field (est)",
    colour="#0d0e24",
    finish="gloss",
    detail=[
        "Shows BPM or the time value, AUTO or TAP, and the state of the TIME knob (CLICK in a frame).",
        "The review unit shows white text on a slightly grey field; the maker picture white text on dark blue.",
    ],
    refs=[("TOP", "lit, straight on"), ("R_SEND", "lit, close up"), ("L_SEND", "lit, at an angle"), ("TOP_D", "window")],
    build=["Thin lit field in the window of the black layer, under the clear one.", "White dot text."],
    unknown=["true pixel count"],
)
P.part(
    "soniclink_field",
    "SonicLink field",
    "panel",
    dict(w=top(61.9, "x 228.2 to 290.1"), d=top(17.6, "y 364.6 to 382.2"), h=est(2.0, "thickness not visible", 0.5)),
    look=dict(type="panel"),
    dims=dict(
        corner_r=top(0.4, "corners", 0.2),
        under_panel=her(0.1, "edge of the field under the face of the plate", 0.2),
        print_under_panel=her(0.5, "white print and black colour lie behind a clear layer", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(0, 0, 61.9, 17.6, 0.4), holes=[rr(277.0 - 259.13, 0, 12.5, 9.5, 1.3)], h=1.6, colour="#060607"),
            dict(
                xy=rr(0, 0, 61.9, 17.6, 0.4),
                holes=[rr(277.0 - 259.13, 0, 12.5, 9.5, 1.3)],
                h=0.4,
                at=[0, 0, 1.6],
                colour="#101012",
                alpha=0.12,
            ),
        ],
        c="photo",
        src="TOP",
        tol=0.15,
        base="2.1 mm under the top face; zero point = x 259.13, y 373.4",
    ),
    material="acrylic or polycarbonate, printed from behind (est)",
    colour="#060607",
    finish="mirror gloss black",
    light=dict(colour="turquoise, white when off", zone="the sign at the left (blank zone)"),
    detail=[
        "A sign and a word mark at the left (blank zones), the PAIRING key at the right.",
        "The sign lights up turquoise when headphones are linked.",
    ],
    refs=[("TOP", "straight on"), ("L_PHONES", "lit, close up"), ("R_PHONES", "switched off, close up"), ("TOP_D", "outline")],
    build=["Flat gloss plate with one opening."],
    unknown=["thickness"],
)
UL = her(2.2, "front edge of the lid above the panel", 0.4)
P.part(
    "usb_frame",
    "Frame of the MULTI I/O socket",
    "bezel",
    dict(
        w=dt(20.7, "x 265.7 to 286.4", 0.2),
        d=dt(26.2, "y 19.4 to 45.6", 0.2),
        h=fro(0.3, "stands a little proud of the plate: outline of the front picture", 0.1),
    ),
    look=dict(type="bezel"),
    dims=dict(
        light_under_top=her(1.2, "light bar", 0.3),
        corner_r=top(1.4, "outer corners", 0.2),
        floor_y0=top(36.3, "the front third is closed"),
        light_w=top(15.0, "light bar"),
        light_d=top(1.9, "light bar"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(0, 0, 20.7, 26.2, 1.4), holes=[rr(0, 0, 18.8, 24.3, 0.7)], h=3.8),
            dict(box=[19.4, 8.6, 2.2], at=[0, 8.2, 0]),
            dict(box=[19.4, 17.0, 0.4], at=[0, -4.3, 0], colour="#0a0a0b"),
            dict(xy=rr(0, 7.45, 15.0, 1.9, 0.6), h=0.1, at=[0, 0, 2.2], colour="#ffffff", glow=1.0),
        ],
        c="photo",
        src="TOP",
        tol=0.25,
        base="3.5 mm under the top face; zero point = x 276.05, y 32.5",
    ),
    light=dict(colour="white", zone="bar in front of the lid"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black",
    detail=[
        "A frame with a hinged lid at the rear and a white light bar at the front.",
        "The USB type C socket lies under the lid and is on no picture.",
    ],
    refs=[("TOP", "straight on"), ("R_USB", "close up, light off"), ("TOP_D", "outline"), ("HERO", "at an angle")],
    build=["Rounded frame.", "Closed front third with the light bar."],
    unknown=["the socket under the lid", "depth of the well"],
)
P.part(
    "usb_lid",
    "Lid of the MULTI I/O socket",
    "other",
    dict(w=top(17.5, "x 267.3 to 284.8"), d=top(13.0, "y 22.8 to 35.8"), h=UL),
    look=dict(type="bezel"),
    dims=dict(
        top_d=top(10.1, "flat top, y 22.9 to 33.0"),
        lip_d=top(1.9, "sloping lip at its front, y 33.7 to 35.6", 0.3),
        hinge_w=top(16.0, "round hinge behind it", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                side=[
                    [-6.4, -3.0],
                    [-6.4, -1.4],
                    [-1.4, 0.4],
                    [3.6, 2.2],
                    [3.95, 2.2],
                    [4.3, 1.9],
                    [4.6, -0.3],
                    [6.2, -0.6],
                    [6.4, -0.8],
                    [6.4, -3.0],
                ],
                w=17.5,
                round=0.15,
            ),
            dict(cyl=[2.2, 16.0], at=[-8.0, -7.6, -1.9], axis=[1, 0, 0]),
        ],
        c="photo",
        src="TOP",
        tol=0.4,
        base="top face; zero point = x 276.05, y 29.3",
    ),
    material="soft plastic or rubber",
    colour="#262628",
    finish="satin black",
    motion=dict(kind="hinge", axis="x", at="rear edge"),
    detail=[
        "A wedge that rises toward the player from 1.4 mm under the panel to 2.2 mm above it, with a lip for the finger.",
        "A light grey outline of a USB type C plug is printed on it.",
        "Same kind of lid as on the players of the maker.",
    ],
    refs=[("R_USB", "close up"), ("TOP", "straight on"), ("HERO", "at an angle"), ("R_REAR", "from behind")],
    build=["Wedge with a front lip.", "Round hinge.", "Print the plug outline."],
    unknown=["underside", "exact slope"],
)
for id, name, ring, h, solids, refs, unk in (
    (
        "jack_35",
        "PHONES socket 3.5 mm",
        dt(9.8, "outer ring"),
        fro(0.8, "inner collar; the flat outer ring only 0.3", 0.15),
        [
            dict(
                rz=rows((2.9, 0), (4.9, 0), (4.9, 0.1), (4.5, 0.3), (3.45, 0.3), (3.4, 0.7), (3.2, 0.8), (2.9, 0.8), (2.9, 0)),
                colour="#2a2a2c",
            ),
            dict(rz=rows((1.75, -1), (2.9, -1), (2.9, 0.5), (2.6, 0.6), (1.75, 0.3), (1.75, -1)), colour="#4a4b4d", metal=True),
            dict(cyl=[3.6, 0.1], at=[0, 0, -1.0], colour="#040404"),
        ],
        [("TOP", "straight on"), ("L_PHONES", "close up"), ("R_PHONES", "close up"), ("TOP_D", "outline")],
        "inside",
    ),
    (
        "jack_635",
        "PHONES socket 6.35 mm",
        dt(10.8, "outer ring"),
        fro(1.0, "ring above the plate", 0.1),
        [
            dict(rz=rows((4.75, 0), (5.4, 0), (5.4, 0.8), (5.2, 1.0), (4.75, 1.0), (4.75, 0)), colour="#2a2a2c"),
            dict(
                rz=rows((3.2, -1.5), (4.72, -1.5), (4.72, 0.8), (4.45, 1.0), (4.0, 0.95), (3.2, 0.1), (3.2, -1.5)),
                colour="#d8b65a",
                metal=True,
            ),
            dict(cyl=[6.5, 0.1], at=[0, 0, -1.5], colour="#2a2214"),
        ],
        [
            ("TOP", "straight on"),
            ("L_PHONES", "close up: the ring is dark nickel there"),
            ("R_PHONES", "close up"),
            ("TOP_D", "outline"),
        ],
        "inside",
    ),
):
    P.part(
        id,
        name,
        "socket",
        dict(dia=ring, h=h),
        look=dict(
            type="socket",
            style="jack_3_5" if "35" == id[-2:] and "6" not in id else "jack_6_35",
            ring_color="#d8b65a" if id == "jack_635" else "#4a4b4d",
        ),
        dims=dict(
            **(
                {"gold_outer_dia": top(9.43, "bright ring"), "gold_inner_dia": top(6.43, "hole")}
                if id == "jack_635"
                else {"metal_outer_dia": top(5.8, "inner ring", 0.3), "hole_dia": top(3.5, "hole", 0.2)}
            )
        ),
        profile=dict(kind="solids", solids=solids, c="photo", src="TOP", tol=0.2, base="top face"),
        material="plastic and plated metal",
        colour="#2a2a2c",
        finish="satin black, bright ring",
        refs=refs,
        detail=["Upright socket in the top panel at the front right."],
        build=["Stepped ring.", "Metal ring.", "Dark hole."],
        unknown=[unk],
        standard="3.5 mm stereo jack" if id == "jack_35" else "6.35 mm stereo jack",
    )
P.part(
    "touch_window",
    "Headphone touch area on the front",
    "display",
    dict(w=df(18.5, "square window"), d=df(18.84, "square window, z 39.26 to 58.1"), h=est(0.6, "thickness not visible", 0.4)),
    look=dict(type="display", style="touch_area", screen_color="#050506"),
    dims=dict(corner_r=fro(0.5, "corners", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rr(0, 0, 18.5, 18.84, 0.5), h=0.6, colour="#050506")],
        c="drw",
        src="FRONT_D",
        tol=0.15,
        base="0.5 mm inside the front face",
    ),
    material="gloss plastic plate over an NFC antenna (ISO/IEC 15693)",
    colour="#050506",
    finish="mirror gloss black",
    detail=[
        "Four corner brackets and a headphone sign are printed on it in light grey.",
        "Headphones held against it are paired with SonicLink.",
    ],
    refs=[
        ("FRONT", "straight on"),
        ("FRONT_D", "outline"),
        ("L_FRONT", "real unit"),
        ("TERM", "touch area in the list of terminals"),
    ],
    build=["Flat gloss plate level with the front.", "Print brackets and sign."],
    unknown=["thickness"],
)

# ==== 7. sockets of the rear ==============================================================================================
RY = r2(REAR_Y)
gone = lambda v, how, tol=0.4: top(r2(v + RY), how + f"; the panel lies {RY} mm behind the edge of the top plate", tol)
RCA = lambda c: [
    dict(rz=[[1.6, 0.8], [3.1, 0.8], [3.1, r2(RY + 4.2)], [2.6, r2(RY + 4.4)], [1.6, r2(RY + 4.4)], [1.6, 0.8]], colour=c),
    dict(rz=[[4.15, 0], [5.5, 0], [5.5, 1.6], [5.1, 2.0], [4.15, 2.0], [4.15, 0]], colour="#1c1c1d"),
    dict(
        rz=[
            [3.1, 0],
            [4.15, 0],
            [4.15, r2(RY + 4.1)],
            [3.95, r2(RY + 4.6)],
            [3.6, r2(RY + 4.9)],
            [3.3, r2(RY + 4.85)],
            [3.1, r2(RY + 4.6)],
            [3.1, 0],
        ],
        colour="#d9bf62",
        metal=True,
    ),
    dict(cyl=[3.2, 0.2], at=[0, 0, 0.9], colour="#050505"),
]
for c, code in (("white", "#e9e6df"), ("red", "#d3131b")):
    P.part(
        f"rca_{c}",
        f"RCA socket, {c}",
        "socket",
        dict(dia=rea(11.0, "black foot ring", 0.3), h=gone(4.9, "to y -4.9 seen from above behind the rear edge")),
        look=dict(type="socket", style=f"rca_{c}", ring_color="#d9bf62"),
        dims=dict(
            barrel_dia=rea(8.3, "gold barrel"),
            insert_dia=rea(6.2, "coloured plastic"),
            hole_dia=rea(3.2, "hole for the plug pin"),
        ),
        profile=dict(kind="solids", solids=RCA(code), c="photo", src="REAR", tol=0.2, base="rear panel"),
        material="gold plated metal with a plastic insert on a black foot",
        colour="#d9bf62",
        finish="bright gold",
        standard="RCA (phono) socket",
        detail=["White = left, red = right.", "The sockets of a pair stand 14.0 mm apart, one above the other."],
        refs=[
            ("REAR", "seven sockets of each colour straight on"),
            ("REAR_D", "places"),
            ("TOP", "how far they stand out"),
            ("R_REAR", "real unit"),
        ],
        build=["Black foot ring.", "Gold barrel.", "Coloured insert with its hole."],
        unknown=["depth of the hole"],
    )
HEX = [[8.08 * COS(60 * i), 8.08 * SIN(60 * i)] for i in range(6)]
P.part(
    "jack_rear",
    "Rear socket 6.35 mm with nut",
    "socket",
    dict(dia=rea(16.9, "thin black washer"), h=gone(5.6, "bush to y -5.6 seen from above behind the rear edge")),
    look=dict(type="socket", style="jack_6_35 hex", ring_color="#d6b45a"),
    dims=dict(
        hex_across_corners=rea(16.16, "nut, corners left and right"),
        hex_across_flats=rea(14.0, "nut"),
        nut_top=gone(1.0, "to y -1.0", 0.5),
        bush_dia=rea(11.9, "black bush"),
        gold_ring_outer=rea(9.0, "gold ring"),
        gold_ring_inner=rea(6.4, "hole"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[16.9, 0.6], colour="#1f1f20"),
            dict(xy=[[r2(a), r2(b)] for a, b in HEX], h=r2(RY + 0.4), at=[0, 0, 0.6], colour="#cfd1d3", metal=True, bevel=0.3),
            dict(
                rz=[
                    [4.5, 0],
                    [5.95, 0],
                    [5.95, r2(RY + 3.2)],
                    [5.3, r2(RY + 3.9)],
                    [5.2, r2(RY + 5.3)],
                    [4.95, r2(RY + 5.6)],
                    [4.5, r2(RY + 5.6)],
                    [4.5, 0],
                ],
                colour="#1a1a1b",
            ),
            dict(
                rz=[
                    [3.2, r2(RY + 3)],
                    [4.5, r2(RY + 3)],
                    [4.5, r2(RY + 5.5)],
                    [4.1, r2(RY + 5.55)],
                    [3.5, r2(RY + 5.2)],
                    [3.2, r2(RY + 4.6)],
                    [3.2, r2(RY + 3)],
                ],
                colour="#d6b45a",
                metal=True,
            ),
            dict(cyl=[6.42, 0.2], at=[0, 0, r2(RY + 2.8)], colour="#2a2214"),
        ],
        c="photo",
        src="REAR",
        tol=0.3,
        base="rear panel",
    ),
    material="plastic bush, plated nut, gold plated ring",
    colour="#cfd1d3",
    finish="bright nut, black bush, bright gold",
    standard="6.35 mm jack",
    detail=["Nut with two corners left and right.", "Used for RETURN, SEND and BOOTH."],
    refs=[("REAR", "six sockets straight on"), ("REAR_D", "places"), ("TOP", "how far they stand out"), ("R_REAR", "real unit")],
    build=["Washer.", "Six-sided nut.", "Black bush.", "Gold ring."],
    unknown=["inside"],
)
P.part(
    "xlr_out",
    "MASTER XLR socket, male",
    "socket",
    dict(
        dia=rea(22.4, "black flange"),
        h=est(2.0, "seen from above it does not reach past the edge of the top plate, so less than " + str(r2(RY + 0.3)), 1.2),
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        cavity_dia=rea(15.2, "opening at the floor"),
        rim_dia=rea(14.6, "inner edge of the flat ring", 0.4),
        pin_dia=rea(1.9, "three gold pins", 0.3),
        pin_x=rea(3.75, "upper pins left and right of the middle"),
        pin_down=rea(3.9, "third pin under the middle"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[7.6, 0], [11.2, 0], [11.2, 1.4], [10.7, 2.0], [7.9, 2.0], [7.6, 1.6], [7.6, 0]], colour="#212123"),
            dict(rz=[[0, -10.5], [8.1, -10.5], [8.1, 0], [7.6, 0], [7.6, -10], [0, -10]], colour="#0b0b0c"),
            dict(box=[4.4, 4.4, 0.9], at=[-8.8, -8.8, 0], turn=45, colour="#212123"),
            dict(box=[4.4, 4.4, 0.9], at=[8.8, 8.8, 0], turn=45, colour="#212123"),
        ]
        + [
            dict(cyl=[1.9, 8.5], at=[x, y, -10], bevel=0.5, colour="#d6b45a", metal=True)
            for x, y in ((-3.75, -0.2), (3.75, -0.2), (0, 3.9))
        ],
        c="photo",
        src="REAR",
        tol=0.3,
        base="rear panel; y down",
    ),
    material="plastic shell, gold plated pins",
    colour="#212123",
    finish="satin black",
    standard="XLR 3-pin male",
    detail=[
        "A small screw at the upper left and at the lower right holds each socket.",
        "On the real unit the cavity is deep and the pins stand far inside.",
    ],
    refs=[("REAR", "two sockets straight on"), ("REAR_D", "places"), ("R_REAR", "real unit at an angle")],
    build=["Flat ring.", "Dark floor.", "Three pins."],
    unknown=["depth of the cavity: drawn 10 mm deep behind the panel (est), pins ending 1.5 mm behind it"],
)


def _reach(a):
    """edge of the four holes of the MIC socket that run into each other, seen from the middle: large hole 6.4, small ones 2.5 at 4.0, 4.0 and 4.1"""
    out = 3.2
    for x, y in ((-4.0, 0), (4.0, 0), (0, 4.1)):
        b = x * COS(a) + y * SIN(a)
        q = b * b - (x * x + y * y) + 1.25**2
        if b > 0 and q >= 0:
            out = max(out, b + math.sqrt(q))
    return out


CORE_HOLE = [[r2(_reach(a) * COS(a)), r2(_reach(a) * SIN(a))] for a in range(0, 360, 3)]
P.part(
    "combo_in",
    "MIC combination socket",
    "socket",
    dict(dia=rea(23.7, "outer ring"), h=gone(3.6, "to y -3.6 seen from above behind the rear edge")),
    look=dict(type="socket", style="combo"),
    dims=dict(
        front_ring_dia=rea(20.5, "front edge of the ring", 0.3),
        cavity_dia=rea(18.8, "inner edge of the ring"),
        core_dia=rea(15.8, "dark grey core"),
        centre_hole_dia=rea(6.4, "hole for a 6.35 mm plug"),
        pin_hole_dia=rea(2.5, "three small holes that touch it", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [9.4, 0],
                    [11.85, 0],
                    [11.85, r2(RY + 1.6)],
                    [10.25, r2(RY + 3.4)],
                    [9.9, r2(RY + 3.6)],
                    [9.4, r2(RY + 3.3)],
                    [9.4, 0],
                ],
                colour="#212123",
            ),
            dict(rz=[[0, -10.5], [9.9, -10.5], [9.9, 0], [9.4, 0], [9.4, -10], [0, -10]], colour="#040404"),
            dict(xy=circ(0, 0, 15.8, 60), holes=[CORE_HOLE], h=r2(RY + 12.4), at=[0, 0, -10], colour="#38383a"),
        ]
        + [
            dict(box=[4.6, 4.6, 1.0], at=[-9.0, -9.2, 0], turn=45, colour="#212123"),
            dict(box=[4.6, 4.6, 1.0], at=[9.0, 9.2, 0], turn=45, colour="#212123"),
        ],
        c="photo",
        src="REAR",
        tol=0.3,
        base="rear panel; y down",
    ),
    material="plastic",
    colour="#212123",
    finish="satin black",
    standard="XLR 3-pin female and 6.35 mm jack in one",
    detail=[
        "A sloping ring, a black gap and a dark grey core with one large and three small holes.",
        "Two small screws, upper left and lower right.",
    ],
    refs=[("REAR", "straight on"), ("REAR_D", "place"), ("R_REAR", "real unit at an angle"), ("TOP", "how far it stands out")],
    build=["Sloping ring.", "Black gap.", "Core with four holes."],
    unknown=["how far the core lies under the ring", "depth of the holes: drawn 6 to 10 mm (est)"],
)
RJ = [[-8.05, 6.7], [-8.05, -6.7], [8.05, -6.7], [8.05, 6.7]]
RJI = [
    [-6.2, -4.35],
    [6.2, -4.35],
    [6.2, 2.7],
    [3.6, 2.7],
    [3.6, 4.35],
    [1.85, 4.35],
    [1.85, 6.0],
    [-1.85, 6.0],
    [-1.85, 4.35],
    [-3.6, 4.35],
    [-3.6, 2.7],
    [-6.2, 2.7],
]
P.part(
    "rj45",
    "LINK socket",
    "socket",
    dict(
        w=rea(16.1, "bright shell, x 47.0 to 63.1"),
        d=rea(13.4, "z 13.1 to 26.5"),
        h=est(0.6, "stands about level with the panel; seen from above it does not show", 0.6),
    ),
    look=dict(type="socket", style="rj45"),
    dims=dict(
        cutout_w=rea(18.4, "cut-out in the panel, x 45.8 to 64.2", 0.3),
        cutout_d=rea(14.6, "z 13.1 to 27.7", 0.3),
        ear_w=rea(21.6, "slots at its upper and lower end, x 44.2 to 65.8", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=RJ, holes=[RJI], h=0.6, colour="#d3d5d6", metal=True), dict(xy=RJI, h=0.05, colour="#08080a")]
        + [dict(box=[0.45, 2.2, 0.3], at=[r2(-3.6 + 1.03 * i), -3.1, 0.05], colour="#b79a45", metal=True) for i in range(8)]
        + [dict(box=[1.0, 0.6, 0.5], at=[s * 8.5, y, 0], colour="#d3d5d6", metal=True) for s in (1, -1) for y in (-2.6, 2.6)]
        + [dict(box=[1.0, 0.9, 0.5], at=[x, -7.1, 0], colour="#d3d5d6", metal=True) for x in (-4, 4)],
        c="photo",
        src="REAR",
        tol=0.25,
        base="rear panel; y down",
    ),
    material="plated steel shell",
    colour="#d3d5d6",
    finish="bright metal, black inside",
    standard="RJ45",
    detail=[
        "The latch notch points down, eight gold contacts lie at the top.",
        "It stands in a larger black cut-out with slots at the four corners.",
    ],
    refs=[("REAR", "straight on"), ("REAR_D", "outline"), ("R_REAR", "real unit at an angle")],
    build=["Bright frame with the stepped opening.", "Dark floor.", "Eight contacts."],
    unknown=["depth"],
)
P.part(
    "usb_c_rear",
    "USB type C socket for a computer",
    "socket",
    dict(w=rea(9.2, "bright shell", 0.3), d=rea(3.4, "bright shell", 0.3), h=est(0.3, "level with the panel", 0.4)),
    look=dict(type="socket", style="usb_c"),
    dims=dict(
        ring_w=rea(11.0, "light line printed round the opening, z 12.3 to 17.2"),
        ring_d=rea(4.9, "light line"),
        tongue_w=rea(6.6, "tongue", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(0, 0, 9.2, 3.4, 1.69, 8), holes=[rr(0, 0, 8.5, 2.7, 1.34, 8)], h=0.3, colour="#8b8d90", metal=True),
            dict(xy=rr(0, 0, 8.5, 2.7, 1.34, 8), h=0.03, colour="#070708"),
            dict(box=[6.6, 0.75, 0.2], colour="#3a3a3b"),
        ],
        c="photo",
        src="REAR",
        tol=0.2,
        base="rear panel; y down",
    ),
    material="steel shell, plastic tongue",
    colour="#8b8d90",
    finish="thin bright edge, black inside",
    standard="USB type C",
    refs=[("REAR", "straight on"), ("REAR_D", "outline"), ("R_REAR", "real unit")],
    detail=["A light grey line is printed round it."],
    build=["Thin shell.", "Dark inside.", "Tongue."],
    unknown=["depth"],
)
IO = [[-14.75, -7.6], [-11.6, -11.0], [11.6, -11.0], [14.75, -7.6], [14.75, 5.3], [9.3, 11.0], [-9.3, 11.0], [-14.75, 5.3]]
II = [[-12.7, -7.6], [-11.7, -8.6], [11.7, -8.6], [12.7, -7.6], [12.7, 3.3], [7.6, 8.4], [-7.6, 8.4], [-12.7, 3.3]]
P.part(
    "iec_inlet",
    "AC IN socket",
    "socket",
    dict(
        w=rea(49.0, "flange with both ears, x 247.0 to 296.0"),
        d=rea(22.0, "z 8.5 to 30.5"),
        h=gone(3.6, "face of the body at y -3.6 seen from above behind the rear edge"),
    ),
    look=dict(type="socket", style="iec"),
    dims=dict(
        body_w=rea(29.5, "x 256.8 to 286.3"),
        cavity_w=rea(25.4, "x 258.8 to 284.2"),
        cavity_d=rea(17.0, "z 11.1 to 28.1"),
        pin_w=rea(2.1, "three upright blades"),
        pin_d=rea(4.0, "three upright blades"),
        outer_pins_apart=rea(14.0, "middle to middle"),
        ear_hole_apart=rea(40.0, "screws at x 251.5 and 291.5"),
        flange_h=gone(1.4, "ears seen from above", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-24.5, -1.6],
                    [-22.8, -4.2],
                    [-13.5, -11.0],
                    [13.5, -11.0],
                    [22.8, -4.2],
                    [24.5, -1.6],
                    [24.5, 1.6],
                    [22.8, 4.2],
                    [12.5, 11.0],
                    [-12.5, 11.0],
                    [-22.8, 4.2],
                    [-24.5, 1.6],
                ],
                h=r2(RY + 1.2),
                round=0.5,
            ),
            dict(cyl=[7.6, r2(RY + 1.4)], at=[-20.0, 0.1, 0], bevel=0.3),
            dict(cyl=[7.6, r2(RY + 1.4)], at=[20.0, 0.1, 0], bevel=0.3),
            dict(xy=IO, h=r2(RY + 3.6), round=0.8),
            dict(xy=II, h=30, at=[0, 0, -10.0], cut=True),
            dict(xy=II, h=0.3, at=[0, 0, -10.0], colour="#0b0b0c"),
        ]
        + [
            dict(box=[2.1, 4.0, 14.0], at=[x, y, -10.0], bevel=0.7, colour="#d9dadb", metal=True)
            for x, y in ((-7.05, -1.85), (7.05, -1.85), (0, 2.15))
        ],
        c="photo",
        src="REAR",
        tol=0.3,
        base="rear panel; zero point = middle at x 271.5, z 19.5; y down",
    ),
    material="plastic",
    colour="#232324",
    finish="satin black, bright blades",
    standard="IEC 60320 C14",
    detail=[
        "Lying socket: earth blade below, two blades above, lower corners of the cavity cut off.",
        "Two pointed ears with a screw each.",
    ],
    refs=[("REAR", "straight on"), ("REAR_D", "outline"), ("R_REAR", "real unit at an angle"), ("TOP", "how far it stands out")],
    build=["Flat flange with pointed ears.", "Raised body with the cavity.", "Three blades."],
    unknown=["depth of the cavity: drawn 14 mm deep (est)"],
)
P.part(
    "power_guard",
    "Guard round the power switch",
    "bezel",
    dict(
        w=rea(24.0, "x 259.6 to 283.6"),
        d=rea(22.1, "z 36.3 to 58.4"),
        h=gone(4.5, "rails to y -4.5 seen from above behind the rear edge"),
    ),
    look=dict(type="bezel"),
    dims=dict(
        rail_w=rea(1.8, "left and right rail"),
        rail_x=rea(9.6, "middle of a rail from the middle"),
        window_w=rea(16.8, "opening", 0.3),
        window_d=rea(13.2, "opening", 0.3),
        corner_r=rea(1.0, "outer corners", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(0, 0, 24.0, 22.1, 1.0), holes=[rr(0, -0.15, 16.8, 13.2, 0.4)], h=r2(RY + 0.7), round=0.3),
            dict(inset=[[0, 0], [0, r2(RY + 4.1)], [0.35, r2(RY + 4.5)]], w=1.8, d=21.9, r=0.4, at=[-9.6, 0, 0]),
            dict(inset=[[0, 0], [0, r2(RY + 4.1)], [0.35, r2(RY + 4.5)]], w=1.8, d=21.9, r=0.4, at=[9.6, 0, 0]),
            dict(box=[16.8, 13.2, 0.1], at=[0, -0.15, 0], colour="#050505"),
        ],
        c="photo",
        src="REAR",
        tol=0.35,
        base="rear panel",
    ),
    material="plastic",
    colour="#232324",
    finish="satin black",
    detail=[
        "Two upright rails left and right of the switch keep it from being pressed by accident.",
        "On the real unit the rails curve outward in the middle.",
    ],
    refs=[("REAR", "straight on"), ("REAR_D", "outline"), ("R_REAR", "real unit at an angle"), ("TOP", "how far it stands out")],
    build=["Frame with a window.", "Two rails over the full height."],
    unknown=["exact curve of the rails"],
)
P.part(
    "power_switch",
    "Power switch",
    "button",
    dict(
        w=rea(15.6, "x 263.7 to 279.3"),
        d=rea(11.6, "z 41.7 to 53.3"),
        h=gone(4.6, "face at y -4.6 seen from above behind the rear edge"),
    ),
    look=dict(type="switch", style="power button", cap_color="#2b2b2c"),
    dims=dict(corner_r=rea(1.0, "corners", 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, r2(RY + 3.9)], [0.15, r2(RY + 4.3)], [0.6, r2(RY + 4.6)]], w=15.6, d=11.6, r=1.0)],
        c="photo",
        src="REAR",
        tol=0.35,
        base="rear panel",
    ),
    material="plastic",
    colour="#2b2b2c",
    finish="satin black",
    motion=dict(kind="press, locks", axis="y", travel_mm=est(3, "usual travel of a mains button", 1.5)),
    detail=["Plain face without print; the power sign stands beside it."],
    refs=[("REAR", "straight on"), ("REAR_D", "outline"), ("R_REAR", "real unit at an angle")],
    build=["Rounded block."],
    unknown=["reach when pressed in"],
)
GH = RY + 13.7
KN = [
    dict(
        path=[
            [r2(6.12 * SIN(a + s * 9 * q)), r2(-6.12 * COS(a + s * 9 * q)), r2(z0 + 0.7 + (GH / 2 - 1.5) * q)]
            for q in (0, 0.25, 0.5, 0.75, 1)
        ],
        dia=0.16,
        colour="#8f9193",
        metal=True,
    )
    for z0 in (0, GH / 2 + 0.1)
    for s in (1, -1)
    for a in range(0, 360, 12)
]
P.part(
    "ground_post",
    "SIGNAL GND post",
    "socket",
    dict(
        dia=rea(12.3, "knurled head"),
        h=gone(13.7, "outer face at y -13.7, the rearmost point of the unit: 437.5 less 423.8", 0.5),
    ),
    look=dict(type="terminal", style="ground", cap_color="#c4c6c8"),
    dims=dict(
        face_dia=rea(10.8, "turned face inside the edge", 0.3),
        edge_chamfer=rea(0.7, "round the face", 0.2),
        knurl_count=est(60, "fine crossed lines, estimated from the teeth on the rim of the straight picture", 12),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=rows((5.6, 0), (6.15, 0.6), (6.15, GH / 2 - 0.7), (5.6, GH / 2 - 0.1)), metal=True, colour="#c4c6c8"),
            dict(cyl=[7.0, r2(GH / 2 + 0.3)], metal=True, colour="#6e7072"),
            dict(rz=rows((5.6, GH / 2 + 0.1), (6.15, GH / 2 + 0.7), (6.15, GH - 0.7), (5.4, GH)), metal=True, colour="#c4c6c8"),
            dict(cyl=[10.8, 0.04], at=[0, 0, r2(GH)], metal=True, colour="#d5d7d9"),
        ]
        + KN,
        c="photo",
        src="REAR",
        tol=0.4,
        base="rear panel",
    ),
    material="nickel plated metal",
    colour="#c4c6c8",
    finish="bright, diamond knurl, finely turned face",
    motion=dict(kind="screw"),
    detail=[
        "Two halves with a crossed knurl; the outer one turns and clamps the earth lead.",
        "Only the crossed lines are drawn here; the real knurl is finer.",
    ],
    refs=[
        ("REAR", "two posts straight on"),
        ("R_REAR", "knurl close up"),
        ("TOP", "how far they stand out"),
        ("R_MIC", "from above"),
    ],
    build=["Two turned cylinders with chamfers.", "Diamond knurl.", "Turned face."],
    unknown=["where the two halves meet"],
)
P.part(
    "cord_clip",
    "Grey hook at the lower edge of the rear panel",
    "other",
    dict(w=rea(8.0, "x 137.4 to 145.4"), d=rea(5.8, "z 5.2 to 11.0"), h=est(0.3, "about level with the panel", 0.5)),
    look=dict(type="plate"),
    dims=dict(notch_w=rea(5.0, "cut in the upper edge", 0.3), notch_d=rea(2.7, "cut in the upper edge", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-4.0, -2.9],
                    [-2.8, -2.9],
                    [-2.5, -2.5],
                    [-2.5, 0.1],
                    [-1.9, -0.4],
                    [1.9, -0.4],
                    [2.5, 0.1],
                    [2.5, -2.5],
                    [2.8, -2.9],
                    [4.0, -2.9],
                    [4.0, 1.7],
                    [2.9, 2.9],
                    [-2.9, 2.9],
                    [-4.0, 1.7],
                ],
                h=0.3,
            )
        ],
        c="photo",
        src="REAR",
        tol=0.25,
        base="rear panel; y down",
    ),
    material="bare metal or grey plastic",
    colour="#9fa6a8",
    finish="light grey, matt",
    refs=[("REAR", "lower edge under MASTER"), ("REAR_D", "outline"), ("R_REAR", "real unit: bright metal")],
    detail=["A U-shaped tab in a notch of the panel; the frame line of MASTER is cut out for it."],
    build=["Small U-shaped field."],
    unknown=["what it is for", "depth"],
)
P.part(
    "lock_slot",
    "Security slot",
    "other",
    dict(w=rea(3.0, "x 9.0 to 12.0"), d=rea(7.0, "z 37.1 to 44.1"), h=est(0.02, "a hole: drawn as a dark field", 0.1)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=rea(0.8, "corners", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rr(0, 0, 3.0, 7.0, 0.8), h=0.02, colour="#030303")],
        c="photo",
        src="REAR",
        tol=0.15,
        base="rear panel",
    ),
    material="hole in the steel panel",
    colour="#030303",
    standard="Kensington lock",
    refs=[("REAR", "straight on"), ("REAR_D", "outline"), ("R_REAR", "real unit")],
    detail=["A printed padlock stands above it."],
    build=["Upright slot with round corners."],
)

# ==== 8. places ===========================================================================================================
P.place(
    "case",
    "case",
    W / 2,
    top(CY, "middle between the rear flange and the joint with the front panel", 0.4),
    0.0,
    note="heights of its outline count from the desk",
)
P.place(
    "front_panel",
    "front_panel",
    W / 2,
    top(421.1, "middle of its thickness"),
    0.0,
    note="heights of its outline count from the desk",
)
P.place("top_panel", "top_panel", MC[0], MC[1], HB)
P.place("fader_panel", "fader_panel", FC[0], FC[1], HB)
P.place(
    "rear_panel", "rear_panel", RC[0], r2(REAR_Y + 1.0), RC[1], face="rear", note="the plate is 1 mm thick: y is its inner side"
)
for i, (x, y) in enumerate(((32.6, 45), (269.4, 45), (32.6, 379), (269.4, 379))):
    P.place(
        "foot",
        f"foot_{i + 1}",
        fro(x, "middle of the foot"),
        est(
            y,
            "depth of the feet is on no picture: taken as far from the edge as on the front view plus the bend of the sheet",
            25,
        ),
        0.0,
    )
MAINS = (
    (9.1, 9.5),
    (105.0, 9.5),
    (211.0, 9.5),
    (292.9, 9.5),
    (9.1, 73.3),
    (292.9, 83.8),
    (126.0, 117.5),
    (217.0, 117.5),
    (9.1, 171.4),
    (292.9, 171.4),
    (8.1, 268.4),
    (95.5, 279.9),
    (216.5, 279.9),
    (292.9, 292.3),
    (9.1, 408.5),
    (82.1, 408.5),
    (229.1, 408.5),
    (292.9, 408.5),
)
FADS = ((95.5, 292.6), (216.5, 292.6), (95.5, 408.5), (216.5, 408.5))
for n, pts in (("top_panel", MAINS), ("fader_panel", FADS)):
    for i, (x, y) in enumerate(pts):
        P.place(
            "top_screw",
            f"screw_{n[:3]}_{i + 1}",
            dt(x, "middle of the head"),
            dt(y, "middle of the head"),
            Hf - 1.7,
            face="top",
            parent=n,
            rot=(0, 45, 20)[i % 3],
        )
        hole(circ(x, y, 7.3), n == "fader_panel")
for i, (x, z) in enumerate((x, z) for z in (69.4, 17.5) for x in (19.0, 75.0, 227.0, 283.0)):
    P.place(
        "wall_screw",
        f"screw_front_{i + 1}",
        fro(x, "middle of the hole"),
        her(417.8, "seat; the head is seen at y 419.8", 0.6),
        fro(z, "middle of the hole"),
        face="front",
        parent="front_panel",
        note="head about 4 mm under the upper part of the front (upper row), 1.6 mm under the lower part (lower row)",
    )
for s, wall, f in (("right", 301.5 - 2.45, "right"), ("left", 0.5 + 2.45, "left")):
    for i, (y, z) in enumerate(SIDE[s]):
        P.place(
            "wall_screw",
            f"screw_{s}_{i + 1}",
            wall,
            her(y, "middle of the hole", 0.5),
            her(z, "middle of the hole", 0.5),
            face=f,
            parent="case",
            note=(
                None
                if s == "right"
                else "left wall: taken as the mirror image of the right wall; two pairs were proved on the photo of the real unit"
            ),
        )

P.plane(
    "usb_lid_face",
    (267.3, 22.9, Hf - 1.4),
    -19.8,
    (17.5, 10.7),
    "HERO",
    "sloping face of the lid of the MULTI I/O socket: 1.4 mm under the panel at y 22.9, 2.2 mm above it at y 33",
    0.4,
)
at = lambda x, y, how="middle of the opening": (dt(x, how), dt(y, how))


def tp_(part, id, x, y, sec, name, **k):
    P.put(part, id, at(x, y), sec, name, **k)


S_, CEN = dict(big=10.0, trim=8.8, small=7.0, res=9.5), "shaft hole hidden by the knob"


def kn(part, id, x, y, sec, name, bore=8.0, **k):
    tp_(part, id, x, y, sec, name, **k)
    hole(circ(x, y, bore))


def rk(part, id, x, y, sec, name, dia=13.45, cut=True, **k):
    tp_(part, id, x, y, sec, name, **k)
    if cut:
        hole(circ(x, y, dia))


kn("knob_trim", "mic.level", 48, 47, "mic", "MIC LEVEL", label="LEVEL", group_label="MIC")
kn("knob_mic", "mic.eq_hi", 48, 76, "mic", "MIC EQ HI", label="HI")
kn("knob_mic", "mic.eq_low", 48, 104.5, "mic", "MIC EQ LOW", label="LOW")
rk("key_mic_on", "mic.on", 32, 133, "mic", "MIC ON", cap_text="ON", sublabel="– PUSH TO TALK")
rk("key_talkover", "mic.talkover", 64, 133, "mic", "TALKOVER", 9.5, label="TALKOVER", sublabel="WAKE UP")
for i, x in (("XPF", 27.8), ("LPF", 48.0), ("HPF", 68.2)):
    rk(
        "key_round",
        f"filter.{i.lower()}",
        x,
        161.5,
        "filter",
        f"Filter type {i}",
        cap_text=i,
        **(dict(group_label="FILTER") if i == "XPF" else {}),
    )
kn("knob_filter", "filter.resonance", 48, 194, "filter", "RESONANCE of the filter", label="RESONANCE")
for i, x, y in (
    ("SHORT DELAY", 27.8, 222.7),
    ("REVERB", 48.0, 222.7),
    ("SHIMMER", 68.2, 222.7),
    ("TAPE ECHO", 27.8, 245.1),
    ("PING PONG", 48.0, 245.1),
    ("ECHO VERB", 68.2, 245.1),
):
    rk(
        "key_round",
        "send." + i.lower().replace(" ", "_"),
        x,
        y,
        "send",
        f"Send effect {i}",
        cut=y < 230,
        cap_text=i,
        **(dict(group_label="SEND") if i == "SHORT DELAY" else {}),
    )
rk("key_round", "send.tap", 26.8, 278.6, "send", "TAP key", cut=False, cap_text="TAP", sublabel="– AUTO")
P.put(
    "display",
    "send.display",
    (top(60.2, "middle of the lit field"), top(279.3, "middle of the lit field")),
    "send",
    "BPM display",
    z_base=Hf - 2.06,
    group_label="BPM SYNC",
)
for i, n, y in (("time", "TIME", 319.3), ("size", "SIZE/FB", 350.3), ("parameter", "PARAMETER", 381.3)):
    kn("knob_big", f"send.{i}", 27.8, y, "send", f"Send effect {n}", label=n)
MSLOT = dict(x=69.0, y0=316.0, y1=384.8, w=3.2)
P.put(
    "mix_cap",
    "send.master_mix_level",
    (dt(69.0, "middle of the cap"), dt(350.2, "cap at the sixth scale line, as on the maker pictures")),
    "send",
    "MASTER MIX LEVEL fader",
    label="MASTER MIX LEVEL",
    orientation="vertical",
    travel_mm=top(59.0, "first to last scale line", 0.2),
    slot=MSLOT,
    scale_lines="eleven lines from y 320.7 to 379.7, the fourth one thick",
)
hole(rr(69.0, 350.4, 3.2, 68.8, 0.5))
P.place("fader_stem", "stem_mix", 69.0, 350.2, Hf, parent="send.master_mix_level")
P.place("slot_lining_mix", "lining_mix", 69.0, 350.4, HB - 0.8)
hole(rr(SPX, SPY, SPW + 0.3, SPD + 0.3, 0.5))
P.place("send_field", "send_field", SPX, SPY, Hf - 2.1)
for n, c in ((1, 111.5), (2, 156.0), (3, 200.5)):
    s = f"channel_{n}"
    k = lambda part, id, x, y, name, **q: kn(part, f"ch{n}.{id}", x, y, s, f"{name}, channel {n}", **q)
    hole(rr(c + 0.1, 27.55, 17.0, 7.7, 0.9))
    P.put(
        "input_switch",
        f"ch{n}.input",
        at(c, 27.5, "middle of the opening; nub in its middle position"),
        s,
        f"Input switch, channel {n}",
        steps=["computer", "LINE", "PHONO"],
        label="LINE / PHONO",
    )
    P.place(
        "switch_plate", f"switch_plate_{n}", c, 27.55, her(r2(Hf - 1.9), "its face is seen about 1.5 mm under the panel", 0.5)
    )
    k("knob_trim", "trim", c - 11.2, 47, "TRIM", label="TRIM")
    k("knob_comp", "comp", c + 11, 47, "COMP", bore=6.8, label="COMP", rot_deg=210)
    for i, w, y in (("hi", "HI", 76), ("hi_mid", "HI MID", 104.5), ("low_mid", "LOW MID", 133), ("low", "LOW", 161.5)):
        k("knob_eq", f"eq_{i}", c, y, f"EQ {w}", label=w)
    k("knob_filter", "filter", c, 194, "FILTER", label="FILTER", rot_deg=210)
    k("knob_big", "send", c, 227.4, "SEND", label="SEND", rot_deg=210)
    rk("key_cue", f"ch{n}.cue", c, 265.4, s, f"Headphones CUE, channel {n}", cap_text="CUE")
    P.put(
        "meter_channel",
        f"ch{n}.meter",
        at(c - 19.4, MY, "middle of the window"),
        s,
        f"Level meter, channel {n}",
        z_base=Hf - 2.0,
        leds=dict(count=15, pitch=6.1, y0=76.0, columns=[c - 19.4], dia=2.6, colors=CHC, shape="round"),
        window=dict(rect=[r2(c - 21.245), 70.655, r2(c - 17.555), 166.745], color="#070708"),
        scale_db=[12, 9, 6, 3, 0, -3, -6, -9, -12, -15, -18, -21, -24, -27, -30],
    )
    hole(rr(c - 19.4, MY, 3.69, 96.09, 1.84, 8))
    P.put(
        "fader_cap",
        f"ch{n}.fader",
        (dt(c, "middle of the cap"), dt(350.2, "cap at the middle, as on the maker pictures")),
        s,
        f"Channel fader {n}",
        orientation="vertical",
        travel_mm=top(59.0, "first to last scale line", 0.2),
        slot=dict(x=r2(c + 0.05), y0=317.4, y1=383.6, w=3.1),
        scale_lines="eleven lines from y 320.7 to 379.7 left of the slot, numbered 10 to 0",
    )
    hole(rr(c + 0.05, 350.5, 3.1, 66.2, 0.5), True)
    P.place("fader_stem", f"stem_{n}", c, 350.2, Hf, parent=f"ch{n}.fader")
    P.place("slot_lining", f"lining_{n}", c + 0.05, 350.5, HB - 0.8)
kn("knob_level", "master.level", 242, 43, "master", "MASTER LEVEL", label="MASTER LEVEL")
P.put(
    "clip_window",
    "master.clip",
    (dt(242.1, "middle of the window"), dt(62.3, "middle of the window")),
    "master",
    "Master CLIP lamp",
    z_base=Hf - 2.5,
    cap_text="CLIP",
)
hole(rr(242.1, 62.3, 12.1, 4.4, 0.3))
for i, x in (("l", 233.6), ("r", 250.5)):
    P.put(
        "meter_master",
        f"master.meter_{i}",
        at(x, MY, "middle of the window"),
        "master",
        f"Master level meter {i.upper()}",
        z_base=Hf - 2.0,
        leds=dict(count=15, pitch=6.1, y0=76.0, columns=[x], dia=2.6, colors=MAC, shape="round"),
        window=dict(rect=[r2(x - 1.845), 70.655, r2(x + 1.845), 166.745], color="#070708"),
        scale_db=[9, 6, 3, 0, -3, -6, -9, -12, -15, -18, -21, -24, -27, -30, -33],
    )
    hole(rr(x, MY, 3.69, 96.09, 1.84, 8))
kn("knob_filter", "master.filter", 242, 194, "master", "Master FILTER", label="FILTER", rot_deg=210)
rk("key_cue", "master.cue", 242, 227.4, "master", "Headphones CUE, master", cap_text="CUE", sublabel="– UTILITY")
hole(rr(242.0, 269.4, 16.1, 10.1, 1.25))
P.place("ch_fader_bezel", "ch_fader_bezel", dt(242.0, "outer edge"), dt(269.4, "outer edge"), Hf - 2.0)
P.put(
    "ch_fader_nub",
    "master.ch_fader_curve",
    (top(245.1, "nub in its right position"), top(269.5, "middle of the nub")),
    "master",
    "CH FADER curve switch",
    z_base=Hf - 1.45,
    label="CH FADER",
    steps=["late rise", "middle", "SOFT"],
    drawn_at="third step",
)
UX = 276.05
hole(rr(UX, 32.6, 22.0, 27.0, 1.8))
P.place("usb_frame", "usb_frame", dt(UX, "middle of the frame"), top(32.5, "middle of the frame"), Hf - 3.5)
P.put(
    "usb_lid",
    "multi_io.usb_c",
    (top(UX, "middle of the lid"), top(29.3, "middle of the lid")),
    "multi_io",
    "MULTI I/O socket USB type C under its lid",
    label="MULTI I/O",
    sublabel="5V⎓3A",
)
P.put(
    "source_window",
    "multi_io.source_window",
    (dt(276.0, "middle of the window"), dt(65.3, "middle of the window")),
    "multi_io",
    "SOURCE lamp window",
    z_base=Hf - 2.5,
    label="SOURCE",
)
hole(rr(276.0, 65.3, 16.2, 14.2, 0.5))
rk("key_small", "multi_io.source", 276, 83.8, "multi_io", "SOURCE select key", 9.5)
kn(
    "knob_select",
    "multi_io.ch_select",
    276,
    113.8,
    "multi_io",
    "CH SELECT switch",
    label="CH SELECT",
    positions=5,
    steps=["MIC", "1", "2", "3", "MASTER"],
    rot_deg=285,
    drawn_at="first step",
)
rk("key_onoff", "multi_io.on_off", 276, 145.8, "multi_io", "MULTI I/O ON/OFF", label="ON/OFF")
kn("knob_small", "booth.eq_hi", 276, 199.9, "booth", "BOOTH EQ HI", bore=6.8, label="HI", group_label="BOOTH")
kn("knob_small", "booth.eq_low", 276, 229.4, "booth", "BOOTH EQ LOW", bore=6.8, label="LOW")
kn("knob_level", "booth.level", 276, 265.4, "booth", "BOOTH LEVEL", label="LEVEL")
kn("knob_small", "phones.link_cue", 242, 312.5, "phones", "LINK CUE level", bore=6.8, label="LINK CUE", group_label="HEADPHONES")
rk("key_mono", "phones.mono_split", 276, 312.4, "phones", "MONO SPLIT", 9.5, label="MONO SPLIT")
kn("knob_big", "phones.mix", 242, 343.3, "phones", "Headphones MIX", label="MIX")
kn("knob_big", "phones.level", 276, 343.3, "phones", "Headphones LEVEL", label="LEVEL")
hole(rr(259.13, 373.4, 62.2, 17.9, 0.5))
P.place("soniclink_field", "soniclink_field", top(259.13, "middle of the field"), top(373.4, "middle of the field"), Hf - 2.1)
P.put("key_pairing", "phones.pairing", at(277.0, 373.4), "phones", "SonicLink PAIRING key", label="– PAIRING")
P.put("jack_35", "phones.jack_3_5", at(250.0, 402.0, "middle of the ring"), "phones", "Headphones socket 3.5 mm")
P.put("jack_635", "phones.jack_6_35", at(268.0, 402.0, "middle of the ring"), "phones", "Headphones socket 6.35 mm")
hole(circ(250, 402, 8.4))
hole(circ(268, 402, 9.8))
P.put(
    "touch_window",
    "front.touch_area",
    (df(182.5, "middle of the window"), df(48.68, "middle of the window")),
    "front",
    "Headphone touch area",
    face="front",
    face_y=Df - 0.55,
)


def rear(part, id, x, z, name, f=rea, **k):
    P.put(
        part,
        f"rear.{id}",
        (f(x, "straight on the rear picture"), f(z, "straight on the rear picture")),
        "rear",
        name,
        face="rear",
        face_y=RY,
        **k,
    )


for ch, x0 in ((3, 169.5), (2, 129.5), (1, 89.45)):
    for kind, dx in (("PHONO", 13.95), ("LINE", 0)):
        for c, z, s in (("white", 66.5, "L"), ("red", 52.5, "R")):
            rear(
                f"rca_{c}",
                f"ch{ch}_{kind.lower()}_{s.lower()}",
                x0 + dx,
                z,
                f"CH {ch} {kind} in {s}",
                label=s,
                group_label=f"CH {ch}",
            )
for c, z, s in (("white", 33.6, "L"), ("red", 19.6, "R")):
    rear(f"rca_{c}", f"rec_out_{s.lower()}", 187.3, z, f"REC OUT {s}", label=s, group_label="REC OUT")
for i, x, z, n, g in (
    ("return_r", 227.8, 52.5, "MULTI I/O RETURN R", "RETURN"),
    ("return_l", 208.8, 52.5, "MULTI I/O RETURN L (MONO)", "RETURN"),
    ("send_r", 227.8, 19.6, "MULTI I/O SEND R", "SEND"),
    ("send_l", 208.8, 19.6, "MULTI I/O SEND L (MONO)", "SEND"),
    ("booth_r", 103.4, 19.6, "BOOTH out R", "BOOTH"),
    ("booth_l", 84.4, 19.6, "BOOTH out L (MONO)", "BOOTH"),
):
    rear("jack_rear", i, x, z, n, group_label=g)
rear("xlr_out", "master_r", 156.7, 25.8, "MASTER out R", group_label="MASTER")
rear("xlr_out", "master_l", 130.7, 25.8, "MASTER out L", group_label="MASTER")
rear("combo_in", "mic_in", 54.6, 61.0, "MIC in", group_label="MIC")
rear("rj45", "link", 55.05, 19.8, "LINK socket", label="LINK")
rear("usb_c_rear", "usb_c", 28.8, 14.75, "USB type C to a computer")
rear("iec_inlet", "ac_in", 271.5, 19.5, "AC IN", label="AC IN")
rear("power_switch", "power", 271.55, 47.5, "Power switch")
P.place("power_guard", "power_guard", rea(271.6, "outer edge"), RY, rea(47.35, "outer edge"), face="rear", parent="rear_panel")
rear("ground_post", "gnd_1", 242.4, 74.5, "SIGNAL GND post beside MULTI I/O", label="SIGNAL GND")
rear("ground_post", "gnd_2", 27.0, 74.5, "SIGNAL GND post beside MIC", label="SIGNAL GND")
P.place("cord_clip", "cord_clip", rea(141.4, "middle"), RY, rea(8.1, "middle"), face="rear", parent="rear_panel")
P.place("lock_slot", "lock_slot", rea(10.5, "middle"), RY, rea(40.6, "middle"), face="rear", parent="rear_panel")
for i, (x, z) in enumerate(
    (
        (292.2, 68.9),
        (266.0, 74.3),
        (200.5, 73.4),
        (156.5, 73.4),
        (116.5, 73.4),
        (76.5, 73.4),
        (241.0, 8.9),
        (170.5, 8.9),
        (71.3, 8.9),
        (9.8, 68.9),
        (9.8, 19.5),
    )
):
    P.place(
        "rear_screw",
        f"screw_rear_{i + 1}",
        rea(x, "middle of the head"),
        RY,
        rea(z, "middle of the head"),
        face="rear",
        parent="rear_panel",
    )
for i, (x, z, y) in enumerate(
    (
        (176.5, 59.5, 0),
        (136.5, 59.5, 0),
        (96.5, 59.5, 0),
        (180.3, 26.6, 0),
        (166.7, 35.4, 0.9),
        (147.0, 15.7, 0.9),
        (140.6, 35.4, 0.9),
        (120.9, 15.7, 0.9),
        (64.5, 72.4, 1.0),
        (44.6, 49.4, 1.0),
        (291.5, 19.4, RY + 1.4),
        (251.5, 19.4, RY + 1.4),
        (55.0, 33.6, 0),
        (28.8, 21.4, 0),
    )
):
    P.place(
        "rear_screw_small",
        f"screw_socket_{i + 1}",
        rea(x, "middle of the head"),
        r2(RY - y),
        rea(z, "middle of the head"),
        face="rear",
        parent="rear_panel",
    )
for x, z, d in ((156.7, 25.8, 16.2), (130.7, 25.8, 16.2), (54.6, 61.0, 19.8)):
    rhole(circ(x, z, d))
VENTS = [(x, r2(59.5 - 2.3 * i)) for i in range(11) for x in ((249.7, 245.0, 240.4) if i % 2 == 0 else (247.4, 242.7))]
for x, z in VENTS:
    rhole(circ(x, z, 2.0, 16))
rhole(rr(55.0, 20.4, 18.4, 14.6, 0.3))
rhole(rr(141.4, 8.1, 8.6, 6.4, 1.0))
rhole(rr(10.5, 40.6, 3.0, 7.0, 0.8))
rhole(II_ := moved([[-a, -b] for a, b in II], 271.5, 19.5))

# ==== 9. printing =========================================================================================================
LV, GL, KL, KSL = 0.02, -0.48, 1.43, 1.43  # level above the top face: plate, gloss fields, round keys, small keys


def box_(L, i, dx=0.0):
    q = [L[k] for k in ((i,) if isinstance(i, int) else i)]
    return [r2(min(a[0] for a in q) + dx), r2(min(a[1] for a in q)), r2(max(a[2] for a in q) + dx), r2(max(a[3] for a in q))]


def area(rect, src="TOP"):
    x0, y0, x1, y1 = rect
    return Shape(
        dict(x0=x0, y0=y0, x1=x1, y1=y1, x=(x0 + x1) / 2, y=(y0 + y1) / 2, w=r2(x1 - x0), h=r2(y1 - y0)),
        src,
        "photo",
        0.1,
        "letters",
    )


def tx(i, text, color=WHITE, dx=0.0, **k):
    P.text(text, area(box_(WT, i, dx)), color=color, **{"level": LV, **k})


def ta(rect, text, color=WHITE, **k):
    P.text(text, area(list(rect)), color=color, **{"level": LV, **k})


def line(points, w, color=WHITE, face="top", src="TOP", **k):
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    P.print(
        "printed_line",
        [r2(min(xs) - w / 2), r2(min(ys) - w / 2), r2(max(xs) + w / 2), r2(max(ys) + w / 2)],
        src,
        face,
        points=[[r2(a), r2(b)] for a, b in points],
        line_mm=w,
        color=color,
        **({"level": LV} if face == "top" and "level" not in k else {}),
        **k,
    )


def ring(x, y, r, angles, dot, d0, d1, dw, centre=None, color=WHITE):
    """dots on a circle, a dash at each end of the travel, and a dash or a dot at the middle; degrees clockwise from the rear"""
    p = lambda a, q: (x + q * SIN(a), y - q * COS(a))
    P.print(
        "printed_dots",
        [r2(x - r), r2(y - r), r2(x + r), r2(y + r)],
        "TOP",
        centre=[r2(x), r2(y)],
        r_mm=r,
        angles_deg=angles,
        points=[[r2(v) for v in p(a, r)] for a in angles],
        dot_mm=dot,
        color=color,
        level=LV,
    )
    for a in (-150, 150):
        line([p(a, d0), p(a, d1)], dw, color, note=f"end mark at {a} degrees")
    if centre:
        line([p(0, centre[0]), p(0, centre[1])], centre[2], color, note="middle mark")


A9, A8 = list(range(-120, 121, 30)), [a for a in range(-120, 121, 30) if a]


def scale(kind, x, y, mid):
    r, d1 = dict(big=(10.0, 10.6), trim=(8.8, 9.4), small=(7.0, 7.6), res=(9.5, 10.15))[kind]
    ring(
        x,
        y,
        r,
        A8 if mid else A9,
        0.9,
        dict(big=8.0, trim=7.0, small=5.6, res=7.3)[kind],
        d1,
        0.5,
        (dict(big=8.0, trim=7.0, small=5.6)[kind], d1, 0.5) if mid else None,
    )


for x, y, m in [(48, 47, 0), (48, 76, 1), (48, 104.5, 1)] + [(x, 47, 0) for x in (100.3, 144.8, 189.3)]:
    scale("trim", x, y, m)
for x, y, m in [(c, y, 1) for c in (111.5, 156, 200.5) for y in (76, 104.5, 133, 161.5)] + [
    (242, 43, 0),
    (276, 265.4, 0),
    (27.8, 350.3, 0),
    (27.8, 381.3, 1),
    (242, 343.3, 1),
    (276, 343.3, 0),
]:
    scale("big", x, y, m)
for x, y, m in ((276, 199.9, 1), (276, 229.4, 1), (242, 312.5, 0)):
    scale("small", x, y, m)
scale("res", 48, 194, 0)


def icon(kind, rect, outlines, face="top", src="TOP", color=WHITE, **k):
    P.print(
        "printed_icon",
        [r2(v) for v in rect],
        src,
        face,
        icon=kind,
        outlines=[[[r2(a), r2(b)] for a, b in o] for o in outlines],
        color=color,
        **({"level": LV, **k} if face == "top" else k),
    )


def arc(x, y, ri, w0, w1, rt):
    A = [-150 + 299 * k / 60 for k in range(61)]
    at_ = lambda a, q: [r2(x + q * SIN(a)), r2(y - q * COS(a))]
    W_ = lambda a: w0 + (w1 - w0) * (a + 150) / 299
    icon(
        "growing arc",
        [r2(x - ri - w1), r2(y - ri - w1), r2(x + ri + w1), r2(y + (ri + w1) * 0.87)],
        [[at_(a, ri + W_(a)) for a in A] + [at_(a, ri) for a in reversed(A)]],
        centre=[x, y],
        r_inner_mm=ri,
        width_start_mm=w0,
        width_end_mm=w1,
        from_deg=-150,
        to_deg=149,
        note="arc that grows steadily from thin to thick; its inner edge keeps its radius",
    )
    line([(x + q * SIN(-150), y - q * COS(-150)) for q in (ri - 0.3, rt)], 0.5, note="start mark at -150 degrees")


for c in (111.5, 156, 200.5):
    arc(c, 227.4, 8.7, 0.3, 1.6, 10.6)
    arc(c, 194, 8.65, 0.25, 1.55, 10.4)
    arc(c + 11, 47, 6.5, 0.25, 1.24, 8.0)
arc(242, 194, 8.65, 0.25, 1.55, 10.4)
P.print(
    "printed_dots",
    [18.8, 310.3, 36.8, 328.3],
    "TOP",
    centre=[27.8, 319.3],
    r_mm=9.0,
    angles_deg=[-150, -90, -30, 30, 90, 150],
    points=[[r2(27.8 + 9 * SIN(a)), r2(319.3 - 9 * COS(a))] for a in (-150, -90, -30, 30, 90, 150)],
    dot_mm=0.95,
    color=WHITE,
    level=LV,
)
P.print(
    "printed_arc",
    [18.65, 310.15, 36.95, 328.45],
    "TOP",
    centre=[27.8, 319.3],
    r_inner=8.7,
    r_outer=9.15,
    arcs=[dict(a0=a, a1=b, w0=0.45, w1=0.45) for a, b in ((-142, -98), (-82, -38), (-22, 22), (38, 82), (98, 142))],
    color=WHITE,
    level=LV,
    note="five arcs between the six dots of TIME",
)
# section lines
HV, TH, SL = 0.85, 0.36, 0.37
for a, b in ((12.5, 145.6), (180.2, 208.0), (213.7, 242.3)):
    line([(87.0, a), (87.0, b)], HV, note="thick section line")
line([(87.0, 147.5), (87.0, 177.3)], HV, note="thick section line")
line([(87.0, 245.0), (87.0, 407.2)], HV, note="thick section line")
for a, b in ((12.4, 174.6), (180.2, 208.0), (213.7, 242.3), (247.1, 283.6), (286.4, 407.2)):
    line([(224.1, a), (224.1, b)], HV, note="thick section line")
for x in (133.04, 177.1):
    for a, b in ((17.2, 174.6), (180.2, 208.0), (213.7, 242.3), (247.1, 285.7), (287.2, 402.9)):
        line([(x, a), (x, b)], TH, note="thin section line")
line([(260.1, 19.0), (260.1, 284.3)], TH, note="thin section line")
for y, x0, x1 in (
    (28.2, 9, 84.7),
    (147.7, 9, 87),
    (177.3, 87, 258),
    (177.3, 262.2, 297.1),
    (210.9, 9, 258),
    (245.0, 87, 258),
    (286.45, 224.1, 297.1),
):
    line([(x0, y), (x1, y)], SL, note="thin section line")
# words of the plate
for i, t in (
    (14, "DJM-"),
    (15, "V5"),
    (44, "MIC"),
    (46, "LEVEL"),
    (16, "MASTER"),
    (28, "LEVEL"),
    (17, "MULTI"),
    (18, "I/O"),
    (53, "TRIM"),
    (48, "TRIM"),
    (50, "TRIM"),
    (47, "COMP"),
    (49, "COMP"),
    (51, "COMP"),
    (124, "−∞"),
    (126, "−∞"),
    (128, "−∞"),
    (129, "−∞"),
    (125, "0"),
    (127, "+9"),
    (130, "+9"),
    (121, "−∞"),
    (123, "SOURCE"),
    (161, "HI"),
    (238, "LOW"),
    (195, "−12"),
    (196, "+12"),
    (276, "−12"),
    (277, "+12"),
    (165, "HI"),
    (169, "HI"),
    (173, "HI"),
    (300, "TALKOVER"),
    (377, "FILTER"),
    (438, "RESONANCE"),
    (471, "MIN"),
    (472, "MAX"),
    (439, "FILTER"),
    (440, "FILTER"),
    (441, "FILTER"),
    (442, "FILTER"),
    (443, "BOOTH"),
    (224, "CH"),
    (225, "SELECT"),
    (275, "MIC"),
    (259, "1"),
    (242, "2"),
    (243, "3"),
    (262, "MASTER"),
    (345, "ON/OFF"),
    (468, "HI"),
    (475, "−12"),
    (476, "+6"),
    (491, "LOW"),
    (499, "−12"),
    (500, "+6"),
    (477, "SEND"),
    (478, "SEND"),
    (479, "SEND"),
    (480, "SEND"),
    (510, "CH"),
    (511, "FADER"),
    (513, "SOFT"),
    (512, "LEVEL"),
    (540, "−∞"),
    (541, "0"),
    (549, "HEADPHONES"),
    (550, "1"),
    (551, "2"),
    (552, "3"),
    ((553, 554), "MASTER MIX"),
    (560, "LEVEL"),
    ((555, 556), "LINK CUE"),
    ((557, 558), "MONO SPLIT"),
    (559, "TIME"),
    (564, "1/4"),
    (565, "1/2"),
    (574, "1/8"),
    (575, "3/4"),
    (586, "1/16"),
    (587, "1/1"),
    (595, "SIZE/FB"),
    (649, "MIN"),
    (650, "MAX"),
    (655, "PARAMETER"),
    (678, "MIN"),
    (679, "MAX"),
    (588, "MIX"),
    (589, "LEVEL"),
    (638, "CUE"),
    (639, "MASTER"),
    (640, "−∞"),
    (641, "0"),
    (581, "−∞"),
    (582, "0"),
    (429, "L"),
    (430, "dB"),
    (431, "R"),
    (419, "dB"),
    (422, "dB"),
    (425, "dB"),
):
    tx(i, t)
tx(127, "+9", dx=44.5)
ta((247.3, 52.95, 251.3, 55.2), "+5")
ta((251.4, 53.5, 254.35, 55.2), "dB", note="smaller than the +5 before it")
for i, t in ((102, "5V⎓3A"), ((359, 360, 361), "PUSH TO TALK")):
    tx(i, t, GREY)
for a, b in ((197, 198), (199, 200), (201, 202), (432, 433), (434, 435), (436, 437)):
    tx(a, "−∞")
    tx(b, "+6")
for a, b in ((290, 291), (292, 293), (294, 295), (364, 365), (367, 368), (370, 371)):
    tx(a, "−26")
    tx(b, "+6")
for a, b, w in ((239, 249, "HI"), (240, 253, "HI"), (241, 257, "HI"), (323, 333, "LOW"), (325, 336, "LOW"), (327, 339, "LOW")):
    tx(a, w)
    tx(b, "MID")
for i in (403, 407, 411):
    tx(i, "LOW")
MN_ = ["12", "9", "6", "3", "0", "−3", "−6", "−9", "−12", "−15", "−18", "−21", "−24", "−27", "−30"]
for L in (
    (162, 186, 203, 207, 228, 246, 278, 296, 305, 322, 341, 363, 373, 387, 400),
    (166, 189, 204, 208, 231, 250, 281, 297, 308, 324, 342, 366, 374, 390, 404),
    (170, 192, 205, 209, 234, 254, 284, 298, 311, 326, 343, 369, 375, 393, 408),
):
    for i, t in zip(L, MN_):
        tx(i, t)
for i, t in zip(
    (174, 183, 206, 210, 237, 258, 287, 299, 314, 328, 344, 372, 376, 396, 412),
    ["9", "6", "3", "0", "3", "6", "9", "−12", "−15", "−18", "−21", "−24", "−27", "−30", "−33"],
):
    tx(i, t)
for i in (237, 258, 287):
    q = box_(WT, i)
    line(
        [(q[0] - 1.75, (q[1] + q[3]) / 2 + 0.1), (q[0] - 0.75, (q[1] + q[3]) / 2 + 0.1)], 0.35, note="minus sign of -3, -6 and -9"
    )
for L in (
    (578, 583, 590, 601, 612, 628, 644, 651, 656, 663, 671),
    (579, 584, 591, 602, 613, 630, 645, 652, 657, 664, 672),
    (580, 585, 592, 603, 614, 632, 646, 653, 658, 665, 673),
):
    for i, t in zip(L, range(10, -1, -1)):
        tx(i, str(t))
FY = [r2(320.7 + 5.9 * i) for i in range(11)]
for x0 in (100.14, 144.64, 189.14):
    for i, y in enumerate(FY):
        line([(x0, y), (x0 + 6.42, y)], 0.36, note=f"channel fader scale, line {i + 1} of 11")
    P.print(
        "printed_dots",
        [r2(x0 + 5.9), 323.4, r2(x0 + 6.4), 376.9],
        "TOP",
        points=[[r2(x0 + 6.15), r2(y + 2.95)] for y in FY[:-1]],
        dot_mm=0.4,
        color=WHITE,
        level=LV,
        note="small dot half way between two lines",
    )
for i, y in enumerate(FY):
    line([(57.8 if i == 3 else 58.56, y), (65.1, y)], 0.82 if i == 3 else 0.43, note=f"MASTER MIX scale, line {i + 1} of 11")
for a in (-77, -45, -14, 14, 45):
    line(
        (
            [(276 + q * SIN(a), 113.8 - q * COS(a)) for q in (6.75, 7.75)]
            if abs(a) != 14
            else [(276 + q * SIN(a), 113.8 - q * COS(a)) for q in (6.5, 7.7)]
        ),
        0.55,
        note=f"position mark of CH SELECT at {a} degrees",
    )
line([(276.0, 73.5), (276.0, 78.3)], 0.36, note="from the SOURCE window to its key")
P.print(
    "printed_dots",
    [238.55, 262.6, 245.5, 263.55],
    "TOP",
    points=[[239.02, 263.08], [242.05, 263.08], [245.08, 263.08]],
    dot_mm=0.95,
    color=WHITE,
    level=LV,
)


def bars(kind, rect, strips, **k):
    icon(kind, rect, strips, **k)


def laptop(x0, y0, x1, y1, **k):
    """screen frame of four bars and the wide foot; y0 is the upper edge as you read it"""
    w, h = x1 - x0, y1 - y0
    X, Y = lambda u: x0 + u * w, lambda v: y0 + v * h
    b = lambda u0, v0, u1, v1: [[X(u0), Y(v0)], [X(u1), Y(v0)], [X(u1), Y(v1)], [X(u0), Y(v1)]]
    icon(
        "laptop",
        [min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)],
        [
            b(0.12, 0, 0.88, 0.09),
            b(0.12, 0.7, 0.88, 0.79),
            b(0.12, 0, 0.2, 0.79),
            b(0.8, 0, 0.88, 0.79),
            [[X(0.08), Y(0.84)], [X(0.92), Y(0.84)], [X(1), Y(1)], [X(0), Y(1)]],
        ],
        **k,
    )


for c, a, b, d in ((111.5, 19, 20, 21), (156, 22, 23, 24), (200.5, 25, 26, 27)):
    laptop(*box_(WT, a))
    tx(b, "LINE")
    tx(d, "PHONO")
    line([(c - 6.55, 21.35), (c - 6.55, 22.25), (c - 4.25, 22.25)], 0.35, note="bracket to the computer position")
    line([(c + 6.55, 21.35), (c + 6.55, 22.25), (c + 4.25, 22.25)], 0.35, note="bracket to the PHONO position")
    P.print(
        "printed_dots",
        [c - 3.5, 21.7, c + 3.5, 22.8],
        "TOP",
        points=[[c - 3, 22.25], [c, 22.25], [c + 3, 22.25]],
        dot_mm=1.05,
        color=WHITE,
        level=LV,
    )
P.print("printed_box", box_(WT, 352), "TOP", color="#b5b7b7", corner_r=0.15, level=LV)
ta((57.75, 141.65, 70.45, 143.55), "WAKE UP", INK, level=LV + 0.01)
for x0, x1, y in ((19.35, 21.15, 142.75), (234.6, 236.4, 237.1)):
    line([(x0, y), (x1, y)], 0.4, GREY, note="dash: press and hold")
tx(496, "UTILITY", GREY)
T0 = 257.62  # sections of the CH FADER curve signs, all with the point at the left


def curve(rect, up, kind, hollow=False):
    x0, y0, x1, y1 = rect
    up = [[x0 + u * (x1 - x0), y1 - v * (y1 - y0)] for u, v in up]
    o = [up + [[x1, y1], [x0, y1]]]
    icon(kind, rect, o, **(dict(line_mm=0.35) if hollow else {}))


curve((233.1, 258.35, 237.3, 261.1), [(0, 0.12), (0.4, 0.17), (0.65, 0.33), (0.85, 0.65), (1, 1)], "late curve")
curve((239.8, 258.35, 244.1, 261.1), [(0, 0.1), (1, 1)], "straight curve")
curve((246.55, 258.6, 250.4, 260.95), [(0, 0.06), (1, 1)], "soft curve, open", True)
icon(
    "power",
    [269.8, 2.0, 273.5, 6.0],
    [[[271.45, 2.0], [271.85, 2.0], [271.85, 4.1], [271.45, 4.1]]],
    note="sign that points to the power switch at the rear",
)
line([(271.65 + 1.65 * SIN(a), 4.25 - 1.65 * COS(a)) for a in range(35, 326, 29)], 0.42, note="open ring of the power sign")
# gloss fields
G2 = dict(level=GL)
tx((522, 523), "BPM SYNC", **G2)
tx(547, "AUTO", GREY, **G2)
line([(20.6, 288.5), (22.4, 288.5)], 0.4, GREY, note="dash: press and hold", **G2)
line([(27.8, 252.8), (27.8, 257.7), (68.25, 257.7)], 0.36, "#d0d0d0", note="joins the three keys to the display", **G2)
line([(48.0, 252.8), (48.0, 257.7)], 0.36, "#d0d0d0", note="joins the three keys to the display", **G2)
line([(68.25, 252.8), (68.25, 269.6)], 0.36, "#d0d0d0", note="joins the three keys to the display", **G2)
D2 = dict(level=-1.95)
ta((45.75, 274.5, 51.0, 276.6), "BPM", "#ffffff", **D2)
ta((45.9, 278.4, 55.6, 280.5), "-AUTO", "#ffffff", **D2)
ta((60.2, 274.7, 71.9, 280.5), "120.", "#ffffff", **D2)
ta((72.2, 277.6, 74.3, 280.5), "0", "#ffffff", **D2)
ta((45.9, 283.3, 50.4, 285.5), "TIME", "#ffffff", **D2)
ta((51.1, 283.3, 57.0, 285.5), "KNOB", "#ffffff", **D2)
ta((58.8, 283.4, 66.2, 285.4), "CLICK", "#ffffff", **D2)
P.print(
    "printed_frame",
    [57.8, 282.9, 67.2, 285.9],
    "TOP",
    line_mm=0.2,
    corner_r=0,
    color="#ffffff",
    note="frame round CLICK on the display",
    **D2,
)
tx(654, "PAIRING", **G2)
q = box_(WT, 654)
line([(q[0] - 2.25, (q[1] + q[3]) / 2), (q[0] - 0.55, (q[1] + q[3]) / 2)], 0.4, note="dash: press and hold", **G2)
P.print(
    "printed_frame",
    [270.75, 368.65, 283.25, 378.15],
    "TOP",
    line_mm=0.35,
    corner_r=1.3,
    color="#9d9d9d",
    note="pale edge of the opening of the PAIRING key",
    **G2,
)
P.brand([233.7, 368.4, 265.6, 378.1], "TOP", "SonicLink sign and word mark")
# windows and keys
tx(132, "CLIP", RED, level=-1.48)
ta((270.2, 60.6, 281.9, 63.5), '1/4"JACK', "#ffb755", level=-1.48)
tx(147, "USB", "#ffffff", level=-1.48)
for i, t in (
    (397, "XPF"),
    (398, "LPF"),
    (399, "HPF"),
    (483, "SHORT"),
    (484, "DELAY"),
    (485, "REVERB"),
    (486, "SHIMMER"),
    (503, "TAPE"),
    (506, "ECHO"),
    (504, "PING"),
    (508, "PONG"),
    (505, "ECHO"),
    (509, "VERB"),
    (542, "TAP"),
):
    tx(i, t, "#f4f4f4", level=KL)
tx(329, "ON", "#ffb755", level=KL)
for x, y in ((111.5, 265.4), (156, 265.4), (200.5, 265.4), (242, 227.4)):
    ta((r2(x - 2.95), r2(y - 1.1), r2(x + 2.95), r2(y + 1.2)), "CUE", "#ffb54a", level=KL)
P.print(
    "printed_frame",
    [271.85, 26.55, 280.25, 29.15],
    "TOP",
    line_mm=0.42,
    corner_r=1.3,
    color="#9b9c9d",
    on="usb_lid_face",
    note="outline of a USB type C plug on the sloping lid",
)

# ---- front
FWH = "#9d9d9d"
fl = lambda pts, w, **k: line(pts, w, FWH, "front", "FRONT", **k)
P.brand([140.3, 38.4, 161.6, 56.4], "FRONT", "maker logo, dark grey", face="front")
for sx in (1, -1):
    for sz in (1, -1):
        fl(
            [
                (182.55 + sx * 5.9, 48.45 + sz * 8.0),
                (182.55 + sx * 7.0, 48.45 + sz * 8.0),
                (182.55 + sx * 7.7, 48.45 + sz * 7.7),
                (182.55 + sx * 8.0, 48.45 + sz * 7.0),
                (182.55 + sx * 8.0, 48.45 + sz * 5.9),
            ],
            0.45,
            note="corner bracket of the touch area",
        )
fl([(182.55 + 4.15 * SIN(a), 49.65 + 4.0 * COS(a)) for a in range(-80, 81, 16)], 0.65, note="headphone sign: band")
for sx in (1, -1):
    fl([(182.55 + sx * 4.15, 50.2), (182.55 + sx * 4.3, 49.3), (182.55 + sx * 4.1, 48.2)], 0.3, note="headphone sign: arm")
    cup = lambda pts: [(182.55 + sx * a, b) for a, b in pts]
    fl(
        cup(
            [
                (2.75, 47.75),
                (4.3, 47.35),
                (4.65, 46.9),
                (3.95, 44.15),
                (3.5, 43.8),
                (2.1, 44.1),
                (1.8, 44.5),
                (2.35, 47.4),
                (2.75, 47.75),
            ]
        ),
        0.25,
        note="headphone sign: cushion",
    )
P.brand([180.8, 47.5, 184.2, 51.3], "FRONT", "small SonicLink sign inside the headphones", face="front")

# ---- rear
RW, DARK = "#d9d9d9", "#1c1c1d"


def tr(i, text, color=RW, **k):
    P.text(text, area(box_(WR, i), "REAR"), face="rear", color=color, **k)


rl = lambda pts, w, color=RW, **k: line(pts, w, color, "rear", "REAR", **k)


def band(x0, z0, x1, z1):
    P.print(
        "printed_box",
        [x0, z0, x1, z1],
        "REAR",
        "rear",
        color=RW,
        corner_r=1.3,
        note="light head of a frame; its lower corners are square",
    )
    P.print("printed_box", [x0, z0, x1, r2(z0 + 1.6)], "REAR", "rear", color=RW, corner_r=0, note="square lower part of the head")


for a in (
    (198.9, 77.6, 237.6, 83.3),
    (76.1, 77.6, 116.6, 83.3),
    (116.4, 77.6, 156.6, 83.3),
    (156.4, 77.6, 197.0, 83.3),
    (36.8, 77.6, 72.4, 83.3),
    (176.3, 39.6, 197.0, 44.6),
    (116.0, 39.6, 171.9, 44.6),
    (72.5, 39.6, 116.2, 44.6),
    (41.2, 39.6, 69.1, 44.6),
    (16.0, 39.6, 41.4, 44.6),
):
    band(*a)
LW = 0.65
e = LW / 2
rl(
    [(237.6 - e, 77.6), (237.6 - e, 7.5 + e), (198.9 + e, 7.5 + e), (198.9 + e, 69.6)],
    LW,
    note="frame of MULTI I/O; a screw interrupts it",
)
rl([(198.9 + e, 76.8), (198.9 + e, 77.6)], LW, note="frame of MULTI I/O")
rl([(200.8, 40.8), (234.5, 40.8)], LW, note="between RETURN and SEND")
rl(
    [(197.0 - e, 77.6), (197.0 - e, 45.2 + e), (76.2 + e, 45.2 + e), (76.2 + e, 69.6)],
    LW,
    note="frame of CH 1 to CH 3; a screw interrupts it",
)
rl([(76.2 + e, 76.8), (76.2 + e, 77.6)], LW, note="frame of CH 1 to CH 3")
for x in (156.5, 116.5):
    rl([(x, 45.5), (x, 69.6)], LW, note="between two channels")
    rl([(x, 77.0), (x, 77.6)], LW, note="between two channels")
rl([(72.4 - e, 77.6), (72.4 - e, 45.2 + e), (36.8 + e, 45.2 + e), (36.8 + e, 77.6)], LW, note="frame of MIC")
rl([(197.0 - e, 39.6), (197.0 - e, 7.5 + e), (176.3 + e, 7.5 + e), (176.3 + e, 39.6)], LW, note="frame of REC OUT")
rl([(171.9 - e, 39.6), (171.9 - e, 12.9)], LW, note="frame of MASTER and BOOTH; a screw interrupts it")
rl([(137.3, 7.5 + e), (75.0, 7.5 + e)], LW, note="frame of MASTER and BOOTH")
rl([(72.5 + e, 12.9), (72.5 + e, 39.6)], LW, note="frame of MASTER and BOOTH")
rl([(116.1, 39.6), (116.1, 7.8)], LW, note="between MASTER and BOOTH")
rl([(69.1 - e, 39.6), (69.1 - e, 12.9)], LW, note="frame of LINK")
rl([(67.4, 7.5 + e), (16.0 + e, 7.5 + e), (16.0 + e, 39.6)], LW, note="frame of LINK and computer")
rl([(41.3, 39.6), (41.3, 7.8)], LW, note="between LINK and computer")
for i, t in (
    (126, "MULTI I/O"),
    (125, "CH 3"),
    ((123, 127, 124), "CH 2"),
    ((122, 128), "CH 1"),
    (121, "MIC"),
    (54, "MASTER"),
    (53, "BOOTH"),
    (52, "LINK"),
):
    x0, z0, x1, z1 = box_(WR, i)
    P.text(
        t,
        area(
            (
                [x0, r2(z0 + 1.35 if z0 > 70 else z0 + 1.2), x1, r2(z1 - 1.25 if z0 > 70 else z1 - 1.2)]
                if z1 - z0 > 4
                else [x0, z0, x1, z1]
            ),
            "REAR",
        ),
        face="rear",
        color=DARK,
    )
P.text("REC OUT", area([178.6, 40.8, 194.3, 43.2], "REAR"), face="rear", color=DARK)
laptop(26.2, 43.9, 31.3, 40.8, face="rear", src="REAR", color=DARK)
for i, t in (
    (117, "PHONO"),
    (114, "PHONO"),
    (111, "PHONO"),
    (116, "LINE"),
    (113, "LINE"),
    (110, "LINE"),
    (101, "L"),
    (100, "L"),
    (99, "L"),
    (62, "R"),
    (61, "R"),
    (60, "R"),
    (102, "RETURN"),
    (86, "R"),
    ((85, 84), "L (MONO)"),
    (57, "UNBALANCED"),
    (50, "SEND"),
    (38, "R"),
    ((37, 36), "L (MONO)"),
    (4, "UNBALANCED"),
    (47, "L"),
    (9, "R"),
    (46, "R"),
    (45, "L"),
    (34, "R"),
    ((33, 32), "L (MONO)"),
    (3, "BALANCED"),
    (108, "BALANCED"),
    (96, "SIGNAL"),
    (94, "GND"),
    (73, "SIGNAL"),
    (71, "GND"),
    ((43, 42), "AC IN"),
):
    tr(i, t)
for x, z in ((268.7, 66.6), (159.2, 65.6), (79.3, 65.6)):
    icon(
        "arrow",
        [x - 1.5, z, x + 1.2, z + 3.3],
        [[[x + 1.15, z + 0.6], [x - 0.3, z + 0.05], [x - 1.0, z + 3.2]]],
        face="rear",
        src="REAR",
        color=RW,
        note="small triangle that points to a screw",
    )
rl([(288.45 + 1.95 * SIN(a), 47.2 + 1.95 * COS(a)) for a in range(35, 326, 29)], 0.5, note="open ring of the power sign")
rl([(288.45, 47.5), (288.45, 49.7)], 0.5, note="bar of the power sign")
rl([(248.6, 74.5), (252.75, 74.5), (252.75, 71.7)], 0.4, note="leads to the ground sign")
rl([(27.0, 68.2), (27.0, 63.9)], 0.4, note="leads to the ground sign")
for x, z in ((252.75, 71.7), (27.05, 63.9)):
    rl([(x - 1.5, z), (x + 1.7, z)], 0.35, note="sign: ground")
    for i in range(3):
        rl([(x - 1.35 + 1.4 * i, z), (x - 1.95 + 1.4 * i + (1.2 if False else 0) + 1.0, z - 1.1)], 0.35, note="sign: ground")
P.print("printed_box", [8.75, 48.05, 12.3, 51.3], "REAR", "rear", color=RW, corner_r=0.1, note="sign: padlock, body")
rl([(10.52 + 1.1 * SIN(a), 52.0 + 1.0 * COS(a)) for a in range(-90, 91, 18)], 0.5, note="sign: padlock, bow")
rl([(9.42, 51.2), (9.42, 52.0)], 0.5, note="sign: padlock, bow")
rl([(11.62, 51.2), (11.62, 52.0)], 0.5, note="sign: padlock, bow")
P.text("K", area([9.6, 48.6, 11.5, 50.8], "REAR"), face="rear", color="#101011")
P.print(
    "printed_frame",
    [23.3, 12.25, 34.3, 17.2],
    "REAR",
    "rear",
    line_mm=0.5,
    corner_r=2.4,
    color=RW,
    note="light line round the USB type C socket",
)
P.text("1GND", area([160.4, 7.75, 166.55, 9.5], "REAR"), face="rear", color=RW)
P.text("2HOT", area([146.3, 7.75, 152.6, 9.5], "REAR"), face="rear", color=RW)
P.text("3 COLD", area([146.25, 5.35, 154.4, 7.05], "REAR"), face="rear", color=RW)
rl([(156.5 + 2.15 * SIN(a), 8.6 + 2.15 * COS(a)) for a in range(0, 361, 20)], 0.25, note="sign: XLR pins")
for x, z in ((157.75, 8.6), (155.25, 8.6), (156.5, 7.4)):
    rl([(x + 0.42 * SIN(a), z + 0.42 * COS(a)) for a in range(0, 361, 45)], 0.22, note="sign: XLR pins")
rl([(158.2, 8.6), (159.8, 8.6)], 0.25, note="pin 1")
rl([(154.8, 8.6), (153.3, 8.6)], 0.25, note="pin 2")
rl([(156.5, 6.95), (156.5, 6.0), (155.0, 6.0)], 0.25, note="pin 3")

# ==== 10. the rest ========================================================================================================
P.play = [
    "Input switch (computer, LINE, PHONO): chooses the sound of each channel; TRIM sets its level, COMP presses it together (sound pressure).",
    "HI, HI MID, LOW MID, LOW: tone of the channel; HI and LOW go from silence to +6 dB, HI MID and LOW MID from -26 to +6 dB; the middle position changes nothing.",
    "FILTER keys XPF, LPF, HPF choose one filter for all FILTER knobs; RESONANCE sharpens it; pressing the blinking key again turns the filter off.",
    "SEND knobs send a channel or the microphone sound to the send effect chosen with the six round keys (SHORT DELAY, REVERB, SHIMMER, TAPE ECHO, PING PONG, ECHO VERB).",
    "TIME, SIZE/FB, PARAMETER shape the send effect; TAP sets its tempo by hand, held it goes back to AUTO; the display shows BPM.",
    "MASTER MIX LEVEL fader: how loud the send effect comes back in the master.",
    "CH FADER switch: how fast the channel faders open (late rise, middle, SOFT).",
    "CUE keys: put a channel or the master into the headphones, amber when on; MASTER CUE held opens the UTILITY screen.",
    "LINK CUE: level of the cue sound from linked players; MONO SPLIT: cue on one ear and master on the other; MIX and LEVEL: balance and loudness of the headphones.",
    "PAIRING held, or headphones held against the touch area on the front: pairs SonicLink headphones.",
    "MULTI I/O: SOURCE key chooses the 1/4 inch sockets or USB, CH SELECT the channel, ON/OFF turns it on (the ring blinks).",
    "MIC ON, held: push to talk; TALKOVER lowers the music while someone speaks, it also wakes the unit up.",
    "BOOTH HI, LOW, LEVEL: tone and loudness of the booth output.",
    "There is no crossfader.",
]
P.brief = dict(
    summary="A compact three-channel club mixer: a black metal box with one grained top plate, a fader plate of its own let into its front, 29 knobs in seven shapes, round keys in round holes and glossy black fields.",
    start_from="DJM-V10 only for the idea of the layout; no piece is taken over from it: every shape here is measured on this unit.",
    new_shapes=[
        "Front panel with a proud upper part and a step that drops 15 mm in the middle",
        "FILTER knob with a silver ring and twelve grooves, without a skirt",
        "Low knob of MASTER and BOOTH LEVEL",
        "Chrome saddle cap of the MASTER MIX fader",
        "Roof-shaped channel fader cap",
        "Blade knob of CH SELECT",
        "Lid of the MULTI I/O socket",
        "Meters: slots with fifteen round lights",
    ],
    build_order=[
        "Case tray, front panel, rear panel, feet",
        "Top plate and fader plate with every opening",
        "Gloss fields, display, windows, meters",
        "Switch plates and nubs, slot linings, caps",
        "Knobs and keys",
        "Sockets and screws",
        "Print",
    ],
)
P.gaps = [
    "Underside: no picture from below was found (maker pages, manual, shops, reviews, used listings). Label, air holes and screws of the bottom are missing; the bottom is drawn plain.",
    "Feet: shape and places are measured across the width only. Their depth on the desk (y 45 and 379) is an estimate, 25 mm either way; round shape is an estimate.",
    "Left side: no straight picture of the left wall was found. It is seen only at an angle on one magazine photo of a real unit (two of its three screw pairs, all 18 slits); front pair taken from the right wall.",
    "Right side: no straight picture of the right wall was found. Its six screws are measured through the solved camera of a maker render (0.5 mm). Slits are only faintly visible there: taken from the left wall.",
    "Slits: about 0.8 mm wide by eye; rows of places good to 1.5 mm.",
    "USB type C socket under the MULTI I/O lid: on no picture; drawn as a dark floor. Slope of the lid is measured at three heights only.",
    "White plates of the input switches: only the part in the opening (17.0 x 7.7 mm) can be seen, so width 24.0 and depth 8.6 are estimates: they need only be larger than the opening.",
    "Thickness of all plates behind the face (rear panel, gloss fields, windows, meters, slot linings), depth of the sockets (XLR, combination socket, RJ45, IEC, USB) and everything inside the case are estimates or not found.",
    "Front panel: whether upper and lower part are one piece and whether it is metal or plastic is not known. The lower part lies 2.4 mm further back (0.5 mm).",
    "Rear panel lies 2.2 mm behind the edge of the top plate (0.5 mm), read from one real photo.",
    "Colours are read from renders and photos; no colour card and no lab value was found.",
    "Not opened because the site refused (403 or bot check): guitarcenter, perfectcircuit, zzounds, musicstore.de, support.serato.com, thomann. More real photos may lie there.",
]
for k, f, t in (
    ("HERO", "hero", "three-quarter view from the front right"),
    ("HERO2", "hero2", "from the front and above"),
    ("USED", "used", ""),
):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(
            k,
            f"work/cam-{f}.json",
            f"Maker render, {t}" if t else "Photo of a real used unit from above: 106 printed marks and 15 knob tops",
        )
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
