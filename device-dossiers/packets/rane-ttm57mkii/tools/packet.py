"""RANE TTM57mkII, 2 channel battle mixer (2015).
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private folder raw/rane-ttm57mkii)
Places on the top come from the maker's vector drawing (manual p.32), checked on the maker's straight photo: 0.05 mm mean.
Heights, layers, knob, key and wall profiles come from the maker's CAD line drawings (manual p.31 and p.8); the front sockets from the
maker's straight front photo through its solved camera, because the real unit has them 2.65 mm lower than the CAD."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "rane-ttm57mkii"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
R2 = lambda v: round(float(v), 3) + 0.0

# ---- sources ---------------------------------------------------------------------------------------------------------------
MAN, DAT = "manual/ttm57mk2_manual.pdf", "manual/ttm57mk2_data.pdf"
for k, f, n, t, tol in (
    ("M32", MAN, 32, "Manual p.32: top and front in colour, vector drawing, true to scale", 0.1),
    ("M31", MAN, 31, "Manual p.31: front and side line drawing with dimensions (maker CAD)", 0.15),
    ("M8", MAN, 8, "Manual p.8: rear wall as line drawing (maker CAD)", 0.2),
    ("M10", MAN, 10, "Manual p.10: rear wall with its printing, vector drawing", 0.3),
):
    P.source(k, f, page=n, title=t, tag="drw", tol=tol)
P.source("SPEC", MAN, page=31, title="Manual p.31: dimensions, weight and power")
P.source("SPEC4", DAT, page=4, title="Data sheet p.4: specifications")
P.source("DHERO", DAT, page=1, title="Data sheet p.1: cover photo at an angle")
for k, n, t in (
    ("M12", 12, "SOURCE, GAIN, EQ and kill buttons"),
    ("M13", 13, "FILTER, FlexFX and AUX"),
    ("M14", 14, "outputs, headphones, faders"),
    ("M15", 15, "effects and loops"),
    ("M16", 16, "LIBRARY, joystick and cues"),
    ("M17", 17, "samples and footswitch"),
    ("M28", 28, "which keys have which lights"),
):
    P.source(k, MAN, page=n, title=f"Manual p.{n}: {t}")
PIC = dict(
    TOP=("bigcommerce_ttm57mkii_flat__38192.1774125292.jpg", "maker photo from straight above, 6.3 px per mm"),
    SFLAT=("sera_rane-57-mk2-top-down-flat-xl.jpg", "Serato: the same view, second picture"),
    HERO=("sera_rane-57-mk2-hero-shot-xl.jpg", "Serato: from above on black, keys lit"),
    FRONT=("sera_rane-57-mk2-front-xl.jpg", "Serato: maker photo of the front, straight on"),
    FRONT2=("bigcommerce_ttm57mkiifront__32569.1774125293.jpg", "maker photo of the front, 1500 px"),
    REAR=("bonedo_Rane_TTM57_MKII_19-2048x1234.jpg", "maker photo of the rear, 7.8 px per mm, print version MADE IN U.S.A."),
    REAR2=(
        "bigcommerce_ttm57mk2_ch__35927.1774125292.jpg",
        "maker photo of the rear, 2000 px, print version with approval marks",
    ),
    LEFT=("bigcommerce_ttm57mkii_right__47306.1774125293.jpg", "maker photo from the front left: left end, front, top"),
    RIGHT=("bigcommerce_ttm57mkii_left__79627.1774125292.jpg", "maker photo from the front right: right end, front, top"),
    B10=("googleapis_Rane_TTM57_MKII_10-2048x1235.jpg", "bonedo test unit from the front"),
    B11=("googleapis_Rane_TTM57_MKII_11-2048x1234.jpg", "bonedo test unit, front and right end"),
    B12=("bonedo_Rane_TTM57_MKII_12.jpg", "bonedo test unit, left end and front, 3245 px"),
    B13=("bonedo_Rane_TTM57_MKII_13-2048x1234.jpg", "bonedo test unit: fader panel close up"),
    B14=("googleapis_Rane_TTM57_MKII_14-2048x1234.jpg", "bonedo test unit: keys, encoders, joysticks close up"),
    B15=("bonedo_Rane_TTM57_MKII_15-2048x1235.jpg", "bonedo test unit: left end, knobs, SOURCE knob, lights close up"),
    B16=("bonedo_Rane_TTM57_MKII_16-2048x1235.jpg", "bonedo test unit: CUE slider, keys close up"),
    B18=("googleapis_Rane_TTM57_MKII_18-2048x1234.jpg", "bonedo test unit: upper half"),
)
for k, (f, t) in PIC.items():
    P.source(k, "photo/" + f, title=t[0].upper() + t[1:])
SHOP = json.load(open(f"{RAW}/work/shop.json"))


def SP(n):
    """RANE's own part title (it often holds a size) as a source: P<number>"""
    if "P" + n not in P.src:
        P.source(
            "P" + n,
            url=SHOP[n]["page"],
            title="Part title: " + SHOP[n]["title"].replace(" - Rane", "").replace(" - RANE", ""),
            kind="page",
        )
    return "P" + n


for n in SHOP:
    SP(n)
T, FF, RR, CAD = (
    P.drawing("work/top32.json", "M32"),
    P.drawing("work/front32.json", "M32"),
    P.drawing("work/rear10.json", "M10"),
    P.drawing("work/front31.json", "M31"),
)
d32 = lambda v, what="", tol=0.1: drw(v, "M32", what, tol)
cad = lambda v, what="", tol=0.15: drw(v, "M31", what, tol)
r8 = lambda v, what="", tol=0.2: drw(v, "M8", what, tol)
top = lambda v, what="", tol=0.2: photo(v, "TOP", what, tol)
rear = lambda v, what="", tol=0.2: photo(v, "REAR", what, tol)
front = lambda v, what="", tol=0.2: photo(v, "FRONT", what, tol)

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(254.0, "SPEC", "10 in"), pub(355.6, "SPEC", "14 in")
FOOT, H = cad(6.35, "foot, 1/4 in"), cad(
    88.11, "printed face: case bottom 6.35, tray to 85.72, base panel, decor plate and film on it"
)
CW, CD, CH = (
    cad(254.0, "tray, level with the panel on both sides"),
    cad(355.6, "tray"),
    cad(79.37, "case bottom to the top of the folds", 0.2),
)
Y0, Y1 = 0.0, 355.6
P.identity = dict(
    brand="RANE",
    model="TTM57mkII",
    maker="Rane Corporation (now part of inMusic)",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=pub(2015, "M32", "manual and launch news of January 2015"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel battle mixer"; never as the maker\'s product.',
    colours=["black"],
    editions=[
        "Rear printing 1: MADE IN U.S.A. over RANE CORPORATION, no approval marks (photo 19 of the bonedo test, Virtual DJ pictures).",
        "Rear printing 2: FCC words and four approval marks (maker photo of 2026 at Pro Acoustics, Decksaver pictures, manual p.10).",
        "End walls: on the unit of the maker photos the six vents stand 17 mm further to the front (y 269 to 294.5) and the three threaded holes 6 mm further to the front and 5 mm deeper; the CAD drawing and the bonedo test unit have them at y 252 to 277.4: this packet.",
        "SOURCE knobs: oval 19563 on every photo and in the CAD side view (this packet); the colour drawing p.32 and the later parts list have the knurled 22924 with a white line.",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(1.15, "corner of the base panel on both straight photos", 0.2),
    wall_y=dict(rear=Y0, front=Y1),
    published=dict(
        width_mm=pub(254.0, "SPEC", "10 in"),
        depth_mm=pub(355.6, "SPEC", "14 in"),
        height_mm=pub(81.28, "SPEC", "3.2 in, case without knobs and feet"),
        weight_kg=pub(3.7, "SPEC", "8 lb"),
    ),
    measured=dict(
        case_width_mm=CW,
        case_depth_mm=CD,
        case_bottom_above_desk_mm=FOOT,
        case_top_above_desk_mm=cad(85.72, "top of the folds, underside of the base panel"),
        overall_height_mm=cad(106.18, "desk to the line on the knobs; the drawing says 4.17 in"),
        overhang=dict(left=cad(0), right=cad(0), rear=cad(0), front=cad(0), note="panel and tray are level on all four sides"),
        panel_stack=dict(
            base=pub(1.22, "P22543", "sheet 0.048 in, z 85.72 to 86.94"),
            decor=pub(0.91, "P22541", "sheet 0.036 in, z 86.94 to 87.85"),
            film=cad(0.26, "z 87.85 to 88.11", 0.1),
        ),
    ),
    feet=dict(
        count=4,
        dia_mm=12.7,
        centres_mm=[[25.4, 25.4], [228.6, 25.4], [25.4, 332.74], [228.6, 332.74]],
        note="x from the front drawing, y from the side drawing",
    ),
    engine=dict(
        body_color="#26262a",
        face_color="#26262a",
        top_color="#333336",
        legend_color="#d4d9d9",
        legend_dim_color="#7d807d",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
    seams=[
        dict(y0=192.66, y1=193.42, what="gap between the upper and the lower film; the decor plates below leave 0.26 mm, dark")
    ],
)
P.materials = [
    dict(
        part="upper film",
        material="printed film on 0.036 in steel",
        finish="matt, very fine grain, no shine; printing white, grey, green and orange",
        color="#333336",
        src="TOP",
    ),
    dict(
        part="lower film", material="printed film on 0.036 in steel", finish="matt, very fine grain", color="#262627", src="TOP"
    ),
    dict(part="lighter fields", material="print", finish="flat, same grain, no step", color="#595959", src="TOP"),
    dict(part="lower lighter field", material="print", finish="flat, same grain, no step", color="#4f4f52", src="TOP"),
    dict(
        part="tray, front plate, base panel",
        material="0.048 in electro-galvanised steel, painted",
        finish="fine black texture paint, dull",
        color="#26262a",
        src="B12",
    ),
]
P.specs = dict(
    power="100 to 240 V AC, 50/60 Hz, 15 W, inlet with switch",
    audio="32 bit floating point",
    weight_kg=3.7,
    usb="two USB 2.0 ports, two computers at once",
    software="Serato DJ",
    faders="three magnetic no-contact faders",
    mount="optional 0.075 in steel ears for a 19 in rack",
)
P.io = [
    dict(panel="rear", what="MAIN OUT, XLR male", count=2),
    dict(panel="rear", what="BOOTH, 1/4 in TRS", count=2),
    dict(panel="rear", what="FlexFX LOOP send and return, RCA", count=4),
    dict(panel="rear", what="DECK 1 and DECK 2, PH / CD and AUX, RCA", count=8),
    dict(panel="rear", what="SESSION in and out, RCA", count=4),
    dict(panel="rear", what="phono ground posts", count=2),
    dict(panel="rear", what="push switches: MIC / LINE, PH / CD two times, +4 / -10", count=4),
    dict(panel="rear", what="MIC, XLR and 1/4 in combination socket", count=1),
    dict(panel="rear", what="USB type B with a light", count=2),
    dict(panel="rear", what="power inlet with switch", count=1),
    dict(panel="front", what="HEADPHONES 3.5 mm", count=1),
    dict(panel="front", what="HEADPHONES 1/4 in", count=1),
    dict(panel="front", what="FOOTSWITCH 1/4 in", count=1),
]


# ---- shapes ----------------------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=8):
    return [
        [R2(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n))), R2(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]
        for i in range(n + 1)
    ]


def rrect(x0, y0, x1, y1, r, n=5):
    return (
        arc(x1 - r, y0 + r, r, -90, 0, n)
        + arc(x1 - r, y1 - r, r, 0, 90, n)
        + arc(x0 + r, y1 - r, r, 90, 180, n)
        + arc(x0 + r, y0 + r, r, 180, 270, n)
    )


def circle(cx, cy, dia, n=32):
    return arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1)


def cuthex(flats, corners, turn=0, hole=None):
    """a hexagon whose corners are turned off to a circle"""
    f, c = flats / 2, corners / 2
    a = math.degrees(math.acos(f / c))
    q = []
    for i in range(6):
        q += [
            [R2(c * math.sin(math.radians(60 * i + b + turn))), R2(c * math.cos(math.radians(60 * i + b + turn)))]
            for b in (-a, a)
        ] + [
            [R2(c * math.sin(math.radians(60 * i + b + turn))), R2(c * math.cos(math.radians(60 * i + b + turn)))]
            for b in (a + (60 - 2 * a) * t for t in (1 / 3, 2 / 3))
        ]
    return q


rel = lambda pts, cx, cy: [[R2(x - cx), R2(y - cy)] for x, y in pts]
KNOB = dict(
    mic_level="F193",
    mic_tone="F192",
    session_in="F191",
    aux_level="F190",
    aux_filter="F189",
    filter1="F202",
    gain1="F195",
    high1="F194",
    mid1="F204",
    low1="F205",
    gain2="F197",
    high2="F196",
    mid2="F206",
    low2="F207",
    filter2="F200",
    main="F199",
    booth="F198",
    session_out="F188",
    pan="F187",
    phones="F186",
)
SRC, ENC, JOY, LAMP = ["F203", "F201"], "F243 F241 F242 F240 F238 F239".split(), ["F237", "F236"], ["F222", "F221"]
ROUND = "F210 F209 F208 F214 F213 F211 F217 F216 F215 F220 F219 F218 F212 F235 F234 F233 F232 F231".split()
SQ = "F251 F252 F253 F254 F255 F256 F257 F258 F259 F260".split()
SCREWS, LEVER, FADERS = "F230 F229 F227 F226 F225 F224 F228 F223".split(), "F246 F245 F244".split(), "F249 F250 F248".split()
CUE = "F247"
LEDS = [f"F{i}" for i in range(261, 301)]


def holes(y0, y1, screw=6.35):
    pick = lambda ids: [T[i] for i in ids if y0 < T[i].y < y1]
    slot = lambda q: rrect(q.x0, q.y0, q.x1, q.y1, min(q.w, q.h) / 2 - 0.02, 8)
    return (
        [rrect(q.x0, q.y0, q.x1, q.y1, 1.75) for q in pick(SQ)]
        + [slot(q) for q in pick(LEVER + FADERS + [CUE])]
        + [circle(q.x, q.y, float(q.w), 40) for q in pick(list(KNOB.values()) + SRC + ENC + JOY + ROUND)]
        + [circle(q.x, q.y, 4.29, 24) for q in pick(LEDS + LAMP)]
        + [circle(q.x, q.y, screw, 32) for q in pick(SCREWS)]
    )


CX, CY = 127.0, 177.8

# ---- case and panels -------------------------------------------------------------------------------------------------------
SH = pub(1.22, "P22539", "0.048 in in the part name")
hw, hd, ch, ro, ri, st, fl = 127.0, 177.8, 79.37, 1.82, 0.61, 1.21, 12.7
U = (
    [[R2(-hw + fl), ch]]
    + arc(-hw + ro, ch - ro, ro, 90, 180, 6)
    + arc(-hw + ro, ro, ro, 180, 270, 6)
    + arc(hw - ro, ro, ro, 270, 360, 6)
    + arc(hw - ro, ch - ro, ro, 0, 90, 6)
    + [[R2(hw - fl), ch], [R2(hw - fl), R2(ch - st)]]
    + arc(hw - ro, ch - ro, ri, 90, 0, 4)
    + arc(hw - ro, ro, ri, 360, 270, 4)
    + arc(-hw + ro, ro, ri, 270, 180, 4)
    + arc(-hw + ro, ch - ro, ri, 180, 90, 4)
    + [[R2(-hw + fl), R2(ch - st)]]
)
SIDE = arc(-hd + ro, ro, ro, 270, 180, 6) + [[-hd, ch], [hd, ch], [hd, 0]]
BACK = arc(-hd + ro, ro, ro, 270, 180, 6) + [[-hd, ch], [R2(-hd + st), ch]] + arc(-hd + ro, ro, ri, 180, 270, 4)
VENT = [[R2(a), R2(b)] for a, b in rrect(-12.7, -0.76, 12.7, 0.76, 0.755, 6)]
VZ = [47.75, 52.83, 57.91, 62.99, 68.07, 73.15]
EAR = [(50.8, 21.6), (177.8, 62.9), (304.8, 21.6)]
STUD = [(22.86, 72.39), (215.9, 72.39)]
HEXS = cuthex(4.75, 5.48)
P.part(
    "chassis",
    "Chassis: folded steel tray, bottom, both ends and rear wall",
    "chassis",
    dict(w=CW, d=CD, h=CH),
    dims=dict(
        sheet=SH,
        fold_r_outside=cad(ro, "both long lower edges, the upper folds and the lower rear edge"),
        fold_r_inside=cad(ri),
        top_flange_w=est(fl, "the folds at the top turn inward and carry the panel; only their first 3 mm are drawn", 6),
        front_relief_l=cad(12.7, "the last 12.7 mm before the front the end walls have no fold: a dark slot, z 84.0 to 85.7"),
        rear_joint_w=rear(0.45, "dark joint between the rear wall and each end wall", 0.15),
        rear_joint_from_side=rear(0.95, "middle of the joint", 0.2),
        rear_joint_z=[rear(7.4, "lower end above the desk", 0.4), rear(81.5, "upper end above the desk", 0.4)],
        vent_w=cad(25.4, "both ends"),
        vent_h=cad(1.52, "round ends"),
        vent_count=cad(6, "on each end", 0),
        vent_pitch=cad(5.08),
        vent_first_z=cad(47.75, "middle of the lowest vent above the desk"),
        vent_y=cad(264.67, "middle, from the rear edge; the bonedo unit gives 264.7"),
        ear_hole_dia=photo(4.6, "B12", "three threaded holes on each end, countersunk", 0.4),
        ear_hole_y=[cad(50.8), cad(177.8), cad(304.8)],
        ear_hole_z=[cad(21.6, "above the desk", 0.6), cad(62.9, "above the desk", 0.6), cad(21.6, "above the desk", 0.6)],
        stud_flats=cad(4.75, "two flush pressed hexagon studs on each end, faint under the paint"),
        stud_y=[cad(22.86), cad(215.9)],
        stud_z=cad(72.39, "above the desk"),
        right_opening_w=cad(13.46, "right end only"),
        right_opening_h=cad(6.35),
        right_opening_y=cad(58.42, "middle"),
        right_opening_z=cad(44.45, "middle, above the desk"),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M31",
        tol=0.3,
        base="case bottom, 6.35 above the desk; x and y from the middle of the panel",
        solids=[dict(pts=U, d=355.6, within=dict(side=SIDE, w=260)), dict(side=BACK, w=251.65)]
        + [dict(box=[0.45, 1.3, 74.1], at=[R2(s * (hw - 0.95)), R2(-hd + 0.6), 1.05], cut=True) for s in (1, -1)]
        + [dict(box=[13.4, 12.7, 1.9], at=[R2(s * (hw - 6.65)), R2(hd - 6.35), R2(ch - 1.72)], cut=True) for s in (1, -1)]
        + [dict(pts=VENT, d=6, turn=90, at=[R2(s * 126.4), R2(264.67 - hd), R2(z - 6.35)], cut=True) for s in (1, -1) for z in VZ]
        + [
            dict(cyl=[4.6, 4], at=[R2(s * 124.5 - (0 if s > 0 else 0)), R2(y - hd), R2(z - 6.35)], axis=[s, 0, 0], cut=True)
            for s in (1, -1)
            for y, z in EAR
        ]
        + [dict(box=[6, 13.46, 6.35], at=[126, R2(58.42 - hd), R2(41.27 - 6.35)], cut=True)]
        + [dict(xy=HEXS, h=0.03, at=[R2(s * 127), R2(y - hd), R2(z - 6.35)], axis=[s, 0, 0]) for s in (1, -1) for y, z in STUD],
    ),
    material="steel 1.22 mm, electro-galvanised, painted",
    colour="#26262a",
    finish="fine black texture paint, dull",
    detail=[
        "One sheet folded to a tray: round folds along both long lower edges and along the lower rear edge; the rear wall is folded up between the end walls and leaves a thin dark joint near both corners.",
        "The tops of the end walls are folded inward (outside radius 1.82): under the panel a round shoulder runs along both sides; the last 12.7 mm at the front are cut away, there one sees a dark slot under the panel.",
        "Six vents with round ends, one over the other, in both ends; three small threaded holes in each end for the rack ears; two pressed studs show as faint hexagons under the paint.",
        "The right end alone has a rectangular opening of 13.5 x 6.35 near the rear.",
    ],
    refs=[
        ("M31", "front and side with dimensions, folds, vents, holes"),
        ("B12", "left end: vents, threaded holes, folds"),
        ("B11", "right end"),
        ("RIGHT", "right end with the rectangular opening"),
        ("LEFT", "left end"),
        ("REAR", "rear wall, joints and folds"),
        ("P22539", "sheet 0.048 in in the part name"),
    ],
    build=[
        "Pull the U outline (bottom, two ends, folds at the top) along the depth of 355.6; round the lower rear edge.",
        "Rear wall between the ends, joint 0.45 mm at 0.95 mm from each side.",
        "Cut the six vents and the three threaded holes in both ends, the rectangular opening in the right one only.",
        "Take the folds away over the last 12.7 mm at the front.",
        "Openings behind the sockets are hidden by the sockets.",
    ],
    unknown=[
        "openings, screws and labels in the bottom",
        "real width of the flanges under the panel",
        "what the rectangular opening is for",
    ],
)
P.place("chassis", "chassis", CX, CY, FOOT, note="x and y are the middle of the panel; z is the case bottom")
FX, FZ = 126.93, 46.9
FHOLE = [(11.67, 20.27, 6.0), (21.56, 20.37, 6.74), (37.73, 26.3, 9.7), (57.7, 20.38, 10.7)]
SECT = (
    [[38.7, 0], [38.7, 1.22]]
    + [
        [R2(-38.7 + 1.8 - 1.8 * math.sin(math.radians(a))), R2(1.22 - 1.8 + 1.8 * math.cos(math.radians(a)))]
        for a in range(0, 91, 15)
    ]
    + [[-38.7, -10.0], [-37.48, -10.0]]
    + [
        [R2(-38.7 + 1.8 - 0.58 * math.sin(math.radians(a))), R2(1.22 - 1.8 + 0.58 * math.cos(math.radians(a)))]
        for a in range(90, -1, -30)
    ]
)
P.part(
    "front_plate",
    "Front plate",
    "plate",
    dict(
        w=front(250.55, "outline of the plate", 0.3),
        hgt=front(77.4, "outline of the plate", 0.3),
        protrude=pub(1.22, "P22542", "0.048 in in the part name"),
    ),
    dims=dict(
        middle_above_desk=front(FZ, "z 8.2 to 85.6", 0.3),
        gap_to_case=front(1.0, "black gap to the tray left, right and below", 0.3),
        top_fold_r=front(1.8, "its top edge is folded back", 0.4),
        top_fold_depth=est(11.2, "the fold runs under the panel, not visible", 6),
        corner_notch_w=front(1.3, "both lower corners are cut out", 0.3),
        corner_notch_h=front(1.4, "both lower corners are cut out", 0.3),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.3,
        base="back of the plate; x right and y down as you look at the front",
        solids=[dict(side=SECT, w=250.55)]
        + [dict(cyl=[d, 4], at=[R2(x - FX), R2(FZ - z), -1.5], cut=True) for x, z, d in FHOLE]
        + [dict(box=[1.3, 1.4, 4], at=[R2(s * (125.275 - 0.65)), 38.0, -1.5], cut=True) for s in (1, -1)],
    ),
    material="steel 1.22 mm, electro-galvanised, painted",
    colour="#26262a",
    finish="fine black texture paint; white printing",
    detail=[
        "Stands between the front edges of the tray with a black gap of about 1 mm left, right and below.",
        "The top edge is a round fold; the two lower corners have small square cut-outs.",
    ],
    refs=[
        ("FRONT", "the whole front, straight on"),
        ("FRONT2", "the same, second picture"),
        ("B12", "front from the left"),
        ("M32", "front with its printing, vector drawing"),
        ("P22542", "sheet 0.048 in in the part name"),
    ],
    build=[
        "Flat plate, its face level with the front edges of the tray, top edge folded back with radius 1.8.",
        "Four holes: screw, 3.5 mm socket, two 1/4 in sockets.",
        "Cut the two lower corners.",
    ],
    unknown=["how the plate is fixed: only one screw shows at the left"],
)
P.place(
    "front_plate",
    "front_plate",
    FX,
    Y1 - 1.22,
    FZ,
    face="front",
    note="x, y, z = middle of its back; its face is level with the front edges of the case",
)
P.part(
    "panel_base",
    "Base panel (steel, carries the decor plates)",
    "plate",
    dict(w=W, d=D, h=pub(1.22, "P22543", "0.048 in in the part name")),
    dims=dict(corner_r=top(1.15, "upright corners", 0.2), visible_rim=cad(0.25, "seen round the decor plates")),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M32",
        tol=0.15,
        base="underside, 85.72 above the desk; x and y from the middle of the panel",
        xy=rel(rrect(0, 0, 254, 355.6, 1.15), CX, CY),
        holes=[rel(q, CX, CY) for q in holes(0, 400, 5.92)],
    ),
    material="steel 1.22 mm, electro-galvanised, painted",
    colour="#26262a",
    finish="fine black texture paint; seen as a line round the edge",
    detail=[
        "The lowest of three layers that show as fine lines on all four sides of the unit.",
        "The decor plates stop 0.25 mm inside its edge.",
    ],
    refs=[
        ("M31", "the layers seen from the front and the side"),
        ("M32", "outline and openings"),
        ("B15", "the layers of the panel at the left edge"),
        ("P22543", "sheet 0.048 in in the part name"),
    ],
    build=[
        "Rounded plate, 254 x 355.6.",
        "Same openings as the decor plates; the eight screw holes are 5.92, the heads fill them.",
    ],
    unknown=["its other holes lie hidden under the decor plates: taken the same"],
)
P.place("panel_base", "panel_base", CX, CY, cad(85.72, "underside"))
for id, n, nm, y0, y1 in (
    ("decor_upper", "22541", "Upper decor plate", 0.25, 192.91),
    ("decor_lower", "22575", "Lower decor plate", 193.17, 355.35),
):
    cy = (y0 + y1) / 2
    P.part(
        id,
        nm,
        "plate",
        dict(w=cad(253.5), d=cad(y1 - y0), h=pub(0.91, "P" + n, "0.036 in in the part name")),
        dims=dict(corner_r=d32(0.8, "as the film on it")),
        look=dict(type="plate"),
        profile=dict(
            kind="outline_xy",
            c="drw",
            src="M31",
            tol=0.15,
            base="underside, 86.94 above the desk; x and y from its own middle",
            xy=rel(rrect(0.25, y0, 253.75, y1, 0.8), 127.0, cy),
            holes=[rel(q, 127.0, cy) for q in holes(y0, y1)],
        ),
        material="steel 0.91 mm, electro-galvanised, painted",
        colour="#1d1d20",
        finish="black; only its edge shows",
        refs=[
            ("M31", "layers from the side"),
            ("M32", "openings"),
            ("B15", "edge of the plate at the left side"),
            ("P" + n, "sheet 0.036 in in the part name"),
        ],
        build=["Rounded plate.", "Cut all openings: keys, slots, knobs, lights and screws."],
    )
    P.place(id, id, 127.0, R2(cy), cad(86.94, "on the base panel"))
