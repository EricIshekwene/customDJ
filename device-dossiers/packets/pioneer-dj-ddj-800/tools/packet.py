"""DDJ-800 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet(
    "pioneer-dj-ddj-800",
    raw=os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), "pioneer-dj-ddj-800"),
    kit=KIT,
)
M, Q, S = "manual/DDJ-800_DRI1577A_manual.pdf", "manual/DDJ-800_DRH1527B_quickstart_manual.pdf", "service/DDJ800.pdf"
P.source("M11", M, page=11, title="Operating instructions p.11: top view, true vector drawing", tag="drw", tol=0.15)
P.source("M12", M, page=12, title="Operating instructions p.12: browser section, what each control is")
P.source("M14", M, page=14, title="Operating instructions p.14: deck section, what each control is")
P.source("M22", M, page=22, title="Operating instructions p.22: jog display, performance information")
P.source("M25", M, page=25, title="Operating instructions p.25: jog display, artwork information")
P.source("M26", M, page=26, title="Operating instructions p.26: mixer section, what each control is")
P.source("M31", M, page=31, title="Operating instructions p.31: rear view, true vector drawing", tag="drw", tol=0.15)
P.source("M33", M, page=33, title="Operating instructions p.33: front view, true vector drawing", tag="drw", tol=0.15)
P.source("SPEC", M, page=102, title="Operating instructions p.102: specifications")
P.source("Q6", Q, page=6, title="Quick start guide p.6: the same top view")
P.source("Q9", Q, page=9, title="Quick start guide p.9: rear and front view")
P.source("S1", S, page=1, title="Service drawings p.1: exploded view, bottom, feet and knobs")
P.source("S3", S, page=3, title="Service drawings p.3: exploded view, upper case, faders, hook")
P.source("S5", S, page=5, title="Service drawings p.5: exploded view, control panel 1/2, keys")
P.source("S7", S, page=7, title="Service drawings p.7: exploded view, control panel 2/2, mixer plate")
P.source("S8", S, page=8, title="Service drawings p.8: straight top view with part numbers")
P.source("S9", S, page=9, title="Service drawings p.9: exploded view of the jog")
P.source("TOP", "pioneerdj_ddj-800_1.png", title="Maker render, straight from above, 3300 px")
P.source("ANGLE", "pioneerdj_ddj-800_2.png", title="Maker render, three-quarter view from the front right, 3300 px")
P.source("FRONT", "pioneerdj_ddj-800_3.png", title="Maker render, front from slightly above, 3300 px")
P.source("REAR", "pioneerdj_ddj-800_4.png", title="Maker render, straight from behind, 3300 px")
P.source("LAPTOP", "pioneerdj_ddj-800_5.png", title="Maker render, front with a laptop behind it, 3000 px")
P.source("CDECK", "D151029E-9269-476D-9CE3-D5D66E1ACA16.jpg", title="Maker close-up, left deck from above")
P.source("CJOGADJ", "281F6A8F-4240-4287-8BBD-673FD3A50E98.jpg", title="Maker close-up, JOG ADJUST knob")
P.source("CFX", "AC3276CD-2DA6-4DEF-BB65-8553E16E0B2B.jpg", title="Maker close-up, BEAT FX strip")
P.source("CPADS", "960D4262-6841-4942-A91D-D2D03A1C92DF.jpg", title="Maker close-up, pads and mode keys, lit")
P.source("CPAGE", "157F71CF-13CC-4461-A008-7A68C01DE87B.jpg", title="Maker close-up, SAMPLER and PAGE keys, lit")
P.source("CTEMPO", "FB296078-9F34-4900-ADD4-A961EF477F78.jpg", title="Maker close-up, PAGE keys and tempo scale")
P.source("BAG", "pioneerdj_djc-800-bag_1.png", title="Maker photo of a real unit, switched off, lying in the DJC-800 bag")
P.source("USE1", "41D7E777-6596-4299-8F91-3A8EE8E883D9.png", title="Maker photo of a real unit in use, from above")
P.source("USE2", "D071B4BB-9CB8-495C-A697-13DD4C21C018.jpg", title="Maker photo of a real unit in use, from the front right")
P.source("VMIX", "virtualdj_Mixer.png", title="VirtualDJ guide: mixer from above")
P.source("VREAR", "virtualdj_Rear.png", title="VirtualDJ guide: rear")
P.source("VFRONT", "virtualdj_Front.png", title="VirtualDJ guide: front")
P.source("BOTTOM", "yimg_i-img1000x1000-17795077042623y4it9h3949.jpg", title="Real photo, whole bottom, straight on (auction)")
P.source("ENDR", "yimg_i-img1200x847-17827259661474odjflk36.jpg", title="Real photo, right end straight on (auction)")
P.source("ENDL", "yimg_i-img1200x847-17827258995552xoris3132849.jpg", title="Real photo, left end straight on (auction)")
P.source("RFRONT", "yimg_i-img1200x797-17827258995385zkz3lp132849.jpg", title="Real photo, front (auction)")
P.source("RREAR", "yimg_i-img1200x847-17827259114248ffyk7u35.jpg", title="Real photo, rear (auction)")
P.source("RREAR1", "yimg_i-img1200x1200-17941863338993mussym42250.jpg", title="Real photo, rear close, DC IN to CH2 (auction)")
P.source(
    "RREAR2", "yimg_i-img1200x1200-17941863341443n2ifiu42250.jpg", title="Real photo, rear close, CH1 to the lock slot (auction)"
)
P.source("BFRONT", "bonedo_09_Pioneer_DJ_DDJ_800.jpg", title="Bonedo test, real unit, front at eye level")
P.source("BREAR", "bonedo_15_Pioneer_DJ_DDJ_800.jpg", title="Bonedo test, real unit, rear at eye level")
T, F, R = P.drawing("work/top.json", "M11"), P.drawing("work/front.json", "M33"), P.drawing("work/rear.json", "M31")

# ---- short ways to say where a number comes from ---------------------------------------------------------------------------
HI = R["F511"].z1  # the rim, 49.35 mm above the desk
rr = lambda v, how, tol=0.2: photo(v, "REAR", how, tol)  # read from the straight rear picture
tr = lambda v, how, tol=0.15: photo(v, "TOP", how, tol)  # read from the straight top picture
low = lambda v, how="the top edge matched at this height on the solved pictures", tol=0.3: photo(
    v, "ANGLE+FRONT+LAPTOP", how, tol
)
DX = 412.0  # left deck to right deck
JX, JY = 110.0, 138.0  # jog centre


def box_pts(w, d, r, cx=0.0, cy=0.0, steps=5):
    """a rounded rectangle as points, x right, y toward the player"""
    out = []
    for sx, sy, a0 in ((1, -1, 0), (1, 1, 90), (-1, 1, 180), (-1, -1, 270)):
        for i in range(steps + 1):
            a = math.radians(a0 + 90 * i / steps)
            out.append([round(cx + sx * (w / 2 - r) + r * math.sin(a), 3), round(cy + sy * (d / 2 - r) - r * math.cos(a), 3)])
    return out


def circle_pts(r, cx=0.0, cy=0.0, n=72):
    return [
        [round(cx + r * math.sin(2 * math.pi * i / n), 3), round(cy - r * math.cos(2 * math.pi * i / n), 3)] for i in range(n)
    ]


def fluted(rz, count, r_top, r_valley, half_deg, z0, z1, first_deg=0.0, lean=0.0, pointer=None, colour=None, metal_top=None):
    """a turned body with `count` round flutes: ridge radius r_top and valley radius r_valley at height z1, each flute
    2 x half_deg wide; the cutters lean with the wall by `lean` mm per mm; pointer = (width, inner end, r at the top, r at the foot, z foot, rise)
    """
    chord = r_top * math.sin(math.radians(half_deg))
    deep = r_top * math.cos(math.radians(half_deg)) - r_valley
    cut = (chord**2 + deep**2) / (2 * deep)
    out = [dict(rz=[list(q) for q in rz])]
    for k in range(count):
        a = math.radians(first_deg + 360 * k / count)
        u = (math.sin(a), -math.cos(a))
        q = r_valley + cut + lean * (z1 - z0)
        out.append(
            dict(
                cyl=[round(2 * cut, 3), round(z1 - z0 + 6, 2)],
                at=[round(q * u[0], 3), round(q * u[1], 3), z0],
                axis=[round(-lean * u[0], 4), round(-lean * u[1], 4), 1.0],
                cut=True,
            )
        )
    top = max(z for _, z in rz)
    if metal_top:
        out.append(dict(cyl=[2 * metal_top, 0.12], at=[0, 0, top - 0.06], colour="#4a4a4c", metal=True))
    if pointer:
        w, inner, rt, rf, zf, rise = pointer
        out.append(
            dict(
                box=[w, round(rt - inner, 3), rise + 0.3],
                at=[0, round(-(rt + inner) / 2, 3), round(top - 0.3, 3)],
                colour="#f2f2f2",
                r=round(w / 2.2, 2),
            )
        )
        if zf is not None:
            n = 6
            for k in range(n):  # the line runs on down the side
                z = zf + (top - zf) * k / n
                r = rf + (rt - rf) * (k + 0.5) / n
                out.append(
                    dict(
                        box=[w, 1.0, round((top - zf) / n + 0.02, 3)],
                        at=[0, round(-(r - 0.42), 3), round(z, 3)],
                        colour="#f2f2f2",
                    )
                )
    return out


# ---- body ----------------------------------------------------------------------------------------------------------------
W, D, H = (
    pub(632.0, "SPEC"),
    T["F8486"].y1 - T["F8486"].y0 + drw(6.0, "M11", "rim and groove, 3.0 at the rear and at the front"),
    HI,
)
FOOT = R["F511"].z0
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-800",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2019, "M11", "manual (c) 2019"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(2.0, "M11", "the corner is cut, 2.0 along the width and 1.25 along the depth"),
    published=dict(
        width_mm=pub(632.0, "SPEC"),
        depth_mm=pub(334.5, "SPEC", "from the cable hook at the rear to the headphone sockets at the front"),
        height_mm=pub(69.7, "SPEC", "desk to the highest knob pointer"),
        weight_kg=pub(4.7, "SPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=rr(69.55, "EQ pointer", 0.15),
        rim_width_sides_mm=drw(2.5, "M11", "F8493"),
        rim_width_front_rear_mm=drw(2.0, "M11", "F8493"),
        groove_mm=drw(1.0, "M11", "between F8493 and the deck fields"),
        edge_chamfer_mm=drw(1.25, "M31", "line at z 48.10 and 3.10"),
        end_chamfer=dict(
            run_mm=drw(28.85, "M31", "F511"),
            rise_mm=drw(20.1, "M31", "F511"),
            note="both ends are cut away below: from (28.85, 1.85) up to (0, 21.93), corner radii about 4 mm",
        ),
    ),
    feet=dict(
        count=5,
        size_mm=[20, 20],
        centres_mm=[[66, 37], [566, 37], [66, 288.7], [566, 288.7], [316, 162.3]],
        note="x from the rear picture, depth from the straight photo of the bottom",
    ),
    engine=dict(
        body_color="#1d1d1e",
        face_color="#0b0b0c",
        top_color="#19191b",
        legend_color="#e4e4e4",
        legend_dim_color="#b4b4b4",
        top_roughness=0.38,
        top_metalness=0.15,
    ),
    modules=[
        dict(id="deck_left", x=[3.5, 216.5], finish="black print with fine hairlines that run left to right"),
        dict(id="mixer", x=[217.5, 414.5], finish="gloss black sheet, mirrors the knobs", color="#0a0a0b"),
        dict(id="deck_right", x=[415.5, 628.5], finish="black print with fine hairlines that run left to right"),
    ],
    seams=[dict(x=217.0), dict(x=415.0)],
)
P.materials = [
    dict(
        part="deck fields",
        material="plastic of the case, printed",
        finish="black with fine hairlines left to right, semi-gloss",
        color="#19191b",
        src="TOP",
    ),
    dict(
        part="mixer plate", material="acrylic or polycarbonate sheet (est)", finish="high gloss black", color="#0a0a0b", src="TOP"
    ),
    dict(part="rim and walls", material="ABS (est)", finish="fine matt spark texture", color="#1d1d1e", src="ANGLE"),
    dict(part="wall panels", material="plastic", finish="front gloss black, rear satin black", color="#0b0b0c", src="FRONT"),
    dict(part="jog plate", material="metal-look sheet", finish="spun, bright fan highlights", color="#8f8b89", src="TOP"),
]
P.specs = dict(
    power="AC adapter, DC 12 V 2 A (unit 1400 mA)",
    audio="24 bit / 44.1 kHz",
    weight_kg=4.7,
    jog="151.8 mm wheel with a colour display in the middle, touch top",
    pads="16 lit rubber pads",
    software="rekordbox",
)
P.io = [
    dict(panel="rear", what=w, count=n)
    for w, n in (
        ("MASTER OUT 1, XLR male", 2),
        ("MASTER OUT 2, RCA", 2),
        ("BOOTH OUT, 6.35 mm TRS", 2),
        ("CH1 LINE/PHONO, RCA pair", 1),
        ("CH2 LINE/PHONO, RCA pair", 1),
        ("AUX in, RCA pair", 1),
        ("MIC1, XLR and 6.35 mm combo", 1),
        ("MIC2, 6.35 mm TRS", 1),
        ("USB type B", 1),
        ("DC IN 12 V", 1),
        ("SIGNAL GND terminal", 1),
        ("security slot", 1),
    )
] + [
    dict(panel="front", what="PHONES 6.35 mm stereo jack", count=1),
    dict(panel="front", what="PHONES 3.5 mm stereo mini jack", count=1),
]
P.check("width of the case in the top drawing", T["F8486"].x1 + 3.5, 632.0, "SPEC", 0.3)
P.check("depth: case 324.5 + cable hook 9.5 + headphone sockets 0.5", 324.5 + 9.5 + 0.5, 334.5, "SPEC", 0.3)
P.check("height: highest pointer on the straight rear picture", 69.55, 69.7, "SPEC", 0.5)
P.check("case depth on the straight top picture against the drawing", 324.58, 324.5, "TOP", 0.3)
P.check("case height without feet on the straight rear picture against the drawing", 47.47, 47.5, "REAR", 0.3)

# ---- the case -------------------------------------------------------------------------------------------------------------
OUT = simplify([[p[0], p[1]] for p in F["F0"].pts if p[1] > 1.84], 0.03)  # the case from the front, without the feet
Z0 = float(FOOT)
HC = float(HI) - Z0
cx = lambda pts: [
    [round(x - 316, 2), round(z - Z0, 2)] for x, z in pts
]  # case shapes count from the middle and from the bottom of the case
PANEL = [[x, round(z - 0.237, 2)] for x, z in simplify([list(p) for p in F["F87"].pts], 0.05)]
GROOVE = [
    [29.0, 6.55],
    [603.0, 6.55],
    [606.3, 7.6],
    [626.1, 21.45],
    [627.3, 23.75],
    [627.3, 42.85],
    [625.5, 44.65],
    [6.5, 44.65],
    [4.7, 42.85],
    [4.7, 23.75],
    [5.9, 21.45],
    [25.7, 7.6],
]
SLOPE = [q for q in OUT if q[1] < 21.94]
shape = lambda f, dx=0.0: [
    [x + dx, z] for x, z in simplify([list(q) for q in R[f].pts], 0.05)
]  # an outline of the rear drawing, shifted
circ = lambda x, z, d: [[x + q[0], z + q[1]] for q in circle_pts(d / 2, n=48)]
rrec = lambda x, z, w, h, r: [[x + q[0], z + q[1]] for q in box_pts(w, h, r)]
RCAX = dict(master2=455.2, ch2=348.0, ch1=284.0, aux=142.3)  # middle of each RCA pair
JACKS = dict(booth_r=(501.0, 20.35), booth_l=(482.0, 20.35), mic2=(195.95, 20.35))
OPEN_REAR = (
    [shape("F14", x - 455.2) for x in RCAX.values()]
    + [shape("F555"), shape("F555", -26.0), shape("F535")]
    + [circ(x, z, 13.2) for x, z in JACKS.values()]
    + [circ(316.0, 33.45, 16.0), circ(556.0, 20.35, 14.2), circ(255.3, 20.35, 8.0), circ(180.95, 20.35, 8.0)]
    + [rrec(x, 18.85, 10.0, 6.4, 0.6) for x in (325.0, 307.0, 165.3)]
    + [rrec(111.38, 22.26, 14.0, 18.55, 1.0), rrec(50.5, 20.35, 3.1, 7.4, 0.9), rrec(527.5, 19.35, 17.6, 13.4, 0.8)]
)
WALL = est(2.3, "usual wall of a moulded case of this size; the inside is not visible", 0.7)
P.part(
    "upper_case",
    "Upper case: rim, deck fields and the four walls, one moulding",
    "chassis",
    dict(w=W, d=D, h=HI - FOOT),
    dims=dict(
        rim_w_sides=drw(2.5, "M11", "F8493"),
        rim_w_front_rear=drw(2.0, "M11", "F8493"),
        pocket_corner_r=drw(1.0, "M11", "F8493.r"),
        pocket_depth=est(7.0, "room under the fields for wells, dishes and key gaps; only a shape for the model", 3),
        groove_w=drw(1.0, "M11", "between rim and deck field"),
        groove_depth=est(1.5, "the groove shows no floor on any picture; it is at least as deep as it is wide", 0.7),
        edge_chamfer=drw(1.25, "M31", "lines at z 48.10 and 3.10"),
        end_edge_r=drw(2.0, "M31", "F511, top corners"),
        corner_cut_w=drw(2.0, "M11", "body outline"),
        corner_cut_d=drw(1.25, "M11", "body outline"),
        end_chamfer_run=drw(28.85, "M31", "F511"),
        end_chamfer_rise=drw(20.08, "M31", "F511"),
        wall_panel_w=F["F87"].w,
        wall_panel_h=F["F87"].h,
        wall_panel_z0=drw(8.35, "M31", "F505"),
        wall_panel_z1=drw(42.85, "M31", "F505"),
        wall_groove_w=drw(1.8, "M31", "from F505 to the lines at z 44.65 and 6.55"),
        wall_groove_depth=est(1.5, "dark on every picture, no floor visible", 0.7),
        wall_thickness=WALL,
    ),
    profile=dict(
        kind="solids",
        what="front outline pulled along the depth, chamfered at the front and rear edge, with the pocket for the fields, the wall grooves and the open underside cut out",
        c="drw",
        src="M33",
        tol=0.2,
        base="bottom of the case, 1.85 mm above the desk",
        solids=[
            dict(
                pts=cx(OUT),
                d=324.5,
                within=dict(
                    pts=[
                        [-161.0, -0.01],
                        [161.0, -0.01],
                        [162.25, 1.25],
                        [162.25, HC - 1.25],
                        [161.0, HC],
                        [-161.0, HC],
                        [-162.25, HC - 1.25],
                        [-162.25, 1.25],
                    ],
                    d=640,
                    turn=90,
                ),
            ),
            dict(box=[627.0, 320.5, 20], r=1.0, at=[0, 0, HC - 7.0], cut=True),
            dict(pts=cx(GROOVE), d=3.0, at=[0, 162.25, 0], cut=True),
            dict(pts=cx(GROOVE), d=3.0, at=[0, -162.25, 0], cut=True),
            dict(pts=[[-330, -5], [330, -5], [330, 20.08], [-330, 20.08]], d=round(324.5 - 2 * 2.3, 2), cut=True),
            dict(pts=cx(PANEL), d=1.8, at=[0, round(162.25 - 0.93, 2), 0], colour="#0a0a0b"),
            dict(pts=cx(PANEL), d=1.8, at=[0, round(-162.25 + 0.93, 2), 0], colour="#151516"),
        ]
        + [dict(pts=cx(o), d=8.0, at=[0, -162.25, 0], cut=True) for o in OPEN_REAR]
        + [dict(pts=cx(circ(x, 20.25, d_)), d=8.0, at=[0, 162.25, 0], cut=True) for x, d_ in ((186.4, 11.4), (206.4, 7.8))],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1d1d1e",
    finish="rim and walls: fine matt spark texture; front wall panel: gloss black; rear wall panel: satin black; deck fields: black with fine hairlines left to right",
    detail=[
        "The three fields of the top lie level with the rim (all are drawn at z 49.35); a groove 1.0 mm wide runs round them and between deck and mixer.",
        "The upper edges of the front and rear wall carry a flat 1.25 mm chamfer that catches the light; the edges of both ends are rounded, about 2 mm.",
        "Front and rear wall: a flat panel 619.0 x 34.5 mm with cut-away lower corners sits in a black groove 1.8 mm wide; its own top edge has a fine bright bevel.",
        "Between the rim and the slope both ends are plain, with the maker lettering on them.",
    ],
    refs=[
        ("M33", "front outline, wall panel, chamfer lines"),
        ("M31", "rear outline"),
        ("M11", "rim, groove and corner cuts"),
        ("ANGLE", "rim, groove, right end"),
        ("FRONT", "front wall panel in its groove"),
        ("S1", "upper case from outside and from below"),
    ],
    build=[
        "Extrude the front outline 324.5 mm deep.",
        "Chamfer the long top edges and the lower edges 1.25 mm, round the end edges 2 mm.",
        "Sink the pocket for the three fields: 627 x 320.5 mm, corner radius 1.",
        "Cut the 1.8 mm groove round the wall panels and give the panels their own finish.",
        "Leave the underside open for bottom_case.",
    ],
    unknown=["wall thickness", "depth of the grooves"],
    maker_part="DNK6813",
)
SL = cx(SLOPE)
IN = [[round(x * (316 - 3.2) / 316, 2), round(z + 2.5, 2)] for x, z in SL]
HOLES = [
    (37.1, 14.2),
    (206.9, 12.3),
    (429.8, 10.6),
    (594.1, 13.7),
    (548.6, 57.3),
    (418.5, 88.2),
    (258.9, 77.6),
    (38.0, 88.3),
    (215.2, 149.5),
    (576.1, 208.9),
    (417.5, 221.5),
    (55.4, 207.9),
    (581.2, 313.8),
    (397.0, 303.9),
    (260.8, 291.7),
    (50.6, 313.1),
]
FEET = [(66.0, 37.0), (566.0, 37.0), (66.0, 288.7), (566.0, 288.7), (316.0, 162.3)]
bo = lambda v, how, tol=1.5: photo(v, "BOTTOM", how, tol)  # read from the straight photo of the bottom
P.part(
    "bottom_case",
    "Bottom case: flat tray with sloped ends and two finger grips",
    "plate",
    dict(w=W, d=D - 2 * float(WALL) - 0.3, h=drw(20.08, "M33", "height of the sloped ends")),
    dims=dict(
        flat_w=drw(574.3, "M33", "F52"),
        thickness=est(2.5, "usual wall of a moulded tray", 0.7),
        grip_y0=bo(111.0, "rear end of the pocket"),
        grip_y1=bo(213.0, "front end of the pocket"),
        grip_x_inner=bo(596.0, "inner wall of the pocket, 7 mm inside the flat", 2),
        grip_x_outer=photo(620.6, "ENDR", "its upper edge lies on the slope 14 mm above the desk", 2),
        grip_corner_r=bo(4.5, "rounded corners", 1.5),
        grip_depth=est(18.0, "the ribbed ceiling is seen from below, its height is not; the exploded view shows a deep box", 5),
        rib_pitch=bo(5.5, "fine ribs along the pocket ceiling", 1.5),
        screw_hole_dia=bo(8.0, "16 round holes, mean", 0.7),
        screw_hole_count=bo(16, "counted", 0),
        foot_recess_w=bo(21.6, "dark line round each foot", 0.9),
    ),
    profile=dict(
        kind="solids",
        what="shell that follows the lower part of the front outline, open at the top; a finger pocket in each slope, 16 screw wells",
        c="drw",
        src="M33+BOTTOM",
        tol=0.5,
        base="bottom of the case, 1.85 mm above the desk",
        solids=[dict(pts=SL + IN[::-1], d=319.6)]
        + [dict(box=[30.0, 107.0, 20.05], r=6, at=[s * 292.8, -0.25, 0], within=dict(pts=SL, d=330)) for s in (-1, 1)]
        + [dict(cyl=[11.5, 9.0], at=[round(x - 316, 2), round(y - 162.25, 2), 0.5]) for x, y in HOLES]
        + [dict(box=[24.6, 102.0, 19.15], r=4.5, at=[s * 292.3, -0.25, -1.0], cut=True) for s in (-1, 1)]
        + [dict(cyl=[8.0, 6.5], at=[round(x - 316, 2), round(y - 162.25, 2), -1.0], cut=True) for x, y in HOLES]
        + [dict(box=[21.6, 21.6, 1.3], r=2.5, at=[round(x - 316, 2), round(y - 162.25, 2), -0.9], cut=True) for x, y in FEET]
        + [dict(box=[1.2, 98.0, 1.2], at=[s * (283.5 + 5.5 * k), -0.25, 17.2]) for s in (-1, 1) for k in range(4)],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1a1a1b",
    finish="fine matt texture",
    detail=[
        "It closes the case from below between the front and the rear wall; the seam to the end walls runs at the upper end of the slopes, 21.9 mm above the desk.",
        "A pocket 102 mm long in each sloped end is the finger grip; its ceiling has fine ribs along the depth.",
        "16 round screw wells 8 mm wide, five square foot recesses, one rating label; no vents.",
        "Two shallow notches in the front edge make room for the headphone sockets.",
    ],
    refs=[
        ("BOTTOM", "whole underside: pockets, 16 wells, five feet, label"),
        ("ENDR", "slope and pocket from the end"),
        ("S1", "tray from above with its boxes for the pockets"),
        ("M33", "outline of the slopes"),
    ],
    build=[
        "Extrude the shell outline.",
        "Sink the finger pockets into both slopes.",
        "Add five foot recesses and 16 screw wells.",
        "Ribs inside are not visible.",
    ],
    unknown=["depth of the finger pocket and of the screw wells"],
    maker_part="DNK6814",
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=bo(127.0, "black field"), d=bo(69.0, "black field"), h=est(0.1, "printed film", 0.05)),
    dims=dict(serial_field_w=bo(50.0, "white sticker in its front corner", 2), serial_field_d=bo(20.0, "white sticker", 2)),
    profile=dict(
        kind="solids",
        what="thin film with a white field",
        c="photo",
        src="BOTTOM",
        tol=1.5,
        base="bottom of the case",
        solids=[dict(box=[127.0, 69.0, 0.1], r=1.0), dict(box=[50.0, 20.0, 0.1], at=[36.5, -23.0, 0.05], colour="#e9e9ea")],
    ),
    look=dict(type="label"),
    material="black printed film",
    colour="#0b0b0c",
    finish="satin, white text",
    refs=[("BOTTOM", "label on the underside"), ("S1", "the case it sits on")],
    detail=[
        "White maker lettering, address, approval signs and a serial number: leave the maker lettering blank and fill the rest with own dummy lines."
    ],
    build=["Thin film with a white field in one corner."],
)
P.part(
    "top_cover",
    "Top fields: left deck, gloss mixer plate, right deck",
    "plate",
    dict(w=drw(625.0, "M11", "F8492 to F8486"), d=drw(318.5, "M11", "F8492.h"), h=est(2.0, "usual thickness of a case top", 0.7)),
    dims=dict(
        deck_w=T["F8492"].w,
        deck_corner_r=drw(1.0, "M11", "F8492.r"),
        mixer_x0=T["F8500"].x0,
        mixer_x1=T["F8500"].x1,
        mixer_w=T["F8500"].w,
        mixer_d=T["F8500"].h,
        mixer_plate_h=est(1.5, "usual acrylic front sheet", 0.5),
        seam_w=drw(1.0, "M11", "between F8492 and F8500"),
    ),
    look=dict(type="plate"),
    material="deck fields: printed plastic, part of the upper case; mixer: separate gloss sheet",
    colour="#19191b decks, #0a0a0b mixer",
    finish="decks: hairlines left to right, semi-gloss; mixer: mirror gloss",
    detail=[
        "In the real unit the two deck fields are the printed top of the upper case (DNK6813); the mixer field is a separate gloss sheet (DAH3224) laid level with them.",
        "Each field has corner radius 1.0 and a fine bright edge line; between the fields lies a black groove 1.0 mm wide.",
        "Every slide switch, key and fader opening of the mixer has a thin light edge.",
        "Fields of fine dots (0.3 mm, 1.2 mm grid, every second row shifted) run behind MIC, AUX, HEADPHONES, MASTER, BEAT FX and SOUND COLOR FX.",
    ],
    refs=[
        ("M11", "outlines, seams, every opening and all printing"),
        ("TOP", "finish and colours"),
        ("ANGLE", "hairlines on the decks, gloss on the mixer"),
        ("S7", "mixer sheet with its openings on its own"),
    ],
    build=[
        "Flat plate, level with the rim.",
        "Split it at x 217 and x 415 with a 1.0 mm groove.",
        "Cut the openings listed in assembly.json.",
        "Hairline texture along x on the decks; roughness about .05 on the mixer.",
    ],
    unknown=["thickness"],
    maker_part="DNK6813, DAH3224",
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(w=rr(20.0, "outer feet, seen from behind", 0.4), d=drw(20.0, "S1", "square in the exploded view", 1.5), h=FOOT),
    dims=dict(corner_r=bo(2.0, "round corners of the front feet", 0.8)),
    look=dict(type="foot"),
    material="rubber or foam pad",
    colour="#1b1b1c",
    finish="matt",
    detail=[
        "Square pads, let into shallow recesses; the manual drawing shows them wider (37 mm), but the rear picture, the exploded view and the photo of the bottom agree on a square of about 20 mm.",
        "The middle one ends 1.2 mm above the desk on the rear picture.",
    ],
    refs=[
        ("BOTTOM", "five feet from below"),
        ("REAR", "three feet from behind"),
        ("S1", "five square pads and their recesses"),
        ("M31", "three feet in the rear drawing"),
    ],
    build=["Flat square pad with 2 mm round corners."],
    maker_part="DEC3816",
)
P.part(
    "bottom_screw",
    "Screw from below, 3 x 12 mm",
    "screw",
    dict(dia=est(5.5, "usual pan head of a 3 mm tapping screw", 0.6), h=est(1.6, "usual head height", 0.4)),
    dims=dict(
        thread_dia=drw(3.0, "S1", "part number BPZ30P120FTB", 0.1), length=drw(12.0, "S1", "part number BPZ30P120FTB", 0.1)
    ),
    look=dict(type="screw", style="cross recess"),
    material="steel",
    colour="#111112",
    finish="black",
    refs=[("BOTTOM", "16 dark round wells"), ("S1", "reference 34, 8 + 8 pieces"), ("S3", "the same screw kind at the hook")],
    build=["Pan head with a cross recess at the bottom of a well 8 mm wide."],
    unknown=["how deep the heads sit"],
    maker_part="BPZ30P120FTB",
)
YM = 162.25
P.place("upper_case", "upper_case", 316.0, YM, FOOT)
P.place("bottom_case", "bottom_case", 316.0, YM, FOOT, parent="upper_case")
P.place("top_cover", "top_cover", 316.0, YM, HI - 2.0, parent="upper_case")
P.place(
    "rating_label",
    "rating_label",
    bo(482.7, "middle of the label"),
    bo(162.0, "middle of the label"),
    FOOT,
    parent="bottom_case",
    face="bottom",
)
for i, (x, y) in enumerate(FEET, 1):
    P.place(
        "foot",
        f"foot_{i}",
        rr(x, "middle of the foot on the rear picture", 0.5),
        bo(y, "mean of the two feet of the row" if i < 5 else "middle foot", 1.5),
        0.65 if i == 5 else 0.0,
        parent="bottom_case",
    )
for i, (x, y) in enumerate(HOLES, 1):
    P.place(
        "bottom_screw",
        f"bottom_screw_{i}",
        bo(x, "middle of the dark well", 2),
        bo(y, "middle of the dark well", 2),
        FOOT + est(5.5, "the head lies in the dark of the well", 2) * 1.0,
        parent="bottom_case",
        face="bottom",
    )

# ---- jog wheel ------------------------------------------------------------------------------------------------------------
HJ = rr(14.85, "jog top above the rim, both jogs", 0.15)
JRZ = [
    [70, -1.5],
    [76.7, -1.5],
    [76.25, 0],
    [75.9, 0.65],
    [74.4, 4.15],
    [73.5, 5.65],
    [72.6, 7.15],
    [71.2, 9.15],
    [70.4, 10.15],
    [69.5, 11.15],
    [68.75, 12.15],
    [67.64, 13.65],
    [66.59, 14.5],
    [65.92, 14.85],
    [63.05, 14.85],
    [63.05, 14.3],
    [33.45, 14.3],
    [33.45, 8.9],  # the window and the display lie under the plate
    [0, 8.9],
]
SCOOP, SCOOP_R = est(2.0, "the shading of the scoops shows a shallow bowl; its depth is not drawn", 0.8), 15.8
DOMES = [(75.5, 1.16, 2.75), (72.25, 0.0, 8.15), (68.2, -1.28, 12.95)]
JLOOK = "rubber-black matt flank with 20 finger scoops"


def jog_solids():
    out = [dict(rz=JRZ)]
    n = (0.81, 0.587)  # the way the flank faces
    for k in range(20):
        a = math.radians(18 * k)
        r = 71.8 + (SCOOP_R - 2.0) * n[0]
        z = 7.9 + (SCOOP_R - 2.0) * n[1]
        out.append(
            dict(ball=2 * SCOOP_R, at=[round(r * math.sin(a), 3), round(-r * math.cos(a), 3), round(z - SCOOP_R, 3)], cut=True)
        )
    return out


P.part(
    "jog_rim",
    "Jog wheel, body with 20 finger scoops",
    "jog",
    dict(dia=T["F8951"].w, top_dia=T["F8949"].w, h=HJ),
    dims=dict(
        opening_dia=T["F8953"].w,
        gap_dia=T["F8952"].w,
        dia_at_panel=rr(151.8, "flank 0.65 mm above the rim, both sides", 0.4),
        flat_top_ring_outer_dia=T["F8950"].w,
        flat_top_ring_inner_dia=T["F8888"].w,
        scoop_count=drw(20, "M11", "counted", 0),
        scoop_pitch_deg=drw(18, "M11", "360 / 20", 0.1),
        first_scoop_deg=drw(0, "M11", "one scoop at the rear; the maker renders are turned by 9 degrees", 0.5),
        scoop_centre_r=drw(71.8, "M11", "mean of 20", 0.2),
        scoop_plan_w=drw(15.87, "M11", "along the rim", 0.1),
        scoop_plan_d=drw(8.63, "M11", "toward the middle, seen from above", 0.1),
        scoop_h0=rr(1.95, "lower edge"),
        scoop_h1=rr(13.95, "upper edge"),
        scoop_depth=SCOOP,
        dome_count=drw(60, "M11", "three in every gap between two scoops", 0),
        dome_foot_dia=drw(2.4, "M11", "outer circle", 0.1),
        dome_top_dia=drw(1.7, "M11", "inner circle", 0.1),
        dome_r_outer=drw(75.5, "M11", "outer row, 1.16 degrees clockwise of the middle of the gap", 0.1),
        dome_r_middle=drw(72.25, "M11", "middle row", 0.1),
        dome_r_inner=drw(68.2, "M11", "inner row, 1.28 degrees against the clock", 0.1),
        dome_h_outer=rr(2.75, "outer row above the rim"),
        dome_h_middle=rr(8.15, "middle row"),
        dome_h_inner=rr(12.95, "inner row"),
    ),
    profile=dict(
        kind="solids",
        what="turned body, 20 ball-shaped scoops cut out, 60 small domes",
        solids=jog_solids(),
        c="photo",
        src="REAR+M11",
        tol=0.3,
        base="level of the rim and the deck fields; the wheel reaches 1.5 mm below it",
        dots=[dict(r=r, count=20, dia=2.4, top_dia=1.7, z=z, lean_deg=54, rise=0.35, first_deg=9 + a) for r, a, z in DOMES],
    ),
    look=dict(
        type="jog_wheel",
        style="jog_display",
        top_finish="metal",
        top_color="#8f8b89",
        rim_color="#1b1b1c",
        hub_color="#050505",
        scallops=20,
        dot_color="#222223",
    ),
    material="plastic, rubber-like coat (est)",
    colour="#1c1c1d",
    finish="matt black, slightly glossy in the scoops",
    detail=[
        "The flank leans in from 151.8 mm at the panel to 133.2 mm at the upper edge; it is slightly convex.",
        "Every scoop is a shallow bowl, 15.9 mm along the rim and 14.8 mm up the flank.",
        "Between two scoops stand three small domes in a slanting row.",
        "A flat black ring 1.4 to 3.5 mm wide runs between the flank and the metal plate; from straight above it mirrors light grey.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.4, "touch top moves slightly", 0.4)),
    mount="turns on rollers DXB2178 on the base DNK6821",
    refs=[
        ("M11", "plan with 20 scoops and 60 domes"),
        ("REAR", "side outline, scoops and dome rows"),
        ("ANGLE", "flank, scoops and domes close"),
        ("CDECK", "from above"),
        ("S9", "exploded view of the jog"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 20 ball-shaped scoops.",
        "Add 60 domes.",
        "Drop the metal plate and the window into the top.",
    ],
    unknown=["exact depth of a scoop"],
    maker_part="DNK6822",
)
P.part(
    "jog_plate",
    "Jog wheel, spun metal plate",
    "jog",
    dict(dia=T["F8888"].w, h=est(0.55, "thin sheet let into the wheel", 0.3)),
    dims=dict(hole_dia=T["F11606"].w, plate_level=est(0, "the plate looks level with the black ring round it", 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[33.45, 0], [63.05, 0], [63.05, 0.45], [62.9, 0.55], [33.45, 0.55], [33.45, 0]],
        c="drw",
        src="M11",
        tol=0.15,
        base="floor of the recess in the wheel",
    ),
    look=dict(type="jog_plate"),
    material="aluminium-look sheet, touch plate",
    colour="#8f8b89",
    finish="spun metal: fine circles, bright fan of highlights",
    refs=[
        ("M11", "circles 126.1 and 66.9 mm"),
        ("TOP", "finish"),
        ("ANGLE", "plate at an angle"),
        ("S9", "sheet DAH3234 on its own"),
    ],
    build=["Flat ring with a radial anisotropic finish and a fine bright edge."],
    unknown=["thickness"],
    maker_part="DAH3234",
)
P.part(
    "jog_window",
    "Jog wheel, display window",
    "lens",
    dict(dia=T["F11605"].w, h=est(0.6, "clear sheet of the usual thickness", 0.3)),
    dims=dict(
        mask_seems_below_surface=photo(
            5.15,
            "ANGLE+FRONT",
            "the words of the mask match in two solved views 9.7 and 9.8 mm above the panel (left and right jog)",
            0.4,
        ),
        mask_disc_dia=T["F11569"].w,
        cutout_w=T["F11593"].w,
        cutout_d=T["F11593"].h,
        cutout_band_y0=drw(-11.4, "M11", "F11593, wide band from the middle toward the rear"),
        cutout_band_y1=drw(11.1, "M11", "F11593, wide band toward the player"),
    ),
    look=dict(type="lens", style="gloss window"),
    material="clear plastic disc, printed mask seen under it",
    colour="#060607",
    finish="mirror gloss",
    detail=[
        "The surface is level with the jog plate, 14.9 mm above the panel; the printed mask seems to lie 5.15 mm under it and the lit picture 5.45 mm.",
        "Black outer ring between 66.6 and 58.3 mm, dark grey disc inside with the printed words, then the opening for the display.",
        "The opening is a circle of 38.5 mm joined to a band 53.6 mm wide and 22.5 mm high whose ends follow a circle of radius 26.8 mm.",
    ],
    printed="DECK with two arcs, the two deck numbers, SYNC - BEAT SYNC - MASTER on the lower arc; only the lit word is bright",
    refs=[
        ("M11", "window, mask and words"),
        ("TOP", "both windows lit"),
        ("M22", "what the display shows"),
        ("M25", "artwork page"),
        ("S9", "window DAH3233 on its own"),
    ],
    build=[
        "Clear gloss disc level with the plate.",
        "Printed mask under it with the opening for the display.",
        "Words of the mask from the printing list.",
    ],
    maker_part="DAH3233",
    profile={
        "kind": "solids",
        "base": "9.75 above the top face, where the mask seems to lie",
        "c": "photo",
        "src": "ANGLE+FRONT",
        "tol": 0.4,
        "solids": [
            {
                "xy": [
                    [0.0, -29.15],
                    [1.53, -29.11],
                    [3.05, -28.99],
                    [4.56, -28.79],
                    [6.06, -28.51],
                    [7.54, -28.16],
                    [9.01, -27.72],
                    [10.45, -27.21],
                    [11.86, -26.63],
                    [13.23, -25.97],
                    [14.57, -25.24],
                    [15.88, -24.45],
                    [17.13, -23.58],
                    [18.34, -22.65],
                    [19.51, -21.66],
                    [20.61, -20.61],
                    [21.66, -19.51],
                    [22.65, -18.34],
                    [23.58, -17.13],
                    [24.45, -15.88],
                    [25.24, -14.58],
                    [25.97, -13.23],
                    [26.63, -11.86],
                    [27.21, -10.45],
                    [27.72, -9.01],
                    [28.16, -7.54],
                    [28.51, -6.06],
                    [28.79, -4.56],
                    [28.99, -3.05],
                    [29.11, -1.53],
                    [29.15, -0.0],
                    [29.11, 1.53],
                    [28.99, 3.05],
                    [28.79, 4.56],
                    [28.51, 6.06],
                    [28.16, 7.54],
                    [27.72, 9.01],
                    [27.21, 10.45],
                    [26.63, 11.86],
                    [25.97, 13.23],
                    [25.24, 14.57],
                    [24.45, 15.88],
                    [23.58, 17.13],
                    [22.65, 18.34],
                    [21.66, 19.51],
                    [20.61, 20.61],
                    [19.51, 21.66],
                    [18.34, 22.65],
                    [17.13, 23.58],
                    [15.88, 24.45],
                    [14.57, 25.24],
                    [13.23, 25.97],
                    [11.86, 26.63],
                    [10.45, 27.21],
                    [9.01, 27.72],
                    [7.54, 28.16],
                    [6.06, 28.51],
                    [4.56, 28.79],
                    [3.05, 28.99],
                    [1.53, 29.11],
                    [0.0, 29.15],
                    [-1.53, 29.11],
                    [-3.05, 28.99],
                    [-4.56, 28.79],
                    [-6.06, 28.51],
                    [-7.54, 28.16],
                    [-9.01, 27.72],
                    [-10.45, 27.21],
                    [-11.86, 26.63],
                    [-13.23, 25.97],
                    [-14.57, 25.24],
                    [-15.88, 24.45],
                    [-17.13, 23.58],
                    [-18.34, 22.65],
                    [-19.51, 21.66],
                    [-20.61, 20.61],
                    [-21.66, 19.51],
                    [-22.65, 18.34],
                    [-23.58, 17.13],
                    [-24.45, 15.88],
                    [-25.24, 14.58],
                    [-25.97, 13.23],
                    [-26.63, 11.86],
                    [-27.21, 10.45],
                    [-27.72, 9.01],
                    [-28.16, 7.54],
                    [-28.51, 6.06],
                    [-28.79, 4.56],
                    [-28.99, 3.05],
                    [-29.11, 1.53],
                    [-29.15, 0.0],
                    [-29.11, -1.53],
                    [-28.99, -3.05],
                    [-28.79, -4.56],
                    [-28.51, -6.06],
                    [-28.16, -7.54],
                    [-27.72, -9.01],
                    [-27.21, -10.45],
                    [-26.63, -11.86],
                    [-25.97, -13.23],
                    [-25.24, -14.58],
                    [-24.45, -15.88],
                    [-23.58, -17.13],
                    [-22.65, -18.34],
                    [-21.66, -19.51],
                    [-20.61, -20.61],
                    [-19.51, -21.66],
                    [-18.34, -22.65],
                    [-17.13, -23.58],
                    [-15.88, -24.45],
                    [-14.57, -25.24],
                    [-13.23, -25.97],
                    [-11.86, -26.63],
                    [-10.45, -27.21],
                    [-9.01, -27.72],
                    [-7.54, -28.16],
                    [-6.06, -28.51],
                    [-4.56, -28.79],
                    [-3.05, -28.99],
                    [-1.53, -29.11],
                ],
                "holes": [
                    [
                        [0.0, -19.25],
                        [0.67, -19.24],
                        [1.34, -19.2],
                        [2.01, -19.14],
                        [2.68, -19.06],
                        [3.34, -18.96],
                        [4.0, -18.83],
                        [4.66, -18.68],
                        [5.31, -18.5],
                        [5.95, -18.31],
                        [6.58, -18.09],
                        [7.21, -17.85],
                        [7.83, -17.59],
                        [8.44, -17.3],
                        [9.04, -17.0],
                        [9.62, -16.67],
                        [10.2, -16.32],
                        [10.76, -15.96],
                        [11.31, -15.57],
                        [11.85, -15.17],
                        [12.37, -14.75],
                        [12.88, -14.31],
                        [13.37, -13.85],
                        [13.85, -13.37],
                        [14.31, -12.88],
                        [14.75, -12.37],
                        [15.17, -11.85],
                        [15.69, -11.4],
                        [16.9, -11.4],
                        [18.24, -11.4],
                        [19.75, -11.4],
                        [21.44, -11.4],
                        [23.37, -11.4],
                        [24.48, -10.9],
                        [24.85, -10.04],
                        [25.18, -9.17],
                        [25.49, -8.28],
                        [25.76, -7.39],
                        [26.0, -6.48],
                        [26.21, -5.57],
                        [26.39, -4.65],
                        [26.54, -3.73],
                        [26.65, -2.8],
                        [26.73, -1.87],
                        [26.78, -0.94],
                        [26.8, -0.0],
                        [26.78, 0.94],
                        [26.73, 1.87],
                        [26.65, 2.8],
                        [26.54, 3.73],
                        [26.39, 4.65],
                        [26.21, 5.57],
                        [26.0, 6.48],
                        [25.76, 7.39],
                        [25.49, 8.28],
                        [25.18, 9.17],
                        [24.85, 10.04],
                        [24.48, 10.9],
                        [22.76, 11.1],
                        [20.88, 11.1],
                        [19.23, 11.1],
                        [17.76, 11.1],
                        [16.46, 11.1],
                        [15.57, 11.31],
                        [15.17, 11.85],
                        [14.75, 12.37],
                        [14.31, 12.88],
                        [13.85, 13.37],
                        [13.37, 13.85],
                        [12.88, 14.31],
                        [12.37, 14.75],
                        [11.85, 15.17],
                        [11.31, 15.57],
                        [10.76, 15.96],
                        [10.2, 16.32],
                        [9.62, 16.67],
                        [9.04, 17.0],
                        [8.44, 17.3],
                        [7.83, 17.59],
                        [7.21, 17.85],
                        [6.58, 18.09],
                        [5.95, 18.31],
                        [5.31, 18.5],
                        [4.66, 18.68],
                        [4.0, 18.83],
                        [3.34, 18.96],
                        [2.68, 19.06],
                        [2.01, 19.14],
                        [1.34, 19.2],
                        [0.67, 19.24],
                        [0.0, 19.25],
                        [-0.67, 19.24],
                        [-1.34, 19.2],
                        [-2.01, 19.14],
                        [-2.68, 19.06],
                        [-3.34, 18.96],
                        [-4.0, 18.83],
                        [-4.66, 18.68],
                        [-5.31, 18.5],
                        [-5.95, 18.31],
                        [-6.58, 18.09],
                        [-7.21, 17.85],
                        [-7.83, 17.59],
                        [-8.44, 17.3],
                        [-9.04, 17.0],
                        [-9.63, 16.67],
                        [-10.2, 16.32],
                        [-10.76, 15.96],
                        [-11.31, 15.57],
                        [-11.85, 15.17],
                        [-12.37, 14.75],
                        [-12.88, 14.31],
                        [-13.37, 13.85],
                        [-13.85, 13.37],
                        [-14.31, 12.88],
                        [-14.75, 12.37],
                        [-15.17, 11.85],
                        [-15.57, 11.31],
                        [-16.46, 11.1],
                        [-17.76, 11.1],
                        [-19.23, 11.1],
                        [-20.88, 11.1],
                        [-22.76, 11.1],
                        [-24.48, 10.9],
                        [-24.85, 10.04],
                        [-25.18, 9.17],
                        [-25.49, 8.28],
                        [-25.76, 7.39],
                        [-26.0, 6.48],
                        [-26.21, 5.57],
                        [-26.39, 4.65],
                        [-26.54, 3.73],
                        [-26.65, 2.8],
                        [-26.73, 1.87],
                        [-26.78, 0.94],
                        [-26.8, 0.0],
                        [-26.78, -0.94],
                        [-26.73, -1.87],
                        [-26.65, -2.8],
                        [-26.54, -3.73],
                        [-26.39, -4.65],
                        [-26.21, -5.57],
                        [-26.0, -6.48],
                        [-25.76, -7.39],
                        [-25.49, -8.28],
                        [-25.18, -9.17],
                        [-24.85, -10.04],
                        [-24.48, -10.9],
                        [-23.37, -11.4],
                        [-21.44, -11.4],
                        [-19.75, -11.4],
                        [-18.24, -11.4],
                        [-16.9, -11.4],
                        [-15.69, -11.4],
                        [-15.17, -11.85],
                        [-14.75, -12.37],
                        [-14.31, -12.88],
                        [-13.85, -13.37],
                        [-13.37, -13.85],
                        [-12.88, -14.31],
                        [-12.37, -14.75],
                        [-11.85, -15.17],
                        [-11.31, -15.57],
                        [-10.76, -15.96],
                        [-10.2, -16.32],
                        [-9.63, -16.67],
                        [-9.04, -17.0],
                        [-8.44, -17.3],
                        [-7.83, -17.59],
                        [-7.21, -17.85],
                        [-6.58, -18.09],
                        [-5.95, -18.31],
                        [-5.31, -18.5],
                        [-4.66, -18.68],
                        [-4.0, -18.83],
                        [-3.34, -18.96],
                        [-2.68, -19.06],
                        [-2.01, -19.14],
                        [-1.34, -19.2],
                        [-0.67, -19.24],
                    ]
                ],
                "h": 0.05,
                "colour": "#1b1b1c",
            },
            {"rz": [[29.15, 0.0], [33.3, 0.0], [33.3, 0.1], [29.15, 0.1], [29.15, 0.0]], "colour": "#050506"},
            {"cyl": [66.5, 0.05], "at": [0, 0, 5.1], "alpha": 0.06},
        ],
    },
)
P.part(
    "jog_display",
    "Jog wheel, colour display",
    "display",
    dict(w=T["F11593"].w, d=T["F11593"].h, h=est(0.1, "only its lit face is seen", 0.1)),
    look=dict(type="display", screen="jog", shape="round with side bands"),
    profile=dict(
        kind="solids",
        what="lit face behind the window",
        c="drw",
        src="M11",
        tol=0.15,
        base="9.45 above the top face, behind the window",
        solids=[dict(cyl=[38.5, 0.06], colour="#050505"), dict(box=[53.6, 22.5, 0.05], r=2, at=[0, -0.15, 0], colour="#050505")],
    ),
    material="TFT",
    colour="#050505",
    finish="lit picture under gloss",
    light=dict(colour="full colour picture", where="whole face"),
    detail=[
        "Left deck in the maker picture, performance page: key and pitch in the upper band, BPM in large figures, colour waveform with cue markers across the middle, a scale from -4 to 16 bars, the time left below, a white needle and a red cue marker.",
        "Right deck in the maker picture, artwork page: a round cover picture (use one of your own), white needle, cyan cue marker.",
    ],
    refs=[("M22", "performance page explained"), ("M25", "artwork page"), ("TOP", "both pages lit")],
    build=["Emissive image cut to the opening of the window."],
    maker_part="DWX4226",
    dims=dict(
        seems_below_surface=photo(
            5.45,
            "ANGLE+FRONT",
            "the lit picture matches in two solved views 9.45 and 9.5 mm above the panel (left and right jog)",
            0.4,
        ),
    ),
)
P.part(
    "jog_dish",
    "Sloping ring round the jog",
    "ring",
    dict(dia=T["F8953"].w, h=low(2.3, "depth at which its inner edge matched", 0.6)),
    dims=dict(inner_dia=T["F8952"].w),
    profile=dict(
        kind="revolve",
        rz=[[82.1, 2.3], [82.1, 1.9], [77.75, 0.3], [77.75, 0], [81.2, 0], [82.3, 1.2], [82.1, 2.3]],
        c="drw",
        src="M11",
        tol=0.3,
        base="its lowest edge, 2.3 mm below the deck field",
    ),
    look=dict(type="ring"),
    material="part of the upper case",
    colour="#101011",
    finish="smooth semi-gloss black: one side always mirrors a bright crescent",
    refs=[
        ("M11", "circles 164.2 and 155.5 mm"),
        ("ANGLE", "bright crescent beside the right jog"),
        ("TOP", "grey crescent and black gap"),
    ],
    build=[
        "Cone ring that falls 2 mm from the deck field to the gap round the wheel.",
        "Leave the gap between it and the wheel black.",
    ],
    unknown=["depth"],
)

# ---- keys -------------------------------------------------------------------------------------------------------------------
RED, AMBER, ORANGE, WHITE, BLUE, VIOLET, GREEN = "#ff1f1f", "#ffb52a", "#f5760f", "#f4f6f8", "#1f8fff", "#8a4be8", "#c0f200"
OFFC = "#c9ccce"  # unlit body of the clear keys
PRESS = lambda t=0.4: dict(kind="press", axis="z", travel_mm=est(t, "tact switch under the key", 0.3))
UNLIT = "Unlit, the body is milky clear and shows light grey, the print field stays black and the letters are off-white; all colour comes from the light."


def framed(id, name, outer, field, h, light, refs, maker, key_w, key_d, detail=(), **kw):
    """a clear key with a black print field: light edge all round, letters lit in the same colour"""
    a, b = T[outer], T[field]
    H_ = float(h)
    P.part(
        id,
        name,
        "button",
        dict(w=key_w, d=key_d, h=h, corner_r=tr(0.6, "corner of the lit edge", 0.2)),
        dims=dict(
            opening_w=a.w,
            opening_d=a.h,
            opening_corner_r=drw(1.1, "M11", f"{outer}.r"),
            field_w=b.w,
            field_d=b.h,
            top_bevel=rr(0.5, "edge chamfer on the rear picture", 0.15),
        ),
        profile=dict(
            kind="solids",
            what="clear body with a chamfered edge, black print field on top",
            c="drw",
            src="M11+REAR",
            tol=0.2,
            base="deck field; the body goes on down into the opening",
            solids=[
                dict(inset=[[0, -1.9], [0, H_ - 0.5], [0.5, H_]], w=float(key_w), d=float(key_d), r=0.6, colour=light, glow=0.75),
                dict(box=[float(b.w), float(b.h), 0.1], r=0.25, at=[0, 0, H_ - 0.04], colour="#0d0e10"),
            ],
        ),
        look=dict(type="button", style="framed", light=light, hole=dict(w=plain(a.w), d=plain(a.h))),
        material="clear plastic with a printed top",
        colour=f"{light} lit edge, #0d0e10 field, {OFFC} when off",
        finish="gloss",
        light=dict(colour=light, off=OFFC, where="edge all round and the letters; the field stays black"),
        motion=PRESS(),
        refs=refs,
        detail=[UNLIT] + list(detail),
        build=[
            "Rounded box with a 0.5 mm chamfer.",
            "Black print field a little smaller than the top.",
            "Letters and edge emissive.",
            "Opening in the panel 0.45 mm larger all round.",
        ],
        maker_part=maker,
        **kw,
    )


def disc_key(id, name, opening, disc, dia, h, light, refs, maker, body=None, **kw):
    """a round clear key with a black print disc on top"""
    H_, r = float(h), float(dia) / 2
    q = T[disc].dia
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(opening_dia=T[opening].dia, top_print_dia=q, top_bevel=low(0.45, "edge chamfer", 0.2)),
        profile=dict(
            kind="solids",
            what="clear round body, black print disc",
            c="drw",
            src="M11+TOP",
            tol=0.2,
            base="deck field",
            solids=[
                dict(rz=[[0, -1.9], [r, -1.9], [r, H_ - 0.45], [r - 0.45, H_], [0, H_]], colour=light, glow=0.75),
                dict(cyl=[float(q), 0.1], at=[0, 0, H_ - 0.04], colour="#0d0e10"),
            ],
        ),
        look=dict(type="button", style="round_icon", light=light, hole_dia=plain(T[opening].dia)),
        material="clear plastic with a printed top",
        colour=f"{light} lit edge, #0d0e10 disc, {OFFC} when off",
        finish="gloss",
        light=dict(colour=light, off=OFFC, where="side, edge and letters; the disc stays black"),
        motion=PRESS(),
        refs=refs,
        detail=[UNLIT],
        build=["Low cylinder with a chamfered edge.", "Black print disc on top.", "Letters and side emissive."],
        maker_part=maker,
        **kw,
    )


def metal_key(id, name, opening, top, dia, h, refs, maker, extra=(), **kw):
    """a black round key with a turned sheen on top"""
    H_, r, t = float(h), float(dia) / 2, float(T[top].dia) / 2
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(
            opening_dia=T[opening].dia,
            top_dia=T[top].dia,
            top_bevel=low(round(r - t, 2), "from the side to the flat top", 0.2),
            **kw.pop("dims", {}),
        ),
        profile=dict(
            kind="solids",
            what="black round key: side, bright bevel, turned top",
            c="drw",
            src="M11+TOP",
            tol=0.2,
            base="deck field",
            solids=[
                dict(rz=[[0, -1.9], [r, -1.9], [r, max(0.05, H_ - (r - t))], [t, H_], [0, H_]], colour="#141415", metal=True),
                dict(cyl=[round(2 * t - 0.1, 2), 0.06], at=[0, 0, H_ - 0.03], colour="#3a3a3c", metal=True),
            ]
            + list(extra),
        ),
        look=dict(type="button", style=kw.pop("style", "metal_round"), hole_dia=plain(T[opening].dia), cap_color="#1c1c1e"),
        material="plastic, printed with a turned metal look",
        colour=kw.pop("colour", "#1c1c1e"),
        finish="black, turned sheen on top, polished bevel",
        motion=PRESS(),
        refs=refs,
        build=["Low cylinder with a bevel.", "Radial anisotropic finish on the flat top.", "Black ring gap round it."]
        + kw.pop("build", []),
        maker_part=maker,
        **kw,
    )


def dish(id, name, outer, inner, deep, refs, what="dished ring in the deck field round the key", **kw):
    a, b, d_ = float(T[outer].dia) / 2, float(T[inner].dia) / 2, float(deep)
    P.part(
        id,
        name,
        "ring",
        dict(dia=T[outer].dia, h=d_ + deep * 0 + 0.3),
        dims=dict(opening_dia=T[outer].dia, inner_dia=T[inner].dia, depth=deep),
        profile=dict(
            kind="revolve",
            rz=[[a, d_ + 0.3], [a - 0.03, d_], [b, 0.3], [b, 0], [a, 0], [a + 0.1, 0.3], [a, d_ + 0.3]],
            c="drw",
            src="M11",
            tol=0.3,
            base="its lowest edge",
        ),
        look=dict(type="ring"),
        material="part of the upper case",
        colour="#151516",
        finish="smooth semi-gloss black",
        refs=refs,
        build=["Shallow cone ring from the outer to the inner circle, black hole inside for the key."],
        unknown=["depth"],
        detail=[what],
        **kw,
    )


A = "ANGLE"
KQ = photo(1.5, "ANGLE+FRONT", "the words on these keys lie 1.47 to 1.53 mm above the deck fields on both solved pictures", 0.06)
QW, QD = tr(18.45, "lit body"), tr(6.56, "lit body")
framed(
    "key_quantize",
    "Framed key, red (QUANTIZE, SLIP)",
    "F8499",
    "F259",
    KQ,
    RED,
    [("M11", "plan"), ("REAR", "height"), ("TOP", "lit"), (A, "red body and black field"), ("BAG", "switched off")],
    "DAC3430",
    QW,
    QD,
)
framed(
    "key_slip_reverse",
    "Framed key, red, wide (SLIP REVERSE)",
    "F8501",
    "F231",
    KQ,
    RED,
    [("M11", "plan"), ("REAR", "height"), ("TOP", "lit"), ("BAG", "switched off")],
    "DAC3359",
    tr(24.44, "lit body"),
    tr(6.55, "lit body"),
)
framed(
    "key_mode",
    "Pad mode key, violet (HOT CUE, PAD FX1)",
    "F8491",
    "F247",
    KQ,
    VIOLET,
    [("M11", "plan"), ("CPADS", "four mode keys lit"), ("FRONT", "side of the keys"), ("BAG", "switched off")],
    "DAC3434",
    tr(16.45, "lit body", 0.2),
    QD,
    detail=[
        "The light changes with the pad mode: the selected key is bright, the others are dim; the maker shows violet, SAMPLER brighter than the others."
    ],
)
framed(
    "key_mode_2",
    "Pad mode key, violet (BEAT JUMP, SAMPLER)",
    "F8489",
    "F208",
    KQ,
    VIOLET,
    [("M11", "plan"), ("CPAGE", "SAMPLER key lit"), ("CPADS", "four mode keys lit"), ("BAG", "switched off")],
    "DAC3435",
    tr(16.45, "lit body", 0.2),
    QD,
    same_as="key_mode",
)
framed(
    "key_hp_cue",
    "Framed key, orange (headphones CUE, master CUE)",
    "F8547",
    "F8546",
    KQ,
    ORANGE,
    [("M11", "plan"), ("REAR", "height"), ("TOP", "lit"), ("VMIX", "lit, from above"), ("BAG", "switched off")],
    "DAC3219",
    tr(24.7, "lit body", 0.2),
    tr(6.7, "lit body", 0.2),
)
P.part(
    "key_page",
    "PAGE key (left or right half of a pair)",
    "button",
    dict(w=tr(10.3, "lit body", 0.2), d=tr(6.56, "lit body"), h=KQ, corner_r=tr(0.6, "corner of the lit edge", 0.2)),
    dims=dict(
        opening_w=est(10.9, "half of the common opening of 25.4 mm, less the well in the middle", 0.5),
        opening_d=T["F8487"].h,
        common_opening_w=T["F8487"].w,
        field_w=T["F164"].w,
        field_d=T["F164"].h,
        gap_between_keys=tr(4.2, "black well between the two keys", 0.3),
        top_bevel=low(0.5, "edge chamfer", 0.15),
    ),
    profile=dict(
        kind="solids",
        what="clear body, black field",
        c="drw",
        src="M11+TOP",
        tol=0.2,
        base="deck field",
        solids=[
            dict(inset=[[0, -1.9], [0, 1.0], [0.5, 1.5]], w=10.3, d=6.56, r=0.6, colour=RED, glow=0.75),
            dict(box=[7.7, 4.2, 0.1], r=0.25, at=[0, 0, 1.46], colour="#0d0e10"),
        ],
    ),
    look=dict(type="button", style="framed", light=RED),
    material="clear plastic with a printed top",
    colour=f"{RED} lit edge, #0d0e10 field, {OFFC} when off",
    finish="gloss",
    light=dict(colour=RED, off=OFFC, where="edge all round and the arrow"),
    motion=PRESS(),
    refs=[("M11", "plan"), ("CPAGE", "both keys close"), ("CTEMPO", "both keys close"), ("BAG", "switched off")],
    detail=[
        "Both keys sit in one opening 25.4 mm wide; the bridge between them is a black well whose floor slopes up light grey toward the player.",
        UNLIT,
    ],
    build=["As the mode keys, 10.3 mm wide."],
    maker_part="DAC3436",
)
disc_key(
    "key_beat_sync",
    "BEAT SYNC key, white",
    "F8623",
    "F175",
    tr(10.65, "lit body", 0.2),
    KQ,
    WHITE,
    [("M11", "plan"), (A, "white body beside the jog"), ("TOP", "from above"), ("BAG", "switched off")],
    "DAC3369",
)
disc_key(
    "key_key_sync",
    "KEY SYNC key, blue",
    "F8622",
    "F186",
    tr(10.6, "lit body", 0.2),
    KQ,
    BLUE,
    [("M11", "plan"), (A, "blue body beside the jog"), ("TOP", "from above"), ("BAG", "switched off")],
    "DAC3432",
)
metal_key(
    "key_tempo_range",
    "TEMPO RANGE key",
    "F8621",
    "F8550",
    tr(8.55, "foot of the bevel", 0.2),
    low(1.0),
    [("M11", "plan"), (A, "key close"), ("BAG", "real unit")],
    "DAC3146",
)
metal_key(
    "key_master_tempo",
    "MASTER TEMPO key with a red lamp",
    "F8620",
    "F8549",
    tr(8.55, "foot of the bevel", 0.2),
    low(1.0),
    [("M11", "plan"), (A, "key with its lit dot"), ("BAG", "real unit")],
    "DAC3146",
    extra=[dict(cyl=[2.6, 0.1], at=[0, 0, 0.95], colour="#ff4a4a", glow=1.0)],
    dims=dict(lamp_dia=T["F8548"].dia),
    style="metal_round lamp",
    light=dict(colour="#ff3b3b", off="#5a1010", where="round dot 2.6 mm wide in the middle"),
)
metal_key(
    "key_call",
    "CUE/LOOP CALL key",
    "F10556",
    "F10557",
    tr(8.6, "foot of the bevel", 0.3),
    low(1.0),
    [("M11", "plan"), (A, "two keys close"), ("BAG", "real unit")],
    "DAC3020",
)
P.part(
    "key_delete",
    "DELETE key",
    "button",
    dict(dia=T["F10473"].dia, h=low(0.6, tol=0.4)),
    dims=dict(hole_dia=T["F10473"].dia, dish_dia=T["F10471"].dia),
    profile=dict(
        kind="revolve",
        rz=[[0, -1.9], [4.5, -1.9], [4.5, 0.3], [4.2, 0.55], [3.6, 0.6], [0, 0.15]],
        c="drw",
        src="M11",
        tol=0.3,
        base="deck field",
    ),
    look=dict(type="button", style="rubber round", cap_color="#111112"),
    material="black plastic",
    colour="#111112",
    finish="semi-gloss, dished top",
    motion=PRESS(),
    refs=[("M11", "plan: key and dished ring"), (A, "dished key and its ring"), ("BAG", "real unit")],
    build=["Low cylinder with a dished top, standing in a dished ring 12.0 mm wide."],
    maker_part="DAC3021",
)
P.part(
    "key_memory",
    "MEMORY key",
    "button",
    dict(dia=T["F10552"].dia, h=low(0.9, tol=0.4)),
    dims=dict(opening_dia=T["F10550"].dia),
    profile=dict(
        kind="revolve",
        rz=[[0, -1.9], [3.975, -1.9], [3.975, 0.5], [3.6, 0.8], [2.6, 0.9], [0, 0.7]],
        c="drw",
        src="M11",
        tol=0.3,
        base="deck field",
    ),
    look=dict(type="button", style="rubber round", cap_color="#111112"),
    material="black plastic",
    colour="#111112",
    finish="semi-gloss, slightly dished top",
    motion=PRESS(),
    refs=[("M11", "plan"), (A, "key at the rear right"), ("BAG", "real unit")],
    build=["Low cylinder with a rounded edge."],
    maker_part="DAC2845",
)
P.part(
    "key_loop",
    "LOOP IN and LOOP OUT key",
    "button",
    dict(dia=tr(12.78, "lit body"), h=rr(1.85, "top of the dome")),
    dims=dict(hole_dia=T["F10549"].dia, dish_dia=T["F10547"].dia),
    profile=dict(
        kind="revolve",
        rz=[[0, -1.9], [6.39, -1.9], [6.39, 0.55], [6.1, 1.05], [5.2, 1.45], [3.2, 1.75], [0, 1.85]],
        c="photo",
        src="TOP+REAR",
        tol=0.25,
        base="deck field",
    ),
    look=dict(type="button", style="round_glow", light=AMBER, cap_color="#e9e6de"),
    material="milky plastic",
    colour="#ffc22e lit, #e9e6de when off",
    finish="satin dome",
    light=dict(colour="#ffbf2b", off="#e9e6de", where="the whole key"),
    motion=PRESS(),
    refs=[("M11", "plan with the dished ring"), ("REAR", "height"), (A, "lit dome"), ("BAG", "switched off: milky white")],
    detail=["The whole key lights amber; unlit it is milky white.", "It stands in a dished black ring 16.7 mm wide."],
    build=["Turned dome.", "Dished ring round it."],
    maker_part="DAC3074",
)
P.part(
    "key_reloop",
    "RELOOP/EXIT key",
    "button",
    dict(dia=tr(8.55, "lit body"), h=low(1.4)),
    dims=dict(hole_dia=T["F10543"].dia, dish_dia=T["F10540"].dia, disc_dia=T["F10542"].dia, dot_dia=T["F10541"].dia),
    profile=dict(
        kind="solids",
        what="clear ring body, black cap, clear dot in the middle",
        c="drw",
        src="M11+TOP",
        tol=0.25,
        base="deck field",
        solids=[
            dict(rz=[[0, -1.9], [4.275, -1.9], [4.275, 0.95], [3.85, 1.35], [0, 1.4]], colour=AMBER, glow=0.75),
            dict(cyl=[6.5, 0.12], at=[0, 0, 1.33], colour="#121214"),
            dict(cyl=[2.5, 0.12], at=[0, 0, 1.37], colour="#ffd24a", glow=1.0),
        ],
    ),
    look=dict(type="button", style="round_icon", light=AMBER),
    material="clear plastic with a black printed cap",
    colour="#ffb52a ring and dot, #121214 cap, #c9ccce when off",
    finish="gloss",
    light=dict(colour=AMBER, off=OFFC, where="outer ring and the dot"),
    motion=PRESS(),
    refs=[("M11", "four circles"), (A, "ring and dot lit"), ("TOP", "from above"), ("BAG", "switched off")],
    build=["Low cylinder with a black disc and a lit dot.", "Dished ring round it."],
    maker_part="DAC2875",
)
dish(
    "dish_loop",
    "Dished ring round LOOP IN and OUT",
    "F10547",
    "F10549",
    low(0.9, "depth of the dish", 0.4),
    [("M11", "two circles"), (A, "ring round the amber keys")],
    maker_part="DNK6813",
)
dish(
    "dish_small",
    "Dished ring round RELOOP and DELETE",
    "F10540",
    "F10543",
    low(0.8, "depth of the dish", 0.4),
    [("M11", "two circles"), (A, "ring round DELETE")],
    maker_part="DNK6813",
)
P.part(
    "key_transport",
    "CUE and PLAY/PAUSE key",
    "button",
    dict(dia=tr(27.3, "foot of the bevel", 0.3), h=low(2.2)),
    dims=dict(
        opening_dia=T["F8728"].dia,
        face_dia=tr(25.4, "spun face", 0.2),
        drawn_inner_dia=T["F8618"].dia,
        white_ring_outer_dia=tr(33.35, "white line round the opening"),
        white_ring_inner_dia=tr(31.9, "white line round the opening"),
        top_bevel=low(0.95, "bright bevel", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="black key with a bright bevel and a spun face, slightly dished",
        c="drw",
        src="M11+TOP",
        tol=0.3,
        base="deck field",
        solids=[
            dict(rz=[[0, -1.9], [13.65, -1.9], [13.65, 1.2], [12.7, 2.15], [12.4, 2.2], [0, 1.9]], colour="#161617", metal=True)
        ],
    ),
    look=dict(type="button", style="transport metal_bezel", cap_color="#2a2a2c"),
    material="plastic with a spun metal-look face, clear letters",
    colour="#2a2a2c",
    finish="spun black face with bright fan highlights, polished bevel",
    motion=PRESS(0.5),
    light=dict(colour="CUE orange, PLAY/PAUSE yellow-green", off="#c8c8c6", where="only the letters"),
    refs=[("M11", "plan"), ("FRONT", "PLAY key at an angle"), ("CDECK", "both keys from above"), ("BAG", "real unit")],
    detail=[
        "A white line 0.7 mm wide is printed round the opening.",
        "Between the line and the key the opening is black and 1.9 mm wide.",
        "The word CUE lights orange, the play/pause sign yellow-green.",
    ],
    build=["Low cylinder, 1 mm polished bevel, shallow dish.", "Emissive letters.", "White ring printed on the deck."],
    maker_part="DAC3433",
)
P.part(
    "key_shift",
    "SHIFT key",
    "button",
    dict(
        w=tr(14.4, "black key in its opening", 0.3),
        d=tr(6.5, "black key in its opening", 0.3),
        h=low(1.9, tol=0.5),
        corner_r=est(0.5, "small round corners on the top picture", 0.2),
    ),
    dims=dict(
        hole_w=T["F8484"].w,
        hole_d=T["F8484"].h,
        frame_print_w=T["F7307"].w,
        frame_print_d=T["F7307"].h,
        top_bevel=low(0.7, "sloping edge", 0.3),
    ),
    profile=dict(
        kind="inset", inset=[[0, 0], [0, 1.1], [0.8, 1.9]], c="photo", src="TOP+ANGLE", tol=0.4, base="floor of the well"
    ),
    look=dict(type="button", style="rubber", cap_color="#1b1b1c"),
    material="black plastic",
    colour="#1b1b1c",
    finish="satin black",
    motion=PRESS(),
    refs=[
        ("M11", "opening, well and white frame"),
        ("TOP", "key in its well from above"),
        (A, "key of the right deck"),
        ("BAG", "real unit"),
    ],
    build=["Rounded box with sloping edges in its own shallow well.", "White printed frame with the word SHIFT on top."],
    maker_part="DAC3288",
)
P.part(
    "key_search",
    "SEARCH key (back or forward)",
    "button",
    dict(dia=T["F8"].dia, h=low(1.7, tol=0.5)),
    dims=dict(top_dia=tr(10.2, "inside the bevel", 0.3), top_bevel=low(0.6, "bright bevel", 0.3)),
    profile=dict(
        kind="solids",
        what="black round key with a turned top",
        c="drw",
        src="M11+TOP",
        tol=0.3,
        base="floor of the well",
        solids=[
            dict(rz=[[0, 0], [5.79, 0], [5.79, 1.05], [5.1, 1.65], [0, 1.7]], colour="#161617", metal=True),
            dict(cyl=[10.0, 0.06], at=[0, 0, 1.66], colour="#3a3a3c", metal=True),
        ],
    ),
    look=dict(type="button", style="metal_round", cap_color="#1c1c1e"),
    material="plastic, printed with a turned metal look",
    colour="#1c1c1e",
    finish="black, turned sheen, polished bevel",
    motion=PRESS(),
    refs=[("M11", "two keys in one oblong well"), ("TOP", "both keys from above"), ("BAG", "real unit")],
    build=["Low cylinder with a bevel.", "White double arrow on top."],
    maker_part="DAC3363",
)


def well(id, name, w, d, r, deep, slope, refs, at_dims=None, hole=None, colour="#0c0c0d", finish="satin black", sheet=None, **kw):
    """a shallow recess in the panel with sloping edges; its floor is the piece's lowest level"""
    W_, D_, e = float(w), float(d), float(deep)
    solids = [
        dict(xy=box_pts(W_ + 0.6, D_ + 0.6, r + 0.3), h=round(e + 0.35, 2), at=[0, 0, 0]),
        dict(inset=[[slope, 0.35], [0, e + 0.35], [0, e + 3]], w=W_, d=D_, r=r, cut=True),
    ]
    if hole:
        solids.append(dict(box=[hole[0], hole[1], 9], r=hole[2], at=[hole[3] if len(hole) > 3 else 0, 0, -1], cut=True))
    if sheet:
        solids.append(sheet)
    P.part(
        id,
        name,
        "bezel",
        dict(w=w, d=d, h=round(e + 0.35, 2) + deep * 0),
        dims=dict(
            opening_w=w,
            opening_d=d,
            opening_corner_r=r,
            depth=deep,
            edge_slope_w=slope if isinstance(slope, Num) else drw(slope, "M11", "between the two outlines"),
            **(at_dims or {}),
        ),
        profile=dict(
            kind="solids",
            what="shallow tray with sloping edges",
            c="drw",
            src="M11",
            tol=0.3,
            base="underside; the floor lies 0.35 mm above it",
            solids=plain(solids),
        ),
        look=dict(type="bezel"),
        material=kw.pop("material", "part of the panel"),
        colour=colour,
        finish=finish,
        refs=refs,
        build=["Sink the outline into the panel, slope the edges, black floor."] + kw.pop("build", []),
        **kw,
    )


