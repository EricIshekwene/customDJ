"""Denon DJ X1800 Prime packet: every piece, its place and its print, written from the drawings in the maker's own guide and from photos.

    MEASURE_KIT=<kit folder> python tools/packet.py [output folder]

It needs the private raw folder /home/user/raw/denon-dj-x1800-prime/ (fetch.py) with
  work/top.json    guide p.6, top view (vector drawing), scaled to the published width
  work/rear.json   guide p.10, rear view, same scale, heights counted from the underside of the case
Places: x from the left edge, y from the rear edge. Heights of pieces on the top count from the top face.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "denon-dj-x1800-prime"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
UG = "manual/X1800_Prime_-_User_Guide_-_v1.7.pdf"
for k, n, t, tol in (
    ("G6", 6, "top view, vector drawing, to scale", 0.3),
    ("G7", 7, "what every control does, 1 to 18", 0.5),
    ("G8", 8, "what every control does, 19 to 40", 0.5),
    ("G9", 9, "what every control does, 41 to 49", 0.5),
    ("G10", 10, "rear view, vector drawing, to scale", 0.3),
    ("G83", 83, "technical specifications", 0.5),
):
    P.source(k, UG, page=n, title=f"User guide v1.7 p.{n}: {t}", tag="drw", tol=tol)
P.source(
    "SPEC",
    "page/denondj_professional-4-channel-dj-mixer-x1800primexus.html",
    title="Maker product page: size and weight",
    tag="pub",
    kind="page",
)
for k, f, t, tol in (
    ("KT", "korn_254741.jpg", "Maker render: straight top, 1500 px", 0.4),
    ("KA", "korn_254741_1.jpg", "Maker render: three-quarter from the front right", 0.6),
    ("KR", "korn_254741_2.jpg", "Maker render: straight rear, 1500 px", 0.4),
    ("KT3", "korn_254741_3.jpg", "Maker render: straight top, rear part enlarged", 0.3),
    ("KT4", "korn_254741_4.jpg", "Maker render: straight top, front part enlarged", 0.3),
    ("SA", "sera_denon-dj-x-1800-top-down-angle-xl.jpg", "Maker render: three-quarter, 1800 px", 0.6),
    ("LD", "long-mcquade_xl_34d4da77055b653bd3df8306a4d7d352.webp", "Maker render: displays from close by", 0.6),
    ("MU", "denondj_DenonDJ-img-X1800DUC.jpg", "Maker render: rear right corner with the USB flaps", 0.5),
    ("MF", "denondj_DenonDJ-img-X1800FFC.jpg", "Maker render: faders and crossfader plate", 0.5),
    ("MP", "denondj_DenonDJ-img-X1800PP.jpg", "Maker render: PHONO/LINE, MIC 2, MIDI and LINK sockets", 0.5),
    ("MC", "denondj_denondj-img-x1800gal4close1.jpg", "Maker render: front right corner", 1.0),
    ("DF", "bopdj_3_17_27.jpg", "Shop picture: straight front, with a clear dust cover on", 0.8),
    ("DR", "bopdj_2_34_21.jpg", "Shop picture: straight rear, with a clear dust cover on", 0.8),
    ("B5", "bonedo_05_Denon_DJ_X1800_Prime.jpg", "Review photo: whole mixer from the front", 0.8),
    ("B6", "bonedo_06_Denon_DJ_X1800_Prime.jpg", "Review photo: whole top", 0.6),
    ("B8", "bonedo_08_Denon_DJ_X1800_Prime.jpg", "Review photo: whole rear, straight on", 0.6),
    (
        "B9",
        "bonedo_09_Denon_DJ_X1800_Prime.jpg",
        "Review photo: rear half of the top, 4272 px, laid flat on nine printed corners",
        0.3,
    ),
    ("B26", "bonedo_26_Denon_DJ_X1800_Prime.jpg", "Review photo: filter row, CUE keys lit in four colours", 0.8),
    ("B27", "bonedo_27_Denon_DJ_X1800_Prime.jpg", "Review photo: channel strips lit", 0.8),
    ("B28", "bonedo_28_Denon_DJ_X1800_Prime.jpg", "Review photo: BPM FX key and WET/DRY", 0.8),
    ("B29", "bonedo_29_Denon_DJ_X1800_Prime.jpg", "Review photo: FX SELECT, BACK, FX CUE, FX CHANNEL ASSIGN", 0.8),
    ("W3", "djworx_denon-dj-x1800-prime-mixer-review-3.jpg", "Review photo: USB flaps, one open", 0.8),
    ("W5", "djworx_denon-dj-x1800-prime-mixer-review-5.jpg", "Review photo: both displays lit", 0.8),
    ("W6", "djworx_denon-dj-x1800-prime-mixer-review-6.jpg", "Review photo: encoder, round keys, channel assign knob", 0.8),
    ("W7", "djworx_denon-dj-x1800-prime-mixer-review-7.jpg", "Review photo: front right corner, touch strip", 0.8),
    ("W12", "djworx_denon-dj-x1800-prime-mixer-review-12.jpg", "Review photo: input select knobs from low", 0.8),
    ("W14", "djworx_denon-dj-x1800-prime-mixer-review-14.jpg", "Review photo: fader caps, assign switches, crossfader", 0.8),
    ("W15", "djworx_denon-dj-x1800-prime-mixer-review-15.jpg", "Review photo: contour knobs, TAP", 0.8),
    ("W16", "djworx_denon-dj-x1800-prime-mixer-review-16.jpg", "Review photo: front wall from the front left", 0.8),
    ("W17", "djworx_denon-dj-x1800-prime-mixer-review-17.jpg", "Review photo: BPM FX key lit", 0.8),
    ("W18", "djworx_denon-dj-x1800-prime-mixer-review-18.jpg", "Review photo: whole rear", 0.8),
    ("W19", "djworx_denon-dj-x1800-prime-mixer-review-19.jpg", "Review photo: FILTER key and sweep keys lit", 0.8),
    ("W20", "djworx_denon-dj-x1800-prime-mixer-review-20.jpg", "Review photo: microphone strip and left side with a screw", 0.8),
    ("WX", "djworx_denon-prime-week-reviews-5.jpg", "Review photo: crossfader and its plate taken out", 0.8),
    ("LQ2", "IMG_7162.webp", "Shop photo of a used unit: front right, right side with lettering", 1.5),
    ("LQ3", "IMG_7163.webp", "Shop photo of a used unit: rear from above", 1.0),
    ("LQ9", "IMG_2169.webp", "Shop photo of a second used unit: rear", 0.8),
    ("NR", "nitrocdn_denondj.jpg", "Review photo: right side with its lettering", 1.0),
    ("NB", "nitrocdn_BPMJPG.jpg", "Review photo: BPM FX key, INSTANT, touch strip", 0.8),
    ("ES", "enginedj_2b693deb5facd2f2b6a9f2b517239161f10a81dd.jpg", "Owner photo: the bent side sheet taken off", 1.5),
    ("ET", "enginedj_3eb04884b007df6ec7de0293711887a9e8debd87.jpg", "Owner photo: the bare top panel sheet", 1.5),
    ("EI", "enginedj_d715128061387e4670121378b217e7c1cdc2c23c.jpg", "Owner photo: the moulded tray under the top panel", 1.5),
):
    P.source(k, f, title=t, tag="photo", tol=tol)
T, RE = P.drawing("work/top.json", "G6"), P.drawing("work/rear.json", "G10")
SHOP = "https://instrumentalparts.com/denon-audio-and-dj-parts/denon-dj-x1800-spare-parts/"


def shop(parts, number, file, shows):
    rec = next(r for r in P.saved if file in r["file"])
    P.spare(parts, number, rec["url"], rec.get("page") or SHOP, shows)


# ---- small tools -----------------------------------------------------------------------------------------------------------------
top = lambda v, how="top view", tol=0.3: drw(v, "G6", how, tol)
rear = lambda v, how="rear view", tol=0.3: drw(v, "G10", how, tol)
r3 = lambda v: round(float(v), 3)


def circle(cx, cy, dia, n=40):
    return [
        [r3(cx + dia / 2 * math.cos(2 * math.pi * i / n)), r3(cy + dia / 2 * math.sin(2 * math.pi * i / n))] for i in range(n)
    ]


def rr(x0, y0, x1, y1, r=0.5, n=5):
    out = []
    for cx, sx, cy, sy, a0 in ((x1, -1, y1, -1, 0), (x0, 1, y1, -1, 90), (x0, 1, y0, 1, 180), (x1, -1, y0, 1, 270)):
        if r < 0.02:
            out.append([r3(cx), r3(cy)])
            continue
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append([r3(cx + sx * r + r * math.cos(a)), r3(cy + sy * r + r * math.sin(a))])
    return out


INK_Z = 0.03  # the print lies on the paint: level with the top of the gloss film
_print, _text = P.print, P.text


def _printed(kind, *a, **k):
    if k.get("face", "top") == "top" and "on" not in k:
        k.setdefault("level", INK_Z)
    return _print(kind, *a, **k)


def _worded(*a, **k):
    if k.get("face", "top") == "top" and "on" not in k:
        k.setdefault("level", INK_Z)
    return _text(*a, **k)


P.print, P.text = _printed, _worded
mid = lambda x, y, w, d, r=0.5: rr(x - w / 2, y - d / 2, x + w / 2, y + d / 2, r)
moved = lambda q, dx, dy: [[r3(x - dx), r3(y - dy)] for x, y in q]
ring = lambda o, i, z0, z1, c=0.0: (
    [[i, z0], [o, z0], [o, z1 - c], [o - c, z1], [i, z1], [i, z0]] if c else [[i, z0], [o, z0], [o, z1], [i, z1], [i, z0]]
)
bounds = lambda q: (min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q))


def holes_in(area, among):
    a = bounds(area)
    return [q for q in among if bounds(q)[0] > a[0] and bounds(q)[1] > a[1] and bounds(q)[2] < a[2] and bounds(q)[3] < a[3]]


def C(x, y, dia, D=T, tol=0.3):
    """the drawn circle of this size at this place"""
    L = [
        f
        for f in D.F.values()
        if abs(f["w"] - dia) < tol and abs(f["h"] - dia) < tol and math.hypot(f["x"] - x, f["y"] - y) < 0.45
    ]
    if not L:
        raise SystemExit(f"no circle of {dia} at {x},{y}")
    return D[min(L, key=lambda f: abs(f["w"] - dia) + math.hypot(f["x"] - x, f["y"] - y))["id"]]


# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W = pub(310.9, "SPEC")
D = top(434.17, "outline of the case, scaled to the published width", 0.4)
FOOT = photo(
    2.6,
    "KR",
    "pads under the case, 13 px at 4.79 px per mm; with it the tops of the knobs stand 109.7 mm above the desk, as published",
    0.3,
)
H = rear(87.72, "underside of the case to the top face", 0.3) + FOOT
FX, FY, F0 = float(W), float(D), float(FOOT)
CX, CY = FX / 2, FY / 2
UP = lambda z: round(z + F0, 2)  # height in the rear view -> height above the desk
BLACK, GLOSS, WHITE, INK, OFF = "#1f2022", "#0b0b0d", "#e4e5e8", "#ecedf0", "#59636f"
P.identity = dict(
    brand="Denon DJ",
    model="X1800 Prime",
    maker="inMusic Brands",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=tp(2017, "B5", "review of June 2017"),
    status="discontinued",
    colours=["black"],
    name_in_the_box="X1800 PRIME professional 4-channel DJ club mixer",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(0.5, "square corners, edges only broken", 0.3),
    published=dict(
        width_mm=pub(310.9, "SPEC"), depth_mm=pub(445, "SPEC"), height_mm=pub(109.7, "SPEC"), weight_kg=pub(7.0, "SPEC")
    ),
    measured=dict(
        lower_case_width_mm=rear(290.7, "lower part of the case"),
        side_sheet_thickness_mm=rear(2.05, "double outline"),
        rail_above_top_mm=rear(1.61, "side sheet stands above the top face"),
        front_recess_mm=photo(17.7, "B5+LQ2", "lower part of the front wall, two solved cameras: 16.6 and 18", 3),
        highest_point_above_desk_mm=rear(109.7, "knob tops + feet"),
    ),
    feet=dict(count=4, w_mm=41.6, centres_mm=[[45, 30], [265.9, 30], [45, 390], [265.9, 390]]),
    engine=dict(body_color=BLACK, face_color=BLACK, top_color=BLACK, legend_color=WHITE, top_roughness=0.6, top_metalness=0.0),
)
P.check("overall height: case, feet and knob tops", 107.1 + F0, 109.7, "SPEC", 0.5)
P.check("overall depth: case and ground post", float(D) + 10.9, 445, "SPEC", 0.5)
P.check("height of one display window (glass opening 19.7 less its black edge)", 17.7, 17, "G83", 5)
P.check("width of the drawing against the straight render (433.3 mm deep there)", float(D), 433.3, "KT", 0.5)
P.materials = [
    dict(
        part="top panel, case, side sheets",
        material="sheet metal, powder-like paint",
        finish="matt black, very fine texture",
        color=BLACK,
        src="B9",
    ),
    dict(
        part="left strip and master strip",
        material="gloss black print on the same sheet",
        finish="high gloss, mirrors the knobs",
        color=GLOSS,
        src="B9",
    ),
    dict(
        part="knobs",
        material="soft-touch plastic",
        finish="matt black; LEVEL and FILTER knobs matt mid grey; white pointer",
        color="#232426",
        src="B9",
    ),
    dict(
        part="round and square keys",
        material="translucent plastic with a black printed face",
        finish="unlit collar dull blue-grey",
        color=OFF,
        src="B9",
    ),
    dict(part="display window, touch strip", material="clear plastic, black behind", finish="gloss", color="#08080a", src="W5"),
]
P.specs = dict(
    weight_kg=pub(7.0, "SPEC"),
    power="IEC inlet, 100-240 V~, 50/60 Hz, 65 W, built-in supply",
    displays="two monochrome displays, 39 mm diagonal, 35 x 17 mm each (guide p.83)",
    network="built-in switch, five RJ45 sockets",
    channel_fader=top(45.3, "scale of the channel faders, mm", 0.4),
    crossfader=top(44.7, "scale of the FLEX FADER, mm", 0.4),
    meters="4 channel meters with 17 steps (-40 to +10 dB and PK), two master meters with 14 steps",
)
P.io = [
    dict(panel="top", what="XLR/6.3 mm combo MIC 1", count=1),
    dict(panel="top", what="headphones 6.3 mm", count=1),
    dict(panel="top", what="headphones 3.5 mm", count=1),
    dict(panel="top", what="USB B under rubber flaps, USB 1 and USB 2", count=2),
    dict(panel="rear", what="RCA pairs PHONO and LINE, channels 1 to 4", count=8),
    dict(panel="rear", what="RCA pairs MASTER and RECORD", count=2),
    dict(panel="rear", what="XLR MASTER, balanced", count=2),
    dict(panel="rear", what="6.3 mm jacks: SEND 2, RECEIVE 2, BOOTH 2, MIC 2", count=7),
    dict(panel="rear", what="RCA digital in 4, digital link in 1, digital out 1", count=6),
    dict(panel="rear", what="RJ45 LINK 1 to 4 and PC", count=5),
    dict(panel="rear", what="5-pin DIN MIDI OUT", count=1),
    dict(panel="rear", what="IEC C14 inlet, power switch, ground post", count=3),
]

# ---- 3. places on the top, read from the drawing -----------------------------------------------------------------------------------
STEP = 35.235
CHX = [C(70.91 + STEP * i, 114.2, 15.07).x for i in range(4)]
cx = lambda i: float(CHX[i])
SMALL = [
    (15.42, 78.99),
    (15.42, 114.19),
    (23.6, 149.45),
    (23.6, 184.66),
    (23.6, 305.35),
    (23.6, 340.55),
    (221.84, 43.78),
    (221.84, 78.99),
] + [(cx(i), y) for i in range(4) for y in (78.99, 114.19, 149.45, 184.66)]
ENC = [(276.19, 184.66), (261.12, 249.76)]
LARGE = [(cx(i), y) for i in range(4) for y in (219.86, 249.86)] + [
    (221.89, 219.86),
    (276.24, 219.86),
    (261.12, 322.85),
    (291.36, 402.24),
]
STEPPED = [(cx(i), 43.78) for i in range(4)] + [(221.84, 305.3), (221.84, 340.55)]
ROUND = dict(
    mic1_on=(34.56, 78.74),
    mic2_on=(34.56, 96.49),
    talk_over=(34.56, 114.14),
    dub_echo=(13.54, 230.03),
    noise=(33.52, 230.03),
    wash_out=(13.54, 249.71),
    gate=(33.52, 249.71),
    utility=(256.01, 78.94),
    midi_clock=(276.09, 78.94),
    engine_connect=(296.22, 78.94),
    back=(256.11, 184.46),
    fx_cue=(296.32, 184.41),
)
RECT = [(23.65, 209.1), (261.1, 369.6)] + [(cx(i), 273.95) for i in range(4)]
SWS = [(cx(i), 23.4) for i in range(4)] + [(221.85, 23.4), (23.64, 275.46), (221.85, 249.8), (221.85, 275.46)]
SWA = [(cx(i), 380.4) for i in range(4)]
PEAK = [(23.94, 70.39), (23.94, 105.61)]
CH_MET = [(cx(i) - 14.57, 136.8) for i in range(4)]
MA_MET = [(215.2, 147.7), (228.5, 147.7)]
# screws in the top face: places on the real unit (B9 laid flat; the front half from B6 and the render)
SCREW_TOP = [
    (88.7, 23.7),
    (158.9, 23.7),
    (303.5, 27.4),
    (8.6, 28.0),
    (70.9, 132.2),
    (106.3, 132.1),
    (141.2, 132.2),
    (176.4, 132.1),
    (9.0, 199.7),
    (159.0, 219.5),
    (303.7, 219.6),
    (9.0, 405.2),
    (39.5, 405.2),
    (221.7, 405.2),
    (303.6, 405.2),
]
SCREW_BAR = [(8.7, 9.7), (179.0, 9.5), (303.5, 9.7), (9.0, 424.7), (155.5, 424.7), (303.6, 424.7)]
SCREW_PLATE = [(52.7, 405.2), (195.2, 405.2)]
OPEN = (
    [circle(x, y, 15.07) for x, y in SMALL + ENC]
    + [circle(x, y, 18.1, 48) for x, y in LARGE]
    + [circle(x, y, 18.5, 48) for x, y in STEPPED]
    + [circle(x, y, 11.05) for x, y in ROUND.values()]
    + [
        circle(261.0, 286.3, 13.0),
        circle(261.15, 402.2, 26.4, 60),
        circle(23.65, 43.8, 22.4, 48),
        circle(24.0, 385.4, 9.6),
        circle(23.75, 405.5, 7.05),
    ]
    + [mid(x, y, 18.6, 9.2, 0.6) for x, y in RECT]
    + [mid(x, y, 9.6, 8.2, 0.2) for x, y in SWS]
    + [mid(x, y, 11.7, 8.2, 0.2) for x, y in SWA]
    + [circle(x, y, 3.2, 24) for x, y in PEAK]
    + [mid(x, y, 6.5, 129.0, 0.3) for x, y in CH_MET]
    + [mid(x, y, 6.5, 107.4, 0.3) for x, y in MA_MET]
    + [mid(cx(i), 293.05, 18.0, 3.5, 0.2) for i in range(4)]
    + [mid(cx(i), 336.0, 3.1, 55.4, 0.3) for i in range(4)]
    + [
        mid(276.2, 132.35, 59.4, 73.2, 0.4),
        mid(291.3, 306.95, 29.2, 136.2, 0.6),
        mid(261.2, 46.6, 12.6, 14.6, 0.6),
        mid(291.35, 46.6, 12.6, 14.6, 0.6),
    ]
    + [circle(x, y, 5.8, 24) for x, y in SCREW_TOP]
)

# ---- 4. pieces of the case ---------------------------------------------------------------------------------------------------------
OUT = [
    (0, 89.33),
    (0, 60.68),
    (0.1, 59.3),
    (0.4, 57.9),
    (1.0, 56.6),
    (1.72, 55.42),
    (9.13, 45.08),
    (9.7, 44.1),
    (10.05, 42.8),
    (10.12, 42.04),
    (10.12, 3.98),
    (10.4, 2.4),
    (11.3, 1.2),
    (12.6, 0.3),
    (14.1, 0),
]
INN = [
    (2.05, 89.33),
    (2.05, 60.68),
    (2.3, 58.9),
    (2.8, 57.5),
    (3.37, 56.58),
    (10.73, 46.18),
    (11.7, 44.6),
    (12.1, 43.1),
    (12.17, 42.04),
    (12.17, 3.98),
    (12.6, 2.7),
    (13.4, 2.1),
    (14.1, 1.94),
]
cen = lambda q: [[r3(x - CX), r3(z + F0)] for x, z in q]
both = lambda q: q + [(FX - x, z) for x, z in reversed(q)]
SHEET = cen(both(OUT)) + list(reversed(cen(both(INN))))
CORE = cen(both([(x + 0.35, z) for x, z in INN if z < 89]))
CORE = [[r3(2.4 - CX), UP(92)]] + CORE + [[r3(CX - 2.4), UP(92)]]
ends = lambda q: [[r3(y - CY), UP(z)] for y, z in q]
FRONT_LOW = 416.5  # lower part of the front wall
SIDE_SHEET = ends(
    [
        (0, -9),
        (0, 85.8),
        (3.5, 89.32),
        (430.7, 89.32),
        (434.17, 85.8),
        (434.17, 60.0),
        (433.6, 57.4),
        (432.4, 55.4),
        (418.6, 45.1),
        (417.0, 43.6),
        (FRONT_LOW, 42.0),
        (FRONT_LOW, -9),
    ]
)
SIDE_CORE = ends(
    [
        (0.3, -9),
        (0.3, 84.24),
        (3.52, 87.72),
        (16.2, 87.72),
        (16.2, 74.0),
        (419.3, 74.0),
        (419.3, 87.72),
        (430.67, 87.72),
        (433.9, 84.24),
        (433.9, 60.2),
        (433.3, 57.9),
        (432.0, 56.2),
        (418.0, 45.9),
        (416.6, 44.2),
        (416.2, 42.2),
        (416.2, -9),
    ]
)
# openings of the rear wall: x, height in the rear view, shape, depth
_wall = lambda x, z, deep, **q: dict(**q, at=[r3(x - CX), r3(-CY - 1), UP(z)], axis=[0, 1, 0], cut=True, colour="#0b0b0c")
WALL = [_wall(x, 26.64, 14, cyl=[18.6, 14]) for x in (281.11, 252.94)] + [_wall(25.42, 58.63, 11, cyl=[14.2, 11])]
WALL += [_wall(x, 55.24, 11, cyl=[9.6, 11]) for x in (238.98, 220.87, 202.75, 184.64, 45.22)] + [
    _wall(x, 20.44, 11, cyl=[9.6, 11]) for x in (195.74, 177.63)
]
WALL += [
    dict(box=[w, 34, d], at=[r3(x - CX), r3(-CY), UP(z)], cut=True, colour="#0b0b0c")
    for x, z, w, d in [(261.23, 50.6, 20.6, 28.2)] + [(x, 13.6, 16.8, 15.4) for x in (23.6, 44.2, 64.83, 85.46, 106.09)]
]
slot = lambda y: dict(box=[266.65, 1.4, 2.04], at=[0, r3(y - CY), UP(1.94)], cut=True, colour="#060606")
P.part(
    "case",
    "Case: side sheets, bottom, rear wall, front wall",
    "chassis",
    dict(w=W, d=D, h=round(89.33, 2)),
    look=dict(type="chassis"),
    dims=dict(
        sheet=rear(2.05, "side and bottom sheet, seen from its edge", 0.1),
        side_vertical_to=rear(60.68, "the side is upright above this height, counted from the underside"),
        slope_from=rear(55.42, "start of the slope"),
        slope_to=rear(45.08, "end of the slope"),
        lower_inset=rear(10.12, "lower part of the side stands in"),
        bottom_corner_r=rear(3.98, "lower corner"),
        bevel=rear(3.48, "45 degree bevel between the walls and the top"),
        front_recess=photo(17.7, "B5+LQ2", "lower front wall behind the upper one: 16.6 and 18 mm from two solved cameras", 3),
        bottom_slot_h=rear(2.05, "slot over the floor sheet", 0.2),
        bottom_slot_w=rear(266.65, "slot"),
        bar_rear=top(12.5, "cross bar between the rear bevel and the panel"),
        bar_front=top(11.4, "cross bar in front of the panel"),
    ),
    profile=dict(
        kind="bent side-and-bottom sheet round a body whose upper part is wider and longer than its lower part",
        c="drw",
        src="G10",
        tol=0.3,
        base="desk",
        solids=[
            dict(pts=CORE, d=460, within=dict(side=SIDE_CORE, w=330), colour=BLACK),
            dict(pts=SHEET, d=460, within=dict(side=SIDE_SHEET, w=330), colour=BLACK),
            slot(0.9),
            slot(FRONT_LOW - 0.9),
        ]
        + WALL,
    ),
    material="sheet steel or aluminium, painted",
    colour=BLACK,
    finish="matt black, very fine texture, edges a little brighter",
    detail=[
        "Both sides and the bottom are one bent sheet, 2 mm thick, open at the front and the rear; the walls sit inside it with a dark gap of about 0.3 mm.",
        "The sides stand 1.6 mm higher than the top panel, like low rails.",
        "Seen from behind the case steps in by 10 mm on both sides; the front wall steps in as well, the rear wall is straight.",
        "A long narrow slot runs along the lower edge of the front and of the rear wall.",
        "The cross bars at the rear and in front of the panel belong to the walls: they are bent over the edge with a 3.5 mm bevel.",
    ],
    refs=[
        ("G10", "outline from behind, to scale"),
        ("KR", "same outline, rendered"),
        ("B5", "front wall and its step"),
        ("DF", "front, straight on"),
        ("LQ2", "right side and front"),
        ("ES", "side sheet on its own"),
    ],
    build=[
        "Pull the outer outline along the full depth as a 2 mm sheet, cut it to the side outline.",
        "Fill it with the body, 0.35 mm smaller all round, whose rear wall is flat and whose front wall steps in 17.7 mm.",
        "Cut the two long slots at the bottom.",
        "Cut the openings of the rear sockets.",
        "The body is hollow in reality; the block stands for it, its upper face lies 14 mm below the panel.",
    ],
    unknown=[
        "inside of the body",
        "exact depth of the step in the front wall: no straight side picture was found",
        "underside: no picture was found",
    ],
)
own = lambda q: moved(q, CX, 217.75)
PANEL = [
    [2.35, 16.5],
    [308.55, 16.5],
    [308.55, 419.0],
    [202.05, 419.0],
    [202.05, 391.65],
    [45.55, 391.65],
    [45.55, 419.0],
    [2.35, 419.0],
]
P.part(
    "top_panel",
    "Top panel",
    "plate",
    dict(
        w=top(306.2, "between the side rails"),
        d=top(402.5, "between the cross bars"),
        h=est(2.0, "steel sheet of this size; its edge is seen at the crossfader opening", 0.6),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="flat sheet with all openings and a notch for the crossfader plate",
        c="drw",
        src="G6",
        tol=0.3,
        base="underside, 2 mm below the top face",
        solids=[dict(xy=own(PANEL), holes=[own(q) for q in OPEN], h=2.0, colour=BLACK)],
    ),
    material="sheet metal, painted",
    colour=BLACK,
    finish="matt black, very fine texture; left strip and master strip printed gloss black",
    detail=[
        "Openings are 1 to 2 mm wider than the knobs: a dark ring shows round every knob.",
        "Rests on a moulded black tray that carries the boards.",
        "15 black countersunk hex socket screws.",
    ],
    refs=[
        ("G6", "outline, openings and print, to scale"),
        ("B9", "rear half, straight, very sharp"),
        ("B6", "whole panel"),
        ("ET", "the bare sheet with its openings"),
        ("KT", "whole panel, render"),
    ],
    build=[
        "Pull up the outline by 2 mm, cut every opening of the list, leave the notch for the crossfader plate.",
        "Print everything white; the two gloss strips are films of their own.",
    ],
    unknown=["sheet thickness"],
)
for i, name, x0, x1, src in (
    ("gloss_left", "Gloss black strip, left (microphone, headphones)", 2.35, 45.55, "B9"),
    ("gloss_master", "Gloss black strip, master", 202.3, 241.45, "B9"),
):
    q = rr(x0, 16.55, x1, 418.95, 0)
    P.part(
        i,
        name,
        "label",
        dict(w=top(x1 - x0, "strip"), d=top(402.4, "strip"), h=est(0.03, "a layer of gloss paint", 0.02)),
        look=dict(type="label"),
        profile=dict(
            kind="film with the openings of the panel",
            c="drw",
            src="G6",
            tol=0.3,
            base="top face",
            solids=[
                dict(
                    xy=moved(q, (x0 + x1) / 2, 217.75),
                    holes=[moved(o, (x0 + x1) / 2, 217.75) for o in holes_in(q, OPEN)],
                    h=0.03,
                    colour=GLOSS,
                )
            ],
        ),
        material="gloss print",
        colour=GLOSS,
        finish="high gloss: knobs and print mirror in it, dust shows",
        refs=[("G6", "edges"), (src, "gloss against the matt panel"), ("B6", "whole strip"), ("W15", "gloss from low")],
        build=["Lay the film on the panel, roughness about 0.08."],
    )
FP = (123.75, 405.45)
fp = lambda q: moved(q, *FP)
P.part(
    "xf_plate",
    "Crossfader plate",
    "plate",
    dict(w=top(155.5, "plate"), d=top(26.9, "plate"), h=est(2.0, "level with the 2 mm top panel", 0.6)),
    look=dict(type="plate"),
    profile=dict(
        kind="flat plate with the crossfader slot, two light windows and two screw holes",
        c="drw",
        src="G6",
        tol=0.3,
        base="underside",
        solids=[
            dict(
                xy=fp(rr(46.0, 392.0, 201.5, 418.9, 0.3)),
                holes=[
                    fp(rr(95.4, 403.95, 151.95, 407.05, 0.3)),
                    fp(mid(71.5, 405.5, 2.3, 2.3, 0.1)),
                    fp(mid(176.1, 405.5, 2.3, 2.3, 0.1)),
                ]
                + [fp(circle(x, y, 5.8, 24)) for x, y in SCREW_PLATE],
                h=2.0,
                colour=BLACK,
            )
        ],
    ),
    material="sheet metal, painted",
    colour=BLACK,
    finish="as the top panel, a hair lighter",
    maker_part="MT1130015901",
    detail=[
        "Comes off with two cross-head screws, then the crossfader can be changed.",
        "Gap of about 0.5 mm round it.",
        "The maker's renders show four screws in this plate, the real unit and the spare part have two.",
    ],
    refs=[("G6", "outline, slot and scale"), ("WX", "taken off"), ("B6", "in place"), ("MF", "render")],
    build=["Flat plate, one slot, two small square windows, two countersunk holes."],
    unknown=["thickness"],
)
shop("xf_plate", "MT1130015901", "panel-crossfader", "the crossfader plate with its print, slot and two screw holes")
P.part(
    "foot",
    "Rubber foot, flat pad",
    "foot",
    dict(
        w=photo(41.6, "KR", "both pads in the rear render: 24.1 to 65.8 and 245.1 to 286.7 mm", 0.6),
        d=est(20.0, "never seen from below or from the side", 12),
        h=FOOT,
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="flat pad",
        c="photo",
        src="KR",
        tol=0.6,
        base="desk",
        solids=[dict(inset=[[0.5, 0], [0, 0.5], [0, 2.8]], w=41.6, d=20, r=1.5, colour="#101011")],
    ),
    material="rubber",
    colour="#101011",
    finish="matt",
    refs=[("KR", "two pads under the rear edge"), ("G83", "overall height")],
    build=["Flat pad 41.6 mm wide."],
    unknown=["depth, shape from below and the places of the front pair"],
)
HEX = [
    [
        r3(1.25 / math.cos(math.pi / 6) * math.cos(math.radians(60 * k))),
        r3(1.25 / math.cos(math.pi / 6) * math.sin(math.radians(60 * k))),
    ]
    for k in range(6)
]
P.part(
    "screw_hex",
    "Countersunk screw, hex socket",
    "screw",
    dict(dia=photo(5.6, "B9", "head laid flat", 0.2), h=est(1.6, "flush head of an M3 screw", 0.4)),
    look=dict(type="screw"),
    dims=dict(socket_af=photo(2.0, "B9", "hex opening", 0.4), countersink_dia=photo(5.8, "B9", "dark ring round the head", 0.2)),
    profile=dict(
        kind="flat head with a hex socket",
        c="photo",
        src="B9",
        tol=0.2,
        base="1.6 mm below the face",
        solids=[
            dict(rz=[[0, 0], [1.5, 0], [2.8, 1.35], [2.8, 1.5], [2.7, 1.55], [0, 1.55]], colour="#1a1a1c", metal=True),
            dict(xy=[[x * 0.8, y * 0.8] for x, y in HEX], h=1.6, at=[0, 0, 0.35], cut=True, colour="#050505"),
        ],
    ),
    material="steel, black",
    colour="#1a1a1c",
    finish="black, semi-gloss",
    standard="ISO 10642 M3",
    refs=[("B9", "ten of them, close"), ("W6", "one beside FX CHANNEL ASSIGN"), ("B6", "all of them")],
    build=["Flat head level with the panel, hex socket in the middle."],
)
P.part(
    "screw_cross",
    "Countersunk screw, cross recess (crossfader plate)",
    "screw",
    dict(dia=photo(5.6, "B5", "as the other screws", 0.5), h=est(1.6, "flush head of an M3 screw", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross=est(3.0, "cross of an M3 screw", 0.4)),
    profile=dict(
        kind="flat head with a cross",
        c="photo",
        src="B5",
        tol=0.4,
        base="1.6 mm below the face",
        solids=[
            dict(rz=[[0, 0], [1.5, 0], [2.8, 1.35], [2.8, 1.5], [0, 1.55]], colour="#2a2a2d", metal=True),
            dict(box=[3.0, 0.65, 2], at=[0, 0, 0.6], cut=True),
            dict(box=[0.65, 3.0, 2], at=[0, 0, 0.6], cut=True),
        ],
    ),
    material="steel, dark",
    colour="#2a2a2d",
    finish="dark nickel",
    refs=[("B5", "both ends of the plate"), ("B6", "both")],
    build=["Flat head with a cross."],
)
P.part(
    "screw_rear",
    "Rear and socket screw, pan head with a cross",
    "screw",
    dict(dia=photo(5.6, "B8", "heads between the RCA sockets", 0.4), h=est(1.7, "pan head of an M3 screw", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross=est(3.0, "cross of an M3 screw", 0.4)),
    profile=dict(
        kind="pan head with a cross",
        c="photo",
        src="B8",
        tol=0.4,
        base="wall",
        solids=[
            dict(rz=[[0, -0.5], [2.8, -0.5], [2.8, 1.0], [2.1, 1.5], [1.1, 1.7], [0, 1.7]], colour="#161618", metal=True),
            dict(box=[3.0, 0.7, 2], at=[0, 0, 0.8], cut=True),
            dict(box=[0.7, 3.0, 2], at=[0, 0, 0.8], cut=True),
        ],
    ),
    material="steel, black",
    colour="#161618",
    finish="black, semi-gloss",
    refs=[("B8", "fourteen of them"), ("W18", "same places"), ("KR", "places in the render")],
    build=["Pan head with a cross."],
)

# ---- 5. knobs, keys, lights, faders --------------------------------------------------------------------------------------------------
polar = lambda r, deg, z: [r3(r * math.sin(math.radians(deg))), r3(-r * math.cos(math.radians(deg))), z]
BLK, GREY = "#232426", "#6c6d70"


def flutes(line, dia, colour, n=12):
    return [dict(path=[polar(r, 360 * k / n + 180 / n, z) for r, z in line], dia=dia, cut=True, colour=colour) for k in range(n)]


def pointer(line, inner, wide):
    return dict(pts=[[-r, z] for r, z in line] + [[-r, z] for r, z in inner], d=wide, turn=90, colour=INK)


TURN = lambda deg=300: dict(
    kind="rotate",
    axis="z",
    range_deg=top(deg, "first to last printed mark round the knob", 5),
    positions="pointer to the rear = middle",
)
PUSH = lambda mm=0.5: dict(kind="press", axis="z", travel_mm=est(mm, "tact switch under the key", 0.3))
S_BODY = [
    [0, -1.5],
    [5.55, -1.5],
    [5.52, 0],
    [5.4, 9.0],
    [5.3, 16.8],
    [5.12, 17.5],
    [4.75, 18.0],
    [4.1, 18.3],
    [2.0, 18.6],
    [0, 18.7],
]
L_BODY = [
    [0, -1.5],
    [7.02, -1.5],
    [6.98, 0],
    [6.8, 5.0],
    [6.5, 10.6],
    [6.25, 13.6],
    [5.85, 16.6],
    [5.35, 17.6],
    [4.55, 18.2],
    [2.3, 18.55],
    [0, 18.65],
]
for i, name, colour, body, skirt, dia, tip, fl, ptr, src, refs in (
    (
        "knob_small",
        "Small knob, black, white pointer",
        BLK,
        S_BODY,
        6.82,
        13.65,
        19.1,
        ([[5.75, -1.6], [5.6, 9.0], [5.5, 17.9]], 1.0),
        (
            [[6.0, -0.2], [5.75, 9.0], [5.62, 16.9], [5.3, 17.9], [4.5, 18.7], [3.4, 19.05], [1.6, 19.1]],
            [[1.6, 18.3], [4.0, 18.0], [4.9, 17.0], [5.0, -0.2]],
            0.95,
        ),
        "G10",
        [
            ("G10", "seen from behind: HIGH and LOW of the microphones"),
            ("G6", "seen from above"),
            ("B9", "from above, very sharp"),
            ("W20", "microphone LEVEL"),
            ("KA", "render"),
        ],
    ),
    (
        "knob_large",
        "Large knob, black, white pointer",
        BLK,
        L_BODY,
        8.32,
        16.65,
        19.25,
        ([[7.4, -1.6], [7.15, 5.0], [6.9, 10.6], [6.5, 14.5], [6.2, 17.7]], 1.5),
        (
            [
                [7.5, -0.2],
                [7.2, 5.0],
                [6.9, 10.6],
                [6.6, 13.8],
                [6.2, 16.8],
                [5.7, 17.9],
                [4.8, 18.7],
                [3.6, 19.15],
                [2.2, 19.25],
            ],
            [[2.2, 18.3], [4.4, 17.9], [5.2, 17.0], [6.0, 10.0], [6.3, -0.2]],
            1.15,
        ),
        "G10",
        [
            ("G10", "seen from behind: WET/DRY and BOOTH"),
            ("G6", "seen from above"),
            ("W6", "FX CHANNEL ASSIGN close up"),
            ("KA", "render"),
        ],
    ),
):
    for grey in (False, True):
        col = GREY if grey else colour
        P.part(
            i + ("_grey" if grey else ""),
            name.replace("black", "grey") if grey else name,
            "knob",
            dict(
                dia=C(23.6, 149.45, 13.6).w if i == "knob_small" else C(cx(0), 249.86, 16.65).w,
                h=rear(tip, "tip of the pointer above the top face"),
            ),
            look=dict(type="knob", style="grey" if grey else "rubber", cap_color=col, pointer_color=INK),
            dims=dict(
                opening_dia=top(15.07 if i == "knob_small" else 18.1, "opening in the panel", 0.2),
                skirt_dia=top(dia, "skirt", 0.2),
                skirt_top=est(
                    -0.2,
                    "about level with the panel: the rear view shows no skirt above it, the photos show its edge in the opening",
                    0.5,
                ),
                body_dia_low=rear(2 * body[2][0], "body at the panel", 0.2),
                body_dia_at_14=rear(10.7 if i == "knob_small" else 12.4, "body 14 mm up", 0.3),
                body_h=rear(body[-1][1], "middle of the top"),
                top_circle_dia=top(8.0 if i == "knob_small" else 9.1, "flat of the top", 0.2),
                flutes=12,
                flute_w=top(fl[1], "groove", 0.2),
                pointer_w=top(ptr[2], "white rib", 0.15),
                pointer_r_in=top(ptr[1][0][0], "inner end of the rib", 0.4),
            ),
            profile=dict(
                kind="turned body with 12 grooves, a thin skirt in the opening and a raised white rib",
                c="drw",
                src=src,
                tol=0.3,
                base="top face",
                solids=[dict(rz=body, colour=col)]
                + flutes(fl[0], fl[1], col)
                + [
                    dict(rz=[[0, -1.6], [skirt, -1.6], [skirt, -0.35], [skirt - 0.15, -0.2], [0, -0.2]], colour=col),
                    pointer(*ptr),
                ],
            ),
            material="soft-touch plastic",
            colour=col,
            finish="matt; rib smooth white",
            detail=[
                "Twelve grooves that end about 1 mm below the top edge.",
                "The white rib starts at the skirt, runs up the side, bends over the edge and ends near the middle of the top.",
            ],
            motion=TURN(),
            mount="push fit on a D shaft (spare part list: pots VRR10301707 and VRR10301708)",
            refs=refs + ([("B26", "grey knobs beside black ones")] if grey else []),
            build=[
                "Turn the body.",
                "Cut the grooves.",
                "Add the skirt just below the panel face.",
                "Add the white rib, 0.4 mm proud.",
            ],
            unknown=["height of the skirt inside the opening"],
        )
shop("knob_small", "PT07106326", "PT07106326", "small knob, skirt and pointer")
shop("knob_large", "TWPT11106688", "TWPT11106688", "large black knob: SWEEP FX, WET/DRY, FX FREQUENCY")
shop("knob_large_grey", "TWPT11106698", "TWPT11106698", "large grey knob: FILTER")
P.part(
    "knob_stepped",
    "Stepped knob: INPUT SELECT, CONTOUR",
    "knob",
    dict(dia=rear(17.1, "foot of the knob", 0.2), h=rear(15.05, "top")),
    look=dict(type="knob", style="stepped", cap_color=BLK, pointer_color=INK),
    dims=dict(
        opening_dia=top(18.5, "opening in the panel", 0.2),
        base_h=rear(3.75, "wide foot"),
        body_dia=rear(11.1, "upper part", 0.2),
        body_from=rear(4.6, "upper part starts"),
        flutes=12,
        flute_w=top(0.9, "groove", 0.2),
        pointer_w=top(0.95, "white rib", 0.15),
        foot_mark_w=top(0.95, "white bar on the foot", 0.15),
        pointer_guard_w=rear(2.7, "raised strip that carries the pointer", 0.3),
    ),
    profile=dict(
        kind="wide turned foot, narrower turned body with 12 grooves, white pointer on the body and on the foot",
        c="drw",
        src="G10",
        tol=0.3,
        base="top face",
        solids=[
            dict(
                rz=[[0, 4.4], [5.55, 4.6], [5.4, 10.0], [5.28, 13.3], [5.05, 14.3], [4.2, 14.75], [2.0, 15.0], [0, 15.05]],
                colour=BLK,
            )
        ]
        + flutes([[5.75, 5.6], [5.6, 10], [5.5, 14.4]], 0.9, BLK)
        + [
            dict(rz=[[0, -1.5], [8.55, -1.5], [8.55, 0], [8.35, 3.2], [8.0, 3.75], [5.55, 4.6], [0, 4.6]], colour=BLK),
            dict(pts=[[-5.95, 4.4], [-5.75, 14.3], [-5.3, 14.85], [-4.0, 14.95], [-4.0, 4.4]], d=2.7, turn=90, colour=BLK),
            dict(
                pts=[
                    [-6.15, 5.0],
                    [-5.95, 14.4],
                    [-5.4, 15.05],
                    [-4.0, 15.2],
                    [-1.0, 15.25],
                    [-1.0, 14.6],
                    [-4.5, 14.3],
                    [-4.9, 5.0],
                ],
                d=0.95,
                turn=90,
                colour=INK,
            ),
            dict(
                pts=[[-8.7, 0.3], [-8.5, 3.3], [-8.05, 3.9], [-6.7, 4.35], [-6.7, 3.5], [-7.6, 0.3]], d=0.95, turn=90, colour=INK
            ),
        ],
    ),
    material="hard plastic",
    colour=BLK,
    finish="satin black, a little glossier than the other knobs",
    detail=["The foot carries a second short white mark in line with the pointer."],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=top(300, "contour knobs, first to last mark; INPUT SELECT has five steps from -60 to +60 degrees", 5),
    ),
    refs=[
        ("G10", "INPUT SELECT from behind"),
        ("G6", "from above"),
        ("W12", "close up from low"),
        ("W15", "contour knobs"),
        ("B9", "from above"),
    ],
    build=["Turn the foot and the body.", "Cut the grooves of the upper part.", "Add the raised strip and the two white marks."],
)
shop("knob_stepped", "PT1110670301", "PT1110670301", "contour and input select knob")
P.part(
    "knob_encoder",
    "Encoder knob, no pointer",
    "encoder",
    dict(
        dia=C(276.19, 184.66, 13.65).w,
        h=photo(
            18.5,
            "KA+B5",
            "edge of the top at 17.8 mm in the solved render, 17.5 to 18 in two solved photos; the guide draws 19.7",
            0.5,
        ),
    ),
    look=dict(type="encoder", style="rubber no_pointer", cap_color=BLK),
    dims=dict(
        opening_dia=top(15.07, "opening in the panel", 0.2),
        skirt_dia=top(13.65, "skirt", 0.2),
        body_dia=photo(10.9, "W6", "spare part picture: body 0.80 of the skirt", 0.4),
        body_dia_top=photo(10.6, "W6", "same", 0.4),
        flutes=12,
        flute_w=top(1.0, "groove", 0.2),
    ),
    profile=dict(
        kind="turned body with 12 grooves and a thin skirt, flat top",
        c="photo",
        src="KA",
        tol=0.5,
        base="top face",
        solids=[dict(rz=[[0, -1.5], [5.45, -1.5], [5.42, 0], [5.3, 17.3], [5.1, 17.9], [4.5, 18.4], [0, 18.5]], colour=BLK)]
        + flutes([[5.7, -1.6], [5.5, 17.6]], 1.0, BLK)
        + [dict(rz=[[0, -1.6], [6.82, -1.6], [6.82, -0.35], [6.67, -0.2], [0, -0.2]], colour=BLK)],
    ),
    material="soft-touch plastic",
    colour=BLK,
    finish="matt black",
    detail=[
        "Turn and push. The rear view of the guide draws this knob 1.2 mm higher and with a cone at its foot; the photos and the spare part show a straight body on a thin skirt, which is used here."
    ],
    motion=dict(kind="rotate and press", axis="z", range_deg="endless", travel_mm=est(0.5, "push switch of the encoder", 0.3)),
    refs=[
        ("W6", "FX SELECT close up"),
        ("B29", "from the front"),
        ("KA", "height, solved camera"),
        ("B5", "height, solved camera"),
        ("G10", "from behind, drawn differently"),
    ],
    build=["Turn the body, cut twelve grooves up to the rounded top edge.", "Add the skirt."],
)
shop("knob_encoder", "1000003465", "1000003465", "encoder knob FX SELECT and FX TIME")
P.spare(
    "knob_encoder",
    "1000003459",
    next(r["url"] for r in P.saved if "1000003459" in r["file"]),
    SHOP,
    "the rotary encoder under it",
)


def round_key(id, name, opening, base, collar, face, h, refs, legend=None):
    a, b, c = base / 2, collar / 2, face / 2
    P.part(
        id,
        name,
        "button",
        dict(dia=top(base, "foot of the collar", 0.2), h=h),
        look=dict(type="button", style="round_legend" if legend else "transport", cap_color="#121214"),
        dims=dict(
            opening_dia=top(opening, "opening in the panel", 0.2),
            collar_dia=top(collar, "upper edge of the collar", 0.2),
            face_dia=photo(face, "B9", "black face, laid flat", 0.3),
        ),
        profile=dict(
            kind="translucent collar round a black domed face",
            c="drw",
            src="G10",
            tol=0.4,
            base="top face",
            solids=[
                dict(
                    rz=[
                        [c - 0.3, -1.5],
                        [a, -1.5],
                        [a, 0],
                        [b, float(h) * 0.62],
                        [b - 0.25, float(h) * 0.78],
                        [c, float(h) * 0.82],
                        [c - 0.3, float(h) * 0.7],
                        [c - 0.3, -1.5],
                    ],
                    colour=OFF,
                ),
                dict(
                    rz=[[0, -1.4], [c - 0.05, -1.4], [c - 0.05, float(h) * 0.8], [c * 0.6, float(h) * 0.94], [0, float(h)]],
                    colour="#121214",
                ),
            ],
        ),
        material="translucent plastic, black face",
        colour="#121214",
        finish="face satin black, collar milky; dull blue-grey when it is off",
        light=dict(colour="#1fe02a", where="the whole collar" + (" and the word" if legend else "")),
        motion=PUSH(),
        refs=refs,
        build=["Turn the collar and the domed face.", "Light the collar from inside, the face stays black."],
    )


round_key(
    "key_round",
    "Round key, plain face",
    11.05,
    10.0,
    9.5,
    8.0,
    rear(2.0, "middle of the key above the top face", 0.3),
    [
        ("G6", "rings"),
        ("G10", "from behind: UTILITY row"),
        ("B9", "UTILITY row and TALK OVER"),
        ("B29", "BACK and FX CUE, one lit"),
        ("W19", "sweep keys lit"),
    ],
)
round_key(
    "key_on",
    "Round key with the word ON",
    11.05,
    10.0,
    9.5,
    8.0,
    rear(2.0, "middle of the key above the top face", 0.3),
    [("G6", "rings"), ("B9", "both, unlit"), ("W20", "both, lit"), ("KT", "render")],
    "ON",
)
round_key(
    "key_tap",
    "TAP key",
    13.0,
    12.1,
    11.6,
    10.4,
    photo(2.1, "KA+B5", "edge of the black face at 1.7 mm in two solved pictures", 0.4),
    [("G6", "rings"), ("W15", "lit"), ("NB", "lit"), ("KA", "render")],
    "TAP",
)
P.part(
    "key_rect",
    "Rectangular key: CUE, FILTER, INSTANT",
    "button",
    dict(
        w=photo(17.7, "B9", "body of the FILTER key, laid flat", 0.3),
        d=photo(8.2, "B9", "same", 0.3),
        h=rear(2.65, "FILTER key above the top face", 0.4),
    ),
    look=dict(type="button", style="framed", cap_color="#121214"),
    dims=dict(
        opening_w=top(18.6, "opening", 0.3),
        opening_d=top(9.2, "opening", 0.3),
        face_w=top(15.6, "black face", 0.2),
        face_d=top(6.1, "black face", 0.2),
    ),
    profile=dict(
        kind="translucent block with a black printed face",
        c="drw",
        src="G6",
        tol=0.3,
        base="top face",
        solids=[
            dict(inset=[[0, -1.5], [0, 0.6], [0.55, 2.3], [0.8, 2.6]], w=17.7, d=8.2, r=0.7, colour=OFF),
            dict(box=[15.6, 6.1, 0.06], r=0.4, at=[0, 0, 2.59], colour="#121214"),
        ],
    ),
    material="translucent plastic, black face with a clear word",
    colour="#121214",
    finish="face satin black, edge milky; dull blue-grey when it is off",
    light=dict(
        colour="#1a45ff",
        where="edge and word",
        when="CUE: blue from the factory, colour can be chosen per channel in the menu; FILTER and INSTANT green",
    ),
    motion=PUSH(),
    refs=[
        ("G6", "outlines"),
        ("B9", "FILTER, unlit, laid flat"),
        ("B26", "CUE keys in four colours"),
        ("W19", "FILTER lit"),
        ("NB", "INSTANT lit"),
    ],
    build=["Rounded block with sloping edges.", "Lay a black face 15.6 x 6.1 mm on it; the edge round it glows."],
)
shop("key_rect", "PT1110664901", "PT1110664901", "CUE key with its spring frame")
P.part(
    "key_bpm",
    "BPM FX ON/OFF key",
    "button",
    dict(
        dia=C(261.15, 402.2, 26.2).w,
        h=photo(1.8, "DF", "flat dome seen from the front: 3.5 px at 2.44 px per mm, a little hidden by the front bar", 0.6),
    ),
    look=dict(type="button", style="cap_lit", cap_color="#b9bfc4"),
    dims=dict(
        opening_dia=top(26.4, "opening in the panel", 0.2),
        bezel_inner=top(23.1, "inside of the black ring", 0.2),
        dome_dia=top(22.1, "dome", 0.2),
    ),
    profile=dict(
        kind="black ring round a low milky dome",
        c="drw",
        src="G6",
        tol=0.4,
        base="top face",
        solids=[
            dict(
                rz=[[11.4, -1.5], [13.1, -1.5], [13.1, 0.1], [12.6, 0.4], [11.8, 0.4], [11.4, 0.1], [11.4, -1.5]],
                colour="#141416",
            ),
            dict(
                rz=[[0, -1.4], [11.05, -1.4], [11.05, 0.45], [10.7, 0.75], [9.2, 1.1], [6.5, 1.5], [3.2, 1.73], [0, 1.8]],
                colour="#b9bfc4",
            ),
        ],
    ),
    material="milky translucent plastic, black plastic ring",
    colour="#b9bfc4",
    finish="satin, milky grey-white when it is off",
    light=dict(colour="#1fe02a", where="the whole dome", when="green while the effect is on, white in standby"),
    motion=PUSH(0.8),
    refs=[("G6", "rings"), ("B28", "unlit"), ("W17", "lit green"), ("NB", "white"), ("KA", "render")],
    build=["Turn the ring and the dome."],
)
P.part(
    "bpm_light",
    "BPM FX light bar",
    "lens",
    dict(w=top(17.8, "window", 0.2), d=top(3.4, "window", 0.2), h=est(0.1, "level with the panel", 0.2)),
    look=dict(type="lamp", style="bar"),
    dims=dict(opening_w=top(18.0, "window", 0.2), opening_d=top(3.5, "window", 0.2)),
    profile=dict(
        kind="flat lens",
        c="drw",
        src="G6",
        tol=0.2,
        base="top face",
        solids=[dict(box=[17.8, 3.4, 1.0], at=[0, 0, -0.95], colour="#7d858c")],
    ),
    material="milky plastic",
    colour="#7d858c",
    finish="satin",
    light=dict(colour="#ffffff", when="lit while the BPM effect is set to this channel"),
    refs=[("G6", "outline"), ("B26", "one lit"), ("W14", "all lit")],
    build=["Flat milky bar in its window."],
)
P.part(
    "peak_led",
    "Microphone level light",
    "led",
    dict(dia=C(23.94, 70.39, 3.3).w, h=est(0.4, "small lens, just proud", 0.3)),
    look=dict(type="lamp", style="led"),
    dims=dict(opening_dia=top(3.2, "hole", 0.2)),
    profile=dict(
        kind="domed lens",
        c="drw",
        src="G6",
        tol=0.2,
        base="top face",
        rz=[[0, -1], [1.55, -1], [1.55, 0.1], [1.0, 0.35], [0, 0.4]],
    ),
    material="milky plastic",
    colour="#a7aaa8",
    finish="milky",
    light=dict(colour="#ff2a1e", when="green, orange, red with the level"),
    refs=[("G6", "place"), ("B9", "unlit, light grey"), ("KT", "lit red")],
    build=["Small lens."],
)
METER_COL = ["#2456ff"] * 2 + ["#ffffff"] * 3
for i, name, n, d, y0 in (
    ("meter_channel", "Channel level meter", 17, 128.4, 78.9 - 136.8),
    ("meter_master", "Master level meter", 14, 106.8, 100.7 - 147.7),
):
    wins = [mid(0, r3(y0 + 7.22 * k), 2.3, 5.2, 0.1) for k in range(n)]
    P.part(
        i,
        name,
        "strip",
        dict(w=top(5.4, "bar"), d=top(d, "bar"), h=est(0.05, "level with the panel", 0.3)),
        look=dict(type="led_meter"),
        dims=dict(
            opening_w=top(6.5, "opening", 0.2),
            opening_d=top(d + 0.6, "opening", 0.2),
            segment_w=photo(2.3, "B9", "window, laid flat", 0.2),
            segment_d=photo(5.2, "B9", "window, laid flat", 0.2),
            segment_pitch=top(7.22, "windows", 0.05),
            segments=n,
            recess=est(0.6, "shadow in the windows", 0.3),
        ),
        profile=dict(
            kind="black bar with sunk windows",
            c="drw",
            src="G6",
            tol=0.3,
            base="top face",
            solids=[
                dict(xy=mid(0, 0, 5.4, d, 0.3), holes=wins, h=1.0, at=[0, 0, -0.95], colour="#17181a"),
                dict(box=[5.4, d, 0.3], at=[0, 0, -1.2], colour="#0a0a0b"),
            ]
            + [dict(box=[2.3, 5.2, 0.3], at=[0, r3(y0 + 7.22 * k), -0.9], colour="#515a66") for k in range(n)],
        ),
        material="black plastic, tinted windows",
        colour="#17181a",
        finish="matt bar, windows dull blue-grey when they are off",
        light=dict(colour="#1fe02a", when="PK and +10 blue, the next three white, all below green"),
        refs=[("G6", "outlines"), ("B9", "unlit, laid flat"), ("B27", "lit"), ("KT", "colours")],
        build=[f"Bar with {n} sunk windows, 7.22 mm apart.", "Dark gap of about 0.5 mm round it."],
    )
P.part(
    "switch_blind",
    "Slide switch opening, black blind",
    "other",
    dict(w=est(12.5, "hidden under the panel", 2), d=est(9.0, "hidden under the panel", 2), h=est(0.4, "thin plastic", 0.3)),
    look=dict(type="blind"),
    profile=dict(
        kind="flat plate",
        c="est",
        src="B9",
        tol=1,
        base="2.4 mm below the top face",
        solids=[dict(box=[12.5, 9.0, 0.4], colour="#0a0a0b")],
    ),
    material="black plastic",
    colour="#0a0a0b",
    finish="matt",
    refs=[("B9", "black in the opening"), ("W14", "assign switches")],
    build=["Flat black plate under each slide switch opening; the spare part shows it as one piece with the lever."],
)
P.part(
    "slide_switch",
    "Slide switch lever",
    "switch",
    dict(w=top(5.3, "lever", 0.2), d=top(5.9, "lever", 0.2), h=rear(0.45, "lever above the top face", 0.3)),
    look=dict(type="switch", style="slide", cap_color="#1b1c1e"),
    dims=dict(
        mark_w=photo(1.2, "B9", "white bar", 0.2),
        mark_d=photo(4.7, "B9", "white bar", 0.2),
        travel=top(2.4, "lever drawn in both places", 0.4),
    ),
    profile=dict(
        kind="block with a white bar",
        c="drw",
        src="G6",
        tol=0.3,
        base="top face",
        solids=[
            dict(inset=[[0, -2.0], [0, 0.2], [0.25, 0.45]], w=5.3, d=5.9, r=0.5, colour="#1b1c1e"),
            dict(box=[1.2, 4.7, 0.06], at=[0, 0, 0.42], colour=INK),
        ],
    ),
    material="plastic",
    colour="#1b1c1e",
    finish="satin black, white bar",
    motion=dict(kind="slide", axis="x", travel_mm=top(2.4, "two positions; the assign switches have three", 0.6)),
    refs=[("G6", "outline"), ("B9", "USB 1/USB 2, laid flat"), ("W14", "assign switches"), ("KT4", "render")],
    build=["Block with a white bar, in a wider black opening."],
)
shop(["slide_switch", "switch_blind"], "PT1110664302", "PT1110664302", "slide switch lever with its blind")
CAPW, CAPN = [[-10.1, 1.6], [-9.65, 16.0], [-9.2, 16.6], [9.2, 16.6], [9.65, 16.0], [10.1, 1.6]], [
    [-4.55, 1.6],
    [-2.85, 16.2],
    [-2.4, 16.6],
    [2.4, 16.6],
    [2.85, 16.2],
    [4.55, 1.6],
]
for i, name, turned in (("cap_channel", "Channel fader cap", False), ("cap_cross", "Crossfader cap", True)):
    A, B = (CAPN, CAPW) if turned else (CAPW, CAPN)
    big = dict(
        cap=dict(
            w=top(9.1 if turned else 20.2, "cap", 0.2),
            d=top(20.2 if turned else 9.1, "cap", 0.2),
            h=rear(16.6, "top of the cap above the top face"),
            color="#151517",
            line=True,
            line_color=INK,
        )
    )
    WL = [[r3(x * 1.004), round(z + (0.04 if z > 2 else 0), 2)] for x, z in CAPW]
    LN = [[-0.55, 1.6], [-0.55, 16.64], [0.55, 16.64], [0.55, 1.6]]
    band = dict(pts=LN, d=24, within=dict(side=WL, w=12)) if turned else dict(pts=WL, d=12, within=dict(side=LN, w=24))
    P.part(
        i,
        name,
        "fader_cap",
        big,
        look=dict(type="crossfader" if turned else "channel_fader"),
        dims=dict(
            gap_under_cap=rear(1.6, "lower edge above the panel"),
            top_w=rear(19.3, "upper edge, long side", 0.2),
            top_d=top(5.7, "flat top; the straight front picture shows 5.5", 0.3),
            line_w=photo(1.1, "DF", "white band, 1.0 to 1.3 mm", 0.3),
        ),
        profile=dict(
            kind="tall wedge with a white band over its top and down both ends",
            c="drw",
            src="G10",
            tol=0.3,
            base="top face",
            solids=[
                dict(pts=A, d=24, within=dict(side=B, w=24), colour="#151517"),
                dict(**band, colour=INK),
                dict(
                    box=[1.0 if not turned else 3.0, 3.0 if not turned else 1.0, 5.0],
                    at=[0, 0, -2.5],
                    colour="#a8a8a6",
                    metal=True,
                ),
            ],
        ),
        material="plastic",
        colour="#151517",
        finish="satin black, band white",
        motion=dict(kind="slide", travel_mm=top(44.7 if turned else 45.3, "first to last line of the scale", 0.4)),
        refs=[
            ("G10", "from behind"),
            ("G6", "from above"),
            ("W14", "close up"),
            ("DF", "crossfader seen along its band"),
            ("KT4", "render"),
        ],
        build=[
            "Wedge: both outlines share one body.",
            "White band 1.1 mm wide over the top and down both short ends.",
            "Metal lever of the fader below it.",
        ],
    )
shop(["cap_channel", "cap_cross"], "PT1110664202", "PT1110664202", "fader cap")
shop("cap_channel", "VRS50304524", "VRS50304524", "the channel fader unit under the panel")
P.part(
    "xf_light",
    "Crossfader side light",
    "led",
    dict(w=top(2.2, "window", 0.1), d=top(2.2, "window", 0.1), h=est(0.05, "level with the plate", 0.1)),
    look=dict(type="lamp", style="led"),
    profile=dict(
        kind="flat lens",
        c="drw",
        src="G6",
        tol=0.2,
        base="top face",
        solids=[dict(box=[2.2, 2.2, 0.8], at=[0, 0, -0.75], colour="#6d7680")],
    ),
    material="milky plastic",
    colour="#6d7680",
    finish="satin",
    light=dict(colour="#ffffff", when="lit for the side that is open"),
    refs=[("G6", "outline"), ("KT4", "lit"), ("B5", "unlit")],
    build=["Small square lens beside A and B."],
)
P.part(
    "display_window",
    "Display window with its raised frame",
    "display",
    dict(w=top(58.5, "frame", 0.3), d=top(72.4, "frame", 0.3), h=rear(0.85, "frame above the top face", 0.3)),
    look=dict(type="display"),
    dims=dict(
        opening_w=top(59.4, "opening in the panel", 0.2),
        opening_d=top(73.2, "opening in the panel", 0.2),
        glass_w=T["F49"].w,
        glass_d=T["F49"].h,
        window_w=T["F51"].w,
        window_d=T["F51"].h,
        active_w=pub(35, "G83"),
        active_d=pub(17, "G83"),
        glass_below_frame=est(0.6, "shadow at the edge of the glass", 0.4),
    ),
    profile=dict(
        kind="flat frame round a black glass, two displays behind it",
        c="drw",
        src="G6",
        tol=0.3,
        base="top face",
        solids=[
            dict(
                xy=mid(0, 0, 58.5, 72.4, 0.4),
                holes=[mid(-0.2, -0.06, 54.35, 68.43, 0.2)],
                h=1.9,
                at=[0, 0, -1.5],
                colour="#1a1b1d",
            ),
            dict(
                xy=mid(0, 0, 57.6, 71.5, 0.4),
                holes=[mid(-0.2, -0.06, 54.35, 68.43, 0.2)],
                h=0.45,
                at=[0, 0, 0.4],
                colour="#1a1b1d",
            ),
            dict(box=[54.4, 68.4, 1.0], at=[-0.2, -0.06, -0.75], colour="#060608"),
            dict(box=[35.0, 17.0, 0.02], at=[-0.11, -19.05, 0.25], colour="#101218"),
            dict(box=[35.0, 17.0, 0.02], at=[-0.11, 14.32, 0.25], colour="#101218"),
        ],
    ),
    material="clear plastic, black print behind it",
    colour="#060608",
    finish="gloss",
    light=dict(colour="#c8f4ff", where="white-blue letters on black"),
    printed=dict(
        text=["ECHO", "FX ASSIGN: CHANNEL 1", "FREQUENCY: ALL BANDS", "INPUT TEMPO 125.0 BPM", "FX TIME 1/2 BEAT", "239ms"],
        note="what the displays show in the photos; upper display: effect name, target and band; lower display: tempo and time",
    ),
    refs=[
        ("G6", "outlines"),
        ("W5", "both displays lit"),
        ("B9", "off, laid flat"),
        ("LD", "render from close by"),
        ("B29", "lower edge"),
    ],
    build=[
        "Frame 0.85 mm proud with a broken edge.",
        "Black glass 54.4 x 68.4 mm, 0.6 mm lower.",
        "Two active fields 35 x 17 mm.",
    ],
)
P.spare(
    "display_window",
    "OTWEO012864BWPP",
    next(r["url"] for r in P.saved if "OTWEO012864BWPP" in r["file"]),
    SHOP,
    "one display on its flat cable, 128 x 64 dots",
)
PILLS = [
    (-5.97, -47.1, 4.2),
    (6.03, -47.1, 4.2),
    (-5.97, -31.0, 4.2),
    (6.03, -31.0, 4.2),
    (-5.97, -14.9, 4.2),
    (6.03, -14.9, 4.2),
    (-4.9, 1.2, 6.2),
    (4.97, 1.2, 6.2),
    (-5.97, 17.25, 4.2),
    (6.03, 17.25, 4.2),
    (-5.97, 33.35, 4.2),
    (6.03, 33.35, 4.2),
    (-5.97, 49.45, 4.2),
    (6.03, 49.45, 4.2),
]
P.part(
    "touch_strip",
    "FX touch strip with its frame",
    "strip",
    dict(w=top(28.3, "frame", 0.3), d=top(135.4, "frame", 0.3), h=est(0.85, "frame as high as the display frame", 0.4)),
    look=dict(type="touch_strip"),
    dims=dict(
        opening_w=top(29.2, "opening", 0.2),
        opening_d=top(136.2, "opening", 0.2),
        strip_w=top(20.1, "touch field", 0.2),
        strip_d=top(128.6, "touch field", 0.2),
        depth=photo(1.6, "KA", "touch field below the frame, read off the sloping inner edge", 0.8),
        pill_w=top(4.2, "raised mark", 0.2),
        pill_long_w=top(6.2, "raised mark in the middle", 0.2),
        pill_d=top(1.9, "raised mark", 0.2),
    ),
    profile=dict(
        kind="frame with sloping inner sides round a sunk touch field with fourteen raised marks",
        c="drw",
        src="G6",
        tol=0.4,
        base="top face",
        solids=[
            dict(inset=[[0, -1.5], [0, 0.5], [0.35, 0.85]], w=28.3, d=135.4, r=0.6, colour="#17181a"),
            dict(inset=[[2.2, -0.75], [0, 0.9]], w=24.7, d=133.1, r=0.3, cut=True, colour="#17181a"),
            dict(box=[20.1, 128.6, 0.3], at=[0, 0.05, -1.02], colour="#101113"),
        ]
        + [dict(xy=mid(x, y, w, 1.9, 0.94), h=0.3, at=[0, 0, -0.75], colour="#17181a") for x, y, w in PILLS],
    ),
    material="black plastic",
    colour="#101113",
    finish="satin; the figures inside show only while they are lit",
    light=dict(colour="#ffffff", where="one figure: 8, 4, 2, 1, 1/2, 1/4, 1/8 or 1/16"),
    refs=[("G6", "outlines, marks and figures"), ("W7", "close up"), ("NB", "close up"), ("KA", "sloping inner edge")],
    build=[
        "Frame with sloping inner sides, touch field sunk 1.6 mm.",
        "Seven pairs of raised marks, 16.1 mm apart; the middle pair is longer.",
        "Figures behind the surface, dark until they are lit.",
    ],
    unknown=["exact depth of the touch field"],
)
USBI = [[-0.35, 5.6], [0.35, 5.6], [0.35, -3.2], [1.1, -3.2], [0, -4.6], [-1.1, -3.2], [-0.35, -3.2]]
P.part(
    "usb_flap",
    "USB socket under a rubber flap",
    "socket",
    dict(w=top(15.9, "flap", 0.2), d=top(21.0, "flap", 0.2), h=rear(1.6, "flap above the top face", 0.3)),
    look=dict(type="socket", style="usb_b flap"),
    dims=dict(
        tab_w=top(7.4, "tab at its rear edge", 0.2),
        tab_d=top(4.0, "tab", 0.2),
        tab_h=rear(2.55, "tab above the top face", 0.3),
        opening_w=est(12.6, "USB B socket under the flap, hidden", 1),
        opening_d=est(14.6, "hidden", 2),
    ),
    profile=dict(
        kind="rounded flap with a raised tab and a USB sign",
        c="drw",
        src="G6",
        tol=0.3,
        base="top face",
        solids=[
            dict(inset=[[0, 0], [0, 1.2], [0.4, 1.6]], w=15.9, d=21.0, r=1.4, colour="#1b1b1d"),
            dict(inset=[[0, 0], [0, 2.1], [0.4, 2.55]], w=7.4, d=4.0, r=0.6, at=[0, -10.6, 0], colour="#1b1b1d"),
            dict(xy=USBI, h=0.12, at=[0, 0, 1.58], colour="#1f1f21"),
            dict(cyl=[1.9, 0.12], at=[0, 5.0, 1.58], colour="#1f1f21"),
        ],
    ),
    material="rubber",
    colour="#1b1b1d",
    finish="matt black, sign raised",
    standard="USB 2.0 type B below",
    detail=["The tab lies at the rear edge on the real units and in the guide; the maker's renders show it at the front."],
    motion=dict(kind="lift", note="pulls up and stays on its strap"),
    refs=[("G6", "outline"), ("B9", "both, laid flat"), ("W3", "one open with a cable"), ("MU", "render")],
    build=["Rounded pad, raised tab, small raised USB sign."],
    unknown=["the socket itself: only seen with a cable in it"],
)
shop("usb_flap", "PT1130136", "PT1130136", "rubber flap with its strap")
XH = lambda: [circle(3.9, 0, 2.6, 20), circle(-3.9, 0, 2.6, 20), circle(0, 4.1, 2.6, 20)]
P.part(
    "combo",
    "XLR/6.3 mm combo socket MIC 1",
    "socket",
    dict(dia=rear(23.6, "flange", 0.2), h=rear(0.9, "flange above the top face", 0.3)),
    look=dict(type="socket", style="combo"),
    dims=dict(
        opening_dia=est(22.4, "hidden under the flange", 0.8),
        insert_dia=photo(14.7, "B9", "laid flat; the guide draws 15.9", 0.4),
        jack_dia=top(6.4, "middle opening", 0.3),
        front_below_panel=photo(
            0.0, "B9+KA", "front of the insert: 0 to 0.5 below the panel in the photo, 0.6 above it in the render", 0.8
        ),
    ),
    profile=dict(
        kind="flange, round gap, insert with one round opening and three pin holes",
        c="drw",
        src="G6",
        tol=0.3,
        base="top face",
        solids=[
            dict(
                rz=[[9.9, -4], [11.0, -4], [11.0, 0], [11.8, 0], [11.8, 0.55], [11.3, 0.9], [10.3, 0.9], [9.9, 0.4], [9.9, -4]],
                colour="#151517",
            ),
            dict(xy=circle(0, 0, 14.7, 48), holes=[circle(0, 0, 6.6, 32)], h=10.5, at=[0, 0, -10.5], colour="#1e1f21"),
        ]
        + [dict(cyl=[2.8, 10], at=[x, y, -9.3], cut=True, colour="#050505") for x, y in ((3.9, 0), (-3.9, 0), (0, 4.1))]
        + [
            dict(cyl=[22, 0.5], at=[0, 0, -10.9], colour="#050505"),
            dict(box=[4.6, 3.2, 2.0], at=[0, -8.8, -1.6], colour="#17181a"),
        ],
    ),
    material="black plastic",
    colour="#151517",
    finish="satin black",
    standard="XLR 3 female + 6.3 mm TRS combo",
    detail=["Release tab at the rear.", "The maker's renders show two screws beside this socket; the real units have none."],
    refs=[("G6", "rings and openings"), ("G10", "height of the flange"), ("B9", "laid flat"), ("W20", "from the front left")],
    build=["Flange ring, wide dark gap, insert level with the panel with a 6.6 mm hole and three pin holes."],
    unknown=["depth"],
)
hexa = lambda af, turn=0: [
    [r3(af / math.sqrt(3) * math.cos(math.radians(60 * k + turn))), r3(af / math.sqrt(3) * math.sin(math.radians(60 * k + turn)))]
    for k in range(6)
]
NICK = "#c9c8c3"


def jack(id, name, turn, h, src, refs, topface):
    s = (lambda v, how, tol=0.2: top(v, how, tol)) if topface else (lambda v, how, tol=0.2: rear(v, how, tol))
    ro_ = 4.75 if topface else 5.4
    P.part(
        id,
        name,
        "socket",
        dict(dia=s(12.7, "corners of the nut"), **({"h": h} if topface else {"protrude": h})),
        look=dict(type="socket", style="jack_6_35"),
        dims=dict(
            nut_af=s(11.0 if topface else 11.6, "nut, across flats", 0.4),
            thread_dia=s(9.5, "thread"),
            front_ring_dia=s(9.5, "sleeve") if topface else photo(10.8, "B8", "round bright lip in front of the nut", 0.4),
            bore_dia=s(6.35, "opening"),
            nut_h=photo(2.2, "DF", "5.5 px at 2.44 px per mm", 0.4),
            **(dict(opening_dia=top(9.6, "opening", 0.4)) if topface else {}),
        ),
        profile=dict(
            kind="hex nut on a threaded sleeve",
            c="drw",
            src=src,
            tol=0.4,
            base="panel",
            solids=[
                dict(xy=hexa(11.0, turn), holes=[circle(0, 0, 6.35, 32)], h=2.2, colour=NICK, metal=True),
                dict(
                    rz=[
                        [3.2, -8],
                        [4.75, -8],
                        [ro_, 0],
                        [ro_, float(h) - 0.6],
                        [ro_ - 0.5, float(h)],
                        [3.6, float(h)],
                        [3.2, float(h) - 0.4],
                        [3.2, -8],
                    ],
                    colour=NICK,
                    metal=True,
                ),
                dict(cyl=[6.6, 0.4], at=[0, 0, -8.2], colour="#050505"),
            ],
        ),
        material="nickel plated",
        colour=NICK,
        finish="bright nickel",
        standard="6.35 mm TRS",
        refs=refs,
        build=["Hex nut 2.2 mm high, threaded sleeve in it, dark bore of 6.35 mm."],
        unknown=[] if topface else ["how far the sleeve stands out"],
    )


jack(
    "jack_phones",
    "Headphones socket 6.3 mm",
    30,
    photo(6.6, "DF", "straight front picture: 16.5 px at 2.44 px per mm", 0.6),
    "G6",
    [("G6", "nut and sleeve"), ("B5", "from the front"), ("W14", "far left"), ("KT4", "render")],
    True,
)
jack(
    "jack_rear",
    "Rear socket 6.3 mm",
    0,
    est(3.5, "sleeve on the photos of the rear", 1.2),
    "G10",
    [("G10", "nut and sleeve"), ("B8", "seven of them"), ("KR", "render"), ("LQ3", "from above")],
    False,
)
P.part(
    "jack_35",
    "Headphones socket 3.5 mm",
    "socket",
    dict(dia=C(23.75, 405.5, 7.0).w, h=est(0.6, "thin ring just proud", 0.5)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(opening_dia=top(7.05, "opening", 0.2), bore_dia=top(3.8, "opening of the socket", 0.3)),
    profile=dict(
        kind="bright ring with a bore",
        c="drw",
        src="G6",
        tol=0.3,
        base="top face",
        solids=[
            dict(rz=[[1.9, -6], [3.5, -6], [3.5, 0.3], [3.2, 0.6], [2.2, 0.6], [1.9, 0.3], [1.9, -6]], colour=NICK, metal=True),
            dict(cyl=[4, 0.4], at=[0, 0, -6.2], colour="#050505"),
        ],
    ),
    material="nickel plated",
    colour=NICK,
    finish="bright",
    standard="3.5 mm TRS",
    refs=[("G6", "rings"), ("B6", "between two screws"), ("KT4", "render")],
    build=["Bright ring 7 mm with a 3.8 mm bore."],
)

# ---- 6. sockets of the rear -----------------------------------------------------------------------------------------------------------
GOLD = "#c8a24a"
for i, name, col, word in (
    ("rca_white", "RCA socket, white insert (left)", "#e9e9e6", "white"),
    ("rca_red", "RCA socket, red insert (right)", "#c31f1c", "red"),
    ("rca_black", "RCA socket, black insert (digital)", "#1a1a1b", "black"),
):
    P.part(
        i,
        name,
        "socket",
        dict(
            dia=rear(8.4, "sleeve", 0.2),
            protrude=photo(7.0, "B9", "tip of the sleeves behind the rear edge, solved camera 7.4", 1.2),
        ),
        look=dict(type="socket", style="rca", ring_color=col),
        dims=dict(
            panel_hole_dia=rear(12.1, "round recess in the wall", 0.2),
            collar_dia=rear(11.2, "collar", 0.2),
            insert_dia=rear(7.4, "insert", 0.2),
            bore_dia=rear(4.0, "opening for the pin", 0.3),
        ),
        profile=dict(
            kind="gold sleeve round a coloured insert, on a round black collar",
            c="drw",
            src="G10",
            tol=0.4,
            base="rear wall",
            solids=[
                dict(rz=ring(6.05, 4.0, -0.2, 0.05), colour="#0a0a0b"),
                dict(rz=ring(5.6, 4.0, 0, 0.9, 0.2), colour="#171719"),
                dict(rz=ring(4.2, 3.7, 0, 7.0, 0.2), colour=GOLD, metal=True),
                dict(rz=ring(4.75, 4.0, 0.7, 1.4, 0.2), colour=GOLD, metal=True),
                dict(rz=ring(3.7, 1.7, 0, 6.6, 0.2), colour=col),
                dict(cyl=[3.6, 0.3], at=[0, 0, 0.2], colour="#050505"),
            ],
        ),
        material="gold plated brass, plastic",
        colour=GOLD,
        finish=f"bright gold, {word} insert",
        standard="RCA/cinch",
        refs=[
            ("G10", "rings"),
            ("B8", "all of them"),
            ("LQ9", "all of them"),
            ("B9", "sleeves seen from above"),
            ("MP", "render"),
        ],
        build=["Black collar, gold sleeve, coloured insert with a 3.4 mm bore."],
    )
P.part(
    "xlr_out",
    "XLR socket MASTER, male",
    "socket",
    dict(dia=rear(23.1, "flange", 0.2), protrude=est(1.8, "thin flange", 0.8)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        well_dia=rear(16.7, "well", 0.2),
        pin_dia=rear(2.5, "pin", 0.3),
        pin_circle_r=rear(4.5, "pins", 0.3),
        depth=est(12, "usual depth", 2),
    ),
    profile=dict(
        kind="round flange with a deep well and three pins",
        c="drw",
        src="G10",
        tol=0.4,
        base="rear wall",
        solids=[
            dict(rz=ring(11.55, 8.35, 0, 1.8, 0.4), colour="#1b1b1d"),
            dict(rz=ring(9.2, 8.35, -12, 0.1), colour="#121213"),
            dict(cyl=[17, 0.4], at=[0, 0, -12.2], colour="#070707"),
        ]
        + [dict(cyl=[2.4, 10.5], at=[x, y, -11.9], colour=GOLD, metal=True) for x, y in ((-4.5, 0), (4.5, 0), (0, 4.5))],
    ),
    material="black plastic or painted metal, gold plated pins",
    colour="#1b1b1d",
    finish="satin black",
    standard="XLR 3 male",
    refs=[("G10", "rings and pins"), ("B8", "both"), ("KR", "render")],
    build=["Flange, well 12 mm deep, three gold pins: two above, one below."],
    unknown=["depth"],
)
P.part(
    "din",
    "5-pin DIN socket MIDI OUT",
    "socket",
    dict(dia=rear(17.6, "ring", 0.2), protrude=est(0.5, "ring just proud of the wall", 0.5)),
    look=dict(type="socket", style="din"),
    dims=dict(
        sleeve_dia=rear(14.1, "sleeve", 0.2), insert_dia=rear(12.1, "insert", 0.2), pin_circle_r=est(3.5, "DIN 41524", 0.2)
    ),
    profile=dict(
        kind="grey metal ring, black sleeve and insert with five openings",
        c="drw",
        src="G10",
        tol=0.4,
        base="rear wall",
        solids=[
            dict(rz=ring(8.8, 7.05, -1, 0.5, 0.2), colour="#8d8c88", metal=True),
            dict(rz=ring(7.05, 6.5, -8, -0.2), colour="#0f0f10"),
            dict(cyl=[13, 0.3], at=[0, 0, -8.2], colour="#050505"),
            dict(
                xy=circle(0, 0, 12.1, 40),
                holes=[circle(x, y, 1.7, 14) for x, y in ((3.5, 0), (2.5, 2.5), (0, 3.5), (-2.5, 2.5), (-3.5, 0))],
                h=7.8,
                at=[0, 0, -8],
                colour="#232326",
            ),
            dict(box=[2.6, 1.8, 3], at=[0, -5.6, -2.6], cut=True, colour="#050505"),
        ],
    ),
    material="metal ring, black plastic",
    colour="#1b1b1d",
    finish="dull grey metal ring, insert satin black",
    standard="DIN 41524, 5 pins",
    refs=[("G10", "rings, notch at the top"), ("B8", "straight on"), ("MP", "render")],
    build=["Ring, sleeve, insert with five openings in the lower half and a notch at the top."],
)
P.part(
    "rj45",
    "RJ45 socket LINK",
    "socket",
    dict(
        w=RE["F868"].w,
        hgt=photo(15.3, "KR", "dark opening: 29.0 to 13.6 mm above the case bottom", 0.4),
        protrude=est(0.3, "metal shell just proud of the wall", 0.4),
    ),
    look=dict(type="socket", style="rj45"),
    dims=dict(
        hole_w=rear(13.2, "opening", 0.4),
        hole_h=photo(10.6, "B8", "opening", 0.8),
        latch_w=rear(9.2, "latch notch at the top", 0.4),
        led_w=photo(2.6, "B8", "lights in the upper corners", 0.5),
    ),
    profile=dict(
        kind="metal shell with a stepped opening and two lights",
        c="drw",
        src="G10",
        tol=0.4,
        base="rear wall",
        solids=[
            dict(
                xy=rr(-8.3, -7.6, 8.3, 7.6, 0.2),
                holes=[
                    [[-6.6, 5.6], [6.6, 5.6], [6.6, -1.6], [4.6, -1.6], [4.6, -5.2], [-4.6, -5.2], [-4.6, -1.6], [-6.6, -1.6]]
                ],
                h=11,
                at=[0, 0, -10.7],
                colour="#bdbcb6",
                metal=True,
            ),
            dict(box=[15, 14, 0.4], at=[0, 0, -10.9], colour="#090909"),
            dict(box=[2.6, 1.5, 0.1], at=[-6.1, -5.6, 0.27], colour="#6f9a52"),
            dict(box=[2.6, 1.5, 0.1], at=[6.1, -5.6, 0.27], colour="#a89a3c"),
            dict(box=[8.2, 0.5, 5], at=[0, 5.0, -7], colour=GOLD, metal=True),
        ],
    ),
    material="nickel plated steel, black plastic",
    colour="#bdbcb6",
    finish="bright metal, green light left, amber light right",
    standard="RJ45 with lights",
    refs=[("G10", "outlines"), ("B8", "five of them"), ("MP", "render"), ("KR", "render, straight")],
    build=["Metal shell in a white field, stepped opening with the latch at the top.", "Two small lights in the upper corners."],
)
P.part(
    "link_field",
    "White field round the LINK sockets",
    "label",
    dict(
        w=rear(104.3, "field", 0.3),
        hgt=photo(19.1, "KR", "field: 31.0 to 11.9 mm above the case bottom; the photo gives 12.1", 0.3),
        h=est(0.05, "white print", 0.05),
    ),
    look=dict(type="label"),
    profile=dict(
        kind="flat white print with five openings",
        c="drw",
        src="G10",
        tol=0.3,
        base="rear wall",
        solids=[
            dict(
                xy=rr(-52.15, -9.55, 52.15, 9.55, 0),
                holes=[mid(x, 0.1, 17.1, 15.5, 0.1) for x in (-41.55, -20.95, -0.35, 20.25, 40.85)],
                h=0.05,
                colour="#eeeeec",
            )
        ],
    ),
    material="white print",
    colour="#eeeeec",
    finish="satin white",
    refs=[("G10", "outline; its lower end is hidden by the numbers"), ("B8", "whole field"), ("KR", "render")],
    build=["Flat white rectangle with five openings for the sockets."],
)
P.part(
    "inlet",
    "Mains inlet (IEC C14)",
    "socket",
    dict(w=RE["F863"].w, hgt=RE["F863"].h, protrude=est(1.5, "flange on the photos", 0.8)),
    look=dict(type="socket", style="iec_c14"),
    dims=dict(
        hole_w=rear(18.0, "opening", 0.4),
        hole_h=rear(25.0, "opening", 0.4),
        pin_w=rear(4.0, "pin", 0.2),
        depth=est(15, "usual depth", 1.5),
    ),
    profile=dict(
        kind="flange with a keyed opening standing on its side, three pins",
        c="drw",
        src="G10",
        tol=0.4,
        base="rear wall",
        solids=[
            dict(
                xy=mid(0, 0, 24.65, 31.7, 2.4),
                holes=[[[-8.6, -6.7], [-3.7, -12.6], [9.0, -12.6], [9.0, 12.6], [-3.7, 12.6], [-8.6, 6.7]]],
                h=1.5,
                colour="#161618",
            ),
            dict(
                xy=mid(0, 0, 20.4, 28, 1),
                holes=[[[-8.6, -6.7], [-3.7, -12.6], [9.0, -12.6], [9.0, 12.6], [-3.7, 12.6], [-8.6, 6.7]]],
                h=15,
                at=[0, 0, -15],
                colour="#131315",
            ),
            dict(box=[19, 27, 0.4], at=[0, 0, -15.2], colour="#060606"),
        ]
        + [
            dict(box=[4.0, 2.0, 12], at=[x, y, -14.9], colour="#c9c8c3", metal=True)
            for x, y in ((2.8, -7.0), (-1.9, 0), (2.8, 7.0))
        ],
    ),
    material="black plastic, nickel plated pins",
    colour="#161618",
    finish="satin black",
    standard="IEC 60320 C14",
    refs=[("G10", "outline"), ("B8", "straight on"), ("KR", "render")],
    build=["Flange with round corners, keyed opening 15 mm deep, cut corners toward the power switch.", "Three flat pins."],
    unknown=["depth"],
)
P.part(
    "power",
    "Power switch",
    "switch",
    dict(w=RE["F865"].w, hgt=RE["F865"].h, protrude=est(2.5, "frame on the photos", 1.2)),
    look=dict(type="switch", style="push", cap_color="#17171a"),
    dims=dict(key_w=rear(12.5, "key", 0.5), key_h=rear(16.2, "key", 0.5)),
    profile=dict(
        kind="rounded frame round a flat key",
        c="drw",
        src="G10",
        tol=0.4,
        base="rear wall",
        solids=[
            dict(inset=[[0, 0], [0, 1.0], [1.0, 2.2], [1.6, 2.5]], w=17.9, d=21.9, r=3.6, colour="#141416"),
            dict(inset=[[0.4, 0.6], [0, 2.6]], w=13.3, d=17.0, r=0.8, cut=True, colour="#0a0a0b"),
            dict(inset=[[0, 0.2], [0, 1.7], [0.5, 2.1]], w=12.5, d=16.2, r=0.8, colour="#17171a"),
        ],
    ),
    material="plastic",
    colour="#141416",
    finish="satin black",
    motion=dict(kind="press", axis="z", travel_mm=est(3, "latching mains switch", 1.5)),
    refs=[("G10", "outline"), ("B8", "straight on"), ("KR", "render")],
    build=["Rounded frame with a sloping edge, flat key in it."],
    unknown=["how far it stands out"],
)
P.part(
    "ground_post",
    "Ground post",
    "terminal",
    dict(dia=rear(9.0, "nut", 0.2), protrude=photo(10.9, "B9", "published depth 445 mm less the case; the photo gives 13", 1.0)),
    look=dict(type="terminal", style="ground"),
    dims=dict(cap_dia=rear(8.0, "front face", 0.2), centre_dia=rear(4.9, "screw end", 0.3)),
    profile=dict(
        kind="knurled nut on a threaded post",
        c="drw",
        src="G10",
        tol=0.6,
        base="rear wall",
        solids=[
            dict(cyl=[7.0, 2.5], colour="#b9b8b2", metal=True),
            dict(
                rz=[[0, 2.4], [4.4, 2.4], [4.5, 2.8], [4.5, 9.6], [4.0, 10.2], [3.4, 10.3], [2.4, 9.8], [2.0, 10.9], [0, 10.9]],
                colour="#d0cfca",
                metal=True,
            ),
        ]
        + [dict(path=[polar(4.6, 15 * k, 2.6), polar(4.6, 15 * k, 9.8)], dia=0.5, cut=True, colour="#b0afa9") for k in range(24)],
    ),
    material="nickel plated steel",
    colour="#d0cfca",
    finish="bright",
    refs=[
        ("G10", "rings"),
        ("B8", "straight on"),
        ("B9", "seen from above, the piece that sticks out most"),
        ("LQ3", "from above"),
    ],
    build=["Turned nut with fine knurling, 11 mm out of the wall."],
)

# ---- 7. places of the case pieces ------------------------------------------------------------------------------------------------------
HF = float(H)
ph = lambda v, src="B9", how="laid flat", tol=0.4: photo(v, src, how, tol)
P.place("case", "case", CX, CY, 0)
P.place("top_panel", "top_panel", CX, 217.75, round(HF - 2.0, 2), parent="case")
P.place("gloss_left", "top_panel.gloss_left", (2.35 + 45.55) / 2, 217.75, HF, parent="top_panel")
P.place("gloss_master", "top_panel.gloss_master", (202.3 + 241.45) / 2, 217.75, HF, parent="top_panel")
P.place("xf_plate", "xf_plate", top(FP[0]), top(FP[1]), round(HF - 2.0, 2), parent="top_panel")
for n, (x, y) in enumerate(((45.0, 30), (265.9, 30), (45.0, 390), (265.9, 390)), 1):
    P.place(
        "foot",
        f"case.foot_{n}",
        ph(x, "KR", "rear render", 0.8),
        est(y, "distance from the edge never seen", 20),
        0,
        parent="case",
    )
for n, (x, y) in enumerate(SCREW_TOP, 1):
    P.place(
        "screw_hex",
        f"top_panel.screw_{n}",
        ph(x, "B9" if y < 210 else "B6"),
        ph(y, "B9" if y < 210 else "B6"),
        round(HF - 1.6, 2),
        parent="top_panel",
        rot=(23 * n) % 60,
        face="top",
    )
for n, (x, y) in enumerate(SCREW_BAR, 1):
    P.place(
        "screw_hex",
        f"case.screw_bar_{n}",
        ph(x, "B9" if y < 210 else "B6"),
        ph(y, "B9" if y < 210 else "B6"),
        round(HF - 1.5, 2),
        parent="case",
        rot=(19 * n) % 60,
        face="top",
    )
for n, (x, y) in enumerate(SCREW_PLATE, 1):
    P.place(
        "screw_cross",
        f"xf_plate.screw_{n}",
        ph(x, "B6"),
        ph(y, "B6"),
        round(HF - 1.6, 2),
        parent="xf_plate",
        rot=30 * n,
        face="top",
    )
for n, (x, y) in enumerate(SWS + SWA, 1):
    P.place("switch_blind", f"top_panel.blind_{n}", top(x), top(y), round(HF - 2.4, 2), parent="top_panel")
RY = 0.3  # face of the rear wall
P.place(
    "link_field",
    "rear.link_field",
    rear(64.55, "white field"),
    RY,
    photo(UP(21.45), "KR", "white field", 0.3),
    face="rear",
    parent="case",
)
REAR_S = [
    (238.6, 76.1),
    (159.4, 62.4),
    (129.2, 62.4),
    (99.0, 62.4),
    (68.8, 62.4),
    (222.2, 27.7),
    (207.2, 27.7),
    (177.7, 34.9),
    (153.9, 27.7),
    (135.4, 27.7),
    (120.4, 27.7),
    (291.6, 37.0),
    (271.3, 16.6),
    (263.2, 37.0),
    (243.2, 16.6),
]
for n, (x, z) in enumerate(REAR_S, 1):
    P.place(
        "screw_rear",
        f"rear.screw_{n}",
        ph(x, "KR" if n not in (1, 8) else "B8", "straight rear render" if n not in (1, 8) else "straight photo", 0.5),
        RY,
        ph(UP(z), "KR" if n not in (1, 8) else "B8", "straight rear picture", 0.5),
        face="rear",
        parent="case",
        rot=(31 * n) % 90,
    )
SIDE_S = [(416.2, 76.7), (317.5, 76.7), (138.8, 76.7), (21.9, 76.7)]  # y, height above the desk
for side, x in (("right", FX - 1.5), ("left", 1.5)):
    for n, (y, z) in enumerate(SIDE_S, 1):
        if side == "right":
            at = photo(
                y,
                "KA+LQ2",
                "right side laid flat with the solved camera; the photo shows the two in front at 416.8 and 319.4",
                1.0,
            ), photo(z, "KA", "right side laid flat", 1.0)
        else:
            at = est(y, "as on the right side; W20 shows one of them", 2), est(z, "as on the right side", 1.5)
        P.place("screw_hex", f"case.screw_{side}_{n}", round(x, 2), *at, face=side, parent="case", rot=(17 * n) % 60)

# ---- 8. controls of the top ----------------------------------------------------------------------------------------------------------
MIC, SWE, HP, MAS, FXS, FAD, USB = "Microphones", "Sweep FX", "Headphones", "Master", "BPM FX", "Faders", "USB"
CH = lambda i: f"Channel {i + 1}"
xy = lambda x, y, how="centre of the drawn circles": (top(x, how, 0.2), top(y, how, 0.2))
GREEN, BLUE, LWHITE = "#1fe02a", "#1a45ff", "#ffffff"


def dots(x, y, r, dot=0.95, big=None, skip=(), first=-150, last=150, step=30):
    pts = [
        [r3(x + r * math.sin(math.radians(a))), r3(y - r * math.cos(math.radians(a)))]
        for a in range(first, last + 1, step)
        if a not in skip and not (big and a == 0)
    ]
    P.print("printed_dots", None, "G6", points=pts, dot_mm=dot, color=WHITE)
    if big:
        P.print("printed_dots", None, "G6", points=[[x, r3(y - r)]], dot_mm=big, color=WHITE)


def knob(part, id, x, y, section, name, label, ref, marks=None, **kw):
    P.put(part, id, xy(x, y), section, name, label=label, manual_ref=ref, **kw)
    if marks:
        dots(x, y, **marks)


def key(part, id, x, y, section, name, label, ref, light, how="centre of the drawn key", **kw):
    P.put(part, id, xy(x, y, how), section, name, label=label, manual_ref=ref, light=light, **kw)


P.put("combo", "mic.mic1_input", xy(23.65, 43.8), MIC, "MIC 1 input, XLR or 6.3 mm", label="MIC 1", manual_ref="25")
for n, y, py in ((1, 78.99, 70.39), (2, 114.19, 105.61)):
    knob(
        "knob_small",
        f"mic.mic{n}_level",
        15.42,
        y,
        MIC,
        f"MIC {n} level",
        f"MIC {n}",
        "26",
        dict(r=9.2, skip=(30,)),
        sublabel="LEVEL",
        min_max=["-inf", "+20"],
    )
    P.put(
        "peak_led",
        f"mic.mic{n}_light",
        xy(23.94, py),
        MIC,
        f"MIC {n} level light",
        light="#ff2a1e",
        when="green normal, orange middle, red peak",
        manual_ref="26",
    )
key("key_on", "mic.mic1_on", *ROUND["mic1_on"], MIC, "MIC 1 on/off", "ON", "27", GREEN, sublabel="MIC 1")
key("key_on", "mic.mic2_on", *ROUND["mic2_on"], MIC, "MIC 2 on/off", "ON", "27", GREEN, sublabel="MIC 2")
key(
    "key_round",
    "mic.talk_over",
    *ROUND["talk_over"],
    MIC,
    "Talk over: lowers the music while you speak",
    "TALK OVER",
    "28",
    GREEN,
)
knob(
    "knob_small",
    "mic.eq_high",
    23.6,
    149.45,
    MIC,
    "Microphones HIGH",
    "HIGH",
    "29",
    dict(r=9.25, big=1.35),
    min_max=["-15", "+15"],
)
knob(
    "knob_small", "mic.eq_low", 23.6, 184.66, MIC, "Microphones LOW", "LOW", "29", dict(r=9.25, big=1.35), min_max=["-15", "+15"]
)
key("key_rect", "sweep.filter_on", 23.65, 209.1, SWE, "Channel filters on/off", "FILTER", "9", GREEN)
for k, w in (("dub_echo", "DUB ECHO"), ("noise", "NOISE"), ("wash_out", "WASH OUT"), ("gate", "GATE")):
    key("key_round", f"sweep.{k}", *ROUND[k], SWE, f"Sweep effect {w}", w, "11", GREEN)
SW = lambda x, y, w=9.6: dict(y=y, x0=round(x - w / 2, 2), x1=round(x + w / 2, 2), w=8.2)
P.put(
    "slide_switch",
    "hp.split_cue",
    xy(23.64 - 1.0, 275.46, "lever drawn in both places; here in the left one"),
    HP,
    "Split cue off/on",
    label="SPLIT CUE",
    positions=["OFF", "ON"],
    slot=SW(23.64, 275.46),
    manual_ref="32",
)
knob(
    "knob_small",
    "hp.cue_mix",
    23.6,
    305.35,
    HP,
    "Cue mix between CUE and MASTER",
    "CUE MIX",
    "33",
    dict(r=9.25, big=1.35),
    min_max=["CUE", "MASTER"],
)
knob("knob_small", "hp.level", 23.6, 340.55, HP, "Headphones level", "LEVEL", "31", dict(r=9.25), min_max=["-inf", "+10"])
P.put("jack_phones", "hp.out_6_35", xy(24.0, 385.4), HP, "Headphones 6.3 mm", manual_ref="30", icon="headphones")
P.put("jack_35", "hp.out_3_5", xy(23.75, 405.5), HP, "Headphones 3.5 mm", manual_ref="30")
CAP_Y = [313.42, 313.42, 313.42, 313.42]
for i in range(4):
    x, s, n = cx(i), CH(i), i + 1
    P.put(
        "slide_switch",
        f"ch{n}.usb_select",
        xy(x - 1.0, 23.4, "lever drawn in both places; here in the left one"),
        s,
        f"Channel {n}: USB port",
        label="USB 1",
        sublabel="USB 2",
        positions=["USB 1", "USB 2"],
        slot=SW(x, 23.4),
        manual_ref="2",
    )
    knob(
        "knob_stepped",
        f"ch{n}.input_select",
        x,
        43.78,
        s,
        f"Channel {n}: input DIGITAL, LINE, PHONO, USB, DVS",
        "INPUT SELECT",
        "1",
        dict(r=10.6, first=-60, last=60),
        steps=5,
    )
    knob("knob_small_grey", f"ch{n}.level", x, 78.99, s, f"Channel {n} level", "LEVEL", "3", dict(r=9.25), min_max=["MIN", "MAX"])
    for k, y, hi in (("high", 114.19, "+10"), ("mid", 149.45, "+10"), ("low", 184.66, "+6")):
        knob(
            "knob_small",
            f"ch{n}.eq_{k}",
            x,
            y,
            s,
            f"Channel {n} {k.upper()}",
            k.upper(),
            "4",
            dict(r=9.25, big=1.35),
            min_max=["-inf", hi],
        )
    P.put(
        "meter_channel",
        f"ch{n}.meter",
        xy(CH_MET[i][0], 136.8, "bar"),
        s,
        f"Channel {n} level meter",
        manual_ref="5",
        value_range="-40 to +10 dB, PK",
        leds=dict(columns=[round(CH_MET[i][0], 2)], y0=78.9, count=17, pitch=7.22, w=2.3, d=5.2, colors=METER_COL + [GREEN] * 12),
    )
    knob("knob_large_grey", f"ch{n}.filter", x, 219.86, s, f"Channel {n} filter", "FILTER", "8", min_max=["LPF", "HPF"])
    knob(
        "knob_large",
        f"ch{n}.sweep_fx",
        x,
        249.86,
        s,
        f"Channel {n} sweep effect amount",
        "SWEEP FX",
        "10",
        dict(r=10.75, big=1.6),
    )
    key("key_rect", f"ch{n}.cue", x, 273.95, s, f"Channel {n} cue", "CUE", "7", BLUE)
    P.put(
        "bpm_light",
        f"ch{n}.bpm_fx_light",
        xy(x, 293.05, "window"),
        s,
        f"BPM FX light of channel {n}",
        light=LWHITE,
        manual_ref="12",
    )
    P.put(
        "cap_channel",
        f"ch{n}.fader",
        (top(x, "slot", 0.2), top(313.42, "cap at the upper end of its scale, as drawn", 0.2)),
        s,
        f"Channel {n} fader",
        slot=dict(x=round(x, 2), y0=308.3, y1=363.7, w=3.1),
        scale=dict(x0=round(x - 11.5, 2), x1=round(x + 11.5, 2), y0=313.42, y1=358.72, ticks=11, major_every=10),
        travel_mm=45.3,
        manual_ref="6",
    )
    P.put(
        "slide_switch",
        f"ch{n}.xf_assign",
        xy(x, 380.4, "switch, drawn in the middle"),
        s,
        f"Channel {n}: crossfader side A, THRU or B",
        label="THRU",
        positions=["A", "THRU", "B"],
        slot=SW(x, 380.4, 11.7),
        manual_ref="13",
    )
P.put(
    "cap_cross",
    "xf.crossfader",
    (top(123.8, "middle of the scale; the drawing shows it at the left end", 0.3), top(405.5, "slot", 0.2)),
    FAD,
    "Crossfader (FLEX FADER)",
    slot=dict(y=405.5, x0=95.4, x1=151.95, w=3.1),
    scale=dict(y0=394.5, y1=416.8, x0=101.46, x1=146.14, ticks=11),
    travel_mm=44.7,
    manual_ref="14",
)
for k, x in (("a", 71.5), ("b", 176.1)):
    P.put(
        "xf_light",
        f"xf.light_{k}",
        xy(x, 405.5, "window"),
        FAD,
        f"Crossfader light {k.upper()}",
        light=LWHITE,
        label=k.upper(),
        manual_ref="15",
    )
P.put(
    "slide_switch",
    "master.stereo_mono",
    xy(221.85 - 1.0, 23.4, "lever drawn in both places; here in the left one"),
    MAS,
    "Master stereo/mono",
    label="STEREO",
    sublabel="MONO",
    positions=["STEREO", "MONO"],
    slot=SW(221.85, 23.4),
    manual_ref="23",
)
knob(
    "knob_small",
    "master.level",
    221.84,
    43.78,
    MAS,
    "Master level",
    "MASTER",
    "22",
    dict(r=9.25, skip=(30,)),
    min_max=["-inf", "+10"],
)
knob("knob_small", "master.pan", 221.84, 78.99, MAS, "Master pan", "PAN", "24", dict(r=9.25, big=1.6), min_max=["L", "R"])
for k, x in (("l", 215.2), ("r", 228.5)):
    P.put(
        "meter_master",
        f"master.meter_{k}",
        xy(x, 147.7, "bar"),
        MAS,
        f"Master level meter, {'left' if k == 'l' else 'right'}",
        manual_ref="21",
        value_range="-40 to +10 dB, PK",
        leds=dict(columns=[x], y0=100.7, count=14, pitch=7.22, w=2.3, d=5.2, colors=METER_COL + [GREEN] * 9),
    )
knob(
    "knob_large",
    "master.booth",
    221.89,
    219.86,
    MAS,
    "Booth level",
    "BOOTH",
    "20",
    dict(r=10.8, skip=(30,)),
    min_max=["-inf", "+10"],
)
P.put(
    "slide_switch",
    "master.ch_fader_start",
    xy(221.85 - 1.0, 249.8, "lever drawn in both places; here in the left one"),
    MAS,
    "Channel fader start off/on",
    label="CHANNEL FADER START",
    positions=["OFF", "ON"],
    slot=SW(221.85, 249.8),
    manual_ref="19",
)
P.put(
    "slide_switch",
    "master.x_fader_start",
    xy(221.85 - 1.0, 275.46, "lever drawn in both places; here in the left one"),
    MAS,
    "Crossfader start off/on",
    label="X FADER START",
    positions=["OFF", "ON"],
    slot=SW(221.85, 275.46),
    manual_ref="18",
)
knob(
    "knob_stepped",
    "master.ch_fader_contour",
    221.84,
    305.3,
    MAS,
    "Curve of the channel faders",
    "CH FADER CONTOUR",
    "17",
    dict(r=11.15, big=1.7),
)
knob(
    "knob_stepped",
    "master.x_fader_contour",
    221.84,
    340.55,
    MAS,
    "Curve of the crossfader",
    "X FADER CONTOUR",
    "16",
    dict(r=11.15, big=1.7),
)
for n, x in ((1, 261.2), (2, 291.35)):
    P.put("usb_flap", f"fx.usb_{n}", xy(x, 46.5, "flap"), USB, f"USB {n} (type B, computer)", label=f"USB {n}", manual_ref="49")
key("key_round", "fx.utility", *ROUND["utility"], FXS, "Utility menu", "UTILITY", "46", LWHITE)
key("key_round", "fx.midi_clock", *ROUND["midi_clock"], FXS, "MIDI clock start/stop", "MIDI CLOCK", "47", LWHITE)
key(
    "key_round",
    "fx.engine_connect",
    *ROUND["engine_connect"],
    FXS,
    "Engine connect: tempo from the players",
    None,
    "48",
    LWHITE,
    icon="engine sign (headphones with bars)",
)
P.put(
    "display_window",
    "fx.displays",
    xy(276.2, 132.35, "frame"),
    FXS,
    "Two displays: effect above, tempo and time below",
    manual_ref="34",
    screens=[dict(x=276.09, y=113.3, w=35, d=17), dict(x=276.09, y=146.67, w=35, d=17)],
)
key("key_round", "fx.back", *ROUND["back"], FXS, "Back in the menu", "BACK", "40", LWHITE)
knob("knob_encoder", "fx.select_enter", 276.19, 184.66, FXS, "FX select; push: enter", "FX SELECT", "39", sublabel="ENTER")
key("key_round", "fx.fx_cue", *ROUND["fx_cue"], FXS, "Effect in the headphones", "FX CUE", "41", BLUE)
knob(
    "knob_large",
    "fx.channel_assign",
    276.24,
    219.86,
    FXS,
    "Channel of the BPM effect: 1 to 4, X-FADER A, X-FADER B, MIC, MASTER",
    "FX CHANNEL ASSIGN",
    "38",
    dict(r=10.55, first=-105, last=105),
    steps=8,
)
knob(
    "knob_encoder",
    "fx.time_parameter",
    261.12,
    249.76,
    FXS,
    "FX time and parameter; push: beats or milliseconds",
    "FX TIME",
    "42",
)
key("key_tap", "fx.tap", 261.0, 286.3, FXS, "Tap tempo; hold: automatic", "TAP", "44", GREEN, sublabel="-AUTO")
knob(
    "knob_large",
    "fx.frequency",
    261.12,
    322.85,
    FXS,
    "Frequency band of the effect",
    "FX FREQUENCY",
    "45",
    dict(r=10.8, big=1.6),
    min_max=["LOW", "HIGH"],
)
key("key_rect", "fx.instant", 261.1, 369.6, FXS, "Instant mode of the touch strip", "INSTANT", "37", GREEN)
P.put(
    "touch_strip",
    "fx.touch_strip",
    xy(291.3, 306.95, "frame"),
    FXS,
    "FX touch strip: beat length",
    label="TIME DIVISION",
    manual_ref="43",
    field=dict(x0=281.25, x1=301.35, y0=242.75, y1=371.35),
)
key("key_bpm", "fx.bpm_fx_on", 261.15, 402.2, FXS, "BPM effect on/off", "BPM FX ON/OFF", "35", GREEN)
knob(
    "knob_large",
    "fx.wet_dry",
    291.36,
    402.24,
    FXS,
    "Balance of effect and clean sound",
    "WET/DRY",
    "36",
    dict(r=10.2),
    min_max=["MIN", "MAX"],
)

# ---- 9. sockets of the rear ------------------------------------------------------------------------------------------------------------
INP, OUTP, DIG, LINK, PWR = "Inputs", "Outputs", "Digital", "Link", "Power"


def sock(part, id, x, z, section, name, label, ref, **kw):
    P.put(
        part,
        "rear." + id,
        (rear(x, "rear view", 0.2), rear(UP(z), "rear view + feet", 0.3)),
        section,
        name,
        face="rear",
        face_y=RY,
        label=label,
        manual_ref=ref,
        **kw,
    )


sock("power", "power", 284.57, 55.37, PWR, "Power on/off", "POWER", "rear 2")
sock("inlet", "ac_in", 261.23, 64.69, PWR, "Mains inlet", "AC IN", "rear 1")
for k, x, nm, ref in (
    ("send_r", 238.98, "SEND", "rear 8"),
    ("send_l", 220.87, "SEND", "rear 8"),
    ("receive_r", 202.75, "RECEIVE", "rear 9"),
    ("receive_l", 184.64, "RECEIVE", "rear 9"),
):
    sock(
        "jack_rear",
        k,
        x,
        55.24,
        INP if nm == "RECEIVE" else OUTP,
        f"{nm} {'right' if k[-1] == 'r' else 'left'}",
        nm,
        ref,
        sublabel=k[-1].upper(),
    )
sock("ground_post", "ground", 184.67, 69.45, INP, "Ground terminal", None, "rear 11", icon="earth sign")
for k, x in (("r", 281.11), ("l", 252.94)):
    sock(
        "xlr_out",
        f"master_xlr_{k}",
        x,
        26.64,
        OUTP,
        f"MASTER {'right' if k == 'r' else 'left'}, balanced",
        "MASTER",
        "rear 4",
        sublabel=k.upper(),
    )
for k, x, ref in (("master", 229.25, "rear 5"), ("record", 214.18, "rear 6")):
    sock("rca_white", f"{k}_l", x, 34.65, OUTP, f"{k.upper()} left, RCA", k.upper(), ref, sublabel="L")
    sock("rca_red", f"{k}_r", x, 20.6, OUTP, f"{k.upper()} right, RCA", k.upper(), ref, sublabel="R")
for k, x in (("r", 195.74), ("l", 177.63)):
    sock(
        "jack_rear",
        f"booth_{k}",
        x,
        20.44,
        OUTP,
        f"BOOTH {'right' if k == 'r' else 'left'}",
        "BOOTH",
        "rear 7",
        sublabel=k.upper(),
    )
sock("rca_black", "digital_link_in", 160.28, 34.65, DIG, "DIGITAL LINK IN", "DIGITAL LINK IN", "rear 15")
sock("rca_black", "digital_out", 160.28, 20.6, DIG, "DIGITAL OUT", "DIGITAL OUT", "rear 16")
for n, x, z in ((2, 142.54, 34.64), (1, 127.45, 34.64), (4, 142.54, 20.58), (3, 127.45, 20.58)):
    sock("rca_black", f"digital_in_{n}", x, z, DIG, f"DIGITAL IN {n}", str(n), "rear 14")
PHX = [(166.94, 151.85), (136.77, 121.67), (106.58, 91.48), (76.39, 61.28)]
for q, (a, b) in enumerate(PHX):
    n = 4 - q
    for x, kind in ((a, "PHONO"), (b, "LINE")):
        sock("rca_white", f"ch{n}_{kind.lower()}_l", x, 69.45, INP, f"Channel {n} {kind} left", kind, "rear 10", sublabel="L")
        sock("rca_red", f"ch{n}_{kind.lower()}_r", x, 55.38, INP, f"Channel {n} {kind} right", kind, "rear 10", sublabel="R")
sock("jack_rear", "mic2", 45.22, 55.24, INP, "MIC 2 input", "MIC 2", "rear 12")
sock("din", "midi_out", 25.42, 58.63, DIG, "MIDI OUT", "MIDI OUT", "rear 13")
for w, i in (("4", "F870"), ("3", "F869"), ("2", "F868"), ("1", "F867"), ("PC", "F866")):
    P.put(
        "rj45",
        f"rear.link_{w.lower()}",
        (RE[i].x, photo(UP(21.3), "KR", "opening in the white field", 0.3)),
        LINK,
        f"LINK {w}",
        face="rear",
        face_y=RY,
        label=w,
        manual_ref="rear 3",
    )

# ---- 10. printing ------------------------------------------------------------------------------------------------------------------------
GLYPH = [f for f in T.F.values() if f.get("fill") and f["w"] < 9 and f["h"] < 4.5 and f["fill"] != "#ffffff"]


def word(text, x0, y0, x1, y1, more=0.55, src="G6", **kw):
    """the box round the letters: the drawn letters inside the window, or the window itself where a number balloon hides them"""
    L = [f for f in GLYPH if f["x0"] >= x0 - more and f["x1"] <= x1 + more and f["y0"] >= y0 - more and f["y1"] <= y1 + more]
    b = (
        [min(f["x0"] for f in L), min(f["y0"] for f in L), max(f["x1"] for f in L), max(f["y1"] for f in L)]
        if L
        else [x0, y0, x1, y1]
    )
    if max(abs(p - q) for p, q in zip(b, (x0, y0, x1, y1))) > 0.9:
        b = [x0, y0, x1, y1]
    P.text(text, [round(v, 2) for v in b], src, **{**dict(color=WHITE, font=FONT), **kw})


FONT = "wide bold sans, like Helvetica Neue Extended or Microgramma; capitals"
THIN = "normal sans, like Helvetica; capitals"
for t, *b in (
    ("MICROPHONE", 8.7, 20.3, 38.7, 23.0),
    ("MIC 1", 18.7, 57.3, 28.8, 59.7),
    ("MIC 1", 10.1, 66.3, 20.2, 68.6),
    ("LEVEL", 9.6, 91.0, 21.3, 93.2),
    ("MIC 1", 29.5, 85.3, 39.5, 87.6),
    ("MIC 2", 29.2, 102.9, 40.1, 105.2),
    ("MIC 2", 10.1, 101.3, 20.9, 103.5),
    ("LEVEL", 9.6, 126.4, 21.3, 128.6),
    ("HIGH", 18.5, 160.8, 28.5, 163.0),
    ("LOW", 19.0, 196.0, 27.8, 198.3),
    ("SWEEP FX", 14.5, 220.4, 33.3, 222.6),
    ("DUB", 10.0, 236.9, 17.1, 238.8),
    ("ECHO", 8.9, 239.8, 18.3, 241.7),
    ("NOISE", 28.2, 236.9, 38.8, 238.8),
    ("WASH", 8.1, 256.5, 18.5, 258.4),
    ("OUT", 9.9, 259.3, 17.0, 261.3),
    ("GATE", 29.0, 256.5, 38.0, 258.4),
    ("HEADPHONES", 11.2, 267.4, 35.7, 269.4),
    ("ON", 30.0, 274.9, 35.1, 276.8),
    ("SPLIT CUE", 15.1, 281.6, 31.8, 283.5),
    ("CUE MIX", 15.6, 317.3, 31.8, 319.5),
    ("LEVEL", 17.9, 352.0, 29.5, 354.2),
    ("STEREO", 204.2, 22.4, 214.8, 24.3),
    ("MONO", 228.7, 22.4, 237.5, 24.3),
    ("MASTER", 212.8, 30.8, 230.8, 33.5),
    ("PAN", 217.4, 65.5, 226.2, 67.9),
    ("L", 214.9, 88.5, 216.9, 90.6),
    ("R", 226.7, 88.5, 229.0, 90.6),
    ("BOOTH", 214.9, 234.1, 228.7, 236.3),
    ("ON", 228.9, 249.1, 234.0, 251.0),
    ("CHANNEL FADER", 209.0, 256.0, 234.8, 257.9),
    ("START", 217.0, 259.0, 226.8, 260.9),
    ("ON", 228.9, 274.6, 234.0, 276.5),
    ("X FADER", 215.4, 281.5, 228.4, 283.3),
    ("START", 217.0, 284.4, 226.8, 286.3),
    ("CH FADER", 214.1, 319.4, 229.6, 321.2),
    ("CONTOUR", 214.2, 322.4, 229.5, 324.3),
    ("X FADER", 215.4, 355.5, 228.4, 357.4),
    ("CONTOUR", 214.2, 358.4, 229.5, 360.3),
    ("USB 1", 255.6, 59.5, 266.2, 61.8),
    ("USB 2", 285.5, 59.5, 297.0, 61.8),
    ("UTILITY", 249.3, 88.1, 262.1, 90.1),
    ("MIDI", 272.3, 88.1, 279.9, 90.1),
    ("CLOCK", 269.9, 90.8, 282.2, 93.0),
    ("FX SELECT", 265.7, 172.2, 286.3, 174.5),
    ("BACK", 251.7, 194.9, 260.4, 196.9),
    ("ENTER", 270.0, 194.8, 282.5, 197.0),
    ("FX CUE", 290.7, 194.9, 301.6, 197.0),
    ("FX CHANNEL", 264.0, 230.7, 288.6, 233.0),
    ("ASSIGN", 269.2, 234.5, 283.5, 236.7),
    ("-AUTO", 254.4, 295.1, 266.6, 297.3),
    ("LOW", 248.8, 334.7, 256.7, 336.7),
    ("HIGH", 265.0, 334.7, 273.7, 336.7),
    ("FX FREQUENCY", 247.6, 338.6, 274.3, 340.8),
    ("BPM FX", 251.2, 381.3, 271.2, 384.5),
    ("ON/OFF", 254.5, 385.6, 267.7, 387.7),
    ("TIME DIVISION", 277.3, 377.3, 305.0, 379.6),
    ("MIN", 277.9, 412.4, 284.4, 414.4),
    ("MAX", 298.1, 412.4, 305.8, 414.4),
    ("WET/DRY", 282.5, 415.4, 299.9, 417.6),
    ("FILTER", 115.9, 205.7, 131.4, 208.5),
    ("SWEEP FX", 111.0, 261.0, 135.6, 263.9),
    ("BPM FX", 115.3, 286.9, 132.5, 289.3),
):
    word(t, *b)
word("OFF", 11.0, 274.9, 17.2, 276.8, src="KT")
word("OFF", 208.6, 249.1, 214.8, 251.0, src="KT")
word("OFF", 208.6, 274.6, 214.8, 276.5, src="KT")
word(
    "FX TIME",
    253.6,
    259.3,
    267.8,
    261.4,
    src="KT",
    note="real units and renders print FX TIME; the guide draws FX TIME/PARAMETER in two lines",
)
word("TALK", 31.6, 123.0, 38.0, 124.8, src="B9", more=0.1)
word("OVER", 31.2, 125.4, 38.4, 127.2, src="B9", more=0.1)
for t, *b in (
    ("-∞", 6.8, 88.3, 11.4, 90.0),
    ("+20", 19.2, 88.1, 24.0, 90.2),
    ("-∞", 6.8, 123.7, 11.4, 125.4),
    ("+20", 19.2, 123.6, 24.0, 125.7),
    ("-15", 16.3, 158.7, 19.6, 160.1),
    ("+15", 27.6, 158.7, 31.3, 160.1),
    ("-15", 16.3, 193.9, 19.6, 195.3),
    ("+15", 27.6, 193.9, 31.3, 195.3),
    ("CUE", 14.9, 314.8, 19.8, 316.3),
    ("MASTER", 27.3, 314.8, 36.9, 316.3),
    ("-∞", 13.8, 349.2, 18.5, 350.8),
    ("+10", 28.2, 349.3, 31.9, 350.8),
    ("-∞", 213.1, 53.3, 217.9, 55.0),
    ("+10", 225.7, 53.2, 230.5, 55.2),
    ("-∞", 212.5, 230.9, 217.4, 232.5),
    ("+10", 226.3, 230.8, 231.2, 232.8),
    ("1", 263.3, 221.6, 264.4, 223.5),
    ("2", 263.0, 216.0, 264.8, 217.9),
    ("3", 265.7, 211.0, 267.5, 213.0),
    ("4", 271.2, 207.0, 273.0, 208.9),
    ("X-FADER A", 278.2, 206.2, 291.7, 207.9),
    ("X-FADER B", 285.3, 211.1, 298.9, 212.9),
    ("MIC", 287.5, 216.3, 292.4, 218.1),
    ("MASTER", 287.5, 221.8, 297.9, 223.5),
):
    word(t, *b, font=THIN)
SCALE_CH, SCALE_MA = (
    "PK +10 +6 +3 0 -1 -2 -4 -6 -8 -10 -12 -16 -20 -25 -30 -40".split(),
    "PK +10 +6 0 -1 -2 -4 -6 -8 -10 -15 -20 -30 -40".split(),
)
WID = {1: 1.3, 2: 2.3, 3: 3.7}
USB_SIGN = [[-1.4, 0.12], [-1.4, -0.12], [0.6, -0.12], [0.6, -0.45], [1.4, 0], [0.6, 0.45], [0.6, 0.12]]


def usb_sign(x, y):
    P.print(
        "printed_icon",
        [x - 1.4, y - 0.8, x + 1.4, y + 0.8],
        "G6",
        icon="USB sign",
        outlines=[
            [[x + a, y + b] for a, b in USB_SIGN],
            circle(x - 1.1, y, 0.75, 14),
            [[x - 0.6, y], [x - 0.1, y - 0.62], [x + 0.5, y - 0.62], [x + 0.5, y - 0.8], [x - 0.2, y - 0.8], [x - 0.85, y]],
            [[x - 0.3, y], [x + 0.1, y + 0.55], [x + 0.6, y + 0.55], [x + 0.6, y + 0.8], [x, y + 0.8], [x - 0.55, y]],
        ],
        color=WHITE,
    )


for i in range(4):
    x, o = cx(i), cx(i) - cx(2)
    word("USB 1", 131.0 + o, 22.7, 135.9 + o, 24.1, font=THIN)
    word("USB 2", 147.0 + o, 22.7, 152.3 + o, 24.1, font=THIN)
    for t, *b in (
        ("DIGITAL", 126.1, 36.5, 132.7, 37.8),
        ("LINE", 132.6, 32.6, 136.6, 33.9),
        ("PHONO", 137.9, 30.8, 144.7, 32.0),
        ("DVS", 149.9, 36.5, 153.3, 37.8),
        ("MIN", 132.4, 88.7, 137.6, 90.4),
        ("MAX", 144.8, 88.7, 150.9, 90.4),
        ("-∞", 132.6, 158.8, 137.4, 160.6),
        ("+10", 145.1, 158.7, 150.0, 160.6),
        ("-∞", 132.6, 193.9, 137.4, 195.7),
        ("+6", 145.1, 193.8, 148.7, 195.6),
        ("LPF", 130.9, 229.6, 135.8, 231.4),
        ("HPF", 146.4, 229.6, 151.8, 231.4),
        ("THRU", 138.1, 370.8, 144.8, 372.7),
        ("A", 135.6, 373.4, 137.5, 375.0),
        ("B", 145.7, 373.4, 147.4, 375.0),
    ):
        word(t, b[0] + o, b[1], b[2] + o, b[3], font=THIN)
    usb_sign(x + 6.6, 33.3)
    # the HIGH row stands 0.7 mm nearer to the front on the real unit than in the guide
    P.text("HIGH", [r3(136.3 + o), 126.05, r3(146.15 + o), 128.4], "B9", color=WHITE, font=FONT)
    P.text("-∞", [r3(132.6 + o), 123.5, r3(137.4 + o), 125.2], "B9", color=WHITE, font=THIN)
    P.text("+10", [r3(145.1 + o), 123.2, r3(150.0 + o), 125.15], "B9", color=WHITE, font=THIN)
    for t, *b in (
        ("INPUT", 135.5, 55.9, 147.0, 58.2),
        ("SELECT", 133.8, 59.6, 148.6, 61.9),
        ("LEVEL", 135.3, 91.4, 147.1, 93.7),
        ("MID", 137.5, 161.1, 144.9, 163.5),
        ("LOW", 136.8, 196.5, 145.6, 198.8),
        (str(i + 1), 139.0 if i else 139.9, 300.0, 143.3 if i else 141.8, 303.9),
    ):
        word(t, b[0] + o, b[1], b[2] + o, b[3])
    P.print("printed_dots", None, "G6", points=[[r3(x + k), 374.2] for k in (-2.6, 0, 2.6)], dot_mm=0.75, color=WHITE)
    for k, t in enumerate(SCALE_CH):
        y, w = 78.9 + 7.22 * k, WID[len(t)]
        P.text(
            t,
            [r3(x - 20.9 - w / 2), r3(y + 0.25 - 0.82), r3(x - 20.9 + w / 2), r3(y + 0.25 + 0.82)],
            "G6",
            color=WHITE,
            font=THIN,
        )
    P.text("dB", [r3(x - 22.5), 198.5, r3(x - 19.4), 200.2], "G6", color=WHITE, font=THIN)
    # white crescent round the FILTER knob: a circle of 22.8 mm that lies 1.1 mm nearer to the front, less a circle of 19.5 mm, cut off straight above LPF and HPF
    a0, a1 = math.degrees(math.asin(7.65 / 11.4)), math.degrees(math.asin(8.75 / 9.75))
    ro = [
        [r3(x + 11.4 * math.cos(math.radians(t))), r3(220.96 + 11.4 * math.sin(math.radians(t)))]
        for t in [a0 - (180 + 2 * a0) * k / 48 for k in range(49)]
    ]
    ri = [
        [r3(x + 9.75 * math.cos(math.radians(t))), r3(219.86 + 9.75 * math.sin(math.radians(t)))]
        for t in [a1 - (180 + 2 * a1) * k / 48 for k in range(49)]
    ]
    P.print(
        "printed_icon",
        [r3(x - 11.4), 209.56, r3(x + 11.4), 228.61],
        "B9",
        icon="crescent, narrow at the rear, wide at LPF and HPF",
        outline=ro + ri[::-1],
        color=WHITE,
    )
    for k in range(11):
        y = 313.42 + 4.53 * k
        thick = 0.7 if k in (0, 10) else 0.35
        P.print(
            "printed_lines",
            None,
            "G6",
            points=[[r3(x - 11.5), y, r3(x - 1.9), y], [r3(x + 1.9), y, r3(x + 11.5), y]],
            line_mm=thick,
            color=WHITE,
        )
for k, t in enumerate(SCALE_MA):
    y, w = 100.7 + 7.22 * k, WID[len(t)]
    P.text(t, [r3(221.45 - w / 2), r3(y + 0.1 - 0.8), r3(221.45 + w / 2), r3(y + 0.1 + 0.8)], "G6", color=WHITE, font=THIN)
P.text("dB", [220.3, 198.5, 223.4, 200.2], "G6", color=WHITE, font=THIN)
for x, y, d in ((20.05, 71.05, 1.7), (20.05, 106.25, 1.7), (226.5, 35.8, 1.75), (227.25, 210.5, 2.0)):
    P.print(
        "printed_icon",
        [x - d / 2, y - d / 2, x + d / 2, y + d / 2],
        "G6",
        icon="open circle: 0 dB",
        outline=circle(x, y, d - 0.3, 24),
        line_mm=0.32,
        color=WHITE,
    )
frame = lambda b, title=None, line=0.45, r=1.4, src="G6": P.print(
    "printed_frame", b, src, line_mm=line, corner_r=r, color=WHITE, **(dict(title=title) if title else {})
)
frame([4.56, 18.55, 43.34, 200.23], "MICROPHONE", 0.42, 1.3)
frame([12.75, 203.0, 34.55, 215.25], None, 0.5, 1.3)
frame([5.55, 218.1, 42.55, 263.2], "SWEEP FX", 0.45, 1.4)
frame([248.32, 71.3, 304.06, 86.58], None, 0.6, 7.6)
frame([248.32, 176.95, 304.06, 192.2], None, 0.6, 7.6)


def open_frame(x0, y0, x1, y1, gap, at_top, line, r=1.4):
    """a frame whose title stands in a gap of its line"""
    c = lambda cx_, cy_, a0: [
        [r3(cx_ + r * math.cos(math.radians(a0 + 15 * k))), r3(cy_ + r * math.sin(math.radians(a0 + 15 * k)))] for k in range(7)
    ]
    tl, tr, br, bl = c(x0 + r, y0 + r, 180), c(x1 - r, y0 + r, 270), c(x1 - r, y1 - r, 0), c(x0 + r, y1 - r, 90)
    pts = [[gap[1], y0]] + tr + br + bl + tl + [[gap[0], y0]] if at_top else [[gap[0], y1]] + bl + tl + tr + br + [[gap[1], y1]]
    P.print("printed_path", [x0, y0, x1, y1], "G6", points=pts, line_mm=line, color=WHITE)


open_frame(57.35, 207.05, 189.4, 233.7, (115.0, 132.3), True, 0.5)
open_frame(57.35, 237.3, 189.3, 262.5, (110.0, 136.5), False, 0.45)
open_frame(57.4, 288.3, 189.0, 297.75, (113.7, 133.9), True, 0.35)
P.print("printed_line", [34.55, 208.85, 57.1, 209.3], "G6", points=[[34.55, 209.08], [57.1, 209.08]], line_mm=0.45, color=WHITE)
P.print("printed_line", [42.55, 249.6, 57.1, 250.0], "G6", points=[[42.55, 249.8], [57.1, 249.8]], line_mm=0.4, color=WHITE)
for k in range(11):
    x = 101.46 + 4.468 * k
    thick = 0.85 if k in (0, 10) else 0.7 if k == 5 else 0.35
    P.print(
        "printed_lines",
        None,
        "G6",
        points=[[r3(x), 394.5, r3(x), 403.6], [r3(x), 407.4, r3(x), 416.8]],
        line_mm=thick,
        color=WHITE,
    )
PLATEFONT = "thin wide display letters with round corners; the A of FLEX FADER has no bar"
P.text("A", [63.3, 404.2, 68.0, 406.7], "G6", color=WHITE, font=PLATEFONT)
P.text("B", [179.3, 404.2, 183.7, 406.7], "G6", color=WHITE, font=PLATEFONT)
P.text("FLEX FADER", [174.3, 414.0, 199.4, 416.8], "KT4", color=WHITE, font=PLATEFONT)
# signs
P.print(
    "printed_icon",
    [21.1, 370.3, 26.5, 375.4],
    "G6",
    icon="headphones",
    outlines=[
        [
            [21.3, 374.3],
            [21.2, 372.8],
            [21.9, 371.2],
            [23.8, 370.4],
            [25.7, 371.2],
            [26.4, 372.8],
            [26.3, 374.3],
            [25.9, 374.3],
            [25.95, 372.9],
            [25.4, 371.6],
            [23.8, 370.85],
            [22.2, 371.6],
            [21.65, 372.9],
            [21.7, 374.3],
        ],
        rr(22.0, 373.2, 23.2, 375.4, 0.3),
        rr(24.4, 373.2, 25.6, 375.4, 0.3),
    ],
    color=WHITE,
)
P.print(
    "printed_icon",
    [293.9, 87.3, 298.6, 93.1],
    "G6",
    icon="engine sign: headphones whose lower half is a row of bars",
    outlines=[
        [
            [294.2, 90.6],
            [294.2, 89.5],
            [294.9, 88.1],
            [296.25, 87.4],
            [297.6, 88.1],
            [298.3, 89.5],
            [298.3, 90.6],
            [297.7, 90.6],
            [297.6, 89.6],
            [297.1, 88.6],
            [296.25, 88.15],
            [295.4, 88.6],
            [294.9, 89.6],
            [294.8, 90.6],
        ]
    ]
    + [
        rr(x, a, x + 0.7, b, 0.3)
        for x, a, b in (
            (293.9, 90.2, 92.2),
            (294.75, 89.9, 92.6),
            (295.55, 90.6, 93.1),
            (296.35, 90.6, 93.1),
            (297.15, 89.9, 92.6),
            (297.95, 90.2, 92.2),
        )
    ],
    color=WHITE,
)
for nm, pts in (
    ("low curve", [[210.2, 318.05], [214.8, 318.05], [216.1, 316.7]]),
    ("high curve", [[227.4, 318.05], [228.85, 316.65], [233.3, 316.65]]),
    ("slow cut", [[210.9, 352.2], [212.5, 352.2], [215.9, 354.15]]),
    ("slow cut", [[210.9, 354.15], [214.2, 352.2], [215.9, 352.2]]),
    ("sharp cut", [[228.2, 354.15], [228.45, 352.3], [231.6, 352.3], [231.9, 354.15]]),
):
    P.print("printed_path", None, "G6", points=pts, line_mm=0.35, color=WHITE, note=f"sign of the contour knobs: {nm}")
# words on the keys
for t, x, y, w, h, on in (
    ("ON", 34.56, 78.9, 5.6, 2.2, "mic.mic1_on"),
    ("ON", 34.56, 96.65, 5.6, 2.2, "mic.mic2_on"),
    ("FILTER", 23.55, 209.1, 12.8, 2.35, "sweep.filter_on"),
    ("INSTANT", 261.1, 369.75, 14.0, 2.0, "fx.instant"),
    ("TAP", 261.0, 286.3, 6.4, 2.0, "fx.tap"),
):
    P.text(
        t,
        [r3(x - w / 2), r3(y - h / 2), r3(x + w / 2), r3(y + h / 2)],
        "G6" if on != "fx.tap" else "KT",
        color="#6b7580",
        font=FONT,
        on=on,
        level=2.03 if "mic" in on else 2.33 if "tap" in on else 2.67,
        note="glows with the key",
    )
for i in range(4):
    P.text(
        "CUE",
        [r3(cx(i) - 3.95), 272.95, r3(cx(i) + 3.95), 275.15],
        "G6",
        color="#6b7580",
        font=FONT,
        on=f"ch{i + 1}.cue",
        level=2.67,
        note="glows with the key",
    )
# figures of the touch strip, dark until lit
DIM = "#34363a"
for t, y0, y1 in (("8", 249.0, 252.9), ("4", 266.1, 269.9), ("2", 282.5, 286.3), ("1", 298.3, 302.1)):
    P.text(
        t,
        [283.55, y0, 285.3, y1],
        "G6",
        color=DIM,
        font="narrow bold",
        on="fx.touch_strip",
        level=-0.7,
        note="shows only while it is lit white",
    )
for t, y in (("2", 315.65), ("4", 331.75), ("8", 347.95), ("16", 363.75)):
    P.text(
        "1",
        [284.1, y - 3.6, 284.9, y - 1.2],
        "G6",
        color=DIM,
        font="narrow bold",
        on="fx.touch_strip",
        level=-0.7,
        note="shows only while it is lit white",
    )
    P.print(
        "printed_line",
        [282.9, y - 0.15, 286.0, y + 0.15],
        "G6",
        points=[[282.9, y], [286.0, y]],
        line_mm=0.3,
        color=DIM,
        level=-0.7,
    )
    P.text(
        t,
        [283.4 if t == "16" else 283.9, y + 1.5, 285.4 if t == "16" else 285.1, y + 3.9],
        "G6",
        color=DIM,
        font="narrow bold",
        on="fx.touch_strip",
        level=-0.7,
        note="shows only while it is lit white",
    )
P.brand(
    [81.5, 6.4, 164.0, 12.6],
    "G6",
    "maker logo, pressed into the rear bar; on the photographed unit it lies about 2.5 mm further left than drawn",
)
P.brand([254.0, 20.9, 298.2, 30.6], "G6", "model logo and PRIME badge, white print")
# rear wall: x as on the top, z above the desk
RF = dict(face="rear", color=WHITE, font=FONT)
RT = lambda t, x0, z0, x1, z1, src="G10", **kw: P.text(t, [x0, UP(z0), x1, UP(z1)], src, **{**RF, **kw})
for t, *b in (
    ("POWER", 278.3, 68.85, 291.1, 70.95),
    ("BALANCED", 262.2, 10.25, 273.9, 11.6),
    ("MASTER", 240.6, 7.2, 259.3, 9.9),
    ("L", 237.0, 33.4, 239.4, 36.0),
    ("R", 236.7, 18.9, 239.7, 21.5),
    ("BOOTH", 179.7, 6.9, 194.2, 9.4),
    ("R", 194.3, 27.45, 197.2, 30.25),
    ("L", 176.3, 27.45, 178.8, 30.25),
    ("DIGITAL", 153.8, 44.5, 167.1, 46.55),
    ("LINK IN", 154.0, 41.7, 166.9, 43.75),
    ("DIGITAL", 153.8, 9.8, 167.1, 11.9),
    ("OUT", 157.0, 6.9, 164.1, 9.0),
    ("2", 141.4, 42.6, 143.8, 44.8),
    ("1", 126.6, 42.6, 128.3, 44.8),
    ("4", 141.3, 10.4, 143.8, 12.6),
    ("3", 126.1, 10.4, 128.6, 12.6),
    ("DIGITAL IN", 126.2, 6.9, 144.2, 9.0),
    ("LINK", 61.1, 37.0, 69.2, 39.2),
    ("4", 104.9, 31.8, 107.3, 33.95),
    ("3", 84.2, 31.8, 86.7, 33.95),
    ("2", 63.4, 31.8, 65.9, 33.95),
    ("1", 43.4, 31.8, 45.0, 33.95),
    ("PC", 21.1, 31.8, 26.6, 33.95),
):
    RT(t, *b)
for t, *b in (
    ("SEND", 224.7, 62.1, 234.6, 64.3),
    ("RECEIVE", 186.3, 62.1, 201.1, 64.3),
    ("MIC 2", 41.2, 63.5, 51.2, 65.7),
    ("MIDI OUT", 18.1, 70.0, 33.9, 72.2),
    ("R", 291.0, 14.7, 294.9, 18.4),
    ("L", 261.7, 14.7, 264.8, 18.4),
):
    RT(t, *b, src="B8")
RT("UNBALANCED", 222.0, 10.25, 237.2, 11.6)
RT("RECORD", 209.6, 10.25, 219.0, 11.6)
for t, x in (("R", 239.0), ("L", 220.8), ("R", 202.75), ("L", 184.7)):
    RT(
        t,
        x - 1.4,
        44.9,
        x + 1.4,
        47.7,
        "B8",
        note="below the sockets on the photographed units and in the guide; the maker's renders print R SEND L in one line above them",
    )
RT("AC IN 100V-240V~", 248.9, 45.35, 273.4, 47.2, "KR", font=THIN)
RT("50/60 Hz  65W", 251.3, 42.15, 270.8, 43.95, "KR", font=THIN)
P.print(
    "printed_icon",
    [174.0, UP(39.1), 180.8, UP(45.9)],
    "B8",
    face="rear",
    icon="earth sign in a circle, below RECEIVE L on the photographed units (the guide draws it beside the ground post)",
    outline=circle(177.4, UP(42.5), 6.4, 40),
    line_mm=0.32,
    color=WHITE,
)
P.print(
    "printed_lines",
    None,
    "B8",
    face="rear",
    points=[
        [177.4, UP(44.9), 177.4, UP(41.7)],
        [175.4, UP(41.7), 179.4, UP(41.7)],
        [176.1, UP(41.0), 178.7, UP(41.0)],
        [176.8, UP(40.3), 178.0, UP(40.3)],
    ],
    line_mm=0.32,
    color=WHITE,
    note="lines of the earth sign",
)
for q, (x0, x1) in enumerate(((144.75, 174.1), (114.55, 143.9), (84.3, 113.65), (54.25, 83.45))):
    n, m = 4 - q, (x0 + x1) / 2
    P.print("printed_frame", [x0, UP(47.9), x1, UP(81.97)], "G10", face="rear", line_mm=0.32, corner_r=0, color=WHITE)
    P.print(
        "printed_line",
        [x0, UP(77.6), x1, UP(81.97)],
        "G10",
        face="rear",
        points=[[x0, UP(79.785)], [x1, UP(79.785)]],
        line_mm=4.37,
        color=WHITE,
        note="white bar with black words",
    )
    RT("PHONO", x1 - 12.3, 78.72, x1 - 2.4, 80.4, color="#101010", level=0.02)
    RT(str(n), m - (1.9 if n == 1 else 2.8), 78.4, m + 0.1, 81.2, color="#101010", level=0.02)
    RT("LINE", x0 + 4.1, 78.72, x0 + 10.0, 80.4, color="#101010", level=0.02)
    RT("L", m - 0.9, 73.35, m + 0.9, 75.55)
    RT("R", m - 1.1, 49.8, m + 1.0, 51.95)
P.print(
    "printed_path",
    [71.5, UP(35.4), 105.85, UP(38.3)],
    "G10",
    face="rear",
    points=[[105.75, UP(35.4)], [105.75, UP(37.0)], [105.3, UP(37.9)], [104.4, UP(38.2)], [71.5, UP(38.2)]],
    line_mm=0.3,
    color=WHITE,
)
P.print(
    "printed_path",
    [23.8, UP(35.4), 58.9, UP(38.3)],
    "G10",
    face="rear",
    points=[[23.95, UP(35.4)], [23.95, UP(37.0)], [24.4, UP(37.9)], [25.3, UP(38.2)], [58.85, UP(38.2)]],
    line_mm=0.3,
    color=WHITE,
)
P.brand([175.9, UP(77.3), 234.7, UP(82.2)], "B8", "maker logo, white print; the guide draws it 7 mm shorter", face="rear")
P.brand([97.8, 70.5, 217.5, 81.8], "B5", "maker logo, white print on the upper front wall", face="front")
P.brand([329.5, 71.0, 404.0, 81.8], "LQ2", "maker logo, light grey print on the right side near the front", face="right")

# ---- 11. proof and words -----------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("KT", "work/flat.json", note="Straight maker render: places of the controls on it.")
for k, f in (
    ("KA", "work/cam-korn.json"),
    ("SA", "work/cam-sera.json"),
    ("B9", "work/cam-b9.json"),
    ("B5", "work/cam-b5.json"),
    ("LQ2", "work/cam-lq2.json"),
):
    if os.path.exists(f"{P.raw}/{f}"):
        P.camera_file(k, f)
P.gaps = [
    "Bottom (underside): no picture was found (maker pages, 20 shops, magazines and used gear sites asked with fetch.py search and used, one web search). Feet: width and height are measured, their depth and the places of the front pair are estimates.",
    "Left side: only a part of it is seen (review photo W20); a straight side picture was not found for either side. The screws of the left side are taken from the right side. The step of the front wall is read from two solved photos (16.6 and 18 mm).",
    "The USB B sockets under the rubber flaps were only seen with a cable in them.",
    "Inside: photos from a repair guide that covers the X1800 and the X1850 together; they show the boards, not sizes.",
    "The rear printing has two versions: photographed units and the guide print R and L below the SEND and RECEIVE sockets, the maker's renders print R SEND L above them. The packet follows the photographed units.",
    "Screws: the maker's renders show other places (two beside MIC 1, four in the crossfader plate). They also leave out THRU, A, three dots and B above the assign switches and draw those switches 5 mm further back. The packet follows the photographed units and the guide.",
    "Depth of all rear sockets, thickness of the top panel and height of the knob skirts inside their openings are estimates.",
]
P.brief = dict(
    summary="A deep black four-channel club mixer: matt panel with two gloss black strips, grey LEVEL and FILTER knobs, five long LED meters, two small displays under one window, a touch strip at the right and a big round effect key at the front right.",
    start_from="The X1850 Prime of the same maker: places, knobs, keys and faders agree with its drawing within 0.2 mm. New here: panel print, screws, colours, rear wall with one LINE/PHONO pair per channel, front lettering.",
    new_shapes=[
        "The case that steps in at the front and at both sides, wrapped in one bent sheet.",
        "The stepped INPUT SELECT knob with two white marks.",
        "The tall wedge fader caps with a white band.",
        "The sunk touch strip with raised marks.",
    ],
)
P.play = [
    "CUE keys: blue from the factory, each channel can have its own colour; dim when off, bright when on.",
    "BPM FX ON/OFF: white in standby, green while the effect runs.",
    "FILTER key lights green and switches all four channel filters; the four sweep keys choose one effect at a time, the lit one is active.",
    "Meters: green up to -1 dB, white to +6 dB, blue at +10 dB and PK.",
    "Touch strip: only the figure in use is lit; with INSTANT on the effect runs while a finger is on the strip.",
    "Crossfader lights A and B are lit on the side that is open.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
