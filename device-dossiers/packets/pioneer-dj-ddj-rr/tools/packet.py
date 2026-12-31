"""Pioneer DJ DDJ-RR packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

Scale: every drawing of the manual is drawn to the published width of 553 mm. x and y of a piece come from the top view (M7), heights and side
outlines from the rear and the front view (M12R, M12F). The straight top render (TOPR) laid flat on the panel agrees with the top view within
0.07 mm (median of 74 places). Known exception: the CH 1 column of the mixer. On the unit it stands 0.27 mm further to the right than drawn,
and its EQ bracket and fader numbers stand on its left side (DX1, column 1 below)."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

P = Packet("pioneer-dj-ddj-rr", raw=os.environ.get("RAW", "/home/user/raw/pioneer-dj-ddj-rr"), kit=KIT)
M, Q, SV = "manual/DDJ-RR_DRI1367B_manual.pdf", "manual/DDJ-RR_DRH1362B_quickstart-manual.pdf", "service/DDJRR.pdf"
P.source("M7", M, page=7, title="Operating instructions p.7: top view drawing of the whole unit", tag="drw", tol=0.2)
P.source("M8", M, page=8, title="Operating instructions p.8: deck section, what each control does")
P.source("M10", M, page=10, title="Operating instructions p.10: mixer section, what each control does")
P.source("M11", M, page=11, title="Operating instructions p.11: effect section and the light in the jog")
P.source("M12R", M, page=12, title="Operating instructions p.12: rear view drawing", tag="drw", tol=0.15)
P.source(
    "M12F",
    M,
    page=12,
    title="Operating instructions p.12: front view drawing",
    tag="drw",
    tol=0.2,
    note="same page as the rear view",
)
P.source("Q10", Q, page=10, title="Quick start guide p.10: effect section drawing")
P.source("Q16", Q, page=16, title="Quick start guide p.16: specifications")
P.source(
    "SM53",
    SV,
    page=3,
    title="Service manual p.53: exploded view of the outside, with a sketch of the underside",
    tag="drw",
    tol=4,
)
P.source("SM54", SV, page=4, title="Service manual p.54: parts list to p.53")
P.source("SM55", SV, page=5, title="Service manual p.55: exploded view of the control panel with every key, seen from below")
P.source("SM56", SV, page=6, title="Service manual p.56: parts list to p.55")
P.source("TOPR", "pioneerdj_ddj-rr_1.png", title="Maker render, straight from above, 3563 px", tag="photo", tol=0.2)
P.source("HERO", "pioneerdj_ddj-rr_2.png", title="Maker render, three-quarter view, 3500 px", tag="photo", tol=0.3)
P.source("FRONT", "pioneerdj_ddj-rr_3.png", title="Maker render, straight front view, 3500 px", tag="photo", tol=0.2)
P.source("REAR", "pioneerdj_ddj-rr_4.png", title="Maker render, straight rear view, 3500 px", tag="photo", tol=0.2)
for k, f, t in (
    ("PADS", "1FDF21C4", "pads and mode keys at an angle"),
    ("SEQ", "E1DC1F3A", "sequencer and loop keys from above"),
    ("FXA", "86A2D6F0", "effect knobs at an angle"),
    ("FXS", "5D8DDA05", "effect section from above"),
    ("METER", "85DF5F6C", "level window from above"),
    ("RBOOTH", "902A39A5", "BOOTH and MASTER sockets at the rear"),
    ("RCH", "56830C6A", "rear wall from BOOTH to CH 1"),
    ("RMIC", "815087C2", "MIC, USB and DC sockets at the rear"),
    ("WHOLE", "FBD0B623", "the whole unit, three-quarter view"),
    ("NIGHT", "108E8A5B", "news picture: two units in the dark, keys and pads lit"),
):
    P.source(k, next(r["file"] for r in P.saved if f in r["file"]), title="Maker picture, " + t)
P.source(
    "SR2",
    "i-img1080x1080-17943085655880tyrft.jpg",
    title="Photo of a used sister unit DDJ-SR2, switched off. Pads, keys, knobs, caps, jog dial, ring, feet and hook have the same part numbers as here",
)
for k, f, t in (
    ("UREAR", "89811ab2", "rear wall from the security slot to CH 1, no cables"),
    ("UREAR2", "c06400aa", "rear wall from CH 1 to the STANDBY/ON key"),
    ("UFRONT", "787c425e", "front wall with the headphones sockets, and the pads"),
    ("UTOP", "4a94bcb9", "right half from above, daylight, only LOAD lit"),
    ("UMIX", "99ddc20a", "mixer from close by, daylight"),
    ("UANG", "96026f22", "whole unit from behind at an angle, with cables"),
    ("UPLUGS", "feb0ade5", "rear wall at an angle with XLR plugs in place"),
    ("ULIT", "d18e5d53", "whole unit from above, lit"),
    ("UTOP2", "5d94bd9f", "whole unit from above, switched off"),
):
    P.source(k, next(r["file"] for r in P.saved if f in r["file"]), title="Photo of a used DDJ-RR: " + t, tag="photo", tol=0.8)
T, F, R = P.drawing("work/top.json", "M7"), P.drawing("work/front.json", "M12F"), P.drawing("work/rear.json", "M12R")
rear = lambda v, how, tol=0.15: drw(v, "M12R", how, tol)
front = lambda v, how, tol=0.2: drw(v, "M12F", how, tol)
top = lambda v, how, tol=0.2: drw(v, "M7", how, tol)
seen = lambda v, how, tol=0.2: photo(v, "TOPR", how, tol)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(553.0, "Q16"), T["F0"].h
H, FOOT = front(44.69, "F0: top edge of the case"), front(1.70, "F0: lowest line of the case above the desk", 0.15)
MX, MY = float(W) / 2, float(D) / 2
DX = T["F650"].x - T["F2068"].x  # the right deck repeats the left one, 333.76 mm further right
DX1 = photo(0.27, "TOPR", "the CH 1 column on the straight render against the drawing, mean of knobs, keys and words", 0.1)
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-RR",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2016, "NIGHT", "news page of the maker, 2016"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=T["F0"].r,
    published=dict(
        width_mm=W,
        depth_mm=pub(334.5, "Q16", "with the cord hook at the rear and the knobs at the front"),
        height_mm=pub(65.1, "Q16", "desk to the pointer of the highest knobs"),
        weight_kg=pub(3.7, "Q16"),
    ),
    measured=dict(
        overall_height_mm=H + rear(20.40, "pointer of the EQ and FX knobs"),
        overall_depth_mm=T["F0"].h + top(7.27, "cord hook, F22") + top(6.76, "headphones level knob, F3"),
        wall_thickness_mm=drw(2.4, "SM53", "double line round the underside sketch", 0.5),
        end_shape=dict(
            top_edge_x_mm=front(3.1, "F0"),
            widest_at_z_mm=front(20.3, "F0", 0.3),
            cut_away_from_z_mm=front(17.1, "F0", 0.3),
            cut_away_to_x_mm=front(28.45, "F0", 0.3),
            note="seen from the front: the ends lean out by 3.1 mm from the top edge down to z 20.3; from z 17.1 the lower corner is cut away at 33 degrees to x 28.45",
        ),
    ),
    feet=dict(
        count=6,
        shape="square rubber pad 10.6 mm with a small round dome",
        note="four near the corners, two in the middle one behind the other",
    ),
    engine=dict(
        body_color="#2b2b2c",
        face_color="#101011",
        top_color="#19191a",
        legend_color="#e4e4e4",
        legend_dim_color="#cfcfcf",
        top_roughness=0.38,
        top_metalness=0.75,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="aluminium sheet (the quick start guide of the sister unit DDJ-SR2 says so), black, brushed",
        finish="hairlines run left to right; the bare edge shines as a thin line all round and round every round key",
        color="#19191a",
        src="TOPR",
    ),
    dict(
        part="upper case (control panel DNK6603)",
        material="ABS (est)",
        finish="fine matt grain on the rim, the ends and the frame of the walls; front and rear carry a smooth sunk field",
        color="#2b2b2c",
        src="HERO",
    ),
    dict(
        part="bottom tray (chassis DNK6602)",
        material="ABS (marked on the part in the exploded view)",
        finish="black, only seen from below and as the cut-away lower corners",
        color="#1b1b1c",
        src="SM53",
    ),
    dict(part="jog plate", material="aluminium sheet", finish="spun, dark grey", color="#4a4a4b", src="TOPR"),
]
P.specs = dict(
    power="power supply 12 V DC, 2 A; or USB bus power with limits",
    pads="16 rubber pads with RGB light",
    software="rekordbox dj",
    weight_kg=pub(3.7, "Q16"),
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MASTER 1 out, XLR pair", count=1),
    dict(panel="rear", what="MASTER 2 out, RCA pair", count=1),
    dict(panel="rear", what="BOOTH out, 6.35 mm TRS jack pair", count=1),
    dict(panel="rear", what="CH 1 and CH 2 in, RCA pairs, line or phono", count=2),
    dict(panel="rear", what="MIC in, 6.35 mm jack", count=1),
    dict(panel="rear", what="DC IN 12 V", count=1),
    dict(panel="rear", what="earth terminal", count=1),
    dict(panel="front", what="PHONES, 6.35 mm jack and 3.5 mm jack", count=2),
]
P.check("overall height: case + EQ knob", H + 20.40, 65.1, "Q16", 0.5)
P.check("overall depth: case + cord hook + front knob", float(D) + 7.27 + 6.76, 334.5, "Q16", 0.5)
P.check("distance of the two jogs: top view against rear view", 333.76, 333.8, "M12R", 0.3)
P.check("width of the front drawing", float(F["F0"].w), 553.0, "Q16", 0.3)
P.check("width of the rear drawing", float(R["F0"].w), 553.0, "Q16", 0.3)

# ---- helpers for the shapes ------------------------------------------------------------------------------------------------
KEYH = rear(1.50, "top line of every key row above the top face")


def solids(*q, src="M7+M12R", tol=0.2, kind="solids", base="top face", **k):
    return dict(kind=kind, solids=plain(list(q)), base=base, c="drw", src=src, tol=tol, **plain(k))


def body(w, d, r, colour, h=1.5, edge=0.5, at=(0, 0), low=-1.6, **k):
    return dict(
        inset=[[0, low], [0, h - edge], [edge, h]], w=w, d=d, r=max(float(r), 0.3), colour=colour, at=[at[0], at[1], 0], **k
    )


def tile(w, d, h, colour="#0b0b0d", r=0.25, at=(0, 0), **k):
    return dict(box=[w, d, 0.07], r=r, colour=colour, at=[at[0], at[1], h - 0.03], **k)


def moved(s, dx=0.0, dy=0.0):
    d = dict(s.d)
    d.pop("pts", None)
    for k, v in (("x", dx), ("x0", dx), ("x1", dx), ("y", dy), ("y0", dy), ("y1", dy)):
        if k in d:
            d[k] = d[k] + float(v)
    return Shape(d, s.src, s.tag, s.tol, s.name + (f"+{float(dx):.2f}" if dx else ""))


OFF = "Off, the body is milky white see-through plastic; the printed top is black with light grey letters (single keys on the shop photos). The colour comes only from the light."

# ---- the case pieces -------------------------------------------------------------------------------------------------------
LEFT = [
    (-248.0, 1.70),
    (-250.9, 2.10),
    (-253.4, 3.30),
    (-274.8, 17.1),
    (-276.1, 18.7),
    (-276.38, 20.3),
    (-274.34, 43.8),
    (-273.3, 44.69),
]  # F0 of the front view, x from the middle
both = lambda L: L + [(-x, z) for x, z in L[::-1]]
SIDE = both([(-159.4, 1.70), (-160.0, 2.3), (-160.0, 43.75), (-159.7, 44.4), (-159.05, 44.69)])  # rounded edge of the rim
field = lambda L: both([(round(x - 276.42, 2), z) for x, z in L])
REARF = [
    field([(28.5, 5.85), (24.6, 7.2), (5.45, 19.53), (4.33, 21.81), (5.77, 38.3), (6.3, 39.9), (8.22, 40.54)]),
    field([(28.3, 6.5), (26.48, 6.79), (5.8, 20.07), (4.98, 21.75), (6.43, 38.25), (6.9, 39.5), (8.22, 39.89)]),
    field([(28.2, 7.5), (26.97, 7.67), (6.46, 20.87), (6.01, 21.78), (7.43, 37.98), (7.6, 38.6), (8.4, 38.87)]),
]
FRONTF = [
    field([(28.0, 6.87), (26.42, 7.25), (6.5, 20.06), (5.39, 22.32), (6.71, 37.3), (7.3, 38.9), (9.1, 39.54)]),
    field([(28.2, 7.5), (26.76, 7.78), (6.84, 20.6), (6.01, 22.26), (7.33, 37.25), (7.9, 38.5), (9.1, 38.91)]),
    field([(28.3, 8.33), (27.22, 8.49), (7.27, 21.3), (6.82, 22.2), (8.13, 37.2), (8.4, 37.7), (9.1, 38.08)]),
]
SINK = 0.8  # depth of both wall fields (est)
STEPS = (0.15, 0.45, SINK)
circ = lambda x, z, r, n=48: [
    [round(x + r * math.cos(2 * math.pi * i / n), 3), round(z + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]


def rrect(x0, z0, x1, z1, r, n=6):
    """rounded rectangle as a list of points"""
    out = []
    for cx, cz, a0 in ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180), (x1 - r, z0 + r, 270)):
        out += [
            [
                round(cx + r * math.cos(math.radians(a0 + 90 * i / n)), 3),
                round(cz + r * math.sin(math.radians(a0 + 90 * i / n)), 3),
            ]
            for i in range(n + 1)
        ]
    return out


ring_xy = lambda cx, cy, r, n=40: circ(cx, cy, r, n)
USBO = [
    [-4.22, 3.89],
    [4.22, 3.89],
    [4.22, -1.73],
    [2.06, -3.89],
    [-2.06, -3.89],
    [-4.22, -1.73],
]  # F4 of the rear drawing: two corners cut off at the top (own y points down)


def hull(P):
    P = sorted(map(tuple, P))

    def chain(Q):
        out = []
        for q in Q:
            while (
                len(out) > 1
                and (out[-1][0] - out[-2][0]) * (q[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (q[0] - out[-2][0]) <= 0
            ):
                out.pop()
            out.append(q)
        return out[:-1]

    return [list(q) for q in chain(P) + chain(P[::-1])]


def wallcut(pts, deep, face="rear"):
    return dict(
        pts=[[round(float(a) - MX, 3), round(float(b), 3)] for a, b in pts],
        d=2 * deep,
        at=[0, -MY if face == "rear" else MY, 0],
        cut=True,
    )


RCAX = (R["F11"].x, R["F12"].x, R["F13"].x)
PINS = ((335.0, 14.70), (360.99, 14.70), (354.79, 34.49), (380.78, 34.49))
XX = (344.89, 370.88)
XZ = 24.6  # screws and middles of the XLR pair, rear drawing
XLRCUT = (
    [circ(c, XZ, 12.55, 72) for c in XX]
    + [hull(circ(x, z, 3.86, 24) + circ(c, XZ, 6.0, 24)) for (x, z), c in zip(PINS, (344.89, 370.88, 344.89, 370.88))]
    + [hull(circ(360.99, 14.7, 3.0, 16) + circ(354.79, 34.49, 3.0, 16))]
)
USBCUT = hull(rrect(131.96, 10.63, 146.99, 24.66, 1.0)), circ(139.47, 25.69, 3.04, 32)
HOLES_R = (
    [wallcut(simplify(R[i].pts, 0.05), 6) for i in ("F11", "F12", "F13")]
    + [wallcut(q, 3.4) for q in XLRCUT]
    + [wallcut(circ(c, XZ, 9.0), 15) for c in XX]
    + [wallcut(rrect(c - 4.5, 34.5, c + 4.5, 37.99, 0.9), 1.9) for c in XX]
    + [wallcut(q, 9) for q in USBCUT]
)
HOLES_R += [wallcut(circ(x, 18.6, 8.07), 8) for x in (173.96, 443.36, 473.35)] + [
    wallcut(circ(109.48, 18.6, 6.7), 10),
    wallcut(circ(276.42, 29.69, 8.07), 3.4),
    wallcut(rrect(35.75, 11.45, 52.25, 23.75, 0.8), 8),
    wallcut(rrect(495.7, 14.3, 499.2, 21.6, 0.6), 5),
]
HOLES_R += [wallcut(rrect(*[float(v) for v in R[i].rect], 1.1), 4) for i in ("F9", "F10")]
HOLES_F = [
    wallcut(circ(x, 18.6, r), deep, "front")
    for x, r, deep in ((193.45, 8.1, 12), (359.35, 8.1, 12), (124.5, 5.6, 8), (154.45, 3.8, 7))
]
P.part(
    "upper_case",
    "Upper case: rim and four walls in one piece",
    "chassis",
    dict(w=W, d=D, h=H),
    dims=dict(
        pocket_w=photo(546.2, "TOPR", "black gap round the plate", 0.5),
        pocket_d=photo(317.3, "TOPR", "black gap round the plate", 0.5),
        pocket_depth=est(2.0, "a plate of about 1 mm on double-sided tape, level with the rim", 0.8),
        rim_edge_r=photo(1.0, "HERO", "round edge of the rim", 0.4),
        wall_thickness=drw(2.4, "SM53", "double line round the underside sketch", 0.5),
        front_field_top_z=front(39.54, "F2546"),
        front_field_bottom_z=front(6.87, "F2549"),
        jack_hole_dia=rear(16.15, "round hole round each 6.35 mm jack and the earth terminal"),
        dc_hole_dia=rear(13.39, "round hole"),
        rca_opening_w=R["F11"].w,
        rca_opening_h=R["F11"].h,
        xlr_opening_dia=rear(25.1, "two circles joined by a band, with ears for four screws"),
        usb_opening_w=rear(15.03, "F3903"),
        usb_opening_h=rear(14.02, "F3903, without the arch of the screw"),
        power_opening_w=rear(16.5, "round the key, F3900", 0.4),
        power_opening_h=rear(12.3, "round the key, F3900", 0.4),
        latch_notch_w=rear(9.0, "notch above each XLR socket"),
        latch_notch_top_z=rear(37.99, "notch"),
        rear_field_top_z=rear(40.54, "F3597"),
        rear_field_bottom_z=rear(5.85, "F3601"),
        field_step_w=rear(1.65, "three parallel lines round the field"),
        field_depth=est(SINK, "the field lies behind a bevelled step on the three-quarter render", 0.5),
        top_edge_len=front(546.6, "F0"),
    ),
    profile=solids(
        dict(pts=both(LEFT), d=D, within=dict(pts=SIDE, d=560, turn=90)),
        dict(box=[546.2, 317.3, 10], r=0.6, at=[0, 0, H - 2.0], cut=True),
        dict(
            pts=[(-280, 18.6), (-273.6, 18.6), (-251.2, 4.4), (251.2, 4.4), (273.6, 18.6), (280, 18.6), (280, 0), (-280, 0)],
            d=315.2,
            cut=True,
        ),
        *[dict(pts=f, d=2 * s, at=[0, -MY, 0], cut=True) for f, s in zip(REARF, STEPS)],
        *[dict(pts=f, d=2 * s, at=[0, MY, 0], cut=True) for f, s in zip(FRONTF, STEPS)],
        dict(pts=REARF[2], d=0.06, at=[0, -MY + SINK - 0.03, 0], colour="#0e0e0f"),
        dict(pts=FRONTF[2], d=0.06, at=[0, MY - SINK + 0.03, 0], colour="#0e0e0f"),
        *HOLES_R,
        *HOLES_F,
        base="desk",
        src="M12F+M12R+TOPR",
    ),
    material="ABS (est)",
    colour="#2b2b2c",
    finish="fine matt grain; the wall fields are smooth and darker",
    detail=[
        "Rim round the plate about 3.4 mm wide at the ends and 1.4 mm wide at the front and rear.",
        "The ends lean out by 3.1 mm from the top edge down to z 20.3; the lower corners of the front and rear wall are cut away at 33 degrees.",
        "Front and rear wall: a frame, then a 1.65 mm wide bevelled step down to a smooth field that carries all printing.",
        "The openings for the RCA, XLR and USB sockets and the round hole of the earth terminal show a light grey metal bracket behind the wall.",
        "Above each XLR socket a shallow notch 9 mm wide is let into the wall for the latch of the plug.",
        "The hexagon nuts of the 6.35 mm jacks lie inside round holes of 16.15 mm.",
    ],
    refs=[
        ("M12F", "front outline F0 with the steps of the field"),
        ("M12R", "rear outline"),
        ("HERO", "rim, front wall and right end"),
        ("SM55", "control panel DNK6603 with walls"),
        ("UREAR", "rear wall of a used unit: step, field, openings"),
        ("UREAR2", "rear left corner"),
        ("UANG", "the whole rear wall at an angle"),
    ],
    maker_part="DNK6603",
    build=[
        "Pull the front outline through the depth and round the top edges by 1 mm.",
        "Sink the pocket for the top plate.",
        "Cut both wall fields in with a bevelled step.",
        "Fine grain on the outside, smooth fields.",
    ],
    unknown=["depth of the pocket under the plate", "depth of the wall fields"],
)
TRAY = both([(-247.97, 1.70), (-250.9, 2.10), (-253.4, 3.30), (-274.8, 17.1), (-276.0, 18.6)])
SKETCH = lambda px, py: (
    round((540.508 - px) * 553 / 106.585, 1),
    round((py - 196.807) * 320 / 58.966, 1),
)  # underside sketch (pt) -> unit, seen from above
HOLES = [
    SKETCH(a + 0.943, b + 0.943)
    for a, b in (
        (440.574, 199.429),
        (526.351, 201.812),
        (482.155, 204.887),
        (442.173, 215.288),
        (530.555, 215.288),
        (472.368, 222.219),
        (499.516, 222.219),
        (443.286, 230.549),
        (462.861, 235.749),
        (494.797, 235.749),
        (531.666, 237.161),
        (441.279, 252.599),
        (472.369, 251.081),
        (500.2, 251.081),
        (531.666, 252.599),
    )
]
slope_in = lambda s: [(-276.0 + s, 18.6), (-253.4 + 0.35 * s, 3.30 + 0.94 * s)]
P.part(
    "bottom_case",
    "Bottom tray with two hand grips",
    "chassis",
    dict(
        w=front(552.0, "F0 at the cut-away corners", 0.5),
        d=est(315.2, "the inside between two 2.4 mm walls", 1.5),
        h=front(16.9, "F0, from the lowest line to the end of the cut-away"),
    ),
    dims=dict(
        floor_t=est(2.5, "usual for ABS", 1),
        screw_hole_dia=drw(9.8, "SM53", "circles of the sketch", 1),
        grip_len=drw(115, "SM53", "recess at each end", 6),
        grip_w=drw(31, "SM53", "from the end inward", 3),
        grip_slots=drw(3, "SM53", "counted, each 3.2 x 84 mm", 0),
        grip_depth=est(1.6, "not visible", 1.5),
    ),
    profile=solids(
        dict(pts=TRAY + [(273.4, 18.6), (251.2, 4.4), (-251.2, 4.4), (-273.4, 18.6)], d=315.1),
        *[dict(cyl=[9.8, 8], at=[x - MX, y - MY, 0], cut=True) for x, y in HOLES],
        *[dict(box=[30.5, 115, 22], r=5, at=[s * 262.5, 0, 0], cut=True) for s in (-1, 1)],
        *[
            dict(
                pts=[
                    (s * 276.2, 18.6),
                    (s * 274.6, 18.6),
                    (s * 251.0, 3.4),
                    (s * 247.0, 3.4),
                    (s * 247.0, 4.4),
                    (s * 251.0, 4.4),
                    (s * 273.4, 18.6),
                ],
                d=114.9,
            )
            for s in (-1, 1)
        ],
        *[
            dict(box=[3.0, 84, 0.5], r=1.4, at=[s * x, 0, z - 0.15], axis=[s * 0.54, 0, -0.84], turn=90, colour="#050505")
            for s in (-1, 1)
            for x, z in ((268.6, 14.1), (263.0, 10.5), (257.4, 6.9))
        ],
        base="desk",
        src="SM53+M12F",
        tol=5,
    ),
    material="ABS (moulded mark in the exploded view)",
    colour="#1b1b1c",
    finish="fine matt grain",
    detail=[
        "Lies between the four walls of the upper case; its two ends are the sloping lower corners that you see from the side.",
        "15 screws in deep round wells, six feet, a hand grip with three slots in the middle of each end.",
    ],
    refs=[("SM53", "the tray from above and the sketch of the underside"), ("M12F", "cut-away corners")],
    maker_part="DNK6602",
    build=["Flat floor, both ends turned up at 33 degrees.", "Cut 15 screw wells and the two grips."],
    unknown=[
        "depth of the screw wells and of the grips",
        "ribs inside: only as drawn in the exploded view",
        "exact places of the screws: the sketch is squeezed, +-6 mm",
    ],
)
P.part(
    "top_cover",
    "Top plate (cover)",
    "plate",
    dict(w=T["F1"].w, d=T["F1"].h, h=est(1.0, "usual sheet, bonded with tape", 0.4)),
    dims=dict(
        corner_r=T["F1"].r,
        gap_round_it=photo(0.8, "TOPR", "black line between plate and rim", 0.2),
        bright_edge_w=photo(0.25, "TOPR", "bare metal edge", 0.1),
    ),
    look=dict(type="plate"),
    material="aluminium sheet",
    colour="#19191a",
    finish="black, brushed left to right, white printing",
    detail=[
        "Every opening is cut through it: keys, pads, knobs, fader slots, level window, needle strip and both jogs.",
        "The bare cut edge shines as a fine line.",
        "In service it only comes as a set with the control panel (DEA1051), because it is glued on.",
    ],
    refs=[("TOPR", "from above"), ("M7", "outline F1"), ("HERO", "edge and gap"), ("SM53", "plate 28 between tape and knobs")],
    maker_part="DAH3091",
    build=[
        "Plate with rounded corners.",
        "Cut all openings from the pieces that stand in it.",
        "Brushed black material, bright edge.",
        "Print the white artwork.",
    ],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        w=front(10.58, "foot of the front view"),
        d=front(10.58, "square: spare part photo and underside sketch", 0.3),
        h=front(1.70, "under the case", 0.15),
    ),
    dims=dict(
        pad_bottom_w=front(8.98, "front view"), dome_dia=front(4.66, "front view"), dome_h=est(0.6, "spare part photo", 0.3)
    ),
    profile=solids(
        dict(rz=[[1.3, 0], [2.0, 0.12], [2.33, 0.5], [2.33, 0.8]]),
        dict(inset=[[0.8, 0.55], [0.15, 0.75], [0, 1.0], [0, 1.75]], w=10.58, d=10.58, r=0.8),
        base="desk",
        src="M12F",
    ),
    material="rubber",
    colour="#0b0b0c",
    finish="matt",
    refs=[("M12F", "three feet under the case"), ("SM53", "six squares on the underside sketch")],
    maker_part="VEB1349",
    build=["Square pad with a small dome that touches the desk."],
)
P.part(
    "case_screw",
    "Screw of the bottom",
    "screw",
    dict(dia=est(5.6, "pan head of an M3 tapping screw (BPZ30P100FTB, BBZ30P080FTB)", 0.5), h=est(2.0, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(thread=est(3.0, "part number: 30 = 3.0 mm", 0.1), cross_w=est(3.0, "usual cross recess", 0.5)),
    profile=solids(
        dict(cyl=[5.6, 1.9], bevel=0.7),
        dict(box=[3.2, 0.8, 1.2], at=[0, 0, 1.0], cut=True),
        dict(box=[0.8, 3.2, 1.2], at=[0, 0, 1.0], cut=True),
        src="SM53",
        tol=0.5,
    ),
    material="steel",
    colour="#1a1a1b",
    finish="black zinc",
    refs=[("SM53", "screws 53 and 56 and the sketch of the underside"), ("SM54", "numbers and lengths")],
    maker_part="BPZ30P100FTB, BBZ30P080FTB",
    build=["Pan head with a cross recess, deep in its well."],
)
# ---- knobs ------------------------------------------------------------------------------------------------------------------
KTOP, WHITE_LINE = "#5b5b5c", "#f2f2f2"


def flutes(angles, r_low, z_low, r_high, z_high, rho):
    """round grooves in a turned body: the bottom of a groove runs from radius r_low at height z_low to r_high at z_high; rho = radius of the round cutter"""
    lean, out = math.atan2(r_low - r_high, z_high - z_low), []
    for a in angles:
        s, c, r = math.sin(math.radians(a)), math.cos(math.radians(a)), r_low + rho
        out.append(
            dict(
                cyl=[2 * rho, (z_high - z_low) / math.cos(lean) + 3],
                at=[r * s, -r * c, z_low],
                axis=[-math.sin(lean) * s, math.sin(lean) * c, math.cos(lean)],
                cut=True,
            )
        )
    return out


def bar(past, foot, z_foot, edge, top, h, w):
    """white pointer: a rib over the flat top and down the rear side; [u, height], u toward the player"""
    return dict(
        pts=[
            [past, top - 0.6],
            [past, h - 0.12],
            [past - 0.15, h],
            [-edge - 0.15, h],
            [-edge - 0.62, h - 0.35],
            [-foot, z_foot],
            [-foot + 1.0, z_foot],
            [-edge + 0.4, top - 0.6],
        ],
        d=w,
        turn=90,
        colour=WHITE_LINE,
    )


K12, K11, K15 = [30 * i for i in range(12)], [30 * i for i in range(1, 12)], [15 + 30 * i for i in range(12)]


def knob(id, name, number, skirt, foot, body, top, h, groove, notch, rho, line, refs, angles=K11, neck=3.0, **kw):
    """skirt and foot: [radius, height] up to where the grooves begin; body: radius of the ridges above that; top = [radius, height] of the flat top"""
    rz = [[0, -1.0], [neck, -1.0], [neck, skirt[0][1]]] + skirt + foot + body + [top, [0, top[1]]]
    q = (
        [dict(rz=rz)]
        + flutes(angles, *groove, rho)
        + (flutes(angles, notch + 0.12, top[1] - 0.75, notch, top[1], rho) if notch else [])
    )
    q += [dict(cyl=[2 * min(top[0], notch or top[0]) - 0.02, 0.03], at=[0, 0, top[1]], colour=KTOP)] + (
        [bar(line[0], line[1], line[2], top[0], top[1], float(h), line[3])] if line else []
    )
    big = max(p[0] for p in skirt + foot)
    dims = dict(
        skirt_dia=rear(round(2 * skirt[0][0], 2), "skirt"),
        skirt_bottom_h=rear(skirt[0][1], "gap under the skirt"),
        skirt_top_h=rear(skirt[-1][1], "top of the rim"),
        body_dia_low=rear(round(2 * foot[-1][0], 2), "foot of the grooves"),
        top_dia=rear(round(2 * top[0], 2), "ridges of the flat top", 0.25),
        top_h=rear(top[1], "flat top"),
        shaft_dia=rear(2 * neck, "neck under the skirt", 0.3),
        flute_count=drw(
            len(angles), "M7", "counted; the pointer takes the place of the twelfth" if len(angles) == 11 else "counted", 0
        ),
        flute_cutter_r=photo(rho, "TOPR", "arc of the scalloped top edge", 0.3),
        flute_depth_at_top=photo(0.35, "TOPR", "ridge against groove on the traced edge of the flat top", 0.1),
        flute_foot_h=rear(groove[1], "round end of the grooves", 0.4),
        hole_dia=est(7.0, "hidden under the skirt", 1),
    )
    if line:
        dims.update(
            pointer_line_w=photo(line[3], "TOPR", "white rib", 0.1),
            pointer_line_past_centre=photo(line[0], "TOPR", "round end", 0.2),
            pointer_rise=rear(round(float(h) - top[1], 2), "rib above the flat top"),
            pointer_foot_h=rear(line[2], "lower end above the skirt", 0.3),
        )
    dims.update(kw.pop("dims", {}))
    P.part(
        id,
        name,
        "knob",
        dict(dia=rear(round(2 * big, 2), "widest part"), h=h),
        dims=dims,
        look=dict(
            dict(type="knob", style="fluted knob_pointer" if line else "fluted", cap_color="#232324"), **kw.pop("look", {})
        ),
        profile=solids(*q, *kw.pop("extra", ()), src="M12R+M7+TOPR", rz=rz, kind="revolve"),
        material="ABS (est)",
        colour="#232324",
        finish=kw.pop("finish", "matt black, flat top dark grey, pointer white"),
        motion=kw.pop("motion", dict(kind="rotate", axis="z", range_deg=300)),
        maker_part=number,
        refs=refs,
        build=kw.pop(
            "build",
            [
                "Turn the outline.",
                "Cut the wide round grooves with leaning cylinders; they end round above the skirt and notch the edge of the flat top.",
                "White rib from just past the centre over the rear edge and down the side to the skirt.",
            ],
        ),
        **kw,
    )


EQF = (
    [[8.0, 1.20], [8.0, 2.40]],
    [[6.748, 3.0], [6.648, 4.14]],
    [[6.563, 5.12], [6.203, 9.93], [5.944, 14.65], [5.749, 19.38]],
    [5.224, 19.89],
)
knob(
    "knob",
    "Knob with skirt (EQ, FX 1-3)",
    "DAA1361",
    *EQF,
    rear(20.39, "pointer; the cap itself ends at 19.89"),
    [6.263, 4.14, 5.264, 19.38],
    4.865,
    2.27,
    (0.68, 7.37, 2.7, 1.2),
    [("M12R", "side outline of the row at the rear"), ("M7", "plan"), ("FXA", "close-up at an angle"), ("HERO", "at an angle")],
    detail=[
        "Twelve places 30 degrees apart: eleven grooves and the pointer, which stands on a wide land.",
        "The skirt floats 1.2 mm above the panel on a 6 mm neck.",
    ],
)
knob(
    "knob_release",
    "Knob with skirt, no pointer (RELEASE FX)",
    "DAA1362",
    *EQF,
    rear(19.89, "flat top"),
    [6.263, 4.14, 5.264, 19.38],
    4.865,
    2.27,
    None,
    [("M12R", "side outline"), ("M7", "plan"), ("FXA", "the knob without a line"), ("SM53", "number 23")],
    angles=K12,
    look=dict(type="encoder"),
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual tact travel", 0.3)),
    detail=["Same body as the EQ knob, twelve grooves, no pointer; it turns without end and can be pressed."],
    build=["Turn the outline.", "Cut twelve wide round grooves."],
    finish="matt black, flat top dark grey",
)
knob(
    "knob_level",
    "Knob with skirt, low (MASTER, BOOTH, HEADPHONES MIXING, SAMPLER, front wall)",
    "DAA1360",
    [[8.0, 1.20], [8.0, 2.40]],
    [[6.903, 2.90], [6.793, 4.10]],
    [[6.733, 4.83], [6.063, 15.67]],
    [5.514, 16.18],
    rear(16.69, "pointer; the cap itself ends at 16.18"),
    [6.393, 4.10, 5.574, 15.67],
    5.035,
    2.39,
    (0.67, 7.50, 2.7, 1.2),
    [
        ("M12R", "side outline in the middle"),
        ("M7", "plan"),
        ("HERO", "at an angle"),
        ("FRONT", "the same knob in the front wall"),
    ],
    detail=[
        "Eleven grooves; at the pointer a land 3.6 mm wide stays.",
        "Two of these stick out of the front wall through a 16.2 mm hole.",
    ],
)
knob(
    "knob_trim",
    "Knob with skirt, slim (TRIM)",
    "DAA1359",
    [[6.995, 1.0], [6.995, 2.0]],
    [[5.504, 2.90], [5.464, 4.20]],
    [[5.449, 4.72], [4.825, 17.27]],
    [4.32, 17.68],
    rear(18.19, "pointer; the cap itself ends at 17.68"),
    [5.204, 4.20, 4.45, 17.27],
    None,
    2.01,
    (0.62, 6.28, 2.7, 1.04),
    [("M12R", "side outline"), ("TOPR", "plan; the drawing shows it 5 % too large"), ("HERO", "at an angle")],
    detail=["Slimmer than the EQ knob; its shallow grooves run out just below the top edge, so the flat top is a plain circle."],
)
FZ = [[7.232, 1.2], [6.423, 16.19], [6.403, 16.64], [5.454, 17.59]]
P.part(
    "knob_filter",
    "FILTER knob, no skirt, metal top",
    "knob",
    dict(dia=rear(14.46, "ridges at the foot", 0.3), h=rear(18.09, "pointer above the top face", 0.3)),
    dims=dict(
        top_h=rear(17.59, "flat top", 0.3),
        top_dia=photo(10.9, "TOPR", "spun metal disc", 0.2),
        side_dia_top=rear(12.85, "ridges at the top of the side"),
        chamfer_h=rear(0.95, "bright chamfer", 0.3),
        foot_gap=photo(1.2, "HERO", "dark gap under the knob", 0.5),
        flute_count=drw(12, "M7", "counted", 0),
        flute_first_deg=photo(15, "TOPR", "the pointer stands on a ridge", 1),
        flute_cutter_r=photo(1.8, "TOPR", "arcs along the edge", 0.3),
        flute_foot_r=photo(6.79, "TOPR", "bottom of a groove at the foot", 0.2),
        flute_top_r=photo(5.97, "TOPR", "bottom of a groove at the top edge", 0.2),
        pointer_line_w=photo(1.5, "TOPR", "white line", 0.15),
        pointer_line_past_centre=photo(0.62, "TOPR", "end in front of the middle", 0.2),
        pointer_rise=rear(0.5, "rib above the top", 0.3),
        hole_dia=est(7.0, "hidden", 1),
    ),
    profile=solids(
        dict(rz=[[0, -1], [2.7, -1], [2.7, 1.2], FZ[0], [6.40, 16.35], [0, 16.35]]),
        *flutes(K15, 6.793, 1.2, 5.974, 16.35, 1.80),
        dict(rz=[[0, 16.3], [6.40, 16.3], FZ[2], FZ[3], [0, 17.59]], colour="#c9c9ca", metal=True),
        *flutes(K15, 5.979, 16.2, 5.944, 17.0, 1.70),
        dict(
            pts=[
                [0.62, 17.18],
                [0.62, 17.97],
                [0.47, 18.09],
                [-6.393, 18.09],
                [-7.192, 17.58],
                [-8.181, 1.9],
                [-6.992, 1.9],
                [-5.194, 17.18],
            ],
            d=1.5,
            turn=90,
            colour=WHITE_LINE,
        ),
        src="M12R+M7+TOPR",
        rz=[[0, -1], [2.7, -1], [2.7, 1.2]] + FZ + [[0, 17.59]],
        kind="revolve",
        tol=0.3,
    ),
    look=dict(type="knob", style="fluted knob_pointer", cap_color="#1c1c1d", cap_top="#b9b9ba"),
    material="ABS (est), metal-coated top",
    colour="#1c1c1d",
    finish="satin black side, polished chamfer, spun top",
    motion=dict(kind="rotate", axis="z", range_deg=300),
    maker_part="DAA1366",
    refs=[("M12R", "upper part of the side outline"), ("M7", "plan"), ("TOPR", "spun top"), ("HERO", "at an angle")],
    detail=[
        "No skirt: the side runs down to the gap above the panel.",
        "The grooves bite round notches into the bright chamfer.",
        "The spun top shows light and dark fans.",
    ],
    build=[
        "Turn the black body and the bright cap.",
        "Cut twelve grooves at 15, 45, 75 ... degrees over the whole height.",
        "White rib from the middle over the rear edge down to the foot.",
    ],
    unknown=["the lower part stands behind other knobs in the side view; read from the plan and the angled picture"],
)
BZ = [[9.26, 0], [8.94, 11.17], [8.711, 11.7], [8.331, 12.05], [7.512, 12.69]]
P.part(
    "browse_knob",
    "Browse knob",
    "encoder",
    dict(dia=rear(18.51, "foot"), h=rear(12.69, "flat top")),
    dims=dict(
        top_dia=rear(15.05, "top edge"),
        chamfer_h=rear(1.53, "bright chamfer"),
        flute_count=drw(12, "M7", "counted", 0),
        flute_cutter_r=photo(2.0, "TOPR", "arcs along the edge", 0.3),
        flute_foot_r=photo(8.56, "TOPR", "bottom of a groove at the foot", 0.2),
        flute_top_r=photo(8.18, "TOPR", "bottom of a groove at the top edge", 0.2),
        goes_below_panel=est(3, "it stands in a sunk ring; its foot is not seen", 1.5),
    ),
    profile=solids(
        dict(rz=[[0, -3], [9.3, -3], BZ[0], [8.95, 10.89], [0, 10.89]]),
        *flutes(K12, 8.561, -3.2, 8.241, 11.0, 2.0),
        dict(rz=[[0, 10.84], [8.95, 10.84]] + BZ[1:] + [[0, 12.69]], colour="#c9c9ca", metal=True),
        *flutes(K12, 8.241, 10.8, 8.181, 11.5, 2.0),
        src="M12R+M7+TOPR",
        rz=[[0, -3], [9.3, -3]] + BZ + [[0, 12.69]],
        kind="revolve",
    ),
    look=dict(type="encoder", style="fluted", cap_color="#1c1c1d", cap_top="#b9b9ba"),
    material="ABS (est), metal-coated top",
    colour="#1c1c1d",
    finish="gloss black side, polished chamfer, spun top",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual tact travel", 0.3)),
    maker_part="DAA1246",
    refs=[("M12R", "side outline"), ("M7", "plan"), ("TOPR", "spun top"), ("HERO", "at an angle")],
    detail=[
        "Twelve shallow round grooves that bite into the bright chamfer; no pointer.",
        "Stands in a sunk ring with a grey bevelled edge.",
    ],
    build=["Turn body and bright cap.", "Cut twelve shallow grooves.", "Spun metal shader on the top."],
)

# ---- sunk rings and wells in the top plate ------------------------------------------------------------------------------------
BRIGHT = "#c9cacb"


def well(id, name, line_dia, outer, key_dia, depth, refs, extra=(), number=None, w=None, **kw):
    """black dish round a round key: its floor falls to the key, the bare edge of the plate shines as a thin ring"""
    r, k = float(line_dia) / 2, float(key_dia) / 2
    P.part(
        id,
        name,
        "ring",
        dict(dia=outer, h=est(depth, "depth of the dish, read off the shine on the slope", 0.6)),
        dims=dict(opening_dia=line_dia, bright_ring_dia=line_dia, key_dia=key_dia),
        profile=solids(
            dict(
                rz=[
                    [k + 0.15, -depth - 0.3],
                    [r - 0.1, -depth - 0.3],
                    [r - 0.1, 0],
                    [r - 0.35, 0.02],
                    [k + 0.5, -depth],
                    [k + 0.15, -depth],
                    [k + 0.15, -depth - 0.3],
                ]
            ),
            dict(
                rz=[[r - 0.17, -0.4], [r + 0.17, -0.4], [r + 0.17, 0.05], [r - 0.17, 0.05], [r - 0.17, -0.4]],
                colour=BRIGHT,
                metal=True,
            ),
            *extra,
            src="M7+TOPR",
            tol=0.3,
        ),
        material="bare aluminium edge, black plastic floor",
        colour="#0a0a0b",
        finish="gloss floor",
        refs=refs,
        maker_part=number,
        build=["Round opening in the plate with a bright 0.3 mm edge.", "Black conical floor that falls toward the key."],
        unknown=["exact depth of the dish"],
        **kw,
    )


well(
    "ring_transport",
    "Ring round CUE and PLAY/PAUSE",
    seen(30.45, "bright line"),
    T["F1175"].w,
    T["F1173"].w,
    1.4,
    [("TOPR", "bright line and dark dish"), ("M7", "circles F1175, F1172"), ("SR2", "the same ring on a used sister unit")],
)
well(
    "ring_sync",
    "Ring round SYNC",
    seen(18.65, "bright line"),
    T["F1276"].w,
    T["F1274"].w,
    1.1,
    [("TOPR", "bright line and dark dish"), ("M7", "circles F1276, F1273")],
)
well(
    "ring_slip",
    "Ring round SLIP",
    seen(12.37, "middle of the chrome ring 12.0 to 12.74"),
    T["F1290"].w,
    seen(9.05, "red body of the key"),
    0.9,
    [("TOPR", "chrome ring"), ("M7", "circles F1290, F1287")],
)
well(
    "ring_capture",
    "Ring round CAPTURE",
    seen(13.2, "edge of the opening", 0.4),
    T["F2035"].w,
    T["F2033"].w,
    0.9,
    [("TOPR", "black ring"), ("M7", "circles F2035, F2033")],
)
P.part(
    "ring_browse",
    "Ring round the browse knob",
    "ring",
    dict(dia=T["F4332"].w, h=est(1.2, "depth of the dish, read off its shine", 0.6)),
    dims=dict(
        opening_dia=seen(26.45, "outer edge of the grey bevel"),
        bevel_inner_dia=seen(25.45, "inner edge of the grey bevel"),
        bright_ring_dia=seen(24.6, "thin chrome line", 0.4),
    ),
    profile=solids(
        dict(rz=[[9.4, -1.5], [13.2, -1.5], [13.2, 0], [12.75, -0.35], [12.3, -0.4], [9.8, -1.2], [9.4, -1.2], [9.4, -1.5]]),
        dict(rz=[[12.75, -0.6], [13.2, -0.6], [13.2, 0.02], [12.75, -0.3], [12.75, -0.6]], colour="#6f7072", metal=True),
        dict(rz=[[12.2, -0.6], [12.42, -0.6], [12.42, -0.36], [12.2, -0.36], [12.2, -0.6]], colour=BRIGHT, metal=True),
        src="TOPR",
        tol=0.3,
    ),
    material="bare aluminium edge, black plastic floor",
    colour="#0a0a0b",
    finish="gloss floor",
    refs=[("TOPR", "grey bevel and chrome line"), ("M7", "circles F4332, F4330")],
    build=["Opening with a wide bright bevel.", "Black dish with a thin chrome line."],
    unknown=["depth of the dish"],
)
P.part(
    "shift_well",
    "Well round SHIFT",
    "ring",
    dict(w=T["F1267"].w, d=T["F1267"].h, h=est(1.2, "depth of the dish, read off its shine", 0.5)),
    dims=dict(
        opening_w=T["F1263"].w,
        opening_d=T["F1263"].h,
        opening_corner_r=est(2.0, "as the outer line, 2.3", 0.4),
        corner_r=T["F1267"].r,
    ),
    profile=solids(
        dict(inset=[[0, -1.5], [0, 0.05]], w=20.3, d=12.6, r=2.2, colour=BRIGHT, metal=True),
        dict(inset=[[0, -2], [0, 0.1]], w=19.75, d=12.05, r=1.95, cut=True),
        dict(box=[19.7, 12.0, 0.3], r=1.9, at=[0, 0, -1.5]),
        src="TOPR+M7",
        tol=0.3,
    ),
    material="bare aluminium edge, black plastic floor",
    colour="#0a0a0b",
    finish="gloss floor",
    refs=[("TOPR", "black dish with a thin bright line"), ("M7", "F1267, F1263"), ("SR2", "the same well on a used sister unit")],
    build=["Rounded opening with a bright 0.3 mm edge.", "Black sloping floor."],
    unknown=["depth"],
)
P.part(
    "pair_well",
    "Well of a key pair",
    "panel",
    dict(w=T["F1319"].w, d=T["F1319"].h, h=est(1.2, "the trough between the keys looks this deep", 0.5)),
    dims=dict(
        opening_w=T["F1319"].w,
        opening_d=T["F1319"].h,
        opening_corner_r=est(0.9, "as the other keys", 0.3),
        trough_w=seen(6.0, "black trough between the two keys"),
    ),
    profile=solids(
        dict(box=[25.5, 7.2, 0.3], r=0.8, at=[0, 0, -1.5]),
        dict(pts=[[-3.6, -1.3], [3.55, 0], [3.55, -1.3]], d=5.9, turn=90, colour="#131314"),
        src="TOPR",
        tol=0.3,
    ),
    material="black plastic",
    colour="#050506",
    finish="satin",
    refs=[("TOPR", "trough between the keys"), ("M7", "opening F1319"), ("HERO", "pairs at an angle")],
    build=[
        "One opening for two keys.",
        "Between them a black trough; its near wall slopes up to the panel and looks light grey.",
    ],
    unknown=["depth"],
)

# ---- keys -----------------------------------------------------------------------------------------------------------------------
TR_ = dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch DSG1079 or DSG1117 under the key", 0.3))


def key(
    id,
    name,
    mid,
    face,
    colour,
    letters,
    number,
    refs,
    opening=None,
    detail=(),
    printed=True,
    dark="#0b0b0d",
    extra=(),
    glow=0.5,
    **kw,
):
    """lit key: see-through body with a black printed top; mid = key, face = printed field, opening = hole in the plate"""
    a, f = T[mid], T[face]
    r = a.r if "corner_r" in a.d else est(0.9, "as the other keys", 0.3)
    size = dict(w=a.w, d=a.h, h=KEYH, corner_r=r)
    o = T[opening] if opening else None
    P.part(
        id,
        name,
        "button",
        size,
        dims=dict(
            dict(top_bevel=rear(0.5, "corner of the key", 0.1), printed_field_w=f.w, printed_field_d=f.h),
            **(
                dict(
                    opening_w=o.w,
                    opening_d=o.h,
                    opening_corner_r=o.r if "corner_r" in o.d else est(1.05, "as the other keys", 0.3),
                )
                if o
                else {}
            ),
            **kw.pop("dims", {}),
        ),
        look=dict(
            dict(type="button", style="framed" if printed else "lit", light=letters),
            **(dict(hole=dict(w=plain(o.w), d=plain(o.h))) if o else {}),
            **kw.pop("look", {}),
        ),
        profile=kw.pop("profile", None)
        or solids(body(a.w, a.h, r, colour, glow=glow), *([tile(f.w, f.h, 1.5, dark)] if printed else []), *extra),
        material="see-through plastic with a printed top",
        colour=f"{colour} body, black top" if printed else colour,
        finish="satin body, smooth print",
        light=dict(
            colour=colour,
            where="the whole body glows; the letters shine through the black top" if printed else "the whole key glows",
            letters=letters,
        ),
        motion=TR_,
        maker_part=number,
        refs=refs,
        detail=[OFF] + list(detail),
        build=kw.pop(
            "build",
            [
                "Rounded box with a 0.5 mm bevel round the top.",
                "Black printed field on the top, about 1 mm in from the edge.",
                "Glowing letters in it.",
            ],
        ),
        **kw,
    )


V, Hh, A_ = (
    ("M7", "plan: opening, key, printed field"),
    ("M12R", "height: every key row ends 1.50 above the top face"),
    ("HERO", "lit key at an angle"),
)
BLUE, WHITE_, GREEN, VIOLET, AMBER, RED = "#1169ed", "#efefef", "#00f479", "#7414ff", "#e8872b", "#d92b3a"
key("key_fx", "FX ON key", "F2300", "F2301", BLUE, "#9ee0f2", "DAC3209", [V, Hh, A_, ("FXS", "from above")], "F2299")
key(
    "key_beat",
    "BEAT key, one of a pair",
    "F1318",
    "F1320",
    BLUE,
    "#70cbf3",
    "DAC3210",
    [V, Hh, A_, ("FXS", "from above")],
    detail=["Two keys share one opening (pair_well)."],
)
key(
    "key_parameter",
    "PARAMETER key, one of a pair",
    "F1218",
    "F1220",
    "#ed4f5d",
    "#ff7b8f",
    "DAC3210",
    [V, A_, ("SM55", "number 22: the same piece as BEAT")],
    same_as="key_beat",
    detail=["The same piece as the BEAT key, lit red."],
)
key(
    "key_loop",
    "LOOP key, one of a pair (1/2X, 2X, IN, OUT)",
    "F1243",
    "F1245",
    AMBER,
    "#fcd4a0",
    "DAC3213, DAC3212",
    [V, A_, ("SEQ", "from above")],
    detail=["Two keys share one opening (pair_well)."],
)
key("key_auto_loop", "AUTO BEAT LOOP key", "F2009", "F2012", AMBER, "#fcd4a0", "DAC3214", [V, A_, ("SEQ", "from above")], "F2008")
key(
    "key_reverse",
    "SLIP REVERSE and MASTER TEMPO key",
    "F1297",
    "F1298",
    RED,
    "#ff879a",
    "DAC3152",
    [V, Hh, A_, ("SM55", "number 16")],
    "F1296",
    detail=["Its print is only a dash 5.2 mm long."],
)
key("key_load", "LOAD key", "F3472", "F3473", "#0656eb", "#6fd7ff", "DAC3222", [V, Hh, A_], "F3471")
key(
    "key_cue_phones",
    "Headphones CUE key",
    "F3581",
    "F3582",
    "#dc7a23",
    "#f3c979",
    "DAC3219",
    [V, A_, ("METER", "beside the level window")],
    "F3580",
)
key("key_sampler_sync", "SAMPLER SYNC key", "F4812", "F4813", "#cf3a46", "#ff6b80", "DAC3220", [V, A_], "F4811")
key(
    "key_sampler_cue",
    "SAMPLER CUE key",
    "F4809",
    "F4810",
    "#cc5b22",
    "#f5a256",
    "DAC3220",
    [V, A_],
    "F4808",
    same_as="key_sampler_sync",
    detail=["The second key of the same piece."],
)
for k, n, c, l, num, f in (
    ("key_mode_hot_cue", "HOT CUE mode key", WHITE_, "#ffffff", "DAC3215", "F1177"),
    ("key_mode_pad_fx", "PAD FX1 mode key", "#336fdf", "#8fc9f7", "DAC3215", "F1180"),
    ("key_mode_slicer", "SLICER mode key", GREEN, "#00fe7f", "DAC3216", "F1183"),
    ("key_mode_sampler", "SAMPLER mode key", VIOLET, "#c5a6ff", "DAC3216", "F1186"),
):
    i = int(f[1:])
    key(
        k,
        n,
        f,
        f"F{i + 1}",
        c,
        l,
        num,
        [V, Hh, ("PADS", "at an angle"), A_],
        f"F{i - 1}",
        detail=["The four mode keys have one shape; only light and print differ."],
        **({} if k == "key_mode_hot_cue" else dict(same_as="key_mode_hot_cue")),
    )
key(
    "key_seq_load",
    "SEQUENCER LOAD key",
    "F2011",
    "F2011",
    "#f8677a",
    "#f8677a",
    "DAC3218",
    [V, A_, ("SEQ", "from above")],
    "F2010",
    printed=False,
    glow=0.8,
    detail=["Fully lit: black letters on the glowing body."],
    build=["Rounded box with a 0.5 mm bevel; the whole body glows.", "Black letters."],
)
key(
    "key_overdub",
    "OVERDUB key",
    "F2036",
    "F2037",
    "#d22a38",
    "#ff465d",
    "DAC3217",
    [V, A_, ("SEQ", "from above")],
    "F2039",
    extra=[dict(cyl=[3.28, 0.1], at=[0, 0, 1.52], colour="#ff465d", glow=1.0)],
    detail=["A lit dot 3.3 mm wide in the black field."],
)
key(
    "key_seq_start",
    "START key",
    "F2040",
    "F2041",
    "#e4e4e4",
    "#ffffff",
    "DAC3217",
    [V, A_, ("SEQ", "from above")],
    "F2042",
    same_as="key_overdub",
    detail=["The same shape as OVERDUB, lit white, with a triangle."],
)


def dark_key(id, name, w, d, r, face, o, number, refs, **kw):
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=KEYH, corner_r=r),
        dims=dict(
            top_bevel=rear(0.5, "corner of the key", 0.1),
            top_field_w=face[0],
            top_field_d=face[1],
            opening_w=o[0],
            opening_d=o[1],
            opening_corner_r=est(1.0, "as the other keys", 0.3),
        ),
        look=dict(
            type="button",
            style="rubber",
            cap_color="#6c6c6c" if kw.get("grey") else "#3a3a3a",
            hole=dict(w=plain(o[0]), d=plain(o[1])),
        ),
        profile=solids(
            body(w, d, float(r), "#141415", edge=0.7, h=1.42), tile(face[0], face[1], 1.5, kw.get("grey") or "#3a3a3a", r=0.5)
        ),
        material="plastic",
        colour=(kw.get("grey") or "#3a3a3a") + " top, #141415 sides",
        finish="satin, not lit, no print on it",
        motion=TR_,
        maker_part=number,
        refs=refs,
        build=["Rounded box with a wide top bevel.", "Grey top field."],
    )


dark_key(
    "key_grid",
    "GRID ADJUST, GRID SLIDE and PANEL key",
    T["F1300"].w,
    T["F1300"].h,
    est(0.9, "as the other keys", 0.3),
    (T["F1301"].w, T["F1301"].h),
    (T["F1299"].w, T["F1299"].h),
    "DAC3208",
    [V, ("TOPR", "grey top, dark sides"), A_],
    grey="#6c6c6c",
)
dark_key(
    "key_back",
    "BACK and TAG TRACK key",
    T["F4818"].w,
    T["F4818"].h,
    est(0.8, "as the other keys", 0.3),
    (T["F4819"].w, T["F4819"].h),
    (T["F4817"].w, T["F4817"].h),
    "DAC3221",
    [V, ("TOPR", "dark key"), A_],
)
P.part(
    "key_shift",
    "SHIFT key",
    "button",
    dict(w=T["F1264"].w, d=T["F1264"].h, h=KEYH, corner_r=T["F1264"].r),
    dims=dict(top_edge_w=T["F1265"].w, top_edge_d=T["F1265"].h, printed_field_w=T["F1266"].w, printed_field_d=T["F1266"].h),
    look=dict(type="button", style="framed", cap_color="#2a2a2b", light="#ffffff"),
    profile=solids(
        dict(
            inset=[[0, -1.4], [0, 0.6], [0.38, 1.2], [0.7, 1.5]], w=T["F1264"].w, d=T["F1264"].h, r=T["F1264"].r, colour="#2a2a2b"
        ),
        dict(box=[11.85, 5.36, 0.08], r=0.4, at=[0, 0, 1.46], colour="#ececec", glow=0.35),
    ),
    material="plastic with a see-through white field",
    colour="#2a2a2b body, #ececec field",
    finish="satin",
    light=dict(colour="#ffffff", where="white field, dark letters", letters="#222222"),
    motion=TR_,
    maker_part="DAC3206",
    refs=[V, ("TOPR", "white field in a dark key"), ("SR2", "the same key on a used sister unit, unlit"), A_],
    build=[
        "Rounded box with sloping sides.",
        "White field with dark letters let into the top.",
        "It stands in a sunk, bright-edged well.",
    ],
)


def spun(id, name, rz, w, face, refs, number, light, letters, extra=(), detail=(), **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=w, h=KEYH),
        dims=dict(face_dia=face, bevel_h=rear(1.0, "slope from 0.5 to 1.50", 0.15)),
        look=dict(type="button", style=kw.pop("style", "transport"), cap_color="#7b7b7d", light=letters),
        profile=solids(
            dict(rz=[[0, rz[0][1]]] + rz + [[0, rz[-1][1]]], metal=True, colour="#8b8b8d"), *extra, rz=rz, kind="revolve"
        ),
        material="plastic with a spun metal cap",
        colour="#8b8b8d",
        finish="spun metal with a fan of light and dark sectors, polished bevel",
        light=dict(colour=light, where=kw.pop("where", "only the sign in the metal lights"), letters=letters),
        motion=TR_,
        maker_part=number,
        refs=refs,
        detail=list(detail),
        build=["Turn the outline.", "Spun metal on the flat top, polished bevel.", "Lit sign cut into the metal."],
        **kw,
    )


spun(
    "key_cue",
    "CUE key",
    [[12.52, -1.4], [12.52, 0.5], [11.76, 1.5]],
    T["F1173"].w,
    T["F1174"].w,
    [V, Hh, ("TOPR", "spun metal, orange letters"), ("SR2", "the same key, unlit"), A_],
    "DAC3236",
    "#ff8a2a",
    "#f08033",
    detail=["Under CUE a black field 5.7 x 2.9 mm with a grey back-to-start sign."],
)
spun(
    "key_play",
    "PLAY/PAUSE key",
    [[12.52, -1.4], [12.52, 0.5], [11.76, 1.5]],
    T["F1168"].w,
    T["F1170"].w,
    [V, Hh, ("TOPR", "spun metal, green sign"), ("SR2", "the same key, unlit"), A_],
    "DAC3236",
    "#a8f000",
    "#a8f000",
    same_as="key_cue",
    detail=["The same body as CUE; both come as one spare part."],
)
spun(
    "key_sync",
    "SYNC key",
    [[7.97, -1.2], [7.97, 0.45], [7.68, 0.6], [6.63, 1.5]],
    T["F1274"].w,
    seen(13.25, "inner edge of the bevel"),
    [V, ("TOPR", "red window with black letters in spun metal"), ("SR2", "the same key, unlit"), A_],
    "DAC3205",
    "#fe4d37",
    "#1a0a08",
    extra=[
        dict(
            xy=[
                [-5.5, -2.68],
                [5.5, -2.68],
                [5.8, -1.6],
                [5.93, 0],
                [5.8, 1.6],
                [5.5, 2.68],
                [-5.5, 2.68],
                [-5.8, 1.6],
                [-5.93, 0],
                [-5.8, -1.6],
            ],
            h=0.08,
            at=[0, 0, 1.46],
            colour="#fe4d37",
            glow=0.8,
        )
    ],
    where="red window 11.9 x 5.4 mm, letters stay dark",
    detail=["The ends of the red window are rounded like a barrel."],
    style="round_icon",
)
P.part(
    "key_slip",
    "SLIP key",
    "button",
    dict(dia=seen(9.05, "red body"), h=KEYH),
    dims=dict(top_print_dia=seen(6.75, "dark top"), dot_dia=T["F1291"].w, ring_inner_dia=T["F1287"].w),
    look=dict(type="button", style="round_icon", light="#ff3a4a"),
    profile=solids(
        dict(rz=[[0, -1.2], [4.52, -1.2], [4.52, 0.9], [3.6, 1.5], [0, 1.5]], colour="#d8283a", glow=0.6),
        dict(cyl=[6.75, 0.08], at=[0, 0, 1.46], colour="#0d0d0f"),
        dict(cyl=[2.74, 0.08], at=[0, 0, 1.51], colour="#ff3a4a", glow=1.0),
    ),
    material="see-through plastic with a printed top",
    colour="#d8283a body, black top",
    finish="satin",
    light=dict(colour="#ff3a4a", where="body and dot"),
    motion=TR_,
    maker_part="DAC2875",
    refs=[V, ("TOPR", "red ring, black top, red dot"), ("SR2", "the same key, unlit"), A_],
    detail=[OFF],
    build=["Low cylinder with a wide bevel.", "Black printed disc with a lit dot."],
)
P.part(
    "key_capture",
    "CAPTURE key",
    "button",
    dict(dia=T["F2033"].w, h=KEYH),
    dims=dict(dish_dia=T["F2034"].w),
    look=dict(type="button", style="round_rubber", cap_color="#1c1c1d"),
    profile=solids(
        dict(rz=[[0, -1.2], [5.8, -1.2], [5.8, 0.9], [5.3, 1.45], [4.5, 1.5], [3.8, 1.2], [0, 1.05]], colour="#1c1c1d")
    ),
    material="plastic",
    colour="#1c1c1d",
    finish="satin black, not lit",
    motion=TR_,
    maker_part="DAC3207",
    refs=[V, ("TOPR", "black key with a dished top"), ("SR2", "the same key on a used sister unit"), A_],
    build=["Low cylinder with a round edge and a shallow dish."],
    unknown=["depth of the dish"],
)
PADH = rear(1.97, "pads behind the front edge")
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=seen(24.0, "foot of the pad"), d=seen(24.0, "foot of the pad"), h=PADH, corner_r=T["F1159"].r),
    dims=dict(
        opening_w=T["F1159"].w,
        opening_d=T["F1159"].h,
        opening_corner_r=T["F1159"].r,
        flat_top_w=seen(22.0, "start of the round edge"),
        edge_r=seen(1.0, "round edge", 0.3),
        pitch_x=drw(30.0, "M7", "mean of three", 0.2),
        pitch_y=drw(30.25, "M7", "F1159 to F1096", 0.2),
    ),
    look=dict(
        type="performance_pad",
        style="rubber pad_rgb",
        photo_color="#dfe6dd",
        hole=dict(w=plain(T["F1159"].w), d=plain(T["F1159"].h)),
    ),
    profile=solids(
        dict(
            inset=[[0, -1.6], [0, 1.0], [0.1, 1.4], [0.32, 1.68], [0.62, 1.88], [1.0, 1.97]],
            w=24.0,
            d=24.0,
            r=1.5,
            colour="#dfe6dd",
            glow=0.12,
        )
    ),
    material="silicone rubber, milky white",
    colour="#dfe6dd",
    finish="matt",
    light=dict(
        colour="#1e80cf",
        where="the whole pad glows evenly in its colour (RGB)",
        colours_on_the_maker_picture=["#1e80cf", "#64c93d", "#948fdc", "#80d2e8", "#84c5d5", "#4d54c0", "#6dd29f", "#1c6acf"],
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber on a pressure sheet", 0.5)),
    maker_part="DEB2035",
    refs=[
        ("M7", "plan"),
        ("M12R", "height 1.97"),
        ("PADS", "pads at an angle"),
        ("NIGHT", "pads lit in the dark"),
        ("SR2", "the same pads switched off: milky white"),
    ],
    detail=[
        "Switched off, the pads are milky white (photo of the sister unit with the same part DEB2035).",
        "All 16 are one kind; eight on one rubber sheet in each deck.",
    ],
    build=[
        "Rounded box with a 1 mm round top edge.",
        "Milky rubber with an even glow from inside.",
        "Black gap of 1.1 mm all round.",
    ],
)

# ---- caps -----------------------------------------------------------------------------------------------------------------------
wideR = lambda k=0.0: [
    [-10.375 + k, 1.2],
    [-10.19 + k, 5.52],
    [-10.015 + k, 9.52],
    [-9.84 + k, 13.52],
    [-9.715 + k, 15.12 - 0.3 * k],
    [-9.52 + k, 15.52 - 0.6 * k],
    [-9.105 + k, 15.92 - 0.8 * k],
    [-8.29 + k, 16.18 - k],
]
mir = lambda L: L + [[-a, b] for a, b in L[::-1]]
NARROW = mir([[-4.49, 1.2], [-3.995, 5.52], [-3.59, 9.52], [-3.245, 13.52], [-3.145, 14.72], [-2.785, 15.92], [-2.5, 16.18]])


def cap(id, name, wide, refs, **kw):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=rear(20.75, "foot of the cap"),
                d=rear(8.98, "foot of the crossfader cap seen from the end"),
                h=rear(16.18, "top"),
                color="#0c0c0d",
                finish="satin",
                line=True,
                line_color="#f0f0f0",
            )
        ),
        look=dict(type=kw.get("type", "channel_fader")),
        dims=dict(
            base_above_panel=rear(1.20, "gap under the cap"),
            top_w=rear(18.2, "at 15.9 mm"),
            top_d=rear(5.57, "at 15.9 mm"),
            line_w=seen(1.6, "white insert", 0.15),
            line_groove=rear(0.37, "the insert lies this much lower than the black", 0.1),
            lever_w=est(2.0, "usual fader lever", 0.5),
        ),
        profile=solids(
            dict(pts=wide, d=12, colour="#0c0c0d", within=dict(pts=NARROW, d=24, turn=90)),
            dict(box=[24, 1.62, 20], at=[0, 0, 0], cut=True),
            dict(pts=mir(wideR(0.37)), d=1.6, colour="#f0f0f0"),
            dict(box=[1.6, 1.2, 3.2], at=[0, 0, -1.8], colour="#777779", metal=True),
            src="M12R",
        ),
        material="plastic, black with a white insert",
        colour="#0c0c0d",
        finish="satin",
        motion=dict(kind="slide", axis=kw.get("axis", "y"), travel_mm=kw["travel"]),
        maker_part="DAC2684 + DAC2685 + DNK6009",
        refs=refs,
        build=[
            "Shared body of the wide and the narrow outline.",
            "Groove 1.6 mm wide over the top and down both ends, white insert 0.37 mm lower in it.",
        ],
    )


cap(
    "fader_cap",
    "Channel fader cap",
    mir(wideR()),
    [("M12R", "seen from the front and, as crossfader, from the end"), ("M7", "plan"), ("HERO", "at an angle")],
    travel=drw(44.0, "M7", "first to last line", 0.3),
)
cap(
    "crossfader_cap",
    "Crossfader cap",
    mir(wideR()),
    [("M12R", "seen from the end"), ("M7", "plan"), ("HERO", "at an angle")],
    travel=drw(43.0, "M7", "first to last line", 0.3),
    axis="x",
    type="crossfader",
)
P.parts["crossfader_cap"]["same_as"] = "fader_cap"
TS = mir(
    [[-10.02, 1.10], [-10.02, 2.44], [-9.85, 2.75], [-9.62, 3.02]]
    + [
        [round(-9.55 + 6.25 * math.cos(math.radians(a)), 2), round(9.25 - 6.25 * math.sin(math.radians(a)), 2)]
        for a in (88, 75, 62, 49, 36, 24, 12, 2)
    ]
    + [[-3.1, 9.4], [-2.98, 11.6], [-2.6, 11.99]]
)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F2334"].w,
            d=T["F2334"].h,
            h=rear(11.99, "top of the ridge"),
            color="#111112",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=rear(1.10, "gap under the cap"),
        lip_h=rear(3.0, "upper edge of the thin front and rear lip"),
        saddle_top_h=rear(9.3, "where the hollow meets the ridge", 0.4),
        hollow_r=photo(6.25, "HERO", "round sweep from the lip to the ridge, compared with the same cap on the sister unit", 0.5),
        ridge_w=T["F2347"].w,
        ridge_d=T["F2347"].h,
        line_d=seen(1.0, "white line"),
        line_len=seen(15.9, "white line"),
    ),
    profile=solids(
        dict(pts=TS, d=18.05, turn=90, colour="#111112"),
        dict(box=[15.9, 1.0, 0.1], at=[0, 0, 11.93], colour="#f0f0f0"),
        dict(box=[1.4, 1.4, 4.2], at=[0, 0, -1.7], colour="#777779", metal=True),
        src="M12R+M7",
    ),
    material="plastic",
    colour="#111112",
    finish="satin, gloss on the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=drw(60.1, "M7", "12 steps of 5.01 mm", 0.3)),
    maker_part="DNK6629",
    refs=[
        ("M7", "plan"),
        ("M12R", "front view of the cap"),
        ("HERO", "saddle shape at the right deck"),
        ("SR2", "the same cap on a used sister unit"),
    ],
    build=["Side outline: thin lip, hollow sweep up to a ridge, pulled over the width.", "White line on the ridge."],
    unknown=["exact curve of the hollow"],
)
# ---- jog wheel ------------------------------------------------------------------------------------------------------------------
JX, JY = float(T["F1325"].x), float(T["F1325"].y)
JR = [("M7", "plan"), ("M12R", "side view"), ("HERO", "at an angle"), ("SM53", "numbers 13, 14, 17, 18 and 39")]
P.part(
    "jog_ring",
    "Bright ring round the jog wheel",
    "ring",
    dict(dia=T["F1327"].w, h=rear(1.19, "top of the ring")),
    dims=dict(
        opening_dia=T["F1327"].w,
        inner_dia=T["F1325"].w,
        top_edge_dia=T["F1326"].w,
        shoulder_dia=rear(153.8, "end of the round shoulder at 1.13"),
    ),
    look=dict(type="ring"),
    profile=solids(
        dict(
            rz=[
                [75.28, -1.2],
                [78.0, -1.2],
                [78.05, 0],
                [78.05, 0.36],
                [77.62, 0.57],
                [76.9, 1.13],
                [76.13, 1.19],
                [75.6, 1.13],
                [75.28, 0.9],
                [75.28, -1.2],
            ],
            metal=True,
            colour="#cececf",
        )
    ),
    material="plastic, painted silver (est)",
    colour="#cececf",
    finish="smooth and bright, reflects like polished metal",
    refs=JR + [("TOPR", "from above")],
    maker_part="DNK6619",
    detail=[
        "Fills the round hole of the plate. A low round shoulder falls outward.",
        "Inside it a black gap 1 mm wide, then the rim of the wheel.",
    ],
    build=["Turn the outline.", "Bright paint or metal."],
    unknown=["the part below the panel"],
)
SCOOP = dict(
    r=68.5, z=11.742, tilt=16.18, half=71.62, r0=2.948
)  # fitted to 44 points of the drawn edges, 0.057 mm rms, 0.16 mm at worst


def scoop(a):
    """flat cone whose axis leans outward and up; it leaves a round wall at radius 68.55 behind (that ring stands before nothing is cut from it)"""
    s, c, t, k = (
        math.sin(math.radians(a)),
        math.cos(math.radians(a)),
        math.radians(SCOOP["tilt"]),
        math.tan(math.radians(SCOOP["half"])),
    )
    return dict(
        rz=[[0, -SCOOP["r0"] / k], [SCOOP["r0"] + 9 * k, 9.0], [0, 9.0]],
        at=[SCOOP["r"] * s, -SCOOP["r"] * c, SCOOP["z"]],
        axis=[math.cos(t) * s, -math.cos(t) * c, math.sin(t)],
        cut=True,
    )


P.part(
    "jog_rim",
    "Jog wheel, rim with 23 finger scoops",
    "jog",
    dict(dia=T["F1329"].w, h=rear(15.0, "top of the rim")),
    dims=dict(
        top_ring_outer_dia=T["F1469"].w,
        chamfer_dia=T["F1398"].w,
        top_ring_inner_dia=T["F1397"].w,
        plate_seat_dia=T["F1328"].w,
        side_foot_h=rear(3.15, "end of the upright foot"),
        chamfer_h=rear(14.56, "start of the bevel"),
        side_angle_deg=rear(30.8, "side against the upright", 0.5),
        scoop_count=drw(23, "M7", "counted", 0),
        scoop_step_deg=drw(15.652, "M7", "360 / 23", 0.01),
        scoop_top_w=drw(8.7, "M12R", "between the inner and the outer edge line", 0.3),
        scoop_top_h=rear(12.5, "upper edge of a scoop"),
        scoop_wall_foot_h=rear(10.0, "lowest point of the end wall"),
        scoop_wall_r=drw(68.55, "M7", "the end wall is part of a cylinder", 0.1),
        scoop_bottom_w=drw(13.4, "M12R", "at 3.15", 0.3),
        scoop_lip_h=rear(1.96, "lowest point of the lip"),
        edge_r=drw(0.5, "M12R", "double lines along every edge of a scoop", 0.15),
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped",
        rim_color="#262627",
        scallops=23,
        top_finish="spun metal",
        top_color="#4a4a4a",
        hub_color="#101011",
    ),
    profile=solids(
        dict(rz=[[68.0, 0.4], [74.3, 0.4], [74.3, 3.15], [68.0, 13.72], [68.0, 0.4]]),
        *[scoop(360 / 23 * i) for i in range(23)],
        dict(
            rz=[
                [60.0, 0.4],
                [68.55, 0.4],
                [68.55, 12.80],
                [67.5, 14.56],
                [66.9, 14.9],
                [66.6, 15.0],
                [64.6, 15.0],
                [64.05, 14.7],
                [64.05, 14.2],
                [60.0, 14.2],
                [60.0, 0.4],
            ]
        ),
        rz=[[74.3, 0], [74.3, 3.15], [67.5, 14.56], [66.84, 14.9], [66.6, 15.0], [0, 15.0]],
        what="turned ring; each scoop is cut by a flat cone (point of the axis 68.5 mm from the middle and 11.74 high, axis rising 16.2 degrees outward, radius 2.95 there and growing 3.01 mm for each mm), behind it stands an uncut ring of radius 68.55",
    ),
    material="ABS, painted",
    colour="#262627",
    finish="satin black with a fine grain; the flat ring on top is lighter and coarser",
    motion=dict(kind="rotate", axis="z", range_deg=None, note="turns without end; the rim nudges, the plate feels the hand"),
    maker_part="DNK6617",
    refs=JR + [("TOPR", "from above"), ("WHOLE", "at an angle")],
    detail=[
        "Conical side, 31 degrees off the upright, with 23 deep round scoops for the fingers.",
        "Each scoop ends at the top in a dark crescent-shaped wall with a straight upper edge.",
        "The lower edge runs in soft waves where the scoops leave it.",
        "All edges of the scoops are rounded by 0.5 mm.",
        "A flat ring 2 mm wide frames the metal plate.",
    ],
    build=["Turn the outline.", "Cut one scoop with the cone of the profile, copy it 23 times.", "Round its edges by 0.5 mm."],
    unknown=["the inside"],
)
P.part(
    "jog_plate",
    "Jog wheel, spun metal plate",
    "jog",
    dict(dia=seen(127.7, "bright edge inside the dark gap", 0.3), h=est(0.8, "thin sheet, its edge is not drawn", 0.3)),
    dims=dict(hole_dia=T["F2045"].w, gap_w=seen(0.3, "dark line between plate and ring", 0.1)),
    look=dict(type="platter"),
    profile=solids(dict(rz=[[30.05, 0], [63.85, 0], [63.85, 0.7], [63.7, 0.8], [30.05, 0.8], [30.05, 0]])),
    material="aluminium sheet",
    colour="#4a4a4b",
    finish="spun: fine circles, eight light and dark fans, dark grey",
    maker_part="DAH3104",
    refs=JR + [("TOPR", "fans of light"), ("WHOLE", "at an angle")],
    detail=[
        "The fans come from the circular hairlines, they are not printed.",
        "Lies level with the flat ring of the rim, a fine bright edge outside.",
    ],
    build=["Flat ring.", "Anisotropic metal with circular tangents, dark grey."],
    unknown=["thickness of the sheet"],
)
P.part(
    "jog_hub",
    "Jog wheel, dark dish and light ring",
    "ring",
    dict(dia=T["F2045"].w, h=photo(4.6, "HERO", "from the panel plate down to the foot of the light ring", 0.8)),
    dims=dict(
        dish_inner_dia=T["F2046"].w,
        light_ring_outer_dia=T["F2047"].w,
        light_ring_inner_dia=T["F2044"].w,
        rib_count=seen(240, "fine light and dark ribs, counted over a quarter", 6),
        dish_depth=photo(1.7, "HERO", "offset of the two ellipses", 0.4),
    ),
    look=dict(type="ring"),
    profile=solids(
        dict(rz=[[23.1, 1.0], [30.0, 1.0], [30.0, 4.5], [29.7, 4.6], [29.4, 4.5], [23.3, 2.9], [23.1, 2.9], [23.1, 1.0]]),
        dict(
            rz=[[19.6, 0], [23.1, 0], [23.1, 2.7], [22.9, 2.7], [20.3, 0.4], [19.6, 0.4], [19.6, 0]], colour="#00aef5", glow=1.2
        ),
        dict(rz=[[20.1, 0.3], [20.5, 0.3], [20.5, 0.75], [20.1, 0.75], [20.1, 0.3]], colour="#7fe6ff", glow=1.6),
        src="M7+HERO",
        tol=0.6,
        base="foot of the light ring",
    ),
    material="black plastic dish, clear plastic light ring",
    colour="#141414",
    finish="satin dish; frosted ribs",
    light=dict(
        colour="#00aef5",
        where="ring of 240 fine ribs, brightest at its inner edge",
        meaning="blue: deck 1 or 2; white: deck 3 or 4; off: PHONO/LINE",
    ),
    maker_part="DNK6616",
    refs=JR + [("TOPR", "ribs from above"), ("M11", "what the light means")],
    detail=["Dark dish that falls from the plate to the light ring.", "The ring is sunk between the dish and the black window."],
    build=["Turn the dish and the ring.", "Model one rib and copy it 240 times.", "Blue emission, stronger at the inner edge."],
    unknown=["depth of the light ring"],
)
P.part(
    "jog_display",
    "Jog wheel, black window in the middle",
    "display",
    dict(dia=T["F2044"].w, h=photo(1.1, "HERO", "its edge shows above the light ring", 0.5)),
    dims=dict(print_ring_outer_dia=T["F2067"].w, print_ring_inner_dia=T["F2066"].w, black_field_dia=T["F2061"].w),
    look=dict(type="display", style="gloss"),
    profile=solids(
        dict(cyl=[40.3, 1.1], bevel=0.25),
        dict(rz=[[17.35, 1.08], [18.02, 1.08], [18.02, 1.13], [17.35, 1.13], [17.35, 1.08]], colour="#f0f0f0"),
        src="M7",
        tol=0.3,
    ),
    material="clear plastic, printed black from behind",
    colour="#060607",
    finish="glossy, a grey reflection over the rear half",
    maker_part="DAH3105",
    refs=JR + [("TOPR", "white ring on black"), ("M11", "number and place")],
    detail=["One thin white ring; in the middle the maker prints a sign of the software: that place stays blank."],
    build=["Low disc with a small bevel.", "White ring 0.7 mm wide."],
    unknown=["thickness"],
)

# ---- needle strip, level window, input switch -------------------------------------------------------------------------------------
NW, ND, NFW, NFD = T["F2405"].w, T["F2405"].h, T["F2432"].w, T["F2432"].h
P.part(
    "needle_frame",
    "Sunk frame of the NEEDLE SEARCH strip",
    "ring",
    dict(w=NW, d=ND, h=est(1.9, "slopes and floor", 0.6)),
    dims=dict(
        opening_w=NW,
        opening_d=ND,
        opening_corner_r=T["F2405"].r,
        floor_w=NFW,
        floor_d=NFD,
        floor_depth=photo(1.3, "HERO", "the strip lies this much below the panel", 0.5),
    ),
    profile=solids(
        dict(inset=[[0, -1.9], [0, -0.02]], w=NW - 0.06, d=ND - 0.06, r=1.85),
        dict(inset=[[2.6, -1.3], [0.35, 0], [0.35, 1]], w=NW, d=ND, r=1.9, cut=True),
        src="M7+TOPR+HERO",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="ABS, part of the control panel",
    colour="#0e0e0f",
    finish="gloss black; the slope toward the player catches the light",
    refs=[("M7", "two outlines"), ("TOPR", "dark and light slopes"), ("HERO", "at an angle"), ("FXS", "corner of the strip")],
    maker_part="DNK6603",
    detail=[
        "Opening in the plate, then slopes on all four sides down to the strip.",
        "The rear slope is black, the front one shines grey.",
    ],
    build=["Frame with sloping inner walls."],
    unknown=["depth"],
)
P.part(
    "needle_strip",
    "NEEDLE SEARCH touch strip",
    "strip",
    dict(w=NFW, d=NFD, h=est(0.4, "printed sheet", 0.2), corner_r=T["F2432"].r),
    dims=dict(
        tick_count=seen(25, "counted", 0),
        tick_pitch=seen(3.92, "mean of 24 steps", 0.03),
        tick_w=seen(0.35, "line", 0.1),
        tick_len=seen(3.49, "line", 0.1),
        below_panel=photo(1.3, "HERO", "sunk", 0.5),
    ),
    look=dict(type="touch_strip"),
    profile=solids(dict(box=[NFW, NFD, 0.4], r=2.3), src="M7"),
    material="printed plastic sheet",
    colour="#3f3f40",
    finish="fine grain, dark grey",
    motion=dict(kind="touch", axis="x", travel_mm=NFW),
    maker_part="DEC3674",
    refs=[("M7", "outline"), ("TOPR", "25 lines and two triangles"), ("HERO", "at an angle"), ("FXS", "corner of the strip")],
    detail=["25 thin white lines between two small triangles that point to the rear."],
    build=["Flat sheet in the frame.", "Print the lines and the triangles."],
    unknown=["depth under the panel"],
)
GY = [220.92, 228.85, 236.95, 245.12, 253.26, 261.03]  # first light of each group, y
LC = ["#ff3a18", "#ffdf28", "#ffdf28", "#f0ff10", "#f0ff10", "#f0ff10"]
MWX, MWY = float(T["F4820"].x), float(T["F4820"].y)
lamps = [
    dict(box=[1.41, 1.17, 0.08], at=[x - MWX, y0 + 1.61 * i + 0.585 - MWY, 0.02], colour=c, glow=1.4)
    for x in (265.22, 287.87)
    for y0, c in zip(GY, LC)
    for i in range(4)
]
lamps += [
    dict(box=[1.41, 2.80, 0.08], at=[x - MWX, y0 + 3.23 * i + 1.40 - MWY, 0.02], colour=c, glow=1.4)
    for x in (274.74, 278.47)
    for y0, c in zip(GY, LC)
    for i in range(2)
]
P.part(
    "meter_lens",
    "Window of the level display",
    "lens",
    dict(w=T["F4820"].w, d=T["F4820"].h, h=est(0.3, "flush with the panel on the angled render", 0.3)),
    dims=dict(
        opening_w=T["F4820"].w + 0.5,
        opening_d=T["F4820"].h + 0.5,
        opening_corner_r=T["F4820"].r,
        corner_r=T["F4820"].r,
        light_count=seen(72, "two columns of 24 and two of 12", 0),
        light_w=seen(1.41, "all columns", 0.1),
        channel_light_d=seen(1.17, "CH 1 and CH 2", 0.1),
        master_light_d=seen(2.80, "MASTER", 0.1),
        group_pitch=seen(8.03, "six groups", 0.1),
    ),
    look=dict(type="led_meter", style="gloss window"),
    profile=solids(
        dict(box=[T["F4820"].w, T["F4820"].h, 1.2], r=1.9, at=[0, 0, -1.2], colour="#040405"),
        dict(box=[T["F4820"].w + 0.45, T["F4820"].h + 0.45, 1.1], r=2.1, at=[0, 0, -1.25], colour="#5a5a5c", metal=True),
        *lamps,
        src="M7+TOPR",
    ),
    material="smoked clear plastic",
    colour="#040405",
    finish="gloss, level with the plate, grey reflection over the rear part",
    light=dict(
        colour="#f0ff10",
        where="72 small bars behind the glass",
        groups=["red", "yellow", "yellow", "yellow-green", "yellow-green", "yellow-green"],
    ),
    maker_part="DAH3103",
    refs=[("M7", "outline F4820"), ("METER", "from above, lit"), ("TOPR", "all columns lit"), ("HERO", "at an angle")],
    detail=[
        "Six groups of lights from the rear to the front: one red, two yellow, three yellow-green.",
        "CH 1 and CH 2: four short bars in a group; MASTER: two long bars side by side, two in a group.",
        "A thin bright line runs round the window.",
    ],
    build=["Flat dark glass let into the plate.", "Bars behind it, each its own light."],
    unknown=["how far the lights lie behind the glass"],
)
SWX = mir([[-4.9, -1.2], [-4.26, 0], [-3.35, 1.5], [-2.44, 2.99], [-2.2, 3.51], [-1.92, 3.86], [-1.455, 4.0]])
SWY = mir([[-3.0, -1.2], [-2.75, 1.5], [-2.45, 3.6], [-2.2, 4.0]])
P.part(
    "switch_well",
    "Recess of the input switch",
    "ring",
    dict(w=T["F4538"].w, d=T["F4538"].h, h=est(3.0, "the hollow looks 2 to 3 mm deep", 1)),
    dims=dict(opening_w=T["F4538"].w, opening_d=T["F4538"].h, opening_corner_r=T["F4538"].r),
    look=dict(type="bezel"),
    profile=solids(
        dict(box=[T["F4538"].w - 0.04, T["F4538"].h - 0.04, 2.98], r=1.15, at=[0, 0, -3.0]),
        dict(box=[T["F4538"].w - 1.0, T["F4538"].h - 1.0, 5], r=0.8, at=[0, 0, -2.4], cut=True),
        src="M7+HERO",
        tol=0.5,
    ),
    material="ABS, part of the control panel",
    colour="#1a1a1b",
    finish="fine matt grain",
    maker_part="DNK6603",
    refs=[("M7", "outline F4538"), ("HERO", "walls and floor"), ("TOPR", "from above")],
    detail=["Upright walls, a dark floor; the switch slides along it."],
    build=["Rounded pocket 2.4 mm deep."],
    unknown=["depth"],
)
P.part(
    "input_switch",
    "Input switch, cap",
    "switch",
    dict(w=rear(9.5, "foot of the cap", 0.4), d=seen(6.0, "foot of the cap", 0.3), h=rear(4.0, "top of the lever")),
    dims=dict(
        top_w=rear(2.91, "flat top"),
        top_d=seen(4.5, "flat top", 0.2),
        groove_w=photo(0.7, "HERO", "dark slot in the top", 0.2),
        groove_len=photo(2.9, "HERO", "dark slot in the top", 0.4),
        step=seen(3.03, "dots of the scale", 0.1),
    ),
    look=dict(type="switch", positions=3),
    profile=solids(
        dict(pts=SWX, d=12, within=dict(pts=SWY, d=24, turn=90)),
        dict(box=[0.7, 2.9, 1.0], at=[0, 0, 3.2], cut=True),
        src="M12R+TOPR+HERO",
        tol=0.3,
    ),
    material="plastic",
    colour="#2b2b2c",
    finish="satin; the flat top looks light grey",
    motion=dict(
        kind="slide",
        axis="x",
        positions=["DECK 1 (2)", "DECK 3 (4)", "PHONO/LINE"],
        travel_mm=seen(6.05, "first to last dot", 0.2),
    ),
    maker_part="DAC2753 on DSH1058",
    refs=[("M12R", "side outline"), ("TOPR", "from above"), ("HERO", "at an angle"), ("SM55", "number 13")],
    detail=[
        "Hipped block: slopes on the left and right, steep front and rear, a small flat top with one slot across the way it slides."
    ],
    build=["Body that the two outlines share.", "Cut the slot into the top."],
    unknown=["part below the panel"],
)
# ---- rear wall: brackets, sockets, switches. Height 0 of each of these pieces = the outermost plane of the rear wall (y = 0); minus = inside --------
OUT = "outermost plane of the wall (its frame); the smooth field lies 0.8 mm deeper"
STEEL = dict(material="sheet steel, zinc plated", colour="#b9babb", finish="light grey metal, fine grain")
BD = 2.4  # the bracket lies this deep behind the frame of the wall
BK = photo(BD, "UREAR", "edge of the openings seen from the side: the bracket lies about 1.6 mm behind the field", 0.7)
RRE = [("M12R", "drawn from behind"), ("REAR", "straight rear render")]
BRK = dict(look=dict(type="label"), maker_part="DNH3266, DNH3267, DNH3268, DNH3274")
P.part(
    "rca_plate",
    "Bracket behind an RCA pair",
    "plate",
    dict(w=R["F11"].w + 4, hgt=R["F11"].h + 4, protrude=est(1.0, "usual sheet", 0.3)),
    dims=dict(
        seen_w=R["F11"].w,
        seen_h=R["F11"].h,
        behind_wall_frame=BK,
        hole_dia=est(11.2, "the black foot of the socket fills it", 0.3),
    ),
    profile=solids(
        dict(xy=rrect(-16.1, -11.1, 16.1, 11.1, 0.8), holes=[ring_xy(s * 7.0, 1.99, 5.55, 48) for s in (-1, 1)], h=1.0),
        src="M12R",
        tol=0.3,
        base="rear side of the sheet",
    ),
    **STEEL,
    **BRK,
    refs=RRE + [("UREAR", "light grey sheet behind the wall"), ("RCH", "close-up"), ("SM53", "stays 34 to 37")],
    detail=[
        "The wall has an opening round each pair of sockets with an arch over the screw; the sheet behind it is seen through it."
    ],
    build=["Flat sheet with two holes behind the wall."],
    unknown=["which of the four stays stands behind which opening", "its shape behind the wall"],
)
P.part(
    "xlr_plate",
    "Bracket behind the XLR pair",
    "plate",
    dict(
        w=rear(62.0, "opening 57.5 and 2 mm hidden on each side", 1),
        hgt=rear(32.0, "opening 27.7 and 2 mm hidden above and below", 1),
        protrude=est(1.0, "usual sheet", 0.3),
    ),
    dims=dict(
        seen_w=rear(57.5, "opening with its ears", 0.4),
        seen_h=rear(27.7, "opening with its ears", 0.4),
        behind_wall_frame=BK,
        hole_dia=est(20.0, "the shells of the sockets hide its edge", 1.5),
    ),
    profile=solids(
        dict(xy=rrect(-31, -16, 31, 16, 0.8), holes=[ring_xy(s * 12.995, 0.02, 10.0, 60) for s in (-1, 1)], h=1.0),
        src="M12R",
        tol=0.4,
        base="rear side of the sheet",
    ),
    **STEEL,
    **BRK,
    refs=RRE + [("UREAR", "light grey sheet round both sockets"), ("RBOOTH", "close-up")],
    detail=["Seen as a ring 0.55 mm wide round each socket, as a band between them and under the four screws."],
    build=["Flat sheet with two holes behind the wall."],
    unknown=["its shape behind the wall"],
)
P.part(
    "usb_plate",
    "Bracket behind the USB socket",
    "plate",
    dict(
        w=rear(19.0, "opening 15.0 and 2 mm hidden on each side", 1),
        hgt=rear(22.0, "opening 18.1 and 2 mm hidden above and below", 1),
        protrude=est(1.0, "usual sheet", 0.3),
    ),
    dims=dict(
        seen_w=rear(15.03, "F3903"),
        seen_h=rear(18.07, "F3903 with its arch"),
        behind_wall_frame=BK,
        hole_w=rear(8.45, "F4"),
        hole_h=rear(7.78, "F4"),
    ),
    profile=solids(
        dict(xy=rrect(-9.5, -11.0, 9.5, 11.0, 0.8), holes=[[[a, b + 1.88] for a, b in USBO]], h=1.0),
        src="M12R",
        tol=0.3,
        base="rear side of the sheet",
    ),
    **STEEL,
    **BRK,
    refs=RRE + [("UREAR2", "light grey sheet with the cut-out of the socket"), ("RMIC", "close-up")],
    detail=["Its hole has the shape of the USB plug, two corners cut off at the top."],
    build=["Flat sheet with the hole for the socket behind the wall."],
    unknown=["its shape behind the wall"],
)


def rca(id, name, insert, style, refs, **kw):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=rear(11.0, "black foot"),
            protrude=drw(3.50, "M7", "sockets behind the rear edge; MASTER 2 is drawn 0.3 to 0.5 longer"),
        ),
        dims=dict(
            foot_dia=rear(11.0, "outer circle"),
            barrel_dia=rear(8.30, "metal barrel"),
            barrel_inner_dia=rear(7.50, "metal barrel"),
            insert_dia=rear(6.30, "coloured ring"),
            pin_hole_dia=rear(4.0, "middle"),
            foot_top=photo(-1.2, "UREAR", "black ring just above the bracket", 0.5),
            pitch=rear(14.0, "pair"),
        ),
        look=dict(type="socket", style=style),
        profile=solids(
            dict(rz=[[2.0, -6], [3.7, -6], [3.7, 2.7], [3.4, 3.0], [2.0, 3.0], [2.0, -6]], colour=insert),
            dict(rz=[[4.1, -BD], [5.5, -BD], [5.5, -1.4], [5.3, -1.2], [4.1, -1.2], [4.1, -BD]], colour="#0c0c0d"),
            dict(
                rz=[[3.7, -BD], [4.15, -BD], [4.15, 3.3], [3.95, 3.5], [3.8, 3.5], [3.7, 3.3], [3.7, -BD]],
                colour="#d6bf85",
                metal=True,
            ),
            dict(rz=[[1.7, -6], [2.0, -6], [2.0, 2.4], [1.7, 2.4], [1.7, -6]], colour="#8a857a", metal=True),
            dict(cyl=[4.0, 0.4], at=[0, 0, -6], colour="#050505"),
            src="M12R+M7+UREAR",
            base=OUT,
            tol=0.4,
        ),
        material="gold-plated barrel, plastic insert",
        colour=f"{insert} insert, #d6bf85 barrel",
        finish="pale gold, bright",
        standard="rca-panel-jack",
        maker_part="DKB1120",
        refs=RRE + refs + [("M7", "how far it stands out")],
        detail=[
            "Pale gold barrel round a coloured ring; a metal sleeve lines the hole.",
            "A black foot fills the hole of the bracket.",
        ],
        build=["Black foot, gold tube, coloured ring, metal sleeve, dark hole."],
        **kw,
    )


rca(
    "rca_white",
    "RCA socket, left (white)",
    "#e9e4d6",
    "rca_white",
    [("UREAR", "three pairs on a used unit"), ("RCH", "close-up")],
)
rca(
    "rca_red",
    "RCA socket, right (red)",
    "#c8202a",
    "rca_red",
    [("UREAR", "three pairs on a used unit"), ("RCH", "close-up")],
    same_as="rca_white",
)
P.part(
    "xlr_out",
    "XLR output socket, three pins",
    "socket",
    dict(dia=rear(21.99, "black shell"), protrude=est(0.1, "nothing of it is seen in the top view, so it ends at the wall", 0.8)),
    dims=dict(
        shell_dia=rear(21.99, "outer line"),
        well_dia=rear(14.99, "inner line"),
        wall_opening_dia=rear(25.1, "wall round it"),
        pitch=rear(25.99, "pair"),
        pin_dia=photo(2.4, "REAR", "gold pins", 0.3),
        pins_apart=photo(8.6, "REAR", "pins 1 and 2", 0.2),
        pin3_below=photo(3.9, "REAR", "pin 3 under pins 1 and 2", 0.2),
        latch_window_w=photo(5.6, "REAR", "bright slot in the upper edge of the shell", 0.4),
        well_depth=est(14.0, "standard XLR", 3),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=solids(
        dict(
            rz=[
                [7.5, -13],
                [9.0, -13],
                [9.0, -BD],
                [11.0, -BD],
                [11.0, -0.35],
                [10.6, 0.1],
                [9.4, 0.1],
                [8.7, -0.3],
                [7.6, -0.5],
                [7.5, -13],
            ],
            colour="#1d1d1e",
        ),
        dict(cyl=[15.4, 0.3], at=[0, 0, -13.0], colour="#101011"),
        dict(box=[5.6, 0.5, 0.5], at=[0, -7.75, -0.75], colour="#d8d8d6", metal=True),
        dict(box=[2.6, 0.9, 9], at=[4.9, -5.6, -9.4], turn=42, colour="#1d1d1e"),
        *[
            dict(cyl=[2.4, 10.0], bevel=0.6, at=[x, y, -12.8], colour="#c9a558", metal=True)
            for x, y in ((-4.3, -0.4), (4.3, -0.4), (0, 3.7))
        ],
        src="M12R+REAR+UREAR",
        base=OUT,
        tol=0.5,
    ),
    material="black plastic shell, gold-plated pins",
    colour="#1d1d1e",
    finish="fine matt grain",
    standard="xlr-3-male-panel",
    maker_part="DKB1093",
    refs=RRE + [("UREAR", "both sockets on a used unit"), ("RBOOTH", "close-up"), ("UPLUGS", "plugs in place")],
    detail=[
        "Three pins: 1 earth and 2 hot side by side, 3 cold lower in the middle (printed sketch beside it).",
        "At the top of the shell a bright slot for the latch; at the upper right a small key rib inside.",
        "Both sockets share one opening of the wall with ears for four screws.",
    ],
    build=["Black ring with a deep well, three gold pins with round ends, bright slot at the top."],
    unknown=["how far its face lies behind the wall", "depth of the well"],
)
P.part(
    "jack_635",
    "6.35 mm jack with hexagon nut (MIC, BOOTH)",
    "socket",
    dict(dia=rear(12.0, "threaded bush"), protrude=drw(2.70, "M7", "both BOOTH jacks behind the rear edge")),
    dims=dict(
        nut_across_corners=rear(16.0, "fills the hole of the wall"),
        nut_across_flats=rear(13.9, "from the corners, nut M12", 0.3),
        nut_h=est(2.0, "NKX2FNI, usual flat nut", 0.5),
        nut_top=photo(-0.9, "UREAR", "just under the field of the wall", 0.6),
        bush_dia=rear(12.0, "thread"),
        lip_outer_dia=rear(10.6, "gold lip"),
        hole_dia=rear(7.03, "hole"),
        hole_edge_dia=rear(6.43, "inner edge"),
    ),
    look=dict(type="socket", style="jack_6_35"),
    profile=solids(
        dict(rz=[[5.3, -7.5], [6.0, -7.5], [6.0, 2.2], [5.75, 2.6], [5.3, 2.6], [5.3, -7.5]], colour="#141415"),
        dict(
            xy=[[8.0 * math.cos(math.radians(60 * i)), 8.0 * math.sin(math.radians(60 * i))] for i in range(6)],
            holes=[ring_xy(0, 0, 6.0, 40)],
            h=2.0,
            at=[0, 0, -2.9],
            colour="#c2c3c4",
            metal=True,
        ),
        dict(cyl=[16.0, 0.5], at=[0, 0, -3.4], colour="#a9abad", metal=True),
        dict(
            rz=[[3.5, -7.5], [5.3, -7.5], [5.3, 2.7], [5.0, 2.7], [3.7, 1.7], [3.5, 1.4], [3.5, -7.5]],
            colour="#d9b25a",
            metal=True,
        ),
        dict(cyl=[7.0, 0.4], at=[0, 0, -7.4], colour="#040404"),
        src="M12R+M7+UREAR",
        base=OUT,
        tol=0.5,
    ),
    material="black plastic bush, gold-plated lip, nickel-plated nut",
    colour="#141415",
    finish="satin bush, bright metal nut and lip",
    standard="jack-6.35-panel",
    maker_part="DKN1653, nut NKX2FNI, washer WA62D120D050",
    refs=RRE
    + [
        ("UREAR", "both BOOTH jacks on a used unit"),
        ("UREAR2", "MIC jack on a used unit"),
        ("RBOOTH", "close-up"),
        ("M7", "how far they stand out"),
    ],
    detail=[
        "The hexagon nut lies inside the round hole of the wall; the black bush sticks out of it.",
        "The mouth is a gold funnel.",
    ],
    build=["Black bush with a gold funnel, hexagon nut and washer round its foot, dark hole."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=rear(8.45, "F4: hole of the bracket"),
        hgt=rear(7.78, "F4"),
        protrude=est(0.1, "nothing of it stands out of the wall", 0.3),
    ),
    dims=dict(
        corner_cut=rear(2.16, "the two upper corners"),
        front_plane=photo(-BD, "UREAR2", "level with the bracket", 0.7),
        tongue_w=photo(5.6, "REAR", "tongue", 0.3),
        tongue_h=photo(3.2, "REAR", "tongue", 0.3),
        tongue_back=est(1.5, "the tongue ends a little inside", 0.8),
        depth=est(9.0, "standard receptacle", 1),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=solids(
        dict(xy=USBO, holes=[[[a * 0.93, b * 0.93] for a, b in USBO]], h=8.0, at=[0, 0, -BD - 8.0], colour="#a9abad", metal=True),
        dict(xy=USBO, h=0.3, at=[0, 0, -BD - 8.2], colour="#050505"),
        dict(box=[5.6, 3.2, 6.5], r=0.25, at=[0, 0.3, -BD - 8.0], colour="#2a2a2b"),
        *[dict(box=[1.5, 0.75, 0.2], at=[x, y, -BD - 1.55], colour="#050505") for x in (-1.25, 1.25) for y in (-0.45, 1.05)],
        src="M12R+REAR+UREAR2",
        base=OUT,
        tol=0.4,
    ),
    material="metal shell, black plastic tongue",
    colour="#a9abad",
    finish="dark inside",
    standard="usb-b-receptacle",
    maker_part="DKN1237",
    refs=RRE + [("UREAR2", "on a used unit"), ("RMIC", "close-up")],
    detail=["The two cut corners point up.", "Black tongue with four small windows for the contacts."],
    build=["Thin metal shell with two cut corners behind the bracket, dark inside, black tongue."],
)
P.part(
    "dc_jack",
    "DC IN socket",
    "socket",
    dict(dia=rear(13.39, "hole of the wall"), protrude=est(0.1, "nothing of it stands out of the wall", 0.3)),
    dims=dict(
        ring_dia=rear(10.0, "inner line"),
        hole_dia=rear(8.0, "opening for the plug", 0.3),
        inner_step_dia=rear(8.3, "line round the opening"),
        pin_dia=est(2.0, "usual centre pin", 0.5),
        depth=est(9.0, "usual", 2),
    ),
    look=dict(type="socket", style="dc"),
    profile=solids(
        dict(
            rz=[
                [4.0, -9.5],
                [6.65, -9.5],
                [6.65, -1.8],
                [6.2, -1.3],
                [5.2, -1.1],
                [5.0, -1.5],
                [4.15, -1.6],
                [4.0, -1.8],
                [4.0, -9.5],
            ],
            colour="#101011",
        ),
        dict(cyl=[8.2, 0.3], at=[0, 0, -9.5], colour="#0b0b0c"),
        dict(rz=[[1.6, -9.3], [2.9, -9.3], [2.9, -4.0], [1.6, -4.0], [1.6, -9.3]], colour="#1a1a1b"),
        dict(cyl=[2.0, 6.0], bevel=0.4, at=[0, 0, -9.3], colour="#b9bbbd", metal=True),
        src="M12R+RMIC",
        base=OUT,
        tol=0.6,
    ),
    material="black plastic, metal pin",
    colour="#101011",
    finish="satin",
    maker_part="DKN1649",
    refs=RRE + [("RMIC", "close-up: black rings one inside the other, metal pin"), ("UREAR2", "with the plug in place")],
    build=["Black ring in the round hole, deep opening, black sleeve round a metal pin."],
    unknown=["size of the pin", "depths"],
)
P.part(
    "gnd_terminal",
    "SIGNAL GND terminal with thumb screw",
    "terminal",
    dict(dia=rear(9.60, "knurled head"), protrude=drw(6.01, "M7", "behind the rear edge")),
    dims=dict(
        wall_hole_dia=rear(16.15, "round hole of the wall"),
        wall_hole_inner_dia=rear(14.46, "inner edge"),
        collar_dia=drw(7.44, "M7", "between wall and head"),
        head_starts=drw(1.48, "M7", "head from 1.48 to 5.2"),
        head_face_dia=rear(8.24, "start of the domed face"),
        dome_h=drw(0.8, "M7", "domed face"),
        cross_len=rear(3.70, "cross recess"),
        cross_w=rear(0.80, "cross recess"),
        knurl_count=drw(30, "M12R", "dashes along the edge of the head", 6),
    ),
    look=dict(type="terminal"),
    profile=solids(
        dict(cyl=[16.0, 1.0], at=[0, 0, -3.4], colour="#c2c3c4", metal=True),
        dict(cyl=[7.44, 4.0], at=[0, 0, -2.4], metal=True, colour="#a9abae"),
        dict(
            rz=[[0, 1.4], [4.6, 1.4], [4.8, 1.6], [4.8, 5.0], [4.6, 5.2], [4.12, 5.35], [3.2, 5.7], [1.8, 5.93], [0, 6.01]],
            metal=True,
            colour="#c9c9c6",
        ),
        *[
            dict(
                box=[0.45, 0.45, 5],
                at=[4.82 * math.cos(math.radians(12 * i)), 4.82 * math.sin(math.radians(12 * i)), 0.9],
                turn=12 * i + 45,
                cut=True,
            )
            for i in range(30)
        ],
        dict(box=[3.7, 0.8, 1.6], at=[0, 0, 5.0], cut=True),
        dict(box=[0.8, 3.7, 1.6], at=[0, 0, 5.0], cut=True),
        src="M12R+M7+UREAR",
        base=OUT,
        tol=0.4,
    ),
    material="nickel-plated steel",
    colour="#c9c9c6",
    finish="bright metal, knurled edge",
    maker_part="DKE1015, spring washer WS40FNI, YC60FAC",
    refs=RRE + [("UREAR", "on a used unit"), ("RCH", "close-up"), ("M7", "how far it stands out")],
    detail=[
        "Thumb screw with a knurled side, a low dome and a cross recess, on a thinner collar.",
        "Behind it a light grey metal disc fills the round hole of the wall.",
    ],
    build=["Metal disc in the hole, collar, knurled head with a dome, cross recess."],
)
hx = lambda L: [[round(-(a - 71.6), 2), round(-(b - 27.0), 2)] for a, b in L]  # rear drawing -> own axes of the hook
HOOKO = hx(
    [
        (62.8, 16.4),
        (62.8, 24.8),
        (63.1, 27.5),
        (66.2, 36.1),
        (66.8, 36.9),
        (67.9, 37.38),
        (75.2, 37.38),
        (76.3, 36.95),
        (77.0, 36.1),
        (80.15, 27.5),
        (80.4, 24.8),
        (80.4, 16.4),
    ]
)
P.part(
    "cord_hook",
    "Cord hook",
    "other",
    dict(
        w=drw(17.60, "M12R", "foot, x 62.8 to 80.4"),
        hgt=rear(20.98, "z 16.40 to 37.38"),
        protrude=drw(7.27, "M7", "behind the rear edge"),
    ),
    dims=dict(
        front_plate_t=drw(3.05, "M7", "from the line at 4.22 to 7.27"),
        front_plate_bevel=rear(0.5, "double outline"),
        top_w=rear(7.3, "upper edge between its round corners"),
        corner_z=rear(27.5, "the sides lean in from here", 0.2),
        arch_w=rear(15.0, "cut-out of the front plate in front of the screw"),
        arch_h=rear(6.75, "from the lower edge"),
        arch_corner_r=rear(2.5, "cut-out"),
        foot_t=est(2.2, "usual for ABS", 0.8),
        screw_dia=rear(6.3, "screw in the foot"),
        cable_gap=drw(4.2, "M7", "between wall and front plate", 0.5),
    ),
    look=dict(type="label"),
    profile=solids(
        dict(xy=HOOKO, h=3.05, at=[0, 0, 4.22], round=0.45),
        dict(box=[15.0, 14.0, 5], r=2.5, at=[0, 10.6, 3.6], cut=True),
        dict(box=[17.4, 8.4, 2.4], at=[0, 6.4, -0.9]),
        dict(box=[1.3, 8.4, 5.6], at=[-8.1, 6.4, -0.8]),
        dict(box=[1.3, 8.4, 5.6], at=[8.1, 6.4, -0.8]),
        dict(box=[15.4, 1.6, 5.4], at=[0, 2.6, -0.8]),
        src="M12R+M7+UREAR2",
        base=OUT,
        tol=0.5,
    ),
    material="ABS (est)",
    colour="#1c1c1d",
    finish="fine matt grain",
    maker_part="DNK6084",
    refs=RRE
    + [
        ("UREAR2", "on a used unit"),
        ("RMIC", "edge of it"),
        ("M7", "how far it stands out"),
        ("SR2", "the same part number on the sister unit"),
    ],
    detail=[
        "A front plate with slanted upper corners stands 4.2 mm in front of the wall; an arch at its foot shows the screw.",
        "The USB cable is laid into the top of the hook, the cord of the power supply into its bottom (quick start guide).",
    ],
    build=[
        "Front plate with a small bevel, arch cut out at its foot.",
        "Foot plate on the wall, a web on each side and one above the screw.",
    ],
    unknown=["the webs behind the front plate"],
)
P.part(
    "power_switch",
    "STANDBY/ON key between two ribs",
    "switch",
    dict(
        w=rear(19.72, "ribs, x 34.15 to 53.87"),
        hgt=rear(14.52, "ribs, z 10.34 to 24.86"),
        protrude=drw(4.21, "M7", "ribs behind the rear edge; the key itself 4.0"),
    ),
    dims=dict(
        key_w=drw(15.69, "M7", "key at its foot; its flat face 14.1", 0.3),
        key_h=rear(11.4, "key at its foot; its flat face 9.92", 0.4),
        key_face_w=rear(14.13, "F3"),
        key_face_h=rear(9.92, "F3"),
        key_corner_r=rear(1.04, "F3", 0.3),
        key_out=drw(4.0, "M7", "key not pressed in: STANDBY"),
        rib_w=rear(1.42, "each rib"),
        rib_h=rear(14.52, "each rib"),
    ),
    look=dict(type="switch", style="push"),
    profile=solids(
        dict(inset=[[0, -6], [0, 3.05], [0.12, 3.5], [0.4, 3.85], [0.8, 4.0]], w=15.69, d=11.4, r=1.6, colour="#232324"),
        *[
            dict(
                pts=[[-7.26, -1.2], [-7.0, 1.2], [-4.9, 3.9], [-4.4, 4.21], [4.4, 4.21], [4.9, 3.9], [7.0, 1.2], [7.26, -1.2]],
                d=1.42,
                at=[s * 9.15, 0, 0],
                turn=90,
                round=0.3,
            )
            for s in (-1, 1)
        ],
        src="M12R+M7+UREAR2",
        base=OUT,
        tol=0.4,
    ),
    material="ABS (est)",
    colour="#232324",
    finish="satin key, matt ribs",
    motion=dict(kind="press", axis="-out", travel_mm=est(2.5, "usual push switch ASG1102", 1)),
    maker_part="DAC2306 on ASG1102",
    refs=RRE + [("UREAR2", "on a used unit, key not pressed in"), ("M7", "key and ribs from above")],
    detail=[
        "An upright rib on each side guards the key; the ribs slope back to the wall at both ends.",
        "Out = STANDBY, pressed in = ON (two small signs beside it).",
    ],
    build=["Key with a rounded front edge in a dark opening, two ribs beside it."],
    unknown=["how far it goes in when it is on"],
)
P.part(
    "slide_switch",
    "Slide switch (LINE/PHONO, PC MIX)",
    "switch",
    dict(w=rear(8.26, "opening F9"), hgt=rear(5.36, "opening F9"), protrude=drw(2.19, "M7", "ribbed knob behind the rear edge")),
    dims=dict(
        opening_corner_r=rear(1.1, "opening"),
        knob_w=rear(2.5, "x 265.2 to 267.7"),
        knob_h=rear(4.5, "z 14.35 to 18.93, with its lower step", 0.2),
        rib_count=drw(8, "M12R", "lines on the knob", 1),
        rib_part_h=rear(3.0, "ribbed part"),
    ),
    look=dict(type="switch", positions=2),
    profile=solids(
        dict(box=[8.2, 5.3, 0.3], r=1.1, at=[0, 0, -3.9], colour="#050505"),
        dict(box=[2.5, 4.5, 5.3], at=[0.78, 0.4, -3.9], colour="#222223"),
        dict(box=[2.5, 3.0, 0.9], at=[0.78, -0.3, 1.29], colour="#222223"),
        *[dict(box=[0.3, 3.4, 1.2], at=[0.78 + d, -0.3, 1.2], cut=True) for d in (-0.9, -0.3, 0.3, 0.9)],
        src="M12R+M7+REAR",
        base=OUT,
        tol=0.4,
    ),
    material="black plastic",
    colour="#222223",
    finish="satin",
    motion=dict(kind="slide", axis="x", travel_mm=rear(2.0, "distance of the two printed dots", 0.4)),
    maker_part="DSH1025",
    refs=RRE + [("UREAR", "both switches on a used unit"), ("RCH", "close-up"), ("M7", "knobs from above")],
    detail=["Small ribbed knob that sticks out of an oblong opening; two printed dots below it show the positions."],
    build=["Dark opening, ribbed knob on one side of it."],
)
P.part(
    "kensington_slot",
    "Security slot",
    "socket",
    dict(w=rear(3.5, "slot"), hgt=rear(7.3, "slot"), protrude=est(0.05, "an opening, nothing stands out", 0.05)),
    dims=dict(corner_r=est(0.6, "standard slot", 0.2), depth=est(4.5, "usual depth", 1.5)),
    look=dict(type="socket", style="kensington"),
    profile=solids(
        dict(box=[3.4, 7.2, 0.2], r=0.5, at=[0, 0, -4.8]),
        dict(rz=[[0, -4.8], [0.3, -4.8], [0.3, 0.05], [0, 0.05]], colour="#030303", at=[0, 3.2, 0]),
        src="M12R",
        base=OUT,
    ),
    material="opening in the case",
    colour="#030303",
    finish="dark",
    standard="kensington-slot",
    refs=RRE + [("UREAR", "on a used unit")],
    build=["The slot is cut into the wall; behind it it is dark."],
)
P.parts["kensington_slot"]["profile"]["solids"] = P.parts["kensington_slot"]["profile"]["solids"][:1]


def screw(id, name, dia, h, cross, w, colour, refs, number, finish, **kw):
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=est(h, "usual pan head", 0.5)),
        look=dict(type="screw"),
        dims=dict(cross_len=cross, cross_w=w),
        profile=solids(
            dict(rz=[[0, 0], [dia / 2, 0], [dia / 2, h * 0.4], [dia * 0.42, h * 0.8], [dia * 0.26, h], [0, h]]),
            dict(box=[float(cross), float(w), 1.3], at=[0, 0, h - 0.8], cut=True),
            dict(box=[float(w), float(cross), 1.3], at=[0, 0, h - 0.8], cut=True),
            src="M12R",
            tol=0.3,
            base="the sheet it holds",
        ),
        material="steel",
        colour=colour,
        finish=finish,
        maker_part=number,
        refs=refs,
        build=["Pan head with a cross recess."],
        **kw,
    )


DARKS = ("#4b4b4e", "dark zinc, half glossy")
screw(
    "screw_socket",
    "Screw of the XLR and RCA sockets",
    rear(5.35, "head"),
    1.7,
    rear(3.92, "cross"),
    rear(0.95, "cross", 0.2),
    DARKS[0],
    RRE + [("UREAR", "four at the XLR pair, one at each RCA pair"), ("RBOOTH", "close-up")],
    "BPZ30P080FTB or BBZ30P080FTB",
    DARKS[1],
)
screw(
    "screw_usb",
    "Screw of the USB socket",
    rear(5.0, "head"),
    1.7,
    rear(3.0, "cross", 0.4),
    rear(0.9, "cross", 0.2),
    DARKS[0],
    RRE + [("UREAR2", "on a used unit"), ("RMIC", "close-up")],
    "BPZ30P080FNI",
    DARKS[1],
)
screw(
    "screw_hook",
    "Screw of the cord hook",
    rear(6.3, "head"),
    2.1,
    rear(3.7, "cross"),
    rear(0.80, "cross", 0.2),
    "#a5a7a8",
    RRE + [("UREAR2", "on a used unit: silver, with worn edges")],
    "PPZ30P080FTB",
    "zinc, silver grey",
)

# ---- front wall -------------------------------------------------------------------------------------------------------------------
RFR = [("M12F", "drawn from the front"), ("FRONT", "straight front render"), ("UFRONT", "on a used unit")]
P.part(
    "phones_635",
    "PHONES jack, 6.35 mm",
    "socket",
    dict(dia=front(11.17, "black ring"), protrude=est(0.6, "low ring round the hole", 0.4)),
    dims=dict(
        ring_inner_dia=front(10.58, "inner line"),
        bush_dia=front(9.98, "gold bush"),
        hole_dia=front(7.01, "hole"),
        hole_edge_dia=front(6.41, "inner edge"),
    ),
    look=dict(type="socket", style="jack_6_35"),
    profile=solids(
        dict(rz=[[5.0, -7], [5.58, -7], [5.58, 0.4], [5.4, 0.6], [5.0, 0.6], [5.0, -7]], colour="#0c0c0d"),
        dict(rz=[[3.5, -7], [5.0, -7], [5.0, 0.3], [3.7, -0.5], [3.5, -0.8], [3.5, -7]], colour="#d9b25a", metal=True),
        dict(cyl=[7.0, 0.3], at=[0, 0, -7], colour="#040404"),
        src="M12F+UFRONT",
        base=OUT,
        tol=0.4,
    ),
    material="gold-coloured bush in a black ring",
    colour="#d9b25a bush, #0c0c0d ring",
    finish="bright metal",
    standard="jack-6.35-panel",
    maker_part="DKN1622",
    refs=RFR,
    detail=["The gold mouth falls inward like a funnel."],
    build=["Black ring, gold funnel, dark hole."],
    unknown=["how far the ring stands out"],
)
P.part(
    "phones_35",
    "PHONES jack, 3.5 mm",
    "socket",
    dict(dia=front(7.58, "black ring"), protrude=est(0.3, "low ring round the hole", 0.4)),
    dims=dict(ring_inner_dia=front(6.99, "inner line"), bush_dia=front(5.99, "bush"), hole_dia=front(3.59, "hole")),
    look=dict(type="socket", style="jack_3_5"),
    profile=solids(
        dict(rz=[[1.8, -6], [3.79, -6], [3.79, 0.1], [3.6, 0.3], [3.0, 0.3], [2.8, 0], [1.8, 0], [1.8, -6]]),
        dict(cyl=[3.6, 0.3], at=[0, 0, -6], colour="#030303"),
        src="M12F",
        base=OUT,
        tol=0.4,
    ),
    material="black plastic",
    colour="#0c0c0d",
    finish="satin",
    standard="jack-3.5-panel",
    maker_part="XKN3017",
    refs=RFR,
    build=["Black ring with a dark hole."],
    unknown=["how far the ring stands out"],
)
# ==== places ======================================================================================================================
dx1 = float(DX)
XY = lambda f, dx=0.0: moved(T[f], dx)
DXC = photo(77.94, "TOPR", "CH 1 column against the CH 2 column: knobs, keys and words on the straight render", 0.08)
c1 = lambda q: (q[0] - DXC, q[1])  # CH 2 -> CH 1
P.place("upper_case", "body", float(MX), float(MY), 0)
P.place("bottom_case", "bottom", float(MX), float(MY), 0, parent="body")
P.place("top_cover", "cover", float(MX), float(MY), float(H) - 1.0, parent="body")
FEET = ((59.72, 19.5), (492.7, 19.5), (276.3, 122.8), (276.3, 198.0), (59.72, 299.6), (492.7, 299.6))
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{i + 1}",
        front(x, "foot of the front view"),
        drw(y, "SM53", "sketch of the underside", 5),
        0,
        parent="bottom",
    )
for i, (x, y) in enumerate(HOLES):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        drw(x, "SM53", "sketch of the underside", 6),
        drw(y, "SM53", "sketch of the underside", 6),
        est(7.5, "on the floor of its well", 3),
        parent="bottom",
        face="bottom",
    )
JOGROT = dict(
    left=photo(-0.35, "TOPR", "phase of the scoops on the maker picture; any angle is right", 0.3),
    right=photo(11.8, "TOPR", "phase of the scoops on the maker picture; any angle is right", 0.3),
)
HUBZ = float(H) + 15.0 - 4.6
PLZ = float(H) + 14.2
for s, n, fx, dx in (("left", "left", "FX1", 0.0), ("right", "right", "FX2", dx1)):
    m, q = (lambda x: dict(manual_ref=f"deck {x}")), (lambda f: XY(f, dx))
    knobs = dict(scale=dict(dots=8, r_mm=9.5, centre_mark=True))
    for i, f in enumerate(("F2068", "F2143", "F2218")):
        P.put("knob", f"{s}.fx{i + 1}", q(f), s, f"{fx} knob {i + 1}", label=str(i + 1), manual_ref="effect 1", **knobs)
    P.put(
        "knob_release",
        f"{s}.release_fx",
        q("F2479"),
        s,
        "Release FX, turn and press",
        label="RELEASE FX",
        sublabel="MODE",
        manual_ref="effect 2",
    )
    for i, f in enumerate(("F2300", "F2306", "F2294")):
        P.put(
            "key_fx", f"{s}.fx{i + 1}_on", q(f), s, f"{fx} {i + 1} on", cap_text="ON", sublabel="FX SELECT", manual_ref="effect 3"
        )
    P.place("pair_well", f"{s}.beat_well", XY("F1319", dx).x, T["F1319"].y, float(H))
    P.put(
        "key_beat",
        f"{s}.beat_back",
        q("F1318"),
        s,
        "FX beat, shorter",
        cap_text="◄",
        sublabel="AUTO",
        group_label="BEAT",
        manual_ref="effect 4",
    )
    P.put(
        "key_beat",
        f"{s}.beat_fwd",
        q("F1321"),
        s,
        "FX beat, longer",
        cap_text="►",
        sublabel="TAP",
        group_label="BEAT",
        manual_ref="effect 5",
    )
    P.put(
        "key_reverse",
        f"{s}.slip_reverse",
        q("F1297"),
        s,
        "Slip reverse",
        cap_text="—",
        label="SLIP REVERSE",
        sublabel="REVERSE",
        **m("r"),
    )
    P.put(
        "key_grid",
        f"{s}.grid_adjust",
        q("F1300"),
        s,
        "Grid adjust",
        label="ADJUST",
        sublabel="1/2X",
        group_label="GRID",
        **m("o"),
    )
    P.put("key_grid", f"{s}.grid_slide", q("F1306"), s, "Grid slide", label="SLIDE", sublabel="2X", group_label="GRID", **m("p"))
    if s == "left":
        P.put(
            "key_grid",
            "left.panel",
            (seen(24.83, "opening 17.08 to 32.58"), seen(18.96, "opening 15.19 to 22.72")),
            s,
            "Panel: shows and hides the effect panel; held long: standby",
            label="PANEL",
            sublabel="WAKE UP",
            **m("s"),
        )
    P.place("needle_frame", f"{s}.needle_frame", T["F2405"].x + dx, T["F2405"].y, float(H))
    P.put("needle_strip", f"{s}.needle", q("F2432"), s, "Needle search", label="NEEDLE SEARCH", z_base=float(H) - 1.7, **m("2"))
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        q("F2334"),
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(
            x=seen(196.745, "middle of the slit") + dx,
            y0=seen(23.43, "end of the slit"),
            y1=seen(90.57, "end of the slit"),
            w=seen(3.01, "slit"),
        ),
        scale=dict(x0=186.72 + dx, x1=206.76 + dx, y0=26.93, y1=87.06, ticks=13, major_every=6, line_mm=0.5, major_line_mm=1.0),
        **m("3"),
    )
    P.put(
        "key_reverse",
        f"{s}.master_tempo",
        q("F1293"),
        s,
        "Master tempo",
        cap_text="—",
        label="MASTER TEMPO",
        sublabel="TEMPO RANGE",
        **m("4"),
    )
    P.place("ring_slip", f"{s}.slip_ring", T["F1290"].x + dx, T["F1290"].y, float(H))
    P.put("key_slip", f"{s}.slip", q("F1288"), s, "Slip", label="SLIP", sublabel="VINYL", **m("q"))
    jx, jy = T["F1325"].x + dx, T["F1325"].y
    P.place("jog_ring", f"{s}.jog_ring", jx, jy, float(H))
    P.put("jog_rim", f"{s}.jog", q("F1325"), s, "Jog wheel", rot_deg=JOGROT[s], **m("1"))
    P.place("jog_plate", f"{s}.jog_plate", jx, jy, PLZ, parent=f"{s}.jog")
    P.place("jog_hub", f"{s}.jog_hub", jx, jy, HUBZ, parent=f"{s}.jog")
    P.place("jog_display", f"{s}.jog_display", jx, jy, HUBZ + 0.4, parent=f"{s}.jog")
    P.place("shift_well", f"{s}.shift_well", T["F1267"].x + dx, T["F1267"].y, float(H))
    P.put("key_shift", f"{s}.shift", q("F1264"), s, "Shift", cap_text="SHIFT", **m("n"))
    P.place("ring_sync", f"{s}.sync_ring", T["F1276"].x + dx, T["F1276"].y, float(H))
    P.put("key_sync", f"{s}.sync", q("F1274"), s, "Sync", cap_text="SYNC", sublabel="MASTER", **m("m"))
    P.place("ring_transport", f"{s}.cue_ring", T["F1175"].x + dx, T["F1175"].y, float(H))
    P.put("key_cue", f"{s}.cue", q("F1173"), s, "Cue", cap_text="CUE", **m("l"))
    P.place("ring_transport", f"{s}.play_ring", T["F1171"].x + dx, T["F1171"].y, float(H))
    P.put("key_play", f"{s}.play", q("F1168"), s, "Play / pause", cap_icon="play_pause", label="PLAY/PAUSE", **m("k"))
    P.put(
        "key_seq_load",
        f"{s}.seq_load",
        q("F2011"),
        s,
        "Sequencer: load sequence",
        cap_text="LOAD",
        sublabel="QUANTIZE",
        group_label="SEQUENCER",
        **m("a"),
    )
    P.place("ring_capture", f"{s}.capture_ring", T["F2035"].x + dx, T["F2035"].y, float(H))
    P.put("key_capture", f"{s}.capture", q("F2033"), s, "Capture", label="CAPTURE", sublabel="SLICER CAPTURE", **m("b"))
    P.put(
        "key_overdub",
        f"{s}.overdub",
        q("F2036"),
        s,
        "Overdub",
        label="OVERDUB",
        sublabel="SAVE",
        cap_icon="record",
        group_label="SEQUENCER",
        **m("c"),
    )
    P.put(
        "key_seq_start",
        f"{s}.seq_start",
        q("F2040"),
        s,
        "Sequencer start",
        label="START",
        sublabel="SLOT",
        cap_text="►",
        group_label="SEQUENCER",
        **m("d"),
    )
    for f, i, a, b, k in (
        ("F1177", "hot_cue", "HOT CUE", "BEAT JUMP", "e"),
        ("F1180", "pad_fx", "PAD FX1", "PAD FX2", "f"),
        ("F1183", "slicer", "SLICER", "SLICER LOOP", "g"),
        ("F1186", "sampler", "SAMPLER", "SEQUENCE CALL", "h"),
    ):
        P.put(f"key_mode_{i}", f"{s}.mode_{i}", q(f), s, f"{a} mode", cap_text=a, sublabel=b, **m(k))
    P.put(
        "key_auto_loop",
        f"{s}.auto_loop",
        q("F2009"),
        s,
        "Auto beat loop",
        cap_text="AUTO BEAT LOOP",
        sublabel="ACTIVE LOOP",
        group_label="LOOP",
        **m("5"),
    )
    for w, a, b, i, j, ta, tb, sa, sb, na, nb, ka, kb, g in (
        (
            "F1244",
            "F1243",
            "F1246",
            "loop_half",
            "loop_double",
            "1/2X",
            "2X",
            "LOOP MOVE",
            "LOOP MOVE",
            "Loop half",
            "Loop double",
            "6",
            "7",
            "BEAT",
        ),
        (
            "F1233",
            "F1232",
            "F1235",
            "loop_in",
            "loop_out",
            "IN",
            "OUT",
            "RE- TRIGGER",
            "RELOOP/ EXIT",
            "Loop in",
            "Loop out",
            "8",
            "9",
            "4 BEAT",
        ),
    ):
        P.place("pair_well", f"{s}.{i}_well", T[w].x + dx, T[w].y, float(H))
        P.put("key_loop", f"{s}.{i}", q(a), s, na, cap_text=ta, sublabel=sa, group_label=g, **m(ka))
        P.put("key_loop", f"{s}.{j}", q(b), s, nb, cap_text=tb, sublabel=sb, group_label=g, **m(kb))
    P.place("pair_well", f"{s}.parameter_well", T["F1219"].x + dx, T["F1219"].y, float(H))
    P.put(
        "key_parameter",
        f"{s}.parameter_back",
        q("F1218"),
        s,
        "Parameter, back",
        cap_text="◄",
        sublabel="PARAMETER2",
        group_label="PARAMETER1",
        **m("j"),
    )
    P.put(
        "key_parameter",
        f"{s}.parameter_fwd",
        q("F1221"),
        s,
        "Parameter, next",
        cap_text="►",
        sublabel="PARAMETER2",
        group_label="PARAMETER1",
        **m("j"),
    )
    LIT = ("#1e80cf", "#64c93d", "#948fdc", "#80d2e8", "#84c5d5", "#4d54c0", "#6dd29f", "#1c6acf")
    for i, f in enumerate(("F1159", "F1105", "F1141", "F1150", "F1096", "F1114", "F1123", "F1132")):
        P.put("pad", f"{s}.pad{i + 1}", q(f), s, f"Pad {i + 1}", lit_color=LIT[i], **m("i"))

C2 = lambda f, y=None: (T[f].x, y if y is not None else T[f].y)
for c, d in ((1, -DXC), (2, 0.0)):
    at = lambda f, y=None: (T[f].x + d, y if y is not None else T[f].y)
    P.put(
        "key_load",
        f"mixer.load_{c}",
        at("F4424"),
        "mixer",
        f"Load to deck {c}",
        cap_text="LOAD",
        sublabel=("BPM", "ARTIST")[c - 1],
        label="INST. DOUBLES",
        manual_ref="browser",
    )
    well_y = (T["F4538"].x + d, T["F4538"].y)
    P.place("switch_well", f"mixer.input_well_{c}", *well_y, float(H))
    P.put(
        "input_switch",
        f"mixer.input_{c}",
        (seen(237.6, "lever in the middle position") + d + float(DXC), seen(43.6, "lever", 0.2)),
        "mixer",
        f"Input: deck {c}, deck {c + 2} or PHONO/LINE",
        label=f"DECK{c}",
        sublabel=f"DECK{c + 2}",
        positions=[f"DECK{c}", f"DECK{c + 2}", "PHONO/ LINE"],
        manual_ref="mixer 1",
    )
    P.put(
        "knob_trim",
        f"mixer.trim_{c}",
        at("F4459", seen(66.85, "middle of the printed scale; the drawing has it 0.45 lower")),
        "mixer",
        f"Trim {c}",
        label="TRIM",
        scale=dict(dots=9, r_mm=8.5),
        manual_ref="mixer 2",
    )
    for f, i, t in (("F3189", "hi", "HI"), ("F3420", "mid", "MID"), ("F3262", "low", "LOW")):
        P.put(
            "knob",
            f"mixer.{i}_{c}",
            at(f),
            "mixer",
            f"EQ {t} {c}",
            label=t,
            group_label="EQ",
            scale=dict(dots=8, r_mm=9.5, centre_mark=True),
            manual_ref="mixer 3",
        )
    P.put(
        "knob_filter",
        f"mixer.filter_{c}",
        (seen(315.49, "middle of the printed arc") + d, seen(177.0, "middle of the printed arc")),
        "mixer",
        f"Filter {c}",
        label="FILTER",
        scale=dict(arc=True, arc_r_mm=9.7),
        manual_ref="mixer 5",
    )
    P.put(
        "key_cue_phones",
        f"mixer.cue_{c}",
        at("F4533"),
        "mixer",
        f"Headphones cue {c}",
        cap_text="CUE",
        sublabel="TAP",
        manual_ref="mixer 6",
    )
    sx = seen(315.6, "slit 314.0 to 317.15") + d
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (sx, photo(244.0, "TOPR", "shown at 5 of 10", 0.3)),
        "mixer",
        f"Channel fader {c}",
        sublabel="CH FADER START",
        slot=dict(x=sx, y0=seen(218.4, "end of the slit"), y1=seen(269.8, "end of the slit"), w=seen(3.1, "slit")),
        scale=dict(
            x0=302.45 + float(d),
            x1=328.45 + float(d),
            y0=222.05,
            y1=266.05,
            ticks=11,
            major_every=10,
            line_mm=0.35,
            major_line_mm=1.1,
        ),
        manual_ref="mixer 7",
    )
P.place("ring_browse", "mixer.browse_ring", T["F4332"].x, T["F4332"].y, float(H))
P.put("browse_knob", "mixer.browse", T["F4332"], "mixer", "Browse, turn and press", manual_ref="browser")
P.put("key_back", "mixer.back", T["F4818"], "mixer", "Back", label="BACK", sublabel="AREA", manual_ref="browser")
P.put(
    "key_back",
    "mixer.tag_track",
    T["F4815"],
    "mixer",
    "Tag track",
    label="TAG TRACK",
    sublabel="RELATED TRACKS",
    manual_ref="browser",
)
for f, i, t, k in (
    ("F4618", "master_level", "MASTER LEVEL", "9"),
    ("F4673", "booth_monitor", "BOOTH MONITOR", "b"),
    ("F4727", "headphones_mixing", "HEADPHONES MIXING", "c"),
    ("F4780", "sampler_volume", "SAMPLER VOLUME", "f"),
):
    P.put(
        "knob_level",
        f"mixer.{i}",
        T[f],
        "mixer",
        t.capitalize(),
        label=t,
        scale=dict(dots=8, r_mm=9.5, centre_mark=True),
        manual_ref=f"mixer {k}",
    )
P.put(
    "key_sampler_sync",
    "mixer.sampler_sync",
    T["F4812"],
    "mixer",
    "Sampler sync",
    cap_text="SYNC",
    sublabel="MASTER",
    manual_ref="mixer d",
)
P.put(
    "key_sampler_cue",
    "mixer.sampler_cue",
    T["F4809"],
    "mixer",
    "Headphones cue: sampler",
    cap_text="CUE",
    sublabel="TAP",
    manual_ref="mixer e",
)
P.put(
    "meter_lens",
    "mixer.level_meter",
    T["F4820"],
    "mixer",
    "Level of CH 1, MASTER and CH 2",
    label="LEVEL",
    manual_ref="mixer a",
    leds=dict(
        count=6,
        pitch=8.02,
        y0=223.92,
        columns=[265.22, 274.74, 278.47, 287.87],
        w=1.41,
        d=6.0,
        colors=["#ff3a18", "#ffdf28", "#ffdf28", "#f0ff10", "#f0ff10", "#f0ff10"],
        shape="rect",
        note="six groups in each column, from the rear; a group is 4 small lights (CH 1, CH 2) or 2 long lights (MASTER L, R)",
    ),
)
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (seen(276.5, "shown in the middle"), seen(301.0, "middle of the slit")),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(
        y=seen(301.05, "slit 299.5 to 302.6"),
        x0=seen(250.6, "end of the slit"),
        x1=seen(302.9, "end of the slit"),
        w=seen(3.1, "slit"),
    ),
    scale=dict(x0=255.0, x1=298.0, y0=288.12, y1=313.92, ticks=9, major_every=4, line_mm=0.5, major_line_mm=1.0),
    manual_ref="mixer 8",
)

# ---- rear and front
r_ = lambda x: dict(face="rear", manual_ref=f"rear {x}")
for i, f, c, t in (("ch1", "F797", "F798", "CH 1"), ("ch2", "F799", "F800", "CH 2"), ("master2", "F361", "F362", "MASTER")):
    k = "3" if i == "master2" else "5"
    what = "Master out 2" if i == "master2" else f"{t} in"
    P.put("rca_white", f"rear.{i}_l", R[f], "rear", f"{what}, left", label="L", group_label=t, style="rca_white", **r_(k))
    P.put("rca_red", f"rear.{i}_r", R[c], "rear", f"{what}, right", label="R", group_label=t, style="rca_red", **r_(k))
for f, i, sc in (("F11", "ch1", "F456"), ("F12", "ch2", "F470"), ("F13", "master2", "F269")):
    P.place("rca_plate", f"rear.{i}_plate", R[f].x, BD + 1.0, R[f].z, face="rear", parent="body")
    P.place("screw_socket", f"rear.{i}_screw", R[sc].x, BD, R[sc].z, face="rear", parent=f"rear.{i}_plate")
P.place(
    "xlr_plate",
    "rear.xlr_plate",
    rear(357.885, "middle of the pair"),
    BD + 1.0,
    rear(24.6, "middle of the sockets"),
    face="rear",
    parent="body",
)
for i, x, t in (("l", 344.89, "left"), ("r", 370.88, "right")):
    P.put(
        "xlr_out",
        f"rear.master1_{i}",
        (rear(x, "middle of the circles"), rear(24.6, "middle of the circles")),
        "rear",
        f"Master out 1, {t}",
        label=i.upper(),
        group_label="MASTER",
        **r_("4"),
    )
for i, (x, z) in enumerate(PINS):
    P.place("screw_socket", f"rear.xlr_screw_{i + 1}", rear(x, "head"), BD, rear(z, "head"), face="rear", parent="rear.xlr_plate")
P.put(
    "jack_635",
    "rear.booth_l",
    (rear(443.36, "circles"), rear(18.60, "circles")),
    "rear",
    "Booth out, left",
    label="L",
    group_label="BOOTH",
    **r_("2"),
)
P.put(
    "jack_635",
    "rear.booth_r",
    (rear(473.35, "circles"), rear(18.60, "circles")),
    "rear",
    "Booth out, right",
    label="R",
    group_label="BOOTH",
    **r_("2"),
)
P.put("jack_635", "rear.mic", (rear(173.96, "circles"), rear(18.60, "circles")), "rear", "Microphone in", label="MIC", **r_("9"))
P.place("usb_plate", "rear.usb_plate", R["F4"].x, BD + 1.0, R["F4"].z + 1.88, face="rear", parent="body")
P.put("usb_b", "rear.usb", R["F4"], "rear", "USB", label="USB", **r_("a"))
P.place("screw_usb", "rear.usb_screw", R["F484"].x, BD, R["F484"].z, face="rear", parent="rear.usb_plate")
P.put("dc_jack", "rear.dc_in", R["F3656"], "rear", "DC IN 12 V", label="DC IN", sublabel="12 V", **r_("b"))
P.put("gnd_terminal", "rear.signal_gnd", R["F783"], "rear", "Signal earth terminal", label="SIGNAL GND", **r_("8"))
P.put(
    "slide_switch",
    "rear.line_phono",
    R["F9"],
    "rear",
    "CH 1/CH 2: LINE or PHONO",
    label="CH1/CH2",
    sublabel="LINE PHONO",
    positions=["LINE", "PHONO"],
    **r_("6"),
)
P.put(
    "slide_switch",
    "rear.pc_mix",
    R["F10"],
    "rear",
    "PC MIX on or off",
    label="PC MIX",
    sublabel="ON OFF",
    positions=["ON", "OFF"],
    **r_("7"),
)
P.put(
    "power_switch",
    "rear.power",
    (rear(44.01, "ribs 34.15 to 53.87"), rear(17.60, "key and ribs")),
    "rear",
    "Standby / on",
    label="STANDBY",
    sublabel="ON",
    **r_("d"),
)
P.put(
    "kensington_slot",
    "rear.lock",
    (rear(497.45, "slot 495.7 to 499.2"), rear(17.95, "slot 14.3 to 21.6")),
    "rear",
    "Kensington security slot",
    **r_("1"),
)
P.place(
    "cord_hook",
    "rear.cord_hook",
    rear(71.6, "x 62.8 to 80.4"),
    0,
    rear(27.0, "own zero point, see the profile"),
    face="rear",
    parent="body",
)
P.place("screw_hook", "rear.hook_screw", R["F65"].x, -1.5, R["F65"].z, face="rear", parent="rear.cord_hook")
P.put(
    "phones_635",
    "front.phones_635",
    (front(124.5, "circles"), front(18.6, "circles")),
    "front",
    "Headphones, 6.35 mm",
    face="front",
    label="PHONES",
    group_label="HEADPHONES",
    manual_ref="front 1",
)
P.put(
    "phones_35",
    "front.phones_35",
    (front(154.45, "circles"), front(18.6, "circles")),
    "front",
    "Headphones, 3.5 mm",
    face="front",
    label="PHONES",
    group_label="HEADPHONES",
    manual_ref="front 1",
)
KY = float(D) + 6.76 - 16.69
for x, i, t, g, k in ((193.45, "headphones_level", "LEVEL", "HEADPHONES", "2"), (359.35, "mic_level", "MIC LEVEL", None, "3")):
    P.put(
        "knob_level",
        f"front.{i}",
        (front(x, "circles"), front(18.6, "circles")),
        "front",
        "Headphones level" if g else "Microphone level",
        face="front",
        label=t,
        face_y=KY,
        protrude=drw(6.76, "M7", "knob in front of the front edge"),
        scale=dict(arc=True, arc_r_mm=9.25),
        manual_ref=f"front {k}",
        **(dict(group_label=g) if g else {}),
    )
# ==== printing ====================================================================================================================
WHITE, FIELD, INK = "#f4f4f4", "#d8d8d8", "#1b1b1c"
r2 = lambda v: round(float(v), 2)


def say(t, x0, y0, x1, y1, src="TOPR", dx=0.0, **k):
    """a printed word: the box round its letters"""
    k.setdefault("color", WHITE)
    P.print(
        "printed_text",
        [r2(x0 + dx), r2(y0), r2(x1 + dx), r2(y1)],
        src,
        text=t,
        size_mm=r2(y1 - y0),
        text_size=r2((y1 - y0) / 0.716),
        **k,
    )


def word(t, x0, y0, x1, y1, dxs=(0.0,), m=0.22, D_=None, **k):
    """the same, box taken from the shapes of the drawing"""
    q = (D_ or T).box(x0 - m, y0 - m, x1 + m, y1 + m)
    for dx in dxs:
        say(t, q.x0, q.y0, q.x1, q.y1, q.src, dx, **k)
    return q


def tag(f, lines, dxs=(0.0,), rect=None, src="M7", of=None, lead=None):
    """light field with dark letters: what the key does together with SHIFT. lines: [(text, x0, y0, x1, y1), ...]"""
    r = rect or [float(v) for v in T[f].rect]
    for i, dx in enumerate(dxs):
        P.print(
            "printed_box",
            [r2(r[0] + dx), r2(r[1]), r2(r[2] + dx), r2(r[3])],
            src,
            color=FIELD,
            corner_r=0.2,
            note="second use of the key above it, with SHIFT",
        )
        for t, *b in lines:
            say(t, *b, src, dx, color=INK)


def bars(rows, line, dxs=(0.0,), src="M7", color=WHITE, **k):
    """straight separate strokes of one width: [x0, y0, x1, y1] along the middle of each stroke"""
    for dx in dxs:
        L = [[r2(a + dx), r2(b), r2(c + dx), r2(d)] for a, b, c, d in rows]
        h = line / 2
        P.print(
            "printed_lines" if len(L) > 1 else "printed_line",
            [
                r2(min(min(q[0], q[2]) for q in L) - h),
                r2(min(min(q[1], q[3]) for q in L) - h),
                r2(max(max(q[0], q[2]) for q in L) + h),
                r2(max(max(q[1], q[3]) for q in L) + h),
            ],
            src,
            points=L if len(L) > 1 else [L[0][:2], L[0][2:]],
            line_mm=line,
            color=color,
            **k,
        )


def path(pts, line, dxs=(0.0,), src="M7", color=WHITE, **k):
    for dx in dxs:
        L = [[r2(a + dx), r2(b)] for a, b in pts]
        h = line / 2
        P.print(
            "printed_path",
            [
                r2(min(q[0] for q in L) - h),
                r2(min(q[1] for q in L) - h),
                r2(max(q[0] for q in L) + h),
                r2(max(q[1] for q in L) + h),
            ],
            src,
            points=L,
            line_mm=line,
            color=color,
            **k,
        )


def bow(cx, cy, r, a0, a1, n=8):
    return [
        [cx + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), cy - r * math.cos(math.radians(a0 + (a1 - a0) * i / n))]
        for i in range(n + 1)
    ]


def frame(x0, y0, x1, y1, r, gaps_top=(), gaps_low=()):
    """strokes of a rounded frame, open where a word stands in it"""
    out = []
    for y, gaps in ((y0, gaps_top), (y1, gaps_low)):
        x = x0 + r
        for a, b in list(gaps) + [(x1 - r, None)]:
            out.append([[x, y], [a, y]])
            x = b
    out += [[[x0, y0 + r], [x0, y1 - r]], [[x1, y0 + r], [x1, y1 - r]]]
    out += [
        bow(x0 + r, y0 + r, r, -90, 0, 4),
        bow(x1 - r, y0 + r, r, 0, 90, 4),
        bow(x1 - r, y1 - r, r, 90, 180, 4),
        bow(x0 + r, y1 - r, r, 180, 270, 4),
    ]
    return out


def tri(x0, y0, x1, y1, way, **k):
    """filled triangle, drawn as strokes that lie side by side; way = where its point looks"""
    n = max(4, int((y1 - y0 if way in "<>" else x1 - x0) / 0.16))
    L = []
    for i in range(n):
        u = (i + 0.5) / n
        w = 1 - abs(2 * u - 1)
        if way in "<>":
            y = y0 + (y1 - y0) * u
            L.append([x1, y, x1 - (x1 - x0) * w, y] if way == "<" else [x0, y, x0 + (x1 - x0) * w, y])
        else:
            x = x0 + (x1 - x0) * u
            L.append([x, y1, x, y1 - (y1 - y0) * w] if way == "^" else [x, y0, x, y0 + (y1 - y0) * w])
    return L


def dots(cx, cy, angles, r=9.5, dia=1.0, ends=(7.9, 10.4), tick=(7.8, 10.4), src="TOPR", face="top", w=0.6, **k):
    """dots on a circle round a knob, dashes at both ends, a dash at 12 o'clock"""
    cx, cy = float(cx), float(cy)
    e = ends[1]
    P.print(
        "printed_dots",
        [r2(cx - r - 0.5), r2(cy - e), r2(cx + r + 0.5), r2(cy + r)],
        src,
        face=face,
        centre=[r2(cx), r2(cy)],
        r_mm=r,
        dot_mm=dia,
        angles_deg=list(angles),
        end_dashes=dict(angles_deg=[-150, 150], r0=ends[0], r1=ends[1], w=w),
        color=WHITE,
        **k,
    )
    if tick:
        P.print(
            "printed_line",
            [r2(cx - 0.25), r2(cy - tick[1]), r2(cx + 0.25), r2(cy - tick[0])],
            src,
            points=[[r2(cx), r2(cy - tick[1])], [r2(cx), r2(cy - tick[0])]],
            line_mm=0.5,
            color=WHITE,
            note="mark at the middle",
        )