well(
    "well_shift",
    "Well round SHIFT",
    drw(21.6, "M11", "F8475 to F8479"),
    drw(11.6, "M11", "F8475 to F8479"),
    1.75,
    low(1.2, "depth of the floor", 0.5),
    0.75,
    [("M11", "outline"), ("TOP", "black well, light edge at the right and front"), (A, "well of the right deck")],
    hole=(15.4, 7.4, 0.9),
    unknown=["depth"],
    maker_part="DNK6813",
)
well(
    "well_search",
    "Oblong well round both SEARCH keys",
    drw(29.6, "M11", "outer outline"),
    drw(13.6, "M11", "outer outline"),
    6.75,
    low(1.2, "depth of the floor", 0.5),
    0.85,
    [("M11", "two oblong outlines"), ("TOP", "black well, light edge at the right and front")],
    unknown=["depth"],
    detail=["Each key has its own round opening of about 12.4 mm in the floor."],
    maker_part="DNK6813",
)
well(
    "well_tempo",
    "Well of the TEMPO slider",
    drw(21.7, "M11", "outer outline"),
    drw(125.7, "M11", "outer outline"),
    2.25,
    low(1.9, "depth of the floor", 0.5),
    0.9,
    [("M11", "two outlines"), (A, "well of the right deck, close"), ("TOP", "from above")],
    unknown=["depth"],
    detail=["Its sloping edges mirror a bright line at one side."],
    maker_part="DNK6813",
)
P.part(
    "slide_sheet",
    "Scale sheet of the TEMPO slider",
    "strip",
    dict(w=T["F8504"].w, d=T["F8504"].h, h=est(0.25, "thin printed sheet", 0.15)),
    dims=dict(
        corner_r=drw(1.51, "M11", "F8504.r"),
        slot_w=drw(2.0, "M11", "F8427"),
        slot_y0=drw(193.8, "M11", "F8427"),
        slot_y1=drw(300.2, "M11", "F8428"),
        major_line_w=T["F7265"].w,
        major_line_h=T["F7265"].h,
        minor_line_w=drw(16.0, "M11", "every 2 mm", 0.1),
        minor_line_h=drw(0.2, "M11", "every 2 mm", 0.05),
    ),
    profile=dict(
        kind="solids",
        what="thin sheet with the slot",
        c="drw",
        src="M11",
        tol=0.15,
        base="floor of the well",
        solids=[
            dict(xy=box_pts(19.9, 123.85, 1.51), h=0.25, colour="#2b2b2c"),
            dict(box=[2.0, 106.4, 4], r=0.4, at=[0, 0, -2], cut=True),
        ],
    ),
    look=dict(type="strip"),
    material="printed plastic sheet",
    colour="#2b2b2c",
    finish="matt dark grey, white lines, black slot",
    printed="11 long and 40 short lines in steps of 2 mm, the word TEMPO at the front end",
    refs=[
        ("M11", "all lines"),
        (A, "scale close"),
        ("CTEMPO", "part of the scale"),
        ("S1", "reference 22, the sheet on its own"),
    ],
    build=["Thin sheet on the floor of the well.", "Slot 2.0 mm wide, black below.", "White lines from the print list."],
    maker_part="DAH2404",
)
CAPT = [
    [-10.0, 0],
    [-10.0, 1.2],
    [-9.6, 1.55],
    [-7.2, 1.95],
    [-5.4, 2.9],
    [-4.1, 4.4],
    [-3.5, 6.2],
    [-3.4, 7.7],
    [-2.9, 8.2],
    [2.9, 8.2],
    [3.4, 7.7],
    [3.5, 6.2],
    [4.1, 4.4],
    [5.4, 2.9],
    [7.2, 1.95],
    [9.6, 1.55],
    [10.0, 1.2],
    [10.0, 0],
]
P.part(
    "tempo_cap",
    "TEMPO slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(18.0, "M11", "outline of the cap"),
            d=drw(20.0, "M11", "outline of the cap"),
            h=rr(8.2, "above the rim", 0.25),
            color="#141415",
            finish="satin",
            line=True,
            line_color="#ececec",
        )
    ),
    dims=dict(
        ridge_d=drw(7.0, "M11", "two lines across the cap"),
        line_w=T["F11031"].w,
        line_d=T["F11031"].h,
        line_h=est(0.15, "the white line is a thin insert", 0.1),
        base_above_panel=est(0.0, "the lips reach down to about the panel level", 0.5),
        lip_h=low(1.5, "thickness of the thin front lip", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="saddle: seen from the side a high ridge with hollow flanks running out into thin lips",
        c="drw",
        src="M11+REAR+ANGLE",
        tol=0.4,
        base="level of the deck field",
        solids=[
            dict(pts=CAPT, d=18.0, turn=90, within=dict(pts=[[-9.0, 0], [-8.35, 8.2], [8.35, 8.2], [9.0, 0]], d=30)),
            dict(box=[17.0, 1.0, 0.2], r=0.25, at=[0, 0, 8.08], colour="#ececec"),
        ],
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#141415",
    finish="satin black, white line",
    motion=dict(kind="slide", axis="y", travel_mm=drw(100.0, "M11", "first to last line of the scale", 0.2)),
    refs=[("M11", "plan with ridge and line"), (A, "cap in its slot, close"), ("REAR", "height"), ("BAG", "real unit")],
    detail=[
        "A ridge 7 mm wide stands across the cap; both flanks are hollow curves that run out into thin lips.",
        "White line 17.0 x 1.0 mm on top of the ridge.",
    ],
    build=[
        "Pull the saddle outline across the width.",
        "Taper the two ends slightly.",
        "Round the edges 0.4 mm.",
        "White line on the ridge.",
    ],
    maker_part="DNK5981",
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=tr(24.6, "lit body", 0.2), d=tr(24.6, "lit body", 0.2), h=low(2.6), corner_r=tr(1.4, "corner of the pad", 0.3)),
    dims=dict(
        opening_w=T["F8960"].w,
        opening_d=T["F8960"].h,
        opening_corner_r=T["F8960"].r,
        top_w=T["F8959"].w,
        top_d=T["F8959"].h,
        top_bevel=low(1.0, "sloping edge", 0.3),
        pitch_x=drw(30.0, "M11", "pad to pad", 0.1),
        pitch_y=drw(30.08, "M11", "row to row", 0.1),
    ),
    profile=dict(
        kind="inset", inset=[[0, -1.9], [0, 1.6], [0.5, 2.2], [1.3, 2.6]], c="photo", src="TOP+FRONT", tol=0.4, base="deck field"
    ),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#64d3e3", light="rgb"),
    material="translucent silicone rubber",
    colour="#64d3e3 as lit in the maker picture, #d9dcdd when off",
    finish="soft matt",
    light=dict(colour="any colour, one per pad", off="#d9dcdd", where="the whole pad glows, brighter in the middle"),
    motion=PRESS(1.0),
    refs=[
        ("M11", "plan of 8 pads"),
        ("CPADS", "eight pads lit"),
        ("FRONT", "sides of the front row"),
        ("BAG", "switched off: whitish"),
    ],
    detail=["The pad has a flat top of 22 mm and a sloping, rounded edge.", "All eight pads of a deck are one rubber sheet."],
    build=["Rounded box with a sloping edge.", "Emissive whole body, a little brighter in the middle."],
    maker_part="DEB2035",
)

