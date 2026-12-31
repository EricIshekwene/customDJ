"""Novation Dicer packet (one unit of the pair; the second is the same piece).
Run:  MEASURE_KIT=<kit folder> python3 -I packet.py [out folder]      (needs the private raw folder; see sources.json)

17 views of the pair (three maker pictures, fourteen views of two real units and one bonedo photo) were solved together on the 15 printed dots,
the case edges and the word on the front wall; the published width of 90 mm gives the scale. The underside comes from the maker's own drawing in the
Getting Started guide, which fits the measured outline within 0.3 mm, and was proven on three photos from below.
x runs right from the left edge (the wall with the sockets), y from the rear edge toward the player, z up from the desk. The wall with the maker's
word is the front. The sizes in words below count from the flat underside of the case; the desk is FOOT lower."""

import os, sys, json, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

RAW = os.environ.get("RAW", "/home/user/raw/novation-dicer")
P = Packet("novation-dicer", raw=RAW, kit=KIT)
P.saved = [r for r in P.saved if r.get("view") or r["kind"] != "photo"]  # two files saved twice

# ---- sources --------------------------------------------------------------------------------------------------------------
GS, PR, DS = "rukovodstvo_polzovatelya_novation_dicer.pdf", "dicer-programmers-reference2.pdf", "13145-NovationDicerDataSheet.pdf"
P.source(
    "M3",
    GS,
    page=3,
    title="Getting Started guide p.3: line drawings of underside and top, taking the adapter off",
    tag="drw",
    tol=0.35,
    note="the underside fits the measured outline within 0.3 mm at 0.971 mm per point; its points lie on a 0.63 mm raster",
)
P.source("M4", GS, page=4, title="Getting Started guide p.4: putty, cables, sockets")
P.source("M5", GS, page=5, title="Getting Started guide p.5: what the pads and keys do")
P.source("PRG2", PR, page=2, title="Programmer's reference p.2: outline, numbers and colours of the lights")
P.source("SHEET", DS, page=1, title="Maker data sheet: putty, adapter, cables, power")
P.source(
    "GREENTOE",
    url="https://www.greentoe.com/product/Novation_DICER",
    kind="page",
    title="Dealer page with the maker's specification: 90 x 13 mm, 72 g per unit",
)
P.source(
    "KORN",
    url="https://www.musikhaus-korn.de/en/novation-dicer-paar/pd/40981",
    kind="page",
    title="Dealer page: pair, 0.40 kg packed",
)
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/novation-dicer",
    kind="page",
    title="bonedo review: 72 g, sides about 9 cm, 15 mm high",
)
P.source(
    "DDJT",
    url="https://www.digitaldjtips.com/reviews/novation-dicers/",
    kind="page",
    title="Digital DJ Tips: box 164 x 63 x 241 mm",
)
P.source(
    "GREEN",
    "bigcommerce_Dicer-product-image-front-green-2400-2400__13093.1702650695.jpg",
    title="Maker picture, straight from above, lit green, 2,400 px",
    tag="photo",
    tol=0.1,
)
P.source(
    "AMBER",
    "bigcommerce_Dicer-product-image-front-orange-2400-2400__03902.1702650695.jpg",
    title="Maker picture, straight from above, lit amber, 2,400 px",
    tag="photo",
    tol=0.1,
)
P.source(
    "MODES",
    "sonicscoop_Dicer_three.jpg",
    title="Maker picture: red = Hot Cues, green = Loop Roll, amber = Auto Loop; the chosen mode key is lit, the other two stay white",
)
P.source("RED", "korn_218802.jpg", title="Maker picture: the pair, red and green")
P.source("KORN1", "korn_218802_1.jpg", title="Maker picture from the front left, green, 1,500 px", tag="photo", tol=0.1)
P.source("KORN2", "korn_218802_2.jpg", title="Maker picture from the front left, amber, 1,500 px", tag="photo", tol=0.1)
h_ = lambda a, b: f"hifibazar_11866_8987__vyrp{a}_8978IMG_{b}.jpg"
P.source("H_SET", h_(11, 2394), title="Dealer photo: used pair with both cables, 3,320 px", tag="photo", tol=0.3)
P.source("H_TOP", h_(12, 2397), title="Dealer photo: used pair from above, unlit, 3,884 px", tag="photo", tol=0.05)
P.source("H_FRONT", h_(13, 2399), title="Dealer photo: used pair, front walls, 4,464 px", tag="photo", tol=0.05)
P.source("H_ONE", h_(14, 2400), title="Dealer photo: one used unit, front wall, 2,929 px", tag="photo", tol=0.05)
P.source("H_FR", h_(15, 2401), title="Dealer photo: used pair from the front right, 4,539 px", tag="photo", tol=0.05)
P.source("H_LEFT", h_(16, 2403), title="Dealer photo: wall with the sockets, both units, 5,061 px", tag="photo", tol=0.1)
P.source("H_BOT", h_(17, 2407), title="Dealer photo: both undersides with adapter, 4,217 px", tag="photo", tol=0.3)
P.source("H_REAR", h_(18, 2410), title="Dealer photo: used pair, concave wall, 4,383 px", tag="photo", tol=0.05)
P.source(
    "VIEWS",
    url="https://www.hifibazar.sk/hifibazar-sk/eshop/16-1-Zvukova-DJ-Technika/0/5/8987-NOVATION-Dicer-Controler",
    kind="page",
    title="17 views solved together: seven dealer photos of a used pair (two units each), maker pictures GREEN, KORN1, KORN2 and bonedo B_FRONT",
    tag="photo",
    tol=0.06,
    note="15 dots per view, rest 0.3 to 1.3 px at 14 to 30 px per mm; scale from the published 90 mm",
)
b_ = lambda n: f"bonedo_Novation_Dicer_{n}.jpg"
P.source("B_FRONT", b_("Novationlogo_korr"), title="bonedo photo: front wall, 2,773 px", tag="photo", tol=0.1)
P.source("B_BOT", b_("Einbau_Verschraubt"), title="bonedo photo: underside at an angle, 1,771 px", tag="photo", tol=0.5)
P.source("B_KEYS", b_("Pagetasten"), title="bonedo close-up: three mode keys, 1,888 px")
P.source("B_LIT", b_("Gruen"), title="bonedo photo: lit green in use")
d_ = lambda n: f"djworx_novation-dicer-{n}.jpg"
for k, n, t_ in (
    ("D_PCB", "01", "print on the circuit board"),
    ("D_PLUGS", "03", "pair with both cables plugged in"),
    ("D_OPEN", "06", "opened unit: circuit board, keypad, upper case, bottom plate"),
    ("D_ADAPT", "09", "underside, adapter lying beside it"),
    ("D_HOLE", "10", "underside beside the 45 hole of a turntable"),
    ("D_USB", "15", "micro-USB socket on the board"),
    ("D_PAD", "16", "contact field and light of one pad"),
    ("D_SIDE", "19", "unit on the edge of a turntable, front wall"),
):
    P.source(k, d_(n), title="DJWORX photo, 460 px: " + t_, tag="photo", tol=0.6)
a_ = lambda n: f"audiofanzine_novation-dicer-{n}.jpg"
P.source("AF_BOT", a_(6115933), title="Used unit photo: both undersides straight on, 2,560 px", tag="photo", tol=0.5)
P.source("AF_BAG", a_(6115932), title="Used unit photo: bag with cables and putty", tag="photo", tol=1.5)
P.source("AF_USE", a_(7044176), title="Used pair in place, link cable plugged in, 960 px", tag="photo", tol=1)
P.source("AF_TRAY", a_(6115931), title="Used pair in the tray of the box")
P.source(
    "BELOW",
    "cloudfront_novation_dicer_2.jpg",
    title="Maker picture from below: socket wall, adapter with step and ring, 500 px",
    tag="photo",
    tol=0.8,
)
P.source("SLOT", "pcdn_Dicer_Turntable_Slot1.jpg", title="DJ TechTools photo: adapter and the 45 hole it goes into")
P.source(
    "CABLED",
    "vintageking_novation_dicer_e3a14bad-9ee9-4a2e-a3d2-4ced08fbeded.jpg",
    title="Maker picture: the pair with cables plugged in, 1,500 px",
)

