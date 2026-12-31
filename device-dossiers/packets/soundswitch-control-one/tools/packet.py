"""SoundSwitch Control One packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "soundswitch-control-one"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- sources -------------------------------------------------------------------------------------------------------------
GUIDE = "manual/User_Guide_Control_One.pdf"
P.source("G1", GUIDE, page=1, title="User guide p.1: top view drawing (vector, to scale)", tag="drw", tol=0.3)
P.source("G2", GUIDE, page=2, title="User guide p.2: set-up diagrams")
P.source(
    "G3",
    GUIDE,
    page=3,
    title="User guide p.3: top and rear view drawings (vector, to scale) with the name and use of every control",
    tag="drw",
    tol=0.3,
)
P.source("G4", GUIDE, page=4, title="User guide p.4: connecting")
for key, file, title in (
    ("TOP", "thomann_16897376.jpg", "Shop photo, straight down on the lit unit, 4692 px"),
    ("FRONT", "thomann_16896618.jpg", "Shop photo, from the front and above, lit"),
    ("REARHIGH", "thomann_16896656.jpg", "Shop photo, from the rear and above, lit"),
    ("LEFT", "thomann_16896661.jpg", "Shop photo, from the front left, lit"),
    ("RIGHT", "thomann_16896666.jpg", "Shop photo, from the front right, lit"),
    ("REAR", "thomann_16897366.jpg", "Shop photo, straight on the rear wall"),
    ("OFF", "thomann_16897371.jpg", "Shop photo, unit switched off with its USB cable"),
    ("BOTTOM", "thomann_16897381.jpg", "Shop photo, the whole underside straight on, 4672 px"),
    ("STRIP", "thomann_16897382.jpg", "Shop close-up, touch strip and its ten lights"),
    ("KNOBL", "thomann_16897391.jpg", "Shop close-up, knobs and display from the left"),
    ("PADS", "thomann_16897396.jpg", "Shop close-up, lit pads"),
    ("KNOBR", "thomann_16897401.jpg", "Shop close-up, knobs, switch and display from the right rear"),
    ("RTOP", "co_Control-One-Overhead-White-BKD-scaled-e1637676024724.jpg", "Maker render, straight down"),
    ("RFRONT", "soundswitch_Control_One_Front.png", "Maker render, front wall straight on, 3360 px"),
    ("RLEFT", "soundswitch_Control_One_Left.png", "Maker render, left wall straight on, 3360 px"),
    ("RRIGHT", "soundswitch_Control_One_Right.png", "Maker render, right wall straight on, 3360 px"),
    ("RREAR", "soundswitch_Control_One_Rear.png", "Maker render, rear wall straight on, 3360 px"),
    ("RQL", "soundswitch_Control_One_3-4_Left.png", "Maker render, three-quarter view from the left"),
    ("RQR", "soundswitch_Control_One_3-4_Right.png", "Maker render, three-quarter view from the right"),
    ("PRESS", "djtechtools_Control-One-Lifestyle-1-scaled.jpg", "Press photo, unit beside a mixer"),
    ("HANDS", "co_Control-One-Lifestyle-4-Hands.jpg", "Press photo, hands on the unit, 8688 px"),
    ("STUDIO", "soundswitch_SOU_0001_-_Studio_Selects-1167131.jpg", "Maker studio photo, sockets close"),
    ("USED", "marktplaats_297ba53e-19ad-4d92-a01b-95e3cbb81944.jpg", "Used unit, rear wall and underside"),
    ("USEDTOP", "marktplaats_49909f2a-a0b5-4b0d-b824-19d2b208f1f0.jpg", "Used unit switched off, in its box"),
    ("BOX", "marktplaats_d3ad395e-5ca3-41b5-8ad4-a31396c2ffba.jpg", "Used unit, the carton"),
    (
        "INBOX",
        "bonedo_csm_01_SoundSwitch_Control_One_Lighting_DMX_Controller_Test_Review_2ef07d51ac.jp.jpg",
        "Review photo, what is in the box",
    ),
    (
        "MENU",
        "bonedo_csm_08_SoundSwitch_Control_One_Lighting_DMX_Controller_Test_Review_5ab48535a2.jp.jpg",
        "Review photo, menu on the display",
    ),
    (
        "BONREAR",
        "bonedo_csm_03_SoundSwitch_Control_One_Lighting_DMX_Controller_Test_Review_3afd5d4273.jp.jpg",
        "Review photo, rear wall",
    ),
    ("DECKSAVER", "co_dsle-pc-controlone_3qtr.jpg", "Dust cover made for this unit"),
):
    P.source(key, file, title=title)
P.source("WEB", "page/soundswitch_controlone.html", title="Maker product page", kind="page")
P.source(
    "NEUF",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/diagram/201740_zeichnung.pdf#page=1",
    title="Neutrik NC3FAV drawing: female XLR for circuit boards (same class of socket)",
    kind="page",
)
P.source(
    "NEUM",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf#page=19",
    title="Neutrik connector guide: male XLR for circuit boards (same class of socket)",
    kind="page",
)
P.source(
    "USBSTD",
    url="https://raw.githubusercontent.com/seuscq/books/master/usb_20.pdf#page=124",
    title="USB 2.0 specification, figure of the type B receptacle",
    kind="page",
)

T, B = P.drawing("work/top.json", "G1"), P.drawing("work/rear.json", "G3")  # top view, back wall
ALL = "TOP+FRONT+REARHIGH+LEFT+RIGHT+OFF+KNOBL"

# ---- where a piece is on a picture (crop of every reference) -----------------------------------------------------------------
WW, DD, HH = 166.5, 269.0, 41.7
CAMS = {
    k: json.load(open(f"{RAW}/work/cam-{f}.json"))
    for k, f in dict(
        TOP="top",
        FRONT="front",
        REARHIGH="rearhigh",
        LEFT="left",
        RIGHT="right",
        REAR="rear",
        OFF="off",
        BOTTOM="bottom",
        STRIP="strip",
        KNOBL="knobsleft",
        PADS="pads",
        KNOBR="knobsright",
        RTOP="design",
        RFRONT="designfront",
        RLEFT="designleft",
        RRIGHT="designright",
        RREAR="designrear",
        RQL="quarterleft",
        RQR="quarterright",
        PRESS="press",
        HANDS="hands",
    ).items()
}


def crop(key, x0, y0, x1, y1, z0, z1, pad=2.0):
    """the piece's box on that picture in px; None when it is not on it"""
    c, U, V = CAMS[key], [], []
    for x in (x0 - pad, x1 + pad):
        for y in (y0 - pad, y1 + pad):
            for z in (z0, z1):
                q = [a - b for a, b in zip((x - WW / 2, DD / 2 - y, z), c["camera_position_mm"])]
                a, b, d = (sum(r[i] * q[i] for i in range(3)) for r in c["rotation"])
                a, b = a / d, b / d
                s = 1 + (c.get("k1") or 0) * (a * a + b * b)
                U.append(c["focal_px"] * a * s + c["centre_px"][0])
                V.append(c["focal_px"] * b * s + c["centre_px"][1])
    w, h = c["frame"]
    box = [max(0, min(U)), max(0, min(V)), min(w, max(U)), min(h, max(V))]
    seen = max(0, box[2] - box[0]) * max(0, box[3] - box[1])
    return [round(v) for v in box] if seen > 0.35 * (max(U) - min(U)) * (max(V) - min(V)) else None


def refs(rect, z, rows, pad=2.0, rear=None):
    """rows of (source, what it shows) with the crop of that place; rect in plan, z = (lowest, highest); rear = [x0, z0, x1, z1] on the rear drawing"""
    out = []
    for key, shows in rows:
        box = None
        if key in CAMS:
            box = crop(key, *[float(v) for v in rect], float(z[0]), float(z[1]), pad)
        elif key == "G1":
            box = [
                111.032 + (float(rect[0]) - pad + 0.25) / 0.798787,
                129.331 + (float(rect[1]) - pad + 0.2) / 0.798787,
                111.032 + (float(rect[2]) + pad + 0.25) / 0.798787,
                129.331 + (float(rect[3]) + pad + 0.2) / 0.798787,
            ]
        elif key == "G3" and rear:
            box = [
                319.138 + (166.75 - float(rear[2]) - pad) / 0.8463667,
                130.575 - (float(rear[3]) + pad) / 0.8463667,
                319.138 + (166.75 - float(rear[0]) + pad) / 0.8463667,
                130.575 - (float(rear[1]) - pad) / 0.8463667,
            ]
        out.append((key, shows, box) if box else (key, shows))
    return out


# ---- body ------------------------------------------------------------------------------------------------------------------
W = photo(166.5, ALL, "foot of the walls, mean of seven solved pictures; the drawing has 167.0", 0.5)
D = photo(269.0, ALL, "foot of the walls, mean of seven solved pictures; the drawing has 270.0", 0.5)
H = drw(41.7, "G3", "case.foot: top face above the desk", 0.3)
FOOT = drw(3.7, "G3", "case.foot: lower edge of the walls above the desk", 0.3)
KNOB_H = photo(13.7, "FRONT+REARHIGH+LEFT+RIGHT", "three knobs: 13.88, 13.63 and 13.72; the drawing has 13.5", 0.3)
KEY_H = drw(2.05, "G3", "key_top 2.01 on the drawing, 1.85 to 2.25 on single keys of the unit", 0.2)
INK, DIM, CASE, KEY = "#f4f6f7", "#6f7e8b", "#1d1f21", "#191b1d"
P.identity = dict(
    brand="SoundSwitch",
    model="Control One",
    maker="inMusic",
    category="lighting controller",
    decks=0,
    mixer_channels=0,
    year_released=photo(2021, "RTOP", "the maker picture carries the time stamp 23 November 2021 in its file name", 1),
    status="on sale on the maker page (seen 24 December 2026)",
    naming='Show as "in the style of a USB and DMX lighting controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(2.0, "G1", "case.foot corner", 0.3),
    published=dict(),
    measured=dict(
        drawn_width_mm=drw(167.0, "G1", "case.foot"),
        drawn_depth_mm=drw(270.0, "G1", "case.foot"),
        overall_height_mm=H + KNOB_H,
        flat_top_field_w_mm=photo(161.2, ALL, "inside the rounded top edge", 0.4),
        flat_top_field_d_mm=photo(264.1, ALL, "inside the rounded top edge", 0.4),
        wall_lean_left_right_mm=drw(0.635, "G3", "each side wall moves in from z 3.7 to z 39.7", 0.1),
        wall_lean_front_mm=drw(0.65, "G1", "case.foot to case.wall_top", 0.15),
        wall_lean_rear_mm=drw(0.2, "G1", "case.foot to case.wall_top", 0.15),
        top_edge_r_mm=drw(2.0, "G3", "case.wall_top", 0.3),
        top_face_level="yes: the printed words come out between z 41.69 and 41.71 from the rear to the front",
    ),
    feet=dict(
        count=4,
        dia_mm=13.0,
        sole_dia_mm=9.8,
        centres_mm=[[27.3, 21.8], [139.4, 21.5], [26.9, 247.0], [139.5, 246.8]],
        note="round stepped rubber feet, glossy black, each in a round recess of 18.35 mm; read off the straight photo of the underside",
    ),
    engine=dict(
        body_color=CASE,
        face_color=CASE,
        top_color=CASE,
        legend_color=INK,
        legend_dim_color=DIM,
        top_roughness=0.55,
        top_metalness=0.0,
    ),
    seams=[dict(where="underside", what="joint between the shell and the base plate, 1.3 mm inside the outer edge all round")],
)
P.materials = [
    dict(
        part="case shell with the top face",
        material="ABS (est)",
        finish="fine matt, soft-touch look, no brushed or printed ground",
        color=CASE,
        src="TOP",
    ),
    dict(part="base plate", material="ABS (est)", finish="fine matt grain", color="#1c1d1f", src="BOTTOM"),
    dict(
        part="keys and pads",
        material="silicone rubber or soft-coated plastic (est) with translucent windows",
        finish="matt, softly rounded edges",
        color=KEY,
        src="PADS",
    ),
    dict(
        part="knobs",
        material="plastic with a rubber-like coat (est)",
        finish="satin black, 45 fine ribs, sandy flat top",
        color="#141517",
        src="KNOBL",
    ),
]
P.specs = dict(
    interface="USB lighting controller and two-universe DMX interface",
    dmx="2 inputs and 2 outputs on 3-pole XLR, 1024 channels (WEB)",
    usb="2 USB type B ports with an input switch on top (G3)",
    power="no power inlet, switch or lock slot on any wall (REAR); runs from USB",
    keys="60 oblong keys and pads, 1 round key",
    pads="32, lit in colour",
    works_with="SoundSwitch software; Engine DJ, Serato DJ Pro, VirtualDJ and rekordbox (WEB)",
    display="0.96 inch white OLED, 128 x 64 dots",
    case="plastic; no size and no weight given by the maker",
)
P.io = [
    dict(panel="rear", what="DMX OUT, universe 1 and 2, 3-pole female XLR", count=2),
    dict(panel="rear", what="DMX IN, universe 1 and 2, 3-pole male XLR", count=2),
    dict(panel="rear", what="USB type B, numbered 1 and 2", count=2),
]
P.check("case width: seven photos against the drawing", 166.5, 167.0, "G1", 1.0)
P.check("case depth: seven photos against the drawing", 269.0, 270.0, "G1", 1.0)
P.check("width of the lit field of the display, against the data sheet of a 0.96 inch OLED", 21.83, 21.74, "TOP", 1.0)
P.check(
    "distance of the two screws of an XLR socket, across, against the cut-out Neutrik prints for this class",
    B["xlr_2_in.screw_a"].x - B["xlr_2_in.screw_b"].x,
    19.8,
    "NEUM",
    1.0,
)
P.check("collar of the XLR sockets against the Neutrik drawing", B["xlr_2_in.collar"].w, 22.0, "NEUM", 1.0)
P.check("metal shell of the USB sockets on the photo, against the USB specification", 11.99, 12.0, "REAR", 2.0)