# ---- knobs ------------------------------------------------------------------------------------------------------------------
LINE = "A white line runs from the middle of the top over the edge and down the side to the skirt."


def knob(
    id,
    name,
    circle,
    top_d,
    valley_d,
    foot_d,
    h,
    line_h,
    rz,
    half,
    first,
    zf,
    line_w,
    refs,
    maker,
    colour="#121213",
    finish="satin black, rubber-like",
    metal=None,
    range_deg=300,
    detail=(),
    tag=None,
    h_src="REAR",
    **kw,
):
    """circle: the skirt in the drawing; rz: side outline; half: half the width of a flute in degrees; first: angle of the first flute"""
    a = T[circle]
    tp_, va, fo = (drw(v, "M11", "plan of the flutes", 0.1) for v in (top_d, valley_d, foot_d))
    r_edge = max(r for r, z in rz)
    P.part(
        id,
        name,
        "knob",
        dict(dia=drw(top_d, "M11", "ridges of the flutes at the top", 0.1), skirt_dia=a.dia, h=h, top_dia=tp_),
        dims=dict(
            valley_dia_top=va,
            foot_dia=fo,
            flute_count=drw(12, "M11", "counted", 0),
            flute_pitch_deg=drw(30, "M11", "360 / 12", 0.1),
            flute_half_width_deg=drw(half, "M11", "from the middle of a flute to its edge", 0.5),
            first_flute_deg=drw(first, "M11", "from the white line, clockwise", 1),
            pointer_w=drw(line_w, "M11", "plan", 0.08),
            pointer_len=drw(round(top_d / 2 + 0.6, 2), "M11", "on the top", 0.2),
            pointer_rises_above_cap=rr(round(float(line_h) - float(h), 2), "line above the cap", 0.15),
            knob_underside_above_panel=rr(1.15, "the skirt floats above the panel", 0.2),
        ),
        profile=dict(
            kind="solids",
            what="turned body with skirt, 12 flutes, white line",
            c="photo",
            src=f"{h_src}+M11",
            tol=0.2,
            base="deck field",
            solids=fluted(
                rz,
                12,
                top_d / 2,
                valley_d / 2,
                half,
                zf,
                float(h),
                first,
                (foot_d - top_d) / 2 / (float(h) - zf),
                pointer=(line_w, -0.6, top_d / 2 - 0.05, foot_d / 2 + 0.35, zf - 0.4, float(line_h) - float(h)),
                metal_top=metal,
            ),
        ),
        look=dict(type="knob", style="knob_pointer fluted", cap_color=colour, body_color=colour, ribs=12),
        material="plastic with a soft coat",
        colour=colour,
        finish=finish,
        motion=dict(kind="rotate", axis="z", range_deg=drw(range_deg, "M11", "end marks of the printed scale", 2)),
        mount="push fit on a D-shaft",
        refs=refs,
        detail=[LINE] + list(detail),
        build=[
            "Revolve the side outline.",
            "12 shallow round flutes that end above the skirt.",
            "White line as a raised rib.",
            "Leave about 1 mm air under the skirt.",
        ],
        maker_part=maker,
        unknown=["shaft bore"],
        **kw,
    )


