"""Denon DJ SC5000M Prime packet.
Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder, see sources.json)
x = 0 left edge, y = 0 rear edge, z = 0 desk, all in mm. The lid is a face that leans 20 degrees: places on it were read square onto the
lid in the guide's drawing and are turned into plan by ly(). Drawing scale: 320 mm body width."""

import os, sys, math, json

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "denon-dj-sc5000m-prime"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
G5 = "manual/SC6000_PRIME_SC6000M_PRIME_SC5000_PRIME_SC5000M_PRIME_-_User_Guide_-_v5.4.0.pdf"
for k, pg, t, kw in (
    ("G23", 23, "User guide v5.4.0 p.23: top view drawing of the SC5000M", dict(tag="drw", tol=0.2)),
    ("G26", 26, "User guide v5.4.0 p.26: front and rear drawing of the SC5000 / SC5000M", dict(tag="drw", tol=0.2)),
    ("G67", 67, "User guide v5.4.0 p.67: specifications", {}),
    ("G66", 66, "User guide v5.4.0 p.66: connections of the SC5000 / SC5000M", {}),
    ("G19", 19, "User guide v5.4.0 p.19: top view drawing of the SC5000 (same body)", dict(tag="drw", tol=0.2)),
):
    P.source(k, G5, page=pg, title=t, **kw)
P.source(
    "G2",
    "manual/SC5000_PRIME_SC5000M_PRIME_-_User_Guide_-_v2.3.0.pdf",
    page=14,
    title="User guide v2.3.0 p.14: same drawing, first edition",
)
for k, f, t in (
    ("TOP", "long-mcquade_xl_83a4401170526d1d", "Maker render from straight above, 1800 px high"),
    ("HERO", "audiofanzine_denon-dj-sc5000m-prime-272662", "Maker render from the front and above, 1920 px"),
    ("FRONT", "long-mcquade_xl_e94af41d", "Maker render straight from the front, 1800 px"),
    ("REAR", "long-mcquade_xl_41fca170", "Maker render straight from behind, 1800 px"),
    ("CLOSE", "pcdn_sc5000M-platter-closeup", "Maker render: platter rim, light ring, hub, fader, 2000 px"),
    ("CLOSE2", "long-mcquade_xl_d1190bd0", "Maker render: platter, fader, keys, 1800 px"),
    ("LEFT", "imageflux_20261229_182320", "Used unit from its left end, 1280 px"),
    ("RIGHT", "imageflux_20261229_182335", "Used unit from its right end, 1280 px"),
    ("USEDTOP", "imageflux_20261229_182258", "Used unit from above, 1280 px"),
    ("USEDREAR", "imageflux_20261229_182326", "Used unit from behind and above, 1280 px"),
    ("LEADS", "imageflux_20261229_182507", "Used unit: supplied leads"),
    ("B18", "bonedo_18_Denon_DJ_SC5000M", "Review photo from behind right: vent, pod, foot, sockets, 2032 px"),
    ("B19", "bonedo_19_Denon_DJ_SC5000M", "Review photo of the front left: pod, SD, USB, foot, 2032 px"),
    ("B16", "bonedo_16_Denon_DJ_SC5000M_Test", "Review photo from the front right, lit, 2032 px"),
    ("B34", "bonedo_34_Denon_DJ_SC5000M", "Review photo: platter rim, light ring, lit pads, 2032 px"),
    ("B12", "bonedo_12_Denon_DJ_SC5000M", "Review photo: contents of the box, 2032 px"),
    ("HUB", "djworx_denon-dj-sc5000m-prime-_173", "Review photo: hub, spindle, label strip, 1536 px"),
    ("LIT", "audiofanzine_denon-dj-sc5000m-prime-6952091", "Owner photo from above, all lights on, 4032 px high"),
    ("OREAR", "audiofanzine_denon-dj-sc5000m-prime-6952088", "Owner photo of the rear, 4032 px"),
    ("OLEFT", "audiofanzine_denon-dj-sc5000m-prime-6952086", "Owner photo from the left end, 4032 px"),
    ("SIB_L", "marktplaats_71a27582", "SC5000 (same body) straight at its left end, 1600 px"),
    ("SIB_R", "marktplaats_02942c0d", "SC5000 (same body) from behind, 1600 px high"),
    ("SIB_LID", "marktplaats_bcca1b09", "SC5000 (same lid): brushed sheet, display frame, lit keys, 1600 px high"),
    ("INSIDE", "enginedj_9b8f5bb3", "SC5000 (same body): inside of the upper half, 2560 px high"),
    ("SP_KNOB", "photo-shot.png", "Spare part: chrome turning knob"),
    ("SP_DISP", "0TUM0H9522MD-T", "Spare part: display with touch glass"),
    ("SP_MOTOR", "MD998AYAH01", "Spare part: motor on its board"),
    ("SP_VINYL", "IMG_20200506_153359", "Spare part: record with hub adaptor"),
    ("SP_PLATTER", "TWMT070520206", "Spare part: metal platter"),
    ("SP_PCB", "TWPC17C02301", "Spare part: function board"),
    ("SP_CORD", "PW63200UC01", "Spare part: mains lead"),
    ("SP_USB", "usb-cable-3-0-a-b", "Spare part: USB 3 lead"),
):
    P.source(k, next(q["file"] for q in P.saved if f in q["file"]), title=t, tag="photo", tol=0.8)
a = lambda v, how, tol=0.2: drw(v, "G23", how, tol)  # plan drawing
f_ = lambda v, how, tol=0.2: drw(v, "G26", how, tol)  # front and rear drawing
ph = lambda v, src, how, tol=1.0: photo(v, src, how, tol)
N = float

# ---- 1. levels ------------------------------------------------------------------------------------------------------------
W, D = pub(320.0, "G67", "width; all drawings are scaled with it"), pub(419.0, "G67", "depth")
Z = f_(90.91, "line of the deck plate")
T20, C20, S20 = math.tan(math.radians(20)), math.cos(math.radians(20)), math.sin(math.radians(20))
BEND = 134.17  # plan y where the lid meets the deck
H = drw(
    139.73,
    "G23+G26",
    "height of the lid line at the rear edge y 0; the lid itself ends at y 11.5, z 135.5, so its highest point is 134.8",
    0.3,
)
ly = lambda raw: BEND - (130.52 - raw) * C20  # drawing height on the lid -> plan y
dy = lambda t: t + 3.92  # drawing height on the deck -> plan y (the drawing lays the lid flat)
LINE = [(0, N(H)), (130.05, 92.42), (134.4, 91.25), (138.6, 90.91), (419, 90.91)]
P.slope(LINE, "G23+G26", note="deck level, lid leaning 20.0 degrees, hollow bend of about 25 mm radius between them", tol=0.3)
P.identity = dict(
    brand="Denon DJ",
    model="SC5000M Prime",
    maker="inMusic Brands",
    category="media-player",
    kind="standalone player with a 7 inch motorised platter and a touch display",
    decks=1,
    year_released=2019,
    variants=[
        "The SC5000 Prime has the same body, keys and sockets with a passive jog wheel; its drawing gives the same deck places within 0.2 mm and the same front heights within 0.05 mm. SC5000M only: platter, TORQUE and STOP TIME knobs, MOTOR key, M MOTORIZED print."
    ],
    naming='Show as "in the style of a motorised-platter media player"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    f_(1.3, "rubber pad below the metal foot ring"),
    corner_r=a(2.8, "corner arcs of the outline", 0.4),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(135.0, "G67"), weight_kg=pub(6.31, "G67")),
    measured=dict(
        deck_above_desk_mm=Z,
        lid_lean_deg=drw(
            20.0, "G23+G26", "lid length on the drawing against its height; two used-unit photos solve with it", 0.3
        ),
        lid_meets_deck_y_mm=a(BEND, "lines of the bend", 0.5),
        highest_point_mm=f_(134.84, "top line of the end cheeks"),
        lid_corner_y_z=[a(11.5, "corner of lid and rear plate", 0.5), f_(135.5, "same corner, before its 3.5 mm rounding", 0.5)],
        rear_plate_lean_deg=drw(20.0, "G26+G23", "square to the lid", 0.5),
        underside_above_desk_mm=f_(57.9, "lower line of the body band"),
        pod_underside_above_desk_mm=f_(15.8, "lower line of the pod"),
    ),
    feet=dict(count=4, dia_mm=70.6, centres_mm=[[37.85, 81.2], [282.15, 81.2], [37.85, 379.0], [282.15, 379.0]]),
    engine=dict(
        body_color="#151618",
        face_color="#1a1b1d",
        top_color="#1f2023",
        legend_color="#e4e5e6",
        legend_dim_color="#8c8e90",
        top_roughness=0.42,
        top_metalness=0.6,
    ),
)
SHEET, PLASTIC = "#1f2023", "#151618"
P.materials = [
    dict(
        part="top cover, front and rear face sheet",
        material="brushed aluminium, black anodised (read by eye)",
        finish="fine brush lines from left to right, satin",
        color=SHEET,
        src="SIB_LID",
    ),
    dict(part="case, cheeks, pod", material="black plastic (est)", finish="fine matt", color=PLASTIC, src="LEFT"),
    dict(part="platter", material="aluminium", finish="turned, clear", color="#c9cbce", src="SP_PLATTER"),
    dict(
        part="foot rings", material="metal", finish="dark satin side with a polished upper chamfer", color="#3a3b3e", src="SIB_L"
    ),
    dict(part="encoders, hub", material="chrome", finish="mirror", color="#c4c6c9", src="SP_KNOB"),
]
P.specs = dict(display="7.0 inch touch display", power="110-240 V AC, 50/60 Hz, 75 W", weight_kg=6.31)
P.io = [
    dict(panel="rear", what="RCA line out, layer A and B", count=4),
    dict(panel="rear", what="RCA digital out, layer A and B", count=2),
    dict(panel="rear", what="3.5 mm remote start", count=1),
    dict(panel="rear", what="USB type A (2, 3)", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="LINK (network)", count=1),
    dict(panel="rear", what="AC in", count=1),
    dict(panel="front", what="SD card", count=1),
    dict(panel="front", what="USB type A (1)", count=1),
]
P.check("highest point above the desk", 134.84, 135.0, "G67", 0.5)
P.check("depth, SC5000 drawing of the same body (p.19)", 418.38, 419.0, "G67", 0.5)
P.check("display diagonal, inch", math.hypot(151.8, 95.1) / 25.4, 7.0, "G67", 1.5)
P.check("highest point, front drawing", 134.77, 135.0, "G67", 0.5)


# ---- 2. shapes ------------------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=8):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def turn(x, y, deg):  # clockwise from the rear, as `turn` in SHAPES.md
    q = math.radians(deg)
    return round(x * math.cos(q) - y * math.sin(q), 3), round(x * math.sin(q) + y * math.cos(q), 3)


def flutes(n, r0, z0, r1, z1, dia, depth, first=0.0):
    out, a0, a1 = [], r0 + dia / 2 - depth, r1 + dia / 2 - depth
    for i in range(n):
        q = math.radians(first + 360 * i / n)
        u, v = math.sin(q), -math.cos(q)
        out.append(
            dict(
                cyl=[dia, round(math.hypot(z1 - z0, a1 - a0), 2)],
                at=[round(u * a0, 3), round(v * a0, 3), z0],
                axis=[round(u * (a1 - a0), 4), round(v * (a1 - a0), 4), round(z1 - z0, 3)],
                cut=True,
            )
        )
    return out


def skin(off, r_top, r_front, r_bend):
    """outer line of the body from the lower end of the rear plate over the lid and the deck to the front face, moved outward by off; [y, z]"""
    ny, nz = -C20, S20  # outward of the rear plate
    A = [0.0 + off * ny, 103.8 + off * nz]  # foot of the rear plate (y 0)
    lid = lambda y: N(H) + off / C20 - y * T20  # lid line
    y0 = (T20 * (lid(0) - 103.8) - off / C20) / (1 + T20 * T20)
    corner = [y0, lid(y0)]
    c = [corner[0] + r_top * (-S20 + C20), corner[1] + r_top * (-C20 - S20)]
    deck = 90.91 + off
    meet = (lid(0) - deck) / T20
    t = r_bend * math.tan(math.radians(10))
    bend = [meet + t, deck + r_bend]
    return (
        [A] + arc(*c, r_top, 160, 70) + arc(*bend, r_bend, 250, 270, 6) + arc(419 + off - r_front, deck - r_front, r_front, 90, 0)
    )


cen = lambda L, y=209.5: [[round(p[0] - y, 3), round(p[1], 3)] for p in L]
under = lambda y: 103.87 - y * T20  # underside of the lid part
TH = 1.5
OUT, INN = skin(0, 3.5, 3.5, 25), skin(-TH, 2.0, 2.0, 26.5)
CASE = [[1.0, 103.9]] + INN + [[417.5, 61.17], [419, 61.17], [419, 60.6]] + arc(416.2, 60.7, 2.8, 0, -90) + [[127.6, 57.87]]
sheet_w = f_(313.4, "x 3.3 to 316.7")

