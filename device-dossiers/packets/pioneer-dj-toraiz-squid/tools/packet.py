"""TORAIZ SQUID packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
The maker's drawings of the top and of the rear are square to the panel, which leans 4.00 degrees. Places on them are
(x, yd) on the top and (x, h) on the rear; Y(), RZ() and RY() turn them into plan y and height above the desk."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "pioneer-dj-toraiz-squid"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---------------------------------------------------------------- 1. SOURCES
QS, MAN, SVC = (
    "manual/TORAIZ-SQUID_DRH1509B_quickstart_manual.pdf",
    "manual/TORAIZ-SQUID_DRI1560A_manual.pdf",
    "photo/mybigcommerce_TORAIZ_SQUID.pdf",
)
P.source("SPEC", QS, page=15, title="Quick start guide DRH1509 p.15: specifications (size, weight, sockets)")
P.source(
    "TOPD",
    QS,
    page=6,
    title="Quick start guide DRH1509 p.6: line drawing of the whole top, square to the panel",
    tag="drw",
    tol=0.1,
)
P.source(
    "CLOSE1", QS, page=7, title="Quick start guide DRH1509 p.7: line drawing of the left half of the top", tag="drw", tol=0.1
)
P.source(
    "CLOSE2", QS, page=8, title="Quick start guide DRH1509 p.8: line drawing of the right half of the top", tag="drw", tol=0.1
)
P.source("REARD", QS, page=9, title="Quick start guide DRH1509 p.9: line drawing of the rear", tag="drw", tol=0.1)
P.source("HOOKD", QS, page=11, title="Quick start guide DRH1509 p.11: the cable hook with the cord", tag="drw", tol=0.5)
P.source("MTOP", MAN, page=8, title="Operating manual DRI1560 p.8: top, numbered parts")
P.source("MREAR", MAN, page=16, title="Operating manual DRI1560 p.16: rear, numbered sockets")
P.source("MHOOK", MAN, page=20, title="Operating manual DRI1560 p.20: how the cord goes round the hook")
P.source("MSPEC", MAN, page=176, title="Operating manual DRI1560 p.176: specifications")
P.source("PACK", SVC, page=1, title="Service manual RRV4691 p.74: packing, exploded view", tag="drw", tol=5)
P.source("PACKL", SVC, page=2, title="Service manual RRV4691 p.75: packing, parts list")
P.source(
    "EXT", SVC, page=3, title="Service manual RRV4691 p.76: exterior, exploded view (true isometric view)", tag="drw", tol=0.5
)
P.source("EXTL", SVC, page=4, title="Service manual RRV4691 p.77: exterior, parts list")
P.source(
    "PAN1",
    SVC,
    page=5,
    title="Service manual RRV4691 p.78: panel 1/2, exploded view from below (true isometric view)",
    tag="drw",
    tol=0.6,
)
P.source("PAN1L", SVC, page=6, title="Service manual RRV4691 p.79: panel 1/2, parts list")
P.source(
    "PAN2",
    SVC,
    page=7,
    title="Service manual RRV4691 p.80: panel 2/2, every key and the case moulding, exploded view",
    tag="drw",
    tol=0.5,
)
P.source("PAN2L", SVC, page=8, title="Service manual RRV4691 p.81: panel 2/2, parts list")
P.source("TOP", "photo/pioneerdj_toraiz-squid_1.png", title="Maker render, straight onto the top, 3032 px", tag="photo", tol=0.05)
P.source(
    "BIG",
    "photo/microcms-assets_F4D4F023-7F7E-47F9-ACF4-6C824E5A5C51.png",
    title="Maker render, straight onto the top, 3300 px over the width (8.8 px per mm)",
    tag="photo",
    tol=0.05,
)
P.source(
    "ANGLE", "photo/pioneerdj_toraiz-squid_2.png", title="Maker render, from the front right and above", tag="photo", tol=0.1
)
P.source("END", "photo/pioneerdj_toraiz-squid_3.png", title="Maker render, straight onto the right end", tag="photo", tol=0.06)
P.source("REAR", "photo/pioneerdj_toraiz-squid_4.png", title="Maker render, straight onto the rear", tag="photo", tol=0.06)
P.source("FRONTUP", "photo/pioneerdj_toraiz-squid_5.png", title="Maker render, from the front and high up", tag="photo", tol=0.1)
P.source(
    "CWARP",
    "photo/microcms-assets_46CA0533-5449-483B-8926-009468486E74.jpg",
    title="Maker close-up of a real unit: TIME WARP key",
)
P.source(
    "CHARM",
    "photo/microcms-assets_585AC6A9-6723-4FA8-B9AB-5CB632DD1E5E.jpg",
    title="Maker close-up of a real unit: HARMONIZER keys and pads at a low angle",
)
P.source(
    "CPADS",
    "photo/microcms-assets_892948CE-B55B-44BF-BF80-8E035C994611.jpg",
    title="Maker close-up of a real unit: pads from very close",
)
P.source(
    "CDISP",
    "photo/microcms-assets_F208F9AD-B37E-49FD-A55B-E64D476870DD.jpg",
    title="Maker close-up of a real unit: displays, COPY to arrow keys, TIME WARP",
)
P.source(
    "CUPL",
    "photo/microcms-assets_49FC1DD9-C4EB-4F7D-9D65-574A124761A2.jpg",
    title="Maker close-up of a real unit: upper left part and the print of the rear edge",
)
P.source(
    "CKNOB",
    "photo/microcms-assets_BB873D47-23A6-4606-90A9-D330C457B6AC.jpg",
    title="Maker close-up of a real unit: knobs side-on",
)
P.source(
    "CCAP",
    "photo/microcms-assets_8E227D39-9B97-417B-AB6D-71C613B734A8.jpg",
    title="Maker close-up of a real unit: slider cap and knobs side-on",
)
B_ = lambda n: next(r["file"] for r in P.saved if f"_{n}_Toraiz_SQUID" in r["file"])
for k, n, t in (
    ("RWHOLE", "01", "real unit from above, keys and pads lit, 4064 px"),
    ("ROFF", "02", "real unit from above, switched off"),
    ("RBOX", "06", "contents of the box with the power supply"),
    ("RFRONT", "07", "front wall of a real unit"),
    ("RLEFT", "08", "left end of a real unit"),
    ("RREAR", "09", "whole rear of a real unit"),
    ("RRIGHT", "10", "right end of a real unit"),
    ("RBELOW", "11", "whole underside of a real unit, straight from below"),
    ("RREARL", "12", "rear close up: hook, DC IN, power, USB, MIDI"),
    ("RREARR", "13", "rear close up: CV/GATE, CLOCK, DIN SYNC, lock slot"),
    ("RPADS", "16", "pads close up at a low angle"),
    ("RSEL", "17", "SELECT knob, BACK, GLOBAL, displays, arrow keys"),
    ("RLEFTOFF", "18", "left half from above, switched off"),
    ("RUPL", "19", "upper left part close up, lit"),
    ("RSLIDE", "20", "slider cap and slot close up"),
    ("RCAP", "26", "slider cap from the side"),
    ("RSPEED", "27", "SPEED CONTROL keys close up in the dark"),
    ("RKEYS", "30", "ARP, TRACK, TRK MUTE and PATTERN keys very close"),
    ("RLOW", "31", "keys and pads from a very low angle"),
    ("RSTRAIGHT", "38", "whole unit straight from above, switched off"),
):
    P.source(k, B_(n), title=f"Bonedo review photo {n}: {t}", tag="photo", tol=0.5)
P.source(
    "DREAR",
    "photo/delamar_pioneer_dj_toraiz_squid_test_80_cv_gate.jpg",
    title="Delamar review photo: CV/GATE and CLOCK jacks close up",
)
P.source(
    "DTRANS",
    "photo/delamar_pioneer_dj_toraiz_squid_test_50_transport.jpg",
    title="Delamar review photo: transport keys in their well, glossy strip",
)
P.source(
    "DMODES",
    "photo/delamar_pioneer_dj_toraiz_squid_test_60_modes.jpg",
    title="Delamar review photo: column of mode keys, lit and unlit",
)
P.source("AENDR", "photo/audiofanzine_pioneer-toraiz-squid-7022906.jpg", title="Photo of a used unit: right end from above right")
P.source("AENDL", "photo/audiofanzine_pioneer-toraiz-squid-7022907.jpg", title="Photo of a used unit: left end from above left")
P.source(
    "AREARA", "photo/audiofanzine_pioneer-toraiz-squid-7022908.jpg", title="Photo of a used unit: rear at an angle, hook half"
)
P.source(
    "AREARB", "photo/audiofanzine_pioneer-toraiz-squid-7022909.jpg", title="Photo of a used unit: rear at an angle, DIN SYNC half"
)
P.source(
    "USEDB",
    "photo/long-mcquade_lg_3_cd3c8d7dc0bdab4d4abd03948957a636_PXL_20250107_201434437.webp",
    title="Photo of a used unit straight from below",
    tag="photo",
    tol=0.3,
)

# ---------------------------------------------------------------- 2. HELPERS
C4, S4, T15 = math.cos(math.radians(4)), math.sin(math.radians(4)), math.tan(math.radians(1.5))


def Y(yd):
    """yd of the maker's top drawing or straight render (square to the panel; the rear wall is at 10.0) -> plan y"""
    s = yd - 10
    n = -3.80 * (1 - s / 7.58) if s < 7.58 else 0 if s <= 195.82 else -(s - 195.82) * 4.02 / 17.39
    return round(s * C4 + n * S4 + 0.265, 3)


RZ = lambda h: round(
    56.25 + (h - 55.267) * C4, 3
)  # h of the maker's rear drawing (square to the leaning rear wall, top face 55.267) -> z above the desk
RY = lambda h: round(0.265 + (h - 55.267) * S4, 3)  # ... and the plan y of the rear wall there
OUT = (0, -C4, S4)  # the way a piece on the rear wall points
t_ = lambda v, how, tol=0.05: photo(v, "BIG", how, tol)
e_ = lambda v, how, tol=0.06: photo(v, "END", how, tol)
r_ = lambda v, how, tol=0.06: photo(v, "REAR", how, tol)
d_ = lambda v, how, tol=0.05: drw(v, "TOPD", how, tol)
q_ = lambda v, how, tol=0.05: drw(v, "REARD", how, tol)
b_ = lambda v, how, tol=0.3: photo(v, "USEDB", how, tol)
x_ = lambda v, how, tol=0.5: drw(v, "EXT", how, tol)
two = lambda v, how, tol=0.05: photo(v, "ANGLE+FRONTUP", how, tol)  # read where two solved pictures meet


def fillet(Q, rad, n=4):
    """round the corners of a closed outline: rad = one radius for all, or a list"""
    out = []
    for i, p in enumerate(Q):
        r = rad[i] if isinstance(rad, (list, tuple)) else rad
        a, b = Q[i - 1], Q[(i + 1) % len(Q)]
        u, v = [(a[k] - p[k]) for k in (0, 1)], [(b[k] - p[k]) for k in (0, 1)]
        lu, lv = math.hypot(*u), math.hypot(*v)
        u, v = [k / lu for k in u], [k / lv for k in v]
        half = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1]))) / 2
        if r <= 0 or half > math.pi / 2 - 0.01:
            out.append([round(p[0], 3), round(p[1], 3)])
            continue
        t = min(r / math.tan(half), 0.49 * lu, 0.49 * lv)
        r2 = t * math.tan(half)
        m = [u[k] + v[k] for k in (0, 1)]
        lm = math.hypot(*m)
        c = [p[k] + m[k] / lm * r2 / math.sin(half) for k in (0, 1)]
        a0 = math.atan2(p[1] + u[1] * t - c[1], p[0] + u[0] * t - c[0])
        a1 = math.atan2(p[1] + v[1] * t - c[1], p[0] + v[0] * t - c[0])
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [
            [round(c[0] + r2 * math.cos(a0 + d * k / n), 3), round(c[1] + r2 * math.sin(a0 + d * k / n), 3)] for k in range(n + 1)
        ]
    return out


def ring_pts(cx, cy, r, n=32):
    return [
        [round(cx + r * math.cos(2 * math.pi * k / n), 3), round(cy + r * math.sin(2 * math.pi * k / n), 3)] for k in range(n)
    ]


def rrect(cx, cy, w, h, r, n=5):
    return fillet([[cx - w / 2, cy - h / 2], [cx + w / 2, cy - h / 2], [cx + w / 2, cy + h / 2], [cx - w / 2, cy + h / 2]], r, n)


def Box(b, src="BIG", plan=True):
    """the box [x0, yd0, x1, yd1] round a printed word on the top (turned into plan), or [x0, h0, x1, h1] on the rear wall, for P.text"""
    f = Y if plan else RZ
    x0, x1, a, c = b[0], b[2], f(b[1]), f(b[3])
    return Shape(
        dict(x0=x0, y0=a, x1=x1, y1=c, x=(x0 + x1) / 2, y=(a + c) / 2, w=x1 - x0, h=round(b[3] - b[1], 3)),
        src,
        "photo",
        0.05,
        "letters",
    )


on_disk = lambda n: json.load(open(f"{P.raw}/work/{n}.json"))
TX, RC, RT = on_disk("texts"), on_disk("rects"), on_disk("reartext")
T = {f["id"]: f for f in on_disk("top")["features"]}  # drawing of the top: x and yd
R = {f["id"]: f for f in on_disk("rear")["features"]}  # drawing of the rear: x and h

# ---------------------------------------------------------------- 3. BODY
W, D = pub(374.8, "SPEC"), e_(
    212.68, "upper rear edge to the front wall, both as sharp corners; the hook and the power button stand out behind it"
)
H = e_(52.46, "upper rear edge as a sharp corner, where the short rear slope begins; the ridge 7.8 mm further in is 55.72")
FOOT = e_(3.78, "lower edge of the case above the desk; the raised middle of the bottom plate is 1.55 above the desk")
SLOPE = [(0, 52.46), (7.83, 55.72), (195.60, 42.59), (212.68, 37.37)]
P.slope(
    SLOPE,
    "END",
    tol=0.06,
    note="side view of the top the controls stand on: [y, z], y in plan from the upper rear edge, z above the desk. A short slope up to the ridge (22.6 degrees, "
    "it carries the names of the sockets), then 4.00 degrees down toward the player over 188 mm, then 17 degrees down over the last 17 mm. Every one of these corners is rounded with r 2.5",
)
Zs = lambda y: P.top.z(y)  # height of that line
OUTLINE = [
    (0, 52.46, 2.5),
    (7.83, 55.72, 2.5),
    (195.60, 42.59, 2.5),
    (212.68, 37.37, 2.5),
    (212.68, 10.26, 0),
    (206.17, 3.78, 2.5),
    (-3.42, 3.78, 1.1),
]  # y, z, rounding
P.identity = dict(
    brand="Pioneer DJ",
    model="TORAIZ SQUID",
    type_no="SQUID",
    maker="Pioneer DJ Corporation",
    category="sequencer (pad controller)",
    kind="multitrack step sequencer with 16 pads",
    decks=0,
    mixer_channels=0,
    year_released=pub(2019, "MSPEC", "copyright year of the operating manual"),
    status="discontinued",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t_(0.8, "upright corners of the case seen from above, nearly sharp", 0.4),
    published=dict(width_mm=W, depth_mm=pub(223.9, "SPEC"), height_mm=pub(72.1, "SPEC"), weight_kg=pub(1.9, "SPEC")),
    measured=dict(
        height_over_knobs_mm=e_(72.18, "desk to the top of the SELECT knob, the rearmost one"),
        depth_with_hook_mm=e_(223.88, "rear face of the cable hook to the front wall"),
        ridge_above_desk_mm=e_(55.72, "highest line of the case, 7.8 mm from the rear edge"),
        front_edge_above_desk_mm=e_(37.37, "upper edge of the front wall"),
        front_wall_foot_mm=e_(10.26, "lower edge of the front wall, where the 45 degree bevel begins"),
        rear_wall_lean_deg=e_(
            4.0, "the rear wall stands square to the panel: its foot is 3.4 mm further to the rear than its upper edge", 0.05
        ),
        end_face_lean_deg=r_(1.5, "both end faces lean in toward the top", 0.05),
    ),
    feet=dict(count=4, dia_mm=20.0, centres_mm=[[35.6, 21.7], [339.2, 21.7], [35.6, 184.7], [339.2, 184.7]]),
    engine=dict(
        body_color="#222223",
        face_color="#222223",
        top_color="#262627",
        legend_color="#f4f6f6",
        top_roughness=0.6,
        top_metalness=0.0,
        profile_yz=[[a, b] for a, b, _ in OUTLINE],
        rear_line=[[0, 52.46], [-3.42, 3.78]],
    ),
)

# ---------------------------------------------------------------- 4. PIECES OF THE CASE
BLACK = "#262627"
SKIN = "fine even matt grain, soft black paint look; under a blue-grey lamp it reads #313644 to #393c4d, in neutral light #232323 to #2c2c2c"
XM, YM = 187.4, 104.63  # middle of the case: x, and y of its 216.1 mm depth
TH, SFL = 2.5, 1.1  # thickness of the moulding, depth of the bed of the glossy strip
Yr0, Yr1, Ym0, Ym1 = 1.75, Y(22.86), Y(54.27), 210.9  # the two flat plates of the top: behind the strip and in front of it
off = lambda dz, ya, yb: [
    [round(y - YM, 3), round(Zs(y) + dz, 3)] for y in [ya] + [q for q, _ in SLOPE if ya < q < yb] + [yb]
]  # the line of the top, moved up or down


def PT(x, yd, n=0.0):
    """a point n mm above the panel, in the case piece's own axes"""
    s = yd - 10
    return [round(x - XM, 3), round(s * C4 + n * S4 + 0.265 - YM, 3), round(56.25 - s * S4 + n * C4, 3)]


def WALL(x, h, out=0.0):
    """a point of the rear wall, out mm outside it, in the case piece's own axes"""
    return [round(x - XM, 3), round(RY(h) - out * C4 - YM, 3), round(RZ(h) + out * S4, 3)]