P.part(
    "overlay_cover",
    "Printed films on the decor plates (top cover, carries the printing)",
    "plate",
    dict(w=d32(252.98, "F1, F2"), d=d32(354.58, "both films with the gap"), h=cad(0.26, "film", 0.1)),
    dims=dict(
        corner_r=d32(0.8, "F1 .80, F2 .78"),
        gap_y0=T["F1"].y1,
        gap_y1=T["F2"].y0,
        rim=d32(0.51, "the film stops this far inside the panel edge"),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M32",
        tol=0.1,
        base="underside, 87.85 above the desk; x and y from the middle of the panel. Two films: xy is the upper one, also is the lower one",
        xy=rel(rrect(0.51, 0.51, 253.49, 192.66, 0.8), CX, CY),
        also=dict(xy=rel(rrect(0.51, 193.42, 253.49, 355.09, 0.78), CX, CY)),
    ),
    material="printed plastic film",
    colour="#333336",
    finish="matt, very fine grain; lighter fields and white, grey, green and orange printing on it",
    detail=[
        "These are two films, one on each decor plate: the gap y 192.66 to 193.42 between them is a dark line across the whole unit.",
        "The upper film reads a little lighter than the lower one: #333336 against #262627 on the straight photo.",
        "The lighter fields are print only, the surface runs on without a step.",
        "Openings follow the decor plates.",
    ],
    refs=[
        ("M32", "printing, fields and openings"),
        ("TOP", "colours and grain"),
        ("SFLAT", "the same, second picture"),
        ("B14", "grain and printing close up"),
        ("P22554", "the upper film on its own"),
        ("P22130-R", "the lower film on its own"),
    ],
    build=["Two thin films.", "Print the lighter fields first, then lines, dots and words.", "Cut every opening right through."],
    unknown=["film material"],
)
P.place("overlay_cover", "overlay_cover", CX, CY, cad(87.85, "on the decor plates"), note="x and y are the middle of the panel")

# ---- feet and screws -------------------------------------------------------------------------------------------------------
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=cad(12.7), h=FOOT),
    dims=dict(
        edge_r=front(1.6, "lower edge on the front photo; the CAD draws a half round of 3.18", 0.4),
        counterbore_dia=photo(6.4, "P17540", "spare part picture, scaled by the 12.7 mm outside", 0.5),
        hole_dia=photo(3.1, "P17540", "spare part picture", 0.5),
        counterbore_h=est(3.2, "depth is not readable on the picture", 1.2),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="M31",
        tol=0.4,
        base="the desk",
        rz=[
            [1.55, 3.2],
            [3.2, 3.2],
            [3.2, 0],
            [4.75, 0],
            [5.45, 0.16],
            [5.95, 0.55],
            [6.25, 1.05],
            [6.35, 1.6],
            [6.35, 6.35],
            [1.55, 6.35],
            [1.55, 3.2],
        ],
    ),
    material="rubber",
    colour="#141414",
    finish="matt black",
    detail=["A plain round rubber foot with a round recess for its screw."],
    refs=[
        ("M31", "two feet in the front view and two in the side view"),
        ("FRONT", "the two front feet"),
        ("B12", "feet under the test unit"),
        ("P17540", "the foot on its own"),
    ],
    build=["Turn the outline."],
)
for i, (x, y) in enumerate(((25.4, 25.4), (228.6, 25.4), (25.4, 332.74), (228.6, 332.74)), 1):
    P.place("foot", f"foot_{i}", cad(x, "front view"), cad(y, "side view"), 0)
CROSS = lambda s, w, z, h: [
    dict(box=[s, w, h], at=[0, 0, R2(z - h)], cut=True),
    dict(box=[w, s, h], at=[0, 0, R2(z - h)], cut=True),
]
P.part(
    "panel_screw",
    "Panel screw, M3 x 5 flat head",
    "screw",
    dict(dia=top(5.4, "head inside its dark ring", 0.2), h=pub(5.0, "P20259", "M3 x 5 mm in the part name")),
    dims=dict(
        opening_dia=d32(6.35, "hole in film and decor plate"),
        countersink_dia=d32(5.92, "second circle: hole in the base panel round the head"),
        thread_dia=pub(3.0, "P20259", "M3"),
        head_h=est(1.65, "usual flat head M3 (ISO 7046), undercut", 0.3),
        cross_w=d32(2.71, "cross as drawn; the photo gives 3.0", 0.3),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M32",
        tol=0.2,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.3, 0], [1.5, 0.3], [1.5, 3.6], [2.7, 4.8], [2.7, 5.0], [0, 5.0]])]
        + CROSS(2.9, 0.75, 5.0, 1.3),
    ),
    material="steel, black zinc",
    colour="#232325",
    finish="satin black metal, cross recess",
    detail=[
        "The head sits in a dark round hole 6.35 wide and stays under the printed face.",
        'The parts list has two screws for this place: M3 x 5 flat head (20259) and "small black, decor plate" (4734); both heads measure 5.3 to 5.5.',
    ],
    refs=[
        ("M32", "eight heads"),
        ("B13", "four of them close up"),
        ("TOP", "heads in their holes"),
        ("P20259", "SCREW M M3x5mm PFH UC BZ: flat head, undercut, black zinc"),
        ("P4734", "SCREW SMALL BLACK (DECOR PLATE)"),
    ],
    build=["Turn the screw, cut the cross.", "The head sits inside the 6.35 mm hole of the decor plate."],
)
SCREW_TOP = est(
    87.1,
    "the head stands on the base panel (top at 86.94); same stack as on the Sixty-One, where it was measured level with that panel",
    0.4,
)
for i, s in enumerate(SCREWS, 1):
    P.place("panel_screw", f"panel_screw_{i}", T[s].x, T[s].y, SCREW_TOP - 5.0, face="top", rot=(17 * i) % 90)