# ---- case --------------------------------------------------------------------------------------------------------------------
ZF, CX, CY = 3.7, 83.25, 134.5
half = lambda z: 83.25 - 0.635 * z / 36  # half the width at that height above the foot of the walls
rrect = lambda w, d, r, n=5: [
    [x * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / n)), y * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / n))]
    for x, y, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
    for i in range(n + 1)
]
rnd = lambda L, n=3: [[round(float(v), n) for v in q] for q in L]
XLR = dict(dmx_2_in="xlr_2_in", dmx_2_out="xlr_2_out", dmx_1_in="xlr_1_in", dmx_1_out="xlr_1_out")
hole = lambda k: B[k + ".hole"]
walls = [
    dict(
        pts=rnd([[-half(-6), -6], [half(-6), -6], [half(38), 38], [-half(38), 38]]),
        d=300,
        within=dict(side=[[-134.533, -6], [134.608, -6], [133.814, 38], [-134.289, 38]], w=200),
        round=2.0,
    ),
    dict(box=[200, 300, 6.2], at=[0, 0, -6.2], cut=True),
    dict(box=[164.2, 266.8, 3.1], r=1.6, at=[0.05, 0.18, -0.1], cut=True),
    dict(box=[161.3, 263.8, 35.7], r=1.0, at=[0, 0, -0.05], cut=True),
    dict(box=[161.2, 264.1, 6], r=2.0, at=[0, -0.24, 35.6], cut=True),
]
walls += [
    dict(cyl=[22.4, 9], at=[round(float(hole(k).x) - CX, 3), -130, round(float(hole(k).z) - ZF, 3)], axis=[0, -1, 0], cut=True)
    for k in XLR.values()
]
walls += [
    dict(
        pts=rnd(rrect(12.594, 11.288, 0.49)),
        d=9,
        at=[round(float(B[f"usb_{n}.shell"].x) - CX, 3), -134.5, round(float(B[f"usb_{n}.shell"].z) - ZF, 3)],
        cut=True,
    )
    for n in (1, 2)
]
WALL = est(2.6, "the rim is 1.3 wide beside the base plate; as thick again above its ledge", 0.8)
P.part(
    "case_shell",
    "Case shell: four walls and the rounded top edge",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        corner_r=drw(2.0, "G1", "case.foot corner"),
        top_edge_r=drw(2.0, "G3", "case.wall_top"),
        lean_side_walls=drw(0.635, "G3", "case.foot to case.wall_top over 36 mm", 0.1),
        lean_front=drw(0.65, "G1", "case.foot to case.wall_top", 0.15),
        lean_rear=drw(0.2, "G1", "case.foot to case.wall_top", 0.15),
        rim_below_w=photo(1.3, "BOTTOM", "from the outer edge to the joint of the base plate", 0.3),
        wall_thickness=WALL,
        xlr_hole_dia=B["xlr_2_in.hole"].w,
        usb_hole_w=B["usb_1.shell"].w,
        usb_hole_h=B["usb_1.shell"].h,
        usb_hole_corner_r=drw(0.49, "G3", "usb_1.shell corner", 0.2),
    ),
    profile=dict(
        what="four walls that lean in by 1 degree, all outer edges round, open above for the top face and below for the base plate",
        base="foot of the walls, 3.7 mm above the desk",
        c="drw",
        src="G3",
        tol=0.3,
        solids=walls,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=CASE,
    finish="fine matt, soft-touch look; dust and finger marks show",
    detail=[
        "Plain box: four flat walls, no vents, no grip, no trim, no visible screw from above or from the sides.",
        "Every wall leans in a little toward the top: 0.635 mm at the left and right, 0.65 at the front, 0.2 at the rear, over 36 mm. Then a round edge of 2 mm leads to the flat top.",
        "On the unit the top face is one piece with these walls: there is no joint. The top is a piece of its own here only because openings and print are cut into it.",
        "Rear wall: four round holes of 22.4 mm for the XLR sockets and two holes of 12.6 x 11.3 mm for USB. Front, left and right wall carry only print.",
        "From below the walls show as a rim 1.3 mm wide round the base plate.",
    ],
    refs=refs(
        (0, 0, 166.5, 269),
        (3.7, 41.7),
        [
            ("G1", "outline from above with three lines: foot, end of the wall, start of the flat top"),
            ("G3", "outline from the rear"),
            ("RFRONT", "front wall straight on"),
            ("RLEFT", "left wall straight on"),
            ("RQR", "walls and round edge"),
            ("LEFT", "real unit, front and left wall"),
            ("REARHIGH", "real unit, rear wall and edge"),
            ("BOTTOM", "rim round the base plate"),
        ],
        rear=(0, 0, 166.5, 41.7),
    ),
    build=[
        "Extrude the front outline (a trapezoid 166.5 wide below, 165.23 wide 36 mm higher) and cut it with the side outline (269.0 below; the front moves in 0.65, the rear 0.2).",
        "Round the four upright corners and the top edge with 2.0 mm.",
        "Hollow it out, wall 2.6 mm (estimate), and leave a ledge for the base plate 2.5 mm above the foot.",
        "Cut four holes of 22.4 mm and two of 12.594 x 11.288 mm with 0.5 mm corners into the rear wall.",
        "Join it with top_cover without a visible seam.",
    ],
    unknown=["Wall thickness and everything inside: no inside picture was found."],
)
P.place("case_shell", "case_shell", W / 2, D / 2, FOOT, note="z = foot of the walls")

P.part(
    "top_cover",
    "Top face (cover) with all openings",
    "plate",
    dict(
        w=photo(161.2, ALL, "flat field inside the round edge", 0.4),
        d=photo(264.1, ALL, "flat field inside the round edge", 0.4),
        h=est(2.4, "usual wall thickness of such a moulding; the LED windows sit 0.4 and the strip 1.8 mm deep in it", 0.6),
    ),
    dims=dict(opening_count=photo(77, "TOP", "61 keys, 10 lights, 3 knobs, display, switch, strip", 0)),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=CASE,
    finish="fine matt like the walls; white print; one flush translucent sign lit from behind",
    detail=[
        "Flat and level; one moulding with the walls (see case_shell).",
        "Openings are 0.25 mm wider than the keys all round on the drawing. On the unit the 60 oblong openings are on average 0.17 mm wider and 0.29 mm deeper than drawn (holes read on six photos), so the gap looks 0.3 to 0.4 mm wide.",
        "The sides of the openings are square and sharp; the keys come up through them.",
        "All words are one flat white print. The sign between the PAN and TILT knobs is different: a white translucent inlay, flush, that glows when the unit runs. It is a maker sign: leave the zone blank.",
    ],
    refs=refs(
        (2.6, 2.2, 163.9, 266.3),
        (41.7, 41.7),
        [
            ("G1", "all openings and print"),
            ("TOP", "real unit, straight down"),
            ("OFF", "real unit, switched off"),
            ("RTOP", "maker render"),
        ],
    ),
    build=[
        "Plate 161.2 x 264.1 mm at the level of the top of the walls; merge it with the shell.",
        "Cut every opening of assembly.json (each instance carries its opening).",
        "Put the print on it from top_panel.panels_and_prints.",
    ],
    unknown=["Thickness of the moulding."],
)
P.place(
    "top_cover",
    "top_cover",
    photo(83.25, ALL, "middle of the flat field", 0.3),
    photo(134.26, ALL, "middle of the flat field", 0.3),
    H - P.parts["top_cover"]["size"]["h"],
    parent="case_shell",
)

# underside
WELLS = [(8.18, 23.92), (158.62, 23.42), (7.70, 143.37), (158.77, 143.25), (8.00, 245.36), (158.55, 245.66)]
FEET = [(27.34, 21.77), (139.43, 21.45), (26.91, 246.96), (139.49, 246.84)]
RECESS = [(26.97, 22.14), (139.62, 21.82), (26.80, 247.41), (139.55, 247.58)]
BX, BY = 83.30, 134.68


def plateau():
    """the raised field of the underside, with a round notch round every screw hole"""
    x0, x1, y0, y1, r, rn, rf = 83.26 - 76.235, 83.26 + 76.235, 134.89 - 127.555, 134.89 + 127.555, 2.0, 4.45, 1.0
    L = []
    arc = lambda cx, cy, rr, a, b, n: [
        (cx + rr * math.cos(a + (b - a) * i / n), cy + rr * math.sin(a + (b - a) * i / n)) for i in range(n + 1)
    ]

    def side(edge, inward, wells, down):
        out = []
        for cx, cy in sorted(wells, key=lambda q: q[1], reverse=not down):
            fx, dy = edge + inward * rf, math.sqrt((rn + rf) ** 2 - (cx - (edge + inward * rf)) ** 2)
            s = -1 if down else 1  # first the end we reach first
            for sign, order in ((s, 1), (-s, -1)):
                fy = cy + sign * dy
                a0, a1 = math.atan2(0, -inward), math.atan2(cy - fy, cx - fx)  # from the straight edge to the notch
                while a1 - a0 > math.pi:
                    a1 -= 2 * math.pi
                while a1 - a0 < -math.pi:
                    a1 += 2 * math.pi
                q = arc(fx, fy, rf, a0, a1, 4)
                out.append(q if order == 1 else q[::-1])
            p, q = out[-2][-1], out[-1][0]
            a0, a1 = math.atan2(p[1] - cy, p[0] - cx), math.atan2(q[1] - cy, q[0] - cx)
            mid = 0 if inward > 0 else math.pi  # the notch runs round the inner side of the hole
            while a0 - mid > math.pi:
                a0 -= 2 * math.pi
            while a0 - mid < -math.pi:
                a0 += 2 * math.pi
            while a1 - mid > math.pi:
                a1 -= 2 * math.pi
            while a1 - mid < -math.pi:
                a1 += 2 * math.pi
            out.insert(-1, arc(cx, cy, rn, a0, a1, 14)[1:-1])
        return [p for q in out for p in q]

    L += arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi, 5) + arc(x1 - r, y0 + r, r, -0.5 * math.pi, 0, 5)
    L += side(x1, -1, [q for q in WELLS if q[0] > 80], True)
    L += arc(x1 - r, y1 - r, r, 0, 0.5 * math.pi, 5) + arc(x0 + r, y1 - r, r, 0.5 * math.pi, math.pi, 5)
    L += side(x0, 1, [q for q in WELLS if q[0] < 80], False)
    return rnd([(x - BX, y - BY) for x, y in L])