NORMAL = [0, round(S4, 5), round(C4, 5)]
REARW = [0, round(-C4, 5), round(S4, 5)]
DEEP = 4.0
drill = lambda x, h, dia, deep=DEEP: dict(cyl=[dia, deep + 1.0], at=WALL(x, h, -deep), axis=REARW, cut=True)
slotw = lambda x, h, w, d, r, deep=DEEP: dict(box=[w, d, deep + 1.0], r=r, at=WALL(x, h, -deep), axis=REARW, cut=True)
sink = lambda x, yd, w, d, r, n0=-4.0: dict(box=[w, d, 8.0], r=r, at=PT(x, yd, n0), axis=NORMAL, cut=True)
CASE_O = fillet([[y - YM, z] for y, z, _ in OUTLINE], [r for *_, r in OUTLINE], 6)
CAV = [[-1.1 - YM, 2.0], [210.1 - YM, 2.0]] + off(-TH, 2.2, 210.1)[::-1]  # room for the boards, open below
CAV[-1][0] = round(2.2 - YM, 3)
GRV_OUT = [[-6.0, 2.0], [-1.5, 56.0], [7.4, 59.5], [196.5, 46.3], [216.0, 40.5], [216.0, 2.0]]
GRV_IN = [[212.18, 2.0], [212.18, 36.98], [195.53, 42.07], [7.93, 55.19], [0.45, 52.09], [-3.05, 2.0]]
GRV = [[round(y - YM, 3), z] for y, z in GRV_OUT + GRV_IN]
lean = lambda s: [
    [s * (XM + 6), 8.0],
    [s * (XM - 1.21 - 8.0 * T15), 8.0],
    [s * (XM - 1.21 + 62.0 * T15), -62.0],
    [s * (XM + 6), -62.0],
]
low = lambda s: [
    [s * (XM + 6), 10.26],
    [s * (XM - 0.2), 10.26],
    [s * (XM - 1.4), 4.35],
    [s * (XM - 1.54), 3.9],
    [s * (XM - 1.78), 3.6],
    [s * (XM - 1.78), 2.0],
    [s * (XM + 6), 2.0],
]
DINX = dict(sync_in=33.688, sync_out=65.288, midi_thru=256.595, midi_out=224.994, midi_in=193.393)
JACKX = dict(clock_in=88.390, clock_out=99.391, gate2=112.393, cv2=123.392, gate1=134.393, cv1=145.393)
CASE = (
    [dict(side=CASE_O, w=374.8)]
    + [dict(pts=lean(s), d=400, at=PT(XM, YM - 0.265 + 10), axis=NORMAL, cut=True) for s in (-1, 1)]
    + [dict(pts=low(s), d=400, turn=s * 0.103, at=[0, 0, 0], cut=True) for s in (-1, 1)]
    + [dict(side=GRV, w=0.70, at=[round(x - XM, 3), 0, 0], cut=True) for x in (7.547, 367.253)]
    + [dict(side=CAV, w=367.8, cut=True)]
    + [
        dict(side=off(9.0, Yr0, Yr1)[::-1] + off(-TH - 1.0, Yr0, Yr1), w=359.0, cut=True),
        dict(side=off(9.0, Ym0, Ym1)[::-1] + off(-TH - 1.0, Ym0, Ym1), w=359.0, cut=True),
    ]
    + [dict(side=off(9.0, Yr1 - 0.01, Ym0 + 0.01)[::-1] + off(-SFL, Yr1 - 0.01, Ym0 + 0.01), w=360.4, cut=True)]
    + [
        sink(27.398, 40.870, 15.6, 10.0, 1.0),
        sink(78.999, 40.955, 62.0, 14.4, 2.71),
        sink(128.4, 40.870, 13.8, 13.8, 6.88),
        sink(155.4, 33.020, 15.6, 10.0, 1.0),
        sink(155.401, 48.619, 11.6, 5.4, 2.68),
        sink(186.956, 40.870, 11.4, 11.4, 5.68),
        sink(229.552, 40.869, 38.4, 15.9, 0.5),
        sink(272.054, 40.869, 38.4, 15.9, 0.5),
        sink(320.405, 40.870, 15.6, 10.0, 1.0),
    ]
    + [drill(x, 31.558, 18.8) for x in DINX.values()]
    + [slotw(x, 31.558, 30.0, 7.6, 3.79) for x in DINX.values()]
    + [drill(x, 28.057, 8.0) for x in JACKX.values()]
    + [
        slotw(293.8, 27.1, 13.5, 14.2, 1.0),
        drill(293.85, 35.4, 6.4),
        drill(314.4, 27.058, 9.5),
        dict(rz=[[0, 0], [4.70, 0], [5.95, 1.25], [5.95, 3.0], [0, 3.0]], at=WALL(314.4, 27.058, -1.25), axis=REARW, cut=True),
    ]
    + [slotw(334.4, 31.66, 10.9, 19.4, 0.9, 1.7), slotw(334.4, 27.5, 10.9, 11.1, 0.5)]
    + [drill(x, h, 7.5, 1.6) for x, h in ((155.95, 26.1), (173.45, 26.1), (15.4, 39.25))]
    + [slotw(12.388, 26.558, 3.1, 7.1, 1.0)]
)
PEND = [[a + YM, b] for a, b in CASE_O]
P.part(
    "case",
    "Case: top, both end cheeks, rear wall and front wall, one moulding",
    "chassis",
    dict(w=W, d=e_(216.10, "lower rear edge to the front wall"), h=e_(51.94, "z 3.78 to the ridge at 55.72")),
    look=dict(type="chassis"),
    dims=dict(
        wall=est(TH, "drawn wall of the bottom plate in the exploded view is 2.5; the case moulding is taken the same", 0.5),
        corner_r=e_(2.5, "rounding of the four long edges of the top", 0.3),
        lower_rear_edge_r=e_(1.1, "lower rear edge", 0.3),
        rear_slope_deg=e_(22.6, "rear slope with the socket names", 0.2),
        main_slope_deg=e_(4.0, "panel", 0.01),
        front_slope_deg=e_(17.0, "front slope", 0.2),
        front_bevel_deg=e_(45.0, "bevel under the front wall", 0.5),
        end_face=dict(
            lean_deg=r_(1.5, "leans in toward the top", 0.05),
            in_at_top=r_(1.21, "upper edge of the end against its widest line"),
            widest_at_z=r_(10.26, "widest line, rear end"),
            in_at_bottom=r_(1.58, "lower edge against the widest line", 0.1),
        ),
        end_groove=dict(
            x0=d_(7.197, "left groove; the right one is 366.90 to 367.60"),
            w=d_(0.70, "groove between cheek and panel"),
            depth=q_(0.50, "seen where it runs over the ridge and down the rear and front wall"),
        ),
        strip_bed=dict(
            y0=t_(Yr1, "rear edge in plan"), y1=t_(Ym0, "front edge in plan"), depth=two(SFL, "1.0 mm plate and its glue", 0.2)
        ),
        din_recess=dict(
            dia=q_(18.8, "round part"),
            ears_r=q_(3.8, "round the two screws"),
            ears_at=q_(11.2, "from the middle"),
            depth=est(2.2, "the socket sits behind the wall; to be read from the close photos", 0.8),
        ),
        jack_hole_dia=q_(8.0, "six mini jacks"),
        usb_recess=dict(w=r_(13.5, "x 287.1 to 300.6"), h=r_(14.2, "h 20.05 to 34.2"), dome_dia=r_(6.4, "round the screw")),
        power_hole=dict(dia=r_(9.5, "hole"), rim_dia=q_(11.8, "outer edge of its bevel")),
        dc_recess=dict(
            w=q_(10.9, "x 328.95 to 339.85"),
            h=q_(19.4, "h 21.96 to 41.36"),
            step_h=q_(33.06, "above this line a closed floor with a screw, below it the socket"),
        ),
        screw_hole_dia=r_(7.5, "three sunk case screws", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=CASE,
        outline_yz=[[round(a, 2), round(b, 2)] for a, b in PEND],
        c="photo",
        src="END+REAR+REARD+TOPD",
        tol=0.1,
        base="the desk",
        note="outline_yz = the closed side outline, y in plan and z above the desk, with its roundings. "
        "The solids make a hollow case that is open below (the bottom plate closes it) and open above where the two flat plates of the top lie, because those carry the openings and the print; in reality case and top are ONE piece without a seam",
    ),
    material="moulded plastic, painted (est ABS)",
    colour=BLACK,
    finish=SKIN,
    detail=[
        "Top, cheeks, rear wall and front wall are one moulding, DNK6766. The line between cheek and panel is only a groove 0.7 mm wide and 0.5 mm deep that runs over the top and down the rear and the front wall.",
        "The outer end faces carry the series name, printed dark grey, a shade lighter than the case: leave that zone blank.",
        "Bed for the glossy strip 1.1 mm deep, from groove to groove.",
        "The rear wall leans 4 degrees with the panel: all sockets point 4 degrees up.",
    ],
    maker_part="DNK6766 (Control Panel)",
    refs=[
        ("END", "side outline, roundings"),
        ("REAR", "end faces, rear openings"),
        ("PAN2", "the moulding on its own from above, No. 1"),
        ("RREARL", "rear left part of a real unit"),
        ("RREARR", "rear right part of a real unit"),
        ("AENDL", "left end of a used unit"),
        ("AENDR", "right end of a used unit"),
        ("RFRONT", "front wall"),
    ],
    build=[
        "Pull the side outline 374.8 mm wide, long edges rounded r 2.5.",
        "Lean both end faces in by 1.5 degrees, lower bevel on them below z 10.26.",
        "Hollow it out from below, wall 2.5 mm.",
        "Cut the two grooves beside the cheeks, 0.7 x 0.5 mm, all the way round.",
        "Cut the bed of the strip and every opening of the top and the rear wall.",
    ],
    unknown=["wall thickness of the top", "ribs and screw posts inside (drawn in the exploded view, seen from above only)"],
)
WP = 359.0
P.part(
    "top_cover",
    "Panel: flat top of the case in front of the glossy strip",
    "plate",
    dict(
        w=t_(WP, "between the two grooves, x 7.9 to 366.9"),
        d=t_(round(Ym1 - Ym0, 2), "strip to the front edge, in plan"),
        h=est(TH, "as the case, one moulding", 0.5),
        corner_r=est(0.05, "no corner in reality, the plate runs on into the case", 0.05),
    ),
    look=dict(type="plate"),
    dims=dict(
        lean_deg=e_(4.0, "fit through the whole edge", 0.01),
        front_slope_deg=e_(17.0, "last 17 mm", 0.2),
        front_slope_from_y=e_(195.60, "line where the front slope begins, in plan"),
    ),
    material="the same moulding as the case",
    colour=BLACK,
    finish=SKIN,
    detail=[
        "Not a piece of its own in reality: part of DNK6766, separate here because it carries the openings of the keys, knobs, pads and the slider, and the print.",
        "White, red, orange and yellow print straight on the paint.",
    ],
    maker_part="DNK6766 (Control Panel)",
    refs=[
        ("BIG", "outline, openings, print"),
        ("TOPD", "line drawing"),
        ("PAN2", "openings in the moulding, No. 1"),
        ("RSTRAIGHT", "real unit, switched off"),
        ("RWHOLE", "real unit, lit"),
    ],
    build=[
        "Join it with the case.",
        "Cut the openings: 16 pads, 34 keys, 10 shafts, the slider slot and the lamp.",
        "Engrave the fine grooves given in the print list as kind recess.",
    ],
    unknown=[],
)
P.part(
    "top_cover_rear",
    "Rear slope of the top with the names of the sockets",
    "plate",
    dict(
        w=t_(WP, "between the two grooves"),
        d=t_(round(Yr1 - Yr0, 2), "upper rear edge to the strip, in plan"),
        h=est(TH, "as the case, one moulding", 0.5),
        corner_r=est(0.05, "no corner in reality", 0.05),
    ),
    look=dict(type="plate"),
    dims=dict(ridge_y=e_(7.83, "ridge in plan"), rear_slope_deg=e_(22.6, "rear slope", 0.2)),
    material="the same moulding as the case",
    colour=BLACK,
    finish=SKIN + "; it lies in the shade in the maker's pictures",
    detail=[
        "Not a piece of its own in reality: part of DNK6766.",
        "The names of the sockets stand on the rear slope; they are read from the player's side.",
    ],
    maker_part="DNK6766 (Control Panel)",
    refs=[("BIG", "print"), ("CUPL", "real unit, from above"), ("AREARB", "real unit, from behind"), ("PAN2", "No. 1")],
    build=["Join it with the case."],
    unknown=[],
)

# bottom plate, z counted from its lowest point (1.05 mm above the desk, underside of the four round bosses)
Z0B = 1.05
zb = lambda z: round(z - Z0B, 3)
PX0, PX1, PXM = 3.5, 371.4, 187.45
BYM = 104.5
FEET = [("rear_left", 35.62, 21.71), ("rear_right", 339.2, 21.71), ("front_left", 35.62, 184.72), ("front_right", 339.2, 184.72)]
rib = lambda x0, x1, y0, y1: dict(
    box=[round(x1 - x0, 2), round(y1 - y0, 2), 0.98],
    r=1.0,
    at=[round((x0 + x1) / 2 - PXM, 3), round((y0 + y1) / 2 - BYM, 3), zb(3.15)],
)
RIBS = [
    (6.4, 8.5, 53.4, 153.6),
    (11.3, 13.5, 53.4, 153.6),
    (16.2, 18.4, 53.4, 153.6),
    (356.2, 358.3, 53.4, 153.6),
    (361.0, 363.1, 53.4, 75.9),
    (361.0, 363.1, 91.1, 153.6),
    (366.0, 368.1, 53.4, 75.9),
    (366.0, 368.1, 91.1, 153.6),
]
# screw holes: middle, width along x, length along y, corner radius, height of the head above the desk
SH = [
    ("front_left", 16.4, 199.3, 8.3, 10.0, 4.14, 16.0, 200.5, 16),
    ("left", 24.3, 92.9, 8.3, 10.0, 4.14, 24.5, 93.2, 16),
    ("middle_left", 97.8, 114.4, 8.3, 10.0, 4.14, 99.7, 117.8, 34),
    ("rear_left", 9.85, 11.6, 9.9, 10.6, 4.4, 10.0, 12.0, 16),
    ("front_middle", 213.0, 199.4, 8.3, 10.0, 4.14, 212.5, 200.5, 16),
    ("front_right", 361.8, 200.2, 8.5, 8.8, 4.2, 362.1, 200.5, 16),
    ("right", 366.1, 83.45, 7.6, 9.1, 3.75, 366.2, 84.2, 16),
    ("rear_right", 364.6, 11.2, 9.2, 9.2, 4.2, 364.1, 11.5, 16),
    ("rear_middle_right", 279.6, 5.55, 8.2, 10.5, 4.05, 280.0, 6.7, 16),
    ("rear_middle_left", 166.8, 5.55, 8.4, 10.5, 4.15, 166.8, 6.3, 16),
    ("middle", 250.6, 115.9, 8.5, 10.5, 4.2, 250.8, 117.2, 34),
]
BOT = (
    [
        dict(
            side=[
                [-1.1 - BYM, zb(4.13)],
                [206.05 - BYM, zb(4.13)],
                [210.1 - BYM, zb(7.7)],
                [207.6 - BYM, zb(7.7)],
                [205.3 - BYM, zb(6.63)],
                [-1.1 - BYM, zb(6.63)],
            ],
            w=round(PX1 - PX0, 2),
        )
    ]
    + [
        dict(
            inset=[[2.45, zb(1.55)], [0, zb(4.0)], [0, zb(4.6)]],
            w=314.4,
            d=129.7,
            r=8.0,
            at=[round(187.6 - PXM, 3), round(103.25 - BYM, 3), 0],
        )
    ]
    + [rib(*q) for q in RIBS]
    + [
        dict(
            rz=[
                [0, 0],
                [10.95, 0],
                [11.55, 0.10],
                [11.85, 0.38],
                [14.2, zb(3.78)],
                [14.55, zb(4.13)],
                [14.55, zb(4.6)],
                [0, zb(4.6)],
            ],
            at=[round(x - PXM, 3), round(y - BYM, 3), 0],
        )
        for _, x, y in FEET
    ]
    + [dict(box=[w, d, 12.0], r=r, at=[round(x - PXM, 3), round(y - BYM, 3), -2.0], cut=True) for _, x, y, w, d, r, *_ in SH]
    + [
        dict(
            xy=rrect(round(x - PXM, 3), round(y - BYM, 3), w + 2.4, d + 2.4, r + 1.2, 6),
            holes=[rrect(round(x - PXM, 3), round(y - BYM, 3), w, d, r, 6)],
            h=round(zh - 6.6, 2),
            at=[0, 0, zb(6.6)],
        )
        for _, x, y, w, d, r, _, _, zh in SH
    ]
    + [dict(cyl=[w + 1.0, 0.8], at=[round(x - PXM, 3), round(y - BYM, 3), zb(zh)]) for _, x, y, w, d, r, _, _, zh in SH]
)
P.part(
    "bottom_plate",
    "Bottom plate with raised middle, ribs and round foot bosses",
    "panel",
    dict(
        w=x_(round(PX1 - PX0, 2), "x 3.5 to 371.4"),
        d=x_(211.2, "y -1.1 to 210.1, parting line in the front bevel"),
        h=est(33.8, "lowest point of the bosses to the top of the two longest screw posts", 6),
    ),
    look=dict(type="panel"),
    dims=dict(
        wall=x_(2.5, "drawn wall", 0.3),
        underside_z=r_(4.13, "0.35 higher than the lower edge of the cheeks", 0.1),
        parting_line=dict(y=x_(210.1, "in the 45 degree bevel"), z=x_(7.7, "in the 45 degree bevel")),
        raised_middle=dict(
            x0=b_(30.4, "foot of its slope"),
            x1=b_(344.8, "foot of its slope"),
            y0=b_(38.4, "foot of its slope"),
            y1=b_(168.1, "foot of its slope"),
            corner_r=b_(8.0, "corners", 1.0),
            flat_z=e_(1.55, "flat underside above the desk"),
            slope_deg=e_(45, "all four sides", 3),
        ),
        ribs=dict(
            count=b_(8, "three at the left end, two whole and one cut in two at the right end", 0),
            w=b_(2.0, "each"),
            rise=e_(0.98, "below the plate", 0.15),
            pitch=b_(4.9, "middle to middle"),
        ),
        foot_boss=dict(
            foot_dia=e_(28.4, "at the lower edge of the case"),
            top_dia=e_(23.7, "at z 1.43"),
            edge_r=e_(0.9, "rounded edge", 0.3),
            z=e_(1.05, "its flat end above the desk"),
        ),
        screw_holes=dict(
            count=b_(11, "round, some with flat sides", 0),
            dia=b_(8.3, "most of them; opened to 10 along y, because the screws stand square to the panel"),
            depth=x_(12, "posts end 14 to 37 above the desk", 8),
        ),
    ),
    profile=dict(
        kind="solids",
        solids=BOT,
        c="photo",
        src="USEDB+EXT+END",
        tol=0.4,
        base="underside of the foot bosses, 1.05 mm above the desk",
    ),
    material="moulded plastic (ABS, marked in the service manual's drawing)",
    colour="#1e1e20",
    finish="fine matt grain, greyer than the case",
    detail=[
        "Let into the case from below: the case edge runs round it on the ends and the rear; at the front the plate itself forms the lower part of the 45 degree bevel, with a parting line at y 210.1, z 7.7.",
        "Raised middle: a flat field with 45 degree sides, 2.6 mm lower than the plate.",
        "Rating text in light grey straight on the raised middle, about x 204 to 336, y 44 to 107, with approval marks: leave that zone blank or use neutral words. A white label with bar code and serial number lies in it, x 280 to 331, y 85 to 105.",
    ],
    printed=dict(
        where="underside",
        colour="#b9bcbf",
        zones=[
            dict(what="rating text and approval marks, leave blank", x=[204.5, 335.5], y=[44, 106.5]),
            dict(what="white label with bar code and serial number", x=[280.2, 330.8], y=[84.7, 105.2]),
        ],
    ),
    maker_part="DNK6767 (Chassis)",
    refs=[
        ("RBELOW", "whole underside of a real unit, straight"),
        ("USEDB", "whole underside of a used unit"),
        ("EXT", "the plate on its own from above, No. 17"),
        ("END", "heights of raised part, ribs and feet"),
        ("RLEFT", "bosses and ribs seen from the left end"),
    ],
    build=[
        "Plate 2.5 mm, let into the case.",
        "Raise the middle field by 2.6 mm with 45 degree sides, corners r 8.",
        "Add the eight ribs and the four round bosses.",
        "Cut the 11 screw holes and put a tube behind each.",
    ],
    unknown=["depth of each screw hole", "ribs on its inner side"],
)
P.part(
    "foot",
    "Round rubber foot",
    "foot",
    dict(dia=e_(20.0, "sole"), h=e_(1.5, "0.45 of it lies in the boss, 1.05 shows", 0.2)),
    look=dict(type="foot"),
    dims=dict(visible_h=e_(1.05, "below the boss"), hole_dia=x_(6.0, "hole in its middle, seen in the exploded view", 0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[3.0, 0], [9.75, 0], [10.0, 0.25], [10.0, 1.5], [3.0, 1.5], [3.0, 0]]),
            dict(cyl=[6.1, 0.3], at=[0, 0, 1.0], colour="#111112"),
        ],
        c="photo",
        src="END+EXT",
        tol=0.15,
        base="the desk",
    ),
    material="foam rubber, self-adhesive",
    colour="#2b2b2d",
    finish="matt, lighter grey than the plate from below",
    maker_part="DEC3177 (Cushion)",
    refs=[("END", "height"), ("RBELOW", "all four in place"), ("EXT", "ring with a hole, No. 6"), ("USEDB", "used unit")],
    build=["Ring dia 20 with a 6 mm hole, 1.05 mm proud of the boss."],
    unknown=["whether the hole is open to the desk on every unit"],
)
P.part(
    "round_sheet",
    "Thin round sheet under the middle",
    "label",
    dict(dia=x_(20.0, "outside", 0.6), h=est(0.3, "a thin sheet, its thickness is not drawn", 0.2)),
    look=dict(type="label"),
    material="plastic or felt sheet, self-adhesive (est)",
    colour="#232325",
    finish="matt, the grey of the plate",
    profile=dict(kind="solids", solids=[dict(cyl=[20.0, 0.3])], c="drw", src="EXT", tol=0.6, base="its lower face"),
    maker_part="DAH3253 (Sheet)",
    refs=[("EXT", "No. 9, below the middle of the plate"), ("RBELOW", "in place"), ("USEDB", "in place")],
    build=["Flat disc on the raised middle."],
    unknown=["what it covers"],
)