# ---- knobs -----------------------------------------------------------------------------------------------------------------
KW = "#eceeee"
BODY = [
    [0, 1.81],
    [6.0, 1.81],
    [5.76, 15.85],
    [5.71, 16.25],
    [5.59, 16.62],
    [5.4, 16.95],
    [5.16, 17.24],
    [4.86, 17.48],
    [4.53, 17.66],
    [4.15, 17.78],
    [3.75, 17.81],
    [0, 17.81],
]
NOSE = [[-4.6, 1.81], [-7.05, 1.81], [-6.95, 11.3], [-6.86, 11.75], [-6.62, 12.3], [-6.25, 12.9], [-5.8, 13.5], [-4.6, 13.7]]
P.part(
    "knob_main",
    "Knob, 12 mm, black soft touch, white line, 16 mm tall",
    "knob",
    dict(dia=cad(12.0, "body at its foot; the part name says 12 mm"), h=cad(17.81, "flat top; the line on it ends at 18.07")),
    dims=dict(
        opening_dia=d32(12.7, "hole in the panel"),
        underside=cad(1.81, "above the printed face"),
        top_dia=cad(11.52, "body where the round edge starts"),
        top_edge_r=cad(1.96, "round edge of the top"),
        nose_r_bottom=cad(7.05, "the pointer nose on the side, from the axis"),
        nose_r_top=cad(6.95),
        nose_top=cad(11.42, "above the panel, then it runs into the body"),
        nose_ends=cad(13.56),
        nose_w=top(2.6, "round front of the nose", 0.5),
        top_line_l=cad(2.69),
        top_line_w=cad(0.79),
        top_line_h=cad(0.25),
        top_line_from=cad(1.02, "from the axis"),
        side_line_w_bottom=front(1.0, "white line painted on the nose", 0.15),
        side_line_w_top=front(0.6, "white line painted on the nose", 0.15),
        side_line_top=front(11.4, "above the panel", 0.3),
    ),
    look=dict(
        type="knob",
        style="smooth soft cylinder with a small nose and two white lines",
        cap_color="#1a1a1d",
        body_color="#1a1a1d",
        line_color=KW,
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M31",
        tol=0.1,
        base="printed face; the pointer points to the rear at rotation 0",
        solids=[
            dict(rz=BODY),
            dict(pts=NOSE, d=2.6, turn=90, round=0.7),
            dict(pts=[[-7.0, 1.83], [-7.12, 1.83], [-7.02, 11.2], [-6.9, 11.4], [-6.8, 11.2]], d=0.85, turn=90, colour=KW),
            dict(box=[0.79, 2.69, 0.29], r=0.39, at=[0, -2.365, 17.78], colour=KW),
        ],
    ),
    material="ABS with a soft rubber-like skin",
    colour="#1a1a1d",
    finish="matt soft touch, smooth; it picks up dust easily",
    detail=[
        "A smooth cylinder that gets 0.5 mm narrower to the top, with a round upper edge.",
        "A small rounded nose on the side points to the setting and fades out at 13.6 mm; a white line is painted on it from the lower edge up to 11.4 mm, 1.0 mm wide below and 0.6 above. The drawing leaves this line out, every photo shows it.",
        "A second, raised white line lies on the flat top.",
        "It stands 1.8 mm over the panel: the bright nut of the pot shows under it.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=d32(300, "from the number 0 at 210 to 10 at 150 degrees", 6)),
    mount="push fit on the D shaft of the pot",
    refs=[
        ("M31", "front and side view with all heights"),
        ("B15", "five of them close up"),
        ("B18", "from the front"),
        ("FRONT", "side lines and noses, straight on"),
        ("TOP", "from above"),
        ("P22177", "KNOB RTY 12mm D BLK w/LINE SOFT 16mm TALL"),
    ],
    build=[
        "Turn the body.",
        "Set the nose and blend it into the body.",
        "Lay the two white lines.",
        "Rotate the whole knob round z.",
    ],
    unknown=["wall thickness inside"],
    maker_part="22177",
)
P.part(
    "knob_nut",
    "Nut and washer under each 12 mm knob",
    "other",
    dict(
        dia=pub(13.995, "P20191", "washer 0.551 in in the part name"), h=cad(1.74, "top of the nut above the printed face", 0.2)
    ),
    dims=dict(
        washer_h=pub(0.51, "P20191", "0.02 in in the part name"),
        washer_hole=pub(9.07, "P20191", "0.357 in in the part name"),
        nut_flats=cad(11.0, "nut 20673"),
        nut_corners=cad(11.55, "reduced corners"),
        nut_h=cad(1.23, "visible part", 0.2),
        nut_hole=pub(9.0, "P20673", "9 mm in the part name"),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M31",
        tol=0.2,
        base="printed face",
        solids=[
            dict(xy=circle(0, 0, 13.995, 48), holes=[circle(0, 0, 9.07, 30)], h=0.51, colour="#1c1c1f"),
            dict(
                xy=cuthex(11.0, 11.55),
                holes=[circle(0, 0, 9.0, 30)],
                h=1.23,
                at=[0, 0, 0.51],
                round=0.15,
                colour="#c3c8ca",
                metal=True,
            ),
            dict(cyl=[6.0, 1.3], at=[0, 0, 0], colour="#8d8f90", metal=True),
        ],
    ),
    material="nut nickel-plated, washer black",
    colour="#c3c8ca",
    finish="bright nickel nut, dull black washer",
    detail=[
        "The bright nut is the only shiny thing on the panel: it shows as a silver ring under every knob.",
        "The corners of the hexagon are nearly turned off.",
        "The washer is black and wider than the knob: a dark ring of 1 mm round it.",
    ],
    refs=[
        ("B15", "nut and washer close up"),
        ("B14", "nut close up"),
        ("M31", "heights"),
        ("P20673", "NUT HEX 9mm REDUCED CORNERS"),
        ("P20191", "WASHER FLAT 0.551 x 0.357 x 0.02in"),
    ],
    build=["Black flat ring, bright hexagon with cut corners on it."],
)
KN = [
    ("mic_level", "mic", "mic.level", "Mic level", "LEVEL", "n", 12),
    ("mic_tone", "mic", "mic.tone", "Mic tone", "MIC TONE", "f", 12),
    ("session_in", "session", "session.in_level", "Session in level", "SESSION IN", "n", 12),
    ("aux_level", "aux", "aux.level", "USB aux level", "LEVEL", "n", 13),
    ("aux_filter", "aux", "aux.filter", "USB aux filter", "FILTER", "f", 13),
    ("filter1", "deck 1", "deck1.filter", "Deck 1 filter", "FILTER", "f", 13),
    ("gain1", "deck 1", "deck1.gain", "Deck 1 gain", "GAIN", "n", 12),
    ("high1", "deck 1", "deck1.high", "Deck 1 high", "HIGH", "a", 12),
    ("mid1", "deck 1", "deck1.mid", "Deck 1 mid", "MID", "a", 12),
    ("low1", "deck 1", "deck1.low", "Deck 1 low", "LOW", "a", 12),
    ("gain2", "deck 2", "deck2.gain", "Deck 2 gain", "GAIN", "n", 12),
    ("high2", "deck 2", "deck2.high", "Deck 2 high", "HIGH", "a", 12),
    ("mid2", "deck 2", "deck2.mid", "Deck 2 mid", "MID", "a", 12),
    ("low2", "deck 2", "deck2.low", "Deck 2 low", "LOW", "a", 12),
    ("filter2", "deck 2", "deck2.filter", "Deck 2 filter", "FILTER", "f", 13),
    ("main", "mix", "mix.main", "Main level", "MAIN", "n", 14),
    ("booth", "mix", "mix.booth", "Booth level", "BOOTH", "n", 14),
    ("session_out", "mix", "mix.session_out", "Session out level", "SESSION OUT", "n", 14),
    ("pan", "phones", "phones.pan", "Phones pan, cue to main", "PAN", "p", 14),
    ("phones", "phones", "phones.level", "Phones level", "PHONES", "n", 14),
]
SCALE = dict(
    n=dict(numbers=["0", "2", "4", "6", "8", "10"], dots_between=True),
    f=dict(ends=["LOW", "HIGH"], dots=True),
    a=dict(arc="thin on the left, thick on the right"),
    p=dict(ends=["CUE", "MAIN"], dots=True),
)
for k, sec, id, nm, lab, sc, pg in KN:
    q = T[KNOB[k]]
    P.put("knob_main", id, (q.x, q.y), sec, nm, label=lab, scale=SCALE[sc], manual_ref=f"p.{pg}")
    P.place("knob_nut", id + ".nut", q.x, q.y, H, face="top", rot=(37 * len(id)) % 60, note="each nut stands at its own angle")


def LENS(k, e, n=10):
    R = (7.2**2 + (k - e) ** 2) / (2 * (k - e))
    dy = math.degrees(math.asin(7.2 / R))
    a = [
        [R2(-(R - k) + R * math.cos(math.radians(t))), R2(R * math.sin(math.radians(t)))]
        for t in [-dy + 2 * dy * i / n for i in range(n + 1)]
    ]
    return a + [[-x, -y] for x, y in a]


SKIN = [
    [0, 0.5],
    [6.84, 0.5],
    [7.42, 1.14],
    [7.29, 5.86],
    [7.18, 8.68],
    [7.09, 12.02],
    [6.97, 12.54],
    [6.33, 13.27],
    [5.75, 13.6],
    [3.4, 13.8],
    [0, 13.9],
]
SOURCE_STEPS = [(4.5, 5.1, 6.9, 5.2), (5.1, 5.9, 6.3, 3.9), (5.9, 7.0, 5.75, 3.2), (7.0, 8.6, 5.35, 2.7), (8.6, 14.2, 5.05, 2.4)]
P.part(
    "knob_source",
    "SOURCE knob, black, oval grip",
    "knob",
    dict(dia=cad(14.83, "base"), h=cad(13.9, "top of the grip")),
    dims=dict(
        opening_dia=d32(12.7, "hole in the panel"),
        base_starts=cad(0.5, "above the panel"),
        dia_at_8_7=cad(14.36),
        dia_at_12=cad(14.18),
        top_edge=[cad(12.02, "round edge starts"), cad(13.6, "round edge ends")],
        base_h=photo(4.5, "B15", "round base before the flanks are scooped", 0.8),
        grip_w=top(10.1, "oval grip across its middle", 0.5),
        grip_w_end=top(4.8, "oval grip at its ends", 0.8),
        groove_len=top(7.0, "pointer groove from the middle to the front edge", 0.4),
        groove_w=top(1.0, "pointer groove", 0.2),
        groove_deep=est(0.5, "read from its shadow", 0.25),
    ),
    look=dict(
        type="rotary_switch", style="oval grip with a groove as pointer", cap_color="#141416", body_color="#141416", positions=4
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M31",
        tol=0.3,
        base="printed face; the groove points to the rear at rotation 0",
        solids=[dict(rz=[[0, 0.5], [6.84, 0.5], [7.42, 1.14], [7.32, 4.5], [0, 4.5]])]
        + [dict(xy=LENS(k, e), h=R2(b - a), at=[0, 0, a], within=dict(rz=SKIN)) for a, b, k, e in SOURCE_STEPS]
        + [dict(box=[1.0, 7.6, 3.0], at=[0, -3.8, 13.35], cut=True)],
    ),
    material="ABS",
    colour="#141416",
    finish="satin black, a little shine",
    detail=[
        "Round base, oval grip across it: the flanks are scooped down to the base left and right, both ends of the grip run on straight into the base.",
        "The top is a gentle dome.",
        "The pointer is a groove from the middle to the front edge, not a white line.",
        "The colour drawing p.32 shows an older knurled knob with a white line here (22924): no photo shows it, do not copy it.",
    ],
    motion=dict(kind="rotate", axis="z", steps_deg=[-45, -15, 15, 45], note="four positions, switch 19910 1P4P"),
    mount="push fit on the 15 mm shaft of the rotary switch",
    refs=[
        ("B15", "close up from the side"),
        ("TOP", "both from above"),
        ("M31", "side view with heights"),
        ("REAR", "both from behind"),
        ("P19563", "the knob on its own"),
        ("P19910", "the four-position switch under it"),
    ],
    build=[
        "Turn the base.",
        "Pull the oval up in steps or loft it, cut it with the dome outline, blend the flanks into the base.",
        "Cut the groove from the middle to the front edge.",
    ],
    unknown=["height of the knurled knob 22924"],
    maker_part="19563",
)
for n, s, a in ((1, "F203", "USB A"), (2, "F201", "USB A")):
    P.put(
        "knob_source",
        f"deck{n}.source",
        (T[s].x, T[s].y),
        f"deck {n}",
        f"Deck {n} source, 4 positions",
        label="SOURCE",
        positions=["USB A", "PH/CD", "AUX", "USB B"],
        rot_deg=-45,
        manual_ref="p.12",
    )
GRIP = [[0, 0.5], [5.24, 0.5], [5.715, 1.14], [5.4, 4.66], [5.36, 5.33], [5.19, 15.12], [4.49, 15.57], [3.46, 16.2], [0, 16.2]]
RIB = [[4.6, 5.2], [5.36, 5.2], [5.62, 6.4], [5.5, 14.6], [5.36, 15.25], [4.9, 15.5], [4.4, 15.5]]
P.part(
    "encoder",
    "Encoder knob, 11 mm, black soft grip, dark blue grey cap",
    "encoder",
    dict(dia=cad(11.43, "foot"), h=cad(16.84, "middle of the cap")),
    dims=dict(
        opening_dia=d32(9.02, "hole in the panel"),
        base_starts=cad(0.5, "above the panel"),
        dia_at_5=cad(10.72),
        dia_at_15=cad(10.38),
        ribs=cad(16, "slim ribs round the grip", 0),
        rib_z=[cad(4.97), cad(15.57)],
        rib_w=cad(0.8, "widest place", 0.2),
        rib_out=photo(0.25, "B14", "over the grip", 0.12),
        cap_dia=cad(6.35, "blue grey disc"),
        cap_edge=cad(16.24, "height of its rim"),
    ),
    look=dict(
        type="encoder", style="ribbed soft grip with a dark blue grey cap", cap_color="#39404a", body_color="#17171a", ribs=16
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M31",
        tol=0.12,
        base="printed face",
        solids=[dict(rz=GRIP)]
        + [dict(pts=RIB, d=0.8, turn=R2(22.5 * i), round=0.2) for i in range(16)]
        + [dict(rz=[[0, 16.0], [3.17, 16.0], [3.17, 16.24], [2.4, 16.52], [1.3, 16.76], [0, 16.84]], colour="#39404a")],
    ),
    material="ABS core with a soft rubber-like grip",
    colour="#17171a",
    finish="grip matt soft-touch black, cap satin blue grey",
    detail=[
        "Same family as the knobs of the Sixty-One, but its core shows only as the cap on top: no pointer, no coloured skirt.",
        "16 slim ribs start in small tips under the top edge and fade out above the smooth foot.",
        "A hair-thin dark groove runs round the cap.",
        "Turns without end and can be pressed.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        endless=True,
        detents=pub(20, "P18569", "20 positions in the part name"),
        press_mm=est(0.5, "usual for such an encoder", 0.3),
    ),
    mount="push fit on the D shaft of encoder 18569",
    refs=[
        ("B14", "six of them close up"),
        ("B15", "from the side"),
        ("M31", "outline and ribs"),
        ("TOP", "from above"),
        ("P20163", "the knob on its own"),
        ("P18569", "the encoder under it"),
    ],
    build=[
        "Turn the grip, set 16 ribs at 22.5 degrees.",
        "Lay the gently domed cap in the top.",
        "Presses down by about half a millimetre.",
    ],
    maker_part="20163",
)
for s, d, id, nm, lab, sub, pg in (
    ("F243", 1, "fx", "effect encoder", "FX", "BEATS", 15),
    ("F241", 1, "loop", "loop encoder", "LOOP", None, 15),
    ("F242", 1, "library", "library encoder", "LIBRARY", "BACK", 16),
    ("F240", 2, "fx", "effect encoder", "FX", "BEATS", 15),
    ("F238", 2, "loop", "loop encoder", "LOOP", None, 15),
    ("F239", 2, "library", "library encoder", "LIBRARY", "BACK", 16),
):
    P.put(
        "encoder", f"deck{d}.{id}", (T[s].x, T[s].y), f"deck {d}", f"Deck {d} {nm}", label=lab, sublabel=sub, manual_ref=f"p.{pg}"
    )

# ---- joysticks and their lights --------------------------------------------------------------------------------------------
P.part(
    "joystick",
    "Joystick cap (censor, slip, instant double, transform)",
    "other",
    dict(dia=cad(7.38, "widest place, h 12.8", 0.1), h=cad(14.04, "top edge", 0.1)),
    dims=dict(
        opening_dia=d32(9.525, "hole in the panel"),
        waist_dia=cad(4.96, "just over the panel", 0.1),
        widest_h=cad(12.81, "", 0.1),
        dish_deep=est(0.5, "gently hollow top, read from its shade", 0.3),
        below_panel=est(4.0, "goes down through the foam washer", 1.5),
    ),
    look=dict(type="joystick", cap_color="#17181a"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="M31",
        tol=0.1,
        base="printed face",
        rz=[
            [0, -4],
            [2.5, -4],
            [2.5, 0],
            [2.48, 3.16],
            [2.57, 3.94],
            [2.66, 5.03],
            [2.81, 6.66],
            [2.99, 8.29],
            [3.23, 9.94],
            [3.49, 11.59],
            [3.69, 12.81],
            [3.61, 13.17],
            [3.31, 13.76],
            [3.12, 13.96],
            [2.86, 14.04],
            [2.5, 13.95],
            [1.3, 13.6],
            [0, 13.5],
        ],
    ),
    material="ABS",
    colour="#17181a",
    finish="satin black, the top edge a little brighter",
    detail=[
        "Slim waist, opens upward to a round head with a hollow top.",
        "It stands in a hole with coarse black foam.",
        "The stick can be pushed four ways and pressed.",
    ],
    motion=dict(
        kind="tilt",
        max_deg=est(12, "usual for this type of switch, limited by the hole", 4),
        returns=True,
        press_mm=est(0.5, "usual", 0.3),
    ),
    mount="push fit on the stick of the encoder and switch 15527",
    refs=[
        ("B14", "both close up"),
        ("M31", "outline"),
        ("B15", "from the side"),
        ("TOP", "from above"),
        ("P19637", "the cap on its own"),
        ("P15527", "the joystick switch under it"),
    ],
    build=["Turn the outline.", "Tilts round a point below the panel."],
    maker_part="19637",
)
P.part(
    "foam_washer",
    "Foam washer under the joystick",
    "other",
    dict(dia=pub(25.4, "P8957", "1 in outside in the part name"), h=est(3.0, "thickness is not in the name", 1.5)),
    dims=dict(hole_dia=pub(3.81, "P8957", "0.15 in inside in the part name")),
    look=dict(type="label"),
    profile=dict(
        kind="revolve",
        c="pub",
        src="P8957",
        tol=0.5,
        base="its underside",
        rz=[[2.5, 0], [12.7, 0], [12.7, 3.0], [2.5, 3.0], [2.5, 0]],
    ),
    material="open-cell foam",
    colour="#1c1c1d",
    finish="coarse black foam with small sparkling pores",
    detail=[
        "Closes the 9.5 mm hole round the joystick from below; seen as black foam in the hole.",
        "Its hole is 3.81 mm; the joystick opens it to 5.",
    ],
    refs=[("P8957", "WASHER FOAM 0.15in ID - 1in OD"), ("B14", "foam seen in the hole round the joystick")],
    build=["Flat ring under the base panel, the joystick goes through it."],
)
P.part(
    "transform_lamp",
    "TRANSFORM light: clear dome",
    "lens",
    dict(dia=cad(2.94, "dome", 0.1), h=cad(1.2, "top of the dome", 0.2)),
    dims=dict(opening_dia=d32(4.293, "hole in the panel")),
    look=dict(type="lamp", style="clear dome in a round hole"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="M31",
        tol=0.15,
        base="printed face; the pipe goes on below it",
        rz=[[0, -2.4], [1.47, -2.4], [1.47, 0], [1.38, 0.45], [1.12, 0.82], [0.7, 1.08], [0, 1.2]],
    ),
    light=dict(colour="#2fe01e"),
    material="clear plastic light pipe",
    colour="#8b8d90",
    finish="clear, bright spots of light in it; looks grey when it is off",
    detail=["A small clear dome in a dark hole; it looks like a water drop."],
    refs=[
        ("B14", "both close up"),
        ("B16", "one close up"),
        ("SFLAT", "lit green"),
        ("M31", "height"),
        ("P22151", "LITEPIPE LED DOME 3x5mm CLEAR 1 POS SNAP IN"),
    ],
    build=["Clear dome on a short rod in the middle of the hole."],
    maker_part="22151",
)
for n, s, l in ((1, "F237", "F222"), (2, "F236", "F221")):
    P.put(
        "joystick",
        f"deck{n}.joystick",
        (T[s].x, T[s].y),
        f"deck {n}",
        f"Deck {n} joystick",
        label="TRANSFORM",
        sublabel="CENSOR, SLIP, INT, DBL",
        manual_ref="p.16",
    )
    P.place(
        "foam_washer",
        f"foam_washer_{n}",
        T[s].x,
        T[s].y,
        est(82.7, "pressed against the underside of the base panel at 85.72", 0.8),
    )
    P.put(
        "transform_lamp",
        f"deck{n}.transform_light",
        (T[l].x, T[l].y),
        f"deck {n}",
        f"Deck {n} transform light",
        light="#2fe01e",
        manual_ref="p.16",
    )

# ---- keys ------------------------------------------------------------------------------------------------------------------
KEYC = "#8e9ba8"
P.part(
    "key_square",
    "Lit square key: translucent silicone with a black printed square",
    "pad",
    dict(w=cad(11.49, "foot of the key"), d=cad(11.49, "foot of the key"), h=cad(2.31, "flat top")),
    dims=dict(
        opening_w=d32(12.446),
        opening_d=d32(12.446),
        opening_corner_r=d32(1.75),
        w_at_1_6=cad(11.38),
        edge_r=cad(0.8, "upper edge"),
        flat_top_w=cad(9.75),
        print_w=d32(9.906, "black square"),
        print_r=d32(0.95, "corners of the black square", 0.2),
        corner_r=top(1.35, "upright corners", 0.3),
        pitch=d32(18.288, "pad to pad"),
        pitch_middle=d32(19.81, "over the middle of the unit"),
    ),
    look=dict(type="performance_pad", style="black square on a translucent key", cap_color="#1f1f22"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M31",
        tol=0.15,
        base="printed face; the key goes on below it",
        solids=[
            dict(
                inset=[[0, -2.4], [0, 0], [0.055, 1.51], [0.12, 1.8], [0.3, 2.07], [0.55, 2.24], [0.87, 2.31]],
                w=11.49,
                d=11.49,
                r=1.35,
            ),
            dict(box=[9.906, 9.906, 0.03], r=0.95, at=[0, 0, 2.31], colour="#1f1f22"),
        ],
    ),
    light=dict(colour="by key, see the control"),
    material="silicone, one sheet for all ten keys",
    colour=KEYC,
    finish="satin; the black print a little glossy",
    detail=[
        "Only the edge round the black square lets light through: a lit key is a glowing frame, about 0.8 mm wide from above.",
        "Not lit the edge looks blue grey.",
        "The print sits a few tenths off the middle on the real unit, each key differently.",
        "The black nylon frame between key and panel shows as a dark gap of 0.5 mm.",
    ],
    motion=dict(kind="press", travel_mm=est(1.0, "usual for a silicone key", 0.4)),
    mount="silicone sheet 22549 on the circuit board, held by the frame 22467",
    refs=[
        ("B14", "all ten close up, not lit"),
        ("B16", "two of them from above"),
        ("TOP", "all ten lit"),
        ("HERO", "the same, second picture"),
        ("M31", "outline from the side"),
        ("P22549", "the silicone sheet"),
        ("P22467", "the frame round the keys"),
    ],
    build=[
        "Rounded box with the round upper edge, black square on it.",
        "Light it from inside: only the sides and the edge glow.",
    ],
    maker_part="22549",
)
P.part(
    "key_frame",
    "Black nylon frame round a square key",
    "bezel",
    dict(
        w=d32(12.4, "fills the opening of 12.446", 0.2),
        d=d32(12.4, "fills the opening of 12.446", 0.2),
        h=est(2.2, "thickness is not visible", 1.2),
    ),
    dims=dict(
        hole_w=est(11.7, "leaves the key free", 0.3),
        top_below_panel=est(1.4, "its upper edge lies in the depth of the opening", 0.8),
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        c="est",
        src="P22467",
        tol=0.8,
        base="its underside",
        solids=[dict(xy=rrect(-6.2, -6.2, 6.2, 6.2, 1.7), holes=[rrect(-5.85, -5.85, 5.85, 5.85, 1.45)], h=2.2)],
    ),
    material="nylon",
    colour="#0c0c0d",
    finish="matt black",
    detail=["All ten frames are one moulded part with ribs and five pins (22467).", "Only seen as the dark gap round the keys."],
    refs=[("P22467", "BEZEL TTM57mkII NYLON BLK (5pin w-RIBS improved)"), ("B14", "dark gap round the keys")],
    build=["Thin black ring in the opening, lower than the panel."],
    unknown=["no picture of the part on its own was found"],
    maker_part="22467",
)
LIT = {
    "F251": "#ff2a1f",
    "F252": None,
    "F253": "#d42a2a",
    "F254": "#ff8a1f",
    "F255": "#ffe23a",
    "F256": "#46e03a",
    "F257": "#38e6ff",
    "F258": "#2f58ff",
    "F259": "#8c38ff",
    "F260": "#ff38c8",
}
KEYNAMES = [
    ("F251", "keys", "keys.cues_samples", "CUES / SAMPLES mode", "CUES", "SAMPLES"),
    ("F252", "keys", "keys.shift", "SHIFT", "SHIFT", None),
] + [
    (
        f"F{253 + i}",
        f"deck {1 if i < 4 else 2}",
        f"deck{1 if i < 4 else 2}.cue_{i % 4 + 1}",
        f"Deck {1 if i < 4 else 2} cue {i % 4 + 1} / sample",
        str(i % 4 + 1),
        "BANK" if i in (0, 7) else "SAMPLES",
    )
    for i in range(8)
]
for s, sec, id, nm, lab, sub in KEYNAMES:
    P.put(
        "key_square",
        id,
        (T[s].x, T[s].y),
        sec,
        nm,
        label=lab,
        sublabel=sub,
        light=LIT[s],
        light_src="TOP" if LIT[s] else None,
        manual_ref="p.16, p.17",
    )
    P.place("key_frame", id + ".frame", T[s].x, T[s].y, est(84.5, "in the opening of the panel", 0.8))
P.part(
    "key_round",
    "Round key with a lit ring",
    "button",
    dict(dia=cad(8.8, "key", 0.1), h=cad(3.91, "flat top")),
    dims=dict(
        opening_dia=d32(10.16, "hole in the panel"),
        ring_outer=d32(6.30, "thin ring that lights up"),
        ring_inner=d32(4.89, "inner edge of the ring"),
        edge=photo(0.4, "B14", "narrow bevel round the top", 0.15),
        foot_dia=photo(9.2, "B14", "the key gets a little wider to the panel", 0.3),
    ),
    look=dict(type="button", style="black round key with a thin ring", cap_color="#1f1f22"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M31",
        tol=0.15,
        base="printed face; the key goes on below it",
        solids=[
            dict(rz=[[0, -2.4], [4.5, -2.4], [4.5, 0], [4.4, 3.5], [4.15, 3.86], [3.95, 3.91], [0, 3.91]]),
            dict(rz=[[2.445, 3.9], [3.15, 3.9], [3.15, 3.93], [2.445, 3.93], [2.445, 3.9]], colour="#4a4c50"),
        ],
    ),
    light=dict(colour="#2ee04a"),
    material="black plastic cap, the ring lets the light through",
    colour="#1f1f22",
    finish="satin black; the ring looks dark grey when it is not lit",
    detail=[
        "A thin ring in the top lights up green (the switch 22152 carries a green light).",
        "The cap has a fine bevel at its edge and gets a little wider to the panel.",
    ],
    motion=dict(kind="press", travel_mm=est(0.8, "usual for this switch", 0.4)),
    refs=[
        ("B14", "twelve of them close up, not lit"),
        ("B16", "two of them from above"),
        ("B13", "the four in the lower part"),
        ("TOP", "FlexFX, SPLIT CUEING and CUE lit green"),
        ("M32", "ring sizes"),
        ("M31", "heights"),
        ("P22152", "the switch with its green light"),
    ],
    build=["Turn the cap.", "Lay the thin ring in the top; when lit it glows green."],
    maker_part="22152",
)
for s, sec, id, nm, lab, pg in (
    ("F210", "deck 1", "deck1.flexfx", "Deck 1 to FlexFX", "FlexFX", 13),
    ("F209", "deck 1", "deck1.fx_on", "Deck 1 effect on", "ON", 15),
    ("F208", "deck 1", "deck1.roll", "Deck 1 loop roll", "ROLL", 15),
    ("F214", "deck 2", "deck2.flexfx", "Deck 2 to FlexFX", "FlexFX", 13),
    ("F213", "deck 2", "deck2.fx_on", "Deck 2 effect on", "ON", 15),
    ("F211", "deck 2", "deck2.roll", "Deck 2 loop roll", "ROLL", 15),
    ("F217", "deck 1", "deck1.kill_high", "Deck 1 kill high", None, 12),
    ("F216", "deck 1", "deck1.kill_mid", "Deck 1 kill mid", None, 12),
    ("F215", "deck 1", "deck1.kill_low", "Deck 1 kill low", None, 12),
    ("F220", "deck 2", "deck2.kill_high", "Deck 2 kill high", None, 12),
    ("F219", "deck 2", "deck2.kill_mid", "Deck 2 kill mid", None, 12),
    ("F218", "deck 2", "deck2.kill_low", "Deck 2 kill low", None, 12),
    ("F212", "phones", "phones.split_cueing", "Split cueing", "SPLIT CUEING", 14),
    ("F235", "phones", "cue.aux", "Cue USB aux", "CUE AUX", 13),
    ("F234", "faders", "fader.channel_swap", "Channel swap", "CHANNEL SWAP", 14),
    ("F233", "faders", "fader.reverse_1", "Reverse deck 1 fader", "REVERSE", 14),
    ("F232", "faders", "fader.reverse_x", "Reverse crossfader", "REVERSE", 14),
    ("F231", "faders", "fader.reverse_2", "Reverse deck 2 fader", "REVERSE", 14),
):
    P.put(
        "key_round",
        id,
        (T[s].x, T[s].y),
        sec,
        nm,
        label=lab,
        icon="skull" if "kill" in id else None,
        light="#2ee04a",
        light_src="TOP",
        manual_ref=f"p.{pg}",
    )

# ---- faders and small sliders ----------------------------------------------------------------------------------------------
WIDE = [
    [-11.05, 1.88],
    [11.05, 1.88],
    [10.35, 13.9],
    [10.1, 14.9],
    [9.6, 15.55],
    [8.77, 15.88],
    [-8.77, 15.88],
    [-9.6, 15.55],
    [-10.1, 14.9],
    [-10.35, 13.9],
]
NH = [
    [5.91, 1.88],
    [5.6, 3.1],
    [5.3, 4.7],
    [4.85, 7.8],
    [4.42, 10.8],
    [4.12, 12.8],
    [3.9, 14.0],
    [3.45, 15.0],
    [2.95, 15.6],
    [2.3, 15.88],
]
NARROW = [[-a, b] for a, b in NH[::-1]] + NH
NARROW = [[-a, b] for a, b in NARROW]
P.part(
    "fader_cap",
    "Fader cap (two channel faders and the crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=cad(22.1, "base length"),
            d=cad(11.82, "base width"),
            h=cad(15.88, "top of the cap"),
            color="#17191b",
            finish="satin",
            line=True,
            line_color="#eef0f0",
        )
    ),
    dims=dict(
        base_above_panel=cad(1.88, "lower edge"),
        length_at_14=cad(20.7),
        top_flat_l=cad(17.54, "flat of the top along the line"),
        top_flat_w=cad(4.6, "flat of the top across the line"),
        edge_r=cad(2.0, "round upper edge at both ends", 0.3),
        top_line_l=d32(14.84, "white line on top, round ends"),
        top_line_w=cad(0.7, "as drawn", 0.2),
        top_line_w_photo=photo(1.1, "B13", "the line looks wider on the real cap", 0.3),
        end_line_w=cad(1.4, "white line down both narrow ends"),
        end_line_top=cad(11.01, "it stops here, 4.9 mm under the top"),
        blade_w=photo(7.5, "P20641-A", "metal blade under the cap, read on the Sixty-One", 1.0),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M31",
        tol=0.2,
        base="printed face; long side along x, the slot runs along y",
        solids=[
            dict(pts=WIDE, d=14, within=[dict(pts=NARROW, d=26, turn=90), dict(box=[22.1, 11.82, 20], r=1.6)], round=0.35),
            dict(box=[14.84, 1.1, 0.1], r=0.5, at=[0, 0, 15.81], colour="#eef0f0"),
        ]
        + [
            dict(
                pts=[[R2(s * a), b] for a, b in ((11.1, 1.93), (10.58, 11.0), (10.2, 11.0), (10.6, 1.93))],
                d=1.4,
                colour="#eef0f0",
            )
            for s in (1, -1)
        ]
        + [dict(box=[1.3, 1.55, 9.0], at=[0, s * 2.975, -6.7], colour="#9b9c98", metal=True) for s in (1, -1)],
    ),
    material="ABS",
    colour="#17191b",
    finish="satin black, white printed lines",
    detail=[
        "A long saddle: both long sides fall away steeply, the top edges are round.",
        "White line with round ends along the top; a second white line runs down the middle of both narrow ends from h 11.0 to the lower edge.",
        "It rides 1.9 mm above the panel on a metal blade that comes out of the slot.",
    ],
    motion=dict(
        kind="slide",
        axis="along the slot",
        travel_mm=est(45, "usual for this fader; the slot is 52.3 mm and the blade 7.5 mm long", 1.5),
    ),
    mount="pushed on the blade of the fader carrier",
    refs=[
        ("B13", "all three close up"),
        ("M31", "front and side outline"),
        ("FRONT", "crossfader cap from the front"),
        ("TOP", "from above"),
        ("P20930", "the cap on its own"),
        ("P20641-A", "the magnetic fader under it"),
    ],
    build=[
        "Take the body that the wide outline (x) and the narrow outline (y) share, round the upright edges.",
        "Lay the white line on the top and one on both narrow ends.",
        "Two legs of the blade go down into the slot.",
        "Turn it by 90 degrees for the crossfader.",
    ],
    maker_part="20930",
)
LINES = dict(ticks=11, major_every=10, color="#c9cbcb")
for n, s, x0, x1 in ((1, "F249", 59.4, 84.8), (2, "F250", 169.2, 194.6)):
    P.put(
        "fader_cap",
        f"fader.deck{n}",
        (T[s].x, d32(263.9, "as drawn, any place in the slot is right", 1.0)),
        "faders",
        f"Deck {n} fader",
        slot=dict(x=T[s].x, y0=T[s].y0, y1=T[s].y1, w=T[s].w, r=2.03),
        manual_ref="p.14",
    )