A8 = (-120, -90, -60, -30, 30, 60, 90, 120)
both_, left_, right_ = (0.0, dx1), (0.0,), (dx1,)

# ---- effect section
for i, f in enumerate(("F2068", "F2143", "F2218")):
    b = ((63.86, 5.02, 65.0, 7.7), (93.94, 5.0, 96.0, 7.7), (123.84, 4.96, 126.0, 7.75))[i]
    word(str(i + 1), *b, dxs=both_)
    word("MIN", 55.10 + 30 * i, 28.72, 59.73 + 30 * i, 30.61, dxs=both_)
    word("MAX", 69.83 + 30.0 * i, 28.72, 75.65 + 30.0 * i, 30.61, dxs=both_)
    for dx in both_:
        dots(T[f].x + dx, T[f].y, A8)
    bars([[64.72 + 30.02 * i, 28.35, 64.72 + 30.02 * i, 34.9]], 0.4, both_, "TOPR", "#dcdcdc")
    bars([[78.57 + 30 * i, 40.01, 80.96 + 30 * i, 40.01]], 0.5, both_, color="#dcdcdc")
    for s, dx in zip(("left", "right"), both_):
        word("ON", 62.19 + 30.04 * i, 38.29, 67.24 + 30.04 * i, 41.07, dxs=(dx,), on=f"{s}.fx{i + 1}_on", color="#9ee0f2")
