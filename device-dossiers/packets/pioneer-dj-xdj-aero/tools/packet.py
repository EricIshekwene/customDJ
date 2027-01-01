"""Pioneer XDJ-AERO packet.  Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Plan: the line drawing in the maker's manual (page 14). Heights and rear: the rear drawing on page 10 of the same manual, which is exactly 623 x 65 mm.
Finish, words and knobs: the maker's straight photo, laid onto that drawing deck by deck (it is three shots put together)."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from quick import borrow, sockets, paint, see, ink, rings, Photo

ID = "pioneer-dj-xdj-aero"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
f2 = lambda v: round(float(v), 2)

# ==== 1. SOURCES
M = "manual/53383bc3-eb64-4482-aa1c-c0b4925473af.pdf"
P.source("M14", M, page=14, title="XDJ-AERO operating instructions p.14: line drawing from above", tag="drw", tol=0.2)
P.source(
    "M10",
    M,
    page=10,
    title="XDJ-AERO operating instructions p.10: line drawing of the rear and the front left",
    tag="drw",
    tol=0.2,
)
P.source("M20", M, page=20, title="XDJ-AERO operating instructions p.20: line drawing of the mixer", tag="drw", tol=0.2)
P.source("M37", M, page=37, title="XDJ-AERO operating instructions p.37: specifications")
P.source("SM", "service/xdj-aero.pdf", title="XDJ-AERO service manual: exploded views and parts list", kind="manual")
P.source("HW", "manual/XDJ-AERO_Hardware_Diagram_en.pdf", title="XDJ-AERO hardware diagram for rekordbox dj")
for k, n, t in (
    ("TOP", 1, "straight from above, 8.2 px per mm"),
    ("RIGHT", 2, "from the front right above, lit"),
    ("REAR", 3, "straight from the rear, 9.2 px per mm"),
    ("FRONT", 4, "straight from the front, 7.9 px per mm"),
    ("ANGLE5", 5, "from the front"),
    ("LEFT", 6, "from the left above, lit"),
):
    P.source(k, f"photo/pioneerdj_xdj-aero_{n}.png", title="Maker photo of the black XDJ-AERO, " + t, tag="photo", tol=0.4)
for n, t in (
    (1, "right deck"),
    (2, "front left with the headphone sockets"),
    (3, "display"),
    (4, "tempo slider and channel fader"),
    (5, "rear, right part"),
    (6, "SAMPLE LAUNCH and JOG DRUM"),
    (7, "rear, left part"),
    (8, "crossfader"),
    (9, "front"),
    (10, "rear left corner"),
    (11, "rear"),
    (12, "left deck"),
    (13, "mixer knobs"),
    (14, "USB lid, USB STOP, MASTER REC"),
    (15, "source keys"),
    (16, "whole unit"),
    (17, "left display and effect keys"),
    (18, "mixer"),
):
    P.source(f"R{n}", f"photo/djworx_aero_{n}.jpg", title=f"Real black unit at the 2012 launch: {t}", tag="photo", tol=0.8)
Y = "photo/yimg_i-img"
for k, f, t in (
    ("W_BOTTOM", "1080x471-17949451517628qu1wxe120506.jpg", "underside with screws and feet"),
    ("W_RREAR", "1080x475-17949451518824xsr7fx98205.jpg", "rear right corner"),
    ("W_ALL", "1080x480-179494515169089vyjfk56914.jpg", "from the front"),
    ("W_LEFT", "1080x509-17949452813134d5va7435406.jpg", "left end"),
    ("W_REAR", "1080x554-17949451518848tpypth1615.jpg", "rear right"),
    ("W_RIGHT", "1080x617-17949452812862vxuzlp99033.jpg", "right end"),
    ("W_DISPLAY", "1080x659-17949451518988zypngm549.jpg", "left display"),
    ("W_DECKL", "1080x810-1794945244077501bsza128611.jpg", "left deck"),
    ("W_DECKR", "1080x810-17949452441050awku3a2633.jpg", "right deck"),
    ("W_MIX", "1080x810-17949452441124xrsx6t2160.jpg", "mixer"),
):
    P.source(k, Y + f, title="Real white unit: " + t, tag="photo", tol=1.0)
for k, f, t in (
    ("K_TALL", "knob-s-1__66591.1556868470.jpg", "knob without a line"),
    ("K_LINE", "rotary-knob-l-black-5__64765.1556868472.jpg", "knob with a white line"),
    ("K_FOOT", "foot-rubber-11__68547.1556868808.jpg", "rubber foot"),
    ("K_TAPE", "ds-tape-jog-3__72540.1556868592.jpg", "tape under the jog plate"),
):
    P.source(k, "photo/bigcommerce_" + f, title="Spare part: " + t, tag="photo", tol=1)
T, Q = P.drawing("work/top.json", "M14"), P.drawing("work/rear.json", "M10")
OUT = json.load(open(f"{P.raw}/work/outline.json"))
borrow(
    P,
    "pioneer-dj-ddj-rzx",
    "DDJ-RZX",
    ["rca", "jack_635", "gnd_post", "usb_b", "kensington", "screw_rear", "jack_35", "fader_cap"],
    "RZX",
)
ph, es = (lambda v, src="TOP", how="read on the photo", tol=0.4: photo(v, src, how, tol)), est
dr = lambda v, src="M10", how="read on the rear drawing", tol=0.3: drw(v, src, how, tol)
DX = 366.08

# ==== 2. WHAT IT IS
W, D, H = pub(623, "M37"), pub(289.5, "M37"), dr(45.8, "M10", "top face above the desk on the rear drawing")
P.identity = dict(
    brand="Pioneer",
    model="XDJ-AERO",
    maker="Pioneer Corporation",
    category="all-in-one system",
    decks=2,
    mixer_channels=2,
    year_released=pub(2012, "M37", "shown on 9 August 2012"),
    status="discontinued",
    naming='Show as "in the style of a compact two-deck all-in-one system"; never as the maker\'s product.',
    colours=["black", "white"],
)
P.body(
    W,
    D,
    H,
    dr(3.2, "M10", "feet", 0.3),
    corner_r=dr(22, "M14", "front corners", 1.5),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(65, "M37"), weight_kg=pub(3.7, "M37")),
    feet=dict(count=6, dia_mm=None, centres_mm=None),
    engine=dict(
        body_color="#19191b",
        face_color="#1b1b1d",
        top_color="#1b1b1d",
        legend_color="#efefef",
        top_roughness=0.55,
        top_metalness=0.15,
    ),
)
P.materials = [
    dict(part="top plate", material="plastic (est)", finish="fine matt black, slight sparkle", color="#1b1b1d", src="TOP"),
    dict(part="mixer plate", material="aluminium (est)", finish="brushed black", color="#1a1a1c", src="TOP"),
    dict(part="edge", material="clear acrylic", finish="clear plate over silver grey", color="#a9a9ac", src="LEFT"),
    dict(part="lower case", material="ABS (est)", finish="fine matt texture", color="#19191b", src="REAR"),
]
P.specs = dict(
    power="AC adapter, DC 12 V",
    weight_kg=3.7,
    media="USB storage, computer, wireless LAN",
    outputs="RCA, TRS, headphones 6.35 mm and 3.5 mm",
)
P.io = [
    dict(panel="rear", what="DC IN", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MASTER OUT 2 RCA", count=2),
    dict(panel="rear", what="MASTER OUT 1 TRS", count=2),
    dict(panel="rear", what="PHONO/LINE RCA", count=4),
    dict(panel="rear", what="SIGNAL GND", count=1),
    dict(panel="rear", what="MIC 6.35 mm", count=1),
    dict(panel="front", what="PHONES 6.35 mm and 3.5 mm", count=2),
    dict(panel="top", what="USB type A under a lid", count=1),
]
P.check("height of the rear drawing when its width is 623", 65.02, 65, "M37", 0.3)
P.check("depth of the top drawing when its width is 623", 289.53, 289.5, "M37", 0.3)
P.check("distance of the two decks, photo laid on the drawing", 366.1, DX, "M14", 0.3)
WHT, GRY, BLUE, AMB, RED, GREEN, CRM = "#f0f0f0", "#c9c9cb", "#1fa9ff", "#ffc21f", "#ff3b30", "#b9e84a", "#fff2dc"
Hf = float(H)

# ==== 3. CASE
TRIM = [q for q in OUT["trim"] if not (237 < q[0] < 246 and q[1] < 11.0)]
PLATE = OUT["plate"]
rel = lambda pts, cx=311.5, cy=144.75: [[f2(x - cx), f2(y - cy)] for x, y in pts]
bx = [q[0] for q in PLATE]
by = [q[1] for q in PLATE]
SIDE = [
    (26, 3.2),
    (22, 3.4),
    (17, 4.8),
    (13, 7.5),
    (10, 10),
    (8.6, 12),
    (7.6, 17.5),
    (6.5, 24),
    (5.6, 30),
    (5.0, 37.0),
]  # from the rear drawing; the outline of the front wall on the photo RIGHT fits the same curve within 0.5 mm
LOW = [[round((311.5 - i) / 311.5, 5), round((144.75 - i) / 144.75, 5), f2(z - 3.2)] for i, z in SIDE]
RYW = 21.0  # rear panel, y of its face
rrect = lambda w, h, r, n=5: [
    [f2(cx + r * math.cos(math.radians(a + 90 * k / n))), f2(cz + r * math.sin(math.radians(a + 90 * k / n)))]
    for cx, cz, a in ((w / 2 - r, h - r, 0), (-w / 2 + r, h - r, 90), (-w / 2 + r, r, 180), (w / 2 - r, r, 270))
    for k in range(n + 1)
]
P.part(
    "lower_case",
    "Lower case",
    "chassis",
    dict(
        w=dr(613.0, "M10", "upper edge"),
        d=es(279.5, "inside the clear edge all round", 2),
        h=dr(33.8, "M10", "z 3.2 to the clear edge"),
    ),
    look=dict(type="chassis"),
    dims=dict(wall=es(2.5, "usual wall", 0.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rel(TRIM), levels=LOW),
            dict(pts=rrect(449.7, 30.7, 5.0), d=2 * (RYW - 4), at=[-0.3, -144.75 + 4, 0.25], cut=True),
            dict(pts=rrect(48.4, 23.0, 5.5), d=12, at=[-221.1, 140.2, 6.5], cut=True),
        ],
        base="z 3.2",
        c="drw",
        src="M10",
        tol=1.0,
    ),
    material="ABS (est)",
    colour="#19191b",
    finish="fine matt texture",
    refs=[
        ("M10", "rear outline"),
        ("REAR", "texture"),
        ("FRONT", "front with the sunk socket field"),
        ("W_LEFT", "left end"),
        ("W_RIGHT", "right end"),
        ("W_BOTTOM", "underside"),
    ],
    detail=[
        "Long window in the rear wall for the socket panel, rounded corners.",
        "Sunk field with the two headphone sockets at the front left.",
        "The sides bow outward: both ends are slightly curved seen from above.",
    ],
    build=[
        "Outline from above, made smaller toward the underside along the side outline.",
        "Cut the rear window and the front field.",
    ],
)
P.part(
    "edge_plate",
    "Clear edge plate",
    "panel",
    dict(w=W, d=D, h=dr(4.6, "M10", "z 37.2 to 41.8")),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rel(TRIM), inset=[[0.6, 0], [0, 0.4], [0, 0.7], [1.1, 4.0]], colour="#1a1a1c"),
            dict(xy=rel(TRIM), inset=[[1.1, 4.0], [1.3, 4.6]], colour="#a9a9ac"),
        ],
        base="z 37.2",
        c="drw",
        src="M10",
        tol=0.4,
    ),
    material="clear acrylic, silver grey behind",
    colour="#a9a9ac",
    finish="gloss",
    refs=[
        ("M14", "outline"),
        ("M10", "from the rear"),
        ("LEFT", "wide part with the four signal lamps"),
        ("W_LEFT", "edge"),
        ("REAR", "light in the edge"),
    ],
    detail=["Wider at the rear left, where it carries the four wireless lamps and the maker logo."],
    build=["Outline pulled up 4.6 mm, its side leans inward.", "Grey upper face, dark side."],
)
P.part(
    "top_cover",
    "Top cover",
    "chassis",
    dict(
        w=drw(f2(max(bx) - min(bx)), "M14", "inner outline", 0.3),
        d=drw(f2(max(by) - min(by)), "M14", "inner outline", 0.3),
        h=dr(4.0, "M10", "z 41.8 to 45.8"),
    ),
    look=dict(type="chassis"),
    dims=dict(wall=es(2.5, "usual wall", 0.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rel(PLATE, (max(bx) + min(bx)) / 2, (max(by) + min(by)) / 2), inset=[[0, 0], [0.5, 3.3], [0.8, 3.9]], h=4)
        ]
        + [
            dict(cyl=[17, 9], at=[f2(x - (max(bx) + min(bx)) / 2), f2(y - (max(by) + min(by)) / 2), 1.0], cut=True)
            for x, y in ((38.31, 129.03), (404.4, 129.03), (191.53, 71.91), (557.6, 71.91))
        ]
        + [
            dict(box=[3.0, 65.5, 12], at=[f2(x - (max(bx) + min(bx)) / 2), f2(194.55 - (max(by) + min(by)) / 2), 0], cut=True)
            for x in (218.47, 584.55)
        ]
        + [
            dict(box=[w, d, 12], at=[f2(x - (max(bx) + min(bx)) / 2), f2(y - (max(by) + min(by)) / 2), 0], cut=True)
            for x, y, w, d in ((285.0, 202.51, 3.4, 53.3), (338.0, 202.51, 3.4, 53.3), (311.22, 262.58, 53.3, 3.4))
        ],
        base="z 41.8",
        c="drw",
        src="M14",
        tol=0.3,
    ),
    material="plastic (est)",
    colour="#1b1b1d",
    finish="fine matt black, slight sparkle",
    refs=[("M14", "outline"), ("TOP", "finish"), ("LEFT", "edge")],
    build=[
        "Outline pulled up, small rounding at its upper edge.",
        "Round wells for the sunk dials, slots for the tempo sliders.",
    ],
)
P.part(
    "mixer_plate",
    "Mixer plate",
    "panel",
    dict(w=T["F1"].w, d=T["F1"].h, h=es(1.0, "thin plate level with the decks", 0.4)),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[151.4, 266.2, 0.98], r=0.6)]
        + [dict(box=[3.0, 52.9, 9], at=[x - 311.5, 202.51 - 150.5, -4], cut=True) for x in (285.0, 338.0)]
        + [dict(box=[52.9, 3.0, 9], at=[-0.28, 262.58 - 150.5, -4], cut=True)],
        base="1 mm under the top face",
        c="drw",
        src="M14",
        tol=0.3,
    ),
    material="aluminium (est)",
    colour="#1a1a1c",
    finish="brushed black, hairlines from left to right",
    refs=[("M14", "plan"), ("TOP", "hairlines"), ("R13", "real unit")],
    build=["Flat plate with three slots."],
)
P.part(
    "rear_panel",
    "Socket panel",
    "panel",
    dict(w=dr(449.5, "M10", "outline"), hgt=dr(30.4, "M10", "outline"), d=es(1.5, "plate", 0.7)),
    look=dict(type="panel"),
    profile=dict(
        kind="solids", solids=[dict(pts=rrect(449.5, 30.4, 4.8), d=1.5)], base="lower edge", c="drw", src="M10", tol=0.3
    ),
    material="ABS (est)",
    colour="#1c1c1e",
    finish="fine matt texture",
    refs=[("M10", "outline"), ("REAR", "finish"), ("R5", "real unit")],
    build=["Flat plate with rounded corners."],
)
P.part(
    "cord_hook",
    "Cord hook",
    "other",
    dict(w=dr(17.6, "M10", "foot"), hgt=dr(20.9, "M10", "height"), d=es(9, "stands out to the case edge", 2)),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[-8.8, 0], [8.8, 0], [8.8, 10.9], [5.4, 19.6], [4.3, 20.9], [-4.3, 20.9], [-5.4, 19.6], [-8.8, 10.9]],
                d=9,
                round=0.6,
            )
        ],
        base="lower edge",
        c="drw",
        src="M10",
        tol=0.4,
    ),
    material="plastic",
    colour="#1d1d1f",
    finish="satin black",
    refs=[("M10", "outline"), ("REAR", "photo"), ("W_REAR", "real unit")],
    build=["Block with leaning shoulders; one screw holds it."],
)
P.part(
    "screw_hook",
    "Silver screw of the cord hook",
    "screw",
    dict(dia=dr(6.2, "M10", "head"), h=es(1.2, "pan head", 0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#c6c7ca",
    finish="bright",
    refs=[("M10", "place"), ("REAR", "silver")],
    build=["Pan head with a cross."],
)
P.part(
    "foot_field",
    "Raised corner field",
    "foot",
    dict(w=dr(38.9, "M10", "x 34.4 to 73.3"), d=es(13.5, "underside photo", 1.5), h=dr(1.7, "M10", "z 1.5 to 3.2")),
    look=dict(type="foot"),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[1.8, 0], [0.3, 1.0], [0, 1.7]], w=38.9, d=13.5, r=6.5)],
        base="z 1.5",
        c="drw",
        src="M10",
        tol=0.4,
    ),
    material="ABS (est)",
    colour="#19191b",
    finish="matt",
    refs=[("M10", "from the rear"), ("W_BOTTOM", "plan")],
    build=["Flat field with round ends."],
)
P.part(
    "foot_pad",
    "Square rubber foot",
    "foot",
    dict(w=dr(9.4, "M10", "width"), d=dr(9.4, "M10", "width"), h=dr(1.6, "M10", "z 0 to 1.6")),
    look=dict(type="foot"),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[2.5, 0], [0.4, 0.5], [0, 1.6]], w=9.4, d=9.4, r=0.5)],
        base="desk",
        c="drw",
        src="M10",
        tol=0.4,
    ),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    refs=[("K_FOOT", "spare part"), ("W_BOTTOM", "places")],
    build=["Low square block with a slightly domed underside."],
)
P.part(
    "foot_mid",
    "Raised field of the middle foot",
    "foot",
    dict(w=dr(15.0, "M10", "x 304 to 319"), d=es(13.5, "underside photo", 1.5), h=dr(1.7, "M10", "z 1.5 to 3.2")),
    look=dict(type="foot"),
    material="ABS (est)",
    colour="#19191b",
    finish="matt",
    refs=[("M10", "from the rear"), ("W_BOTTOM", "plan")],
    build=["Flat field."],
)
P.part(
    "under_ring",
    "Ring under the jog",
    "other",
    dict(dia=ph(118, "W_BOTTOM", "outside", 4), h=es(0.6, "low ring", 0.4)),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[54, 0], [59, 0], [59, 0.6], [54, 0.6], [54, 0]])],
        base="z 2.6",
        c="photo",
        src="W_BOTTOM",
        tol=3,
    ),
    material="ABS (est)",
    colour="#19191b",
    finish="matt",
    refs=[("W_BOTTOM", "two rings")],
    build=["Flat ring."],
)
P.part(
    "screw_under",
    "Screw of the underside",
    "screw",
    dict(dia=ph(6.0, "W_BOTTOM", "head", 0.8), h=es(0.4, "sunk head", 0.3)),
    look=dict(type="screw"),
    material="steel",
    colour="#3a3a3c",
    finish="black zinc",
    refs=[("W_BOTTOM", "fifteen screws")],
    build=["Flat head with a cross."],
)


# ==== 4. PIECES ON THE TOP
def blk(id, name, w, d, h, r, colour, finish, refs, light=None, where=None, op=None, face=None, **k):
    solids = [
        dict(
            inset=[[0, 0], [0, f2(h - 0.35)], [0.35, f2(h - (0.06 if face else 0))]],
            w=f2(w),
            d=f2(d),
            r=r,
            **({"colour": light, "glow": 0.9} if face and light else {}),
        )
    ]
    if face:
        solids.append(dict(box=[f2(face[0]), f2(face[1]), 0.3], r=face[2], at=[0, 0, f2(h - 0.3)], colour="#0e0e10"))
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=h, corner_r=es(r, "on the drawing", 0.3)),
        dims=dict(
            **({"opening_w": op[0], "opening_d": op[1]} if op else {}),
            **({"print_w": face[0], "print_d": face[1]} if face else {}),
        ),
        look=dict(
            type="button",
            style="framed" if face else "square",
            hole=dict(w=f2((op or (w, d))[0]), d=f2((op or (w, d))[1])),
            **({"light": light} if light and face else {}),
        ),
        profile=dict(kind="solids", solids=solids, base="top face", c="drw", src="M14", tol=0.3),
        material="clear plastic, black printed face" if face else "plastic",
        colour=colour,
        finish=finish,
        light=dict(colour=light, where=where) if light else None,
        motion=dict(kind="press", axis="z", travel_mm=es(0.5, "tact switch", 0.3)),
        refs=refs,
        build=["Rounded box with a small bevel."]
        + (["Black printed face a little smaller than the key, so the clear edge lights all round."] if face else []),
        **k,
    )


blk(
    "key_source",
    "Source key",
    T["F25"].w,
    T["F25"].h,
    dr(1.1, "M10", "z 46.9"),
    3.2,
    "#e9e2d4",
    "gloss black face, lit edge",
    [("M14", "plan"), ("TOP", "lit cream"), ("R15", "real unit")],
    CRM,
    "edge and sign",
    face=(T["F177"].w, T["F177"].h, 2.0),
)
blk(
    "key_source_wifi",
    "Source key of the wireless link",
    T["F24"].w,
    T["F24"].h,
    dr(1.1, "M10", "z 46.9"),
    3.2,
    BLUE,
    "gloss black face, lit edge",
    [("M14", "plan"), ("TOP", "lit blue"), ("R15", "real unit")],
    BLUE,
    "edge and sign",
    face=(T["F175"].w, T["F175"].h, 2.0),
)
blk(
    "key_usb",
    "USB STOP and MASTER REC key",
    T["F962"].w,
    T["F962"].h,
    dr(1.0, "M10", "nearly level with its frame", 0.4),
    2.6,
    "#141416",
    "gloss black, printed",
    [("M14", "plan"), ("TOP", "from above"), ("R14", "real unit")],
    op=(T["F11"].w, T["F11"].h),
)
blk(
    "key_fx",
    "Effect key",
    T["F18"].w,
    T["F18"].h,
    dr(1.5, "M10", "z 47.3"),
    1.0,
    BLUE,
    "gloss black face, lit edge",
    [("M14", "plan"), ("TOP", "lit blue"), ("R17", "real unit")],
    BLUE,
    "edge and bar",
    op=(T["F186"].w, T["F186"].h),
    face=(T["F182"].w, T["F182"].h, 0.5),
)
blk(
    "key_mix",
    "MASTER and AUTO MIX key",
    T["F995"].w,
    T["F995"].h,
    dr(1.5, "M10", "as the effect keys", 0.4),
    1.0,
    BLUE,
    "gloss black face, lit edge",
    [("M14", "plan"), ("TOP", "lit blue"), ("R13", "real unit")],
    BLUE,
    "edge and bar",
    op=(T["F997"].w, T["F997"].h),
    face=(ph(10.4, "TOP", "black face", 0.3), ph(5.5, "TOP", "black face", 0.3), 0.5),
)
blk(
    "key_mic",
    "MIC ON/OFF key",
    T["F1694"].w,
    T["F1694"].h,
    dr(1.5, "M10", "as the effect keys", 0.4),
    1.0,
    "#f6f1e6",
    "gloss black face, lit edge",
    [("M14", "plan"), ("TOP", "lit white"), ("R13", "real unit")],
    CRM,
    "edge and letters",
    op=(T["F4"].w, T["F4"].h),
    face=(ph(10.4, "TOP", "black face", 0.3), ph(5.3, "TOP", "black face", 0.3), 0.5),
)
blk(
    "key_cue_ch",
    "Headphone cue key",
    T["F6"].w,
    T["F6"].h,
    dr(1.5, "M10", "as the effect keys", 0.4),
    1.0,
    "#f6f1e6",
    "gloss black face, lit edge",
    [("M14", "plan"), ("TOP", "lit white"), ("R4", "real unit")],
    CRM,
    "edge and sign",
    op=(T["F992"].w, T["F992"].h),
    face=(T["F991"].w, T["F991"].h, 0.5),
)
blk(
    "key_sync",
    "SYNC key",
    T["F982"].w,
    T["F982"].h,
    dr(1.5, "M10", "as the effect keys", 0.5),
    1.0,
    BLUE,
    "gloss black face, lit edge",
    [("M14", "plan"), ("TOP", "lit blue"), ("R4", "real unit")],
    BLUE,
    "edge and letters",
    op=(T["F8"].w, T["F8"].h),
    face=(T["F981"].w, T["F981"].h, 0.5),
)
P.part(
    "sync_well",
    "Sunk field round SYNC",
    "bezel",
    dict(w=T["F10"].w, d=T["F10"].h, h=es(0.05, "dark field", 0.05)),
    look=dict(type="bezel"),
    profile=dict(kind="solids", solids=[dict(box=[15.95, 10.94, 0.05], r=2.2)], base="top face", c="drw", src="M14", tol=0.3),
    material="part of the top cover",
    colour="#0f0f11",
    finish="gloss black",
    refs=[("M14", "outline"), ("TOP", "dark field")],
    build=["Flat rounded field."],
)


def pill(id, name, f, h, src, op=None, **k):
    P.part(
        id,
        name,
        "button",
        dict(w=f.w, d=f.h, h=h),
        dims=dict(**({"opening_w": op.w, "opening_d": op.h} if op else {})),
        look=dict(type="button", style="rubber", hole=dict(w=f2((op or f).w), d=f2((op or f).h))),
        profile=dict(
            kind="solids",
            solids=[
                dict(inset=[[0, 0], [0, f2(float(h) - 0.5)], [0.5, f2(float(h))]], w=f2(f.w), d=f2(f.h), r=f2(f.h / 2 - 0.02))
            ],
            base="top face",
            c="drw",
            src="M14",
            tol=0.3,
        ),
        material="plastic",
        colour="#121214",
        finish="gloss black",
        motion=dict(kind="press", axis="z", travel_mm=es(0.5, "tact switch", 0.3)),
        refs=[("M14", "plan")] + src,
        build=["Slot-shaped key with a rounded top edge."],
        **k,
    )


pill(
    "key_pill",
    "STANDBY and WPS key",
    T["F163"],
    es(0.8, "stands a little proud", 0.4),
    [("TOP", "from above"), ("R10", "real unit")],
)
pill(
    "key_panel",
    "TIME and INFO key",
    T["F169"],
    es(0.8, "stands a little proud", 0.4),
    [("TOP", "from above"), ("R17", "real unit")],
)
pill(
    "key_back",
    "BACK key",
    T["F954"],
    es(1.0, "stands a little proud", 0.4),
    [("TOP", "from above"), ("R14", "real unit")],
    op=T["F956"],
)


def rnd(id, name, a, b, h, colour, finish, light=None, where=None, solids=None, refs=(), **k):
    P.part(
        id,
        name,
        "button",
        dict(dia=a, h=h),
        dims=dict(opening_dia=b),
        look=dict(type="button", style="round metal", hole_dia=f2(b)),
        **(dict(profile=dict(kind="solids", solids=solids, base="top face", c="drw", src="M14", tol=0.3)) if solids else {}),
        material="plastic with a spun metal top" if "spun" in finish else "plastic",
        colour=colour,
        finish=finish,
        light=dict(colour=light, where=where) if light else None,
        motion=dict(kind="press", axis="z", travel_mm=es(0.5, "tact switch", 0.3)),
        refs=[("M14", "plan")] + list(refs),
        build=["Short cylinder with a bevelled edge."],
        **k,
    )


spun = lambda a, top, h: [
    dict(rz=[[0, 0], [a / 2, 0], [a / 2, h - 0.6], [a / 2 - 0.5, h - 0.1], [top / 2, h], [0, h]], metal=True)
]
rnd(
    "key_shift",
    "SHIFT key",
    T["F159"].w,
    T["F158"].w,
    dr(1.4, "M10", "as the keys in front of it", 0.4),
    "#b7b8bb",
    "spun silver, fans of light",
    solids=spun(13.0, 11.5, 1.4),
    refs=[("TOP", "spun top"), ("R12", "real unit")],
)
rnd(
    "key_cue",
    "CUE key",
    T["F155"].w,
    T["F32"].w,
    dr(1.5, "M10", "z 47.3"),
    "#c4c5c8",
    "spun silver, fans of light",
    solids=spun(22.0, 20.6, 1.5),
    refs=[("TOP", "spun top"), ("R12", "real unit")],
)
rnd(
    "key_play",
    "PLAY/PAUSE key",
    T["F149"].w,
    T["F28"].w,
    dr(1.5, "M10", "z 47.3"),
    "#c4c5c8",
    "spun silver, fans of light",
    solids=spun(25.0, 23.6, 1.5),
    refs=[("TOP", "spun top"), ("R12", "real unit")],
)
rnd(
    "key_range",
    "TEMPO range key",
    drw(8.9, "M14", "inside its circle", 0.3),
    T["F969"].w,
    es(1.3, "domed", 0.5),
    "#242427",
    "gloss black, domed",
    solids=[dict(rz=[[0, 0], [4.45, 0], [4.45, 0.5], [3.6, 1.05], [2.0, 1.28], [0, 1.3]])],
    refs=[("TOP", "domed"), ("R4", "real unit")],
)
rnd(
    "key_master_tempo",
    "MASTER TEMPO key",
    drw(8.9, "M14", "inside its circle", 0.3),
    T["F970"].w,
    es(1.3, "rim with a hollow", 0.5),
    RED,
    "clear with a lit ring and dot",
    RED,
    "ring and dot",
    solids=[
        dict(rz=[[4.45, 0], [4.45, 0.8], [4.0, 1.3], [3.3, 1.2], [2.9, 0.5], [2.9, 0], [4.45, 0]], colour=RED, glow=0.9),
        dict(cyl=[6.0, 0.5], colour="#26090a"),
        dict(cyl=[3.0, 0.15], at=[0, 0, 0.5], colour="#ff8f88", glow=0.9),
    ],
    refs=[("TOP", "lit red"), ("R4", "not lit")],
)
for id, nm, body, face, col, txt in (
    ("key_sample", "SAMPLE LAUNCH key", "F957", "F1566", BLUE, "SAMPLE LAUNCH"),
    ("key_drum", "JOG DRUM key", "F958", "F1567", "#ff4a3f", "JOG DRUM"),
):
    b, a = T[body], T.F[body]["pts"]
    c = T.F[face]["pts"]
    P.part(
        id,
        nm,
        "button",
        dict(w=b.w, d=b.h, h=dr(1.5, "M10", "as the field round it", 0.4)),
        look=dict(type="button", style="framed", light=col, hole=dict(w=f2(b.w), d=f2(b.h))),
        profile=dict(
            kind="solids",
            solids=[
                dict(xy=[[f2(x - b.x), f2(y - b.y)] for x, y in a], h=1.44, colour=col, glow=0.9),
                dict(xy=[[f2(x - b.x), f2(y - b.y)] for x, y in c], h=0.3, at=[0, 0, 1.2], colour="#0e0e10"),
            ],
            base="top face",
            c="drw",
            src="M14",
            tol=0.3,
        ),
        material="clear plastic, black printed face",
        colour=col,
        finish="gloss black face, lit edge",
        light=dict(colour=col, where="edge and letters"),
        motion=dict(kind="press", axis="z", travel_mm=es(0.5, "tact switch", 0.3)),
        refs=[("M14", "plan"), ("TOP", "lit"), ("R6", "real unit")],
        build=["Four-sided key whose long sides follow the curve of the jog."],
    )
b = T["F961"]
P.part(
    "bank_field",
    "Raised field round SAMPLE LAUNCH and JOG DRUM",
    "bezel",
    dict(w=b.w, d=b.h, h=es(0.6, "low dark field, shiny edge", 0.4)),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[dict(xy=[[f2((x - b.x) * 0.955), f2((y - b.y) * 0.955)] for x, y in T.F["F961"]["pts"]], h=0.6)],
        base="top face",
        c="drw",
        src="M14",
        tol=0.5,
    ),
    material="plastic",
    colour="#141416",
    finish="gloss black",
    refs=[("M14", "outline"), ("TOP", "shiny field"), ("R6", "real unit")],
    build=["Flat field with a bent outline."],
)
KN = [[6.0, 1.2], [7.45, 1.2], [7.45, 2.4], [6.5, 3.0], [6.05, 4.2], [5.4, 18.0], [5.0, 18.7], [0, 18.7]]


def knob(id, name, rz, h, line, refs, kind="knob", op=None, seat="top face"):
    P.part(
        id,
        name,
        kind,
        dict(dia=ph(max(2 * r for r, _ in rz), "TOP", "foot", 0.3), h=h, top_dia=dr(10.6, "M10", "flat top")),
        dims=dict(
            opening_dia=op or es(7, "under the foot", 1),
            flutes=dr(12, "M14", "as drawn"),
            **({"pointer_w": drw(1.05, "M14", "bar", 0.2), "pointer_len": drw(6.5, "M14", "bar", 0.4)} if line else {}),
        ),
        look=dict(
            type="knob",
            style="fluted",
            cap_color="#2a2a2d",
            body_color="#131315",
            ribs=12,
            **({"pointer_color": "#f4f4f4"} if line else {}),
        ),
        profile=dict(kind="revolve", rz=rz, base=seat, c="drw", src="M10", tol=0.3),
        material="plastic",
        colour="#131315",
        finish="gloss black, fluted side, dark top with fine circles" + (", white line" if line else ""),
        motion=dict(kind="rotate", axis="z", range_deg=300) if line else dict(kind="rotate and press", axis="z"),
        refs=refs,
        detail=["Twelve shallow flutes."] + (["The white line runs over the top and down the side."] if line else []),
        build=["Revolve, then twelve shallow flutes."],
    )


knob(
    "knob_line",
    "Knob with a white line",
    KN,
    dr(18.7, "M10", "z 64.5"),
    True,
    [
        ("K_LINE", "spare part"),
        ("M10", "from the rear"),
        ("TOP", "from above"),
        ("REAR", "all the same height"),
        ("R13", "real unit"),
    ],
)
P.parts["knob_line"]["unknown"] = [
    "The manual draws TRIM, MASTER LEVEL, HEADPHONES and MIC knobs smaller than the EQ knobs; every photo shows one size, so the photos were followed."
]
knob(
    "knob_beat",
    "BEAT dial",
    KN,
    dr(18.7, "M10", "z 64.5"),
    False,
    [("K_TALL", "spare part"), ("M10", "from the rear"), ("TOP", "from above"), ("R6", "real unit")],
    "encoder",
)
knob(
    "knob_sunk",
    "AUTO BEAT LOOP dial and select dial",
    [[6.2, 0], [6.2, 0.3], [5.35, 14.4], [5.0, 15.2], [0, 15.2]],
    dr(15.2, "M10", "z 43 to 58.2"),
    False,
    [("M10", "from the rear"), ("TOP", "from above"), ("R6", "real unit")],
    "encoder",
    T["F827"].w,
    "2.8 mm under the top face",
)
P.part(
    "dial_well",
    "Dark well round a sunk dial",
    "ring",
    dict(dia=T["F826"].w, h=es(0.3, "rounded rim", 0.2)),
    dims=dict(opening_dia=T["F826"].w),
    look=dict(type="ring"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [6.6, -3.0],
                    [8.1, -3.0],
                    [8.1, -0.3],
                    [8.47, 0],
                    [8.47, 0.3],
                    [7.9, 0.3],
                    [7.5, -0.2],
                    [7.5, -2.8],
                    [6.6, -2.8],
                    [6.6, -3.0],
                ]
            )
        ],
        base="top face",
        c="drw",
        src="M14",
        tol=0.4,
    ),
    material="plastic",
    colour="#0d0d0f",
    finish="gloss black",
    refs=[("M14", "circles 17 and 15"), ("TOP", "dark ring"), ("R6", "real unit")],
    build=["Short tube with a rounded rim."],
)

# jog: ten grip hollows with eleven ridges each
JC = (128.458, 198.518)
GR = [f for f in T.F.values() if f["id"] in ("F53", "F65", "F77", "F89", "F101", "F113", "F125", "F137")]
RG = [
    f
    for f in T.F.values()
    if f.get("pts")
    and f.get("closed")
    and max(f["w"], f["h"]) < 2.7
    and min(f["w"], f["h"]) < 2.3
    and 59.5 < math.hypot(f["x"] - JC[0], f["y"] - JC[1]) < 64.5
    and f["x"] < 196
]
tubes = []
seen = set()
for f in RG:
    a, r = math.atan2(f["y"] - JC[1], f["x"] - JC[0]), math.hypot(f["x"] - JC[0], f["y"] - JC[1])
    k = (round(f["x"], 1), round(f["y"], 1))
    if k in seen:
        continue
    seen.add(k)
    u = (math.cos(a), math.sin(a))
    q = lambda rr, z: [f2(rr * u[0]), f2(rr * u[1]), z]
    tubes.append(dict(path=[q(r + 1.0, 3.6), q(r - 1.0, 5.1)], dia=0.6))
above = [[56, 9.3], [60.5, 6.1], [64.6, 2.6], [70, 2.6], [70, 20], [56, 20], [56, 9.3]]
P.part(
    "jog_ring",
    "Jog ring",
    "jog",
    dict(dia=T["F51"].w, h=dr(9.7, "M10", "z 55.5"), top_dia=T["F50"].w),
    look=dict(type="jog_wheel", style="metal", rim_color="#a4a5a8", top_color="#c9cacd", scallops=len(GR)),
    dims=dict(grips=len(GR), ridges=len(tubes)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [50, 0.3],
                    [66.0, 0.3],
                    [66.0, 2.6],
                    [65.4, 3.4],
                    [61.5, 6.6],
                    [57.6, 9.2],
                    [56.5, 9.7],
                    [53.4, 9.7],
                    [53.4, 9.2],
                    [50, 9.2],
                    [50, 0.3],
                ]
            )
        ]
        + [
            dict(xy=[[f2(x - JC[0]), f2(y - JC[1])] for x, y in f["pts"]], h=12, at=[0, 0, 0], within=dict(rz=above), cut=True)
            for f in GR
        ]
        + tubes,
        base="top face",
        c="drw",
        src="M10",
        tol=0.5,
    ),
    material="plastic, metal look",
    colour="#a4a5a8",
    finish="satin silver, fine grain",
    motion=dict(kind="rotate", axis="z", range_deg=360),
    refs=[
        ("M14", "circles and grips"),
        ("M10", "height"),
        ("TOP", "finish"),
        ("FRONT", "outline"),
        ("R4", "real unit"),
        ("W_LEFT", "outline"),
    ],
    detail=["Long hollows round the slope, each with eleven small radial ridges."],
    build=["Revolve, take the hollows out of the slope, set the ridges in them."],
)
P.part(
    "jog_plate",
    "Jog plate",
    "jog",
    dict(dia=ph(108.0, "TOP", "bright disc", 0.8), h=dr(0.9, "M10", "z 54.9 to 55.7", 0.4)),
    look=dict(type="jog"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [53.2, 0], [53.2, 0.5], [52.9, 0.85], [0, 0.9]], metal=True)],
        base="in the ring",
        c="photo",
        src="TOP",
        tol=0.5,
    ),
    material="aluminium (est)",
    colour="#d2d3d6",
    finish="spun: circular hairlines with bright fans",
    refs=[("M14", "circles"), ("TOP", "finish"), ("K_TAPE", "tape under it"), ("R12", "real unit")],
    build=["Flat disc with a small edge."],
)
P.part(
    "jog_light",
    "Clear light ring round the jog",
    "ring",
    dict(dia=T["F34"].w, h=es(0.8, "low clear ring", 0.4)),
    dims=dict(opening_dia=T["F34"].w, inner_dia=T["F35"].w),
    look=dict(type="ring", light=BLUE),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[66.4, -1], [69.69, -1], [69.69, 0.4], [69.2, 0.8], [67.5, 0.6], [66.4, 0], [66.4, -1]], colour="#111114")
        ]
        + [
            dict(
                rz=[[67.0, 0.2], [69.2, 0.2], [69.2, 0.95], [67.0, 0.95], [67.0, 0.2]],
                within=dict(box=[14, 14, 9], at=[f2(68 * math.sin(math.radians(a))), f2(-68 * math.cos(math.radians(a))), -4]),
                colour=c,
                glow=1.0,
            )
            for s in (-48, 48, 132, 228)
            for a, c in ((s - (4.5 if s in (48, 228) else -4.5), "#2f6bff"), (s + (4.5 if s in (48, 228) else -4.5), "#ff3344"))
        ],
        base="top face",
        c="drw",
        src="M14",
        tol=0.4,
    ),
    material="clear plastic",
    colour="#111114",
    finish="gloss",
    light=dict(colour=BLUE, where="four places, blue and red"),
    refs=[("M14", "circles 139 and 135"), ("TOP", "lit at four places"), ("R12", "lit blue")],
    detail=["Lights at four places (half past one, half past four, half past seven, half past ten); blue, red or both."],
    build=["Low clear ring; light shows at four places."],
)
P.part(
    "screen_sheet",
    "Display panel",
    "panel",
    dict(w=T["F179"].w, d=T["F179"].h, h=es(0.6, "thin gloss cover", 0.3)),
    dims=dict(opening_w=T["F23"].w, opening_d=T["F23"].h),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 0.4], [0.2, 0.6]], w=146.8, d=47.5, r=3.2),
            dict(cyl=[16.9, 4], at=[f2(191.53 - 128.46), f2(71.91 - 61.215), -1], cut=True),
        ],
        base="0.5 mm under the top face",
        c="drw",
        src="M14",
        tol=0.3,
    ),
    material="clear plastic, black behind",
    colour="#0b0b0d",
    finish="gloss black",
    refs=[("M14", "outline"), ("TOP", "gloss"), ("R17", "real unit")],
    build=["Thin rounded plate with a round hole for the dial."],
)
P.part(
    "screen",
    "Display",
    "display",
    dict(w=ph(65.6, "TOP", "lit field", 0.5), d=ph(17.5, "TOP", "lit field", 0.4), h=es(0.04, "behind the cover", 0.03)),
    dims=dict(window_w=T["F180"].w, window_d=T["F180"].h),
    look=dict(type="display", style="dot matrix"),
    material="dot matrix display behind the cover",
    colour="#0a3f86",
    finish="gloss",
    light=dict(colour="#0a4fa8", where="whole field, pale blue figures"),
    refs=[("M14", "window"), ("TOP", "lit"), ("R3", "close up")],
    build=["Flat field; figures are print."],
)
P.part(
    "meter",
    "Level meter window",
    "lens",
    dict(w=T["F1338"].w, d=T["F1338"].h, h=es(0.15, "flush window", 0.1)),
    dims=dict(opening_w=T["F1338"].w, opening_d=T["F1338"].h),
    look=dict(type="led_meter", style="gloss window"),
    profile=dict(kind="solids", solids=[dict(box=[24.0, 60.0, 0.15], r=1.8)], base="top face", c="drw", src="M14", tol=0.3),
    material="clear plastic, black behind",
    colour="#08080a",
    finish="gloss black",
    light=dict(colour="red, orange, green", where="fourteen groups of small bars"),
    refs=[("M14", "bars"), ("TOP", "all lit"), ("R13", "not lit")],
    build=["Flat window; lamps are small bars behind it."],
)
LED = [f for f in T.F.values() if 303 < f["x"] < 320 and 65 < f["y"] < 122 and f["w"] < 2 and f["h"] < 0.7 and f["w"] > 0.6]


def lamps(id, name, col, ys):
    P.part(
        id,
        name,
        "led",
        dict(
            w=drw(11.7, "M14", "both columns", 0.2), d=drw(5.6, "M14", "eight bars", 0.2), h=es(0.04, "behind the window", 0.03)
        ),
        look=dict(type="led", style="bars", light=col),
        profile=dict(
            kind="solids",
            solids=[
                dict(box=[1.05, 0.38, 0.04], at=[x, f2(-2.6 + 0.745 * i), 0])
                for x in (-5.15, -3.75, 3.75, 5.15)
                for i in range(8)
            ],
            base="meter window",
            c="drw",
            src="M14",
            tol=0.3,
        ),
        material="lamp",
        colour=col,
        finish="lit",
        light=dict(colour=col, where="all bars"),
        refs=[("M14", "bars"), ("TOP", "colour")],
        build=["Two columns of two bars, eight rows."],
    )


lamps("led_red", "Meter lamps, red", "#ff4a34", 1)
lamps("led_orange", "Meter lamps, orange", "#ffae2e", 2)
lamps("led_green", "Meter lamps, green", "#55d873", 4)
P.part(
    "lamp_round",
    "Small round lamp",
    "led",
    dict(dia=T["F165"].w, h=es(0.1, "flush", 0.05)),
    look=dict(type="led", style="round", light="#e8f01f"),
    material="clear plastic",
    colour="#e8f01f",
    finish="gloss",
    light=dict(colour="#e8f01f", where="whole window"),
    refs=[("M14", "circles"), ("TOP", "lit")],
    build=["Small disc."],
)
import copy

for n_, c_ in (("red", "#ff4a3a"), ("amber", "#ffd21f"), ("green", "#a6e04a")):
    P.parts["lamp_" + n_] = {**copy.deepcopy(P.parts["lamp_round"]), "id": "lamp_" + n_, "name": f"Small round lamp, {n_}"}
    paint(P, "lamp_" + n_, colour=c_, light=c_)
P.part(
    "lamp_bar",
    "AUTO BEAT LOOP lamp",
    "led",
    dict(w=T["F162"].w, d=T["F162"].h, h=es(0.15, "flush", 0.1)),
    look=dict(type="led", style="rect", light="#ffb400"),
    material="clear plastic",
    colour="#ffb400",
    finish="gloss",
    light=dict(colour="#ffb400", where="whole window"),
    refs=[("M14", "outline"), ("TOP", "lit")],
    build=["Flat bar."],
)
P.part(
    "lamp_master",
    "Lit MASTER sign",
    "led",
    dict(w=T["F983"].w, d=T["F983"].h, h=es(0.1, "flush", 0.05)),
    look=dict(type="led", style="rect", light="#fff6ec"),
    profile=dict(kind="solids", solids=[dict(box=[12.58, 3.63, 0.1], r=0.8)], base="top face", c="drw", src="M14", tol=0.2),
    material="clear plastic",
    colour="#fbf3e8",
    finish="satin",
    light=dict(colour="#fff6ec", where="whole field, dark letters"),
    refs=[("M14", "outline"), ("TOP", "lit")],
    build=["Flat field."],
)
P.part(
    "lamp_wifi",
    "Wireless signal lamp",
    "led",
    dict(w=ph(3.2, "TOP", "four strips", 0.5), d=ph(5.4, "TOP", "length", 0.6), h=es(0.05, "under the clear plate", 0.05)),
    look=dict(type="led", style="strips", light="#29c7ff"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[2.9, 0.8, 0.05], at=[0, f2(-2.1 + 1.4 * i), 0]) for i in range(4)],
        base="clear edge plate",
        c="photo",
        src="TOP",
        tol=0.5,
    ),
    material="lamp under clear acrylic",
    colour="#29c7ff",
    finish="lit",
    light=dict(colour="#29c7ff", where="four short strips"),
    refs=[("TOP", "lit"), ("LEFT", "lit"), ("R10", "real unit")],
    build=["Four short strips."],
)
P.part(
    "usb_lid",
    "Lid over the USB socket",
    "other",
    dict(w=T["F13"].w, d=T["F13"].h, h=dr(4.0, "M10", "z 49.8")),
    look=dict(type="other", style="lid"),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0.5, 0], [0, 0.8], [0, 2.8], [0.5, 3.6], [1.3, 4.0]], w=20.3, d=15.1, r=3.9),
            dict(cyl=[13, 8], at=[0, 11.3, 0.9], cut=True),
        ],
        base="top face",
        c="drw",
        src="M10",
        tol=0.5,
    ),
    material="rubber",
    colour="#303033",
    finish="matt dark grey",
    motion=dict(kind="lift", note="pulls up and stays on its strap"),
    refs=[("M14", "plan"), ("M10", "height"), ("R14", "real unit"), ("TOP", "finger hollow")],
    build=["Rounded block with a round finger hollow in front."],
)
P.part(
    "usb_field",
    "Sunk field in front of the USB lid",
    "bezel",
    dict(w=ph(20.3, "TOP", "outline", 0.4), d=ph(19.5, "TOP", "outline", 0.5), h=es(0.05, "drawn flat", 0.05)),
    look=dict(type="bezel"),
    profile=dict(kind="solids", solids=[dict(box=[20.3, 19.5, 0.05], r=3.9)], base="top face", c="photo", src="TOP", tol=0.5),
    material="part of the top cover",
    colour="#131315",
    finish="satin black, raised letters 5V 500mA",
    refs=[("M14", "outline"), ("TOP", "outline"), ("R14", "real unit")],
    build=["Rounded field."],
)
TC = [[-8.02, 0], [8.02, 0], [7.2, 9.8], [6.9, 10.4], [-6.9, 10.4], [-7.2, 9.8]]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F1719"].w,
            d=T["F1719"].h,
            h=dr(10.4, "M10", "z 56.3, with 1.2 under it"),
            color="#b4b5b8",
            finish="satin silver",
            line=True,
            line_color="#2a2a2c",
        )
    ),
    look=dict(type="pitch_fader"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=TC,
                d=17.97,
                within=dict(
                    side=[
                        [-8.98, 0],
                        [8.98, 0],
                        [8.98, 1.6],
                        [7.6, 2.2],
                        [5.2, 4.0],
                        [3.4, 7.0],
                        [3.0, 10.1],
                        [2.6, 10.4],
                        [-2.6, 10.4],
                        [-3.0, 10.1],
                        [-3.4, 7.0],
                        [-5.2, 4.0],
                        [-7.6, 2.2],
                        [-8.98, 1.6],
                    ],
                    w=17,
                ),
            ),
            dict(box=[12.6, 0.9, 0.1], at=[0, 0, 10.35], colour="#232325"),
        ],
        base="top face",
        c="drw",
        src="M10",
        tol=0.6,
    ),
    material="plastic, metal look",
    colour="#b4b5b8",
    finish="satin silver, dark line",
    motion=dict(kind="slide", axis="y", travel_mm=drw(59.8, "M14", "scale", 0.5)),
    refs=[("M14", "plan"), ("M10", "from the rear"), ("R4", "real unit"), ("W_RIGHT", "from the end")],
    build=["The body that the front and the end outline share: hollow slopes in front and behind, flat ridge on top."],
)
P.part(
    "switch_src",
    "Input switch DECK / PHONO LINE",
    "switch",
    dict(w=T["F1001"].w, d=T["F1001"].h, h=dr(1.7, "M10", "z 47.5")),
    dims=dict(opening_w=T["F1001"].w, opening_d=T["F1001"].h, knob_w=T["F1003"].w, knob_d=T["F1003"].h),
    look=dict(type="switch", style="slide"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[14.86, 7.2, 0.05], r=0.7, colour="#070708"),
            dict(pts=[[-6.3, 0], [3.3, 0], [2.6, 0.5], [0.8, 0.9], [0.5, 1.7], [-3.5, 1.7], [-3.8, 0.9], [-5.6, 0.5]], d=6.2),
            dict(box=[0.9, 3.5, 0.06], at=[-1.5, 0, 1.68], colour="#8a8a8c"),
        ],
        base="top face",
        c="drw",
        src="M14",
        tol=0.4,
    ),
    material="plastic",
    colour="#161618",
    finish="satin black",
    motion=dict(kind="slide", axis="x", positions=2),
    refs=[("M14", "plan"), ("M10", "from the rear"), ("R14", "real unit")],
    build=["Dark window with a saddle-shaped slide."],
)
P.part(
    "switch_curve",
    "Crossfader curve switch",
    "switch",
    dict(w=T["F1706"].w, d=T["F1706"].h, h=es(0.5, "level with its rim", 0.4)),
    dims=dict(opening_w=T["F1706"].w, opening_d=T["F1706"].h, knob_w=T["F1708"].w, knob_d=T["F1708"].h),
    look=dict(type="switch", style="slide"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[17.8, 10.27, 0.2], r=2.6, colour="#141416"),
            dict(box=[12.6, 7.0, 0.05], r=0.8, at=[0, 0, 0.2], colour="#050506"),
            dict(box=[5.0, 5.6, 0.45], r=0.5, at=[0, 0, 0.05]),
            dict(box=[1.0, 4.6, 0.05], at=[0, 0, 0.45], colour="#f2f2f2"),
        ],
        base="top face",
        c="drw",
        src="M14",
        tol=0.4,
    ),
    material="plastic",
    colour="#1d1d1f",
    finish="satin black, white line",
    motion=dict(kind="slide", axis="x", positions=3),
    refs=[("M14", "plan"), ("TOP", "from above"), ("R8", "real unit")],
    build=["Rounded sunk field with a small slide."],
)
F_ = P.parts["fader_cap"]
w_ = F_["profile"]["wide"]
q_ = [[x, f2(z - 0.0)] for x, z in w_]
F_["profile"] = dict(
    kind="solids",
    solids=[
        dict(pts=q_, d=9.02, within=dict(side=F_["profile"]["narrow"], w=22)),
        dict(pts=[[f2(x * 1.004), f2(z + (0.03 if z > 5 else 0))] for x, z in q_], d=1.5, colour="#f5f5f5"),
    ],
    base="top face",
    c="drw",
    src="M10",
    tol=0.3,
)
F_["colour"] = "#19191a"
F_["references"] = [
    P.ref(r) for r in (("M10", "z 47 to 62"), ("M14", "plan"), ("R4", "real unit"), ("TOP", "white line"), ("R8", "crossfader"))
]
# rear and front
P.parts["rca_red"] = copy.deepcopy(P.parts["rca"])
P.parts["rca_red"].update(id="rca_red", name="RCA socket, red")
P.parts["rca"].update(id="rca", name="RCA socket, white")
P.parts["rca"]["look"] = dict(type="socket", style="rca_white")
P.part(
    "rca_pair",
    "Black base of two RCA sockets",
    "plate",
    dict(w=dr(28.6, "M10", "outline"), hgt=dr(14.5, "M10", "outline"), d=es(0.6, "low base", 0.4)),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[14.5, 0.6], at=[-7.05, 0, 0]), dict(cyl=[14.5, 0.6], at=[7.05, 0, 0]), dict(box=[10, 7, 0.6])],
        base="socket panel",
        c="drw",
        src="M10",
        tol=0.3,
    ),
    material="plastic",
    colour="#101011",
    finish="satin black",
    refs=[("M10", "outline"), ("REAR", "photo")],
    build=["Two discs joined by a bar."],
)
P.part(
    "dc_in",
    "DC IN socket",
    "socket",
    dict(dia=dr(11.4, "M10", "ring"), protrude=es(0.4, "low ring", 0.3)),
    dims=dict(hole_dia=dr(6.1, "M10", "hole")),
    look=dict(type="socket", style="dc"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[3.05, 0], [5.7, 0], [5.7, 0.3], [5.5, 0.4], [3.05, 0.4], [3.05, 0]]),
            dict(cyl=[6.1, 0.05], colour="#020202"),
            dict(cyl=[2.0, 0.35], colour="#c0c1c4", metal=True),
        ],
        base="socket panel",
        c="drw",
        src="M10",
        tol=0.4,
    ),
    material="plastic, metal contact",
    colour="#0f0f10",
    finish="satin black",
    refs=[("M10", "circles"), ("REAR", "photo"), ("W_REAR", "real unit")],
    build=["Ring with a round hole and a pin."],
)
P.part(
    "knob_att",
    "MIC ATT. knob",
    "knob",
    dict(dia=dr(5.0, "M10", "knob"), h=es(1.5, "short shaft", 0.8), top_dia=dr(4.6, "M10", "top")),
    dims=dict(opening_dia=dr(8.2, "M10", "hole")),
    look=dict(type="knob", style="knurled", body_color="#4a4a4d", cap_color="#4a4a4d", pointer_color="#1a1a1b"),
    material="plastic",
    colour="#4a4a4d",
    finish="satin grey, toothed edge",
    motion=dict(kind="rotate", axis="y", range_deg=300),
    refs=[("M10", "circles"), ("REAR", "photo")],
    build=["Short toothed shaft in a round hole."],
)
P.part(
    "switch_line",
    "LINE / PHONO switch",
    "switch",
    dict(w=dr(9.4, "M10", "window", 0.4), hgt=dr(5.4, "M10", "window", 0.4), protrude=es(0.3, "slide", 0.3)),
    look=dict(type="switch", style="slide"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[9.4, 5.4, 0.05], colour="#060607"), dict(box=[2.6, 4.6, 0.3], at=[0.8, 0, 0], colour="#3a3a3c")],
        base="socket panel",
        c="drw",
        src="M10",
        tol=0.5,
    ),
    material="plastic",
    colour="#060607",
    finish="satin black",
    motion=dict(kind="slide", axis="x", positions=2),
    refs=[("M10", "outline"), ("REAR", "photo")],
    build=["Window with a small ribbed slide."],
)
P.part(
    "jack_phones",
    "Headphone socket 6.35 mm",
    "socket",
    dict(dia=ph(13.2, "FRONT", "black collar, corrected for distance", 0.5), protrude=es(0.6, "collar", 0.4)),
    dims=dict(hole_dia=es(6.4, "plug size", 0.2), ring_dia=ph(10.9, "FRONT", "brass ring", 0.5)),
    look=dict(type="socket", style="jack_6_35"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[13.2, 0.4]),
            dict(rz=[[3.9, 0.1], [5.4, 0.1], [5.3, 0.6], [4.0, 0.6], [3.9, 0.1]], colour="#e0b860", metal=True),
            dict(cyl=[7.8, 0.05], at=[0, 0, 0.4], colour="#020202"),
        ],
        base="front wall",
        c="photo",
        src="FRONT",
        tol=0.5,
    ),
    material="brass ring in black plastic",
    colour="#0d0d0e",
    finish="satin black, bright ring",
    refs=[("FRONT", "photo"), ("M10", "front left"), ("R2", "real unit")],
    build=["Ring with a hole."],
)
sockets(P)
for k in ("rca", "rca_red", "jack_635", "gnd_post", "usb_b", "kensington", "screw_rear"):
    see(P, k, ("M10", "on this unit"), ("REAR", "on this unit"), ("R7", "real unit"))
see(P, "jack_35", ("FRONT", "on this unit"), ("R2", "real unit"))

# ==== 5. PLACES
pl, put = P.place, P.put
pl("lower_case", "lower", 311.5, 144.75, 3.2, parent="body")
pl("edge_plate", "edge", 311.5, 144.75, 37.2, parent="body")
pl("top_cover", "body", f2((max(bx) + min(bx)) / 2), f2((max(by) + min(by)) / 2), 41.8)
pl("mixer_plate", "mixer_plate", 311.5, 150.5, Hf - 1.0, parent="body")
pl("rear_panel", "rear_panel", dr(311.2, "M10", "middle"), f2(RYW + 0.75), 3.6, parent="lower")
pl("cord_hook", "cord_hook", dr(521.6, "M10", "middle"), f2(RYW - 4.5), dr(6.15, "M10", "lower edge"), parent="lower")
P.place("screw_hook", "hook_screw", 521.5, f2(RYW - 9), 9.8, parent="cord_hook", face="rear")
FX, FY = (53.9, 568.9), (37, 259)
for i, (x, y) in enumerate((a, b) for b in FY for a in FX):
    pl(
        "foot_field",
        f"foot_field_{i + 1}",
        dr(x, "M10", "middle"),
        ph(y, "W_BOTTOM", "underside photo, perspective taken out", 4),
        1.5,
        parent="lower",
    )
    pl(
        "foot_pad",
        f"foot_{i + 1}",
        dr(56.2 if x < 300 else 566.9, "M10", "middle"),
        ph(y, "W_BOTTOM", "underside photo", 4),
        0,
        parent=f"foot_field_{i + 1}",
    )
for i, y in enumerate((33, 258)):
    pl("foot_mid", f"foot_mid_{i + 1}", dr(311.5, "M10", "middle"), ph(y, "W_BOTTOM", "underside photo", 4), 1.5, parent="lower")
    pl(
        "foot_pad",
        f"foot_{i + 5}",
        dr(311.5, "M10", "middle"),
        ph(y, "W_BOTTOM", "underside photo", 4),
        0,
        parent=f"foot_mid_{i + 1}",
    )
for s, x in (("left", 128.5), ("right", 494.5)):
    pl(
        "under_ring",
        f"under_ring_{s}",
        drw(x, "M14", "under the jog", 4),
        ph(198.5, "W_BOTTOM", "under the jog", 5),
        2.6,
        parent="lower",
    )
ROW = lambda v: (v - 64) / (305.4 + 0.17 * v)
for i, (x, v) in enumerate(
    (
        (458, 74),
        (890, 78),
        (1018, 91),
        (1115, 117),
        (155, 205),
        (1200, 232),
        (540, 231),
        (810, 234),
        (1217, 369),
        (517, 420),
        (835, 422),
        (217, 81),
        (1135, 91),
        (151, 417),
        (1250, 425),
    )
):
    t = ROW(v)
    pl(
        "screw_under",
        f"screw_under_{i + 1}",
        ph(f2(311.5 - (x - 676) * (1 - 0.17 * t) / 1.70), "W_BOTTOM", "perspective taken out", 4),
        ph(f2(25 + 250 * t), "W_BOTTOM", "perspective taken out", 4),
        2.9 if v not in (81, 417, 425) and x != 1135 else 1.2,
        parent="lower",
        axis=(0, 0, -1),
    )
at = lambda i, dx=0: (T[i].x + dx, T[i].y)


def lamp(part, i, xy, g, name, h=0.0, **k):
    put(part, i, xy, g, name, h_seat=h, **k)


for s, dx, n in (("deck_left", 0, "1"), ("deck_right", DX, "2")):

    def c(part, i, f, name, dy=0, **k):
        put(
            part,
            f"{s}.{i}",
            at(f, dx) if isinstance(f, str) else (drw(f[0] + dx, "M14", "drawing"), drw(f[1], "M14", "drawing")),
            s,
            name,
            **k,
        )

    pl("screen_sheet", f"{s}_sheet", f2(128.46 + dx), 61.215, Hf - 0.5, parent="body")
    c("screen", "screen", "F180", "Display", h_seat=0.12)
    c("key_source_wifi", "src_wireless", "F24", "Source: wireless", cap_icon="wifi", light=BLUE)
    c("key_source", "src_midi", "F25", "Source: computer, MIDI", cap_text="MIDI", cap_icon="laptop", light=CRM)
    c("key_source", "src_usb", "F26", "Source: USB", cap_text="USB", cap_icon="usb", light=CRM)
    c("key_panel", "time", "F169", "Time, auto cue", label="TIME", sublabel="AUTO CUE", h_seat=0.1)
    c("key_panel", "info", "F170", "Info, utility", label="INFO", sublabel="UTILITY", h_seat=0.1)
    c("key_back", "back", "F954", "Back, top", label="BACK", sublabel="TOP", h_seat=0.1)
    pl("dial_well", f"{s}_well_select", *at("F761", dx), Hf + 0.1, parent="body")
    c("knob_sunk", "select", "F761", "Select dial, push to choose", h_seat=-2.8)
    pl("dial_well", f"{s}_well_loop", *at("F826", dx), Hf, parent="body")
    c("knob_sunk", "auto_loop", "F826", "Auto beat loop", label="AUTO BEAT LOOP", h_seat=-2.8)
    lamp("lamp_bar", f"{s}.lamp_loop", at("F162", dx), s, "Lamp: auto beat loop")
    c("knob_beat", "fx_beat", "F1800", "Effect beat", label="BEAT")
    c("knob_line", "fx_depth", "F199", "Effect level / depth", label="LEVEL/DEPTH")
    for j, (f, t) in enumerate((("F18", "TRANS"), ("F19", "FLANGER"), ("F20", "ECHO"), ("F21", "ROLL"))):
        c("key_fx", f"fx_{j + 1}", f, f"Effect {t.lower()}", label=t, sublabel=str(j + 1), group_label="FX SELECT", light=BLUE)
    pl("bank_field", f"{s}_bank", *at("F961", dx), Hf, parent="body")
    c("key_sample", "sample_launch", "F957", "Sample launch, bank", cap_text="SAMPLE LAUNCH", sublabel="BANK", light=BLUE)
    c("key_drum", "jog_drum", "F958", "Jog drum", cap_text="JOG DRUM", light="#ff4a3f")
    c("key_range", "tempo_range", "F969", "Tempo range", label="TEMPO")
    c("key_master_tempo", "master_tempo", "F970", "Master tempo", label="MASTER TEMPO", light=RED)
    c(
        "tempo_cap",
        "tempo",
        "F1719",
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=f2(218.47 + dx), y0=161.8, y1=227.3, w=3.0),
        scale=dict(x0=f2(210.2 + dx), x1=f2(226.8 + dx), y0=164.7, y1=224.4, ticks=31, major_every=5),
        h_seat=1.2,
    )
    lamp("lamp_master", f"{s}.lamp_master", at("F983", dx), s, "Lamp: sync master")
    pl("sync_well", f"{s}_sync_well", *at("F10", dx), Hf, parent="body")
    c("key_sync", "sync", "F8", "Sync, master", cap_text="SYNC", light=BLUE)
    c("key_shift", "shift", "F27", "Shift", cap_text="SHIFT")
    c("key_cue", "cue", "F31", "Cue", cap_text="CUE", light="#ffd21f")
    c("key_play", "play", "F30", "Play / pause", cap_icon="play_pause", label="PLAY/PAUSE", light="#a6e04a")
    lamp("lamp_amber", f"{s}.lamp_cue", (drw(36.95 + dx, "M14", "circle"), drw(204.5, "M14", "circle")), s, "Lamp: cue", 1.5)
    lamp("lamp_green", f"{s}.lamp_play", (drw(48.45 + dx, "M14", "circle"), drw(245.2, "M14", "circle")), s, "Lamp: play", 1.5)
    pl("jog_light", f"{s}_jog_light", *at("F34", dx), Hf, parent="body")
    c("jog_ring", "jog", "F34", "Jog wheel", hub_color="#c9cacd", top_dia=T["F50"].w)
    pl("jog_plate", f"{s}_jog_plate", *at("F34", dx), Hf + 9.0, parent=f"{s}.jog")
g = "deck_left"
put("key_pill", "system.standby", at("F163"), "system", "Standby / on", label="STANDBY/ON")
put("key_pill", "system.wps", at("F168"), "system", "WPS", label="WPS")
lamp("lamp_round", "system.lamp_power", at("F165"), "system", "Lamp: power")
lamp("lamp_round", "system.lamp_wps", (drw(64.52, "M14", "circle"), drw(23.99, "M14", "circle")), "system", "Lamp: WPS")
for i, x in enumerate((95.1, 110.3, 125.6, 140.6)):
    put(
        "lamp_wifi",
        f"system.link_{i + 1}",
        (ph(x, "TOP", "lit strips", 0.6), ph(9.7, "TOP", "lit strips", 0.8)),
        "system",
        f"Lamp: wireless link {i + 1}",
        h_seat=-4.0,
    )
pl("usb_field", "usb_field", 218.5, 32.9, Hf, parent="body")
put("usb_lid", "system.usb_lid", at("F13"), "system", "USB socket under a lid")
put("key_usb", "system.usb_stop", at("F11"), "system", "USB stop", cap_text="USB STOP")
put("key_usb", "system.master_rec", at("F12"), "system", "Master record", cap_text="MASTER REC")
lamp("lamp_round", "system.lamp_usb", (drw(218.46, "M14", "circle"), drw(51.7, "M14", "circle")), "system", "Lamp: USB", 1.0)
lamp("lamp_red", "system.lamp_rec", (drw(218.46, "M14", "circle"), drw(72.8, "M14", "circle")), "system", "Lamp: record", 1.0)
mx = lambda part, i, f, name, **k: put(part, f"mixer.{i}", at(f) if isinstance(f, str) else f, "mixer", name, **k)
KNOBS = []
for n, a, b in (
    ("1", ("F256", "F372", "F429", "F486", "F1037"), "left"),
    ("2", ("F1950", "F1094", "F1151", "F1208", "F1962"), "right"),
):
    for f, t in zip(a, ("TRIM", "HI", "MID", "LOW", "FILTER")):
        mx("knob_line", f"{t.lower()}_{n}", f, f"{t.capitalize()}, channel {n}", label=t, group_label=f"CH{n}")
        KNOBS.append((f, t))
for f, i, nm, t, gl in (
    ("F313", "master_level", "Master level", "MASTER LEVEL", None),
    ("F647", "phones_mixing", "Headphones mixing", "MIXING", "HEADPHONES"),
    ("F704", "phones_level", "Headphones level", "LEVEL", "HEADPHONES"),
    ("F1579", "mic_level", "Microphone level", "LEVEL", "MIC"),
    ("F1636", "mic_eq", "Microphone EQ", "EQ", "MIC"),
):
    mx("knob_line", i, f, nm, label=t, group_label=gl)
    KNOBS.append((f, t))
mx("switch_src", "input_1", "F1001", "Input switch, channel 1", label="DECK1 / PHONO1/LINE1")
mx("switch_src", "input_2", "F1695", "Input switch, channel 2", label="DECK2 / PHONO2/LINE2")
mx("key_cue_ch", "cue_1", "F6", "Headphone cue, channel 1", label="CH1", cap_icon="headphones", light=CRM)
mx("key_cue_ch", "cue_2", "F7", "Headphone cue, channel 2", label="CH2", cap_icon="headphones", light=CRM)
mx("key_mix", "meter_master", "F995", "Meter shows the master", label="MASTER", light=BLUE)
mx("key_mix", "auto_mix", "F998", "Auto mix", label="AUTO MIX", light=BLUE)
mx("key_mic", "mic_on", "F4", "Microphone on / off", label="ON/OFF", cap_text="MIC", light=CRM)
mx(
    "meter",
    "meter",
    "F1338",
    "Level meter",
    label="LEVEL",
    leds=dict(count=14, note="seven blocks for each side, eight rows of two bars in each: red, two orange, four green"),
)
for i in range(7):
    mx(
        ("led_red", "led_orange", "led_orange", "led_green", "led_green", "led_green", "led_green")[i],
        f"meter_row_{i + 1}",
        (drw(311.5, "M14", "middle"), drw(f2(70.45 + 7.52 * i), "M14", "middle")),
        f"Meter row {i + 1}",
        h_seat=0.15,
    )
for n, f, x in (("1", "F1724", 285.0), ("2", "F1738", 338.0)):
    mx(
        "fader_cap",
        f"fader_{n}",
        (drw(x, "M14", "slot"), drw(202.3, "M14", "middle of the cap")),
        f"Channel fader {n}",
        label=f"CH{n}",
        slot=dict(x=x, y0=176.1, y1=229.0, w=3.0),
        scale=dict(x0=x - 11.8, x1=x + 11.8, y0=180.6, y1=224.3, ticks=11, major_every=10),
    )
mx("switch_curve", "curve", "F1706", "Crossfader curve", label="CROSS F. CURVE")
mx(
    "fader_cap",
    "crossfader",
    (drw(311.0, "M14", "middle of the cap"), drw(262.6, "M14", "slot")),
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=262.58, x0=284.8, x1=337.7, w=3.0),
)


def rear(part, i, x, z, name, **k):
    put(part, f"rear.{i}", (dr(x, "M10", "drawing"), dr(z, "M10", "drawing")), "rear", name, face="rear", face_y=RYW, **k)


for i, x in (("a", 415.5), ("b", 323.5), ("c", 268.6)):
    pl("rca_pair", f"rca_base_{i}", x, RYW, 19.2, parent="rear_panel", face="rear")
for i, x, t in (
    ("master2_r", 422.6, "MASTER OUT 2"),
    ("master2_l", 408.5, "MASTER OUT 2"),
    ("ch2_r", 330.5, "PHONO2/LINE2"),
    ("ch2_l", 316.5, "PHONO2/LINE2"),
    ("ch1_r", 275.6, "PHONO1/LINE1"),
    ("ch1_l", 261.6, "PHONO1/LINE1"),
):
    rear("rca_red" if i.endswith("r") else "rca", i, x, 19.1, f'{t}, {"right" if i.endswith("r") else "left"}', label=t)
rear("jack_635", "master1_r", 388.6, 19.2, "Master out 1, right, TRS", label="MASTER OUT 1 (TRS)")
rear("jack_635", "master1_l", 369.5, 19.2, "Master out 1, left, TRS", label="MASTER OUT 1 (TRS)")
rear("jack_635", "mic", 152.7, 19.2, "Microphone", label="MIC")
rear("dc_in", "dc_in", 472.5, 20.5, "DC IN 12 V", label="DC IN")
rear("usb_b", "usb", 454.6, 19.3, "USB type B", label="USB")
rear("gnd_post", "gnd", 241.5, 19.1, "Signal ground", label="SIGNAL GND")
rear("kensington", "lock", 196.6, 17.4, "Lock slot")
rear("knob_att", "mic_att", 171.1, 19.2, "Microphone attenuator", label="MIC ATT.")
rear("switch_line", "phono_2", 347.5, 17.7, "Line / phono, channel 2", label="LINE PHONO")
rear("switch_line", "phono_1", 292.5, 17.7, "Line / phono, channel 1", label="LINE PHONO")
for i, x in enumerate((351.6, 296.5)):
    pl(
        "screw_rear",
        f"rear_screw_{i + 1}",
        dr(x, "M10", "screw"),
        RYW,
        dr(26.0, "M10", "screw"),
        parent="rear_panel",
        face="rear",
    )
put(
    "jack_phones",
    "front.phones_635",
    (ph(78.9, "FRONT", "corrected for distance", 1), ph(20.0, "FRONT", "corrected for distance", 0.8)),
    "front",
    "Headphones 6.35 mm",
    face="front",
    face_y=279.0,
    label="PHONES",
)
put(
    "jack_35",
    "front.phones_35",
    (ph(104.1, "FRONT", "corrected for distance", 1), ph(20.0, "FRONT", "corrected for distance", 0.8)),
    "front",
    "Headphones 3.5 mm",
    face="front",
    face_y=279.0,
    label="PHONES",
)

# ==== 6. PRINT: words measured on the straight photo laid onto the drawing
A = Photo(f"{P.raw}/work/face.png", "TOP")
k1 = lambda x, y: (10 + x / 7.274, 10 + y / 7.274)
k2 = lambda x, y: (228 + x / 5, 10 + y / 5)
k4 = lambda x, y: (384 + x / 7, 10 + y / 7)


def word(t, xy, cap=2.2, c=WHT, gap=1.1, say=None, **k):
    r = A.word(t, *xy, cap, gap=gap, mm=True)
    P.text(say or t, r, src="TOP", color=c, **k)
    return r


def line(pts, w=0.35, c=WHT, src="M14", **k):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_line",
        [f2(min(xs)), f2(min(ys)), f2(max(xs)), f2(max(ys))],
        src,
        points=[[f2(a), f2(b)] for a, b in pts],
        line_mm=w,
        color=c,
        **k,
    )


def shapes(a, b, c, d, what, dx=0, w=16, fill=None, col=WHT, **k):
    fs = [
        f
        for f in T.F.values()
        if f.get("pts")
        and f.get("closed")
        and (f.get("fill") or fill is False)
        and f["x0"] >= a
        and f["y0"] >= b
        and f["x1"] <= c
        and f["y1"] <= d
        and max(f["w"], f["h"]) < w
    ]
    if not fs:
        print("no shapes", what)
        return
    P.print(
        "printed_icon",
        [
            f2(min(f["x0"] for f in fs) + dx),
            f2(min(f["y0"] for f in fs)),
            f2(max(f["x1"] for f in fs) + dx),
            f2(max(f["y1"] for f in fs)),
        ],
        "M14",
        icon=what,
        outlines=[[[f2(x + dx), f2(y)] for x, y in f["pts"]] for f in fs],
        color=col,
        **k,
    )


SC = dict(level=0.1)
for dx, right in ((0, False), (DX, True)):
    e = lambda x, y: (k1(x, y)[0] + dx, k1(x, y)[1])
    for t, x, y, cap, k in (
        ("TIME", 407, 253, 2.0, SC),
        ("AUTO CUE", 417, 315, 2.0, SC),
        ("INFO", 406, 431, 2.0, SC),
        ("UTILITY", 412, 493, 2.0, SC),
        ("BACK", 1339, 243, 2.0, SC),
        ("TOP", 1329, 314, 2.0, SC),
        ("FX SELECT", 860, 599, 2.5, {}),
        ("BEAT", 401, 600, 2.5, {}),
        ("LEVEL/DEPTH", 1321, 599, 2.5, {}),
        ("TRANS", 603, 643, 2.2, {}),
        ("FLANGER", 774, 643, 2.2, {}),
        ("ECHO", 947, 643, 2.2, {}),
        ("ROLL", 1117, 643, 2.2, {}),
        ("AUTO", 206, 694, 2.5, {}),
        ("BEAT LOOP", 206, 721, 2.5, {}),
        ("TEMPO", 1518, 711, 2.5, {}),
        ("MASTER", 1516, 889, 2.5, {}),
        ("TEMPO", 1516, 917, 2.5, {}),
        ("TEMPO", 1516, 1069, 2.5, {}),
        ("0", 1416, 1345, 2.2, {}),
        ("PLAY/PAUSE", 279, 1911, 2.5, {}),
        ("REV", 465, 1807, 2.5, {}),
        ("FWD", 1254, 1807, 2.5, {}),
    ):
        word(t, e(x, y), cap, gap=0.75 if t in ("TIME", "INFO", "TOP", "BACK", "AUTO CUE", "UTILITY") else 1.1, **k)
    for j, x in enumerate((602, 774, 945, 1117)):
        q = T[("F2497", "F2498", "F2499", "F2500")[j]]
        P.print("printed_frame", [f2(q.x0 + dx), f2(q.y0), f2(q.x1 + dx), f2(q.y1)], "M14", line_mm=0.3, corner_r=0.6, color=WHT)
        P.text(str(j + 1), [f2(q.x - 0.8 + dx), f2(q.y - 1.0), f2(q.x + 0.8 + dx), f2(q.y + 1.0)], src="TOP", color=WHT)
    X = lambda v: f2(v + dx)
    P.text("±6/±10/±16/", [X(206.6), 111.4, X(221.6), 113.3], src="M14", color=WHT)
    P.print("printed_frame", [X(222.9), 111.0, X(230.6), 113.7], "M14", line_mm=0.25, corner_r=0.1, color=WHT)
    P.text("WIDE", [X(223.7), 111.5, X(229.8), 113.2], src="M14", color=WHT)
    P.text("MASTER", [X(213.6), 242.9, X(223.3), 244.8], src="M14", color="#3a322a", level=0.1)
    P.text("SYNC", [X(214.1), 252.2, X(222.9), 254.8], src="TOP", color="#62d2ff", level=1.5, note="on the key")
    P.text("MIDI", [X(35.9), 64.0, X(41.1), 66.0], src="TOP", color="#fff7ea", level=1.1, note="on the key")
    P.text("USB", [X(35.9), 81.3, X(41.0), 83.3], src="TOP", color="#fff7ea", level=1.1, note="on the key")
    P.brand([X(33.0), 46.0, X(44.0), 48.2], "TOP", "name of the DJ software on the key", level=1.1)
    for a, t, c in (
        ((33, 39, 44, 45.5), "three arcs: wireless", "#5fd0ff"),
        ((33, 56.5, 44, 63), "laptop", "#fff7ea"),
        ((33, 74, 44, 80), "USB fork", "#fff7ea"),
    ):
        shapes(*a, t, dx, 12, False, c, level=1.1, note="on the key")
    P.print(
        "printed_frame",
        [X(30.5), 36.45, X(46.4), 51.4],
        "M14",
        line_mm=0.55,
        corner_r=3.6,
        color=WHT,
        note="white line round the wireless key",
    )
    P.print("printed_box", [X(56.9), 55.66, X(71.9), 58.78], "M14", color="#d9d9db", corner_r=0.3, **SC)
    P.text("QUANTIZE", [X(57.7), 56.2, X(71.1), 58.2], src="M14", color="#141416", **SC)
    shapes(72.5, 55, 76.5, 59.5, "six-sided sign: needs analysed tracks", dx, 5, **SC)
    for a, b, y in ((57.2, 59.6, 53.35), (57.9, 60.3, 77.6), (186.9, 189.2, 53.2)):
        line([(a + dx, y), (b + dx, y)], 0.5, src="TOP", **SC)
    for a, t in (((184, 42.5, 189.5, 46.2), "bent arrow"),):
        shapes(*a, t, dx, 6, False, **SC)
    for y in (44.75, 69.1):
        P.print("printed_dots", [X(60.7), y - 0.6, X(61.9), y + 0.6], "M14", points=[[X(61.3), y]], dot_mm=0.95, color=WHT, **SC)
    P.print(
        "printed_arc",
        [X(65.515 - 9.3), 97.2, X(65.515 + 9.3), 115.8],
        "M14",
        centre=[X(65.515), 106.51],
        r_outer=9.27,
        arcs=[dict(a0=0, a1=360, w0=0.78, w1=0.78)],
        color=WHT,
    )
    for f in ("F1824", "F1825"):
        ink(P, T, [f], "M14", WHT, "arc of the LEVEL/DEPTH scale", dx=dx)
    for a, b in ((77.2, 86.8), (99.7, 110.3), (123.2, 133.8), (146.8, 157.3), (170.4, 180.8)):
        line([(a + dx, 106.5), (b + dx, 106.5)], 0.4)
    line([(86.8 + dx, 95.9), (86.8 + dx, 94.3), (87.4 + dx, 93.8), (116.8 + dx, 93.8)], 0.35, src="TOP")
    line([(139.5 + dx, 93.8), (169.5 + dx, 93.8), (170.3 + dx, 94.3), (170.3 + dx, 95.9)], 0.35, src="TOP")
    ink(P, T, ["F2501"], "M14", WHT, "thin line under the effect keys", dx=dx)
    for f in ("F182", "F184", "F190", "F194"):
        q = T[f]
        line([(q.x - 1.9 + dx, q.y), (q.x + 1.9 + dx, q.y)], 0.75, "#62d2ff", level=1.5, note="bar on the key")
    o = T.F["F961"]["pts"]
    P.print(
        "printed_line",
        [X(T["F961"].x0), f2(T["F961"].y0), X(T["F961"].x1), f2(T["F961"].y1)],
        "M14",
        points=[[X(x), f2(y)] for x, y in o + o[:1]],
        line_mm=0.4,
        color=WHT,
        note="line round both keys",
    )
    for t, cx, cy, w, h, a, c in (
        ("SAMPLE", 74.2, 130.2, 11.6, 2.5, -36, "#62d2ff"),
        ("LAUNCH", 76.4, 132.9, 11.6, 2.5, -36, "#62d2ff"),
        ("JOG", 59.0, 145.0, 6.0, 2.4, -52, "#ff7f76"),
        ("DRUM", 61.7, 147.2, 8.4, 2.4, -52, "#ff7f76"),
    ):
        ca, sa = abs(math.cos(math.radians(a))), abs(math.sin(math.radians(a)))
        bw, bh = w * ca + h * sa, w * sa + h * ca
        P.text(
            t,
            [X(cx - bw / 2), f2(cy - bh / 2), X(cx + bw / 2), f2(cy + bh / 2)],
            src="TOP",
            color=c,
            rotate_deg=a,
            height_mm=h,
            level=1.5,
            note="on the key",
        )
    a, w, h, cx, cy = -43, 9.0, 2.3, 69.2, 123.3
    s_ = math.sin(math.radians(43))
    bw = bh = (w + h) * s_
    P.text(
        "BANK",
        [X(cx - bw / 2), f2(cy - bh / 2), X(cx + bw / 2), f2(cy + bh / 2)],
        src="TOP",
        color=WHT,
        rotate_deg=a,
        height_mm=h,
    )
    line([(63.2 + dx, 128.3), (64.9 + dx, 126.7)], 0.6, src="TOP")
    ink(P, T, ["F1701"], "M14", "#d9d9db", "light field along the jog with two arrows", dx=dx)
    P.print(
        "printed_arc_text",
        [X(171), 137, X(189), 156],
        "M14",
        text="SEARCH",
        centre=[X(JC[0]), f2(JC[1])],
        r_mm=72.7,
        from_deg=38.0,
        to_deg=52.3,
        size_mm=2.5,
        color="#232325",
    )
    for a0, t in ((35.4, "−"), (54.6, "+")):
        r_ = 73.9
        x, y = JC[0] + r_ * math.sin(math.radians(a0)), JC[1] - r_ * math.cos(math.radians(a0))
        P.text(t, [X(x - 0.9), f2(y - 0.9), X(x + 0.9), f2(y + 0.9)], src="M14", color="#232325")
    for f in ("F1802", "F1804"):
        ink(P, T, [f], "M14", WHT, "thin arrow along the jog", dx=dx)
    line([(72.0 + dx, 254.1), (74.4 + dx, 254.1)], 0.4)
    line([(182.6 + dx, 254.0), (185.0 + dx, 254.0)], 0.4)
    line([(183.8 + dx, 252.8), (183.8 + dx, 255.2)], 0.4)
    for q, r_ in (("F158", 8.2), ("F31", 13.95), ("F30", 15.75)):
        P.print(
            "printed_arc",
            [X(T[q].x - r_), f2(T[q].y - r_), X(T[q].x + r_), f2(T[q].y + r_)],
            "TOP",
            centre=[X(T[q].x), f2(T[q].y)],
            r_outer=r_,
            arcs=[dict(a0=0, a1=360, w0=0.5, w1=0.5)],
            color=WHT,
            note="white ring round the key",
        )
    q = T["F160"]
    P.print("printed_box", [X(q.x0), f2(q.y0), X(q.x1), f2(q.y1)], "M14", color="#1b1b1d", corner_r=0.2, level=1.4)
    P.text("SHIFT", [X(q.x0 + 0.7), f2(q.y0 + 0.5), X(q.x1 - 0.7), f2(q.y1 - 0.5)], src="M14", color="#d8d9db", level=1.4)
    P.text("CUE", [X(32.5), 210.2, X(41.2), 213.0], src="TOP", color="#1b1b1d", level=1.5)
    shapes(42.5, 250.5, 54, 257, "play arrow, stroke, two bars", dx, 6, False, "#1b1b1d", level=1.5)
    q = T["F157"]
    P.print("printed_box", [X(q.x0), f2(q.y0), X(q.x1), f2(q.y1)], "M14", color="#d9d9db", corner_r=0.2)
    shapes(35, 226.3, 39, 228.8, "back to the start", dx, 4, False, "#1b1b1d")
    # tempo scale
    for i in range(31):
        y = 164.75 + 59.66 * i / 30
        L5 = i % 5 == 0
        h0, h1 = (210.15, 226.8) if L5 else (211.0, 225.95)
        for u, v in ((h0, 216.5), (220.4, h1)):
            line([(u + dx, y), (v + dx, y)], 0.5 if i % 15 == 0 else 0.35)
    P.print(
        "printed_dots",
        [X(205.3), 167, X(206.5), 222.5],
        "TOP",
        points=[[X(205.9), f2(168.7 + 1.99 * i)] for i in range(27) if abs(168.7 + 1.99 * i - 194.55) > 2.6],
        dot_mm=0.5,
        color=WHT,
    )
    line([(204.7 + dx, 164.75), (207.1 + dx, 164.75)], 0.45, src="TOP")
    line([(204.7 + dx, 224.4), (207.1 + dx, 224.4)], 0.45, src="TOP")
    line([(205.9 + dx, 223.2), (205.9 + dx, 225.6)], 0.45, src="TOP")
    P.brand([X(206.5), 261.0, X(230.0), 265.2], "TOP", "logo of the DJ software")
    # display picture
    LC = dict(level=0.17, note="lit picture, drawn as an example")
    PB = "#bfe6ff"
    for t, x0, y0, x1, y1 in (
        ("REMAIN", 97.0, 52.9, 106.8, 55.2),
        ("01:39:92" if right else "01:46:20", 109.0, 52.6, 136.6, 59.0),
        ("-", 138.6, 54.6, 141.0, 55.3),
        ("0.25" if right else "0.02", 144.0, 52.8, 153.0, 56.4),
        ("%", 155.1, 52.3, 157.1, 54.1),
        ("126.6", 141.4, 58.3, 152.4, 62.0),
        ("±10" if right else "± 6", 155.0, 57.4, 160.9, 59.6),
        ("BPM", 155.0, 60.8, 161.2, 63.0),
    ) + (
        (
            ("LOOP", 129.0, 66.0, 135.5, 68.0),
            ("4", 140.0, 65.6, 142.0, 69.0),
            ("FX", 147.5, 66.0, 151.5, 68.0),
            ("16", 155.5, 65.6, 159.0, 69.0),
        )
        if right
        else (("A.CUE", 98.0, 57.2, 105.8, 59.2), ("Track title", 102.0, 64.7, 130.0, 69.2))
    ):
        P.text(t, [X(x0), y0, X(x1), y1], src="TOP", color=PB, **LC)
    P.print("printed_frame", [X(140.2), 57.1, X(153.6), 63.2], "TOP", line_mm=0.3, corner_r=0.1, color=PB, **LC)
    line([(108.7 + dx, 60.2), (108.7 + dx, 62.5), (137.0 + dx, 62.5), (137.0 + dx, 60.2)], 0.3, PB, "TOP", **LC)
    P.print("printed_box", [X(117.5), 60.3, X(136.4), 61.8], "TOP", color=PB, **LC)
word("STANDBY/ON", k1(256, 143), 2.3)
word("WPS", k1(477, 142), 2.3)
word("PHONES", k1(482, 1953), 2.0)
line([(76.3, 281.3), (76.3, 283.0)], 0.3, src="TOP")
shapes(28, 27.3, 34.5, 30.6, "short bar and power sign", 0, 4, False)
line([(68.6, 28.9), (71.0, 28.9)], 0.5)
P.print("printed_frame", [39.75, 21.6, 49.85, 26.3], "TOP", line_mm=0.5, corner_r=2.3, color=WHT)
word("WIRELESS DJ SYSTEM", k4(1063, 155), 2.2)
P.text("MP3/AAC", [575.6, 67.8, 592.3, 71.6], src="TOP", color=WHT, italic=True)
P.text("WAV/AIFF", [575.0, 73.2, 592.6, 77.0], src="TOP", color=WHT, italic=True)
P.brand([475.0, 28.0, 511.0, 34.8], "TOP", "logo of the DJ software")
P.brand([558.5, 28.3, 594.5, 33.9], "TOP", "product name: write the neutral name of your model here")
P.brand([97.5, 21.9, 111.0, 30.6], "TOP", "wireless certification logo")
P.brand([34.5, 6.5, 83.0, 14.0], "TOP", "maker logo", level=-4.0)
ON = dict(level=1.0, note="on the key")
for t, xy, c in (
    ("USB", k1(1520, 336), WHT),
    ("STOP", k1(1520, 358), WHT),
    ("MASTER", k1(1521, 486), "#c8503f"),
    ("REC", k1(1521, 508), "#c8503f"),
):
    word(t, xy, 2.3, c, **ON)
line([(217.5, 53.9), (219.4, 53.9)], 0.5, **ON)
P.print(
    "printed_frame",
    [f2(T["F963"].x0 + 0.2), f2(T["F963"].y0 + 0.2), f2(T["F963"].x1 - 0.2), f2(T["F963"].y1 - 0.2)],
    "TOP",
    line_mm=0.8,
    corner_r=2.5,
    color=WHT,
    **ON,
)
line([(218.5, 42.6), (218.5, 46.3)], 0.5, src="TOP")
line([(218.5, 64.1), (218.5, 67.4)], 0.5, src="TOP")
# mixer
for t, x, y, cap in (
    ("DECK1", 89, 117, 2.0),
    ("PHONO1/", 144, 102, 2.0),
    ("LINE1", 141, 117, 2.0),
    ("DECK2", 689, 117, 2.0),
    ("PHONO2/", 740, 102, 2.0),
    ("LINE2", 738, 117, 2.0),
    ("TRIM", 284, 97, 2.5),
    ("TRIM", 548, 97, 2.5),
    ("MASTER", 416, 141, 2.5),
    ("LEVEL", 416, 160, 2.5),
    ("HEADPHONES", 117, 250, 2.5),
    ("MIXING", 117, 290, 2.5),
    ("CUE", 76, 407, 2.1),
    ("MASTER", 148, 407, 2.1),
    ("LEVEL", 118, 427, 2.5),
    ("0", 151, 542, 2.1),
    ("HI", 284, 222, 2.5),
    ("HI", 548, 222, 2.5),
    ("MID", 284, 357, 2.5),
    ("MID", 548, 357, 2.5),
    ("LOW", 284, 493, 2.5),
    ("LOW", 548, 493, 2.5),
    ("FILTER", 284, 629, 2.5),
    ("FILTER", 548, 629, 2.5),
    ("MASTER", 417, 591, 2.5),
    ("AUTO MIX", 416, 703, 2.5),
    ("CH1", 81, 590, 2.5),
    ("CH2", 155, 590, 2.5),
    ("CROSS F.", 418, 1061, 2.5),
    ("CURVE", 415, 1079, 2.5),
    ("THRU", 378, 1177, 2.1),
    ("MIC", 713, 250, 2.5),
    ("LEVEL", 714, 292, 2.5),
    ("EQ", 714, 425, 2.5),
    ("0", 746, 406, 2.1),
    ("LOW", 675, 541, 2.1),
    ("HI", 751, 541, 2.1),
    ("ON/OFF", 713, 588, 2.5),
):
    word(t, k2(x, y), cap)
for t, x, y, cap in (("CH1", 287, 790, 4.2), ("CH2", 549, 790, 4.2)):
    word(t, k2(x, y), cap, gap=0.6)
for cx, y in (
    (284.95, 57.6),
    (337.85, 57.6),
    (284.95, 84.6),
    (337.85, 84.6),
    (284.95, 111.7),
    (337.85, 111.7),
    (284.95, 32.3 + 20.0),
    (337.85, 52.3),
):
    yy = y + 20.2 if y != 52.3 else 52.4
    P.text("+9", [f2(cx + 5.4), f2(yy - 1.05), f2(cx + 9.3), f2(yy + 1.05)], src="TOP", color=WHT)
    P.text("−∞", [f2(cx - 10.4), f2(yy - 0.95), f2(cx - 4.9), f2(yy + 0.95)], src="TOP", color=WHT)
for cx, yy in ((251.5, 118.3), (371.5, 91.3)):
    P.text("−∞", [f2(cx - 10.4), f2(yy - 0.95), f2(cx - 4.9), f2(yy + 0.95)], src="TOP", color=WHT)
word("MIC", k2(713, 620), 2.4, "#fff7ea", level=1.5, note="on the key")
word("LEVEL", k2(416, 560), 2.5, level=0.15)
for f in ("F995", "F998"):
    q = T[f]
    line([(q.x - 1.9, q.y), (q.x + 1.9, q.y)], 0.75, "#62d2ff", level=1.5, note="bar on the key")
for a in ((241.5, 132, 246.5, 137.2), (256.5, 132, 261.5, 137.2)):
    shapes(*a, "headphones", 0, 4.9, False, "#fff7ea", level=1.5, note="on the key")
pol = lambda cx, cy, r, a: [f2(cx + r * math.sin(math.radians(a))), f2(cy - r * math.cos(math.radians(a)))]
for f, t in KNOBS:
    x, y = T[f].x, T[f].y
    if t == "FILTER":
        continue
    bar = t in ("HI", "MID", "LOW", "MIXING", "EQ")
    pts = [pol(x, y, 9.25, a) for a in range(-120, 121, 30) if a or not bar]
    P.print("printed_dots", [f2(x - 9.8), f2(y - 9.8), f2(x + 9.8), f2(y + 9.8)], "M14", points=pts, dot_mm=1.0, color=WHT)
    P.print(
        "printed_lines",
        [f2(x - 6), f2(y - 10.2), f2(x + 6), f2(y + 10.4)],
        "M14",
        points=[pol(x, y, 6.4, a) + pol(x, y, 9.9, a) for a in ((0, -150, 150) if bar else (-150, 150))],
        line_mm=0.65,
        color=WHT,
    )
for f in ("F1921", "F1922", "F1963", "F1964"):
    ink(P, T, [f], "M14", WHT, "bold arc round the FILTER knob")
for x in (266.65, 356.3):
    line([(x, 59.0 if x > 300 else 59.5), (x, 177)], 0.55)
    line([(x, 228.2), (x, 262.5)], 0.55)
for a in ((245, 33.5, 259, 37.5), (365, 33.5, 380, 37.5)):
    shapes(*a, "two dots with bent lines to the words", 0, 4, False)
for a, b in ((271.2, 278.3), (292.4, 299.6), (324.0, 331.1), (345.3, 352.4)):
    P.print("printed_box", [a, 166.9, b, 168.8], "TOP", color=WHT)
for x in (285.0, 338.0):
    for i in range(11):
        y = 180.6 + 4.365 * i
        for u, v in ((-12.9, -1.8), (1.8, 12.9)):
            line([(x + u, y), (x + v, y)], 0.7 if i in (0, 10) else 0.45)
for i in range(11):
    for x in (266.8, 355.7):
        q = 1.0 if i else 1.7
        P.text(str(10 - i), [f2(x - q), f2(179.55 + 4.365 * i), f2(x + q), f2(181.65 + 4.365 * i)], src="TOP", color=WHT)
shapes(304, 241.5, 320, 247, "three dots, bent lines and two curve signs", 0, 5, False)
for i in range(11):
    x = 289.4 + 4.365 * i
    w = 1.0 if i in (0, 10) else 0.45
    for u, v in ((250.0, 260.7), (264.4, 275.0)):
        line([(x, u), (x, v)], w)
shapes(278, 259, 283, 266, "angle sign to the left", 0, 5, False)
shapes(340, 259, 346, 266, "angle sign to the right", 0, 5, False)
# rear words, x and z off the rear photo: 9.5 px per mm at the panel, x = 454.6 at 1637 px
rx, rz = (lambda p: 454.6 - (p - 1641) / 9.47), (lambda p: 19.2 - (p - 572) / 9.47)


def rt(t, x0, y0, x1, y1, c=WHT, **k):
    P.text(t, [f2(rx(x1)), f2(rz(y1)), f2(rx(x0)), f2(rz(y0))], src="REAR", face="rear", color=c, level=-RYW, **k)


P.text(
    "PHONES",
    [86.5, 19.2, 98.5, 21.4],
    src="FRONT",
    face="front",
    color="#242426",
    level=-10.5,
    note="raised letters of the same colour between the two sockets",
)
for q in (
    ("12 V", 1510, 478, 1555, 500),
    ("DC IN", 1420, 660, 1510, 685),
    ("USB", 1601, 660, 1670, 685),
    ("MASTER OUT 2", 1888, 660, 2132, 685),
    ("R", 1868, 628, 1884, 648),
    ("L", 2132, 628, 2144, 648),
    ("MASTER", 2190, 660, 2328, 685),
    ("OUT 1 (TRS)", 2345, 660, 2528, 685),
    ("R", 2190, 628, 2206, 648),
    ("L", 2504, 628, 2516, 648),
    ("LINE", 2578, 634, 2636, 656),
    ("PHONO", 2650, 634, 2738, 656),
    ("PHONO2/LINE2", 2756, 660, 3012, 685),
    ("R", 2750, 628, 2766, 648),
    ("L", 3002, 628, 3014, 648),
    ("LINE", 3102, 634, 3160, 656),
    ("PHONO", 3174, 634, 3262, 656),
    ("PHONO1/LINE1", 3281, 660, 3532, 685),
    ("R", 3274, 628, 3290, 648),
    ("L", 3522, 628, 3534, 648),
    ("SIGNAL", 3712, 492, 3806, 514),
    ("GND", 3730, 520, 3786, 542),
    ("−∞dB", 4220, 628, 4308, 648),
    ("0dB", 4362, 628, 4410, 648),
    ("MIC ATT.", 4268, 660, 4400, 685),
    ("MIC", 4475, 660, 4536, 685),
):
    rt(*q)
P.print(
    "printed_arc",
    [f2(171.1 - 5.7), 13.5, f2(171.1 + 5.7), 24.9],
    "M10",
    face="rear",
    centre=[171.1, 19.2],
    r_outer=5.6,
    arcs=[dict(a0=-150, a1=150, w0=0.5, w1=1.0)],
    color=WHT,
    level=-RYW,
)
P.print(
    "printed_frame",
    [f2(rx(5020)), f2(rz(634)), f2(rx(4692)), f2(rz(478))],
    "REAR",
    face="rear",
    line_mm=0.3,
    color=WHT,
    level=-RYW,
    note="type plate: put your own data here",
)
P.brand([f2(rx(4960)), f2(rz(520)), f2(rx(4752)), f2(rz(488))], "REAR", "maker logo on the type plate", face="rear", level=-RYW)
P.brand([392, 15.5, 486, 28.5], "FRONT", "maker logo on the front wall", face="front")
P.text("WIRELESS DJ SYSTEM", [297, 15.9, 337, 18.3], src="FRONT", face="front", color="#c9c9cb")
P.brand([341, 15.9, 378, 21.1], "FRONT", "product name on the front wall", face="front")

# ==== 7. CAMERAS, GAPS, BRIEF
for k, f in (("RIGHT", "cam-right"), ("LEFT", "cam-left"), ("ANGLE5", "cam-5")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "How deep the socket panel sits inside the rear wall (taken as 15 mm behind the clear edge) and how the case walls run under the clear edge were estimated from angled photos.",
    "The underside was only seen on one slanted sale photo of a white unit: feet, screws and rings are placed from it within about 4 mm.",
    "Both ends were only seen on slanted photos of the white unit; the side outline comes from the rear drawing, the front wall fits the same curve on a solved photo, the rear wall was given the same.",
    "The manual draws some mixer knobs smaller than every photo shows them; the photos were followed.",
]
P.brief = dict(
    summary="Slim two-deck all-in-one system: matt black top on a clear edge plate that widens at the rear left, bowed ends, two low silver jogs with lit rings, two blue dot matrix displays, a brushed mixer plate with 15 identical knobs.",
    start_from="Everything on the top is its own; sockets and fader caps come from the DDJ-RZX packet.",
    new_shapes=[
        "Case with bowed ends that narrows toward the underside.",
        "Clear edge plate with a leaning side.",
        "Low jog ring with eight long hollows and small ridges.",
        "Two keys in a bent field along the jog.",
    ],
)
P.play = [
    "Choose a source for each deck: wireless, computer or USB.",
    "PLAY/PAUSE, CUE, SHIFT: transport.",
    "Jog: scratch on the plate, nudge at the edge, play sounds with JOG DRUM.",
    "FX SELECT keys with BEAT and LEVEL/DEPTH: effects; AUTO BEAT LOOP dial: loops.",
    "TEMPO slider, range key and MASTER TEMPO.",
    "Mixer: TRIM, HI, MID, LOW, FILTER, channel faders, crossfader with its curve switch.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