P.put(
    "fader_cap",
    "fader.crossfader",
    (d32(127.0, "as drawn, any place in the slot is right", 1.0), T["F248"].y),
    "faders",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=T["F248"].y, x0=T["F248"].x0, x1=T["F248"].x1, w=T["F248"].h, r=2.03),
    manual_ref="p.14",
)
CW2 = [
    [-5.94, 1.61],
    [5.94, 1.61],
    [4.32, 13.9],
    [4.0, 14.8],
    [3.3, 15.45],
    [2.31, 15.65],
    [-2.31, 15.65],
    [-3.3, 15.45],
    [-4.0, 14.8],
    [-4.32, 13.9],
]
CD2 = [
    [-5.03, 1.61],
    [5.03, 1.61],
    [4.39, 13.82],
    [4.15, 14.8],
    [3.75, 15.4],
    [3.3, 15.65],
    [-3.3, 15.65],
    [-3.75, 15.4],
    [-4.15, 14.8],
    [-4.39, 13.82],
]
P.part(
    "cue_cap",
    "Small fader cap (CUE)",
    "fader_cap",
    dict(
        cap=dict(
            w=d32(10.2, "along the slot", 0.3),
            d=d32(12.7, "across the slot", 0.3),
            h=cad(15.65, "top of the cap"),
            color="#17191b",
            finish="satin",
            line=True,
            line_color="#eef0f0",
        )
    ),
    dims=dict(
        base_above_panel=cad(1.61, "lower edge"),
        wide_base=cad(11.88),
        wide_at_14=cad(8.64),
        narrow_base=cad(10.06),
        narrow_at_14=cad(8.78),
        top_flat=[cad(4.62), cad(6.6)],
        line_w=cad(1.39, "white line down both sides", 0.2),
        line_top=cad(11.2, "it stops here"),
        top_line_l=d32(5.5, "white line on top"),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M31",
        tol=0.3,
        base="printed face; the slot runs along x",
        solids=[
            dict(pts=CD2, d=14, within=[dict(pts=CW2, d=26, turn=90), dict(box=[10.06, 11.88, 20], r=1.8)], round=0.35),
            dict(box=[1.0, 5.5, 0.1], r=0.45, at=[0, 0, 15.58], colour="#eef0f0"),
        ]
        + [
            dict(
                pts=[[R2(s * a), b] for a, b in ((6.0, 1.66), (4.74, 11.2), (4.3, 11.2), (5.4, 1.66))],
                d=1.3,
                turn=90,
                colour="#eef0f0",
            )
            for s in (1, -1)
        ]
        + [dict(box=[4.0, 1.2, 8.0], at=[0, 0, -6.0], colour="#111113")],
    ),
    material="ABS",
    colour="#17191b",
    finish="satin black, white printed lines",
    detail=["A stubby four-sided cap that gets narrower to the top.", "White line on top and down the front and the rear side."],
    motion=dict(
        kind="slide",
        axis="along the slot, left and right",
        travel_mm=pub(20, "P22511", "20 mm in the part name"),
        detent="middle",
    ),
    mount="pushed on the 4 x 15 mm lever of the slide pot 22511",
    refs=[
        ("B16", "close up"),
        ("M31", "front and side outline"),
        ("M32", "from above"),
        ("TOP", "from above"),
        ("P12773", "the cap on its own"),
        ("P22511", "POT 20kB SLD DUAL 20mm 4x15 VERT CtrD"),
    ],
    build=["Take the body that both outlines share.", "Lay the three white lines."],
    maker_part="12773",
)
q = T[CUE]
P.put(
    "cue_cap",
    "phones.cue",
    (d32(228.6, "middle, where the slider has its detent", 0.3), q.y),
    "phones",
    "Cue deck 1 or deck 2",
    label="CUE",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=q.y, x0=q.x0, x1=q.x1, w=q.h, r=2.1),
    manual_ref="p.14",
)
P.part(
    "slot_plate",
    "Bright metal plate of the CUE slide pot, seen in the slot",
    "other",
    dict(w=est(33.0, "only its middle is seen", 5), d=est(9.0, "only its middle is seen", 3), h=est(0.8, "sheet", 0.4)),
    dims=dict(
        slot_w=photo(24.0, "B16", "its own slot, seen through the panel slot", 1.0),
        slot_d=photo(2.2, "B16", "its own slot", 0.5),
        below_panel=est(3.0, "read from the shade", 1.5),
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B16",
        tol=1.0,
        base="its underside",
        solids=[
            dict(xy=rrect(-16.5, -4.5, 16.5, 4.5, 0.5), holes=[rrect(-12.0, -1.1, 12.0, 1.1, 1.0)], h=0.8, metal=True),
            dict(box=[33, 9, 0.3], at=[0, 0, -4], colour="#1a0d08"),
        ],
    ),
    material="nickel-plated steel",
    colour="#b9bcbd",
    finish="bright",
    detail=["The slot of the CUE slider shows a bright metal rim inside; the three CONTOUR slots are black inside."],
    refs=[
        ("B16", "bright rim in the slot"),
        ("P22511", "the slide pot in the parts list"),
        ("P19595", "the sister pot: its metal frame"),
    ],
    build=["Flat bright plate with a slot, 3 mm below the panel."],
    unknown=["size outside the slot"],
)
P.place("slot_plate", "phones.cue.plate", q.x, q.y, est(84.3, "below the slot", 1.5))
P.part(
    "slider_lever",
    "CONTOUR slider lever (no cap)",
    "lever",
    dict(
        cap=dict(
            w=cad(5.0, "along the slot"),
            d=photo(2.6, "B13", "across the slot", 0.5),
            h=cad(1.61, "top of the lever", 0.2),
            color="#17181a",
            finish="satin",
        )
    ),
    dims=dict(
        notch_w=cad(1.0, "notch in the middle", 0.2),
        notch_deep=cad(1.0, "from the top", 0.2),
        carriage_l=photo(9.0, "B13", "ribbed black carriage under the lever, deep in the slot", 1.5),
        travel=pub(20, "P19595", "20 mm in the part name"),
    ),
    look=dict(type="channel_fader", cap_color="#17181a"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M31",
        tol=0.3,
        base="printed face; along the slot is x",
        solids=[
            dict(
                pts=[
                    [-2.5, -6],
                    [2.5, -6],
                    [2.5, 1.45],
                    [2.35, 1.61],
                    [0.5, 1.61],
                    [0.5, 0.61],
                    [-0.5, 0.61],
                    [-0.5, 1.61],
                    [-2.35, 1.61],
                    [-2.5, 1.45],
                ],
                d=2.6,
            ),
            dict(box=[9.0, 3.4, 1.0], at=[0, 0, -4.0]),
        ]
        + [dict(box=[0.5, 3.4, 0.5], at=[x, 0, -3.0]) for x in (-4.1, -3.2, 3.2, 4.1)],
    ),
    material="plastic lever of the slide pot",
    colour="#17181a",
    finish="satin black",
    detail=[
        "The bare lever of a 20 mm slide pot stands in the slot and ends 1.6 mm over the panel; there is no cap, a finger tip or a pen moves it.",
        "A small notch in the middle.",
    ],
    motion=dict(kind="slide", axis="along the slot, left and right", travel_mm=pub(20, "P19595", "20 mm in the part name")),
    refs=[
        ("B13", "all three close up"),
        ("M31", "height and width"),
        ("TOP", "from above"),
        ("P19595", "the slide pot: POT 20kB SLD DUAL 20mm 5x5 VERT"),
    ],
    build=["Notched block in the slot, black inside.", "The slot is 27.43 x 4.06 with round ends."],
    maker_part="19595",
)
for s, id, nm, lab, x in (
    ("F246", "fader.contour_1", "Deck 1 contour", "DECK 1", 66.04),
    ("F245", "fader.contour_x", "Crossfader contour", "CROSSFADE", 127.0),
    ("F244", "fader.contour_2", "Deck 2 contour", "DECK 2", 187.96),
):
    P.put(
        "slider_lever",
        id,
        (T[s].x, T[s].y),
        "faders",
        nm,
        label=lab,
        orientation="horizontal",
        slot=dict(y=T[s].y, x0=T[s].x0, x1=T[s].x1, w=T[s].h, r=1.93),
        manual_ref="p.14",
    )