knob(
    "knob_eq",
    "EQ knob (HI, MID, LOW)",
    "F10332",
    11.44,
    10.72,
    13.3,
    rr(19.75, "cap", 0.15),
    rr(20.2, "white line", 0.15),
    [
        [7.6, 1.15],
        [8.0, 1.25],
        [8.0, 2.35],
        [6.75, 2.8],
        [6.45, 4.4],
        [6.1, 10.6],
        [5.85, 16.2],
        [5.72, 19.1],
        [5.45, 19.6],
        [5.2, 19.75],
        [0, 19.75],
    ],
    9.7,
    0,
    3.4,
    1.2,
    [
        ("M11", "plan"),
        ("REAR", "side outline, tallest knob of the unit"),
        ("ANGLE", "six knobs at an angle"),
        ("BAG", "real unit"),
    ],
    "DAA1361",
    detail=["It is the tallest piece of the unit: the line ends 69.55 mm above the desk (published 69.7)."],
)
knob(
    "knob_std",
    "Level knob (AUX TRIM, SAMPLER, MASTER, BOOTH, headphones MIXING and LEVEL)",
    "F9867",
    12.04,
    11.34,
    13.58,
    rr(16.0, "cap", 0.15),
    rr(16.5, "white line", 0.15),
    [
        [7.65, 1.15],
        [8.03, 1.25],
        [8.03, 2.35],
        [6.95, 2.75],
        [6.75, 4.05],
        [6.35, 9.0],
        [6.02, 15.2],
        [5.8, 15.8],
        [5.55, 16.0],
        [0, 16.0],
    ],
    9.7,
    0,
    3.4,
    1.2,
    [("M11", "plan"), ("REAR", "side outline"), ("ANGLE", "MASTER LEVEL and BOOTH LEVEL"), ("BAG", "real unit")],
    "DAA1360",
)
knob(
    "knob_depth",
    "BEAT FX LEVEL/DEPTH knob",
    "F11331",
    12.04,
    11.34,
    13.58,
    low(16.0, tol=0.4),
    low(16.5, tol=0.4),
    [
        [7.65, 1.15],
        [8.03, 1.25],
        [8.03, 2.35],
        [6.95, 2.75],
        [6.75, 4.05],
        [6.35, 9.0],
        [6.02, 15.2],
        [5.8, 15.8],
        [5.55, 16.0],
        [0, 16.0],
    ],
    9.7,
    0,
    3.4,
    1.2,
    [("M11", "plan"), ("ANGLE", "knob above ON/OFF"), ("CFX", "BEAT FX strip")],
    "DAA1368",
    h_src="ANGLE",
    same_as="knob_std",
)
knob(
    "knob_trim",
    "TRIM knob, light grey",
    "F10427",
    9.5,
    8.86,
    10.86,
    rr(17.65, "cap", 0.15),
    rr(18.05, "white line", 0.15),
    [
        [6.6, 1.15],
        [7.0, 1.25],
        [7.0, 2.4],
        [5.65, 2.9],
        [5.4, 4.2],
        [5.13, 10.65],
        [4.9, 15.2],
        [4.75, 17.15],
        [4.5, 17.5],
        [4.3, 17.65],
        [0, 17.65],
    ],
    6.2,
    0,
    3.6,
    1.0,
    [("M11", "plan"), ("REAR", "side outline"), ("ANGLE", "grey knob above each EQ"), ("BAG", "real unit: light grey")],
    "DAA1441",
    colour="#8c8d8f",
    finish="light grey, satin",
    detail=["Its body is light grey, not black."],
)
MICRZ = [
    [6.2, 1.15],
    [6.53, 1.25],
    [6.53, 2.3],
    [4.75, 3.0],
    [4.58, 3.65],
    [4.47, 5.15],
    [4.28, 8.15],
    [4.1, 11.15],
    [3.85, 15.65],
    [3.77, 17.15],
    [3.5, 17.55],
    [3.4, 17.65],
    [0, 17.65],
]
knob(
    "knob_mic_level",
    "MIC LEVEL knob, light grey with a metal top",
    "F9191",
    7.54,
    6.5,
    8.9,
    rr(17.65, "cap", 0.15),
    rr(18.05, "white line", 0.15),
    MICRZ,
    6.4,
    15,
    4.9,
    0.84,
    [("M11", "plan"), ("REAR", "side outline"), ("ANGLE", "four slim knobs"), ("BAG", "real unit: light grey")],
    "DAA1395",
    colour="#9b9c9e",
    finish="light grey, satin; top turned metal look",
    metal=3.2,
    detail=["Light grey body, bright turned top."],
)
knob(
    "knob_mic_eq",
    "MIC HI and MIC LOW knob, black with a metal top",
    "F9371",
    7.54,
    6.5,
    8.9,
    rr(17.65, "cap", 0.15),
    rr(18.05, "white line", 0.15),
    MICRZ,
    6.4,
    15,
    4.9,
    0.84,
    [("M11", "plan"), ("REAR", "side outline"), ("ANGLE", "four slim knobs"), ("BAG", "real unit")],
    "DAA1396",
    metal=3.2,
    same_as="knob_mic_level",
    detail=["The same shape as the MIC LEVEL knob, black."],
)
P.part(
    "knob_color",
    "SOUND COLOR FX knob, sides lit",
    "knob",
    dict(dia=tr(14.1, "widest at the foot", 0.2), h=rr(17.1, "cap", 0.2), top_dia=rr(12.5, "just below the top edge", 0.3)),
    dims=dict(
        disc_dia=tr(11.0, "turned disc on top", 0.3),
        dia_middle=rr(13.1, "10.65 mm above the panel", 0.3),
        dia_low=rr(13.5, "5.5 mm above the panel", 0.3),
        flute_count=drw(12, "M11", "counted", 0),
        pointer_w=tr(1.75, "white line", 0.15),
        pointer_len=tr(8.4, "from 0.6 mm in front of the middle to the rear edge", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="turned body without a skirt, 12 flutes",
        c="photo",
        src="REAR+TOP",
        tol=0.3,
        base="deck field",
        solids=fluted(
            [[6.9, 0.6], [7.05, 0.8], [6.75, 5.5], [6.55, 10.65], [6.25, 16.4], [5.9, 17.0], [5.6, 17.1], [0, 17.1]],
            12,
            6.25,
            5.85,
            10.5,
            0.4,
            17.1,
            0,
            0.045,
            pointer=(1.75, -0.6, 6.2, 6.95, 2.0, 0.3),
            metal_top=5.5,
        ),
    ),
    look=dict(type="knob", style="knob_pointer fluted", light="#ff8a1c", cap_color="#2c2c2e", body_color="#1a1a1b", ribs=12),
    material="translucent smoked plastic, black turned disc on top",
    colour="#1a1a1b",
    finish="gloss sides, turned metal look on top",
    light=dict(colour="#ff8a1c", off="#1a1a1b", where="the sides glow while a color effect is on; dark in all maker pictures"),
    motion=dict(kind="rotate", axis="z", range_deg=drw(293, "M11", "ends of the printed arcs", 3), detent="middle"),
    mount="push fit on a D-shaft",
    refs=[
        ("M11", "plan with flutes"),
        ("REAR", "side outline"),
        ("TOP", "from above, close"),
        ("ANGLE", "both knobs"),
        ("S8", "part numbers on the top view"),
    ],
    detail=[LINE, "No skirt: the flutes run down to the panel."],
    build=["Revolve the outline.", "12 flutes from top to bottom.", "Turned disc 11 mm wide on top.", "White line 1.75 mm wide."],
    unknown=["colour of the glow: no picture shows it lit; the lamp colour is named in the parts list only"],
    maker_part="DAA1366",
)
P.part(
    "knob_jog_adjust",
    "JOG ADJUST knob",
    "knob",
    dict(
        dia=drw(12.52, "M11", "foot"), h=rr(6.25, "cap above the panel", 0.15), top_dia=drw(11.5, "M11", "ridges at the top", 0.1)
    ),
    dims=dict(
        opening_dia=T["F9569"].dia,
        valley_dia_top=drw(10.8, "M11", "plan", 0.1),
        flute_count=drw(12, "M11", "counted", 0),
        pointer_w=drw(1.0, "M11", "plan", 0.1),
        pointer_len=drw(7.6, "M11", "from the middle over the edge", 0.3),
        pointer_rises_above_cap=rr(0.5, "white line above the cap", 0.15),
    ),
    profile=dict(
        kind="solids",
        what="low turned knob, 12 flutes, sunk into a round hole",
        c="drw",
        src="M11+REAR",
        tol=0.2,
        base="deck field",
        solids=fluted(
            [[6.2, -2.0], [6.26, 0], [6.0, 5.2], [5.75, 5.95], [5.5, 6.25], [0, 6.25]],
            12,
            5.75,
            5.4,
            9.8,
            -2.0,
            6.25,
            0,
            0.04,
            pointer=(1.0, -0.5, 5.75, 6.4, 0.4, 0.5),
            metal_top=5.2,
        ),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2c2c2e", body_color="#121213", ribs=12),
    material="plastic",
    colour="#121213",
    finish="satin black, turned metal look on top, white line",
    motion=dict(kind="rotate", axis="z", range_deg=drw(288, "M11", "end marks of the printed scale", 2)),
    refs=[("M11", "plan"), ("CJOGADJ", "knob and scale from above"), ("ANGLE", "knob of the right deck"), ("REAR", "height")],
    detail=[LINE, "It stands in a round black hole 16.0 mm wide."],
    build=["Revolve the outline.", "12 flutes.", "Black ring gap round it."],
    maker_part="DAA1326",
)
P.part(
    "browse_dial",
    "Rotary selector (browse and push)",
    "encoder",
    dict(dia=drw(19.0, "M11", "F8595"), h=rr(12.6, "top", 0.2), top_dia=drw(15.02, "M11", "F8594"), ring_dia=T["F8605"].dia),
    dims=dict(
        body_dia=rr(18.4, "side", 0.3),
        chamfer_h0=rr(10.9, "start of the sloping edge", 0.3),
        ridge_dia=drw(17.58, "M11", "flutes", 0.1),
        valley_dia=drw(16.68, "M11", "flutes", 0.1),
        flute_count=drw(12, "M11", "counted", 0),
    ),
    profile=dict(
        kind="solids",
        what="wide turned dial with 12 flutes and a sloping top edge",
        c="photo",
        src="REAR+M11",
        tol=0.25,
        base="deck field",
        solids=[
            q
            for q in fluted(
                [[9.3, -1.0], [9.5, -0.6], [9.5, 0.6], [9.2, 1.2], [9.2, 10.6], [8.85, 11.3], [7.5, 12.6], [0, 12.6]],
                12,
                9.2,
                8.55,
                12.5,
                1.2,
                12.6,
                0,
                0.0,
                metal_top=7.45,
            )
        ],
    ),
    look=dict(type="encoder", style="encoder_large fluted", cap_color="#2a2a2c", ribs=12),
    material="plastic",
    colour="#101011",
    finish="gloss black flutes, turned metal look on top, no line",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual push encoder", 0.3)),
    refs=[("M11", "plan with six circles"), ("REAR", "side outline"), ("ANGLE", "dial in its dished ring"), ("BAG", "real unit")],
    detail=["It stands in a dished gloss ring 26.4 mm wide."],
    build=["Revolve the outline.", "12 round flutes.", "Turned disc on top.", "Dished ring round it."],
    maker_part="DAA1246",
)
P.part(
    "browse_ring",
    "Dished ring round the rotary selector",
    "ring",
    dict(dia=T["F8605"].dia, h=round(1.5 + 0.3, 2) + low(1.5, "depth of the dish", 0.5) * 0),
    dims=dict(
        opening_dia=T["F8605"].dia,
        line_dia=T["F8617"].dia,
        dish_outer_dia=T["F8615"].dia,
        dish_inner_dia=T["F8614"].dia,
        depth=low(1.5, "depth of the dish", 0.5),
    ),
    profile=dict(
        kind="revolve",
        rz=[[13.2, 1.8], [12.4, 1.8], [11.8, 1.6], [10.3, 0.3], [10.3, 0], [13.2, 0], [13.2, 1.8]],
        c="drw",
        src="M11",
        tol=0.3,
        base="its lowest edge",
    ),
    look=dict(type="ring"),
    material="plastic, part of the mixer sheet or its frame (est)",
    colour="#1a1a1b",
    finish="gloss black with a fine light edge",
    refs=[("M11", "circles 26.4, 24.8, 23.6 and 20.6 mm"), ("ANGLE", "ring round the dial"), ("TOP", "from above")],
    build=["Flat rim 0.8 mm wide, then a cone that falls toward the dial."],
    unknown=["depth"],
)


def select(id, name, refs, maker, **kw):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=drw(16.0, "M11", "foot circle"),
            h=rr(19.45, "top of the grip", 0.2),
            top_dia=drw(12.78, "M11", "ends of the grip", 0.1),
        ),
        dims=dict(
            second_ring_dia=drw(14.4, "M11", "second circle", 0.1),
            grip_w=drw(6.0, "M11", "between the two flanks", 0.1),
            pointer_w=drw(1.2, "M11", "plan", 0.1),
            pointer_len=drw(8.0, "M11", "from the middle to the foot", 0.2),
            pointer_rises_above_cap=rr(0.5, "white line above the grip", 0.2),
        ),
        profile=dict(
            kind="solids",
            what="round foot with a high narrow grip, both flanks hollow",
            c="drw",
            src="M11+REAR",
            tol=0.4,
            base="deck field",
            solids=[
                dict(
                    rz=[
                        [7.6, 1.15],
                        [8.0, 1.25],
                        [8.0, 2.4],
                        [7.2, 3.2],
                        [7.05, 3.9],
                        [6.6, 10],
                        [6.2, 16],
                        [5.9, 19.0],
                        [5.6, 19.45],
                        [0, 19.45],
                    ]
                ),
                dict(cyl=[66.8, 60], at=[36.4, 30, 19.45], axis=[0, -1, 0], cut=True),
                dict(cyl=[66.8, 60], at=[-36.4, 30, 19.45], axis=[0, -1, 0], cut=True),
                dict(box=[1.2, 6.4, 0.8], r=0.5, at=[0, -2.6, 19.15], colour="#f2f2f2"),
            ]
            + [
                dict(box=[1.2, 1.0, 2.62], at=[0, round(-(7.1 - (z - 3.5) * 0.085 - 0.3), 3), z], colour="#f2f2f2")
                for z in (3.5, 6.1, 8.7, 11.3, 13.9, 16.5)
            ],
        ),
        look=dict(type="rotary_switch", style="knob_pointer grip", cap_color="#121213", body_color="#121213"),
        material="plastic",
        colour="#121213",
        finish="satin black, white line",
        refs=refs,
        detail=["A narrow grip 6 mm wide stands on a round foot; both flanks are hollow.", LINE],
        build=[
            "Revolve the foot and body.",
            "Cut both flanks with a large cylinder so that a 6 mm grip stays.",
            "White line over the top and down the narrow side.",
        ],
        maker_part=maker,
        unknown=["exact curve of the flanks"],
        **kw,
    )


select(
    "knob_fx_select",
    "BEAT FX select knob (14 effects)",
    [("M11", "plan"), ("REAR", "height"), ("ANGLE", "grip at an angle"), ("CFX", "from above")],
    "DAA1205",
    motion=dict(
        kind="rotate",
        axis="z",
        positions=14,
        step_deg=drw(22.6, "M11", "from 213 to 147 degrees in 13 steps", 0.5),
        range_deg=drw(294, "M11", "first to last word", 3),
    ),
)
select(
    "knob_ch_select",
    "BEAT FX channel select knob",
    [("M11", "plan"), ("REAR", "height"), ("ANGLE", "grip at an angle"), ("CFX", "from above")],
    "DAA1213",
    motion=dict(
        kind="rotate",
        axis="z",
        positions=6,
        step_deg=drw(30, "M11", "SAMPLER at 285 degrees, then 3, 1, 2, 4, MASTER", 1),
        range_deg=drw(150, "M11", "first to last word", 3),
    ),
    same_as="knob_fx_select",
)


# ---- mixer keys, switches, displays and faders --------------------------------------------------------------------------------
def rubber(id, name, outer, field, w, d, h, refs, maker, bevel=0.7, **kw):
    a, b = T[outer], T[field]
    H_ = float(h)
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=h, corner_r=tr(0.5, "corner of the key", 0.2)),
        dims=dict(
            opening_w=a.w,
            opening_d=a.h,
            opening_corner_r=drw(1.1, "M11", f"{outer}.r"),
            top_w=b.w,
            top_d=b.h,
            top_bevel=low(bevel, "sloping edge", 0.2),
        ),
        profile=dict(
            kind="inset",
            inset=[[0, -1.9], [0, round(H_ - 0.6, 2)], [bevel, H_]],
            c="drw",
            src="M11+TOP",
            tol=0.25,
            base="deck field; the body goes on down into the opening",
        ),
        look=dict(type="button", style="rubber", cap_color="#1a1a1b", hole=dict(w=plain(a.w), d=plain(a.h))),
        material="black plastic",
        colour="#1a1a1b",
        finish="satin black, fine grain, not lit",
        motion=PRESS(),
        refs=refs,
        build=["Rounded box with sloping edges.", "White word printed on top.", "Opening with a thin light edge line."],
        maker_part=maker,
        **kw,
    )


