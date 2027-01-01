"""Denon DJ DN-HC4500 packet. Run: /home/user/envs/measure/bin/python tools/packet.py
The front panel (482 x 132 mm) is the studio's TOP face: the unit lies on its back on its rubber feet, as in the end drawing of the manual.
x right, y from the panel's upper edge (0) to its lower edge (132.4), z up from the desk; the panel face is at z 91.51."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
import kit
from kit import *

ID = "denon-dj-dn-hc4500"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
CDN = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/"

# 1. SOURCES ---------------------------------------------------------------------------------------------------------------
M = "manual/DN-HC4500_ownersmanual.pdf"
P.source("TOP", M, page=24, title="Owner's manual p.24: front panel, dimension drawing (vector)", tag="drw", tol=0.25)
P.source("SIDE", M, page=7, title="Owner's manual p.7: right end with the socket panel (vector)", tag="drw", tol=0.25)
P.source("SPEC", M, page=24, title="Owner's manual p.24: specifications and dimensions")
P.source("SHEET", "manual/DN-HC4500-datasheet.pdf", title="Maker data sheet")
P.source("FLAT", "photo/long-mcquade_xl_DNHC4500.jpg", title="Straight front picture, lit", tag="photo", tol=0.4)
P.source("HERO", "photo/long-mcquade_xl_dn_hc4500.jpg", title="Three-quarter picture with the rear wall", tag="photo", tol=1.5)
P.source(
    "USED",
    "photo/audiofanzine_denon-dj-dn-hc4500-4662645.jpg",
    title="Photo of a used unit: right third of the panel",
    tag="photo",
    tol=0.4,
)
P.source(
    "USED2",
    "photo/marktplaats_9c80c91b-4873-4b8a-8b71-3f49b8206d62.jpg",
    title="Photo of a used unit: whole panel",
    tag="photo",
    tol=0.6,
)
P.source(
    "SOCK",
    "photo/marktplaats_071bf18e-0066-4a18-ac2d-4fcaea13ca0e.jpg",
    title="Photo of a used unit: socket panel",
    tag="photo",
    tol=0.4,
)
P.source(
    "SOCK2",
    "photo/audiofanzine_denon-dj-dn-hc4500-4662648.jpg",
    title="Photo of a used unit: recess with cables",
    tag="photo",
    tol=1.5,
)
P.source(
    "SOCK3",
    "photo/audiofanzine_denon-dj-dn-hc4500-4662651.jpg",
    title="Photo of a used unit: recess with cables, second",
    tag="photo",
    tol=1.5,
)
P.source("END", "photo/slashgear_8-16-07-dn-hc4500_3.jpg", title="Straight picture of the right end", tag="photo", tol=0.5)
P.source(
    "BARE", "photo/bigcommerce_top-panel-dnhc4500-3__67513.1544686613.jpg", title="Spare: bare front panel", tag="photo", tol=0.6
)
P.source(
    "S_JOG",
    "photo/bigcommerce_jog-disc-unit-dnhc4500-denon-dnhc4500-3__58309.1544686901.jpg",
    title="Spare: jog disc unit",
    tag="photo",
    tol=0.6,
)
P.source(
    "S_VFD", "photo/bigcommerce_3938096002__33594.1567530109.jpg", title="Spare: vacuum fluorescent display", tag="photo", tol=1
)
P.source(
    "SISTER",
    "service/parts-list-DND4500_SM_V01.pdf",
    title="Service manual parts list of the DN-D4500, whose remote control is built the same way",
)
T, S = P.drawing("work/top.json", "TOP"), P.drawing("work/right.json", "SIDE")
t = lambda v, how, tol=0.25: drw(v, "TOP", how, tol)
s = lambda v, how, tol=0.25: drw(v, "SIDE", how, tol)
ph = lambda v, src, how, tol=0.4: photo(v, src, how, tol)

# 2. BODY ------------------------------------------------------------------------------------------------------------------
W, D = pub(482, "SPEC", "width"), t(132.43, "height of the panel, centre of the outline")
FOOT, H = s(3.30, "foot below the case"), s(91.51, "foot sole to panel face")
DX = 212.73  # right deck = left deck + DX (all 40 shapes of both decks agree to 0.05 mm)
PZ = 2.0  # thickness of the panel
XA, XR, XB = (
    ph(26, "HERO", "left end of the case, camera solved on 128 marks", 2),
    ph(402.5, "USED", "wall of the recess, camera solved on 85 marks", 1.5),
    ph(456.2, "USED", "right end of the upper case, same camera", 1.5),
)
Y0, Y1 = s(2.71, "upper long wall"), s(129.73, "lower long wall")
SHELF = s(66.25, "shelf over the socket panel")
P.identity = dict(
    brand="Denon DJ",
    model="DN-HC4500",
    maker="D&M Professional (Denon DJ)",
    category="controller",
    decks=2,
    mixer_channels=0,
    year_released=tp(2007, "END", "news article of 16 August 2007; the list says 2008", 1),
    status="discontinued",
    colours=["black"],
    form="19 inch rack unit, 3 units high, also for table use",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t(2.0, "corner of the plate"),
    published=dict(
        width_mm=W,
        depth_mm=pub(132, "SPEC", "height of the panel in the rack"),
        height_mm=pub(106, "SPEC", "greatest depth, over the jog knob"),
        weight_kg=pub(3.7, "SPEC"),
        case_depth_mm=pub(88.2, "SPEC", "panel face to the back of the case, without feet"),
        rack_hole_pitch_mm=[pub(465, "SPEC"), pub(57.2, "SPEC")],
    ),
    feet=dict(count=4, dia_mm=14.5),
    engine=dict(
        body_color="#131314",
        face_color="#101011",
        top_color="#171718",
        legend_color="#e4e4e4",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
    studio_view="The front panel is the top face and the unit lies on its back, feet on the desk. In a rack it is turned up by 90 degrees round its lower edge: y then runs down, z runs out of the rack.",
)
P.materials = [
    dict(
        part="front panel",
        material="painted metal plate, 2 mm (metal shows in the rack holes)",
        finish="fine textured black paint",
        color="#171718",
        src="USED",
    ),
    dict(
        part="case",
        material="bent sheet steel (est)",
        finish="textured black paint, bare metal at the cut edges",
        color="#131314",
        src="END",
    ),
    dict(part="keys", material="silicone rubber, translucent white or dark grey", finish="satin", color="#e9e4d6", src="USED"),
]
P.specs = dict(
    power="US and Canada 12 W, built-in supply, two-pin mains inlet",
    weight_kg=3.7,
    display="VFD 40 x 100 mm",
    jog="71 mm touch jog",
    pitch_fader="60 mm with centre tap, 1024 steps",
    audio="USB audio, 2 stereo outputs",
)
P.io = [
    dict(panel="right", what=w, count=n)
    for w, n in (
        ("USB type B", 1),
        ("RCA stereo line out", 2),
        ("mini-DIN 8 DRIVE", 1),
        ("3.5 mm X-CONTROL", 1),
        ("3.5 mm fader start", 2),
        ("mains inlet", 1),
        ("power switch", 1),
    )
]
P.check("panel width", 482.0, 482, "SPEC", 0.5)
P.check("panel height in the rack", 132.43, 132, "SPEC", 0.5)
P.check("rack hole pitch, along", 473.50 - 8.50, 465, "SPEC", 0.5)
P.check("rack hole pitch, across", 94.91 - 37.52, 57.2, "SPEC", 0.5)
P.check("case depth without feet", 91.51 - 3.30, 88.2, "SPEC", 0.5)
P.check("greatest depth with feet and jog knob", 106.01, 106, "SPEC", 0.5)

# 3. PIECES ----------------------------------------------------------------------------------------------------------------
OFF, LEN = float(XA + XB) / 2 - 241.0, float(XB - XA)
P.part(
    "case",
    "Case: long upper box with the shorter lower box",
    "chassis",
    dict(w=XB - XA, d=Y1 - Y0, h=s(86.21, "case bottom to the back of the panel")),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="drw",
        src="SIDE",
        tol=1.5,
        base="underside of the case, 3.3 mm above the desk",
        solids=[
            dict(box=[402.5 - 1.2 - 26, 127.02, 63.2], r=0.6, at=[(26 + 401.3) / 2 - 241, 0, 0]),
            dict(box=[LEN, 127.02, 23.0], r=0.6, at=[OFF, 0, 63.2]),
        ],
    ),
    dims=dict(
        recess_length=XB - XR,
        recess_height=SHELF - FOOT,
        sheet=est(1.2, "bare edge seen in USED, about a tenth of the foot width", 0.4),
    ),
    material="bent sheet steel (est)",
    colour="#131314",
    finish="textured black paint",
    detail=[
        "The lower box ends 54 mm before the upper box: the socket panel stands back in that recess, so plugs stay inside the width of the rack unit.",
        "Maker lettering and a grey label on the upper long wall: left blank.",
    ],
    refs=[("SIDE", "end outline"), ("USED", "rear wall and recess"), ("HERO", "rear wall and left end")],
    build=["Two boxes, one on the other, flush on three sides.", "Bevel the bends 0.6 mm."],
    unknown=["how the sheets are joined", "left end wall in detail"],
)
P.part(
    "front_panel",
    "Front panel (cover plate)",
    "plate",
    dict(w=W, d=D, h=s(2.0, "plate thickness")),
    look=dict(type="plate"),
    dims=dict(corner_r=t(2.0, "corner")),
    material="metal plate, painted",
    colour="#171718",
    finish="fine textured black, white print",
    refs=[("TOP", "outline and all openings"), ("USED", "surface and print"), ("BARE", "the bare plate as a spare")],
    build=[
        "Cut one opening for every key, the jogs, the displays and the fader slots.",
        "Notch under each jog opening for the blue lens.",
    ],
)
P.part(
    "rack_hole_edge",
    "Bare edge of a rack hole",
    "other",
    dict(w=pub(10, "SPEC"), d=pub(7, "SPEC"), h=s(2.0, "plate thickness")),
    dims=dict(opening_w=pub(10, "SPEC"), opening_d=pub(7, "SPEC"), opening_corner_r=t(3.5, "round ends")),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        base="back of the panel",
        solids=[
            dict(
                xy=[[-1.5 * 1 + 0, -3.5], [1.5, -3.5]]
                + [[1.5 + 3.5 * math.sin(math.radians(a)), -3.5 * math.cos(math.radians(a))] for a in range(15, 180, 15)]
                + [[1.5, 3.5], [-1.5, 3.5]]
                + [[-1.5 - 3.5 * math.sin(math.radians(a)), 3.5 * math.cos(math.radians(a))] for a in range(15, 180, 15)],
                holes=[
                    [[-1.5, -3.38], [1.5, -3.38]]
                    + [[1.5 + 3.38 * math.sin(math.radians(a)), -3.38 * math.cos(math.radians(a))] for a in range(15, 180, 15)]
                    + [[1.5, 3.38], [-1.5, 3.38]]
                    + [[-1.5 - 3.38 * math.sin(math.radians(a)), 3.38 * math.cos(math.radians(a))] for a in range(15, 180, 15)]
                ],
                h=2.0,
            )
        ],
    ),
    material="the plate itself: bare metal wall of the hole",
    colour="#b9bcc2",
    finish="bare metal",
    refs=[("TOP", "place and size"), ("USED", "bare wall")],
    build=["No piece of its own: a skin 0.1 mm thick that shows the bare metal in the hole of the front panel."],
)
P.part(
    "socket_panel",
    "Socket panel",
    "panel",
    dict(w=Y1 - Y0, d=s(61.51, "height of the panel"), h=est(1.2, "bare edge seen in USED", 0.4)),
    dims=dict(corner_r_top=s(2, "upper corners")),
    look=dict(type="plate"),
    profile=dict(kind="solids", c="drw", src="SIDE", tol=0.3, base="inner face", solids=[dict(box=[127.02, 61.51, 1.2], r=1.5)]),
    material="sheet steel",
    colour="#0f0f10",
    finish="smooth satin black, bare metal edge, white print",
    refs=[("SIDE", "outline"), ("SOCK", "whole panel"), ("END", "straight view")],
    build=["Flat plate at the end of the lower box."],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=s(14.5, "width"), h=FOOT),
    look=dict(type="foot"),
    material="rubber",
    colour="#17130f",
    finish="matt",
    refs=[("SIDE", "width and height"), ("END", "both feet")],
    build=["Disc with a small bevel."],
)
P.part(
    "screw_panel",
    "Countersunk panel screw",
    "screw",
    dict(
        dia=ph(6.2, "USED", "head on the rectified photo; drawn 5.5", 0.4),
        h=est(0.3, "head flush with the plate, only a skin is built", 0.2),
    ),
    look=dict(type="screw", style="phillips"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.3,
        base="0.2 mm below the panel face",
        solids=[
            dict(cyl=[6.2, 0.24], bevel=0.03),
            dict(box=[2.9, 0.7, 0.02], at=[0, 0, 0.235], colour="#000000"),
            dict(box=[0.7, 2.9, 0.02], at=[0, 0, 0.235], colour="#000000"),
        ],
    ),
    material="steel, black",
    colour="#1c1c1d",
    finish="black oxide",
    refs=[("TOP", "six places"), ("USED", "two of them close"), ("SISTER", "same screw 3 x 6 in the sister unit")],
    build=["Flat head level with the panel, Phillips cross."],
)
CROSS = lambda z, w=3.6: [dict(box=[w, 0.8, 1.2], at=[0, 0, z], cut=True), dict(box=[0.8, w, 1.2], at=[0, 0, z], cut=True)]
SCR = [[0, 0], [3.25, 0], [3.25, 1.3], [2.9, 2.0], [1.9, 2.5], [0, 2.5]]
P.part(
    "screw_pan",
    "Pan head screw",
    "screw",
    dict(dia=s(6.5, "head"), h=s(2.5, "head")),
    look=dict(type="screw", style="phillips"),
    profile=dict(kind="solids", solids=[dict(rz=SCR)] + CROSS(1.6), base="wall", c="drw", src="SIDE", tol=0.3),
    material="steel, black",
    colour="#2b2b2c",
    finish="black oxide, worn grey",
    refs=[("SIDE", "ten on the socket panel"), ("SOCK", "photo"), ("END", "straight view")],
    build=["Revolve; Phillips cross 3.6 mm wide."],
)
P.part(
    "screw_washer",
    "Pan head screw with washer",
    "screw",
    dict(dia=s(8.0, "washer"), h=s(2.9, "washer and head", 0.4)),
    look=dict(type="screw", style="phillips"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [4.0, 0], [4.0, 0.3], [3.25, 0.5], [3.25, 1.7], [2.9, 2.4], [1.9, 2.9], [0, 2.9]])] + CROSS(2.0),
        base="wall",
        c="drw",
        src="SIDE",
        tol=0.4,
    ),
    material="steel, black",
    colour="#2b2b2c",
    finish="black oxide",
    refs=[("SIDE", "in the end wall and in profile on both long walls"), ("USED", "close on the rear wall"), ("END", "end wall")],
    build=["Revolve; Phillips cross."],
)

UNLIT, DARK = "#e9e4d6", "#4a4b50"
KH = ph(2.7, "END", "TAP, RANGE and PLAY LIST read 2.6 to 3.0 mm with the solved camera; the end drawing shows 3.0", 0.3)
TR = est(0.5, "rubber key with carbon contact", 0.3)
INS_LIGHT = [[0, 0], [0.05, 1.2], [0.25, 2.2], [0.5, 2.5], [0.95, 2.7]]  # cream keys taper a little
INS_DARK = [[0, 0], [0.05, 1.5], [0.25, 2.3], [0.7, 2.7]]  # grey keys stand free in it, soft shoulder
CORR = "grey keys: inner outline of the drawing; cream keys: 0.35 mm more than the inner outline, as read unlit on FLAT (BACK 10.8, TAP 13.05, CUE 21.2 mm wide)"


def key(id, name, w, d, r, ow, od, orr, colour, refs, light=None, spare=None, **k):
    if colour == UNLIT:
        k["detail"] = [f"Top outline {w} x {d} mm (inner outline of the drawing)."]
        w, d, r = round(w + 0.35, 2), round(d + 0.35, 2), round(r + 0.17, 2)
    INS = INS_LIGHT if colour == UNLIT else INS_DARK
    dims = dict(
        opening_w=t(ow, "outer outline"),
        opening_d=t(od, "outer outline"),
        opening_corner_r=t(orr, "outer outline"),
        corner_r=t(r, "corner"),
        top_edge_r=est(0.5, "soft edge seen in USED", 0.2),
    )
    P.part(
        id,
        name,
        "button",
        dict(w=t(w, CORR), d=t(d, CORR), h=KH, corner_r=t(r, "corner")),
        dims=dims,
        look=dict(type="button", style="rubber", **(dict(light=light) if light else {})),
        light=(
            dict(colour=light, where="whole key lights from inside", off="cream white; used units have turned ivory")
            if light
            else None
        ),
        profile=dict(kind="inset", inset=INS, c="photo", src="END", tol=0.3, base="panel face"),
        material="silicone rubber, translucent" if light else "silicone rubber",
        colour=colour,
        finish="satin",
        motion=dict(kind="press", axis="z", travel_mm=TR),
        mount="one rubber sheet per group, held behind the panel",
        refs=refs,
        build=["Rounded block, soft upper edge.", "The rubber skirt under the panel is wider than the opening: not visible."],
        **k,
    )


def rkey(id, name, dia, od, colour, refs, light=None, **k):
    if colour == UNLIT:
        k["detail"] = [f"Top outline {dia} mm (inner outline of the drawing)."]
        dia = round(dia + 0.35, 2)
    INS = INS_LIGHT if colour == UNLIT else INS_DARK
    P.part(
        id,
        name,
        "button",
        dict(dia=t(dia, CORR), h=KH),
        dims=dict(opening_dia=t(od, "outer outline"), top_edge_r=est(0.5, "soft edge seen in USED", 0.2)),
        look=dict(type="button", style="rubber", **(dict(light=light) if light else {})),
        light=(
            dict(colour=light, where="whole key lights from inside", off="cream white; used units have turned ivory")
            if light
            else None
        ),
        profile=dict(
            kind="revolve",
            rz=[[0, 0]] + [[round(dia / 2 - a, 2), b] for a, b in INS] + [[0, 2.7]],
            c="photo",
            src="END",
            tol=0.3,
            base="panel face",
        ),
        material="silicone rubber, translucent" if light else "silicone rubber",
        colour=colour,
        finish="satin",
        motion=dict(kind="press", axis="z", travel_mm=TR),
        refs=refs,
        build=["Short cylinder with a soft upper edge."],
        **k,
    )


key(
    "key_function",
    "Function key 1 to 5",
    11.99,
    7.49,
    3.74,
    13.48,
    8.99,
    4.4,
    UNLIT,
    [("TOP", "plan"), ("FLAT", "lit"), ("USED", "unlit")],
    "#ffb347",
)
key(
    "key_hot",
    "HOT START keys A1 and A2",
    11.99,
    7.49,
    3.74,
    13.48,
    8.99,
    4.4,
    UNLIT,
    [("TOP", "plan"), ("FLAT", "lit"), ("USED2", "unlit")],
    "#ffb347",
)
key(
    "key_loop",
    "FLIP, B and EXIT/RELOOP keys",
    11.99,
    7.49,
    3.74,
    13.48,
    8.99,
    4.4,
    DARK,
    [("TOP", "plan"), ("USED2", "all three"), ("USED", "B and EXIT close")],
)
rkey(
    "key_small", "Small round key", 7.49, 8.99, DARK, [("TOP", "plan"), ("USED2", "TIME to CONT"), ("USED", "effect keys close")]
)
rkey("key_source", "SOURCE key, red", 7.49, 8.99, "#d8261f", [("TOP", "plan"), ("USED", "close"), ("FLAT", "straight")])


def half(sign):
    x0, x1, r = -4.49, 4.49, 4.2
    y = 4.49
    arc = [[x1 - r + r * math.sin(math.radians(a)), -y + r - r * math.cos(math.radians(a))] for a in range(0, 91, 10)] + [
        [x1 - r + r * math.cos(math.radians(a)), y - r + r * math.sin(math.radians(a))] for a in range(0, 91, 10)
    ]
    return [[round(sign * a, 2), round(b, 2)] for a, b in ([[x0, -y]] + arc + [[x0, y]])]


def shrink(L, k):
    return [[round(a * k, 3), round(b * k, 3)] for a, b in L]


for side, sign in (("left", -1), ("right", 1)):
    P.part(
        f"key_half_{side}",
        f"Half round key, round on the {side}",
        "button",
        dict(w=t(8.98, CORR), d=t(8.99, CORR), h=KH),
        dims=dict(
            opening_w=t(10.48, "outer outline"),
            opening_d=t(10.49, "outer outline"),
            opening_corner_r=t(1.0, "straight side; the round side has r 5"),
            round_side_r=t(4.4, "outline"),
        ),
        look=dict(type="button", style="rubber"),
        profile=dict(
            kind="solids",
            c="drw",
            src="TOP",
            tol=0.3,
            base="panel face",
            solids=[
                dict(xy=half(sign), h=2.0),
                dict(xy=shrink(half(sign), 0.95), h=0.4, at=[0, 0, 2.0]),
                dict(xy=shrink(half(sign), 0.87), h=0.3, at=[0, 0, 2.4]),
            ],
        ),
        material="silicone rubber",
        colour=DARK,
        finish="satin, white print",
        motion=dict(kind="press", axis="z", travel_mm=TR),
        detail=[
            "Search pair and bend pair are each one rubber piece with two keys (spare 1132124002); a bar of the panel stands between them."
        ],
        refs=[("TOP", "plan"), ("USED", "close"), ("FLAT", "straight")],
        build=[
            "Outline with one round side, pulled up 2.7 mm, soft upper edge 0.4 mm.",
            "The opening has the same shape 0.75 mm larger all round.",
        ],
    )
key("key_back", "BACK key", 10.49, 5.99, 2.99, 11.99, 7.49, 3.74, UNLIT, [("TOP", "plan"), ("USED", "close")])
key(
    "key_playlist",
    "PLAY LIST key",
    16.0,
    9.0,
    4.49,
    17.2,
    10.5,
    5.2,
    UNLIT,
    [("TOP", "plan"), ("USED", "close, unlit"), ("FLAT", "lit red")],
    "#ff3b22",
)
rkey(
    "key_tap",
    "TAP and JOG MODE key",
    12.48,
    13.98,
    UNLIT,
    [("TOP", "plan"), ("USED", "TAP close"), ("FLAT", "JOG MODE lit green and amber")],
    "#8fe04a",
)
rkey("key_range", "RANGE key", 10.99, 12.48, DARK, [("TOP", "plan"), ("USED", "close"), ("USED2", "straight")])
key(
    "key_cue",
    "CUE key",
    20.97,
    14.48,
    0.8,
    22.47,
    15.98,
    1.0,
    UNLIT,
    [("TOP", "plan"), ("USED2", "unlit"), ("FLAT", "right deck lit red")],
    "#ff2a1a",
)
key(
    "key_play",
    "PLAY/PAUSE key",
    20.97,
    14.48,
    0.8,
    22.47,
    15.98,
    1.0,
    UNLIT,
    [("TOP", "plan"), ("USED2", "unlit"), ("FLAT", "left deck lit green")],
    "#27d36b",
)
P.part(
    "led_dot",
    "Indicator light",
    "led",
    dict(dia=t(2.0, "outline"), h=s(0.3, "dome", 0.2)),
    dims=dict(opening_dia=ph(2.3, "USED", "dark ring round the light", 0.3)),
    look=dict(type="led"),
    light=dict(
        colour="#7be31a",
        where="whole dome; effect lights green or red, PLAY LIST light red, PITCH/KEY light green",
        off="clear, looks black",
    ),
    material="clear plastic",
    colour="#2a2c2a",
    finish="clear, glossy",
    refs=[("TOP", "places"), ("USED", "close, off"), ("FLAT", "lit")],
    build=["Small dome in a round hole."],
)
KR = [[0, 0], [6.7, 0], [6.45, 9.6], [6.3, 10.3], [5.8, 10.7], [0, 10.7]]
FL = [
    dict(cyl=[0.9, 9.0], at=[round(6.8 * math.sin(math.radians(a)), 3), round(6.8 * math.cos(math.radians(a)), 3), 0.8], cut=True)
    for a in range(0, 360, 15)
]
P.part(
    "param_ring",
    "Light ring under the PARAMETERS knob",
    "ring",
    dict(dia=ph(19.2, "USED", "outer edge on the rectified photo; drawn 18.5", 0.4), h=s(1.0, "side view", 0.3)),
    look=dict(type="grille"),
    dims=dict(opening_dia=t(20.3, "outermost circle")),
    light=dict(colour="#3f7bff", where="whole ring", off="pale grey"),
    profile=dict(
        kind="revolve", rz=[[0, 0], [9.6, 0], [9.6, 0.7], [9.2, 1.0], [0, 1.0]], base="panel face", c="drw", src="SIDE", tol=0.3
    ),
    material="translucent plastic",
    colour="#9fb0c4",
    finish="satin",
    refs=[("TOP", "rings"), ("USED", "close, off"), ("FLAT", "lit blue")],
    build=["Flat disc, slightly round edge; glows blue."],
)
P.part(
    "param_knob",
    "PARAMETERS knob, turn and press",
    "encoder",
    dict(
        dia=ph(13.4, "END", "width near the base; drawn 13.7", 0.4),
        h=ph(
            10.7,
            "END",
            "top 11.6 to 12.2 mm above the panel, 11.3 to 11.6 in USED, less the 1.0 mm ring; the manual draws only 7.85",
            0.5,
        ),
        top_dia=ph(12.6, "END", "width at the top", 0.4),
    ),
    look=dict(type="encoder", style="fluted", cap_color="#121213", body_color="#0f0f10"),
    profile=dict(kind="solids", base="top of the light ring", c="photo", src="END", tol=0.5, solids=[dict(rz=KR)] + FL),
    dims=dict(flutes=ph(24, "USED", "counted on the visible half and doubled", 3), flute_w=ph(0.9, "USED", "groove", 0.3)),
    material="plastic",
    colour="#121213",
    finish="satin side, matt top",
    motion=dict(kind="rotate", axis="z", endless=True, press_mm=est(0.5, "push encoder", 0.3)),
    refs=[("END", "side view"), ("USED", "flutes, flat top, height")],
    build=["Revolve.", "Cut 24 grooves from just above the base to the shoulder."],
)
P.part(
    "jog_body",
    "Jog wheel, lower ring",
    "wheel",
    dict(dia=s(68.2, "side view"), h=s(6.5, "side view")),
    dims=dict(opening_dia=t(72.91, "opening in the panel")),
    look=dict(type="jog_wheel"),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [34.1, 0], [34.1, 5.9], [33.6, 6.5], [0, 6.5]],
        base="panel face",
        c="drw",
        src="SIDE",
        tol=0.4,
    ),
    material="plastic or metal, black (est)",
    colour="#151516",
    finish="textured black",
    refs=[("SIDE", "side outline"), ("END", "seen under the disc"), ("USED", "dark rim outside the disc")],
    build=["Turned ring; continues below the panel."],
    unknown=["what is under the panel"],
)
P.part(
    "jog_mat",
    "Slip mat",
    "other",
    dict(dia=s(63.8, "side view"), h=s(0.6, "side view, two of them", 0.3)),
    look=dict(type="jog_wheel"),
    profile=dict(
        kind="revolve", rz=[[0, 0], [31.9, 0], [31.9, 0.6], [0, 0.6]], base="top of the lower ring", c="drw", src="SIDE", tol=0.4
    ),
    material="thin film or felt",
    colour="#2a2a2b",
    finish="matt, fine turned rings; one used unit has a red one",
    refs=[("SIDE", "two thin layers"), ("USED", "red under the clear disc"), ("USED2", "grey-brown under the clear disc")],
    build=["Two flat discs, one on the other, seen through the clear disc."],
    maker_part="DPM681, DPM680, DPM679 (top, middle, bottom, as sold by the parts shop)",
)
P.part(
    "jog_disc",
    "Jog disc, clear",
    "platter",
    dict(dia=pub(71, "SPEC", "71 mm touch jog"), h=s(0.8, "side view", 0.2)),
    dims=dict(dia_on_photo=ph(70.6, "S_JOG", "3.73 times the 19.0 mm knob; 70.3 in USED with solved camera", 0.8)),
    look=dict(type="jog_wheel"),
    profile=dict(
        kind="solids",
        base="top of the slip mats",
        c="pub",
        src="SPEC",
        tol=0.6,
        solids=[dict(rz=[[0, 0], [35.4, 0], [35.5, 0.1], [35.5, 0.7], [35.4, 0.8], [0, 0.8]], alpha=0.35, colour="#3a3a3a")],
    ),
    material="clear plastic, very fine turned rings",
    colour="#3a3a3a",
    finish="glossy, bright edge",
    motion=dict(kind="rotate", axis="z", endless=True),
    refs=[("SIDE", "side outline"), ("S_JOG", "the disc on its own"), ("USED", "clear over a red mat")],
    build=["Thin clear disc over the mats.", "Its edge catches the light as a pale line."],
)
P.part(
    "jog_knob",
    "Jog centre knob",
    "knob",
    dict(dia=s(19.0, "side view"), h=s(5.98, "side view"), top_dia=s(11.7, "side view")),
    dims=dict(
        cap_dia=ph(10.5, "USED", "matt cap in the top", 0.5), notch_w=ph(1.9, "S_JOG", "small notch in the lower edge", 0.4)
    ),
    look=dict(type="grille"),
    profile=dict(
        kind="solids",
        base="top of the disc",
        c="drw",
        src="SIDE",
        tol=0.3,
        solids=[
            dict(rz=[[0, 0], [9.5, 0], [9.5, 1.0], [6.09, 5.6], [5.8, 5.98], [0, 5.98]], colour="#26282c", metal=True),
            dict(cyl=[10.5, 0.06], at=[0, 0, 5.96], colour="#0c0c0d"),
            dict(cyl=[1.9, 1.6], at=[-9.3, 1.6, -0.1], cut=True),
        ],
    ),
    material="turned aluminium, black",
    colour="#26282c",
    finish="satin metal, matt black cap",
    refs=[("SIDE", "side outline"), ("S_JOG", "from above"), ("USED", "shine and cap")],
    build=["Revolve the cone.", "Matt disc in the top.", "Notch on the left of the lower edge."],
)
RO, RI = 38.2, 36.6
A0 = math.degrees(math.asin(11.85 / RO))
A1 = math.degrees(math.asin(11.85 / RI))
LY = (85.69 + RO + 85.69 + RI * math.cos(math.radians(A1))) / 2
LENS = [
    [round(RO * math.sin(math.radians(A0 * k / 8)), 2), round(85.69 + RO * math.cos(math.radians(A0 * k / 8)) - LY, 2)]
    for k in range(-8, 9)
] + [
    [round(RI * math.sin(math.radians(A1 * k / 8)), 2), round(85.69 + RI * math.cos(math.radians(A1 * k / 8)) - LY, 2)]
    for k in range(8, -9, -1)
]
P.part(
    "jog_lens",
    "Jog light, clear lens",
    "lens",
    dict(
        w=ph(23.7, "FLAT", "lit field", 0.4),
        d=ph(max(q[1] for q in LENS) - min(q[1] for q in LENS), "FLAT", "lit field below the jog", 0.5),
        h=est(0.12, "level with the panel; only its face is built", 0.2),
    ),
    look=dict(type="lamp"),
    light=dict(colour="#4a6bff", where="whole lens, brightest in the middle", off="milky white"),
    profile=dict(kind="xy", xy=LENS, c="photo", src="FLAT", tol=0.4, base="panel face"),
    material="clear or milky plastic",
    colour="#c9ccd2",
    finish="satin",
    refs=[("TOP", "notch under the jog"), ("FLAT", "lit blue"), ("USED2", "off, white")],
    build=["Curved strip that follows the jog; its inner edge lies under the disc."],
    maker_part="00D1431302004",
)
P.part(
    "window",
    "Display window",
    "display",
    dict(w=t(81.90, "outline"), d=t(36.95, "outline"), h=est(0.2, "looks level with the panel in USED", 0.3)),
    dims=dict(
        opening_w=t(81.90, "outline"),
        opening_d=t(36.95, "outline"),
        opening_corner_r=t(1.77, "corner"),
        corner_r=t(1.77, "corner"),
    ),
    look=dict(type="display", style="vfd"),
    material="smoked acrylic",
    colour="#120a10",
    finish="glossy, dark purple",
    refs=[("TOP", "outline"), ("USED", "off"), ("FLAT", "on")],
    build=["Smoked pane let into the opening; the tube lies behind it."],
    maker_part="1431303100",
)
P.part(
    "vfd",
    "Vacuum fluorescent display",
    "display",
    dict(w=pub(100, "SPEC"), d=pub(40, "SPEC"), h=est(7, "usual thickness of such a tube, 6 to 8 mm", 1.5)),
    look=dict(type="display"),
    material="glass",
    colour="#1c1f20",
    finish="clear glass, grey grids",
    detail=[
        "Shows track number, minutes, seconds, frames, pitch or BPM, two text lines of 12 characters, a bar and a turning disc sign."
    ],
    refs=[("S_VFD", "the tube on its own"), ("FLAT", "lit")],
    build=["Glass block behind the window; hidden except for its light."],
)
CAP = [
    [-6.0, 0],
    [-6.0, 0.8],
    [-5.87, 1.15],
    [-5.1, 2.6],
    [-4.7, 3.7],
    [-4.51, 4.58],
    [-4.51, 7.6],
    [-4.0, 8.02],
    [4.0, 8.02],
    [4.51, 7.6],
    [4.51, 4.58],
    [4.7, 3.7],
    [5.1, 2.6],
    [5.87, 1.15],
    [6.0, 0.8],
    [6.0, 0],
]
P.part(
    "fader_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t(15.98, "outline"),
            d=t(11.99, "outline"),
            h=ph(9.4, "END", "top of the cap, solved camera; the manual draws 10.5", 0.5),
            color="#161617",
            line=True,
            line_color="#e9e4d6",
        )
    ),
    dims=dict(
        gap_below=ph(1.5, "END", "lower edge of the cap; the manual draws 2.5", 0.5),
        top_d=s(9.0, "side view"),
        line_w=t(11.99, "white line"),
        line_d=t(1.0, "white line"),
        stem_w=est(3, "slot is 3.2 mm wide", 0.4),
        stem_d=s(4.0, "side view"),
    ),
    look=dict(type="pitch_fader"),
    profile=dict(
        kind="solids",
        base="panel face",
        c="photo",
        src="END",
        tol=0.5,
        solids=[
            dict(side=[[a, round(b * 0.985 + 1.5, 2)] for a, b in CAP], w=15.98),
            dict(box=[2.6, 4.0, 3.0]),
            dict(box=[13.6, 1.0, 0.08], at=[0, 0, 9.38], colour="#efe9d8"),
        ],
    ),
    material="plastic",
    colour="#161617",
    finish="satin",
    motion=dict(kind="slide", axis="y", travel_mm=pub(60, "SPEC", "60 mm fader with centre tap")),
    refs=[("TOP", "plan"), ("SIDE", "side outline"), ("USED", "close")],
    build=["Pull the side outline 16 mm wide: the two long sides are hollow curves.", "White line across the top."],
)


# sockets
def sock(id, name, size, solids, colour, material, detail=(), dims=None, refs=(), style=None, standard=None, **k):
    P.part(
        id,
        name,
        k.pop("kind", "socket"),
        size,
        dims=dims,
        look=dict(type="socket", style=style or id),
        profile=dict(kind="solids", solids=solids, c="drw", src="SIDE", tol=k.pop("tol", 0.5), base="socket panel"),
        colour=colour,
        material=material,
        finish=k.pop("finish", "satin"),
        detail=detail,
        standard=standard,
        refs=refs,
        build=["Outline from the end drawing, height from two solved photos."],
        **k,
    )


RCH = ph(6.5, "SOCK", "camera solved on 12 marks: front ring stands 6.3 mm out", 2)
for n, col in (("white", "#efeee8"), ("red", "#d8322c")):
    sock(
        f"rca_{n}",
        f"RCA socket, {n}",
        dict(dia=s(8.3, "barrel"), protrude=RCH),
        [
            dict(cyl=[11.0, 0.8], colour="#121212"),
            dict(cyl=[8.3, 6.5], colour="#cfcabb", metal=True, bevel=0.3),
            dict(cyl=[6.6, 0.06], at=[0, 0, 6.48], colour=col),
            dict(cyl=[3.0, 5], at=[0, 0, 2.5], cut=True),
            dict(cyl=[2.98, 0.1], at=[0, 0, 2.5], colour="#050505"),
        ],
        "#cfcabb",
        "nickel plated, coloured plastic ring",
        dims=dict(flange_dia=s(11.0, "outer circle"), hole_dia=s(3.0, "hole")),
        refs=[("SIDE", "place and circles"), ("SOCK", "photo"), ("END", "straight")],
        style=f"rca_{n}",
        standard="rca",
    )
PINS = [(-3.3, -3.1), (0, -3.1), (3.3, -3.1), (-3.4, 0), (0, 0), (3.4, 0), (-2.2, 3.1), (2.2, 3.1)]
sock(
    "mini_din",
    "DRIVE socket, 8-pin mini-DIN",
    dict(dia=s(12.5, "outer circle"), protrude=est(0.8, "thin metal rim in SOCK", 0.5)),
    [
        dict(cyl=[12.5, 0.4], colour="#1a1a1a"),
        dict(rz=[[4.7, 0], [5.4, 0], [5.4, 0.8], [4.7, 0.8], [4.7, 0]], colour="#c9c9c6", metal=True),
        dict(cyl=[9.4, 0.45], colour="#1d1d1f"),
    ]
    + [dict(cyl=[0.9, 0.05], at=[a, b, 0.44], colour="#000000") for a, b in PINS],
    "#c9c9c6",
    "metal rim, black insulator",
    dims=dict(rim_dia=ph(10.8, "END", "metal rim", 0.4)),
    refs=[("SIDE", "circle"), ("SOCK", "photo"), ("END", "straight")],
)
sock(
    "usb_b",
    "USB type B socket",
    dict(w=s(12.0, "outline"), hgt=s(10.5, "outline"), protrude=est(0.6, "metal rim in SOCK", 0.5)),
    [
        dict(
            xy=[[-6, -3], [-3.8, -5.25], [3.8, -5.25], [6, -3], [6, 5.25], [-6, 5.25]],
            holes=[[[-4.6, -2.4], [-3.0, -4.1], [3.0, -4.1], [4.6, -2.4], [4.6, 4.2], [-4.6, 4.2]]],
            h=0.6,
            metal=True,
            colour="#c4c4c0",
        ),
        dict(box=[9.0, 8.2, 0.1], colour="#050505"),
        dict(box=[5.6, 2.8, 0.5], colour="#1a1a1c"),
    ],
    "#c4c4c0",
    "metal shell, black tongue",
    refs=[("SIDE", "outline"), ("SOCK", "photo"), ("END", "straight")],
    standard="usb-b-receptacle",
)
JH = ph(2.1, "SOCK", "camera solved: 1.9 mm; 2.2 mm in SOCK2", 1)
sock(
    "jack_35",
    "3.5 mm jack",
    dict(dia=s(7.5, "outer circle"), protrude=JH),
    [
        dict(rz=[[1.75, 0], [3.75, 0], [3.75, 1.7], [3.4, 2.1], [2.2, 2.1], [1.75, 1.6], [1.75, 0]]),
        dict(cyl=[3.5, 0.1], colour="#000000"),
    ],
    "#161618",
    "black plastic",
    dims=dict(hole_dia=s(3.5, "inner circle")),
    refs=[("SIDE", "circles"), ("SOCK2", "close"), ("END", "straight")],
)
FR = lambda w, h, r: [
    [round(sx * (w / 2 - r) + r * math.cos(math.radians(a)), 3), round(sy * (h / 2 - r) + r * math.sin(math.radians(a)), 3)]
    for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
    for a in range(a0, a0 + 91, 15)
]
sock(
    "power_frame",
    "Frame round the power switch",
    dict(w=s(28.0, "outline"), hgt=s(27.0, "outline"), protrude=ph(8, "SOCK", "camera solved on the four collar corners", 2.5)),
    [dict(xy=FR(28, 27, 2.0), holes=[FR(24, 14, 0.4)], h=1.5), dict(xy=FR(28, 18, 1.5), holes=[FR(24, 14, 0.4)], h=8.0)]
    + [dict(box=[5, 1.0, 0.06], at=[a, b, 1.48], colour="#000000") for a in (-6, 6) for b in (-11.0, 11.0)],
    "#1c1c1e",
    "black plastic",
    dims=dict(collar_hgt=s(18.0, "inner frame"), window_w=s(24.0, "rocker"), window_hgt=s(14.0, "rocker")),
    kind="bezel",
    refs=[("SIDE", "outline"), ("SOCK", "photo"), ("END", "straight")],
    detail=["A collar stands out round the rocker so that it cannot be switched by accident; two slots above and two below it."],
    tol=1.5,
)
P.part(
    "power_rocker",
    "POWER switch, rocker",
    "switch",
    dict(w=s(24.0, "outline", 0.3), hgt=s(14.0, "outline", 0.3), protrude=est(5.5, "deeper than the collar in SOCK", 2)),
    look=dict(type="switch", style="rocker"),
    profile=dict(
        kind="solids",
        c="est",
        src="SOCK",
        tol=1.5,
        base="socket panel",
        solids=[dict(pts=[[-11.6, 0], [-11.6, 5.5], [11.6, 5.5], [11.6, 0]], d=13.4)],
    ),
    material="plastic",
    colour="#202023",
    finish="satin",
    motion=dict(kind="rock", positions=2),
    refs=[("SIDE", "outline"), ("END", "straight"), ("SOCK", "photo")],
    build=["Block with a slightly curved face, let into the collar."],
)
sock(
    "ac_inlet",
    "Mains inlet, two pins",
    dict(w=s(19.2, "outline"), hgt=s(12.0, "outline"), protrude=est(1.0, "thin frame in SOCK", 0.7)),
    [
        dict(xy=FR(19.2, 12.0, 0.3), holes=[FR(16.6, 8.2, 3.9)], h=1.0),
        dict(box=[17, 8.6, 0.1], colour="#030303"),
        dict(cyl=[2.0, 0.8], at=[-4.3, 0, 0], colour="#c9c9c6", metal=True),
        dict(cyl=[2.0, 0.8], at=[4.3, 0, 0], colour="#c9c9c6", metal=True),
    ],
    "#19191b",
    "black plastic, metal pins",
    dims=dict(pin_pitch=s(8.6, "pins")),
    kind="socket",
    refs=[("SIDE", "outline and pins"), ("SOCK", "photo"), ("END", "straight")],
    detail=["Figure of eight opening, two notches in the middle, the right half with square corners in the drawing."],
    standard="iec-60320-c8",
    finish="matt",
)

# spare parts of this very unit
PAGE = "https://instrumentalparts.com/search.php?search_query=HC4500"
SP = lambda ids, num_, pic, shows: P.spare(ids, num_, CDN + pic, PAGE, shows)
SP(
    ["key_function"],
    "1132123003",
    "381733/112626/rubber-button-1-dnhc4500-denon-dnhc4500-3__41498.1544686929.jpg",
    "keys 1 to 5 as one rubber sheet with one round key",
)
SP(
    ["key_small", "key_half_left", "key_half_right", "key_back", "key_playlist", "key_tap"],
    "1132124002",
    "381734/112627/rubber-button-2-dnhc4500-denon-dnhc4500-3__09509.1544686929.jpg",
    "effect, search, back, bend, play list and TAP keys on one rubber sheet",
)
SP(
    ["key_cue", "key_play", "key_hot", "key_loop", "key_source"],
    "00D1132125001",
    "359711/108811/rubber-button-3-play-cue-dnhc4500-denon-pro-2__75347.1544684082.png",
    "TIME to SOURCE, hot start row, CUE, PLAY and JOG MODE keys on one rubber sheet",
)
SP(
    ["param_knob"],
    "1121024100",
    "381712/112619/knob-dnhc4500-denon-dnhc4500-2__45541.1544686925.jpg",
    "the knob on its own: grooves, slightly hollow top",
)
SP(["front_panel"], "1443034205", "380006/112025/top-panel-dnhc4500-3__67513.1544686613.jpg", "the bare front panel")
SP(
    ["jog_disc", "jog_knob"],
    "GEN8652",
    "381520/112586/jog-disc-unit-dnhc4500-denon-dnhc4500-3__58309.1544686901.jpg",
    "jog disc with its centre knob",
)
SP(["vfd"], "3938096002", "382374/115160/3938096002__33594.1567530109.jpg", "the display tube 17-BT-30GINK")
SP(
    ["power_rocker"],
    "1131689001",
    "380468/112071/power-button-dn610f-dns1000-bl-denon-dnhc4500-2__62558.1544686668.jpg",
    "the black button block",
)

# 4. PLACES ----------------------------------------------------------------------------------------------------------------
P.place("case", "body", 241.0, (Y0 + Y1) / 2, FOOT)
P.place("front_panel", "front_panel", W / 2, D / 2, H - PZ)
for i, x in enumerate((8.50, 473.50)):
    for j, y in enumerate((37.52, 94.91)):
        P.place("rack_hole_edge", f"rack_hole_{i}{j}", t(x, "centre"), t(y, "centre"), H - PZ, parent="front_panel")
P.place("socket_panel", "socket_panel", XR - 1.2, s(66.22, "middle"), s(35.26, "middle"), face="right", parent="body")
FX = [est(65, "mirrored from the right foot", 10), ph(362, "SOCK2", "front foot seen past the socket panel, solved camera", 8)]
for i, x in enumerate(FX):
    for j, y in enumerate((13.21, 119.22)):
        P.place("foot", f"foot_{i}{j}", x, s(y, "end view"), 0, parent="body")
for i, x in enumerate((31.26, 241.0, 450.74)):
    for j, y in enumerate((9.29, 123.15)):
        P.place("screw_panel", f"panel_screw_{i}{j}", t(x, "centre"), t(y, "centre"), H - 0.2, face="top", parent="front_panel")
for k, x in enumerate((80.9, 180.9, 280.9, 380.9)):
    P.place(
        "screw_washer",
        f"rear_screw_{k}",
        ph(x, "USED" if k == 3 else "HERO", "solved camera; the four stand 100 mm apart", 2.5),
        Y0,
        s(69.5, "profile in the end view"),
        face="rear",
        parent="body",
    )
    P.place(
        "screw_washer",
        f"front_screw_{k}",
        est(x, "the end drawing shows the same screw on this wall; x taken from the opposite wall", 15),
        Y1,
        s(69.5, "profile in the end view"),
        face="front",
        parent="body",
    )
P.place(
    "screw_pan",
    "rear_screw_low",
    ph(302.3, "USED", "solved camera", 2),
    Y0,
    s(50.2, "profile in the end view"),
    face="rear",
    parent="body",
)
P.place(
    "screw_pan",
    "front_screw_low",
    est(302.3, "as on the opposite wall", 15),
    Y1,
    s(50.2, "profile in the end view"),
    face="front",
    parent="body",
)
P.place("screw_washer", "end_screw", XB, s(66.22, "end view"), s(72.51, "end view"), face="right", parent="body")
P.place(
    "screw_pan",
    "under_screw",
    est(394, "just inside the socket panel, seen at its lower edge in SOCK", 6),
    s(66.22, "end view"),
    FOOT,
    face="bottom",
    parent="body",
)
for k, (y, z) in enumerate(
    (
        (15.21, 49.16),
        (106.17, 27.60),
        (76.17, 18.65),
        (22.21, 29.30),
        (63.22, 58.31),
        (80.22, 60.61),
        (99.22, 62.01),
        (33.21, 62.01),
        (124.72, 36.51),
        (7.71, 36.51),
    )
):
    P.place("screw_pan", f"socket_screw_{k}", XR, s(y, "end view"), s(z, "end view"), face="right", parent="socket_panel")

TX, YA, YB, YC, YD = (41.75, 59.73, 77.70, 95.68, 113.66), 21.02, 79.70, 92.69, 113.41


def deck(n, dx, sec):
    c = lambda x, y: (t(x + dx, "centre"), t(y, "centre"))
    id = lambda k: f"deck_{n}.{k}"
    for k, x in enumerate(TX):
        P.put(
            "key_function",
            id(f"function_{k+1}"),
            c(x, YA),
            sec,
            f"Function key {k+1}",
            label=str(k + 1),
            group_label="FUNCTION KEY",
        )
    for k, nm, x, lab, sub in (
        ("time", "TIME", TX[0], "TIME", None),
        ("memo", "MEMO", TX[1], "MEMO", "–PRESET"),
        ("title", "TITLE", TX[2], "TITLE", None),
        ("cont_single", "CONT/SINGLE", TX[3], "CONT/SINGLE", None),
    ):
        P.put("key_small", id(k), c(x, YB), sec, nm, label=lab, **(dict(sublabel=sub) if sub else {}))
    P.put("key_source", id("source"), c(TX[4], YB), sec, "SOURCE", label="SOURCE", sublabel="BACK")
    P.put("key_loop", id("flip"), c(TX[0], YC), sec, "FLIP", label="FLIP", sublabel="B TRIM")
    P.put("key_hot", id("a1"), c(TX[1], YC), sec, "A1", label="A1", group_label="HOT START/LOOPING")
    P.put("key_hot", id("a2"), c(TX[2], YC), sec, "A2", label="A2")
    P.put("key_loop", id("b"), c(TX[3], YC), sec, "B", label="B")
    P.put("key_loop", id("exit_reloop"), c(TX[4], YC), sec, "EXIT/RELOOP", label="EXIT/ RELOOP")
    for k, x in enumerate((145.12, 161.10, 177.08)):
        P.put(
            "key_small",
            id(f"effect_{k+1}"),
            c(x, YA),
            sec,
            f"EFFECT {k+1}",
            label=str(k + 1),
            group_label="EFFECT",
            **(dict(sublabel="BRAKE") if k == 0 else {}),
        )
        P.put("led_dot", id(f"effect_led_{k+1}"), c((138.13, 154.11, 170.09)[k], 13.03), sec, f"EFFECT {k+1} light")
    P.put(
        "key_half_left",
        id("search_back"),
        c(154.11, 38.25),
        sec,
        "FAST SEARCH back",
        cap_icon="search_back",
        label="–FAST SEARCH",
    )
    P.put("key_half_right", id("search_forward"), c(168.10, 38.25), sec, "FAST SEARCH forward", cap_icon="search_forward")
    P.put("key_half_left", id("bend_minus"), c(214.54, 38.25), sec, "PITCH BEND –", cap_icon="minus", label="PITCH BEND")
    P.put("key_half_right", id("bend_plus"), c(228.52, 38.25), sec, "PITCH BEND +", cap_icon="plus")
    P.put("key_back", id("back"), c(187.07, 38.25), sec, "BACK", label="BACK", cap_icon="back")
    P.put("key_playlist", id("play_list"), c(221.53, YA), sec, "PLAY LIST", label="PLAY LIST", cap_icon="eject")
    P.put("led_dot", id("play_list_led"), c(232.52, 28.27), sec, "PLAY LIST light")
    P.put(
        "led_dot",
        id("pitch_led"),
        (
            ph(205.1 + dx, "USED", "204.7 in USED, 205.5 in FLAT; the drawing has it 1.8 mm further left", 0.5),
            ph(102.3, "USED", "the drawing has it 3 mm lower", 0.4),
        ),
        sec,
        "PITCH/KEY light",
    )
    P.put("key_tap", id("tap"), c(197.06, 56.23), sec, "TAP", label="TAP", sublabel="SYNC")
    P.put("key_tap", id("jog_mode"), c(124.15, YD), sec, "JOG MODE", label="JOG MODE")
    P.put("key_range", id("range"), c(197.06, YD), sec, "RANGE", label="–RANGE")
    P.put("key_cue", id("cue"), c(61.97, YD), sec, "CUE", label="CUE", sublabel="STUTTER")
    P.put("key_play", id("play"), c(93.43, YD), sec, "PLAY/PAUSE", label="PLAY/PAUSE", cap_icon="play_pause")
    P.place("param_ring", id("parameters_ring"), t(197.06 + dx, "centre"), t(YA, "centre"), H, parent="front_panel")
    P.put(
        "param_knob",
        id("parameters"),
        c(197.06, YA),
        sec,
        "PARAMETERS, turn and press",
        label="PARAMETERS >>",
        z_base=round(float(H) + 1.0, 2),
        base_z=1.0,
    )
    jx, jy = t(161.10 + dx, "centre of all jog circles"), t(85.69, "centre of all jog circles")
    P.place("jog_body", id("jog_body"), jx, jy, H, parent="front_panel")
    P.place("jog_mat", id("jog_mat_1"), jx, jy, H + s(6.5, "side view"), parent=id("jog_body"))
    P.place("jog_mat", id("jog_mat_2"), jx, jy, H + s(7.1, "side view"), parent=id("jog_body"))
    P.place("jog_disc", id("jog_disc"), jx, jy, H + s(7.71, "side view"), parent=id("jog_body"))
    P.place("jog_knob", id("jog_knob"), jx, jy, H + s(8.51, "side view"), parent=id("jog_body"))
    P.control_of(
        [id(k) for k in ("jog_body", "jog_mat_1", "jog_mat_2", "jog_disc", "jog_knob")],
        id("jog"),
        (jx, jy),
        sec,
        "Jog wheel, touch disc",
        "jog_wheel",
        dia=71.0,
        h=14.5,
        src="TOP",
        tol=0.25,
    )
    P.put(
        "jog_lens",
        id("jog_light"),
        (ph(161.75 + dx, "FLAT", "middle of the lit field", 0.4), ph(LY, "FLAT", "arc round the jog centre", 0.4)),
        sec,
        "Jog light",
    )
    P.put("window", id("display"), c(77.70, 51.24), sec, "Display")
    P.place(
        "vfd", id("vfd"), t(77.70 + dx, "middle of the window", 2), t(51.24, "middle of the window", 2), H - 9.2, parent="body"
    )
    P.put(
        "fader_cap",
        id("pitch"),
        c(221.53, 85.69),
        sec,
        "Pitch fader",
        slot=dict(x=round(221.53 + dx, 2), y0=50.24, y1=121.15, w=3.19),
    )


deck("left", 0.0, "deck_left")
deck("right", DX, "deck_right")
XF = dict(face="right", face_x=XR)
for id, part, y, z, nm, lab in (
    ("line_out_1_l", "rca_white", 113.2, 34.6, "LINE OUT 1, left", "LINE OUT 1"),
    ("line_out_1_r", "rca_red", 113.2, 20.6, "LINE OUT 1, right", "LINE OUT 1"),
    ("line_out_2_l", "rca_white", 99.2, 34.6, "LINE OUT 2, left", "LINE OUT 2"),
    ("line_out_2_r", "rca_red", 99.2, 20.6, "LINE OUT 2, right", "LINE OUT 2"),
    ("drive", "mini_din", 80.22, 51.11, "DRIVE", "DRIVE"),
    ("usb", "usb_b", 63.22, 50.06, "USB B", "USB B"),
    ("x_control", "jack_35", 49.21, 51.11, "X-CONTROL", "X-CONTROL"),
    ("fader_1", "jack_35", 37.71, 51.11, "FADER 1", "FADER 1"),
    ("fader_2", "jack_35", 26.21, 51.11, "FADER 2", "FADER 2"),
    ("power", "power_rocker", 50.21, 26.6, "POWER ON/OFF", "POWER ON/OFF"),
    ("ac_in", "ac_inlet", 22.21, 20.1, "AC IN", "AC IN"),
):
    P.put(part, f"right.{id}", (s(y, "end view"), s(z, "end view")), "right", nm, label=lab, **XF)
P.place("power_frame", "right.power_frame", XR, s(50.21, "end view"), s(26.6, "end view"), face="right", parent="socket_panel")

# 5. PRINTING --------------------------------------------------------------------------------------------------------------
WHITE, INK = "#e4e4e4", "#17140f"
r2 = lambda L: [round(float(v), 2) for v in L]


def say(txt, x0, y0, x1, y1, src="USED", **k):
    P.text(txt, r2([x0, y0, x1, y1]), src, color=k.pop("color", WHITE), **k)


def mid(txt, x, y, w, h, src="USED", **k):
    say(txt, x - w / 2, y - h / 2, x + w / 2, y + h / 2, src, **k)


def lines(L, src, w=0.35, **k):
    xs, ys = [q for a in L for q in (a[0], a[2])], [q for a in L for q in (a[1], a[3])]
    P.print(
        "printed_lines",
        r2([min(xs) - w / 2, min(ys) - w / 2, max(xs) + w / 2, max(ys) + w / 2]),
        src,
        points=[r2(a) for a in L],
        line_mm=w,
        color=k.pop("color", WHITE),
        **k,
    )


def path(L, src, w=0.35, **k):
    P.print(
        "printed_path",
        r2(
            [
                min(p[0] for p in L) - w / 2,
                min(p[1] for p in L) - w / 2,
                max(p[0] for p in L) + w / 2,
                max(p[1] for p in L) + w / 2,
            ]
        ),
        src,
        points=[r2(p) for p in L],
        line_mm=w,
        color=k.pop("color", WHITE),
        **k,
    )


def icon(name, polys, src="USED", **k):
    F_ = [p for q in polys for p in q]
    P.print(
        "printed_icon",
        r2([min(p[0] for p in F_), min(p[1] for p in F_), max(p[0] for p in F_), max(p[1] for p in F_)]),
        src,
        icon=name,
        outlines=[[r2(p) for p in q] for q in polys],
        color=k.pop("color", WHITE),
        **k,
    )


def corner(cx, cy, r, a0):
    return [[cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))] for a in range(a0, a0 + 91, 15)]


def arrow_ent(x, y, src, dx=0):  # line to the right, then down with a small arrow head
    path([[x, y], [x + 2.5, y], [x + 2.5, y + 1.9]], src, 0.4)
    icon("arrow head down", [[[x + 1.75, y + 1.2], [x + 3.0, y + 1.2], [x + 2.5, y + 2.6]]], src)


def back_sign(x, y, src, s_=1.0, **k):  # arrow up with a foot to the right
    path([[x, y - 2.3 * s_], [x, y], [x + 2.6 * s_, y]], src, 0.4, **k)
    icon("arrow head up", [[[x - 0.1, y - 3.0 * s_], [x - 0.1, y - 1.2 * s_], [x + 0.9 * s_, y - 1.2 * s_]]], src, **k)


for n, dx in (("left", 0.0), ("right", DX)):
    e = dx - DX  # places read on the right deck
    K = lambda k: f"deck_{n}.{k}"
    # function key frame: closed round the five keys, open for the screw at its upper left corner
    lines(
        [
            [32.6 + dx, 9.6, 64.2 + dx, 9.6],
            [90.2 + dx, 9.6, 122.6 + dx, 9.6],
            [30.7 + dx, 13.6, 30.7 + dx, 19.6],
            [124.05 + dx, 11.0, 124.05 + dx, 19.6],
            [32.0 + dx, 20.9, 34.8 + dx, 20.9],
            [48.7 + dx, 20.9, 52.8 + dx, 20.9],
            [66.7 + dx, 20.9, 70.8 + dx, 20.9],
            [84.6 + dx, 20.9, 88.7 + dx, 20.9],
            [102.6 + dx, 20.9, 106.7 + dx, 20.9],
            [120.6 + dx, 20.9, 122.8 + dx, 20.9],
        ],
        "FLAT",
    )
    path(corner(122.75 + dx, 10.9, 1.3, 0), "FLAT")
    path(corner(122.75 + dx, 19.6, 1.3, 90), "FLAT")
    path(corner(32.0 + dx, 19.6, 1.3, 180), "FLAT")
    mid("FUNCTION KEY", 77.35 + dx, 9.65, 22.8, 2.3, "FLAT")
    for k, x in enumerate(TX):
        mid(str(k + 1), x + dx, 21.0, 1.7 if k else 1.0, 2.6, "USED2", color=INK, on=K(f"function_{k+1}"))
    # effect frame
    lines(
        [
            [348.2 + 1.3 + e, 9.75, 366.7 + e, 9.75],
            [380.9 + e, 9.75, 395.8 + e, 9.75],
            [348.2 + e, 11.0, 348.2 + e, 19.6],
            [397.1 + e, 11.0, 397.1 + e, 19.6],
            [349.5 + e, 20.9, 353.1 + e, 20.9],
            [362.6 + e, 20.9, 369.2 + e, 20.9],
            [378.7 + e, 20.9, 385.2 + e, 20.9],
            [394.6 + e, 20.9, 395.8 + e, 20.9],
        ],
        "USED",
    )
    for a in ((395.8, 11.05, 0), (395.8, 19.6, 90), (349.5, 19.6, 180), (349.5, 11.05, 270)):
        path(corner(a[0] + e, a[1], 1.3, a[2]), "USED")
    mid("EFFECT", 373.9 + e, 9.75, 11.7, 2.3)
    for k, x in enumerate((357.8, 373.9, 389.9)):
        mid(str(k + 1), x + e, 14.5, 1.6 if k else 1.0, 2.2)
    mid("BRAKE", 357.8 + e, 28.0, 8.8, 2.1)
    mid("–FAST SEARCH", 373.9 + e, 30.7, 23.0, 2.2)
    # knob: arc, words, signs
    kx = 409.79 + e
    P.print(
        "printed_arc",
        r2([kx - 11.3, 9.7, kx + 11.3, 23.4]),
        "USED",
        centre=r2([kx, 21.02]),
        r_outer=11.3,
        w_centre=0.35,
        w_ends=0.35,
        arcs=[dict(a0=-102, a1=102, w0=0.35, w1=0.35)],
        color=WHITE,
    )
    say("PARAMETERS >>", 399.7 + e, 3.0, 420.7 + e, 5.2)
    say("ENT.", 399.7 + e, 6.2, 405.2 + e, 8.4)
    arrow_ent(406.8 + e, 6.4, "USED")
    icon(
        "skip back",
        [
            [[394.4 + e, 24.4], [394.9 + e, 24.4], [394.9 + e, 27.2], [394.4 + e, 27.2]],
            [[397.6 + e, 24.4], [397.6 + e, 27.2], [394.95 + e, 25.8]],
            [[400.2 + e, 24.4], [400.2 + e, 27.2], [397.6 + e, 25.8]],
        ],
    )
    icon(
        "skip forward",
        [
            [[425.3 + e, 24.3], [425.8 + e, 24.3], [425.8 + e, 27.0], [425.3 + e, 27.0]],
            [[420.4 + e, 24.3], [420.4 + e, 27.0], [422.9 + e, 25.65]],
            [[422.9 + e, 24.3], [422.9 + e, 27.0], [425.25 + e, 25.65]],
        ],
    )
    mid("BACK", 399.95 + e, 32.2, 8.1, 2.1)
    mid("PLAY LIST", 434.8 + e, 13.05, 15.2, 2.2)
    mid("PITCH BEND", 434.6 + e, 30.5, 18.4, 2.1)
    path([[443.7 + e, 20.8], [445.75 + e, 20.8], [445.75 + e, 26.9]], "USED", 0.3)
    icon("up triangle", [[[373.9 + e, 46.5], [375.35 + e, 48.8], [372.45 + e, 48.8]]])
    icon("down triangle", [[[161.75 + dx, 127.8], [163.1 + dx, 125.5], [160.4 + dx, 125.5]]], "FLAT")
    mid("SYNC", 409.8 + e, 47.0, 8.2, 2.1)
    # pitch scale
    lines(
        [
            L
            for k in range(11)
            if k != 5
            for y in (55.9 + 6.0 * k,)
            for L in ([424.9 + e, y, 432.4 + e, y], [436.1 + e, y, 443.7 + e, y])
        ],
        "USED",
        0.45,
    )
    lines([[424.9 + e, 85.95, 432.4 + e, 85.95], [436.1 + e, 85.95, 443.7 + e, 85.95]], "USED", 1.15)
    lines([[444.8 + e, 55.9, 448.2 + e, 55.9]], "USED", 0.45, note="minus sign: slower")
    lines([[444.4 + e, 115.9, 447.9 + e, 115.9], [446.15 + e, 114.2, 446.15 + e, 117.6]], "USED", 0.5, note="plus sign: faster")
    mid("0%", 447.4 + e, 86.0, 4.5, 2.4)
    # small words right of the jog
    say("ENT.", 197.5 + dx, 84.6, 203.4 + dx, 86.8, "FLAT")
    arrow_ent(198.6 + dx, 88.4, "FLAT")
    P.print(
        "printed_dots",
        r2([195.0 + dx, 98.0, 196.4 + dx, 99.4]),
        "FLAT",
        points=[r2([195.7 + dx, 98.7])],
        dot_mm=1.35,
        color=WHITE,
    )
    say("PITCH", 197.2 + dx, 97.6, 206.0 + dx, 99.8, "FLAT")
    say("/KEY", 195.4 + dx, 101.0, 203.0 + dx, 103.2, "FLAT")
    mid("–RANGE", 409.5 + e, 122.9, 12.5, 2.2)
    mid("JOG MODE", 124.6 + dx, 122.8, 16.0, 2.2, "FLAT")
    # row TIME to SOURCE; a dot = second use when held; the underlined dot = other second use
    for word, xd, x0, x1 in (
        ("TIME", 37.55, 39.3, 46.5),
        ("MEMO", 54.8, 56.2, 65.2),
        ("TITLE", 73.2, 74.6, 83.0),
        ("CONT/SINGLE", 86.85, 88.4, 105.4),
        ("SOURCE", 107.4, 108.8, 120.6),
    ):
        say(word, x0 + dx, 72.0, x1 + dx, 74.2, "FLAT")
        P.print(
            "printed_dots",
            r2([xd - 0.68 + dx, 72.4, xd + 0.68 + dx, 73.8]),
            "FLAT",
            points=[r2([xd + dx, 73.0])],
            dot_mm=1.35,
            color=WHITE,
        )
        if word in ("TIME", "CONT/SINGLE"):
            lines([[xd - 0.7 + dx, 74.0, xd + 0.7 + dx, 74.0]], "USED2", 0.3)
    mid("–PRESET", 59.8 + dx, 85.9, 12.0, 2.2, "FLAT")
    back_sign(120.95 + dx, 82.9, "FLAT")
    mid("BACK", 121.0 + dx, 85.3, 7.9, 2.2, "FLAT")
    # hot start frame
    lines(
        [
            [32.6 + dx, 92.6, 35.2 + dx, 92.6],
            [48.8 + dx, 92.6, 53.0 + dx, 92.6],
            [66.9 + dx, 92.6, 70.8 + dx, 92.6],
            [84.8 + dx, 92.6, 88.8 + dx, 92.6],
            [102.8 + dx, 92.6, 106.8 + dx, 92.6],
            [120.5 + dx, 92.6, 122.8 + dx, 92.6],
            [31.2 + dx, 93.9, 31.2 + dx, 101.4],
            [124.1 + dx, 93.9, 124.1 + dx, 101.4],
            [32.6 + dx, 102.7, 60.7 + dx, 102.7],
            [95.0 + dx, 102.7, 122.8 + dx, 102.7],
        ],
        "FLAT",
    )
    for a in ((122.8, 93.9, 0), (122.8, 101.4, 90), (32.5, 101.4, 180), (32.5, 93.9, 270)):
        path(corner(a[0] + dx, a[1], 1.3, a[2]), "FLAT")
    mid("HOT START/LOOPING", 77.9 + dx, 102.6, 31.9, 2.3, "FLAT")
    mid("B TRIM", 41.9 + dx, 99.0, 9.0, 2.1, "USED2")
    mid("STUTTER", 62.0 + dx, 124.0, 13.8, 2.2, "FLAT")
    mid("PLAY/PAUSE", 93.7 + dx, 124.0, 18.8, 2.2, "FLAT")
    # printing on the keys
    mid("FLIP", 41.75 + dx, 92.7, 5.6, 2.1, "USED2", on=K("flip"))
    for k, x in (("a1", 59.73), ("a2", 77.70)):
        mid(k.upper(), x - 0.3 + dx, 92.3, 3.0, 1.9, "USED2", color=INK, on=K(k))
        path(
            [[x - 0.6 + dx, 90.4], [x - 2.6 + dx, 90.4]]
            + [
                [x - 2.6 - 2.3 * math.sin(math.radians(a)) + dx, 92.7 - 2.3 * math.cos(math.radians(a))]
                for a in range(15, 180, 15)
            ]
            + [[x - 2.6 + dx, 95.0], [x + 3.0 + dx, 95.0]],
            "USED2",
            0.35,
            color=INK,
            on=K(k),
        )
        icon(
            "arrow head right", [[[x + 1.6 + dx, 94.3], [x + 3.4 + dx, 95.2], [x + 1.6 + dx, 95.2]]], "USED2", color=INK, on=K(k)
        )
    x = 95.68
    mid("B", x + 0.2 + dx, 92.7, 1.7, 1.9, "USED2", on=K("b"))
    path(
        [[x - 3.4 + dx, 90.4], [x + 2.4 + dx, 90.4]]
        + [[x + 2.4 + 2.3 * math.sin(math.radians(a)) + dx, 92.7 - 2.3 * math.cos(math.radians(a))] for a in range(15, 180, 15)]
        + [[x + 1.8 + dx, 95.0]],
        "USED2",
        0.35,
        on=K("b"),
    )
    icon("arrow head left", [[[x - 2.2 + dx, 90.2], [x - 4.0 + dx, 90.2], [x - 2.2 + dx, 91.2]]], "USED2", on=K("b"))
    mid("EXIT/", 113.66 + dx, 91.3, 5.4, 1.9, "FLAT", on=K("exit_reloop"))
    mid("RELOOP", 113.66 + dx, 93.9, 9.0, 1.9, "FLAT", on=K("exit_reloop"))
    bx = 154.11 + dx
    icon(
        "search back",
        [[[bx - 2.7, 38.25], [bx, 36.9], [bx, 39.6]], [[bx, 38.25], [bx + 2.7, 36.9], [bx + 2.7, 39.6]]],
        on=K("search_back"),
    )
    bx = 168.10 + dx
    icon(
        "search forward",
        [[[bx, 38.25], [bx - 2.7, 36.9], [bx - 2.7, 39.6]], [[bx + 2.7, 38.25], [bx, 36.9], [bx, 39.6]]],
        on=K("search_forward"),
    )
    lines([[212.3 + dx, 38.25, 216.8 + dx, 38.25]], "USED", 1.1, on=K("bend_minus"))
    lines([[226.3 + dx, 38.25, 230.7 + dx, 38.25], [228.5 + dx, 36.0, 228.5 + dx, 40.5]], "USED", 1.1, on=K("bend_plus"))
    back_sign(186.0 + dx, 39.8, "USED", 1.1, color=INK, on=K("back"))
    icon(
        "eject",
        [
            [[221.5 + dx, 18.6], [223.7 + dx, 21.6], [219.3 + dx, 21.6]],
            [[219.3 + dx, 22.2], [223.7 + dx, 22.2], [223.7 + dx, 23.0], [219.3 + dx, 23.0]],
        ],
        color=INK,
        on=K("play_list"),
    )
    mid("TAP", 197.06 + dx, 56.23, 8.0, 3.0, color=INK, on=K("tap"))
    mid("CUE", 62.0 + dx, 113.4, 11.8, 4.4, "FLAT", color=INK, on=K("cue"))
    px = 93.5 + dx
    icon(
        "play pause",
        [
            [[px - 5.2, 111.5], [px - 0.2, 113.4], [px - 5.2, 115.3]],
            [[px + 0.6, 111.5], [px + 2.0, 111.5], [px + 2.0, 115.3], [px + 0.6, 115.3]],
            [[px + 3.3, 111.5], [px + 4.7, 111.5], [px + 4.7, 115.3], [px + 3.3, 115.3]],
        ],
        "FLAT",
        color=INK,
        on=K("play"),
        text=">/II",
    )
say("USB MIDI/AUDIO INTERFACE&CONTROLLER", 208.7, 128.1, 273.4, 130.2, "FLAT")
# what the displays show on the maker's picture (an example, not a print)
VF, NOTE = "#dff4ff", "lit example as on the maker's picture; the display is dark purple when off"
for n, L in (
    (
        "left",
        (
            ("56", 48.4, 36.3, 55.7, 43.9),
            ("T.REMAIN", 57.8, 36.0, 70.6, 38.4),
            ("CONT.", 87.4, 36.0, 95.0, 38.4),
            ("BPM", 110.4, 36.0, 116.1, 38.4),
            ("44. 06. 24.", 58.2, 39.2, 94.6, 43.5),
            ("125.0", 101.8, 39.2, 116.0, 43.5),
            ("HOUSE Music", 52.6, 51.0, 101.5, 56.3),
            ("Growing", 52.6, 57.0, 83.4, 62.2),
        ),
    ),
    (
        "right",
        (
            ("74", 261.0, 36.0, 268.0, 43.3),
            ("ELAPSED", 284.2, 36.0, 295.8, 38.1),
            ("SINGLE", 308.0, 36.0, 317.4, 38.1),
            ("05. 20. 03.", 269.4, 38.9, 305.9, 43.3),
            ("– 420", 308.2, 38.9, 327.5, 43.3),
            ("2-Travelers", 264.4, 50.8, 313.2, 56.0),
            ("The B Side", 264.4, 56.8, 308.6, 62.0),
        ),
    ),
):
    for w, *b in L:
        say(w, *b, "FLAT", color=VF, on=f"deck_{n}.display", level=0.2, note=NOTE)
    c0 = {"left": (111.9, 56.7), "right": (322.4, 56.4)}[n]
    for r in (4.1, 1.9):
        P.print(
            "printed_arc",
            r2([c0[0] - r, c0[1] - r, c0[0] + r, c0[1] + r]),
            "FLAT",
            centre=list(c0),
            r_outer=r,
            w_centre=0.45,
            w_ends=0.45,
            arcs=[dict(a0=0, a1=359.9, w0=0.45, w1=0.45)],
            color=VF,
            on=f"deck_{n}.display",
            level=0.2,
            note=NOTE,
        )
# blank zones: maker and partner marks
P.brand([3.2, 45.4, 12.7, 87.8], "FLAT", "maker name, left column, reads upward")
P.brand([17.2, 7.3, 25.6, 123.7], "FLAT", "model name, left column, reads upward; its letter C is red")
P.brand([469.6, 45.7, 478.6, 87.8], "USED", "maker name, right column, reads downward")
P.brand([457.0, 7.8, 464.4, 124.2], "USED", "model name, right column, reads downward; its letter C is red")
P.brand([125.9, 31.8, 142.0, 46.8], "FLAT", "round maker emblem, left deck")
P.brand([336.4, 32.8, 357.4, 43.8], "USED", "MIDI logo in a white frame, right deck")
P.brand([149, 31, 279, 58], "HERO", "maker name in large letters, upside down when the unit stands in a rack", face="rear")
P.brand([25, 7, 104, 51], "HERO", "grey label with a stamp", face="rear")


class EndWall(kit.Plane):
    """an upright wall that looks to the right: u runs from the player's side to the rear, v down"""

    def __init__(s, x, y, z, size, what):
        s.x, s.y, s.z, s.size, s.what, s.lean = float(x), float(y), float(z), size, what, 0.0

    def spot(s, u, v, h=0.0):
        return s.x + h, s.y - u, s.z - v

    def uv(s, y, z, h=0.0):
        return s.y - y, s.z - z

    def frame(s):
        return dict(
            what=s.what,
            origin_mm=r2([s.x, s.y, s.z]),
            u_axis=[0, -1, 0],
            v_axis=[0, 0, -1],
            normal=[1, 0, 0],
            tilt_deg=90,
            size_uv_mm=r2(s.size),
        )