P.part(
    "case",
    "Case band: lid part and deck part without the brushed sheet",
    "chassis",
    dict(
        w=f_(313.7, "between the end cheeks, x 3.1 to 316.9"),
        d=drw(418.0, "G23+G26", "rear lower edge to front face", 0.8),
        h=f_(77.0, "z 57.9 to the highest line under the sheet", 0.5),
    ),
    dims=dict(
        band_height_front=f_(33.0, "z 57.9 to 90.9"),
        lid_lean_deg=drw(20.0, "G23+G26", "see body", 0.3),
        bend_radius=drw(25, "G23+G26", "tangent lines y 138.6 and z 92.4", 3),
        front_lower_edge_r=f_(2.8, "corner arc", 0.5),
        underside_bend_y=drw(127.5, "G26+B18", "underside of the lid part meets the level underside", 1.5),
        pocket_w=est(300, "room under the keys: only so that pieces that go down into the case are not buried", 5),
        pocket_d=est(390, "same", 5),
        pocket_depth=est(7, "same", 3),
    ),
    profile=dict(kind="side", side=[[round(y, 2), round(z, 2)] for y, z in CASE], base="desk", c="drw", src="G26+G23", tol=0.4),
    look=dict(type="chassis"),
    material="black plastic (est)",
    colour=PLASTIC,
    finish="fine matt texture",
    detail=[
        "Seen from the end: a level deck part and a lid part that leans 20 degrees up to the rear, joined by a hollow bend.",
        "The rear end of the lid part is cut square to the lid, so it leans too.",
        "The underside follows the lid as a flat slope down to y 127.5 and is then level.",
        "One brushed sheet covers the front face, deck, lid and rear face; it lies flush in the band.",
    ],
    refs=[
        ("G26", "front and rear heights"),
        ("G23", "plan"),
        ("LEFT", "left end of a used unit"),
        ("RIGHT", "right end of a used unit"),
        ("SIB_L", "same body straight from the end"),
        ("INSIDE", "inside of the upper half"),
    ],
    build=[
        "Extrude the side outline between the end cheeks.",
        "Hollow it from below, walls about 2.5 mm (not measured).",
        "Cut one opening for each control, as in the top cover.",
    ],
    unknown=["wall thickness", "ribs and posts inside"],
)
P.part(
    "top_cover",
    "Top cover: brushed sheet over deck and lid in one piece",
    "plate",
    dict(
        w=sheet_w,
        d=drw(401.0, "G23+G26", "plan y 14.8 to 415.5: where the front and rear bends begin", 0.6),
        h=est(TH, "sheet edge as it looks at the front bend and the screw sinks", 0.5),
    ),
    dims=dict(
        bend_radius=drw(25, "G23+G26", "hollow bend between deck and lid", 3),
        edge_radius_front=f_(3.5, "lines z 87.4 and 90.9", 0.3),
        edge_radius_rear=drw(3.5, "G23+G26", "lines at the rear edge of the lid", 0.5),
    ),
    look=dict(type="plate"),
    material="aluminium sheet (read by eye)",
    colour=SHEET,
    finish="fine brush lines from left to right, satin",
    detail=[
        "The sheet goes on as one piece: front face, deck, lid and rear face show no joint on any picture.",
        "Eight black countersunk hex screws hold it on the lid, fourteen on the deck.",
        "Shallow black trays carry the key pairs and the two transport keys.",
    ],
    refs=[
        ("G23", "outline, openings, screws"),
        ("TOP", "straight picture, finish"),
        ("SIB_LID", "brushed sheet close up"),
        ("USEDTOP", "used unit from above"),
    ],
    build=["Flat sheet with all openings, then bend it over the case line (body.top_profile).", "Print from the top_panel list."],
    unknown=["real sheet thickness"],
)
FF = [[415.5, 90.91]] + arc(415.5, 87.41, 3.5, 90, 0) + [[419, 61.17], [417.5, 61.17]] + arc(415.5, 87.41, 2.0, 0, 90)
P.part(
    "front_face",
    "Front face of the brushed sheet",
    "panel",
    dict(w=sheet_w, d=f_(3.5, "bend"), h=f_(29.74, "z 61.2 to 90.9")),
    dims=dict(sheet=est(TH, "see top cover", 0.5), edge_radius=f_(3.5, "lines z 87.4 and 90.9", 0.3)),
    profile=dict(kind="solids", solids=[dict(side=cen(FF, 417.25), w=313.4)], base="desk", c="drw", src="G26", tol=0.3),
    look=dict(type="panel"),
    material="aluminium sheet (read by eye)",
    colour=SHEET,
    finish="same brush lines",
    detail=["Three torx screws and the maker lettering (blank zone)."],
    refs=[("G26", "front"), ("FRONT", "straight front"), ("B19", "real unit")],
    build=["Part of the top cover sheet: bend it down with 3.5 mm outer radius."],
)
RF0 = skin(0, 3.5, 3.5, 25)[1:10]
RF1 = skin(-TH, 2.0, 2.0, 26.5)[1:10]
foot_o, foot_i = [(107.47 - 103.8) * T20, 107.47], [(107.47 - 103.8) * T20 + TH * C20, 107.47 - TH * S20]
P.part(
    "rear_face",
    "Rear face of the brushed sheet",
    "panel",
    dict(w=sheet_w, d=drw(13.6, "G23+G26", "plan y 1.3 to 14.8", 0.5), h=f_(27.1, "z 107.5 to 134.5")),
    dims=dict(lean_deg=drw(20, "G23+G26", "square to the lid", 0.5), sheet=est(TH, "see top cover", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(side=cen([foot_o] + RF0 + RF1[::-1] + [foot_i], 8.05), w=313.4)],
        base="desk",
        c="drw",
        src="G26+G23",
        tol=0.4,
    ),
    look=dict(type="panel"),
    material="aluminium sheet (read by eye)",
    colour=SHEET,
    finish="same brush lines",
    detail=["Leans 20 degrees, square to the lid. Three screws and the maker lettering (blank zone)."],
    refs=[("G26", "rear"), ("REAR", "straight rear"), ("USEDREAR", "used unit from behind and above")],
    build=["Part of the top cover sheet: bend it down over the rear edge with 3.5 mm outer radius."],
)
CO = skin(0.3, 3.7, 3.7, 25)
CHEEK = [[0.1, 104.2]] + CO[1:] + [[419, 87]] + arc(416.2, 60.67, 2.8, 0, -90) + [[127.5, 57.87]]
P.part(
    "cheek",
    "End cheek",
    "panel",
    dict(w=f_(3.06, "x 0 to 3.06"), d=pub(419.0, "G67", "full depth"), h=f_(76.97, "z 57.87 to 134.84")),
    dims=dict(
        stands_above_sheet=f_(0.3, "line at 91.21 against 90.91"),
        outer_upper_edge_r=f_(1.0, "arc"),
        outer_lower_edge_r=f_(2.0, "arc"),
        gap_to_sheet=f_(0.25, "lines at x 3.06 and 3.31", 0.1),
        corner_r=f_(3.7, "lines z 87.5 and 91.2", 0.4),
    ),
    profile=dict(kind="solids", solids=[dict(side=cen(CHEEK), w=3.06, round=0.95)], base="desk", c="drw", src="G26+G23", tol=0.4),
    look=dict(type="panel"),
    material="black plastic (est)",
    colour=PLASTIC,
    finish="fine matt texture",
    printed=["Maker lettering along both ends: blank zone."],
    detail=[
        "Same outline as the body, 0.3 mm proud of the sheet all along the top.",
        "The used SC5000 shows light grey lettering in it; it is left blank here.",
    ],
    refs=[("G26", "thickness, roundings"), ("LEFT", "left end"), ("RIGHT", "right end"), ("SIB_L", "straight at the end")],
    build=["Extrude the outline 3.06 mm; round the outer upper edge 1 mm and the outer lower edge 2 mm."],
    unknown=["how it is fixed (no screw shows)"],
)
FEET = [("rl", 37.85, 81.2), ("rr", 282.15, 81.2), ("fl", 37.85, 379.0), ("fr", 282.15, 379.0)]
PY0, PC = 47.3, 209.5
sector = lambda r0, r1, a0, a1: arc(0, 0, r1, a0, a1, 10) + arc(0, 0, r0, a1, a0, 10)
VENT = [sector(r0, r1, q + 45 + g, q + 135 - g) for q in (0, 90, 180, 270) for r0, r1, g in ((8.5, 11.5, 8.6), (15, 18.5, 5.1))]
pod = [
    dict(
        side=cen(
            [
                [PY0 + 0.8, 36.8],
                [101.0, 15.8],
                [357.4, 15.8],
                [358.0, 17.2],
                [405.8, 57.9],
                [127.6, 57.9],
                [PY0 + 0.8, under(PY0 + 0.8)],
            ]
        ),
        w=293.4,
    ),
    dict(
        xy=[[97.5 - 160, 358.5 - PC], [222.5 - 160, 358.5 - PC], [242.4 - 160, 412 - PC], [77.6 - 160, 412 - PC]],
        h=42.0,
        at=[0, 0, 14.0],
        cut=True,
    ),
]
pod += [
    dict(box=[38, 46, 80], at=[sx * 141.2, yc - PC, 10], cut=True) for sx in (-1, 1) for yc in (57.8, 401.8)
]  # outside the columns the pod stops at their middle
pod += [dict(cyl=[73.4, 32], at=[x - 160, y - PC, 0], cut=True) for _, x, y in FEET]
pod += [dict(pts=v, d=8, at=[s * 146.7, 159 - PC, 39.2], turn=90, cut=True) for s in (-1, 1) for v in VENT]
P.part(
    "pod",
    "Pod: lower box under the band with sockets, card slot and vents",
    "chassis",
    dict(
        w=ph(293.4, "B18+LEFT", "side walls at x 13.3 and 306.7", 4),
        d=drw(358.5, "G26+B18", "y 47.3 to 405.8", 3),
        h=f_(42.1, "z 15.8 to 57.9"),
    ),
    dims=dict(
        rear_slant_y0_z0=[
            ph(48.1, "B18+REAR", "upper end of the slanted face, right under the socket panel", 3),
            ph(36.8, "REAR", "lower edge of the lip under the panel", 0.6),
        ],
        rear_slant_y1_z1=[
            ph(101.0, "REAR+B18", "lower rear edge of the pod: 645 px in the straight rear picture", 5),
            f_(15.8, "lower line of the pod"),
        ],
        front_slant_deg=drw(40, "G26+B19", "front outside the recess goes from (y 357.4, z 17) to (405.8, 57.4)", 3),
        recess_w_bottom=f_(125.0, "x 97.5 to 222.5"),
        recess_w_top=f_(164.8, "x 77.6 to 242.4"),
        recess_wall_y=ph(358.5, "FRONT+B18", "upright inner wall with the card slot: 353 to 370 by five ways, see gaps", 9),
        notch_round_foot_dia=ph(73.4, "B18", "the wall is hollowed round each foot ring", 2),
        vent_cy=ph(159, "LEFT+RIGHT", "middle of the round vent", 1.5),
        vent_cz=f_(39.2, "middle of the vent", 1.5),
    ),
    profile=dict(kind="solids", solids=pod, base="desk", c="drw", src="G26+B18+LEFT", tol=3),
    look=dict(type="chassis"),
    material="black plastic (est)",
    colour="#121315",
    finish="fine matt texture",
    detail=[
        "Under the socket panel the rear runs slanting forward and down to the lower edge at y 101, so both rear foot rings are seen whole from behind.",
        "The front leans back under the deck; a wide recess in its middle has an upright wall with the card slot and USB 1.",
        "The recess opens upward from 125 to 165 mm.",
        "A round vent of two broken rings in each end wall.",
        "The wall is hollowed round the metal foot rings.",
        "At the four corners the pod ends inside the round columns: from behind and from the front the columns are seen whole.",
    ],
    refs=[
        ("G26", "front and rear"),
        ("B19", "front left"),
        ("B18", "rear right with vent"),
        ("LEFT", "left end"),
        ("SIB_L", "straight at the end"),
    ],
    build=["Extrude the side outline 293 mm wide.", "Cut the recess, the four round notches and the ring slots of both vents."],
    unknown=["underside: no picture from below was found", "depth of the pod walls to about 3 mm"],
)
P.part(
    "end_vent",
    "Round end vent: dark mesh behind the slots",
    "grille",
    dict(dia=ph(37.0, "LEFT+B18", "outer edge of the outer ring", 1.0), h=est(0.6, "thin sheet, only seen as black", 0.4)),
    dims=dict(
        outer_slot_r0=ph(15.0, "LEFT+B18", "outer ring", 0.5),
        outer_slot_r1=ph(18.5, "LEFT+B18", "outer ring", 0.5),
        inner_slot_r0=ph(8.5, "LEFT+B18", "inner ring", 0.5),
        inner_slot_r1=ph(11.5, "LEFT+B18", "inner ring", 0.5),
        spoke_w=ph(3.0, "LEFT+B18", "four diagonal spokes", 0.6),
    ),
    profile=dict(kind="revolve", rz=[[0, 0], [18.5, 0], [18.5, 0.6], [0, 0.6]], c="photo", src="LEFT+B18", tol=1),
    look=dict(type="vent"),
    material="dark mesh or shadow (not to be told apart)",
    colour="#050506",
    finish="black",
    detail=["The slots themselves are cut in the pod wall."],
    refs=[("B18", "right end"), ("LEFT", "left end"), ("SIB_L", "left end of the same body")],
    build=["Two rings of slots, each broken by four diagonal spokes."],
)
P.part(
    "light_bar",
    "White light bar under the front edge",
    "lens",
    dict(
        w=f_(162.4, "x 78.8 to 241.2"),
        d=est(2.0, "thin strip at the upper edge of the recess", 1),
        h=est(1.0, "thickness of the lit line on the straight front picture", 0.4),
    ),
    dims=dict(end_bevel=est(1.2, "both ends are cut slanting, longer above", 0.4)),
    look=dict(type="lens"),
    profile=dict(
        kind="solids", solids=[dict(pts=[[-80, 0], [80, 0], [81.2, 1.0], [-81.2, 1.0]], d=2.0, glow=1.2)], c="est", src="FRONT"
    ),
    light=dict(colour="#eef4ff", where="shines down on the card slot and USB 1"),
    material="clear plastic (est)",
    colour="#eef4ff",
    finish="lit white",
    refs=[("FRONT", "lit strip"), ("B16", "light under the front"), ("G26", "its ends")],
    build=["Strip flush in the underside of the band, close behind the front face."],
)
COL = [[0, 0], [33.22, 0], [33.55, 27.07], [33.9, 56], [0, 56]]
P.part(
    "foot_column",
    "Round plastic column above a foot",
    "other",
    dict(
        dia=f_(66.45, "x 4.63 to 71.08 at its lower end z 30.8"),
        h=drw(27.1, "G26", "front pair: z 30.8 to the underside at 57.9; the rear pair goes on up to the sloping underside", 0.5),
    ),
    profile=dict(kind="solids", solids=[dict(rz=COL)], base="z 30.8", c="drw", src="G26", tol=0.4),
    look=dict(type="trim"),
    material="black plastic (est)",
    colour=PLASTIC,
    finish="fine matt texture",
    detail=[
        "Widens slightly upwards: radius 33.22 at z 30.8, 33.55 at z 57.9 (drawing line x 4.63 to 4.30); the straight rear picture shows the same slant up to the lid.",
        "The rear pair is cut off by the slope of the lid part, z 74.6 to 88.",
    ],
    refs=[("G26", "front and rear"), ("B18", "rear right"), ("SIB_L", "both from the end")],
    build=["Moulded in one with the pod; run it up into the band."],
)
P.part(
    "foot",
    "Foot: rubber pad and metal ring",
    "foot",
    dict(
        dia=f_(
            70.6,
            "widest line of the ring, x 2.56 to 73.13 at z 27.3; the straight front and rear pictures read about 0.5 less",
            0.5,
        ),
        h=f_(30.8, "desk to the column"),
    ),
    dims=dict(
        pad_dia=f_(40.1, "pad below the ring", 0.5),
        pad_h=f_(1.3, "desk to the ring"),
        upper_chamfer_z0=f_(27.33, "lines"),
        upper_chamfer_z1=f_(29.33, "lines"),
        upper_chamfer_dia=f_(65.6, "lines"),
        lower_chamfer_dia=f_(65.1, "lines"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[40.1, 1.6], colour="#0b0b0c"),
            dict(rz=[[0, 1.3], [32.5, 1.3], [35.07, 3.3], [35.28, 27.33], [0, 27.33]], colour="#3a3b3e", metal=True),
            dict(rz=[[0, 27.33], [35.28, 27.33], [32.8, 29.33], [0, 29.33]], colour="#d6d8da", metal=True),
            dict(rz=[[0, 29.33], [31.8, 29.33], [33.2, 30.8], [0, 30.8]]),
        ],
        base="desk",
        c="drw",
        src="G26",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="rubber pad, metal ring",
    colour=PLASTIC,
    finish="ring: dark satin side, polished upper chamfer",
    refs=[("G26", "outline"), ("SIB_L", "metal ring straight on"), ("B18", "rear right")],
    build=["Turn pad, ring and neck."],
    unknown=["pattern of the pad"],
)