rubber(
    "key_load",
    "LOAD key",
    "F11499",
    "F11500",
    tr(18.2, "black key", 0.3),
    tr(6.4, "black key", 0.3),
    rr(1.33, "key on the rear picture"),
    [("M11", "plan"), ("REAR", "height"), (A, "key above TRIM"), ("BAG", "real unit")],
    "DAC3428",
)
rubber(
    "key_back_view",
    "BACK or VIEW key",
    "F8497",
    "F8498",
    tr(9.7, "black key", 0.3),
    tr(6.2, "black key", 0.3),
    rr(1.33, "both keys on the rear picture"),
    [("M11", "plan"), ("REAR", "height"), (A, "two keys in front of the dial"), ("BAG", "real unit")],
    "DAC3427",
)
rubber(
    "key_beat",
    "BEAT key (back or forward)",
    "F8535",
    "F8536",
    tr(9.6, "black key", 0.3),
    tr(6.2, "black key", 0.3),
    low(1.33),
    [("M11", "plan"), ("CFX", "two keys below the display"), ("BAG", "real unit")],
    "DAC3372",
)
framed(
    "key_color_fx",
    "SOUND COLOR FX key (DUB ECHO, PITCH, NOISE, FILTER)",
    "F11161",
    "F11190",
    KQ,
    "#eef1f6",
    [
        ("M11", "plan"),
        ("REAR", "height"),
        ("VMIX", "four keys from above"),
        (A, "four keys at an angle"),
        ("BAG", "switched off"),
    ],
    "DAC3426",
    tr(11.3, "lit body", 0.2),
    tr(8.75, "lit body", 0.2),
)
P.part(
    "key_fx_on",
    "BEAT FX ON/OFF key",
    "button",
    dict(dia=T["F8616"].dia, h=low(3.0, tol=0.5)),
    dims=dict(opening_dia=T["F8604"].dia, ring_inner_dia=tr(21.4, "light ring round the key", 0.3)),
    profile=dict(
        kind="solids",
        what="milky dome in a black dished ring",
        c="drw",
        src="M11+TOP",
        tol=0.4,
        base="deck field",
        solids=[
            dict(
                rz=[[0, -1.9], [9.3, -1.9], [9.3, 1.3], [8.9, 2.0], [7.6, 2.6], [4.5, 2.95], [0, 3.0]], colour="#2fb4ff", glow=0.9
            )
        ],
    ),
    look=dict(type="button", style="round_glow", light="#2fb4ff", hole_dia=plain(T["F8604"].dia), cap_color="#e6e8ea"),
    material="milky plastic",
    colour="#2fb4ff lit, #e6e8ea when off",
    finish="satin dome",
    light=dict(colour="#2fb4ff", off="#e6e8ea", where="the whole key; it flashes while the effect is on"),
    motion=PRESS(0.5),
    refs=[
        ("M11", "two circles"),
        (A, "blue dome at the front right of the mixer"),
        ("CFX", "BEAT FX strip"),
        ("BAG", "switched off: milky white"),
    ],
    detail=["The round opening has a dished black ring between 23.6 and 18.6 mm."],
    build=["Turned dome.", "Dished gloss ring round it."],
    maker_part="DAC3141",
)
P.part(
    "mic_lamp",
    "MIC on lamp",
    "led",
    dict(w=T["F28"].w, d=T["F28"].h, h=est(0.05, "a window in the gloss sheet", 0.05)),
    look=dict(type="led", color="#ff3b3b"),
    material="clear window in the mixer sheet",
    colour="#ff3b3b lit, #1c0b0c when off",
    finish="gloss",
    light=dict(colour="#ff3b3b", off="#1c0b0c", where="whole window"),
    refs=[("M11", "F28"), ("TOP", "lit"), ("VMIX", "from above")],
    build=["Emissive rectangle level with the sheet."],
)
SWR = [("M11", "well and cap"), ("REAR", "cap from behind"), ("TOP", "cap close from above"), (A, "three caps")]
P.part(
    "switch_cap",
    "Slide switch cap",
    "switch",
    dict(
        w=drw(9.6, "M11", "outline"),
        d=drw(6.2, "M11", "outline"),
        h=rr(3.9, "above the panel", 0.2),
        corner_r=drw(1.0, "M11", "outline", 0.3),
    ),
    dims=dict(
        groove_w=T["F9159"].w,
        groove_d=T["F9159"].h,
        ridge_w=drw(4.6, "M11", "two lines across the cap", 0.3),
        foot_h=est(1.5, "the cap goes down to the floor of the well", 0.6),
    ),
    profile=dict(
        kind="solids",
        what="cap that rises from thin side lips to a flat ridge in the middle, dark groove on top",
        c="drw",
        src="M11+REAR",
        tol=0.3,
        base="floor of the well",
        solids=[
            dict(
                pts=[
                    [-4.8, 0],
                    [4.8, 0],
                    [4.7, 1.9],
                    [4.3, 2.15],
                    [3.25, 2.9],
                    [2.75, 3.65],
                    [2.35, 4.4],
                    [2.0, 5.15],
                    [1.7, 5.4],
                    [-1.7, 5.4],
                    [-2.0, 5.15],
                    [-2.35, 4.4],
                    [-2.75, 3.65],
                    [-3.25, 2.9],
                    [-4.3, 2.15],
                    [-4.7, 1.9],
                ],
                d=6.2,
            ),
            dict(box=[1.0, 3.6, 1.0], r=0.3, at=[0, 0, 5.0], cut=True),
        ],
    ),
    look=dict(type="switch", style="slide_horizontal", cap_color="#3a3a3c"),
    material="plastic",
    colour="#3a3a3c",
    finish="satin dark grey",
    motion=dict(kind="slide", axis="x", travel_mm=drw(6.0, "M11", "three positions 3.0 mm apart; the MIC switch has two", 0.2)),
    refs=SWR,
    build=["Pull the front outline along the depth.", "Dark groove 1.0 x 3.6 mm on top."],
    maker_part="DAC2753",
)
well(
    "well_switch_mic",
    "Well of the MIC switch",
    drw(15.4, "M11", "F8441 to F8444"),
    drw(8.0, "M11", "F8441 to F8444"),
    1.7,
    est(1.5, "the cap seems to stand on a floor about as deep as the panel sheet", 0.6),
    0.35,
    SWR,
    colour="#1c1c1d",
    finish="satin dark grey floor, thin light edge line",
)
well(
    "well_switch_ch",
    "Well of the channel input switch",
    drw(17.8, "M11", "F8437 to F8440"),
    drw(8.0, "M11", "F8437 to F8440"),
    1.7,
    est(1.5, "the cap seems to stand on a floor about as deep as the panel sheet", 0.6),
    0.35,
    SWR,
    colour="#1c1c1d",
    finish="satin dark grey floor, thin light edge line",
    same_as="well_switch_mic",
)
P.part(
    "fx_display",
    "BEAT FX display",
    "display",
    dict(w=T["F119"].w, d=T["F119"].h, h=est(0.05, "a window in the gloss sheet", 0.05), corner_r=drw(0.5, "M11", "F119.r")),
    look=dict(type="display", screen="beat_fx", style="oled white on black"),
    material="OLED behind the gloss mixer sheet",
    colour="#0b1013",
    finish="gloss",
    light=dict(colour="white on black", where="letters"),
    detail=[
        "The maker picture shows the effect name in small letters at the top left, the channel, the BPM in large figures and the beat fraction."
    ],
    refs=[("M11", "F119"), ("CFX", "display lit, close"), ("M26", "reference in the text"), ("S7", "OLED behind the sheet")],
    build=["Clear window in the sheet, display 2.9 mm below, own generic text."],
    maker_part="DEA1084",
    dims=dict(
        opening_w=drw(32.6, "M11", "clear window in the print of the sheet, not a hole", 0.15),
        opening_d=drw(12.5, "M11", "clear window in the print of the sheet, not a hole", 0.15),
        opening_corner_r=est(0.5, "small", 0.3),
        picture_below_surface=photo(
            2.93, "ANGLE+FRONT", "the lit picture matches in two solved views 2.95 mm under the panel", 0.4
        ),
    ),
    profile={
        "kind": "solids",
        "base": "3.4 mm below the top face",
        "c": "photo",
        "src": "ANGLE+FRONT",
        "tol": 0.4,
        "solids": [
            {"box": [34.1, 14.0, 0.4], "r": 0.5, "colour": "#050506"},
            {"box": [32.6, 12.5, 0.07], "at": [0, 0, 0.4], "colour": "#0b1013"},
        ],
    },
)
MB = [(82.09, 0.77), (83.10, 0.64), (83.99, 0.64), (84.88, 0.77)]  # one group of four bars, then every 5.45 mm
MCOL = ["#ff5a5a"] + ["#ffc21e"] * 4 + ["#c6f52a"] * 4
P.part(
    "meter_column",
    "Level meter, one column of nine lamps",
    "led",
    dict(
        w=drw(1.17, "M11", "F-bars", 0.05),
        d=drw(47.16, "M11", "first to last bar", 0.1),
        h=est(0.05, "windows in the gloss sheet", 0.05),
    ),
    dims=dict(
        lamp_count=drw(9, "M11", "groups", 0),
        bars_in_a_lamp=drw(4, "M11", "each lamp is cut into four bars by three fine black lines", 0),
        lamp_pitch=drw(5.45, "M11", "group to group", 0.02),
        bar_h_outer=drw(0.77, "M11", "first and fourth bar", 0.03),
        bar_h_inner=drw(0.64, "M11", "second and third bar", 0.03),
        lamp_h=drw(3.56, "M11", "four bars", 0.03),
    ),
    profile=dict(
        kind="solids",
        what="36 small lit bars",
        c="drw",
        src="M11",
        tol=0.1,
        base="mixer sheet",
        solids=[
            dict(box=[1.17, h, 0.05], at=[0, round(y + 5.45 * g + h / 2 - 105.67, 3), 0], colour=MCOL[g], glow=1.0)
            for g in range(9)
            for y, h in MB
        ],
    ),
    look=dict(type="led_meter"),
    material="windows in the gloss mixer sheet",
    colour="#ffc21e",
    finish="gloss",
    light=dict(
        colour="red, amber, amber, amber, amber, green, green, green, green from the rear",
        off="#141414",
        count=9,
        where="each group of four bars is one lamp",
    ),
    refs=[("M11", "36 bars in each of four columns"), ("TOP", "all lamps lit"), ("VMIX", "from above"), (A, "at an angle")],
    build=["36 emissive bars from the list, level with the gloss sheet; no window edge is visible."],
)
WIDE = [
    [-10.35, 1.0],
    [-10.32, 1.6],
    [-10.05, 10.0],
    [-9.8, 13.65],
    [-9.62, 14.8],
    [-9.2, 15.5],
    [-8.6, 15.75],
    [8.6, 15.75],
    [9.2, 15.5],
    [9.62, 14.8],
    [9.8, 13.65],
    [10.05, 10.0],
    [10.32, 1.6],
    [10.35, 1.0],
]
NARROW = [
    [4.45, 1.0],
    [3.1, 15.25],
    [2.48, 15.75],
    [0.83, 15.75],
    [0.83, 15.3],
    [-0.84, 15.3],
    [-0.84, 15.75],
    [-2.49, 15.75],
    [-3.1, 15.25],
    [-4.46, 1.0],
]
capd = lambda: dict(
    base_above_panel=rr(1.0, "dark gap under the cap", 0.3),
    top_w=rr(19.6, "13.65 mm above the panel", 0.2),
    top_corner_r=rr(1.1, "upper corners", 0.3),
    side_top_d=photo(5.0, "ANGLE", "the same cap as on the DDJ-SB3 (same part numbers), checked on this picture", 0.5),
    line_w=drw(1.6, "M11", "white insert between the two halves", 0.1),
)
P.part(
    "channel_cap",
    "Channel fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F9769"].w,
            d=T["F9769"].h,
            h=rr(15.75, "above the panel", 0.15),
            color="#101011",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    dims=capd(),
    profile=dict(
        kind="solids",
        what="wedge of two halves with a white insert between them",
        c="photo",
        src="REAR+M11",
        tol=0.3,
        base="mixer sheet",
        solids=[
            dict(pts=WIDE, d=9.0, within=dict(pts=NARROW, d=30, turn=90)),
            dict(pts=[[-9.7, 1.4], [-9.3, 14.6], [-8.6, 15.5], [8.6, 15.5], [9.3, 14.6], [9.7, 1.4]], d=1.5, colour="#f0f0f0"),
        ],
    ),
    look=dict(type="channel_fader"),
    material="plastic, white insert",
    colour="#101011",
    finish="satin black, white line over the top and down both ends",
    motion=dict(kind="slide", axis="y", travel_mm=drw(44.0, "M11", "from 10 to 0 on the scale", 0.2)),
    refs=[("M11", "plan"), ("REAR", "front outline"), (A, "two caps"), ("BAG", "real unit")],
    detail=["Two black halves clip round a white insert that shows as a line over the top and at both ends."],
    build=[
        "Two halves with leaning faces, 9.0 mm deep below and 5 mm above.",
        "White insert 1.5 mm between them.",
        "Round the top corners 1.1 mm.",
    ],
    unknown=["stem under the cap"],
)
P.part(
    "crossfader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F11528"].w,
            d=T["F11528"].h,
            h=low(15.75, "top edge on the solved pictures", 0.3),
            color="#101011",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    dims=capd(),
    profile=dict(
        kind="solids",
        what="as the channel fader cap, turned by 90 degrees",
        c="photo",
        src="ANGLE+M11",
        tol=0.4,
        base="mixer sheet",
        solids=[
            dict(pts=[[x, z] for x, z in WIDE], d=9.0, turn=90, within=dict(pts=NARROW, d=30)),
            dict(
                pts=[[-9.7, 1.4], [-9.3, 14.6], [-8.6, 15.5], [8.6, 15.5], [9.3, 14.6], [9.7, 1.4]],
                d=1.5,
                turn=90,
                colour="#f0f0f0",
            ),
        ],
    ),
    look=dict(type="crossfader"),
    material="plastic, white insert",
    colour="#101011",
    finish="satin black, white line over the top and down both ends",
    motion=dict(kind="slide", axis="x", travel_mm=drw(44.0, "M11", "first to last line of the scale", 0.2)),
    refs=[("M11", "plan"), ("FRONT", "cap from the front"), (A, "cap at an angle"), ("BAG", "real unit")],
    detail=["Same shape as the channel cap, another part number."],
    build=["As the channel fader cap, turned by 90 degrees."],
    same_as="channel_cap",
)

# ---- rear and front wall ------------------------------------------------------------------------------------------------------
bk = lambda v, how, tol=0.12: drw(v, "M31", how, tol)  # rear drawing
out = lambda v, how="stands out behind the rear edge in the top drawing", tol=0.15: drw(v, "M11", how, tol)
rp = lambda v, how, tol=0.4: photo(v, "RREAR1+RREAR2", how, tol)  # read from the two real close photos of the rear
loc = lambda pts, x, z, k=1.0: [
    [round(-(a - x) * k, 3), round(-(b - z) * k, 3)] for a, b in pts
]  # wall outline -> the piece's own axes, seen from behind
ZINC, GOLD, BLK = "#b4b6b8", "#d9b25a", "#141415"
P.part(
    "rear_plate",
    "Bare metal plate behind the rear wall",
    "panel",
    dict(
        w=est(413.0, "it shows in every opening from USB to BOOTH", 6),
        hgt=est(33.0, "it shows from the lowest to the highest opening", 3),
        protrude=est(1.0, "usual sheet thickness", 0.3),
    ),
    dims=dict(set_back=est(2.3, "as thick as the wall in front of it", 0.8)),
    profile=dict(
        kind="solids",
        what="flat sheet with holes for every socket",
        c="est",
        src="RREAR1+RREAR2",
        tol=1.0,
        base="its rear face counts from 3.3 mm behind the wall surface",
        solids=[dict(xy=box_pts(413.0, 33.0, 1.0), h=1.0)]
        + [
            dict(cyl=[d_, 4], at=[round(-(x - 304.5), 2), round(-(z - 26.0), 2), -1], cut=True)
            for x, z, d_ in [(q + e, 20.35, 10.2) for q in RCAX.values() for e in (-7, 7)]
            + [(x, z, 13.0) for x, z in JACKS.values()]
            + [
                (410.2, 26.35, 22.2),
                (384.2, 26.35, 22.2),
                (232.9, 28.85, 21.6),
                (316.0, 33.45, 9.0),
                (255.3, 20.35, 7.0),
                (180.95, 20.35, 7.0),
            ]
        ]
        + [dict(box=[9.6, 9.0, 4], at=[round(-(111.38 - 304.5), 2), round(-(19.54 - 26.0), 2), -1], cut=True)],
    ),
    look=dict(type="panel"),
    material="zinc-plated steel",
    colour=ZINC,
    finish="bare metal, satin",
    refs=[
        ("RREAR1", "grey metal round the RCA pairs and behind the XLR sockets"),
        ("RREAR2", "the same round USB, CH1, MIC1 and AUX"),
        ("S3", "terminal plate in the exploded view"),
    ],
    detail=[
        "It is only seen as a light grey ground inside the openings round the RCA pairs, the XLR and combo sockets and the USB socket."
    ],
    build=["Flat sheet right behind the wall, with holes for the sockets."],
    unknown=["outline of the sheet"],
)
for c_, col, st in (("red", "#d2232b", "rca_red"), ("white", "#ececea", "rca_white")):
    P.part(
        f"rca_{c_}",
        f"RCA socket, {c_}",
        "socket",
        dict(dia=bk(8.3, "barrel, F396"), protrude=out(4.2)),
        dims=dict(
            bush_dia=bk(10.0, "black bush, F15"),
            insert_dia=bk(6.3, "coloured insert, F395"),
            pin_hole_dia=bk(4.0, "F394"),
            pitch=bk(14.0, "R to L"),
        ),
        profile=dict(
            kind="solids",
            what="black bush, gold barrel, coloured insert, dark hole",
            c="drw",
            src="M31+M11",
            tol=0.2,
            base="surface of the rear wall",
            solids=[
                dict(cyl=[10.0, 3.0], at=[0, 0, -2.4], colour=BLK),
                dict(rz=[[3.2, 0], [4.15, 0], [4.15, 3.95], [3.95, 4.2], [3.2, 4.2], [3.2, 0]], colour=GOLD, metal=True),
                dict(rz=[[1.95, 0], [3.18, 0], [3.18, 3.9], [1.95, 3.9], [1.95, 0]], colour=col),
                dict(cyl=[3.9, 0.3], at=[0, 0, 0.6], colour="#050505"),
            ],
        ),
        look=dict(type="socket", style=st),
        material="gold-plated barrel, plastic insert and bush",
        colour=f"{GOLD} barrel, {col} insert, black bush",
        finish="bright gold, satin plastic",
        standard="rca-panel-jack",
        refs=[
            ("M31", "five circles"),
            ("M11", "how far it stands out"),
            ("RREAR1", "real sockets close"),
            ("RREAR2", "real sockets close"),
            ("REAR", "maker render"),
        ],
        build=["Black bush, gold barrel, coloured insert, dark hole."],
        **({"same_as": "rca_red"} if c_ == "white" else {}),
    )