word("RELEASE FX", 144.59, 6.91, 165.47, 9.55, dxs=both_)
word("BEAT", 150.87, 32.33, 158.66, 34.64, dxs=both_)
for f in ("F1814", "F1823", "F1832"):
    x = float(T[f].x0) - 52.25
    tag(f, [("FX SELECT", 57.33 + x, 45.23, 72.17 + x, 47.41)], both_)
tag("F1865", [("TIME", 145.0, 28.4, 151.29, 30.53)], both_)
path([(142.3, 28.7), (143.3, 29.8), (144.3, 30.35)], 0.3, both_, "TOPR", INK, note="small arrow: turn")
tag("F1857", [("PUSH", 156.2, 28.78, 160.35, 30.27), ("MODE", 161.2, 28.44, 167.46, 30.6)], both_)
path(bow(154.6, 29.52, 0.85, 0, 360, 16), 0.3, both_, "TOPR", INK, note="small circle: press")
tag("F1839", [("AUTO", 143.63, 45.23, 151.36, 47.41)], both_)
tag("F1845", [("TAP", 159.44, 45.28, 164.57, 47.36)], both_)


def icon(f, way, dxs, ons, color):
    q = T[f]
    b = [float(v) for v in q.rect]
    for dx, on in zip(dxs, ons):
        say("◄" if way == "<" else "►", *b, "M7", dx, on=on, color=color)


