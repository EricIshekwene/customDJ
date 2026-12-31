"""DJ-Tech / Thud Rumble TRX, 2 channel scratch mixer (2016).
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private folder raw/dj-tech-thud-rumble-trx)
No drawing and no manual is online. Every size comes from nine large photos of one review unit: their cameras were solved together
(work/ba5.py, work/rear.py), the faces laid flat (work/flats.py) and heights taken from two or three pictures at once (work/ft.py).
The scale is the published width of 250 mm. x from the left edge, y from the rear edge toward the player, z above the desk."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "dj-tech-thud-rumble-trx"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
R2 = lambda v: round(float(v), 3) + 0.0
U = lambda u: R2(250 - u)  # rear readings were taken from behind, from the left

# ---- sources ---------------------------------------------------------------------------------------------------------------
BON = "https://www.bonedo.de/artikel/dj-tech-trx-thud-rumble-test"
P.source("TEST", url=BON, title="bonedo test of the TRX: size, weight, features", kind="page")
P.source(
    "SHOP", url=json.load(open(f"{RAW}/work/urls.json"))["bax"], title="Bax Music shop page: features, packed size", kind="page"
)
P.source(
    "RCACAD",
    url=json.load(open(f"{RAW}/work/urls.json"))["ranecad"],
    title="RANE TTM57mkII manual p.8, maker CAD: outside of an RCA socket (same standard part)",
    kind="page",
)
for k, f, t, tol in (
    ("TOP", "bonedo_02", "Test unit: whole top from the front, 3536 px, solved camera", 0.3),
    ("ANGLE", "bonedo_04", "Test unit: from the front left, 3920 px, solved camera", 0.5),
    ("BOX", "bonedo_16", "Test unit with the box contents, 4065 px, solved camera", 0.3),
    ("REAR", "bonedo_14", "Test unit: rear wall straight on, 4152 px, solved camera", 0.3),
    ("K6", "bonedo_06", "Test unit: knobs, headphone slider, ant sign close up, solved camera", 0.3),
    ("K8", "bonedo_08", "Test unit: AUX slider and knobs close up", 0.5),
    ("K9", "bonedo_09", "Test unit: small sliders and buttons close up, solved camera", 0.3),
    ("K10", "bonedo_10", "Test unit: crossfader, channel fader, sticker close up, solved camera", 0.3),
    ("F12", "bonedo_12", "Test unit: front wall close up", 0.4),
    ("CAPS", "bonedo_17", "The 17 spare fader caps of the box", 0.7),
    ("WHITE", "diagonal_1", "Shop photo of the white version from the front right: right end, front, top", 1.0),
    ("BLACK", "1497274827IMG_6306", "Shop photo of the black version", 1.0),
    ("EARLY", "DSC_7076s-1", "Early version from the rear (DJ TechTools)", 1.0),
    ("EARLYF", "audiofanzine", "Early version with round curve knobs at the front", 1.0),
    ("EARLYT", "DIF-1M-Thudrumble", "Early version from above, right half of the picture", 1.0),
    ("CITY", "djcity_trx-feat", "White version from the front", 1.0),
    ("PROTO", "digitaldjtips", "Prototype, launch news", 1.0),
):
    P.source(k, next(q["file"] for q in P.saved if f in q["file"]), title=t, tag="photo", tol=tol)
top = lambda v, w="", tol=0.3: photo(v, "TOP", w, tol)
ang = lambda v, w="", tol=0.5: photo(v, "ANGLE", w, tol)
rear = lambda v, w="", tol=0.3: photo(v, "REAR", w, tol)
front = lambda v, w="", tol=0.3: photo(v, "BOX", w, tol)

# ---- height over the desk ------------------------------------------------------------------------------------------------
# All pictures were read with the printed face at 83.6. The desk then came out too high: the rear screw heads stand about 10 mm behind
# the wall, so their feet are 1.15 lower than they look on the plane of the wall (foot 3.4), and the front pictures give 3.3. Everything
# is therefore lifted by DZ here, in one place; sizes and places among the parts do not change.
DZ = 0.9


def lifted(v):
    return Num(R2(float(v) + DZ), v.c, v.src, v.tol, v.how) if isinstance(v, Num) else R2(v + DZ)


_put, _place, _print, _text, _brand = P.put, P.place, P.print, P.text, P.brand
wall = lambda k: k.get("face") in ("rear", "front")


def put(part, id, at, *a, **k):
    if wall(k):
        at = (at[0], lifted(at[1]))
        if isinstance(k.get("slot"), dict):
            k["slot"] = dict(k["slot"], y=lifted(k["slot"]["y"]))
    return _put(part, id, at, *a, **k)


def place(part, id, x, y, z=0.0, **k):
    return _place(part, id, x, y, lifted(z) if wall(k) else z, **k)


lift = lambda q: [q[0], R2(q[1] + DZ), q[2], R2(q[3] + DZ)]


def print_(kind, rect, src, **k):
    if wall(k):
        rect = lift(rect)
        if k.get("points"):
            k["points"] = [[a, R2(b + DZ)] for a, b in k["points"]]
    return _print(kind, rect, src, **k)


def text(t, at, src, **k):
    return _text(t, lift(at) if wall(k) else at, src, **k)


def brand(rect, src, what, **k):
    return _brand(lift(rect) if wall(k) else rect, src, what, **k)


P.put, P.place, P.print, P.text, P.brand = put, place, print_, text, brand

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D, H, FOOT = (
    tp(250.0, "TEST", "stated size, sets the scale of all pictures"),
    top(340.0, "top plate, front to rear edge; free solutions gave 339.1 to 340.5", 1.5),
    rear(84.5, "desk to the printed face: 81.2 from the underside of the case to the face, and the foot", 0.7),
    rear(3.3, "underside of the case: 3.4 from the rear screw heads, 3.3 from the front pictures", 0.6),
)
CX, CY = 125.0, 170.0
BX = 124.5  # middle of the case: both sides on REAR stand 0.5 further left than the middle of the plate
WR, WF = 2.0, 338.0
P.identity = dict(
    brand="DJ-Tech",
    model="Thud Rumble TRX",
    maker="DJ-Tech with Thud Rumble (DJ QBert)",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=tp(2016, "TEST", "test of the unit; year as listed"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel scratch mixer"; never as the maker\'s product.',
    colours=["black", "white"],
    editions=[
        'This packet: the black version that was sold and tested by bonedo: three curve sliders in the front wall, black knobs, sticker "Made in China by DJ Tech" on the rear.',
        "White version (Bax, DJcity): same shapes, white metal, white fader caps and buttons, grey knobs, dark printing.",
        "Early version (DJ TechTools, Audiofanzine, DJWORX pictures): three round curve knobs in the front wall, grey knobs, other printing on the rear with approval marks.",
        "The TR-1S of 2013 with the same ant is a different mixer.",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(1.0, "upright corners of the top plate", 0.5),
    wall_y=dict(rear=WR, front=WF),
    published=dict(
        width_mm=tp(250, "TEST"),
        depth_mm=tp(353, "TEST", "with sockets and nose of the headphone jack"),
        height_mm=tp(103, "TEST", "with fader caps"),
        weight_kg=tp(4.5, "TEST"),
    ),
    measured=dict(
        case_width_mm=rear(246.4, "body under the plate", 0.8),
        case_depth_mm=top(336.0, "body under the plate", 1.5),
        case_top_above_desk_mm=rear(82.5, "underside of the top plate"),
        overall_height_mm=ang(102.3, "top of the AUX and MASTER caps", 0.9),
        overall_depth_mm=top(349.1, "RCA fronts to headphone nose, without the ground post", 1.8),
        overall_depth_with_ground_post_mm=rear(361, "the ground post stands out furthest", 4),
        overhang=dict(
            left=rear(1.3, "", 0.5),
            right=rear(2.3, "", 0.5),
            rear=ang(2.0, "read between 0.6 and 2.1", 0.8),
            front=top(2.0, "", 0.6),
            note="the top plate stands out over the body all round",
        ),
    ),
    feet=dict(count=4, dia_mm=4.4, centres_mm=None, note="no rubber feet on any picture: the unit stands on low screw heads"),
    engine=dict(
        body_color="#202021",
        face_color="#202021",
        top_color="#242425",
        legend_color="#f1f1f1",
        top_roughness=0.62,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="steel sheet, painted",
        finish="matt, fine even grain, scratch resistant (test)",
        color="#242425",
        src="K10",
    ),
    dict(part="case", material="steel sheet, painted", finish="matt, smoother than the top", color="#202021", src="F12"),
    dict(part="printing", material="print", finish="white, sharp, a little bright", color="#f1f1f1", src="K9"),
    dict(part="knobs", material="plastic with rubber skin", finish="matt rubber, picks up dust", color="#1b1b1c", src="K8"),
    dict(part="fader caps", material="ABS", finish="fine satin grain", color="#17181a", src="K10"),
]
P.specs = dict(
    power="100 to 240 V AC, 50/60 Hz, 22 W, fuse T315mAL 250 V (printed on the rear)",
    weight_kg=4.5,
    faders="three Mini Innofaders: two channel faders and the crossfader (test, shop page and the sticker on the panel)",
    filter="high / low pass slider on each channel",
    meter="two columns of six lights, one key swaps channel and master level",
)
P.io = [
    dict(panel="rear", what="MASTER, XLR male", count=2),
    dict(panel="rear", what="BOOTH, 1/4 in", count=2),
    dict(panel="rear", what="AUX OUT, RCA", count=2),
    dict(panel="rear", what="DIRECT OUT, RCA", count=4),
    dict(panel="rear", what="AUX IN, RCA", count=2),
    dict(panel="rear", what="MIC/LINE, XLR and 1/4 in combination socket", count=1),
    dict(panel="rear", what="PH/LN 1 and 2, RCA", count=4),
    dict(panel="rear", what="DVS send and return for CH1 and CH2, RCA", count=8),
    dict(panel="rear", what="phono ground post", count=1),
    dict(panel="rear", what="slide switches MIC / LINE, PH1 / LN1, PH2 / LN2", count=3),
    dict(panel="rear", what="power switch, power inlet with fuse drawer", count=2),
    dict(panel="front", what="HEADPHONES 3.5 mm", count=1),
    dict(panel="front", what="HEADPHONES 1/4 in", count=1),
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


def cuthex(flats, corners, turn=0):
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
CROSS = lambda s, w, z, h: [
    dict(box=[s, w, h], at=[0, 0, R2(z - h)], cut=True),
    dict(box=[w, s, h], at=[0, 0, R2(z - h)], cut=True),
]
SW = 2.9  # width of every slot
VS = dict(
    aux=(39.95, 46.2, 103.3),
    master=(209.85, 46.2, 103.3),
    phones=(124.8, 92.0, 149.05),
    ch1=(80.0, 219.4, 276.5),
    ch2=(169.8, 219.4, 276.6),
    lp1=(39.95, 157.0, 185.0),
    lp2=(210.0, 157.0, 185.1),
)
HS = dict(pan1=(171.5, 66.0, 94.0), cue=(171.8, 110.9, 138.9), pan2=(171.8, 155.9, 183.9), xf=(302.9, 96.75, 153.4))
KN = dict(
    trim1=(80.0, 74.7, 252),
    hi1=(80.3, 98.6, 2),
    mid1=(80.4, 122.9, 2),
    low1=(80.7, 147.0, 2),
    trim2=(169.8, 74.7, 28),
    hi2=(169.8, 98.9, 2),
    mid2=(169.6, 123.2, 3),
    low2=(169.4, 147.1, 0),
    mic=(40.3, 122.1, 4),
    booth=(210.2, 122.2, 7),
)
BT = dict(
    filter1=(40.1, 197.3),
    rev1=(80.1, 197.9),
    revx=(124.8, 198.1),
    rev2=(169.7, 198.1),
    filter2=(209.9, 197.7),
    level=(124.8, 217.9),
    cue=(125.0, 71.9),
)
LX, LY = (116.8, 132.85), (235.9, 243.8, 251.75, 259.65, 267.6, 275.5)
TG = dict(ch1=(80.0, 53.05), ch2=(169.9, 53.0))
ANT = (37.8, 42.55, 47.3)
HOLES = (
    [rrect(x - SW / 2, a, x + SW / 2, b, SW / 2 - 0.01, 7) for x, a, b in VS.values()]
    + [rrect(a, y - SW / 2, b, y + SW / 2, SW / 2 - 0.01, 7) for y, a, b in HS.values()]
    + [circle(x, y, 9.6, 36) for x, y in BT.values()]
    + [circle(x, y, 7.2, 24) for x, y, r in KN.values()]
    + [rrect(x - 0.975, y - 2.35, x + 0.975, y + 2.35, 0.96, 6) for x in LX for y in LY]
    + [rrect(x - 5.25, y - 3.15, x + 5.25, y + 3.15, 3.14, 9) for x, y in TG.values()]
    + [circle(125.25, ANT[1], 3.2, 24)]
)

# ---- case ------------------------------------------------------------------------------------------------------------------
hw, hd, ch, r = 123.2, 168.0, 79.2, 2.7
OUTL = [[-hw, ch], [hw, ch]] + arc(hw - r, r, r, 0, -90, 5) + arc(-hw + r, r, r, 270, 180, 5)


def wallhole(x, z, dia, y):
    return dict(cyl=[dia, 5], at=[R2(x - BX), R2(y), R2(z - 2.4)], axis=[0, 1, 0], cut=True)


FS = dict(ch1=(54.85, 40.96, 68.72), xf=(99.8, 85.87, 113.71), ch2=(144.7, 130.83, 158.62))
FZ = 39.45


def bar(x0, x1, z, h, y, d=5):
    return [dict(box=[R2(x1 - x0 - h), d, h], at=[R2((x0 + x1) / 2 - BX), y, R2(z - h / 2 - 2.4)], cut=True)] + [
        dict(cyl=[h, d], at=[R2(x - BX), R2(y - d / 2), R2(z - 2.4)], axis=[0, 1, 0], cut=True) for x in (x0 + h / 2, x1 - h / 2)
    ]


P.part(
    "chassis",
    "Case: folded steel box, front, rear and both ends",
    "chassis",
    dict(
        w=rear(246.4, "both sides of the rear wall; 246.0 on TOP", 0.8),
        d=top(336.0, "body", 1.5),
        h=rear(79.2, "from its underside to the top plate", 0.5),
    ),
    dims=dict(
        sheet=est(1.2, "usual sheet for such a case; no cut edge is seen", 0.4),
        upright_corner_r=ang(3.0, "the four upright corners", 0.5),
        lower_side_r=rear(2.7, "folds along both lower sides", 0.4),
        wall_hole_xlr=rear(24.0, "two", 0.4),
        wall_hole_combo=rear(22.0, "hidden by its ring", 2.0),
        wall_hole_rca=rear(12.1, "open holes in the light fields, the black socket body fills them", 0.3),
        front_slot_w=front(27.8, "three slots, round ends"),
        front_slot_h=front(2.75),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        base="underside, 3.3 above the desk; x and y from the middle of the unit",
        solids=[
            dict(pts=OUTL, d=336, within=dict(box=[246.4, 336, 90], r=3.0)),
            dict(box=[244.0, 333.6, 90], r=1.8, at=[0, 0, 1.2], cut=True),
            dict(box=[243.4, 333.4, 0.3], at=[0, 0, 1.2], colour="#060607"),
        ]
        + [q for x, a, b in FS.values() for q in bar(a, b, FZ, 2.75, 167.4)]
        + [
            wallhole(163.4, 19.4, 23.0, -170),
            wallhole(134.7, 19.3, 23.0, -170),
            wallhole(144.0, 50.2, 20.0, -170),
            dict(box=[25.0, 6, 29.0], at=[R2(220.6 - BX), -168, R2(10.6 - 2.4)], cut=True),
            dict(box=[17.6, 6, 12.0], at=[R2(220.3 - BX), -168, R2(51.2 - 2.4)], cut=True),
        ],
    ),
    material="steel sheet, painted",
    colour="#202021",
    finish="matt black paint, very fine",
    detail=[
        "Plain box: no vents, no screws and no openings in the front and in both ends.",
        "The upright corners and the lower side edges are round; the top edge is hidden under the overhanging plate.",
        "The three slots of the front wall have slightly round edges.",
    ],
    refs=[
        ("REAR", "rear wall, side folds, lower edge"),
        ("F12", "front wall and left front corner"),
        ("ANGLE", "left end and front"),
        ("BOX", "front"),
        ("WHITE", "right end of the white version: plain"),
        ("BLACK", "the same view in black"),
    ],
    build=[
        "Box 246.4 x 336 with round upright corners (3.0) and round lower side edges (2.7), open at the top.",
        "Three slots with round ends in the front wall, holes for the sockets in the rear wall.",
        "Paint matt black.",
    ],
    unknown=["how the sheets are joined", "inside"],
)
P.place("chassis", "chassis", BX, CY, FOOT)
P.part(
    "base_plate",
    "Bottom plate",
    "plate",
    dict(
        w=rear(242.4, "its ends stand about 2 mm inside the case sides", 0.8),
        d=top(334.0, "as far as it is seen at the front and rear edge", 2.5),
        h=rear(1.2, "", 0.3),
    ),
    dims=dict(end_chamfer=rear(0.8, "both ends slope", 0.4)),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.8,
        base="underside, 2.1 above the desk",
        solids=[dict(pts=[[-120.4, 0], [120.4, 0], [121.2, 1.2], [-121.2, 1.2]], d=334)],
    ),
    material="steel sheet, painted",
    colour="#1b1b1c",
    finish="matt black",
    detail=["A separate plate closes the case from below; from the front and the rear it is a thin dark step under the case."],
    refs=[("REAR", "its rear edge over the whole width"), ("BOX", "its front edge"), ("F12", "step along the lower front edge")],
    build=["Flat plate, both ends sloped."],
    unknown=["openings, labels and all screws in the underside"],
)
P.place("base_plate", "base_plate", BX, CY, rear(2.1, "its underside", 0.6))
P.part(
    "top_cover",
    "Top plate, carries all controls and the printing",
    "plate",
    dict(w=W, d=D, h=rear(2.0, "its edge on the rear picture", 0.3)),
    dims=dict(
        corner_r=top(1.0, "upright corners", 0.5),
        edge_r=ang(0.5, "upper edge slightly round", 0.3),
        slot_w=top(2.9, "every slot, round ends", 0.2),
        slot_edge_r=photo(0.6, "K10", "the slot edges are rounded over", 0.3),
        button_hole=photo(9.6, "K9", "seven round holes", 0.3),
        light_window=[top(1.95), top(4.7)],
        toggle_hole=[top(10.5), top(6.3)],
        light_hole=top(3.2, "one small round hole in the ant sign, for the red light", 0.3),
        pot_hole=est(7.2, "hidden under the knobs", 1.0),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="photo",
        src="TOP",
        tol=0.4,
        base="underside, 82.5 above the desk; x and y from the middle",
        xy=rel(rrect(0, 0, 250, 340, 1.0), CX, CY),
        holes=[rel(q, CX, CY) for q in HOLES],
    ),
    material="steel sheet, painted",
    colour="#242425",
    finish="matt black, fine grain, scratch resistant",
    detail=[
        "One plate without any visible screw; it stands out about 2 mm over the case (1.3 left, 2.3 right, 2 front and rear).",
        "The faders sit under it: they cannot be changed from the front (test).",
        "All edges of the slots are softly rounded.",
    ],
    refs=[
        ("TOP", "whole plate"),
        ("ANGLE", "whole plate from the left"),
        ("BOX", "whole plate, third picture"),
        ("K10", "grain, slot edges"),
        ("REAR", "edge and overhang"),
    ],
    build=[
        "Rectangle 250 x 340 x 2 with small corner radius.",
        "Cut the slots, round holes, light windows and lever holes.",
        "Print white words.",
    ],
    unknown=["how it is fixed to the case"],
)
P.place("top_cover", "top_cover", CX, CY, rear(82.5, "its underside", 0.7))
P.part(
    "base_screw",
    "Low screw head under the unit",
    "foot",
    dict(dia=rear(4.4, "head", 0.5), h=rear(2.1, "desk to the bottom plate", 0.6)),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="REAR",
        tol=0.4,
        base="the desk",
        rz=[[0, 0], [1.2, 0.05], [1.8, 0.4], [2.1, 0.9], [2.2, 1.5], [2.2, 2.1], [0, 2.1]],
    ),
    material="steel",
    colour="#8d8d8a",
    finish="bright metal",
    detail=[
        "The unit has no rubber feet on any picture; it stands on screw heads.",
        "On the picture the two middle ones reach about 1 mm lower than the outer two: the bottom hangs a little in the middle.",
    ],
    refs=[("REAR", "four of them in a row along the rear edge"), ("BLACK", "no feet seen from the front right")],
    build=["Flat round screw head."],
    unknown=["the screws in the front half; the same row is drawn there"],
)
for i, x in enumerate((240.5, 171.0, 78.3, 9.3)):
    P.place(
        "base_screw",
        f"base_screw_r{i + 1}",
        rear(x, "moved out for their depth behind the wall", 1.5),
        est(12.0, "they stand close to the rear edge, distance not measured", 6),
        0,
    )
    P.place(
        "base_screw", f"base_screw_f{i + 1}", est(x, "as at the rear", 5), est(328.0, "mirror of the rear row, not seen", 10), 0
    )

# ---- top: knobs, buttons, levers, lights -----------------------------------------------------------------------------------
KW = "#f2f2f2"


def flute(z, dia, depth, n=12, k=5):
    q = []
    for i in range(n * 12):
        a = i * 360 / (n * 12)
        f = ((a - 0) % 30 - 15) / 15
        q.append((a, dia / 2 - depth * max(0, (abs(f) - 0.62) / 0.38) ** 0.8))
    return [[R2(rr * math.sin(math.radians(a))), R2(-rr * math.cos(math.radians(a)))] for a, rr in q]


KL = [(1.9, 12.6), (5.2, 12.25), (8.5, 11.85), (11.8, 11.5)]
P.part(
    "knob",
    "Rotary knob, rubber grip, white line, 12 flutes",
    "knob",
    dict(
        dia=photo(14.8, "K6", "ring at the foot", 0.3),
        h=photo(15.8, "K6", "flat top above the panel; ten knobs read 15.4 to 16.4", 0.4),
    ),
    dims=dict(
        top_dia=photo(11.2, "K6", "flat top", 0.3),
        body_dia_foot=photo(12.75, "K6", "just above the ring", 0.3),
        ring_h=photo(2.2, "K6", "round ring at the foot", 0.4),
        underside=est(0.3, "a thin dark gap under the ring", 0.3),
        flutes=photo(12, "K6", "one groove every 30 degrees, counted on the unrolled side", 0),
        flute_depth=photo(0.45, "K6", "shallow, flat bottom", 0.2),
        flute_w=photo(1.1, "K6", "", 0.4),
        pointer_l=top(6.8, "white bar on the top, from the edge almost to the axis", 0.3),
        pointer_w=top(1.9, "white bar on the top", 0.2),
        side_line_w=photo(0.8, "K8", "the white line runs on down the side to the ring", 0.3),
        opening_dia=est(7.2, "hidden under the knob", 1.0),
    ),
    look=dict(
        type="knob",
        style="fluted rubber cone with a ring at the foot and a white line",
        cap_color="#1d1d1e",
        body_color="#1b1b1c",
        line_color=KW,
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="K6",
        tol=0.4,
        base="printed face; the line points to the rear at rotation 0",
        solids=[
            dict(rz=[[0, 0.3], [7.0, 0.3], [7.3, 0.6], [7.4, 1.1], [7.25, 1.7], [6.95, 2.15], [6.6, 2.35], [6.3, 2.2], [0, 2.2]])
        ]
        + [dict(xy=flute(z, d, 0.45), h=3.45, at=[0, 0, z]) for z, d in KL]
        + [
            dict(rz=[[0, 15.2], [5.55, 15.2], [5.6, 15.55], [5.4, 15.8], [0, 15.8]]),
            dict(box=[1.9, 6.6, 0.22], r=0.5, at=[0, -2.45, 15.66], colour=KW),
            dict(pts=[[-6.45, 2.4], [-6.05, 2.4], [-5.35, 15.7], [-5.75, 15.7]], d=0.8, turn=90, colour=KW),
        ],
    ),
    material="plastic with a rubber skin",
    colour="#1b1b1c",
    finish="matt rubber; the white line is smooth",
    detail=[
        "A cone, 12.75 at the foot and 11.2 on top, with twelve shallow flat grooves; the edge of the top follows them in soft waves.",
        "A thick round ring runs round the foot.",
        "The white line lies on the top from near the axis to the edge and goes on as a thin line down the side in one of the grooves.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual for such a pot; there is no scale on the panel", 20)),
    mount="push fit on the pot shaft",
    refs=[
        ("K8", "four of them close up"),
        ("K6", "from the other side"),
        ("K9", "LOW knob from above"),
        ("TOP", "all ten from the front"),
        ("ANGLE", "all ten from the left"),
    ],
    build=[
        "Turn the ring and the cone.",
        "Cut twelve grooves, one every 30 degrees.",
        "Lay the white bar on the top and the thin line down the side.",
    ],
    unknown=["shaft and inside"],
)
KT = dict(
    trim1=("channel 1", "Trim, channel 1", "TRIM"),
    hi1=("channel 1", "High, channel 1", "HI"),
    mid1=("channel 1", "Mid, channel 1", "MID"),
    low1=("channel 1", "Low, channel 1", "LOW"),
    trim2=("channel 2", "Trim, channel 2", "TRIM"),
    hi2=("channel 2", "High, channel 2", "HI"),
    mid2=("channel 2", "Mid, channel 2", "MID"),
    low2=("channel 2", "Low, channel 2", "LOW"),
    mic=("mic", "Mic / line level", "MIC/LINE"),
    booth=("master", "Booth / aux level", "BOOTH / AUX"),
)
for k, (x, y, a) in KN.items():
    s, n, l = KT[k]
    P.put(
        "knob",
        f'{s.replace(" ", "")}.{k.rstrip("12")}',
        (top(x, "middle, from three pictures"), top(y, "middle, from three pictures", 0.5)),
        s,
        n,
        label=l,
        photo_angle_deg=a,
    )
P.part(
    "button",
    "Round button",
    "button",
    dict(dia=photo(8.8, "K9", "", 0.3), h=photo(3.5, "K9", "top above the panel; the MASTER / CUE one reads 2.9", 0.5)),
    dims=dict(opening_dia=photo(9.6, "K9", "hole in the panel", 0.3), top_edge_r=photo(0.4, "K9", "polished round edge", 0.2)),
    look=dict(type="button", style="round, glossy flat top"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="K9",
        tol=0.4,
        base="printed face",
        rz=[[0, -5], [4.45, -5], [4.4, 3.0], [4.3, 3.3], [4.05, 3.5], [0, 3.5]],
    ),
    material="plastic",
    colour="#151516",
    finish="glossy flat top, satin side",
    detail=[
        "A plain black cylinder in a hole that is 0.8 mm wider: a dark ring shows round its foot.",
        "The top shines; there is no light in it on any picture.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual for a latching push switch; not described", 0.7)),
    refs=[("K9", "four of them close up"), ("K6", "MASTER / CUE button"), ("K10", "three of them"), ("TOP", "all seven")],
    build=["Turn the cylinder, round the upper edge."],
    unknown=["whether it stays down when pressed"],
)
for k, id, s, n, l in (
    ("filter1", "channel1.filter_reverse", "channel 1", "Filter reverse, channel 1", "FILTER REVERSE"),
    ("rev1", "channel1.reverse", "channel 1", "Channel 1 fader reverse", "CH 1 REVERSE"),
    ("revx", "crossfader.reverse", "crossfader", "Crossfader reverse", "XFADER REVERSE"),
    ("rev2", "channel2.reverse", "channel 2", "Channel 2 fader reverse", "CH 2 REVERSE"),
    ("filter2", "channel2.filter_reverse", "channel 2", "Filter reverse, channel 2", "FILTER REVERSE"),
    ("level", "meter.master_level", "meter", "Meter shows master level", "MASTER LEVEL"),
    ("cue", "phones.master_cue", "phones", "Headphones: master or cue", "MASTER / CUE"),
):
    P.put("button", id, (top(BT[k][0], "middle", 0.4), top(BT[k][1], "middle", 0.5)), s, n, label=l)
P.part(
    "toggle",
    "Round metal switch lever",
    "lever",
    dict(dia=top(5.3, "lever", 0.3), h=ang(3.7, "flat end above the panel", 0.5)),
    dims=dict(opening_w=top(10.5, "hole with round ends"), opening_d=top(6.3, "hole with round ends")),
    look=dict(type="toggle", style="short bright cylinder in an oval hole"),
    profile=dict(
        kind="solids",
        c="photo",
        src="K6",
        tol=0.4,
        base="printed face; drawn in its left position",
        solids=[
            dict(cyl=[5.3, 9.7], at=[-2.05, -0.5, -6], bevel=0.35, metal=True),
            dict(box=[13, 9, 0.4], at=[0, 0, -7], colour="#0a0a0b"),
        ],
    ),
    material="nickel-plated brass",
    colour="#c9c9c6",
    finish="polished side, finely turned flat end",
    detail=[
        "A short bright metal cylinder that slides left and right in an oval hole; on the pictures it stands left at PH/LINE.",
        "Brown circuit board can be seen deep in the hole.",
    ],
    motion=dict(kind="slide", axis="left and right", travel_mm=est(4.3, "the free length of the hole", 0.8), positions=2),
    refs=[("K6", "both levers"), ("K8", "lever of channel 1"), ("TOP", "both from the front"), ("ANGLE", "both from the left")],
    build=["Bright cylinder 5.3 with a small bevel.", "Dark hole with round ends."],
    unknown=["whether it tilts a little when it moves"],
)
for k, x, y, n in (("1", *TG["ch1"], "channel 1"), ("2", *TG["ch2"], "channel 2")):
    P.put(
        "toggle",
        f"channel{k}.input",
        (top(x, "middle of the hole"), top(y, "middle of the hole")),
        n,
        f"Input: phono / line or DVS, {n}",
        label="PH/LINE  DVS",
        type="switch",
    )
P.part(
    "meter_window",
    "Level light: milky window with round ends",
    "lens",
    dict(w=top(1.95, "opening", 0.2), d=top(4.7, "opening", 0.25), h=est(0.2, "it lies below the surface", 0.2)),
    dims=dict(
        opening_w=top(1.95, "window", 0.2),
        opening_d=top(4.7, "window", 0.25),
        below_surface=photo(0.8, "K10", "the window lies sunk in its opening", 0.4),
        pitch=top(7.92, "from light to light", 0.1),
    ),
    look=dict(type="led", style="milky bar with round ends, sunk"),
    profile=dict(
        kind="solids",
        c="photo",
        src="K10",
        tol=0.4,
        base="printed face",
        solids=[dict(xy=rrect(-0.96, -2.34, 0.96, 2.34, 0.95, 6), h=1.4, at=[0, 0, -2.2])],
    ),
    light=dict(colour="green, yellow, red", note="the test calls it a six-segment traffic light meter"),
    material="milky plastic",
    colour="#aeb6bc",
    finish="satin, pale grey when off",
    refs=[("K10", "all twelve close up"), ("TOP", "all twelve"), ("ANGLE", "from the left: they lie sunk")],
    build=["Short bar with round ends, 0.8 mm under the surface."],
    unknown=["how many lights are green, yellow and red"],
)
for c, (x, id, n) in enumerate(zip(LX, ("meter.left", "meter.right"), ("Level meter, left", "Level meter, right"))):
    made = []
    for i, y in enumerate(LY):
        P.place("meter_window", f"{id}.light_{i + 1}", top(x), top(y), H, face="top")
        made.append(f"{id}.light_{i + 1}")
    P.control_of(
        made,
        id,
        (top(x), top(255.7)),
        "meter",
        n,
        "led_meter",
        w=1.95,
        d=44.3,
        h=0.1,
        inside=True,
        leds=dict(
            count=6,
            pitch=7.92,
            y0=235.9,
            columns=[x],
            w=1.95,
            h=4.7,
            colors=["#ff2a1f", "#ffc02b", "#ffc02b", "#3ddc3a", "#3ddc3a", "#3ddc3a"],
            shape="bar",
            note='only "traffic light" is stated: one red, two yellow, three green is an estimate',
        ),
    )
P.part(
    "red_led",
    "Small red light in the ant sign",
    "led",
    dict(dia=photo(3.0, "K6", "dome", 0.3), h=photo(0.8, "K6", "top of the dome", 0.5)),
    dims=dict(opening_dia=top(3.2, "round hole", 0.3)),
    look=dict(type="led", color="#8e1216"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="K6",
        tol=0.4,
        base="printed face",
        rz=[[0, -4], [1.5, -4], [1.5, -0.7], [1.3, 0], [0.8, 0.55], [0, 0.8]],
    ),
    light=dict(colour="#ff1f1f", where="whole dome", note="seen off"),
    material="clear red plastic",
    colour="#8e1216",
    finish="glossy",
    refs=[("K6", "close up"), ("K8", "close up"), ("TOP", "middle of the ant")],
    build=["Red dome in the middle hole; the two round spots before and behind it are bare panel without print, not holes."],
    unknown=["colour and brightness when lit"],
)
P.place("red_led", "power_light", top(125.25), top(ANT[1]), H, face="top")


# ---- top: sliders ----------------------------------------------------------------------------------------------------------
def big(z0, z1):
    h = z1 - z0
    WI = [[-10.2, z0], [10.2, z0], [9.95, z1 - 0.5], [9.7, z1], [-9.7, z1], [-9.95, z1 - 0.5]]
    NA = (
        [[-4.85, z0], [4.85, z0], [2.75, z1 - 1.0]]
        + arc(1.75, z1 - 1.0, 1.0, 10, 90, 4)
        + arc(-1.75, z1 - 1.0, 1.0, 90, 170, 4)
        + [[-2.75, z1 - 1.0]]
    )
    return [
        dict(pts=[[R2(a), R2(b)] for a, b in WI], d=12, within=dict(pts=[[R2(a), R2(b)] for a, b in NA], d=24, turn=90)),
        dict(box=[24, 0.45, 0.6], at=[0, 0, R2(z1 - 0.6)], cut=True),
    ] + [dict(box=[0.45, 0.9, h + 2], at=[s * 10.15, 0, R2(z0 - 1)], cut=True) for s in (1, -1)]


STEM = lambda z: [dict(box=[1.2, 4.0, R2(z + 6)], at=[0, 0, -6], colour="#b9b7b0", metal=True)]
for id, nm, z0, z1, src, note, refs in (
    (
        "fader_cap",
        "Large fader cap, low (channel faders, crossfader, headphones)",
        1.4,
        16.2,
        "K10",
        "channel faders 16.1, crossfader 16.3, headphones 16.4",
        [
            ("K10", "crossfader and channel fader close up"),
            ("K6", "headphones slider close up"),
            ("F12", "crossfader cap seen at its narrow end"),
            ("CAPS", "twelve spare caps, open side visible"),
        ],
    ),
    (
        "slider_cap",
        "Large fader cap, high (AUX IN and MASTER)",
        3.3,
        17.8,
        "ANGLE",
        "AUX 17.4 to 18.0, MASTER 17.5 to 18.0",
        [
            ("K8", "AUX IN slider close up"),
            ("ANGLE", "both from the left"),
            ("TOP", "both from the front"),
            ("CAPS", "spare caps"),
        ],
    ),
):
    P.part(
        id,
        nm,
        "fader_cap",
        dict(
            cap=dict(
                w=top(20.4, "foot, across the slot", 0.3),
                d=ang(9.7, "foot, along the slot; readings 8.6 to 10.8", 0.8),
                h=ang(z1, note, 0.5),
                color="#17181a",
                finish="satin",
                line=False,
            )
        ),
        dims=dict(
            base_above_panel=ang(z0, "lower edge above the panel", 0.5),
            top_w=top(19.8, "", 0.3),
            top_d=top(5.4, "top with its round edges", 0.3),
            edge_r=photo(1.0, "K10", "both long upper edges", 0.3),
            groove_w=photo(0.45, "K10", "one thin groove in the middle of the top; it runs on down both narrow ends", 0.2),
            groove_deep=est(0.6, "read from its shade", 0.3),
            stem_w=photo(1.2, "K8", "bright metal blade in the slot", 0.4),
            hollow="open from below, a slotted holder for the blade in the middle (CAPS)",
        ),
        look=dict(type="channel_fader"),
        profile=dict(
            kind="solids",
            c="photo",
            src=src,
            tol=0.5,
            base="printed face; long side along x, the slot runs along y",
            solids=big(z0, z1) + STEM(z0),
        ),
        material="ABS",
        colour="#17181a",
        finish="fine satin grain, edges a little shiny; no white line",
        detail=[
            "A wedge: both broad sides lean in from 9.7 at the foot to 5.4 at the top, the narrow ends stand almost upright.",
            "One thin groove divides the top and both narrow ends into two halves.",
            "The bright metal blade of the fader shows between cap and panel.",
        ],
        motion=dict(
            kind="slide",
            axis="along the slot",
            travel_mm=(
                tp(50, "TEST", "sliders for headphones, master and AUX are named as 50 mm")
                if id == "slider_cap"
                else est(45, "usual for this fader; the slot is 57 mm long", 5)
            ),
        ),
        mount="pushed on the metal blade",
        refs=refs,
        build=(
            [
                "Take the body that the front outline (x) and the side outline (y) share, round the long top edges.",
                "Cut the thin groove over the top and down both ends.",
                "Turn it by 90 degrees for the crossfader.",
            ]
            if id == "fader_cap"
            else ["Same cap as the low one, 1.6 mm higher over the panel."]
        ),
        unknown=(
            ["which Mini Innofader version is inside (faders are not visible)"]
            if id == "fader_cap"
            else ["type of the slide pot"]
        ),
    )


def vslot(k):
    x, a, b = VS[k]
    return dict(x=top(x), y0=top(a), y1=top(b), w=top(SW, "", 0.2), r=1.45)


def hslot(k):
    y, a, b = HS[k]
    return dict(y=top(y), x0=top(a), x1=top(b), w=top(SW, "", 0.2), r=1.45)


any_ = "as it stood on the test pictures; any place in the slot is right"
P.put("slider_cap", "aux.level", (top(39.95), ang(79.4, any_, 0.7)), "aux", "Aux in level", label="AUX IN", slot=vslot("aux"))
P.put(
    "slider_cap",
    "master.level",
    (top(209.85), ang(58.6, any_, 0.7)),
    "master",
    "Master level",
    label="MASTER",
    slot=vslot("master"),
)
P.put(
    "fader_cap",
    "phones.level",
    (top(124.8), ang(97.4, any_, 0.7)),
    "phones",
    "Headphones level",
    label="HEADPHONES",
    slot=vslot("phones"),
)
P.put("fader_cap", "channel1.fader", (top(80.0), ang(226.1, any_, 0.7)), "channel 1", "Channel 1 fader", slot=vslot("ch1"))
P.put("fader_cap", "channel2.fader", (top(169.8), ang(226.3, any_, 0.7)), "channel 2", "Channel 2 fader", slot=vslot("ch2"))
P.put(
    "fader_cap",
    "crossfader.fader",
    (ang(142.7, any_, 0.7), top(302.9)),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=hslot("xf"),
)
S0, S1 = 2.3, 13.8
WI = [[-7.05, S0], [7.05, S0], [6.45, S1], [-6.45, S1]]
NA = [[-3.6, S0], [3.6, S0], [2.9, S1], [-2.9, S1]]
P.part(
    "small_cap",
    "Small slider cap (filters, pan, cue)",
    "fader_cap",
    dict(
        cap=dict(
            w=top(14.1, "foot, across the slot", 0.4),
            d=ang(7.2, "foot, along the slot", 0.6),
            h=ang(S1, "five caps read 13.0 to 14.1", 0.5),
            color="#17181a",
            finish="satin",
            line=False,
        )
    ),
    dims=dict(
        base_above_panel=ang(S0, "lower edge above the panel", 0.6),
        top_w=top(12.9, "", 0.3),
        top_d=top(5.8, "", 0.3),
        stem_w=photo(1.0, "K9", "bright metal blade", 0.4),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="photo",
        src="K9",
        tol=0.5,
        base="printed face; long side along x, the slot runs along y",
        solids=[dict(pts=WI, d=10, within=dict(pts=NA, d=18, turn=90), round=0.25)] + STEM(S0),
    ),
    material="ABS",
    colour="#17181a",
    finish="fine satin grain, no line",
    detail=[
        "A plain block that gets a little narrower to the top on all four sides; sharp edges, flat top, no groove and no line.",
        "Its bright metal blade is seen in the slot.",
    ],
    motion=dict(
        kind="slide",
        axis="along the slot",
        travel_mm=tp(25, "TEST", "filter sliders are named as 25 mm; the slots of pan and cue are as long"),
    ),
    mount="pushed on the metal blade",
    refs=[
        ("K9", "four of them close up"),
        ("TOP", "all five from the front"),
        ("ANGLE", "all five from the left"),
        ("CAPS", "five spare caps"),
    ],
    build=["Block with four leaning sides.", "Turn it by 90 degrees for PAN and CUE MONITOR."],
    unknown=["centre stop of filter and pan"],
)
P.put(
    "small_cap",
    "channel1.filter",
    (top(39.95), ang(165.5, any_, 0.7)),
    "channel 1",
    "High / low pass filter, channel 1",
    label="HIGH PASS  LOW PASS",
    slot=vslot("lp1"),
)
P.put(
    "small_cap",
    "channel2.filter",
    (top(210.0), ang(170.6, any_, 0.7)),
    "channel 2",
    "High / low pass filter, channel 2",
    label="HIGH PASS  LOW PASS",
    slot=vslot("lp2"),
)
for k, id, x, s, n, l in (
    ("pan1", "channel1.pan", 78.5, "channel 1", "Pan, channel 1", "PAN"),
    ("cue", "phones.cue_monitor", 125.1, "phones", "Cue monitor, channel 1 to channel 2", "CUE MONITOR"),
    ("pan2", "channel2.pan", 169.7, "channel 2", "Pan, channel 2", "PAN"),
):
    P.put(
        "small_cap",
        id,
        (ang(x, any_, 0.7), top(HS[k][0])),
        s,
        n,
        label=l,
        type="crossfader",
        orientation="horizontal",
        slot=hslot(k),
    )
P.part(
    "innofader_sticker",
    "Sticker beside the crossfader",
    "label",
    dict(w=top(24.6, "light lower field"), d=top(14.3, "both fields"), h=est(0.1, "thin film", 0.05)),
    dims=dict(upper_field=[top(23.4), top(9.0)], lower_field=[top(24.6), top(5.2)]),
    look=dict(type="label", color="#2a2826"),
    profile=dict(
        kind="solids",
        c="photo",
        src="K10",
        tol=0.4,
        base="printed face",
        solids=[
            dict(box=[23.6, 9.2, 0.1], at=[0, -2.55, 0], colour="#2a2826"),
            dict(box=[24.6, 5.2, 0.1], r=0.7, at=[-0.1, 4.5, 0], colour="#f4f4f4"),
        ],
    ),
    material="printed film",
    colour="#2a2826",
    finish="dark clear film above, white below",
    detail=["Upper field dark with the fader maker's sign, lower field white with the word INSIDE: leave the sign blank."],
    refs=[("K10", "close up"), ("TOP", "place"), ("BOX", "place")],
    build=["Two thin fields."],
)
P.place("innofader_sticker", "innofader_sticker", top(183.9, "middle"), top(295.0, "middle"), H, face="top")

# ---- rear wall (own x runs to the right as one looks at the wall, own y down) ----------------------------------------------
for id, nm, c in (
    ("rca_white", "RCA socket, nickel, white insert (left)", "#eceef0"),
    ("rca_red", "RCA socket, nickel, red insert (right)", "#c02a30"),
):
    P.part(
        id,
        nm,
        "socket",
        dict(
            dia=rear(8.3, "barrel, mean of twenty", 0.15),
            protrude=rear(6.8, "front edge of the barrel, from its shift against the hole, twenty sockets", 0.8),
        ),
        dims=dict(
            wall_hole=rear(12.1, "hole filled by the black body"),
            edge_r=rear(0.6, "front edge", 0.2),
            insert_dia=rear(7.0, "plastic insert", 0.3),
            hole_dia=rear(3.4, "pin hole", 0.3),
            row_distance=rear(14.3, "white over red", 0.15),
        ),
        look=dict(type="socket", style="rca", insert_color=c),
        profile=dict(
            kind="solids",
            c="photo",
            src="REAR",
            tol=0.4,
            base="face of the rear wall",
            solids=[
                dict(rz=[[4.0, 0], [6.05, 0], [6.05, 0.35], [5.9, 0.5], [4.0, 0.5], [4.0, 0]], colour="#141415"),
                dict(
                    rz=[[3.5, 0.1], [4.15, 0.1], [4.15, 6.2], [4.0, 6.6], [3.75, 6.8], [3.6, 6.7], [3.5, 6.3], [3.5, 0.1]],
                    colour="#cfcdc6",
                    metal=True,
                ),
                dict(rz=[[1.7, 0.1], [3.5, 0.1], [3.5, 6.0], [3.2, 6.2], [2.0, 6.2], [1.7, 5.9], [1.7, 0.1]], colour=c),
                dict(cyl=[3.4, 0.4], at=[0, 0, 1.4], colour="#030303"),
            ],
        ),
        material="nickel-plated barrel, plastic insert, black body",
        colour="#cfcdc6",
        finish="polished nickel, glossy insert",
        detail=[
            "The black body of the socket fills the hole in the wall, the barrel stands on it.",
            "White is left and stands on top, red is right and stands below.",
        ],
        refs=[
            ("REAR", "all twenty"),
            ("EARLY", "the same sockets on the early version"),
            ("RCACAD", "outside of the standard barrel: 8.3"),
        ],
        build=["Black disc 12.1 in the wall, bright barrel, coloured insert, black pin hole."],
        standard="RCA",
    )
for x, up, sec, id, n in (
    (171.2, 57.2, "aux", "aux.in", "Aux in"),
    (101.95, 57.3, "channel 2", "channel2.dvs_send", "DVS send, channel 2"),
    (87.7, 57.3, "channel 2", "channel2.dvs_return", "DVS return, channel 2"),
    (69.25, 57.3, "channel 2", "channel2.phono_line", "Phono / line 2"),
    (47.8, 57.2, "channel 1", "channel1.phono_line", "Phono / line 1"),
    (30.2, 57.35, "channel 1", "channel1.dvs_send", "DVS send, channel 1"),
    (16.2, 57.35, "channel 1", "channel1.dvs_return", "DVS return, channel 1"),
    (65.6, 26.8, "aux", "aux.out", "Aux out"),
    (46.5, 26.7, "direct out", "direct.out1", "Direct out, first pair"),
    (32.35, 26.6, "direct out", "direct.out2", "Direct out, second pair"),
):
    for s, z, p in (("l", up, "rca_white"), ("r", R2(up - 14.3), "rca_red")):
        P.put(
            p,
            f"{id}_{s}",
            (rear(x, "middle"), rear(z, "middle, above the desk")),
            sec,
            f'{n}, {"left" if s == "l" else "right"}',
            face="rear",
            face_y=WR,
            label=s.upper(),
        )
P.part(
    "xlr_male",
    "XLR output, male, three pins",
    "socket",
    dict(
        dia=rear(24.0, "round black flange", 0.4), protrude=rear(0.8, "flange lies on the wall, no shift against its screws", 0.8)
    ),
    dims=dict(
        cup_dia=rear(17.7, "opening of the cup", 0.4),
        cup_deep=est(13.0, "usual for such a socket", 3),
        pin_dia=est(2.4, "usual for XLR; the picture shows round tips", 0.2),
        pin_from_middle=rear(4.0, "", 0.5),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[[8.85, -13], [9.8, -13], [9.8, 0], [12.0, 0], [12.0, 0.4], [11.6, 0.8], [9.3, 0.8], [8.85, 0.4], [8.85, -13]],
                colour="#161617",
            ),
            dict(cyl=[18.0, 0.3], at=[0, 0, -13], colour="#0a0a0b"),
        ]
        + [
            dict(rz=[[0, -12.8], [1.2, -12.8], [1.2, -3.2], [0.8, -2.6], [0, -2.4]], at=[a, b, 0], colour="#c9c8c2", metal=True)
            for a, b in ((-4.0, -0.6), (4.0, -0.6), (0, 3.4))
        ]
        + [dict(box=[2.4, 1.2, 9], at=[0, -8.3, -12.5], colour="#161617")],
    ),
    material="black plastic, nickel-plated pins",
    colour="#161617",
    finish="satin black, bright pins",
    detail=["Two pins side by side, the third one below.", "Flange with two screws of its own, upper left and lower right."],
    refs=[("REAR", "both sockets"), ("EARLY", "both on the early version")],
    build=["Black ring with a deep cup, three bright pins."],
    standard="XLR-3 male",
    unknown=["depth of the cup"],
)
P.put(
    "xlr_male",
    "master.out_r",
    (rear(163.4, "middle"), rear(19.4, "middle, above the desk")),
    "master",
    "Master out, right",
    face="rear",
    face_y=WR,
    label="R",
)
P.put(
    "xlr_male",
    "master.out_l",
    (rear(134.7, "middle"), rear(19.3, "middle, above the desk")),
    "master",
    "Master out, left",
    face="rear",
    face_y=WR,
    label="L",
)
P.part(
    "combo",
    "Mic / line input: XLR and 1/4 in combination socket",
    "socket",
    dict(
        dia=rear(24.3, "black ring at its own depth", 0.4),
        protrude=rear(5.8, "front of the ring, from its shift against the two screws", 2.0),
    ),
    dims=dict(
        inner_dia=rear(16.4, "inner face", 0.5),
        jack_hole=rear(6.8, "middle hole", 0.5),
        pin_hole_dia=rear(2.9, "three holes that run into the middle one", 0.5),
        pin_from_middle=rear(4.4, "left, right and below", 0.5),
        notch_w=rear(4.2, "gap in the ring at the top", 0.6),
    ),
    look=dict(type="socket", style="xlr_combo"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.6,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[[9.3, -4], [9.6, -4], [9.6, 0], [12.15, 0], [12.15, 5.1], [11.7, 5.8], [10.2, 5.8], [9.3, 4.6], [9.3, -4]],
                colour="#1a1a1b",
            ),
            dict(box=[4.2, 4.0, 3.0], at=[0, -11.2, 3.6], cut=True),
            dict(cyl=[19.0, 0.4], at=[0, 0, -4], colour="#070708"),
            dict(cyl=[16.4, 5.0], at=[0, 0, -3.6], bevel=0.4, colour="#1c1c1d"),
            dict(cyl=[6.8, 0.06], at=[0, 0, 1.38], colour="#020202"),
        ]
        + [dict(cyl=[2.9, 0.06], at=[a, b, 1.38], colour="#020202") for a, b in ((-4.4, 0), (4.4, 0), (0, 4.4))],
    ),
    material="black plastic",
    colour="#1a1a1b",
    finish="satin black",
    detail=["The three pin holes run into the jack hole and make a clover.", "Two screws, upper left and lower right."],
    refs=[("REAR", "straight on"), ("EARLY", "on the early version")],
    build=["Deep black ring, inner face with the clover opening."],
    standard="XLR / 1/4 in combination socket",
    unknown=["depth of the inner face"],
)
P.put(
    "combo",
    "mic.input",
    (rear(144.2, "middle, between its screws", 0.5), rear(50.2, "middle, above the desk")),
    "mic",
    "Mic / line input",
    face="rear",
    face_y=WR,
    label="MIC/LINE",
)


def jack(L, od, bore):
    return [
        dict(
            rz=[
                [bore / 2, -2],
                [od / 2, -2],
                [od / 2, L - 0.5],
                [od / 2 - 0.5, L],
                [bore / 2 + 0.25, L],
                [bore / 2, L - 0.35],
                [bore / 2, -2],
            ],
            colour="#c9c9c6",
            metal=True,
        ),
        dict(cyl=[bore, 0.5], at=[0, 0, max(0.2, L - 4)], colour="#030303"),
    ]


P.part(
    "jack_booth",
    "Booth output 1/4 in, bright thread",
    "socket",
    dict(dia=rear(8.9, "thread", 0.4), protrude=est(3.6, "the bore is shifted 0.3 mm against the nut: 2 to 5 mm", 1.5)),
    dims=dict(hole_dia=rear(6.6, "bore", 0.3)),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(kind="solids", c="photo", src="REAR", tol=0.6, base="face of the rear wall", solids=jack(3.6, 8.9, 6.5)),
    material="nickel-plated brass",
    colour="#c9c9c6",
    finish="polished nickel",
    refs=[("REAR", "both"), ("EARLY", "both on the early version")],
    build=["Bright tube, black inside."],
    standard="1/4 in jack",
)
P.part(
    "jack_nut",
    "Round-cornered nut of the 1/4 in sockets",
    "other",
    dict(
        dia=rear(14.1, "corners of the nut and the washer behind it", 0.3),
        protrude=est(2.2, "usual nut and washer; not seen from the side", 0.8),
    ),
    dims=dict(flats=rear(12.7, "six flats", 0.5)),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(xy=circle(0, 0, 14.1, 40), holes=[circle(0, 0, 9.0, 30)], h=0.5, metal=True),
            dict(xy=cuthex(12.7, 14.0), holes=[circle(0, 0, 9.0, 30)], h=1.7, at=[0, 0, 0.5], round=0.2, metal=True),
        ],
    ),
    material="nickel-plated steel",
    colour="#cbcbc8",
    finish="bright nickel",
    refs=[("REAR", "both booth sockets"), ("EARLY", "the same on the early version")],
    build=["Washer and hexagon with turned corners."],
)
for x, k, n in ((109.7, "r", "right"), (91.8, "l", "left")):
    P.put(
        "jack_booth",
        f"booth.out_{k}",
        (rear(x, "middle"), rear(19.2, "middle, above the desk")),
        "booth",
        f"Booth out, {n}",
        face="rear",
        face_y=WR,
        label=k.upper(),
    )
    P.place("jack_nut", f"booth.out_{k}.nut", rear(x), WR, rear(19.2), face="rear", rot=14)
P.part(
    "ground_post",
    "Phono ground post",
    "terminal",
    dict(
        dia=rear(7.9, "knurled thumb nut at its own depth", 0.4),
        protrude=rear(20.0, "front end, from its shift against its foot in both directions", 3.5),
    ),
    dims=dict(
        foot_dia=rear(7.6, "nut with small teeth on the wall", 0.6),
        foot_h=est(2.0, "seen at an angle", 1),
        ring_dia=rear(8.2, "smooth ring behind the knurl", 0.5),
        bore_dia=rear(4.0, "hole in the front face", 0.4),
        knurl_l=rear(10.0, "diamond knurl", 2.5),
    ),
    look=dict(type="terminal", style="knurled thumb nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=1.0,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [3.8, 0],
                    [3.8, 1.6],
                    [2.4, 2.0],
                    [2.4, 4.0],
                    [4.1, 4.2],
                    [4.1, 5.6],
                    [3.6, 5.9],
                    [3.6, 7.6],
                    [3.95, 7.9],
                    [3.95, 19.2],
                    [3.6, 20.0],
                    [2.0, 20.0],
                    [2.0, 17.5],
                    [0, 17.5],
                ],
                colour="#cac6b8",
                metal=True,
            )
        ],
    ),
    material="nickel-plated brass",
    colour="#cac6b8",
    finish="bright, diamond knurl on the long nut",
    detail=["A long knurled nut with a hole in its flat front face; a toothed washer lies on the wall."],
    refs=[("REAR", "from the front, slightly from the side"), ("EARLY", "on the early version")],
    build=["Turn the outline.", "Cut a diamond knurl over the long part."],
    unknown=["exact length", "number of ridges"],
)
P.put(
    "ground_post",
    "phono.ground",
    (rear(19.0, "middle at the wall", 0.8), rear(20.2, "middle, above the desk", 0.6)),
    "input",
    "Phono ground",
    face="rear",
    face_y=WR,
    label="GND",
)
P.part(
    "power_switch",
    "Power switch, rocker",
    "switch",
    dict(w=rear(20.9, "frame"), hgt=rear(14.9, "frame"), protrude=est(3.8, "the high end of the rocker", 1.2)),
    dims=dict(frame_h=est(1.6, "frame over the wall", 0.6), rocker_w=rear(15.5), rocker_h=rear(10.4)),
    look=dict(type="switch", style="rocker"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(xy=rrect(-10.4, -7.45, 10.4, 7.45, 0.9), holes=[rrect(-7.95, -5.35, 7.95, 5.35, 0.4)], h=1.6, round=0.2),
            dict(box=[15.8, 10.6, 0.3], at=[0, 0, -1], colour="#050505"),
            dict(pts=[[-7.7, -0.7], [7.7, -0.7], [7.7, 1.0], [0, 2.0], [-7.7, 3.8]], d=10.4, colour="#141415"),
            dict(box=[2.7, 0.5, 0.12], at=[3.6, 0, 1.5], colour="#e8e8e8"),
        ],
    ),
    material="black plastic",
    colour="#141415",
    finish="satin black, white dash",
    detail=["Rocker lies across: OFF at the left, ON at the right; a white dash stands on the ON half."],
    refs=[("REAR", "straight on"), ("EARLY", "on the early version")],
    motion=dict(kind="tilt", axis="y", positions=2),
    build=["Frame, tilted rocker with a white dash."],
    unknown=["which half is pressed on the picture"],
)
P.put(
    "power_switch",
    "power.switch",
    (rear(220.3, "middle"), rear(57.2, "middle, above the desk")),
    "power",
    "Power switch",
    face="rear",
    face_y=WR,
    label="POWER",
    type="switch",
)
INL = (
    arc(10.95, 1.65, 1.3, 90, 0, 4)
    + [[12.25, -9.3], [7.7, -13.9], [-7.7, -13.9], [-12.25, -9.3]]
    + arc(-10.95, 1.65, 1.3, 180, 90, 4)
)
P.part(
    "power_inlet",
    "Power inlet with fuse drawer",
    "socket",
    dict(w=rear(30.0, "frame", 0.4), hgt=rear(32.4, "frame", 0.4), protrude=est(2.6, "frame over the wall", 0.8)),
    dims=dict(
        inlet_w=rear(24.5, "opening for the plug"),
        inlet_h=rear(16.8, "opening for the plug", 0.5),
        corner_cut=rear(4.6, "both upper corners", 0.8),
        pin_pitch=rear(14.4, "left to right pin, set right for their depth", 0.4),
        pin_tip=[rear(1.0, "flat end of each pin", 0.2), rear(2.4, "flat end of each pin", 0.4)],
        pin_w=est(2.0, "usual for this inlet; only the flat ends are seen", 0.3),
        pin_h=est(4.0, "usual for this inlet", 0.4),
        pins_deep=rear(6.1, "left and right pin behind the wall, from their shift against the frame", 2.0),
        earth_deep=rear(3.4, "the same for the middle pin", 2.0),
        earth_up=rear(3.7, "middle pin stands higher", 0.6),
        drawer_tab=rear(9.8, "middle of the drawer reaches up to the opening", 0.4),
        depth=est(18.5, "black to the ground, not seen", 4),
        drawer_w=rear(24.4, "fuse drawer", 0.4),
        drawer_h=rear(9.3, "fuse drawer", 0.4),
        frame_r=rear(1.6, "corners", 0.5),
    ),
    look=dict(type="socket", style="iec_c14 with fuse drawer"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(xy=rrect(-15.0, -16.2, 15.0, 16.2, 1.6), holes=[INL], h=2.6, round=0.25),
            dict(xy=rrect(-12.45, -14.1, 12.45, 3.2, 0.5), holes=[INL], h=18.5, at=[0, 0, -18.5], colour="#0e0e0f"),
            dict(box=[24.4, 16.8, 0.4], at=[0, -5.4, -18.7], colour="#060606"),
            dict(
                xy=[
                    [-4.9, 3.1],
                    [4.9, 3.1],
                    [4.9, 5.05],
                    [12.2, 5.05],
                    [12.2, 14.35],
                    [-12.2, 14.35],
                    [-12.2, 5.05],
                    [-4.9, 5.05],
                ],
                h=0.7,
                at=[0, 0, 2.5],
                colour="#121213",
            ),
            dict(box=[13.0, 4.0, 0.25], r=0.8, at=[0, 8.5, 3.2], colour="#101011"),
        ]
        + [
            q
            for a, b, t in ((0, -6.9, -3.4), (-7.2, -3.2, -6.1), (7.2, -3.2, -6.1))
            for q in (
                dict(box=[2.0, 4.0, R2(18.3 + t - 1)], at=[a, b, -18.3], colour="#c4c1b6", metal=True),
                dict(box=[1.0, 2.4, 1.02], at=[a, b, R2(t - 1.02)], colour="#d8d5ca", metal=True),
            )
        ],
    ),
    material="black plastic, bright pins",
    colour="#161617",
    finish="satin black",
    detail=[
        "Three-pin inlet with cut upper corners, the earth pin in the middle stands higher.",
        "Fuse drawer below with a small raised fuse sign; its middle part reaches up to the opening.",
    ],
    refs=[("REAR", "straight on"), ("EARLY", "on the early version")],
    build=["Frame with one opening, drawer below, three flat pins."],
    standard="IEC 60320 C14 inlet",
    unknown=["depth of the opening"],
)
P.put(
    "power_inlet",
    "power.inlet",
    (rear(220.6, "middle of the frame"), rear(25.0, "middle of the frame, above the desk")),
    "power",
    "Power inlet with fuse",
    face="rear",
    face_y=WR,
    sublabel="100-240V~ 50/60Hz; 22W",
)
for sid, nm, w_, h_, kx, ky, src_, n_ in (
    ("slide_switch_left", "Slide switch in the rear wall, key at the left", 10.4, 5.2, -2.35, 0, "PH2/LN2", "left"),
    ("slide_switch_right", "Slide switch in the rear wall, key at the right", 10.4, 5.2, 2.35, 0, "PH1/LN1", "right"),
    (
        "slide_switch_upright",
        "Slide switch in the rear wall, upright, key at the top",
        5.2,
        10.4,
        0,
        -2.35,
        "MIC / LINE",
        "upper",
    ),
):
    lie = w_ > h_
    K = [5.6, 4.9, 0.3] if lie else [4.9, 5.6, 0.3]
    P.part(
        sid,
        nm,
        "switch",
        dict(
            w=rear(w_, "opening", 0.3),
            hgt=rear(h_, "opening", 0.3),
            protrude=est(0.5, "the key ends about level with the wall", 0.8),
        ),
        dims=dict(key_w=rear(K[0], "ribbed key", 0.5), key_h=rear(K[1], "ribbed key", 0.5), ribs=rear(4, "fine ribs across", 1)),
        look=dict(type="switch", style="slide"),
        profile=dict(
            kind="solids",
            c="photo",
            src="REAR",
            tol=0.5,
            base=f"face of the rear wall; key at its {n_} end",
            solids=[dict(box=[w_, h_, 0.06], colour="#040404"), dict(box=K, at=[kx, ky, 0], colour="#2b2b2c")]
            + [
                dict(
                    box=[0.45, 4.7, 0.2] if lie else [4.7, 0.45, 0.2],
                    at=[R2(kx - 1.95 + 1.3 * i), 0, 0.3] if lie else [0, R2(ky - 1.95 + 1.3 * i), 0.3],
                    colour="#303032",
                )
                for i in range(4)
            ],
        ),
        material="black plastic",
        colour="#2b2b2c",
        finish="satin",
        refs=[("REAR", f"switch {src_}"), ("EARLY", "on the early version")],
        motion=dict(kind="slide", travel_mm=rear(4.7, "free length of the opening", 0.6), positions=2),
        build=[f"Black opening, ribbed key at its {n_} end."],
        unknown=["how far the key stands in the wall"],
    )
for sid, id, x, z, s_, n, l in (
    ("slide_switch_left", "channel2.ph_ln", 69.4, 68.25, "channel 2", "Input 2: phono or line", "PH2/LN2"),
    ("slide_switch_right", "channel1.ph_ln", 47.5, 68.25, "channel 1", "Input 1: phono or line", "PH1/LN1"),
    ("slide_switch_upright", "mic.line_switch", 118.1, 50.0, "mic", "Mic or line", "MIC  LINE"),
):
    P.put(sid, id, (rear(x, "middle of the opening"), rear(z, "middle")), s_, n, face="rear", face_y=WR, label=l, type="switch")
P.part(
    "wall_screw",
    "Small screw of the sockets, cross recess",
    "screw",
    dict(dia=rear(4.6, "head, mean of sixteen", 0.3), h=est(7.5, "head and thread", 2)),
    dims=dict(
        head_h=est(1.5, "low round head, not seen from the side", 0.5),
        cross_w=rear(3.4, "cross", 0.4),
        cross_arm=rear(1.2, "width of each arm", 0.3),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.4,
        base="tip of the thread, 6 inside the wall",
        solids=[dict(rz=[[0, 0], [1.0, 0.6], [1.4, 1.6], [1.4, 6], [2.3, 6], [2.3, 6.5], [1.95, 7.1], [1.2, 7.45], [0, 7.5]])]
        + CROSS(3.4, 1.2, 7.5, 1.1),
    ),
    material="steel, black zinc",
    colour="#3a3a38",
    finish="dark, shiny edges, cross recess",
    refs=[("REAR", "all sixteen"), ("EARLY", "the same places on the early version")],
    build=["Turn the head, cut the cross."],
    unknown=["length"],
)
for i, (x, z, w) in enumerate(
    (
        (154.26, 62.12, "mic socket"),
        (133.52, 38.24, "mic socket"),
        (162.47, 49.9, "aux in"),
        (172.95, 32.31, "master right"),
        (153.91, 6.35, "master right"),
        (144.42, 32.16, "master left"),
        (125.05, 6.27, "master left"),
        (94.78, 50.16, "DVS 2"),
        (76.03, 50.22, "PH2"),
        (61.89, 50.38, "PH2"),
        (54.45, 50.08, "PH1"),
        (40.31, 50.16, "PH1"),
        (23.01, 50.21, "DVS 1"),
        (72.54, 19.39, "aux out"),
        (58.38, 19.4, "aux out"),
        (39.19, 19.5, "direct out"),
    ),
    1,
):
    P.place("wall_screw", f"rear_screw_{i}", rear(x, w), WR + 6.0, rear(z, w), face="rear", rot=(31 * i) % 90, note=w)
P.part(
    "origin_sticker",
    "White origin sticker",
    "label",
    dict(w=rear(36.8, ""), hgt=rear(6.4, ""), protrude=est(0.1, "paper film", 0.05)),
    look=dict(type="label", color="#f2f2ee"),
    profile=dict(
        kind="solids", c="photo", src="REAR", tol=0.3, base="face of the rear wall", solids=[dict(box=[36.8, 6.4, 0.1])]
    ),
    material="white film",
    colour="#f2f2ee",
    finish="satin",
    refs=[("REAR", "straight on"), ("EARLY", "missing on the early version")],
    build=["Thin white rectangle, slightly turned (0.6 degrees)."],
)
P.place("origin_sticker", "origin_sticker", rear(162.4, "middle"), WR, rear(76.05, "middle"), face="rear")

# ---- front wall ------------------------------------------------------------------------------------------------------------
P.part(
    "curve_lever",
    "Curve slider lever with a white line",
    "lever",
    dict(
        w=front(4.6, "along the slot", 0.4),
        hgt=front(2.8, "across the slot", 0.3),
        protrude=front(2.1, "from two pictures with different height of view", 0.4),
    ),
    dims=dict(
        line_w=front(1.4, "white line down the front face and over the top", 0.2),
        opening_w=front(27.8, "slot"),
        opening_h=front(2.75, "slot"),
    ),
    look=dict(type="lever", cap_color="#1a1a1b"),
    profile=dict(
        kind="solids",
        c="photo",
        src="F12",
        tol=0.4,
        base="face of the front wall",
        solids=[
            dict(box=[4.6, 2.8, 9.1], at=[0, 0, -7], bevel=0.15, colour="#1c1c1d"),
            dict(box=[1.4, 2.86, 9.12], at=[0, 0, -7], colour="#eeeeec"),
        ],
    ),
    material="plastic lever of the slide pot",
    colour="#1c1c1d",
    finish="satin black, white line",
    detail=["A small square lever stands 2.1 mm out of the slot; a white line runs down its face and over its top."],
    motion=dict(
        kind="slide", axis="left and right", travel_mm=est(20, "usual for a slot of this length; 27.8 less the lever is 23", 3)
    ),
    refs=[
        ("F12", "all three close up"),
        ("BOX", "all three"),
        ("TOP", "all three from higher up"),
        ("CITY", "on the white version"),
    ],
    build=["Square rod in the slot, white stripe in the middle."],
    unknown=["type of the slide pot"],
)
for k, id, x, n, l in (
    ("ch1", "channel1.curve", 51.4, "Curve of the channel 1 fader", "CH1"),
    ("xf", "crossfader.curve", 109.8, "Curve of the crossfader", "CURVE CONTROL XFADER"),
    ("ch2", "channel2.curve", 134.9, "Curve of the channel 2 fader", "CH2"),
):
    P.put(
        "curve_lever",
        id,
        (top(x, any_, 0.4), front(FZ, "middle of the slot")),
        "curve",
        n,
        face="front",
        face_y=WF,
        label=l,
        type="switch",
        slot=dict(y=front(FZ), x0=front(FS[k][1]), x1=front(FS[k][2]), w=front(2.75)),
    )
P.part(
    "phones_mini",
    "Headphones socket 3.5 mm, black collar",
    "socket",
    dict(dia=front(7.8, "collar"), protrude=front(1.6, "from two pictures", 0.5)),
    dims=dict(hole_dia=front(3.6, "hole", 0.3)),
    look=dict(type="socket", style="jack_3.5"),
    profile=dict(
        kind="solids",
        c="photo",
        src="BOX",
        tol=0.4,
        base="face of the front wall",
        solids=[
            dict(rz=[[1.8, -1], [3.9, -1], [3.9, 0.7], [3.3, 1.4], [2.7, 1.6], [1.8, 1.6], [1.8, -1]]),
            dict(cyl=[3.6, 0.3], at=[0, 0, -1], colour="#030303"),
        ],
    ),
    material="black plastic",
    colour="#18181a",
    finish="satin black",
    refs=[("BOX", "from the front"), ("F12", "at the right edge of the picture"), ("TOP", "from higher up")],
    build=["Black round collar with a hole."],
    standard="3.5 mm jack",
)
P.put(
    "phones_mini",
    "phones.jack_mini",
    (front(194.8, "middle"), front(38.7, "middle, above the desk", 0.4)),
    "phones",
    "Headphones 3.5 mm",
    face="front",
    face_y=WF,
    label="HEADPHONES",
)
P.part(
    "phones_quarter",
    "Headphones socket 1/4 in, long metal nose",
    "socket",
    dict(dia=front(9.2, "thread", 0.4), protrude=front(6.4, "from two pictures", 0.7)),
    dims=dict(hole_dia=front(6.4, "bore", 0.3)),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="BOX",
        tol=0.5,
        base="face of the front wall",
        solids=[
            dict(rz=[[3.2, -2], [4.6, -2], [4.6, 5.9], [3.2, 5.9], [3.2, -2]], colour="#2b2c2e"),
            dict(
                rz=[[3.2, 5.0], [4.55, 5.0], [4.6, 6.1], [4.35, 6.4], [4.1, 6.4], [3.2, 5.6], [3.2, 5.0]],
                colour="#d6d6d3",
                metal=True,
            ),
            dict(cyl=[6.4, 0.5], at=[0, 0, 2.0], colour="#030303"),
        ],
    ),
    material="dark shiny barrel, bright metal front ring",
    colour="#2b2c2e",
    finish="barrel dark and shiny, front ring bright and turned in towards the bore",
    detail=["On TOP the long barrel is dark between two bright parts: the nut on the wall and the ring at its front end."],
    unknown=["whether the barrel is dark plastic, or metal that mirrors the dark wall"],
    refs=[
        ("BOX", "from the front"),
        ("TOP", "from higher up"),
        ("WHITE", "on the white version"),
        ("F12", "right edge of the picture"),
    ],
    build=["Dark tube, bright ring at the front end, black inside."],
    standard="1/4 in jack",
)
P.part(
    "phones_nut",
    "Bright hexagon nut of the headphones socket",
    "other",
    dict(dia=front(15.7, "corners", 0.5), protrude=front(2.6, "front face of the nut", 0.7)),
    dims=dict(flats=front(13.8, "six flats, one corner points up", 0.6)),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="BOX",
        tol=0.6,
        base="face of the front wall",
        solids=[
            dict(xy=circle(0, 0, 15.6, 40), holes=[circle(0, 0, 9.3, 30)], h=0.6, metal=True),
            dict(xy=cuthex(13.8, 15.7, 30), holes=[circle(0, 0, 9.3, 30)], h=2.0, at=[0, 0, 0.6], round=0.2, metal=True),
        ],
    ),
    material="nickel-plated steel",
    colour="#cfcfcc",
    finish="bright nickel",
    refs=[("BOX", "corner on top"), ("TOP", "from higher up")],
    build=["Hexagon with turned corners on a thin washer."],
)
P.put(
    "phones_quarter",
    "phones.jack_quarter",
    (front(214.9, "middle"), front(38.5, "middle, above the desk", 0.4)),
    "phones",
    "Headphones 1/4 in",
    face="front",
    face_y=WF,
    label="HEADPHONES",
)
P.place("phones_nut", "phones.jack_quarter.nut", front(214.9), WF, front(38.5), face="front")

# ---- printing: every box was read as the tight box round the letters on the flat pictures -----------------------------------
WHT, DRK, LGT = "#f1f1f1", "#222224", "#c3c6cc"
T = [
    ("PH/LINE", 59.1, 51.1, 72.0, 53.8),
    ("DVS", 88.4, 51.2, 95.1, 53.9),
    ("PH/LINE", 149.2, 51.0, 162.1, 53.7),
    ("DVS", 178.3, 51.0, 185.1, 53.7),
    ("MASTER / CUE", 113.3, 78.9, 137.0, 81.6),
    ("AUX IN", 34.8, 105.6, 46.1, 108.3),
    ("MASTER", 203.2, 105.4, 217.2, 108.1),
    ("TRIM", 76.4, 83.1, 84.4, 85.8),
    ("TRIM", 166.5, 82.6, 174.6, 85.3),
    ("HI", 78.8, 107.7, 81.9, 110.3),
    ("HI", 168.6, 107.5, 171.8, 110.1),
    ("MIC/LINE", 32.9, 132.4, 47.2, 135.1),
    ("BOOTH / AUX", 199.2, 132.2, 221.1, 134.9),
    ("MID", 77.2, 131.8, 83.2, 134.5),
    ("MID", 167.1, 131.6, 173.2, 134.3),
    ("LOW", 76.3, 155.8, 84.1, 158.5),
    ("LOW", 166.2, 155.6, 174.0, 158.3),
    ("HIGH PASS", 31.0, 151.6, 49.3, 154.3),
    ("HIGH PASS", 201.0, 151.7, 219.4, 154.4),
    ("HEADPHONES", 113.0, 152.3, 136.9, 155.0),
    ("L", 62.6, 169.9, 64.2, 172.6),
    ("R", 96.1, 169.9, 98.4, 172.6),
    ("CH 1", 102.2, 170.0, 109.4, 172.7),
    ("CH 2", 141.0, 170.0, 148.6, 172.7),
    ("L", 152.5, 170.1, 154.2, 172.8),
    ("R", 186.0, 169.9, 188.2, 172.6),
    ("PAN", 77.1, 179.8, 83.5, 182.5),
    ("CUE MONITOR", 113.0, 179.9, 137.3, 182.6),
    ("PAN", 166.9, 179.9, 173.4, 182.6),
    ("LOW PASS", 31.7, 186.8, 48.9, 189.5),
    ("LOW PASS", 201.6, 186.9, 219.0, 189.6),
    ("FILTER REVERSE", 26.1, 204.6, 54.5, 207.3),
    ("CH 1 REVERSE", 68.0, 204.9, 92.6, 207.6),
    ("XFADER REVERSE", 110.3, 205.0, 140.4, 207.7),
    ("CH 2 REVERSE", 157.8, 205.0, 182.5, 207.7),
    ("FILTER REVERSE", 195.9, 204.6, 224.5, 207.3),
    ("MASTER LEVEL", 112.5, 224.8, 137.9, 227.5),
    ("A", 92.0, 301.4, 94.4, 304.0),
    ("B", 156.4, 301.6, 158.5, 304.2),
]
for t, *b in T:
    P.text(t, b, "TOP", color=WHT, font="sans, regular width, medium weight")
P.brand(
    [105.5, 19.5, 145.0, 61.0],
    "TOP",
    "white ant sign of Thud Rumble: a zone only; only the round hole of the red light at x 125.25, y 42.55 is a real hole; the round spots at y 37.8 and 47.3 are bare panel",
)
P.brand([171.6, 287.8, 196.2, 302.2], "TOP", "fader maker's sticker: leave blank or plain")
for t, *b in (
    ("CH1", 52.25, 50.8, 58.05, 53.1),
    ("CURVE CONTROL", 86.7, 56.35, 113.3, 58.7),
    ("XFADER", 93.85, 50.5, 105.9, 52.8),
    ("CH2", 141.75, 50.85, 147.9, 53.15),
    ("HEADPHONES", 195.45, 50.7, 216.9, 53.0),
):
    P.text(t, b, "BOX", face="front", color=WHT, font="wide bold sans")
P.print(
    "printed_line",
    [198.8, 38.3, 207.0, 38.9],
    "BOX",
    face="front",
    points=[[198.8, 38.6], [207.0, 38.6]],
    line_mm=0.6,
    color=WHT,
    what="line between the two headphone sockets",
)
LINE = 0.45


def path(pts, what):
    xs, zs = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_path" if len(pts) > 2 else "printed_line",
        [min(xs), min(zs) - 0.2, max(xs), max(zs) + 0.2],
        "REAR",
        face="rear",
        points=pts,
        line_mm=LINE,
        color=WHT,
        what=what,
    )


XA, XB, XC, ZT, ZM, ZB, CR = U(70.1), U(138.6), U(242.1), 70.2, 33.9, 4.6, 2.5
path(
    [[U(72.6), ZT]]
    + arc(XA - CR, ZT - CR, CR, 90, 0, 5)
    + arc(XA - CR, ZM + CR, CR, 0, -90, 5)
    + arc(XB + CR, ZM + CR, CR, 270, 180, 5)
    + arc(XB + CR, ZT - CR, CR, 180, 90, 5)
    + [[U(115.0), ZT]],
    "frame of the aux and mic inputs",
)
path([[U(84.8), ZT], [U(98.2), ZT]], "frame of the aux and mic inputs")
path(
    [[U(150.6), ZT]] + arc(XB - CR, ZT - CR, CR, 90, 0, 5) + arc(XB - CR, ZM + CR, CR, 0, -90, 5),
    "frame of the two channels, left end",
)
[path([[U(a), ZT], [U(b), ZT]], "frame of the two channels") for a, b in ((159.6, 175.5), (185.9, 197.3), (207.6, 222.2))]
path(
    [[U(230.6), ZT]] + arc(XC + CR, ZT - CR, CR, 90, 180, 5) + arc(XC + CR, ZM + CR, CR, 180, 270, 5),
    "frame of the two channels, right end",
)
path([[U(170.3), ZM], [U(211.7), ZM]], "frame of the two channels, lower line")
path(
    [[U(98.7), ZB]]
    + arc(XA - CR, ZB + CR, CR, -90, 0, 5)
    + arc(XA - CR, ZM - CR, CR, 0, 90, 5)
    + arc(XC + CR, ZM - CR, CR, 90, 180, 5)
    + arc(XC + CR, ZB + CR, CR, 180, 270, 5)
    + [[U(220.5), ZB]],
    "frame of the outputs",
)
for a, b in ((114.3, 142.3), (155.6, 175.8), (192.4, 199.8)):
    path([[U(a), ZB], [U(b), ZB]], "frame of the outputs, lower line")
for a, z0, b, z1, w in (
    (140.2, 33.7, 170.2, 67.1, "light field of the DVS 2 sockets"),
    (211.8, 33.6, 241.2, 66.5, "light field of the DVS 1 sockets"),
    (151.0, 68.6, 159.3, 72.0, "light box behind CH2"),
    (222.5, 68.1, 230.5, 71.5, "light box behind CH1"),
):
    P.print(
        "printed_fill",
        [U(b), z0, U(a), z1],
        "REAR",
        face="rear",
        color=LGT if "field" in w else "#eceef0",
        corner_r=0.3 if "field" in w else 0.7,
        what=w,
    )
for t, *b in (
    ("POWER", 214.0, 67.1, 225.4, 69.2),
    ("OFF", 231.95, 56.4, 237.85, 58.5),
    ("ON", 203.05, 56.4, 207.2, 58.5),
    ("100-240V~ 50/60Hz; 22W", 202.6, 45.3, 237.4, 47.3),
    ("T315mAL 250V", 209.9, 43.15, 230.4, 45.05),
    ("AUX IN", 166.3, 69.3, 176.3, 71.2),
    ("MIC/LINE", 137.1, 69.1, 150.75, 71.1),
    ("PH2/LN2", 63.7, 73.05, 75.3, 75.0),
    ("PH1/LN1", 42.25, 72.9, 53.55, 74.85),
    ("L", 161.7, 56.5, 163.0, 58.4),
    ("R", 161.3, 42.25, 163.0, 44.05),
    ("MIC", 115.85, 56.95, 120.4, 58.65),
    ("LINE", 115.3, 41.45, 120.9, 43.05),
    ("L", 57.65, 56.15, 58.9, 58.05),
    ("R", 57.2, 41.95, 58.9, 43.85),
    ("R", 175.5, 28.4, 177.25, 30.35),
    ("L", 120.9, 28.25, 122.1, 30.15),
    ("R", 109.35, 8.35, 111.05, 10.25),
    ("L", 91.25, 8.35, 92.45, 10.25),
    ("MASTER", 137.35, 3.65, 149.4, 5.6),
    ("BOOTH", 95.95, 3.55, 106.05, 5.45),
    ("L", 74.8, 25.65, 76.1, 27.5),
    ("R", 74.4, 11.4, 76.15, 13.2),
    ("AUX OUT", 59.45, 3.65, 72.55, 5.6),
    ("DIRECT OUT", 31.25, 3.7, 48.55, 5.7),
    ("L", 54.9, 25.65, 56.1, 27.5),
    ("R", 54.45, 11.45, 56.15, 13.25),
    ("GND", 15.6, 27.2, 21.25, 29.05),
):
    P.text(t, b, "REAR", face="rear", color=WHT, font="wide bold sans")
for t, *b in (
    ("CH2", 91.9, 69.3, 97.85, 71.25),
    ("CH1", 20.9, 68.85, 26.25, 70.75),
    ("DVS", 92.6, 64.2, 97.2, 65.75),
    ("SEND", 98.75, 34.7, 105.2, 36.2),
    ("RETURN", 82.8, 34.7, 92.5, 36.2),
    ("DVS", 21.2, 63.7, 25.8, 65.2),
    ("SEND", 27.25, 34.7, 33.4, 36.2),
    ("RETURN", 11.65, 34.7, 21.1, 36.2),
):
    P.text(t, b, "REAR", face="rear", color=DRK, font="wide bold sans")
P.print(
    "printed_text",
    [149.05, 75.2, 178.4, 78.2],
    "REAR",
    face="rear",
    text="Made in China by DJ Tech",
    size_mm=2.4,
    text_size=3.35,
    color="#1a1a1a",
    what="words of the white sticker; leave the maker name out",
)
P.brand([186.9, 74.0, 241.8, 78.4], "REAR", "maker and model lettering, white line letters", face="rear")

# ---- checks, cameras, words -------------------------------------------------------------------------------------------------
P.check(
    "overall depth, RCA fronts to headphone nose (ground post left out), against the depth in the test", 349.1, 353, "TEST", 1.5
)
P.check("overall height, desk to the top of the AUX and MASTER caps, against the height in the test", 102.3, 103, "TEST", 2.0)
P.check(
    "outside of the RCA barrels (twenty, rear photo) against a maker CAD of the same standard socket: proves the scale",
    8.3,
    8.3,
    "RCACAD",
    2.0,
)
for k, f in (("TOP", "02"), ("ANGLE", "04"), ("BOX", "16"), ("REAR", "14"), ("K6", "06"), ("K9", "09"), ("K10", "10")):
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        cam = json.load(open(f"{RAW}/work/cam-{f}.json"))
        cam["camera_position_mm"][2] = R2(cam["camera_position_mm"][2] + DZ)
        json.dump(cam, open(f"{RAW}/work/desk-{f}.json", "w"), indent=1)
        P.camera_file(k, f"work/desk-{f}.json")
P.gaps = [
    "Height over the desk: the foot reads 3.3 to 3.4 in the front and the rear pictures, plus or minus 0.6; the case itself (81.2 from its underside to the printed face) is surer.",
    "Listed size 254 x 360 x 105 mm: no source found for it. The only stated size is 250 x 353 x 103 mm (bonedo test). The top plate alone measures 250 x 340; the sockets make it about 349, with the ground post about 361.",
    "The width of 250 mm sets the scale of every number here. If the real width were 254, all sizes would grow by 1.6 %; the RCA barrels (8.3 mm) speak for 250.",
    "Bottom: no picture anywhere. Label, openings and screws are unknown; only four screw heads along the rear edge are seen.",
    "Inside: no picture of the open unit. The three Mini Innofaders are proven by the test, the shop text and the sticker, but not which version (first, Plus or S), and nothing of them is visible but a metal blade. Own parts of that fader: packet audio-innovate-mini-innofader-innobender.",
    "Manual: none online. The box holds a printed one in English and Japanese (photo of the box contents); the pdf links at Bax and zZounds do not open.",
    "Left and right end: no picture straight on. The left end is seen on ANGLE and F12, the right end only on the 600 px shop pictures (WHITE, BLACK): both are plain. Two web searches on the last day brought no picture of the underside or the inside, no manual and no source for the listed size. Looked for pictures on bonedo, DJ TechTools, DJWORX, Digital DJ Tips, DJcity, Audiofanzine, Bax Music, Reverb, zZounds, musicstore.de, gear4music, Hifi Shark, Hardoff, Marktplaats, Thomann, archive.org, Wikimedia, Flickr, iFixit.",
    'Lit colours of the meter: only "traffic light" is stated.',
    "No straight-on picture from above exists; places were read from three angled pictures that agree to about 0.3 mm (up to 0.9 mm in the middle of the ANGLE picture).",
    "Depth of the case under the plate, 336 mm, is the plate less the overhang; the rear overhang reads between 0.6 and 2.1.",
    "Behind bot checks, so not opened: Reverb item 53680262, zZounds DJTTRXB, musicstore.de, gear4music.ie. Second-hand search of the kit and twenty shops: no further pictures.",
]
P.brief = dict(
    summary="Two-channel scratch mixer: a plain matt black steel box, 250 mm wide, under a 2 mm top plate that stands out all round; ten fluted rubber knobs with white lines, six large wedge caps, five small block caps, seven round black buttons, two short bright metal levers, a meter of twelve milky bars, a white ant sign with one red light, three curve sliders in the front wall.",
    start_from="RANE TTM57mkII packet of the same batch: same kinds of RCA, XLR, combination socket and jacks; everything on the top is new.",
    new_shapes=[
        "Fluted rubber cone knob with a thick ring at its foot and a white line over top and side.",
        "Wedge fader cap with one thin groove over the top and down both ends, no white line.",
        "Plain block cap with four leaning sides.",
        "Short bright metal cylinder as an input switch in an oval hole.",
        "Milky meter bars with round ends, sunk in the plate.",
        "Square curve levers in the front wall.",
    ],
)
P.play = [
    "PH/LINE or DVS lever: chooses the input of each channel.",
    "TRIM, HI, MID, LOW: level and three-band EQ.",
    "HIGH PASS / LOW PASS slider: filter of the channel; FILTER REVERSE turns its direction.",
    "PAN sliders move each channel left and right.",
    "CH 1 REVERSE, CH 2 REVERSE and XFADER REVERSE turn the faders round; the three sliders in the front wall set their curves.",
    "CUE MONITOR fades the phones from channel 1 to channel 2; MASTER / CUE switches the phones to the master.",
    "MASTER LEVEL: the meter shows the master in place of the channels.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