WELL_D, REC = est(
    9.5,
    "the photo shows black holes without a screw head: deep; as far as a boss of a 38 mm high case would reach is not known",
    5,
), est(2.4, "the foot is 3.6 high and 1.2 of it stands out; rubber feet of this size are about as deep in", 0.6)
base = [dict(box=[163.9, 266.5, 2.5], r=1.5, at=[0, 0, 2.5]), dict(xy=plateau(), h=2.5, at=[0, 0, 0])]
base += [dict(cyl=[9.6, 9.2], at=[round(x - BX, 2), round(y - BY, 2), 4.9]) for x, y in WELLS]
base += [dict(cyl=[6.66, 13], at=[round(x - BX, 2), round(y - BY, 2), -1.0], cut=True) for x, y in WELLS]
base += [dict(cyl=[18.35, 3.4], at=[round(x - BX, 2), round(y - BY, 2), -1.0], cut=True) for x, y in RECESS]
P.part(
    "base_plate",
    "Base plate with a raised field",
    "panel",
    dict(
        w=photo(163.9, "BOTTOM", "joint line, left to right", 0.3),
        d=photo(266.5, "BOTTOM", "joint line, rear to front", 0.3),
        h=est(5.0, "2.5 raised field (drawing) and 2.5 plate", 0.6),
    ),
    dims=dict(
        corner_r=photo(1.5, "BOTTOM", "corner of the joint line", 0.4),
        field_w=photo(152.47, "BOTTOM", "raised field", 0.3),
        field_d=photo(255.11, "BOTTOM", "raised field", 0.3),
        field_h=drw(2.5, "G3", "plate: from z 1.2 to the foot of the walls", 0.2),
        field_corner_r=photo(2.0, "BOTTOM", None, 0.4),
        notch_r=photo(4.45, "BOTTOM", "round notch at every screw hole", 0.2),
        notch_fillet_r=photo(1.0, "BOTTOM", "where the notch meets the straight edge", 0.4),
        screw_hole_dia=photo(6.66, "BOTTOM", "mean of six", 0.15),
        screw_hole_depth=WELL_D,
        foot_recess_dia=photo(18.35, "BOTTOM", "mean of four", 0.15),
        foot_recess_depth=REC,
    ),
    profile=dict(
        what="flat plate, let in flush with the foot of the walls; on it a raised field with six round notches in its long edges, six screw holes and four round recesses for the feet",
        base="face of the raised field, 1.2 mm above the desk",
        c="photo",
        src="BOTTOM",
        tol=0.3,
        solids=base,
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour="#1c1d1f",
    finish="fine matt grain, no gloss",
    detail=[
        "The field stands 2.5 mm proud of the rim. Its edge is upright and sharp.",
        "Six screw holes (three on each long side) sit half in the edge of the field: there the edge swings inward in a circle of 4.45 mm radius round the hole, with small round corners.",
        "The screws are so deep in that the photo shows only black holes.",
        "Four round recesses hold the feet. Between the two rear feet and the middle: rating label and serial sticker.",
        "No vents, no slots, no battery door, no threaded holes.",
    ],
    refs=refs(
        (1.3, 1.4, 165.3, 267.9),
        (1.2, 3.7),
        [
            ("BOTTOM", "the whole underside"),
            ("USED", "used unit, underside"),
            ("RFRONT", "the raised field seen under the front wall"),
            ("RLEFT", "the raised field seen under the left wall"),
            ("G3", "raised field under the rear wall"),
        ],
        rear=(6.7, 1.2, 159.8, 3.7),
    ),
    build=[
        "Plate 163.9 x 266.5 x 2.5 mm, corner radius 1.5, flush with the foot of the walls; leave a joint of 0.15 mm all round.",
        "Add the raised field from the outline in the profile, 2.5 mm high.",
        "Sink six holes of 6.66 mm and four recesses of 18.35 mm.",
    ],
    unknown=["Depth of the screw holes and of the foot recesses.", "Ribs and posts on the inner side."],
)
P.place(
    "base_plate",
    "base_plate",
    photo(BX, "BOTTOM", None, 0.3),
    photo(BY, "BOTTOM", None, 0.3),
    drw(1.2, "G3", "plate: lower edge", 0.2),
    parent="case_shell",
    note="z = face of the raised field",
)

P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        dia=photo(13.0, "BOTTOM", "base of the foot, mean of four", 0.15),
        h=est(3.6, "1.2 stands out below the base plate (drawing), the rest sits in the recess", 0.6),
    ),
    dims=dict(
        sole_dia=photo(9.76, "BOTTOM", "flat glossy sole; 9.31 on the drawing", 0.3),
        step_dia=drw(10.9, "G3", "foot_right", 0.2),
        stands_out=drw(1.2, "G3", "foot_right: below the raised field", 0.15),
        sole_edge_h=drw(0.32, "G3", "foot_right.flat", 0.1),
    ),
    profile=dict(
        what="turned: round button on a wider flange",
        base="desk",
        rz=[
            [0, 0],
            [4.66, 0],
            [4.9, 0.1],
            [5.45, 0.32],
            [5.45, 1.25],
            [5.6, 1.6],
            [6.3, 1.75],
            [6.5, 1.95],
            [6.5, 3.6],
            [0, 3.6],
        ],
        c="drw",
        src="G3",
        tol=0.3,
        note="the part above 1.2 mm is inside the recess: its step is read from the photo of the underside, the heights there are estimates",
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0d0e",
    finish="glossy black, mirrors the light; soft round step",
    detail=[
        "Stuck in by hand: each foot stands 0.3 to 0.7 mm off the middle of its recess.",
        "Seen from below: glossy sole of 9.8 mm, a round step, a flange of 13 mm, then the empty ring of the recess.",
    ],
    refs=refs(
        (20, 14, 34, 28),
        (0, 3.7),
        [
            ("BOTTOM", "four feet from below"),
            ("G3", "two feet from the rear"),
            ("RFRONT", "two feet from the front"),
            ("USED", "used unit from below"),
        ],
        rear=(20, 0, 34, 4),
    ),
    build=["Turn the outline; put it on the desk at z 0."],
    unknown=["Height of the flange inside the recess."],
)
for i, (x, y) in enumerate(FEET):
    P.place("foot", f"foot_{i + 1}", photo(x, "BOTTOM", None, 0.3), photo(y, "BOTTOM", None, 0.3), 0, parent="base_plate")

HEAD = [[0, 0], [2.62, 0], [2.75, 0.25], [2.75, 0.8], [2.45, 1.5], [1.8, 2.0], [0.9, 2.17], [0, 2.2]]
CROSS = [dict(box=[3.14, 0.85, 1.5], at=[0, 0, 1.0], cut=True), dict(box=[0.85, 3.14, 1.5], at=[0, 0, 1.0], cut=True)]
P.part(
    "case_screw",
    "Case screw, deep in the base plate",
    "screw",
    dict(
        dia=est(5.5, "must pass the 6.66 mm hole; same head as the visible screws of the rear wall", 0.8),
        h=est(2.2, "as the screws of the rear wall", 0.4),
    ),
    profile=dict(what="pan head with cross recess", c="est", tol=0.8, solids=[dict(rz=HEAD)] + CROSS),
    look=dict(type="screw"),
    material="steel, black (est)",
    colour="#101113",
    finish="black",
    detail=["Not visible on any picture: the holes are black."],
    refs=refs((4, 20, 12, 28), (1.2, 3.7), [("BOTTOM", "six black holes"), ("USED", "used unit: holes in the underside")]),
    build=["Pan head with a cross, at the end of the hole."],
    unknown=["Head shape, size and depth."],
)
for i, (x, y) in enumerate(WELLS):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        photo(x, "BOTTOM", None, 0.2),
        photo(y, "BOTTOM", None, 0.2),
        est(12.9, "end of the hole, 9.2 mm above the foot of the walls", 5),
        face="bottom",
        parent="base_plate",
    )

WORDS = [
    "maker name and sign (blank zone) x 83.3 to 107.3, y 68.3 to 75.0",
    "CONTROL ONE, capitals, x 57 to 77, y 73.0 to 75.2",
    "thin line 0.3 mm, x 56.7 to 107.9, y 75.9",
    "five lines of small capitals, 1.0 mm high, middle of the label, y 77.3 to 84.4: THIS DEVICE COMPLIES WITH PART 15 OF THE FCC RULES. OPERATION / IS SUBJECT TO THE FOLLOWING TWO CONDITIONS: (1)THIS DEVICE MAY / NOT CAUSE HARMFUL INTERFERENCE,AND (2) THIS DEVICE MUST / ACCEPT ANY INTERFERENCE RECEIVED, INCLUDING INTERFERENCE THAT / MAY CAUSE UNDESIRED OPERATION.",
    "CE sign x 98.8 to 107, y 87 to 93",
    "triangle with a tick (RCM sign) x 87 to 95.8, y 87 to 93.3",
    "crossed-out bin x 78.6 to 84, y 85.5 to 91.2, bar under it y 92.5 to 93.5",
    "CAN ICES-3 (B)/NMB-3(B), x 57.9 to 77, y 88.7 to 90.2",
    "MADE IN CHINA, x 61.4 to 73.6, y 91.3 to 92.5",
    "one line with the address of the importer in the EU, x 59.5 to 108.2, y 95.0 to 96.4 (use a made-up address)",
]
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=photo(53.9, "BOTTOM", None, 0.2), d=photo(31.0, "BOTTOM", None, 0.2), h=est(0.1, "film label", 0.05)),
    dims=dict(corner_r=photo(1.5, "BOTTOM", None, 0.3)),
    profile=dict(
        what="thin film with round corners", c="photo", src="BOTTOM", tol=0.2, solids=[dict(box=[53.9, 31.0, 0.1], r=1.5)]
    ),
    look=dict(type="label"),
    material="printed film (est)",
    colour="#2a2c2f",
    finish="satin dark grey, white print",
    printed=[
        "places are in plan (x, y of the case); seen from below left and right are swapped, the top of the words points to the rear"
    ]
    + WORDS,
    refs=refs((55.4, 67, 109.4, 98), (1.1, 1.2), [("BOTTOM", "label between the rear feet"), ("USED", "used unit, label")]),
    build=[
        "Thin film 53.9 x 31.0 x 0.1 mm on the raised field, turned 0.7 degrees.",
        "Print the words of the list; leave the maker sign blank.",
    ],
)
P.place(
    "rating_label",
    "rating_label",
    photo(82.40, "BOTTOM", None, 0.3),
    photo(82.50, "BOTTOM", None, 0.3),
    drw(1.2, "G3", "face of the raised field", 0.2),
    face="bottom",
    rot=0.7,
    parent="base_plate",
)
P.part(
    "serial_sticker",
    "Serial number sticker",
    "label",
    dict(w=photo(40.3, "BOTTOM", None, 0.2), d=photo(10.2, "BOTTOM", None, 0.2), h=est(0.1, "paper or film sticker", 0.05)),
    dims=dict(corner_r=photo(1.0, "BOTTOM", None, 0.3)),
    profile=dict(what="thin sticker", c="photo", src="BOTTOM", tol=0.2, solids=[dict(box=[40.3, 10.2, 0.1], r=1.0)]),
    look=dict(type="label"),
    material="paper or film (est)",
    colour="#e9eaea",
    finish="matt white, black print",
    printed=["one bar code over the whole width with one line of figures and letters under it: use a made-up number"],
    refs=refs(
        (63, 102.6, 103.3, 112.8), (1.1, 1.2), [("BOTTOM", "white sticker in front of the label"), ("USED", "used unit, sticker")]
    ),
    build=["Thin sticker in front of the rating label."],
)
P.place(
    "serial_sticker",
    "serial_sticker",
    photo(83.11, "BOTTOM", None, 0.3),
    photo(107.71, "BOTTOM", None, 0.3),
    drw(1.2, "G3", "face of the raised field", 0.2),
    face="bottom",
    parent="base_plate",
)

# ---- display -------------------------------------------------------------------------------------------------------------------
LENS, OPEN = T["display.lens"], T["display.opening"]
P.part(
    "display_lens",
    "Display window",
    "display",
    dict(
        w=photo(32.47, "TOP+FRONT+REARHIGH+OFF+KNOBL", "outline on five photos; 32.49 on the drawing", 0.2),
        d=photo(23.85, "TOP+FRONT+REARHIGH+OFF+KNOBL", "outline on five photos; 24.02 on the drawing", 0.2),
    ),
    dims=dict(
        corner_r=drw(1.76, "G1", "display.lens", 0.2),
        thickness=photo(0.75, "FRONT+REARHIGH", "the print on its back looks 0.46 mm deep; times 1.5 for acrylic", 0.25),
        clear_w=photo(23.72, "TOP+FRONT+REARHIGH+OFF+KNOBL", "clear field in the black print", 0.2),
        clear_d=photo(12.65, "TOP+FRONT+REARHIGH+OFF+KNOBL", "clear field in the black print", 0.2),
        above_face=photo(0.05, "FRONT+REARHIGH", "flush: 0 to 0.1 above the top face", 0.1),
        opening_w=OPEN.w,
        opening_d=OPEN.h,
        opening_corner_r=drw(1.88, "G1", "display.opening", 0.2),
    ),
    profile=dict(
        what="flat clear plate, black print on its back with a clear field in the middle",
        base="top face",
        c="photo",
        src="FRONT",
        tol=0.2,
        solids=[
            dict(
                xy=rnd(rrect(32.47, 23.85, 1.76)),
                holes=[[[-11.96, -6.345], [11.76, -6.345], [11.76, 6.305], [-11.96, 6.305]]],
                h=0.75,
                at=[0, 0, -0.7],
            ),
            dict(box=[23.72, 12.65, 0.74], at=[-0.1, -0.02, -0.695], colour="#0a0b0d", alpha=0.12),
        ],
    ),
    look=dict(type="display", style="oled", screen_w=21.74, screen_d=11.18),
    material="clear acrylic (est), printed black on the back",
    colour="#050607",
    finish="high gloss, mirrors the room; the case round it is matt",
    light=None,
    detail=[
        "The plate lies flush in its opening; a gap of about 0.2 mm runs round it.",
        "Black border: 4.3 mm left and right, 5.6 mm at the rear and at the front.",
        "Through the clear field one sees the dark glass of the OLED about 3 mm down, so from a slanting view the border covers a part of the picture.",
        "The drawing shows two small notches of 4.1 x 0.18 mm in the front edge (x 74.9 to 79.1 and 87.5 to 91.6): gate marks of the plate, not seen on the photos.",
    ],
    refs=refs(
        (67, 10.2, 99.5, 34.3),
        (41.0, 41.8),
        [
            ("G1", "opening, plate and clear field"),
            ("KNOBR", "gloss and depth, from the right rear"),
            ("KNOBL", "from the left"),
            ("TOP", "straight down, lit"),
            ("OFF", "switched off"),
            ("MENU", "menu on the display"),
        ],
    ),
    build=[
        "Rounded plate 32.47 x 23.85 x 0.75 mm, its face level with the top.",
        "Black film on its back with a clear field of 23.72 x 12.65 mm.",
        "Keep it clear and glossy: the display lies 3 mm deeper.",
    ],
)
P.put(
    "display_lens",
    "display",
    (LENS.x, LENS.y),
    "Menu",
    "OLED menu display",
    manual_ref="OLED Menu Display",
    pixels=[128, 64],
    z_base=H,
    shows="CONTROL in white dots above a white bar with ONE in dark dots, when the unit starts",
)

# the dots that the photos show: 8 x 22 dots a letter, strokes two dots wide, 12 dots from letter to letter
up = lambda **k: [r for n, row in k.items() for r in [row] * int(n.split("_")[1])]
LETTER = dict(
    C=["..####..", ".######.", "###..###", "##....##", "##.....#"]
    + ["##......"] * 12
    + ["##.....#", "##....##", "###..###", ".######.", "..####.."],
    O=["..####..", ".######.", "###..###"] + ["##....##"] * 16 + ["###..###", ".######.", "..####.."],
    N=["##....##"] * 4
    + ["###...##"] * 2
    + ["####..##"] * 2
    + ["##.##.##"] * 2
    + ["##..####"] * 2
    + ["##...###"] * 2
    + ["##....##"] * 8,
    T=["##########"] * 2 + ["....##...."] * 20,
    R=["######..", "#######.", "##...###"]
    + ["##....##"] * 6
    + [
        "##...###",
        "#######.",
        "######..",
        "####....",
        "####....",
        "##.##...",
        "##.###..",
        "##..##..",
        "##..###.",
        "##...##.",
        "##...###",
        "##....##",
        "##....##",
    ],
    L=["##......"] * 20 + ["########"] * 2,
    E=["########"] * 2 + ["##......"] * 8 + ["######.."] * 2 + ["##......"] * 8 + ["########"] * 2,
)
PX_, PY_ = 21.83 / 128, 0.1745