icon("F1324", "<", both_, ("left.beat_back", "right.beat_back"), "#70cbf3")
icon("F1323", ">", both_, ("left.beat_fwd", "right.beat_fwd"), "#70cbf3")
for t, dx in (("FX1", 0.0), ("FX2", dx1)):
    say(t, 23.22, 38.17, 32.04, 41.83, "M7", dx)
    path(
        [(15.35, 36.75), (37.2, 36.75), (41.85, 40.02), (37.2, 43.3), (15.35, 43.3), (14.9, 42.85), (14.9, 37.2), (15.35, 36.75)],
        0.45,
        (dx,),
        "TOPR",
        note="frame that ends in an arrow head",
    )

# ---- needle search
for x in [62.94 + 3.921 * i for i in range(24)] + [156.835]:
    pass
TICKS = [[62.945 + 3.9125 * i, 55.29, 62.945 + 3.9125 * i, 58.78] for i in range(25)]
bars(TICKS, 0.35, both_, "M7+TOPR", level=-1.3, note="25 lines on the strip, 1.3 mm below the panel")
bars(tri(57.21, 55.09, 58.94, 59.41, "^"), 0.18, both_, level=-1.3, note="triangle")
bars(tri(160.64, 54.9, 162.37, 59.37, "^"), 0.18, both_, level=-1.3, note="triangle")
word("NEEDLE SEARCH", 95.44, 66.14, 124.09, 68.78, dxs=both_)
bars([[50.26, 67.4, 93.44, 67.4], [126.07, 67.4, 169.25, 67.4]], 0.5, both_)