# rear panel ---------------------------------------------------------------------------------------------------------------
BARS = [[[201.1, 74.5], [203.6, 74.5], [212.7, 84.6], [210.1, 84.6]]] + [
    [[q + v[0], v[1]] for v in ([201.1, 74.5], [203.6, 74.5], [212.7, 84.6], [210.1, 84.6])]
    for q in (-5.31 * i for i in range(1, 8))
]
BARS += [
    [[161.2, 77.3], [161.2, 74.5], [170.2, 84.6], [167.7, 84.6]],
    [[161.2, 83.2], [161.2, 80.4], [164.9, 84.6], [162.4, 84.6]],
]
BARS += [
    [[q + v[0], v[1]] for v in ([119.0, 74.5], [110.0, 84.6], [107.5, 84.6], [116.5, 74.5])] for q in (5.31 * i for i in range(8))
] + [[[158.9, 74.5], [158.9, 77.3], [152.4, 84.6], [149.9, 84.6]], [[158.9, 80.4], [158.9, 83.2], [157.7, 84.6], [155.2, 84.6]]]
RP = [
    [PY0, 37.0],
    [PY0, under(PY0) - 0.5],
    [27, under(27) - 0.5],
    [27, under(27) + 0.3],
    [PY0 + 1.0, under(PY0 + 1) + 0.3],
    [PY0 + 1.0, 37.0],
]
P.part(
    "rear_panel",
    "Rear socket panel with a fold along the underside of the lid part",
    "panel",
    dict(
        w=f_(237.4, "x 41.4 to 278.8"),
        d=ph(21.3, "B18+USEDREAR", "y 27 to 48.3 with its fold", 3),
        h=drw(57.0, "G26", "z 37 to 94 with its fold", 1.5),
    ),
    dims=dict(
        sheet=est(1.0, "steel sheet as in other units of the maker", 0.4),
        upright_part_h=f_(47.5, "z 39.2 to 86.7"),
        vent_bar_w=f_(2.5, "each bar, measured along x"),
        vent_bar_h=f_(10.05, "z 74.5 to 84.6"),
        vent_pitch=f_(5.31, "bar to bar"),
        set_back=ph(47.3, "G26+B18", "panel behind the rear lower edge: 42, 47.1 and 50.4 by three ways", 3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(side=cen(RP, PY0), w=237.4)]
        + [dict(pts=[[round(x - 160.1, 2), z] for x, z in b], d=8, cut=True) for b in BARS]
        + [dict(box=[108, 0.1, 14], at=[0, 0.85, 72.5], colour="#030304")],
        base="desk",
        c="drw",
        src="G26",
        tol=0.4,
    ),
    look=dict(type="panel"),
    material="steel sheet (est)",
    colour="#17181a",
    finish="black, fine matt",
    printed=["Socket names in white (rear_panel list)."],
    detail=[
        "Two mirrored fields of slanted vent bars above the sockets: 10 lean one way, 10 the other, plain web in the middle.",
        "The fold is held by three screws under the lid part.",
    ],
    refs=[("G26", "all openings and words"), ("REAR", "straight rear"), ("B18", "fold and screws"), ("OREAR", "owner photo")],
    build=["Bend a sheet: upright panel, then forward-up along the sloping underside to y 27.", "Cut sockets and vent bars."],
)

# keys --------------------------------------------------------------------------------------------------------------------
KEYH = drw(
    1.3,
    "G26+HERO",
    "key tops at z 92.2 to 92.3 on the front drawing, deck at 90.91; the black faces read 1.2 on the solved render (nine keys, 0.8 to 1.6)",
    0.3,
)
LITC = dict(white="#f2f8ff", green="#22e63a", blue="#2a56ff")
FACE = "#131417"


def key(pid, name, w, d, fw, fd, lit, refs, r=0.8, same=None, fr=0.3, **kw):
    b = round((w - fw) / 2, 2)
    P.part(
        pid,
        name,
        "button",
        dict(w=a(w, "outer line of the light frame"), d=a(d, "outer line of the light frame"), h=KEYH),
        dims=dict(
            face_w=a(fw, "inner line of the frame"),
            face_d=a(fd, "inner line of the frame"),
            frame_w=a(b, "light frame"),
            frame_lean_in=drw(0.64, "G26+G23", "CUE is 11.4 to 41.3 in plan and 12.0 to 40.6 at its top", 0.3),
            corner_r=a(r, "corner arcs", 0.3),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(inset=[[0, -1.4], [0, 0.15], [0.42, 1.1], [0.75, 1.3]], w=w, d=d, r=r, colour=LITC[lit], glow=0.55),
                dict(box=[fw, fd, 0.5], r=fr, at=[0, 0, 0.84], colour=FACE),
            ],
            base="deck face; the key goes on down into the case",
            c="drw",
            src="G23+G26",
            tol=0.3,
        ),
        look=dict(type="button", style="framed", light=LITC[lit]),
        light=dict(colour=LITC[lit], where="frame and lettering; unlit it is grey"),
        material="clear plastic frame, black face",
        colour=LITC[lit],
        finish="satin",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "short tact switch", 0.3)),
        refs=refs,
        build=["Frame block, then sink the black face into it, level with the frame.", "Lettering is lit from below."],
        same_as=same,
        unknown=["depth below the deck"],
        **kw,
    )


R_ = [("G23", "both outlines"), ("TOP", "straight picture"), ("LIT", "lit"), ("G26", "height")]
key("key_small", "Small framed key", 12.66, 8.66, 9.82, 5.81, "white", R_)
key("key_small_green", "Small framed key, green light", 12.66, 8.66, 9.82, 5.81, "green", R_, same="key_small")
key("key_wide_green", "CENSOR key", 23.3, 13.4, 20.43, 10.42, "green", R_)
key("key_wide_blue", "MOTOR key", 23.3, 13.4, 20.43, 10.42, "blue", R_, same="key_wide_green")
key("key_cue", "CUE key", 29.9, 24.8, 26.3, 21.2, "white", R_, r=1.2)
key("key_play", "PLAY / PAUSE key", 29.9, 24.8, 26.3, 21.2, "green", R_, r=1.2, same="key_cue")
key("key_shift", "SHIFT key", 49.1, 10.75, 46.26, 7.89, "white", R_)
key("key_mode", "Pad mode key", 22.05, 10.75, 19.53, 8.21, "white", R_)
key("key_mode_blue", "Pad mode key, chosen (blue)", 22.05, 10.75, 19.53, 8.21, "blue", R_, same="key_mode")
PADS = dict(
    yellow="#ffd21f",
    orange="#ff8a1f",
    magenta="#e63cff",
    red="#ff2b3a",
    lime="#b9ee2c",
    green="#22e63a",
    cyan="#28e6ff",
    blue="#2a56ff",
)
for i_, (c_, v_) in enumerate(PADS.items()):
    LITC.setdefault(c_, v_)
    key(
        f"pad_{c_}",
        f"Performance pad, lit {c_}",
        22.08,
        17.78,
        19.52,
        15.23,
        c_,
        [
            ("G23", "both outlines"),
            ("B34", "lit pads"),
            ("LIT", "pads lit in several colours"),
            ("TOP", "straight picture, these eight colours"),
        ],
        same="pad_yellow" if i_ else None,
    )
key(
    "key_lid",
    "Long key on the lid",
    25.05,
    8.42,
    22.04,
    5.41,
    "green",
    [("G23", "both outlines"), ("SIB_LID", "close up, lit"), ("LEFT", "unlit, grey"), ("TOP", "straight picture")],
)


def rkey(pid, name, dia, face, lit, refs, same=None):
    P.part(
        pid,
        name,
        "button",
        dict(dia=a(dia, "outer circle"), h=KEYH),
        dims=dict(face_dia=a(face, "inner circle")),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[[0, -1.4], [dia / 2, -1.4], [dia / 2, 0.15], [dia / 2 - 0.42, 1.1], [dia / 2 - 0.75, 1.3], [0, 1.3]],
                    colour=LITC[lit],
                    glow=0.55,
                ),
                dict(cyl=[face, 0.5], at=[0, 0, 0.84], colour=FACE),
            ],
            base="deck face",
            c="drw",
            src="G23+G26",
            tol=0.3,
        ),
        look=dict(type="button", style="ring", light=LITC[lit]),
        light=dict(colour=LITC[lit], where="ring and sign; unlit it is grey"),
        material="clear plastic ring, black face",
        colour=LITC[lit],
        finish="satin",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "short tact switch", 0.3)),
        refs=refs,
        build=["Ring, then the black face level with it."],
        same_as=same,
        unknown=["depth below the deck"],
    )


rkey("key_round", "Round key 14.8 mm", 14.8, 11.8, "white", R_)
rkey("key_round_green", "Round key 14.8 mm, green light", 14.8, 11.8, "green", R_, "key_round")
rkey("key_round_small", "Round key 13 mm", 13.02, 10.0, "white", R_)
P.part(
    "key_eject",
    "EJECT key in its collar",
    "button",
    dict(dia=a(14.3, "collar"), h=est(1.0, "collar edge above the sheet as seen on the used unit", 0.5)),
    dims=dict(key_dia=a(8.0, "key"), key_top=est(0.4, "key lies lower than the collar", 0.5), opening_dia=a(14.3, "collar")),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -1.5], [7.15, -1.5], [7.15, 0.7], [6.8, 1.0], [6.2, 1.0], [4.3, -0.6], [0, -0.6]]),
            dict(rz=[[0, -0.6], [4.0, -0.6], [4.0, 0.1], [3.6, 0.4], [0, 0.4]], colour="#1b1c1f"),
        ],
        base="lid face",
        c="photo",
        src="LEFT+TOP",
        tol=0.6,
    ),
    look=dict(type="button", style="recessed"),
    material="plastic",
    colour="#0d0e10",
    finish="glossy black",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "short tact switch", 0.3)),
    refs=[("G23", "circles"), ("LEFT", "glossy collar and key"), ("TOP", "straight picture")],
    build=["Dished collar, small key in the middle with a white eject sign."],
)


def well(pid, name, w, d, r, refs, depth=0.3):
    R_ = (
        ph(r, "TOP", "outer corner of the rim; the drawing arc of 1.2 is the inner one", 0.5)
        if pid == "well_motor"
        else a(r, "corner arcs", 0.4)
    )
    P.part(
        pid,
        name,
        "panel",
        dict(w=a(w, "well outline"), d=a(d, "well outline"), h=est(1.0, "rim and floor together", 0.4)),
        dims=dict(
            rim_above_sheet=drw(0.2, "G26", "line at z 91.11 over 90.91", 0.1),
            rim_w=ph(0.8, "TOP", "fine dark rim", 0.4),
            opening_w=a(w, "well outline"),
            opening_d=a(d, "well outline"),
            opening_corner_r=R_,
            floor_below_sheet=est(depth, "shadow of its edge on the straight picture", 0.5),
            corner_r=R_,
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(inset=[[0, 0], [0, 0.9], [0.1, 1.0]], w=w, d=d, r=r),
                dict(inset=[[0, 0], [0, 1]], w=w - 1.6, d=d - 1.6, r=max(0.3, r - 0.8), at=[0, 0, 0.5], cut=True),
            ],
            base="0.8 under the sheet",
            c="drw",
            src="G23+G26",
            tol=0.4,
        ),
        look=dict(type="tray"),
        material="black plastic (est)",
        colour="#0e0f11",
        finish="matt black",
        refs=refs,
        build=["Low tray let into an opening of the sheet: fine rim 0.2 above the sheet, floor a little below it."],
    )


RW = [("G23", "outline"), ("TOP", "dark tray round the keys"), ("HERO", "seen at an angle")]
well("well_pair", "Tray under a pair of small keys", 34.1, 12.4, 2.2, RW)
well("well_motor", "Tray under the MOTOR key", 35.86, 22.84, 2.4, RW)
well("well_round", "Tray under a pair of round keys", 40.3, 18.8, 9.39, RW)
well("well_cue", "Tray under CUE and PLAY", 33.8, 28.7, 2.0, RW)

# turning knobs --------------------------------------------------------------------------------------------------------------
CHROME = "#c4c6c9"
CAP = [[0, 0.9], [10.0, 0.9], [10.0, 1.5], [9.35, 15.2], [8.29, 16.2], [7.0, 16.6], [0, 16.6]]
P.part(
    "encoder_cap",
    "Chrome turning knob with push",
    "encoder",
    dict(dia=a(20.03, "cap at its base"), h=drw(16.6, "G26", "top at z 107.5 over the deck", 0.2)),
    dims=dict(
        top_dia=a(16.57, "edge of the top face"),
        inner_top_dia=a(14.02, "inner circle of the top face"),
        grooves=a(12, "counted", 0),
        groove_w=a(2.5, "at the rim", 0.4),
        groove_top_h=drw(14.8, "G26", "z 105.7", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=CAP)] + flutes(12, 9.95, 0.8, 9.35, 14.8, 2.5, 0.8),
        base="panel face",
        c="drw",
        src="G23+G26",
        tol=0.3,
    ),
    look=dict(type="encoder", style="fluted_chrome", cap_color=CHROME),
    material="chromed plastic",
    colour=CHROME,
    finish="chrome, mirror",
    motion=dict(kind="rotate+press", axis="z", endless=True),
    refs=[
        ("G23", "plan, grooves"),
        ("G26", "side"),
        ("SP_KNOB", "the knob on its own"),
        ("LEFT", "on the lid"),
        ("SIB_L", "side view on the same body"),
    ],
    build=["Turn the cap, cut 12 round grooves that stop below the top edge."],
    unknown=["shaft"],
)
P.part(
    "encoder_ring",
    "Light ring round the AUTO LOOP knob",
    "lens",
    dict(dia=a(27.44, "outer circle"), h=drw(1.86, "G26", "rim at z 92.77", 0.4)),
    dims=dict(second_dia=a(26.6, "second circle"), third_dia=a(25.07, "third circle"), opening_dia=a(27.44, "outer circle")),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, -1.2],
                    [13.72, -1.2],
                    [13.72, 0.1],
                    [13.25, 0.4],
                    [13.2, 1.7],
                    [12.9, 1.86],
                    [12.53, 1.8],
                    [10.6, 0.7],
                    [0, 0.7],
                ],
                glow=0.5,
            )
        ],
        base="deck face",
        c="drw",
        src="G23+G26",
        tol=0.4,
    ),
    look=dict(type="lens"),
    light=dict(colour="#f2f8ff", where="whole ring"),
    material="milky plastic",
    colour="#eef3f7",
    finish="satin, lit white",
    refs=[("G23", "circles"), ("LIT", "lit white"), ("TOP", "straight picture")],
    build=["Shallow dish with a raised rim."],
)
P.part(
    "select_dish",
    "Light dish round the SELECT knob",
    "lens",
    dict(dia=a(36.86, "outer circle"), h=est(1.0, "rim as seen from the left end", 0.5)),
    dims=dict(
        ring_dias=a(34.05, "first of eight fine steps 34.05, 32.1, 30.0, 27.9, 25.8, 23.7, 21.4"),
        opening_dia=a(36.86, "outer circle"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, -1.2],
                    [18.43, -1.2],
                    [18.43, 0.6],
                    [17.9, 1.0],
                    [17.02, 0.8],
                    [16.9, 0.6],
                    [16.05, 0.6],
                    [15.95, 0.45],
                    [15.0, 0.45],
                    [14.9, 0.3],
                    [13.95, 0.3],
                    [13.85, 0.15],
                    [12.9, 0.15],
                    [12.8, 0],
                    [11.85, 0],
                    [11.75, -0.15],
                    [10.7, -0.15],
                    [0, -0.15],
                ],
                glow=0.45,
            )
        ],
        base="lid face",
        c="drw",
        src="G23+LEFT",
        tol=0.5,
    ),
    look=dict(type="lens"),
    light=dict(colour="#f2f8ff", where="whole dish"),
    material="milky plastic",
    colour="#e6e9ec",
    finish="satin with fine rings, lit white",
    refs=[("G23", "circles"), ("LEFT", "at an angle, unlit"), ("LIT", "lit white")],
    build=["Turn a shallow dish with fine steps."],
    unknown=["depth of the steps"],
)
BL = "#0f1012"
DOME = [[-9, -2], [-9, 15.6], [-6.2, 17.3], [-3, 19.0], [0, 19.6], [3, 19.0], [6.2, 17.3], [9, 15.6], [9, -2]]
tq = [dict(rz=[[0, -1], [6.16, -1], [6.16, 3.5], [5.8, 19.6], [0, 19.6]], within=dict(side=DOME, w=20, turn=-15))]
for s in (-1, 1):
    x_, y_ = turn(s * 11.2, 0, -15)
    tq.append(dict(cyl=[17.0, 20], at=[x_, y_, 4.0], cut=True))