# ---- level lights ----------------------------------------------------------------------------------------------------------
LEDZ = photo(0.4, "B15", "flat top of the light above the printed face", 0.3)
P.part(
    "led_lens",
    "Level light: 3 mm clear light pipe with a flat top",
    "lens",
    dict(dia=cad(3.05, "light; the part name says 3 mm"), h=LEDZ),
    dims=dict(
        opening_dia=d32(4.29, "hole in the panel"),
        drawn_h=cad(0.11, "the CAD has it almost level with the panel"),
        holder_below=est(2.6, "the black bar that holds the pipes touches the panel from below", 0.6),
        per_strip=pub(8, "P19939", "8 positions on one strip"),
        strip_pitch=d32(5.08, "from light to light"),
    ),
    look=dict(type="led", style="clear round light in a black ring"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B15",
        tol=0.3,
        base="printed face",
        solids=[
            dict(cyl=[4.9, 1.5], at=[0, 0, -4.1], colour="#0b0b0c"),
            dict(cyl=[3.05, R2(2.6 + float(LEDZ))], at=[0, 0, -2.6], bevel=0.12, colour="#4e5052"),
        ],
    ),
    light=dict(colour="see the meter"),
    material="clear acrylic in a black holder",
    colour="#4e5052",
    finish="clear, looks dark grey when it is off",
    detail=[
        "Eight of them are one moulded strip behind the panel: 8 pipes in a black bar.",
        "Each stands in a 4.29 mm hole with a dark ring of 0.6 mm round it; its flat top ends about level with the panel.",
    ],
    refs=[
        ("B15", "fifteen of them close up, off"),
        ("TOP", "all forty, off"),
        ("M32", "holes 4.29"),
        ("M31", "height in the side view"),
        ("P19939", "LITEPIPE LED RND 3mm BLK/CLEAR 8 POS"),
    ],
    build=["Clear rod in the middle of the hole, black below it."],
    unknown=['colours when lit: only "red" for too loud is in the manual'],
    maker_part="19939",
)
YL = [22.86 + 5.08 * i for i in range(8)]
for id, sec, nm, x in (
    ("mic.meter", "mic", "Mic level", 43.69),
    ("deck1.meter", "deck 1", "Deck 1 level", 85.09),
    ("deck2.meter", "deck 2", "Deck 2 level", 168.91),
    ("mix.meter_l", "mix", "Main level, left", 207.52),
    ("mix.meter_r", "mix", "Main level, right", 212.60),
):
    made = []
    for i, y in enumerate(YL):
        P.place("led_lens", f"{id}.light_{i + 1}", d32(x, "column"), d32(y, "light 1 is the rear one"), H, face="top")
        made.append(f"{id}.light_{i + 1}")
    P.control_of(
        made,
        id,
        (d32(x), d32(40.64)),
        sec,
        nm,
        "led_meter",
        w=3.05,
        d=38.61,
        h=LEDZ,
        inside=True,
        leds=dict(
            count=8,
            pitch=5.08,
            y0=22.86,
            columns=[x],
            dia=3.05,
            colors=["#ff2a1f", "#ffae2b", "#ffae2b", "#3ddc3a", "#3ddc3a", "#3ddc3a", "#3ddc3a", "#3ddc3a"],
            shape="round",
            note="red at the top is in the manual; amber and green as on the Sixty-One, which has the same strip (est)",
        ),
        manual_ref="p.12, p.14",
    )

# ---- rear wall: sockets (own x runs to the right as one looks at the wall, own y down) --------------------------------------
P.part(
    "power_inlet",
    "Power inlet with rocker switch",
    "socket",
    dict(w=r8(33.0, "black frame"), hgt=r8(40.0, "black frame"), protrude=r8(3.0, "frame, seen from the side", 0.3)),
    dims=dict(
        frame_r=r8(1.0, "corners", 0.3),
        well_w=r8(29.8, "switch well"),
        well_h=r8(14.8, "switch well"),
        rocker_w=r8(26.5, "rocker"),
        rocker_h=r8(12.0, "rocker"),
        inlet_w=r8(24.0, "opening for the plug"),
        inlet_h=r8(16.0, "opening for the plug"),
        inlet_corner_cut=r8(5.1, "both upper corners", 0.5),
        pin_w=r8(2.0),
        pin_h=r8(4.0),
        pin_pitch=r8(14.0),
        earth_pin_up=r8(4.0, "stands higher than the two others"),
    ),
    look=dict(type="socket", style="iec_c14 with rocker"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-16.5, -20.0, 16.5, 20.0, 1.0),
                holes=[
                    rrect(-14.9, -17.9, 14.9, -3.1, 0.8),
                    [
                        [-12.0, 14.5],
                        [-10.0, 16.5],
                        [10.0, 16.5],
                        [12.0, 14.5],
                        [12.0, 5.6],
                        [6.9, 0.5],
                        [-6.9, 0.5],
                        [-12.0, 5.6],
                    ],
                ],
                h=3.0,
            ),
            dict(box=[29.8, 14.8, 0.3], at=[0, -10.5, 0], colour="#060606"),
            dict(box=[24.0, 16.0, 0.3], at=[0, 8.5, 0], colour="#050505"),
            dict(
                pts=[[-13.25, 0.3], [13.25, 0.3], [13.25, 1.4], [0, 2.4], [-13.25, 4.2]],
                d=12.0,
                at=[0, -10.5, 0],
                colour="#131315",
            ),
            dict(box=[0.35, 3.6, 0.12], at=[10.6, -10.5, 1.55], colour="#d9dcdc"),
        ]
        + [
            dict(box=[2.0, 4.0, 2.4], at=[a, b, 0.3], colour="#b9b6ae", metal=True)
            for a, b in ((0, 6.5), (-7.0, 10.5), (7.0, 10.5))
        ],
    ),
    material="black plastic",
    colour="#101012",
    finish="satin black; white O and I on the rocker",
    detail=[
        "Rocker on top: O at the left, I at the right as you look at it.",
        "Three-pin inlet below with two cut upper corners, earth pin on top in the middle.",
    ],
    refs=[
        ("REAR", "frame, rocker, pins"),
        ("M8", "all sizes"),
        ("REAR2", "the same, second picture"),
        ("P19071", "PLUG IEC PWR 250V 10A PNL SWITCH"),
    ],
    build=["Frame with two openings.", "Tilted rocker in the upper one, three flat pins in the lower one."],
    standard="IEC 60320 C14 inlet",
    unknown=["which side of the rocker is pressed on the pictures"],
    maker_part="19071",
)
P.put(
    "power_inlet",
    "power.inlet",
    (r8(232.41, "middle of the frame"), r8(32.64, "middle of the frame, above the desk")),
    "power",
    "Power inlet and switch",
    face="rear",
    face_y=Y0,
    sublabel="100-240V~50/60 Hz 15 WATTS",
    manual_ref="p.10",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=r8(12.83, "opening in the wall"),
        hgt=r8(11.3, "opening in the wall"),
        protrude=r8(0.51, "the shell ends about level with the wall", 0.3),
    ),
    dims=dict(
        mouth_w=rear(9.15, "dark opening", 0.3),
        mouth_h=rear(8.2, "dark opening", 0.4),
        tongue_w=rear(5.6, "orange tongue"),
        tongue_h=rear(3.15, "orange tongue"),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-6.0, -5.65, 6.0, 5.65, 0.4, 2),
                holes=[[[-4.55, 4.1], [4.55, 4.1], [4.55, -2.3], [2.75, -4.1], [-2.75, -4.1], [-4.55, -2.3]]],
                h=0.51,
                colour="#b9bbbd",
                metal=True,
            ),
            dict(box=[9.1, 8.2, 0.05], colour="#7c3f00"),
            dict(box=[5.6, 3.15, 0.45], colour="#f5821f"),
        ],
    ),
    material="plated steel shell, orange plastic inside",
    colour="#b9bbbd",
    finish="bright nickel, dark orange floor with an orange tongue",
    detail=["The two upper corners of the mouth are cut."],
    refs=[
        ("REAR", "both sockets"),
        ("M8", "places and sizes"),
        ("REAR2", "the same, second picture"),
        ("P17448-R", "the socket on its own"),
    ],
    build=["Shell with the usual type B opening, two upper corners cut.", "Dark floor, orange tongue in the middle."],
    standard="USB type B",
    maker_part="17448-R",
)
P.part(
    "usb_led",
    "USB light, 3 mm clear dome",
    "led",
    dict(dia=r8(2.9, "dome"), protrude=r8(0.9, "top of the dome", 0.3)),
    look=dict(type="lamp"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="M8",
        tol=0.3,
        base="face of the rear wall",
        rz=[[0, 0], [1.45, 0], [1.36, 0.42], [1.05, 0.7], [0.55, 0.86], [0, 0.9]],
    ),
    light=dict(colour="#3f6bff"),
    material="clear plastic",
    colour="#aab0b6",
    finish="clear dome",
    refs=[("REAR", "beside the USB sockets"), ("M8", "drawn 1.1 mm further away from the sockets")],
    build=["Clear dome."],
    unknown=["colour of the light: not seen lit"],
)
for l, x, lx in (("b", 197.355, 207.40), ("a", 172.72, 162.36)):
    P.put(
        "usb_b",
        f"usb.{l}",
        (r8(x, "middle"), r8(54.46, "middle, above the desk")),
        "usb",
        f"USB {l.upper()}",
        face="rear",
        face_y=Y0,
        label=l.upper(),
        sublabel="USB",
        manual_ref="p.10",
    )
    P.put(
        "usb_led",
        f"usb.{l}_light",
        (rear(lx, "middle", 0.25), rear(51.7, "middle, above the desk", 0.25)),
        "usb",
        f"USB {l.upper()} light",
        face="rear",
        face_y=Y0,
        light="#3f6bff",
    )