def loops(rows):
    """the outlines of the lit dots as closed lines along the edges of the dots, outer lines first"""
    on = {(c, r) for r, row in enumerate(rows) for c, v in enumerate(row) if v == "#"}
    step = {}
    for c, r in on:
        for near, a, b in (
            ((c, r - 1), (c, r), (c + 1, r)),
            ((c + 1, r), (c + 1, r), (c + 1, r + 1)),
            ((c, r + 1), (c + 1, r + 1), (c, r + 1)),
            ((c - 1, r), (c, r + 1), (c, r)),
        ):
            if near not in on:
                step.setdefault(a, []).append(b)
    out = []
    while step:
        start = min(step)
        line, at, way = [start], start, None
        while True:
            ways = step[at]
            turn = lambda b: 0 if way is None else (way[0] * (b[1] - at[1]) - way[1] * (b[0] - at[0]))
            nxt = max(ways, key=turn)
            ways.remove(nxt)
            if not ways:
                del step[at]
            way, at = (nxt[0] - at[0], nxt[1] - at[1]), nxt
            if at == start:
                break
            line.append(at)
        line = [
            p
            for i, p in enumerate(line)
            if (line[i - 1][0] - p[0]) * (line[(i + 1) % len(line)][1] - p[1])
            != (line[i - 1][1] - p[1]) * (line[(i + 1) % len(line)][0] - p[0])
        ]
        out.append((sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(line, line[1:] + line[:1])) / 2, line))
    return [q for a, q in out if a > 0], [q for a, q in out if a < 0]


place = lambda line, col, row: [[round((c + col - 64) * PX_, 3), round((r + row - 32) * PY_, 3)] for c, r in line]
WHITE, dots_, dark, islands = dict(colour="#eef4ff", glow=1.6), [], [], []
for ch, col in zip("CONTROL", (2, 14, 26, 38, 50, 62, 74)):
    outer, inner = loops(LETTER[ch])
    dots_ += [dict(xy=place(q, col, 5), holes=[place(h, col, 5) for h in inner], h=0.03, at=[0, 0, 1.3], **WHITE) for q in outer]
for ch, col in zip("ONE", (94, 106, 118)):
    outer, inner = loops(LETTER[ch])
    dark += [place(q, col, 36) for q in outer]
    islands += [place(q, col, 36) for q in inner]
bar = [[-64 * PX_, 0], [64 * PX_, 0], [64 * PX_, 32 * PY_], [-64 * PX_, 32 * PY_]]
dots_ += [dict(xy=rnd(bar), holes=dark, h=0.03, at=[0, 0, 1.3], **WHITE)] + [
    dict(xy=q, h=0.03, at=[0, 0, 1.3], **WHITE) for q in islands
]
P.part(
    "oled",
    "OLED display, 0.96 inch",
    "display",
    dict(
        w=tp(24.7, "std:oled_0_96_128x64", "glass of the usual 0.96 inch module", 0.3),
        d=tp(16.6, "std:oled_0_96_128x64", "glass of the usual 0.96 inch module", 0.3),
        h=tp(1.3, "std:oled_0_96_128x64", "glass of the usual 0.96 inch module", 0.3),
    ),
    dims=dict(
        lit_w=photo(21.83, "FRONT+REARHIGH+LEFT+RIGHT+TOP", "white bar, five photos; 21.74 in the data sheet", 0.1),
        lit_d=photo(11.17, "FRONT+REARHIGH+LEFT+RIGHT+TOP", "twice the white bar", 0.15),
        dots_across=tp(128, "std:oled_0_96_128x64", None, 0),
        dots_down=tp(64, "std:oled_0_96_128x64", None, 0),
        dot_pitch_x=photo(0.1705, "FRONT+REARHIGH+LEFT+RIGHT+TOP", "lit width by 128", 0.002),
        dot_pitch_y=photo(0.1745, "REARHIGH+TOP", "white bar by 32", 0.003),
        looks_below_face=photo(2.9, "FRONT+REARHIGH", "the white bar moves 3.83 mm between the two views", 0.2),
        letter_w_dots=photo(8, "FRONT+REARHIGH", "T is 10 wide", 0),
        letter_h_dots=photo(22, "FRONT+REARHIGH", None, 1),
        letter_pitch_dots=photo(12, "FRONT+REARHIGH", None, 0),
    ),
    profile=dict(
        what="dark glass with the lit dots of the start picture on it: CONTROL above, a white bar below with ONE left dark",
        base="back of the glass",
        c="photo",
        src="REARHIGH",
        tol=0.2,
        solids=[dict(box=[24.7, 16.6, 1.3])] + dots_,
    ),
    look=dict(type="display", style="oled"),
    material="glass, white OLED",
    colour="#101318",
    finish="glossy dark glass; unlit dots are a very dark grey",
    light=dict(colour="#eef4ff", where="the dots only; everything else stays dark"),
    detail=[
        "Start picture, in dots from the upper left: CONTROL starts at column 2, row 5; the bar fills rows 32 to 63 over the full width; ONE starts at column 94, row 36, dark on white.",
        "Letters: 8 dots wide, 22 high, strokes 2 dots, 12 dots from one letter to the next; T is 10 wide.",
        "The menu (review photo) uses white text lines on dark and an inverted line for the chosen entry.",
        "If the window is modelled as real acrylic with refraction, put the dots at 3.15 mm below the top face; without refraction at 2.9 mm.",
    ],
    refs=refs(
        (72.2, 16.7, 94.1, 27.9),
        (38.8, 38.8),
        [
            ("REARHIGH", "start picture, sharpest"),
            ("FRONT", "start picture"),
            ("TOP", "start picture straight down"),
            ("MENU", "menu"),
        ],
    ),
    build=[
        "Dark glass 24.7 x 16.6 x 1.3 mm.",
        "Put the dot pattern on it as an emissive layer 21.83 x 11.17 mm (outlines are in the profile).",
    ],
    unknown=["Size of the glass and where the lit field sits on it: the window hides its edge."],
)
P.place(
    "oled",
    "oled",
    photo(83.17, "FRONT+REARHIGH+LEFT+RIGHT+TOP", "middle of the white bar", 0.15),
    photo(22.30, "FRONT+REARHIGH+LEFT+RIGHT+TOP", "upper edge of the white bar", 0.15),
    photo(37.5, "FRONT+REARHIGH", "lit dots 2.9 mm below the top face, glass 1.3 thick", 0.3),
    parent="top_cover",
)

# ---- knobs ---------------------------------------------------------------------------------------------------------------------
KNOB = [
    [0, -2.4],
    [6.36, -2.4],
    [6.36, -0.3],
    [6.18, -0.08],
    [5.845, 0.02],
    [5.59, 0.10],
    [5.36, 0.20],
    [5.205, 0.30],
    [5.08, 0.40],
    [4.905, 0.60],
    [4.79, 0.80],
    [4.705, 1.0],
    [4.655, 1.4],
    [4.635, 2.0],
    [4.62, 4.0],
    [4.605, 6.0],
    [4.59, 8.0],
    [4.575, 10.0],
    [4.56, 12.2],
    [4.55, 13.5],
    [4.475, 13.65],
    [4.255, 13.7],
    [0, 13.7],
]
star = [
    [r * math.cos(math.radians(8 * k + a)), r * math.sin(math.radians(8 * k + a))]
    for k in range(45)
    for r, a in ((5.6, -1.13), (4.31, -0.9), (4.31, 0.9), (5.6, 1.13))
]
ring = [[7.5 * math.cos(math.radians(6 * k)), 7.5 * math.sin(math.radians(6 * k))] for k in range(60)]
P.part(
    "knob",
    "Knob (SELECT, PAN, TILT)",
    "encoder",
    dict(dia=drw(9.24, "G3", "knob_pan outline, 4 mm above the face", 0.15), h=KNOB_H),
    dims=dict(
        top_dia=drw(9.1, "G3", "knob_pan outline at the upper end", 0.15),
        flat_top_dia=T["pan.disc"].w,
        foot_dia=T["pan.body"].w,
        foot_flare_h=drw(1.4, "G3", "knob_pan outline", 0.2),
        opening_dia=T["pan.skirt"].w,
        ribs=drw(45, "G1", "pan.body: lines round the knob every 8 degrees; counted again on the photos", 0),
        rib_pitch_deg=drw(8, "G1", None, 0),
        groove_w=photo(0.22, "KNOBL+KNOBR", "narrow dark line between two ribs", 0.08),
        groove_depth=photo(0.3, "TOP+KNOBL", "teeth round the top disc", 0.1),
        top_edge=drw(0.2, "G3", "small slope between top and side", 0.1),
    ),
    profile=dict(
        what="turned body with a flared foot; 45 narrow grooves run up the side and fade out on the flare",
        base="top face",
        c="drw",
        src="G3",
        tol=0.2,
        solids=[dict(rz=KNOB), dict(xy=rnd(ring), holes=[rnd(star)], h=12.9, at=[0, 0, 0.55], cut=True)],
    ),
    look=dict(type="encoder", style="no_pointer"),
    material="plastic with a rubber-like coat (est)",
    colour="#141517",
    finish="satin black side; the flat top is sandy and looks lighter in the light; the foot is smoother and shines",
    detail=[
        "Three knobs of the same shape. No line, no dot, no pointer: endless turning knobs.",
        "Slim: 9.2 mm wide and 13.7 mm high; narrows by 0.2 mm toward the top.",
        "At the foot the side swings out in a round flare to a flat disc of 12.7 mm. The disc sits in a hole of 14.7 mm, so a black ring 1 mm wide shows round it.",
        "45 ribs with narrow grooves between them; the ribs fade out on the flare. From above the top disc looks toothed.",
        "SELECT can be pressed as well.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        endless=True,
        press_mm=est(0.5, "usual travel of a push encoder; only SELECT is named as a push knob", 0.3),
    ),
    refs=refs(
        (57.5, 44.2, 72.3, 59.0),
        (41.7, 55.4),
        [
            ("KNOBL", "side, ribs and flare"),
            ("KNOBR", "side and hole"),
            ("G1", "plan: hole, foot, ribs, top disc"),
            ("TOP", "top disc and black ring"),
            ("REARHIGH", "height"),
            ("G3", "outline from the rear"),
        ],
        rear=(59.5, 41.7, 70.4, 55.4),
    ),
    build=[
        "Turn the outline of the profile (radius, height).",
        "Cut 45 grooves 0.22 mm wide and 0.3 mm deep, every 8 degrees, from just above the foot to the top; let them run out on the flare.",
        "Fine noise bump on the flat top.",
        "Cut a hole of 14.72 mm into the top face.",
    ],
)
knob = lambda id, k, name, ref, **kw: P.put(
    "knob", id, (T[k].x, T[k].y), "Menu" if id == "select" else "Effects", name, manual_ref=ref, **kw
)
knob("select", "select.disc", "SELECT knob", "Push Selector (Menu Navigation)", label="SELECT", push=True)
FX = "Performance Mode: Controls for Effect Speed & Color; Edit Mode: Pan & Tilt Control"
knob("pan", "pan.disc", "PAN / SPEED knob", FX, label="PAN", sublabel="SPEED")
knob("tilt", "tilt.disc", "TILT / COLOR knob", FX, label="TILT", sublabel="COLOR")

# ---- keys and pads ---------------------------------------------------------------------------------------------------------------
RISE = [[0, -2.4], [0, 0], [0.02, 1.72], [0.06, 1.87], [0.13, 1.98], [0.2115, 2.05]]
OPENING = "opening on the drawing; the unit measures 0.17 more across and 0.29 more front to rear"
KEYLOOK = "matt, a touch darker and smoother than the case; words, frames and bars are flush translucent windows"
SEEN = dict(play=(1.7, "play and pause sign"), shift=(1.7, ""))