def cross(dia, h, slot, w=0.75, deep=1.1, rim=0.55):
    """pan head with a cross recess, standing on the underside of the head"""
    a = dia / 2
    return [
        dict(rz=[[0, 0], [a - 0.12, 0], [a, 0.15], [a, h * rim], [a * 0.9, h * 0.78], [a * 0.6, h * 0.95], [0, h]]),
        dict(box=[slot, w, 3], at=[0, 0, h - deep], cut=True),
        dict(box=[w, slot, 3], at=[0, 0, h - deep], cut=True),
    ]


SCREW = dict(material="blackened steel", finish="satin black, a silver glint on the edges of the cross")
P.part(
    "screw_bottom",
    "Long case screw in the bottom plate",
    "screw",
    dict(dia=x_(6.0, "head", 0.4), h=est(2.0, "pan head of an M3 tapping screw, as the rear ones", 0.5)),
    look=dict(type="other"),
    dims=dict(
        thread=pub(3.0, "EXTL", "BPZ30P120: 3.0 x 12 tapping screw"),
        length=pub(12.0, "EXTL", "BPZ30P120"),
        cross_len=est(3.4, "as the rear screws", 0.5),
    ),
    profile=dict(kind="solids", solids=cross(6.0, 2.0, 3.4), c="drw", src="EXT", tol=0.5, base="underside of the head"),
    colour="#202021",
    maker_part="BPZ30P120FTB",
    refs=[("EXT", "No. 23, ten of them"), ("USEDB", "seen deep in their holes"), ("RBELOW", "real unit")],
    build=["Turned head, cross recess; deep in the holes of the plate."],
    unknown=["exact depth of each head"],
    **SCREW,
)
P.part(
    "screw_bottom_long",
    "Extra long thin screw near the middle of the bottom",
    "screw",
    dict(dia=x_(4.65, "head", 0.4), h=est(1.8, "small pan head", 0.5)),
    look=dict(type="other"),
    dims=dict(cross_len=est(2.8, "small head", 0.5)),
    profile=dict(kind="solids", solids=cross(4.65, 1.8, 2.8, 0.6), c="drw", src="EXT", tol=0.5, base="underside of the head"),
    colour="#202021",
    maker_part="DBA1453",
    refs=[("EXT", "No. 25"), ("USEDB", "seen deep in its hole")],
    build=["Turned head, cross recess."],
    unknown=["length"],
    **SCREW,
)
P.part(
    "screw_rear",
    "Case screw on the rear",
    "screw",
    dict(
        dia=r_(6.3, "head", 0.1), h=est(2.0, "pan head BBZ30P060; the head lies about level with the wall in its sunk hole", 0.5)
    ),
    look=dict(type="other"),
    dims=dict(
        thread=pub(3.0, "EXTL", "BBZ30P060: 3.0 x 6 screw"),
        length=pub(6.0, "EXTL", "BBZ30P060"),
        cross_len=r_(3.6, "cross recess", 0.3),
        cross_w=r_(0.75, "cross recess", 0.2),
    ),
    profile=dict(kind="solids", solids=cross(6.3, 2.0, 3.6), c="photo", src="REAR", tol=0.2, base="underside of the head"),
    colour="#202021",
    maker_part="BBZ30P060FTB",
    refs=[("REAR", "four of them, one above the DC socket"), ("RREARL", "real unit"), ("RREARR", "real unit"), ("EXT", "No. 21")],
    build=["Turned head, cross recess."],
    unknown=["height of the head"],
    **SCREW,
)
P.part(
    "screw_hook",
    "Screw of the cable hook",
    "screw",
    dict(dia=r_(6.2, "head", 0.1), h=est(2.0, "pan head BBZ30P080", 0.5)),
    look=dict(type="other"),
    dims=dict(
        thread=pub(3.0, "EXTL", "BBZ30P080: 3.0 x 8 screw"),
        length=pub(8.0, "EXTL", "BBZ30P080"),
        cross_len=r_(3.6, "cross recess", 0.3),
    ),
    profile=dict(kind="solids", solids=cross(6.2, 2.0, 3.6), c="photo", src="REAR", tol=0.2, base="underside of the head"),
    colour="#202021",
    maker_part="BBZ30P080FTB",
    refs=[("REAR", "in the hook"), ("RREARL", "real unit"), ("EXT", "No. 19")],
    build=["Turned head, cross recess."],
    unknown=["height of the head"],
    **SCREW,
)
P.part(
    "screw_din",
    "Screw beside the DIN sockets",
    "screw",
    dict(dia=q_(5.5, "head"), h=est(2.0, "M3 x 8 pan head with washer", 0.5)),
    look=dict(type="other"),
    dims=dict(
        thread=pub(3.0, "EXTL", "PMH30P080: M3 x 8"),
        length=pub(8.0, "EXTL", "PMH30P080"),
        inner_dia=q_(3.92, "inner circle of the drawing"),
    ),
    profile=dict(kind="solids", solids=cross(5.5, 2.0, 3.2, 0.7), c="drw", src="REARD", tol=0.2, base="underside of the head"),
    colour="#202021",
    maker_part="PMH30P080FTB",
    refs=[("REARD", "ten of them"), ("RREARL", "real unit"), ("RREARR", "real unit"), ("EXT", "No. 26")],
    build=["Turned head, cross recess."],
    unknown=["height of the head"],
    **SCREW,
)
P.part(
    "screw_usb",
    "Screw above the USB socket",
    "screw",
    dict(dia=r_(5.0, "head", 0.1), h=est(1.8, "M3 x 5 pan head", 0.5)),
    look=dict(type="other"),
    dims=dict(
        thread=pub(3.0, "EXTL", "Screw (M3*5)"), length=pub(5.0, "EXTL", "Screw (M3*5)"), cross_len=est(2.8, "small head", 0.4)
    ),
    profile=dict(kind="solids", solids=cross(5.0, 1.8, 2.8, 0.65), c="photo", src="REAR", tol=0.2, base="underside of the head"),
    colour="#202021",
    maker_part="DBA1340",
    refs=[("REAR", "in the dome above the socket"), ("RREARL", "real unit"), ("EXT", "No. 24")],
    build=["Turned head, cross recess."],
    unknown=["height of the head"],
    **SCREW,
)

# ---------------------------------------------------------------- 5. KNOBS, heights square to the panel
KRZ = [
    [0, 1.2],
    [7.18, 1.2],
    [7.085, 3.0],
    [6.82, 8.0],
    [6.51, 14.0],
    [6.36, 16.85],
    [6.13, 17.33],
    [5.75, 17.66],
    [5.5, 17.74],
    [5.08, 17.74],
    [5.08, 17.24],
    [0, 17.24],
]
LEAN = math.radians(3.03)
FLUTE = lambda a: dict(
    cyl=[1.5, 18.0],
    at=[round(7.63 * math.sin(math.radians(a)), 3), round(-7.63 * math.cos(math.radians(a)), 3), 0.8],
    axis=[
        round(-math.sin(LEAN) * math.sin(math.radians(a)), 5),
        round(math.sin(LEAN) * math.cos(math.radians(a)), 5),
        round(math.cos(LEAN), 5),
    ],
    cut=True,
)
KDIMS = dict(
    foot_dia=d_(14.36, "largest circle, at the lower edge"),
    dia_at_8=e_(13.64, "8 mm above the panel"),
    dia_at_16=e_(12.80, "16 mm above the panel"),
    shoulder_h=e_(16.85, "where the round shoulder begins"),
    rim_dia=t_(11.0, "flat rim"),
    recess_dia=t_(10.16, "recess for the disc"),
    underside_above_panel=e_(1.2, "gap under the knob", 0.15),
    draft_deg=e_(3.03, "each side leans in", 0.1),
    flute_w=t_(1.15, "half of the pitch", 0.15),
    flute_depth=t_(0.3, "shallow round grooves", 0.1),
    flute_pitch_deg=t_(18, "one groove every 18 degrees", 0),
)
KW = dict(
    material="moulded plastic (est ABS) with a soft satin skin",
    colour="#242426",
    finish="satin black, fine matt grain",
    mount="push fit on a 6 mm D shaft (exploded view)",
)
KREF = [
    ("END", "side view of the five right knobs"),
    ("BIG", "flutes and top"),
    ("CKNOB", "real unit, side-on"),
    ("EXT", "on its own, from above"),
]
for pid, name, num, more in (
    (
        "knob_plain",
        "Knob of the parameter encoders",
        "DAA1376",
        "SHAPE, MOD LENGTH, SCALE, SWING and the five knobs at the right",
    ),
    (
        "knob_select",
        "Rotary selector knob, with push",
        "DAA1388",
        "the SELECT knob in the glossy strip; the same outline as the others, its own part number",
    ),
):
    P.part(
        pid,
        name,
        "knob",
        dict(dia=d_(14.36, "largest circle, at the lower edge"), h=e_(17.74, "rim above the panel")),
        look=dict(type="encoder", cap_color="#4b4b4b", body_color="#242426"),
        dims=KDIMS,
        profile=dict(
            kind="solids",
            solids=[dict(rz=KRZ)] + [FLUTE(a) for a in range(0, 360, 18)],
            rz=KRZ,
            c="photo",
            src="END+BIG",
            tol=0.08,
            base="the panel under the knob",
        ),
        detail=[
            "20 shallow round flutes, one every 18 degrees, one of them exactly at the rear; they run out in the round shoulder.",
            "Recess in the top that holds a glued disc with a fine black gap round it.",
            more + ".",
        ],
        motion=dict(
            kind="rotate and press" if pid == "knob_select" else "rotate",
            axis="z",
            endless=True,
            note="no mark on the panel or the knob: endless encoder",
        ),
        maker_part=num,
        refs=KREF + ([("RSEL", "real unit, from close up")] if pid == "knob_select" else [("AENDR", "used unit")]),
        build=[
            "Turn the outline.",
            "Cut 20 flutes 1.15 wide and 0.3 deep that lean 3 degrees with the side.",
            "Recess dia 10.16 in the top for the disc.",
        ],
        unknown=["inside: sleeve and spring"],
        **KW,
    )
NOSE = [
    [-3.1, -5.9],
    [-2.19, -6.86],
    [-1.81, -7.2],
    [-1.38, -7.76],
    [-0.75, -8.0],
    [0.75, -8.0],
    [1.38, -7.76],
    [1.81, -7.2],
    [2.19, -6.86],
    [3.1, -5.9],
]
NRZ = [[0, 1.2], [8.05, 1.2], [7.2, 16.4], [6.7, 17.2], [5.9, 17.66], [5.5, 17.74], [0, 17.74]]
P.part(
    "knob_depth",
    "DEPTH knob with nose and white line",
    "knob",
    dict(dia=d_(14.36, "largest circle without the nose"), h=e_(17.74, "rim above the panel, as the others")),
    look=dict(type="knob", style="pointer", cap_color="#4b4b4b", body_color="#242426"),
    dims=dict(
        KDIMS,
        nose_r=d_(8.29, "tip of the nose from the middle, with the white line"),
        nose_w=d_(4.4, "nose where it leaves the round side", 0.2),
        pointer_w=t_(1.47, "white line"),
        pointer_r0=t_(5.0, "white line begins at the disc"),
        pointer_r1=t_(8.3, "white line ends at the tip, seen from above"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=KRZ)]
        + [FLUTE(a) for a in range(18, 360, 18)]
        + [
            dict(xy=NOSE, h=16.6, at=[0, 0, 1.2], within=dict(rz=NRZ)),
            dict(
                box=[1.47, 3.3, 16.6],
                at=[0, -6.68, 1.2],
                colour="#f4f6f6",
                within=dict(rz=[[q[0] + (0.24 if q[0] else 0), q[1] + (0.04 if q[1] > 17 else 0)] for q in NRZ]),
            ),
        ],
        rz=KRZ,
        c="photo",
        src="END+BIG+TOPD",
        tol=0.1,
        base="the panel under the knob",
    ),
    detail=[
        "19 flutes, one every 18 degrees, none at the pointer.",
        "A nose runs down the whole side; a white line 1.47 mm wide starts at the disc, crosses the shoulder and runs down the nose to the lower edge.",
        "No black gap round the disc in the maker's picture, unlike on the other knobs.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=d_(300, "end marks at 210 and 150 degrees", 3),
        note="the picture shows it in the middle",
    ),
    maker_part="DAA1377",
    refs=[
        ("BIG", "flutes, nose and top"),
        ("TOPD", "outline of the nose"),
        ("CKNOB", "real unit, side-on"),
        ("RREARR", "white line seen from behind"),
        ("EXT", "No. 12"),
    ],
    build=["As the plain knob, 19 flutes.", "Add the nose, then the white line on it."],
    unknown=["inside: sleeve and spring"],
    **KW,
)
P.part(
    "knob_disc",
    "Textured disc in the knob top",
    "label",
    dict(dia=x_(10.1, "disc", 0.2), h=x_(0.45, "thickness", 0.15)),
    look=dict(type="label"),
    dims=dict(seen_dia=t_(9.95, "textured face inside the black gap")),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [5.03, 0], [5.03, 0.1], [0, 0.1]], colour="#050505"),
            dict(rz=[[0, 0.1], [4.975, 0.1], [4.975, 0.40], [4.92, 0.45], [0, 0.45]]),
        ],
        c="photo",
        src="BIG+EXT",
        tol=0.1,
        base="floor of the recess in the knob",
    ),
    material="plastic or aluminium sheet with a rough grain (est)",
    colour="#4b4b4b",
    finish="rough grain of many short bright and dark flecks, dark grey, matt",
    maker_part="DAH3211 (Sheet), 11 of them",
    refs=[
        ("BIG", "seen from above, 8.8 px per mm"),
        ("EXT", "on its own, No. 13"),
        ("RSEL", "real unit"),
        ("AENDR", "used unit"),
    ],
    build=["Flat disc, strong fine bump map."],
    unknown=["material"],
)
P.part(
    "shaft",
    "Shaft of an encoder in its panel hole",
    "other",
    dict(dia=x_(6.0, "shaft", 0.4), h=e_(1.2, "gap between panel and knob; the shaft goes on up into the knob", 0.15)),
    look=dict(type="other"),
    dims=dict(
        opening_dia=x_(11.4, "hole in the panel round the shaft", 0.4),
        top_above_panel=x_(13.6, "end of the shaft inside the knob", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[6.0, 15.6], at=[0, 0, -2.0]), dict(cyl=[11.2, 0.4], at=[0, 0, -2.4], colour="#0c0c0d")],
        c="drw",
        src="EXT",
        tol=0.4,
        base="the panel",
    ),
    material="metal shaft with a flat",
    colour="#3a3a3c",
    finish="dark, in the shadow of the knob",
    refs=[("EXT", "holes round the shafts"), ("PAN1", "encoders on the panel board")],
    build=["Post dia 6 in a hole dia 11.4, hidden by the knob but for a 1.2 mm gap."],
    unknown=["type of the encoders (the board is one replaceable assembly)"],
)

