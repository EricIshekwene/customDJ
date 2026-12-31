"""Native Instruments Maschine MK3 packet (pad controller with two colour screens and an audio interface, 2017).
Run:  MEASURE_KIT=<kit folder> python3 packet.py [out folder]      (needs the private raw folder; see sources.json)

How the numbers were read. The top plate leans 3.8 degrees toward the player, so everything on it was read in the plate's own frame: x right,
v down the plate from its rear edge, n square to it. Places come from the maker's top drawing (DRAW, straight onto the plate) and were proven on
the straight photo TOP; heights and side outlines come from five solved oblique photos of one unit; the unlit look and the spread between units
come from other real units. The packet itself is written in plan, y = v cos 3.8 deg, and the kit lets every control lean with the plate.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "native-instruments-maschine-mk3"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- sources --------------------------------------------------------------------------------------------------------------
GS = "MASCHINE_MK3_2.7.6_0518_Getting_Started_French.pdf"
MAN = "MASCHINE_2.0_MK3_2.7.6_0518_Manual_English.pdf"
P.source(
    "DRAW",
    GS,
    page=168,
    title="Getting Started guide (French, 05/18): outline drawing of the top, straight onto the plate, 4.7 px per mm",
    kind="drawing",
    tag="drw",
    tol=0.15,
)
for k, p, t in (
    ("G170", 170, "control section with numbers: twelve keys, screens, Buttons 1 to 8, Knobs 1 to 8"),
    ("G172", 172, "edit section: 4-D encoder and the three Quick Edit keys"),
    ("G173", 173, "performance section: NOTE REPEAT, LOCK, Smart Strip"),
    ("G175", 175, "group keys A to H"),
    ("G176", 176, "transport section"),
    ("G178", 178, "pad section with mode keys"),
    ("G183", 183, "rear panel, numbered"),
    ("G184", 184, "rear panel, what each socket is"),
):
    P.source(k, GS, page=p, title=f"Getting Started guide (French, 05/18), {t}")
for k, p, t in (
    ("E41", 41, "4-D encoder and its four lights"),
    ("E107", 107, "hardware settings: pad sensitivity, brightness of the lights"),
    ("E286", 286, "Smart Strip lights in Pitch mode"),
    ("E287", 287, "Smart Strip lights in Modulation mode"),
):
    P.source(k, MAN, page=p, title=f"Manual (English, 2.7.6, 05/18), {t}")
S = lambda k, f, t, **kw: P.source(k, f, title=t, **kw)
S("TOP", "thomann_12642071.jpg", "Thomann photo straight from above, lit, 3,000 px, 9 px per mm", tag="photo", tol=0.12)
S("REAR", "thomann_12642081.jpg", "Thomann photo straight from behind, 3,000 px, 9 px per mm", tag="photo", tol=0.15)
S("BOT", "thomann_12642076.jpg", "Thomann photo straight from below, 3,000 px, 9 px per mm", tag="photo", tol=0.3)
S("FRA", "thomann_12642031.jpg", "Thomann photo from the front, high, 3,000 px")
S("OBR", "thomann_12642041.jpg", "Thomann photo from the front right, 3,000 px")
S("OBL", "thomann_12642046.jpg", "Thomann photo from the front left, 3,000 px")
S("RAB", "thomann_12642036.jpg", "Thomann photo from behind above, 3,000 px")
S("RLA", "thomann_12642051.jpg", "Thomann photo from the rear left above, 3,000 px")
S("KNB", "thomann_12642056.jpg", "Thomann close-up of knobs, encoder and keys, 3,000 x 3,999 px")
S("PDC", "thomann_12642061.jpg", "Thomann close-up of pads, group pads and touch strip, 3,000 px")
S("OFF", "thomann_16954895.jpg", "Thomann photo with everything switched off, from the front right, 3,000 px")
S("FRC", "thomann_12556146.jpg", "Front at table height, 3,000 px (clear dust cover on top)", tag="photo", tol=0.2)
S("LEC", "thomann_12556151.jpg", "Left end at table height, 3,000 px (clear dust cover on top)", tag="photo", tol=0.2)
B = "bonedo_ni_maschine_mk3_IMG_"
S("B20", B + "7420-1024x614.jpg", "Front at table height, no cover (bonedo)")
S("B21", B + "7421-1024x614.jpg", "Right end at table height, no cover (bonedo)")
S("B23", B + "7423-1024x614.jpg", "Rear from above, unlit (bonedo)")
S("B80", B + "7480-1024x614.jpg", "Underside (bonedo)")
S("B82", B + "7482-1024x614.jpg", "Transport keys lit, close (bonedo)")
S("B87", B + "7487-1024x614.jpg", "Touch strip in use (bonedo)")
S("B98", B + "7498-1024x614.jpg", "Pads lit red, from above (bonedo)")
S("B00", "bonedo_ni_maschine_mk3_teaser.jpg", "Whole unit lit, from the front right, 5,392 px (bonedo)")
Y = "yimg_i-img"
S("YF", Y + "1200x1200-17878290124524bjcr22118567.jpg", "Used unit, front at table height, 1,200 px", tag="photo", tol=0.4)
S("YL", Y + "1200x1200-17852066918849aplxhp9817.jpg", "Used unit, left end at table height, 1,200 px", tag="photo", tol=0.4)
S("YR", Y + "1200x1200-17852066915371y7ysfh9817.jpg", "Used unit, right end at table height, 1,200 px")
S("YREAR", Y + "1200x1200-17878290126717lvhbal118567.jpg", "Used unit of 2019, rear at table height, 1,200 px")
S("YBOT", Y + "1200x1200-17878290128854pvzmpp118567.jpg", "Used unit of 2019, underside, 1,200 px")
S("YPAD", Y + "756x756-17904815161594fn0s1a34.jpg", "Corners of four unlit pads, very close")
S("YSCR", Y + "756x756-17904815582336l99aee124398.jpg", "Soft keys and screens unlit, very close")
S("LAB1", Y + "1200x1200-17878290130171im078l118567.jpg", "Type label of a 2019 unit on the brushed plate")
S("LAB2", Y + "1080x1080-17852066919226cc7zjl9817.jpg", "Type label of a late unit on the grained plate")
S("PSU", Y + "1200x1200-178782901222572qw3hn118567.jpg", "Power supply from the box with its label")
S("CABLE", Y + "1200x1200-17852066897675tz9unp9817.jpg", "USB cable from the box")
A = "audiofanzine_"
AN = A + "native-instruments-maschine-mk3-"
S("AFR", AN + "7038428.jpg", "Used unit, rear from the left, 4,032 px (Audiofanzine)")
S("AFL", AN + "7038427.jpg", "Used unit from the left front, unlit, 4,032 px (Audiofanzine)")
S("AFT", AN + "7038426.jpg", "Used unit from above, unlit, 4,032 px (Audiofanzine)")
S("AFB", AN + "7029447.jpg", "Used unit in its box straight from above, unlit, 5,705 px (Audiofanzine)")
S("AFP", A + "1919321.jpg", "Pads lit red from the side, 3,264 px (Audiofanzine test)")
S("AFS", A + "1919316.jpg", "Finger on the touch strip, lights yellow (Audiofanzine test)")
S("AFD", A + "1919319.jpg", "Right screen very close (Audiofanzine test)")
N = "native-instruments_"
G = N + "MASCHINE_overview_04_gallery_"
W_ = N + "MASCHINE_whats_new_"
S("G1", G + "01_n.jpg", "Maker photo: touch strip, light dots, group pads")
S("G2", G + "02_n.jpg", "Maker photo: pads lit, close")
S("G3", G + "03_n.jpg", "Maker photo: encoder with lights, close")
S("G4", G + "04_n.jpg", "Maker photo: knobs, right screen, glass edge")
S("G5", G + "05_n.jpg", "Maker photo: rear left corner with twelve keys")
S("G9", G + "09.jpg", "Maker photo on black from the rear left")
S("NPAD", W_ + "01_bigger_pads_01.png", "Maker picture from the front right, 3,840 px")
S("NREAR", W_ + "03_studio_grade_audio_interface_01.jpg", "Maker picture straight from behind, 3,200 px")
S("NSTRIP", W_ + "06_smart_strip_for_new_ways_to_play.jpg", "Maker picture of touch strip, encoder and group pads, 3,200 px")
S("NKNOB", W_ + "05_eight_touch_sensitive_knobs_01.jpg", "Maker picture of the eight knobs, 3,200 px")
S("NSCR", N + "uuid-c43c5be0-a4b6-e92e-e907-6f114bacdc11.jpg", "Web manual: contents of both screens, 2,158 px")
S("WREAR", N + "uuid-835fc52b-679d-1750-7891-f94badbf3869.png", "Web manual: rear panel, numbered")
S("WTOP", N + "uuid-677d49e5-6990-794a-f08c-d6e0aa3e7a31.png", "Web manual: top panel unlit, numbered")
S(
    "GCB",
    "guitarcenter_L92346000000000-01-2000x2000.jpg",
    "Maker picture of the grey edition straight from below: all twelve screws",
)
S("UBOT", "imageflux_20261127_130635.jpg", "Used late unit, underside: grained plate, twelve screws")
S("UTOP", "imageflux_IMG_1789551041634.jpg", "Used unit nearly straight from above, unlit")
S("UREAR", "imageflux_20261127_130658.jpg", "Used unit, rear")
S(
    "SENS",
    "bigcommerce_NI-MK3-PADSENS__47625.1648047758.webp",
    "Spare pad sensor sheet for MK3 and Maschine+ (shop number NI-MK3-PADSENS)",
)
S("SENS2", "bigcommerce_IMG_20200430_155824__79666.1588643435.jpg", "The same sensor sheet lying flat")
P.source(
    "MAKER",
    url="https://www.native-instruments.com/en/products/maschine/production-systems/maschine/",
    kind="page",
    title="Maker product page: 320 x 301 x 41 mm, 2.2 kg",
)
P.source(
    "MRAD",
    url="https://www.musicradar.com/reviews/native-instruments-maschine-mk3",
    kind="page",
    title="MusicRadar review: all-metal construction, black keys with cutout lettering, screens 480 x 272",
)
P.source(
    "BON",
    url="https://www.bonedo.de/artikel/native-instruments-maschine-mk3/",
    kind="page",
    title="bonedo test: bottom of a metal plate, words shine through the lacquer, 2.2 kg",
)
P.source(
    "AFZ",
    url="https://fr.audiofanzine.com/sequenceur-boucles/native-instruments/maschine-mk3/editorial/tests/la-maschine-infernale.html",
    kind="page",
    title="Audiofanzine test: 320 x 301 x 41 mm, 2.2 kg",
)

FIVE = "OBR+OBL+FRA+RAB+RLA"
D_ = lambda v, how=None, tol=0.15: drw(v, "DRAW", how, tol)
X_ = lambda v, src=FIVE, how=None, tol=0.15: photo(v, src, how, tol)
JOINT = "outline fitted on all its copies in five solved oblique photos and the straight one"

# ---- crops of the pictures, worked out from the solved cameras ---------------------------------------------------------------
TH = 3.80
CT, ST = math.cos(math.radians(TH)), math.sin(math.radians(TH))
W0, L0, H0 = 320.0, 292.4, 41.45
D0 = L0 * CT


def world(x, v, n=0.0):
    """plate frame -> unit frame (x, y in plan, z above the desk)"""
    return x, v * CT + n * ST, H0 - v * ST + n * CT


CAMS = {
    k: f"cam-{k.lower()}.json"
    for k in (
        "TOP",
        "REAR",
        "FRA",
        "OBR",
        "OBL",
        "RAB",
        "RLA",
        "KNB",
        "PDC",
        "OFF",
        "BOT",
        "B20",
        "B21",
        "YF",
        "YL",
        "AFR",
        "AFB",
        "AFL",
    )
}
_cam = {}


def crop(key, x, v, r=14, n=0.0, r2=None):
    """pixel box of a place on the plate in a solved picture; None when it lies outside"""
    if key not in CAMS:
        return None
    if key not in _cam:
        f = f"{RAW}/work/{CAMS[key]}"
        _cam[key] = json.load(open(f)) if os.path.exists(f) else None
    c = _cam[key]
    if not c or "camera_position_mm" not in c:
        return None
    r2 = r if r2 is None else r2
    Q = []
    for a in (-r, r):
        for b in (-r2, r2):
            for h in (-2, 8):
                X, Y_, Z = world(x + a, v + b, n + h)
                d = [p - q for p, q in zip((X - W0 / 2, D0 / 2 - Y_, Z), c["camera_position_mm"])]
                q = [sum(m * t for m, t in zip(row, d)) for row in c["rotation"]]
                Q.append([c["focal_px"] * q[i] / q[2] + c["centre_px"][i] for i in (0, 1)])
    wd, hg = c["frame"]
    box = [
        max(0, min(q[0] for q in Q)),
        max(0, min(q[1] for q in Q)),
        min(wd, max(q[0] for q in Q)),
        min(hg, max(q[1] for q in Q)),
    ]
    f = (P.src[key].get("px") or [wd])[0] / wd  # the camera may have been solved on a smaller copy
    return [round(t * f) for t in box] if box[2] - box[0] > 20 and box[3] - box[1] > 20 else None


def R_(key, shows, *at, **kw):
    c = crop(key, *at, **kw) if at else None
    return (key, shows, c) if c else (key, shows)


# ---- body -----------------------------------------------------------------------------------------------------------------
W = D_(W0, "plate; the same in TOP", 0.3)
H = X_(H0, "RAB+RLA+REAR+LEC", "rear edge of the plate above the desk", 0.4)
D = D_(round(D0, 2), "plate 292.4 long, times cos 3.8 deg", 0.3)
FOOT = X_(2.55, "LEC+REAR+FRC", "gap under the bottom edge", 0.3)
P.slope(
    [(0, H), (D, X_(round(H0 - L0 * ST, 2), "FRC+LEC+FRA", "front edge of the plate above the desk", 0.4))],
    "LEC+OBL+RLA+FRC",
    "the whole plate is one flat face; lean 3.80 deg (+- 0.1) worked out from the wall heights: 39.0 mm at the rear and 19.5 mm at the front, square to the plate",
)
P.identity = dict(
    brand="Native Instruments",
    model="Maschine MK3",
    maker="Native Instruments GmbH, Berlin",
    category="pad controller with audio interface",
    year_released=pub(2017, "MRAD", None, 0),
    status="current",
    made_in="China (type label)",
    naming='Show as "in the style of a compact groove production controller"; never as the maker\'s product.',
    colours=["black (standard)", "limited editions with the same case: Vapor Gray and Ultraviolet (2021), Dinamo (2021)"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=X_(0.5, "TOP+OBR", "corner of the plate seen from above", 0.25),
    published=dict(
        width_mm=pub(320, "MAKER"),
        depth_mm=pub(301, "MAKER", "with the three rear knobs"),
        height_mm=pub(41, "MAKER", "rear edge of the plate, without the knobs"),
        weight_g=pub(2200, "MAKER"),
    ),
    measured=dict(
        plate_length_mm=D_(L0, "measured down the plate"),
        lean_deg=X_(TH, "LEC+OBL+RLA", None, 0.1),
        front_edge_above_desk_mm=X_(round(H0 - L0 * ST, 2), "FRC+LEC+FRA", None, 0.4),
        rear_wall_height_mm=X_(39.0, "REAR+RAB+RLA", "square to the plate", 0.2),
        front_wall_height_mm=X_(19.5, "FRC+YF+FRA+OBR", "square to the plate", 0.2),
        widest_mm=X_(322.4, "RAB+RLA+BOT", "at the lower edge of the rear wall: the end walls lean out", 0.4),
        depth_with_rear_knobs_mm=X_(300.6, "REAR+TOP+RAB", None, 0.6),
        highest_point_mm=X_(50.3, FIVE, "tops of the eight knobs above the desk", 0.5),
    ),
    feet=dict(
        count=4,
        size_mm=[29.8, 22.6],
        centres_mm=[[23.98, 18.9], [296.3, 18.9], [23.98, 269.5], [296.3, 269.5]],
        note="flat rubber blocks with a groove across the middle",
    ),
    engine=dict(
        body_color="#232428",
        face_color="#232428",
        top_color="#232428",
        legend_color="#f2f5fa",
        legend_dim_color="#4d5862",
        top_roughness=0.55,
        glass_color="#0a0a0c",
        wall_color="#26282d",
    ),
)

# ---- shapes ---------------------------------------------------------------------------------------------------------------
PLATE, WALL, KEYC, KNOBC, GLASS = "#232428", "#26282d", "#1f1f23", "#1d1d20", "#0a0a0c"
PADW, GRPW, SOFTW = "#dbe5ea", "#cfdbe3", "#c6d3dc"


def rr(w, d, r, x=0, y=0, n=6):
    return [
        [
            round(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / n)), 3),
            round(y + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / n)), 3),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


def circle(r, x=0, y=0, n=48):
    return [[round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


ring = lambda *P_: [list(q) for q in P_] + [list(P_[0])]
AX, REARWARD = [0, round(ST, 5), round(CT, 5)], [0, round(-CT, 5), round(ST, 5)]  # square to the plate; out of the rear wall


def L(x, v, n):
    """plate frame -> own axes of the case pieces: from the middle of the unit in plan, up from the bottom edge"""
    a, b, c = world(x, v, n)
    return [round(a - W0 / 2, 3), round(b - D0 / 2, 3), round(c - 2.55, 3)]


def rear_at(x, n):
    return (x, round(H0 + n * CT, 3))  # place on the rear wall: x, z above the desk


def rear_kw(n):
    return dict(face_y=round(n * ST, 3), tilt_deg=-TH)


# ---- case -----------------------------------------------------------------------------------------------------------------
P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(w=W, d=D, h=est(1.6, "hidden: taken from the wall thickness seen from below, 1.6 mm", 0.4)),
    dims=dict(
        length_on_the_plate=D_(L0, "measured down the plate"),
        corner_r=X_(0.5, "TOP+OBR", None, 0.25),
        edge_r=X_(0.25, "OBR+RLA", "thin bright line along the edge", 0.12),
    ),
    material='metal (MRAD: "all-metal construction"), painted',
    colour=PLATE,
    finish="satin paint with a very fine even grain; soft wide reflections",
    mount="one piece with the four walls (case_walls): no seam is visible anywhere; split only for the build",
    detail=[
        "openings: 44 for black keys, 8 for group pads, 16 for pads, 8 round ones for the knobs, one for the encoder, 25 + 4 light holes, one large one for the glass that is open to the rear",
        "no screw and no seam on the top",
        "white print only at the brand zone; all other words are lit from inside the keys",
    ],
    refs=[
        R_("TOP", "straight from above"),
        R_("DRAW", "outline drawing"),
        R_("OBR", "front right corner: sharp edge, no seam", 312, 285, r=12),
        R_("AFT", "real unit unlit, grain and edges"),
        R_("OFF", "everything off"),
    ],
    build=[
        "Plate 320 x 292.4 mm (measured on the plate), leaning 3.8 degrees; join it with case_walls and round the outer edge by 0.25 mm.",
        "Cut the openings from assembly.json; break their edges by 0.1 mm.",
        "Material: near black with a trace of blue, metallic 0, roughness 0.55, fine noise bump (grain about 0.15 mm); in studio light it reads #2b2e34, in dim light #1b1b1f.",
    ],
)
SIDEV = [[0.1, -1.6], [0.3, -39.0], [293.14, -19.5], [292.46, -1.6]]  # end view of the case in the plate frame: v, n
JX = dict(phones=280.85, line_out_r=233.25, line_out_l=216.8, mic_in=169.15, line_in_2=152.85, line_in_1=136.5, pedal=69.8)
RKN = dict(phones_volume=(304.61, -23.73), line_out_volume=(257.01, -23.78), mic_gain=(193.01, -23.75))


def hole(d, x, n, h=9):
    return dict(cyl=[d, h], at=L(x, 4.0, n), axis=REARWARD, cut=True)


def slot(x0, x1, n0, n1, r, h=9):
    return dict(
        box=[round(x1 - x0, 2), round(n1 - n0, 2), h], r=r, at=L((x0 + x1) / 2, 4.0, (n0 + n1) / 2), axis=REARWARD, cut=True
    )


SLOTY, SLOTZ = world(0, 13.7, -25.4)[1:]
case = [
    dict(
        side=[[round(v - 146.2, 2), n] for v, n in SIDEV],
        w=340,
        at=L(160, 146.2, 0),
        axis=AX,
        within=dict(
            pts=[[-160, 0], [160, 0], [161.3, -39.0], [161.5, -45], [-161.3, -45], [-161.1, -39.0]],
            d=420,
            at=L(160, 146.2, 0),
            axis=AX,
        ),
    ),
    dict(
        pts=[[-158.4, 5], [158.4, 5], [159.6, -39.0], [159.8, -46], [-159.4, -46], [-159.2, -39.0]],
        d=289.7,
        at=L(160, 146.35, 0),
        axis=AX,
        cut=True,
    ),
]
case += (
    [hole(10.5, x, -23.55) for x in JX.values()]
    + [hole(12.35, x, n) for x, n in RKN.values()]
    + [hole(17.3, 112.56, -20.22), hole(17.3, 91.05, -20.25), hole(12.5, 17.83, -24.70)]
)
case += [
    slot(43.2, 56.6, -30.9, -18.7, 0.7),
    slot(29.85, 39.55, -30.75, -19.15, 0.2),
    dict(box=[6.9, 3.0, 8], r=0.4, at=[-155.0, round(SLOTY - D0 / 2, 3), round(SLOTZ - 2.55, 3)], axis=[-1, 0, 0], cut=True),
]
P.part(
    "case_walls",
    "Case walls",
    "chassis",
    dict(
        w=X_(322.4, "RAB+RLA+BOT", "widest, at the lower edge of the rear wall", 0.4),
        d=X_(
            294.1,
            "REAR+LEC+RAB",
            "in plan: the lower edge of the leaning rear wall stands 2.3 mm behind the edge of the plate",
            0.5,
        ),
        h=X_(
            38.9,
            "REAR+RAB+LEC",
            "lower edge to the upper face at the rear; the drawn walls end 1.6 mm lower, under the plate",
            0.3,
        ),
    ),
    dims=dict(
        rear_wall_height=X_(39.0, "REAR+RAB+RLA", "square to the plate", 0.2),
        front_wall_height=X_(19.5, "FRC+YF+FRA+OBR", "square to the plate", 0.2),
        wall_thickness=X_(1.6, "BOT", "rim seen from below", 0.2),
        side_draft_deg=X_(
            1.7,
            "RAB+RLA+FRA",
            "the end walls lean out downward: 1.2 mm over 39 mm at the rear, 0.4 mm over 19.5 mm at the front",
            0.4,
        ),
        front_draft_mm=X_(0.74, "FRC+OBR+OBL", "the front wall leans out by this much", 0.3),
        upright_edge_r=X_(0.35, "OBR+RLA", "corners between the walls", 0.15),
        lower_edge_r=X_(0.6, "OBR+RLA", None, 0.3),
    ),
    profile=dict(
        what="four walls round, wedge seen from the end, square to the plate, leaning out a little downward; twelve openings at the rear, a slot at the left",
        c="photo",
        src="REAR+LEC+OBR+OBL+RAB+RLA+BOT",
        tol=0.2,
        base="lower edge, 2.55 mm above the desk",
        solids=case,
    ),
    material='metal (MRAD: "all-metal construction"), painted like the top plate',
    colour=WALL,
    finish="satin paint, very fine grain; in light that grazes it the walls shine grey-blue (#636a74 in OBR)",
    mount="shell in one piece with the top plate; closed from below by the bottom plate",
    detail=[
        "the rear wall is square to the plate, so it leans back: its lower edge stands 2.3 mm farther out than its upper edge",
        "no screws, vents or seams on any wall",
    ],
    refs=[
        R_("OBR", "front right corner: both walls", 312, 285, r=25, n=-8),
        R_("RLA", "rear left corner with the slot", 8, 8, r=20, n=-15),
        R_("LEC", "left end, straight"),
        R_("B21", "right end, straight, no cover"),
        R_("YF", "front wall, straight"),
        R_("REAR", "rear wall, straight"),
    ],
    build=[
        "Wedge from the end outline (v, n): (0.1, 0), (0.3, -39.0), (293.14, -19.5), (292.46, 0), turned by 3.8 degrees; end walls lean out by 1.1 to 1.3 mm at the rear and 0.3 to 0.5 mm at the front.",
        "Hollow with 1.6 mm walls, open below; cut the openings of the rear wall and the slot; round the upright edges by 0.35 mm.",
    ],
)
P.part(
    "bottom_plate",
    "Bottom plate",
    "plate",
    dict(
        w=X_(318.1, "BOT", "x 1.12 to 319.26", 0.3),
        d=X_(290.8, "BOT", "y -1.2 to 289.6 in plan", 0.4),
        h=est(1.2, "only its outer face is visible", 0.4),
    ),
    dims=dict(corner_r=X_(1.0, "BOT", None, 0.4), gap_to_walls=X_(0.25, "BOT+YBOT", "fine dark line", 0.15)),
    profile=dict(
        what="flat sheet with shallow round dishes for the screws",
        c="photo",
        src="BOT+YBOT+UBOT",
        tol=0.3,
        base="outer face",
        solids=[dict(xy=rr(318.1, 290.8, 1.0), h=1.2)],
    ),
    material='metal sheet (BON: "Die Unterseite besteht aus einer Metallplatte")',
    colour="#1b1b1e",
    finish="2017 to 2019: black, brushed across the width, silky shine; later units: matt black paint with a coarse fine-dotted grain",
    mount="let in between the four walls, flush, twelve screws",
    detail=["no vents and no other openings", "the newest units have no round sticker and another type label"],
    refs=[
        R_("BOT", "brushed plate, straight from below"),
        R_("YBOT", "unit of 2019"),
        R_("UBOT", "late unit, grained plate"),
        R_("GCB", "maker picture with all twelve screws"),
    ],
    build=[
        "Sheet 318.1 x 290.8 x 1.2 mm, corner radius 1, 0.25 mm gap to the walls.",
        "Brushed look: anisotropic, lines along the width, roughness 0.35; for a late unit paint with a fine bump instead.",
    ],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(w=X_(29.8, "BOT", None, 0.4), d=X_(22.6, "BOT", None, 0.4), h=X_(2.55, "LEC+REAR+FRC", None, 0.3)),
    dims=dict(
        corner_r=X_(1.0, "BOT+UBOT", None, 0.5),
        groove_w=X_(0.8, "BOT", "line across the middle, along the depth of the unit", 0.3),
        groove_depth=est(0.5, "dark line, depth not readable", 0.3),
        end_bevel=X_(1.4, "BOT+B80", "the short ends are bevelled", 0.6),
    ),
    profile=dict(
        what="flat block with bevelled sides and one groove",
        c="photo",
        src="BOT+B80+UBOT+FRC",
        tol=0.4,
        base="desk",
        solids=[
            dict(inset=[[1.2, 0], [0, 1.2], [0, 2.55]], w=29.8, d=22.6, r=1.0),
            dict(box=[0.8, 40, 0.5], at=[0, 0, 0], cut=True),
        ],
    ),
    material="rubber",
    colour="#19191b",
    finish="matt",
    mount="glued to the bottom plate",
    refs=[
        R_(
            "BOT",
            "four feet, straight",
        ),
        R_("B80", "at an angle"),
        R_("UBOT", "late unit"),
        R_("FRC", "front feet from the front"),
    ],
    build=["Block 29.8 x 22.6 x 2.55 mm, lower edges bevelled by 1.2 mm, groove 0.8 mm wide in the middle."],
    unknown=["exact outline of the bevel: dark on dark in every picture"],
)
P.part(
    "bottom_screw",
    "Screw of the bottom plate",
    "screw",
    dict(dia=X_(5.35, "BOT", "5.2 to 5.5", 0.2), h=est(0.9, "the head lies in a shallow dish, about flush", 0.3)),
    dims=dict(
        dish_dia=X_(6.3, "BOT", None, 0.3), cross_w=X_(2.9, "BOT+LAB1", None, 0.3), cross_slot=X_(0.7, "BOT+LAB1", None, 0.2)
    ),
    profile=dict(
        what="low round head with a cross slot",
        c="photo",
        src="BOT+LAB1+UBOT",
        tol=0.3,
        base="the plate, pointing down",
        solids=[
            dict(rz=[[0, 0], [2.675, 0], [2.675, 0.35], [2.3, 0.7], [1.4, 0.87], [0, 0.9]]),
            dict(box=[2.9, 0.7, 0.8], at=[0, 0, 0.35], cut=True),
            dict(box=[0.7, 2.9, 0.8], at=[0, 0, 0.35], cut=True),
        ],
    ),
    material="steel, black",
    colour="#17171a",
    finish="satin black; bare metal glints in used slots",
    refs=[
        R_("BOT", "eleven of them"),
        R_("LAB1", "close-up of two"),
        R_("GCB", "all twelve"),
        R_("UBOT", "all twelve on a real unit"),
    ],
    build=["Head 5.35 mm in a dish of 6.3 mm; cross slot."],
    detail=["twelve: four corners, five along the edges, three inside; one of the inner ones lies under the round sticker"],
)
P.part(
    "type_label",
    "Type label",
    "label",
    dict(w=X_(98.1, "BOT", None, 0.3), d=X_(47.0, "BOT", None, 0.3), h=est(0.12, "printed film", 0.05)),
    dims=dict(
        corner_r=X_(1.0, "BOT", None, 0.3),
        sticker_1=[X_(45.2, "BOT"), X_(16.4, "BOT")],
        sticker_2=[X_(45.3, "BOT"), X_(12.2, "BOT")],
    ),
    profile=dict(
        what="black sheet with two white stickers on it",
        c="photo",
        src="BOT",
        tol=0.3,
        base="the bottom plate, print facing down",
        solids=[
            dict(xy=rr(98.1, 47.0, 1.0), h=0.08, colour="#0d0d0f"),
            dict(xy=rr(45.2, 16.4, 1.0, 23.35, -12.75), h=0.04, at=[0, 0, 0.08], colour="#f4f4f4"),
            dict(xy=rr(45.3, 12.2, 1.0, 23.15, 4.05), h=0.04, at=[0, 0, 0.08], colour="#f4f4f4"),
        ],
    ),
    material="printed plastic film",
    colour="#0d0d0f",
    finish="glossy",
    printed="white words and marks on black; every line with its place in bottom_panel.prints",
    refs=[
        R_(
            "BOT",
            "whole label, sharp",
        ),
        R_("LAB1", "label of 2019"),
        R_("LAB2", "label of the newest units, other layout"),
        R_("YBOT", "place on the plate"),
    ],
    build=["Sheet 98.1 x 47.0; print from bottom_panel.prints; plain bars where a number or a bar code stands."],
)
P.part(
    "round_sticker",
    "Round seal over one screw",
    "label",
    dict(dia=X_(18.0, "BOT", None, 0.4), h=est(0.1, "printed film", 0.05)),
    profile=dict(
        what="disc", c="photo", src="BOT", tol=0.3, base="the bottom plate", solids=[dict(cyl=[18.0, 0.1], colour="#0d0d0f")]
    ),
    material="printed film",
    colour="#0d0d0f",
    finish="glossy black, white words",
    printed="2017: WARRANTY VOID IF DAMAGED OR REMOVED; 2019: DO NOT OPEN; newest units: no sticker",
    refs=[R_("BOT", "2017 wording"), R_("YBOT", "2019 wording"), R_("LAB1", "its edge, close")],
    build=["Disc 18 mm on the plate, over the inner screw at x 128.4."],
)
P.part(
    "security_slot",
    "Security slot",
    "socket",
    dict(
        w=X_(6.9, "LEC+RLA+YL", "along the unit", 0.2),
        hgt=X_(3.0, "LEC+RLA+YL", None, 0.15),
        protrude=est(0.0, "a plain opening in the wall", 0.1),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=X_(0.4, "RLA", None, 0.15), depth=est(6.0, "dark inside", 3)),
    profile=dict(
        what="dark box behind the opening",
        c="photo",
        src="RLA+LEC",
        tol=0.2,
        base="outside of the left wall",
        solids=[
            dict(xy=rr(8.2, 4.3, 0.5), holes=[rr(6.95, 3.05, 0.4)], h=5.0, at=[0, 0, -6.7], colour="#0b0b0c"),
            dict(box=[8.2, 4.3, 0.4], at=[0, 0, -7.1], colour="#08080a"),
        ],
    ),
    material="opening in the metal wall, black behind it",
    colour="#0b0b0c",
    finish="dark",
    refs=[
        R_("RLA", "close", 0, 13.7, r=8, n=-25),
        R_("LEC", "straight"),
        R_("YL", "used unit"),
        R_("AFL", "used unit, 4,032 px"),
    ],
    build=["Opening 6.9 x 3.0 mm with 0.4 mm corners, parallel to the desk; dark pocket behind it."],
)


# ---- pads and keys (the pieces shared with the Mikro MK3 and Maschine+) ------------------------------------------------------
def hollow(n, r, R, c, k=14):
    """outline of a round body of radius r with n round grooves (radius R, middle of the groove at c from the axis)"""
    out = []
    for i in range(n * k):
        a = 2 * math.pi * i / (n * k)
        d = (a + math.pi / n) % (2 * math.pi / n) - math.pi / n
        s = c * math.sin(d)
        q = r if abs(s) >= R else min(r, c * math.cos(d) - math.sqrt(R * R - s * s))
        out.append([round(q * math.sin(a), 3), round(-q * math.cos(a), 3)])
    return out


PUSH = lambda mm: dict(kind="push", axis="z", travel_mm=est(mm, "not measured: short click of a tactile switch", 0.4))
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=X_(32.05, FIVE + "+TOP", JOINT + ": 32.01", 0.08),
        d=X_(32.05, FIVE + "+TOP", JOINT + ": 32.14", 0.1),
        h=X_(2.15, FIVE, "flat top above the plate; 2.09 from the outline, its rounded edge hides up to 0.2 more", 0.2),
    ),
    look=dict(type="performance_pad", corner_r=0.75, cap_color=PADW),
    dims=dict(
        corner_r=X_(0.75, "TOP+YPAD", "mean of 16 pads, 0.68 to 0.84", 0.1),
        edge_r=X_(0.35, "YPAD+NPAD", "soft rounding all round the top", 0.15),
        opening_w=X_(33.2, "TOP+PDC", None, 0.12),
        opening_d=X_(33.1, "TOP+PDC", None, 0.12),
        opening_corner_r=X_(1.1, "TOP", "1.03 to 1.26", 0.15),
        gap=X_(0.55, "TOP+YPAD", "dark line round the pad", 0.1),
        pitch=D_(36.0, "both ways; 16 pads", 0.03),
    ),
    profile=dict(
        what="flat cushion with upright sides and a softly rounded edge; equal round corners",
        c="photo",
        src=FIVE + "+YPAD",
        tol=0.15,
        base="the plate",
        solids=[dict(inset=[[0, -1.6], [0, 1.78], [0.05, 1.95], [0.16, 2.08], [0.35, 2.15]], w=32.05, d=32.05, r=0.75)],
    ),
    material="silicone rubber, milky, lets light through",
    colour=PADW,
    finish="matt, very smooth; takes dust and lint; old pads turn yellow",
    light=dict(
        colour="#b1ffff", where="the whole pad, any colour: bright in the middle, a deeper tone toward the rim (see light_states)"
    ),
    printed="number half bold and word light, black, near the rear left corner",
    motion=dict(kind="pressure", axis="z", travel_mm=est(0.6, "rubber on a pressure sheet, not measured", 0.4)),
    mount="rubber mat over the sensor sheet, pushed through the openings from below",
    detail=[
        "off: milky white with a touch of blue, #d0dfe8 to #ddeef9 in studio light, cream #cfd3c8 in warm room light",
        "the side walls look a little yellower than the top",
        "the corners look cut in slanted pictures: that is only the upright wall seen in perspective, all four corners are round",
    ],
    refs=[
        R_("YPAD", "corners of four unlit pads"),
        R_("PDC", "lit, close", 186, 230.5, r=24),
        R_("TOP", "straight from above", 222.05, 266.5, r=19),
        R_("NPAD", "from the front right: height and edge"),
        R_("OFF", "all pads off", 240, 212, r=74),
        R_("G2", "lit, maker photo"),
        R_("AFP", "lit red from the side: how the light spreads"),
        R_("G178", "number 9 of the pad section"),
    ],
    build=[
        "Rounded box 32.05 x 32.05, corner radius 0.75, top 2.15 mm above the plate, top edge rounded by 0.35 mm.",
        "Subsurface or a mix of diffuse and translucent, white with a blue trace; lamp under the middle: the lit pad is brightest in the middle and falls to about 85 % at the rim.",
        "A thin coloured glow lies in the gap round a lit pad.",
    ],
)
P.part(
    "group_pad",
    "Group key A to H",
    "button",
    dict(w=X_(24.4, FIVE + "+TOP", JOINT, 0.1), d=X_(14.3, FIVE + "+TOP", JOINT, 0.1), h=X_(2.2, FIVE, JOINT, 0.15)),
    look=dict(type="performance_pad", corner_r=0.76, cap_color=GRPW),
    dims=dict(
        corner_r=X_(0.76, "TOP", "0.68 to 0.84", 0.1),
        edge_r=X_(0.35, "PDC+G5", None, 0.15),
        opening_w=X_(25.06, "TOP", None, 0.12),
        opening_d=X_(14.99, "TOP", None, 0.12),
        opening_corner_r=X_(1.05, "TOP", None, 0.15),
        pitch=[D_(28.0, "across", 0.03), D_(18.0, "along the plate", 0.05)],
    ),
    profile=dict(
        what="small flat cushion, same section as the pad",
        c="photo",
        src=FIVE + "+PDC",
        tol=0.15,
        base="the plate",
        solids=[dict(inset=[[0, -1.6], [0, 1.83], [0.05, 2.0], [0.16, 2.13], [0.35, 2.2]], w=24.4, d=14.3, r=0.76)],
    ),
    material="silicone rubber or milky plastic, lets light through",
    colour=GRPW,
    finish="matt, smooth",
    light=dict(colour="#b8f0fd", where="the whole key in the colour of the group; chosen group bright, others dim"),
    printed="letter A to H, half bold, black, near the rear left corner",
    motion=PUSH(0.6),
    mount="from below through its opening",
    refs=[
        R_("PDC", "close", 64, 228, r=24),
        R_("G1", "maker photo, close"),
        R_("G5", "from the side"),
        R_("TOP", "straight from above", 64, 228.6, r=60, r2=20),
        R_("OFF", "off", 64, 228.6, r=58, r2=20),
        R_("AFL", "used unit, off"),
        R_("G175", "group section of the guide"),
    ],
    build=["Rounded box 24.4 x 14.3, corner radius 0.76, 2.2 mm high, edge rounded by 0.35 mm; same shader as the pads."],
)
P.part(
    "soft_key",
    "Button 1 to 8 over the screens",
    "button",
    dict(
        w=X_(24.0, FIVE + "+TOP", JOINT + "; 23.9 in the drawing", 0.15),
        d=X_(8.0, FIVE + "+TOP", JOINT + "; 7.85 in the drawing", 0.15),
        h=X_(2.9, FIVE, "far edges in four slanted photos", 0.3),
    ),
    look=dict(type="button", shape="rect", corner_r=0.8, cap_color=SOFTW),
    dims=dict(
        corner_r=X_(0.8, "TOP+YSCR", None, 0.15),
        edge_r=X_(0.3, "YSCR+RLA", None, 0.15),
        glass_opening_w=X_(24.85, "TOP", None, 0.15),
        glass_opening_d=X_(8.75, "TOP", None, 0.15),
        glass_opening_corner_r=X_(1.2, "TOP+YSCR", None, 0.3),
        pitch=D_(28.0, "the same as the knobs", 0.03),
    ),
    profile=dict(
        what="flat clear key with upright sides",
        c="photo",
        src=FIVE + "+YSCR",
        tol=0.2,
        base="the plate",
        solids=[dict(inset=[[0, -1.6], [0, 2.6], [0.08, 2.78], [0.3, 2.9]], w=24.0, d=8.0, r=0.8)],
    ),
    material="milky plastic, lets light through",
    colour=SOFTW,
    finish="smooth, half matt; old keys turn yellow",
    light=dict(
        colour="#ffffff", where="the whole key, white, bright or dim; the edge of the glass round a lit key glows pale blue"
    ),
    motion=PUSH(0.5),
    mount="from below through an opening of the glass",
    detail=["no print", "stands 2.9 mm above the glass: higher than the black keys"],
    refs=[
        R_("YSCR", "unlit, very close"),
        R_("RLA", "from behind: side walls and glow", 206, 14, r=16),
        R_("RAB", "from behind above", 206, 14, r=30, r2=12),
        R_("TOP", "lit and unlit ones", 192, 14, r=112, r2=12),
        R_("OFF", "all off", 192, 14, r=112, r2=12),
        R_("G170", "number 12 of the control section"),
    ],
    build=[
        "Rounded box 24.0 x 8.0, corner radius 0.8, top 2.9 mm above the plate, edge rounded by 0.3 mm; the opening is cut in the glass."
    ],
)
KEYM = dict(
    material="plastic with a black lacquer; the words are left out of the lacquer and lit from below (BON, MRAD)",
    colour=KEYC,
    finish="satin, very fine grain, a trace lighter and smoother than the plate",
    motion=PUSH(0.5),
    mount="from below through its opening",
)
KEYL = dict(colour="#ffffff", where="only the words: bright, dim or off; off they stay readable as grey-blue letters (#4d5862)")


def key(id, name, w, d, ow, od, wsrc, refs, extra=()):
    P.part(
        id,
        name,
        "button",
        dict(w=X_(w, "TOP+" + FIVE, wsrc, 0.1), d=X_(d, "TOP+" + FIVE, wsrc, 0.1), h=X_(1.96, FIVE, JOINT, 0.15)),
        look=dict(type="button", shape="rect", corner_r=0.8, cap_color=KEYC),
        dims=dict(
            corner_r=X_(0.8, "TOP", "0.75 to 0.88", 0.1),
            edge_r=X_(0.2, "KNB+PDC", "fine bright line round the top", 0.1),
            opening_w=X_(ow, "TOP+KNB", None, 0.1),
            opening_d=X_(od, "TOP+KNB", None, 0.1),
            opening_corner_r=X_(1.15, "TOP", "1.03 to 1.26", 0.15),
            gap=X_(0.43, "TOP+KNB", None, 0.08),
        ),
        profile=dict(
            what="flat key with upright sides, a small rounding at the top edge, equal round corners",
            c="photo",
            src=FIVE + "+KNB",
            tol=0.12,
            base="the plate",
            solids=[dict(inset=[[0, -1.6], [0, 1.76], [0.04, 1.87], [0.2, 1.96]], w=w, d=d, r=0.8)],
        ),
        light=KEYL,
        **KEYM,
        refs=refs,
        build=[
            f"Rounded box {w} x {d}, corner radius 0.8, top 1.96 mm above the plate, top edge rounded by 0.2 mm.",
            "Words as flush windows in the lacquer: emissive when lit, grey-blue when off.",
            *extra,
        ],
    )


FITK = JOINT + " on all keys of this kind"
key(
    "key_small",
    "Small key",
    24.2,
    8.16,
    25.06,
    9.09,
    FITK,
    [
        R_("KNB", "close: PERFORM", 78, 174.5, r=15),
        R_("TOP", "straight from above", 36, 78, r=28, r2=22),
        R_("G5", "maker photo, close"),
        R_("RLA", "CHANNEL and PLUG-IN from behind", 36, 14, r=28, r2=9),
        R_("OFF", "off", 36, 84, r=28, r2=12),
        R_("G170", "keys 1, 2, 7 to 11"),
    ],
)
key(
    "key_large",
    "Large key",
    24.2,
    14.16,
    25.06,
    14.99,
    FITK,
    [
        R_("PDC", "close", 106, 275.5, r=16),
        R_("TOP", "straight from above", 64, 275.5, r=56, r2=10),
        R_("B82", "transport keys, lit"),
        R_("OFF", "off", 150, 212, r=14, r2=70),
        R_("RLA", "ARRANGER, MIXER from behind", 36, 40, r=28, r2=18),
        R_("G176", "transport section"),
    ],
)
key(
    "key_repeat",
    "NOTE REPEAT key",
    24.2,
    20.16,
    25.0,
    21.1,
    JOINT,
    [
        R_("TOP", "straight from above", 106, 136.5, r=14, r2=12),
        R_("KNB", "close", 106, 136.5, r=16),
        R_("OBL", "from the front left", 106, 136.5, r=18),
        R_("G173", "number 1 of the performance section"),
    ],
)
key(
    "key_wide",
    "Wide key over the pads",
    32.2,
    8.16,
    33.0,
    9.1,
    FITK,
    [
        R_("TOP", "straight from above", 240, 130.5, r=74, r2=7),
        R_("OBR", "from the front right", 294, 130.5, r=20, r2=8),
        R_("RAB", "from behind", 294, 130.5, r=20, r2=8),
        R_("OFF", "off", 240, 130.5, r=74, r2=8),
        R_("G178", "numbers 10 to 13"),
    ],
)

# ---- touch strip ----------------------------------------------------------------------------------------------------------
SD = 0.8  # depth of the strip
strip = [
    dict(box=[107.2, 13.0, 0.8], at=[0, 0, -1.6 - 0.0]),
    dict(pts=[[-53.6, -1.6], [-53.6, 0], [-49.4, -SD], [-49.4, -1.6]], d=13.0),
    dict(pts=[[49.2, -1.6], [49.2, -SD], [53.6, 0], [53.6, -1.6]], d=13.0),
    dict(side=[[-6.5, -1.6], [-6.5, 0], [-6.0, -SD], [-6.0, -1.6]], w=107.2),
    dict(side=[[5.8, -1.6], [5.8, -SD], [6.5, 0], [6.5, -1.6]], w=107.2),
]
P.part(
    "touch_strip",
    "Smart Strip",
    "strip",
    dict(
        w=X_(107.2, "TOP+PDC", "x 10.3 to 117.5, outer line", 0.3),
        d=X_(13.0, "TOP+PDC", "from 187.0 to 200.0 down the plate", 0.2),
        h=est(1.6, "thickness of the plate; the visible depth is recess_depth", 0.4),
    ),
    look=dict(type="touch_strip", shape="rect", color=PLATE, flush=False),
    dims=dict(
        recess_depth=est(SD, "shading of the edges only", 0.4),
        floor_w=X_(98.6, "TOP+PDC", "x 14.5 to 113.1", 0.4),
        floor_d=X_(11.8, "TOP+PDC", "from 187.5 to 199.3", 0.25),
        end_ramp=X_(4.2, "TOP+PDC+KNB", "the floor runs out to both ends in a flat slope", 0.4),
        opening_w=X_(107.2, "TOP+PDC", None, 0.3),
        opening_d=X_(13.0, "TOP+PDC", None, 0.2),
        opening_corner_r=X_(0.4, "TOP", None, 0.2),
    ),
    profile=dict(
        what="shallow trough: short steep rear side, short front side, two flat ramps at the ends",
        c="photo",
        src="TOP+PDC+KNB",
        tol=0.3,
        base="the plate",
        solids=strip,
    ),
    material="the painted plate itself, pressed or milled down",
    colour=PLATE,
    finish="same fine satin grain as the plate",
    motion=dict(kind="touch", axis="x", note="one or two fingers, does not move"),
    mount="sensor under the floor (hidden)",
    detail=["no print on it; the row of 25 lights stands behind it on the plate"],
    refs=[
        R_("PDC", "whole strip", 64, 193, r=58, r2=10),
        R_("KNB", "its rear edge and front slope", 78, 192, r=16),
        R_("NSTRIP", "maker picture: sunk, sloped ends"),
        R_("G1", "maker photo"),
        R_("AFS", "finger on it"),
        R_("TOP", "straight from above", 64, 192, r=58, r2=10),
        R_("G173", "number 3 of the performance section"),
    ],
    build=[
        "Sink a field 107.2 x 13.0 mm into the plate; floor 98.6 x 11.8 mm; ends as flat ramps 4.2 mm long, long sides steep.",
        "Same paint as the plate.",
    ],
)
P.part(
    "strip_light",
    "Light of the Smart Strip",
    "led",
    dict(dia=X_(1.05, "TOP+PDC+KNB", None, 0.1), h=est(0.6, "light guide below the surface", 0.4)),
    look=dict(type="led"),
    dims=dict(opening_dia=X_(1.05, "TOP+PDC+KNB", None, 0.1), pitch=X_(4.0, "TOP+DRAW", "25 on 96.0 mm", 0.02)),
    profile=dict(
        what="small light guide a little below the plate",
        c="photo",
        src="PDC+KNB",
        tol=0.15,
        base="the plate",
        solids=[dict(cyl=[1.05, 0.6], at=[0, 0, -0.9], colour="#ff2a2a", glow=1.0)],
    ),
    material="round hole in the plate, light guide below it",
    colour="#3a1214",
    finish="off it is a black hole",
    light=dict(
        colour="#ff2a2a",
        where="red in the touched range, white for the middle or the start mark; blue, green, yellow and others by mode",
    ),
    refs=[
        R_("KNB", "off, close: dark round holes", 78, 184.65, r=14, r2=5),
        R_("PDC", "close", 64, 184.65, r=52, r2=4),
        R_("TOP", "lit red, one turquoise", 64, 184.65, r=52, r2=4),
        R_("B87", "lit red with a white one"),
        R_("E286", "what the lights mean"),
    ],
    build=["Hole 1.05 mm through the plate; emissive disc 0.3 mm below the surface."],
)

# ---- knobs and encoder ----------------------------------------------------------------------------------------------------
KRZ = [
    [0, -1.5],
    [7.4, -1.5],
    [7.4, 0.06],
    [5.85, 1.45],
    [5.72, 1.9],
    [5.66, 3.0],
    [5.62, 4.5],
    [5.56, 8.0],
    [5.50, 10.5],
    [5.44, 14.0],
    [5.42, 15.28],
    [4.59, 16.11],
    [0, 16.11],
]


def grooved(rz, z0, z1, n, R, c, r):
    """the turned body below z0, above it the same body with round grooves; the grooves end round at the bottom"""
    cut = lambda a, b: [q for q in rz if a < q[1] < b]
    at = lambda z: next(
        round(p[0] + (q[0] - p[0]) * (z - p[1]) / (q[1] - p[1]), 3)
        for p, q in zip(rz[1:], rz[2:])
        if p[1] <= z <= q[1] and q[1] > p[1]
    )
    low = [q for q in rz if q[1] <= z0] + [[at(z0), z0], [0, z0]]
    out = [dict(rz=low)]
    steps = [(z0, z0 + 0.12, 0.45), (z0 + 0.12, z0 + 0.3, 0.8), (z0 + 0.3, z1, 1.0)]
    for a, b, f in steps:
        part = [[0, a], [at(a), a]] + cut(a, b) + ([[0, b]] if b >= z1 else [[at(b), b], [0, b]])
        out.append(
            dict(xy=hollow(n, r, R * f, c + R * (1 - f) * 0.8), h=round(b - a, 3), at=[0, 0, round(a, 3)], within=dict(rz=part))
        )
    return out


P.part(
    "knob",
    "Display knob, endless and touch sensitive",
    "knob",
    dict(
        dia=X_(11.4, FIVE + "+KNB", "body near its foot; 11.0 at the top", 0.1),
        h=X_(16.11, FIVE, "flat top above the plate, eight knobs in five photos", 0.1),
    ),
    look=dict(
        type="knob",
        style="fluted no_pointer",
        cap_color=KNOBC,
        body_color=KNOBC,
        ribs=24,
        profile_rz=[q for q in KRZ if q[1] >= 0],
    ),
    dims=dict(
        skirt_dia=X_(14.8, FIVE, "foot collar", 0.12),
        collar_height=X_(1.45, "KNB+" + FIVE, "cone of about 43 degrees up to the body", 0.15),
        top_dia=X_(9.18, FIVE, "flat top", 0.1),
        chamfer=X_(0.83, FIVE, "45 degrees at the top edge", 0.08),
        body_dia_at_10_mm=X_(11.0, FIVE, None, 0.1),
        grooves=X_(24, "TOP+KNB+RAB", "counted, 15 degrees each", 0.5),
        groove_w=X_(0.75, "KNB", None, 0.1),
        groove_depth=X_(0.38, "KNB+TOP", None, 0.08),
        grooves_from=X_(8.15, "KNB+RAB", "round lower ends", 0.15),
        opening_dia=X_(16.8, "TOP+KNB", "16.72 to 16.86", 0.1),
        pitch=D_(28.0, None, 0.03),
    ),
    profile=dict(
        what="slim, very slightly tapered body on a cone collar; upper half with 24 round grooves that run through the chamfer; flat top",
        c="photo",
        src=FIVE + "+KNB",
        tol=0.08,
        base="the plate",
        solids=grooved(KRZ, 8.02, 16.11, 24, 0.375, 5.49, 5.7),
    ),
    material="hard plastic; no rubber coat (BON)",
    colour=KNOBC,
    finish="satin, even fine grain; lower ends of the grooves catch the light as a ring of bright dots",
    motion=dict(kind="turn", axis="z", range_deg="endless", touch="senses the finger (E107)"),
    mount="pushed on an encoder shaft; the collar lies in a round opening, flush with the plate, with a dark gap of 1 mm round it",
    detail=["no pointer, no mark, no light"],
    refs=[
        R_("KNB", "close, 14 px per mm", 94.05, 108.3, r=12),
        R_("RAB", "from behind with its mirror image in the glass", 290, 108.3, r=14),
        R_("TOP", "straight from above", 122, 108.3, r=10),
        R_("G4", "maker photo"),
        R_("NKNOB", "maker picture, 3,200 px"),
        R_("B20", "side outline from the front"),
        R_("OFF", "real unit, off", 290, 108.3, r=14),
        R_("G172", "number 14 of the control section"),
    ],
    build=[
        "Turn the outline (radius, height): 7.4 at 0.06, 5.85 at 1.45, 5.66 at 3, 5.56 at 8, 5.44 at 14, 5.42 at 15.28, 4.59 at 16.11.",
        "24 round grooves 0.75 wide and 0.38 deep from 8.15 mm up through the chamfer; lower ends round.",
        "Plastic, roughness 0.4, fine bump.",
    ],
)
ERZ = [
    [0, -1.5],
    [12.4, -1.5],
    [12.4, -0.14],
    [10.5, 1.27],
    [10.42, 2.0],
    [10.37, 4.0],
    [10.30, 7.0],
    [10.24, 10.0],
    [10.2, 12.99],
    [9.29, 13.9],
    [6.67, 13.33],
    [0, 13.33],
]
P.part(
    "encoder",
    "4-D encoder: turn, push, four ways",
    "encoder",
    dict(dia=X_(20.8, FIVE + "+KNB", "body near its foot; 20.4 at the top", 0.12), h=X_(13.9, FIVE, "rim above the plate", 0.12)),
    look=dict(type="encoder", style="fluted no_pointer", cap_color=KNOBC, body_color=KNOBC, ribs=43),
    dims=dict(
        skirt_dia=X_(24.8, FIVE, "foot collar", 0.15),
        collar_height=X_(1.27, "KNB+" + FIVE, "cone of about 37 degrees", 0.2),
        rim_dia=X_(18.58, FIVE, "highest edge", 0.1),
        hollow_floor_dia=X_(13.34, "KNB+TOP", None, 0.25),
        hollow_depth=X_(0.57, "KNB+" + FIVE, "cone down to a flat floor", 0.15),
        chamfer=X_(0.91, FIVE, "45 degrees outside the rim", 0.1),
        grooves=X_(43, "TOP+KNB", "counted, 8.37 degrees each", 0.5),
        groove_w=X_(0.75, "KNB", None, 0.1),
        groove_depth=X_(0.27, "KNB", None, 0.08),
        grooves_from=X_(5.87, "KNB", None, 0.15),
        opening_dia=X_(27.45, "TOP+KNB", "27.3 to 27.5", 0.12),
    ),
    profile=dict(
        what="wide cap on a cone collar, 43 round grooves in the upper part, chamfer, thin rim, flat hollow top",
        c="photo",
        src=FIVE + "+KNB",
        tol=0.1,
        base="the plate",
        solids=grooved(ERZ, 5.77, 13.9, 43, 0.395, 10.49, 10.6),
    ),
    material="hard plastic",
    colour=KNOBC,
    finish="satin, fine grain; the hollow top looks a little lighter (#3a393e in OFF)",
    motion=dict(
        kind="turn, push and tilt",
        axis="z",
        range_deg="endless",
        travel_mm=est(0.5, "push, not measured", 0.3),
        tilt_deg=est(3.0, "four ways like a small joystick (G172); the wide 1.3 mm gap round the collar leaves room for it", 2),
    ),
    mount="on a joystick encoder; the collar lies in a round opening with a dark gap of 1.3 mm",
    detail=["no pointer and no mark"],
    refs=[
        R_("KNB", "close", 36.05, 142.55, r=20),
        R_("G3", "maker photo with its lights"),
        R_("TOP", "straight from above", 36.05, 142.55, r=19),
        R_("OBL", "from the front left", 36.05, 142.55, r=20),
        R_("RLA", "from behind", 36.05, 142.55, r=20),
        R_("OFF", "real unit, off", 36.05, 142.55, r=20),
        R_("E41", "what it does"),
    ],
    build=[
        "Turn the outline (radius, height): 12.4 at -0.14, 10.5 at 1.27, 10.37 at 4, 10.24 at 10, 10.2 at 12.99, rim 9.29 at 13.9, then inside down to 6.67 at 13.33 and flat.",
        "43 round grooves 0.75 wide and 0.27 deep from 5.87 mm up through the chamfer.",
    ],
)
P.part(
    "encoder_light",
    "Direction light of the encoder",
    "led",
    dict(
        dia=X_(1.05, "TOP+KNB", "hole; the lit spot looks 1.2 to 1.4 wide", 0.2), h=est(0.6, "light guide below the surface", 0.4)
    ),
    look=dict(type="led"),
    dims=dict(opening_dia=X_(1.05, "TOP+KNB", None, 0.2)),
    profile=dict(
        what="small light guide a little below the plate",
        c="photo",
        src="KNB+G3",
        tol=0.2,
        base="the plate",
        solids=[dict(cyl=[1.05, 0.6], at=[0, 0, -0.9], colour="#dff0ff", glow=1.0)],
    ),
    material="round hole in the plate, light guide below it",
    colour="#2a3036",
    finish="off it is a dark hole",
    light=dict(colour="#dff0ff", where="white or blue; lit for each way the encoder can be moved"),
    refs=[
        R_("G3", "lit, maker photo"),
        R_("KNB", "close", 52.7, 142.6, r=8),
        R_("TOP", "straight from above", 36, 142.6, r=20),
        R_("AFS", "lit blue"),
        R_("E41", "what they mean"),
    ],
    build=["Hole 1.05 mm; emissive disc 0.3 mm below the surface."],
)

# ---- glass and screens ----------------------------------------------------------------------------------------------------
GX0, GX1, GV1 = 74.9, 310.6, 95.3
GXC, GVC, GW, GD = round((GX0 + GX1) / 2, 2), round(GV1 / 2, 2), round(GX1 - GX0, 2), GV1
SOFTX = [round(94.6 + 28.0 * i, 2) for i in range(8)]
SOFTV = 14.15
SCREENS = dict(display_left=(136.35, 61.4), display_right=(248.35, 61.6))
SW_, SH_ = 94.7, 53.9
wins = [rr(SW_ + 0.3, SH_ + 0.3, 0.3, x - GXC, v - GVC) for x, v in SCREENS.values()]
keysin = [rr(24.85, 8.75, 1.2, x - GXC, SOFTV - GVC) for x in SOFTX]
P.part(
    "glass",
    "Glass over screens and Buttons",
    "lens",
    dict(
        w=X_(GW, "TOP", "x 74.9 to 310.6; 235.6 in the drawing", 0.3),
        d=X_(GD, "TOP", "95.3 down the plate; 94.1 in the drawing", 0.5),
        h=X_(1.5, "REAR+RLA", "its rear edge shows in the rear wall", 0.2),
    ),
    dims=dict(
        corner_r=X_(0.6, "TOP+RAB", "front corners; the rear edge is straight", 0.3),
        level_above_plate=X_(0.1, "RLA+RAB", "flush", 0.12),
        opening_w=X_(GW + 0.3, "TOP", "dark line round the glass", 0.3),
        opening_d=X_(GD + 0.15, "TOP", None, 0.5),
        opening_corner_r=X_(0.7, "TOP", None, 0.3),
        key_opening=[X_(24.85, "TOP", None, 0.15), X_(8.75, "TOP", None, 0.15)],
    ),
    profile=dict(
        what="clear sheet with a black print behind it, two clear windows, eight openings",
        c="photo",
        src="TOP+REAR+RLA+YSCR",
        tol=0.3,
        base="1.4 mm below the plate",
        solids=[
            dict(xy=rr(GW, GD, 0.6), holes=wins + keysin, h=0.7, colour="#030304"),
            dict(xy=rr(GW, GD, 0.6), holes=keysin, h=0.8, at=[0, 0, 0.7], colour="#0a0a0c", alpha=0.18),
        ],
    ),
    material="clear sheet (glass or acrylic: no source says which), black print on its back",
    colour=GLASS,
    finish="high gloss: sharp mirror images of the knobs and keys",
    mount="let into the plate flush; its rear edge is open and forms the upper 1.5 mm of the rear wall between x 74.9 and 310.6",
    light=dict(
        colour="#dff1ff",
        where="only by leak: the rear edge glows white behind lit Buttons, with dark gaps of 3.5 mm between them",
    ),
    detail=["the print is as black as the glass: with the screens off only a trace of the windows shows"],
    refs=[
        R_("RAB", "gloss, mirror images, edge", 192, 48, r=120, r2=50),
        R_("RLA", "rear edge open to the back", 206, 2, r=60, r2=10),
        R_("TOP", "straight from above", 192, 48, r=120, r2=50),
        R_("YSCR", "very close, off"),
        R_("KNB", "front left corner", 76, 94, r=12),
        R_("REAR", "rear edge, straight"),
        R_("G4", "maker photo: edge"),
    ],
    build=[
        "Clear sheet 0.8 mm (roughness 0.02) over a black layer with two windows; both with the eight key openings.",
        "Leave the rear edge open: it is seen from behind as a thin line that lights up behind lit keys.",
    ],
    unknown=["glass or acrylic"],
)
P.part(
    "display",
    "Colour screen 480 x 272",
    "display",
    dict(
        w=X_(SW_, "TOP+RAB", "x 89.0 to 183.7 and 201.0 to 295.7", 0.3),
        d=X_(SH_, "TOP+RAB", None, 0.3),
        h=est(0.3, "only its face shows", 0.1),
    ),
    look=dict(
        type="display", style="lcd", pixels=[480, 272], pixel_pitch_mm=0.1974, corner_r=0.1, accent="#ffffff", off="#1a1b1f"
    ),
    dims=dict(
        pixels=[pub(480, "MRAD", None, 0), pub(272, "MRAD", None, 0)],
        pixel_pitch=X_(0.1974, "TOP", "94.7 / 480", 0.001),
        depth_below_glass_face=est(1.3, "behind the sheet", 0.6),
    ),
    profile=dict(what="flat panel", c="photo", src="TOP", tol=0.3, solids=[dict(box=[SW_, SH_, 0.3], colour="#6c7078")]),
    material="LCD with a white backlight",
    colour="#6c7078",
    finish="off: dark grey, clearly lighter than the glass round it (#767a81 in studio light)",
    light=dict(colour="#ffffff", where="picture; white and light grey lines on black, areas in the colour of the group"),
    refs=[
        R_("NSCR", "contents, pixel for pixel"),
        R_("TOP", "lit", 192, 61.5, r=106, r2=30),
        R_("AFD", "very close: sharpness"),
        R_("OFF", "off", 192, 61.5, r=106, r2=30),
        R_("YSCR", "off, close"),
        R_("G170", "number 13 of the control section"),
    ],
    build=[
        "Emissive picture 480 x 272 at 94.7 x 53.9 mm, 1.3 mm below the glass face; off: grey #1a1b1f to #6c7078 by the light on it."
    ],
)

# ---- rear wall ------------------------------------------------------------------------------------------------------------
NI_ = "#c9cacb"
P.part(
    "jack",
    "6.35 mm jack socket",
    "socket",
    dict(dia=X_(8.0, "REAR+RLA", "bright metal bush", 0.15), protrude=X_(0.0, "RLA+AFR", "about flush with the wall", 0.2)),
    look=dict(type="socket", style="jack_6_35 metal"),
    dims=dict(
        wall_opening_dia=X_(10.5, "REAR", None, 0.15),
        bush_inner_dia=X_(7.17, "REAR", "inner edge of the bright ring", 0.15),
        bore=est(6.5, "the usual bore of a 6.35 mm socket", 0.15),
    ),
    profile=dict(
        what="thin bright metal ring in a wider black round opening",
        c="photo",
        src="REAR+RLA+AFR",
        tol=0.2,
        base="outside of the rear wall",
        solids=[
            dict(rz=ring([4.0, -4], [5.6, -4], [5.6, -1.7], [4.0, -1.7]), colour="#0b0b0c"),
            dict(rz=ring([3.3, -12], [4.0, -12], [4.0, -0.15], [3.85, 0], [3.6, 0], [3.3, -0.35]), colour=NI_, metal=True),
            dict(cyl=[8.0, 0.5], at=[0, 0, -12.5], colour="#060607"),
        ],
    ),
    material="nickel-plated bush, black plastic body",
    colour=NI_,
    finish="bright metal ring, black inside",
    standard="6.35 mm TRS jack",
    refs=[
        R_("RLA", "close", 152.85, 0, r=10, r2=3, n=-23.5),
        R_("REAR", "straight from behind"),
        R_("AFR", "used unit, 4,032 px"),
        R_("NREAR", "maker picture"),
        R_("G184", "what each socket is"),
    ],
    build=["Opening 10.5 mm in the wall; metal ring 8.0 / 7.2 mm flush in it; black between and inside."],
)
PIN = lambda a: dict(at=[round(4.75 * math.sin(math.radians(a)), 3), round(4.75 * math.cos(math.radians(a)), 3)], a=a)
P.part(
    "midi",
    "MIDI socket, 5-pin DIN",
    "socket",
    dict(
        dia=X_(14.0, "REAR", "black ring of the socket", 0.2),
        protrude=X_(-3.0, "RLA+RAB", "the face lies about 3 mm deep in its opening", 0.7),
    ),
    look=dict(type="socket", style="din_5"),
    dims=dict(
        wall_opening_dia=X_(17.3, "REAR", None, 0.2),
        insert_dia=X_(11.8, "REAR", None, 0.2),
        pins=pub(5, "G184", None, 0),
        pin_circle_dia=est(
            9.5, "the usual 5-pin DIN pattern: holes on 180 degrees, 45 degrees apart; RLA shows the same picture", 0.3
        ),
        key_slot_w=X_(2.2, "RLA+AFR", "square notch at the top", 0.4),
    ),
    profile=dict(
        what="dark grey insert with five keyhole slots and a notch at the top, in a black ring, set deep in a round opening",
        c="photo",
        src="REAR+RLA+AFR",
        tol=0.3,
        base="outside of the rear wall",
        solids=[
            dict(rz=ring([7.0, -12], [8.75, -12], [8.75, -3.4], [7.0, -3.4]), colour="#101012"),
            dict(rz=ring([6.2, -12], [7.0, -12], [7.0, -3.0], [6.2, -3.0]), colour="#0b0b0c"),
            dict(rz=ring([5.9, -12], [6.3, -12], [6.3, -4.6], [5.9, -4.6]), colour="#050506"),
            dict(cyl=[11.8, 8.0], at=[0, 0, -11.4], colour="#2c2e33"),
        ]
        + [
            dict(box=[1.0, 2.6, 3.0], at=[PIN(a)["at"][0], PIN(a)["at"][1], -5.4], turn=-a, cut=True)
            for a in (-90, -45, 0, 45, 90)
        ]
        + [
            dict(
                cyl=[1.7, 3.0],
                at=[round(4.2 * math.sin(math.radians(a)), 3), round(4.2 * math.cos(math.radians(a)), 3), -5.4],
                cut=True,
            )
            for a in (-90, -45, 0, 45, 90)
        ]
        + [dict(box=[2.2, 2.4, 3.0], at=[0, -5.0, -5.4], cut=True)],
    ),
    material="black and dark grey plastic",
    colour="#2c2e33",
    finish="satin; the walls of the deep opening shine in side light",
    standard="5-pin DIN socket, 180 degrees",
    refs=[
        R_("RLA", "close", 101.8, 0, r=22, r2=3, n=-20),
        R_("AFR", "used unit, close"),
        R_("REAR", "straight from behind"),
        R_("NREAR", "maker picture"),
        R_("G184", "number 8"),
    ],
    build=[
        "Round opening 17.3 mm; ring 14.0 mm and insert 11.8 mm at 3 mm depth; five keyhole slots on the lower half, notch at the top."
    ],
    unknown=["exact depth of the insert (2.5 to 3.7 mm)"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=X_(9.9, "REAR", "x 46.0 to 55.9: its metal frame deep in the opening", 0.4),
        hgt=X_(8.6, "REAR", None, 0.4),
        protrude=X_(-4.5, "RLA+AFR", "the socket stands deep behind the wall", 1.5),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        wall_opening=[X_(13.4, "REAR", "x 43.2 to 56.6", 0.2), X_(12.2, "REAR", "z -18.7 to -30.9 from the plate", 0.2)],
        opening_r=X_(0.7, "REAR+RLA", None, 0.3),
    ),
    profile=dict(
        what="orange-red plastic insert in a metal frame, set deep, nearer to the right edge of the opening as seen from the rear left",
        c="photo",
        src="REAR+RLA+AFR",
        tol=0.6,
        base="outside of the rear wall",
        solids=[
            dict(xy=rr(14.2, 13.0, 0.8), holes=[rr(10.4, 9.1, 0.3, 0, 0)], h=0.8, at=[-1.05, -0.8, -5.4], colour="#0c0c0d"),
            dict(
                xy=rr(9.9, 8.6, 0.3),
                holes=[[[-4.3, 3.7], [4.3, 3.7], [4.3, -1.9], [2.6, -3.7], [-2.6, -3.7], [-4.3, -1.9]]],
                h=12,
                at=[0, 0, -16.5],
                colour="#d4512f",
            ),
            dict(box=[5.6, 3.1, 9.0], r=0.2, at=[0, 0.3, -15.5], colour="#e2603a"),
            dict(box=[9.0, 7.8, 0.6], at=[0, 0, -16.6], colour="#1a0b08"),
        ],
    ),
    material="orange-red plastic, metal frame, black body",
    colour="#d4512f",
    finish="satin orange, bright metal edge",
    standard="USB 2.0 type B receptacle",
    refs=[
        R_("AFR", "close, 4,032 px"),
        R_("RLA", "close", 50, 0, r=11, r2=3, n=-24.8),
        R_("REAR", "straight from behind"),
        R_("UREAR", "used unit"),
        R_("WREAR", "number 10"),
    ],
    build=["Opening 13.4 x 12.2 mm; behind it at about 4.5 mm the socket with an orange tongue."],
    unknown=["depth of the socket: 3 to 6 mm"],
)
P.part(
    "dc_jack",
    "Power socket 15 V",
    "socket",
    dict(w=X_(9.7, "REAR", None, 0.2), hgt=X_(11.6, "REAR", None, 0.2), protrude=X_(0.0, "RLA+AFR", "flush", 0.2)),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=X_(6.6, "REAR+AFR", None, 0.3),
        hole_above_middle=X_(1.15, "REAR", None, 0.3),
        pin_dia=est(2.1, "the usual centre pin of a 5.5 mm socket", 0.3),
        wall_opening=[X_(9.9, "REAR"), X_(11.8, "REAR")],
    ),
    profile=dict(
        what="black block flush in a square opening with a fine gap, round hole with a pin",
        c="photo",
        src="REAR+RLA+AFR",
        tol=0.3,
        base="outside of the rear wall",
        solids=[
            dict(box=[9.5, 11.4, 10.0], r=0.3, at=[0, 0, -10.0], colour="#17181a"),
            dict(cyl=[6.6, 9.0], at=[0, -1.15, -8.5], cut=True),
            dict(cyl=[2.1, 6.5], at=[0, -1.15, -8.5], bevel=0.5, colour="#d8d3c8", metal=True),
        ],
    ),
    material="black plastic, metal pin",
    colour="#17181a",
    finish="satin black, bright pin",
    standard="DC barrel socket, plus inside (sign beside it)",
    refs=[
        R_("AFR", "close, 4,032 px"),
        R_("RLA", "close", 34.7, 0, r=9, r2=3, n=-25),
        R_("REAR", "straight from behind"),
        R_("G184", "number 11"),
    ],
    build=["Block 9.5 x 11.4 flush in the wall; hole 6.6 mm, its middle 1.15 mm above the middle of the block; pin 2.1 mm."],
)
P.part(
    "power_key",
    "Power key",
    "button",
    dict(
        dia=X_(11.35, "REAR+RLA", None, 0.15),
        protrude=X_(3.0, "AFR", "when off; pressed in (on) it is flush, as in RLA and REAR", 0.8),
    ),
    look=dict(type="button", shape="round", cap_color="#212226"),
    dims=dict(
        wall_opening_dia=X_(12.5, "REAR", None, 0.2),
        dish_dia=X_(15.26, "REAR+RLA", "round dish pressed into the wall round the opening", 0.25),
        dish_depth=est(0.5, "shading of the slope only", 0.3),
        edge_r=X_(0.7, "AFR", None, 0.3),
        protrude_on=X_(-0.2, "RLA+REAR", "unit switched on", 0.3),
    ),
    profile=dict(
        what="round flat cap with a rounded edge",
        c="photo",
        src="AFR+RLA+REAR",
        tol=0.3,
        base="outside of the rear wall",
        solids=[dict(rz=[[0, -5], [5.675, -5], [5.675, 2.3], [5.45, 2.75], [5.0, 3.0], [0, 3.0]])],
    ),
    material="hard plastic",
    colour="#212226",
    finish="satin",
    motion=dict(kind="latching push", axis="y", travel_mm=X_(3.2, "AFR+RLA", "stands out when off, flush when on", 0.8)),
    mount="through a round opening with a sloped dish round it",
    detail=["no sign, no light"],
    refs=[
        R_("RLA", "pressed in: unit on", 17.83, 0, r=10, r2=3, n=-24.7),
        R_("AFR", "standing out: unit off"),
        R_("REAR", "straight from behind"),
        R_("UREAR", "used unit"),
        R_("G184", "number 12"),
    ],
    build=["Cap 11.35 mm in an opening of 12.5 mm; dish 15.3 mm wide round it; 3 mm out when off, flush when on."],
)
P.part(
    "rear_knob",
    "Rear level knob",
    "knob",
    dict(
        dia=X_(7.9, "REAR+RAB+RLA", "at the wall; 7.8 near its end", 0.15),
        protrude=X_(7.2, "RAB+RLA+TOP", "flat end in front of the wall", 0.3),
    ),
    look=dict(type="knob", style="small pointer", cap_color="#1f2023", body_color="#1f2023"),
    dims=dict(
        wall_opening_dia=X_(12.35, "REAR", None, 0.15),
        foot_ring_dia=X_(10.6, "REAR+RAB", "bright line of a sunk ring round the foot", 0.3),
        end_dia=X_(6.9, "REAR+RAB", "flat end", 0.2),
        pointer_w=X_(1.3, "REAR+RLA", None, 0.3),
        pointer_out=X_(0.55, "REAR+RLA", "beyond the round of the cap", 0.2),
    ),
    profile=dict(
        what="small round cap with a rounded end edge and one little block at its rim as pointer; it stands in a sunk ring",
        c="photo",
        src="REAR+RAB+RLA+AFR",
        tol=0.25,
        base="outside of the rear wall",
        solids=[
            dict(rz=ring([4.0, -3], [5.6, -3], [5.3, -1.0], [4.6, -1.0], [4.0, -1.3]), colour="#26272b"),
            dict(rz=[[0, -3], [3.95, -3], [3.95, 0], [3.9, 6.45], [3.75, 6.9], [3.45, 7.2], [0, 7.2]]),
            dict(box=[1.3, 1.6, 1.0], at=[0, -3.65, 5.7]),
        ],
    ),
    material="hard plastic",
    colour="#1f2023",
    finish="satin, fine grain",
    motion=dict(
        kind="turn",
        axis="y",
        range_deg=est(300, "usual for a level control; the minus and plus signs stand at 7 and 5 o'clock", 20),
    ),
    mount="on a potentiometer shaft in a round opening of the wall",
    refs=[
        R_("RAB", "from behind above", 257, 0, r=10, r2=6, n=-23.8),
        R_("RLA", "pointer block", 257, 0, r=10, r2=8, n=-23.8),
        R_("REAR", "straight from behind"),
        R_("AFR", "used unit, close"),
        R_("B23", "unlit unit"),
        R_("G184", "numbers 1, 3 and 5"),
    ],
    build=[
        "Cap 7.9 to 7.8 mm, 7.2 mm out, end edge rounded by 0.45 mm; block 1.3 mm wide at the rim as pointer.",
        "The pointer in the pictures stands at about 7 o'clock seen from the rear (all three turned down).",
    ],
)

# ---- in the box and inside -------------------------------------------------------------------------------------------------
P.part(
    "sensor_sheet",
    "Pad sensor sheet (inside)",
    "other",
    dict(
        w=X_(140.0, "SENS+SENS2", "from the 36 mm pitch of its squares", 3.0),
        d=X_(140.0, "SENS+SENS2", None, 3.0),
        h=est(0.5, "clear film with black squares", 0.3),
    ),
    dims=dict(
        square=X_(31.0, "SENS2", "black squares", 1.5),
        hole_dia=X_(7.0, "SENS2", "round hole in each square", 1.5),
        pitch=D_(36.0, "must match the pads", 0.1),
    ),
    profile=dict(
        what="film with sixteen black squares, each with a round hole for the lamp",
        c="photo",
        src="SENS+SENS2",
        tol=1.5,
        solids=[
            dict(
                xy=rr(140, 140, 2.0),
                holes=[circle(3.5, -54 + 36 * a, -54 + 36 * b, 20) for a in range(4) for b in range(4)],
                h=0.2,
                colour="#9fa4a6",
                alpha=0.35,
            )
        ]
        + [
            dict(
                xy=rr(31, 31, 1.0, -54 + 36 * a, -54 + 36 * b),
                holes=[circle(3.5, -54 + 36 * a, -54 + 36 * b, 20)],
                h=0.2,
                at=[0, 0, 0.2],
                colour="#121214",
            )
            for a in range(4)
            for b in range(4)
        ],
    ),
    material="printed film, pressure sensitive",
    colour="#121214",
    finish="matt black on clear film",
    maker_part="NI-MK3-PADSENS (shop number)",
    refs=[("SENS", "the spare sheet"), ("SENS2", "the same lying flat")],
    build=["Hidden under the pads; only needed for a cut-away view."],
    unknown=["its depth under the plate"],
)
P.part(
    "power_supply",
    "Power supply from the box",
    "other",
    dict(
        w=est(43.0, "no size published; judged from the label and the plug in PSU", 6),
        d=est(75.0, "same", 8),
        h=est(32.0, "same", 6),
    ),
    dims=dict(volt=X_(15.0, "PSU", "label", 0), ampere=X_(1.2, "PSU", "label", 0)),
    profile=dict(what="rounded block with a swap plug", c="est", src="PSU", tol=8, solids=[dict(box=[43, 75, 32], r=6, bevel=2)]),
    material="plastic",
    colour="#141416",
    finish="satin black",
    maker_part="Hon-Kwang HK-AY-150A120-CP",
    refs=[("PSU", "supply with label and plug"), ("REAR", "the rating printed beside its socket")],
    build=["Not part of the unit; plug end 5.5 mm, plus inside."],
    unknown=["all sizes"],
)
P.part(
    "usb_cable",
    "USB cable from the box",
    "cable",
    dict(dia=est(4.5, "usual USB cable", 0.8), d=est(120.0, "drawn as a short piece; real length not found", 60)),
    profile=dict(what="short piece of round cable", c="est", src="CABLE", tol=2, path=[[0, -60, 2.3], [0, 60, 2.3]], dia=4.5),
    material="PVC",
    colour="#141416",
    finish="satin black",
    refs=[("CABLE", "whole cable with ferrite core"), ("OFF", "plugged in at the rear")],
    build=["Type A to type B with a ferrite core; draw as long as the scene needs."],
    unknown=["length"],
)

# ---- places ---------------------------------------------------------------------------------------------------------------
CX_, CY_ = W0 / 2, round(D0 / 2, 3)
Yp = lambda v: round(v * CT, 3)
at = lambda x, v: (
    D_(x, "grid of the drawing, the same on TOP within 0.08 mm"),
    D_(Yp(v), f"{v:g} down the plate, times cos 3.8 deg"),
)
P.place("case_walls", "case", CX_, CY_, 2.55, note="own axes from the middle of the plate in plan, up from the bottom edge")
P.place("top_cover", "cover", CX_, CY_, H0 - 1.6, parent="case")
U_ = lambda v: round(v - 2.41, 2)  # underside photo -> plan
P.place(
    "bottom_plate",
    "bottom",
    X_(160.19, "BOT"),
    X_(144.2, "BOT"),
    2.55,
    parent="case",
    note="outer face level with the lower edge of the walls",
)
for i, (x, v) in enumerate(((23.98, 21.35), (296.3, 21.35), (23.98, 271.9), (296.3, 271.9))):
    P.place("foot", f"foot_{i + 1}", X_(x, "BOT", None, 0.3), X_(U_(v), "BOT", None, 0.4), 0.0, parent="bottom")
SCR = [
    (314.5, 6.6),
    (181.5, 6.2),
    (5.7, 6.3),
    (314.4, 122.1),
    (5.9, 121.8),
    (128.45, 141.9),
    (128.42, 197.07),
    (5.9, 197.05),
    (240.2, 212.9),
    (314.2, 287.0),
    (132.0, 287.2),
    (6.1, 287.1),
]
for i, (x, v) in enumerate(SCR):
    P.place(
        "bottom_screw",
        f"screw_{i + 1}",
        X_(x, "BOT" if i != 6 else "GCB+UBOT", None if i != 6 else "hidden under the round sticker in BOT", 0.3),
        X_(U_(v), "BOT" if i != 6 else "GCB+UBOT", None, 0.4),
        2.65,
        face="bottom",
        parent="bottom",
    )
P.place(
    "type_label",
    "type_label",
    X_(195.75, "BOT", None, 0.3),
    X_(U_(162.7), "BOT", None, 0.4),
    2.56,
    face="bottom",
    parent="bottom",
)
P.place(
    "round_sticker",
    "round_sticker",
    X_(128.4, "BOT", None, 0.4),
    X_(U_(197.1), "BOT", None, 0.5),
    2.56,
    face="bottom",
    parent="bottom",
)

KIND = dict(small="key_small", large="key_large", xl="key_repeat", wide="key_wide")
COL = [22.05, 50.05, 78.05, 106.05]
SIDE = 150.05
PADX = [186.05, 222.05, 258.05, 294.05]
TXT = dict(
    channel=["CHANNEL", "MIDI"],
    plugin=["PLUG-IN", "Instance"],
    arranger=["ARRANGER"],
    mixer=["MIXER"],
    browser=["BROWSER", "+Plug-In"],
    sampling=["SAMPLING"],
    page_left=[],
    page_right=[],
    file=["FILE", "Save"],
    settings=["SETTINGS"],
    auto=["AUTO"],
    macro=["MACRO", "Set"],
    volume=["VOLUME", "[Velocity]"],
    swing=["SWING", "[Position]"],
    tempo=["TEMPO", "[Tune]"],
    note_repeat=["NOTE REPEAT", "Arp"],
    lock=["LOCK", "Ext Lock"],
    pitch=["PITCH"],
    mod=["MOD"],
    perform=["PERFORM", "FX Select"],
    notes=["NOTES"],
    restart=["RESTART", "Loop"],
    erase=["ERASE", "Replace"],
    tap=["TAP", "Metro"],
    follow=["FOLLOW", "Grid"],
    play=["PLAY"],
    rec=["REC", "Count-In"],
    stop=["STOP"],
    shift=["SHIFT"],
    fixed_vel=["FIXED VEL", "16 Vel"],
    scene=["SCENE", "Section"],
    pattern=["PATTERN"],
    events=["EVENTS"],
    variation=["VARIATION", "Navigate"],
    duplicate=["DUPLICATE", "Double"],
    select=["SELECT"],
    solo=["SOLO"],
    mute=["MUTE", "Choke"],
    pad_mode=["PAD MODE"],
    keyboard=["KEYBOARD"],
    chords=["CHORDS"],
    step=["STEP"],
)
KEYS = []


def k_(id, x, v, kind, group, ref):
    KEYS.append((id, x, v, kind, group, ref))


for (a, b), v, kd, n in (
    (("channel", "plugin"), 14.05, "small", (1, 2)),
    (("arranger", "mixer"), 33.1, "large", (3, 4)),
    (("browser", "sampling"), 51.1, "large", (5, 6)),
    (("page_left", "page_right"), 66.1, "small", (7, 7)),
    (("file", "settings"), 78.05, "small", (8, 9)),
    (("auto", "macro"), 90.05, "small", (10, 11)),
):
    k_(a, COL[0], v, kd, "control", f"control {n[0]}")
    k_(b, COL[1], v, kd, "control", f"control {n[1]}")
for n, v, r in (("volume", 130.5, 2), ("swing", 142.5, 3), ("tempo", 154.55, 4)):
    k_(n, COL[2], v, "small", "edit", f"edit {r}")
k_("note_repeat", COL[3], 136.5, "xl", "performance", "performance 1")
k_("lock", COL[3], 154.55, "small", "performance", "performance 2")
for i, n in enumerate(("pitch", "mod", "perform", "notes")):
    k_(n, COL[i], 174.5, "small", "performance", f"performance {i + 4}")
for i, n in enumerate(("restart", "erase", "tap", "follow")):
    k_(n, COL[i], 260.45, "small", "transport", f"transport {i + 4}")
for i, n in enumerate(("play", "rec", "stop", "shift")):
    k_(n, COL[i], 275.45, "large", "transport", f"transport {(1, 2, 3, 8)[i]}")
k_("fixed_vel", SIDE, 130.5, "small", "pad modes", "pads 14")
for i, n in enumerate(("scene", "pattern", "events", "variation", "duplicate", "select", "solo", "mute")):
    k_(n, SIDE, 149.5 + 18 * i, "large", "pad modes", f"pads {8 - i}")
for i, n in enumerate(("pad_mode", "keyboard", "chords", "step")):
    k_(n, PADX[i], 130.5, "wide", "pad modes", f"pads {10 + i}")
LIT = dict(play="#6fffe0", rec="#ffa3ae")
for id, x, v, kd, group, ref in KEYS:
    t = TXT[id]
    kw = dict(label=t[0], cap_text=t[0]) if t else dict(cap_icon="arrow_left" if id == "page_left" else "arrow_right")
    if len(t) > 1:
        kw["sublabel"] = t[1]
    if id in ("play", "rec", "stop"):
        kw["cap_icon"] = id
    P.put(
        KIND[kd],
        id,
        at(x, v),
        group,
        dict(page_left="Page left", page_right="Page right").get(id, " / ".join(t)),
        manual_ref=ref,
        light=LIT.get(id, "#ffffff"),
        **kw,
    )
for i, x in enumerate(SOFTX):
    P.put(
        "soft_key",
        f"button_{i + 1}",
        (
            X_(x, "TOP+OBR+OBL", "middle of the key: 0.55 right of the knob below it on this unit", 0.15),
            X_(Yp(SOFTV), "TOP+" + FIVE, "14.15 down the plate", 0.15),
        ),
        "control",
        f"Button {i + 1}",
        manual_ref="control 12",
        light="#ffffff",
    )
for i in range(8):
    P.put("knob", f"knob_{i + 1}", at(round(94.05 + 28 * i, 2), 108.3), "control", f"Knob {i + 1}", manual_ref="control 14")
P.put("encoder", "encoder", at(36.05, 142.5), "edit", "4-D encoder: turn, push, four ways", manual_ref="edit 1")
for n, x, v in (("up", 36.1, 126.0), ("down", 36.1, 159.1), ("left", 19.7, 142.6), ("right", 52.7, 142.6)):
    P.put(
        "encoder_light",
        f"encoder_light_{n}",
        (X_(x, "TOP+KNB"), X_(Yp(v), "TOP+KNB")),
        "edit",
        f"Direction light, {n}",
        manual_ref="edit 1",
    )
P.put(
    "touch_strip",
    "smart_strip",
    (X_(63.9, "TOP", None, 0.3), X_(Yp(193.5), "TOP", None, 0.2)),
    "performance",
    "Smart Strip",
    manual_ref="performance 3",
)
for i in range(25):
    P.put(
        "strip_light",
        f"strip_light_{i + 1}",
        (X_(round(16.2 + 4.0 * i, 2), "TOP+PDC"), X_(Yp(184.65), "TOP+PDC")),
        "performance",
        f"Strip light {i + 1}",
        manual_ref="performance 3",
    )
for i, n in enumerate("abcdefgh"):
    P.put(
        "group_pad",
        f"group_{n}",
        at(COL[i % 4], 219.6 + 18 * (i // 4)),
        "groups",
        f"Group {n.upper()}",
        label=n.upper(),
        cap_text=n.upper(),
        manual_ref="group keys",
    )
PADT = [
    "Undo",
    "Redo",
    "Step Undo",
    "Step Redo",
    "Quantize",
    "Quantize 50%",
    "Nudge <",
    "Nudge >",
    "Clear",
    "Clear Auto",
    "Copy",
    "Paste",
    "Semitone -",
    "Semitone +",
    "Octave -",
    "Octave +",
]
for i, t in enumerate(PADT):
    P.put(
        "pad",
        f"pad_{i + 1}",
        at(PADX[i % 4], 266.5 - 36 * (i // 4)),
        "pads",
        f"Pad {i + 1}",
        label=str(i + 1),
        sublabel=t,
        manual_ref="pads 9",
    )
P.place("glass", "glass", X_(GXC, "TOP", None, 0.3), X_(Yp(GVC), "TOP", None, 0.3), -1.4, on_top=True, parent="cover")
for n, (x, v) in SCREENS.items():
    P.put(
        "display",
        n,
        (X_(x, "TOP", None, 0.2), X_(Yp(v), "TOP", None, 0.2)),
        "control",
        n.replace("display_", "").capitalize() + " screen",
        manual_ref="control 13",
        z_base=H - 1.75,
    )
JN = dict(
    phones=("PHONES", 2),
    line_out_r=("LINE OUT R", 4),
    line_out_l=("LINE OUT L", 4),
    mic_in=("MIC IN", 6),
    line_in_2=("LINE IN 2", 7),
    line_in_1=("LINE IN 1", 7),
    pedal=("PEDAL", 9),
)


def rput(part, id, x, n, name, ref, **kw):
    X, Z = rear_at(x, n)
    P.put(
        part,
        id,
        (X_(X, "REAR", "straight rear photo laid flat", 0.12), X_(Z, "REAR", f"{-n:g} below the plate edge, square to it", 0.15)),
        "rear",
        name,
        face="rear",
        manual_ref=ref,
        **rear_kw(n),
        **kw,
    )


for n, x in JX.items():
    rput("jack", n, x, -23.55, JN[n][0], f"rear {JN[n][1]}")
for n, t, r in (("phones_volume", "PHONES VOLUME", 1), ("line_out_volume", "LINE OUT VOLUME", 3), ("mic_gain", "MIC IN GAIN", 5)):
    rput("rear_knob", n, *RKN[n], t, f"rear {r}", rot_deg=-152)
rput("midi", "midi_out", 112.56, -20.22, "MIDI OUT", "rear 8")
rput("midi", "midi_in", 91.05, -20.25, "MIDI IN", "rear 8")
rput("usb_b", "usb", 50.95, -25.6, "USB", "rear 10")
rput("dc_jack", "dc_in", 34.7, -24.95, "15 V DC input", "rear 11")
rput("power_key", "power", 17.83, -24.70, "Power key", "rear 12")
P.put(
    "security_slot",
    "security_slot",
    (X_(round(SLOTY, 2), "LEC+RLA", None, 0.4), X_(round(SLOTZ, 2), "LEC+RLA", None, 0.3)),
    "left end",
    "Security slot",
    face="left",
    face_x=-0.72,
)
P.place(
    "sensor_sheet",
    "sensor_sheet",
    240.05,
    round(Yp(212.5), 2),
    -4.0,
    on_top=True,
    parent="case",
    shown=False,
    note="inside, under the pads; its depth is not known",
)
P.place("power_supply", "power_supply", 380, 40, 0, shown=False, note="loose in the box")
P.place("usb_cable", "usb_cable", 350, 150, 0, shown=False, note="loose in the box")

# ---- print ----------------------------------------------------------------------------------------------------------------
WORDS = {
    "channel": [[11.7, 11.72, 25.05, 13.88], [11.7, 14.89, 17.35, 17.11]],
    "plugin": [[39.53, 11.56, 50.58, 13.68], [39.53, 14.82, 50.45, 16.94]],
    "file": [[11.63, 75.92, 17.12, 77.91], [11.67, 79.02, 17.68, 81.17]],
    "settings": [[39.87, 75.62, 53.68, 77.74]],
    "auto": [[11.67, 87.86, 18.95, 89.84]],
    "macro": [[39.8, 87.49, 49.92, 89.67], [39.87, 90.66, 44.02, 92.94]],
    "arranger": [[11.93, 27.71, 26.95, 29.83]],
    "mixer": [[39.57, 27.54, 48.15, 29.59]],
    "browser": [[11.67, 45.68, 25.05, 47.76], [11.83, 48.74, 22.38, 51.52]],
    "sampling": [[39.57, 45.51, 54.22, 47.66]],
    "volume": [[67.77, 127.88, 79.15, 129.93], [67.73, 130.61, 79.42, 133.62]],
    "swing": [[67.77, 139.97, 76.58, 141.99], [67.73, 142.71, 79.78, 145.53]],
    "tempo": [[67.73, 152.03, 77.32, 154.08], [67.73, 154.82, 75.88, 157.58]],
    "note_repeat": [[95.8, 127.84, 114.62, 129.89], [95.83, 130.64, 100.05, 133.19]],
    "lock": [[95.77, 152.03, 102.85, 154.14], [95.8, 154.82, 106.68, 157.01]],
    "pitch": [[11.9, 172.11, 19.95, 174.16]],
    "mod": [[39.83, 172.04, 45.82, 174.19]],
    "perform": [[67.97, 172.27, 80.98, 174.36], [68.03, 175.27, 79.88, 177.53]],
    "notes": [[95.93, 172.24, 104.88, 174.36]],
    "restart": [[11.63, 257.93, 24.08, 260.04], [11.63, 260.93, 17.85, 263.57]],
    "erase": [[39.57, 257.99, 48.32, 260.04], [39.6, 260.82, 49.75, 263.57]],
    "tap": [[67.57, 257.96, 72.85, 260.01], [67.57, 260.86, 74.85, 262.91]],
    "follow": [[95.63, 257.79, 106.92, 259.97], [95.67, 260.39, 100.68, 262.74]],
    "play": [[14.1, 269.93, 21.05, 272.18]],
    "rec": [[42.25, 270.0, 47.34, 272.09], [39.57, 273.12, 50.52, 275.38]],
    "stop": [[70.15, 269.9, 77.32, 271.98]],
    "fixed_vel": [[139.5, 128.07, 153.92, 130.36], [139.47, 131.14, 147.52, 133.59]],
    "scene": [[139.77, 143.94, 148.72, 146.03], [139.73, 147.11, 149.22, 149.26]],
    "pattern": [[139.97, 162.14, 152.28, 164.16]],
    "events": [[140.07, 180.31, 150.72, 182.36]],
    "variation": [[140.17, 198.14, 155.08, 200.19], [140.3, 201.31, 151.52, 203.99]],
    "duplicate": [[139.7, 215.81, 154.55, 217.86], [139.67, 218.97, 148.12, 221.06]],
    "select": [[139.63, 233.88, 149.68, 235.96]],
    "solo": [[139.6, 252.01, 146.48, 254.09]],
    "mute": [[139.53, 270.01, 146.92, 272.06], [139.5, 273.11, 147.18, 275.26]],
    "pad_mode": [[171.53, 128.01, 186.18, 130.26]],
    "keyboard": [[207.67, 128.07, 222.32, 130.16]],
    "chords": [[243.77, 128.04, 255.25, 130.16]],
    "step": [[279.9, 128.27, 286.92, 130.36]],
}
OFFC = "#4d5862"
plan = lambda r: [r[0], round(Yp(r[1]), 2), r[2], round(Yp(r[3]), 2)]


def word(id, t, r, i, lit="#ffffff", off=OFFC, **kw):
    P.text(t, plan(r), "TOP", on=id, color=lit, color_off=off, weight="bold" if i == 0 else "light", align="left", **kw)


for id, rows in WORDS.items():
    for i, (t, r) in enumerate(zip(TXT[id], rows)):
        word(id, t, r, i, LIT.get(id, "#ffffff"))


def icon(id, name, pts, lit="#ffffff", off=OFFC):
    pts = [[x, round(Yp(v), 2)] for x, v in pts]
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    P.print("printed_icon", [min(xs), min(ys), max(xs), max(ys)], "TOP", icon=name, outline=pts, on=id, color=lit, color_off=off)


icon("page_left", "triangle, tip to the left", [[11.53, 66.25], [13.33, 65.0], [13.33, 67.49]])
icon("page_right", "triangle, tip to the right", [[41.35, 66.12], [39.5, 64.88], [39.5, 67.36]])
icon("play", "triangle, tip to the right", [[13.11, 271.07], [11.55, 270.12], [11.55, 272.01]], LIT["play"])
icon(
    "rec",
    "round dot",
    [
        [round(40.45 + 0.84 * math.cos(a * math.pi / 12), 2), round(271.07 + 0.84 * math.sin(a * math.pi / 12), 2)]
        for a in range(24)
    ],
    LIT["rec"],
)
icon("stop", "square", [[67.55, 270.1], [69.31, 270.1], [69.31, 271.84], [67.55, 271.84]])
for id, pts, lit in (
    ("erase", [[51.85, 262.28], [55.9, 262.28], [56.33, 262.46], [56.5, 262.9], [56.5, 264.5]], "#ffffff"),
    ("rec", [[56.33, 268.4], [56.33, 270.4], [56.16, 270.84], [55.7, 271.02], [51.77, 271.02]], LIT["rec"]),
):
    q = [[x, round(Yp(v), 2)] for x, v in pts]
    P.print(
        "printed_path",
        [min(a[0] for a in q), min(a[1] for a in q), max(a[0] for a in q), max(a[1] for a in q)],
        "TOP",
        points=q,
        line_mm=0.19,
        on=id,
        color=lit,
        color_off=OFFC,
        what="thin bracket: joins ERASE and REC across the gap between the two keys",
    )
P.print(
    "printed_fill",
    plan([95.72, 269.9, 105.19, 273.19]),
    "TOP",
    on="shift",
    color="#e4eef8",
    color_off="#8b98a5",
    corner_r=0.45,
    what="light field behind the word SHIFT",
)
P.text(
    "SHIFT",
    plan([96.45, 270.63, 104.6, 272.55]),
    "TOP",
    on="shift",
    color="#17171a",
    color_off="#17171a",
    weight="bold",
    align="left",
)
for i, (n, r) in enumerate(
    {
        "a": [11.17, 213.74, 12.98, 215.72],
        "b": [39.27, 213.84, 40.78, 215.82],
        "c": [67.33, 213.91, 68.95, 215.86],
        "d": [95.47, 213.87, 97.02, 215.86],
        "e": [11.07, 231.91, 12.45, 233.92],
        "f": [39.07, 231.97, 40.42, 233.99],
        "g": [67.13, 232.01, 68.78, 234.06],
        "h": [95.23, 232.04, 96.92, 234.06],
    }.items()
):
    P.text(n.upper(), plan(r), "TOP", on=f"group_{n}", color="#17171a", weight="bold", align="left")
PADB = [
    [[171.31, 252.69, 172.16, 254.68], [173.71, 252.56, 180.13, 254.71]],
    [[207.31, 252.59, 208.69, 254.61], [209.84, 252.49, 216.09, 254.61]],
    [[243.31, 252.59, 244.66, 254.64], [245.74, 252.49, 258.99, 255.21]],
    [[279.48, 252.76, 280.9, 254.74], [281.91, 252.66, 294.96, 255.28]],
    [[171.34, 216.56, 172.69, 218.58], [173.77, 216.53, 185.02, 218.85]],
    [[207.55, 216.36, 208.93, 218.41], [210.01, 216.36, 227.4, 218.68]],
    [[243.34, 216.63, 244.76, 218.65], [245.91, 216.53, 256.22, 219.21]],
    [[279.65, 216.66, 281.0, 218.68], [282.18, 216.56, 292.6, 219.28]],
    [[171.48, 180.49, 172.8, 182.54], [173.95, 180.39, 180.5, 182.54]],
    [[207.64, 180.46, 210.56, 182.51], [211.67, 180.39, 225.06, 182.51]],
    [[243.54, 180.43, 246.09, 182.41], [247.61, 180.4, 253.92, 183.05]],
    [[279.81, 180.56, 282.76, 182.58], [283.91, 180.59, 290.99, 182.64]],
    [[171.61, 144.29, 174.46, 146.34], [175.58, 144.29, 189.33, 146.37]],
    [[207.78, 144.36, 210.73, 146.35], [211.81, 144.33, 226.26, 146.38]],
    [[243.81, 144.36, 246.73, 146.38], [247.88, 144.36, 258.26, 146.41]],
    [[280.11, 144.49, 283.09, 146.54], [284.18, 144.49, 295.33, 146.57]],
]
for i, (a, b) in enumerate(PADB):
    P.text(str(i + 1), plan(a), "TOP", on=f"pad_{i + 1}", color="#17171a", weight="bold", align="left")
    P.text(PADT[i], plan(b), "TOP", on=f"pad_{i + 1}", color="#17171a", weight="light", align="left")
P.brand(plan([10.2, 105.3, 62.2, 112.3]), "TOP", "round sign and product word in white print on the plate", colour="#f2f5fa")
RW = lambda t, r: P.text(
    t, [r[0], round(H0 + r[1] * CT, 2), r[2], round(H0 + r[3] * CT, 2)], "REAR", face="rear", color="#f2f5fa", weight="medium"
)
for t, r in (
    ("PHONES", [298.98, -8.65, 310.06, -6.56]),
    ("VOLUME", [298.69, -12.02, 310.23, -9.98]),
    ("PHONES", [275.31, -8.69, 286.4, -6.65]),
    ("LINE OUT", [250.9, -8.77, 263.19, -6.69]),
    ("VOLUME", [251.23, -12.19, 262.81, -10.1]),
    ("LINE OUT", [218.9, -8.85, 231.19, -6.81]),
    ("R", [232.56, -15.6, 234.06, -13.6]),
    ("L", [216.31, -15.65, 217.6, -13.65]),
    ("MIC IN", [189.15, -8.9, 197.65, -6.85]),
    ("GAIN", [190.19, -12.31, 196.81, -10.27]),
    ("MIC IN", [164.94, -8.94, 173.48, -6.85]),
    ("LINE IN", [140.06, -8.94, 149.44, -6.9]),
    ("2", [152.23, -15.73, 153.56, -13.69]),
    ("1", [136.15, -15.69, 136.98, -13.77]),
    ("MIDI OUT", [106.44, -8.94, 118.73, -6.85]),
    ("MIDI IN", [86.44, -8.9, 95.81, -6.85]),
    ("PEDAL", [65.73, -8.85, 74.35, -6.81]),
    ("USB", [47.98, -8.85, 53.23, -6.77]),
    ("15V", [32.69, -8.85, 37.4, -6.81]),
    ("1.2 A", [32.19, -15.6, 37.9, -13.56]),
):
    RW(t, r)
rz_ = lambda n: round(H0 + n * CT, 2)
for x in (310.31, 262.73, 198.58):
    P.print(
        "printed_line", [x - 0.71, rz_(-32.57), x + 0.71, rz_(-32.17)], "REAR", face="rear", color="#f2f5fa", what="minus sign"
    )
for x, n in ((299.4, -32.44), (251.81, -32.6), (187.69, -32.77)):
    P.print(
        "printed_lines",
        [x - 0.72, rz_(n - 0.75), x + 0.72, rz_(n + 0.75)],
        "REAR",
        face="rear",
        points=[[x - 0.72, rz_(n), x + 0.72, rz_(n)], [x, rz_(n - 0.75), x, rz_(n + 0.75)]],
        line_mm=0.4,
        color="#f2f5fa",
        what="plus sign",
    )
P.print(
    "printed_lines",
    [33.98, rz_(-11.81), 35.98, rz_(-10.6)],
    "REAR",
    face="rear",
    points=[
        [33.98, rz_(-10.75), 35.98, rz_(-10.75)],
        [35.45, rz_(-11.66), 35.98, rz_(-11.66)],
        [34.72, rz_(-11.66), 35.24, rz_(-11.66)],
        [33.98, rz_(-11.66), 34.5, rz_(-11.66)],
    ],
    line_mm=0.3,
    color="#f2f5fa",
    what="direct current sign: one line over three dashes",
)
P.brand([3.9, rz_(-11.35), 14.85, rz_(-3.56)], "REAR", "maker sign, white print", face="rear", colour="#f2f5fa")

# ---- what goes with it -----------------------------------------------------------------------------------------------------
P.materials = [
    dict(
        part="top plate and walls",
        material="metal, painted (MRAD: all-metal construction)",
        finish="satin, very fine even grain; edges sharp with a thin bright line",
        color=PLATE,
        color_in_studio_light="#2b2e34",
        color_in_dim_light="#1b1b1f",
        src="TOP+OFF+OBR",
    ),
    dict(
        part="glass over the screens",
        material="clear sheet with black print behind",
        finish="high gloss",
        color=GLASS,
        src="RAB+YSCR",
    ),
    dict(
        part="pads and group keys",
        material="milky silicone rubber",
        finish="matt",
        color=PADW,
        color_range="#d0dfe8 to #ddeef9 in studio light, #cfd3c8 in warm light",
        src="OFF+YPAD",
    ),
    dict(part="Buttons 1 to 8", material="milky plastic", finish="smooth, half matt", color=SOFTW, src="OFF+YSCR"),
    dict(
        part="black keys",
        material="plastic with black lacquer, words left out of it",
        finish="satin",
        color=KEYC,
        color_in_studio_light="#25242a",
        src="OFF+KNB",
    ),
    dict(
        part="knobs and encoder",
        material="hard plastic",
        finish="satin, fine grain",
        color=KNOBC,
        color_in_studio_light="#2f2e34 (knob), #3a393e (hollow top of the encoder)",
        src="OFF+KNB",
    ),
    dict(
        part="bottom plate",
        material="metal sheet, black",
        finish="brushed across the width (2017 to 2019), later matt grained paint",
        color="#1b1b1e",
        src="BOT+YBOT+UBOT",
    ),
    dict(part="feet", material="rubber", finish="matt", color="#19191b", src="BOT+B80"),
]
P.specs = dict(
    power="power supply 15 V 1.2 A (rear wall, PSU) or USB",
    pads="16 pads, any colour, velocity and pressure",
    screens="two colour screens, 480 x 272 each (MRAD)",
    keys="41 black keys, 8 group keys, 8 Buttons",
    knobs="8 endless touch-sensitive knobs, one 4-D encoder",
    strip="touch strip with 25 lights",
    audio="96 kHz / 24 bit interface: 2 line in, 1 mic in, 2 line out, headphones",
    weight_g=2200,
)
P.io = [
    dict(panel="rear", what="6.35 mm jack: headphones, line out R and L, mic in, line in 2 and 1, pedal", count=7),
    dict(panel="rear", what="MIDI out and in, 5-pin DIN", count=2),
    dict(panel="rear", what="USB 2.0 type B", count=1),
    dict(panel="rear", what="DC 15 V 1.2 A, round plug, plus inside", count=1),
    dict(panel="rear", what="three level knobs: headphones, line out, mic gain", count=3),
    dict(panel="rear", what="power key", count=1),
    dict(panel="left", what="security slot", count=1),
]
P.extra["regular_layout"] = dict(
    frame="x from the left edge; v = down the plate from its rear edge (y = v x cos 3.8 deg)",
    columns_x=COL,
    mode_column_x=SIDE,
    pad_columns_x=PADX,
    pad_rows_v=[158.5, 194.5, 230.5, 266.5],
    group_rows_v=[219.6, 237.6],
    mode_rows_v=[130.5] + [149.5 + 18 * i for i in range(8)],
    left_rows_v=[14.05, 33.1, 51.1, 66.1, 78.05, 90.05, 130.5, 142.5, 154.55, 174.5, 260.45, 275.45],
    knobs_x="94.05 + 28 i",
    knobs_v=108.3,
    strip_lights_x="16.2 + 4 i",
    strip_lights_v=184.65,
    src="DRAW, proven on TOP",
)
P.extra["light_states"] = dict(
    pads="any colour. As photographed in TOP: middle and rim of a cyan pad #b1ffff / #b9effd, cream #f7ede3 / #f5dbdf, yellow #f9ffe5 / #e7eadc, rose #f7e1e6 / #f5d8e2, violet #f6ddf5 / #f5d2e5 (the photo is bright: the light itself is a deeper tone, cyan #00c8ff, orange #ffb060, red #ff3040, violet #d060ff). Dim: a sound is loaded. Bright: chosen or playing. Off: empty",
    groups="colour of the group; chosen one bright, others dim, off when empty (G175)",
    buttons="white: bright when active, dim when it can be pressed, off when it has no function",
    keys="words white: bright when active, dim when it can be used, off (grey-blue) when not; PLAY green #6fffe0 to #20e070, REC and Count-In red #ff4050",
    shift="light field with dark letters, pale blue-white",
    strip="red dots in the touched range in the photos TOP and B87, yellow in AFS, one white or turquoise dot for the middle or the start (E286, E287)",
    encoder="white or blue dots for the ways that lead somewhere (E41)",
    screens="black ground, white and light grey lines, bars and fields in the colour of the group; switched off mid grey",
    glow="a lit pad throws a thin rim of its colour into the gap and on the plate next to it, about 2 mm wide",
    off="pads and Buttons milky white, words on the black keys grey-blue #4d5862, light holes black",
)
P.extra["lettering"] = dict(
    keys="sans serif, looks like Roboto: first line bold capitals 2.0 to 2.15 mm high, second line light with capitals 2.1 mm high, 3.0 mm lower; left edge 1.7 mm inside the key",
    pads="same letters, number bold, word light, capitals 2.0 mm, black",
    rear="same letters in medium, 2.05 mm high, white",
    nearest_free="Roboto Bold, Medium and Light (compare R, S, 6 and the square brackets in KNB)",
    src="TOP+KNB+REAR",
)
P.extra["screens"] = dict(
    pixels=[480, 272],
    pitch_mm=0.1974,
    place="pixel (col, row) from the upper left: x = centre + (col - 239.5) x 0.1974, v = centre + (row - 135.5) x 0.1974",
    layout="row of four names over the four knobs or under the four Buttons of its half: every column is 120 pixels wide",
    contents="NSCR shows both screens pixel for pixel",
    src="NSCR+TOP",
)
bp = lambda kind, rect, what, src="BOT", **k: dict(kind=kind, rect=rect, what=what, src=src, **k)
LX0, LY0 = 244.8, 136.8  # upper left corner of the label as seen from below: high x, rear
lb = lambda x0, y0, x1, y1: [round(LX0 - x1, 2), round(LY0 + y0, 2), round(LX0 - x0, 2), round(LY0 + y1, 2)]
P.extra["bottom_panel"] = dict(
    note="x from the player's left, y from the rear in plan, as on the top. Seen from below the words run from high x to low x, their tops toward the rear. Layout of the 2017 label; places +- 0.4 mm. The newest units have another layout (LAB2): address of the maker, UKCA and recycling marks, white strip DO NOT OPEN THIS DEVICE along the front edge.",
    prints=[
        bp("brand_mark", lb(4.5, 2.3, 44.8, 7.4), "round sign and product word: leave blank"),
        bp("printed_text", lb(10.4, 9.5, 38.7, 12.2), "half bold", text="Model: Maschine MK3", color="#f0f0f0"),
        bp("printed_text", lb(9.0, 14.4, 40.0, 16.7), "middle set", text="Designed and engineered by", color="#f0f0f0"),
        bp("printed_text", lb(5.0, 17.4, 44.0, 19.6), "middle set", text="NATIVE INSTRUMENTS in Germany.", color="#f0f0f0"),
        bp("printed_text", lb(11.7, 20.3, 37.2, 22.5), "middle set", text="Manufactured in China.", color="#f0f0f0"),
        bp("brand_mark", lb(5.4, 26.4, 11.7, 31.1), "maker sign: leave blank"),
        bp("printed_fill", lb(15.6, 25.2, 16.0, 32.2), "thin white upright line", color="#f0f0f0"),
        bp("approval_mark", lb(19.7, 26.3, 26.4, 31.2), "CE"),
        bp("approval_mark", lb(29.3, 26.3, 36.4, 31.1), "FCC"),
        bp("approval_mark", lb(38.5, 25.4, 43.8, 32.7), "crossed-out bin with a bar under it"),
        bp(
            "printed_text",
            lb(4.5, 34.9, 90.0, 44.8),
            "four lines, capitals 1.55 mm high, step 2.55 mm",
            text=[
                "This device complies with CAN ICES-003(B) / NMB-3(B).",
                "This device complies with Part15 of the FCC rules. Operation is subject to the following two",
                "conditions: (1) This device may not cause harmful interference, and (2) this device must",
                "accept any interference recieved, including interference that may cause undesired operation.",
            ],
            color="#f0f0f0",
        ),
        bp(
            "printed_fill",
            lb(49.8, 2.6, 95.0, 19.0),
            'white sticker, corner radius 1: product name in half bold, "Hardware Serial:", a number, a bar code 29.8 x 4.3 mm, a small check sign in the upper corner. Use plain bars, no real number',
            color="#f4f4f4",
        ),
        bp(
            "printed_fill",
            lb(49.6, 21.4, 94.9, 33.6),
            'white sticker: "Device ID" at its end, a number, a bar code 24.5 x 5.2 mm. Use plain bars, no real number',
            color="#f4f4f4",
        ),
        bp(
            "printed_text",
            [119.4, 185.7, 137.4, 203.7],
            "round sticker, white on black, middle set; 2019: DO NOT OPEN in two lines",
            text=["WARRANTY VOID", "IF DAMAGED", "OR REMOVED"],
            color="#f0f0f0",
        ),
    ],
)
P.extra["top_panel"] = dict(
    note='prints with "on" lie on the top of that key or pad: flush windows on black keys, black ink on pads. color is the lit look, color_off the look with the light off. Places +- 0.15 mm, letter height +- 0.1 mm'
)
P.extra["editions"] = dict(
    standard="black, all numbers of this packet",
    vapor_gray="2021: light grey case, keys and knobs, black glass",
    ultraviolet="2021: violet case",
    dinamo="2021: printed plate and walls, silver encoder",
    early_print="some maker pictures (overview_07, overview_10) show an early print: SAVE / File, BROWSER, LOCK. Sold units read FILE / Save, BROWSER / +Plug-In, LOCK / Ext Lock",
    bottoms="2017 brushed plate, sticker WARRANTY VOID; 2019 brushed, sticker DO NOT OPEN; later grained paint, then a new label without round sticker",
    src="GCB+LAB1+LAB2+UBOT",
)

# ---- checks, cameras, texts --------------------------------------------------------------------------------------------------
P.check("width of the plate", W, 320, "MAKER")
P.check("depth with the rear knobs", 300.6, 301, "MAKER")
P.check("height: rear edge of the plate above the desk (published in whole mm)", H, 41, "MAKER", tol_pct=1.3)
P.check("one screen: 480 pixels to 272 pixels against its measured sides", SW_ / SH_, 480 / 272, "MRAD")
CN = dict(
    TOP="straight from above",
    FRA="from the front, high",
    OBR="from the front right",
    OBL="from the front left",
    RAB="from behind above",
    RLA="from the rear left",
    KNB="close-up of the knobs",
    PDC="close-up of the pads",
    OFF="unlit unit from the front right",
    REAR="straight from behind",
    BOT="straight from below",
    B20="front",
    B21="right end",
    YF="used unit, front",
    YL="used unit, left end",
    AFR="used unit, rear",
    AFB="used unit from above",
    AFL="used unit from the left",
)
for k, f in CAMS.items():
    if os.path.exists(f"{RAW}/work/{f}"):
        P.camera_file(k, f"work/{f}", CN[k])
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file(
        "TOP", "work/flat.json", "Photo from about 1 m: knobs and keys lean outward a little, so their feet are compared."
    )
P.gaps = [
    "No inside picture was found except the spare pad sensor sheet (looked for: teardown, repair pages, spare parts, FCC papers). Board, frame and fixing of keys are unknown.",
    "No parts shop was found with single original pieces (knobs, keys) of this unit; the metal knobs on sale are not the original ones, so they were not used.",
    "Depth of the touch strip, thickness of the top plate under the paint and depth of the USB socket: only bounds, see tolerances.",
    "Key travel and pad travel: not measured.",
    "Glass or acrylic over the screens: no source says which.",
    "Power supply and cable from the box: seen, not measured. Use real plugs for scale.",
    "Serial numbers on the type labels were left out on purpose.",
]
P.brief = dict(
    summary="A flat black metal wedge, 320 mm wide, 41 mm high at the rear and 22 mm at the front, its whole top one plate that leans 3.8 degrees to the player. Rear right: a mirror-black glass, open to the rear edge, with two colour screens and eight milky keys over them; under it eight slim fluted knobs. Right: sixteen large milky pads that glow in any colour. Left: columns of flat black keys whose words light up, one wide fluted encoder with four light dots, a sunk touch strip with 25 light dots, eight small group pads. All sockets, three small knobs and the round power key are in the rear wall.",
    start_from="The packet of the Maschine Mikro MK3 shares pads, keys, strip and encoder; compare before you model them twice. Older Maschine units have other pads and knobs: do not reuse them.",
    new_shapes=[
        "Rounded pad 32.05 mm with a soft edge, light from below.",
        "Black key with light-through words.",
        "Slim knob with 24 round grooves that run through the chamfer, on a cone collar in a round opening.",
        "Encoder cap with a hollow top, thin rim and 43 grooves.",
        "Sunk touch strip with flat end ramps.",
        "Glass panel with eight key openings, open at the rear edge.",
        "Rear wall that leans with the plate.",
    ],
    order=[
        "case walls and top plate with all openings",
        "bottom plate, feet, screws, label",
        "glass, screens, Buttons",
        "keys and pads",
        "knobs, encoder, strip, light dots",
        "words as light windows",
        "rear sockets and knobs",
        "lights and the glow round lit pads",
    ],
)
P.play = [
    "Pads 1 to 16: play the sounds of a group, notes, chords or steps; with SHIFT the printed function (Undo, Redo and so on).",
    "PAD MODE, KEYBOARD, CHORDS, STEP: what the pads do.",
    "SCENE, PATTERN, EVENTS, VARIATION, DUPLICATE, SELECT, SOLO, MUTE: hold or press for that mode; pin it with Button 1.",
    "Group keys A to H: choose a group.",
    "Buttons 1 to 8 and Knobs 1 to 8: what the screens show above and below them.",
    "CHANNEL, PLUG-IN, ARRANGER, MIXER, BROWSER, SAMPLING, FILE, SETTINGS, AUTO, MACRO: pages of the control section; arrow keys: page left and right.",
    "4-D encoder: turn to scroll or set, push to confirm, tilt four ways to move; the lit dots show the ways.",
    "VOLUME, SWING, TEMPO: give the encoder that job.",
    "NOTE REPEAT / Arp, LOCK / Ext Lock: play tools.",
    "Smart Strip with PITCH, MOD, PERFORM, NOTES: bend, modulate, effect, strum.",
    "RESTART, ERASE, TAP, FOLLOW, PLAY, REC, STOP, SHIFT: transport.",
    "Rear knobs: headphone level, line level, microphone gain. Power key: stands out when off.",
]
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.exit(0 if P.write(OUT) else 1)