def key(
    id, name, like, what, detail=(), kind="button", style="rubber", more=(), light=None, extra=None, rows=(), build=(), tag=None
):
    """an oblong key: like = its id on the drawing"""
    k, o, t = T[like], T[like + ".hole"], T[like + ".top"]
    w, d = round(float(k.w), 2), 10.51
    P.part(
        id,
        name,
        kind,
        dict(
            w=k.w,
            d=drw(d, "G1", f"{like}: foot of the key at the level of the top face", 0.15),
            h=KEY_H,
            corner_r=drw(1.01, "G1", f"{like} corner", 0.2),
        ),
        dims=dict(
            top_w=t.w,
            top_d=t.h,
            top_corner_r=drw(0.8, "G1", f"{like}.top corner", 0.2),
            opening_w=o.w,
            opening_d=drw(11.0, "G1", OPENING, 0.3),
            opening_corner_r=drw(1.25, "G1", f"{like}.hole corner", 0.2),
            edge_r=photo(0.35, "PADS+FRONT", "soft round top edge", 0.15),
            **(extra or {}),
        ),
        profile=dict(
            what="rounded block with nearly upright sides and a soft top edge; it goes on below the top face",
            base="top face",
            c="drw",
            src="G1",
            tol=0.2,
            solids=[dict(inset=RISE, w=w, d=d, r=1.01), *more],
        ),
        look=dict(type="performance_pad" if kind == "pad" else "button", style=style),
        material="silicone rubber or soft-coated plastic (est)",
        colour=KEY,
        finish=KEYLOOK,
        detail=[
            what,
            "The gap to the opening is 0.25 mm on the drawing and looks 0.3 to 0.4 mm wide on the unit; it is black.",
            *detail,
        ],
        light=light,
        motion=dict(
            kind="press", axis="z", travel_mm=est(0.8, "not visible on any picture; usual for soft keys over a switch", 0.5)
        ),
        refs=refs(
            (k.x0, k.y0, k.x1, k.y1),
            (41.7, 43.75),
            [("G1", "opening, foot and flat top of the key"), ("TOP", "real unit, lit"), *rows],
        ),
        build=[
            f"Rounded block {w} x {d} mm, corner radius 1.0, 2.05 mm above the top face and at least 2.4 mm below it.",
            "Round the upper edge with 0.35 mm.",
            *build,
            f"Opening in the top face {float(o.w):.2f} x 11.01 mm, corner radius 1.25.",
        ],
    )


WORDLIT = dict(colour=INK, where="the word only: a translucent window; white when on, blue-grey when off", off_colour=DIM)
frame = lambda w, d: [[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2]]
FRAME = dict(xy=frame(28.999, 6.895), holes=[frame(27.0, 4.895)], h=0.1, at=[0, 0, 1.97], colour=DIM)
BAR = dict(box=[19.915, 1.0, 0.1], at=[0, -2.948, 1.97], colour=DIM)
key(
    "key_transport",
    "Key, 22.7 mm wide (play, SHIFT, BPM TAP, AUTOLOOP OVERRIDE)",
    "play",
    "Four of these stand left and right of the PAN and TILT knobs.",
    light=WORDLIT,
    rows=[("KNOBL", "from the left"), ("FRONT", "from the front"), ("OFF", "switched off")],
)
key(
    "key_wide",
    "Key, 32.7 mm wide, with a word",
    "smoke",
    "Seven of these: MOVEMENT, STROBE, HUE, SMOKE, BLACK, UV and AUTOLOOP INTENSITY.",
    light=WORDLIT,
    rows=[("RIGHT", "from the front right"), ("FRONT", "from the front"), ("OFF", "switched off")],
)
key(
    "key_color",
    "Key, 32.7 mm wide, with a lit frame",
    "color_1",
    "Ten of these: nine color keys and WHITE.",
    style="framed",
    more=[FRAME],
    extra=dict(
        frame_w=T["frame_color_1"].w,
        frame_d=T["frame_color_1"].h,
        frame_line=drw(1.0, "G1", "frame_color_1: outer 29.0 x 6.9, inner 27.0 x 4.9", 0.1),
    ),
    light=dict(colour="own colour of each key", where="the frame only, a flush translucent line 1 mm wide", off_colour=DIM),
    detail=[
        "Frame 29.0 x 6.9 mm, line 1.0 mm, square corners, in the middle of the key.",
        "Only WHITE has a word inside its frame.",
        "Colours on the unit, left to right and rear to front: #e7612b, #e8c56c, #dce381, #76cfa0, #6ef0b8, #61e4d9, #4f82f5, #bb95ef, #e886f5; on the maker render: #e94a49, #f1b045, #f4f742, #57e983, #62eb50, #49e9c1, #44b6ee, #ac73e2, #e26edf.",
    ],
    rows=[
        ("FRONT", "lit frames from the front"),
        ("LEFT", "lit frames from the left"),
        ("OFF", "switched off: frames blue-grey"),
    ],
    build=["Inlay the frame as a flush translucent line."],
)
key(
    "pad",
    "Pad with a lit bar",
    "pad_1_1",
    "32 pads, four across and eight down.",
    kind="pad",
    style="pad_rgb",
    more=[BAR],
    extra=dict(bar_w=T["bar_1_1"].w, bar_d=T["bar_1_1"].h, bar_behind_middle=drw(2.948, "G1", "pad_1_1.y - bar_1_1.y", 0.1)),
    light=dict(
        colour="own colour of each pad",
        where="the bar only, 19.9 x 1.0 mm, flush, near the rear edge; brightest in the middle (one lamp under it), a faint glow on the pad round it",
        off_colour=DIM,
    ),
    detail=[
        "The bar lies 2.95 mm behind the middle of the pad. No word, no number.",
        "Colours on the unit by row, rear to front: #e44887 (first pad #f0851e in the middle, #ef5b63 at the ends), #ea5bc7, #d078e7, #db9cf5, #5dccf1, #61e4d9, #69f5bb, #e2b54f. The maker render lights the pads by column: #57eb8a, #53e9c8, #3cc9f2, #e074e1.",
    ],
    rows=[("PADS", "close, lit"), ("FRONT", "from the front"), ("RTOP", "maker render"), ("OFF", "switched off: bars blue-grey")],
    build=["Inlay the bar as a flush translucent strip."],
)
key(
    "key_bank",
    "Bank key",
    "bank_1",
    "Four of these, the same block as the pads; the word stands near the rear edge.",
    light=WORDLIT,
    rows=[("PADS", "close, lit"), ("FRONT", "from the front"), ("OFF", "switched off")],
)
key(
    "key_small",
    "Key, 14.4 mm wide",
    "group_1",
    "Three of these: AUTO LOOP, GROUP 1 and GROUP 3.",
    light=WORDLIT,
    rows=[("STRIP", "the two group keys"), ("RIGHT", "from the front right"), ("OFF", "switched off")],
)
bk, bh, bt = T["back"], T["back.hole"], T["back.top"]
P.part(
    "key_back",
    "Round BACK key",
    "button",
    dict(dia=bk.w, h=KEY_H),
    dims=dict(opening_dia=bh.w, top_dia=bt.w, edge_r=photo(0.35, "KNOBR+FRONT", "soft round top edge", 0.15)),
    profile=dict(
        what="turned: short round block with a soft top edge",
        base="top face",
        c="drw",
        src="G1",
        tol=0.2,
        solids=[
            dict(rz=[[0, -2.4], [5.25, -2.4], [5.25, 0], [5.23, 1.72], [5.19, 1.87], [5.12, 1.98], [5.045, 2.05], [0, 2.05]])
        ],
    ),
    look=dict(type="button", style="rubber"),
    material="silicone rubber or soft-coated plastic (est)",
    colour=KEY,
    finish=KEYLOOK,
    detail=["The only round key; it stands in one line with the play key and BPM TAP."],
    light=WORDLIT,
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "not visible on any picture; usual for soft keys over a switch", 0.5)),
    refs=refs(
        (114.9, 38.0, 125.5, 48.6),
        (41.7, 43.75),
        [
            ("G1", "opening, foot and flat top"),
            ("TOP", "real unit, lit"),
            ("KNOBR", "close, from the right rear"),
            ("KNOBL", "from the left"),
        ],
    ),
    build=["Turn the outline.", "Opening 11.0 mm."],
)

S_ = "; with SHIFT: "
KEYS = [
    (
        "key_transport",
        "play",
        "play",
        "Effects",
        "Play / pause key",
        dict(
            cap_icon="play_pause", light=INK, manual_ref="Play/Pause Light Show in Performance Mode (Edit Mode: Playback Control)"
        ),
    ),
    (
        "key_transport",
        "shift",
        "shift",
        "Effects",
        "SHIFT key",
        dict(cap_text="SHIFT", light=INK, manual_ref="Shift Modifier for Secondary Functions"),
    ),
    (
        "key_back",
        "back",
        "back",
        "Menu",
        "BACK key",
        dict(cap_text="BACK", light=INK, manual_ref="Back Button for Menu Navigation"),
    ),
    (
        "key_transport",
        "bpm_tap",
        "bpm_tap",
        "Menu",
        "BPM TAP key",
        dict(
            cap_text="BPM TAP",
            sublabel="LINK",
            light=INK,
            manual_ref="BPM Tap for Controlling Tempo in Standalone Mode" + S_ + "Toggle Ableton LINK",
        ),
    ),
    (
        "key_transport",
        "autoloop_override",
        "override",
        "Menu",
        "Autoloop override key",
        dict(
            cap_text="AUTOLOOP OVERIDE",
            light=INK,
            manual_ref="Override Scripted Tracks & Use Autoloops Only",
            note="the unit prints OVERIDE with one R",
        ),
    ),
    (
        "key_wide",
        "movement",
        "movement",
        "Effects",
        "MOVEMENT key",
        dict(cap_text="MOVEMENT", light=INK, manual_ref="Launch Movement & Strobe Effects"),
    ),
    (
        "key_wide",
        "strobe",
        "strobe",
        "Effects",
        "STROBE key",
        dict(cap_text="STROBE", light=INK, manual_ref="Launch Movement & Strobe Effects"),
    ),
    (
        "key_wide",
        "hue",
        "hue",
        "Effects",
        "HUE key",
        dict(cap_text="HUE", light=INK, manual_ref="Launch Smoke/Haze & HUE Color Effects"),
    ),
    (
        "key_wide",
        "smoke",
        "smoke",
        "Effects",
        "SMOKE key",
        dict(cap_text="SMOKE", light=INK, manual_ref="Launch Smoke/Haze & HUE Color Effects"),
    ),
]
CLIT = ["#e7612b", "#e8c56c", "#dce381", "#76cfa0", "#6ef0b8", "#61e4d9", "#4f82f5", "#bb95ef", "#e886f5"]
KEYS += [
    (
        "key_color",
        f"color_{n}",
        f"color_{n}",
        "Colors",
        f"Color key {n}",
        dict(sublabel=f"POSITION {n}", light=CLIT[n - 1], manual_ref="Customizable Color Overrides" + S_ + "Position Overrides"),
    )
    for n in range(1, 10)
]
SPECIAL = "Special Color Effects Full White, Blackout & UV" + S_ + "Toggle Effect On/Off"
KEYS += [
    (
        "key_color",
        "white",
        "white",
        "Colors",
        "WHITE key",
        dict(cap_text="WHITE", sublabel="WHITE HOLD", light="#d5dbe4", manual_ref=SPECIAL),
    ),
    (
        "key_wide",
        "black",
        "black",
        "Colors",
        "BLACK key",
        dict(cap_text="BLACK", sublabel="BLACK HOLD", light=INK, manual_ref=SPECIAL),
    ),
    ("key_wide", "uv", "uv", "Colors", "UV key", dict(cap_text="UV", sublabel="UV HOLD", light=INK, manual_ref=SPECIAL)),
]
KEYS += [
    (
        "key_bank",
        f"bank_{n}",
        f"bank_{n}",
        "Pads",
        f"BANK {n} key",
        dict(cap_text=f"BANK {n}", light=INK, manual_ref="Autoloop Bank Controls"),
    )
    for n in range(1, 5)
]
KEYS += [
    (
        "key_small",
        "auto_loop",
        "auto_loop",
        "Intensity",
        "AUTO LOOP key",
        dict(
            cap_text="AUTO LOOP",
            sublabel="STATIC LOOKS",
            light=INK,
            manual_ref="Toggle Pad Matrix Between Autoloops/Static Look Mode",
        ),
    ),
    (
        "key_wide",
        "autoloop_intensity",
        "intensity",
        "Intensity",
        "AUTOLOOP INTENSITY key",
        dict(
            cap_text="AUTOLOOP INTENSITY",
            sublabel="SCRIPTED INTENSITY",
            light=INK,
            manual_ref="Toggle Touch Strip to Control Autoloop/Scripted Track Intensity",
        ),
    ),
    (
        "key_small",
        "group_1",
        "group_1",
        "Intensity",
        "GROUP 1 key",
        dict(
            cap_text="GROUP 1",
            sublabel="GROUP 2",
            light=INK,
            manual_ref="Switch Touch Strip to Control Groups 1 & 3 (Double Press: Groups 2 & 4)",
        ),
    ),
    (
        "key_small",
        "group_3",
        "group_2",
        "Intensity",
        "GROUP 3 key",
        dict(
            cap_text="GROUP 3",
            sublabel="GROUP 4",
            light=INK,
            manual_ref="Switch Touch Strip to Control Groups 1 & 3 (Double Press: Groups 2 & 4)",
        ),
    ),
]
ROWLIT = ["#e44887", "#ea5bc7", "#d078e7", "#db9cf5", "#5dccf1", "#61e4d9", "#69f5bb", "#e2b54f"]
KEYS += [
    (
        "pad",
        f"pad_{c}_{r}",
        f"pad_{c}_{r}",
        "Pads",
        f"Pad, column {c}, row {r}",
        dict(
            light="#ef6f42" if (c, r) == (1, 1) else ROWLIT[r - 1],
            manual_ref="Individual Autoloops Controls & Launch Static Looks",
        ),
    )
    for r in range(1, 9)
    for c in range(1, 5)
]
for part, id, k, section, name, kw in KEYS:
    P.put(part, id, (T[k].x, T[k + ".hole"].y), section, name, **kw)