# ---------------------------------------------------------------- 6. KEYS
RED, REDL, GREEN, GREENL, ORANGE, ORANGEL, LIME, LIMEL, LAMPW, LAMPWL = (
    "#f02121",
    "#fe5a59",
    "#13b44b",
    "#35f67c",
    "#f58a30",
    "#fcb07d",
    "#c2d203",
    "#e4f748",
    "#d7d8d8",
    "#f6f7f7",
)
SMOKE, FILM, KEYTOP = "#8f9094", "#222223", "#2b2b2c"
KEYH = 1.50
KINS = [[0, -2.6], [0, 1.0], [0.06, 1.08], [0.8, KEYH]]
OPEN = lambda w, d: dict(
    opening_w=d_(w, "opening in the panel, the outline that is drawn"),
    opening_d=d_(d, "opening in the panel, the outline that is drawn"),
    opening_corner_r=d_(1.0, "corners of the opening"),
)
KEYD = dict(
    side_h=two(1.05, "upright side above the panel"),
    bevel_w=t_(0.8, "sloped edge all round, seen from above"),
    flat_w=d_(13.0, "flat top"),
    flat_d=d_(7.4, "flat top"),
    edge_r=t_(0.2, "between side and bevel", 0.1),
    gap=t_(0.5, "dark gap to the panel all round"),
)
KEYS_ = dict(
    w=t_(14.6, "0.5 mm smaller than its opening all round"),
    d=t_(9.0, "0.5 mm smaller than its opening all round"),
    h=two(KEYH, "flat top above the panel; three pictures agree to 0.02 mm", 0.03),
)
KMOT = dict(
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under each key; not measured", 0.3)),
    mount="moulded in pairs or groups on spring arms, screwed under the case moulding (exploded view)",
)
P.part(
    "key_dark",
    "Dark key with lit letters",
    "button",
    KEYS_,
    dims=dict(KEYD, **OPEN(15.6, 10.0)),
    look=dict(type="button", style="solid", cap_color=KEYTOP),
    colour=KEYTOP,
    material="clear plastic key painted black, the letters left open (est)",
    finish="satin black with a fine grain, letters shine through when lit",
    profile=dict(
        kind="solids",
        solids=[dict(inset=KINS, w=14.6, d=9.0, r=0.6)],
        c="photo",
        src="BIG+ANGLE+FRONTUP",
        tol=0.06,
        base="the panel",
    ),
    light=None,
    detail=[
        "SHIFT, STOP, GLOBAL, PITCH, GATE, VELOCITY and FIXED LENGTH. SHIFT has black letters in a white printed box, STOP a white square, the others orange letters."
    ],
    maker_part="DAC3403 (SHIFT, STOP), DAC3382 (PITCH, GLOBAL), DAC3383 (GATE, VELOCITY), DAC3384 (FIXED LENGTH)",
    refs=[
        ("BIG", "plan and letters"),
        ("FRONTUP", "height"),
        ("RPADS", "real unit: VELOCITY key at an angle"),
        ("PAN2", "on their own, No. 3, 4, 5 and 9"),
        ("DTRANS", "SHIFT and STOP"),
    ],
    build=[
        "Block 14.6 x 9.0 with r 0.6, upright to 1.05.",
        "Sloped edge 0.8 wide up to the flat top at 1.50.",
        "Letters as light windows.",
    ],
    unknown=["travel"],
    **KMOT,
)


def lit_key(pid, name, glow, keys, numbers, refs):
    P.part(
        pid,
        name,
        "button",
        KEYS_,
        dims=dict(
            KEYD,
            film_w=d_(12.2, "dark print on the flat top"),
            film_d=d_(6.6, "dark print on the flat top"),
            clear_rim=t_(0.4, "clear rim between the print and the sloped edge"),
            **OPEN(15.6, 10.0),
        ),
        look=dict(type="button", style="framed", light=glow, cap_color=FILM),
        colour=SMOKE,
        profile=dict(
            kind="solids",
            solids=[
                dict(inset=KINS, w=14.6, d=9.0, r=0.6, colour=glow, glow=0.55),
                dict(box=[12.2, 6.6, 0.02], r=0.15, at=[0, 0, KEYH], colour=FILM),
            ],
            c="photo",
            src="BIG+ANGLE+FRONTUP+TOPD",
            tol=0.06,
            base="the panel",
        ),
        material="clear smoky plastic, dark print on the top with the sign left open",
        finish="lit: rim and sides glow in the colour of the lamp; unlit: smoky grey, clear, with a dim sign in its own colour",
        light=dict(colour=glow, where="body and sign, from below"),
        detail=[keys + "."],
        maker_part=numbers,
        refs=[
            ("BIG", "plan, sign, colour when lit"),
            ("FRONTUP", "height"),
            ("CWARP", "TIME WARP from very close: clear body, sloped edge"),
            ("PAN2", "on their own"),
        ]
        + refs,
        build=[
            "Clear block 14.6 x 9.0 with r 0.6, upright to 1.05, sloped edge 0.8 wide.",
            "Dark film 12.2 x 6.6 on the flat top, sign left open.",
            "Light it from below.",
        ],
        unknown=["travel"],
        **KMOT,
    )


lit_key(
    "key_red",
    "Clear key, red lamp",
    RED,
    "REC, 1/2X, GATE HOLD, 2X, the six rhythm keys and the six HARMONIZER keys",
    "DAC3386 (REC), DAC3387 (H 1, 2), DAC3388 (H 3, 4), DAC3389 (H 5, 6), DAC3390 (1/16, 1/32), DAC3391 (1/4, 1/8), DAC3392 (TRIPLET, DOTTED), DAC3397 (GATE HOLD, 2X), DAC3398 (1/2X)",
    [("CHARM", "HARMONIZER keys at a low angle"), ("RSPEED", "SPEED CONTROL keys in the dark")],
)
lit_key(
    "key_green",
    "Clear key, green lamp",
    GREEN,
    "PLAY",
    "DAC3386 (one piece with REC)",
    [("DTRANS", "real unit, in the well"), ("RUPL", "real unit, lit")],
)
lit_key(
    "key_orange",
    "Clear key, orange lamp",
    ORANGE,
    "ARP and the six running direction keys",
    "DAC3398 (ARP), DAC3393 (right arrow), DAC3394 (down, zigzag), DAC3395 (clockwise), DAC3396 (counterclockwise, skip back)",
    [("RKEYS", "ARP lit in the dark"), ("RPADS", "skip back key lit")],
)
lit_key(
    "key_lime",
    "Clear key, yellow-green lamp",
    LIME,
    "REV and SWITCH BACK",
    "DAC3393 (REV), DAC3395 (SWITCH BACK)",
    [("RWHOLE", "real unit, lit"), ("RLEFTOFF", "real unit, unlit")],
)
lit_key("key_white", "Clear key, white lamp", LAMPW, "TIME WARP", "DAC3385", [("CDISP", "real unit"), ("RSEL", "real unit")])
P.part(
    "key_mode",
    "Mode key of the middle column",
    "button",
    dict(
        w=t_(18.6, "0.5 mm smaller than its opening all round"),
        d=t_(8.7, "0.5 mm smaller than its opening all round"),
        h=two(KEYH, "flat top above the panel", 0.03),
    ),
    dims=dict(
        side_h=two(1.05, "upright side above the panel"),
        bevel_w=t_(0.8, "sloped edge"),
        flat_w=d_(17.0, "flat top"),
        flat_d=d_(7.1, "flat top"),
        **OPEN(19.6, 9.7),
    ),
    look=dict(type="button", style="solid", cap_color=KEYTOP),
    colour=KEYTOP,
    material="clear plastic key painted black, the letters left open (est)",
    finish="satin black with a fine grain, letters shine through when lit",
    profile=dict(
        kind="solids",
        solids=[dict(inset=KINS, w=18.6, d=8.7, r=0.6)],
        c="photo",
        src="BIG+ANGLE+FRONTUP",
        tol=0.06,
        base="the panel",
    ),
    detail=[
        "TRACK white, TRK MUTE and PATTERN yellow, SCALE and TRANSPOSE red, TRIGGER, TIE and ACTIVE orange letters; unlit they stay dim in the same colour."
    ],
    maker_part="DAC3399 (TRK MUTE, TRACK), DAC3400 (SCALE, PATTERN), DAC3401 (TRANSPOSE, TIE), DAC3402 (TRIGGER, ACTIVE)",
    refs=[
        ("BIG", "plan and letters"),
        ("DMODES", "real unit, some lit, some off"),
        ("RKEYS", "real unit in the dark"),
        ("PAN2", "on their own, No. 24 to 27"),
    ],
    build=["Block 18.6 x 8.7 with r 0.6, upright to 1.05, sloped edge 0.8 wide, flat top at 1.50.", "Letters as light windows."],
    unknown=["travel"],
    **KMOT,
)
WIDE = dict(
    w=t_(20.3, "0.5 mm smaller than its opening all round"),
    d=t_(8.7, "0.5 mm smaller than its opening all round"),
    h=two(KEYH, "flat top above the panel", 0.03),
)
WPRO = dict(
    kind="solids", solids=[dict(inset=KINS, w=20.3, d=8.7, r=0.6)], c="photo", src="BIG+ANGLE+FRONTUP", tol=0.06, base="the panel"
)
WK = dict(
    look=dict(type="button", style="solid", cap_color=KEYTOP),
    colour=KEYTOP,
    material="black plastic, white print (no lamp seen in any picture)",
    finish="satin black with a fine grain",
    profile=WPRO,
    unknown=["travel"],
    **KMOT,
)
P.part(
    "key_wide",
    "COPY and PASTE key",
    "button",
    WIDE,
    dims=dict(side_h=two(1.05, "upright side above the panel"), bevel_w=t_(0.8, "sloped edge"), **OPEN(21.3, 9.7)),
    maker_part="DAC3406 (COPY, PASTE)",
    refs=[("BIG", "plan and letters"), ("CDISP", "real unit"), ("PAN2", "No. 11")],
    build=["Block 20.3 x 8.7 with r 0.6, upright to 1.05, sloped edge 0.8 wide, flat top at 1.50."],
    **WK,
)
P.part(
    "key_arrow",
    "Page arrow key",
    "button",
    WIDE,
    dims=dict(
        side_h=two(1.05, "upright side above the panel"),
        bevel_w=t_(0.8, "sloped edge"),
        hole_w=d_(
            21.3, "opening in the panel; both openings and the bridge between them are cut as one by the piece arrow_bridge"
        ),
        hole_d=d_(9.7, "opening in the panel"),
    ),
    maker_part="DAC3407 (both arrows)",
    refs=[("BIG", "plan and signs"), ("RPADS", "real unit at an angle"), ("PAN2", "No. 10")],
    build=["Block 20.3 x 8.7 with r 0.6, upright to 1.05, sloped edge 0.8 wide, flat top at 1.50."],
    **WK,
)
arc = [[round(-4.84 + 9.68 * k / 16, 3), round(2.6 - 1.2 * (1 - (2 * k / 16 - 1) ** 2), 3)] for k in range(17)]
P.part(
    "arrow_bridge",
    "Scooped bridge between the two arrow keys",
    "bezel",
    dict(
        w=d_(4.6, "between the two openings, x 274.40 to 279.00"),
        d=d_(9.68, "as the openings of the keys"),
        h=est(2.6, "thickness of the moulding here", 0.5),
    ),
    look=dict(type="label"),
    dims=dict(
        scoop_depth=est(1.2, "from the shading of the maker's render and the notch seen in the bonedo close-up", 0.5),
        opening_w=d_(47.2, "x 253.10 to 300.30, both key openings and the bridge"),
        opening_d=d_(9.7, "yd 60.02 to 69.72"),
        opening_corner_r=d_(1.0, "corners"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(side=[[-4.84, 0], [4.84, 0]] + arc[::-1], w=4.6)],
        c="photo",
        src="BIG",
        tol=0.4,
        base="2.6 mm below the panel",
    ),
    material="part of the case moulding DNK6766",
    colour=BLACK,
    finish=SKIN,
    maker_part="DNK6766 (Control Panel)",
    refs=[("BIG", "shading: a hollow with its axis along x"), ("RPADS", "real unit at an angle"), ("RSEL", "real unit")],
    build=["The panel dips between the two keys in a round hollow, 4.6 wide, 9.7 long, about 1.2 deep."],
    unknown=["exact depth"],
)
SPH = lambda r: round(24 - math.sqrt(24 * 24 - r * r), 3)
dome = lambda R0, lift=0.0: [[round(R0 * (1 - k / 8), 3), round(2.0 - SPH(R0 * (1 - k / 8)) + lift, 3)] for k in range(9)]
for pid, name, film, num, what in (
    ("key_tap", "TAP key, round", 11.50, "DAC3404 (one piece with TRIG PROB)", "TAP"),
    ("key_trig", "TRIG PROB key, round", 10.96, "DAC3404 (one piece with TAP)", "TRIG PROB"),
):
    P.part(
        pid,
        name,
        "button",
        dict(
            dia=t_(12.8, "body, 0.5 mm smaller than its opening all round"), h=two(2.0, "middle of its slightly round top", 0.05)
        ),
        dims=dict(
            opening_dia=d_(13.8, "opening, as drawn"),
            side_h=two(0.75, "upright side above the panel"),
            shoulder_dia=t_(11.5, "where the round top begins, 1.30 above the panel"),
            top_r=two(24, "radius of the round top", 3),
            film_dia=d_(film, "dark print on the top"),
        ),
        look=dict(type="button", style="framed", light=ORANGE, cap_color=FILM),
        colour=SMOKE,
        material="clear smoky plastic, dark print on the top with the letters left open",
        finish="lit: orange ring round the dark print; unlit: smoky grey, clear",
        light=dict(colour=ORANGE, where="ring and letters, from below"),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=[[0, -2.6], [6.4, -2.6], [6.4, 0.75], [5.75, 1.30]] + dome(5.75)[1:], colour=ORANGE, glow=0.55),
                dict(rz=[[0, 1.0], [film / 2, round(2.0 - SPH(film / 2) - 0.05, 3)]] + dome(film / 2, 0.02), colour=FILM),
            ],
            c="photo",
            src="BIG+ANGLE+FRONTUP",
            tol=0.08,
            base="the panel",
        ),
        detail=[what + ": the only two round keys, with a slightly domed top."],
        maker_part=num,
        refs=[
            ("BIG", "plan, letters, colour when lit"),
            ("FRONTUP", "height"),
            ("DTRANS" if pid == "key_tap" else "RWHOLE", "real unit"),
            ("PAN2", "on its own, No. 28"),
        ],
        build=[
            "Turn the body dia 12.8 with a domed top.",
            f"Dark film dia {film} on the dome, letters left open.",
            "Light it from below.",
        ],
        unknown=["travel"],
        **KMOT,
    )
P.part(
    "key_back",
    "BACK key, small long round",
    "button",
    dict(w=t_(10.7, "body"), d=t_(4.45, "body"), h=two(0.83, "above the panel", 0.1)),
    dims=dict(
        opening_w=d_(11.6, "opening in the strip"),
        opening_d=d_(5.4, "opening in the strip"),
        opening_corner_r=d_(2.68, "half round ends"),
        edge_r=t_(1.1, "round edge", 0.2),
        flat_w=t_(8.5, "flat top"),
        flat_d=t_(2.25, "flat top"),
    ),
    look=dict(type="button", style="solid", cap_color="#3a3b3e"),
    colour="#3a3b3e",
    material="plastic with a dark metal look",
    finish="glossy dark chrome or lacquer, brighter than everything round it",
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -2.6], [0, -0.20], [0.12, 0.24], [0.45, 0.60], [1.1, 0.83]], w=10.7, d=4.45, r=2.2)],
        c="photo",
        src="BIG+FRONTUP",
        tol=0.1,
        base="the panel",
    ),
    maker_part="DAC2874 (Button/BCK)",
    refs=[("BIG", "plan"), ("RSEL", "real unit from close up"), ("RUPL", "real unit"), ("PAN2", "on its own, No. 8")],
    build=["Long round body, edges rounded r 1.1, glossy."],
    unknown=["travel", "whether it is plated or painted"],
    **KMOT,
)
P.part(
    "pad",
    "Pad",
    "pad",
    dict(
        w=t_(21.8, "0.5 mm smaller than its opening all round"),
        d=t_(21.8, "0.5 mm smaller than its opening all round"),
        h=two(2.0, "top above the panel", 0.03),
    ),
    dims=dict(
        opening_w=d_(22.8, "opening in the panel"),
        opening_d=d_(22.8, "opening in the panel"),
        opening_corner_r=d_(1.5, "corners of the opening"),
        corner_r=t_(1.1, "corners of the pad", 0.2),
        edge_r=t_(0.55, "round top edge", 0.1),
        ring_outer=d_(20.0, "outside of the lit ring, square corners"),
        ring_inner=d_(17.0, "inside of the lit ring"),
        pitch=d_(25.9, "from pad to pad, both ways"),
    ),
    look=dict(type="performance_pad", unlit="#8d8a92", cap_color="#292929", light="#f69c55"),
    colour="#292929",
    material="silicone rubber, all 16 in one sheet, with a clear ring",
    finish="matt dark grey, fine; the ring is flush and glows, unlit it is grey with a touch of mauve",
    light=dict(colour="#f69c55", where="ring, any colour (RGB)"),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -2.6], [0, 1.45], [0.16, 1.84], [0.55, 2.0]], w=21.8, d=21.8, r=1.1, colour="#313131"),
            dict(box=[20.0, 20.0, 0.015], r=0.1, at=[0, 0, 2.0], colour="#f69c55", glow=0.9),
            dict(box=[17.0, 17.0, 0.03], r=0.1, at=[0, 0, 2.0]),
        ],
        c="photo",
        src="BIG+ANGLE+FRONTUP+TOPD",
        tol=0.05,
        base="the panel",
    ),
    detail=[
        "Four rows of four, number in white in the upper left corner.",
        "In the maker's pictures ring colours differ from pad to pad: orange, magenta and white.",
    ],
    motion=dict(
        kind="press",
        axis="z",
        travel_mm=est(0.8, "rubber over a pressure sensor (DEC3790), hardly moves", 0.5),
        senses="how hard it is hit",
    ),
    mount="rubber sheet DEB2062 on the sensor DEC3790 and the sheet DEC3794, held from below by the stay DNF2045",
    maker_part="DEB2062 (Button)",
    refs=[
        ("BIG", "plan, rings, numbers"),
        ("RPADS", "real unit from close up at a low angle"),
        ("CPADS", "real unit, edge from very close"),
        ("FRONTUP", "height"),
        ("PAN1", "all pads as one sheet, No. 13"),
    ],
    build=[
        "Block 21.8 x 21.8 with r 1.1, top edge rounded r 0.55.",
        "Ring between 20.0 and 17.0 mm, sharp corners, flush, lit from below.",
        "White number in the upper left corner.",
    ],
    unknown=["travel"],
)

