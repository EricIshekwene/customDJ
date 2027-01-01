"""Reloop Beatmix 2 MK2 packet. Run: /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder, see sources.json)
All plan numbers were read on the maker's straight-on top picture laid flat (8 px per mm), scaled on the published width of 492 mm;
heights come from the maker's three angled pictures solved together with it. The real unit photographed from above (bonedo) has all prints
in the same places within 0.2 mm (median), after its lens bend was taken out."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "reloop-beatmix-2-mk2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MK = "https://www.reloop.com/reloop-beatmix-2-mk2"
QSG = "manual/Reloop-QSG_Beatmix_2_V1.2_web.pdf"
P.source(
    "SPEC",
    "page/reloop_reloop-beatmix-2-mk2.html",
    title="Maker's page: size 492 x 317 x 35 mm, weight 2.50 kg, features",
    kind="page",
)
P.source("TP", "reloop_234968_Reloop_TP.jpg", title="Maker picture, straight from above, 2953 px", tag="photo", tol=0.3)
P.source("PP", "reloop_234968_Reloop_PP.jpg", title="Maker picture, three-quarter view, 2953 px")
P.source("FR", "reloop_234968_Reloop_FR.jpg", title="Maker picture, high front view, 2953 px")
P.source("BA", "reloop_234968_Reloop_BA.jpg", title="Maker picture, high rear view, 2953 px")
P.source("AB1", "reloop_234968_Reloop_AB1.jpg", title="Maker picture, steep angle, 2953 px")
P.source("Q5", QSG, page=5, title="Quick start guide p.5: front and rear panel")
P.source("Q3", QSG, page=3, title="Quick start guide p.3: transport, effects, jog wheel")
P.source("Q4", QSG, page=4, title="Quick start guide p.4: pads")
P.source("Q2", QSG, page=2, title="Quick start guide p.2: mixer")
P.source(
    "RTOP",
    "bonedo_04_Reloop_Beatmix_2_MK2_Totale_von_oben.jpg",
    title="Review photo of a real unit, straight from above, 1260 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "RFRONT",
    "bonedo_05_Reloop_Beatmix_2_MK2_Frontal_Anschluesse.jpg",
    title="Review photo of a real unit, straight front at desk level, 1260 px",
    tag="photo",
    tol=0.6,
)
P.source(
    "RREAR",
    "bonedo_10_Reloop_Beatmix_2_MK2_Closeup_Anschluesse_oben.jpg",
    title="Review photo, rear sockets and mixer knobs close up",
)
P.source(
    "RFP",
    "bonedo_11_Reloop_Beatmix_2_MK2_Closeup_Anschluesse_unten.jpg",
    title="Review photo, front sockets, faders and crossfader close up",
)
P.source(
    "RPLAY", "bonedo_09_Reloop_Beatmix_2_MK2_Closeup_Play_Cue.jpg", title="Review photo, right deck: pads, keys, pitch fader"
)
P.source("RFX", "bonedo_07_Reloop_Beatmix_2_MK2_Closeup_FX_potis_Jogwheel.jpg", title="Review photo, effect knobs and jog wheel")
P.source("REQ", "bonedo_06_Reloop_Beatmix_2_MK2_Closeup_EQ.jpg", title="Review photo, mixer knobs close up")
P.source("RX", "bonedo_08_Reloop_Beatmix_2_MK2_Closeup_Cross.jpg", title="Review photo, crossfader close up")
P.source(
    "FADERSHOP",
    url="https://www.fullcompass.com/prod/531939-reloop-225693-crossfader-for-beatmix",
    title="Spare part 225693, crossfader for Beatmix (page refused, link only)",
    kind="page",
)

# picture places -> plan of the case: its middle line lies at 246.2 in the picture and its rear edge at -0.35
X = lambda x: round(x - 0.2, 2)
Y = lambda y: round(y + 0.35, 2)
px = lambda v, what, tol=0.3, src="TP": photo(v, src, what, tol)
W, D, H = (
    pub(492, "SPEC"),
    photo(313.0, "RTOP+TP", "case without sockets: front to rear edge against the published width", 1.0),
    pub(35, "SPEC", "taken as desk to top face; the knobs stand above it"),
)
BELLY = photo(
    31.1, "RFRONT+FR", "top face to the flat underside, camera of the straight front photo solved on caps and knobs", 1.0
)
FOOT = est(3.9, "published height less the measured body (31.1); no picture shows a foot", 2.0)
w, d, h, b = float(W), float(D), float(H), float(BELLY)

P.identity = dict(
    brand="Reloop",
    model="Beatmix 2 MK2",
    maker="Reloop (Global Distribution GmbH)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=est(2015, "our list says 2015; the maker's page gives no year", 1),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(29, "RTOP", "the corner is a long soft curve; 29 is the circle that meets it at 45 degrees", 2),
    published=dict(
        width_mm=W,
        depth_mm=pub(317, "SPEC", "about 4 mm more than the case itself"),
        height_mm=pub(35, "SPEC"),
        weight_kg=pub(2.5, "SPEC", "net"),
    ),
    measured=dict(body_bottom_above_desk_mm=FOOT, top_face_to_underside_mm=BELLY),
    feet=dict(
        count=4,
        dia_mm=est(12, "usual glued foot; not seen", 5),
        centres_mm=[[110, 45], [382, 45], [110, 268], [382, 268]],
        note="NOT SEEN in any picture: count, size and places are a guess",
    ),
    engine=dict(
        body_color="#232326",
        face_color="#232326",
        top_color="#212123",
        legend_color="#8b8e91",
        legend_dim_color="#6d7073",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(part="top plate", material="ABS (est)", finish="matt, very fine grain", color="#212123", src="RTOP"),
    dict(part="case shell", material="ABS (est)", finish="matt", color="#232326", src="RFRONT"),
    dict(part="jog plate", material="spun metal", finish="circular hairlines with bright fans", color="#d6d6d6", src="RFX"),
]
P.specs = dict(
    power="USB bus",
    weight_kg=2.5,
    jog="touch sensitive, metal top",
    pads="16, multi-colour",
    software="Serato DJ Lite",
    pitch="14 bit",
)
P.io = [
    dict(panel="rear", what="MASTER out, RCA pair, unbalanced", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="front", what="MIC in, 6.3 mm jack", count=1),
    dict(panel="front", what="Headphones, 3.5 mm jack", count=1),
    dict(panel="front", what="Headphones, 6.3 mm jack", count=1),
]
P.check(
    "case width on the photo of a real unit, scale taken from 87 printed marks shared with the maker's picture",
    490.2,
    492,
    "RTOP",
    0.5,
)
P.check(
    "case depth on the same photo, set to a width of 492 (published depth is about 4 mm more: it must count something that stands out)",
    312.9,
    317,
    "RTOP",
    1.5,
)
P.check("distance of the two long divider lines, real unit against the maker's picture", 105.51, 105.5, "RTOP", 0.5)


# ---- the case ------------------------------------------------------------------------------------------------------------
def outline(top, side, front):
    """plan of one quarter (x from the end, y from the rear edge), mirrored left to right; x, y from the middle of the case"""
    left = [(x, y) for x, y in top + side + front]
    pts = left + [(w - x, y) for x, y in left[::-1]]
    return [[round(x - w / 2, 2), round(y - d / 2, 2)] for x, y in pts]


REAR = [
    (5.0, 12.9),
    (6.7, 10.2),
    (10, 6.9),
    (15, 4.05),
    (20, 2.4),
    (25, 1.4),
    (30, 0.7),
    (40, 0.25),
    (60, 0),
]  # read right to left below
CORNER_R = [(0, 60), (0.1, 40), (0.6, 30), (1.3, 25), (2.2, 20), (3.7, 15)] + REAR
CORNER_F = [
    (60, d),
    (40, d - 0.1),
    (30, d - 0.8),
    (20, d - 2.35),
    (15, d - 4.0),
    (10, d - 7.0),
    (8.6, d - 8.2),
    (4.8, d - 12.9),
    (2.6, d - 17.9),
    (1.6, d - 22.9),
    (1.0, d - 27.9),
    (0.5, d - 37.9),
    (0.1, d - 50),
]


def ring(steps):
    """clockwise: left end from the front corner up to the rear corner, along the rear edge to the middle"""
    side = [(1.95, 242.6), (1.95, 71)] if steps else []
    rear = [(106.3, -0.05), (110.8, 1.75), (165.6, 1.7), (168, 0.75)] if steps else []
    front = [(157.5, d - 1.0), (156, d - 1.95), (111, d - 1.95), (106.5, d - 0.1)] if steps else []
    left = front + CORNER_F + ([(0.1, 245)] if steps else []) + side + ([(0.05, 68.6)] if steps else []) + CORNER_R + rear
    pts = left + [(w - x, y) for x, y in left[::-1]]
    return [[round(x - w / 2, 2), round(y - d / 2, 2)] for x, y in pts]


grow = lambda pts, e: [[round(x * (1 - 2 * e / w), 2), round(y * (1 - 2 * e / d), 2)] for x, y in pts]
PLAN, FULL = ring(True), ring(False)
SEAM = grow(FULL, 3.55)
T0 = 2.0  # thickness of the top plate
ENDS = [
    (0, 1.2),
    (5.7, 8.5),
    (9.7, 16.3),
    (17.8, 23.9),
    (25.9, 28.2),
    (34, 30.5),
    (45, b),
]  # run inward, depth below the top face
FRONT = [
    (0, 1.5),
    (1.2, 8),
    (3.2, 13.5),
    (6.8, 18),
    (10.8, 22),
    (15, 26.2),
    (18.2, 29.2),
    (20.5, b),
]  # touches the lower edge seen by two solved cameras (21 and 45 degrees)
REARW = [(0, 1.5), (1.2, 8), (3.2, 13.5), (6.8, 18), (10.8, 22), (15, 26.2), (19.2, 29.4), (23, b)]


def fine(t, n=4):
    """a smooth run through the same points (Catmull-Rom)"""
    o = []
    for i in range(len(t) - 1):
        p0, p1, p2, p3 = t[max(i - 1, 0)], t[i], t[i + 1], t[min(i + 2, len(t) - 1)]
        for k in range(n):
            u = k / n
            o.append(
                tuple(
                    round(
                        0.5
                        * (
                            2 * p1[j]
                            + (p2[j] - p0[j]) * u
                            + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * u**2
                            + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * u**3
                        ),
                        2,
                    )
                    for j in (0, 1)
                )
            )
    return o + [t[-1]]


def bowl(runs, half, e=0.0, other=None):
    """outline of a cross-section, heights from the underside; other = the run of the far wall when it differs"""
    one = lambda t: [[round(half - e - max(q, 0), 2), round(b - z, 2)] for q, z in fine(t)][::-1]
    return [[-x, z] for x, z in one(other or runs)[::-1]] + one(runs)


def corner(e=0.0):
    """rounds the four corners all the way down: an oversized box with radius 120 whose sides lean in, so that every level keeps a corner of about 29 mm radius"""
    run = lambda t, z: next(
        (a[0] + (b_[0] - a[0]) * (z - a[1]) / (b_[1] - a[1]) for a, b_ in zip(fine(t), fine(t)[1:]) if a[1] <= z <= b_[1]), 0.0
    )
    lv = [T0] + [v for v in range(4, 31, 2)] + [b]
    ins = [
        [round((run(ENDS, z) + run(FRONT, z) + 2 * e + 15.5 + 60 - 70.3) / 1.414, 2), round(b - z, 2)]
        for z in lv[::-1]
        if z >= T0
    ]
    return dict(inset=ins, w=w + 60, d=d + 60, r=120)


OUTER = [
    (106, 0),
    (106.2, 1.1),
    (108.1, 4.1),
    (112, 8.5),
    (116.4, 12.8),
    (120.7, 17.1),
    (125.5, 21),
    (131.4, 24.5),
    (137.5, 27.2),
    (144.6, 29.5),
    (153, 30.5),
    (163.6, 31),
]
INNER = [
    (110.4, 0),
    (110.6, 1.6),
    (112, 3.9),
    (115, 7.7),
    (119.4, 11.8),
    (123.8, 15.1),
    (128.7, 19),
    (134.6, 22.7),
    (140.7, 25.3),
    (146.8, 26.9),
    (155.7, 28.1),
    (166.3, 28.8),
    (174.2, 29.1),
]  # both borders of the slanted band on the front wall: [x, depth below the top face]


def zone(k):
    """k = 0 outer border of the band, 1 inner border, 0.5 half way between them"""
    run = lambda t, z: next(
        (p[0] + (q[0] - p[0]) * (z - p[1]) / (q[1] - p[1]) for p, q in zip(t, t[1:]) if p[1] <= z <= q[1]), t[-1][0]
    )
    t = [(run(OUTER, z) * (1 - k) + run(INNER, z) * k, z) for z in (0, 2, 4, 6, 8.5, 11, 13.5, 16, 18.5, 21, 23, 25, 27, 28.5)]
    return [[round(x, 2), round(b - z, 2)] for x, z in [(t[0][0], -5)] + t + [(178, 29.6), (220, 29.8), (220, -5)]]


REND = [
    (68.6, 0),
    (71, 0.6),
    (82, 2),
    (92, 3.8),
    (103, 5.5),
    (118, 8.5),
    (135, 13),
    (155, 18.5),
    (175, 23),
    (195, 26),
]  # rear border of the set-in field on the ends [y, depth]: read down to 5.5 mm on PP and seen on AB1, estimated below
FEND = [(217, 23), (226, 18), (237, 10), (240, 6), (245, 0)]  # front border, steep: estimated below the rim


def endzone(k):
    t = (
        [(68.6, -5)]
        + [(y + 12 * k * min(1, z / 6), z) for y, z in REND]
        + [(y - 5 * k + 2.5, z) for y, z in FEND]
        + [(247.5 - 5 * k, -5)]
    )
    return [[round(y, 2), round(b - z, 2)] for y, z in t]


def cuts(k):
    """takes the set-in fields away along a border of the slanted band; two half steps stand for the band, which is really one smooth slope"""
    t = [
        dict(pts=[[round(s * (x - 246.2), 2), z] for x, z in zone(k)], d=60, at=[0, f * d / 2, 0], cut=True)
        for s in (1, -1)
        for f in (1, -1)
    ]
    return t + [
        dict(side=[[round(y - d / 2, 2), z] for y, z in endzone(k)], w=60, at=[s * w / 2, 0, 0], cut=True) for s in (1, -1)
    ]


def shell(e):
    return dict(
        xy=grow(FULL, e) if e else FULL,
        h=b - T0,
        within=[dict(pts=bowl(ENDS, w / 2, e), d=d + 2), dict(side=bowl(FRONT, d / 2, e, REARW), w=w + 2), corner(e)],
    )


TRAP = [
    (157, 0),
    (162.3, 7.3),
    (166.7, 12),
    (173.3, 19.7),
    (176.7, 23),
    (180, 25.1),
    (185.3, 28.3),
    (190, 29.9),
    (194, 30.7),
    (198, b),
]
trap = [[round(x - 246.2, 2), round(b - max(z, T0), 2)] for x, z in TRAP]
trap = trap + [[-x, z] for x, z in trap[::-1]]
WELLS = [(121.1, 299.1), (370.9, 299.1), (24.8, 289.0), (467.2, 289.0), (132.3, 14.5), (359.7, 14.5)]
wells = [
    dict(cyl=[9.2, round(b - roof + 1, 2)], at=[round(x - w / 2, 2), round(y - d / 2, 2), -1], cut=True)
    for (x, y), roof in zip(WELLS, (19.3, 19.3, 23.6, 23.6, 26.5, 26.5))
]
P.part(
    "case_shell",
    "Case shell with the rim, one bowl",
    "chassis",
    dict(w=W, d=D, h=BELLY),
    dims=dict(
        rim_w=photo(3.55, "TP+RTOP", "outer edge to the seam of the top plate", 0.4),
        end_step=photo(1.95, "RTOP+TP", "the ends are set in between y 70 and 244", 0.2),
        end_band_y_at_5_5_deep=photo(
            103, "PP+AB1", "rear border of the set-in field on the right end; left end taken as its mirror", 4
        ),
        rear_front_step=photo(1.85, "RTOP+TP", "the long walls are set in between x 111 and 157", 0.3),
        centre_panel_set_back=photo(1.1, "RTOP", "front centre panel against the outer edge", 0.4),
        pocket_depth=est(T0, "as deep as the top plate is thick", 0.7),
        screw_well_dia=photo(9.2, "FR+RFRONT", "wide 9.2 on the solved picture, 8.6 on the review photo", 0.6),
        screw_well_roof_below_top=photo(19.3, "RFRONT", "flat upper end of the notch", 1.0),
        belly_run_ends=photo(34, "RFRONT", "outline of the unit from the front: the ends sweep in", 1.5),
        belly_run_front=photo(20.5, "FR+PP", "lower edge seen by two solved cameras at 21 and 45 degrees", 2),
        belly_run_rear=photo(23, "BA", "lower edge seen by the solved camera", 2.5),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#232326",
    finish="matt",
    profile=dict(
        what="plan outline with the stepped edges, bowl from the front outline and an end outline; a smaller bowl fills the set-in fields; flat trapezoid panels front and rear; heights from the underside",
        c="photo",
        src="RFRONT+RTOP+FR+BA",
        tol=1.0,
        solids=[shell(0)]
        + cuts(0)
        + [shell(0.95)]
        + cuts(0.6)
        + [
            shell(1.95),
            dict(
                pts=trap,
                d=310.2,
                at=[0.2, 0, 0],
                within=dict(
                    side=[
                        [-155.1, b - T0],
                        [155.1, b - T0],
                        [155.1, 4],
                        [154.6, 2],
                        [153.1, 0.5],
                        [151.1, 0],
                        [-151.1, 0],
                        [-153.1, 0.5],
                        [-154.6, 2],
                        [-155.1, 4],
                    ],
                    w=300,
                ),
            ),
        ]
        + wells
        + [
            dict(xy=PLAN, holes=[SEAM], h=1.1, at=[0, 0, b - T0]),
            dict(xy=grow(PLAN, 0.5), holes=[SEAM], h=0.5, at=[0, 0, b - T0 + 1.1]),
            dict(xy=grow(PLAN, 1.1), holes=[SEAM], h=0.3, at=[0, 0, b - T0 + 1.6]),
        ],
    ),
    detail=[
        "Bowl: the ends sweep in 34 mm and the long walls 20 to 23 mm down to a flat underside.",
        "Seen from above every edge is stepped: the four corner fields stand out, the fields between them are set in 2 mm, the front and rear middle panels are set in 1 mm.",
        "The step runs down the walls as a slanted band about 4 mm wide (one smooth slope, no groove) that curves toward the middle and dies out at the underside; its outer border runs through x 106 / 116 / 131 / 153 at 1 / 13 / 24.5 / 30.5 mm below the top face, its inner border through x 111 / 119 / 135 / 156 at 2 / 12 / 23 / 28 mm.",
        "Front and rear middle: flat upright trapezoid panels, 178 mm wide at the top and about 96 mm at the bottom, with all sockets.",
        "On the ends the rear border of the set-in field is much flatter: under the rim it starts at y 71 and lies only 2 mm deep at y 82 and 5.5 mm deep at y 103, so the full wall runs on as a thin wedge under the set-in rim. The front border (y 244) drops steeply.",
        "Round screw wells open into the front wall (x 121 and 371), at both front corners and at the rear edge.",
    ],
    refs=[
        ("RFRONT", "outline from the front, crease lines, screw wells"),
        ("RTOP", "stepped plan outline"),
        ("FR", "front wall and trapezoid panel"),
        ("BA", "rear wall"),
        ("PP", "right end and front left wall"),
    ],
    build=[
        "Start from the plan outline; sweep the end and front curves inward to the flat underside.",
        "Set the fields between the corners 2 mm in and blend them with the slanted band.",
        "Add the two upright trapezoid panels.",
        "Let the top plate in between the rim.",
    ],
    unknown=[
        "the underside (no picture)",
        "the set-in fields of the ends below 5.5 mm depth (one angled picture shows only their upper edge)",
        "whether the bottom is a plate of its own",
        "exact curve of the front and rear walls",
    ],
)
P.part(
    "top_cover",
    "Top cover plate",
    "plate",
    dict(
        w=photo(484.9, "TP+RTOP", "seam to seam", 0.6),
        d=photo(305.9, "TP+RTOP", "seam to seam", 0.8),
        h=est(T0, "usual wall of a moulded cover", 0.7),
    ),
    dims=dict(corner_r=photo(26, "RTOP", "inner line of the corner", 2)),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#212123",
    finish="matt, fine grain",
    detail=["One flat plate, no steps; only a thin groove separates it from the rim."],
    refs=[("TP", "every opening and print"), ("RTOP", "the same on a real unit"), ("PP", "groove and rim")],
    build=["Flat plate with soft corners.", "Cut one opening for every control from assembly.json."],
    unknown=["true thickness"],
)
P.part(
    "foot",
    "Rubber foot (guess)",
    "foot",
    dict(dia=est(12, "usual glued foot; not seen", 5), h=FOOT),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#0d0d0d",
    finish="matt",
    refs=[
        ("SPEC", "published height 35 mm leaves 3.9 mm below the measured body"),
        ("RFRONT", "underside cut out of the photo: no foot visible"),
    ],
    build=["Low rubber disc."],
    unknown=["everything but the height that is left"],
)

# ---- controls ------------------------------------------------------------------------------------------------------------
kn = [[0, -2], [6.95, -2], [6.9, 0], [6.6, 13.5], [6.15, 14.6], [0, 14.65]]
flutes = [
    dict(
        cyl=[1.3, 15.6],
        at=[round(7.25 * math.sin(math.radians(a)), 2), round(-7.25 * math.cos(math.radians(a)), 2), -2],
        axis=[-0.022 * math.sin(math.radians(a)), -0.022 * math.cos(math.radians(a)), 1],
        cut=True,
    )
    for a in [11.25 + 22.5 * i for i in range(16)]
]
KD = dict(
    opening_dia=px(17.9, "round hole in the plate, edge fitted on 6 knobs", 0.2),
    top_dia=photo(12.3, "PP+FR+BA", "flat top", 0.5),
    body_dia_top=photo(13.2, "PP+FR", "below the bevel", 0.4),
    bevel_h=photo(1.1, "PP+FR", "light edge", 0.3),
    flute_count=photo(16, "FR+PP", "reflections at the foot, 22 to 24 degrees apart", 1),
    flute_depth=est(0.6, "shallow", 0.3),
    hole_lip=est(0.8, "a light bevel shows inside the hole", 0.5),
)


def knob(id, name, pointer, refs, **kw):
    ptr = (
        [
            dict(box=[1.35, 6.2, 0.35], r=0.6, at=[0, -3.2, 14.45], colour="#f4f4f4"),
            dict(box=[1.2, 0.35, 13.6], at=[0, -6.82, 0], axis=[0, 0.022, 1], colour="#f4f4f4"),
        ]
        if pointer
        else []
    )
    P.part(
        id,
        name,
        "knob" if pointer else "encoder",
        dict(
            dia=photo(13.8, "PP+FR+BA", "width at the plate", 0.3),
            h=photo(14.6, "PP+FR+BA", "flat top above the plate, median of 13 knobs", 0.4),
        ),
        dims=dict(KD, **(dict(pointer_w=photo(1.3, "TP", "white line", 0.2)) if pointer else {})),
        profile=dict(
            solids=[dict(rz=kn)] + flutes + ptr,
            c="photo",
            src="PP+FR+BA",
            tol=0.4,
            base="top face of the plate; the foot stands in the hole",
        ),
        look=dict(
            type="knob",
            style="pointer fluted" if pointer else "encoder fluted",
            cap_color="#29292b",
            body_color="#131315",
            ribs=16,
        ),
        material="plastic",
        colour="#131315",
        finish="satin black, flat matt top",
        motion=(
            dict(kind="rotate", axis="z", range_deg=photo(300, "TP", "first and last dot", 3))
            if pointer
            else dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual", 0.3))
        ),
        mount="push fit on a 6 mm shaft (est)",
        refs=refs,
        build=["Turn the profile.", "Cut 16 shallow flutes; they end in small notches in the light bevel."]
        + (["White line from the middle of the top over the edge and down to the foot."] if pointer else []),
        **kw,
    )


knob(
    "knob",
    "Rotary knob with white line",
    True,
    [("PP", "side"), ("FR", "side and foot"), ("REQ", "close up"), ("RREAR", "nine knobs close up")],
    detail=["The same knob is used for the mixer and the effects."],
    unknown=["shaft"],
)
knob(
    "knob_beats",
    "BEATS encoder knob, no line",
    False,
    [("PP", "side"), ("RFX", "close up"), ("TP", "plan")],
    detail=["Same body as the other knobs; only a fine engraved line on the top, no white."],
    unknown=["detents per turn"],
)
P.part(
    "browse_knob",
    "TRAX encoder, spun metal top",
    "encoder",
    dict(
        dia=photo(23.2, "PP+FR+BA", "side wall", 0.4),
        h=photo(13.7, "PP+FR+BA", "fit of the top edge on three pictures: 13.5, 13.6, 13.9", 0.3),
    ),
    dims=dict(opening_dia=px(26.8, "round hole", 0.3), top_dia=photo(22.0, "PP+FR+BA", "spun top", 0.4)),
    profile=dict(
        solids=[
            dict(rz=[[0, -2], [11.6, -2], [11.6, 13.2], [11.1, 13.6], [0, 13.6]]),
            dict(cyl=[22.0, 0.15], at=[0, 0, 13.55], colour="#6f7073", metal=True),
        ],
        c="photo",
        src="PP+FR+BA",
        tol=0.4,
        base="top face of the plate",
    ),
    look=dict(type="encoder", style="smooth metal_top", cap_color="#6f7073", body_color="#141416"),
    material="plastic with a metal-look top",
    colour="#141416",
    finish="glossy black wall, spun dark metal top",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual", 0.3)),
    refs=[("PP", "side"), ("FR", "side"), ("TP", "plan"), ("RREAR", "wall")],
    build=["Smooth cylinder with a thin bright edge.", "Spun top with dark and light fans."],
    unknown=["detents per turn"],
)

OFF = "Unlit the frame is milky white-grey (about #cfcfd4) and the lettering light grey; the colour comes only from the light."


def key(id, name, kw_, kd, ink, r, refs, light, detail=()):
    P.part(
        id,
        name,
        "button",
        dict(
            w=px(kw_, "outer edge of the frame at the plate"),
            d=px(kd, "outer edge of the frame at the plate"),
            h=photo(1.4, "PP+FR+BA", "top face above the plate: 1.3 to 1.5 on three pictures", 0.3),
        ),
        dims=dict(
            opening_w=px(kw_ + 0.6, "dark gap round the key", 0.3),
            opening_d=px(kd + 0.6, "dark gap round the key", 0.3),
            corner_r=px(r, "corner", 0.5),
            slope_run=photo(1.6, "FR+BA", "how far the sides lean in", 0.3),
            printed_top_w=px(ink[0], "black field"),
            printed_top_d=px(ink[1], "black field"),
        ),
        profile=dict(
            solids=[
                dict(inset=[[0, -1.5], [0, 0.15], [1.45, 1.25], [1.7, 1.4]], w=kw_, d=kd, r=r),
                dict(inset=[[0, 0], [0, 0.05]], w=ink[0], d=ink[1], r=max(0.8, r - 1.7), at=[0, 0, 1.38], colour="#1d1d1f"),
            ],
            c="photo",
            src="PP+FR+BA",
            tol=0.3,
            base="top face of the plate",
        ),
        look=dict(type="button", style="framed", light=light, hole=dict(w=kw_ + 0.6, d=kd + 0.6)),
        material="translucent plastic with a black printed top",
        colour="#cfcfd4 frame, #1d1d1f top",
        finish="satin",
        light=dict(colour=light, where="frame and lettering glow; the printed field stays black"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "switch under the key", 0.3)),
        refs=refs,
        detail=[OFF] + list(detail),
        build=[
            "Low truncated block: all four sides lean in 1.6 mm.",
            "Black field printed on the top, a milky edge stays free all round.",
        ],
        unknown=["how deep the key goes"],
    )


key(
    "key_transport",
    "Transport key (SYNC, CUP, CUE, PLAY)",
    25.1,
    15.0,
    (20.7, 11.3),
    3.0,
    [("TP", "plan"), ("PP", "sides"), ("RPLAY", "real keys, lit and unlit")],
    "#ff5a4a",
    ["Maker pictures: SYNC red, CUP and CUE orange, PLAY green. The review photo shows CUP and CUE red."],
)
key("key_shift", "SHIFT key", 15.8, 11.1, (10.4, 7.0), 2.8, [("TP", "plan"), ("PP", "side"), ("RPLAY", "real key")], "#e8e8f0")
key(
    "key_channel",
    "Load key 1/2 and channel CUE key",
    16.4,
    11.5,
    (11.6, 6.4),
    3.0,
    [("TP", "plan"), ("PP", "sides"), ("RFP", "real keys")],
    "#ff5a4a",
)
key("key_back", "BACK key", 9.8, 10.1, (6.3, 5.9), 2.2, [("TP", "plan"), ("RREAR", "at the edge of the view")], "#dcdce0")
key(
    "key_small",
    "Small square key (PITCH -/+, PAD MODE A/B)",
    10.4,
    10.4,
    (6.1, 6.1),
    2.5,
    [("TP", "plan"), ("PP", "sides"), ("RPLAY", "real keys")],
    "#ff5a4a",
    ["PAD MODE A lights blue, B red; PITCH keys red."],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=px(30.15, "mean of 16"),
        d=px(30.15, "mean of 16"),
        h=photo(2.0, "PP+FR+BA", "the upper edge fits at this height on three pictures", 0.25),
        corner_r=px(2.0, "corner", 0.4),
    ),
    dims=dict(
        opening_w=px(30.7, "dark gap", 0.3),
        opening_d=px(30.7, "dark gap", 0.3),
        side_lean=photo(0.3, "PP+FR", "upper edge against the foot", 0.2),
    ),
    profile=dict(
        inset=[[0, -1.5], [0, 0], [0.25, 1.7], [0.6, 2.0]],
        w=30.15,
        d=30.15,
        r=2.0,
        c="photo",
        src="PP+FR+BA",
        tol=0.25,
        base="top face of the plate",
    ),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#b9d5ee"),
    material="milky translucent rubber",
    colour="#e9edf0",
    finish="matt",
    light=dict(
        colour="any colour; pale blue on the maker's pictures", where="the whole pad glows from inside, brightest in the middle"
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "rubber pad", 0.6)),
    refs=[("TP", "plan"), ("PP", "side"), ("RPLAY", "real pads, lit blue and white"), ("Q4", "what the pads do")],
    detail=["The whole pad is one milky body with dark printed letters, no dark frame."],
    build=["Flat square block with soft corners.", "Glow from inside, a little darker at the edge."],
    unknown=["how deep the pad goes"],
)


def scoop(a):
    s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
    return dict(ball=19.4, at=[round(82.2 * s, 2), round(-82.2 * c, 2), -3.05], cut=True)


P.part(
    "jog_rim",
    "Jog wheel, rim with finger scoops",
    "jog",
    dict(
        dia=photo(152.6, "PP+FR", "lower edge of the wall", 0.8),
        top_dia=photo(142.2, "TP+PP+FR", "upper edge of the wall", 0.8),
        h=photo(6.7, "PP+FR+BA", "upper edge", 0.4),
    ),
    dims=dict(
        opening_dia=photo(156.3, "PP+RTOP", "dark gap: both jogs, 0.25 px spread on the angled picture", 0.5),
        scoop_count=photo(28, "PP+FR", "seven in 63.4 degrees and eleven in 130.1 degrees: pitch 12.7 to 13.0 degrees", 0),
        scoop_pitch_deg=photo(12.86, "PP+FR", "360 / 28", 0.2),
        scoop_w=photo(11.6, "FR", "width at the lower edge", 0.6),
        scoop_top_below_edge=photo(1.7, "FR", "top of the arch below the upper edge", 0.4),
        scoop_depth=est(2.0, "shading only", 1.0),
        first_scoop_deg=photo(180, "FR", "one scoop looks straight at the player on the left deck", 2),
    ),
    profile=dict(
        solids=[dict(rz=[[0, -1.5], [75.6, -1.5], [76.3, 1.7], [71.1, 6.5], [69.2, 6.7], [69.2, 6.2], [0, 6.2]])]
        + [scoop(180 + 360 / 28 * i) for i in range(28)],
        c="photo",
        src="PP+FR+BA",
        tol=0.6,
        base="top face of the plate; the foot stands in the opening",
    ),
    look=dict(type="jog_wheel", style="jog_compact scalloped metal", rim_color="#2a2a2c", scallops=28),
    material="plastic",
    colour="#2a2a2c",
    finish="satin black, fine grain",
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[("FR", "wall with scoops"), ("PP", "wall with scoops"), ("RFX", "close up"), ("TP", "plan"), ("Q3", "what it does")],
    detail=["The wall leans in 5 mm on the way up.", "28 round-topped scoops, wide at the bottom."],
    build=["Turn the profile.", "Cut 28 shallow round scoops.", "Set the metal plate into the top."],
    unknown=["true depth of the scoops", "how far the wheel goes down into the case"],
)
P.part(
    "jog_plate",
    "Jog wheel, spun metal plate with grey edge",
    "jog",
    dict(dia=photo(138.3, "FR+BA+PP", "outer edge of the grey ring", 0.6), h=photo(0.7, "FR", "stands just above the rim", 0.4)),
    dims=dict(plate_dia=photo(135.2, "PP+TP", "bright plate", 0.6), ring_w=photo(1.5, "PP+TP", "grey ring", 0.3)),
    profile=dict(
        solids=[dict(cyl=[138.3, 0.55], colour="#8b8d93", metal=True), dict(cyl=[135.2, 0.7], colour="#d6d6d6", metal=True)],
        c="photo",
        src="PP+FR+BA",
        tol=0.3,
    ),
    look=dict(type="jog_plate"),
    material="aluminium (est)",
    colour="#d6d6d6",
    finish="circular hairlines, bright fans",
    refs=[("TP", "plan"), ("RFX", "close up"), ("FR", "edge")],
    build=["Flat disc with a spun finish and a 1.5 mm matt grey edge ring."],
    unknown=["thickness"],
)
wide = [[-10.4, 1.7], [10.4, 1.7], [9.8, 16.2], [9.2, 17.0], [-9.2, 17.0], [-9.8, 16.2]]
narrow = [[-4.25, 1.7], [4.25, 1.7], [2.9, 16.2], [2.3, 16.8], [1.8, 17.0], [-1.8, 17.0], [-2.3, 16.8], [-2.9, 16.2]]
FC = dict(
    w=photo(20.8, "FR+PP", "at the foot", 0.4),
    d=photo(8.5, "FR+PP", "at the foot", 0.5),
    h=photo(17.0, "FR+PP", "fit of six views of the cap", 0.4),
)
P.part(
    "fader_cap",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(cap=dict(FC, color="#26262a", finish="satin", line=True, line_color="#f4f4f4")),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=photo(1.7, "FR+PP", "gap under the cap", 0.4),
        top_w=photo(19.6, "FR+PP", "at the top", 0.4),
        top_d=photo(5.8, "FR", "below the round edge", 0.5),
        line_across=photo(1.1, "FR", "white line", 0.2),
    ),
    profile=dict(
        solids=[
            dict(pts=wide, d=8.5, within=dict(side=narrow, w=20.8)),
            dict(box=[19.4, 1.1, 0.12], at=[0, 0, 16.95], colour="#f4f4f4"),
            dict(box=[0.14, 1.1, 14.4], at=[10.33, 0, 1.8], axis=[-0.041, 0, 1], colour="#f4f4f4"),
            dict(box=[0.14, 1.1, 14.4], at=[-10.33, 0, 1.8], axis=[0.041, 0, 1], colour="#f4f4f4"),
            dict(box=[2.0, 5.0, 4.0], at=[0, 0, -2], colour="#1a1a1c"),
        ],
        c="photo",
        src="FR+PP",
        tol=0.4,
        base="top face of the plate",
    ),
    material="plastic",
    colour="#26262a",
    finish="satin black, white line over the top and down both narrow sides",
    detail=["Tall wedge; both broad faces carry a faint engraved maker sign: leave it blank."],
    motion=dict(kind="slide", travel_mm=px(44.2, "0 to 10 on the scale")),
    refs=[
        ("FR", "caps from the front"),
        ("PP", "caps at an angle"),
        ("RFP", "real caps close up"),
        ("RX", "crossfader close up"),
    ],
    build=["Block that narrows upward on all sides.", "Round the upper edges.", "White line 1.1 mm wide."],
    unknown=["stem inside the slot"],
)
SAD = [
    [-10.35, 1.7],
    [10.35, 1.7],
    [10.35, 3.6],
    [9.2, 3.5],
    [7.2, 3.6],
    [5.6, 4.4],
    [4.4, 6.0],
    [3.7, 8.2],
    [3.1, 11.8],
    [0.8, 12.75],
    [-0.8, 12.75],
    [-3.1, 11.8],
    [-3.7, 8.2],
    [-4.4, 6.0],
    [-5.6, 4.4],
    [-7.2, 3.6],
    [-9.2, 3.5],
    [-10.35, 3.6],
]
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(17.2, "FR+BA+PP", "at the foot", 0.3),
            d=photo(20.7, "FR+BA", "foot to foot", 0.8),
            h=photo(12.75, "FR+BA+PP", "fit of six views, spread 0.12", 0.3),
            color="#29292c",
            finish="satin",
            line=True,
            line_color="#f4f4f4",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=photo(1.7, "FR+BA", "gap under the cap", 0.4),
        lip_top=photo(3.6, "FR+BA", "upper edge of the lips", 0.3),
        ridge_shoulder_h=photo(11.85, "FR+BA+PP", "edge of the ridge", 0.3),
        ridge_d=photo(6.0, "FR+BA+PP", "between its two edges", 0.5),
        top_w=photo(16.5, "FR+BA+PP", "at the ridge", 0.3),
        line_len=photo(16.4, "FR+BA+PP", "white line", 0.3),
    ),
    profile=dict(
        solids=[
            dict(
                side=SAD,
                w=17.2,
                within=dict(
                    pts=[
                        [-8.6, 1.7],
                        [8.6, 1.7],
                        [8.55, 3.6],
                        [8.3, 11.8],
                        [8.2, 12.75],
                        [-8.2, 12.75],
                        [-8.3, 11.8],
                        [-8.55, 3.6],
                    ],
                    d=20.7,
                ),
            ),
            dict(box=[16.0, 1.1, 0.15], at=[0, 0, 12.68], colour="#f4f4f4"),
            dict(box=[5.0, 2.0, 4.0], at=[0, 0, -2], colour="#1a1a1c"),
        ],
        c="photo",
        src="FR+BA+PP",
        tol=0.4,
        base="top face of the plate",
    ),
    material="plastic",
    colour="#29292c",
    finish="satin black, white line on the ridge",
    detail=["Saddle: a ridge in the middle, both sides scooped down to thin lips."],
    motion=dict(kind="slide", axis="y", travel_mm=px(59.1, "first to last line of the scale")),
    refs=[("FR", "both caps"), ("BA", "both caps from behind"), ("PP", "both caps"), ("RPLAY", "real cap")],
    build=["Pull the saddle outline across the width.", "Let both ends lean in a little.", "White line on the ridge."],
    unknown=["exact curve of the scoop between ridge and lip"],
)
P.part(
    "pitch_led",
    "Pitch centre light",
    "led",
    dict(dia=px(2.3, "round lens", 0.3), h=photo(0.3, "FR", "a small dome shows", 0.2)),
    look=dict(type="led", style="round"),
    dims=dict(opening_dia=px(2.5, "ring", 0.4)),
    material="clear lens",
    colour="#5a8df0",
    finish="clear",
    light=dict(colour="#4d7dff", where="whole lens"),
    refs=[("TP", "lit blue at the middle line"), ("RPLAY", "lit on the real unit"), ("RTOP", "both sides")],
    build=["Small round lens flush with the plate."],
)

# ---- sockets -------------------------------------------------------------------------------------------------------------
for _c, _n, _h in (("rca_r", "red", "#d8262c"), ("rca_l", "white", "#f2f2f2")):
    P.part(
        _c,
        f"RCA socket, {_n} ring",
        "socket",
        dict(
            dia=photo(8.2, "BA", "metal barrel", 0.3),
            protrude=photo(6.6, "BA", "front ring against the foot, from the slope of the view", 1.0),
        ),
        look=dict(type="socket", style=f"rca_{_n}"),
        profile=dict(
            solids=[
                dict(cyl=[8.2, 6.6], colour="#cfcfd2", metal=True),
                dict(cyl=[5.8, 0.15], at=[0, 0, 6.55], colour=_h),
                dict(cyl=[3.3, 0.15], at=[0, 0, 6.65], colour="#0a0a0a"),
            ],
            c="photo",
            src="BA+RREAR",
            tol=0.5,
            base="rear panel; rings drawn as thin discs",
        ),
        dims=dict(
            insert_dia=photo(5.8, "BA", "coloured ring", 0.3),
            pin_hole_dia=photo(3.3, "BA", "dark hole", 0.3),
            pitch=photo(13.9, "BA", "centre to centre", 0.2),
        ),
        material="nickel barrel, plastic insert",
        colour="#cfcfd2",
        finish="bright metal",
        standard="rca-panel-jack",
        refs=[("BA", "both sockets"), ("RREAR", "real sockets close up"), ("Q5", "rear panel")],
        build=["Bright barrel, coloured ring, dark hole."],
    )
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=photo(11.7, "BA", "metal shell, outside", 0.3), hgt=photo(10.7, "BA", "metal shell, outside", 0.3)),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        solids=[
            dict(box=[11.7, 10.7, 0.5], r=0.8, colour="#c9c9c9", metal=True),
            dict(box=[8.6, 7.8, 0.1], r=0.5, at=[0, 0, 0.45], colour="#08080a"),
            dict(box=[5.6, 3.2, 0.1], at=[0, 0, 0.52], colour="#2a2a2c"),
        ],
        c="photo",
        src="BA+RREAR",
        tol=0.5,
        base="rear panel; the depth inside is left out",
    ),
    material="steel shell, black tongue",
    colour="#c9c9c9",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("BA", "rear"), ("RREAR", "real socket close up"), ("Q5", "rear panel")],
    build=["Use the shared USB-B socket, shell edge flush with the wall."],
)
P.part(
    "jack_63",
    "6.3 mm jack (MIC and headphones)",
    "socket",
    dict(
        dia=photo(10.4, "FR", "dark foot of the bush", 0.4),
        protrude=photo(2.6, "FR", "ring against its foot, from the slope of the view", 0.7),
    ),
    look=dict(type="socket", style="jack_6_35"),
    profile=dict(
        solids=[
            dict(cyl=[10.4, 0.8], colour="#101012"),
            dict(rz=[[0, 0.8], [4.5, 0.8], [4.45, 2.3], [4.1, 2.6], [0, 2.6]], colour="#d5d5d6", metal=True),
            dict(cyl=[6.3, 0.1], at=[0, 0, 2.55], colour="#08080a"),
        ],
        c="photo",
        src="FR+RFP",
        tol=0.5,
        base="front panel; the hole is drawn as a black disc",
    ),
    dims=dict(ring_dia=photo(8.9, "FR", "bright ring", 0.3), hole_dia=photo(6.3, "FR", "opening of the ring", 0.3)),
    material="metal bush",
    colour="#d5d5d6 ring, #101012 foot",
    finish="bright metal",
    standard="jack-6.35-panel",
    refs=[("FR", "both jacks"), ("RFP", "real jacks close up"), ("RFRONT", "straight on")],
    build=["Black foot, bright ring, dark hole."],
)
P.part(
    "jack_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=photo(7.2, "FR", "black bush", 0.3), protrude=est(0.8, "a thin rim shows", 0.5)),
    look=dict(type="socket", style="jack_3_5 black"),
    profile=dict(
        solids=[dict(cyl=[7.2, 0.8], colour="#1a1a1c", bevel=0.3), dict(cyl=[3.4, 0.1], at=[0, 0, 0.75], colour="#050506")],
        c="photo",
        src="FR+RFP",
        tol=0.5,
        base="front panel; the hole is drawn as a black disc",
    ),
    dims=dict(hole_dia=photo(3.4, "FR", "dark hole", 0.3)),
    material="black plastic bush",
    colour="#1a1a1c",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("FR", "front"), ("RFP", "real jack close up"), ("RFRONT", "straight on")],
    build=["Low black ring with a dark hole."],
)
P.part(
    "mic_knob",
    "MIC LEVEL knob",
    "knob",
    dict(
        dia=photo(11.3, "FR+RFRONT", "wide foot", 0.4),
        protrude=photo(8.0, "FR", "face against its foot, from the slope of the view", 1.0),
    ),
    look=dict(type="knob", style="pointer", cap_color="#3a3a3d", body_color="#131315"),
    dims=dict(
        cap_dia=photo(8.6, "FR", "face disc", 0.4),
        line_w=photo(1.0, "FR", "white mark", 0.2),
        line_len=photo(3.3, "FR", "white mark", 0.3),
    ),
    profile=dict(
        solids=[
            dict(rz=[[0, 0], [5.65, 0], [5.5, 5.0], [4.5, 6.2], [4.3, 8.0], [0, 8.0]]),
            dict(box=[1.0, 3.3, 0.12], at=[0, -2.4, 7.95], colour="#f4f4f4"),
        ],
        c="photo",
        src="FR+RFP",
        tol=0.8,
        base="front panel",
    ),
    material="plastic",
    colour="#131315",
    finish="satin black body, grey face with a bright edge",
    motion=dict(kind="rotate", axis="y", range_deg=est(290, "marks at 0 and 10", 15)),
    refs=[("FR", "front"), ("RFP", "real knob close up"), ("RFRONT", "straight on")],
    build=["Short grooved foot, narrower face that stands out.", "White mark from the edge half way to the middle."],
    unknown=["number of grooves"],
)

# ---- places: chassis -----------------------------------------------------------------------------------------------------
P.place("case_shell", "body", w / 2, d / 2, FOOT)
P.place("top_cover", "cover", w / 2, photo(156.7, "TP+RTOP", "middle between the seams", 0.4), H - T0, parent="body")
for i, x in enumerate((110, 382)):
    for j, y in enumerate((45, 268)):
        P.place("foot", f"foot_{i}{j}", est(x, "guess", 60), est(y, "guess", 40), 0, parent="body")

# ---- places: decks -------------------------------------------------------------------------------------------------------
at = lambda x, y, src="TP", tol=0.3: (photo(X(x), src, "centre", tol), photo(Y(y), src, "centre", tol))
GREY, WHITE, INK = "#8b8e91", "#f2f2f2", "#1f2a44"
RED, ORG, GRN, BLU, SOFT = "#f0705f", "#f0a848", "#5ad06a", "#7fa4f0", "#e4e4e8"


def R(x0, y0, x1, y1):
    return [X(x0), Y(y0), X(x1), Y(y1)]


def say(t, x0, y0, x1, y1, color=GREY, on=None, turn=None, **k):
    size = round((x1 - x0) if turn else (y1 - y0), 2)
    P.print(
        "printed_text",
        R(x0, y0, x1, y1),
        k.pop("src", "TP"),
        text=t,
        size_mm=size,
        color=color,
        **({"on": on} if on else {}),
        **({"rot_deg": turn} if turn else {}),
        **k,
    )


def tag(t, x0, y0, x1, y1):
    P.print(
        "printed_box",
        R(x0, y0, x1, y1),
        "TP",
        text=t,
        text_color="#212123",
        color="#77797c",
        corner_r=0.5,
        note="grey field with dark letters: what the control does together with SHIFT",
    )


def field(x0, y0, x1, y1, nx, ny, title, skip=None):
    pts = [[X(x0 + (x1 - x0) * i / (nx - 1)), Y(y0 + (y1 - y0) * j / (ny - 1))] for i in range(nx) for j in range(ny)]
    if skip:
        pts = [q for q in pts if not (X(skip[0]) - 0.5 < q[0] < X(skip[2]) + 0.5 and Y(skip[1]) - 0.4 < q[1] < Y(skip[3]) + 0.4)]
    P.print(
        "printed_dots",
        R(x0 - 0.2, y0 - 0.2, x1 + 0.2, y1 + 0.2),
        "TP",
        points=pts,
        dot_mm=0.42,
        color="#77797c",
        note=f"fine dot pattern behind {title}",
    )


def dots(x, y, last=False):
    a = [30 * i for i in range(-5, 6)] + ([180] if last else [])
    P.print(
        "printed_dots",
        R(x - 10.7, y - 10.7, x + 10.7, y + 10.7),
        "TP",
        centre=[X(x), Y(y)],
        r_mm=10.18,
        dot_mm=0.95,
        angles_deg=a,
        color=GREY,
    )


def lohi(x, y, a="min", c="max", dy=(10.0, 11.7)):
    o = 0.35 if a == "min" else 0
    say(a, x - 9.3 - o, y + dy[0], x - 4.8 - o, y + dy[1])
    say(c, x + 4.75, y + dy[0], x + 9.75, y + dy[1])


JOG = {"l": (101.3, 115.8), "r": (391.25, 115.75)}
DECK = {
    "l": dict(
        s="deck_left",
        n=1,
        fx=(44.54, 82.66, 120.7, 158.64),
        fy=25.1,
        unit=(178.3, 10.1, 184.6, 33.6),
        ut=(180.7, 12.5, 184.0, 31.8),
        turn=90,
        pads=(69.15, 104.1, 138.95, 173.85),
        keys=(75.7, 106.4, 137.15, 167.6),
        ky=289.45,
        shift=(44.15, 289.5),
        pit=(23.15, 40.0),
        py=185.25,
        mode=(162.95, 179.85),
        my=185.05,
        slot=31.35,
        sy=(200.0, 268.0),
        lines=204.7,
        led=(44.7, 234.5),
        cap=234.6,
        tagy=299.25,
    ),
    "r": dict(
        s="deck_right",
        n=2,
        fx=(334.15, 372.2, 410.22, 448.34),
        fy=25.2,
        unit=(308.9, 10.3, 315.0, 33.6),
        ut=(310.3, 12.0, 313.8, 32.6),
        turn=-90,
        pads=(318.7, 353.55, 388.4, 423.4),
        keys=(325.1, 355.5, 386.05, 416.7),
        ky=289.1,
        shift=(448.5, 288.55),
        pit=(452.6, 469.35),
        py=184.75,
        mode=(312.65, 329.65),
        my=185.0,
        slot=461.05,
        sy=(199.6, 267.2),
        lines=204.1,
        led=(447.5, 233.9),
        cap=234.9,
        tagy=298.8,
    ),
}
for k, q in DECK.items():
    s, n = q["s"], q["n"]
    for i, (x, t) in enumerate(zip(q["fx"], ("FX 1", "FX 2", "FX 3", "BEATS"))):
        y = q["fy"]
        if i < 3:
            P.put(
                "knob", f"{s}.fx{i + 1}", at(x, y), s, f"Effect {i + 1}, unit {n}", label=t, sublabel="SEL", manual_ref="effects"
            )
            dots(x, y)
            lohi(x, y)
            say(t, x - 2.95, 8.5, x + 2.95, 10.3)
            tag("SEL", x - 3.25, 11.2, x + 3.2, 13.95)
            P.print(
                "printed_arc",
                R(x - 10.6, y - 1, x, y + 10.6),
                "TP",
                centre=[X(x), Y(y)],
                r_outer=10.35,
                w_centre=0.4,
                w_ends=0.4,
                color=GREY,
                arcs=[dict(a0=212, a1=248)],
                arrow_head="at the end by the 9 o'clock dot, 2 mm long",
                note="the first part of the turn switches the effect on",
            )
            P.print(
                "printed_arc_text",
                R(x - 11.2, y + 5, x - 5, y + 11.2),
                "TP",
                text="ON",
                centre=[X(x), Y(y)],
                r_mm=11.9,
                from_deg=236,
                to_deg=222,
                size_mm=1.7,
                color=GREY,
                reads="from outside",
            )
        else:
            P.put("knob_beats", f"{s}.beats", at(x, y), s, f"Beats, unit {n}", label=t, sublabel="TAP", manual_ref="effects")
            dots(x, y, True)
            say(t, x - 4.4, 8.5, x + 4.4, 10.3)
            tag("TAP", x - 3.2, 11.2, x + 3.2, 13.95)
    field(*q["unit"], 7, 26, f"FX UNIT {n}", q["ut"])
    say(f"FX UNIT {n}", *q["ut"], color=WHITE, turn=q["turn"])
    jx, jy = JOG[k]
    P.put(
        "jog_rim",
        f"{s}.jog",
        (photo(X(jx), "PP+RTOP+TP", "fit of the opening", 0.3), photo(Y(jy), "PP+RTOP+TP", "fit of the opening", 0.3)),
        s,
        "Jog wheel",
        manual_ref="jog wheel",
    )
    P.place("jog_plate", f"{s}.jog_plate", X(jx), Y(jy), H + 6.2, parent=f"{s}.jog")
    m = -1 if k == "l" else 1
    a = sorted((m * 28.5, m * 40.4)), sorted((m * 49.6, m * 61.5)), sorted((m * 40.3, m * 49.4))
    box = (jx - 78, 40, jx - 28, 82) if m < 0 else (jx + 28, 40, jx + 78, 82)
    P.print(
        "printed_arc",
        R(*box),
        "TP",
        centre=[X(jx), Y(jy)],
        r_outer=79.6,
        w_centre=0.6,
        w_ends=0.6,
        color="#77797c",
        arcs=[dict(a0=a[0][0], a1=a[0][1]), dict(a0=a[1][0], a1=a[1][1])],
        arrow_head="both outer ends: pointed barb 4 mm long on the outer side",
        note="thin arrows that follow the jog opening",
    )
    P.print(
        "printed_arc",
        R(*box),
        "TP",
        centre=[X(jx), Y(jy)],
        r_outer=81.6,
        w_centre=2.7,
        w_ends=2.7,
        color="#77797c",
        arcs=[dict(a0=a[2][0], a1=a[2][1])],
        note="field behind SKIP",
    )
    P.print(
        "printed_arc_text",
        R(*box),
        "TP",
        text="SKIP",
        centre=[X(jx), Y(jy)],
        r_mm=79.4,
        from_deg=(-47.5 if m < 0 else 42),
        to_deg=(-42 if m < 0 else 47.5),
        size_mm=1.9,
        color="#212123",
    )
    # keys
    fxs = [tuple(v) for v in ((q["pit"][0], "minus", "−", "FX1"), (q["pit"][1], "plus", "+", "FX2"))]
    field(
        q["pit"][0] - 5.05,
        q["py"] - 13.4,
        q["pit"][1] + 5.45,
        q["py"] - 6.75,
        29,
        8,
        "PITCH",
        (q["pit"][0] + 2.2, q["py"] - 11.85, q["pit"][1] - 2.2, q["py"] - 8.35),
    )
    say("PITCH", q["pit"][0] + 2.3, q["py"] - 11.8, q["pit"][1] - 2.1, q["py"] - 8.4, color=WHITE)
    for x, i, t, u in fxs:
        P.put(
            "key_small",
            f"{s}.pitch_{i}",
            at(x, q["py"]),
            s,
            f"Pitch bend {t}",
            cap_text=t,
            light="#ff5a4a",
            manual_ref="transport",
        )
        c = f"{s}.pitch_{i}"
        P.print(
            "printed_lines",
            R(x - 1.4, q["py"] - 1.4, x + 1.4, q["py"] + 1.4),
            "TP",
            points=[[X(x - 1.35), Y(q["py"] + 0.3), X(x + 1.35), Y(q["py"] + 0.3)]]
            + ([[X(x), Y(q["py"] - 1.05), X(x), Y(q["py"] + 1.65)]] if i == "plus" else []),
            line_mm=0.85,
            color=RED,
            on=c,
        )
        tag(u, x - 2.9, q["py"] + 6.45, x + 2.95, q["py"] + 9.8)
    for x, i, col in ((q["mode"][0], "a", BLU), (q["mode"][1], "b", RED)):
        P.put(
            "key_small",
            f"{s}.pad_mode_{i}",
            at(x, q["my"]),
            s,
            f"Pad mode {i.upper()}",
            cap_text=i.upper(),
            light="#4d7dff" if i == "a" else "#ff5a4a",
            manual_ref="pads",
        )
        say(i.upper(), x - 1.35, q["my"] - 1.6, x + 1.35, q["my"] + 1.5, color=col, on=f"{s}.pad_mode_{i}")
    a0, a1 = q["mode"]
    field(
        a0 - 5.1, q["my"] - 13.3, a1 + 5.3, q["my"] - 6.8, 29, 8, "PAD MODE", (a0 - 2.4, q["my"] - 11.9, a1 + 2.4, q["my"] - 8.4)
    )
    say("PAD MODE", a0 - 2.4, q["my"] - 11.9, a1 + 2.4, q["my"] - 8.45, color=WHITE)
    P.print(
        "printed_path",
        R(a0, q["my"] + 6.0, a1, q["my"] + 7.5),
        "TP",
        points=[[X(a0), Y(q["my"] + 6.0)], [X(a0), Y(q["my"] + 7.4)], [X(a1), Y(q["my"] + 7.4)], [X(a1), Y(q["my"] + 6.0)]],
        line_mm=0.35,
        color=GREY,
    )
    say("SPLIT", a0 + 5.0, q["my"] + 8.0, a0 + 12.1, q["my"] + 9.9)
    # pads
    for r, y in enumerate((216.65, 251.3)):
        for c, x in enumerate(q["pads"]):
            i = f"{s}.pad{r * 4 + c + 1}"
            P.put("pad", i, at(x, y), s, f"Pad {r * 4 + c + 1}", manual_ref="pads")
            e, o, v = x - 15.1, (0.4 if k == "r" else 0.0), (0.55 if c else 0.0)
            if r == 0:
                say(f"A\\ CUE {c + 1}", e + 2.2 + o, 204.8, e + 13.5 + o + v, 206.85, color=INK, on=i)
                say(f"B/ S{c + 1} ►", e + 17.5 + o, 227.6, e + 26.8 + o, 229.65, color=INK, on=i)
                tag("A\\ DEL", e + 0.7, 198.1, e + 14.2, 201.2)
                low = ("A\\ SET", "A\\ 1\\2x", "A\\ x2", "A\\ ACTV/RLP")[c]
                tag(low, e + 0.6 - (c == 3) * 0.4, 232.95, e + (14.0 if c < 3 else 18.5), 235.95)
                tag("B/ CYCL", e + (17.0 if c < 3 else 18.9), 231.9, e + 30.45, 235.0)
            else:
                say("A\\", e + 2.1 + o, 239.45, e + 5.0 + o, 241.6, color=INK, on=i)
                say(str(2**c), e + 11.3 + o * 1.4, 239.45, e + 12.6 + o * 1.4 + v, 241.6, color=INK, on=i)
                say(f"B/ S{c + 1} ■", e + 17.4 + o, 262.3, e + 27.0 + o * 0.7, 264.4, color=INK, on=i)
                yy, xx = Y(240.5), X(e + o)
                P.print(
                    "printed_path",
                    [xx + 5.9, yy - 1.1, xx + 10.5, yy + 1.1],
                    "TP",
                    points=[
                        [xx + 8.6, yy - 0.8],
                        [xx + 6.7, yy - 0.8],
                        [xx + 6.1, yy - 0.3],
                        [xx + 6.1, yy + 0.3],
                        [xx + 6.7, yy + 0.8],
                        [xx + 7.6, yy + 0.8],
                    ],
                    line_mm=0.35,
                    color=INK,
                    on=i,
                    note="left half of a loop sign: two arrows that chase each other",
                )
                P.print(
                    "printed_path",
                    [xx + 5.9, yy - 1.1, xx + 10.5, yy + 1.1],
                    "TP",
                    points=[
                        [xx + 7.8, yy + 0.8],
                        [xx + 9.7, yy + 0.8],
                        [xx + 10.3, yy + 0.3],
                        [xx + 10.3, yy - 0.3],
                        [xx + 9.7, yy - 0.8],
                        [xx + 8.8, yy - 0.8],
                    ],
                    line_mm=0.35,
                    color=INK,
                    on=i,
                    note="right half of the loop sign",
                )
                tag("B/ EJECT", e + 14.5, 266.85, e + 30.45, 270.0)
    # transport
    for x, i, t, name, col, light, u in zip(
        q["keys"],
        ("sync", "cup", "cue", "play"),
        ("SYNC", "CUP", "CUE", None),
        ("Sync", "Cue play", "Cue", "Play / pause"),
        (RED, ORG, ORG, GRN),
        ("#ff5a4a", "#ff9a2e", "#ff9a2e", "#3fd85a"),
        ("OFF", "RANGE", "< I", "CENSOR"),
    ):
        P.put(
            "key_transport",
            f"{s}.{i}",
            at(x, q["ky"]),
            s,
            name,
            light=light,
            manual_ref="transport",
            **(dict(cap_text=t) if t else dict(cap_icon="play_pause")),
        )
        y = q["ky"] + 0.65
        if t:
            say(
                t,
                x - (6.5 if t == "SYNC" else 5.0),
                y - 1.75,
                x + (6.5 if t == "SYNC" else 4.9),
                y + 1.75,
                color=col,
                on=f"{s}.{i}",
            )
        tag(u, x - 6.8, q["tagy"], x + 6.8, q["tagy"] + 2.95)
    P.put("key_shift", f"{s}.shift", at(*q["shift"]), s, "Shift", cap_text="SHIFT", light="#e8e8f0", manual_ref="transport")
    x, y = q["shift"]
    say("SHIFT", x - 5.4, y - 1.0, x + 4.8, y + 1.7, color=SOFT, on=f"{s}.shift")
    # pitch fader
    x, y0 = q["slot"], q["lines"]
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        (photo(X(x), "TP", "slot", 0.3), photo(Y(q["cap"]), "FR+BA+PP", "where it stands on the pictures", 0.8)),
        s,
        "Pitch fader",
        slot=dict(x=X(x), y0=Y(q["sy"][0]), y1=Y(q["sy"][1]), w=2.3),
        manual_ref="transport",
    )
    L = []
    for i in range(11):
        y = Y(y0 + 5.905 * i)
        g = 2.9 if i in (0, 10) else 2.35
        L += [[X(x - 13.65), y, X(x - g), y], [X(x + g + 0.2), y, X(x + 14.05), y]]
    P.print(
        "printed_lines",
        R(x - 13.7, y0 - 0.2, x + 14.1, y0 + 59.3),
        "TP",
        points=L,
        line_mm=0.3,
        color=GREY,
        note="first and last line 0.4 mm wide",
    )
    e = x + 16.65 if k == "l" else x - 16.35
    P.print("printed_line", R(e - 1.35, y0 - 0.55, e + 1.35, y0 + 0.2), "TP", color=GREY, line_mm=0.7, note="minus sign")
    P.print(
        "printed_lines",
        R(e - 1.3, y0 + 57.7, e + 1.3, y0 + 60.4),
        "TP",
        points=[[X(e - 1.3), Y(y0 + 59.05), X(e + 1.3), Y(y0 + 59.05)], [X(e), Y(y0 + 57.75), X(e), Y(y0 + 60.35)]],
        line_mm=0.75,
        color=GREY,
        note="plus sign",
    )
    P.put("pitch_led", f"{s}.pitch_led", at(*q["led"]), s, "Pitch centre light", type="led", light="#4d7dff")

# ---- places: mixer -------------------------------------------------------------------------------------------------------
KX = {1: 212.32, 2: 280.48}
for c, x in KX.items():
    for i, y, name, hw in (
        ("gain", 33.64, "GAIN", 3.45),
        ("high", 64.16, "HIGH", 3.45),
        ("mid", 94.57, "MID", 2.55),
        ("low", 125.0, "LOW", 2.95),
    ):
        P.put("knob", f"mixer.{i}_{c}", at(x, y), "mixer", f"{name.title()}, channel {c}", label=name, manual_ref="mixer")
        dots(x, y)
        lohi(x, y, "-∞" if i == "gain" else "min", "max")
        say(name, x - hw, y - 13.7, x + hw, y - 11.75)
for i, y, name, hw, lo, hi in (
    ("master", 39.88, "MASTER", 0, "-∞", "max"),
    ("phones", 70.37, "PHONES", 5.7, "-∞", "max"),
    ("cue_mix", 100.78, "CUE MIX", 5.7, "cue", "mst"),
):
    P.put(
        "knob",
        f"mixer.{i}",
        at(246.4, y),
        "mixer",
        name.title() + (" level" if hw == 0 or i == "phones" else ""),
        label=name,
        manual_ref="mixer",
    )
    dots(246.4, y)
    lohi(246.4, y, lo, hi)
    if hw:
        say(name, 246.4 - hw, y - 13.65, 246.4 + hw, y - 11.65)
field(229.6, 20.15, 263.5, 26.2, 38, 8, "MASTER", (237.8, 21.8, 254.9, 24.9))
say("MASTER", 237.8, 21.8, 254.9, 24.9, color=WHITE)
P.put(
    "browse_knob",
    "mixer.trax",
    (
        photo(X(246.35), "PP+FR+BA+TP", "fit of the round hole", 0.15),
        photo(Y(150.0), "PP+FR+BA+TP", "fit of the round hole", 0.2),
    ),
    "mixer",
    "Browse encoder",
    manual_ref="mixer",
)
BAND = (
    [[194.1, 141.7], [231.8, 141.7]]
    + [[246.35 + 17.0 * math.sin(math.radians(a)), 149.95 - 17.0 * math.cos(math.radians(a))] for a in range(-46, 47, 4)]
    + [[260.9, 141.7], [298.8, 141.7], [298.8, 158.2], [260.9, 158.2]]
    + [[246.35 + 17.0 * math.sin(math.radians(a)), 149.95 - 17.0 * math.cos(math.radians(a))] for a in range(134, 227, 4)]
    + [[231.8, 158.2], [194.1, 158.2]]
)
P.print(
    "printed_icon",
    R(194.1, 132.95, 298.8, 166.95),
    "TP",
    icon="grey band across the mixer with a round field behind the browse encoder",
    outline=[[X(x), Y(y)] for x, y in BAND],
    color="#7a7c80",
)
for c, x in ((1, 212.25), (2, 280.5)):
    P.put(
        "key_channel",
        f"mixer.load_{c}",
        at(x, 150.1),
        "mixer",
        f"Load, deck {c}",
        cap_text=str(c),
        light="#ff5a4a",
        manual_ref="mixer",
    )
    say(str(c), x - (0.7 if c == 1 else 1.4), 148.5, x + (0.8 if c == 1 else 1.4), 152.0, color=RED, on=f"mixer.load_{c}")
    P.put(
        "key_channel",
        f"mixer.cue_{c}",
        at(x + 0.05, 177.0),
        "mixer",
        f"Headphone cue, channel {c}",
        cap_text="CUE",
        light="#ff5a4a",
        manual_ref="mixer",
    )
    say("CUE", x - 4.3, 175.6, x + 4.1, 178.9, color=RED, on=f"mixer.cue_{c}")
    tag("F.START", x - 6.3, 159.55, x + 6.3, 162.75)
    z = 229.4 if c == 1 else 263.4
    P.print("printed_icon", R(z - 3.2, 173.75, z + 3.2, 180.2), "TP", icon="headphones", color=WHITE)
    a, e = (220.7, 224.8) if c == 1 else (267.9, 272.0)
    P.print("printed_line", R(a, 176.8, e, 177.15), "TP", color=GREY, line_mm=0.35, note="ties CUE to the headphone sign")
    P.print(
        "printed_lines",
        R(z - 0.2, 158.2, z + 0.2, 192.4),
        "TP",
        points=[[X(z), Y(158.2), X(z), Y(172.5)], [X(z), Y(181.2), X(z), Y(192.4)]],
        line_mm=0.4,
        color=GREY,
    )
    P.print(
        "printed_dots",
        R(z - 4.2, 172.7, z + 4.2, 181.1),
        "TP",
        points=[[X(z + 4.0 * math.cos(math.radians(t))), Y(176.95 + 4.0 * math.sin(math.radians(t)))] for t in range(0, 360, 15)],
        dot_mm=0.4,
        color="#77797c",
        note="the fine dot pattern shows as a halo round the sign",
    )
P.put("key_back", "mixer.back", at(246.3, 177.0), "mixer", "Back", label="BACK", light="#dcdce0", manual_ref="mixer")
say("BACK", 242.2, 183.8, 250.35, 185.8)
P.print(
    "printed_path",
    R(244.4, 174.9, 248.0, 179.4),
    "TP",
    points=[[X(247.6), Y(175.1)], [X(247.6), Y(178.9)], [X(244.6), Y(178.9)], [X(246.2), Y(177.5)]],
    line_mm=0.6,
    color=SOFT,
    on="mixer.back",
    note="back arrow",
)
P.print("printed_line", R(246.15, 167.6, 246.5, 171.2), "TP", color=GREY, line_mm=0.35)
for x, y0, y1, wd in (
    (193.65, 10.15, 299.9, 0.75),
    (299.15, 10.3, 299.9, 0.75),
    (228.05, 19.75, 111.5, 0.7),
    (265.05, 19.75, 111.5, 0.7),
):
    P.print("printed_line", R(x - wd / 2, y0, x + wd / 2, y1), "TP", color="#77797c", line_mm=wd)
P.print(
    "printed_box",
    R(194.5, 192.55, 298.1, 199.2),
    "TP",
    color="#3a3b3e",
    corner_r=0.0,
    note="stands for a fine dot pattern (dots 0.42 mm, 0.97 mm apart, 8 rows) behind CH-1, SAMPLER, CH-2",
)
for t, x0, x1 in (("CH-1", 207.8, 216.8), ("SAMPLER", 236.2, 256.5), ("CH-2", 275.3, 285.4)):
    say(t, x0, 194.2, x1, 197.5, color=WHITE)
for i, x, name, cy in (
    ("fader_1", 212.2, "Channel fader 1", 239.5),
    ("sampler", 246.25, "Sampler volume", 227.5),
    ("fader_2", 280.3, "Channel fader 2", 214.1),
):
    P.put(
        "fader_cap",
        f"mixer.{i}",
        (photo(X(x), "TP", "slot", 0.3), photo(Y(cy), "FR", "where it stands on the front picture", 1.5)),
        "mixer",
        name,
        slot=dict(x=X(x), y0=Y(202.2), y1=Y(256.1), w=2.4),
        manual_ref="mixer",
    )
    L = [
        v
        for j in range(11)
        for v in (
            [X(x - 13.75), Y(206.95 + 4.42 * j), X(x - 2.2), Y(206.95 + 4.42 * j)],
            [X(x + 2.6), Y(206.95 + 4.42 * j), X(x + 14.2), Y(206.95 + 4.42 * j)],
        )
    ]
    P.print(
        "printed_lines",
        R(x - 13.8, 206.7, x + 14.2, 251.4),
        "TP",
        points=L,
        line_mm=0.28,
        color=GREY,
        note="first and last line 0.4 mm wide",
    )
for z in (229.35, 263.4):
    for j in range(11):
        say(
            str(10 - j),
            z - (1.4 if j == 0 else 0.95),
            205.7 + 4.42 * j,
            z + (1.4 if j == 0 else 0.95),
            208.3 + 4.42 * j,
            color=WHITE,
        )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (photo(X(245.0), "FR", "where it stands on the front picture", 0.5), photo(Y(277.1), "TP+PP", "slot", 0.4)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=Y(277.1), x0=X(221.1), x1=X(271.6), w=2.5),
    manual_ref="mixer",
)
L = [
    v
    for x, lng in ((224.2, 1), (235.3, 0), (246.3, 1), (257.4, 0), (268.4, 1))
    for v in ([X(x), Y(263.3 if lng else 266.1), X(x), Y(274.2)], [X(x), Y(279.8), X(x), Y(290.4 if lng else 287.6)])
]
P.print("printed_lines", R(224.0, 263.3, 268.6, 290.4), "TP", points=L, line_mm=0.35, color=GREY)
say("<A", 206.8, 275.5, 211.7, 278.8)
say("B>", 280.9, 275.4, 285.5, 278.8)
P.brand(R(229.0, 9.8, 263.7, 15.95), "TP", "product name")
P.brand(R(226.3, 119.1, 266.3, 129.1), "TP", "software partner logo")
P.brand(R(221.3, 296.5, 271.5, 304.75), "TP", "maker logo in a white frame")

# ---- front and rear panel (x as on the top, z above the desk) --------------------------------------------------------------
Z = lambda v: round(h - v, 2)


def F(x0, v0, x1, v1, rear=False):
    if rear:
        x0, x1 = 492 - x1, 492 - x0
    return [X(x0), Z(v1), X(x1), Z(v0)]


def wall(t, x0, v0, x1, v1, rear=False, **k):
    P.print(
        "printed_text",
        F(x0, v0, x1, v1, rear),
        "BA" if rear else "FR",
        text=t,
        size_mm=round(v1 - v0, 2),
        color="#7f8285",
        face="rear" if rear else "front",
        **k,
    )


def spot(x, v, src, rear=False):
    return (
        photo(X(492 - x if rear else x), src, "centre, wall laid flat through the solved camera", 0.4),
        photo(Z(v), src, "centre", 0.5),
    )


P.put("jack_63", "front.mic", spot(199.7, 17.0, "FR"), "front", "Microphone in", face="front", label="MIC", manual_ref="front")
P.put(
    "mic_knob",
    "front.mic_level",
    spot(216.1, 17.0, "FR"),
    "front",
    "Microphone level",
    face="front",
    label="LEVEL",
    manual_ref="front",
)
P.put("jack_35", "front.phones_35", spot(276.3, 17.2, "FR"), "front", "Headphones, 3.5 mm", face="front", manual_ref="front")
P.put("jack_63", "front.phones_63", spot(292.5, 17.0, "FR"), "front", "Headphones, 6.3 mm", face="front", manual_ref="front")
wall("MIC", 197.7, 6.5, 201.5, 8.3)
wall("LEVEL", 212.4, 6.5, 219.3, 8.3)
wall("0", 211.5, 24.1, 212.5, 25.7)
wall("10", 219.0, 24.1, 220.7, 25.7)
P.print(
    "printed_lines",
    F(202.6, 7.2, 216.3, 11.7),
    "FR",
    face="front",
    points=[[X(202.6), Z(7.4), X(211.1), Z(7.4)], [X(216.05), Z(8.9), X(216.05), Z(11.6)]],
    line_mm=0.35,
    color="#7f8285",
)
P.print(
    "printed_dots",
    F(212.2, 23.0, 219.7, 23.9),
    "FR",
    face="front",
    points=[[X(212.6), Z(23.4)], [X(219.3), Z(23.4)]],
    dot_mm=0.8,
    color="#7f8285",
)
P.print("printed_icon", F(273.2, 4.6, 279.1, 10.5), "FR", face="front", icon="headphones, outline only", color="#7f8285")
P.print(
    "printed_lines",
    F(280.0, 17.0, 287.0, 17.3),
    "FR",
    face="front",
    points=[[X(280.0), Z(17.15), X(287.0), Z(17.15)]],
    line_mm=0.3,
    color="#7f8285",
)
P.print(
    "printed_lines",
    F(226.3, 16.4, 265.9, 16.8),
    "FR",
    face="front",
    points=[[X(226.3), Z(16.6), X(265.9), Z(16.6)]],
    line_mm=0.35,
    color="#7f8285",
)
P.brand(F(226.3, 7.0, 265.9, 13.2), "FR", "maker logo", face="front")
P.brand(F(226.4, 18.3, 266.0, 27.9), "FR", "software partner logo", face="front")
P.put(
    "rca_r",
    "rear.master_r",
    spot(221.6, 17.2, "BA", True),
    "rear",
    "Master out, right",
    face="rear",
    label="R",
    style="rca_red",
    manual_ref="rear",
)
P.put(
    "rca_l",
    "rear.master_l",
    spot(235.45, 17.2, "BA", True),
    "rear",
    "Master out, left",
    face="rear",
    label="L",
    style="rca_white",
    manual_ref="rear",
)
P.put("usb_b", "rear.usb", spot(257.65, 18.95, "BA", True), "rear", "USB", face="rear", label="USB", manual_ref="rear")
wall("MASTER UNBALANCED", 215.4, 2.6, 242.4, 4.5, True)
wall("R", 221.3, 8.0, 222.7, 9.9, True)
wall("L", 235.2, 8.0, 236.3, 9.9, True)
wall("USB", 255.4, 10.0, 260.2, 11.9, True)
wall("ASSEMBLED IN TAIWAN", 267.6, 19.8, 301.2, 21.9, True)
P.print("printed_icon", F(206.6, 7.5, 213.3, 11.95, True), "BA", face="rear", icon="CE mark", color="#7f8285")
P.print("printed_icon", F(206.0, 13.0, 213.8, 20.9, True), "BA", face="rear", icon="crossed-out wheeled bin", color="#7f8285")
P.print("printed_fill", F(206.6, 22.3, 213.3, 23.95, True), "BA", face="rear", color="#7f8285", note="bar under the bin")
P.print(
    "printed_lines",
    F(179.7, 7.4, 201.0, 7.7, True),
    "BA",
    face="rear",
    points=[[X(492 - 201.0), Z(7.55), X(492 - 179.7), Z(7.55)]],
    line_mm=0.3,
    color="#7f8285",
)
P.brand(F(179.7, 2.4, 201.1, 5.75, True), "BA", "maker logo", face="rear")
P.brand(F(179.8, 8.5, 201.0, 13.6, True), "BA", "software partner logo", face="rear")
P.brand(F(267.0, 4.4, 308.0, 13.5, True), "BA", "product name", face="rear")
P.brand(F(267.4, 16.1, 298.9, 19.1, True), "BA", "maker web address, one line 2.6 mm high", face="rear")
P.brand(F(267.4, 22.7, 298.6, 24.3, True), "BA", "line with the maker name, 1.3 mm high", face="rear")

# ---- proof and words -----------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat-real.json"):
    P.flat_file(
        "RTOP",
        "work/flat-real.json",
        note="Photo of a real unit, laid flat after its lens bend was taken out with 87 printed marks; pieces that stand up lean outward in it.",
    )
# lens bend of each maker picture: focal length and centre of the CORRECTION in px of the original, k without unit
LENS = dict(
    PP=(5723.52034, 1534.439353, 1469.156732, 0.088702369),
    FR=(5291.864865, 1410.977068, 1492.771194, 0.137998363),
    BA=(5665.022453, 1479.316799, 1465.914043, 0.155568227),
)


def recipe(s):
    f, cx, cy, k = LENS[s]
    far = max(k * (math.hypot(x - cx, y - cy) / f) ** 2 * math.hypot(x - cx, y - cy) for x in (0, 2952) for y in (0, 2952))
    return (
        f"THIS CAMERA FITS ONLY THE LENS-CORRECTED PICTURE {s}-straight.jpg, NOT THE ORIGINAL AT THE URL. Make it from the original (2953 x 2953 px, do not scale it): for each pixel (u, v) of a new 2953 x 2953 picture "
        f"take the original at x = cx + (u - cx) * m, y = cy + (v - cy) * m, with m = 1 + k * r2 and r2 = ((u - cx)^2 + (v - cy)^2) / f^2, f = {f}, cx = {cx}, cy = {cy}, k = {k}; "
        "pixel centres at whole numbers counted from 0, cubic interpolation, white outside the original. No margin is added, nothing is cut off, no homography and no scaling is used, so the result has the frame of this camera, 2953 x 2953 px. "
        "The formula runs from corrected to original pixels and needs no inversion; k is the only lens coefficient (no k2, no tangential part). "
        f"f, cx and cy here belong to the correction only: the camera itself uses its own focal_px and centre_px, which count in the corrected picture. The original lies up to {far:.0f} px off in its farthest corner."
    )


for k, s in (("pp", "PP"), ("fr", "FR"), ("ba", "BA")):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(s, f"work/cam-{k}.json", note=recipe(s))
P.gaps = [
    "Cameras PP, FR and BA do not fit the pictures at their links as they are: each fits only its lens-corrected copy. The full recipe (formula, centre, focal length, coefficient) stands in the note of each camera in references.json.",
    "Underside: searched in the maker's gallery, shops, reviews and second-hand offers; no picture found. Feet, bottom screws, vents and rating plate are not known; four feet are a guess.",
    "Left and right end straight on: no picture. The ends come from the outline seen from the front and from the plan.",
    "Inside: no picture and no service manual found.",
    "Size: only the maker's page states it (492 x 317 x 35 mm). The case itself measures 313 mm deep on two pictures; what the other 4 mm count is not said.",
    "Year: not on the maker's page or in the guide.",
    "Depth of the finger scoops, of the key wells and of the jog well: only shading.",
    "Cameras near the edge of the picture: the case outline drawn through camera PP lies up to 2.3 mm inside the photographed one at the rear right corner. Both pictures from above and camera BA put this corner within about 1 mm, so the outline was kept and camera PP should not be used to measure there. The lower corner curves of the case are off by up to 2.8 mm: at the two rear corners the drawn wall stands up to 2.2 mm too far out just below the rim and 2.8 mm too far in near the underside (BA), at the front left corner 2.5 mm too far out (PP).",
    "Colours come from pictures with unknown light: +-10 per channel.",
    "The dot pattern behind CH-1 / SAMPLER / CH-2 is written as one grey field.",
]
P.brief = dict(
    summary="Compact matt black 2-channel controller: a flat top plate in a bowl-shaped case with stepped edges, two 138 mm silver jogs, 16 milky glowing pads and keys with milky glowing frames. Before you lay a camera over a maker picture: PP, FR and BA fit only the lens-corrected copy, not the picture at the link; the note of each camera in references.json is the recipe for that copy.",
    start_from="The Beatmix 4 MK2 is the sister unit (same knobs, keys, pads and caps are likely, compare by packet); for the way of working see pioneer-dj-ddj-sb3.",
    new_shapes=[
        "Bowl-shaped case with stepped plan outline and curved slanted bands.",
        "Keys as truncated blocks with a black printed top and milky edge.",
        "Jog wall with 28 finger scoops.",
    ],
)
P.play = [
    "PLAY/PAUSE: starts and stops the deck.",
    "CUE: sets and calls the cue point; CUP: cue, then play on release.",
    "SYNC: matches the tempo; with SHIFT it switches sync off.",
    "Jog wheel: scratch on the metal top, bend at the rim; with SHIFT it skips through the track.",
    "PAD MODE A: cue points and loops; B: sampler; both together: split.",
    "FX 1-3: effect depth, with SHIFT they choose the effect; BEATS: beat length, press to tap the tempo.",
    "Browse encoder with load keys 1 and 2; BACK goes back in the list.",
    "Channel CUE: puts the channel on the headphones; CUE MIX blends cue and master.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