# ---- column at the outer edge
word("SLIP REVERSE", 14.38, 49.14, 35.10, 51.77, dxs=both_)
tag("F1782", [("REVERSE", 18.43, 62.72, 31.06, 64.9)], both_)
word("GRID", 20.64, 75.16, 29.03, 77.79, dxs=both_)
word("ADJUST", 17.96, 80.13, 31.64, 82.77, dxs=both_)
word("SLIDE", 20.32, 101.33, 29.63, 103.83, dxs=both_)
tag("F1805", [("1/2X", 21.8, 93.72, 27.73, 95.9)], both_)
tag("F1800", [("2X", 23.06, 114.77, 26.46, 116.86)], both_)
for q in frame(14.82, 76.48, 34.49, 119.1, 1.5, gaps_top=[(19.6, 30.0)]):
    path(q, 0.45, both_, note="frame round GRID ADJUST and SLIDE, open at its name")
for s, dx in zip(("left", "right"), both_):
    bars([[22.55, 56.775, 27.72, 56.775]], 1.11, (dx,), on=f"{s}.slip_reverse", color="#ff879a")
    bars([[194.23, 108.955, 199.4, 108.955]], 1.11, (dx,), on=f"{s}.master_tempo", color="#ff879a")
say("PANEL", 19.3, 11.25, 30.4, 13.8)
say("WAKE UP", 18.39, 67.28, 31.19, 69.42)
for q in frame(17.47, 66.45, 32.06, 70.13, 0.9):
    path(q, 0.45, left_, "TOPR", note="frame round WAKE UP, only on the left deck")