# ---------------------------------------------------------------- 7. STRIP, DISPLAYS, WELL, SLIDER, LAMP
SX, SYD = 187.402, 38.5695
sp = lambda x, yd: (round(x - SX, 3), round(yd - SYD, 3))
HOLES = [
    rrect(*sp(78.999, 40.955), 62.0, 14.4, 2.71),
    rrect(*sp(27.398, 40.870), 15.6, 10.0, 1.0),
    ring_pts(*sp(128.4, 40.870), 6.9, 48),
    rrect(*sp(155.4, 33.020), 15.6, 10.0, 1.0),
    rrect(*sp(155.401, 48.619), 11.6, 5.4, 2.69, 8),
    ring_pts(*sp(186.956, 40.870), 5.7, 48),
    rrect(*sp(320.405, 40.870), 15.6, 10.0, 1.0),
]
WINDOWS = [rrect(*sp(229.552, 40.869), 36.3, 13.8, 0.05), rrect(*sp(272.054, 40.869), 36.3, 13.8, 0.05)]
STR = rrect(0, 0, 358.608, 31.001, 0.5)
P.part(
    "strip",
    "Glossy clear strip over the displays, printed black on its back",
    "panel",
    dict(
        w=d_(358.61, "x 8.10 to 366.71"),
        d=d_(31.0, "yd 23.07 to 54.07, along the panel"),
        h=two(
            1.05,
            "clear plate 1.0 with the print on its back: the print seems 0.44 deep at 55 degrees, as behind 1.0 mm of acrylic",
            0.15,
        ),
    ),
    look=dict(type="panel"),
    dims=dict(
        corner_r=d_(0.5, "corners"),
        edge_r=t_(0.35, "rounded upper edge", 0.15),
        gap_rear=t_(0.22, "dark gap to the panel behind it"),
        gap_front=t_(0.20, "dark gap to the panel in front of it"),
        window_w=d_(36.3, "clear window over each display"),
        window_d=d_(13.8, "clear window over each display"),
        windows_x=[d_(229.552, "left window, middle"), d_(272.054, "right window, middle")],
        well=dict(
            w=d_(62.0, "cut-out for the transport keys, x 48.0 to 110.0"),
            d=d_(14.4, "cut-out for the transport keys"),
            corner_r=d_(2.71, "cut-out"),
        ),
        select_hole=x_(11.4, "round the shaft of the SELECT knob", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=STR, holes=HOLES + WINDOWS, h=0.05, colour="#070707"),
            dict(xy=STR, holes=HOLES, h=1.0, at=[0, 0, 0.05], colour="#101013", alpha=0.10),
        ],
        c="photo",
        src="TOPD+BIG+ANGLE",
        tol=0.06,
        base="its glued back, 1.05 mm below the panel",
    ),
    material="clear plastic plate (est PMMA or PC), black and white print on the back",
    colour="#070707",
    finish="high gloss, deep black, reflects like a mirror; white print seen through the clear plate",
    maker_part="DAH3212 (Panel)",
    detail=[
        "Flush with the panel. All white words and boxes on it lie on its BACK, 1.0 mm deep.",
        "Cut-outs: SHIFT, the well of REC, STOP and PLAY, TAP, GLOBAL, BACK, SELECT, TIME WARP.",
    ],
    refs=[
        ("BIG", "plan and print"),
        ("RUPL", "real unit: gloss"),
        ("DTRANS", "real unit: gloss, well"),
        ("EXT", "on its own, No. 16"),
        ("CUPL", "real unit from above"),
    ],
    build=[
        "Clear plate 358.6 x 31.0 x 1.0, upper edge rounded r 0.35.",
        "Cut the openings.",
        "Black layer on the back with two clear windows, white print in the same plane.",
    ],
    unknown=["kind of plastic", "thickness of the glue"],
)
P.part(
    "well",
    "Well of the transport keys, a rim and a sunk floor",
    "bezel",
    dict(
        w=t_(61.05, "rim, 0.45 mm inside the cut-out of the strip"),
        d=t_(13.45, "rim, 0.45 mm inside the cut-out of the strip"),
        h=est(2.5, "part of the moulding", 0.5),
    ),
    look=dict(type="label"),
    dims=dict(
        rim_w=t_(0.69, "flat rim, 0.65 to 0.73"),
        rim_below_strip=two(0.1, "rim against the face of the strip", 0.1),
        floor_w=d_(57.6, "floor, x 50.2 to 107.8"),
        floor_d=d_(10.0, "floor, as deep as the keys' openings"),
        floor_corner_r=d_(1.0, "floor"),
        floor_depth=two(1.0, "floor below the panel", 0.15),
        keys_x=[d_(57.998, "REC"), d_(78.999, "STOP"), d_(99.999, "PLAY")],
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[61.05, 13.45, 2.5], r=2.25),
            dict(inset=[[0, 1.6], [-1.03, 2.5], [-1.1, 2.7]], w=57.6, d=10.0, r=1.0, cut=True),
        ]
        + [dict(box=[15.6, 10.0, 6], r=1.0, at=[round(x - 78.999, 3), 0.015, -2], cut=True) for x in (57.998, 78.999, 99.999)],
        c="photo",
        src="BIG+TOPD+ANGLE",
        tol=0.12,
        base="2.6 mm below the panel",
    ),
    material="part of the case moulding DNK6766, it comes up through the cut-out of the strip",
    colour="#2c2c2d",
    finish=SKIN,
    maker_part="DNK6766 (Control Panel)",
    refs=[
        ("BIG", "rim, slope, floor"),
        ("DTRANS", "real unit from close up"),
        ("RUPL", "real unit"),
        ("PAN2", "ring round the three openings, No. 1"),
    ],
    build=[
        "Rim 61.05 x 13.45 with r 2.25, just below the strip.",
        "Funnel down to a floor of 57.6 x 10 mm, 1.0 mm deep.",
        "Three key openings 15.6 x 10 in the floor.",
    ],
    unknown=[],
)
P.part(
    "display",
    "OLED display with its sloped frame, under the strip",
    "display",
    dict(
        w=d_(36.3, "clear window in the strip"),
        d=d_(13.8, "clear window in the strip"),
        h=est(1.7, "frame and glass together, below the strip", 0.4),
    ),
    look=dict(type="display", style="oled", screen_color="#0f0b1a", text_color="#a0c5f0"),
    dims=dict(
        face_w=d_(33.57, "visible face"),
        face_d=d_(11.17, "visible face"),
        face_depth=two(
            2.24, "face below the panel: the picture seems 1.70 deep at 55 degrees through 1.0 mm of clear plate", 0.15
        ),
        frame_slope_w=d_(1.32, "sloped sides of the frame, seen from above"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[38.2, 15.7, 1.64], colour="#0a0a0b"),
            dict(inset=[[0, 0.5], [-1.36, 1.66], [-1.5, 1.8]], w=33.57, d=11.17, r=0.1, cut=True),
            dict(box=[33.57, 11.17, 0.02], at=[0, 0, 0.5], colour="#0f0b1a"),
        ],
        c="photo",
        src="TOPD+ANGLE+FRONTUP",
        tol=0.15,
        base="0.5 mm below the visible face",
    ),
    material="glass with a passive matrix OLED, black plastic frame",
    colour="#0f0b1a",
    finish="glossy black, letters light blue",
    light=dict(colour="#a0c5f0", where="letters and signs, light blue on black"),
    maker_part="MXS4057 (Matrix OEL), two of them",
    detail=[
        "Two equal displays side by side behind one strip, middles 42.5 mm apart.",
        "Left: name and settings; right: track, pattern, page and beat.",
    ],
    refs=[
        ("BIG", "plan, lit"),
        ("RSEL", "real unit, lit"),
        ("CDISP", "real unit, lit"),
        ("PAN1", "No. 5"),
        ("TOPD", "window and visible face"),
    ],
    build=[
        "Black glass 33.57 x 11.17, 2.2 mm below the panel.",
        "Sloped black frame up to the window of the strip.",
        "Write own neutral text into it.",
    ],
    unknown=["number of dots (not stated)"],
)
P.part(
    "slider_cap",
    "GROOVE BEND slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t_(11.0, "at the foot", 0.05),
            d=t_(14.96, "at the foot", 0.05),
            h=two(16.1, "top above the panel", 0.05),
            color="#2a2a2a",
            finish="satin",
            line=False,
        )
    ),
    look=dict(type="crossfader", cap_color="#2a2a2a"),
    dims=dict(
        foot_r=t_(4.2, "corners at the foot", 0.1),
        underside=two(1.15, "gap under the cap", 0.1),
        top_w=two(6.9, "flat top"),
        top_d=two(11.0, "flat top"),
        top_r=two(2.8, "corners of the flat top", 0.2),
        shoulder_w=two(8.9, "15.1 mm above the panel, where the round shoulder begins"),
        shoulder_d=two(13.0, "15.1 mm above the panel"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 1.15], [1.02, 15.1], [1.32, 15.8], [2.02, 16.1]], w=11.0, d=14.96, r=4.2)],
        c="photo",
        src="BIG+ANGLE+FRONTUP+END",
        tol=0.1,
        base="the panel",
    ),
    material="moulded plastic",
    colour="#2a2a2a",
    finish="satin black, fine even texture, no line on it",
    motion=dict(
        kind="slide", axis="x", springs_back="to the middle (spring DBH1815)", travel_mm=est(31, "slot 43.0 less the lever", 2)
    ),
    maker_part="DAA1389 (Knob)",
    refs=[
        ("BIG", "plan"),
        ("RSLIDE", "real unit from close up"),
        ("RCAP", "real unit from the side"),
        ("CCAP", "real unit side-on"),
        ("EXT", "on its own, No. 11"),
    ],
    build=[
        "Rounded block whose four sides lean in by 4.2 degrees, plan corners r 4.2 at the foot.",
        "Round the shoulder off to the flat top 6.9 x 11.0.",
    ],
    unknown=["travel, measured only as the slot"],
)
P.part(
    "slider_slot",
    "Slider lever in the slot, with the black packing behind it",
    "fader_slot",
    dict(w=d_(43.0, "slot, x 20.39 to 63.40"), d=d_(3.0, "slot"), h=est(1.6, "lever from the packing up into the cap", 0.6)),
    look=dict(type="label"),
    dims=dict(
        lever_w=x_(6.0, "lever DNH3368", 1.5),
        lever_t=x_(1.2, "lever DNH3368", 0.5),
        packing_below_panel=est(2.6, "soft strip under the moulding", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[45.0, 5.0, 0.4], colour="#070708"),
            dict(box=[6.0, 1.2, 8.0], at=[0, 0, 0.4], colour="#8a8c90", metal=True),
        ],
        c="drw",
        src="PAN1",
        tol=1.0,
        base="face of the packing below the slot",
    ),
    material="black foam strip with a slit, metal lever",
    colour="#070708",
    finish="matt black",
    maker_part="DEC3355 (Fader Packing), DNH3368 (Lever)",
    refs=[
        ("PAN1", "No. 12 and 20, with holder, slider, spring and guide shafts"),
        ("RSLIDE", "real unit: slot"),
        ("BIG", "slot"),
    ],
    build=["Black strip behind the slot, thin lever that goes up into the cap."],
    unknown=["true size of the lever"],
)
P.part(
    "led_automation",
    "AUTOMATION ON lamp",
    "led",
    dict(dia=x_(2.45, "lens", 0.2), h=t_(0.15, "slightly domed, about level with the panel", 0.15)),
    look=dict(type="lamp", light="#f44545", cap_color="#f44545"),
    dims=dict(opening_dia=d_(3.15, "hole in the panel")),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -2.4], [1.225, -2.4], [1.225, -0.05], [1.0, 0.06], [0.6, 0.13], [0, 0.15]], colour="#f44545", glow=1.0)
        ],
        c="photo",
        src="BIG",
        tol=0.1,
        base="the panel",
    ),
    material="clear plastic light guide",
    colour="#d9d9d9",
    finish="clear, red when lit",
    light=dict(colour="#f44545", where="lens"),
    maker_part="DNK4532 (Lens)",
    refs=[("BIG", "plan, lit"), ("PAN2", "on its own, No. 2"), ("RCAP", "real unit")],
    build=["Small dome in a hole dia 3.15."],
    unknown=[],
)

