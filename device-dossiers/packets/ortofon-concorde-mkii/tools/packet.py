"""Ortofon Concorde MkII cartridge family: Mix, DJ, Club, Scratch, Digital, and the Elite that shares the body.
Run it with   /home/user/envs/measure/bin/python tools/packet.py   from the packet folder (needs the private raw folder).

Frame: x right, y toward the player (0 = tips of the rear contacts), z up (0 = diamond tip). The cartridge lies in its playing pose: barrel to
the rear, fork with the stylus to the front, finger lift to the right. The axis of barrel and weight ring runs along y at x = 9.0, z = 14.427.
The main unit is the Mix; the other models, one loose stylus and the stylus guard stand beside it every 60 mm (P.extra['units']).

Readings come from the maker's six straight-on renders of the Elite (4000 px, one scale). They were read at 54.5 px/mm (tables marked u) and are
turned to 55.0 px/mm by K1. 55.0 was fixed on round sizes: ring 18.00 x 8.80, barrel length 10.20, key pin 5.00 from the barrel end, groove pitch
0.50. The five MkII models were then proven to be the same body with solved cameras on their own photos."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "ortofon-concorde-mkii"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
K1 = 54.5 / 55
C, ZA = 9.0, 14.427

# ---------------------------------------------------------------------------------------------------------------- 1. SOURCES
s_ = P.source
EL = "ortofon_OrtofonConcordeElite_%d-TransparentBackground-Kopi.png"
for key, n, t in (
    ("E_RIGHT", 3, "straight from the right"),
    ("E_LEFT", 4, "straight from the left"),
    ("E_FRONT", 6, "straight from the front"),
    ("E_REAR", 7, "straight from the rear"),
    ("E_TOP", 8, "straight from above"),
    ("E_BOTTOM", 9, "straight from below"),
    ("E_ANG1", 1, "at an angle, 1"),
    ("E_ANG2", 2, "at an angle, 2"),
    ("E_ANG5", 5, "at an angle, 5"),
):
    s_(key, EL % n, title=f"Maker render: Concorde Elite {t}", tag="photo", tol=0.1)
s_(
    "E_STY1",
    "ortofon_OrtofonStylusConcordeElite_1-TransparentBackground.png",
    title="Maker render: stylus Elite at an angle",
    tag="photo",
    tol=0.1,
)
s_(
    "E_STY3",
    "ortofon_OrtofonStylusConcordeElite_3-TransparentBackground.png",
    title="Maker render: stylus Elite from below",
    tag="photo",
    tol=0.1,
)
for key, f, t in (
    ("MIX_B", "ortofon_CCMIX_bottom.jpg", "Mix from below, 17 megapixels"),
    ("MIX_C", "ortofon_CCMIX_connector.jpg", "Mix from the connector end"),
    ("MIX_F", "ortofon_MixSingle.jpg", "Mix from the front"),
    ("DJ_F", "ortofon_ConcordeDJ.jpg", "DJ from the front"),
    ("DJ_B", "ortofon_ConcordeDJ_1.jpg", "DJ from below"),
    ("DJ_C", "ortofon_ConcordeDJ_2.jpg", "DJ from the connector end"),
    ("CLUB_F", "ortofon_Club_1.jpg", "Club from the front"),
    ("CLUB_B", "ortofon_Club_2.jpg", "Club from below"),
    ("CLUB_C", "ortofon_Club.jpg", "Club from the connector end"),
    ("DIG_F", "ortofon_Digital_3.jpg", "Digital from the front"),
    ("DIG_B", "ortofon_Digital_1.jpg", "Digital from below"),
    ("DIG_C", "ortofon_Digital_2.jpg", "Digital from the connector end"),
    ("SCR_F", "ortofon_CCScratch_single.jpg", "Scratch from the front"),
    ("SCR_B", "ortofon_CCScratch_bottom.jpg", "Scratch from below"),
):
    s_(key, f, title="Maker studio photo: Concorde MkII " + t, tag="photo", tol=0.2)
s_(
    "SCR_C",
    "bopdj_cc_scratch_connector.jpg",
    title="Shop photo: Concorde MkII Scratch from the connector end",
    tag="photo",
    tol=0.3,
)
for key, f, t in (
    ("ST_MIX", "stylus-mix", "Mix"),
    ("ST_DJ", "stylus-dj", "DJ"),
    ("ST_CLUB", "stylus-club", "Club"),
    ("ST_DIG", "stylus-digital", "Digital"),
):
    s_(key, f"ortofon_{f}.jpg", title=f"Maker render: replacement stylus MkII {t} on its own", tag="photo", tol=0.1)
s_(
    "ST_SCR",
    "bopdj_cc_scratch_stylus.jpg",
    title="Shop picture: replacement stylus MkII Scratch on its own",
    tag="photo",
    tol=0.4,
)
s_("DW33", "review_33.jpg", title="Real photo (review): Mix stylus unit alone from below", tag="photo", tol=0.4)
s_("DW35", "review_35.jpg", title="Real photo (review): Club with its clear stylus guard on", tag="photo", tol=0.6)
s_("DW36", "review_36.jpg", title="Real photo (review): finger lift and washer taken off", tag="photo", tol=0.5)
s_("DW37", "review_37.jpg", title="Real photo (review): two finger lifts taken off, windows with pads", tag="photo", tol=0.5)
s_("DW38", "review_38.jpg", title="Real photo (review): Club with the lift taken off", tag="photo", tol=0.5)
s_("DW46", "review_46.jpg", title="Real photo (review): stylus pulled off, generator sleeve", tag="photo", tol=0.5)
s_("GUIDE", "concordemkiiuniversaluserguide_2021_1.pdf", page=4, title="Maker: universal user guide MkII, specifications")
s_(
    "GUIDE2",
    "5-800150-12_User_Guide_DJ_Concorde_MKII_Web_02.pdf",
    page=2,
    title="Maker: user guide MkII, line drawing with the stylus guard",
    tag="drw",
    tol=0.3,
)
s_(
    "FAQ",
    url="https://ortofon.com/pages/dj-faq",
    title="Maker: DJ FAQ (52 mm from stylus tip to headshell cuff, which stylus fits which body)",
    kind="page",
)
s_(
    "ELITE",
    url="https://ortofon.com/products/concorde-elite",
    title="Maker: Concorde Elite product page (weight, cantilever)",
    kind="page",
)
s_("WIKI", url="https://en.wikipedia.org/wiki/Headshell", title="Headshell connector: bayonet barrel 8 mm", kind="page")

# ------------------------------------------------------------------------------------------------- 2. TABLES (u) AND TOOLS
U = lambda T: [(a * K1, b * K1) for a, b in T]
SEAMHW = U(
    [
        (20.28, 5.369),
        (21.94, 4.446),
        (26.89, 4.445),
        (28.54, 4.432),
        (30.19, 4.395),
        (31.84, 4.342),
        (33.5, 4.285),
        (35.15, 4.228),
        (36.8, 4.164),
        (38.45, 4.1),
        (40.1, 4.031),
        (41.75, 3.962),
        (43.4, 3.888),
        (45.06, 3.813),
        (46.71, 3.733),
        (48.36, 3.65),
        (50.01, 3.566),
        (51.66, 3.476),
        (53.31, 3.372),
        (54.96, 3.25),
        (56.61, 3.109),
        (58.27, 2.951),
        (59.92, 2.778),
        (61.57, 2.576),
        (63.22, 2.323),
        (64.4, 2.12),
        (64.87, 1.95),
    ]
)
OUTHW = U(
    [
        (20, 4.21),
        (26.2, 4.21),
        (30, 4.16),
        (40, 3.815),
        (48, 3.48),
        (51.8, 3.33),
        (55, 3.13),
        (58, 2.93),
        (60, 2.75),
        (62, 2.51),
        (63, 2.35),
        (64.75, 2.05),
    ]
)
FACHW = U([(20, 2.72), (30, 2.72), (40, 2.66), (48, 2.525), (52.35, 2.45), (57, 2.29), (60, 2.12), (62, 2.01), (64.75, 1.86)])
LOWHW = U([(20, 3.0), (28.1, 3.0), (40, 2.865), (48.2, 2.715), (53.6, 2.56), (55.9, 3.1), (64.87, 1.9)])
TOPZ = U(
    [
        (20, 19.87),
        (25.65, 19.87),
        (32.33, 17.072),
        (50.68, 9.382),
        (58.02, 6.175),
        (59.39, 5.531),
        (61.69, 4.232),
        (64.26, 2.853),
        (64.87, 2.5),
    ]
)
FACZ = U([(26.7, 19.12), (30, 17.86), (52.35, 8.43), (59.3, 5.4), (64.8, 2.45)])
OUTZ = U([(26.2, 17.8), (51.8, 7.7), (60, 4.38), (63, 3.1), (64.75, 2.38)])
SEAMZ = U([(20, 11.63), (28.5, 11.63), (48.95, 4.28), (55.9, 1.8), (57, 1.66), (64.55, 1.62)])
LOWZ = U([(28.1, 10.17), (48.2, 3.47), (53.6, 1.68), (55.9, 1.6), (64.55, 1.56)])
BOTZ = U([(20, 9.204), (29.24, 9.204), (50.68, 2.313), (53.3, 1.49), (64.55, 1.54)])
LIFTTOP = U(
    [
        (14.5, 21.79),
        (18.1, 25.195),
        (19.1, 26.142),
        (20.1, 27.076),
        (20.6, 27.555),
        (21.1, 27.966),
        (21.6, 28.271),
        (22.1, 28.485),
        (22.6, 28.613),
        (23.1, 28.669),
        (23.6, 28.686),
        (45.0, 28.686),
        (45.4, 28.55),
        (45.54, 28.3),
    ]
)
LIFTBOT = U(
    [
        (16.1, 19.72),
        (17.1, 20.783),
        (18.1, 21.838),
        (19.1, 22.908),
        (20.1, 23.957),
        (21.1, 25.032),
        (21.6, 25.553),
        (22.1, 26.081),
        (22.6, 26.521),
        (23.1, 26.76),
        (23.6, 26.855),
        (24.6, 26.902),
        (25.6, 26.927),
    ]
)
r3 = lambda v: round(float(v), 3)


def I(y, T):
    if y <= T[0][0]:
        return T[0][1]
    for (a, p), (b, q) in zip(T, T[1:]):
        if y <= b:
            return p + (q - p) * (y - a) / (b - a)
    return T[-1][1]


sub = lambda a, b: [p - q for p, q in zip(a, b)]
cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
dot = lambda a, b: sum(p * q for p, q in zip(a, b))
unit = lambda a: [v / math.sqrt(dot(a, a)) for v in a]


def half(a, b, c, inside):
    """half space through three points, the side with the point `inside`: a big box that stands on that plane"""
    n = unit(cross(sub(b, a), sub(c, a)))
    m = [(p + q + t) / 3 for p, q, t in zip(a, b, c)]
    if dot(n, sub(inside, m)) < 0:
        n = [-v for v in n]
    return dict(box=[120, 120, 60], at=m, axis=n)


def edges(hw, zz, y, s):
    return [C + s * I(y, hw), y, I(y, zz)]


def crown(y0, y1, hw, zmid, zside, up):
    """cylinder along the arm that gives the slightly round top (up = 1) or bottom (up = -1) face"""
    m = (y0 + y1) / 2
    sag = max(0.03, abs(I(m, zmid) - I(m, zside)))
    w = I(m, hw)
    R = (w * w + sag * sag) / (2 * sag)
    d = unit([0, y1 - y0, I(y1, zmid) - I(y0, zmid)])
    n = [0, -d[2] * up, d[1] * up]
    c = [C, m - n[1] * R, I(m, zmid) - n[2] * R]
    return dict(cyl=[2 * R, 80], at=[c[i] - 40 * d[i] for i in range(3)], axis=d)


NECK = dict(cyl=[2 * 5.33 * K1, 60], at=[C, 0, 14.53 * K1], axis=[0, 1, 0])


def seg(y0, y1, low="chamfer", facets=True):
    """one length of the arm between two sections: the body inside the planes through its edges"""
    m = (y0 + y1) / 2
    mid = [C, m, (I(m, TOPZ) + I(m, BOTZ)) / 2]
    W = []
    for s in (-1, 1):
        lo = (SEAMHW, SEAMZ) if y0 > 21 else (U([(20, 4.446), (30, 4.446)]), SEAMZ)
        zz = (lambda y: I(y, OUTZ)) if y0 > 25 else (lambda y: 17.8 * K1)
        a, b = [C + s * I(y0, OUTHW), y0, zz(y0)], [C + s * I(y1, OUTHW), y1, zz(y1)]
        W.append(half(a, b, edges(*lo, m, s), mid))
        if facets:
            W.append(half(edges(FACHW, FACZ, y0, s), edges(FACHW, FACZ, y1, s), [C + s * I(m, OUTHW), m, I(m, OUTZ)], mid))
        if low in ("chamfer", "both"):
            W.append(half(edges(LOWHW, LOWZ, y0, s), edges(LOWHW, LOWZ, y1, s), edges(SEAMHW, SEAMZ, m, s), mid))
    if facets:
        W.append(crown(y0, y1, FACHW, TOPZ, FACZ, 1))
    if low == "chamfer":
        W.append(crown(y0, y1, LOWHW, BOTZ, LOWZ, -1))
    elif low in ("flat", "both"):
        W.append(half([C, y0, I(y0, BOTZ)], [C, y1, I(y1, BOTZ)], [C + 1, y1, I(y1, BOTZ)], mid))
    else:
        W.append(dict(NECK))
    return dict(box=[16, y1 - y0, 50], at=[C, m, -10], within=W)


UNITS, HOME = {}, {}


def piece(id, name, kind, solids, box, num_, place=(), inst=None, shown=None, extra=None, dims=None, **kw):
    """declare a part whose solids are written in the axes of its unit and place it in the units named. box = its own limits [x0, x1, y0, y1, z0, z1]"""
    c = ((box[0] + box[1]) / 2, (box[2] + box[3]) / 2, box[4])

    def own(q):
        q = dict(q)
        a = q.get("at") or (0, 0, 0)
        q["at"] = [r3(a[i] - c[i]) for i in range(3)]
        if q.get("axis"):
            q["axis"] = [round(float(v), 5) for v in q["axis"]]
        if q.get("within"):
            q["within"] = [own(o) for o in ([q["within"]] if isinstance(q["within"], dict) else q["within"])]
        for k in ("pts", "side", "xy", "rz", "box", "cyl", "path"):
            if k in q:
                q[k] = [[r3(v) for v in p] if isinstance(p, (list, tuple)) else r3(p) for p in q[k]]
        return q

    n = num_(1.0)
    size = dict(w=num_(box[1] - box[0]), d=num_(box[3] - box[2]), h=num_(box[5] - box[4]))
    P.part(
        id,
        name,
        kind,
        size,
        look=dict(type=kind),
        dims=dims or {},
        profile=dict(
            kind="solids",
            solids=[own(q) for q in solids],
            c=n.c,
            src=n.src,
            tol=n.tol,
            base="lowest point of the piece",
            **(extra or {}),
        ),
        **kw,
    )
    HOME[id] = (c, num_)
    for u in place:
        o = UNITS[u]
        P.place(
            id,
            inst.format(u=u) if inst else f"{u}.{id}",
            num_(o[0] + c[0]),
            num_(o[1] + c[1]),
            num_(o[2] + c[2]),
            parent=u,
            shown=shown,
        )
    return id


def ring_y(rz, y0):
    """something turned round the main axis; its heights run toward the player from y0"""
    return dict(rz=[[r3(a), r3(b)] for a, b in rz], at=[C, y0, ZA], axis=[0, 1, 0])


V = lambda src, how, tol=0.1: lambda v: photo(v, src, how, tol)
G = lambda how, tol=0.3: lambda v: drw(v, "GUIDE2", how, tol)

# ---------------------------------------------------------------------------------------------------------------- 3. BODY
W, D, H = (
    photo(45.13, "E_TOP", "silhouette, left edge of the ring to the tip of the lift", 0.4),
    photo(64.29, "E_LEFT", "silhouette, contact tips to fork tips", 0.5),
    photo(28.42, "E_FRONT", "silhouette, stylus tip to top of the lift", 0.3),
)
P.identity = dict(
    brand="Ortofon",
    model="Concorde MkII (Mix, DJ, Club, Scratch, Digital; Elite)",
    maker="Ortofon A/S",
    category="phono cartridge with built-in headshell (turntable accessory)",
    status="current",
    colours=[
        "Mix black and green",
        "DJ blue and orange",
        "Club black and yellow",
        "Scratch white and black",
        "Digital red and white",
        "Elite black and gold",
    ],
)
P.body(
    W,
    D,
    H,
    est(0, "has no feet: it hangs on the tonearm, z 0 is the stylus tip on the record", 0),
    corner_r=photo(9.0, "E_FRONT", "radius of the weight ring", 0.1),
    published=dict(
        weight_kg=pub(0.0185, "GUIDE"),
        stylus_tip_to_headshell_cuff_mm=pub(52, "FAQ"),
        note="the maker publishes no width, depth or height; the 58 x 18 x 18 mm of our list is wrong except for the ring diameter of 18: without the lift it is 18.0 wide",
    ),
    measured=dict(width_without_lift_mm=photo(18.0, "E_FRONT", "ring", 0.1)),
    feet=dict(count=0),
    engine=dict(
        body_color="#3b3e43",
        face_color="#3b3e43",
        top_color="#3b3e43",
        legend_color="#0f8a45",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
)
PITCH = 60.0
for i, u in enumerate(("mix", "dj", "club", "scratch", "digital", "elite", "stylus", "guard")):
    UNITS[u] = (i * PITCH, 0.0, 0.0)
MODELS = ("mix", "dj", "club", "scratch", "digital", "elite")
PHOTOS = dict(
    mix=("MIX_F", "MIX_B", "MIX_C"),
    dj=("DJ_F", "DJ_B", "DJ_C"),
    club=("CLUB_F", "CLUB_B", "CLUB_C"),
    scratch=("SCR_F", "SCR_B", "SCR_C"),
    digital=("DIG_F", "DIG_B", "DIG_C"),
    elite=("E_ANG1", "E_RIGHT", "E_REAR"),
)
STY = dict(mix="ST_MIX", dj="ST_DJ", club="ST_CLUB", scratch="ST_SCR", digital="ST_DIG", elite="E_STY1")
NAME = dict(mix="Mix", dj="DJ", club="Club", scratch="Scratch", digital="Digital", elite="Elite")
COL = dict(
    mix=dict(
        upper="#3b3e43",
        lower="#393c41",
        lift="#3c3f44",
        stylus="#3b3e43",
        ring="#8f8c89",
        barrel="#959290",
        insert="#4a4745",
        print="#0f8a45",
        metal="polished gunmetal, fine turned lines",
    ),
    dj=dict(
        upper="#1668a8",
        lower="#ee8b42",
        lift="#ee8b42",
        stylus="#1668a8",
        ring="#c9d1d8",
        barrel="#bcc6ce",
        insert="#ee8b42",
        print="#e58a3a",
        metal="satin silver",
    ),
    club=dict(
        upper="#3d4046",
        lower="#ecec08",
        lift="#f2f008",
        stylus="#3d4046",
        ring="#3f464e",
        barrel="#2b3038",
        insert="#ecec08",
        print="#c9d34a",
        metal="satin black",
    ),
    scratch=dict(
        upper="#eeeeec",
        lower="#33373c",
        lift="#33373c",
        stylus="#eeeeec",
        ring="#363c44",
        barrel="#30363d",
        insert="#33373c",
        print="#1a1b1f",
        metal="satin black",
    ),
    digital=dict(
        upper="#cf3b36",
        lower="#e6e5e6",
        lift="#d13c37",
        stylus="#cf3b36",
        ring="#ced6de",
        barrel="#c3cdd6",
        insert="#e6e5e6",
        print="#f2f2f2",
        metal="satin silver",
    ),
    elite=dict(
        upper="#0c0c0d",
        lower="#0c0c0d",
        lift="#131314",
        stylus="#c6a15a",
        ring="#0d0d0e",
        barrel="#0c0c0c",
        insert="#111112",
        print="#b8955a",
        metal="satin black",
    ),
)
# the line in the side view where the upper shell meets the lower one (y, z), and the slanted joint with the stylus unit
SEAM = [(28.55, 11.63), (46.0, 5.55), (46.75, 5.36), (47.2, 5.35), (47.75, 5.93), (50.65, 9.3), (56.0, 15.78)]
SPL = [(52.4 * K1, 8.55 * K1), (48.0 * K1, 3.22 * K1)]
GAP = 0.05
upper_cut = [[y * K1, z * K1 - GAP] for y, z in [(10, 11.63)] + SEAM] + [[70, 60], [80, 60], [80, -20], [10 * K1, -20]]
lower_cut = [[y * K1, z * K1] for y, z in [(10, 11.63)] + SEAM] + [[56 * K1, 60], [10 * K1, 60]]
split = lambda front, g: dict(
    half(
        [C, SPL[0][0] + g, SPL[0][1]],
        [C, SPL[1][0] + g, SPL[1][1]],
        [C + 1, SPL[1][0] + g, SPL[1][1]],
        [C, 60 if front else 30, 5],
    ),
    cut=True,
)
FLARE = [(0, 0), (6.68, 0), (6.68, 0.18), (6.2, 0.3), (5.72, 0.73), (5.47, 1.05), (5.345, 1.46), (0, 1.46)]
arm = [
    ring_y([(a * K1, b * K1) for a, b in FLARE], 19.86 * K1),
    seg(19.86 * K1, 26.2 * K1, "neck", False),
    seg(26.2 * K1, 29.24 * K1, "neck"),
    seg(29.24 * K1, 40 * K1),
    seg(40 * K1, 54 * K1),
]
YA = 19.86 * K1
# exact sections for a loft: [x from the middle, z] counted clockwise from the top middle, right half only (the left half is its mirror image)
STATIONS = []
for yu in (28.55, 30, 33, 36, 40, 44, 47.0, 49.0, 50.68, 52.4, 53.6, 55, 57, 58.5):
    y = yu * K1
    STATIONS.append(
        dict(
            y=r3(y),
            right_half=[
                [0, r3(I(y, TOPZ))],
                [r3(I(y, FACHW)), r3(I(y, FACZ))],
                [r3(I(y, OUTHW)), r3(I(y, OUTZ))],
                [r3(I(y, SEAMHW)), r3(I(y, SEAMZ))],
            ]
            + ([[r3(I(y, LOWHW)), r3(I(y, LOWZ))]] if yu <= 55 else [])
            + [[0, r3(I(y, BOTZ))]],
        )
    )
TIP_PTS = [
    [r3(a * K1), r3(b * K1)]
    for a, b in (
        (59.42, 0),
        (59.5, 0.68),
        (59.78, 1.08),
        (60.2, 1.33),
        (60.7, 1.48),
        (61.3, 1.58),
        (62, 1.65),
        (63, 1.67),
        (64.85, 1.68),
    )
]
CUT_PTS = [
    (61.87, 0),
    (61.93, 0.48),
    (62.2, 0.88),
    (62.6, 1.13),
    (63.0, 1.3),
    (63.5, 1.41),
    (64.0, 1.48),
    (64.75, 1.53),
    (66, 1.56),
]

GEO = "straight-on maker renders of the Elite, proven on the photos of this model with a solved camera"
for u in MODELS:
    c, (a, b, r), nm = COL[u], PHOTOS[u], NAME[u]
    plastic = dict(material="moulded plastic (est: ABS or similar, the maker does not name it)")
    gloss = "smooth satin black" if u == "elite" else "fine spark texture on the top face, sides and neck almost smooth, satin"
    piece(
        f"upper_shell_{u}",
        f"{nm}: upper body shell with neck",
        "chassis",
        arm + [dict(side=upper_cut, w=40, at=[C, 0, 0], cut=True)],
        [C - 6.62, C + 6.62, YA, 50.35, 5.25, ZA + 6.62],
        V("E_LEFT", "outline, seam and edges"),
        [u],
        colour=c["upper"],
        finish=gloss,
        **plastic,
        extra=dict(exact_loft="P.extra.loft"),
        dims=dict(
            neck_dia=photo(10.56, "E_TOP", "neck behind the ring", 0.1),
            neck_length=photo(5.5, "E_LEFT", "ring front to the bend at the top", 0.15),
            slope_top_deg=photo(22.7, "E_LEFT", "top edge", 0.2),
            slope_bottom_deg=photo(17.8, "E_LEFT", "lower edge", 0.2),
            top_face_w_at_bend=photo(5.39, "E_TOP", "facet edges", 0.1),
            top_face_w_at_stylus=photo(4.86, "E_TOP", "facet edges", 0.1),
            top_crown=photo(0.2, "E_FRONT", "sagitta of the slightly round top face", 0.06),
            side_draft_deg=photo(2, "E_FRONT", "sides lean outward to the seam", 0.5),
            seam_gap=photo(0.05, "E_LEFT", "dark line", 0.03),
            wall=est(1.2, "normal wall of so small a moulding; no picture of the inside", 0.5),
        ),
        detail=[
            "Top face with a very slight crown, one bevel at each side, then a flat side that leans outward to the seam: seven faces above the seam.",
            "The top face starts at the neck with a round line (the neck is a cylinder there).",
            "Print: maker's name on the left side, CONCORDE on the right side.",
        ],
        refs=[
            (a, "colour, top face, seam"),
            (b, "right side and lower edge"),
            ("E_LEFT", "straight side view of the same shape"),
            ("E_TOP", "straight top view of the same shape"),
        ],
        build=[
            "Loft the sections of P.extra.loft from the bend to the stylus joint.",
            "Add the round neck, dia 10.56, with its flare against the ring.",
            "Cut along the seam line and keep the upper part.",
            "Round all outer edges by about 0.2 mm.",
        ],
        unknown=["wall thickness and inside"],
    )
    piece(
        f"lower_shell_{u}",
        f"{nm}: lower body shell with the band in front of the stylus unit",
        "plate",
        arm + [dict(side=lower_cut, w=40, at=[C, 0, 0], cut=True), split(True, -0.02)],
        [C - 6.0, C + 6.0, YA, 51.95, 3.15, 11.52],
        V("E_LEFT", "outline and seam"),
        [u],
        colour=c["lower"],
        finish=gloss,
        **plastic,
        dims=dict(
            band_width=photo(1.72, "CLUB_F", "yellow band on the top face, y 50.20 to 51.92", 0.12),
            joint_slope_deg=photo(50.5, "E_LEFT", "slanted joint", 0.5),
            seam_height=photo(11.52, "E_LEFT", "level part of the seam", 0.1),
            bottom_crown=photo(0.6, "E_FRONT", "sagitta of the round lower face", 0.15),
        ),
        detail=[
            "At the front it rises and runs round the whole arm as a band: the coloured stripe between body and stylus.",
            "Behind, it closes the neck from below up to the ring.",
        ]
        + (["Same black as the upper shell, so only fine dark lines show the joint."] if u in ("mix", "elite") else []),
        refs=[(a, "band and lower edge of the neck"), (b, "whole underside"), ("E_BOTTOM", "straight view from below")],
        build=["Same loft as the upper shell, keep the part below the seam line and the band."],
        unknown=["how both shells are joined: glue or snap, no screw is visible"],
    )
    rr = lambda q: V("E_FRONT", q)
    RING = [(6.90, 0.0), (8.71, 0.0), (9.0, 0.5), (9.0, 8.30), (8.71, 8.80), (6.90, 8.80), (6.90, 0.0)]
    piece(
        f"weight_ring_{u}",
        f"{nm}: weight ring behind the neck",
        "ring",
        [ring_y(RING, 11.05), dict(box=[3.0, 4.62, 12], at=[C + 5.6, 11.05 + 2.2, ZA + 5.6], axis=[1, 0, 1], cut=True)],
        [C - 9, C + 9, 11.05, 19.85, ZA - 9, ZA + 9],
        V("E_LEFT", "width; diameter from the front view"),
        [u],
        material="turned metal (est: steel, brass or aluminium, the maker does not say)",
        colour=c["ring"],
        finish=c["metal"],
        dims=dict(
            dia=photo(18.0, "E_FRONT", "990 px", 0.1),
            width=photo(8.8, "E_LEFT", "484.2 px", 0.08),
            bevel=photo(0.5, "E_LEFT", "both rims, 0.5 long and 0.29 high", 0.05),
            bore_front=photo(13.7, "E_FRONT", "dark gap round the neck flare", 0.2),
            recess_rear_dia=photo(13.73, "E_REAR", "recess for the finger lift ring", 0.2),
            notch_depth=photo(4.6, "E_LEFT", "opening for the arm of the lift, from the rear", 0.2),
            notch_width=photo(3.0, "MIX_C", "just wider than the arm, solved camera", 0.3),
        ),
        detail=[
            "Notch in the rear rim at the upper right, the arm of the finger lift passes through it.",
            "Both rims are bevelled.",
        ],
        refs=[
            (a, "front face, bevel and gap"),
            (r, "rear face with the recess"),
            ("E_LEFT", "straight side view"),
            ("DW38", "ring with the lift taken off"),
        ],
        build=["Turn the ring from its outline.", "Cut the notch 45 degrees to the upper right, 4.6 mm deep from the rear."],
        unknown=["depth of the recess behind the lift ring", "metal"],
    )
    BAR = [(0, 1.0), (2.95, 1.0), (2.95, 0.35), (3.675, 0.0), (3.965, 0.5), (3.965, 11.0), (0, 11.0)]
    pin = [
        dict(rz=[[0, 0], [0.49, 0], [0.49, 5.2], [0.29, 5.4], [0, 5.4]], at=[C, 5.857, 19.86 - 5.4]),
        dict(rz=[[0, 0], [0.4, 0], [0.47, 0.35], [0.47, 1], [0, 1]], at=[C, 5.857, 10.335]),
    ]
    piece(
        f"barrel_{u}",
        f"{nm}: connector barrel with key pin",
        "terminal",
        [ring_y(BAR, 0.855)] + pin,
        [C - 3.965, C + 3.965, 0.855, 11.855, 10.335, 19.86],
        V("E_LEFT", "straight side view"),
        [u],
        material="turned metal, key pin of steel (est)",
        colour=c["barrel"],
        finish=c["metal"],
        dims=dict(
            dia=photo(7.93, "E_LEFT", "436 px; nominal 8.0", 0.08),
            length=photo(10.2, "E_LEFT", "end face to the ring", 0.1),
            end_bevel=photo(0.5, "E_LEFT", "0.5 long, 0.29 high", 0.05),
            key_pin_dia=photo(0.98, "E_TOP", "pin on top", 0.05),
            key_pin_from_end=photo(5.0, "E_LEFT", "middle of the pin", 0.06),
            key_pin_height=photo(1.47, "E_LEFT", "above the barrel", 0.06),
            pin_below=photo(0.13, "E_LEFT", "short end under the barrel", 0.05),
            hollow_dia=photo(5.9, "E_REAR", "opening for the insert", 0.15),
        ),
        detail=[
            "Standard bayonet of an SME type tonearm (H-4).",
            "The key pin goes through the barrel and shows as a small stub underneath.",
        ],
        refs=[
            (r, "barrel, pin and end face"),
            ("MIX_C", "largest picture of the connector"),
            ("E_LEFT", "straight side view"),
            ("WIKI", "the standard bayonet"),
        ],
        build=["Turn the barrel.", "Add the pin on top and its stub below."],
        standard="SME / H-4 headshell bayonet",
    )
    piece(
        f"insert_{u}",
        f"{nm}: insulating insert that holds the contacts",
        "plate",
        [ring_y([(0, 0), (2.9, 0), (2.9, 1.2), (0, 1.2)], 1.05)],
        [C - 2.9, C + 2.9, 1.05, 2.25, ZA - 2.9, ZA + 2.9],
        V("MIX_C", "solved camera", 0.15),
        [u],
        colour=c["insert"] if u not in ("dj", "club", "digital") else "#4a4745",
        finish="fine texture",
        **plastic,
        detail=["Sits about 0.2 mm behind the end of the barrel with a dark gap round it."],
        refs=[(r, "insert between the gold contacts"), ("E_REAR", "straight rear view"), ("MIX_C", "texture and gap")],
        build=["Disc with four holes for the contacts."],
    )
    # finger lift
    GR = [(43.0 - i * 0.504) * K1 for i in range(35)]
    bot = lambda x: (26.927 + (x / K1 - 25.6) * (27.45 - 26.927) / (45.2 - 25.6)) * K1
    low = [[45.54 * K1, 27.75 * K1], [45.3 * K1, 27.48 * K1]]
    for g in GR:
        low += [[g + 0.2, bot(g + 0.2)], [g, bot(g) + 0.18], [g - 0.2, bot(g - 0.2)]]
    prof = [[x, z] for x, z in LIFTTOP] + low + [[x, z] for x, z in LIFTBOT[::-1]]
    arm_in = [
        [C + 3.3, ZA + 5.1],
        [C + 5.0, ZA + 7.15],
        [15.0 * K1, 22.26 * K1],
        [16.6 * K1, 20.25 * K1],
        [C + 7.1, ZA + 4.7],
        [C + 5.2, ZA + 2.8],
    ]
    fy = lambda x: (18.07 - (x / K1 - 18) * (18.07 - 17.153) / 26.6) * K1
    ry = lambda x: (11.38 + (x / K1 - 18) * (12.306 - 11.38) / 26.6) * K1
    tipx = 45.54 * K1
    arc = lambda cx, cy, a0, a1: [
        [cx + 0.9 * math.cos(math.radians(a0 + (a1 - a0) * i / 5)), cy + 0.9 * math.sin(math.radians(a0 + (a1 - a0) * i / 5))]
        for i in range(6)
    ]
    plan_ = (
        [[15.5, ry(15.5)]] + arc(tipx - 0.9, ry(tipx) + 0.9, -90, 0) + arc(tipx - 0.9, fy(tipx) - 0.9, 0, 90) + [[15.5, fy(15.5)]]
    )
    piece(
        f"finger_lift_{u}",
        f"{nm}: finger lift with its ring",
        "lever",
        [
            ring_y([(5.0, 0), (6.69, 0), (6.69, 4.7), (5.0, 4.7), (5.0, 0)], 10.89),
            dict(pts=arm_in, d=4.3, at=[0, 11.31 + 2.15, 0]),
            dict(pts=prof, d=30, at=[0, 14.6, 0], within=[dict(xy=plan_, h=60, at=[0, 0, 0])]),
        ],
        [C - 6.69, tipx, 10.89, 17.95, ZA - 6.69, 28.42],
        V("E_FRONT", "outline from the front, width from above", 0.15),
        [u],
        colour=c["lift"],
        finish="fine texture, satin",
        **plastic,
        dims=dict(
            ring_outer_dia=photo(13.38, "E_REAR", "lift ring", 0.15),
            ring_inner_dia=photo(10.0, "E_REAR", "lift ring", 0.15),
            ring_height=photo(4.7, "E_LEFT", "arm passes the ring over this length", 0.4),
            top_above_axis=photo(14.0, "E_FRONT", "level top of the lift", 0.1),
            thick_at_tip=photo(1.27, "E_FRONT", "level part near the tip", 0.06),
            thick_at_bend=photo(1.74, "E_FRONT", "level part near the bend", 0.06),
            width_at_tip=photo(4.8, "E_TOP", "near the tip", 0.1),
            width_at_bend=photo(6.1, "E_TOP", "near the bend", 0.1),
            groove_count=35,
            groove_pitch=photo(0.4994, "E_FRONT", "35 grooves", 0.005),
            groove_depth=photo(0.18, "E_FRONT", "V-shaped", 0.05),
            tip_corner_r=photo(0.9, "E_TOP", "corners of the tip", 0.1),
            window_length=est(5.5, "two slots in the ring wall, seen at an angle on DW36 and DW37", 1.0),
            window_height=est(1.4, "same pictures", 0.4),
        ),
        detail=[
            "35 small V grooves across the underside of the level part, 0.5 mm apart.",
            "The arm has a step: the rear 4.3 mm go through the notch of the weight ring, the front part lies outside on the ring.",
            "Two narrow slots opposite each other in the wall of the ring, each with a whitish pad inside (est: soft friction pads).",
            "It can be taken off or turned to the other side; on the photos it stands 0 to 2.5 degrees lower and 0.3 to 1.0 mm further back than on the renders: that is play, not another shape.",
        ],
        motion=dict(kind="removable", axis="y", note="slides off to the rear together with the washer"),
        refs=[
            (a, "lift from above"),
            (b, "grooves on the underside"),
            ("DW37", "two lifts on their own"),
            ("E_FRONT", "straight front view"),
        ],
        build=[
            "Draw the profile seen from the front with the 35 grooves and pull it along the depth.",
            "Trim it with the outline seen from above, corners 0.9.",
            "Join the ring, cut two slots, round the edges by 0.2 mm.",
        ],
        unknown=["exact size and place of the two slots"],
    )
    gold = u == "elite"
    STYL = [
        seg(47.6 * K1, 53.6 * K1),
        seg(53.6 * K1, 55.9 * K1, "both"),
        seg(55.9 * K1, 58 * K1, "flat"),
        seg(58 * K1, 61.5 * K1, "flat"),
        seg(61.5 * K1, 64.87 * K1, "flat"),
    ]
    d_ = unit([0, (61.87 - 59.42), (3.42 - 5.5)])
    n_ = [0, -d_[2], d_[1]]
    sc = [C, 59.42 * K1 + n_[1] * 1.98, 5.5 * K1 + n_[2] * 1.98]
    CUT = [
        split(False, 0.03),
        dict(cyl=[3.96, 4.2], at=[sc[i] - 1.1 * d_[i] for i in range(3)], axis=d_, cut=True),
        dict(
            xy=[[C - w * K1, y * K1] for y, w in CUT_PTS[::-1]] + [[C + w * K1, y * K1] for y, w in CUT_PTS[1:]],
            h=20,
            at=[0, 0, -5],
            cut=True,
        ),
        dict(box=[3.32, 3.2, 8], at=[C, 63.0 * K1 + 1.6, 2.72], cut=True),
        dict(cyl=[2.9, 5.0], at=[C, 58.57 * K1, 1.3], axis=[0, 1, 0], cut=True),
        dict(box=[4.61, 3.54, 3.0], r=0.5, at=[9.0, 55.27, 1.0], cut=True),
        half([C, 64.87 * K1, 2.5 * K1], [C, 64.55 * K1, 1.55 * K1], [C + 1, 64.55 * K1, 1.55 * K1], [C, 80, 3]) | dict(cut=True),
    ]
    pocket = dict(
        box=[4.4, 4.3, 14.0],
        r=0.9,
        at=[C, 56.85 - 14.0 * math.cos(math.radians(20)), 3.72 + 14.0 * math.sin(math.radians(20))],
        axis=unit([0, math.cos(math.radians(20)), -math.sin(math.radians(20))]),
        cut=True,
    )
    piece(
        f"stylus_body_{u}",
        f"{nm}: replacement stylus unit, housing with fork",
        "other",
        STYL + CUT + [pocket],
        [C - 3.68, C + 3.68, 47.6, 64.28, 1.48, 8.5],
        V(
            STY[u] if u != "scratch" else "SCR_F",
            "solved camera, 0.04 mm test error on the MkII Digital stylus" if u != "scratch" else "solved camera",
            0.1 if u != "scratch" else 0.2,
        ),
        [u, "stylus"] if u == "mix" else [u],
        colour=c["stylus"],
        finish="gold plated, mirror gloss" if gold else "fine spark texture on top, sides smoother, satin",
        material="plastic, gold plated (maker: gold plated stylus)" if gold else plastic["material"],
        dims=dict(
            fork_gap_top=photo(3.32, "E_TOP", "between the prongs, upper edge", 0.1),
            fork_gap_through=photo(3.0, "E_TOP", "between the prongs, lower edge", 0.1),
            fork_tip_width=photo(4.06, "E_TOP", "over both prongs", 0.1),
            scoop_start_y=photo(58.88, "E_TOP", "rear end of the scoop", 0.1),
            gap_start_y=photo(61.31, "E_TOP", "rear end of the through gap", 0.1),
            window_w=photo(4.61, "E_BOTTOM", "window in the underside", 0.1),
            window_l=photo(3.54, "E_BOTTOM", "window in the underside", 0.1),
            window_corner_r=photo(0.5, "E_BOTTOM", "window", 0.15),
            underside_z=photo(1.52, "E_LEFT", "flat underside above the record", 0.1),
            pocket_w=est(4.4, "must take the generator sleeve", 0.4),
        ),
        detail=[
            "The scoop in the top opens into a gap: the DJ sees the stylus tip between two prongs.",
            "Window in the flat underside, the silver generator sleeve shows through it.",
            "Hollow behind: it slides over the generator sleeve of the body.",
            "The outline of the scoop and the gap: P.extra.stylus_outlines.",
        ],
        motion=dict(kind="removable", axis="along the arm, about 20 degrees down", note="pull forward and down to replace"),
        refs=[
            (STY[u], "the stylus unit on its own"),
            (a, "on the cartridge, with its sign"),
            ("DW33", "a real one from below"),
            ("E_STY3", "same shape from below"),
        ],
        build=[
            "Loft the front sections of P.extra.loft.",
            "Cut the slanted joint, the scoop, the gap, the half-round channel from below and the window.",
            "Hollow it from behind for the generator sleeve.",
            "Round the outer edges by 0.15 mm.",
        ],
        unknown=["inside of the pocket"],
    )

# shared small pieces
piece(
    "contact_pin",
    "Gold contact with domed tip",
    "terminal",
    [ring_y([(0, 0), (0.33, 0.05), (0.6, 0.17), (0.78, 0.31), (0.857, 0.43), (0.857, 1.4), (0, 1.4)], 0.0)],
    [C - 0.857, C + 0.857, 0, 1.4, ZA - 0.857, ZA + 0.857],
    V("E_REAR", "dome from the side views", 0.05),
    material="brass, gold plated (est)",
    colour="#e3bf6c",
    finish="polished gold",
    dims=dict(
        dia=photo(1.71, "E_REAR", "contact", 0.05),
        pitch=photo(2.42, "E_REAR", "both ways", 0.05),
        sticks_out=photo(0.85, "E_LEFT", "beyond the barrel end", 0.05),
        dome=photo(0.43, "E_LEFT", "round part", 0.05),
    ),
    refs=[("MIX_C", "four contacts, close"), ("E_REAR", "straight rear view"), ("DW36", "real unit")],
    build=["Turn the domed pin, place four at 1.21 mm beside and above the axis."],
    detail=["Four contacts of the standard cartridge bayonet, two pairs."],
)
for u in MODELS:
    o, (c, n) = UNITS[u], HOME["contact_pin"]
    for sx, a in ((-1, "l"), (1, "r")):
        for sz, b in ((1, "top"), (-1, "bottom")):
            P.place(
                "contact_pin",
                f"{u}.contact_{b}_{a}",
                n(o[0] + c[0] + sx * 1.21),
                n(c[1]),
                n(c[2] + sz * 1.21),
                parent=f"{u}.barrel_{u}",
            )
piece(
    "root_collar",
    "Bright collar round the root of the barrel",
    "ring",
    [ring_y([(3.97, 0), (4.72, 0), (5.0, 0.3), (5.0, 1.0), (3.97, 1.0), (3.97, 0)], 11.0)],
    [C - 5, C + 5, 11.0, 12.0, ZA - 5, ZA + 5],
    V("MIX_C", "solved camera", 0.2),
    MODELS[:5],
    material="turned metal",
    colour="#a8a5a4",
    finish="polished",
    detail=[
        "The finger lift ring slides over it. Black on Club, Scratch and Elite, silver on DJ and Digital, gunmetal on the Mix."
    ],
    refs=[
        ("MIX_C", "bright rim between barrel and lift ring"),
        ("DIG_C", "same place on the Digital"),
        ("E_REAR", "straight rear view"),
    ],
    build=["Turn a short collar with a bevel."],
    unknown=["whether barrel and collar are one piece"],
)
piece(
    "washer",
    "Loose thin washer behind the finger lift",
    "ring",
    [dict(rz=[[5.0, 0], [6.75, 0], [6.75, 0.3], [5.0, 0.3], [5.0, 0]], at=[C + 40, 5, 0])],
    [C + 40 - 6.75, C + 40 + 6.75, 5 - 6.75, 5 + 6.75, 0, 0.3],
    lambda v: est(v, "seen at an angle beside the lift on DW36; it must fit the recess of the ring", 0.4),
    ["stylus"],
    shown=False,
    material="black plastic or rubber (est)",
    colour="#1a1a1b",
    finish="matt",
    refs=[("DW36", "washer beside the lift"), ("DW38", "lift taken off")],
    build=["Flat ring."],
    unknown=["thickness", "in front of or behind the lift ring"],
)
tilt = unit([0, math.cos(math.radians(20)), -math.sin(math.radians(20))])
piece(
    "generator_sleeve",
    "Generator of the body: metal sleeve the stylus unit slides over",
    "terminal",
    [dict(box=[4.2, 4.2, 13.4], r=0.9, bevel=0.5, at=[C, 56.75 - 13.4 * tilt[1], 3.75 + 13.4 * abs(tilt[2])], axis=tilt)],
    [C - 2.1, C + 2.1, 43.4, 57.5, 1.78, 10.4],
    lambda v: photo(v, "DW46", "stylus pulled off; scale from the body beside it", 0.5),
    MODELS,
    material="tinned or nickel-plated shield (est)",
    colour="#b9b8ae",
    finish="satin silver",
    dims=dict(sticks_out=photo(6.3, "DW46", "beyond the slanted joint", 0.5), corner_r=photo(0.9, "DW46", "front corners", 0.3)),
    detail=[
        "Shows through the window in the underside of the stylus unit.",
        "A small oblong mark is on its side near the joint.",
    ],
    refs=[
        ("DW46", "stylus pulled off, both generations side by side"),
        ("MIX_B", "seen through the window", [850, 3900, 1150, 4250]),
    ],
    build=[
        "Box 4.2 x 4.2 mm (4.5 read on a slightly unsharp photo, 4.2 fits the stylus unit) with rounded front corners, tilted 20 degrees down."
    ],
    unknown=["opening at the front end for the stylus magnet"],
)
CY = lambda q, tol=0.06: V("E_LEFT", q, tol)
piece(
    "suspension",
    "Rubber suspension disc of the stylus",
    "other",
    [dict(cyl=[2.4, 0.8], at=[C, 57.95, 2.9], axis=[0, 0.88, -0.47])],
    [C - 1.2, C + 1.2, 57.4, 59.2, 1.5, 3.95],
    V("E_BOTTOM", "dark disc at the root of the cantilever", 0.2),
    MODELS + ("stylus",),
    material="rubber (est)",
    colour="#5c564c",
    finish="translucent, dull",
    detail=["Black on the Elite, translucent amber grey on the real Mix."],
    refs=[("DW33", "real one, translucent"), ("E_STY3", "same place on the Elite")],
    build=["Disc square to the cantilever."],
)
TUBE = [[C, 58.05, 2.67], [C, 60.35, 1.47], [C, 61.2, 1.02], [C, 61.75, 0.72], [C, 62.1, 0.56]]
piece(
    "cantilever",
    "Cantilever: aluminium tube, pressed flat at the front",
    "other",
    [
        dict(path=TUBE, dia=0.743),
        dict(box=[0.89, 1.45, 0.12], r=0.05, at=[C, 61.8, 0.33]),
        dict(box=[0.12, 1.45, 0.29], at=[C - 0.385, 61.8, 0.33]),
        dict(box=[0.12, 1.45, 0.29], at=[C + 0.385, 61.8, 0.33]),
    ],
    [C - 0.445, C + 0.445, 57.8, 62.53, 0.33, 3.0],
    CY("solved scale; from below for the width"),
    MODELS + ("stylus",),
    material="aluminium-magnesium tube (published for the Elite)",
    colour="#c9c9c9",
    finish="bright metal",
    dims=dict(
        tube_dia=photo(0.743, "E_BOTTOM", "tube", 0.03),
        published_dia=pub(0.75, "ELITE"),
        slope_deg=photo(28, "E_LEFT", "tube down to the record", 1),
        plate_w=photo(0.89, "E_BOTTOM", "flat front end", 0.04),
        plate_h=photo(0.29, "E_LEFT", "flat front end", 0.05),
    ),
    detail=[
        "The front end is pressed into a small trough with raised sides and runs level.",
        "On the photos of the five models it looks the same as on the Elite.",
        "Without load it hangs 0.2 to 0.5 mm lower on the photos (Mix, Digital) than drawn here.",
    ],
    refs=[
        ("ST_DIG", "front end of the MkII stylus"),
        ("E_STY1", "large render"),
        ("MIX_B", "real one from below", [520, 4150, 790, 4430]),
    ],
    build=["Bend the tube, flatten the last 1.5 mm to a trough."],
)
for id, nm, txt, who in (
    (
        "tip_spherical",
        "Diamond, spherical (Mix, DJ, Scratch, Digital)",
        "R 18 micrometres",
        ("mix", "dj", "scratch", "digital", "stylus"),
    ),
    (
        "tip_elliptical",
        "Diamond, special elliptical (Club, Elite)",
        "r/R 13/25 micrometres (Club, user guide)",
        ("club", "elite"),
    ),
):
    piece(
        id,
        nm,
        "other",
        [dict(rz=[[0, 0], [0.018, 0.012], [0.06, 0.085], [0.06, 0.4], [0, 0.4]], at=[C, 62.13, 0])],
        [C - 0.06, C + 0.06, 62.07, 62.19, 0, 0.4],
        CY("tip and shank", 0.04),
        who,
        material="diamond",
        colour="#d8d8d2",
        finish="clear, tiny",
        dims=dict(tip=txt, shank=photo(0.12, "E_LEFT", "about 6 px", 0.04)),
        refs=[("GUIDE", "tip shape and radius"), ("E_STY1", "tip in place")],
        build=["Cone with a rounded end, 0.33 mm below the plate."],
    )
# guard: the drawing of the user guide, solved camera
OFF = dict(top=0.5, side=1.0)
gp = lambda y, s: [
    [C + s * (I(y, FACHW) + 0.45), I(y, FACZ) + 0.5],
    [C + s * (I(y, OUTHW) + 0.95), I(y, OUTZ) + 0.45],
    [C + s * (I(y, SEAMHW) + 1.0), I(y, SEAMZ) - 0.4],
]


def gseg(y0, y1):
    m, W = (y0 + y1) / 2, []
    mid = [C, m, (I(m, TOPZ) + I(m, BOTZ)) / 2]
    lowest = max(-0.5, I(m, BOTZ) - 0.8) if y1 <= 53 else -0.5
    pt = lambda y, s, i: [gp(y, s)[i][0], y, gp(y, s)[i][1]]
    for s in (-1, 1):
        W += [
            half(pt(y0, s, 0), pt(y1, s, 0), pt(m, s, 1), mid),
            half(pt(y0, s, 1), pt(y1, s, 1), pt(m, s, 2), mid),
            half(pt(y0, s, 2), pt(y1, s, 2), [C + s * (I(m, LOWHW) if y1 <= 53 else 1.2), m, lowest], mid),
        ]
    W.append(half([C, y0, I(y0, TOPZ) + 0.55], [C, y1, I(y1, TOPZ) + 0.55], [C + 1, y1, I(y1, TOPZ) + 0.55], mid))
    return dict(box=[16, y1 - y0, 40], at=[C, m, -0.5], within=W)


ribs = [
    dict(box=[0.55, 0.4, 2.4], at=[C + s * (I(y, SEAMHW) + 0.85), y, I(y, SEAMZ) - 0.1])
    for s in (-1, 1)
    for y in [44.4 + 0.675 * i for i in range(13)]
]
gb = lambda y: I(y, BOTZ) - 0.8 if y < 53 else -0.5
low_g = [[38, -20], [80, -20], [80, -0.5], [54.6, -0.5], [40.9, 40 * 0 + I(40.9, BOTZ) - 0.8], [38, I(38, BOTZ) - 0.8]]
piece(
    "stylus_guard",
    "Stylus guard: sleeve pushed over the stylus unit and the front of the body",
    "other",
    [g_ | dict(alpha=0.3, colour="#dfe5ea") for g_ in (gseg(40.9, 53), gseg(53, 60), gseg(60, 65.2))]
    + [dict(side=low_g, w=30, at=[C, 0, 0], cut=True), dict(box=[2.6, 12, 4], at=[C, 60, -3], cut=True)]
    + ribs,
    [C - 5.0, C + 5.0, 40.9, 65.2, -0.5, 13.0],
    G(
        "solved camera on the line drawing (0.15 mm), edges 0.5 mm above the top face and 1.0 mm beside the sides of the body",
        0.4,
    ),
    ["guard"],
    material="clear plastic",
    colour="#dfe5ea",
    finish="clear and glossy, slightly milky",
    dims=dict(
        length=drw(24.3, "GUIDE2", "rear edge y 40.9, front end y 65.2", 0.4),
        ribs_per_side=drw(13, "GUIDE2", "counted, last ones close together", 1),
        rib_pitch=drw(0.675, "GUIDE2", "grip on the side", 0.1),
        letters_on_top=drw(16.5, "GUIDE2", "raised word CONCORDE along the top", 1.0),
        wall=est(0.8, "clearance between body and guard edge", 0.3),
        bottom_z=est(-0.5, "must clear the stylus tip; the drawing does not show the underside", 0.6),
    ),
    detail=[
        "Transparent: the band and the sign of the stylus unit show through it.",
        "Raised word CONCORDE on the top face.",
        "A thin raised rim round the rear opening.",
        "Grip of small ribs on both sides.",
        "Follows the taper of the body, closed at the front.",
    ],
    refs=[
        ("DW35", "real guard on a Club, clear plastic", [550, 260, 800, 460]),
        ("GUIDE2", "guard on the cartridge, and pulled off with thumb and finger", [0, 0, 260, 160]),
        ("GUIDE", "text: keep the guard on when the cartridge is not in use"),
    ],
    build=[
        "Offset the body loft by 0.5 mm on top and 1.0 mm at the sides, hollow it, close the front.",
        "Add ribs and the raised word.",
    ],
    unknown=["underside", "thickness of the wall"],
    motion=dict(kind="removable", axis="along the arm"),
    extra=dict(note="drawn as a solid in the Blender check, it is a sleeve"),
)


# --------------------------------------------------------------------------------------------------------------- 4. PRINTING
class Face:
    """a flat face with any two directions of its own (the kit's plane always runs right)"""

    def __init__(s, at, u, v, size, what):
        s.at, s.u, s.v, s.size, s.what, s.lean = at, u, v, size, what, 0.0
        s.n = cross(u, v)  # packet axes are left-handed: right x down gives the side it looks to

    def spot(s, a, b, h=0.0):
        return tuple(s.at[i] + a * s.u[i] + b * s.v[i] + h * s.n[i] for i in range(3))

    def uv(s, x, y, h=0.0):
        d = (x - s.at[0], y - s.at[1], 0)
        return dot(d, s.u), dot(d, s.v)


def face(name, at, u, v, size, src, what, tol=0.15):
    q = P.planes[name] = Face(tuple(at), u, v, size, what)
    P.leans[name] = dict(
        what=what,
        origin_mm=[r3(k) for k in q.at],
        u_axis=[round(k, 6) for k in u],
        v_axis=[round(k, 6) for k in v],
        normal=[round(k, 6) + 0.0 for k in q.n],
        tilt_deg=round(math.degrees(math.acos(max(-1, min(1, q.n[2])))), 1),
        size_uv_mm=[r3(k) for k in size],
        c="photo",
        src=src,
        tol=tol,
    )


def side_pt(y, z, s):
    zo, zs, ho, hs = I(y, OUTZ), I(y, SEAMZ), I(y, OUTHW), I(y, SEAMHW)
    return [C + s * (hs + (ho - hs) * (z - zs) / (zo - zs)), y, z]


def side_face(name, o, s, top, end, size, src, what):
    """top = place (y, z) of the upper left corner as read, end = (y, z) of the upper right corner"""
    a, b = side_pt(*top, s), side_pt(*end, s)
    low = side_pt(top[0], top[1] - 1.5, s)
    u = unit(sub(b, a))
    v = sub(low, a)
    v = unit([p - dot(v, u) * q for p, q in zip(v, u)])
    face(name, [a[0] + o[0], a[1], a[2]], u, v, size, src, what)
    P.planes[name].at = tuple(P.planes[name].spot(0, 0, 0.02))
    P.leans[name]["origin_mm"] = [r3(k) for k in P.planes[name].at]


ICON = json.load(open(f"{P.raw}/work/icons-final.json"))
SIGN = dict(
    mix="record that drips",
    dj="three faders of bars and dots",
    club="cut diamond",
    scratch="record with scratch marks",
    digital="lightning bolt",
    elite="two triangles and a rhombus",
)
ISRC = dict(mix="MIX_F", dj="DJ_F", club="CLUB_F", scratch="SCR_F", digital="DIG_F", elite="E_TOP")
SL = math.atan((9.382 - 6.175) / (58.02 - 50.68))
for u in MODELS:
    o, c = UNITS[u], COL[u]["print"]
    if u != "elite":
        side_face(f"{u}_right", o, 1, (46.1, 8.32), (36.1, 12.25), (10.8, 1.5), "MIX_B", f"{NAME[u]}: right side, word CONCORDE")
        P.text("CONCORDE", None, PHOTOS[u][1], on=f"{u}_right", uv=[0.1, 0.05, 10.65, 1.47], color=c)
        side_face(
            f"{u}_left",
            o,
            -1,
            (39.35, 10.75),
            (45.95, 8.15),
            (7.1, 2.1),
            "CLUB_F",
            f"{NAME[u]}: left side, zone of the maker's name",
        )
        P.brand(None, PHOTOS[u][0], "maker's name", on=f"{u}_left", uv=[0.0, 0.0, 7.1, 2.1])
    else:
        side_face(
            "elite_right", o, 1, (46.5, 7.95), (30.7, 13.2), (16.7, 1.7), "E_RIGHT", "Elite: right side, words CONCORDE ELITE"
        )
        P.text("CONCORDE ELITE", None, "E_RIGHT", on="elite_right", uv=[0.05, 0.1, 16.6, 1.6], color=c)
        side_face(
            "elite_left", o, -1, (39.7, 10.5), (46.9, 7.75), (7.7, 2.1), "E_LEFT", "Elite: left side, zone of the maker's name"
        )
        P.brand(None, "E_LEFT", "maker's name", on="elite_left", uv=[0.0, 0.0, 7.7, 2.1])
    y0 = 52.2
    face(
        f"{u}_top",
        (o[0] + 6.0, y0, I(y0, TOPZ) + 0.02),
        (1.0, 0.0, 0.0),
        (0.0, math.cos(SL), -math.sin(SL)),
        (6.0, 7.0),
        ISRC[u],
        f"{NAME[u]}: top face of the stylus unit, sign",
    )
    for q in ICON[u]:
        L = [[r3(x - 6.0), r3((y - y0) / math.cos(SL))] for x, y in q["pts"]]
        bx = [min(p[0] for p in L), min(p[1] for p in L), max(p[0] for p in L), max(p[1] for p in L)]
        P.print(
            "printed_icon",
            None,
            ISRC[u],
            on=f"{u}_top",
            uv=bx,
            icon=SIGN[u] + (" (opening in the sign, body colour)" if q["hole"] else ""),
            outline_uv=L,
            color=COL[u]["stylus"] if q["hole"] else ("#0b0b0c" if u == "elite" else c),
        )

# ------------------------------------------------------------------------------------------------------------ 5. PROOF AND WORDS
P.check("barrel diameter against the nominal bayonet", 7.93, tp(8.0, "WIKI"), "WIKI", 1.0)
P.check("stylus tip to the cuff of the headshell (barrel root)", 51.24, pub(52, "FAQ"), "FAQ", 2.0)
P.check("cantilever tube diameter", 0.743, pub(0.75, "ELITE"), "ELITE", 1.5)
for key, n in (
    ("ST_DIG", "stylus"),
    ("MIX_F", "mixfront"),
    ("SCR_F", "scratch"),
    ("CLUB_F", "club"),
    ("DIG_F", "digital"),
    ("MIX_C", "connector"),
    ("MIX_B", "bottom"),
    ("DJ_F", "djfront"),
):
    P.camera_file(key, f"work/cam-{n}.json")
P.gaps = [
    "The maker publishes no overall size. The scale was fixed on round sizes in the straight renders (ring 18.00, width 8.80, barrel 10.20, pin 5.00, groove pitch 0.50). The three published sizes ask for 0.9 to 1.5 % more, so every size may be up to 1 % too small as a whole; the shape itself is good to 0.1 mm.",
    "Size in the list (58 x 18 x 18 mm): only the ring diameter is right. Measured 64.3 long, 45.1 wide with the finger lift (18.0 without) and 28.4 high from the tip to the lift.",
    "Shapes were read on the renders of the Elite. That the five MkII models are the same body was tested with a solved camera on photos of each: 0.04 to 0.3 mm. Small differences below that would not be seen.",
    "A cartridge has no panel, no controls, no feet and no screws: rules for those do not apply. The upper shell stands in for the case, the models stand side by side as units (P.extra.units).",
    "Signs and words are given on flat planes; project them onto the slightly round top face (crown 0.2 mm) and, for the Mix and Scratch records, over the bevel at the left. The signs on the real units are 10 to 15 % larger than on the maker's stylus renders; the real size is used.",
    "Stylus guard: size from the maker's line drawing with a solved camera (0.15 mm), colour and material from one real photo; its underside and wall are not shown anywhere.",
    "Inside: no picture of an opened body; coils, magnets and wall thickness are unknown. The generator sleeve is measured on one real photo only.",
    "Cantilever, suspension and diamond: the diameter is published for the Elite only; for the other five it is taken over because pictures look the same.",
    "Metal of ring and barrel is not named by the maker.",
    "looked for pictures on: ortofon.com, bopdj.com, djworx.com, djkit.com, henleyaudio, Yahoo Auctions Japan, the shops of fetch.py search; thomann.co.uk, musicstore.de, zzounds.com, americanmusical.com and analogplanet.com turned the tool away.",
]
P.brief = dict(
    summary="A one-piece cartridge and headshell 64 mm long: bayonet barrel, metal weight ring of 18 mm, a slim faceted arm that slopes 22.7 degrees down and ends in a two-pronged stylus unit, with a grooved finger lift at the right; six colour versions of one body.",
    start_from="Nothing measured so far shares its shape; it plugs into the bayonet of any measured S-arm (plx-500, sl-1200).",
    new_shapes=[
        "faceted arm (loft in P.extra.loft)",
        "stylus unit with scoop and fork",
        "finger lift with ring",
        "bayonet barrel with contacts",
        "stylus guard",
    ],
)
P.play = [
    "The arm lowers it until the diamond (z 0) touches the record; the underside stays 1.5 mm above the groove.",
    "The stylus unit pulls off forward and down.",
    "The finger lift comes off to the rear or turns to the other side.",
]
SPEC = lambda tip, r, f, rng, mv: dict(
    tip=tip, tip_radius_um=r, tracking_force_g=f, tracking_range_g=rng, output_mV=mv, weight_g=18.5
)
SP = dict(
    mix=SPEC("spherical", "R 18", 3, "2-4", 6),
    dj=SPEC("spherical", "R 18", 4, "3-5", 6),
    club=SPEC("special elliptical", "r/R 13/25", 3, "2-4", 8),
    scratch=SPEC("spherical", "R 18", 4, None, 10),
    digital=SPEC("spherical", "R 18", 4, None, 10),
    elite=dict(tracking_force_g=3, weight_g=18.5, cantilever="750 um aluminium-magnesium", tip="see product page"),
)
P.extra["variants"] = [
    dict(
        id=u,
        name="Concorde MkII " + NAME[u] if u != "elite" else "Concorde Elite",
        colours=COL[u],
        sign=SIGN[u],
        photos=list(PHOTOS[u]),
        stylus_picture=STY[u],
        specs=SP[u],
        specs_source="GUIDE" if u != "elite" else "GUIDE2 (force), ELITE",
    )
    for u in MODELS
]
P.extra["units"] = [
    dict(
        id=u,
        name=NAME.get(u, {"stylus": "loose replacement stylus (Mix)", "guard": "stylus guard on its own"}.get(u)),
        x0=UNITS[u][0],
        y0=0,
        z0=0,
        pieces=[i["id"] for i in P.items if i["id"].startswith(u + ".")],
    )
    for u in UNITS
]
P.extra["loft"] = dict(
    what="exact sections of the arm and stylus unit for a loft: y along the unit, then the right half as [x from the middle x = 9.0, z above the record] from the top middle round to the bottom middle; mirror it for the left half. First and last pair are the middle of the slightly round top and bottom faces",
    src="E_LEFT, E_TOP, E_BOTTOM",
    tol_mm=0.1,
    sections=STATIONS,
    seam_y_z=[[r3(y * K1), r3(z * K1)] for y, z in SEAM],
    stylus_joint_y_z=[[r3(a), r3(b)] for a, b in SPL],
    edge_round_mm=0.2,
)
P.extra["stylus_outlines"] = dict(
    what="half widths [y, half width] seen from above",
    scoop_upper_edge=TIP_PTS,
    gap_through=[[r3(a * K1), r3(b * K1)] for a, b in CUT_PTS],
    src="E_TOP",
    tol_mm=0.1,
)
P.extra["compatibility"] = (
    "MkI and MkII styli do not fit each other's bodies; styli within the MkII series fit every MkII body (maker's FAQ)."
)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