for nm, x, z, size, what in (
    ("socket_wall", XR, 66.01, (132.43, 61.6), "the socket panel, set back 54 mm from the right end of the upper case"),
    ("end_wall", XB, 89.5, (132.43, 23.2), "right end of the upper case"),
):
    P.planes[nm] = EndWall(x, 132.43, z, size, what)
    P.leans[nm] = dict(P.planes[nm].frame(), c="photo", src="USED", tol=1.5)


def wall(kind, rect, src, on="socket_wall", **k):
    q, r = P.planes[on], r2(rect)
    uv = r2([*q.uv(max(r[0], r[2]), max(r[1], r[3])), *q.uv(min(r[0], r[2]), min(r[1], r[3]))])
    for key in ("points", "outline"):
        if k.get(key):
            k[key + "_uv"] = [r2(q.uv(*p)) if len(p) == 2 else r2([*q.uv(*p[:2]), *q.uv(*p[2:])]) for p in k[key]]
    if k.get("outlines"):
        k["outlines_uv"] = [[r2(q.uv(*p)) for p in o] for o in k["outlines"]]
    if kind == "printed_text":
        P.text(k.pop("text"), r, src, face="right", on=on, uv=uv, color=k.pop("color", WHITE), **k)
    else:
        P.print(kind, r, src, face="right", on=on, uv=uv, color=k.pop("color", WHITE), **k)