x_, y_ = turn(0, -3.9, -15)
tq.append(dict(side=[[-1.4, 17.3], [-1.4, 18.05], [1.4, 19.35], [1.4, 18.0]], w=1.0, at=[x_, y_, 0], turn=-15, colour="#f0f0f0"))
P.part(
    "knob_torque",
    "TORQUE switch knob",
    "knob",
    dict(dia=a(12.32, "outer circle"), h=drw(19.6, "G26", "top at z 110.5", 0.3)),
    dims=dict(
        opening_dia=a(13.72, "opening"),
        top_end_h=ph(17.3, "HERO", "the top is domed along the grip: its ends lie lower than its middle", 0.8),
        waist_w=ph(5.4, "CLOSE+RIGHT", "between its two hollow sides", 1.2),
        pointer_w=ph(1.0, "CLOSE", "white mark", 0.4),
    ),
    profile=dict(kind="solids", solids=tq, base="deck face", c="drw", src="G23+G26", tol=0.6),
    look=dict(type="rotary_switch", style="lever", cap_color=BL, pointer_color="#f0f0f0"),
    material="plastic",
    colour=BL,
    finish="satin black, white mark",
    motion=dict(kind="rotate", axis="z", positions=2, range_deg=drw(30, "G23", "dots 15 degrees to each side", 3)),
    refs=[("G23", "plan"), ("CLOSE", "close up"), ("RIGHT", "used unit"), ("LIT", "real unit")],
    build=[
        "Turned body with two hollow sides that leave a grip across the middle.",
        "White mark on the rear half of the top; drawn at NORMAL.",
    ],
    unknown=["exact hollow of the sides"],
)
st = (
    [
        dict(
            rz=[
                [0, -1],
                [6.8, -1],
                [6.8, 0],
                [5.7, 0.3],
                [5.6, 1.0],
                [5.3, 12.5],
                [5.2, 16.8],
                [4.7, 17.6],
                [4.0, 18.0],
                [0, 18.1],
            ]
        )
    ]
    + flutes(12, 5.6, 0.3, 5.2, 17.0, 1.3, 0.35, 15)
    + [dict(box=[0.8, 3.4, 0.2], at=[0, -2.6, 17.95], colour="#f0f0f0")]
)
P.part(
    "knob_stop",
    "STOP TIME knob",
    "knob",
    dict(dia=a(13.6, "base in its opening"), h=drw(18.1, "G26", "top at z 109", 0.4)),
    dims=dict(
        opening_dia=a(15.02, "opening"),
        top_dia=a(8.0, "top face"),
        body_dia=a(10.6, "at z 103.4; the render agrees: 10.4 at the top", 0.4),
        grooves=a(12, "counted", 0),
        pointer_w=ph(0.8, "CLOSE2+LIT", "white line", 0.3),
    ),
    profile=dict(kind="solids", solids=st, base="deck face", c="drw", src="G23+G26", tol=0.5),
    look=dict(type="knob", style="pointer", cap_color=BL, pointer_color="#f0f0f0"),
    material="plastic",
    colour=BL,
    finish="satin black, white line",
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "G23", "end dots", 10)),
    refs=[("G23", "plan"), ("RIGHT", "used unit"), ("LIT", "real unit"), ("TOP", "straight picture")],
    build=["Nearly straight turned body on a low base ring, 12 fine grooves, white pointer line on its rear half."],
)
# pitch fader --------------------------------------------------------------------------------------------------------------
P.part(
    "fader_tray",
    "Pitch fader tray",
    "panel",
    dict(w=a(24.84, "tray outline"), d=a(129.0, "tray outline"), h=est(1.2, "floor under the opening", 0.5)),
    dims=dict(
        opening_w=a(24.84, "tray outline"),
        opening_d=a(129.0, "tray outline"),
        opening_corner_r=a(3.4, "corner arcs", 0.4),
        floor_below_sheet=est(1.6, "shadow of its edge on the straight picture", 0.8),
        slit_w=a(2.7, "slit", 0.3),
        slit_y0=ph(258.7, "TOP", "rear end of the slit", 0.6),
        slit_y1=ph(368.4, "TOP", "front end of the slit", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 1.2]], w=24.84, d=129.0, r=3.4), dict(box=[2.7, 109.7, 6], at=[0, 0, -2], cut=True)],
        c="drw",
        src="G23",
        tol=0.4,
    ),
    look=dict(type="tray"),
    material="black plastic (est)",
    colour="#17181a",
    finish="matt black, scale lines in white",
    refs=[("G23", "outline, scale"), ("TOP", "straight picture"), ("CLOSE", "at an angle")],
    build=["Sunk floor with a slit; print the 27 lines."],
)
CAPS = [
    [-10, 0.8],
    [10, 0.8],
    [10, 1.9],
    [7.4, 2.9],
    [5.4, 5.2],
    [4.3, 8.4],
    [3.75, 11.3],
    [3.55, 12.2],
    [3.2, 12.5],
    [0.75, 12.5],
    [0.45, 11.9],
    [-0.45, 11.9],
    [-0.75, 12.5],
    [-3.2, 12.5],
    [-3.55, 12.2],
    [-3.75, 11.3],
    [-4.3, 8.4],
    [-5.4, 5.2],
    [-7.4, 2.9],
    [-10, 1.9],
]
P.part(
    "fader_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=a(18.0, "cap"),
            d=a(20.0, "cap"),
            h=drw(12.5, "G26", "ridge at z 103.4", 0.3),
            color="#c9cbcd",
            line=True,
            line_color="#4a4b4d",
        )
    ),
    dims=dict(
        ridge_d=a(7.1, "ridge, 3.55 to each side"),
        groove_d=a(1.1, "groove across the ridge", 0.3),
        stem_w=est(2.2, "fits the slit", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(side=CAPS, w=18.0), dict(box=[2.2, 8, 6], at=[0, 0, -4.5], colour="#2a2b2d")],
        base="deck face",
        c="drw",
        src="G26+G23+CLOSE",
        tol=0.7,
    ),
    look=dict(type="pitch_fader"),
    material="plastic, silver",
    colour="#c9cbcd",
    finish="satin silver",
    motion=dict(kind="slide", travel_mm=a(100.1, "first to last scale line", 0.5)),
    refs=[("G23", "plan"), ("CLOSE", "close up"), ("RIGHT", "from the end"), ("LIT", "real unit")],
    build=["Pull the side outline 18 mm wide: high ridge with a groove, hollow skirts to front and rear."],
)

# platter -----------------------------------------------------------------------------------------------------------------
CX, CY = a(160.0, "platter circles"), a(254.48, "platter circles")
P.part(
    "base_ring",
    "Silver ring round the platter",
    "ring",
    dict(dia=a(218.4, "outer circle"), h=ph(0.8, "HERO", "its outer edge reads 0.7 at the front", 0.3)),
    dims=dict(
        top_dia=a(217.7, "second circle"),
        inner_dia=a(207.3, "inner circle"),
        inner_edge_below_sheet=ph(
            1.5, "HERO", "the inner edge lies lower than the sheet: read at the front and at both front corners", 0.5
        ),
        opening_dia=est(214, "opening of the sheet, hidden by the ring", 3),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [103.65, -2.2],
            [106.8, -1.2],
            [106.8, 0],
            [109.2, 0],
            [109.2, 0.5],
            [108.85, 0.8],
            [108.2, 0.75],
            [103.65, -1.5],
            [103.65, -2.2],
        ],
        c="drw",
        src="G23+CLOSE",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="metal or painted plastic (not to be told apart)",
    colour="#c8c6c3",
    finish="satin silver-white",
    detail=["Shallow funnel: its broad face falls inward by about 2.3 mm toward the light ring."],
    refs=[("G23", "circles"), ("CLOSE", "edge"), ("USEDTOP", "used unit")],
    build=["Turn the ring; its outer edge lies on the sheet."],
)
P.part(
    "light_ring",
    "Light ring of the platter",
    "lens",
    dict(dia=a(207.2, "fills the silver ring"), h=est(1.6, "body under deck level", 0.8)),
    dims=dict(
        visible_from_dia=a(204.8, "edge of the platter lip"),
        top_below_sheet=ph(1.5, "HERO", "level with the inner edge of the silver ring", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[99.8, -3.2], [103.6, -3.2], [103.6, -1.55], [99.8, -1.55], [99.8, -3.2]], glow=1.0),
            dict(rz=[[0, -3.5], [103.6, -3.5], [103.6, -3.2], [0, -3.2]], colour="#0c0d0f"),
        ],
        c="drw",
        src="G23+CLOSE",
        tol=0.6,
    ),
    look=dict(type="lens"),
    light=dict(colour="#eaf4ff", where="all round, colour can be chosen"),
    material="milky plastic",
    colour="#eaf4ff",
    finish="lit",
    refs=[("G23", "circles"), ("B34", "lit"), ("LIT", "lit white"), ("CLOSE", "edge")],
    build=["Thin translucent ring below the gap between platter lip and silver ring."],
)
zz = lambda v: round(v - 90.91, 2)
core = [
    [0, zz(91.2)],
    [102.4, zz(91.2)],
    [102.4, zz(92.7)],
    [100.8, zz(94.2)],
    [98.6, zz(95.5)],
    [96.9, zz(96.8)],
    [96.3, zz(97.8)],
    [94.7, zz(97.8)],
    [92.7, zz(101)],
    [88.3, zz(106.4)],
    [89.9, zz(106.4)],
    [89.5, zz(107.0)],
    [88.9, zz(107.4)],
    [0, zz(107.4)],
]


def rib(q, a_, b_, w0, w1, t=2.2):
    """one flat bar on the sloping rim from (radius, z) a_ to b_, w0 wide below and w1 above, t thick"""
    u, v = math.sin(math.radians(q)), -math.cos(math.radians(q))
    dr, dz = b_[0] - a_[0], b_[1] - a_[1]
    L = math.hypot(dr, dz)
    r0, z0 = a_[0] - dz / L * t / 2, a_[1] + dr / L * t / 2
    return dict(
        pts=[[-w0 / 2, 0], [w0 / 2, 0], [w1 / 2, round(L + 0.05, 3)], [-w1 / 2, round(L + 0.05, 3)]],
        d=t,
        at=[round(u * r0, 3), round(v * r0, 3), round(z0, 3)],
        axis=[round(u * dr, 4), round(v * dr, 4), round(dz, 4)],
    )


RIM = [(96.3, zz(97.75)), (94.3, zz(101.0)), (89.9, zz(106.45))]
ribs = [rib(1.8 + 3.6 * i, *g) for i in range(100) for g in ((RIM[0], RIM[1], 3.9, 3.5), (RIM[1], RIM[2], 3.5, 2.8))]
P.part(
    "platter",
    "Motor platter",
    "platter",
    dict(dia=a(204.8, "lip"), h=drw(16.5, "G26", "deck to its top at z 107.4", 0.2)),
    dims=dict(
        top_dia=a(179.0, "top edge", 0.5),
        groove_count=ph(100, "TOP+SP_PLATTER", "counted on the straight picture and by the pitch on the drawing", 0),
        groove_z0=drw(97.8, "G26", "lower end", 0.3),
        groove_z1=drw(106.4, "G26", "upper end", 0.3),
        groove_w_top=drw(2.9, "G26", "between two ribs", 0.3),
        groove_w_bottom=drw(2.1, "G26", "between two ribs", 0.3),
        groove_depth=est(1.6, "shadow on the close-ups", 0.5),
    ),
    profile=dict(kind="solids", solids=[dict(rz=core)] + ribs, base="deck face", c="drw", src="G26+G23", tol=0.4),
    look=dict(type="platter", style="grooved rim"),
    material="aluminium",
    colour="#c9cbce",
    finish="turned, clear, satin",
    motion=dict(kind="rotate", axis="z", motor=True),
    detail=[
        "100 upright grooves in the sloping rim, wider at the top; one lies exactly at the front.",
        "Low lip all round over the light ring.",
        "The spare part shows two small holes and the spindle hole in its flat top, hidden by the slipmat.",
    ],
    refs=[
        ("G26", "side outline, grooves"),
        ("G23", "circles"),
        ("SP_PLATTER", "the platter on its own"),
        ("CLOSE", "rim close up"),
        ("B34", "real unit"),
    ],
    build=["Turn the outline, then cut 100 grooves (here built as 100 ribs on a smaller core)."],
)
P.part(
    "slipmat",
    "Slipmat",
    "other",
    dict(dia=ph(174.0, "B12+LEFT", "as large as the record", 2), h=est(0.8, "record and mat together are 2.3", 0.4)),
    look=dict(type="slipmat"),
    profile=dict(kind="revolve", rz=[[0, 0], [87, 0], [87, 0.8], [0, 0.8]], c="photo", src="B12", tol=2),
    material="felt (est)",
    colour="#101113",
    finish="matt",
    refs=[("B12", "beside the unit"), ("G66", "connections"), ("HERO", "edge under the record")],
    build=["Flat round sheet."],
)
P.part(
    "record",
    "Control record",
    "platter",
    dict(dia=a(174.3, "outer circle"), h=drw(1.5, "G26", "mat and record z 107.4 to 109.7", 0.4)),
    dims=dict(
        label_dia=ph(90.2, "SP_VINYL+LIT", "grey middle, against the 174.3 of the record: 90.2 and 90.9", 1.5),
        smooth_ring_dia=ph(114, "SP_VINYL", "the grooved part ends here", 2.5),
        strip_w=ph(5.0, "TOP+LIT", "white strip with the maker name: blank zone", 0.5),
        strip_r0=ph(19, "HUB", "goes on under the hub", 2),
        strip_r1=ph(45, "SP_VINYL+LIT", "ends at the label edge", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [86.7, 0], [87.15, 0.5], [87.15, 1.1], [86.6, 1.5], [0, 1.5]]),
            dict(cyl=[90.2, 0.04], at=[0, 0, 1.49], colour="#2b2a2c"),
            dict(box=[26, 5.0, 0.05], at=[32, 0, 1.5], colour="#e8e8e6"),
        ],
        c="drw",
        src="G26+G23+LIT",
        tol=0.6,
    ),
    look=dict(type="record"),
    material="vinyl",
    colour="#0a0a0b",
    finish="glossy with fine grooves",
    detail=[
        "No sound grooves are needed: fine rings as bump map.",
        "Grey label 90 mm across with one white strip as position mark (turns with the record; drawn to the right as on the maker render). The render shows a label of 81 mm with a lighter ring round it, real units do not.",
        "Smooth ring from 90 to 114 mm, then grooves.",
    ],
    refs=[("G23", "circle"), ("SP_VINYL", "the record on its own"), ("HUB", "label close up"), ("LIT", "real unit")],
    build=["Turn the disc, add fine rings as bump map, then label and strip."],
)
hub = [
    dict(rz=[[0, 0], [21, 0], [21, 6.05], [20, 7.05], [3.6, 7.05], [0, 7.05]]),
    dict(cyl=[5.0, 3], at=[0, 19.3, 3.5], axis=[0, 1, 0], cut=True),
    dict(cyl=[4.9, 0.6], at=[0, 18.6, 3.5], axis=[0, 1, 0], colour="#1a1a1c"),
]
for i in range(48):
    for r0, r1, w in ((8.5, 12.5, 0.55), (14.7, 20.0, 0.8)):
        x_, y_ = turn(0, -(r0 + r1) / 2, 7.5 * i)
        hub.append(dict(box=[w, r1 - r0, 0.05], at=[x_, y_, 7.03], turn=7.5 * i, colour="#3a3b3e"))
