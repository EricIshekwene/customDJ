"""DDJ-SB2 packet. Run:  python tools/packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet(
    "pioneer-dj-ddj-sb2",
    raw=os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), "pioneer-dj-ddj-sb2"),
    kit=KIT,
)
M, Q, SP = "manual/DDJ-SB2_DRI1281A_manual.pdf", "manual/ddj_sb2_manual_en_fr_de_it_nlpdf.pdf", "service/DDJ-SB2.pdf"

# ---- sources -------------------------------------------------------------------------------------------------------------
P.source("M7r", M, page=7, title="Operating instructions p.7: rear view drawing, to scale", tag="drw", tol=0.15)
P.source("M7l", M, page=7, title="Operating instructions p.7: left end drawing, to scale", tag="drw", tol=0.15)
P.source("M8", M, page=8, title="Operating instructions p.8: left deck drawing with its printing, to scale", tag="drw", tol=0.15)
P.source("M8b", M, page=8, title="Operating instructions p.8: browser drawing, to scale", tag="drw", tol=0.15)
P.source("M9", M, page=9, title="Operating instructions p.9: mixer drawing with its printing, to scale", tag="drw", tol=0.15)
P.source(
    "M10",
    M,
    page=10,
    title="Operating instructions p.10: effect section drawing with its printing, to scale",
    tag="drw",
    tol=0.15,
)
P.source("M11", M, page=11, title="Operating instructions p.11: whole unit from above, both decks, to scale", tag="drw", tol=0.15)
P.source("Q10", Q, page=10, title="Quick start guide p.10: specifications")
P.source("SM28", SP, page=2, title="Service manual p.28: exploded view", kind="drawing")
P.source("SM29", SP, page=3, title="Service manual p.29: parts list with the maker's numbers")
P.source(
    "RBSV",
    "service/DDJRB.pdf",
    page=2,
    title="Service manual of the sister unit DDJ-RB (RRV4650) p.2: bottom view to scale. Its pan is the same piece: the 15 screw holes fall on two photos of the SB2 within 0.2 to 0.3 mm",
    tag="drw",
    tol=0.15,
)
Y1, Y2, Y3 = "yimg_i-img900x1200-", "yimg_i-img1200x1200-", "yimg_i-img1080x1080-"
for k, f, t in (
    ("TOP", "pioneerdj_ddj-sb2_1.png", "Maker photo from above, 3991 px"),
    ("HIGH", "pioneerdj_ddj-sb2_2.png", "Maker photo, front from a high angle, 5000 px"),
    ("REAR", "pioneerdj_ddj-sb2_3.png", "Maker render, straight rear view, 2807 px"),
    ("LEFT", "pioneerdj_ddj-sb2_4.png", "Maker render, straight left end, 2689 px"),
    ("RIGHTHI", "pioneerdj_ddj-sb2_5.png", "Maker photo, high front right, 4111 px"),
    ("HERO", "pioneerdj_ddj-sb2_6.png", "Maker photo, front left at an angle, 4647 px"),
    ("LOW", "pioneerdj_ddj-sb2_7.png", "Maker photo, low front right, 4274 px"),
    ("FLAT", "sera_pioneer-ddj-sb2-top-down-flat-xl.jpg", "Serato hardware page, straight-on top view, 1800 px"),
    ("ANGLE", "sera_pioneer-ddj-sb2-top-down-angle-xl.jpg", "Serato hardware page, three-quarter view, 1800 px"),
    ("SREAR", "sera_pioneer-ddj-sb2-reverse-xl.jpg", "Serato hardware page, straight rear view, 1800 px"),
    ("SHERO", "sera_pioneer-ddj-sb2-hero-shot-xl.jpg", "Serato hardware page, low view, 1800 px"),
    ("C_TRANS", "23B168CB-19FF-4386-8282-1AF890C1D5D9.jpg", "Maker close-up: PAD TRANS, VINYL and HOT CUE keys"),
    ("C_RCA", "300A02B5-03CF-4344-90C1-AABEB6E164E2.jpg", "Maker close-up: MASTER OUT sockets"),
    ("C_USB", "7174B092-3EC1-497F-8BDA-3BD2C95B4320.jpg", "Maker close-up: USB socket"),
    ("C_FILTER", "910BF107-5FEF-43A8-AE14-A82B03CEB7A6.jpg", "Maker close-up: FILTER knob"),
    ("C_PADS", "98A7B08B-8447-4808-9437-3B979DBCBF98.jpg", "Maker close-up: pads and mode keys"),
    ("C_LOAD", "CC205F72-C9E3-42A8-86FC-88ECB71235DC.jpg", "Maker close-up: LOAD, TRIM and HI"),
    ("C_JOG", "D03509F6-BC82-4AED-A100-BE575E711C31.jpg", "Maker close-up: right jog wheel"),
    ("C_XF", "D1B619AD-4BE8-48C8-A0F1-7A84A1F3AF32.jpg", "Maker close-up: level window, FILTER FADE and crossfader"),
    ("C_END", "FC101CAF-621A-422D-9583-33BA64BFF740.jpg", "Maker close-up: right end with the sunk lettering"),
    ("C_WHOLE", "2AA11DE5-1016-4DF2-ADC4-185870DAD0DC.jpg", "Maker picture at an angle"),
    ("UBOT", Y1 + "1784144850349303vp7jdy31.jpg", "Used unit of 2016: the whole bottom, straight on"),
    ("UBOT2", Y2 + "17979252358588rlojyi37.jpg", "Second used unit of 2016: the whole bottom, 1200 px"),
    ("UFOOT", Y1 + "17841448503493127o25tp31.jpg", "Used unit: foot, two screw wells and the type plate close up"),
    ("UPLATE", Y2 + "17979252358862ijsmej37.jpg", "Used unit of 2016: type plate"),
    ("UPLATE15", Y3 + "17981006338435f67ndj36.jpg", "Used unit of 2015: type plate with two screws in their wells"),
    ("UREAR", "ebayimg_s-l1600_8bcfb9.jpg", "Used unit: rear wall at an angle, sockets close up, camera solved"),
    ("UREAR2", Y1 + "1784144850349228opbkl331.jpg", "Used unit: rear wall straight on"),
    ("UREAR3", Y2 + "17979252357333bothdj37.jpg", "Second used unit: rear wall straight on"),
    ("ULEFT", "ebayimg_s-l1600_efa6a8.jpg", "Used unit: left end with knob and jacks close up"),
    ("ULEFT2", Y2 + "17979252357560xqz1da37.jpg", "Second used unit: left end"),
    ("URIGHT", Y2 + "17979252357126q1piu037.jpg", "Second used unit: right end"),
    ("UFRONT", Y2 + "17979252356917nvpscl37.jpg", "Second used unit: front"),
    ("BFRONT", "bonedo_02_Pioneer_DDJ-SB2_81-2048x1205.jpg", "Review photo: front straight on, 2048 px"),
    ("UDECKL", Y2 + "17981006333037ibhzqg36.jpg", "Used unit of 2015: left deck from above, every key unlit"),
    ("UDECKR", Y2 + "17981006335652emvucr36.jpg", "Used unit of 2015: right deck from above, every key unlit"),
    ("BMIX", "bonedo_02_Pioneer_DDJ-SB2_86-2048x1205.jpg", "Review photo: right deck and mixer from above, unlit, 2048 px"),
    ("BTOP", "googleapis_66_Pioneer_DDJ-SB2-1001299-2048x1205.jpg", "Review photo: the whole top, unlit, 2048 px"),
    ("BAG", "pioneerdj_djc-b-bag_3.png", "Maker studio photo: the unit in its bag, every key unlit, 4272 px"),
    ("SCREWSHOP", "bigcommerce_screw-48__34059.1556868456.jpg", "Spare part shop: the case screw BPZ30P100FTB on its own"),
):
    P.source(k, f, title=t)
T, K, B, X, E_, R, S = (
    P.drawing(f"work/{n}.json", s)
    for n, s in (
        ("whole", "M11"),
        ("deck", "M8"),
        ("browse", "M8b"),
        ("mixer", "M9"),
        ("fx", "M10"),
        ("rear", "M7r"),
        ("side", "M7l"),
    )
)
HR, HL = 39.43, 39.34  # level of the top face in the rear drawing and in the end drawing

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = drw(482.6, "M11+M7r", "outline between the ends; 487 published minus the 4.7 mm of the MIC LEVEL knob", 0.3), drw(
    267.33, "M11+M7l", "outline between the front and the rear wall; 271.2 published minus the 4.2 mm of the RCA sockets", 0.2
)
H = drw(39.4, "M7r+M7l", "F281 at 39.43 on the rear view, F51 at 39.34 on the end view", 0.1)
FOOT = drw(1.4, "M7r+M7l", "lower edge of the front and rear wall above the desk", 0.1)
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-SB2",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2015, "Q10", "guide (c) 2015"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black DDJ-SB2 (the only one)"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(1.0, "M11", "F82 to the outline: plan corner", 0.3),
    published=dict(
        width_mm=pub(487, "Q10", "with the MIC LEVEL knob"),
        depth_mm=pub(271.2, "Q10", "with the RCA sockets"),
        height_mm=pub(58.5, "Q10", "desk to the pointer of the knobs"),
        weight_kg=pub(2.1, "Q10"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=drw(58.6, "M7r+M7l", "pointer top 58.65 on the rear view and 58.55 on the end view", 0.1),
        split_line_above_desk_mm=drw(15.4, "M7l", "lower edge of the end wall of the top case", 0.15),
        wall_edge_r=drw(1.0, "M7r+M7l", "F281 F51: rounded edge band all round", 0.2),
        end_slope=dict(
            top_z=drw(18.51, "M7r", "the end wall is upright down to here", 0.15),
            bottom_z=FOOT,
            run_mm=drw(30.5, "M7r", "from the end to the flat bottom", 0.2),
            angle_deg=drw(28.2, "M7r", "straight part between (1.93, 15.4) and (25.89, 2.6)", 0.3),
        ),
    ),
    feet=dict(count=5, w_mm=10.6, shape="square", note="four near the corners and one in the middle"),
    engine=dict(
        body_color="#141415",
        face_color="#161617",
        top_color="#1a1a1c",
        legend_color="#d9d9d9",
        legend_dim_color="#a9a9a9",
        top_roughness=0.42,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[2.7, 185.36], finish="dark brushed print"),
        dict(id="mixer", x=[185.36, 297.24], finish="smooth gloss black", color="#0c0c0d"),
        dict(id="deck_right", x=[297.24, 479.9], finish="dark brushed print"),
    ],
    seams=[dict(x=185.36), dict(x=297.24)],
)
P.specs = dict(
    power="USB bus, DC 5 V 500 mA",
    audio="24 bit / 44.1 kHz",
    weight_kg=2.1,
    jog="touch top",
    pads="8, not velocity sensitive (est)",
    software="Serato DJ Intro",
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MASTER OUT, RCA pair", count=1),
    dict(panel="left", what="MIC in, 6.35 mm TS jack", count=1),
    dict(panel="left", what="HEADPHONES, 3.5 mm stereo mini jack", count=1),
    dict(panel="left", what="HEADPHONES, 6.35 mm stereo jack", count=1),
]
P.check("overall width: body plus MIC LEVEL knob", 482.6 + 4.70, 487, "Q10", 0.3)
P.check("overall depth: body plus RCA sockets", 267.33 + 4.20, 271.2, "Q10", 0.3)
P.check("overall height: desk to the pointer of the knobs", 58.6, 58.5, "Q10", 0.5)

# ---- case pieces -----------------------------------------------------------------------------------------------------------
both = lambda L: [[round(x - 241.3, 2), z] for x, z in L] + [
    [round(241.3 - x, 2), z] for x, z in L[::-1]
]  # left half of an outline seen from the front -> the whole, x from the middle, z above the lower edge of the walls
ENDC = [
    [0, 38.0],
    [0, 17.11],
    [0.06, 16.48],
    [0.23, 15.87],
    [0.5, 15.31],
    [0.87, 14.81],
    [1.32, 14.38],
    [1.85, 14.03],
    [25.81, 1.19],
    [26.57, 0.82],
    [27.33, 0.52],
    [28.1, 0.29],
    [28.89, 0.13],
    [29.7, 0.03],
    [30.54, 0],
]
PANEL = [
    [6.79, 33.14],
    [6.03, 32.99],
    [5.58, 32.72],
    [5.21, 32.36],
    [4.95, 31.91],
    [4.79, 31.14],
    [4.79, 18.8],
    [5.0, 18.11],
    [5.42, 17.54],
    [5.86, 17.22],
    [28.79, 4.89],
    [29.17, 4.77],
    [29.65, 4.7],
]
PAN = [[2.2, 14.0], [26.0, 1.42], [27.4, 0.82], [28.9, 0.43], [30.6, 0.3]]
FACE = dict(x0=T["F82"].x0, y0=T["F82"].y0, w=T["F82"].w, d=T["F82"].h)
MX, MY = 241.3, 133.665
rear_hole = lambda dia, x, z: dict(cyl=[dia, 3.2], at=[round(x - MX, 2), -134.27, round(z - 1.4, 2)], axis=[0, 1, 0], cut=True)
left_hole = lambda dia, y, z: dict(cyl=[dia, 3.2], at=[-241.9, round(y - MY, 2), round(z - 1.4, 2)], axis=[1, 0, 0], cut=True)
rear_slit = lambda x0, x1, z0, z1, r=0: dict(
    box=[round(x1 - x0, 2), 3.2, round(z1 - z0, 2)], at=[round((x0 + x1) / 2 - MX, 2), -132.67, round(z0 - 1.4, 2)], r=r, cut=True
)
OPENINGS = [
    rear_hole(14.15, 70.24, 16.93),
    rear_hole(14.15, 56.23, 16.93),
    rear_hole(7.0, 63.24, 23.88),
    rear_slit(60.6, 65.9, 17.2, 23.8),
    rear_slit(193.09, 205.60, 10.36, 21.87),
    rear_slit(196.6, 202.1, 21.5, 24.12),
    rear_hole(5.5, 199.35, 24.12),
    rear_slit(89.61, 92.71, 15.87, 22.97),
    left_hole(7.99, 175.10, 29.96),
    left_hole(12.78, 198.07, 29.96),
    left_hole(7.99, 220.04, 29.96),
    left_hole(12.78, 238.01, 29.96),
]
P.part(
    "top_case",
    "Top case: rim and four walls",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        rim_w_ends=FACE["x0"],
        rim_w_front_rear=FACE["y0"],
        wall_edge_r=drw(1.0, "M7r+M7l", "F281 F51", 0.2),
        wall_thickness_low=drw(1.9, "M7l", "the front and rear wall seen on edge at the lower end", 0.15),
        wall_thickness_split=drw(2.13, "M7l", "the same wall at the split line", 0.15),
        end_wall_lower_edge_above_desk=drw(15.4, "M7l", "split line between the top case and the bottom pan", 0.15),
        wall_panel_inset_outer=drw(4.27, "M7r", "F283 outer edge", 0.15),
        wall_panel_inset_inner=drw(5.6, "M7r", "F283 inner edge", 0.15),
        wall_panel_step_width=drw(1.33, "M7r", "F283", 0.1),
        wall_panel_step_depth=photo(0.30, "UREAR", "the panel plane solved together with the camera", 0.15),
        wall_panel_groove_w=photo(0.7, "REAR", "dark outer half of the step", 0.15),
        pocket_w=FACE["w"],
        pocket_d=FACE["d"],
        pocket_depth=est(2.0, "as deep as the printed plate is modelled thick", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="front outline pulled along the depth; hollow; cut open for the printed plate and, between the front and the rear wall, for the bottom pan; a sunk panel in the front and the rear wall; the openings of the sockets, the lock, the MIC LEVEL knob and the jacks cut through the walls. x and y from the middle of the case, heights from the lower edge of the walls",
        c="drw",
        src="M7r+M7l",
        tol=0.15,
        base="lower edge of the front and rear wall, 1.4 mm above the desk",
        solids=[
            dict(pts=both(ENDC), d=267.33, round=1.0),
            dict(box=[490, 262.9, 15], at=[0, 0, -1], cut=True),
            dict(box=[478.3, 263.0, 22.1], at=[0, 0, 13.9], cut=True),
            dict(box=[477.17, 261.63, 6], at=[0, 0, 35.5], r=2.66, cut=True),
        ]
        + [dict(pts=both(PANEL), d=0.6, at=[0, s * 133.665, 0], cut=True) for s in (-1, 1)]
        + OPENINGS,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#151516",
    finish="fine grain on the rim and the walls, smooth panel sunk into the front and rear wall",
    maker_part="DNK6454",
    detail=[
        'The real part is one moulding: the printed top face, the rim round it and the four walls ("control panel" in the parts list). The printed face is a piece of its own here (top_cover), so that the print can lie on it.',
        "The front and rear wall reach down to 1.4 mm above the desk and carry the whole trapeze outline; the end walls stop at 15.4 mm, below them the sloped ends of the bottom pan show between the two walls.",
        "Front and rear wall carry a flat smooth panel, sunk 0.3 mm, that follows the outline 4.3 to 5.6 mm in from the edge. The step round it is 1.33 mm wide: outside a dark groove 0.7 mm wide, then a slope up to the panel.",
        "Rear wall: two round holes that touch, with a round lug for a screw between them (MASTER OUT), the lock slot, a square window with a round tab on top (USB). Left end: four round holes.",
        "Both ends carry the maker's name in thin sunk outlines: leave that zone smooth.",
    ],
    refs=[
        ("M7r", "outline, sunk panel and its step, openings of the rear wall"),
        ("M7l", "end wall, split line, thickness of the front and rear wall, holes of the left end"),
        ("SM28", "number 35 on the exploded view"),
        ("HERO", "front wall, left end and rim"),
        ("LOW", "front wall and right end"),
        ("LEFT", "left end straight on"),
        ("UREAR", "rear wall of a used unit close up: panel, step and openings"),
        ("ULEFT", "left end of a used unit"),
        ("URIGHT", "right end of a used unit"),
        ("BFRONT", "front straight on"),
    ],
    build=[
        "Extrude the front outline along the full depth and round every outer edge 1 mm.",
        "Hollow it from below; leave 2 mm walls.",
        "Between the front and the rear wall take everything below the split line away: the bottom pan goes there.",
        "Cut the opening for the printed plate and leave the grained rim.",
        "Sink the panels into the front and rear wall.",
        "Cut the openings of the rear wall and of the left end.",
    ],
    unknown=["ribs inside"],
)
P.part(
    "top_cover",
    "Top cover: the printed top face",
    "plate",
    dict(w=FACE["w"], d=FACE["d"], h=est(2.0, "usual wall of a moulded top", 0.5)),
    dims=dict(
        corner_r=T["F82"].r,
        mixer_x0=drw(185.36, "M11", "F1931: middle of the printed line left of the mixer", 0.1),
        mixer_x1=drw(297.24, "M11", "F1932: middle of the printed line right of the mixer", 0.1),
    ),
    look=dict(type="plate"),
    material="ABS (est), printed",
    colour="#1a1a1c decks, #0c0c0d mixer",
    finish="decks: dark print with fine hairlines from left to right; mixer: smooth gloss black",
    maker_part="DNK6454",
    detail=["One moulding with the top case; the printed field starts 2.7 to 2.9 mm in from the edge of the case."],
    refs=[
        ("M11", "outline F82, every opening"),
        ("FLAT", "decks and mixer from above"),
        ("TOP", "brushed decks and gloss mixer"),
        ("HERO", "edge of the printed field and the rim"),
    ],
    build=[
        "Flat plate, corner radius as given.",
        "Cut one opening for every control from assembly.json.",
        "Hairlines run along x on the decks.",
    ],
    unknown=["true thickness"],
)
# Bottom pan: the outlines come straight from the to-scale bottom view of the sister unit DDJ-RB; the level of the grip floor and the depth of the screws from photos of the SB2 with solved cameras.
U = P.drawing("work/rb-bottom.json", "RBSV")
low = lambda v, note="", tol=0.15: drw(v, "RBSV", note, tol)
WELLS = [
    (35.02, 132.12),
    (37.05, 29.99),
    (33.06, 250.29),
    (107.15, 71.59),
    (107.15, 258.79),
    (178.21, 250.28),
    (181.26, 132.18),
    (220.29, 71.59),
    (290.38, 25.02),
    (304.34, 132.17),
    (304.34, 250.28),
    (375.45, 258.79),
    (435.56, 30.05),
    (446.57, 250.28),
    (447.54, 132.17),
]
RIBS, GRIP, PLATE_WELLS, PY = (7.51, 12.54, 17.56), 13.5, (107.15, 220.29), 133.63
loc = lambda x, y: (round(x - MX, 2), round(y - PY, 2))
flip = lambda L: [[-x, y] for x, y in L][::-1]
TRAY = both([[2.69, 17.0], [2.69, 13.74], [26.0, 1.42], [27.4, 0.82], [28.9, 0.43], [30.6, 0.3]])
INNER = both([[4.6, 25], [4.6, 16.0], [26.8, 3.9], [28.9, 2.9], [30.6, 2.8]])
grip_floor = [list(loc(x, y)) for x, y in U["F112"].pts]
GRIPS = [dict(box=[26, 104, 8], at=[s * 225.1, 0, 9.0], within=dict(pts=TRAY, d=262)) for s in (-1, 1)]
for s, L in ((-1, grip_floor), (1, flip(grip_floor))):
    GRIPS += [
        dict(xy=L, h=GRIP + 2, at=[0, 0, -2], cut=True),
        dict(pts=[[round(s * (MX - x), 2), z] for x, z in ((20.9, GRIP), (27.0, 0.6), (27.0, -2), (20.9, -2))], d=85.7, cut=True),
    ]
BARS = [
    dict(cyl=[1.93, 68.1], at=[round(s * (MX - x), 2), -34.05, GRIP - 0.2], axis=[0, 1, 0], within=dict(box=[482, 262, 16]))
    for s in (-1, 1)
    for x in RIBS
]
POCKETS = [
    dict(box=[11.2, 11.2, 1.0], at=[*loc(x, y), -0.2], r=0.3, cut=True)
    for x, y in ((47.06, 17.02), (435.51, 17.02), (241.31, 133.62), (47.06, 250.30), (435.51, 250.30))
]
P.part(
    "bottom_pan",
    "Bottom pan with sloped ends and finger grips (chassis)",
    "panel",
    dict(
        w=low(477.25, "F561: x 2.69 to 479.94"),
        d=low(262.1, "F561: y 2.58 to 264.68"),
        h=est(16.7, "the upper ends of its slopes reach up behind the lower edge of the end walls", 1),
    ),
    dims=dict(
        floor_above_desk=drw(1.7, "M7l", "floor line", 0.1),
        gap_to_the_walls=drw(0.4, "RBSV+M7l", "dark gap between the walls and the pan; the end view shows .6", 0.2),
        floor_thickness=est(2.5, "usual wall of a moulded case", 0.5),
        end_slope_deg=drw(28.2, "M7r", "follows the walls", 0.3),
        grip_x0=low(2.78, "F294: outer edge of the grip at the left end; the right end is its mirror image"),
        grip_x1=low(27.16, "F294: inner edge, in the slope"),
        grip_y0=low(84.16, "F294; the end view shows 84.34"),
        grip_y1=low(183.18, "F294; the end view shows 182.98"),
        grip_corner_r=low(6.6, "F294", 0.5),
        grip_floor_x1=low(21.09, "F112: the floor of the grip ends here, the inner wall leans from here to grip_x1"),
        grip_floor_y0=low(86.53, "F112 at x 16.5"),
        grip_floor_y1=low(180.83, "F112 at x 16.5"),
        grip_floor_above_desk=photo(
            14.9, "UBOT+UBOT2", "the floor is level: the drawn outlines laid on two photos with solved cameras", 1.0
        ),
        grip_rib_w=low(1.93, "F131 to F133"),
        grip_rib_len=low(70.04, "F131 to F133"),
        grip_rib_count=low(3, "in each grip", 0),
        grip_rib_pitch=low(5.02, "F131 to F133"),
        grip_rib_h=est(0.9, "half round bars", 0.3),
        screw_well_dia=low(8.5, "13 wells"),
        screw_well_dia_in_plate=low(7.9, "the two wells in the printed plate"),
        screw_head_depth=photo(
            20, "UFOOT", "glint of the head seen through the well, camera solved; the same as on the sister unit", 3
        ),
        screw_head_depth_in_plate=photo(8, "UPLATE15", "both heads in the wells of the type plate, camera solved", 1.5),
        foot_pocket_w=low(11.2, "square pocket of each foot"),
        foot_pocket_depth=est(0.3, "the plate of the foot looks out of it", 0.2),
        print_field_x0=photo(65.8, "UBOT+UBOT2", "smooth field that carries the print", 0.7),
        print_field_x1=photo(276.5, "UBOT+UBOT2", "smooth field", 0.7),
        print_field_y0=photo(17.0, "UBOT+UBOT2", "smooth field", 0.7),
        print_field_y1=photo(118.0, "UBOT+UBOT2", "smooth field", 0.7),
        **{
            f"{n}_{e}": photo(v, "UBOT+UBOT2", t + " two units agree within .3", 0.4)
            for n, t, q in (
                ("type_plate_frame", "white frame, line .45, dividers at y 52.3, 66.2 and 77.0;", (209.8, 23.8, 272.7, 92.7)),
                ("serial_sticker", "white sticker between printed corner marks;", (216.4, 95.5, 266.3, 115.8)),
                ("fcc_frame", "white frame, corner r 1, four lines of small print;", (69.1, 23.6, 196.1, 47.7)),
                ("ices_frame", "small white frame;", (69.1, 50.0, 111.3, 58.9)),
            )
            for e, v in zip(("x0", "y0", "x1", "y1"), q)
        },
    ),
    profile=dict(
        kind="solids",
        what="shell with sloped ends; a finger grip with a level floor in each slope and three half round bars in it; 15 screw wells with their posts; five square pockets for the feet. x and y from the middle of the case, heights from the lower edge of the walls",
        c="drw",
        src="RBSV+M7r",
        tol=0.2,
        base="lower edge of the front and rear wall, 1.4 mm above the desk",
        solids=[dict(pts=TRAY, d=262.1), dict(pts=INNER, d=257, cut=True)]
        + [dict(cyl=[11, 24], at=[*loc(x, y), 0.5], colour="#131314") for x, y in WELLS]
        + GRIPS
        + [
            dict(
                cyl=[7.9 if x in PLATE_WELLS else 8.5, 9.9 if x in PLATE_WELLS and y < 100 else 21.7],
                at=[*loc(x, y), -1],
                cut=True,
            )
            for x, y in WELLS
        ]
        + POCKETS
        + BARS,
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour="#131314",
    finish="fine matt grain; the printed field is smooth",
    maker_part="DNK6471",
    refs=[
        ("RBSV", "bottom view to scale: outline, grips, ribs, wells, pockets of the feet"),
        ("UBOT", "whole bottom straight on"),
        ("UBOT2", "whole bottom of a second unit, 1200 px"),
        ("UFOOT", "foot, wells and grain close up"),
        ("UPLATE", "printed type plate"),
        ("UPLATE15", "the older print and two screws"),
        ("M7l", "floor, gap to the walls and the grip in the slope"),
        ("SM28", "number 36 on the exploded view: posts and ribs inside"),
        ("LEFT", "slope and grip under the left end"),
    ],
    detail=[
        "Both ends slope up at 28 degrees to the lower edge of the end walls.",
        "Each slope has a finger grip 99 mm long. Its floor is level, so it is flush at the outer edge and about 11 mm deep on the inside; the inner wall leans.",
        "Three half round bars 70 mm long run along the floor of each grip.",
        "15 round screw wells: 13 are 8.5 mm wide with the head about 20 mm deep (they look black), the two in the printed field are 7.9 mm wide with the head 8 mm deep.",
        "White print on the smooth field at the rear, read with the rear edge up as seen from below (x runs from right to left then). Type plate: frame 62.9 x 68.9 mm with a blank maker logo zone (x 215.5 to 267.1, y 28.4 to 35.9) and lines of capitals 2.4 mm high: DJ CONTROLLER MODEL DDJ-SB2 (y 40.4 to 42.8), CONTRÔLEUR POUR DJ MODÈLE DDJ-SB2 (44.6 to 47.0), the same in Chinese (48.4 to 51.0); MADE IN MALAYSIA (54.0 to 56.6), FABRIQUÉ EN MALAISIE (58.0 to 60.4), Chinese (62.0 to 65.0); 5 V ⎓ 500 mA (70.3 to 72.8); three lines with the maker's name (79.3 to 91.0): leave these blank.",
        "Left of it, seen from below to the right: a framed block of four lines about the FCC rules, below it a small frame CAN ICES-3 (B)/NMB-3(B), two addresses under thin rules (y 55.0 and 77.3, x 141.3 to 196.4) and two rows of approval marks (y 66.5 to 76.6 and 84.0 to 98.5). Write neutral small print there or leave the marks out; never copy the serial number or the key of the sticker.",
        "The print of 2015 differs: the 5 V line stands above the maker's name and the frame is taller.",
    ],
    build=[
        "Shell with the outline of the lower case, 2.5 mm thick, 0.4 mm short of the front and rear wall.",
        "Cut the two finger grips and set the bars in them.",
        "Cut 15 screw wells with posts behind them.",
        "Cut the five square pockets for the feet.",
        "Smooth field for the print.",
    ],
    unknown=["ribs inside"],
)
P.part(
    "foot",
    "Square rubber foot",
    "foot",
    dict(
        w=low(10.59, "plate"),
        d=low(10.59, "plate"),
        h=low(1.9, "lower face of the plate 1.5 mm above the desk, plus the part in the pocket", 0.3),
    ),
    dims=dict(
        pad_w=drw(9.38, "M7r+M7l", "F267 F363 at the plate", 0.15),
        pad_lower_w=drw(8.98, "M7r+M7l", "F267 F363 at its lower face", 0.15),
        plate_lower_face_z=drw(1.5, "M7r+M7l", "above the desk", 0.1),
        pad_lower_face_z=drw(0.5, "M7r+M7l", "above the desk", 0.1),
        dome_dia=drw(5.39, "M7r", "F103", 0.15),
        dome_h=drw(0.5, "M7r", "F103", 0.1),
        pocket_w=low(11.2, "square pocket in the pan"),
    ),
    profile=dict(
        kind="solids",
        what="heights from the desk: dome, square pad with leaning sides, plate",
        c="drw",
        src="M7r+M7l+RBSV",
        tol=0.1,
        base="desk",
        solids=[
            dict(inset=[[0.2, 0.5], [0, 1.14], [0, 1.5]], w=9.38, d=9.38, r=0.5),
            dict(box=[10.59, 10.59, 0.4], at=[0, 0, 1.5], r=0.4),
            dict(rz=[[0, 0], [0.9, 0.05], [1.57, 0.15], [2.14, 0.3], [2.33, 0.43], [2.695, 0.5], [2.695, 0.8], [0, 0.8]]),
        ],
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0d",
    finish="matt",
    maker_part="VEB1349",
    detail=[
        "A square plate, on it a square pad with leaning sides, on that a small round dome; only the dome touches the desk.",
        "It sits in a shallow square pocket of the pan, with a gap of 0.3 mm round it.",
    ],
    refs=[
        ("UFOOT", "foot in its pocket close up"),
        ("RBSV", "five feet to scale"),
        ("M7r", "three feet across"),
        ("M7l", "three feet along the depth"),
        ("SM28", "number 10 on the exploded view"),
    ],
    build=["Square plate, pad and dome as given.", "Set it into its pocket."],
)

# ---- keys ------------------------------------------------------------------------------------------------------------------
OFF = "Unlit, the clear body looks light grey; the colour comes only from the light inside."


def key(
    id, name, hole, body, top, h, colour, light, refs, bevel=0.5, kind="button", type_="button", style="framed", travel=0.4, **kw
):
    """hole, body, top: drawing shapes (opening in the cover, widest outline of the key, flat top)"""
    a, b, c = hole, body, top
    r = lambda q, v: q.r if "corner_r" in q.d else drw(v, q.src, "drawn corner", 0.2)
    P.part(
        id,
        name,
        kind,
        dict(w=b.w, d=b.h, h=h, corner_r=r(b, 0.5)),
        dims=dict(
            opening_w=a.w,
            opening_d=a.h,
            opening_corner_r=r(a, 1.2),
            top_w=c.w,
            top_d=c.h,
            top_bevel=drw(bevel, "M7r+M7l", "corner of the elevation", 0.1),
            **kw.pop("dims", {}),
        ),
        look=dict(dict(type=type_, style=style), **({"light": light} if light else {}), **kw.pop("look", {})),
        profile=dict(
            kind="rounded box",
            inset=kw.pop("inset", None) or [[0, -2.0], [0, round(float(h) - bevel, 2)], [bevel, round(float(h), 2)]],
            base="top face; the body goes on down through the opening",
            c="drw",
            src="M7r+M7l+M8",
            tol=0.1,
        ),
        material=kw.pop("material", "clear plastic body, black printed top"),
        colour=colour,
        finish=kw.pop("finish", "gloss print on top, polished clear sides"),
        motion=dict(
            kind="press",
            axis="z",
            travel_mm=est(travel, "tact switch DSG1079 under the key" if kind != "pad" else "rubber sheet with contacts", 0.3),
        ),
        refs=refs,
        detail=kw.pop("detail", []) + ([OFF] if light else []),
        light=(
            dict(colour=light, where=kw.pop("where", "the whole clear body and the dash; the black print on top stays dark"))
            if light
            else None
        ),
        build=[
            "Rounded box with a small bevel on the upper edge.",
            "Let the body go down through the opening in the cover; leave the narrow black gap round it.",
        ]
        + kw.pop("build", []),
        **kw,
    )


RED, AMBER, GREEN, BLUE = "#f0283c", "#f5a01c", "#7be31a", "#2a6cf0"
KEYH = drw(1.5, "M7l+M7r", "F174 F106 on the end view, F74 on the rear view", 0.1)
PADH = drw(2.0, "M7l+M7r", "pads and mode keys in both elevations", 0.1)
key(
    "key_fx",
    "FX key 1, 2, 3",
    K["F55"],
    K["F56"],
    K["F58"],
    KEYH,
    "red edge, black top",
    RED,
    [
        ("M8", "three outlines and the dash"),
        ("M7l", "height"),
        ("HERO", "keys at the left deck"),
        ("C_LOAD", "edge and print of a key of this size"),
    ],
    maker_part="DAC2952",
    dims=dict(window_w=K["F60"].w, window_d=K["F60"].h, dash_w=K["F59"].w, dash_d=K["F59"].h),
    detail=["Black window on the top, in its middle a clear dash 5 x 1 mm that lights."],
)
key(
    "key_dash",
    "KEY LOCK and VINYL key",
    K["F37"],
    K["F38"],
    K["F40"],
    KEYH,
    "red edge, black top",
    RED,
    [("M8", "three outlines and the dash"), ("C_TRANS", "VINYL key close up"), ("HERO", "keys at the left deck")],
    maker_part="DAC3152",
    dims=dict(window_w=K["F42"].w, window_d=K["F42"].h, dash_w=K["F41"].w, dash_d=K["F41"].h),
    detail=["Looks the same as the FX keys; the mounting frame inside differs."],
)
key(
    "key_load",
    "LOAD key",
    B["F7"],
    B["F5"],
    B["F8"],
    KEYH,
    "#141415",
    None,
    [("M8b", "plan with the lines of its curved top"), ("M7r", "height"), ("C_LOAD", "left key close up")],
    maker_part="DAC3151",
    style="rubber",
    material="black plastic",
    finish="satin black",
    look=dict(cap_color="#141415"),
    inset=[[0, -2.0], [0, 0.45], [0.08, 0.53], [0.53, 1.06], [1.1, 1.3], [1.7, 1.42], [2.5, 1.5]],
    dims=dict(top_edge_h=drw(1.06, "M7l", "front and rear edge of the top", 0.1)),
    detail=["Not lit. The top is domed from front to back: 1.06 mm high at its front and rear edge, 1.5 mm along the middle."],
)
key(
    "key_cue_small",
    "Headphones CUE key",
    X["F725"],
    X["F726"],
    X["F728"],
    photo(1.5, "HERO+LOW+RIGHTHI", "not in the elevations; solved cameras", 0.2),
    "amber",
    AMBER,
    [("M9", "plan"), ("C_XF", "keys beside the level window"), ("HERO", "both keys")],
    maker_part="DAC2662",
    style="clear",
    material="clear plastic, no print",
    finish="polished",
    detail=["The whole key is clear, without a print; its name stands on the panel."],
    where="the whole key",
)
key(
    "key_mode",
    "Pad mode key",
    K["F650"],
    K["F651"],
    K["F653"],
    PADH,
    "red edge, black top",
    RED,
    [("M8", "plan"), ("M7r", "height"), ("C_PADS", "mode keys close up"), ("C_TRANS", "HOT CUE key")],
    maker_part="DEB2016",
    material="translucent rubber, black printed top",
    finish="satin print",
    dims=dict(print_w=K["F660"].w, print_d=K["F660"].h),
    detail=["Part of one rubber sheet with the pads and the four big keys below them."],
)
key(
    "pad",
    "Performance pad",
    K["F572"],
    K["F573"],
    K["F575"],
    PADH,
    "red edge, black top",
    RED,
    [("M8", "plan"), ("M7r", "height"), ("C_PADS", "pads close up"), ("HERO", "pads at an angle")],
    kind="pad",
    type_="performance_pad",
    maker_part="DEB2016",
    material="translucent rubber, black printed top",
    finish="satin print",
    dims=dict(print_w=T["F1858"].w, print_d=T["F1858"].h),
    look=dict(photo_color=RED),
    travel=1.0,
)
for id, name, col, code in (
    ("key_play", "PLAY/PAUSE key", "green", GREEN),
    ("key_cue", "CUE key", "amber", AMBER),
    ("key_sync", "SYNC key", "amber", AMBER),
    ("key_shift", "SHIFT key", "amber", AMBER),
):
    f = dict(
        key_play=(1833, 1834, 1835, 1836),
        key_cue=(1837, 1838, 1839, 1841),
        key_sync=(1842, 1843, 1844, 1846),
        key_shift=(1847, 1848, 1849, 1851),
    )[id]
    key(
        id,
        name,
        T[f[0]],
        T[f[1]],
        T[f[2]],
        PADH,
        f"{col} edge, black top",
        code,
        [("M8", "plan"), ("M7r", "height"), ("C_PADS", "keys of the same sheet close up"), ("HERO", "lower row of keys")],
        maker_part="DEB2016",
        material="translucent rubber, black printed top",
        finish="satin print",
        dims=dict(print_w=T[f[3]].w, print_d=T[f[3]].h),
        travel=1.0,
    )


def round_key(id, name, dia, hole, top, h, colour, light, refs, dims=None, **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(opening_dia=hole, top_dia=top, top_bevel=drw(0.5, "M8", "from the body to the flat top", 0.1), **(dims or {})),
        look=dict(type="button", style="round_icon", hole_dia=plain(hole), light=light),
        profile=dict(
            kind="revolve",
            rz=[
                [0, -2.0],
                [round(float(dia) / 2, 2), -2.0],
                [round(float(dia) / 2, 2), round(float(h) - 0.5, 2)],
                [round(float(top) / 2, 2), round(float(h), 2)],
                [0, round(float(h), 2)],
            ],
            base="top face; the body goes on down through the opening",
            c="drw",
            src="M8+M7l",
            tol=0.15,
        ),
        colour=colour,
        material="clear plastic body, black printed top",
        finish="gloss print on top, polished clear sides",
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch DSG1079 under the key", 0.3)),
        refs=refs,
        light=dict(colour=light, where="edge band and lettering; the black print stays dark"),
        detail=kw.pop("detail", []) + [OFF],
        **kw,
    )


round_key(
    "key_deck",
    "DECK 3 / DECK 4 key",
    K["F52"].w,
    K["F49"].w,
    drw(9.0, "M8", "flat top", 0.1),
    photo(1.4, "HERO+LOW+RIGHTHI", "solved cameras; the end drawing shows 1.0", 0.2),
    "amber edge, black top",
    AMBER,
    [("M8", "plan with the groove round its field"), ("HERO", "left key"), ("SM28", "number 23 with its frame")],
    dims=dict(print_dia=K["F54"].w),
    maker_part="DAC3098",
    build=["Turn the outline.", "It stands in a field 16.0 x 20.8 mm that a black groove cuts out of the panel."],
)
round_key(
    "key_trans",
    "PAD TRANS key",
    K["F639"].w,
    K["F637"].w,
    K["F640"].w,
    drw(1.0, "M7r", "F70", 0.1),
    "blue edge, black top",
    BLUE,
    [("M8", "plan with the ring and the well"), ("C_TRANS", "key close up"), ("SM28", "number 21")],
    dims=dict(print_w=K["F644"].w, print_d=K["F644"].h, well_dia=K["F636"].w, ring_dia=K["F645"].w),
    maker_part="DAC2951",
    detail=[
        "Stands in a black dished well 14.4 mm wide with a red printed ring round it.",
        "ON is left clear in the black print.",
    ],
    build=["Turn the outline.", "Dish the panel from 14.4 mm down to the 11.4 mm opening."],
)
round_key(
    "key_fade",
    "FILTER FADE key",
    K["F639"].w,
    T["F3967"].w,
    T["F3968"].w,
    drw(1.0, "M7r", "F70: the same piece as PAD TRANS", 0.15),
    "red edge, black top",
    RED,
    [("M9", "plan with its well"), ("C_XF", "key close up"), ("SM28", "number 21")],
    dims=dict(print_w=T["F3969"].w, print_d=T["F3969"].h, well_w=T["F3966"].w, well_d=T["F3966"].h),
    maker_part="DAC2951",
    same_as="key_trans",
    detail=[
        "The same piece as PAD TRANS with a red light. Its well is a circle 16.4 mm wide that is cut straight at the front and the rear (13.4 mm)."
    ],
    build=["Turn the outline.", "Dish the panel from the edge of the well down to the opening."],
)

# ---- knobs and caps ----------------------------------------------------------------------------------------------------------
KN = [
    [3.56, 0],
    [3.56, 1.2],
    [7.506, 1.2],
    [7.506, 2.2],
    [6.155, 3.0],
    [6.057, 4.19],
    [5.99, 5.22],
    [5.9, 6.3],
    [5.82, 7.37],
    [5.75, 8.44],
    [5.68, 9.51],
    [5.61, 10.59],
    [5.55, 11.66],
    [5.5, 12.73],
    [5.445, 13.81],
    [5.395, 14.88],
    [5.355, 15.95],
    [5.315, 17.03],
    [5.28, 18.1],
    [4.66, 18.72],
    [0, 18.72],
]
TK = [
    [3.56, 0],
    [3.56, 1.2],
    [6.506, 1.2],
    [6.506, 2.4],
    [4.604, 3.1],
    [4.45, 4.77],
    [4.42, 5.08],
    [4.3, 6.43],
    [4.19, 7.78],
    [4.075, 9.13],
    [3.975, 10.48],
    [3.875, 11.83],
    [3.79, 13.18],
    [3.26, 13.71],
    [0, 13.71],
]
BK = [[6.81, 0], [6.81, 1.27], [6.06, 1.3], [5.32, 11.51], [4.81, 12.07], [0, 12.07]]


def flutes(r0, z0, r1, z1, R, skip=()):
    """12 shallow round grooves, their bottom r0 from the axis at height z0 and r1 at height z1; R: radius of the groove"""
    lean, out = math.atan2(r0 - r1, z1 - z0), []
    for k in range(12):
        if k * 30 in skip:
            continue
        a = math.radians(k * 30)
        u = (math.sin(a), -math.cos(a))
        L = (z1 - z0) + 3
        out += [
            dict(
                cyl=[2 * R, round(L, 2)],
                at=[round(u[0] * (r0 + R), 3), round(u[1] * (r0 + R), 3), z0],
                axis=[round(-u[0] * math.sin(lean), 4), round(-u[1] * math.sin(lean), 4), round(math.cos(lean), 4)],
                cut=True,
            )
        ]
    return out


def pointer(pts, w, colour="#ececec"):
    return dict(pts=pts, d=w, turn=90, colour=colour)  # drawn in the plane through the axis; minus = toward the rear edge


def knob_profile(L, cuts, point, what):
    return dict(
        kind="solids", what=what, c="drw", src="M7r+M9+M7l", tol=0.12, base="top face", solids=[dict(rz=L)] + cuts + point
    )


KP = [
    [0.3, 18.3],
    [0.3, 19.18],
    [-4.3, 19.18],
    [-4.95, 19.04],
    [-5.5, 18.66],
    [-5.86, 18.1],
    [-6.0, 17.57],
    [-6.74, 2.7],
    [-5.6, 2.7],
    [-4.6, 17.5],
    [-4.2, 18.3],
]
TP = [
    [0.3, 13.3],
    [0.3, 14.21],
    [-3.2, 14.21],
    [-3.75, 14.0],
    [-4.08, 13.5],
    [-4.2, 13.0],
    [-4.93, 2.8],
    [-4.1, 2.8],
    [-3.2, 13.3],
]
KREF = [
    ("M7r", "side outline and pointer"),
    ("M9", "plan with 12 flutes and the pointer"),
    ("C_FILTER", "FILTER knob close up"),
    ("HERO", "knobs at an angle"),
]
MOT = dict(kind="rotate", axis="z", range_deg=drw(300, "M9", "end marks at 210 and 150 degrees", 3))
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=drw(12.32, "M9", "F4", 0.1),
        skirt_dia=X["F20"].w,
        h=drw(18.72, "M7r", "top of the cap above the panel", 0.1),
        top_dia=drw(9.32, "M9", "edge of the flat top", 0.15),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#101012", body_color="#0c0c0d", ribs=12),
    dims=dict(
        hub_dia=drw(7.12, "M7r", "F332: the piece between the panel and the knob", 0.1),
        underside_above_panel=drw(1.2, "M7r", "F332", 0.1),
        skirt_h=drw(1.0, "M7r", "upright edge of the skirt", 0.1),
        pointer_w=drw(1.1, "M7r+M9", "F291 F28", 0.05),
        pointer_flat_w=drw(0.6, "M7r", "F287", 0.05),
        pointer_top_above_panel=drw(19.2, "M7r+M7l", "19.22 and 19.18", 0.08),
        pointer_proud_of_side=drw(0.7, "M7l", "F59 against F89", 0.1),
        pointer_starts_behind_axis=drw(-0.3, "M7l", "F100: it starts 0.3 mm on the far side of the axis", 0.1),
        flute_pitch_deg=drw(30, "M9", "F11 F12 F21 F35 F43", 0.5),
        flute_w=drw(1.88, "M9", "F11: chord at the lower end", 0.05),
        flute_depth=drw(0.25, "M9", "F11: 5.905 to 5.66", 0.05),
        flute_z0=drw(4.7, "M7r", "they end round between 4.19 and 5.22", 0.4),
    ),
    profile=knob_profile(
        KN,
        flutes(5.66, 4.9, 4.94, 18.1, 1.84),
        [pointer(KP, 1.1)],
        "turned body with 12 flutes and a raised white pointer; the first point is the hub that carries it 1.2 mm above the panel",
    ),
    material="plastic",
    colour="#0c0c0d",
    finish="satin black, white pointer",
    maker_part="DAA1324",
    detail=[
        "12 shallow flutes from 4.7 mm up to the top edge.",
        "The white pointer is a raised rib: from just behind the axis over the top, round the edge with a 1.6 mm radius and down the side to the skirt.",
        "The skirt floats 1.2 mm above the panel on a 7.1 mm hub.",
    ],
    motion=MOT,
    mount="push fit on the 6 mm shaft of the control DCS1128 (est)",
    refs=KREF,
    build=["Turn the outline.", "Cut 12 round flutes at 30 degree steps.", "Add the pointer rib and bevel it to 0.6 mm on top."],
    unknown=["shaft bore"],
)
P.part(
    "trim_knob",
    "TRIM knob",
    "knob",
    dict(
        dia=drw(9.21, "M9", "F531", 0.1),
        skirt_dia=X["F530"].w,
        h=drw(13.71, "M7r", "top of the cap above the panel", 0.1),
        top_dia=drw(6.52, "M9", "F595", 0.15),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#101012", body_color="#0c0c0d", ribs=12),
    dims=dict(
        hub_dia=drw(7.12, "M7r", "F331", 0.1),
        underside_above_panel=drw(1.2, "M7r", "F331", 0.1),
        skirt_h=drw(1.2, "M7r", "upright edge of the skirt", 0.1),
        pointer_w=drw(0.8, "M7r", "F89 F90", 0.05),
        pointer_flat_w=drw(0.4, "M7r", "F284", 0.05),
        pointer_top_above_panel=drw(14.21, "M7r", "F88", 0.1),
        pointer_reach_r=drw(4.93, "M9", "F532", 0.05),
        flute_pitch_deg=drw(30, "M9", "F533 to F542", 0.5),
        flute_w=drw(1.24, "M9", "F537: chord at the lower end", 0.05),
        flute_depth=drw(0.15, "M9", "F537: 4.41 to 4.26", 0.05),
    ),
    profile=knob_profile(
        TK,
        flutes(4.26, 5.0, 3.63, 13.18, 1.36),
        [pointer(TP, 0.8)],
        "turned body with 12 flutes and a raised white pointer; the first point is the hub that carries it 1.2 mm above the panel",
    ),
    material="plastic",
    colour="#0c0c0d",
    finish="satin black, white pointer",
    maker_part="DAA1351",
    detail=["The same shape as the big knob, smaller and shorter."],
    motion=MOT,
    mount="push fit on the 6 mm shaft of the control DCS1128 (est)",
    refs=[
        ("M7r", "side outline and pointer"),
        ("M9", "plan with flutes and pointer"),
        ("C_LOAD", "left TRIM knob close up"),
        ("HERO", "both knobs at an angle"),
    ],
    build=["Turn the outline.", "Cut 12 round flutes.", "Add the pointer rib."],
    unknown=["shaft bore"],
)
P.part(
    "browse_knob",
    "BROWSE knob",
    "encoder",
    dict(
        dia=B["F51"].w,
        h=est(12.1, "height of the same maker's part DAA1273 in the DDJ-SB3 drawing; to be proved on the photos", 0.4),
        ring_dia=B["F16"].w,
    ),
    look=dict(type="encoder", style="encoder_small fluted", cap_color="#101012", ribs=12),
    dims=dict(
        flange_dia=B["F52"].w,
        top_edge_dia=drw(10.64, "M8b", "F43 to F48", 0.1),
        top_flat_dia=drw(9.62, "M8b", "F58 F59", 0.1),
        flute_pitch_deg=drw(30, "M8b", "F28 to F73", 0.5),
        flute_w=drw(1.82, "M8b", "F65: chord at the lower end", 0.05),
        flute_depth=drw(0.21, "M8b", "F65", 0.05),
        well_outer_dia=B["F16"].w,
        well_floor_dia=B["F17"].w,
        ring_outer_dia=B["F85"].w,
        ring_inner_dia=B["F84"].w,
    ),
    profile=dict(
        kind="solids",
        what="turned body with 12 flutes",
        c="drw",
        src="M8b",
        tol=0.4,
        base="top face",
        solids=[dict(rz=BK)] + flutes(5.72, 1.4, 5.05, 11.5, 2.0),
    ),
    material="plastic",
    colour="#0c0c0d",
    finish="satin black, no pointer",
    maker_part="DAA1273",
    detail=[
        "12 flutes from the flange to the top edge.",
        "It stands in a deep black well 17.2 mm wide; a white ring 0.4 mm wide is printed round the well.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)),
    refs=[("M8b", "plan with flutes, flange, well and ring"), ("C_XF", "the middle of the mixer"), ("HERO", "knob in its well")],
    build=["Turn the outline.", "Cut 12 round flutes.", "Well in the cover, white ring on the panel."],
    unknown=["depth of the well", "detents per turn"],
)
TCW = [[-8.01, 1.2], [-7.45, 7.55], [-7.28, 9.48], [-6.735, 10.51], [6.735, 10.51], [7.28, 9.48], [7.45, 7.55], [8.01, 1.2]]
half = [
    [-9.01, 1.2],
    [-8.85, 2.74],
    [-8.62, 3.15],
    [-8.18, 3.2],
    [-7.59, 3.24],
    [-7.02, 3.35],
    [-6.48, 3.54],
    [-5.97, 3.78],
    [-5.5, 4.09],
    [-5.07, 4.45],
    [-4.69, 4.87],
    [-4.36, 5.32],
    [-4.1, 5.82],
    [-3.89, 6.36],
    [-3.75, 6.92],
    [-3.69, 7.51],
    [-3.52, 9.7],
    [-3.3, 10.05],
    [-2.97, 10.19],
    [-1.5, 10.42],
    [0, 10.5],
]
TCN = half + [[-y, z] for y, z in half[-2::-1]]
up = lambda L: [[a, round(1.2 + (z - 1.2) * 1.0215, 2)] for a, z in L]  # the drawn outline is 0.2 mm too low
P.part(
    "tempo_cap",
    "TEMPO slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F15"].w,
            d=T["F15"].h,
            h=photo(10.7, "REAR+LEFT", "10.74 and 10.82 on the two straight views; the drawings have 10.5", 0.2),
            color="#121213",
            finish="satin",
            line=True,
            line_color="#e8e8e8",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=drw(1.2, "M7r+M7l", "F331 F413", 0.1),
        top_w=drw(13.47, "M7r", "flat top", 0.1),
        ridge_d=drw(7.38, "M7l", "F92 to F240 at 7.5 mm", 0.1),
        lip_h=drw(3.2, "M7l", "F56: front and rear lip", 0.1),
        line_w=T["F16"].w,
        line_d=T["F16"].h,
        stem_d=drw(4.59, "M7l", "F413: the stem between panel and cap", 0.1),
        stem_w=est(1.2, "steel lever of the slider", 0.4),
    ),
    profile=dict(
        kind="two outlines",
        what="seen from the front and from the end",
        wide=up(TCW),
        narrow=up(TCN),
        c="drw",
        src="M7r+M7l",
        tol=0.12,
        base="top face; the cap starts 1.2 mm above it",
    ),
    material="plastic",
    colour="#121213",
    finish="satin black, white line across the ridge",
    maker_part="DNK6530",
    detail=[
        "Saddle: a ridge 7.4 mm deep in the middle; both sides sweep down in a hollow curve to lips 3.2 mm high.",
        "The white line 13.4 x 0.8 mm runs over the ridge and stops short of both ends.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=drw(45.05, "M11", "first to last line of the scale", 0.2)),
    refs=[
        ("M7l", "end outline with the hollow sides"),
        ("M7r", "outline from the rear"),
        ("M11", "plan and line"),
        ("HERO", "cap in its slot"),
    ],
    build=["Cut the body that both outlines share.", "Round the edges 0.4 mm.", "White line on the ridge."],
)
FCW = [
    [-10.41, 1.2],
    [-9.815, 14.78],
    [-9.55, 15.6],
    [-9.0, 16.1],
    [-8.315, 16.21],
    [8.315, 16.21],
    [9.0, 16.1],
    [9.55, 15.6],
    [9.815, 14.78],
    [10.41, 1.2],
]
FCN = [[-4.505, 1.2], [-3.225, 13.95], [-2.515, 16.21], [2.515, 16.21], [3.225, 13.95], [4.505, 1.2]]
P.part(
    "fader_cap",
    "Cap of the channel faders and the crossfader",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F3929"].w,
            d=T["F3929"].h,
            h=drw(16.21, "M7r+M7l", "top above the panel", 0.1),
            color="#0e0e0f",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=drw(1.2, "M7r", "lower edge", 0.1),
        top_w=drw(16.63, "M7r", "flat top", 0.1),
        top_corner_r=drw(1.5, "M7r", "upper corners", 0.2),
        top_d=drw(5.03, "M7r", "flat top seen from the side", 0.1),
        shoulder_d=drw(6.45, "M7r", "at 13.95 mm", 0.1),
        line_w=drw(1.55, "M7r", "white insert", 0.05),
        line_top_h=drw(15.84, "M7r", "top of the white insert: 0.37 mm below the top of the cap", 0.1),
        line_w_bottom=drw(1.05, "M7r", "at the lower edge", 0.1),
    ),
    profile=dict(
        kind="two outlines",
        what="seen along its short side and along its long side",
        wide=FCW,
        narrow=FCN,
        c="drw",
        src="M7r+M7l",
        tol=0.12,
        base="top face; the cap starts 1.2 mm above it",
    ),
    material="plastic",
    colour="#0e0e0f",
    finish="satin black, white insert as the line",
    maker_part="DAC2684, DAC2685, DNK6009",
    detail=[
        "Wedge 9.0 mm deep at the base and 5.0 mm at the top.",
        "The white line is a piece of its own (DAC2685) that lies in a groove over the top and down both faces, 0.4 mm below the top.",
    ],
    motion=dict(kind="slide", travel_mm=drw(39.04, "M11", "first to last line of the scale", 0.2)),
    refs=[
        ("M7r", "outline from both sides"),
        ("M11", "plan"),
        ("C_XF", "crossfader close up"),
        ("SM28", "numbers 19, 20 and 34"),
    ],
    build=[
        "Cut the body that both outlines share.",
        "Cut the 1.55 mm groove over the top and down both faces and lay the white insert in it.",
    ],
)

# ---- jog wheel ---------------------------------------------------------------------------------------------------------------
JO = [
    [65.92, 0],
    [65.92, 0.2],
    [65.68, 1.24],
    [65.5, 1.8],
    [59.95, 12.03],
    [59.44, 13.12],
    [58.57, 13.61],
    [56.3, 13.61],
    [56.27, 13.2],
    [55.97, 13.2],
    [55.97, 9.0],
    [50, 9.0],
    [50, 0],
]
SCOOP = [
    [-7.25, -0.5],
    [-7.25, 0.2],
    [-6.6, 4.0],
    [-5.6, 7.2],
    [-4.7, 9.4],
    [-3.9, 10.9],
    [-2.6, 11.75],
    [0, 12.03],
    [2.6, 11.75],
    [3.9, 10.9],
    [4.7, 9.4],
    [5.6, 7.2],
    [6.6, 4.0],
    [7.25, 0.2],
    [7.25, -0.5],
]
scoops = [
    dict(
        pts=SCOOP,
        d=8.0,
        at=[round(64.25 * math.sin(math.radians(a)), 3), round(-64.25 * math.cos(math.radians(a)), 3), 0],
        turn=round(a, 3),
        cut=True,
    )
    for a in [90 + 360 / 21 * k for k in range(21)]
]
JREF = [
    ("M8", "plan with 21 scoops"),
    ("M7r", "side view with the scoops"),
    ("C_JOG", "right jog close up"),
    ("HERO", "rim and scoops at an angle"),
]
P.part(
    "jog_rim",
    "Jog wheel: rim",
    "jog",
    dict(
        dia=T["F1488"].w,
        top_dia=T["F1490"].w,
        h=drw(13.61, "M7r", "top of the rim above the panel", 0.1),
        recess_dia=T["F1377"].w,
        hub_dia=T["F1495"].w,
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact scalloped metal",
        top_finish="metal",
        top_color="#9a9a9c",
        rim_color="#a9a9ab",
        hub_color="#0a0a0b",
        scallops=21,
        scallop_len_mm=13.0,
    ),
    dims=dict(
        opening_dia=T["F1378"].w,
        rim_top_edge_dia=T["F1489"].w,
        scallop_count=drw(21, "M8", "counted", 0),
        scallop_pitch_deg=drw(17.14, "M8", "360 / 21", 0.05),
        first_scallop_deg=drw(90, "M8", "a scoop points straight to the right, clockwise from the rear edge", 0.3),
        scallop_width_bottom=drw(14.5, "M7r+M8", "at the lower edge, r 65.9", 0.2),
        scallop_width_top=drw(7.8, "M7r+M8", "7.3 to 8.4 at r 60.3", 0.5),
        scallop_h=drw(12.03, "M7r", "upper end above the panel", 0.1),
        scallop_back_r=drw(60.25, "M8", "back wall from the axis", 0.2),
        ring_outer_dia=T["F1377"].w,
        ring_inner_dia=T["F1378"].w,
        plate_seat_dia=T["F1469"].w,
    ),
    profile=dict(
        kind="solids",
        what="turned body with 21 finger scoops",
        c="drw",
        src="M7r+M8",
        tol=0.15,
        base="top face",
        solids=[dict(rz=JO)] + scoops,
    ),
    material="plastic, painted",
    colour="#a9a9ab",
    finish="silver paint with a fine satin grain",
    maker_part="DNK6346",
    detail=[
        "The side leans in 28 degrees, from 131.8 mm at the foot to 119.9 mm at 12 mm height, then a rounded edge.",
        "21 scoops, wide at the bottom, narrow at the top; each has an upright back wall and a half-moon ceiling.",
        "It stands in a black dished ring: 142.4 mm outside, 134.4 mm inside.",
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.0, "the touch plate is a sensor, it does not move", 0.2)
    ),
    refs=JREF,
    build=["Turn the outline.", "Cut 21 scoops.", "Lay the plate into the top.", "Black dished ring round it in the cover."],
    unknown=["depth of the ring round the jog"],
)
P.part(
    "jog_plate",
    "Jog wheel: metal plate",
    "jog",
    dict(dia=T["F1487"].w, h=est(0.5, "thin metal sheet on tape", 0.2)),
    look=dict(type="jog_plate"),
    dims=dict(
        edge_outer_dia=T["F1469"].w,
        print_outer_dia=T["F1495"].w,
        print_ring_outer=T["F1494"].w,
        print_ring_inner=T["F1820"].w,
        print_middle_ring_outer=T["F1493"].w,
        print_middle_ring_inner=T["F1492"].w,
        tick_r0=drw(12.35, "M8", "120 ticks", 0.1),
        tick_r1=drw(13.93, "M8", "120 ticks", 0.1),
        tick_count=drw(120, "M8", "counted", 0),
        block_r0=drw(20.7, "M8", "72 blocks, inner row", 0.1),
        block_r1=drw(24.3, "M8", "72 blocks, outer row", 0.1),
        block_count=drw(72, "M8", "counted, two rows", 0),
        bar_r0=drw(16.7, "M8", "36 bars", 0.1),
        bar_r1=drw(20.3, "M8", "36 bars", 0.1),
        bar_count=drw(36, "M8", "counted", 0),
        arc_outer_r0=drw(9.46, "M8", "12 arcs", 0.1),
        arc_outer_r1=drw(11.05, "M8", "12 arcs", 0.1),
        arc_inner_r0=drw(6.83, "M8", "12 arcs", 0.1),
        arc_inner_r1=drw(7.89, "M8", "12 arcs", 0.1),
    ),
    material="metal sheet",
    colour="#8f8f91",
    finish="spun, bright fan shaped highlights; black and red print in the middle",
    maker_part="DAH3038",
    refs=[
        ("M8", "plan and centre print"),
        ("C_JOG", "plate and print close up"),
        ("TOP", "both plates from above"),
        ("SM28", "number 11"),
    ],
    build=[
        "Flat disc with a radial anisotropic finish.",
        "Print in the middle: black disc 59.1 mm with a thin silver ring, then the rows of blocks, bars, ticks and arcs.",
    ],
    unknown=["true thickness"],
)

# ---- level window -------------------------------------------------------------------------------------------------------------
P.part(
    "meter_lens",
    "Channel level window",
    "lens",
    dict(w=T["F4017"].w, d=T["F4017"].h, h=est(0.3, "nearly flush with the panel on the photos", 0.2)),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        inner_w=T["F4189"].w,
        inner_d=T["F4189"].h,
        corner_r=drw(1.81, "M11", "F4017.r", 0.1),
        segment_w=drw(2.58, "M9", "two columns of dashes", 0.05),
        segment_d=drw(5.55, "M9", "eight dashes", 0.05),
        dash_w=drw(1.1, "M9", "160 dashes", 0.05),
        dash_d=drw(0.3, "M9", "160 dashes", 0.03),
        dash_pitch=drw(0.75, "M9", "eight dashes", 0.01),
        dash_column_gap=drw(1.48, "M9", "middle to middle", 0.03),
        segment_pitch=drw(8.51, "M9", "middle to middle", 0.03),
        column_pitch=drw(11.02, "M9", "channel 1 to channel 2", 0.05),
        leds_below_window_top=est(1.0, "to be read on the photos", 1.0),
    ),
    light=dict(colour="from the rear: red, amber, green, green, green", count=10),
    material="smoked acrylic",
    colour="#050506",
    finish="gloss",
    maker_part="DAH3036",
    refs=[("M9", "window with its ten segments of 2 x 8 dashes"), ("C_XF", "lit window close up"), ("SM28", "number 26")],
    build=["Thin rounded plate.", "Ten segments, each two columns of eight small dashes, glow through it."],
)

# ---- sockets and rear pieces ------------------------------------------------------------------------------------------------------
RCAZ = photo(
    16.92,
    "REAR+UREAR",
    "straight rear view; 17.1 on a used unit with a solved camera; the holes in the wall are drawn at 16.93, only the circles of the drawing sit at 16.42",
    0.25,
)


def rca(id, name, colour, code, **k):
    P.part(
        id,
        name,
        "socket",
        dict(dia=R["F302"].w, protrude=drw(4.2, "M7l", "F0 past the rear wall", 0.1)),
        look=dict(type="socket", style=f"rca_{colour}"),
        dims=dict(
            flange_dia=R["F302"].w,
            barrel_dia=R["F306"].w,
            insert_dia=R["F304"].w,
            hole_dia=R["F303"].w,
            wall_hole_dia=drw(14.15, "M7r", "F108: two round holes that touch", 0.1),
            pitch=drw(14.01, "M7r", "F302 to F305", 0.05),
            lug_hole_dia=drw(7.0, "M7r", "F259: round lug for the screw between the two holes", 0.2),
            block_behind_wall=est(2.6, "front face of the black block, seen through the holes on the photo of a used unit", 0.8),
        ),
        profile=dict(
            kind="solids",
            what="black block behind the wall, metal barrel, coloured insert with the hole for the pin",
            c="drw",
            src="M7r+M7l+UREAR",
            tol=0.2,
            base="rear wall; plus = out of the wall",
            solids=[
                dict(box=[14.0, 17.0, 7], at=[0, 0, -9.6], colour="#0a0a0b"),
                dict(cyl=[11.3, 1.3], at=[0, 0, -2.6], colour="#0a0a0b"),
                dict(cyl=[10.01, 1.8], at=[0, 0, -2.6], metal=True, colour="#b9b9bc"),
                dict(cyl=[8.31, 6.8], at=[0, 0, -2.6], bevel=0.25, metal=True, colour="#cfcfd2"),
                dict(cyl=[6.71, 3.0], at=[0, 0, 1.25], colour=code),
                dict(cyl=[3.4, 6], at=[0, 0, -1.0], cut=True),
                dict(rz=[[0, 3.2], [1.7, 3.2], [2.3, 4.3], [0, 4.3]], cut=True),
            ],
        ),
        material="nickel barrel, coloured plastic insert",
        colour=f"#cfcfd2 barrel, {code} insert, #0a0a0b block",
        finish="bright nickel",
        standard="rca-panel-jack",
        maker_part="AKB7181 (the pair)",
        refs=[
            ("M7r", "four circles, the two holes and the lug"),
            ("UREAR", "both sockets close up on a used unit: block, barrel, insert"),
            ("C_RCA", "both sockets straight on"),
            ("REAR", "position, red and white inserts"),
        ],
        detail=[
            "Through two round holes in the wall one sees a black block; out of it comes a bright metal barrel 8.3 mm wide that stands 4.2 mm out of the wall.",
            "The coloured insert is flush with the end of the barrel; its hole opens like a funnel.",
        ],
        build=["Black block 2.6 mm behind the face of the wall.", "Metal barrel, coloured insert, dark hole."],
        unknown=["true depth of the block"],
        **k,
    )


rca("rca_white", "RCA socket, left channel", "white", "#ecebe4")
rca("rca_red", "RCA socket, right channel", "red", "#c8202c", same_as="rca_white")
MOUTH = [[-4.53, 4.2], [-4.53, -2.1], [-2.55, -4.19], [2.55, -4.19], [4.53, -2.1], [4.53, 4.2]]
P.part(
    "usb_b",
    "USB type B socket with its plate",
    "socket",
    dict(
        w=R["F56"].w,
        hgt=R["F56"].h,
        recess=photo(
            2.1,
            "UREAR",
            "the plate lies as deep as the wall is thick: width of the dark reveal at the left and lower edge of the window",
            0.4,
        ),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        window_w=R["F29"].w,
        window_z0=R["F29"].z0,
        window_z1=drw(21.87, "M7r", "F59: straight part of the window", 0.1),
        tab_w=drw(5.5, "M7r", "F29: round tab of the window above the socket", 0.2),
        tab_top_z=R["F29"].z1,
        mouth_corner_w=photo(1.98, "REAR+C_USB", "both upper corners of the mouth are cut off", 0.2),
        mouth_corner_h=photo(2.1, "REAR+C_USB", "the same", 0.2),
        shell_wall=photo(0.45, "C_USB", "bright double line round the mouth", 0.15),
        tongue_w=R["F220"].w,
        tongue_h=R["F220"].h,
        tongue_behind_wall=est(4.0, "between 4 and 5 on the photo of a used unit", 1.0),
    ),
    profile=dict(
        kind="solids",
        what="metal plate behind the window of the wall, mouth of the shell with two cut corners, black tongue with four contacts; own y runs down",
        c="drw",
        src="M7r+C_USB",
        tol=0.2,
        base="rear wall; minus = into the case",
        solids=[
            dict(box=[16.0, 21.0, 0.8], at=[0, -2.4, -2.9], metal=True, colour="#b4b5b8"),
            dict(
                xy=[[-5.0, 4.65], [-5.0, -2.3], [-2.75, -4.65], [2.75, -4.65], [5.0, -2.3], [5.0, 4.65]],
                h=9,
                at=[0, 0, -11],
                metal=True,
                colour="#d2d2d4",
            ),
            dict(xy=MOUTH, h=9, at=[0, 0, -10.2], cut=True),
            dict(box=[8.9, 8.2, 0.6], at=[0, 0, -10.4], colour="#070708"),
            dict(box=[5.6, 3.19, 6.2], at=[0, -0.1, -10.2], colour="#1c1c1e"),
        ]
        + [dict(box=[1.5, 0.9, 0.3], at=[x, y, -4.2], colour="#050505") for x in (-1.35, 1.35) for y in (-0.85, 0.65)],
    ),
    material="steel plate and shell, black tongue",
    colour="#b4b5b8 plate, #070708 inside",
    finish="plated, slightly brushed",
    standard="usb-b-receptacle",
    maker_part="DKN1237",
    refs=[
        ("M7r", "window, mouth and tongue"),
        ("C_USB", "socket of a real unit straight on: plate, shell, screw"),
        ("UREAR", "socket of a used unit at an angle: depth of the plate"),
        ("REAR", "position"),
    ],
    detail=[
        "The wall has a square window 12.5 x 11.5 mm with a round tab on top; behind it lies a bright metal plate that carries the screw in the tab.",
        "On two used units the socket sits up to 0.7 mm higher in its window than drawn, on the photo of the maker as drawn.",
    ],
    build=[
        "Window with the round tab through the wall.",
        "Bright plate behind it, then the shared USB-B socket in the plate.",
        "Screw case_screw in the tab.",
    ],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=R["F288"].w, hgt=R["F288"].h, recess=est(4, "usual depth of the standard slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=R["F288"].r),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[
        ("M7r", "slot"),
        ("C_RCA", "slot beside the sockets"),
        ("UREAR", "slot on a used unit"),
        ("REAR", "slot over the lock mark"),
    ],
    build=["Rounded slot cut into the wall."],
)
TEETH = [
    [round(r * math.sin(math.pi * i / 44), 3), round(-r * math.cos(math.pi * i / 44), 3)]
    for i in range(88)
    for r in ((2.99,) if i % 2 else (2.78,))
]
P.part(
    "mic_level_knob",
    "MIC LEVEL knob",
    "knob",
    dict(dia=S["F375"].w, protrude=drw(4.7, "M7r", "F0 past the left wall", 0.1)),
    look=dict(type="knob", style="smooth", body_color="#0c0c0d"),
    dims=dict(
        cap_dia=S["F374"].w,
        wall_hole_dia=S["F371"].w,
        edge_bevel=drw(0.5, "M7r", "F0", 0.1),
        teeth=photo(44, "LEFT", "fine teeth counted on a quarter of the edge", 6),
        teeth_h=photo(0.2, "LEFT", "fine teeth", 0.1),
        notch_w=photo(0.7, "LEFT", "pointer: a dark notch in the end face", 0.15),
        notch_len=photo(1.85, "LEFT", "from the edge inwards", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="short cylinder with fine teeth, bevelled end and a notch as its pointer",
        c="drw",
        src="M7l+M7r+LEFT",
        tol=0.1,
        base="left wall",
        solids=[
            dict(xy=TEETH, h=6.7, at=[0, 0, -2], within=dict(rz=[[0, -2], [3.0, -2], [3.0, 4.2], [2.5, 4.7], [0, 4.7]])),
            dict(box=[0.7, 1.85, 1.2], at=[0, -2.1, 4.2], cut=True),
        ],
    ),
    material="plastic",
    colour="#0c0c0d",
    finish="satin black",
    maker_part="on the control DCS1111",
    motion=dict(kind="rotate", axis="x", range_deg=est(300, "usual range", 20)),
    refs=[
        ("M7l", "three circles"),
        ("LEFT", "knob between its marks: teeth and notch"),
        ("ULEFT", "knob on a used unit"),
        ("HERO", "knob in the left wall"),
    ],
    detail=["The notch points straight up in the middle position (12 o'clock)."],
    build=["Short cylinder with fine teeth and a bevelled end in an 8 mm hole.", "Cut the notch."],
)
P.part(
    "jack_635",
    "6.35 mm jack",
    "socket",
    dict(dia=S["F203"].w, protrude=drw(0.5, "M7r", "past the left wall", 0.1)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        wall_hole_dia=S["F203"].w,
        body_dia=S["F376"].w,
        body_across_flats=S["F376"].h,
        ring_outer_dia=photo(8.72, "LEFT", "gold ring", 0.15),
        ring_inner_dia=photo(6.87, "LEFT", "gold ring; F377 and F378 of the drawing: 6.42 and 7.02", 0.3),
        hole_dia=S["F377"].w,
    ),
    profile=dict(
        kind="solids",
        what="black body with a flat at the top and the bottom, gold ring with a leaning face, dark hole",
        c="drw",
        src="M7l+LEFT",
        tol=0.15,
        base="left wall",
        solids=[
            dict(cyl=[11.78, 2.6], at=[0, 0, -2.2], bevel=0.3, colour="#0b0b0c", within=dict(box=[12, 10.59, 8], at=[0, 0, -4])),
            dict(rz=[[3.21, -3], [4.36, -3], [4.36, 0.5], [3.43, 0.1], [3.21, -0.4], [3.21, -3]], metal=True, colour="#c9a24a"),
            dict(cyl=[6.42, 9], at=[0, 0, -6], cut=True),
            dict(cyl=[7.5, 0.5], at=[0, 0, -9], colour="#030303"),
        ],
    ),
    material="black plastic body, gold plated ring",
    colour="#0b0b0c body, #c9a24a ring",
    finish="satin body, bright ring",
    standard="jack-6.35-panel",
    refs=[
        ("M7l", "hole, body with two flats, ring, hole for the plug"),
        ("LEFT", "both jacks straight on"),
        ("ULEFT", "both jacks on a used unit: gold rings"),
        ("SM28", "number 40: the nut M12 (NKX2FNI) sits inside on the bracket"),
    ],
    detail=[
        "No nut is seen from outside: the nut of the parts list holds the jack on the bracket inside.",
        "A gap of 0.5 mm runs round the black body, wider above and below its two flats.",
    ],
    build=["Hole 12.8 mm wide in the wall.", "Black body with its two flats, gold ring, dark hole."],
)
P.part(
    "jack_35",
    "3.5 mm jack",
    "socket",
    dict(dia=S["F373"].w, protrude=drw(0.2, "M7r", "bush past the left wall", 0.1)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(wall_hole_dia=S["F373"].w, bush_dia=S["F394"].w, bush_top_dia=S["F392"].w, hole_dia=S["F393"].w),
    profile=dict(
        kind="solids",
        what="black bush with a small bevel in its hole",
        c="drw",
        src="M7l+M7r",
        tol=0.1,
        base="left wall",
        solids=[
            dict(rz=[[0, -4], [3.5, -4], [3.5, -0.3], [3.0, 0.2], [0, 0.2]], colour="#101010"),
            dict(cyl=[3.6, 9], at=[0, 0, -3.6], cut=True),
        ],
    ),
    material="black plastic bush",
    colour="#101010",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[
        ("M7l", "four circles"),
        ("LEFT", "jack between the two big ones"),
        ("ULEFT", "jack on a used unit"),
        ("HERO", "left end"),
    ],
    build=["Hole 8 mm in the wall, bush 7 mm in it, hole 3.6 mm."],
)
P.part(
    "case_screw",
    "Black tapping screw 3 x 10 mm",
    "screw",
    dict(
        dia=photo(
            5.1, "C_USB+UPLATE15", "4.95 on the straight close-up of the rear, 5.1 to 5.6 in the wells of the type plate", 0.4
        ),
        h=est(2.0, "usual pan head", 0.4),
    ),
    look=dict(type="screw"),
    dims=dict(
        cross_w=photo(3.4, "REAR+UPLATE15", "3.0 on the rear, 3.8 in the wells of the type plate", 0.5),
        cross_arm=photo(0.9, "REAR", "width of an arm", 0.2),
        thread_dia=drw(3.0, "SM29", "BPZ30P100: 3 mm", 0.1),
        thread_len=drw(10.0, "SM29", "BPZ30P100: 10 mm", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="low round head with a cross recess",
        c="photo",
        src="C_USB+SCREWSHOP",
        tol=0.3,
        base="under the head",
        solids=[
            dict(rz=[[0, 0], [2.55, 0], [2.55, 0.7], [2.35, 1.3], [1.75, 1.75], [0.9, 1.97], [0, 2.0]]),
            dict(box=[3.4, 0.9, 1.6], at=[0, 0, 1.0], cut=True),
            dict(box=[0.9, 3.4, 1.6], at=[0, 0, 1.0], cut=True),
        ],
    ),
    material="steel",
    colour="#1a1a1b",
    finish="black, slightly glossy",
    maker_part="BPZ30P100FTB",
    refs=[
        ("SM28", "number 45: 15 in the bottom, one drawn at the rear"),
        ("SM29", "number 45 of the parts list"),
        ("SCREWSHOP", "the screw on its own"),
        ("C_USB", "screw above the USB socket straight on"),
        ("UREAR", "both screws of the rear wall"),
        ("UPLATE15", "two screws in their wells"),
    ],
    build=["Low round head with a cross recess."],
)

# ---- placement: case ------------------------------------------------------------------------------------------------------------
P.place("top_case", "case", float(W) / 2, float(D) / 2, FOOT)
P.place("bottom_pan", "pan", MX, PY, FOOT, parent="case", note="it stands between the front and the rear wall")
P.place("top_cover", "cover", T["F82"].x, T["F82"].y, H - 2.0, parent="case")
for n, x, y in (
    ("rear_left", 47.06, 17.02),
    ("rear_right", 435.51, 17.02),
    ("middle", 241.31, 133.62),
    ("front_left", 47.06, 250.30),
    ("front_right", 435.51, 250.30),
):
    P.place(
        "foot",
        f"foot_{n}",
        low(x, "the rear drawing of the SB2 agrees within .1"),
        low(y, "the straight end view of the SB2 agrees within .1; its drawing within .3"),
        0,
        parent="pan",
    )
for i, (x, y) in enumerate(WELLS):
    deep = (
        photo(21.7 + 2.0, "UFOOT", "head 20 mm deep in its well", 3)
        if not (x in PLATE_WELLS and y < 100)
        else photo(9.8 + 2.0, "UPLATE15", "head 8 mm deep in its well", 1.5)
    )
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        low(x, "proved on two photos of the SB2"),
        low(y, "proved on two photos of the SB2"),
        deep,
        face="bottom",
        parent="pan",
    )

# ---- placement: decks -------------------------------------------------------------------------------------------------------------
JRX = photo(
    375.47,
    "TOP+FLAT",
    "black ring and rim fitted on both pictures: 375.31 to 375.62 = the left jog mirrored; the drawing has it 0.56 mm too far left",
    0.15,
)
IN = 268.34  # the right deck repeats the left one at this distance (keys, pads, FX); its outer column stands at the same distance from the right end
DECK = dict(
    deck_left=dict(
        n=3,
        fx="FX1",
        fxk=(111, 114, 117),
        lev=577,
        jog=(1488, 1487),
        slot=14,
        cap=15,
        lock=86,
        deck=97,
        vinyl=88,
        trans=1890,
        modes=(1919, 1922, 1925, 1928),
        pads=(1821, 1824, 1827, 1830),
        low=(1833, 1837, 1842, 1847),
    ),
    deck_right=dict(
        n=4,
        fx="FX2",
        fxk=(102, 105, 108),
        lev=157,
        jog=(1044, 1043),
        slot=48,
        cap=49,
        lock=83,
        deck=101,
        vinyl=91,
        trans=1904,
        modes=(1907, 1910, 1913, 1916),
        pads=(1855, 1859, 1863, 1867),
        low=(1871, 1875, 1880, 1883),
    ),
)
for s, d in DECK.items():
    m = lambda x: dict(manual_ref=f"deck {x}")
    for i, f in enumerate(d["fxk"]):
        P.put(
            "key_fx",
            f"{s}.fx{i + 1}",
            T[f],
            s,
            f'{d["fx"]} effect {i + 1}',
            label=str(i + 1),
            sublabel="SELECT",
            cap_text="—",
            manual_ref=f"effect {i + 1}",
        )
    P.put("knob", f"{s}.fx_level", T[d["lev"]], s, f'{d["fx"]} level', label="LEVEL", sublabel="BEATS", manual_ref="effect 4")
    q = T[d["slot"]]
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        T[d["cap"]],
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=q.x, y0=q.y0, y1=q.y1, w=q.w),
        scale=dict(
            x0=round(float(q.x) - 10.73, 2),
            x1=round(float(q.x) + 10.7, 2),
            y0=35.55,
            y1=80.6,
            ticks=11,
            major_every=5,
            line_mm=0.28,
            major_line_mm=1.0,
        ),
        **m("1"),
    )
    jx = JRX if s == "deck_right" else T[d["jog"][0]].x
    P.put("jog_rim", f"{s}.jog", (jx, T[d["jog"][0]].y), s, "Jog wheel", **m("2"))
    P.place("jog_plate", f"{s}.jog_plate", jx, T[d["jog"][1]].y, float(H) + 13.2, parent=f"{s}.jog")
    P.put(
        "key_dash", f"{s}.key_lock", T[d["lock"]], s, "Key lock", cap_text="—", label="KEY LOCK", sublabel="TEMPO RANGE", **m("3")
    )
    P.put("key_deck", f"{s}.deck", T[d["deck"]], s, f'Deck {d["n"]}', cap_text=str(d["n"]), sublabel="DECK", **m("4"))
    P.put("key_dash", f"{s}.vinyl", T[d["vinyl"]], s, "Vinyl mode", cap_text="—", label="VINYL", sublabel="SLIP", **m("5"))
    P.put(
        "key_trans", f"{s}.pad_trans", T[d["trans"]], s, "Pad trans", cap_text="ON", label="PAD TRANS", sublabel="TAP", **m("6")
    )
    for f, (i, a, b, k) in zip(
        d["modes"],
        (
            ("hot_cue", "HOT CUE", "HOTCUE5-8", 7),
            ("auto_loop", "AUTO LOOP", "ROLL", 8),
            ("manual_loop", "MANUAL LOOP", "CUE LOOP", 9),
            ("sampler", "SAMPLER", "BANK", 10),
        ),
    ):
        P.put("key_mode", f"{s}.mode_{i}", T[f], s, f"{a.title()} mode", cap_text=a, sublabel=b, **m(k))
    for i, f in enumerate(d["pads"]):
        P.put("pad", f"{s}.pad{i + 1}", T[f], s, f"Pad {i + 1}", label=("IN", "OUT", "EXIT", "1/2X")[i], **m("11"))
    for f, (i, a, b, k) in zip(
        d["low"],
        (("play", "PLAY/PAUSE", None, 12), ("cue", "CUE", None, 13), ("sync", "SYNC", "OFF", 14), ("shift", "SHIFT", None, 15)),
    ):
        P.put(
            f"key_{i}",
            f"{s}.{i}",
            T[f],
            s,
            a.title(),
            **dict(m(k), **(dict(cap_icon="play_pause") if i == "play" else dict(cap_text=a, **({"sublabel": b} if b else {})))),
        )
# ---- placement: mixer -----------------------------------------------------------------------------------------------------------------
for c, load, ids, slot, cap, cue in (
    (1, 734, (738, 199, 367, 409, 619), 3927, 3929, 929),
    (2, 736, (803, 451, 493, 535, 661), 3866, 3868, 931),
):
    P.put("key_load", f"mixer.load_{c}", T[load], "mixer", f"Load, deck {c}", label="LOAD", manual_ref="browser 1")
    for f, i, k in zip(ids, ("trim", "hi", "mid", "low", "filter"), (1, 2, 2, 2, 3)):
        P.put(
            "trim_knob" if i == "trim" else "knob",
            f"mixer.{i}_{c}",
            T[f],
            "mixer",
            f"{i.upper()}, channel {c}",
            label=i.upper(),
            manual_ref=f"mixer {k}",
        )
    P.put("key_cue_small", f"mixer.cue_{c}", T[cue], "mixer", f"Headphones cue, channel {c}", label="CUE", manual_ref="mixer 4")
    q = T[slot]
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        T[cap],
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=q.x, y0=q.y0, y1=q.y1, w=q.w),
        scale=dict(
            x0=round(float(q.x) - 12.91, 2),
            x1=round(float(q.x) + 12.93, 2),
            y0=172.68,
            y1=211.72,
            ticks=11,
            major_every=10,
            line_mm=0.28,
            major_line_mm=1.0,
        ),
        manual_ref="mixer 6",
    )
P.put(
    "browse_knob",
    "mixer.browse",
    T["F869"],
    "mixer",
    "Browse, press to go on",
    label="BROWSE",
    sublabel="BACK",
    manual_ref="browser 2",
)
P.put("knob", "mixer.master_level", T["F241"], "mixer", "Master level", label="MASTER LEVEL", manual_ref="mixer 9")
P.put("knob", "mixer.phones_mix", T["F283"], "mixer", "Headphones mix", label="MIX", manual_ref="mixer 10")
P.put("knob", "mixer.phones_level", T["F325"], "mixer", "Headphones level", label="LEVEL", manual_ref="mixer 11")
P.put(
    "meter_lens",
    "mixer.level_meter",
    T["F4017"],
    "mixer",
    "Channel level",
    label="CH LEVEL",
    leds=dict(
        count=5,
        pitch=8.51,
        y0=164.2,
        columns=[235.79, 246.81],
        w=2.58,
        d=5.55,
        colors=["#fb3a3e", "#fdaf4c", "#7be31a", "#7be31a", "#7be31a"],
        shape="two columns of eight dashes 1.1 x 0.3 mm, 0.75 mm apart",
    ),
    manual_ref="mixer 5",
)
P.put(
    "key_fade", "mixer.filter_fade", T["F3967"], "mixer", "Filter fade", cap_text="ON", label="FILTER FADE", manual_ref="mixer 7"
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    T["F3990"],
    "mixer",
    "Crossfader",
    cap=dict(
        w=T["F3990"].w,
        d=T["F3990"].h,
        h=drw(16.21, "M7r+M7l", "the same piece as the channel fader cap", 0.1),
        color="#0e0e0f",
        finish="satin",
        line=True,
        line_color="#f0f0f0",
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=T["F3989"].y, x0=T["F3989"].x0, x1=T["F3989"].x1, w=T["F3989"].h),
    scale=dict(x0=219.81, x1=262.82, y0=233.87, y1=259.7, ticks=9, major_every=4, line_mm=0.28, major_line_mm=1.0),
    manual_ref="mixer 8",
)
# ---- placement: rear and left end ----------------------------------------------------------------------------------------------------------
P.put(
    "rca_white",
    "rear.master_l",
    (R["F302"].x, RCAZ),
    "rear",
    "Master out, left",
    face="rear",
    label="L",
    style="rca_white",
    manual_ref="rear 3",
)
P.put(
    "rca_red",
    "rear.master_r",
    (R["F305"].x, RCAZ),
    "rear",
    "Master out, right",
    face="rear",
    label="R",
    style="rca_red",
    manual_ref="rear 3",
)
P.put("kensington", "rear.lock", R["F288"], "rear", "Kensington security slot", face="rear", manual_ref="rear 2")
P.put("usb_b", "rear.usb", R["F56"], "rear", "USB", face="rear", label="USB", manual_ref="rear 1")
# the words for the pieces of the left end stand on the top face, beside the edge
P.put("mic_level_knob", "left.mic_level", S["F375"], "left", "Microphone level", face="left", manual_ref="side 1")
P.put("jack_635", "left.mic", S["F203"], "left", "Microphone in", face="left", manual_ref="side 2")
P.put("jack_35", "left.phones_35", S["F373"], "left", "Headphones, 3.5 mm", face="left", manual_ref="side 3")
P.put("jack_635", "left.phones_635", S["F372"], "left", "Headphones, 6.35 mm", face="left", manual_ref="side 3")
P.place(
    "case_screw",
    "rear.usb_screw",
    drw(199.35, "M7r", "middle of the round tab", 0.3),
    photo(2.1, "UREAR", "it lies on the plate behind the wall", 0.4),
    photo(23.5, "C_USB+REAR", "23.4 on the close-up of a real unit, 23.6 on the straight rear view", 0.3),
    face="rear",
    parent="case",
)
P.place(
    "case_screw",
    "rear.rca_screw",
    drw(63.24, "M7r", "middle of the lug", 0.1),
    photo(3.5, "UREAR", "its head lies 1.5 mm behind the wall: shifted 1.2 mm sideways in the lug, camera solved", 0.6),
    photo(23.88, "REAR", "straight rear view", 0.2),
    face="rear",
    parent="case",
)

# ---- printing --------------------------------------------------------------------------------------------------------------------------
# Words and marks are read off the drawings. The right deck repeats the left one: its places were read again on the studio photo (TOP).
WHITE, INK, DRED, RLINE = "#e2e2e2", "#141415", "#a4323a", "#b03a42"
OUTER, TRANS, SCALE = (
    438.57,
    402.10,
    407.20,
)  # what the right deck adds to the left one: outer column, PAD TRANS group, "- 0 +" of the TEMPO scale (it stands on the other side)
L3 = lambda q, dx: [round(q[0] + dx, 2), q[1], round(q[2] + dx, 2), q[3]]
sr = lambda dx, s: "TOP+" + s if dx else s


def say(t, x0, y0, x1, y1, dx=0.0, s="M8", **k):
    P.print(
        "printed_text",
        L3((x0, y0, x1, y1), dx),
        sr(dx, s),
        text=t,
        size_mm=k.pop("size_mm", round(y1 - y0, 2)),
        color=k.pop("color", WHITE),
        **k,
    )


def field(t, box, letters, dx=0.0, s="M8", color=WHITE, **k):
    P.print(
        "printed_box",
        L3(box, dx),
        sr(dx, s),
        text=t,
        text_rect=L3(letters, dx),
        size_mm=round(letters[3] - letters[1], 2),
        text_color=INK,
        color=color,
        corner_r=k.pop("corner_r", 0.3),
        **k,
    )


def line(pts, w, dx=0.0, s="M8", color=WHITE, **k):
    xs, ys = [p[0] + dx for p in pts], [p[1] for p in pts]
    P.print(
        "printed_line",
        [round(min(xs) - w / 2, 2), round(min(ys) - w / 2, 2), round(max(xs) + w / 2, 2), round(max(ys) + w / 2, 2)],
        sr(dx, s),
        points=[[round(x, 2), y] for x, y in zip(xs, ys)],
        line_mm=w,
        color=color,
        **k,
    )


def arc(c, r_mid, a0, a1, w0, w1, s, color, **k):
    R0 = r_mid + max(w0, w1) / 2
    P.print(
        "printed_arc",
        [round(c[0] - R0, 2), round(c[1] - R0, 2), round(c[0] + R0, 2), round(c[1] + R0, 2)],
        s,
        centre=[round(c[0], 2), round(c[1], 2)],
        r_outer=round(R0, 2),
        r_middle_of_line=r_mid,
        arcs=[dict(a0=a0, a1=a1, w0=w0, w1=w1)],
        color=color,
        **k,
    )


SH = "second use of the key, together with SHIFT"
for s, d in DECK.items():
    r = s == "deck_right"
    dx, do, dt, ds = (IN, OUTER, TRANS, SCALE) if r else (0.0, 0.0, 0.0, 0.0)
    jx, jy = float(JRX if r else T[d["jog"][0]].x), float(T[d["jog"][0]].y)
    # effects
    say("FX2", 370.52, 14.92, 380.41, 18.92, 0.0, "TOP+FLAT") if r else say("FX1", 102.94, 14.94, 111.50, 18.91, 0.0, "M10")
    P.print(
        "printed_frame",
        L3((46.55, 16.83, 167.70, 33.06), dx),
        sr(dx, "M10"),
        title=d["fx"],
        color=RLINE,
        line_mm=0.40,
        corner_r=1.0,
        gaps_top=[[round(99.72 + dx, 2), round(114.53 + dx, 2)]],
        lower_pieces=[
            [round(a + dx, 2), round(b + dx, 2)] for a, b in ((46.55, 53.46), (70.68, 83.50), (100.72, 113.54), (163.25, 167.70))
        ],
        note="rect = middle of the line; open at its name and, on the lower side, at the keys and the knob",
    )
    for t, x0, y0, x1, y1 in (
        ("1", 61.31, 25.39, 62.34, 27.83),
        ("2", 91.25, 25.34, 92.92, 27.82),
        ("3", 121.19, 25.44, 122.91, 27.97),
    ):
        say(t, x0, y0, x1, y1, dx, "M10")
    for a in (0.0, 30.035, 60.07):
        field("SELECT", (54.75 + a, 38.03, 69.40 + a, 41.04), (56.90 + a, 38.49, 67.36 + a, 40.62), dx, "M10", note=SH)
    say("LEVEL", 141.09, 18.98, 151.36, 21.46, dx, "M10")
    field("BEATS", (152.87, 18.73, 164.43, 21.73), (154.29, 19.16, 163.01, 21.29), dx, "M10", note=SH)
    c = (152.19 + dx, 33.04)
    for i, (a0, a1, w0, w1, m) in enumerate(
        (
            (-150.5, -91.2, 0.43, 0.43, 9.09),
            (-88.8, -46.5, 0.44, 0.58, 9.14),
            (-43.8, -1.5, 0.61, 0.71, 9.19),
            (1.3, 43.7, 0.76, 1.31, 9.25),
            (46.3, 88.9, 1.38, 1.72, 9.36),
            (91.4, 152.0, 1.76, 1.86, 9.54),
        )
    ):
        arc(
            c,
            m,
            a0,
            a1,
            w0,
            w1,
            sr(dx, "M10"),
            RLINE,
            note=f"red level scale round the LEVEL knob, piece {i + 1} of 6; each piece is wider than the one before"
            + ("; a cross line .4 mm wide closes the thin end, out to r 10.5" if not i else ""),
        )
    # tempo scale, jog words
    say("TEMPO", 15.92, 23.73, 28.04, 26.35, do)
    for t, y0, y1, x0, x1 in (
        ("−", 35.30, 35.80, 36.45, 38.95),
        ("0", 56.74, 59.28, 36.86, 38.55),
        ("+", 79.35, 81.85, 36.45, 38.95),
    ):
        say(t, x0, y0, x1, y1, ds)
    ys = [round(40.06 + 2.2533 * i, 2) for i in range(7)] + [round(62.57 + 2.2517 * i, 2) for i in range(7)]
    P.print(
        "printed_dots",
        L3((37.40, 39.76, 38.00, 76.38), ds),
        sr(ds, "M8"),
        points=[[round(37.70 + ds, 2), y] for y in ys],
        dot_mm=0.60,
        color=WHITE,
        note="between - and 0 and between 0 and +",
    )
    P.print(
        "printed_arc",
        L3((47.23, 49.62, 76.71, 74.02), dx),
        sr(dx, "M8"),
        centre=[round(jx, 2), jy],
        r_inner=73.15,
        r_outer=76.64,
        arcs=[dict(a0=-47.9, a1=-31.4, w0=3.49, w1=3.49)],
        text="SEARCH",
        text_with_signs="− SEARCH +",
        text_color=INK,
        letters_r=74.9,
        size_mm=2.13,
        letters_from_deg=-46.9,
        letters_to_deg=-32.3,
        color=WHITE,
        note="white field along the jog, second use of the jog with SHIFT; a thin arrow leaves each end",
    )
    for a0, a1, tip, barb in ((-52.9, -47.9, -54.88, -52.0), (-31.4, -26.6, -24.58, -27.4)):
        arc(
            (jx, jy),
            73.39,
            a0,
            a1,
            0.46,
            0.46,
            sr(dx, "M8"),
            WHITE,
            head=dict(tip=[73.2, tip], barb=[74.43, barb], shape="half an arrow head: only the side away from the jog"),
            note="arrow at the end of the SEARCH field; head = [radius, degrees]",
        )
    say("−", 58.45, 175.79, 60.39, 176.18, dx)
    say("REV", 56.17, 178.10, 62.87, 180.59, dx)
    say("+", 154.12, 174.86, 156.11, 176.85, dx)
    say("FWD", 151.66, 178.01, 159.12, 180.50, dx)
    for a0, a1, tip, barb, m in ((-146.4, -135.5, -150.6, -146.9, 73.56), (135.4, 146.2, 150.42, 146.4, 73.72)):
        arc(
            (jx, jy),
            m,
            a0,
            a1,
            0.41,
            0.41,
            sr(dx, "M8"),
            WHITE,
            head=dict(tip=[m - 0.2, tip], barb=[74.9, barb], shape="half an arrow head: only the side away from the jog"),
            note="thin arrow that follows the jog; head = [radius, degrees]",
        )
    # outer column
    say("KEY", 18.82, 93.11, 25.48, 95.59, do)
    say("LOCK", 17.57, 96.56, 26.85, 99.17, do)
    field(
        "TEMPO RANGE",
        (14.70, 109.25, 29.35, 114.75),
        (17.26, 109.72, 26.99, 114.31),
        do,
        lines=[
            dict(text="TEMPO", rect=L3((17.26, 109.72, 26.99, 111.85), do)),
            dict(text="RANGE", rect=L3((17.48, 112.18, 26.97, 114.31), do)),
        ],
        note=SH + "; two lines of letters 2.13 mm high",
    )
    P.print(
        "printed_box",
        L3((14.02, 121.25, 30.04, 142.07), do),
        sr(do, "M8"),
        color="#050505",
        corner_r=1.91,
        inner=L3((14.72, 121.95, 29.34, 141.37), do),
        inner_color="#1b1b1d",
        depth_mm=est(0.4, "reads as a narrow groove on the photos", 0.3),
        note="groove 0.7 mm wide round the DECK key; the field inside is glossy",
    )
    say("DECK", 17.40, 136.69, 26.65, 139.29, do)
    say("VINYL", 17.21, 147.72, 27.04, 150.21, do)
    field("SLIP", (14.71, 160.22, 29.35, 163.23), (19.16, 160.65, 25.06, 162.80), do, color=DRED, note=SH)
    # pad trans
    w = 402.35 if r else 0.0
    say("PAD TRANS", 29.02, 167.46, 44.70, 170.04, w)
    field("TAP", (45.97, 167.18, 51.54, 170.18), (46.65, 167.70, 50.84, 169.68), w, note=SH)
    arc((40.25 + dt, 179.62), 7.96, 0, 360, 0.40, 0.40, sr(dt, "M8"), RLINE, note="thin red ring round the well of PAD TRANS")
    link = [(42.31, 187.50), (44.30, 195.13), (44.42, 195.46), (44.67, 195.66), (45.05, 195.73), (45.96, 195.73)]
    line(
        [(884.70 - x if r else x, y) for x, y in link],
        0.40,
        0.0,
        "TOP+M8" if r else "M8",
        RLINE,
        note="red line from the ring to the " + ("SAMPLER" if r else "HOT CUE") + " key",
    )
    for y in (195.79, 216.32):
        for a, b in ((72.19, 78.00), (104.23, 110.03), (136.27, 142.07)):
            line([(a, y), (b, y)], 0.41, dx, "M8", RLINE, note="red line that ties the keys of a row together")
    for t, *q in (
        ("IN", 47.20, 201.08, 49.60, 203.09),
        ("OUT", 78.80, 201.03, 84.50, 203.13),
        ("EXIT", 110.70, 201.08, 116.61, 203.08),
        ("1/2X", 142.91, 201.03, 149.11, 203.13),
    ):
        say(t, *q, dx)
    for t, b, q in (
        ("HOTCUE5-8", (52.56, 200.51, 71.59, 203.51), (54.19, 200.95, 70.21, 203.10)),
        ("ROLL", (91.41, 200.54, 103.63, 203.54), (94.18, 200.96, 101.26, 203.11)),
        ("CUE LOOP", (118.65, 200.51, 135.67, 203.51), (120.32, 200.95, 134.40, 203.09)),
        ("BANK", (155.69, 200.51, 167.71, 203.51), (158.01, 200.99, 165.62, 203.04)),
    ):
        field(t, b, q, dx, color=DRED, note=SH)
    # on the keys: level = height of the key
    say(str(d["n"]), 20.68, 127.74, 23.44, 131.79, do, level=1.0, color=AMBER, lit=True)
    say("ON", 37.73, 178.30, 42.57, 180.98, dt, level=1.0, color="#5aa0ff", lit=True)
    for t, *q in (
        ("HOT CUE", 51.14, 194.41, 66.45, 197.10),
        ("AUTO LOOP", 81.00, 194.36, 101.39, 197.05),
        ("MANUAL LOOP", 112.75, 194.36, 133.82, 197.05),
        ("SAMPLER", 146.76, 194.36, 163.51, 197.05),
    ):
        say(t, *q, dx, level=2.0, color="#ff4a55", lit=True)
    for a, code in (
        (0.0, GREEN),
        (32.04, AMBER),
    ):  # PLAY and CUE: the black print leaves a clear tab at the upper left that is cut off at 45 degrees
        P.print(
            "printed_box",
            L3((47.26 + a, 233.99, 70.89 + a, 254.62), dx),
            sr(dx, "M8"),
            level=2.0,
            color="#0d0d0e",
            corner_r=0.25,
            note="black print on the key",
        )
        P.print(
            "printed_fill",
            L3((47.26 + a, 233.99, 60.90 + a, 239.77), dx),
            sr(dx, "M8"),
            level=2.0,
            color=code,
            lit=True,
            points=[
                [round(x + a + dx, 2), y]
                for x, y in (
                    (47.26, 233.99),
                    (65.67, 233.99),
                    (65.30, 234.07),
                    (64.98, 234.26),
                    (59.97, 238.95),
                    (59.55, 239.30),
                    (59.09, 239.55),
                    (58.20, 239.76),
                    (57.92, 239.77),
                    (47.26, 239.77),
                )
            ],
            note="clear tab in the black print, true outline in points: the light of the key shows here",
        )
    say("▶/❚❚", 48.66, 235.33, 57.99, 238.17, dx, level=2.0, color=INK, note="dark, on the clear tab")
    say("CUE", 80.42, 235.24, 88.48, 238.27, dx, level=2.0, color=INK, note="dark, on the clear tab")
    field(
        "|◄",
        (80.91, 240.76, 86.92, 243.78),
        (82.54, 241.28, 85.43, 243.24),
        dx,
        color=AMBER,
        level=2.0,
        lit=True,
        note="clear field in the black print: back to the start, with SHIFT",
    )
    say("SYNC", 112.94, 235.48, 122.23, 238.12, dx, level=2.0, color=AMBER, lit=True)
    field(
        "OFF",
        (113.12, 240.76, 119.96, 243.77),
        (113.97, 241.26, 119.02, 243.26),
        dx,
        color=AMBER,
        level=2.0,
        lit=True,
        note="clear field in the black print: " + SH,
    )
    field(
        "SHIFT",
        (145.19, 235.34, 154.80, 238.35),
        (146.06, 235.81, 153.93, 237.90),
        dx,
        color=AMBER,
        level=2.0,
        lit=True,
        note="clear field in the black print",
    )
# left edge of the panel: words for the pieces in the left end
say("MIC", 14.64, 172.21, 20.82, 174.82)
say("LEVEL", 14.65, 175.69, 24.97, 178.17)
line([(4.40, 175.22), (7.91, 175.22)], 0.40, note="points to the MIC LEVEL knob in the left end")
P.print(
    "printed_icon",
    [9.24, 172.34, 12.11, 178.29],
    "M8",
    icon="wedge",
    points=[[9.24, 178.29], [12.11, 178.29], [12.11, 172.34]],
    color=WHITE,
    note="filled triangle, low at the left, high at the right",
)
say("MIC", 14.66, 197.00, 20.84, 199.61)
line([(4.40, 198.25), (10.91, 198.25)], 0.40, note="points to the MIC jack in the left end")
P.print("printed_icon", [14.82, 226.58, 19.02, 231.61], "M8", icon="headphones", color=WHITE)
line(
    [(4.40, 220.27), (10.71, 220.27), (10.71, 238.30), (4.40, 238.30)],
    0.40,
    note="bracket for both headphone jacks in the left end",
)
P.brand([449.3, 202.9, 472.5, 208.6], "TOP", "software partner logo, right deck")
P.brand([448.2, 248.5, 472.8, 252.9], "TOP", "model name, right deck")
say("PERFORMANCE", 449.4, 237.1, 471.5, 239.3, 0.0, "TOP")
say("DJ CONTROLLER", 448.5, 240.6, 472.4, 242.8, 0.0, "TOP")
# mixer
P.brand([222.0, 4.8, 261.9, 10.6], "TOP+FLAT", "maker logo")
CH = 69.09
for x in (185.36, 297.24):
    line([(x, 7.46), (x, 259.86)], 0.60, 0.0, "M11", note="line between a deck and the mixer")
say("LOAD", 236.74, 15.51, 245.86, 18.13, 0.0, "M9")
[line([(236.40, y), (246.21, y)], 0.30, 0.0, "M9", note="above and below LOAD") for y in (14.17, 19.47)]
say("◄", 214.47, 16.12, 216.87, 17.52, 0.0, "M9")
say("►", 265.73, 16.12, 268.13, 17.52, 0.0, "M9")
say("BROWSE", 233.87, 25.23, 248.73, 27.85, 0.0, "M9")
field("BACK", (233.97, 48.91, 248.62, 51.91), (237.53, 49.37, 245.19, 51.49), 0.0, "M9", note=SH)
arc((241.30, 38.35), 9.36, 0, 360, 0.40, 0.40, "M9", WHITE, note="ring round the well of the BROWSE knob")


def scale(x, y, r, dot, dashes, what, zero="line", skip=()):
    P.print(
        "printed_dots",
        [round(x - dashes[1], 2), round(y - dashes[1], 2), round(x + dashes[1], 2), round(y + dashes[1], 2)],
        "M9",
        centre=[round(x, 2), round(y, 2)],
        r_mm=r,
        dot_mm=dot,
        angles_deg=[a for a in range(-120, 121, 30) if a not in skip and not (a == 0 and zero == "line")],
        end_dashes=dict(angles_deg=[-150, 150], r0=dashes[0], r1=dashes[1], w=0.5),
        color=WHITE,
        note=what,
    )
    zero == "line" and line(
        [(round(x, 2), round(y - 10.58, 2)), (round(x, 2), round(y - 7.50, 2))], 0.51, 0.0, "M9", note="mark for the middle"
    )


for c, ids in ((0, (738, 199, 367, 409, 619)), (1, (803, 451, 493, 535, 661))):
    a = c * CH
    xk, yk = float(T[ids[0]].x), float(T[ids[0]].y)
    scale(xk, yk, 8.02, 0.80, (6.3, 8.0), "scale of the TRIM knob", zero="dot")
    say("TRIM", 202.45, 21.14, 210.73, 23.63, a, "M9")
    say("HI", 205.29, 45.52 + 0.44 * c, 208.24, 48.00 + 0.44 * c, round(CH - 0.01, 2) if c else 0, "M9")
    say("MID", 203.66, 72.29, 209.76, 74.78, a, "M9")
    say("LOW", 202.96, 99.63, 210.50, 102.24, a, "M9")
    say("FILTER", 201.22, 127.52, 212.58, 130.00, a, "M9")
    say("MIN", 197.26, 41.06, 202.12, 43.05, round(69.08 * c, 2), "M9")
    say("MAX", 211.36, 41.06, 217.49, 43.05, a, "M9")
    for f, y0 in zip(ids[1:4], (69.44, 96.27, 123.10)):
        scale(float(T[f].x), float(T[f].y), 9.82, 1.0, (7.5, 10.0), "scale of an EQ knob")
        say("MIN", 196.02, y0, 200.88, round(y0 + 1.99, 2), round(69.08 * c, 2), "M9")
        say("MAX", 212.65, y0, 218.78, round(y0 + 1.99, 2), round(69.08 * c, 2), "M9")
    say("LPF", 195.04, 149.95, 199.85, 151.94, a, "M9")
    say("HPF", 213.29, 149.95, 218.52, 151.94, a, "M9")
    xk, yk = float(T[ids[4]].x), float(T[ids[4]].y)
    for a0, a1, w0, w1 in ((-148.1, -2.5, 1.50, 0.59), (2.5, 148.1, 0.59, 1.50)):
        arc(
            (xk, yk), 9.2, a0, a1, w0, w1, "M9", RLINE, note="red scale of the FILTER knob: thin at the middle, wide at both ends"
        )
    say("EQ", *((189.55, 85.40, 194.12, 88.23), (288.57, 85.40, 293.14, 88.23))[c], 0.0, "M9")
    for y0, y1, foot in ((59.92, 84.24, 59.92), (89.16, 113.52, 113.52)):
        u, v = ((193.37, 191.77), (289.04, 290.64))[c]
        line(
            [(u, foot), (v, foot), (v, y1 if foot == y0 else y0)],
            0.45,
            0.0,
            "M9",
            note="bracket that ties HI, MID and LOW together",
        )
    [
        P.print(
            "printed_line",
            [round(x0 + a, 2), 159.50, round(x1 + a, 2), 161.50],
            "M9",
            color=WHITE,
            line_mm=2.0,
            note="bar beside the channel number",
        )
        for x0, x1 in ((193.84, 202.86), (210.66, 219.68))
    ]
    say(*(("1", 205.55, 158.57, 207.19, 162.47), ("2", 274.48, 158.53, 277.15, 162.50))[c], 0.0, "M9")
    for i, y0 in enumerate((171.50, 175.60, 179.31, 183.45, 187.16, 191.14, 195.06, 199.02, 202.94, 206.87, 210.75)):
        x0, x1 = ((189.51, 192.34), (290.24, 293.07))[c] if not i else ((190.44, 191.83), (291.16, 292.56))[c]
        say(str(10 - i), x0, y0, x1, round(y0 + 2.03, 2), 0.0, "M9")
    field(
        "CH FADER START",
        (193.84, 219.41, 219.68, 222.43),
        (195.09, 219.86, 218.60, 221.99),
        round(69.14 * c, 2),
        "M9",
        color=DRED,
        note="second use of the fader with SHIFT",
    )
hx, f1, f2, f3 = float(T["F241"].x), float(T["F241"].y), float(T["F283"].y), float(T["F325"].y)
scale(
    hx,
    f1,
    9.82,
    1.0,
    (7.5, 10.0),
    "scale of MASTER LEVEL; a bracket takes the place of the dots at 60, 90 and 120 degrees",
    zero="dot",
    skip=(60, 90, 120),
)
scale(hx, f2, 9.82, 1.0, (7.5, 10.0), "scale of HEADPHONES MIX")
scale(hx, f3, 9.82, 1.0, (7.5, 10.0), "scale of HEADPHONES LEVEL", zero="dot")
arc(
    (hx, f1),
    9.95,
    58,
    122,
    0.70,
    0.70,
    "M9",
    WHITE,
    end_ticks=dict(r0=9.2, r1=10.9, angles_deg=[58, 90, 122], w=0.5),
    note="bracket on the scale of MASTER LEVEL with a tick at each end and in the middle",
)
for t, *q in (
    ("MASTER LEVEL", 228.81, 55.13, 254.50, 57.93),
    ("−∞", 231.50, 78.67, 236.69, 80.86),
    ("0", 247.15, 78.64, 248.68, 80.85),
    ("HEADPHONES MIX", 228.08, 81.88, 254.90, 84.65),
    ("CUE", 229.68, 105.45, 235.43, 107.73),
    ("MASTER", 243.60, 105.45, 255.10, 107.73),
    ("HEADPHONES LEVEL", 227.54, 108.80, 255.08, 111.57),
    ("MIN", 230.47, 132.52, 235.51, 134.70),
    ("MAX", 247.10, 132.52, 253.50, 134.70),
    ("CUE", 230.21, 139.98, 237.17, 142.59),
    ("CUE", 245.23, 139.98, 252.19, 142.59),
    ("CH LEVEL", 233.16, 154.65, 249.66, 157.26),
    ("FILTER FADE", 231.05, 205.57, 251.95, 208.06),
):
    say(t, *q, 0.0, "M9")
import json as _json

DOTS = [
    [round(f["x"], 2), round(f["y"], 2)]
    for f in _json.load(open(os.path.join(P.raw, "work/mixer.json")))["features"]
    if f["kind"] == "circle" and f["w"] < 0.35 and f.get("fill") == "#231f20" and 226 < f["x"] < 257 and 53 < f["y"] < 137
]
P.print(
    "printed_dots",
    [226.45, 53.29, 256.15, 136.25],
    "M9",
    points=DOTS,
    dot_mm=0.25,
    color="#8c8c8e",
    note=f"{len(DOTS)} fine dots behind the three middle knobs: 1.40 mm apart in a row, rows 0.70 mm apart, every second row shifted by 0.70 mm; left out under the knobs and round the words",
)
say("ON", 238.78, 214.95, 243.62, 217.63, 0.0, "M9", level=1.0, color="#ff4a55", lit=True)
for pts, w, t in (
    ([(238.60, 226.95), (241.30, 228.77), (244.00, 226.95)], 0.95, "arrow from FILTER FADE to the crossfader"),
    ([(207.22, 244.98), (205.95, 246.81), (207.22, 248.63)], 0.66, "arrow at the left end of the crossfader"),
    ([(275.38, 244.98), (276.65, 246.81), (275.38, 248.63)], 0.66, "arrow at the right end of the crossfader"),
):
    line(pts, w, 0.0, "M9", note=t + "; its ends are cut upright")

# ---- printing on the rear and the zones that stay blank on front and ends (x from the left edge of the unit as seen from above, z above the desk) --------------------
P.print(
    "printed_frame",
    [44.81, 8.28, 82.31, 32.70],
    "M7r",
    face="rear",
    color=WHITE,
    line_mm=0.48,
    corner_r=1.5,
    note="rect = middle of the line; only the two upper corners are round",
)
P.print(
    "printed_box",
    [44.57, 29.47, 82.55, 32.94],
    "M7r",
    face="rear",
    text="MASTER OUT",
    text_rect=[51.88, 29.81, 74.20, 32.48],
    size_mm=2.55,
    text_color=INK,
    color=WHITE,
    corner_r=1.5,
    note="white bar along the top of the frame, its two lower corners are square",
)
for t, *q in (("R", 73.35, 25.35, 75.04, 27.30), ("L", 52.23, 25.35, 53.58, 27.30), ("USB", 211.30, 12.75, 218.25, 15.40)):
    say(t, *q, 0.0, "REAR", face="rear")
P.print(
    "printed_icon",
    [211.90, 17.08, 217.35, 19.58],
    "REAR",
    face="rear",
    icon="usb",
    color=WHITE,
    note="USB trident lying down, the arrow points to the socket",
)
P.print(
    "printed_icon",
    [89.50, 9.60, 92.73, 14.15],
    "REAR",
    face="rear",
    icon="padlock",
    color=WHITE,
    note="closed padlock under the slot; draw a plain one, without the letter K of the lock maker",
)
P.brand([338.6, 11.6, 448.4, 27.4], "REAR", "maker logo", face="rear")
P.brand([341.2, 11.9, 450.6, 27.4], "HIGH+LOW", "maker logo", face="front")
P.brand([34.6, 15.9, 84.0, 27.3], "HIGH+LOW", "software partner logo", face="front")
for e in ("left", "right"):
    P.brand([72.6, 21.2, 157.5, 33.3], "LEFT", "maker's name in thin sunk outlines", face=e)


# ---- spare parts: the pieces on their own ------------------------------------------------------------------------------------------------
def sp(parts, number, f, of=None):
    r = next(q for q in P.saved if f in q["file"])
    P.spare(parts, number, r["url"], r["page"], r["shows"].split(": ", 1)[-1], of=of)


for a in (
    (["knob"], "DAA1324", "_DAA1324"),
    ("browse_knob", "DAA1273", "knob-s-1"),
    ("key_fx", "DAC2952", "DAC2952"),
    (["key_trans", "key_fade"], "DAC2951", "DAC2951"),
    ("key_deck", "DAC3098", "DAC3098"),
    ("key_dash", "DAC3152", "dac3152"),
    ("key_cue_small", "DAC2662", "2268_3660510"),
    ("fader_cap", "DAC2684", "DAC2684"),
    ("fader_cap", "DAC2685", "photo-shot"),
    ("fader_cap", "DAC2685", "2272_2461368"),
    ("fader_cap", "DNK6009", "knob-fader-stopper"),
    ("fader_cap", "DCV1024", "DCV1024"),
    ("fader_cap", "DCV1023", "cross-fader-vr3801"),
    ("tempo_cap", "DNK6530", "knob-tempo-3"),
    ("tempo_cap", "DCV1034", "tempo-fader"),
    ("jog_plate", "DAH3038", "DAH3038"),
    ("jog_plate", "DEH1042", "ds-tape-jog"),
    ("jog_rim", "DNH3137", "DNH3137"),
    ("foot", "VEB1349", "foot-rubber"),
    ("case_screw", "BPZ30P100FTB", "screw-48"),
    ("jack_635", "NKX2FNI", "nut-steel-9"),
    (["rca_white", "rca_red"], "AKB7181", "jack-master-out"),
    ("usb_b", "DKN1237", "usb-b-port"),
    (["usb_b", "rca_white", "rca_red"], "DWX3569", "ifpwassy-2"),
    ("mic_level_knob", "DCS1111", "DCS1111"),
    ("trim_knob", "DCS1117", "control-headphone-level"),
    ("knob", "DCS1128", "DCS1128"),
):
    sp(*a)
sp("jack_35", "XKN3017", "XKN3017", of="DDJ-RB")
# ---- cameras -----------------------------------------------------------------------------------------------------------------------------
P.flat_file("FLAT", "work/flat.json", note="Straight-on top view with the drawn outlines laid over it.")
for k, f in (("TOP", "top"), ("HERO", "hero"), ("RIGHTHI", "righthi"), ("LOW", "low"), ("HIGH", "high")):
    P.camera_file(k, f"work/cam-{f}.json")
# ---- the rest ----------------------------------------------------------------------------------------------------------------------------
P.gaps = [
    "Inside: only the exploded view and the pictures of single boards show it; ribs and posts are not measured.",
    "Bottom: measured on the to-scale bottom view of the sister unit DDJ-RB, because the service manual of the SB2 that is open has no bottom view. All 15 screw holes, the grips and the feet were laid on two photos of the SB2 with solved cameras: 0.2 to 0.3 mm.",
    "Red print lies up to 0.5 mm off the white print on photographed units; the packet gives the places of the drawings.",
    "Keys have 0.2 to 0.3 mm play in their openings; the packet gives the middle.",
    "The USB socket and the RCA pair sit up to 0.7 mm higher on two used units than in the drawing.",
    "Sold pictures of the jog dial DNK6346, the pad sheet DEB2016, the TRIM knob DAA1351, the level window DAH3036 and the two halves of the case were not found; these pieces were measured on the drawings and on photos of the whole unit.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller in black: silver jog wheels, red lit keys, amber and green transport keys.",
    start_from="The DDJ-SB3 build: same outline, same fader cap, tempo cap and big knob. The bottom pan is the one of the DDJ-RB.",
    new_shapes=[
        "Body with both lower ends cut away at 28 degrees; front and rear wall with a sunk panel; openings for the sockets.",
        "Bottom pan with a finger grip in each slope, 15 screw wells and five square feet.",
        "Silver jog rim with 21 finger scoops and a spun plate with a printed centre.",
        "One rubber sheet per deck with 4 mode keys, 4 pads and the 4 big keys PLAY, CUE, SYNC, SHIFT.",
    ],
)
P.play = [
    "FX 1-3: effect on or off. LEVEL: effect amount.",
    "KEY LOCK: keeps the key when the tempo changes. VINYL: scratch mode.",
    "DECK 3 / 4: switches the side to the second pair of decks.",
    "Jog: scratch on the top plate, nudge on the rim.",
    "PAD TRANS: gates the sound with the pads.",
    "Mode keys choose what the four pads do: hot cues, auto loop, manual loop, sampler.",
    "PLAY/PAUSE, CUE, SYNC, SHIFT: transport.",
    "TRIM, HI, MID, LOW, FILTER, channel fader: per channel. Crossfader: between the two sides.",
    "FILTER FADE: the channel faders also move the filter.",
    "BROWSE turns through the library, press to go on; LOAD puts the track on a deck.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