W_ = lambda txt, yl, yr, z0, z1, src="SOCK", **k: wall("printed_text", [yr, z0, yl, z1], src, text=txt, **k)
W_("X-CONTROL", 56.8, 42.3, 55.7, 57.5)
W_("FADER 1", 43.0, 33.0, 44.0, 45.8)
W_("FADER 2", 31.6, 21.4, 44.0, 45.8)
W_("DRIVE", 84.2, 76.6, 41.3, 43.3)
W_("USB B", 67.3, 59.4, 41.3, 43.3)
W_("(For use with", 87.4, 72.4, 38.2, 40.2)
W_("DENON", 87.4, 78.8, 35.3, 37.1)
W_("DN-D4000/4500,", 87.4, 69.4, 32.2, 34.0)
W_("BU4500 only)", 87.4, 72.2, 29.1, 31.1)
W_("L", 92.5, 91.2, 33.8, 35.6)
W_("R", 92.7, 91.1, 19.8, 21.6)
W_("LINE OUT 1", 120.0, 107.8, 11.7, 13.5)
W_("LINE OUT 2", 105.9, 93.4, 11.7, 13.5)
W_("POWER", 55.0, 45.7, 9.7, 11.5)
W_("ON/OFF", 55.4, 45.2, 6.5, 8.3)
W_("AC IN", 25.6, 18.9, 11.0, 12.9)
wall("printed_box", [93.06, 45.9, 114.0, 55.7], "SOCK", corner_r=0.2)
wall("printed_box", [93.5, 51.3, 113.5, 55.2], "SOCK", corner_r=0.1, color="#101012")
W_("CAUTION", 112.0, 95.6, 51.6, 54.8)
W_("RISK OF ELECTRIC SHOCK", 113.4, 94.6, 49.1, 50.5, color="#4a4a4a")
W_("DO NOT OPEN", 109.4, 98.4, 47.3, 48.7, color="#4a4a4a")
for z in (54.75, 43.7):
    wall(
        "printed_icon",
        [116.6, z, 127.5, z + 9.5],
        "SIDE",
        icon="warning triangle",
        outlines=[[[127.5, z], [116.6, z], [122.06, z + 9.5]]],
    )