P.part(
    "hub",
    "Hub clamp",
    "platter",
    dict(dia=a(42.0, "outer circle"), h=drw(7.05, "G26", "z 109.7 to 116.75", 0.2)),
    dims=dict(
        edge_r=drw(1.0, "G26", "upper edge", 0.3),
        set_screw_hole_dia=drw(5.0, "G26", "hole at the front side, z 113.2", 0.3),
        marks_inner_ring=a(48, "counted", 0),
        marks_outer_ring=a(48, "counted", 0),
        inner_ring_r0=a(8.5, "marks"),
        inner_ring_r1=a(12.5, "marks"),
        outer_ring_r0=a(14.7, "marks"),
        outer_ring_r1=a(20.0, "marks"),
    ),
    profile=dict(kind="solids", solids=hub, base="record face", c="drw", src="G26+G23", tol=0.3),
    look=dict(type="hub"),
    material="chromed metal",
    colour="#c0c2c5",
    finish="mirror, dark marks",
    detail=[
        "Two rings of 48 marks each.",
        "A set screw from the side clamps it on the spindle. The maker render shows it in gold and black, every real unit in silver.",
    ],
    refs=[("G23", "marks"), ("G26", "side"), ("HUB", "close up"), ("LIT", "real unit"), ("RIGHT", "set screw")],
    build=["Turn the disc, engrave the marks, drill the side hole."],
)
P.part(
    "spindle",
    "Spindle",
    "platter",
    dict(dia=a(7.15, "circle"), h=drw(12.1, "G26", "z 116.75 to the tip at 128.85", 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [3.575, 0], [3.575, 9.2], [3.2, 10.6], [2.3, 11.6], [1.1, 12.0], [0, 12.1]],
        c="drw",
        src="G26+G23",
        tol=0.3,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#cdd0d3",
    finish="polished",
    refs=[("G26", "side"), ("HUB", "close up"), ("G23", "circle")],
    build=["Turned pin with a dome."],
)

# display, lamps ------------------------------------------------------------------------------------------------------------
P.part(
    "glass",
    "Display glass",
    "lens",
    dict(
        w=ph(176.5, "TOP+LEFT", "glass edge", 0.6),
        d=ph(111.3, "TOP+LEFT", "measured down the lid", 0.8),
        h=ph(0.4, "LEFT", "its edge stands a little above the sheet", 0.3),
    ),
    dims=dict(
        corner_r=ph(1.0, "TOP", "corners", 0.5),
        opening_w=est(172, "opening under the glass", 2),
        opening_d=est(107, "opening under the glass", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 0.3], [0.1, 0.4]], w=176.5, d=111.3, r=1.0)],
        c="photo",
        src="TOP+LEFT",
        tol=0.8,
    ),
    look=dict(type="glass"),
    material="glass",
    colour="#08090a",
    finish="glossy black border",
    refs=[("SP_DISP", "display with glass on its own"), ("TOP", "straight picture"), ("LEFT", "edge")],
    build=["Flat plate on the lid; display behind it."],
)
P.part(
    "lcd",
    "Touch display, picture area",
    "display",
    dict(
        w=a(151.8, "x 84.1 to 235.9"),
        d=a(95.1, "measured down the lid"),
        h=est(0.05, "lies behind the glass; drawn as a thin film on it", 0.05),
    ),
    look=dict(type="display"),
    profile=dict(kind="solids", solids=[dict(box=[151.8, 95.1, 0.06], colour="#0b1218", glow=0.15)], c="drw", src="G23"),
    light=dict(colour="#8fd0ff", where="7 inch colour picture"),
    material="LCD",
    colour="#0b1218",
    finish="behind gloss glass",
    refs=[("G23", "window"), ("SP_DISP", "the display on its own"), ("LIT", "lit")],
    build=["Flat picture area behind the glass."],
)
P.part(
    "media_led",
    "Media lamp",
    "led",
    dict(w=a(15.23, "outline"), d=a(5.71, "outline"), h=est(0.3, "nearly level with the sheet", 0.3)),
    dims=dict(opening_w=a(15.23, "outline"), opening_d=a(5.71, "outline"), corner_r=a(0.4, "corners", 0.2)),
    look=dict(type="led", style="window"),
    profile=dict(kind="solids", solids=[dict(inset=[[0, -1.2], [0, 0.3]], w=15.23, d=5.71, r=0.4)], c="drw", src="G23", tol=0.3),
    light=None,
    material="smoked plastic",
    colour="#4a4d50",
    finish="grey, lit white, green or blue",
    refs=[("G23", "outline"), ("LIT", "USB lit green"), ("LEFT", "unlit")],
    build=["Flat window, lettering dark on it."],
)


# screws ------------------------------------------------------------------------------------------------------------------
def screw(pid, name, dia, h, sock, refs, col="#101113"):
    P.part(
        pid,
        name,
        "screw",
        dict(dia=dia, h=h),
        dims=dict(drive_w=est(sock, "socket of the head as it looks", 0.5)),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=[[0, -0.6], [N(dia) / 2, -0.6], [N(dia) / 2, N(h) - 0.1], [N(dia) / 2 - 0.2, N(h)], [0, N(h)]]),
                dict(xy=arc(0, 0, sock / 2 * 1.1, 0, 300, 5), h=2, at=[0, 0, -0.3], cut=True),
            ],
            c="drw",
            src="G23+G26",
            tol=0.4,
        ),
        look=dict(type="screw"),
        material="steel, black",
        colour=col,
        finish="satin",
        refs=refs,
        build=["Countersunk or flat head with a six-sided socket."],
    )


screw(
    "screw_top",
    "Countersunk hex screw of the top cover",
    a(6.5, "outer circle", 0.3),
    est(0.15, "level with the sheet", 0.15),
    2.5,
    [("G23", "places"), ("SIB_LID", "hex sockets close up"), ("LEFT", "used unit")],
)
screw(
    "screw_face",
    "Torx screw of the front and rear face",
    f_(5.8, "head", 0.4),
    est(0.3, "sits in a 6.9 mm sink, nearly level", 0.3),
    2.6,
    [("G26", "places"), ("B19", "torx head"), ("USEDREAR", "rear face")],
)
screw(
    "screw_panel",
    "Panel screw",
    f_(5.8, "head", 0.8),
    est(1.4, "flat round head", 0.6),
    2.4,
    [("G26", "places"), ("B18", "rear panel"), ("OREAR", "owner photo")],
)
P.part(
    "screw_earth",
    "Earth screw",
    "screw",
    dict(
        dia=ph(5.3, "REAR", "bright head beside the drawing; the drawing circle of 6.5 is wider", 0.4),
        h=est(1.8, "round head", 0.7),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.65, 0], [2.65, 0.9], [2.0, 1.6], [0, 1.8]]), dict(cyl=[2.4, 1], at=[0, 0, 1.0], cut=True)],
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="nickel plated steel",
    colour="#c6c8ca",
    finish="bright",
    refs=[("G26", "place"), ("REAR", "bright head"), ("OREAR", "owner photo")],
    build=["Round head with a socket."],
)
P.part(
    "usb_housing",
    "Metal shell of the double USB socket",
    "panel",
    dict(w=f_(14.9, "x 187.6 to 202.5"), hgt=f_(16.0, "z 52.1 to 68.1"), h=est(0.4, "nearly level with the panel", 0.3)),
    profile=dict(kind="solids", solids=[dict(box=[14.9, 16.0, 0.4], r=0.5)], c="drw", src="G26", tol=0.3),
    look=dict(type="panel"),
    material="nickel plated steel",
    colour="#b9bbbe",
    finish="bright",
    refs=[("G26", "outline"), ("REAR", "straight rear"), ("B18", "real unit")],
    build=["Flat frame round both sockets."],
)
# sockets -----------------------------------------------------------------------------------------------------------------
for c, col, nm in (("white", "#e8e8e4", "left"), ("red", "#c4202a", "right"), ("yellow", "#e0b020", "digital")):
    P.part(
        f"rca_{c}",
        f"RCA socket, {c} ({nm})",
        "socket",
        dict(dia=f_(8.3, "body"), protrude=est(8.2, "usual length of this socket; the owner photo agrees by eye", 0.8)),
        dims=dict(flange_dia=f_(11.8, "coloured ring at the panel", 0.3), bore_dia=est(3.4, "RCA standard pin hole", 0.3)),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[11.4, 1.6], colour=col),
                dict(
                    rz=[[1.7, 1.0], [4.15, 1.0], [4.15, 8.2], [3.7, 8.2], [3.7, 1.8], [1.7, 1.8], [1.7, 1.0]],
                    colour="#c9cacc",
                    metal=True,
                ),
                dict(cyl=[7.0, 5.6], at=[0, 0, 1.6], colour=col),
                dict(cyl=[3.4, 6], at=[0, 0, 2.5], cut=True),
            ],
            c="drw",
            src="G26",
            tol=0.4,
        ),
        look=dict(type="socket", style=f"rca_{c}"),
        standard="rca-jack",
        material="nickel sleeve, coloured plastic",
        colour=col,
        finish="gloss",
        refs=[("G26", "places and circles"), ("REAR", "colours"), ("B18", "real unit"), ("OREAR", "owner photo")],
        build=["Coloured flange, metal sleeve, coloured core."],
        same_as=None if c == "white" else "rca_white",
    )
P.part(
    "jack_remote",
    "REMOTE START socket 3.5 mm",
    "socket",
    dict(dia=f_(6.4, "rim"), protrude=est(0.6, "flat rim", 0.4)),
    dims=dict(bore_dia=f_(3.5, "hole")),
    profile=dict(kind="revolve", rz=[[1.75, -2], [3.2, -2], [3.2, 0.6], [1.75, 0.6], [1.75, -2]], c="drw", src="G26"),
    look=dict(type="socket", style="jack_35"),
    standard="jack-3.5mm",
    material="black plastic",
    colour="#0c0c0d",
    finish="satin",
    refs=[("G26", "circles"), ("B18", "real unit"), ("REAR", "straight rear")],
    build=["Ring with a hole."],
)


def box_socket(pid, name, w, h, style, refs, bits, col="#0b0b0c", pro=0.5, r=0.6, **kw):
    P.part(
        pid,
        name,
        "socket",
        dict(w=f_(w, "opening"), hgt=f_(h, "opening"), protrude=est(pro, "nearly level with the panel", 0.4)),
        dims=dict(corner_r=est(r, "as it looks", 0.4)),
        profile=dict(kind="solids", solids=bits, c="drw", src="G26", tol=0.4),
        look=dict(type="socket", style=style),
        material=kw.pop("material", "metal shell, plastic core"),
        colour=col,
        finish="satin",
        refs=refs,
        build=kw.pop("build", ["Shell flush in the panel, dark inside with its tongue."]),
        **kw,
    )


shell = lambda w, h, d, t=0.5, col="#b9bbbe": [
    dict(box=[w, h, 0.5], r=0.5, colour=col, metal=True),
    dict(box=[w - 2 * t, h - 2 * t, 2], r=0.3, at=[0, 0, 0.1], cut=True),
    dict(box=[w - 2 * t, h - 2 * t, 0.1], at=[0, 0, 0], colour="#060607"),
]
RS = [("G26", "outline"), ("REAR", "straight rear"), ("OREAR", "owner photo")]
BLUE = "#1f6fd0"
box_socket(
    "usb_a",
    "USB type A socket (blue tongue)",
    12.2,
    5.0,
    "usb_a",
    RS + [("B18", "real unit")],
    shell(12.2, 5.0, 0.5) + [dict(box=[10.4, 1.6, 0.3], at=[0, -0.7, 0.12], colour=BLUE)],
    standard="usb-a-receptacle",
)
box_socket(
    "usb_a_front",
    "USB 1 socket at the front (black tongue)",
    12.2,
    5.0,
    "usb_a",
    [("G26", "outline"), ("FRONT", "straight front"), ("B19", "real unit")],
    [
        dict(inset=[[0, 0], [0, 0.4]], w=17.8, d=10, r=2.0, colour="#0c0d0f"),
        dict(box=[12.2, 5.0, 2], at=[0, 0, 0.15], cut=True),
        dict(box=[12.2, 5.0, 0.1], at=[0, 0, 0.1], colour="#b9bbbe", metal=True),
        dict(box=[11.2, 4.0, 0.1], at=[0, 0, 0.15], colour="#060607"),
        dict(box=[10.4, 1.6, 0.15], at=[0, -0.7, 0.2], colour="#26272a"),
    ],
    standard="usb-a-receptacle",
)
box_socket(
    "usb_b",
    "USB type B socket",
    13.0,
    11.7,
    "usb_b",
    RS + [("B18", "real unit")],
    shell(13.0, 11.7, 0.5)
    + [dict(box=[6.4, 4.8, 0.35], at=[0, 1.6, 0.12], colour=BLUE), dict(box=[7.0, 1.6, 0.35], at=[0, -4.0, 0.12], colour=BLUE)],
    standard="usb-b-receptacle",
)
box_socket(
    "rj45",
    "LINK socket (RJ45)",
    14.4,
    12.3,
    "rj45",
    RS + [("B18", "real unit")],
    shell(14.4, 12.3, 0.5)
    + [
        dict(box=[2.6, 1.4, 0.3], at=[-5, 4.6, 0.12], colour="#3fd05a", glow=0.4),
        dict(box=[2.6, 1.4, 0.3], at=[5, 4.6, 0.12], colour="#e8b63a", glow=0.4),
    ],
    standard="rj45-jack",
)
IEC = [[-12, -8], [12, -8], [12, 3.2], [7.2, 8], [-7.2, 8], [-12, 3.2]]
box_socket(
    "iec_in",
    "AC IN socket (C14)",
    30.5,
    23.4,
    "iec_c14",
    RS + [("B18", "real unit")],
    [
        dict(box=[30.5, 23.4, 1.4], r=2.2),
        dict(xy=IEC, h=3, at=[0, 0, 0.4], cut=True),
        dict(xy=IEC, h=0.1, at=[0, 0, 0.31], colour="#050506"),
    ]
    + [dict(box=[2.0, 4.2, 0.8], at=[x, y, 0.4], colour="#c9cacc", metal=True) for x, y in ((-7, -1.8), (0, 2.6), (7, -1.8))],
    pro=1.4,
    r=2.2,
    material="black plastic, three nickel pins",
    standard="iec-c14-inlet",
    build=["Frame with a deep six-cornered opening and three flat pins."],
)
P.part(
    "power_button",
    "POWER button",
    "button",
    dict(dia=f_(14.5, "cap"), protrude=est(2.0, "stands a little out of its ring", 0.8)),
    dims=dict(ring_dia=f_(18.4, "ring")),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [9.2, 0], [9.2, 0.8], [8.8, 1.1], [7.5, 1.1], [7.5, 0.2], [0, 0.2]], colour="#0c0c0d"),
            dict(rz=[[0, 0.2], [7.25, 0.2], [7.25, 1.6], [6.8, 2.0], [0, 2.0]]),
            dict(xy=arc(0, 0, 4.3, -55, 235, 24) + arc(0, 0, 3.4, 235, -55, 24), h=0.06, at=[0, 0, 1.98], colour="#3a3b3d"),
            dict(box=[0.9, 4.4, 0.06], at=[0, -2.6, 1.98], colour="#3a3b3d"),
        ],
        c="drw",
        src="G26",
        tol=0.5,
    ),
    look=dict(type="button", style="round"),
    material="plastic",
    colour="#dcdee0",
    finish="white, printed power sign",
    motion=dict(kind="press", axis="y", latching=True, travel_mm=est(2, "push-push mains switch", 1)),
    refs=[("G26", "circles"), ("REAR", "white cap"), ("B18", "real unit")],
    build=["Ring and round cap."],
)
P.part(
    "lock_slot",
    "Lock slot",
    "socket",
    dict(w=f_(7.0, "opening"), hgt=f_(3.0, "opening"), protrude=est(0.1, "only a hole in the sheet", 0.1)),
    look=dict(type="socket", style="lock_slot"),
    profile=dict(kind="solids", solids=[dict(box=[7, 3, 0.1], r=1.0)], c="drw", src="G26"),
    standard="kensington-slot",
    material="hole in the sheet",
    colour="#030303",
    finish="dark",
    refs=[("G26", "outline"), ("REAR", "straight rear")],
    build=["Cut through the panel."],
)
P.part(
    "sd_slot",
    "SD card slot with thumb hollow",
    "socket",
    dict(w=f_(25.0, "slot"), hgt=f_(4.0, "slot"), protrude=est(0.2, "level with the wall", 0.2)),
    dims=dict(inner_w=f_(22.6, "inner opening"), hollow_w=f_(11.9, "thumb hollow"), hollow_h=f_(7.3, "z 31 to 38.3")),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[11.9, 0.1], colour="#0a0a0c", within=dict(box=[12, 7.3, 1])),
            dict(box=[25, 4, 0.12], r=0.3, colour="#5a5b5e"),
            dict(box=[24.2, 3.2, 0.16], r=0.3, colour="#010101"),
        ],
        c="drw",
        src="G26",
        tol=0.4,
    ),
    look=dict(type="socket", style="sd_card"),
    material="hollow in the pod wall",
    colour="#060607",
    finish="dark",
    refs=[("G26", "outline"), ("FRONT", "straight front"), ("B19", "real unit")],
    build=["Slot through the wall with a round hollow above and below its middle for finger and thumb."],
)
# supplied with the unit
P.part(
    "lead_mains",
    "Mains lead",
    "cable",
    dict(dia=est(7, "usual C13 lead", 1), h=est(1500, "usual length", 300)),
    profile=dict(kind="path", path=[[0, 0, 3.5], [60, 0, 3.5], [60, 40, 3.5], [0, 40, 3.5]], dia=7, c="est"),
    look=dict(type="cable"),
    material="black PVC",
    colour="#111112",
    finish="matt",
    refs=[("LEADS", "supplied leads"), ("SP_CORD", "on its own"), ("B12", "in the box")],
    build=["Not part of the view."],
)
P.part(
    "lead_usb",
    "USB 3 lead, blue",
    "cable",
    dict(dia=est(5.5, "usual USB 3 lead", 1), h=tp(1800, "SP_USB", "the shop says 5.9 feet", 50)),
    profile=dict(kind="path", path=[[0, 0, 3], [60, 0, 3], [60, 40, 3], [0, 40, 3]], dia=5.5, c="est"),
    look=dict(type="cable"),
    material="blue PVC",
    colour="#2060c8",
    finish="matt",
    refs=[("LEADS", "supplied leads"), ("SP_USB", "on its own"), ("B12", "in the box")],
    build=["Not part of the view."],
)

