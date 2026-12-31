"""Pioneer DDJ-SX (2012) packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from types import SimpleNamespace

P = Packet("pioneer-dj-ddj-sx", raw=os.environ.get("RAW", "/home/user/raw/pioneer-dj-ddj-sx"), kit=KIT)
MAN, QS, SVC = "manual/DDJ-SX_DRI1094_manual.pdf", "manual/DDJ-SX_DRH1192D_quickstart_manual.pdf", "service/DDJSX.pdf"
for k, p, t in (
    ("M9", 9, "rear view drawing"),
    ("M10", 10, "front view drawing"),
    ("M12", 12, "deck from above"),
    ("M14", 14, "mixer from above"),
    ("M15", 15, "effect keys from above"),
):
    P.source(k, MAN, page=p, title=f"Operating instructions DRI1094 p.{p}: {t}", tag="drw", tol=0.2)
P.source("M11", MAN, page=11, title="Operating instructions DRI1094 p.11: browser drawing and what its controls do")
P.source("Q19", QS, page=19, title="Quick start guide DRH1192D p.19: specifications")
for k, p, t in (
    ("X3", 3, "exploded view, upper half"),
    ("X4", 4, "exploded view, lower half"),
    ("X5", 5, "parts list, pieces 1 to 60"),
    ("X6", 6, "parts list, pieces 61 to 132"),
):
    P.source(k, SVC, page=p, title=f"DDJ-SX spare parts sheet p.{p}: {t}", tag="drw", tol=0.4)
A = "photo/pioneerdj_ddj-sx"
for k, f, t in (
    ("TOP", A + "_1.png", "Maker photo, black unit from straight above, 5513 px"),
    ("ANG", A + "_2.png", "Maker photo, three-quarter view with the right end, 3949 px"),
    ("HIGH", A + "_3.png", "Maker photo, high front view, 4200 px"),
    ("REAR", A + "_4.png", "Maker photo, rear wall straight on, 4997 px"),
    ("ANG2", A + "_5.webp", "Maker photo, strong three-quarter view, 5127 px"),
    ("LAP", A + "_6.png", "Maker photo with a laptop, 3950 px"),
    ("WTOP", A + "-w_1.png", "Maker photo of the white DDJ-SX-W from straight above"),
    ("WANG", A + "-w_2.png", "Maker photo of the white DDJ-SX-W, three-quarter view with the right end"),
    ("WFRONT", A + "-w_3.png", "Maker photo of the white DDJ-SX-W, front wall straight on, 4996 px"),
    ("WREAR", A + "-w_4.png", "Maker photo of the white DDJ-SX-W, rear wall straight on, 4997 px"),
    ("WHIGH", A + "-w_6.png", "Maker photo of the white DDJ-SX-W, high front view"),
    ("CJOG", "51514F49-6D28-42E4-941B-FBD7C013239D.jpg", "Maker close-up: jog wheel"),
    ("CPAD", "795F9A09-ED0B-42A8-AC85-BC3A7FB5B6D7.jpg", "Maker close-up: pads and pad mode keys"),
    ("CREAR", "09395B57-334A-43FE-A363-46E1575A0BCF.jpg", "Maker close-up: outputs at the rear"),
    ("CTEMPO", "AD37249A-56EE-4B78-B478-5089797A75B5.jpg", "Maker close-up: VINYL, SLIP, KEY LOCK and the tempo slider"),
    ("CFX", "C307CAFD-429A-4554-BC88-965AA3B00F41.jpg", "Maker close-up: effect knobs, ON keys and the needle strip"),
    ("SHERO", "sera_pioneer-ddj-sx-hero-shot-xl.jpg", "Serato hardware page: three-quarter view"),
    ("SANGLE", "sera_pioneer-ddj-sx-top-down-angle-xl.jpg", "Serato hardware page: high front view"),
    ("SREAR", "sera_pioneer-ddj-sx-reverse-xl.jpg", "Serato hardware page: rear view"),
    ("RLOAD", "djtechtools_ddj-sx-loading-section.jpg", "Review photo: browse knob, BACK, LOAD PREPARE"),
    ("RMIX", "djtechtools_ddj-sx-mixing-section.jpg", "Review photo: mixer keys, meters and FILTER knobs"),
    ("RPHONES", "djtechtools_booth-headphones-ddj-sx.jpg", "Review photo: booth and headphones knobs"),
    ("RREAR", "djtechtools_ddj-sx-rear.jpg", "Review photo: rear wall of a real unit"),
    ("RDECK", "djtechtools_ddj-sx-decks.jpg", "Review photo: jog, deck keys, SHIFT, SYNC, CUE"),
    ("RFX", "djtechtools_pioneer-ddj-sx-effects-section.jpg", "Review photo: effect section and chrome jog ring"),
    ("RPADS", "djtechtools_DDJ-SX-performance-pads.jpg", "Review photo: pad mode keys unlit"),
    ("WSIDE", A + "-w_5.png", "Maker photo of the white DDJ-SX-W from the right, with the right end"),
    ("LAP2", A + "_7.png", "Maker photo with a laptop, wide view"),
    ("UA", "kleinanzeigen_6e287d0c-7d34-4b78-8e66-d0380a3f7a93.jpg", "Used white unit: the whole underside"),
    ("UB", "kleinanzeigen_0ada725e-0517-4b83-9d9f-1419a4b158d3.jpg", "Used white unit: underside and rear wall"),
    ("UK", "kleinanzeigen_41a9a3ca-0754-4e87-87de-a3b1f824b418.jpg", "Used black unit: block diagram printed on the underside"),
    ("ROFF", "marktplaats_f91b9388-d959-48ea-ba94-ffa4d0e309e8.jpg", "Used black unit in daylight from the rear, all lights off"),
    ("RIN", "bonedo_Pioneer_DDJ-SX_4_Inputs-2048x1205.jpg", "Review photo: inputs in the rear wall of a real unit"),
    ("ROUT", "bonedo_Pioneer_DDJ-SX_5_Outputs-2048x1365.jpg", "Review photo: outputs in the rear wall of a real unit"),
    ("RR1", "djworx_ddj-sx_3.jpg", "Review photo: right part of the rear wall"),
    ("RR2", "djworx_ddj-sx_4.jpg", "Review photo: middle of the rear wall"),
    ("RR3", "djworx_ddj-sx_5.jpg", "Review photo: left part of the rear wall"),
    ("RJOG", "bonedo_Pioneer_DDJ-SX_6_Jogwheel-2048x1365.jpg", "Review photo: jog wheel with its display off, deck keys, SLIP"),
    ("RDK", "djworx_ddj-sx_34.jpg", "Review photo: DECK 2, DUAL DECK and DECK 4 on their gloss plate"),
    ("RLOOP", "djworx_ddj-sx_19.jpg", "Review photo: loop keys lit and unlit, shiny bridges"),
    ("RF1", "co_er_photo_185893.png", "Studio photo of a real unit: left half of the front wall"),
    ("RF2", "co_er_photo_185878.jpg", "Studio photo of a real unit: right half of the front wall"),
    (
        "RCURVE",
        "bonedo_Pioneer_DDJ-SX_6b_Curvecontrol-2048x1365.jpg",
        "Review photo: CROSS F. CURVE knob popped out, touch sensor knobs, front right corner",
    ),
    ("LEND", "kleinanzeigen_4def2b0a-5357-4b4e-9b78-fdfe83afc2d8.jpg", "Used white unit: left end"),
    ("LENDB", "bonedo_Pioneer_DDJ-SX_1_Intro.jpg", "Review photo: whole left end and front wall"),
    ("IN1", "servimg_img_2712.jpg", "Opened unit: top sheet lifted off in one piece"),
    ("IN2", "servimg_img_2713.jpg", "Opened unit: frame without the sheet, shafts, pads, jogs"),
    ("IN3", "servimg_img_2714.jpg", "Opened unit: bay of the crossfader, fader stems"),
    ("IN4", "servimg_img_2715.jpg", "Opened unit from below, bottom case off"),
    ("IN5", "servimg_img_2718.jpg", "Jog wheel from below"),
):
    P.source(k, f, title=t)
T, X, F, R = (
    P.drawing("work/deck.json", "M12"),
    P.drawing("work/mixer.json", "M14"),
    P.drawing("work/front.json", "M10"),
    P.drawing("work/rear.json", "M9"),
)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(664, "Q19"), drw(340.0, "M12", "case outline; the same in all six drawings, and 339.7 on the straight-on photo", 0.4)
H, FOOT = drw(50.0, "M9", "top face line F23; 50.05 on the front drawing", 0.15), drw(
    2.04, "M10", "lower edge of the case, F6", 0.15
)
DX = drw(
    431.57,
    "M12+TOP",
    "the right deck is the left deck moved: 50 printed fields on the photo agree within 0.15 mm on average",
    0.1,
)
Z = lambda v, how, tol=0.2: drw(v, "M10+M9", how, tol)  # a height above the top face, read in the elevations
AW = lambda v, how, tol=0.3: photo(v, "WREAR+REAR", how, tol)
AF = lambda v, how, tol=0.3: photo(v, "WFRONT", how, tol)
BLACK, WHITE, GREY = "#262627", "#e4e4e4", "#a9a9a8"
RED, BLUE, KEYW = "#ff2e35", "#00b4ff", "#f4f8ff"


def fillet(poly, step=15):
    """corner points [x, z, radius] -> the outline with its round corners"""
    out, n = [], len(poly)
    for i, (x, z, r) in enumerate(poly):
        a, b = poly[i - 1], poly[(i + 1) % n]
        u, v = [(a[0] - x), (a[1] - z)], [(b[0] - x), (b[1] - z)]
        lu, lv = math.hypot(*u), math.hypot(*v)
        u, v = [q / lu for q in u], [q / lv for q in v]
        ang = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1])))
        if r < 0.01 or ang > math.pi - 1e-3:
            out.append([round(x, 2), round(z, 2)])
            continue
        t = r / math.tan(ang / 2)
        m = [u[0] + v[0], u[1] + v[1]]
        lm = math.hypot(*m)
        c = [x + m[0] / lm * r / math.sin(ang / 2), z + m[1] / lm * r / math.sin(ang / 2)]
        p, q = [x + u[0] * t, z + u[1] * t], [x + v[0] * t, z + v[1] * t]
        a0, a1 = math.atan2(p[1] - c[1], p[0] - c[0]), math.atan2(q[1] - c[1], q[0] - c[0])
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        k = max(2, round(abs(math.degrees(d)) / step))
        out += [
            [round(c[0] + r * math.cos(a0 + d * j / k), 2), round(c[1] + r * math.sin(a0 + d * j / k), 2)] for j in range(k + 1)
        ]
    return out


def inside(poly, t):
    """the same corners moved inward by t (points run clockwise seen from the front, z up)"""
    n, out = len(poly), []
    line = lambda a, b: (lambda dx, dz, L: (a[0] + dz / L * t, a[1] - dx / L * t, dx, dz))(
        b[0] - a[0], b[1] - a[1], math.hypot(b[0] - a[0], b[1] - a[1])
    )
    for i in range(n):
        x1, z1, dx1, dz1 = line(poly[i - 1], poly[i])
        x2, z2, dx2, dz2 = line(poly[i], poly[(i + 1) % n])
        det = dx1 * dz2 - dz1 * dx2
        if abs(det) < 1e-6:
            out.append([x2, z2, poly[i][2]])
            continue
        s = ((x2 - x1) * dz2 - (z2 - z1) * dx2) / det
        out.append([x1 + dx1 * s, z1 + dz1 * s, max(0, poly[i][2] - t)])
    return out


HW = 332.0  # half of the width: outlines below are centred on x
half = [[-HW + 1.03, 50.0, 3.0], [-HW, 21.55, 0], [-HW, 18.07, 5.0], [-HW + 25.10, 2.04, 10.0]]
CASE = half[::-1] + [[-x, z, r] for x, z, r in half]  # clockwise seen from the front, starting at the lower left
CASE = [CASE[i] for i in (0, 1, 2, 3, 4, 5, 6, 7)]
own = lambda pts: [[round(x, 2), round(z - 2.04, 2)] for x, z in pts]  # heights from the underside of the case
wall = lambda f: own([[x - HW, z] for x, z in R[f].pts])
SINK = photo(
    1.5,
    "WANG+WHIGH",
    "the print of the front sheet lies at y 338.5 on the solved pictures (337.8 to 338.7 on six of them); the DDJ-SX2 has 1.48",
    0.35,
)
RIMF, RIMR = drw(2.02, "M12", "line F1 at y 337.98 to the front edge 340.0", 0.15), drw(
    2.30, "M12", "rear edge to the first line at y 2.30", 0.15
)
SHEET = drw(1.0, "M10", "second line inside the outline, F31 and F53", 0.15)

P.identity = dict(
    brand="Pioneer",
    model="DDJ-SX",
    maker="Pioneer Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=4,
    year_released=pub(2012, "M12", "manual (c) 2012"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black DDJ-SX", "gold DDJ-SX-N", "white DDJ-SX-W"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.6, "TOP", "corners seen from above", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=pub(357, "Q19", "with the cord hook at the rear (6.3) and the two front knobs popped out"),
        height_mm=pub(70.4, "Q19", "desk to the pointer of the tall knobs"),
        weight_kg=pub(5.8, "Q19"),
    ),
    measured=dict(
        case_depth_mm=D,
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=drw(70.40, "M9+M10", "desk to the pointer of the HI, MID, LOW and FX knobs", 0.1),
        end_shape=dict(
            top_radius_mm=drw(3.0, "M9", "F163", 0.2),
            lean_mm=drw(0.93, "M9", "the end leans out by this much from z 47.15 to z 21.55", 0.1),
            cut_start_z_mm=drw(16.57, "M9", "F163", 0.2),
            cut_run_mm=drw(25.1, "M9", "F163", 0.3),
            cut_low_radius_mm=drw(10, "M9", "F163", 0.5),
        ),
        wall_panel=dict(
            x0_mm=drw(4.70, "M9", "F36", 0.15),
            x1_mm=drw(659.30, "M9", "F36", 0.15),
            z0_mm=drw(6.71, "M9", "F36", 0.15),
            z1_mm=drw(45.29, "M9", "F36", 0.15),
            sunk_mm=SINK,
        ),
    ),
    feet=dict(
        count=6,
        shape="flat rubber mats with round ends, 25.1 x 8.1 mm, each in a shallow recess 26.6 x 9.8 mm",
        centres_mm=[[54.05, 27.4], [331.95, 27.4], [609.95, 27.4], [54.05, 313.4], [331.95, 313.4], [609.95, 313.4]],
        note="x from the front drawing, the two rows from two solved underside photos; stuck on by hand, up to 1 mm off",
    ),
    underside=dict(
        shape="plain black plastic base, 335.7 mm deep, let in between the front and the rear frame; seams at y 2.30 and 337.98",
        screws=21,
        printed="block diagram, words, approval lines: see bottom_panel",
        serial_label_centre_mm=[62.4, 167.7],
        src="UA+UB+UK",
    ),
    engine=dict(
        body_color="#1a1a1b",
        face_color="#141415",
        top_color=BLACK,
        legend_color=WHITE,
        legend_dim_color=GREY,
        top_roughness=0.38,
        top_metalness=0.6,
    ),
)
P.materials = [
    dict(part="top sheet", material="metal, 1.0 mm", finish="black, brushed left to right", color=BLACK, src="TOP"),
    dict(part="case", material="ABS (est)", finish="fine leather grain", color="#1a1a1b", src="REAR"),
    dict(part="front and rear panel", material="printed sheet", finish="smooth, matt black", color="#141415", src="REAR"),
    dict(part="jog plate", material="spun aluminium (est)", finish="circular hairlines, silver", color="#cfcfcf", src="TOP"),
]
P.specs = dict(
    power="AC adapter, DC 5 V 3 A",
    audio="USB audio interface with line, phono and microphone inputs",
    weight_kg=5.8,
    jog="touch top with a round display in the hub",
    pads="16, velocity sensitive",
    software="Serato DJ",
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC IN, 5 V", count=1),
    dict(panel="rear", what="CD line inputs, RCA pairs (CH3, CH4)", count=2),
    dict(panel="rear", what="PHONO/LINE inputs, RCA pairs (CH1, CH2)", count=2),
    dict(panel="rear", what="MIC1, XLR and 6.35 mm combo jack", count=1),
    dict(panel="rear", what="MIC2, 6.35 mm jack", count=1),
    dict(panel="rear", what="MASTER OUT1, XLR", count=2),
    dict(panel="rear", what="MASTER OUT2, RCA pair", count=1),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm TRS jacks", count=2),
    dict(panel="front", what="HEADPHONES, 6.35 mm and 3.5 mm", count=2),
]
P.check("overall height: drawing, desk to the pointer of the tall knobs", 70.40, 70.4, "Q19", 0.3)
P.check("overall depth: case 340.0 + cord hook 6.3 + front knobs popped out", 340.0 + 6.30 + 10.7, 357, "Q19", 0.5)
P.check("case depth on the straight-on photo (scaled by the 664 mm width) against the drawing", 339.7, 340.0, "TOP", 0.5)
P.check("case width on the straight rear photo against the published width", 663.6, 664, "WREAR", 0.3)

POSTS = (
    (32.7, 24.1),
    (36.2, 107.1),
    (36.1, 222.3),
    (41.9, 327.8),
    (146.6, 26.7),
    (195.0, 107.0),
    (195.1, 222.4),
    (189.7, 328.0),
    (270.5, 28.1),
    (332.0, 159.4),
    (273.9, 311.6),
    (393.2, 28.1),
    (469.1, 107.0),
    (390.1, 311.5),
    (517.5, 26.9),
    (469.2, 222.5),
    (474.6, 327.6),
    (631.2, 24.2),
    (627.8, 106.8),
    (627.7, 222.3),
    (621.9, 327.6),
)  # screw holes of the underside: exploded view mapped to mm, moved by 1.5 mm in y on two solved underside photos; left and right halves mirror each other within 0.5 mm

# openings in the walls: outline in x (to the right on the plan), z (above the desk); each a little wider than its piece, which fills it
ring_ = lambda x, z, dia, n=40: [
    [round(x + dia / 2 * math.cos(2 * math.pi * i / n), 2), round(z + dia / 2 * math.sin(2 * math.pi * i / n), 2)]
    for i in range(n)
]


def oblong(x, z, w, h, r=0.5, k=4):
    return [
        [
            round(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / k)), 2),
            round(z + sz * (h / 2 - r) + r * math.sin(math.radians(a + 90 * i / k)), 2),
        ]
        for sx, sz, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(k + 1)
    ]


OPEN_F = (
    [
        ring_(115.9, 23.0, 11.5),
        ring_(141.0, 23.0, 12.0),
        ring_(206.8, 23.0, 23.1),
        ring_(457.5, 23.0, 23.1),
        ring_(499.6, 23.0, 7.4),
        ring_(519.6, 23.0, 7.4),
    ]
    + [oblong(x, 21.55, 18.1, 13.7, 3.0) for x in (250.0, 291.0, 373.0, 414.0)]
    + [ring_(x, 21.14, 6.8) for x in (102.1, 332.07, 532.03)]
)
OPEN_R = (
    [
        ring_(613.5, 19.8, 19.5),
        ring_(577.0, 19.8, 19.5),
        ring_(504.5, 18.9, 11.5),
        ring_(485.5, 18.9, 11.5),
        ring_(441.5, 18.9, 11.5),
        ring_(332.0, 18.9, 11.0),
        ring_(212.0, 27.1, 24.1),
        oblong(164.55, 23.8, 5.4, 9.3, 1.4),
        oblong(129.05, 18.0, 15.0, 13.9, 0.9),
        oblong(129.05, 25.9, 7.0, 5.0, 2.4),
        oblong(89.8, 19.0, 23.5, 18.1, 1.0),
        oblong(60.1, 17.95, 12.1, 14.1, 0.4),
    ]
    + [oblong(x, 19.9, 5.2, 7.9, 0.4) for x in (601.95, 565.45)]
    + [ring_(x + d, 18.9, 15.1) for x in (532.0, 414.0, 373.0, 291.0, 250.0) for d in (-7, 7)]
    + [oblong(x, 19.3, 9.0, 7.2, 0.1) for x in (532.0, 414.0, 373.0, 291.0, 250.0)]
    + [ring_(x, 14.52, 7.2) for x in (116.07, 230.89, 346.89, 461.97)]
)

# ---- case pieces ---------------------------------------------------------------------------------------------------------
slab = lambda poly, y0, y1, **k: dict(pts=own(fillet(poly)), d=round(y1 - y0, 2), at=[0, round((y0 + y1) / 2 - 170.0, 2), 0], **k)
MID = [CASE[0], CASE[1], [-HW, 21.3, 0], [-HW + 1.0, 21.3, 0], [-HW + 2.03, 49.0, 2.0]]
MID = MID + [[-x, z, r] for x, z, r in MID[::-1]]
P.part(
    "bottom_case",
    "Case (rear rim, front rim and the frame under the sheet)",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        front_rim_d=RIMF,
        rear_rim_d=RIMR,
        rim_edge_r=drw(1.0, "M12", "lines at y 0.96 and 339.02", 0.15),
        wall_panel_sink=SINK,
        end_top_r=drw(3.0, "M9", "F163", 0.2),
        end_low_r=drw(5.0, "M9", "F163", 0.4),
        base_r=drw(10, "M9", "F163", 0.5),
        room_under_sheet=est(6, "enough to make the openings look deep", 3),
        screw_well_dia=photo(7.8, "UA+UB", "21 round holes, laid flat with two solved cameras", 0.4),
        screw_well_mouth_dia=photo(8.4, "UA+UB", "with the rounded edge", 0.5),
        screw_well_depth=drw(19, "X4", "posts drawn 22.8 mm high, floor of the post about 2 mm", 3),
        hand_hollow_len=photo(
            107, "UA", "y 111.2 to 218.2 at the outside, 123 to 206 inside, as drawn in the exploded view", 1.5
        ),
        foot_recess_w=photo(26.6, "UA+UB", "dark line round the mats", 0.5),
        foot_recess_d=photo(9.8, "UA+UB", "dark line round the mats", 0.5),
        foot_recess_deep=est(0.3, "shallow, the edge throws a thin shadow", 0.2),
        base_seam_rear_y=photo(2.3, "UA+UB", "dark line under the rear frame", 0.4),
        base_seam_front_y=photo(337.98, "UA+UB", "dark line under the front frame", 0.4),
        hand_hollow_deep=drw(27, "X4", "inner wall, from the end", 3),
        hand_hollow_h=drw(18, "X4", "roof above the desk", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[slab(MID, 2.30, 337.98)]
        + [
            dict(
                cut=True,
                rz=[[0, -1.0], [4.2, -1.0], [4.2, 0], [3.9, 0.5], [3.9, 18.5], [0, 18.5], [0, -1.0]],
                at=[round(x - HW, 2), round(y - 170.0, 2), 0],
            )
            for x, y in POSTS
        ]
        + [
            dict(
                cut=True,
                xy=[[s * 333.0, -59.0], [s * 304.8, -47.0], [s * 304.8, 36.3], [s * 333.0, 48.3]],
                h=17.0,
                at=[0, 0, -1.0],
            )
            for s in (-1, 1)
        ]
        + [
            dict(cut=True, xy=oblong(round(x - HW, 2), round(y - 170.0, 2), 26.6, 9.8, 4.9, 8), h=1.3, at=[0, 0, -1.0])
            for x in (54.05, 331.95, 609.95)
            for y in (27.4, 313.4)
        ]
        + [dict(cut=True, box=[612.0, 0.35, 0.9], at=[0, round(y - 170.0, 2), -0.4]) for y in (2.30, 337.98)]
        + [
            slab(CASE, 0.96, 2.30),
            slab(CASE, 337.98, 339.04),
            slab(inside(CASE, 0.12), 0.5, 0.96),
            slab(inside(CASE, 0.5), 0, 0.5),
            slab(inside(CASE, 0.12), 339.04, 339.5),
            slab(inside(CASE, 0.5), 339.5, 340.0),
            dict(cut=True, box=[655.5, 333.5, 8.0], at=[0, 0, 40.96]),
            dict(box=[655.4, 333.4, 0.3], at=[0, 0, 40.9], colour="#030303"),
            dict(cut=True, pts=wall("F36"), d=4, at=[0, round(-170 - 2 + float(SINK), 2), 0]),
            dict(cut=True, pts=wall("F36"), d=4, at=[0, round(170 + 2 - float(SINK), 2), 0]),
        ]
        + [dict(cut=True, pts=own([[x - HW, z] for x, z in q]), d=24, at=[0, -159.0, 0]) for q in OPEN_R]
        + [dict(cut=True, pts=own([[x - HW, z] for x, z in q]), d=24, at=[0, 159.0, 0]) for q in OPEN_F],
        what="front elevation of the case pulled along the depth; all heights from the underside",
        c="drw",
        src="M9+M10+M12",
        tol=0.2,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1a1a1b",
    finish="fine leather grain on the rims and walls",
    maker_part=None,
    detail=[
        "A 2.0 mm rim of the case shows at the front and a 2.3 mm rim at the rear of the metal sheet; their outer edges are rounded 1 mm.",
        "Front and rear wall each carry a sunk, smooth, printed panel that follows the outline.",
        "Both lower ends are cut away in a slope with a smooth hand hollow in it: 107 mm long outside, 83 inside, 27 mm deep, its roof at 18 mm, ends leaning, inner upper edge rounded about 8 mm.",
        "21 screw posts rise from the bottom; seen from below they are deep round wells, 7.8 mm wide with a rounded edge, the screw head at the end.",
        "The base is a piece of its own between the front and the rear frame: thin seams at y 2.30 and 337.98. On the white DDJ-SX-W the base is light grey and the frames are white.",
        "Six shallow recesses hold the foot mats.",
        "The underside carries a printed block diagram, words and approval lines: every place is in bottom_panel of dossier.json.",
        "A blind opening behind every socket, knob and switch of the walls (measured with those pieces).",
    ],
    refs=[
        ("M10", "front outline"),
        ("M9", "rear outline and wall panel"),
        ("X4", "bottom case from inside, posts and feet"),
        ("UA", "the whole underside"),
        ("UB", "underside and rear wall"),
        ("UK", "print on the black underside"),
        ("WANG", "right end and front wall"),
        ("WREAR", "rear wall"),
        ("LENDB", "left end and front wall"),
        ("RR1", "cut-away end from the rear"),
        ("IN2", "the frame without the metal sheet"),
        ("IN4", "unit from below without the base"),
    ],
    build=[
        "Pull the front outline along the depth: full outline for the rims, 1.0 mm smaller under the sheet.",
        "Sink the front and rear wall panels.",
        "Round the outer edges of the rims by 1 mm.",
        "Cut the openings of the wall pieces, the two hand hollows, the 21 screw wells and the six foot recesses.",
        "Print the underside (bottom_panel), light grey on black, seen from below with the rear edge up.",
        "Fine leather grain on every plastic face outside the wall panels.",
    ],
    unknown=["wall thickness", "rounding inside the hand hollows"],
)
P.part(
    "top_cover",
    "Top cover: brushed metal sheet with every opening",
    "plate",
    dict(w=drw(656.18, "M10", "F53, flat part between the two bends", 0.2), d=D - RIMF - RIMR, h=SHEET),
    dims=dict(edge_line=photo(0.3, "TOP", "bright line where the sheet meets the rim", 0.15)),
    look=dict(type="plate"),
    material="metal (est steel)",
    colour=BLACK,
    finish="brushed left to right, black, satin; white print",
    maker_part="300-S1-2043",
    detail=[
        "One sheet with the two folded ends (piece cover_end).",
        "The brushing is fine: hairlines run along x.",
        "White on black; the second functions stand dark on light grey fields.",
    ],
    refs=[
        ("X3", "the sheet with all its holes, number 63"),
        ("M12", "outline and openings of the deck"),
        ("M14", "openings of the mixer"),
        ("TOP", "brushing and print"),
    ],
    build=[
        "Flat plate, 1.0 mm.",
        "Cut one opening for every piece from assembly.json.",
        "Brushed texture along x, then the print.",
        "Fold both ends down (cover_end).",
    ],
    unknown=["kind of metal"],
)
arc = lambda r, z0=50.0: [
    [round(-HW + 3.95 - r * math.sin(math.radians(a)) + 0, 2), round(47.0 + r * math.cos(math.radians(a)), 2)]
    for a in (0, 15, 30, 45, 60, 75, 88)
]
END = arc(3.0) + [[-HW, 21.55], [-HW + 1.0, 21.55]] + arc(2.0)[::-1]
xm = (min(q[0] for q in END) + max(q[0] for q in END)) / 2
P.part(
    "cover_end",
    "Top cover, end folded down",
    "panel",
    dict(
        w=drw(3.95, "M9", "F163, bend and lean together", 0.15),
        d=D - RIMF - RIMR,
        h=drw(
            28.45,
            "M9",
            "from the top face to z 21.55, where the leaning line of the end stops; the dark line under the sheet lies at 22.0 on the mean of three solved pictures",
            0.8,
        ),
    ),
    dims=dict(sheet=SHEET, bend_r=drw(3.0, "M9", "F163", 0.2)),
    profile=dict(kind="outline_xz", pts=[[round(x - xm, 2), round(z - 21.55, 2)] for x, z in END], c="drw", src="M9", tol=0.2),
    look=dict(type="plate"),
    material="metal (est steel)",
    colour=BLACK,
    finish="brushed, black, satin",
    maker_part="300-S1-2043",
    detail=["One sheet with the top cover: no seam at the bend."],
    refs=[("M9", "end outline"), ("X3", "the sheet with its folded ends"), ("WANG", "right end")],
    build=[
        "Bend the sheet by 3.0 mm outer radius, then straight down, leaning out by 0.93 mm.",
        "Join it to the top cover without a seam.",
    ],
    unknown=["exact lower edge of the fold"],
)
for side, f, n in (("front", "F157", "501-S1-2522"), ("rear", "F157", None)):
    q = R[f]
    P.part(
        f"{side}_panel",
        f"Printed {side} panel sheet",
        "panel",
        dict(w=q.w, d=est(0.4, "usual printed plastic sheet", 0.2), h=q.h),
        dims=dict(gap_to_step=drw(1.8, "M9", "F157 to F36", 0.2)),
        profile=dict(
            kind="solids",
            solids=[dict(pts=[[round(x - HW, 2), round(z - 8.50, 2)] for x, z in simplify(q.pts, 0.03)], d=0.4, at=[0, 0, 0])]
            + [
                dict(cut=True, pts=[[round(x - HW, 2), round(z - 8.50, 2)] for x, z in o], d=2, at=[0, 0, 0])
                for o in (OPEN_F if side == "front" else OPEN_R)
            ],
            c="drw",
            src="M9+M10+WFRONT+WREAR",
            tol=0.2,
        ),
        look=dict(type="plate"),
        material="printed plastic sheet (est)",
        colour="#141415",
        finish="smooth, half gloss: it mirrors bright things softly; white print",
        maker_part=n,
        refs=[
            ("M10" if side == "front" else "M9", "sheet outline"),
            ("WFRONT" if side == "front" else "WREAR", "sheet straight on"),
            ("X4", "the sheet in the exploded view"),
        ]
        + (
            [("RF1", "left half on a real unit"), ("RF2", "right half on a real unit"), ("RCURVE", "right half close up")]
            if side == "front"
            else [
                ("RIN", "inputs on a real unit"),
                ("ROUT", "outputs on a real unit"),
                ("RR1", "right part on a real unit"),
                ("RR2", "middle on a real unit"),
                ("RR3", "left part on a real unit"),
            ]
        ),
        build=["Flat sheet in the sunk wall panel.", "Cut the openings of the sockets, knobs and switches.", "White print."],
        unknown=["thickness"],
    )
P.part(
    "foot",
    "Rubber foot mat",
    "foot",
    dict(
        w=drw(25.1, "M10", "foot in the front drawing", 0.5),
        d=drw(8.1, "X4", "width of the mat in the exploded view; 8.0 on the underside photos", 0.4),
        h=drw(2.34, "M10", "2.04 below the case, F6, and about 0.3 in its recess", 0.3),
        corner_r=drw(4.0, "X4", "round ends", 0.5),
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0e0e0e",
    finish="matt",
    maker_part="612-S1-445",
    detail=["Six flat mats with half-round ends, long side left to right."],
    refs=[
        ("X4", "six mats, number 90"),
        ("M10", "three across, 25.1 mm wide"),
        ("UA", "all six mats from below"),
        ("UB", "mats from below"),
        ("WFRONT", "feet from the front"),
        dict(
            source="spare part",
            url="https://instrumentalparts.com/foot-mat/",
            shows="spare part 612-S1-445: foot mat, shop page without a picture",
        ),
    ],
    build=["Flat rounded slab, 0.4 mm edge radius."],
    unknown=["draft of the sides"],
)


# ---- plates let into the sheet -------------------------------------------------------------------------------------------
def rr(w, d, r, cx=0.0, cy=0.0, k=6):
    return [
        [
            round(cx + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / k)), 2),
            round(cy + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / k)), 2),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(k + 1)
    ]


circ = lambda dia, cx=0.0, cy=0.0, n=48: [
    [round(cx + dia / 2 * math.cos(2 * math.pi * i / n), 2), round(cy + dia / 2 * math.sin(2 * math.pi * i / n), 2)]
    for i in range(n)
]
q = T["F346"]
pw, pd = photo(19.9, "TOP", "grey plate inside the dark gap", 0.2), photo(59.8, "TOP", "grey plate inside the dark gap", 0.2)
P.part(
    "deck_plate",
    "Gloss plate under the deck keys",
    "panel",
    dict(w=pw, d=pd, h=est(1.5, "plate let into the sheet", 0.7), corner_r=photo(5.0, "TOP", "corner of the plate", 0.3)),
    dims=dict(opening_w=q.w, opening_d=q.h, opening_corner_r=q.r, hole_small=T["F352"].dia, hole_large=T["F347"].dia),
    profile=dict(
        kind="xy",
        xy=rr(19.9, 59.8, 5.0),
        holes=[circ(12.3, 0, -19.0), circ(16.3), circ(12.3, 0, 19.0)],
        c="drw",
        src="M12+TOP",
        tol=0.2,
    ),
    look=dict(type="plate"),
    material="plastic sheet (est)",
    colour="#2b2b2d",
    finish="gloss, dark: it mirrors the room, so it looks mid grey (#77787a) on the maker picture from above and black on photos of real units",
    maker_part="501-S1-2521",
    detail=["A dark gap 0.35 mm wide runs round it.", "Grey on the white DDJ-SX-W."],
    refs=[
        ("M12", "outline F346 and the three key holes"),
        ("TOP", "plate from above"),
        ("X3", "number 81"),
        ("RDECK", "plate on a real unit"),
        ("RDK", "plate close up: the light runs over it from black to grey"),
        ("RJOG", "plate on a real unit in white light: black"),
        dict(
            source="spare part",
            url="https://instrumentalparts.com/deck-panel/",
            shows="spare part 501-S1-2521: deck panel, shop page without a picture",
        ),
    ],
    build=["Rounded plate with three round holes.", "Lies in its opening, level with the sheet."],
    unknown=["true thickness"],
)
q = X["F228"]
P.part(
    "fader_plate",
    "Crossfader plate",
    "plate",
    dict(w=q.w - 0.5, d=q.h - 0.5, h=SHEET, corner_r=photo(1.0, "TOP", "rear corners", 0.3)),
    dims=dict(
        opening_w=q.w,
        opening_d=q.h,
        opening_corner_r=photo(1.2, "TOP", "rear corners", 0.3),
        slot_w=drw(52.0, "M14", "F546.x0 to F545.x1", 0.2),
        slot_d=X["F545"].h,
    ),
    profile=dict(kind="xy", xy=rr(122.16, 34.07, 1.0), holes=[rr(52.0, 3.0, 0.3, 0.06, -0.22)], c="drw", src="M14", tol=0.2),
    look=dict(type="plate"),
    material="metal (est), as the sheet",
    colour=BLACK,
    finish="brushed left to right, black",
    detail=[
        "Held by two screws; taken off to change the crossfader.",
        "A narrow dark gap runs round it; the front edge lies at the case rim.",
    ],
    refs=[("M14", "outline F228, slot and lines"), ("X3", "plate over the crossfader"), ("TOP", "plate from above")],
    build=["Rounded plate with the crossfader slot.", "Level with the sheet, 0.25 mm gap round it."],
    unknown=["thickness"],
)
q, u, v = T["F361"], T["F362"], T["F359"]
STRIP = photo(-2.4, "TOP", "the marks lie 0.6 mm nearer to the middle of the picture on both decks", 0.8)
SY0, SY1 = photo(60.5, "TOP", "rear edge of the panel", 0.2), photo(70.2, "TOP", "foot of the front slope", 0.2)
ST = float(STRIP)
wedge = lambda n, long, x, y, turn: dict(
    pts=[[0, ST - 0.6], [-n, ST - 0.6], [-n, ST], [-0.35, 0.05], [0, 0.1]], d=long, at=[x, y, 0], turn=turn
)
hx, y0, y1 = 72.10, 57.85 - 66.40, 74.95 - 66.40  # half length, rear and front edge from the middle of the opening
P.part(
    "strip_tray",
    "Tray of the needle search strip",
    "bezel",
    dict(w=q.w, d=q.h, h=est(0.1, "its edge is level with the sheet", 0.15), corner_r=q.r),
    dims=dict(
        opening_w=q.w,
        opening_d=q.h,
        opening_corner_r=q.r,
        inner_w=u.w,
        inner_d=u.h,
        rear_wall=photo(2.65, "TOP", "y 57.85 to 60.5", 0.25),
        front_slope=photo(4.75, "TOP", "y 70.2 to 74.95", 0.25),
        end_wall=drw(3.0, "M12", "F361 to F359", 0.15),
        floor_below_top_face=-STRIP,
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[
            wedge(2.65, 144.2, 0, y0, 270),
            wedge(4.75, 144.2, 0, y1, 90),
            wedge(3.0, 17.1, hx, 0, 0),
            wedge(3.0, 17.1, -hx, 0, 180),
        ],
        c="photo",
        src="M12+TOP",
        tol=0.4,
    ),
    material="black plastic (est ABS)",
    colour="#0f0f10",
    finish="satin; the front slope catches the light",
    refs=[("M12", "plan F361, F362"), ("CFX", "strip close up"), ("RFX", "strip on a real unit"), ("TOP", "tray from above")],
    build=["Rounded opening in the sheet.", "Four sloping walls down to the panel; the front one is the widest."],
    unknown=["whether the panel leans"],
)
P.part(
    "needle_strip",
    "Needle search strip, touch panel",
    "strip",
    dict(w=v.w, d=SY1 - SY0, h=est(1.0, "touch panel", 0.5), corner_r=photo(1.0, "TOP", "corners of the panel", 0.4)),
    dims=dict(
        below_top_face=-STRIP,
        drawn_d=v.h,
        tick_count=drw(31, "M12", "shapes counted", 0),
        tick_pitch=drw(3.913, "M12", "F382 to F372", 0.02),
    ),
    look=dict(type="touch_strip"),
    material="printed sheet over a touch sensor",
    colour="#2f2f30",
    finish="fine matt grain; white marks",
    maker_part="501-S1-2524",
    detail=[
        "31 white lines between two white wedges.",
        "The drawing shows it 13.4 mm deep; from above 9.7 mm of it can be seen in front of the front slope.",
    ],
    refs=[
        ("M12", "panel and marks"),
        ("TOP", "strip from above"),
        ("CFX", "strip close up"),
        ("RFX", "strip on a real unit"),
        dict(
            source="spare part",
            url="https://instrumentalparts.com/search-panel/",
            shows="spare part 501-S1-2524: search panel, shop page without a picture",
        ),
    ],
    build=["Flat panel at the bottom of the tray with the white marks."],
    unknown=["slope of the panel"],
)


# ---- knobs ---------------------------------------------------------------------------------------------------------------
def fluted(rz, r0, z0, r1, z1, dia, turn=0.0, n=12, colour="#0b0b0c", skip=(), top=None):
    """turned body, n round grooves (their floor at radius r0 at height z0 and r1 at z1), disc on top"""
    L = math.hypot(r1 - r0, z1 - z0)
    s = [dict(rz=rz, colour=colour)]
    for i in range(n):
        if i in skip:
            continue
        a = math.radians(turn + 360 / n * i)
        q = r0 + dia / 2
        s.append(
            dict(
                cut=True,
                cyl=[dia, round(L + 3, 2)],
                at=[round(q * math.sin(a), 3), round(-q * math.cos(a), 3), z0],
                axis=[round((r1 - r0) / L * math.sin(a), 4), round(-(r1 - r0) / L * math.cos(a), 4), round((z1 - z0) / L, 4)],
            )
        )
    return s + ([top] if top else [])


rib = lambda pts, w=1.2: dict(pts=[[round(-a, 2), b] for a, b in pts], d=w, at=[0, 0, 0], turn=90, colour="#f2f2f2")
SKIRT = [[0, 1.2], [8.0, 1.2], [7.98, 2.39], [6.78, 3.0]]
BODY = [[6.68, 4.0], [6.51, 5.0], [6.41, 6.0], [6.26, 8.0], [6.12, 10.0], [5.99, 12.0], [5.88, 14.0]]
kd = lambda **k: dict(
    dict(
        shaft_dia=AW(5.9, "shaft between knob and sheet", 0.15),
        skirt_bottom_h=Z(1.2, "F1011"),
        skirt_h=Z(2.39, "F1011"),
        groove_count=drw(12, "M12", "one every 30 degrees", 0),
        groove_w=drw(2.05, "M12", "F2242", 0.15),
        groove_start_h=Z(4.15, "F1008"),
        pointer_w=drw(1.2, "M12", "F2295", 0.1),
    ),
    **k,
)
KREF = [("X3", "knobs in the exploded view"), ("WREAR", "knob from the side")]
P.part(
    "knob",
    "Tall rotary knob (FX 1 to 3, HI, MID, LOW, HEADPHONES LEVEL, CROSS F. CURVE)",
    "knob",
    dict(
        dia=drw(12.24, "M9", "F1225 at 10 mm height", 0.15),
        skirt_dia=T["F2300"].w,
        h=Z(19.89, "F924 and F2476"),
        top_dia=drw(10.2, "M9+M10", "flat top", 0.15),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2a2a2a", body_color="#0b0b0c", ribs=12),
    dims=kd(
        pointer_rises_above_cap=Z(0.5, "F924, 20.38 to 19.88", 0.1),
        pointer_len_on_top=T["F2295"].h,
        body_dia_bottom=drw(13.5, "M9", "F1011", 0.15),
        body_dia_top=drw(11.24, "M10", "F1779 at 19.4 mm", 0.1),
        groove_depth_bottom=drw(0.3, "M12", "F2242", 0.15),
        groove_depth_top=drw(1.0, "M12", "F2243 and F2264", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=fluted(
            SKIRT + BODY + [[5.71, 17.43], [5.62, 19.40], [5.10, 19.89], [0, 19.89]], 6.28, 4.15, 4.62, 19.89, 2.1, skip=(0,)
        )
        + [
            dict(cyl=[5.9, 2.0], at=[0, 0, 0], colour="#1c1c1d"),
            rib(
                [
                    (6.4, 2.9),
                    (6.95, 2.9),
                    (6.75, 4.2),
                    (6.3, 8),
                    (6.0, 13),
                    (5.78, 19.5),
                    (5.45, 20.2),
                    (5.1, 20.39),
                    (-0.8, 20.39),
                    (-0.8, 19.7),
                    (4.6, 19.7),
                    (5.2, 12),
                ]
            ),
        ],
        c="drw",
        src="M9+M10+M12",
        tol=0.2,
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="satin black, white pointer",
    detail=[
        "Round skirt 16.0 mm wide that floats 1.2 mm above the sheet; only the shaft shows under it.",
        "12 grooves; the white pointer stands where the first one would be and runs over the top edge down to the skirt.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M12", "end marks at 210 and 150 degrees", 3)),
    mount="push fit on the shaft",
    maker_part="100-S1-3006",
    refs=[("M9", "side outline"), ("M12", "plan with grooves and pointer"), ("CFX", "three knobs close up")] + KREF,
    build=[
        "Turn the outline.",
        "Cut 12 grooves with round lower ends, leave out the one under the pointer.",
        "Add the pointer rib.",
    ],
    unknown=["bore"],
)
P.part(
    "knob_beats",
    "BEATS dial knob (no pointer)",
    "encoder",
    dict(
        dia=drw(12.4, "M9", "F1189 at 10 mm height", 0.15),
        skirt_dia=T["F2373"].w,
        h=Z(19.88, "F2422"),
        top_dia=drw(10.4, "M10", "F2422 flat top", 0.15),
    ),
    look=dict(type="encoder", style="encoder fluted", cap_color="#2a2a2a", ribs=12),
    dims={
        k: v
        for k, v in kd(
            body_dia_bottom=drw(13.5, "M9", "F1189", 0.15), body_dia_top=drw(11.46, "M10", "F2422 at 19.4 mm", 0.1)
        ).items()
        if k != "pointer_w"
    },
    profile=dict(
        kind="solids",
        solids=fluted(
            SKIRT
            + [
                [6.66, 4.0],
                [6.49, 6.0],
                [6.34, 8.0],
                [6.20, 10.0],
                [6.07, 12.0],
                [5.96, 14.0],
                [5.79, 17.5],
                [5.73, 19.38],
                [5.20, 19.88],
                [0, 19.88],
            ],
            6.28,
            4.15,
            4.62,
            19.88,
            2.1,
            turn=15,
        )
        + [dict(cyl=[5.9, 2.0], at=[0, 0, 0], colour="#1c1c1d")],
        c="drw",
        src="M9+M10+M12",
        tol=0.2,
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="satin black, plain top",
    detail=["As the FX knob, but turns without end and has 12 grooves and no pointer."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    mount="push fit on the shaft",
    maker_part="100-S1-3007",
    refs=[("M9", "side outline"), ("M12", "plan"), ("CFX", "knob close up")] + KREF,
    build=["Turn the outline.", "Cut 12 grooves."],
    unknown=["detents per turn"],
)
P.part(
    "knob_level",
    "Short rotary knob (TRIM, MASTER LEVEL, BOOTH, HEADPHONES MIX)",
    "knob",
    dict(
        dia=drw(12.6, "M9", "F825 at 9 mm height", 0.15),
        skirt_dia=X["F1242"].w,
        h=Z(16.18, "F831"),
        top_dia=drw(10.6, "M9", "F831 flat top", 0.2),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2a2a2a", body_color="#0b0b0c", ribs=12),
    dims=kd(
        pointer_rises_above_cap=Z(0.5, "F848, 16.68 to 16.18", 0.1),
        pointer_len_on_top=drw(7.6, "M14", "F1297", 0.3),
        body_dia_bottom=drw(13.8, "M9", "F825", 0.15),
        body_dia_top=drw(11.82, "M9", "F825 at 15.7 mm", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=fluted(
            [
                [0, 1.2],
                [8.0, 1.2],
                [7.99, 2.38],
                [6.90, 2.88],
                [6.79, 4.08],
                [6.62, 5.28],
                [6.48, 6.86],
                [6.34, 8.83],
                [6.25, 10.07],
                [6.13, 11.93],
                [6.03, 13.8],
                [5.91, 15.68],
                [5.35, 16.18],
                [0, 16.18],
            ],
            6.35,
            4.09,
            4.75,
            16.18,
            2.1,
            skip=(0,),
        )
        + [
            dict(cyl=[5.9, 2.0], at=[0, 0, 0], colour="#1c1c1d"),
            rib(
                [
                    (6.4, 2.8),
                    (7.05, 2.8),
                    (6.85, 4.2),
                    (6.45, 8),
                    (6.0, 15.8),
                    (5.7, 16.5),
                    (5.35, 16.68),
                    (-0.8, 16.68),
                    (-0.8, 16.0),
                    (4.9, 16.0),
                    (5.5, 10),
                ]
            ),
        ],
        c="drw",
        src="M9+M14",
        tol=0.2,
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="satin black, white pointer",
    detail=["As the tall knob, 3.7 mm shorter."],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M14", "end marks at 210 and 150 degrees", 3)),
    mount="push fit on the shaft",
    maker_part="100-S1-3008",
    refs=[("M9", "side outline"), ("M14", "plan"), ("RPHONES", "knobs on a real unit")] + KREF,
    build=["Turn the outline.", "Cut 12 grooves, leave out the one under the pointer.", "Add the pointer rib."],
    unknown=["bore"],
)
P.part(
    "knob_filter",
    "FILTER knob with a spun top",
    "knob",
    dict(
        dia=drw(14.24, "M9", "F902 at 2.8 mm height", 0.2),
        h=Z(17.73, "F1759"),
        top_dia=photo(10.7, "WFRONT", "flat top from the front", 0.3),
    ),
    look=dict(type="knob", style="knob_pointer fluted metal_top", cap_color="#77787a", body_color="#0b0b0c", ribs=12),
    dims=dict(
        edge_dia=drw(12.76, "M9", "F860 at 16.7 mm", 0.15),
        edge_h=Z(16.73, "F902"),
        groove_count=drw(12, "M14", "one every 30 degrees", 0),
        groove_w=drw(1.3, "M14", "F2959 to F3000", 0.2),
        pointer_w=drw(1.2, "M14", "F2950", 0.1),
        pointer_rises_above_cap=Z(0.5, "pointer 18.2 to 18.3", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=fluted(
            [[0, 0.5], [7.23, 0.5], [7.11, 2.81], [6.39, 16.73], [6.06, 17.0], [5.71, 17.21], [5.36, 17.73], [0, 17.73]],
            6.75,
            1.0,
            5.6,
            16.6,
            1.9,
            skip=(0,),
        )
        + [
            dict(cyl=[10.4, 0.06], at=[0, 0, 17.7], colour="#8d8e90", metal=True),
            dict(cyl=[5.9, 2.0], at=[0, 0, 0], colour="#1c1c1d"),
            rib(
                [
                    (6.9, 2.0),
                    (7.5, 2.0),
                    (6.75, 16.6),
                    (6.1, 17.7),
                    (5.6, 18.2),
                    (-1.0, 18.2),
                    (-1.0, 17.5),
                    (5.0, 17.5),
                    (5.8, 10),
                ]
            ),
        ],
        c="drw",
        src="M9+M10+M14",
        tol=0.3,
    ),
    material="plastic with a spun metal-look top",
    colour="#0b0b0c",
    finish="satin black side, spun dark silver top, white pointer",
    detail=["No skirt.", "The top is spun: a bright fan turns with the light."],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M14", "ends of the red scale", 3)),
    mount="push fit on the shaft",
    maker_part="100-S1-3009",
    refs=[
        ("M9", "side outline"),
        ("M14", "plan"),
        ("RMIX", "FILTER knobs on a real unit"),
        dict(
            source="spare part",
            url="https://instrumentalparts.com/filter-rotate-knob/",
            shows="spare part 100-S1-3009: FILTER knob, shop page without a picture",
        ),
    ]
    + KREF,
    build=["Turn the outline.", "Cut 12 shallow grooves that end under the top chamfer.", "Spun disc on top, pointer over it."],
    unknown=["bore", "height of its lower edge"],
)
P.part(
    "browse_knob",
    "Browse dial, turns and pushes",
    "encoder",
    dict(dia=X["F1012"].w, h=Z(14.10, "F1277"), top_dia=X["F1013"].w, ring_dia=X["F977"].w),
    look=dict(type="encoder", style="encoder fluted metal_top", cap_color="#3a3b3d", ribs=12),
    dims=dict(
        edge_h=Z(12.57, "F1293"),
        edge_dia=drw(18.14, "M9", "F1277", 0.1),
        groove_count=drw(12, "M14", "one every 30 degrees", 0),
        groove_w=drw(2.8, "M14", "F1006", 0.2),
        groove_floor_r=drw(8.35, "M14", "F992", 0.1),
        groove_top_h=Z(13.45, "F1276"),
    ),
    profile=dict(
        kind="solids",
        solids=fluted(
            [[0, 0.1], [9.42, 0.1], [9.07, 12.57], [8.98, 12.89], [8.80, 13.10], [7.53, 14.10], [0, 14.10]],
            8.35,
            -0.5,
            8.2,
            11.6,
            2.8,
            turn=15,
        )
        + [dict(cyl=[15.0, 0.06], at=[0, 0, 14.07], colour="#55565a", metal=True)],
        c="drw",
        src="M9+M14",
        tol=0.2,
    ),
    material="plastic with a spun metal-look top",
    colour="#101011",
    finish="satin black side, spun dark top",
    detail=["It stands in a 23.6 mm black dished ring, deep enough that the foot of the knob is not seen."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    maker_part="100-S1-3010",
    refs=[("M9", "side outline"), ("M14", "plan with its ring"), ("RLOAD", "knob on a real unit")] + KREF,
    build=["Turn the outline.", "Cut 12 grooves with round upper ends.", "Spun disc on top."],
    unknown=["detents per turn"],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
PG, KU = "https://instrumentalparts.com/", "#1b1b1d"  # page of the parts shop; black print on a key
page = lambda slug, no, what: dict(
    source="spare part", url=f"{PG}{slug}/", shows=f"spare part {no}: {what}, shop page without a picture"
)
KH = lambda v=1.5, how="keys in both elevations: straight to 1.0, then a bevel to the flat top": Z(v, how, 0.15)


def lit(w, d, r, opening, top, colour, glow=0.6, h=1.5, run=0.8, ink=KU, deep=1.6):
    """milky clear key: light in the gap round it, body with a bevel, black print on the flat top"""
    s = (
        [
            dict(
                box=[round(opening[0] - 0.04, 2), round(opening[1] - 0.04, 2), 0.4],
                r=opening[2],
                at=[0, 0, -deep],
                colour=colour,
                glow=glow,
            )
        ]
        if opening
        else []
    )
    return (
        s
        + [dict(inset=[[0, -deep + 0.2], [0, h - 0.5], [run, h]], w=w, d=d, r=r, colour=colour, glow=glow)]
        + ([dict(box=[top[0], top[1], 0.05], r=0.35, at=[0, 0, h - 0.02], colour=ink)] if top else [])
    )


MILK, KLOOK = "milky clear plastic with a black printed top (est ABS)", "gloss sides, satin black print"
KBUILD = [
    "Milky clear block with a flat top and a bevel all round.",
    "Black print over the flat top; the letters are left clear.",
    "Light from below: letters, bevel and the gap round the key glow.",
]


def key(
    id,
    name,
    body,
    opening,
    top,
    colour,
    light,
    refs,
    maker=None,
    detail=(),
    h=None,
    glow=0.6,
    unknown=("height of the travel",),
    same_as=None,
    **k,
):
    """body, opening: drawing shapes; top: black field [w, d] with its source"""
    h = h or KH()
    hole = (
        dict(half_opening_w=opening.w)
        if id == "key_loop"
        else dict(opening_w=opening.w, opening_d=opening.h, opening_corner_r=opening.r)
    )
    P.part(
        id,
        name,
        "button",
        dict(w=body.w, d=body.h, h=h, corner_r=body.r),
        look=dict(type="button", style="framed", light=light, top_color=KU),
        dims=dict(
            **hole,
            top_print_w=top[0],
            top_print_d=top[1],
            bevel_h=Z(0.5, "last step of the outline", 0.1),
            bevel_run=Z(0.8, "last step of the outline", 0.1),
        ),
        profile=dict(
            kind="solids",
            solids=lit(
                float(body.w),
                float(body.h),
                float(body.r),
                (float(opening.w), float(opening.h), float(opening.r)),
                (float(top[0]), float(top[1])),
                colour,
                glow,
                float(h),
            ),
            c="drw",
            src="M12+M10",
            tol=0.2,
        ),
        material=MILK,
        colour=colour,
        finish=KLOOK,
        detail=list(detail),
        light=dict(colour=colour, where="letters, bevel and the gap round the key"),
        mount="snaps in from below, dome or tact switch under it",
        maker_part=maker,
        refs=refs,
        build=KBUILD,
        unknown=list(unknown),
        same_as=same_as,
    )
    return id


TW, TD = photo(24.35, "TOP", "black field, mean of 20 keys", 0.15), photo(4.33, "TOP", "black field, mean of 20 keys", 0.1)
K27 = (T["F2375"], T["F2374"], (TW, TD))
key(
    "key_fx",
    "Effect keys ON and TAP",
    *K27,
    RED,
    "red",
    [("M12", "plan F2374 to F2376"), ("CFX", "ON keys close up"), ("TOP", "keys from above"), ("M10", "height")],
    detail=["On the picture the light fills the opening to its edge: 27.4 x 7.4 mm."],
)
key(
    "key_mode",
    "Pad mode key",
    T["F2044"],
    T["F2046"],
    (TW, TD),
    BLUE,
    "blue",
    [
        ("M12", "plan F2044 to F2047"),
        ("CPAD", "keys and pads close up"),
        ("RPADS", "keys unlit on a real unit: black top, milky edge"),
    ],
    detail=["Black top, milky edge; unlit the edge looks grey."],
    same_as="key_fx",
)
key(
    "key_autoloop",
    "AUTO LOOP key",
    T["F2062"],
    T["F2060"],
    (TW, TD),
    RED,
    "red",
    [("M12", "plan F2060 to F2063"), ("TOP", "key from above"), ("ANG", "key at an angle")],
    same_as="key_fx",
)
key(
    "key_hcue",
    "Headphones CUE and MASTER CUE keys",
    X["F945"],
    X["F943"],
    (TW, TD),
    RED,
    "red",
    [("M14", "plan F943 to F946"), ("RMIX", "keys on a real unit"), ("TOP", "keys from above")],
    same_as="key_fx",
)
key(
    "key_load",
    "LOAD key of channels 3 and 4 (white)",
    X["F964"],
    X["F963"],
    (TW, TD),
    KEYW,
    "white",
    [("M14", "plan F963 to F965"), ("RLOAD", "keys on a real unit"), ("TOP", "keys from above")],
    glow=0.8,
    same_as="key_fx",
)
key(
    "key_load_blue",
    "LOAD key of channels 1 and 2 (blue)",
    X["F967"],
    X["F966"],
    (TW, TD),
    BLUE,
    "blue",
    [("M14", "plan F966 to F968"), ("RLOAD", "keys on a real unit"), ("TOP", "keys from above")],
    same_as="key_load",
)
key(
    "key_fxassign",
    "FX assign key 1 or 2",
    X["F1019"],
    X["F1017"],
    (photo(8.4, "TOP", "black field", 0.2), photo(4.4, "TOP", "black field", 0.15)),
    RED,
    "red",
    [
        ("M14", "plan F1017 to F1020"),
        ("RMIX", "keys on a real unit"),
        ("TOP", "keys from above"),
        page("button-1-2", "100-S1-2994", "1 and 2 key"),
    ],
    maker="100-S1-2994",
)
GRW, GRD = photo(9.4, "TOP", "black field", 0.2), photo(4.4, "TOP", "black field", 0.15)
key(
    "key_grid",
    "Small key with a light bar (ADJUST, SLIDE, KEY LOCK)",
    T["F294"],
    T["F293"],
    (GRW, GRD),
    RED,
    "red",
    [("M12", "plan F293 to F299"), ("TOP", "keys from above"), ("CTEMPO", "KEY LOCK close up")],
    detail=[
        "No letters: a clear bar 5.0 x 1.0 mm with round ends glows in the black top.",
        "KEY LOCK is drawn 12.87 x 6.88 in the manual; on the photo it is the same key as ADJUST (12.4 x 7.35 lit).",
    ],
)
key(
    "key_loop",
    "Small loop and parameter key",
    T["F2068"],
    SimpleNamespace(
        w=drw(10.4, "M12", "half of the common opening, F2064, up to the saddle", 0.3), h=T["F2064"].h, r=T["F2064"].r
    ),
    (photo(8.43, "TOP", "black field, F2070", 0.1), photo(4.42, "TOP", "black field, F2070", 0.1)),
    RED,
    "red",
    [
        ("M12", "plan F2064 to F2084"),
        ("TOP", "keys from above"),
        ("ANG", "keys at an angle"),
        page("button-in-out", "100-S1A-2994", "IN and OUT keys, one piece"),
        page("button-2x", "100-S1B-2994", "1/2X and 2X keys, one piece"),
    ],
    maker="100-S1A-2994, 100-S1B-2994, 100-S1C-2994",
    detail=["Two keys share one opening of 27.2 x 7.2 mm; a sunk black bridge lies between them."],
)


def dark(id, name, body, opening, top, refs, maker=None, detail=(), h=None):
    h = h or KH()
    P.part(
        id,
        name,
        "button",
        dict(w=body.w, d=body.h, h=h, corner_r=body.r),
        look=dict(type="button", style="plain black", top_color="#2b2b2d"),
        dims=dict(
            opening_w=opening.w,
            opening_d=opening.h,
            opening_corner_r=opening.r,
            flat_top_w=top[0],
            flat_top_d=top[1],
            bevel_h=Z(0.5, "last step of the outline", 0.1),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    inset=[[0, -1.4], [0, float(h) - 0.5], [0.8, float(h)]],
                    w=float(body.w),
                    d=float(body.h),
                    r=float(body.r),
                    colour="#0d0d0e",
                ),
                dict(box=[float(top[0]), float(top[1]), 0.05], r=0.3, at=[0, 0, float(h) - 0.02], colour="#2b2b2d"),
            ],
            c="drw",
            src="M12+M9",
            tol=0.2,
        ),
        material="black plastic (est ABS)",
        colour="#0d0d0e",
        finish="gloss bevel, satin top",
        detail=list(detail),
        mount="tact switch under it",
        maker_part=maker,
        refs=refs,
        build=["Black block with a flat top and a bevel all round."],
        unknown=["height of the travel"],
    )


dark(
    "key_back",
    "BACK and LOAD PREPARE keys",
    X["F1034"],
    X["F1033"],
    (photo(12.6, "TOP", "flat top", 0.2), photo(4.7, "TOP", "flat top", 0.2)),
    [("M14", "plan F1033 to F1036"), ("RLOAD", "keys on a real unit"), ("TOP", "keys from above")],
    maker="100-S1-2992S",
    detail=["Not lit, no letters on the key."],
)
dark(
    "key_panel",
    "PANEL SELECT key",
    T["F2093"],
    T["F0"],
    (photo(9.9, "TOP", "flat top", 0.2), photo(4.7, "TOP", "flat top", 0.2)),
    [("M12", "plan F0, F2093"), ("TOP", "key from above"), ("WREAR", "side of the key, 1.5 mm high")],
    maker="100-SX-2989S",
    detail=["Not lit, no letters on the key."],
)
q, u = T["F286"], T["F287"]
P.part(
    "key_well",
    "Dished frame of the VINYL, CENSOR and SHIFT keys",
    "bezel",
    dict(w=q.w, d=q.h, h=est(0.3, "its lip stands just proud of the sheet", 0.2), corner_r=q.r),
    dims=dict(
        opening_w=q.w,
        opening_d=q.h,
        opening_corner_r=q.r,
        crest_w=u.w,
        crest_d=u.h,
        crest_r=u.r,
        key_hole_w=T["F283"].w,
        key_hole_d=T["F283"].h,
        key_hole_r=T["F283"].r,
        depth=est(1.2, "dark slopes, no side view", 0.6),
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(20.5, 12.5, 2.26), h=0.8, holes=[rr(18.7, 10.9, 2.0)], at=[0, 0, -0.5]),
            dict(xy=rr(19.2, 11.4, 2.1), h=0.5, holes=[rr(16.9, 9.6, 1.6)], at=[0, 0, -0.7], colour="#1c1c1e"),
            dict(xy=rr(17.4, 10.2, 1.7), h=0.4, holes=[rr(14.03, 8.28, 1.16)], at=[0, 0, -1.2], colour="#232325"),
        ],
        c="est",
        src="M12",
        tol=0.4,
    ),
    material="black plastic (est ABS)",
    colour="#111112",
    finish="satin; the lip shines",
    refs=[("M12", "plan F283, F286, F287"), ("CTEMPO", "VINYL key in its frame"), ("TOP", "three frames from above")],
    build=["Rounded frame with a thin raised lip.", "Slope down to a flat floor with the opening of the key."],
    unknown=["true depth and slope"],
)
q = T["F285"]
SPAN = (float(q.w), float(q.h), float(q.r))
for id, name, no, slug, col, where, more in (
    ("key_vinyl", "VINYL key", "100-S1C-2989", "vinyl-button", RED, "the whole key glows", ("Milky red, dark letters VINYL.",)),
    (
        "key_censor",
        "CENSOR key",
        "100-S1A-2989, 100-S1B-2989",
        "censor-button",
        RED,
        "the whole key glows",
        ("Milky red, dark letters CENSOR.",),
    ),
    (
        "key_shift",
        "SHIFT key",
        "100-S1-2989",
        "button-shift",
        None,
        None,
        ("Black with a light grey field 9.6 x 3.4 mm; dark letters SHIFT in it.", "Not lit."),
    ),
):
    body = [
        dict(
            inset=[[0, -1.6], [0, 1.0], [0.7, 1.5]],
            w=SPAN[0],
            d=SPAN[1],
            r=SPAN[2],
            colour="#e0303a" if col else "#0c0c0d",
            **(dict(glow=0.45) if col else {}),
        )
    ]
    P.part(
        id,
        name,
        "button",
        dict(w=q.w, d=q.h, h=KH(1.5, "VINYL seen from the rear"), corner_r=q.r),
        look=dict(type="button", style="plain", **(dict(light="red") if col else {})),
        dims=dict(
            bevel_h=est(0.5, "as the other keys", 0.2),
            **({} if col else dict(field_w=photo(9.6, "TOP", "light field", 0.2), field_d=photo(3.4, "TOP", "light field", 0.2))),
        ),
        profile=dict(kind="solids", solids=body, c="drw", src="M12", tol=0.3),
        material="milky clear plastic" if col else "black plastic (est ABS)",
        colour="#e0303a" if col else "#0c0c0d",
        finish="satin, printed letters",
        light=dict(colour=col, where=where) if col else None,
        detail=list(more),
        mount="tact switch under it",
        maker_part=no,
        refs=[
            ("M12", "plan F285"),
            ("CTEMPO" if id == "key_vinyl" else "RDECK" if id == "key_shift" else "TOP", "key close up"),
            ("WANG", "the same key on the white unit"),
        ]
        + ([page(slug, no, name)] if id == "key_shift" else []),
        build=["Rounded block with a bevel.", "Printed letters."],
        unknown=["height of the travel"],
        same_as=None if id == "key_vinyl" else "key_vinyl",
    )
a, b, c, d, e, f = (T[i] for i in ("F332", "F334", "F335", "F338", "F340", "F339"))
P.part(
    "key_slip",
    "SLIP key, small round",
    "button",
    dict(dia=c.dia, h=est(0.8, "low dome in its dish", 0.5)),
    dims=dict(dark_centre_dia=d.dia, dome_dia=e.dia, light_dot_dia=f.dia),
    look=dict(type="button", style="round_icon", light="red"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -1.5], [4.25, -1.5], [4.25, 0], [3.5, 0.55], [0, 0.55]], colour=RED, glow=0.6),
            dict(rz=[[0, 0.4], [3.51, 0.4], [3.04, 0.75], [1.6, 0.82], [0, 0.82]], colour="#161617"),
            dict(cyl=[2.5, 0.05], at=[0, 0, 0.8], colour=RED, glow=1.0),
        ],
        c="drw",
        src="M12",
        tol=0.3,
    ),
    material="clear plastic with a black dome (est)",
    colour=RED,
    finish="gloss",
    light=dict(colour=RED, where="ring and dot"),
    detail=["Red ring, black centre that shines, red dot 2.5 mm.", "It sits in a black dish 13 mm wide."],
    maker_part="100-S1-2991",
    refs=[
        ("M12", "plan F332 to F340"),
        ("CTEMPO", "key close up"),
        ("RDECK", "key on a real unit"),
        page("button-little-round", "100-S1-2991", "small round key"),
    ],
    build=["Clear round key, black dome, clear dot in the middle."],
    unknown=["height"],
)
a, b, c, d = (T[i] for i in ("F352", "F351", "F349", "F353"))


def deck(id, name, col, light, no, slug, same=None):
    P.part(
        id,
        name,
        "button",
        dict(dia=b.dia, h=photo(1.2, "ANG2+HIGH", "as the DUAL DECK key beside it", 0.3)),
        dims=dict(plate_hole_dia=a.dia, flat_top_dia=c.dia, black_disc_dia=d.dia),
        look=dict(type="button", style="round_icon", light=light),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[12.2, 0.3], at=[0, 0, -1.4], colour=col, glow=0.6),
                dict(rz=[[0, -1.2], [5.6, -1.2], [5.6, 0.5], [4.5, 1.2], [0, 1.2]], colour=col, glow=0.7),
                dict(cyl=[8.0, 0.05], at=[0, 0, 1.18], colour=KU),
            ],
            c="drw",
            src="M12",
            tol=0.3,
        ),
        material=MILK,
        colour=col,
        finish=KLOOK,
        light=dict(colour=col, where="ring and figure"),
        detail=[
            "Black disc with a clear figure, glowing ring round it.",
            "Only the chosen deck is lit; the other one is dark grey.",
        ],
        maker_part=no,
        refs=[
            ("M12", "plan F351 to F353"),
            ("RDECK", "keys on a real unit"),
            ("TOP", "keys from above"),
            page(slug, no.split(",")[0], name),
        ],
        build=["Clear round key with a bevel, black disc on it, clear figure."],
        unknown=["height"],
        same_as=same,
    )


deck("key_deck", "DECK 1 or DECK 2 key (blue)", BLUE, "blue", "100-S1-2990, 100-S1A-2990", "deck-1-button")
deck("key_deck_white", "DECK 3 or DECK 4 key (white)", KEYW, "white", "100-S1B-2990, 100-S1C-2990", "button-deck-3", "key_deck")
a, b, c, d = (T[i] for i in ("F347", "F5", "F3", "F348"))
arcs = lambda r, a0, a1, n=24: [
    [round(r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3), round(-r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3)]
    for i in range(n + 1)
]
P.part(
    "key_dual",
    "DUAL DECK key",
    "button",
    dict(dia=b.dia, h=photo(1.2, "ANG2+HIGH", "place of its letters on two solved pictures", 0.2)),
    dims=dict(plate_hole_dia=a.dia, flat_top_dia=c.dia, black_disc_dia=d.dia),
    look=dict(type="button", style="round_icon", light="blue"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=arcs(7.6, -90, 90), h=1.8, at=[0, 0, -1.2], colour=BLUE, glow=0.7),
            dict(xy=arcs(7.6, 90, 270), h=1.8, at=[0, 0, -1.2], colour=KEYW, glow=0.7),
            dict(xy=arcs(6.9, -90, 90), h=0.35, at=[0, 0, 0.6], colour=BLUE, glow=0.7),
            dict(xy=arcs(6.9, 90, 270), h=0.35, at=[0, 0, 0.6], colour=KEYW, glow=0.7),
            dict(xy=arcs(6.3, -90, 90), h=0.25, at=[0, 0, 0.95], colour=BLUE, glow=0.7),
            dict(xy=arcs(6.3, 90, 270), h=0.25, at=[0, 0, 0.95], colour=KEYW, glow=0.7),
            dict(cyl=[11.7, 0.05], at=[0, 0, 1.18], colour=KU),
        ],
        c="drw",
        src="M12",
        tol=0.3,
    ),
    material=MILK,
    colour=BLUE,
    finish=KLOOK,
    light=dict(colour=BLUE, where="ring and letters: rear half blue, front half white"),
    detail=["The rear half of the ring and DUAL glow blue, the front half and DECK white."],
    maker_part="100-S1-2996",
    refs=[
        ("M12", "plan F3, F5, F347, F348"),
        ("RDECK", "key on a real unit"),
        ("TOP", "key from above"),
        page("dual-deck-button", "100-S1-2996", "DUAL DECK key"),
    ],
    build=["Clear round key with a bevel, black disc on it.", "Two lights under it, split in the middle."],
    unknown=["height"],
)


def disc(id, name, key_dia, top_dia, letters, no, refs, tol=0.15):
    r, t = float(key_dia) / 2, float(top_dia) / 2
    P.part(
        id,
        name,
        "button",
        dict(dia=key_dia, h=Z(1.55, "F603, F604: straight to 0.55, bevel to 1.55", 0.15), top_dia=top_dia),
        dims=dict(bevel_h=Z(1.0, "F603 to F604", 0.1)),
        look=dict(type="button", style="round_icon metal_top", light=letters, top_finish="spun"),
        profile=dict(
            kind="solids",
            solids=[dict(rz=[[0, -1.6], [r, -1.6], [r, 0.55], [t, 1.55], [0, 1.55]], colour="#c9cacc", metal=True)],
            c="drw",
            src="M10+M12",
            tol=tol,
        ),
        material="plastic with a spun aluminium face (est)",
        colour="#c9cacc",
        finish="spun, bright fan; polished bevel",
        light=dict(colour=letters, where="the letters only"),
        maker_part=no,
        detail=["The letters are cut out of the metal face and lit from below."],
        mount="tact switch under it",
        refs=refs,
        build=["Turn the disc with its bevel.", "Spun face with the letters cut out, clear plastic in them."],
        unknown=["height of the travel"],
    )


disc(
    "key_play",
    "PLAY/PAUSE key",
    T["F316"].dia,
    T["F315"].dia,
    "#b6e600",
    "100-S1-2995",
    [("M12", "plan F311 to F316"), ("M10", "side, F603"), ("ANG2", "key at an angle"), ("TOP", "key from above")],
)
disc(
    "key_cue",
    "CUE key",
    T["F308"].dia,
    T["F307"].dia,
    "#ff9a1e",
    "100-S1-2995",
    [("M12", "plan F305 to F308"), ("ANG2", "key at an angle"), ("RDECK", "key on a real unit")],
)
disc(
    "key_sync",
    "SYNC key",
    T["F323"].dia,
    T["F322"].dia,
    "#ff2e35",
    "100-S1-2995",
    [("M12", "plan F320 to F323"), ("RDECK", "key on a real unit"), ("TOP", "key from above")],
)


def dish(id, name, opening, inner, refs, depth=1.2):
    o, i = float(opening.w) / 2 - 0.05, float(inner.w) / 2
    P.part(
        id,
        name,
        "ring",
        dict(dia=opening.w, h=est(0.2, "thin lip above the sheet", 0.2)),
        dims=dict(opening_dia=opening.w, inner_dia=inner.w, depth=est(depth, "dark dish, no side view", 0.6)),
        look=dict(type="bezel"),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[
                        [i, -1.9],
                        [o, -1.9],
                        [o, 0.08],
                        [o - 0.3, 0.2],
                        [o - 0.65, 0.05],
                        [i + 0.35, round(-depth * 0.75, 2)],
                        [i, -depth],
                        [i, -1.9],
                    ]
                ),
                dict(cyl=[2 * o - 1, 0.2], at=[0, 0, -2.1], colour="#040405"),
            ],
            c="est",
            src="M12",
            tol=0.5,
        ),
        material="black plastic (est ABS)",
        colour="#0e0e0f",
        finish="gloss",
        refs=refs,
        build=["Turned black ring: thin lip, then a slope down to the key."],
        unknown=["depth and slope"],
    )


dish(
    "transport_ring",
    "Dish round the PLAY and CUE keys",
    T["F311"],
    T["F314"],
    [("M12", "plan F305, F306, F311 to F314"), ("ANG2", "dish at an angle"), ("TOP", "dish from above")],
)
dish(
    "sync_ring",
    "Dish round the SYNC key",
    T["F320"],
    T["F321"],
    [("M12", "plan F320, F321"), ("RDECK", "dish on a real unit"), ("TOP", "dish from above")],
)
dish(
    "slip_ring",
    "Dish round the SLIP key",
    T["F332"],
    T["F335"],
    [("M12", "plan F332, F334, F335"), ("CTEMPO", "dish close up"), ("RDECK", "dish on a real unit")],
)
dish(
    "browse_ring",
    "Dish round the browse knob",
    X["F977"],
    X["F976"],
    [("M14", "plan F975 to F978"), ("RLOAD", "dish on a real unit"), ("TOP", "dish from above")],
    1.5,
)
q, u = T["F2037"], T["F2035"]
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=q.w, d=q.h, h=Z(2.0, "F836 and F843: straight to 1.0, then round to 2.0", 0.15), corner_r=q.r),
    dims=dict(opening_w=u.w, opening_d=u.h, opening_corner_r=u.r, edge_r=Z(1.0, "F836 to F843", 0.15)),
    look=dict(type="performance_pad", style="rubber_flat", photo_color="#0078ff", light="blue"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[26.96, 26.96, 0.3], r=1.5, at=[0, 0, -1.4], colour="#1a24b8", glow=0.4),
            dict(
                inset=[[0, -1.2], [0, 1.0], [0.13, 1.5], [0.5, 1.87], [1.0, 2.0]],
                w=25.65,
                d=25.65,
                r=1.43,
                colour="#1f55e6",
                glow=0.55,
            ),
            dict(cyl=[18, 0.03], at=[0, 0, 1.99], colour="#0f86ff", glow=0.7),
            dict(cyl=[11, 0.03], at=[0, 0, 2.01], colour="#00cfff", glow=0.8),
        ],
        c="drw",
        src="M12+M10",
        tol=0.2,
    ),
    material="milky silicone rubber",
    colour="#1f55e6",
    finish="satin",
    light=dict(colour="#0a8bff", where="the whole pad; bright in the middle, deep blue at the edge"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "force sensor pad, hardly moves", 0.4)),
    maker_part="604-S1-608",
    detail=["No letters on the pads.", "Milky white when unlit."],
    mount="one rubber sheet of 8 pads over force sensors, from below",
    refs=[("M12", "plan F2035, F2037"), ("CPAD", "pads close up"), ("TOP", "pads from above"), ("RPADS", "pads on a real unit")],
    build=["Square block with a round top edge.", "Milky and lit from below: bright spot in the middle."],
    unknown=["steps of the light"],
)

# ---- jog wheel -----------------------------------------------------------------------------------------------------------
P.part(
    "jog_ring",
    "Chrome ring round the jog",
    "ring",
    dict(
        dia=T["F402"].dia,
        h=photo(
            1.04,
            "WANG+WHIGH+WSIDE",
            "inner edge of the ring on both decks of three solved pictures; the edge of the opening comes out at 0.02 the same way",
            0.2,
        ),
        top_dia=T["F2"].dia,
    ),
    dims=dict(
        opening_dia=T["F403"].dia,
        outer_edge_h=photo(0.51, "WANG+WHIGH+WSIDE", "outer edge of the ring, the same fit", 0.2),
        inner_dia=T["F404"].dia,
    ),
    look=dict(type="bezel", style="chrome"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [75.47, -1.5],
                    [78.30, -1.5],
                    [78.30, 0.35],
                    [78.12, 0.52],
                    [76.55, 1.0],
                    [76.2, 1.04],
                    [75.9, 0.9],
                    [75.47, 0.2],
                    [75.47, -1.5],
                ],
                colour="#c3c5c8",
                metal=True,
            )
        ],
        c="photo",
        src="M12+WANG+WHIGH+WSIDE",
        tol=0.25,
    ),
    material="chromed plastic (est)",
    colour="#c3c5c8",
    finish="mirror gloss: looks black with thin bright lines in a dark studio, bright silver in daylight",
    maker_part="100-S1-3001",
    detail=[
        "Low: it stands only about 1 mm above the sheet and slopes down to the outside.",
        "A dark gap of 0.4 mm lies between it and the edge of the sheet, another one between it and the wheel.",
    ],
    refs=[
        ("M12", "plan F2, F402 to F404"),
        ("RFX", "ring on a real unit"),
        ("CJOG", "ring close up"),
        ("ANG2", "ring at an angle"),
        ("RJOG", "ring on a real unit in white light"),
        ("IN2", "ring on the frame, sheet taken off"),
    ],
    build=["Turned ring with a flat slope outward and a rounded inner edge.", "Mirror surface: it shows the wheel and the pads."],
    unknown=["tone of the chrome"],
)
SCOOP = []
for i in range(23):
    g, a = math.radians(24.78), math.radians(6.0 + 360 / 23 * i)
    r1, z1 = 75.62, 16.49
    L = 20.0
    r0, z0 = r1 + L * math.sin(g), z1 - L * math.cos(g)
    SCOOP.append(
        dict(
            cut=True,
            cyl=[20, L],
            at=[round(r0 * math.sin(a), 3), round(-r0 * math.cos(a), 3), round(z0, 3)],
            axis=[round(-math.sin(g) * math.sin(a), 5), round(math.sin(g) * math.cos(a), 5), round(math.cos(g), 5)],
        )
    )
P.part(
    "jog_rim",
    "Jog wheel with 23 finger scoops",
    "jog",
    dict(
        dia=drw(148.2, "M10", "widest line of the wheel at 3.05 mm height", 0.3),
        h=Z(15.0, "top of the wheel", 0.1),
        top_dia=T["F1313"].dia,
    ),
    dims=dict(
        slope_top_dia=T["F1314"].dia,
        slope_top_h=Z(14.5, "end of the straight slope", 0.1),
        scoop_count=photo(23, "WFRONT+WREAR", "counted: pitch 15.65 degrees", 0),
        scoop_w_bottom=photo(14.2, "WREAR", "at 3.2 mm height", 0.5),
        scoop_w_top=photo(9.5, "WREAR", "at 12.8 mm height", 0.5),
        scoop_top_h=photo(12.8, "WREAR", "upper end", 0.3),
        scoop_r=est(10, "cylinder that gives both widths", 2),
        scoop_axis_lean_deg=est(24.8, "from both widths", 4),
        first_scoop_deg=photo(6.0, "WREAR", "clockwise from the rear, left wheel; 5.5 on the right one", 0.7),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_full scalloped metal",
        top_finish="metal",
        top_color="#c4c4c4",
        rim_color="#85868a",
        hub_color="#050505",
        scallops=23,
        scallop_len_mm=14.2,
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, -1.0],
                    [74.1, -1.0],
                    [74.1, 3.05],
                    [66.61, 14.5],
                    [66.3, 14.85],
                    [65.62, 15.0],
                    [63.7, 15.0],
                    [63.7, 14.6],
                    [0, 14.6],
                ]
            )
        ]
        + SCOOP,
        c="drw",
        src="M10+M12+WREAR",
        tol=0.3,
    ),
    material="plastic with silver-grey metallic lacquer (est)",
    colour="#85868a",
    finish="fine metallic lacquer",
    light=None,
    detail=[
        "23 scoops cut as leaning cylinders: open at the lower edge, a small flat ledge at the upper end.",
        "A 1.9 mm ring of the wheel shows round the top plate.",
        "It turns without end; the top plate feels a touch.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    maker_part="704-S1-1383",
    refs=[
        ("M12", "circles F1313, F1314"),
        ("M10", "side outline"),
        ("ANG2", "scoops at an angle"),
        ("RDECK", "wheel on a real unit"),
        ("CJOG", "wheel close up"),
    ],
    build=["Turn the outline.", "Cut 23 leaning cylinders with flat ends.", "Round the scoop edges by about 0.4 mm."],
    unknown=["radius at the scoop edges"],
)
P.part(
    "jog_plate",
    "Jog wheel, spun top plate",
    "jog",
    dict(dia=drw(126.56, "M12", "F1312", 0.15), h=est(0.4, "thin plate let into the wheel", 0.3)),
    dims=dict(gap_outer_dia=photo(127.4, "TOP", "dark line round the plate", 0.3), window_dia=T["F405"].dia),
    look=dict(type="jog_plate"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[30.0, 0], [63.28, 0], [63.28, 0.3], [63.1, 0.4], [30.0, 0.4], [30.0, 0]], colour="#cfcfd0", metal=True)
        ],
        c="drw",
        src="M12",
        tol=0.2,
    ),
    material="spun aluminium (est)",
    colour="#cfcfd0",
    finish="circular hairlines, bright fan",
    detail=["A thin dark line runs round it."],
    refs=[("M12", "F1312, F405"), ("TOP", "plate from above"), ("CJOG", "plate close up")],
    build=["Flat ring, 60 mm window in the middle.", "Circular brushed finish: anisotropic, bright fan."],
    unknown=["thickness", "kind of metal"],
)
BARS = []
for i in range(36):
    t = 10 * i
    at = lambda r, off, z=0.32: [
        round(r * math.sin(math.radians(t)) + off * math.cos(math.radians(t)), 3),
        round(-r * math.cos(math.radians(t)) + off * math.sin(math.radians(t)), 3),
        z,
    ]
    BARS.append(
        dict(
            xy=[[-0.96, -1.72], [0.96, -1.72], [0.76, 1.72], [-0.76, 1.72]],
            h=0.03,
            at=at(17.59, 0),
            turn=t,
            colour="#ffffff",
            glow=1.0,
        )
    )
    BARS += [dict(box=[0.85, 1.42, 0.03], at=at(20.41, s * 0.54), turn=t, colour="#ffffff", glow=1.0) for s in (-1, 1)] + [
        dict(box=[0.93, 1.61, 0.03], at=at(22.31, s * 0.6), turn=t, colour="#ffffff", glow=1.0) for s in (-1, 1)
    ]
P.part(
    "jog_display",
    "Jog display: round window with 36 light bars",
    "display",
    dict(dia=T["F405"].dia, h=est(0.35, "window level with the top plate", 0.2)),
    dims=dict(
        bar_count=drw(36, "M12", "shapes counted, one every 10 degrees", 0),
        inner_bar_r0=drw(15.87, "M12", "inner bars", 0.1),
        inner_bar_r1=drw(19.31, "M12", "inner bars", 0.1),
        middle_pair_r0=drw(19.70, "M12", "middle pairs", 0.1),
        middle_pair_r1=drw(21.12, "M12", "middle pairs", 0.1),
        outer_pair_r0=drw(21.51, "M12", "outer pairs", 0.1),
        outer_pair_r1=drw(23.12, "M12", "outer pairs", 0.1),
        ring_line_dia=T["F1806"].dia,
        inner_ring_r0=drw(9.0, "M12", "12 printed arcs", 0.1),
        inner_ring_r1=drw(10.5, "M12", "12 printed arcs", 0.1),
        outer_ring_r0=drw(12.5, "M12", "12 printed arcs", 0.1),
        outer_ring_r1=drw(13.5, "M12", "12 printed arcs", 0.1),
    ),
    look=dict(type="display", style="jog_display", light="#ffffff"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [30.0, 0], [30.0, 0.3], [29.6, 0.35], [27.0, 0.35], [26.8, 0.28], [0, 0.28]], colour="#0a0a0b")]
        + BARS,
        c="drw",
        src="M12",
        tol=0.15,
    ),
    material="clear plastic over a printed mask",
    colour="#0a0a0b",
    finish="gloss",
    light=dict(colour="#ffffff", where="36 bars, each split into one inner cell and two pairs"),
    detail=[
        "Black gloss window with a thin printed ring at 53.9 mm.",
        "36 white bars: one long cell inside, two short pairs outside.",
        "Two printed rings of 12 arcs in the middle, gaps at 0, 90, 180 and 270 degrees.",
    ],
    refs=[("M12", "window and bars"), ("TOP", "window from above"), ("CJOG", "window close up")],
    build=["Black disc under a clear window.", "36 lit bars in the given radii.", "Printed rings in the middle."],
    unknown=["how bright the unlit cells are"],
)

# ---- slider caps ---------------------------------------------------------------------------------------------------------
q, u, v = T["F2461"], T["F2462"], T["F2468"]
SHUTC = lambda ax, w, d: dict(box=[w, d, 0.3], r=0.4, at=[0, 0, -0.6], colour="#050506")
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=q.w, d=q.h, h=Z(12.02, "top of the ridge", 0.15), color="#363638", finish="satin", line=True, line_color="#f2f2f2"
        )
    ),
    dims=dict(
        line_w=v.w,
        line_d=v.h,
        line_h=Z(9.05, "line on the ridge", 0.3),
        foot_corner_r=drw(4.7, "M12", "F2461", 0.2),
        ridge_d=u.h,
        foot_h=Z(2.7, "lip at 2.7 to 3.25", 0.2),
        stem_w=drw(3.0, "M12", "slot F2459", 0.1),
    ),
    look=dict(type="pitch_fader", style="wide ridge", cap_color="#363638"),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 1.2], [0, 2.7], [0.5, 3.2]], w=18.0, d=20.21, r=4.7, colour="#2b2b2d"),
            dict(
                pts=[
                    [-9.4, 2.9],
                    [-7.2, 4.0],
                    [-5.2, 6.0],
                    [-4.0, 8.6],
                    [-3.38, 11.4],
                    [-2.6, 12.02],
                    [2.6, 12.02],
                    [3.38, 11.4],
                    [4.0, 8.6],
                    [5.2, 6.0],
                    [7.2, 4.0],
                    [9.4, 2.9],
                ],
                d=17.4,
                at=[0, 0, 0],
                turn=90,
                colour="#363638",
                round=0.4,
            ),
            dict(box=[13.77, 1.02, 0.06], at=[-0.1, -0.3, 11.99], colour="#f2f2f2"),
            dict(box=[2.6, 8, 3], at=[0, 0, -1.6], colour="#0b0b0c"),
        ],
        c="drw",
        src="M12+M10",
        tol=0.4,
    ),
    material="plastic, painted (est)",
    colour="#363638",
    finish="satin dark grey",
    motion=dict(kind="slide", axis="y", travel_mm=drw(100, "M12", "first to last line", 0.3)),
    maker_part="100-S1-3005",
    detail=[
        "Oval foot with a thin lip, a ridge across it for the finger.",
        "White line on the ridge.",
        "Silver on the white DDJ-SX-W.",
    ],
    refs=[("M12", "plan F2461 to F2468"), ("M10", "width and height"), ("CTEMPO", "cap close up"), ("ANG", "cap at an angle")],
    build=["Rounded foot, 1.2 mm above the sheet.", "Ridge with hollow slopes front and rear.", "White line across the ridge."],
    unknown=["exact curve of the slopes"],
)
q = X["F636"]
cap = lambda: [
    dict(
        pts=[[-9.98, 1.25], [-9.98, 1.5], [-9.53, 15.5], [-8.9, 16.19], [8.9, 16.19], [9.53, 15.5], [9.98, 1.5], [9.98, 1.25]],
        d=9.6,
        at=[0, 0, 0],
        colour="#262628",
        within=[
            dict(
                pts=[
                    [-4.47, 1.25],
                    [-4.46, 1.5],
                    [-4.0, 5.5],
                    [-3.47, 10.0],
                    [-2.83, 15.5],
                    [-2.2, 16.19],
                    [2.2, 16.19],
                    [2.83, 15.5],
                    [3.47, 10.0],
                    [4.0, 5.5],
                    [4.46, 1.5],
                    [4.47, 1.25],
                ],
                d=22,
                at=[0, 0, 0],
                turn=90,
            )
        ],
        round=0.45,
    ),
    dict(box=[19.1, 1.0, 0.06], at=[0, 0, 16.16], colour="#f4f4f4"),
    dict(pts=[[9.45, 15.6], [9.62, 15.6], [10.06, 2.0], [9.9, 2.0]], d=1.0, at=[0, 0, 0], colour="#f4f4f4"),
    dict(pts=[[-9.45, 15.6], [-9.62, 15.6], [-10.06, 2.0], [-9.9, 2.0]], d=1.0, at=[0, 0, 0], colour="#f4f4f4"),
    dict(box=[3.2, 1.4, 4], at=[0, 0, -2.6], colour="#9a9b9d", metal=True),
]
P.part(
    "fader_cap",
    "Channel, sampler and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=q.w, d=q.h, h=Z(16.19, "top of the cap", 0.1), color="#262628", finish="satin", line=True, line_color="#f4f4f4"
        )
    ),
    dims=dict(
        top_w=Z(19.06, "at 15.5 mm height", 0.15),
        top_d=Z(5.66, "at 15.5 mm height", 0.15),
        lower_edge_h=Z(1.25, "gap under the cap", 0.1),
        line_w=drw(1.0, "M14", "white line", 0.1),
        edge_r=drw(0.6, "M10", "top corners", 0.1),
        stem_w=est(3.2, "metal stem seen under the cap", 0.5),
    ),
    look=dict(type="channel_fader", style="tall", cap_color="#262628"),
    profile=dict(kind="solids", solids=cap(), c="drw", src="M10+M14", tol=0.2),
    material="plastic with a rubbery coat (est)",
    colour="#262628",
    finish="satin black",
    motion=dict(kind="slide", axis="y", travel_mm=drw(45, "M14", "first to last line", 0.3)),
    maker_part="100-22-2824",
    detail=[
        "High, slim cap; both long sides lean in and are slightly hollow.",
        "The white line runs over the top and down both narrow ends.",
        "The crossfader has the same cap, turned by 90 degrees.",
    ],
    refs=[("M14", "plan F636, F568"), ("M10", "front outline"), ("ANG2", "caps at an angle"), ("WFRONT", "caps from the front")],
    build=[
        "Shared body of the front and the side outline.",
        "Edges rounded 0.45 mm.",
        "White line 1.0 mm wide over the top and down both ends.",
    ],
    unknown=["hollow of the long sides"],
)

# ---- windows and lights --------------------------------------------------------------------------------------------------
for id, name, q, n in (
    ("meter_lens", "Channel level window", X["F223"], 10),
    ("meter_lens_short", "Master level window", X["F225"], 5),
):
    P.part(
        id,
        name,
        "lens",
        dict(w=q.w, d=q.h, h=est(0.1, "level with the sheet", 0.2), corner_r=q.r),
        dims=dict(
            led_count=photo(n, "TOP", "lights counted", 0),
            led_pitch=photo(7.0, "TOP", "middle to middle", 0.05),
            led_w=photo(1.55, "TOP", "width of a light", 0.1),
            led_d=photo(4.9, "TOP", "length of a light with its dark rear edge", 0.1),
            leds_below_window_top=est(
                0.02, "drawn at the surface so that they show; the dark rear edge says they lie about 1 mm deep", 1
            ),
        ),
        look=dict(type="led_meter", style="segments", photo_window_color="#0b0b0c"),
        material="smoked clear plastic",
        colour="#0b0b0c",
        finish="gloss",
        maker_part="100-S1-2997",
        refs=[
            ("M14", "plan F223 to F241"),
            ("TOP", "lights from above"),
            ("RMIX", "meters on a real unit"),
            page("lm-lens", "100-S1-2997", "level meter window"),
        ],
        build=["Rounded window let into the sheet, level with it.", "Lights behind it, 7.0 mm apart."],
        unknown=["true depth of the lights"],
    )
q = T["F2400"]
P.part(
    "takeover_led",
    "Takeover light, small triangle",
    "led",
    dict(w=q.w, d=q.h, h=est(0.1, "level with the sheet", 0.15)),
    dims=dict(opening_w=q.w, opening_d=q.h),
    look=dict(type="led", style="triangle", light="red"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=[[-1.26, 1.8], [1.26, 1.8], [0.12, -1.82], [-0.12, -1.82]], h=1.0, at=[0, 0, -0.95], colour=RED, glow=1.0)
        ],
        c="drw",
        src="M12",
        tol=0.1,
    ),
    material="clear plastic",
    colour=RED,
    finish="satin",
    light=dict(colour=RED, where="the whole triangle"),
    maker_part="100-S1-2998",
    detail=["The rear one points to the rear, the front one to the player."],
    refs=[
        ("M12", "F2399, F2400"),
        ("CTEMPO", "light beside the slider"),
        page("tempo-lens", "100-S1-2998", "window of the takeover lights"),
    ],
    build=["Triangle level with the sheet, lit red."],
    unknown=[],
)
P.part(
    "loop_saddle",
    "Black bridge between two loop keys",
    "other",
    dict(w=photo(4.4, "TOP", "x 204.6 to 208.9", 0.3), d=T["F2064"].h, h=est(0.1, "sunk in the middle, level at the ends", 0.3)),
    dims=dict(
        opening_w=T["F2064"].w,
        opening_d=T["F2064"].h,
        opening_corner_r=T["F2064"].r,
        sunk=est(0.8, "dark hollow between the keys", 0.5),
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[-3.55, -1.6], [-3.55, 0], [-2.6, 0], [-1.9, -0.75], [1.9, -0.75], [2.6, 0], [3.55, 0], [3.55, -1.6]],
                d=4.4,
                at=[0, 0, 0],
                turn=90,
                colour="#121213",
            )
        ],
        c="est",
        src="TOP",
        tol=0.4,
    ),
    material="black plastic (est ABS)",
    colour="#121213",
    finish="high gloss: its rear slope catches the light as a bright bar",
    detail=["It lies lower than the keys; its rear and front edge run up to the sheet."],
    refs=[
        ("TOP", "three bridges from above"),
        ("ANG", "bridge at an angle"),
        ("RLOOP", "bridges on a real unit, close up"),
        ("M12", "common opening F2064"),
    ],
    build=["Bridge in the common opening of two keys, hollow in the middle."],
    unknown=["depth of the hollow"],
)

# ---- switches ------------------------------------------------------------------------------------------------------------
fr, inn, win, kn, ln = X["F235"], X["F236"], X["F230"], X["F233"], X["F234"]
P.part(
    "assign_switch",
    "Crossfader assign switch, three places",
    "switch",
    dict(w=fr.w, d=fr.h, h=est(0.6, "lip of the frame above the sheet", 0.4), corner_r=fr.r),
    dims=dict(
        opening_w=fr.w,
        opening_d=fr.h,
        opening_corner_r=fr.r,
        inner_w=inn.w,
        inner_d=inn.h,
        window_w=win.w,
        window_d=win.h,
        knob_w=kn.w,
        knob_d=kn.h,
        line_w=ln.w,
        line_d=ln.h,
        throw=drw(2.0, "M14", "three dots 2.0 mm apart under the switch", 0.2),
    ),
    look=dict(type="switch", style="slide_horizontal", positions=3),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(17.9, 13.5, 3.26), h=1.6, holes=[rr(16.3, 11.9, 2.9)], at=[0, 0, -1.0]),
            dict(xy=rr(16.6, 12.2, 3.0), h=0.6, holes=[rr(10.4, 7.4, 0.5)], at=[0, 0, -1.0], colour="#1a1a1b"),
            dict(box=[10.6, 7.6, 0.3], at=[0, 0, -3.4], colour="#040405"),
            dict(box=[5.67, 6.75, 3.0], r=0.3, bevel=0.3, at=[0, 0, -3.1], colour="#19191b"),
            dict(box=[1.07, 4.74, 0.06], at=[0, 0, -0.12], colour="#f2f2f2"),
        ],
        c="drw",
        src="M14",
        tol=0.3,
    ),
    material="black plastic (est ABS)",
    colour="#111112",
    finish="satin frame, gloss lip",
    motion=dict(kind="slide", axis="x", positions=["A", "THRU", "B"]),
    maker_part="100-S1-3003",
    detail=["Round-cornered frame with a raised lip, sunk field, window with the slide.", "White line on the slide."],
    refs=[
        ("M14", "plan F230 to F236"),
        ("ANG2", "switches at an angle"),
        ("TOP", "switches from above"),
        page("button-cf", "100-S1-3003", "crossfader assign switch"),
    ],
    build=["Frame with a raised lip.", "Sunk field with a window.", "Slide with a white line."],
    unknown=["heights inside the frame"],
)
KN = lambda: photo(4.0, "WFRONT", "slide", 0.2)
P.part(
    "input_switch",
    "INPUT SELECT switch (front wall)",
    "switch",
    dict(
        w=AF(18.0, "frame"),
        d=AF(13.6, "frame, up the wall"),
        hgt=AF(13.6, "frame"),
        protrude=est(0.3, "lip of the frame", 0.3),
        corner_r=AF(3.0, "frame corner", 0.3),
    ),
    dims=dict(
        inner_w=AF(16.7, "inner edge"),
        inner_h=AF(12.2, "inner edge"),
        window_w=AF(10.4, "window"),
        window_h=AF(7.4, "window"),
        knob_w=KN(),
        knob_h=AF(6.7, "slide"),
        line_w=AF(0.75, "white line", 0.15),
        line_h=AF(4.7, "white line", 0.2),
    ),
    look=dict(type="switch", style="slide_horizontal", positions=3),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(18.0, 13.6, 3.0), h=1.4, holes=[rr(16.5, 12.0, 2.7)], at=[0, 0, -1.1]),
            dict(xy=rr(16.7, 12.2, 2.8), h=0.5, holes=[rr(10.4, 7.4, 0.5)], at=[0, 0, -1.1], colour="#19191a"),
            dict(box=[10.6, 7.6, 0.3], at=[0, 0, -3.4], colour="#040405"),
            dict(box=[4.0, 6.7, 2.9], r=0.2, bevel=0.25, at=[-3.0, 0, -3.1], colour="#1a1a1c"),
            dict(box=[0.75, 4.7, 0.06], at=[-3.0, 0, -0.22], colour="#f2f2f2"),
        ],
        c="photo",
        src="WFRONT",
        tol=0.4,
    ),
    material="black plastic (est ABS)",
    colour="#111112",
    finish="satin",
    motion=dict(kind="slide", axis="x", positions=["PC", "MIC or PHONO", "CD or LINE"]),
    maker_part="100-S1-3004",
    detail=[
        "The same shape as the crossfader assign switch, with a narrower slide.",
        "Drawn with the slide at PC, as on the pictures.",
    ],
    refs=[("M10", "four switches"), ("WFRONT", "switches straight on"), ("ANG2", "switches at an angle")],
    build=["Frame with a raised lip, window, slide with a white line."],
    unknown=["heights inside the frame"],
)

# ---- front wall ----------------------------------------------------------------------------------------------------------
# wall pieces: x to the right as seen by someone who looks at that wall, y down, z out of the wall, 0 at the outermost face of the case
WP = -float(SINK)  # face of the printed panel
P.part(
    "front_well",
    "Well of the LEVEL and CROSS F. CURVE knobs",
    "bezel",
    dict(dia=AF(23.0, "outer edge of the ring", 0.2), h=est(0.3, "thin lip", 0.3)),
    dims=dict(
        lip_inner_dia=AF(20.6, "inner edge of the lip", 0.3),
        hole_dia=AF(18.1, "inner hole", 0.3),
        depth=est(19, "the pushed-in knob stands in it up to its top", 3),
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [9.05, -18],
                    [11.5, -18],
                    [11.5, WP],
                    [11.3, WP + 0.3],
                    [10.5, WP + 0.3],
                    [10.3, WP],
                    [9.05, -3.2],
                    [9.05, -18],
                ]
            ),
            dict(cyl=[18.6, 0.4], at=[0, 0, -18.4], colour="#050506"),
        ],
        c="photo",
        src="WFRONT",
        tol=0.5,
    ),
    material="black plastic (est ABS); light grey on the white unit",
    colour="#121213",
    finish="satin",
    maker_part="100-S1-3002",
    refs=[
        ("WFRONT", "both wells straight on"),
        ("ANG2", "CROSS F. CURVE well at an angle"),
        ("M10", "rings in the drawing"),
        page("vr-cover", "100-S1-3002", "ring round the front knobs"),
    ],
    build=["Ring with a thin lip, slope down to a deep round hole."],
    unknown=["depth", "angle of the slope"],
)
P.part(
    "trimmer",
    "TOUCH SENSOR LEVEL knob",
    "knob",
    dict(dia=AF(6.2, "knurled head", 0.2), protrude=photo(5.0, "ANG2", "first look at an angle", 1.5)),
    dims=dict(hole_dia=AF(7.35, "dark hole", 0.15), knurl_count=est(18, "counted on half of the head", 2)),
    look=dict(type="knob", style="fluted", ribs=18, body_color="#0f0f10", cap_color="#2b2b2d"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -2], [2.95, -2], [2.95, 4.6], [2.6, 5.0], [0, 5.0]]),
            dict(cyl=[7.3, 0.3], at=[0, 0, WP - 0.25], colour="#040405"),
        ]
        + [
            dict(
                cyl=[0.65, 6.4],
                at=[round(2.9 * math.sin(math.radians(20 * i)), 3), round(-2.9 * math.cos(math.radians(20 * i)), 3), -2],
            )
            for i in range(18)
        ]
        + [dict(box=[0.8, 2.4, 0.2], at=[0, -1.75, 4.95], colour="#050506")],
        c="photo",
        src="WFRONT+ANG2",
        tol=0.6,
    ),
    material="black plastic",
    colour="#0f0f10",
    finish="satin, knurled",
    motion=dict(kind="rotate", axis="y", range_deg=photo(300, "WFRONT", "MIN and MAX marks at about 210 and 150 degrees", 10)),
    detail=["Knurled side, a short dark notch as pointer."],
    refs=[("WFRONT", "both knobs straight on"), ("ANG2", "knobs at an angle"), ("M10", "places")],
    build=["Knurled cylinder in a round hole.", "Notch from the edge to a third of the radius."],
    unknown=["exact number of ribs"],
)
P.part(
    "jack_635",
    "6.35 mm socket (PHONES, MIC2, BOOTH OUT)",
    "socket",
    dict(dia=drw(10.4, "M9", "plan view, foot of the bush", 0.15), protrude=drw(0.48, "M9", "plan view: 9.0 mm wide end", 0.15)),
    dims=dict(
        recess_dia=AW(11.4, "dark ring", 0.2),
        end_dia=drw(9.0, "M9", "plan view", 0.15),
        chamfer_dia=AW(7.5, "inner edge of the bright ring", 0.2),
        hole_dia=AW(6.4, "hole", 0.2),
    ),
    look=dict(type="socket", style="jack_6_35"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[11.4, 0.3], at=[0, 0, WP - 0.28], colour="#060607"),
            dict(
                rz=[[3.2, -8], [5.2, -8], [5.2, -0.3], [4.5, 0.48], [3.75, 0.48], [3.2, -0.1], [3.2, -8]],
                colour="#c4c6c8",
                metal=True,
            ),
            dict(cyl=[6.5, 0.4], at=[0, 0, -8.2], colour="#030303"),
        ],
        c="drw",
        src="M9+WREAR",
        tol=0.3,
    ),
    material="nickel plated bush",
    colour="#c4c6c8",
    finish="bright nickel",
    standard="6.35 mm jack",
    refs=[("M9", "plan and rear drawing"), ("REAR", "three sockets straight on"), ("RREAR", "sockets on a real unit")],
    build=["Turned bush with a chamfered mouth.", "Dark ring where it passes the panel."],
    unknown=["thread and nut inside"],
)
P.part(
    "jack_35",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=AF(8.3, "ring", 0.3), recess=est(0.8, "sits in a sunk black ring", 0.6)),
    dims=dict(
        recess_dia=AF(11.9, "outer ring", 0.2), ring_inner_dia=AF(6.7, "black plastic ring", 0.3), hole_dia=AF(3.6, "hole", 0.2)
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.15, -3], [5.95, -3], [5.95, WP], [5.6, WP + 0.15], [4.4, WP - 0.6], [4.15, -3]], colour="#19191a"),
            dict(rz=[[1.8, -6], [4.15, -6], [4.15, -1.5], [3.35, -1.2], [2.7, -1.2], [1.8, -2.0], [1.8, -6]], colour="#0c0c0d"),
            dict(cyl=[3.8, 0.3], at=[0, 0, -6], colour="#030303"),
        ],
        c="photo",
        src="WFRONT",
        tol=0.4,
    ),
    material="black plastic",
    colour="#0c0c0d",
    finish="satin",
    standard="3.5 mm jack",
    refs=[("WFRONT", "socket straight on"), ("M10", "place"), ("ANG", "both headphone sockets at an angle")],
    build=["Black ring let into the panel, black socket in it."],
    unknown=["depth"],
)


# ---- rear wall -----------------------------------------------------------------------------------------------------------
def rca(id, name, ring, same=None):
    P.part(
        id,
        name,
        "socket",
        dict(dia=drw(8.3, "M9", "plan view, barrel", 0.15), protrude=drw(2.2, "M9", "plan view", 0.15)),
        dims=dict(
            recess_dia=AW(15.0, "round recess, joined for each pair", 0.2),
            flange_dia=AW(10.6, "bright foot of the barrel", 0.3),
            ring_dia=AW(6.0, "coloured ring", 0.2),
            hole_dia=AW(3.6, "hole", 0.2),
            step_out=drw(1.2, "M9", "plan view, first step", 0.2),
        ),
        look=dict(type="socket", style="rca_red" if same else "rca_white", ring_color=ring),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[14.9, 0.3], at=[0, 0, WP - 1.5], colour="#050506"),
                dict(cyl=[12.6, 1.2], at=[0, 0, WP - 1.4], colour="#4c4d50"),
                dict(
                    rz=[[4.15, WP - 0.4], [5.3, WP - 0.4], [5.3, 1.0], [5.1, 1.2], [4.15, 1.2], [4.15, WP - 0.4]],
                    colour="#b9bbbd",
                    metal=True,
                ),
                dict(
                    rz=[[3.0, -2], [4.15, -2], [4.15, 2.0], [3.95, 2.2], [3.2, 2.2], [3.0, 2.0], [3.0, -2]],
                    colour="#d6d7d9",
                    metal=True,
                ),
                dict(rz=[[1.8, -4], [3.0, -4], [3.0, 1.5], [1.8, 1.5], [1.8, -4]], colour=ring),
                dict(cyl=[3.7, 0.3], at=[0, 0, -4], colour="#030303"),
            ],
            c="drw",
            src="M9+REAR",
            tol=0.3,
        ),
        material="nickel plated barrel, plastic insert",
        colour="#d6d7d9",
        finish="bright nickel",
        standard="RCA socket (8.3 mm barrel)",
        detail=["Red is right, white is left."],
        refs=[
            ("M9", "plan and rear drawing"),
            ("REAR", "sockets straight on"),
            ("SREAR", "rear view"),
            ("RREAR", "sockets on a real unit"),
        ],
        build=["Barrel with a foot, coloured insert, round hole.", "Two sockets share one recess with a neck between them."],
        unknown=["depth of the recess"],
        same_as=same,
    )


rca("rca", "RCA socket, left (white)", "#eceae4")
rca("rca_red", "RCA socket, right (red)", "#e0201c", "rca")
P.part(
    "rca_well",
    "Recess of a pair of RCA sockets",
    "other",
    dict(
        w=AW(29.0, "two rings 15.0 wide, 14.0 apart", 0.3),
        hgt=AW(15.0, "ring", 0.2),
        recess=est(1.5, "dark ring round the sockets", 0.8),
    ),
    dims=dict(
        ring_dia=AW(15.0, "ring", 0.2), pitch=drw(14.0, "M9", "middle to middle", 0.05), neck_h=AW(7.2, "z 15.6 to 23.0", 0.4)
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[15.0, 0.1], at=[s * 7.0, 0, WP - 0.06], colour="#0a0a0b") for s in (-1, 1)]
        + [dict(box=[9, 7.2, 0.1], at=[0, 0, WP - 0.06], colour="#3a3b3d")],
        c="photo",
        src="REAR+WREAR",
        tol=0.4,
    ),
    material="dark plastic (est)",
    colour="#0a0a0b",
    finish="satin",
    refs=[("REAR", "four pairs straight on"), ("WREAR", "four pairs on the white unit"), ("M9", "places")],
    build=["Two round recesses with a straight neck between them."],
    unknown=["depth"],
)
P.part(
    "gnd_post",
    "SIGNAL GND terminal",
    "terminal",
    dict(dia=drw(10.15, "M9", "plan view, knurled head", 0.15), protrude=drw(4.65, "M9", "plan view, 4.5 to 4.8", 0.2)),
    dims=dict(ring_dia=AW(11.0, "dark ring", 0.2), head_from=drw(1.1, "M9", "plan view: the head starts 1.1 mm out", 0.15)),
    look=dict(type="terminal", style="ground"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.0, 3], at=[0, 0, -1.5], colour="#8c8e90", metal=True),
            dict(rz=[[0, 1.1], [4.8, 1.1], [5.07, 1.4], [5.07, 3.9], [4.5, 4.5], [0, 4.65]], colour="#b4b6b8", metal=True),
        ],
        c="drw",
        src="M9",
        tol=0.3,
    ),
    material="nickel plated steel",
    colour="#b4b6b8",
    finish="bright, fine knurl on the edge",
    maker_part="200-S1-665",
    refs=[("M9", "plan and rear drawing"), ("REAR", "terminal straight on"), ("SREAR", "terminal in the rear view")],
    build=["Turned round nut with a fine knurl, on a screw."],
    unknown=["number of the knurls"],
)
P.part(
    "combo",
    "MIC1 combo socket, XLR and 6.35 mm",
    "socket",
    dict(dia=drw(22.75, "M9", "plan view", 0.2), protrude=drw(1.2, "M9", "plan view, 1.35 at most", 0.15)),
    dims=dict(
        ring_dia=AW(24.0, "outer edge", 0.2),
        inner_dia=AW(20.4, "inside of the ring", 0.3),
        disc_dia=AW(15.3, "round insert", 0.2),
        hole_dia=AW(6.5, "middle hole", 0.3),
        pin_hole_dia=AW(3.0, "three small holes", 0.3),
    ),
    look=dict(type="socket", style="combo"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[10.2, -4], [12.0, -4], [12.0, WP], [11.37, WP + 0.1], [11.2, 1.1], [10.7, 1.2], [10.2, 0.6], [10.2, -4]],
                colour="#2f3032",
            ),
            dict(cyl=[20.6, 0.3], at=[0, 0, -4.0], colour="#050506"),
            dict(
                xy=circ(15.3),
                holes=[circ(6.5, 0, 0)] + [circ(3.0, x, y) for x, y in ((-4.3, -0.3), (4.2, -0.3), (-0.1, 3.9))],
                h=3.0,
                at=[0, 0, -3.5],
                colour="#38393b",
            ),
            dict(box=[10.2, 2.6, 0.8], at=[0, -9.0, -2.0], colour="#101011"),
        ],
        c="drw",
        src="M9+REAR",
        tol=0.5,
    ),
    material="black plastic",
    colour="#2f3032",
    finish="satin",
    standard="XLR / 6.35 mm combo socket",
    refs=[("M9", "plan and rear drawing"), ("REAR", "socket straight on"), ("WREAR", "socket on the white unit")],
    build=["Ring, round insert with one large and three small holes.", "Release lever over the insert."],
    unknown=["depth of the insert"],
)
P.part(
    "xlr_out",
    "MASTER OUT1 XLR socket, male",
    "socket",
    dict(dia=AW(19.4, "outer edge", 0.2), protrude=est(0.1, "level with the panel", 0.3)),
    dims=dict(
        inner_dia=AW(15.3, "inside of the shell", 0.2),
        pin_dia=AW(2.4, "three pins", 0.3),
        pin_circle_r=AW(4.0, "middle to each pin", 0.2),
        lock_w=AW(4.4, "opening beside the shell", 0.2),
        lock_h=AW(7.9, "opening beside the shell", 0.2),
        depth=est(12, "usual XLR plug length", 3),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[7.65, -12], [9.7, -12], [9.7, WP + 0.1], [8.2, WP + 0.1], [7.65, WP - 0.3], [7.65, -12]], colour="#2a2b2d"),
            dict(cyl=[15.5, 0.3], at=[0, 0, -12], colour="#060607"),
            dict(box=[5.6, 7.9, 0.5], at=[11.2, 0, WP - 0.5], colour="#101011"),
            dict(cyl=[5.4, 0.2], at=[12.6, 0, WP - 0.1], colour="#1c1c1d"),
        ]
        + [
            dict(cyl=[2.4, 9.5], at=[x, y, -12], bevel=0.8, colour="#d9dadc", metal=True)
            for x, y in ((0, -4.0), (-4.0, 0), (0, 4.0))
        ],
        c="photo",
        src="REAR+WREAR",
        tol=0.5,
    ),
    material="black plastic shell, silver pins",
    colour="#2a2b2d",
    finish="satin",
    standard="XLR 3 pole male",
    detail=[
        "Pin 1 at the top, pin 3 at the side, pin 2 below.",
        "Beside the shell a small opening with the head of a black screw.",
    ],
    refs=[("M9", "place"), ("REAR", "both sockets straight on"), ("CREAR", "sockets close up")],
    build=["Tube with three pins.", "Rectangular opening on the right side, seen from the rear."],
    unknown=["depth"],
)
P.part(
    "usb_b",
    "USB type B socket with its steel plate",
    "socket",
    dict(w=AW(10.9, "shell", 0.2), hgt=AW(10.4, "shell", 0.2), recess=est(0.3, "shell ends just inside the panel", 0.4)),
    dims=dict(
        plate_w=AW(14.9, "opening", 0.2),
        plate_h=AW(13.8, "opening", 0.2),
        tab_w=AW(7.0, "round tab on top", 0.2),
        tab_top=AW(5.6, "above the opening", 0.3),
        tongue_w=AW(5.7, "tongue", 0.3),
        tongue_h=AW(3.2, "tongue", 0.3),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rr(14.9, 13.8, 0.9),
                h=0.3,
                holes=[[[-5.45, 5.0], [5.45, 5.0], [5.45, -2.8], [2.8, -5.4], [-2.8, -5.4], [-5.45, -2.8]]],
                at=[0, 0, WP - 0.5],
                colour="#3c3d3f",
            ),
            dict(
                xy=[[-3.5, -6.8], [3.5, -6.8]]
                + [
                    [round(3.5 * math.cos(math.radians(a)), 2), round(-9.0 - 3.5 * math.sin(math.radians(a)), 2)]
                    for a in range(0, 181, 15)
                ],
                h=0.3,
                at=[0, 0, WP - 0.5],
                colour="#3c3d3f",
            ),
            dict(
                xy=[[-5.45, 5.0], [5.45, 5.0], [5.45, -2.8], [2.8, -5.4], [-2.8, -5.4], [-5.45, -2.8]],
                h=6,
                holes=[[[-4.2, 3.8], [4.2, 3.8], [4.2, -2.3], [2.3, -4.1], [-2.3, -4.1], [-4.2, -2.3]]],
                at=[0, 0, WP - 6.3],
                colour="#c9cbcd",
                metal=True,
            ),
            dict(box=[8.8, 8.4, 0.4], at=[0, 0, WP - 6.3], colour="#d56a00"),
            dict(box=[5.7, 3.2, 5.0], at=[0, 0, WP - 6.0], colour="#f08a10"),
        ],
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="steel shell, orange plastic inside",
    colour="#c9cbcd",
    finish="bright",
    standard="USB type B",
    maker_part="300-S1-2069",
    refs=[("M9", "place"), ("REAR", "socket straight on"), ("SREAR", "socket in the rear view")],
    build=[
        "Dark plate with a round tab for its screw.",
        "Steel shell with two cut corners at the top.",
        "Orange insert with a tongue.",
    ],
    unknown=["depth"],
)
P.part(
    "dc_jack",
    "DC IN socket",
    "socket",
    dict(w=AW(9.1, "body", 0.2), hgt=AW(10.7, "body", 0.2), recess=est(1.5, "body behind the opening", 0.8)),
    dims=dict(
        opening_w=AW(12.0, "opening", 0.2),
        opening_h=AW(14.0, "opening", 0.2),
        hole_dia=AW(5.9, "hole", 0.2),
        pin_dia=AW(1.6, "pin", 0.3),
    ),
    look=dict(type="socket", style="dc"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(12.0, 14.0, 0.3), h=0.9, holes=[rr(10.9, 12.9, 0.2)], at=[0, 0, WP - 0.9], colour="#1c1c1e"),
            dict(box=[11.6, 13.6, 0.3], at=[0, 0, WP - 3.0], colour="#050506"),
            dict(xy=rr(9.1, 10.7, 0.3), h=8, holes=[circ(5.9, 0, -0.9)], at=[0, 0, WP - 9.5], colour="#1f1f21"),
            dict(cyl=[6.2, 0.4], at=[0, -0.9, WP - 9.5], colour="#040405"),
            dict(cyl=[1.6, 7], at=[0, -0.9, WP - 9.3], bevel=0.5, colour="#c9cacc", metal=True),
        ],
        c="photo",
        src="REAR+WREAR",
        tol=0.4,
    ),
    material="black plastic, nickel pin",
    colour="#1f1f21",
    finish="satin",
    standard="DC jack, 5 V, plus in the middle",
    maker_part="420-CDMIX1-078",
    refs=[("M9", "place"), ("REAR", "jack straight on"), ("SREAR", "jack in the rear view")],
    build=["Square opening, body behind it with a round hole and a pin."],
    unknown=["depth"],
)
P.part(
    "power_switch",
    "ON / STANDBY key in its frame",
    "button",
    dict(
        w=AW(23.4, "frame", 0.2),
        d=AW(18.0, "frame, up the wall", 0.2),
        hgt=AW(18.0, "frame", 0.2),
        protrude=drw(2.4, "M9", "plan view: ends of the frame", 0.15),
    ),
    dims=dict(
        frame_middle_out=drw(1.21, "M9", "plan view", 0.15),
        key_w=AW(15.3, "key", 0.3),
        key_h=AW(11.6, "key", 0.3),
        key_out=drw(1.70, "M9", "plan view", 0.15),
        gap_w=AW(17.3, "dark gap", 0.3),
        gap_h=AW(13.4, "dark gap", 0.3),
        cheek_w=AW(2.0, "raised cheek at each end", 0.2),
    ),
    look=dict(type="button", style="rocker power", cap_color="#3a3a3c"),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rr(23.4, 18.0, 1.0), h=2.0, holes=[rr(17.3, 13.4, 1.2)], at=[0, 0, WP], colour="#151516")]
        + [dict(box=[2.0, 17.6, 3.2], r=0.9, bevel=0.6, at=[s * 10.6, 0, WP], colour="#151516") for s in (-1, 1)]
        + [
            dict(box=[17.2, 13.3, 0.3], at=[0, 0, -3], colour="#040405"),
            dict(box=[15.3, 11.6, 4.7], r=0.9, bevel=0.4, at=[0, 0, -3], colour="#333335"),
        ],
        c="drw",
        src="M9+REAR",
        tol=0.4,
    ),
    material="black plastic",
    colour="#151516",
    finish="satin",
    motion=dict(kind="push push", axis="y", travel_mm=est(2, "usual power key", 1)),
    maker_part="100-HDJ2000-1641",
    refs=[
        ("M9", "plan and rear drawing"),
        ("REAR", "key straight on"),
        ("WREAR", "key and white frame on the white unit"),
        page("power-knob", "100-HDJ2000-1641", "power key"),
    ],
    build=["Frame with a raised cheek at each end, so that the key is not hit by mistake.", "Rounded key in a dark gap."],
    unknown=["which of the two places the pictures show"],
)
P.part(
    "kensington_slot",
    "Security slot",
    "socket",
    dict(w=AW(5.3, "outer edge", 0.2), hgt=AW(9.2, "outer edge", 0.2), recess=est(4, "usual depth of the slot", 1.5)),
    dims=dict(slot_w=AW(3.4, "hole", 0.2), slot_h=AW(7.4, "hole", 0.2)),
    look=dict(type="socket", style="kensington"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(5.3, 9.2, 1.4), h=1.2, holes=[rr(3.4, 7.4, 0.8)], at=[0, 0, WP - 1.2], colour="#2c2c2e"),
            dict(box=[3.6, 7.6, 0.3], at=[0, 0, WP - 4], colour="#030303"),
        ],
        c="photo",
        src="REAR",
        tol=0.3,
    ),
    material="opening in the case, steel plate behind (est)",
    colour="#2c2c2e",
    finish="satin edge",
    standard="std: security slot 3 x 7 mm",
    refs=[("M9", "place"), ("REAR", "slot straight on"), ("SREAR", "slot in the rear view")],
    build=["Rounded slot with a dished edge."],
    unknown=["depth"],
)
P.part(
    "cord_hook",
    "Cord hook beside the DC jack",
    "other",
    dict(w=AW(18.4, "foot", 0.2), hgt=AW(21.4, "z 13.3 to 34.7", 0.2), protrude=drw(6.30, "M9", "plan view", 0.15)),
    dims=dict(
        arm_w=drw(17.53, "M9", "plan view", 0.15),
        top_w=AW(11.0, "between the round corners at the top", 0.4),
        foot_h=AW(9.7, "z 13.3 to 23.0", 0.3),
        scoop_w=AW(14.6, "hollow with the screw", 0.4),
        scoop_h=AW(6.2, "z 15.0 to 21.2", 0.3),
        steps_out=[drw(v, "M9", "plan view", 0.2) for v in (1.8, 3.04, 4.3, 5.1, 5.82)],
    ),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[18.4, 9.7, 1.8], r=0.6, at=[0, 5.85, WP]),
            dict(
                xy=[[-8.6, 9.5], [8.6, 9.5], [8.6, -1.0], [6.0, -9.4], [5.0, -10.5], [-4.2, -10.5], [-5.2, -9.4], [-8.3, -1.0]],
                h=5.5,
                at=[0, 0, 0.8],
            ),
            dict(
                cut=True,
                xy=[[-7.3, 11.5], [7.3, 11.5], [7.3, 4.6], [6.4, 3.2], [4.8, 2.75], [-4.8, 2.75], [-6.4, 3.2], [-7.3, 4.6]],
                h=6,
                at=[0, 0, 2.3],
            ),
            dict(cut=True, box=[9, 7.5, 3.2], at=[0, -8.2, -0.2]),
        ],
        c="drw",
        src="M9+REAR",
        tol=0.6,
    ),
    material="black plastic (est ABS)",
    colour="#1d1d1f",
    finish="satin, bright edge line",
    maker_part="100-S1-3000",
    detail=[
        "The cable of the AC adapter is laid behind the arm so that the plug is not pulled out.",
        "Its screw sits in a hollow at the lower end.",
    ],
    refs=[
        ("M9", "plan and rear drawing"),
        ("REAR", "hook straight on"),
        ("WREAR", "hook on the white unit"),
        page("strain-relief-bush", "100-S1-3000", "cord hook"),
    ],
    build=[
        "Foot plate on the panel, arm in front of it that leaves a gap for the cable.",
        "Hollow with the screw in the lower end.",
    ],
    unknown=["width of the gap for the cable"],
)

# ---- screws --------------------------------------------------------------------------------------------------------------
cross = lambda w, l, z, c="#030304", t=45: [
    dict(box=[l, w, 0.5], at=[0, 0, z], turn=t, colour=c),
    dict(box=[w, l, 0.5], at=[0, 0, z], turn=t, colour=c),
]


def screw(id, name, dia, h, hole, colour, refs, maker, detail, metal=False, z=0.0, slot=(1.0, 3.2), std=None, drawn=None):
    r = float(dia) / 2
    body = (
        [dict(rz=[[0, z - 1.6], [r * 0.5, z - 1.6], [r, z - 0.25], [r, z], [0, z]], colour=colour, metal=metal)]
        if drawn == "flat"
        else [
            dict(
                rz=[
                    [0, z - 1],
                    [r, z - 1],
                    [r, z + float(h) * 0.5],
                    [r * 0.75, z + float(h) * 0.85],
                    [r * 0.4, z + float(h)],
                    [0, z + float(h)],
                ],
                colour=colour,
                metal=metal,
            )
        ]
    )
    top = z if drawn == "flat" else z + float(h)
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=h),
        dims=dict(
            **({"opening_dia": hole} if hole else {}),
            cross_w=est(slot[0], "read by eye", 0.2),
            cross_len=est(slot[1], "read by eye", 0.3),
        ),
        look=dict(type="screw", style="phillips"),
        profile=dict(kind="solids", solids=body + cross(slot[0], slot[1], top - 0.47), c="photo", src="TOP", tol=0.3),
        material="steel, black" if not metal else "steel, zinc plated",
        colour=colour,
        finish="satin black" if not metal else "bright",
        maker_part=maker,
        detail=detail,
        refs=refs,
        build=["Head with a cross slot.", "The cross stands at any angle, turn every screw a little."],
        unknown=["size of the driver"],
    )


screw(
    "screw_m3",
    "Black countersunk screw of the top sheet, M3",
    drw(5.4, "X3", "heads in the exploded view", 0.2),
    est(0.1, "level with the sheet", 0.15),
    photo(5.7, "TOP", "dark ring round the heads", 0.2),
    "#1f1f20",
    [("X3", "33 screws number 113"), ("TOP", "heads from above"), ("CPAD", "head beside the pads")],
    "602-HP1010K-182",
    ["33 in the top sheet; the cross is deep and wide."],
    drawn="flat",
    slot=(1.05, 3.0),
)
screw(
    "screw_plate",
    "Black screw of the crossfader plate, M3 x 10",
    photo(5.5, "TOP", "two heads", 0.2),
    est(0.1, "level with the plate", 0.15),
    None,
    "#1f1f20",
    [("X3", "two screws number 109"), ("TOP", "heads from above")],
    "602-CTF3010-698B",
    ["Two; loosen them to change the crossfader."],
    drawn="flat",
    slot=(1.05, 3.0),
)
screw(
    "screw_wall",
    "Screw of the front and rear panel",
    AF(4.3, "head", 0.2),
    est(0.8, "pan head", 0.4),
    None,
    "#6e7073",
    [("WFRONT", "three heads in the front wall"), ("REAR", "four heads in the rear wall"), ("X4", "screws number 115")],
    "602-MP3-324",
    ["It sits in a round hollow 6.8 to 7.2 mm wide."],
    metal=True,
    z=WP - 1.2,
    slot=(0.8, 2.7),
)
screw(
    "screw_small",
    "Small black screw (USB plate and XLR sockets)",
    AW(3.4, "head", 0.2),
    est(0.7, "pan head", 0.3),
    None,
    "#232325",
    [("REAR", "screw over the USB socket"), ("X4", "screws number 111 and 114")],
    "602-MK7-131",
    ["Black pan head."],
    z=WP - 0.2,
    slot=(0.7, 2.2),
)
screw(
    "screw_hook",
    "Black screw of the cord hook",
    AW(5.8, "head", 0.2),
    est(1.4, "pan head", 0.5),
    None,
    "#2a2a2c",
    [("REAR", "screw in the hollow of the hook"), ("X4", "screw number 106")],
    "602-BTB3012-446B",
    ["Black pan head in the hollow of the hook."],
    z=1.8,
    slot=(1.1, 3.6),
)
screw(
    "screw_bottom",
    "Screw of the bottom case, 3 x 12",
    drw(5.2, "X4", "heads in the exploded view", 0.5),
    est(0.3, "sunk in its hole", 0.5),
    None,
    "#232325",
    [
        ("X4", "21 posts in the bottom case, screw number 117"),
        dict(source="spare part", url=PG + "screw-602-ptp3012-571-ha/", shows="spare part 602-PTP3012-571: the screw"),
    ],
    "602-PTP3012-571",
    ["21, from below; the heads sit at the end of deep wells."],
    slot=(1.0, 3.0),
)

P.part(
    "rating_label",
    "Serial number label under the case",
    "label",
    dict(
        w=photo(49.5, "UA+UB", "edges on two solved underside photos", 0.8),
        d=photo(20.5, "UA+UB", "edges on two solved underside photos", 0.8),
        h=est(0.1, "usual foil", 0.05),
    ),
    look=dict(type="label"),
    material="printed foil (est)",
    colour="#e9e9e6",
    finish="satin white, black print",
    detail=[
        "Three lines: MFD. with the month, SER NO. with the number, a bar code under them.",
        "The exploded view has it 49.7 x 20.2 mm.",
        "The rating data (5 V, 3.0 A) are printed on the rear wall, not here.",
    ],
    refs=[
        ("UA", "label on the underside"),
        ("UB", "label on the underside"),
        ("X4", "label drawn under the bottom case"),
        ("X6", "parts list"),
    ],
    build=["Thin white rectangle on the underside; write your own number or leave it blank."],
    unknown=["its small words"],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
P.place("bottom_case", "case", W / 2, D / 2, FOOT)
P.place("top_cover", "top_cover", W / 2, D / 2, H - SHEET)
XE = round(xm + HW, 3)
P.place(
    "cover_end",
    "cover_end_left",
    drw(XE, "M9", "F163", 0.2),
    D / 2,
    drw(21.55, "M9", "lower edge of the sheet", 0.8),
    parent="top_cover",
)
P.place(
    "cover_end",
    "cover_end_right",
    drw(664 - XE, "M9", "F163", 0.2),
    D / 2,
    drw(21.55, "M9", "lower edge of the sheet", 0.8),
    rot=180,
    parent="top_cover",
)
P.place("front_panel", "front_panel", W / 2, D - SINK - 0.2, drw(8.50, "M10", "F157", 0.15), parent="case")
P.place("rear_panel", "rear_panel", W / 2, SINK + 0.2, drw(8.50, "M9", "F157", 0.15), parent="case")
for r, y in (("rear", 27.4), ("front", 313.4)):
    for n, x in (("left", 54.05), ("middle", 331.95), ("right", 609.95)):
        P.place(
            "foot",
            f"foot_{r}_{n}",
            drw(x, "M10", "foot in the front drawing", 0.3),
            photo(y, "UA+UB", "two solved underside photos", 0.7),
            0,
            parent="case",
        )
P.place("fader_plate", "mixer.fader_plate", X["F228"].x, X["F228"].y, H - SHEET)

# ---- placement: decks (the right deck repeats the left one, DX further to the right) ------------------------------------------
FXK = (("F2374", "F2300", 57.50), ("F2377", "F2173", 96.63), ("F2380", "F2241", 135.76), ("F2383", "F2373", 174.89))
CAPT = (
    ("hot_cue", "HOT CUE", "1", "F2046", "c"),
    ("roll", "ROLL", "2", "F2050", "d"),
    ("slicer", "SLICER", "3", "F2054", "e"),
    ("sampler", "SAMPLER", "4", "F2058", "f"),
)
for s, dx, n in (("deck_left", 0.0, (1, 3)), ("deck_right", DX, (2, 4))):
    at = lambda f: (T[f].x + dx, T[f].y) if dx else (T[f].x, T[f].y)
    xy = lambda x, y, how: (drw(x, "M12", how, 0.15) + dx if dx else drw(x, "M12", how, 0.15), drw(y, "M12", how, 0.15))
    m = lambda q: dict(manual_ref=f"deck {q}")
    fx = "FX1" if not dx else "FX2"
    for i, (k, _, x) in enumerate(FXK):
        P.put(
            "knob" if i < 3 else "knob_beats",
            f"{s}.fx_knob{i + 1}" if i < 3 else f"{s}.fx_beats",
            xy(x, 21.65, "middle of the skirt"),
            s,
            f"{fx} parameter {i + 1}" if i < 3 else f"{fx} beats",
            label=str(i + 1) if i < 3 else "BEATS",
            scale=dict(dots=9, r_mm=9.8, end_dashes=2) if i < 3 else dict(dots=12, r_mm=9.8),
            manual_ref=f"effect {1 if i < 3 else 2}",
        )
        P.put(
            "key_fx",
            f"{s}.fx_on{i + 1}" if i < 3 else f"{s}.fx_tap",
            at(k),
            s,
            f"{fx} on {i + 1}" if i < 3 else f"{fx} tap",
            cap_text="ON" if i < 3 else "TAP",
            sublabel="FX SELECT" if i < 3 else "FX MODE",
            manual_ref=f"effect {3 if i < 3 else 4}",
        )
    if not dx:
        P.put("key_panel", f"{s}.panel_select", at("F0"), s, "Panel select", label="PANEL SELECT", **m("s"))
    P.place("strip_tray", f"{s}.strip_tray", at("F361")[0], at("F361")[1], H)
    P.put(
        "needle_strip",
        f"{s}.needle_search",
        (at("F361")[0], photo(65.35, "TOP", "middle of the panel", 0.2)),
        s,
        "Needle search",
        label="NEEDLE SEARCH",
        z_base=H + STRIP - 1.0,
        inside=True,
        **m("3"),
    )
    for part, i, f, name, cap, lab, sub, q in (
        ("key_censor", "censor", "F285", "Censor", "CENSOR", None, "REVERSE", "r"),
        ("key_shift", "shift", "F343", "Shift", "SHIFT", None, None, "l"),
        ("key_vinyl", "vinyl", "F2389", "Jog mode: vinyl", "VINYL", "JOG MODE", None, "2"),
    ):
        c = (
            T["F282"].x if i == "censor" else drw(22.22 if i == "shift" else 210.21, "M12", "middle of the frame", 0.15),
            drw(206.77 if i == "shift" else 66.40, "M12", "middle of the frame", 0.15),
        )
        c = (c[0] + dx, c[1]) if dx else c
        P.place("key_well", f"{s}.{i}_frame", c[0], c[1], H)
        P.put(
            part,
            f"{s}.{i}",
            c,
            s,
            name,
            cap_text=cap,
            label=lab,
            sublabel=sub,
            z_base=H + est(0, "top of the key 1.5 mm above the sheet, as VINYL from the rear", 0.3),
            **m(q),
        )
    P.put(
        "key_grid",
        f"{s}.grid_adjust",
        at("F293"),
        s,
        "Beat grid: adjust",
        label="ADJUST",
        sublabel="SET",
        group_label="GRID",
        **m("o"),
    )
    P.put(
        "key_grid",
        f"{s}.grid_slide",
        at("F296"),
        s,
        "Beat grid: slide",
        label="SLIDE",
        sublabel="CLEAR",
        group_label="GRID",
        **m("p"),
    )
    P.put(
        "key_grid",
        f"{s}.key_lock",
        (photo(210.2, "TOP", "middle of the lit key", 0.15) + dx, T["F2397"].y),
        s,
        "Key lock / tempo reset",
        label="KEY LOCK / TEMPO RESET",
        sublabel="TEMPO RANGE",
        **m("5"),
    )
    P.place("slip_ring", f"{s}.slip_ring", at("F332")[0], at("F332")[1], H)
    P.put("key_slip", f"{s}.slip", at("F332"), s, "Slip", label="SLIP", **m("q"))
    P.place("deck_plate", f"{s}.deck_plate", at("F346")[0], at("F346")[1], H - 1.5)
    P.put("key_deck", f"{s}.deck_{n[0]}", at("F352"), s, f"Deck {n[0]}", cap_text=str(n[0]), inside=True, **m("m"))
    P.put("key_dual", f"{s}.dual_deck", at("F347"), s, "Dual deck", cap_text="DUAL DECK", inside=True, **m("n"))
    P.put("key_deck_white", f"{s}.deck_{n[1]}", at("F357"), s, f"Deck {n[1]}", cap_text=str(n[1]), inside=True, **m("m"))
    P.place("jog_ring", f"{s}.jog_ring", at("F402")[0], at("F402")[1], H)
    P.put("jog_rim", f"{s}.jog", at("F402"), s, "Jog dial", **m("1"))
    P.place("jog_plate", f"{s}.jog_plate", at("F402")[0], at("F402")[1], H + 14.6, parent=f"{s}.jog")
    P.place("jog_display", f"{s}.jog_display", at("F405")[0], at("F405")[1], H + 14.6, parent=f"{s}.jog")
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        (T["F2459"].x + dx, drw(163.03, "M12", "middle of the travel", 0.2)),
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=T["F2459"].x + dx, y0=T["F2459"].y0, y1=T["F2459"].y1, w=T["F2459"].w),
        scale=dict(
            x0=200.0 + float(dx),
            x1=220.0 + float(dx),
            y0=113.0,
            y1=213.0,
            ticks=21,
            major_every=10,
            line_mm=0.5,
            major_line_mm=1.0,
        ),
        **m("4"),
    )
    P.put("takeover_led", f"{s}.takeover_minus", at("F2400"), s, "Takeover light, rear", **m("6"))
    P.put("takeover_led", f"{s}.takeover_plus", at("F2399"), s, "Takeover light, front", rot_deg=180, **m("6"))
    P.place("sync_ring", f"{s}.sync_ring", at("F320")[0], at("F320")[1], H)
    P.put("key_sync", f"{s}.sync", at("F320"), s, "Sync", cap_text="SYNC", **m("k"))
    P.place("transport_ring", f"{s}.cue_ring", at("F305")[0], at("F305")[1], H)
    P.put("key_cue", f"{s}.cue", at("F305"), s, "Cue", cap_text="CUE", sublabel="|◄", **m("j"))
    P.place("transport_ring", f"{s}.play_ring", at("F311")[0], at("F311")[1], H)
    P.put(
        "key_play",
        f"{s}.play",
        at("F311"),
        s,
        "Play / pause",
        cap_icon="play_pause",
        cap_text="►/II",
        label="PLAY/PAUSE",
        sublabel="STUTTER",
        **m("i"),
    )
    for i, cap, sub, f, q in CAPT:
        P.put(
            "key_mode",
            f"{s}.mode_{i}",
            at(f),
            s,
            f"{cap.title()} mode",
            cap_text=cap,
            sublabel=sub,
            group_label="PAD MODE",
            **m(q),
        )
    for i, f in enumerate(("F2035", "F2038", "F2029", "F2032", "F2023", "F2026", "F2017", "F2020")):
        P.put("pad", f"{s}.pad{i + 1}", at(f), s, f"Pad {i + 1}", **m("g"))
    P.put(
        "key_autoloop",
        f"{s}.auto_loop",
        at("F2060"),
        s,
        "Auto loop",
        cap_text="AUTO LOOP",
        sublabel="LOOP ACTIVE",
        group_label="LOOP",
        **m("7"),
    )
    for f, y, (a, b) in (
        (
            "F2064",
            "F2068",
            (
                ("loop_half", "Loop half", "1/2X", "LOOP SHIFT", "8", "F2068"),
                ("loop_double", "Loop double", "2X", "LOOP SHIFT", "9", "F2065"),
            ),
        ),
        (
            "F2078",
            "F2082",
            (
                ("loop_in", "Loop in", "IN", "SLOT SELECT", "a", "F2082"),
                ("loop_out", "Loop out", "OUT", "RELOOP /EXIT", "b", "F2079"),
            ),
        ),
        (
            "F2071",
            "F2075",
            (
                ("param_left", "Parameter back", "◄", "PARAMETER2", "h", "F2075"),
                ("param_right", "Parameter on", "►", "PARAMETER2", "h", "F2072"),
            ),
        ),
    ):
        P.place("loop_saddle", f"{s}.{a[0]}_bridge", at(f)[0], at(f)[1], H)
        for i, name, cap, sub, q, g in (a, b):
            P.put(
                "key_loop",
                f"{s}.{i}",
                at(g),
                s,
                name,
                cap_text=cap,
                sublabel=sub,
                label="PARAMETER1" if "param" in i else None,
                **m(q),
            )

# ---- placement: mixer ----------------------------------------------------------------------------------------------------
CH = (
    (3, 250.0, "F963", "F943", "F1017", "F1021", "F223", "F635", 250.01, "TRACK#", -1),
    (1, 291.0, "F966", "F947", "F1025", "F1029", "F229", "F703", 290.76, "BPM", -1),
    (2, 373.0, "F969", "F955", "F1037", "F1041", "F224", "F771", 372.94, "SONG", 1),
    (4, 414.0, "F972", "F959", "F1045", "F1049", "F238", "F897", 413.90, "ARTIST", 1),
)
mxy = lambda x, y, how="middle of the skirt": (drw(x, "M14", how, 0.15), drw(y, "M14", how, 0.15))
MS = "mixer"
mr = lambda q: dict(manual_ref=f"mixer {q}")
LEDS = ["#ff3a2a", "#ffb000", "#ffb000", "#ffb000", "#a8ee10", "#a8ee10", "#a8ee10", "#a8ee10", "#a8ee10", "#a8ee10"]
for c, x, load, cue, f1, f2, met, slot, sx, sub, side in CH:
    P.put(
        "key_load" if c > 2 else "key_load_blue",
        f"mixer.load_{c}",
        X[load],
        MS,
        f"Load to deck {c}",
        cap_text="LOAD",
        label="INST. DOUBLES",
        sublabel=sub,
        manual_ref="browser 1",
    )
    P.put("key_fxassign", f"mixer.fx1_ch{c}", X[f1], MS, f"FX 1 on channel {c}", cap_text="1", label="FX", **mr("1"))
    P.put("key_fxassign", f"mixer.fx2_ch{c}", X[f2], MS, f"FX 2 on channel {c}", cap_text="2", label="FX", **mr("2"))
    P.put(
        "knob_level",
        f"mixer.trim_{c}",
        mxy(x, 59.90),
        MS,
        f"Trim, channel {c}",
        label="TRIM",
        scale=dict(dots=9, r_mm=9.8, low="-∞", high="+9"),
        **mr("3"),
    )
    for i, y in (("hi", 87.91), ("mid", 115.90), ("low", 143.90)):
        P.put(
            "knob",
            f"mixer.{i}_{c}",
            mxy(x, y),
            MS,
            f"EQ {i.upper()}, channel {c}",
            label=i.upper(),
            scale=dict(dots=8, centre_mark=True, r_mm=9.8, low="-26", high="+6"),
            **mr("4"),
        )
    P.put(
        "knob_filter",
        f"mixer.filter_{c}",
        mxy(x, 171.90),
        MS,
        f"Filter, channel {c}",
        label="FILTER",
        scale=dict(arc=True, arc_r_mm=9.5, color="#c0303a", low="LPF", high="HPF"),
        **mr("6"),
    )
    mx = photo({3: 233.15, 1: 274.12, 2: 389.25, 4: 430.3}[c], "TOP", "middle of the lights", 0.15)
    P.put(
        "meter_lens",
        f"mixer.level_{c}",
        X[met],
        MS,
        f"Level, channel {c}",
        leds=dict(count=10, pitch=7.0, y0=84.1, columns=[mx], w=1.55, d=4.9, colors=LEDS, shape="rect"),
        **mr("5"),
    )
    P.put(
        "key_hcue",
        f"mixer.cue_{c}",
        X[cue],
        MS,
        f"Headphones cue, channel {c}",
        cap_text="CUE",
        sublabel="TAP",
        **(dict(label="MIC TALK OVER") if c > 2 else {}),
        **mr("7" if c > 2 else "8"),
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (X[slot].x, X[slot].y),
        MS,
        f"Channel fader {c}",
        slot=dict(x=X[slot].x, y0=X[slot].y0, y1=X[slot].y1, w=X[slot].w),
        scale=dict(
            x0=round(sx - 13.1, 2),
            x1=round(sx + 12.9, 2),
            y0=217.5,
            y1=262.5,
            ticks=11,
            major_every=10,
            line_mm=0.5,
            major_line_mm=1.0,
        ),
        sublabel="CH FADER START",
        **mr("9"),
    )
    P.put(
        "assign_switch",
        f"mixer.assign_{c}",
        mxy(x, 285.99, "middle of the frame"),
        MS,
        f"Crossfader assign, channel {c}",
        label="A THRU B",
        **mr("a"),
    )
P.place("browse_ring", "mixer.browse_ring", X["F977"].x, X["F977"].y, H)
P.put("browse_knob", "mixer.browse", X["F977"], MS, "Browse, turn and push", manual_ref="browser 2")
P.put("key_back", "mixer.back", X["F1033"], MS, "Back", label="BACK", sublabel="VIEW", manual_ref="browser 3")
P.put(
    "key_back",
    "mixer.load_prepare",
    X["F1035"],
    MS,
    "Load prepare",
    label="LOAD PREPARE",
    sublabel="AREA",
    manual_ref="browser 4",
)
P.put(
    "knob_level",
    "mixer.master_level",
    mxy(332.0, 59.90),
    MS,
    "Master level",
    label="MASTER LEVEL",
    scale=dict(dots=6, bracket_deg=[60, 120], r_mm=9.8, low="-∞", high="0"),
    **mr("c"),
)
P.put(
    "knob_level",
    "mixer.booth_level",
    mxy(332.0, 143.90),
    MS,
    "Booth monitor level",
    label="BOOTH MONITOR LEVEL",
    scale=dict(dots=8, centre_mark=True, r_mm=9.8, low="-∞", high="0"),
    **mr("e"),
)
P.put(
    "knob_level",
    "mixer.phones_mix",
    mxy(332.0, 171.70),
    MS,
    "Headphones mix",
    label="HEADPHONES MIX",
    scale=dict(dots=9, r_mm=9.8, low="CUE", high="MASTER"),
    **mr("f"),
)
for i, f, x in (("l", "F225", 324.63), ("r", "F241", 338.85)):
    P.put(
        "meter_lens_short",
        f"mixer.master_{i}",
        X[f],
        MS,
        f"Master level, {i.upper()}",
        leds=dict(
            count=5,
            pitch=7.0,
            y0=84.1,
            columns=[photo(x, "TOP", "middle of the lights", 0.15)],
            w=1.55,
            d=4.9,
            colors=["#ff3a2a", "#ffb000", "#a8ee10", "#a8ee10", "#a8ee10"],
            shape="rect",
        ),
        sublabel=i.upper(),
        **mr("d"),
    )
P.put("key_hcue", "mixer.master_cue", X["F951"], MS, "Headphones cue: master", cap_text="MASTER CUE", **mr("g"))
P.put(
    "fader_cap",
    "mixer.sampler_volume",
    (X["F829"].x, X["F829"].y),
    MS,
    "Sampler volume",
    label="SAMPLER VOLUME",
    slot=dict(x=X["F829"].x, y0=X["F829"].y0, y1=X["F829"].y1, w=X["F829"].w),
    scale=dict(
        x0=318.9, x1=344.9, y0=217.5, y1=262.5, ticks=6, major_every=5, line_mm=0.5, major_line_mm=1.0, inner_color="#821c2c"
    ),
    **mr("h"),
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    X["F568"],
    MS,
    "Crossfader",
    cap=dict(
        w=X["F568"].w,
        d=X["F568"].h,
        h=Z(16.19, "as the channel cap", 0.1),
        color="#262628",
        finish="satin",
        line=True,
        line_color="#f4f4f4",
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(
        y=drw(320.48, "M14", "middle of the slot", 0.1),
        x0=drw(306.0, "M14", "F546", 0.1),
        x1=drw(358.0, "M14", "F545", 0.1),
        w=drw(3.0, "M14", "F545", 0.1),
    ),
    scale=dict(x0=310.5, x1=353.5, y0=307.58, y1=333.38, ticks=5, major_every=2, line_mm=0.5, major_line_mm=1.0),
    inside=True,
    motion=dict(kind="slide", axis="x", travel_mm=drw(43, "M14", "first to last line", 0.3)),
    **mr("b"),
)

# ---- placement: front and rear wall --------------------------------------------------------------------------------------
fz = lambda x, z, how="middle on the straight photo", t=0.2: (AF(x, how, t), AF(z, how, t))
rz = lambda x, z, how="middle on the straight photo", t=0.2: (AW(x, how, t), AW(z, how, t))
P.put(
    "jack_635",
    "front.phones_635",
    fz(115.9, 23.0),
    "front",
    "Headphones, 6.35 mm",
    face="front",
    label="HEADPHONES",
    manual_ref="front 1",
)
P.put(
    "jack_35",
    "front.phones_35",
    fz(141.0, 23.0),
    "front",
    "Headphones, 3.5 mm",
    face="front",
    label="HEADPHONES",
    manual_ref="front 1",
)
KF = 340.0 + 2.77 - 19.89  # the knob stands so far inside that its flat top is 2.77 out
for i, x, name, lab, q in (
    ("phones_level", 206.8, "Headphones level", "LEVEL", 2),
    ("crossfader_curve", 457.5, "Crossfader curve", "CROSS F. CURVE", 5),
):
    P.place(
        "front_well", f"front.{i}_well", AF(x, "middle of the ring", 0.2), D, AF(23.0, "middle of the ring", 0.2), face="front"
    )
    P.put(
        "knob",
        f"front.{i}",
        fz(x, 23.0),
        "front",
        name,
        face="front",
        label=lab,
        face_y=round(KF, 2),
        protrude_mm=drw(2.77, "M9", "plan view: flat top, pushed in; pointer 3.27", 0.3),
        manual_ref=f"front {q}",
        note="pushed in, as on the pictures; it pops out when pressed",
    )
for c, x, w3, q in (
    (3, 250.0, "PC MIC1 CD", 3),
    (1, 291.0, "PC PHONO LINE", 4),
    (2, 373.0, "PC PHONO LINE", 4),
    (4, 414.0, "PC MIC2 CD", 3),
):
    P.put(
        "input_switch",
        f"front.input_{c}",
        fz(x, 21.55),
        "front",
        f"Input select, channel {c}",
        face="front",
        label=f"CH{c}",
        sublabel=w3,
        group_label="INPUT SELECT",
        manual_ref=f"front {q}",
    )
P.put(
    "trimmer",
    "front.touch_left",
    fz(499.6, 23.0),
    "front",
    "Touch sensor level, left jog",
    face="front",
    label="LEFT",
    group_label="TOUCH SENSOR LEVEL",
    manual_ref="front 6",
)
P.put(
    "trimmer",
    "front.touch_right",
    fz(519.6, 23.0),
    "front",
    "Touch sensor level, right jog",
    face="front",
    label="RIGHT",
    group_label="TOUCH SENSOR LEVEL",
    manual_ref="front 6",
)
P.put(
    "xlr_out",
    "rear.master1_r",
    rz(613.5, 19.8),
    "rear",
    "Master out 1, right",
    face="rear",
    label="R",
    group_label="MASTER OUT1",
    manual_ref="rear 1",
)
P.put(
    "xlr_out",
    "rear.master1_l",
    rz(577.0, 19.8),
    "rear",
    "Master out 1, left",
    face="rear",
    label="L",
    group_label="MASTER OUT1",
    manual_ref="rear 1",
)
RCAS = (
    ("master2", 532.0, "Master out 2", "MASTER OUT2", 2),
    ("cd_ch4", 414.0, "CD in, channel 4", "CD", 5),
    ("phono_ch2", 373.0, "Phono / line in, channel 2", "PHONO/LINE", 6),
    ("phono_ch1", 291.0, "Phono / line in, channel 1", "PHONO/LINE", 6),
    ("cd_ch3", 250.0, "CD in, channel 3", "CD", 5),
)
for i, x, name, lab, q in RCAS:
    P.place("rca_well", f"rear.{i}_well", AW(x, "middle of the pair", 0.2), 0, AW(18.9, "middle of the pair", 0.2), face="rear")
    P.put(
        "rca_red",
        f"rear.{i}_r",
        rz(x + 7.0, 18.9),
        "rear",
        f"{name}, right",
        face="rear",
        label="R",
        group_label=lab,
        manual_ref=f"rear {q}",
    )
    P.put(
        "rca",
        f"rear.{i}_l",
        rz(x - 7.0, 18.9),
        "rear",
        f"{name}, left",
        face="rear",
        label="L",
        group_label=lab,
        manual_ref=f"rear {q}",
    )
P.put(
    "jack_635",
    "rear.booth_r",
    rz(504.5, 18.9),
    "rear",
    "Booth out, right",
    face="rear",
    label="R",
    group_label="BOOTH OUT",
    manual_ref="rear 3",
)
P.put(
    "jack_635",
    "rear.booth_l",
    rz(485.5, 18.9),
    "rear",
    "Booth out, left",
    face="rear",
    label="L",
    group_label="BOOTH OUT",
    manual_ref="rear 3",
)
P.put("jack_635", "rear.mic2", rz(441.5, 18.9), "rear", "Microphone 2", face="rear", label="MIC2", manual_ref="rear 4")
P.put(
    "gnd_post", "rear.signal_gnd", rz(332.0, 18.9), "rear", "Signal ground", face="rear", label="SIGNAL GND", manual_ref="rear 7"
)
P.put("combo", "rear.mic1", rz(212.0, 27.1), "rear", "Microphone 1, combo", face="rear", label="MIC1", manual_ref="rear 8")
P.put("kensington_slot", "rear.lock", rz(164.55, 23.8), "rear", "Security slot", face="rear", manual_ref="rear 9")
P.put("usb_b", "rear.usb", rz(129.05, 18.0), "rear", "USB", face="rear", label="USB", manual_ref="rear a")
P.put(
    "power_switch",
    "rear.power",
    rz(89.8, 19.0),
    "rear",
    "Standby / on",
    face="rear",
    label="STANDBY",
    sublabel="ON",
    manual_ref="rear b",
)
P.put("dc_jack", "rear.dc_in", rz(60.1, 17.95), "rear", "DC in", face="rear", label="DC IN", sublabel="5V", manual_ref="rear c")
P.place("cord_hook", "rear.cord_hook", AW(34.4, "middle of the foot", 0.2), 0, AW(24.0, "z 13.3 to 34.7", 0.2), face="rear")

# ---- placement: screws ---------------------------------------------------------------------------------------------------
TOPS = (
    (8.8, 10.4),
    (9.2, 107.2),
    (9.2, 219.2),
    (9.2, 330),
    (155.1, 10.6),
    (270.2, 10.6),
    (116.1, 79.8),
    (46.4, 107.1),
    (185.5, 107.2),
    (46.5, 219.2),
    (185.6, 219),
    (116.2, 262),
    (116.5, 333.5),
    (222.9, 329.8),
    (263.3, 320.5),
    (270.4, 171.9),
    (331.9, 292.1),
    (393, 10.6),
    (507.8, 10.7),
    (654.6, 10.4),
    (654.6, 107),
    (654.3, 219.4),
    (654.6, 330.2),
    (547.4, 79.7),
    (478, 107),
    (617, 107),
    (478, 219),
    (616.7, 219.3),
    (547.4, 261.8),
    (547.5, 333.3),
    (441, 329.8),
    (400.3, 320.5),
    (393.3, 171.8),
)
for i, (x, y) in enumerate(TOPS):
    P.place(
        "screw_m3",
        f"screw_top_{i + 1}",
        photo(x, "TOP", "middle of the head", 0.2),
        photo(y, "TOP", "middle of the head", 0.2),
        H,
        rot=(17 * i) % 90,
        parent="top_cover",
        face="top",
    )
for i, x in ((1, 278.2), (2, 385.8)):
    P.place(
        "screw_plate",
        f"screw_plate_{i}",
        photo(x, "TOP", "middle of the head", 0.2),
        photo(320.5, "TOP", "middle of the head", 0.2),
        H,
        rot=31 * i,
        parent="mixer.fader_plate",
        face="top",
    )
for i, x in ((1, 102.1), (2, 332.07), (3, 532.03)):
    P.place(
        "screw_wall",
        f"screw_front_{i}",
        AF(x, "middle of the head", 0.15),
        D,
        AF(21.14, "middle of the head", 0.15),
        rot=23 * i,
        face="front",
    )
for i, x in ((1, 116.07), (2, 230.89), (3, 346.89), (4, 461.97)):
    P.place(
        "screw_wall",
        f"screw_rear_{i}",
        AW(x, "middle of the head", 0.15),
        0,
        AW(14.52, "middle of the head", 0.15),
        rot=19 * i,
        face="rear",
    )
P.place(
    "screw_small",
    "screw_usb",
    AW(129.05, "middle of the head", 0.15),
    0,
    AW(26.95, "middle of the head", 0.2),
    rot=45,
    face="rear",
)
P.place(
    "screw_hook",
    "screw_cord_hook",
    AW(33.85, "middle of the head", 0.2),
    0,
    AW(17.3, "middle of the head", 0.2),
    rot=30,
    face="rear",
)
for i, x in (("l", 564.4), ("r", 600.9)):
    P.place(
        "screw_small",
        f"screw_xlr_{i}",
        AW(x, "black head in the opening beside the shell", 0.6),
        0,
        AW(19.9, "black head in the opening beside the shell", 0.4),
        rot=20,
        face="rear",
    )

for i, (x, y) in enumerate(POSTS):
    P.place(
        "screw_bottom",
        f"screw_bottom_{i + 1}",
        drw(x, "X4+UA+UB", "exploded view mapped to mm; the holes on two solved underside photos agree within 0.3 mm", 0.5),
        drw(y, "X4+UA+UB", "exploded view mapped to mm, moved by 1.5 mm on two solved underside photos", 0.6),
        drw(20.5, "X4", "end of the well: post 22.8 mm high less its floor", 3),
        rot=(29 * i) % 90,
        parent="case",
        face="bottom",
    )
P.place(
    "rating_label",
    "rating_label",
    photo(62.4, "UA+UB", "middle of the foil, two solved underside photos", 0.8),
    photo(167.7, "UA+UB", "middle of the foil, two solved underside photos", 0.8),
    FOOT,
    parent="case",
    face="bottom",
)

# ---- printing on the top (white; second functions dark on grey fields) -------------------------------------------------------
INK, REDP = "#131314", "#c0303a"


def say(t, x0, y0, x1, y1, src="M12", dx=0.0, face="top", **k):
    P.print(
        "printed_text",
        [round(x0 + dx, 2), y0, round(x1 + dx, 2), y1],
        src,
        face=face,
        text=t,
        size_mm=round(y1 - y0, 2),
        color=k.pop("color", WHITE),
        **k,
    )


def ruled(x0, y0, x1, y1, mm, src="M12", dx=0.0, color=WHITE, face="top", **k):
    P.print(
        "printed_line",
        [
            round(min(x0, x1) + dx - (mm / 2 if x0 == x1 else 0), 2),
            round(min(y0, y1) - (mm / 2 if y0 == y1 else 0), 2),
            round(max(x0, x1) + dx + (mm / 2 if x0 == x1 else 0), 2),
            round(max(y0, y1) + (mm / 2 if y0 == y1 else 0), 2),
        ],
        src,
        face=face,
        points=[[round(x0 + dx, 2), y0], [round(x1 + dx, 2), y1]],
        line_mm=mm,
        color=color,
        **k,
    )


def path(points, mm, src="M12", dx=0.0, color=WHITE, face="top", **k):
    q = [[round(x + dx, 2), y] for x, y in points]
    P.print(
        "printed_lines",
        [min(a for a, _ in q), min(b for _, b in q), max(a for a, _ in q), max(b for _, b in q)],
        src,
        face=face,
        points=q,
        line_mm=mm,
        color=color,
        **k,
    )


def field(f, src="M12", dx=0.0, color=GREY, face="top", **k):
    P.print(
        "printed_box",
        [round(f.x0 + dx, 2), f.y0, round(f.x1 + dx, 2), f.y1],
        src,
        face=face,
        color=color,
        corner_r=k.pop("corner_r", 0.4),
        **k,
    )


def dots(cx, cy, src, dx=0.0, skip=(), dash=True, n=range(-120, 121, 30)):
    P.print(
        "printed_dots",
        [round(cx + dx - 10.5, 2), round(cy - 10.5, 2), round(cx + dx + 10.5, 2), round(cy + 10.5, 2)],
        src,
        centre=[round(cx + dx, 2), cy],
        r_mm=9.8,
        dot_mm=1.0,
        angles_deg=[a for a in n if a not in skip],
        end_dashes=dict(angles_deg=[-150, 150], r0=7.8, r1=10.5, w=0.5) if dash else None,
        color=WHITE,
        note="angles from the rear edge, clockwise",
    )


JX, JY = 116.21, 162.99


def bow(dx, r_outer, arcs, color=WHITE, **k):
    P.print(
        "printed_arc",
        [round(JX + dx - r_outer, 2), round(JY - r_outer, 2), round(JX + dx + r_outer, 2), round(JY + r_outer, 2)],
        "M12",
        centre=[round(JX + dx, 2), JY],
        r_outer=r_outer,
        arcs=arcs,
        color=color,
        **k,
    )


WORDS1 = [
    ("1", 56.70, 7.42, 57.72, 9.85),
    ("2", 95.77, 7.37, 97.44, 9.85),
    ("3", 134.88, 7.37, 136.59, 9.90),
    ("BEATS", 169.59, 7.29, 180.41, 9.90),
    ("JOG", 200.79, 56.05, 207.69, 58.66),
    ("MODE", 209.11, 56.05, 219.16, 58.66),
    ("NEEDLE SEARCH", 45.95, 77.94, 74.13, 80.55),
    ("KEY", 198.19, 78.19, 205.03, 80.67),
    ("LOCK", 197.14, 81.61, 206.41, 84.22),
    ("TEMPO", 211.51, 78.13, 223.61, 80.74),
    ("RESET", 212.16, 81.61, 223.16, 84.22),
    ("GRID", 18.06, 82.95, 26.32, 85.56),
    ("SLIP", 175.70, 84.76, 182.99, 87.37),
    ("ADJUST", 15.67, 89.55, 29.15, 92.16),
    ("TEMPO", 204.06, 105.40, 216.17, 108.01),
    ("SLIDE", 17.41, 109.55, 27.08, 112.16),
    ("0", 196.94, 161.73, 198.62, 164.25),
    ("+", 195.24, 211.74, 197.73, 214.24),
    ("+", 172.61, 226.52, 175.02, 228.94),
    ("REV", 54.82, 230.50, 61.51, 232.99),
    ("FWD", 170.22, 230.10, 177.87, 232.59),
    ("PAD", 107.13, 246.60, 113.86, 249.09),
    ("MODE", 115.20, 246.54, 125.25, 249.15),
    ("LOOP", 202.05, 246.54, 211.25, 249.15),
    ("VELOCITY", 158.45, 263.95, 171.93, 266.03),
    ("PLAY/PAUSE", 8.67, 297.54, 30.72, 300.15),
    ("PARAMETER1", 195.39, 308.00, 217.78, 310.48),
]
FIELDS = [
    ("F2096", [("FX SELECT", 50.05, 49.60, 65.02, 51.69)]),
    ("F2097", [("FX SELECT", 89.17, 49.60, 104.14, 51.69)]),
    ("F2095", [("FX SELECT", 128.30, 49.60, 143.27, 51.69)]),
    ("F2098", [("FX MODE", 168.61, 49.61, 181.26, 51.69)]),
    ("F282", [("REVERSE", 16.12, 74.97, 28.49, 77.06)]),
    ("F2386", [("TEMPO RANGE", 200.07, 94.62, 220.20, 96.70)]),
    ("F291", [("SET", 19.30, 102.52, 25.21, 104.87)]),
    ("F290", [("CLEAR", 17.02, 122.49, 27.21, 124.84)]),
    ("F2008", [("1", 67.58, 260.05, 68.41, 262.00)]),
    ("F2011", [("2", 99.50, 260.01, 100.83, 262.00)]),
    ("F2010", [("3", 131.53, 260.00, 132.91, 262.03)]),
    ("F2005", [("4", 163.15, 260.05, 164.54, 261.99)]),
    ("F2012", [("LOOP ACTIVE", 197.61, 259.94, 215.73, 262.05)]),
    (
        "F2016",
        [
            ("◄", 193.99, 279.97, 195.92, 281.52),
            ("LOOP SHIFT", 198.72, 279.71, 214.89, 281.80),
            ("►", 217.45, 279.97, 219.39, 281.52),
        ],
    ),
    ("F300", [("STUTTER", 33.07, 297.79, 45.49, 299.88)]),
    ("F2003", [("SLOT", 195.08, 298.25, 202.12, 300.33), ("SELECT", 193.48, 300.88, 203.94, 302.97)]),
    ("F2007", [("RELOOP", 209.70, 298.25, 219.66, 300.33), ("/EXIT", 211.10, 300.88, 217.69, 302.97)]),
    (
        "F2009",
        [
            ("◄", 193.99, 321.21, 195.92, 322.76),
            ("PARAMETER2", 197.52, 321.01, 216.04, 322.99),
            ("►", 217.45, 321.21, 219.39, 322.76),
        ],
    ),
]
KEYS1 = [
    ("ON", 54.57, 42.85, 59.35, 45.46, RED),
    ("ON", 93.70, 42.85, 98.48, 45.46, RED),
    ("ON", 132.84, 42.85, 137.61, 45.46, RED),
    ("TAP", 171.67, 43.12, 178.00, 45.60, RED),
    ("CENSOR", 17.45, 65.36, 26.96, 67.45, "#5a1418"),
    ("VINYL", 205.81, 65.22, 214.72, 67.70, "#5a1418"),
    ("SHIFT", 17.89, 205.57, 26.62, 207.94, INK),
    ("HOT CUE", 60.82, 253.19, 75.71, 255.80, "#8fe9ff"),
    ("ROLL", 95.95, 253.18, 104.71, 255.79, "#8fe9ff"),
    ("SLICER", 126.10, 253.19, 138.24, 255.80, "#8fe9ff"),
    ("SAMPLER", 158.60, 253.19, 172.84, 255.80, "#8fe9ff"),
    ("·", 156.46, 254.20, 157.16, 254.90, "#8fe9ff"),
    ("AUTO", 196.61, 253.24, 206.20, 255.85, RED),
    ("LOOP", 207.59, 253.24, 216.79, 255.85, RED),
    ("1/2X", 195.03, 272.93, 202.34, 275.54, RED),
    ("2X", 212.59, 273.00, 216.84, 275.48, RED),
    ("IN", 197.21, 291.49, 200.17, 293.98, RED),
    ("OUT", 211.16, 291.43, 218.21, 294.04, RED),
    ("◄", 197.05, 314.41, 199.72, 316.55, RED),
    ("►", 213.65, 314.41, 216.32, 316.55, RED),
]
for dx in (0.0, float(DX)):
    left = dx == 0
    for w in WORDS1:
        say(*w, dx=dx)
    ruled(207.95, 83.15, 209.80, 79.25, 0.55, dx=dx, note="slash between KEY LOCK and TEMPO RESET")
    P.print(
        "printed_dots",
        [round(201.17 + dx, 2), 76.02, round(201.87 + dx, 2), 76.72],
        "M12",
        points=[[round(201.52 + dx, 2), 76.37]],
        dot_mm=0.7,
        color=WHITE,
        note="press once: key lock",
    )
    ruled(215.91, 76.37, 218.91, 76.37, 0.7, dx=dx, note="press long: tempo reset")
    ruled(155.22, 264.99, 157.55, 264.99, 0.5, dx=dx, note="press long: velocity")
    ruled(195.24, 112.99, 197.73, 112.99, 0.5, dx=dx, note="minus")
    ruled(57.16, 228.25, 59.37, 228.25, 0.4, dx=dx, note="minus")
    for f, words in FIELDS:
        field(T[f], dx=dx, note="grey field, second use of the key with SHIFT")
        for w in words:
            say(*w, dx=dx, color=INK)
    for t, *b, c in KEYS1:
        say(t, *b, dx=dx, color=c, level=1.5, note="letters of the key")
    P.print(
        "printed_box",
        [round(17.0 + dx, 2), 205.1, round(26.6 + dx, 2), 208.5],
        "TOP",
        color="#b9b9b9",
        corner_r=0.2,
        level=1.49,
        note="light field on the SHIFT key",
    )
    for y in (96.77, 116.77):
        ruled(20.2, y, 24.2, y, 1.0, dx=dx, color="#ff6a5e", level=1.5, note="light bar of the key")
    ruled(208.19, 89.16, 212.19, 89.16, 1.0, dx=dx, color="#ff6a5e", level=1.5, note="light bar of the key")
    d1, d3 = ("1", "3") if left else ("2", "4")
    say(
        d1,
        *((20.99, 142.10, 22.63, 145.99) if left else (20.85, 142.05, 23.52, 146.02)),
        src="M12" if left else "TOP",
        dx=dx,
        color="#59d4ff",
        level=1.2,
        note="figure of the key",
    )
    say(
        d3,
        *((20.78, 180.02, 23.52, 184.06) if left else (20.72, 180.10, 23.50, 183.99)),
        src="M12" if left else "TOP",
        dx=dx,
        color="#ffffff",
        level=1.2,
        note="figure of the key",
    )
    say("DUAL", 17.87, 159.91, 26.87, 162.45, dx=dx, color="#59d4ff", level=1.2)
    say("DECK", 17.57, 163.64, 26.89, 166.25, dx=dx, color="#ffffff", level=1.2)
    say("SYNC", 20.90, 240.96, 30.52, 243.76, dx=dx, color="#f0323c", level=1.55)
    say("CUE", 21.39, 274.85, 30.03, 278.21, dx=dx, color="#ff9a1e", level=1.55)
    say("►/II", 20.54, 315.71, 30.90, 318.86, dx=dx, color="#a8d400", level=1.55, note="play and pause sign")
    P.print(
        "printed_box",
        [round(22.70 + dx, 2), 282.98, round(28.70 + dx, 2), 285.98],
        "M12",
        color=INK,
        corner_r=0.2,
        level=1.55,
        note="black field on the CUE key",
    )
    say("|◄", 24.21, 283.48, 27.18, 285.49, dx=dx, color="#e8e8e8", level=1.56, note="back to the start sign")
    for x in (57.52, 96.65, 135.77):
        dots(x, 21.65, "M12", dx)
    dots(174.90, 21.65, "M12", dx, dash=False, n=range(0, 360, 30))
    for x, y0, y1 in ((57.49, 31.17, 39.15), (96.62, 31.17, 39.15), (135.75, 31.17, 39.15), (174.88, 33.47, 39.15)):
        ruled(x, y0, x, y1, 0.5, dx=dx, color=GREY)
    for x0, x1 in ((72.50, 81.63), (111.63, 120.76), (150.76, 159.89)):
        ruled(x0, 44.16, x1, 44.16, 0.5, dx=dx, color=GREY)
    path(
        [(15.08, 84.27), (13.59, 84.27), (12.09, 85.77), (12.09, 122.20), (13.59, 123.70), (14.58, 123.70)],
        0.4,
        dx=dx,
        color=GREY,
        note="bracket round the GRID keys, corners 1.5 mm",
    )
    path(
        [(29.32, 84.27), (30.82, 84.27), (32.32, 85.77), (32.32, 122.20), (30.82, 123.70), (29.82, 123.70)],
        0.4,
        dx=dx,
        color=GREY,
        note="bracket round the GRID keys, corners 1.5 mm",
    )
    for x0, x1 in ((54.5, 105.5), (127.0, 178.5)):
        ruled(x0, 247.8, x1, 247.8, 0.5, dx=dx)
    path(
        [(200.25, 247.84), (191.94, 247.84), (190.44, 249.34), (190.44, 297.53), (191.94, 299.03), (192.19, 299.03)],
        0.5,
        dx=dx,
        color=REDP,
        note="red frame of the loop keys, corners 1.5 mm",
    )
    path(
        [(212.78, 247.84), (221.44, 247.84), (222.94, 249.34), (222.94, 297.78), (221.44, 299.28), (221.19, 299.28)],
        0.5,
        dx=dx,
        color=REDP,
        note="red frame of the loop keys, corners 1.5 mm",
    )
    ruled(205.19, 299.28, 208.19, 299.28, 0.5, dx=dx, color=REDP)
    ruled(180.19, 315.48, 190.69, 315.48, 0.5, dx=dx, color=GREY, note="from the pads to the parameter keys")
    # tempo scale
    for i in range(21):
        for a, b in ((200.0, 208.5), (211.7, 220.0)):
            ruled(a, 113.0 + 5 * i, b, 113.0 + 5 * i, 1.0 if i in (0, 10, 20) else 0.5, dx=dx)
    # letters and arrows round the jog
    bow(dx, 84.97, [dict(a0=-46.6, a1=-33.3, w0=3.25, w1=3.25)], GREY, note="grey field SKIP")
    P.print(
        "printed_arc_text",
        [round(JX + dx - 60, 2), 94.0, round(JX + dx - 45, 2), 106.0],
        "M12",
        text="SKIP",
        centre=[round(JX + dx, 2), JY],
        r_mm=82.25,
        from_deg=-43.0,
        to_deg=-37.8,
        size_mm=2.0,
        color=INK,
    )
    for a, t in ((-44.4, "-"), (-36.2, "+")):
        P.print(
            "printed_arc_text",
            [round(JX + dx - 60, 2), 94.0, round(JX + dx - 45, 2), 106.0],
            "M12",
            text=t,
            centre=[round(JX + dx, 2), JY],
            r_mm=82.25,
            from_deg=a - 0.5,
            to_deg=a + 0.5,
            size_mm=2.0,
            color=INK,
        )
    bow(dx, 81.72, [dict(a0=-54, a1=-26, w0=0.5, w1=0.5)], note="line under SKIP")
    bow(dx, 82.47, [dict(a0=-53.9, a1=-50.5, w0=0.1, w1=1.25)], note="arrow head")
    bow(dx, 82.47, [dict(a0=-29.5, a1=-26.1, w0=1.25, w1=0.1)], note="arrow head")
    bow(
        dx, 82.02, [dict(a0=-148.5, a1=-135, w0=0.5, w1=0.5), dict(a0=135, a1=148.5, w0=0.5, w1=0.5)], note="lines of REV and FWD"
    )
    bow(dx, 83.0, [dict(a0=-148.4, a1=-145, w0=0.1, w1=1.6)], note="arrow head")
    bow(dx, 83.0, [dict(a0=145, a1=148.4, w0=1.6, w1=0.1)], note="arrow head")
    # needle strip: marks on the sunk panel
    for i in range(31):
        ruled(
            round(57.51 + 3.913 * i, 2),
            63.17,
            round(57.51 + 3.913 * i, 2),
            66.92,
            0.4,
            "M12+TOP",
            dx=dx,
            level=STRIP,
            note="place on the photo: 1.35 mm nearer the rear than drawn",
        )
    for x in (52.79, 179.62):
        path(
            [(x - 0.85, 67.45), (x, 62.75), (x + 0.85, 67.45), (x - 0.85, 67.45)],
            0.35,
            "M12+TOP",
            dx=dx,
            level=STRIP,
            note="solid white wedge, point to the rear",
        )
    # jog display print
    for r0, r1 in ((9.0, 10.5), (12.5, 13.5)):
        bow(
            dx,
            r1,
            [
                dict(
                    a0=30 * k + 3.2 + (3.4 if k % 3 == 0 else 0),
                    a1=30 * k + 26.8 - (3.4 if k % 3 == 2 else 0),
                    w0=r1 - r0,
                    w1=r1 - r0,
                )
                for k in range(12)
            ],
            "#8f8f90",
            level=15.0,
            note="12 printed arcs, wide gaps at 0, 90, 180 and 270 degrees",
        )
    bow(dx, 26.94, [dict(a0=0, a1=360, w0=0.6, w1=0.6)], "#3a3a3c", level=15.0, note="thin ring line on the window")
say("PANEL", 16.80, 32.09, 27.79, 34.57)
say("SELECT", 15.83, 35.75, 28.85, 38.36)
path(
    [(201.4, 40.66), (220.49, 40.66), (220.49, 47.66), (201.4, 47.66), (198.39, 44.16), (201.4, 40.66)],
    0.5,
    color=REDP,
    note="red arrow round FX1, points to the left deck",
)
say("FX1", 206.09, 42.43, 213.74, 45.91)
path(
    [(443.2, 40.6), (462.2, 40.6), (465.2, 44.0), (462.2, 47.4), (443.2, 47.4), (443.2, 40.6)],
    0.5,
    "TOP",
    color=REDP,
    note="red arrow round FX2, points to the right deck",
)
say("FX2", 448.5, 42.4, 457.5, 45.9, "TOP")
P.print(
    "printed_icon",
    [76.17, 4.89, 81.06, 9.55],
    "M12",
    icon="standby sign",
    color=GREY,
    note="shows where the power key is on the rear wall",
)
path([(83.70, 6.97), (89.51, 6.97), (89.51, 3.80)], 0.6, color=GREY, note="pointer to the rear wall")
P.print(
    "printed_dot_field",
    T["F2094"].rect,
    "M12",
    dot_mm=photo(0.35, "TOP", "dots of the field", 0.1),
    pitch_mm=photo(1.0, "TOP", "dots of the field", 0.05),
    color=GREY,
    note="fine dots behind PANEL SELECT; free round the words and the key",
)
P.print(
    "printed_dot_field",
    X["F472"].rect,
    "M14",
    dot_mm=photo(0.35, "TOP", "dots of the field", 0.1),
    pitch_mm=photo(1.0, "TOP", "dots of the field", 0.05),
    color=GREY,
    note="fine dots behind the master section; free round words, knobs, meters and scales",
)
P.brand([619.5, 231.5, 654.0, 239.5], "TOP", "software partner logo on the right deck")
P.brand([307.8, 277.8, 357.5, 285.2], "TOP", "maker logo in the middle of the mixer")
P.brand([400.0, 328.4, 426.5, 333.5], "TOP", "product name in white letters: write the neutral name of your model here")

mw = lambda t, *b, **k: say(t, *b, src=k.pop("src", "M14"), **k)
for x, y0, y1, mm, c in (
    (229.66, 8.47, 333.38, 1.0, WHITE),
    (434.34, 8.47, 333.38, 1.0, WHITE),
    (270.65, 14.18, 166.5, 0.5, GREY),
    (270.65, 177.4, 214.04, 0.5, GREY),
    (393.65, 14.18, 166.5, 0.5, GREY),
    (393.65, 177.4, 214.04, 0.5, GREY),
    (270.65, 266.04, 299.29, 0.5, GREY),
    (393.65, 266.04, 299.29, 0.5, GREY),
    (310.50, 8.47, 266.04, 0.5, GREY),
    (353.50, 8.47, 266.04, 0.5, GREY),
):
    ruled(x, y0, x, y1, mm, "M14", color=c)
SUBS = {
    3: ("TRACK#", 244.47, 23.11, 255.74, 25.20, "F208"),
    1: ("BPM", 288.22, 23.16, 294.06, 25.15, "F207"),
    2: ("SONG", 368.94, 23.06, 376.71, 25.15, "F210"),
    4: ("ARTIST", 409.18, 23.11, 418.84, 25.20, "F209"),
}
DIG = {
    3: (248.64, 206.00, 251.38, 210.04),
    1: (289.94, 206.11, 291.59, 210.00),
    2: (371.61, 206.07, 374.28, 210.04),
    4: (412.51, 206.15, 415.29, 210.04),
}
TAPS, STARTS = {3: "F205", 1: "F198", 2: "F204", 4: "F206"}, {3: "F203", 1: "F211", 2: "F212", 4: "F213"}
for c, x, *_ in CH:
    o = {3: 0.0, 1: 41.0, 2: 123.0, 4: 164.0}[c]
    lx = {3: 245.66, 1: 286.65, 2: 368.65, 4: 409.65}[c]
    mw(
        "LOAD",
        lx,
        16.35,
        round(lx + 9.06, 2),
        18.95,
        color="#ffffff" if c > 2 else "#8fe9ff",
        level=1.5,
        note="letters of the key",
    )
    t, *b, f = SUBS[c]
    field(X[f], "M14", note="grey field, second use of the key with SHIFT")
    mw(t, *b, color=INK)
    mw("INST. DOUBLES", 241.0, 10.3, 261.7, 12.6, src="TOP", dx=o)
    P.print(
        "printed_dots",
        [round(237.6 + o, 2), 11.2, round(239.8 + o, 2), 12.0],
        "TOP",
        points=[[round(238.0 + o, 2), 11.6], [round(239.4 + o, 2), 11.6]],
        dot_mm=0.7,
        color=WHITE,
        note="press twice",
    )
    mw("FX", round(247.93 + o, 2), 30.68, round(252.17 + o, 2), 33.16)
    mw("1", round(241.39 + o, 2), 36.69, round(242.62 + o, 2), 39.61, color=RED, level=1.5)
    mw("2", round(257.00 + o, 2), 36.66, round(259.00 + o, 2), 39.64, color=RED, level=1.5)
    mw("TRIM", round(245.88 + o, 2), 45.93, round(254.15 + o, 2), 48.42)
    dots(x, 59.90, "M14")
    mw("-∞", round(240.30 + o, 2), 69.57, round(245.31 + o, 2), 71.57)
    mw("+9", round(254.88 + o, 2), 69.51, round(258.69 + o, 2), 71.53)
    for t, y, tb in (
        ("HI", 87.91, (248.53, 73.72, 251.48, 76.21)),
        ("MID", 115.90, (246.96, 101.72, 253.05, 104.20)),
        ("LOW", 143.90, (246.22, 129.66, 253.75, 132.27)),
    ):
        mw(t, round(tb[0] + o, 2), tb[1], round(tb[2] + o, 2), tb[3])
        dots(x, y, "M14", skip=(0,))
        ruled(x, round(y - 10.9, 2), x, round(y - 7.9, 2), 0.5, "M14", note="middle mark")
        mw("-26", round(239.19 + o, 2), round(y + 10.17, 2), round(244.35 + o, 2), round(y + 12.19, 2))
        mw("+6", round(255.38 + o, 2), round(y + 10.19, 2), round(259.21 + o, 2), round(y + 12.22, 2))
    mw("FILTER", round(244.66 + o, 2), 157.91, round(256.00 + o, 2), 160.39)
    mw("LPF", round(238.29 + o, 2), 181.22, round(243.09 + o, 2), 183.20)
    mw("HPF", round(256.52 + o, 2), 181.22, round(261.74 + o, 2), 183.20)
    P.print(
        "printed_arc",
        [round(x - 9.9, 2), 162.0, round(x + 9.9, 2), 181.8],
        "M14",
        centre=[x, 171.90],
        r_outer=9.85,
        arcs=[dict(a0=-147.8, a1=-1, w0=1.49, w1=0.58), dict(a0=1, a1=147.8, w0=0.58, w1=1.49)],
        color=REDP,
        note="red, grows wider from the middle to both ends",
    )
    if c > 2:
        o4 = 0.0 if c == 3 else 164.0
        P.print(
            "printed_icon",
            [round(237.18 + o4, 2), 186.67, round(240.45 + o4, 2), 189.97],
            "M14",
            icon="sun: the key blinks",
            color=WHITE,
        )
        mw("MIC TALK OVER", round(241.2 + o4, 2), 187.0, round(262.83 + o4, 2), 189.6)
    mw("CUE", round(246.31 + o, 2), 192.69, round(253.26 + o, 2), 195.30, color=RED, level=1.5, note="letters of the key")
    field(X[TAPS[c]], "M14", note="grey field, second use of the key with SHIFT")
    mw("TAP", round(247.43 + o, 2), 199.56, round(252.65 + o, 2), 201.55, color=INK)
    mw(str(c), *DIG[c])
    P.print(
        "printed_box",
        [round(236.85 + o, 2), 206.9, round(245.9 + o, 2), 209.0],
        "M14",
        color=WHITE,
        corner_r=0.5,
        note="white bar beside the channel number",
    )
    P.print(
        "printed_box",
        [round(253.6 + o, 2), 206.9, round(262.75 + o, 2), 209.0],
        "M14",
        color=WHITE,
        corner_r=0.5,
        note="white bar beside the channel number",
    )
    sx = float(X[_[5]].x) if len(_) > 5 else x
    for i in range(11):
        for a, b in ((-13.1, -1.6), (1.4, 12.9)):
            ruled(round(x + a, 2), 217.5 + 4.5 * i, round(x + b, 2), 217.5 + 4.5 * i, 1.0 if i in (0, 10) else 0.5, "M14")
    field(X[STARTS[c]], "M14", note="grey field, second use of the fader with SHIFT")
    mw("CH FADER START", round(238.34 + o, 2), 271.42, round(261.83 + o, 2), 273.51, color=INK)
    for s in (-1, 1):
        path(
            [(round(x + s * 6.75, 2), 295.8), (round(x + s * 6.75, 2), 294.95), (round(x + s * 3.75, 2), 294.95)],
            0.5,
            "M14",
            note="bracket over A THRU B",
        )
    P.print(
        "printed_dots",
        [round(x - 2.5, 2), 294.4, round(x + 2.5, 2), 295.4],
        "M14",
        points=[[round(x + d, 2), 294.95] for d in (-2, 0, 2)],
        dot_mm=1.0,
        color=WHITE,
        note="three places of the switch",
    )
    for t, a, b in (("A", 242.64, 244.54), ("THRU", 246.23, 253.62), ("B", 255.80, 257.43)):
        mw(t, round(a + o, 2), 297.32, round(b + o, 2), 299.33)
for x0 in (270.6, 393.6):
    for i in range(11):
        t = str(10 - i)
        w = (2.83 if i == 0 else 0.84 if t == "1" else 1.38) / 2
        mw(
            t,
            round(x0 - w - (0.15 if i == 0 else 0), 2),
            round(216.51 + 4.5 * i, 2),
            round(x0 + w - (0.15 if i == 0 else 0), 2),
            round(218.55 + 4.5 * i, 2),
            color=GREY,
        )
mw("BACK", 317.35, 30.51, 326.73, 33.12)
mw("LOAD", 330.96, 30.52, 337.9, 33.10)
mw("PREPARE", 338.9, 30.52, 350.79, 33.10)
for f, t, *b in (("F194", "VIEW", 318.47, 43.74, 325.51, 45.73), ("F195", "AREA", 338.18, 43.74, 345.71, 45.73)):
    field(X[f], "M14", note="grey field, second use of the key with SHIFT")
    mw(t, *b, color=INK)
dots(332.0, 59.90, "M14", skip=(60, 90, 120))
P.print(
    "printed_arc",
    [340.3, 54.5, 342.6, 65.3],
    "M14",
    centre=[332.0, 59.90],
    r_outer=10.1,
    arcs=[dict(a0=60, a1=120, w0=0.6, w1=0.6)],
    color=WHITE,
    note="bracket in place of the last three dots",
)
for a in (60, 90, 120):
    ruled(
        round(332 + 8.3 * math.sin(math.radians(a)), 2),
        round(59.9 - 8.3 * math.cos(math.radians(a)), 2),
        round(332 + 10.0 * math.sin(math.radians(a)), 2),
        round(59.9 - 10.0 * math.cos(math.radians(a)), 2),
        0.5,
        "M14",
        note="ends and middle of the bracket",
    )
dots(332.0, 143.90, "M14", skip=(0,))
ruled(332.0, 133.0, 332.0, 136.0, 0.5, "M14", note="middle mark")
dots(332.0, 171.70, "M14")
for t, *b in (
    ("MASTER", 319.62, 74.16, 333.61, 76.77),
    ("LEVEL", 334.92, 74.22, 345.18, 76.71),
    ("-∞", 322.30, 69.57, 327.30, 71.57),
    ("0", 337.93, 69.54, 339.27, 71.57),
    ("4", 331.16, 89.75, 332.54, 91.69),
    ("0", 331.28, 97.06, 332.63, 99.08),
    ("-6", 330.23, 103.82, 333.48, 105.84),
    ("-18", 329.43, 110.81, 333.99, 112.83),
    ("L", 324.52, 117.29, 325.87, 119.27),
    ("dB", 330.14, 117.29, 333.58, 119.31),
    ("R", 338.36, 117.29, 340.04, 119.28),
    ("BOOTH", 317.86, 124.78, 329.71, 127.39),
    ("MONITOR", 331.29, 124.78, 347.35, 127.39),
    ("LEVEL", 326.93, 129.72, 337.39, 132.20),
    ("-∞", 322.30, 153.56, 327.30, 155.55),
    ("0", 337.93, 153.53, 339.27, 155.55),
    ("HEADPHONES", 317.48, 157.78, 341.2, 160.39),
    ("MIX", 342.4, 157.78, 348.13, 160.39),
    ("CUE", 320.48, 181.16, 326.04, 183.25),
    ("MASTER", 335.18, 181.16, 346.37, 183.25),
    ("SAMPLER", 316.26, 206.74, 331.6, 209.35),
    ("VOLUME", 332.7, 206.74, 348.10, 209.35),
    ("CROSS", 313.25, 296.94, 325.08, 299.55),
    ("FADER ASSIGN", 326.44, 296.94, 351.27, 299.55),
):
    mw(t, *b)
mw("OVER", 328.30, 82.76, 335.64, 84.85, color="#e03038")
mw("MASTER", 320.83, 192.69, 334.82, 195.30, color=RED, level=1.5)
mw("CUE", 336.19, 192.69, 343.14, 195.30, color=RED, level=1.5)
for i in range(6):
    for a, b in ((318.9, 330.4), (333.4, 344.9)):
        ruled(
            a, 217.5 + 9 * i, b, 217.5 + 9 * i, 1.0 if i in (0, 5) else 0.5, "M14+TOP", color=WHITE if i in (0, 5) else "#a02c38"
        )
mw("PERFORMANCE", 236.7, 326.6, 263.4, 329.2, src="TOP")
mw("DJ CONTROLLER", 235.5, 330.7, 264.4, 333.3, src="TOP")
P.print(
    "recess",
    [306.0, 318.98, 358.0, 321.98],
    "M14",
    depth_mm=est(15, "open slot in the crossfader plate", 10),
    note="slot of the crossfader; it is cut in the crossfader plate",
)
for x, mm in ((310.5, 1.0), (321.25, 0.5), (332.0, 1.0), (342.75, 0.5), (353.5, 1.0)):
    for a, b in ((307.58, 318.85), (322.1, 333.38)):
        ruled(x, a, x, b, mm, "M14", level=0.02, note="on the crossfader plate")
path([(288.8, 318.7), (287.2, 320.49), (288.8, 322.3)], 0.55, "M14", level=0.02, note="on the crossfader plate")
mw("A", 291.27, 318.51, 295.07, 322.49, level=0.02)
mw("B", 369.50, 318.51, 372.76, 322.49, level=0.02)
path([(374.95, 318.7), (376.55, 320.49), (374.95, 322.3)], 0.55, "M14", level=0.02, note="on the crossfader plate")

# ---- printing on the front wall (x, z) ---------------------------------------------------------------------------------------
fw = lambda t, *b, **k: say(t, *b, src="WFRONT", face="front", **k)
for t, *b in (
    ("HEADPHONES", 159.4, 21.7, 182.9, 24.3),
    ("LEVEL", 201.7, 36.7, 212.2, 39.2),
    ("-∞", 193.3, 9.7, 198.3, 11.7),
    ("0", 215.3, 9.7, 216.7, 11.7),
    ("CH3", 245.9, 36.6, 253.9, 39.8),
    ("CH1", 287.0, 36.6, 294.3, 39.8),
    ("INPUT SELECT", 320.2, 36.9, 344.4, 39.4),
    ("CH2", 368.7, 36.6, 376.7, 39.8),
    ("CH4", 409.4, 36.6, 417.5, 39.8),
    ("CROSS F. CURVE", 443.2, 36.7, 471.3, 39.3),
    ("TOUCH SENSOR LEVEL", 490.1, 36.7, 529.2, 39.3),
    ("LEFT", 496.5, 30.5, 503.0, 32.6),
    ("RIGHT", 515.4, 30.5, 523.7, 32.6),
    ("MIN", 491.6, 15.3, 496.6, 17.2),
    ("MAX", 502.3, 15.3, 508.5, 17.2),
    ("MIN", 511.6, 15.3, 516.6, 17.2),
    ("MAX", 522.3, 15.3, 528.5, 17.2),
):
    fw(t, *b)
P.print("printed_icon", [126.1, 28.7, 130.6, 34.0], "WFRONT", face="front", icon="headphones", color=WHITE)
for a, b in ((123.7, 133.0), (149.0, 158.2), (184.0, 193.0)):
    ruled(a, 23.0, b, 23.0, 0.5, "WFRONT", face="front")
for a, b in ((236.2, 244.5), (255.6, 285.6), (296.0, 317.0), (347.0, 367.3), (378.1, 407.9), (419.0, 427.9)):
    ruled(a, 38.15, b, 38.15, 0.5, "WFRONT", face="front")
for x, words in (
    (250.0, (("PC", 241.2, 245.0), ("MIC1", 247.0, 253.1), ("CD", 255.1, 258.8))),
    (291.0, (("PC", 280.8, 284.6), ("PHONO", 286.0, 295.6), ("LINE", 296.9, 302.8))),
    (373.0, (("PC", 362.8, 366.6), ("PHONO", 368.0, 377.6), ("LINE", 378.9, 384.8))),
    (414.0, (("PC", 405.2, 409.0), ("MIC2", 411.0, 417.1), ("CD", 419.1, 422.8))),
):
    for t, a, b in words:
        fw(t, a, 32.0, b, 34.1)
    for s in (-1, 1):
        path(
            [(round(x + s * 6.75, 2), 31.0), (round(x + s * 6.75, 2), 30.2), (round(x + s * 3.75, 2), 30.2)],
            0.45,
            "WFRONT",
            face="front",
            note="bracket under the three names",
        )
    P.print(
        "printed_dots",
        [round(x - 2.5, 2), 29.7, round(x + 2.5, 2), 30.7],
        "WFRONT",
        face="front",
        points=[[round(x + d, 2), 30.2] for d in (-2, 0, 2)],
        dot_mm=0.8,
        color=WHITE,
        note="three places of the switch",
    )
for cx, r0, r1, a in ((206.8, 11.75, 13.65, 30), (457.5, 11.75, 13.65, 30), (499.6, 3.8, 5.4, 30), (519.6, 3.8, 5.4, 30)):
    for s in (-1, 1):
        ruled(
            round(cx + s * r0 * math.sin(math.radians(a)), 2),
            round(23 - r0 * math.cos(math.radians(a)), 2),
            round(cx + s * r1 * math.sin(math.radians(a)), 2),
            round(23 - r1 * math.cos(math.radians(a)), 2),
            0.5,
            "WFRONT",
            face="front",
            note="end mark of the knob",
        )
path(
    [(445.5, 9.8), (446.3, 9.8), (448.1, 11.6), (448.9, 11.6)],
    0.35,
    "WFRONT",
    face="front",
    note="sign of the soft curve, two crossing lines",
)
path(
    [(445.5, 11.6), (446.3, 11.6), (448.1, 9.8), (448.9, 9.8)],
    0.35,
    "WFRONT",
    face="front",
    note="sign of the soft curve, two crossing lines",
)
path([(465.7, 11.6), (469.1, 11.6)], 0.35, "WFRONT", face="front", note="sign of the sharp curve")
path([(465.9, 9.8), (466.7, 11.6)], 0.35, "WFRONT", face="front", note="sign of the sharp curve")
path([(468.9, 9.8), (468.1, 11.6)], 0.35, "WFRONT", face="front", note="sign of the sharp curve")
P.brand([28.6, 17.4, 93.5, 32.8], "WFRONT", "software partner logo", face="front")
P.brand([543.0, 17.4, 645.9, 32.6], "WFRONT", "maker logo", face="front")

# ---- printing on the rear wall (x, z) ----------------------------------------------------------------------------------------
rw = lambda t, *b, **k: say(t, *b, src="WREAR+REAR", face="rear", **k)


def group(x0, x1, inner):
    """white field with round upper corners, black windows in it: headers with dark letters on the white band"""
    P.print(
        "printed_box",
        [x0, 9.45, x1, 41.95],
        "WREAR+REAR",
        face="rear",
        color=WHITE,
        corner_r=1.6,
        note="white band and lines round the sockets; the lower corners are square",
    )
    for a, b in inner:
        P.print(
            "printed_fill",
            [a, 9.9, b, 37.0],
            "WREAR+REAR",
            face="rear",
            color="#141415",
            corner_r=0.1,
            note="panel colour inside the lines",
        )


group(194.8, 311.9, ((195.3, 270.2), (270.8, 311.3)))
group(352.2, 453.5, ((352.8, 393.2), (393.8, 453.0)))
group(476.0, 626.0, ((476.4, 513.6), (514.1, 549.9), (550.4, 625.7)))
for x in (270.5, 393.5, 513.85, 550.15):
    P.print(
        "printed_fill",
        [round(x - 0.45, 2), 40.3, round(x + 0.45, 2), 41.95],
        "REAR",
        face="rear",
        color="#141415",
        corner_r=0.3,
        note="dark notch where two headers meet",
    )
for t, *b in (
    ("CH3", 229.4, 37.9, 237.4, 41.1),
    ("CH1", 287.6, 37.9, 294.9, 41.1),
    ("CH2", 369.0, 37.9, 377.0, 41.1),
    ("CH4", 419.3, 37.9, 427.3, 41.1),
    ("BOOTH OUT", 484.7, 37.9, 505.0, 40.6),
    ("MASTER OUT2", 519.6, 37.9, 544.0, 40.6),
    ("MASTER OUT1", 583.8, 37.9, 607.7, 40.6),
):
    rw(t, *b, color=INK)
for t, *b in (
    ("MIC1", 226.1, 32.2, 233.8, 34.8),
    ("CD", 248.0, 32.2, 252.7, 34.8),
    ("PHONO/LINE", 280.1, 32.2, 301.6, 34.8),
    ("PHONO/LINE", 362.1, 32.2, 383.6, 34.8),
    ("CD", 412.0, 32.2, 416.7, 34.8),
    ("MIC2", 437.3, 32.2, 445.6, 34.8),
    ("TRS", 492.5, 32.2, 497.8, 34.2),
    ("SIGNAL", 314.3, 22.9, 324.3, 25.0),
    ("GND", 316.4, 19.9, 322.3, 22.0),
    ("USB", 125.2, 33.2, 132.0, 35.8),
    ("ON", 89.9, 33.2, 93.7, 35.6),
    ("STANDBY", 80.6, 38.9, 93.7, 41.2),
    ("DC IN", 55.6, 33.2, 64.5, 35.8),
    ("5V", 47.1, 26.9, 51.3, 29.4),
    ("2HOT", 551.8, 23.7, 558.8, 25.6),
    ("3COLD", 559.5, 28.7, 568.1, 30.5),
    ("1GND", 552.1, 33.7, 558.8, 35.6),
    ("DESIGNED BY PIONEER IN JAPAN", 9.7, 40.1, 43.1, 41.9),
    ("CONÇU PAR PIONEER AU JAPON", 9.7, 37.3, 43.1, 39.5),
):
    rw(t, *b)
for x in (242.9, 283.9, 365.9, 406.9, 485.4, 524.8):
    rw("L", round(x - 0.65, 2), 27.9, round(x + 0.65, 2), 29.9)
for x in (256.9, 297.9, 379.9, 420.9, 504.6, 538.9):
    rw("R", round(x - 0.85, 2), 27.9, round(x + 0.85, 2), 29.9)
rw("L", 576.5, 31.6, 577.9, 33.5)
rw("R", 612.4, 31.6, 614.2, 33.5)
P.print(
    "printed_frame",
    [627.0, 24.0, 656.1, 41.8],
    "WREAR+REAR",
    face="rear",
    line_mm=0.45,
    corner_r=0.1,
    color=WHITE,
    note="box round the product name",
)
P.brand([630.2, 37.1, 652.7, 40.4], "WREAR", "maker logo", face="rear")
for t, *b in (
    ("DJ CONTROLLER", 631.5, 34.2, 651.8, 36.1),
    ("MODEL DDJ-SX", 632.2, 31.2, 651.0, 33.1),
    ("CONTRÔLEUR POUR DJ", 628.3, 28.2, 654.9, 30.4),
    ("MODELE DDJ-SX", 631.4, 25.2, 651.8, 27.1),
):
    rw(t, *b, note="small lines in the box; use neutral words on your model")
P.brand([138.8, 32.9, 188.7, 40.2], "WREAR", "maker logo", face="rear")
P.print("printed_icon", [125.7, 38.3, 131.2, 40.7], "REAR", face="rear", icon="USB sign", color=WHITE)
P.print("printed_icon", [162.7, 11.1, 166.4, 16.3], "REAR", face="rear", icon="lock sign", color=WHITE)
path([(95.0, 38.4), (99.4, 38.4)], 0.3, "REAR", face="rear", note="sign: key out")
P.print("printed_fill", [96.1, 38.4, 98.4, 40.2], "REAR", face="rear", color=WHITE, corner_r=0.1, note="sign: key out")
path([(95.0, 33.4), (99.4, 33.4)], 0.3, "REAR", face="rear", note="sign: key in")
P.print("printed_fill", [96.1, 33.4, 98.4, 34.4], "REAR", face="rear", color=WHITE, corner_r=0.1, note="sign: key in")
circle = lambda cx, cz, r, n=24, a0=0, a1=360: [
    (
        round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
        round(cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
    )
    for i in range(n + 1)
]
for cx, a0, a1 in ((55.0, 0, 360), (65.4, 0, 360), (60.0, 130, 410)):
    path(circle(cx, 28.1, 1.7, 24, a0, a1), 0.3, "REAR", face="rear", note="polarity sign of the DC jack")
for a, b, z in ((54.1, 55.9, 28.1), (64.5, 66.3, 28.1), (56.7, 60.0, 28.1), (61.7, 63.7, 28.1)):
    path([(a, z), (b, z)], 0.3, "REAR", face="rear", note="polarity sign of the DC jack")
path([(55.0, 27.2), (55.0, 29.0)], 0.3, "REAR", face="rear", note="plus of the polarity sign")
P.print(
    "printed_dots",
    [59.3, 27.4, 60.7, 28.8],
    "REAR",
    face="rear",
    points=[[60.0, 28.1]],
    dot_mm=1.4,
    color=WHITE,
    note="middle pin of the polarity sign",
)
path(circle(555.4, 29.6, 3.0), 0.25, "REAR", face="rear", note="pin plan of the XLR sockets")
for x, z in ((555.4, 31.4), (557.2, 29.6), (555.4, 27.8)):
    path(circle(x, z, 0.55, 12), 0.25, "REAR", face="rear", note="pin plan of the XLR sockets")
path([(327.0, 18.9), (321.0, 18.9), (321.0, 15.5)], 0.3, "REAR", face="rear", note="line from the terminal to the earth sign")
path([(318.9, 15.5), (323.1, 15.5)], 0.3, "REAR", face="rear", note="earth sign")
P.brand(
    [119.3, 25.6, 218.3, 41.1],
    "WSIDE+ANG+WANG",
    "maker logo in grey letters on the right end (y, z), mean of three solved pictures, 2 mm",
    face="right",
)
P.brand(
    [119.3, 25.6, 218.3, 41.1],
    "LENDB+LEND",
    "maker logo in grey letters on the left end, as on the right one (two photos, not measured)",
    face="left",
)

# rating box and approval marks: on every real unit, left out on the maker's picture; read on two review photos that match the maker's picture within 0.1 mm
P.print(
    "printed_frame",
    [315.66, 26.0, 348.92, 41.9],
    "RIN",
    face="rear",
    line_mm=0.5,
    corner_r=0.1,
    color=WHITE,
    note="rating box, on every real unit; the maker picture leaves it out",
)
ruled(315.9, 36.9, 348.7, 36.9, 0.5, "RIN", face="rear", note="line in the rating box")
for t, *b in (
    ("5 V", 338.4, 38.0, 343.0, 40.9),
    ("3,0 A", 322.1, 38.0, 329.4, 40.9),
    ("PIONEER CORPORATION", 316.9, 33.5, 347.5, 35.5),
    ("MADE IN CHINA", 323.5, 30.0, 340.9, 32.1),
    ("FABRIQUE EN CHINE", 320.6, 27.05, 343.9, 29.2),
):
    say(t, *b, src="RIN", face="rear", note="rating box; use neutral words on your model")
ruled(331.3, 40.45, 336.1, 40.45, 0.55, "RIN", face="rear", note="sign for direct current")
for a, b in ((335.0, 336.1), (333.2, 334.2), (331.3, 332.3)):
    ruled(a, 38.55, b, 38.55, 0.55, "RIN", face="rear", note="sign for direct current")
P.print(
    "printed_icon",
    [637.4, 15.3, 644.9, 20.6],
    "ROUT",
    face="rear",
    icon="CE approval sign",
    color=WHITE,
    note="approval sign: leave it out on your model",
)
P.print("printed_icon", [627.6, 16.0, 633.7, 22.4], "ROUT", face="rear", icon="crossed-out wheeled bin", color=WHITE, line_mm=0.3)
P.print("printed_fill", [628.1, 13.6, 633.2, 14.9], "ROUT", face="rear", color=WHITE, corner_r=0.05, note="bar under the bin")
P.brand([458.7, 32.4, 470.4, 41.6], "ROUT", "mark of a testing body", face="rear")
say("BZ02", 462.0, 28.4, 466.9, 30.2, src="ROUT", face="rear", note="number of the testing body: leave it out on your model")
P.brand([461.0, 19.7, 468.5, 25.4], "ROUT", "mark of a testing body", face="rear")

# ---- printing on the underside: plan coordinates (x right, y toward the player); read from below with the rear edge up, x then falls to the right ---------------
BINK, BOT = "#b9b9b8", []


def bot(kind, rect, src="UK+UA+UB", **k):
    BOT.append(dict(kind=kind, rect=[round(float(v), 2) for v in rect], src=src, color=k.pop("color", BINK), **k))


def bsay(t, x0, x1, y0, y1, **k):
    bot("printed_text", [x0, y0, x1, y1], text=t, size_mm=round(y1 - y0, 2), **k)


def bbox(x0, x1, y0, y1, **k):
    bot("printed_frame", [x0, y0, x1, y1], line_mm=k.pop("line_mm", 0.6), corner_r=k.pop("corner_r", 0.8), **k)


def blines(note, *segs, mm=0.6):
    bot(
        "printed_lines",
        [
            min(min(q[0], q[2]) for q in segs),
            min(min(q[1], q[3]) for q in segs),
            max(max(q[0], q[2]) for q in segs),
            max(max(q[1], q[3]) for q in segs),
        ],
        points=[[round(float(v), 2) for v in q] for q in segs],
        line_mm=mm,
        note=note,
    )


def bpath(note, *pts, mm=0.6):
    bot(
        "printed_path",
        [min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts), max(q[1] for q in pts)],
        points=[[round(float(v), 2) for v in q] for q in pts],
        line_mm=mm,
        note=note,
    )


def bdots(note, dia, *pts):
    bot(
        "printed_dots",
        [
            min(q[0] for q in pts) - dia / 2,
            min(q[1] for q in pts) - dia / 2,
            max(q[0] for q in pts) + dia / 2,
            max(q[1] for q in pts) + dia / 2,
        ],
        points=[[round(float(v), 2) for v in q] for q in pts],
        dot_mm=dia,
        note=note,
    )


def bring(note, x, y, r, mm=0.5):
    bot("printed_arc", [x - r, y - r, x + r, y + r], centre=[x, y], r_outer=r, arcs=[dict(a0=0, a1=360, w0=mm, w1=mm)], note=note)


def bvol(x, y):
    bot(
        "printed_icon",
        [x - 3.3, y - 4.0, x + 3.3, y + 4.0],
        icon="volume sign: four short waved strokes one above the other, crossed by a slanting stroke",
        line_mm=0.6,
    )


bbox(204.1, 460.5, 182.0, 321.2, line_mm=0.8, corner_r=0.3, note="frame of the block diagram")
bsay("BLOCK DIAGRAM", 379.9, 424.0, 191.5, 195.6, note="after the product name")
bot(
    "brand_mark",
    [426.0, 191.5, 449.0, 195.6],
    what="product name before the words BLOCK DIAGRAM",
    note="leave blank: never draw a maker logo",
)
for ch, y, two, mic in (
    ("CH3", 229.6, "CD", "MIC1"),
    ("CH1", 249.0, "LINE", None),
    ("CH2", 268.3, "LINE", None),
    ("CH4", 287.7, "CD", "MIC2"),
):
    d = y - 229.6
    hb = 6.45
    bsay(ch, 439.6, 448.8, round(218.2 + d, 2), round(221.6 + d, 2), note="row of the diagram")
    for a, b in ((412.7, 419.9), (394.8, 410.3), (376.4, 392.2), (358.3, 374.1), (334.3, 349.9), (316.2, 331.9)):
        bbox(a, b, round(y - hb, 2), round(y + hb, 2))
    bsay("TRIM", 398.7, 405.8, round(220.3 + d, 2), round(222.2 + d, 2))
    bvol(402.55, y)
    bsay("3 BAND", 378.8, 389.9, round(226.8 + d, 2), round(229.1 + d, 2))
    bsay("EQ", 382.2, 386.3, round(230.3 + d, 2), round(232.7 + d, 2))
    bsay("FILTER", 361.2, 371.7, round(228.4 + d, 2), round(230.7 + d, 2))
    bsay("CH FADER", 317.0, 331.8, round(219.9 + d, 2), round(222.1 + d, 2))
    bvol(324.05, y)
    blines(
        "links between the boxes of a row",
        (394.8, y, 392.2, y),
        (376.4, y, 374.1, y),
        (358.3, y, 349.9, y),
        (334.3, y, 331.9, y),
        (316.2, y, 312.0, y),
    )
    bdots("end of the row", 1.2, (312.0, y))
    if mic:
        bsay("CD", 442.1, 446.4, round(224.5 + d, 2), round(226.8 + d, 2))
        bsay(mic, 424.4, 431.4, round(228.6 + d, 2), round(230.9 + d, 2))
        bsay("PC", 424.8, 428.7, round(233.0 + d, 2), round(235.2 + d, 2))
        y1, y2, y3 = 225.5 + d, 229.7 + d, 234.1 + d
        blines(
            "inputs of the row",
            (440.7, y1, 417.5, y1),
            (423.3, y2, 417.5, y2),
            (422.8, y3, 417.5, y3),
            (422.8, y3, 422.8, y3 + 4.3),
        )
        bdots("CD sockets", 4.6, (447.2, y + 0.4), (441.6, y + 0.4))
        bdots("microphone socket", 5.4, (435.3, y + 0.2))
        bsay(f"{ch} CUE /", 336.3, 348.1, round(225.2 + d, 2), round(227.2 + d, 2))
        bsay("MIC", 340.3, 344.4, round(228.7 + d, 2), round(230.7 + d, 2))
        bsay("TALK OVER", 335.6, 348.6, round(232.0 + d, 2), round(234.0 + d, 2))
    else:
        bsay("LINE", 441.0, 447.8, round(224.7 + d, 2), round(226.9 + d, 2))
        bsay("PHONO", 424.5, 435.3, round(228.6 + d, 2), round(230.8 + d, 2))
        bsay("PC", 424.8, 428.7, round(232.9 + d, 2), round(235.1 + d, 2))
        y1, y2, y3 = 225.5 + d, 229.7 + d, 234.1 + d
        blines(
            "inputs of the row",
            (439.8, y1, 417.5, y1),
            (437.9, y1, 437.9, y2),
            (437.9, y2, 436.3, y2),
            (423.2, y2, 417.5, y2),
            (422.8, y3, 417.5, y3),
            (422.8, y3, 422.8, y3 + 4.3),
        )
        bdots("LINE or PHONO sockets", 4.6, (447.1, y + 0.6), (441.5, y + 0.6))
        bsay(f"{ch} CUE", 336.1, 348.6, round(228.2 + d, 2), round(230.4 + d, 2))
    blines("arm of the input switch", (417.5, y1, 414.7, y), (414.7, y, 410.3, y))
    bdots("contacts of the input switch", 1.0, (417.6, y1), (417.6, y2), (417.6, y3), (414.7, y))
    bot("printed_icon", [420.8, y3 + 4.0, 425.0, y3 + 6.4], icon="small triangle, point up: signal from the computer")
bbox(302.7, 313.9, 223.2, 293.3)
bsay("CROSS F.", 303.0, 314.9, 216.6, 218.7)
bsay("ASSIGN", 303.2, 313.6, 220.0, 222.2)
blines(
    "assign switch: dashed arm and its contacts",
    (312.0, 229.4, 304.6, 248.4),
    (304.3, 248.4, 300.3, 248.4),
    (304.4, 267.5, 300.3, 267.5),
)
bdots("contacts of the assign switch", 1.2, (304.3, 248.4), (304.4, 267.5))
bbox(289.1, 300.5, 223.0, 235.6)
bsay("CROSS F.", 289.5, 301.2, 216.6, 218.7)
bsay("CURVE", 290.4, 299.8, 220.0, 222.2)
bvol(294.8, 229.3)
blines("arrow from the curve knob to the crossfader", (294.9, 235.6, 294.9, 239.0))
bbox(289.0, 300.3, 242.0, 274.2)
bsay("CROSS F.", 289.4, 301.2, 239.0, 241.2)
bvol(294.65, 258.1)
bbox(358.3, 374.2, 203.9, 216.6)
bsay("MIDI OUT", 359.7, 373.0, 209.2, 211.5)
bsay("PC", 351.2, 354.8, 204.0, 206.0)
bsay("LINE", 349.7, 355.9, 209.3, 211.4)
bsay("CH LEVEL", 318.1, 331.8, 204.0, 206.2)
bsay("METER", 322.1, 331.8, 207.7, 209.8)
for x in (345.0, 341.9, 338.7, 335.5):
    bbox(
        round(x - 1.3, 2),
        round(x + 1.3, 2),
        203.8,
        216.6,
        line_mm=0.4,
        corner_r=1.2,
        note="column of the channel level meter, filled with small dots (too small to count on the photos)",
    )
blines(
    "from the rows to the level meter",
    (356.9, 213.2, 356.9, 287.7),
    (355.0, 213.2, 355.0, 268.3),
    (353.1, 213.2, 353.1, 249.0),
    (351.2, 213.2, 351.2, 229.6),
    (356.9, 213.2, 347.7, 213.2),
    (358.3, 207.3, 347.7, 207.3),
)
bdots("joints on the rows", 1.2, (356.9, 287.7), (355.0, 268.3), (353.1, 249.0), (351.2, 229.6))
blines(
    "from the crossfader to the two sums",
    (289.0, 248.3, 283.5, 257.0),
    (289.0, 267.4, 283.6, 259.4),
    (281.5, 257.9, 260.9, 257.9),
)
bring("sum of the channels", 283.1, 257.9, 1.6)
bring("sum of the CUE keys", 278.9, 284.7, 1.5)
for y0, y1, t in ((276.0, 280.6, "CH3 CUE"), (280.6, 285.0, "CH1 CUE"), (285.0, 289.0, "CH2 CUE"), (289.0, 293.2, "CH4 CUE")):
    bbox(284.7, 299.9, y0, y1, line_mm=0.4, corner_r=0.5)
    bsay(t, 286.2, 298.7, round((y0 + y1) / 2 - 1.05, 2), round((y0 + y1) / 2 + 0.95, 2))
    blines("to the sum of the CUE keys", (284.7, (y0 + y1) / 2, 280.3, 284.7))
blines("to the headphones mix", (277.4, 284.7, 274.2, 284.7))
bbox(262.7, 274.2, 280.0, 293.0)
bsay("MIX", 266.0, 271.3, 285.6, 287.7)
bbox(249.5, 274.6, 269.0, 273.9, corner_r=0.5)
bsay("MASTER CUE", 252.6, 271.4, 270.3, 272.4)
blines(
    "master to booth and to the headphones",
    (268.6, 229.0, 268.6, 269.0),
    (268.6, 229.0, 260.8, 229.0),
    (268.5, 273.9, 268.5, 280.0),
    (268.6, 263.1, 275.7, 263.1),
    (275.7, 263.1, 275.7, 301.2),
    (262.7, 286.5, 260.6, 286.5),
)
blines(
    "three lines to the computer, arrow heads at x 439",
    (282.7, 259.5, 282.7, 297.4),
    (282.7, 297.4, 439.0, 297.4),
    (279.1, 286.2, 279.1, 299.3),
    (279.1, 299.3, 439.0, 299.3),
    (275.7, 301.2, 439.0, 301.2),
    mm=0.6,
)
bbox(249.5, 260.8, 222.6, 235.3)
bsay("LEVEL", 250.8, 259.9, 219.5, 221.7)
bvol(255.15, 229.0)
bbox(249.2, 260.9, 251.3, 264.2)
bsay("LEVEL", 251.2, 259.7, 248.3, 250.3)
bvol(255.05, 257.8)
bbox(249.4, 260.6, 280.0, 293.2)
bsay("LEVEL", 251.3, 259.5, 277.0, 279.2)
bvol(255.0, 286.6)
bsay("BOOTH", 216.0, 231.7, 216.4, 219.8, bold=True)
bsay("BOOTH OUT", 215.5, 232.2, 222.7, 225.0)
blines("to BOOTH OUT", (249.5, 228.9, 231.3, 228.9))
bdots("BOOTH OUT sockets", 5.2, (227.2, 228.8), (220.7, 228.8))
bbox(237.9, 246.3, 241.3, 254.8, corner_r=1.5, note="master level meter, two columns of dots at x 243.9 and 240.2")
bsay("MASTER", 234.5, 246.5, 232.0, 234.0)
bsay("LEVEL", 237.8, 246.4, 235.3, 237.4)
bsay("METER", 236.4, 246.3, 238.6, 240.6)
bsay("MASTER OUT1", 213.5, 233.7, 241.8, 244.0)
bsay("MASTER", 214.5, 232.8, 256.0, 259.4, bold=True)
bsay("MASTER OUT2", 213.2, 234.2, 264.3, 266.4)
blines(
    "to the master outputs",
    (249.2, 257.8, 235.6, 257.8),
    (242.1, 254.8, 242.1, 257.8),
    (235.6, 248.0, 235.6, 270.0),
    (235.6, 248.0, 231.2, 248.0),
    (235.6, 270.0, 230.2, 270.0),
)
for x in (226.9, 220.4):
    bring("XLR socket", x, 248.0, 2.6, 0.4)
    bdots("pins of the XLR socket", 0.8, (x, 246.9), (x - 1.0, 248.4), (x + 1.0, 248.4))
bdots("MASTER OUT2 sockets", 4.4, (226.4, 270.0), (221.0, 270.0))
bsay("HEADPHONES", 214.5, 244.3, 290.8, 294.4, bold=True)
blines("to the headphones", (249.4, 284.4, 228.4, 284.4), (246.7, 284.4, 246.7, 300.4), (246.7, 300.4, 227.5, 300.4))
bdots("large headphones socket", 5.3, (223.6, 284.6))
bdots("small headphones socket", 4.4, (223.4, 300.5))
bsay("USB", 441.2, 447.2, 295.3, 297.4)
bot("printed_icon", [441.5, 298.9, 446.2, 302.7], icon="USB sign")
bsay("PC", 441.0, 447.1, 305.4, 308.6, bold=True)
bsay("PERFORMANCE DJ CONTROLLER", 97.0, 173.3, 160.0, 163.4, src="UA+UB")
bot(
    "brand_mark",
    [97.2, 168.3, 150.0, 176.0],
    src="UA+UB+UK",
    what="product name in large letters; on the black unit it is shorter and ends at the same right edge (x 97.2)",
    note="leave blank: never draw a maker logo",
)
bbox(528.5, 627.5, 157.3, 171.5, line_mm=0.3, corner_r=0.1, src="UA", note="approval lines")
for i, (x0, t) in enumerate(
    (
        (567.0, "This device complies with Part 15 of the FCC Rules."),
        (567.0, "Operation is subject to the following two conditions:"),
        (534.0, "(1) This device may not cause harmful interference, and (2) this device must accept"),
        (534.0, "any interference received, including interference that may cause undesired operation."),
    )
):
    bsay(
        t,
        x0,
        626.3,
        round(158.6 + 3.15 * i, 2),
        round(160.6 + 3.15 * i, 2),
        src="UA",
        note="words read on the same block of the DDJ-SX2",
    )
bbox(596.5, 627.5, 173.3, 181.3, line_mm=0.3, corner_r=0.1, src="UA", note="one small line, not readable on the photos")
bot(
    "brand_mark",
    [584.0, 174.5, 594.0, 181.0],
    src="UA",
    what="mark of a testing body",
    note="leave blank: never draw a maker logo",
)
bot(
    "brand_mark",
    [563.0, 175.0, 581.0, 181.0],
    src="UA",
    what="maker name and model in two small lines",
    note="leave blank: never draw a maker logo",
)
P.extra["bottom_panel"] = dict(
    reads="from below with the rear edge up: x then falls to the right",
    coordinates="x and y as on the top, on the face of the base (z 2.04)",
    tol_mm=0.7,
    colour="light grey on the black unit, dark grey on the white one",
    prints=BOT,
)

# ---- spare part pictures (parts shop with this unit's own list) ---------------------------------------------------------------
SHOP = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/500x659/products/"
for ids, no, pic, slug, what in (
    ("key_fx", "100-S1-2993", "370463/114867/100-S1-2993-HA__93947.1567173884.jpg?c=2", "button-on", "ON key"),
    ("key_fx", "100-S1A-2993", "370485/113716/tap-button-2__45576.1556868400.jpg?c=2", "tap-button-100-s1a-2993-ha", "TAP key"),
    (
        "key_hcue",
        "100-S1B-2993",
        "370490/113718/button-cue-15__85492.1556868401.jpg?c=2",
        "button-cue-1-100-s1b-2993-ha",
        "headphones CUE key",
    ),
    (
        "key_hcue",
        "100-S1C-2993",
        "370495/113720/master-cue-button-2__28614.1556868402.jpg?c=2",
        "master-cue-button",
        "MASTER CUE key",
    ),
    (
        ["key_load", "key_load_blue"],
        "100-S1D-2993",
        "370497/115402/100-S1D-2993-HA__25836.1573069491.jpg?c=2",
        "button-load",
        "LOAD key",
    ),
    (
        "key_autoloop",
        "100-S1E-2993",
        "370498/113721/auto-loop-button-3__22991.1556868403.png?c=2",
        "auto-loop-button",
        "AUTO LOOP key",
    ),
    ("key_mode", "100-S1G-2993", "370500/113722/h-r-button-3__95348.1556868403.jpg?c=2", "h-r-button", "HOT CUE and ROLL keys"),
    ("key_vinyl", "100-S1C-2989", "370492/113719/vinyl-button-3__73846.1556868401.jpg?c=2", "vinyl-button", "VINYL key"),
    ("key_censor", "100-S1B-2989", "370487/113717/censor-button-3__85838.1556868401.jpg?c=2", "censor-button-1", "CENSOR key"),
    (
        "key_back",
        "100-S1-2992S",
        "370462/115786/100-S1-2992S-HA__05993.1590457174.jpg?c=2",
        "button-2-key",
        "BACK and LOAD PREPARE keys",
    ),
    (
        ["key_play", "key_cue", "key_sync"],
        "100-S1-2995",
        "370465/113709/play-sync-button-3__60001.1556868398.jpg?c=2",
        "button-play-sync",
        "PLAY, CUE and SYNC keys as one set",
    ),
    ("knob", "100-S1-3006", "370476/113714/fx-rotate-knob-3__24113.1556868400.jpg?c=2", "knob-fx", "tall knob"),
    ("knob_beats", "100-S1-3007", "370478/115293/100-S1-3007__42364.1569502571.jpg?c=2", "knob-beat", "BEATS knob"),
    ("knob_level", "100-S1-3008", "370479/115605/100-S1-3008-HA__59633.1579288427.jpg?c=2", "knob-gain", "short knob"),
    ("browse_knob", "100-S1-3010", "370481/113715/browser-rotate-knob-2__24347.1556868400.jpg?c=2", "knob-browse", "browse knob"),
    (
        "tempo_cap",
        "100-S1-3005",
        "370474/113712/speed-push-button-3__92333.1556868399.jpg?c=2",
        "button-speed-push",
        "tempo slider cap",
    ),
    ("fader_cap", "100-22-2824", "370401/116825/100-22-2824__86745__69325.1677773426.jpg?c=2", "button-push", "fader cap"),
    (
        "pad",
        "604-S1-608",
        "370775/113780/rubber-pad-set-pioneer-ddj-sx-etc-7__98112.1556868428.jpg?c=2",
        "velocity-soft-knob",
        "rubber sheet with the eight pads",
    ),
    (
        "pad",
        "704-S1-A458",
        "370912/113818/pad-fsr-assy-3__10583.1556868445.jpg?c=2",
        "pad-fsr-assy",
        "pad board with its sensors",
    ),
    ("jog_ring", "100-S1-3001", "370470/113710/jw-ring-2__19202.1556868398.jpg?c=2", "jw-ring", "ring round the jog"),
    (
        "jog_display",
        "100-S1-2985",
        "370457/113708/windows-lens-2__54532.1556868397.jpg?c=2",
        "windows-lens",
        "window of the jog display",
    ),
    ("jog_rim", "DNK6270", "391017/115204/DNK6270__21358.1567779449.jpg?c=2", "pioneer-jog-wheel-part-dnk6270", "jog wheel part"),
    ("input_switch", "100-S1-3004", "370473/113711/button-33__45112.1556868399.jpg?c=2", "button-3", "slide of the input switch"),
    (
        "gnd_post",
        "200-S1-665",
        "370589/117040/200-S1-665-HA__82829.1686761294.png?c=2",
        "ground-terminal-200-s1-665-ha",
        "ground terminal",
    ),
    (
        "usb_b",
        "300-S1-2069",
        "370611/113737/usb-fixed-plate-2__98925.1556868411.jpg?c=2",
        "usb-fixed-plate",
        "steel plate of the USB socket",
    ),
    ("dc_jack", "420-CDMIX1-078", "370695/113771/jack-dc-jk1-1__58634.1556868423.jpg?c=2", "jack-dc-jk1", "DC jack"),
    (
        "fader_plate",
        "300-S1-2045",
        "370604/113735/cf-fixed-plate-3__24083.1556868410.jpg?c=2",
        "cf-fixed-plate",
        "crossfader plate",
    ),
    (
        "screw_m3",
        "602-HP1010K-182",
        "370747/113778/screw-12__34136.1556868427.jpg?c=2",
        "screw-602-hp1010k-182-ha",
        "screw of the top sheet",
    ),
    (
        "screw_plate",
        "602-CTF3010-698B",
        "370744/113776/screw-7__56733.1556868426.jpg?c=2",
        "screw-602-ctf3010-698b-ha",
        "screw of the crossfader plate",
    ),
    (
        "screw_bottom",
        "602-PTP3012-571",
        "370754/114884/602-PTP3012-571-HA__91380.1567174268.jpg?c=2",
        "screw-602-ptp3012-571-ha",
        "screw of the bottom case",
    ),
):
    P.spare(ids, no, SHOP + pic, PG + slug + "/", what)

# ---- how the lit pieces look when they are off (daylight photo ROFF, review photos RJOG, RLOOP, RPADS) ------------------------
CLEAR = "clear grey edge (#8c9697), black top, pale grey letters (#8f9292)"
for ids, off in (
    (("key_fx", "key_mode", "key_autoloop", "key_hcue", "key_load", "key_load_blue", "key_fxassign", "key_loop"), CLEAR),
    (("key_grid",), "clear grey edge (#8c9697), black top, pale grey bar"),
    (("key_vinyl", "key_censor"), "the whole key milky grey (#a9b0b4), dark letters"),
    (("key_slip",), "black dome, pale grey dot (#8a8b8f), dark grey ring"),
    (("key_deck", "key_deck_white", "key_dual"), "black disc, pale grey figure or letters, clear grey ring (#7d8488)"),
    (("key_play", "key_cue", "key_sync"), "letters dark grey (#5a5c5e) in the silver face"),
    (("pad",), "milky white (#dcdfda), no colour"),
    (("jog_display",), "black window; the 36 bars and the rings stay visible as grey print (#77777c)"),
    (("meter_lens", "meter_lens_short"), "black window, the lights hardly show"),
    (("takeover_led",), "dark grey triangle"),
):
    for i in ids:
        q = P.parts[i]
        q["light"] = dict(q["light"] or dict(colour="green, amber, red", where="the lights behind the window"), off=off)
        q["detail"].append(f"When off: {off}.")

# ---- more pictures of real units --------------------------------------------------------------------------------------------
for ids, key, shows in (
    (("key_deck", "key_deck_white", "key_dual"), "RDK", "keys lit, close up"),
    (("key_deck", "key_dual", "key_slip", "jog_display", "jog_plate", "jog_rim"), "RJOG", "off, in white studio light"),
    (("key_loop", "key_autoloop"), "RLOOP", "lit and unlit, close up"),
    (("key_fx", "key_load", "key_vinyl", "key_censor", "pad", "jog_display"), "ROFF", "off, in daylight"),
    (("front_well", "trimmer", "knob"), "RCURVE", "CROSS F. CURVE knob popped out, touch sensor knobs"),
    (("input_switch", "jack_635", "jack_35"), "RF1", "front wall of a real unit"),
    (("xlr_out", "rca", "rca_red", "rca_well", "jack_635"), "ROUT", "sockets of a real unit"),
    (("gnd_post", "combo", "rca"), "RIN", "sockets of a real unit"),
    (("usb_b", "dc_jack", "power_switch", "kensington_slot", "cord_hook"), "RR3", "left part of the rear wall of a real unit"),
    (("top_cover", "cover_end"), "IN1", "the sheet lifted off in one piece"),
    (("jog_rim",), "IN5", "wheel from below"),
    (("fader_plate", "fader_cap"), "IN3", "crossfader bay and fader stems"),
    (("screw_bottom",), "UA", "the holes of the 21 screws from below"),
    (("cover_end",), "LENDB", "left end"),
    (("cover_end",), "WSIDE", "right end"),
):
    for i in ids:
        P.parts[i]["references"].append(P.ref((key, shows)))

# ---- what is open, how to start ----------------------------------------------------------------------------------------------
P.gaps = [
    "Underside: measured on two photos of white units and one of a black unit, about 0.7 mm; a few very small words there cannot be read (one approval line, the serial label).",
    "Both ends are only seen at an angle; their outline is in the front and rear drawings, the lettering on them is known within 2 mm.",
    "Inside: only photos of an opened unit (frame, crossfader bay, boards, jog bearing), nothing measured there.",
    "The published depth of 357 mm counts the cord hook (6.3) and the front knobs popped out; the case is 340.0 deep.",
    "Two early review units of 2012 carry another print: PROFESSIONAL DJ CONTROLLER, SINGLE/MULTI in place of FX MODE, no SIGNAL GND beside the terminal. This packet follows the maker pictures and later units.",
    "The heights of the front and rear drawings are about 0.1 mm more than on the straight photos (tall knob 19.89 drawn, 19.77 seen); the drawn ones are kept because they give the published 70.4 mm.",
]
P.brief = dict(
    summary="Long flat 4-channel controller: one brushed black metal sheet with folded ends on a black plastic case whose lower ends are cut away. Two silver jog wheels in chrome rings, mixer in the middle.",
    start_from="bottom_case, top_cover, then jog_ring and jog_rim, then the keys by row",
    new_shapes=["jog_rim", "jog_display", "tempo_cap", "knob", "key_well", "cord_hook"],
)
P.play = [
    "PLAY/PAUSE, CUE, SYNC: transport.",
    "Jog: scratch on the plate, nudge on the rim; VINYL switches scratching on.",
    "SLIP: the track runs on under scratches and loops.",
    "Needle search strip: touch to jump in the track.",
    "HOT CUE, ROLL, SLICER, SAMPLER choose what the eight pads do; hold SAMPLER for velocity.",
    "AUTO LOOP, 1/2X, 2X, IN, OUT: loops. PARAMETER: options of the pad mode.",
    "DECK 1/3 and 2/4: which deck a side controls; DUAL DECK moves both.",
    "FX 1 to 3 with ON, BEATS with TAP: effects of the software.",
    "Mixer per channel: input switch in the front wall, FX 1/2, TRIM, HI, MID, LOW, FILTER, CUE, fader, crossfader assign.",
    "SAMPLER VOLUME: the fader in the middle.",
    "LEVEL and CROSS F. CURVE in the front wall pop out when pressed.",
]
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="straight-on photo of the maker; tall pieces lean outward by perspective")
for src, name in (
    ("ANG", "ang"),
    ("ANG2", "ang2"),
    ("HIGH", "high"),
    ("SHERO", "shero"),
    ("SANGLE", "sangle"),
    ("WANG", "wang"),
    ("WHIGH", "whigh"),
    ("WSIDE", "wside"),
    ("LAP2", "lap2"),
):
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(src, f"work/cam-{name}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