wall(
    "printed_icon",
    [120.8, 55.4, 124.3, 62.8],
    "SIDE",
    icon="lightning arrow",
    color="#101012",
    outlines=[
        [
            [122.6, 62.8],
            [121.5, 62.8],
            [122.8, 59.4],
            [120.6, 60.3],
            [121.7, 57.0],
            [121.1, 57.2],
            [122.1, 55.4],
            [122.6, 57.3],
            [122.1, 57.1],
            [121.8, 59.0],
            [124.4, 57.6],
        ]
    ],
)
wall(
    "printed_icon",
    [121.4, 44.4, 122.8, 51.9],
    "SIDE",
    icon="exclamation mark",
    color="#101012",
    outlines=[
        [[122.7, 51.9], [121.4, 51.9], [121.6, 46.2], [122.5, 46.2]],
        [[122.7, 45.8], [121.4, 45.8], [121.4, 44.5], [122.7, 44.5]],
    ],
)
wall(
    "printed_dots",
    [6.8, 25.7, 125.6, 27.5],
    "SOCK",
    points=[[7.71, 26.6], [124.72, 26.6]],
    dot_mm=1.7,
    color="#cfcfcb",
    note="two small holes: bare metal shows",
)
wall(
    "printed_dots",
    [6.6, 70.4, 125.8, 86.4],
    "END",
    on="end_wall",
    points=[[y, z] for y in (7.71, 124.72) for z in (71.51, 75.9, 81.51, 85.6)],
    dot_mm=2.2,
    color="#060607",
    note="dimples in the sheet: two drawn, four seen on each side",
)