# ---- 3. places ----------------------------------------------------------------------------------------------------------
P.place("case", "case", 160, 209.5, 0)
P.place("top_cover", "cover", 160, a(215.15, "middle of y 14.8 to 415.5", 0.5), N(H) - TH, parent="case")
P.place("front_face", "front_face", 160, 417.25, 0, parent="cover")
P.place("rear_face", "rear_face", 160, 8.05, 0, parent="cover")
P.place("cheek", "cheek_left", 1.53, 209.5, 0, parent="case")
P.place("cheek", "cheek_right", 318.47, 209.5, 0, parent="case", mirror=True)
P.place("pod", "pod", 160, 209.5, 0, parent="case")
P.place("end_vent", "vent_left", 16.3, ph(159, "LEFT", "middle", 1.5), f_(39.2, "middle", 1.5), parent="pod", face="left")
P.place("end_vent", "vent_right", 303.7, ph(159, "RIGHT+B18", "middle", 1.5), f_(39.2, "middle", 1.5), parent="pod", face="right")
P.place(
    "light_bar",
    "light_bar",
    f_(160.0, "middle"),
    ph(414, "FRONT", "its length fits the drawing only when it lies close behind the front face", 4),
    56.9,
    parent="case",
)
P.place("rear_panel", "rear_panel", f_(160.1, "middle"), PY0, 0, parent="pod")
for n, x, y in FEET:
    yy = ph(y, "B18+LEFT", "rear 80.2 to 82.7, front 378.1 to 379.5 by several ways", 1.5)
    P.place("foot", f"foot_{n}", f_(x, "middle of the ring"), yy, 0, parent="pod")
    P.place("foot_column", f"column_{n}", f_(x, "middle of the ring"), yy, 30.8, parent="pod")
WELLS = [
    ("well_pair", "well_loop", 26.29, 193.88, 0.8),
    ("well_pair", "well_sync", 294.72, 209.91, 0.8),
    ("well_pair", "well_bend", 294.72, 396.2, 0.8),
    ("well_motor", "well_motor", 294.71, 181.36, 0.8),
    ("well_round", "well_skip", 26.3, 284.53, 0.8),
    ("well_round", "well_jump", 26.3, 316.58, 0.8),
    ("well_cue", "well_cue", 26.33, 356.5, 0.8),
    ("well_cue", "well_play", 26.33, 393.2, 0.8),
]
for p, i, x, y, dep in WELLS:
    P.place(p, i, a(x, "middle"), a(y, "middle"), -0.8, parent="cover", on_top=True)
P.place("fader_tray", "fader_tray", a(294.71, "middle"), a(313.57, "middle"), -2.8, parent="cover", on_top=True)
P.place("encoder_ring", "autoloop_ring", a(26.29, "middle"), a(164.34, "middle"), 0, parent="cover", on_top=True)
P.place("select_dish", "select_dish", a(280.94, "middle"), a(ly(72.12), "middle"), 0, parent="cover", on_top=True)
P.place("base_ring", "base_ring", CX, CY, 0, parent="cover", on_top=True)
P.place("light_ring", "light_ring", CX, CY, 0, parent="cover", on_top=True)
P.place("platter", "platter", CX, CY, 90.91, parent="case")
P.place("slipmat", "slipmat", CX, CY, 107.4, parent="platter")
P.place("record", "record", CX, CY, 108.2, parent="slipmat")
P.place("hub", "hub", CX, CY, 109.7, parent="record")
P.place("spindle", "spindle", CX, CY, 116.75, parent="case")
P.place("glass", "glass", a(160.0, "middle"), a(ly(67.71), "middle"), 0, parent="cover", on_top=True)
DECK = [
    (8, 146.4),
    (312, 146.4),
    (98, 146.4),
    (222, 146.4),
    (57, 197.4),
    (263, 197.4),
    (8, 234.7),
    (312, 234.7),
    (57, 311.4),
    (263, 311.4),
    (8, 332.9),
    (312, 332.9),
    (98, 359.7),
    (222, 359.7),
]
LID = [(8, 28.5), (312, 28.5), (65, 26.5), (255, 26.5), (8, 121), (312, 121), (65, 121), (255, 121)]
for i, (x, y) in enumerate(DECK):
    P.place(
        "screw_top", f"screw_deck_{i + 1}", a(x, "circle", 0.3), a(y, "circle", 0.3), 0, parent="cover", on_top=True, face="top"
    )
for i, (x, y) in enumerate(LID):
    P.place(
        "screw_top",
        f"screw_lid_{i + 1}",
        a(x, "circle", 0.3),
        a(ly(y), "circle", 0.3),
        0,
        parent="cover",
        on_top=True,
        face="top",
    )
for i, x in enumerate((25.4, 160, 294.6)):
    P.place("screw_face", f"screw_front_{i + 1}", f_(x, "circle"), 419, f_(65.0, "circle"), parent="front_face", face="front")
for i, (x, z) in enumerate(((25, 112.6), (160, 120.2), (295.5, 112.4))):
    P.place(
        "screw_face",
        f"screw_rear_{i + 1}",
        f_(x, "circle"),
        (z - 103.8) * T20,
        f_(z, "circle"),
        parent="rear_face",
        axis=(0, -C20, S20),
    )
for i, (x, z) in enumerate(((272.3, 66.3), (163.6, 66.5), (251.8, 57.8), (235.8, 57.8))):
    P.place("screw_panel", f"screw_panel_{i + 1}", f_(x, "circle"), PY0, f_(z, "circle"), parent="rear_panel", face="rear")
P.place("screw_earth", "screw_earth", f_(48.0, "circle"), PY0, f_(46.5, "circle"), parent="rear_panel", face="rear")
P.place("usb_housing", "usb_housing", f_(195.05, "middle"), PY0 + 0.1, f_(60.1, "middle"), parent="rear_panel", face="rear")
for i, (x, y) in enumerate(((35.2, 8), (284.9, 8), (160, 17.1), (160, 38.8), (62.9, 31.4), (257.3, 31.4))):
    P.place(
        "screw_panel",
        f"screw_under_{i + 1}",
        ph(x, "B18+OREAR", "under the lid part", 2),
        ph(y, "B18+OREAR", "under the lid part", 2.5),
        under(y) - (0.6 if i > 2 else 0),
        parent="case",
        axis=(0, -S20, -C20),
    )
P.place("lead_mains", "lead_mains", 420, 60, 0, shown=False)
P.place("lead_usb", "lead_usb", 420, 140, 0, shown=False)

put = P.put
at = lambda x, y: (a(x, "middle"), a(y, "middle"))
lat = lambda x, raw: (a(x, "middle"), a(ly(raw), "middle on the lid, turned into plan", 0.3))
put("key_eject", "lid.eject", lat(17.78, 18.03), "media", "Eject media", label="MEDIA EJECT", cap_icon="eject")
put("key_round", "lid.view", lat(49.33, 29.05), "browse", "View / utility", cap_text="VIEW", label="-PREFERENCES /UTILITY")
put("key_lid", "lid.source", lat(49.34, 52.58), "browse", "Source", cap_text="SOURCE")
put("key_lid", "lid.shortcuts", lat(49.34, 76.62), "browse", "Shortcuts", cap_text="SHORTCUTS")
put("key_round_green", "lid.layer", lat(49.33, 100.16), "browse", "Layer", cap_text="LAYER")
for n, raw in (("usb", 51.33), ("sd", 64.61), ("network", 77.88)):
    put("media_led", f"media.{n}", lat(17.78, raw), "media", f"{n.upper()} lamp")
put("key_round_small", "lid.back", lat(267.92, 39.07), "browse", "Back", cap_text="BACK")
put("key_round_small", "lid.fwd", lat(293.96, 39.06), "browse", "Forward", cap_text="FWD")
put("encoder_cap", "lid.select", lat(280.94, 72.12), "browse", "Select / load", label="SELECT/●LOAD")
P.place("lcd", "lcd_area", a(160.0, "middle"), a(ly(67.71), "middle"), 0.4, parent="glass", on_top=True)
P.control_of(
    ["glass", "lcd_area"],
    "lid.display",
    lat(160.0, 67.71),
    "browse",
    "Touch display",
    "display",
    w=151.8,
    d=95.1,
    h=0.4,
    src="G23",
    touch=True,
    tilt_deg=20.0,
)
put("encoder_cap", "loop.auto", at(26.29, 164.34), "loop", "Auto loop / loop move", label="AUTO LOOP", sublabel="LOOP MOVE")
put("key_small", "loop.in", at(17.44, 193.88), "loop", "Manual loop in", cap_text="IN")
put("key_small", "loop.out", at(35.16, 193.88), "loop", "Manual loop out", cap_text="OUT")
put("key_wide_green", "play.censor", at(26.3, 236.41), "transport", "Censor / reverse", cap_text="CENSOR", sublabel="REVERSE")
for i, x, c in (("prev", 15.53, "previous"), ("next", 37.06, "next")):
    put("key_round", f"track.{i}", at(x, 284.53), "transport", f"Track skip {c}", cap_icon="skip_" + i)
    put("key_round", f"jump.{i}", at(x, 316.58), "transport", f"Beat jump {c}", cap_icon="jump_" + i)
put("key_cue", "play.cue", at(26.33, 356.5), "transport", "Cue", cap_text="CUE")
put("key_play", "play.play", at(26.33, 393.2), "transport", "Play / pause", cap_icon="play_pause")
put("knob_torque", "motor.torque", at(252.65, 154.82), "motor", "Torque: normal / high", label="TORQUE ADJUST")
put("knob_stop", "motor.stop_time", at(294.71, 154.82), "motor", "Stop time", label="STOP TIME")
put("key_wide_blue", "motor.motor", at(294.71, 181.36), "motor", "Motor on / off", cap_text="MOTOR")
put("key_small_green", "sync.sync", at(285.86, 209.91), "sync", "Sync", cap_text="SYNC", sublabel="OFF")
put("key_small", "sync.master", at(303.59, 209.91), "sync", "Master", cap_text="MASTER")
put("key_small_green", "pitch.key_lock", at(294.73, 234.46), "pitch", "Key lock", cap_icon="note", sublabel="RESET")
put("fader_cap", "pitch.fader", at(294.71, 313.57), "pitch", "Pitch fader", slot=dict(x=294.71, y0=258.7, y1=368.4, w=2.7))
put("key_small", "pitch.bend_minus", at(285.86, 396.2), "pitch", "Pitch bend -", cap_icon="minus", group_label="PITCH BEND")
put("key_small", "pitch.bend_plus", at(303.59, 396.2), "pitch", "Pitch bend +", cap_icon="plus", group_label="PITCH BEND")
put("key_round_small", "play.slip", at(257.66, 349.13), "transport", "Slip", cap_text="SLIP")
put("key_shift", "pads.shift", at(78.88, 376.17), "pads", "Shift", cap_text="SHIFT")
MODES = [
    ("hot_cue", 119.45, "HOT CUE"),
    ("loop", 146.49, "LOOP"),
    ("roll", 173.53, "ROLL"),
    ("slicer", 200.57, "SLICER"),
    ("left", 227.62, "◀"),
    ("right", 254.66, "▶"),
]
for i, x, t in MODES:
    put(
        "key_mode_blue" if i == "hot_cue" else "key_mode",
        f"pads.{i}",
        at(x, 376.17),
        "pads",
        {"◀": "Parameter left", "▶": "Parameter right"}.get(t, t.title() + " mode"),
        cap_text=t,
    )
for i, x in enumerate((65.35, 92.40, 119.44, 146.48, 173.54, 200.57, 227.62, 254.65)):
    put(f"pad_{list(PADS)[i]}", f"pads.pad_{i + 1}", at(x, 396.2), "pads", f"Pad {i + 1}")
