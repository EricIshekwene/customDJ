"""KAOSS PAD KP3+ packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Working frame of the measurements: X from the left edge, Y from the upper rear edge, z above the bottom of the case (without feet).
Packet frame: x = X, y = Y + 1.17 (rear bottom edge = 0), z above the desk = z + 2.5."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "korg-kaoss-pad-kp3-plus"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---------------------------------------------------------------- 1. SOURCES
MAN, OLD, SVC = (
    "manual/f122899da1fd3f0c176b6936f161aa54.pdf",
    "manual/d705df2369d4f2fd2cfaed26ee062969.pdf",
    "service/korg_kaoss_pad3_service_manual.pdf",
)
P.source("SPEC", MAN, page=24, title="KP3+ manual p.24: specifications (sizes, weight, sockets, what is in the box)")
P.source("COVER", MAN, page=1, title="KP3+ manual p.1: vector drawing of the whole top", tag="drw", tol=0.15)
P.source("CONN", MAN, page=6, title="KP3+ manual p.6: vector drawings of the rear and the front", tag="drw", tol=0.15)
P.source("CARD", MAN, page=17, title="KP3+ manual p.17: how the SD card goes into the slot")
P.source("OLDM", OLD, page=6, title="KP3 (2006) manual p.6: rear and front as line drawings with the feet", tag="drw", tol=0.3)
P.source(
    "EXPL",
    SVC,
    page=2,
    title="Service manual of the KP3 (same housing) p.2: exploded view with 22 named pieces",
    tag="drw",
    tol=1.0,
)
P.source("PARTS", SVC, page=13, title="Service manual of the KP3 p.13: parts list with numbers")
P.source("PARTS2", SVC, page=14, title="Service manual of the KP3 p.14: parts list, moulded pieces and adapters")
P.source(
    "TOP",
    "photo/korg_28c84bb79b7bb861f77a3108c80e1653.png",
    title="Maker's picture, straight onto the top, lights on",
    tag="photo",
    tol=0.1,
)
P.source(
    "HERO",
    "photo/korg_74324f7689537426f0c50c25e4db3aae.png",
    title="Maker's picture, raised and turned: front, right side and top",
    tag="photo",
    tol=0.15,
)
P.source(
    "HIGH",
    "photo/korg_e06a4cc5be4f7d64237d7f3c87df6285.png",
    title="Maker's picture, raised view from the front, centred",
    tag="photo",
    tol=0.15,
)
P.source(
    "FRONT",
    "photo/korg_3fb5613932e06da371d3a958dc5af602.png",
    title="Maker's picture, straight onto the front",
    tag="photo",
    tol=0.15,
)
P.source(
    "REAR",
    "photo/korg_d2f16ebb474b4a265be3417accbf2e5b.png",
    title="Maker's picture, straight onto the rear",
    tag="photo",
    tol=0.15,
)
P.source(
    "SHOP",
    "photo/bigcommerce_korg_kaoss_pad_kp3__21141.original.jpg",
    title="Photo from straight above, 1,280 px, unit switched on",
    tag="photo",
    tol=0.3,
)
P.source(
    "UA",
    "photo/yimg_i-img1200x900-17886754860659rs14i55468.jpg",
    title="Photo of a real unit (A) from below",
    tag="photo",
    tol=0.3,
)
P.source(
    "UB",
    "photo/yimg_i-img1200x900-176735526870682jntba34.jpg",
    title="Photo of a real unit (B) from straight below",
    tag="photo",
    tol=0.3,
)
P.source(
    "AKNOB",
    "photo/yimg_i-img1200x900-17886754861016avqmvh5468.jpg",
    title="Photo of a real unit: INPUT VOLUME, FX DEPTH and the input lever from close by",
)
P.source(
    "ADISP",
    "photo/yimg_i-img1200x900-17886754861613s1mwae5468.jpg",
    title="Photo of a real unit: display and windows switched off",
)
P.source(
    "APAD",
    "photo/yimg_i-img1200x900-178867548613591ms64l5468.jpg",
    title="Photo of a real unit: touch film and red ring from very close by",
)
P.source(
    "TEASER",
    "photo/bonedo_Teaser_Korg_Kaosspad_3plus_3668.jpg",
    title="Studio photo of a new unit at 3,776 px, from the front and above",
    tag="photo",
    tol=0.2,
)
P.source(
    "BDISP",
    "photo/bonedo_Display_Korg_Kaosspad_3plus-2048x1205.jpg",
    title="Close-up: display lit, PROG, BPM and PEAK windows, keys 2 to 7, WRITE and SHIFT",
)
P.source(
    "BHOLD",
    "photo/bonedo_Hold_Korg_Kaosspad_3plus-2048x1205.jpg",
    title="Close-up: HOLD lit, keys A and B, chamfer at the left edge",
)
P.source(
    "BMOTION", "photo/bonedo_PadMotion_Korg_Kaosspad_3plus-2048x1205.jpg", title="Close-up: PAD MOTION lit, lit cells, red ring"
)
P.source(
    "BREAR", "photo/bonedo_Hinterseite_Korg_Kaosspad_3plus_3678-2048x1205.jpg", title="Studio photo of a new unit from behind"
)
P.source(
    "BFRONT", "photo/bonedo_Vorderseite_Korg_Kaosspad_3plus_3675-2048x1204.jpg", title="Studio photo of a new unit from the front"
)
P.source(
    "BPROG",
    "photo/bonedo_Programmspeicher_Korg_Kaosspad_3plus_3680-2048x1205.jpg",
    title="Studio photo: rear half with both knobs, lever, windows, keys 1 to 8, encoder",
)
P.source(
    "GPADS",
    "photo/googleapis_Samplepads_Korg_Kaosspad_3plus-2048x1205.jpg",
    title="Close-up from the front: keys A to D lit, card door with a card in the slot",
)
P.source(
    "GBOX",
    "photo/googleapis_Lieferumfang_Korg_Kaosspad_3plus_3658-2048x1205.jpg",
    title="Studio photo: new unit with box, AC adapter and manual",
)
P.source("DDISP", "photo/djworx_korg-kp3__1.jpg", title="Close-up, 2,048 px: display, PROG and BPM windows, input lever")
P.source("DREAR", "photo/djworx_korg-kp3__2.jpg", title="Close-up, 2,048 px: MIDI, USB, CONNECTION switch and RCA sockets")
P.source(
    "DENC",
    "photo/djworx_korg-kp3__4.jpg",
    title="Close-up, 2,048 px: encoder knob from the side, ground screw, power switch, DC plug",
)
P.source(
    "DKNOB",
    "photo/djworx_korg-kp3__6.jpg",
    title="Close-up, 2,048 px: both chrome knobs from behind, lever, slider cap, RCA sockets from above",
)
P.source("DBANK", "photo/djworx_korg-kp3__8.jpg", title="Close-up, 2,048 px: keys A to D lit, pad frame")
P.source(
    "DFRONT", "photo/djworx_korg-kp3__10.jpg", title="Close-up, 2,048 px: front left with HOLD, keys A to C, PHONES and VOLUME"
)
P.source(
    "CKEYS",
    "photo/imageflux_7fd7c457942774ba450f79bc13fdeaaa.jpg",
    title="Photo of a real unit: AUTO BPM, PAD MOTION, MUTE and SAMPLING switched off",
)
P.source(
    "CLEVEL",
    "photo/imageflux_fc765724250c6bd4b9c218d68da3f683.jpg",
    title="Photo of a real unit: LEVEL slider with cap and slot, HOLD",
)
P.source(
    "CLEFT",
    "photo/imageflux_f1918e8a6eef4eb1c6a0b89b44ab22cb.jpg",
    title="Photo of a real unit: front left corner with PHONES and VOLUME",
)
P.source(
    "CDOOR",
    "photo/imageflux_068ecc0810b864fe395d36de6daf8353.jpg",
    title="Photo of a real unit: card door with its scoop and slot",
)
P.source(
    "CRIGHT",
    "photo/imageflux_94181e8ffce4fad694ab6521f9bc94aa.jpg",
    title="Photo of a real unit: front right corner with TRIM and MIC",
)
P.source(
    "CLINE",
    "photo/imageflux_9f5c1f94f6f2d1a14bdf0cbd011c0f94.jpg",
    title="Photo of a real unit: LINE sockets, black screws, CONNECTION switch, lever",
)
P.source(
    "CMIDI",
    "photo/imageflux_2a2fa5b6cd2d8d93074e0015407607a0.jpg",
    title="Photo of a real unit: MIDI and USB sockets, CONNECTION switch",
)
P.source(
    "CPOWER",
    "photo/imageflux_bda774cc9f51063f7c9ef429ccc0b80e.jpg",
    title="Photo of a real unit: ground screw, power switch, DC plug",
)
P.source(
    "CBELOW",
    "photo/imageflux_61b43f3f0d762b69743cd13e4f3a425f.jpg",
    title="Photo of a real unit (C) from below, 1,280 px",
    tag="photo",
    tol=0.4,
)
P.source("ELABEL", "photo/imageflux_2026_12_22_14_12_47.jpg", title="Photo of a real unit: type label from close by")
P.source("DWALLR", "photo/imageflux_1792214274660.jpg", title="Photo of a real unit (D): right side wall")
P.source("DWALLL", "photo/imageflux_1792214434811.jpg", title="Photo of a real unit (D): left side wall")
P.source("KWALLR", "photo/imageflux_IMG_20260113_155918.jpg", title="KP3 (same housing): right side wall square on")
P.source("KWALLL", "photo/imageflux_IMG_20260113_155928.jpg", title="KP3 (same housing): left side wall square on")
P.source("ADAPT", "photo/imageflux_d7d1a36d5eb9311620973d406152720d.jpg", title="Photo: AC adapter with cable and plug")
P.source("ADAPT2", "photo/imageflux_7117fbedede04f210df83f5e4ba9ecfa.jpg", title="Photo: AC adapter with ribs, cable and plug")
P.source(
    "INSIDE",
    "photo/polynominal_kp3-cleaning-1600x1200.jpg",
    title="Inside of a KP3 (same inner pieces): touch panel in front of the main board with 64 lamps, key mat with its carbon contacts",
)
P.source(
    "INSIDE2",
    "photo/polynominal_kp3-microscope-1076x807.jpg",
    title="Inside of a KP3: main board with display on its white spacer, lever switch, slider, key contacts",
)
P.source(
    "INSIDE3",
    "photo/polynominal_kp3-disassemble-1-1576x1044.jpg",
    title="Inside of a KP3: jack board with sockets and front board",
)
SHOP2 = "https://syntaur.com/shop/"
for key, file, what in (
    ("SP_AD", "syntaur_1077-Lg.jpg", "key mat A to D"),
    ("SP_18", "syntaur_1091-Lg.jpg", "key mat 1 to 8"),
    ("SP_HOLD", "syntaur_1092-Lg.jpg", "key mat HOLD and TAP to SAMPLING"),
    ("SP_WS", "syntaur_1093-Lg.jpg", "key mat WRITE and SHIFT with the three clear light blocks"),
    ("SP_ENC", "syntaur_7472-Lg.jpg", "encoder knob"),
    ("SP_VR", "syntaur_7474-Lg.jpg", "volume knob"),
    ("SP_CAP", "syntaur_7471-Lg.jpg", "slider cap"),
    ("SP_TOUCH", "syntaur_12751-Lg.jpg", "touch panel"),
    ("SP_SLIDE", "syntaur_12842-Lg.jpg", "slider"),
    ("SP_LEVER", "syntaur_4093-Lg.jpg", "lever switch"),
    ("SP_JACK", "syntaur_7473-Lg.jpg", "6.3 mm socket"),
    ("SP_DC", "syntaur_5016-Lg.jpg", "DC socket"),
    ("SP_USB", "syntaur_3487-Lg.jpg", "USB socket"),
    ("SP_PWR", "syntaur_4665-Lg.jpg", "cap of the power switch"),
    ("SP_PUSH", "syntaur_2129-Lg.jpg", "push switch"),
    ("SP_ENC2", "partsisparts_510500502535.jpg", "encoder knob, large picture"),
):
    P.source(key, "photo/" + file, title=f"Spare part on its own: {what}")
P.source(
    "T_SLIDE",
    "page/syntaur_12842-slide-potentiometer-5kbx2-45mm.html",
    title="Spare part page: slider with 45 mm travel and 15 mm metal lever",
)
P.source(
    "T_ENC",
    "page/syntaur_encoder-knob-20mm-korg.html",
    title="Spare part page: encoder knob, 20 mm diameter, for a shaft with a flat",
)
P.source(
    "T_LEVER",
    "page/syntaur_4093-switch-aluminum-lever-2-position.html",
    title="Spare part page: lever switch with an aluminium lever 17 mm long",
)
P.source(
    "T_TOUCH", "page/syntaur_12751-touch-panel-korg.html", title="Spare part page: the touch panel is the same for KP3 and KP3+"
)

# ---------------------------------------------------------------- 2. HELPERS
Y = lambda v: round(v + 1.17, 2)  # working frame -> packet frame, y
Z = lambda v: round(v + 2.5, 2)  # working frame -> packet frame, z above the desk
t_ = lambda v, how, tol=0.12: photo(v, "TOP", how, tol)
h_ = lambda v, how, tol=0.15: photo(v, "TOP+HERO+HIGH", how, tol)
r_ = lambda v, how, tol=0.15: photo(v, "REAR", how, tol)
f_ = lambda v, how, tol=0.15: photo(v, "FRONT", how, tol)
b_ = lambda v, how, tol=0.3: photo(v, "UB+UA", how, tol)
c_ = lambda v, how, tol=0.12: drw(v, "COVER", how, tol)
d_ = lambda v, how, tol=0.12: drw(v, "CONN", how, tol)
x_ = lambda v, how, tol=1.0: drw(v, "EXPL", how, tol)
own = lambda pts, cx, cy: [[round(p[0] - cx, 3), round(p[1] - cy, 3)] for p in pts]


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


# ---------------------------------------------------------------- 3. BODY
W = pub(210, "SPEC", "side to side at the bottom edge; the straight rear picture agrees")
D = photo(212.6, "TOP+REAR+FRONT", "case alone at its bottom edge, without switch, sockets and knobs", 0.3)
FOOT = d_(2.5, "feet under the case", 0.1)
TOPZ, BENDY = 33.5, 177.87
H = photo(TOPZ, "TOP+HERO+HIGH", "level strips left and right, 31.0 above the bottom of the case; the drawing says 31.0", 0.12)
LEAN = 8.93
P.slope(
    [(0, TOPZ), (BENDY, TOPZ), (211.27, 28.25), (212.6, 28.04)],
    "TOP+HERO+HIGH",
    tol=0.15,
    note="side view of the face the outer controls stand on: [y, z], y in plan from the rear bottom edge, z above the desk. Level strips left and right of the console up to y 177.87, then the front band falls 8.9 degrees to the front edge. The raised console in the middle is a piece of its own that stands on this line",
)
P.identity = dict(
    brand="KORG",
    model="KAOSS PAD KP3+",
    type_no="KP3+",
    maker="KORG INC.",
    category="effects unit and sampler (controller)",
    kind="touch pad effect processor and sampler",
    decks=0,
    mixer_channels=0,
    year_released=est(2013, "year given with the order; the maker's pages that are still open do not state it", 1),
    status="discontinued",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t_(3.2, "vertical corners of the case at the bottom edge", 0.4),
    published=dict(width_mm=W, depth_mm=pub(226, "SPEC"), height_mm=pub(49, "SPEC"), weight_kg=pub(1.3, "SPEC")),
    measured=dict(
        depth_over_switch_and_knobs_mm=t_(226.3, "end of the power switch to the pointer of the front knobs", 0.3),
        height_over_lever_mm=photo(48.3, "REAR+FRONT", "desk to the tip of the input lever; the drawing gives 48.7", 0.3),
        height_over_knobs_mm=d_(46.32, "desk to the top of the three chrome knobs", 0.15),
        console_above_desk_mm=h_(38.6, "level field with the display"),
        pad_rim_above_desk_mm=d_(42.44, "sharp ridge round the touch pad", 0.15),
        front_edge_above_desk_mm=d_(28.25, "upper front edge", 0.15),
        wall_lean_deg=d_(3.0, "all four walls lean in", 0.2),
        wall_chamfer=dict(
            z0=d_(28.34, "lower line of the chamfer on both sides"),
            x0=d_(1.36, "at that line"),
            x1=d_(9.16, "at the level strip"),
        ),
    ),
    feet=dict(count=4, dia_mm=22.8, centres_mm=[[18.35, 18.57], [191.06, 18.57], [18.35, 194.77], [191.06, 194.77]]),
    engine=dict(
        body_color="#2b2c2d",
        face_color="#2f3030",
        top_color="#2f3030",
        legend_color="#9b9d9c",
        top_roughness=0.55,
        top_metalness=0.15,
    ),
)
P.plane(
    "console",
    (41.85, 6.62, Z(36.1)),
    0.0,
    (126.15, 62.35),
    "TOP+HERO+HIGH",
    "level field of the console with display, lever and keys 1 to 8",
    tol=0.12,
)
P.plane(
    "window",
    (71.0, 27.0, Z(33.7)),
    0.0,
    (69.0, 22.0),
    "TOP+HERO+HIGH",
    "upper face of the tinted sheet under the three windows",
    tol=0.4,
)
P.plane("pad", (49.35, 73.1, Z(32.5)), 0.0, (111.0, 90.0), "TOP+HERO+HIGH", "touch surface", tol=0.2)
P.plane(
    "key_tops",
    (41.85, 6.62, Z(37.49)),
    0.0,
    (126.15, 62.35),
    "TOP+HERO+HIGH",
    "upper faces of the keys 1 to 8, WRITE and SHIFT",
    tol=0.1,
)
P.plane(
    "bank_tops", (40.0, 177.0, Z(31.25)), 0.0, (130.0, 35.0), "TOP+HERO+HIGH", "level upper faces of the keys A to D", tol=0.1
)

# ---------------------------------------------------------------- 4. CASE. One moulding in reality (upper case); here three pieces that touch: walls, top cover, console
PAINT = "matt paint with fine metallic grain, edges slightly rounded so that they catch a thin line of light"
ONE = "In reality walls, top cover and console are one plastic moulding (upper case, 510640507004 on the KP3). They are three pieces here so that the openings and the print sit on their own flat faces; join them after the build, there is no seam to see."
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
RCAX = dict(out_r=63.4, out_l=49.4, in_r=34.7, in_l=20.7)
MIDX = dict(midi_out=136.84, midi_in=117.12)
UC_FRONTVIEW = dict(pts=[[-110, -1], [-110, 21.64], [-92.815, 33], [92.815, 33], [110, 21.64], [110, -1]], d=230)
UC_SIDEVIEW = dict(side=[[-110, -1], [-110, 33], [58.85, 33], [110, 24.96], [110, -1]], w=230)
UC = [
    dict(inset=[[0, 0], [1.6246, 31]], w=210, d=212.6, r=3.2, within=[UC_FRONTVIEW, UC_SIDEVIEW], round=0.4),
    dict(inset=[[0, -1], [1.3, 24]], w=205.3, d=207.9, r=1.5, cut=True),
    dict(box=[186, 204.9, 9.0], at=[0, 0, 19.7], cut=True),
    dict(xy=rrect(0, 0.15, 190.48, 208.5, 3.2), h=12, at=[0, 0, 28.65], cut=True),
    dict(side=[[71.0, 28.7], [104.4, 23.44], [104.4, 40], [71.0, 40]], w=190.48, cut=True),
]
UC += [hole(x, 16.7, 11.25, "rear") for x in RCAX.values()] + [hole(x, 18.99, 17.8, "rear") for x in MIDX.values()]
UC += [
    hole(157.9, 15.2, 9.65, "rear"),
    slot_(93.1, 14.35, 13.0, 12.5, 0.6, "rear"),
    slot_(172.4, 15.2, 13.9, 8.6, 1.0, "rear"),
    slot_(78.78, 11.3, 6.0, 4.0, 0.4, "rear"),
]
UC += [
    hole(17.0, 15.4, 11.2, "front"),
    hole(193.0, 15.4, 11.2, "front"),
    hole(35.1, 15.2, 13.8, "front"),
    hole(174.9, 15.2, 13.8, "front"),
    dict(pts=[[-50.3, -1], [-46.2, 22.3], [46.2, 22.3], [50.3, -1]], d=12, at=[0, 104.0, 0], cut=True),
]
P.part(
    "upper_case",
    "Upper case: four walls with the chamfer on both sides",
    "chassis",
    dict(w=W, d=D, h=d_(31.0, "bottom of the case to the level strips")),
    look=dict(type="chassis"),
    dims=dict(
        wall=b_(2.35, "seen at the lower edge from below", 0.3),
        lean_deg=d_(3.0, "side walls in the front view", 0.2),
        corner_r=t_(3.2, "vertical corners", 0.4),
        rca_hole_dia=r_(11.25, "four holes; the drawing says 11.2"),
        midi_hole_dia=r_(17.8, "two holes with a small bevel, 18.5 outside on the drawing", 0.2),
        dc_hole_dia=r_(9.65, "hole; the drawing says 9.5"),
        usb_hole=dict(w=r_(13.0, "opening"), h=r_(12.5, "opening")),
        power_hole=dict(w=d_(13.9, "opening"), h=d_(8.6, "opening"), r=d_(1.0, "opening")),
        switch_hole=dict(w=d_(6.0, "opening"), h=d_(4.0, "opening")),
        jack_hole_dia=f_(11.2, "PHONES and MIC"),
        knob_hole_dia=f_(13.8, "TRIM and VOLUME; drawn 12.6 on the KP3+ drawing", 0.2),
        door_hole=dict(
            top_w=d_(92.0, "upper edge"),
            bottom_w=d_(100.3, "at the bottom of the case"),
            h=d_(22.2, "upper edge above the bottom of the case"),
        ),
    ),
    profile=dict(
        kind="solids",
        solids=UC,
        c="photo",
        src="REAR+FRONT+CONN+UB",
        tol=0.2,
        base="bottom of the case, 2.5 mm above the desk; own axes from the middle of the 210 x 212.6 mm",
    ),
    material="moulded plastic (est ABS), painted",
    colour="#363636",
    finish=PAINT,
    detail=[
        ONE,
        "Rear and front wall have no chamfer: the level top runs to the rear edge, the front band to the front edge.",
        "Both side walls are plain: no opening, no print, no screw.",
    ],
    maker_part="510640507004 (upper case of the KP3; no list for the KP3+ was found)",
    refs=[
        ("REAR", "rear wall with all openings"),
        ("FRONT", "front wall with all openings"),
        ("CONN", "both walls as drawings"),
        ("EXPL", "No. 1, the case on its own"),
        ("UB", "thickness of the wall from below"),
        ("DWALLL", "left wall"),
        ("DWALLR", "right wall"),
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
        w=d_(190.48, "between the upper lines of both chamfers, 0.6 mm inside"),
        d=t_(208.5, "rear edge to front edge, 0.6 mm inside", 0.3),
        h=est(2.35, "as the walls", 0.4),
    ),
    look=dict(type="plate"),
    dims=dict(
        bend_y=h_(BENDY, "line where the front band begins"),
        front_band_deg=h_(8.93, "fall of the front band; words on it stand 30.26 to 26.1 above the bottom of the case", 0.15),
    ),
    material="moulded plastic (est ABS), painted",
    colour="#2f3030",
    finish=PAINT,
    detail=[ONE, "Grey print directly on the paint."],
    maker_part="510640507004 (part of the upper case of the KP3)",
    refs=[
        ("TOP", "openings and print"),
        ("COVER", "the same as a drawing"),
        ("TEASER", "print and paint at 3,776 px"),
        ("EXPL", "No. 1"),
    ],
    build=["Plate, bent 8.9 degrees down at y 177.9.", "Openings for eleven keys and the slider and for the console."],
    unknown=["true thickness"],
)
KX = [52.49, 67.34, 82.29, 97.35, 112.43, 127.35, 142.40, 157.40]
CX, CY = 105.075, 89.745
cx_, cy_ = (lambda X: round(X - CX, 3)), (lambda y: round(Y(y) - CY, 3))
CON_SIDE = dict(side=[[-88.125, 0], [-83.125, 5.1], [-20.775, 5.1], [-16.375, 8.94], [75.225, 8.94], [88.125, 0]], w=160)
CON_FRONT = dict(pts=[[-72.66, -1], [-55.745, 10], [55.633, 10], [72.674, -1]], d=200)
win = lambda X, y, w, d, r=1.0: dict(
    inset=[[0.5, -1], [0.5, 4.6], [0, 5.1], [-0.2, 5.3]], w=w, d=d, r=r, at=[cx_(X), cy_(y), 0], cut=True
)
CON = [
    dict(CON_SIDE, within=CON_FRONT, round=0.35),
    dict(box=[128, 63.9, 3.7], at=[0, round((-82.9 - 19.0) / 2, 2), -1], cut=True),
    dict(box=[128, 101.5, 3.8], at=[0, 30.75, -1], cut=True),
    dict(box=[111.6, 89.2, 5.2], at=[-0.15, 29.5, -1], cut=True),
    dict(inset=[[7.0, 5.15], [0.1, 8.94], [-1.0, 9.54]], w=114.65, d=91.6, r=7.6, at=[-0.05, 29.425, 0], cut=True),
    dict(box=[100.65, 78.35, 12], r=2.6, at=[-0.15, 29.5, -1], cut=True),
    win(104.8, 35.6, 36.78, 15.78),
    win(132.35, 31.1, 14.78, 6.78),
    win(132.35, 40.1, 14.78, 6.78),
    win(77.2, 40.1, 14.78, 6.78),
    dict(inset=[[1.45, -1], [1.45, 3.65], [0, 5.1], [-0.2, 5.3]], w=17.2, d=10.2, r=2.4, at=[cx_(57.2), cy_(36.4), 0], cut=True),
]
CON += [dict(box=[11.78, 11.78, 9], r=1.4, at=[cx_(x), cy_(59.1), -1], cut=True) for x in KX] + [
    dict(box=[19.78, 6.78, 9], r=1.4, at=[cx_(153.3), cy_(y), -1], cut=True) for y in (31.2, 40.2)
]
WIN_D = dict(
    outer_w=c_(14.78, "outside of the bevel"),
    outer_d=c_(6.78, "outside of the bevel"),
    clear_w=c_(13.78, "clear opening"),
    clear_d=c_(5.78, "clear opening"),
)
P.part(
    "console",
    "Raised console: level display field and pad frame with sharp rim",
    "panel",
    dict(
        w=h_(142.25, "between both feet of its slopes on the level strips", 0.2),
        d=h_(176.25, "rear edge of the case to the foot of the front slope", 0.2),
        h=d_(8.94, "rim of the pad frame above the level strips"),
    ),
    look=dict(type="panel"),
    dims=dict(
        opening_w=est(141.25, "opening in the top cover under it, 0.5 mm inside its foot; one moulding in reality", 0.5),
        opening_d=est(175.2, "opening in the top cover under it", 0.5),
        side_slope_deg=d_(33.0, "slopes left and right", 0.3),
        field_h=h_(5.1, "level field above the strips; the drawing says 5.0"),
        field=dict(x0=h_(41.85, "edge"), x1=h_(168.0, "edge"), y0=h_(6.62, "edge"), y1=h_(68.97, "edge")),
        rim=dict(x0=h_(47.7, "ridge"), x1=h_(162.35, "ridge"), y0=h_(73.37, "ridge"), y1=h_(164.97, "ridge")),
        front_slope_deg=h_(34.7, "rim to the front foot, 12.9 mm in plan", 0.4),
        bevel_deg=h_(28.5, "slope from the rim down to the red ring", 0.5),
        bevel_foot_above_strips=h_(5.15, "where the red ring begins", 0.3),
        display_window=dict(
            outer_w=c_(36.78, "outside of the bevel"),
            outer_d=c_(15.78, "outside of the bevel"),
            clear_w=c_(35.78, "clear opening"),
            clear_d=c_(14.78, "clear opening"),
            r=c_(1.0, "corners"),
        ),
        small_windows=WIN_D,
        key_hole=c_(11.78, "square openings of the keys 1 to 8"),
        write_hole=dict(w=c_(19.78, "openings of WRITE and SHIFT"), d=c_(6.78, "openings of WRITE and SHIFT")),
        lever_slot=dict(
            outer_w=t_(17.2, "outside of the bevel", 0.2),
            outer_d=t_(10.2, "outside of the bevel", 0.2),
            inner_w=t_(14.3, "clear slot", 0.2),
            inner_d=t_(7.0, "clear slot", 0.2),
        ),
        wall=est(2.4, "as the walls of the case", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=CON,
        c="photo",
        src="TOP+HERO+HIGH+COVER+CONN",
        tol=0.15,
        base="the level strips of the case, 33.5 mm above the desk",
    ),
    material="moulded plastic (est ABS), painted",
    colour="#3a3b3b",
    finish=PAINT,
    detail=[
        ONE,
        "Level field in the rear third, then a slope up to a sharp ridge that runs round the pad like a picture frame.",
        "Inside the ridge a 28.5 degree bevel falls 7 mm to the red ring, with mitred corners.",
        "Every window and every key opening has a fine bevel.",
    ],
    maker_part="510640507004 (part of the upper case of the KP3)",
    refs=[
        ("TOP", "from above"),
        ("HERO", "slopes on the right and in front"),
        ("CONN", "outline seen from the front and the rear"),
        ("BHOLD", "corner of the console from close by"),
        ("ADISP", "bevels of the windows"),
        ("DBANK", "front slope and rim"),
        ("EXPL", "No. 1, openings"),
    ],
    build=[
        "Pull the side view (rear slope, level field, rise, rim, front slope) and trim it with the front view (33 degree sides).",
        "Cut the mitred bevel inside the rim down to the ring.",
        "Cut windows, lever slot, eight square key openings and two long ones.",
    ],
    unknown=["thickness and ribs on the inside"],
)

# ---------------------------------------------------------------- 5. TOUCH PAD, from the top down: ring, seals, touch panel, film and plate, lamps in their frame
P.part(
    "pad_frame",
    "Pad frame: red ring round the touch pad with its hidden flange",
    "bezel",
    dict(
        w=x_(110.8, "flange, hidden under the console; 106.5 read, scaled with the ring", 2.0),
        d=x_(88.3, "flange; 86 read, scaled with the ring", 2.0),
        h=h_(2.15, "visible inner wall, from its lower edge to the top of the ring", 0.3),
    ),
    look=dict(type="label"),
    dims=dict(
        ring_outer_w=h_(100.65, "visible ring"),
        ring_outer_d=h_(78.35, "visible ring"),
        ring_outer_r=t_(2.6, "corners", 0.3),
        ring_inner_w=h_(97.1, "opening for the finger"),
        ring_inner_d=h_(74.9, "opening for the finger"),
        ring_w=h_(1.75, "seen from above"),
        top_above_pad=h_(3.8, "top of the ring above the touch surface", 0.3),
        flange_t=est(1.0, "hidden", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rrect(0, 0, 100.45, 78.15, 2.5), holes=[rrect(0, 0, 97.1, 74.9, 0.9)], h=2.15, round=0.45),
            dict(xy=rrect(0, 0, 110.8, 88.3, 1.0), holes=[rrect(0, 0, 97.3, 75.1, 1.0)], h=1.0),
        ],
        c="photo",
        src="TOP+HERO+HIGH",
        tol=0.25,
        base="lower edge of the ring, 1.65 mm above the touch surface",
    ),
    material="moulded plastic, red through",
    colour="#b6252b",
    finish="satin, bright red; rounded upper edge with a highlight",
    detail=[
        "The ring stands 0.15 mm above the foot of the bevel.",
        "Between ring and touch surface lies a dark gap: the black foam seals, set back.",
    ],
    maker_part="pad frame, No. 6 of the exploded view, without a number in the list",
    refs=[
        ("TOP", "from above"),
        ("APAD", "ring with its rounded edge from very close by"),
        ("BMOTION", "ring and bevel"),
        ("EXPL", "No. 6, ring with flange on its own"),
    ],
    build=["Ring 100.65 x 78.35 mm, 1.75 mm wide, upper edge rounded.", "Thin flange under the console."],
    unknown=["size of the flange within 2 mm"],
)
FOAM = dict(
    material="black foam strip, self-adhesive (sponge seal)", colour="#101011", finish="matt", unknown=["thickness when pressed"]
)
P.part(
    "seal_a",
    "Sponge seal A, front and rear",
    "other",
    dict(
        w=x_(103.0, "99 read, scaled with the ring", 2.0),
        d=x_(4.1, "strip"),
        h=h_(1.65, "dark gap between touch surface and ring; 1.3 on the exploded view", 0.3),
    ),
    look=dict(type="other"),
    refs=[("EXPL", "No. 7, on the touch panel"), ("APAD", "dark gap under the ring")],
    build=["Strip on the edge of the touch panel."],
    **FOAM,
)
P.part(
    "seal_b",
    "Sponge seal B, left and right",
    "other",
    dict(
        w=x_(3.5, "strip"),
        d=x_(80.0, "82.8 read, between both strips A", 3.0),
        h=h_(1.65, "dark gap between touch surface and ring", 0.3),
    ),
    look=dict(type="other"),
    refs=[("EXPL", "No. 8, on the touch panel"), ("APAD", "dark gap under the ring")],
    build=["Strip on the edge of the touch panel."],
    **FOAM,
)
TW, TD = 111.0, 90.0
P.part(
    "touch_panel",
    "Touch pad: resistive touch panel",
    "pad",
    dict(
        w=h_(97.1, "field inside the red ring"),
        d=h_(74.9, "field inside the red ring"),
        h=est(0.02, "the surface itself; the glass lies below it", 0.02),
    ),
    look=dict(type="touch_strip", style="sunk xy touchpad", light="#c21f36", photo_color="#1b1c21"),
    dims=dict(
        panel_w=x_(TW, "glass, outside", 3.0),
        panel_d=x_(TD, "glass, outside", 3.0),
        panel_t=x_(1.3, "glass and film", 0.4),
        border=photo(4.0, "SP_TOUCH+INSIDE", "green printed edge with the silver lines, hidden under ring and seals", 1.0),
        tail_w=x_(21.6, "flat cable at its root, then 6.1", 1.5),
        tail_len=x_(46.0, "flat cable toward the front", 3.0),
        below_rim=h_(7.44, "touch surface under the ridge of the console", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rrect(0, 0, TW, TD, 0.5), holes=[rrect(0, 0, TW - 8, TD - 8, 0.5)], h=1.26, at=[0, 0, -1.3], colour="#1d6b4a"
            ),
            dict(box=[TW - 8.02, TD - 8.02, 1.28], at=[0, 0, -1.3], colour="#22252b", alpha=0.12),
            dict(box=[21.6, 3.0, 0.2], at=[4.0, TD / 2 + 1.4, -1.25], colour="#b06a35"),
            dict(box=[6.1, 0.2, 13.4], at=[4.0, TD / 2 + 2.8, -14.5], colour="#b06a35"),
        ],
        c="photo",
        src="TOP+HERO+HIGH+EXPL",
        tol=0.3,
        base="touch surface",
    ),
    material="clear film over glass with a thin air gap, green printed edge, copper coloured flat cable",
    colour="#1b1c21",
    finish="smooth and slightly wavy film: soft mirror with a fine texture, dark blue-grey when the lamps are off",
    light=dict(colour="#c21f36", where="8 x 8 cells shine through from below, red"),
    motion=dict(kind="touch", travel_mm=0, note="senses one finger, x and y; the lamps follow it"),
    maker_part="500415004302, 510374529501 (the same for KP3 and KP3+)",
    refs=[
        ("TOP", "with lit cells"),
        ("APAD", "film and the grid behind it from very close by"),
        ("SP_TOUCH", "the panel on its own"),
        ("T_TOUCH", "the same panel for both units"),
        ("INSIDE", "the panel in front of the lamps"),
        ("EXPL", "No. 9 with its flat cable"),
    ],
    build=[
        "Clear panel 111 x 90 x 1.3 mm, 7.4 mm below the ridge.",
        "Only the 97.1 x 74.9 mm field inside the red ring shows.",
        "Lit cells shine through; keep it glossy but not a perfect mirror.",
    ],
    unknown=["glass thickness against film thickness"],
)
CELLS = """bf2136 bc1e32 18181c 9e1228 18181c 8e1327 1a1a1e a8152b|211f25 1d1d22 1b1c21 1a1b20 6d1428 1c1d22 1c1d22 1c1b21|c5273c 401623 1a1b20 561123 191b20 a81a32 72152a 601225|9d1b30 8a152b 98172d 94162b 17191e 191a1f 1b1c21 1b1a20|1b1b20 b61c32 191a1f 18191e 711125 18191e 8e152a c32136|1a1a1f 191a1f 18191e a9142d 17181d 721125 19191e 1a191e|671022 a6152c 17181d 17181d 4e0f1e 18181d 19191e 610f22|19181d 19181d 4b0e1d 510f1d 921226 4d101d 701123 a01329"""
CELLS = [["#" + c for c in row.split()] for row in CELLS.split("|")]
CELLX, CELLY = (lambda i: round(61.24 + 12.49 * i - 104.95, 3)), (lambda j: round(85.15 + 9.50 * j - 118.4, 3))
lit = lambda c: int(c[1:3], 16) > 0x35
P.part(
    "pad_film",
    "Film and support plate under the touch panel with the picture of the 8 x 8 cells",
    "light",
    dict(
        w=x_(109.0, "support plate, 111.9 read; it must fit into the lamp frame", 2.0),
        d=x_(85.1, "support plate", 2.0),
        h=est(1.1, "between touch panel and lamp frame", 0.5),
    ),
    look=dict(type="label"),
    dims=dict(
        cell_w=t_(11.7, "lit field", 0.2),
        cell_d=t_(8.67, "lit field", 0.2),
        pitch_x=t_(12.49, "eight columns", 0.03),
        pitch_y=t_(9.50, "eight rows", 0.03),
        first_x=t_(61.24, "middle of the left column", 0.1),
        first_y=t_(86.32, "middle of the rear row", 0.1),
        cells=t_(64, "8 x 8 counted; the parts list of the KP3 has 80 red chip lamps in all", 0),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[109.0, 85.1, 1.0], colour="#1a1b20")]
        + [
            dict(box=[11.7, 8.67, 0.05], r=0.2, at=[CELLX(i), CELLY(j), 1.0], colour=c, **(dict(glow=0.8) if lit(c) else {}))
            for j, row in enumerate(CELLS)
            for i, c in enumerate(row)
        ],
        c="photo",
        src="TOP",
        tol=0.2,
        base="top of the lamp frame",
    ),
    material="clear plate with a dark, slightly scattering film (support plate and sheet, est)",
    colour="#1a1b20",
    finish="dark blue-grey when off; the grid of the lamp frame shows faintly as lighter lines 0.8 mm wide",
    light=dict(colour="#c5273c", where="64 cells, red, each with its own brightness", count=64),
    detail=[
        "The colours are the pattern of the maker's straight top picture; on a real unit the lit cells follow the finger or run a pattern.",
        "Every cell is brightest in its middle and fades a little toward its edge.",
    ],
    maker_part="510646506504 (support plate of the KP3)",
    refs=[
        ("TOP", "pattern and colours"),
        ("BMOTION", "lit cells from close by"),
        ("APAD", "cells switched off"),
        ("INSIDE2", "the 64 lamps on the board"),
        ("EXPL", "No. 12 and 13"),
    ],
    build=["Dark sheet with 64 fields of 11.7 x 8.67 mm, 0.8 mm dark gaps.", "Give every field its own light."],
    unknown=["order and thickness of film and plate"],
)
gx0, gx1, gy0, gy1 = 55.0 - 105, 154.9 - 105, 80.4 - 118.0, 156.4 - 118.0
LFR = [
    dict(xy=rrect(0, 0, 116, 94, 1.0), holes=[rrect(0, 0, 112, 89.5, 0.8)], h=14.0),
    dict(
        xy=rrect(0, 0, 112.4, 89.9, 0.5),
        holes=[
            rrect(round(61.24 + 12.49 * i - 105, 3), round(85.15 + 9.5 * j - 118.0, 3), 11.69, 8.70, 0.2)
            for j in range(8)
            for i in range(8)
        ],
        h=12.9,
    ),
    dict(
        xy=own([[43.0, 168.5], [167.0, 168.5], [167.0, 203.4], [46.6, 203.4], [46.6, 176.0], [43.0, 176.0]], 105, 118.0),
        holes=[rrect(round(x - 105, 2), round(193.1 - 118, 2), 21.4, 13.4, 1.0) for x in (59.77, 89.90, 120.06, 150.27)],
        h=1.2,
        at=[0, 0, 2.5],
    ),
    dict(
        xy=own([[163.0, 48.0], [199.5, 48.0], [199.5, 170.8], [163.0, 170.8]], 105, 118.0),
        holes=[ring_pts(188.07 - 105, 61.23 - 118.0, 9.0)]
        + [rrect(round(188.3 - 105, 2), round(y - 118.0, 2), 17.6, 9.6, 0.8) for y in (91.29, 111.28, 131.17)]
        + [rrect(188.34 - 105, 156.33 - 118.0, 21.4, 13.3, 0.8)],
        h=2.0,
        at=[0, 0, 6.7],
    ),
    dict(
        xy=own([[43.0, 48.6], [168.0, 48.6], [168.0, 71.2], [43.0, 71.2]], 105, 118.0),
        holes=[rrect(round(x - 105, 2), round(59.3 - 118.0, 2), 11.6, 11.6, 0.8) for x in KX],
        h=2.0,
        at=[0, 0, 12.0],
    ),
]
P.part(
    "led_frame",
    "Lamp frame: light boxes of the 64 pad lamps and guides of all keys",
    "other",
    dict(
        w=x_(156.5, "left edge of the front wing to the right wing", 3.0),
        d=x_(155.4, "rear block to front wing", 3.0),
        h=x_(14.0, "main board to the rim that carries the touch panel", 1.5),
    ),
    look=dict(type="other"),
    dims=dict(
        box_w=x_(116.0, "rim round the grid", 2.0),
        box_d=x_(94.0, "rim round the grid", 2.0),
        grid_pitch_x=t_(12.49, "as the lit cells", 0.03),
        grid_pitch_y=t_(9.50, "as the lit cells", 0.03),
        web=t_(0.8, "webs of the grid, seen as lines through the film", 0.2),
    ),
    profile=dict(kind="solids", solids=LFR, c="drw", src="EXPL+TOP", tol=1.5, base="upper face of the main board"),
    material="white plastic (est)",
    colour="#e9e6da",
    finish="matt",
    detail=["Hidden: seen only as the grid behind the dark film.", "Its wings hold down the rubber key mats and guide the keys."],
    maker_part="510646502097 (LED frame of the KP3)",
    refs=[("EXPL", "No. 15 on its own"), ("APAD", "the grid through the film"), ("PARTS2", "number")],
    build=["Box with 8 x 8 light shafts under the pad.", "Three wings with openings for the keys."],
    unknown=["exact outline of the wings, screw posts, colour"],
)

# ---------------------------------------------------------------- 6. DISPLAY AND WINDOWS
P.part(
    "window_sheet",
    "Tinted sheet behind display, PROG, BPM and PEAK",
    "lens",
    dict(
        w=est(70.8, "must reach over all four openings (69.8 to 139.7); the exploded view reads 66.9 to 69.6", 1.5),
        d=x_(22.1, "sheet", 1.0),
        h=x_(1.0, "sheet", 0.3),
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=[[-19.3, -11.05], [19.3, -11.05], [19.3, 11.05], [-19.3, 11.05]], h=1.0, alpha=0.4),
            dict(xy=[[-35.4, -11.05], [-19.32, -11.05], [-19.32, 11.05], [-35.4, 11.05]], h=1.0, alpha=0.8),
            dict(xy=[[19.32, -11.05], [35.4, -11.05], [35.4, 11.05], [19.32, 11.05]], h=1.0, colour="#0b0b0e"),
        ],
        c="drw",
        src="EXPL",
        tol=1.0,
        base="1 mm below the underside of the console field",
        note="one sheet; three fields only because each lets another amount of light through: display clear, PEAK darker, PROG and BPM black print with clear letters",
    ),
    material="clear plastic sheet, tinted, black print on it with the letters PROG and BPM left clear (est)",
    colour="#0b0b12",
    finish="glossy, nearly black when the lamps are off",
    maker_part="510646506505 (window of the KP3)",
    refs=[
        ("EXPL", "No. 14 on its own"),
        ("ADISP", "all windows switched off"),
        ("BDISP", "PROG lit, BPM dark"),
        ("DDISP", "PROG lit, digits lit"),
    ],
    build=["One dark glossy sheet under all openings, 2.4 mm below the console field."],
    unknown=["exact outline"],
)
SEG = P.drawing("work/top.json", "COVER")
sx = lambda u: 105 + (u - 104.945) / 1.01143 - 105.12
sy = lambda v: (v - 0.175) / 1.01143 - 36.1
NAMES = "d c f e g b a".split()  # order of the seven shapes of each digit on the drawing
WORD = [set("afeg"), set("fed"), set("fegd"), set("bc")]
DIG = []


def hull(p):
    """the drawing gives every segment as the ring of its pen line: its outer edge is the shape of the segment"""
    p = sorted(set(map(tuple, p)))
    side = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    def half(q):
        h = []
        for v in q:
            while len(h) > 1 and side(h[-2], h[-1], v) <= 0:
                h.pop()
            h.append(v)
        return h[:-1]

    h = half(p) + half(p[::-1])
    return simplify([list(v) for v in h] + [list(h[0])], 0.08)[:-1]


for n in range(4):
    for k, name in enumerate(NAMES):
        i = (47 if n == 0 else 54 if n == 1 else 61 if n == 2 else 68) + k
        on = name in WORD[n]
        DIG.append(
            dict(
                xy=hull([[round(sx(q[0]), 3), round(sy(q[1]), 3)] for q in SEG[i].pts]),
                h=0.06,
                at=[0, 0, 0],
                colour="#ff3f63" if on else "#1d1417",
                **(dict(glow=1.0) if on else {}),
            )
        )
DOTS = [
    dict(
        cyl=[1.25, 0.06],
        at=[round(x - 105.12, 2), round(40.15 - 36.1, 2), 0],
        colour="#ff3f63" if n == 2 else "#1d1417",
        **(dict(glow=1.0) if n == 2 else {}),
    )
    for n, x in enumerate((97.6, 104.95, 112.3, 119.6))
]
P.part(
    "display",
    "Display: four red digits with a point, 7 segments each",
    "display",
    dict(
        w=t_(32.0, "black face of the module", 0.4),
        d=t_(14.2, "black face of the module", 0.5),
        h=x_(10.6, "height of the module, 21.4 to 32.0 above the bottom of the case", 1.5),
    ),
    look=dict(type="display", style="segment", accent="#ff3f63", screen_color="#0a090c"),
    dims=dict(
        digit_h=c_(9.18, "segment a to segment d", 0.15),
        digit_w=c_(5.95, "with the slant", 0.15),
        digit_pitch=c_(7.28, "four digits; 7.46 on the picture", 0.2),
        segment_w=c_(1.07, "stroke"),
        slant_deg=c_(8.0, "digits lean to the right", 1.5),
        point_dia=t_(1.25, "point after each digit", 0.3),
        below_field=h_(3.85, "face of the digits under the level field of the console", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[32.0, 14.2, 10.5], r=0.3, at=[0, 0, -10.55], colour="#0a090c")] + DIG + DOTS,
        c="photo",
        src="TOP+COVER",
        tol=0.2,
        base="face of the digits, 32.25 above the bottom of the case",
    ),
    material="plastic module with 4 red digits",
    colour="#0a090c",
    finish="matt black face; unlit segments dark grey-red",
    light=dict(colour="#ff3f63", where="lit segments, red with a pink core", count=4),
    maker_part="510316521502 (segment LED TOF-3461BH-B9 of the KP3), on the LED spacer 510646502093",
    detail=[
        "The program name shows in four digits, here FLt.1.",
        "Between module and window edge a dark blue strip 1.6 mm wide shows on both sides (#2c2947).",
    ],
    refs=[
        ("TOP", "FLt.1 lit"),
        ("BDISP", "Mod.1 lit from close by"),
        ("ADISP", "digits switched off"),
        ("INSIDE2", "the module on its white spacer"),
        ("COVER", "segment shapes"),
    ],
    build=["Black block under the tinted sheet.", "Segments as separate faces so that any program name can be shown."],
    unknown=["true size of the module"],
)
P.part(
    "lcd_frame",
    "Dark frame round the display module",
    "other",
    dict(
        w=est(37.6, "fills the window left and right of the module", 1.0),
        d=est(16.6, "fills the window", 1.0),
        h=est(2.0, "hidden", 1.0),
    ),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rrect(0, 0, 37.6, 16.6, 0.5), holes=[rrect(0, 0, 32.2, 14.4, 0.3)], h=2.0)],
        c="est",
        src="TOP",
        tol=1.0,
        base="1.6 mm below the face of the digits",
    ),
    material="plastic (est)",
    colour="#1d1a33",
    finish="matt, looks dark blue through the sheet",
    maker_part="510646502099 (LCD frame of the KP3)",
    refs=[
        ("TOP", "dark blue strips beside the digits"),
        ("PARTS2", "LCD frame in the parts list"),
        ("BDISP", "strips from close by"),
    ],
    build=["Thin frame round the module."],
    unknown=["its true shape: it is listed but not drawn in the exploded view"],
)
CLEAR = dict(
    material="clear silicone block, one piece with the WRITE and SHIFT mat",
    colour="#b9bcb6",
    finish="milky, frosted",
    maker_part="510646508542 (WRITE and SHIFT mat with these blocks)",
)
P.part(
    "mode_lamp",
    "Light block under the PROG or BPM window",
    "lamp",
    dict(
        w=t_(13.78, "clear opening above it", 0.2),
        d=t_(5.78, "clear opening above it", 0.2),
        h=est(0.02, "its light is seen in the sheet above it", 0.02),
    ),
    look=dict(type="led", style="label", light="#ff5a70", unlit="#0c0c12"),
    dims=dict(
        block_w=photo(13.9, "SP_WS", "against the 17.96 mm of WRITE", 0.4), block_h=est(12.8, "mat to the tinted sheet", 1.0)
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[-0.3, -13.0], [0, -0.3], [0.4, 0]], w=13.6, d=5.4, r=1.2)],
        c="photo",
        src="SP_WS",
        tol=0.5,
        base="underside of the tinted sheet",
    ),
    light=dict(colour="#e8dfe4", where="the letters in the dark sheet: PROG white-pink when lit, BPM dark"),
    detail=[
        "PROG lights while the display shows the program, BPM while it shows the tempo; the lamp changes with every push on the encoder."
    ],
    refs=[("TOP", "PROG lit, BPM dark"), ("DDISP", "both from close by"), ("SP_WS", "the clear blocks on the mat")],
    build=["Clear block that ends right under the tinted sheet; the letters are clear in the black print."],
    **CLEAR,
)
P.part(
    "peak_lamp",
    "Light block under the PEAK window",
    "led",
    dict(
        w=t_(13.78, "clear opening above it", 0.2),
        d=t_(5.78, "clear opening above it", 0.2),
        h=est(0.02, "its light is seen in the sheet above it", 0.02),
    ),
    look=dict(type="led", light="#ff5460", unlit="#0c0c12"),
    dims=dict(spot_dia=t_(3.0, "bright spot of the lamp", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[-0.3, -13.0], [0, -0.3], [0.4, 0]], w=13.6, d=5.4, r=1.2),
            dict(cyl=[3.0, 0.03], at=[0.3, 0.8, 0], colour="#ff5460", glow=1.0),
        ],
        c="photo",
        src="TOP+SP_WS",
        tol=0.5,
        base="underside of the tinted sheet",
    ),
    light=dict(colour="#ff5460", where="round spot in the middle of the window, red when the input is too loud"),
    refs=[("TOP", "lit spot"), ("BDISP", "window dark"), ("SP_WS", "the clear block on its small mat")],
    build=["Clear block right under the tinted sheet, one red lamp below it."],
    **CLEAR,
)

# ---------------------------------------------------------------- 7. KEYS: silicone keys that stand on four mats; the letters are printed on the keys
GREY, INK = "#59646b", "#191b1e"
RUB = dict(
    finish="cloudy blue-grey silicone, satin; upper edges rounded, lit from below when on",
    mount="one piece with its rubber mat on the main board, carbon contact and lamp below",
)
MATZ = 17.15  # underside of the mats = upper face of the main board


def key(w, d, r, top, floor, out=0.6):
    """a key as high as it stands: base = the face of the case it comes out of; floor = floor of its mat, both above the bottom of the case"""
    return [
        dict(
            inset=[[-out, floor], [0, 0.0], [0.05, round(top - 0.55, 2)], [0.2, round(top - 0.18, 2)], [0.55, top]], w=w, d=d, r=r
        )
    ]


PRESS = lambda t=1.0: dict(kind="press", axis="z", travel_mm=est(t, "rubber key", 0.5))
KREF = [("TOP", "size and place, lit and unlit"), ("HERO", "height above the case")]
P.part(
    "key_wide",
    "HOLD and SAMPLING key",
    "button",
    dict(
        w=t_(20.5, "both read 20.6 and 20.4"),
        d=t_(12.3, "both read 12.45 and 12.1", 0.2),
        h=h_(1.65, "HOLD 1.74, SAMPLING 1.56 above the level strip", 0.12),
    ),
    look=dict(type="button", style="lit_full", light="#d2c5d8", cap_color=GREY),
    dims=dict(
        opening_w=c_(21.78, "opening in the case"),
        opening_d=c_(13.78, "opening in the case"),
        opening_corner_r=c_(1.5, "opening", 0.3),
        corner_r=t_(1.2, "vertical corners", 0.3),
        top_edge_r=photo(0.55, "SP_HOLD+CKEYS", "rounded upper edge", 0.2),
        height_above_mat=x_(12.9, "HOLD 12.8, SAMPLING 13.0", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=key(20.5, 12.3, 1.3, 1.65, -11.3),
        c="photo",
        src="TOP+HERO+EXPL",
        tol=0.15,
        base="the level strip of the case",
    ),
    material="silicone rubber, translucent",
    colour=GREY,
    light=dict(colour="#d2c5d8", where="whole key, cool white when on"),
    motion=PRESS(),
    maker_part="510500502533 (rubber key 3 of the KP3)",
    refs=KREF
    + [
        ("BHOLD", "HOLD lit from close by"),
        ("CKEYS", "SAMPLING switched off"),
        ("SP_HOLD", "both keys on their mats"),
        ("EXPL", "height above the mat"),
    ],
    build=["Block 20.5 x 12.3 mm, 1.65 mm above the case, edges rounded 0.55 mm.", "Gap of 0.65 mm to the case all round."],
    unknown=["press travel"],
    **RUB,
)
P.part(
    "key_small",
    "AUTO BPM, PAD MOTION and MUTE key",
    "button",
    dict(w=t_(16.5, "cap"), d=t_(8.4, "cap"), h=h_(1.53, "AUTO BPM 1.59, PAD MOTION 1.44, MUTE 1.55 above the level strip", 0.1)),
    look=dict(type="button", style="lit_full", light="#d2c5d8", cap_color=GREY),
    dims=dict(
        opening_w=c_(17.78, "opening in the case"),
        opening_d=c_(9.78, "opening in the case"),
        opening_corner_r=c_(1.5, "opening", 0.3),
        corner_r=t_(1.2, "vertical corners", 0.3),
        height_above_mat=x_(13.0, "three keys, 12.8 to 13.3", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=key(16.5, 8.4, 1.2, 1.53, -11.4),
        c="photo",
        src="TOP+HERO+EXPL",
        tol=0.15,
        base="the level strip of the case",
    ),
    material="silicone rubber, translucent",
    colour=GREY,
    light=dict(colour="#d2c5d8", where="whole key, cool white when on"),
    motion=PRESS(),
    maker_part="510500502533 (rubber key 3 of the KP3)",
    refs=KREF
    + [
        ("CKEYS", "all three switched off"),
        ("BMOTION", "PAD MOTION lit"),
        ("SP_HOLD", "the keys on their mat"),
        ("EXPL", "No. 18"),
    ],
    build=["Block 16.5 x 8.4 mm, 1.5 mm above the case."],
    unknown=["press travel"],
    **RUB,
)
P.part(
    "key_tap",
    "TAP/RANGE key, round",
    "button",
    dict(dia=t_(16.5, "cap"), h=h_(1.81, "above the level strip", 0.1)),
    look=dict(type="button", style="round lit_full", light="#e46975", cap_color=GREY),
    dims=dict(
        opening_dia=c_(16.78, "opening in the case; 17.4 seen on the picture", 0.4),
        height_above_mat=x_(13.2, "read on the drawing", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -11.5], [8.75, -11.5], [8.2, 0], [8.17, 1.26], [8.03, 1.63], [7.7, 1.81], [0, 1.81]])],
        c="photo",
        src="TOP+HERO+EXPL",
        tol=0.2,
        base="the level strip of the case",
    ),
    material="silicone rubber, translucent",
    colour=GREY,
    light=dict(colour="#e46975", where="whole key, red, blinks with the tempo"),
    motion=PRESS(),
    maker_part="510500502533 (rubber key 3 of the KP3)",
    refs=KREF + [("BMOTION", "from close by, dark"), ("SP_HOLD", "on its mat"), ("EXPL", "No. 18")],
    build=["Round key, 1.8 mm above the case."],
    unknown=["press travel"],
    **RUB,
)
P.part(
    "key_write",
    "WRITE and SHIFT key, long and narrow",
    "button",
    dict(w=t_(17.96, "cap"), d=t_(5.17, "cap"), h=h_(1.41, "above the level field of the console", 0.1)),
    look=dict(type="button", style="lit_full", light="#d2c5d8", cap_color=GREY),
    dims=dict(
        hole_w=c_(19.78, "opening in the console"),
        hole_d=c_(6.78, "opening in the console"),
        corner_r=t_(1.0, "vertical corners", 0.3),
        height_above_mat=x_(17.9, "both keys", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=key(17.96, 5.17, 1.1, 1.41, -16.5, 0.7),
        c="photo",
        src="TOP+HERO+EXPL",
        tol=0.15,
        base="the level field of the console",
    ),
    material="silicone rubber, translucent",
    colour=GREY,
    light=dict(colour="#d2c5d8", where="whole key, cool white when on"),
    motion=PRESS(),
    maker_part="510646508542",
    refs=KREF + [("BDISP", "both from close by"), ("SP_WS", "both on their mat"), ("EXPL", "No. 16")],
    build=["Narrow block 17.96 x 5.17 mm, 1.4 mm above the console."],
    unknown=["press travel"],
    **RUB,
)
P.part(
    "key_memory",
    "Key 1 to 8",
    "button",
    dict(w=t_(10.05, "cap"), d=t_(10.05, "cap"), h=h_(1.37, "above the level field of the console", 0.1)),
    look=dict(type="button", style="lit_full", light="#e06370", cap_color=GREY),
    dims=dict(
        hole_w=c_(11.78, "square opening in the console"),
        corner_r=t_(1.3, "vertical corners", 0.3),
        pitch=d_(15.0, "all eight keys", 0.05),
        height_above_mat=x_(17.9, "keys 1, 4 and 8", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=key(10.05, 10.05, 1.3, 1.37, -16.5, 0.6),
        c="photo",
        src="TOP+HERO+EXPL",
        tol=0.15,
        base="the level field of the console",
    ),
    material="silicone rubber, translucent",
    colour=GREY,
    light=dict(colour="#e06370", where="whole key, red"),
    motion=PRESS(),
    maker_part="510500502532 (rubber key 2 of the KP3)",
    refs=KREF + [("BDISP", "keys 2 to 7 from close by"), ("SP_18", "all eight on their mat"), ("EXPL", "No. 17")],
    build=["Square block 10.05 mm, 1.4 mm above the console."],
    unknown=["press travel"],
    **RUB,
)
P.part(
    "key_bank",
    "Sample bank key A to D",
    "button",
    dict(
        w=t_(20.2, "cap"),
        d=t_(12.3, "cap"),
        h=h_(2.83, "level top above the sloping front band at the middle of the key: 1.9 at the rear, 3.8 at the front", 0.12),
    ),
    look=dict(type="button", style="lit_full", light="#59b579", cap_color=GREY),
    dims=dict(
        opening_w=c_(21.78, "opening in the case"),
        opening_d=c_(13.78, "opening in the case"),
        opening_corner_r=c_(1.5, "opening", 0.3),
        corner_r=t_(1.3, "vertical corners", 0.3),
        pitch=d_(30.0, "all four keys", 0.05),
        height_above_mat=x_(11.15, "four keys, 11.0 to 11.5", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=key(20.2, 12.3, 1.3, 2.83, -8.8),
        c="photo",
        src="TOP+HERO+EXPL",
        tol=0.15,
        base="the front band at the middle of the key; the key stands upright, its top is level",
    ),
    material="silicone rubber, translucent",
    colour=GREY,
    light=dict(colour="#59b579", where="whole key: green, red or yellow, from a two-colour lamp"),
    motion=PRESS(),
    maker_part="510500502534 (rubber key 4 of the KP3)",
    refs=KREF
    + [
        ("DBANK", "all four from the side, lit green, yellow and red"),
        ("CRIGHT", "key D switched off"),
        ("SP_AD", "all four on their mat"),
        ("EXPL", "No. 19"),
    ],
    build=["Block 20.2 x 12.3 mm with a level top on the sloping band."],
    unknown=["press travel"],
    **RUB,
)
MAT = dict(
    material="silicone rubber, clear, with black carbon contacts below",
    colour="#cfcfca",
    finish="milky clear",
    unknown=["shape of the contact domes below"],
)
MATP = lambda w, d, holes=(): dict(
    kind="solids",
    solids=[
        dict(xy=rrect(0, 0, w, d, 0.6), holes=[ring_pts(x, y, 2.9, 20) for x, y in holes], h=2.5),
        dict(xy=rrect(0, 0, w, d, 0.6), holes=[rrect(0, 0, w - 2.6, d - 2.6, 0.4)], h=3.0),
    ],
    c="drw",
    src="EXPL",
    tol=0.6,
    base="upper face of the main board",
)
P.part(
    "mat_memory",
    "Rubber mat of the keys 1 to 8",
    "other",
    dict(w=x_(122.8, "mat", 0.6), d=x_(19.7, "mat", 0.6), h=x_(3.0, "rim; the floor lies 0.5 lower", 0.4)),
    look=dict(type="other"),
    profile=MATP(122.8, 19.7),
    maker_part="510500502532 (KP3)",
    refs=[("SP_18", "mat with its keys"), ("EXPL", "No. 17"), ("INSIDE", "its underside with the carbon contacts")],
    build=["Flat mat with a raised rim; the keys are one piece with it."],
    **MAT,
)
P.part(
    "mat_bank",
    "Rubber mat of the keys A to D",
    "other",
    dict(w=x_(118.2, "mat", 0.6), d=x_(22.1, "mat", 0.6), h=x_(3.0, "rim; the floor lies 0.5 lower", 0.4)),
    look=dict(type="other"),
    dims=dict(hole_dia=photo(5.8, "SP_AD", "three holes between the keys", 0.5)),
    profile=MATP(118.2, 22.1, ((-30.0, 0), (0, 0), (30.0, 0))),
    maker_part="510500502534 (KP3)",
    refs=[("SP_AD", "mat with its keys and three holes"), ("EXPL", "No. 19")],
    build=["Flat mat with a raised rim and three holes."],
    **MAT,
)
P.part(
    "mat_right",
    "Rubber mat of TAP/RANGE to SAMPLING",
    "other",
    dict(w=x_(29.2, "mat", 0.6), d=x_(119.2, "mat", 0.6), h=x_(3.0, "rim; the floor lies 0.5 lower", 0.4)),
    look=dict(type="other"),
    dims=dict(hole_dia=photo(5.8, "SP_HOLD", "two holes", 0.5)),
    profile=MATP(29.2, 119.2, ((0, -32.4), (0, 35.0))),
    maker_part="510500502533 (KP3)",
    refs=[("SP_HOLD", "mat with its keys and two holes"), ("EXPL", "No. 18")],
    build=["Flat mat with a raised rim and two holes."],
    **MAT,
)
P.part(
    "mat_hold",
    "Rubber mat of HOLD",
    "other",
    dict(w=x_(29.1, "mat", 0.6), d=x_(21.2, "mat", 0.6), h=x_(3.0, "rim; the floor lies 0.5 lower", 0.4)),
    look=dict(type="other"),
    profile=MATP(29.1, 21.2),
    maker_part="510500502533 (KP3), torn off the right mat",
    refs=[("SP_HOLD", "small mat at the end of the right one"), ("EXPL", "drawn on its own at the left")],
    build=["Small mat, torn off the right one at a thin web."],
    **MAT,
)
P.part(
    "mat_write",
    "Rubber mat of WRITE and SHIFT with the PROG and BPM light blocks",
    "other",
    dict(
        w=photo(42.8, "SP_WS", "against the 17.96 mm of WRITE", 1.0),
        d=photo(23.5, "SP_WS", "seen at an angle", 2.0),
        h=x_(3.0, "rim; the floor lies 0.5 lower", 0.4),
    ),
    look=dict(type="other"),
    profile=MATP(42.8, 23.5),
    maker_part="510646508542",
    refs=[("SP_WS", "mat with two keys and two clear blocks"), ("EXPL", "No. 16")],
    build=["Flat mat with a raised rim."],
    **MAT,
)
P.part(
    "mat_peak",
    "Small rubber mat of the PEAK light block",
    "other",
    dict(
        w=photo(18.0, "SP_WS", "long side, seen at an angle", 1.5),
        d=photo(11.6, "SP_WS", "against the 17.96 mm of WRITE", 1.0),
        h=x_(3.0, "as the others", 0.5),
    ),
    look=dict(type="other"),
    profile=MATP(18.0, 11.6),
    maker_part="510646508542, torn off the WRITE and SHIFT mat",
    refs=[("SP_WS", "small mat at the side of the large one")],
    build=["Small mat under the PEAK window."],
    **MAT,
)

# ---------------------------------------------------------------- 8. LEVER, SLIDER, KNOBS
AX = [0.4944, -0.0027, 0.8692]  # the lever leans 29.6 degrees toward LINE
RIB = [[0, 0], [2.25, 0], [2.25, 4.0]]
for i in range(27):
    s0 = 4.0 + 0.5 * i
    RIB += [[2.25, round(s0 + 0.1, 2)], [2.13, round(s0 + 0.2, 2)], [2.13, round(s0 + 0.3, 2)], [2.25, round(s0 + 0.4, 2)]]
RIB += [[2.25, 18.2], [1.8, 18.75], [0, 18.75]]
P.part(
    "lever",
    "Input lever: MIC or LINE",
    "lever",
    dict(
        dia=t_(4.5, "rod", 0.2),
        h=photo(9.7, "REAR+FRONT", "highest point of the tip above the level field; the drawing gives 10.18", 0.3),
    ),
    look=dict(type="switch", style="toggle lever", shape="toggle", position=1, cap_color="#c9cac8"),
    dims=dict(
        length=photo(18.75, "TOP+HERO+REAR", "pivot to the middle of the tip; the shop says the lever is 17 mm long", 0.5),
        lean_deg=photo(29.6, "TOP+REAR", "to each side; the drawing says 30", 0.7),
        tip_dia=d_(3.6, "flat end inside the chamfer", 0.3),
        groove_pitch=photo(0.5, "AKNOB+CLINE", "fine rings over the whole length", 0.15),
        pivot_below_field=photo(8.1, "TOP+HERO+REAR", "turning point", 1.0),
        lever_len=tp(17.0, "T_LEVER", "length of the aluminium lever", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=RIB, at=[0, -0.1, -8.1], axis=AX, metal=True)],
        c="photo",
        src="TOP+HERO+REAR",
        tol=0.3,
        base="the level field of the console at the middle of the slot",
    ),
    material="aluminium",
    colour="#c9cac8",
    finish="bright metal with fine turned rings, plain chamfered flat tip",
    motion=dict(
        kind="toggle",
        axis="y",
        positions=2,
        angle_deg=photo(59, "TOP+REAR", "29.6 to each side", 1.5),
        note="left (toward x = 0) MIC, right LINE; the maker's pictures show LINE",
    ),
    maker_part="510374522018, 500375018300 (toggle switch TS-22E01)",
    refs=[
        ("AKNOB", "rings and tip from close by"),
        ("CLINE", "lever at LINE from behind"),
        ("DKNOB", "from behind"),
        ("SP_LEVER", "the whole switch on its own"),
        ("T_LEVER", "length of the lever"),
        ("TOP", "place and lean"),
        ("REAR", "height"),
    ],
    build=[
        "Rod dia 4.5 mm with rings every 0.5 mm, chamfered end.",
        "Lean it 29.6 degrees about a point 8 mm below the console.",
    ],
    unknown=["true depth of the turning point within 1 mm"],
)
P.part(
    "lever_mask",
    "Dark disc under the lever slot",
    "other",
    dict(dia=x_(30.0, "drawn by hand: 27.9 to 32.2", 3.0), h=est(0.8, "thin sheet", 0.4)),
    look=dict(type="other"),
    dims=dict(hole_dia=x_(9.8, "drawn; on the real unit it sits close round the rod", 3.0)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=ring_pts(0, 0, 15.0, 48), holes=[ring_pts(1.6, 0, 3.2, 24)], h=0.8)],
        c="drw",
        src="EXPL",
        tol=3.0,
        base="1.4 mm below the underside of the console field",
    ),
    material="black felt or soft rubber (est)",
    colour="#141414",
    finish="dead matt",
    maker_part="510500501515 (switch mask of the KP3)",
    refs=[("EXPL", "No. 20 on its own"), ("AKNOB", "dark mask in the slot"), ("PARTS2", "number")],
    build=["Black disc with a hole; it slides with the lever and closes the slot."],
    unknown=["thickness, material"],
)
TWO = "two photos of real units show it in different places; the maker's top picture has it at the rear end"
SL_X, SL_Y0, SL_Y1 = 21.71, 87.57, 140.75
waist = [dict(cyl=[143.6, 12], at=[0, s * 75.43, -1.0], axis=[0, s * -0.0784, 0.9969], cut=True) for s in (-1, 1)]
P.part(
    "level_cap",
    "LEVEL slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t_(19.4, "18.95 at the top, 20.0 at the foot"),
            d=t_(8.2, "7.45 at the top, 8.66 at the foot", 0.15),
            h=h_(7.65, "body of the cap", 0.2),
            color="#4a403d",
            finish="black chrome",
            line=False,
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        top_w=t_(18.95, "upper face"),
        top_d=t_(7.45, "upper face at its ends", 0.15),
        foot_w=c_(20.0, "lower edge"),
        foot_d=c_(8.66, "lower edge"),
        gap_under=h_(2.5, "lower edge above the level strip", 0.3),
        top_above_strip=h_(10.15, "upper face", 0.2),
        hollow_front_rear=t_(0.7, "front and rear face are hollow in plan: this much in the middle", 0.15),
        groove_w=c_(1.18, "groove across the middle of the upper face"),
        groove_depth=photo(0.45, "SP_CAP", "groove", 0.2),
        edge_r=photo(0.4, "SP_CAP", "edges", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 2.5], [0.52, 10.15]], w=20.0, d=8.66, r=0.7, round=0.3)]
        + [dict(w_, at=[0, w_["at"][1], 1.5]) for w_ in waist]
        + [
            dict(box=[22, 1.18, 1.0], at=[0, 0, 9.7], cut=True),
            dict(box=[1.2, 4.2, 7.0], at=[0, 0, -3.0], colour="#c4c4c0", metal=True),
        ],
        c="photo",
        src="TOP+HERO+COVER",
        tol=0.2,
        base="the level strip of the case",
    ),
    material="plastic, black chrome plated",
    colour="#4a403d",
    finish="mirror, smoked chrome; worn units show scratches along the groove",
    motion=dict(kind="slide", axis="y", travel_mm=tp(45, "T_SLIDE", "travel of the slider", 1.0)),
    mount="pushed on the 15 mm metal lever of the slider",
    maker_part="510646502095",
    refs=[
        ("TOP", "from above, at its rear end"),
        ("SP_CAP", "the cap on its own"),
        ("CLEVEL", "cap and slot from close by"),
        ("DKNOB", "from behind"),
        ("COVER", "outline and groove"),
        ("FRONT", "height"),
    ],
    build=[
        "Block 20 x 8.66 mm at the foot, 18.95 x 7.45 mm at the top, 7.65 mm high.",
        "Hollow front and rear face, radius about 72 mm.",
        "Groove 1.2 mm wide across the middle.",
        "Silver tab 1.2 mm wide below it in the slot.",
    ],
    unknown=["inside"],
)
P.part(
    "slider_body",
    "Slider under the LEVEL slot",
    "other",
    dict(w=x_(9.0, "body", 0.8), d=x_(59.5, "body", 1.0), h=x_(4.4, "board to the upper face of the body", 1.0)),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9.0, 59.5, 4.4], colour="#a9a9a5", metal=True),
            dict(box=[2.0, 50, 0.05], at=[0, 0, 4.4], colour="#101010"),
        ],
        c="drw",
        src="EXPL",
        tol=1.0,
        base="upper face of the main board",
    ),
    material="sheet steel body",
    colour="#a9a9a5",
    finish="bright metal",
    maker_part="510374524026 (RA4522F, 5 kOhm, 45 mm travel)",
    refs=[
        ("SP_SLIDE", "the slider on its own"),
        ("T_SLIDE", "travel and lever"),
        ("INSIDE", "in place on the board"),
        ("EXPL", "place on the board"),
    ],
    build=["Metal box under the slot; only the tab shows."],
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
    colour="#575052",
    finish="mirror, smoked chrome; the round field on top has fine turned rings that show two light fans",
)
KNOB_D = dict(
    foot_dia=d_(18.8, "lower edge", 0.2),
    side_top_dia=d_(19.0, "upper end of the side", 0.2),
    shoulder_top_dia=d_(12.0, "inner end of the conical shoulder", 0.2),
    disc_dia=t_(11.2, "flat round field", 0.2),
    gap_below=d_(0.82, "lower edge above the level strip"),
    side_h=d_(9.45, "lower edge to the shoulder"),
    recesses=t_(12, "every 30 degrees", 0),
    recess_w_side=t_(1.7, "flat strip on the side", 0.2),
    recess_w_top=t_(1.0, "inner end", 0.2),
    recess_depth_side=photo(0.25, "SP_ENC2", "against the 20 mm of the knob", 0.1),
    recess_depth_shoulder=photo(0.5, "SP_ENC2", "against the 20 mm of the knob", 0.15),
)
KR = [
    ("TOP", "recesses and top field"),
    ("REAR", "height and side line"),
    ("CONN", "side view as a drawing"),
    ("AKNOB", "real unit from close by"),
    ("DKNOB", "from behind"),
]
P.part(
    "knob_volume",
    "INPUT VOLUME and FX DEPTH knob, black chrome with a pointer groove",
    "knob",
    dict(dia=t_(19.8, "widest place, 1.5 mm above the case", 0.15), h=d_(12.82, "above the level strip")),
    look=dict(type="knob", style="knob_pointer fluted metal", cap_color="#8c8683", body_color="#4b4346", ribs=12),
    dims=dict(
        KNOB_D,
        pointer_w=t_(1.86, "groove", 0.12),
        pointer_from=t_(0.5, "begins this far in front of the middle", 0.2),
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
        src="TOP+REAR+CONN",
        tol=0.2,
        base="the level strip of the case",
    ),
    detail=[
        "Conical shoulder with twelve flat-bottomed recesses that run on down the side as shallow flat strips.",
        "At the pointer one recess is wider and runs over the top field as a groove to just past the middle.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=est(300, "usual pot; the panel has no scale", 20),
        note="shown with the pointer to the rear, as in the maker's pictures",
    ),
    mount="pushed on a 6 mm shaft with a flat, 15 to 20 mm long (pot list)",
    maker_part="510646502094",
    refs=KR + [("SP_VR", "the knob on its own"), ("CLINE", "from behind, with its groove")],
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
    dict(dia=t_(19.8, "widest place; the spare part page says 20 mm", 0.15), h=d_(12.82, "above the level strip")),
    look=dict(type="encoder", style="fluted metal", cap_color="#8c8683", body_color="#4b4346", ribs=12),
    dims=dict(KNOB_D, dia_shop=tp(20, "T_ENC", "diameter", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=CORE, metal=True)] + [dict(tooth(30 * k, 30 * k + 30), metal=True) for k in range(12)],
        rz=OUT,
        c="photo",
        src="TOP+REAR+CONN",
        tol=0.2,
        base="the level strip of the case",
    ),
    detail=["As the volume knob, without pointer: twelve equal recesses."],
    motion=dict(
        kind="rotate", axis="z", endless=True, push=True, note="turn for the program or tempo, push to change between both"
    ),
    mount="pushed on the shaft of an encoder with push switch (RE111F)",
    maker_part="510500502535",
    refs=KR
    + [
        ("DENC", "from the side, 2,048 px"),
        ("SP_ENC", "the knob on its own"),
        ("SP_ENC2", "large picture: depth of the recesses"),
        ("T_ENC", "20 mm"),
    ],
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
    dict(dia=d_(11.0, "at its foot"), h=t_(8.65, "front face before the wall", 0.2)),
    look=dict(type="knob", style="knob_pointer ribbed", cap_color="#1a1a1b", body_color="#141415", ribs=KN),
    dims=dict(
        front_dia=f_(10.2, "at the front face"),
        face_field_dia=d_(8.47, "smooth front field"),
        face_hollow_dia=d_(6.05, "inner ring of the front field"),
        pointer_w=d_(1.0, "white line", 0.1),
        pointer_over_face=t_(0.8, "the line stands proud of the front face", 0.2),
        pointer_len=d_(4.71, "from the middle over the edge"),
        hole_dia=f_(13.8, "dark round opening in the wall"),
        ribs=photo(KN, "CRIGHT+CLEFT", "counted on the visible half and doubled", 2),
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
        src="FRONT+TOP+CONN+CRIGHT",
        tol=0.25,
        base="the front wall at the middle of the knob",
    ),
    material="plastic in two colours",
    colour="#141415",
    finish="satin black, white line",
    motion=dict(
        kind="rotate", axis="z", range_deg=est(300, "usual pot", 20), note="shown with the pointer up, as in the maker's picture"
    ),
    mount="pushed on the shaft of a pot that lies on the front board",
    maker_part="500620040700 (P423-90F, two-colour knob of the KP3)",
    refs=[
        ("FRONT", "straight on"),
        ("CONN", "front view as a drawing"),
        ("CRIGHT", "TRIM from close by"),
        ("CLEFT", "VOLUME from close by"),
        ("DFRONT", "VOLUME, 2,048 px"),
        ("EXPL", "No. 10"),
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
    "6.3 mm socket PHONES and MIC",
    "socket",
    dict(dia=d_(10.7, "black nose", 0.12), protrude=t_(1.9, "wall to the end of the nose", 0.2)),
    look=dict(type="socket", style="jack_6_35 gold"),
    dims=dict(
        nose_edge_dia=d_(10.4, "flat end inside the chamfer"),
        ring_outer_dia=photo(9.6, "CRIGHT+CLEFT", "gold ring against the black nose", 0.4),
        ring_lip_dia=d_(7.4, "step in the ring"),
        bore=d_(6.4, "bore"),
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
        src="FRONT+CONN+TOP+CRIGHT",
        tol=0.2,
        base="the front wall at the middle of the socket",
    ),
    material="black moulded body, gold plated ring",
    colour="#131314",
    finish="satin black, polished gold funnel",
    maker_part="510450520009 (MJ-084, stereo, PHONES), 510450520008 (MJ-081, mono, MIC)",
    refs=[
        ("FRONT", "straight on"),
        ("CRIGHT", "MIC from close by"),
        ("CLEFT", "PHONES from close by"),
        ("SP_JACK", "the socket on its own"),
        ("CONN", "circles of the front view"),
    ],
    build=["Black sleeve dia 10.7 that ends 1.9 mm before the wall.", "Gold funnel from 9.6 to the 6.4 mm bore.", "Dark inside."],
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
        w=d_(99.9, "at the bottom of the case"),
        d=t_(10.2, "1 mm behind the wall to the middle of the bow", 1.0),
        h=d_(22.0, "bottom of the case to its upper edge"),
    ),
    look=dict(type="panel"),
    dims=dict(
        top_w=d_(92.3, "straight part of the upper edge"),
        corner_r=d_(3.0, "upper corners"),
        gap=d_(0.2, "to the case all round", 0.1),
        bow_radius=t_(583, "front face in plan", 60),
        bow_middle_y=t_(215.15, "front face in the middle, without the scoop", 0.2),
        bow_end_y=t_(212.97, "front face 49 mm from the middle", 0.2),
        scoop=dict(
            w=d_(38.7, "between both upright edges"),
            top_z=d_(20.47, "upper end above the bottom of the case", 0.5),
            depth_bottom=t_(4.73, "in the middle at the lower edge", 0.25),
            radius_bottom=t_(42.1, "curve of the lower edge in plan", 2.0),
        ),
        slot=dict(
            w=d_(23.4, "opening"), z0=d_(8.09, "lower edge"), z1=d_(12.14, "upper edge"), bevel=d_(0.47, "above and below")
        ),
    ),
    profile=dict(
        kind="solids",
        solids=DOOR,
        c="photo",
        src="TOP+FRONT+CONN",
        tol=0.3,
        base="bottom of the case; own y counts from y = 205",
        note="the middle is built of thin layers only because the builder has no loft; the real scoop is one smooth surface that runs from the bow at z 20 to the 42 mm curve at the lower edge, between two upright edges",
    ),
    material="moulded plastic",
    colour="#212226",
    finish="smooth satin, darker and less grainy than the painted case; thin rounded upper lip",
    detail=[
        "A card sign is sunk into its left half (x 63 to 78, 7.4 to 12.3 mm above the bottom of the case): leave the zone blank.",
        "The KP3+ has no lettering in the right half; the KP3 has.",
        "The slot follows the curve of the scoop.",
    ],
    maker_part="510646502096 (SD frame of the KP3)",
    refs=[
        ("FRONT", "straight on"),
        ("CDOOR", "scoop, slot and lip from close by"),
        ("GPADS", "with a card in the slot"),
        ("CONN", "front view as a drawing"),
        ("EXPL", "No. 11 on its own"),
        ("CARD", "how the card goes in"),
    ],
    build=[
        "Plate with a bowed front (radius 583 mm) and rounded upper corners.",
        "Loft the scoop: at z 20 the bow itself, at the lower edge a 42 mm arc 4.7 mm deep.",
        "Cut the 23.4 x 4 mm slot through the scoop.",
    ],
    unknown=["inside, how it is held"],
)
P.part(
    "card_socket",
    "SD card socket behind the slot",
    "socket",
    dict(
        w=x_(27.8, "metal cover", 1.0),
        hgt=est(3.2, "socket for full size SD cards", 0.5),
        protrude=est(0.0, "lies 8 mm behind the front face", 0.1),
    ),
    look=dict(type="socket", style="sd_card"),
    standard="sd-card",
    dims=dict(
        depth=x_(28.6, "front to rear", 1.0),
        mouth_w=est(24.4, "an SD card is 24 mm wide", 0.4),
        mouth_h=est(2.5, "an SD card is 2.1 mm thick", 0.4),
    ),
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
        c="drw",
        src="EXPL",
        tol=1.0,
        base="its front edge, 8 mm behind the wall",
    ),
    material="sheet steel cover, black plastic",
    colour="#b9b9b6",
    finish="bright metal in the dark",
    maker_part="510474510501 (AXA273021T)",
    refs=[
        ("EXPL", "on the front board"),
        ("CARD", "card and slot"),
        ("GPADS", "a card in the slot"),
        ("INSIDE3", "the socket on its board"),
    ],
    build=["Flat metal box right behind the slot."],
    unknown=["exact model on the KP3+"],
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
        src="REAR+TOP+CONN+CLINE",
        tol=0.2,
        base="the rear wall at the middle of the socket",
    )


for side, colour, what in (("r", "#b4363b", "red"), ("l", "#e6e2de", "white")):
    P.part(
        f"rca_{side}",
        f"RCA socket, {what} ({'right' if side == 'r' else 'left'})",
        "socket",
        dict(dia=d_(8.3, "barrel"), protrude=t_(3.5, "wall to the end of the barrel", 0.2)),
        look=dict(type="socket", style="rca_red" if side == "r" else "rca_white"),
        standard="rca-panel",
        dims=dict(
            ring_inner_dia=d_(6.3, "rim of the barrel"),
            bore=d_(3.5, "hole for the pin"),
            base_dia=d_(10.0, "black base in the wall"),
            hole_dia=r_(11.25, "opening in the wall"),
            spacing=d_(14.0, "L to R; the pairs stand 28.7 mm apart (L to L)", 0.1),
        ),
        profile=rca(colour, what),
        material=f"gold plated barrel, {what} plastic inside",
        colour="#c1a062",
        finish=f"polished gold, {what} insert set back 0.7 mm",
        detail=["The dark opening round the barrel has a small notch at the top."],
        maker_part="510450520010 (RCA-204G-04, two pairs), shield 510450520011",
        refs=[
            ("REAR", "straight on"),
            ("CLINE", "from close by"),
            ("DREAR", "2,048 px"),
            ("CONN", "circles of the rear view"),
            ("INSIDE3", "on the jack board"),
            ("TOP", "how far it sticks out"),
        ],
        build=[
            "Gold tube dia 8.3 with a rounded rim.",
            "Coloured insert with a 3.5 mm hole.",
            "Dark gap to the 11.25 mm opening.",
        ],
        unknown=["contacts inside"],
    )
RD = P.drawing("work/rear.json", "CONN")
PIN = [
    simplify([[round(-(q[0] - 117.12), 3), round(-(q[1] - 18.99), 3)] for q in RD[i].pts], 0.03)
    for i in (1045, 1046, 1047, 1048, 1049)
]
P.part(
    "din",
    "MIDI socket, 5 pin DIN",
    "socket",
    dict(dia=r_(15.0, "metal shell", 0.3), protrude=est(0.0, "the shell ends about 1 mm inside the wall", 0.5)),
    look=dict(type="socket", style="din"),
    standard="din-5-180",
    dims=dict(
        hole_dia=r_(17.8, "round opening in the wall with a small bevel", 0.2),
        hole_bevel_dia=d_(18.53, "outside of the bevel"),
        insert_dia=d_(11.79, "black insert"),
        shell_dia=d_(15.99, "ring on the drawing; the picture shows 14.75 to 15", 0.8),
        pin_circle=est(7.5, "DIN 41524", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[6.6, -5.0], [7.5, -5.0], [7.5, -1.3], [7.2, -1.0], [6.9, -1.0], [6.6, -1.3], [6.6, -5.0]],
                colour="#cfcfcd",
                metal=True,
            ),
            dict(cyl=[13.2, 0.4], at=[0, 0, -5.0], colour="#0c0c0c"),
            dict(cyl=[11.79, 2.0], at=[0, 0, -4.8], colour="#1a1a1b"),
        ]
        + [dict(xy=q[:-1] if q[0] == q[-1] else q, h=0.05, at=[0, 0, -2.8], colour="#030303") for q in PIN]
        + [dict(box=[2.4, 1.6, 2.2], at=[0, -5.6, -4.7], colour="#060606")],
        c="photo",
        src="REAR+CONN+CMIDI",
        tol=0.4,
        base="the rear wall at the middle of the socket",
    ),
    material="tinned steel shell, black plastic insert",
    colour="#cfcfcd",
    finish="bright metal ring deep in a black hole; its lower inside catches the light",
    detail=["Every pin hole has a slot that points outward, as drawn.", "Notch for the plug at the top."],
    maker_part="510450520019 (ST-1550-01)",
    refs=[
        ("REAR", "both sockets straight on"),
        ("CMIDI", "both from close by"),
        ("DREAR", "2,048 px"),
        ("CONN", "insert with its five holes"),
        ("INSIDE3", "on the jack board"),
    ],
    build=[
        "Metal ring 1 mm inside the wall.",
        "Black insert with five holes on a half circle, set back 2.8 mm.",
        "Dark gap to the 17.8 mm opening.",
    ],
    unknown=["depth of ring and insert within 1 mm"],
)
UO = [[-6.02, 5.59], [-6.02, -5.59], [6.02, -5.59], [6.02, 5.59]]
UI = fillet([[-4.2, 3.85], [-4.2, -2.3], [-2.65, -3.85], [2.65, -3.85], [4.2, -2.3], [4.2, 3.85]], 0.3, 2)
P.part(
    "usb_b",
    "USB socket type B",
    "socket",
    dict(w=d_(12.04, "metal shell"), hgt=d_(11.18, "metal shell"), protrude=est(0.0, "about flush with the wall", 0.4)),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    dims=dict(
        mouth_w=d_(8.45, "opening in the shell", 0.2),
        mouth_h=d_(7.8, "opening in the shell", 0.2),
        tongue_w=d_(5.6, "contact block"),
        tongue_h=d_(3.2, "contact block"),
        hole_w=r_(13.0, "opening in the wall"),
        hole_h=r_(12.5, "opening in the wall"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=UO, holes=[UI], h=0.6, at=[0, 0, -0.8], colour="#c6c4bf", metal=True),
            dict(xy=UO, h=0.3, at=[0, 0, -8.0], colour="#060606"),
            dict(xy=UO, holes=[UI], h=7.0, at=[0, 0, -7.8], colour="#0d0d0e"),
            dict(box=[5.6, 3.2, 5.5], r=0.2, at=[0, -0.1, -7.7], colour="#2a2a2c"),
        ],
        c="photo",
        src="REAR+CONN+CMIDI",
        tol=0.3,
        base="the rear wall at the middle of the socket",
    ),
    material="tinned steel shell, black insert",
    colour="#c6c4bf",
    finish="flat bright metal frame round a black mouth with cut upper corners",
    maker_part="510474520501 (GE813A02)",
    refs=[
        ("REAR", "straight on"),
        ("CMIDI", "from close by"),
        ("SP_USB", "the socket on its own"),
        ("CONN", "outlines of the rear view"),
    ],
    build=["Metal plate 12 x 11.2 mm with the B shaped mouth.", "Contact block set back in the dark."],
    unknown=["depth of the contact block"],
)
P.part(
    "dc_in",
    "DC 9 V socket",
    "socket",
    dict(dia=d_(8.5, "nose; 8.0 inside its chamfer", 0.15), protrude=est(0.0, "about flush with the wall", 0.4)),
    look=dict(type="socket", style="dc"),
    dims=dict(mouth_dia=d_(6.5, "mouth"), pin_dia=photo(1.5, "REAR", "pin", 0.4), hole_dia=r_(9.65, "opening in the wall")),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[3.25, -7.0], [4.25, -7.0], [4.25, -0.35], [4.0, -0.1], [3.45, -0.1], [3.25, -0.3], [3.25, -7.0]]),
            dict(cyl=[6.6, 0.3], at=[0, 0, -7.0], colour="#050505"),
            dict(rz=[[0, -7.0], [0.75, -7.0], [0.75, -1.4], [0.5, -1.0], [0, -1.0]], colour="#cfcac0", metal=True),
        ],
        c="photo",
        src="REAR+CONN",
        tol=0.3,
        base="the rear wall at the middle of the socket",
    ),
    material="black plastic, metal pin",
    colour="#17171a",
    finish="satin black",
    detail=["Centre pin is positive (sign above the socket)."],
    maker_part="510450522504 (PJCP042100, socket of the KP3; the KP3+ runs on 9 V in stead of 12 V)",
    refs=[
        ("REAR", "straight on"),
        ("CPOWER", "with the plug in"),
        ("SP_DC", "the socket on its own"),
        ("CONN", "circles of the rear view"),
    ],
    build=["Round black nose in a 9.65 mm opening, pin in the middle."],
    unknown=["plug size (inner and outer diameter) is not stated"],
)
P.part(
    "slide_switch",
    "CONNECTION switch, DIRECT or SEND",
    "switch",
    dict(w=d_(3.0, "knob"), hgt=d_(3.0, "knob"), h=t_(1.9, "knob before the wall", 0.2)),
    look=dict(type="switch", style="slide", shape="slide", position=0),
    dims=dict(
        hole_w=d_(6.0, "opening in the wall"),
        hole_h=d_(4.0, "opening in the wall"),
        travel=est(2.0, "opening less knob, a little play", 0.5),
        ribs=photo(3, "CLINE+CMIDI", "ribs on the knob", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[2.9, 2.9, 4.0], r=0.2, at=[0, 0, -2.4])]
        + [dict(box=[0.45, 2.9, 0.4], at=[x, 0, 1.5]) for x in (-1.15, 0, 1.15)]
        + [dict(box=[7.0, 5.0, 0.4], at=[1.06, 0, -3.4], colour="#080808")],
        c="photo",
        src="REAR+CONN+TOP",
        tol=0.25,
        base="the rear wall at the middle of the knob",
    ),
    material="black plastic",
    colour="#1c1c1d",
    finish="satin",
    motion=dict(kind="slide", axis="x", positions=2, note="shown at DIRECT, as drawn"),
    maker_part="510374522002 (SK-22D06G8)",
    refs=[("REAR", "straight on"), ("CLINE", "from close by"), ("CMIDI", "from close by"), ("CONN", "opening and knob")],
    build=["Ribbed knob 3 x 3 mm in a 6 x 4 mm opening."],
    unknown=["travel"],
)
P.part(
    "power",
    "Power switch cap",
    "switch",
    dict(w=d_(12.3, "cap"), hgt=d_(7.0, "cap"), h=t_(5.8, "front face before the wall, shown off (out)", 0.2)),
    look=dict(type="switch", style="push", cap_color="#222222"),
    dims=dict(hole_w=d_(13.9, "opening in the wall"), hole_h=d_(8.6, "opening in the wall"), edge_r=d_(0.3, "edges", 0.1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -6.0], [0, 5.5], [0.3, 5.8]], w=12.3, d=7.0, r=0.4),
            dict(box=[15.0, 9.6, 0.4], at=[0, 0, -6.4], colour="#060606"),
        ],
        c="photo",
        src="REAR+CONN+TOP",
        tol=0.2,
        base="the rear wall at the middle of the cap",
    ),
    material="plastic",
    colour="#222222",
    finish="fine matt grain",
    motion=dict(kind="press", axis="z", travel_mm=est(2.5, "push switch SPUN, locks in the on position", 1.0)),
    mount="cap on a push switch SPUN192600",
    maker_part="500620018201 (power switch knob)",
    refs=[
        ("REAR", "straight on"),
        ("DENC", "from close by, 2,048 px"),
        ("CPOWER", "from close by"),
        ("SP_PWR", "the cap on its own"),
        ("SP_PUSH", "the switch behind it"),
        ("TOP", "how far it sticks out"),
    ],
    build=["Block 12.3 x 7 mm, fine grain, edges 0.3 mm, 0.8 mm dark gap to the opening."],
    unknown=["place when pressed in"],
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
    src="REAR+TOP+CLINE",
    tol=0.25,
    base="the wall under the head",
)
P.part(
    "screw_rear",
    "Black screw between the RCA sockets",
    "screw",
    dict(dia=d_(6.19, "head; the picture shows 5.9", 0.25), h=t_(1.6, "head before the wall", 0.25)),
    look=dict(type="other"),
    dims=dict(
        cross_len=photo(3.5, "CLINE", "cross recess", 0.4),
        cross_w=photo(0.85, "CLINE", "cross recess", 0.2),
        thread=pub(3.0, "EXPL", "BTB 3 x 8"),
        length=pub(8.0, "EXPL", "BTB 3 x 8"),
    ),
    profile=SCREW(3.0, 1.6, "#2c2b2a"),
    material="blackened steel",
    colour="#2f2d2c",
    finish="satin black, scratched bright in the cross on used units",
    maker_part="BTB 3BBC 3x8",
    refs=[("CLINE", "both from close by"), ("REAR", "place"), ("EXPL", "No. 5")],
    build=["Low round head with a cross recess."],
)
P.part(
    "screw_ground",
    "Ground screw, silver",
    "screw",
    dict(dia=d_(6.19, "head; the picture shows 5.7", 0.5), h=t_(1.75, "head before the wall", 0.25)),
    look=dict(type="other"),
    dims=dict(cross_len=photo(3.3, "CPOWER", "cross recess", 0.4), cross_w=photo(0.85, "CPOWER", "cross recess", 0.2)),
    profile=SCREW(2.95, 1.75, "#c9c1b6"),
    material="nickel plated steel",
    colour="#c9c1b6",
    finish="bright metal",
    detail=["Black on the KP3, silver on every KP3+ seen."],
    maker_part="BTB 3 x 8 (KP3: black)",
    refs=[("CPOWER", "from close by"), ("DENC", "2,048 px"), ("REAR", "place"), ("CONN", "earth screw in the rear view")],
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
P.part(
    "bottom_plate",
    "Bottom plate, bare metal",
    "plate",
    dict(
        w=b_(203.9, "the exploded view reads 203.8"),
        d=b_(206.4, "the exploded view reads 206.2"),
        h=est(1.0, "usual sheet of such a plate", 0.3),
    ),
    look=dict(type="other"),
    dims=dict(
        corner_r=b_(2.5, "corners", 0.5),
        notch=dict(
            w=b_(26.0, "shallow notch in the front edge under the scoop of the card door", 2.0),
            depth=b_(0.9, "in its middle", 0.3),
        ),
        gap=b_(0.9, "dark gap to the case all round", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=BPO, h=1.0)],
        c="photo",
        src="UB+UA",
        tol=0.3,
        base="lower edge of the case (flush; it may stand 0.3 mm proud)",
    ),
    material="zinc plated or galvanised steel sheet (est)",
    colour="#b7c0c7",
    finish="bare, light blue-grey metal, very fine even grain, small scratches on used units",
    maker_part="510640506510 (bottom plate of the KP3, six screws; the KP3+ has four)",
    refs=[("UB", "straight from below"), ("UA", "from below"), ("CBELOW", "a third unit"), ("EXPL", "No. 22")],
    build=["Flat plate flush with the edge of the case.", "Four corner screws, four feet, one pressed lug, one label."],
    unknown=["sheet thickness"],
)
P.part(
    "foot",
    "Round urethane foot with a hole",
    "foot",
    dict(dia=b_(22.8, "three units; 22.0 on the KP3+ drawing", 0.4), h=d_(2.5, "under the case", 0.1)),
    look=dict(type="foot"),
    dims=dict(hole_dia=b_(2.9, "hole in the middle", 0.4), edge_r=est(0.4, "edge", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[1.45, 0], [10.9, 0], [11.4, 0.4], [11.4, 2.5], [1.45, 2.5], [1.45, 0]])],
        c="photo",
        src="UB+UA+CONN",
        tol=0.3,
        base="the desk",
    ),
    material="dark urethane foam rubber, glued on",
    colour="#282624",
    finish="matt, smooth; shiny marks and dust on used units",
    maker_part="510500500008 (urethane leg)",
    refs=[("UB", "all four"), ("CBELOW", "all four"), ("CONN", "height"), ("EXPL", "No. 21")],
    build=["Disc 22.8 x 2.5 mm with a 2.9 mm hole."],
    unknown=[],
)
P.part(
    "screw_bottom",
    "Corner screw of the bottom plate, silver",
    "screw",
    dict(dia=b_(5.9, "head", 0.3), h=est(1.7, "pan head, lower than the feet", 0.5)),
    look=dict(type="other"),
    dims=dict(cross_len=b_(3.2, "cross recess", 0.4), cross_w=b_(0.8, "cross recess", 0.3)),
    profile=dict(SCREW(2.95, 1.7, "#c8c4bc"), src="UB+CBELOW", base="the bottom plate"),
    material="nickel plated steel",
    colour="#c8c4bc",
    finish="bright metal",
    refs=[("CBELOW", "all four from below"), ("UB", "place")],
    build=["Pan head with a cross recess."],
)
P.part(
    "lug",
    "Pressed lug at the rear of the bottom plate",
    "other",
    dict(
        w=b_(2.6, "outside", 0.3), d=b_(7.0, "outside", 0.4), h=est(1.0, "pressed out of the sheet, open on both long sides", 0.5)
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
        src="UB+UA",
        tol=0.4,
        base="the bottom plate",
    ),
    material="the sheet of the bottom plate",
    colour="#aeb6bc",
    finish="bare metal",
    refs=[("UB", "at the rear edge, in the middle"), ("CBELOW", "a third unit")],
    build=["Small bridge pressed out of the plate."],
    unknown=["height, purpose"],
)
P.part(
    "type_label",
    "Type label",
    "label",
    dict(w=b_(82.2, "sticker", 0.4), d=b_(21.3, "sticker", 0.3), h=est(0.1, "sticker", 0.05)),
    look=dict(type="label"),
    dims=dict(corner_r=b_(1.5, "corners", 0.4), serial_field=dict(w=b_(22.0, "white field", 0.5), d=b_(5.4, "white field", 0.4))),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rrect(0, 0, 82.2, 21.3, 1.5), h=0.1),
            dict(box=[22.0, 5.4, 0.02], at=[round(41.1 - 11.0, 2), round(-10.65 + 2.7, 2), 0.1], colour="#e9e9e6"),
        ],
        c="photo",
        src="UB+UA",
        tol=0.3,
        base="the bottom plate; x to the right as seen from below with the front edge down",
    ),
    material="printed plastic film",
    colour="#161515",
    finish="satin black, white print",
    printed=dict(
        where="on the label, read with the front edge of the unit down",
        colour="#e4e4e2",
        lines=[
            "MODEL: KP3+",
            "AC ADAPTER DC9V (centre positive sign)  Use only the AC ADAPTER that is included with this product.",
            "FCC part 15 note in three lines",
            "CAN ICES-3 B / NMB-3 B",
            "MADE IN CHINA",
            "DESIGNED AND ENGINEERED BY KORG INC., JAPAN",
        ],
        leave_blank=[
            "maker logo in the upper left corner",
            "approval marks (FCC, CE, bin, RCM) in the upper middle",
            "serial number in the white field, upper right corner",
        ],
    ),
    refs=[("ELABEL", "all words from close by"), ("UB", "place on unit B"), ("UA", "place on unit A, 6 mm further right")],
    build=["Black sticker with rounded corners, white print, white field upper right."],
    unknown=["stuck on by hand: its place differs by 6 mm between two units"],
)

# ---------------------------------------------------------------- 12. BOARDS AND PARTS INSIDE (hidden; from the exploded view)
GREEN = dict(colour="#0f6b3f", finish="green solder mask, white print", unknown=["outline within 3 mm, parts on it"])
bd = lambda pts, cx, cy: [[round(X - cx, 2), round(Y(y) - cy, 2)] for X, y in pts]
P.part(
    "main_board",
    "Main board with the lamps and key contacts (KLM-2734)",
    "other",
    dict(w=x_(200.0, "left to right edge", 4.0), d=x_(180.0, "rear to front edge", 4.0), h=est(1.6, "usual board", 0.2)),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=bd(
                    [
                        [5.2, 24.4],
                        [170.0, 24.8],
                        [169.6, 42.6],
                        [182.2, 42.4],
                        [182.0, 33.0],
                        [205.2, 23.0],
                        [205.2, 175.2],
                        [196.0, 175.2],
                        [187.5, 175.4],
                        [167.3, 175.0],
                        [167.3, 203.2],
                        [45.8, 203.6],
                        [45.8, 175.5],
                        [26.0, 174.6],
                        [18.0, 175.2],
                        [5.2, 175.0],
                    ],
                    105,
                    115,
                ),
                h=1.6,
            ),
            dict(box=[112, 88, 0.05], at=[0, 4.2, 1.6], colour="#e6e6e0"),
        ],
        c="drw",
        src="EXPL",
        tol=3.0,
        base="underside of the board",
    ),
    material="glass fibre board",
    detail=[
        "White printed field with 64 red chip lamps under the pad, pitch 12.49 x 9.50 mm.",
        "Gold contacts and a lamp under every key.",
    ],
    maker_part="510C33682734 (KP3)",
    refs=[
        ("INSIDE", "lamps under the touch panel"),
        ("INSIDE2", "key contacts, display, lever switch, slider"),
        ("EXPL", "the board on its own"),
    ],
    build=["Green board 17 mm above the bottom of the case, hidden."],
    **GREEN,
)
P.part(
    "jack_board",
    "Jack board with all rear sockets (KLM-2735)",
    "other",
    dict(w=x_(198.7, "left to right edge", 4.0), d=x_(80.8, "rear to front edge", 3.0), h=est(1.6, "usual board", 0.2)),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[dict(xy=bd([[4.6, 12.3], [203.3, 12.3], [203.3, 83.0], [4.6, 83.0]], 104, 48.8), h=1.6)],
        c="drw",
        src="EXPL",
        tol=3.0,
        base="underside of the board",
    ),
    material="glass fibre board",
    maker_part="510C33682735 (KP3)",
    refs=[("INSIDE3", "the board with its sockets"), ("EXPL", "the board on its own")],
    build=["Green board behind the rear wall, hidden."],
    **GREEN,
)
P.part(
    "front_board",
    "Front board with card socket, both 6.3 mm sockets and both small pots (KLM-2736)",
    "other",
    dict(w=x_(198.0, "left to right edge", 4.0), d=x_(51.0, "rear to front edge", 3.0), h=est(1.6, "usual board", 0.2)),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=bd([[4.4, 151.4], [202.4, 151.4], [202.4, 199.0], [196.0, 202.2], [16.3, 202.2], [4.4, 199.0]], 103.4, 178.0),
                h=1.6,
            )
        ],
        c="drw",
        src="EXPL",
        tol=3.0,
        base="underside of the board",
    ),
    material="glass fibre board",
    maker_part="510C33682735 (KP3, one board with the jack board, broken apart)",
    refs=[("INSIDE3", "the board behind the main board"), ("EXPL", "the board on its own")],
    build=["Green board behind the front wall, hidden."],
    **GREEN,
)
P.part(
    "lever_switch",
    "Body of the input lever switch",
    "other",
    dict(w=x_(23.2, "metal frame", 1.0), d=x_(11.3, "metal frame", 1.0), h=x_(9.5, "above the main board", 1.0)),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[23.2, 11.3, 9.5], metal=True)],
        c="drw",
        src="EXPL",
        tol=1.0,
        base="upper face of the main board",
    ),
    material="bent steel frame",
    colour="#a9a49a",
    finish="bright metal",
    maker_part="510374522018 (TS-22E01-AC18)",
    refs=[("SP_LEVER", "the switch on its own"), ("INSIDE2", "in place"), ("EXPL", "place on the board")],
    build=["Metal frame under the slot, hidden by the mask."],
)
P.part(
    "pot",
    "Pot or encoder under a chrome knob",
    "other",
    dict(w=x_(11.7, "body", 1.2), d=x_(12.8, "body", 1.5), h=x_(5.5, "body above the main board", 1.0)),
    look=dict(type="other"),
    dims=dict(shaft_dia=est(6.0, "usual shaft with a flat", 0.1), shaft_len=pub(20.0, "PARTS", "RV112BCF-40-20A: 20 mm")),
    profile=dict(
        kind="solids",
        solids=[dict(box=[11.7, 12.8, 5.5], colour="#2d5f8f"), dict(cyl=[6.0, 19.0], at=[0, 0, 5.5], colour="#1a1a1b")],
        c="drw",
        src="EXPL",
        tol=1.2,
        base="upper face of the main board",
    ),
    material="plastic and metal",
    colour="#2d5f8f",
    finish="hidden",
    maker_part="510374524027 (INPUT VOLUME, RV112BCF), 510374524017 (FX DEPTH, RV09ACF), 510370521001 (encoder RE111F)",
    refs=[("EXPL", "places on the board"), ("INSIDE2", "black shafts of both pots"), ("SP_ENC", "knob that goes on it")],
    build=["Box with a 6 mm shaft into the knob."],
    unknown=["each of the three has a slightly different body"],
)

# ---------------------------------------------------------------- 13. LOOSE PARTS
P.part(
    "adapter",
    "AC adapter, 9 V DC, with cable",
    "other",
    dict(
        w=est(48, "no size is stated; judged by its 12.7 mm pin spacing", 8),
        d=est(75, "no size is stated", 12),
        h=est(34, "no size is stated", 8),
    ),
    look=dict(type="other"),
    dims=dict(plug_dia=photo(9.5, "CPOWER", "black plug against the 9.65 mm opening", 1.0)),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[2.0, 0], [0, 3], [0, 30], [2.0, 34]], w=48, d=75, r=5)],
        c="est",
        src="ADAPT+ADAPT2",
        tol=10,
        base="the desk",
    ),
    material="black plastic",
    colour="#1a1a1b",
    finish="fine matt grain",
    refs=[
        ("ADAPT", "adapter with cable and plug"),
        ("ADAPT2", "adapter with ribs"),
        ("GBOX", "European version"),
        ("SPEC", "in the box: AC adapter, protective sheet for the pad"),
    ],
    build=["Loose part, not built into the unit."],
    unknown=["size, cable length; the shape differs by country"],
)

# ---------------------------------------------------------------- 14. PLACES: case and underside
P.place("upper_case", "upper_case", 105, 106.3, 2.5)
P.place("top_cover", "top_cover", 105, 106.45, round(TOPZ - 2.35, 2), parent="upper_case")
P.place("console", "console", CX, CY, TOPZ, parent="upper_case")
P.place("bottom_plate", "bottom_plate", bx, by, 2.5, parent="upper_case")
FEET = [("rear_left", 18.35, 17.4), ("rear_right", 191.06, 17.4), ("front_left", 18.35, 193.6), ("front_right", 191.06, 193.6)]
for n, x, y in FEET:
    P.place(
        "foot",
        f"foot_{n}",
        b_(x, "middle of the foot"),
        b_(Y(y), "middle of the foot; glued on by hand, up to 0.4 mm apart on two units", 0.5),
        0,
        parent="bottom_plate",
    )
for n, x, y, r in (
    ("rear_left", 7.0, 6.9, 12),
    ("rear_right", 202.3, 6.9, 40),
    ("front_left", 7.0, 204.2, 63),
    ("front_right", 202.3, 204.2, 25),
):
    P.place(
        "screw_bottom",
        f"screw_bottom_{n}",
        b_(x, "middle of the head"),
        b_(Y(y), "middle of the head"),
        2.5,
        axis=(0, 0, -1),
        rot=r,
        parent="bottom_plate",
        note="turned anyhow",
    )
P.place("lug", "lug", b_(104.9, "middle"), b_(Y(9.5), "middle"), 2.5, axis=(0, 0, -1), parent="bottom_plate")
P.place(
    "type_label",
    "type_label",
    b_(101.3, "middle of the sticker on unit B; unit A 6 mm further right", 6.0),
    b_(Y(179.95), "middle of the sticker"),
    2.5,
    axis=(0, 0, -1),
    parent="bottom_plate",
)
# touch pad stack
PX, PY = 104.85, 118.1
P.place("pad_frame", "pad.frame", 104.93, Y(118.08), Z(34.15), parent="console")
for n, y in (("rear", 78.4), ("front", 157.8)):
    P.place("seal_a", f"pad.seal_{n}", 104.9, Y(y), Z(32.5), parent="touch_panel")
for n, x in (("left", 54.2), ("right", 155.6)):
    P.place("seal_b", f"pad.seal_{n}", x, Y(118.1), Z(32.5), parent="touch_panel")
P.put(
    "touch_panel",
    "pad.touch",
    (h_(PX, "middle of the field"), h_(Y(PY), "middle of the field")),
    "pad",
    "Touch pad: x and y drive the effect, sampler and MIDI",
    on="pad",
    manual_ref="touch pad",
)
P.place("pad_film", "pad.film", 104.95, Y(118.4), Z(30.1), parent="led_frame")
P.place("led_frame", "led_frame", 105, Y(118.0), Z(MATZ), parent="main_board")
# windows
P.place("window_sheet", "window_sheet", 104.8, Y(35.6), Z(32.7), parent="console")
P.place("lcd_frame", "lcd_frame", 104.9, Y(35.9), Z(30.6), parent="led_frame")
P.put(
    "display",
    "display.main",
    (t_(105.12, "middle of the four digits"), t_(Y(36.1), "middle of the digits")),
    "display",
    "Program name, tempo and settings, four digits",
    on="console",
    h_seat=-3.85,
    manual_ref="display",
)
P.put(
    "mode_lamp",
    "display.prog",
    (c_(132.35, "middle of the window"), c_(Y(31.1), "middle of the window")),
    "display",
    "PROG lamp: the display shows the program",
    on="console",
    h_seat=-3.42,
    label="PROG",
    manual_ref="PROG",
)
P.put(
    "mode_lamp",
    "display.bpm",
    (c_(132.35, "middle of the window"), c_(Y(40.1), "middle of the window")),
    "display",
    "BPM lamp: the display shows the tempo",
    on="console",
    h_seat=-3.42,
    label="BPM",
    manual_ref="BPM",
)
P.put(
    "peak_lamp",
    "input.peak",
    (c_(77.2, "middle of the window"), c_(Y(40.1), "middle of the window")),
    "input",
    "PEAK lamp",
    on="console",
    h_seat=-3.42,
    label="PEAK",
    manual_ref="PEAK",
)

# ---------------------------------------------------------------- 15. PLACES: controls of the top
ctr = "middle of the control"
for n, part, x, y, lab, sub, name in (
    ("volume", "knob_volume", 21.55, 31.3, "INPUT VOLUME", None, "Input volume"),
    ("fx_depth", "knob_volume", 21.55, 61.3, "FX DEPTH", None, "Effect depth, balance of dry and effect"),
    ("program", "knob_encoder", 188.3, 31.0, "PROGRAM", "BPM", "Program or tempo, push to change between both"),
):
    P.put(
        part,
        f"{'input' if n == 'volume' else 'fx' if n == 'fx_depth' else 'program'}.{n}",
        (t_(x, ctr), t_(Y(y), ctr)),
        "input" if n == "volume" else "fx" if n == "fx_depth" else "program",
        name,
        label=lab,
        manual_ref=lab,
        angle_deg=0,
        **(dict(sublabel=sub) if sub else {}),
    )
P.put(
    "level_cap",
    "fx.level",
    (t_(21.68, ctr), t_(Y(90.52), "at the rear end of its travel, as in the maker's pictures; " + TWO, 0.3)),
    "fx",
    "Level of the program, FX RELEASE with SHIFT",
    label="LEVEL",
    sublabel="FX RELEASE",
    manual_ref="LEVEL",
    slot=dict(x=SL_X, y0=SL_Y0, y1=SL_Y1, w=3.35, outer_w=4.18, bevel=0.42, corner_r=0.6),
)
P.place("slider_body", "slider_body", 21.9, Y(113.0), Z(MATZ), parent="main_board")
P.put(
    "lever",
    "input.select",
    (t_(57.2, "middle of the slot"), t_(Y(36.4), "middle of the slot")),
    "input",
    "Input select: MIC or LINE",
    on="console",
    label="INPUT SELECT",
    side_labels=["MIC", "LINE"],
    manual_ref="INPUT SELECT",
)
P.place("lever_mask", "lever_mask", 57.2, Y(36.4), Z(31.5), parent="lever_switch")
P.place("lever_switch", "lever_switch", 58.7, Y(36.4), Z(MATZ), parent="main_board")
KEYS = [
    ("fx.hold", "key_wide", 21.67, 156.07, "HOLD", None, "fx", "Hold the effect after the finger leaves the pad"),
    ("tempo.tap", "key_tap", 188.07, 61.23, "TAP/RANGE", "ALIGN", "tempo", "Tap tempo, range; ALIGN with SHIFT"),
    ("tempo.auto_bpm", "key_small", 188.16, 91.29, "AUTO BPM", None, "tempo", "Automatic tempo detection"),
    ("pad.motion", "key_small", 188.32, 111.28, "PAD MOTION", "REVERSE", "pad", "Pad motion recording; REVERSE with SHIFT"),
    ("fx.mute", "key_small", 188.34, 131.17, "MUTE", None, "fx", "Mute the input"),
    ("sampler.sampling", "key_wide", 188.34, 156.33, "SAMPLING", "RESAMPLING", "sampler", "Sampling; RESAMPLING with SHIFT"),
]
for i, part, x, y, lab, sub, sec, name in KEYS:
    P.put(part, i, (t_(x, ctr), t_(Y(y), ctr)), sec, name, label=lab, manual_ref=lab, **(dict(sublabel=sub) if sub else {}))
for i, y, lab, name in (
    ("program.write", 31.34, "WRITE", "Write a setting"),
    ("program.shift", 40.24, "SHIFT", "Shift: held for the second functions, printed in frames"),
):
    P.put("key_write", i, (t_(153.12, ctr), t_(Y(y), ctr)), "program", name, on="console", label=lab, manual_ref=lab)
SUBS = ["CARD", "LOAD", "SAVE", "MIDI FILTER", "MESSAGE", "PAD LED", "USB", "EXT.CTRL"]
for k, (x, sub) in enumerate(zip(KX, SUBS)):
    P.put(
        "key_memory",
        f"program.memory_{k + 1}",
        (t_(x, ctr), t_(Y(59.42), ctr)),
        "program",
        f"Program memory {k + 1}; with SHIFT: {sub}",
        on="console",
        label=str(k + 1),
        sublabel=sub,
        group_label="PROGRAM MEMORY",
        manual_ref="PROGRAM MEMORY",
    )
for n, x in zip("ABCD", (59.77, 89.90, 120.06, 150.27)):
    P.put(
        "key_bank",
        f"sampler.bank_{n.lower()}",
        (t_(x, ctr), t_(Y(193.1), ctr)),
        "sampler",
        f"Sample bank {n}; LOOP EDIT with SHIFT",
        label=n,
        sublabel="LOOP EDIT",
        group_label="SAMPLE BANK",
        tilt_deg=-LEAN,
        manual_ref="SAMPLE BANK",
    )
for part, i, x, y in (
    ("mat_memory", "mat_memory", 104.95, 59.42),
    ("mat_bank", "mat_bank", 105.0, 193.1),
    ("mat_right", "mat_right", 188.24, 108.8),
    ("mat_hold", "mat_hold", 21.67, 156.07),
    ("mat_write", "mat_write", 143.0, 35.8),
    ("mat_peak", "mat_peak", 77.2, 40.1),
):
    P.place(part, i, x, Y(y), Z(MATZ), parent="main_board")

# ---------------------------------------------------------------- 16. PLACES: front and rear wall
P.put(
    "jack",
    "front.phones",
    (f_(17.0, "middle of the bore"), f_(Z(15.4), "middle of the bore")),
    "front",
    "Headphones, 6.3 mm stereo",
    face="front",
    face_y=FW(15.4),
    manual_ref="PHONES",
    note="its word PHONES stands above it on the front band of the top, not on the wall",
)
P.put(
    "jack",
    "front.mic",
    (f_(193.0, "middle of the bore"), f_(Z(15.4), "middle of the bore")),
    "front",
    "Microphone, 6.3 mm mono",
    face="front",
    face_y=FW(15.4),
    manual_ref="MIC",
    note="its word MIC stands above it on the front band of the top, not on the wall",
)
P.put(
    "knob_front",
    "front.volume",
    (f_(35.1, ctr), f_(Z(15.2), ctr)),
    "front",
    "Headphone volume",
    face="front",
    face_y=FW(15.2),
    manual_ref="VOLUME",
    note="its word VOLUME stands above it on the front band of the top, not on the wall",
)
P.put(
    "knob_front",
    "front.trim",
    (f_(174.9, ctr), f_(Z(15.2), ctr)),
    "front",
    "Microphone trim",
    face="front",
    face_y=FW(15.2),
    manual_ref="TRIM",
    note="its word TRIM stands above it on the front band of the top, not on the wall",
)
P.place("card_door", "card_door", 105, DY, 2.5, parent="upper_case")
P.put(
    "card_socket",
    "front.card",
    (d_(105.0, "middle of the slot"), d_(Z(10.1), "middle of the slot")),
    "front",
    "SD card slot",
    face="front",
    face_y=203.5,
    manual_ref="card slot",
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
        (d_(RCAX[i], "middle of the socket"), d_(Z(16.7), "middle of the socket")),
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
        (d_(MIDX[i], "middle of the socket"), d_(Z(18.99), "middle of the socket")),
        "rear",
        f"MIDI {lab.lower()}",
        face="rear",
        face_y=RW(18.99),
        label=lab,
        group_label="MIDI",
        manual_ref="MIDI",
    )
P.put(
    "usb_b",
    "rear.usb",
    (d_(93.1, "middle of the socket"), d_(Z(14.29), "middle of the socket")),
    "rear",
    "USB to a computer",
    face="rear",
    face_y=RW(14.29),
    manual_ref="USB",
)
P.put(
    "dc_in",
    "rear.dc_in",
    (d_(157.9, "middle of the socket"), d_(Z(15.2), "middle of the socket")),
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
    (d_(79.84, "middle of the knob, at DIRECT"), d_(Z(11.3), "middle of the opening")),
    "rear",
    "Connection: DIRECT or SEND",
    face="rear",
    face_y=RW(11.3),
    label="CONNECTION",
    side_labels=["DIRECT", "SEND"],
    manual_ref="CONNECTION",
)
P.put(
    "power",
    "rear.power",
    (d_(172.3, "middle of the cap"), d_(Z(15.2), "middle of the cap")),
    "rear",
    "Power on or standby",
    face="rear",
    face_y=RW(15.2),
    manual_ref="power switch",
)
for n, x in (("line_out", 56.4), ("line_in", 27.7)):
    P.place(
        "screw_rear",
        f"screw_{n}",
        d_(x, "middle of the head; 0.55 less on the picture", 0.6),
        RW(25.9),
        d_(Z(25.9), "middle of the head", 0.4),
        face="rear",
        parent="upper_case",
        rot=20 if n == "line_out" else 48,
        note="turned anyhow",
    )
P.place(
    "screw_ground",
    "screw_ground",
    d_(189.4, "middle of the head"),
    RW(13.6),
    d_(Z(13.5), "middle of the head", 0.4),
    face="rear",
    parent="upper_case",
    rot=15,
    note="turned anyhow",
)
# inside
P.place("main_board", "main_board", 105, 115, Z(MATZ - 1.6), parent="upper_case")
P.place("jack_board", "jack_board", 104, 48.8, Z(7.1), parent="upper_case")
P.place("front_board", "front_board", 103.4, 178.0, Z(7.1), parent="upper_case")
for n, x, y in (("input", 21.55, 31.3), ("fx_depth", 21.55, 61.3), ("program", 188.3, 31.0)):
    P.place("pot", f"pot_{n}", x, Y(y), Z(MATZ), parent="main_board")
P.place("adapter", "adapter", -70, 60, 0, shown=False, note="supplied loose; stands beside the unit")

# ---------------------------------------------------------------- 17. PRINT on the top. Boxes: where three solved pictures see the word (work/words-true.json); letter height from the cover drawing
WORDS = json.load(open(f"{P.raw}/work/words-true.json"))
INKC = "#9b9d9c"
LINE = 0.25


def band(x0, y0, x1, y1, cap=2.26):
    """box round a word -> the band its capitals stand in, packet frame"""
    m = (y0 + y1) / 2 + 1.17
    return [round(x0, 2), round(m - cap / 2, 2), round(x1, 2), round(m + cap / 2, 2)]


def word(text, box, cap=2.26, src="TOP+HERO+HIGH", **kw):
    b = WORDS[box]["box"] if isinstance(box, str) else box
    P.text(text, band(*b, cap=cap), src=src, size_mm=cap, text_size=round(cap / 0.716, 2), **{"color": INKC, **kw})


def frame(x0, y0, x1, y1, title, gaps=None, on=None, **kw):
    P.print(
        "printed_frame",
        [round(x0, 2), Y(y0), round(x1, 2), Y(y1)],
        "COVER+TOP",
        color=INKC,
        line_mm=LINE,
        corner_r=0,
        title=title,
        **({"on": on} if on else {}),
        **kw,
    )


word("INPUT", [16.9, 11.6, 25.3, 14.15], src="TOP")
word("VOLUME", [14.7, 14.8, 27.1, 17.3], src="TOP")
word("FX DEPTH", [14.65, 45.7, 27.65, 48.15], src="TOP")
frame(12.6, 76.0, 30.2, 79.5, "FX RELEASE")
word("FX RELEASE", [13.0, 76.5, 29.7, 78.95], src="TOP", note="second function, in a frame")
word("LEVEL", [17.55, 80.1, 25.4, 82.5], src="TOP")
word("PROGRAM", [180.45, 8.95, 195.65, 11.4], src="TOP")
word("BPM", [185.2, 16.95, 191.05, 19.35], src="TOP")
for w_, y in (("ALIGN", 47.56), ("REVERSE", 101.48), ("RESAMPLING", 144.52)):
    frame(179.4, y, 197.0, y + 3.5, w_)
    word(w_, w_, note="second function, in a frame")
icon = lambda what, outlines, box, src="TOP+COVER", **kw: P.print(
    "printed_icon", box, src, color=INKC, icon=what, outlines=outlines, **kw
)
SHAPE = {
    f["id"]: [[105 + (q[0] - 104.945) / 1.01143, (q[1] - 0.175) / 1.01143] for q in f["pts"]]
    for f in SEG.data["features"]
    if f.get("pts")
}
CIRC = {f["id"]: ((f["x0"] + f["x1"]) / 2, (f["y0"] + f["y1"]) / 2, f["x1"] - f["x0"]) for f in SEG.data["features"]}
move = lambda i, dx, dy: [[round(q[0] + dx, 3), round(q[1] + dy + 1.17, 3)] for q in SHAPE[i]]
ENC = [move(f"F{i}", -0.45, 0.2) for i in (230, 236, 235, 231, 232, 233, 234)]
icon(
    "arrow up, arrow down, dash and a sign of a pushed knob",
    ENC,
    [187.1, Y(11.95), 194.6, Y(16.5)],
    shows="turn for the program, push for the tempo",
)
word("DYNAMIC EFFECT/SAMPLER", "DYNAMIC", 2.29, on="console")
P.print(
    "printed_line",
    [87.35, Y(17.8), 122.6, Y(18.12)],
    "COVER+TOP",
    on="console",
    color=INKC,
    points=[[87.35, Y(17.96)], [122.6, Y(17.96)]],
    line_mm=0.32,
)
for w_, k in (
    ("INPUT SELECT", "INPUT SELECT"),
    ("MIC", "MIC sw"),
    ("PEAK", "PEAK"),
    ("PROGRAM MEMORY", "PROGRAM MEMORY"),
) + tuple((s_, s_) for s_ in SUBS):
    word(w_, k, on="console")
word("LINE", [59.2, 27.05, 65.25, 29.6], src="TOP", on="console")
for x0, x1 in ((45.05, 89.0), (120.98, 165.1)):
    P.print(
        "printed_line",
        [x0, Y(45.75), x1, Y(46.0)],
        "COVER+TOP",
        on="console",
        color=INKC,
        points=[[x0, Y(45.87)], [x1, Y(45.87)]],
        line_mm=LINE,
    )
frame(44.95, 47.5, 165.1, 52.15, "outer frame of the second functions of the keys 1 to 8", on="console")
for x0, x1, w_ in (
    (45.45, 89.85, "CARD, LOAD, SAVE"),
    (90.2, 119.85, "MIDI FILTER, MESSAGE"),
    (120.2, 134.85, "PAD LED"),
    (135.2, 164.6, "USB, EXT.CTRL"),
):
    frame(x0, 48.0, x1, 51.65, w_, on="console")
word("SAMPLE BANK", "SAMPLE BANK")
word("LOOP EDIT", "LOOP EDIT")
for x0, x1 in ((49.25, 93.65), (116.4, 160.8)):
    P.print(
        "printed_line",
        [x0, Y(179.75), x1, Y(180.0)],
        "COVER+TOP",
        color=INKC,
        points=[[x0, Y(179.87)], [x1, Y(179.87)]],
        line_mm=LINE,
    )
frame(49.25, 181.35, 160.85, 184.85, "LOOP EDIT")
for w_ in ("PHONES", "VOLUME", "TRIM", "MIC"):
    word(w_, w_)
icon(
    "headphones",
    [move("F483", 0.02, -0.24), move("F481", 0.02, -0.24), move("F482", 0.02, -0.24)],
    [23.84, Y(201.75), 28.24, Y(207.2)],
)
mx, my, md = CIRC["F479"]
icon(
    "microphone",
    [ring_pts(round(mx + 0.4, 3), round(my + 1.16, 3), md / 2, 28), move("F480", 0.4, -0.01)],
    [181.38, Y(202.49), 186.38, Y(207.48)],
)
icon("memory card", [move("F455", 0.07, -0.16)], [103.74, Y(203.71), 106.4, Y(207.34)])
P.brand([46.95, Y(11.0), 68.35, Y(18.2)], "TOP", "maker logo", on="console")
P.brand([87.35, Y(11.08), 122.63, Y(16.86)], "TOP", "series logo (own lettering)", on="console")
P.brand([142.99, Y(13.08), 162.7, Y(16.07)], "TOP", "model logo (own lettering)", on="console")
# letters on the keys, dark on the grey silicone
word("HOLD", "HOLD", 2.93, on="fx.hold", color=INK)
word("SAMPLING", "SAMPLING", 2.93, on="sampler.sampling", color=INK)
word("AUTO BPM", "AUTO BPM", 2.66, on="tempo.auto_bpm", color=INK)
word("PAD", [185.7, 108.17, 191.36, 110.94], 2.66, on="pad.motion", color=INK)
word("MOTION", [181.82, 111.33, 194.91, 114.22], 2.66, on="pad.motion", color=INK)
word("MUTE", "MUTE", 2.66, on="fx.mute", color=INK)
word("TAP/", [183.95, 58.1, 192.13, 61.1], 2.66, on="tempo.tap", color=INK)
word("RANGE", [182.12, 61.66, 194.16, 64.55], 2.66, on="tempo.tap", color=INK)
word("WRITE", "WRITE", 2.66, on="key_tops", color=INK)
word("SHIFT", [149.0, 38.95, 157.95, 41.25], 2.26, on="key_tops", color=INK)
P.print(
    "printed_frame",
    [148.0, Y(38.3), 158.8, Y(41.95)],
    "COVER+TOP",
    color=INK,
    line_mm=0.35,
    corner_r=0,
    title="SHIFT",
    on="key_tops",
)
for k in range(8):
    word(str(k + 1), str(k + 1), 3.5, on="key_tops", color=INK)
for n in "ABCD":
    word(n, n, 3.73, on="bank_tops", color=INK)
# letters in the dark sheet under the windows
P.text(
    "PROG",
    [128.45, Y(30.5), 135.45, Y(32.95)],
    src="TOP",
    on="window",
    color="#f3dfe6",
    light=True,
    note="clear letters in the dark sheet, lit white-pink while the display shows the program",
)
P.text(
    "BPM",
    [129.35, Y(39.6), 134.95, Y(42.05)],
    src="TOP+COVER",
    on="window",
    color="#3a3a45",
    note="as PROG, dark: lit while the display shows the tempo",
)


# ---------------------------------------------------------------- 18. PRINT on the rear (x as on the top, z above the desk)
def rear(text, x0, z0, x1, z1, cap=2.26, **kw):
    m = (z0 + z1) / 2 + 2.5
    P.text(
        text,
        [round(x0, 2), round(m - cap / 2, 2), round(x1, 2), round(m + cap / 2, 2)],
        src="REAR",
        face="rear",
        color=INKC,
        size_mm=cap,
        text_size=round(cap / 0.716, 2),
        **kw,
    )


for w_, a in (
    ("L", (20.35, 24.3, 21.45, 26.6)),
    ("R", (34.2, 24.4, 35.55, 26.65)),
    ("L", (48.9, 24.35, 50.0, 26.55)),
    ("R", (62.8, 24.4, 64.1, 26.7)),
    ("LINE IN", (23.05, 4.75, 33.4, 7.15)),
    ("LINE OUT", (50.0, 4.7, 63.4, 7.15)),
    ("CONNECTION", (68.05, 4.65, 88.95, 7.1)),
    ("IN", (115.6, 4.7, 118.6, 7.05)),
    ("MIDI", (123.75, 4.65, 130.2, 7.0)),
    ("OUT", (134.55, 4.6, 140.8, 7.05)),
    ("DC 9V", (153.2, 21.45, 162.6, 24.0)),
):
    rear(w_, *a)
rear("SEND", 70.05, 19.2, 76.55, 21.2, 2.0)
rear("DIRECT", 77.1, 15.65, 85.2, 17.7, 2.0)
rear_line = lambda pts, shows: P.print(
    "printed_line" if len(pts) == 2 else "printed_path",
    [min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts), max(q[1] for q in pts)],
    "REAR+CONN",
    face="rear",
    color=INKC,
    points=pts,
    line_mm=LINE,
    shows=shows,
)
for x0, x1 in ((19.0, 21.95), (34.5, 37.5), (47.55, 49.2), (64.35, 66.1), (120.4, 122.75), (131.15, 133.7)):
    rear_line([[x0, Z(5.95)], [x1, Z(5.95)]], "dash beside the group name")
rear_line([[73.23, Z(18.7)], [73.23, Z(12.2)], [74.55, Z(12.2)]], "leader line from SEND to the switch")
rear_line([[83.62, Z(15.3)], [83.62, Z(12.2)], [82.3, Z(12.2)]], "leader line from DIRECT to the switch")
RSH = {f["id"]: f["pts"] for f in RD.data["features"] if f.get("pts")}
rmove = lambda i, dx, dz: [[round(q[0] + dx, 3), round(q[1] + dz + 2.5, 3)] for q in RSH[i]]
P.print(
    "printed_icon",
    [90.2, Z(23.95), 96.4, Z(26.8)],
    "REAR+CONN",
    face="rear",
    color=INKC,
    icon="USB trident",
    outlines=[rmove("F1088", -0.3, 0.98)],
)
P.print(
    "printed_icon",
    [152.7, Z(24.5), 163.4, Z(27.65)],
    "REAR+CONN",
    face="rear",
    color=INKC,
    icon="polarity sign: minus, ring with dot, plus; centre positive",
    outlines=[rmove(f"F{i}", -0.2, 1.0) for i in (1077, 1078, 1079, 1080)],
)
P.print(
    "printed_icon",
    [170.65, Z(23.05), 174.45, Z(27.35)],
    "REAR+CONN",
    face="rear",
    color=INKC,
    icon="power sign",
    outlines=[rmove("F1142", -0.2, 0.95), rmove("F1141", -0.2, 0.95)],
)
P.brand([63.0, Z(7.4), 78.0, Z(12.3)], "CONN", "card sign sunk into the card door", face="front")

# ---------------------------------------------------------------- 19. SPARE PARTS SHOPS
pic = lambda end: next(r for r in P.saved if end in r["file"])
for parts, no, end, shows in (
    (["knob_volume"], "510646502094", "syntaur_7474", "knob with pointer groove on its own"),
    (["knob_encoder"], "510500502535", "syntaur_7472", "encoder knob on its own"),
    (["knob_encoder"], "510500502535", "partsisparts_510500502535", "encoder knob, large picture"),
    (["level_cap"], "510646502095", "syntaur_7471", "slider cap on its own"),
    (
        ["key_write", "mat_write", "mat_peak", "mode_lamp", "peak_lamp"],
        "510646508542",
        "syntaur_1093",
        "mat with WRITE, SHIFT and three clear light blocks",
    ),
    (["touch_panel"], "500415004302", "syntaur_12751", "touch panel with its flat cable"),
    (["slider_body"], "510374524026", "syntaur_12842", "slider with metal lever"),
    (["slider_body"], "510374524026", "partsisparts_510374524026", "slider from the other side"),
    (["lever", "lever_switch"], "510374522018", "syntaur_4093", "lever switch"),
    (["pot"], "510370521001", "partsisparts_510370521001", "encoder with push switch"),
):
    r = pic(end)
    P.spare(parts, no, r["url"], r["page"], shows)

# ---------------------------------------------------------------- 20. PROOF AND WORDS
P.check("width at the lower edge of the case, straight rear and front picture", 210.0, 210, "REAR+FRONT", 0.3)
P.check("depth, end of the power switch to the pointer of the front knobs, straight top picture", 226.3, 226, "TOP", 0.5)
P.check("height, desk to the tip of the lever: rear and front picture 48.3, drawing 48.7", 48.5, 49, "REAR+FRONT+CONN", 1.5)
P.check(
    "pitch of the keys 1 to 8 on the straight top picture against the 15.0 of the front drawing", 14.99, 15.0, "TOP+CONN", 0.3
)
P.check("encoder knob: top picture against the spare part page", 19.8, 20.0, "TOP+T_ENC", 1.5)
P.check("bottom plate: photos from below against the exploded view", 203.9, 203.8, "UB+UA+EXPL", 0.5)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="maker's straight picture of the top")
for k in ("top", "hero", "high", "front", "rear", "shop"):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(k.upper(), f"work/cam-{k}.json")
P.materials = [
    dict(part="case and console", material="moulded plastic, painted (est)", finish=PAINT, color="#2f3030", src="TEASER"),
    dict(part="card door", material="moulded plastic", finish="smooth satin, darker than the case", color="#212226", src="CDOOR"),
    dict(
        part="chrome knobs and slider cap",
        material="plastic, black chrome plated",
        finish="mirror, smoked",
        color="#575052",
        src="AKNOB",
    ),
    dict(part="keys", material="translucent silicone rubber", finish="cloudy blue-grey, satin", color=GREY, src="CKEYS"),
    dict(part="pad ring", material="moulded plastic", finish="satin red", color="#b6252b", src="APAD"),
    dict(part="touch film", material="clear film", finish="glossy, faintly wavy", color="#1b1c21", src="APAD"),
    dict(part="lever", material="aluminium", finish="fine turned rings", color="#c9cac8", src="AKNOB"),
    dict(part="print", material="screen print", finish="matt light grey", color=INKC, src="TEASER"),
    dict(part="RCA barrels and jack rings", material="gold plated", finish="polished", color="#c1a062", src="CLINE"),
    dict(part="bottom plate", material="zinc plated steel (est)", finish="bare metal", color="#b7c0c7", src="UB"),
    dict(part="feet", material="urethane rubber", finish="matt", color="#282624", src="UB"),
]
P.specs = dict(
    power="DC 9 V, centre positive, from the supplied AC adapter",
    weight_kg=pub(1.3, "SPEC"),
    display="4 digit LED",
    working_temperature_c="0 to 40",
    lamps="64 red cells under the pad, lit keys, PEAK, PROG, BPM",
    card="SD card, slot in the front",
    in_the_box="AC adapter, protective sheet for the touch pad",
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
    dict(panel="front", what="PHONES 6.3 mm stereo with VOLUME knob", count=1),
    dict(panel="front", what="MIC 6.3 mm mono (unbalanced) with TRIM knob", count=1),
    dict(panel="front", what="SD card slot", count=1),
]
P.gaps = [
    "No service manual and no parts list of the KP3+ itself was found: part numbers and hidden pieces come from the KP3 of 2006, which has the same housing. Seen to differ: silicone keys without black caps, four bottom screws in stead of six, DC 9 V in stead of 12 V, silver ground screw, card door without lettering.",
    "Upper case: one moulding; ribs, screw posts and true wall thickness inside are not visible anywhere.",
    "Hidden pieces (lamp frame, boards, mats, seals, lever mask) are read from the exploded view: sizes within 1 mm, places within 3 mm.",
    "Depth of the MIDI and USB inserts behind the wall: judged from close-ups, within 1 mm.",
    "Order and thickness of film and support plate under the touch panel: not stated.",
    "Protective sheet for the touch pad (in the box): no picture, no size.",
    "AC adapter: no size stated, its shape differs by country.",
    "DC plug size: not stated.",
    "Release year 2013: given with the order, not found on the maker's open pages; its manual file is dated 2016.",
    "Type label: stuck on by hand, 6 mm apart on two units.",
]
P.brief = dict(
    summary="A square desk effect unit and sampler, 210 x 212.6 mm at the foot: dark metallic painted case, a raised console in the middle with display, lever and ten keys, behind a sharp frame the red ringed touch pad with 8 x 8 red cells, controls left and right on level strips, four keys on a sloping front band, sockets in rear and front wall.",
    start_from="Shares the housing with KP3, KAOSSILATOR PRO and KAOSSILATOR PRO+ (other print, other keys) and is close to KAOSS PAD V.",
    new_shapes=[
        "Case with 33 degree chamfers left and right and a bent top",
        "Console with level field and a sharp frame whose bevel falls to a red ring",
        "Black chrome knob with twelve flat recesses and turned top field",
        "Hollow sided chrome slider cap",
        "Bowed card door with a lofted scoop and a curved slot",
        "Silicone keys lit from below",
    ],
    build_order=[
        "Case walls, top cover, console: then join them",
        "Bottom plate, feet, screws, label",
        "Main board, mats with keys, lamp frame",
        "Film, touch panel, seals, red ring",
        "Display, tinted sheet, light blocks",
        "Lever with mask, slider cap, three chrome knobs",
        "Front: card door, sockets, knobs",
        "Rear: sockets, switches, screws",
        "Print",
    ],
)
P.play = [
    "Touch pad: x and y drive two values of the effect; the red cells follow the finger.",
    "INPUT VOLUME: level of the input; PEAK lights red when it is too loud.",
    "INPUT SELECT lever: MIC or LINE.",
    "FX DEPTH: balance of dry sound and effect.",
    "LEVEL slider: level of the program; with SHIFT the FX RELEASE time.",
    "HOLD: keeps the effect after the finger leaves, white when on.",
    "PROGRAM/BPM encoder: turn for the program or the tempo, push to change between both; PROG or BPM lights.",
    "WRITE: stores settings. SHIFT: held for the second functions printed in frames.",
    "Keys 1 to 8: program memories, the active one red; with SHIFT card, load, save, MIDI filter, message, pad LED, USB, external control.",
    "TAP/RANGE: tap the tempo, blinks red with the beat; with SHIFT ALIGN.",
    "AUTO BPM: finds the tempo.",
    "PAD MOTION: records the finger; with SHIFT REVERSE.",
    "MUTE: mutes the input.",
    "SAMPLING: records to a bank; with SHIFT RESAMPLING.",
    "A to D: sample banks, green, red or yellow by state; with SHIFT LOOP EDIT.",
    "PHONES with VOLUME, MIC with TRIM on the front.",
    "Card slot: SD card for programs and samples.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