P.part(
    "xlr_male",
    "XLR output, male, three gold pins",
    "socket",
    dict(dia=r8(22.0, "round body; the photo gives 21.7"), protrude=rear(0.6, "its front stands about level with the wall", 1.0)),
    dims=dict(
        wall_hole=r8(22.1),
        cup_dia=r8(16.0, "inner wall of the cup"),
        cup_deep=est(13.0, "usual for such a socket", 3),
        pin_dia=r8(2.38),
        pin_from_middle=r8(4.05, "left and right; the lower one 3.95"),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(rz=[[8.0, -6], [11.0, -6], [11.0, 0.3], [10.7, 0.6], [8.3, 0.6], [8.0, 0.3], [8.0, -6]], colour="#121214"),
            dict(cyl=[16.0, 0.3], at=[0, 0, -5.9], colour="#070708"),
        ]
        + [
            dict(rz=[[0, -5.8], [1.19, -5.8], [1.19, -1.6], [0.8, -1.1], [0, -1.0]], at=[a, b, 0], colour="#c9a55c", metal=True)
            for a, b in ((-4.05, 0), (4.05, 0), (0, 3.95))
        ],
    ),
    material="black plastic, gold-plated pins",
    colour="#121214",
    finish="satin black, gold pins",
    detail=["Pin 1 and pin 2 left and right, pin 3 below."],
    refs=[
        ("REAR", "both sockets"),
        ("M8", "places and sizes"),
        ("REAR2", "the same, second picture"),
        ("M14", "balanced outputs"),
    ],
    build=["Black ring with a deep cup, three gold pins.", "Two screws of their own (wall_screw_small)."],
    standard="XLR-3 male",
    unknown=["depth of the cup"],
)
P.put(
    "xlr_male",
    "main.out_r",
    (r8(197.356, "middle"), r8(26.783, "middle, above the desk")),
    "main out",
    "Main out, right",
    face="rear",
    face_y=Y0,
    label="RIGHT",
    manual_ref="p.10",
)
P.put(
    "xlr_male",
    "main.out_l",
    (r8(172.718, "middle"), r8(26.783, "middle, above the desk")),
    "main out",
    "Main out, left",
    face="rear",
    face_y=Y0,
    label="LEFT",
    manual_ref="p.10",
)
P.part(
    "jack_quarter",
    "1/4 in socket, plastic thread with a nickel front ring",
    "socket",
    dict(dia=r8(11.1, "crest of the thread"), protrude=r8(7.89, "front of the neck", 0.3)),
    dims=dict(
        thread_root=r8(9.7),
        neck_dia=r8(9.7),
        ring_dia=rear(8.3, "nickel ring at the front", 0.3),
        hole_dia=rear(6.6, "hole; drawn 6.5"),
    ),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[[3.3, -1], [5.4, -1], [5.4, 6.6], [4.85, 6.9], [4.85, 7.7], [4.3, 7.89], [3.3, 7.89], [3.3, -1]],
                colour="#101012",
            ),
            dict(rz=[[3.25, 7.0], [4.15, 7.0], [4.15, 8.0], [3.8, 8.15], [3.4, 7.95], [3.25, 7.0]], colour="#b8b8b4", metal=True),
            dict(cyl=[6.6, 0.6], at=[0, 0, 2.0], colour="#030303"),
        ],
    ),
    material="black plastic thread, nickel-plated ring",
    colour="#101012",
    finish="dull black, bright front ring",
    detail=["The black plastic nut (its own piece) holds it from outside."],
    refs=[
        ("REAR", "both sockets"),
        ("M8", "places, thread and steps"),
        ("REAR2", "the same, second picture"),
        ("P19705", "JACK 1/4in PHONE, stereo, with thread"),
        ("P22895", "JACK 1/4in PHONE, stereo, shield"),
    ],
    build=["Turn the thread tube with its thinner neck, ring in its front, black inside."],
    unknown=["which of the two jack numbers sits here"],
)
P.part(
    "jack_nut",
    "Black plastic nut of the booth sockets",
    "other",
    dict(dia=r8(15.5, "flange"), protrude=r8(5.0, "front of the hexagon", 0.3)),
    dims=dict(
        flange_h=r8(3.8, "round part", 0.3),
        flats=drw(13.05, "P17997", "hexagon, read on the Sixty-One, same part", 0.4),
        hole_dia=r8(11.1, "thread"),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(xy=circle(0, 0, 15.5, 48), holes=[circle(0, 0, 11.0, 30)], h=3.8),
            dict(xy=cuthex(13.05, 14.6), holes=[circle(0, 0, 11.0, 30)], h=1.2, at=[0, 0, 3.8]),
        ],
    ),
    material="black plastic",
    colour="#111113",
    finish="satin black",
    refs=[("REAR", "nuts round both sockets"), ("M8", "steps"), ("P17997", "NUT HEX 1/4in PLASTIC STACK JACK")],
    build=["Round flange with a low hexagon on it, hole for the thread."],
    maker_part="17997",
)
for id, z, nm, lab in (("booth.out_l", 39.83, "Booth out, left", "L"), ("booth.out_r", 20.78, "Booth out, right", "R")):
    P.put(
        "jack_quarter",
        id,
        (r8(149.86, "middle; the photo gives 149.5", 0.35), r8(z, "middle, above the desk")),
        "booth out",
        nm,
        face="rear",
        face_y=Y0,
        label=lab,
        manual_ref="p.10",
    )
    P.place("jack_nut", id + ".nut", r8(149.86), Y0, r8(z), face="rear")
for id, nm, c in (
    ("rca_white", "RCA socket, gold, white insert (left)", "#eceef0"),
    ("rca_red", "RCA socket, gold, red insert (right)", "#a92a2c"),
):
    P.part(
        id,
        nm,
        "socket",
        dict(dia=r8(8.3, "barrel; the photo gives 8.05"), protrude=r8(6.79, "front edge of the barrel")),
        dims=dict(
            wall_hole=r8(11.56),
            collar_dia=r8(10.5, "notched collar"),
            collar_h=r8(0.9, "collar", 0.3),
            notches=rear(4, "at 45 degrees", 0),
            edge_r=r8(0.5, "front edge"),
            insert_dia=r8(6.0, "plastic insert"),
            hole_dia=rear(3.3, "pin hole; drawn 3.4, photo 3.1"),
        ),
        look=dict(type="socket", style="rca", insert_color=c),
        profile=dict(
            kind="solids",
            c="drw",
            src="M8",
            tol=0.25,
            base="face of the rear wall",
            solids=[
                dict(rz=[[0, 0], [5.78, 0], [5.78, 0.04], [0, 0.04]], colour="#070708"),
                dict(
                    rz=[[4.0, 0.02], [5.25, 0.02], [5.25, 0.6], [4.9, 0.9], [4.0, 0.9], [4.0, 0.02]], colour="#b9b3a4", metal=True
                ),
            ]
            + [
                dict(
                    box=[1.1, 2.4, 2.4],
                    at=[R2(4.95 * math.sin(math.radians(a))), R2(4.95 * math.cos(math.radians(a))), 0.05],
                    turn=-a,
                    cut=True,
                )
                for a in (45, 135, 225, 315)
            ]
            + [
                dict(
                    rz=[[3.1, 0.02], [4.15, 0.02], [4.15, 6.29], [4.0, 6.65], [3.65, 6.79], [3.2, 6.6], [3.1, 6.2], [3.1, 0.02]],
                    colour="#c9a964",
                    metal=True,
                ),
                dict(rz=[[1.6, 0.02], [3.1, 0.02], [3.1, 5.7], [2.8, 6.0], [1.9, 6.0], [1.6, 5.7], [1.6, 0.02]], colour=c),
                dict(cyl=[3.3, 0.4], at=[0, 0, 1.4], colour="#030303"),
            ],
        ),
        material="gold-plated brass, plastic insert, nickel-plated collar",
        colour="#c9a964",
        finish="polished gold, glossy insert",
        detail=[
            "The barrel stands on a round collar with four small notches at 45 degrees; the collar fills the hole in the wall.",
            "Insert white for left, red for right; it ends 0.8 mm inside the barrel.",
        ],
        refs=[
            ("REAR", "sixteen sockets"),
            ("M8", "places, steps"),
            ("REAR2", "the same, second picture"),
            ("P12058", "the block of four on its own"),
        ],
        build=["Turn collar and barrel, cut the four notches.", "Put the insert in, leave the pin hole black."],
        maker_part="12058",
    )
for x, up, sec, a, nm in (
    (32.40, 69.27, "flexfx loop", "loop.send", "FlexFX loop send"),
    (18.40, 69.27, "flexfx loop", "loop.return", "FlexFX loop return"),
    (53.96, 34.78, "deck 1 in", "input.deck1_phcd", "Deck 1 phono or CD in"),
    (67.96, 34.78, "deck 1 in", "input.deck1_aux", "Deck 1 aux in"),
    (89.52, 34.78, "deck 2 in", "input.deck2_phcd", "Deck 2 phono or CD in"),
    (103.52, 34.78, "deck 2 in", "input.deck2_aux", "Deck 2 aux in"),
    (118.73, 34.78, "session", "session.in", "Session in"),
    (132.73, 34.78, "session", "session.out", "Session out"),
):
    for s, z, p in (("l", up, "rca_white"), ("r", R2(up - 14.0), "rca_red")):
        P.put(
            p,
            f"{a}_{s}",
            (r8(x, "middle", 0.15), r8(z, "middle, above the desk", 0.15)),
            sec,
            f'{nm}, {"left" if s == "l" else "right"}',
            face="rear",
            face_y=Y0,
            label=s.upper(),
            manual_ref="p.10",
        )
P.part(
    "push_button",
    "Push switch in the rear wall",
    "button",
    dict(dia=r8(5.59, "button"), protrude=r8(6.5, "released; pressed 3.5 to 3.85", 0.4)),
    dims=dict(
        wall_hole=r8(6.15),
        pressed=r8(3.85, "pressed; the photo gives 3.5", 0.4),
        travel=est(3.0, "released minus pressed", 0.5),
        edge=rear(0.4, "round front edge", 0.2),
    ),
    look=dict(type="button", style="push push", cap_color="#1a1a1c"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.3,
        base="face of the rear wall; drawn released",
        solids=[
            dict(cyl=[6.15, 0.04], colour="#040404"),
            dict(rz=[[0, 0], [2.795, 0], [2.795, 6.1], [2.6, 6.4], [2.3, 6.5], [0, 6.5]]),
        ],
    ),
    material="black plastic",
    colour="#1a1a1c",
    finish="satin black",
    detail=[
        "Out = the sign with the raised block above it (LINE, CD, +4); in = the flat sign (MIC, PH, -10).",
        "On the maker photos the +4 / -10 switch is in (3.5 mm), the three others are out.",
    ],
    motion=dict(kind="push push", travel_mm=est(3.0, "released minus pressed", 0.5)),
    refs=[
        ("REAR", "all four"),
        ("M8", "places and height"),
        ("P2121", "SWITCH PUSH 4P2T"),
        ("P2122", "SWITCH PUSH 2P2T, right angle"),
    ],
    build=["Round button in a slightly wider hole.", "For the pressed state let 3.5 mm stand out."],
    unknown=["which of the two switch numbers sits where"],
)
for id, x, z, sec, nm, lab, sub, h in (
    ("mic.switch", 7.62, 19.28, "mic", "Mic input: MIC or LINE", "LINE", "MIC", None),
    ("input.deck1_switch", 43.18, 19.28, "deck 1 in", "Deck 1 input: PH or CD", "CD", "PH", None),
    ("input.deck2_switch", 78.74, 19.28, "deck 2 in", "Deck 2 input: PH or CD", "CD", "PH", None),
    ("loop.level_switch", 44.45, 53.77, "flexfx loop", "FlexFX loop level: +4 or -10", "+4", "-10", None),
):
    P.put(
        "push_button",
        id,
        (r8(x, "middle", 0.15), r8(z, "middle, above the desk", 0.15)),
        sec,
        nm,
        face="rear",
        face_y=Y0,
        label=lab,
        sublabel=sub,
        manual_ref="p.10",
    )
P.part(
    "ground_post",
    "Phono ground post",
    "terminal",
    dict(dia=r8(12.7, "hub and knurled ring"), protrude=r8(16.43, "front; the photos give 16.0 to 17.4, the nut turns", 0.7)),
    dims=dict(
        hub_h=r8(3.99, "hub on the wall"),
        neck_dia=r8(11.18),
        knurl_from=r8(8.56),
        knurl_to=r8(14.4),
        boss_dia=r8(10.54, "front face"),
        dimple_dia=rear(0.35, "turning mark in the middle", 0.15),
    ),
    look=dict(type="terminal", style="knurled thumb nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [6.35, 0],
                    [6.35, 3.23],
                    [5.59, 3.99],
                    [5.59, 7.8],
                    [5.4, 8.0],
                    [5.4, 8.4],
                    [6.0, 8.56],
                    [6.35, 8.8],
                    [6.35, 14.4],
                    [6.1, 14.75],
                    [5.6, 14.91],
                    [5.27, 14.91],
                    [5.27, 15.93],
                    [5.1, 16.28],
                    [4.77, 16.43],
                    [0.3, 16.43],
                    [0, 16.25],
                ],
                colour="#bdbcb8",
                metal=True,
            )
        ],
    ),
    material="nickel-plated brass",
    colour="#bdbcb8",
    finish="polished nickel, fine knurl on the wide ring, turned rings on the front face",
    detail=[
        "A thumb nut on a hub: the wide ring is finely knurled.",
        "The front face shows fine turning rings and a tiny mark in the middle.",
        "A ground wire goes under the wide ring.",
    ],
    refs=[
        ("REAR", "both posts from the front"),
        ("M8", "outline from the side"),
        ("B18", "both posts behind the rear edge"),
        ("B15", "from above"),
        ("P19208", "nut, hub and screw on their own"),
    ],
    build=["Turn the outline.", "Knurl the wide ring with fine ridges."],
    unknown=["number of ridges"],
    maker_part="19208",
)
for i, x in ((1, 60.96), (2, 96.52)):
    P.put(
        "ground_post",
        f"ground.{i}",
        (r8(x, "middle"), r8(66.04, "middle, above the desk")),
        "phono grounds",
        f"Phono ground {i}",
        face="rear",
        face_y=Y0,
        sublabel="PHONO GROUNDS" if i == 1 else None,
        manual_ref="p.10",
    )