P.control_of(
    ["base_ring", "light_ring", "platter", "slipmat", "record", "hub", "spindle"],
    "platter.platter",
    (CX, CY),
    "platter",
    "Motorised platter with 7 inch record",
    "jog_wheel",
    style="platter_motorized",
    dia=204.8,
    h=18.8,
    top_dia=174.3,
    src="G23+G26",
    motor=True,
)
rz_ = lambda x, z: (f_(x, "middle"), f_(z, "middle"))
back = dict(face="rear", face_y=PY0)
for l, xs in (("a", 259.2), ("b", 244.2)):
    put("rca_white", f"rear.line_{l}_left", rz_(xs, 64.7), "rear", f"Line out layer {l.upper()} left", **back)
    put("rca_red", f"rear.line_{l}_right", rz_(xs, 50.7), "rear", f"Line out layer {l.upper()} right", **back)
put("rca_yellow", "rear.digital_a", rz_(229.2, 64.7), "rear", "Digital out layer A", **back)
put("rca_yellow", "rear.digital_b", rz_(229.2, 50.7), "rear", "Digital out layer B", **back)
put("jack_remote", "rear.remote", rz_(212.1, 68.7), "rear", "Remote start", label="REMOTE", **back)
put("usb_a", "rear.usb_2", rz_(195.1, 64.1), "rear", "USB 2", label="USB", **back)
put("usb_a", "rear.usb_3", rz_(195.1, 56.1), "rear", "USB 3", **back)
put("usb_b", "rear.usb_out", rz_(175.8, 57.6), "rear", "USB to computer", label="USB OUT", **back)
put("rj45", "rear.link", rz_(137.8, 58.75), "rear", "Network link", label="LINK", **back)
put("power_button", "rear.power", rz_(107.9, 57.2), "rear", "Power", label="POWER", cap_icon="power", **back)
put("lock_slot", "rear.lock", rz_(94.7, 75.0), "rear", "Lock slot", **back)
put("iec_in", "rear.ac_in", rz_(67.8, 57.2), "rear", "AC in", label="AC IN", **back)
fr = dict(face="front", face_y=358.5)
put("sd_slot", "front.sd", rz_(133.0, 34.7), "front", "SD card", label="SD", **fr)
put("usb_a_front", "front.usb_1", rz_(187.05, 37.4), "front", "USB 1", label="USB1", **fr)

# ---- 4. printing ----------------------------------------------------------------------------------------------------------
W_, G_ = "#e6e7e8", "#0c0d0e"


def lid(t, x0, y0, x1, y1, on=None, **k):
    if on:
        k = dict(
            on=on, level=0.45 if on.startswith("media.") else 1.45, **k
        )  # .1 over the face: the builder's film sags a little on the lid
    P.text(t, [x0, round(ly(y0), 2), x1, round(ly(y1), 2)], "G23", **k)


def deck(t, x0, y0, x1, y1, on=None, **k):
    P.text(t, [x0, dy(y0), x1, dy(y1)], "G23", **({"on": on} if on else {}), **k)


def tab(t, cx, cy, w, tx0, ty0, tx1, ty1, h=3.27):
    P.print("printed_box", [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], "G23", color=W_, corner_r=0.4)
    P.text(t, [tx0, ty0, tx1, ty1], "G23", color=G_)


rl = lambda y: round(ly(y), 2)
P.print(
    "printed_icon",
    [106.25, rl(3.98), 109.53, rl(9.94)],
    "G23",
    icon="power sign with a small arrow to the rear",
    color=W_,
    line_mm=0.35,
    outlines=[
        [[107.9 + 1.45 * math.sin(math.radians(q)), rl(8.1) - 1.45 * math.cos(math.radians(q))] for q in range(40, 321, 20)],
        [[107.9, rl(6.2)], [107.9, rl(8.0)]],
        [[107.02, rl(5.48)], [108.75, rl(5.48)], [107.9, rl(3.98)], [107.02, rl(5.48)]],
    ],
)
lid("-PREFERENCES", 34.03, 14.52, 62.13, 16.79)
lid("/UTILITY", 42.37, 17.88, 56.31, 20.14)
lid("MEDIA", 12.38, 27.2, 23.47, 29.35)
lid("EJECT", 12.51, 30.5, 23.31, 32.76)
P.print(
    "printed_icon",
    [15.98, rl(16.23), 19.56, rl(19.3)],
    "G23",
    icon="eject",
    on="lid.eject",
    level=0.45,
    color=W_,
    outlines=[
        [[15.98, rl(18.05)], [19.56, rl(18.05)], [17.77, rl(16.23)]],
        [[15.98, rl(18.68)], [19.56, rl(18.68)], [19.56, rl(19.3)], [15.98, rl(19.3)]],
    ],
)
lid("VIEW", 44.86, 28.06, 53.77, 30.21, "lid.view")
lid("SOURCE", 42.11, 51.45, 56.67, 53.71, "lid.source", color=LITC["green"])
lid("SHORTCUTS", 39.36, 75.53, 59.34, 77.69, "lid.shortcuts", color=LITC["green"])
lid("LAYER", 44.27, 99.12, 54.62, 101.24, "lid.layer", color=LITC["green"])
lid("BACK", 264.05, 38.04, 272.4, 40.08, "lid.back")
lid("FWD", 290.52, 38.1, 297.64, 40.03, "lid.fwd")
lid("SELECT/●LOAD", 267.17, 48.74, 294.66, 51.67)
lid("ZOOM/-GRID ADJUST", 261.07, 92.57, 300.91, 95.5)
lid("●●INST. DOUBLES", 265.44, 97.21, 296.42, 99.47)
P.print("printed_frame", [8.08, rl(44.75), 27.5, rl(95.07)], "G23", color=W_, line_mm=0.35, corner_r=1.2)
for t, b, o in (
    ("USB", (14.35, 50.2, 21.23, 52.46), "usb"),
    ("SD", (15.49, 63.47, 20.08, 65.73), "sd"),
    ("NETWORK", (11.1, 77.0, 24.47, 78.74), "network"),
):
    lid(t, *b, f"media.{o}", color=G_)
lid("MEDIA", 12.38, 84.99, 23.47, 87.13)
lid("STATUS", 11.26, 88.28, 24.34, 90.55)
P.brand([253.17, rl(14.95), 312.25, rl(19.15)], "G23", "maker name")
P.brand([258.08, rl(108.17), 303.83, rl(115.3)], "G23", "model name with a small box below its right end")
P.brand([50.97, dy(144.64), 91.0, dy(150.04)], "G23", "software partner sign and name")
P.print("printed_line", [49.4, dy(152.5), 91.3, dy(152.8)], "G23", color=W_)
deck("MEDIA PLAYER", 49.57, 155.21, 91.17, 157.2)
P.brand([57.0, 345.0, 79.5, 359.0], "TOP", "large letter of the model")
P.print("printed_line", [55.0, 361.35, 81.5, 361.65], "TOP", color=W_)
P.text("MOTORIZED", [57.0, 363.2, 79.5, 365.6], "TOP")
deck("NORMAL", 240.53, 139.12, 251.26, 140.72)
deck("HIGH", 254.61, 139.12, 260.62, 140.72)
P.print(
    "printed_dots",
    [249.75, dy(141.61), 255.57, dy(142.76)],
    "G23",
    points=[[250.32, dy(142.18)], [255.0, dy(142.18)]],
    dot_mm=1.15,
    color=W_,
)
deck("TORQUE", 245.32, 160.15, 259.88, 162.63)
deck("ADJUST", 246.66, 163.5, 259.48, 165.77)
deck("STOP TIME", 285.38, 139.1, 304.01, 141.36)
SM = [
    (287.31, 146.62),
    (290.44, 143.48),
    (294.73, 142.33),
    (299.01, 143.48),
    (302.15, 146.62),
    (286.16, 150.9),
    (303.3, 150.9),
    (287.3, 155.19),
    (302.15, 155.19),
]
P.print("printed_dots", [285.8, dy(141.97), 303.66, dy(155.55)], "G23", points=[[x, dy(y)] for x, y in SM], dot_mm=0.72, color=W_)
P.print(
    "printed_dots",
    [289.87, dy(157.75), 299.59, dy(158.9)],
    "G23",
    points=[[290.44, dy(158.33)], [299.01, dy(158.33)]],
    dot_mm=1.15,
    color=W_,
)
deck("FAST", 286.22, 160.19, 292.45, 161.78)
deck("SLOW", 296.96, 160.19, 304.38, 161.78)
deck("AUTO LOOP", 16.83, 142.89, 36.43, 145.15)
tab("LOOP MOVE", 26.3, 180.99, 21.9, 16.34, dy(176.06), 36.15, dy(178.12))
deck("MOTOR", 287.92, 176.24, 301.66, 178.64, "motor.motor", color="#4a7bff")
deck("IN", 15.8, 188.86, 19.04, 191.08, "loop.in")
deck("OUT", 31.48, 188.84, 38.93, 191.18, "loop.out")
deck("MANUAL LOOP", 13.48, 197.68, 39.18, 199.94)
deck("SYNC", 281.56, 204.98, 290.15, 207.01, "sync.sync", color=LITC["green"])
deck("MASTER", 299.1, 205.15, 308.14, 206.67, "sync.master")
tab("OFF", 285.86, 219.23, 7.9, 282.9, dy(214.25), 288.8, dy(216.35))
tab("RESET", 294.73, 241.94, 12.4, 290.0, dy(236.95), 299.5, dy(239.05))
kx, ky = 293.48, dy(228.17)
P.print(
    "printed_icon",
    [293.48, dy(228.17), 296.42, dy(232.9)],
    "G23",
    icon="note",
    on="pitch.key_lock",
    color=LITC["green"],
    outlines=[
        [
            [294.6, ky],
            [295.1, ky],
            [295.5, ky + 0.9],
            [296.42, ky + 1.9],
            [296.2, ky + 2.9],
            [295.95, ky + 2.9],
            [295.95, ky + 2.1],
            [295.15, ky + 1.4],
            [295.15, ky + 3.9],
            [294.6, ky + 4.65],
            [293.8, ky + 4.73],
            [293.48, ky + 4.1],
            [293.9, ky + 3.4],
            [294.6, ky + 3.3],
        ]
    ],
)
deck("CENSOR", 17.57, 231.13, 34.89, 233.79, "play.censor", color=LITC["green"])
tab("REVERSE", 26.3, 246.22, 16.9, 19.3, dy(241.25), 33.3, dy(243.35))
deck("TRACK SKIP", 15.81, 267.44, 36.63, 269.7)
deck("BEAT JUMP", 16.93, 299.6, 36.19, 301.81)
tab("SEARCH", 26.3, 329.11, 13.8, 20.2, dy(324.15), 32.4, dy(326.25))


def skip(x0, x1, y0, y1, flip, on):
    m = (x0 + x1) / 2
    X = (lambda x: 2 * m - x) if flip else (lambda x: x)
    c = (y0 + y1) / 2
    bar = 0.55
    t = (x1 - x0 - bar) / 2
    P.print(
        "printed_icon",
        [x0, y0, x1, y1],
        "G23",
        icon="skip",
        on=on,
        color=W_,
        outlines=[[[X(x0), y0], [X(x0 + bar), y0], [X(x0 + bar), y1], [X(x0), y1]]]
        + [[[X(x0 + bar + t * i), c], [X(x0 + bar + t * (i + 1)), y0], [X(x0 + bar + t * (i + 1)), y1]] for i in (0, 1)],
    )


skip(11.92, 18.89, dy(278.91), dy(282.3), False, "track.prev")
skip(33.64, 40.61, dy(278.91), dy(282.3), True, "track.next")


def jump(x0, x1, y0, y1, flip, on):
    m = (x0 + x1) / 2
    X = (lambda x: 2 * m - x) if flip else (lambda x: x)
    w = x1 - x0
    o = (
        [[x1, y1 - 0.3], [x1 - 1.2, y1 - 0.1]]
        + [
            [m + 0.6 + (w / 2 - 1.6) * math.cos(math.radians(q)), y1 - 0.2 - (y1 - y0 - 1.3) * math.sin(math.radians(q))]
            for q in range(10, 151, 20)
        ]
        + [[x0 + 2.6, y1 - 0.4], [x0, y1], [x0 + 0.5, y1 - 3.2]]
        + [
            [m + 0.5 + (w / 2 - 0.5) * math.cos(math.radians(q)), y1 - 0.3 - (y1 - y0 - 0.3) * math.sin(math.radians(q))]
            for q in range(150, 9, -20)
        ]
    )
    P.print(
        "printed_icon",
        [x0, y0, x1, y1],
        "G23",
        icon="curved arrow",
        on=on,
        color=W_,
        outlines=[[[round(X(x), 2), round(y, 2)] for x, y in o]],
    )


jump(11.59, 19.12, dy(310.41), dy(314.7), False, "jump.prev")
jump(33.3, 40.83, dy(310.41), dy(314.7), True, "jump.next")
deck("CUE", 18.7, 350.3, 33.5, 355.15, "play.cue")
P.print(
    "printed_icon",
    [18.6, dy(387.0), 33.7, dy(391.5)],
    "G23",
    icon="play / pause",
    text="play / pause sign",
    on="play.play",
    color=LITC["green"],
    outlines=[
        [[18.6, dy(387.25)], [22.8, dy(389.27)], [18.6, dy(391.25)]],
        [[24.5, dy(391.5)], [26.45, dy(387.0)], [27.4, dy(387.0)], [25.45, dy(391.5)]],
        [[29.4, dy(387.5)], [30.9, dy(387.5)], [30.9, dy(391.0)], [29.4, dy(391.0)]],
        [[32.2, dy(387.5)], [33.7, dy(387.5)], [33.7, dy(391.0)], [32.2, dy(391.0)]],
    ],
)
deck("REV", 85.78, 341.35, 91.73, 343.37)
deck("-", 87.34, 338.96, 89.49, 339.4)
deck("FWD", 227.62, 341.35, 234.87, 343.37)
deck("+", 229.97, 338.19, 232.12, 340.33)
SP = json.load(open(f"{RAW}/work/top.json"))["features"]
for g in SP:
    if g["id"] in ("F331", "F332"):
        P.print(
            "printed_icon",
            [g["x0"], dy(g["y0"]), g["x1"], dy(g["y1"])],
            "G23",
            icon="long curved arrow along the platter",
            color=W_,
            outlines=[[[round(q[0], 2), round(dy(q[1]), 2)] for q in g["pts"]]],
        )