R_ = lambda v, how=None, tol=0.06, src="VIEWS": photo(v, src, how, tol)
G_ = lambda v, how=None, tol=0.35, src="M3+H_BOT+AF_BOT+B_BOT": drw(v, src, how, tol)
rnd = lambda o, n=3: [rnd(q, n) for q in o] if isinstance(o, (list, tuple)) else round(float(o), n)
circ = lambda x, y, r, n=48: [
    [round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]

# ---- body -----------------------------------------------------------------------------------------------------------------
WM, DM, FT, CASE_H, PAD_H = 90.0, 88.7, 1.0, 12.47, 2.25
W = pub(WM, "GREENTOE", "sets the scale of every photo")
D = R_(DM, "rear tip to front wall; the drawing of the underside gives 88.7 too", 0.3, "VIEWS+M3")
FOOT = photo(FT, "B_BOT+AF_BOT+H_BOT", "rubber feet in front of the underside: 0.6 to 1.3 in three solved pictures", 0.4)
H = R_(CASE_H, "flat underside to flat top", 0.15) + FOOT
CASE, OFF, INK, WHITE = "#2b2b2e", "#eef2f4", "#29292c", "#f2f2f4"
GREEN, AMBERC, REDC = "#c4e140", "#fcc882", "#f77b75"
P.identity = dict(
    brand="Novation",
    model="Dicer",
    maker="Novation Digital Music Systems Ltd. (circuit board)",
    category="pad controller",
    article="FA0399 (label on the underside)",
    year_released=tp(2010, "D_PCB", "date on the circuit board; tests appeared in 2010"),
    status="discontinued",
    designed_in="England (label)",
    made_in="China (label)",
    naming='Show as "in the style of a small cue point controller that sits in the corner of a turntable"; never as the maker\'s product.',
    colours=["black with milk-white pads"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=R_(6.1, "front left corner; the others are in case_top", 0.4),
    published=dict(
        width_mm=pub(90, "GREENTOE", "both sides"),
        depth_mm=pub(90, "GREENTOE"),
        height_mm=pub(13, "GREENTOE", "0.5 inch"),
        weight_g=pub(72, "GREENTOE", "one unit"),
        height_review_mm=tp(15, "BONEDO", "pads included"),
        set_packed_g=tp(400, "KORN"),
    ),
    measured=dict(
        case_height_mm=R_(CASE_H, "flat underside to flat top", 0.15),
        total_height_pads_mm=R_(CASE_H + PAD_H, "flat underside to the top of the pads", 0.1) + FOOT,
        listed_size="the 95 x 95 x 22 mm of the device list is wrong: 90 x 88.7 x 15.7 mm with pads and feet; 27 mm only with the adapter screwed on",
    ),
    feet=dict(count=3, dia_mm=12.2, centres_mm=[[12.2, 14.9], [13.4, 75.4], [75.6, 76.4]]),
    engine=dict(
        body_color=CASE,
        face_color=CASE,
        top_color=CASE,
        legend_color=WHITE,
        top_roughness=0.5,
        top_metalness=0.0,
        body_roughness=0.5,
        edge_round_mm=0.8,
    ),
    note="Seen from above no rectangle: a right angle at the front left, two short slanted walls and a concave wall that follows the platter. The outline is in case_top; a plain 90 x 88.7 block is wrong.",
)
P.materials = [
    dict(
        part="upper case and bottom plate",
        material="plastic, probably ABS (est)",
        finish="fine even satin grain, black; the bevel and the lower edge catch a soft light",
        color=CASE,
        src="H_TOP+H_ONE",
        note="#303032 to #3c3b41 in bright light, #17171a on the maker pictures",
    ),
    dict(
        part="pads and mode keys",
        material="translucent silicone rubber (est)",
        finish="milk-white, matt to satin, light shines through; old units turn yellowish green (AF_USE)",
        color=OFF,
        src="H_TOP+D_OPEN",
    ),
    dict(part="feet", material="rubber (est)", finish="matt, dark grey", color="#3a3c40", src="B_BOT+AF_BOT"),
    dict(part="adapter", material="hard plastic (est)", finish="semi-gloss black", color="#1c1c1f", src="H_BOT+B_BOT"),
    dict(part="print", material="white ink on the case, black ink on the rubber", finish="satin", color=WHITE, src="H_TOP"),
]
P.specs = dict(
    pads="5 round pads",
    keys="3 round mode keys",
    lights="8 lights, red, green and amber (PRG2)",
    power="USB bus power, one USB cable feeds both units (SHEET, M4)",
    sockets="micro-USB B and 3.5 mm three-pole jack on each unit (M4)",
    weight_g=72,
    midi="first unit channels 11 to 13, second unit 14 to 16 (PRG2)",
    in_the_box="two units with an adapter each, one USB cable, one link cable, pads of putty, printed cards (SHEET, AF_BAG)",
)
P.io = [
    dict(panel="left", what="micro-USB B: data and power", count=1),
    dict(panel="left", what="3.5 mm jack, three poles: link to the other unit", count=1),
    dict(panel="left", what="lock slot", count=1),
]

# ---- places in the solved pictures: crop boxes for the references ---------------------------------------------------------------
CAMS = {}
for k in "KORN1 KORN2 GREEN H_TOP H_SET H_FRONT H_REAR H_LEFT B_FRONT H_ONE H_FR B_BOT AF_BOT H_BOT".split():
    CAMS[k] = json.load(open(f"{RAW}/work/cam-{k}.json"))


def px(key, x, y, z):
    c = CAMS[key]
    b = [x - WM / 2 - c["camera_position_mm"][0], DM / 2 - y - c["camera_position_mm"][1], z + FT - c["camera_position_mm"][2]]
    q = [sum(r[i] * b[i] for i in range(3)) for r in c["rotation"]]
    return c["focal_px"] * q[0] / q[2] + c["centre_px"][0], c["focal_px"] * q[1] / q[2] + c["centre_px"][1]


def crop(key, x0, y0, z0, x1, y1, z1, pad=15):
    f = CAMS[key]["frame"]
    p = [px(key, x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    return [
        max(0, min(q[0] for q in p) - pad),
        max(0, min(q[1] for q in p) - pad),
        min(f[0], max(q[0] for q in p) + pad),
        min(f[1], max(q[1] for q in p) + pad),
    ]


def seen(shows, box, *keys):
    return [(k, shows, crop(k, *box)) for k in keys]


# ---- the outline ------------------------------------------------------------------------------------------------------------------
OUT = json.load(open(f"{RAW}/work/outline.json"))
OUT = [[min(max(x, 0.0), WM), min(max(y, 0.0), DM)] for x, y in OUT]
keep = [OUT[0]]
for q in OUT[1:]:
    if math.dist(q, keep[-1]) > 0.05:
        keep.append(q)
if math.dist(keep[0], keep[-1]) < 0.05:
    keep.pop()
OUT = keep
N = len(OUT)
area = sum(OUT[i - 1][0] * OUT[i][1] - OUT[i][0] * OUT[i - 1][1] for i in range(N))
SG = 1 if area > 0 else -1
loc = lambda L: [[round(x - WM / 2, 3), round(y - DM / 2, 3)] for x, y in L]


def inset(d, L=None):
    L = L or OUT
    n = len(L)
    r = []
    for i in range(n):
        (ax, ay), (bx, by) = L[i - 1], L[(i + 1) % n]
        t = math.dist((ax, ay), (bx, by))
        nx, ny = -(by - ay) / t * SG, (bx - ax) / t * SG
        r.append([L[i][0] + nx * d, L[i][1] + ny * d])
    return r


AC, AR = (172.15, -87.68), 174.13  # middle and radius of the concave wall
PADS = {1: (17.46, 22.04), 2: (17.46, 47.0), 3: (17.46, 71.95), 4: (42.77, 71.95), 5: (68.0, 71.95)}
KEYS = {"cue": (33.47, 36.05), "roll": (43.25, 46.43), "auto": (53.95, 56.0)}
PO, KO = 21.9, 10.8
SCREWS = [(19.2, 7.0), (6.5, 33.4), (6.5, 82.5), (83.6, 69.2)]
FEET = [(12.2, 14.9), (13.4, 75.4), (75.6, 76.4)]
TH, PIN = (35.45, 55.3), (44.1, 55.2)
USBY, JACKY, LOCKY = 22.1, 42.85, 59.45
X, Y = lambda v: round(v - WM / 2, 3), lambda v: round(v - DM / 2, 3)

# the bevel: level edge 3.3 mm inside the wall, 19 degrees down, then a rounding of 0.8 mm into the wall
A19 = math.radians(19.0)
CZ = CASE_H - (3.3 - (0.8 - 0.8 * math.sin(A19))) * math.tan(A19) - 0.8 * math.cos(A19)
BEV = [
    [3.3, CASE_H],
    *[
        [round(0.8 - 0.8 * math.cos(a), 3), round(CZ + 0.8 * math.sin(a), 3)]
        for a in [math.radians(90 - 19) * k / 4 for k in (4, 3, 2, 1, 0)]
    ],
]  # [inset, height]
WALLTOP = BEV[-1][1]
cuts = []


def wedge(p, q):  # takes the bevel off along one straight piece of the outline
    l = math.dist(p, q)
    nx, ny = (q[1] - p[1]) / l * SG, -(q[0] - p[0]) / l * SG
    return dict(
        pts=[[-i, z] for i, z in BEV] + [[3, WALLTOP], [3, 14], [-3.3, 14]],
        d=round(l + 0.004, 3),
        at=[X((p[0] + q[0]) / 2), Y((p[1] + q[1]) / 2), 0],
        turn=round(math.degrees(math.atan2(ny, nx)), 3),
        cut=True,
    )


for i in range(N):
    p, q = OUT[i], OUT[(i + 1) % N]
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    if abs(math.dist(m, AC) - AR) > 0.25 or math.dist(p, q) < 1.2:
        cuts.append(wedge(p, q))
cuts.append(
    dict(
        rz=[[round(AR + i, 3), z] for i, z in BEV] + [[AR - 3, WALLTOP], [AR - 3, 14], [AR + 3.3, 14], [AR + 3.3, CASE_H]],
        at=[X(AC[0]), Y(AC[1]), 0],
        cut=True,
    )
)
USBCUT = dict(
    pts=[[-2.7, 7.5], [2.7, 7.5], [4.15, 5.9], [4.15, 4.7], [3.4, 4.05], [-3.4, 4.05], [-4.15, 4.7], [-4.15, 5.9]],
    d=5,
    at=[X(0), Y(USBY), 0],
    turn=90,
    cut=True,
)
upright = lambda w, h, r, z0=0: [[-w / 2, z0], [w / 2, z0]] + [
    [round(sx * (w / 2 - r + r * math.cos(a)), 3), round(h - r + r * math.sin(a), 3)]
    for sx, ks in ((1, range(5)), (-1, range(4, -1, -1)))
    for a in [math.radians(22.5 * k) for k in ks]
]  # tongue seen from the left, upper corners rounded
HOLES = [circ(X(x), Y(y), PO / 2) for x, y in PADS.values()] + [circ(X(x), Y(y), KO / 2, 36) for x, y in KEYS.values()]
SHELL = (
    [dict(xy=loc(OUT), holes=HOLES, h=CASE_H)]
    + cuts
    + [dict(xy=loc(inset(1.9)), h=10.37, at=[0, 0, -0.1], cut=True), dict(xy=loc(inset(1.35)), h=2.1, at=[0, 0, -0.1], cut=True)]
    + [
        dict(pts=upright(52.9, 5.0, 0.75, -0.1), d=4, at=[X(0), Y(41.1), 0], turn=90, cut=True),
        USBCUT,
        dict(cyl=[6.0, 4], at=[X(2), Y(JACKY), 4.45], axis=[-1, 0, 0], cut=True),
        dict(box=[4, 7.7, 4.0], r=0.3, at=[X(0), Y(LOCKY), 3.7], cut=True),
    ]
)
top5 = lambda k: crop(k, 0, 0, 0, 90, 88.7, 15)
P.part(
    "case_top",
    "Upper case: top face, bevel and the walls in one piece",
    "chassis",
    dict(w=W, d=D, h=R_(CASE_H, "lower rim to flat top", 0.15)),
    dims=dict(
        wall_h=R_(10.76, "upright part of the walls, up to the rounding", 0.15),
        bevel_in_w=R_(3.3, "from the wall to the edge of the flat top, all round", 0.1),
        bevel_angle_deg=R_(19, "slope of the bevel", 2),
        bevel_round_r=R_(0.8, "bevel into wall", 0.2),
        lower_edge_r=R_(0.5, "soft lower edge of the walls", 0.2),
        front_wall_len=R_(78.9, "between the sharp corners", 0.2),
        left_wall_len=R_(78.5, "between the sharp corners", 0.3),
        rear_wall_angle_deg=R_(28.9, "short rear wall against x, rising to the right", 0.3),
        right_wall_angle_deg=R_(62.4, "short right wall against x", 0.4),
        concave_r=R_(174.1, "wall toward the platter", 2),
        concave_centre_x=R_(172.1, "from the left edge", 2),
        concave_centre_y=R_(-87.7, "from the rear edge, outside", 2),
        corner_r_front_left=R_(6.1, None, 0.4),
        corner_r_rear_left=R_(8.1, None, 0.8),
        corner_r_front_right=R_(7.8, None, 0.6),
        corner_r_rear_tip=R_(4.35, None, 0.5),
        corner_r_right_tip=R_(4.05, None, 0.5),
        pad_hole_dia=drw(PO, "M3", "outer ring of the pads in the drawing; the gap reads 0.35 on H_TOP", 0.25),
        key_hole_dia=drw(KO, "M3", "the same", 0.25),
        wall_thickness=est(1.9, "thin wall on the small photo of the opened unit", 0.5),
        top_thickness=est(2.2, "usual for this wall", 0.6),
        usb_hole_w=R_(8.3, "y 17.95 to 26.25", 0.2, "H_LEFT"),
        usb_hole_h=R_(3.5, "4.0 to 7.5 above the underside", 0.15, "H_LEFT"),
        jack_hole_dia=R_(6.0, "fine ring round the socket", 0.15, "H_LEFT"),
        lock_hole_w=R_(7.7, "y 55.6 to 63.3", 0.15, "H_LEFT"),
        lock_hole_h=R_(4.0, "3.7 to 7.7 above the underside", 0.15, "H_LEFT"),
    ),
    profile=dict(
        kind="solids",
        what="outline pulled up to 12.47 mm with eight round holes; the bevel is taken off along every wall (one wedge per straight piece, one turned ring for the concave wall); hollow below; notch for the tongue of the bottom plate and halves of the sockets in the left wall",
        base="lower rim = flat underside",
        c="photo",
        src="VIEWS+M3",
        tol=0.15,
        solids=SHELL,
    ),
    look=dict(type="chassis"),
    material="plastic, probably ABS (est)",
    colour=CASE,
    finish="fine even satin grain, black",
    detail=[
        "Six sides: left and front wall meet at a right angle; a short wall at the rear left (28.9 degrees) and one at the right (62.4 degrees); between their tips the wall is concave, radius 174 mm, a little more than a 12 inch platter.",
        "All upright corners are round, 4 to 8 mm.",
        "The bevel runs all round with the same width; it gives the case its look.",
        "Eight round holes with a black gap of about 0.35 mm round each pad.",
        "Front wall: white word of the maker. Left wall: sockets and lock slot, no print. The other walls are plain.",
        "The second unit is exactly the same piece.",
    ],
    refs=seen("whole case, unlit", (0, 0, 0, 90, 88.7, 15), "H_TOP", "H_ONE", "H_REAR", "H_LEFT", "KORN1")
    + [
        ("GREEN", "outline straight from above", top5("GREEN")),
        ("M3", "line drawing of outline and holes"),
        ("D_OPEN", "upper case from inside: thin walls, screw posts, eight holes"),
    ],
    build=[
        "Draw the outline with its five radii and the concave wall, pull it up 12.47 mm.",
        "Bevel the top edge: 3.3 mm in, 19 degrees, then round 0.8 mm into the wall.",
        "Cut five holes of 21.9 mm and three of 10.8 mm.",
        "Hollow it with 1.9 mm walls; cut the notch and the sockets in the left wall.",
        "Round the lower edge 0.5 mm.",
    ],
    unknown=["ribs and screw posts inside in numbers", "draft angle of the walls: none seen"],
)

LAB = [(59.95, 52.2), (72.3, 60.1), (60.2, 84.7), (46.9, 77.2)]  # recess of the label, from drawing and photos
LC = (sum(p[0] for p in LAB) / 4, sum(p[1] for p in LAB) / 4)


def quad(cx, cy, w, h, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [
        [round(cx + a * c - b * s, 3), round(cy + a * s + b * c, 3)]
        for a, b in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))
    ]


LBX = quad(60.5, 68.55, 16.5, 27.4, 27.9)
FRM = quad(20.3, 26.0, 20.9, 8.0, -29.6)
frame = lambda w: dict(
    xy=loc(quad(20.3, 26.0, 20.9, 8.0, -29.6)),
    holes=[loc(quad(20.3, 26.0, 20.9 - 2 * w, 8.0 - 2 * w, -29.6))],
    h=0.4,
    at=[0, 0, -0.2],
    cut=True,
)
TRAY = (
    [dict(xy=loc(inset(1.6)), h=2.0), dict(pts=upright(52.6, 5.0, 0.7), d=2.0, at=[X(1.0), Y(41.1), 0], turn=90)]
    + [dict(cyl=[13.0, 0.6], at=[X(x), Y(y), -0.1], cut=True) for x, y in FEET]
    + [dict(cyl=[5.6, 1.5], at=[X(x), Y(y), -0.1], cut=True) for x, y in SCREWS]
    + [dict(cyl=[3.2, 4], at=[X(x), Y(y), -1], cut=True) for x, y in SCREWS]
    + [
        dict(xy=loc(LBX), h=0.35, at=[0, 0, -0.1], cut=True),
        frame(0.35),
        dict(cyl=[7.6, 4], at=[X(TH[0]), Y(TH[1]), -1], cut=True),
        dict(cyl=[4.4, 2.5], at=[X(PIN[0]), Y(PIN[1]), -1], cut=True),
        USBCUT,
        dict(cyl=[6.0, 4], at=[X(2.5), Y(JACKY), 4.45], axis=[-1, 0, 0], cut=True),
        dict(box=[5, 7.7, 4.0], r=0.3, at=[X(0), Y(LOCKY), 3.7], cut=True),
    ]
)
P.part(
    "bottom_plate",
    "Bottom plate with an upright tongue in the socket wall",
    "plate",
    dict(
        w=R_(88.4, "between the inner sides of the rim", 0.4, "M3+AF_BOT"),
        d=R_(85.5, "the same", 0.4, "M3+AF_BOT"),
        h=R_(5.0, "top of the tongue", 0.15, "H_LEFT"),
    ),
    dims=dict(
        plate_thickness=est(2.0, "the floor of the screw holes lies about 1.4 deep", 0.5),
        rim_of_upper_case_w=G_(1.4, "from the wall to the groove", 0.3),
        groove_w=photo(0.25, "AF_BOT+B_BOT", "dark line all round", 0.1),
        tongue_len=R_(52.8, "y 14.7 to 67.5; the drawing gives 51.9", 0.3, "H_LEFT+M3"),
        tongue_corner_r=R_(0.7, "two upper corners", 0.2, "H_LEFT"),
        foot_recess_dia=G_(13.0, None, 0.3),
        foot_recess_depth=est(0.5, "dark ring round the feet", 0.3),
        screw_hole_dia=G_(5.6, None, 0.3),
        screw_hole_depth=est(1.4, "dark ring round the screws", 0.5),
        label_recess_w=photo(16.5, "M3+AF_BOT", None, 0.5),
        label_recess_len=photo(27.4, "M3+AF_BOT", None, 0.7),
        label_recess_depth=est(0.25, "thin bright edge", 0.15),
        adapter_thread_hole_dia=G_(7.6, "seen as a plain dark hole on D_ADAPT", 0.5),
        adapter_locating_hole_dia=G_(4.4, "second hole, 8.7 mm to the right of the first", 0.4),
        moulded_frame_w=G_(20.9, None, 0.5),
        moulded_frame_h=G_(8.0, None, 0.3),
        moulded_line_w=photo(0.35, "H_BOT", "raised or sunk line of the frame", 0.15),
    ),
    profile=dict(
        kind="solids",
        what="flat plate inside the rim of the upper case, tongue 5 mm high that fills the notch in the left wall; recesses for feet, screws and label",
        base="flat underside",
        c="drw",
        src="M3+H_BOT+AF_BOT",
        tol=0.4,
        solids=TRAY,
    ),
    look=dict(type="plate"),
    material="plastic, probably ABS (est)",
    colour="#303033",
    finish="satin grain, the same black as the case",
    detail=[
        "The plate lies level with the lower rim of the upper case; a fine groove runs all round, 1.4 mm inside the wall, and stops at the tongue.",
        "Left wall: the tongue comes up to the middle of the sockets; its seam is a fine line that runs from socket to socket.",
        "Two holes in the middle carry the adapter: the left one has the metal thread, the right one takes a pin.",
        "A thin frame with moulded words and an approval mark at the rear left (leave the mark blank).",
        "Inside: a round boss round the thread, seen on D_OPEN.",
    ],
    refs=seen("underside", (0, 0, 0, 90, 88.7, 0), "H_BOT", "AF_BOT", "B_BOT")
    + [
        ("M3", "line drawing of the underside with every hole"),
        ("D_ADAPT", "underside without the adapter"),
        ("D_OPEN", "plate from inside"),
        ("H_LEFT", "tongue in the socket wall", crop("H_LEFT", 0, 12, 0, 0, 70, 8)),
    ],
    build=[
        "Outline of the case, moved in by 1.6 mm (0.2 mm groove), 2 mm thick.",
        "Add the tongue: 52.8 long, 5 mm high, level with the left wall.",
        "Sink three recesses for the feet, four screw holes, the label field.",
        "Two holes for the adapter.",
        "Engrave the small frame and its words.",
    ],
    unknown=["whether the lines of the frame are raised or sunk", "exact depth of the recesses"],
)


# ==== pads and keys ================================================================================================================
def dome(r0, r1, h, e):
    return (
        [[0, -1.8], [r0 + 0.9, -1.8], [r0 + 0.9, -1.2], [r0, -1.2]]
        + [
            [round(r1 - e + e * math.cos(math.radians(a)), 3), round(h - e + e * math.sin(math.radians(a)), 3)]
            for a in (0, 22.5, 45, 67.5, 90)
        ]
        + [[0, h]]
    )


LIGHT = dict(
    type="two-colour light under the middle",
    off=OFF,
    colours=dict(green=GREEN, amber=AMBERC, red=REDC),
    colour=OFF,
    falloff_green=["#d9f141", "#d5f043", "#d2ec42", "#c7e843", "#b7e54a", "#a5bf7b"],
    falloff_amber=["#edda41", "#ecdb42", "#e8d942", "#e1c943", "#ddbb49", "#d2b985"],
    falloff_note="at 0, 2, 4, 6, 8, 10 mm from the middle on GREEN and AMBER",
    src="GREEN+AMBER+RED+PRG2",
)
PMAT = dict(
    material="translucent silicone rubber (est)",
    colour=OFF,
    finish="milk-white, matt, soft edge; the light fills the whole pad",
    light=LIGHT,
)
P.part(
    "pad",
    "Round pad",
    "pad",
    dict(dia=R_(21.25, "at the panel; 21.1 at the top", 0.1), h=R_(PAD_H, "flat top above the flat top of the case", 0.08)),
    dims=dict(
        opening_dia=drw(PO, "M3", None, 0.25),
        top_dia=R_(21.1, None, 0.1),
        edge_r=R_(0.78, "soft top edge", 0.15),
        gap_w=photo(0.35, "H_TOP", "black ring", 0.1),
        hidden_flange_dia=est(23.0, "a step wider than the hole shows below each pad on D_OPEN", 1),
    ),
    profile=dict(
        kind="revolve",
        what="turned: upright side, soft edge, level top; height 0 is the top of the case, the part below it is inside",
        base="top face of the case",
        c="photo",
        src="VIEWS",
        tol=0.12,
        rz=dome(10.625, 10.55, PAD_H, 0.78),
    ),
    look=dict(type="performance_pad"),
    detail=[
        "Five equal pads in an L: three up the left side, three along the front, the corner pad shared; like the faces 1 to 5 of a die.",
        "Pitch 25.0 mm along y, 25.3 mm along x.",
        "Level top, no dome.",
        "Black dots 3.1 mm wide are printed on top.",
        "All pads and keys hang together in one sheet of rubber (keypad_sheet).",
    ],
    motion=dict(kind="push", travel_mm=est(1.0, "rubber dome key", 0.5)),
    refs=[(k, "pad with three dots", crop(k, 6, 61, 12, 29, 83, 15)) for k in ("H_TOP", "H_ONE", "GREEN", "KORN2")]
    + [("D_OPEN", "the whole keypad taken out"), ("D_PAD", "contact field and light under a pad"), ("M3", "pads in the drawing")],
    build=["Turn the outline.", "Subsurface scattering, white; one light under the middle.", "Put the dots on as print."],
    unknown=["travel and force", "height of the hidden flange"],
    **PMAT,
)
P.part(
    "mode_key",
    "Round mode key",
    "button",
    dict(dia=R_(10.15, "side of the key", 0.1), h=R_(PAD_H, "the same height as the pads", 0.1)),
    dims=dict(
        opening_dia=drw(KO, "M3", None, 0.25), edge_r=R_(0.7, "soft top edge", 0.2), gap_w=photo(0.33, "H_TOP", "black ring", 0.1)
    ),
    profile=dict(
        kind="revolve",
        what="turned like the pads",
        base="top face of the case",
        c="photo",
        src="VIEWS",
        tol=0.12,
        rz=dome(5.075, 5.02, PAD_H, 0.7),
    ),
    look=dict(type="button", style="round"),
    detail=[
        "Three keys on a slanted line along the concave wall.",
        "Black symbol printed on each: triangle; open circle arrow with one dot; the same with two dots.",
    ],
    motion=dict(kind="push", travel_mm=est(1.0, "rubber dome key", 0.5)),
    refs=[(k, "three mode keys", crop(k, 28, 30, 12, 60, 62, 15)) for k in ("H_TOP", "GREEN", "H_REAR")]
    + [("B_KEYS", "close-up of the three keys"), ("D_OPEN", "keys on the keypad")],
    build=["Turn the outline.", "Same rubber as the pads.", "Print the symbol."],
    **PMAT,
)

SH = inset(3.2)
P.part(
    "keypad_sheet",
    "Rubber sheet that joins the pads and keys (inside)",
    "other",
    dict(
        w=est(83, "fills the case inside its walls", 2),
        d=photo(82, "D_OPEN", "as large as the inside of the case", 3),
        h=est(1.0, "thin clear sheet on D_OPEN", 0.4),
    ),
    dims=dict(pads=photo(5, "D_OPEN", "counted", 0), keys=photo(3, "D_OPEN", "counted", 0)),
    profile=dict(
        kind="solids",
        what="thin sheet with the outline of the case",
        base="its lower side",
        c="est",
        src="D_OPEN",
        tol=1.5,
        solids=[dict(xy=loc(SH), h=1.0)],
    ),
    look=dict(type="other"),
    material="translucent silicone rubber (est)",
    colour="#e9ecea",
    finish="milky, thin parts nearly clear",
    detail=["Pads, keys and sheet are one moulding.", "Not to be seen from outside."],
    refs=[("D_OPEN", "keypad taken out, second from left"), ("D_PAD", "what lies below it: gold contact ring and light")],
    build=["Only for a cut-away view: sheet with the outline 3 mm inside the wall, pads on top."],
    unknown=["thickness"],
)
PCBH = [circ(X(TH[0]), Y(TH[1]), 4.6), circ(X(63), Y(62), 2.2, 24)]
P.part(
    "pcb",
    "Circuit board (inside)",
    "other",
    dict(
        w=est(82, "fills the case inside its walls", 3),
        d=photo(80, "D_OPEN", "as large as the inside of the case", 3),
        h=est(1.6, "usual board", 0.2),
    ),
    dims=dict(
        contact_ring_outer_dia=photo(15.5, "D_PAD", "gold ring under a pad, against the 21 mm pads", 1.5),
        contact_ring_inner_dia=photo(9.0, "D_PAD", None, 1.2),
        middle_hole_dia=photo(9.0, "D_OPEN", "room for the boss of the adapter thread", 1.5),
    ),
    profile=dict(
        kind="solids",
        what="board with the outline of the case, a large hole round the adapter thread",
        base="its lower side",
        c="est",
        src="D_OPEN",
        tol=2,
        solids=[dict(xy=loc(inset(4.0)), holes=PCBH, h=1.6)],
    ),
    look=dict(type="other"),
    material="glass fibre board",
    colour="#2c9a50",
    finish="green lacquer, white print, gold contacts",
    detail=[
        "Upper side: eight gold contact rings, each with a light in the middle (LD1 to LD8, SW1 to SW8).",
        "Lower side: one large chip, crystal, sockets at the left edge, print FP0129-04, year 2010.",
        "Not to be seen from outside.",
    ],
    refs=[
        ("D_OPEN", "whole board from below, first from left"),
        ("D_PAD", "contact ring and light"),
        ("D_PCB", "print on the board"),
        ("D_USB", "socket at the edge"),
    ],
    build=["Only for a cut-away view."],
    unknown=["places of the parts in numbers"],
)
P.part(
    "led",
    "Two-colour light on the board",
    "led",
    dict(
        w=photo(1.7, "D_PAD", "against the contact ring", 0.4),
        d=photo(1.6, "D_PAD", "the same", 0.4),
        h=est(0.8, "usual flat light", 0.3),
    ),
    look=dict(type="led"),
    material="flat light with two chips",
    colour="#e8e2c8",
    finish="cream body, clear window",
    detail=["Two chips, red and green; both together give amber.", "One in the middle under every pad and key, eight in all."],
    refs=[("D_PAD", "light in the middle of the contact ring"), ("PRG2", "colours and brightness by number")],
    build=["Small block; use it as the place of the light source."],
    light=dict(colour="#e8e2c8", colours=["red", "green", "amber"]),
)

# ==== underside ================================================================================================================
P.part(
    "foot",
    "Round rubber foot",
    "foot",
    dict(dia=G_(12.2, None, 0.3), h=photo(1.5, "B_BOT+AF_BOT", "1.0 in front of the case, the rest let in", 0.4)),
    dims=dict(proud_h=FOOT, edge_r=est(0.2, "sharp cut edge", 0.15)),
    profile=dict(
        kind="solids",
        what="flat disc",
        base="its glued side",
        c="photo",
        src="B_BOT+M3",
        tol=0.4,
        solids=[dict(cyl=[12.2, 1.5], bevel=0.15)],
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#3a3c40",
    finish="matt dark grey, picks up dust",
    detail=["Three feet: rear left, front left, front right.", "Each stands in a round recess with a dark gap of 0.4 mm."],
    refs=[(k, "foot at the front right", crop(k, 68, 69, 0, 83, 84, 0)) for k in ("B_BOT", "AF_BOT", "H_BOT")]
    + [("M3", "three feet in the drawing"), ("D_ADAPT", "three feet")],
    build=["Disc 12.2 x 1.5 mm, sunk by 0.5 mm."],
)
P.part(
    "case_screw",
    "Case screw, cross head",
    "screw",
    dict(dia=photo(4.7, "AF_BOT+H_BOT", "head inside the 5.6 mm hole", 0.4), h=est(1.0, "part of the head to be seen", 0.4)),
    dims=dict(cross_w=drw(2.6, "M3", None, 0.5)),
    profile=dict(
        kind="solids",
        what="low head with a cross recess",
        base="floor of the screw hole",
        c="photo",
        src="AF_BOT",
        tol=0.4,
        solids=[
            dict(cyl=[4.7, 1.0], bevel=0.25),
            dict(box=[2.8, 0.75, 1], at=[0, 0, 0.3], turn=20, cut=True),
            dict(box=[0.75, 2.8, 1], at=[0, 0, 0.3], turn=20, cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#4a4a4b",
    finish="dark metal, bright where the driver has touched it",
    detail=["Four screws, sunk below the underside.", "They go up into posts of the upper case (D_OPEN)."],
    refs=[(k, "screw at the front left", crop(k, 2, 78, 0, 11, 87, 0)) for k in ("H_BOT", "AF_BOT", "B_BOT")]
    + [("M3", "four screws in the drawing")],
    build=["Flat head with a cross recess, 1.4 mm below the underside."],
    unknown=["thread and length"],
)
P.part(
    "thread_insert",
    "Metal thread for the adapter",
    "terminal",
    dict(dia=drw(7.6, "M3", "outer ring of the hole; the metal ends inside it", 1), h=est(5.0, "as high as the boss inside", 2)),
    dims=dict(thread_dia=est(5.0, "the slotted screw has a 7 mm head", 1)),
    profile=dict(
        kind="solids",
        what="short tube",
        base="its lower end",
        c="est",
        src="D_OPEN",
        tol=1.5,
        solids=[dict(cyl=[7.4, 5.0]), dict(cyl=[5.0, 8], at=[0, 0, -1], cut=True)],
    ),
    look=dict(type="terminal"),
    material="metal (est)",
    colour="#b9b7b2",
    finish="bright metal, dark inside",
    detail=[
        "On D_OPEN a bright ring shines in the boss of the bottom plate.",
        "From below only a dark hole is seen when the adapter is off.",
    ],
    refs=[("D_OPEN", "bright metal in the boss"), ("D_ADAPT", "hole from below"), ("M3", "large circle left of the middle")],
    build=["Tube 7.4 mm wide with a 5 mm hole."],
    unknown=["thread size"],
)
P.part(
    "rating_label",
    "White label on the underside",
    "label",
    dict(w=photo(27.0, "AF_BOT+M3", None, 0.7), d=photo(16.1, "AF_BOT+M3", None, 0.5), h=est(0.1, "printed film", 0.05)),
    dims=dict(
        big_figures_h=photo(2.3, "AF_BOT", "serial number", 0.3),
        text_h=photo(1.5, "AF_BOT", "capitals of the two text lines", 0.3),
    ),
    look=dict(type="label"),
    material="white film",
    colour="#f4f4f4",
    finish="satin, black print",
    printed="approval marks (leave blank); two text lines; a serial number (make one up)",
    detail=[
        "Lies in a shallow field, turned: its lines rise to the front right.",
        'From above to below: a row of approval marks with a crossed-out bin, "Designed in England", "Made in China - FA0399-05", the serial number in larger figures.',
        "The first units have a label with fewer marks (B_BOT).",
        "Both units of a pair can carry the same number.",
    ],
    refs=[(k, "label", crop(k, 46, 51, 0, 75, 86, 0)) for k in ("AF_BOT", "B_BOT", "H_BOT")]
    + [("D_ADAPT", "label from the other side")],
    build=["Thin white sheet in the field.", "Print the lines; draw no approval mark."],
)

# ==== the mounting piece ================================================================================================================
AX = 3.2  # screw to middle of the adapter
P.part(
    "adapter",
    "Adapter for the 45 hole of a turntable",
    "plate",
    dict(
        w=photo(39.4, "H_BOT+B_BOT", "lower disc", 0.5),
        d=photo(39.4, "H_BOT+B_BOT", "lower disc", 0.5),
        h=photo(12.0, "H_BOT+B_BOT+AF_BOT", "11.9, 12.3 and 12.3 in three solved pictures", 0.6),
    ),
    dims=dict(
        base_dia=photo(39.4, "H_BOT+B_BOT", "disc that lies on the case", 0.5),
        base_h=photo(3.3, "H_BOT", None, 0.5),
        body_dia=photo(37.7, "H_BOT+B_BOT", "part that goes into the hole of the turntable", 0.4),
        low_side_h=photo(8.2, "H_BOT+B_BOT", "8.0 and 8.6", 0.5),
        high_side_h=photo(12.0, "H_BOT+B_BOT", None, 0.6),
        ramp_w=photo(4.1, "H_BOT+B_BOT", "slanted face between the two levels, about 43 degrees", 0.5),
        ramp_low_edge_from_middle=photo(3.2, "H_BOT+B_BOT", "2.8 and 3.4", 0.5),
        ramp_high_edge_from_middle=photo(7.3, "H_BOT+B_BOT", "6.7 and 7.8", 0.6),
        screw_hole_dia=photo(9.1, "H_BOT+B_BOT", None, 0.3),
        screw_hole_from_middle=photo(AX, "H_BOT+B_BOT", "toward the low side; 3.45 and 2.7", 0.5),
        screw_hole_depth=est(2.0, "the screw head lies clearly below the face", 0.8),
        edge_r=photo(0.3, "H_BOT", "thin light line", 0.15),
    ),
    profile=dict(
        kind="solids",
        what="lower disc, groove for the ring, body with two levels joined by a ramp, sunk hole for the screw off the middle; height counts away from the case",
        base="side that lies on the case",
        c="photo",
        src="H_BOT+B_BOT",
        tol=0.5,
        solids=[
            dict(cyl=[39.4, 3.3], bevel=0.2),
            dict(cyl=[37.7, 12.0], bevel=0.3),
            dict(pts=[[-3.2, 8.2], [-7.3, 12.0], [-7.3, 14], [30, 14], [30, 8.2]], d=60, cut=True),
            dict(cyl=[9.1, 6], at=[AX, 0, 6.2], cut=True),
            dict(cyl=[5.2, 14], at=[AX, 0, -1], cut=True),
        ],
    ),
    look=dict(type="ep_adaptor"),
    material="hard plastic (est)",
    colour="#1c1c1f",
    finish="semi-gloss black, faces smoother than the case",
    detail=[
        "One on each unit; sits off the middle under the case, held by one slotted screw.",
        "Goes into the round hole that turntables have for the 45 adapter; taken off with a coin or a screwdriver when the unit lies on a CD player or laptop (M3, SHEET).",
        "The face has two levels: the smaller part, away from the screw, is 3.8 mm higher.",
        "It can be screwed on in two positions a quarter turn apart: H_BOT and AF_BOT show the high side toward the socket wall, B_BOT toward the rear.",
    ],
    refs=[(k, "adapter on the case", crop(k, 12, 34, -12, 54, 77, 0)) for k in ("H_BOT", "AF_BOT", "B_BOT")]
    + [
        ("D_ADAPT", "adapter on its own"),
        ("BELOW", "adapter from the side: disc, ring, body, step"),
        ("D_HOLE", "with the hole it goes into"),
        ("SLOT", "the same"),
        ("M3", "how it is taken off"),
    ],
    mount="one slotted screw into thread_insert; a pin or edge into the second hole of the bottom plate (not seen)",
    build=[
        "Disc 39.4 x 3.3 mm, on it a cylinder of 37.7 mm up to 12.0 mm.",
        "Cut the larger part down to 8.2 mm; ramp 4.1 mm wide.",
        "Sink the screw hole 3.2 mm off the middle.",
        "Put the ring into the corner.",
    ],
    unknown=["its side toward the case: no picture", "how the pin hole of the plate is used"],
)
P.part(
    "adapter_ring",
    "Round ring of the adapter",
    "ring",
    dict(
        dia=photo(39.9, "H_BOT", "widest place of the adapter", 0.4),
        h=photo(1.4, "H_BOT+BELOW", "light band between two dark lines", 0.4),
    ),
    dims=dict(cord_dia=photo(1.4, "H_BOT+BELOW", None, 0.4)),
    profile=dict(
        kind="revolve",
        what="ring with a round section",
        base="its lower side",
        c="photo",
        src="H_BOT",
        tol=0.4,
        rz=[
            [round(19.25 + 0.7 * math.cos(math.radians(a)), 3), round(0.7 + 0.7 * math.sin(math.radians(a)), 3)]
            for a in range(0, 361, 30)
        ],
    ),
    look=dict(type="ring"),
    material="rubber (est: rounded band with a dark groove on both sides, duller than the plastic)",
    colour="#2b2b2e",
    finish="matt black",
    detail=["Stands out by 0.2 mm over the disc and 1.1 mm over the body: it holds the adapter tight in the hole."],
    refs=[
        ("H_BOT", "light rounded band round the adapter", crop("H_BOT", 12, 34, -6, 54, 77, 0)),
        ("BELOW", "band between two dark lines"),
        ("D_ADAPT", "the same on the loose adapter"),
    ],
    build=["Ring of 1.4 mm cord, outer width 39.9 mm, 3.3 mm above the foot of the adapter."],
    unknown=["loose ring or part of the moulding"],
)
P.part(
    "adapter_screw",
    "Slotted screw of the adapter",
    "screw",
    dict(dia=photo(7.2, "AF_BOT+H_BOT", "head inside the 9.1 mm hole", 0.5), h=est(2.0, "head only", 0.7)),
    dims=dict(
        slot_w=photo(1.3, "AF_BOT+H_BOT", None, 0.3),
        slot_depth=est(1.0, "dark slot", 0.4),
        thread_dia=est(5.0, "fits the head", 1),
    ),
    profile=dict(
        kind="solids",
        what="low head with one slot",
        base="under the head",
        c="photo",
        src="AF_BOT",
        tol=0.5,
        solids=[dict(cyl=[7.2, 2.0], bevel=0.3), dict(box=[1.3, 9, 2], at=[0, 0, 1.0], cut=True)],
    ),
    look=dict(type="screw", style="slotted"),
    material="steel (est)",
    colour="#5b5b5a",
    finish="dark metal, scratched",
    detail=["Wide straight slot for a coin or a flat screwdriver.", "The head lies about 2 mm below the low level."],
    refs=[
        ("AF_BOT", "screw in the adapter", crop("AF_BOT", 30, 50, -8, 41, 61, -8)),
        ("H_BOT", "the same", crop("H_BOT", 30, 50, -8, 41, 61, -8)),
        ("B_BOT", "the same", crop("B_BOT", 30, 50, -8, 41, 61, -8)),
        ("D_ADAPT", "the same"),
    ],
    build=["Head 7.2 mm with a slot of 1.3 mm."],
    unknown=["length and thread"],
)

# ==== sockets ================================================================================================================
LP = lambda *b: crop("H_LEFT", 0, b[0], b[1], 0, b[2], b[3])
micro = lambda e: [
    [-2.55 + 0.4 * e, -1.5 + e],
    [2.55 - 0.4 * e, -1.5 + e],
    [3.95 - e, 0.1 + 0.3 * e],
    [3.95 - e, 0.7 - 0.4 * e],
    [3.15 - 0.4 * e, 1.5 - e],
    [-3.15 + 0.4 * e, 1.5 - e],
    [-3.95 + e, 0.7 - 0.4 * e],
    [-3.95 + e, 0.1 + 0.3 * e],
]  # own y runs down: the narrow side is above
P.part(
    "micro_usb",
    "Micro-USB B socket",
    "socket",
    dict(
        w=R_(7.9, "outside of the metal", 0.15, "H_LEFT"),
        hgt=R_(3.0, "outside of the metal", 0.15, "H_LEFT"),
        recess=photo(0.4, "H_LEFT+BELOW", "the metal ends just behind the wall", 0.3),
    ),
    dims=dict(
        metal_w=est(0.3, "usual sheet", 0.1),
        top_w=R_(5.1, "level part of the upper side", 0.15, "H_LEFT"),
        bottom_w=R_(6.3, "level part of the lower side", 0.15, "H_LEFT"),
        slanted_side_h=R_(1.6, "the sides lean in toward the top", 0.2, "H_LEFT"),
        tongue_w=R_(3.4, None, 0.2, "H_LEFT"),
        contact_pitch=R_(0.65, "five gold contacts on the upper side of the tongue", 0.04, "H_LEFT"),
        depth=est(5.0, "usual socket", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="metal tube, narrow side above, dark tongue with five contacts; height 0 is the mouth",
        base="mouth",
        c="photo",
        src="H_LEFT",
        tol=0.3,
        solids=[
            dict(xy=micro(0), holes=[micro(0.3)], h=5.0, at=[0, 0, -5.4], colour="#c6c5c0", metal=True),
            dict(xy=micro(0.15), h=0.3, at=[0, 0, -5.6], colour="#0c0c0d"),
            dict(box=[3.5, 0.6, 4.2], at=[0, -0.35, -5.4], colour="#1b1b1d"),
        ]
        + [dict(box=[0.3, 0.06, 3.9], at=[round(0.65 * k, 2), -0.68, -5.3], colour="#d9a86a", metal=True) for k in range(-2, 3)],
    ),
    look=dict(type="socket", style="usb_micro_b"),
    material="steel, black plastic tongue",
    colour="#c6c5c0",
    finish="bright metal",
    detail=[
        "Narrow side up.",
        "Sits in the upper case; the lower part of its hole is in the tongue of the bottom plate.",
        "Used on one unit of the pair only: that unit becomes the first (left) one and feeds the other (M4).",
    ],
    refs=[
        ("H_LEFT", "socket in the wall", LP(16, 2, 28, 9)),
        ("D_USB", "socket on the board"),
        ("BELOW", "socket in the wall"),
        ("M4", "how it is cabled"),
    ],
    build=["Tube 7.9 x 3.0 mm: sides lean in toward the top, small cut corners below.", "Tongue inside."],
)
P.part(
    "jack_socket",
    "3.5 mm jack socket, three poles",
    "socket",
    dict(dia=R_(5.6, "collar", 0.15, "H_LEFT"), recess=photo(0.2, "H_LEFT", "collar about level with the wall", 0.2)),
    dims=dict(
        hole_dia=R_(3.6, None, 0.1, "H_LEFT"),
        recess_dia=R_(6.0, "hole in the wall", 0.15, "H_LEFT"),
        depth=est(12, "usual socket", 2),
    ),
    profile=dict(
        kind="solids",
        what="plastic collar with a hole; height 0 is its face",
        base="face of the collar",
        c="photo",
        src="H_LEFT",
        tol=0.3,
        solids=[dict(cyl=[5.6, 9], at=[0, 0, -9.2], bevel=0.2), dict(cyl=[3.6, 8.6], at=[0, 0, -8.4], cut=True)],
    ),
    look=dict(type="socket", style="jack_3_5"),
    material="black plastic, metal springs inside",
    colour="#232325",
    finish="satin",
    detail=[
        "Its middle lies 1.35 mm lower than that of the USB socket.",
        "Carries data and power to the second unit (M4, SHEET).",
    ],
    refs=[
        ("H_LEFT", "socket in the wall", LP(38, 0, 48, 9)),
        ("BELOW", "the same"),
        ("D_OPEN", "socket on the board"),
        ("M4", "how it is cabled"),
    ],
    build=["Collar 5.6 mm, hole 3.6 mm."],
)
P.part(
    "lock_slot",
    "Lock slot",
    "socket",
    dict(
        w=R_(7.1, "dark hole", 0.15, "H_LEFT"),
        hgt=R_(2.8, "dark hole", 0.15, "H_LEFT"),
        recess=est(3.2, "the bottom is black, so its depth is not seen", 1.5),
    ),
    dims=dict(
        mouth_w=R_(7.7, "opening in the wall", 0.15, "H_LEFT"),
        mouth_h=R_(4.0, "opening in the wall", 0.15, "H_LEFT"),
        ledge_h=R_(1.0, "plain ledge under the hole, same black as the case, part of the bottom plate", 0.3, "H_LEFT"),
        ledge_recess=est(0.4, "a thin line shows that it lies just behind the wall", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="dark floor behind the hole",
        base="wall",
        c="photo",
        src="H_LEFT",
        tol=0.4,
        solids=[
            dict(box=[9.0, 5.0, 0.4], at=[0, 0, -3.6], colour="#0d0d0e"),
            dict(box=[7.6, 1.0, 2.7], at=[0, 1.9, -3.1], colour="#303033"),
        ],
    ),
    look=dict(type="socket", style="kensington"),
    material="hole in the case",
    colour="#101011",
    finish="black inside",
    standard="kensington_slot",
    detail=["For a laptop lock.", "Mostly in the upper case, its lower part in the tongue."],
    refs=[
        ("H_LEFT", "slot in the wall", LP(54, 2, 65, 9)),
        ("BELOW", "the same"),
        ("H_BOT", "slot from below", crop("H_BOT", 0, 54, 2, 0, 65, 8)),
    ],
    build=["Cut 7.7 x 4.0 mm, dark floor behind it; the lowest 1.0 mm is filled by a ledge 0.4 mm behind the wall."],
)

# ==== loose things in the box ================================================================================================================
BLACK = dict(material="black moulded plastic (est)", colour="#1b1b1d", finish="satin")
STEEL = "#d2cfc6"
P.part(
    "link_plug",
    "Link cable: right-angled 3.5 mm plug (two of them, loose)",
    "cable",
    dict(
        w=photo(14.0, "H_SET", "body along the pin, laid flat with a solved camera", 0.8),
        d=photo(20.8, "H_SET", "body and bend relief, along the cable", 1),
        h=est(7.5, "the visible side wall is about as high as on usual plugs", 1),
    ),
    dims=dict(
        pin_len=photo(13.5, "H_SET", "overexposed; a usual pin is 14", 0.7),
        pin_dia=photo(3.4, "AF_BAG", "goes into the 3.6 mm hole", 0.3),
        body_d=photo(10.8, "H_SET", "across the pin, without the relief", 0.8),
        relief_len=photo(10.0, "H_SET", None, 0.6),
        relief_dia=photo(4.9, "H_SET", "4.6 at the cable, 5.2 at the body", 0.4),
        rib_count=photo(5, "H_SET", "cross grooves", 1),
    ),
    profile=dict(
        kind="solids",
        what="body with a slanted inner corner, ribbed relief at a right angle to the pin; own x runs along the pin, own y along the cable",
        base="lower side of the body",
        c="photo",
        src="H_SET",
        tol=1,
        solids=[
            dict(xy=[[-7, -10.4], [-7, 0.4], [-0.3, 0.4], [1.8, 0], [4.5, -1.7], [7, -2.1], [7, -10.4]], h=7.5, round=0.8),
            dict(cyl=[5.2, 3], at=[-3.4, 0, 3.75], axis=[0, 1, 0]),
            dict(cyl=[4.7, 7], at=[-3.4, 3, 3.75], axis=[0, 1, 0]),
        ]
        + [dict(cyl=[5.3, 0.9], at=[-3.4, 2.2 + 1.7 * k, 3.75], axis=[0, 1, 0]) for k in range(5)]
        + [
            dict(path=[[-3.4, 9, 3.75], [-3.4, 22, 3.5], [-2.5, 38, 2.2]], dia=2.0),
            dict(cyl=[3.4, 6.0], at=[7, -5.9, 3.75], axis=[1, 0, 0], colour=STEEL, metal=True),
            dict(cyl=[3.4, 0.6], at=[13, -5.9, 3.75], axis=[1, 0, 0], colour="#19191a"),
            dict(cyl=[3.4, 2.4], at=[13.6, -5.9, 3.75], axis=[1, 0, 0], colour=STEEL, metal=True),
            dict(cyl=[3.4, 0.6], at=[16.0, -5.9, 3.75], axis=[1, 0, 0], colour="#19191a"),
            dict(
                rz=[[1.2, 0], [1.7, 0.9], [1.7, 1.6], [1.0, 3.3], [0, 3.9]],
                at=[16.6, -5.9, 3.75],
                axis=[1, 0, 0],
                colour=STEEL,
                metal=True,
            ),
        ],
    ),
    look=dict(type="cable"),
    detail=[
        "Both ends of the link cable carry the same plug (M4, AF_BAG).",
        "Three metal fields, two black rings.",
        "In place the pin goes straight into the left wall and the cable runs along it.",
    ],
    refs=[
        ("H_SET", "plug on white, lower left", [190, 1130, 540, 1570]),
        ("AF_BAG", "both plugs side by side, pins in sight"),
        ("AF_USE", "both plugs in place"),
        ("D_PLUGS", "plug in place"),
        ("CABLED", "in place on the maker picture"),
    ],
    build=[
        "Body 14 x 10.8 x 7.5 mm with a hollow inner corner.",
        "Relief with five grooves.",
        "Pin with two rings and a pointed tip.",
    ],
    unknown=["height of the body"],
    **BLACK,
)
P.part(
    "link_cord",
    "Link cable: cord (loose)",
    "cable",
    dict(
        dia=photo(2.0, "H_SET+AF_USE", "1.6 on the overexposed photo, 2.2 on AF_USE", 0.4),
        w=photo(2.0, "H_SET+AF_USE", None, 0.4),
        d=est(1500, "the coil on AF_USE has about five turns of 260 mm and two free ends", 400),
    ),
    dims=dict(),
    profile=dict(
        kind="solids",
        what="sample piece, 60 mm",
        base="lower side",
        c="photo",
        src="AF_USE",
        tol=0.5,
        solids=[dict(path=[[-30, 0, 1], [-10, 2, 1], [10, -2, 1], [30, 0, 1]], dia=2.0)],
    ),
    look=dict(type="cable"),
    detail=["Thinner than the USB cable.", "Delivered rolled up with a black wire tie."],
    refs=[("AF_USE", "rolled up between the units"), ("H_SET", "thin cord at the lower left"), ("AF_BAG", "in the bag")],
    build=["Round cord of 2 mm."],
    unknown=["length"],
    **BLACK,
)
P.part(
    "usb_plug_micro",
    "USB cable: right-angled micro plug at the unit (loose)",
    "cable",
    dict(
        w=photo(17.2, "H_SET", "body along the cable", 0.8),
        d=photo(9.2, "H_SET", "body along the plug", 0.8),
        h=est(8.0, "the visible side wall is as high as this at the angle of the photo", 1.2),
    ),
    dims=dict(
        front_w=photo(10.1, "H_SET", "face that carries the plug", 0.6),
        arm_d=photo(5.6, "H_SET", "part toward the cable is less deep", 0.5),
        metal_w=photo(5.9, "H_SET", "metal to be seen; the socket takes 6.9 at most", 0.6),
        metal_len=photo(2.0, "H_SET", "metal in front of the body, seen at an angle; usual 4 to 5", 1.5),
        relief_len=photo(11.0, "H_SET", "four rings", 1),
        relief_dia=photo(5.8, "H_SET", "7 at the body, 5 at the cable", 0.6),
    ),
    profile=dict(
        kind="solids",
        what="L-shaped body, metal plug, ribbed relief; own x runs along the cable, own y away from the unit",
        base="lower side of the body",
        c="photo",
        src="H_SET",
        tol=1,
        solids=[
            dict(
                xy=[[-8.6, -4.6], [1.5, -4.6], [1.9, -2.4], [3.4, -1.0], [8.6, -1.0], [8.6, 4.6], [-8.6, 4.6]], h=8.0, round=0.6
            ),
            dict(box=[6.8, 4.6, 1.8], r=0.3, at=[-3.5, -6.8, 3.1], colour=STEEL, metal=True),
            dict(cyl=[4.6, 11], at=[8.4, 1.8, 4.0], axis=[1, 0, 0]),
        ]
        + [dict(cyl=[round(7.0 - 0.5 * k, 1), 1.3], at=[round(9.8 + 2.5 * k, 1), 1.8, 4.0], axis=[1, 0, 0]) for k in range(4)]
        + [dict(path=[[18.5, 1.8, 4.0], [30, 2.5, 3.6], [48, 6, 2.0]], dia=3.4)],
    ),
    look=dict(type="cable"),
    detail=[
        "In place the cable leaves along the left wall, like the link cable.",
        "A small raised maker or USB sign on the flat side (leave blank).",
    ],
    refs=[
        ("H_SET", "plug on white, upper left", [700, 240, 1080, 620]),
        ("AF_BAG", "same plug in the bag, lower right"),
        ("D_PLUGS", "plug in place"),
        ("CABLED", "in place on the maker picture"),
    ],
    build=["L-shaped body 17.2 x 9.2 x 8 mm.", "Metal plug on the short arm.", "Relief with four rings that get smaller."],
    unknown=["height of the body", "full length of the metal"],
    **BLACK,
)
P.part(
    "usb_plug_a",
    "USB cable: USB-A plug at the computer (loose)",
    "cable",
    dict(
        w=photo(14.6, "AF_BAG", "width of the body against the 12 mm metal shell", 1.2),
        d=photo(48.0, "H_SET+AF_BAG", "metal shell and body", 2),
        h=photo(7.0, "H_SET", "narrow side of the body", 0.5),
    ),
    dims=dict(
        body_len=photo(35.5, "H_SET", "36.6 on AF_BAG", 1.5),
        shell_w=est(12.0, "standard plug", 0.1),
        shell_h=est(4.5, "standard plug", 0.1),
        shell_len=est(12.0, "standard plug", 0.7),
        grip_lines=photo(6, "H_SET", "cross grooves on the narrow sides", 2),
        rear_step_w=photo(9.0, "AF_BAG", "narrow rear part", 1),
    ),
    profile=dict(
        kind="solids",
        what="metal shell, long body with a narrower rear part, relief; own y runs from the mouth to the cable",
        base="lower side of the body",
        c="photo",
        src="H_SET+AF_BAG",
        tol=1.2,
        solids=[
            dict(box=[12.0, 12.0, 4.5], r=0.5, at=[0, 6.0, 1.25], colour=STEEL, metal=True),
            dict(box=[11.3, 0.4, 1.8], at=[0, 0.1, 1.6], colour="#18181a"),
        ]
        + [dict(box=[2.5, 2.0, 0.1], at=[x, 6.2, 5.7], colour="#101011") for x in (-3.0, 3.0)]
        + [
            dict(box=[14.6, 24.5, 7.0], r=1.0, at=[0, 24.2, 0], round=0.8),
            dict(box=[9.0, 10.0, 6.4], r=1.0, at=[0, 41.2, 0.3], round=0.6),
            dict(cyl=[6.5, 3], at=[0, 46, 3.5], axis=[0, 1, 0]),
            dict(cyl=[5.2, 9], at=[0, 48, 3.5], axis=[0, 1, 0]),
            dict(path=[[0, 56, 3.5], [1, 70, 3.0], [4, 90, 1.7]], dia=3.4),
        ],
    ),
    look=dict(type="cable"),
    detail=["Fine cross grooves on both narrow sides.", "A raised USB sign in a sunk field on the flat side (leave blank)."],
    refs=[
        ("H_SET", "plug at the upper right, from its narrow side", [2130, 300, 2680, 760]),
        ("AF_BAG", "plug from its flat side, lower right"),
    ],
    build=["Shell 12 x 12 x 4.5 mm.", "Body 24.5 mm long, then a narrower part of 10 mm.", "Relief and cord."],
    unknown=["contacts not seen"],
    **BLACK,
)
P.part(
    "usb_cord",
    "USB cable: cord (loose)",
    "cable",
    dict(
        dia=photo(3.4, "H_SET", "behind the relief of the micro plug", 0.3),
        w=photo(3.4, "H_SET", None, 0.3),
        d=est(1500, "the coil on H_SET holds both cables, about 118 mm long turns", 400),
    ),
    dims=dict(),
    profile=dict(
        kind="solids",
        what="sample piece, 60 mm",
        base="lower side",
        c="photo",
        src="H_SET",
        tol=0.4,
        solids=[dict(path=[[-30, 0, 1.7], [-10, 2, 1.7], [10, -2, 1.7], [30, 0, 1.7]], dia=3.4)],
    ),
    look=dict(type="cable"),
    detail=["Black, round, satin."],
    refs=[("H_SET", "rolled up on white"), ("AF_BAG", "in the bag")],
    build=["Round cord of 3.4 mm."],
    unknown=["length"],
    **BLACK,
)
P.part(
    "putty_pad",
    "Strip of putty between two papers (loose)",
    "other",
    dict(
        w=photo(17.5, "AF_BAG", "against the USB-A shell in the same picture", 2),
        d=photo(48, "AF_BAG", "the same", 4),
        h=est(3.0, "thin black strip with paper on both sides", 1.2),
    ),
    dims=dict(paper_h=est(0.1, "release paper", 0.05)),
    profile=dict(
        kind="solids",
        what="black putty between two sheets of paper",
        base="lower paper",
        c="photo",
        src="AF_BAG",
        tol=2,
        solids=[
            dict(box=[17.5, 48, 0.1]),
            dict(box=[17.9, 48.6, 2.8], r=1.0, at=[0.3, 0, 0.1], colour="#1a1a1b", round=0.8),
            dict(box=[17.5, 48, 0.1], at=[0, 0, 2.9]),
        ],
    ),
    look=dict(type="other"),
    material="black removable putty, white release paper",
    colour="#e6e8e6",
    finish="matt paper, black putty at the edges",
    detail=[
        "Holds the unit on smooth or slanted places where the adapter does not fit (M4, SHEET).",
        "Lies in a small clear bag.",
    ],
    refs=[("AF_BAG", "strip in its bag, right side"), ("M4", "how it is used"), ("SHEET", "named in the data sheet")],
    build=["Black strip with paper above and below."],
    unknown=["how many are in the box: one bag with one stack is seen"],
)

# ==== places ================================================================================================================
u = lambda z: z + FOOT
P.place("case_top", "case", WM / 2, DM / 2, FOOT)
P.place("bottom_plate", "bottom", WM / 2, DM / 2, FOOT, parent="case")
P.place("pcb", "board", WM / 2, DM / 2, est(FT + 6.4, "hidden, above the sockets", 1), parent="bottom")
P.place("keypad_sheet", "keypad", WM / 2, DM / 2, est(FT + 9.0, "hidden, right below the top", 1), parent="case")
FNAME = ("rear_left", "front_left", "front_right")
for n, (x, y) in zip(FNAME, FEET):
    P.place(
        "foot", f"foot_{n}", G_(x), G_(y), est(FT + 0.5, "glued side, 0.5 inside the recess", 0.3), parent="bottom", face="bottom"
    )
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        G_(x),
        G_(y),
        est(FT + 1.4, "floor of the screw hole", 0.5),
        parent="bottom",
        face="bottom",
    )
P.place("thread_insert", "thread", G_(TH[0]), G_(TH[1]), est(FT + 0.3, "just inside the plate", 0.5), parent="bottom")
P.place(
    "rating_label",
    "label",
    photo(60.5, "M3+AF_BOT", None, 0.5),
    photo(68.55, "M3+AF_BOT", None, 0.5),
    est(FT + 0.25, "floor of its field", 0.15),
    rot=round(90 - 27.9, 1),
    parent="bottom",
    face="bottom",
    note="as you look at the underside; the lines of print run parallel to its long side",
)
ADX, ADY = TH[0] - AX, TH[1]
LOOSE = "screwed on when delivered; left off here because the unit then does not lie on its feet"
P.place(
    "adapter",
    "adapter",
    photo(ADX, "H_BOT", "middle of the disc; 32.4 read", 0.5),
    photo(ADY, "H_BOT", None, 0.4),
    FOOT,
    parent="bottom",
    face="bottom",
    shown=False,
    note=LOOSE + ". It hangs from the underside and reaches 12 mm down",
)
P.place(
    "adapter_ring",
    "adapter_ring",
    photo(ADX, "H_BOT", None, 0.5),
    photo(ADY, "H_BOT", None, 0.4),
    photo(FT - 3.3, "H_BOT", None, 0.5),
    parent="adapter",
    face="bottom",
    shown=False,
    note=LOOSE,
)
P.place(
    "adapter_screw",
    "adapter_screw",
    G_(TH[0]),
    G_(TH[1]),
    est(FT - 4.2, "about 2 mm below the low level", 1),
    parent="adapter",
    face="bottom",
    shown=False,
    note=LOOSE,
)
for i, (pt, x, y, nt) in enumerate(
    (
        ("link_plug", 120, 20, "first end"),
        ("link_plug", 120, 60, "second end, the same plug"),
        ("link_cord", 120, 90, "sample of the cord"),
        ("usb_plug_micro", 170, 20, "end at the unit"),
        ("usb_plug_a", 170, 60, "end at the computer"),
        ("usb_cord", 170, 110, "sample of the cord"),
        ("putty_pad", 210, 40, "strip of putty"),
    )
):
    P.place(
        pt,
        f"loose_{i + 1}_{pt}",
        est(x, "laid beside the unit", 50),
        est(y, "laid beside the unit", 50),
        0,
        shown=False,
        note="loose, in the box: " + nt,
    )

DOTS = {
    1: [(0, 0)],
    2: [(4.04, -4.04), (-4.04, 4.04)],
    3: [(4.04, -4.04), (0, 0), (-4.04, 4.04)],
    4: [(-4.04, -4.04), (4.04, -4.04), (-4.04, 4.04), (4.04, 4.04)],
}
DOTS[5] = DOTS[4] + [(0, 0)]
LR, AL = {1: "1/16", 2: "1/8", 3: "1/4", 4: "1/2", 5: "1"}, {1: 1, 2: 2, 3: 4, 4: 8, 5: 16}
for n, (x, y) in PADS.items():
    P.put(
        "pad",
        f"pad.{n}",
        (R_(x), R_(y)),
        "pads",
        f"Pad {n}",
        photo_color=OFF,
        does=f"cue point {n}; loop roll of {LR[n]} beat; loop of {AL[n]} beats",
        manual_ref="M5",
        printed=f"{n} black dot" + ("s" if n > 1 else ""),
    )
    P.place("led", f"led.pad.{n}", R_(x), R_(y), est(FT + 8.0, "on the board under the middle of the pad", 1), parent="board")
    P.print(
        "printed_dots",
        [
            x + min(a for a, _ in DOTS[n]) - 1.56,
            y + min(b for _, b in DOTS[n]) - 1.56,
            x + max(a for a, _ in DOTS[n]) + 1.56,
            y + max(b for _, b in DOTS[n]) + 1.56,
        ],
        "VIEWS",
        on=f"pad.{n}",
        points=[[round(x + a, 2), round(y + b, 2)] for a, b in DOTS[n]],
        dot_mm=3.12,
        color=INK,
        note="places good to 0.05 mm, size to 0.05 mm",
    )
ICON = json.load(open(f"{RAW}/work/icons.json"))
WHAT = dict(
    cue=(
        "Hot Cue mode",
        "filled triangle that points right",
        "pads store and start cue points 1 to 5; held down: pads delete them",
    ),
    roll=(
        "Loop Roll mode",
        "open circle arrow with one dot",
        "pads roll loops of 1/16, 1/8, 1/4, 1/2 and 1 beat; held down: user mode 1",
    ),
    auto=(
        "Auto Loop mode",
        "open circle arrow with two dots",
        "pads set loops of 1, 2, 4, 8 and 16 beats; held down: user mode 2",
    ),
)
for n, (x, y) in KEYS.items():
    P.put(
        "mode_key",
        f"mode.{n}",
        (R_(x), R_(y)),
        "mode keys",
        WHAT[n][0],
        photo_color=OFF,
        does=WHAT[n][2],
        symbol=WHAT[n][1],
        manual_ref="M5",
    )
    P.place("led", f"led.mode.{n}", R_(x), R_(y), est(FT + 8.0, "on the board under the middle of the key", 1), parent="board")
    O = ICON[n]
    xs, ys = [q[0] for L in O for q in L], [q[1] for L in O for q in L]
    P.print(
        "printed_icon",
        [min(xs), min(ys), max(xs), max(ys)],
        "H_TOP",
        on=f"mode.{n}",
        icon=WHAT[n][1],
        outlines=O,
        color=INK,
        note="outline traced on the photo, good to 0.05 mm",
    )

P.put(
    "micro_usb",
    "usb",
    (R_(USBY, None, 0.15, "H_LEFT"), R_(5.8, "above the flat underside", 0.12, "H_LEFT") + FOOT),
    "left wall",
    "Micro-USB socket",
    face="left",
    face_x=0.4,
    manual_ref="M4",
)
P.put(
    "jack_socket",
    "link",
    (R_(JACKY, None, 0.1, "H_LEFT"), R_(4.45, "above the flat underside", 0.12, "H_LEFT") + FOOT),
    "left wall",
    "Link socket, 3.5 mm",
    face="left",
    face_x=0.2,
    manual_ref="M4",
)
P.put(
    "lock_slot",
    "lock",
    (R_(LOCKY, None, 0.15, "H_LEFT"), R_(6.1, "dark hole; the opening runs from 3.7 to 7.7", 0.15, "H_LEFT") + FOOT),
    "left wall",
    "Lock slot",
    face="left",
)

# ==== print =====================================================================================================================
WC = (32.2, 56.85)
wq = quad(*WC, 17.2, 5.2, -45)
lines_ = [quad(WC[0] + s * 1.48 * 0.7071, WC[1] + s * 1.48 * 0.7071, 17.1, 2.2, -45) for s in (-1, 1)]
P.brand(
    [
        round(min(q[0] for q in wq), 2),
        round(min(q[1] for q in wq), 2),
        round(max(q[0] for q in wq), 2),
        round(max(q[1] for q in wq), 2),
    ],
    "H_TOP+GREEN",
    "word mark of the product in white, twice: one line to be read from the front right, the other upside down above it, so that it can be read on both sides of a pair. The real field is the turned rectangle in outline",
    outline=wq,
    lines=lines_,
    turn_deg=-45,
    letter_h_mm=2.2,
    line_gap_mm=0.75,
    colour=WHITE,
    tol_mm=0.15,
)
P.brand(
    [17.1, round(FT + 2.9, 2), 64.0, round(FT + 7.9, 2)],
    "VIEWS",
    "word mark of the maker in white on the front wall, with a small sign of 1.6 mm behind it",
    face="front",
    small_letter_h_mm=3.95,
    colour=WHITE,
    tol_mm=0.15,
    note="on the real units; the maker pictures KORN1 and KORN2 show it about 7 percent smaller",
)
P.extra["bottom_panel"] = dict(
    note="seen in the coordinates of the top (x from the left edge, y from the rear edge); outlines are the four corners",
    label=dict(
        outline=rnd(LBX, 2),
        src="M3+AF_BOT+B_BOT",
        tol_mm=0.6,
        lines=[
            dict(what="row of approval marks and a crossed-out bin", draw="leave blank"),
            dict(text="Designed in England", capital_mm=1.5),
            dict(text="Made in China - FA0399-05", capital_mm=1.5),
            dict(what="serial number, ten figures and letters", capital_mm=2.3, draw="make one up"),
        ],
    ),
    moulded_frame=dict(
        outline=rnd(FRM, 2),
        src="M3+H_BOT",
        tol_mm=0.5,
        holds="approval mark (leave blank) and two short lines with the name of maker and product (leave blank)",
        line_mm=0.35,
    ),
    adapter_holes=dict(thread=list(TH), pin=list(PIN), src="M3+D_ADAPT", tol_mm=0.5),
)
P.extra["second_unit"] = dict(
    same_piece=True,
    proof="both units of a used pair were measured in seven photos (H_SET to H_REAR): every place agrees within 0.1 mm, the print within 0.2 mm; on AF_BOT both undersides are the same, even the serial number",
    differs=[
        "nothing in shape, print or colour",
        "by the cables only: the unit with the USB cable becomes the first one (left deck, MIDI channels 11 to 13, flashes red at the start), the one on the link cable the second (right deck, channels 14 to 16, flashes green) (M4, PRG2)",
        "on a turntable the second unit is usually turned by a quarter turn; the pads look the same from every side, the word is printed twice for that reason",
    ],
    usual_scene="two units, each in the corner of a turntable, concave wall toward the platter",
)
P.extra["regular_layout"] = dict(
    pads="L of five: x 17.46, 42.77, 68.0 and y 22.04, 47.0, 71.95",
    keys_line_deg=R_(44.3, "the three keys lie on a line that falls to the right", 0.5),
    note="the drawing of the maker shows equal pitch in x and y; the photos give 25.3 and 25.0",
)
P.extra["light_states"] = dict(
    modes=dict(hot_cue="red", loop_roll="green", auto_loop="amber"),
    src="MODES+PRG2",
    one_key="only the key of the chosen mode is lit",
    start="first unit flashes red, second green (PRG2)",
    off=OFF,
    note="the maker pictures show the pads brightest in the middle, with a duller edge; two brightness levels per colour chip and flashing are possible (PRG2)",
)

# ==== checks, gaps, brief ================================================================================================================
P.check("Depth of the measured outline against its width of 90 (published: both sides 90)", DM, 90, "GREENTOE", 2)
P.check("Height of case with feet against the published 0.5 inch (13 mm)", CASE_H + FT, 13, "GREENTOE", 5)
P.check("Height with pads, without feet, against the review", CASE_H + PAD_H, 15, "BONEDO", 3)
P.check("Depth in the drawing of the underside, scaled on the concave wall", 88.7, DM, "M3", 1)
P.check("Number of pads", 5, 5, "M5", 0)
P.check("Number of mode keys", 3, 3, "M5", 0)
P.gaps = [
    "Scale: the only published size is 90 x 13 mm (3.5 x 0.5 inch, rounded by the maker). All plan sizes hang on the 90 mm; if the real width were 89.5, everything would shrink by 0.6 percent.",
    "Right side and rear: no picture straight on (views right and rear). The concave wall and the short right wall show at an angle on H_REAR, H_FR and KORN1: both are plain.",
    "Feet: how far they stand out (1.0 mm) differs from 0.6 to 1.3 between three pictures.",
    "Adapter: sizes come from photos at an angle, good to 0.5 mm. Its side toward the case was not found on any picture, so the pin or edge that goes into the second hole of the plate is not known. That the ring is loose rubber is an estimate.",
    "Drawing of the underside: its points lie on a raster of about 0.63 mm, so single places are good to 0.35 mm.",
    "Cables: lengths are estimates (1.5 m), the height of both right-angled plugs too. The metal of the micro plug is seen at an angle only.",
    "Putty: one stack is seen in the bag; number and thickness are estimates.",
    "Inside: one photo of 460 px shows the opened unit. Board, rubber sheet, wall thickness, screw posts and thread are drawn after it as estimates.",
    "Lower edge rounding of the case (0.5 mm) stands in the sizes, the test build leaves it sharp.",
    "Materials are read from pictures. Travel and force of the pads were not found.",
    "Print sizes: the word on the front wall is about 7 percent smaller on the maker pictures than on three real units; the real units were used.",
    "eBay, Reverb and several shops turn the tool away: only links were kept.",
]
P.brief = dict(
    summary="Small black controller, 90 x 88.7 mm in plan and 14.7 mm high with its pads, on three rubber feet. Seen from above it is a right angle with a concave long side that follows the platter of a turntable. Five milk-white round pads of 21.25 mm stand in an L and carry one to five black dots like a die; three round keys of 10.15 mm lie on the slanted line between them and the concave wall. A 3.3 mm bevel of 19 degrees runs round the whole top. Left wall: micro-USB, jack, lock slot. Below: a round adapter that goes into the 45 hole. Two equal units make the set.",
    start_from="No sister unit has this shape. Pads and keys are plain turned bodies.",
    new_shapes=[
        "Case outline with a concave wall and five different corner radii.",
        "Constant bevel round a curved outline.",
        "Bottom plate with an upright tongue that is part of the left wall.",
        "Adapter with two levels, ramp, ring and a screw off the middle.",
        "Right-angled plugs of both cables.",
    ],
    build_order=[
        "outline, then case_top with bevel and holes",
        "pad once, five times placed; mode key once, three times",
        "bottom_plate, feet, screws, label",
        "sockets in the left wall",
        "print",
        "adapter as a loose piece below",
        "copy the whole unit for the second one",
        "cables and putty for the picture of the set",
    ],
    look_closely=[
        "The bevel must keep its width along the concave wall and round the tips.",
        "The pads stand 2.25 mm proud, with a soft edge and a thin black gap.",
        "Unlit pads are nearly white and slightly see-through; lit ones glow over the whole face.",
        "The lower part of the left wall is a separate piece: a fine seam joins the three openings.",
    ],
)
P.play = [
    "Pads 1 to 5: cue points, loop rolls or loops, depending on the mode; a pad without a function stays dark.",
    "Three mode keys: Hot Cue, Loop Roll, Auto Loop; the key and the pads in use light in the colour of the mode (red, green, amber).",
    "Hold a mode key: second set of functions (delete cue, user mode 1, user mode 2).",
    "Two units: one per deck; the unit with the USB cable is the left one.",
    "No other control; the adapter only holds the unit in the turntable.",
]
NOTE_ = "same solution for all views; 15 dots"
for k in ("KORN1", "H_TOP", "H_SET", "H_ONE", "H_FRONT", "H_FR", "H_REAR", "H_LEFT", "KORN2", "B_FRONT"):
    P.camera_file(k, f"work/cam-{k}.json", note=NOTE_)
P.camera_file("GREEN", "work/cam-GREEN.json", note="straight from above")
for k in ("H_BOT", "B_BOT", "AF_BOT"):
    P.camera_file(k, f"work/cam-{k}.json", note="from below; marks read by eye")
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("GREEN", "work/flat.json", note="maker picture straight from above, laid on the outline")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