P.part(
    "jack_63_rear",
    "6.35 mm jack, rear (BOOTH, MIC2)",
    "socket",
    dict(dia=bk(10.6, "gold bush"), protrude=out(3.0)),
    dims=dict(
        ring_dia=bk(13.2, "round opening in the wall, seen as a black ring"),
        hole_dia=bk(6.43, "hole"),
        edge_r=out(0.3, "from 2.7 to 3.0"),
    ),
    profile=dict(
        kind="solids",
        what="gold bush in a black ring",
        c="drw",
        src="M31+M11",
        tol=0.2,
        base="surface of the rear wall",
        solids=[
            dict(rz=[[5.35, -2.3], [6.6, -2.3], [6.6, -0.6], [5.35, -0.6], [5.35, -2.3]], colour=BLK),
            dict(
                rz=[[3.215, -6], [5.3, -6], [5.3, 2.7], [5.0, 3.0], [3.9, 3.0], [3.215, 1.6], [3.215, -6]],
                colour=GOLD,
                metal=True,
            ),
            dict(cyl=[6.6, 0.5], at=[0, 0, -6], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="jack_6_35_gold"),
    material="gold-plated bush",
    colour=f"{GOLD} bush, black ring",
    finish="bright gold",
    standard="jack-6.35-panel",
    refs=[
        ("M31", "three circles"),
        ("M11", "how far it stands out"),
        ("RREAR1", "BOOTH jacks close"),
        ("RREAR2", "MIC2 jack close"),
    ],
    build=["Gold bush with a flared mouth in a black ring."],
)
XT = [[-5.6, -13.4], [5.6, -13.4], [5.6, -9.0], [-5.6, -9.0]]
P.part(
    "xlr_male",
    "XLR output, male (MASTER 1)",
    "socket",
    dict(
        dia=bk(22.0, "body, F556"),
        protrude=out(0.35, "the top drawing shows nothing behind the edge, the photo a rounded rim", 0.4),
    ),
    dims=dict(
        flange_opening_w=bk(27.3, "opening in the wall with two lobes, F555"),
        opening_shell_dia=bk(15.0, "cavity, F558"),
        tab_w=bk(11.28, "tab on top, F435"),
        tab_top_above_centre=bk(13.4, "F435"),
        pin_dia=rp(2.4, "gold pins", 0.3),
        pin_pitch_w=rp(8.0, "between the two upper pins", 0.6),
        pin_upper=rp(1.0, "above the middle", 0.5),
        pin_lower=rp(3.0, "below the middle", 0.5),
        screw_offset=bk(9.7, "middle of the lobes, up on the left and down on the right as seen from behind", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="black round body with a tab on top, deep cavity, three gold pins",
        c="drw",
        src="M31+RREAR1",
        tol=0.4,
        base="surface of the rear wall",
        solids=[
            dict(rz=[[7.5, -11], [11.0, -11], [11.0, 0.1], [10.7, 0.35], [8.2, 0.35], [7.5, -0.3], [7.5, -11]], colour="#1b1b1c"),
            dict(xy=XT, h=2.6, at=[0, 0, -2.3], colour="#1b1b1c"),
            dict(cyl=[15.4, 0.8], at=[0, 0, -11], colour="#080808"),
        ]
        + [
            dict(cyl=[2.4, 8.5], bevel=0.8, at=[x, y, -10.5], colour="#e4c77a", metal=True)
            for x, y in ((-4.0, -1.0), (4.0, -1.0), (0, 3.0))
        ],
    ),
    look=dict(type="socket", style="xlr_male"),
    material="black plastic body, gold pins",
    colour="#1b1b1c body, #e4c77a pins",
    finish="satin black, bright pins",
    standard="xlr-panel-male",
    refs=[("M31", "opening, body, cavity and tab"), ("RREAR1", "both sockets close, pins and screws"), ("REAR", "maker render")],
    detail=[
        "It sits in an opening with two lobes; the bare metal plate shows as a light line round the black body, wider at the two screws."
    ],
    build=[
        "Black ring 22 mm with a rounded rim, cavity 15 mm.",
        "Tab 11.3 mm wide on top.",
        "Three gold pins that end just inside the wall.",
    ],
    unknown=["depth of the cavity"],
    maker_part="DKB1093",
)
P.part(
    "combo",
    "MIC1 socket, XLR and 6.35 mm combo",
    "socket",
    dict(dia=bk(21.4, "body, F536"), protrude=out(1.65, "body behind the rear edge in the top drawing")),
    dims=dict(
        flange_opening_w=bk(27.49, "opening in the wall, F535"),
        flange_opening_h=bk(30.49, "opening in the wall, F535"),
        opening_shell_dia=bk(19.5, "F542"),
        core_dia=bk(15.8, "F538"),
        jack_hole_dia=bk(6.5, "F544"),
        latch_w=rp(10.0, "black notch above the core", 1),
        latch_protrude=out(2.9, "middle part 15.8 mm wide"),
        side_slot_offset=bk(4.24, "F539, F541"),
        low_slot_offset=bk(4.17, "F540"),
    ),
    profile=dict(
        kind="solids",
        what="black ring, black gap, dark grey core with one round hole and three slots",
        c="drw",
        src="M31+M11",
        tol=0.4,
        base="surface of the rear wall",
        solids=[
            dict(rz=[[9.75, -9], [10.7, -9], [10.7, 1.4], [10.4, 1.65], [9.75, 1.65], [9.75, -9]], colour="#1d1d1e"),
            dict(cyl=[19.6, 0.6], at=[0, 0, -9], colour="#060606"),
            dict(cyl=[15.8, 11.9], bevel=0.3, at=[0, 0, -9], colour="#2a2a2b"),
            dict(cyl=[6.5, 9], at=[0, 0, -5], cut=True),
            dict(cyl=[2.6, 9], at=[-4.24, 0, -5], cut=True),
            dict(cyl=[2.6, 9], at=[4.24, 0, -5], cut=True),
            dict(cyl=[2.6, 9], at=[0, 4.17, -5], cut=True),
            dict(box=[3.2, 1.4, 0.4], at=[0, 5.0, -4.6], colour="#e4c77a", metal=True),
            dict(box=[10.0, 3.2, 1.2], r=0.4, at=[0, -8.6, 1.0], colour="#0a0a0b"),
        ],
    ),
    look=dict(type="socket", style="combo"),
    material="black plastic",
    colour="#1d1d1e ring, #2a2a2b core",
    finish="satin",
    standard="xlr-combo-female",
    refs=[
        ("M31", "opening, rings, holes"),
        ("M11", "how far it stands out"),
        ("RREAR2", "real socket close"),
        ("REAR", "maker render"),
    ],
    detail=[
        "The three slots join the round hole to one dark clover shape; gold contacts shine in the lower one.",
        "Its opening has two lobes for the screws, up on the left and down on the right as seen from behind.",
    ],
    build=["Ring, dark gap, core, clover-shaped hole, black latch notch above."],
    unknown=["depth"],
)
P.part(
    "dc_in",
    "DC IN socket",
    "socket",
    dict(dia=bk(14.2, "outer circle, F17"), recess=est(1.5, "the dish falls inwards on the photo", 0.7)),
    dims=dict(
        dish_inner_dia=bk(11.8, "F18"),
        bush_dia=bk(8.6, "F338"),
        ring_dia=bk(7.4, "F379"),
        hole_dia=bk(5.9, "F378"),
        pin_dia=bk(3.0, "F377"),
    ),
    profile=dict(
        kind="solids",
        what="dished black ring, round bush, hole with a pin",
        c="drw",
        src="M31",
        tol=0.3,
        base="surface of the rear wall",
        solids=[
            dict(rz=[[5.8, -1.6], [5.9, -1.3], [7.1, 0], [7.1, -3], [4.3, -3], [4.3, -1.6], [5.8, -1.6]], colour="#1c1c1d"),
            dict(rz=[[2.95, -9], [4.3, -9], [4.3, -0.5], [3.7, -0.3], [2.95, -0.8], [2.95, -9]], colour="#232324"),
            dict(cyl=[6.0, 0.5], at=[0, 0, -9], colour="#050505"),
            dict(rz=[[0.6, -8.6], [1.5, -8.6], [1.5, -1.2], [1.3, -1.0], [0.6, -1.0], [0.6, -8.6]], colour="#3a3a3c"),
        ],
    ),
    look=dict(type="socket", style="dc"),
    material="black plastic",
    colour="#1c1c1d",
    finish="satin",
    maker_part="DKN1649",
    refs=[("M31", "six circles"), ("RREAR1", "real socket"), ("REAR", "maker render, close")],
    build=["Black dish, round bush, dark hole, centre pin."],
    unknown=["depth"],
)
P.part(
    "power_key",
    "Power key",
    "button",
    dict(w=bk(16.8, "F28"), hgt=bk(12.6, "F28"), protrude=out(4.0), corner_r=bk(1.5, "corners of the top")),
    dims=dict(top_w=bk(12.6, "F463"), top_h=bk(8.4, "F465")),
    profile=dict(
        kind="inset",
        inset=[[0.6, -2.2], [0.6, 3.1], [1.5, 4.0]],
        c="drw",
        src="M31+M11",
        tol=0.3,
        base="surface of the rear wall",
    ),
    look=dict(type="switch", style="push_latching"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, no print",
    motion=dict(kind="press, latches", axis="y", travel_mm=est(3.0, "usual latching power switch", 1.0)),
    maker_part="DAC2306",
    refs=[
        ("M31", "key between its two guards"),
        ("M11", "how far it stands out"),
        ("RREAR1", "real key"),
        ("REAR", "maker render, close"),
    ],
    build=["Rounded box with a sloping edge between two guards."],
)
P.part(
    "power_guard",
    "Guard beside the power key",
    "bezel",
    dict(w=bk(2.0, "F27"), hgt=bk(14.6, "F27"), protrude=out(4.0), corner_r=bk(0.75, "F27.r")),
    profile=dict(
        kind="inset", inset=[[0, 0], [0, 1.5], [0.5, 4.0]], c="drw", src="M31+M11", tol=0.3, base="surface of the rear wall"
    ),
    look=dict(type="bezel"),
    material="part of the case",
    colour="#1a1a1b",
    finish="satin",
    refs=[("M31", "two guards"), ("M11", "how far they stand out"), ("REAR", "maker render, close")],
    build=["Upright bar with a rounded top on both sides of the key."],
)
HOOK = [
    [-8.8, 9.23],
    [-8.8, -1.0],
    [-6.4, -7.6],
    [-4.8, -9.0],
    [-4.16, -9.23],
    [4.16, -9.23],
    [4.8, -9.0],
    [6.4, -7.6],
    [8.8, -1.0],
    [8.8, 9.23],
]
P.part(
    "cable_hook",
    "Cable hook",
    "other",
    dict(w=bk(17.6, "F29"), hgt=bk(18.46, "F29"), protrude=out(9.5)),
    dims=dict(
        slot_h0=bk(1.0, "lower part with the screw", 0.4),
        plate_w=out(13.8, "outer lip, x 586.8 to 600.6 in the top drawing", 0.5),
        gap_w=out(6.5, "room for the cable, between wall and lip", 0.4),
        screw_pocket_w=bk(14.5, "pocket round the screw", 0.3),
        screw_pocket_h=bk(9.0, "pocket round the screw", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="hood over the screw; open below, narrower at the top",
        c="drw",
        src="M31+M11",
        tol=0.6,
        base="surface of the rear wall",
        solids=[
            dict(xy=HOOK, h=9.5),
            dict(box=[14.5, 9.2, 12], r=0.8, at=[0, 5.6, 2.0], cut=True),
            dict(box=[20, 6.0, 5.6], at=[0, 10.2, 1.6], cut=True),
        ],
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#1a1a1b",
    finish="fine matt texture",
    maker_part="DNK6755",
    refs=[
        ("M31", "front of the hook with its screw"),
        ("M11", "side outline from above"),
        ("REAR", "maker render, close"),
        ("ENDR", "hook from the end"),
        ("RREAR", "real unit"),
        ("S3", "hook on its own"),
    ],
    detail=["A hood 9.5 mm deep with a sloping top; the lower part is open and shows one screw 6.3 mm wide."],
    build=["Extrude the front outline 9.5 mm.", "Hollow the lower part for the screw and leave the cable room behind the lip."],
    unknown=["the exact inside"],
)
for i_, nm, d_, h_, no, how in (
    (
        "screw_socket",
        "Black screw of the RCA, XLR, combo and USB sockets",
        5.6,
        1.7,
        "BPZ30P080FTB, PPZ30P080FTB",
        "black heads on both close photos",
    ),
    ("screw_wall", "Grey screw of the rear wall", 6.3, 2.0, "BBZ30P080FTB", "two heads in the top drawing"),
):
    P.part(
        i_,
        nm,
        "screw",
        dict(
            dia=rp(d_, how, 0.4) if i_ == "screw_socket" else out(d_, how, 0.1),
            h=est(h_, "usual pan head", 0.4) if i_ == "screw_socket" else out(h_, how, 0.2),
        ),
        dims=dict(
            cross_w=rp(3.7, "cross recess", 0.4),
            thread_dia=drw(3.0, "S3", "part number", 0.1),
            length=drw(8.0, "S3", "part number", 0.1),
        ),
        profile=dict(
            kind="solids",
            what="pan head with a cross recess",
            c="photo",
            src="RREAR1",
            tol=0.4,
            base="surface it is screwed on",
            solids=[
                dict(
                    rz=[[0, 0], [d_ / 2, 0], [d_ / 2, h_ * 0.55], [d_ / 2 - 0.5, h_ * 0.9], [d_ / 2 - 1.2, h_], [0, h_]],
                    colour="#1d1d1e" if i_ == "screw_socket" else "#5b5c5e",
                    metal=True,
                ),
                dict(box=[3.7, 0.75, 1.2], at=[0, 0, h_ - 0.9], cut=True),
                dict(box=[0.75, 3.7, 1.2], at=[0, 0, h_ - 0.9], cut=True),
            ],
        ),
        look=dict(type="screw", style="cross recess"),
        material="steel",
        colour="#1d1d1e" if i_ == "screw_socket" else "#5b5c5e",
        finish="black" if i_ == "screw_socket" else "dull grey",
        maker_part=no,
        refs=[
            ("RREAR1", "heads close"),
            ("RREAR2", "heads close"),
            ("S3", "screw list"),
            ("M31" if i_ == "screw_socket" else "M11", "place"),
        ],
        build=["Pan head with a cross recess."],
    )
P.part(
    "rear_slide",
    "Slide switch (LINE/PHONO, GAIN)",
    "switch",
    dict(w=bk(10.0, "F26"), hgt=bk(6.4, "F26"), protrude=out(0.95, "slider, 2.5 mm wide in the top drawing")),
    dims=dict(slider_w=bk(4.6, "dark slider with two ribs", 0.5), slider_h=bk(6.0, "F26", 0.4)),
    profile=dict(
        kind="solids",
        what="bright metal case in the opening, black ribbed slider",
        c="drw",
        src="M31+RREAR1",
        tol=0.4,
        base="surface of the rear wall",
        solids=[
            dict(box=[10.0, 6.4, 0.5], r=0.4, at=[0, 0, -1.8], colour="#d4d6d8", metal=True),
            dict(box=[4.8, 5.6, 1.5], r=0.3, at=[-1.8, 0, -1.4], colour="#0e0e0f"),
            dict(box=[2.4, 5.4, 0.9], r=0.25, at=[-1.9, 0, 0.05], colour="#0e0e0f"),
        ],
    ),
    look=dict(type="switch", style="slide_2pos horizontal"),
    material="metal case, plastic slider",
    colour="#d4d6d8 case, #0e0e0f slider",
    finish="bright metal, satin black",
    motion=dict(kind="slide", axis="x", travel_mm=est(2.4, "half the free width", 0.8)),
    refs=[
        ("M31", "case and slider"),
        ("M11", "slider behind the edge"),
        ("RREAR1", "both switches close"),
        ("RREAR2", "GAIN switch close"),
    ],
    build=["Bright metal floor in the opening, black ribbed slider at one end."],
)
P.part(
    "ground_terminal",
    "SIGNAL GND terminal",
    "terminal",
    dict(dia=bk(9.6, "thumb screw, F549"), protrude=out(5.59)),
    dims=dict(
        ring_outer_dia=bk(16.0, "opening, F545"),
        ring_inner_dia=bk(14.6, "F546"),
        head_w=out(9.0, "knurled part", 0.2),
        knurl_h=out(3.6, "from 1.0 to 4.6 behind the wall", 0.2),
        cross_w=bk(3.7, "F550"),
    ),
    profile=dict(
        kind="solids",
        what="knurled thumb screw with a cross recess in a black disc with a light ring",
        c="drw",
        src="M31+M11",
        tol=0.3,
        base="surface of the rear wall",
        solids=[
            dict(rz=[[7.3, -1], [8.0, -1], [8.0, 0.1], [7.3, 0.1], [7.3, -1]], colour=ZINC, metal=True),
            dict(cyl=[14.6, 1.6], at=[0, 0, -1.6], colour="#0c0c0d"),
            dict(cyl=[6.0, 1.2], colour="#c9cbcd", metal=True),
            dict(
                rz=[[0, 1.0], [4.5, 1.0], [4.8, 1.3], [4.8, 4.3], [4.5, 4.62], [4.0, 5.1], [3.2, 5.59], [0, 5.59]],
                colour="#d6d7d9",
                metal=True,
            ),
            dict(box=[3.7, 0.9, 2], at=[0, 0, 4.4], cut=True),
            dict(box=[0.9, 3.7, 2], at=[0, 0, 4.4], cut=True),
        ]
        + [
            dict(
                cyl=[0.7, 4],
                at=[round(4.98 * math.sin(math.radians(12 * k)), 3), round(4.98 * math.cos(math.radians(12 * k)), 3), 1.1],
                cut=True,
            )
            for k in range(30)
        ],
    ),
    look=dict(type="terminal", style="ground"),
    material="nickel-plated metal",
    colour="#d6d7d9",
    finish="bright metal, knurled edge",
    maker_part="DKE1015",
    refs=[("M31", "circles and cross"), ("M11", "side outline"), ("RREAR1", "real screw"), ("RREAR2", "real screw")],
    build=["Knurled round head with a cross recess on a short neck.", "Black disc and a light ring behind it."],
)
P.part(
    "att_knob",
    "ATT knob (MIC1, MIC2)",
    "knob",
    dict(dia=out(6.0, "side outline"), h=out(5.2), top_dia=bk(5.0, "F414")),
    dims=dict(recess_dia=bk(8.0, "round opening in the wall, F339"), edge_h=out(4.7, "start of the rounded edge")),
    profile=dict(
        kind="solids",
        what="small round shaft knob with a slot",
        c="drw",
        src="M31+M11",
        tol=0.25,
        base="surface of the rear wall",
        solids=[
            dict(rz=[[0, -2], [3.0, -2], [3.0, 4.7], [2.5, 5.2], [0, 5.2]], colour="#2b2b2c"),
            dict(box=[0.9, 6.4, 1.2], at=[0, 0, 4.4], cut=True),
        ],
    ),
    look=dict(type="knob", style="smooth shaft", cap_color="#2b2b2c"),
    material="plastic",
    colour="#2b2b2c",
    finish="satin dark grey",
    motion=dict(kind="rotate", axis="y", range_deg=est(270, "the printed arc leaves the lower right open", 20)),
    refs=[
        ("M31", "two circles and the printed arc"),
        ("M11", "side outline"),
        ("RREAR2", "real knobs"),
        ("REAR", "maker render"),
    ],
    build=["Short cylinder with a rounded edge and a screwdriver slot (est) in a round opening."],
    unknown=["the slot on its face"],
    maker_part="DCS1111",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=bk(9.4, "F2"), hgt=bk(8.8, "F2"), recess=est(1.0, "it sits at the level of the metal plate", 0.7)),
    dims=dict(
        plate_w=bk(14.0, "opening in the wall, F1"),
        plate_h=bk(18.55, "opening in the wall, F1"),
        port_w=bk(8.45, "F444", 0.2),
        port_h=bk(7.8, "F443 and F446", 0.3),
        tongue_w=bk(5.6, "F438 to F441", 0.2),
        tongue_h=bk(3.18, "F438 to F441", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="black socket with a square port, upper corners cut, and a tongue",
        c="drw",
        src="M31",
        tol=0.3,
        base="surface of the rear wall",
        solids=[
            dict(box=[9.4, 8.8, 5], r=0.3, at=[0, 0, -6.2], colour="#1a1a1b"),
            dict(
                xy=[[-4.22, 3.89], [4.22, 3.89], [4.22, -1.89], [2.22, -3.89], [-2.22, -3.89], [-4.22, -1.89]],
                h=8,
                at=[0, 0, -5.4],
                cut=True,
            ),
            dict(box=[5.6, 3.18, 3.8], at=[0, 0, -6], colour="#e8e8e6"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="black plastic body, white tongue",
    colour="#1a1a1b",
    finish="satin",
    standard="usb-b-receptacle",
    maker_part="DKN1237",
    refs=[("M31", "port, tongue and opening"), ("RREAR2", "real socket"), ("REAR", "maker render")],
    detail=["It stands on the bare metal plate in a tall opening with sloped upper corners on the photo; one screw above it."],
    build=["Use the shared USB-B socket, set 1 mm back."],
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(w=bk(3.1, "F23"), hgt=bk(7.4, "F23"), recess=est(4.0, "usual depth of the standard slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    profile=dict(
        kind="solids",
        what="dark floor behind the slot",
        c="est",
        src="M31",
        tol=1.0,
        base="surface of the rear wall",
        solids=[dict(box=[3.0, 7.2, 0.5], r=0.9, at=[0, 0, -4.0], colour="#040404")],
    ),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("M31", "slot and padlock sign"), ("RREAR2", "real slot"), ("S3", "case")],
    build=["Rounded slot through the wall."],
)
fw = lambda v, how, tol=0.12: drw(v, "M33", how, tol)
P.part(
    "phones_63",
    "PHONES socket, 6.35 mm",
    "socket",
    dict(dia=fw(11.4, "black ring"), protrude=out(0.5, "in front of the front edge in the top drawing")),
    dims=dict(bush_dia=fw(10.0, "gold bush"), hole_dia=fw(6.43, "hole")),
    profile=dict(
        kind="solids",
        what="black ring, gold bush, dark hole",
        c="drw",
        src="M33+M11",
        tol=0.2,
        base="surface of the front wall",
        solids=[
            dict(rz=[[5.0, -2.3], [5.7, -2.3], [5.7, 0.3], [5.45, 0.5], [5.0, 0.5], [5.0, -2.3]], colour="#1c1c1d"),
            dict(
                rz=[[3.215, -6], [5.0, -6], [5.0, 0.3], [4.6, 0.3], [3.4, -0.9], [3.215, -1.4], [3.215, -6]],
                colour=GOLD,
                metal=True,
            ),
            dict(cyl=[6.6, 0.5], at=[0, 0, -6], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="jack_6_35_gold"),
    material="gold-plated bush in a black ring",
    colour=f"{GOLD} bush, #1c1c1d ring",
    finish="bright gold, satin black",
    standard="jack-6.35-panel",
    refs=[("M33", "three circles"), ("FRONT", "both sockets close"), ("RFRONT", "real unit"), ("BFRONT", "real unit")],
    build=["Black ring, gold funnel, dark hole."],
)
P.part(
    "phones_35",
    "PHONES socket, 3.5 mm",
    "socket",
    dict(dia=fw(7.8, "black ring"), protrude=out(0.5, "in front of the front edge in the top drawing")),
    dims=dict(bush_dia=fw(6.0, "inner ring"), hole_dia=fw(3.6, "hole")),
    profile=dict(
        kind="solids",
        what="black ring, dark grey bush, dark hole",
        c="drw",
        src="M33+M11",
        tol=0.2,
        base="surface of the front wall",
        solids=[
            dict(rz=[[1.8, -5], [3.9, -5], [3.9, 0.2], [3.6, 0.5], [2.9, 0.5], [1.8, 0.1], [1.8, -5]], colour="#3c3c3e"),
            dict(cyl=[3.8, 0.5], at=[0, 0, -5], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="jack_3_5_black"),
    material="black plastic",
    colour="#3c3c3e",
    finish="satin",
    standard="jack-3.5-panel",
    maker_part="XKN3017",
    refs=[("M33", "three circles"), ("FRONT", "both sockets close"), ("RFRONT", "real unit"), ("BFRONT", "real unit")],
    build=["Dark grey bush with a round lip and a dark hole."],
)

# ---- places: both decks (the right deck repeats the left one at + 412.00 mm; 1043 shapes compared one by one) ---------------------
q_ = lambda x, y, dx=0.0, tol=0.1: (
    drw(round(x + dx, 3), "M11", "centre in the top drawing", tol),
    drw(y, "M11", "centre in the top drawing", tol),
)
put = lambda part, id, x, y, sec, name, **kw: P.put(part, id, q_(x, y), sec, name, **kw)
sit = lambda part, id, x, y, z, parent=None, how="depth matched on the solved pictures", tol=0.5, **kw: P.place(
    part, id, *q_(x, y), photo(round(z, 2), "ANGLE", how, tol) if not isinstance(z, Num) else z, parent=parent, **kw
)
W_KEY, W_TEMPO, D_LOOP, D_SMALL, D_BROWSE, D_JOG, W_SW = 1.2, 1.9, 0.9, 0.8, 1.5, 2.3, 1.5  # depths of the wells and dishes
for i, s, dx in ((1, "deck_left", 0.0), (2, "deck_right", DX)):
    a = lambda part, id, x, y, name, **kw: P.put(part, f"{s}.{id}", q_(x, y, dx), s, name, **kw)
    t_ = lambda part, id, x, y, z, parent=None, **kw: sit(
        part, f"{s}.{id}", round(x + dx, 3), y, z, parent=f"{s}.{parent}" if parent else "top_cover", **kw
    )
    a("jog_rim", "jog", JX, JY, "Jog wheel, touch top")
    t_("jog_plate", "jog_plate", JX, JY, HI + 14.3, "jog", how="recess in the top of the wheel", tol=0.3)
    t_("jog_window", "jog_window", JX, 137.88, HI + 9.75, "jog", how="printed mask, seen under the clear window", tol=0.4)
    t_(
        "jog_display",
        "jog_display",
        JX,
        137.88,
        HI + 9.45,
        "jog_window",
        how="lit picture, matched in two solved views",
        tol=0.4,
    )
    t_("jog_dish", "jog_dish", JX, JY, HI - D_JOG)
    for k, x, n, w in (("in", 23.5, "Loop in, hold for a 4 beat loop", "IN"), ("out", 49.0, "Loop out", "OUT")):
        t_("dish_loop", f"dish_loop_{k}", x, 28.7, HI - D_LOOP - 0.3)
        a("key_loop", f"loop_{k}", x, 28.7, n, label=w, sublabel=f"{w} ADJUST")
    t_("dish_small", "dish_reloop", 78.5, 28.7, HI - D_SMALL - 0.3)
    a("key_reloop", "reloop", 78.5, 28.7, "Reloop / exit", label="RELOOP/EXIT", sublabel="ACTIVE LOOP")
    a("key_quantize", "quantize", 110.0, 28.7, "Quantize", cap_text="QUANTIZE")
    a("key_call", "call_back", 132.5, 28.7, "Cue / loop call, back", cap_text="◄", label="CUE/LOOP", sublabel="1/2X")
    a("key_call", "call_forward", 153.5, 28.7, "Cue / loop call, forward", cap_text="►", label="CALL", sublabel="2X")
    t_("dish_small", "dish_delete", 174.95, 28.7, HI - D_SMALL - 0.3)
    a("key_delete", "delete", 174.95, 28.7, "Delete cue or loop", label="DELETE")
    a("key_memory", "memory", 197.0, 28.7, "Memory cue or loop", label="MEMORY")
    a("key_slip_reverse", "slip_reverse", 28.3, 54.5, "Slip reverse", cap_text="SLIP REVERSE", label="REVERSE")
    a("key_quantize", "slip", 25.3, 76.5, "Slip", cap_text="SLIP", label="VINYL")
    a("knob_jog_adjust", "jog_adjust", 174.95, 60.82, "Jog adjust", label="JOG ADJUST", sublabel="LIGHT HEAVY")
    a("key_beat_sync", "beat_sync", 204.0, 98.2, "Beat sync", cap_text="BEAT SYNC", label="MASTER")
    a("key_key_sync", "key_sync", 204.0, 121.5, "Key sync", cap_text="KEY SYNC", label="RESET")
    a("key_tempo_range", "tempo_range", 204.0, 146.0, "Tempo range", label="TEMPO RANGE", sublabel="±6/±10/±16/WIDE")
    a("key_master_tempo", "master_tempo", 204.0, 163.0, "Master tempo", label="MASTER TEMPO")
    t_("well_shift", "well_shift", 25.0, 195.5, HI - W_KEY - 0.35)
    a(
        "key_shift",
        "shift",
        25.0,
        195.5,
        "Shift",
        cap_text="SHIFT",
        label="DISPLAY",
        z_base=low(round(HI - W_KEY, 2), "floor of its well", 0.5),
    )
    t_("well_search", "well_search", 25.5, 221.25, HI - W_KEY - 0.35)
    a(
        "key_search",
        "search_back",
        17.5,
        221.25,
        "Search back",
        cap_text="◄◄",
        label="TRACK SEARCH",
        z_base=low(round(HI - W_KEY, 2), "floor of its well", 0.5),
    )
    a(
        "key_search",
        "search_forward",
        33.5,
        221.25,
        "Search forward",
        cap_text="►►",
        label="SUPER FAST SEARCH",
        z_base=low(round(HI - W_KEY, 2), "floor of its well", 0.5),
    )
    a("key_transport", "cue", 25.5, 255.5, "Cue", cap_text="CUE", light=ORANGE)
    a("key_transport", "play", 25.5, 295.5, "Play / pause", cap_icon="play_pause", label="PLAY/PAUSE", light=GREEN)
    for p_, k, x, w, w2 in (
        ("key_mode", "hot_cue", 60.9, "HOT CUE", "KEYBOARD"),
        ("key_mode", "pad_fx", 83.6, "PAD FX1", "PAD FX2"),
        ("key_mode_2", "beat_jump", 106.3, "BEAT JUMP", "BEAT LOOP"),
        ("key_mode_2", "sampler", 129.0, "SAMPLER", "KEY SHIFT"),
    ):
        a(p_, f"mode_{k}", x, 236.0, f"{w.title()} mode", cap_text=w, label=w2, group_label="PAD MODE")
    a("key_page", "page_back", 147.8, 236.0, "Page back", cap_text="◄", label="PAGE", sublabel="SAMPLER BANK")
    a("key_page", "page_forward", 162.3, 236.0, "Page forward", cap_text="►", label="PAGE", sublabel="SAMPLER BANK")
    for n in range(8):
        a("pad", f"pad_{n + 1}", 65.0 + 30.0 * (n % 4), (267.0, 297.076)[n // 4], f"Pad {n + 1}")
    t_("well_tempo", "well_tempo", 195.9, 247.0, HI - W_TEMPO - 0.35)
    t_("slide_sheet", "tempo_sheet", 195.9, 247.0, HI - W_TEMPO, "well_tempo")
    P.place("tempo_cap", f"{s}.tempo_cap", *q_(195.9, 246.95, dx), HI, parent=f"{s}.tempo_sheet")
    P.control_of(
        [f"{s}.tempo_cap", f"{s}.tempo_sheet"],
        f"{s}.tempo",
        q_(195.9, 246.95, dx),
        s,
        "Tempo slider",
        "pitch_fader",
        src="M11",
        label="TEMPO",
        slot=dict(x=195.9 + dx, y0=193.8, y1=300.2, w=2.0),
        scale=dict(x0=186.9 + dx, x1=204.9 + dx, y0=197.0, y1=297.0, ticks=51, major_every=5),
        travel_mm=100.0,
        cap=dict(w=18.0, d=20.0, h=8.2, color="#141415", finish="satin", line=True, line_color="#ececec"),
    )

# ---- places: mixer --------------------------------------------------------------------------------------------------------------
m = lambda part, id, x, y, name, **kw: P.put(part, f"mixer.{id}", q_(x, y), "mixer", name, **kw)
dots = lambda r, n=9, mark=False: dict(dots=n, centre_mark=mark, r_mm=r)
m("mic_lamp", "mic_lamp", 254.40, 31.0, "Microphone on lamp")
for i, c in ((1, 280.0), (2, 352.0)):
    m("key_load", f"load_{i}", c, 24.4, f"Load track, deck {i}", cap_text="LOAD", label="INST. DOUBLES")
    m("knob_trim", f"trim_{i}", c, 66.8, f"Trim, channel {i}", label="TRIM", scale=dots(8.5))
    for k, y in (("hi", 93.6), ("mid", 121.4), ("low", 149.2)):
        m("knob_eq", f"{k}_{i}", c, y, f"{k.upper()}, channel {i}", label=k.upper(), group_label="EQ", scale=dots(9.8, 8, True))
    m(
        "knob_color",
        f"color_{i}",
        c,
        178.0,
        f"Sound color, channel {i}",
        label="COLOR",
        sublabel="LOW HI",
        scale=dict(arc=True, arc_r_mm=9.78),
    )
    m("key_hp_cue", f"cue_{i}", c, 199.5, f"Headphones cue, channel {i}", cap_text="CUE", label="TAP")
    x_ = c - 72.0 * (i - 1)
    m(
        "channel_cap",
        f"fader_{i}",
        c,
        244.55,
        f"Channel fader {i}",
        slot=dict(x=c, y0=217.3, y1=271.7, w=3.4),
        scale=dict(x0=c - 11.9, x1=c + 11.9, y0=222.51, y1=266.51, ticks=11, major_every=10),
    )
m(
    "switch_cap",
    "mic_switch",
    240.6,
    41.6,
    "Microphone switch",
    label="OFF",
    sublabel="ON",
    z_base=est(round(HI - W_SW, 2), "floor of its well", 0.6),
)
sit("well_switch_mic", "mixer.well_mic", 239.0, 41.6, est(round(HI - W_SW - 0.35, 2), "floor of its well", 0.6), "top_cover")
for i, x, c, w in ((1, 282.945, 280.0, "DECK3 DECK1"), (2, 349.066, 352.0, "DECK2 DECK4")):
    m(
        "switch_cap",
        f"input_{i}",
        x,
        43.8,
        f"Input switch, channel {i}",
        label="PHONO/ LINE",
        sublabel=w,
        z_base=est(round(HI - W_SW, 2), "floor of its well", 0.6),
    )
    sit(
        "well_switch_ch", f"mixer.well_input_{i}", c, 43.8, est(round(HI - W_SW - 0.35, 2), "floor of its well", 0.6), "top_cover"
    )
sit("browse_ring", "mixer.browse_ring", 316.0, 32.3, HI - D_BROWSE - 0.3, "top_cover")
m("browse_dial", "browse", 316.0, 32.3, "Rotary selector: turn to browse, press to go down", label="TAG TRACK")
m("key_back_view", "back", 307.775, 58.0, "Back", cap_text="BACK", label="PLAYLIST PALETTE")
m("key_back_view", "view", 324.25, 58.0, "View", cap_text="VIEW", label="RELATED TRACKS")
for k, part, y, w in (
    ("mic1", "knob_mic_level", 60.6, "MIC 1"),
    ("mic2", "knob_mic_level", 79.39, "MIC 2"),
    ("mic_hi", "knob_mic_eq", 98.21, "HI"),
    ("mic_low", "knob_mic_eq", 117.035, "LOW"),
):
    m(
        part,
        k,
        239.0,
        y,
        f'Microphone {w.replace("MIC ", "")} {"level" if "MIC" in w else "equalizer"}',
        label=w,
        group_label="LEVEL" if "MIC" in w else "EQ",
        scale=dots(7.8, 9, "MIC" not in w),
    )
m("knob_std", "aux_trim", 239.0, 146.0, "Aux trim", label="AUX", sublabel="TRIM", scale=dots(9.79))
for k, x, y, w in (
    ("dub_echo", 230.5, 169.7, "DUB ECHO"),
    ("pitch", 247.5, 169.7, "PITCH"),
    ("noise", 230.5, 186.3, "NOISE"),
    ("filter", 247.5, 186.3, "FILTER"),
):
    m("key_color_fx", f"colorfx_{k}", x, y, f"Sound color FX: {w.lower()}", cap_text=w, group_label="SOUND COLOR FX")
m(
    "knob_std",
    "phones_mixing",
    239.0,
    219.5,
    "Headphones mixing",
    label="MIXING",
    sublabel="CUE MASTER",
    group_label="HEADPHONES",
    scale=dots(9.8, 8, True),
)
m("knob_std", "phones_level", 239.0, 247.6, "Headphones level", label="LEVEL", group_label="HEADPHONES", scale=dots(9.85))
for k, x, w in (("ch1", 305.94, "CH1"), ("master_l", 314.52, "MASTER"), ("master_r", 317.43, "MASTER"), ("ch2", 326.03, "CH2")):
    m(
        "meter_column",
        f"meter_{k}",
        x,
        105.67,
        f'Level meter {k.replace("_", " ")}',
        label=w,
        sublabel="CLIP dB",
        leds=dict(count=9, pitch=5.45, y0=83.87, columns=[x], w=1.17, d=3.56, colors=MCOL, shape="rect"),
    )
m("knob_std", "sampler_level", 316.0, 149.2, "Sampler level", label="SAMPLER LEVEL", scale=dict(arc=True, arc_r_mm=9.7))
m("knob_std", "master_level", 393.0, 41.6, "Master level", label="MASTER", sublabel="LEVEL", scale=dots(9.6, 6))
m("key_hp_cue", "cue_master", 393.0, 66.6, "Headphones cue, master", cap_text="CUE")
m("knob_std", "booth_level", 393.0, 91.1, "Booth level", label="BOOTH LEVEL", scale=dots(9.6))
m("fx_display", "fx_display", 392.5, 121.4, "Beat FX display", label="BEAT FX", z_base=round(HI - 3.4, 2))
m("key_beat", "beat_back", 385.75, 143.0, "Beat, shorter", cap_text="◄", label="BEAT", sublabel="AUTO")
m("key_beat", "beat_forward", 400.25, 143.0, "Beat, longer", cap_text="►", label="BEAT", sublabel="TAP")
m(
    "knob_fx_select",
    "fx_select",
    393.08,
    167.84,
    "Beat FX select",
    rot_deg=213.0,
    label="LOW CUT ECHO",
    sublabel="FLANGER PHASER PITCH SLIP ROLL ROLL MOBIUS ENIGMA JET TRANS REVERB SPIRAL MT DELAY",
)
m("knob_ch_select", "fx_channel", 393.10, 199.46, "Beat FX channel select", rot_deg=345.0, label="SAMPLER 3 1 2 4 MASTER")
m(
    "knob_depth",
    "fx_depth",
    393.0,
    231.0,
    "Beat FX level / depth",
    label="LEVEL/DEPTH",
    sublabel="MIN MAX",
    scale=dots(9.8, 8, True),
)
m("key_fx_on", "fx_on", 393.0, 261.5, "Beat FX on / off", label="ON/OFF", sublabel="RELEASE FX")
m(
    "crossfader_cap",
    "crossfader",
    316.0,
    300.25,
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=300.3, x0=287.3, x1=344.8, w=3.4),
    scale=dict(x0=294.0, x1=338.0, y0=289.0, y1=311.6, ticks=11, major_every=10),
)

# ---- places: rear and front -------------------------------------------------------------------------------------------------------
w_ = lambda x, z, src="M31", tol=0.12: (drw(x, src, "centre in the drawing", tol), drw(z, src, "centre in the drawing", tol))
r_ = lambda part, id, x, z, name, **kw: P.put(part, f"rear.{id}", w_(x, z), "rear", name, face="rear", **kw)
P.place(
    "rear_plate",
    "rear_plate",
    est(304.5, "middle of the openings from USB to BOOTH", 3),
    est(3.3, "right behind the wall", 0.8),
    est(26.0, "middle of the openings", 2),
    parent="upper_case",
    face="rear",
)
for k, g in (("master2", "MASTER 2"), ("ch2", "CH2"), ("ch1", "CH1"), ("aux", "AUX")):
    for c_, e, w in (("red", 7.0, "R"), ("white", -7.0, "L")):
        r_(
            f"rca_{c_}",
            f"{k}_{w.lower()}",
            RCAX[k] + e,
            20.35,
            f'{g.title() if "MASTER" in g else g} {"right" if w == "R" else "left"}',
            label=w,
            group_label=g,
        )
    P.place(
        "screw_socket",
        f"rear.{k}_screw",
        *[v for v in (bk(RCAX[k], "middle between R and L", 0.3), 0.0)],
        rp(27.4, "screw above the pair", 0.4),
        face="rear",
        parent="rear_plate",
    )
for k, w, x, g in (("booth_r", "R", 501.0, "BOOTH"), ("booth_l", "L", 482.0, "BOOTH")):
    r_(
        "jack_63_rear",
        k,
        x,
        20.35,
        f'Booth out {"right" if w == "R" else "left"}, balanced',
        label=w,
        sublabel="BALANCED",
        group_label=g,
    )
r_("jack_63_rear", "mic2", 195.95, 20.35, "Microphone 2 in, balanced", label="MIC2", sublabel="BALANCED")
r_("combo", "mic1", 232.9, 28.85, "Microphone 1 in, balanced", label="MIC1", sublabel="BALANCED")
for k, w, x in (("r", "R", 410.2), ("l", "L", 384.2)):
    r_(
        "xlr_male",
        f"master1_{k}",
        x,
        26.35,
        f'Master 1 out {"right" if w == "R" else "left"}, balanced',
        label=w,
        group_label="MASTER 1",
        sublabel="1 GND 2 HOT 3 COLD",
    )
    for n, e in enumerate((9.7, -9.7)):
        P.place(
            "screw_socket",
            f"rear.xlr_{k}_screw_{n + 1}",
            bk(round(x + e, 2), "middle of the lobe", 0.3),
            0.0,
            bk(round(26.35 + e, 2), "middle of the lobe", 0.3),
            face="rear",
            parent="rear_plate",
        )
for n, (x, z) in enumerate(((242.65, 40.1), (223.15, 17.6))):
    P.place(
        "screw_socket",
        f"rear.combo_screw_{n + 1}",
        bk(x, "middle of the lobe", 0.3),
        0.0,
        bk(z, "middle of the lobe", 0.3),
        face="rear",
        parent="rear_plate",
    )
r_("dc_in", "dc_in", 556.0, 20.35, "DC in, 12 V", label="DC IN", sublabel="12 V")
r_("power_key", "power", 527.5, 19.35, "Power", label="STANDBY", sublabel="ON")
for n, x in enumerate((518.1, 536.9)):
    P.place(
        "power_guard",
        f"rear.power_guard_{n + 1}",
        bk(x, "F27 / F503"),
        0.0,
        bk(19.35, "F27 / F503"),
        face="rear",
        parent="upper_case",
    )
P.place("cable_hook", "rear.cable_hook", bk(593.8, "F29"), 0.0, bk(27.38, "F29"), face="rear", parent="upper_case")
P.place("screw_wall", "rear.hook_screw", bk(593.8, "F376"), 0.0, bk(21.85, "F376"), face="rear", parent="upper_case")
for n, x in enumerate((213.0, 433.0)):
    P.place(
        "screw_wall",
        f"rear.wall_screw_{n + 1}",
        drw(x, "M11", "middle of the head behind the rear edge", 0.15),
        0.0,
        rp(20.2, "height on both close photos", 0.5),
        face="rear",
        parent="upper_case",
    )
r_("rear_slide", "phono_ch2", 325.0, 18.85, "CH2 line / phono", label="LINE", sublabel="PHONO")
r_("rear_slide", "phono_ch1", 307.0, 18.85, "CH1 line / phono", label="LINE", sublabel="PHONO")
r_("rear_slide", "aux_gain", 165.3, 18.85, "Aux gain", label="GAIN", sublabel="12dB 0dB")
r_("ground_terminal", "ground", 316.0, 33.45, "Signal ground", label="SIGNAL GND")
r_("att_knob", "mic1_att", 255.3, 20.35, "Microphone 1 attenuator", label="ATT.", sublabel="0dB")
r_("att_knob", "mic2_att", 180.95, 20.35, "Microphone 2 attenuator", label="ATT.", sublabel="0dB")
r_("usb_b", "usb", 111.38, 19.54, "USB, to the computer", label="USB")
P.place(
    "screw_socket",
    "rear.usb_screw",
    bk(111.38, "middle of the USB socket", 0.3),
    0.0,
    rp(27.4, "screw above the socket", 0.4),
    face="rear",
    parent="rear_plate",
)
r_("lock_slot", "lock", 50.5, 20.35, "Security slot")
P.put("phones_63", "front.phones_63", w_(186.4, 20.25, "M33"), "front", "Headphones, 6.35 mm", face="front", label="PHONES")
P.put("phones_35", "front.phones_35", w_(206.4, 20.25, "M33"), "front", "Headphones, 3.5 mm", face="front", label="PHONES")

# ---- printing: every word with its box, read letter by letter from the vector drawing ----------------------------------------------
W1, W2, DARK = "#dedede", "#b0b0b0", "#1a1a1b"  # main words, second functions, letters in filled boxes
RL, VL, OL, BL, GL = "#e66767", "#b073ff", "#ff9a3c", "#289bf7", "#c8f000"  # letters on lit keys
rnd = lambda *v: [round(float(q), 2) for q in v]


def say(t, x0, y0, x1, y1, dx=0.0, color=W1, src="M11", **k):
    P.print(
        "printed_text", rnd(x0 + dx, y0, x1 + dx, y1), src, text=t, size_mm=k.pop("size_mm", round(y1 - y0, 2)), color=color, **k
    )


def line(pts, w=0.5, dx=0.0, color=W1, src="M11", **k):
    pts = [rnd(x + dx, y) for x, y in pts]
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    P.print(
        "printed_line",
        rnd(min(xs) - w / 2, min(ys) - w / 2, max(xs) + w / 2, max(ys) + w / 2),
        src,
        points=pts,
        line_mm=w,
        color=color,
        **k,
    )


def frame(t, x0, y0, x1, y1, dx=0.0, w=0.3, r=0.7, tb=None, color=W2, src="M11", **k):
    """a word in a thin frame: x0..y1 = outside of the frame, tb = box of the word"""
    P.print(
        "printed_box",
        rnd(x0 + dx, y0, x1 + dx, y1),
        src,
        text=t,
        text_color=color,
        color=color,
        inner=rnd(x0 + w + dx, y0 + w, x1 - w + dx, y1 - w),
        line_mm=w,
        corner_r=r,
        note="thin frame, not filled",
        **({"text_box": rnd(tb[0] + dx, tb[1], tb[2] + dx, tb[3])} if tb else {}),
        **k,
    )


def tag(t, x0, y0, x1, y1, dx=0.0, r=0.9, tb=None, color=W2, text_color=DARK, src="M11", **k):
    P.print(
        "printed_box",
        rnd(x0 + dx, y0, x1 + dx, y1),
        src,
        text=t,
        text_color=text_color,
        color=color,
        corner_r=r,
        note="filled field, the letters show the panel",
        **({"text_box": rnd(tb[0] + dx, tb[1], tb[2] + dx, tb[3])} if tb else {}),
        **k,
    )


def sq(pts, d, dx=0.0, color=W1, **k):
    pts = [rnd(x + dx, y) for x, y in pts]
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    P.print(
        "printed_dots",
        rnd(min(xs) - d / 2, min(ys) - d / 2, max(xs) + d / 2, max(ys) + d / 2),
        "M11",
        points=pts,
        dot_mm=d,
        color=color,
        **k,
    )


def ring_dots(cx, cy, r, angles, d, dashes=None, mark=None, dx=0.0, color=W1, src="M11", face="top", **k):
    """dots of a knob scale: dashes = (angles, r0, r1, w) end marks, mark = (r0, r1, w) centre mark at the rear"""
    q = max([r + d / 2] + ([dashes[2]] if dashes else []) + ([mark[1]] if mark else []))
    cx += dx
    P.print(
        "printed_dots",
        rnd(cx - q, cy - q, cx + q, cy + q),
        src,
        face=face,
        centre=rnd(cx, cy),
        r_mm=r,
        dot_mm=d,
        angles_deg=list(angles),
        color=color,
        **({"end_dashes": dict(angles_deg=list(dashes[0]), r0=dashes[1], r1=dashes[2], w=dashes[3])} if dashes else {}),
        **k,
    )
    if mark:
        line([(cx, cy - mark[1]), (cx, cy - mark[0])], mark[2], color=color, src=src, note="centre mark")


LV = {"framed": 1.52, "disc": 1.52, "metal": 1.02}  # tops of the keys above the top face
for dx, left in ((0.0, True), (DX, False)):
    # rear row
    sq([(11.97, 17.1)], 0.7, dx, shape="square")
    say("IN /", 13.93, 15.86, 19.51, 18.41, dx)
    line([(20.18, 17.1), (22.48, 17.1)], 0.53, dx)
    say("4 BEAT", 23.47, 15.91, 35.07, 18.35, dx)
    say("OUT", 45.49, 15.82, 52.52, 18.40, dx)
    say("RELOOP/EXIT", 67.17, 18.07, 89.66, 20.56, dx)
    say("CUE/LOOP", 134.09, 18.06, 151.92, 20.56, dx)
    say("CALL", 138.86, 22.88, 147.15, 25.37, dx)
    say("DELETE", 168.89, 18.12, 181.12, 20.50, dx)
    say("MEMORY", 189.65, 18.06, 204.36, 20.55, dx)
    for a_, b_ in ((31.35, 41.15), (56.89, 73.10), (136.73, 149.28), (157.70, 169.45), (180.45, 193.00)):
        line([(a_, 28.71), (b_, 28.71)], 0.5, dx, note="line that joins the keys of one group")
    tag("IN ADJUST", 15.44, 38.56, 31.57, 42.56, dx, tb=(16.53, 39.50, 30.68, 41.61))
    tag("OUT ADJUST", 39.20, 38.56, 58.80, 42.56, dx, tb=(40.52, 39.55, 57.48, 41.62))
    frame("ACTIVE LOOP", 68.98, 36.19, 88.03, 39.41, dx, 0.26, 0.44, (70.15, 36.77, 86.86, 38.83))
    say("1/2X", 129.76, 36.85, 135.25, 38.84, dx, W2)
    tag("LOOP", 138.04, 35.88, 147.97, 39.80, dx, tb=(139.4, 36.85, 146.6, 38.85))
    say("2X", 151.95, 36.94, 155.06, 38.85, dx, W2)
    say("JOG ADJUST", 164.00, 46.01, 185.51, 48.59, dx)
    say("LIGHT", 164.32, 70.45, 171.50, 72.34, dx)
    say("HEAVY", 178.27, 70.50, 186.22, 72.30, dx)
    ring_dots(
        174.95, 60.82, 9.6, [a for a in range(-120, 121, 24) if a], 0.62, ((144, 216), 7.2, 10.66, 0.56), (7.2, 10.64, 0.56), dx
    )
    # left column
    frame("REVERSE", 16.15, 59.69, 40.45, 62.99, dx, tb=(22.08, 60.30, 34.53, 62.39))
    frame("VINYL", 16.15, 81.75, 34.55, 85.04, dx, tb=(21.39, 82.40, 29.31, 84.39))
    sq([(17.54, 187.2), (19.05, 187.2)], 0.57, dx, W2, shape="square")
    say("DISPLAY", 20.36, 186.15, 31.94, 188.25, dx, W2)
    sq([(5.5, 211.2)], 0.8, dx, shape="square")
    say("TRACK SEARCH/", 6.9, 209.90, 31.6, 212.51, dx)
    line([(32.3, 211.27), (34.9, 211.27)], 0.6, dx)
    say("SEARCH", 35.4, 209.98, 48.09, 212.45, dx)
    line(
        [(9.5, 229.0), (9.95, 230.5), (11.0, 231.85), (13.1, 232.6)],
        0.28,
        dx,
        W2,
        note="thin curved arrow with a pointed head at its upper end",
    )
    say("SUPER FAST SEARCH", 14.2, 230.1, 40.18, 232.2, dx, W2)
    # right column
    frame("MASTER", 197.23, 105.40, 210.77, 108.70, dx)
    frame("RESET", 197.23, 128.70, 210.77, 132.00, dx)
    say("TEMPO RANGE", 193.76, 134.45, 214.24, 136.91, dx)
    say("±6/±10/±16/WIDE", 193.96, 137.87, 214.17, 139.84, dx)
    say("MASTER TEMPO", 193.50, 154.38, 214.51, 156.85, dx)
    # letters on the keys
    say("QUANTIZE", 102.55, 27.54, 117.46, 30.05, dx, RL, level=LV["framed"])
    say("◄", 131.22, 27.73, 133.24, 29.75, dx, level=LV["metal"])
    say("►", 152.82, 27.72, 154.84, 29.74, dx, level=LV["metal"])
    say("SLIP REVERSE", 18.92, 53.17, 37.69, 55.85, dx, RL, level=LV["framed"])
    say("SLIP", 21.60, 75.18, 29.01, 77.84, dx, RL, level=LV["framed"])
    say("BEAT", 200.89, 96.03, 207.21, 97.87, dx, level=LV["disc"])
    say("SYNC", 200.69, 98.48, 207.32, 100.39, dx, level=LV["disc"])
    say("KEY", 201.62, 119.36, 206.39, 121.17, dx, BL, level=LV["disc"])
    say("SYNC", 200.69, 121.78, 207.32, 123.69, dx, BL, level=LV["disc"])
    frame("SHIFT", 19.11, 193.57, 30.88, 197.42, dx, 0.3, 0.68, (20.3, 194.2, 29.7, 196.8), W1, level=0.75)
    say("◄◄", 15.11, 220.34, 19.50, 222.16, dx, level=0.55)
    say("►►", 31.50, 220.34, 35.90, 222.16, dx, level=0.55)
    for t, x0, x1 in (
        ("HOT CUE", 54.46, 67.30),
        ("PAD FX1", 77.50, 89.54),
        ("BEAT JUMP", 99.78, 113.00),
        ("SAMPLER", 122.39, 135.68),
    ):
        say(t, x0, 234.70, x1, 237.32, dx, VL, level=LV["framed"])
    say("◄", 146.7, 235.05, 148.85, 236.95, dx, RL, level=LV["framed"])
    say("►", 161.2, 235.05, 163.4, 236.95, dx, RL, level=LV["framed"])
    say("CUE", 21.38, 253.93, 29.62, 257.11, dx, OL, level=1.95)
    say("►/II", 20.32, 293.92, 30.68, 297.07, dx, GL, level=1.95, note="play triangle, slash, two bars")
    # jog and pads
    say("REV", 60.44, 218.36, 66.69, 220.74, dx)
    say("−", 62.03, 215.01, 64.53, 215.37, dx)
    say("FWD", 151.80, 218.36, 158.96, 220.74, dx)
    say("+", 154.14, 213.94, 156.63, 216.44, dx)
    P.print(
        "printed_arc_text",
        rnd(45.0 + dx, 50.0, 77.0 + dx, 78.0),
        "M11",
        text="GRID ADJUST / SLIDE",
        centre=rnd(110.0 + dx, 138.0),
        r_mm=87.18,
        from_deg=-45.5,
        to_deg=-23.3,
        size_mm=2.4,
        color=W2,
    )
    for f_, n_ in (
        ("F8774", "curved frame round GRID ADJUST / SLIDE with an arrow head at each end: outer edge"),
        ("F8773", "the same frame: inner edge"),
    ):
        line(
            [(x, y) for x, y in simplify([list(p) for p in T[f_].pts], 0.06)] + [tuple(T[f_].pts[0])],
            0.12,
            dx,
            W2,
            note=n_ + "; the space between both outlines is printed, about 0.5 mm wide",
        )
    for f_ in ("F8806", "F8807"):
        line(
            [(x, y) for x, y in simplify([list(p) for p in T[f_].pts], 0.05)] + [tuple(T[f_].pts[0])],
            0.12,
            dx,
            note="outline of a thin arrow that follows the jog; printed solid",
        )
    say("PAD MODE", 85.94, 226.87, 104.07, 229.45, dx)
    say("PAGE", 150.52, 226.88, 159.59, 229.46, dx)
    [
        line([(a_, 228.16), (b_, 228.16)], 0.5, dx)
        for a_, b_ in ((53.40, 84.46), (105.55, 136.60), (143.05, 149.02), (161.09, 167.06))
    ]
    for t, x0, *tb in (
        ("KEYBOARD", 52.9, 54.30, 242.28, 67.47, 244.37),
        ("PAD FX2", 75.6, 78.47, 242.33, 88.66, 244.33),
        ("BEAT LOOP", 98.3, 99.55, 242.28, 113.23, 244.38),
        ("KEY SHIFT", 121.0, 122.75, 242.31, 135.32, 244.41),
    ):
        frame(t, x0, 241.67, x0 + 16.0, 244.97, dx, tb=tb)
    frame("◄ SAMPLER BANK ►", 142.55, 241.67, 167.55, 244.97, dx, tb=(143.39, 242.29, 166.80, 244.39))
    say("PLAY/PAUSE", 14.72, 275.34, 36.28, 277.99, dx)
    for y in (255.5, 295.5):
        P.print(
            "printed_arc",
            rnd(25.5 - 16.68 + dx, y - 16.68, 25.5 + 16.68 + dx, y + 16.68),
            "TOP",
            centre=rnd(25.5 + dx, y),
            r_outer=16.675,
            arcs=[dict(a0=0, a1=359.9, w0=0.72, w1=0.72)],
            color=W1,
            note="white ring round the opening of the key",
        )
    # tempo
    say("−", 180.85, 196.76, 183.25, 197.12, dx)
    say("0", 181.18, 245.64, 182.92, 248.24, dx)
    say("+", 180.86, 295.75, 183.24, 298.13, dx)
    sq([(182.046, round(y0 + 2 * k, 3)) for y0 in (200.816, 250.951) for k in range(22)], 0.6, dx)
    T_FLOOR = round(-(W_TEMPO - 0.27), 2)
    for k in range(51):
        line(
            [(195.9 - (9.0 if k % 5 == 0 else 8.0), 197.0 + 2 * k), (195.9 + (9.0 if k % 5 == 0 else 8.0), 197.0 + 2 * k)],
            0.4 if k % 5 == 0 else 0.2,
            dx,
            level=T_FLOOR,
        )
    say("TEMPO", 189.82, 302.82, 201.98, 305.46, dx, level=T_FLOOR)
    P.print(
        "recess",
        rnd(194.9 + dx, 193.8, 196.9 + dx, 300.2),
        "M11",
        color="#030303",
        level=T_FLOOR + 0.01,
        note="slot of the tempo slider",
    )
    # jog window
    cx, cy, g = 110.0 + dx, 137.88, 9.85
    jt = lambda t, r_, a0, a1, h_, c, **k: P.print(
        "printed_arc_text",
        rnd(cx - r_ - 3, cy - r_ - 3, cx + r_ + 3, cy + r_ + 3),
        "M11",
        text=t,
        centre=rnd(cx, cy),
        r_mm=r_,
        from_deg=a0,
        to_deg=a1,
        size_mm=h_,
        color=c,
        level=g,
        **k,
    )
    jt("DECK", 22.88, -9.0, 9.6, 2.0, "#c9c9c9")
    jt("SYNC", 24.3, 233.1, 214.8, 2.0, "#e8e8e8", reads="from outside", note="bright white while synced")
    jt("BEAT SYNC", 24.3, 198.6, 161.1, 2.0, "#7d7d7d", reads="from outside", note="grey: not lit in the maker picture")
    jt("MASTER", 24.3, 145.3, 123.7, 2.0, "#ff9a2a", reads="from outside", note="amber while this deck is the master")
    P.print(
        "printed_arc",
        rnd(cx - 24, cy - 24, cx + 24, cy),
        "M11",
        centre=rnd(cx, cy),
        r_outer=24.02,
        arcs=[dict(a0=-34.3, a1=-12.9, w0=0.32, w1=0.32), dict(a0=12.9, a1=34.3, w0=0.32, w1=0.32)],
        color="#c9c9c9",
        level=g,
    )
    P.print(
        "printed_arc",
        rnd(cx - 24, cy, cx + 24, cy + 24),
        "M11",
        centre=rnd(cx, cy),
        r_outer=23.41,
        arcs=[dict(a0=148.3, a1=157.9, w0=0.32, w1=0.32), dict(a0=202.1, a1=211.7, w0=0.32, w1=0.32)],
        color="#7d7d7d",
        level=g,
    )
    for t, x, on in ((("3", 92.54, False), ("1", 127.13, True)) if left else (("2", 92.54, True), ("4", 127.13, False))):
        say(
            t,
            x - 1.05,
            118.91,
            x + 1.05,
            121.91,
            dx,
            "#e8e8e8" if on else "#2f6bd8",
            level=g,
            note="bright when this deck is chosen",
        )
P.print("printed_icon", rnd(106.75, 7.05, 113.26, 11.05), "M11", icon="laptop", color=W1)
line([(110.0, 4.0), (110.0, 6.05)], 0.5)
P.print("printed_icon", rnd(525.33, 7.05, 529.67, 11.88), "M11", icon="power", color=W1)
line([(527.5, 4.0), (527.5, 6.05)], 0.5)
frame(
    "WAKE UP",
    512.92,
    33.89,
    531.08,
    37.19,
    0.0,
    tb=(515.86, 34.52, 528.34, 36.57),
    ends="chequered: fine round dots 0.3 mm, 0.6 mm apart",
)

# ---- printing: mixer
two = lambda f, *a, **k: [f(*a, dx=e, **k) for e in (0.0, 72.0)]
say("MIC", 235.29, 18.09, 242.71, 21.18)
say("MASTER", 384.63, 18.08, 401.44, 21.18)
say("LEVEL", 388.11, 27.35, 398.28, 29.83)
two(sq, [(268.38, 18.05), (270.12, 18.05)], 0.57, shape="square")
two(say, "INST.", 271.63, 17.02, 277.67, 19.13)
two(say, "DOUBLES", 279.30, 17.01, 292.31, 19.13)
two(say, "LOAD", 275.54, 23.12, 284.46, 25.68, level=1.35)
say("OFF", 232.13, 32.86, 237.28, 34.90)
say("ON", 241.53, 32.86, 245.28, 34.90)
line([(246.9, 33.85), (254.38, 33.85), (254.38, 32.8)], 0.3)
sq([(237.5, 36.1), (240.51, 36.1)], 1.0)
say("PHONO/", 263.61, 34.03, 273.34, 36.20)
say("LINE", 265.89, 36.86, 271.06, 38.93)
say("DECK3", 275.48, 34.03, 284.80, 36.20)
say("DECK1", 287.17, 34.03, 295.98, 36.15)
sq([(276.95, 38.27), (279.95, 38.27), (282.94, 38.27)], 1.0)
line([(272.4, 37.3), (274.6, 38.27), (276.95, 38.27)], 0.3)
line([(283.94, 38.27), (287.4, 38.27), (287.4, 37.15)], 0.3)
say("DECK2", 335.68, 34.04, 345.13, 36.21)
say("DECK4", 347.07, 34.06, 356.42, 36.23)
say("PHONO/", 359.23, 34.06, 368.96, 36.23)
say("LINE", 361.50, 36.89, 366.68, 38.97)
sq([(348.91, 38.27), (351.91, 38.27), (354.91, 38.27)], 1.0)
line([(344.45, 37.15), (344.45, 38.27), (347.91, 38.27)], 0.3)
line([(355.4, 38.27), (357.3, 38.27), (359.5, 37.3)], 0.3)
line([(315.9, 51.6), (317.9, 51.6)], 0.5)
say("TAG TRACK", 318.53, 50.53, 331.94, 52.70)
say("BACK", 303.9, 56.85, 311.6, 59.15, level=1.35)
say("VIEW", 320.6, 56.85, 327.9, 59.15, level=1.35)
for x0, a_, *A in ((300.99, "PLAYLIST", 301.82, 64.06, 313.68, 66.30), (317.55, "RELATED", 318.48, 64.16, 330.14, 66.30)):
    P.print("printed_frame", rnd(x0, 63.35, x0 + 13.52, 69.48), "M11", line_mm=0.3, corner_r=0.7, color=W2)
    say(a_, *A, color=W2)
say("PALETTE", 302.25, 66.66, 313.25, 68.80, color=W2)
say("TRACKS", 318.94, 66.56, 329.68, 68.80, color=W2)
two(say, "TRIM", 275.81, 53.81, 284.07, 56.30)
two(say, "−∞", 271.70, 74.86, 275.10, 76.86)
two(say, "+9", 284.97, 74.80, 288.85, 76.84)
two(ring_dots, 280.0, 66.8, 8.5, range(-120, 121, 30), 1.0, ((150, 210), 6.5, 9.0, 0.5))
two(say, "HI", 278.53, 79.39, 281.47, 81.87)
two(say, "MID", 276.95, 107.14, 283.05, 109.62)
two(say, "LOW", 276.22, 134.98, 283.75, 137.59)
for y in (0.0, 27.8, 55.6):
    two(say, "−26", 271.35, 103.74 + y, 274.34, 105.77 + y)
    two(say, "+6", 285.38, 103.76 + y, 289.20, 105.79 + y)
    two(
        ring_dots,
        280.0,
        round(93.6 + y, 2),
        9.8,
        [a for a in range(-120, 121, 30) if a],
        1.0,
        ((150, 210), 7.36, 10.47, 0.5),
        (7.43, 10.54, 0.5),
    )
say("EQ", 264.13, 119.99, 268.58, 122.80)
say("EQ", 363.79, 119.99, 368.24, 122.80)
for L_ in ([(268.3, 93.55), (266.33, 93.55), (266.33, 118.55)], [(266.33, 124.24), (266.33, 149.22), (268.3, 149.22)]):
    line(L_, 0.3)
    line([(632.0 - x, y) for x, y in L_], 0.3)
say("MIC 1", 220.36, 59.28, 228.40, 61.83)
say("MIC 2", 220.07, 78.14, 228.68, 80.69)
say("HI", 222.90, 96.96, 225.85, 99.44)
say("LOW", 220.56, 115.69, 228.19, 118.30)
say("LEVEL", 249.40, 68.45, 259.37, 70.88)
say("EQ", 252.36, 106.34, 256.72, 109.06)
for L_ in (
    [(251.9, 60.57), (254.4, 60.57), (254.4, 67.29)],
    [(254.4, 72.37), (254.4, 79.37), (251.9, 79.37)],
    [(251.9, 98.19), (254.4, 98.19), (254.4, 104.9)],
    [(254.4, 110.34), (254.4, 116.99), (251.9, 116.99)],
):
    line(L_, 0.3)
for y in (60.6, 79.39):
    say("−∞", 230.8, y + 6.5, 234.2, y + 8.5)
    say("0", 244.2, y + 6.45, 245.55, y + 8.47)
    ring_dots(239.0, y, 7.8, range(-120, 121, 30), 0.9, ((150, 210), 5.47, 8.47, 0.5))
for y in (98.21, 117.035):
    say("−12", 230.46, y + 6.5, 233.05, y + 8.45)
    say("+12", 244.6, y + 6.5, 249.46, y + 8.45)
    ring_dots(239.0, y, 7.8, [a for a in range(-120, 121, 30) if a], 0.9, ((150, 210), 5.47, 8.47, 0.5), (5.53, 8.53, 0.5))
say("CUE", 389.41, 65.27, 396.45, 67.95, color=OL, level=LV["framed"])
two(say, "CUE", 276.40, 198.17, 283.44, 200.85, color=OL, level=LV["framed"])
say("−∞", 383.70, 50.86, 387.10, 52.86)
say("0", 398.96, 50.81, 400.31, 52.83)
ring_dots(393.0, 41.6, 9.6, (0, 30, 240, 270, 300, 330), 1.0, ((150, 210), 7.4, 10.02, 0.5))
P.print(
    "printed_arc",
    rnd(400.0, 35.8, 404.0, 47.4),
    "M11",
    centre=rnd(393.0, 41.6),
    r_outer=10.84,
    arcs=[dict(a0=58, a1=121, w0=0.5, w1=0.5)],
    end_ticks_mm=1.2,
    centre_tick_mm=1.0,
    color=W1,
    note="bracket in place of the dots at 60, 90 and 120 degrees",
)
say("BOOTH", 381.45, 76.81, 393.10, 79.38)
say("LEVEL", 394.57, 76.87, 404.85, 79.32)
say("−∞", 383.70, 100.36, 387.10, 102.36)
say("0", 398.96, 100.31, 400.31, 102.33)
ring_dots(393.0, 91.1, 9.6, range(-120, 121, 30), 1.0, ((150, 210), 7.4, 10.02, 0.5))
say("CH1", 303.42, 73.97, 308.38, 76.08)
say("MASTER", 310.70, 74.02, 321.44, 76.02)
say("CH2", 323.49, 73.97, 328.92, 76.08)
say("CLIP", 313.23, 78.02, 318.93, 80.01, color="#e8483f")
for k, t in enumerate(("12", "9", "6", "3", "0", "−6", "−12", "−18", "−24")):
    y = 82.80 + 5.465 * k
    wd = {1: 1.4, 2: 2.9, 3: 4.2}[len(t)]
    for e in (0.0, 11.5):
        say(t, round(310.25 - wd / 2, 2) + e, y, round(310.25 + wd / 2, 2) + e, y + 2.05)
say("dB", 308.62, 130.56, 311.93, 132.50)
say("dB", 320.12, 130.56, 323.43, 132.50)
say("AUX", 234.75, 127.55, 243.26, 130.59)
say("TRIM", 234.88, 132.40, 243.15, 134.88)
say("−∞", 230.31, 156.26, 233.70, 158.26)
say("+9", 244.38, 156.21, 248.19, 158.23)
ring_dots(239.0, 146.0, 9.79, range(-120, 121, 30), 1.0, ((150, 210), 7.4, 10.52, 0.5))
say("BEAT FX", 384.36, 106.89, 401.64, 109.87)
say("BEAT", 388.52, 133.65, 397.48, 136.15)
say("◄", 384.7, 142.0, 386.8, 144.0, level=1.35)
say("►", 399.2, 142.0, 401.3, 144.0, level=1.35)
line([(391.2, 143.0), (394.8, 143.0)], 0.5, note="line between the two BEAT keys")
tag("AUTO", 380.91, 148.35, 390.59, 151.65, r=0.7)
tag("TAP", 395.41, 148.35, 405.08, 151.65, r=0.7)
say("SAMPLER LEVEL", 301.95, 134.97, 330.06, 137.59)
say("−∞", 307.10, 159.06, 310.50, 161.06)
say("0", 322.36, 159.01, 323.71, 161.03)
P.print(
    "printed_arc",
    rnd(306.0, 139.2, 326.4, 158.4),
    "M11",
    centre=rnd(316.0, 149.2),
    arcs=[
        dict(a0=a0, a1=a1, w0=w0, w1=w1)
        for a0, a1, w0, w1 in (
            (-151.8, -91.4, 0.40, 0.47),
            (-88.7, -46.4, 0.47, 0.58),
            (-43.7, -1.3, 0.60, 0.70),
            (1.4, 43.8, 0.76, 1.30),
            (46.4, 88.8, 1.42, 1.71),
            (91.4, 151.8, 1.79, 1.85),
        )
    ],
    r_outer=10.3,
    r_inner=8.65,
    color=W1,
    note="level scale in six pieces that grow wider; the inner edge stays near 8.6 mm",
)
for t, *b in (
    ("ENIGMA JET", 380.74, 156.01, 392.12, 157.54),
    ("TRANS", 379.86, 159.00, 386.72, 160.55),
    ("REVERB", 377.06, 162.26, 384.50, 163.75),
    ("SPIRAL", 376.12, 165.47, 383.41, 167.03),
    ("MT DELAY", 373.23, 169.02, 383.72, 170.51),
    ("ECHO", 378.97, 172.22, 384.62, 173.77),
    ("LOW CUT", 378.93, 175.46, 388.11, 177.01),
    ("ECHO", 382.56, 177.70, 388.20, 179.25),
    ("FLANGER", 395.02, 156.01, 404.34, 157.54),
    ("PHASER", 398.26, 159.00, 406.46, 160.55),
    ("PITCH", 401.46, 162.23, 407.35, 163.78),
    ("SLIP ROLL", 402.39, 165.48, 412.34, 167.02),
    ("ROLL", 402.51, 168.99, 407.77, 170.54),
    ("MOBIUS", 401.44, 172.24, 409.4, 173.77),
    ("MOBIUS", 398.36, 175.47, 406.3, 176.99),
    ("3", 384.89, 190.46, 386.26, 192.48),
    ("1", 389.65, 187.91, 390.48, 189.85),
    ("2", 394.94, 187.87, 396.27, 189.85),
    ("4", 399.54, 190.50, 400.92, 192.44),
    ("SAMPLER", 372.34, 196.16, 383.54, 198.22),
    ("MASTER", 402.56, 196.15, 412.33, 198.21),
):
    say(t, *b)
P.print("printed_icon", rnd(410.0, 172.24, 412.44, 173.77), "M11", icon="saw wave", color=W1)
P.print("printed_icon", rnd(406.9, 175.47, 409.56, 176.99), "M11", icon="triangle wave", color=W1)
two(say, "COLOR", 274.01, 164.87, 286.00, 167.46)
two(say, "LOW", 267.89, 187.47, 274.00, 189.56)
two(say, "HI", 286.41, 187.52, 288.77, 189.51)
say("SOUND COLOR FX", 299.89, 176.60, 332.13, 179.44)
for c in (280.0, 352.0):
    P.print(
        "printed_arc",
        rnd(c - 9.8, 168.7, c + 9.8, 188.3),
        "M11",
        centre=rnd(c, 178.48),
        r_outer=9.78,
        arcs=[dict(a0=2.4, a1=146.5, w0=0.59, w1=1.48), dict(a0=-146.5, a1=-2.4, w0=1.48, w1=0.59)],
        color=W1,
        note="two arcs that grow wider from the rear to the front",
    )
for t, *b in (
    ("DUB", 227.93, 167.50, 233.07, 169.40),
    ("ECHO", 227.12, 169.95, 233.97, 171.90),
    ("PITCH", 243.98, 168.75, 250.99, 170.64),
    ("NOISE", 226.80, 185.33, 234.21, 187.28),
    ("FILTER", 243.36, 185.38, 251.65, 187.24),
):
    say(t, *b, color="#d9dfe8", level=LV["framed"])
say("HEADPHONES", 225.31, 197.39, 253.52, 200.49)
say("MIXING", 233.03, 205.29, 244.98, 207.87)
say("CUE", 226.56, 228.05, 232.11, 230.12)
say("MASTER", 245.88, 228.05, 257.08, 230.12)
say("LEVEL", 233.97, 233.54, 244.33, 236.03)
say("−∞", 230.30, 257.76, 233.70, 259.76)
say("0", 245.16, 257.70, 246.51, 259.73)
ring_dots(239.0, 219.5, 9.8, [a for a in range(-120, 121, 30) if a], 1.0, ((150, 210), 7.4, 10.52, 0.5), (7.4, 10.52, 0.5))
ring_dots(239.0, 247.6, 9.85, range(-120, 121, 30), 1.0, ((150, 210), 7.32, 10.43, 0.5))
two(frame, "TAP", 268.0, 204.82, 292.0, 208.12, tb=(277.49, 205.48, 282.52, 207.47))
for t, *b in (("PERFORMANCE", 304.19, 200.78, 327.82, 203.13), ("DJ CONTROLLER", 303.15, 204.50, 328.86, 206.85)):
    say(t, *b)
say("1", 278.44, 210.44, 280.37, 215.03)
say("2", 350.23, 210.40, 353.38, 215.08)
say("LEVEL/DEPTH", 381.31, 216.46, 405.09, 219.01)
say("MIN", 381.88, 241.28, 386.64, 243.23)
say("MAX", 399.12, 241.28, 405.05, 243.23)
ring_dots(393.0, 231.0, 9.8, [a for a in range(-120, 121, 30) if a], 1.0, ((150, 210), 7.4, 10.51, 0.5), (7.4, 10.51, 0.5))
say("ON/OFF", 387.02, 245.92, 398.99, 248.24)
frame("RELEASE FX", 383.06, 274.80, 402.95, 278.08, tb=(384.70, 275.39, 401.30, 277.49))
for k in range(11):
    y = 221.55 + 4.4 * k
    t = str(10 - k)
    wd = 2.83 if k == 0 else 1.45
    for e in (0.0, 35.65):
        say(t, round(298.19 - wd / 2, 2) + e, y, round(298.19 + wd / 2, 2) + e, y + 2.02)
    for e in (0.0, 72.0):
        line([(268.12 + e, 222.51 + 4.4 * k), (291.92 + e, 222.51 + 4.4 * k)], 0.5 if k in (0, 10) else 0.3)
for k in range(11):
    line([(294.0 + 4.4 * k, 289.0), (294.0 + 4.4 * k, 311.6)], 0.5 if k in (0, 5, 10) else 0.3)
say("‹", 273.75, 298.26, 275.86, 302.26)
say("A", 278.11, 298.29, 281.90, 302.26)
say("B", 350.94, 298.29, 354.2, 302.26)
say("›", 356.15, 298.26, 358.26, 302.26)
line([(262.0, 17.2), (262.0, 278.0)], 0.3)
line([(370.0, 17.2), (370.0, 278.0)], 0.3)
for x in (217.0, 415.0):
    P.print(
        "recess",
        rnd(x - 0.5, 3.0, x + 0.5, 321.5),
        "M11",
        color="#030303",
        depth_mm=1.5,
        depth_tag="est",
        note="groove between deck and mixer",
    )
FIELD = sorted(
    {(round(f["x"], 2), round(f["y"], 2)) for f in T.F.values() if 0.2 < f["w"] < 0.4 and 0.2 < f["h"] < 0.4 and f.get("fill")}
)
for n_, *b in (
    ("behind MIC", 219, 17, 261, 23),
    ("behind AUX", 219, 126, 261, 132),
    ("behind the SOUND COLOR FX keys", 219, 163, 261, 193),
    ("behind SOUND COLOR FX and both COLOR knobs", 263, 163, 369, 193),
    ("behind HEADPHONES", 219, 196, 261, 202),
    ("behind MASTER", 371, 17, 413.5, 23),
    ("behind BEAT FX", 371, 105, 413.5, 111),
    ("left end of WAKE UP", 513, 34, 515.5, 37),
    ("right end of WAKE UP", 528, 34, 531, 37),
):
    pts = [list(q) for q in FIELD if b[0] <= q[0] <= b[2] and b[1] <= q[1] <= b[3]]
    P.print(
        "printed_dots",
        rnd(
            min(q[0] for q in pts) - 0.15,
            min(q[1] for q in pts) - 0.15,
            max(q[0] for q in pts) + 0.15,
            max(q[1] for q in pts) + 0.15,
        ),
        "M11",
        points=pts,
        dot_mm=0.3,
        color="#6f7072" if "WAKE" not in n_ else W2,
        note=f"field of fine dots {n_}: {len(pts)} dots 0.3 mm wide in rows 0.6 mm apart, 1.2 mm from dot to dot, every second row shifted by half; the dots leave the keys, words and knob scales free",
    )

# ---- printing: rear wall, front wall, ends
RR = dict(src="M31", face="rear")
BAR, INK = "#cfd1d3", "#1b1b1c"


def rbar(x0, x1, z0=36.34, z1=41.20):
    P.print(
        "printed_box",
        rnd(x0, z0, x1, z1),
        "M31",
        face="rear",
        text="",
        color=BAR,
        corner_r=0.8,
        note="light grey title bar, dark letters",
    )


def rframe(x0, x1, z0=9.85, z1=36.84):
    P.print("printed_frame", rnd(x0, z0, x1, z1), "M31", face="rear", line_mm=0.5, corner_r=0.3, color=BAR)


for a_, b_ in ((98.12, 124.49), (126.23, 363.91), (367.59, 510.90)):
    rbar(a_, b_)
for a_, b_ in (
    (98.12, 124.49),
    (126.23, 172.91),
    (172.41, 213.31),
    (212.81, 266.49),
    (265.99, 316.25),
    (315.75, 363.91),
    (367.59, 472.13),
    (471.63, 510.90),
):
    rframe(a_, b_)
for t, *b in (
    ("USB", 105.44, 112.38),
    ("AUX", 145.94, 153.21),
    ("MIC2", 188.47, 197.04),
    ("MIC1", 248.77, 256.74),
    ("CH1", 287.73, 294.27),
    ("CH2", 336.17, 343.31),
    ("MASTER", 431.61, 445.81),
    ("BOOTH", 485.31, 497.22),
):
    say(t, b[0], 37.48, b[1], 40.15, color=INK, **RR)
P.print("printed_icon", rnd(113.96, 37.48, 116.75, 40.15), "M31", face="rear", icon="laptop", color=INK)
for t, *b in (
    ("0dB", 174.00, 11.96, 179.15, 13.98),
    ("−∞dB", 181.12, 11.96, 188.31, 13.98),
    ("0dB", 248.38, 11.96, 253.53, 13.98),
    ("−∞dB", 255.50, 11.96, 262.69, 13.98),
    ("BALANCED", 225.49, 11.92, 240.32, 14.02),
    ("BALANCED", 188.53, 28.61, 203.37, 30.70),
    ("BALANCED", 483.85, 32.46, 498.68, 34.55),
    ("PHONO", 298.94, 11.09, 306.28, 13.15),
    ("LINE", 308.24, 11.09, 313.55, 13.15),
    ("PHONO", 316.94, 11.09, 324.28, 13.15),
    ("LINE", 326.23, 11.09, 331.55, 13.15),
    ("12dB", 157.62, 24.74, 164.16, 26.78),
    ("0dB", 166.21, 24.74, 171.25, 26.78),
    ("GAIN", 162.07, 27.72, 168.53, 29.81),
    ("ATT.", 178.20, 27.72, 183.53, 29.72),
    ("ATT.", 252.58, 27.72, 257.90, 29.72),
    ("LINE/PHONO", 275.22, 32.46, 292.78, 34.55),
    ("LINE/PHONO", 339.22, 32.46, 356.78, 34.55),
    ("SIGNAL", 324.88, 31.82, 333.53, 33.93),
    ("GND", 326.75, 28.83, 331.84, 30.94),
    ("2 HOT", 420.15, 11.36, 427.11, 13.23),
    ("3 COLD", 429.01, 11.36, 437.97, 13.23),
    ("1 GND", 430.6, 13.9, 437.93, 15.8),
    ("ON", 526.91, 31.16, 530.73, 33.25),
    ("STANDBY", 517.65, 34.77, 530.68, 36.86),
    ("DC IN", 551.45, 34.54, 560.38, 37.15),
    ("12 V", 547.01, 30.6, 551.9, 33.0),
):
    say(t, *b, color=BAR, **RR)
for x, t in [(q + e, w) for q in RCAX.values() for e, w in ((7.0, "R"), (-7.0, "L"))] + [
    (501.0, "R"),
    (482.0, "L"),
    (425.2, "R"),
    (367.9 + 2.2, "L"),
]:
    say(t, round(x - 0.8, 2), 28.66, round(x + 0.8, 2), 30.64, color=BAR, **RR)
for t, x0 in (("1", 428.30), ("2", 464.97)):
    P.print(
        "printed_box",
        rnd(x0, 30.55, x0 + 4.4, 34.95),
        "M31",
        face="rear",
        text=t,
        text_color=INK,
        color=BAR,
        corner_r=0.4,
        note="filled square with a dark figure",
    )
for ic, *b in (
    ("earth sign", 303.60, 28.63, 309.27, 33.67),
    ("XLR socket seen from outside with its three pins", 421.57, 13.64, 430.0, 18.64),
    ("key pressed in (small step)", 532.19, 31.16, 536.56, 33.25),
    ("key standing out (high step)", 532.19, 34.77, 536.56, 36.86),
    ("polarity sign: minus outside, plus on the pin", 553.0, 30.15, 564.82, 33.40),
    ("padlock (draw a plain one)", 43.39, 18.27, 46.88, 23.28),
):
    P.print("printed_icon", rnd(*b), "M31", face="rear", icon=ic, color=BAR)
for x in (255.3, 180.95):
    P.print(
        "printed_arc",
        rnd(x - 5.45, 14.9, x + 5.45, 25.8),
        "M31",
        face="rear",
        centre=rnd(x, 20.35),
        r_outer=5.45,
        arcs=[dict(a0=-140, a1=140, w0=0.5, w1=0.5)],
        end_ticks_mm=1.0,
        color=BAR,
        note="scale of the ATT knob, open at the bottom",
    )
say("PHONES", 190.0, 27.9, 203.6, 30.4, color="#cfd1d3", src="FRONT", face="front")
P.brand([291.0, 6.0, 341.0, 13.5], "M11", "maker logo at the rear of the mixer")
P.brand([221.8, 273.4, 256.2, 279.7], "M11", "software partner logo")
P.brand([303.0, 209.5, 329.0, 215.5], "M11", "model name: use an own name of the same size (25 x 4.5 mm)")
P.brand([27.0, 31.8, 78.0, 39.2], "M31", "maker logo", face="rear")
P.brand([45.9, 15.2, 155.1, 33.7], "M33", "software partner logo, light grey", face="front")
P.brand([463.0, 15.2, 583.5, 32.6], "M33", "maker logo, light grey", face="front")
P.brand([116.1, 25.7, 209.6, 39.2], "ENDR", "maker logo in light grey print, right end", face="right")
P.brand([115.3, 25.7, 207.6, 39.2], "ENDL", "maker logo in light grey print, left end", face="left")

# ---- each piece on its own: photos of the spare part shop instrumentalparts.com (the numbers are the maker's) ------------------------
SHOP = {os.path.basename(r.get("file") or ""): r for r in P.saved}
for part, number, name_, shows in (
    ("key_beat_sync", "DAC3369", "DAC3369__15125", "BEAT SYNC keys, a pair, clear edge and clip frame"),
    ("key_beat_sync", "DAC3369", "DAC3369__87560", "the same pair straight from above"),
    ("key_key_sync", "DAC3432", "DAC3432__35081", "KEY SYNC keys straight from above"),
    ("key_fx_on", "DAC3141", "DAC3141__44438", "ON/OFF key, unlit milky white, with its frame"),
    ("key_color_fx", "DAC3426", "DAC3426__76878", "the four SOUND COLOR FX keys in one frame, straight from above"),
    ("key_transport", "DAC3433", "DAC3433__17560", "CUE and PLAY/PAUSE keys, turned sheen, clear frame"),
    ("key_loop", "DAC3074", "DAC3074__93639", "LOOP IN and OUT keys, unlit milky white"),
    ("key_reloop", "DAC2875", "DAC2875__75497", "RELOOP/EXIT keys, black cap, clear ring and dot"),
    ("power_key", "DAC2306", "DAC2306__20750", "power key with its collar"),
    ("key_hp_cue", "DAC3219", "DAC3219__42111", "headphones CUE keys straight from above"),
    ("dc_in", "DKN1649", "DKN1649__60070", "DC IN socket"),
    ("phones_35", "XKN3017", "XKN3017__95031", "3.5 mm headphones socket"),
    ("xlr_male", "DKB1093", "jack-master-out-1", "XLR output socket"),
    ("knob_jog_adjust", "DAA1326", "DAA1326__98241", "JOG ADJUST knob"),
    ("knob_depth", "DAA1368", "DAA1368__53213", "LEVEL/DEPTH knob, white line down to the skirt"),
    ("knob_eq", "DAA1433", "DAA1433__51292", "EQ knob (the shops give it as DAA1361 or DAA1433)"),
    ("crossfader_cap", "DAC3238", "DAC3238__44360", "crossfader cap, two halves with a gap for the white insert"),
    ("channel_cap", "DAC2684", "DAC2684__83553", "channel fader cap, two halves with a gap for the white insert"),
    (["channel_cap", "crossfader_cap"], "DAC2685", "photo-shot.png", "white insert of the fader caps, flat from the side"),
    (["channel_cap", "crossfader_cap"], "DAC2685", "yhst-15436568105612_2272", "white insert of the fader caps, second picture"),
    ("channel_cap", "DNK6009", "knob-fader-stopper-3", "stopper that holds the channel cap"),
    ("crossfader_cap", "DNK6440", "stopper-pioneer-3", "stopper that holds the crossfader cap"),
    ("knob_ch_select", "DAA1213", "fx-select-knob-2", "channel select knob, narrow grip, white line"),
    ("knob_fx_select", "DAA1205", "select-knob-2__", "effect select knob, grip, white line"),
    ("browse_dial", "DAA1246", "DAA1246__38188", "browse dial, black flutes, turned sheen on top"),
    ("browse_dial", "DAA1246", "dial-knob-6", "browse dial from a higher angle"),
    ("tempo_cap", "DNK5981", "DNK5981__10393", "tempo cap from the side: hollow flanks, ridge, white line"),
    ("tempo_cap", "DNK5981", "DNK5981__34527", "tempo cap from above"),
    ("slide_sheet", "DAH2404", "slide-sheet-1c", "scale sheet straight from above"),
    ("usb_b", "DKN1237", "usb-b-port", "USB type B socket"),
    ("att_knob", "DCS1111", "DCS1111__50136", "attenuator: its black knurled shaft is the knob that sticks out of the rear"),
):
    hit = [
        r
        for f_, r in SHOP.items()
        if f_.startswith("bigcommerce_" + name_) or f_.startswith("bigcommerce_" + name_.replace("__", ""))
    ]
    if hit:
        P.spare(part, number, hit[0]["url"], hit[0].get("page") or "", shows)
    else:
        print("no saved shop photo for", number, name_)

# ---- cameras, gaps, words -------------------------------------------------------------------------------------------------------
WORK = os.path.join(P.raw, "work")
if os.path.exists(f"{WORK}/flat.json"):
    P.flat_file("TOP", "work/flat.json")
for k, f_ in (
    ("ANGLE", "angle"),
    ("FRONT", "front"),
    ("LAPTOP", "laptop"),
    ("REAR", "rear"),
    ("RREAR1", "rrear1"),
    ("RREAR2", "rrear2"),
):
    if os.path.exists(f"{WORK}/cam-{f_}.json"):
        P.camera_file(k, f"work/cam-{f_}.json")
P.gaps = [
    "Depth of the wells, dishes and grooves and the thickness of sheets and walls: no drawing or cut shows them; they are estimates matched on angled pictures.",
    "Inside of the unit: only single boards, potentiometers and the jog base from the spare part shop and the exploded views.",
    "Glow of the SOUND COLOR FX keys while an effect runs, and other colours of the pads than the light blue of the maker pictures: described in the manual, not seen.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller in black: brushed deck fields, a gloss mixer in the middle, two jog wheels with a round colour display each.",
    start_from="The DDJ-1000 packet made at the same time (same knobs DAA1360 / DAA1361 / DAA1368 / DAA1205 / DAA1213, browse dial, fader caps, tempo cap, several keys); body, jog wheel, wells and layout are this unit's own.",
    new_shapes=[
        "Jog wheel 151.8 mm wide with 20 round finger scoops, 60 small domes, a spun metal plate and a gloss window with a colour display.",
        "Dished black ring round each jog that mirrors a bright crescent.",
        "Clear keys with a black print field: the light shows as a frame round the field and in the letters.",
        "Case with both lower ends cut away, a finger pocket in each, and a sunk panel in the front and the rear wall.",
    ],
)
P.play = [
    "Jog: scratch on the metal top, nudge on the rim; the display shows needle, waveform, BPM, key and time, or the cover picture.",
    "JOG ADJUST: light or heavy feel of the wheel.",
    "LOOP IN / OUT, RELOOP/EXIT: set and leave a loop; with a loop running CUE/LOOP CALL halves or doubles it.",
    "SLIP and SLIP REVERSE: the track runs on silently below.",
    "QUANTIZE, BEAT SYNC, KEY SYNC, MASTER TEMPO, TEMPO RANGE: beat grid, tempo and key.",
    "Four mode keys and PAGE choose what the eight pads do: hot cues, pad FX, beat jump, sampler.",
    "TRIM, HI, MID, LOW, COLOR, CUE and channel fader per channel; crossfader between them.",
    "DUB ECHO, PITCH, NOISE, FILTER choose the effect of the COLOR knobs.",
    "BEAT FX: choose the effect and the channel, set the beats with ◄ ►, the depth with LEVEL/DEPTH, start it with ON/OFF.",
    "Rotary selector: browse the library, press to go in; LOAD puts the track on a deck.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