P.part(
    "mic_combo",
    "Mic input: XLR and 1/4 in combination socket",
    "socket",
    dict(w=r8(24.13, "black ring"), hgt=r8(23.31, "black ring"), protrude=r8(5.79, "front of the ring", 0.3)),
    dims=dict(
        opening_w=r8(19.5),
        opening_h=r8(19.2),
        inner_dia=rear(15.5, "inner face; drawn 14.3", 0.6),
        jack_hole=rear(6.6, "middle hole", 0.4),
        pin_hole_dia=rear(3.0, "three holes that run into the middle one", 0.4),
        pin_from_middle=rear(4.3, "left, right and below", 0.3),
        tab_w=r8(10.0, "metal PUSH tab"),
        tab_h=r8(6.7, "metal PUSH tab"),
        tab_above_middle=r8(12.78, "middle of the tab over the middle of the socket"),
        tab_from=r8(6.29, "above the wall"),
        tab_to=r8(9.99, "above the wall"),
    ),
    look=dict(type="socket", style="xlr_combo"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                xy=[[R2(12.065 * math.sin(math.radians(a))), R2(-11.655 * math.cos(math.radians(a)))] for a in range(0, 360, 10)],
                holes=[[[R2(9.75 * math.sin(math.radians(a))), R2(-9.6 * math.cos(math.radians(a)))] for a in range(0, 360, 10)]],
                h=5.79,
                round=0.5,
            ),
            dict(cyl=[19.6, 0.5], colour="#060606"),
            dict(cyl=[15.5, 3.4], at=[0, 0, 0.5], bevel=0.3, colour="#1a1a1c"),
            dict(cyl=[6.6, 0.06], at=[0, 0, 3.88], colour="#020202"),
        ]
        + [dict(cyl=[3.0, 0.06], at=[a, b, 3.88], colour="#020202") for a, b in ((-4.3, 0), (4.3, 0), (0, 4.3))]
        + [
            dict(box=[4.8, 4.0, 1.2], at=[0, -10.6, 5.7], colour="#a9aaa6", metal=True),
            dict(box=[10.0, 6.7, 1.3], r=2.4, at=[0, -12.78, 8.69], bevel=0.3, colour="#a9aaa6", metal=True),
        ],
    ),
    material="black plastic with a steel lever",
    colour="#141416",
    finish="satin black, bright steel tab with the word PUSH",
    detail=[
        "The steel tab over the ring opens the lock of the XLR plug; it carries the word PUSH and the mark of the socket maker (leave the mark out).",
        "Three XLR holes run into the 1/4 in hole in the middle: a clover shape.",
    ],
    refs=[("REAR", "socket and tab"), ("M8", "place and sizes"), ("REAR2", "the same, second picture")],
    build=["Ring, sunk black face with the clover hole.", "Steel tab on a neck above it."],
    standard="XLR / 1/4 in combination socket",
)
P.put(
    "mic_combo",
    "mic.input",
    (r8(25.4, "middle; the photo gives 25.8", 0.4), r8(29.28, "middle, above the desk; the photo gives 28.8", 0.45)),
    "mic",
    "Mic input, XLR or 1/4 in",
    face="rear",
    face_y=Y0,
    label="MIC",
    manual_ref="p.10",
)
for id, nm, dia, hh, cr in (
    ("wall_screw", "Pan head screw in the rear wall", 5.15, 2.17, 2.9),
    ("wall_screw_small", "Small pan head screw of the sockets", 4.5, 1.9, 2.6),
):
    r = dia / 2
    P.part(
        id,
        nm,
        "screw",
        dict(dia=rear(dia, "head; drawn %s" % (5.72 if dia > 5 else 5.6), 0.3), h=est(R2(7.94 + hh), "head and thread", 1.0)),
        dims=dict(
            head_h=r8(hh, "drawn 2.17 for all", 0.4),
            cross_w=rear(cr, "cross", 0.3),
            thread_len=est(7.94, "5/16 in, usual for these mixers", 2),
        ),
        look=dict(type="screw"),
        profile=dict(
            kind="solids",
            c="photo",
            src="REAR",
            tol=0.3,
            base="tip of the thread, 7.94 inside the wall",
            solids=[
                dict(
                    rz=[
                        [0, 0],
                        [1.0, 0.6],
                        [1.45, 1.6],
                        [1.45, 7.94],
                        [R2(r), 7.94],
                        [R2(r), R2(7.94 + 0.45 * hh)],
                        [R2(0.84 * r), R2(7.94 + 0.82 * hh)],
                        [R2(0.5 * r), R2(7.94 + 0.97 * hh)],
                        [0, R2(7.94 + hh)],
                    ]
                )
            ]
            + CROSS(cr, 0.75, R2(7.94 + hh), 1.2),
        ),
        material="steel, black zinc",
        colour="#19191b",
        finish="satin black, cross recess",
        refs=[("REAR", "all thirteen"), ("M8", "places and head height")],
        build=["Turn the head, cut the cross."],
        unknown=["screw type and length"],
    )
for i, (p, x, z, w) in enumerate(
    (
        ("wall_screw", 185.04, 55.12, "USB board"),
        ("wall_screw", 125.73, 55.12, "wall"),
        ("wall_screw", 55.88, 55.12, "wall"),
        ("wall_screw_small", 60.95, 27.79, "deck 1 sockets"),
        ("wall_screw_small", 96.51, 27.79, "deck 2 sockets"),
        ("wall_screw_small", 125.73, 27.78, "session sockets"),
        ("wall_screw_small", 25.40, 62.27, "loop sockets"),
        ("wall_screw_small", 207.26, 36.68, "main right"),
        ("wall_screw_small", 187.45, 16.88, "main right"),
        ("wall_screw_small", 182.62, 36.69, "main left"),
        ("wall_screw_small", 162.81, 16.88, "main left"),
        ("wall_screw_small", 35.38, 40.79, "mic socket"),
        ("wall_screw_small", 15.42, 17.78, "mic socket"),
    ),
    1,
):
    P.place(p, f"rear_screw_{i}", r8(x, w), Y0 + 7.94, r8(z, w), face="rear", rot=(23 * i) % 90, note=w)

# ---- front wall: sockets ---------------------------------------------------------------------------------------------------
P.part(
    "phones_quarter",
    "Headphones socket 1/4 in, metal nose",
    "socket",
    dict(dia=front(9.5, "thread"), protrude=front(4.83, "front ring", 0.3)),
    dims=dict(hole_dia=front(6.44, "hole"), depth_inside=est(30, "usual for a 1/4 in jack", 4)),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.3,
        base="face of the front plate",
        solids=[
            dict(
                rz=[[3.22, -1.2], [4.75, -1.2], [4.75, 4.35], [4.35, 4.83], [3.5, 4.83], [3.22, 4.5], [3.22, -1.2]],
                colour="#c4c6c8",
                metal=True,
            ),
            dict(cyl=[6.44, 0.5], at=[0, 0, 1.6], colour="#030303"),
        ],
    ),
    material="nickel-plated brass",
    colour="#c4c6c8",
    finish="polished nickel",
    refs=[
        ("FRONT", "straight on"),
        ("FRONT2", "the same, second picture"),
        ("B12", "from the left"),
        ("P19705", "JACK 1/4in PHONE, stereo, with thread"),
    ],
    build=["Turn the thread tube, black inside."],
)
P.part(
    "footswitch_jack",
    "Footswitch socket 1/4 in, long nose",
    "socket",
    dict(dia=front(10.5, "thread"), protrude=front(9.98, "front ring", 0.3)),
    dims=dict(ring_dia=front(9.0, "front ring"), hole_dia=front(6.4, "hole"), depth_inside=est(30, "usual for a 1/4 in jack", 4)),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.4,
        base="face of the front plate",
        solids=[
            dict(
                rz=[
                    [3.2, -1.2],
                    [5.25, -1.2],
                    [5.25, 8.9],
                    [4.5, 9.3],
                    [4.5, 9.8],
                    [4.2, 9.98],
                    [3.4, 9.98],
                    [3.2, 9.7],
                    [3.2, -1.2],
                ],
                colour="#121214",
            ),
            dict(
                rz=[[3.2, 8.9], [4.4, 8.9], [4.4, 9.85], [4.1, 10.02], [3.5, 10.02], [3.2, 9.75], [3.2, 8.9]],
                colour="#b9babb",
                metal=True,
            ),
            dict(cyl=[6.4, 0.5], at=[0, 0, 4.0], colour="#030303"),
        ],
    ),
    material="black plastic thread with a nickel front ring",
    colour="#121214",
    finish="dull black, bright ring",
    detail=["It stands out twice as far as the headphone socket beside it."],
    refs=[
        ("FRONT", "straight on"),
        ("B12", "from the left"),
        ("M31", "side view: 0.39 in stand-out"),
        ("M17", "what it is for"),
        ("P22895", "JACK 1/4in PHONE, stereo, shield"),
    ],
    build=["Turn the thread tube, bright ring in its front, black inside."],
    unknown=["which jack number sits here"],
)
P.part(
    "hex_nut",
    "Bright hexagon nut of the 1/4 in front sockets",
    "other",
    dict(w=front(14.48, "across the corners", 0.2), hgt=front(12.54, "across the flats", 0.2), protrude=cad(2.29, "thickness")),
    dims=dict(hole_dia=pub(9.525, "P681", "3/8 in in the part name")),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.2,
        base="face of the front plate",
        solids=[dict(xy=cuthex(12.54, 14.48), holes=[circle(0, 0, 9.53, 30)], h=2.29, round=0.2, metal=True)],
    ),
    material="nickel-plated steel",
    colour="#c9cbcd",
    finish="bright nickel, corners a little rounded",
    detail=["Each nut stands at its own angle."],
    refs=[
        ("FRONT", "both nuts"),
        ("FRONT2", "the same, second picture"),
        ("B12", "from the left"),
        ("P681", "NUT HEX 3/8in DECOR"),
    ],
    build=["Hexagon 12.54 across the flats, hole for the thread."],
    maker_part="681",
)
P.put(
    "phones_quarter",
    "phones.jack_quarter",
    (front(37.73, "middle"), front(26.3, "middle, above the desk; the CAD has 29.0")),
    "phones",
    "Headphones 1/4 in",
    face="front",
    face_y=Y1,
    label="HEADPHONES",
    manual_ref="p.14",
)
P.place("hex_nut", "phones.jack_quarter.nut", front(37.73), Y1, front(26.3), face="front", rot=8)
P.put(
    "footswitch_jack",
    "footswitch.jack",
    (front(57.7, "middle"), front(20.38, "middle, above the desk; the CAD has 23.0")),
    "footswitch",
    "Footswitch 1/4 in",
    face="front",
    face_y=Y1,
    label="FOOTSWITCH",
    manual_ref="p.17",
)
P.place("hex_nut", "footswitch.jack.nut", front(57.7), Y1, front(20.38), face="front", rot=22)
P.part(
    "phones_mini",
    "Headphones socket 3.5 mm",
    "socket",
    dict(dia=front(6.0, "metal barrel"), protrude=front(0.3, "the barrel ends about level with the plate", 0.5)),
    dims=dict(wall_hole=d32(6.74, "hole in the plate"), hole_dia=front(3.5, "hole")),
    look=dict(type="socket", style="jack_3.5"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.3,
        base="face of the front plate",
        solids=[
            dict(rz=[[1.75, -1.5], [3.0, -1.5], [3.0, 0.1], [2.8, 0.3], [1.75, 0.3], [1.75, -1.5]], metal=True),
            dict(cyl=[3.5, 0.3], at=[0, 0, -1.2], colour="#030303"),
        ],
    ),
    material="nickel-plated barrel",
    colour="#c4c6c8",
    finish="polished nickel",
    detail=["A thin black gap shows round it; there is no nut in front of the plate."],
    refs=[
        ("FRONT", "straight on"),
        ("B12", "from the left"),
        ("M32", "three circles"),
        ("P16924", "JACK 3.5mm PHONE ST with shield"),
    ],
    build=["Metal barrel in a slightly wider hole, black inside."],
    maker_part="16924",
)
P.put(
    "phones_mini",
    "phones.jack_mini",
    (front(21.56, "middle"), front(20.37, "middle, above the desk; the CAD has 23.0")),
    "phones",
    "Headphones 3.5 mm",
    face="front",
    face_y=Y1,
    label="HEADPHONES",
    manual_ref="p.14",
)
P.part(
    "front_screw",
    "Flat head screw beside the 3.5 mm socket",
    "screw",
    dict(dia=front(5.5, "head"), h=est(6.0, "length is not visible", 2)),
    dims=dict(cross_w=d32(2.54, "cross as drawn", 0.3), head_h=est(1.7, "usual flat head of this size", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.4,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.3, 0.4], [1.45, 0.8], [1.45, 4.3], [2.75, 5.75], [2.75, 6.0], [0, 6.0]])]
        + CROSS(2.8, 0.75, 6.0, 1.3),
    ),
    material="steel, black zinc",
    colour="#1b1b1d",
    finish="satin black, cross recess",
    detail=["The flat head lies level with the plate, a dark ring shows round it."],
    refs=[
        ("FRONT", "straight on"),
        ("M32", "cross"),
        ("B12", "from the left"),
        ("P20259", "the flat head screw of the parts list"),
    ],
    build=["Turn the screw, cut the cross."],
    unknown=["screw type and length"],
)
P.place(
    "front_screw", "front_screw", front(11.67), Y1 - 6.0, front(20.27, "above the desk; the CAD has 22.9"), face="front", rot=20
)

# ---- printing on the top ---------------------------------------------------------------------------------------------------
WHITE, GREY, FIELD, LFIELD, LOWER, GREEN, ORANGE, STRIP, DARKL = (
    "#d4d9d9",
    "#7d807d",
    "#595959",
    "#4e4e51",
    "#262627",
    "#10af76",
    "#ee8134",
    "#acaea7",
    "#3f3f43",
)
TOPF = "#333336"
F = {q["id"]: q for q in json.load(open(f"{RAW}/work/top32.json"))["features"]}
pts = lambda i, tol=0.02: [[R2(a), R2(b)] for a, b in simplify([[p[0], p[1]] for p in F[i]["pts"]], tol)]
box = lambda i: [F[i][k] for k in ("x0", "y0", "x1", "y1")]
P.print(
    "printed_fill",
    T["F2"].rect,
    "M32",
    color=LOWER,
    corner_r=0.78,
    color_src="TOP",
    what="lower film: a little darker than the upper one",
)
for i in ("F6", "F5", "F8", "F9", "F10", "F11"):
    P.print("printed_icon", box(i), "M32", icon="lighter field with round corners", outline=pts(i), color=FIELD, color_src="TOP")
P.print("printed_fill", box("F4"), "M32", color=LFIELD, corner_r=14.52, color_src="TOP", what="lighter field round the faders")
P.print(
    "printed_fill",
    box("F7"),
    "M32",
    color=DARKL,
    corner_r=1.27,
    color_src="TOP",
    what="divider between the two GAIN and EQ columns",
)
UP = {"SHIFT": (0, 0.30), "BACK": (0, 0.20)}
for i, dy in (("F12", 0.30), ("F13", 0), ("F14", 0), ("F15", 0.20), ("F16", 0.20)):
    b = box(i)
    P.print(
        "printed_fill",
        [b[0], b[1] + dy, b[2], b[3] + dy],
        "M32",
        color=TOPF,
        corner_r=1.52,
        color_src="TOP",
        what="dark pill behind a word",
    )
for i in ("F153", "F154"):
    P.print("printed_fill", box(i), "M32", color=STRIP, corner_r=1.77, color_src="TOP", what="light strip with the cue numbers")
P.print("recess", [0, 192.66, 254, 193.42], "M32", corner_r=0, what="gap between the two films")


def shift(w):
    """how far the real print stands from the drawing (maker photo against drawing), toward the player +"""
    t, x, y = w["text"], (w["x0"] + w["x1"]) / 2, (w["y0"] + w["y1"]) / 2
    if t in ("LOW", "HIGH", "FILTER") and w["size_mm"] < 3.6 and (y < 66 and not 90 < x < 165 or y > 150):
        return 0.6
    if t == "MIC TONE":
        return 0.6
    if t == "CUE" and y > 180:
        return -0.37
    if t == "DECK 1" and y > 180 and y < 190:
        return -0.36
    if t == "DECK 2" and y > 180 and y < 190:
        return -0.31
    if t == "SAMPLES" and y < 160:
        return 0.35
    if t == "SHIFT":
        return 0.32
    if t in ("INT", "DBL"):
        return 0.23
    if t == "REVERSE" and x > 200:
        return 0.23
    if t == "BACK":
        return 0.20
    if t == "CHANNEL SWAP":
        return -0.15
    return 0


INK = {"#ffffff": WHITE, "#7c8180": GREY, "#24282a": "#3a3a3e", "#f68b1e": ORANGE, "#00ac5b": GREEN}
words = json.load(open(f"{RAW}/work/text32.json"))
ARROW = []
for w in words:
    dy = shift(w)
    r = [w["x0"], w["y0"] + dy, w["x1"], w["y1"] + dy]
    t = w["text"]
    if not t.strip() or not t.isascii():
        ARROW.append((w, dy))
        continue
    if t.startswith("CUE  "):  # "CUE <usb sign> AUX": two words with a gap for the sign
        P.print(
            "printed_text", [w["x0"], r[1], w["x0"] + 6.45, r[3]], "M32", text="CUE", size_mm=2.6, text_size=3.53, color=WHITE
        )
        P.print(
            "printed_text", [w["x1"] - 6.55, r[1], w["x1"], r[3]], "M32", text="AUX", size_mm=2.6, text_size=3.53, color=WHITE
        )
        continue
    P.print(
        "printed_text",
        r,
        "M32",
        text=t,
        size_mm=R2(w["y1"] - w["y0"]),
        text_size=round(w["size_mm"], 2),
        color=INK[w["color"]],
        font="bold sans (drawn in Trade Gothic Bold No. 2)",
    )
for w, dy in ARROW:
    x0, x1, y0, y1 = w["x0"], w["x1"], w["y0"] + dy, w["y1"] + dy
    left = x0 < 59
    ym = (y0 + y1) / 2
    x1 = x0 + 1.93 if left else x1
    tri = [[x1, y0], [x1, y1], [x0, ym]] if left else [[x0, y0], [x0, y1], [x1, ym]]
    P.print(
        "printed_icon",
        [x0, y0, x1, y1],
        "M32",
        icon="small filled triangle, points " + ("left" if left else "right"),
        outline=[[R2(a), R2(b)] for a, b in tri],
        color=WHITE,
    )
for ids, what in (
    ([f"F{i}" for i in range(54, 65)], "scale of the deck 1 fader"),
    ([f"F{i}" for i in range(65, 76)], "scale of the deck 2 fader"),
    (["F53", "F50", "F49", "F48", "F47", "F46", "F45", "F44", "F43", "F42", "F51"], "scale of the crossfader"),
):
    L = [box(i) for i in ids]
    P.print(
        "printed_lines",
        [min(q[0] for q in L), min(q[1] for q in L), max(q[2] for q in L), max(q[3] for q in L)],
        "M32",
        points=[[R2(v) for v in q] for q in L],
        line_mm=0.353,
        color=GREY,
        what=what,
    )