P.print(
    "printed_dots",
    [14.85, 7.65, 34.85, 26.25],
    "TOPR",
    points=[
        [r2(15.0 + (0.7 if i % 2 else 0) + 1.4 * j), r2(7.85 + 0.7 * i)] for i in range(27) for j in range(14 if i % 2 else 15)
    ],
    dot_mm=0.4,
    color="#c8c8c8",
    note="field of fine dots behind PANEL, only on the left deck; the letters stand in front of it",
)
path(bow(44.3, 7.6, 1.75, 40, 320, 14), 0.5, left_, "TOPR", note="power sign")
bars([[44.3, 3.2, 44.3, 7.2]], 0.5, left_, "TOPR", note="power sign")
P.gaps_power = None

# ---- tempo
word("TEMPO", 190.60, 17.71, 202.92, 20.35, dxs=both_)
bars([[181.65, 27.0, 184.16, 27.0]], 0.5, both_, note="minus")
say("0", 182.05, 55.95, 183.85, 58.05, "TOPR")
say("0", 182.05, 55.95, 183.85, 58.05, "TOPR", dx1)
bars([[181.55, 87.0, 184.25, 87.0], [182.9, 85.65, 182.9, 88.35]], 0.5, both_, "TOPR", note="plus")
word("MASTER", 190.56, 98.47, 202.96, 100.78, dxs=both_)
word("TEMPO", 191.39, 101.47, 202.12, 103.77, dxs=both_)
tag("F1797", [("TEMPO", 192.4, 114.78, 201.1, 116.9), ("RANGE", 192.0, 117.4, 201.72, 119.49)], both_)
word("SLIP", 161.08, 74.4, 168.4, 77.0, dxs=both_, m=0.1)
tag("F1871", [("VINYL", 169.91, 74.64, 177.97, 76.73)], both_)

