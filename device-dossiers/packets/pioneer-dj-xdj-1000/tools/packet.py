"""XDJ-1000 packet. Run:  python3 tools/packet.py   (needs the measuring kit and the private raw folder; see sources.json)

Places: x from the left end, y from the rear edge of the deck body toward the player (the screen housing hangs over that edge: its y is
negative), z above the desk, h above the level deck. The manual's top drawing counts from the rear edge of the housing: y = drawing - 21.54.
Everything on the leaning screen housing lies in the plane z = 110.2 - 0.23087 * (y + 6.92), 13 degrees down toward the player.
Case pieces are given as solids in coordinates of the whole unit: x and y from its middle, heights from the desk."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-xdj-1000"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
M, Q, SM = "manual/XDJ-1000_DRI1238A_manual.pdf", "manual/XDJ-1000_DRH1279A_quickstart-manual.pdf", "service/xdj1000.pdf"
P.source("M11", M, page=11, title="Operating instructions p.11: top view drawing", tag="drw", tol=0.15)
P.source("M13", M, page=13, title="Operating instructions p.13: rear view drawing", tag="drw", tol=0.15)
P.source("M7", M, page=7, title="Operating instructions p.7: connections")
P.source("M14", M, page=14, title="Operating instructions p.14: what the screen shows")
P.source("Q9", Q, page=9, title="Quick start guide p.9: specifications")
for n, t in (
    (1, "exploded view, outside pieces"),
    (2, "part numbers, outside pieces"),
    (3, "exploded view, control panel"),
    (4, "part numbers, control panel"),
    (5, "exploded view, jog wheel"),
    (6, "part numbers, jog wheel"),
):
    P.source(f"SV{n}", SM, page=n, title=f"Service manual p.{49 + n}: {t}")
for k, f, t in (
    ("FLAT", "pioneerdj_xdj-1000_1.png", "Maker render, straight from above, 2184 x 2721 px"),
    ("HERO", "pioneerdj_xdj-1000_2.png", "Maker render, front right angle, 2646 px"),
    ("REAR", "pioneerdj_xdj-1000_3.png", "Maker render, straight rear view, 2630 px"),
    ("HERO4", "pioneerdj_xdj-1000_4.png", "Maker render, front left angle, 1792 px"),
    ("SET", "pioneerdj_xdj-1000_5.png", "Maker render, two players and a mixer, high front view"),
    ("C_SCREEN", "microcms-assets_141C0FD9-22F8-4387-B634-3BECFB2BA048.jpg", "Maker close-up, screen housing"),
    ("C_JOG", "microcms-assets_55342FB9-DCAB-474B-9760-2ACF6C41BD3E.jpg", "Maker close-up, jog wheel"),
    ("C_USBB", "microcms-assets_8C82D1FC-825C-4092-954C-587D398ABE5D.jpg", "Maker close-up, USB type B socket"),
    ("C_LOOP", "microcms-assets_A49FC41A-311C-44BE-B6CB-2F01898504F2.jpg", "Maker close-up, loop keys and USB stick"),
    ("C_STICK", "microcms-assets_A87A5C31-CD4F-4FDE-91AB-87AE8F1004AC.jpg", "Maker close-up, USB slot lit violet"),
    ("C_BROWSE", "microcms-assets_46BDDD70-9CE6-486A-A16F-0CBC91996319.jpg", "Maker close-up, browse knob and VINYL key"),
    ("D_REARL", "digitaldjtips_XDJ-10002.jpg", "Maker render, rear left angle: end wall and overhang of the housing"),
    ("U_DAY", "marktplaats_ec7c212d-e22f-42d7-9d5d-fedd20747162.jpg", "Used unit, switched off, from above in daylight"),
    ("U_ON", "marktplaats_fadf9f53-94cc-424d-9b4f-07e957b3096c.jpg", "Used unit, switched on, from above"),
    ("U_CASE1", "audiofanzine_pioneer-xdj-1000-7022106.jpg", "Used unit in a flight case, from above"),
    ("U_CASE2", "audiofanzine_pioneer-xdj-1000-7022107.jpg", "Used unit in a flight case, front left"),
    ("U_NAME", "pcdn_XDJ-1000.jpg", "Test unit, name print in the gloss corner"),
    ("MK2_BOTTOM", "imageflux_IMG_1796096286896.jpg", "SISTER UNIT XDJ-1000MK2: whole underside"),
    ("MK2_REAR", "imageflux_IMG_1796096231108.jpg", "SISTER UNIT XDJ-1000MK2: rear wall"),
    ("MK2_END", "imageflux_20261201_121608.jpg", "SISTER UNIT XDJ-1000MK2: right end wall"),
    ("S_CAP", "bigcommerce_DNK5981__10393.1567190189.jpg", "Spare part DNK5981, tempo slider cap"),
    ("S_KNOB", "bigcommerce_knob-18__57829.1556868473.jpg", "Spare part DAA1303, ribbed knob"),
    ("S_KEYS", "bigcommerce_play-pause-cue-button-set-pioneer-xdj-1000-2__90636.1556868518.jpg", "Spare part, CUE and PLAY keys"),
    ("S_RING", "bigcommerce_jog-wheel-outer-ring-pioneer-2__78803.1556868616.jpg", "Spare part, outer ring of the jog wheel"),
    (
        "S_SHEET",
        "bigcommerce_slide-sheet-1c-dah2404-2__28456.1556868531.jpg",
        "Spare part DAH2404, printed sheet of the tempo slider",
    ),
):
    P.source(k, f, title=t)
T, R = P.drawing("work/top.json", "M11"), P.drawing("work/rear.json", "M13")

# ---- frame and helpers ---------------------------------------------------------------------------------------------------
Y0, TILT = 21.54, 13.0
CS, TN = math.cos(math.radians(TILT)), math.tan(math.radians(TILT))
W, D, H, FOOT = (
    pub(305, "Q9"),
    drw(361.17, "M11", "rear edge of the deck body to the front edge", 0.15),
    drw(87.75, "M13", "desk to the level deck", 0.12),
    drw(4.75, "M13", "desk to the underside", 0.3),
)
HX, HY = 152.5, 361.17 / 2
RY, RZ0 = 14.62 - Y0, 110.2  # rear edge of the leaning face
level = lambda y: RZ0 - (float(y) - RY) * TN
m = lambda v, how=None, tol=0.15: drw(v, "M11", how, tol)
r = lambda v, how=None, tol=0.15: drw(v, "M13", how, tol)
hs = lambda v, how="height at which the drawn outline falls on the edges of both solved pictures", tol=0.25: photo(
    v, "HERO+HERO4", how, tol
)


def at(x, yfull, tol=0.12):
    return (m(x, "middle, plan", tol), m(round(yfull - Y0, 2), "middle, plan", tol))


X, Y = lambda x: round(float(x) - HX, 2), lambda y: round(float(y) - HY, 2)
XZ, YZ, XY = lambda L: [[X(a), b] for a, b in L], lambda L: [[Y(a), b] for a, b in L], lambda L: [[X(a), Y(b)] for a, b in L]
BACK = [0, -1, 0]


def solids(*q, src, tol=0.2, c="drw", **kw):
    return dict(kind="solids", solids=[s for s in q if s], c=c, src=src, tol=tol, **kw)


def flank(L, x0, x1, **k):
    return dict(
        dict(pts=YZ(L), d=round(x1 - x0, 2), turn=90, at=[X((x0 + x1) / 2), 0, 0]), **k
    )  # outline seen from the end, from x0 to x1


def block(x0, x1, y0, y1, z0, z1, rr=0, **k):
    return dict(
        dict(box=[round(x1 - x0, 2), round(y1 - y0, 2), round(z1 - z0, 2)], r=rr, at=[X((x0 + x1) / 2), Y((y0 + y1) / 2), z0]),
        **k,
    )


def mirror(L):
    return L + [[round(305 - a, 2), b] for a, b in L[::-1]]


def around(n, q, first=0):
    return [(q * math.sin(math.radians(first + 360 * k / n)), -q * math.cos(math.radians(first + 360 * k / n))) for k in range(n)]


TOPBASE = "height 0 = level deck"
TACT = dict(kind="press", axis="z", travel_mm=est(0.5, "usual tact switch", 0.3))
BLK, INK, LEG = "#1b1b1d", "#0b0b0c", "#d6d6d6"

# ---- unit ----------------------------------------------------------------------------------------------------------------
P.identity = dict(
    brand="Pioneer",
    model="XDJ-1000",
    maker="Pioneer Corporation, later Pioneer DJ and AlphaTheta",
    category="player",
    decks=1,
    mixer_channels=0,
    year_released=pub(2014, "Q9", "manual (c) 2014; shown on 13 November 2014"),
    status="discontinued",
    naming='Show as "in the style of a table-top USB player with a touch screen"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(0.8, "edges look sharp; the two front corners are cut at 45 degrees, see the control panel", 0.5),
    published=dict(
        width_mm=pub(305, "Q9"),
        depth_mm=pub(382.5, "Q9", "screen housing (21.54 behind the deck body) to the front edge"),
        height_mm=pub(110, "Q9", "desk to the rear edge of the screen housing"),
        weight_kg=pub(3.3, "Q9"),
    ),
    measured=dict(
        overall_depth_mm=m(382.71, "F0"),
        overall_height_mm=r(110.0, "highest point of the housing"),
        housing_overhang_rear_mm=m(21.54, "rear edge of the housing to the rear edge of the deck body"),
        front_corner_cut_mm=m(7.9, "45 degrees, from 1.5 to 9.4 from the end"),
        screen_plane=dict(
            tilt_deg=photo(
                13.0, "HERO+HERO4", "circles on the face are drawn 0.974 as deep as wide; the solved pictures agree", 0.3
            ),
            rear_edge_y=m(-6.92),
            rear_edge_z=r(110.2, "middle between the drawing (110.0) and the solved pictures (110.45)", 0.3),
            front_edge_y=m(97.5),
            front_edge_z=hs(86.1, "follows from the lean"),
        ),
    ),
    feet=dict(
        count=4,
        dia_mm=60,
        centres_mm=[[36.4, 36.0], [268.6, 36.0], [36.4, 319.4], [268.6, 319.4]],
        note="large round feet with a silver ring",
    ),
    engine=dict(body_color=BLK, face_color="#161617", top_color=BLK, legend_color=LEG, top_roughness=0.38, top_metalness=0.0),
    modules=[
        dict(id="side_left", x=[0, 44.9], finish="smooth satin black", color=BLK),
        dict(
            id="jog",
            x=[44.9, 260.2],
            finish="smooth satin black behind the wheel, fine leather-like grain in front of it",
            color="#232324",
        ),
        dict(id="side_right", x=[260.2, 305], finish="smooth satin black", color=BLK),
    ],
)
P.materials = [
    dict(
        part="control panel",
        material="ABS plastic (est)",
        finish="smooth satin black, nearly glossy on a real unit",
        color=BLK,
        src="HERO+U_DAY",
    ),
    dict(
        part="front field and front wall between the end strips",
        material="ABS plastic (est)",
        finish="leather-like grain, matt",
        color="#29292a",
        src="HERO",
    ),
    dict(
        part="top of the screen housing",
        material="clear plastic sheet, printed black on the back (est)",
        finish="high gloss black",
        color="#070708",
        src="C_SCREEN+U_NAME",
    ),
    dict(part="lower case", material="ABS plastic (est)", finish="fine matt grain", color="#161617", src="REAR+MK2_BOTTOM"),
    dict(
        part="CUE and PLAY keys",
        material="metal-coated plastic or aluminium",
        finish="spun metal, circular hairlines",
        color="#c9c9ca",
        src="S_KEYS+HERO4",
    ),
    dict(
        part="jog plate",
        material="printed clear sheet over a sensor",
        finish="satin grey metal look",
        color="#59595c",
        src="HERO4+U_DAY",
    ),
]
P.specs = dict(
    power="AC 110 to 240 V, 21 W; 0.4 W in standby",
    weight_kg=3.3,
    display="7-inch full colour touch LCD",
    audio_out="RCA stereo, 2.0 Vrms",
    usb="1 x USB A (5 V 1 A), 1 x USB B",
    network="LAN 100Base-TX (LINK)",
    jog="touch top, 206 mm",
    files="MP3, AAC, WAV, AIFF",
)
P.io = [
    dict(panel="rear", what="AUDIO OUT, RCA", count=2),
    dict(panel="rear", what="CONTROL, 3.5 mm mini jack", count=1),
    dict(panel="rear", what="LINK, RJ45", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="AC IN, two-pole mains inlet", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="rear", what="power key", count=1),
    dict(panel="top", what="USB type A under a door", count=1),
]
P.check("overall depth", T["F0"].h, 382.5, "Q9", 0.3)
P.check("overall height", 110.0, 110, "Q9", 0.5)
P.check("jog wheel diameter", 205.77, 206, "Q9", 0.5)

# ==== case ================================================================================================================
DY = 104.72  # front edge of the ramp in front of the housing
JX, JY = 152.57, 248.15 - Y0
PLAN = mirror([[0, 0], [0, 350.4], [9.4, 359.86], [11.3, 361.09]])
FRONT = mirror([[0, 40], [0, 86.9], [0.25, 87.5], [0.9, 87.75]])
SIDE = [
    [0, 40],
    [0, 87.35],
    [0.4, 87.75],
    [349.84, 87.75],
    [351.2, 87.45],
    [351.97, 86.8],
    [359.82, 77.6],
    [360.2, 76.5],
    [361.09, 54.0],
    [361.2, 40],
]
LOW = [
    [-2, 30],
    [-2, 71.4],
    [4.4, 71.4],
    [15.0, 68.6],
    [30.2, 63.1],
    [64.1, 50.0],
    [335, 50.0],
    [351.7, 52.75],
    [366, 54.0],
    [366, 30],
]
shell = [
    dict(xy=XY(PLAN), h=60, at=[0, 0, 40], within=[dict(pts=YZ(SIDE), d=700, turn=90), dict(pts=XZ(FRONT), d=700)]),
    block(2.6, 302.4, 2.6, 345, 30, 85.75, cut=True),
    block(44.9, 260.58, 104, 380, 20, 100, cut=True),
    block(20.6, 284.4, -5, DY - 0.3, 20, 100, cut=True),
    block(2.6, 44.9, DY, 349.8, 80, 95, cut=True),
    block(260.58, 302.4, DY, 349.8, 80, 95, cut=True),
    flank(LOW, -50, 355, cut=True),
    flank([[97.6, 84.3], [97.6, 86.1], [DY, 87.75], [DY, 84.3]], 20.6, 284.4),
]
P.part(
    "control_panel",
    "Control panel: end strips, end walls and rear edge",
    "chassis",
    dict(w=W, d=D, h=drw(37.75, "M13+HERO", "lower edge of the end walls to the deck", 0.5)),
    maker_part="DNK6376",
    material="ABS plastic (est)",
    colour=BLK,
    finish="smooth satin black; end walls the same",
    dims=dict(
        front_corner_cut=m(7.9, "45 degrees"),
        front_slope_run=m(7.85, "y 351.97 to 359.82"),
        front_slope_drop=hs(9.7, "end strips, corner points in the solved picture", 0.6),
        front_lower_edge_z=r(52.75, "at the front corners", 0.5),
        end_lower_edge_z=hs(50.0, "middle of the end walls", 0.8),
        rear_lower_edge_z=r(71.4, "at the rear corners", 0.5),
        strip_w=m(44.6, "end strip beside the grained field"),
        ramp_run=m(6.99, "in front of the screen housing"),
        ramp_rise=hs(1.65, None, 0.4),
        wall=est(2.6, "not visible", 0.8),
    ),
    profile=solids(*shell, src="M11+M13+HERO", tol=0.4, base="desk"),
    look=dict(type="chassis"),
    detail=[
        "Both front corners are cut at 45 degrees; the front of each end strip slopes down by about 50 degrees and then falls nearly upright.",
        "The lower edge of the end walls runs level at z 50 and climbs in three steps to z 71.4 at the rear corner.",
        "The upper edge along the end walls has a small bright radius of about 0.8 mm.",
        "A 7 mm ramp leads from the front edge of the screen housing up to the deck.",
    ],
    refs=[
        ("M11", "plan"),
        ("M13", "rear outline"),
        ("HERO", "right end wall, front corner"),
        ("HERO4", "left end wall"),
        ("D_REARL", "rear left corner"),
        ("SV3", "the bare moulding"),
    ],
    build=[
        "Pull the plan outline up and share it with the side and front outlines.",
        "Hollow it and open the places of the three deck fields, the grained field and the screen housing.",
        "Cut the stepped lower edge of the end walls.",
        "Add the ramp in front of the housing.",
    ],
    unknown=["wall thickness", "posts on the inside"],
)
P.place("control_panel", "body", HX, HY, 0)
for id, name, x0, x1, y0, y1 in (
    ("deck_cover_left", "Deck field on the left: CUE, PLAY, search and loop keys", 2.62, 44.86, DY + 0.02, 349.78),
    ("deck_cover_right", "Deck field on the right: tempo slider", 260.62, 302.38, DY + 0.02, 349.78),
    ("deck_cover_middle", "Deck field behind the jog wheel", 44.9, 260.58, DY + 0.02, 252.2),
):
    P.part(
        id,
        name,
        "plate",
        dict(
            w=m(x1 - x0, "edge lines"),
            d=m(y1 - y0, "edge lines"),
            h=est(2.0, "thickness of the modelled sheet", 0.8),
            corner_r=est(0.2, "no real edge", 0.2),
        ),
        look=dict(type="plate"),
        material="ABS plastic, part of the control panel",
        maker_part="DNK6376",
        colour=BLK,
        finish="smooth satin black",
        refs=[("M11", "edges and openings"), ("HERO", "finish"), ("U_DAY", "on a used unit")],
        detail=[
            "Not a piece of its own: a field of the control panel, given as a sheet so that openings and print can be cut into it."
        ],
        build=["Flat sheet flush with the end strips, every opening cut at the place of its key, knob or slot."],
    )
    P.place(id, id.replace("deck_cover_", "deck."), m((x0 + x1) / 2), m((y0 + y1) / 2), 87.75 - 2.0, parent="body")
GL = [
    [252.24, 87.75],
    [349.25, 86.53],
    [350.6, 86.2],
    [351.33, 85.4],
    [357.9, 78.7],
    [358.5, 77.6],
    [359.45, 60],
    [359.6, 44.3],
    [357.2, 44.3],
    [357.0, 60],
    [356.1, 77.0],
    [349.4, 83.9],
    [252.24, 85.6],
]
P.plane(
    "grain",
    (m(44.9), m(252.24), hs(87.75, None, 0.3)),
    photo(0.72, "HERO+HERO4", "printed words of this field in both solved pictures", 0.15),
    (m(215.6), m(97.0)),
    "M11",
    "grained field in front of the jog wheel: it leans a little toward the player",
)
P.part(
    "grain_panel",
    "Grained field in front of the jog wheel with the front wall",
    "panel",
    dict(
        w=m(215.6, "x 44.9 to 260.5"),
        d=m(107.36, "y 252.24 to 359.6"),
        h=drw(43.45, "M13+HERO", "front lower edge z 44.3 to the deck", 0.8),
    ),
    maker_part="DNK6376",
    material="ABS plastic, part of the control panel",
    colour="#29292a",
    finish="leather-like grain, matt, a little lighter than the end strips",
    dims=dict(
        lean_deg=photo(0.72, "HERO+HERO4", None, 0.15),
        front_slope_run=m(6.6, "y 351.3 to 357.9"),
        front_slope_drop=hs(6.7, None, 0.8),
        front_lower_edge_z=hs(44.3, "corner in the solved picture", 0.8),
        grain_pitch=est(0.6, "looks 0.4 to 0.8 mm coarse on the render", 0.3),
    ),
    profile=solids(
        flank(GL, 44.94, 260.54), dict(cyl=[215.97, 60], at=[X(JX), Y(JY), 60], cut=True), src="M11+HERO", tol=0.4, base="desk"
    ),
    look=dict(type="plate"),
    refs=[("M11", "edges"), ("HERO", "grain, lean and front wall"), ("HERO4", "front wall"), ("U_ON", "on a used unit")],
    detail=[
        "Starts 26 mm in front of the middle of the wheel; at its front edge it lies 1.2 mm lower than the end strips.",
        "Its front slope and front wall stand about 1.6 mm behind those of the end strips and reach 8 mm lower.",
    ],
    build=[
        "Pull the end outline from one end strip to the other.",
        "Cut the round opening of the wheel.",
        "Fine leather grain as a bump map; the end strips stay smooth.",
    ],
    unknown=["size of the grain"],
)
P.place("grain_panel", "deck.grain", HX, HY, 0, parent="body")

CH = mirror([[2.9, 52.75], [10.2, 26.45], [27.5, 4.75]])
CH = [[2.9, 69.5], *CH, [302.1, 69.5]]
CE = [[2.5, 4.75], [2.5, 69.3], [40, 69.3], [40, 60], [352, 60], [357.0, 50], [345.8, 26.45], [322, 4.75]]
hole = lambda x, z, dia, deep, y=5.5: dict(cyl=[dia, deep + 8], at=[X(x), Y(y + deep), z], axis=BACK, cut=True)
slab = lambda x, z, w, h, deep, y=5.5: block(x - w / 2, x + w / 2, y - 8, y + deep, z - h / 2, z + h / 2, cut=True)
FEET = [(36.4, 36.0), (268.6, 36.0), (36.4, 319.4), (268.6, 319.4)]
case = (
    [
        dict(
            pts=XZ(CH),
            d=700,
            within=[dict(pts=YZ(CE), d=700, turn=90), dict(xy=XY(mirror([[2.9, 0], [2.9, 348.9], [11.0, 357.0]])), h=80)],
        )
    ]
    + [
        dict(pts=XZ(q), d=36.0, at=[0, Y(18), 0], cut=True)
        for q in (
            [[-5, -1], [-5, 26.45], [58.8, 26.45], [62.7, 16.6], [63.4, -1]],
            [[310, -1], [310, 26.45], [246.2, 26.45], [242.3, 16.6], [241.6, -1]],
        )
    ]
    + [block(a, b, 319.4, 370, -1, 26.45, cut=True) for a, b in ((-5, 36.4), (268.6, 310))]
    + [
        dict(box=[60, 80, 20], at=[X(x), Y(346.3), 40], axis=[q * 0.662, 0.662, -0.351], cut=True)
        for x, q in ((7.0, -1), (298.0, 1))
    ]
    + [dict(cyl=[64, 26.45], at=[X(x), Y(y), 0], cut=True) for x, y in FEET]
    + [dict(pts=XZ(mirror([[57, 70], [57, 31], [62.7, 16.6]])), d=5.5 + 4, at=[0, Y((5.5 - 4) / 2), 0], cut=True)]
    + [
        hole(206.8, 49.15, 13.4, 1.2),
        hole(192.8, 49.15, 13.4, 1.2),
        hole(220.8, 49.15, 9.2, 8),
        slab(214.6, 26.45, 21.6, 13.6, 12),
        slab(153.3, 44.2, 21.57, 18.23, 1.2),
        slab(152.66, 42.81, 13.6, 12.0, 14),
        slab(80.11, 41.94, 12.68, 11.68, 10),
        slab(80.11, 49.5, 8, 8.8, 0.8),
        slab(123.11, 26.75, 7.47, 3.47, 9),
        slab(265.4, 50.15, 18.8, 15.5, 6, 2.5),
    ]
    + [hole(x, z, 6.8, 1.2) for x, z in ((242.6, 62.0), (143.0, 62.0), (74.7, 62.0), (63.4, 58.0))]
)
P.part(
    "lower_case",
    "Lower case with the rear socket wall",
    "chassis",
    dict(
        w=r(299.2, "widest, x 2.9 to 302.1"),
        d=drw(354.5, "M11+HERO", "rear wall to the top of the sloping front", 2),
        h=r(64.75, "underside to the vent cover", 0.5),
    ),
    maker_part="DNK6378",
    material="ABS plastic (est)",
    colour="#161617",
    finish="fine matt grain",
    dims=dict(
        end_wall_foot_z=r(26.45, "the end walls lean in from x 2.9 at z 52.75 to x 10.2 here"),
        rear_panel_y=photo(5.5, "REAR", "from the perspective of the straight rear render", 1.5),
        rear_outer_wall_y=photo(2.5, "REAR", "from the perspective of the straight rear render", 1.5),
        rear_panel_w=r(191, "x 57 to 248"),
        rear_panel_lower_w=r(179.6, "x 62.7 to 242.3 at z 16.6"),
        front_slope_foot_y=hs(345.8, "lower edge of the front slope at z 26.45", 1.5),
        floor_w=est(250, "scaled from the underside of the XDJ-1000MK2, whose rear and feet look the same", 8),
        floor_front_y=est(322, "scaled from the underside of the XDJ-1000MK2", 8),
        foot_clearance_dia=est(64, "arc beside the feet on the underside of the XDJ-1000MK2", 3),
    ),
    profile=solids(*case, src="M13+HERO+MK2_BOTTOM", tol=0.8, base="desk"),
    look=dict(type="chassis"),
    refs=[
        ("M13", "rear wall with all openings"),
        ("REAR", "rear wall"),
        ("HERO", "front slope and right side under the end wall"),
        ("SV1", "the bare case"),
        ("MK2_BOTTOM", "SISTER UNIT: floor, arcs beside the feet, ribs at the ends"),
    ],
    detail=[
        "One tray that carries the sockets: a sunk rear wall between x 57 and 248, about 3 mm deeper than the outer rear wall.",
        "End walls and front slope inward toward the floor; the two front corners are cut at 45 degrees and slope inward too; the four corners below z 26.45 are open so that the feet stand free.",
        "On the MK2 each end slope has five long finger ribs between the feet; the drawings of this unit do not show that side, so they are left out here.",
    ],
    build=[
        "Share the front and the end outline.",
        "Cut the arcs of the four feet up to z 26.45.",
        "Sink the rear wall and cut its openings.",
    ],
    unknown=[
        "floor of this very unit: only the sister unit was photographed from below",
        "screws and labels of the underside",
        "inside",
    ],
)
P.place("lower_case", "body.lower", HX, HY, 0, parent="body")
vent = [flank([[-18.4, 75.05], [4.5, 69.05], [4.5, 71.0], [-18.4, 77.0]], 20.4, 284.6)]
for zz in (70.9, 72.4, 73.9):
    y = -18.4 + (75.05 - zz) * 22.9 / 6.0
    vent += [
        block(x - w / 2, x + w / 2, y - 1.28, y + 1.28, 60, 90, cut=True)
        for x, w in ((81.4, 26.4), (127.6, 34.0), (177.6, 34.0), (223.8, 26.4))
    ]
P.part(
    "vent_cover",
    "Vent cover under the overhang of the housing",
    "panel",
    dict(
        w=r(264.2, "from wing to wing on the rear render", 1.5),
        d=drw(22.9, "M11+M13", "rear edge of the housing to the rear wall", 1.5),
        h=r(7.95, "z 69.05 to 77.0", 0.8),
    ),
    maker_part="DNK6395",
    material="ABS plastic (est)",
    colour="#121213",
    finish="fine matt grain",
    dims=dict(
        slot_rows=r(3, "z 70.9, 72.4 and 73.9", 0),
        slot_w=[r(26.4), r(34.0)],
        slot_h=r(0.67, "as seen from the rear"),
        oval_w=r(7.8, "sign or lug at x 152.6"),
        oval_h=r(1.7),
    ),
    profile=solids(
        *vent,
        dict(inset=[[0, 0], [0.4, 0.5]], w=7.8, d=6.5, r=3, at=[X(152.6), Y(-8.1), 72.2], axis=[0, -0.25, -0.97]),
        src="M13+D_REARL",
        tol=0.8,
        base="desk",
    ),
    look=dict(type="grille"),
    refs=[("M13", "rows of slots"), ("REAR", "slots"), ("D_REARL", "slope under the overhang"), ("SV1", "Cover/R")],
    detail=[
        "A sloping strip as wide as the housing that closes the housing from below; twelve long slots in three rows, one oval lug in the middle."
    ],
    build=["Sloping plate, twelve slots cut through."],
    unknown=["how far it runs toward the ends"],
)
P.place("vent_cover", "body.vent_cover", HX, HY, 0, parent="body")

# ==== screen housing ======================================================================================================
P.plane(
    "screen",
    (
        m(20.4, "left front corner, the face narrows toward the rear"),
        m(RY, "rear edge of the face"),
        r(RZ0, "between the drawing and the solved pictures", 0.3),
    ),
    photo(13.0, "HERO+HERO4", "drawn circles and both solved pictures", 0.3),
    (m(264.4), m(round(104.42 / CS, 2), "y -6.92 to 97.5 measured down the face")),
    "M11",
    "gloss face of the screen housing",
)
hx = [[20.2, 75.07], [20.2, 87.75], [33.2, 110.3], [271.8, 110.3], [284.8, 87.75], [284.8, 75.07]]
hy = [
    [-21.54, 75.07],
    [-21.3, 86.6],
    [-18.18, 87.75],
    [-7.9, 109.3],
    [-6.7, 109.75],
    [97.5, 85.6],
    [97.5, 78],
    [4, 78],
    [2.4, 75.07],
]
LCD = (152.57, 69.52 - Y0)


def on(x, yfull, h=0):
    y = yfull - Y0
    return [X(x), Y(y + h * math.sin(math.radians(TILT))), round(level(y) + h * CS, 3)]


NORM = [0, round(math.sin(math.radians(TILT)), 5), round(CS, 5)]


def sunk(x, yf, w, d, deep, rr=0):
    return dict(box=[w, d, deep + 9], r=rr, at=on(x, yf, -deep), axis=NORM, cut=True)


def bore(x, yf, dia, deep):
    return dict(cyl=[dia, deep + 9], at=on(x, yf, -deep), axis=NORM, cut=True)


P.part(
    "screen_housing",
    "Screen housing",
    "chassis",
    dict(w=m(264.6, "x 20.2 to 284.8"), d=m(119.04, "y -21.54 to 97.5"), h=r(34.9, "z 75.07 to 110.0")),
    maker_part="DNK6377",
    material="ABS plastic (est)",
    colour="#151516",
    finish="satin black walls; the top is covered by the gloss sheet",
    dims=dict(
        tilt_deg=photo(13.0, "HERO+HERO4", None, 0.3),
        top_edge_x=[r(33.1), r(272.0)],
        side_lean_deg=r(30.1, "sides run from x 20.2 at the deck to 33.1 at z 110", 0.5),
        rear_wall_h=r(12.7, "z 75.07 to 87.75"),
        rear_slope_run=m(11.6, "y -18.18 to -6.59"),
    ),
    profile=solids(
        dict(pts=XZ(hx), d=700, within=dict(pts=YZ(hy), d=700, turn=90)),
        sunk(152.57, 71.4, 161.0, 95.0, 6),
        sunk(49.58, 40.7, 20.9, 19.3, 14, 0.8),
        bore(49.58, 74.15, 12.4, 6),
        sunk(247.46, 45.0, 13.4, 8.4, 5, 3.6),
        bore(265.95, 44.92, 8.0, 5),
        bore(256.05, 74.15, 35.0, 1.2),
        bore(262.1, 27.4, 2.6, 3),
        src="M11+M13",
        tol=0.3,
        base="desk",
    ),
    look=dict(type="chassis"),
    refs=[
        ("M11", "plan"),
        ("M13", "rear outline"),
        ("HERO", "right side"),
        ("D_REARL", "left side and rear"),
        ("REAR", "rear wall and rear slope"),
        ("C_SCREEN", "gloss top"),
    ],
    detail=[
        "A wedge that lies on the deck and hangs 21.5 mm over the rear wall.",
        "Left and right sides are flat faces that lean in by 30 degrees; the rear has a low upright wall and a slope above it.",
        "The maker name on the rear slope stays blank.",
    ],
    build=[
        "Share the front trapezium with the end outline.",
        "Sink the screen and the openings of keys, USB slot and browse dish.",
    ],
    unknown=["thin rim round the gloss sheet: read as 0.5 mm deep and about 1 mm wide"],
)
P.place("screen_housing", "screen.housing", HX, HY, 0, parent="body")
UV = lambda x, yf: (round(x - 152.57, 2), round((yf - 69.52) / CS, 2))  # on the face, from the middle of the display
GS = [UV(a, b) for a, b in ((34.6, 16.0), (270.6, 16.0), (283.2, 118.0), (22.0, 118.0))]
ring4 = lambda x, yf, w, d, rr=0: dict(box=[w, d, 9], r=rr, at=[*UV(x, yf), -4], cut=True)
round4 = lambda x, yf, dia: dict(cyl=[dia, 9], at=[*UV(x, yf), -4], cut=True)
P.part(
    "gloss_sheet",
    "Gloss sheet on the screen housing",
    "panel",
    dict(
        w=m(261.2, "at the front edge, 1.2 mm inside the housing"),
        d=drw(104.7, "M11", "along the face"),
        h=est(0.5, "read as flush; thickness hidden", 0.3),
    ),
    maker_part="DAH3005, DAH3006",
    material="clear plastic sheet, black print on the back (est)",
    colour="#070708",
    finish="high gloss black, mirrors the room",
    dims=dict(opening_w=m(160.68, "frame of the display"), opening_d=drw(95.63, "M11", "along the face")),
    profile=solids(
        dict(xy=[list(q) for q in GS], h=0.5, at=[0, 0, -0.5]),
        ring4(152.57, 71.4, 160.7, 95.63),
        ring4(49.58, 40.7, 20.7, 19.1, 0.8),
        round4(49.58, 74.15, 12.4),
        ring4(247.46, 45.0, 13.0, 8.0, 3.6),
        round4(265.95, 44.92, 8.0),
        round4(256.05, 74.15, 36.4),
        round4(262.1, 27.4, 2.6),
        src="M11",
        tol=0.4,
        base="face of the housing",
    ),
    look=dict(type="plate"),
    refs=[
        ("M11", "openings"),
        ("C_SCREEN", "gloss"),
        ("U_NAME", "gloss with the name print"),
        ("SV3", "Panel/LCD and Panel/TCP"),
    ],
    detail=[
        "U-shaped sheet round three sides of the display; all words of the housing are printed on it.",
        "Very glossy on real units, full of fingerprints and dust.",
    ],
    build=[
        "Flat sheet with the same corners as the housing, 1.2 mm inside its edge.",
        "Openings for display, USB slot, three keys, dish and lamp.",
    ],
)
P.place("gloss_sheet", "screen.sheet", *LCD, 0, on="screen", parent="screen.housing")
OY = UV(0, 71.4)[1]
P.part(
    "screen_frame",
    "Sunk frame round the display",
    "bezel",
    dict(w=m(160.6), d=drw(95.5, "M11", "along the face"), h=est(4, "depth hidden", 2)),
    dims=dict(opening_w=m(152.68), opening_d=drw(84.49, "M11", "along the face"), glass_below_face=hs(2.2, None, 0.4)),
    profile=solids(
        dict(box=[160.6, 95.5, 4.1], at=[0, round(OY, 2), -4.1]),
        dict(box=[152.68, 84.49, 9], at=[0, 0, -2.6], cut=True),
        dict(inset=[[3.4, -2.2], [0, 0.2]], w=160.2, d=95.1, r=0.4, at=[0, round(OY, 2), 0], cut=True),
        src="M11+HERO",
        tol=0.5,
        base="face of the housing",
    ),
    look=dict(type="bezel"),
    material="ABS plastic (est)",
    colour="#1d1d1f",
    finish="satin black, the lower slope catches light",
    maker_part="DNK6377",
    refs=[("M11", "both lines"), ("HERO4", "bright lower slope"), ("C_SCREEN", "close up")],
    detail=["The four sides slope down to the glass; the slope at the lower edge is about twice as wide as the others."],
    build=["Frame with sloping inner sides, 2.2 mm down to the glass."],
    unknown=["exact slope of each side"],
)
P.place("screen_frame", "screen.frame", *LCD, 0, on="screen", parent="screen.housing")
P.part(
    "lcd",
    "Touch display",
    "display",
    dict(w=m(152.6), d=drw(84.4, "M11", "along the face"), h=est(0.4, "only its surface is seen", 0.3)),
    dims=dict(diagonal_mm=pub(177.8, "Q9", "7-inch"), below_face=hs(2.2, None, 0.4)),
    look=dict(type="display", style="touch lcd"),
    material="glass and film, touch panel on the LCD",
    colour="#050507",
    finish="glossy; picture in blue, white and red on black",
    light=dict(colour="#6db7ff", where="whole screen"),
    maker_part="CWX4352, DSX1128",
    profile=solids(dict(box=[152.6, 84.4, 0.4]), src="M11", tol=0.3, base="surface 2.2 below the face"),
    refs=[
        ("M14", "fields of the screen"),
        ("HERO4", "switched on"),
        ("U_DAY", "switched off"),
        ("U_ON", "switched on, real unit"),
        ("SV3", "display and touch panel"),
    ],
    detail=["Picture of the normal play screen: source keys on the left, waveform in the middle, time and tempo below."],
    build=["Flat emissive plane 2.2 mm below the face.", "Draw an own picture in this layout; do not copy the maker's screens."],
)
P.put("lcd", "screen.display", at(152.57, 69.52), "screen", "Touch display", on="screen", h_seat=-2.6, manual_ref="Touch display")
P.part(
    "usb_lens",
    "Lit frame of the USB slot",
    "light",
    dict(w=m(20.7), d=drw(19.1, "M11", "18.6 in plan"), h=est(5, "hidden", 2)),
    dims=dict(inner_w=m(18.8), inner_d=drw(17.0, "M11", "16.6 in plan"), raised=est(0.3, "looks flush", 0.3)),
    profile=solids(
        dict(box=[20.6, 19.0, 5.3], r=0.8, at=[0, 0, -5]),
        dict(box=[18.8, 17.0, 9], r=0.5, at=[0, 0, -4.4], cut=True),
        src="M11",
        tol=0.3,
        base="face of the housing",
    ),
    look=dict(type="light", color="#f2f2ff"),
    material="milky clear plastic",
    colour="#e9e9ee",
    finish="milky, lit white (violet and other colours can be set)",
    light=dict(colour="#ffffff", where="whole frame"),
    maker_part="DNK6381",
    refs=[
        ("M11", "both outlines"),
        ("C_STICK", "lit violet"),
        ("HERO4", "lit white"),
        ("U_ON", "lit on a real unit"),
        ("SV3", "Lens/USB"),
    ],
    detail=["A narrow lit band round the door."],
    build=["Frame, 0.95 mm wide, glowing."],
)
P.place("usb_lens", "screen.usb_frame", *at(49.58, 40.7), 0, on="screen", parent="screen.housing")
P.part(
    "usb_door",
    "Door over the USB type A socket",
    "socket",
    dict(w=m(17.63), d=drw(12.6, "M11", "12.27 in plan"), h=est(1.6, "only the front is seen", 0.8)),
    dims=dict(
        below_face=est(1.0, "lies a little inside the frame", 0.7), finger_cut_d=m(3.4, "dark gap in front of the door", 0.5)
    ),
    profile=solids(
        dict(box=[18.6, 16.8, 0.6], at=[0, 0.6, -3.2], colour="#050505"),
        dict(box=[17.63, 12.6, 1.6], r=0.5, at=[0, -1.2, -2.6]),
        dict(box=[8, 0.5, 0.4], at=[0, 4.2, -1.1]),
        src="M11+C_SCREEN",
        tol=0.6,
        base="face of the housing",
    ),
    look=dict(type="socket", style="usb_a door"),
    standard="usb-a-receptacle",
    material="ABS plastic (est)",
    colour="#1a1a1c",
    finish="satin black",
    motion=dict(kind="hinge", axis="x", range_deg=est(90, "swings down into the slot", 20)),
    maker_part="DNK6379",
    refs=[("M11", "outline"), ("C_SCREEN", "closed"), ("C_STICK", "with a stick in it"), ("SV3", "Door/USB, Holder/DOR")],
    detail=["Spring door that gives way when a stick is pushed in; the socket stands upright below it."],
    build=["Small plate inside the lit frame, gap for the finger in front."],
)
P.put(
    "usb_door",
    "screen.usb",
    at(49.59, 40.7),
    "screen",
    "USB socket under a door",
    on="screen",
    light="#ffffff",
    manual_ref="USB insertion slot",
)
P.part(
    "key_usb_stop",
    "USB STOP key",
    "button",
    dict(dia=m(7.94), h=est(3, "visible part", 1)),
    dims=dict(well_dia=m(12.4), top_below_face=hs(1.1, None, 0.3)),
    profile=solids(
        dict(rz=[[0, -5], [6.1, -5], [6.1, 0], [5.6, 0], [4.3, -2.6], [4.3, -4.6], [0, -4.6]], colour="#111113"),
        dict(rz=[[0, -4.6], [3.97, -4.6], [3.97, -1.4], [3.7, -1.1], [0, -1.1]], colour="#77777b", metal=True),
        src="M11+HERO",
        tol=0.4,
        base="face of the housing",
    ),
    look=dict(type="button", style="round"),
    material="ABS plastic, metal look",
    colour="#77777b",
    finish="satin dark metal in a black cone",
    motion=TACT,
    maker_part="DAC3016",
    refs=[("M11", "both circles"), ("HERO4", "shine in the cone"), ("C_LOOP", "close up")],
    detail=["Sits below the face so that it is not pressed by chance."],
    build=["Conical well, flat round key 1.1 mm below the face."],
)
P.put(
    "key_usb_stop",
    "screen.usb_stop",
    at(49.58, 74.15),
    "screen",
    "USB stop",
    on="screen",
    label="STOP",
    group_label="USB",
    manual_ref="USB STOP",
)
P.part(
    "key_back",
    "BACK key",
    "button",
    dict(w=m(12.0), d=drw(7.6, "M11", "7.4 in plan"), h=hs(0.9)),
    dims=dict(opening_w=m(13.0), opening_d=drw(8.0, "M11", "7.8 in plan")),
    profile=solids(
        dict(inset=[[0, -4], [0, 0.5], [0.4, 0.9]], w=12.0, d=7.6, r=3.7), src="M11+HERO", tol=0.3, base="face of the housing"
    ),
    look=dict(type="button", style="oval"),
    material="ABS plastic (est)",
    colour="#2a2a2c",
    finish="satin dark grey",
    motion=TACT,
    maker_part="DAC3017",
    refs=[("M11", "outline"), ("HERO", "at an angle"), ("C_BROWSE", "close up")],
    detail=["Oval key inside a printed white ring."],
    build=["Oval with a 0.4 mm bevel."],
)
P.put("key_back", "screen.back", at(247.46, 45.0), "screen", "Back", on="screen", label="BACK", manual_ref="BACK")
P.part(
    "key_tag",
    "TAG TRACK / REMOVE key",
    "button",
    dict(dia=m(6.4), h=hs(0.8, None, 0.4)),
    dims=dict(opening_dia=m(8.0)),
    profile=solids(
        dict(rz=[[0, -4], [3.5, -4], [3.4, 0.3], [3.1, 0.7], [0, 0.8]]), src="M11+HERO", tol=0.3, base="face of the housing"
    ),
    look=dict(type="button", style="round"),
    material="ABS plastic, metal look",
    colour="#6b6b6f",
    finish="satin dark metal",
    motion=TACT,
    refs=[("M11", "circles"), ("HERO", "at an angle"), ("C_BROWSE", "close up")],
    build=["Round key with a soft edge."],
)
P.put(
    "key_tag",
    "screen.tag_track",
    at(265.95, 44.92),
    "screen",
    "Tag track, remove",
    on="screen",
    label="TAG TRACK",
    manual_ref="TAG TRACK/REMOVE",
)
P.part(
    "browse_dish",
    "Dish round the browse knob",
    "ring",
    dict(dia=m(36.4), h=est(1.2, "shallow", 0.6)),
    dims=dict(inner_edge_dia=m(35.0)),
    profile=solids(
        dict(
            rz=[
                [10, -1.1],
                [17.4, -1.1],
                [17.4, -0.5],
                [18.2, -0.5],
                [18.2, 0.1],
                [17.6, 0.1],
                [17.3, -0.1],
                [10, -0.9],
                [10, -1.1],
            ],
            metal=True,
        ),
        src="M11+HERO",
        tol=0.4,
        base="face of the housing",
    ),
    look=dict(type="label"),
    material="ABS plastic, metal look (est)",
    colour="#2b2b2e",
    finish="spun black metal look, thin bright rim",
    refs=[("M11", "both circles"), ("HERO", "spun shine and bright rim"), ("C_BROWSE", "close up")],
    detail=["A flat dish with circular hairlines; the rim is a thin silver line."],
    build=["Ring falling 0.8 mm toward the knob."],
    unknown=["its depth"],
)
P.place("browse_dish", "screen.browse_dish", *at(256.05, 74.15), 0, on="screen", parent="screen.housing")
GRV = [dict(cyl=[1.5, 11], at=[round(a, 2), round(b, 2), 0.9], cut=True) for a, b in around(20, 10.75)]
P.part(
    "knob_browse",
    "Browse knob (rotary selector)",
    "encoder",
    dict(dia=m(21.2, "outer circle", 0.3), h=hs(11.47, None, 0.3), top_dia=m(15.05, "flat top")),
    dims=dict(ribs=est(20, "counted on the close-up as 18 to 22", 2)),
    profile=solids(
        dict(
            rz=[[0, -0.8], [10.6, -0.8], [10.6, 2.0], [9.9, 9.9], [9.2, 10.9], [7.9, 11.4], [7.5, 11.47], [7.2, 11.2], [0, 11.0]]
        ),
        *GRV,
        src="M11+HERO",
        tol=0.4,
        base="face of the housing",
    ),
    look=dict(type="encoder", style="ribbed", cap_color="#121213"),
    material="ABS plastic (est)",
    colour="#121213",
    finish="satin black, spun top",
    motion=dict(kind="rotate", axis="z", range_deg=None, press=True),
    maker_part="DAA1342",
    refs=[("M11", "circles"), ("HERO", "ribs"), ("HERO4", "side"), ("C_BROWSE", "close up")],
    detail=["Turns without end and can be pressed.", "Upright ribs all round, a round shoulder and a slightly sunk top."],
    build=["Turn the outline, cut the grooves."],
    unknown=["exact number of ribs"],
)
P.put(
    "knob_browse",
    "screen.browse",
    at(256.05, 74.15),
    "screen",
    "Browse knob, press to load",
    on="screen",
    manual_ref="rotary selector",
)
P.part(
    "lamp_standby",
    "STANDBY lamp",
    "led",
    dict(dia=m(2.4, "dot", 0.2), h=est(0.1, "flush", 0.1)),
    look=dict(type="led", color="#ff2a22"),
    material="clear plastic",
    colour="#ff2a22",
    finish="lit red in standby",
    light=dict(colour="#ff2a22", where="whole lamp"),
    profile=solids(dict(cyl=[2.4, 1.1], at=[0, 0, -1.0]), src="M11", base="face of the housing"),
    refs=[("M11", "dot"), ("HERO", "lit")],
    build=["Flush disc."],
)
P.put(
    "lamp_standby",
    "screen.standby",
    at(262.1, 27.4),
    "screen",
    "Standby lamp",
    on="screen",
    label="STANDBY",
    light="#ff2a22",
    manual_ref="STANDBY indicator",
)


# ==== keys on the deck ====================================================================================================
def well(id, name, rz, dia, refs, **kw):
    P.part(
        id,
        name,
        "ring",
        dict(dia=m(dia), h=kw.pop("h")),
        dims=dict(opening_dia=m(dia)),
        profile=solids(dict(rz=rz), src="M11+HERO", tol=0.35, base=TOPBASE),
        look=dict(type="bezel"),
        material="ABS plastic, part of the control panel",
        maker_part="DNK6376",
        colour="#131314",
        finish="satin black, the slope catches a thin line of light",
        refs=refs,
        build=["Ring with a sloping inner face."],
        **kw,
    )


well(
    "well_transport",
    "Conical well of CUE and PLAY",
    [[13.9, -3], [16.5, -3], [16.5, 0], [16.2, -0.1], [14.4, -1.8], [13.9, -2.0], [13.9, -3]],
    33.09,
    [("M11", "circles"), ("HERO4", "slope")],
    h=est(3, "hidden", 1),
    detail=["Slope from 33.1 mm at the deck to 28.7 mm about 1.8 mm lower."],
)
SILV = "#c9c9ca"
for id, name, t, pic, col, no in (
    ("key_cue", "CUE key", "CUE", None, "#ff8a1c", "DAC3004"),
    ("key_play", "PLAY/PAUSE key", None, "play_pause", "#8be81e", "DAC3004"),
):
    P.part(
        id,
        name,
        "button",
        dict(dia=m(27.4), h=hs(1.5)),
        dims=dict(top_dia=m(26.0), edge_h=hs(0.75)),
        profile=solids(
            dict(rz=[[0, -3], [13.7, -3], [13.7, 0.75], [13.0, 1.5], [12.3, 1.42], [0, 1.2]], metal=True),
            src="M11+HERO",
            tol=0.25,
            base=TOPBASE,
        ),
        look=dict(type="button", style="transport", light=col),
        material="metal-coated plastic or aluminium cap",
        colour=SILV,
        finish="spun metal: circular hairlines with rays of light, bevelled bright edge",
        light=dict(colour=col, where="the sign on the cap"),
        motion=TACT,
        maker_part=no,
        refs=[
            ("M11", "circles"),
            ("S_KEYS", "both keys on their own"),
            ("HERO", "rays on the metal"),
            ("U_DAY", "on a used unit"),
            ("SV3", "part number"),
        ],
        detail=["The sign is cut through the metal and lit from below; unlit it is dark grey."],
        build=["Turn the outline.", "Anisotropic metal, hairlines round the middle.", "Sign as an emissive inlay."],
    )
for i, y, t in (("cue", 300.64, "Cue"), ("play", 344.63, "Play and pause")):
    P.place("well_transport", f"deck.{i}_well", *at(23.09, y), 87.75, parent="deck.left")
P.put("key_cue", "deck.cue", at(23.09, 300.64), "transport", "Cue", cap_text="CUE", light="#ff8a1c", manual_ref="CUE")
P.put(
    "key_play",
    "deck.play",
    at(23.09, 344.63),
    "transport",
    "Play and pause",
    cap_icon="play_pause",
    label="PLAY/PAUSE",
    light="#8be81e",
    manual_ref="PLAY/PAUSE",
)
well(
    "well_loop",
    "Well of the IN and OUT keys",
    [[6.6, -3], [8.75, -3], [8.75, 0], [8.5, -0.1], [7.0, -1.3], [6.6, -1.4], [6.6, -3]],
    17.6,
    [("M11", "circles"), ("HERO", "slope")],
    h=est(3, "hidden", 1),
)
P.part(
    "key_loop",
    "Loop IN / OUT key",
    "button",
    dict(dia=m(13.0), h=r(1.95, "z 89.7 on the rear drawing")),
    dims=dict(top_edge_dia=m(12.1), top_edge_h=hs(1.0)),
    profile=solids(
        dict(rz=[[0, -3], [6.5, -3], [6.5, 0.5], [6.05, 1.0], [4.5, 1.5], [2.5, 1.85], [0, 1.95]]),
        src="M11+M13",
        tol=0.25,
        base=TOPBASE,
    ),
    look=dict(type="button", style="dome", light="#ffb14a"),
    material="milky clear plastic",
    colour="#ffb14a lit, light grey off",
    finish="satin milky dome",
    light=dict(colour="#ffb14a", where="whole key"),
    motion=TACT,
    maker_part="DAC2470",
    refs=[
        ("M11", "circles"),
        ("M13", "dome above the deck"),
        ("C_LOOP", "lit, close up"),
        ("U_ON", "lit yellow on a real unit"),
        ("U_DAY", "grey when off"),
    ],
    detail=["Round low dome that glows as a whole."],
    build=["Turn the outline."],
)
for i, x, n, l in (("loop_in", 23.09, "Loop in, 4-beat loop when held", "IN"), ("loop_out", 48.58, "Loop out", "OUT")):
    P.place("well_loop", f"deck.{i}_well", *at(x, 143.16), 87.75, parent="deck.left" if x < 40 else "deck.middle")
    P.put(
        "key_loop",
        f"deck.{i}",
        at(x, 143.16),
        "loop",
        n,
        label=l,
        sublabel=f"{l} ADJUST",
        group_label="LOOP",
        light="#ffb14a",
        manual_ref="LOOP " + l,
    )
well(
    "well_reloop",
    "Well of the RELOOP key",
    [[4.3, -3], [8.75, -3], [8.75, 0], [8.5, -0.1], [6.9, -1.35], [4.62, -1.45], [4.3, -1.7], [4.3, -3]],
    17.6,
    [("M11", "circles"), ("HERO", "slope")],
    h=est(3, "hidden", 1),
    detail=["Same outer circle as the loop wells, with a flat floor round the smaller key."],
)
P.part(
    "key_reloop",
    "RELOOP/EXIT key",
    "button",
    dict(dia=m(8.2), h=hs(0.8)),
    dims=dict(top_edge_dia=m(7.58), lens_dia=m(3.1)),
    profile=solids(
        dict(rz=[[0, -3], [4.1, -3], [4.1, 0.1], [3.79, 0.35], [1.55, 0.6], [0, 0.6]], colour="#3a3a3d", metal=True),
        dict(rz=[[0, 0], [1.55, 0], [1.5, 0.75], [0, 0.85]], colour="#ff9a2a", glow=1.0),
        src="M11+HERO",
        tol=0.3,
        base=TOPBASE,
    ),
    look=dict(type="button", style="round with a lamp", light="#ff9a2a"),
    material="ABS plastic, metal look, clear lens",
    colour="#3a3a3d",
    finish="satin dark metal, orange lamp in the middle",
    light=dict(colour="#ff9a2a", where="lens in the middle"),
    motion=TACT,
    refs=[("M11", "circles"), ("HERO", "at an angle"), ("C_LOOP", "close up")],
    build=["Turn key and lens."],
)
P.place("well_reloop", "deck.reloop_well", *at(79.08, 143.16), 87.75, parent="deck.middle")
P.put(
    "key_reloop",
    "deck.reloop",
    at(79.08, 143.16),
    "loop",
    "Reloop, exit loop",
    label="RELOOP/EXIT",
    group_label="LOOP",
    light="#ff9a2a",
    manual_ref="RELOOP/EXIT",
)
P.part(
    "well_search",
    "Shared recess of two search keys",
    "ring",
    dict(w=m(33.6), d=m(16.6), h=est(2.6, "hidden", 1)),
    dims=dict(opening_w=m(33.6), opening_d=m(16.6), opening_corner_r=m(8.3), floor_h=hs(-0.6), hole_dia=m(13.7), pitch=m(17.0)),
    profile=solids(
        dict(box=[33.56, 16.56, 2.6], r=8.27, at=[0, 0, -2.6]),
        dict(inset=[[0.5, -0.6], [0, 0.1]], w=33.0, d=16.0, r=8.0, cut=True),
        *[dict(cyl=[13.7, 9], at=[q, 0, -5], cut=True) for q in (-8.5, 8.5)],
        src="M11+HERO",
        tol=0.3,
        base=TOPBASE,
    ),
    look=dict(type="bezel"),
    material="ABS plastic, part of the control panel",
    maker_part="DNK6376",
    colour="#121213",
    finish="satin black",
    refs=[("M11", "outline and holes"), ("HERO4", "recess")],
    detail=["Long oval, 0.6 mm deep, slanted the way the keys stand: level in plan."],
    build=["Long oval pocket with two holes."],
)
SR = [[0, -3], [6.5, -3], [6.5, 0.1], [6.215, 0.7], [5.33, 1.5], [4.9, 1.45], [0, 1.25]]
P.part(
    "key_search",
    "TRACK SEARCH / SEARCH key",
    "button",
    dict(dia=m(13.0), h=hs(1.5)),
    dims=dict(shoulder_dia=m(12.43), shoulder_h=hs(0.7), top_dia=m(10.66)),
    profile=solids(dict(rz=SR, metal=True), src="M11+HERO", tol=0.25, base=TOPBASE),
    look=dict(type="button", style="round spun"),
    material="metal-coated plastic (est)",
    colour="#232325",
    finish="spun black metal look with rays of light, white sign",
    motion=TACT,
    maker_part="DAC3079",
    refs=[("M11", "circles and signs"), ("HERO4", "spun shine"), ("U_DAY", "on a used unit")],
    detail=["Not lit.", "Wide bevel, slightly sunk top."],
    build=["Turn the outline.", "White sign printed on the top."],
)
for i, y, t, ic in (
    ("track_search", 236.15, "TRACK SEARCH", ("previous", "next")),
    ("search", 261.64, "SEARCH", ("rewind", "fast_forward")),
):
    P.place("well_search", f"deck.{i}_well", *at(23.09, y), 87.75, parent="deck.left")
    for x, s, k in ((14.59, "back", 0), (31.59, "forward", 1)):
        P.put(
            "key_search",
            f"deck.{i}_{s}",
            at(x, y),
            "transport",
            f"{t.capitalize()} {s}",
            cap_icon=ic[k],
            group_label=t,
            manual_ref=t,
        )
P.part(
    "well_framed",
    "Sunk frame of the REV and VINYL keys",
    "ring",
    dict(w=m(26.0), d=m(17.0), h=est(3.5, "hidden", 1)),
    dims=dict(
        opening_w=m(26.0),
        opening_d=m(17.0),
        opening_corner_r=m(1.0, None, 0.4),
        floor_w=m(22.0),
        floor_d=m(13.0),
        floor_h=hs(-1.23),
        hole_w=m(14.8),
        hole_d=m(8.8),
    ),
    profile=solids(
        dict(box=[25.96, 16.96, 3.5], r=1.0, at=[0, 0, -3.5]),
        dict(inset=[[2.0, -1.23], [0, 0.1]], w=26.0, d=17.0, r=0.8, cut=True),
        dict(box=[14.8, 8.8, 9], r=0.6, at=[0, 0, -5], cut=True),
        src="M11+HERO",
        tol=0.3,
        base=TOPBASE,
    ),
    look=dict(type="bezel"),
    material="ABS plastic, part of the control panel",
    maker_part="DNK6376",
    colour="#131314",
    finish="satin black, sloping sides catch the light",
    refs=[("M11", "three outlines"), ("HERO", "sloping frame"), ("C_BROWSE", "round the VINYL key")],
    detail=["Four sloping sides lead down to a flat floor 1.2 mm deep."],
    build=["Pocket with sloping sides, then the hole of the key."],
)
for id, name, y, x, col, no, txt, n, ref in (
    ("key_rev", "DIRECTION REV key", 189.66, 23.09, "#ff3b52", "DAC2938", "REV", "Play in reverse", "DIRECTION REV"),
    ("key_vinyl", "VINYL jog mode key", 170.16, 282.55, "#2f6bff", "DAC2939", "VINYL", "Jog mode vinyl", "JOG MODE"),
):
    P.part(
        id,
        name,
        "button",
        dict(w=m(14.0), d=m(8.0), h=hs(0.6, "top edge about 0.55, floor of the frame is 1.23 lower", 0.4)),
        dims=dict(top_w=m(12.6, None, 0.3), top_d=m(6.6, None, 0.3)),
        profile=solids(
            dict(inset=[[0, -3], [0, -0.1], [0.5, 0.4], [0.8, 0.6]], w=14.0, d=8.0, r=0.5), src="M11+HERO", tol=0.35, base=TOPBASE
        ),
        look=dict(type="button", style="framed", light=col),
        material="milky clear plastic",
        colour=f"{col} lit, light grey off",
        finish="satin, dark letters",
        light=dict(colour=col, where="whole key"),
        motion=TACT,
        maker_part=no,
        refs=[("M11", "outline and letters"), ("HERO4", "lit"), ("U_ON", "on a real unit"), ("SV3", "part number")],
        detail=["The whole key glows; the letters stay dark."],
        build=["Rounded box with a bevel.", "Dark letters on the top."],
    )
    i = id[4:]
    P.place("well_framed", f"deck.{i}_well", *at(x, y), 87.75, parent="deck.left" if x < 50 else "deck.right")
    P.put(
        id,
        f"deck.{i}",
        at(x, y),
        "transport" if x < 50 else "jog",
        n,
        cap_text=txt,
        label="DIRECTION" if x < 50 else "JOG MODE",
        light=col,
        manual_ref=ref,
    )
well(
    "well_small",
    "Edge of the small round keys",
    [[4.5, -3], [5.12, -3], [5.12, 0], [4.9, 0], [4.5, -0.4], [4.5, -3]],
    10.3,
    [("M11", "circles"), ("HERO", "edge round the keys")],
    h=est(3, "hidden", 1),
)
for id, name, no, lens in (
    ("key_tempo_range", "TEMPO range key", "DXB2163", 0),
    ("key_master_tempo", "MASTER TEMPO key", "DXB2162", 1),
):
    P.part(
        id,
        name,
        "button",
        dict(dia=m(8.4), h=hs(1.47)),
        dims=dict(top_dia=m(6.9), edge_h=hs(0.77), **(dict(lens_dia=m(3.0, None, 0.3)) if lens else {})),
        profile=solids(
            dict(rz=[[0, -3], [4.2, -3], [4.2, 0.77], [3.45, 1.47], [0, 1.47]], colour="#5d5d61", metal=True),
            dict(rz=[[0, 1], [1.5, 1], [1.45, 1.6], [0, 1.7]], colour="#ff2b2b", glow=1.0) if lens else None,
            src="M11+HERO",
            tol=0.25,
            base=TOPBASE,
        ),
        look=dict(type="button", style="round" + (" with a lamp" if lens else ""), **(dict(light="#ff2b2b") if lens else {})),
        material="ABS plastic, metal look",
        colour="#5d5d61",
        finish="satin dark metal",
        light=dict(colour="#ff2b2b", where="lens in the middle") if lens else None,
        motion=TACT,
        maker_part=no,
        refs=[("M11", "circles"), ("HERO", "at an angle"), ("SV4", "part number")],
        build=["Turn the outline" + (", add the red lens." if lens else ".")],
    )
P.place("well_small", "deck.tempo_range_well", *at(282.55, 198.15), 87.75, parent="deck.right")
P.place("well_small", "deck.master_tempo_well", *at(282.55, 218.15), 87.75, parent="deck.right")
P.put(
    "key_tempo_range",
    "deck.tempo_range",
    at(282.55, 198.15),
    "tempo",
    "Range of the tempo slider",
    label="TEMPO",
    sublabel="±6/±10/±16/WIDE",
    manual_ref="TEMPO ±6/±10/±16/WIDE",
)
P.put(
    "key_master_tempo",
    "deck.master_tempo",
    at(282.55, 218.15),
    "tempo",
    "Master tempo: keeps the key",
    label="MASTER TEMPO",
    light="#ff2b2b",
    manual_ref="MASTER TEMPO",
)
P.part(
    "knob_vinyl",
    "VINYL SPEED ADJUST knob",
    "knob",
    dict(dia=m(14.0), h=r(15.0, "z 102.74"), top_dia=m(11.0)),
    dims=dict(
        pointer_w=m(1.0, None, 0.3),
        ribs=est(18, "narrow ribs seen on the spare part", 3),
        opening_dia=est(8, "hidden under the knob", 1),
    ),
    profile=solids(
        dict(rz=[[0, 0.5], [6.6, 0.5], [7.0, 1.0], [7.0, 2.6], [6.75, 3.0], [6.2, 13.6], [5.5, 14.8], [0, 15.0]]),
        *[dict(cyl=[0.9, 10.4], at=[round(a, 2), round(b, 2), 3.2], cut=True) for a, b in around(18, 6.75, 10)],
        dict(box=[1.0, 5.6, 0.15], at=[0, -2.9, 14.92], colour="#f2f2f2"),
        dict(box=[1.0, 0.5, 11], at=[0, -6.35, 3.4], colour="#f2f2f2"),
        dict(cyl=[6, 4], at=[0, 0, -3], colour="#777779", metal=True),
        src="M11+M13+S_KNOB",
        tol=0.4,
        base=TOPBASE,
    ),
    look=dict(type="knob", style="ribbed pointer", cap_color="#161617"),
    material="ABS plastic",
    colour="#161617",
    finish="satin black, white line",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual potentiometer", 20)),
    maker_part="DAA1303",
    refs=[("M11", "circles"), ("M13", "height"), ("S_KNOB", "the knob on its own"), ("HERO", "at an angle")],
    detail=["Slim knob with fine upright ribs, wider at the foot; the white line runs over the top and down the side."],
    build=["Turn the outline, cut the ribs, add the line."],
    unknown=["number of ribs"],
)
P.put(
    "knob_vinyl",
    "deck.vinyl_speed",
    at(282.55, 143.16),
    "jog",
    "Vinyl speed adjust",
    label="VINYL SPEED ADJUST",
    sublabel="TOUCH / RELEASE",
    manual_ref="VINYL SPEED ADJUST TOUCH/RELEASE",
)

# ==== jog wheel ===========================================================================================================
JW = dict(
    refs=[
        ("M11", "circles"),
        ("HERO", "at an angle"),
        ("HERO4", "at an angle"),
        ("C_JOG", "from above"),
        ("U_DAY", "on a used unit"),
    ]
)
P.part(
    "jog_bowl",
    "Sunk ring round the jog wheel",
    "ring",
    dict(dia=m(216.5), h=est(6, "depth hidden", 3)),
    dims=dict(
        opening_dia=m(215.97, "half a millimetre below the deck; the edge itself is 216.57 wide"),
        edge_dia=m(216.57),
        bowl_dia=m(207.97),
        bowl_h=hs(-2.5, None, 0.4),
    ),
    profile=solids(
        dict(rz=[[103.4, -6], [107.95, -6], [107.95, -0.5], [106.6, -1.5], [103.98, -2.5], [103.4, -6]]),
        src="M11+HERO",
        tol=0.4,
        base=TOPBASE,
    ),
    look=dict(type="bezel"),
    material="ABS plastic",
    colour="#101011",
    finish="satin black; its slope shows a bright line of light",
    maker_part="DNK6376",
    detail=["Slope from the deck down to the gap of the wheel, 4.3 mm wide."],
    build=["Ring with a sloping upper face."],
    unknown=["floor of the gap"],
    **JW,
)
R0, Z0, R1, Z1 = 102.475, -0.95, 87.135, 15.0
RIM = (
    [[102.885, -0.4]]
    + [
        [
            round(102.885 + (R1 - 102.885) * t + 0.7 * math.sin(math.pi * t) * 0.69, 2),
            round(-0.4 + 15.4 * t + 0.7 * math.sin(math.pi * t) * 0.72, 2),
        ]
        for t in (0.12, 0.25, 0.38, 0.5, 0.62, 0.75, 0.88)
    ]
    + [[R1, Z1]]
)
SL = math.radians(45.6)
BR = 21.5
DEP = 1.7
RM = 94.9 + 0.5
ZM = 7.95
rb, zb = RM + (BR - DEP) * math.cos(SL), ZM + (BR - DEP) * math.sin(SL)
dents = [dict(ball=2 * BR, at=[round(a, 3), round(b, 3), round(zb - BR, 3)], cut=True) for a, b in around(24, rb)]
bump = lambda q, first, z: dict(r=q, count=24, first_deg=first, dia=3.5, top_dia=2.6, z=round(z, 2), lean_deg=45.6, rise=0.6)
hz = lambda q: -0.4 + 15.4 * (102.885 - q) / (102.885 - R1) + 0.6
RZ = (
    [[0, -4], [102.0, -4], [102.0, -1.6], [R0, Z0]]
    + RIM
    + [[86.5, 14.9], [86.37, 14.6], [86.0, 14.6], [85.23, 16.0], [84.6, 16.6], [84.2, 16.6], [84.2, 16.3], [0, 16.3]]
)
P.part(
    "jog_ring",
    "Jog wheel: outer ring with finger hollows",
    "jog",
    dict(dia=m(205.77), h=hs(16.6, None, 0.3)),
    dims=dict(
        opening_dia=m(215.97),
        lower_edge_h=hs(-0.4),
        upper_edge_dia=m(174.27),
        upper_edge_h=hs(15.0),
        groove_dia=m(172.74),
        groove_h=hs(14.6),
        hollow_count=m(24, "counted", 0),
        hollow_pitch_deg=m(15, "first one at the rear", 0),
        hollow_w=m(17.1, "round the wheel", 0.3),
        hollow_len_plan=m(12.8, "toward the middle, in plan", 0.3),
        hollow_r=m(94.9),
        hollow_depth=est(1.7, "from the shading; a ball that cuts 17.1 wide", 0.6),
        bump_count=m(72, "three between two hollows", 0),
        bump_dia=m(3.5, "measured on the slope", 0.3),
        bump_r=[m(100.0), m(94.8), m(89.7)],
        bump_deg=[m(9.2, "after each hollow", 0.3), m(7.5, None, 0.3), m(5.9, None, 0.3)],
        bump_rise=est(0.6, "thin shine on the render", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M11+HERO",
        tol=0.3,
        base=TOPBASE,
        solids=[dict(rz=RZ)] + dents,
        dots=[bump(100.0, 9.2, hz(100.0)), bump(94.8, 7.5, hz(94.8)), bump(89.7, 5.9, hz(89.7))],
        rz=RZ,
    ),
    look=dict(type="jog_wheel", style="dimpled rim", dot_color="#1a1a1b", rim_color="#1a1a1b", top_color="#59595c"),
    material="ABS plastic (est)",
    colour="#1a1a1b",
    finish="satin black, like hard rubber",
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the top plate senses the hand"),
    maker_part="DNK5357, DNK4068",
    detail=[
        "The rim is a slope of 45 degrees, 15.7 mm wide in plan and 15.4 mm high, slightly rounded.",
        "24 round finger hollows, 15 degrees apart, the first at the rear.",
        "Between two hollows three small round bumps stand on a slanting line: 72 in all.",
        "A fine groove parts the rim from the ring that holds the plate.",
    ],
    build=["Turn the outline.", "Cut 24 hollows with a ball of 43 mm.", "Add three rows of 24 bumps."],
    unknown=["depth of the hollows", "underside"],
    refs=JW["refs"] + [("S_RING", "the ring on its own"), ("SV5", "Jog Dial A, Jog B")],
)
P.place("jog_bowl", "jog.bowl", *at(JX, 248.15), 87.75, parent="body")
P.put("jog_ring", "jog.wheel", at(JX, 248.15), "jog", "Jog wheel", manual_ref="Jog dial")
P.part(
    "jog_plate",
    "Top plate of the jog wheel",
    "plate",
    dict(dia=m(168.27), h=hs(1.16, "rises from 16.3 to 17.46", 0.3)),
    dims=dict(window_dia=m(79.39)),
    profile=solids(
        dict(rz=[[39.7, 0], [84.13, 0], [84.13, 0.9], [83.8, 1.16], [39.7, 1.16], [39.7, 0]], metal=True),
        src="M11+HERO",
        tol=0.3,
        base="16.3 above the deck",
    ),
    look=dict(type="plate", style="satin"),
    material="printed clear sheet on a sensor plate",
    colour="#59595c",
    finish="satin grey metal look; a used unit shines like brushed metal with fine circular scratches",
    maker_part="DAH2839",
    detail=["Flat ring; the clear window lies in its middle."],
    build=["Flat ring with a tiny edge radius."],
    **JW,
)
P.place("jog_plate", "jog.plate", *at(JX, 248.15), 87.75 + 16.3, parent="jog.wheel")
seg = lambda r0, r1, a0, a1, c, g: dict(
    xy=[
        [round(q * math.sin(math.radians(t)), 2), round(-q * math.cos(math.radians(t)), 2)]
        for q, A in ((r1, (a0, (a0 + a1) / 2, a1)), (r0, (a1, (a0 + a1) / 2, a0)))
        for t in A
    ],
    h=0.04,
    at=[0, 0, 1.36],
    colour=c,
    glow=g,
)
SEG = (
    [dict(cyl=[12.0, 0.04], at=[0, 0, 1.36], colour="#6fa3bf", glow=0.8)]
    + [
        seg(q0, q1, 30 * k + g0, 30 * k + 30 - g1, "#f2f6f8", 1.0)
        for q0, q1 in ((6.5, 7.8), (9.2, 10.0))
        for k in range(12)
        for g0, g1 in [(3.2 if k % 3 == 0 else 0.8, 3.2 if k % 3 == 2 else 0.8)]
    ]
    + [seg(15.3, 25.0, 48 + 8 * k, 48 + 8 * k + 7.4, "#c9d0d3", 0.6) for k in range(43)]
    + [seg(12.8, 15.6, q, q + 2.6, "#ff2a1e", 1.0) for q in (36.5, 40.1)]
)
P.part(
    "jog_window",
    "Window and display in the middle of the wheel",
    "lens",
    dict(dia=m(79.39), h=hs(1.38, "its face stands 17.68 above the deck", 0.3)),
    dims=dict(display_dia=m(50.67, "lit field")),
    profile=solids(dict(cyl=[79.36, 1.38]), *SEG, src="M11+HERO4", tol=0.3, base="16.3 above the deck"),
    look=dict(type="display", style="round jog display"),
    material="clear plastic, smoked",
    colour="#050506",
    finish="high gloss black; red-brown shine in daylight",
    light=dict(colour="#dff0ff", where="grid ring, two rings of twelve bars, blue round field in the middle"),
    maker_part="DAH2609, DWX3610",
    detail=[
        "Lit: a grid ring from radius 15.3 to 25.0 (12 rows, 2.67 degrees pitch = 135 places round, a gap of nine places that turns with the music), a thin ring of twelve bars at 9.2 to 10.0, a thick one at 6.5 to 7.8, a blue round field of 12 mm with a word, two short red bars at 12.8 to 15.6.",
        "In the test build every three rows of marks are one bar.",
        "Not lit: plain black mirror.",
    ],
    build=["Clear disc over a black one.", "Emissive rings under it."],
    unknown=["what the display shows in other modes"],
    refs=JW["refs"] + [("S_RING", "opening of the ring"), ("SV5", "Jog Panel, JFLB display")],
)
P.place("jog_window", "jog.window", *at(JX, 248.15), 87.75 + 16.3, parent="jog.wheel")

# ==== tempo slider ========================================================================================================
TY = 297.14 - Y0
P.part(
    "tempo_sheet",
    "Sunk field of the tempo slider with its printed sheet",
    "panel",
    dict(w=m(21.7), d=m(125.7, "y 212.76 to 338.46"), h=est(2.6, "hidden", 1)),
    dims=dict(
        opening_w=m(21.7),
        opening_d=m(125.7),
        opening_corner_r=est(0.6, "nearly sharp", 0.4),
        sheet_w=m(18.5, "x 273.3 to 291.8"),
        sheet_below_deck=est(0.8, "a thin sloping edge is seen on the render", 0.4),
        slot_w=m(2.0),
        slot_len=m(106.35),
    ),
    profile=solids(
        dict(box=[21.66, 125.66, 2.6], r=0.5, at=[0, 0, -2.6]),
        dict(inset=[[1.5, -0.8], [0, 0.1]], w=21.5, d=125.5, r=0.4, cut=True),
        dict(box=[2.0, 106.35, 9], at=[0, 0, -6], cut=True),
        src="M11+HERO",
        tol=0.4,
        base=TOPBASE,
    ),
    look=dict(type="plate"),
    material="printed plastic sheet in a pocket of the control panel",
    colour="#3b3b3d",
    finish="satin dark grey sheet, white lines",
    maker_part="DAH2404",
    refs=[
        ("M11", "outlines, slot and lines"),
        ("S_SHEET", "the sheet on its own"),
        ("HERO", "sunk edge"),
        ("U_ON", "on a used unit"),
    ],
    detail=[
        "Sheet with 51 lines on each side of the slot, 2 mm apart, every fifth one longer; the word TEMPO stands at its front end."
    ],
    build=["Pocket with sloping sides, sheet on its floor, slot through both."],
    unknown=["exact depth of the sheet"],
)
P.place("tempo_sheet", "deck.tempo_sheet", *at(282.55, 297.14), 87.75, parent="deck.right")
arc = lambda s: [
    [round(s * (9.3 - 5.65 * math.sin(math.radians(a))), 2), round(8.0 - 5.7 * math.cos(math.radians(a)), 2)]
    for a in (8, 22, 36, 50, 64, 78, 88)
]
SAD = (
    [[-9.44, 0.6], [-9.44, 2.1]]
    + arc(-1)
    + [[-3.22, 8.5], [-2.8, 9.0], [2.8, 9.0], [3.22, 8.5]]
    + arc(1)[::-1]
    + [[9.44, 2.1], [9.44, 0.6]]
)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(cap=dict(w=m(16.88), d=m(18.88), h=hs(9.0), color="#161617", finish="satin", line=True, line_color="#f2f2f2")),
    dims=dict(
        base_w=m(18.0, "outer line", 0.2),
        base_d=m(20.0, "outer line", 0.2),
        ridge_d=m(6.44, "y"),
        lip_h=est(2.3, "thin front and rear lip", 0.5),
        line_d=m(1.0),
        line_len=m(16.7),
        lever_w=est(2.0, "slot is 2.0 wide", 0.3),
    ),
    profile=solids(
        dict(pts=SAD, d=16.88, turn=90, colour="#161617"),
        dict(box=[16.7, 1.0, 0.12], at=[0, 0, 8.93], colour="#f2f2f2"),
        dict(box=[1.4, 5, 5.5], at=[0, 0, -4.5], colour="#777779", metal=True),
        src="M11+HERO+S_CAP",
        tol=0.4,
        base=TOPBASE,
    ),
    look=dict(type="pitch_fader"),
    material="ABS plastic",
    colour="#161617",
    finish="satin black, white line",
    motion=dict(kind="slide", axis="y", travel_mm=m(100.0, "first to last long line", 0.2)),
    maker_part="DNK5981",
    refs=[("M11", "plan"), ("S_CAP", "the cap on its own"), ("HERO", "hollow sides and height")],
    detail=[
        "A flat ridge with a white line stands between two hollow slopes; a thin lip at the front and at the rear.",
        "Same family as the slider caps of the maker's larger players.",
    ],
    build=["Pull the side outline to 16.9 mm.", "White line 1 mm wide on the ridge."],
)
P.put(
    "tempo_cap",
    "deck.tempo",
    at(282.6, 297.14),
    "tempo",
    "Tempo slider",
    label="TEMPO",
    slot=dict(x=282.55, y0=222.41, y1=328.76, w=2.0),
    scale=dict(x0=273.52, x1=291.52, y0=225.59, y1=325.59, ticks=51, major_every=5, line_mm=0.2, major_line_mm=0.4),
    manual_ref="TEMPO slider",
)

# ==== feet and rear =======================================================================================================
fz = lambda L: [[a, b] for a, b in L]
P.part(
    "foot",
    "Round foot with a silver ring",
    "foot",
    dict(dia=r(60.0, "silver ring"), h=r(26.45, "desk to the lower case")),
    dims=dict(
        pad_dia=r(21.0, "rubber pad on the desk"), ring_from_z=r(5.75), ring_to_z=r(21.75), upper_dia=r(57.0, "z 21.75 to 25.75")
    ),
    profile=solids(
        dict(
            rz=[
                [0, 0.25],
                [10.5, 0.25],
                [10.5, 1.25],
                [21.5, 1.25],
                [23.8, 2.75],
                [28.5, 2.75],
                [28.5, 5.75],
                [28.4, 5.8],
                [28.4, 21.7],
                [28.5, 21.75],
                [28.5, 25.75],
                [20, 25.75],
                [20, 26.45],
                [0, 26.45],
            ],
            colour="#121213",
        ),
        dict(
            rz=[[28.4, 5.75], [29.7, 5.75], [30.0, 6.05], [30.0, 21.45], [29.7, 21.75], [28.4, 21.75], [28.4, 5.75]],
            colour="#a9a9ab",
            metal=True,
        ),
        src="M13",
        tol=0.2,
        base="desk",
    ),
    look=dict(type="foot", style="round with ring"),
    material="ABS plastic with rubber pad (est), metal-coated ring",
    colour="#121213, ring #a9a9ab",
    finish="satin black, ring like turned aluminium",
    maker_part="DNK6394, DEC3564",
    refs=[
        ("M13", "side outline"),
        ("HERO", "silver ring"),
        ("REAR", "silver ring"),
        ("MK2_BOTTOM", "SISTER UNIT: underside of the same looking foot"),
    ],
    detail=["Two pieces: the body and a softer pad below.", "The silver ring runs all round."],
    build=["Turn both outlines."],
    unknown=["underside: on the MK2 two dark holes and eight small ones round a soft pad"],
)
for (x, y), n in zip(FEET, ("rear_left", "rear_right", "front_left", "front_right")):
    P.place(
        "foot",
        f"foot.{n}",
        r(x, "middle of the foot"),
        hs(y, "circle of the silver ring, right side, front and rear foot; the left ones by symmetry", 1.2),
        0,
        parent="body.lower",
    )
RF, WF = dict(face="rear", face_y=5.5), dict(face="rear", face_y=2.5)


def rear(id, name, kind, size, prof, x, z, cid, title, refs, face=RF, dims=None, look=None, **kw):
    P.part(
        id,
        name,
        kind,
        size,
        dims=dims or {},
        look=look or dict(type="socket"),
        profile=prof,
        refs=[("M13", "outline")] + refs,
        **{k: v for k, v in kw.items() if k not in PUT},
    )
    if cid:
        P.put(id, cid, (r(x, "middle"), r(z, "middle")), "rear", title, **face, **{k: v for k, v in kw.items() if k in PUT})


PUT = ("label", "group_label", "manual_ref")
POWB = "height 0 = rear wall"
rear(
    "key_power",
    "Power key",
    "button",
    dict(w=r(16.2), hgt=r(12.0), protrude=photo(1.5, "REAR", "soft shadow only", 1)),
    solids(dict(inset=[[0, -5], [0, 1.0], [0.5, 1.5]], w=16.2, d=12.0, r=0.8), src="M13+REAR", tol=0.8, base=POWB),
    265.39,
    50.17,
    "rear.power",
    "Power on and off",
    [("REAR", "straight"), ("MK2_REAR", "SISTER UNIT: the same key")],
    WF,
    dims=dict(guard_w=r(18.8, "x 256 to 274.8"), guard_h=r(15.5, "z 42.4 to 57.9")),
    look=dict(type="switch", style="push power"),
    material="ABS plastic (est)",
    colour="#19191a",
    finish="satin black",
    motion=dict(kind="push_push", axis="y", travel_mm=est(3, "usual power switch", 1.5)),
    maker_part="DAC2306",
    detail=["Large plain key in a frame, no sign on it."],
    build=["Rounded box in a sunk frame."],
    unknown=["how far it stands out"],
    manual_ref="power switch",
)
RC = lambda c: solids(
    dict(
        rz=[[0, -6], [6.5, -6], [6.5, -1], [5.0, -1], [5.0, 0.4], [4.15, 0.8], [4.15, 7.6], [3.35, 7.6], [3.35, 0.2], [0, 0.2]],
        colour="#d9d9da",
        metal=True,
    ),
    dict(rz=[[1.7, 0], [3.35, 0], [3.35, 7.0], [1.7, 7.0], [1.7, 0]], colour=c),
    src="M13+shared part",
    c="est",
    tol=0.6,
    base=POWB,
)
for id, n, c, x, s in (
    ("rca_red", "RCA socket, red", "#c8232b", 206.8, "R"),
    ("rca_white", "RCA socket, white", "#e9e9e6", 192.8, "L"),
):
    rear(
        id,
        n,
        "socket",
        dict(dia=r(10.0), protrude=est(7.6, "usual RCA socket", 0.8)),
        RC(c),
        x,
        49.15,
        f"rear.audio_{s.lower()}",
        f'Audio out, {"right" if s == "R" else "left"}',
        [("REAR", "colour")],
        dims=dict(shell_dia=r(8.3)),
        look=dict(type="socket", style="rca", color=c),
        standard="rca-socket",
        material="metal shell, plastic insert",
        colour=f"#d9d9da shell, {c} insert",
        finish="bright metal shell",
        label=s,
        group_label="AUDIO OUT",
        manual_ref="AUDIO OUT",
        build=["Metal shell, coloured insert, centre hole."],
    )
rear(
    "jack_control",
    "CONTROL mini jack",
    "socket",
    dict(dia=r(8.7), protrude=est(0.5, "looks flush", 0.5)),
    solids(
        dict(rz=[[1.8, -8], [4.35, -8], [4.35, 0.3], [4.0, 0.5], [2.2, 0.5], [1.8, 0.1], [1.8, -8]]),
        src="M13",
        tol=0.4,
        base=POWB,
    ),
    220.8,
    49.15,
    "rear.control",
    "Control, link to a mixer for fader start",
    [("REAR", "straight")],
    look=dict(type="socket", style="mini_jack"),
    standard="mini-jack-3.5",
    material="plastic",
    colour="#0d0d0e",
    finish="satin black",
    label="CONTROL",
    manual_ref="CONTROL",
    build=["Ring with a 3.6 mm hole."],
)
rear(
    "rj45",
    "LINK network socket",
    "socket",
    dict(w=r(12.87), hgt=r(11.09), protrude=est(0, "lies inside its recess", 0.5)),
    solids(
        dict(box=[13.4, 11.8, 13], at=[0, 0, -13.4], colour="#b9b9bb", metal=True),
        dict(box=[11.7, 7.6, 14], at=[0, -0.9, -12.2], cut=True),
        dict(box=[5.8, 10.0, 14], at=[0, 0.2, -12.2], cut=True),
        dict(box=[11.7, 9.4, 0.4], at=[0, 0, -12.2], colour="#0a0a0a"),
        *[dict(box=[0.35, 0.4, 7], at=[round(-3.57 + 1.02 * k, 2), -4.2, -11.5], colour="#d8b04a", metal=True) for k in range(8)],
        src="M13",
        tol=0.4,
        base=POWB,
    ),
    152.66,
    42.81,
    "rear.link",
    "Link, network",
    [("REAR", "straight"), ("MK2_REAR", "SISTER UNIT: the same socket")],
    look=dict(type="socket", style="rj45"),
    standard="rj45-jack",
    material="metal shield, black inside",
    colour="#b9b9bb",
    finish="bright metal",
    label="LINK",
    manual_ref="LINK",
    build=["Shielded box with the stepped plug opening and eight contacts."],
)
rear(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=r(9.4), hgt=r(8.8), protrude=est(0, "lies inside its recess", 0.5)),
    solids(
        dict(box=[12.0, 11.0, 10], at=[0, 0, -10.4], colour="#d7d7d9", metal=True),
        dict(xy=[[-4.3, 4.0], [4.3, 4.0], [4.3, -2.2], [2.6, -3.9], [-2.6, -3.9], [-4.3, -2.2]], h=12, at=[0, 0, -9], cut=True),
        dict(box=[5.6, 3.0, 8], at=[0, 0.2, -9], colour="#e08a1e"),
        src="M13+C_USBB",
        tol=0.4,
        base=POWB,
    ),
    80.11,
    42.14,
    "rear.usb",
    "USB, computer",
    [("C_USBB", "close up: metal shield, orange inside"), ("REAR", "straight")],
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="metal shield, orange plastic inside",
    colour="#d7d7d9",
    finish="bright metal",
    label="USB",
    manual_ref="USB",
    detail=["The tongue inside is orange on the maker close-up."],
    build=["Metal box, six-sided opening, tongue."],
)
rear(
    "ac_in",
    "Mains inlet, two-pole",
    "socket",
    dict(w=r(20.97), hgt=r(12.97), protrude=est(0, "looks flush", 0.5)),
    solids(
        dict(box=[20.97, 12.97, 12], r=1.0, at=[0, 0, -11.9]),
        dict(box=[17.2, 8.6, 14], r=4.2, at=[0, 0, -10.6], cut=True),
        *[dict(cyl=[2.4, 8], at=[q, 0, -10.6], colour="#d2d2d4", metal=True) for q in (-4.3, 4.3)],
        src="M13+shared part",
        c="est",
        tol=0.6,
        base=POWB,
    ),
    214.6,
    26.45,
    "rear.ac_in",
    "AC IN, mains",
    [("REAR", "straight"), ("MK2_REAR", "SISTER UNIT: the same inlet")],
    look=dict(type="socket", style="iec_c8"),
    standard="iec-c8-inlet",
    material="plastic",
    colour="#0e0e0f",
    finish="satin black",
    label="AC IN",
    manual_ref="AC IN",
    build=["Figure-eight pocket with two pins."],
)
P.part(
    "lock_slot",
    "Security slot with its metal plate",
    "other",
    dict(w=r(7.47), hgt=r(3.47), protrude=est(0, "an opening", 0.3)),
    profile=solids(
        dict(box=[10.5, 6.5, 0.8], at=[0, 0, -8.6], colour="#77777a", metal=True),
        dict(box=[7.0, 3.0, 3], r=0.4, at=[0, 0, -9.6], cut=True),
        src="M13",
        tol=0.4,
        base=POWB,
    ),
    look=dict(type="socket", style="security slot"),
    standard="kensington-slot",
    material="steel plate behind the wall (est)",
    colour="#77777a",
    finish="bright metal in the dark",
    refs=[("M13", "slot and frame"), ("REAR", "straight")],
    build=["Slot through the wall, steel plate behind it."],
)
P.put("lock_slot", "rear.lock", (r(123.11), r(26.75)), "rear", "Security slot", **RF, manual_ref="security slot")
cross = [dict(box=[3.1, 0.75, 3], at=[0, 0, 0.9], cut=True), dict(box=[0.75, 3.1, 3], at=[0, 0, 0.9], cut=True)]
P.part(
    "screw_rear",
    "Black cross-head screw of the rear wall",
    "screw",
    dict(dia=r(5.5), protrude=est(1.9, "round head", 0.4)),
    profile=solids(
        dict(rz=[[0, -3], [1.5, -3], [1.5, 0], [2.75, 0], [2.7, 0.7], [2.1, 1.5], [1.0, 1.85], [0, 1.9]]),
        *cross,
        src="M13",
        tol=0.3,
        base=POWB,
    ),
    look=dict(type="screw", style="cross"),
    material="steel, black",
    colour="#1c1c1e",
    finish="black zinc, a little shiny",
    maker_part="BBZ30P060FTB",
    refs=[("M13", "circles and crosses"), ("REAR", "straight"), ("SV2", "screw 25")],
    build=["Round head with a cross."],
    detail=["Four sit in shallow round wells of 6.8 mm; three small white triangles point at those that open the unit."],
)
for k, (x, z, d) in enumerate(
    (
        (242.6, 62.0, 1.2),
        (143.0, 62.0, 1.2),
        (74.7, 62.0, 1.2),
        (63.4, 58.0, 1.2),
        (199.8, 42.15, 0),
        (214.7, 35.5, 0),
        (80.0, 50.2, 0.8),
    )
):
    P.place("screw_rear", f"rear.screw_{k + 1}", r(x), 5.5 + d, r(z), face="rear", parent="body.lower")


# ==== printing ============================================================================================================
def tx(t, x0, y0, x1, y1, **k):
    P.text(t, [m(x0), m(round(y0 - Y0, 2)), m(x1), m(round(y1 - Y0, 2))], src="M11", **dict(dict(color=LEG), **k))


def sign(name, ids, src="M11", d=T, face=None, **k):
    S = [d[i] for i in ids.split()]
    box = [min(float(s.x0) for s in S), min(float(s.y0) for s in S), max(float(s.x1) for s in S), max(float(s.y1) for s in S)]
    P.print(
        "printed_icon",
        box,
        src,
        icon=name,
        outlines=[
            [
                [round(float(a), 2), round(float(b), 2)]
                for a, b in (s.d.get("pts") or [[s.x0, s.y0], [s.x1, s.y0], [s.x1, s.y1], [s.x0, s.y1]])
            ]
            for s in S
        ],
        **dict(dict(color=LEG), **k),
        **(dict(face=face) if face else {}),
    )


S = dict(on="screen")
tx("5 V ⎓ 1 A", 43.2, 26.2, 56.5, 28.5, **S)
tx("USB", 46, 59.5, 53, 62.2, **S)
tx("STOP", 44.8, 62.7, 54.2, 65.7, **S)
tx("MP3/AAC/WAV/AIFF", 29.5, 105, 64, 108.3, **S)
tx("STANDBY", 245.5, 26, 258.8, 28.6, **S)
tx("BACK", 245.4, 35.3, 253.5, 38, **S)
tx("TAG TRACK", 257.5, 34, 271.8, 36.4, **S)
tx("/ REMOVE", 258.5, 36.6, 271, 39, **S)
tx("MULTI PLAYER", 245, 98.8, 270.7, 101.8, **S)
tx("XDJ-1000", 243.5, 103.5, 272, 108.5, **S)
P.brand([30.1, 97.5 - Y0, 63.3, 103 - Y0], "M11", "software name and its six-sided sign", on="screen")
for n, i in (
    ("usb", "F1620"),
    ("power", "F1622 F1623"),
    ("push power key", "F1621"),
    ("return arrow", "F1580"),
    ("line from the slot to USB", "F1637 F1510"),
):
    sign(n, i, **S)
oval = [
    [
        round(247.46 + sg * 2.7 + 4.5 * math.cos(math.radians(t + (0 if sg > 0 else 180))), 2),
        round(45.0 - Y0 + 4.5 * math.sin(math.radians(t + (0 if sg > 0 else 180))), 2),
    ]
    for sg in (1, -1)
    for t in range(-90, 91, 15)
]
P.print(
    "printed_path",
    [240.06, 45.0 - Y0 - 4.7, 254.86, 45.0 - Y0 + 4.7],
    "M11",
    points=oval + oval[:1],
    line_mm=0.45,
    color=LEG,
    on="screen",
)
tx("• IN / — 4BEAT", 11, 130.1, 34, 133.1)
tx("OUT", 45, 130.1, 52.4, 133.1)
tx("RELOOP/EXIT", 67.7, 130.1, 91.3, 133.1)
tx("LOOP", 59.4, 136.6, 69, 139.7)
sign("line between IN and OUT", "F1206")
sign("line between OUT and RELOOP", "F1207")
sign("white box", "F1285")
sign("white box", "F1276")
b1, b2 = T["F1285"], T["F1276"]
for s, t in ((b1, "IN ADJUST"), (b2, "OUT ADJUST")):
    P.text(
        t, [m(float(s.x0) + 0.9), m(float(s.y0) + 0.55), m(float(s.x1) - 0.9), m(float(s.y1) - 0.55)], src="M11", color="#141415"
    )
tx("TOUCH / RELEASE", 269.5, 130.3, 294.8, 133)
tx("VINYL SPEED ADJUST", 228.2, 141.7, 265.6, 144.7)
sign("scale ticks", " ".join(f"F{k}" for k in range(1234, 1245)))
sign("slow and quick stop signs", " ".join(f"F{k}" for k in range(1333, 1339)))
tx("DIRECTION", 13.7, 176.8, 32.5, 179.8)
tx("JOG MODE", 246.2, 168.7, 265.3, 171.8)
tx("TEMPO", 276.2, 184.7, 288.9, 187.7)
tx("±6/±10/±16/WIDE", 270.2, 188.9, 295.2, 191.4)
tx("MASTER TEMPO", 268.5, 208.7, 296.6, 211.9)
tx("TRACK SEARCH", 9.6, 223.5, 37, 226.5)
tx("SEARCH", 16, 249, 30.5, 252)
tx("PLAY/PAUSE", 12, 324, 34.8, 327)
tx("REV", 18.3, 188.4, 27.9, 190.9, level=0.62, color="#5a0f18")
tx("VINYL", 277.8, 168.9, 287.8, 171.4, level=0.62, color="#0c1c52")
tx("CUE", 18.8, 299, 27.5, 302.6, level=1.5, color="#ff8a1c")
sign("play and pause", "F440 F441 F442 F443", level=1.5, color="#8be81e", text="play/pause")
for n, i in (
    ("next track", "F1200 F1201 F1202"),
    ("previous track", "F1203 F1204 F1205"),
    ("fast forward", "F1196 F1197"),
    ("rewind", "F1198 F1199"),
):
    sign(n, i, level=1.5, color="#e6e6e6")
G = dict(on="grain")
tx("REV", 67.2, 339.3, 74.2, 342.3, **G)
tx("FWD", 231, 339.3, 239, 342.4, **G)
sign("minus", "F1362", **G)
sign("plus", "F1364", **G)
sign("arrow round the wheel, backward", "F1187", **G)
sign("arrow round the wheel, forward", "F1186", **G)
P.brand([126.8, 361 - Y0, 178.9, 368.6 - Y0], "M11", "maker name in front of the wheel", on="grain")
tick = lambda a, b, y, w: dict(points=[[a, y], [b, y]], line_mm=w)
for k in range(51):
    y = round(225.59 + 2 * k, 2)
    big = k % 5 == 0
    w = 0.4 if big else 0.2
    for a, b in (((273.52, 281.52), (283.52, 291.52)) if big else ((274.52, 281.52), (283.52, 290.52))):
        P.print("printed_line", [a, y - w / 2, b, y + w / 2], "M11", color="#e8e8e8", level=-0.78, **tick(a, b, y, w))
P.print(
    "printed_dots",
    [268.37, 227.29, 268.97, 323.89],
    "M11",
    points=[[268.67, round(227.59 + 2 * k, 2)] for k in range(49) if k != 24],
    dot_mm=0.6,
    color=LEG,
)
P.text("0", [267.8, 274.1, 269.6, 277.1], src="M11", color=LEG)
P.print("printed_line", [267.6, 225.4, 269.8, 225.8], "M11", points=[[267.6, 225.59], [269.8, 225.59]], line_mm=0.4, color=LEG)
P.print(
    "printed_lines",
    [267.6, 324.5, 269.8, 326.7],
    "M11",
    points=[[267.6, 325.59, 269.8, 325.59], [268.67, 324.5, 268.67, 326.7]],
    line_mm=0.4,
    color=LEG,
)
tx("TEMPO", 276.2, 353, 289, 355.8, level=-0.78, color="#e8e8e8")
RR = dict(face="rear", color="#cfcfcf")


def rt(t, x0, z0, x1, z1):
    P.text(t, [r(x0), r(z0), r(x1), r(z1)], src="M13", face_y=5.5, **RR)


def rframe(x0, z0, x1, z1, w=0.4, rr=1.0):
    P.print("printed_frame", [x0, z0, x1, z1], "M13", line_mm=w, corner_r=rr, face_y=5.5, **RR)


rframe(184.3, 38.7, 227.3, 60.2)
rframe(140.5, 26.07, 165.8, 55.93)
rframe(67.72, 26.07, 92.98, 55.93)
rframe(104.86, 19.37, 130.91, 34.12)
rframe(96.5, 37.4, 137.5, 55.9)
P.print("printed_line", [214.8, 38.7, 215.2, 57.0], "M13", points=[[215, 38.7], [215, 57]], line_mm=0.4, face_y=5.5, **RR)
P.print("printed_line", [184.3, 56.8, 227.3, 57.2], "M13", points=[[184.3, 57], [227.3, 57]], line_mm=0.4, face_y=5.5, **RR)

for x0, x1, z0, z1 in (
    (184.3, 214.6, 57.2, 60.2),
    (215.4, 227.3, 57.2, 60.2),
    (140.5, 165.8, 26.07, 32.85),
    (67.72, 92.98, 26.07, 32.85),
):
    P.print("printed_fill", [x0, z0, x1, z1], "M13", corner_r=1.0, face_y=5.5, **RR)
DK = dict(color="#1a1a1b")


def rd(t, x0, z0, x1, z1):
    P.text(t, [r(x0), r(z0), r(x1), r(z1)], src="M13", face="rear", face_y=5.5, **DK)


rd("CONTROL", 215.1, 57.5, 226.5, 59.5)
rd("AUDIO OUT", 194.8, 57.5, 206.4, 59.5)
rd("LINK", 149.3, 28.5, 156.6, 30.9)
rd("USB", 73.2, 28.5, 79.6, 30.9)
rt("R", 212.5, 40.1, 214.0, 42.1)
rt("L", 185.6, 40.1, 186.8, 42.1)
rt("AC IN", 225.7, 22.6, 234.8, 25.1)
rt("XDJ-1000", 108.0, 45.9, 125.5, 49.3)
P.brand([104.5, 50.6, 128.6, 54.5], "M13", "maker name in the name frame", face="rear")
P.brand(
    [98.3, 39.1, 136.0, 43.8],
    "M13",
    "two lines that hold the maker name (designed by ... in Japan, English and French)",
    face="rear",
)
P.brand([94, 91, 211, 105.6], "M13", "large maker name on the rear slope of the housing", face="rear")
sign("notebook", "F544 F546", "M13", R, "rear", color="#1a1a1b", face_y=5.5)
sign("notebook screen", "F529", "M13", R, "rear", color="#cfcfcf", face_y=5.5)
sign("padlock with a K", "F528", "M13", R, "rear", color="#cfcfcf", face_y=5.5)
sign("K in the padlock", "F525 F526", "M13", R, "rear", color="#161617", face_y=5.5)
for x, z in ((148.4, 58.9), (79.9, 58.9), (237.2, 58.9)):
    P.print(
        "printed_icon",
        [x - 1.65, z - 1.15, x + 1.65, z + 1.15],
        "REAR",
        icon="white triangle that points at a screw",
        face="rear",
        face_y=5.5,
        outlines=(
            [[[x + 1.65, z + 0.6], [x - 1.65, z + 1.15], [x + 0.8, z - 1.15]]]
            if x != 237.2
            else [[[x - 1.65, z + 0.6], [x + 1.65, z + 1.15], [x - 0.8, z - 1.15]]]
        ),
        color="#e6e6e6",
    )
P.brand(
    [117.6, 57.5, 241.9, 75], "HERO", "large maker name on the right end wall, y 117.6 to 241.9, letters leaning", face="right"
)
P.brand([122, 57, 243, 74], "HERO4", "large maker name on the left end wall", face="left")

# ==== spare parts, proof, words ===========================================================================================
SP = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/"
SH = "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-ddj-xdj-controller-spare-parts/"
for part, no, u, t in (
    (
        ["key_cue", "key_play"],
        "DAC3004",
        "371585/114010/play-pause-cue-button-set-pioneer-xdj-1000-2__90636.1556868518.jpg",
        "CUE and PLAY/PAUSE keys",
    ),
    (
        "jog_ring",
        "DNK4068",
        "372692/114228/jog-wheel-outer-ring-pioneer-2__78803.1556868616.jpg",
        "outer ring of the wheel with its hollows",
    ),
    ("jog_window", "DAH2609", "371779/114048/jog-panel-3__79491.1556868534.jpg", "clear jog panel"),
    ("knob_vinyl", "DAA1303", "371150/113891/knob-18__57829.1556868473.jpg", "ribbed knob with a white line"),
    ("tempo_cap", "DNK5981", "372961/115059/DNK5981__10393.1567190189.jpg", "slider cap"),
    ("tempo_sheet", "DAH2404", "371760/114038/slide-sheet-1c-dah2404-2__28456.1556868531.jpg", "printed sheet with its slot"),
    ("lcd", "DSX1128", "373110/114358/touch-screen-2__22735.1556868665.jpg", "touch panel with its cable"),
    ("screw_rear", "BBZ30P060FTB", "370997/113837/screw-42__59088.1556868453.jpg", "black screw"),
):
    P.spare(part, no, SP + u, SH, t)


def load(p, d):
    if not os.path.exists(p):
        return d
    with open(p) as f:
        return json.load(f)


FL = "work/flat.json"
if os.path.exists(f"{P.raw}/{FL}"):
    P.flat_file("FLAT", FL, note=load(f"{P.raw}/work/flat-note.json", {}).get("note", ""))
for k, n in (
    (
        "hero",
        "marks are the words printed on deck and screen housing, found in the render by matching the letters of the manual drawing (own script), solved by camera.py points; five-fold cross test 0.12 mm over 36 marks",
    ),
    (
        "hero4",
        "as HERO; the picture is cropped, so leaving a mark out moves the lens centre: camera.py says 1.18 mm for that, the five-fold cross test of the own script gives 0.17 mm over 37 marks",
    ),
):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(k.upper(), f"work/cam-{k}.json", note=n)
P.gaps = [
    "Underside of this very unit: no photo found. The XDJ-1000MK2 was photographed from below; its feet, arcs and floor were used as a hint only (tag est). Labels, vents and screws of the underside are not measured.",
    "End walls straight from the side: no straight picture. Their lower edge was read on two solved angled renders.",
    "Depth of the rear socket wall behind the rear edge (5.5 mm) comes from the perspective of the rear render, 1.5 mm uncertain.",
    "How far the power key stands out: seen from the front only.",
    "Depth of the sunk tempo sheet, of the browse dish and of the finger hollows: estimated from shading.",
    "Number of ribs on the browse knob and on the VINYL SPEED knob: counted on small pictures.",
    "Inside of the unit: exploded views only, not to scale.",
    "Colours are read from renders and photos in room light, not measured.",
    "No left picture and no right picture straight from the side was found (maker, shops, used units searched).",
    "Two offers with real pictures: marktplaats m2478013144 and m2472349986; the site gave one picture each, both from above.",
]
P.brief = dict(
    summary="A flat black table-top player for one deck: 206 mm jog wheel with a round display, a 7-inch touch screen in a gloss housing that leans 13 degrees, large spun-metal CUE and PLAY keys, a long tempo slider and four big round feet with silver rings.",
    start_from="XDJ-RR shares the family of wells, small round keys and the leaning gloss housing; the slider cap DNK5981 belongs to the larger players of the maker.",
    new_shapes=[
        "Screen housing that hangs over the rear wall, its sides leaning in by 30 degrees.",
        "Jog wheel with a 45 degree rim, 24 hollows and slanting rows of three bumps.",
        "End walls with a stepped lower edge and front corners cut at 45 degrees.",
        "Round foot with a silver ring.",
    ],
)
P.play = [
    "PLAY/PAUSE starts and stops, CUE sets and returns to the cue point.",
    "Jog wheel: touch the top plate in VINYL mode to scratch, turn the rim to bend the pitch.",
    "Touch display: browse, waveform, quantize, sync, hot cues and loops.",
    "USB STOP must be held before the stick is pulled out.",
    "Browse knob: turn to move, press to load.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