# ---- slide switch ------------------------------------------------------------------------------------------------------------------
SO, SF, SC, ST = (T[f"switch.{n}"] for n in ("opening", "foot", "cap", "top"))
FLOOR = photo(3.1, "FRONT+REARHIGH", "2.6 in one view, 3.7 in the other", 0.6)
P.part(
    "switch_well",
    "Well of the USB switch",
    "bezel",
    dict(
        w=est(13.2, "must be wider than its opening of 11.2 mm; hidden under the top face", 1),
        d=est(10.0, "must be wider than its opening of 8.0 mm; hidden under the top face", 1),
        h=est(1.7, "from the under side of the top face to below the floor", 0.7),
    ),
    dims=dict(
        opening_w=SO.w,
        opening_d=SO.h,
        opening_corner_r=drw(0.5, "G1", "switch.opening", 0.2),
        floor_below_face=FLOOR,
        slot_end_line_w=photo(0.45, "KNOBR+TOP", "dark line left of the cap", 0.15),
    ),
    profile=dict(
        what="flat black floor under the opening, with the dark end of the slot left of the cap",
        base="floor of the well, less 1 mm",
        c="photo",
        src="KNOBR",
        tol=0.6,
        solids=[
            dict(xy=rnd(rrect(13.2, 10.0, 0.5)), holes=[rnd(rrect(11.218, 8.008, 0.5))], h=0.7, at=[0, 0, 1.0]),
            dict(box=[13.2, 10.0, 1.0], r=0.5),
            dict(box=[0.45, 6.0, 0.03], at=[-4.72, 0, 1.0], colour="#030303"),
            dict(box=[0.12, 6.0, 0.03], at=[1.35, 0, 1.0], colour="#050506"),
        ],
    ),
    look=dict(type="bezel"),
    material="plastic (est)",
    colour="#121315",
    finish="matt black",
    detail=[
        "Square, sharp opening of 11.2 x 8.0 mm in the top face with a black floor about 3 mm down.",
        "Left of the cap the end of the slot shows as a dark line; right of the cap the floor is closed by the slide plate of the cap, with a fine seam beside the cap.",
    ],
    refs=refs(
        (137.8, 13.2, 149.0, 21.2),
        (38.6, 41.7),
        [("G1", "opening"), ("KNOBR", "close, from the right rear"), ("TOP", "straight down"), ("REARHIGH", "from the rear")],
    ),
    build=["Cut the opening; close it with a floor 3.1 mm below the top face."],
    unknown=["Exact depth of the floor (+-0.6)."],
)
P.place("switch_well", "switch_well", SO.x, SO.y, H - FLOOR - 1.0, parent="top_cover")
P.part(
    "usb_switch",
    "USB input switch, cap",
    "switch",
    dict(w=SF.w, d=SF.h, h=B["switch.cap"].h),
    dims=dict(
        shoulder_w=SC.w,
        shoulder_d=SC.h,
        top_w=ST.w,
        top_d=ST.h,
        line_w=T["switch.slot"].w,
        line_d=T["switch.slot"].h,
        corner_r=drw(0.7, "G1", "switch.foot", 0.2),
        travel_mm=est(3.0, "twice the distance from the cap to the middle of its opening", 0.5),
    ),
    profile=dict(
        what="small block that narrows upward, sloped top edge, white line across the top",
        base="top face",
        c="drw",
        src="G1",
        tol=0.2,
        solids=[
            dict(inset=[[0, -3.08], [0.113, 0], [0.194, 2.62], [0.27, 2.8], [0.388, 2.9]], w=5.397, d=6.385, r=0.7),
            dict(box=[0.988, 4.515, 0.05], at=[0, 0, 2.87], colour="#e9ebec"),
        ],
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#17181a",
    finish="fine grain, matt black; white line flush on top",
    detail=[
        "It slides left and right. All pictures show it on the left, at 1.",
        "The white line runs front to rear over the middle of the cap.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=3.0, positions=["1 (left)", "2 (right)"], shown="1"),
    refs=refs(
        (139.2, 13.9, 144.6, 20.4),
        (41.7, 44.6),
        [("G1", "cap from above"), ("KNOBR", "close"), ("TOP", "straight down"), ("G3", "height from the rear")],
        rear=(140.9, 41.7, 146.1, 44.6),
    ),
    build=[
        "Block 5.40 x 6.39 mm at the floor, 4.62 x 5.61 mm on top, 2.9 mm above the top face.",
        "White line 0.99 x 4.52 mm on top.",
    ],
)
P.put(
    "usb_switch",
    "usb_switch",
    (photo(141.92, "TOP+REARHIGH", "middle of the cap; 141.93 on the drawing", 0.2), SF.y),
    "Menu",
    "USB input switch",
    label="USB",
    sublabel="1 2",
    manual_ref="USB Input Switch",
    positions=2,
    opening_x=[137.82, 149.04],
)

# ---- touch strip and its lights ------------------------------------------------------------------------------------------------------
SX, SY = photo(
    145.76, "TOP+FRONT+REARHIGH+LEFT+RIGHT+OFF+STRIP", "middle of the opening on the unit; 146.15 on the drawing", 0.3
), photo(216.01, "TOP+FRONT+REARHIGH+LEFT+RIGHT+OFF+STRIP", "middle of the opening on the unit; 216.63 on the drawing", 0.3)
inside = dict(box=[17.83, 85.54, 3.0], r=2.1, at=[0, 0, -3.0])
P.part(
    "strip_tray",
    "Sunk tray of the touch strip: four slopes",
    "bezel",
    dict(
        w=photo(17.83, "TOP+FRONT+REARHIGH+LEFT+RIGHT+OFF+STRIP", "upper edge of the slopes; 18.27 on the drawing", 0.3),
        d=photo(85.54, "TOP+FRONT+REARHIGH+LEFT+RIGHT+OFF+STRIP", "upper edge of the slopes; 85.19 on the drawing", 0.3),
        h=photo(3.0, "STRIP", "slopes go 1.52 mm down; made 3 deep so that it closes the opening", 0.3),
    ),
    dims=dict(
        opening_w=17.83 * W / W,
        opening_d=85.54 * W / W,
        opening_corner_r=photo(2.1, "TOP+STRIP", None, 0.3),
        lip_w=photo(14.12, "TOP+STRIP", "lower edge of the slopes; 14.29 on the drawing", 0.2),
        lip_d=photo(72.75, "TOP+STRIP", "lower edge of the slopes; 73.59 on the drawing", 0.3),
        lip_corner_r=photo(1.1, "TOP+STRIP", None, 0.3),
        lip_below_face=photo(1.52, "FRONT+REARHIGH+STRIP", "lower edge of the slopes", 0.2),
    ),
    profile=dict(
        what="four flat slopes that meet in mitred corners and run down to a small round lip; steep at the long sides (1.8 wide), long at the ends (6.1 and 6.7)",
        base="top face; heights below it are negative",
        c="photo",
        src="STRIP",
        tol=0.3,
        solids=[
            dict(pts=[[-8.915, -3], [-7.10, -3], [-7.10, -1.52], [-8.915, 0]], d=86, within=inside),
            dict(pts=[[7.02, -3], [8.915, -3], [8.915, 0], [7.02, -1.52]], d=86, within=inside),
            dict(side=[[-42.77, -3], [-36.095, -3], [-36.095, -1.52], [-42.77, 0]], w=18.5, within=inside),
            dict(side=[[36.655, -3], [42.77, -3], [42.77, 0], [36.655, -1.52]], w=18.5, within=inside),
        ],
    ),
    look=dict(type="bezel"),
    material="ABS (est), one piece with the top face",
    colour=CASE,
    finish="as the top face",
    detail=[
        "A finger slides in over the long slopes at the ends.",
        "The upper edge is sharp, the lower edge ends in a small round lip that holds the pad down.",
        "Corner radius 2.1 mm above, 1.1 mm at the lip.",
    ],
    refs=refs(
        (136.8, 173.2, 154.7, 258.8),
        (40.1, 41.7),
        [
            ("STRIP", "close"),
            ("G1", "three outlines"),
            ("TOP", "straight down"),
            ("FRONT", "front slope"),
            ("REARHIGH", "rear slope"),
        ],
    ),
    build=[
        "Cut 17.83 x 85.54 mm with 2.1 mm corners into the top face.",
        "Loft from that edge to 14.12 x 72.75 mm, 1.52 mm lower, with straight slopes.",
    ],
)
P.place("strip_tray", "strip_tray", SX, SY, H, parent="top_cover", note="z = top face; the piece hangs below it")
P.part(
    "strip_pad",
    "Touch strip pad",
    "strip",
    dict(w=T["strip.pad"].w, d=T["strip.pad"].h),
    dims=dict(
        corner_r=drw(1.0, "G1", "strip.pad", 0.2),
        below_face=photo(1.83, "STRIP+FRONT+REARHIGH", "grain of the pad", 0.2),
        visible_w=photo(14.12, "TOP+STRIP", "between the lips", 0.2),
        visible_d=photo(72.75, "TOP+STRIP", "between the lips", 0.3),
    ),
    profile=dict(
        what="flat pad under the lip of the tray",
        base="face of the pad",
        c="drw",
        src="G1",
        tol=0.2,
        solids=[dict(box=[14.15, 73.09, 0.8], r=1.0, at=[0, 0, -0.8])],
    ),
    look=dict(type="touch_strip"),
    material="plastic film or coated plastic (est)",
    colour="#101113",
    finish="satin black with a coarse leather-like grain; it shines more than the case",
    detail=["Flat, no mark and no groove on it.", "The lights are not in the strip but in a row left of it."],
    refs=refs(
        (138.6, 179.9, 152.8, 252.7),
        (39.9, 39.9),
        [("STRIP", "grain, close"), ("G1", "pad"), ("TOP", "straight down"), ("OFF", "switched off")],
    ),
    build=["Flat pad 14.0 x 73.1 mm, 1.83 mm below the top face.", "Leather-like bump, grain about 0.4 to 0.8 mm."],
)
P.put(
    "strip_pad",
    "touch_strip",
    (photo(145.72, "TOP+STRIP", "middle of the lip", 0.3), photo(216.29, "TOP+STRIP", "middle of the lip", 0.3)),
    "Intensity",
    "Touch strip for intensity",
    z_base=H - P.parts["strip_pad"]["dims"]["below_face"],
    manual_ref="Touch Strip for Controlling Intensity",
    orientation="vertical",
)
L1, LW = T["led_1"], T["led_1.window"]
P.part(
    "led_window",
    "Light beside the touch strip",
    "led",
    dict(w=LW.w, d=LW.h),
    dims=dict(
        opening_w=L1.w,
        opening_d=L1.h,
        opening_corner_r=drw(0, "G1", "led_1: square corners", 0.15),
        below_face=photo(0.4, "STRIP+LEFT+RIGHT", "the window lies a little sunk", 0.15),
        pitch=photo(7.29, "STRIP+TOP", "7.302 on the drawing", 0.03),
    ),
    profile=dict(
        what="flat diffuser in a square opening",
        base="face of the diffuser",
        c="drw",
        src="G1",
        tol=0.2,
        solids=[dict(box=[2.787, 3.175, 1.0], at=[0, 0, -1.0], colour="#7cfffa", glow=1.5)],
    ),
    look=dict(type="led", shape="rect", color="#5ff0ff"),
    material="milky plastic",
    colour="#7cfffa lit, #c9cdd0 off",
    finish="satin",
    light=dict(
        colour="#7cfffa",
        where="whole window; blue glow (#324eea) at the rim and on the case beside it",
        count=10,
        off_colour="#c9cdd0",
    ),
    detail=[
        "Ten in a row left of the strip, 7.29 mm apart. They show how far the strip is turned up; all ten are lit on the pictures.",
        "Switched off they are light grey, not black.",
    ],
    refs=refs(
        (127.3, 181.7, 130.3, 185.2),
        (41.3, 41.7),
        [
            ("STRIP", "ten lit windows, close"),
            ("G1", "opening and window"),
            ("TOP", "straight down"),
            ("OFF", "switched off: light grey"),
        ],
    ),
    build=[
        "Opening 3.0 x 3.39 mm with square corners.",
        "Diffuser 2.79 x 3.18 mm, 0.4 mm below the top face.",
        "Emission cyan-white in the middle, blue toward the rim.",
    ],
)
for n in range(10):
    P.put(
        "led_window",
        f"strip_led_{n + 1}",
        (
            photo(128.81, "STRIP+TOP", "129.13 on the drawing", 0.2),
            photo(round(183.49 + 7.29 * n, 2), "STRIP+TOP", "0.3 less than on the drawing", 0.2),
        ),
        "Intensity",
        f"Strip light {n + 1}, counted from the rear",
        z_base=H - P.parts["led_window"]["dims"]["below_face"],
        light="#7cfffa",
    )

# ---- rear wall: sockets ------------------------------------------------------------------------------------------------------------
FLUSH = photo(0.05, "REARHIGH+OFF", "the face of the collar is level with the wall", 0.15)
rel = lambda k, q: [round(float(B[q].x) - float(B[k + ".collar"].x), 2), round(float(B[q].z) - float(B[k + ".collar"].z), 2)]
P.part(
    "xlr_male",
    "XLR socket with pins (DMX IN)",
    "socket",
    dict(dia=B["xlr_2_in.collar"].w, protrude=FLUSH),
    dims=dict(
        mouth_dia=photo(17.1, "REAR", "inner edge of the collar", 0.2),
        cup_dia=B["xlr_2_in.cup"].w,
        pin_dia=B["xlr_2_in.pin_a"].w,
        pin_from_middle=drw(4.05, "G3", "xlr_2_in.pin_a: left and right; the third 3.95 below", 0.1),
        pin_tip_behind_wall=photo(1.6, "REAR+REARHIGH", None, 0.6),
        cup_depth=tp(16.0, "std:xlr_male_pcb_neutrik_a", "body 19.5 deep less its floor", 2),
        body_depth=tp(19.5, "std:xlr_male_pcb_neutrik_a", None, 0.5),
        hole_dia=B["xlr_2_in.hole"].w,
    ),
    profile=dict(
        what="black collar level with the wall, round cup, three gold pins",
        base="outer face of the rear wall; heights into the case are negative; x to the right and y down as seen from behind",
        c="drw",
        src="G3",
        tol=0.3,
        solids=[
            dict(
                rz=[
                    [8.55, -0.45],
                    [8.7, -0.1],
                    [10.7, -0.1],
                    [11.0, -0.4],
                    [11.0, -19.5],
                    [8.0, -19.5],
                    [8.0, -2.4],
                    [8.55, -1.7],
                    [8.55, -0.45],
                ]
            ),
            dict(cyl=[2.0, 5.0], at=[6.95, -5.45, -5.0], cut=True),
            dict(cyl=[17.0, 3.0], at=[0, 0, -19.5]),
            dict(box=[3.6, 2.3, 4.0], at=[-0.35, 6.75, -19.0], cut=True),
            dict(box=[5.6, 0.35, 2.4], at=[0.2, -8.35, -2.6], colour="#c9a24a", metal=True),
        ]
        + [
            dict(
                rz=[[0, -16.6], [1.19, -16.6], [1.19, -2.5], [0.95, -1.95], [0.5, -1.65], [0, -1.6]],
                at=[x, y, 0],
                colour="#e3b65a",
                metal=True,
            )
            for x, y in ((-4.05, 0), (4.05, 0), (0, 3.95))
        ],
    ),
    look=dict(type="socket", style="xlr_male"),
    material="black plastic, gold-plated pins",
    colour="#17181a",
    finish="satin black, fine turning marks on the collar",
    standard="xlr_male_pcb_neutrik_a",
    detail=[
        "The collar is a plain ring 22.0 mm wide in a hole of 22.4 mm: a black line 0.2 mm wide runs round it. It does not stand out of the wall.",
        "Small round key notch in the inner edge at the upper right (seen from behind, about 38 degrees above the middle).",
        "A bright spring strip about 5.6 mm wide at the top of the cup, a dark square slot at the bottom.",
        "Low raised figures 1, 2, 3 beside the pins on the floor of the cup: 1 left, 2 right, 3 below, seen from behind.",
    ],
    refs=refs(
        (85.6, 0, 107.7, 0),
        (11.5, 33.5),
        [
            ("REAR", "straight on"),
            ("RREAR", "maker render, straight on"),
            ("G3", "hole, collar, cup, pins, screws"),
            ("STUDIO", "close, slanting"),
            ("NEUM", "the same class of socket with sizes"),
        ],
        rear=(85.6, 11.5, 107.7, 33.5),
    ),
    build=[
        "Turn collar and cup; floor 16.5 mm in.",
        "Three gold pins of 2.38 mm with round tips, 1.6 mm behind the wall.",
        "Hole of 22.4 mm in the rear wall.",
    ],
    unknown=["Maker of the socket: it carries no name that can be read."],
)
P.part(
    "xlr_female",
    "XLR socket with holes (DMX OUT)",
    "socket",
    dict(dia=B["xlr_2_out.collar"].w, protrude=FLUSH),
    dims=dict(
        bore_dia=B["xlr_2_out.bore"].w,
        insert_dia=B["xlr_2_out.insert"].w,
        insert_face_dia=B["xlr_2_out.insert_face"].w,
        contact_hole_dia=B["xlr_2_out.hole_1"].w,
        contact_rim_dia=B["xlr_2_out.hole_1_rim"].w,
        contact_from_middle=drw(4.1, "G3", "xlr_2_out.hole_1 and hole_2; the third 4.1 below", 0.1),
        insert_behind_wall=photo(0.15, "REAR+REARHIGH", None, 0.2),
        gap_w=photo(10.7, "REAR", "the ring is open at the top", 0.5),
        body_depth=tp(19.5, "std:xlr_female_pcb_neutrik_a", None, 0.5),
        hole_dia=B["xlr_2_out.hole"].w,
    ),
    profile=dict(
        what="thin black ring, open at the top for the latch, round insert with three holes",
        base="outer face of the rear wall; heights into the case are negative; x to the right and y down as seen from behind",
        c="drw",
        src="G3",
        tol=0.3,
        solids=[
            dict(rz=[[10.0, -0.45], [10.25, -0.1], [10.75, -0.1], [11.0, -0.35], [11.0, -19.5], [10.0, -19.5], [10.0, -0.45]]),
            dict(box=[10.7, 4.2, 6.0], at=[0.75, -9.9, -5.0], cut=True),
            dict(box=[7.2, 4.2, 16.0], at=[0.25, -9.9, -15.0], cut=True),
            dict(cyl=[20.4, 1.5], at=[0, 0, -19.5]),
            dict(rz=[[0, -18.5], [7.8, -18.5], [7.8, -1.0], [7.6, -0.5], [7.3, -0.2], [0, -0.2]]),
            dict(box=[2.8, 1.1, 3.0], at=[0.35, -7.6, -2.7], cut=True),
        ]
        + [dict(cyl=[2.6, 12], at=[x, y, -11.8], cut=True) for x, y in ((-4.1, 0), (4.1, 0), (0, 4.1))]
        + [
            dict(rz=[[0, -0.62], [1.28, -0.62], [1.5, -0.1], [0, -0.1]], at=[x, y, 0], cut=True)
            for x, y in ((-4.1, 0), (4.1, 0), (0, 4.1))
        ]
        + [dict(cyl=[2.4, 3], at=[x, y, -10.5], colour="#b08a3c", metal=True) for x, y in ((-4.1, 0), (4.1, 0), (0, 4.1))]
        + [
            dict(cyl=[1.2, 6], at=[-5.0, -5.5, -6.3]),
            dict(box=[2.7, 0.45, 3.0], at=[0.35, -7.7, -3.4], colour="#2b2c2e", metal=True),
        ],
    ),
    look=dict(type="socket", style="xlr_female"),
    material="black plastic, latch and contacts of metal",
    colour="#17181a",
    finish="satin black, fine grain on the insert",
    standard="xlr_female_pcb_neutrik_a",
    detail=[
        "Ring 22.0 mm outside, 20.0 inside, level with the wall, in a hole of 22.4 mm.",
        "At the top the ring is open over 10.7 mm; the latch sits behind that gap. Its dark metal tongue, 2.8 mm wide, touches the insert.",
        "Insert 15.6 mm with a round edge, face 14.6 mm. A round lug of 1.1 mm stands at its upper left edge (seen from behind).",
        "Low raised figures beside the holes: 2 left, 1 right, 3 below. Above them a raised ring of 4.6 mm with the sign of the socket maker: leave it blank.",
    ],
    refs=refs(
        (60.6, 0, 82.7, 0),
        (11.5, 33.5),
        [
            ("REAR", "straight on"),
            ("RREAR", "maker render, straight on"),
            ("G3", "hole, ring, insert, contact holes, screws"),
            ("STUDIO", "close, slanting"),
            ("NEUF", "the same class of socket with sizes"),
        ],
        rear=(60.6, 11.5, 82.7, 33.5),
    ),
    build=[
        "Turn the ring; cut the gap at the top.",
        "Insert with three holes of 2.6 mm, small slopes at their rims.",
        "Latch tongue at the top, lug at the upper left.",
        "Hole of 22.4 mm in the rear wall.",
    ],
    unknown=["Maker of the socket."],
)
BEHIND = "DMX Inputs/Outputs"
for id, k, part, n, w in (
    ("dmx_1_out", "xlr_1_out", "xlr_female", 1, "OUT"),
    ("dmx_1_in", "xlr_1_in", "xlr_male", 1, "IN"),
    ("dmx_2_out", "xlr_2_out", "xlr_female", 2, "OUT"),
    ("dmx_2_in", "xlr_2_in", "xlr_male", 2, "IN"),
):
    P.put(
        part,
        id,
        (B[k + ".collar"].x, B[k + ".collar"].z),
        "DMX",
        f"Universe {n} {w}",
        face="rear",
        label=w,
        group_label=f"UNIVERSE {n}",
        manual_ref=BEHIND,
    )
P.part(
    "xlr_screw",
    "Screw of an XLR socket",
    "screw",
    dict(dia=B["xlr_2_in.screw_a"].w, h=photo(2.2, "REARHIGH+OFF", "stands out 2.0 to 2.4", 0.25)),
    dims=dict(
        cross_w=B["xlr_2_in.cross_a"].w,
        cross_line=photo(0.85, "REAR", "arm of the cross", 0.2),
        shaft_dia=tp(3.0, "std:screw_pan_phillips_iso7045", "an M3 head is 5.3 to 5.6 wide and 2.3 to 2.4 high", 0.1),
    ),
    profile=dict(
        what="low dome head with a cross recess", base="rear wall", c="drw", src="G3", tol=0.3, solids=[dict(rz=HEAD)] + CROSS
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#0f1012",
    finish="glossy black; bright scratches in the cross",
    standard="screw_pan_phillips_iso7045",
    detail=[
        "Two screws hold each socket: upper left and lower right as seen from behind, 9.9 mm beside and 9.9 mm above or below its middle.",
        "The head sits on the outer face of the wall and nearly touches the collar.",
    ],
    refs=refs(
        (103.8, 0, 109.3, 0),
        (29.6, 35.2),
        [("REAR", "straight on"), ("RREAR", "maker render"), ("REARHIGH", "height of the heads"), ("G3", "head and cross")],
        rear=(103.8, 29.6, 109.3, 35.2),
    ),
    build=["Turn the head, cut a cross recess 3.1 mm wide and about 1.3 deep."],
)
for id, k in XLR.items():
    for s in "ab":
        q = B[f"{k}.screw_{s}"]
        P.place("xlr_screw", f"{id}_screw_{s}", q.x, 0.1, q.z, face="rear", parent="case_shell", rot=0 if s == "a" else 8)

U1, UT = B["usb_1.shell"], B["usb_1.tongue"]
cut8 = lambda w, top, bottom, c, r: [
    [-w / 2, -top + c],
    [-w / 2 + c, -top],
    [w / 2 - c, -top],
    [w / 2, -top + c],
    [w / 2, bottom - r],
    [w / 2 - 0.3 * r, bottom - 0.3 * r],
    [w / 2 - r, bottom],
    [-w / 2 + r, bottom],
    [-w / 2 + 0.3 * r, bottom - 0.3 * r],
    [-w / 2, bottom - r],
]
P.part(
    "usb_b",
    "USB socket, type B",
    "socket",
    dict(
        w=photo(11.99, "REAR", "metal shell", 0.15),
        hgt=photo(10.75, "REAR", "metal shell", 0.15),
        protrude=photo(0.25, "REARHIGH+OFF", "its bright upper side shows a little", 0.15),
    ),
    dims=dict(
        wall_opening_w=U1.w,
        wall_opening_h=U1.h,
        wall_opening_corner_r=drw(0.49, "G3", "usb_1.shell", 0.2),
        mouth_w=photo(9.1, "REAR", "opening of the metal face", 0.2),
        mouth_h=photo(8.55, "REAR", "opening of the metal face", 0.2),
        mouth_corner_cut=photo(1.9, "REAR", "both upper corners at 45 degrees", 0.2),
        tongue_w=UT.w,
        tongue_h=UT.h,
        plug_opening_w=tp(8.45, "std:usb_b_receptacle", None, 0.1),
        plug_opening_h=tp(7.78, "std:usb_b_receptacle", None, 0.1),
        floor_depth=tp(8.88, "std:usb_b_receptacle", None, 0.2),
        body_depth=tp(16.4, "std:usb_b_receptacle", None, 0.5),
    ),
    profile=dict(
        what="nickel box with a flat face, opening with two cut upper corners, black tongue inside",
        base="outer face of the rear wall; heights into the case are negative; x to the right and y down as seen from behind",
        c="photo",
        src="REAR",
        tol=0.2,
        solids=[
            dict(inset=[[0, -16.0], [0, 0], [0.12, 0.18], [0.3, 0.25]], w=11.99, d=10.75, r=0.5, colour="#cfc9bc", metal=True),
            dict(xy=rnd(cut8(9.1, 4.42, 4.13, 1.9, 0.55)), h=9.5, at=[0, 0, -8.9], cut=True),
            dict(
                xy=rnd(cut8(9.1, 4.42, 4.13, 1.9, 0.55)),
                holes=[rnd(cut8(8.45, 4.03, 3.75, 1.63, 0.4))],
                h=8.2,
                at=[0, 0, -8.9],
                colour="#0c0d0f",
            ),
            dict(box=[8.9, 8.2, 0.3], at=[0, -0.1, -8.95], colour="#08090a"),
            dict(inset=[[0, -8.9], [0, -0.9], [0.38, -0.5]], w=5.5, d=3.1, r=0.1, at=[-0.05, -0.35, 0], colour="#1b1e22"),
        ]
        + [dict(box=[0.35, 3.4, 7.5], at=[x, 0.5, -8.0], colour="#cfc9bc", metal=True) for x in (-4.45, 4.45)]
        + [dict(box=[1.0, 0.12, 7.0], at=[x, y, -8.5], colour="#d7b765", metal=True) for x in (-1.3, 1.2) for y in (-1.95, 1.25)],
    ),
    look=dict(type="socket", style="usb_b"),
    material="nickel-plated steel, black plastic inside",
    colour="#cfc9bc",
    finish="bright nickel, slightly brushed; raw cut edge on the upper side",
    standard="usb_b_receptacle",
    detail=[
        "The wall opening (12.6 x 11.3 mm) is larger than the metal box (12.0 x 10.75 mm): a black gap of 0.3 mm runs round it.",
        "The box stands about 0.25 mm out of the wall; its upper side is a raw, rough bright edge.",
        "Opening of the metal face 9.1 x 8.55 mm, both upper corners cut at 45 degrees; a spring finger at the left and right.",
        "Black tongue 5.5 x 3.1 mm with sloped front edges, a little above the middle.",
    ],
    refs=refs(
        (119.9, 0, 132.6, 0),
        (9.9, 21.2),
        [
            ("REAR", "straight on"),
            ("RREAR", "maker render"),
            ("REARHIGH", "upper side of the box"),
            ("G3", "opening, box and tongue"),
            ("STUDIO", "close, slanting"),
            ("USBSTD", "standard sizes of the opening"),
        ],
        rear=(119.9, 9.9, 132.6, 21.2),
    ),
    build=[
        "Opening 12.594 x 11.288 mm with 0.5 mm corners in the rear wall.",
        "Metal box 12.0 x 10.75 mm, 0.25 mm proud; cut the mouth into its face.",
        "Black insert 0.3 mm inside the mouth, tongue in the middle, floor 8.9 mm in.",
    ],
)
for n in (1, 2):
    P.put(
        "usb_b",
        f"usb_{n}",
        (B[f"usb_{n}.shell"].x, B[f"usb_{n}.shell"].z),
        "USB",
        f"USB port {n}",
        face="rear",
        label=str(n),
        manual_ref="USB Ports",
    )

P.part(
    "usb_cable",
    "USB cable, type A to type B",
    "cable",
    dict(
        w=est(300, "lies loose; the length is not named anywhere", 200),
        d=est(60, "loose coil", 50),
        h=est(9, "height of the plugs", 2),
    ),
    dims=dict(cable_dia=est(4.5, "usual for a USB 2.0 cable", 0.7), length=est(1500, "usual length", 700)),
    profile=dict(
        what="black round cable with a type A and a type B plug, drawn short and straight",
        c="est",
        tol=5,
        solids=[
            dict(path=[[-110, 0, 4.5], [-40, 14, 2.3], [40, -14, 2.3], [110, 0, 4.5]], dia=4.5),
            dict(box=[34, 16, 8], r=2, bevel=1, at=[-127, 0, 0.5]),
            dict(box=[18, 12, 4.5], at=[-153, 0, 2.2], colour="#c9c9c9", metal=True),
            dict(box=[30, 13, 11], r=2, bevel=1, at=[125, 0, 0]),
            dict(box=[11, 8.4, 7.7], at=[145.5, 0, 1.5], colour="#c9c9c9", metal=True),
        ],
    ),
    look=dict(type="cable"),
    material="PVC, nickel-plated plugs",
    colour="#111214",
    finish="satin black",
    detail=["In the box with the unit, the guide and a software card. No power supply is supplied."],
    refs=[("INBOX", "everything in the box"), ("OFF", "unit with its cable"), ("G2", "how it is connected")],
    build=["Loose part; leave it out of the normal view."],
    unknown=["Length."],
)
P.place("usb_cable", "usb_cable", 83.25, -60, 0, shown=False, note="supplied with the unit, not shown")

# ---- printing ------------------------------------------------------------------------------------------------------------------------
PANEL = "TOP+FRONT+REARHIGH+LEFT+RIGHT+OFF+STRIP"
moved = lambda id: [
    round(float(T[id].x0) + 0.525, 2),
    round(float(T[id].y0) - 0.036, 2),
    round(float(T[id].x1) + 0.525, 2),
    round(float(T[id].y1) - 0.036, 2),
]
for id, words in dict(
    txt_select="SELECT",
    txt_usb="USB",
    txt_usb_1="1",
    txt_usb_2="2",
    txt_pan="PAN",
    txt_tilt="TILT",
    txt_speed="SPEED",
    txt_color="COLOR",
    txt_link="LINK",
    txt_white_hold="WHITE HOLD",
    txt_black_hold="BLACK HOLD",
    txt_uv_hold="UV HOLD",
    **{f"txt_position_{n}": f"POSITION {n}" for n in range(1, 10)},
).items():
    P.text(words, moved(id), PANEL, color=INK, font="medium grotesque, capitals")
P.text(
    "PROFESSIONAL LIGHTING CONTROLLER",
    [108.7, 5.3, 156.0, 6.8],
    PANEL,
    color=INK,
    font="light geometric sans, letters spaced wide",
)
P.text("STATIC LOOKS", [131.85, 142.65, 148.45, 144.5], PANEL, color=INK, font="medium grotesque, capitals")
P.text("SCRIPTED INTENSITY", [128.5, 157.1, 151.65, 158.95], PANEL, color=INK, font="medium grotesque, capitals")
P.text("GROUP 2", [124.5, 171.45, 134.6, 173.3], PANEL, color=INK, font="medium grotesque, capitals")
P.text("GROUP 4", [142.9, 171.45, 152.95, 173.3], PANEL, color=INK, font="medium grotesque, capitals")
P.print(
    "printed_dots",
    [129.2, 142.85, 130.6, 144.3],
    PANEL,
    points=[[129.9, 143.58]],
    dot_mm=1.42,
    color=INK,
    note="flat white dot before STATIC LOOKS, print, not a lamp",
)
P.print(
    "printed_dots",
    [125.85, 157.3, 127.3, 158.8],
    PANEL,
    points=[[126.58, 158.05]],
    dot_mm=1.46,
    color=INK,
    note="flat white dot before SCRIPTED INTENSITY, print, not a lamp",
)
P.brand([15.2, 14.7, 55.25, 25.35], "TOP+G1", "maker word sign, white print")
P.brand([80.1, 47.0, 86.2, 56.45], "TOP+G1", "maker sign: flush translucent inlay, white, lit from behind when the unit runs")
ONKEY = dict(
    shift=[("txt_shift", "SHIFT")],
    bpm_tap=[("txt_bpm_tap", "BPM TAP")],
    back=[("txt_back", "BACK")],
    autoloop_override=[("txt_override_1", "AUTOLOOP"), ("txt_override_2", "OVERIDE")],
    movement=[("txt_movement", "MOVEMENT")],
    strobe=[("txt_strobe", "STROBE")],
    hue=[("txt_hue", "HUE")],
    smoke=[("txt_smoke", "SMOKE")],
    white=[("txt_white", "WHITE")],
    black=[("txt_black", "BLACK")],
    uv=[("txt_uv", "UV")],
    auto_loop=[("txt_auto", "AUTO"), ("txt_loop", "LOOP")],
    autoloop_intensity=[("txt_intensity_1", "AUTOLOOP"), ("txt_intensity_2", "INTENSITY")],
    group_1=[("txt_group_1", "GROUP 1")],
    group_3=[("txt_group_2", "GROUP 3")],
    **{f"bank_{n}": [(f"txt_bank_{n}", f"BANK {n}")] for n in range(1, 5)},
)
for on, rows in ONKEY.items():
    for id, words in rows:
        P.text(
            words,
            T[id],
            on=on,
            color=DIM if on in ("group_1", "group_3") else INK,
            font="bold grotesque, capitals",
            lit=(
                "window in the key, lit from behind; the two GROUP words are off on the shop photos"
                if on in ("group_1", "group_3")
                else "window in the key, lit from behind"
            ),
        )
bar_ = lambda x0, y0, x1, y1: [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
P.print(
    "printed_icon",
    [20.38, 42.28, 26.11, 44.38],
    "G1",
    on="play",
    color=INK,
    icon="play and pause sign: triangle, slanting stroke, two bars",
    outlines=[
        [[20.38, 42.33], [22.43, 43.33], [20.38, 44.33]],
        bar_(24.29, 42.42, 24.98, 44.24),
        bar_(25.42, 42.42, 26.11, 44.24),
        [[22.74, 44.38], [23.37, 42.28], [23.75, 42.28], [23.12, 44.38]],
    ],
)
for n in range(1, 10):
    q = T[f"frame_color_{n}"]
    P.print(
        "printed_frame",
        [q.x - 14.0, q.y - 2.948, q.x + 14.0, q.y + 2.948],
        "G1",
        on=f"color_{n}",
        line_mm=1.0,
        corner_r=0,
        color=CLIT[n - 1],
        note="lit window, not ink; the rect is the middle of the line",
    )
q = T["frame_white"]
P.print(
    "printed_frame",
    [q.x - 14.0, q.y - 2.948, q.x + 14.0, q.y + 2.948],
    "G1",
    on="white",
    line_mm=1.0,
    corner_r=0,
    color="#d5dbe4",
    note="lit window, not ink; the rect is the middle of the line",
)
for r in range(1, 9):
    for c in range(1, 5):
        q = T[f"bar_{c}_{r}"]
        P.print(
            "printed_line",
            [q.x0, q.y0, q.x1, q.y1],
            "G1",
            on=f"pad_{c}_{r}",
            color="#ef6f42" if (c, r) == (1, 1) else ROWLIT[r - 1],
            note="lit window, not ink",
        )
for id, words in dict(
    txt_universe_1="UNIVERSE 1",
    txt_universe_2="UNIVERSE 2",
    txt_in_1="IN",
    txt_in_2="IN",
    txt_out_1="OUT",
    txt_out_2="OUT",
    txt_usb_1="1",
    txt_usb_2="2",
).items():
    P.text(words, B[id], face="rear", color=INK, font="medium grotesque, capitals")
P.brand(B["logo_word"].rect, "G3+REAR", "maker word sign, white print", face="rear")
WALLP = "FRONT+LEFT+RIGHT+PRESS"
P.text("CONTROL", [58.2, 20.8, 92.4, 25.95], WALLP, face="front", color=INK, font="bold geometric sans, wide")
P.text("ONE", [94.1, 20.75, 108.7, 25.6], WALLP, face="front", color=INK, font="light geometric sans, wide")
P.text(
    "PROFESSIONAL LIGHTING CONTROLLER",
    [58.6, 17.2, 108.65, 19.2],
    WALLP,
    face="front",
    color=INK,
    font="light geometric sans, letters spaced wide",
)
P.brand([104.6, 13.3, 166.7, 30.0], "LEFT+RLEFT", "maker word sign, white print, large", face="left")
P.brand([102.6, 13.4, 165.0, 30.2], "RIGHT+RRIGHT", "maker word sign, white print, large", face="right")

# ---- cameras, gaps, brief ----------------------------------------------------------------------------------------------------------------
for k, f in (
    ("TOP", "top"),
    ("FRONT", "front"),
    ("REARHIGH", "rearhigh"),
    ("LEFT", "left"),
    ("RIGHT", "right"),
    ("OFF", "off"),
    ("KNOBL", "knobsleft"),
    ("KNOBR", "knobsright"),
    ("PADS", "pads"),
    ("STRIP", "strip"),
    ("RTOP", "design"),
    ("RQL", "quarterleft"),
    ("RQR", "quarterright"),
    ("PRESS", "press"),
    ("HANDS", "hands"),
):
    P.camera_file(k, f"work/cam-{f}.json")
P.gaps = [
    "No inside picture was found (looked for teardown, repair and used-part pictures): wall thickness, circuit boards, key rubber and the depth of the screw holes are not known.",
    "No published size and no published weight was found: not on the maker page, not in the guide, not on the shop pages that could be opened. Width and depth come from seven solved photos; their scale is set by the 25.00 mm spacing of the XLR sockets on the to-scale drawing and proved by the display, the XLR screws and the USB sockets.",
    "The height of the top face (41.7) rests on the rear drawing alone; +-0.3.",
    "The unit is about 0.3 % smaller than the drawing (166.5 against 167.0, 269.0 against 270.0). Places of keys are given as drawn; on the unit they are within 0.5 mm.",
    "The six case screws are not visible: head, size and depth are estimates.",
    "Spare parts of this unit are not sold by any parts shop that was found.",
    "Length of the USB cable is not known.",
]
P.brief = dict(
    summary="Small matt black desk box, 166.5 x 269 x 41.7 mm and 55.4 mm to the top of its knobs: 60 oblong soft keys and pads and one round key in a strict grid, three slim ribbed knobs, a small OLED behind a glossy window, a sunk touch strip with ten lights, four XLR and two USB-B sockets at the rear.",
    start_from="No sister unit; the socket shapes (XLR for circuit boards, USB-B) are shared with other controllers.",
    new_shapes=[
        "Knob with 45 ribs that fade out on a flared foot, sitting in a wide black hole.",
        "Tray of the touch strip: four slopes with mitred corners, 1.5 mm deep.",
        "Keys with flush lit frames, bars and words.",
        "Base plate with a raised field that swings round six screw holes.",
    ],
)
P.play = [
    "Display with SELECT (turn and press) and BACK: menu.",
    "USB switch: chooses which of the two USB ports is used.",
    "PAN / SPEED and TILT / COLOR: speed and color of effects, pan and tilt in edit mode.",
    "Play / pause: runs or stops the light show. BPM TAP: tempo; with SHIFT it switches the tempo link.",
    "AUTOLOOP OVERRIDE: ignores scripted tracks and uses autoloops only.",
    "MOVEMENT, STROBE, HUE, SMOKE: launch effects while held.",
    "Nine color keys, WHITE, BLACK, UV: override the color; with SHIFT the nine keys choose positions.",
    "BANK 1 to 4 and 32 pads: choose and launch autoloops; AUTO LOOP switches the pads to static looks.",
    "Touch strip with ten lights: intensity of autoloops, scripted tracks or the groups chosen with GROUP 1 / 2 and GROUP 3 / 4.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