# 6. PROOF AND WORDS -------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json", note="straight picture of a lit unit")
P.gaps = [
    "Looked for pictures on the maker's site and archive, inMusic downloads, Long & McQuade, 8th Street, Audiofanzine, Marktplaats, SlashGear, instrumentalparts.com, Thomann, eBay, Reverb, Guitar Center, zZounds, DV247, Full Compass: 24 pictures opened, the listings on eBay, Reverb and others turn our tool away.",
    "left: no straight picture of the left end; it shows only at the edge of the three-quarter picture (plain wall, one screw near the upper long wall).",
    "bottom: no picture from below. Foot height, foot width and their y come from the end drawing; x of the right feet from one photo, of the left feet by mirroring. A second screw under the case (y 75.7) is in the drawing, its x is unknown, so it is left out.",
    "front wall (the long wall toward the player): no picture; its five screws are drawn in profile only, x taken from the opposite wall.",
    "rear wall: seen on two angled pictures only, no straight one.",
    "inside: only the bare panel, the main board and the display tube as spare parts; the unit has not been seen open.",
    "The jog disc is 73.4 mm wide in the end drawing, 69.9 mm in the front drawing, 71 mm in the specification and 70.3 to 70.8 mm on two photos: 71 is used.",
    "The front drawing of the manual shows an earlier print. All printing here is read from photos; control places agree with the drawing except the PITCH/KEY light.",
    "The foot height is labelled 5 mm in the dimension drawing but drawn as 3.3 mm, which agrees with 88.2 mm case depth and 106 mm greatest depth: 3.3 is used.",
    "The pitch fader is 60 mm in the specification and 45 mm elsewhere in the same manual; the slot is 70.9 mm long and the scale 60 mm: 60 is used.",
    "The end drawing of the manual differs from the finished unit in three heights: PARAMETERS knob 8.9 drawn, 11.7 on photos; pitch cap 10.5 drawn, 9.4 on the photo; keys 3.0 drawn, 2.7 on the photo. The photos are used.",
    "top: the studio's top face is the front panel; its pictures are filed under front.",
    "The PLAY LIST key and the effect lights change colour by function; see the light notes of each piece.",
]
P.brief = dict(
    summary="19 inch rack controller, three units high: black steel panel with two equal decks, each with a VFD display, a small clear jog, soft white and grey rubber keys and a 60 mm pitch fader; the sockets hide in a recess at the right end.",
    start_from="No measured sibling. The lower box and recess are new; keys are simple rounded rubber blocks.",
    new_shapes=[
        "Clear jog disc over a mat with a black metal cone knob.",
        "Curved blue lens that follows the jog.",
        "Pitch cap with hollow long sides.",
        "Stepped case with a socket panel set back 54 mm.",
    ],
)
P.play = [
    "PLAY/PAUSE, CUE: transport.",
    "Jog: scratch, bend or search, as chosen with JOG MODE.",
    "A1, A2, B, EXIT/RELOOP, FLIP: hot starts and loops.",
    "EFFECT 1 to 3 with the PARAMETERS knob.",
    "PLAY LIST opens the track list, PARAMETERS turns through it and loads.",
    "Pitch fader with RANGE, PITCH BEND keys, TAP and SYNC.",
    "Function keys 1 to 5: free for the software.",
]
for k, f in (("HERO", "hero"), ("USED", "used"), ("END", "end"), ("USED2", "used2"), ("SOCK", "sock")):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
