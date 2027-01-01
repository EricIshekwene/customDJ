"""Pioneer DDJ-ERGO-V (2011) packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-ddj-ergo"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN, SVC = "manual/DDJ-ERGO_DRI1103A_manual.pdf", "service/DDJERGO.pdf"
P.source(
    "M14",
    MAN,
    page=14,
    title="Operating instructions DRI1103A p.14: the whole top from above (vector drawing, 1.798 mm per pt; words of the black version)",
    tag="drw",
    tol=0.15,
)
P.source("M13F", MAN, page=13, title="Operating instructions p.13: front (vector drawing, 1.397 mm per pt)", tag="drw", tol=0.15)
P.source("M13R", MAN, page=13, title="Operating instructions p.13: rear (vector drawing, 1.400 mm per pt)", tag="drw", tol=0.15)
P.source("M31", MAN, page=31, title="Operating instructions p.31: specifications")
P.source(
    "M4",
    MAN,
    page=4,
    title="Operating instructions p.4: with the two feet the unit stands over a laptop, without them it lies flat",
)
P.source("S48", SVC, page=3, title="Service manual p.48: exploded view of the case")
P.source("S49", SVC, page=4, title="Service manual p.49: parts list of the case")
P.source("S50", SVC, page=5, title="Service manual p.50: exploded view of the control panel")
P.source("S51", SVC, page=6, title="Service manual p.51: parts list of the control panel")
P.source("S52", SVC, page=7, title="Service manual p.52: exploded view of the jog wheel")
P.source("S53", SVC, page=8, title="Service manual p.53: parts list of the jog wheel")
A, MP = "photo/audiofanzine_pioneer-ddj-ergo-", "photo/marktplaats_"
for k, f, t in (
    (
        "TOP",
        "photo/sera_pioneer-ddj-ergo-top-down-flat-xl.jpg",
        "Maker picture of the white version from straight above, 2.875 px per mm",
    ),
    ("REAR", "photo/pioneerdj_ddj-ergo-v_2.png", "Maker picture of the white version, rear straight on, 6.2 px per mm"),
    ("HERO", "photo/sera_pioneer-ddj-ergo-hero-shot-xl.jpg", "Maker picture from straight above on black: the white rim shows"),
    ("DIAG", "photo/diagram_DDJ-ERGO_p1.jpg", "Maker picture of the hardware diagram, from above"),
    ("V1", "photo/pioneerdj_ddj-ergo-v_1.png", "Maker photo of an early white unit, high front view, 5156 px"),
    ("V3", "photo/pioneerdj_ddj-ergo-v_3.png", "Maker photo of an early white unit with a laptop, 5009 px"),
    ("V11", "photo/digitaldjtips_Pioneer-DDJ-Ergo-V11.jpg", "Maker picture, three-quarter view"),
    ("K1", "photo/pioneerdj_ddj-ergo-k_1.png", "Black version from straight above"),
    ("K2", "photo/pioneerdj_ddj-ergo-k_2.png", "Black version without its two legs, low front view: rubber feet, phones recess"),
    ("K3", "photo/pioneerdj_ddj-ergo-k_3.png", "Black version, rear straight on"),
    ("K4", "photo/pioneerdj_ddj-ergo-k_4.png", "Black version from the right: jog wheel and keys close"),
    ("UOWN", A + "6456002.jpg", "Owner's photo of a white unit without power, 4032 px: colours, keys, caps"),
    ("UTOP", MP + "37ef6c41-4271-42d3-bc60-3bb0df3169b0.jpg", "Used white unit from above without power"),
    ("UREAR", MP + "78f62364-faee-4022-9c1b-e7ae95de03d9.jpg", "Used white unit from behind: rear panel, recess, legs"),
    ("UBOX", MP + "520fdd38-363a-4706-9500-4b92c7ada4ff.jpg", "Its box: the unit standing slanted on its two legs over a laptop"),
    ("ULIT", MP + "594fb7ab-1b15-4870-8483-dd616b9385cf.jpg", "Used white unit with light"),
    ("UDARK", MP + "6310ecc3-06d2-4dc5-b45e-d20a0a1602f9.jpg", "Used white unit in the dark: colours of the light"),
    ("UMP", MP + "44e0a565-8ab9-4a11-8ea8-1be85ff37489.jpg", "Used white unit from above, turned half round"),
    ("RREAR", "photo/digitaldjtips_pioneer-ddj-ergo-v-review-rear.jpg", "Review photo: rear panel close, screws"),
    (
        "RKEYS",
        "photo/digitaldjtips_pioneer-ddj-ergo-v-review-sample-cues1.jpg",
        "Review photo: keys without light, dots round the knobs",
    ),
    ("UKREAR", MP + "0d5c604e-6560-43e8-99ff-8f16fec90381.jpg", "Used black unit held up: rear, legs, part of the underside"),
    ("UK1", A + "5907686.jpg", "Used black unit: rear label, end of the rear wall"),
    ("UK2", A + "5907687.jpg", "Used black unit: rear sockets and knobs"),
    ("UKTOP", MP + "59e56f42-5c7a-4cbc-abd8-6b195c3d29c1.jpg", "Used black unit from above"),
    ("UKD", MP + "25ae01fb-71f0-45ce-b014-a91372596751.jpg", "Used black unit: right deck, shaft of SAMPLE VOL without its knob"),
):
    P.source(k, f, title=t, **(dict(tag="photo", tol=0.35) if k == "TOP" else dict(tag="photo", tol=0.3) if k == "REAR" else {}))
T = P.drawing("work/p14.json", "M14")
B = P.drawing("work/p13r.json", "M13R")
FR = P.drawing("work/p13f.json", "M13F")
TW = json.load(open(f"{P.raw}/work/twins.json"))
F = lambda n: T[f"F{n}"]
R = lambda n: B[f"F{n}"]

# ---- body: heights in the two drawings count from the foot of the legs; the rubber under it is not drawn ------------------
RUB = 1.2  # 103.2 published less 102.0 drawn
zf = lambda z, how, tol=0.15: drw(round(z + RUB, 2), "M13F", how + ", drawn height + 1.2 for the rubber under the legs", tol)
W, D = pub(554.8, "M31"), pub(279.8, "M31")
H, FOOT = zf(82.70, "face of the panel"), zf(40.24, "lower edge of the case")
BLACK, WHITE, CASE, TAG, INK, RED = "#1d1e20", "#ecece8", "#f1f1ee", "#d6d6d2", "#141415", "#c3202c"
P.identity = dict(
    brand="Pioneer",
    model="DDJ-ERGO-V",
    maker="Pioneer Corporation (now AlphaTheta)",
    category="controller",
    decks=4,
    mixer_channels=2,
    year_released=pub(2011, "UBOX", "box of the unit: software from December 2011"),
    status="discontinued",
    naming='Show as "in the style of a compact 2-channel DJ controller"; never as the maker\'s product.',
    colours=[
        "white case, black panel, silver jog plates (this packet)",
        "black, called LIMITED or -K: same pieces, other colours and words",
    ],
)
FEET = [[90, 240], [465, 240]]  # the two that are seen; two more sit above the legs
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(41.0, "M14", "round corner of the outline", 3),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(103.2, "M31", "with the two legs, to the pointers of the knobs"),
        weight_kg=pub(2.9, "M31"),
    ),
    measured=dict(
        outline=dict(
            note="no straight sides: the ends bow out by 3.5 mm and front and rear by 3.8 mm; the true outline is in the profile of the chassis"
        ),
        wall_lean_mm=drw(9.6, "M13F", "each end leans in from z 81 to z 46", 0.2),
        panel_w=drw(545.0, "M14", "outline of the panel", 0.2),
        slant=dict(
            how="on a table the unit tips forward until its front rubber feet touch: legs at the rear 41.4 mm, front feet 38 mm above the plane used here",
            angle_deg=est(9.5, "from the depth between legs and front feet", 1.5),
        ),
    ),
    feet=dict(
        count=6,
        shape="two legs at the rear, 41 mm high, each held by one screw, with a rubber pad; four small rubber feet under the tray for use without the legs: two near the front edge, two at the rear above the legs, where the legs hide them",
        centres_mm=[[46.0, 35.5], [508.8, 35.5]] + [list(v) for v in FEET],
        note="All heights in this packet count from the bottom of the legs with the case level, as in the maker's drawings and in the published height. In use the unit leans: see measured.slant.",
    ),
    engine=dict(
        body_color=CASE,
        face_color=CASE,
        top_color=BLACK,
        legend_color=WHITE,
        legend_dim_color=TAG,
        top_roughness=0.45,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(part="control panel", material="ABS (est)", finish="black, satin, fine band of gloss dots", color=BLACK, src="UOWN"),
    dict(part="chassis and legs", material="ABS (est)", finish="white, high gloss", color=CASE, src="UREAR"),
    dict(
        part="jog plate",
        material="metal sheet (est aluminium)",
        finish="rear half silver, front half dark, circular hairlines",
        color="#cfd0ce",
        src="UOWN",
    ),
    dict(part="jog dial", material="clear smoky plastic", finish="gloss, light from below", color="#6c6f70", src="UOWN"),
]
P.specs = dict(
    power="USB bus, DC 5 V, 500 mA",
    weight_kg=2.9,
    jog="2, touch and turn",
    software="Virtual DJ LE; Serato DJ Intro; Traktor LE 2 (black version)",
)
P.io = [
    dict(panel="rear", what="MASTER OUT 1, 6.3 mm TRS", count=2),
    dict(panel="rear", what="MASTER OUT 2, RCA", count=2),
    dict(panel="rear", what="MIC, 6.3 mm", count=1),
    dict(panel="rear", what="AUX IN, RCA", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="front", what="PHONES 6.3 mm and 3.5 mm", count=2),
]
P.check("depth of the top drawing at the published width", 280.06, 279.8, "M31", 0.5)
P.check(
    "height of the front drawing at the published width; the rubber under the legs, 1.2 mm, is not drawn",
    102.02,
    103.2,
    "M31",
    1.5,
)
P.check("height of the rear drawing at the published width", 102.06, 103.2, "M31", 1.5)
P.check("jog wheel middle in the front drawing (122.3) against the top drawing", 122.3, 122.73, "M14", 0.5)
P.check("small knob: skirt in the rear drawing (13.0) against the top drawing", 13.01, 13.01, "M14", 0.3)

# ---- outlines: a quarter of each, mirrored ---------------------------------------------------------------------------------
Q_CASE = [
    [277.4, 0.0],
    [277.3, 14.1],
    [277.0, 28.2],
    [276.2, 50.5],
    [275.3, 65.9],
    [274.3, 80.5],
    [273.2, 93.0],
    [271.9, 103.6],
    [270.8, 108.3],
    [269.5, 111.6],
    [268.0, 115.0],
    [267.0, 116.7],
    [264.8, 120.0],
    [261.9, 123.5],
    [258.1, 127.1],
    [256.0, 128.7],
    [253.8, 130.2],
    [251.3, 131.6],
    [248.7, 132.8],
    [246.0, 133.9],
    [243.0, 134.8],
    [239.8, 135.5],
    [236.4, 136.0],
    [232.8, 136.2],
    [172.0, 137.9],
    [107.1, 139.2],
    [55.7, 139.8],
    [0.0, 140.0],
]
Q_PANEL = [
    [272.5, 0.0],
    [272.2, 18.2],
    [271.9, 32.8],
    [271.3, 49.5],
    [270.8, 59.8],
    [270.2, 70.0],
    [269.1, 84.1],
    [268.0, 95.7],
    [267.1, 103.0],
    [266.4, 105.9],
    [264.9, 110.2],
    [262.8, 114.3],
    [261.1, 116.9],
    [258.5, 120.0],
    [256.8, 121.7],
    [254.9, 123.4],
    [252.9, 124.9],
    [250.8, 126.3],
    [248.6, 127.5],
    [246.2, 128.6],
    [243.7, 129.5],
    [241.2, 130.3],
    [238.5, 130.8],
    [235.7, 131.2],
    [232.8, 131.3],
    [172.0, 132.9],
    [107.1, 134.2],
    [55.7, 134.9],
    [0.0, 135.15],
]
Q_TOP = [
    [271.6, 0.0],
    [271.3, 17.4],
    [271.0, 31.8],
    [270.4, 48.4],
    [269.9, 58.7],
    [268.2, 82.9],
    [267.2, 94.6],
    [266.1, 102.8],
    [265.3, 105.9],
    [263.8, 110.0],
    [261.9, 113.7],
    [259.8, 116.7],
    [257.5, 119.6],
    [255.5, 121.5],
    [252.2, 124.1],
    [248.6, 126.3],
    [244.8, 128.0],
    [240.8, 129.2],
    [236.4, 130.0],
    [231.9, 130.3],
    [171.4, 131.9],
    [106.9, 133.2],
    [55.7, 133.9],
    [0.0, 134.1],
]


def full(q, off=0.0):
    q = [[max(x - off, 0) if x else 0, max(y - off, 0) if y else 0] for x, y in q]
    a = q + [[-x, y] for x, y in q[-2::-1]]
    return [[round(x, 2), round(y, 2)] for x, y in a + [[-x, -y] for x, y in a[1:-1]]]


HW, HD = 277.4, 140.03
cx, cy = lambda x: round(float(x) - HW, 2), lambda y: round(float(y) - HD, 2)
rear = lambda x: round(HW - float(x), 2)
# half of the front outline: out from the middle, height over the lower edge of the case
SIDE = [
    [261.06, 0],
    [262.3, 4.63],
    [262.73, 4.93],
    [267.8, 5.7],
    [268.2, 6.1],
    [269.6, 9.65],
    [271.3, 14.63],
    [273.37, 21.23],
    [274.7, 26.06],
    [275.73, 30.36],
    [276.85, 35.64],
    [277.4, 40.0],
    [277.4, 41.15],
    [276.6, 41.5],
]
FRONTO = [[-x, z] for x, z in SIDE] + [[x, z] for x, z in SIDE[::-1]]
# front and rear wall: the same curve, as much as the pictures show
YF = dict(front=1.17, rear=1.0, plate=16.5)  # times the lean of the ends: front from UOWN, rear from UREAR


def wall(k, s):
    return [[round(s * (HD - (277.4 - x) * k), 2), z] for x, z in SIDE]


def lean_at(deg):  # the outline seen from another side: the round corners lean in as well
    c, n = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    reach, k = max(x * c + y * n for x, y in Q_CASE), c * c + n * n * 1.1
    return [[round(-(reach - (277.4 - x) * k), 2), z] for x, z in SIDE] + [
        [round(reach - (277.4 - x) * k, 2), z] for x, z in SIDE[::-1]
    ]


SIDEO = wall(YF["front"], 1) + wall(YF["rear"], -1)[::-1]
PLATE = YF["plate"]  # y of the rear panel behind the middle of the rear edge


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


B0 = 40.24  # lower edge of the case in the drawings
rz_ = lambda z: round(z - B0, 2)

# ---- case ----------------------------------------------------------------------------------------------------------------
hole = lambda x, z, dia, deep=9: dict(cut=True, cyl=[dia, deep + 4], at=[cx(x), -HD + PLATE + deep, rz_(z)], axis=[0, -1, 0])
JX = [float(F(38).x), float(F(65).x)]
JY = float(F(38).y)
P.part(
    "chassis",
    "Case: white shell with its lower step",
    "chassis",
    dict(w=W, d=D, h=drw(41.5, "M13F", "z 40.24 to 81.7 in the drawing", 0.2)),
    dims=dict(
        step_h=drw(4.93, "M13F", "lower step, set back by 5 mm", 0.15),
        recess_w=drw(444.2, "M13R", "opening in the rear wall", 0.2),
        recess_h=drw(34.5, "M13R", "opening in the rear wall", 0.2),
        recess_corner_r=drw(5.0, "M13R", "opening", 0.5),
        recess_deep=photo(PLATE, "UREAR", "29 marks on knobs and words fitted together with the unknown depth: 16.5", 1.5),
        phones_w=drw(46.5, "M13F", "recess round the phones sockets", 0.2),
        phones_h=drw(23.3, "M13F", "recess round the phones sockets", 0.2),
        wall=est(2.5, "usual shell", 0.8),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14+M13F+M13R",
        tol=0.8,
        base="lower edge of the case",
        solids=[
            dict(
                xy=full(Q_CASE),
                h=41.5,
                within=[
                    dict(pts=FRONTO, d=300),
                    dict(side=SIDEO, w=600),
                    *[dict(pts=lean_at(a), d=700, turn=a * k) for a in (18, 36, 54, 72) for k in (1, -1)],
                ],
            ),
            dict(cut=True, xy=full(Q_PANEL, -0.3), h=10, at=[0, 0, 39.9]),
            dict(cut=True, xy=full(Q_PANEL, 7), h=26, at=[0, 0, 14.6]),
            dict(cut=True, xy=full(Q_PANEL, 18), h=20, at=[0, 0, 2.6]),
            dict(
                xy=[[-226, -HD + PLATE + 0.1], [226, -HD + PLATE + 0.1], [226, -HD + PLATE + 3], [-226, -HD + PLATE + 3]],
                h=38.5,
                at=[0, 0, 0.5],
            ),
            dict(cut=True, pts=[[x, z + rz_(57.48)] for x, z in rr(444.2, 34.5, 5.0)], d=2 * PLATE, at=[0, -HD, 0]),
            dict(cut=True, pts=[[x, z + rz_(60.7)] for x, z in rr(46.5, 23.3, 11.6)], d=60, at=[cx(75.13), HD, 0]),
            *[hole(R(i).x, 57.0, 12.4) for i in (737, 745, 753)],
            *[hole(R(i).x, 57.0, 10.2) for i in (722, 731, 866, 871)],
            *[hole(R(i).x, 57.0, 7.6) for i in (6, 9)],
            dict(cut=True, box=[13.1, 13.2, 12], at=[cx(R(881).x), -HD + PLATE + 8, rz_(55.62)], axis=[0, -1, 0]),
            dict(cut=True, box=[2.9, 6.6, 12], at=[cx(R(882).x), -HD + PLATE + 8, rz_(57.78)], axis=[0, -1, 0]),
            *[
                dict(cut=True, box=[13.0, 7.7, 12], at=[cx(R(i).x), -HD + PLATE + 8, rz_(55.3)], axis=[0, -1, 0])
                for i in (7, 799)
            ],
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=CASE,
    finish="white, high gloss",
    maker_part="DNK6005",
    detail=[
        "Seen from above no side is straight: ends, front and rear bow out by 3.5 to 3.8 mm; round corners of about 41 mm.",
        "The walls lean in towards the floor in a slow curve, 9.6 mm at each end; below them runs a second step, 5 mm high and 5 mm further in.",
        "The rear wall has a wide opening with round corners; the rear panel stands upright in it.",
        "Front left: an oblong recess with round ends for the two phones sockets; its lower side is open to the light.",
        "Black version: the same piece in black, fine grain.",
    ],
    refs=[
        ("M14", "outline from above"),
        ("M13F", "front"),
        ("M13R", "rear"),
        ("REAR", "rear of the white version"),
        ("UREAR", "real unit from behind"),
        ("V1", "front and right end"),
        ("K2", "front, low"),
        ("S48", "number 11, from inside"),
    ],
    build=[
        "Raise the outline, cut it with the front outline and with the leaning front and rear wall.",
        "Open the rear, set the rear panel into it.",
        "Cut the phones recess.",
        "High gloss white.",
    ],
    unknown=["wall thickness", "ribs inside"],
)
P.part(
    "top_cover",
    "Control panel",
    "plate",
    dict(
        w=drw(545.0, "M14", "outline of the panel", 0.2),
        d=drw(270.3, "M14", "outline of the panel", 0.2),
        h=drw(2.4, "M13F", "stands 0.9 above the rim of the case; lower part inside, est", 0.5),
    ),
    dims=dict(edge_bevel=drw(1.0, "M13F", "sloped edge", 0.2), stands_above_case=drw(0.9, "M13F", "z 81.8 to 82.7", 0.15)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14+M13F",
        tol=0.2,
        base="2.4 below the face",
        solids=[dict(xy=full(Q_PANEL), h=1.9), dict(xy=full(Q_TOP), h=2.4)],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=BLACK,
    finish="black, satin; between y 91 and 157 a field of fine gloss dots over the whole width",
    maker_part="DNK6000",
    detail=[
        "Its edge stands 0.9 mm proud of the white case and is sloped.",
        "Dot field: staggered dots, about 1.5 mm apart, darker and glossier than the panel, fading out at the front and rear edge of the band; visible only in slanting light. Make it as a texture.",
    ],
    refs=[
        ("M14", "outline and openings"),
        ("TOP", "words of the white version"),
        ("UOWN", "real unit"),
        ("V3", "dot field"),
        ("S50", "number 28, from below"),
    ],
    build=["Plate with a sloped edge, cut the openings from assembly.json.", "Print.", "Gloss dots as a texture."],
    unknown=["thickness"],
)
P.part(
    "rear_panel",
    "Rear panel sheet",
    "panel",
    dict(
        w=drw(439.5, "M13R", "thin line round the sheet", 0.2),
        d=est(0.5, "sheet or foil", 0.3),
        h=drw(30.6, "M13R", "thin line round the sheet", 0.2),
    ),
    dims=dict(corner_r=drw(3.0, "M13R", "corner", 0.4)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13R",
        tol=0.2,
        base="lower edge of the sheet",
        solids=[dict(pts=[[x, z + 15.3] for x, z in rr(439.5, 30.57, 3.0)], d=0.5)]
        + [
            dict(cut=True, cyl=[dia, 4], at=[cx(R(i).x), 2, 57.0 - 42.23], axis=[0, -1, 0])
            for i, dia in (
                (737, 12.8),
                (745, 12.8),
                (753, 12.8),
                (722, 10.6),
                (731, 10.6),
                (866, 10.6),
                (871, 10.6),
                (6, 8.07),
                (9, 8.07),
            )
        ]
        + [
            dict(cut=True, box=[w, h, 4], r=r, at=[cx(R(i).x), 2, z - 42.23], axis=[0, -1, 0])
            for i, w, h, r, z in (
                (881, 13.07, 13.2, 0.5, 55.62),
                (882, 2.86, 6.63, 0.4, 57.78),
                (7, 16.2, 12.2, 2.0, 55.37),
                (799, 16.0, 12.1, 2.0, 55.06),
            )
        ],
    ),
    look=dict(type="plate"),
    material="sheet, white",
    colour="#eceeee",
    finish="fine metallic grain, satin",
    maker_part="DAH2864",
    refs=[("M13R", "openings"), ("REAR", "print and colour"), ("UREAR", "real unit"), ("S48", "number 19")],
    build=["Flat sheet with openings.", "Grey print."],
)
LEGO = [
    [18.63, 40.27],
    [21.68, 31.36],
    [24.11, 25.05],
    [27.68, 17.44],
    [34.0, 4.85],
    [37.44, 1.36],
    [38.89, 0.60],
    [43.72, 0.14],
    [53.2, 0.0],
    [54.0, 0.31],
    [54.26, 1.08],
    [54.26, 40.27],
]
P.part(
    "phones_floor",
    "Floor of the phones recess (moulded in one with the case)",
    "panel",
    dict(w=drw(46.5, "M13F", "recess", 0.2), d=est(2.0, "wall of the case", 1), h=drw(23.3, "M13F", "recess", 0.2)),
    dims=dict(hole_635=drw(10.9, "M13F", "round the socket", 0.2), hole_35=drw(6.7, "M13F", "round the socket", 0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13F",
        tol=0.3,
        base="lower edge",
        solids=[
            dict(pts=[[x, z + 11.65] for x, z in rr(46.5, 23.3, 11.6)], d=2.0),
            dict(cut=True, cyl=[10.9, 8], at=[-12.57, 4, 10.55], axis=[0, -1, 0]),
            dict(cut=True, cyl=[6.7, 8], at=[12.52, 4, 10.55], axis=[0, -1, 0]),
        ],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=CASE,
    finish="white, gloss",
    detail=["On the white version the recess is white with grey word."],
    refs=[("M13F", "outline and sockets"), ("V1", "white recess"), ("K2", "straight on, black version")],
    build=["Outline with two holes; join it with the case."],
    unknown=["how deep it lies"],
)
LEGSIDE = [
    [-21.5, 40.3],
    [21.5, 40.3],
    [19.5, 27.0],
    [14.5, 13.0],
    [11.0, 1.2],
    [9.8, 0],
    [-7.0, 0],
    [-8.2, 1.2],
    [-12.0, 13.0],
]  # y from the middle of the leg, height
P.part(
    "leg",
    "Leg, left (the right one is its mirror picture)",
    "foot",
    dict(
        w=drw(35.6, "M13F", "x 18.6 to 54.3", 0.15),
        d=photo(43.0, "UREAR", "top end, fitted camera", 4),
        h=drw(40.27, "M13F", "leg without its rubber", 0.15),
    ),
    dims=dict(foot_w=drw(20.0, "M13F", "flat end", 0.5), screw=est(8, "one screw M3 from below", 2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13F+S48",
        tol=1.0,
        base="lower end of the leg",
        solids=[dict(pts=[[round(x - 36.45, 2), z] for x, z in LEGO], d=43.0, within=dict(side=LEGSIDE, w=60))],
    ),
    look=dict(type="foot"),
    material="ABS (est), white",
    colour=CASE,
    finish="white, high gloss",
    maker_part="DNK6007 (left), DNK6006 (right)",
    detail=[
        "Follows the curve of the case on its outer side; upright on its inner side.",
        "Can be taken off with one screw: then the unit lies flat on its four rubber feet.",
    ],
    refs=[("M13F", "outline"), ("REAR", "from behind"), ("UREAR", "real unit"), ("S48", "numbers 22 and 23")],
    build=["Front outline and side outline, body both share.", "Mirror for the right side."],
    unknown=["depth from front to rear", "inside"],
)
P.part(
    "leg_right",
    "Leg, right",
    "foot",
    dict(
        w=drw(35.6, "M13F", "x 500.2 to 535.9", 0.15),
        d=photo(43.0, "UREAR", "as the left leg", 4),
        h=drw(40.27, "M13F", "leg without its rubber", 0.15),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13F+S48",
        tol=1.0,
        base="lower end of the leg",
        solids=[dict(pts=[[round(36.45 - x, 2), z] for x, z in LEGO[::-1]], d=43.0, within=dict(side=LEGSIDE, w=60))],
    ),
    look=dict(type="foot"),
    material="ABS (est), white",
    colour=CASE,
    finish="white, high gloss",
    maker_part="DNK6006",
    refs=[("M13F", "outline"), ("REAR", "from behind")],
    build=["Mirror picture of the left leg."],
)
P.part(
    "leg_rubber",
    "Rubber pad under a leg",
    "foot",
    dict(
        w=drw(12.3, "REAR", "black pad", 0.5),
        d=est(12.0, "about square in the exploded view", 2),
        h=est(1.2, "1.1 mm on the rear picture; closes the published height", 0.2),
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#17181a",
    finish="matt",
    maker_part="VEB1349",
    refs=[("REAR", "under both legs"), ("S48", "number 12")],
    build=["Flat pad."],
)
P.part(
    "foot",
    "Rubber foot under the tray",
    "foot",
    dict(
        w=drw(10.7, "M13F", "x 39.2 to 49.9", 0.2),
        d=est(10.7, "square in the exploded view", 1),
        h=drw(3.0, "M13F", "z 37.25 to 40.27", 0.15),
    ),
    dims=dict(lower_w=drw(8.0, "M13F", "lower face", 0.2), knob_h=drw(0.8, "M13F", "round middle below it", 0.15)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13F",
        tol=0.3,
        base="lower face",
        solids=[
            dict(
                pts=[[-4.0, 0], [4.0, 0], [4.8, 2.4], [5.35, 3.0], [-5.35, 3.0], [-4.8, 2.4]],
                d=10.7,
                within=dict(side=[[-4.0, 0], [4.0, 0], [4.8, 2.4], [5.35, 3.0], [-5.35, 3.0], [-4.8, 2.4]], w=20),
            ),
            dict(rz=[[0, -0.78], [1.6, -0.66], [2.7, 0], [0, 0]]),
        ],
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#17181a",
    finish="matt",
    maker_part="DEB1996 (H6)",
    refs=[
        ("M13F", "under the front edge"),
        ("K2", "two of them under the front"),
        ("REAR", "two of them behind"),
        ("S48", "number 7"),
    ],
    build=["Small block with leaning sides."],
)
P.part(
    "screw_rear",
    "Screw of the rear panel, M3 x 8",
    "screw",
    dict(dia=photo(6.3, "REAR", "head", 0.3), h=est(1.8, "pan head", 0.4)),
    dims=dict(cross_len=photo(3.4, "REAR", "cross", 0.3)),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[
            dict(rz=[[0, 0], [3.15, 0], [3.0, 0.9], [2.0, 1.6], [0, 1.8]]),
            dict(cut=True, box=[3.4, 0.8, 2], at=[0, 0, 0.8]),
            dict(cut=True, box=[0.8, 3.4, 2], at=[0, 0, 0.8]),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#7b7e80",
    finish="zinc",
    maker_part="PBZ30P080FTC",
    refs=[("REAR", "two heads"), ("RREAR", "close"), ("S48", "number 33")],
    build=["Pan head with a cross."],
)
P.part(
    "leg_screw",
    "Screw of a leg, M3 x 8",
    "screw",
    dict(dia=est(6.0, "usual head", 1), h=est(2.0, "pan head", 0.5)),
    look=dict(type="screw"),
    material="steel, black",
    colour="#1b1b1c",
    finish="black",
    maker_part="PMB30P080FTB",
    refs=[("S48", "number 34, one in each leg, from below"), ("S49", "part number")],
    build=["Pan head with a cross, deep in the leg."],
    unknown=["how deep it lies in the leg"],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
KH = photo(
    1.0, "RKEYS", "front face of the ON key against its depth gives 1.2; plane sweep of the key figures on V1 gives 0.4", 0.4
)
OFF = "#9a9ea0"
LR, LY, DARK = "#ff2436", "#ffb21e", "#131416"


def key(pid, name, w, d, op, lit, field, maker, refs, detail, x=None):
    P.part(
        pid,
        name,
        "button",
        dict(w=w, d=d, h=KH, corner_r=drw(0.5, "M14", "corner", 0.2)),
        dims=dict(
            opening_w=op.w,
            opening_d=op.h,
            opening_corner_r=op.r or 1.0,
            top_w=drw(field[0] + 0.65, "M14", "upper edge of the slope", 0.2),
            top_d=drw(field[1] + 0.65, "M14", "upper edge of the slope", 0.2),
        ),
        look=dict(type="button", style="plain", **({"light": lit} if lit else {})),
        profile=dict(
            kind="solids",
            c="drw",
            src="M14+V1",
            tol=0.2,
            base="top face",
            solids=[
                dict(
                    inset=[[0, 0], [0, 0.5], [0.75, float(KH)]],
                    w=float(w),
                    d=float(d),
                    r=0.6,
                    colour=lit or "#2b2c2e",
                    **(dict(glow=0.5) if lit else {}),
                )
            ]
            + [dict(xy=x or rr(*field, 0.15), h=0.03, at=[0, 0, float(KH) - 0.01], colour=DARK)],
        ),
        material="milky plastic, dark printed field" if lit else "plastic, black",
        colour=lit or "#2b2c2e",
        finish="satin",
        light=(
            dict(
                colour=lit,
                where="sloped rim and sign; the field stays dark",
                off=f"milky grey rim ({OFF}), dark field, grey sign",
            )
            if lit
            else None
        ),
        maker_part=maker,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key over a tact switch", 0.3)),
        detail=detail,
        refs=[("M14", "opening, slope and field"), ("TOP", "lit"), ("UOWN", "without light"), *refs],
        build=["Block with sloped sides.", "Dark field on the top."],
    )


LENS = [[-5.1, -2.67], [5.1, -2.67], [5.1, 2.67], [-5.1, 2.67]]
FIELD = [
    [-4.95, -1.75],
    [-3.4, -2.2],
    [0, -2.35],
    [3.4, -2.2],
    [4.95, -1.75],
    [4.95, 1.75],
    [3.4, 2.2],
    [0, 2.35],
    [-3.4, 2.2],
    [-4.95, 1.75],
]
k1w, k1d = drw(11.95, "M14", "key inside its opening", 0.15), drw(7.0, "M14", "key inside its opening", 0.15)
key(
    "key_wide",
    "Key 12 x 7 mm, red light (FX, SAMPLER, HOT CUE)",
    k1w,
    k1d,
    F(449),
    LR,
    (10.2, 5.3),
    "DAC2785, DAC2792 to DAC2794 (four keys in one piece)",
    [("RKEYS", "close"), ("K4", "lit, close")],
    ["Dark field with slightly round upper and lower side.", "Black version: SAMPLER keys orange."],
    FIELD,
)
key("key_sync", "SYNC key", k1w, k1d, F(134), LR, (10.2, 5.3), "DAC2791", [("V1", "lit")], ["Square dark field."])
key(
    "key_small",
    "Key 7 x 7 mm, red light",
    drw(7.0, "M14", "F1801", 0.15),
    k1d,
    F(578),
    LR,
    (5.33, 5.4),
    "DAC2795 to DAC2797, DAC2798, DAC2799, DAC2801",
    [("V1", "lit")],
    ["Deck, FX, F2, F3, FUNCTION and CUE keys."],
)
key(
    "key_amber",
    "Key 7 x 7 mm, yellow light (decks C and D)",
    drw(7.0, "M14", "F1801", 0.15),
    k1d,
    F(578),
    LY,
    (5.33, 5.4),
    "DAC2800, DAC2801",
    [("V1", "lit")],
    ["As the red key; shines yellow."],
)
key(
    "key_load",
    "LOAD key",
    drw(7.05, "M14", "F548", 0.15),
    drw(7.05, "M14", "F548", 0.15),
    F(547),
    None,
    (5.96, 6.04),
    "DAC2663",
    [("UOWN", "close")],
    ["Black, plain; a white frame is printed round it."],
)


def disc(pid, name, dia, op, top, h, lit, maker, col, rz, extra, refs, detail, how=None):
    P.part(
        pid,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(opening_dia=op, top_dia=top),
        look=dict(type="button", style="dome", **({"light": lit} if lit else {})),
        light=dict(colour=lit, where=how, off=OFF) if lit else None,
        profile=dict(kind="solids", c="drw", src="M14+M13F", tol=0.25, base="top face", solids=[dict(rz=rz)] + extra),
        material="plastic",
        colour=col,
        finish="satin",
        maker_part=maker,
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "key over a tact switch", 0.3)),
        detail=detail,
        refs=[("M14", "circles"), ("TOP", "from above"), ("UOWN", "real unit"), *refs],
        build=["Round key with a bevel, in a dark round opening."],
    )


SILV = "#dcdddc"
BH = drw(0.56, "M13F", "z 83.26, face of PLAY and CUE in the front drawing", 0.15)
dot = lambda y: dict(cyl=[2.06, 0.04], at=[0, y, 0.54], colour=LR, glow=1.0)
disc(
    "key_play",
    "PLAY/PAUSE key",
    F(66).dia,
    F(72).dia,
    F(73).dia,
    BH,
    LR,
    "DXA2252 (PLAY, CUE and SHIFT in one set)",
    SILV,
    [[0, -0.6], [12.6, -0.6], [12.6, 0.1], [11.6, 0.5], [0, 0.56]],
    [dot(-8.93)],
    [("S50", "number 29")],
    ["Silver-white face; small red lamp at the rear edge.", "Black version: hairline metal face."],
    "small round lamp in the face",
)
disc(
    "key_cue",
    "CUE key",
    F(78).dia,
    F(81).dia,
    F(82).dia,
    BH,
    LR,
    "DXA2252 (set)",
    SILV,
    [[0, -0.6], [10.85, -0.6], [10.85, 0.1], [10.0, 0.5], [0, 0.56]],
    [dot(-7.7)],
    [],
    ["Silver-white face; small red lamp at the rear edge."],
    "small round lamp in the face",
)
disc(
    "key_shift",
    "SHIFT key",
    F(194).dia,
    F(196).dia,
    F(197).dia,
    BH,
    None,
    "DXA2252 (set)",
    SILV,
    [[0, -0.6], [5.98, -0.6], [5.98, 0.1], [5.68, 0.5], [0, 0.56]],
    [],
    [],
    ["Silver-white face with a dark word field."],
)
disc(
    "key_dome",
    "IN and OUT key",
    F(571).dia,
    F(570).dia,
    est(5.0, "round all over", 1),
    photo(1.5, "V3", "round dome", 0.4),
    LR,
    "DAC2783",
    "#ff3348",
    [[0, 0], [4.15, 0], [4.15, 0.3], [3.7, 0.9], [2.6, 1.35], [1.3, 1.5], [0, 1.52]],
    [],
    [("V3", "close, lit")],
    ["Round dome without a sign.", "Black version: orange."],
    "whole key",
)
P.part(
    "key_ring",
    "VINYL and KEYLOCK key with a light ring",
    "button",
    dict(dia=F(538).dia, h=photo(1.2, "V3", "flat dome", 0.4)),
    dims=dict(opening_dia=F(535).dia, top_dia=F(539).dia, sign_dia=drw(2.8, "M14", "small circle in the middle", 0.2)),
    look=dict(type="button", style="dome", light=LR),
    light=dict(colour=LR, where="thin ring and round sign", off="ring and sign grey"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14+TOP",
        tol=0.25,
        base="top face",
        solids=[
            dict(cyl=[8.5, 0.4], at=[0, 0, 0], colour=LR, glow=0.8),
            dict(rz=[[0, 0], [3.7, 0], [3.65, 0.55], [2.9, 1.0], [1.4, 1.18], [0, 1.2]], colour="#1a1b1d"),
            dict(cyl=[2.2, 0.06], at=[0, 0, 1.13], colour=LR, glow=0.8),
        ],
    ),
    material="plastic, black over milky",
    colour="#1a1b1d",
    finish="satin",
    maker_part="DAC2806",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key over a tact switch", 0.3)),
    refs=[("M14", "circles"), ("TOP", "lit"), ("UOWN", "without light"), ("V3", "close")],
    build=["Black flat dome in a milky ring."],
)

# ---- knobs: heights over the panel are the drawn height less 82.70 ----------------------------------------------------------
fz = lambda v, how, tol=0.15: drw(round(v - 82.70, 2), "M13F", how, tol)


def fluted(rz, r0, z0, r1, z1, dia, turn=0.0, n=12, colour="#0d0d0e", skip=()):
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


rib = lambda pts, w=1.1: dict(pts=[[round(-a, 2), b] for a, b in pts], d=w, turn=90, colour="#f2f2f2")
shaft = lambda h: dict(cyl=[5.9, h], at=[0, 0, 0], colour="#8c8c8c", metal=True)
KR = [("M13F", "from the front"), ("M14", "plan"), ("REAR", "from behind"), ("UOWN", "real unit")]
P.part(
    "knob_l",
    "Knob with pointer, large",
    "knob",
    dict(
        dia=drw(12.3, "M13F", "over the skirt", 0.15),
        skirt_dia=F(1087).dia,
        h=fz(101.57, "flat top"),
        top_dia=drw(9.1, "M13F", "flat top", 0.2),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2a2a2a", body_color="#0d0d0e", ribs=12),
    dims=dict(
        gap=fz(84.25, "under the skirt"),
        pointer_top=fz(102.01, "pointer stands proud"),
        groove_w=drw(1.9, "M13R", "groove", 0.15),
        groove_count=drw(12, "M13R", "spacing of the grooves", 0),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13F+M13R",
        tol=0.15,
        base="top face",
        solids=fluted(
            [[0, 1.55], [7.5, 1.55], [7.5, 2.36], [6.15, 3.16], [6.0, 5.12], [5.19, 18.25], [4.55, 18.87], [0, 18.87]],
            5.55,
            4.4,
            4.6,
            18.87,
            2.0,
            skip=(0,),
        )
        + [
            shaft(2.2),
            rib(
                [
                    (6.1, 3.1),
                    (6.5, 3.3),
                    (6.25, 5.2),
                    (5.45, 18.3),
                    (5.0, 19.1),
                    (4.6, 19.31),
                    (-0.6, 19.31),
                    (-0.6, 18.7),
                    (4.4, 18.7),
                    (5.0, 12),
                ]
            ),
        ],
    ),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black, white pointer",
    maker_part="DAA1284",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual, gap of the printed dots", 10)),
    detail=[
        "Skirt floats 1.5 mm over the panel on a bright shaft.",
        "White pointer from the middle of the top over the edge and down to the skirt.",
        "Circular hairlines on the flat top.",
    ],
    refs=KR + [("S48", "number 16")],
    build=["Turn the outline.", "Cut the grooves with round lower ends.", "Add the pointer."],
)
P.part(
    "knob_s",
    "Knob with pointer, small",
    "knob",
    dict(
        dia=drw(9.3, "M13R", "over the skirt", 0.15),
        skirt_dia=F(1940).dia,
        h=fz(96.49, "flat top"),
        top_dia=drw(6.4, "M13R", "flat top", 0.2),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2a2a2a", body_color="#0d0d0e", ribs=12),
    dims=dict(
        gap=fz(83.98, "under the skirt"), pointer_top=fz(97.0, "pointer stands proud"), groove_w=drw(1.3, "M13R", "groove", 0.15)
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13R",
        tol=0.15,
        base="top face",
        solids=fluted(
            [[0, 1.28], [6.5, 1.28], [6.5, 2.51], [4.65, 3.1], [4.38, 5.0], [3.7, 13.29], [3.2, 13.79], [0, 13.79]],
            4.05,
            4.7,
            3.2,
            13.79,
            1.35,
            skip=(0,),
        )
        + [
            shaft(2.0),
            rib(
                [
                    (4.6, 3.0),
                    (4.9, 3.2),
                    (4.65, 5.0),
                    (3.95, 13.3),
                    (3.6, 14.0),
                    (3.2, 14.3),
                    (-0.4, 14.3),
                    (-0.4, 13.6),
                    (3.0, 13.6),
                    (3.6, 9),
                ],
                0.9,
            ),
        ],
    ),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black, white pointer",
    maker_part="DAA1262",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual, gap of the printed dots", 10)),
    refs=KR + [("S48", "number 14")],
    build=["As the large knob."],
)
P.part(
    "knob_enc",
    "AUTO LOOP and SAMPLE VOL knob without pointer",
    "encoder",
    dict(
        dia=drw(12.2, "M14", "middle of F190 and F247", 0.4),
        h=photo(12.2, "V1", "top at z 96.4 on V1 and 95.0 to 96.3 on UREAR, solved cameras", 0.7),
        top_dia=photo(10.6, "TOP", "flat top", 0.5),
    ),
    look=dict(type="encoder", style="encoder fluted", cap_color="#2a2a2a", ribs=12),
    dims=dict(groove_count=est(12, "as the knobs with pointer", 0)),
    profile=dict(
        kind="solids",
        c="photo",
        src="V1+V3+M14",
        tol=0.5,
        base="top face; the knob runs on into its dish",
        solids=fluted([[0, -1.0], [6.4, -1.0], [6.3, 1.0], [5.65, 11.5], [5.1, 12.2], [0, 12.2]], 5.8, 2.6, 5.1, 12.2, 2.0),
    ),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black, circular hairlines on the flat top",
    maker_part="DAA1273",
    motion=dict(kind="rotate", axis="z", range_deg=None, pushes=True),
    refs=[("V3", "side, close"), ("M14", "plan"), ("UOWN", "real unit"), ("UKD", "its shaft"), ("S48", "number 15")],
    build=["Turn the outline.", "Cut the grooves."],
    detail=["No skirt: it goes down into a dark dish."],
)
P.part(
    "enc_dish",
    "Dish round the AUTO LOOP or SAMPLE VOL knob",
    "ring",
    dict(dia=drw(17.3, "M14", "F192 17.14, F250 17.43", 0.2), h=est(2.6, "sloped dark wall", 1), inner_dia=F(191).dia),
    dims=dict(opening_dia=drw(17.3, "M14", "F192, F250", 0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14",
        tol=0.4,
        base="2.6 below the panel",
        solids=[
            dict(rz=[[7.1, 0], [8.65, 0], [8.65, 2.55], [8.3, 2.6], [7.4, 0.3], [7.1, 0]]),
            dict(cyl=[14.4, 0.3], at=[0, 0, 0], colour="#060606"),
        ],
    ),
    look=dict(type="ring"),
    material="part of the panel",
    colour="#151617",
    finish="satin",
    refs=[("V3", "close"), ("UKD", "without its knob"), ("M14", "circles")],
    build=["Sloped ring."],
    unknown=["depth"],
)
P.part(
    "browse_knob",
    "BROWSE knob, turns and pushes",
    "encoder",
    dict(dia=drw(18.6, "M13R", "at the panel", 0.15), h=fz(95.78, "flat top", 0.15), top_dia=F(221).dia),
    dims=dict(
        flute_w=drw(2.7, "M13R", "flute", 0.15),
        flutes=drw(12, "M13R", "six in the half that is seen", 0),
        upper_dia=drw(18.0, "M13R", "at z 94.4", 0.15),
    ),
    look=dict(type="encoder", style="encoder fluted", cap_color="#3a3b3c", ribs=12),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13R+M14",
        tol=0.2,
        base="top face; the knob runs on into its dish",
        solids=[dict(rz=[[0, -1.5], [9.35, -1.5], [9.0, 11.7], [8.85, 12.1], [7.47, 13.08], [0, 13.08]])]
        + [
            dict(
                cut=True,
                cyl=[2.7, 14.0],
                at=[
                    round(9.75 * math.sin(math.radians(30 * i + 15)), 3),
                    round(-9.75 * math.cos(math.radians(30 * i + 15)), 3),
                    -1.6,
                ],
            )
            for i in range(12)
        ],
    ),
    material="plastic",
    colour="#101011",
    finish="satin black, circular hairlines on the flat top",
    maker_part="DAA1259",
    motion=dict(kind="rotate", axis="z", range_deg=None, pushes=True),
    refs=[("M13R", "from behind"), ("M14", "plan"), ("TOP", "from above"), ("UOWN", "real unit"), ("S48", "number 13")],
    build=["Turn the outline.", "Cut 12 rounded flutes."],
)
P.part(
    "knob_dish",
    "Dish round the BROWSE knob",
    "ring",
    dict(dia=F(217).dia, h=est(2.6, "sloped dark wall", 1), inner_dia=F(216).dia),
    dims=dict(opening_dia=F(217).dia),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14",
        tol=0.4,
        base="2.6 below the panel",
        solids=[
            dict(rz=[[10.1, 0], [12.5, 0], [12.5, 2.55], [12.1, 2.6], [10.4, 0.3], [10.1, 0]]),
            dict(cyl=[20.4, 0.3], at=[0, 0, 0], colour="#060606"),
        ],
    ),
    look=dict(type="ring"),
    material="part of the panel",
    colour="#151617",
    finish="satin",
    refs=[("M14", "circles"), ("UOWN", "real unit")],
    build=["Sloped ring."],
    unknown=["depth"],
)
P.part(
    "deck_field",
    "Sunk field of the DECK keys",
    "panel",
    dict(w=F(206).w, d=F(206).h, h=est(1.2, "shallow step", 0.5)),
    dims=dict(opening_w=F(206).w, opening_d=F(206).h, opening_corner_r=F(206).r, floor_w=F(205).w, floor_d=F(205).h),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14",
        tol=0.4,
        base="1.2 below the panel",
        solids=[dict(xy=rr(35.1, 13.98, 1.5), h=0.3), dict(xy=rr(35.1, 13.98, 1.5), holes=[rr(33.0, 12.04, 0.5)], h=1.15)],
    ),
    look=dict(type="plate"),
    material="part of the panel",
    colour="#0e0f10",
    finish="gloss",
    refs=[("M14", "two outlines"), ("TOP", "darker field"), ("UOWN", "real unit")],
    build=["Shallow box, keys stand in it."],
    unknown=["depth"],
)

# ---- faders --------------------------------------------------------------------------------------------------------------
HALF = [
    [0.72, 1.28],
    [4.33, 1.28],
    [2.9, 15.76],
    [2.4, 16.25],
    [0.78, 16.26],
    [0.6, 16.08],
]  # half of the cap seen along its long side: across, height


def capsolids():
    return [
        dict(
            pts=[[s * x, z] for x, z in (HALF if s > 0 else HALF[::-1])],
            d=22.1,
            turn=90,
            within=dict(
                pts=[
                    [-11.05, 1.2],
                    [11.05, 1.2],
                    [11.04, 13.8],
                    [10.75, 15.0],
                    [10.1, 15.9],
                    [8.6, 16.3],
                    [-8.6, 16.3],
                    [-10.1, 15.9],
                    [-10.75, 15.0],
                    [-11.04, 13.8],
                ],
                d=20,
            ),
        )
        for s in (1, -1)
    ] + [
        dict(
            pts=[
                [-10.5, 1.23],
                [10.5, 1.23],
                [10.48, 14.0],
                [10.2, 15.0],
                [9.5, 15.6],
                [8.5, 15.9],
                [-8.5, 15.9],
                [-9.5, 15.6],
                [-10.2, 15.0],
                [-10.48, 14.0],
            ],
            d=1.5,
            colour="#f2f2f2",
        ),
        dict(box=[6.4, 1.3, 5], at=[0, 0, -3.5], colour="#101011"),
    ]


def fader(pid, name, look, n):
    P.part(
        pid,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=drw(22.1, "M13F", "long side", 0.15),
                d=drw(8.66, "M13F", "at the lower edge", 0.2),
                h=fz(98.99, "top"),
                color="#1b1c1e",
                finish="satin",
                line=True,
                line_color="#f2f2f2",
            )
        ),
        dims=dict(
            lower_edge_h=fz(83.94, "gap over the panel"),
            top_d=drw(5.6, "M13F", "top", 0.2),
            insert_w=drw(1.25, "M14", "white plate between the two halves", 0.1),
            corner_r=drw(2.5, "M13F", "upper corners", 0.2),
        ),
        look=dict(type="channel_fader", style="tall", cap_color="#1b1c1e"),
        profile=dict(kind="solids", c="drw", src="M13F+M14", tol=0.15, base="panel", solids=capsolids()),
        material="plastic",
        colour="#1b1c1e",
        finish="satin black, white line",
        maker_part="DAC2684 with DAC2685 (white plate)",
        motion=dict(
            kind="slide",
            axis=n,
            travel_mm=(
                drw(43.9, "M14", "between the outer lines of the scale", 0.3)
                if n == "y"
                else drw(42.9, "TOP", "between the outer lines of the scale", 0.5)
            ),
        ),
        detail=[
            "A black cap split along its long side; a white plate stands in the split and shows on top and at both narrow ends."
        ],
        refs=[
            ("M13F", "long side and narrow side"),
            ("M14", "plan"),
            ("UOWN", "real unit"),
            ("V3", "close"),
            ("S48", "numbers 17 and 18"),
        ],
        build=["Wedge from the two outlines, split it, add the white plate."],
    )


fader("fader_cap", "Channel fader cap", "channel_fader", "y")
fader("crossfader_cap", "Crossfader cap", "crossfader", "x")
P.parts["crossfader_cap"]["look"] = dict(type="crossfader", style="tall", cap_color="#1b1c1e")
P.part(
    "tempo_cap",
    "TEMPO slider cap",
    "fader_cap",
    dict(cap=dict(w=F(682).w, d=F(682).h, h=fz(95.38, "top"), color="#26272a", finish="satin", line=True, line_color="#f2f2f2")),
    dims=dict(
        lower_edge_h=fz(83.73, "gap over the panel"),
        ridge_d=drw(5.28, "M14", "flat ridge F683", 0.15),
        corner_r=drw(0.5, "M13F", "upper edges", 0.2),
    ),
    look=dict(type="pitch_fader", style="concave", cap_color="#26272a"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14+M13F+V1",
        tol=0.5,
        base="panel",
        solids=[
            dict(
                side=[
                    [-7.9, 1.03],
                    [7.9, 1.03],
                    [7.7, 3.0],
                    [6.6, 5.0],
                    [5.0, 7.0],
                    [3.7, 9.2],
                    [2.95, 11.4],
                    [2.64, 12.3],
                    [2.3, 12.68],
                    [-2.3, 12.68],
                    [-2.64, 12.3],
                    [-2.95, 11.4],
                    [-3.7, 9.2],
                    [-5.0, 7.0],
                    [-6.6, 5.0],
                    [-7.7, 3.0],
                ],
                w=14.0,
            ),
            dict(box=[11.7, 0.95, 0.05], at=[0, 0, 12.66], colour="#f2f2f2"),
            dict(box=[6.4, 1.3, 5], at=[0, 0, -3.5], colour="#101011"),
        ],
    ),
    material="plastic",
    colour="#26272a",
    finish="satin black",
    maker_part="DNK6008",
    motion=dict(kind="slide", axis="y", travel_mm=drw(60.0, "M14", "between the outer lines of the scale", 0.3)),
    detail=["Front and rear side are hollow (a dip for the finger); a flat ridge with a white line stands in the middle."],
    refs=[
        ("M14", "plan with ridge"),
        ("M13F", "width and height"),
        ("V1", "hollow sides"),
        ("UOWN", "real unit"),
        ("S48", "number 24"),
    ],
    build=["Side outline with two hollows, pulled along the width.", "White line on the ridge."],
    unknown=["exact curve of the hollows"],
)
FL = lambda f: [[-4.0, 22.0], [-3.3, -26.6], [-2.4, -28.5], [2.4, -28.5], [3.3, -26.6], [4.0, 22.0]]
FLENS = [
    [-2.4, -28.5],
    [2.4, -28.5],
    [3.2, -27.6],
    [3.4, -25.0],
    [4.0, 0],
    [3.4, 25.0],
    [3.2, 27.6],
    [2.4, 28.5],
    [-2.4, 28.5],
    [-3.2, 27.6],
    [-3.4, 25.0],
    [-4.0, 0],
    [-3.4, -25.0],
    [-3.2, -27.6],
]
P.part(
    "fader_lens",
    "Light strip round a channel fader slot",
    "ring",
    dict(w=F(1767).w, d=F(1767).h, h=photo(0.5, "V3", "a little proud of the panel", 0.3)),
    dims=dict(
        opening_w=F(1767).w,
        opening_d=F(1767).h,
        opening_corner_r=est(1.5, "round ends", 0.5),
        slot_w=F(1768).w,
        slot_len=F(1768).h,
        narrow_end_w=drw(6.7, "M14", "narrower at both ends", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14",
        tol=0.3,
        base="1.2 below the panel",
        solids=[
            dict(xy=FLENS, holes=[rr(3.0, 52.0, 0.5)], h=1.6, colour="#ff2030", glow=0.7),
            dict(box=[8.2, 57.4, 0.2], at=[0, 0, -0.6], colour="#050505"),
        ],
    ),
    look=dict(type="ring", light="#ff2030"),
    light=dict(colour="#ff2030", where="whole strip; follows the music, its rear end can shine orange", off="clear smoky grey"),
    material="clear plastic",
    colour="#ff2030",
    finish="gloss",
    maker_part="DNK5989",
    refs=[("M14", "outline"), ("V3", "lit"), ("UOWN", "without light"), ("S50", "number 27")],
    build=["Long lens, widest in the middle, with the slot in it."],
)

# ---- jog wheel -----------------------------------------------------------------------------------------------------------
P.part(
    "jog_well",
    "Dark ring round the jog wheel",
    "ring",
    dict(dia=drw(142.4, "M14", "F1828", 0.2), h=est(4.0, "slopes down to the wheel", 1.5), inner_dia=F(12).dia),
    dims=dict(opening_dia=drw(142.4, "M14", "F1828", 0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14+UOWN",
        tol=1.0,
        base="4 below the panel",
        solids=[dict(rz=[[60, 0], [71.2, 0], [71.2, 3.95], [70.8, 4.0], [68.6, 1.3], [67.1, 1.0], [60, 1.0]])],
    ),
    look=dict(type="ring"),
    material="part of the panel",
    colour="#0d0d0e",
    finish="matt",
    refs=[("M14", "outer circle"), ("UOWN", "close"), ("K4", "close")],
    build=["Sloped ring."],
    unknown=["depth"],
)
JRZ = [
    [58.4, 0],
    [65.95, -1.2],
    [65.7, 0],
    [65.08, 8.1],
    [61.95, 12.5],
    [61.4, 13.0],
    [60.9, 13.12],
    [59.4, 13.12],
    [59.3, 13.9],
    [58.7, 14.55],
    [57.2, 14.62],
    [57.06, 14.3],
    [56.0, 14.2],
    [56.0, 0],
    [58.4, 0],
]
SPIN = [[0, 0], [8.8, 0], [10.15, 1.3], [11.0, 4.15], [10.15, 7.0], [8.8, 8.3], [0, 8.3]]
dents = [
    dict(
        cut=True,
        rz=SPIN,
        at=[round(75.3 * math.sin(math.radians(9 + 18 * i)), 2), round(-75.3 * math.cos(math.radians(9 + 18 * i)), 2), 4.1],
        axis=[round(-0.34 * math.sin(math.radians(9 + 18 * i)), 3), round(0.34 * math.cos(math.radians(9 + 18 * i)), 3), 0.94],
    )
    for i in range(20)
]
P.part(
    "jog_dial",
    "Jog wheel dial, clear, with 20 finger dents",
    "jog",
    dict(dia=drw(131.5, "M13F", "at the panel; 132.0 in the top drawing", 0.2), h=fz(97.32, "top of its rim")),
    dims=dict(
        dent_count=drw(20, "M14", "one every 18 degrees", 0),
        dent_w=drw(13.1, "M13F", "dent seen straight on", 0.15),
        dent_h=drw(8.3, "M13F", "dent seen straight on", 0.15),
        shoulder_dia=drw(130.2, "M13F", "at z 90.8, where the wall starts to lean in", 0.2),
        upper_dia=drw(123.1, "M13F", "at z 95.7", 0.2),
        rim_dia=drw(118.7, "M13F", "raised rim", 0.2),
        rim_h=drw(1.5, "M13F", "raised rim", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13F+M14",
        tol=0.3,
        base="top face",
        solids=[dict(rz=JRZ, colour="#a5122a", glow=0.35)]
        + dents
        + [
            dict(
                rz=[[57.3, 14.2], [59.2, 14.2], [58.95, 14.35], [58.6, 14.66], [57.3, 14.7], [57.3, 14.2]],
                colour="#ff4a6a",
                glow=1.0,
            )
        ],
    ),
    look=dict(type="jog_wheel", style="jog_clear ring_light", light="#ff2a48"),
    light=dict(
        colour="#ff2a48",
        where="whole dial from below: red, with blue and purple patches while a track runs",
        off="clear smoky grey (#6c6f70)",
    ),
    material="clear smoky plastic",
    colour="#a5122a",
    finish="gloss",
    maker_part="DNK6013 (dial), DNK5945 (ring lens under it)",
    motion=dict(kind="rotate", axis="z", range_deg=None),
    detail=["20 dents shaped like a lens, 13.1 x 8.3 mm, joined by a fine edge.", "Light sits below and shows the ribs inside."],
    refs=[
        ("M13F", "side"),
        ("M14", "plan"),
        ("UOWN", "without light, close"),
        ("V1", "lit"),
        ("K4", "dents close"),
        ("UDARK", "in the dark"),
        ("S52", "numbers 23 and 24"),
    ],
    build=["Turn the outline.", "Cut 20 dents.", "Clear material with light below."],
)
P.part(
    "jog_plate",
    "Jog wheel plate",
    "jog",
    dict(dia=drw(112.8, "M14", "between F34 114.1 and F33 111.5; 112.8 on the maker picture", 0.5), h=est(1.0, "sheet", 0.5)),
    dims=dict(
        line_y=photo(0.9, "TOP", "middle of the dotted band in front of the middle of the wheel", 0.5),
        band_w=photo(9.6, "TOP", "dotted band", 0.5),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14",
        tol=0.4,
        base="underside",
        solids=[dict(rz=[[0, 0], [56.2, 0], [56.2, 0.8], [55.9, 1.0], [0, 1.0]])],
    ),
    look=dict(type="jog_plate"),
    material="metal sheet (est aluminium)",
    colour="#cfd0ce",
    finish="circular hairlines; rear half silver, front half dark grey-brown",
    maker_part="DAH2862",
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "pressing it works a lever and a light barrier", 0.3)),
    detail=[
        "Rear half silver, front half dark (#55534c), between them a band of dots 9.6 mm wide that grow from one side to the other.",
        "The maker logo sits left above the band: blank zone.",
        "Black version: black plate with a silver ring.",
    ],
    refs=[("TOP", "from above"), ("UOWN", "real unit"), ("UTOP", "turned wheels"), ("S52", "number 7")],
    build=["Thin disc.", "Two colours with a halftone band.", "Circular hairlines."],
)

# ---- rear and front sockets -------------------------------------------------------------------------------------------------
pr = lambda v, how, tol=0.15: drw(v, "M13R", how, tol)
P.part(
    "jack_635",
    "6.3 mm socket with a dark nut and gold collar",
    "socket",
    dict(dia=R(737).dia, recess=est(12, "plug depth not seen", 5)),
    dims=dict(
        nut_dia=pr(11.67, "dark ring"),
        collar_dia=pr(10.6, "gold collar"),
        bore_dia=pr(6.45, "bore"),
        protrude=photo(3.4, "UREAR", "gold collar in front of the sheet, fitted camera", 1.3),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13R+REAR",
        tol=0.2,
        base="rear sheet",
        solids=[
            dict(rz=[[5.3, 0], [6.4, 0], [6.4, 1.2], [5.9, 1.6], [5.3, 1.6], [5.3, 0]], colour="#1c1d1f"),
            dict(
                rz=[[3.3, -8], [5.3, -8], [5.3, 1.6], [4.6, 2.0], [3.9, 1.7], [3.3, 1.2], [3.3, -8]], colour="#c9a24a", metal=True
            ),
            dict(cyl=[6.8, 0.3], at=[0, 0, -8.2], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="jack_635"),
    standard="6.3 mm TRS",
    material="plastic nut, gilded collar",
    colour="#1c1d1f",
    finish="satin",
    maker_part="NKX2FNI (nut M12)",
    refs=[("M13R", "circles"), ("REAR", "colour"), ("UREAR", "real unit")],
    build=["Turned rings."],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=R(722).dia, recess=est(6, "usual", 3)),
    dims=dict(
        ring_dia=pr(8.46, "metal ring"),
        core_dia=pr(3.77, "bore of the insert"),
        protrude=est(3.0, "metal ring stands out of the sheet on UREAR", 1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13R+REAR",
        tol=0.2,
        base="rear sheet",
        solids=[
            dict(rz=[[4.3, 0], [5.28, 0], [5.28, 0.8], [4.3, 1.0], [4.3, 0]], colour="#1c1d1f"),
            dict(rz=[[3.9, -6], [4.3, -6], [4.3, 3.0], [3.9, 3.0], [3.9, -6]], colour="#d9d9d6", metal=True),
            dict(rz=[[1.88, -6], [3.9, -6], [3.9, 2.2], [1.88, 2.2], [1.88, -6]], colour="#e4e2d8"),
            dict(cyl=[4, 0.3], at=[0, 0, -6], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="rca"),
    standard="RCA",
    material="metal ring, coloured insert",
    colour="#e4e2d8",
    finish="satin",
    refs=[("M13R", "circles"), ("REAR", "colour"), ("UREAR", "real unit")],
    build=["Turned rings, insert white (left) or red (right)."],
)
P.part(
    "rca_red",
    "RCA socket, red",
    "socket",
    dict(dia=R(722).dia, recess=est(6, "usual", 3)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13R+REAR",
        tol=0.2,
        base="rear sheet",
        solids=[
            dict(rz=[[4.3, 0], [5.28, 0], [5.28, 0.8], [4.3, 1.0], [4.3, 0]], colour="#1c1d1f"),
            dict(rz=[[3.9, -6], [4.3, -6], [4.3, 3.0], [3.9, 3.0], [3.9, -6]], colour="#d9d9d6", metal=True),
            dict(rz=[[1.88, -6], [3.9, -6], [3.9, 2.2], [1.88, 2.2], [1.88, -6]], colour="#b3121c"),
            dict(cyl=[4, 0.3], at=[0, 0, -6], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="rca"),
    standard="RCA",
    material="metal ring, red insert",
    colour="#b3121c",
    finish="satin",
    refs=[("M13R", "circles"), ("REAR", "colour"), ("UREAR", "real unit")],
    build=["As the white one, red insert."],
)
P.part(
    "knob_vol",
    "Small VOL knob on the rear",
    "knob",
    dict(dia=R(6).dia, h=photo(6.5, "UK2", "stub out of the sheet", 2)),
    dims=dict(cap_dia=pr(5.95, "cap"), core_dia=pr(4.96, "top")),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13R+UK2",
        tol=0.6,
        base="rear sheet",
        solids=[
            dict(cyl=[8.0, 0.4], at=[0, 0, -0.5], colour="#0a0a0b"),
            dict(rz=[[0, 0], [2.98, 0], [2.98, 6.0], [2.5, 6.5], [0, 6.5]]),
            dict(box=[0.7, 2.4, 0.1], at=[0, -1.5, 6.45], colour="#8d8f92"),
        ],
    ),
    look=dict(type="knob", style="knob_plain", cap_color="#17181a"),
    material="plastic",
    colour="#17181a",
    finish="satin",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual", 20)),
    refs=[("M13R", "circles"), ("REAR", "straight on"), ("UK2", "at an angle"), ("RREAR", "at an angle")],
    build=["Small round stub."],
    unknown=["length"],
)


def slider(pid, name, n):
    P.part(
        pid,
        name,
        "switch",
        dict(
            w=drw(13.0, "M13R", "dark window", 0.15),
            hgt=drw(7.7, "M13R", "dark window", 0.15),
            recess=est(2.0, "lies in the sheet", 1),
        ),
        dims=dict(
            frame_w=drw(16.2, "M13R", "opening in the sheet", 0.15),
            frame_h=drw(12.2, "M13R", "opening in the sheet", 0.15),
            knob_w=pr(4.6, "slider", 0.5),
            knob_h=pr(4.9, "slider", 0.5),
        ),
        look=dict(type="switch", style="slide_horizontal", positions=2),
        profile=dict(
            kind="solids",
            c="drw",
            src="M13R+REAR",
            tol=0.3,
            base="rear sheet",
            solids=[
                dict(xy=rr(16.1, 12.1, 2.0), holes=[rr(13.0, 7.7, 0.3)], h=1.0, at=[0, 0, -1.2], colour="#aeb2b8"),
                dict(box=[13.0, 7.7, 0.3], at=[0, 0, -3.0], colour="#08080a"),
                dict(box=[4.6, 4.9, 2.4], at=[-1.2, 0, -2.8], colour="#1b1c1e"),
            ],
        ),
        material="plastic",
        colour="#1b1c1e",
        finish="satin",
        motion=dict(kind="slide", axis="x", positions=n),
        refs=[("M13R", "window"), ("REAR", "grey frame"), ("UREAR", "real unit")],
        build=["Slider in a dark window, light frame round it."],
    )


slider("switch_input", "INPUT SELECT switch", ["MIC", "AUX"])
slider("switch_power", "Power switch", ["ON", "OFF"])
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=pr(11.0, "shell"), hgt=pr(11.0, "shell"), recess=est(1.0, "level with the sheet", 1)),
    dims=dict(
        well_w=R(881).w,
        well_h=R(881).h,
        plug_w=pr(9.06, "opening of the shell"),
        plug_h=pr(8.33, "opening of the shell"),
        tongue_w=pr(5.6, "tongue"),
        tongue_h=pr(3.17, "tongue"),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13R+REAR",
        tol=0.15,
        base="rear sheet",
        solids=[
            dict(
                xy=rr(11.0, 11.0, 0.4),
                holes=[[[-4.5, 4.15], [-4.5, -2.0], [-2.3, -4.15], [2.3, -4.15], [4.5, -2.0], [4.5, 4.15]]],
                h=8,
                at=[0, 0, -9],
                colour="#c4c6c8",
                metal=True,
            ),
            dict(box=[10.8, 10.8, 0.3], at=[0, 0, -9], colour="#0a0a0b"),
            dict(box=[5.6, 3.17, 7], at=[0, 0, -8.8], colour="#1c1c1e"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="steel shell, black insert",
    colour="#c4c6c8",
    finish="nickel",
    refs=[("M13R", "straight on"), ("REAR", "colour"), ("UREAR", "real unit")],
    build=["Shell with cut upper corners, black tongue."],
)
P.part(
    "kensington_slot",
    "Security slot",
    "socket",
    dict(w=pr(2.86, "slot"), hgt=pr(6.63, "slot"), recess=est(3, "usual depth", 1)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13R",
        tol=0.1,
        solids=[
            dict(box=[2.8, 6.5, 0.2], at=[0, 0, -3.2], colour="#050505"),
            dict(xy=rr(3.0, 6.8, 0.8), holes=[rr(2.86, 6.63, 0.8)], h=1.0, at=[0, 0, -1.5], colour="#111112"),
        ],
    ),
    look=dict(type="socket", style="kensington"),
    standard="std: security slot 3 x 7 mm",
    material="opening in the wall",
    colour="#111112",
    finish="matt",
    refs=[("M13R", "straight on"), ("REAR", "white version")],
    build=["Slot with round corners."],
)
P.part(
    "phones_635",
    "PHONES socket 6.3 mm",
    "socket",
    dict(dia=drw(10.9, "M13F", "outer ring F756", 0.2), recess=est(12, "not seen", 5)),
    dims=dict(bore_dia=drw(6.4, "M13F", "bore", 0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13F+K2",
        tol=0.3,
        base="floor of the recess",
        solids=[
            dict(rz=[[4.5, -8], [5.4, -8], [5.4, 0.3], [4.5, 0.3], [4.5, -8]], colour="#141415"),
            dict(rz=[[3.25, -8], [4.5, -8], [4.5, 1.2], [3.8, 1.4], [3.25, 0.8], [3.25, -8]], colour="#c9a24a", metal=True),
            dict(cyl=[6.7, 0.3], at=[0, 0, -8], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="jack_635"),
    standard="6.3 mm TRS",
    material="gilded collar",
    colour="#c9a24a",
    finish="satin",
    refs=[("M13F", "circles"), ("K2", "close"), ("V1", "white version")],
    build=["Turned rings."],
)
P.part(
    "phones_35",
    "PHONES socket 3.5 mm",
    "socket",
    dict(dia=drw(7.0, "M13F", "outer ring", 0.3), recess=est(10, "not seen", 4)),
    dims=dict(bore_dia=drw(3.6, "M13F", "bore", 0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13F+K2",
        tol=0.3,
        base="floor of the recess",
        solids=[
            dict(rz=[[1.8, -8], [3.3, -8], [3.3, 0.3], [2.6, 0.6], [1.8, 0.3], [1.8, -8]]),
            dict(cyl=[3.8, 0.3], at=[0, 0, -8], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="jack_35"),
    standard="3.5 mm TRS",
    material="black plastic",
    colour="#1a1b1c",
    finish="satin",
    refs=[("M13F", "circles"), ("K2", "close")],
    build=["Turned ring."],
)


# the pieces of the rear sheet and of the phones recess are placed on the outermost line of the wall (that is how the kit places a control on a wall): their solids lie as deep as they really do
def sink(deep, *ids):
    for i in ids:
        q = P.parts[i]
        q["profile"]["solids"] = [
            dict(v, at=[*(v.get("at") or [0, 0, 0])[:2], round((v.get("at") or [0, 0, 0])[2] - deep, 2)])
            for v in q["profile"]["solids"]
        ]
        q["profile"]["base"] = f"outermost line of the wall; the piece itself sits {deep} mm behind it"


sink(PLATE - 0.4, "jack_635", "rca", "rca_red", "knob_vol", "switch_input", "switch_power", "usb_b", "kensington_slot")
sink(15.0, "phones_635", "phones_35")

# ---- places --------------------------------------------------------------------------------------------------------------
P.place("chassis", "case", HW, HD, FOOT)
P.place("top_cover", "top_cover", HW, HD, H - 2.4, parent="case")
P.place(
    "phones_floor",
    "phones_floor",
    drw(75.13, "M13F", "middle of the recess", 0.15),
    est(263.8, "floor 15 mm behind the front line", 4),
    zf(49.05, "lower edge of the recess"),
    parent="case",
)
P.place("rear_panel", "rear_panel", HW, PLATE - 0.15, zf(42.23, "lower edge of the sheet"), parent="case")
LEGY = photo(34.0, "UREAR", "top from y 12 to 55, lower end from y 26 to 44, fitted camera", 4)
P.place("leg", "leg_left", 36.45, LEGY, 1.2, parent="case")
P.place("leg_right", "leg_right", 518.05, LEGY, 1.2, parent="case")
for i, x in enumerate((46.0, 508.8)):
    P.place(
        "leg_rubber",
        f"leg_rubber_{i + 1}",
        photo(x, "REAR", "middle of the pad", 1),
        LEGY + 1.5,
        0,
        parent=("leg_left", "leg_right")[i],
    )
    P.place(
        "leg_screw",
        f"leg_screw_{i + 1}",
        (40.5, 514.0)[i],
        est(38.0, "boss in the exploded view", 5),
        est(6.0, "in a well of the leg", 4),
        parent=("leg_left", "leg_right")[i],
        face="bottom",
    )
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{i + 1}",
        photo(x, "K2", "px 812 and 4291 of 5112", 6),
        est(y, "near the front edge; exploded view", 15),
        zf(37.25, "lower face of the foot"),
        parent="case",
    )
for i, (x, z) in enumerate(((300.3, 66.3), (254.7, 66.3))):
    P.place(
        "screw_rear",
        f"screw_rear_{i + 1}",
        photo(x, "REAR", "middle of the head", 0.5),
        PLATE - 0.4,
        photo(round(z + RUB, 1), "REAR", "middle of the head", 0.5),
        face="rear",
        rot=25 * i,
        parent="rear_panel",
    )
tw = lambda n: T[TW[f"F{n}"]]


class Sh:  # the same shape moved to the right deck where the drawing has no twin of exactly this size
    pass


def deckshape(n, s, alt=None):
    return F(n) if s == "left" else F(alt) if alt else tw(n)


for s in ("left", "right"):
    n = 1 if s == "left" else 2
    S, X, d = f"deck_{s}", f"fx{n}", lambda f, alt=None: deckshape(f, s, alt)
    ring = lambda: dict(dots=3, r_mm=9.7)
    for i, f in enumerate((1087, 1155, 1223, 1291)):
        P.put(
            "knob_l",
            f'{X}.{("control", "knob1", "knob2", "knob3")[i]}',
            d(f),
            X,
            f"FX{n} " + ("control" if i == 0 else f"knob {i}"),
            label=("CONTROL", "1", "2", "3")[i],
            group_label=f"FX{n}",
            manual_ref="effect",
            scale=ring(),
        )
    for i, f in enumerate((449, 432, 413, 396)):
        P.put(
            "key_wide",
            f'{X}.{("on", "key1", "key2", "key3")[i]}',
            d(f),
            X,
            f"FX{n} " + ("on" if i == 0 else f"key {i}"),
            cap_text=("ON", "1", "2", "3")[i],
            group_label=f"FX{n}",
            manual_ref="effect",
        )
    for i, f in enumerate((455, 438, 419, 402)):
        P.put(
            "key_wide",
            f"{S}.sampler{i + 1}",
            d(f),
            S,
            f"Sampler {i + 1}",
            cap_icon="play",
            group_label="SAMPLER",
            manual_ref="deck",
        )
    for i, f in enumerate((461, 444, 425, 408)):
        P.put(
            "key_wide",
            f"{S}.hot_cue{i + 1}",
            d(f),
            S,
            f"Hot cue {i + 1}",
            cap_text=str(i + 1),
            group_label="HOT CUE / DELETE",
            manual_ref="deck",
        )
    q = d(206) if s == "left" else None
    a, b = (F(578), F(583)) if s == "left" else (F(588), F(593))
    mx = (float(a.x) + float(b.x)) / 2
    P.place("deck_field", f"{S}.deck_field", drw(mx, "M14", "middle of the two keys"), a.y, H - 1.2, parent="top_cover")
    P.put(
        "key_amber" if s == "left" else "key_small",
        f'{S}.deck_{"c" if s == "left" else "b"}',
        a,
        S,
        "Deck C" if s == "left" else "Deck B",
        cap_text="C" if s == "left" else "B",
        group_label="DECK",
        manual_ref="deck",
    )
    P.put(
        "key_small" if s == "left" else "key_amber",
        f'{S}.deck_{"a" if s == "left" else "d"}',
        b,
        S,
        "Deck A" if s == "left" else "Deck D",
        cap_text="A" if s == "left" else "D",
        group_label="DECK",
        manual_ref="deck",
    )
    P.put("knob_l", f"{S}.filter", d(1656, 1724), S, "Filter", label="FILTER", manual_ref="mixer", scale=dict(arc=True, r_mm=8.5))
    P.put("key_small", f"{S}.fx1", d(211, 599), S, "FX1 to this deck", cap_text="1", group_label="FX", manual_ref="effect")
    P.put("key_small", f"{S}.fx2", d(573, 604), S, "FX2 to this deck", cap_text="2", group_label="FX", manual_ref="effect")
    for f, i, t, sub in ((192, "auto_loop", "AUTO LOOP", "MOVE GRID"), (250, "sample_vol", "SAMPLE VOL", None)):
        P.place("enc_dish", f"{S}.{i}_dish", d(f).x, d(f).y, H - 2.6, parent="top_cover")
        P.put(
            "knob_enc",
            f"{S}.{i}",
            d(f),
            S,
            t.capitalize() + (", turn and push" if sub else ""),
            label=t,
            manual_ref="deck",
            **(dict(sublabel=sub) if sub else {}),
        )
    P.put("key_dome", f"{S}.loop_in", d(570, 561), S, "Loop in", label="IN", sublabel="◀", manual_ref="deck")
    P.put("key_dome", f"{S}.loop_out", d(566, 375), S, "Loop out", label="OUT", sublabel="▶", manual_ref="deck")
    P.put("key_ring", f"{S}.vinyl", d(535), S, "Vinyl", label="VINYL", sublabel="PULSE MODE", manual_ref="deck")
    P.put("key_ring", f"{S}.keylock", d(540), S, "Key lock", label="KEYLOCK", sublabel="TEMPO RANGE", manual_ref="deck")
    P.put("key_shift", f"{S}.shift", d(193), S, "Shift", cap_text="SHIFT", manual_ref="deck")
    P.put("key_cue", f"{S}.cue", d(79), S, "Cue", cap_text="CUE", manual_ref="deck")
    P.put("key_play", f"{S}.play", d(67), S, "Play / pause", manual_ref="deck")
    j = d(38)
    P.place("jog_well", f"{S}.jog_well", j.x, j.y, H - 4.0, parent="top_cover")
    P.put("jog_dial", f"{S}.jog", j, S, "Jog wheel", manual_ref="deck")
    P.place("jog_plate", f"{S}.jog_plate", j.x, j.y, zf(95.95, "est: its face 0.4 under the rim", 0.4), parent=f"{S}.jog")
    c, t = d(682), d(679)
    P.put(
        "tempo_cap",
        f"{S}.tempo",
        c,
        S,
        "Tempo slider",
        type="pitch_fader",
        orientation="vertical",
        label="TEMPO",
        slot=dict(x=t.x, y0=drw(152.55, "M14", "slot F679", 0.15), y1=drw(221.72, "M14", "slot F679", 0.15), w=t.w),
        manual_ref="deck",
    )
    P.put("key_sync", f"{S}.sync", d(134), S, "Sync", cap_text="SYNC", sublabel="MASTER", manual_ref="deck")
P.put("knob_l", "master.f1", F(815), "loop_recorder", "F1", label="F1", scale=dict(dots=3, r_mm=9.7), manual_ref="loop recorder")
P.put("key_small", "master.f2", F(614), "loop_recorder", "F2", cap_icon="bar", label="F2", manual_ref="loop recorder")
P.put("key_small", "master.f3", F(619), "loop_recorder", "F3", cap_icon="bar", label="F3", manual_ref="loop recorder")
P.put(
    "knob_s",
    "master.master_vol",
    F(1999),
    "mixer",
    "Master volume",
    label="MASTER VOL",
    scale=dict(dots=3, r_mm=8.2),
    manual_ref="mixer",
)
P.put(
    "knob_s",
    "master.aux_mic_vol",
    F(2058),
    "mixer",
    "Aux / mic volume",
    label="AUX/MIC VOL",
    scale=dict(dots=3, r_mm=8.2),
    manual_ref="mixer",
)
P.place("knob_dish", "browser.dish", F(217).x, F(217).y, H - 2.6, parent="top_cover")
P.put(
    "browse_knob",
    "browser.browse",
    F(219),
    "browser",
    "Browse, turn and push",
    label="BROWSE",
    sublabel="TREE",
    manual_ref="browser",
)
P.put("key_load", "browser.load_left", F(547), "browser", "Load left", label="LOAD", manual_ref="browser")
P.put("key_load", "browser.load_right", F(2177), "browser", "Load right", label="LOAD", manual_ref="browser")
for c, fs in ((1, (1940, 883, 951, 1019, 1767, 1768, 1770, 1769)), (2, (2444, 2241, 2309, 2377, 1869, 1870, 1872, 1771))):
    P.put(
        "knob_s",
        f"mixer.ch{c}.gain",
        F(fs[0]),
        "mixer",
        f"Channel {c} gain",
        label="GAIN",
        scale=dict(dots=3, r_mm=8.2),
        manual_ref="mixer",
    )
    for i, t in enumerate(("hi", "mid", "low")):
        P.put(
            "knob_l",
            f"mixer.ch{c}.{t}",
            F(fs[1 + i]),
            "mixer",
            f"Channel {c} {t}",
            label=t.upper(),
            scale=dict(dots=3, r_mm=9.7),
            manual_ref="mixer",
        )
    q, l = F(fs[5]), F(fs[4])
    P.place("fader_lens", f"mixer.ch{c}.lens", l.x, l.y, H - 1.2, parent="top_cover")
    P.put(
        "fader_cap",
        f"mixer.ch{c}.fader",
        (q.x, drw(195.85, "M14", "middle of the cap")),
        "mixer",
        f"Channel {c} fader",
        type="channel_fader",
        orientation="vertical",
        slot=dict(x=q.x, y0=drw(169.56, "M14", "slot", 0.15), y1=drw(221.55, "M14", "slot", 0.15), w=q.w),
        manual_ref="mixer",
    )
P.put(
    "key_small",
    "mixer.function",
    F(1785),
    "mixer",
    "Function",
    cap_icon="bar",
    label="FUNCTION",
    sublabel="REC",
    manual_ref="mixer",
)
P.put(
    "knob_s",
    "mixer.phones_mix",
    F(2117),
    "mixer",
    "Headphones mix",
    label="MIX",
    sublabel="CUE - MASTER",
    scale=dict(dots=3, r_mm=8.2),
    manual_ref="mixer",
)
P.put(
    "knob_s",
    "mixer.phones_vol",
    F(2176),
    "mixer",
    "Headphones volume",
    label="VOL",
    scale=dict(dots=3, r_mm=8.2),
    manual_ref="mixer",
)
P.put(
    "key_small", "mixer.cue1", F(1800), "mixer", "Headphones cue 1", cap_icon="headphones", group_label="CUE", manual_ref="mixer"
)
P.put(
    "key_small", "mixer.cue2", F(1805), "mixer", "Headphones cue 2", cap_icon="headphones", group_label="CUE", manual_ref="mixer"
)
q = F(1840)
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (drw(277.14, "M14", "middle of the cap"), drw(255.8, "M14", "middle of the cap")),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=q.y, x0=drw(251.49, "M14", "F1840", 0.15), x1=drw(303.49, "M14", "F1840", 0.15), w=q.h),
    manual_ref="mixer",
)
zr = lambda z: drw(round(float(z) + RUB, 2), "M13R", "middle, drawn height + 1.2 for the rubber under the legs", 0.15)
for f, part, i, nm, lb in (
    (737, "jack_635", "master1_r", "Master out 1 right", "R"),
    (745, "jack_635", "master1_l", "Master out 1 left", "L"),
    (753, "jack_635", "mic", "Microphone", "MIC"),
    (722, "rca_red", "master2_r", "Master out 2 right", "R"),
    (731, "rca", "master2_l", "Master out 2 left", "L"),
    (871, "rca_red", "aux_r", "Aux in right", "R"),
    (866, "rca", "aux_l", "Aux in left", "L"),
    (9, "knob_vol", "mic_vol", "Microphone volume", "VOL"),
    (6, "knob_vol", "aux_vol", "Aux volume", "VOL"),
    (7, "switch_input", "input_select", "Input select", "INPUT SELECT"),
    (799, "switch_power", "power", "Power", "ON OFF"),
    (881, "usb_b", "usb", "USB", "USB"),
    (882, "kensington_slot", "lock", "Security slot", None),
):
    P.put(
        part,
        f"rear.{i}",
        (R(f).x, zr(R(f).y)),
        "rear",
        nm,
        face="rear",
        y_seat=PLATE - 0.4,
        manual_ref="rear",
        **(dict(label=lb) if lb else {}),
    )
P.put(
    "phones_635",
    "front.phones_635",
    (drw(62.56, "M13F", "middle", 0.15), zf(59.6, "middle")),
    "front",
    "Phones 6.3 mm",
    face="front",
    label="PHONES",
    manual_ref="front",
)
P.put(
    "phones_35",
    "front.phones_35",
    (drw(87.65, "M13F", "middle", 0.15), zf(59.6, "middle")),
    "front",
    "Phones 3.5 mm",
    face="front",
    label="PHONES",
    manual_ref="front",
)

# ---- printing ------------------------------------------------------------------------------------------------------------
R2 = lambda *v: [round(float(a), 2) for a in v]


def say(t, x0, y0, x1, y1, src="M14", **k):
    P.text(t, R2(x0, y0, x1, y1), src, color=k.pop("color", WHITE), **k)


def tag(sh, **k):
    P.print("printed_box", sh.rect, "M14", color=TAG, corner_r=0.3, note="light field", **k)


def line(x0, y0, x1, y1, mm, color=WHITE, src="M14", **k):
    P.print(
        "printed_line",
        R2(min(x0, x1) - mm / 2, min(y0, y1) - mm / 2, max(x0, x1) + mm / 2, max(y0, y1) + mm / 2),
        src,
        points=[R2(x0, y0), R2(x1, y1)],
        line_mm=mm,
        color=color,
        **k,
    )


def dots(pts, mm, src="TOP", **k):
    P.print(
        "printed_dots",
        R2(
            min(p[0] for p in pts) - mm / 2,
            min(p[1] for p in pts) - mm / 2,
            max(p[0] for p in pts) + mm / 2,
            max(p[1] for p in pts) + mm / 2,
        ),
        src,
        points=[R2(*p) for p in pts],
        dot_mm=mm,
        color=k.pop("color", WHITE),
        **k,
    )


def tri(x0, y0, x1, y1, way, color, **k):
    ym = (y0 + y1) / 2
    P.print(
        "printed_icon",
        R2(x0, y0, x1, y1),
        "M14",
        icon=f"triangle {way}",
        outline=[R2(*v) for v in dict(left=[[x1, y0], [x1, y1], [x0, ym]], right=[[x0, y0], [x0, y1], [x1, ym]])[way]],
        color=color,
        **k,
    )


def ring(sh, dia, w, col=RED):
    P.print(
        "printed_arc",
        R2(sh.x - dia / 2, sh.y - dia / 2, sh.x + dia / 2, sh.y + dia / 2),
        "M14",
        centre=R2(sh.x, sh.y),
        r_outer=round(dia / 2, 2),
        arcs=[dict(a0=0, a1=360, w0=w, w1=w)],
        color=col,
        note="printed ring",
    )


big, small = [(0, -8.95), (-4.65, 8.5), (4.65, 8.5)], [(0, -6.9), (-4.05, 7.1), (4.05, 7.1)]


def knobdots(sh, p):
    dots([(float(sh.x) + a, float(sh.y) + b) for a, b in p], 1.15, note="top, lower and upper end of the turn")


def phones(x, y, k, color, **kw):
    P.print(
        "printed_arc",
        R2(x - 1.65 * k, y - 1.5 * k, x + 1.65 * k, y + 1.2 * k),
        "M14",
        centre=R2(x, y),
        r_outer=round(1.65 * k, 2),
        arcs=[dict(a0=-100, a1=100, w0=0.42, w1=0.42)],
        color=color,
        note="headphones sign: bow",
        **kw,
    )
    for s in (-1, 1):
        P.print(
            "printed_fill",
            R2(x + s * 1.15 * k - 0.42, y + 0.1, x + s * 1.15 * k + 0.42, y + 1.55 * k),
            "M14",
            color=color,
            note="headphones sign: ear piece",
            **kw,
        )


def quote(c):
    return c


PK, YL = "#ff8a94", "#ffd98a"
for s in ("left", "right"):
    n = 1 if s == "left" else 2
    S, X, d = f"deck_{s}", f"fx{n}", lambda f, alt=None: deckshape(f, s, alt)
    o = 0.0 if n == 1 else 310.3
    ol = 0.0 if n == 1 else 309.7
    om = 0.0 if n == 1 else 310.63
    oc = 0.0 if n == 1 else 310.0
    of = 0.0 if n == 1 else 336.05 - 200.35
    # FX frame, open for the title and for the keys
    P.print(
        "printed_line",
        R2(67.2 + o, 18.2, 177.6 + o, 58.9),
        "M14",
        points=[
            R2(x + o, y)
            for x, y in (
                (116.8, 18.5),
                (70.0, 18.5),
                (68.2, 19.3),
                (67.4, 21.0),
                (67.4, 56.0),
                (68.2, 57.8),
                (70.0, 58.6),
                (75.0, 58.6),
            )
        ],
        line_mm=0.45,
        color=WHITE,
        note="left half of the frame",
    )
    P.print(
        "printed_line",
        R2(126.4 + o, 18.2, 177.6 + o, 58.9),
        "M14",
        points=[
            R2(x + o, y)
            for x, y in (
                (126.6, 18.5),
                (174.8, 18.5),
                (176.6, 19.3),
                (177.4, 21.0),
                (177.4, 56.0),
                (176.6, 57.8),
                (174.8, 58.6),
                (168.9, 58.6),
            )
        ],
        line_mm=0.45,
        color=WHITE,
        note="right half of the frame",
    )
    say(f"FX{n}", 118.6 + o, 17.1, 125.1 + o, 19.8)
    say("CONTROL", 72.8 + o, 24.1, 90.2 + o, 26.9)
    for i, (a, b) in enumerate(((107.7, 109.5), (134.5, 136.6), (161.6, 163.8))):
        say(str(i + 1), a + o, 24.1, b + o, 26.9)
    for f in (1087, 1155, 1223, 1291):
        knobdots(d(f), big)
    for y in (58.55, 78.55, 98.6):
        for f0, f1 in ((449, 432), (432, 413), (413, 396)):
            line(float(d(f0).x) + 6.6, y, float(d(f1).x) - 6.6, y, 0.45, note="joins the keys")
    for i, (t, a, b) in enumerate((("ON", 78.4, 84.6), ("1", 107.6, 109.2), ("2", 134.4, 136.4), ("3", 161.2, 163.4))):
        say(t, a + o, 57.1, b + o, 60.0, color=PK, on=f'{X}.{("on", "key1", "key2", "key3")[i]}')
    say("SAMPLER", 114.0 + o, 69.6, 130.3 + o, 72.3)
    say("HOT CUE /", 106.3 + o, 89.5, 124.0 + o, 92.3)
    tag(d(466))
    say("DELETE", 125.8 + o, 89.7, 136.6 + o, 92.0, color=INK)
    pts = [(70.6 + o + 1.5 * i, 69.0 + 1.5 * j) for i in range(70) for j in range(12)]
    pts = [
        p
        for p in pts
        if not (113.2 + o < p[0] < 131.2 + o and p[1] < 73.2)
        and not any(abs(p[0] - float(d(f).x)) < 7.0 and abs(p[1] - 78.55) < 4.6 for f in (455, 438, 419, 402))
        and not (75 + o < p[0] < 169 + o and abs(p[1] - 78.55) < 0.7)
    ]
    dots(pts, 0.55, color="#8f9092", note="dot field behind the SAMPLER keys, 1.5 mm apart")
    for i, f in enumerate((455, 438, 419, 402)):
        x = float(d(f).x)
        tri(x - 1.15, 77.1, x + 2.05, 80.0, "right", PK, on=f"{S}.sampler{i + 1}")
    for i, (a, b) in enumerate(((80.3, 82.0), (107.3, 109.3), (134.3, 136.3), (161.2, 163.4))):
        say(str(i + 1), a + o, 97.1, b + o, 100.0, color=PK, on=f"{S}.hot_cue{i + 1}")
    xa, xb = (float(F(578).x), float(F(583).x)) if n == 1 else (float(F(588).x), float(F(593).x))
    xm = (xa + xb) / 2
    say("DECK", xm - 4.3, 26.6, xm + 4.3, 29.3)
    say(
        "C" if n == 1 else "B",
        xa - 1.45,
        26.5,
        xa + 1.45,
        29.4,
        color=YL if n == 1 else PK,
        on=f'{S}.deck_{"c" if n == 1 else "b"}',
    )
    say(
        "A" if n == 1 else "D",
        xb - 1.45,
        26.5,
        xb + 1.45,
        29.4,
        color=PK if n == 1 else YL,
        on=f'{S}.deck_{"a" if n == 1 else "d"}',
    )
    k = d(1656, 1724)
    x, y = float(k.x), float(k.y)
    say("FILTER", x - 5.9, 40.2, x + 6.0, 43.1, "TOP")
    P.print(
        "printed_arc",
        R2(x - 8.9, y - 8.9, x + 8.9, y + 8.9),
        "TOP",
        centre=R2(x, y),
        r_outer=8.9,
        arcs=[dict(a0=-140, a1=-8, w0=0.7, w1=0.7), dict(a0=8, a1=140, w0=0.7, w1=0.7)],
        color=WHITE,
        note="ring round the knob, open at the front and at the middle",
    )
    dots([(x, y - 8.6)], 1.0)
    pts = [
        (x + r * math.sin(math.radians(a + (i % 2) * 180 / m)), y - r * math.cos(math.radians(a + (i % 2) * 180 / m)))
        for i, r in enumerate((10.4, 11.6, 12.8, 14.0))
        for m in (40,)
        for a in [360 / m * q for q in range(m)]
    ]
    dots(
        [p for p in pts if not (abs(p[0] - x) < 6.6 and p[1] < 43.7)],
        0.55,
        color="#8f9092",
        note="dots in four rings round the FILTER knob",
    )
    say("FX", x - 2.15, 70.4, x + 2.15, 73.1)
    line(xa + 5.4, 78.6, xb - 5.4, 78.6, 0.4)
    say("1", xa - 0.9, 77.1, xa + 0.8, 80.0, color=PK, on=f"{S}.fx1")
    say("2", xb - 1.0, 77.1, xb + 1.0, 80.0, color=PK, on=f"{S}.fx2")
    say("AUTO LOOP", 25.3 + oc, 87.8, 45.3 + oc, 90.4)
    tag(d(199))
    say("MOVE GRID", 27.4 + oc, 111.3, 42.9 + oc, 113.6, color=INK)
    say("SAMPLE VOL", 198.4 + oc - 0.3, 87.8, 220.4 + oc - 0.3, 90.4, "TOP")
    xi, xo_ = (24.28, 45.29) if n == 1 else (334.9, 355.91)
    say("IN", xi - 1.6, 117.8, xi + 1.6, 120.4)
    say("OUT", xo_ - 3.6, 117.8, xo_ + 3.6, 120.4)
    line(xi + 6.2, 126.6, xo_ - 6.2, 126.6, 0.4)
    for x, way, fs in ((xi, "left", (572, 563)), (xo_, "right", (568, 559))):
        tag(F(fs[n - 1]))
        tri(x - 1.3, 133.5, x + 1.4, 135.3, way, INK)
    dx = 0.0 if n == 1 else 310.27
    say("VINYL", 194.1 + dx, 118.0, 204.0 + dx, 120.6)
    say("KEYLOCK", 211.7 + dx, 118.0, 228.2 + dx, 120.6)
    tag(d(534))
    tag(d(545))
    say("PULSE", 193.7 + dx, 133.4, 203.7 + dx, 135.6, color=INK)
    say("MODE", 194.2 + dx, 136.1, 203.3 + dx, 138.4, color=INK)
    say("TEMPO", 214.4 + dx, 133.4, 225.0 + dx, 135.6, color=INK)
    say("RANGE", 214.5 + dx, 136.1, 225.0 + dx, 138.4, color=INK)
    ring(d(193), 15.13, 0.55)
    P.print("printed_box", d(198).rect, "M14", color=INK, corner_r=0.2, on=f"{S}.shift", note="dark field")
    say("SHIFT", 31.0 + ol, 160.2, 39.7 + ol, 163.0, color=SILV, on=f"{S}.shift")
    ring(d(79), 25.18, 0.55)
    say("CUE", 31.2 + ol, 199.6, 39.6 + ol, 202.4, color=INK, on=f"{S}.cue")
    P.print("printed_box", d(84).rect, "M14", color=INK, corner_r=0.1, on=f"{S}.cue", note="dark field")
    x = float(d(84).x)
    P.print("printed_fill", R2(x - 1.35, 206.75, x - 0.9, 208.7), "M14", color=SILV, on=f"{S}.cue")
    tri(x - 0.8, 206.75, x + 1.5, 208.7, "left", SILV, on=f"{S}.cue")
    ring(d(67), 32.5, 0.5)
    ring(d(67), 29.2, 1.2)
    p = d(67)
    x = float(p.x)
    tri(x - 4.9, 241.5, x - 1.05, 244.55, "right", INK, on=f"{S}.play")
    P.print(
        "printed_line",
        R2(x - 0.8, 241.4, x + 0.8, 244.7),
        "M14",
        points=[R2(x - 0.6, 244.6), R2(x + 0.6, 241.5)],
        line_mm=0.35,
        color=INK,
        on=f"{S}.play",
    )
    for q in (2.51, 4.40):
        P.print("printed_fill", R2(x + q - 0.61, 241.5, x + q + 0.61, 244.55), "M14", color=INK, on=f"{S}.play")
    say("TEMPO", 203.5 + oc - 0.1, 147.8, 215.4 + oc - 0.1, 150.3)
    x = float(d(679).x)
    for y, w in ((157.22, 0.75), (172.2, 0.5), (187.1, 0.5), (202.1, 0.5), (217.22, 0.75)):
        for a, b in ((-8.5, -1.75), (1.75, 8.5)):
            line(x + a, y, x + b, y, w, src="TOP", note="tempo scale")
    line(x - 13.0, 157.2, x - 10.7, 157.2, 0.45, src="TOP", note="minus")
    line(x - 13.0, 217.2, x - 10.7, 217.2, 0.45, src="TOP", note="plus")
    line(x - 11.85, 216.05, x - 11.85, 218.35, 0.45, src="TOP", note="plus")
    say("SYNC", float(d(134).x) - 4.8, 237.8, float(d(134).x) + 4.8, 240.4, color=PK, on=f"{S}.sync")
    tag(d(207))
    say("MASTER", float(d(207).x) - 5.7, 245.1, float(d(207).x) + 5.7, 247.3, color=INK)
    jx = float(d(38).x)
    P.print(
        "printed_arc",
        R2(jx + 38, 118.5, jx + 60, 137),
        "M14",
        centre=R2(jx, JY),
        r_outer=78.3,
        arcs=[dict(a0=31.2, a1=48.2, w0=3.9, w1=3.9)],
        color=TAG,
        note="light field along the wheel",
    )
    P.print(
        "printed_arc_text",
        R2(jx + 38, 118.5, jx + 60, 137),
        "M14",
        text="− SEARCH +",
        centre=R2(jx, JY),
        r_mm=75.35,
        from_deg=-57.6,
        to_deg=-43.0,
        size_mm=2.2,
        color=INK,
    )
    for a0, a1, tip in ((25.0, 31.2, (22.6, 73.9)), (48.2, 53.2, (55.2, 73.9))):
        P.print(
            "printed_arc",
            R2(jx + 29, 118.5, jx + 61, 145),
            "M14",
            centre=R2(jx, JY),
            r_outer=74.6,
            arcs=[dict(a0=a0, a1=a1, w0=0.45, w1=0.45)],
            color=TAG,
            note="tail of the arrow",
        )
        A_ = lambda a, r: R2(jx + r * math.sin(math.radians(a)), JY - r * math.cos(math.radians(a)))
        b = a0 if a0 < 30 else a1
        Q = [A_(tip[0], 74.4), A_(b, 74.15), A_(b + (0.5 if b < 30 else -0.5), 75.9)]
        P.print(
            "printed_icon",
            R2(min(q[0] for q in Q), min(q[1] for q in Q), max(q[0] for q in Q), max(q[1] for q in Q)),
            "M14",
            icon="half arrow head",
            outline=Q,
            color=TAG,
        )
    # jog plate: dark front half and the dotted band
    r0, half = 55.8, []
    P.plane(
        f"plate_{s}",
        (round(jx - 56.4, 2), round(JY - 56.4, 2), zf(96.95, "est: face of the plate, 0.4 under the rim", 0.4)),
        0.0,
        (112.8, 112.8),
        "M13F",
        "face of the jog plate",
        0.4,
    )
    y0 = 5.2
    a = math.asin(y0 / r0)
    half = [
        R2(jx + r0 * math.cos(a + (math.pi - 2 * a) * i / 40), JY + r0 * math.sin(a + (math.pi - 2 * a) * i / 40))
        for i in range(41)
    ]
    P.print(
        "printed_icon",
        R2(jx - r0, JY + y0, jx + r0, JY + r0),
        "TOP",
        icon="dark front half of the plate",
        outline=half,
        color="#55534c",
        on=f"plate_{s}",
    )
    for j in range(7):
        yy = JY - 3.5 + 1.25 * j
        w = math.sqrt(r0**2 - (yy - JY) ** 2) - 0.8
        m = int(w / 1.5)
        sh = 0.75 * (j % 2)
        dots(
            [(jx + 1.5 * i + sh, yy) for i in range(-m, m)],
            round(0.35 + 0.15 * j, 2),
            color="#55534c",
            on=f"plate_{s}",
            note="halftone band: the dots grow towards the front",
        )
    P.brand(R2(jx - 51.3, 179.8, jx - 21.5, 184.4), "TOP", "maker logo on the plate", on=f"plate_{s}")
for t, x0, y0, x1, y1 in (("F1", 33.6, 24.5, 37.3, 27.2), ("F2", 22.9, 51.0, 26.8, 53.7), ("F3", 43.9, 51.0, 47.8, 53.7)):
    say(t, x0, y0, x1, y1)
knobdots(F(815), big)
line(30.3, 58.6, 40.3, 58.6, 0.4)
for i, f in (("master.f2", 614), ("master.f3", 619), ("mixer.function", 1785)):
    q = F(f)
    P.print(
        "printed_box", R2(q.x - 1.35, q.y - 0.55, q.x + 1.35, q.y + 0.55), "M14", color=PK, corner_r=0.5, on=i, note="short bar"
    )
say("MASTER VOL", 509.4, 27.4, 528.8, 29.7, "TOP")
say("AUX/MIC VOL", 508.7, 52.6, 529.5, 54.9, "TOP")
for f in (1999, 2058, 1940, 2444, 2117, 2176):
    knobdots(F(f), small)
for f in (883, 951, 1019, 2241, 2309, 2377):
    knobdots(F(f), big)
say("BROWSE", 257.0, 17.3, 272.3, 19.8)
P.print(
    "printed_arc",
    [279.0, 16.95, 281.8, 19.75],
    "M14",
    centre=[280.4, 18.35],
    r_outer=1.4,
    arcs=[dict(a0=0, a1=360, w0=0.45, w1=0.45)],
    color=WHITE,
    note="sign for: push the knob",
)
say("PUSH", 282.4, 17.5, 288.1, 19.2)
say("VIEW", 289.0, 17.3, 297.6, 19.8)
tag(F(200))
tag(F(201))
say("TREE", 260.8, 21.0, 268.3, 23.2, color=INK)
say("FLD OPEN", 282.1, 21.0, 295.9, 23.2, color=INK)
P.print(
    "printed_icon",
    [266.9, 22.7, 273.2, 26.6],
    "M14",
    icon="curved arrow from BROWSE to the knob",
    outline=[
        [273.15, 22.8],
        [270.6, 23.6],
        [268.8, 25.1],
        [269.1, 26.0],
        [266.95, 26.6],
        [267.6, 23.6],
        [268.4, 24.6],
        [270.4, 23.1],
    ],
    color=TAG,
)
for x in (251.42, 303.26):
    P.print(
        "printed_frame",
        R2(x - 5.0, 33.0, x + 5.0, 43.0),
        "M14",
        color=WHITE,
        corner_r=1.8,
        line_mm=0.75,
        note="white frame round the LOAD key",
    )
    say("LOAD", x - 3.8, 29.8, x + 3.8, 31.9)
    say("GAIN", x - 4.1, 49.2, x + 4.2, 51.7, "TOP")
    say("HI", x - 1.6, 72.1, x + 1.65, 74.8)
    say("MID", x - 3.1, 99.2, x + 3.2, 101.7)
    say("LOW", x - 3.9, 126.1, x + 4.0, 128.6)
    for y, w in ((173.9, 0.75), (184.8, 0.5), (195.85, 0.5), (206.8, 0.5), (217.8, 0.75)):
        for a, b in ((-11.8, -4.2), (4.2, 11.8)):
            line(x + a, y, x + b, y, w, src="TOP", note="fader scale")
say("FUNCTION", 270.1, 60.3, 284.1, 62.5)
tag(F(1782))
say("REC", 274.3, 73.6, 280.1, 75.8, color=INK)
line(266.7, 83.53, 274.1, 83.53, 0.4)
line(280.2, 83.53, 287.6, 83.53, 0.4)
phones(277.16, 83.3, 1.0, WHITE)
say("MIX", 274.3, 88.0, 280.1, 90.2)
say("CUE", 267.0, 107.8, 272.8, 110.0)
say("MASTER", 278.3, 107.8, 290.0, 110.0, "TOP")
say("VOL", 273.9, 114.5, 280.8, 117.0)
say("CUE", 273.6, 140.6, 280.8, 143.1)
for i, f in (("mixer.cue1", 1800), ("mixer.cue2", 1805)):
    phones(float(F(f).x), 148.7, 0.95, PK, on=i)
P.brand([260.2, 229.3, 295.6, 233.6], "TOP", "product name: write the neutral name of your model here")
say("DJ CONTROLLER", 265.3, 236.0, 289.4, 238.0, "TOP")
for x, w in ((255.8, 0.75), (266.8, 0.5), (277.4, 0.5), (288.1, 0.5), (298.9, 0.75)):
    for a, b in ((243.8, 253.9), (257.3, 267.4)):
        line(x, a, x, b, w, src="TOP", note="crossfader scale")
P.brand([469.3, 257.2, 509.2, 263.8], "TOP", "maker logo")
# rear sheet: rect is x0, z0, x1, z1 with z above the desk
G = dict(face="rear", y=PLATE - 0.4, color="#6f757c")
xr = lambda px: round(554.8 - px / 6.21, 2)  # px of the straight rear picture
PX = lambda s_, u: xr((300, 1000, 1700, 2400)[s_] + u / 2.381)
PZ = lambda v: 57 + RUB + (111.5 - v / 2.381) / 6.21  # strip and px of the enlarged rear picture


def rsay(t, xa, xb, za, zb, src="REAR"):
    P.text(t, R2(min(xa, xb), min(za, zb), max(xa, xb), max(za, zb)), src, **G)


for t, k, u0, u1, v0, v1 in (
    ("MASTER OUT1 (TRS)", 0, 129, 668, 101, 140),
    ("MASTER OUT2", 0, 790, 1187, 101, 140),
    ("MIC", 0, 1385, 1478, 101, 140),
    ("R", 0, 122, 153, 384, 421),
    ("L", 0, 641, 667, 384, 421),
    ("R", 0, 812, 843, 371, 408),
    ("L", 0, 1136, 1160, 371, 408),
    ("VOL", 1, 83, 184, 101, 140),
    ("INPUT", 1, 325, 474, 80, 119),
    ("SELECT", 1, 300, 503, 134, 172),
    ("VOL", 1, 632, 734, 101, 140),
    ("AUX IN", 1, 1017, 1208, 101, 140),
    ("R", 1, 941, 971, 379, 415),
    ("L", 1, 1260, 1286, 379, 415),
    ("MIC", 1, 276, 370, 414, 453),
    ("AUX", 1, 446, 550, 414, 453),
    ("ON", 3, 1102, 1177, 412, 448),
    ("OFF", 3, 1258, 1361, 412, 448),
    ("USB", 3, 1521, 1625, 412, 448),
):
    rsay(t, PX(k, u0), PX(k, u1), PZ(v0), PZ(v1))
for k, u0, u1 in ((0, 320, 480), (0, 1569, 1700), (1, 767, 900)):
    P.print(
        "printed_line",
        R2(PX(k, u1), 57.8, PX(k, u0), 58.6),
        "REAR",
        points=[R2(PX(k, u0), 58.2), R2(PX(k, u1), 58.2)],
        line_mm=0.35,
        note="joins the sockets",
        **G,
    )
for pts in (
    [(1, 133, 183), (1, 90, 339), (1, 175, 339)],
    [(1, 682, 183), (1, 640, 339), (1, 725, 339)],
    [(1, 393, 433), (1, 424, 433)],
    [(3, 1207, 430), (3, 1238, 430)],
):
    q_ = [R2(PX(k, u), PZ(v)) for k, u, v in pts]
    P.print(
        "printed_dots",
        R2(min(a for a, b in q_) - 0.4, min(b for a, b in q_) - 0.4, max(a for a, b in q_) + 0.4, max(b for a, b in q_) + 0.4),
        "REAR",
        points=q_,
        dot_mm=0.85,
        note="dots",
        **G,
    )
for k in (1, 2):
    a = 1456 if k == 1 else 466
    q_ = [R2(PX(k, a), PZ(83)), R2(PX(k, a + 28), PZ(55)), R2(PX(k, a + 40), PZ(76))]
    P.print(
        "printed_icon",
        R2(q_[2][0], q_[0][1], q_[0][0], q_[1][1]),
        "REAR",
        icon="small triangle that points at the screw",
        outline=q_,
        **G,
    )
P.brand(R2(219.3, 49.3 + RUB, 301.0, 63.5 + RUB), "M13R", "maker logo on the rear", face="rear", y=PLATE - 0.4)
# type label of a unit as sold, read from the rear photo laid flat (0.3 mm)
U = "UREAR"
P.print("printed_frame", R2(150.9, 46.4, 217.0, 66.9), U, line_mm=0.35, note="frame of the type label", **G)
P.print(
    "printed_line",
    R2(185.8, 46.4, 186.2, 66.9),
    U,
    points=[R2(186.0, 46.4), R2(186.0, 66.9)],
    line_mm=0.35,
    note="upright of the label",
    **G,
)
P.print(
    "printed_line",
    R2(150.9, 59.1, 186.0, 59.5),
    U,
    points=[R2(150.9, 59.3), R2(186.0, 59.3)],
    line_mm=0.35,
    note="line of the label",
    **G,
)
for t, a, b, za, zb in (
    ("DESIGNED BY [maker] IN JAPAN", 216.0, 176.0, 71.0, 73.2),
    ("CONÇU PAR [maker] AU JAPON", 215.4, 176.4, 68.0, 70.5),
    ("DAH2864", 162.3, 151.2, 68.3, 70.6),
    ("DJ CONTROLLER", 211.5, 191.0, 57.8, 60.0),
    ("MODEL [name]", 213.8, 187.0, 54.7, 56.9),
    ("CONTRÔLEUR POUR DJ", 215.4, 187.2, 50.8, 53.0),
    ("MODELE [name]", 215.3, 187.0, 47.3, 49.6),
    ("5 V", 181.3, 176.2, 61.2, 64.3),
    ("500 mA", 167.6, 155.7, 61.2, 64.3),
    ("[MAKER] CORPORATION", 183.8, 152.6, 55.3, 57.7),
    ("MADE IN MALAYSIA", 181.0, 156.4, 51.1, 53.4),
    ("FABRIQUE EN MALAISIE", 183.8, 153.4, 47.6, 49.9),
):
    rsay(t, a, b, za, zb, U)
P.print(
    "printed_line",
    R2(169.6, 63.2, 173.8, 63.6),
    U,
    points=[R2(169.6, 63.4), R2(173.8, 63.4)],
    line_mm=0.35,
    note="sign for direct current",
    **G,
)
P.print(
    "printed_dots",
    R2(169.6, 62.0, 173.8, 62.6),
    U,
    points=[R2(170.1, 62.3), R2(171.7, 62.3), R2(173.3, 62.3)],
    dot_mm=0.5,
    note="sign for direct current",
    **G,
)
P.brand(R2(189.4, 61.5, 213.0, 65.2), U, "maker logo in the label", face="rear", y=PLATE - 0.4)
for t, x0, z0, x1, z1 in (
    ("approval mark CE", 116.0, 65.5, 124.2, 71.2),
    ("approval mark PCT with a number", 113.4, 47.5, 125.4, 61.2),
    ("approval mark UL with three small lines", 96.0, 48.8, 112.5, 69.2),
):
    P.brand([x0, z0, x1, z1], U, t, face="rear", y=PLATE - 0.4)
P.print("printed_fill", R2(131.5, 48.9, 135.2, 51.9), U, note="body of a padlock sign", **G)
P.print(
    "printed_arc",
    R2(132.0, 51.6, 134.7, 54.2),
    U,
    centre=R2(133.35, 52.4),
    r_outer=1.2,
    arcs=[dict(a0=-90, a1=90, w0=0.45, w1=0.45)],
    note="bow of the padlock sign",
    **G,
)
P.print(
    "printed_line",
    R2(58.4, 68.7, 63.8, 69.3),
    U,
    points=[R2(63.6, 69.0), R2(58.6, 69.0)],
    line_mm=0.35,
    note="USB sign: stem",
    **G,
)
P.print("printed_dots", R2(62.7, 68.3, 64.1, 69.7), U, points=[R2(63.4, 69.0)], dot_mm=1.1, note="USB sign: ball", **G)
P.print(
    "printed_line",
    R2(59.8, 69.0, 62.4, 70.3),
    U,
    points=[R2(62.4, 69.0), R2(61.4, 70.2), R2(60.2, 70.2)],
    line_mm=0.3,
    note="USB sign: arm",
    **G,
)
P.print(
    "printed_line",
    R2(59.4, 67.7, 61.6, 69.0),
    U,
    points=[R2(61.6, 69.0), R2(60.7, 67.8), R2(59.6, 67.8)],
    line_mm=0.3,
    note="USB sign: arm",
    **G,
)
P.text("PHONES", R2(70.1, 58.3 + RUB, 82.6, 60.7 + RUB), "M13F", face="front", y=float(D) - 15, color="#8a8d90")

# ---- proof and words -----------------------------------------------------------------------------------------------------
P.gaps = [
    "Underside (side bottom): no picture of it was found. Looked at the maker site, the two reviews, a database of used gear and used offers. The exploded view (S48) shows it from above and inside: flat tray, label DRW2492 in the middle, four rubber feet, two legs with one screw each. Place of the feet to 6 mm in x and 15 mm in y; the two at the rear sit above the legs and are not placed.",
    "Side left: no straight picture. Its outline is known from the front and rear drawing; the owner photos show it only slanting. Side right: only at an angle (V1, K4).",
    "Black version: maker word on the right end wall (K4); the white one has blank ends (V11).",
    "Inside: only the exploded views S48, S50 and S52.",
    "Lean of the front wall (lip 11 mm behind the upper edge) from its lower edge on UOWN, to 1.5 mm; of the rear wall from the lower edge on UREAR, to 2 mm.",
    "Depth of the phones recess, 15 mm behind the front line: est to 4 mm.",
    "Controls on the rear sheet stand at the rear line of the body in the lists; the sheet itself lies 16.1 mm (1.5) behind it, and so do the solids of these pieces and the words (their y).",
    "Depth of the dishes, of the jog well and of the DECK field: est.",
    "How far RCA sockets and VOL knobs stand out of the rear sheet: est from one angled photo.",
    "The operating instructions show the words of the black version; the words here follow the pictures of the white one. Early maker photos (V1, V3) show PREVIEW where units as sold have FUNCTION.",
    "Colours of the jog light change with software and track; red is the usual state on the maker pictures.",
]
P.brief = dict(
    summary="Compact two-deck controller in a glossy white shell with a black panel: 555 x 280 mm, bowed sides and round corners, two clear jog wheels with silver-and-dark plates, many small keys with a lit rim, and two legs at the rear so that it stands over a laptop.",
    start_from="chassis and top_cover from the bowed outlines, then the jog wheels, then the mixer strip",
    new_shapes=["chassis", "jog_dial", "fader_cap", "fader_lens", "leg"],
)
P.play = [
    "Jog wheel: touch the plate to scratch, turn the rim to bend; its light follows the music.",
    "SAMPLER keys play samples, HOT CUE keys jump to stored places; with SHIFT they delete.",
    "FX1 and FX2: CONTROL and three knobs, ON and three keys; the keys FX 1 and 2 at each deck send it there.",
    "DECK A to D choose which deck a side controls.",
    "FILTER, GAIN, HI, MID, LOW and the fader shape each channel; the strip along the fader shines with the level.",
    "BROWSE turns through the list, LOAD puts the track on a deck.",
    "TEMPO slider sets the speed, SYNC matches it.",
]
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="straight-on maker picture, 2.9 px per mm")
for src, name in (("V1", "v1"), ("UOWN", "uown"), ("UREAR", "urear"), ("K2", "k2")):
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(src, f"work/cam-{name}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