# ---------------------------------------------------------------- 8. REAR. Own axes of a piece on the rear: x to the right as seen from behind, y down, height out of the wall
lx = lambda x, xc: round(-(x - xc), 3)
ly = lambda h, hc: round(-(h - hc), 3)
ID_ = lambda v, why, tol=0.8: est(v, why, tol)  # depth behind the wall
DZ = dict(flange=-2.2, ring=-0.3, face=-1.2)
pins = [(-3.49, 0.0, 28), (-2.45, 2.39, 60), (0.0, 3.46, 90), (2.45, 2.39, 120), (3.49, 0.0, 152)]
slots = [
    dict(
        box=[3.0, 0.81, 3.0],
        at=[round(x * 0.96, 3), round(y * 0.96, 3), DZ["face"] - 2.0],
        turn=round(-a if a != 90 else 90, 1),
        cut=True,
    )
    for x, y, a in pins
]
P.part(
    "din",
    "5 pin DIN socket",
    "socket",
    dict(
        dia=r_(15.3, "outer ring", 0.2), protrude=ID_(0.05, "the socket lies in a recess and does not stand out of the wall", 0.3)
    ),
    look=dict(type="socket", style="din"),
    dims=dict(
        ring_inner=r_(11.9, "face inside the ring"),
        key_w=r_(2.7, "key notch at the top"),
        pin_circle=q_(6.9, "circle through the five holes", 0.2),
        slot_w=q_(0.81, "slot of each contact"),
        slot_len=q_(3.02, "slot of each contact"),
        recess_depth=ID_(2.2, "floor of the recess with the two screws, behind the wall"),
        ring_depth=ID_(0.3, "front of the ring behind the face of the wall"),
        face_depth=ID_(1.2, "dark face with the contacts, behind the face of the wall"),
    ),
    standard="din-5-180",
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[19.4, 1.0], at=[0, 0, DZ["flange"] - 1.0], colour="#151516"),
            dict(box=[30.8, 8.4, 1.0], r=4.19, at=[0, 0, DZ["flange"] - 1.0], colour="#151516"),
            dict(cyl=[11.95, 2.0], at=[0, 0, DZ["face"] - 2.0], colour="#323234"),
        ]
        + [dict(cyl=[1.73, 3], at=[round(x * 0.96, 3), round(y * 0.96, 3), DZ["face"] - 2.0], cut=True) for x, y, _ in pins]
        + slots
        + [
            dict(box=[2.7, 3.2, 3], at=[0, -5.3, DZ["face"] - 1.6], cut=True),
            dict(
                rz=[
                    [5.95, DZ["flange"]],
                    [7.65, DZ["flange"]],
                    [7.65, DZ["ring"] - 0.2],
                    [7.45, DZ["ring"]],
                    [6.15, DZ["ring"]],
                    [5.95, DZ["ring"] - 0.2],
                    [5.95, DZ["flange"]],
                ],
                colour="#101011",
            ),
        ],
        c="photo",
        src="REAR+REARD",
        tol=0.2,
        base="the rear wall",
    ),
    material="moulded plastic, metal contacts inside",
    colour="#1a1a1b",
    finish="satin black ring, the face a shade greyer",
    refs=[
        ("REAR", "all five"),
        ("RREARL", "real unit: three MIDI sockets"),
        ("RREARR", "real unit: two DIN SYNC sockets"),
        ("REARD", "line drawing"),
    ],
    build=[
        "Black flange in a recess of the wall, round with two ears for the screws.",
        "Ring round a dark face with five slotted holes on the lower half of a circle, key notch at the top.",
    ],
    unknown=["depth of the recess, the ring and the face, only estimated"],
)
P.part(
    "jack35",
    "3.5 mm mini jack",
    "socket",
    dict(dia=r_(7.0, "nose in its 8.0 hole", 0.1), protrude=ID_(0.05, "about level with the wall", 0.4)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(
        bore=q_(3.6, "bore"),
        ring_dia=q_(6.0, "inner circle of the drawing, where the cone begins"),
        hole_dia=q_(8.0, "hole in the wall"),
    ),
    standard="jack-3.5-panel",
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[1.8, -4.0], [3.5, -4.0], [3.5, -0.45], [3.2, -0.15], [2.9, -0.15], [1.8, -1.15], [1.8, -4.0]]),
            dict(cyl=[3.7, 0.2], at=[0, 0, -4.0], colour="#050505"),
        ],
        c="photo",
        src="REAR+REARD",
        tol=0.2,
        base="the rear wall",
    ),
    material="moulded plastic, metal springs inside",
    colour="#1c1c1e",
    finish="satin black, a bright glint in the cone",
    refs=[("REAR", "all six"), ("DREAR", "real unit from close up"), ("RREARR", "real unit"), ("REARD", "line drawing")],
    build=["Black round nose in a hole of 8.0, cone down to the 3.6 bore."],
    unknown=["how far the nose lies behind the wall"],
)
UB = [[-4.8, 4.37], [-4.8, -2.25], [-2.7, -4.37], [2.7, -4.37], [4.8, -2.25], [4.8, 4.37]]
UBI = [[-4.35, 3.95], [-4.35, -2.05], [-2.52, -3.95], [2.52, -3.95], [4.35, -2.05], [4.35, 3.95]]
P.part(
    "usb_b",
    "USB socket type B",
    "socket",
    dict(
        w=r_(9.6, "metal shell, x 289.1 to 298.7"),
        hgt=r_(8.75, "metal shell, h 22.75 to 31.5"),
        protrude=ID_(0.05, "set back in its recess", 0.4),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        tongue_w=q_(5.62, "contact block"),
        tongue_h=q_(3.17, "contact block"),
        shell_depth=ID_(1.0, "front edge of the shell behind the wall"),
    ),
    standard="usb-b-receptacle",
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=UB, holes=[UBI], h=2.5, at=[0, 0, -3.5], colour="#7f828a", metal=True),
            dict(xy=UB, h=0.1, at=[0, 0, -3.6], colour="#050505"),
            dict(box=[5.62, 3.17, 1.6], r=0.2, at=[0, -0.14, -3.5], colour="#2c2c2e"),
        ]
        + [dict(box=[1.1, 0.5, 0.02], at=[x, y - 0.14, -1.9], colour="#8a8a7a") for x in (-1.35, 1.35) for y in (-0.6, 0.6)],
        c="photo",
        src="REAR+REARD",
        tol=0.2,
        base="the rear wall",
    ),
    material="nickel plated steel shell, black insert",
    colour="#7f828a",
    finish="dark bright metal edge round a black opening",
    refs=[("REAR", "plan"), ("RREARL", "real unit"), ("REARD", "line drawing"), ("AREARA", "used unit")],
    build=["Shell with cut upper corners, black inside, contact block with four contacts."],
    unknown=["how far the shell is set back"],
)
P.part(
    "dc_in",
    "DC input socket",
    "socket",
    dict(
        w=r_(7.7, "face, x 330.6 to 338.3", 0.1),
        hgt=r_(8.0, "face, h 23.0 to 31.0", 0.1),
        protrude=ID_(0.05, "set back in its recess", 0.4),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=q_(4.4, "hole"),
        pin_dia=r_(1.5, "pin", 0.2),
        hole_above_middle=q_(1.06, "hole against the middle of the face"),
        face_depth=ID_(0.8, "face behind the wall"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[7.7, 8.0, 3.0], r=0.3, at=[0, 0, -3.8]),
            dict(cyl=[4.4, 4], at=[0, -1.06, -3.5], cut=True),
            dict(cyl=[1.5, 2.2], at=[0, -1.06, -3.5], colour="#d8d2c4", metal=True),
        ],
        c="photo",
        src="REAR+REARD",
        tol=0.2,
        base="the rear wall",
    ),
    material="moulded plastic block with a metal pin",
    colour="#303031",
    finish="matt black",
    refs=[("REAR", "plan"), ("RREARL", "real unit"), ("REARD", "line drawing"), ("AREARA", "used unit")],
    build=["Black block in the lower half of the recess, round hole with a pin."],
    unknown=["size of the plug (not stated)", "how far the face is set back"],
)
P.part(
    "power",
    "Power button",
    "switch",
    dict(
        dia=r_(8.4, "at the foot", 0.1),
        protrude=d_(1.58, "face behind the rear wall, in the maker's picture"),
        h=d_(1.58, "face behind the rear wall"),
    ),
    look=dict(type="switch", style="push", cap_color="#2c2c2c"),
    dims=dict(face_dia=q_(7.1, "flat face"), hole_dia=q_(9.4, "hole"), bevel_dia=q_(11.8, "bevel round the hole")),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -4.0], [4.2, -4.0], [4.2, 0.95], [4.08, 1.32], [3.85, 1.50], [3.55, 1.58], [0, 1.58]])],
        c="photo",
        src="REAR+TOPD+REARD",
        tol=0.1,
        base="the rear wall",
    ),
    material="moulded plastic",
    colour="#2c2c2c",
    finish="satin black",
    motion=dict(
        kind="press",
        axis="out of the wall",
        travel_mm=est(3.0, "push switch that stays in when on; the manual says press to release it", 1.5),
    ),
    maker_part="DNK6607 (Knob)",
    refs=[
        ("REAR", "plan"),
        ("BIG", "how far it stands out"),
        ("RREARL", "real unit"),
        ("EXT", "on its own, No. 7"),
        ("MREAR", "how it works"),
    ],
    build=["Round button with a rounded edge in a bevelled hole."],
    unknown=["position of the button when it is pressed in"],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(w=q_(3.1, "x 10.84 to 13.94"), hgt=q_(7.1, "h 23.01 to 30.11"), protrude=est(0.02, "an opening in the wall", 0.02)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=q_(1.0, "corners")),
    standard="kensington-slot",
    profile=dict(
        kind="solids",
        solids=[dict(box=[3.1, 7.1, 0.2], r=1.0, at=[0, 0, -3.0], colour="#020202")],
        c="drw",
        src="REARD",
        tol=0.1,
        base="the rear wall",
    ),
    material="opening in the case, a steel plate behind it (stay DNF2044)",
    colour="#020202",
    finish="black hole",
    refs=[("REARD", "outline"), ("REAR", "render"), ("RREARR", "real unit"), ("AREARB", "used unit")],
    build=["Cut through the wall."],
)
HX, HH = 354.5, 28.5  # middle of the hook: x and h
hk = lambda h: ly(h, HH)
FR = [
    [lx(x, HX), hk(h)]
    for x, h in ((345.35, 28.4), (345.35, 35.0), (350.2, 39.85), (359.3, 39.85), (363.65, 35.4), (363.65, 28.4))
]
WI = [[lx(x, HX), hk(h)] for x, h in ((349.4, 30.0), (349.4, 34.2), (351.8, 36.9), (357.2, 36.9), (359.4, 34.4), (359.4, 30.0))]
ARM = [[hk(17.36), 0], [hk(17.36), 4.87], [hk(17.55), 5.34], [hk(23.2), 9.18], [hk(23.79), 9.29], [hk(29.0), 9.27], [hk(29.0), 0]]
FING = [
    [hk(36.89), 6.4],
    [hk(36.89), 6.24],
    [hk(34.85), 3.25],
    [hk(34.25), 3.21],
    [hk(33.94), 3.41],
    [hk(33.90), 6.11],
    [hk(33.90), 6.4],
]
CATCH = [
    [hk(29.4), 0],
    [hk(29.4), 1.4],
    [hk(29.84), 1.4],
    [hk(31.43), 0.69],
    [hk(33.23), 0.67],
    [hk(33.81), 0.93],
    [hk(33.90), 1.84],
    [hk(34.10), 2.20],
    [hk(34.85), 2.20],
    [hk(35.81), 1.22],
    [hk(35.80), 0],
]
P.part(
    "hook",
    "Cable hook",
    "other",
    dict(
        w=r_(18.3, "x 345.35 to 363.65"),
        hgt=r_(22.65, "h 17.2 to 39.85"),
        h=e_(9.27, "rear wall to its outer face; the 223.9 mm depth of the manual counts it"),
    ),
    look=dict(type="other"),
    dims=dict(
        frame_t=e_(3.0, "frame, 6.2 to 9.3 behind the wall"),
        window=dict(x0=r_(349.4, "window"), x1=r_(359.4, "window"), h0=r_(30.0, "window"), h1=r_(36.9, "window")),
        shelf_t=e_(1.44, "shelf, h 28.4 to 29.84"),
        arm_t=r_(1.4, "both side arms"),
        plate_t=est(1.8, "screw plate on the wall; the same hook as on the AS-1", 0.6),
        finger_gap=e_(3.2, "between the two fingers and the wall"),
        catch_h=e_(2.2, "rounded catch on the wall in the middle"),
        catch_w=r_(4.1, "x 352.4 to 356.5"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=FR, holes=[WI], h=3.05, at=[0, 0, 6.22]),
            dict(box=[18.3, 1.44, 9.2], at=[0, hk(29.12), 0]),
            dict(pts=ARM, d=1.35, turn=90, at=[lx(346.03, HX), 0, 0]),
            dict(pts=ARM, d=1.45, turn=90, at=[lx(362.92, HX), 0, 0]),
            dict(box=[15.6, 11.2, 1.8], at=[0, hk(22.95), 0]),
            dict(pts=FING, d=3.9, turn=90, at=[lx(347.45, HX), 0, 0]),
            dict(pts=FING, d=4.0, turn=90, at=[lx(361.4, HX), 0, 0]),
            dict(pts=CATCH, d=4.1, turn=90, at=[lx(354.45, HX), 0, 0]),
        ],
        c="photo",
        src="REAR+END+BIG",
        tol=0.15,
        base="the rear wall",
    ),
    material="moulded plastic",
    colour="#2a2a2b",
    finish="fine matt grain",
    maker_part="DNK6679 (Hook), the same as on the TORAIZ AS-1",
    detail=[
        "The cord of the adaptor is pushed down between the frame and the wall, behind the two fingers, and goes round the catch in the middle."
    ],
    refs=[
        ("REAR", "plan"),
        ("END", "side view"),
        ("HOOKD", "drawing with the cord"),
        ("MHOOK", "how it is used"),
        ("RREARL", "real unit"),
        ("AREARA", "used unit with the cord in it"),
        ("EXT", "on its own, No. 8"),
    ],
    build=[
        "Frame with cut upper corners and a window, 6.2 mm off the wall.",
        "Shelf and two arms that carry it, screw plate between the arms.",
        "Two fingers on the back of the frame, a round catch on the wall in the middle.",
    ],
    unknown=["thickness of the screw plate"],
)
P.part(
    "adaptor",
    "Mains adaptor (supplied, loose)",
    "other",
    dict(
        w=photo(50, "RBOX", "against the width of the unit in the same picture", 8),
        d=photo(72, "RBOX", "against the depth of the unit in the same picture", 8),
        h=photo(28, "RBOX", "narrow side, against the width of the unit", 8),
    ),
    look=dict(type="other"),
    dims=dict(output=pub(5, "SPEC", "volts, 2 A"), input=pub(240, "SPEC", "100 to 240 V, 0.4 A")),
    profile=dict(
        kind="solids",
        solids=[dict(box=[50, 72, 28], r=4, bevel=1.5), dict(box=[9.5, 0.3, 6.5], at=[0, 36, 11], colour="#050505")],
        c="photo",
        src="RBOX",
        tol=8,
        base="its underside",
    ),
    material="moulded plastic",
    colour="#1c1c1d",
    finish="satin black",
    maker_part="DWR1573 or DWR1579 (USA), DWR1570 or DWR1580 (Europe and others)",
    refs=[
        ("RBOX", "adaptor, its cord and the mains cord"),
        ("PACK", "in the box, No. 2"),
        ("PACKL", "part numbers for each country"),
    ],
    detail=[
        "Mains inlet for a two pole figure 8 cord (ADG1154 or XDG3052) on one narrow end, thin cord to a straight barrel plug on the other."
    ],
    build=["Rounded box with a seam; left off in the normal view."],
    unknown=["exact size", "length of the cord", "size of the plug"],
)


# ---------------------------------------------------------------- 9. PLACES, pieces of the case
def rear_spot(h, out=0.0):
    """plan y and height of a point on the leaning rear wall, out mm outside it"""
    return round(RY(h) - out * C4, 3), round(RZ(h) + out * S4, 3)


P.place("case", "case", XM, YM, 0)
P.place("top_cover", "top_cover", XM, round((Ym0 + Ym1) / 2, 3), H - TH, parent="case")
P.place("top_cover_rear", "top_cover_rear", XM, round((Yr0 + Yr1) / 2, 3), H - TH, parent="case")
P.place("bottom_plate", "bottom_plate", PXM, BYM, Z0B, parent="case")
for n, x, y in FEET:
    P.place(
        "foot",
        f"foot_{n}",
        r_(x, "sole in the rear render; the exploded view gives the same spacing", 0.3),
        e_(y, "sole in the end render", 0.1),
        0,
        parent="bottom_plate",
    )
P.place(
    "round_sheet",
    "round_sheet",
    b_(187.6, "photo from below, exploded view 187.6", 0.5),
    b_(101.6, "photo from below", 0.5),
    1.25,
    parent="bottom_plate",
)
DOWN = (0, -S4, -C4)  # the bottom screws stand square to the panel, heads down
for n, *_, x, y, z in SH:
    P.place(
        "screw_bottom_long" if n == "middle" else "screw_bottom",
        f"screw_bottom_{n}",
        x_(x, "screw axis in the exploded view", 1.0),
        x_(y, "screw axis in the exploded view", 1.0),
        z,
        axis=DOWN,
        parent="bottom_plate",
        note="depth of the head in its hole is estimated",
    )
for n, x, h, out in (
    ("rear_1", 155.95, 26.1, -1.6),
    ("rear_2", 173.45, 26.1, -1.6),
    ("rear_3", 15.4, 39.25, -1.6),
    ("rear_dc", 334.45, 37.1, -1.7),
):
    y, z = rear_spot(h, out)
    P.place("screw_rear", f"screw_{n}", r_(x, "middle of the head"), y, r_(z, "middle of the head"), axis=OUT, parent="case")
for n, x in DINX.items():
    for side, dx in (("a", -11.2), ("b", 11.2)):
        y, z = rear_spot(31.558, -2.2)
        P.place(
            "screw_din",
            f"screw_{n}_{side}",
            q_(round(x + dx, 3), "circle of the head"),
            y,
            q_(z, "circle of the head"),
            axis=OUT,
            parent=f"rear.{n}",
        )
y, z = rear_spot(35.3, -2.0)
P.place("screw_usb", "screw_usb", r_(293.85, "middle of the head"), y, r_(z, "middle of the head"), axis=OUT, parent="case")
y, z = rear_spot(HH, 0.0)
P.place(
    "hook", "rear.hook", r_(HX, "middle of the frame"), y, r_(z, "middle between lower and upper edge"), axis=OUT, parent="case"
)
y, z = rear_spot(21.3, 1.8)
P.place("screw_hook", "screw_hook", r_(354.4, "middle of the head"), y, r_(z, "middle of the head"), axis=OUT, parent="rear.hook")
P.place("strip", "strip", d_(SX, "middle of the outline"), d_(Y(SYD), "middle of the outline"), -1.05, on_top=True, parent="case")
P.place(
    "well",
    "transport.well",
    d_(78.999, "middle of the cut-out"),
    d_(Y(40.955), "middle of the cut-out"),
    -2.6,
    on_top=True,
    parent="case",
)
P.place(
    "arrow_bridge",
    "page.arrow_bridge",
    d_(276.70, "between the two openings"),
    d_(Y(64.87), "middle"),
    -2.6,
    on_top=True,
    parent="top_cover",
)
P.place(
    "slider_slot",
    "groove.bend.slot",
    d_(41.894, "middle of the slot"),
    d_(Y(163.22), "middle of the slot"),
    -3.0,
    on_top=True,
    parent="top_cover",
)
P.place("adaptor", "adaptor", -60, 60, 0, shown=False, note="supplied loose; stands beside the unit")

# ---------------------------------------------------------------- 10. PLACES, controls on the top. s = way along the panel from the rear wall, yd = s + 10
at = lambda x, s: (
    d_(x, "middle of the drawn outline; the straight render agrees within 0.05 mm"),
    d_(Y(s + 10), "middle of the drawn outline, turned into plan"),
)
KNOBS = [
    (
        "speed_mod.shape",
        "knob_plain",
        27.403,
        67.870,
        "Speed Modulation: shape of the wave",
        "SHAPE",
        None,
        "SPEED MODULATION",
        "top b",
    ),
    (
        "speed_mod.mod_length",
        "knob_plain",
        56.403,
        67.870,
        "Speed Modulation: length",
        "MOD LENGTH",
        None,
        "SPEED MODULATION",
        "top c",
    ),
    ("speed_mod.depth", "knob_depth", 85.398, 67.870, "Speed Modulation: depth", "DEPTH", None, "SPEED MODULATION", "top d"),
    (
        "melodic.scale",
        "knob_plain",
        124.605,
        67.870,
        "Melodic Control: scale, with SHIFT key",
        "SCALE",
        "KEY",
        "MELODIC CONTROL",
        "top e",
    ),
    ("groove.swing", "knob_plain", 41.902, 113.522, "Groove Control: swing", "SWING", None, "GROOVE CONTROL", "top g"),
    ("system.select", "knob_select", 186.956, 30.870, "Rotary selector, turn and press", None, None, None, "top 8"),
    ("step.pitch", "knob_plain", 351.660, 60.120, "Pitch of a step / CC 1", "PITCH / CC 1", None, None, "top O"),
    ("step.gate", "knob_plain", 351.660, 89.121, "Gate length of a step / CC 2", "GATE / CC 2", None, None, "top P"),
    ("step.velocity", "knob_plain", 351.660, 118.122, "Velocity of a step / CC 3", "VELOCITY / CC 3", None, None, "top Q"),
    ("step.count", "knob_plain", 351.660, 147.122, "Count of a step / CC 4", "COUNT / CC 4", None, None, "top R"),
    (
        "step.divide",
        "knob_plain",
        351.660,
        176.123,
        "Divide a step / CC 5, with SHIFT step shift",
        "DIVIDE / CC 5",
        "STEP SHIFT",
        None,
        "top S",
    ),
]
for i, part, x, s, name, lab, sub, grp, ref in KNOBS:
    kw = {k: v for k, v in (("label", lab), ("sublabel", sub), ("group_label", grp)) if v}
    if part == "knob_depth":
        kw["scale"] = dict(end_dashes=[210, 150], top_tick=True, r0_mm=7.4, r1_mm=10.4, range_deg=300)
    P.put(part, i, at(x, s), i.split(".")[0], name, manual_ref=ref, **kw)
    P.place("knob_disc", i + ".disc", x, Y(s + 10), 17.24, on_top=True, parent=i)
    P.place("shaft", i + ".shaft", x, Y(s + 10), 0.0, on_top=True, parent="strip" if i == "system.select" else "top_cover")