# ---- round the jog
for dx in both_:
    cx, cy = JX + dx, JY
    P.print(
        "printed_arc",
        [r2(43.08 + dx), 78.56, r2(77.02 + dx), 107.04],
        "M7",
        centre=[r2(cx), r2(cy)],
        r_outer=84.08,
        w_centre=3.22,
        w_ends=3.22,
        arcs=[dict(a0=-48.2, a1=-32.0, w0=3.22, w1=3.22)],
        color=FIELD,
        note="light field that follows the jog, from -49.2 to -31.0 degrees; its two corners away from the jog are round, r 1.6",
    )
    P.print(
        "printed_arc",
        [r2(43.08 + dx), 78.56, r2(77.02 + dx), 107.04],
        "M7",
        centre=[r2(cx), r2(cy)],
        r_outer=80.86,
        w_centre=0.5,
        w_ends=0.5,
        arcs=[dict(a0=-52.55, a1=-27.5, w0=0.5, w1=0.5)],
        color=WHITE,
        note="thin line under the field; it ends in an arrow head on both sides (next two entries)",
    )
    for a, b in ((-52.55, -56.05), (-27.5, -24.04)):
        for k in range(6):
            u = k / 6
            path(
                [
                    [cx + (80.45 + 0.2 * k) * math.sin(math.radians(a)), cy - (80.45 + 0.2 * k) * math.cos(math.radians(a))],
                    [cx + 80.5 * math.sin(math.radians(b)), cy - 80.5 * math.cos(math.radians(b))],
                ],
                0.25,
                left_,
                note="arrow head",
            )
    P.print(
        "printed_arc_text",
        [r2(47.5 + dx), 80.0, r2(74.5 + dx), 106.0],
        "M7",
        centre=[r2(cx), r2(cy)],
        r_mm=81.0,
        from_deg=-44.44,
        to_deg=-35.6,
        size_mm=2.35,
        text="SEARCH",
        color=INK,
    )
    P.print(
        "printed_arc_text",
        [r2(47.5 + dx), 103.0, r2(52 + dx), 106.0],
        "M7",
        centre=[r2(cx), r2(cy)],
        r_mm=81.0,
        from_deg=-46.95,
        to_deg=-45.12,
        size_mm=2.35,
        text="–",
        color=INK,
    )
    P.print(
        "printed_arc_text",
        [r2(61.5 + dx), 82.0, r2(66 + dx), 87.0],
        "M7",
        centre=[r2(cx), r2(cy)],
        r_mm=81.0,
        from_deg=-34.95,
        to_deg=-33.15,
        size_mm=2.35,
        text="+",
        color=INK,
    )
    for sgn, t, b in ((-1, "REV", (64.82, 226.97, 71.51, 229.46)), (1, "FWD", (148.02, 227.08, 155.67, 229.57))):
        path(bow(cx, cy, 80.95, sgn * 145.1, sgn * 156.0, 8), 0.5, left_, note=f"arrow at {t}")
        for k in range(6):
            path(
                [
                    [
                        cx + (80.75 + 0.26 * k) * math.sin(math.radians(sgn * 155.1)),
                        cy - (80.75 + 0.26 * k) * math.cos(math.radians(sgn * 155.1)),
                    ],
                    [cx + 80.95 * math.sin(math.radians(sgn * 158.7)), cy - 80.95 * math.cos(math.radians(sgn * 158.7))],
                ],
                0.25,
                left_,
                note="arrow head",
            )
word("REV", 64.82, 226.97, 71.51, 229.46, dxs=both_, m=0.1)
word("FWD", 148.02, 227.08, 155.67, 229.57, dxs=both_, m=0.1)
bars([[67.16, 224.72, 69.37, 224.72]], 0.38, both_, note="minus over REV")
bars([[150.85, 224.72, 153.05, 224.72], [151.95, 223.62, 151.95, 225.82]], 0.38, both_, "TOPR", note="plus over FWD")

# ---- transport
for s, dx in zip(("left", "right"), both_):
    say("SHIFT", 20.23, 194.4, 29.98, 197.06, "M7", dx, on=f"{s}.shift", color="#2a2a2b")
    say("SYNC", 20.27, 219.53, 30.08, 222.29, "M7", dx, on=f"{s}.sync", color="#1a0a08")
    say("CUE", 20.78, 253.79, 29.82, 257.17, "M7", dx, on=f"{s}.cue", color="#f08033")
    P.print(
        "printed_box",
        [r2(22.25 + dx), 261.29, r2(27.96 + dx), 264.15],
        "M7",
        on=f"{s}.cue",
        color="#111112",
        corner_r=0.2,
        note="black field with the sign: back to the start",
    )
    bars([[23.35, 262.0, 23.35, 263.45]], 0.4, (dx,), "TOPR", "#a9a9aa", on=f"{s}.cue")
    say("◄", 23.7, 261.95, 26.6, 263.5, "TOPR", dx, on=f"{s}.cue", color="#a9a9aa")
    say("►", 19.82, 293.85, 23.98, 297.18, "M7", dx, on=f"{s}.play", color="#a8f000")
    bars([[24.6, 297.1, 26.1, 293.95]], 0.5, (dx,), "M7", "#a8f000", on=f"{s}.play")
    bars([[27.55, 293.85, 27.55, 297.18], [30.05, 293.85, 30.05, 297.18]], 1.35, (dx,), "M7", "#a8f000", on=f"{s}.play")
tag("F1524", [("MASTER", 19.52, 233.94, 31.02, 236.12)], both_)
word("PLAY/PAUSE", 14.80, 275.16, 35.70, 277.76, dxs=both_)

# ---- sequencer and loop
word("SEQUENCER", 183.0, 190.64, 204.5, 193.44, dxs=both_)
bars([[178.1, 191.87, 181.66, 191.87], [205.35, 191.87, 208.91, 191.87]], 0.46, both_)
tag("F1666", [("QUANTIZE", 186.78, 204.23, 200.74, 206.53)], both_)
word("CAPTURE", 163.92, 209.59, 175.69, 211.70, dxs=both_, m=0.12)
say("OVERDUB", 179.92, 209.62, 193.41, 211.72, "M7", color="#e04a58")
say("OVERDUB", 179.92, 209.62, 193.41, 211.72, "M7", dx1, color="#e04a58")
word("START", 196.55, 209.6, 205.17, 211.72, dxs=both_, m=0.12)
tag("F1626", [("SLICER", 165.3, 227.83, 174.25, 229.95), ("CAPTURE", 163.21, 230.4, 176.34, 232.51)], both_)
tag("F1555", [("SAVE", 183.2, 227.75, 190.12, 229.93)], both_)
tag("F1561", [("SLOT", 197.25, 227.75, 204.47, 229.93)], both_)
path(
    [(167.95, 239.95), (169.0, 239.95), (169.75, 239.2), (169.75, 233.5)],
    0.30,
    both_,
    color="#bdbdbd",
    note="thin line from SLICER CAPTURE to the SAMPLER key",
)
for s, dx in zip(("left", "right"), both_):
    say("LOAD", 189.46, 197.21, 198.68, 199.85, "M7", dx, on=f"{s}.seq_load", color="#141415")
    say("►", 199.29, 218.16, 202.62, 220.83, "M7", dx, on=f"{s}.seq_start", color="#ffffff")
    say("AUTO BEAT LOOP", 184.06, 239.04, 203.85, 241.27, "M7", dx, on=f"{s}.auto_loop", color="#fcd4a0")
word("LOOP", 189.0, 232.56, 198.32, 235.19, dxs=both_, m=0.1)
tag("F1575", [("ACTIVE LOOP", 184.21, 245.78, 203.28, 247.96)], both_)
for q in frame(178.63, 234.36, 208.98, 292.72, 1.4, gaps_top=[(187.9, 199.4)]):
    path(q, 0.47, both_, note="frame round the loop keys, open at its name and at -4 BEAT")
word("BEAT", 188.0, 252.76, 199.6, 255.26, dxs=both_, m=0.05)
say("◄", 182.42, 252.8, 185.55, 255.2, "TOPR")
say("◄", 182.42, 252.8, 185.55, 255.2, "TOPR", dx1)
say("►", 201.95, 252.8, 205.09, 255.2, "TOPR")
say("►", 201.95, 252.8, 205.09, 255.2, "TOPR", dx1)
tag(
    "F1608",
    [("LOOP MOVE", 185.9, 266.25, 201.75, 268.44), ("◄", 182.02, 266.4, 184.6, 268.3), ("►", 203.05, 266.4, 205.6, 268.3)],
    both_,
)
for s, dx in zip(("left", "right"), both_):
    q = T.box(
        *[
            v + e
            for v, e in zip(
                [
                    min(float(T[f"F{i}"].x0) for i in range(1248, 1252)),
                    min(float(T[f"F{i}"].y0) for i in range(1248, 1252)),
                    max(float(T[f"F{i}"].x1) for i in range(1248, 1252)),
                    max(float(T[f"F{i}"].y1) for i in range(1248, 1252)),
                ],
                (-0.02, -0.02, 0.02, 0.02),
            )
        ]
    )
    say("1/2X", *q.rect, "M7", dx, on=f"{s}.loop_half", color="#fcd4a0")
    for t, a, b, i in (("2X", 1252, 1253, "loop_double"), ("IN", 1281, 1282, "loop_in"), ("OUT", 1283, 1286, "loop_out")):
        L = [T[f"F{j}"] for j in range(a, b + 1)]
        say(
            t,
            min(float(v.x0) for v in L),
            min(float(v.y0) for v in L),
            max(float(v.x1) for v in L),
            max(float(v.y1) for v in L),
            "M7",
            dx,
            on=f"{s}.{i}",
            color="#fcd4a0",
        )
word("4 BEAT", 182.75, 273.21, 193.59, 275.71, dxs=both_, m=0.1)
bars([[179.47, 274.46, 181.77, 274.46]], 0.54, both_, note="dash from the frame to 4 BEAT")
tag("F1640", [("RE-", 184.0, 286.36, 189.2, 288.4), ("TRIGGER", 180.4, 288.89, 192.87, 291.0)], both_)
tag("F1657", [("RELOOP/", 194.79, 286.32, 207.25, 288.5), ("EXIT", 198.0, 288.86, 204.0, 290.96)], both_)
word("PARAMETER1", 182.98, 294.21, 205.23, 296.72, dxs=both_, m=0.1)
bars([[169.94, 301.84, 178.87, 301.84]], 0.53, both_, note="line from the pads to PARAMETER")
icon("F1225", "<", both_, ("left.parameter_back", "right.parameter_back"), "#ff7b8f")
icon("F1224", ">", both_, ("left.parameter_fwd", "right.parameter_fwd"), "#ff7b8f")
tag(
    "F1591",
    [("PARAMETER2", 185.15, 307.31, 202.4, 309.39), ("◄", 181.69, 307.4, 184.2, 309.3), ("►", 203.3, 307.4, 205.82, 309.3)],
    both_,
)

# ---- pad modes
for s, dx in zip(("left", "right"), both_):
    for t, i, col, *b in (
        ("HOT CUE", "hot_cue", "#ffffff", 57.38, 239.02, 72.25, 241.66),
        ("PAD FX1", "pad_fx", "#8fc9f7", 87.61, 238.94, 102.53, 241.58),
        ("SLICER", "slicer", "#5dffb0", 118.91, 239.05, 131.07, 241.69),
        ("SAMPLER", "sampler", "#c5a6ff", 147.0, 239.04, 163.32, 241.65),
    ):
        say(t, *b, "M7", dx, on=f"{s}.mode_{i}", color=col)
tag("F1514", [("BEAT JUMP", 56.97, 245.77, 72.53, 247.9)], both_)
tag("F1531", [("PAD FX2", 88.75, 245.79, 100.65, 247.87)], both_)
tag("F1549", [("SLICER LOOP", 115.5, 245.74, 134.0, 247.92)], both_)
tag("F8144", [("SEQUENCE CALL", 143.19, 245.73, 166.41, 248.03)], both_)

# ---- mixer: both channel strips (written for CH 2, CH 1 stands 77.94 mm further left)
z1 = -float(DXC)
strips = (z1, 0.0)
bars([[214.91, 14.96, 214.91, 281.13], [338.1, 14.96, 338.1, 281.13]], 0.76, note="long lines beside the mixer")
bars(
    [[257.2, 54.6, 257.2, 206.2], [296.1, 54.6, 296.1, 206.2]],
    0.8,
    src="TOPR",
    color="#cdcdcd",
    note="lines beside the middle strip",
)
for i, dx in enumerate(strips):
    say("INST. DOUBLES", 307.14, 17.94, 327.82, 20.05, "M7", dx)
    P.print(
        "printed_dots",
        [r2(303.6 + dx), 18.6, r2(306.2 + dx), 19.5],
        "TOPR",
        points=[[r2(304.05 + dx), 19.0], [r2(305.65 + dx), 19.0]],
        dot_mm=0.7,
        color=WHITE,
        note="two dots: press twice",
    )
    say("LOAD", 310.99, 23.64, 320.54, 26.42, "M7", dx, on=f"mixer.load_{i + 1}", color="#6fd7ff")
    say(f"DECK{i + 1}", 299.25, 35.07, 308.71, 37.24, "M7", dx)
    say(f"DECK{i + 3}", 310.66, 35.07, 320.0, 37.24, "M7", dx)
    say("PHONO/", 322.82, 35.07, 332.56, 37.24, "M7", dx)
    say("LINE", 325.1, 37.92, 330.27, 39.99, "M7", dx)
    P.print(
        "printed_dots",
        [r2(312.04 + dx), 38.27, r2(319.1 + dx), 39.27],
        "TOPR",
        points=[[r2(x + dx), 38.77] for x in (312.54, 315.59, 318.59)],
        dot_mm=1.0,
        color=WHITE,
        note="positions of the input switch",
    )
    path([(308.09, 37.9), (308.09, 38.77), (311.59, 38.77)], 0.4, (dx,), "TOPR", note="line from the name to its dot")
    path([(323.09, 38.77), (319.64, 38.77)], 0.4, (dx,), "TOPR", note="line from the name to its dot")
    say("TRIM", 311.34, 54.30, 319.69, 56.81, "M7", dx)
    say("–∞", 305.6, 75.5, 310.5, 77.4, "TOPR", dx)
    say("+9", 320.75, 75.5, 324.5, 77.4, "TOPR", dx)
    dots(315.61 + dx, 66.85, (-120, -90, -60, -30, 0, 30, 60, 90, 120), r=8.45, dia=0.95, ends=(6.95, 9.0), tick=None, w=0.55)
    for t, a, y in (
        ("HI", (314.03, 79.63, 317.0, 82.13), 93.58),
        ("MID", (312.44, 107.42, 318.60, 109.93), 121.53),
        ("LOW", (311.71, 135.16, 319.31, 137.80), 149.25),
    ):
        say(t, *a, "M7", dx)
        dots(315.58 + dx, y, A8)
        say("–26", 305.08, y + 9.87, 310.07, y + 11.83, "M7", dx)
        say("+6", 320.59, y + 9.87, 324.30, y + 11.83, "M7", dx)
    say("FILTER", 309.90, 163.68, 321.12, 166.20, "M7", dx)
    say("LPF", 304.57, 186.40, 309.18, 188.30, "M7", dx)
    say("HPF", 321.88, 186.40, 326.89, 188.30, "M7", dx)
    P.print(
        "printed_arc",
        [r2(305.7 + dx), 167.2, r2(325.3 + dx), 185.4],
        "TOPR",
        centre=[r2(315.49 + dx), 177.0],
        r_outer=9.75,
        w_centre=0.6,
        w_ends=1.45,
        arcs=[dict(a0=-148, a1=-2.2, w0=1.45, w1=0.6), dict(a0=2.2, a1=148, w0=0.6, w1=1.45)],
        color=WHITE,
        note="two arcs that grow wider from the top to both ends",
    )
    say("CUE", 311.89, 197.09, 319.22, 199.87, "M7", dx, on=f"mixer.cue_{i + 1}", color="#f3c979")
tag("F2811", [("BPM", 234.77, 30.59, 240.79, 32.67)], rect=[225.15, 30.13, 250.15, 33.13], src="TOPR")
tag("F2820", [("ARTIST", 310.57, 30.55, 320.41, 32.71)])
tag("F2862", [("TAP", 312.96, 203.8, 318.09, 205.89)])
tag("F2862", [("TAP", 235.02, 203.8, 240.15, 205.89)], rect=[225.1, 203.4, 250.1, 206.4], src="TOPR")
path([(224.72, 93.86), (223.6, 93.86), (223.03, 94.4), (223.03, 119.0)], 0.36, src="TOPR", note="EQ bracket, CH 1")
path([(224.72, 149.2), (223.6, 149.2), (223.03, 148.6), (223.03, 123.72)], 0.36, src="TOPR", note="EQ bracket, CH 1")
say("EQ", 220.78, 120.28, 225.44, 122.89)
path([(328.46, 93.63), (329.6, 93.63), (330.11, 94.2), (330.11, 118.77)], 0.36, note="EQ bracket, CH 2")
path([(328.46, 149.43), (329.6, 149.43), (330.11, 148.8), (330.11, 123.92)], 0.36, note="EQ bracket, CH 2")
word("EQ", 328.0, 120.17, 332.55, 123.0)
say("1", 236.34, 210.39, 237.99, 214.28)
bars(
    [[224.48, 212.33, 233.66, 212.33], [241.45, 212.33, 250.54, 212.33]],
    2.0,
    src="TOPR",
    note="thick bars beside the channel number",
)
say("2", 314.16, 210.40, 316.82, 214.37)
bars(
    [[302.43, 212.37, 311.59, 212.37], [319.4, 212.37, 328.48, 212.37]],
    2.0,
    src="TOPR",
    note="thick bars beside the channel number",
)
for i in range(11):
    y = 222.05 + 4.4 * i
    t = str(10 - i)
    say(t, *((220.2, y - 1.0, 223.15, y + 1.0) if i == 0 else (221.15, y - 1.0, 222.65, y + 1.0)))
    say(t, *((329.54, y - 1.0, 332.37, y + 1.0) if i == 0 else (330.5, y - 1.0, 331.95, y + 1.0)))
tag("F2878", [("CH FADER START", 225.8, 275.2, 249.35, 277.2)], rect=[224.55, 274.65, 250.65, 277.65], src="TOPR")
tag("F2878", [("CH FADER START", 303.76, 275.0, 327.29, 277.18)])
path([(242.65, 299.25), (241.0, 301.05), (242.65, 302.85)], 0.5, src="TOPR", note="chevron beside the crossfader")
path([(310.36, 299.25), (312.05, 301.05), (310.36, 302.85)], 0.5, src="TOPR", note="chevron beside the crossfader")