TICK = ["F113", "F122", "F137", "F138", "F139", "F140", "F141", "F142", "F143", "F152"]
L = [box(i) for i in TICK]
P.print(
    "printed_lines",
    [min(q[0] for q in L), min(q[1] for q in L), max(q[2] for q in L), max(q[3] for q in L)],
    "M32",
    points=[[R2(v) for v in q] for q in L],
    line_mm=0.353,
    color=GREY,
    what="12 o'clock marks of ten knobs",
)
dots = [[R2(q["x"]), R2(q["y"])] for q in F.values() if abs(q["w"] - 0.76) < 0.02 and abs(q["h"] - 0.76) < 0.02 and q["y"] < 200]
P.print(
    "printed_dots",
    [min(p[0] for p in dots), min(p[1] for p in dots), max(p[0] for p in dots), max(p[1] for p in dots)],
    "M32",
    points=dots,
    dot_mm=0.76,
    color=GREY,
)
for i in ("F123", "F124", "F125", "F126", "F127", "F128"):
    P.print(
        "printed_icon",
        box(i),
        "M32",
        icon="scale of an EQ knob: an open ring, thin at the left end, thick at the right end",
        outline=pts(i, 0.015),
        color="#9a9d98",
        color_src="TOP",
    )
for i in ("F155", "F156", "F161", "F163"):
    q = F[i]["pts"]
    P.print(
        "printed_line",
        box(i),
        "M32",
        points=[[R2(a), R2(b)] for a, b in q[:2]],
        line_mm=0.353,
        color=GREY,
        what="line from the SOURCE knob to PH/CD or AUX",
    )
for i in ("F158", "F160", "F162", "F164"):
    b = box(i)
    P.print("printed_dots", b, "M32", points=[[R2((b[0] + b[2]) / 2), R2((b[1] + b[3]) / 2)]], dot_mm=R2(b[2] - b[0]), color=GREY)
for grp, what in (
    (("F165", "F166", "F167"), "peak curve: flat line with two slopes to the middle"),
    (("F168", "F169", "F170"), "box curve: flat line with two steep ends"),
    (("F180", "F181", "F182"), "peak curve: flat line with two slopes to the middle"),
    (("F183", "F184", "F185"), "box curve: flat line with two steep ends"),
    (("F171", "F172", "F173"), "peak curve: flat line with two slopes to the middle"),
    (("F174", "F175", "F176"), "box curve: flat line with two steep ends"),
):
    L = [[R2(v) for p in F[i]["pts"][:2] for v in p] for i in grp]
    P.print(
        "printed_lines",
        [
            min(min(q[0], q[2]) for q in L),
            min(min(q[1], q[3]) for q in L),
            max(max(q[0], q[2]) for q in L),
            max(max(q[1], q[3]) for q in L),
        ],
        "M32",
        points=L,
        line_mm=0.353,
        color="#b9bcbb",
        color_src="TOP",
        what="CONTOUR sign, " + what,
    )
for i in ("F177", "F178", "F179"):
    q = F[i]["pts"]
    P.print(
        "printed_line",
        box(i),
        "M32",
        points=[[R2(a), R2(b)] for a, b in q[:2]],
        line_mm=0.356,
        color="#b9bcbb",
        color_src="TOP",
        what="line from the CONTOUR slot to its REVERSE key",
    )
for i, c in (("F477", WHITE), ("F478", WHITE), ("F479", GREEN), ("F481", GREEN), ("F480", ORANGE), ("F482", ORANGE)):
    dy = 0.13 if i == "F477" else 0
    P.print("printed_icon", box(i), "M32", icon="usb trident", outline=pts(i, 0.015), color=c)
for i, dx in (("F459", 0), ("F463", -0.59)):
    P.print(
        "printed_icon",
        [box(i)[0] + dx, box(i)[1], box(i)[2] + dx, box(i)[3]],
        "M32",
        icon="small filled triangle that points to the player (effect menu)",
        outline=[[R2(a + dx), R2(b)] for a, b in F[i]["pts"][:3]],
        color=GREY,
    )
for i in ("F460", "F461", "F462", "F464", "F465", "F466"):
    P.print("printed_fill", box(i), "M32", color=GREY, corner_r=0.05, what="bar of the menu sign")
for skull, eyes in (
    ("F499", ("F495", "F498", "F496", "F497")),
    ("F504", ("F500", "F503", "F501", "F502")),
    ("F509", ("F505", "F508", "F506", "F507")),
):
    P.print("printed_icon", box(skull), "M32", icon="small skull (kill)", outline=pts(skull, 0.01), color=WHITE)
    b = [box(e) for e in eyes[:2]]
    P.print(
        "printed_dots",
        [min(q[0] for q in b), b[0][1], max(q[2] for q in b), b[0][3]],
        "M32",
        points=[[R2((q[0] + q[2]) / 2), R2((q[1] + q[3]) / 2)] for q in b],
        dot_mm=0.7,
        color=FIELD,
        what="eyes of the skull",
    )
P.brand([23.39, 319.54, 55.35, 327.15], "M32", "partner logo zone, left")
P.brand([171.17, 319.53, 192.55, 327.15], "M32", "maker logo zone, right")
P.print(
    "printed_text",
    [195.82, 320.69, 229.98, 325.77],
    "M32",
    text="TTM57mkII",
    size_mm=4.96,
    text_size=6.93,
    color=WHITE,
    what="model name beside the maker logo; leave it out or use a neutral name",
)

# ---- printing on the rear and the front ------------------------------------------------------------------------------------
RT = json.load(open(f"{RAW}/work/text10.json"))
RF = {q["id"]: q for q in json.load(open(f"{RAW}/work/rear10.json"))["features"]}
RW = "#dfe3e3"
for w in RT:
    if w["text"] == "RANE CORPORATION":
        P.brand([w["x0"], w["y0"], w["x1"], w["y1"]], "M10", "maker name in small letters", face="rear")
        continue
    t = "100-240V~50/60 Hz 15 WATTS" if w["text"].startswith("100-240V") else w["text"]
    P.print(
        "printed_text",
        [w["x0"], w["y0"], w["x1"], w["y1"]],
        "M10",
        face="rear",
        text=t,
        size_mm=R2(w["y1"] - w["y0"]),
        text_size=round(w["size_mm"], 2),
        color=RW,
    )
for i in ("F282", "F283", "F284"):
    q = RF[i]
    P.print(
        "printed_line",
        [q["x0"], q["y0"], q["x1"], q["y1"]],
        "M10",
        face="rear",
        points=[[R2(q["x0"]), R2(q["y0"])], [R2(q["x1"]), R2(q["y1"])]],
        line_mm=0.374,
        color=RW,
    )
for i in ("F340", "F341", "F342", "F343", "F344"):
    q = RF[i]
    L = [[R2(a), R2(b)] for a, b in simplify([[p[0], p[1]] for p in q["pts"]], 0.02)]
    P.print(
        "printed_path",
        [q["x0"], q["y0"], q["x1"], q["y1"]],
        "M10",
        face="rear",
        points=L,
        line_mm=0.353,
        color=RW,
        what="line with a round corner that ties a switch or a word to its sockets",
    )
for i in ("F285", "F286"):
    q = RF[i]
    P.print(
        "printed_icon",
        [q["x0"], q["y0"], q["x1"], q["y1"]],
        "M10",
        face="rear",
        icon="usb trident",
        outline=[[R2(a), R2(b)] for a, b in simplify([[p[0], p[1]] for p in q["pts"]], 0.02)],
        color=RW,
    )
for i in ("F266", "F269", "F272", "F275", "F278"):
    q = RF[i]
    n = int(i[1:])
    u, l = RF[f"F{n + 1}"], RF[f"F{n + 2}"]
    P.print(
        "printed_text",
        [u["x0"], u["y0"], u["x1"], u["y1"]],
        "M10",
        face="rear",
        text="R",
        size_mm=R2(u["y1"] - u["y0"]),
        text_size=3.2,
        color=RW,
    )
    P.print(
        "printed_text",
        [l["x0"], l["y0"], l["x1"], l["y1"]],
        "M10",
        face="rear",
        text="L",
        size_mm=R2(l["y1"] - l["y0"]),
        text_size=3.2,
        color=RW,
    )
for a, z, what in ((7.62, 31.27, "out"), (43.18, 31.27, "out"), (44.45, 65.69, "out"), (78.74, 31.27, "out")):
    P.print(
        "printed_path",
        [a - 2.54, z, a + 2.54, z + 1.92],
        "M10",
        face="rear",
        points=[[a - 2.54, z], [a - 1.59, z], [a - 1.59, z + 1.92], [a + 1.59, z + 1.92], [a + 1.59, z], [a + 2.54, z]],
        line_mm=0.353,
        color=RW,
        what="switch sign: button out",
    )
for a, z in ((7.62, 24.15), (43.18, 24.15), (44.45, 58.57), (78.74, 24.15)):
    P.print(
        "printed_line",
        [a - 2.54, z - 0.18, a + 2.54, z + 0.18],
        "M10",
        face="rear",
        points=[[a - 2.54, z], [a + 2.54, z]],
        line_mm=0.353,
        color=RW,
        what="switch sign: button in",
    )
    P.print(
        "printed_line",
        [a - 1.59, z + 0.15, a + 1.59, z + 0.68],
        "M10",
        face="rear",
        points=[[a - 1.59, z + 0.42], [a + 1.59, z + 0.42]],
        line_mm=0.529,
        color=RW,
        what="switch sign: button in",
    )
P.brand([216.21, 69.82, 248.61, 81.31], "M10", "maker logo zone", face="rear")
P.brand(
    [108.5, 60.6, 155.6, 70.4],
    "M10",
    "approval marks (bin, C-tick, CE, CSA): only on the later printing; leave blank",
    face="rear",
)
P.print(
    "printed_text",
    [159.79, 71.81, 210.29, 79.32],
    "M10",
    face="rear",
    text="TTM57mkII",
    size_mm=7.34,
    text_size=10.25,
    color=RW,
    what="model name; leave it out or use a neutral name",
)
for t, x, z, wd in (("HEADPHONES", 30.90, 37.61, 22.65), ("FOOTSWITCH", 57.69, 37.73, 20.97)):
    P.print(
        "printed_text",
        [R2(x - wd / 2), R2(z - 1.3), R2(x + wd / 2), R2(z + 1.3)],
        "FRONT",
        face="front",
        text=t,
        size_mm=2.6,
        text_size=3.53,
        color=WHITE,
        what="3.3 mm lower than in the drawing",
    )
P.brand([102.15, 37.18, 152.95, 55.29], "FRONT", "maker logo zone", face="front")

# ---- checks ----------------------------------------------------------------------------------------------------------------
P.check("drawn width of the panel against the published width", T["F0"].w, 254.0, "SPEC", 0.5)
P.check("drawn depth of the panel against the published depth", T["F0"].h, 355.6, "SPEC", 0.5)
P.check("case bottom to the printed face in the CAD drawing against the published 3.2 in", 81.76, 81.28, "SPEC", 1.0)
P.check("desk to the top of the knobs in the CAD drawing against its own label 4.17 in", 106.18, 105.92, "M31", 1.0)
P.check("top of the knobs above the desk: rear photo (solved camera) against the CAD drawing", 105.77, 105.92, "REAR", 0.5)
P.check("distance between the RCA columns SEND and SESSION OUT: rear photo against the CAD drawing", 100.4, 100.33, "REAR", 0.5)
P.check("vents to the rear edge: bonedo unit against the CAD drawing", 264.7, 264.67, "B12", 0.5)


# ---- each piece on its own: the spare part shop's pictures (numbers and names are RANE's) --------------------------------------
def spare(parts, n, shows):
    P.spare(parts, n, SHOP[n]["picture"], SHOP[n]["page"], shows)


spare("ground_post", "19208", "thumb nut, hub and screw")
spare("power_inlet", "19071", "inlet with rocker switch")
spare(["rca_white", "rca_red"], "12058", "the block of four sockets")
spare("foot", "17540", "the foot")
spare("panel_screw", "20259", "the flat head screw")
spare("panel_screw", "4734", "the small black screw of the decor plate")
spare("fader_cap", "20930", "the cap")
spare("fader_cap", "20641-A", "the whole magnetic fader: board, two rods, end blocks, carrier")
spare("fader_cap", "17380", "end block of the fader")
spare("fader_cap", "17376", "screw that holds the fader")
spare("fader_cap", "20932-A", "the small sensor board of the fader")
spare("cue_cap", "12773", "the small cap")
spare("joystick", "19637", "the cap")
spare("joystick", "15527", "the joystick switch with its brass stick")
spare("foam_washer", "8957", "the foam ring")
spare("encoder", "20163", "the knob")
spare("encoder", "18569", "the encoder: 20 positions, push")
spare("knob_source", "19563", "the oval knob")
spare("key_square", "22549", "the silicone sheet with all ten keys")
spare("key_round", "22152", "the switch with its green light")
spare("slider_lever", "19595", "the slide pot, black lever")
spare("usb_b", "17448-R", "the socket with its orange insert")
spare("push_button", "2121", "push switch, 4 poles")
spare("push_button", "2122", "push switch, 2 poles, right angle")
spare("overlay_cover", "22554", "the upper film, flat")
spare("overlay_cover", "22130-R", "the lower film, flat")
spare("overlay_cover", "22130", "the lower film, first version")

P.gaps = [
    "bottom: no picture of the underside was found anywhere. Its screws, openings and the places of the labels are not known; the four feet come from the two side drawings. Label sizes from the part names: FCC 3.25 x 0.875 in (22782), UL caution 3.25 x 0.875 in (21994), ground 1.125 x 4 in (21229), RoHS E 1/2 in round (21431), altitude (21682), Prop 65 (21823), date code (21432).",
    "inside: no picture of the open unit was found; the parts shop shows the fader, the pots, the switches, the encoder and the joystick on their own.",
    "SOURCE knob: every photo and the CAD side view show the oval 19563 (built here). The colour drawing p.32 and the later parts list have the knurled 22924 (12.7 mm, white line, 48 teeth); its height was not found.",
    "Two versions of the end walls (places of vents and ear holes) and of the rear printing exist: see identity.editions.",
    "The white printing on both maker photos of the rear is laid over one and the same base picture: its places are up to 0.9 mm off against the metal. The places here come from the drawing (tolerance 0.3 on the drawing, 0.8 on a real unit).",
    "The headphone and footswitch sockets stand 2.65 mm lower on the real unit than in the CAD drawing, their words 3.3 mm lower: the photo was taken.",
    "Colours of the level lights when they are lit were not seen on any picture; the manual only names red for too loud.",
    "Depth of the panel screws under the surface is taken from the Sixty-One, which has the same stack of plates.",
]
P.brief = dict(
    summary="Two-channel battle mixer: a flat black steel case, 254 x 356 mm, with sharp edges and vertical walls; the panel is three thin steel and film layers level with the case; lighter grey fields, 20 slim black knobs with white lines over bright nuts, two oval selectors, six ribbed encoders with blue grey caps, two joysticks, ten lit square keys, 18 round keys with lit rings, 40 small round lights, three magnetic faders and four small sliders.",
    start_from="RANE SIXTY-ONE and SIXTY-TWO packets of the same batch: same fader cap (20930), joystick (19637), oval knob (19563), light pipes (19939), RCA block (12058), inlet (19071), ground post (19208) and screws.",
    new_shapes=[
        "Case: folded tray with round lower edges and round upper folds; six vents and three threaded holes in both ends.",
        "Slim 12 mm knob with a small side nose and two white lines, 1.8 mm above the panel over a bright nut with nearly round corners and a wider black washer.",
        "Silicone key: translucent rounded box with a black printed square, lit only at its edge.",
        "Round black key with a thin ring that lights green.",
        "Encoder knob with 16 slim ribs and a blue grey cap.",
        "CUE slider cap: stubby four-sided pyramid with white lines.",
        "Bare contour levers in the slots, no caps.",
    ],
)
P.play = [
    "SOURCE: USB A, PH / CD, AUX or USB B for each deck; the choice also sends the deck's keys and encoders to that computer.",
    "GAIN, HIGH, MID, LOW and FILTER for each deck; the skull keys beside the EQ knobs cut a band at once, SHIFT and the key hold it.",
    "FX, LOOP and LIBRARY encoders turn without end and can be pressed; ON and ROLL sit beside them.",
    "Joystick: up censors, down slips, to the outside goes to internal mode, to the middle doubles the other deck; pressing it switches to transform mode (light on), then every move cuts the sound.",
    "CUES / SAMPLES changes the eight keys between cue points and samples; SHIFT gives cue 5 to 8.",
    "CUE slider chooses which deck the phones hear, PAN fades from cue to main, SPLIT CUEING puts cue left and main right.",
    "CHANNEL SWAP changes the two faders over; REVERSE turns a fader round; CONTOUR sets its curve.",
    "Channel faders and crossfader are magnetic and need no contact.",
]
for src, f, note in (("TOP", "flat", ""), ("SFLAT", "sflat", "")):
    if os.path.exists(f"{RAW}/work/{f}.json") and not P.__dict__.get("flat"):
        P.flat_file(src, f"work/{f}.json", note=note)
for k, f in (
    ("TOP", "top"),
    ("SFLAT", "sflat"),
    ("B12", "b12"),
    ("B10", "b10"),
    ("B11", "b11"),
    ("LEFT", "left"),
    ("RIGHT", "right"),
    ("REAR", "rear"),
    ("FRONT", "front"),
    ("B15", "b15"),
):
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