SETT = "SETTING"
KEYS = [  # id, part, x, s, name, word on the key, sign on the key, word in the white box (with SHIFT), heading, manual
    ("transport.shift", "key_dark", 27.398, 30.870, "SHIFT: second functions while held", "SHIFT", None, None, None, "top 1"),
    ("transport.record", "key_red", 57.998, 30.970, "Record", None, "record", "UNDO", None, "top 2"),
    ("transport.stop", "key_dark", 78.999, 30.970, "Stop", None, "stop", None, None, "top 3"),
    ("transport.play", "key_green", 99.999, 30.970, "Play / pause, with SHIFT restart", None, "play", "RESTART", None, "top 4"),
    ("transport.tap", "key_tap", 128.4, 30.870, "Tap tempo, with SHIFT quantize", "TAP", None, "QUANTIZE", None, "top 5"),
    ("system.global", "key_dark", 155.400, 23.020, "Global menu", "GLOBAL", None, None, None, "top 6"),
    ("system.back", "key_back", 155.401, 38.619, "Back, one step up in the menu", None, None, None, None, "top 7"),
    ("system.time_warp", "key_white", 320.405, 30.870, "Time warp on / off", "TIME WARP", None, None, None, "top a"),
    (
        "melodic.arp",
        "key_orange",
        147.4,
        67.870,
        "Arpeggiator, with SHIFT its settings",
        "ARP",
        None,
        SETT,
        "MELODIC CONTROL",
        "top f",
    ),
    (
        "direction.reverse",
        "key_lime",
        85.399,
        102.871,
        "Running direction: reverse",
        "REV",
        None,
        None,
        "RUNNING DIRECTION",
        "top j",
    ),
    (
        "direction.right",
        "key_orange",
        109.4,
        102.872,
        "Running direction: right",
        None,
        "arrow_right",
        "FLIP",
        "RUNNING DIRECTION",
        "top k",
    ),
    (
        "direction.down",
        "key_orange",
        128.4,
        102.872,
        "Running direction: down",
        None,
        "arrow_down",
        "FLIP",
        "RUNNING DIRECTION",
        "top l",
    ),
    (
        "direction.zigzag",
        "key_orange",
        147.4,
        102.872,
        "Running direction: zigzag",
        None,
        "zigzag arrow",
        "FLIP",
        "RUNNING DIRECTION",
        "top m",
    ),
    (
        "direction.switch_back",
        "key_lime",
        85.399,
        124.372,
        "Running direction: switch back",
        "SWITCH BACK",
        None,
        None,
        "RUNNING DIRECTION",
        "top n",
    ),
    (
        "direction.clockwise",
        "key_orange",
        109.4,
        124.372,
        "Running direction: clockwise",
        None,
        "clockwise arrow",
        "FLIP",
        "RUNNING DIRECTION",
        "top o",
    ),
    (
        "direction.counterclockwise",
        "key_orange",
        128.4,
        124.372,
        "Running direction: counterclockwise",
        None,
        "counterclockwise arrow",
        "FLIP",
        "RUNNING DIRECTION",
        "top p",
    ),
    (
        "direction.skip_back",
        "key_orange",
        147.4,
        124.372,
        "Running direction: skip back",
        None,
        "skip back arrow",
        "FLIP",
        "RUNNING DIRECTION",
        "top q",
    ),
    (
        "speed.half",
        "key_red",
        109.4,
        153.373,
        "Half speed, with SHIFT nudge back",
        "1/2X",
        None,
        "NUDGE \u2212",
        "SPEED CONTROL",
        "top r",
    ),
    ("speed.gate_hold", "key_red", 128.4, 153.373, "Gate hold", "GATE HOLD", None, None, "SPEED CONTROL", "top s"),
    (
        "speed.double",
        "key_red",
        147.4,
        153.373,
        "Double speed, with SHIFT nudge forward",
        "2X",
        None,
        "NUDGE +",
        "SPEED CONTROL",
        "top t",
    ),
]
KEYS += [
    (f"rhythm.{n}", "key_red", x, 183.873, name, w, None, "HOLD", "RHYTHMIC CONTROL", "top u")
    for n, x, name, w in (
        ("quarter", 25.397, "Rhythm 1/4", "1/4"),
        ("eighth", 44.397, "Rhythm 1/8", "1/8"),
        ("sixteenth", 63.399, "Rhythm 1/16", "1/16"),
        ("thirtysecond", 82.398, "Rhythm 1/32", "1/32"),
        ("triplet", 104.899, "Rhythm: triplet", "TRIPLET"),
        ("dotted", 123.900, "Rhythm: dotted", "DOTTED"),
    )
]
KEYS += [
    ("rhythm.trig_prob", "key_trig", 147.4, 183.873, "Trigger probability", "TRIG PROB", None, SETT, "RHYTHMIC CONTROL", "top v")
]
KEYS += [
    (f"mode.{n}", "key_mode", 178.951, s, name, w, None, sub, None, ref)
    for n, s, name, w, sub, ref in (
        ("track", 54.870, "Pads choose a track, with SHIFT its settings", "TRACK", SETT, "top w"),
        ("track_mute", 68.972, "Pads mute tracks", "TRK MUTE", None, "top x"),
        ("pattern", 83.071, "Pads choose a pattern, with SHIFT a pattern set", "PATTERN", "PATTERN SET", "top y"),
        ("scale", 102.201, "Pads play a scale, with SHIFT chords", "SCALE", "CHORD", "top z"),
        ("transpose", 116.297, "Pads transpose", "TRANSPOSE", None, "top A"),
        ("trigger", 135.425, "Pads set triggers, with SHIFT CC", "TRIGGER", "CC", "top B"),
        ("tie", 149.523, "Pads tie steps, with SHIFT CV slide", "TIE", "CV SLIDE", "top C"),
        ("active", 163.623, "Pads switch steps on, with SHIFT random triggers", "ACTIVE", "TRIG RANDOM", "top D"),
    )
]
KEYS += [
    ("page.copy", "key_wide", 211.952, 54.870, "Copy; COPY and PASTE together delete", "COPY", None, "DELETE", None, "top E"),
    ("page.paste", "key_wide", 237.852, 54.870, "Paste; COPY and PASTE together delete", "PASTE", None, "DELETE", None, "top F"),
    (
        "page.left",
        "key_arrow",
        263.753,
        54.870,
        "Page to the left, with SHIFT shorter",
        None,
        "arrow_left",
        "PAGE LENGTH \u2212",
        None,
        "top G",
    ),
    (
        "page.right",
        "key_arrow",
        289.654,
        54.870,
        "Page to the right, with SHIFT longer",
        None,
        "arrow_right",
        "PAGE LENGTH +",
        None,
        "top H",
    ),
]
KEYS += [
    (
        f"harmonizer.chord_{i + 1}",
        "key_red",
        x,
        183.873,
        f"Harmonizer {i + 1}: turns a note into a chord while held",
        str(i + 1),
        None,
        SETT,
        "HARMONIZER",
        "top J",
    )
    for i, x in enumerate((203.302, 222.303, 241.302, 260.303, 279.304, 298.304))
]
KEYS += [
    (
        "interpolation.pitch",
        "key_dark",
        320.405,
        60.121,
        "Interpolation of the pitch, with SHIFT random",
        "PITCH",
        None,
        "RANDOM",
        "INTER POLATION",
        "top K",
    ),
    (
        "interpolation.gate",
        "key_dark",
        320.405,
        89.121,
        "Interpolation of the gate length, with SHIFT random",
        "GATE",
        None,
        "RANDOM",
        "INTER POLATION",
        "top L",
    ),
    (
        "interpolation.velocity",
        "key_dark",
        320.405,
        118.122,
        "Interpolation of the velocity, with SHIFT random",
        "VELOCITY",
        None,
        "RANDOM",
        "INTER POLATION",
        "top M",
    ),
    (
        "interpolation.fixed_length",
        "key_dark",
        320.405,
        161.623,
        "Fixed length of a pattern",
        "FIXED LENGTH",
        None,
        SETT,
        None,
        "top N",
    ),
]
LETTER = dict(
    GLOBAL="#f6974a",
    TRIGGER="#f6974a",
    TIE="#f6974a",
    ACTIVE="#f6974a",
    PITCH="#f6974a",
    GATE="#f6974a",
    VELOCITY="#f6974a",
    FIXED="#f6974a",
    TRACK="#f4f6f6",
    TRKMUTE="#e8f700",
    PATTERN="#e8f700",
    SCALE="#ef2424",
    TRANSPOSE="#ef2424",
)
MODEL = dict(track="#f4f6f6", track_mute="#e8f700", pattern="#e8f700", scale="#ef2424", transpose="#ef2424")
for i, part, x, s, name, word, sign, box, grp, ref in KEYS:
    kw = {
        k: v for k, v in (("cap_text", word), ("cap_icon", sign), ("label", word), ("sublabel", box), ("group_label", grp)) if v
    }
    if part in ("key_dark", "key_mode"):
        kw["light"] = "#f4f6f6" if i in ("transport.shift", "transport.stop") else MODEL.get(i.split(".")[1], "#f6974a")
    P.put(part, i, at(x, s), i.split(".")[0], name, manual_ref=ref, **kw)
RINGS = {**{n: "#f69c55" for n in (1, 3, 4, 5, 7, 10, 12, 13, 14, 16)}, **{n: "#f874f5" for n in (2, 6, 8, 9, 15)}, 11: "#dfdfe0"}
for n in range(1, 17):
    x, s = (211.952, 237.851, 263.753, 289.653)[(n - 1) % 4], (79.371, 105.271, 131.173, 157.073)[(n - 1) // 4]
    P.put("pad", f"pads.pad_{n}", at(x, s), "pads", f"Pad {n}", label=str(n), light=RINGS[n], manual_ref="top I")
for n, x, what in (("left", 229.552, "left"), ("right", 272.054, "right")):
    P.put(
        "display",
        f"system.display_{n}",
        (d_(x, "middle of the window"), d_(Y(40.869), "middle of the window")),
        "system",
        f"OLED display, {what}",
        z_base=round(float(H) - 2.74, 2),
        manual_ref="top 9",
    )
P.put(
    "slider_cap",
    "groove.bend",
    (d_(41.894, "middle of the slot, where the spring holds the cap"), d_(Y(163.22), "middle of the slot")),
    "groove",
    "GROOVE BEND slider, slow to fast, springs back",
    type="crossfader",
    label="GROOVE BEND",
    group_label="GROOVE CONTROL",
    slot=dict(x0=20.394, x1=63.395, y=Y(163.22), w=3.0),
    end_words=["SLOW", "FAST"],
    manual_ref="top h",
)
P.put(
    "led_automation",
    "groove.automation_on",
    at(74.399, 157.723),
    "groove",
    "AUTOMATION ON lamp",
    label="AUTOMATION ON",
    manual_ref="top i",
)

# ---------------------------------------------------------------- 11. PLACES, rear
REARK = [
    ("din", "rear.sync_in", DINX["sync_in"], 31.558, "DIN SYNC in / out 2", "IN/OUT 2", "DIN SYNC", "rear f"),
    ("din", "rear.sync_out", DINX["sync_out"], 31.558, "DIN SYNC out 1", "OUT 1", "DIN SYNC", "rear e"),
    ("jack35", "rear.clock_in", JACKX["clock_in"], 28.057, "Clock in, 3.5 mm stereo", "IN", "CLOCK", "rear d"),
    ("jack35", "rear.clock_out", JACKX["clock_out"], 28.057, "Clock out, 3.5 mm stereo", "OUT", "CLOCK", "rear c"),
    ("jack35", "rear.gate2", JACKX["gate2"], 28.057, "Gate out 2, 3.5 mm mono", "GATE 2", "CV/GATE OUT", "rear b"),
    ("jack35", "rear.cv2", JACKX["cv2"], 28.057, "CV out 2, 3.5 mm mono", "CV 2", "CV/GATE OUT", "rear a"),
    ("jack35", "rear.gate1", JACKX["gate1"], 28.057, "Gate out 1, 3.5 mm mono", "GATE 1", "CV/GATE OUT", "rear 9"),
    ("jack35", "rear.cv1", JACKX["cv1"], 28.057, "CV out 1, 3.5 mm mono", "CV 1", "CV/GATE OUT", "rear 8"),
    ("din", "rear.midi_in", DINX["midi_in"], 31.558, "MIDI in", "IN", "MIDI", "rear 7"),
    ("din", "rear.midi_out", DINX["midi_out"], 31.558, "MIDI out 1", "OUT 1", "MIDI", "rear 6"),
    ("din", "rear.midi_thru", DINX["midi_thru"], 31.558, "MIDI thru / out 2", "THRU/OUT 2", "MIDI", "rear 5"),
    ("usb_b", "rear.usb", 293.90, 27.12, "USB to a computer", "USB", None, "rear 4"),
    ("power", "rear.power", 314.40, 27.058, "Power on / off", None, None, "rear 3"),
    ("dc_in", "rear.dc_in", 334.45, 27.00, "DC in, 5 V", "DC IN", None, "rear 2"),
    ("lock_slot", "rear.lock", 12.388, 26.558, "Security lock slot", None, None, "rear g"),
]
for part, i, x, h, name, lab, grp, ref in REARK:
    how = "middle; the drawing and the straight render agree within 0.1 mm"
    P.put(
        part,
        i,
        (q_(x, how, 0.1), q_(RZ(h), how, 0.1)),
        "rear",
        name,
        face="rear",
        face_y=RY(h),
        tilt_deg=-4,
        manual_ref=ref,
        **{k: v for k, v in (("label", lab), ("group_label", grp)) if v},
    )

# ---------------------------------------------------------------- 12. PRINT on the top
WHITE, DARK, STR_N, KEY_N, PAD_N = "#f4f6f6", "#1b1b1c", -1.0, KEYH, 2.0


def Q(b, n=0.0, cut=0.0):
    """a box [x0, yd0, x1, yd1] of the maker's drawing or straight picture -> its place in plan; n = how far above the panel it lies"""
    return [round(b[0] + cut, 3), round(Y(b[1] + cut) + n * S4, 3), round(b[2] - cut, 3), round(Y(b[3] - cut) + n * S4, 3)]


def word(key, text=None, color=WHITE, n=0.0, **kw):
    b = TX[key]["box"]
    q = Q(b, n)
    sh = Shape(
        dict(
            x0=q[0], y0=q[1], x1=q[2], y1=q[3], x=(q[0] + q[2]) / 2, y=(q[1] + q[3]) / 2, w=q[2] - q[0], h=round(b[3] - b[1], 3)
        ),
        "BIG",
        "photo",
        0.05,
        "letters",
    )
    P.text(text or TX[key]["text"], sh, color=color, **(dict(kw, level=n) if n else kw))


def moved(i, box=None):
    """outline of a shape of the drawing (x, yd), moved so that its middle is where the straight picture shows it"""
    f = T[i]
    dx, dy = ((box[0] + box[2] - f["x0"] - f["x1"]) / 2, (box[1] + box[3] - f["y0"] - f["y1"]) / 2) if box else (0, 0)
    return [[p[0] + dx, p[1] + dy] for p in f["pts"]]


def sign(ids, icon, color, box=None, n=0.0, **kw):
    out = [[[round(a, 3), round(Y(b) + n * S4, 3)] for a, b in moved(i, box)] for i in ids]
    xs, ys = [p[0] for o in out for p in o], [p[1] for o in out for p in o]
    P.print(
        "printed_icon",
        [min(xs), min(ys), max(xs), max(ys)],
        "TOPD",
        icon=icon,
        outlines=out,
        color=color,
        **(dict(kw, level=n) if n else kw),
    )


STRIP_KEYS = ("MULTI", "BACK", "UNDO", "RESTART", "QUANTIZE")
P.print(
    "printed_fill",
    Q([311.405, 58.019, 329.405, 139.119]),
    "TOPD",
    color="#383838",
    corner_r=1.0,
    shows="lighter grey field behind the three INTERPOLATION keys",
)
for k, r in RC.items():  # white boxes with dark letters, bars and brackets
    if k.startswith(("BR_", "BAR_", "DASH", "TICK")):
        continue
    n = STR_N if k in STRIP_KEYS else 0.0
    P.print(
        "printed_fill",
        Q(r["box"], n, 0.02),
        "BIG",
        color=WHITE,
        corner_r=0.2,
        shows="white box, its letters are left open",
        **(dict(level=n) if n else {}),
    )
P.print(
    "printed_fill",
    Q([21.397, 39.168, 33.398, 42.569], KEY_N),
    "TOPD",
    color=WHITE,
    corner_r=0.2,
    on="transport.shift",
    level=KEY_N,
    shows="white box on the SHIFT key",
)
for k, r in RC.items():
    b = r["box"]
    if k.startswith("BAR_"):  # outer end round, inner end (toward the heading) square
        o = [[round(a, 3), round(Y(c), 3)] for a, c in moved(r["id"], b)]
        P.print(
            "printed_fill",
            [min(p[0] for p in o), min(p[1] for p in o), max(p[0] for p in o), max(p[1] for p in o)],
            "BIG+TOPD",
            color=WHITE,
            corner_r=0.35,
            outline=o,
            shows="bar beside a heading, 1.0 mm high, the end next to the heading is square",
        )
    elif k.startswith("DASH"):
        P.print(
            "printed_line",
            Q([b[0] + 0.02, b[1] + 0.02, b[2] - 0.02, b[1] + 0.32]),
            "BIG",
            color=WHITE,
            shows="thin line between two names on the rear slope",
        )
    elif k.startswith("BR_"):  # L shaped line 0.3 mm wide: an upright leg at one side, then along the lower side
        q, right = T[r["id"]], k.endswith("_R") or k == "BR_LED"
        dx, dy = (b[0] + b[2] - q["x0"] - q["x1"]) / 2, (b[1] + b[3] - q["y0"] - q["y1"]) / 2
        x0, x1, y0, y1 = q["x0"] + dx, q["x1"] + dx, q["y0"] + dy, q["y1"] + dy
        a, e, m = (x1 - 0.15, x0, -1) if right else (x0 + 0.15, x1, 1)
        rad = 0 if "DEL" in k else 0.35
        bend = [
            [a + m * rad * (1 - math.cos(math.radians(t))), y1 - 0.15 - rad * (1 - math.sin(math.radians(t)))]
            for t in ((0, 22.5, 45, 67.5, 90) if rad else (0,))
        ]
        path = [[round(u, 3), round(Y(v), 3)] for u, v in [[a, y0]] + bend + [[e, y1 - 0.15]]]
        P.print(
            "printed_path",
            [round(x0, 3), Y(y0), round(x1, 3), Y(y1)],
            "BIG+TOPD",
            color=WHITE,
            points=path,
            line_mm=0.3,
            shows="thin bracket that joins keys to the word beside it",
        )
for i in ("F403", "F412"):
    P.print(
        "printed_line",
        Q([T[i]["x0"], T[i]["y0"], T[i]["x1"], T[i]["y1"]]),
        "TOPD",
        color=WHITE,
        shows="thin short line between GATE and CV on the rear slope",
    )
P.print(
    "printed_ticks",
    Q([79.6, 67.98, 91.2, 86.47]),
    "TOPD",
    color=WHITE,
    centre=[85.398, Y(77.870)],
    r0=6.765,
    r1=9.888,
    marks=[[0, 0.484], [150, 0.484], [210, 0.484]],
    shows="three marks round the DEPTH knob: middle and both ends",
)
for k in TX:  # words straight on the paint, on the rear slope and on the back of the clear strip
    if k.startswith(("k_", "p_")) or k in ("TORAIZ", "SQUID", "R_POWER"):
        continue
    word(k, color=DARK if TX[k]["how"] == "d" else WHITE, n=STR_N if k in STRIP_KEYS else 0.0)
b = TX["R_POWER"]["box"]
sign(["F1083"], "power", WHITE, [b[0], b[1] + 0.35, b[2], b[3]])
P.print("printed_line", Q([314.295, 12.92, 314.512, 14.19]), "TOPD", color=WHITE, shows="bar of the power sign on the rear slope")
P.brand(Q(TX["TORAIZ"]["box"], STR_N), "BIG", "series logo on the back of the strip", level=STR_N)
P.brand(Q(TX["SQUID"]["box"], STR_N), "BIG", "model logo on the back of the strip", level=STR_N)
# letters and signs of the keys: open windows in the dark film, so they glow in the colour of the lamp
ON = dict(
    SHIFT="transport.shift",
    TAP="transport.tap",
    GLOBAL="system.global",
    TIME="system.time_warp",
    WARP="system.time_warp",
    TRACK="mode.track",
    COPY="page.copy",
    PASTE="page.paste",
    PITCH="interpolation.pitch",
    ARP="melodic.arp",
    TRKMUTE="mode.track_mute",
    PATTERN="mode.pattern",
    GATE="interpolation.gate",
    REV="direction.reverse",
    SCALE="mode.scale",
    TRANSPOSE="mode.transpose",
    VELOCITY="interpolation.velocity",
    SWITCH="direction.switch_back",
    SWBACK="direction.switch_back",
    TRIGGER="mode.trigger",
    TIE="mode.tie",
    GATE2="speed.gate_hold",
    HOLD="speed.gate_hold",
    HALF="speed.half",
    DOUBLE="speed.double",
    FIXED="interpolation.fixed_length",
    LENGTH="interpolation.fixed_length",
    ACTIVE="mode.active",
    R4="rhythm.quarter",
    R8="rhythm.eighth",
    R16="rhythm.sixteenth",
    R32="rhythm.thirtysecond",
    TRIPLET="rhythm.triplet",
    DOTTED="rhythm.dotted",
    TRIG="rhythm.trig_prob",
    PROB="rhythm.trig_prob",
    **{f"H{i}": f"harmonizer.chord_{i}" for i in range(1, 7)},
)
INK = {
    **LETTER,
    **dict(
        SHIFT=DARK,
        TAP="#fbb07d",
        TIME=LAMPWL,
        WARP=LAMPWL,
        COPY="#e4e4e4",
        PASTE="#e4e4e4",
        ARP=ORANGEL,
        REV=LIMEL,
        SWITCH=LIMEL,
        SWBACK=LIMEL,
        TRIG="#f5a873",
        PROB="#f5a873",
        LENGTH="#f6974a",
    ),
}
for k, i in ON.items():
    word("k_" + k, color=INK.get(k, REDL), n=PAD_N if i in ("transport.tap", "rhythm.trig_prob") else KEY_N, on=i)
b = TX["k_REC"]["box"]
P.print(
    "printed_dots",
    Q(b, KEY_N),
    "BIG",
    color=REDL,
    points=[[round((b[0] + b[2]) / 2, 3), round(Y((b[1] + b[3]) / 2) + KEY_N * S4, 3)]],
    dot_mm=2.9,
    on="transport.record",
    level=KEY_N,
    shows="record dot",
)
P.print(
    "printed_fill",
    Q(TX["k_STOP"]["box"], KEY_N),
    "BIG",
    color=WHITE,
    corner_r=0.02,
    on="transport.stop",
    level=KEY_N,
    shows="stop square 2.7 x 2.7",
)
sign(["F1177"], "play", GREENL, TX["k_PLAY"]["box"], KEY_N, on="transport.play")
sign(["F1395"], "arrow_left", "#e4e4e4", TX["k_LEFT"]["box"], KEY_N, on="page.left")
sign(["F1394"], "arrow_right", "#e4e4e4", TX["k_RIGHT"]["box"], KEY_N, on="page.right")
for i, ids, what in (
    ("right", ["F1451"], "arrow to the right"),
    ("down", ["F1454"], "arrow down"),
    ("zigzag", ["F1464"], "zigzag arrow: right, left, right, ends to the left"),
    ("clockwise", ["F1461"], "clockwise arrow round a square"),
    ("counterclockwise", ["F1467"], "arrow that winds inward in a square"),
    ("skip_back", ["F1458", "F1457"], "arc forward, then arc further forward with a tip up"),
):
    sign(ids, what, ORANGEL, None, KEY_N, on=f"direction.{i}")
for n in range(1, 17):
    word(f"p_{n}", color="#b4b4b5", n=PAD_N, on=f"pads.pad_{n}")
# fine grooves in the moulding
gr = lambda b, shows: P.print(
    "recess",
    Q(b),
    "TOPD",
    depth_mm=est(0.3, "fine engraved line, its depth is not visible in any picture", 0.2),
    corner_r=0.02,
    color="#040404",
    shows=shows,
)
gr([161.730, 59.870, 162.431, 202.374], "long groove between the left and the right half of the panel, 0.7 wide")
gr([96.099, 112.522, 96.800, 134.721], "groove that joins REV and SWITCH BACK to the six keys: upright part")
gr([96.099, 112.521, 99.200, 113.221], "groove that joins REV to the keys beside it: arm")
gr([96.099, 134.022, 99.200, 134.721], "groove that joins SWITCH BACK to the keys beside it: arm")
for x0, x1 in ((116.799, 121.0), (135.8, 140.0)):
    gr([x0, 112.521, x1, 113.221], "short groove between two running direction keys, first row")
    gr([x0, 134.022, x1, 134.721], "short groove between two running direction keys, second row")
for x0, x1 in ((33.197, 36.616), (52.191, 55.611), (71.185, 74.604)):
    gr([x0, 193.532, x1, 194.275], "short groove between two rhythm keys")
for y0, y1 in ((69.620, 70.621), (98.621, 99.622), (127.621, 128.623)):
    gr([331.954, y0, 341.955, y1], "groove 1.0 wide from an INTERPOLATION key to its knob")
# own neutral words on the displays, on the glass 2.2 mm below the panel
for w, x0, x1, y0, y1 in (
    ("PROJECT 1", 214.5, 230.0, 36.2, 38.6),
    ("BPM", 214.5, 220.0, 41.8, 44.2),
    ("120.0", 233.6, 244.6, 40.8, 44.2),
    ("TRACK 1", 257.0, 268.8, 36.2, 38.6),
    ("PAGE 1", 277.0, 287.2, 36.2, 38.6),
    ("PATTERN 1", 257.0, 272.8, 41.8, 44.2),
):
    q = Q([x0, y0, x1, y1], -2.2)
    P.text(
        w,
        Shape(
            dict(x0=q[0], y0=q[1], x1=q[2], y1=q[3], x=(q[0] + q[2]) / 2, y=(q[1] + q[3]) / 2, w=x1 - x0, h=round(y1 - y0, 2)),
            "BIG",
            "est",
            1.0,
            "letters",
        ),
        color="#a0c5f0",
        level=-2.2,
        on=f"system.display_{'left' if x0 < 250 else 'right'}",
        note="own example text, not the maker's",
    )

# ---------------------------------------------------------------- 13. PRINT on the rear wall (x as on the top, z above the desk) and on the ends
RINK = "#c0c0c0"
for k, t in (("F_DIN", "DIN SYNC"), ("F_CLOCK", "CLOCK"), ("F_CV", "CV/GATE OUT"), ("F_MIDI", "MIDI"), ("F_USB", "USB")):
    x0, h0, x1, h1 = (
        RT[k]["box"] if k != "F_DIN" else (17.366, 15.184, 81.568, 48.44)
    )  # its left line passes a screw, so the drawing is read there
    P.print(
        "printed_frame",
        [round(x0 + 0.25, 3), RZ(h0 + 0.25), round(x1 - 0.25, 3), RZ(h1 - 0.25)],
        "REAR",
        face="rear",
        color=RINK,
        line_mm=0.5,
        corner_r=2.0,
        title=t,
    )
    P.print(
        "printed_fill",
        [x0, RZ(44.541), x1, RZ(h1)],
        "REAR",
        face="rear",
        color=RINK,
        corner_r=1.9,
        shows="light title band, its lower corners are square",
    )
    P.print(
        "printed_fill",
        [x0, RZ(44.541), x1, RZ(46.4)],
        "REAR",
        face="rear",
        color=RINK,
        corner_r=0.05,
        shows="lower half of the title band",
    )
for k, q in RT.items():
    if k.startswith("F_") or k in ("POLARITY", "POWER", "TORAIZ", "LOCK"):
        continue
    P.text(q["text"], Box(q["box"], "REAR", plan=False), face="rear", color="#1b1c1e" if q["how"] == "d" else RINK)
rp = lambda i: [[round(a, 3), RZ(b)] for a, b in R[i]["pts"]]
P.print(
    "printed_icon",
    [312.922, RZ(35.794), 315.952, RZ(38.686)],
    "REARD",
    face="rear",
    color=RINK,
    icon="power",
    outlines=[rp("F8"), rp("F9")],
    shows="power sign: open ring dia 3.03, line 0.31, and a bar 0.31 x 1.83",
)
P.print(
    "printed_icon",
    [11.005, RZ(17.425), 13.782, RZ(21.408)],
    "REARD",
    face="rear",
    color=RINK,
    icon="padlock with a K",
    outline=rp("F42"),
    shows="padlock sign under the lock slot, the K and the eye of the shackle are left open",
)
hp = 15.183
for x, what in ((333.705, "plus"), (340.303, "minus")):
    P.print(
        "printed_icon",
        [x - 1.36, RZ(hp - 1.36), x + 1.36, RZ(hp + 1.36)],
        "REARD",
        face="rear",
        color=RINK,
        icon="diamond",
        outlines=[[[x - 1.25, RZ(hp)], [x, RZ(hp + 1.25)], [x + 1.25, RZ(hp)], [x, RZ(hp - 1.25)]]],
        line_mm=0.15,
        shows=f"diamond of the polarity sign round the {what}",
    )
    P.print(
        "printed_line",
        [x - 0.604, RZ(hp - 0.076), x + 0.604, RZ(hp + 0.076)],
        "REARD",
        face="rear",
        color=RINK,
        points=[[x - 0.604, RZ(hp)], [x + 0.604, RZ(hp)]],
        line_mm=0.15,
        shows=f"level bar of the {what}",
    )
P.print(
    "printed_line",
    [333.63, RZ(14.578), 333.78, RZ(15.787)],
    "REARD",
    face="rear",
    color=RINK,
    points=[[333.705, RZ(14.578)], [333.705, RZ(15.787)]],
    line_mm=0.15,
    shows="upright bar of the plus",
)
P.print(
    "printed_line",
    [334.99, RZ(15.108), 336.45, RZ(15.259)],
    "REARD",
    face="rear",
    color=RINK,
    points=[[334.99, RZ(hp)], [336.45, RZ(hp)]],
    line_mm=0.15,
    shows="line from the plus to the middle dot: centre is positive",
)
P.print(
    "printed_line",
    [337.93, RZ(15.108), 339.02, RZ(15.259)],
    "REARD",
    face="rear",
    color=RINK,
    points=[[337.93, RZ(hp)], [339.02, RZ(hp)]],
    line_mm=0.15,
    shows="line from the open ring to the minus",
)
P.print(
    "printed_dots",
    [336.445, RZ(14.755), 337.30, RZ(15.61)],
    "REARD",
    face="rear",
    color=RINK,
    points=[[336.872, RZ(hp)]],
    dot_mm=0.855,
    shows="middle dot of the polarity sign",
)
P.print(
    "printed_arc",
    [335.945, RZ(14.04), 338.02, RZ(16.33)],
    "REARD",
    face="rear",
    color=RINK,
    centre=[336.872, RZ(hp)],
    r_outer=1.145,
    arcs=[dict(a0=-52, a1=232, w0=0.155, w1=0.155)],
    shows="open ring round the dot, open toward the plus",
)
P.brand([338.638, RZ(43.229), 363.683, RZ(48.521)], "REAR", "series logo", face="rear")
for f in ("left", "right"):
    P.brand(
        [16.0, 21.5, 76.4, 34.4],
        "END" if f == "right" else "RLEFT",
        "series lettering, 60 x 13 mm, printed dark grey (#5d6273 in a bluish light, the case beside it #3c3f4a), near the rear edge, level with the desk",
        face=f,
    )

# ---------------------------------------------------------------- 14. PROOF
P.check("height, desk to the top of the SELECT knob", 72.18, 72.1, "SPEC", 0.3)
P.check("depth, front wall to the rear face of the cable hook", 223.88, 223.9, "SPEC", 0.3)
P.check(
    "length along the panel, rear wall to the front edge: maker's top drawing against the end render",
    round(T["F0"]["y1"] - 10, 2),
    215.10,
    "TOPD+END",
    0.2,
)
P.check("pad pitch: straight render against the drawing", 25.90, round((T["F829"]["x"] - T["F833"]["x"]) / 3, 3), "BIG+TOPD", 0.3)
P.check(
    "rear wall and case edge, top face above the soles square to the panel: rear drawing against the end render",
    55.267,
    round((55.72 * C4 + 7.83 * S4) - 0.55, 2),
    "REARD+END",
    1.0,
)
P.check("right feet, sole to sole along x: rear render against the exploded view", 339.2 - 35.62, 303.4, "REAR+EXT", 0.3)
for k, f in (("TOP", "top"), ("REAR", "rear"), ("END", "right"), ("FRONTUP", "high"), ("ANGLE", "angle")):
    P.camera_file(k, f"work/cam-{f}.json")
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="maker's straight render, square onto the 4 degree panel")

