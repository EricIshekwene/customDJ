"""Pioneer DDJ-S1 (2011) packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-ddj-s1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN, SVC = "manual/DDJ-S1_DRI1136_manual.pdf", "service/DDJS1.pdf"
P.source(
    "M9",
    MAN,
    page=9,
    title="Operating instructions DRI1136 p.9: the whole top from above (vector drawing, 3.198 mm per pt; words of the later issue)",
    tag="drw",
    tol=0.15,
)
P.source("M8F", MAN, page=8, title="Operating instructions p.8: front (vector drawing)", tag="drw", tol=0.15)
P.source("M8R", MAN, page=8, title="Operating instructions p.8: rear (vector drawing)", tag="drw", tol=0.15)
P.source(
    "M13",
    MAN,
    page=13,
    title="Operating instructions p.13: underside with the two feet (vector drawing, 3.840 mm per pt)",
    tag="drw",
    tol=0.2,
)
P.source("M26", MAN, page=26, title="Operating instructions p.26: specifications")
P.source("M10", MAN, page=10, title="Operating instructions p.10: deck, close")
P.source("M12", MAN, page=12, title="Operating instructions p.12: mixer, close")
P.source("S52", SVC, page=3, title="Service manual p.52: exploded view of the outside")
P.source("S53", SVC, page=4, title="Service manual p.53: parts list of the outside")
P.source("S54", SVC, page=5, title="Service manual p.54: exploded view of the boards, cord hook")
P.source("S55", SVC, page=6, title="Service manual p.55: its parts list")
P.source("S58", SVC, page=9, title="Service manual p.58: exploded view of the keys and panels")
P.source("S59", SVC, page=10, title="Service manual p.59: its parts list")
P.source("S60", SVC, page=11, title="Service manual p.60: exploded view of the jog wheel")
P.source("S61", SVC, page=12, title="Service manual p.61: its parts list")
A, MP, SE = "photo/audiofanzine_pioneer-ddj-s1-", "photo/marktplaats_", "photo/sera_pioneer-ddj-s1-"
for k, f, t in (
    ("TOP", "photo/pioneerdj_ddj-s1_1.png", "Maker picture from straight above, lit, 5104 px (7.2 px per mm)"),
    ("REAR", "photo/pioneerdj_ddj-s1_2.png", "Maker picture, rear straight on, 7.7 px per mm"),
    ("FRONT", "photo/pioneerdj_ddj-s1_3.png", "Maker picture, front straight on, 7.7 px per mm"),
    ("HERO", SE + "hero-shot-v2-xl.jpg", "Maker picture, three-quarter view"),
    ("FR2", SE + "front-v2-xl.jpg", "Maker picture, front"),
    ("RE2", SE + "reverse-v2-xl.jpg", "Maker picture, rear"),
    ("ANG", SE + "top-down-angle-v2-xl.jpg", "Maker picture from above at an angle"),
    ("TOP2", "photo/sera_pioneer-dj-ddj-s1-top-down-xl.jpg", "Maker picture from above, small"),
    ("TOP3", "photo/djtechtools_pioneer_ddj-s1_top_lrg.jpg", "Maker picture from above, early"),
    ("UOWN", A + "6336111.jpg", "Owner's photo: right deck at an angle, 4032 px, no power"),
    ("UMIX", A + "6336110.jpg", "Owner's photo: mixer close, no power"),
    ("UALL", A + "7038883.jpg", "Used unit from above, 5712 px, no power"),
    ("UR", A + "7038884.jpg", "Used unit from the right end, close"),
    ("UL", A + "7038885.jpg", "Used unit from the left end, close"),
    ("UREAR", A + "7038886.jpg", "Used unit from behind, low"),
    ("U2", A + "6336112.jpg", "Owner's photo"),
    ("U3", A + "6336113.jpg", "Owner's photo"),
    ("UBOT", MP + "02109baf-06fb-4700-85f9-1e84a9895a82.jpg", "Used unit lying on its top: metal bottom plate, feet"),
    ("UMP", MP + "1b682f4f-eb93-4849-bd0d-c0f9291948c0.jpg", "Used unit"),
    ("UMP2", MP + "7eb32488-d6cf-4ae6-a75b-cc965e5f0b21.jpg", "Used unit"),
    ("UMP3", MP + "cd12a899-4e69-4477-9c6b-33307fd38285.jpg", "Used unit from above"),
    ("RMIX", "photo/digitaldjtips_pioneer-ddj-s1-review-mixer.jpg", "Review photo: mixer"),
    ("ROUT", "photo/digitaldjtips_pioneer-ddj-s1-review-outputs.jpg", "Review photo: outputs on the rear"),
    ("R4", "photo/digitaldjtips_ddj-s1-4.jpg", "Review photo"),
    ("RT", "photo/djtechtools_Pioneer-DDJ-S1.jpg", "Review photo"),
    ("RT2", "photo/djtechtools_ddjs1vscdj300.jpg", "Review photo beside a table player"),
):
    P.source(
        k,
        f,
        title=t,
        **(
            dict(tag="photo", tol=0.25)
            if k == "TOP"
            else dict(tag="photo", tol=0.5) if k in ("REAR", "FRONT") else dict(tag="photo", tol=1.5) if k == "UBOT" else {}
        ),
    )
REARY = 9.68  # rear line of the case in the drawing from above; before it only the cord hook
T = P.drawing("work/top.json", "M9")
for f in T.data["features"]:  # y counts from the rear line of the case
    for k in ("y", "y0", "y1"):
        f[k] -= REARY
    if f.get("pts"):
        f["pts"] = [[a, b - REARY] for a, b in f["pts"]]
F = lambda n: T[f"F{n}"]
Y = lambda v: round(float(v) - REARY, 2)
WL = {n: json.load(open(f"{P.raw}/work/{n}.json"))["text"] for n in ("rl", "rr")}

# ---- body -------------------------------------------------------------------------------------------------------------------
W, D = pub(680.0, "M26"), drw(308.06, "M9", "rear line to front line of the ends; 317.74 with the cord hook, published 318", 0.2)
H, FOOT = drw(76.0, "M8F", "face of the panel", 0.15), drw(36.0, "M8F", "lower edge of the case", 0.15)
hz = lambda z, how, tol=0.15, s="M8F": drw(round(z - 76.0, 2), s, how, tol)
BLACK, LOW, MICG, WHITE, TAG, INK, RED = "#252527", "#38383a", "#404147", "#dcdcda", "#c6c6c4", "#1a1a1b", "#ff4a5c"
AMB, REDL, OPAL = "#ffc92e", "#ff6a78", "#e6e6e2"
P.identity = dict(
    brand="Pioneer",
    model="DDJ-S1",
    maker="Pioneer Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=est(2011, "service manual order numbers and reviews; the manual here is the later issue for new software", 1),
    status="discontinued",
    naming='Show as "in the style of a large 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black, silver jog plates, silver bottom plate"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(1.3, "M9", "small corner of the outline", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=pub(318, "M26", "with the cord hook"),
        height_mm=pub(95.2, "M26", "feet to the pointers of the knobs"),
        weight_kg=pub(5.0, "M26"),
    ),
    measured=dict(
        end_wall=dict(
            note="each end slopes in a slow curve from z 47 up to the face, 23.5 mm in",
            in_mm=drw(23.57, "M8F", "where the face starts", 0.15),
        ),
        lower_field_top=drw(63.3, "M8F", "front: step between upper shell and lower field", 0.15),
        front_line_set_back=drw(0.68, "M9", "front and rear wall between the ends", 0.1),
    ),
    feet=dict(
        count=2,
        shape="two long feet, one under each end, from the front to the rear edge of the bottom plate; trough-shaped, 89 mm wide at the case and 37 mm at the desk, ends leaning in; two rubber pads and two screws in each",
        centres_mm=[[57.69, 42.02], [57.69, 265.02], [622.31, 42.02], [622.31, 265.02]],
        note="centres of the four rubber pads",
    ),
    engine=dict(
        body_color=BLACK,
        face_color=BLACK,
        top_color=BLACK,
        legend_color=WHITE,
        legend_dim_color=TAG,
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(part="upper shell", material="ABS (est)", finish="black, fine satin grain", color=BLACK, src="UR"),
    dict(part="front and rear panel", material="ABS (est)", finish="black, coarser grain, looks greyer", color=LOW, src="REAR"),
    dict(part="bottom plate", material="steel sheet", finish="light grey, black printed band", color="#c9c8c2", src="UBOT"),
    dict(
        part="jog plate",
        material="metal sheet (est aluminium)",
        finish="circular grooves; bright in the maker picture, dark grey-brown on photos",
        color="#a9a9ab",
        src="TOP",
    ),
    dict(part="PLAY and CUE", material="metal cap", finish="turned face, bright bevel", color="#c9cacc", src="UL"),
]
P.specs = dict(
    power="AC adapter 5 V, 1.1 A as sold on the rear label",
    weight_kg=5.0,
    jog="2, touch and turn, 132 mm",
    software="Serato ITCH (2011), later Serato DJ",
)
P.io = [
    dict(panel="rear", what="MASTER OUT 1, XLR male", count=2),
    dict(panel="rear", what="MASTER OUT 2, RCA", count=2),
    dict(panel="rear", what="AUX IN, RCA", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC IN", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="front", what="PHONES 6.3 mm and 3.5 mm", count=2),
    dict(panel="front", what="MIC 2, 6.3 mm", count=1),
    dict(panel="top", what="MIC 1, combo XLR and 6.3 mm", count=1),
]
P.check("depth of the top drawing with the cord hook, at the published width", 317.74, 318, "M26", 0.5)
P.check("height of the front drawing at the published width", 95.18, 95.2, "M26", 0.5)
P.check("height of the rear drawing at the published width", 95.18, 95.2, "M26", 0.5)
P.check("depth of the case in the drawing of the underside against the top drawing", 308.04, 308.06, "M9", 0.3)
P.check(
    "phones socket 6.3: ring in the front drawing against the RCA well of the rear drawing (same symbol)",
    11.66,
    11.66,
    "M8R",
    0.5,
)

HW, HD = 340.0, 154.03
cx = lambda x: round(float(x) - HW, 2)
cy = lambda y: round(float(y) - HD, 2)  # y already counted from the rear line of the case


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


circ = lambda dia, x=0, y=0, n=40: [
    [round(x + dia / 2 * math.cos(2 * math.pi * i / n), 3), round(y + dia / 2 * math.sin(2 * math.pi * i / n), 3)]
    for i in range(n)
]
mir = lambda q: q + [[680 - x, y] for x, y in q[::-1]]
# end curve: x from the left end, z above the lower edge of the case
ENDC = [
    [0.5, 0.0],
    [0.0, 1.0],
    [0.28, 11.0],
    [1.69, 13.54],
    [3.16, 16.04],
    [6.28, 20.94],
    [11.39, 27.97],
    [15.07, 32.45],
    [21.0, 38.83],
    [22.54, 39.79],
    [23.57, 40.0],
]
FRONTP = [[cx(x), z] for x, z in mir(ENDC)]


def inner(t, top):
    return [
        [cx(x), z]
        for x, z in mir([[t + 1, -1], [t + 0.3, 11.0], [t + 3.5, 16.2], [t + 11.7, 28.2], [t + 21.0, top], [t + 23.6, top]])
    ]


LOWF = [
    [26.1, -1],
    [26.1, 0.3],
    [28.4, 12.2],
    [31.6, 16.8],
    [35.1, 21.1],
    [38.8, 25.3],
    [40.3, 26.8],
    [41.6, 27.3],
]  # lower field, front
LOWR = [[11.0, -1], [11.9, 0.6], [16.5, 14.7], [26.7, 27.5], [27.8, 28.0]]  # lower field, rear, left end from above
REARF = [
    [cx(x), z]
    for x, z in LOWR
    + [
        [573.4, 28.2],
        [579.6, 34.2],
        [580.7, 34.6],
        [642.2, 33.0],
        [643.2, 29.2],
        [645.0, 28.0],
        [653.0, 27.7],
        [660.0, 19.6],
        [668.0, 1.0],
        [668.6, -1],
    ]
]
PW, PT = 632.86, 2.5  # the flat face between the end curves; thickness est
STEP = 1.5  # est: how far the lower field lies behind the shell
FL = 0.68
P.part(
    "upper_shell",
    "Upper shell: end cheeks and the upper half of the walls; one piece with the control panel at the maker",
    "chassis",
    dict(w=W, d=D, h=drw(40.0, "M8F", "z 36 to 76", 0.15)),
    dims=dict(
        field_step=est(STEP, "the lower field lies a little behind the shell on REAR and UR", 0.7),
        wall=est(2.5, "usual shell", 0.8),
        joint_w=F(954).w,
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9+M8F+M8R",
        tol=0.3,
        base="lower edge of the case",
        solids=[
            dict(pts=FRONTP, d=308.06),
            dict(
                cut=True,
                pts=[
                    [-336, -1],
                    [-336.7, 11],
                    [-333.5, 16.2],
                    [-325.3, 28.2],
                    [-320, 36],
                    [320, 36],
                    [325.3, 28.2],
                    [333.5, 16.2],
                    [336.7, 11],
                    [336, -1],
                ],
                d=303.0,
            ),
            dict(cut=True, box=[PW + 0.02, 306.72, 10], at=[0, 0, 40.0 - PT]),
            dict(cut=True, box=[630, 300, 10], at=[0, 0, 32]),
            dict(
                cut=True,
                xy=[
                    [cx(12.5), HD + 0.01],
                    [cx(28.6), HD - FL],
                    [cx(651.4), HD - FL],
                    [cx(667.5), HD + 0.01],
                    [cx(667.5), HD + 3],
                    [cx(12.5), HD + 3],
                ],
                h=60,
                at=[0, 0, -5],
            ),
            dict(
                cut=True,
                xy=[
                    [cx(12.5), -HD - 0.01],
                    [cx(28.6), -HD + FL],
                    [cx(651.4), -HD + FL],
                    [cx(667.5), -HD - 0.01],
                    [cx(667.5), -HD - 3],
                    [cx(12.5), -HD - 3],
                ],
                h=60,
                at=[0, 0, -5],
            ),
            dict(cut=True, pts=[[cx(x), z] for x, z in mir(LOWF)], d=20, at=[0, HD, 0]),
            dict(cut=True, pts=REARF, d=20, at=[0, -HD, 0]),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=BLACK,
    finish="black, fine satin grain; browser field and the frame round the keys smoother than the mixer field",
    maker_part="DNK5930",
    detail=[
        "The ends slope in one slow curve from the face down to a small lip 11 mm above the lower edge.",
        "The flat face of the shell is the piece top_cover: split off here only so that its openings can be cut.",
        "Front and rear wall between the ends lie .7 mm further in.",
        "Below a step at z 63 the front and the rear panel show; at the rear the step runs 6 mm higher over the XLR sockets.",
        "The maker word on both ends is a blank zone.",
    ],
    refs=[
        ("M9", "outline, openings, joints"),
        ("M8F", "end curve, step"),
        ("M8R", "step at the rear"),
        ("TOP", "words"),
        ("UL", "left end"),
        ("UR", "right end"),
        ("S58", "number 25"),
    ],
    build=[
        "Pull the front outline to the full depth, hollow it.",
        "Cut the lower fields at the front and rear.",
        "Leave the face out: top_cover fills it flush, without a visible joint.",
    ],
    unknown=["wall thickness", "ribs inside"],
)
P.part(
    "top_cover",
    "Control panel: the flat face of the upper shell",
    "plate",
    dict(
        w=drw(PW, "M8F", "between the end curves", 0.2),
        d=drw(306.7, "M9", "front line to rear line between the ends", 0.2),
        h=est(PT, "usual shell", 0.8),
    ),
    dims=dict(joint_w=F(954).w),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=BLACK,
    finish="black, fine satin grain; browser field and the frame round the keys smoother than the mixer field",
    maker_part="DNK5930",
    detail=[
        "One piece with the end cheeks at the maker: no joint may show at x 23.6 and 656.4.",
        "Two fine joints, 1 mm wide, part the mixer from the decks.",
    ],
    refs=[("M9", "outline, openings, joints"), ("TOP", "words, surface"), ("UOWN", "real unit"), ("S58", "number 25")],
    build=["Flat plate, flush with the ends.", "Cut the openings from assembly.json.", "Print."],
)
P.part(
    "joint",
    "Fine joint between mixer and deck",
    "strip",
    dict(w=drw(1.0, "M9", "F954", 0.15), d=drw(301.4, "M9", "length", 0.3), h=est(0.6, "groove, its floor", 0.4)),
    dims=dict(opening_w=drw(1.0, "M9", "groove", 0.15), opening_d=drw(301.4, "M9", "length", 0.3)),
    profile=dict(
        kind="solids", c="drw", src="M9", tol=0.2, base="floor of the groove", solids=[dict(box=[0.98, 301.3, 0.6], at=[0, 0, 0])]
    ),
    look=dict(type="strip"),
    material="shadow in the groove",
    colour="#070708",
    finish="matt",
    refs=[("M9", "two lines"), ("TOP", "dark line"), ("UL", "real unit")],
    build=["Groove 1 mm wide, about 1 mm deep."],
    unknown=["depth"],
)
Rh = lambda x, z, dia: dict(cut=True, cyl=[dia, 14], at=[cx(x), -HD + 12, round(z - 36.0, 2)], axis=[0, -1, 0])
Rb = lambda x, z, w, h: dict(cut=True, box=[w, h, 14], at=[cx(x), -HD + 12, round(z - 36.0, 2)], axis=[0, -1, 0])


def fieldp(q, d, y):
    return dict(pts=q, d=d, at=[0, y, 0])


P.part(
    "chassis",
    "Front panel and rear panel (the lower field of the walls)",
    "chassis",
    dict(
        w=drw(657.6, "M8R", "lower field at the rear", 0.3),
        d=drw(303.7, "M9", "between the walls less the step", 1.5),
        h=drw(34.6, "M8R", "highest place, over the XLR sockets", 0.2),
    ),
    dims=dict(
        front_h=drw(27.3, "M8F", "field at the front", 0.15),
        joint_x=[drw(168.5, "M8R"), drw(510.0, "M8R")],
        joint_w=drw(1.5, "M8R", "two grooves in the rear panel", 0.15),
        insert_w=drw(66.0, "M8F", "field round the front sockets", 0.15),
        insert_h=drw(23.0, "M8F", "field round the front sockets", 0.15),
        wall=est(2.5, "usual shell", 0.8),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8F+M8R",
        tol=0.3,
        base="lower edge of the case",
        solids=[
            fieldp([[cx(x + (0.15 if x < 340 else -0.15)), max(z - 0.15, 0)] for x, z in mir(LOWF)], 3.0, HD - FL - STEP - 1.5),
            fieldp([[round(x * 0.9995, 2), max(z - 0.15, 0)] for x, z in REARF], 3.0, -HD + FL + STEP + 1.5),
            dict(box=[600, 2.0, 1.5], at=[0, -HD + 6, 0]),
            dict(box=[600, 2.0, 1.5], at=[0, HD - 6, 0]),
            *[
                dict(cut=True, pts=[[a, b + 14.0] for a, b in rr(66.2, 23.2, 1.0, cx(x))], d=30, at=[0, HD, 0])
                for x in (95.0, 585.0)
            ],
            *[Rh(x, 50.63, 11.7) for x in (538.0, 552.0, 567.0, 581.1)],
            *[Rh(x, 56.6, 23.0) for x in (602.5, 628.5)],
            Rh(520.0, 50.55, 8.2),
            Rb(110.49, 49.7, 10.4, 9.6),
            Rb(89.49, 49.1, 14.8, 10.6),
            Rb(69.49, 49.45, 9.4, 9.7),
            Rb(140.49, 50.1, 3.31, 7.31),
            Rb(648.0, 49.1, 9.6, 5.8),
            *[
                dict(cut=True, box=[1.5, 28, 2.4], at=[cx(x), -HD + FL + STEP + 0.6, 14.0], axis=[0, -1, 0])
                for x in (169.25, 510.75)
            ],
            dict(
                cut=True,
                rz=[[10.45, 0], [10.75, 0], [10.75, 2], [10.45, 2], [10.45, 0]],
                at=[cx(140.49), -HD + FL + STEP + 0.4, 14.1],
                axis=[0, -1, 0],
            ),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=LOW,
    finish="black, coarser grain than the shell, looks greyer",
    maker_part="DNK5931 (front), DNK5932 or DNK5933, DNK5935, DNK5937 by country (rear)",
    detail=[
        "Two pieces at the maker: front panel and rear panel; here one for the build.",
        "Front: a smoother sunk field round the PHONES sockets and one round MIC/AUX THRU and MIC 2.",
        "Rear: two upright joints part the middle with the maker logo and the type label from the sockets.",
        "A round thin ring, 21.5 mm, surrounds the security slot.",
    ],
    refs=[
        ("M8F", "front"),
        ("M8R", "rear"),
        ("FRONT", "grain and words"),
        ("REAR", "grain and words"),
        ("S58", "numbers 26 and 27"),
    ],
    build=["Two upright sheets that fill the lower field, 1.5 mm behind the shell.", "Openings for the sockets."],
    unknown=["how deep the field lies"],
)


def insert(pid, name, holes, x):
    P.part(
        pid,
        name,
        "panel",
        dict(w=drw(66.0, "M8F", "outline", 0.15), d=est(2.0, "wall", 1), h=drw(23.0, "M8F", "outline", 0.15)),
        dims=dict(corner_r=drw(1.0, "M8F", "corner", 0.3)),
        profile=dict(
            kind="solids",
            c="drw",
            src="M8F",
            tol=0.2,
            base="lower edge",
            solids=[dict(pts=[[a, b + 11.5] for a, b in rr(65.8, 22.8, 1.0)], d=2.0)] + holes,
        ),
        look=dict(type="plate"),
        material="ABS (est)",
        colour="#303032",
        finish="smooth satin",
        detail=["Part of the front panel; a fine groove runs round it."],
        refs=[("M8F", "outline and openings"), ("FRONT", "surface and words")],
        build=["Flat plate with openings."],
    )


insert(
    "insert_left",
    "Field round the PHONES sockets",
    [
        dict(cut=True, cyl=[11.8, 8], at=[83.0 - 95, 4, 51.09 - 38.5], axis=[0, -1, 0]),
        dict(cut=True, cyl=[8.2, 8], at=[107.97 - 95, 4, 51.09 - 38.5], axis=[0, -1, 0]),
    ],
    95,
)
insert(
    "insert_right",
    "Field round MIC/AUX THRU and MIC 2",
    [
        dict(cut=True, cyl=[11.8, 8], at=[608.0 - 585, 4, 50.08 - 38.5], axis=[0, -1, 0]),
        dict(cut=True, box=[14.8, 8.6, 8], at=[563.5 - 585, 4, 49.6 - 38.5], axis=[0, -1, 0]),
    ],
    585,
)

# ---- underside: y of the drawing + 8.16 is y from the rear line ------------------------------------------------------------------
bx, by = lambda x: cx(x), lambda y: round(float(y) + 8.16 - HD, 2)


def band(a, b, y1=None):  # two lines of the left half, mirrored to a closed outline
    q = [[85.0, a[0][1]]] + a
    w = [[85.0, b[0][1]]] + b
    return (
        [[bx(x), by(y)] for x, y in q]
        + [[-bx(x), by(y)] for x, y in q[::-1]]
        + [[-bx(x), by(y)] for x, y in w]
        + [[bx(x), by(y)] for x, y in w[::-1]]
    )


RQ = dict(
    k0=[(238.2, 73.9), (239.8, 73.6), (274.7, 60.9), (286.1, 58.9)],
    k1=[(238.2, 76.9), (240.8, 76.4), (275.7, 63.7), (286.1, 61.9)],
    g0=[(238.2, 79.4), (241.7, 78.8), (276.6, 66.0), (286.1, 64.4)],
    g1=[(238.2, 81.2), (242.3, 80.4), (277.2, 67.7), (286.1, 66.2)],
    g2=[(238.2, 95.6), (247.2, 94.0), (282.1, 81.3), (286.1, 80.6)],
    g3=[(238.2, 97.4), (247.8, 95.7), (282.7, 83.0), (286.1, 82.4)],
    b0=[(238.2, 99.9), (248.7, 98.0), (283.6, 85.3), (286.1, 84.9)],
    b1=[(191.5, 196.9), (205.4, 199.3), (250.7, 215.8), (256.7, 216.9)],
    h0=[(191.5, 199.4), (204.5, 201.7), (249.9, 218.2), (256.7, 219.4)],
    h1=[(191.5, 201.2), (203.9, 203.3), (249.2, 219.8), (256.7, 221.2)],
    h2=[(191.5, 215.6), (199.0, 216.9), (244.3, 233.4), (256.7, 235.6)],
    h3=[(191.5, 217.4), (198.4, 218.6), (243.7, 235.1), (256.7, 237.4)],
    m0=[(191.5, 219.9), (197.5, 220.9), (242.8, 237.4), (256.7, 239.9)],
    m1=[(191.5, 222.9), (196.5, 223.7), (241.8, 240.2), (256.7, 242.9)],
)
B2 = lambda a, b: band(RQ[a], RQ[b])
DOMES = [(162.0, 171.86), (135.0, 249.86), (108.0, 171.86)]
DOMES += [(680 - x, y) for x, y in DOMES]
SCR = [(164.5, 9.36), (243.0, 34.86), (243.0, 121.86), (243.0, 261.86), (155.0, 270.66)]
SCR += [(680 - x, y) for x, y in SCR]


def slot(s):
    e = 162.0 if s < 0 else 518.0
    f = 94.0 if s < 0 else 586.0
    return (
        [[bx(f), by(155.3)]]
        + [
            [bx(e - s * 16.6 * math.sin(math.radians(a))), by(171.9 - 16.6 * math.cos(math.radians(a)))]
            for a in range(0, 181, 15)
        ]
        + [[bx(f), by(188.5)]]
    )


PLR = [[-310, by(-1.14)], [310, by(-1.14)], [310, by(291.86)], [-310, by(291.86)]]
CUPS = [circ(28.2, bx(x), by(y)) for x, y in DOMES] + [circ(16.0, bx(x), by(y)) for x, y in SCR]
P.part(
    "bottom_plate",
    "Bottom plate, steel",
    "panel",
    dict(
        w=drw(620.0, "M13", "drawn from foot to foot; its ends lie hidden under the feet", 20),
        d=drw(293.0, "M13", "visible plate", 0.3),
        h=est(8.0, "block that holds the pressed shapes; the sheet itself is about 1 mm", 1),
    ),
    dims=dict(
        sheet=est(1.0, "steel sheet", 0.3),
        groove_w=drw(18.0, "M13", "pressed channel", 0.3),
        groove_floor_w=drw(14.4, "M13", "pressed channel", 0.3),
        groove_deep=est(3.0, "shading on UBOT", 1.5),
        cup_dia=drw(28.2, "M13", "six large round cups", 0.15),
        cup_floor_dia=drw(10.0, "M13", "their floor", 0.15),
        cup_deep=est(7.0, "the floor stands off its rim centre by up to 8 mm on UBOT, seen at an angle", 2.5),
        screw_cup_dia=drw(16.0, "M13", "ten small cups with a screw", 0.15),
        screw_cup_floor=drw(10.0, "M13", "their floor", 0.15),
        screw_cup_deep=est(2.5, "shading", 1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13+UBOT",
        tol=0.4,
        base="lower face",
        solids=[
            dict(xy=PLR, holes=[B2("g0", "g3"), B2("h0", "h3")] + CUPS, h=1.5),
            dict(xy=PLR, holes=[B2("g1", "g2"), B2("h1", "h2")] + CUPS, h=1.5, at=[0, 0, 1.5]),
            dict(xy=PLR, holes=[circ(28.2, bx(x), by(y)) for x, y in DOMES], h=4.0, at=[0, 0, 3.0]),
            dict(xy=PLR, h=1.0, at=[0, 0, 7.0]),
        ]
        + [
            dict(rz=[[5.0, 7.05], [7.5, 4.5], [12.0, 2.2], [14.1, 0], [14.2, 0], [14.2, 7.05], [5.0, 7.05]], at=[bx(x), by(y), 0])
            for x, y in DOMES
        ]
        + [
            dict(rz=[[5.0, 2.5], [8.0, 0], [8.1, 0], [8.1, 3.05], [0, 3.05], [0, 2.5], [5.0, 2.5]], at=[bx(x), by(y), 0])
            for x, y in SCR
        ]
        + [
            dict(xy=B2("k0", "k1"), h=0.06, at=[0, 0, -0.05], colour="#121213"),
            dict(xy=B2("m0", "m1"), h=0.06, at=[0, 0, -0.05], colour="#121213"),
            dict(
                xy=B2("b0", "b1"),
                holes=[slot(-1), slot(1)] + [circ(20.0, bx(x), by(121.86)) for x in (243.0, 437.0)],
                h=0.06,
                at=[0, 0, -0.05],
                colour="#121213",
            ),
        ],
    ),
    look=dict(type="plate"),
    material="steel sheet, painted",
    colour="#c9c8c2",
    finish="light grey, satin; black printed band and two black lines",
    maker_part="DNA1425",
    detail=[
        "Two channels run from foot to foot; they bend outward in the middle.",
        "Between them a black field with white words, open round the four middle cups and two screws.",
        "Six large cups and ten small cups with a screw.",
        "The band carries the maker logo: blank zone.",
    ],
    refs=[("M13", "all outlines"), ("UBOT", "colours, words, shapes"), ("S52", "number 2")],
    build=["Flat plate, press the two channels and the cups inward.", "Print the band."],
    unknown=["depth of channels and cups"],
)
P.part(
    "screw_bottom",
    "Screw of the bottom plate, M3 x 6",
    "screw",
    dict(dia=drw(6.3, "M13", "head", 0.15), h=est(2.0, "pan head", 0.4)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M13",
        tol=0.3,
        solids=[
            dict(rz=[[0, 0], [3.15, 0], [3.0, 1.0], [2.0, 1.8], [0, 2.0]]),
            dict(cut=True, box=[3.6, 0.8, 2], at=[0, 0, 0.9]),
            dict(cut=True, box=[0.8, 3.6, 2], at=[0, 0, 0.9]),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#a9abad",
    finish="zinc",
    maker_part="BBZ30P060FTC (est: number 22)",
    refs=[("M13", "ten screws"), ("UBOT", "real unit"), ("S52", "number 22")],
    build=["Pan head with a cross."],
)
LEGP = [
    [13.09, 36.0],
    [16.5, 27.4],
    [20.4, 20.1],
    [24.9, 13.2],
    [29.8, 6.5],
    [31.9, 4.4],
    [34.3, 2.8],
    [37.0, 1.8],
    [40.0, 1.5],
    [75.4, 1.5],
    [77.4, 1.6],
    [80.2, 2.4],
    [82.8, 3.8],
    [85.0, 5.7],
    [88.9, 10.9],
    [93.5, 17.8],
    [97.6, 25.0],
    [101.2, 32.5],
    [102.29, 36.0],
]
LEGS = [[-146.5, 34.5], [-122.0, 0], [122.0, 0], [146.5, 34.5]]  # y from the middle, height over the lower face


def legpocket(poly, deep, s):  # laid along the leaning end: (24.5, 34.5) is its lean
    return dict(
        cut=True,
        pts=[[round(x - 57.69, 2), round((z - 1.5) / 0.8153, 2)] for x, z in poly],
        d=round(2 * deep * 0.8153, 2),
        at=[0, s * 122.0, 0],
        axis=[0, round(s * 0.579, 4), 0.8153],
    )


PK1 = [
    [28.0, 32.4],
    [31.0, 26.6],
    [37.4, 17.0],
    [39.8, 14.2],
    [42.1, 13.4],
    [73.3, 13.4],
    [75.7, 14.2],
    [78.1, 17.0],
    [84.5, 26.6],
    [87.4, 32.4],
]
PK2 = [
    [33.3, 32.4],
    [35.6, 30.1],
    [40.8, 22.0],
    [43.1, 19.0],
    [43.9, 18.7],
    [71.6, 18.7],
    [72.8, 19.5],
    [78.2, 27.3],
    [81.1, 32.4],
]


def foot(pid, name, m):
    k = -1 if m else 1
    ln = [[k * (x - 57.69), z - 1.5] for x, z in LEGP]
    P.part(
        pid,
        name,
        "foot",
        dict(
            w=drw(89.2, "M8F", "at the case", 0.15),
            d=drw(293.0, "M13", "at the case", 0.2),
            h=drw(34.5, "M8F", "z 1.5 to 36", 0.15),
        ),
        dims=dict(
            lower_w=drw(35.4, "M8F", "flat lower face", 0.4),
            lower_d=drw(244.0, "M13", "flat lower face: both ends lean in", 0.5),
            end_panel_deep=drw(4.0, "M13+M8F", "the sunk panel in each end lies parallel to the end", 0.7),
            well_dia=drw(12.6, "M13", "screw wells", 0.15),
            pad_field=drw(10.6, "M13", "sunk square for the pad", 0.15),
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="M8F+M13",
            tol=0.4,
            base="lower face",
            solids=[
                dict(
                    pts=[[round(a, 2), round(b, 2)] for a, b in (ln if not m else ln[::-1])],
                    d=293.0,
                    within=dict(side=LEGS, w=140),
                )
            ]
            + [legpocket(PK1 if not m else PK1, 2.0, s) for s in (-1, 1)]
            + [legpocket(PK2, 4.0, s) for s in (-1, 1)]
            + [dict(cut=True, cyl=[12.6, 11], at=[0, by(y) - by(145.36), -1]) for y in (47.86, 242.86)],
        ),
        look=dict(type="foot"),
        material="ABS (est)",
        colour="#2b2b2d",
        finish="black, fine grain",
        maker_part="DNK5864",
        detail=[
            "Trough-shaped: outer side curved, lower face flat; each end leans in and carries a sunk six-sided panel.",
            "Two screws in deep wells hold it; the manual asks to take it off for mounting.",
        ],
        refs=[
            ("M8F", "outline"),
            ("M13", "from below"),
            ("FRONT", "sunk end panel"),
            ("REAR", "sunk end panel"),
            ("UBOT", "real unit"),
            ("S52", "number 3"),
        ],
        build=["Pull the outline to the full depth, cut both ends leaning.", "Sink the end panels.", "Drill the wells."],
        unknown=["inside"],
    )


foot("foot_left", "Foot, left", False)
foot("foot_right", "Foot, right", True)
P.part(
    "foot_rubber",
    "Rubber pad under a foot",
    "foot",
    dict(w=drw(9.0, "M13", "square", 0.15), d=drw(9.0, "M13", "square", 0.15), h=drw(1.5, "M8F", "z 0 to 1.5", 0.2)),
    look=dict(type="foot"),
    material="rubber",
    colour="#111112",
    finish="matt",
    maker_part="VEB1349",
    refs=[("M13", "four squares"), ("M8F", "under the feet"), ("S52", "number 4")],
    build=["Flat square pad."],
)
P.part(
    "foot_screw",
    "Screw of a foot, M3 x 8",
    "screw",
    dict(dia=drw(7.0, "M13", "smallest circle in the well", 0.3), h=est(2.0, "pan head", 0.5)),
    look=dict(type="screw"),
    material="steel, black",
    colour="#1b1b1c",
    finish="black",
    maker_part="PMB30P080FTB",
    refs=[("M13", "arrows show them"), ("S52", "number 24")],
    build=["Pan head with a cross at the bottom of the well."],
    unknown=["depth of the well"],
)

# ---- keys -------------------------------------------------------------------------------------------------------------------
KH = hz(77.5, "upper edge of the keys")
KR = [("M9", "opening and edges"), ("TOP", "lit"), ("UL", "without light")]


def key(pid, name, op, top, lit, maker, part, refs=(), detail=(), off=OPAL, h=None):
    h = h or KH
    w, d = top[0] + 0.9, top[1] + 0.9
    P.part(
        pid,
        name,
        "button",
        dict(
            w=drw(round(w, 2), "M9", "between opening and upper edge", 0.3),
            d=drw(round(d, 2), "M9", "between opening and upper edge", 0.3),
            h=h,
            corner_r=drw(0.7, "M9", "corner", 0.2),
        ),
        dims=dict(
            opening_w=op.w,
            opening_d=op.h,
            opening_corner_r=op.r or 1.0,
            top_w=drw(top[0], "M9", "upper edge", 0.15),
            top_d=drw(top[1], "M9", "upper edge", 0.15),
        ),
        look=dict(type="button", style="plain", **({"light": lit} if lit else {})),
        profile=dict(
            kind="solids",
            c="drw",
            src="M9+M8F",
            tol=0.2,
            base="top face",
            solids=[
                dict(
                    inset=[[0, -1.0], [0, float(h) - 0.55], [0.12, float(h) - 0.2], [0.45, float(h)]],
                    w=w,
                    d=d,
                    r=0.8,
                    colour=lit or off,
                    **(dict(glow=0.6) if lit else {}),
                )
            ],
        ),
        material="milky plastic, translucent" if lit or off == OPAL else "plastic, black",
        colour=lit or off,
        finish="satin",
        light=dict(colour=lit, where="whole key, evenly", off=f"milky white ({OPAL})") if lit else None,
        maker_part=part,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key over a tact switch", 0.3)),
        detail=list(detail),
        refs=KR + list(refs),
        build=["Block with a small bevel, in a close dark opening."],
    )


L_, S_ = (11.38, 6.39), (6.38, 6.31)
key(
    "key_wide_amber",
    "Key 11.4 x 6.4 mm, yellow light (HOT CUE, RELOOP, SYNC, CUE)",
    F(193),
    L_,
    AMB,
    None,
    "DAC2744 to DAC2748, DAC2750, DAC2742, DAC2657",
    detail=["Figure or word dark on the lit key, black on the milky key."],
)
key("key_wide_black", "Key 11.4 x 6.4 mm, black (BACK, LOAD PREPARE)", F(1756), L_, None, None, "DAC2738", off="#2c2d30")
key("key_area", "AREA MOVE key", F(1758), L_, "#dfe9ef", None, "DAC2657")
key("key_small_amber", "Key 6.4 mm square, yellow light", F(1748), S_, AMB, None, "DAC2662, DAC2754")
key("key_rec", "REC MODE key", F(161), S_, "#f2a531", None, "DAC2662", detail=["Darker orange than the HOT CUE keys."])
key("key_small_red", "MASTER TEMPO key", F(163), S_, REDL, None, "DAC2662")
key(
    "key_small_black", "Key 6.4 mm square, black (SELECT, TEMPO RANGE)", F(187), S_, None, None, "DAC2663, DAC2755", off="#26272a"
)
key("key_vinyl", "JOG MODE key", F(206), L_, "#7f8cff", None, "DAC2751", detail=["Blue light, word VINYL."])
key("key_rev", "REV key", F(202), L_, REDL, None, "DAC2741", detail=["Stands in a sunk frame."])
key("key_slip", "SLIP key", F(211), L_, REDL, None, "DAC2752", detail=["Stands in a sunk frame."])
key(
    "key_load",
    "LOAD key",
    F(205),
    L_,
    "#e4f0ff",
    None,
    "DAC2743 (A), DAC2756 (B)",
    detail=["White light; stands in a sunk frame."],
)
P.part(
    "key_shift",
    "SHIFT key",
    "button",
    dict(
        w=drw(12.6, "M9", "F213 less the gap", 0.2),
        d=drw(7.6, "M9", "F213 less the gap", 0.2),
        h=KH,
        corner_r=drw(0.7, "M9", "corner", 0.2),
    ),
    dims=dict(opening_w=F(213).w, opening_d=F(213).h, opening_corner_r=F(213).r, label_w=F(215).w, label_d=F(215).h),
    look=dict(type="button", style="plain"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9+M8F",
        tol=0.2,
        base="floor of the frame",
        solids=[dict(inset=[[0, -0.5], [0, 1.6], [0.3, 2.0], [0.6, 2.3]], w=12.6, d=7.6, r=0.8)],
    ),
    material="plastic, black",
    colour="#1e1f21",
    finish="satin",
    maker_part="DAC2740",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key over a tact switch", 0.3)),
    detail=["Light word field on the key; stands in a sunk frame."],
    refs=[("M9", "three outlines"), ("TOP", "frame"), ("UL", "real unit")],
    build=["Block with a small bevel."],
)


def frame(pid, name, o, inr, deep, r, refs, part="DNK5930"):
    P.part(
        pid,
        name,
        "panel",
        dict(w=o.w, d=o.h, h=est(deep, "shallow, from its shadow", 0.6)),
        dims=dict(
            opening_w=o.w,
            opening_d=o.h,
            opening_corner_r=o.r,
            floor_w=drw(inr[0], "M9", "inner line", 0.2),
            floor_d=drw(inr[1], "M9", "inner line", 0.2),
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="M9",
            tol=0.4,
            base="floor",
            solids=[
                dict(xy=rr(float(o.w) - 0.05, float(o.h) - 0.05, r), h=0.3, colour="#0c0c0d"),
                dict(xy=rr(float(o.w) - 0.05, float(o.h) - 0.05, r), holes=[rr(inr[0], inr[1], max(r - 1, 0.4))], h=deep - 0.05),
            ],
        ),
        look=dict(type="plate"),
        material="part of the panel",
        colour=BLACK,
        finish="smooth satin",
        maker_part=part,
        refs=refs,
        build=["Shallow box, the key stands in it."],
        unknown=["depth"],
    )


frame(
    "key_frame",
    "Sunk frame round REV, SLIP and LOAD",
    F(200),
    (13.3, 8.3),
    0.8,
    2.1,
    [("M9", "outline"), ("TOP", "dark frame"), ("UOWN", "real unit")],
)
frame(
    "shift_frame",
    "Sunk frame round SHIFT",
    F(212),
    (18.5, 12.0),
    0.8,
    1.5,
    [("M9", "two outlines"), ("TOP", "bright edge"), ("UL", "real unit")],
)


def round_key(pid, name, op, dia, top, h, lit, col, part, rz, refs, detail, extra=()):
    P.part(
        pid,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(opening_dia=op, top_dia=top),
        look=dict(type="button", style="dome", **({"light": lit} if lit else {})),
        light=(
            dict(
                colour=lit,
                where="whole key" if col == lit else "sign in the face",
                off="milky white" if col == lit else "sign grey",
            )
            if lit
            else None
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="M9+M8F",
            tol=0.3,
            base="top face",
            solids=[dict(rz=rz, **(dict(glow=0.6) if col == lit and lit else {}))] + list(extra),
        ),
        material="milky plastic" if col == lit else "plastic, black" if not lit else "plastic with a turned metal cap",
        colour=col,
        finish="satin" if col != "#c9cacc" else "turned metal face with a bright bevel",
        maker_part=part,
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "key over a tact switch", 0.3)),
        detail=detail,
        refs=[("M9", "circles"), ("TOP", "from above"), *refs],
        build=["Turned outline in a dark round opening."],
    )


DOMEH = photo(2.6, "UL", "white dome against the flat keys", 0.7)
DRZ = [[0, -1], [6.4, -1], [6.4, 1.2], [6.15, 1.9], [5.4, 2.4], [0, 2.6]]
round_key(
    "key_loop",
    "IN, OUT and ON/OFF key",
    drw(15.0, "M9", "outer circle of ON/OFF; 16.0 at IN and OUT", 0.5),
    F(217).dia,
    F(218).dia,
    DOMEH,
    AMB,
    AMB,
    "DAC2671",
    DRZ,
    [("UL", "without light, side")],
    ["Round white key with a rounded edge; a wide slope in the panel leads down to it."],
)
round_key(
    "key_tap",
    "TAP key",
    F(2322).dia,
    drw(12.6, "M9", "inside the opening", 0.3),
    F(2323).dia,
    photo(1.8, "UR", "low dome", 0.6),
    None,
    "#2b2c2f",
    "DAC2749",
    [[0, -1], [6.3, -1], [6.3, 0.6], [5.9, 1.2], [5.3, 1.6], [0, 1.8]],
    [("UR", "real unit")],
    ["Black, white word."],
)
MET = [[0, -1.5], [12.95, -1.5], [12.95, 0.8], [12.7, 1.2], [11.71, 1.5], [0, 1.5]]
for pid, nm, op, lit, part in (
    ("key_play", "PLAY/PAUSE key", F(158), "#8bea3a", "DAC2682"),
    ("key_cue", "CUE key", F(155), "#ffc21a", "DAC2757"),
):
    round_key(
        pid,
        nm,
        op.dia,
        F(156).dia,
        F(157).dia,
        KH,
        lit,
        "#c9cacc",
        part,
        MET,
        [("UL", "real unit")],
        ["Turned metal face with radial glints, bright bevel.", "Dark sloped ring round it, 30 mm.", "Sign lit from below."],
    )


# ---- knobs: same maker parts as on the DDJ-ERGO; heights and widths read again from the front and rear drawing of this unit -----------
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
KN = [("M8F", "from the front"), ("M8R", "from behind"), ("M9", "plan"), ("REAR", "close, from behind"), ("UL", "real unit")]
SW300 = dict(kind="rotate", axis="z", range_deg=drw(300, "M9", "MIN and MAX line at 150 degrees each side", 3))
P.part(
    "knob_l",
    "Knob with pointer, large",
    "knob",
    dict(
        dia=drw(12.3, "M8F", "over the skirt", 0.15),
        skirt_dia=F(596).dia,
        h=hz(94.68, "flat top"),
        top_dia=drw(9.1, "M8F", "flat top", 0.3),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2a2a2a", body_color="#0d0d0e", ribs=12),
    dims=dict(
        gap=hz(77.2, "under the skirt"),
        pointer_top=hz(95.18, "pointer stands proud"),
        groove_w=drw(1.9, "M8R", "groove", 0.2),
        groove_count=drw(12, "M8R", "spacing of the grooves", 0),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8F+M8R",
        tol=0.15,
        base="top face",
        solids=fluted(
            [[0, 1.2], [7.5, 1.2], [7.5, 2.2], [6.15, 3.0], [6.0, 5.0], [5.1, 18.06], [4.45, 18.68], [0, 18.68]],
            5.55,
            4.2,
            4.55,
            18.68,
            2.0,
            skip=(0,),
        )
        + [
            shaft(2.0),
            rib(
                [
                    (6.1, 2.9),
                    (6.5, 3.1),
                    (6.25, 5.0),
                    (5.4, 18.1),
                    (5.0, 18.9),
                    (4.6, 19.18),
                    (-0.6, 19.18),
                    (-0.6, 18.5),
                    (4.4, 18.5),
                    (5.0, 12),
                ]
            ),
        ],
    ),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black, white pointer",
    maker_part="DAA1284",
    motion=SW300,
    detail=[
        "Skirt floats 1.2 mm over the panel.",
        "White pointer from the middle of the top over the edge and down to the skirt.",
        "Circular hairlines on the flat top.",
    ],
    refs=KN + [("S52", "number 6")],
    build=["Turn the outline.", "Cut the grooves with round lower ends.", "Add the pointer."],
)


def small(pid, name, part, num, motion):
    P.part(
        pid,
        name,
        "knob",
        dict(
            dia=drw(9.3, "M8R", "over the skirt", 0.2),
            skirt_dia=F(1908).dia,
            h=hz(89.7, "flat top"),
            top_dia=drw(6.4, "M8R", "flat top", 0.3),
        ),
        look=dict(type="knob", style="knob_pointer fluted", cap_color="#2a2a2a", body_color="#0d0d0e", ribs=12),
        dims=dict(
            gap=hz(77.2, "under the skirt"), pointer_top=hz(90.2, "pointer stands proud"), groove_w=drw(1.3, "M8R", "groove", 0.2)
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="M8R",
            tol=0.15,
            base="top face",
            solids=fluted(
                [[0, 1.2], [6.5, 1.2], [6.5, 2.4], [4.65, 3.0], [4.38, 4.9], [3.7, 13.2], [3.2, 13.7], [0, 13.7]],
                4.05,
                4.6,
                3.2,
                13.7,
                1.35,
                skip=(0,),
            )
            + [
                shaft(2.0),
                rib(
                    [
                        (4.6, 2.9),
                        (4.9, 3.1),
                        (4.65, 4.9),
                        (3.95, 13.2),
                        (3.6, 13.9),
                        (3.2, 14.2),
                        (-0.4, 14.2),
                        (-0.4, 13.5),
                        (3.0, 13.5),
                        (3.6, 9),
                    ],
                    0.9,
                ),
            ],
        ),
        material="plastic",
        colour="#0d0d0e",
        finish="satin black, white pointer",
        maker_part=part,
        motion=motion,
        refs=KN + [("S52", num)],
        build=["As the large knob."],
    )


small("knob_s", "Knob with pointer, small", "DAA1262", "number 7", SW300)
small(
    "knob_sel",
    "FX CH SELECT knob, four steps",
    "DAA1275",
    "number 10",
    dict(
        kind="rotate",
        axis="z",
        positions=["A", "B", "MASTER", "MIC/AUX"],
        range_deg=photo(90, "TOP", "dots at 15 and 45 degrees each side", 4),
    ),
)
P.part(
    "knob_fx",
    "EFFECT SELECT and PARAMETER knob without pointer",
    "encoder",
    dict(
        dia=F(544).dia,
        skirt_dia=F(543).dia,
        h=photo(18.0, "REAR", "flat top seen between the pointer knobs, as high as these to 1 mm", 1.0),
        top_dia=F(545).dia,
    ),
    look=dict(type="encoder", style="encoder fluted", cap_color="#2a2a2a", ribs=12),
    dims=dict(groove_count=photo(12, "TOP", "edge of the top", 0)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9+REAR",
        tol=0.5,
        base="top face",
        solids=fluted(
            [[0, 1.0], [6.8, 1.0], [6.8, 1.9], [6.1, 2.6], [6.0, 4.4], [5.2, 17.4], [4.8, 18.0], [0, 18.0]],
            5.6,
            4.0,
            4.75,
            18.0,
            2.0,
        )
        + [shaft(2.0)],
    ),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black, circular hairlines on the flat top",
    maker_part="DAA1274",
    motion=dict(kind="rotate", axis="z", range_deg=None, pushes=None),
    refs=[("M9", "three circles"), ("REAR", "height"), ("UMIX", "real unit"), ("S52", "number 9")],
    build=["Turn the outline, cut the grooves."],
    unknown=["whether it can be pushed"],
)
P.part(
    "knob_auto",
    "AUTO knob, turns and pushes",
    "encoder",
    dict(dia=F(493).dia, h=hz(88.0, "flat top", 0.2), top_dia=F(494).dia),
    dims=dict(groove_count=est(12, "as the other knobs", 0), width_seen=drw(11.6, "M8F", "over the panel", 0.15)),
    look=dict(type="encoder", style="encoder fluted", cap_color="#2a2a2a", ribs=12),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9+M8F",
        tol=0.4,
        base="top face; the knob runs on into its dish",
        solids=fluted(
            [[0, -1.6], [6.6, -1.6], [6.5, -1.1], [6.05, -0.5], [5.95, 0.4], [5.4, 11.3], [4.85, 12.0], [0, 12.0]],
            5.6,
            1.2,
            4.9,
            12.0,
            1.9,
        ),
    ),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black, circular hairlines on the flat top",
    maker_part="DAA1273",
    motion=dict(kind="rotate", axis="z", range_deg=None, pushes=True),
    refs=[("M8F", "height"), ("M9", "circles"), ("UOWN", "real unit, close"), ("S52", "number 8")],
    build=["Turn the outline, cut the grooves."],
)


def dish(pid, name, o, floor, deep, refs):
    P.part(
        pid,
        name,
        "ring",
        dict(dia=o.dia, h=est(deep, "sloped dark wall", 0.8), inner_dia=drw(floor, "M9", "inner circle", 0.2)),
        dims=dict(opening_dia=o.dia),
        profile=dict(
            kind="solids",
            c="drw",
            src="M9",
            tol=0.4,
            base="floor",
            solids=[
                dict(
                    rz=[
                        [floor / 2, 0],
                        [float(o.dia) / 2, 0],
                        [float(o.dia) / 2, deep - 0.05],
                        [float(o.dia) / 2 - 0.4, deep],
                        [floor / 2 + 0.3, 0.3],
                        [floor / 2, 0],
                    ]
                ),
                dict(cyl=[floor + 0.2, 0.25], at=[0, 0, 0], colour="#060606"),
            ],
        ),
        look=dict(type="ring"),
        material="part of the panel",
        colour="#0f0f10",
        finish="satin",
        refs=refs,
        build=["Sloped ring."],
        unknown=["depth"],
    )


dish("auto_dish", "Dish round the AUTO knob", F(490), 15.2, 2.2, [("M9", "circles"), ("UOWN", "close")])
dish("browse_dish", "Dish round the BROWSE knob", F(1814), 20.9, 2.6, [("M9", "circles"), ("TOP", "dark ring")])
P.part(
    "browse_knob",
    "BROWSE knob, turns and pushes",
    "encoder",
    dict(dia=drw(18.68, "M8R", "at the panel", 0.15), h=hz(88.9, "flat top"), top_dia=drw(15.0, "M8R", "flat top", 0.2)),
    dims=dict(
        flute_w=drw(2.7, "M8R", "flute", 0.2),
        flutes=drw(12, "M9", "round the edge", 0),
        upper_dia=drw(18.04, "M8R", "at z 87.4", 0.15),
    ),
    look=dict(type="encoder", style="encoder fluted", cap_color="#3a3b3c", ribs=12),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8R+M9",
        tol=0.2,
        base="top face; the knob runs on into its dish",
        solids=[dict(rz=[[0, -1.8], [9.4, -1.8], [9.34, 0], [9.02, 11.37], [8.8, 11.9], [7.5, 12.9], [0, 12.9]])]
        + [
            dict(
                cut=True,
                cyl=[2.7, 14.2],
                at=[
                    round(9.75 * math.sin(math.radians(30 * i + 15)), 3),
                    round(-9.75 * math.cos(math.radians(30 * i + 15)), 3),
                    -1.7,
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
    refs=[("M8R", "from behind"), ("M9", "plan"), ("TOP", "from above"), ("S52", "number 5")],
    build=["Turn the outline.", "Cut 12 rounded flutes."],
)

# ---- faders and switches -------------------------------------------------------------------------------------------------------
HALF = [[0.72, 1.2], [4.33, 1.2], [2.9, 15.7], [2.4, 16.1], [0.78, 16.2], [0.6, 16.0]]


def capsolids():
    return [
        dict(
            pts=[[s * x, z] for x, z in (HALF if s > 0 else HALF[::-1])],
            d=22.0,
            turn=90,
            within=dict(
                pts=[
                    [-11.0, 1.1],
                    [11.0, 1.1],
                    [11.0, 13.8],
                    [10.7, 15.0],
                    [10.1, 15.8],
                    [8.6, 16.2],
                    [-8.6, 16.2],
                    [-10.1, 15.8],
                    [-10.7, 15.0],
                    [-11.0, 13.8],
                ],
                d=20,
            ),
        )
        for s in (1, -1)
    ] + [
        dict(
            pts=[
                [-10.5, 1.15],
                [10.5, 1.15],
                [10.45, 14.0],
                [10.2, 15.0],
                [9.5, 15.5],
                [8.5, 15.8],
                [-8.5, 15.8],
                [-9.5, 15.5],
                [-10.2, 15.0],
                [-10.45, 14.0],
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
                w=drw(22.0, "M9", "long side", 0.15),
                d=drw(9.0, "M9", "at the lower edge", 0.2),
                h=hz(92.2, "top"),
                color="#1b1c1e",
                finish="satin",
                line=True,
                line_color="#f2f2f2",
            )
        ),
        dims=dict(
            lower_edge_h=hz(77.2, "gap over the panel"),
            top_d=drw(5.8, "M9", "top", 0.3),
            corner_r=drw(2.5, "M8F", "upper corners", 0.3),
        ),
        look=dict(type=look, style="tall", cap_color="#1b1c1e"),
        profile=dict(kind="solids", c="drw", src="M8F+M9", tol=0.2, base="panel", solids=capsolids()),
        material="plastic",
        colour="#1b1c1e",
        finish="satin black, white line",
        maker_part="DAC2684 with DAC2685 (white plate)",
        motion=dict(
            kind="slide",
            axis=n,
            travel_mm=(
                drw(44.0, "M9", "between the outer lines of the scale", 0.2)
                if n == "y"
                else drw(43.0, "M9", "between the outer lines of the scale", 0.2)
            ),
        ),
        detail=[
            "A black cap split along its long side; a white plate stands in the split and shows on top and at both narrow ends."
        ],
        refs=[
            ("M8F", "long and narrow side"),
            ("M9", "plan"),
            ("UR", "real unit"),
            ("UMIX", "real unit"),
            ("S52", "numbers 11 and 12"),
        ],
        build=["Wedge from the two outlines, split it, add the white plate."],
    )


fader("fader_cap", "Channel fader cap", "channel_fader", "y")
fader("crossfader_cap", "Crossfader cap", "crossfader", "x")
P.part(
    "tempo_cap",
    "TEMPO slider cap, metal",
    "fader_cap",
    dict(
        cap=dict(
            w=F(150).w, d=F(150).h, h=hz(84.6, "top"), color="#b9bbbe", finish="satin metal", line=True, line_color="#f2f2f2"
        )
    ),
    dims=dict(
        ridge_d=drw(7.0, "M9", "flat ridge F153", 0.15),
        corner_r=drw(0.4, "M9", "corner", 0.2),
        wing_h=photo(3.5, "UR", "height of the front and rear end", 1),
    ),
    look=dict(type="pitch_fader", style="concave", cap_color="#b9bbbe"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9+M8F+UR",
        tol=0.6,
        base="panel",
        solids=[
            dict(
                side=[
                    [-10.0, -1.2],
                    [10.0, -1.2],
                    [10.0, 1.6],
                    [9.6, 1.95],
                    [8.6, 1.9],
                    [6.6, 2.4],
                    [5.0, 3.8],
                    [4.0, 5.8],
                    [3.5, 8.0],
                    [3.1, 8.6],
                    [-3.1, 8.6],
                    [-3.5, 8.0],
                    [-4.0, 5.8],
                    [-5.0, 3.8],
                    [-6.6, 2.4],
                    [-8.6, 1.9],
                    [-9.6, 1.95],
                    [-10.0, 1.6],
                ],
                w=18.0,
            ),
            dict(box=[17.0, 1.0, 0.05], at=[0, 0, 8.58], colour="#f2f2f2"),
            dict(box=[8, 1.4, 5], at=[0, 0, -5.5], colour="#101011"),
        ],
    ),
    material="metal, cast",
    colour="#b9bbbe",
    finish="satin silver",
    maker_part="DNK5876",
    motion=dict(kind="slide", axis="y", travel_mm=drw(100.0, "M9", "between the outer lines of the scale", 0.2)),
    detail=["A saddle: flat ridge with a white line in the middle, hollow slopes before and behind it.", "Runs in a sunk field."],
    refs=[("M9", "plan"), ("M8F", "height and width"), ("UR", "real unit, side"), ("TOP", "from above"), ("S52", "number 17")],
    build=["Side outline with two hollows, pulled along the width.", "White line on the ridge."],
    unknown=["exact curve of the hollows"],
)
TD = 2.6
P.part(
    "tempo_field",
    "Sunk field of the TEMPO slider",
    "panel",
    dict(w=F(1).w, d=F(1).h, h=est(TD, "wall of the field on UR and UL", 0.8)),
    dims=dict(
        opening_w=F(1).w,
        opening_d=F(1).h,
        opening_corner_r=F(1).r,
        floor_w=F(97).w,
        floor_d=F(97).h,
        slot_w=drw(2.0, "M9", "F149", 0.15),
        slot_len=drw(106.4, "M9", "F149", 0.15),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9",
        tol=0.4,
        base="floor",
        solids=[
            dict(xy=rr(22.1, 126.1, 2.5), holes=[rr(2.0, 106.4, 0.3)], h=0.4),
            dict(xy=rr(22.1, 126.1, 2.5), holes=[rr(20.2, 124.2, 1.5)], h=TD - 0.05),
            dict(box=[3, 107, 0.2], at=[0, 0, -0.5], colour="#040404"),
        ],
    ),
    look=dict(type="plate"),
    material="part of the panel",
    colour="#27282b",
    finish="fine grain",
    refs=[("M9", "two outlines and slot"), ("TOP", "lines on its floor"), ("UR", "real unit")],
    build=["Flat box with a slot.", "Print the scale on its floor."],
    unknown=["depth"],
)


def sw(pid, name, o, win, knob, pos, axis="x", deep=1.4, kh=3.98, style="slide_horizontal", frame=None):
    solids = [dict(box=[win[0], win[1], 0.3], at=[0, 0, -deep - 0.8], colour="#060607")]
    if frame:
        solids = [
            dict(
                xy=rr(float(o.w) - 0.05, float(o.h) - 0.05, 2.0),
                holes=[rr(win[0], win[1], 1.5)],
                h=0.5,
                at=[0, 0, -0.9],
                colour="#1c1c1e",
            )
        ] + solids
    if kh:
        solids += [
            dict(
                pts=[[-4.33, -0.6], [-4.33, 0], [-2.6, 1.8], [-2.0, kh], [2.0, kh], [2.6, 1.8], [4.33, 0], [4.33, -0.6]],
                d=knob[1],
                at=[knob[2], 0, 0],
            ),
            dict(box=[1.0, 3.6, 0.15], at=[knob[2], 0, kh - 0.1], colour="#0a0a0b"),
        ]
    else:
        solids += [
            dict(box=[knob[0], knob[1], 1.6], at=[knob[2], 0, -deep - 0.5]),
            dict(box=[1.0, 5.0, 0.15], at=[knob[2], 0, 1.6 - deep - 0.58], colour="#0c0c0d"),
        ]
    P.part(
        pid,
        name,
        "switch",
        dict(w=o.w, d=o.h, h=hz(79.98, "knob in the front drawing") if kh else est(0.1, "about level with the panel", 0.5)),
        dims=dict(
            opening_w=o.w,
            opening_d=o.h,
            opening_corner_r=o.r,
            knob_w=drw(knob[0], "M9", "knob", 0.15),
            knob_d=drw(knob[1], "M9", "knob", 0.15),
            **(
                {}
                if not frame
                else dict(window_w=drw(win[0], "M9", "inner window", 0.15), window_d=drw(win[1], "M9", "inner window", 0.15))
            ),
        ),
        look=dict(type="switch", style=style, positions=len(pos)),
        profile=dict(kind="solids", c="drw", src="M9+M8F", tol=0.4, base="top face", solids=solids),
        material="plastic",
        colour="#1b1b1d",
        finish="satin",
        maker_part="DAC2753" if kh else None,
        motion=dict(kind="slide", axis=axis, positions=pos),
        refs=[("M9", "window and knob"), ("TOP", "from above"), ("UL" if kh else "UMIX", "real unit")]
        + ([("M8F", "knob from the side")] if kh else []),
        build=["Slider in a dark window."],
        **({} if kh else dict(unknown=["height of the knob"])),
    )


sw("switch_talk", "OFF / ON / TALK OVER switch", F(939), (17.9, 7.3), (9.6, 6.2, -3.0), ["OFF", "ON", "TALK OVER"])
sw("switch_input", "INPUT SELECT switch", F(1735), (14.9, 7.3), (9.6, 6.2, 1.5), ["MIC 2", "AUX"])
sw("switch_two", "Mixer switch, two places", F(2926), (9.7, 9.0), (6.0, 7.3, -1.0), ["OFF", "ON"], kh=None, frame=True)
sw(
    "switch_three",
    "Crossfader curve switch, three places",
    F(3359),
    (11.7, 9.0),
    (6.0, 7.3, -1.77),
    ["THRU", "slow curve", "fast curve"],
    kh=None,
    frame=True,
)

# ---- displays, pad, combo socket ------------------------------------------------------------------------------------------------
P.part(
    "address_display",
    "Address display window",
    "display",
    dict(w=F(222).w, d=F(222).h, h=est(0.3, "clear plate, level with the panel", 0.3)),
    dims=dict(
        opening_w=F(222).w,
        opening_d=F(222).h,
        opening_corner_r=F(222).r,
        lamp_field_w=photo(108.0, "TOP", "lamps from x 81 to 189", 0.5),
        lamp_field_d=photo(2.1, "TOP", "two rows", 0.2),
        lamp_pitch=photo(1.098, "TOP", "measured over 95 columns", 0.01),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9+TOP",
        tol=0.3,
        base="top face",
        solids=[
            dict(xy=rr(114.7, 8.7, 1.5), h=1.0, at=[0, 0, -1.0]),
            dict(box=[108.0, 0.92, 0.05], at=[0, -0.1 - 0.52, -0.02], colour="#8a4a4c"),
            dict(box=[108.0, 0.92, 0.05], at=[0, -0.1 + 0.52, -0.02], colour="#8a4a4c"),
        ],
    ),
    look=dict(type="display", style="bar"),
    light=dict(colour="#ff3a48", where="98 columns in two rows: place in the track", off="two rows of faint grey squares"),
    material="clear smoky plate over lamps",
    colour="#0c0c10",
    finish="gloss",
    maker_part="DAH2849",
    refs=[("M9", "outline"), ("TOP", "lit and dark lamps"), ("UL", "real unit"), ("S52", "number 14")],
    build=["Flat dark plate, lamps as a texture of 98 x 2 squares."],
)
ND = 1.8
P.part(
    "needle_pad",
    "NEEDLE SEARCH touch pad in its sloped rim",
    "pad",
    dict(w=F(7).w, d=F(7).h, h=est(ND, "slope 4 mm wide, shallow", 0.7)),
    dims=dict(
        opening_w=F(7).w,
        opening_d=F(7).h,
        opening_corner_r=F(7).r,
        floor_w=F(8).w,
        floor_d=F(8).h,
        slope_w=drw(4.1, "M9", "between the two outlines", 0.15),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9+UL",
        tol=0.5,
        base="top face; the pad lies below it",
        solids=[
            dict(xy=rr(134.0, 19.95, 9.95, k=8), h=0.5, at=[0, 0, -ND - 0.3], colour="#141415"),
            *[
                dict(
                    xy=rr(134.0, 19.95, 9.95, k=8),
                    holes=[rr(125.8 + 8.2 * t, 11.8 + 8.2 * t, 5.9 + 4.1 * t - 0.02, k=8)],
                    h=0.36,
                    at=[0, 0, round(-ND + ND * t - 0.0, 3)],
                    colour="#2d2e31",
                )
                for t in (0, 0.2, 0.4, 0.6, 0.8)
            ],
        ],
    ),
    look=dict(type="touch_strip"),
    light=None,
    material="plastic, printed",
    colour="#141415",
    finish="satin, fine grain; rim smooth",
    motion=dict(kind="touch", axis="x"),
    refs=[("M9", "two outlines"), ("TOP", "ticks"), ("UOWN", "rim, real unit")],
    build=["Oblong bowl with a sloped rim.", "White ticks on the floor."],
    unknown=["depth"],
)
P.part(
    "combo",
    "MIC 1 combo socket",
    "socket",
    dict(
        dia=photo(28.8, "TOP", "outer edge of the funnel", 0.4),
        h=est(0.4, "edge of the funnel, level with the panel", 0.4),
        recess=est(3.0, "funnel in the panel", 1.5),
    ),
    dims=dict(opening_dia=photo(28.8, "TOP", "funnel", 0.4), shell_dia=F(946).dia, disc_dia=drw(15.9, "M9", "F948", 0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9+TOP",
        tol=0.6,
        base="top face",
        solids=[
            dict(rz=[[12.5, -3.2], [14.35, -3.2], [14.35, -0.05], [14.0, 0], [12.9, -1.6], [12.5, -3.2]], colour="#1c1c1e"),
            dict(rz=[[10.4, -9], [12.5, -9], [12.5, -2.0], [11.8, -1.6], [10.8, -1.9], [10.4, -3], [10.4, -9]], colour="#232326"),
            dict(cyl=[21, 0.3], at=[0, 0, -9], colour="#050505"),
            dict(
                xy=circ(15.9),
                holes=[circ(6.5)]
                + [circ(2.8, 4.6 * math.cos(math.radians(a)), 4.6 * math.sin(math.radians(a)), 16) for a in (0, 90, 180)],
                h=6,
                at=[0, 0, -8.7],
                colour="#1a1a1c",
            ),
        ],
    ),
    look=dict(type="socket", style="combo"),
    standard="XLR 3 pole female with 6.3 mm TRS",
    material="black plastic",
    colour="#1a1a1c",
    finish="satin",
    refs=[("M9", "circles"), ("TOP", "straight on"), ("UL", "at an angle"), ("S54", "number 22 behind it")],
    build=["Funnel, ring, round insert with a middle hole and three small holes."],
    unknown=["depth"],
)
P.spare(
    "key_play",
    "DAC2682",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371429/113980/play-button-6__31649.1556868504.jpg",
    "https://instrumentalparts.com/",
    "the PLAY/PAUSE key beside a CUE key: turned metal faces, bevel, dark sign",
)
P.spare(
    "knob_auto",
    "DAA1273",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371134/113885/knob-s-1__66591.1556868470.jpg",
    "https://instrumentalparts.com/",
    "the knob whole, with the flared lower edge that the dish hides",
)
P.spare(
    "knob_l",
    "DAA1284",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371143/113888/rotary-knob-l-black-5__64765.1556868472.jpg",
    "https://instrumentalparts.com/",
    "the large knob: skirt, grooves with round lower ends, white pointer over top and side",
)
P.spare(
    "browse_knob",
    "DAA1259",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371128/116696/DAA1259__39721.1674059790.png",
    "https://instrumentalparts.com/",
    "the knob whole: rounded flutes with closed lower ends, hairlines on the flat top",
)
LVL = [
    ("#ff4058", 189.61),
    ("#ffd23c", 197.11),
    ("#ffd23c", 204.61),
    ("#8bea3a", 212.11),
    ("#8bea3a", 219.61),
    ("#8bea3a", 227.11),
    ("#8bea3a", 234.61),
]
P.part(
    "level_display",
    "Level display",
    "display",
    dict(w=F(3096).w, d=F(3096).h, h=est(0.4, "gloss plate, a little proud", 0.3)),
    dims=dict(
        opening_w=F(3096).w,
        opening_d=F(3096).h,
        opening_corner_r=F(3096).r,
        bar_w=drw(1.3, "M9", "middle bars", 0.15),
        bar_d=drw(5.0, "M9", "bars", 0.15),
        bar_pitch=drw(7.5, "M9", "bars", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9+TOP",
        tol=0.3,
        base="top face",
        solids=[dict(xy=rr(31.7, 70.2, 2.9), h=1.4, at=[0, 0, -1.0])]
        + [
            dict(box=[w, 5.0, 0.05], at=[round(x - 340, 2), round(y - 211.12, 2), 0.38], colour=c, glow=0.9)
            for c, y in LVL
            for x, w in ((332.0, 1.0), (348.0, 1.0), (339.1, 1.3), (340.9, 1.3))
        ]
        + [dict(box=[5.0, 1.5, 0.05], at=[0, 243.12 - 211.12, 0.38], colour="#4a3a3a")],
    ),
    look=dict(type="display", style="meter"),
    light=dict(
        colour="#8bea3a",
        where="seven steps: four green, two yellow, one red; four columns: A, master left and right, B",
        off="black",
    ),
    material="gloss black plate",
    colour="#070708",
    finish="gloss",
    maker_part="DAH2851",
    refs=[("M9", "outline and bars"), ("TOP", "lit"), ("UMIX", "real unit"), ("S52", "number 15")],
    build=["Flat gloss plate with lit bars.", "White words."],
)
P.part(
    "lamp_talk",
    "Lamp over the TALK OVER words",
    "lamp",
    dict(w=F(952).w, d=F(952).h, h=est(0.3, "level with the panel", 0.3)),
    dims=dict(opening_w=F(952).w, opening_d=F(952).h, opening_corner_r=0.4),
    look=dict(type="lamp", light="#ff4058"),
    light=dict(colour="#ff4058", where="whole lamp", off="dark red-grey"),
    material="clear plastic",
    colour="#ff4058",
    finish="satin",
    refs=[("M9", "outline"), ("TOP", "lit")],
    build=["Small flat lens."],
)
P.part(
    "lamp_tempo",
    "Lamp beside the TEMPO slider",
    "lamp",
    dict(w=F(419).w, d=F(419).h, h=est(0.3, "level with the panel", 0.3)),
    dims=dict(opening_w=F(419).w, opening_d=F(419).h, opening_corner_r=0.5),
    look=dict(type="lamp", light="#8bea3a"),
    light=dict(colour="#8bea3a", where="whole lamp", off="dark grey"),
    material="clear plastic",
    colour="#8bea3a",
    finish="satin",
    maker_part="DNK5862",
    refs=[("M9", "outline"), ("TOP", "lit")],
    build=["Small flat lens."],
)

# ---- jog wheel ---------------------------------------------------------------------------------------------------------------------
P.part(
    "jog_well",
    "Sunk ring round the jog wheel",
    "ring",
    dict(dia=F(43).dia, h=est(4.0, "slopes down to the wheel", 1.5), inner_dia=F(44).dia),
    dims=dict(opening_dia=F(43).dia, rim_h=hz(77.5, "rim of the well over the panel", 0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9+UL",
        tol=1.0,
        base="4 below the panel",
        solids=[dict(rz=[[60, 0], [74.0, 0], [74.0, 4.0], [72.7, 5.5], [72.2, 5.5], [69.0, 1.5], [67.1, 1.0], [60, 1.0]])],
    ),
    look=dict(type="ring"),
    material="part of the panel",
    colour="#0d0d0e",
    finish="matt",
    refs=[("M9", "two circles"), ("M8F", "rim in front of the wheel"), ("UL", "close"), ("UOWN", "close")],
    build=["Sloped ring with a rim 1.5 mm high."],
    unknown=["depth"],
)
JR = [
    [58.0, -0.5],
    [66.0, -2.5],
    [65.6, 0],
    [65.44, 1.5],
    [65.25, 5.57],
    [61.8, 10.1],
    [61.0, 10.5],
    [59.9, 10.6],
    [59.7, 11.0],
    [59.35, 11.2],
    [58.7, 11.2],
    [57.2, 11.1],
    [57.1, 10.6],
    [55.9, 10.6],
    [55.9, -0.5],
    [58.0, -0.5],
]
SPIN = [[0, 0], [8.8, 0], [10.15, 1.3], [11.0, 4.15], [10.15, 7.0], [8.8, 8.3], [0, 8.3]]
dents = [
    dict(
        cut=True,
        rz=SPIN,
        at=[round(75.1 * math.sin(math.radians(9 + 18 * i)), 2), round(-75.1 * math.cos(math.radians(9 + 18 * i)), 2), 1.35],
        axis=[round(-0.34 * math.sin(math.radians(9 + 18 * i)), 3), round(0.34 * math.cos(math.radians(9 + 18 * i)), 3), 0.94],
    )
    for i in range(20)
]
P.part(
    "jog_dial",
    "Jog wheel dial with 20 finger dents and light ring",
    "jog",
    dict(dia=drw(132.0, "M9", "F69 132.1; 130.9 at z 77.5 in the front drawing", 0.3), h=hz(87.2, "top of the ring lens")),
    dims=dict(
        dent_count=drw(20, "M9", "one every 18 degrees", 0),
        dent_w=drw(13.1, "M8F", "dent seen straight on", 0.15),
        dent_h=drw(8.3, "M8F", "dent seen straight on", 0.15),
        shoulder_dia=drw(130.5, "M8F", "at z 81.6, where the wall starts to lean in", 0.2),
        upper_dia=drw(123.6, "M9", "F68; at z 86.1", 0.2),
        ring_dia=F(67).dia,
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8F+M9",
        tol=0.4,
        base="top face",
        solids=[dict(rz=JR)]
        + dents
        + [
            dict(
                rz=[[57.3, 10.7], [59.4, 10.7], [59.3, 11.1], [58.7, 11.3], [57.3, 11.25], [57.3, 10.7]],
                colour="#ff4658",
                glow=1.0,
            )
        ],
    ),
    look=dict(type="jog_wheel", style="ring_light", light="#ff4658"),
    light=dict(colour="#ff4658", where="thin ring between dial and plate, red with a yellow middle", off="grey ring"),
    material="black plastic, clear ring lens",
    colour="#2b2b2d",
    finish="satin",
    maker_part="DNK5860, DNK5861 (dial A and B), DNK5945 (ring lens)",
    motion=dict(kind="rotate", axis="z", range_deg=None),
    detail=["20 dents shaped like a lens, 13.1 x 8.3 mm, joined by a fine edge."],
    refs=[
        ("M8F", "side"),
        ("M9", "plan"),
        ("TOP", "lit ring"),
        ("UL", "dents close"),
        ("UOWN", "without light"),
        ("S60", "numbers 18 to 20"),
    ],
    build=["Turn the outline.", "Cut 20 dents.", "Ring lens on top."],
)
P.part(
    "jog_plate",
    "Jog wheel plate",
    "jog",
    dict(dia=drw(112.9, "M9", "between F66 114.2 and F65 111.6", 0.6), h=est(1.0, "sheet", 0.5)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9",
        tol=0.4,
        base="underside",
        solids=[dict(rz=[[0, 0], [56.45, 0], [56.45, 0.8], [56.1, 1.0], [0, 1.0]])],
    ),
    look=dict(type="jog_plate"),
    material="metal sheet (est aluminium)",
    colour="#a9a9ab",
    finish="fine circular grooves over the whole face",
    maker_part="DAH2858",
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "pressing it works a lever and a light barrier", 0.3)),
    detail=[
        "Plain: no words, no mark.",
        "Under soft light it looks dark grey-brown (UL, UOWN), under studio light silver (TOP).",
    ],
    refs=[("TOP", "from above"), ("UOWN", "real unit"), ("S60", "number 3")],
    build=["Thin disc.", "Circular grooves as a texture."],
)

# ---- rear and front sockets ------------------------------------------------------------------------------------------------------------
pr = lambda v, how, tol=0.15: drw(v, "M8R", how, tol)
RR = [("M8R", "straight on"), ("REAR", "colour"), ("ROUT", "real unit")]
P.part(
    "xlr_out",
    "MASTER OUT 1 XLR socket, male",
    "socket",
    dict(
        dia=pr(20.86, "shell"),
        recess=est(12, "usual XLR depth", 3),
        protrude=drw(1.0, "M9", "edge over the wall in the plan", 0.3),
    ),
    dims=dict(
        inner_dia=photo(17.0, "REAR", "inside", 0.5),
        pin_dia=est(2.4, "standard pin", 0.1),
        pin_circle_r=est(4.0, "standard", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="M8R+REAR",
        tol=0.6,
        base="rear panel",
        solids=[
            dict(cyl=[25.0, 0.4], at=[0, 0, 0], colour="#8f9192"),
            dict(cyl=[9.5, 0.4], at=[-9.6, -9.6, 0], colour="#8f9192"),
            dict(cyl=[9.5, 0.4], at=[10.0, 9.8, 0], colour="#8f9192"),
            dict(rz=[[8.5, -8], [11.4, -8], [11.4, 1.0], [10.9, 1.3], [8.9, 1.3], [8.5, 0.8], [8.5, -8]], colour="#47484a"),
            dict(cyl=[17.2, 0.3], at=[0, 0, 0.45], colour="#060607"),
        ]
        + [
            dict(cyl=[2.4, 3], at=[x, y, 0.5], bevel=0.8, colour="#e0c98a", metal=True)
            for x, y in ((-4.0, -0.6), (4.0, -0.6), (0, 3.6))
        ],
    ),
    look=dict(type="socket", style="xlr_male"),
    standard="XLR 3 pole male",
    material="grey plastic shell, gilded pins",
    colour="#47484a",
    finish="satin",
    detail=["The wall lies open round the shell; its grey flange with two screws shows."],
    refs=RR,
    build=["Flange, tube, three pins."],
    unknown=["depth"],
)


def rca(pid, name, col):
    P.part(
        pid,
        name,
        "socket",
        dict(
            dia=pr(11.66, "well in the wall"),
            recess=est(6, "usual", 3),
            protrude=drw(1.1, "M9", "over the wall in the plan", 0.3),
        ),
        dims=dict(ring_dia=pr(9.3, "metal ring"), core_dia=photo(3.6, "REAR", "bore", 0.3)),
        profile=dict(
            kind="solids",
            c="drw",
            src="M8R+REAR",
            tol=0.3,
            base="rear panel",
            solids=[
                dict(rz=[[4.6, -1], [5.8, -1], [5.8, 0.3], [5.2, 0.6], [4.6, 0.4], [4.6, -1]], colour="#1c1d1f"),
                dict(rz=[[4.15, -6], [4.65, -6], [4.65, 2.6], [4.15, 2.6], [4.15, -6]], colour="#d9d9d6", metal=True),
                dict(rz=[[1.8, -6], [4.15, -6], [4.15, 2.0], [1.8, 2.0], [1.8, -6]], colour=col),
                dict(cyl=[4, 0.3], at=[0, 0, -6], colour="#050505"),
            ],
        ),
        look=dict(type="socket", style="rca"),
        standard="RCA",
        material="metal ring, coloured insert",
        colour=col,
        finish="satin",
        refs=RR,
        build=["Turned rings."],
    )


rca("rca", "RCA socket, white", "#e4e2d8")
rca("rca_red", "RCA socket, red", "#b8141e")
P.part(
    "rca_plate",
    "Flange behind a pair of RCA sockets",
    "other",
    dict(
        w=photo(27.0, "REAR", "grey field", 0.8),
        hgt=photo(15.5, "REAR", "grey field with its upper lobe", 0.8),
        protrude=est(0.3, "seen in the opening of the wall", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.8,
        base="rear panel",
        solids=[
            dict(cyl=[13.4, 0.3], at=[-7.0, 2.5, 0]),
            dict(cyl=[13.4, 0.3], at=[7.0, 2.5, 0]),
            dict(box=[13, 9.0, 0.3], at=[0, -0.8, 0]),
            dict(cyl=[8.0, 0.3], at=[0, -4.9, 0]),
        ],
    ),
    look=dict(type="plate"),
    material="plastic, light grey",
    colour="#9fa1a2",
    finish="satin",
    refs=[("REAR", "straight on"), ("ROUT", "real unit")],
    build=["Flat plate with three round lobes; one screw in the upper one."],
)
P.part(
    "usb_plate",
    "Steel plate round the USB socket",
    "other",
    dict(
        w=photo(14.2, "REAR", "white field", 0.4),
        hgt=photo(19.0, "REAR", "with the lobe", 0.6),
        protrude=est(0.3, "seen in the opening", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        base="rear panel",
        solids=[
            dict(xy=rr(14.2, 13.1, 0.3, 0, 2.95), holes=[rr(10.7, 10.3, 0.3, 0, 1.8)], h=0.3),
            dict(cyl=[7.6, 0.3], at=[0, -5.6, 0]),
        ],
    ),
    look=dict(type="plate"),
    material="steel",
    colour="#d3d5d6",
    finish="nickel",
    refs=[("REAR", "straight on"), ("M8R", "opening for the USB socket")],
    build=["Flat plate with a round lobe for its screw."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=pr(10.3, "opening"), hgt=pr(9.5, "opening"), recess=est(1.0, "level with the plate", 1)),
    dims=dict(tongue_w=est(5.6, "standard", 0.2), tongue_h=est(3.2, "standard", 0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8R+REAR",
        tol=0.2,
        base="rear panel",
        solids=[
            dict(
                xy=rr(10.8, 10.4, 0.4),
                holes=[[[-4.5, 4.1], [-4.5, -2.0], [-2.3, -4.1], [2.3, -4.1], [4.5, -2.0], [4.5, 4.1]]],
                h=8,
                at=[0, 0, -7.4],
                colour="#c4c6c8",
                metal=True,
            ),
            dict(box=[10.6, 10.2, 0.3], at=[0, 0, -7.4], colour="#0a0a0b"),
            dict(box=[5.6, 3.2, 6], at=[0, 0, -7.2], colour="#1c1c1e"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="steel shell, black insert",
    colour="#c4c6c8",
    finish="nickel",
    refs=RR,
    build=["Shell with cut upper corners, black tongue."],
)
P.part(
    "dc_jack",
    "DC IN socket",
    "socket",
    dict(w=pr(9.3, "opening"), hgt=pr(9.6, "opening"), recess=est(1.5, "body behind the opening", 1)),
    dims=dict(hole_dia=photo(5.0, "REAR", "hole", 0.4), pin_dia=est(1.6, "usual", 0.3)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8R+REAR",
        tol=0.4,
        base="rear panel",
        solids=[
            dict(xy=rr(9.2, 9.5, 0.4), h=6, holes=[circ(5.0, 0, -1.0)], at=[0, 0, -7.2], colour="#1f1f21"),
            dict(cyl=[5.4, 0.3], at=[0, -1.0, -7.2], colour="#040405"),
            dict(cyl=[1.6, 5], at=[0, -1.0, -7.0], bevel=0.5, colour="#c9cacc", metal=True),
        ],
    ),
    look=dict(type="socket", style="dc"),
    standard="DC jack, 5 V, plus in the middle",
    material="black plastic, nickel pin",
    colour="#1f1f21",
    finish="satin",
    refs=RR,
    build=["Body with a round hole and a pin."],
    unknown=["depth"],
)
P.part(
    "switch_power",
    "Power switch",
    "switch",
    dict(w=pr(14.74, "opening"), hgt=pr(10.55, "opening"), recess=est(1.5, "knob lies in the opening", 1)),
    dims=dict(
        frame_w=photo(9.2, "REAR", "bright frame", 0.4),
        frame_h=photo(5.4, "REAR", "bright frame", 0.4),
        knob_w=photo(4.4, "REAR", "bright knob", 0.5),
    ),
    look=dict(type="switch", style="slide_horizontal", positions=2),
    profile=dict(
        kind="solids",
        c="photo",
        src="M8R+REAR",
        tol=0.4,
        base="rear panel",
        solids=[
            dict(box=[14.6, 10.4, 0.4], at=[0, 0, -1.6], colour="#2a2a2c"),
            dict(xy=rr(9.2, 5.4, 0.4), holes=[rr(7.6, 3.8, 0.3)], h=0.8, at=[0, 0.5, -1.3], colour="#cfd1d2", metal=True),
            dict(box=[7.6, 3.8, 0.2], at=[0, 0.5, -1.3], colour="#050506"),
            dict(box=[4.0, 3.6, 1.6], at=[-1.0, 0.5, -1.2], colour="#77797b", metal=True),
        ],
    ),
    material="metal slider",
    colour="#77797b",
    finish="nickel",
    motion=dict(kind="slide", axis="x", positions=["ON", "OFF"]),
    refs=RR,
    build=["Bright slider in a sunk field."],
)
P.part(
    "switch_att",
    "MASTER ATT switch, three places",
    "switch",
    dict(w=pr(9.53, "opening"), hgt=pr(5.73, "opening"), recess=est(0.5, "knob near the wall", 1)),
    dims=dict(knob_w=photo(4.6, "REAR", "ribbed knob", 0.4)),
    look=dict(type="switch", style="slide_horizontal", positions=3),
    profile=dict(
        kind="solids",
        c="photo",
        src="M8R+REAR",
        tol=0.4,
        base="rear panel",
        solids=[dict(box=[9.4, 5.6, 0.3], at=[0, 0, -1.6], colour="#0a0a0b"), dict(box=[4.6, 5.0, 2.0], at=[2.2, 0, -1.4])]
        + [dict(box=[0.4, 4.4, 0.3], at=[2.2 + i * 0.9, 0, 0.5], colour="#0a0a0b") for i in (-1, 0, 1)],
    ),
    material="plastic",
    colour="#2b2c2e",
    finish="satin",
    motion=dict(kind="slide", axis="x", positions=["-12 dB", "-6 dB", "0 dB"]),
    refs=RR,
    build=["Ribbed knob in a slot."],
)
P.part(
    "knob_vol",
    "Small AUX volume knob on the rear",
    "knob",
    dict(dia=drw(8.0, "M8R", "F132", 0.15), h=est(4.0, "stub, seen from the side of REAR", 2)),
    profile=dict(
        kind="solids",
        c="photo",
        src="M8R+REAR",
        tol=0.8,
        base="rear panel",
        solids=[
            dict(cyl=[8.1, 0.3], at=[0, 0, -0.6], colour="#0a0a0b"),
            dict(rz=[[0, -0.5], [3.7, -0.5], [3.6, 3.6], [3.2, 4.0], [0, 4.0]]),
            dict(box=[0.6, 1.8, 0.1], at=[0, -2.2, 3.95], colour="#77797b"),
        ],
    ),
    look=dict(type="knob", style="knob_plain", cap_color="#1c1d1f"),
    material="plastic",
    colour="#1c1d1f",
    finish="satin",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual", 20)),
    refs=RR,
    build=["Small round stub with a line."],
    unknown=["length"],
)
P.part(
    "kensington_slot",
    "Security slot",
    "socket",
    dict(w=pr(3.31, "slot"), hgt=pr(7.31, "slot"), recess=est(3, "usual depth", 1)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8R",
        tol=0.15,
        base="rear panel",
        solids=[
            dict(box=[3.3, 7.3, 0.2], at=[0, 0, -2.6], colour="#050505"),
            dict(xy=rr(3.6, 7.6, 0.3), holes=[rr(3.31, 7.31, 0.2)], h=0.5, at=[0, 0, -1.0], colour="#111112"),
        ],
    ),
    look=dict(type="socket", style="kensington"),
    standard="std: security slot 3 x 7 mm",
    material="opening in the wall",
    colour="#111112",
    finish="matt",
    refs=RR[:2],
    build=["Upright slot."],
)
P.part(
    "cord_hook",
    "Cord hook",
    "other",
    dict(
        w=drw(10.6, "M8R", "F212", 0.15),
        hgt=drw(23.0, "M8R", "F212", 0.15),
        protrude=drw(10.39, "M9", "tip before the rear wall", 0.15),
    ),
    dims=dict(arm=est(2.5, "thickness of the outer arm", 0.7), window=drw(7.6, "M8R", "opening in the arm", 0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8R+M9+REAR",
        tol=0.8,
        base="rear line of the case",
        solids=[
            dict(
                xy=[[-5.3, 11.5], [5.3, 11.5]]
                + [
                    [round(5.3 * math.cos(math.radians(a)), 2), round(-6.2 - 5.3 * math.sin(math.radians(a)), 2)]
                    for a in range(0, 181, 15)
                ],
                holes=[rr(7.6, 7.6, 1.5, 0, -0.5)],
                h=2.5,
                at=[0, 0, 7.18],
            ),
            dict(box=[10.6, 6.6, 9.4], at=[0, 8.2, -2.2]),
            dict(cyl=[5.5, 0.8], at=[0, -0.5, -1.8], colour="#8d8f91", metal=True),
        ],
    ),
    look=dict(type="other"),
    material="plastic, black",
    colour="#2f2f31",
    finish="satin",
    maker_part="DNK5928",
    detail=[
        "An upright arm with a round top stands off the wall; the cord of the adapter goes behind it. The screw shows through a window."
    ],
    refs=[("M8R", "straight on"), ("M9", "how far it stands out"), ("REAR", "close"), ("S54", "number 28")],
    build=["Foot at the lower end, arm with a round top, window."],
    unknown=["exact shape behind the arm"],
)


def jack(pid, name, bore, outer, col):
    P.part(
        pid,
        name,
        "socket",
        dict(dia=drw(outer, "M8F", "outer ring", 0.15), recess=est(12, "not seen", 5)),
        dims=dict(bore_dia=photo(bore, "FRONT", "bore", 0.3)),
        profile=dict(
            kind="solids",
            c="drw",
            src="M8F+FRONT",
            tol=0.3,
            base="front panel",
            solids=[
                dict(
                    rz=[[outer / 2 - 0.9, -4], [outer / 2, -4], [outer / 2, 0.3], [outer / 2 - 0.9, 0.3], [outer / 2 - 0.9, -4]],
                    colour="#0f0f10",
                ),
                dict(
                    rz=[
                        [bore / 2, -8],
                        [outer / 2 - 0.9, -8],
                        [outer / 2 - 0.9, 0.6],
                        [bore / 2 + 0.4, 0.8],
                        [bore / 2, 0.3],
                        [bore / 2, -8],
                    ],
                    colour=col,
                    **(dict(metal=True) if bore > 5 else {}),
                ),
                dict(cyl=[bore + 0.4, 0.3], at=[0, 0, -8], colour="#050505"),
            ],
        ),
        look=dict(type="socket", style="jack_635" if bore > 5 else "jack_35"),
        standard="6.3 mm TRS" if bore > 5 else "3.5 mm TRS",
        material="metal ring" if bore > 5 else "black plastic",
        colour=col,
        finish="satin",
        refs=[("M8F", "circles"), ("FRONT", "close"), ("FR2", "at an angle")],
        build=["Turned rings."],
    )


jack("jack_635", "6.3 mm socket with a bright ring", 6.4, 11.66, "#cfc9b8")
jack("jack_35", "3.5 mm socket", 3.6, 8.1, "#1a1b1c")
P.part(
    "switch_thru",
    "MIC/AUX THRU switch",
    "switch",
    dict(
        w=drw(14.75, "M8F", "window", 0.15),
        hgt=drw(8.55, "M8F", "window", 0.15),
        protrude=photo(1.0, "FRONT", "knob in front of the wall", 0.8),
    ),
    dims=dict(knob_w=photo(6.8, "FRONT", "knob", 0.5)),
    look=dict(type="switch", style="slide_horizontal", positions=2),
    profile=dict(
        kind="solids",
        c="photo",
        src="M8F+FRONT",
        tol=0.5,
        base="front panel",
        solids=[
            dict(box=[14.6, 8.4, 0.3], at=[0, 0, -1.8], colour="#0c0c0d"),
            dict(box=[6.8, 5.4, 2.8], at=[-1.0, 0, -1.6]),
            dict(box=[2.4, 5.4, 0.6], at=[-1.0, 0, 1.2]),
        ],
    ),
    material="plastic",
    colour="#1b1b1d",
    finish="satin",
    motion=dict(kind="slide", axis="x", positions=["OFF", "ON"]),
    refs=[("M8F", "window"), ("FRONT", "knob")],
    build=["Knob in a dark window."],
)
P.part(
    "screw_socket",
    "Screw at the sockets, M3",
    "screw",
    dict(dia=photo(5.6, "REAR", "head", 0.4), h=est(1.8, "pan head", 0.4)),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [2.8, 0], [2.6, 0.9], [1.8, 1.6], [0, 1.8]]),
            dict(cut=True, box=[3.0, 0.7, 2], at=[0, 0, 0.8]),
            dict(cut=True, box=[0.7, 3.0, 2], at=[0, 0, 0.8]),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#808285",
    finish="zinc",
    maker_part="BPZ30P080FNI or ABZ30P060FTC",
    refs=[("REAR", "heads"), ("S52", "number 23"), ("S54", "numbers 33 and 36")],
    build=["Pan head with a cross."],
)
DEEP = FL + STEP


def sink(deep, *ids):  # the kit seats controls of a wall on its outermost line: these pieces lie deeper by this much
    for i in ids:
        q = P.parts[i]
        q["profile"]["solids"] = [
            dict(v, at=[*(v.get("at") or [0, 0, 0])[:2], round((v.get("at") or [0, 0, 0])[2] - deep, 2)])
            for v in q["profile"]["solids"]
        ]
        q["profile"]["base"] = f"rear or front line of the ends; the panel itself lies {deep:.2f} mm behind it"


sink(
    DEEP,
    "xlr_out",
    "rca",
    "rca_red",
    "usb_b",
    "dc_jack",
    "switch_power",
    "switch_att",
    "knob_vol",
    "kensington_slot",
    "jack_635",
    "jack_35",
    "switch_thru",
)

# ---- places ------------------------------------------------------------------------------------------------------------------------------
P.place("upper_shell", "upper_shell", HW, HD, FOOT)
P.place("top_cover", "top_cover", HW, HD, H - PT, parent="upper_shell")
P.place("chassis", "chassis", HW, HD, FOOT, parent="upper_shell")
for i, x in enumerate((246.5, 433.5)):
    P.place("joint", f"joint_{i + 1}", drw(x, "M9"), 154.0, H - 1.0, parent="top_cover")
P.place("insert_left", "insert_left", 95.0, D - DEEP - 1.0 + 0.05, drw(38.5, "M8F", "lower edge", 0.15), parent="chassis")
P.place("insert_right", "insert_right", 585.0, D - DEEP - 1.0 + 0.05, drw(38.5, "M8F", "lower edge", 0.15), parent="chassis")
P.place("bottom_plate", "bottom_plate", HW, HD, FOOT, parent="chassis")
for i, (x, y) in enumerate(SCR):
    P.place(
        "screw_bottom",
        f"screw_bottom_{i + 1}",
        drw(x, "M13"),
        drw(round(y + 8.16, 2), "M13"),
        FOOT + 2.5,
        rot=(25 * i) % 90,
        parent="bottom_plate",
        face="bottom",
    )
for m, (pid, x) in enumerate((("foot_left", 57.69), ("foot_right", 622.31))):
    P.place(pid, pid, drw(x, "M8F"), drw(153.52, "M13"), 1.5, parent="bottom_plate")
    for i, (yp, yw) in enumerate(((33.86, 47.86), (256.86, 242.86))):
        P.place("foot_rubber", f"foot_rubber_{2 * m + i + 1}", drw(x, "M13"), drw(round(yp + 8.16, 2), "M13"), 0, parent=pid)
        P.place(
            "foot_screw",
            f"foot_screw_{2 * m + i + 1}",
            drw(x, "M13"),
            drw(round(yw + 8.16, 2), "M13"),
            est(11.3, "bottom of the well, not seen", 5),
            parent=pid,
            face="bottom",
        )
HP = "headphones"
for s in ("left", "right"):
    n = 0 if s == "left" else 1
    S, m, dx = f"deck_{s}", ("mic1", "mic2")[n], 410.0 * n
    d = lambda a, b: F((a, b)[n])

    def at(a, tol=0.2):
        f = F(a)
        return (
            (f.x, f.y)
            if not n
            else (drw(round(float(f.x) + 410.0, 2), "M9", "right deck is the left deck moved by 410.0 in the drawing", 0.15), f.y)
        )

    # microphone field
    P.put(
        "switch_talk",
        f"{m}.talk_over",
        d(939, 1728),
        m,
        ("Mic 1", "Mic 2 / aux")[n] + " off, on, talk over",
        label="OFF ON TALK OVER",
        manual_ref="deck",
    )
    f = d(952, 1743)
    P.place("lamp_talk", f"{m}.lamp", f.x, f.y, H - 0.02, parent="top_cover")
    for a, b, i in ((663, 1454, "level"), (734, 1523, "low"), (801, 1590, "mid"), (868, 1657, "hi")):
        P.put(
            "knob_l",
            f"{m}.{i}",
            d(a, b),
            m,
            ("Mic 1 ", "Mic 2 / aux ")[n] + i,
            label=i.upper(),
            group_label=None if i == "level" else "EQ",
            scale=dict(dots=9 if i == "level" else 8, r_mm=9.0),
            manual_ref="deck",
        )
    # keys
    for i, (a, b) in enumerate(((193, 1100), (191, 1098), (189, 1096), (183, 1090), (165, 1080))):
        P.put(
            "key_wide_amber",
            f"{S}.hot_cue{i + 1}",
            at(a),
            S,
            f"Hot cue {i + 1}",
            cap_text=str(i + 1),
            group_label="HOT CUE / DELETE",
            manual_ref="deck",
        )
    P.put("key_rec", f"{S}.rec_mode", at(161), S, "Rec mode", label="REC MODE", manual_ref="deck")
    x, y = at(212)
    P.place("shift_frame", f"{S}.shift_frame", x, y, H - 0.8, parent="top_cover")
    P.put("key_shift", f"{S}.shift", at(213), S, "Shift", cap_text="SHIFT", z_base=H - 0.8, manual_ref="deck")
    for part, i, nm, a, fr, t in (
        ("key_rev", "rev", "Reverse", 202, 200, "REV"),
        ("key_slip", "slip", "Slip", 211, 6, "SLIP"),
        ("key_load", "load", "Load", 205, 203, "AB"[n]),
    ):
        x, y = at(fr)
        P.place("key_frame", f"{S}.{i}_frame", x, y, H - 0.8, parent="top_cover")
        P.put(
            part,
            f"{S}.{i}",
            at(a),
            S,
            nm + (f' deck {"AB"[n]}' if i == "load" else ""),
            cap_text=t,
            manual_ref="deck",
            **(dict(label="LOAD", sublabel="INST. DOUBLES") if i == "load" else {}),
        )
    P.put("key_cue", f"{S}.cue", at(156), S, "Cue", cap_text="CUE", manual_ref="deck")
    P.put("key_play", f"{S}.play", at(159), S, "Play / pause", label="PLAY/PAUSE", manual_ref="deck")
    P.put(
        "key_loop",
        f"{S}.loop_in",
        at(217),
        S,
        "Loop in",
        label="IN",
        sublabel="SET",
        group_label="LOOP / GRID",
        manual_ref="deck",
    )
    P.put(
        "key_loop",
        f"{S}.loop_out",
        at(220),
        S,
        "Loop out",
        label="OUT",
        sublabel="TAP",
        group_label="LOOP / GRID",
        manual_ref="deck",
    )
    P.put(
        "key_wide_amber",
        f"{S}.reloop",
        at(185),
        S,
        "Reloop / exit",
        label="RELOOP/EXIT",
        sublabel="CLEAR",
        group_label="LOOP / GRID",
        manual_ref="deck",
    )
    P.put(
        "key_small_black",
        f"{S}.loop_select",
        at(187),
        S,
        "Loop select",
        label="SELECT",
        sublabel="LOCK",
        group_label="LOOP / GRID",
        manual_ref="deck",
    )
    x, y = at(490)
    P.place("auto_dish", f"{S}.auto_dish", x, y, H - 2.2, parent="top_cover")
    P.put(
        "knob_auto",
        f"{S}.auto_loop",
        at(493),
        S,
        "Auto loop, turn and push",
        label="AUTO",
        sublabel="SLIDE",
        group_label="LOOP / GRID",
        manual_ref="deck",
    )
    x, y = at(222)
    P.place("address_display", f"{S}.address_display", x, y, H - 0.3, parent="top_cover")
    P.put(
        "needle_pad",
        f"{S}.needle_search",
        at(7),
        S,
        "Needle search",
        label="NEEDLE SEARCH",
        sublabel="ALPHABET SEARCH",
        manual_ref="deck",
    )
    P.put(
        "knob_l",
        f"{S}.vinyl_speed",
        d(596, 3196),
        S,
        "Vinyl speed adjust",
        label="VINYL SPEED ADJUST",
        scale=dict(dots=9, r_mm=9.0),
        manual_ref="deck",
    )
    P.put(
        "key_vinyl",
        f"{S}.jog_mode",
        at(206),
        S,
        "Jog mode vinyl",
        label="JOG MODE",
        cap_text="VINYL",
        sublabel="ILLUMINATION",
        manual_ref="deck",
    )
    P.put("key_small_black", f"{S}.tempo_range", at(208), S, "Tempo range", label="TEMPO RANGE", manual_ref="deck")
    P.put("key_small_red", f"{S}.master_tempo", at(163), S, "Master tempo", label="MASTER TEMPO", manual_ref="deck")
    P.put("key_wide_amber", f"{S}.sync", at(167), S, "Sync", cap_text="SYNC", sublabel="SYNC OFF", manual_ref="deck")
    x, y = at(1)
    P.place("tempo_field", f"{S}.tempo_field", x, y, H - TD, parent="top_cover")
    x, y = at(150)
    P.put(
        "tempo_cap",
        f"{S}.tempo",
        (x, y),
        S,
        "Tempo slider",
        type="pitch_fader",
        orientation="vertical",
        label="TEMPO",
        slot=dict(x=x, y0=drw(Y(186.5), "M9", "slot", 0.15), y1=drw(Y(292.9), "M9", "slot", 0.15), w=2.0),
        manual_ref="deck",
    )
    for i, a in enumerate((419, 420)):
        x, y = at(a)
        P.place("lamp_tempo", f"{S}.tempo_lamp{i + 1}", x, y, H - 0.02, parent="top_cover")
    x, y = at(43)
    P.place("jog_well", f"{S}.jog_well", x, y, H - 4.0, parent="top_cover")
    P.put("jog_dial", f"{S}.jog", at(69), S, "Jog wheel", manual_ref="deck")
    P.place(
        "jog_plate",
        f"{S}.jog_plate",
        x,
        y,
        est(86.6, "face .4 over the ring lens: M8F shows the plate edge up to z 88 at half 58.5", 0.5),
        parent=f"{S}.jog",
    )
P.put("combo", "mic1.input", F(946), "mic1", "Mic 1 input", label="MIC 1", manual_ref="deck")
P.put(
    "switch_input",
    "mic2.input_select",
    F(1735),
    "mic2",
    "Input select mic 2 / aux",
    label="INPUT SELECT",
    sublabel="MIC 2  AUX",
    manual_ref="deck",
)
B = "browser"
P.put("key_small_amber", "browser.crates", F(1748), B, "Crates", label="CRATES", manual_ref="browser")
P.put("key_small_amber", "browser.files", F(1750), B, "Files", label="FILES", manual_ref="browser")
P.put("key_wide_black", "browser.back", F(1756), B, "Back", label="BACK", manual_ref="browser")
P.place("browse_dish", "browser.dish", F(1814).x, F(1814).y, H - 2.6, parent="top_cover")
P.put(
    "browse_knob",
    "browser.browse_knob",
    F(1814),
    B,
    "Browse, turn and push",
    label="BROWSE",
    sublabel="JUMP",
    manual_ref="browser",
)
P.put(
    "key_wide_black",
    "browser.load_prepare",
    F(1811),
    B,
    "Load prepare",
    label="LOAD PREPARE",
    sublabel="SAVE",
    manual_ref="browser",
)
P.put("key_small_amber", "browser.browse", F(1752), B, "Browse", label="BROWSE", manual_ref="browser")
P.put("key_small_amber", "browser.prepare", F(1754), B, "Prepare", label="PREPARE", manual_ref="browser")
P.put("key_area", "browser.area_move", F(1758), B, "Area move", label="AREA MOVE", sublabel="REC", manual_ref="browser")
for n, fs in ((1, (2045, 543, 1760, 2050, 2318, 2322)), (2, (2491, 2325, 2376, 2496, 2563, 2567))):
    X = f"fx{n}"
    P.put(
        "knob_sel",
        f"{X}.ch_select",
        F(fs[0]),
        X,
        f"FX{n} channel select",
        label="FX CH SELECT",
        scale=dict(dots=4, r_mm=8.0),
        manual_ref="effect",
    )
    P.put("knob_fx", f"{X}.effect_select", F(fs[1]), X, f"FX{n} effect select", label="EFFECT SELECT", manual_ref="effect")
    P.put("knob_fx", f"{X}.parameter", F(fs[2]), X, f"FX{n} parameter", label="PARAMETER", sublabel="− +", manual_ref="effect")
    P.put(
        "knob_l",
        f"{X}.level_depth",
        F(fs[3]),
        X,
        f"FX{n} level / depth",
        label="LEVEL/DEPTH",
        scale=dict(dots=8, r_mm=9.0),
        manual_ref="effect",
    )
    P.put("key_loop", f"{X}.on_off", F(fs[4]), X, f"FX{n} on / off", label="ON/OFF", manual_ref="effect")
    P.put("key_tap", f"{X}.tap", F(fs[5]), X, f"FX{n} tap", cap_text="TAP", sublabel="AUTO", manual_ref="effect")
for c, fs in (("a", (1908, 2117, 2184, 2251, 169, 2590)), ("b", (2697, 2698, 2765, 2832, 2624, 2913))):
    C = f"mixer.ch_{c}"
    U = c.upper()
    P.put(
        "knob_s",
        f"{C}.trim",
        F(fs[0]),
        "mixer",
        f"Channel {U} trim",
        label="TRIM",
        scale=dict(dots=9, r_mm=8.0),
        manual_ref="mixer",
    )
    for i, t in enumerate(("hi", "mid", "low")):
        P.put(
            "knob_l",
            f"{C}.{t}",
            F(fs[1 + i]),
            "mixer",
            f"Channel {U} {t}",
            label=t.upper(),
            group_label="EQ",
            scale=dict(dots=8, r_mm=9.0),
            manual_ref="mixer",
        )
    P.put("key_wide_amber", f"{C}.cue", F(fs[4]), "mixer", f"Channel {U} headphones cue", cap_text="CUE", manual_ref="mixer")
    q = F(2589 if c == "a" else 2912)
    P.put(
        "fader_cap",
        f"{C}.fader",
        (F(fs[5]).x, photo(Y(212.6), "TOP", "at 5 as in the maker picture", 0.4)),
        "mixer",
        f"Channel {U} fader",
        type="channel_fader",
        orientation="vertical",
        label=U,
        slot=dict(
            x=q.x,
            y0=drw(Y(186.6), "M9", "slot", 0.15),
            y1=drw(Y(238.4), "M9", "slot; its lower end hides behind the cap in the drawing, taken from the TOP picture", 0.4),
            w=q.w,
        ),
        manual_ref="mixer",
    )
P.put(
    "knob_s",
    "mixer.master_level",
    F(3356),
    "mixer",
    "Master level",
    label="LEVEL",
    group_label="MASTER",
    scale=dict(dots=6, r_mm=8.0, arc=True),
    manual_ref="mixer",
)
P.put(
    "knob_s",
    "mixer.phones_mixing",
    F(1980),
    "mixer",
    "Headphones mixing",
    label="MIXING",
    group_label="HEADPHONES",
    sublabel="CUE - MASTER",
    scale=dict(dots=8, r_mm=8.0),
    manual_ref="mixer",
)
P.put(
    "knob_s",
    "mixer.phones_level",
    F(3023),
    "mixer",
    "Headphones level",
    label="LEVEL",
    group_label="HEADPHONES",
    scale=dict(dots=9, r_mm=8.0),
    manual_ref="mixer",
)
f = F(3096)
P.place("level_display", "mixer.level_display", f.x, f.y, H, parent="top_cover")
P.plane("level_plate", (f.x, f.y, H + 0.42), 0.0, (31.7, 70.2), "M9", "gloss plate of the level display", 0.3)
P.put(
    "switch_two",
    "mixer.fader_start_a",
    F(2926),
    "mixer",
    "Fader start A",
    label="FADER START",
    sublabel="OFF ON",
    manual_ref="mixer",
)
P.put(
    "switch_two",
    "mixer.crossfader_reverse",
    F(2938),
    "mixer",
    "Crossfader reverse",
    label="C.F.REV",
    sublabel="OFF ON",
    manual_ref="mixer",
)
P.put("switch_three", "mixer.crossfader_curve", F(3359), "mixer", "Crossfader curve", label="THRU", manual_ref="mixer")
P.put(
    "switch_two",
    "mixer.fader_start_b",
    F(2932),
    "mixer",
    "Fader start B",
    label="FADER START",
    sublabel="OFF ON",
    manual_ref="mixer",
)
q = F(2612)
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    F(2613),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=q.y, x0=q.x0, x1=q.x1, w=q.h),
    manual_ref="mixer",
)
zz = lambda z: drw(z, "M8R", "middle over the desk", 0.15)
xx = lambda x: drw(x, "M8R", "middle, seen from above", 0.15)
for part, i, nm, x, z, lb in (
    ("xlr_out", "master1_l", "Master out 1 left", 602.5, 56.6, "L"),
    ("xlr_out", "master1_r", "Master out 1 right", 628.5, 56.6, "R"),
    ("rca", "master2_l", "Master out 2 left", 567.0, 50.63, "L"),
    ("rca_red", "master2_r", "Master out 2 right", 581.1, 50.63, "R"),
    ("rca", "aux_l", "Aux in left", 538.0, 50.63, "L"),
    ("rca_red", "aux_r", "Aux in right", 552.0, 50.63, "R"),
    ("knob_vol", "aux_vol", "Aux volume", 520.0, 50.55, "VOL"),
    ("switch_att", "master_att", "Master attenuator", 648.0, 49.1, "MASTER ATT"),
    ("usb_b", "usb", "USB", 110.49, 49.7, "USB"),
    ("switch_power", "power", "Power", 89.49, 49.1, "ON OFF"),
    ("dc_jack", "dc_in", "DC in", 69.49, 49.45, "DC IN"),
    ("kensington_slot", "lock", "Security slot", 140.49, 50.1, None),
):
    P.put(part, f"rear.{i}", (xx(x), zz(z)), "rear", nm, face="rear", manual_ref="rear", **(dict(label=lb) if lb else {}))
for i, x in enumerate((574.05, 545.0)):
    P.place("rca_plate", f"rca_plate_{i + 1}", x, DEEP, zz(52.0), face="rear", parent="chassis")
    P.place(
        "screw_socket",
        f"screw_rca_{i + 1}",
        photo(x, "REAR"),
        DEEP - 0.3,
        photo(57.6, "REAR", "middle of the head", 0.7),
        face="rear",
        rot=20 * i,
        parent="chassis",
    )
P.place("usb_plate", "usb_plate", xx(110.49), DEEP, zz(51.5), face="rear", parent="chassis")
for i, (x, z, y) in enumerate(
    ((612.1, 66.2, 0.4), (592.5, 46.8, 0.4), (638.1, 66.2, 0.4), (618.5, 46.8, 0.4), (110.6, 57.3, 0.3), (54.0, 48.4, -0.4))
):
    P.place(
        "screw_socket",
        f"screw_rear_{i + 1}",
        photo(x, "REAR", "middle of the head", 0.7),
        DEEP - y,
        photo(z, "REAR", "middle of the head", 0.7),
        face="rear",
        rot=(31 * i) % 90,
        parent="chassis",
    )
P.place("cord_hook", "cord_hook", xx(33.48), 0, zz(48.5), face="rear", parent="chassis")
zf = lambda z: drw(z, "M8F", "middle over the desk", 0.15)
xf = lambda x: drw(x, "M8F", "middle", 0.15)
P.put(
    "jack_635",
    "front.phones_635",
    (xf(83.0), zf(51.09)),
    "front",
    "Phones 6.3 mm",
    face="front",
    label="PHONES",
    manual_ref="front",
)
P.put(
    "jack_35",
    "front.phones_35",
    (xf(107.97), zf(51.09)),
    "front",
    "Phones 3.5 mm",
    face="front",
    label="PHONES",
    manual_ref="front",
)
P.put("jack_635", "front.mic2", (xf(608.0), zf(50.08)), "front", "Mic 2", face="front", label="MIC 2", manual_ref="front")
P.put(
    "switch_thru",
    "front.mic_aux_thru",
    (xf(563.5), zf(49.6)),
    "front",
    "Mic / aux thru",
    face="front",
    label="MIC/AUX THRU",
    sublabel="OFF ON",
    manual_ref="front",
)

# ---- printing: numbers here as read (y from the tip of the cord hook as in the drawing), R2 moves them to the rear line of the case ------------
R1 = lambda *v: [round(float(a), 2) for a in v]
R2 = lambda x0, y0, x1, y1: R1(x0, y0 - REARY, x1, y1 - REARY)
pt = lambda x, y: R1(x, y - REARY)


def say(t, x0, y0, x1, y1, src="TOP", **k):
    P.text(t, R2(x0, y0, x1, y1), src, color=k.pop("color", WHITE), **k)


def tag(x0, y0, x1, y1, **k):
    P.print("printed_box", R2(x0, y0, x1, y1), "TOP", color=TAG, corner_r=0.3, note="light field", **k)


def line(q, mm, color=WHITE, src="TOP", **k):
    P.print(
        "printed_line",
        R2(
            min(a for a, b in q) - mm / 2,
            min(b for a, b in q) - mm / 2,
            max(a for a, b in q) + mm / 2,
            max(b for a, b in q) + mm / 2,
        ),
        src,
        points=[pt(*a) for a in q],
        line_mm=mm,
        color=color,
        **k,
    )


def dots(q, mm, src="TOP", color=WHITE, **k):
    P.print(
        "printed_dots",
        R2(
            min(a for a, b in q) - mm / 2,
            min(b for a, b in q) - mm / 2,
            max(a for a, b in q) + mm / 2,
            max(b for a, b in q) + mm / 2,
        ),
        src,
        points=[pt(*a) for a in q],
        dot_mm=mm,
        color=color,
        **k,
    )


def icon(what, q, color=WHITE, src="TOP", **k):
    P.print(
        "printed_icon",
        R2(min(a for a, b in q), min(b for a, b in q), max(a for a, b in q), max(b for a, b in q)),
        src,
        icon=what,
        outline=[pt(*a) for a in q],
        color=color,
        **k,
    )


def box(x0, y0, x1, y1, mm=0.5, r=0.2, **k):
    P.print("printed_frame", R2(x0, y0, x1, y1), "M9", color=WHITE, corner_r=r, line_mm=mm, **k)


def fill(x0, y0, x1, y1, color=WHITE, **k):
    P.print("printed_fill", R2(x0, y0, x1, y1), "TOP", color=color, **k)


def polar(x, y, r, a):
    return (x + r * math.sin(math.radians(a)), y - r * math.cos(math.radians(a)))


def scale(sh, kind, lo="MIN", hi="MAX", gap=None):
    """dots every 30 degrees and the two end lines; kind l or s: size of the knob; gap: angles left out"""
    x, y = float(sh.x), float(sh.y) + REARY
    r, a, b = (9.0, 7.6, 10.0) if kind == "l" else (8.0, 6.4, 8.4)
    gap = gap or []
    dots([polar(x, y, r, t) for t in range(-120, 121, 30) if t not in gap], 0.85, note="scale round the knob")
    for t in (-150, 150):
        line([polar(x, y, a, t), polar(x, y, b, t)], 0.5, note="end of the scale")
    if 0 in gap and kind == "l":
        line([(x, y - 10.1), (x, y - 7.6)], 0.6, note="middle of the scale")
    if 0 in gap and kind == "s":
        line([(x, y - 9.0), (x, y - 7.0)], 0.5, note="middle of the scale")
    dy, w0, w1, g = (10.15, 4.9, 6.2, 5.45) if kind == "l" else (8.75, 4.9, 6.2, 4.4)
    if lo:
        say(lo, x - g - w0 + (0 if lo == "MIN" else -0.6), y + dy - 1.05, x - g, y + dy + 1.05)
    if hi:
        say(hi, x + g - (0 if hi == "MAX" else 3.0), y + dy - 1.05, x + g + (w1 if hi == "MAX" else 8.5), y + dy + 1.05)


for x0 in (26.48, 471.51):
    P.print(
        "printed_box",
        R2(x0, 24.7, x0 + 182.0, 64.7),
        "M9",
        color=MICG,
        corner_r=0,
        note="lighter grey field of the microphone section",
    )
P.print(
    "printed_line",
    R2(246.8, 42.0, 433.5, 69.8),
    "M9",
    points=[pt(*a) for a in ((247.2, 42.3), (323.6, 42.3), (324.0, 69.4), (356.0, 69.4), (356.4, 42.3), (433.2, 42.3))],
    line_mm=0.12,
    color="#3a3b3e",
    note="edge between the smooth browser field and the grainy mixer field",
)
for n in (0, 1):
    s = ("left", "right")[n]
    S = f"deck_{s}"
    m = ("mic1", "mic2")[n]
    o = 410.0 * n
    g = lambda a, b: F((a, b)[n])
    f = g(951, 1742)
    fx, fy = float(f.x), float(f.y) + REARY
    P.print("printed_box", R2(fx - 8.0, fy - 5.25, fx + 8.0, fy + 5.25), "M9", color="#1a1a1c", corner_r=1.0, note="dark field")
    say("OFF", 66.5 + o, 43.9, 71.9 + o, 46.0)
    say("ON", 76.8 + o, 43.8, 80.8 + o, 45.95)
    say("TALK", 83.1 + o, 42.0, 90.0 + o, 44.1)
    say("OVER", 83.0 + o, 45.05, 90.5 + o, 47.15)
    line([(69.3 + o, 49.2), (69.3 + o, 50.3), (74.4 + o, 50.3)], 0.4)
    line([(77.6 + o, 50.3), (83.7 + o, 50.3), (83.7 + o, 49.2)], 0.4)
    dots([(74.7 + o, 50.3), (77.7 + o, 50.3), (80.7 + o, 50.3)], 1.1)
    say("LEVEL", 100.9 + o, 36.4, 111.7 + o, 39.0)
    say("LOW", 133.4 + o, 36.4, 141.1 + o, 39.0)
    say("MID", 161.3 + o, 36.4, 167.4 + o, 39.0)
    say("HI", 189.9 + o, 36.4, 193.0 + o, 39.0)
    say("EQ", 162.0 + o, 30.1, 166.9 + o, 32.7)
    line([(130.2 + o, 32.9), (130.2 + o, 31.3), (160.9 + o, 31.3)], 0.4)
    line([(168.0 + o, 31.3), (198.6 + o, 31.3), (198.6 + o, 32.9)], 0.4)
    for i, (a, b) in enumerate(((663, 1454), (734, 1523), (801, 1590), (868, 1657))):
        scale(g(a, b), "l", gap=[0] if i else [])
    # hot cue column
    say("HOT CUE", 34.8 + o, 66.1, 50.2 + o, 68.8)
    say("/", 34.3 + o, 69.7, 35.5 + o, 72.6)
    tag(36.0 + o, 69.6, 49.3 + o, 72.8)
    say("DELETE", 37.2 + o, 70.2, 48.1 + o, 72.2, color=INK)
    for a, b in ((84.1, 92.1), (104.1, 112.1), (124.1, 132.1), (144.1, 152.1), (164.1, 168.8)):
        line([(42.75 + o, a), (42.75 + o, b)], 0.42, note="joins the keys")
    for i, y in enumerate((78.21, 98.21, 118.21, 138.21, 158.21)):
        w = 0.6 if i == 0 else 1.05
        say(str(i + 1), 42.7 + o - w, y - 1.6, 42.7 + o + w, y + 1.6, color="#7a3a10", on=f"{S}.hot_cue{i + 1}")
    say("REC MODE", 35.4 + o, 170.5, 50.2 + o, 172.8)
    P.print(
        "printed_box",
        R2(38.22 + o, 201.6, 47.74 + o, 204.85),
        "M9",
        color="#dededb",
        corner_r=0.2,
        on=f"{S}.shift",
        note="light field on the key",
    )
    say("SHIFT", 38.7 + o, 202.05, 47.3 + o, 204.4, color=INK, on=f"{S}.shift")
    say("CUE", 38.8 + o, 248.2, 47.2 + o, 251.3, color="#ffc21a", on=f"{S}.cue")
    say("PLAY/PAUSE", 31.6 + o, 270.1, 53.5 + o, 273.0)
    q = 43.0 + o
    icon("triangle right", [(q - 5.6, 288.2), (q - 5.6, 291.3), (q - 1.5, 289.75)], "#8bea3a", on=f"{S}.play")
    line([(q - 0.9, 291.2), (q + 0.5, 288.3)], 0.7, "#8bea3a", on=f"{S}.play")
    for v in (2.2, 4.2):
        fill(q + v - 0.75, 288.2, q + v + 0.75, 291.3, "#8bea3a", on=f"{S}.play")
    say("REV", 64.3 + o, 146.8, 71.5 + o, 149.4, color="#b3202f", on=f"{S}.rev")
    say("SLIP", 198.2 + o, 146.9, 205.8 + o, 149.5, color="#b3202f", on=f"{S}.slip")
    # load
    say("LOAD", 222.0 + o, 22.2, 231.5 + o, 25.0)
    say("AB"[n], 225.8 + o, 29.7, 228.2 + o, 32.6, color="#5a6a8a", on=f"{S}.load")
    tag(215.7 + o, 37.4, 238.2 + o, 40.6)
    say("INST. DOUBLES", 216.6 + o, 38.0, 237.3 + o, 40.0, color=INK)
    icon(
        "triangle",
        [(237.6, 31.3), (242.5, 30.2), (242.5, 32.5)] if not n else [(442.2, 30.95), (437.3, 29.85), (437.3, 32.1)],
        note="points to the LOAD key",
    )
    # needle search
    say("NEEDLE SEARCH /", 103.8 + o, 100.1, 135.4 + o, 102.8)
    tag(136.5 + o, 99.9, 166.1 + o, 103.1)
    say("ALPHABET SEARCH", 137.6 + o, 100.5, 165.0 + o, 102.5, color=INK)
    # loop
    line([(85.3 + o, 114.0), (85.3 + o, 111.4), (122.9 + o, 111.4)], 0.4)
    line([(147.8 + o, 111.4), (184.4 + o, 111.4), (184.4 + o, 114.1)], 0.4)
    say("LOOP/", 124.6 + o, 110.0, 135.6 + o, 112.7)
    tag(136.5 + o, 109.6, 146.1 + o, 113.2)
    say("GRID", 137.3 + o, 110.1, 145.3 + o, 112.7, color=INK)
    say("IN", 83.9 + o, 115.6, 86.9 + o, 118.2)
    say("OUT", 103.8 + o, 115.5, 110.95 + o, 118.2)
    say("RELOOP/EXIT", 123.5 + o, 115.6, 147.2 + o, 118.3)
    say("SELECT", 150.5 + o, 115.6, 164.0 + o, 118.4)
    say("AUTO", 179.9 + o, 115.6, 189.2 + o, 118.4)
    line([(94.2 + o, 128.2), (98.2 + o, 128.2)], 0.42)
    line([(116.2 + o, 128.2), (127.4 + o, 128.2)], 0.42)
    say("1/2X", 168.2 + o, 126.2, 174.5 + o, 128.4)
    say("2X", 194.6 + o, 126.2, 198.1 + o, 128.4)
    for t, a, b, c, e in (
        ("SET", 81.8, 88.95, 82.7, 88.1),
        ("TAP", 103.8, 110.95, 104.8, 109.9),
        ("CLEAR", 129.2, 140.45, 130.2, 139.5),
        ("LOCK", 151.2, 162.5, 153.0, 160.7),
        ("SLIDE", 178.9, 190.05, 180.5, 188.6),
    ):
        tag(a + o, 138.65, b + o, 141.85)
        say(t, c + o, 139.25, e + o, 141.25, color=INK)
    ax, ay = 184.49 + o, 128.21
    for k in (-1, 1):
        line([polar(ax, ay, 10.6, k * t) for t in range(40, 61, 5)], 0.4, note="arrow, tail")
        icon("arrow head", [polar(ax, ay, 10.35, k * 58), polar(ax, ay, 11.4, k * 58), polar(ax, ay, 10.7, k * 73)])
    # right column
    kx = 226.99 + o
    say("VINYL", kx - 4.8, 68.5, kx + 5.3, 71.2)
    say("SPEED ADJUST", kx - 13.0, 72.0, kx + 12.9, 74.8)
    scale(g(596, 3196), "l", None, None)
    for q in (
        [(-10.6, 98.15), (-9.2, 98.15), (-9.2, 100.4), (-7.8, 100.4)],
        [(-7.0, 100.5), (-5.3, 98.1)],
        [(-4.6, 100.4), (-3.5, 100.4), (-3.5, 98.1), (-2.2, 98.1)],
        [(1.7, 98.1), (2.9, 98.1), (4.2, 100.4), (5.4, 100.4)],
        [(6.2, 100.5), (7.9, 98.1)],
        [(8.8, 100.4), (9.9, 100.4), (11.2, 98.1), (12.4, 98.1)],
    ):
        line([(kx + a, b - 0.75) for a, b in q], 0.45, note="signs: quick or slow stop / start")
    say("JOG MODE", 217.5 + o, 104.6, 236.5 + o, 107.4)
    say("VINYL", kx - 5.0, 111.3, kx + 5.0, 113.9, color="#3440c8", on=f"{S}.jog_mode")
    tag(216.0 + o, 119.3, 237.5 + o, 122.4)
    say("ILLUMINATION", 217.4 + o, 119.9, 236.1 + o, 121.8, color=INK)
    say("TEMPO", 220.9 + o, 126.6, 233.2 + o, 129.4)
    say("RANGE", 221.0 + o, 130.1, 233.1 + o, 132.8)
    say("MASTER", 219.9 + o, 146.8, 234.3 + o, 149.4)
    say("TEMPO", 220.9 + o, 150.2, 233.2 + o, 152.9)
    say("SYNC", 192.7 + o, 292.9, 202.3 + o, 295.6, color="#7a4a10", on=f"{S}.sync")
    tag(190.0 + o, 299.9, 205.15 + o, 303.05)
    say("SYNC OFF", 190.7 + o, 300.5, 204.5 + o, 302.5, color=INK)
    line([(206.0 + o, 294.35), (216.2 + o, 294.35)], 0.42)
    # tempo scale: on the floor of the field and beside it
    P.plane(f"tempo_{s}", (219.9 + o, Y(177.6), H - TD + 0.42), 0.0, (20.2, 124.2), "M9", "floor of the sunk field", 0.8)
    for k in range(51):
        y = 189.72 + 2 * k
        hw = 9.0 if k % 5 == 0 else 8.0
        for a, b in ((-hw, -2.0), (2.0, hw)):
            P.print(
                "printed_fill",
                R2(229.99 + o + a, y - 0.19, 229.99 + o + b, y + 0.19),
                "M9",
                color=WHITE,
                on=f"tempo_{s}",
                note="tempo scale",
            )
    say("TEMPO", 223.9 + o, 295.5, 236.2 + o, 298.1, on=f"tempo_{s}")
    tx = 216.15 + o
    line([(tx - 1.35, 189.75), (tx + 1.35, 189.75)], 0.5, note="minus")
    line([(tx - 1.3, 289.9), (tx + 1.3, 289.9)], 0.5, note="plus")
    line([(tx, 288.6), (tx, 291.2)], 0.5, note="plus")
    say("0", tx - 1.05, 238.5, tx + 1.05, 241.2)
    dots([(tx, 193.85 + 2 * k) for k in range(22)] + [(tx, 243.85 + 2 * k) for k in range(22)], 0.75)
    icon("triangle up", [(212.1 + o, 229.2), (214.1 + o, 229.2), (213.1 + o, 226.0)])
    icon("triangle down", [(212.1 + o, 250.5), (214.1 + o, 250.5), (213.1 + o, 253.8)])
    # words round the wheel
    jx, jy = 134.99 + o, 217.71
    V = lambda r, a: polar(jx, jy, r, a)
    P.print(
        "printed_arc",
        R2(jx + 44, 152.5, jx + 66.5, 173.5),
        "M9",
        centre=pt(jx, jy),
        r_outer=80.7,
        arcs=[dict(a0=35.7, a1=54.3, w0=3.9, w1=3.9)],
        color=TAG,
        note="light field along the wheel",
    )
    P.print(
        "printed_arc_text",
        R2(jx + 44, 152.5, jx + 66.5, 173.5),
        "M9",
        text="+ GRID ADJUST −",
        centre=pt(jx, jy),
        r_mm=77.75,
        from_deg=-53.6,
        to_deg=-36.5,
        size_mm=2.1,
        color=INK,
    )
    line([V(77.2, t) for t in (30.5, 32, 34, 35.2)], 0.4, note="arrow, tail")
    icon("half arrow head", [V(76.8, 28.8), V(77.2, 32.3), V(78.7, 32.0)])
    line([V(77.2, t) for t in (54.9, 57, 59)], 0.4, note="arrow, tail")
    icon("half arrow head", [V(76.8, 61.0), V(77.2, 57.6), V(78.7, 57.9)])
    for k, a, wd, b, sg in ((-1, "REV", (74.6, 81.6), (78.2, 278.75), "−"), (1, "FWD", (187.8, 195.9), (191.7, 278.8), "+")):
        line([V(79.2, k * t) for t in (131.5, 136, 141, 146)], 0.5, note="arrow along the wheel")
        icon("half arrow head", [V(79.0, k * 146.2), V(80.9, k * 145.2), V(77.4, k * 152.0)])
        say(a, wd[0] + o, 281.15, wd[1] + o, 283.9)
        line([(b[0] - 1.3 + o, b[1]), (b[0] + 1.3 + o, b[1])], 0.5, note=sg)
        if k > 0:
            line([(b[0] + o, b[1] - 1.3), (b[0] + o, b[1] + 1.3)], 0.5, note=sg)
# microphone titles, front and rear signs on the face
box(59.6, 28.1, 79.7, 34.2)
say("MIC 1", 64.9, 29.6, 74.7, 32.7)
say("MIC 1", 38.9, 59.6, 46.9, 62.2)
box(477.2, 27.9, 502.6, 34.0)
say("MIC 2/AUX", 479.0, 29.5, 500.9, 32.6)
say("INPUT", 632.4, 38.9, 642.7, 41.5)
say("SELECT", 630.8, 42.2, 644.5, 45.0)
say("MIC 2", 626.4, 46.9, 633.7, 49.1)
say("AUX", 642.4, 46.9, 648.0, 49.1)
line([(630.0, 49.9), (630.0, 50.9), (636.2, 50.9)], 0.4)
line([(639.0, 50.9), (645.0, 50.9), (645.0, 49.9)], 0.4)
dots([(636.4, 50.9), (639.0, 50.9)], 1.1)
P.brand(R2(616.0, 16.8, 637.9, 21.8), "TOP", "product name: write the neutral name of your model here")
say("DJ CONTROLLER", 582.6, 18.8, 612.9, 21.6)
say("OFF", 78.0, 17.9, 84.9, 20.5)
say("ON", 93.6, 17.9, 98.7, 20.5)
line([(86.0, 19.2), (88.4, 19.2), (88.4, 13.4)], 0.5, note="sign for the power switch below on the rear")
line([(92.5, 19.2), (90.2, 19.2), (90.2, 13.4)], 0.5, note="sign for the power switch below on the rear")
say("PHONES", 75.6, 306.9, 89.9, 309.6)
line([(82.75, 311.0), (82.75, 314.6)], 0.8, note="points to the front")
say("MIC/AUX THRU", 551.4, 306.9, 576.2, 309.7)
line([(563.65, 311.0), (563.65, 314.5)], 0.8, note="points to the front")
say("MIC 2", 604.1, 306.9, 613.1, 309.7)
line([(608.3, 311.0), (608.3, 314.5)], 0.8, note="points to the front")
# browser
for t, a, b, c, e in (
    ("CRATES", 250.9, 261.9, 22.9, 25.2),
    ("FILES", 272.5, 280.2, 22.9, 25.1),
    ("BACK", 303.8, 311.3, 22.8, 25.1),
    ("LOAD PREPARE", 361.1, 382.6, 22.6, 25.0),
    ("BROWSE", 396.9, 409.1, 22.6, 25.0),
    ("PREPARE", 416.6, 429.5, 22.6, 24.9),
):
    say(t, a, c, b, e)
for a in (253.0, 273.0, 399.4, 419.4):
    tag(a, 36.85 if a < 300 else 36.5, a + 7.15, 40.45 if a < 300 else 40.1)
for k in range(5):
    fill(253.6, 37.45 + 0.55 * k, 259.5, 37.65 + 0.55 * k, INK, note="sign: lines")
fill(273.7, 37.9, 274.8, 39.3, INK, note="sign: square")
for k in range(3):
    fill(275.3 + 1.5 * k, 38.5, 276.4 + 1.5 * k, 38.75, INK, note="sign: dashes")
for k in range(2):
    fill(399.8 + 3.3 * k, 37.5, 401.1 + 3.3 * k, 39.1, INK, note="sign: square")
    for j in range(4):
        fill(401.5 + 3.3 * k, 37.5 + 0.48 * j, 402.6 + 3.3 * k, 37.66 + 0.48 * j, INK, note="sign: lines")
    fill(420.5 + 3.05 * k, 37.1, 422.4 + 3.05 * k, 38.5, INK, note="sign: square")
    for j in range(2):
        fill(420.5 + 3.05 * k, 38.9 + 0.45 * j, 422.4 + 3.05 * k, 39.06 + 0.45 * j, INK, note="sign: lines")
tag(317.3, 36.0, 325.9, 39.1)
say("JUMP", 318.3, 36.6, 325.0, 38.6, color=INK)
tag(367.4, 36.5, 376.2, 39.75)
say("SAVE", 368.4, 37.1, 375.1, 39.1, color=INK)
line([polar(340.0, 31.2, 15.4, t) for t in (-122, -130, -138, -146)], 0.4, note="arrow round the knob")
icon("arrow head", [polar(340, 31.2, 15.0, -124), polar(340, 31.2, 16.1, -124), polar(340, 31.2, 15.6, -118)])
icon("arrow head", [polar(340, 31.2, 14.9, -144), polar(340, 31.2, 16.0, -144), polar(340, 31.2, 15.3, -150)])
box(332.45, 46.2, 347.3, 50.0, 0.35)
say("BROWSE", 333.6, 47.0, 346.1, 49.2)
say("AREA MOVE /", 326.1, 64.9, 344.9, 67.1)
tag(346.0, 64.25, 353.1, 67.5)
say("REC", 346.9, 64.9, 352.2, 66.9, color=INK)
for x in (287.5, 392.5):
    line([(x, 45.4), (x, 272.4)], 0.85, src="M9", note="long line between mixer and effects")
for n in (0, 1):
    X, o = f"fx{n + 1}", 146.0 * n
    fs = ((2045, 543, 1760, 2050), (2491, 2325, 2376, 2496))[n]
    c = 267.0 + o
    say("FX CH SELECT", 253.8 + o, 45.0, 279.3 + o, 47.8)
    say("A", 257.9 + o, 53.0, 259.7 + o, 55.1)
    say("B", 262.5 + o, 49.4, 264.4 + o, 51.6)
    say("MASTER", 269.0 + o, 49.4, 280.7 + o, 51.7)
    say("MIC", 273.4 + o, 52.9, 278.5 + o, 55.0)
    say("/AUX", 273.8 + o, 55.9, 280.6 + o, 58.1)
    dots([polar(c - 0.35, 60.2, 8.0, t) for t in (-45, -15, 15, 45)], 0.85)
    say("EFFECT SELECT", 252.4 + o, 74.2, 280.8 + o, 77.0)
    say("PARAMETER", 256.1 + o, 101.3, 277.3 + o, 104.0)
    for k in (-1, 1):
        line([polar(c, 112.7, 9.6, k * t) for t in (114, 122, 130, 136)], 0.4, note="arrow, tail")
        icon("arrow head", [polar(c, 112.7, 9.2, k * 134), polar(c, 112.7, 10.5, k * 134), polar(c, 112.7, 9.3, k * 149)])
    line([(255.6 + o, 119.25), (258.2 + o, 119.25)], 0.45, note="minus")
    line([(275.3 + o, 119.25), (277.9 + o, 119.25)], 0.45, note="plus")
    line([(276.6 + o, 117.95), (276.6 + o, 120.55)], 0.45, note="plus")
    say("LEVEL/DEPTH", 254.5 + o, 126.3, 279.1 + o, 129.0)
    scale(F(fs[3]), "l", gap=[0])
    say("ON/OFF", 259.6 + o, 156.9, 274.1 + o, 159.5)
    say("TAP", 263.8 + o, 190.6, 270.5 + o, 193.2, on=f"{X}.tap")
    fill(260.9 + o, 200.6, 265.0 + o, 201.55)
    say("AUTO", 265.9 + o, 199.9, 273.6 + o, 202.2)
    box(256.95 + o, 207.4, 277.05 + o, 213.3)
    say(f"FX{n + 1}", 263.7 + o, 208.9, 270.3 + o + 0.3 * n, 212.0)
    # mixer channel
    o = 64.0 * n
    g = lambda a, b: F((a, b)[n])
    say("TRIM", 303.6 + o, 47.4, 312.0 + o, 50.1)
    say("HI", 306.2 + o, 72.0, 309.3 + o, 74.6)
    say("MID", 304.9 + o, 99.0, 311.0 + o, 101.6)
    say("LOW", 304.0 + o, 126.1, 311.7 + o, 128.7)
    scale(g(1908, 2697), "s")
    [scale(g(a, b), "l", gap=[0]) for a, b in ((2117, 2698), (2184, 2765), (2251, 2832))]
    M = (lambda x: x) if not n else (lambda x: 680 - x)
    ex = 293.65
    line([(M(295.3), 74.0), (M(ex), 74.0), (M(ex), 110.0)], 0.42)
    line([(M(ex), 115.3), (M(ex), 149.9), (M(295.4), 149.9)], 0.42)
    say("EQ", min(M(290.9), M(295.8)), 111.4, max(M(290.9), M(295.8)), 114.2)
    say("CUE", 304.4 + o, 163.1, 311.4 + o, 165.5, color="#7a4a10", on=f'mixer.ch_{"ab"[n]}.cue')
    say("AB"[n], 305.9 + o, 177.2, 310.1 + o, 181.85)
    fill(295.3 + o, 178.2, 304.1 + o, 180.55)
    fill(311.7 + o, 178.2, 320.6 + o, 180.55)
    for k in range(11):
        y = 190.5 + 4.4 * k
        w = 0.5 if k in (0, 10) else 0.3
        t = str(10 - k)
        cxn = M(292.05)
        hw = 1.4 if k == 0 else 0.5 if k == 9 else 0.85
        for a, b in ((295.5, 306.4), (309.6, 320.7)):
            fill(a + o, y - w, b + o, y + w, note="fader scale")
        say(t, cxn - hw, y - 1.1, cxn + hw, y + 1.1)
P.print("printed_frame", R2(324.2, 70.9, 355.8, 103.1), "M9", color=WHITE, corner_r=0.1, line_mm=0.55, note="frame MASTER")
line([(324.2, 76.1), (355.8, 76.1)], 0.5)
say("MASTER", 331.1, 71.9, 348.6, 75.0)
say("LEVEL", 334.4, 78.7, 345.5, 81.3)
scale(F(3356), "s", gap=[60, 90, 120])
P.print(
    "printed_arc",
    R2(346, 86.0, 349.2, 95.5),
    "TOP",
    centre=pt(340.0, 90.7),
    r_outer=8.6,
    arcs=[dict(a0=58, a1=122, w0=1.0, w1=1.0)],
    color=WHITE,
    note="thick part of the scale",
)
line([(348.3, 90.7), (349.2, 90.7)], 0.4)
P.print("printed_frame", R2(324.2, 106.4, 355.8, 168.0), "M9", color=WHITE, corner_r=0.1, line_mm=0.55, note="frame HEADPHONES")
line([(324.2, 111.4), (355.8, 111.4)], 0.5)
say("HEADPHONES", 325.5, 107.3, 354.6, 110.4)
say("MIXING", 334.0, 114.1, 345.95, 116.7)
say("LEVEL", 334.6, 141.2, 345.5, 143.9)
scale(F(1980), "s", "CUE", "MASTER", gap=[0])
scale(F(3023), "s")
for t, a, b, c, e in (
    ("LEVEL", 334.9, 178.0, 345.9, 180.6),
    ("A", 331.4, 182.3, 333.2, 184.5),
    ("MASTER", 334.6, 182.4, 346.1, 184.6),
    ("B", 347.5, 182.4, 349.2, 184.6),
    ("C.F.REV", 335.0, 239.0, 345.7, 241.2),
):
    say(t, a, b, c, e, on="level_plate")
# switches of the mixer
for a, b in ((295.0, 318.7), (361.6, 385.2)):
    say("FADER START", a, 247.9, b, 250.6)
for a in (298.8, 320.4, 365.4):
    say("OFF", a, 264.5, a + 5.5, 266.7)
    dots([(a + 7.2, 265.1), (a + 9.2, 265.1)], 1.0)
    say("ON", a + 10.95, 264.5, a + 15.0, 266.7)
say("C.F.REV", 321.9, 267.6, 335.6, 270.3)
say("THRU", 339.9, 267.0, 347.4, 269.2)
line([(344.1, 266.1), (344.1, 265.1), (348.7, 265.1)], 0.4)
line([(353.3, 265.1), (358.2, 265.1), (358.2, 266.1)], 0.4)
dots([(348.9, 265.1), (350.95, 265.1), (353.0, 265.1)], 1.0)
line([(348.6, 267.2), (350.2, 267.5), (351.2, 268.5), (352.2, 269.5), (353.4, 270.1)], 0.4, note="slow crossing curve")
line([(353.7, 267.2), (352.1, 267.5), (351.1, 268.5), (350.1, 269.5), (348.9, 270.1)], 0.4, note="slow crossing curve")
line([(355.6, 267.2), (360.8, 267.2)], 0.4, note="quick crossing curve")
line([(357.5, 267.2), (355.8, 270.1)], 0.4)
line([(359.0, 267.2), (360.7, 270.1)], 0.4)
for k in range(11):
    x = 318.5 + 4.3 * k
    w = 0.5 if k in (0, 10) else 0.28
    for a, b in ((282.9, 293.6), (296.8, 308.2)):
        fill(x - w, a, x + w, b, note="crossfader scale")
line([(307.1, 291.7), (303.9, 295.5), (307.1, 299.4)], 0.6, note="arrow left")
line([(373.6, 291.6), (376.8, 295.5), (373.6, 299.4)], 0.6, note="arrow right")
P.brand(R2(253.9, 302.6, 294.9, 309.0), "TOP", "maker logo")
P.brand(R2(382.0, 303.6, 404.0, 308.4), "TOP", "logo of the software maker")
P.brand(R2(413.3, 303.2, 431.2, 308.6), "TOP", "software logo")
for s, o in (("left", 0.0), ("right", 410.0)):  # ticks on the floor of the touch pad
    P.plane(f"pad_{s}", (72.1 + o, Y(82.3), H - ND + 0.21), 0.0, (125.8, 11.8), "M9", "floor of the touch pad", 0.7)
    for k in range(39):
        x = 82.85 + o + 2.75 * k
        fill(x - 0.24, 86.2, x + 0.24, 89.9, on=f"pad_{s}", note="ticks")
    for x in (80.15 + o, 190.15 + o):
        icon("triangle up", [(x - 1.05, 90.8), (x + 1.05, 90.8), (x, 85.6)], on=f"pad_{s}")
# ---- rear: x0, z0, x1, z1 with z above the desk; words by place and size from the drawing, their wording from the maker picture ----------
G = dict(face="rear", y=DEEP, color="#c4c5c5")
for t in WL["rl"] + WL["rr"]:
    if t["size_mm"] > 6:
        continue  # call-out letters of the manual
    w = {"MASTER ATT.": "MASTER ATT", "1GND": "1 GND"}.get(t["text"], t["text"])
    hh = t["size_mm"] * 0.36
    P.text(w, R1(t["x"] - t["w"] / 2, t["y"] - hh, t["x"] + t["w"] / 2, t["y"] + hh), "M8R", **G)


def rl(q, mm=0.35, src="REAR", face="rear", **k):
    kw = dict(G, face=face, **({"y": float(D) - DEEP} if face == "front" else {}))
    P.print(
        "printed_line",
        R1(
            min(a for a, b in q) - mm / 2,
            min(b for a, b in q) - mm / 2,
            max(a for a, b in q) + mm / 2,
            max(b for a, b in q) + mm / 2,
        ),
        src,
        points=[R1(*a) for a in q],
        line_mm=mm,
        **kw,
        **k,
    )


def rd(q, mm, src="REAR", face="rear", **k):
    kw = dict(G, face=face, **({"y": float(D) - DEEP} if face == "front" else {}))
    P.print(
        "printed_dots",
        R1(
            min(a for a, b in q) - mm / 2,
            min(b for a, b in q) - mm / 2,
            max(a for a, b in q) + mm / 2,
            max(b for a, b in q) + mm / 2,
        ),
        src,
        points=[R1(*a) for a in q],
        dot_mm=mm,
        **kw,
        **k,
    )


rl([(656.3, 44.7), (656.3, 48.8), (653.4, 48.8)], 0.4)
rl([(642.3, 48.8), (641.6, 48.8), (641.6, 44.7)], 0.4)
rl([(648.0, 46.0), (648.0, 44.7)], 0.4)
rd([(90.4, 40.5), (88.2, 40.5)], 0.9, note="dots between ON and OFF")
rd([(520.2, 56.7)], 0.7)
rl([(526.3, 50.9), (530.3, 50.9)], 0.45, note="joins AUX IN and VOL")
ring = [(587.1 + 3.0 * math.cos(math.radians(a)), 64.2 + 3.0 * math.sin(math.radians(a))) for a in range(0, 361, 20)]
rl(ring, 0.35, note="pin sign")
rd([(588.8, 64.3), (585.4, 64.3), (587.1, 62.4)], 0.9, note="pins")
rl([(589.6, 64.3), (591.0, 64.3), (591.0, 67.2)], 0.3)
rl([(584.6, 64.3), (583.2, 64.3), (583.2, 67.2)], 0.3)
rl([(587.1, 61.6), (587.1, 60.6)], 0.3)
rl([(121.3, 58.9), (116.6, 58.9)], 0.35, note="USB sign: stem")
rd([(120.9, 58.9)], 1.1, note="USB sign: ball")
rl([(119.8, 58.9), (118.8, 60.1), (117.6, 60.1)], 0.3, note="USB sign: arm")
rl([(119.0, 58.9), (118.2, 57.8), (117.2, 57.8)], 0.3, note="USB sign: arm")
for x, sg in ((75.8, "−"), (64.9, "+")):
    rl([(x - 1.9, 57.7), (x, 59.6), (x + 1.9, 57.7), (x, 55.8), (x - 1.9, 57.7)], 0.3, note=f"sign {sg}")
    rl([(x - 0.9, 57.7), (x + 0.9, 57.7)], 0.3)
rl([(64.9, 56.8), (64.9, 58.6)], 0.3)
rl([(73.9, 57.7), (71.9, 57.7)], 0.3)
rl([(70.3, 57.7), (66.8, 57.7)], 0.3)
rl(
    (
        [(70.3 + 1.6 * math.cos(math.radians(a)), 57.7 + 1.6 * math.sin(math.radians(a))) for a in range(40, 321, 20)]
        if False
        else [(70.3 + 1.6 * math.cos(math.radians(a)), 57.7 + 1.6 * math.sin(math.radians(a))) for a in range(-140, 141, 20)]
    ),
    0.35,
    note="plug sign",
)
rd([(70.3, 57.7)], 1.1, note="plug sign")
P.print("printed_fill", R1(152.9, 38.9, 156.6, 42.0), "REAR", note="body of a padlock sign", **G)
P.print(
    "printed_arc",
    R1(153.4, 41.7, 156.1, 44.3),
    "REAR",
    centre=R1(154.75, 42.5),
    r_outer=1.2,
    arcs=[dict(a0=-90, a1=90, w0=0.45, w1=0.45)],
    note="bow of the padlock sign",
    **G,
)
P.brand([290.6, 43.2, 390.8, 53.0], "REAR", "maker logo on the rear", face="rear", y=DEEP)
lab = lambda u, v: (680 - u, 100 - v - 0.9)  # laid-flat rear picture; its height moved by the lower edge of the case (.9)


def lt(t, u0, v0, u1, v1):
    a, b = lab(u0, v0), lab(u1, v1)
    P.text(t, R1(b[0], b[1], a[0], a[1]), "REAR", **G)


for q in (
    [(436.4, 37.3), (506.6, 37.9), (506.6, 54.9), (436.4, 54.3), (436.4, 37.3)],
    [(466.4, 37.5), (466.4, 54.5)],
    [(466.4, 45.0), (506.6, 45.3)],
):
    rl([lab(*a) for a in q], 0.35, note="type label")
for a in (
    ("DJ CONTROLLER", 441.8, 42.7, 461.4, 44.9),
    ("MODEL  [name]", 441.5, 45.2, 461.2, 47.5),
    ("CONTRÔLEUR POUR DJ", 437.9, 48.6, 465.1, 51.0),
    ("MODELE  [name]", 440.6, 51.0, 462.1, 53.4),
    ("5 V", 475.4, 40.0, 480.6, 43.0),
    ("1.1 A", 489.5, 40.0, 497.6, 43.1),
    ("MADE IN MALAYSIA", 472.4, 46.8, 500.4, 49.5),
    ("FABRIQUE EN MALAISIE", 469.1, 50.3, 503.6, 53.1),
    ("DESIGNED BY [maker] IN JAPAN", 467.1, 55.3, 505.5, 57.8),
    ("CONÇU PAR [maker] AU JAPON", 473.0, 58.2, 499.5, 60.6),
):
    lt(*a)
rl([lab(482.5, 40.5), lab(487.4, 40.5)], 0.4, note="sign for direct current")
rd([lab(483.1, 42.3), lab(485.0, 42.3), lab(486.9, 42.3)], 0.6, note="sign for direct current")
a, b = lab(440.0, 38.2), lab(463.0, 41.9)
P.brand(R1(b[0], b[1], a[0], a[1]), "REAR", "maker logo in the label", face="rear", y=DEEP)
GF = dict(face="front", y=float(D) - DEEP, color="#c9caca")
for t, x, z, w in (
    ("PHONES", 95.9, 42.8, 14.6),
    ("MIC 2", 607.8, 41.8, 9.0),
    ("MIC/AUX THRU", 563.9, 56.1, 20.1),
    ("ON", 568.2, 43.5, 4.2),
    ("OFF", 558.1, 43.5, 5.6),
):
    hh = 1.26 if t in ("PHONES", "MIC 2") else 1.0
    P.text(t, R1(x - w / 2, z - hh, x + w / 2, z + hh), "M8F", **GF)


def frl(q, mm, **k):
    P.print(
        "printed_line",
        R1(
            min(a for a, b in q) - mm / 2,
            min(b for a, b in q) - mm / 2,
            max(a for a, b in q) + mm / 2,
            max(b for a, b in q) + mm / 2,
        ),
        "FRONT",
        points=[R1(*a) for a in q],
        line_mm=mm,
        **GF,
        **k,
    )


frl([(90.9, 51.1), (101.2, 51.1)], 0.5, note="joins the PHONES sockets")
P.print(
    "printed_dots",
    R1(562.0, 43.1, 565.4, 44.3),
    "FRONT",
    points=[R1(562.6, 43.8), R1(564.6, 43.8)],
    dot_mm=0.95,
    note="dots between OFF and ON",
    **GF,
)
# underside
# the kit takes no printing on the underside: places go into the words of the plate (x and y as on the top, from UBOT laid flat, 1.5 mm)
P.parts["bottom_plate"]["detail"] += [
    "Words in the black field, read from below with the rear edge up: DJ CONTROLLER, capitals 4.3 mm high, x 309 to 374.5, y 118 to 122.5; under it the product name (blank zone), letters 13 mm high, x 312 to 371.5, y 130 to 143.",
    "Maker logo (blank zone) x 221 to 460, y 163 to 199.",
    "Black print on the grey part near the rear edge: two framed fields with radio rules x 470 to 569.5, y 34 to 58; approval mark with maker word and model x 535 to 569.5, y 62 to 70.",
    "White sticker with serial number and bar code (own data of each unit, leave blank) x 120 to 160, y 34 to 54.",
]

# ---- proof and words -------------------------------------------------------------------------------------------------------------------------
P.gaps = [
    "The maker picture from above bends at its right end by up to 3.5 mm. For the check it was laid flat on the drawing with 14 lit keys (rest .07 mm), so its agreement at these 14 keys is no test; all other keys and words are one.",
    "The three solved photos agree to .39, .42 and .50 mm on marks left out of the solution, not better: phone lens and near focus. They prove places and heights to about half a millimetre; the numbers themselves come from the drawings.",
    "Depths no picture shows straight: sunk fields of TEMPO, SHIFT, REV, SLIP and LOAD, touch pad, jog well, dishes, channels and cups of the bottom plate, wells of the feet: est, each with its tolerance.",
    "How far the lower field of the walls lies behind the upper shell (1.5 mm, est to .7).",
    "Side left and side right: no straight picture of the ends; two close photos at an angle (UL, UR) show them; their curve comes from the front and rear drawing. The maker word on both ends (about 145 mm wide, grey) is a blank zone.",
    "Height of the EFFECT SELECT and PARAMETER knobs from the maker rear picture (1 mm); height of the round white keys and of TAP from photos (.7 mm).",
    "The operating instructions show the later issue for new software; words here follow the maker picture and used units (LOAD with A and B, REV, MASTER TEMPO, VINYL SPEED ADJUST, AREA MOVE, HOT CUE / DELETE). The later issue reads CENSOR, KEY LOCK, SAMPLER and more.",
    "Rear panel differs by country (four part numbers, S59): the label here is that of the maker picture.",
    "Words on the sticker and the radio rules of the underside are not copied: too small on the only photo.",
    "Level display: the small lamps of the outer columns are split in four cells each; here one bar.",
    "Inside: only the exploded views.",
    "Controls of the rear and front stand at the line of the ends in the lists; the panel lies 2.2 mm behind it and so do the solids of these pieces.",
]
P.brief = dict(
    summary="Large two-deck controller, 680 x 318 mm, black: flat face, ends that slope down in one slow curve, two big wheels with a red light ring and silver plates, a full mixer with two effect strips in the middle, a microphone field at the top of each deck, touch strips, metal PLAY and CUE keys and long metal tempo sliders. It stands on two long trough-shaped feet; the bottom is light grey steel with a black band.",
    start_from="top_cover from the front outline, then the two decks (the right one is the left one moved by 410 mm), then mixer and feet",
    new_shapes=["top_cover", "foot_left", "bottom_plate", "tempo_cap", "needle_pad", "jog_dial"],
)
P.play = [
    "Jog wheel: touch the plate to scratch, turn the rim to bend; JOG MODE switches between both.",
    "CUE and PLAY/PAUSE start and stop; REV plays backwards, SLIP lets the track run on underneath.",
    "HOT CUE 1 to 5 jump to stored places, with SHIFT they delete.",
    "IN and OUT set a loop, RELOOP leaves it, AUTO sets its length.",
    "Slide a finger along NEEDLE SEARCH to jump in the track; the display above shows the place.",
    "TEMPO slider sets the speed, SYNC matches it.",
    "FX1 and FX2: choose the channel, the effect, turn PARAMETER and LEVEL/DEPTH, press ON/OFF; TAP sets the beat.",
    "BROWSE turns through the list, LOAD A or B puts the track on a deck.",
    "TRIM, HI, MID, LOW and the fader shape each channel; the crossfader mixes both.",
    "TALK OVER lowers the music while the microphone is used.",
]
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="maker picture from above, laid flat first with 14 lit keys and lens terms")
for src, name in (("UOWN", "uown"), ("UR", "ur"), ("UL", "ul"), ("UMIX", "umix"), ("ANG", "ang")):
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(src, f"work/cam-{name}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