# ---- mixer: middle strip
word("BACK", 265.29, 54.62, 273.06, 56.79)
word("TAG TRACK", 277.08, 54.62, 290.49, 56.79)
tag("F2919", [("AREA", 265.44, 67.78, 273.08, 69.85)])
tag("F2911", [("RELATED", 277.73, 67.81, 289.96, 69.9), ("TRACKS", 278.6, 70.3, 289.1, 72.37)])
P.print(
    "printed_dots",
    [258.84, 76.3, 294.43, 162.4],
    "TOPR",
    points=[
        [r2((259.58 if i % 2 else 259.04) + 1.0997 * j), r2(76.52 + 0.5505 * i)]
        for i in range(156)
        for j in range(32 if i % 2 else 33)
    ],
    dot_mm=0.4,
    color="#c8c8c8",
    note="field of fine dots behind the three knobs; it runs on under the letters",
)
for t, *b in (
    ("MASTER LEVEL", 263.46, 79.90, 289.4, 82.53),
    ("BOOTH MONITOR", 261.9, 107.71, 291.3, 110.42),
    ("HEADPHONES MIXING", 258.9, 135.16, 294.1, 137.80),
    ("SAMPLER VOLUME", 260.44, 163.30, 292.58, 165.94),
    ("CUE", 266.0, 158.92, 271.6, 160.91),
    ("MASTER", 281.7, 158.92, 292.4, 160.91),
):
    word(t, *b)
for y in (103.4, 131.23, 186.9):
    say("–∞", 265.8, y, 271.2, y + 1.9, "M7")
    say("0", 282.2, y - 0.05, 283.3, y + 1.95, "M7")
for f in ("F4673", "F4727", "F4780"):
    dots(T[f].x, T[f].y, A8)
x, y = float(T["F4618"].x), float(T["F4618"].y)
dots(x, y, (-120, -90, -60, -30, 0, 30), tick=None)
P.print(
    "printed_arc",
    [r2(x + 7.4), r2(y - 5.0), r2(x + 9.8), r2(y + 5.0)],
    "TOPR",
    centre=[r2(x), r2(y)],
    r_outer=9.8,
    w_centre=0.5,
    w_ends=0.5,
    arcs=[dict(a0=60, a1=120, w0=0.5, w1=0.5)],
    color=WHITE,
    note="bracket in place of the last dots: loud",
)
bars(
    [
        [
            x + a * math.sin(math.radians(q)),
            y - a * math.cos(math.radians(q)),
            x + b * math.sin(math.radians(q)),
            y - b * math.cos(math.radians(q)),
        ]
        for q, a, b in ((60, 8.65, 9.8), (120, 8.65, 9.8), (90, 9.8, 10.5))
    ],
    0.5,
    src="TOPR",
    note="ends and middle of the bracket",
)
say("SYNC", 265.22, 196.98, 273.28, 200.05, "M7", on="mixer.sampler_sync", color="#ff6b80")
say("CUE", 280.06, 197.09, 287.39, 199.87, "M7", on="mixer.sampler_cue", color="#f5a256")
tag("F2895", [("MASTER", 264.83, 203.76, 273.68, 205.93)])
tag("F2886", [("TAP", 281.2, 203.8, 286.33, 205.89)])
word("LEVEL", 270.05, 210.74, 282.60, 213.79, level=0.02)
word("CH 1", 262.31, 216.01, 267.99, 218.13, level=0.02)
word("MASTER", 270.89, 216.01, 282.16, 218.13, level=0.02)
word("CH 2", 284.74, 216.01, 291.0, 218.13, level=0.02)
word("PERFORMANCE", 215.29, 308.81, 237.75, 311.0)
word("DJ CONTROLLER", 215.29, 311.79, 239.54, 313.98)
P.brand([245.59, 5.83, 307.43, 14.61], "M7", "maker logo at the rear edge of the mixer")
P.brand([346.0, 15.9, 381.4, 22.0], "TOPR", "software partner logo, only on the right deck")
P.brand([316.94, 309.98, 337.72, 313.98], "M7", "model name")
P.brand([95.0, 137.2, 124.5, 166.7], "M11", "software partner logo in the window of the left jog, on level 14.5")
P.brand([428.8, 137.2, 458.3, 166.7], "M11", "software partner logo in the window of the right jog, on level 14.5")
# ---- printing of the rear wall (x as on the top, z above the desk; it reads the right way round from behind) ------------------------------
RK = dict(face="rear")
rsay = lambda t, x0, z0, x1, z1, src="M12R", **k: say(t, x0, z0, x1, z1, src, face="rear", **k)


def rword(t, x0, z0, x1, z1, m=0.12, **k):
    q = R.box(x0 - m, z0 - m, x1 + m, z1 + m)
    say(t, q.x0, q.y0, q.x1, q.y1, "M12R", face="rear", **k)


def rbox(x0, x1, name, *b, bar=True):
    """frame 0.5 mm wide with a light title bar: z 9.52 to 36.87, bar from 31.87"""
    if bar:
        P.print(
            "printed_box",
            [x0, 31.87, x1, 36.87],
            "M12R",
            color=FIELD,
            corner_r=1.42,
            note="title bar; only its upper corners are round",
            **RK,
        )
    for a, c, d, e in ((x0, 9.52, x1, 10.02), (x0, 9.52, x0 + 0.5, 35.4 if not bar else 31.9), (x1 - 0.5, 9.52, x1, 31.9)):
        P.print(
            "printed_line",
            [r2(a), c, r2(d), r2(e)],
            "M12R",
            color=FIELD,
            points=(
                [[r2(a), r2((c + e) / 2)], [r2(d), r2((c + e) / 2)]]
                if d - a > 1
                else [[r2((a + d) / 2), c], [r2((a + d) / 2), r2(e)]]
            ),
            line_mm=0.5,
            **RK,
        )
    say(name, *b, "M12R", color=INK, face="rear")


rbox(228.51, 260.34, "CH 1", 241.05, 33.03, 247.80, 35.72)
rbox(292.49, 324.39, "CH 2", 304.76, 33.03, 312.05, 35.72)
rbox(163.34, 184.54, "MIC", 170.78, 33.03, 177.10, 35.72)
rbox(433.28, 483.62, "BOOTH", 452.31, 33.03, 464.28, 35.72)
P.print(
    "printed_box",
    [384.7, 31.87, 433.79, 36.87],
    "M12R",
    color=FIELD,
    corner_r=0.3,
    note="title bar of MASTER, first piece: from the frame of BOOTH to the round ear of the XLR opening",
    **RK,
)
bars(
    [
        [
            327.4 + (1.42 - math.sqrt(max(0, 1.42**2 - max(0, z - 35.45) ** 2)) if z > 35.45 else 0),
            z,
            344.89 - math.sqrt(max(4.5**2, 12.75**2 - (z - 24.6) ** 2)),
            z,
        ]
        for z in [32.0 + 0.25 * i for i in range(20)]
    ],
    0.27,
    color=FIELD,
    note="title bar of MASTER, second piece: its end follows the round XLR opening",
    face="rear",
)
for a, c, d, e in ((327.39, 9.52, 433.79, 10.02), (327.39, 9.52, 327.89, 32.0), (433.29, 9.52, 433.79, 32.0)):
    P.print(
        "printed_line",
        [a, c, d, e],
        "M12R",
        color=FIELD,
        points=[[a, r2((c + e) / 2)], [d, r2((c + e) / 2)]] if d - a > 1 else [[r2((a + d) / 2), c], [r2((a + d) / 2), e]],
        line_mm=0.5,
        note="frame of MASTER",
        **RK,
    )
rsay("MASTER", 401.24, 33.03, 415.50, 35.72, color=INK)
for x, t in (
    (237.43, "L"),
    (251.43, "R"),
    (301.41, "L"),
    (315.40, "R"),
    (406.37, "L"),
    (420.36, "R"),
    (443.36, "L"),
    (473.35, "R"),
):
    L = [f for f in R.inside(x - 3.2, 26.4, x + 3.2, 30.0) if f.get("fill") == "#231f20"]
    if L:
        rsay(t, min(f["x0"] for f in L), min(f["y0"] for f in L), max(f["x1"] for f in L), max(f["y1"] for f in L))
    else:
        P.gaps.append(f"The small letter {t} over the socket at x {x} on the rear has no exact place.")
rsay("L", 329.95, 27.2, 331.3, 29.2)
rsay("R", 384.6, 27.2, 386.4, 29.2)
for x0, x1, t, b in ((389.45, 393.85, "1", (391.0, 26.75, 392.0, 29.2)), (425.01, 429.42, "2", (426.4, 26.75, 428.05, 29.2))):
    P.print(
        "printed_box", [x0, 25.77, x1, 30.17], "M12R", color=FIELD, corner_r=0.5, note="light square with a dark number", **RK
    )
    rsay(t, *b, color=INK)
rsay("TRS", 455.71, 27.55, 460.99, 29.64)
rsay("PC MIX", 262.42, 20.33, 271.63, 22.44)
rsay("CH1/CH2", 281.26, 20.33, 291.50, 22.44)
rsay("ON", 268.1, 10.29, 272.10, 12.40)
rsay("OFF", 261.36, 10.29, 266.7, 12.40)
rsay("LINE", 286.2, 10.29, 291.54, 12.40)
rsay("PHONO", 275.75, 10.29, 284.75, 12.40)
P.print(
    "printed_dots",
    [265.9, 12.9, 286.9, 13.9],
    "M12R",
    points=[[266.44, 13.4], [268.40, 13.4], [284.42, 13.4], [286.42, 13.4]],
    dot_mm=1.0,
    color=WHITE,
    note="positions of the two slide switches",
    **RK,
)
rsay("STANDBY", 14.14, 18.51, 25.9, 20.59)
rsay("ON", 23.39, 14.89, 27.4, 16.98)
for z, hh in ((18.6, 1.55), (15.3, 0.75)):
    bars([[28.2, z, 33.03, z]], 0.35, color=WHITE, face="rear")
    P.print(
        "printed_box",
        [29.3, z, 31.95, r2(z + hh)],
        "M12R",
        color=WHITE,
        corner_r=0.05,
        note="small sign: key out, or key in",
        **RK,
    )
rsay("SIGNAL", 261.0, 34.76, 269.65, 36.87)
rsay("GND", 262.86, 31.77, 267.96, 33.88)
path([(272.36, 29.69), (265.3, 29.69), (265.3, 25.75)], 0.3, face="rear", note="earth sign")
bars(
    [[263.69, 25.75, 266.95, 25.75], [264.0, 25.75, 264.35, 24.81], [265.4, 25.75, 265.85, 24.81], [266.85, 25.75, 267.3, 24.81]],
    0.3,
    face="rear",
    note="earth sign",
)
rsay("DC IN", 105.02, 33.07, 113.95, 35.68)
rsay("12 V", 100.60, 28.9, 105.4, 31.4)
for cx, sg in ((107.95, "+"), (116.8, "–")):
    path([(cx, 28.78), (cx + 1.55, 30.33), (cx, 31.88), (cx - 1.55, 30.33), (cx, 28.78)], 0.3, face="rear", note="polarity sign")
    bars([[cx - 0.6, 30.33, cx + 0.6, 30.33]] + ([[cx, 29.73, cx, 30.93]] if sg == "+" else []), 0.3, face="rear")
path(
    [(112.4 + 1.2 * math.cos(math.radians(a)), 30.33 + 1.2 * math.sin(math.radians(a))) for a in range(50, 311, 20)],
    0.35,
    face="rear",
    note="polarity sign: open ring",
)
P.print("printed_dots", [111.9, 29.8, 112.9, 30.8], "M12R", points=[[112.4, 30.33]], dot_mm=1.0, color=WHITE, **RK)
bars([[109.5, 30.33, 111.9, 30.33], [113.6, 30.33, 115.25, 30.33]], 0.3, face="rear")
rsay("USB", 133.8, 30.85, 140.8, 33.45, "REAR")
path(
    [(142.35, 31.35), (142.35, 33.3), (144.85, 33.3), (144.85, 31.35), (142.35, 31.35)],
    0.3,
    src="REAR",
    face="rear",
    note="small computer",
)
path(
    [(141.9, 30.75), (145.25, 30.75), (144.9, 31.15), (142.25, 31.15), (141.9, 30.75)],
    0.3,
    src="REAR",
    face="rear",
    note="small computer",
)
P.print(
    "printed_dots",
    [383.4, 12.4, 389.6, 18.6],
    "M12R",
    points=[
        [r2(386.49 + 3.0 * math.cos(math.radians(a))), r2(15.45 + 3.0 * math.sin(math.radians(a)))] for a in range(0, 360, 5)
    ],
    dot_mm=0.3,
    color=WHITE,
    note="pin sketch: circle 6.0 mm",
    **RK,
)
for x, z in ((384.72, 15.45), (388.26, 15.45), (386.49, 13.7)):
    P.print(
        "printed_dots",
        [r2(x - 0.65), r2(z - 0.65), r2(x + 0.65), r2(z + 0.65)],
        "M12R",
        points=[[r2(x + 0.5 * math.cos(math.radians(a))), r2(z + 0.5 * math.sin(math.radians(a)))] for a in range(0, 360, 20)],
        dot_mm=0.25,
        color=WHITE,
        note="pin sketch: one pin",
        **RK,
    )
bars([[388.85, 15.45, 391.2, 15.45]], 0.25, face="rear")
path([(386.49, 13.1), (386.49, 11.95), (389.9, 11.95)], 0.25, face="rear")
path([(384.72, 14.85), (384.72, 11.95), (383.0, 11.95)], 0.25, face="rear")
rsay("1 GND", 391.7, 14.6, 398.0, 16.4)
rsay("3 COLD", 390.4, 11.05, 398.30, 12.9)
rsay("2 HOT", 376.92, 11.05, 382.6, 12.9)
path(
    [(501.0, 18.55), (504.38, 18.55), (504.38, 15.77), (501.0, 15.77), (501.0, 18.55)], 0.4, face="rear", note="padlock with a K"
)
path(
    [(501.75, 18.7), (501.75, 19.6), (502.2, 20.4), (503.2, 20.4), (503.65, 19.6), (503.65, 18.7)],
    0.4,
    face="rear",
    note="padlock",
)
rsay("K", 502.1, 16.3, 503.3, 18.05)
P.brand([491.11, 26.40, 534.90, 32.62], "M12R", "maker logo", face="rear")

# ---- printing of the front wall
fsay = lambda t, x0, z0, x1, z1, src="M12F", **k: say(t, x0, z0, x1, z1, src, face="front", **k)
fsay("HEADPHONES", 149.65, 33.34, 173.52, 35.97)
bars([[118.85, 34.71, 147.65, 34.71], [175.52, 34.71, 204.30, 34.71]], 0.5, src="M12F", face="front")
fsay("LEVEL", 188.26, 29.66, 198.58, 32.17)
fsay("MIC LEVEL", 350.36, 29.55, 368.31, 32.18)
fsay("PHONES", 133.33, 17.09, 147.55, 19.72)
for x in (193.45, 359.35):
    d = x - 193.45
    fsay("–∞", 181.51 + d, 9.6, 189.72 + d, 11.7)
    fsay("0", 200.60 + d, 9.54, 201.95 + d, 11.55)
    P.print(
        "printed_arc",
        [r2(x - 9.3), 10.4, r2(x + 9.3), 27.9],
        "M12F",
        centre=[r2(x), 18.6],
        r_outer=9.5,
        w_centre=0.5,
        w_ends=0.5,
        arcs=[dict(a0=-150, a1=150, w0=0.5, w1=0.5)],
        color=WHITE,
        note="thin ring, open at the bottom",
        face="front",
    )
    bars(
        [
            [
                x + s * 8.2 * math.sin(math.radians(150)),
                18.6 + 8.2 * math.cos(math.radians(150)),
                x + s * 10.4 * math.sin(math.radians(150)),
                18.6 + 10.4 * math.cos(math.radians(150)),
            ]
            for s in (-1, 1)
        ],
        0.5,
        src="M12F",
        face="front",
        note="ends of the ring",
    )
P.brand([26.5, 14.9, 108.3, 28.6], "M12F", "software partner logo", face="front")
P.brand([402.5, 14.0, 515.2, 30.1], "M12F", "maker logo", face="front")


# ==== spare parts on their own ======================================================================================================
def sp(parts, number, name, shows, **k):
    q = next((r for r in P.saved if name in r["file"]), None)
    if q:
        P.spare(parts, number, q["url"], q["page"], shows, **k)
    else:
        P.gaps.append(f"spare picture {name} is not in the raw folder")


KEYS = [i for i in P.parts if i.startswith("key_")]
sp(["fader_cap", "crossfader_cap"], "DAC2685", "photo-shot.png_-_2026-04-27", "white insert of the fader caps")
sp(["fader_cap", "crossfader_cap"], "DAC2685", "yhst-15436568105612_2272", "white insert of the fader caps, second picture")
sp(["fader_cap", "crossfader_cap"], "DNK6009", "knob-fader-stopper-3", "clip that holds the cap on the lever")
sp("fader_cap", "DCV1024", "bigcommerce_DCV1024_New", "channel fader under the cap")
sp("fader_cap", "DCV1024", "fader-slide-potentiometer", "channel fader under the cap: lever and travel")
sp("fader_cap", "DCV1024", "avlgear_1-generic-dcv1024", "channel fader under the cap, large picture")
sp("crossfader_cap", "DCV1023", "cross-fader-vr3801", "crossfader under the cap")
sp("tempo_cap", "DCV1011", "pitch-fader-slide-pot", "tempo slider under the cap")
sp("phones_35", "XKN3017", "bigcommerce_XKN3017", "3.5 mm jack")
sp("phones_35", "XKN3017", "avlgear_1-generic-xkn3017", "3.5 mm jack, large picture")
sp("phones_35", "XKN3017", "avlgear_2-generic-xkn3017", "3.5 mm jack, second large picture")
sp("dc_jack", "DKN1649", "DKN1649", "DC socket")
sp("usb_b", "DKN1237", "usb-b-port-jack", "USB socket")
sp("xlr_out", "DKB1093", "jack-master-out-1", "XLR pair as one block")
sp("browse_knob", "DAA1246", "DAA1246__", "the knob from above")
sp("browse_knob", "DAA1246", "dial-knob-6", "the knob at an angle")
sp("browse_knob", "DAA1246", "avlgear_1-pioneer-dj-daa1246", "the knob, large picture")
sp("browse_knob", "DSX1080", "switch-browse-s5302", "encoder under the browse knob")
sp("knob_release", "DSX1133", "DSX1133", "encoder under the RELEASE FX knob")
sp("key_cue_phones", "DAC3219", "DAC3219", "headphones CUE keys, switched off")
sp("key_load", "DAC3222", "DAC3222", "LOAD keys, switched off")
sp(["key_cue", "key_play"], "DAC3236", "photo-shot.png_80", "CUE and PLAY/PAUSE keys")
sp("key_slip", "DAC2875", "DAC2875", "SLIP keys")
sp("power_switch", "DAC2306", "DAC2306", "STANDBY/ON key")
sp("knob_level", "DCS1117", "control-headphone-level", "pot under the headphones level knob")
sp("knob", "DCS1116", "control-ch1-hi-mid-low", "pot under the EQ knobs")
sp("knob", "DCS1116", "bopdj_dcs1116", "pot under the EQ knobs, second shop")
sp("pad", "DWX3902", "DWX3902", "board under the pads with the pressure sheets")
sp("foot", "VEB1349", "foot-rubber-11", "square rubber foot")
sp("key_mode_hot_cue", "DSG1079", "DSG1079__", "tact switch under the keys")
sp("key_fx", "DSG1117", "DSG1117", "tact switch under the keys")
sp("upper_case", "DWX3896", "DWX3896", "board PNL1 that lies under the left deck")
sp("upper_case", "DWX3919", "pnl2-assy", "board PNL2 that lies under the right deck")
sp("bottom_case", "DWX3893", "DWX3893", "main board on the tray")
for i in KEYS:
    if not any(q.get("source") == "SR2" for q in P.parts[i]["references"]):
        P.parts[i]["references"].append(P.ref(("UTOP", "the same key on a used unit, switched off, daylight")))
for i in ("knob", "knob_level", "knob_trim", "knob_filter", "fader_cap", "input_switch", "browse_knob"):
    P.parts[i]["references"].append(P.ref(("UMIX", "on a used unit from close by, daylight")))
for i in (
    "jog_ring",
    "jog_rim",
    "jog_plate",
    "jog_hub",
    "jog_display",
    "pad",
    "tempo_cap",
    "needle_strip",
    "needle_frame",
    "meter_lens",
    "top_cover",
):
    P.parts[i]["references"].append(P.ref(("UTOP", "on a used unit from above, daylight")))
P.parts["knob_level"]["references"].append(P.ref(("UFRONT", "in the front wall of a used unit")))

# ==== words =========================================================================================================================
P.gaps += [
    "Underside: no picture of it was found. Looked for pictures on the maker site, Digital DJ Tips, DJ TechTools, Audiofanzine, Marktplaats (five listings, 36 photos), Hard Off, Yahoo Auctions, HiFi Shark, five shops and the spare part shops. Feet and screws come from the small sketch in the service manual (+-5 mm); label, vents and ribs are not known.",
    "Inside: no photo of an open unit was found; the exploded views on p.53 and p.55 of the service manual show every piece and its number, the shops show three of the boards.",
    "Left and right end: no straight picture was found; their outline is known from the front and rear drawing, their face from angled pictures.",
    "Depth of the wall fields, of the jog dish, of the wells round the keys and of the needle strip: read from angled pictures, +-0.5 mm.",
    "CH 1 column of the mixer: the drawing has it 0.27 mm too far left, and its EQ bracket and fader numbers on the wrong side. The packet follows the maker picture and the photos of used units.",
    "Phase of the finger scoops: any angle is right. The packet uses the angles of the maker picture.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller in black: brushed plate let into a moulded case, large jogs with a silver ring, keys as light frames with black tops.",
    start_from="The DDJ-SR2 packet: same case size, same jog dials, knobs, caps, pads and most keys (same part numbers).",
    new_shapes=[
        "Case: rim and four walls in one piece, ends leaning out 3 mm, lower corners cut away at 33 degrees, bottom tray let in between the walls.",
        "Jog rim: conical side with 23 scoops, each cut by one flat cone (numbers in its profile), and a silver ring round it.",
        "Jog middle: spun plate, dark dish, blue ribbed light ring, black window with a thin white ring.",
        "Keys: milky see-through body with a 0.5 mm bevel, black printed top, glowing letters.",
        "Fader cap: black body with a white insert that lies 0.37 mm lower.",
        "Rear wall: sockets stand on light grey brackets seen through shaped openings.",
    ],
    watch=[
        "Switched off, keys and pads are milky white-grey; the colour comes only from the light.",
        "Tags under the keys are light fields with dark letters.",
        "Brand marks stay blank.",
    ],
)
P.play = [
    "FX 1-3: effect amount; ON switches each effect, held with SHIFT chooses it. RELEASE FX: turn to choose, press to fire.",
    "BEAT keys: shorter or longer effect time.",
    "NEEDLE SEARCH: touch to jump inside the track.",
    "Jog: scratch on the plate, nudge on the rim; with SHIFT it searches fast. The ring in it is blue for deck 1 or 2, white for deck 3 or 4.",
    "TEMPO slider: speed, plus is toward the player. MASTER TEMPO keeps the key.",
    "SLIP: the track runs on silently under a scratch or loop. SLIP REVERSE: plays backward while held.",
    "SHIFT, SYNC, CUE, PLAY/PAUSE: transport.",
    "HOT CUE, PAD FX1, SLICER, SAMPLER choose what the eight pads do.",
    "SEQUENCER: LOAD, OVERDUB, START and CAPTURE record patterns of the sampler.",
    "LOOP: AUTO BEAT LOOP, 1/2X, 2X, IN, OUT. PARAMETER: steps the setting of the pad mode.",
    "Input switch above each channel: deck 1/3 or 2/4, or the PHONO/LINE input.",
    "TRIM, HI, MID, LOW, FILTER, CUE and fader for each channel; crossfader at the front.",
    "Browse knob: turn to scroll, press to open; BACK and TAG TRACK; LOAD puts the track on a deck.",
    "Middle: MASTER LEVEL, BOOTH MONITOR, HEADPHONES MIXING, SAMPLER VOLUME, SAMPLER SYNC and CUE, level window with 72 lights.",
    "Front: two headphones sockets, headphones level, microphone level.",
]
if os.path.exists(P.raw + "/work/flat.json"):
    P.flat_file("TOPR", "work/flat.json", note="straight maker render from above against the layout")
for k, f, n in (
    ("HERO", "cam-hero", "maker render, three-quarter view"),
    ("PADS", "cam-pads", "maker close-up of the pads"),
    ("FXA", "cam-fxa", "maker close-up of the effect knobs"),
    ("WHOLE", "cam-whole", "maker picture, three-quarter view"),
    ("UTOP", "cam-utop", "photo of a used unit, right half from above"),
    ("UREAR", "cam-urear", "photo of a used unit, rear wall"),
    ("UREAR2", "cam-urear2", "photo of a used unit, rear left corner"),
    ("UANG", "cam-uang", "photo of a used unit from behind at an angle"),
):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json", name=n)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
