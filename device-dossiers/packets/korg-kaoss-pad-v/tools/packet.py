"""KAOSS PAD KPV (KAOSS PAD V) packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Packet frame: x from the left edge, y from the rear bottom edge toward the player, z above the desk (feet 2.5 mm).
The housing is the one of the KP3+ (packet korg-kaoss-pad-kp3-plus). Its shape words are taken over only where this unit's own
drawings and pictures give the same size; everything else is measured here."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "korg-kaoss-pad-v"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---------------------------------------------------------------- 1. SOURCES
P.source(
    "SPEC",
    "page/korg_specifications.php.html",
    title="korg.com, KAOSS PAD V: specifications (size, weight, sockets, what is in the box)",
)
P.source("SPECJ", "page/korg_specifications.php_891ccf.html", title="korg.com Japan: the same specifications, same size")
P.source(
    "MAN", "page/korg_index.html", title="Owner's manual of the KPV as a public web page: names, lamps, switch in the underside"
)
P.source(
    "TOPD",
    "drawing/korg_names_top.svg",
    title="Owner's manual, part names: vector drawing of the whole top (true in x, 0.5 % long in y)",
    kind="drawing",
    tag="drw",
    tol=0.15,
)
P.source(
    "FRONTD",
    "drawing/korg_names_front.svg",
    title="Owner's manual, part names: vector drawing of the front and of the switch in the underside",
    kind="drawing",
    tag="drw",
    tol=0.15,
)
P.source(
    "REARD",
    "drawing/korg_names_rear.svg",
    title="Owner's manual, part names: vector drawing of the rear",
    kind="drawing",
    tag="drw",
    tol=0.15,
)
P.source(
    "TOP", "photo/musik-produktiv_korg-kaoss-pad-v.webp", title="Maker's picture, straight onto the top", tag="photo", tol=0.12
)
P.source(
    "FRONT",
    "photo/musik-produktiv_korg-kaoss-pad-v-01.webp",
    title="Maker's picture, straight onto the front",
    tag="photo",
    tol=0.15,
)
P.source(
    "REAR",
    "photo/musik-produktiv_korg-kaoss-pad-v-02.webp",
    title="Maker's picture, straight onto the rear",
    tag="photo",
    tol=0.15,
)
P.source(
    "HERO",
    "photo/djtechtools_korg-kaoss-pad-v-main-02.jpg",
    title="Maker's picture, raised view from the front, centred",
    tag="photo",
    tol=0.15,
)
P.source(
    "CLEV",
    "photo/energyson_kaoss-pad-v_fcf1c9.jpg",
    title="Maker's close-up: lever, its marks, PEAK window, keys 1 to 3",
    tag="photo",
    tol=0.1,
)
P.source(
    "CENC",
    "photo/energyson_kaoss-pad-v_300e2e.jpg",
    title="Maker's close-up: encoder, windows, WRITE, SHIFT, keys 5 to 8, TAP, AUTO BPM",
    tag="photo",
    tol=0.12,
)
P.source(
    "CSLI",
    "photo/energyson_kaoss-pad-v_01a4dc.jpg",
    title="Maker's close-up: LEVEL slider with cap and slot, both flags, HOLD",
    tag="photo",
    tol=0.15,
)
P.source(
    "CPAD",
    "photo/energyson_kaoss-pad-v_5d9c5c.jpg",
    title="Maker's close-up: pad lit blue to violet, black ring, keys 1 to 8 and A to D",
    tag="photo",
    tol=0.12,
)
B_ = "photo/bonedo_%s_KORG_KAOSS_PAD_KPV-2048x1205.jpg"
for k, t in {
    "01": "Real unit from the front left and above",
    "05": "What is in the box: unit, AC adapter with cable, quick start guide",
    "06": "KP3 (red ring) beside KPV (black ring), both off: same housing",
    "07": "Real unit from straight above, off",
    "08": "Real unit from behind",
    "09": "Real unit: front right corner with an SD card in the slot",
    "14": "Real unit: slider, knobs and pad with a finger",
    "17": "Real unit from above: bars in four colours",
    "24": "Real unit turned, pad lit green to red",
}.items():
    P.source("B" + k, B_ % k, title=t)
P.source("UB", B_ % "21", title="Real unit from straight below", tag="photo", tol=0.5)
for k, t in {
    "1": "Real unit on a wooden floor, pad lit green",
    "2": "Real unit: front right corner, TRIM, MIC/GUITAR, card door",
    "3": "Real unit from close by: chrome knobs, lever, display, keys 1 to 6",
    "4": "Real unit: front band and keys A to D from close by",
    "5": "Real unit: keys lit red, looper",
    "6": "Real unit: rear from close by, all sockets",
}.items():
    P.source("C" + k, f"photo/co_kaoss_pad_kpv_review_{k}.jpg", title=t)
P.source(
    "WALLL",
    "photo/musik-produktiv_korg-kaoss-pad-v-03.webp",
    title="Real unit: left side wall, slider, chrome knobs, lever in the middle",
)
P.source(
    "WALLR", "photo/korg_9f3456130b745e3c1da9542de2a5c67f_pc.jpg", title="Unit in use: right side wall and the keys on the right"
)

# ---------------------------------------------------------------- 2. HELPERS
Y = lambda v: round(v + 1.17, 2)  # numbers written in the working frame of the KP3+ packet -> packet frame
Z = lambda v: round(v + 2.5, 2)
t_ = lambda v, how, tol=0.12: photo(v, "TOP+TOPD", how, tol)
h_ = lambda v, how, tol=0.15: photo(v, "TOP+HERO+CPAD+CENC+CLEV", how, tol)
r_ = lambda v, how, tol=0.15: photo(v, "REAR", how, tol)
f_ = lambda v, how, tol=0.15: photo(v, "FRONT", how, tol)
b_ = lambda v, how, tol=0.5: photo(v, "UB", how, tol)
c_ = lambda v, how, tol=0.12: drw(v, "TOPD", how, tol)
fd = lambda v, how, tol=0.12: drw(v, "FRONTD", how, tol)
rd = lambda v, how, tol=0.12: drw(v, "REARD", how, tol)
SX = 30.03 / 30.173  # the top drawing is this much wider than the unit (pitch of the keys A to D)
DX = lambda x: round(105 + (x - 105) * SX, 3)  # drawing -> packet frame, x
DYF, DYS, DYB = (
    (lambda y: round(0.9947 * y - 4.98, 3)),
    (lambda y: round(0.9925 * y - 5.83, 3)),
    (lambda y: round(0.995 * y - 4.52, 3)),
)  # y on console, strips, front band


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


def rrect(cx, cy, w, h, r, n=4):
    return fillet([[cx - w / 2, cy - h / 2], [cx + w / 2, cy - h / 2], [cx + w / 2, cy + h / 2], [cx - w / 2, cy + h / 2]], r, n)


def cross(length, width, z, deep=2.0):
    """a cross recess in a screw head"""
    return [dict(box=[length, width, deep], at=[0, 0, z], cut=True), dict(box=[width, length, deep], at=[0, 0, z], cut=True)]


def cross(length, width, z, deep=2.0):
    """a cross recess in a screw head"""
    return [dict(box=[length, width, deep], at=[0, 0, z], cut=True), dict(box=[width, length, deep], at=[0, 0, z], cut=True)]


# ---------------------------------------------------------------- 3. BODY
W = pub(210, "SPEC", "side to side at the bottom edge; the straight front and rear pictures agree")
D = photo(212.6, "TOP+UB", "case alone at its bottom edge, without switch, sockets, card door and knobs", 0.4)
FOOT = fd(2.5, "feet under the case", 0.1)
TOPZ, BENDY = 33.5, 177.87
H = photo(TOPZ, "TOP+HERO+CPAD+CENC", "level strips left and right; the drawings of front and rear say 33.5 too", 0.12)
LEAN = 8.93
P.slope(
    [(0, TOPZ), (BENDY, TOPZ), (211.27, 28.25), (212.6, 28.04)],
    "TOP+HERO+FRONTD",
    tol=0.2,
    note="side view of the face the outer controls stand on: [y, z], y in plan from the rear bottom edge, z above the desk. Level strips left and right of the console up to y 177.87, then the front band falls 8.9 degrees to the front edge. The raised console in the middle is a piece of its own. Same line as on the KP3+; with 32 printed marks of this unit's raised picture the console came out 0.1 mm lower and the band 0.15 mm lower than written here",
)
P.identity = dict(
    brand="KORG",
    model="KAOSS PAD KPV",
    type_no="KPV",
    maker="KORG INC.",
    category="effects unit and sampler (controller)",
    kind="touch pad effect processor and sampler",
    decks=0,
    mixer_channels=0,
    year_released=est(2026, "announced January 2026 (given with the order); the manual page is dated 03/2026", 0),
    status="in production",
    colours=["white"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t_(3.2, "vertical corners of the case at the bottom edge", 0.4),
    published=dict(width_mm=W, depth_mm=pub(226, "SPEC"), height_mm=pub(49, "SPEC"), weight_kg=pub(1.3, "SPEC")),
    measured=dict(
        depth_over_sockets_and_knobs_mm=drw(
            227.98, "TOPD", "end of the rear switch to the front knobs; the drawing is 0.5 % long in y, so 226.8", 1.3
        ),
        height_over_lever_mm=fd(51.02, "desk to the tip of the lever when it stands upright in the middle, as drawn", 0.3),
        height_over_leaning_lever_mm=photo(
            49.05, "TOP+HERO+CLEV", "highest point of the lever at MIC/GTR or LINE & USB: this is the maker's 49 mm", 0.3
        ),
        height_over_knobs_mm=fd(46.37, "desk to the top of the three chrome knobs", 0.15),
        console_above_desk_mm=h_(38.6, "level field with the display; solved on its own 38.5"),
        pad_rim_above_desk_mm=fd(42.44, "sharp ridge round the touch pad", 0.15),
        front_edge_above_desk_mm=fd(28.25, "upper front edge", 0.15),
        wall_lean_deg=fd(3.0, "all four walls lean in", 0.2),
        wall_chamfer=dict(
            z0=fd(28.34, "lower line of the chamfer on both sides"),
            x0=fd(1.36, "at that line"),
            x1=fd(9.16, "at the level strip"),
        ),
    ),
    feet=dict(count=4, dia_mm=22.6, centres_mm=[[18.7, 19.1], [190.6, 19.1], [18.7, 194.2], [190.6, 194.2]]),
    engine=dict(
        body_color="#e9e6df",
        face_color="#eceae6",
        top_color="#eceae6",
        legend_color="#3b3c3f",
        top_roughness=0.42,
        top_metalness=0.05,
    ),
)
P.plane(
    "console",
    (41.85, 6.62, 38.6),
    0.0,
    (126.15, 62.35),
    "TOP+HERO+CLEV+CENC",
    "level field of the console with display, lever and keys 1 to 8",
    tol=0.12,
)
P.plane(
    "window",
    (71.0, 27.0, 36.3),
    0.0,
    (69.0, 22.0),
    "TOP+CENC+CPAD",
    "upper face of the tinted sheet under the four windows: PROG and BPM lie 2.3 mm under the field in two close-ups",
    tol=0.3,
)
P.plane("pad", (49.35, 73.1, 35.0), 0.0, (111.0, 90.0), "TOP+HERO", "touch surface", tol=0.7)
P.plane(
    "key_tops",
    (41.85, 6.62, 40.12),
    0.0,
    (126.15, 62.35),
    "TOP+HERO+CLEV+CENC+CPAD",
    "upper faces of the keys 1 to 8, WRITE and SHIFT",
    tol=0.12,
)
P.plane("bank_tops", (40.0, 177.0, 33.97), 0.0, (130.0, 35.0), "TOP+HERO+CPAD", "level upper faces of the keys A to D", tol=0.12)

# ---------------------------------------------------------------- 4. CASE. One moulding in reality; here three pieces that touch: walls, top cover, console
WHITE, INKC = "#eceae6", "#3b3c3f"
PAINT = "satin white paint with a very fine pearl grain, edges slightly rounded so that they catch a thin line of light"
ONE = "Walls, top cover and console show no seam on any picture: they are one plastic moulding. They are three pieces here so that the openings and the print sit on their own flat faces; join them after the build."
SAME = (
    "Same shape as on the KP3+: every line of both housings agrees within 0.15 mm on the maker's drawings of front, rear and top."
)
hole = lambda X, z, dia, face, deep=6.0: dict(
    cyl=[dia, deep],
    at=[round(X - 105, 2), -107.6 if face == "rear" else 107.6, z],
    axis=[0, 1 if face == "rear" else -1, 0],
    cut=True,
)
slot_ = lambda X, z, w, h, r, face, deep=6.0: dict(
    inset=[[0, 0], [0, deep]],
    w=w,
    d=h,
    r=r,
    at=[round(X - 105, 2), -107.6 if face == "rear" else 107.6, z],
    axis=[0, 1 if face == "rear" else -1, 0],
    cut=True,
)
RCAX = dict(out_r=63.37, out_l=49.36, in_r=34.65, in_l=20.64)
MIDX = dict(midi_out=136.81, midi_in=117.10)
UC_FRONTVIEW = dict(pts=[[-110, -1], [-110, 21.64], [-92.815, 33], [92.815, 33], [110, 21.64], [110, -1]], d=230)
UC_SIDEVIEW = dict(side=[[-110, -1], [-110, 33], [58.85, 33], [110, 24.96], [110, -1]], w=230)
UC = [
    dict(inset=[[0, 0], [1.6246, 31]], w=210, d=212.6, r=3.2, within=[UC_FRONTVIEW, UC_SIDEVIEW], round=0.4),
    dict(inset=[[0, -1], [1.3, 24]], w=205.3, d=207.9, r=1.5, cut=True),
    dict(box=[186, 204.9, 9.0], at=[0, 0, 19.7], cut=True),
    dict(xy=rrect(0, 0.15, 190.48, 208.5, 3.2), h=12, at=[0, 0, 28.65], cut=True),
    dict(side=[[71.0, 28.7], [101.2, 23.94], [101.2, 40], [71.0, 40]], w=190.48, cut=True),
    dict(side=[[101.1, 23.96], [104.4, 23.44], [104.4, 40], [101.1, 40]], w=184.08, cut=True),
] + [dict(cyl=[6.4, 16], at=[x, 101.2, 23.9], axis=[0, 0, 1], cut=True) for x in (-92.04, 92.04)]
UC += [hole(x, 16.73, 11.2, "rear") for x in RCAX.values()] + [hole(x, 18.97, 18.0, "rear") for x in MIDX.values()]
UC += [
    hole(157.92, 15.26, 9.51, "rear"),
    slot_(93.08, 14.38, 13.0, 12.5, 0.6, "rear"),
    slot_(172.43, 15.23, 13.91, 8.6, 1.0, "rear"),
    slot_(78.37, 11.73, 6.0, 4.0, 0.4, "rear"),
]
UC += [
    hole(16.93, 15.41, 11.2, "front"),
    hole(193.09, 15.41, 11.2, "front"),
    hole(35.04, 15.21, 13.8, "front"),
    hole(174.97, 15.21, 13.8, "front"),
    dict(pts=[[-50.3, -1], [-46.2, 22.3], [46.2, 22.3], [50.3, -1]], d=12, at=[0, 104.0, 0], cut=True),
]
P.part(
    "upper_case",
    "Upper case: four walls with the chamfer on both sides",
    "chassis",
    dict(w=W, d=D, h=fd(31.0, "bottom of the case to the level strips")),
    look=dict(type="chassis"),
    dims=dict(
        wall=b_(2.35, "seen at the lower edge from below; KP3+ reading, the photo of this unit shows 2 to 3", 0.6),
        lean_deg=fd(3.0, "side walls in the front view", 0.2),
        corner_r=t_(3.2, "vertical corners", 0.4),
        rca_hole_dia=rd(11.2, "four holes"),
        midi_hole_dia=r_(18.0, "two holes; 17.5 inside and 18.5 outside of the bevel on the drawing", 0.3),
        dc_hole_dia=rd(9.51, "hole"),
        usb_hole=dict(w=rd(13.0, "opening"), h=rd(12.5, "opening")),
        power_hole=dict(w=rd(13.91, "opening"), h=rd(8.6, "opening"), r=rd(1.0, "opening")),
        switch_hole=dict(w=rd(6.0, "opening"), h=rd(4.0, "opening")),
        jack_hole_dia=f_(11.2, "headphones and MIC/GUITAR"),
        knob_hole_dia=f_(13.8, "TRIM and VOLUME; 12.6 on the drawing", 0.2),
        door_hole=dict(
            top_w=fd(92.0, "upper edge"),
            bottom_w=fd(100.3, "at the bottom of the case"),
            h=fd(22.2, "upper edge above the bottom of the case"),
        ),
    ),
    profile=dict(
        kind="solids",
        solids=UC,
        c="photo",
        src="REAR+FRONT+FRONTD+REARD+UB",
        tol=0.2,
        base="bottom of the case, 2.5 mm above the desk; own axes from the middle of the 210 x 212.6 mm",
    ),
    material="moulded plastic (est ABS), painted",
    colour=WHITE,
    finish=PAINT,
    detail=[
        ONE,
        SAME,
        "Rear and front wall have no chamfer: the level top runs to the rear edge, the front band to the front edge.",
        "Both side walls are plain: no opening, no print, no screw.",
    ],
    refs=[
        ("REAR", "rear wall with all openings"),
        ("FRONT", "front wall with all openings"),
        ("REARD", "rear wall as a drawing"),
        ("FRONTD", "front wall as a drawing"),
        ("UB", "lower edge from below"),
        ("WALLL", "left wall and chamfer"),
        ("WALLR", "right wall"),
        ("B06", "beside a KP3"),
    ],
    build=[
        "Block 210 x 212.6 mm, walls 3 degrees in, corners 3.2 mm.",
        "Cut the 33.5 degree chamfer along both sides and the 8.9 degree front band.",
        "Hollow it to 2.35 mm walls.",
        "Bore the openings of rear and front.",
    ],
    unknown=["ribs and screw posts inside"],
)
P.part(
    "top_cover",
    "Top cover: level strips and front band",
    "plate",
    dict(
        w=fd(190.48, "between the upper lines of both chamfers, 0.6 mm inside"),
        d=t_(208.5, "rear edge to front edge, 0.6 mm inside", 0.3),
        h=est(2.35, "as the walls", 0.6),
    ),
    look=dict(type="plate"),
    dims=dict(bend_y=h_(BENDY, "line where the front band begins"), front_band_deg=h_(LEAN, "fall of the front band", 0.3)),
    material="moulded plastic (est ABS), painted",
    colour=WHITE,
    finish=PAINT,
    detail=[ONE, "Dark grey print directly on the paint."],
    refs=[
        ("TOP", "openings and print"),
        ("TOPD", "the same as a drawing"),
        ("CSLI", "paint and print from close by"),
        ("C4", "front band of a real unit"),
        ("B07", "real unit from above"),
    ],
    build=["Plate, bent 8.9 degrees down at y 177.9.", "Openings for ten keys and the slider and for the console."],
    unknown=["true thickness"],
)
KX = [round(52.5 + 15.01 * k, 2) for k in range(8)]
KY = 60.37
CX, CY = 105.075, 89.745
cx_, cy_ = (lambda X: round(X - CX, 3)), (lambda y: round(y - CY, 3))  # packet frame -> own axes of the console
CON_SIDE = dict(side=[[-88.125, 0], [-83.125, 5.1], [-20.775, 5.1], [-16.375, 8.94], [75.225, 8.94], [88.125, 0]], w=160)
CON_FRONT = dict(pts=[[-72.66, -1], [-55.745, 10], [55.633, 10], [72.674, -1]], d=200)
win = lambda X, y, w, d, r=1.0: dict(
    inset=[[0.5, -1], [0.5, 4.6], [0, 5.1], [-0.2, 5.3]], w=w, d=d, r=r, at=[cx_(X), cy_(y), 0], cut=True
)
WINX = dict(display=(105.1, 36.77), prog=(132.62, 32.27), bpm=(132.62, 41.27), peak=(77.58, 41.27))
LEVX, LEVY = 57.3, 37.4
CON = [
    dict(CON_SIDE, within=CON_FRONT, round=0.35),
    dict(box=[128, 63.9, 3.7], at=[0, round((-82.9 - 19.0) / 2, 2), -1], cut=True),
    dict(box=[128, 101.5, 3.8], at=[0, 30.75, -1], cut=True),
    dict(box=[111.6, 89.2, 5.2], at=[-0.15, 29.5, -1], cut=True),
    dict(inset=[[7.0, 5.15], [0.1, 8.94], [-1.0, 9.54]], w=114.65, d=91.6, r=7.6, at=[-0.05, 29.425, 0], cut=True),
    dict(box=[100.65, 78.35, 12], r=2.6, at=[-0.15, 29.5, -1], cut=True),
    win(*WINX["display"], 36.62, 15.6),
    win(*WINX["prog"], 14.62, 6.6),
    win(*WINX["bpm"], 14.62, 6.6),
    win(*WINX["peak"], 14.62, 6.6),
    dict(inset=[[1.5, -1], [1.5, 3.65], [0, 5.1], [-0.2, 5.3]], w=16.75, d=9.05, r=4.5, at=[cx_(LEVX), cy_(LEVY), 0], cut=True),
]
CON += [dict(box=[11.6, 11.6, 9], r=1.4, at=[cx_(x), cy_(KY), -1], cut=True) for x in KX] + [
    dict(box=[19.6, 6.6, 9], r=1.4, at=[cx_(153.64), cy_(y), -1], cut=True) for y in (32.3, 41.37)
]
WIN_D = dict(
    outer_w=c_(14.61, "outside of the bevel"),
    outer_d=c_(6.6, "outside of the bevel"),
    clear_w=c_(13.6, "clear opening"),
    clear_d=c_(5.6, "clear opening"),
)
P.part(
    "console",
    "Raised console: level display field and pad frame with sharp rim",
    "panel",
    dict(
        w=h_(142.25, "between both feet of its slopes on the level strips", 0.3),
        d=h_(176.25, "rear edge of the case to the foot of the front slope", 0.3),
        h=fd(8.94, "rim of the pad frame above the level strips"),
    ),
    look=dict(type="panel"),
    dims=dict(
        opening_w=est(141.25, "opening in the top cover under it, 0.5 mm inside its foot; one moulding in reality", 0.5),
        opening_d=est(175.2, "opening in the top cover under it", 0.5),
        side_slope_deg=fd(33.0, "slopes left and right", 0.3),
        field_h=h_(5.1, "level field above the strips"),
        field=dict(x0=h_(41.85, "edge", 0.2), x1=h_(168.0, "edge", 0.2), y0=h_(6.62, "edge", 0.2), y1=h_(68.97, "edge", 0.2)),
        rim=dict(x0=h_(47.7, "ridge", 0.2), x1=h_(162.35, "ridge", 0.2), y0=h_(73.37, "ridge", 0.2), y1=h_(164.97, "ridge", 0.2)),
        front_slope_deg=h_(34.7, "rim to the front foot, 12.9 mm in plan", 0.5),
        bevel_deg=h_(28.5, "slope from the rim down to the black ring", 0.7),
        bevel_foot_above_strips=h_(5.15, "where the black ring begins; 5.5 to 5.9 read on this unit's pictures", 0.6),
        display_window=dict(
            outer_w=c_(36.62, "outside of the bevel"),
            outer_d=c_(15.6, "outside of the bevel"),
            clear_w=c_(35.6, "clear opening"),
            clear_d=c_(14.6, "clear opening"),
            r=c_(1.0, "corners"),
        ),
        small_windows=WIN_D,
        key_hole=c_(11.6, "square openings of the keys 1 to 8"),
        write_hole=dict(w=c_(19.6, "openings of WRITE and SHIFT"), d=c_(6.6, "openings of WRITE and SHIFT")),
        lever_slot=dict(
            outer_w=c_(16.75, "outside of the bevel"),
            outer_d=c_(9.05, "outside of the bevel"),
            inner_w=c_(13.75, "clear slot with round ends"),
            inner_d=c_(6.04, "clear slot"),
        ),
        wall=est(2.4, "as the walls of the case", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=CON,
        c="photo",
        src="TOP+HERO+CPAD+TOPD+FRONTD",
        tol=0.2,
        base="the level strips of the case, 33.5 mm above the desk",
    ),
    material="moulded plastic (est ABS), painted",
    colour=WHITE,
    finish=PAINT,
    detail=[
        ONE,
        SAME,
        "Level field in the rear third, then a slope up to a sharp ridge that runs round the pad like a picture frame.",
        "Inside the ridge a 28.5 degree bevel falls 7 mm to the black ring, with mitred corners.",
        "Every window and every key opening has a fine bevel; the lever slot has a wide one.",
    ],
    refs=[
        ("TOP", "from above"),
        ("HERO", "slopes on both sides and in front"),
        ("CLEV", "field, lever slot and PEAK window"),
        ("CPAD", "bevel and ridge round the pad"),
        ("WALLL", "corner of a real unit"),
        ("FRONTD", "outline seen from the front"),
    ],
    build=[
        "Pull the side view (rear slope, level field, rise, rim, front slope) and trim it with the front view (33 degree sides).",
        "Cut the mitred bevel inside the rim down to the ring.",
        "Cut windows, lever slot, eight square key openings and two long ones.",
    ],
    unknown=["thickness and ribs on the inside"],
)

# ---------------------------------------------------------------- 5. TOUCH PAD: black ring, touch glass, 64 cells
RX, RY = 104.93, 119.25
P.part(
    "pad_frame",
    "Pad frame: black ring round the touch pad",
    "bezel",
    dict(
        w=h_(100.65, "visible ring; 100.6 on four real photos", 0.25),
        d=h_(78.35, "visible ring; 78.6 on four real photos", 0.35),
        h=h_(2.15, "visible inner wall down to the dark gap", 0.6),
    ),
    look=dict(type="label"),
    dims=dict(
        ring_outer_r=t_(2.6, "corners", 0.4),
        ring_inner_w=h_(97.1, "opening for the finger", 0.4),
        ring_inner_d=h_(74.9, "opening for the finger", 0.4),
        ring_w=h_(1.75, "seen from above", 0.25),
        top_above_desk=h_(38.8, "top of the ring; 38.96 on the real photos, 39.4 on the maker's", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rrect(0, 0, 100.45, 78.15, 2.5), holes=[rrect(0, 0, 97.1, 74.9, 1.6)], h=2.15, round=0.45),
            dict(
                xy=rrect(0, 0, 100.4, 78.1, 2.4), holes=[rrect(0, 0, 97.6, 75.4, 1.6)], h=1.7, at=[0, 0, -1.6], colour="#060607"
            ),
        ],
        c="photo",
        src="TOP+HERO+CPAD",
        tol=0.4,
        base="lower edge of the visible ring, 1.65 mm above the touch surface",
    ),
    material="moulded plastic, black",
    colour="#101011",
    finish="satin black; rounded upper edge with a fine highlight",
    detail=["The same ring as on the KP3+, black instead of red.", "Between ring and glass lies a dark gap."],
    refs=[
        ("CPAD", "ring with its rounded edge"),
        ("CSLI", "left side from close by"),
        ("B06", "black ring beside the red one of the KP3"),
        ("TOP", "from above"),
        ("WALLL", "real unit from close by"),
    ],
    build=["Ring 100.65 x 78.35 mm, 1.75 mm wide, upper edge rounded.", "Dark skirt below it down to the glass."],
    unknown=["hidden flange under the console"],
)
P.part(
    "touch_glass",
    "Touch pad: glass over the cells, two fingers",
    "pad",
    dict(
        w=h_(97.1, "field inside the black ring", 0.4),
        d=h_(74.9, "field inside the black ring", 0.4),
        h=est(0.02, "the surface itself; the glass lies below it", 0.02),
    ),
    look=dict(type="touch_strip", style="sunk xy touchpad", light="#2fb4e8", photo_color="#1b1c22"),
    dims=dict(
        below_rim=h_(
            7.44,
            "touch surface under the ridge of the console, as on the KP3+; the cells below it read 34.0 to 34.6 above the desk",
            0.7,
        ),
        glass_t=est(0.9, "not visible", 0.5),
        glass_w=est(99.6, "must reach under the ring", 1.5),
        glass_d=est(77.4, "must reach under the ring", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rrect(0, 0, 99.6, 77.4, 1.5), h=0.88, at=[0, 0, -0.9], colour="#22252b", alpha=0.12)],
        c="photo",
        src="TOP+HERO+CPAD",
        tol=0.7,
        base="touch surface",
    ),
    material="glass (est: the manual warns that the pad may crack), senses only bare finger tips",
    colour="#1b1c22",
    finish="flat and glossy, black with a faint grid of the cells when the lamps are off",
    light=dict(colour="#2fb4e8", where="8 x 8 cells shine through from below in any colour"),
    motion=dict(kind="touch", travel_mm=0, note="senses two fingers, x and y; the lamps follow them"),
    refs=[
        ("CPAD", "all cells lit"),
        ("B07", "switched off"),
        ("B14", "with a finger"),
        ("C5", "reflections on the glass"),
        ("MAN", "how it is touched"),
    ],
    build=["Flat glass 7.4 mm below the ridge.", "Only the 97.1 x 74.9 mm field inside the ring shows; keep it glossy."],
    unknown=["kind and thickness of the glass"],
)
CELLS = """499dab 4ea6b6 4ca3b7 4da6bc 4ea6bc 4ca2bf 4ba4bf 4da4c1|459ca3 4fa7b7 55aebb 53abbb 50a7bc 4ca7bc 4ca5c0 4ba4c0|3f9696 50a7af 4ba6b2 4fa9b6 50a9b9 4fa9bd 4ea6bc 48a0bc|3f958a 439ea2 4aa8ac 49a5ac 4ba9b4 49a5b8 4aa5b9 48a3bb|3b917d 439c97 48a5a6 459fa5 48a2ab 47a1b3 46a4b3 449db8|3b9176 45a191 3e9b94 42a29f 419da5 439fa9 439eb0 4199ae|328f65 3b967b 429c89 3d9891 3d989e 419ba6 449daa 3c94a6|247746 368f67 399278 3b9284 378f81 399195 3b929b 378c99"""
CELLS = [["#" + c for c in row.split()] for row in CELLS.split("|")]
FX, FY, PXC, PYC, C0X, C0Y = 104.95, 119.57, 12.48, 9.49, 61.27, 86.38
CELLX, CELLY = (lambda i: round(C0X + PXC * i - FX, 3)), (lambda j: round(C0Y + PYC * j - FY, 3))
CW = lambda i: 11.0 if i in (0, 7) else 11.7
CIN = lambda i: 0.35 if i == 0 else -0.35 if i == 7 else 0.0  # the outer columns run under the ring
P.part(
    "pad_cells",
    "Light field under the glass: 8 x 8 cells in all colours",
    "light",
    dict(
        w=h_(99.6, "field with all cells", 0.6),
        d=h_(77.4, "field with all cells", 0.6),
        h=est(1.05, "sheet with the picture of the cells", 0.5),
    ),
    look=dict(type="label"),
    dims=dict(
        cell_w=t_(11.7, "lit field of the inner columns", 0.3),
        cell_d=t_(8.7, "lit field", 0.3),
        pitch_x=photo(
            PXC,
            "C1+B17+TOP",
            "three real photos 12.47 to 12.51 (the maker's pictures 12.3 to 12.4: there the light was drawn in)",
            0.05,
        ),
        pitch_y=photo(PYC, "C1+B17+TOP", "three real photos 9.48 to 9.53", 0.05),
        first_x=photo(C0X, "C1+B17", "middle of the left column", 0.15),
        first_y=photo(C0Y, "C1+B17", "middle of the rear row", 0.15),
        cells=t_(64, "8 x 8 counted", 0),
        face_above_desk=photo(34.0, "C1+B17", "34.0 to 34.6, seen through the glass", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[99.6, 77.4, 1.0], colour="#15161c")]
        + [
            dict(box=[CW(i), 8.7, 0.05], r=0.3, at=[round(CELLX(i) + CIN(i), 3), CELLY(j), 1.0], colour=c, glow=0.8)
            for j, row in enumerate(CELLS)
            for i, c in enumerate(row)
        ],
        c="photo",
        src="TOP+C1+B17",
        tol=0.3,
        base="32.95 mm above the desk",
    ),
    material="dark, slightly scattering sheet over light boxes (est)",
    colour="#15161c",
    finish="near black when off; the grid of the light boxes shows as faint lighter lines 0.8 mm wide",
    light=dict(colour="#2fb4e8", where="64 cells, each in its own colour (red, green, blue mixed) and brightness", count=64),
    detail=[
        "The colours are the pattern of the maker's straight top picture: green in the lower left, cyan, blue in the upper right.",
        "Seen on other pictures: violet #a66bff, cyan #00c8ff, green #35e08a, red #ff3a4a, white-blue #8fb4ff, orange #ffb060.",
        "Every lit cell is brightest in the middle of its front half and falls off toward the edges; between lit cells runs a thin dark line in the same hue.",
        "The cells mirror the finger, run a pattern, show letters or bars.",
    ],
    refs=[
        ("TOP", "pattern and colours"),
        ("CPAD", "lit cells from close by"),
        ("C1", "all green on a real unit"),
        ("B17", "bars in four colours"),
        ("B07", "switched off"),
        ("CSLI", "violet from close by"),
    ],
    build=[
        "Dark sheet with 64 fields of 11.7 x 8.7 mm, 0.8 mm dark gaps.",
        "Give every field its own light with a soft spot below its middle.",
    ],
    unknown=["what lies under the sheet: no picture of the inside was found"],
)

# ---------------------------------------------------------------- 6. DISPLAY AND WINDOWS
P.part(
    "window_sheet",
    "Tinted sheet behind display, PROG, BPM and PEAK",
    "lens",
    dict(
        w=est(71.5, "must reach over all four openings (70.2 to 140.0)", 1.5),
        d=est(22.1, "must reach over all four openings", 1.5),
        h=est(1.0, "edge not visible", 0.4),
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=[[-19.3, -11.05], [19.3, -11.05], [19.3, 11.05], [-19.3, 11.05]], h=1.0, alpha=0.35),
            dict(xy=[[-35.75, -11.05], [-19.32, -11.05], [-19.32, 11.05], [-35.75, 11.05]], h=1.0, colour="#1b1a1c"),
            dict(xy=[[19.32, -11.05], [35.75, -11.05], [35.75, 11.05], [19.32, 11.05]], h=1.0, colour="#131215"),
        ],
        c="est",
        src="CENC+CPAD+CLEV",
        tol=1.5,
        base="1 mm below the underside of the console field",
        note="one sheet or several: not visible; three fields only because each lets another amount of light through",
    ),
    material="clear plastic sheet, tinted, with the letters PROG and BPM left clear (est)",
    colour="#131215",
    finish="glossy, near black when the lamps are off, looks grey where it mirrors a bright ceiling",
    refs=[
        ("CENC", "PROG and BPM"),
        ("CLEV", "PEAK window and display edge"),
        ("C3", "real unit from close by"),
        ("TOP", "all four windows"),
    ],
    build=["One dark glossy sheet under all openings, 2.3 mm below the console field."],
    unknown=["its outline"],
)
SEG = P.drawing("work/top.json", "TOPD")
DISPY = 36.9
seg = lambda i, n, n0: [[round(DX(q[0] + 7.54 * (n - n0)) - 105.1, 3), round(DYF(q[1]) + 0.7 - DISPY, 3)] for q in SEG[i].pts]
SHAPES_ = dict(a=(239, 0), f=(236, 0), g=(237, 0), e=(238, 0), d=(241, 1), b=(247, 3), c=(248, 3))
WORD = ["abcef", "cdeg", "bcdeg", "abcdfg"]
LITD, OFFD = "#d9d4ff", "#29272f"
DIG = []
for n in range(4):
    for s, (i, n0) in SHAPES_.items():
        q = seg(i, n, n0)
        q = q[:-1] if q[0] == q[-1] else q
        on = s in WORD[n]
        DIG.append(dict(xy=q, h=0.06, colour=LITD if on else OFFD, **(dict(glow=1.0) if on else {})))
DOTX = [round(DX(111.77 + 7.54 * (n - 2)) - 105.1, 3) for n in range(4)]
DOTS = [
    dict(
        cyl=[1.0, 0.06],
        at=[x, round(DYF(46.2) + 0.7 - DISPY, 3), 0],
        colour=LITD if n == 2 else OFFD,
        **(dict(glow=1.0) if n == 2 else {}),
    )
    for n, x in enumerate(DOTX)
]
P.part(
    "display",
    "Display: four white-violet digits with a point, 7 segments each",
    "display",
    dict(w=t_(36.4, "fills the window", 0.5), d=t_(15.4, "fills the window", 0.5), h=est(10.6, "hidden", 3.0)),
    look=dict(type="display", style="segment", accent="#cfc8ff", screen_color="#100f14"),
    dims=dict(
        digit_h=c_(9.2, "segment a to segment d"),
        digit_w=c_(5.2, "with the slant", 0.2),
        digit_pitch=c_(7.5, "four digits; the picture agrees", 0.1),
        segment_w=c_(0.81, "stroke"),
        slant_deg=c_(5.5, "digits lean to the right", 1.0),
        point_dia=c_(0.81, "point after the digit; 1.0 on the picture", 0.3),
        module_w=t_(32.4, "dark face of the module", 0.6),
        below_field=photo(3.85, "C3+TOP", "face of the digits under the level field: 2.9 to 3.9 by parallax", 0.9),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[36.4, 15.4, 8.0], r=0.3, at=[0, 0, -10.55], colour="#3a3842"),
            dict(box=[32.4, 15.0, 10.5], r=0.3, at=[0, 0, -10.55], colour="#100f14"),
        ]
        + DIG
        + DOTS,
        c="photo",
        src="TOP+TOPD",
        tol=0.3,
        base="face of the digits, 34.75 above the desk",
    ),
    material="plastic module with 4 digits",
    colour="#100f14",
    finish="matt black face; unlit segments barely visible",
    light=dict(colour="#cfc8ff", where="lit segments: white core with a blue-violet halo (#6f5cf0)", count=4),
    detail=[
        "The text shows in four digits, here Mod.9 as on the maker's straight top picture; the point stands in the third digit.",
        "Left and right of the dark module a lighter strip 1.7 mm wide shows.",
    ],
    refs=[
        ("TOP", "Mod.9"),
        ("CENC", "Mod.9 with its halo"),
        ("CLEV", "FLt from close by"),
        ("C3", "real unit, lit"),
        ("B07", "switched off"),
        ("TOPD", "segment shapes"),
    ],
    build=["Black block under the tinted sheet.", "Segments as separate faces so that any program name can be shown."],
    unknown=["true size and depth of the module"],
)
P.part(
    "mode_lamp",
    "Lamp under the PROG or BPM window",
    "lamp",
    dict(
        w=t_(13.6, "clear opening above it", 0.2),
        d=t_(5.6, "clear opening above it", 0.2),
        h=est(0.02, "its light is seen in the sheet above it", 0.02),
    ),
    look=dict(type="led", style="label", light="#f0ecff", unlit="#131215"),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[-0.3, -5.0], [0, -0.3], [0.4, 0]], w=13.4, d=5.4, r=1.2)],
        c="est",
        src="CENC",
        tol=2.0,
        base="underside of the tinted sheet",
    ),
    material="clear plastic or silicone (est)",
    colour="#b9bcb6",
    finish="hidden",
    light=dict(colour="#f0ecff", where="the letters in the dark sheet: white when lit, dim grey when off"),
    detail=[
        "PROG lights while the display shows the program, BPM while it shows the tempo; it changes with every push on the encoder. PROG blinks in FX toggle mode."
    ],
    refs=[("CENC", "PROG lit, BPM dim"), ("C3", "both from close by"), ("MAN", "when they light")],
    build=["Light block that ends right under the tinted sheet; only the letters show."],
    unknown=["the lamp itself is hidden"],
)
P.part(
    "peak_lamp",
    "Lamp under the PEAK window: round clear spot",
    "led",
    dict(
        w=t_(13.6, "clear opening above it", 0.2),
        d=t_(5.6, "clear opening above it", 0.2),
        h=est(0.02, "its light is seen in the sheet above it", 0.02),
    ),
    look=dict(type="led", light="#ff3a4a", unlit="#b9b8b6"),
    dims=dict(spot_dia=c_(3.52, "round clear spot in the dark sheet")),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[3.52, 0.04], at=[0, 0, 1.01], colour="#a9a8a6")],
        c="photo",
        src="TOP+TOPD+CLEV",
        tol=0.2,
        base="underside of the tinted sheet, 35.3 above the desk",
    ),
    material="frosted clear spot",
    colour="#a9a8a6",
    finish="milky light grey when off",
    light=dict(colour="#ff3a4a", where="the spot: green, then yellow, then red as the input gets louder"),
    refs=[
        ("CLEV", "spot from close by"),
        ("TOP", "spot in the middle of the window"),
        ("C3", "real unit"),
        ("MAN", "its three colours"),
    ],
    build=["Round light grey spot in the dark sheet."],
    unknown=["the lamp itself is hidden"],
)

# ---------------------------------------------------------------- 7. KEYS: black rubber caps, a clear ring and clear letters flush in the top
CAPC, RINGC = "#19181a", "#7e8080"
RUB = dict(
    material="rubber (est silicone), black, with clear ring and letters",
    colour=CAPC,
    finish="fine matt black, edges rounded; ring and letters grey when off, lit from below when on",
    mount="floats in its opening; what holds it is hidden",
)


def key(w, d, r, top, rw, rd_, rr_, iw, id_, floor=-6.0, out=0.45):
    """a key as high as it stands: base = the face of the case it comes out of; then the ring in its upper face"""
    return [
        dict(
            inset=[
                [-out, floor],
                [-out, floor + 1.0],
                [0, floor + 1.4],
                [0, 0.0],
                [0.06, round(top - 0.5, 2)],
                [0.2, round(top - 0.16, 2)],
                [0.5, top],
            ],
            w=w,
            d=d,
            r=r,
        ),
        dict(
            xy=rrect(0, 0, rw, rd_, rr_),
            holes=[rrect(0, 0, iw, id_, max(0.05, rr_ - 0.25))],
            h=0.03,
            at=[0, 0, top - 0.005],
            colour=RINGC,
        ),
    ]


PRESS = lambda t=1.0: dict(kind="press", axis="z", travel_mm=est(t, "rubber key", 0.5))
RD_ = lambda a, b, c, d: dict(
    ring_outer_w=t_(a, "clear ring"),
    ring_outer_d=t_(b, "clear ring"),
    ring_inner_w=t_(c, "clear ring"),
    ring_inner_d=t_(d, "clear ring"),
)
P.part(
    "key_wide",
    "HOLD and SAMPLING/OVERDUB key",
    "button",
    dict(
        w=c_(20.6, "key; its flat top 20.0"),
        d=c_(12.6, "key; its flat top 12.0"),
        h=photo(1.63, "TOP+HERO", "HOLD 1.61, SAMPLING 1.66 above the level strip", 0.2),
    ),
    look=dict(type="button", style="lit_ring", light="#e9d6ff", cap_color=CAPC),
    dims=dict(
        opening_w=c_(21.6, "opening in the case"),
        opening_d=c_(13.6, "opening in the case"),
        opening_corner_r=c_(1.5, "opening", 0.3),
        corner_r=c_(1.2, "vertical corners", 0.3),
        **RD_(17.95, 9.9, 16.3, 8.3),
    ),
    profile=dict(
        kind="solids",
        solids=key(20.6, 12.6, 1.2, 1.63, 17.95, 9.9, 0.4, 16.3, 8.3),
        c="photo",
        src="TOP+HERO+TOPD",
        tol=0.2,
        base="the level strip of the case",
    ),
    light=dict(
        colour="#e9d6ff",
        where="ring and letters: HOLD white with a pink-violet tint (blinks in gate mode); SAMPLING magenta #d23cc0, red while it records, yellow or blue in its sub modes",
    ),
    motion=PRESS(),
    refs=[
        ("CSLI", "HOLD lit from close by"),
        ("HERO", "both lit"),
        ("TOP", "both off"),
        ("C5", "both red"),
        ("WALLL", "HOLD off, real unit"),
    ],
    build=[
        "Block 20.6 x 12.6 mm, 1.6 mm above the case, edges rounded 0.5 mm.",
        "Clear ring 0.8 mm wide and clear letters flush in the top.",
        "Gap of 0.5 mm to the case all round.",
    ],
    unknown=["press travel"],
    **RUB,
)
P.part(
    "key_small",
    "AUTO BPM, PAD MOTION and MUTE key",
    "button",
    dict(
        w=c_(16.6, "key; its flat top 15.9"),
        d=c_(8.6, "key; its flat top 7.9"),
        h=photo(1.62, "TOP+HERO+CENC", "AUTO BPM 1.73, PAD MOTION 1.58, MUTE 1.55 above the level strip", 0.15),
    ),
    look=dict(type="button", style="lit_ring", light="#e9d6ff", cap_color=CAPC),
    dims=dict(
        opening_w=c_(17.6, "opening in the case"),
        opening_d=c_(9.6, "opening in the case"),
        opening_corner_r=c_(1.5, "opening", 0.3),
        corner_r=c_(1.2, "vertical corners", 0.3),
        **RD_(14.0, 5.96, 12.39, 4.35),
    ),
    profile=dict(
        kind="solids",
        solids=key(16.6, 8.6, 1.2, 1.62, 14.0, 5.96, 0.3, 12.39, 4.35),
        c="photo",
        src="TOP+HERO+CENC+TOPD",
        tol=0.2,
        base="the level strip of the case",
    ),
    light=dict(colour="#e9d6ff", where="ring and letters: AUTO BPM and PAD MOTION white with a violet tint, MUTE red #ff2f45"),
    motion=PRESS(),
    refs=[("CENC", "AUTO BPM lit, PAD MOTION dim"), ("HERO", "all three"), ("TOP", "all off"), ("C5", "MUTE red")],
    build=["Block 16.6 x 8.6 mm, 1.6 mm above the case, clear ring and letters."],
    unknown=["press travel"],
    **RUB,
)
P.part(
    "key_tap",
    "TAP/RANGE key, round",
    "button",
    dict(dia=c_(16.6, "key; its flat top 16.1"), h=photo(1.81, "TOP+HERO+CENC", "above the level strip", 0.15)),
    look=dict(type="button", style="round lit_ring", light="#ff4a5e", cap_color=CAPC),
    dims=dict(
        opening_dia=c_(17.6, "opening in the case"), ring_outer_dia=t_(14.1, "clear ring"), ring_inner_dia=t_(12.1, "clear ring")
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, -6.0],
                    [8.75, -6.0],
                    [8.75, -5.0],
                    [8.3, -4.6],
                    [8.3, 0],
                    [8.24, 1.3],
                    [8.1, 1.65],
                    [7.8, 1.81],
                    [0, 1.81],
                ]
            ),
            dict(xy=ring_pts(0, 0, 7.05, 48), holes=[ring_pts(0, 0, 6.05, 48)], h=0.03, at=[0, 0, 1.805], colour=RINGC),
        ],
        c="photo",
        src="TOP+HERO+CENC+TOPD",
        tol=0.2,
        base="the level strip of the case",
    ),
    light=dict(
        colour="#ff4a5e",
        where="ring and letters, red with a pink core, blinks with the tempo; violet-white seen on one real unit",
    ),
    motion=PRESS(),
    refs=[("CENC", "lit, from close by"), ("HERO", "lit"), ("TOP", "off"), ("C1", "real unit, violet-white")],
    build=["Round key, 1.8 mm above the case, clear ring and two lines of clear letters."],
    unknown=["press travel"],
    **RUB,
)
BR = {
    i: [[round(DX(q[0]) - 153.64, 3), round(DYF(q[1]) - DYF(y), 3)] for q in SEG[i].pts]
    for i, y in ((80, 37.45), (81, 37.45), (78, 46.5), (79, 46.5))
}
BR = {i: (q[:-1] if q[0] == q[-1] else q) for i, q in BR.items()}
for k, ids, what in (
    ("write", (81, 80), "WRITE key with corner brackets"),
    ("shift", (78, 79), "SHIFT key with a G shaped and a square bracket"),
):
    P.part(
        f"key_{k}",
        what,
        "button",
        dict(
            w=c_(18.0, "key; its flat top 17.4"),
            d=c_(4.95, "key; its flat top 4.35"),
            h=photo(1.4, "HERO+CENC", "above the level field of the console", 0.15),
        ),
        look=dict(type="button", style="lit_ring", light="#e9d6ff", cap_color=CAPC),
        dims=dict(
            hole_w=c_(19.6, "opening in the console"),
            hole_d=c_(6.6, "opening in the console"),
            corner_r=c_(1.0, "vertical corners", 0.3),
            bracket_w=c_(2.67, "each"),
            bracket_d=c_(3.74, "each"),
        ),
        profile=dict(
            kind="solids",
            solids=[key(18.0, 4.95, 1.0, 1.4, 1, 1, 0.1, 0.5, 0.5, out=0.6)[0]]
            + [dict(xy=BR[i], h=0.03, at=[0, 0, 1.395], colour="#5d5e60") for i in ids],
            c="photo",
            src="TOP+HERO+CENC+TOPD",
            tol=0.15,
            base="the level field of the console",
        ),
        light=dict(
            colour="#e9d6ff", where="letters" + (", frame" if k == "shift" else "") + " and brackets, white with a violet tint"
        ),
        motion=PRESS(),
        refs=[("CENC", "from close by"), ("HERO", "both"), ("TOP", "both off"), ("C6", "both from behind, SHIFT lit")],
        build=["Narrow block 18.0 x 4.95 mm, 1.4 mm above the console, clear letters and brackets."],
        unknown=["press travel"],
        **RUB,
    )
P.part(
    "key_memory",
    "Key 1 to 8",
    "button",
    dict(
        w=c_(9.95, "key; its flat top 9.4"),
        d=c_(9.95, "key; its flat top 9.4"),
        h=h_(1.52, "above the level field: eight keys 1.45 to 1.70", 0.12),
    ),
    look=dict(type="button", style="lit_ring", light="#35d982", cap_color=CAPC),
    dims=dict(
        hole_w=c_(11.6, "square opening in the console"),
        corner_r=c_(1.2, "vertical corners", 0.3),
        pitch=t_(15.01, "all eight keys", 0.03),
        **RD_(8.07, 8.07, 6.46, 6.46),
    ),
    profile=dict(
        kind="solids",
        solids=key(9.95, 9.95, 1.2, 1.52, 8.07, 8.07, 0.4, 6.46, 6.46, out=0.6),
        c="photo",
        src="TOP+HERO+CLEV+CENC+CPAD",
        tol=0.15,
        base="the level field of the console",
    ),
    light=dict(colour="#35d982", where="ring and figure: green, dim when not chosen (#4f6f5e), bright on the active one"),
    motion=PRESS(),
    refs=[
        ("CLEV", "keys 1 to 3 from close by"),
        ("CENC", "keys 5 to 8"),
        ("CPAD", "all eight"),
        ("TOP", "all off"),
        ("C3", "real unit"),
    ],
    build=["Square block 9.95 mm, 1.5 mm above the console, clear ring 0.8 mm wide and clear figure."],
    unknown=["press travel"],
    **RUB,
)
P.part(
    "key_bank",
    "Sample bank key A to D",
    "button",
    dict(
        w=c_(20.6, "key; its flat top 20.0"),
        d=c_(12.6, "key; its flat top 12.0"),
        h=h_(3.0, "level top above the sloping front band at the middle of the key: four keys 2.95 to 3.08", 0.15),
    ),
    look=dict(type="button", style="lit_ring", light="#d8d2ff", cap_color=CAPC),
    dims=dict(
        opening_w=c_(21.6, "opening in the case"),
        opening_d=c_(13.6, "opening in the case"),
        opening_corner_r=c_(1.5, "opening", 0.3),
        corner_r=c_(1.2, "vertical corners", 0.3),
        pitch=t_(30.05, "all four keys", 0.05),
        **RD_(17.2, 9.15, 15.2, 7.12),
    ),
    profile=dict(
        kind="solids",
        solids=key(20.6, 12.6, 1.2, 3.0, 17.2, 9.15, 0.4, 15.2, 7.12),
        c="photo",
        src="TOP+HERO+CPAD+TOPD",
        tol=0.2,
        base="the front band at the middle of the key; the key stands upright, its top is level",
    ),
    light=dict(colour="#d8d2ff", where="ring and letter: violet-white, green, orange, red, yellow or blue by state"),
    motion=PRESS(),
    refs=[
        ("CPAD", "all four from close by"),
        ("HERO", "all four"),
        ("C4", "real unit, A green"),
        ("C5", "all red"),
        ("C2", "A orange"),
        ("B09", "off, from the side"),
    ],
    build=["Block 20.6 x 12.6 mm with a level top on the sloping band, clear ring 1.0 mm wide and clear letter."],
    unknown=["press travel"],
    **RUB,
)

# ---------------------------------------------------------------- 8. LEVER, SLIDER, KNOBS
AX = [-0.4924, 0.0, 0.8704]  # the lever leans 29.5 degrees toward MIC/GTR
RIB = [[0, 0], [2.2, 0], [2.2, 3.4]]
for i in range(27):
    s0 = 3.4 + 0.5 * i
    RIB += [[2.2, round(s0 + 0.1, 2)], [2.07, round(s0 + 0.2, 2)], [2.07, round(s0 + 0.3, 2)], [2.2, round(s0 + 0.4, 2)]]
RIB += [[2.2, 17.6], [1.9, 17.95], [0, 17.95]]
P.part(
    "lever",
    "Input lever: MIC/GTR, both, LINE & USB",
    "lever",
    dict(
        dia=t_(4.4, "rod", 0.2),
        h=photo(10.4, "TOP+HERO+CLEV", "highest point of the tip above the level field when it leans", 0.3),
    ),
    look=dict(type="switch", style="toggle lever", shape="toggle", position=0, cap_color="#c9cac8"),
    dims=dict(
        length=photo(17.95, "TOP+HERO+CLEV", "turning point to the middle of the tip", 0.8),
        lean_deg=r_(29.5, "to each side; the middle stands upright", 0.7),
        tip_dia=c_(3.8, "flat end inside the chamfer", 0.4),
        groove_pitch=r_(0.55, "fine rings over the whole length", 0.08),
        turning_point_below_field=photo(
            6.3, "TOP+HERO+CLEV", "from the place of the tip 48.46, 37.48, 47.95 in three pictures and the lean", 0.8
        ),
        tip_upright_above_desk=fd(51.02, "as drawn in the middle position; 50.3 from length and turning point", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=RIB, at=[0, 0, -6.3], axis=AX, metal=True)],
        c="photo",
        src="TOP+HERO+CLEV+REAR",
        tol=0.3,
        base="the level field of the console at the middle of the slot",
    ),
    material="aluminium or steel (est)",
    colour="#c9cac8",
    finish="bright metal with fine turned rings, plain flat tip that mirrors dark or bright",
    motion=dict(
        kind="toggle",
        axis="y",
        positions=3,
        angle_deg=r_(59, "29.5 to each side", 1.5),
        note="left (toward x = 0) MIC/GTR, middle both, right LINE & USB; the maker's pictures show MIC/GTR",
    ),
    refs=[
        ("CLEV", "rings and tip from close by"),
        ("REAR", "lean and height"),
        ("TOP", "place"),
        ("HERO", "from the front"),
        ("WALLL", "upright in the middle, real unit"),
        ("C3", "real unit"),
        ("MAN", "three positions"),
    ],
    build=[
        "Rod dia 4.4 mm with rings every 0.55 mm, chamfered end.",
        "Lean it 29.5 degrees about a point 6.3 mm below the console.",
    ],
    unknown=["the switch below it"],
)
P.part(
    "lever_mask",
    "Black sheet under the lever slot",
    "other",
    dict(w=est(24.0, "fills the slot in every position", 5.0), d=est(12.0, "fills the slot", 3.0), h=est(0.8, "thin sheet", 0.4)),
    look=dict(type="other"),
    profile=dict(
        kind="solids", solids=[dict(xy=rrect(0, 0, 24, 12, 2), h=0.8)], c="est", src="CLEV", tol=3.0, base="its lower face"
    ),
    material="black felt or soft rubber (est)",
    colour="#0f0f10",
    finish="dead matt, a little fuzzy",
    refs=[("CLEV", "dark sheet in the slot"), ("TOP", "dark sheet round the rod")],
    build=["Black sheet with a hole for the rod; it closes the slot."],
    unknown=["outline, thickness, material"],
)
SL_X, SL_Y0, SL_Y1 = 21.8, 87.85, 140.75
waist = [dict(cyl=[143.6, 12], at=[0, s * 75.43, -1.0], axis=[0, s * -0.0784, 0.9969], cut=True) for s in (-1, 1)]
P.part(
    "level_cap",
    "LEVEL slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=c_(20.0, "18.95 at the top"),
            d=c_(8.6, "7.45 at the top", 0.2),
            h=photo(7.65, "FRONT+CSLI", "body of the cap", 0.4),
            color="#4a4644",
            finish="black chrome",
            line=False,
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        top_w=t_(18.95, "upper face", 0.3),
        top_d=t_(7.45, "upper face at its ends", 0.3),
        gap_under=f_(2.5, "lower edge above the level strip", 0.4),
        top_above_strip=f_(10.15, "upper face", 0.3),
        hollow_front_rear=t_(0.7, "front and rear face are hollow in plan: this much in the middle", 0.2),
        groove_w=c_(1.18, "groove across the middle of the upper face", 0.2),
        groove_depth=est(0.45, "as on the KP3+", 0.2),
        edge_r=est(0.4, "edges", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 2.5], [0.52, 10.15]], w=20.0, d=8.6, r=0.7, round=0.3)]
        + [dict(w_, at=[0, w_["at"][1], 1.5]) for w_ in waist]
        + [dict(box=[22, 1.18, 1.0], at=[0, 0, 9.7], cut=True), dict(box=[1.2, 4.2, 7.0], at=[0, 0, -3.0], colour="#1c1b1b")],
        c="photo",
        src="TOP+CSLI+TOPD+FRONT",
        tol=0.3,
        base="the level strip of the case",
    ),
    material="plastic, black chrome plated",
    colour="#4a4644",
    finish="mirror, smoked chrome",
    motion=dict(kind="slide", axis="y", travel_mm=est(44.3, "slot length less cap depth", 1.5)),
    detail=["The same cap as on the KP3+: outline, groove and hollow faces agree."],
    refs=[
        ("CSLI", "cap and slot from close by"),
        ("WALLL", "real unit from close by"),
        ("TOP", "from above"),
        ("FRONT", "height"),
        ("TOPD", "outline and groove"),
        ("B14", "real unit"),
    ],
    build=[
        "Block 20 x 8.6 mm at the foot, 18.95 x 7.45 mm at the top, 7.65 mm high.",
        "Hollow front and rear face, radius about 72 mm.",
        "Groove 1.2 mm wide across the middle.",
        "Dark tab below it in the slot.",
    ],
    unknown=["inside"],
)
OUT = [
    [0, 0.82],
    [9.4, 0.82],
    [9.9, 1.5],
    [9.57, 9.5],
    [9.5, 10.3],
    [9.1, 11.1],
    [6.0, 12.82],
    [5.6, 12.82],
    [5.6, 12.2],
    [0, 12.2],
]
CORE = [[0, 0.82], [9.15, 0.82], [9.65, 1.5], [9.32, 9.5], [9.2, 10.15], [8.75, 10.72], [5.3, 12.3], [5.3, 12.45], [0, 12.45]]


def tooth(a0, a1, w0=0.5, w1=0.85, w2=0.5, w3=0.85):
    """one raised field between two recesses that stand at a0 and a1 degrees (0 = rear edge, clockwise)"""
    pt = lambda a, r, s: [
        round(r * math.sin(math.radians(a)) + s * math.cos(math.radians(a)), 3),
        round(-r * math.cos(math.radians(a)) + s * math.sin(math.radians(a)), 3),
    ]
    m = (a0 + a1) / 2
    return dict(
        xy=[pt(a0, 5.58, w0), pt(a0, 11, w1), pt(m, 11.6, 0), pt(a1, 11, -w3), pt(a1, 5.58, -w2), pt(m, 5.6, 0)],
        h=12.2,
        at=[0, 0, 0.82],
        within=dict(rz=[[0, 0.82], [9.4, 0.82], [9.9, 1.5], [9.57, 9.5], [9.5, 10.3], [9.1, 11.1], [6.0, 12.82], [0, 12.82]]),
    )


CHROME = dict(
    material="plastic, black chrome plated",
    colour="#575254",
    finish="mirror, smoked chrome; the round field on top has fine turned rings that show two light fans",
)
KNOB_D = dict(
    foot_dia=rd(18.8, "lower edge", 0.3),
    side_top_dia=rd(19.0, "upper end of the side", 0.3),
    shoulder_top_dia=c_(11.86, "inner end of the conical shoulder", 0.2),
    disc_dia=t_(11.2, "flat round field; 10.5 on the drawing", 0.4),
    gap_below=rd(0.82, "lower edge above the level strip", 0.2),
    side_h=rd(9.45, "lower edge to the shoulder", 0.3),
    recesses=t_(12, "about every 29 degrees counted on the encoder, so twelve", 0),
    recess_w_side=t_(1.7, "flat strip on the side", 0.3),
    recess_w_top=t_(1.0, "inner end", 0.3),
    recess_depth_side=est(0.25, "as on the KP3+ knob", 0.15),
    recess_depth_shoulder=est(0.5, "as on the KP3+ knob", 0.2),
)
KR = [
    ("TOP", "recesses and top field"),
    ("REAR", "height and side line"),
    ("C3", "real unit from close by"),
    ("WALLL", "real unit from the side"),
]
P.part(
    "knob_volume",
    "INPUT VOLUME and FX DEPTH knob, black chrome with a pointer groove",
    "knob",
    dict(dia=t_(19.8, "widest place, 1.5 mm above the case; 20.05 on the drawing", 0.25), h=fd(12.83, "above the level strip")),
    look=dict(type="knob", style="knob_pointer fluted metal", cap_color="#8c8683", body_color="#4b4346", ribs=12),
    dims=dict(
        KNOB_D,
        pointer_w=t_(1.86, "groove", 0.2),
        pointer_from=t_(0.5, "begins this far behind the middle", 0.3),
        pointer_depth=est(0.5, "sunk groove with a flat floor", 0.25),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=CORE, metal=True)]
        + [
            dict(
                tooth(
                    30 * k, 30 * k + 30, *((0.93, 0.93) if k == 0 else (0.5, 0.85)), *((0.93, 0.93) if k == 11 else (0.5, 0.85))
                ),
                metal=True,
            )
            for k in range(12)
        ]
        + [dict(box=[1.86, 6.4, 2.0], at=[0, -2.7, 11.95], cut=True, colour="#171415")],
        rz=OUT,
        c="photo",
        src="TOP+REAR+TOPD",
        tol=0.25,
        base="the level strip of the case",
    ),
    detail=[
        "The same knob as on the KP3+.",
        "Conical shoulder with twelve flat-bottomed recesses that run on down the side as shallow flat strips.",
        "At the pointer one recess is wider and runs over the top field as a groove to just past the middle.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=est(300, "usual pot; the panel has no scale", 20),
        note="shown as in the maker's straight top picture",
    ),
    mount="pushed on a shaft, hidden",
    refs=KR + [("B14", "FX DEPTH, real unit")],
    build=[
        "Turn the side line.",
        "Twelve recesses, 30 degrees apart, 1.7 mm wide on the side and 1.0 mm at the inner end.",
        "Flat field dia 11.2 with turned rings.",
        "Pointer groove 1.86 mm wide.",
    ],
    unknown=["inside"],
    **CHROME,
)
P.part(
    "knob_encoder",
    "PROGRAM/BPM encoder knob, black chrome without pointer",
    "encoder",
    dict(dia=t_(19.8, "widest place", 0.25), h=fd(12.83, "above the level strip")),
    look=dict(type="encoder", style="fluted metal", cap_color="#8c8683", body_color="#4b4346", ribs=12),
    dims=dict(KNOB_D),
    profile=dict(
        kind="solids",
        solids=[dict(rz=CORE, metal=True)] + [dict(tooth(30 * k, 30 * k + 30), metal=True) for k in range(12)],
        rz=OUT,
        c="photo",
        src="TOP+REAR+TOPD",
        tol=0.25,
        base="the level strip of the case",
    ),
    detail=["As the volume knob, without pointer: twelve equal recesses."],
    motion=dict(
        kind="rotate", axis="z", endless=True, push=True, note="turn for the program or tempo, push to change between both"
    ),
    mount="pushed on the shaft of an encoder with push switch, hidden",
    refs=[KR[0], KR[1], ("CENC", "from close by")],
    build=["As the volume knob, no pointer."],
    unknown=["inside"],
    **CHROME,
)

# ---------------------------------------------------------------- 9. FRONT WALL
FW = lambda z: round(212.6 - z / 25.75 * 1.35, 2)  # outer face of the front wall in plan, z above the bottom of the case
RW = lambda z: round(z / 31 * 1.6246, 2)  # outer face of the rear wall
KN = 18
gear = lambda r0, r1: [
    [round(r * math.cos(2 * math.pi * (k + f) / KN), 3), round(r * math.sin(2 * math.pi * (k + f) / KN), 3)]
    for k in range(KN)
    for f, r in ((0.0, r1), (0.62, r1), (0.7, r0), (0.92, r0))
]
FKZ = 8.65
P.part(
    "knob_front",
    "Front knob TRIM and VOLUME, ribbed, white pointer",
    "knob",
    dict(dia=fd(11.0, "at its foot", 0.3), h=t_(8.65, "front face before the wall", 0.4)),
    look=dict(type="knob", style="knob_pointer ribbed", cap_color="#1a1a1b", body_color="#141415", ribs=KN),
    dims=dict(
        front_dia=f_(10.2, "at the front face", 0.3),
        face_field_dia=fd(8.47, "smooth front field", 0.3),
        pointer_w=f_(1.0, "white line", 0.15),
        pointer_over_face=t_(0.8, "the line stands proud of the front face", 0.3),
        pointer_len=f_(4.7, "from the middle over the edge", 0.3),
        hole_dia=f_(13.8, "dark round opening in the wall"),
        ribs=f_(KN, "counted on the visible half and doubled", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=gear(5.05, 5.5),
                h=13.0,
                at=[0, 0, -5.0],
                within=dict(rz=[[0, -5.0], [5.5, -5.0], [5.5, 0], [5.1, 7.9], [4.75, 8.4], [0, 8.4]]),
            ),
            dict(rz=[[0, 8.0], [4.6, 8.0], [4.24, FKZ], [3.1, FKZ - 0.05], [2.95, FKZ - 0.25], [0, FKZ - 0.35]]),
            dict(box=[1.0, 4.95, 0.95], at=[0, -2.45, FKZ - 0.15], colour="#ecebe7"),
            dict(box=[1.0, 0.7, 13.6], at=[0, -5.2, -4.7], colour="#ecebe7"),
        ],
        c="photo",
        src="FRONT+TOP+FRONTD",
        tol=0.3,
        base="the front wall at the middle of the knob",
    ),
    material="plastic in two colours",
    colour="#141415",
    finish="satin black, white line",
    motion=dict(
        kind="rotate", axis="z", range_deg=est(300, "usual pot", 20), note="shown with the pointer up, as in the maker's picture"
    ),
    mount="pushed on the shaft of a pot, hidden",
    refs=[
        ("FRONT", "straight on"),
        ("FRONTD", "front view as a drawing"),
        ("C2", "TRIM from close by"),
        ("C4", "both from above"),
        ("B09", "TRIM, real unit"),
    ],
    build=[
        "Ribbed drum, 11.0 mm at the wall and 10.2 mm at the front.",
        "White line from the middle of the face over the edge and back along the side.",
        "Dark opening of 13.8 mm round it.",
    ],
    unknown=["number of ribs within 2"],
)
P.part(
    "jack",
    "6.3 mm socket: headphones and MIC/GUITAR",
    "socket",
    dict(dia=fd(10.71, "black nose", 0.12), protrude=t_(1.9, "wall to the end of the nose", 0.4)),
    look=dict(type="socket", style="jack_6_35 gold"),
    dims=dict(
        ring_outer_dia=f_(9.6, "gold ring against the black nose", 0.4),
        ring_lip_dia=f_(7.6, "step in the ring", 0.4),
        bore=est(6.4, "6.3 mm plug", 0.1),
        hole_dia=f_(11.2, "opening in the wall"),
    ),
    standard="jack-6.35-panel",
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.7, -6.0], [5.35, -6.0], [5.35, 1.75], [5.2, 1.9], [4.7, 1.9], [4.7, -6.0]]),
            dict(
                rz=[[3.2, -6.0], [4.75, -6.0], [4.75, 1.75], [4.5, 1.85], [3.7, 1.55], [3.2, 1.1], [3.2, -6.0]],
                colour="#c99a45",
                metal=True,
            ),
            dict(cyl=[6.6, 0.2], at=[0, 0, -6.0], colour="#050505"),
        ],
        c="photo",
        src="FRONT+FRONTD+TOP",
        tol=0.25,
        base="the front wall at the middle of the socket",
    ),
    material="black moulded body, gold plated ring",
    colour="#131314",
    finish="satin black, polished gold funnel",
    refs=[
        ("FRONT", "straight on"),
        ("C2", "MIC/GUITAR from close by"),
        ("B09", "MIC/GUITAR, real unit"),
        ("FRONTD", "circles of the front view"),
    ],
    build=[
        "Black sleeve dia 10.7 that ends 1.9 mm before the wall.",
        "Gold funnel from 9.6 to the 6.4 mm bore.",
        "Dark inside with bright contact springs.",
    ],
    unknown=["contacts inside"],
)
BOW = lambda x, lean=0.0: 213.98 + 1.17 - (x * x) / 1166 - lean  # front face of the door in plan, x from the middle
SCOOP = lambda x: max(0.0, math.sqrt(max(0.0, 42.1**2 - x * x)) - 37.37)
DY = 205.0
FRONTV = fillet(
    [[-50.0, 0.0], [-49.03, 19.17], [-48.9, 22.0], [48.9, 22.0], [49.03, 19.17], [50.0, 0.0]], [0.3, 0, 3.0, 3.0, 0, 0.3], 5
)
side_plan = lambda s: [[round(s * x, 2), round(BOW(x) - DY, 3)] for x in (19.35, 25, 30, 35, 40, 45, 51)] + [
    [s * 51, 3.0],
    [round(s * 19.35, 2), 3.0],
]
DOOR = [dict(xy=side_plan(s), h=22.0, within=dict(pts=FRONTV, d=60), round=0.3) for s in (-1, 1)]
LAY = [
    0,
    0.9,
    1.8,
    2.7,
    3.6,
    4.5,
    5.4,
    6.3,
    7.2,
    8.1,
    8.9,
    9.7,
    10.5,
    11.3,
    12.1,
    13.0,
    13.9,
    14.8,
    15.7,
    16.6,
    17.5,
    18.4,
    19.3,
    20.0,
    22.0,
]
XM = [round(-19.4 + 38.8 * k / 28, 3) for k in range(29)]
for a, b in zip(LAY, LAY[1:]):
    k = max(0.0, 1 - (a + b) / 40)
    face = lambda x: round(BOW(x) - k * SCOOP(x) - DY, 3)
    if 8.0 < a < 12.0:  # the slot
        for s in (-1, 1):
            X_ = [x for x in XM if x * s > 11.75]
            X_ = ([11.7 * s] + X_) if s > 0 else (X_ + [11.7 * s])
            DOOR.append(dict(xy=[[x, face(x)] for x in X_] + [[X_[-1], 3.0], [X_[0], 3.0]], h=round(b - a, 2), at=[0, 0, a]))
    else:
        DOOR.append(dict(xy=[[x, face(x)] for x in XM] + [[19.4, 3.0], [-19.4, 3.0]], h=round(b - a, 2), at=[0, 0, a]))
DOOR += [dict(box=[96, 2.0, 21.0], at=[0, 2.9, 0.3], colour="#141515")]
P.part(
    "card_door",
    "Front cover of the card slot, bowed, with a scoop and a curved slot",
    "panel",
    dict(
        w=fd(99.9, "at the bottom of the case"),
        d=t_(10.2, "1 mm behind the wall to the middle of the bow", 1.0),
        h=fd(22.0, "bottom of the case to its upper edge"),
    ),
    look=dict(type="panel"),
    dims=dict(
        top_w=fd(92.3, "straight part of the upper edge"),
        corner_r=fd(3.0, "upper corners", 0.3),
        gap=fd(0.2, "to the case all round", 0.1),
        bow_radius=t_(583, "front face in plan, as on the KP3+; checked on the straight top picture", 90),
        bow_middle_y=t_(215.15, "front face in the middle, without the scoop", 0.4),
        bow_end_y=t_(212.97, "front face 49 mm from the middle", 0.4),
        scoop=dict(
            w=fd(38.4, "between both upright edges"),
            top_z=fd(20.47, "upper end above the bottom of the case", 0.6),
            depth_bottom=b_(4.73, "in the middle at the lower edge", 0.6),
            radius_bottom=b_(42.1, "curve of the lower edge in plan", 5.0),
        ),
        slot=dict(
            w=fd(23.2, "opening"),
            z0=fd(8.09, "lower edge above the bottom of the case"),
            z1=fd(12.16, "upper edge"),
            bevel=fd(0.47, "above and below"),
        ),
    ),
    profile=dict(
        kind="solids",
        solids=DOOR,
        c="photo",
        src="TOP+FRONT+FRONTD+UB",
        tol=0.4,
        base="bottom of the case; own y counts from y = 205",
        note="the middle is built of thin layers only because the builder has no loft; the real scoop is one smooth surface that runs from the bow at z 20 to the 42 mm curve at the lower edge, between two upright edges",
    ),
    material="moulded plastic",
    colour="#1d1d1f",
    finish="satin black with a fine leather-like grain; thin rounded upper lip",
    detail=[
        "A card sign is sunk into its left half: leave the zone blank.",
        "The slot follows the curve of the scoop.",
        "The same piece as on the KP3+: outline, scoop and slot agree on the drawings.",
    ],
    refs=[
        ("FRONT", "straight on"),
        ("B09", "with a card in the slot"),
        ("C2", "right half and scoop, real unit"),
        ("UB", "bow and scoop from below"),
        ("C4", "from above"),
        ("FRONTD", "front view as a drawing"),
    ],
    build=[
        "Plate with a bowed front (radius 583 mm) and rounded upper corners.",
        "Loft the scoop: at z 20 the bow itself, at the lower edge a 42 mm arc 4.7 mm deep.",
        "Cut the 23.2 x 4 mm slot through the scoop.",
    ],
    unknown=["inside, how it is held"],
)
P.part(
    "card_socket",
    "SD card socket behind the slot",
    "socket",
    dict(
        w=est(27.8, "usual socket for full size SD cards", 1.0),
        hgt=est(3.2, "usual socket", 0.5),
        protrude=est(0.0, "lies 8 mm behind the front face", 0.1),
    ),
    look=dict(type="socket", style="sd_card"),
    standard="sd-card",
    dims=dict(mouth_w=est(24.4, "an SD card is 24 mm wide", 0.4), mouth_h=est(2.5, "an SD card is 2.1 mm thick", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rrect(0, 0, 27.8, 3.2, 0.3),
                holes=[rrect(0, 0, 24.4, 2.4, 0.2)],
                h=28.0,
                at=[0, 0, -28.0],
                colour="#b9b9b6",
                metal=True,
            ),
            dict(box=[27.0, 3.0, 0.3], at=[0, 0, -20.0], colour="#050505"),
        ],
        c="est",
        src="FRONT",
        tol=1.5,
        base="its front edge, 8 mm behind the wall",
    ),
    material="sheet steel cover, black plastic",
    colour="#b9b9b6",
    finish="bright metal in the dark",
    refs=[("FRONT", "bright contacts seen through the slot"), ("B09", "a card in the slot")],
    build=["Flat metal box right behind the slot."],
    unknown=["exact model"],
)


# ---------------------------------------------------------------- 10. REAR WALL. Own axes: x to the right as seen from behind, y down, height out of the wall
def rca(colour, name):
    return dict(
        kind="solids",
        solids=[
            dict(cyl=[10.0, 0.3], at=[0, 0, -1.6], colour="#141414"),
            dict(
                rz=[[3.15, -1.5], [4.15, -1.5], [4.15, 3.2], [3.9, 3.5], [3.3, 3.5], [3.15, 3.35], [3.15, -1.5]],
                colour="#c1a062",
                metal=True,
            ),
            dict(rz=[[1.75, -1.0], [3.2, -1.0], [3.2, 2.75], [2.4, 2.75], [1.75, 2.3], [1.75, -1.0]], colour=colour),
            dict(cyl=[3.6, 0.1], at=[0, 0, -1.0], colour="#1a1510"),
        ],
        c="photo",
        src="REAR+TOP+REARD+C6",
        tol=0.3,
        base="the rear wall at the middle of the socket",
    )


for side, colour, what in (("r", "#b4243a", "red"), ("l", "#ecebea", "white")):
    P.part(
        f"rca_{side}",
        f"RCA socket, {what} ({'right' if side == 'r' else 'left'})",
        "socket",
        dict(dia=rd(8.3, "barrel"), protrude=t_(3.5, "wall to the end of the barrel", 0.4)),
        look=dict(type="socket", style="rca_red" if side == "r" else "rca_white"),
        standard="rca-panel",
        dims=dict(
            ring_inner_dia=rd(6.3, "rim of the barrel"),
            bore=rd(3.5, "hole for the pin"),
            base_dia=rd(10.0, "dark base in the wall"),
            hole_dia=rd(11.2, "opening in the wall"),
            spacing=rd(14.0, "L to R; the pairs stand 28.7 mm apart (L to L)", 0.1),
        ),
        profile=rca(colour, what),
        material=f"gold plated barrel, {what} plastic inside",
        colour="#c1a062",
        finish=f"polished gold, {what} insert set back 0.7 mm",
        detail=["The dark opening round the barrel has a small notch at the top."],
        refs=[
            ("REAR", "straight on"),
            ("C6", "from close by, real unit"),
            ("REARD", "circles of the rear view"),
            ("TOP", "how far it sticks out"),
            ("B08", "real unit"),
        ],
        build=[
            "Gold tube dia 8.3 with a rounded rim.",
            "Coloured insert with a 3.5 mm hole.",
            "Dark gap to the 11.2 mm opening.",
        ],
        unknown=["contacts inside"],
    )
PINA = [(-90 + 45 * k) for k in range(5)]
PIN = [[round(3.75 * math.sin(math.radians(a)), 3), round(3.75 * math.cos(math.radians(a)), 3), a] for a in PINA]
P.part(
    "din",
    "MIDI socket, 5 pin DIN, all black",
    "socket",
    dict(dia=r_(17.6, "black round face", 0.4), protrude=est(0.0, "its face lies about 2 mm inside the wall", 0.6)),
    look=dict(type="socket", style="din"),
    standard="din-5-180",
    dims=dict(
        hole_dia=r_(18.0, "round opening in the wall with a small bevel", 0.3),
        collar_dia=rd(14.01, "raised collar round the insert"),
        insert_dia=rd(11.8, "black insert, set back"),
        face_below_wall=photo(
            2.2, "C6", "white wall edge visible below the face on a real unit; judged against the 18 mm hole", 0.7
        ),
        pin_circle=est(7.5, "DIN 41524", 0.3),
        notch=dict(w=r_(3.4, "at the top, for the plug", 0.3), d=r_(2.8, "at the top", 0.4)),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [5.9, -8.0],
                    [8.8, -8.0],
                    [8.8, -2.5],
                    [8.6, -2.3],
                    [7.0, -2.3],
                    [7.0, -2.0],
                    [6.7, -1.8],
                    [5.9, -1.8],
                    [5.9, -8.0],
                ]
            ),
            dict(cyl=[11.8, 1.5], at=[0, 0, -6.4], colour="#161617"),
            dict(box=[3.4, 2.8, 3.0], at=[0, -5.6, -4.7], colour="#050505"),
        ]
        + [dict(cyl=[1.5, 0.05], at=[x, y, -4.9], colour="#8d8f90") for x, y, a in PIN]
        + [
            dict(box=[0.8, 1.7, 0.05], at=[round(x * 1.3, 3), round(y * 1.3, 3), -4.9], turn=-a, colour="#030303")
            for x, y, a in PIN
        ],
        c="photo",
        src="REAR+REARD+C6",
        tol=0.6,
        base="the rear wall at the middle of the socket",
    ),
    material="black plastic",
    colour="#1a1a1b",
    finish="satin black; bright contacts deep in the five holes",
    detail=[
        "All black: the KP3+ has a bright metal ring here.",
        "Every pin hole has a slot that points outward.",
        "Below the face a narrow bright metal lug shows on a real unit.",
    ],
    refs=[
        ("REAR", "both sockets straight on"),
        ("C6", "both from close by, real unit"),
        ("B08", "real unit"),
        ("REARD", "circles and insert"),
    ],
    build=[
        "Black round face 2.2 mm inside the 18 mm opening.",
        "Raised collar 14.0 mm, insert 11.8 mm set back 3 mm with five holes on a half circle.",
        "Notch 3.4 mm wide at the top.",
    ],
    unknown=["depth of face and insert within 0.7 mm"],
)
UO = [[-6.02, 5.59], [-6.02, -5.59], [6.02, -5.59], [6.02, 5.59]]
UI = fillet([[-4.2, 3.85], [-4.2, -2.3], [-2.65, -3.85], [2.65, -3.85], [4.2, -2.3], [4.2, 3.85]], 0.3, 2)
P.part(
    "usb_b",
    "USB socket type B",
    "socket",
    dict(
        w=rd(12.05, "metal shell"),
        hgt=rd(11.19, "metal shell"),
        protrude=est(0.0, "its frame lies about 0.8 mm inside the wall", 0.5),
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    dims=dict(
        mouth_w=rd(8.45, "opening in the shell", 0.2),
        mouth_h=rd(7.8, "opening in the shell", 0.2),
        tongue_w=rd(5.6, "contact block", 0.3),
        tongue_h=rd(3.2, "contact block", 0.3),
        hole_w=rd(13.0, "opening in the wall"),
        hole_h=rd(12.5, "opening in the wall"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=UO, holes=[UI], h=0.6, at=[0, 0, -1.4], colour="#c6c4bf", metal=True),
            dict(xy=UO, h=0.3, at=[0, 0, -8.0], colour="#060606"),
            dict(xy=UO, holes=[UI], h=6.4, at=[0, 0, -7.8], colour="#0d0d0e"),
            dict(box=[5.6, 3.2, 5.5], r=0.2, at=[0, -0.1, -7.7], colour="#2a2a2c"),
        ],
        c="photo",
        src="REAR+REARD+C6",
        tol=0.4,
        base="the rear wall at the middle of the socket",
    ),
    material="tinned steel shell, black insert",
    colour="#c6c4bf",
    finish="flat bright metal frame round a black mouth with cut upper corners",
    refs=[("REAR", "straight on"), ("C6", "from close by, real unit"), ("REARD", "outlines of the rear view")],
    build=["Metal plate 12 x 11.2 mm with the B shaped mouth, 0.8 mm inside the wall.", "Contact block set back in the dark."],
    unknown=["depth of the contact block"],
)
P.part(
    "dc_in",
    "DC 9 V socket",
    "socket",
    dict(dia=rd(8.0, "nose", 0.2), protrude=est(0.0, "about flush with the wall", 0.5)),
    look=dict(type="socket", style="dc"),
    dims=dict(mouth_dia=rd(5.91, "mouth", 0.2), pin_dia=r_(1.6, "pin", 0.5), hole_dia=rd(9.51, "opening in the wall")),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [2.95, -7.0],
                    [4.6, -7.0],
                    [4.6, -1.2],
                    [4.0, -1.2],
                    [4.0, -0.3],
                    [3.8, -0.1],
                    [3.2, -0.1],
                    [2.95, -0.3],
                    [2.95, -7.0],
                ]
            ),
            dict(cyl=[6.0, 0.3], at=[0, 0, -7.0], colour="#050505"),
            dict(rz=[[0, -7.0], [0.8, -7.0], [0.8, -1.8], [0.5, -1.4], [0, -1.4]], colour="#cfcac0", metal=True),
        ],
        c="photo",
        src="REAR+REARD",
        tol=0.4,
        base="the rear wall at the middle of the socket",
    ),
    material="black plastic, metal pin",
    colour="#17171a",
    finish="satin black",
    detail=["Centre pin is positive (sign above the socket)."],
    refs=[("REAR", "straight on"), ("C6", "with the plug in"), ("B08", "real unit"), ("REARD", "circles of the rear view")],
    build=["Round black nose in a 9.5 mm opening, pin in the middle."],
    unknown=["plug size (inner and outer diameter) is not stated"],
)
P.part(
    "slide_switch",
    "CONNECTION switch, DIRECT or SEND",
    "switch",
    dict(w=rd(3.0, "knob"), hgt=rd(3.0, "knob"), h=photo(1.9, "TOP+C6", "knob before the wall", 0.4)),
    look=dict(type="switch", style="slide", shape="slide", position=0),
    dims=dict(
        hole_w=rd(6.0, "opening in the wall"),
        hole_h=rd(4.0, "opening in the wall"),
        travel=est(2.0, "opening less knob, a little play", 0.5),
        ribs=photo(4, "C6+REAR", "upright ribs on the knob", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[2.9, 2.9, 4.0], r=0.2, at=[0, 0, -2.4])]
        + [dict(box=[0.4, 2.9, 0.4], at=[x, 0, 1.5]) for x in (-1.2, -0.4, 0.4, 1.2)]
        + [dict(box=[7.0, 5.0, 0.4], at=[1.06, 0, -3.4], colour="#55575a", metal=True)],
        c="photo",
        src="REAR+REARD+C6",
        tol=0.3,
        base="the rear wall at the middle of the knob",
    ),
    material="black plastic",
    colour="#1c1c1d",
    finish="satin; bright metal shows beside it",
    motion=dict(kind="slide", axis="x", positions=2, note="shown at DIRECT, as drawn"),
    refs=[("REAR", "straight on"), ("C6", "from close by, real unit"), ("REARD", "opening and knob")],
    build=["Ribbed knob 3 x 3 mm in a 6 x 4 mm opening."],
    unknown=["travel"],
)
P.part(
    "power",
    "Power switch cap",
    "switch",
    dict(w=rd(12.31, "cap"), hgt=rd(7.0, "cap"), h=t_(5.8, "front face before the wall, shown off (out)", 0.5)),
    look=dict(type="switch", style="push", cap_color="#1e1e1f"),
    dims=dict(hole_w=rd(13.91, "opening in the wall"), hole_h=rd(8.6, "opening in the wall"), edge_r=rd(0.3, "edges", 0.1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -6.0], [0, 5.5], [0.3, 5.8]], w=12.31, d=7.0, r=0.4),
            dict(box=[15.0, 9.6, 0.4], at=[0, 0, -6.4], colour="#060606"),
        ],
        c="photo",
        src="REAR+REARD+TOP",
        tol=0.4,
        base="the rear wall at the middle of the cap",
    ),
    material="plastic",
    colour="#1e1e1f",
    finish="satin black",
    motion=dict(kind="press", axis="z", travel_mm=est(2.5, "push switch, held for a moment to switch off", 1.0)),
    refs=[
        ("REAR", "straight on"),
        ("C6", "from close by, real unit"),
        ("B08", "real unit"),
        ("TOP", "how far it sticks out"),
        ("MAN", "press to switch on, hold to switch off"),
    ],
    build=["Block 12.3 x 7 mm, edges 0.3 mm, 0.8 mm dark gap to the opening."],
    unknown=["travel"],
)
SCREW = lambda r, h, col: dict(
    kind="solids",
    solids=[
        dict(
            rz=[
                [0, 0],
                [r, 0],
                [r, round(h * 0.35, 2)],
                [round(r * 0.88, 2), round(h * 0.72, 2)],
                [round(r * 0.55, 2), round(h * 0.95, 2)],
                [0, h],
            ]
        )
    ]
    + cross(round(r * 1.15, 2), 0.85, round(h * 0.35, 2)),
    c="photo",
    src="REAR+C6",
    tol=0.3,
    base="the wall under the head",
)
P.part(
    "screw_rear",
    "Silver screw in the rear wall: two between the RCA sockets, one for ground",
    "screw",
    dict(dia=rd(6.19, "head; 5.9 on the picture", 0.35), h=photo(1.7, "C6+TOP", "head before the wall", 0.4)),
    look=dict(type="other"),
    dims=dict(cross_len=r_(3.4, "cross recess", 0.4), cross_w=r_(0.85, "cross recess", 0.2)),
    profile=SCREW(3.0, 1.7, "#cfccc6"),
    material="nickel plated steel",
    colour="#cfccc6",
    finish="bright metal",
    detail=["All three are silver; the upper two are black on the KP3+."],
    refs=[("REAR", "all three"), ("C6", "both upper ones, real unit"), ("REARD", "places")],
    build=["Low round head with a cross recess, bright."],
)

# ---------------------------------------------------------------- 11. UNDERSIDE
bx, by = 104.61, 106.425
BP = (
    [[round(X - bx, 3), round(Y(y) - by, 3)] for X, y in ((2.66, 2.05), (206.56, 2.05), (206.56, 208.46))]
    + [
        [round(105 + x - bx, 3), round(Y(208.46) - by - d, 3)]
        for x, d in ((13.0, 0), (9.5, 0.38), (6.0, 0.68), (2.0, 0.88), (-2.0, 0.88), (-6.0, 0.68), (-9.5, 0.38), (-13.0, 0))
    ]
    + [[round(2.66 - bx, 3), round(Y(208.46) - by, 3)]]
)
BPO = fillet(BP, [2.5, 2.5, 2.5] + [0] * 8 + [2.5], 5)
SWX, SWY = 159.3, 176.45
sx_, sy_ = round(SWX - bx, 3), round(SWY - by, 3)
P.part(
    "bottom_plate",
    "Bottom plate, bare metal, with a round dish for the MIC/GUITAR switch",
    "plate",
    dict(
        w=b_(203.9, "corner to corner", 0.8),
        d=b_(206.4, "rear to front edge", 0.8),
        h=est(1.0, "usual sheet of such a plate", 0.3),
    ),
    look=dict(type="other"),
    dims=dict(
        corner_r=b_(2.5, "corners", 0.7),
        gap=b_(0.9, "dark gap to the case all round", 0.5),
        dish=dict(
            outer_dia=b_(17.3, "upper edge of its rounded wall; 15.1 drawn", 1.0),
            inner_dia=b_(12.7, "flat floor; 11.9 drawn", 0.6),
            depth=est(2.0, "judged by its shadow", 0.8),
            slot_w=b_(3.8, "opening for the switch, left to right", 0.4),
            slot_d=b_(6.0, "opening for the switch, rear to front", 0.4),
            x=b_(SWX, "middle"),
            y=b_(SWY, "middle"),
        ),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=BPO, holes=[ring_pts(sx_, sy_, 8.65, 40)], h=1.0),
            dict(
                rz=[[8.7, 0], [8.0, 0.35], [6.75, 1.65], [6.35, 2.0], [6.35, 3.0], [6.9, 2.9], [8.7, 1.0], [8.7, 0]],
                at=[sx_, sy_, 0],
            ),
            dict(xy=ring_pts(0, 0, 6.4, 40), holes=[rrect(0, 0, 3.8, 6.0, 0.4)], h=1.0, at=[sx_, sy_, 2.0]),
        ],
        c="photo",
        src="UB",
        tol=0.6,
        base="lower edge of the case, flush",
    ),
    material="zinc plated or galvanised steel sheet (est)",
    colour="#bcc2ca",
    finish="bare, light blue-grey metal, very fine even grain",
    refs=[
        ("UB", "straight from below"),
        ("FRONTD", "the dish with its switch, drawn beside the front view"),
        ("MAN", "what the switch does"),
    ],
    build=[
        "Flat plate flush with the edge of the case.",
        "Press a round dish 2 mm deep at x 159.3, y 176.5 with a 3.8 x 6 mm slot in its floor.",
        "Four corner screws, four feet, one pressed lug, one label.",
    ],
    unknown=["sheet thickness", "depth of the dish"],
)
P.part(
    "input_switch",
    "MIC/GUITAR switch in the dish of the underside",
    "switch",
    dict(w=b_(3.4, "body seen in the slot", 0.5), d=est(9.0, "body behind the slot", 2.0), h=est(1.2, "body", 0.5)),
    look=dict(type="switch", style="slide", shape="slide", position=0),
    dims=dict(knob_w=b_(1.9, "light knob", 0.5), knob_d=b_(1.7, "light knob", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[5.5, 9.0, 1.0], colour="#4a3a33"),
            dict(box=[1.9, 1.7, 0.9], at=[0, 0.3, 1.0], colour="#e2ded2"),
            dict(box=[1.7, 1.2, 0.3], at=[0, -1.7, 1.0], colour="#8b8d90", metal=True),
        ],
        c="photo",
        src="UB",
        tol=0.6,
        base="the upper face of the dish floor",
    ),
    material="brown plastic body, cream knob, metal",
    colour="#4a3a33",
    finish="satin",
    motion=dict(
        kind="slide",
        axis="y",
        positions=2,
        note="toward the rear GUITAR (high impedance), toward the front MIC, as the signs on the label show; the photo shows it in the middle of the slot",
    ),
    refs=[("UB", "seen through the slot"), ("FRONTD", "drawn from below"), ("MAN", "(Guitar)/(Microphone) switch on the bottom")],
    build=["Small slide switch behind the slot; moved with a pen."],
    unknown=["model, exact place of the knob in both positions"],
)
P.part(
    "foot",
    "Round rubber foot with a hole",
    "foot",
    dict(dia=b_(22.6, "22.0 drawn", 0.5), h=fd(2.5, "under the case", 0.1)),
    look=dict(type="foot"),
    dims=dict(hole_dia=b_(2.9, "hole in the middle", 0.5), edge_r=est(0.4, "edge", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[1.45, 0], [10.9, 0], [11.3, 0.4], [11.3, 2.5], [1.45, 2.5], [1.45, 0]])],
        c="photo",
        src="UB+FRONTD",
        tol=0.3,
        base="the desk",
    ),
    material="black foam rubber, glued on (est)",
    colour="#1c1c1e",
    finish="matt, smooth",
    refs=[("UB", "all four"), ("FRONTD", "height and place"), ("FRONT", "seen under the case")],
    build=["Disc 22.6 x 2.5 mm with a 2.9 mm hole."],
    unknown=[],
)
P.part(
    "screw_bottom",
    "Corner screw of the bottom plate, silver",
    "screw",
    dict(dia=b_(6.0, "head; 6.2 drawn", 0.3), h=fd(1.7, "pan head, lower than the feet", 0.3)),
    look=dict(type="other"),
    dims=dict(cross_len=b_(3.2, "cross recess", 0.5), cross_w=b_(0.8, "cross recess", 0.3)),
    profile=dict(SCREW(3.0, 1.7, "#cbc9c4"), src="UB", base="the bottom plate"),
    material="nickel plated steel",
    colour="#cbc9c4",
    finish="bright metal",
    refs=[("UB", "all four from below"), ("FRONT", "seen under the corners")],
    build=["Pan head with a cross recess."],
)
P.part(
    "lug",
    "Pressed lug at the rear of the bottom plate",
    "other",
    dict(
        w=b_(2.6, "outside", 0.5), d=b_(7.0, "outside", 0.8), h=est(1.0, "pressed out of the sheet, open on both long sides", 0.5)
    ),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[-3.5, 0], [-2.4, 1.0], [2.4, 1.0], [3.5, 0], [2.6, 0], [2.1, 0.45], [-2.1, 0.45], [-2.6, 0]], d=2.6, turn=90
            )
        ],
        c="photo",
        src="UB",
        tol=0.5,
        base="the bottom plate",
    ),
    material="the sheet of the bottom plate",
    colour="#aeb6bc",
    finish="bare metal",
    refs=[("UB", "at the rear edge, in the middle"), ("SPEC", "not mentioned in the text")],
    build=["Small bridge pressed out of the plate."],
    unknown=["height, purpose"],
)
P.part(
    "type_label",
    "Type label",
    "label",
    dict(w=b_(81.9, "sticker", 0.6), d=b_(21.3, "sticker", 0.4), h=est(0.1, "sticker", 0.05)),
    look=dict(type="label"),
    dims=dict(
        corner_r=b_(1.5, "corners", 0.5),
        switch_field_w=b_(5.95, "grey field at its left end with the signs for the switch", 0.4),
        serial_field=dict(w=b_(21.9, "grey field", 0.5), d=b_(5.6, "grey field", 0.4)),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rrect(0, 0, 81.9, 21.3, 1.5), h=0.1),
            dict(
                xy=[[-40.95, -9.2], [-39.5, -10.65], [-35.0, -10.65], [-35.0, 10.65], [-39.5, 10.65], [-40.95, 9.2]],
                h=0.02,
                at=[0, 0, 0.1],
                colour="#c9c1c0",
            ),
            dict(box=[21.9, 5.6, 0.02], at=[round(40.95 - 10.95, 2), round(-10.65 + 2.8, 2), 0.1], colour="#c9c1c0"),
        ],
        c="photo",
        src="UB",
        tol=0.5,
        base="the bottom plate; x to the right as seen from below with the front edge down",
    ),
    material="printed plastic film",
    colour="#1c1c22",
    finish="satin black, silver-grey fields and print",
    printed=dict(
        where="on the label, read with the front edge of the unit down",
        colour="#cfc8c7",
        lines=[
            "grey field on the left, black signs from top to bottom: guitar, two corner lines toward the switch, microphone",
            "MODEL: KPV",
            "AC ADAPTER DC9V (centre positive sign)  Use only the AC ADAPTER that is included with this product.",
            "FCC part 15 note in three lines",
            "CAN ICES-003 B / NMB-003 B",
            "MADE IN CHINA",
            "DESIGNED AND ENGINEERED BY KORG INC., JAPAN",
        ],
        leave_blank=[
            "maker logo in the upper left corner",
            "approval marks (UKCA, CE, bin, RCM, 10 in a ring) in the upper middle",
            "serial number in the grey field, upper right corner",
        ],
    ),
    refs=[("UB", "all words"), ("MAN", "signs for guitar and microphone")],
    build=["Black sticker with rounded corners, grey field left and upper right."],
    unknown=["stuck on by hand: its place may differ by some mm on another unit"],
)

# ---------------------------------------------------------------- 12. LOOSE PART
P.part(
    "adapter",
    "AC adapter, 9 V DC, with cable",
    "other",
    dict(
        w=est(46, "no size is stated; judged beside the unit", 8),
        d=est(76, "no size is stated", 12),
        h=est(32, "no size is stated", 8),
    ),
    look=dict(type="other"),
    dims=dict(plug_dia=photo(9.3, "C6", "black plug with its long bend relief against the 9.5 mm opening", 1.0)),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[2.0, 0], [0, 3], [0, 28], [2.0, 32]], w=46, d=76, r=5)],
        c="est",
        src="B05",
        tol=12,
        base="the desk",
    ),
    material="black plastic",
    colour="#1a1a1b",
    finish="fine matt grain",
    refs=[
        ("B05", "European version with cable and ferrite ring"),
        ("C6", "plug in the socket"),
        ("SPEC", "in the box: AC adapter, quick start guide"),
    ],
    build=["Loose part, not built into the unit."],
    unknown=["size, cable length; the shape differs by country"],
)

# ---------------------------------------------------------------- 13. PLACES: case and underside
P.place("upper_case", "upper_case", 105, 106.3, 2.5)
P.place("top_cover", "top_cover", 105, 106.45, round(TOPZ - 2.35, 2), parent="upper_case")
P.place("console", "console", CX, CY, TOPZ, parent="upper_case")
P.place("bottom_plate", "bottom_plate", bx, by, 2.5, parent="upper_case")
for n, x, y in (
    ("rear_left", 18.7, 19.1),
    ("rear_right", 190.6, 19.1),
    ("front_left", 18.7, 194.2),
    ("front_right", 190.6, 194.2),
):
    P.place(
        "foot",
        f"foot_{n}",
        b_(x, "middle of the foot", 0.6),
        b_(y, "middle of the foot; glued on by hand", 0.7),
        0,
        parent="bottom_plate",
    )
for n, x, y, r in (
    ("rear_left", 7.0, 8.1, 12),
    ("rear_right", 202.3, 8.1, 40),
    ("front_left", 7.0, 205.4, 63),
    ("front_right", 202.3, 205.4, 25),
):
    P.place(
        "screw_bottom",
        f"screw_bottom_{n}",
        b_(x, "middle of the head"),
        b_(y, "middle of the head"),
        2.5,
        axis=(0, 0, -1),
        rot=r,
        parent="bottom_plate",
        note="turned anyhow",
    )
P.place("lug", "lug", b_(104.5, "middle"), b_(10.7, "middle"), 2.5, axis=(0, 0, -1), parent="bottom_plate")
P.place(
    "type_label",
    "type_label",
    b_(104.3, "middle of the sticker", 1.0),
    b_(177.25, "middle of the sticker", 0.8),
    2.5,
    axis=(0, 0, -1),
    parent="bottom_plate",
)
P.place(
    "input_switch",
    "input_switch",
    b_(SWX, "middle of the slot"),
    b_(SWY, "middle of the slot"),
    6.7,
    axis=(0, 0, -1),
    parent="bottom_plate",
    note="behind the dish floor, 3 mm above the underside",
)
P.place("pad_frame", "pad.frame", RX, RY, 36.65, parent="console")
P.put(
    "touch_glass",
    "pad.touch",
    (h_(104.93, "middle of the field", 0.3), h_(119.25, "middle of the field", 0.4)),
    "pad",
    "Touch pad: x and y drive the effect, sampler and MIDI, two fingers",
    on="pad",
    manual_ref="Touch pad",
)
P.place("pad_cells", "pad.cells", FX, FY, 32.95, parent="console")
P.place("window_sheet", "window_sheet", 105.1, 36.77, 35.3, parent="console")
P.put(
    "display",
    "display.main",
    (t_(105.1, "middle of the window"), t_(DISPY, "middle of the dark face", 0.3)),
    "display",
    "Program name, tempo and settings, four digits",
    on="console",
    h_seat=-3.85,
    manual_ref="Display",
)
P.put(
    "mode_lamp",
    "display.prog",
    (c_(WINX["prog"][0], "middle of the window"), c_(WINX["prog"][1], "middle of the window")),
    "display",
    "PROG lamp: the display shows the program",
    on="console",
    h_seat=-3.32,
    label="PROG",
    manual_ref="PROG",
)
P.put(
    "mode_lamp",
    "display.bpm",
    (c_(WINX["bpm"][0], "middle of the window"), c_(WINX["bpm"][1], "middle of the window")),
    "display",
    "BPM lamp: the display shows the tempo",
    on="console",
    h_seat=-3.32,
    label="BPM",
    manual_ref="BPM",
)
P.put(
    "peak_lamp",
    "input.peak",
    (c_(WINX["peak"][0], "middle of the window"), c_(WINX["peak"][1], "middle of the window")),
    "input",
    "PEAK lamp: green, yellow, red",
    on="console",
    h_seat=-3.3,
    label="PEAK",
    manual_ref="PEAK",
)

# ---------------------------------------------------------------- 14. PLACES: controls of the top
ctr = "middle of the control"
for n, part, x, y, a, lab, sub, name in (
    ("volume", "knob_volume", 21.5, 31.85, 150, "INPUT VOLUME", None, "Input volume"),
    ("fx_depth", "knob_volume", 21.5, 62.0, 150, "FX DEPTH", None, "Effect depth, balance of dry and effect"),
    ("program", "knob_encoder", 188.55, 31.85, 0, "PROGRAM", "BPM", "Program or tempo, push to change between both"),
):
    P.put(
        part,
        f"{'input' if n == 'volume' else 'fx' if n == 'fx_depth' else 'program'}.{n}",
        (
            t_(x, "middle of the control; seven solved pictures together", 0.3),
            t_(y, "middle of the control; seven solved pictures together, drawing 0.4 less", 0.4),
        ),
        "input" if n == "volume" else "fx" if n == "fx_depth" else "program",
        name,
        label=lab,
        manual_ref=lab,
        angle_deg=a,
        **(dict(sublabel=sub) if sub else {}),
    )
P.put(
    "level_cap",
    "fx.level",
    (
        t_(21.55, ctr, 0.3),
        t_(136.7, "as in the maker's straight top picture; close-ups and real photos show it in the middle", 0.3),
    ),
    "fx",
    "Level of the sample; gate TIME; with SHIFT FX RELEASE and gate SPEED",
    label="LEVEL",
    sublabel="FX RELEASE",
    manual_ref="LEVEL",
    slot=dict(x=SL_X, y0=SL_Y0, y1=SL_Y1, w=3.0, outer_w=4.0, bevel=0.5, corner_r=0.6),
)
P.put(
    "lever",
    "input.select",
    (t_(LEVX, "middle of the slot"), t_(LEVY, "middle of the slot")),
    "input",
    "Input select: MIC/GTR, both, LINE & USB",
    on="console",
    label="INPUT SELECT",
    side_labels=["MIC/GTR", "LINE & USB"],
    manual_ref="INPUT SELECT",
)
P.place("lever_mask", "lever_mask", LEVX, LEVY, 34.0, parent="console")
KEYS = [
    (
        "fx.hold",
        "key_wide",
        21.75,
        157.0,
        "HOLD",
        "GATE",
        "fx",
        "Hold the effect after the finger leaves the pad; GATE with SHIFT",
    ),
    ("tempo.tap", "key_tap", 188.35, 62.42, "TAP/RANGE", "ALIGN", "tempo", "Tap tempo, range; ALIGN with SHIFT"),
    ("tempo.auto_bpm", "key_small", 188.35, 92.5, "AUTO BPM", None, "tempo", "Automatic tempo detection"),
    ("pad.motion", "key_small", 188.35, 112.5, "PAD MOTION", "REVERSE", "pad", "Pad motion recording; REVERSE with SHIFT"),
    ("fx.mute", "key_small", 188.35, 132.45, "MUTE", "STOP", "fx", "Mute the dry sound; STOP with SHIFT"),
    (
        "sampler.sampling",
        "key_wide",
        188.25,
        157.3,
        "SAMPLING/OVERDUB",
        "RESAMPLING",
        "sampler",
        "Sampling and overdub; RESAMPLING with SHIFT",
    ),
]
for i, part, x, y, lab, sub, sec, name in KEYS:
    P.put(
        part, i, (t_(x, ctr, 0.3), t_(y, ctr, 0.3)), sec, name, label=lab, manual_ref=lab, **(dict(sublabel=sub) if sub else {})
    )
for i, y, lab, name in (
    ("write", 32.3, "WRITE", "Write a setting"),
    ("shift", 41.37, "SHIFT", "Shift: held for the second functions, printed in frames"),
):
    P.put(f"key_{i}", f"program.{i}", (t_(153.64, ctr), t_(y, ctr)), "program", name, on="console", label=lab, manual_ref=lab)
SUBS = ["MIC/GTR", "LINE & USB", "SAMPLE", "CARD", "MIDI", "PAD LED", "GLOBAL", "MODE"]
for k, (x, sub) in enumerate(zip(KX, SUBS)):
    P.put(
        "key_memory",
        f"program.memory_{k + 1}",
        (t_(x, ctr), t_(KY, ctr)),
        "program",
        f"Program memory {k + 1}; with SHIFT: {'FX TARGET ' if k < 3 else ''}{sub}",
        on="console",
        label=str(k + 1),
        sublabel=sub,
        group_label="PROGRAM MEMORY",
        manual_ref="PROGRAM MEMORY",
    )
for k, n in enumerate("ABCD"):
    P.put(
        "key_bank",
        f"sampler.bank_{n.lower()}",
        (t_(round(59.95 + 30.05 * k, 2), ctr), t_(194.15, ctr, 0.2)),
        "sampler",
        f"Sample bank {n}; EDIT with SHIFT",
        label=n,
        sublabel="EDIT",
        group_label="SAMPLE BANK",
        tilt_deg=-LEAN,
        manual_ref="SAMPLE BANK",
    )

# ---------------------------------------------------------------- 15. PLACES: front and rear wall
P.put(
    "jack",
    "front.phones",
    (fd(16.93, "middle of the bore"), fd(17.91, "middle of the bore")),
    "front",
    "Headphones, 6.3 mm stereo",
    face="front",
    face_y=FW(15.4),
    manual_ref="Headphones",
    note="its sign stands above it on the front band of the top, not on the wall",
)
P.put(
    "jack",
    "front.mic_guitar",
    (fd(193.09, "middle of the bore"), fd(17.91, "middle of the bore")),
    "front",
    "Microphone or guitar, 6.3 mm, balanced for the microphone",
    face="front",
    face_y=FW(15.4),
    manual_ref="Microphone/Guitar",
    note="its sign stands above it on the front band of the top, not on the wall",
)
P.put(
    "knob_front",
    "front.volume",
    (fd(35.04, ctr), fd(17.71, ctr)),
    "front",
    "Output and headphone volume",
    face="front",
    face_y=FW(15.2),
    manual_ref="VOLUME",
    note="its word VOLUME stands above it on the front band of the top, not on the wall",
)
P.put(
    "knob_front",
    "front.trim",
    (fd(174.97, ctr), fd(17.71, ctr)),
    "front",
    "Microphone and guitar trim",
    face="front",
    face_y=FW(15.2),
    manual_ref="TRIM",
    note="its word TRIM stands above it on the front band of the top, not on the wall",
)
P.place("card_door", "card_door", 105, DY, 2.5, parent="upper_case")
P.put(
    "card_socket",
    "front.card",
    (fd(105.0, "middle of the slot"), fd(12.62, "middle of the slot")),
    "front",
    "SD card slot, SD and SDHC to 32 GB",
    face="front",
    face_y=203.5,
    manual_ref="SD card slot",
)
for i, part, lab, grp, name in (
    ("out_r", "rca_r", "R", "LINE OUT", "Line out, right"),
    ("out_l", "rca_l", "L", "LINE OUT", "Line out, left"),
    ("in_r", "rca_r", "R", "LINE IN", "Line in, right"),
    ("in_l", "rca_l", "L", "LINE IN", "Line in, left"),
):
    P.put(
        part,
        f"rear.{i}",
        (rd(RCAX[i], "middle of the socket"), rd(19.23, "middle of the socket")),
        "rear",
        name,
        face="rear",
        face_y=RW(16.7),
        label=lab,
        group_label=grp,
        manual_ref=grp,
    )
for i, lab in (("midi_out", "OUT"), ("midi_in", "IN")):
    P.put(
        "din",
        f"rear.{i}",
        (rd(MIDX[i], "middle of the socket"), rd(21.45, "middle of the socket")),
        "rear",
        f"MIDI {lab.lower()}",
        face="rear",
        face_y=RW(18.95),
        label=lab,
        group_label="MIDI",
        manual_ref="MIDI",
    )
P.put(
    "usb_b",
    "rear.usb",
    (rd(93.08, "middle of the socket"), rd(16.85, "middle of the socket")),
    "rear",
    "USB to a computer",
    face="rear",
    face_y=RW(14.35),
    manual_ref="USB",
)
P.put(
    "dc_in",
    "rear.dc_in",
    (rd(157.92, "middle of the socket"), rd(17.76, "middle of the socket")),
    "rear",
    "DC 9 V in, centre positive",
    face="rear",
    face_y=RW(15.2),
    label="DC 9V",
    manual_ref="DC9V",
)
P.put(
    "slide_switch",
    "rear.connection",
    (rd(79.44, "middle of the knob, at DIRECT"), rd(14.23, "middle of the opening")),
    "rear",
    "Connection: DIRECT or SEND",
    face="rear",
    face_y=RW(11.7),
    label="CONNECTION",
    side_labels=["DIRECT", "SEND"],
    manual_ref="CONNECTION",
)
P.put(
    "power",
    "rear.power",
    (rd(172.43, "middle of the cap"), rd(17.73, "middle of the cap")),
    "rear",
    "Power switch",
    face="rear",
    face_y=RW(15.2),
    manual_ref="Power switch",
)
for n, x, z, r in (("line_out", 56.37, 28.27, 20), ("line_in", 27.65, 28.27, 48), ("ground", 189.34, 15.76, 15)):
    P.place(
        "screw_rear",
        f"screw_{n}",
        rd(x, "middle of the head", 0.4),
        RW(z - 2.5),
        rd(z, "middle of the head", 0.3),
        face="rear",
        parent="upper_case",
        rot=r,
        note="turned anyhow",
    )
P.place("adapter", "adapter", -70, 60, 0, shown=False, note="supplied loose; stands beside the unit")

# ---------------------------------------------------------------- 16. PRINT on the top. Words: box on the drawing, moved to where the straight top picture shows the word (work/words-true.json)
WORDS = json.load(open(f"{P.raw}/work/words-true.json"))
CAP = dict(field=2.11, strip=2.41, band=2.42)
# four words by the knobs, read again on the straight top picture laid over the build
for k_, b_ox in (
    ("INPUT l", [17.3, 13.63, 27.45, 16.08]),
    ("VOLUME l", [15.5, 17.0, 29.2, 19.5]),
    ("PROGRAM r", [180.5, 8.72, 197.45, 11.23]),
):
    WORDS[k_]["box"] = b_ox
WORDS["FX DEPTH"]["box"] = [round(v + (0.26, 0.13)[k % 2], 2) for k, v in enumerate(WORDS["FX DEPTH"]["box"])]


def word(text, box, cap=None, src="TOP+TOPD", **kw):
    w = WORDS.get(box) if isinstance(box, str) else None
    b = w["box"] if w else box
    cap = cap or CAP[w["panel"]]
    m = (b[1] + b[3]) / 2
    P.text(
        text,
        [round(b[0], 2), round(m - cap / 2, 2), round(b[2], 2), round(m + cap / 2, 2)],
        src=src,
        size_mm=cap,
        text_size=round(cap / 0.716, 2),
        **{"color": INKC, **(dict(on="console") if w and w["panel"] == "field" else {}), **kw},
    )


for w_, k, c in (
    ("INPUT", "INPUT l", None),
    ("VOLUME", "VOLUME l", None),
    ("FX DEPTH", "FX DEPTH", None),
    ("LEVEL", "LEVEL", None),
    ("PROGRAM", "PROGRAM r", None),
    ("BPM", "BPM r", None),
    ("FX RELEASE", "FX RELEASE", 2.11),
    ("GATE", "GATE", 2.11),
    ("ALIGN", "ALIGN", 2.11),
    ("REVERSE", "REVERSE", 2.11),
    ("STOP", "STOP", 2.11),
    ("RESAMPLING", "RESAMPLING", 2.11),
    ("MIC/GTR", "MIC/GTR sw", None),
    ("LINE & USB", "LINE & USB sw", None),
    ("PEAK", "PEAK", None),
    ("FX TARGET", "FX TARGET", None),
    ("EDIT", "EDIT", 2.05),
    ("VOLUME", "VOLUME f", None),
    ("TRIM", "TRIM", None),
):
    word(w_, k, c)
word("INPUT SELECT", [47.47, 43.13, 68.14, 45.3], 2.11, on="console")
word("PROGRAM MEMORY", [96.36, 46.25, 129.03, 48.79], 2.46, on="console")
word("SAMPLE BANK", [92.87, 179.4, 117.1, 181.9], 2.42)
for s_ in SUBS:
    word(s_, s_)
FT = {"field": DYF, "strip": DYS, "band": DYB}
OFF = dict(field=(0.2, 0.17), strip=(0.29, 0.01), band=(0.02, 0.26))


def outline_of(f):
    if f.d.get("pts"):
        return f.d["pts"]
    return ring_pts((f.d["x0"] + f.d["x1"]) / 2, (f.d["y0"] + f.d["y1"]) / 2, (f.d["x1"] - f.d["x0"]) / 2, 28)


def art(i, panel, d=None):
    """a printed shape of the drawing in the packet frame"""
    dx, dy = d or OFF[panel]
    q = [[round(DX(p[0]) + dx, 3), round(FT[panel](p[1]) + dy, 3)] for p in outline_of(SEG[i])]
    q = simplify(q, 0.012)
    return q[:-1] if q[0] == q[-1] else q


bbox = lambda Q: [round(f(p[k] for q in Q for p in q), 2) for f, k in ((min, 0), (min, 1), (max, 0), (max, 1))]


def icon(what, ids, panel, d=None, col=INKC, src="TOP+TOPD", **kw):
    Q = [art(i, panel, d) for i in ids]
    P.print(
        "printed_icon", bbox(Q), src, color=col, icon=what, outlines=Q, **({"on": "console"} if panel == "field" else {}), **kw
    )


def box(x0, y0, x1, y1, panel, title, d=None):
    dx, dy = d or OFF[panel]
    P.print(
        "printed_frame",
        [round(DX(x0) + dx, 2), round(FT[panel](y0) + dy, 2), round(DX(x1) + dx, 2), round(FT[panel](y1) + dy, 2)],
        "TOP+TOPD",
        color=INKC,
        line_mm=0.4,
        corner_r=0,
        title=title,
    )


box(10.53, 83.09, 30.99, 87.17, "strip", "FX RELEASE", (0.37, -0.21))
box(10.58, 151.48, 31.75, 155.56, "strip", "GATE", (0.15, -0.27))
box(179.93, 54.51, 197.9, 58.59, "strip", "ALIGN", (0.38, 0.15))
box(180.11, 108.82, 197.72, 112.9, "strip", "REVERSE", (0.21, 0.2))
box(180.11, 128.93, 197.72, 133.01, "strip", "STOP", (0.12, 0.26))
box(178.05, 151.48, 199.22, 155.56, "strip", "RESAMPLING", (0.01, 0.15))
box(49.25, 187.75, 160.6, 191.2, "band", "EDIT")
# the sign of the lever, drawn as strokes: the lines under both words meet at the middle dot, a leg runs down to each outer dot
P.print(
    "printed_path",
    [43.74, 28.53, 75.05, 31.38],
    "TOP+TOPD",
    on="console",
    color=INKC,
    points=[[43.74, 28.65], [55.38, 28.65], [57.49, 30.76], [59.6, 28.65], [75.05, 28.65]],
    line_mm=0.25,
    shows="lines under MIC/GTR and LINE & USB, both lead to the middle dot",
)
P.print(
    "printed_lines",
    [49.04, 28.65, 65.94, 31.38],
    "TOP+TOPD",
    on="console",
    color=INKC,
    points=[[49.17, 28.65, 49.17, 31.26], [49.17, 31.26, 53.0, 31.26], [65.81, 28.65, 65.81, 31.26], [65.81, 31.26, 62.0, 31.26]],
    line_mm=0.25,
    shows="legs to the left and the right dot",
)
DOT3 = [ring_pts(x, 31.26, 0.75, 28) for x in (53.67, 57.49, 61.33)]
P.print(
    "printed_icon",
    [52.92, 30.51, 62.08, 32.01],
    "TOP+TOPD",
    on="console",
    color=INKC,
    icon="three dots of the lever: left, middle, right",
    outlines=DOT3,
    shows="left dot MIC/GTR, middle dot both, right dot LINE & USB",
)
icon("line from the lever slot to PEAK", [328], "field")
icon("line left of PROGRAM MEMORY with a step", [318], "field")
icon("line right of PROGRAM MEMORY", [427], "field")
# middle of the 0.4 mm line between the outlines F264 and F265
mid = [[90.56, 49.79], [88.06, 47.29], [47.26, 47.29], [44.87, 49.67], [44.87, 53.49], [165.75, 53.49], [165.75, 49.79]]
P.print(
    "printed_path",
    bbox([mid]),
    "TOP+TOPD",
    on="console",
    color=INKC,
    points=mid + [mid[0]],
    line_mm=0.4,
    shows="frame of the second functions of the keys 1 to 8, with cut corners over FX TARGET",
)
P.print(
    "printed_lines",
    bbox([art(k, "field") for k in range(266, 282)]),
    "TOP+TOPD",
    on="console",
    color=INKC,
    points=[
        [bbox([q])[0], round((bbox([q])[1] + bbox([q])[3]) / 2, 2), bbox([q])[2], round((bbox([q])[1] + bbox([q])[3]) / 2, 2)]
        for q in (art(k, "field") for k in range(266, 282))
    ],
    line_mm=0.3,
    shows="dashes left and right of FX TARGET",
)
icon("lines left and right of SAMPLE BANK", [987, 988], "band", (0.02, 0.79))
# signs between PROGRAM and BPM: the unit has a larger knob sign than the drawing in the manual, so they are read from the straight top picture (0.1 mm)
Q = [[[188.83, 12.23], [187.93, 13.81], [189.64, 13.81]], [[187.93, 14.47], [189.64, 14.47], [188.78, 16.22]]]
P.print(
    "printed_icon",
    bbox([[[x + 0.2, y] for x, y in q] for q in Q]),
    "TOP",
    color=INKC,
    icon="arrows up and down: turn the knob",
    outlines=[[[x + 0.2, y] for x, y in q] for q in Q],
    shows="turn for the program",
)
P.print(
    "printed_lines",
    [191.9, 14.08, 193.15, 14.28],
    "TOP",
    color=INKC,
    points=[[191.9, 14.18, 193.15, 14.18]],
    line_mm=0.18,
    shows="dash between the arrows and the knob sign",
)
arc_ = lambda cy, a0, a1, n=16: [
    [
        round(195.42 + 1.68 * math.cos(math.radians(a0 + (a1 - a0) * k / n)), 3),
        round(cy + 0.48 * math.sin(math.radians(a0 + (a1 - a0) * k / n)), 3),
    ]
    for k in range(n + 1)
]
for Q, w_ in (
    (arc_(14.14, 0, 360, 28), "upper rim of the knob sign"),
    ([[193.74, 14.14]] + arc_(15.85, 180, 0) + [[197.1, 14.14]], "side and lower edge of the knob sign"),
    ([[194.4, 12.12], [196.44, 12.12], [195.41, 14.14], [194.4, 12.12]], "arrow that pushes the knob"),
):
    P.print("printed_path", bbox([Q]), "TOP", color=INKC, points=Q, line_mm=0.16, shows=w_ + "; push for the tempo")
icon("headphones", [965, 966, 967], "band", (0.41, -0.4))
icon("guitar and microphone", [949, 951, 952], "band", (-0.02, 0.02))
icon("memory card with an arrow", [947, 948], "band")
for k, d in ((968, (-0.12, 0.06)), (969, (0.05, 0.42)), (970, (0.04, 0.6)), (971, (0.16, 0.39))):
    icon("small arrow toward the front wall", [k], "band", d)
# print beside the slider: black flags with letters in the colour of the case
FL, FR = (0.74, 0.03), (-0.5, 0.03)  # left and right flag as they lie in the straight top picture
icon("flag TIME", [1184], "strip", FL, shows="gate time, left of the slot")
icon("letters TIME, read from the right", [1185, 1186, 1187, 1188], "strip", FL, col=WHITE, text="TIME", level=0.03)
icon("flag SPEED", [1192], "strip", FR, shows="gate speed with SHIFT, right of the slot")
icon(
    "letters SPEED and the G shaped bracket, read from the right",
    [1193, 1199, 1201, 1202, 1203, 1205],
    "strip",
    FR,
    col=WHITE,
    text="SPEED",
    level=0.03,
)
icon("inner fields of D and P", [1200, 1204], "strip", FR, level=0.05)
DASHL = [bbox([art(k, "strip", FL)]) for k in range(1174, 1182)] + [[17.4, 115.6, 18.9, 119.5], [17.4, 109.95, 18.9, 114.2]]
DASHR = [bbox([art(k, "strip", FR)]) for k in (1194, 1195, 1196, 1197, 1191, 1190)] + [
    [24.25, 105.95, 25.75, 109.15],
    [24.25, 110.25, 25.75, 113.70],
    [24.25, 115.05, 25.75, 118.90],
    [24.25, 120.25, 25.75, 124.50],
]
for S_, w_ in ((DASHL, "left"), (DASHR, "right")):
    S_ = sorted(S_, key=lambda b: b[1])
    P.print(
        "printed_icon",
        [min(b[0] for b in S_), S_[0][1], max(b[2] for b in S_), S_[-1][3]],
        "TOP+CSLI+TOPD",
        color=INKC,
        icon=f"row of dashes {w_} of the slot, growing in length",
        outlines=[[[b[0], b[1]], [b[2], b[1]], [b[2], b[3]], [b[0], b[3]]] for b in S_],
    )
P.brand([49.0, 13.3, 72.4, 21.9], "TOP", "maker logo", on="console")
P.brand([84.8, 16.0, 126.2, 21.8], "TOP", "series logo (own lettering)", on="console")
P.brand([134.5, 12.2, 160.2, 23.3], "TOP", "model logo (own lettering)", on="console")
# clear letters in the black keys, grey when off
KEYC = "#8b8d8e"
lgt = dict(color=KEYC, light=True)


def legend(text, b, cid, cap, fy, home, on=None, **kw):
    """b = box on the drawing, home = middle of the key on the drawing; the legend keeps its place in the key"""
    c = next(x for x in (cid if isinstance(cid, tuple) else (cid,)))
    word(
        text,
        [c[0] + (b[0] - home[0]) * SX, c[1] + (b[1] - home[1]) * fy, c[0] + (b[2] - home[0]) * SX, c[1] + (b[3] - home[1]) * fy],
        cap,
        on=on,
        **{**lgt, **kw},
    )


legend("HOLD", (16.72, 163.04, 25.7, 165.57), ((21.75, 157.0),), 2.5, 0.9925, (21.16, 164.3), "fx.hold")
legend("SAMPLING", (182.17, 161.75, 195.7, 163.84), ((188.25, 157.3),), 2.02, 0.9925, (188.92, 164.3), "sampler.sampling")
legend("OVERDUB", (184.0, 165.0, 196.66, 167.1), ((188.25, 157.3),), 2.02, 0.9925, (188.92, 164.3), "sampler.sampling")
Q = [
    [[round(188.25 + (x - 188.92) * SX, 2), round(157.3 + (y - 164.3) * 0.9925, 2)] for x, y in q]
    for q in (
        [[181.19, 164.78], [183.78, 164.78], [183.2, 165.51], [181.78, 165.51]],
        [[181.19, 165.68], [183.78, 165.68], [182.49, 167.3]],
    )
]
P.print(
    "printed_icon",
    bbox(Q),
    "TOP+TOPD",
    **lgt,
    icon="triangle pointing down with a bar above it, in front of OVERDUB",
    outlines=Q,
    on="sampler.sampling",
)
legend("AUTO BPM", (183.81, 97.89, 194.02, 99.97), ((188.35, 92.5),), 2.02, 0.9925, (188.92, 98.93), "tempo.auto_bpm")
legend("PAD MOTION", (183.01, 118.01, 194.83, 120.08), ((188.35, 112.5),), 2.02, 0.9925, (188.92, 119.05), "pad.motion")
legend("MUTE", (185.25, 138.15, 192.68, 140.21), ((188.35, 132.45),), 2.02, 0.9925, (188.92, 139.16), "fx.mute")
legend("TAP/", (185.83, 66.49, 192.0, 68.51), ((188.35, 62.42),), 2.0, 0.9925, (188.92, 68.76), "tempo.tap")
legend("RANGE", (184.29, 68.97, 193.63, 71.05), ((188.35, 62.42),), 2.02, 0.9925, (188.92, 68.76), "tempo.tap")
legend("WRITE", (149.39, 36.4, 158.33, 38.51), ((153.64, 32.3),), 2.08, 0.9947, (153.87, 37.45), "key_tops")
legend("SHIFT", (149.94, 45.44, 157.78, 47.53), ((153.64, 41.37),), 2.06, 0.9947, (153.87, 46.5), "key_tops")
P.print(
    "printed_frame",
    [148.44, 39.5, 158.84, 43.24],
    "TOP+TOPD+CENC",
    color=KEYC,
    line_mm=0.4,
    corner_r=0,
    title="SHIFT",
    on="key_tops",
)
FIG = [
    (51.1, 52.76),
    (65.56, 69.2),
    (80.64, 84.37),
    (95.47, 99.62),
    (110.75, 114.53),
    (125.76, 129.68),
    (141.07, 144.61),
    (155.87, 159.87),
]
for k, (a, b) in enumerate(FIG):
    legend(str(k + 1), (a, 63.05, b, 68.12), ((KX[k], KY),), 5.03, 0.9947, (52.31 + 15.083 * k, 65.6), "key_tops")
for k, (n, a, b) in enumerate((("A", 57.54, 62.01), ("B", 88.08, 91.83), ("C", 118.17, 122.07), ("D", 148.37, 152.23))):
    legend(n, (a, 197.26, b, 202.33), ((59.95 + 30.05 * k, 194.15),), 5.03, 0.995, (59.78 + 30.173 * k, 199.79), "bank_tops")
P.text(
    "PROG",
    [128.3, 30.75, 136.95, 33.1],
    src="TOP+CENC",
    on="window",
    color="#c9c5d2",
    light=True,
    size_mm=2.36,
    note="clear letters in the dark sheet, white when the display shows the program",
)
P.text(
    "BPM",
    [129.3, 39.8, 136.1, 42.15],
    src="TOP+CENC",
    on="window",
    color="#7d7a86",
    light=True,
    size_mm=2.36,
    note="as PROG: lit while the display shows the tempo",
)

# ---------------------------------------------------------------- 17. PRINT on the rear (x as on the top, z above the desk)
RD = P.drawing("work/rear.json", "REARD")
# The print sits up to 1.9 mm away from where the manual draws it, so it is read on the straight rear picture. Picture -> packet: the middles of nine sockets give
# 0.98935 and 1.406 in x (left over 0.11 mm at most) and the same scale in z.
RX, RZ = lambda x: round(0.98935 * x + 1.406, 2), lambda z: round(0.98935 * z, 2)
rbox = lambda b: [RX(b[0]), RZ(b[1]), RX(b[2]), RZ(b[3])]
for w_, *b in (
    ("L", 18.95, 26.32, 20.5, 28.7),
    ("R", 32.8, 26.32, 34.6, 28.8),
    ("L", 47.8, 26.4, 49.3, 28.8),
    ("R", 61.8, 26.4, 63.5, 28.9),
    ("LINE IN", 22.0, 9.95, 32.0, 12.06),
    ("LINE OUT", 49.22, 10.0, 62.44, 12.15),
    ("CONNECTION", 68.33, 7.2, 87.0, 9.35),
    ("IN", 115.44, 8.83, 117.89, 10.94),
    ("MIDI", 123.78, 6.61, 129.44, 8.72),
    ("OUT", 133.67, 8.83, 139.44, 10.94),
    ("DC 9V", 153.56, 24.42, 161.89, 26.58),
    ("DIRECT", 76.0, 19.08, 84.44, 20.83),
    ("SEND", 69.44, 22.41, 75.67, 24.26),
):
    b = rbox(b)
    cap = round(b[3] - b[1], 2)
    P.text(w_, b, src="REAR", face="rear", color=INKC, size_mm=cap, text_size=round(cap / 0.716, 2))
rshape = lambda i: (lambda q: q[:-1] if q[0] == q[-1] else q)([[round(p[0], 3), round(p[1], 3)] for p in RD[i].pts])


def ricon(what, ids, to, col=INKC, of=None, **kw):
    """shapes of the drawing, stretched onto the box that the sign fills on the picture (of: the shapes that fill it)"""
    f, t = bbox([rshape(i) for i in of or ids]), rbox(to)
    Q = [
        [
            [
                round(t[0] + (x - f[0]) * (t[2] - t[0]) / (f[2] - f[0]), 3),
                round(t[1] + (z - f[1]) * (t[3] - t[1]) / (f[3] - f[1]), 3),
            ]
            for x, z in rshape(i)
        ]
        for i in ids
    ]
    P.print("printed_icon", bbox(Q), "REAR+REARD", face="rear", color=col, icon=what, outlines=Q, **kw)


def rlines(what, L):
    L = [[RX(x0), RZ(z0), RX(x1), RZ(z1)] for x0, z0, x1, z1 in L]
    P.print(
        "printed_lines",
        [
            min(min(q[0], q[2]) for q in L),
            min(min(q[1], q[3]) for q in L),
            max(max(q[0], q[2]) for q in L),
            max(max(q[1], q[3]) for q in L),
        ],
        "REAR",
        face="rear",
        color=INKC,
        points=L,
        line_mm=0.4,
        shows=what,
    )


rlines(
    "lines left and right of LINE OUT and LINE IN",
    [[63.44, 11.17, 68.22, 11.17], [43.56, 11.06, 48.22, 11.06], [33.0, 11.0, 39.33, 11.0], [14.67, 10.95, 21.0, 10.95]],
)
rlines("lines left and right of MIDI", [[130.44, 7.61, 145.89, 7.61], [107.33, 7.61, 122.67, 7.61]])
rlines(
    "leader lines from DIRECT and SEND to the switch",
    [[82.8, 18.06, 82.8, 14.37], [82.8, 14.37, 81.33, 14.37], [72.53, 21.5, 72.53, 14.37], [72.53, 14.37, 74.11, 14.37]],
)
ricon("USB trident", [148], [89.22, 24.94, 95.89, 28.06])
PB = [152.5, 27.08, 162.95, 30.05]
ricon("polarity sign: minus, ring with dot, plus; centre positive", [136, 137, 139], PB)
ricon(
    "inner fields of both diamonds of the polarity sign, in the colour of the case",
    [138, 140],
    PB,
    WHITE,
    of=[136, 137, 139],
    level=0.03,
)
ricon("plus and minus inside the diamonds", [136, 141], PB, of=[136, 137, 139], level=0.05)
ricon("power sign", [163, 164], [170.67, 24.5, 173.89, 28.06])
ricon("ground sign below the third screw", [2263], [187.44, 7.72, 191.78, 13.0])
P.brand([63.2, 9.6, 78.9, 15.0], "FRONTD", "card sign sunk into the card door", face="front")

# ---------------------------------------------------------------- 18. PROOF AND WORDS
P.check("width at the lower edge of the case, straight front and rear picture", 210.0, 210, "FRONT+REAR", 0.3)
P.check("depth, end of the rear switch to the front knobs: drawing 227.98, less its 0.5 % stretch in y", 226.8, 226, "TOPD", 1.0)
P.check("height, desk to the highest point of the leaning lever, from three solved pictures", 49.05, 49, "TOP+HERO+CLEV", 0.7)
P.check(
    "pitch of the keys 1 to 8 in five pictures against the drawing (15.083 x 0.99526)", 15.01, 15.011, "TOP+HERO+CPAD+TOPD", 0.3
)
P.check("pitch of the pad cells: three real photos against each other (12.47 to 12.51)", 12.48, 12.50, "C1+B17", 0.5)
P.check("bottom plate from below: width corner to corner against the same plate of the KP3+", 203.6, 203.9, "UB", 0.6)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="maker's straight picture of the top")
for k in ("top", "hero", "clev", "cenc", "cpad", "csli"):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(k.upper(), f"work/cam-{k}.json")
P.materials = [
    dict(part="case and console", material="moulded plastic, painted (est)", finish=PAINT, color=WHITE, src="B07"),
    dict(part="card door", material="moulded plastic", finish="satin black, fine leather grain", color="#1d1d1f", src="FRONT"),
    dict(
        part="chrome knobs and slider cap",
        material="plastic, black chrome plated",
        finish="mirror, smoked",
        color="#575254",
        src="WALLL",
    ),
    dict(part="keys", material="rubber (est), black, clear ring and letters", finish="fine matt", color=CAPC, src="CLEV"),
    dict(part="pad ring", material="moulded plastic", finish="satin black", color="#101011", src="CPAD"),
    dict(part="touch glass", material="glass (est)", finish="glossy", color="#1b1c22", src="C5"),
    dict(part="lever", material="aluminium or steel (est)", finish="fine turned rings", color="#c9cac8", src="CLEV"),
    dict(part="print", material="screen print", finish="matt dark grey", color=INKC, src="CLEV"),
    dict(part="RCA barrels and jack rings", material="gold plated", finish="polished", color="#c1a062", src="C6"),
    dict(part="bottom plate", material="zinc plated steel (est)", finish="bare metal", color="#bcc2ca", src="UB"),
    dict(part="feet", material="foam rubber (est)", finish="matt", color="#1c1c1e", src="UB"),
]
P.specs = dict(
    power="DC 9 V, centre positive, from the supplied AC adapter",
    weight_kg=pub(1.3, "SPEC"),
    display="4 digit LED, white-violet",
    working_temperature_c="0 to 40",
    lamps="64 cells in all colours under the pad, keys with lit ring and letters, PEAK, PROG, BPM",
    card="SD or SDHC card to 32 GB, slot in the front",
    programs="270 (170 preset, 100 user)",
    in_the_box="AC adapter, quick start guide",
)
P.io = [
    dict(panel="rear", what="LINE OUT L and R, RCA", count=2),
    dict(panel="rear", what="LINE IN L and R, RCA", count=2),
    dict(panel="rear", what="CONNECTION switch DIRECT / SEND", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MIDI IN and MIDI OUT, 5 pin DIN", count=2),
    dict(panel="rear", what="DC 9 V", count=1),
    dict(panel="rear", what="power switch", count=1),
    dict(panel="rear", what="ground screw", count=1),
    dict(panel="front", what="headphones 6.3 mm stereo with VOLUME knob", count=1),
    dict(
        panel="front", what="MIC/GUITAR 6.3 mm (balanced for the microphone, unbalanced for the guitar) with TRIM knob", count=1
    ),
    dict(panel="front", what="SD card slot", count=1),
    dict(panel="bottom", what="MIC/GUITAR switch in a round dish", count=1),
]
P.gaps = [
    "Top print and keys were checked by laying the Blender build over the straight top picture with its solved camera: words, frames and signs lie within 0.2 mm. The quick flat check of the kit (camera.py flat) failed on that picture (3 of 30 pieces within 0.5 mm), because it knows no perspective; it is left out.",
    "The three large knobs: seven solved pictures leave 0.4 mm of doubt in y. Front picture and drawing differ by up to 1 mm in x for the headphone socket and the VOLUME knob; the drawing is used, the angled picture agrees with it.",
    "Rear print: read on the rear picture, which is 1 % larger in the middle than the drawing; scaled by nine sockets, 0.1 mm left over. The manual's drawing has the power sign, CONNECTION and the letters R and L up to 1.9 mm elsewhere.",
    "No picture of the inside, no service manual, no parts list and no spare parts of the KPV were found: boards, key mats, lamp frame, pots, lever switch and slider body are left out on purpose. The KP3+ packet has them for the KP3 family; nobody has shown yet that they are the same here.",
    "Side walls: no square-on picture. Left wall seen on one real photo, right wall on one dark photo; both plain. Their outline comes from the front and rear drawings.",
    "Touch glass: kind, thickness and exact height (35.0 above the desk, within 0.7) are estimates; the cells below it were read at 34.0 to 34.6.",
    "Display: depth of the digits by parallax only, within 0.9 mm.",
    "MIDI and USB: depth of their faces behind the wall judged from one real photo, within 0.7 mm.",
    "Dish of the underside: depth is an estimate; place and size from one photo from below, within 0.5 mm.",
    "Upper case: one moulding; ribs, screw posts and true wall thickness inside are not visible anywhere.",
    "Bow of the card door, turned recess depths of the knobs and groove of the slider cap: taken from the KP3+ packet, same outline on this unit's drawings and pictures.",
    "AC adapter: no size stated, its shape differs by country. DC plug size: not stated.",
    "The maker's PDF manuals ask to accept a licence before the download: left alone, links kept. The public web manual was used in their place.",
    "In the maker's pictures the light of the pad was drawn in (its cell pitch differs from picture to picture); pitch and place come from real photos.",
]
P.brief = dict(
    summary="A square desk effect unit and sampler, 210 x 212.6 mm at the foot: pearl white painted case, a raised console in the middle with display, three-way lever and ten black keys, behind a sharp frame the black ringed touch glass with 8 x 8 cells in all colours, controls left and right on level strips, four keys on a sloping front band, sockets in rear and front wall.",
    start_from="Housing of the KP3+ (korg-kaoss-pad-kp3-plus): same case, console, ring, chrome knobs, slider cap, card door, front knobs, feet. New: white paint, black keys with lit rings, coloured cells, white-violet display, three-way lever with a round-ended slot, black MIDI sockets, silver rear screws, dish with a switch in the underside, all print.",
    new_shapes=[
        "Black key with a clear ring and clear letters flush in its top",
        "Slot with round ends and a wide bevel",
        "Slider print: two black flags and rows of growing dashes",
        "Black MIDI face set back in the wall",
        "Round dish with a slide switch in the bottom plate",
    ],
    build_order=[
        "Case walls, top cover, console: then join them",
        "Bottom plate with its dish, feet, screws, label",
        "Cells, glass, black ring",
        "Display, tinted sheet, lamps",
        "Keys",
        "Lever, slider cap, three chrome knobs",
        "Front: card door, sockets, knobs",
        "Rear: sockets, switches, screws",
        "Print",
    ],
)
P.play = [
    "Touch pad: x and y drive two values of the effect, two fingers at once; the cells follow the finger in colour.",
    "INPUT VOLUME: level of LINE IN; PEAK shows green, yellow, red.",
    "INPUT SELECT lever: left MIC/GTR, middle both, right LINE & USB.",
    "FX DEPTH: how much of the effect is heard.",
    "LEVEL slider: level of the samples, in gate mode the TIME; with SHIFT the depth of FX RELEASE, in gate mode the SPEED.",
    "HOLD: keeps the effect after the finger leaves; with SHIFT gate mode, then it blinks.",
    "PROGRAM/BPM encoder: turn for the program or the tempo, push to change between both; PROG or BPM lights.",
    "WRITE: stores settings. SHIFT: held for the second functions printed in frames.",
    "Keys 1 to 8: program memories, the active one bright green; with SHIFT FX TARGET (1 to 3), card, MIDI, pad LED, global, mode.",
    "TAP/RANGE: tap the tempo, blinks red with the beat; with SHIFT ALIGN.",
    "AUTO BPM: finds the tempo, white when on.",
    "PAD MOTION: records the finger; with SHIFT REVERSE.",
    "MUTE: cuts the dry sound; with SHIFT STOP.",
    "SAMPLING/OVERDUB: records to a bank, red while it records; with SHIFT RESAMPLING.",
    "A to D: sample banks, colour by state; with SHIFT EDIT.",
    "Front: headphones with VOLUME, MIC/GUITAR with TRIM, SD card.",
    "Underside: MIC/GUITAR switch fits the input to the source.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