deck("SLIP", 253.87, 343.95, 261.62, 346.35, "play.slip")
P.print(
    "printed_ticks" if False else "printed_lines",
    [283.3, 263.3, 306.1, 363.9],
    "G23",
    level=-1.6,
    line_mm=0.3,
    color=W_,
    points=[
        [x0, round(263.56 + 3.85 * i, 2), x1, round(263.56 + 3.85 * i, 2)]
        for i in range(27)
        if i not in (0, 13, 26)
        for x0, x1 in ((283.6, 292.6), (296.8, 305.8))
    ],
)
P.print(
    "printed_lines",
    [283.3, 263.2, 306.1, 364.0],
    "G23",
    level=-1.6,
    line_mm=0.6,
    color=W_,
    points=[
        [x0, round(263.56 + 3.85 * i, 2), x1, round(263.56 + 3.85 * i, 2)]
        for i in (0, 13, 26)
        for x0, x1 in ((283.6, 292.6), (296.8, 305.8))
    ],
)
P.print("printed_line", [276.6, dy(259.9), 276.8, dy(306.9)], "G23", color=W_)
P.print("printed_line", [276.6, dy(312.5), 276.8, dy(359.5)], "G23", color=W_)
P.print(
    "printed_box",
    [273.9, dy(308.4), 279.5, dy(310.9)],
    "G23",
    color="#f4f8ff",
    note="small lamp window of the 0 % point; lit white",
)
P.print(
    "printed_icon",
    [274.2, dy(254.3), 279.2, dy(258.6)],
    "G23",
    icon="triangle to the rear",
    color="#8c8e90",
    outlines=[[[274.2, dy(258.6)], [279.2, dy(258.6)], [276.7, dy(254.3)]]],
)
P.print(
    "printed_icon",
    [274.2, dy(360.8), 279.2, dy(365.1)],
    "G23",
    icon="triangle to the front",
    color="#8c8e90",
    outlines=[[[274.2, dy(360.8)], [279.2, dy(360.8)], [276.7, dy(365.1)]]],
)
deck("0", 271.55, 308.79, 273.08, 310.58)
deck("-", 271.4, 256.5, 273.2, 256.8)
deck("+", 271.39, 361.63, 273.16, 363.39)
deck("SHIFT", 73.75, 370.98, 84.73, 373.51, "pads.shift")
for t, x0, x1, o in (
    ("HOT CUE", 110.73, 128.09, "hot_cue"),
    ("LOOP", 141.36, 151.94, "loop"),
    ("ROLL", 169.22, 178.71, "roll"),
    ("SLICER", 193.71, 207.43, "slicer"),
):
    deck(t, x0, 370.98, x1, 373.51, f"pads.{o}", **(dict(color="#5a86ff") if o == "hot_cue" else {}))
P.print(
    "printed_icon",
    [225.38, dy(370.45), 228.74, dy(374.32)],
    "G23",
    icon="left",
    on="pads.left",
    color=W_,
    outlines=[[[225.38, dy(372.38)], [228.74, dy(370.45)], [228.74, dy(374.32)]]],
)
P.print(
    "printed_icon",
    [253.54, dy(370.45), 256.89, dy(374.32)],
    "G23",
    icon="right",
    on="pads.right",
    color=W_,
    outlines=[[[256.89, dy(372.38)], [253.54, dy(370.45)], [253.54, dy(374.32)]]],
)
deck("PITCH BEND", 284.61, 382.38, 305.38, 384.65)
tab("RANGE", 294.73, 405.52, 15.1, 289.6, dy(400.55), 299.9, dy(402.65))
P.print("printed_line", [284.07, dy(391.89), 287.66, dy(392.67)], "G23", on="pitch.bend_minus", level=1.34, color=W_)
P.print(
    "printed_lines",
    [301.89, dy(390.58), 305.29, dy(393.98)],
    "G23",
    on="pitch.bend_plus",
    level=1.34,
    line_mm=0.78,
    color=W_,
    points=[[301.89, dy(392.28), 305.29, dy(392.28)], [303.59, dy(390.58), 303.59, dy(393.98)]],
)
deck("SD", 130.8, 405.2, 135.13, 407.33)
deck("USB 1", 182.96, 405.2, 191.17, 407.33)
for x0, x1, y0, y1 in ((132.1, 133.83, 408.57, 410.07), (186.19, 187.93, 408.51, 410.02)):
    P.print(
        "printed_icon",
        [x0, dy(y0), x1, dy(y1)],
        "G23",
        icon="triangle to the front",
        color=W_,
        outlines=[[[x0, dy(y0)], [x1, dy(y0)], [(x0 + x1) / 2, dy(y1)]]],
    )


def back_text(t, x0, z0, x1, z1):
    P.text(t, [x0, z0, x1, z1], "G26", face="rear", lies_on="rear_panel, y 47.3", level=-47.25)


for t, *b in (
    ("LINE OUT", 244.21, 75.01, 259.18, 77.14),
    ("LAYER A", 253.5, 72.1, 265.12, 73.82),
    ("LAYER B", 238.65, 72.1, 250.06, 73.82),
    ("DIGITAL", 222.85, 75.01, 235.23, 77.14),
    ("OUT", 225.7, 71.92, 232.47, 74.05),
    ("L", 250.97, 63.95, 252.62, 65.97),
    ("L", 235.94, 63.95, 237.59, 65.97),
    ("R", 251.28, 49.91, 252.8, 51.93),
    ("R", 236.26, 49.91, 237.77, 51.93),
    ("A", 219.85, 64.01, 222.15, 66.03),
    ("B", 220.0, 49.83, 222.0, 51.85),
    ("REMOTE", 206.01, 72.85, 219.72, 74.98),
    ("USB", 192.01, 69.83, 198.48, 71.96),
    ("2", 204.07, 63.02, 205.86, 65.02),
    ("3", 204.05, 54.82, 205.88, 56.87),
    ("USB OUT", 168.48, 67.01, 182.94, 69.14),
    ("LINK", 133.9, 67.01, 141.24, 69.03),
    ("POWER", 102.43, 68.68, 114.05, 70.81),
    ("AC IN", 74.27, 74.54, 83.14, 76.67),
    ("100V-240V~", 52.21, 74.56, 72.25, 76.62),
    ("50/60 Hz 1.5A", 56.59, 71.21, 79.11, 73.34),
):
    back_text(t, *b)
P.print(
    "printed_icon",
    [93.64, 68.38, 95.43, 71.41],
    "G26",
    face="rear",
    lies_on="rear_panel, y 47.3",
    level=-47.25,
    icon="padlock",
    color=W_,
)
P.print(
    "printed_icon",
    [45.9, 51.23, 50.0, 55.33],
    "G26",
    face="rear",
    lies_on="rear_panel, y 47.3",
    level=-47.25,
    icon="earth sign in a circle",
    color=W_,
)
P.brand([67.4, 112.9, 252.7, 126.8], "G26", "maker name", face="rear")
P.brand([91.5, 69.9, 228.5, 79.6], "G26", "maker name", face="front")
for f in ("left", "right"):
    P.brand([164.0, 67.7, 343.5, 81.3], "LEFT" if f == "left" else "RIGHT", "maker name along the end", face=f)
P.text("SD", [133.9, 25.43, 137.2, 28.84], "G26", face="front", lies_on="recess wall, y 358.5", level=-60.45)
P.text("USB1", [186.6, 26.75, 195.25, 29.8], "G26", face="front", lies_on="recess wall, y 358.5", level=-60.45)
P.print(
    "printed_icon",
    [128.6, 25.43, 131.4, 28.84],
    "G26",
    face="front",
    lies_on="recess wall, y 358.5",
    level=-60.45,
    icon="card sign",
    color=W_,
)
P.print(
    "printed_icon",
    [178.34, 26.55, 185.83, 30.03],
    "G26",
    face="front",
    lies_on="recess wall, y 358.5",
    level=-60.45,
    icon="USB sign",
    color=W_,
)


# ---- 5. proof ------------------------------------------------------------------------------------------------------------
def cam(src, name, file, hold, note, drop=()):
    q = json.load(open(f"{RAW}/work/{file}"))
    pts, test = {}, []
    for n, X, U in zip(q["N"], q["X"], q["U"]):
        if n in drop:
            continue
        k = tuple(round(float(v), 3) for v in X)
        pts[k] = tuple(round(float(v), 2) for v in U)
        if n in hold:
            test.append(" ".join(f"{c}{v:g}" for c, v in zip("xyz", k)))
    P.camera(src, pts, test=test, name=name, note=note)


def marks(src, name, files, hold, note, drop=()):
    pts, test = {}, []
    for f in files:
        q = json.load(open(f"{RAW}/work/{f}"))
        q = q if isinstance(q, list) else [dict(n=n, X=X, U=U) for n, X, U in zip(q["N"], q["X"], q["U"])]
        for m in q:
            if m["n"] in drop:
                continue
            k = tuple(round(float(v), 3) for v in m["X"])
            pts[k] = tuple(round(float(v), 2) for v in m["U"])
            if m["n"] in hold:
                test.append(" ".join(f"{c}{v:g}" for c, v in zip("xyz", k)))
    P.camera(src, pts, test=test, name=name, note=note)


marks(
    "TOP",
    "top",
    ("topmarks.json", "q_top.json"),
    ("SHORT", "PAD4", "SLIP", "FWD", "CENSOR"),
    "light frames of the keys on deck and lid, white tabs",
)
marks(
    "HERO",
    "hero",
    ("q_af.json", "heromarks.json"),
    ("SE", "Jtr", "VIEW", "BACK", "FWD", "IN", "SLIP", "PAD4", "MOTOR"),
    "white tabs on the deck and the front lettering box; keys of deck and lid are left out as a test",
    drop=("LAYER", "SOURCE", "SHORT", "CENSOR", "PLAY", "CUE", "PAD1", "PAD8", "PBP", "KEYLOCK", "OUT"),
)
cam(
    "LEFT",
    "left end photo",
    "q_left.json",
    ("MOTOR", "SLIP", "LAYER", "BJ_L", "GBL"),
    "phone photo of a used unit, lens bend not taken out here",
)
cam(
    "RIGHT",
    "right end photo",
    "q_right.json",
    ("SYNC", "SLIP", "BACK", "SHIFT", "GTR"),
    "phone photo of a used unit, lens bend not taken out here",
)
marks(
    "FRONT",
    "front photo",
    ("frontmarks2.json",),
    ("J_BL", "P_UL", "col_L410", "col_R410", "foot_L570", "foot_R612"),
    "maker render straight from the front; marks on the front face and the outer edges of the columns and feet",
)
cam(
    "REAR",
    "rear photo",
    "q_rear2.json",
    ("pow", "ra2", "link", "N_TL", "ck_L290", "ck_R290", "col_L470", "col_R470", "foot_L660", "foot_R660"),
    "maker render straight from behind; marks on rear face, socket panel, lower edge of the end cheeks and outer edges of columns and feet",
)
IP = "https://instrumentalparts.com/shop-by-brand/denon-audio-and-dj-parts/denon-sc5000m-prime-spare-parts/"
BC = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/"
for p, n, u, s in (
    (["glass", "lcd"], "OTUMOH9522MD-T", "778937/116496/0TUM0H9522MD-T__35613.1664310961.png", "display with touch glass"),
    ("platter", "MD998AYAH01", "778741/116199/MD998AYAH01__71830.1643144702.jpg", "motor on its board, sits under the platter"),
    (
        "encoder_cap",
        "PT0710629201",
        "364210/117385/photo-shot.png_-_2024-08-14T093842.834__67709.1723642741.png",
        "chrome turning knob",
    ),
    (["record", "hub"], "TWBAJP0801", "765403/115777/IMG_20200506_153359__47049.1588804941.jpg", "record with hub adaptor"),
    ("platter", "TWMT070520206", "778740/116196/TWMT070520206__67274.1643144527.jpg", "metal platter"),
    (
        ["key_small", "key_cue", "pad_yellow"],
        "TWPC17C02301",
        "778846/116968/TWPC17C02301__20558.1682446185.png",
        "function board under the keys",
    ),
    ("lead_mains", "PW63200UC01", "359058/116381/PW63200UC01__88339.1658340193.png", "mains lead"),
    ("lead_usb", "CA090218001", "363267/109265/usb-cable-3-0-a-b-5-9-blue-denon-dj-1__71826.1544684528.jpg", "USB 3 lead"),
):
    P.spare(p, n, BC + u, IP, s)
P.flat_file(
    "TOP",
    "work/flat-top.json",
    note="camera.py flat, seen from above: 22 of 47 within 0.5 mm. The rest are drawn outlines at cap height in a picture with perspective (camera 2 m up): pieces on the raised lid come out 1 to 1.5 mm off, those on the deck up to 1.2 mm. The solved top camera takes that out: 0.19 mm on its test marks.",
)
P.gaps = [
    "bottom: no picture of the underside was found. Looked for pictures on second-hand shops in Japan and the Netherlands, forums, reviews and shops; the SC5000 with the same body has none either. Only the slope under the lid part is seen (bonedo_18, owner photos). Screws, labels and openings of the pod floor are not known.",
    "The published height 135 mm agrees with the end cheeks (134.8). top_face_above_desk_mm is the lid line carried on to y 0 (139.7), a construction value, not the highest point.",
    "How far the socket panel and the wall with the card slot lie back: 47.3 (±3) from the rear (46.2 in the straight rear picture) and 358.5 (±9): the real unit in the review photo gives 357 to 361 (±4), the straight front picture of the maker 366 to 370.",
    "Feet and columns, how far back: rear pair 81.4 (±2) in the straight rear picture and 80.9 to 81.5 on the used unit (both ends), front pair 380.5 (±2) in the straight front picture, 378.0 to 378.6 on the used unit, 377 to 380 in the review photo. Used here: 81.2 and 379.0, ±2. Across, both pictures and the drawing agree within 0.4 mm.",
    "Printing on the socket panel and on the recess wall is given in x and z; it lies on y 47.3 and y 358.5, not on the outer planes of the body (word lies_on).",
    "inside: only pictures of the SC5000 and of single spare parts were found, no picture of the SC5000M opened. No service manual or exploded view was found.",
    "Estimates: sheet thickness, depth of the trays, groove depth of the platter, height of the silver ring, length of the RCA sockets, thickness of slipmat against record.",
    "zzounds, fullcompass, musicstore.de and guitarcenter turn the tool away; their links are kept, their pictures were not taken.",
]
P.brief = dict(
    summary="A black desktop player with a brushed sheet over deck and leaning lid, a 7 inch motor platter with a silver grooved rim and light ring, a 7 inch touch display in the lid, about thirty framed light keys, two chrome knobs and four large metal foot rings.",
    start_from="The SC5000 Prime has the same body; the SC6000M Prime has the same kind of platter.",
    new_shapes=[
        "Body seen from the end: level deck with a lid part leaning 20 degrees, rear end cut square to the lid.",
        "Pod under the body with a leaning front, a recess and notches round the foot rings.",
        "Platter rim with 100 tapered grooves.",
        "Two broken rings of slots as end vent.",
        "Mirrored fields of slanted vent bars at the rear.",
        "Chrome knob with 12 grooves.",
        "Switch knob with two hollow sides.",
    ],
    order=[
        "case and sheet",
        "cheeks, pod, columns, feet",
        "trays, keys",
        "platter group",
        "knobs, fader",
        "glass",
        "rear panel with sockets",
        "printing",
    ],
)
P.play = [
    "PLAY/PAUSE starts and stops; CUE returns to the cue point.",
    "The platter turns by motor while playing; MOTOR switches the motor off and on.",
    "TORQUE has two positions, NORMAL and HIGH; STOP TIME sets how long the platter takes to stop.",
    "The record can be held and turned by hand; the light ring shows the layer colour.",
    "SELECT turns and presses to choose and load.",
    "AUTO LOOP turns for the length and presses to start.",
    "Eight pads with four modes; SHIFT gives each key its second function.",
    "Pitch fader: 100 mm way, middle is 0 %.",
]
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ok = P.write(out)
    # kit.py leaves the picture centre out of cameras solved from P.camera; assemble.py, zoom.py and pic.py ask for it
    rows = json.load(open(f"{out}/references.json"))
    for c in rows:
        c.setdefault("centre_px", [c["frame"][0] / 2, c["frame"][1] / 2])
    json.dump(rows, open(f"{out}/references.json", "w"), indent=1, ensure_ascii=False)
    sys.exit(0 if ok else 1)
