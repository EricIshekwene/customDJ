"""Vestax Handy Trax packet.  Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
No drawing of the maker exists.  The top: four photos solved together on the published width of 370 mm.  Ends, lid and underside: one solved photo each.
Heights count from the desk; the top face lies at 56.7; with the lid on that gives 96.1 mm, published 97."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "vestax-handy-trax"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
f2 = lambda v: round(float(v), 2)
# ==== 1. SOURCES
P.source(
    "AVW",
    url="https://av.watch.impress.co.jp/docs/news/167824.html",
    title="News of 28 April 2009: the USB version in the same case, 370 x 260 x 97 mm, 77 mm speaker",
    kind="page",
)
P.source(
    "ZZ",
    url="https://www.zzounds.com/pagearea--61/item--VESHANDYTRAX",
    title="Shop page of the first version: 370 (W) x 97 (H) x 260 (D) mm, 2.5 kg, 33 1/3, 45 and 78, AC 12 V",
    kind="page",
)
P.source("GZ", url="https://www.gizmodo.jp/article/satomivestax_1/", title="News of 18 December 2006", kind="page")
P.source("KAB", url="https://www.kabusa.com/handytrax.htm", title="Shop page: 14.5 x 10.2 x 3.8 inch, 5.5 lb", kind="page")
Y = "yimg_i-img1200x900-1798443554"
for k, f, t in (
    ("K", "marktplaats_ec4520cb-ba9f-4639-883f-57f3440ed010", "Real unit, top, nearly straight, a 7 inch record on it"),
    ("O", Y + "4395woicuv34223", "Real unit, top at an angle"),
    ("S", Y + "4395w5xqhk87051", "Real unit, open, lid behind it"),
    ("E", "marktplaats_2a755f75-eee9-41ed-973b-8e5f101f59d9", "Real unit, closed, right end straight"),
    ("U", "marktplaats_98c3f736-2720-4def-9b21-d59364e5245c", "Real unit, underside straight"),
    ("QL", Y + "385233fnly36", "Real unit, closed, rear and left end"),
    ("QR", Y + "40149lg47o53667", "Real unit, closed, front and right end"),
    ("LID", Y + "41221oomay24041", "Real unit, closed, from above"),
    ("SOCK", "marktplaats_3d6b5f91-58ed-4ab1-b2c5-831aabe3d93c", "Real unit, rear right corner with plugs in"),
    ("CORN", "marktplaats_416dcee8-7bb2-4985-8160-39d71183aa75", "Real unit, rear right corner from above"),
    ("BOTH", "marktplaats_764b8438-3692-4ede-97a9-a8c4f1c998e5", "Real unit, lid taken off"),
    ("HEAD", "marktplaats_74ee207b-6fde-44c5-8e1f-f8acfdcde31e", "Real unit, head from the side"),
    ("GUARD", Y + "4442ajetxi58514", "Real unit, head with needle guard and handle opening"),
    ("BATT", Y + "3213loamai82052", "Real unit, battery box open"),
    ("LABEL", Y + "4848juqep254297", "Real unit, type plate"),
    ("BOT2", Y + "2016tfwagm546", "Real unit, underside at an angle"),
    ("AF", "audiofanzine_vestax-handy-trax-16371", "Maker's picture at an angle"),
    (
        "R",
        "audiofanzine_vestax-handy-trax-usb-blk-135099",
        "Maker's straight top of the USB version in black: same case, other print",
    ),
    ("USBU", "imageflux_2026_12_22_14_42_15", "USB version, underside"),
    ("USBB", "imageflux_2026_12_22_14_42_54", "USB version, battery box"),
    ("USBO", "imageflux_2026_12_22_14_43_07", "USB version, open, inside of the lid"),
    ("USBA", "imageflux_2026_12_22_14_43_15", "USB version, arm and controls close"),
    ("USBP", "imageflux_2026_12_22_14_43_21", "USB version, platter close"),
):
    P.source(k, f"photo/{f}.jpg", title=t, tag="photo", tol=1)
for n, t in (
    ("01", "whole"),
    ("03", "whole"),
    ("04", "whole at an angle"),
    ("05", "latch close"),
    ("06", "head and needle close"),
    ("07", "speed lever, knobs and fader close"),
    ("08", "sockets close"),
    ("15", "spindle close"),
):
    P.source("D" + n, f"photo/djworx_review-vestax-handytrax-{n}.jpg", title="Real unit, " + t, tag="photo", tol=1)
ph = lambda v, src="K+O+S", how="photos solved together on the published width", tol=0.7: photo(f2(v), src, how, tol)
pe = lambda v, how="right end, solved photo", tol=1.0: photo(f2(v), "E", how, tol)
pu = lambda v, how="underside, solved photo", tol=1.2: photo(f2(v), "U", how, tol)
es = est
CREAM, BROWN, BLK, INK, SILV = "#e6e3d6", "#837b76", "#111113", "#6a6c70", "#c6c8ca"
# ==== 2. WHAT IT IS
FOOT, H, W_, D_ = 4.0, 56.7, 370.0, 256.8
CX, CY, ZS, ZB = 185.0, 128.4, H - 12.0, FOOT  # seam, lowest face of the case
W, D = pub(370, "AVW", "width"), ph(D_, "K+O+S+R", "outline of the case; published 260 with the latches", 1)
P.identity = dict(
    brand="Vestax",
    model="Handy Trax",
    maker="Vestax Corporation",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2006, "GZ", "in the news in December 2006; it may have been sold earlier"),
    status="discontinued",
    naming='Show as "in the style of a portable scratch turntable"; never as the maker\'s product.',
    colours=["cream and brown grey"],
)
P.body(
    W,
    D,
    ph(H, "E+AVW", "end photo 52.7 from the lowest face to the line under the lid, plus the pins", 1.2),
    photo(
        FOOT,
        "E+AVW",
        "at most this: the pins do not show over the edge on the end photo; 4.9 would give exactly the published 97",
        1.2,
    ),
    corner_r=ph(0.5, "K", "the corners are cut off at 45 degrees, 9.3 mm", 0.5),
    published=dict(
        width_mm=W,
        depth_mm=pub(260, "AVW", "with the latches on the front"),
        height_mm=pub(97, "AVW", "closed"),
        weight_kg=pub(2.5, "ZZ", "the later USB version is given as 2 kg"),
    ),
    feet=dict(count=4, dia_mm=pu(8.0), how="moulded pins"),
    engine=dict(body_color=BROWN, face_color=CREAM, top_color=CREAM, legend_color=INK, top_roughness=0.5, top_metalness=0.05),
)
P.materials = [
    dict(
        part="top, lid", material="ABS", finish="cream with a slight pearl, fine grain; yellows with age", color=CREAM, src="K+QR"
    ),
    dict(part="lower case", material="ABS", finish="brown grey, fine grain", color=BROWN, src="QL+U"),
    dict(part="platter", material="steel or aluminium rim", finish="bright edge", color=SILV, src="O"),
    dict(part="mat", material="rubber", finish="matt black", color="#18181a", src="O+USBP"),
]
P.specs = dict(
    speeds="33 1/3, 45 and 78", drive="belt", speaker="77 mm, built in", power="six D cells or AC 12 V adapter", weight_kg=2.5
)
P.io = [
    dict(panel="right", what="HEADPHONE 3.5 mm", count=1),
    dict(panel="right", what="LINE OUT RCA", count=2),
    dict(panel="right", what="LINE IN 3.5 mm", count=1),
    dict(panel="right", what="AC 12V", count=1),
    dict(panel="right", what="POWER switch", count=1),
]
P.check("depth of the case when its width is 370, with the latches about 3", 259.8, 260, "AVW", 1)
P.check("height of case and lid without feet on the end photo, plus 4 mm pins", 96.1, 97, "AVW", 1.5)
P.check("hand opening, width: top photo against the maker's straight picture", 101.2, 100.5, "R", 1.5)
P.check("middle between the four pins against the middle of the case", 184.8, 185, "AVW", 0.5)
P.check("diameter of the mat: sister unit Korg handytraxx play 176.7", 178.0, 176.7, "KAB", 1.5)
# ==== 3. CASE
# the whole closed body seen from the right end: y from the rear, z above the desk; the ends are bevelled by 9.3 mm all round
LOW = [
    [0.0, -12],
    [1.2, -16.5],
    [4, -22.8],
    [8.5, -29.8],
    [15.5, -36.5],
    [24.6, -42.5],
    [33, -46.8],
    [42, -49.9],
    [50, -51.8],
    [58, -52.7],
    [199, -52.7],
    [207, -51.5],
    [216, -48.9],
    [226, -45.2],
    [236.3, -40.1],
    [243.5, -34.6],
    [249, -28.3],
    [253.2, -21.5],
    [255.9, -15.6],
    [D_, -12],
]
UPP = [
    [D_, 0],
    [256, 3],
    [254.2, 7.3],
    [248.6, 14.8],
    [243, 20],
    [236.3, 24.8],
    [224.5, 30],
    [211.8, 33.7],
    [191, 36.9],
    [165, 38.8],
    [132, 39.4],
    [101, 38.4],
    [74.4, 36.1],
    [55, 32.6],
    [36.9, 27.9],
    [25, 23.5],
    [15.1, 18.2],
    [8.5, 13],
    [3.9, 7.4],
    [1, 3],
    [0, 0],
]
body = lambda c=0.0: [[f2(-(y - CY)), f2(-z)] for y, z in LOW + UPP]
ends = [[9.3, 0], [0, 9.3], [0, 360.7], [9.3, 370.0]]


def shell(z0, z1):
    return dict(xy=body(), inset=ends, axis=[1, 0, 0], at=[-185, 0, f2(-z0)], within=dict(box=[380, 300, f2(z1 - z0)]))


def rr(cx, cy, w, d, r, n=6):
    o = []
    for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        o += [
            [
                f2(cx - CX + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / n))),
                f2(cy - CY + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / n))),
            ]
            for i in range(n + 1)
        ]
    return o


def cutbox(x0, y0, z0, x1, y1, z1, base, **k):
    return dict(
        cut=True,
        box=[f2(x1 - x0), f2(y1 - y0), f2(z1 - z0)],
        at=[f2((x0 + x1) / 2 - CX), f2((y0 + y1) / 2 - CY), f2(z0 - base)],
        **k,
    )


cutcyl = lambda x, y, d, z0, z1, base: dict(cut=True, cyl=[d, f2(z1 - z0)], at=[f2(x - CX), f2(y - CY), f2(z0 - base)])
HX, HY = 185.3, 237.0  # hand opening
SCR = ((27.1, 199.5), (35.0, 45.2), (134, 12.6), (110.5, 228.1), (249.9, 227.9), (350.5, 180.1), (322.0, 86.0), (290.5, 21.0))
B = -52.7
bs = [shell(B, -12), dict(inset=[[3, 0], [0.9, 0.9], [0, 3], [0, 40.7]], w=228.8, d=60, r=4, at=[f2(140.1 - CX), f2(30 - CY), 0])]
bs += [
    dict(cut=True, xy=rr(HX, 233, 106, 31, 15), inset=[[0, -1], [2, 20], [3.2, 41.5]]),
    cutbox(360.2, 6.5, B - 1, 372, 97.2, -11, B),
    cutbox(355.2, 10.5, -28.5, 362, 96.4, -11, B),
    cutbox(367.2, 191.2, -26, 372, 206.8, -11, B),
]


def under(x, y):
    "lowest face of the case at a place, below the top face"
    if y < 60 and 25.7 < x < 254.5:
        return B
    return next(z0 + (z1 - z0) * (y - y0) / (y1 - y0) for (y0, z0), (y1, z1) in zip(LOW, LOW[1:]) if y0 <= y <= y1)


bs += [cutcyl(x, y, 7.7, B - 1, under(x, y) + 9, B) for x, y in SCR] + [
    cutbox(x, y, B - 1, x + 22.6, y + 2.5, B + 3, B, r=1.2)
    for x in (267.4, 299.6, 331.9)
    for y in [f2(157.3 - 8.14 * i) for i in range(8)]
]
bs += [
    cutbox(161.0, -1, B - 1, 244.9, 70.2, B + 2.2, B),
    cutbox(161.0, -1, B - 1, 244.9, 2.2, B + 15, B),
    dict(cut=True, rz=[[4.3, 0], [4.9, 0], [4.9, 1.0], [4.3, 1.0], [4.3, 0]], at=[f2(184.9 - CX), f2(123.4 - CY), -0.1]),
]
P.part(
    "case_bottom",
    "Lower case",
    "chassis",
    dict(w=W, d=D, h=pe(40.7, "from the lowest face to the seam")),
    dims=dict(
        end_bevel=pe(9.3, "all round both ends"),
        screw_well_dia=pu(7.7),
        vent_w=pu(22.6),
        vent_d=pu(2.5),
        vent_pitch=pu(8.14),
        socket_recess_depth=photo(9.8, "U+SOCK", "right edge of the underside", 2),
        battery_hump_w=pu(228.8),
    ),
    look=dict(type="chassis"),
    profile=dict(kind="solids", solids=bs, base="lowest face, 4.0 above the desk", c="photo", src="E+U+QL+QR", tol=1.2),
    material="ABS",
    colour=BROWN,
    finish="brown grey, fine grain",
    printed=[
        dict(text="maker logo and name, sunk letters, x 120 to 241, y 138 to 164: leave blank", src="U"),
        dict(text="six cells drawn in lines with UM-1 1.5V and + -", src="U"),
    ],
    refs=[("E", "end"), ("U", "underside"), ("QL", "rear and hump"), ("QR", "front"), ("SOCK", "socket recess")],
    build=[
        "Pull the end outline along the width, bevel both ends, cut at the seam.",
        "Behind it hangs a square hump with the batteries: its rear wall stands straight.",
        "The rear third of the right end is set back about 10 mm for the sockets.",
    ],
    unknown=["Ribs, motor and wiring inside."],
)
ED = (51.5, 76.6, 101.6, 126.6, 151.6)  # sharp ridges of the four hollows


def hol(y):
    "depth of the hollows below the top face"
    for a, b in zip(ED, ED[1:]):
        if a <= y <= b:
            q = [(0, 0), (0.12, 0.55), (0.3, 1.15), (0.5, 1.6), (0.64, 1.7), (0.78, 1.4), (0.9, 0.75), (1, 0)]
            t = (y - a) / (b - a)
            for (t0, d0), (t1, d1) in zip(q, q[1:]):
                if t0 <= t <= t1:
                    return d0 + (d1 - d0) * (t - t0) / (t1 - t0)
    return 0.0


TB = -12.0
ts = [shell(TB, 0)]
for a, b in zip(ED, ED[1:]):
    yy = [a + (b - a) * t for t in (0, 0.12, 0.3, 0.5, 0.64, 0.78, 0.9, 1)]
    ts.append(
        dict(
            cut=True,
            side=[[f2(y - CY), f2(12 - hol(y) + (0 if 0 < i < 7 else 0.0))] for i, y in enumerate(yy)]
            + [[f2(b - CY), 14], [f2(a - CY), 14]],
            w=351.6,
        )
    )
g = 0.55
ts += [
    cutbox(9.0 - g / 2, 13, -2.3, 9.0 + g / 2, 237, 1, TB),
    cutbox(360.7 - g / 2, 13, -2.3, 360.7 + g / 2, 237, 1, TB),
    cutbox(9, 13 - g / 2, -0.6, 360.7, 13 + g / 2, 1, TB),
    cutbox(9, 237 - g / 2, -0.6, 360.7, 237 + g / 2, 1, TB),
    cutbox(21.3, -1, -2.0, 21.6, 92, 1, TB),
    cutbox(114.3, -1, -0.5, 114.6, 32, 1, TB),
]
PX, PY, AX, AY, QX, QY = 110.2, 123.5, 197.3, 27.0, 271.6, 56.2
ts += [cutcyl(PX, PY, 189.0, -8, 1, TB), cutcyl(AX, AY, 40.4, -6, 1, TB), cutcyl(QX, QY, 20, -6, 1, TB)]
ts += [
    dict(cut=True, xy=rr(HX, HY, 101, 30.7, 15), inset=[[6.0, -1], [5.2, 4], [4.6, 7.5], [2.4, 10.3], [0, 12.2]]),
    cutbox(78.9, -1, -5, 92.1, 8.4, 1, TB),
    cutbox(78.9, 4, -13, 92.1, 8.4, 1, TB),
    cutbox(277.4, -1, -5, 291.3, 8.4, 1, TB),
    cutbox(277.4, 4, -13, 291.3, 8.4, 1, TB),
]
ts += [cutbox(x, 251.6, -13, x + 36.8, 260, 1, TB) for x in (49.7, 283.5)]
ts += [
    dict(cut=True, xy=rr(281.8, 187.4, 24.4, 5.5, 2.7), inset=[[0, 5], [0, 11.4], [-0.5, 12.1]]),
    dict(cut=True, xy=rr(324.9, 218.1, 51.4, 2.3, 1.1), h=8, at=[0, 0, 5]),
]
ts += [
    dict(cut=True, rz=[[0, 9.8], [7.0, 9.8], [8.4, 10.6], [9.25, 12], [9.25, 13], [0, 13]], at=[f2(x - CX), f2(187.0 - CY), 0])
    for x in (309.6, 334.9)
]
P.part(
    "case_top",
    "Top",
    "chassis",
    dict(w=W, d=D, h=pe(12.0, "from the seam to the line under the lid")),
    dims=dict(
        corner_cut=ph(9.3, "K+O+S", "45 degrees"),
        ripple_pitch=ph(25.03, "K", "five ridges"),
        ripple_depth=photo(1.7, "O", "bend of the line beside them", 0.5),
        platter_well_dia=ph(189, "O", "dark gap outside the rim", 1.5),
        adapter_well_dia=ph(40.4, "K+R", "edge", 0.8),
    ),
    look=dict(type="chassis"),
    profile=dict(kind="solids", solids=ts, base="seam, 44.7 above the desk", c="photo", src="K+O+S", tol=0.8),
    material="ABS",
    colour=CREAM,
    finish="cream, fine grain",
    refs=[("K", "straight"), ("O", "angle"), ("SOCK", "ripples and edge"), ("D07", "wells and slots"), ("GUARD", "hand opening")],
    build=[
        "A flat plate 12 mm high with cut corners; a thin groove runs 9 mm inside its sides and 13 to 20 mm inside its long edges.",
        "Four shallow hollows run across it; they meet in sharp ridges.",
        "Knobs and adapter stand in round wells; the hand opening has a wide rounded lip.",
    ],
)
dark = dict(kind="solids", solids=[dict(cyl=[188.6, 0.3])], base="floor of the well", c="est")
P.part(
    "well_floor",
    "Dark floor under the platter",
    "other",
    dict(dia=ph(188.6, "O", "dark gap", 1.5), h=es(0.3, "only darkness is visible", 0.2)),
    look=dict(type="other", style="cylinder"),
    profile=dark,
    material="opening",
    colour="#060607",
    finish="dark",
    refs=[("O", "gap")],
    build=["Only darkness shows in the gap round the platter; motor and belt lie below."],
)
holes = []
for r, (x0, y) in enumerate(
    (
        (269.8, 107.7),
        (269.9, 113.8),
        (269.9, 119.9),
        (270.1, 132.8),
        (270.1, 138.8),
        (270.2, 144.7),
        (270.3, 157.6),
        (270.5, 163.7),
    )
):
    for c in range(13):
        holes.append(
            dict(cyl=[f2(1.5 + 1.1 * (1 - abs(c - 6) / 6)), 0.12], at=[f2(x0 + 6.65 * c - 310), f2(y - 135.7), f2(1.7 - hol(y))])
        )
P.part(
    "speaker_holes",
    "Speaker holes",
    "grille",
    dict(
        w=ph(81.5, "K", "first to last hole"),
        d=ph(57.8, "K", "first to last row"),
        h=ph(1.8, "O", "they follow the hollows", 0.5),
    ),
    dims=dict(
        holes=ph(104, "K", "counted: 8 rows of 13", 0),
        pitch=ph(6.65, "K"),
        hole_dia_end=ph(1.5, "K", "outer columns", 0.3),
        hole_dia_mid=ph(2.6, "K", "middle column", 0.3),
    ),
    look=dict(type="grille", style="holes"),
    profile=dict(kind="solids", solids=holes, base="deepest line of the hollows", c="photo", src="K", tol=0.5),
    material="openings",
    colour="#08080a",
    finish="dark",
    refs=[("K", "straight"), ("USBA", "close")],
    build=[
        "Round holes in rows of 3, 3 and 2; they grow from 1.5 mm at the sides to 2.6 mm in the middle. Cut them, or lay dark discs."
    ],
    unknown=["The 77 mm speaker below is not visible."],
)
P.part(
    "foot",
    "Foot pin",
    "foot",
    dict(dia=pu(8.0), h=photo(FOOT, "E+AVW", "at most this on the end photo", 1.2)),
    look=dict(type="foot"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [3.1, 0], [3.5, 0.4], [4.0, 4.0], [0, 4.0]])],
        base="desk",
        c="photo",
        src="U",
        tol=0.6,
    ),
    material="ABS, moulded with the case",
    colour=BROWN,
    finish="as the case",
    refs=[("U", "four"), ("BOT2", "angle")],
    build=["Short round pin."],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=es(5.5, "dark at the bottom of its well", 1), h=es(2, "usual", 0.5)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.75, 0], [2.6, 1.2], [1.6, 1.9], [0, 2]]),
            dict(box=[3.2, 0.8, 1], at=[0, 0, 1.3], cut=True),
            dict(box=[0.8, 3.2, 1], at=[0, 0, 1.3], cut=True),
        ],
        base="floor of the well",
        c="est",
    ),
    material="steel",
    colour="#2a2a2c",
    finish="black",
    refs=[("U", "eight wells"), ("BATT", "wells")],
    build=["Cross head deep in a well."],
)
dx, dy = 83.2, 69.6
P.part(
    "battery_door",
    "Battery door",
    "panel",
    dict(w=pu(83.2), d=pu(69.6), h=photo(15.0, "QL", "it turns up the rear wall", 2)),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                side=[
                    [-31.8, 0],
                    [34.8, 0],
                    [34.8, 2.1],
                    [-31.4, 2.1],
                    [-32.8, 3.4],
                    [-32.8, 14.9],
                    [-34.8, 14.9],
                    [-34.8, 3],
                    [-33.9, 0.9],
                ],
                w=dx,
            ),
            dict(
                cut=True,
                xy=[
                    [-15, -3],
                    [-15, -12],
                    [-13.5, -18],
                    [-9.5, -22.5],
                    [-4, -25],
                    [4, -25],
                    [9.5, -22.5],
                    [13.5, -18],
                    [15, -12],
                    [15, -3],
                    [14.4, -3],
                    [14.4, -12],
                    [13, -17.7],
                    [9.2, -21.9],
                    [3.9, -24.4],
                    [-3.9, -24.4],
                    [-9.2, -21.9],
                    [-13, -17.7],
                    [-14.4, -12],
                    [-14.4, -3],
                ][::-1],
                h=0.9,
                at=[2.6, 36.5, -0.4],
            ),
        ]
        + [dict(cut=True, box=[f2(22 - 3 * i), 0.7, 0.9], at=[2.6, f2(30 - 5 * i), -0.4]) for i in range(4)],
        base="lowest face",
        c="photo",
        src="U",
        tol=1.2,
    ),
    material="ABS",
    colour=BROWN,
    finish="as the case",
    refs=[("U", "closed"), ("BATT", "taken off"), ("USBB", "box open")],
    build=["Flat door that turns up the rear wall; a half round thumb field with four lines at its inner edge."],
)
P.part(
    "type_plate",
    "Type plate",
    "label",
    dict(w=pu(111.6), d=pu(34.7), h=es(0.1, "sticker", 0.05)),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[111.6, 34.7, 0.1]),
            dict(box=[35, 4.6, 0.04], at=[-22, 11.5, -0.03], colour="#d8d5c8"),
            dict(box=[53, 0.4, 0.04], at=[-27, -8.6, -0.03], colour="#d8d5c8"),
        ],
        base="case",
        c="photo",
        src="U",
        tol=1,
    ),
    material="sticker",
    colour="#101012",
    finish="black, pale print",
    printed=[
        dict(text=t, src="LABEL")
        for t in (
            "MODEL: handy trax",
            "PORTABLE TURNTABLE",
            "MADE IN CHINA",
            "SERIAL NO.",
            "AC12V ~ 300mA",
            "CAUTION RISK OF ELECTRIC SHOCK. DO NOT OPEN",
            "WARNING: SHOCK HAZARD-DO NOT OPEN",
            "AVIS: RISQUE DE CHOC ELECTRIQUE-NE PAS OUVRIR",
        )
    ],
    refs=[("U", "place"), ("LABEL", "close")],
    build=["Black sticker; leave the maker name blank."],
)
# ==== 4. PIECES
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=ph(184.2, "K+O+S+R", "rim fitted on four photos", 0.6), h=es(5.3, "its lower edge is hidden", 1)),
    look=dict(type="turntable_platter", style="plain", rim_color=SILV),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [91.4, 0], [92.1, 0.6], [92.1, 4.6], [91.4, 5.1], [89.6, 5.3], [0, 5.3]])],
        base="lower edge",
        c="photo",
        src="K+O+S",
        tol=0.6,
    ),
    material="metal",
    colour=SILV,
    finish="bright edge",
    refs=[("O", "rim"), ("USBP", "close")],
    build=["Plain disc with a bright rounded rim, sunk into the top."],
)
mat = [
    dict(
        rz=[
            [14.3, 0],
            [89.0, 0],
            [89.0, 1.2],
            [88.6, 1.5],
            [60.0, 1.5],
            [59.5, 1.9],
            [50, 1.9],
            [49.5, 1.5],
            [15.4, 1.5],
            [14.3, 0.2],
            [14.3, 0],
        ]
    ),
    dict(cyl=[28.8, 0.3]),
] + [dict(cut=True, rz=[[r, 1.4], [r + 0.7, 1.4], [r + 0.7, 2.2], [r, 2.2], [r, 1.4]]) for r in (51.3, 53.2, 55.1, 57.0)]
mat += [
    dict(cut=True, box=[13.5, 4.4, 1], at=[f2(72 * math.cos(math.radians(a))), f2(72 * math.sin(math.radians(a))), 1.0], turn=a)
    for a in (-45, 45, 135, 225)
]
P.part(
    "mat",
    "Rubber mat",
    "other",
    dict(dia=ph(178.0, "K+O", "edge", 0.8), h=ph(1.9, "K+O+S", "top 3.6 above the top face", 0.8)),
    dims=dict(
        ring_outer=ph(119, "O", "raised ring", 1),
        ring_inner=ph(100, "O", "raised ring", 1),
        recess_dia=ph(28.8, "O+D15", "round the spindle", 1),
    ),
    look=dict(type="other", style="cylinder"),
    profile=dict(kind="solids", solids=mat, base="platter", c="photo", src="O+USBP", tol=0.6),
    material="rubber",
    colour="#19191b",
    finish="matt black, fine grain",
    refs=[("O", "whole"), ("USBP", "close"), ("D15", "middle"), ("GUARD", "marks")],
    build=["Thin mat with a raised ring of five fine ribs, four sunk bars and a round recess in the middle."],
)
P.part(
    "clip",
    "Spring clip",
    "ring",
    dict(dia=ph(11.6, "D15+O", "against the spindle", 0.8), h=es(0.8, "usual", 0.3)),
    look=dict(type="ring", style="metal"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[3.6, 0], [5.8, 0], [5.8, 0.8], [3.6, 0.8], [3.6, 0]]),
            dict(cut=True, box=[3.4, 4, 2], at=[0, 4.6, -0.5]),
        ],
        base="floor of the recess",
        c="photo",
        src="D15",
        tol=0.6,
    ),
    material="spring steel",
    colour="#b8babd",
    finish="bright",
    refs=[("D15", "close")],
    build=["Open spring clip."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=ph(7.1, "D15", "size of a record hole", 0.2), h=ph(15.2, "O+S", "top 17.1 above the top face", 0.8)),
    look=dict(type="spindle"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [3.55, 0], [3.55, 11.7], [3.3, 13.0], [2.6, 14.2], [1.5, 14.95], [0, 15.2]])],
        base="floor of the recess",
        c="photo",
        src="D15",
        tol=0.5,
    ),
    material="steel",
    colour="#b5b7ba",
    finish="polished",
    refs=[("D15", "close"), ("O", "height")],
    build=["Round pin with a ball end."],
)
P.part(
    "adapter_post",
    "Post for the adapter",
    "other",
    dict(dia=ph(7.0, "K", "against the well", 0.5), h=ph(6.0, "K+O+S", "its top is level with the top face", 0.9)),
    look=dict(type="other", style="cylinder"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [3.5, 0], [3.5, 5.5], [3.0, 6.0], [0, 6.0]]), dict(cut=True, box=[0.9, 8, 2], at=[0, 0, 4.6])],
        base="floor of the well",
        c="photo",
        src="K",
        tol=0.7,
    ),
    material="ABS",
    colour=CREAM,
    finish="as the top",
    refs=[("K", "adapter taken out")],
    build=["Slotted round post."],
)
arc = lambda r, a0, a1, n=10: [
    [f2(r * math.cos(math.radians(a0 + (a1 - a0) * i / n))), f2(r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]
    for i in range(n + 1)
]
cres = arc(15.6, -50, 50) + arc(15.0, 30, -30, 6)
ad = [dict(rz=[[3.6, 0], [18.7, 0], [18.95, 0.3], [18.95, 3.2], [18.5, 3.6], [8.0, 3.6], [7.0, 4.2], [3.6, 4.2], [3.6, 0]])]
win = lambda s: [[f2(s * x), y] for x, y in arc(15.8, -52, 52) + [[7.2, 9.5], [8.6, 5], [9.0, 0], [8.6, -5], [7.2, -9.5]]]
ad += [dict(cut=True, xy=win(s), h=8, at=[0, 0, -2]) for s in (1, -1)]
P.part(
    "adapter",
    "45 adapter",
    "other",
    dict(dia=ph(37.9, "O+S", "edge", 0.5), h=es(4.2, "seen at an angle", 1)),
    look=dict(type="other", style="adapter"),
    profile=dict(kind="solids", solids=ad, base="step of the well", c="photo", src="O+USBA", tol=0.7),
    material="plastic",
    colour=BLK,
    finish="satin black",
    refs=[("O", "in its well"), ("USBA", "close"), ("K", "in use")],
    build=["Flat ring with a hub and two crescent openings."],
)


# controls
def knob():
    s = [
        dict(rz=[[0, 0], [6.4, 0], [6.4, 2.2], [6.1, 2.6], [0, 2.6]]),
        dict(
            pts=[[-6.1, 2.4], [-5.9, 3.0], [-3.6, 4.0], [-0.4, 6.4], [1.4, 9.4], [2.4, 12.2], [5.3, 12.2], [5.9, 2.4]],
            d=12.4,
            within=dict(rz=[[0, 0], [6.3, 0], [6.3, 3], [6.6, 13], [0, 13]]),
            round=0.3,
        ),
    ]
    s += [dict(box=[0.35, 9.6, 0.08], at=[4.2, 0, 12.18], colour="#3b3b3e")]
    return s


P.part(
    "knob",
    "Pitch or tone knob",
    "knob",
    dict(
        dia=ph(12.8, "K+O+S", "foot", 0.5),
        h=ph(12.2, "O+S", "ridge 10 above the top face", 0.9),
        top_dia=ph(9.6, "O+S", "length of the ridge", 0.6),
    ),
    look=dict(type="knob", style="wedge", cap_color=BLK, body_color=BLK, pointer_color="#3b3b3e"),
    profile=dict(kind="solids", solids=knob(), base="floor of its well", c="photo", src="D07+O+S", tol=0.7),
    material="plastic",
    colour=BLK,
    finish="satin black",
    refs=[("D07", "close"), ("USBA", "close"), ("O", "from above")],
    build=["Round foot that runs up into an upright blade: one side falls straight, the other in a hollow curve."],
)
P.part(
    "speed_lever",
    "Speed lever",
    "switch",
    dict(dia=ph(5.4, "O+K", "end", 0.4), h=ph(17.0, "O+S", "end 11.1 above the top face", 0.8)),
    look=dict(type="switch", style="toggle", positions=3),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.7, 0], [2.7, 16.5], [2.3, 17.0], [0, 17.0]])],
        base="inside the slot",
        c="photo",
        src="D07",
        tol=0.6,
    ),
    material="plastic",
    colour=BLK,
    finish="satin black",
    refs=[("D07", "close"), ("O", "from above")],
    build=["Plain round pin in a slot; it slides to 33 1/3, 45 or 78."],
)
cap = [
    dict(
        inset=[[0, 0], [0, 10.5], [1.5, 13.6], [1.8, 13.8]],
        w=22.4,
        d=12.0,
        r=0.5,
        within=dict(side=[[-6, 0], [-6, 1], [-3.5, 13.8], [3.5, 13.8], [6, 1], [6, 0]], w=30),
    ),
    dict(
        box=[22.5, 1.1, 4.2],
        at=[0, 0, 9.68],
        colour="#e8e8e4",
        within=dict(inset=[[-0.05, 0], [-0.05, 10.5], [1.45, 13.65], [1.75, 13.85]], w=22.4, d=12.0, r=0.5),
    ),
]
P.part(
    "level_cap",
    "Level fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(22.4, "K+O", "length"),
            d=ph(12.0, "K", "at its foot", 0.8),
            h=ph(13.8, "O+S", "top 14.8 above the top face", 0.6),
            color=BLK,
            finish="satin black",
            line=True,
            line_color="#e8e8e4",
        )
    ),
    look=dict(type="channel_fader", style="block", cap_color=BLK),
    profile=dict(kind="solids", solids=cap, base="1 mm above the top face", c="photo", src="O+S+D07", tol=0.7),
    material="plastic",
    colour=BLK,
    finish="satin black",
    refs=[("D07", "close"), ("O", "from above"), ("S", "from the front")],
    build=["Tall cap, both long sides lean in, white line over the top and down the ends."],
)
P.part(
    "level_slot",
    "Slot of the level fader",
    "fader_slot",
    dict(w=ph(51.4, "K+O", "both ends", 0.6), d=ph(2.3, "K", "edge", 0.3), h=es(0.1, "dark floor", 0.05)),
    look=dict(type="fader_slot"),
    profile=dict(kind="solids", solids=[dict(box=[51.0, 2.1, 0.1])], base="in the slot", c="photo", src="K", tol=0.5),
    material="opening",
    colour="#050506",
    finish="dark",
    refs=[("K", "straight"), ("D07", "close")],
    build=["Dark floor in the slot."],
)
P.part(
    "speed_slot",
    "Slot of the speed lever",
    "bezel",
    dict(w=ph(24.4, "K+O", "both ends", 0.6), d=ph(5.5, "K", "edge", 0.4), h=es(0.1, "dark floor", 0.05)),
    look=dict(type="bezel"),
    profile=dict(kind="solids", solids=[dict(box=[24, 5.2, 0.1], r=2.4)], base="in the slot", c="photo", src="K", tol=0.5),
    material="opening",
    colour="#050506",
    finish="dark",
    refs=[("K", "straight"), ("D07", "close")],
    build=["Dark floor in the slot."],
)
P.part(
    "lift",
    "Arm lift",
    "lever",
    dict(dia=ph(13.4, "K", "cream foot", 0.7), h=ph(21.4, "K+O+S", "tip on three photos", 0.8)),
    look=dict(type="lever", style="post"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [6.7, 0], [6.7, 5.6], [6.3, 6.0], [4.7, 6.1], [4.7, 10.3], [4.3, 10.8], [0, 10.8]], colour=CREAM),
            dict(rz=[[0, 10.7], [2.6, 10.7], [2.6, 12.2], [1.5, 15.8], [1.15, 20.4], [0.7, 21.2], [0, 21.4]], colour=BLK),
        ],
        base="top face",
        c="photo",
        src="USBA+O",
        tol=0.6,
    ),
    material="ABS foot, rubber tip",
    colour=CREAM,
    finish="cream, black tip",
    refs=[("USBA", "close"), ("K", "from above"), ("O", "angle")],
    build=["Stepped round cream foot with a slim black cone that carries the arm."],
)
# arm
P.part(
    "arm_base",
    "Base of the tone arm",
    "tonearm",
    dict(dia=photo(24, "USBA", "against the drum", 2), h=ph(15, "O+S", "up into the drum", 2)),
    look=dict(type="tonearm_base"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [12, 0], [12, 1.8], [11.4, 2.6], [8.2, 3.0], [7.6, 15], [0, 15]])],
        base="top face",
        c="photo",
        src="USBA+AF",
        tol=2,
    ),
    material="ABS",
    colour=CREAM,
    finish="cream",
    refs=[("USBA", "close"), ("AF", "from the front")],
    build=["Low cream disc with a neck; mostly hidden under the drum."],
)
P.part(
    "arm_drum",
    "Drum of the tone arm",
    "tonearm",
    dict(
        w=ph(27.8, "K+O", "drum", 0.6),
        d=ph(51.5, "K", "drum and rear block", 1),
        h=ph(13.5, "O+S", "from 12.5 to 26 above the top face", 1),
    ),
    look=dict(type="tonearm_body"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [13.5, 0],
                    [13.9, 0.4],
                    [13.9, 12.6],
                    [13.3, 13.3],
                    [9.6, 13.5],
                    [9.6, 12.8],
                    [9.0, 12.8],
                    [9.0, 13.5],
                    [0, 13.5],
                ],
                at=[0, 11.75, 0],
            ),
            dict(
                pts=[[-9.4, 0], [9.4, 0], [9.4, 13], [-9.4, 13]],
                d=30,
                at=[0, -10.5, 0],
                within=dict(
                    side=[
                        [-25.7, 0],
                        [-25.7, 6.2],
                        [-25, 6.9],
                        [-8.6, 12.4],
                        [-8.5, 11.6],
                        [-7.8, 11.6],
                        [-7.7, 12.6],
                        [3, 12.8],
                        [3, 0],
                    ],
                    w=18.6,
                ),
                round=0.5,
            ),
            dict(box=[10, 9, 5.5], at=[0, 21.2, 0]),
            dict(cut=True, cyl=[3.6, 2], at=[14.4, 10, 6.5], axis=[-1, 0, 0]),
            dict(cut=True, cyl=[3.6, 2], at=[-14.4, 10, 6.5], axis=[1, 0, 0]),
        ],
        base="lower edge",
        c="photo",
        src="K+O+USBA+CORN",
        tol=1,
    ),
    material="plastic",
    colour="#161618",
    finish="satin black, fine grain",
    refs=[("K", "from above"), ("USBA", "close"), ("CORN", "rear block"), ("D08", "from the side")],
    build=[
        "Round drum with a ring groove on top; behind it a block whose top falls to the rear, with a thin joint.",
        "Nothing can be set: the arm has no weight.",
    ],
)
P.part(
    "arm_tube",
    "Arm tube",
    "tonearm",
    dict(dia=ph(7.6, "K+O", "edge", 0.5), h=ph(122.0, "K+O+S", "from the drum to the front sleeve", 1.5)),
    look=dict(type="tonearm_tube"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [5.0, 0], [5.0, 13.4], [4.6, 13.8], [3.8, 14], [3.8, 122], [0, 122]])],
        base="at the drum, 13 mm from the pivot",
        c="photo",
        src="K+O+S",
        tol=0.8,
    ),
    material="metal tube, plastic sleeve",
    colour="#1a1a1c",
    finish="satin black",
    refs=[("K", "whole"), ("O", "whole")],
    build=["Straight tube that leaves the drum in a short sleeve."],
)
P.part(
    "arm_sleeve",
    "Front sleeve of the arm",
    "tonearm",
    dict(dia=ph(9.0, "K+O+S", "edge", 0.6), h=ph(14.0, "K+O+S", "up to the head", 1)),
    look=dict(type="tonearm_collar"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [4.5, 0], [4.5, 8.3], [3.9, 8.8], [3.9, 14], [0, 14]])],
        base="135 mm from the pivot",
        c="photo",
        src="K+O+S",
        tol=0.7,
    ),
    material="plastic",
    colour="#161618",
    finish="satin black",
    refs=[("O", "close"), ("GUARD", "close")],
    build=["Short sleeve and a thinner neck."],
)
hs = [
    dict(
        side=[
            [-18, 0],
            [-18, 11.2],
            [-17, 12],
            [-2, 12],
            [18, 9.4],
            [18.4, 8.8],
            [18.4, 5.8],
            [16.4, 5.8],
            [16, 7.2],
            [-3, 7.6],
            [-5.4, 7.0],
            [-5.6, 0],
        ],
        w=14,
        within=dict(xy=[[-5.4, -18.5], [5.4, -18.5], [5.5, 0], [4.3, 18.5], [-4.3, 18.5], [-5.5, 0]], h=14),
    ),
    dict(box=[0.5, 15, 0.3], at=[0, 9, 10.0], colour="#050506", within=dict(side=[[0, 9], [0, 11.8], [18, 9.45], [18, 9]], w=5)),
    dict(xy=[[4.8, -5.5], [7, -4.6], [21.2, -2.9], [22.4, -1.6], [21.6, -0.2], [6, -1.2], [4.8, -1.3]], h=1.5, at=[0, 0, 5.2]),
]
P.part(
    "head_shell",
    "Head",
    "tonearm",
    dict(
        w=ph(27.8, "K+O", "with the finger lift", 1),
        d=ph(36.4, "K+O+S", "rear to front", 1),
        h=photo(12, "D06+O", "against the needle", 1.2),
    ),
    look=dict(type="headshell"),
    profile=dict(kind="solids", solids=hs, base="10.5 above the top face", c="photo", src="D06+O+S", tol=1),
    material="plastic",
    colour="#161618",
    finish="satin black, fine grain",
    refs=[("D06", "close"), ("HEAD", "side"), ("O", "from above")],
    build=[
        "Fixed head, turned in by about 28 degrees: a block at the rear, a thin sloping roof over the cartridge, a slim finger lift at its right."
    ],
)
P.part(
    "cartridge",
    "Cartridge",
    "tonearm",
    dict(
        w=photo(8.2, "D06", "against the head", 0.6),
        d=photo(26, "D06", "against the head", 1.5),
        h=photo(8.5, "D06", "against the head", 1),
    ),
    look=dict(type="cartridge"),
    profile=dict(
        kind="solids",
        solids=[dict(side=[[-13, 8.5], [13, 8.5], [13, 4.8], [2, 3.5], [-4, 0], [-12, 0.8], [-13, 2]], w=8.0, round=0.3)]
        + [
            dict(cyl=[1.0, 3.5], at=[x, -12.8, z], axis=[0, -1, 0], colour="#c9c2ae", metal=True)
            for x in (-1.9, 1.9)
            for z in (3.4, 6.2)
        ],
        base="3.6 above the needle tip",
        c="photo",
        src="D06",
        tol=1,
    ),
    material="plastic",
    colour="#101012",
    finish="gloss black",
    refs=[("D06", "close"), ("HEAD", "side")],
    build=["Black body with four pins at the rear."],
)
P.part(
    "stylus",
    "Needle",
    "tonearm",
    dict(
        w=photo(8.6, "D06", "against the head", 0.5),
        d=photo(20, "D06", "against the head", 1.5),
        h=photo(7.6, "D06", "against the head", 1),
    ),
    look=dict(type="stylus"),
    profile=dict(
        kind="solids",
        solids=[
            dict(side=[[9.6, 7.4], [10, 6.8], [9.6, 4.0], [-4, 1.6], [-10, 4.0], [-6, 7.4]], w=8.6, round=0.3),
            dict(path=[[0, -3, 2.6], [0, 5.5, 1.0], [0, 6.2, 0.5]], dia=0.8, colour="#1b1b1c"),
            dict(rz=[[0, 0], [0.15, 0.4], [0.2, 1.0], [0, 1.1]], at=[0, 6.2, 0], colour="#d8d8d8"),
        ],
        base="needle tip",
        c="photo",
        src="D06",
        tol=1,
    ),
    material="plastic",
    colour="#c8141c",
    finish="clear red",
    refs=[("D06", "close"), ("HEAD", "side")],
    build=["Red carrier under the front of the cartridge."],
)
P.part(
    "needle_guard",
    "Needle guard",
    "other",
    dict(w=ph(16, "K+O", "taken off", 1), d=ph(35, "K", "taken off", 1.5), h=es(10, "over the needle", 2)),
    look=dict(type="other", style="box"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[16, 35, 10], r=1.5, alpha=0.35), dict(cut=True, box=[13.6, 40, 9], at=[0, -3.7, 1.2])],
        base="own lower face",
        c="photo",
        src="K+GUARD",
        tol=1.5,
    ),
    material="clear plastic",
    colour="#cdb98a",
    finish="clear, yellowed",
    refs=[("GUARD", "on the head"), ("K", "beside the head")],
    build=["Clear slip-on cap."],
)
# right end
P.part(
    "socket_plate",
    "Socket plate",
    "panel",
    dict(w=pe(84.5, "visible part"), hgt=pe(16.3, "visible part"), protrude=es(1.2, "usual", 0.5)),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[73.5, 16.2, 1.2], at=[-5.5, 0, 0]), dict(box=[10.5, 16.2, 1.0], at=[36.8, 0, 0], colour=CREAM)],
        base="wall",
        c="photo",
        src="E+D08",
        tol=1,
    ),
    material="plastic",
    colour="#0c0c0e",
    finish="matt black",
    refs=[("D08", "close"), ("E", "straight")],
    build=["Black plate at the bottom of the recess; a cream piece fills its rear end."],
)
ring = [[0, 0], [3.9, 0], [3.9, 0.8], [3.3, 1.2], [1.8, 1.2], [1.8, 0.4], [0, 0.4]]
P.part(
    "jack_35",
    "3.5 mm socket",
    "socket",
    dict(dia=photo(7.8, "D08", "against the RCA sockets", 0.8), protrude=es(1.2, "low ring", 0.6)),
    look=dict(type="jack", style="3.5"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=ring), dict(cyl=[3.5, 0.45], colour="#020203")],
        base="plate",
        c="photo",
        src="D08",
        tol=0.8,
    ),
    material="plastic",
    colour="#151517",
    finish="black",
    refs=[("D08", "two")],
    build=["Black ring with a 3.5 mm hole."],
)
for c, h_ in (("red", "#b01a20"), ("white", "#e6e3da")):
    P.part(
        "rca_" + c,
        f"RCA socket, {c}",
        "socket",
        dict(dia=pe(8.6, "outer ring"), protrude=es(5, "seen from the front", 1.5)),
        look=dict(type="rca", color=h_),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[[0, 0], [4.9, 0], [4.9, 0.6], [4.3, 0.7], [4.3, 5], [3.5, 5], [3.5, 1], [0, 1]],
                    colour="#c9c3b0",
                    metal=True,
                ),
                dict(rz=[[1.7, 0.8], [3.5, 0.8], [3.5, 4.4], [1.7, 4.4], [1.7, 0.8]], colour=h_),
            ],
            base="plate",
            c="photo",
            src="E+D08",
            tol=0.8,
        ),
        material="plated metal",
        colour="#c9c3b0",
        finish="bright",
        refs=[("D08", "close"), ("E", "straight")],
        build=["Usual RCA socket with a coloured insert."],
    )
P.part(
    "ac_jack",
    "AC 12V socket",
    "socket",
    dict(
        w=photo(8.6, "D08", "against the RCA sockets", 1),
        hgt=photo(9.5, "D08", "against the RCA sockets", 1),
        protrude=es(0.6, "nearly level", 0.4),
    ),
    look=dict(type="jack", style="dc"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[8.6, 9.5, 0.6], colour="#17171a"),
            dict(cut=True, cyl=[5.6, 2], at=[0, 0, 0.2]),
            dict(cyl=[2.0, 0.6], colour="#c9c3b0", metal=True),
        ],
        base="plate",
        c="photo",
        src="D08",
        tol=1,
    ),
    material="plastic",
    colour="#17171a",
    finish="black",
    refs=[("D08", "close"), ("E", "pin")],
    build=["Square block with a round hole and a pin."],
)
P.part(
    "power_switch",
    "Power switch",
    "switch",
    dict(w=pe(9.4, "cap"), hgt=pe(5.0, "cap"), protrude=es(3.0, "the cap stands out of its notch", 1)),
    look=dict(type="switch", style="slide", positions=2),
    profile=dict(
        kind="solids", solids=[dict(box=[9.4, 5.0, 3.0], r=0.4)], base="floor of the notch", c="photo", src="E+QR", tol=1
    ),
    material="plastic",
    colour="#0e0e10",
    finish="black",
    refs=[("E", "straight"), ("QR", "angle")],
    build=["Small black cap in a notch of the lower case: toward the sockets is on."],
)
# lid
ls = [
    shell(0, 39.6),
    dict(
        dict(
            xy=[[f2(a * 0.978), f2((b + 0) * 0.945)] for a, b in body()],
            inset=[[9.3, 2.4], [0, 11.5], [0, 358.5], [9.3, 367.6]],
            axis=[1, 0, 0],
            at=[-185, 0, 0],
        ),
        cut=True,
    ),
    dict(cut=True, xy=rr(HX, HY - 1.5, 93, 21, 10), h=60, at=[0, 0, -5]),
] + [cutbox(x, 251.0, -1, x + 36.8, 262, 13, 0) for x in (49.7, 283.5)]
P.part(
    "lid",
    "Lid",
    "other",
    dict(w=W, d=D, h=pe(39.4, "from the line above the sockets to the top")),
    dims=dict(
        wall=es(2.3, "seen at the hand opening", 0.6),
        end_bevel=pe(9.3, "all round both ends"),
        hand_opening_w=photo(93, "LID+S", "against the lid", 3),
        hand_opening_d=photo(21, "LID+S", "against the lid", 3),
    ),
    look=dict(type="chassis", style="lid"),
    profile=dict(kind="solids", solids=ls, base="top face", c="photo", src="E+S+LID", tol=1.5),
    material="ABS",
    colour="#e9ddb0",
    finish="cream, yellowed",
    printed=[dict(text="maker logo and name, red, about 190 x 46 mm in the middle: leave blank", src="S+LID")],
    refs=[("LID", "closed"), ("S", "standing open"), ("BOTH", "taken off"), ("USBO", "inside of the USB lid")],
    build=[
        "Same outline as the case: pull the end curve along the width and bevel both ends. It hangs on two hooks at the rear and lifts off."
    ],
)
P.part(
    "latch",
    "Slide latch",
    "hinge",
    dict(
        w=photo(24.5, "D05+QR", "against its recess of 36.8", 1.5),
        d=es(4, "level with the case", 1),
        h=photo(21, "D05+QR", "against its recess", 1.5),
    ),
    look=dict(type="latch"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[24.5, 3.6, 21], r=0.8), dict(box=[34, 1.6, 4], at=[3, -1, 8.5], colour=CREAM)]
        + [dict(box=[0.7, 0.5, 17], at=[f2(-11 + 1.9 * i), 1.9, 2]) for i in range(4)],
        base="lower edge",
        c="photo",
        src="D05",
        tol=1.5,
    ),
    material="plastic",
    colour="#a5a3a0",
    finish="grey, partly clear",
    printed=[dict(text="OPEN with an arrow, raised", src="D05")],
    refs=[("D05", "close"), ("QR", "two"), ("QL", "rear hooks")],
    build=["Grey slide with four ribs on a cream bar; it moves sideways to open."],
)
# ==== 5. PLACES
pl, put = P.place, P.put
pl("case_bottom", "case", CX, CY, FOOT)
pl("case_top", "top", CX, CY, ZS, parent="case")
for i, (x, y) in enumerate(((32.6, 180.0), (336.9, 180.0), (32.6, 66.5), (336.9, 66.5))):
    pl("foot", f"foot_{i + 1}", pu(x), pu(y), 0, parent="case")
for i, (x, y) in enumerate(SCR):
    pl("case_screw", f"case_screw_{i + 1}", pu(x), pu(y), f2(H + under(x, y) + 9.0), axis=(0, 0, -1), parent="case")
pl("battery_door", "battery_door", pu(202.95), pu(34.9), FOOT + 0.1, parent="case")
pl("type_plate", "type_plate", pu(100.4), pu(39.0), FOOT - 0.1, parent="case")
pl("speaker_holes", "speaker", ph(310), ph(135.7), H - 1.75, parent="top")
pl("well_floor", "deck.well_floor", PX, PY, H - 8, parent="top")
xy = lambda x, y: (ph(x), ph(y))
put("platter", "deck.platter", xy(PX, PY), "deck", "Platter", z_base=H - 3.6)
pl("mat", "deck.mat", PX, PY, H + 1.7, parent="deck.platter")
pl("clip", "deck.spindle_clip", PX, PY, H + 2.0, parent="deck.platter")
put("spindle", "deck.spindle", xy(PX, PY), "deck", "Centre spindle", z_base=H + 1.9)
pl("adapter_post", "adapter.post", ph(AX), ph(AY), H - 6, parent="top")
pl("adapter", "adapter", ph(AX), ph(AY), H - 4.6, parent="top", rot=75)
put("lift", "tonearm.lift", xy(271.3, 96.7), "tonearm", "Arm lift", h_seat=-1.4)
A1, A2 = 28.9, 56.9
ca, sa = math.cos(math.radians(A1)), math.sin(math.radians(A1))
ap = lambda u, v: (ph(QX + u * ca - v * sa, "O+S"), ph(QY + u * sa + v * ca, "O+S"))
dir_ = (f2(-sa), f2(ca), 0)
pl("arm_base", "tonearm.base", ph(QX), ph(QY), H, parent="top")
pl("arm_drum", "tonearm.drum", *ap(0, -11.75), ph(H + 12.5, "O+S", "lower edge", 1), rot=A1, parent="tonearm.base")
pl(
    "arm_tube",
    "tonearm.tube",
    *ap(0, 13),
    ph(H + 18, "K+O+S", "three photos agree at this height", 1),
    axis=dir_,
    parent="tonearm.drum",
)
pl(
    "arm_sleeve",
    "tonearm.sleeve",
    *ap(0, 135.5),
    ph(H + 18, "K+O+S", "three photos agree at this height", 1),
    axis=dir_,
    parent="tonearm.tube",
)
hx, hy = ap(-6.6, 166.5)
cb, sb = math.cos(math.radians(A2)), math.sin(math.radians(A2))
hp = lambda v: (ph(float(hx) - v * sb, "O+S"), ph(float(hy) + v * cb, "O+S"))
pl("head_shell", "tonearm.head", hx, hy, ph(H + 10.5, "O+S", "from the arm axis", 1.5), rot=A2, parent="tonearm.sleeve")
pl("cartridge", "tonearm.cartridge", *hp(4.0), H + 9.2, rot=A2, parent="tonearm.head")
pl("stylus", "tonearm.stylus", *hp(9.5), H + 5.6, rot=A2, parent="tonearm.cartridge")
pl("needle_guard", "accessory.needle_guard", 400, 200, 0, shown=False, note="slips over the head for transport")
TIP = hp(15.7)
hyp = lambda a, b: round(math.hypot(a, b), 1)
P.control_of(
    ["tonearm.drum", "tonearm.tube", "tonearm.sleeve"],
    "tonearm.arm",
    xy(QX, QY),
    "tonearm",
    "Tone arm",
    "tonearm",
    src="K+O+S",
    dia=27.8,
    h=26.0,
    tonearm=dict(
        kind="straight tube, fixed head turned by 28 degrees, no weight and nothing to set",
        pivot=dict(x=QX, y=QY),
        effective_length_mm=hyp(float(TIP[0]) - QX, float(TIP[1]) - QY),
        offset_angle_deg=28.0,
        pivot_to_spindle_mm=dict(measured=hyp(QX - PX, QY - PY)),
        rest_stylus=dict(x=f2(TIP[0]), y=f2(TIP[1])),
        arm_axis_h_mm=18.0,
        top_h_mm=26.0,
        tube_dia_mm=7.6,
        tube_path_rest_xy=dict(points=[[f2(v) for v in ap(0, d_)] for d_ in (0, 40, 80, 120, 142)]),
        headshell_axis_deg=f2(-A2),
        headshell=dict(
            root_xy=[f2(hx), f2(hy)],
            plate_len_mm=36.4,
            plate_w_mm=27.8,
            plate_t_mm=2.0,
            nut_dia_mm=10.0,
            nut_len_mm=6.0,
            finger_lift_len_mm=0,
            color="#1b1b1c",
        ),
        arm_rest=None,
        arm_lift=dict(x=271.3, y=96.7),
    ),
)
P.control_of(
    ["tonearm.head", "tonearm.cartridge", "tonearm.stylus"],
    "tonearm.headshell",
    (hx, hy),
    "tonearm",
    "Head with cartridge",
    "headshell",
    src="O+S",
    w=27.8,
    d=36.4,
    h=22.5,
    rotation_deg=A2,
    part_of="tonearm.arm",
)
pl("speed_slot", "panel.speed_slot", ph(281.8), ph(187.4), H - 6.9, parent="top")
put(
    "speed_lever",
    "panel.speed",
    xy(281.8, 187.4),
    "panel",
    "Platter speed",
    h_seat=-5.9,
    label="SPEED (RPM)",
    orientation="slides left and right",
    positions=["33 1/3", "45", "78"],
)
put("knob", "panel.pitch", xy(309.6, 187.0), "panel", "Pitch", h_seat=-2.2, label="PITCH")
put("knob", "panel.tone", xy(334.9, 187.0), "panel", "Tone", h_seat=-2.2, label="TONE")
pl("level_slot", "panel.level_slot", ph(324.9), ph(218.1), H - 6.9, parent="top")
put(
    "level_cap",
    "panel.level",
    xy(324.0, 218.1),
    "panel",
    "Level",
    h_seat=1.0,
    label="LEVEL",
    orientation="horizontal",
    slot=dict(y=218.1, x0=299.2, x1=350.6, w=2.3),
    scale=dict(x0=302.6, x1=347.4, y0=208.4, y1=227.6, ticks=11, major_every=10),
)
RX = 355.2
pl("socket_plate", "end.socket_plate", RX, pe(53.4), pe(H - 20.3), face="right", parent="case")


def rt(part, i, y, z, n, x=RX + 1.2, **k):
    put(part, "end." + i, (pe(y), pe(H + z)), "right", n, face="right", face_x=x, **k)


rt("jack_35", "headphone", 86.0, -19.3, "Headphones", label="HEADPHONE")
rt("rca_white", "line_out_l", 69.8, -19.5, "Line out, left", label="LINE OUT")
rt("rca_red", "line_out_r", 54.3, -19.5, "Line out, right")
rt("jack_35", "line_in", 41.0, -19.3, "Line in", label="LINE IN")
rt("ac_jack", "ac12v", 27.5, -18.8, "AC 12 V power", label="AC12V")
rt("power_switch", "power", 198.9, -16.5, "Power", x=367.2, label="POWER")
pl("lid", "lid", CX, CY, H, shown=False, note="lifts off; stands open behind the unit or is taken away")
for i, x in enumerate((62.5, 296.3)):
    pl("latch", f"lid.latch_{i + 1}", photo(x, "QR+K", "left part of its recess", 1.5), 255.0, H - 8.5, parent="lid", shown=False)
# ==== 6. PRINT
tx = lambda t, *r, col=INK, src="K", **k: P.text(t, list(r), src=src, color=col, **k)
bar = lambda x0, y0, x1, y1, w=0.3: P.print(
    "printed_line", [x0, y0, x1, y1], "K", points=[[x0, y0], [x1, y1]], line_mm=w, color=INK
)
P.brand([300.8, 23.8, 349.8, 34.0], "K", "maker logo and name, red")
tx("handy trax", 302.6, 36.6, 350.0, 42.6, note="fat rounded slanted letters, the second word thin")
tx("portable turntable", 311.3, 44.9, 341.6, 48.6)
tx("SPEED (RPM)", 271.5, 172.8, 292.0, 175.4)
tx("33", 269.2, 178.1, 272.6, 180.2)
tx("1/3", 273.1, 178.6, 276.1, 180.2)
tx("45", 280.0, 178.1, 283.1, 180.2)
tx("78", 289.2, 178.1, 292.6, 180.2)
P.print(
    "printed_dots",
    [272.3, 181.4, 291.3, 182.4],
    "K",
    points=[[272.7, 181.8], [281.8, 181.9], [290.8, 182.0]],
    dot_mm=0.8,
    color=INK,
)
tx("PITCH", 304.8, 173.1, 314.0, 175.5)
tx("TONE", 330.6, 173.1, 338.9, 175.6)
tx("-", 302.0, 196.8, 303.8, 198.0)
tx("+", 316.2, 196.6, 318.0, 198.4)
tx("LOW", 323.0, 196.7, 328.5, 198.7)
tx("HI", 341.7, 196.8, 344.4, 198.7)
tx("LEVEL", 319.8, 202.8, 329.8, 205.2)
tx("MAX", 299.5, 229.7, 305.6, 232.0)
tx("MIN", 344.9, 229.7, 350.0, 232.0)
for i in range(11):
    x = f2(302.5 + 4.49 * i)
    bar(x, 208.4, x, 215.0)
    bar(x, 220.9, x, 227.6)
re_ = lambda t, y0, z0, y1, z1, **k: P.text(t, [f2(y0), f2(H + z0), f2(y1), f2(H + z1)], src="E", face="right", color=INK, **k)
for t, c, w in (
    ("HEADPHONE", 83.7, 17.4),
    ("LINE OUT", 61.4, 12.7),
    ("LINE IN", 38.3, 10.0),
    ("AC12V", 23.9, 8.8),
    ("POWER", 214.2, 12.4),
    ("OFF", 202.2, 5.6),
    ("ON", 195.1, 4.4),
):
    re_(t, c - w / 2, -7.3, c + w / 2, -5.0)
for y in (83.9, 61.3, 38.5, 24.1, 202.0, 195.3):
    P.print(
        "printed_icon",
        [y - 0.9, H - 9.7, y + 0.9, H - 8.3],
        "E",
        face="right",
        icon="small triangle that points down",
        outlines=[[[f2(y - 0.9), f2(H - 8.3)], [f2(y + 0.9), f2(H - 8.3)], [f2(y), f2(H - 9.7)]]],
        color=INK,
    )
# ==== 7. CAMERAS, GAPS
for k in "KOSE":
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(k, f"work/cam-{k}.json")
P.gaps = [
    "No drawing, manual or service paper of the maker was found for this version: every size is read from photos on the published 370 mm.",
    "Front, straight: looked for, none found; the front is read from angled photos (QR, O, S).",
    "Left end, straight: looked for, none found; on photo QL it is the plain mirror image of the right end, without sockets.",
    "Published depth 260 mm; the case itself measures 256.8 and the latches stand out at the front.",
    "The height of the four pins (4.0) is the most that fits the end photo; the published 97 mm would want 4.9.",
    "Inside: only the battery box is seen on photos. Motor, belt and speaker are not drawn.",
    "The maker's straight top picture shows the later USB version: same case, other print and sockets; it was used for places of the case only.",
    "The unit is cream when new; most photos show yellowed plastic. The colours here follow the less yellowed unit.",
    "The year 2006 is the first news found, not a proven start of sale.",
]
P.brief = dict(
    summary="Suitcase turntable: a cream top with four shallow ripples across it, a brown grey boat-shaped lower case, a domed lid that lifts off, one 184 mm platter, a short black arm and a small row of controls at the right.",
    start_from="korg-handytraxx-play for the general idea; all pieces are new.",
    new_shapes=[
        "Body made from one end curve, pulled along the width, bevelled at both ends and cut into lower case, top and lid.",
        "Rippled top with sharp ridges.",
        "Wedge knobs in round wells.",
        "Fixed head turned in by 28 degrees on a straight tube.",
    ],
)
P.play = [
    "The platter turns when POWER is on and the speed lever is at 33 1/3, 45 or 78.",
    "PITCH changes the speed, TONE the sound, LEVEL the volume of the speaker and the sockets.",
    "The arm is lifted by hand; the black post beside it carries it.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