# ---------------------------------------------------------------- 15. WORDS
P.materials = [
    dict(part="case and panel", material="moulded plastic, painted (est ABS)", finish=SKIN, color=BLACK, src="CUPL"),
    dict(
        part="bottom plate",
        material="moulded plastic (ABS)",
        finish="fine matt grain, a shade greyer",
        color="#1e1e20",
        src="RBELOW",
    ),
    dict(
        part="strip",
        material="clear plastic plate, printed on its back",
        finish="high gloss, deep black",
        color="#070707",
        src="RUPL",
    ),
    dict(
        part="knobs, slider cap", material="moulded plastic", finish="satin black, soft fine grain", color="#242426", src="CKNOB"
    ),
    dict(
        part="knob discs", material="sheet with a rough grain", finish="dark grey, matt, fine flecks", color="#4b4b4b", src="RSEL"
    ),
    dict(part="dark keys", material="plastic, painted black, letters open", finish="satin black", color=KEYTOP, src="DMODES"),
    dict(
        part="clear keys",
        material="clear smoky plastic with a dark film",
        finish="unlit smoky grey, lit red, orange, yellow-green, green or white",
        color=SMOKE,
        src="RLEFTOFF",
    ),
    dict(part="pads", material="silicone rubber", finish="matt dark grey, flush clear ring", color="#292929", src="CPADS"),
    dict(part="print on the top", material="screen print", finish="matt white", color=WHITE, src="CUPL"),
    dict(part="print on the rear", material="screen print", finish="matt light grey", color=RINK, src="RREARL"),
    dict(part="screws", material="blackened steel", finish="satin", color="#202021", src="RREARR"),
]
P.specs = dict(
    power="DC 5 V, 1200 mA, from the supplied adaptor (100 to 240 V, 0.4 A in, 5 V 2 A out) or over USB",
    weight_kg=pub(1.9, "SPEC"),
    pads="16, pressure sensitive, RGB rings",
    tracks=16,
    sockets_note="clock jacks stereo, CV and gate jacks mono; auto power off after 4 hours",
)
P.extra["inside"] = [
    dict(name=n, part_no=k, where=w)
    for n, k, w in (
        ("Main board assembly MAIN", "DWX4147", "rear part, behind the sockets"),
        ("Socket board assembly JACK", "DWX4148", "along the rear wall, carries all rear sockets"),
        ("Panel board assembly PNLA", "DWX4149", "under the left half of the panel: keys and encoders"),
        ("Panel board assembly PNLB", "DWX4150", "under the right half: pads, keys, encoders, displays"),
        ("Small board assembly OLCN", "DWX4151", "joins the two displays"),
        ("Stay (metal, floor of the boards and plate behind the rear wall)", "DNF2044", "over the bottom plate"),
        ("Stay (metal, holds the pads)", "DNF2045", "under the pads"),
        ("Pad sensor", "DEC3790", "under the rubber sheet of the pads"),
        ("Sheets", "DEC3793, DEC3794", "between pads, sensor and board"),
        ("Slider holder", "DNK6762", "under the GROOVE BEND slot"),
        ("Slider carriage", "DNK6761", "on two guide shafts DLA1978, moves the lever DNH3368"),
        ("Spring", "DBH1815", "pulls the slider back to the middle"),
        ("Flat cables", "DDD1853 to DDD1856", "between the boards"),
        ("Board screws", "BPZ30P120FTC and others", "panel boards and key groups"),
    )
]
P.io = [
    dict(panel="rear", what="DIN SYNC IN/OUT 2 and OUT 1, 5 pin DIN", count=2),
    dict(panel="rear", what="CLOCK IN and OUT, 3.5 mm stereo", count=2),
    dict(panel="rear", what="CV OUT 1 and 2, 3.5 mm mono", count=2),
    dict(panel="rear", what="GATE OUT 1 and 2, 3.5 mm mono", count=2),
    dict(panel="rear", what="MIDI IN, OUT 1, THRU/OUT 2, 5 pin DIN", count=3),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="power button", count=1),
    dict(panel="rear", what="DC IN 5 V, centre positive", count=1),
    dict(panel="rear", what="cable hook", count=1),
    dict(panel="rear", what="Kensington lock slot", count=1),
]
P.gaps = [
    "Depth of the rear sockets behind the wall (DIN recess 2.2, ring 0.3, face 1.2, jack noses, USB shell 1.0, DC face 0.8 mm) is estimated from photos, tolerance 0.8 mm.",
    "Wall thickness of the case moulding is taken as the 2.5 mm that the exploded view shows for the bottom plate.",
    "How deep the bottom screws sit in their holes is estimated from the posts in the exploded view (heads 16 or 34 mm above the desk, tolerance 8).",
    "Hollow between the two page arrow keys: 1.2 mm deep, estimated from its shading (tolerance 0.5).",
    "Fine engraved grooves in the panel: width and place measured, depth 0.3 mm estimated.",
    "The quick start guide's rear drawing puts the right feet at x 342.6; the maker's rear render and the exploded view agree on 339.2, which is kept.",
    "The quick start guide's top drawing shows the cable hook 10.0 mm long, the end render 9.29; only the shorter one fits the published depth of 223.9 mm and is kept.",
    "Mains adaptor: size read from one photo of the box contents, tolerance 8 mm. Cord length and plug size are not stated.",
    "Travel of keys and pads, kind of encoder and number of display dots are not stated anywhere.",
    "Hidden pieces (boards, stays, slider works) are known with name, part number and place from the service manual, without sizes; see 'inside'.",
    "No shop pictures of single spare parts of this unit were found; the exploded views show each piece on its own instead.",
]
P.brief = dict(
    summary="A flat black step sequencer in one plastic moulding: panel leaning 4 degrees, a short rear slope with the socket names, a glossy strip with two OLED displays behind it, 16 pads with lit rings, 47 keys, 11 fluted knobs and one spring slider. All sockets are on the rear wall, which stands square to the panel.",
    start_from="TORAIZ AS-1 shares the knobs DAA1376 and DAA1377 and the cable hook DNK6679.",
    new_shapes=[
        "Case moulding with four slopes, r 2.5 edges and leaning end faces",
        "Clear glossy strip with print on its back, displays 2.2 mm deep behind it",
        "Transport well that comes up through the strip",
        "Clear key with a sloped edge and a dark film",
        "Pad with a flush lit ring, square corners",
        "Tall slider cap with four leaning sides",
        "Scooped bridge between two arrow keys",
    ],
    build_order=[
        "Case moulding with grooves, strip bed, openings and rear holes",
        "Bottom plate with raised middle, ribs, bosses, screw holes, feet and screws",
        "Displays, then the clear strip over them, well of the transport keys",
        "Pads, keys, lamp",
        "Shafts, knobs, discs, slider lever and cap",
        "Rear sockets, their screws, power button, hook",
        "Print: rear slope, panel, back of the strip, keys, rear wall",
    ],
    watch_out=[
        "The rear wall leans 4 degrees with the panel: sockets point 4 degrees up.",
        "White words on the glossy strip lie 1 mm under its surface.",
        "The line beside each end cheek is only a groove; case and top are one piece.",
        "Right feet at x 339.2, not the mirror image of the left ones.",
    ],
)
P.play = [
    "SHIFT held: every white box under or over a key names its second function.",
    "REC (red), STOP, PLAY (green): transport; SHIFT with PLAY restarts, SHIFT with REC shows the undo history.",
    "TAP: tempo, blinks with the beat; SHIFT with TAP opens QUANTIZE.",
    "GLOBAL, BACK and the push knob SELECT: menu on the two displays.",
    "TIME WARP: white lamp, on or off.",
    "SHAPE, MOD LENGTH, DEPTH: speed modulation; DEPTH turns 300 degrees and has a white line, all other knobs are endless.",
    "SCALE knob and ARP: melodic control.",
    "SWING knob and GROOVE BEND slider (springs back to the middle): groove; the AUTOMATION ON lamp is red while automation runs.",
    "REV and SWITCH BACK (yellow-green) and six arrow keys (orange): running direction.",
    "1/2X, GATE HOLD, 2X (red): speed.",
    "1/4, 1/8, 1/16, 1/32, TRIPLET, DOTTED (red): repeat rhythm while held; TRIG PROB (orange ring): chance of a trigger.",
    "TRACK to ACTIVE: what the 16 pads do; the letters of the active mode are bright.",
    "COPY, PASTE, both together delete; the arrows change the page, with SHIFT the pattern length.",
    "Pads: steps, notes, tracks or patterns, pressure sensitive, ring in the colour of the track.",
    "HARMONIZER 1 to 6 (red): chord while held.",
    "PITCH, GATE, VELOCITY keys: interpolation between steps; the five knobs at the right change pitch, gate, velocity, count and divide of a step.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
