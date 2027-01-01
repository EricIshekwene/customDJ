"""DDJ-RB packet. Run:  python tools/packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("pioneer-dj-ddj-rb", raw=os.environ.get("RAW", "/home/user/raw/pioneer-dj-ddj-rb"), kit=KIT)
M, SP = "manual/DDJ-RB_DRI1387_A_manual.pdf", "service/DDJRB.pdf"

# ---- sources -------------------------------------------------------------------------------------------------------------
P.source(
    "T5",
    M,
    page=5,
    title="Operating instructions DRI1387 p.5: whole unit from above, with every opening and all printing, to scale",
    tag="drw",
    tol=0.1,
)
P.source("B5", M, page=5, title="Operating instructions p.5: browser drawing, to scale", tag="drw", tol=0.1)
P.source("D6", M, page=6, title="Operating instructions p.6: deck drawing, to scale", tag="drw", tol=0.1)
P.source("X7", M, page=7, title="Operating instructions p.7: mixer drawing and effect drawing, to scale", tag="drw", tol=0.1)
P.source("R8", M, page=8, title="Operating instructions p.8: rear view drawing, to scale", tag="drw", tol=0.1)
P.source("F8", M, page=8, title="Operating instructions p.8: front view drawing, to scale", tag="drw", tol=0.1)
P.source(
    "SPEC",
    url="https://www.digitaldjtips.com/reviews/pioneer-dj-ddj-rb/",
    title="Review with the published data: 482.6 x 58.5 x 272.4 mm, 2.1 kg, launched April 2016",
)
P.source("SM47", SP, page=2, title="Service manual RRV4650 p.47: exploded view", kind="drawing")
P.source("SM48", SP, page=3, title="Service manual RRV4650 p.48: parts list with the maker's numbers")
P.source("BV", SP, page=2, title="Service manual RRV4650 p.47: bottom view, to scale", tag="drw", tol=0.15)
Q2 = "operating instructions DRI1281 of the sister unit DDJ-SB2"
for k, t in (
    ("S7r", "p.7: rear view drawing"),
    ("S7l", "p.7: left end drawing"),
    ("S8b", "p.8: browser drawing"),
    ("S9", "p.9: mixer drawing"),
    ("S11", "p.11: whole unit from above"),
):
    P.source(
        k,
        url="https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-SB2/DDJ-SB2_DRI1281A_manual.pdf",
        page=int("".join(c for c in k[1:] if c.isdigit())),
        title=f"{Q2} {t}, to scale; used only for pieces with the same maker part number in both parts lists and for the case, whose outline is the same within .1",
        tag="drw",
        tol=0.15,
    )
P.source(
    "x3HERO",
    url="https://images.microcms-assets.io/assets/3b9e29ce734e49babfedb3f8d1e728e3/4b3228121ba343a88abd77a075f6d54d/BD509848-E891-41DB-ADE4-FBA6B29BAD76.png",
    title="Sister unit DDJ-SB3: maker photo; used only for keys with the same maker part number (DAC2796, DAC3230)",
)
P.source(
    "x3FLAT",
    url="https://m.cdn.sera.to/v3/hardware/pioneer/ddj-sb3/gallery/top-down-flat/pioneer-sb3-top-down-flat-v2-xl.jpg",
    title="Sister unit DDJ-SB3: straight-on top view; used only for the SYNC key DAC3230",
)
# pictures of the sister unit DDJ-SB2: used only for pieces with the same maker part number in both parts lists
for k, u, t in (
    (
        "xC_FILTER",
        "https://images.microcms-assets.io/assets/3b9e29ce734e49babfedb3f8d1e728e3/beb8dbb4d4ca4e4b9bb688fe7dd2e1a0/910BF107-5FEF-43A8-AE14-A82B03CEB7A6.jpg",
        "Sister unit DDJ-SB2: Maker close-up: FILTER knob",
    ),
    (
        "xC_XF",
        "https://images.microcms-assets.io/assets/3b9e29ce734e49babfedb3f8d1e728e3/785f3f5d21254751a5948c2bdcf470d4/D1B619AD-4BE8-48C8-A0F1-7A84A1F3AF32.jpg",
        "Sister unit DDJ-SB2: Maker close-up: level window, FILTER FADE and crossfader",
    ),
    (
        "xLEFT",
        "https://www.pioneerdj.com/product-images/1421/efcebb2f-ead8-45e0-8445-7d2d51324032/ddj-sb2_4.png",
        "Sister unit DDJ-SB2: Maker render, straight left end, 2689 px",
    ),
    (
        "xSCREWSHOP",
        "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371032/113842/screw-48__34059.1556868456.jpg?c=2",
        "Sister unit DDJ-SB2: Spare part shop: the case screw BPZ30P100FTB on its own",
    ),
    (
        "xUBOT",
        "https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0207/user/af2cefe90168ad172fb1ea5c3ae3c67a6225ad54581953964051b46be2239893/i-img900x1200-1784144850349303vp7jdy31.jpg",
        "Sister unit DDJ-SB2: Used unit of 2016: the whole bottom, straight on",
    ),
    (
        "xUBOT2",
        "https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0212/user/a7dc8ecee5a522f55b7afd823164dfd4c1dd65ef26fcb5e419af12e3be774701/i-img1200x1200-17979252358588rlojyi37.jpg",
        "Sister unit DDJ-SB2: Second used unit of 2016: the whole bottom, 1200 px",
    ),
    (
        "xUFOOT",
        "https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0207/user/af2cefe90168ad172fb1ea5c3ae3c67a6225ad54581953964051b46be2239893/i-img900x1200-17841448503493127o25tp31.jpg",
        "Sister unit DDJ-SB2: Used unit: foot, two screw wells and the type plate close up",
    ),
    (
        "xULEFT",
        "https://i.ebayimg.com/images/g/P78AAOSwY6dkOzVq/s-l1600.jpg",
        "Sister unit DDJ-SB2: Used unit: left end with knob and jacks close up",
    ),
    (
        "xUPLATE15",
        "https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0212/user/34d8e2b2484dc352c38cc5926de6bfed14a7d94c91c44aaafe61901742bf3188/i-img1080x1080-17981006338435f67ndj36.jpg",
        "Sister unit DDJ-SB2: Used unit of 2015: type plate with two screws in their wells",
    ),
    (
        "xUREAR",
        "https://i.ebayimg.com/images/g/vwsAAOSw2G5kOzVn/s-l1600.jpg",
        "Sister unit DDJ-SB2: Used unit: rear wall at an angle, sockets close up, camera solved",
    ),
):
    P.source(k, url=u, title=t)
for k, f, t in (
    ("TOP", "pioneerdj_ddj-rb_1.png", "Maker photo from above, 3574 px"),
    ("HERO", "pioneerdj_ddj-rb_2.png", "Maker photo, front left at an angle, 3500 px"),
    ("FRONT", "pioneerdj_ddj-rb_3.png", "Maker photo, straight front view, 3500 px"),
    ("REAR", "pioneerdj_ddj-rb_4.png", "Maker photo, straight rear view, 3500 px"),
    ("FLAT", "sera_top-down-flat-xl.jpg", "Serato hardware page, straight-on top view, 1800 px"),
    ("ANGLE", "sera_top-down-angle-xl.jpg", "Serato hardware page, three-quarter view, 1800 px"),
    ("ANGLE2", "sera_top-left-angle-xl.jpg", "Serato hardware page, front left at an angle, 1800 px"),
    ("C_USB", "978D57B8-3BE0-4E8C-A15A-A7954AD56469.jpg", "Maker close-up: rear wall with lock slot, USB and MASTER"),
    ("C_PADS", "702803CE-914F-40B8-A2FF-46E4D33042D2.jpg", "Maker close-up: pads and mode keys, lit"),
    ("C_MIX", "921B913C-37F6-42CA-88E2-03CA7C81779B.jpg", "Maker close-up: mixer, level window and faders"),
    ("UBOT", "20261205_171807.jpg", "Used unit: whole underside straight on"),
    ("UKEYS", "20261205_171945.jpg", "Used unit: PLAY, CUE, SYNC and pads close up, unlit"),
    ("UJOG", "20261205_172036.jpg", "Used unit: jog rim, ring and plate close up"),
    ("ULEFT", "20261205_171736.jpg", "Used unit: left end"),
    ("URIGHT", "20261205_171714.jpg", "Used unit: right end"),
    ("UTOP", "20261205_171643.jpg", "Used unit: whole top, unlit"),
    ("UFRONT", "20261205_171656.jpg", "Used unit: front wall"),
    ("UREAR", "2026_12_23_17_00_43.jpg", "Second used unit: rear wall with the sockets close up"),
    ("UREAR2", "20261205_171724.jpg", "Used unit: rear wall"),
    ("UMIX", "2026_12_23_17_01_01.jpg", "Second used unit: mixer close up, unlit"),
    ("UDECK", "2026_12_23_17_00_55.jpg", "Second used unit: left deck and mixer, unlit"),
):
    P.source(k, f, title=t)
T, R, F, U = (
    P.drawing("work/whole.json", "T5"),
    P.drawing("work/rear.json", "R8"),
    P.drawing("work/front.json", "F8"),
    P.drawing("work/rb-bottom.json", "BV"),
)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = drw(482.6, "T5+R8", "outline; the same as published", 0.2), drw(
    267.33, "T5", "outline between the front and the rear wall; 272.4 published minus the 5.2 mm of the MIC LEVEL knob", 0.2
)
H = drw(39.49, "R8", "top face on the rear view; 39.43 in the drawing of the DDJ-SB2", 0.1)
FOOT = drw(1.4, "R8+S7r", "lower edge of the front and rear wall above the desk", 0.1)
FX0, FY0, FW, FD = (
    drw(2.7, "S11", "edge of the printed face, the same moulding", 0.3),
    drw(2.9, "S11", "edge of the printed face", 0.3),
    drw(477.2, "S11", "printed face", 0.4),
    drw(261.5, "S11", "printed face", 0.4),
)
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-RB",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2016, "SPEC", "April 2016"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black DDJ-RB"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(1.0, "S11", "plan corner", 0.3),
    published=dict(
        width_mm=pub(482.6, "SPEC"),
        depth_mm=pub(272.4, "SPEC", "with the MIC LEVEL knob"),
        height_mm=pub(58.5, "SPEC", "desk to the pointer of the knobs"),
        weight_kg=pub(2.1, "SPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=drw(58.6, "R8", "pointer of the knobs 58.66", 0.15),
        split_line_above_desk_mm=drw(15.4, "S7l", "lower edge of the end wall of the top case", 0.2),
        wall_edge_r=drw(1.0, "R8", "rounded edge band all round", 0.2),
        end_slope=dict(
            top_z=drw(18.5, "R8", "the end wall is upright down to here", 0.15),
            bottom_z=FOOT,
            run_mm=drw(30.5, "R8", "from the end to the flat bottom", 0.2),
            angle_deg=drw(28.2, "R8", "straight part", 0.3),
        ),
    ),
    feet=dict(count=5, w_mm=10.6, shape="square", note="four near the corners and one in the middle"),
    engine=dict(
        body_color="#141415",
        face_color="#19191b",
        top_color="#19191b",
        legend_color="#d9d9d9",
        legend_dim_color="#a9a9a9",
        top_roughness=0.42,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[2.7, 185.77], finish="dark brushed print"),
        dict(id="mixer", x=[185.77, 296.84], finish="dark brushed print, the same as the decks"),
        dict(id="deck_right", x=[296.84, 479.9], finish="dark brushed print"),
    ],
    seams=[dict(x=185.77), dict(x=296.84)],
)
P.specs = dict(
    power="USB bus, DC 5 V 500 mA",
    audio="24 bit / 44.1 kHz (est)",
    weight_kg=2.1,
    jog="touch top",
    pads="16, not velocity sensitive on their own (est)",
    software="rekordbox dj",
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MASTER, RCA pair", count=1),
    dict(panel="rear", what="MIC in, 6.35 mm TS jack", count=1),
    dict(panel="front", what="PHONES, 3.5 mm stereo mini jack", count=1),
]
P.check("overall width", 482.6, 482.6, "SPEC", 0.3)
P.check("overall depth: body plus MIC LEVEL knob", 267.33 + 5.15, 272.4, "SPEC", 0.3)
P.check("overall height: desk to the pointer of the knobs", 58.66, 58.5, "SPEC", 0.5)

# ---- case pieces -----------------------------------------------------------------------------------------------------------
# the outline points were read on the drawing of the DDJ-SB2; the rear view of the DDJ-RB has the same outline and panel within 0.1 mm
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
FACE = dict(x0=FX0, y0=FY0, w=FW, d=FD)
MX, MY = 241.3, 133.665
rear_hole = lambda dia, x, z: dict(cyl=[dia, 3.2], at=[round(x - MX, 2), -134.27, round(z - 1.4, 2)], axis=[0, 1, 0], cut=True)
left_hole = lambda dia, y, z: dict(cyl=[dia, 3.2], at=[-241.9, round(y - MY, 2), round(z - 1.4, 2)], axis=[1, 0, 0], cut=True)
rear_slit = lambda x0, x1, z0, z1, r=0: dict(
    box=[round(x1 - x0, 2), 3.2, round(z1 - z0, 2)], at=[round((x0 + x1) / 2 - MX, 2), -132.67, round(z0 - 1.4, 2)], r=r, cut=True
)
front_hole = lambda dia, x, z: dict(cyl=[dia, 3.2], at=[round(x - MX, 2), 134.27, round(z - 1.4, 2)], axis=[0, -1, 0], cut=True)
OPENINGS = [
    rear_hole(14.15, 117.92, 15.43),
    rear_hole(14.15, 103.77, 15.43),
    rear_hole(7.0, 110.85, 22.4),
    rear_slit(108.2, 113.5, 15.7, 22.3),
    rear_slit(141.73, 154.25, 9.37, 20.9),
    rear_slit(145.24, 150.74, 20.5, 23.16),
    rear_hole(5.5, 147.99, 23.16),
    rear_slit(172.91, 176.02, 11.87, 18.99),
    rear_hole(8.02, 54.73, 15.44),
    rear_hole(12.84, 69.77, 15.43),
    front_hole(9.79, 202.10, 17.99),
]
P.part(
    "top_case",
    "Top case: rim and four walls",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        rim_w_ends=FACE["x0"],
        rim_w_front_rear=FACE["y0"],
        wall_edge_r=drw(1.0, "R8+S7l", "drawn outline", 0.2),
        wall_thickness_low=drw(1.9, "S7l", "the front and rear wall seen on edge at the lower end", 0.15),
        wall_thickness_split=drw(2.13, "S7l", "the same wall at the split line", 0.15),
        end_wall_lower_edge_above_desk=drw(15.4, "S7l", "split line between the top case and the bottom pan", 0.15),
        wall_panel_inset_outer=drw(4.27, "R8", "drawn outline outer edge", 0.15),
        wall_panel_inset_inner=drw(5.6, "R8", "drawn outline inner edge", 0.15),
        wall_panel_step_width=drw(1.33, "R8", "drawn outline", 0.1),
        wall_panel_step_depth=photo(0.30, "xUREAR", "measured on the sister unit DDJ-SB2; the drawn step is the same", 0.15),
        wall_panel_groove_w=photo(0.7, "REAR", "dark outer half of the step", 0.15),
        pocket_w=FACE["w"],
        pocket_d=FACE["d"],
        pocket_depth=est(2.0, "as deep as the printed plate is modelled thick", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="front outline pulled along the depth; hollow; cut open for the printed plate and, between the front and the rear wall, for the bottom pan; a sunk panel in the front and the rear wall; the openings of the sockets, the lock, the MIC LEVEL knob and the jacks cut through the walls. x and y from the middle of the case, heights from the lower edge of the walls",
        c="drw",
        src="R8+S7l",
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
    maker_part="DNK6637",
    detail=[
        'The real part is one moulding: the printed top face, the rim round it and the four walls ("control panel" in the parts list). The printed face is a piece of its own here (top_cover), so that the print can lie on it.',
        "The front and rear wall reach down to 1.4 mm above the desk and carry the whole trapeze outline; the end walls stop at 15.4 mm, below them the sloped ends of the bottom pan show between the two walls.",
        "Front and rear wall carry a flat smooth panel, sunk 0.3 mm, that follows the outline 4.3 to 5.6 mm in from the edge. The step round it is 1.33 mm wide: outside a dark groove 0.7 mm wide, then a slope up to the panel.",
        "Rear wall: two round holes that touch, with a round lug for a screw between them (MASTER), the lock slot, a square window with a round tab on top (USB), two round holes (MIC and its LEVEL). Front wall: one round hole (PHONES). Both ends are closed.",
        "Both ends carry the maker's name in thin sunk outlines: leave that zone smooth.",
    ],
    refs=[
        ("R8", "outline, sunk panel and its step, openings of the rear wall"),
        ("S7l", "end wall, split line, thickness of the front and rear wall"),
        ("SM47", "number 28 on the exploded view"),
        ("HERO", "front wall, left end and rim"),
        ("FRONT", "front wall and right end"),
        ("xLEFT", "left end straight on"),
        ("UREAR", "rear wall of a used unit close up: panel, step and openings"),
        ("ULEFT", "left end of a used unit"),
        ("URIGHT", "right end of a used unit"),
        ("FRONT", "front straight on"),
    ],
    build=[
        "Extrude the front outline along the full depth and round every outer edge 1 mm.",
        "Hollow it from below; leave 2 mm walls.",
        "Between the front and the rear wall take everything below the split line away: the bottom pan goes there.",
        "Cut the opening for the printed plate and leave the grained rim.",
        "Sink the panels into the front and rear wall.",
        "Cut the openings of the rear wall and the one of the front wall.",
    ],
    unknown=["ribs inside"],
)
P.part(
    "top_cover",
    "Top cover: the printed top face",
    "plate",
    dict(w=FACE["w"], d=FACE["d"], h=est(2.0, "usual wall of a moulded top", 0.5)),
    dims=dict(
        corner_r=drw(2.66, "S11", "corner of the printed face, the same moulding", 0.3),
        mixer_x0=drw(185.77, "T5", "drawn outline: middle of the printed line left of the mixer", 0.1),
        mixer_x1=drw(296.84, "T5", "drawn outline: middle of the printed line right of the mixer", 0.1),
    ),
    look=dict(type="plate"),
    material="ABS (est), printed",
    colour="#19191b",
    finish="dark satin print with fine hairlines from left to right over the whole face, mixer too",
    maker_part="DNK6637",
    detail=["One moulding with the top case; the printed field starts 2.7 to 2.9 mm in from the edge of the case."],
    refs=[
        ("T5", "outline drawn outline, every opening"),
        ("FLAT", "decks and mixer from above"),
        ("TOP", "brushed face, decks and mixer alike"),
        ("HERO", "edge of the printed field and the rim"),
    ],
    build=[
        "Flat plate, corner radius as given.",
        "Cut one opening for every control from assembly.json.",
        "Hairlines run along x on the whole face.",
    ],
    unknown=["true thickness"],
)
# Bottom pan: the outlines come straight from the to-scale bottom view of the sister unit DDJ-RB; the level of the grip floor and the depth of the screws from photos of the SB2 with solved cameras.
U = P.drawing("work/rb-bottom.json", "BV")
low = lambda v, note="", tol=0.15: drw(v, "BV", note, tol)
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
        w=low(477.25, "drawn outline: x 2.69 to 479.94"),
        d=low(262.1, "drawn outline: y 2.58 to 264.68"),
        h=est(16.7, "the upper ends of its slopes reach up behind the lower edge of the end walls", 1),
    ),
    dims=dict(
        floor_above_desk=drw(1.7, "S7l", "floor line", 0.1),
        gap_to_the_walls=drw(0.4, "BV+S7l", "dark gap between the walls and the pan; the end view shows .6", 0.2),
        floor_thickness=est(2.5, "usual wall of a moulded case", 0.5),
        end_slope_deg=drw(28.2, "R8", "follows the walls", 0.3),
        grip_x0=low(2.78, "drawn outline: outer edge of the grip at the left end; the right end is its mirror image"),
        grip_x1=low(27.16, "drawn outline: inner edge, in the slope"),
        grip_y0=low(84.16, "drawn outline; the end view shows 84.34"),
        grip_y1=low(183.18, "drawn outline; the end view shows 182.98"),
        grip_corner_r=low(6.6, "drawn outline", 0.5),
        grip_floor_x1=low(21.09, "drawn outline: the floor of the grip ends here, the inner wall leans from here to grip_x1"),
        grip_floor_y0=low(86.53, "drawn outline at x 16.5"),
        grip_floor_y1=low(180.83, "drawn outline at x 16.5"),
        grip_floor_above_desk=photo(
            14.9,
            "xUBOT+xUBOT2",
            "the floor is level: measured on two photos of the sister unit DDJ-SB2 with solved cameras; the drawn grip is this one",
            1.0,
        ),
        grip_rib_w=low(1.93, "drawn outline"),
        grip_rib_len=low(70.04, "drawn outline"),
        grip_rib_count=low(3, "in each grip", 0),
        grip_rib_pitch=low(5.02, "drawn outline"),
        grip_rib_h=est(0.9, "half round bars", 0.3),
        screw_well_dia=low(8.5, "13 wells"),
        screw_well_dia_in_plate=low(7.9, "the two wells in the printed plate"),
        screw_head_depth=photo(
            20, "xUFOOT", "glint of the head seen through the well, camera solved; the same as on the sister unit", 3
        ),
        screw_head_depth_in_plate=photo(8, "xUPLATE15", "both heads in the wells of the type plate, camera solved", 1.5),
        foot_pocket_w=low(11.2, "square pocket of each foot"),
        foot_pocket_depth=est(0.3, "the plate of the foot looks out of it", 0.2),
        print_field_x0=photo(64.8, "UBOT", "smooth field that carries the print", 1.0),
        print_field_x1=photo(275.5, "UBOT", "smooth field", 1.0),
        print_field_y0=photo(16.6, "UBOT", "smooth field", 1.0),
        print_field_y1=photo(117.5, "UBOT", "smooth field", 1.0),
        **{
            f"{n}_{e}": photo(v, "UBOT", t + " camera fitted on the 15 screw wells, rms .77", 1.0)
            for n, t, q in (
                ("type_plate_frame", "white frame, dividers at y 65.2 and 79.1;", (209.2, 29.8, 272.8, 105.6)),
                ("serial_sticker", "white sticker;", (69.7, 84.7, 120.6, 105.3)),
                ("fcc_frame", "white frame, four lines of small print;", (68.0, 29.5, 199.4, 47.8)),
                ("ices_frame", "small white frame;", (68.1, 51.6, 110.8, 59.5)),
            )
            for e, v in zip(("x0", "y0", "x1", "y1"), q)
        },
    ),
    profile=dict(
        kind="solids",
        what="shell with sloped ends; a finger grip with a level floor in each slope and three half round bars in it; 15 screw wells with their posts; five square pockets for the feet. x and y from the middle of the case, heights from the lower edge of the walls",
        c="drw",
        src="BV+R8",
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
    maker_part="DNK6636",
    refs=[
        ("BV", "bottom view to scale: outline, grips, ribs, wells, pockets of the feet"),
        ("UBOT", "whole bottom straight on"),
        ("UBOT", "whole bottom of a second unit, 1200 px"),
        ("xUFOOT", "foot, wells and grain close up"),
        ("UBOT", "printed type plate"),
        ("xUPLATE15", "the older print and two screws"),
        ("S7l", "floor, gap to the walls and the grip in the slope"),
        ("SM47", "number 29 on the exploded view: posts and ribs inside"),
        ("xLEFT", "slope and grip under the left end"),
    ],
    detail=[
        "Both ends slope up at 28 degrees to the lower edge of the end walls.",
        "Each slope has a finger grip 99 mm long. Its floor is level, so it is flush at the outer edge and about 11 mm deep on the inside; the inner wall leans.",
        "Three half round bars 70 mm long run along the floor of each grip.",
        "15 round screw wells: 13 are 8.5 mm wide with the head about 20 mm deep (they look black), the two in the printed field are 7.9 mm wide with the head 8 mm deep.",
        "White print on the smooth field at the rear, read with the rear edge up as seen from below (x runs from right to left then). Type plate with a blank maker logo zone (x 214 to 267, y 34.5 to 42), lines DJ CONTROLLER MODEL DDJ-RB, the same in French, MADE IN MALAYSIA in two languages, 5 V ⎓ 500 mA. Beside it a framed block of four lines about the radio rules, a small frame, two addresses under thin rules (y 55.7, 82.4, 105.2; x 144 to 199.5), approval marks and the white sticker. Write neutral small print there or leave the marks out; never copy the serial number.",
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
        pad_w=drw(9.38, "S7r+S7l", "drawn outline at the plate", 0.15),
        pad_lower_w=drw(8.98, "S7r+S7l", "drawn outline at its lower face", 0.15),
        plate_lower_face_z=drw(1.5, "S7r+S7l", "above the desk", 0.1),
        pad_lower_face_z=drw(0.5, "S7r+S7l", "above the desk", 0.1),
        dome_dia=drw(5.39, "S7r", "drawn outline", 0.15),
        dome_h=drw(0.5, "S7r", "drawn outline", 0.1),
        pocket_w=low(11.2, "square pocket in the pan"),
    ),
    profile=dict(
        kind="solids",
        what="heights from the desk: dome, square pad with leaning sides, plate",
        c="drw",
        src="S7r+S7l+BV",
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
        ("xUFOOT", "foot in its pocket close up"),
        ("BV", "five feet to scale"),
        ("S7r", "three feet across"),
        ("S7l", "three feet along the depth"),
        ("SM47", "number 8 on the exploded view"),
    ],
    build=["Square plate, pad and dome as given.", "Set it into its pocket."],
)


# ---- keys ------------------------------------------------------------------------------------------------------------------
class Q:  # a shape given by its numbers instead of a drawing id
    def __init__(s, w, h, src, note, r=None, tol=0.1):
        s.w, s.h, s.src, s.d = drw(w, src, note, tol), drw(h, src, note, tol), src, {"corner_r": 1} if r else {}
        s.r = drw(r, src, "drawn corner", 0.2) if r else None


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
            top_bevel=drw(bevel, "R8+S7r", "corner of the elevation", 0.1),
            **kw.pop("dims", {}),
        ),
        look=dict(dict(type=type_, style=style), **({"light": light} if light else {}), **kw.pop("look", {})),
        profile=dict(
            kind="rounded box",
            inset=kw.pop("inset", None) or [[0, -2.0], [0, round(float(h) - bevel, 2)], [bevel, round(float(h), 2)]],
            base="top face; the body goes on down through the opening",
            c="drw",
            src="R8+D6",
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
KEYH = drw(1.5, "R8+F8", "flat top of the keys at 40.99 mm, the panel at 39.49", 0.1)
PADH = drw(2.0, "F8", "pads in the front view", 0.1)
flat = lambda f, src="T5": Q(
    round(float(T[f].w) - 1.0, 2), round(float(T[f].h) - 1.0, 2), src, "flat top inside the bevel of .5", None, 0.2
)
WIN = lambda f: dict(window_w=T[f].w, window_d=T[f].h)
key(
    "key_fx",
    "FX ON key",
    T["F93"],
    T["F168"],
    flat("F168"),
    KEYH,
    "blue edge, black top",
    BLUE,
    [
        ("T5", "opening, body and window"),
        ("R8", "height"),
        ("TOP", "lit key from above"),
        ("UDECK", "unlit key of a used unit"),
        ("SM47", "number 34 on the exploded view"),
    ],
    maker_part="DAC3231",
    dims=WIN("F26"),
    detail=["Black window on the top, its word lights light blue."],
)
key(
    "key_master",
    "CUE MASTER key",
    T["F170"],
    T["F171"],
    flat("F171"),
    KEYH,
    "amber edge, black top",
    AMBER,
    [
        ("T5", "opening, body and window"),
        ("C_MIX", "lit key"),
        ("UMIX", "unlit key of a used unit"),
        ("SM47", "number 34 on the exploded view"),
    ],
    maker_part="DAC3231",
    dims=WIN("F169"),
    same_as="key_fx",
    detail=["The same key body as FX ON with another word and an amber light."],
)
key(
    "key_beat",
    "BEAT key",
    T["F215"],
    T["F216"],
    flat("F216"),
    KEYH,
    "blue edge, black top",
    BLUE,
    [
        ("T5", "opening, body and window"),
        ("R8", "height"),
        ("TOP", "lit keys from above"),
        ("UDECK", "unlit keys"),
        ("SM47", "number 35 on the exploded view"),
    ],
    maker_part="DAC3210",
    dims=WIN("F23"),
    detail=["Two keys on one frame; between them the opening goes on as a dark bridge 3.7 mm wide."],
)
key(
    "key_loop",
    "LOOP IN / OUT key",
    T["F223"],
    T["F224"],
    flat("F224"),
    KEYH,
    "amber edge, black top",
    AMBER,
    [
        ("T5", "opening, body and window"),
        ("TOP", "lit keys from above"),
        ("UDECK", "unlit keys"),
        ("SM47", "number 36 on the exploded view"),
    ],
    maker_part="DAC3232",
    dims=WIN("F220"),
    detail=["The same size as the BEAT keys."],
)
key(
    "key_cue_small",
    "Headphones CUE 1 / 2 key",
    T["F172"],
    T["F173"],
    flat("F173"),
    photo(1.0, "x3HERO+C_MIX", "0.8 measured on the DDJ-SB3, which has the same key; not in the elevations", 0.5),
    "amber edge, black top",
    AMBER,
    [
        ("T5", "opening, body and window"),
        ("C_MIX", "lit keys"),
        ("UMIX", "unlit keys of a used unit"),
        ("SM47", "number 18 on the exploded view"),
    ],
    maker_part="DAC2796",
    dims=WIN("F25"),
)
key(
    "key_load",
    "LOAD key",
    T["F98"],
    Q(14.12, 6.13, "S8b", "widest outline of the key DAC3151 in the DDJ-SB2", 0.66),
    T["F162"],
    KEYH,
    "#141415",
    None,
    [
        ("B5", "plan"),
        ("R8", "height"),
        ("TOP", "both keys"),
        ("UMIX", "keys of a used unit"),
        ("SM47", "number 21 on the exploded view"),
    ],
    maker_part="DAC3151",
    style="rubber",
    material="black plastic",
    finish="satin black",
    look=dict(cap_color="#141415"),
    inset=[[0, -2.0], [0, 0.45], [0.08, 0.53], [0.53, 1.06], [1.1, 1.3], [1.7, 1.42], [2.5, 1.5]],
    dims=dict(top_edge_h=drw(1.06, "S7l", "front and rear edge of the top", 0.1)),
    detail=["Not lit. The top is domed from front to back: 1.06 mm high at its front and rear edge, 1.5 mm along the middle."],
)
key(
    "key_shift",
    "SHIFT key",
    T["F95"],
    T["F155"],
    Q(5.76, 5.76, "R8", "flat top, 5.76 wide on the rear view", None, 0.3),
    KEYH,
    "#141415",
    None,
    [
        ("T5", "plan: frame, floor and key"),
        ("R8", "width and height of its top"),
        ("TOP", "key in its frame"),
        ("UDECK", "key of a used unit"),
        ("SM47", "number 33 on the exploded view"),
    ],
    bevel=0.95,
    maker_part="DAC2663",
    style="rubber",
    material="black plastic",
    finish="satin black",
    look=dict(cap_color="#141415"),
    dims=dict(well_floor_w=T["F97"].w, well_floor_d=T["F97"].h),
    detail=["Not lit. A square key in a wide rectangular well; all four sides lean in."],
)
PADT = Q(20.2, 20.11, "T5", "flat top inside the bevel", None, 0.2)
key(
    "key_mode",
    "Pad mode key",
    T["F176"],
    T["F177"],
    flat("F177"),
    PADH,
    "red edge, black top",
    RED,
    [("T5", "plan"), ("F8", "height"), ("C_PADS", "mode keys lit"), ("UKEYS", "mode keys of a used unit close up, unlit")],
    maker_part="DEB2043",
    material="translucent rubber, black printed top",
    finish="satin print",
    dims=dict(print_w=T["F2535"].w, print_d=T["F2535"].h),
    detail=["Part of one rubber sheet with the eight pads."],
)
key(
    "pad",
    "Performance pad",
    T["F192"],
    T["F193"],
    PADT,
    PADH,
    "red edge, black top",
    RED,
    [
        ("T5", "plan"),
        ("F8", "height"),
        ("C_PADS", "pads close up, lit"),
        ("UKEYS", "pads of a used unit close up, unlit"),
        ("HERO", "pads at an angle"),
    ],
    kind="pad",
    type_="performance_pad",
    maker_part="DEB2043",
    material="translucent rubber, black printed top",
    finish="satin print",
    dims=dict(print_w=T["F27"].w, print_d=T["F27"].h),
    look=dict(photo_color=RED),
    travel=1.0,
)

for id, name, col, code in (("key_cue", "CUE key", "amber word", AMBER), ("key_play", "PLAY/PAUSE key", "green sign", GREEN)):
    P.part(
        id,
        name,
        "button",
        dict(dia=drw(19.53, "F8", "body on the front view", 0.1), h=drw(1.5, "F8", "40.64 against the panel at 39.14", 0.1)),
        dims=dict(
            opening_dia=T["F81"].w,
            top_dia=T["F158"].w,
            ring_outer_dia=T["F82"].w,
            ring_line=photo(0.6, "TOP", "white line", 0.15),
        ),
        look=dict(type="button", style="round_icon", hole_dia=21.53, cap_color="#1b1b1d", icon_light=code),
        profile=dict(
            kind="revolve",
            rz=[[0, -2.0], [9.765, -2.0], [9.765, 0.75], [9.17, 1.5], [0, 1.5]],
            base="top face; the body goes on down through the opening",
            c="drw",
            src="F8+T5",
            tol=0.15,
        ),
        material="plastic",
        colour="#1b1b1d, bright bevel",
        finish="spun gloss black top, polished bevel",
        maker_part="DAC3229",
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        refs=[
            ("T5", "four circles"),
            ("F8", "height and outline"),
            ("UKEYS", "key of a used unit close up"),
            ("TOP", "key from above"),
            ("SM47", "number 31 on the exploded view"),
        ],
        detail=[
            f"Only the {col} lights up ({code}); the disc and its bevel stay dark.",
            "Dark spun disc with fan shaped highlights and a polished bevel; it stands in a black dished well with a white ring round it.",
        ],
        build=["Turn the outline.", "Dish the panel from the white ring down to the opening."],
        **(dict(same_as="key_cue") if id == "key_play" else {}),
    )
P.part(
    "key_sync",
    "SYNC key",
    "button",
    dict(
        dia=photo(
            10.4, "x3FLAT", "width of the red body, measured on the DDJ-SB3 with the same key; 10.4 on the photo TOP too", 0.3
        ),
        h=photo(1.5, "HERO", "the marks of the key agree best with 1.5 in the solved camera; 1.0 was read on the DDJ-SB3", 0.3),
    ),
    dims=dict(opening_dia=T["F84"].w, top_print_dia=T["F462"].w, well_dia=T["F92"].w),
    look=dict(type="button", style="round_icon", hole_dia=11.37, light=RED),
    profile=dict(
        kind="revolve",
        rz=[[0, -2.0], [5.2, -2.0], [5.2, 1.0], [4.8, 1.5], [0, 1.5]],
        base="top face; the body goes on down through the opening",
        c="drw",
        src="T5+TOP",
        tol=0.3,
    ),
    material="clear plastic body, black printed top",
    colour="red edge, black top",
    finish="gloss print",
    maker_part="DAC3230",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
    refs=[
        ("T5", "three circles"),
        ("TOP", "lit key from above"),
        ("UKEYS", "key of a used unit, unlit"),
        ("SM47", "number 32 on the exploded view"),
    ],
    light=dict(colour=RED, where="edge band and word; the black print stays dark"),
    detail=[OFF],
    build=["Turn the outline.", "It stands in a black dished well 14.3 mm wide."],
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
        kind="solids", what=what, c="drw", src="S7r+S9+S7l", tol=0.12, base="top face", solids=[dict(rz=L)] + cuts + point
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
    ("S7r", "side outline and pointer"),
    ("S9", "plan with 12 flutes and the pointer"),
    ("xC_FILTER", "FILTER knob close up"),
    ("HERO", "knobs at an angle"),
]
MOT = dict(kind="rotate", axis="z", range_deg=drw(300, "S9", "end marks at 210 and 150 degrees", 3))
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=drw(12.32, "S9", "drawn outline", 0.1),
        skirt_dia=T["F858"].w,
        h=drw(18.72, "S7r", "top of the cap above the panel", 0.1),
        top_dia=drw(9.32, "S9", "edge of the flat top", 0.15),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#101012", body_color="#0c0c0d", ribs=12),
    dims=dict(
        hub_dia=drw(7.12, "S7r", "drawn outline: the piece between the panel and the knob", 0.1),
        underside_above_panel=drw(1.2, "S7r", "drawn outline", 0.1),
        skirt_h=drw(1.0, "S7r", "upright edge of the skirt", 0.1),
        pointer_w=drw(1.1, "S7r+S9", "drawn outline", 0.05),
        pointer_flat_w=drw(0.6, "S7r", "drawn outline", 0.05),
        pointer_top_above_panel=drw(19.2, "S7r+S7l", "19.22 and 19.18", 0.08),
        pointer_proud_of_side=drw(0.7, "S7l", "drawn outline against drawn outline", 0.1),
        pointer_starts_behind_axis=drw(-0.3, "S7l", "drawn outline: it starts 0.3 mm on the far side of the axis", 0.1),
        flute_pitch_deg=drw(30, "S9", "drawn outline", 0.5),
        flute_w=drw(1.88, "S9", "drawn outline: chord at the lower end", 0.05),
        flute_depth=drw(0.25, "S9", "drawn outline: 5.905 to 5.66", 0.05),
        flute_z0=drw(4.7, "S7r", "they end round between 4.19 and 5.22", 0.4),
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
    "browse_knob",
    "BROWSE knob",
    "encoder",
    dict(
        dia=T["F233"].w,
        h=est(12.1, "height of the same maker's part DAA1273 in the DDJ-SB3 drawing; tested with the solved cameras", 0.4),
        ring_dia=T["F90"].w,
    ),
    look=dict(type="encoder", style="encoder_small fluted", cap_color="#101012", ribs=12),
    dims=dict(
        flange_dia=T["F232"].w,
        top_edge_dia=drw(10.64, "S8b", "drawn outline", 0.1),
        top_flat_dia=drw(9.62, "S8b", "drawn outline", 0.1),
        flute_pitch_deg=drw(30, "S8b", "drawn outline", 0.5),
        flute_w=drw(1.82, "S8b", "drawn outline: chord at the lower end", 0.05),
        flute_depth=drw(0.21, "S8b", "drawn outline", 0.05),
        well_outer_dia=T["F90"].w,
        well_floor_dia=drw(15.22, "S8b", "the same well in the DDJ-SB2", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="turned body with 12 flutes",
        c="drw",
        src="S8b",
        tol=0.4,
        base="top face",
        solids=[dict(rz=BK)] + flutes(5.72, 1.4, 5.05, 11.5, 2.0),
    ),
    material="plastic",
    colour="#0c0c0d",
    finish="satin black, no pointer",
    maker_part="DAA1273",
    detail=["12 flutes from the flange to the top edge.", "It stands in a deep black well 17.2 mm wide."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)),
    refs=[("S8b", "plan with flutes, flange, well and ring"), ("xC_XF", "the middle of the mixer"), ("HERO", "knob in its well")],
    build=["Turn the outline.", "Cut 12 round flutes.", "Well in the cover."],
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
            w=drw(16.02, "S11", "plan", 0.1),
            d=drw(18.02, "S11", "plan; the drawing of the DDJ-RB shows only the ridge and one lip", 0.1),
            h=photo(10.7, "REAR+xLEFT", "10.74 and 10.82 on the two straight views; the drawings have 10.5", 0.2),
            color="#121213",
            finish="satin",
            line=True,
            line_color="#e8e8e8",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=drw(1.2, "R8+S7l", "drawn outline", 0.1),
        top_w=drw(13.47, "R8", "flat top", 0.1),
        ridge_d=drw(7.38, "S7l", "drawn outline at 7.5 mm", 0.1),
        lip_h=drw(3.2, "S7l", "drawn outline: front and rear lip", 0.1),
        line_w=T["F2337"].w,
        line_d=T["F2337"].h,
        stem_d=drw(4.59, "S7l", "drawn outline: the stem between panel and cap", 0.1),
        stem_w=est(1.2, "steel lever of the slider", 0.4),
    ),
    profile=dict(
        kind="two outlines",
        what="seen from the front and from the end",
        wide=up(TCW),
        narrow=up(TCN),
        c="drw",
        src="R8+S7l",
        tol=0.12,
        base="top face; the cap starts 1.2 mm above it",
    ),
    material="plastic",
    colour="#121213",
    finish="satin black, white line across the ridge",
    maker_part="DNK6530",
    detail=[
        "Saddle: a ridge 7.4 mm deep in the middle; both sides sweep down in a hollow curve to lips 3.2 mm high.",
        "The white line runs over the ridge and stops short of both ends.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=drw(39.04, "T5", "first to last line of the scale", 0.2)),
    refs=[
        ("S7l", "end outline with the hollow sides"),
        ("R8", "outline from the rear"),
        ("T5", "plan and line"),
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
            w=drw(20.82, "S7r", "at the lower edge", 0.1),
            d=drw(9.01, "S7r", "at the lower edge", 0.1),
            h=drw(16.21, "S7r+S7l", "top above the panel", 0.1),
            color="#0e0e0f",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=drw(1.2, "S7r", "lower edge", 0.1),
        top_w=drw(16.63, "S7r", "flat top", 0.1),
        top_corner_r=drw(1.5, "S7r", "upper corners", 0.2),
        top_d=drw(5.03, "S7r", "flat top seen from the side", 0.1),
        shoulder_d=drw(6.45, "S7r", "at 13.95 mm", 0.1),
        line_w=drw(1.55, "S7r", "white insert", 0.05),
        line_top_h=drw(15.84, "S7r", "top of the white insert: 0.37 mm below the top of the cap", 0.1),
        line_w_bottom=drw(1.05, "S7r", "at the lower edge", 0.1),
    ),
    profile=dict(
        kind="two outlines",
        what="seen along its short side and along its long side",
        wide=FCW,
        narrow=FCN,
        c="drw",
        src="S7r+S7l",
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
    motion=dict(kind="slide", travel_mm=drw(39.04, "T5", "first to last line of the scale", 0.2)),
    refs=[
        ("S7r", "outline from both sides"),
        ("T5", "plan"),
        ("xC_XF", "crossfader close up"),
        ("SM47", "numbers 19, 20 and 27"),
    ],
    build=[
        "Cut the body that both outlines share.",
        "Cut the 1.55 mm groove over the top and down both faces and lay the white insert in it.",
    ],
)


# ---- jog wheel ---------------------------------------------------------------------------------------------------------------
JO = [
    [66.08, 0],
    [66.08, 0.6],
    [61.55, 8.72],
    [59.82, 11.8],
    [58.88, 13.35],
    [58.55, 13.55],
    [58.2, 13.64],
    [56.1, 13.64],
    [55.97, 13.2],
    [55.97, 9.0],
    [50, 9.0],
    [50, 0],
]
SCOOP = [
    [-7.2, -0.5],
    [-7.2, 0.2],
    [-6.6, 4.0],
    [-5.6, 7.2],
    [-4.7, 9.4],
    [-3.9, 10.9],
    [-2.6, 11.75],
    [0, 12.06],
    [2.6, 11.75],
    [3.9, 10.9],
    [4.7, 9.4],
    [5.6, 7.2],
    [6.6, 4.0],
    [7.2, 0.2],
    [7.2, -0.5],
]
scoops = [
    dict(
        pts=SCOOP,
        d=8.0,
        at=[round(64.0 * math.sin(math.radians(a)), 3), round(-64.0 * math.cos(math.radians(a)), 3), 0],
        turn=round(a, 3),
        cut=True,
    )
    for a in [180 + 360 / 21 * k for k in range(21)]
]
P.part(
    "jog_rim",
    "Jog wheel: rim",
    "jog",
    dict(
        dia=T["F165"].w,
        top_dia=T["F166"].w,
        h=drw(13.64, "R8", "top of the rim above the panel", 0.1),
        recess_dia=T["F89"].w,
        hub_dia=photo(56.4, "TOP", "black printed disc", 0.6),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact scalloped metal",
        top_finish="metal",
        top_color="#3a3a3c",
        rim_color="#4a4a4c",
        hub_color="#08080a",
        scallops=21,
        scallop_len_mm=13.0,
    ),
    dims=dict(
        scallop_count=drw(21, "T5", "counted", 0),
        scallop_pitch_deg=drw(17.14, "T5", "360 / 21", 0.05),
        first_scallop_deg=drw(180, "T5", "a scoop points straight to the front", 0.3),
        scallop_width_bottom=drw(14.4, "R8", "at the lower edge", 0.2),
        scallop_h=drw(12.06, "R8", "upper end above the panel", 0.1),
        scallop_back_r=drw(60.0, "T5", "back wall from the axis", 0.4),
        ring_outer_dia=T["F89"].w,
        ring_inner_dia=photo(133.5, "TOP", "inner edge of the bright ring", 0.8),
        plate_seat_dia=T["F167"].w,
    ),
    profile=dict(
        kind="solids",
        what="turned body with 21 finger scoops",
        c="drw",
        src="R8+T5",
        tol=0.15,
        base="top face",
        solids=[dict(rz=JO)] + scoops,
    ),
    material="plastic, painted",
    colour="#4a4a4c",
    finish="dark grey metallic paint, satin",
    maker_part="DNK6638",
    detail=[
        "The side leans in 29 degrees, from 132.2 mm at the foot to 117.2 mm near the top, then a rounded edge.",
        "21 scoops, wide at the bottom, narrow at the top; each has an upright back wall and a half-moon ceiling. Their form was read on the drawing of the DDJ-SB2, their width and height agree with the rear view of the DDJ-RB.",
        "It stands in a bright silver ring that slopes down to the opening: 142.8 mm outside, about 133.5 mm inside.",
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.0, "the touch plate is a sensor, it does not move", 0.2)
    ),
    refs=[
        ("T5", "plan with 21 scoops"),
        ("R8", "side view with the scoops"),
        ("UJOG", "rim, ring and plate close up"),
        ("TOP", "both jogs from above"),
        ("HERO", "rim and scoops at an angle"),
    ],
    build=[
        "Turn the outline.",
        "Cut 21 scoops.",
        "Lay the plate into the top.",
        "Silver ring round it in the cover, sloping down to the opening.",
    ],
    unknown=["depth of the ring round the jog"],
)
pr = lambda v, t: photo(
    v, "TOP", t + "; the drawing has the middle print 12 % smaller, the photos of real units agree with the maker photo", 0.2
)
P.part(
    "jog_plate",
    "Jog wheel: metal plate",
    "jog",
    dict(dia=T["F167"].w, h=est(0.5, "thin metal sheet on tape", 0.2)),
    look=dict(type="jog_plate"),
    dims=dict(
        print_outer_dia=photo(56.4, "TOP", "black printed disc", 0.5),
        ring_r0=pr(20.8, "bare metal ring"),
        ring_r1=pr(23.4, "bare metal ring"),
        tick_r0=pr(16.7, "ring of ticks"),
        tick_r1=pr(18.15, "ring of ticks"),
        tick_count=photo(120, "TOP", "counted", 0),
        tick_deg=photo(1.6, "TOP", "width of a tick", 0.3),
    ),
    material="metal sheet",
    colour="#3a3a3c",
    finish="spun, dark, bright fan shaped highlights; black printed disc with bare metal marks in the middle",
    maker_part="DAH3113",
    refs=[
        ("T5", "plan"),
        ("TOP", "plate and print, 7.25 px per mm"),
        ("UJOG", "plate of a used unit close up"),
        ("UTOP", "both plates of a used unit"),
        ("SM47", "number 12"),
    ],
    build=[
        "Flat disc with a radial anisotropic finish.",
        "Black disc 56.4 mm in the middle; a ring and 120 ticks stay bare metal. The middle carries a software logo 18.5 x 21 mm: leave it blank.",
    ],
    unknown=["true thickness"],
)
# ---- level window -------------------------------------------------------------------------------------------------------------
P.part(
    "meter_lens",
    "Channel level window",
    "lens",
    dict(w=T["F91"].w, d=T["F91"].h, h=est(0.3, "nearly flush with the panel on the photos", 0.2)),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        inner_w=drw(26.53, "S11", "inner edge", 0.15),
        inner_d=drw(43.45, "S11", "inner edge", 0.15),
        corner_r=drw(1.81, "S11", "drawn outline", 0.1),
        segment_w=drw(2.58, "S9", "two columns of dashes", 0.05),
        segment_d=drw(5.55, "S9", "eight dashes", 0.05),
        dash_w=drw(1.1, "S9", "160 dashes", 0.05),
        dash_d=drw(0.3, "S9", "160 dashes", 0.03),
        dash_pitch=drw(0.75, "S9", "eight dashes", 0.01),
        dash_column_gap=drw(1.48, "S9", "middle to middle", 0.03),
        segment_pitch=drw(8.51, "S9", "middle to middle", 0.03),
        column_pitch=drw(11.02, "S9", "channel 1 to channel 2", 0.05),
        leds_below_window_top=est(0.25, "the dashes are a mask right under the window", 0.5),
    ),
    light=dict(colour="from the rear: red, amber, green, green, green", count=10),
    material="smoked acrylic",
    colour="#050506",
    finish="gloss",
    maker_part="DAH3036",
    refs=[("S9", "window with its ten segments of 2 x 8 dashes"), ("C_MIX", "lit window close up"), ("SM47", "number 22")],
    build=["Thin rounded plate.", "Ten segments, each two columns of eight small dashes, glow through it."],
)


# ---- sockets and rear pieces ------------------------------------------------------------------------------------------------------
# ---- sockets and rear pieces ------------------------------------------------------------------------------------------------------
def rca(id, name, colour, code, **k):
    P.part(
        id,
        name,
        "socket",
        dict(dia=R["F20"].w, protrude=drw(4.2, "S7l", "drawn outline past the rear wall", 0.1)),
        look=dict(type="socket", style=f"rca_{colour}"),
        dims=dict(
            flange_dia=R["F20"].w,
            barrel_dia=drw(8.31, "S7r+T5", "barrel; 8.31 wide in plan too", 0.1),
            insert_dia=R["F21"].w,
            hole_dia=drw(3.4, "S7r", "hole for the pin; 4.0 here", 0.3),
            wall_hole_dia=drw(14.15, "S7r", "drawn outline: two round holes that touch", 0.1),
            pitch=drw(14.01, "S7r", "drawn outline", 0.05),
            lug_hole_dia=drw(7.0, "S7r", "drawn outline: round lug for the screw between the two holes", 0.2),
            block_behind_wall=est(2.6, "front face of the black block, seen through the holes on the photo of a used unit", 0.8),
        ),
        profile=dict(
            kind="solids",
            what="black block behind the wall, metal barrel, coloured insert with the hole for the pin",
            c="drw",
            src="S7r+S7l+UREAR",
            tol=0.2,
            base="rear wall; plus = out of the wall",
            solids=[
                dict(cyl=[6.71, 3.0], at=[0, 0, 1.25], colour=code),
                dict(box=[14.0, 17.0, 7], at=[0, 0, -9.6], colour="#0a0a0b"),
                dict(cyl=[11.3, 1.3], at=[0, 0, -2.6], colour="#0a0a0b"),
                dict(cyl=[10.01, 1.8], at=[0, 0, -2.6], metal=True, colour="#b9b9bc"),
                dict(cyl=[8.31, 6.8], at=[0, 0, -2.6], bevel=0.25, metal=True, colour="#cfcfd2"),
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
            ("S7r", "four circles, the two holes and the lug"),
            ("UREAR", "both sockets close up on a used unit: block, barrel, insert"),
            ("C_USB", "both sockets straight on"),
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
        w=drw(9.06, "S7r", "mouth; 9.42 here with its strokes", 0.2),
        hgt=drw(8.39, "S7r", "mouth; 8.82 here with its strokes", 0.2),
        recess=photo(
            2.1,
            "UREAR",
            "the plate lies as deep as the wall is thick: width of the dark reveal at the left and lower edge of the window",
            0.4,
        ),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        window_w=R["F22"].w,
        window_z0=R["F22"].z0,
        window_z1=drw(21.87, "S7r", "drawn outline: straight part of the window", 0.1),
        tab_w=drw(5.5, "S7r", "drawn outline: round tab of the window above the socket", 0.2),
        tab_top_z=R["F22"].z1,
        mouth_corner_w=photo(1.98, "REAR+C_USB", "both upper corners of the mouth are cut off", 0.2),
        mouth_corner_h=photo(2.1, "REAR+C_USB", "the same", 0.2),
        shell_wall=photo(0.45, "C_USB", "bright double line round the mouth", 0.15),
        tongue_w=drw(5.6, "R8", "tongue", 0.15),
        tongue_h=drw(3.19, "R8", "tongue", 0.15),
        tongue_behind_wall=est(4.0, "between 4 and 5 on the photo of a used unit", 1.0),
    ),
    profile=dict(
        kind="solids",
        what="metal plate behind the window of the wall, mouth of the shell with two cut corners, black tongue with four contacts; own y runs down",
        c="drw",
        src="S7r+C_USB",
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
        ("S7r", "window, mouth and tongue"),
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
    dict(w=R["F30"].w, hgt=R["F30"].h, recess=est(4, "usual depth of the standard slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=R["F30"].r),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[
        ("S7r", "slot"),
        ("C_USB", "slot beside the sockets"),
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
    dict(dia=T["F0"].w, protrude=drw(5.2, "T5", "past the rear wall in plan", 0.1)),
    look=dict(type="knob", style="smooth", body_color="#0c0c0d"),
    dims=dict(
        cap_dia=R["F15"].w,
        wall_hole_dia=R["F3"].w,
        edge_bevel=drw(0.5, "T5+R8", "from 6.0 to 5.0 wide", 0.1),
        teeth=photo(44, "xLEFT", "counted on the same control in the DDJ-SB2", 6),
        notch_w=photo(0.7, "REAR", "pointer: a dark notch in the end face", 0.15),
        notch_len=photo(1.8, "REAR", "from the edge inwards", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="short cylinder with fine teeth, bevelled end and a notch as its pointer",
        c="drw",
        src="R8+T5",
        tol=0.15,
        base="rear wall",
        solids=[
            dict(xy=TEETH, h=7.2, at=[0, 0, -2], within=dict(rz=[[0, -2], [3.0, -2], [3.0, 4.7], [2.5, 5.2], [0, 5.2]])),
            dict(box=[0.7, 1.85, 1.2], at=[0, -2.1, 4.7], cut=True),
        ],
    ),
    material="plastic",
    colour="#0c0c0d",
    finish="satin black",
    maker_part="on the control DCS1111",
    motion=dict(kind="rotate", axis="y", range_deg=drw(300, "R8", "end marks at 210 and 150 degrees", 5)),
    refs=[
        ("R8", "two circles with nine dots round them"),
        ("T5", "stands 5.2 mm out of the wall"),
        ("REAR", "knob straight on: teeth and notch"),
        ("UREAR", "knob on a used unit"),
    ],
    detail=["The notch points straight up in the middle position."],
    build=["Short cylinder with fine teeth and a bevelled end in an 8 mm hole.", "Cut the notch."],
)
P.part(
    "jack_635",
    "6.35 mm microphone jack",
    "socket",
    dict(dia=R["F16"].w, protrude=drw(2.4, "T5", "past the rear wall in plan", 0.1)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        wall_hole_dia=R["F16"].w, nose_dia=R["F17"].w, ring_outer_dia=photo(8.7, "REAR", "gold ring", 0.2), hole_dia=R["F18"].w
    ),
    profile=dict(
        kind="solids",
        what="black round nose that stands out of the wall, gold ring with a leaning face, dark hole",
        c="drw",
        src="R8+T5+REAR",
        tol=0.2,
        base="rear wall",
        solids=[
            dict(cyl=[10.63, 5.4], at=[0, 0, -3], bevel=0.35, colour="#0b0b0c"),
            dict(cyl=[8.7, 1.2], at=[0, 0, 1.4], cut=True),
            dict(rz=[[3.23, -3], [4.35, -3], [4.35, 2.2], [3.45, 1.8], [3.23, 1.3], [3.23, -3]], metal=True, colour="#c9a24a"),
            dict(cyl=[6.45, 9], at=[0, 0, -4], cut=True),
            dict(cyl=[7.5, 0.5], at=[0, 0, -7], colour="#030303"),
        ],
    ),
    material="black plastic body, gold plated ring",
    colour="#0b0b0c body, #c9a24a ring",
    finish="satin body, bright ring",
    standard="jack-6.35-panel",
    refs=[
        ("R8", "three circles"),
        ("T5", "nose in plan"),
        ("REAR", "jack straight on"),
        ("UREAR", "jack on a used unit at an angle"),
        ("SM47", "number 40: the nut M12 (NKX2FNI) sits inside on the bracket"),
    ],
    detail=[
        "No nut is seen from outside: the nut of the parts list holds the jack on the bracket inside.",
        "A gap of 1.1 mm runs round the nose.",
    ],
    build=["Hole 12.8 mm wide in the wall.", "Black nose, gold ring, dark hole."],
)
P.part(
    "jack_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=F["F122"].w, protrude=est(0.2, "nearly flush with the wall on the photos", 0.3)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(
        wall_hole_dia=F["F121"].w,
        bush_dia=F["F122"].w,
        hole_dia=drw(4.58, "F8", "inner circle; the hole of the plug itself is 3.5", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="black bush with a small bevel in its hole",
        c="drw",
        src="F8",
        tol=0.2,
        base="front wall",
        solids=[
            dict(rz=[[0, -4], [3.81, -4], [3.81, -0.3], [3.4, 0.2], [0, 0.2]], colour="#101010"),
            dict(rz=[[0, -0.6], [1.8, -0.6], [2.29, 0.5], [0, 0.5]], cut=True),
            dict(cyl=[3.6, 9], at=[0, 0, -3.6], cut=True),
        ],
    ),
    material="black plastic bush",
    colour="#101010",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[
        ("F8", "three circles"),
        ("FRONT", "jack under its word, straight on"),
        ("UFRONT", "jack on a used unit"),
        ("SM47", "front board"),
    ],
    build=["Hole 9.8 mm in the wall, bush 7.6 mm in it, hole 3.6 mm."],
)
P.part(
    "case_screw",
    "Black tapping screw 3 x 12 mm",
    "screw",
    dict(
        dia=photo(5.1, "xUPLATE15", "4.95 on the straight close-up of the rear, 5.1 to 5.6 in the wells of the type plate", 0.4),
        h=est(2.0, "usual pan head", 0.4),
    ),
    look=dict(type="screw"),
    dims=dict(
        cross_w=photo(3.4, "REAR+xUPLATE15", "3.0 on the rear, 3.8 in the wells of the type plate", 0.5),
        cross_arm=photo(0.9, "REAR", "width of an arm", 0.2),
        thread_dia=drw(3.0, "SM48", "BPZ30P100: 3 mm", 0.1),
        thread_len=drw(12.0, "SM48", "BPZ30P120: 12 mm", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="low round head with a cross recess",
        c="photo",
        src="C_USB+xSCREWSHOP",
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
    maker_part="BPZ30P120FTB",
    refs=[
        ("SM47", "number 45: 15 in the bottom"),
        ("SM48", "number 45 of the parts list"),
        ("xSCREWSHOP", "a screw of the same kind, 10 mm long, on its own"),
        ("C_USB", "screw above the USB socket straight on"),
        ("UREAR", "both screws of the rear wall"),
        ("xUPLATE15", "two screws in their wells"),
    ],
    build=["Low round head with a cross recess."],
)

# ---- placement: case ------------------------------------------------------------------------------------------------------------
P.place("top_case", "case", float(W) / 2, float(D) / 2, FOOT)
P.place("bottom_pan", "pan", MX, PY, FOOT, parent="case", note="it stands between the front and the rear wall")
P.place("top_cover", "cover", MX, MY, H - 2.0, parent="case")
for n, x, y in (
    ("rear_left", 47.06, 17.02),
    ("rear_right", 435.51, 17.02),
    ("middle", 241.31, 133.62),
    ("front_left", 47.06, 250.30),
    ("front_right", 435.51, 250.30),
):
    P.place("foot", f"foot_{n}", low(x), low(y), 0, parent="pan")
for i, (x, y) in enumerate(WELLS):
    deep = (
        photo(21.7 + 2.0, "xUFOOT", "head 20 mm deep in its well, measured on the sister unit", 4)
        if not (x in PLATE_WELLS and y < 100)
        else photo(9.8 + 2.0, "xUPLATE15", "head 8 mm deep in its well, measured on the sister unit", 2)
    )
    P.place("case_screw", f"case_screw_{i + 1}", low(x), low(y), deep, face="bottom", parent="pan")

# ---- placement: decks -------------------------------------------------------------------------------------------------------------
DX = 294.37  # the right deck repeats the left one at this distance: every one of its shapes was read in the drawing, all agree within .03
DECK = dict(
    deck_left=dict(
        n=1,
        on=93,
        beat=(215, 217),
        lev=588,
        jog=(165, 167),
        cap=2331,
        shift=95,
        sync=92,
        cue=82,
        play=160,
        modes=(176, 178, 180, 182),
        pads=(192, 198, 204, 210, 195, 201, 207, 213),
        loop=(223, 225),
    ),
    deck_right=dict(
        n=2,
        on=383,
        beat=(421, 423),
        lev=723,
        jog=(394, 396),
        cap=2341,
        shift=385,
        sync=464,
        cue=83,
        play=392,
        modes=(184, 186, 188, 190),
        pads=(398, 404, 410, 416, 401, 407, 413, 419),
        loop=(429, 431),
    ),
)
at = lambda n: T[f"F{n}"]
for s, d in DECK.items():
    m = lambda x: dict(manual_ref=f"deck {x}")
    n = d["n"]
    P.put("key_fx", f"{s}.fx_on", at(d["on"]), s, f"FX{n} on/off", label="FX", sublabel="SELECT", manual_ref="effect 1")
    for f, i, l, b in zip(d["beat"], ("beat_down", "beat_up"), ("Beat, shorter", "Beat, longer"), ("AUTO", "TAP")):
        P.put("key_beat", f"{s}.{i}", at(f), s, l, label="BEAT", sublabel=b, manual_ref="effect 2, 3")
    P.put("knob", f"{s}.fx_level", at(d["lev"]), s, f"FX{n} level/depth", label="LEVEL/DEPTH", manual_ref="effect 4")
    q = at(d["cap"])
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        (q.x, q.y),
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=q.x, y0=15.02, y1=61.08, w=3.0),
        scale=dict(
            x0=round(float(q.x) - 10.3, 2),
            x1=round(float(q.x) + 10.3, 2),
            y0=18.53,
            y1=57.57,
            ticks=11,
            major_every=5,
            line_mm=0.28,
            major_line_mm=1.0,
        ),
        **m("1"),
    )
    j, jp = (at(f) for f in d["jog"])
    P.put("jog_rim", f"{s}.jog", (j.x, j.y), s, "Jog wheel", **m("2"))
    P.place("jog_plate", f"{s}.jog_plate", jp.x, jp.y, float(H) + 13.2, parent=f"{s}.jog")
    P.put("key_shift", f"{s}.shift", at(d["shift"]), s, "Shift", label="SHIFT", **m("13"))
    P.put("key_sync", f"{s}.sync", (at(d["sync"]).x, at(d["sync"]).y), s, "Sync", sublabel="MASTER", **m("12"))
    P.put("key_cue", f"{s}.cue", (at(d["cue"]).x, at(d["cue"]).y), s, "Cue", **m("11"))
    P.put("key_play", f"{s}.play", (at(d["play"]).x, at(d["play"]).y), s, "Play/pause", label="PLAY/PAUSE", **m("10"))
    for f, (i, a, b, k) in zip(
        d["modes"],
        (
            ("hot_cue", "HOT CUE", "BEAT JUMP", 3),
            ("pad_fx1", "PAD FX1", "PAD FX2", 4),
            ("slicer", "SLICER", "SLICER LOOP", 5),
            ("sampler", "SAMPLER", "SEQUENCE CALL", 6),
        ),
    ):
        P.put("key_mode", f"{s}.mode_{i}", at(f), s, f"{a} mode", cap_text=a, sublabel=b, **m(k))
    for i, f in enumerate(d["pads"]):
        P.put("pad", f"{s}.pad{i + 1}", at(f), s, f"Pad {i + 1}", **m("7"))
    for f, i, b, k in zip(d["loop"], ("in", "out"), ("RE-TRIGGER", "RELOOP/EXIT"), (9, 8)):
        P.put("key_loop", f"{s}.loop_{i}", at(f), s, f"Loop {i}", label="LOOP", sublabel=b, **m(k))
# ---- placement: mixer -----------------------------------------------------------------------------------------------------------------
EQ = {1: (858, 1395, 1665, 1935, 2205), 2: (1260, 1530, 1800, 2070, 2329)}
for c, load, cap, cue in ((1, 98, 2348, 172), (2, 163, 2355, 174)):
    P.put(
        "key_load",
        f"mixer.load_{c}",
        at(load),
        "mixer",
        f"Load, deck {c}",
        label="LOAD",
        sublabel="INST. DOUBLES",
        manual_ref="browser 1",
    )
    for f, i, k in zip(EQ[c], ("trim", "hi", "mid", "low", "filter"), (1, 2, 2, 2, 3)):
        P.put("knob", f"mixer.{i}_{c}", at(f), "mixer", f"{i.upper()}, channel {c}", label=i.upper(), manual_ref=f"mixer {k}")
    P.put(
        "key_cue_small",
        f"mixer.cue_{c}",
        at(cue),
        "mixer",
        f"Headphones cue, channel {c}",
        label="CUE",
        sublabel="TAP",
        manual_ref="mixer 7",
    )
    q = at(cap)
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (q.x, q.y),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=q.x, y0=172.07, y1=218.04, w=2.66),
        scale=dict(
            x0=round(float(q.x) - 12.01, 2),
            x1=round(float(q.x) + 12.04, 2),
            y0=175.53,
            y1=214.56,
            ticks=11,
            major_every=10,
            line_mm=0.30,
            major_line_mm=1.0,
        ),
        manual_ref="mixer 9",
    )
P.put("browse_knob", "mixer.browse", T["F233"], "mixer", "Browse, press to go on", sublabel="BACK", manual_ref="browser 2")
P.put("knob", "mixer.master_level", at(1128), "mixer", "Master level", label="MASTER LEVEL", manual_ref="mixer 4")
P.put("knob", "mixer.phones_level", at(993), "mixer", "Headphones level", label="HEADPHONES LEVEL", manual_ref="mixer 5")
P.put(
    "key_master",
    "mixer.cue_master",
    at(170),
    "mixer",
    "Headphones cue, master",
    label="CUE",
    sublabel="PANEL",
    manual_ref="mixer 6",
)
P.put(
    "meter_lens",
    "mixer.level_meter",
    T["F91"],
    "mixer",
    "Channel level",
    label="CHANNEL LEVEL",
    leds=dict(
        count=5,
        pitch=8.51,
        y0=178.52,
        columns=[235.8, 246.81],
        w=2.58,
        d=5.55,
        colors=["#fb3a3e", "#fdaf4c", "#fdaf4c", "#7be31a", "#7be31a"],
        shape="two columns of eight dashes 1.1 x 0.3 mm, 0.75 mm apart",
    ),
    manual_ref="mixer 8",
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    (T["F2362"].x, T["F2362"].y),
    "mixer",
    "Crossfader",
    cap=dict(
        w=drw(9.01, "S7r", "turned by 90 degrees", 0.1),
        d=drw(20.82, "S7r", "turned by 90 degrees", 0.1),
        h=drw(16.21, "S7r+S7l", "the same piece as the channel fader cap", 0.1),
        color="#0e0e0f",
        finish="satin",
        line=True,
        line_color="#f0f0f0",
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=T["F2362"].y, x0=215.32, x1=267.45, w=2.66),
    scale=dict(x0=219.78, x1=262.99, y0=235.6, y1=259.64, ticks=11, major_every=5, line_mm=0.30, major_line_mm=1.0),
    manual_ref="mixer 10",
)
# ---- placement: rear and front ----------------------------------------------------------------------------------------------------------
RCAZ = R["F20"].y
P.put(
    "rca_white",
    "rear.master_l",
    (R["F25"].x, RCAZ),
    "rear",
    "Master, left",
    face="rear",
    label="L",
    style="rca_white",
    manual_ref="rear 3",
)
P.put(
    "rca_red",
    "rear.master_r",
    (R["F20"].x, RCAZ),
    "rear",
    "Master, right",
    face="rear",
    label="R",
    style="rca_red",
    manual_ref="rear 3",
)
P.put("kensington", "rear.lock", R["F30"], "rear", "Kensington security slot", face="rear", manual_ref="rear 1")
P.put("usb_b", "rear.usb", R["F28"], "rear", "USB", face="rear", label="USB", manual_ref="rear 2")
P.put("jack_635", "rear.mic", R["F16"], "rear", "Microphone in", face="rear", label="MIC", manual_ref="rear 4")
P.put("mic_level_knob", "rear.mic_level", R["F15"], "rear", "Microphone level", face="rear", label="LEVEL", manual_ref="rear 5")
P.put("jack_35", "front.phones", F["F121"], "front", "Headphones", face="front", label="PHONES", manual_ref="front 1")
P.place(
    "case_screw",
    "rear.usb_screw",
    drw(147.99, "R8", "middle of the round tab", 0.3),
    photo(2.1, "xUREAR", "it lies on the plate behind the wall, measured on the sister unit", 0.4),
    photo(22.8, "REAR", "straight rear view", 0.3),
    face="rear",
    parent="case",
)
P.place(
    "case_screw",
    "rear.rca_screw",
    drw(110.85, "R8", "middle between the two sockets", 0.15),
    photo(3.5, "xUREAR", "measured on the sister unit", 0.6),
    photo(22.6, "REAR", "straight rear view", 0.3),
    face="rear",
    parent="case",
)

# ---- printing: every place was read off the outlined letters of the drawing (box of the ink) --------------------------------------------------
WHITE, INK = "#dcdcdc", "#141415"
L3 = lambda q, dx: [round(q[0] + dx, 2), q[1], round(q[2] + dx, 2), q[3]]


def bx(cx, cy, w, h):
    return round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)


def say(t, cx, cy, w, h, dx=0.0, s="T5", **k):
    P.print("printed_text", L3(bx(cx, cy, w, h), dx), s, text=t, size_mm=k.pop("size_mm", h), color=k.pop("color", WHITE), **k)


def field(t, cx, cy, w, h, tw, th, dx=0.0, s="T5", color=WHITE, **k):
    P.print(
        "printed_box",
        L3(bx(cx, cy, w, h), dx),
        s,
        text=t,
        text_rect=L3(bx(cx, cy, tw, th), dx),
        size_mm=th,
        text_color=INK,
        color=color,
        corner_r=k.pop("corner_r", 0.2),
        **k,
    )


def line(pts, w, dx=0.0, s="T5", color=WHITE, **k):
    xs, ys = [p[0] + dx for p in pts], [p[1] for p in pts]
    P.print(
        "printed_line",
        [round(min(xs) - w / 2, 2), round(min(ys) - w / 2, 2), round(max(xs) + w / 2, 2), round(max(ys) + w / 2, 2)],
        s,
        points=[[round(x, 2), y] for x, y in zip(xs, ys)],
        line_mm=w,
        color=color,
        **k,
    )


def shape(ids, icon, color=WHITE, **k):
    q = [T[i] for i in ids]
    P.print(
        "printed_icon",
        [min(float(a.x0) for a in q), min(float(a.y0) for a in q), max(float(a.x1) for a in q), max(float(a.y1) for a in q)],
        "T5",
        icon=icon,
        outlines=[[[round(x, 2), round(y, 2)] for x, y in a.pts] for a in q],
        color=color,
        **k,
    )


def black(rect, dx, level, src="T5", **k):
    P.print("printed_fill", L3(rect, dx), src, level=level, color="#0b0b0c", corner_r=k.pop("corner_r", 0.2), **k)


SH = "second use of the key, together with SHIFT"


def scale(x, y, what, zero="line", skip=()):
    P.print(
        "printed_dots",
        [round(x - 10.4, 2), round(y - 10.4, 2), round(x + 10.4, 2), round(y + 10.4, 2)],
        "T5",
        centre=[round(x, 2), round(y, 2)],
        r_mm=9.8,
        dot_mm=1.0,
        angles_deg=[a for a in range(-120, 121, 30) if a not in skip and not (a == 0 and zero == "line")],
        end_dashes=dict(angles_deg=[-150, 150], r0=7.6, r1=10.0, w=0.5),
        color=WHITE,
        note=what,
    )
    zero == "line" and line(
        [(round(x, 2), round(y - 10.54, 2)), (round(x, 2), round(y - 7.5, 2))], 0.5, note="mark for the middle"
    )


LB, OR, RD, GN = "#7cc4ff", "#ffb24a", "#ff4a55", "#8df02a"
for s, d in DECK.items():
    r = s == "deck_right"
    dx = DX if r else 0.0
    jx, jy = float(at(d["jog"][0]).x), float(at(d["jog"][0]).y)
    kx, ky = float(at(d["lev"]).x), float(at(d["lev"]).y)
    # effects
    say(f'FX{d["n"]}', 23.64, 25.13, 9.05, 3.98, dx)
    say("FX", 53.17, 25.59, 4.26, 2.48, dx)
    say("BEAT", 87.06, 25.59, 8.72, 2.48, dx)
    say("LEVEL/", 135.58, 23.98, 12.01, 2.59, dx)
    say("DEPTH", 135.10, 27.72, 11.05, 2.49, dx)
    say("MIN", 109.34, 39.79, 4.86, 1.99, dx)
    say("MAX", 128.61, 39.79, 6.13, 1.99, dx)
    line(
        [
            (45.3, 32.04),
            (37.55, 32.04),
            (37.55, 19.0),
            (37.8, 18.4),
            (38.4, 18.23),
            (142.7, 18.23),
            (143.3, 18.4),
            (143.51, 19.0),
            (143.51, 32.04),
            (129.4, 32.04),
        ],
        0.40,
        dx,
        note="frame of the effect section, open at the keys and the knob",
    )
    line([(61.57, 32.04), (73.44, 32.04)], 0.40, dx, note="the same line between two keys")
    line([(100.27, 32.04), (107.53, 32.04)], 0.40, dx, note="the same line up to the scale of the knob")
    scale(kx, ky, "scale of the LEVEL/DEPTH knob")
    field("SELECT", 53.07, 38.75, 14.65, 3.0, 10.48, 2.14, dx, note=SH)
    field("AUTO", 79.60, 39.03, 10.01, 3.04, 7.68, 2.14, dx, note=SH)
    field("TAP", 94.22, 39.03, 10.02, 3.04, 5.28, 2.04, dx, note=SH)
    P.print(
        "recess",
        L3((84.6, 28.41, 89.1, 35.67), dx),
        "T5",
        corner_r=0.2,
        note="dark bridge between the two BEAT keys, part of their opening",
    )
    black(bx(53.06, 32.03, 12.41, 4.43), dx, 1.5, note="black window on the key")
    say("ON", 53.06, 32.03, 4.79, 2.61, dx, level=1.5, color=LB, lit=True)
    for x, a in ((79.60, -1), (94.12, 1)):
        black(bx(x, 32.04, 7.90, 4.41), dx, 1.5, note="black window on the key")
        P.print(
            "printed_icon",
            L3(bx(x + 0.0, 32.04, 2.68, 2.14), dx),
            "T5",
            icon="triangle",
            outline=[
                [round(x + dx + 1.34 * a, 2), 32.04],
                [round(x + dx - 1.34 * a, 2), 30.97],
                [round(x + dx - 1.34 * a, 2), 33.11],
            ],
            level=1.5,
            color=LB,
            lit=True,
            note="filled triangle",
        )
    # tempo
    say("−", 152.43, 18.52, 2.5, 0.5, dx)
    say("0", 152.46, 37.99, 1.69, 2.53, dx)
    say("+", 152.43, 57.57, 2.5, 2.5, dx)
    say("TEMPO", 165.66, 69.83, 12.12, 2.61, dx)
    P.print(
        "printed_dots",
        L3((152.16, 22.14, 152.76, 53.83), dx),
        "T5",
        points=[
            [round(152.46 + dx, 2), y]
            for y in (22.44, 24.39, 26.34, 28.3, 30.25, 32.2, 34.15, 41.82, 43.77, 45.72, 47.68, 49.63, 51.58, 53.53)
        ],
        dot_mm=0.60,
        color=WHITE,
        note="between - and 0 and between 0 and +",
    )
    # jog
    P.print(
        "recess",
        [round(jx - 71.39, 2), round(jy - 71.39, 2), round(jx + 71.39, 2), round(jy + 71.39, 2)],
        "T5",
        corner_r=71.39,
        note="opening of the jog with its ring",
    )
    P.print(
        "printed_arc",
        [round(jx - 71.39, 2), round(jy - 71.39, 2), round(jx + 71.39, 2), round(jy + 71.39, 2)],
        "T5+TOP",
        centre=[jx, jy],
        r_outer=71.39,
        r_middle_of_line=69.07,
        arcs=[dict(a0=0, a1=360, w0=4.64, w1=4.64)],
        color="#a4a4a8",
        note="bright silver ring round the jog; it slopes down to the opening, its depth is not known",
    )
    shape(
        ["F3237" if r else "F2937"],
        "field along the jog with an arrow at each end",
        note="white field, second use of the jog with SHIFT",
    )
    P.print(
        "printed_arc_text",
        L3((39, 52, 54.5, 66), dx),
        "T5",
        text="− SEARCH +",
        centre=[jx, jy],
        r_mm=74.0,
        from_deg=-47.3,
        to_deg=-32.0,
        size_mm=2.1,
        color=INK,
        note="dark letters on the white field, their feet toward the jog",
    )
    shape(["F3239" if r else "F2939"], "thin arrow along the jog", note="reverse")
    shape(["F3245" if r else "F2945"], "thin arrow along the jog", note="forward")
    say("−", 46.5, 175.9, 1.94, 0.39, dx)
    say("REV", 46.50, 179.35, 6.70, 2.49, dx)
    say("+", 142.10, 175.86, 1.99, 2.0, dx)
    say("FWD", 142.38, 179.26, 7.46, 2.49, dx)
    # left column
    field("SHIFT", 22.73, 152.71, 11.39, 2.96, 7.98, 2.16, dx, corner_r=0.1)
    field("MASTER", 22.73, 192.18, 12.72, 2.96, 11.28, 2.14, dx, note=SH)
    say("PLAY/PAUSE", 22.73, 252.68, 22.52, 2.59, dx)
    P.print("recess", L3(bx(22.73, 182.03, 14.33, 14.33), dx), "T5", corner_r=7.16, note="black dished well of SYNC")
    for y in (209.06, 236.97):
        P.print("recess", L3(bx(22.73, y, 24.8, 24.8), dx), "T5", corner_r=12.4, note="black dished well of the key")
        P.print(
            "printed_arc",
            L3(bx(22.73, y, 26.05, 26.05), dx),
            "T5+TOP",
            centre=[round(22.73 + dx, 2), y],
            r_outer=13.025,
            r_middle_of_line=12.71,
            arcs=[dict(a0=0, a1=360, w0=0.62, w1=0.62)],
            color=WHITE,
            note="white ring round the key",
        )
    black(bx(22.73, 182.04, 8.41, 8.41), dx, 1.5, corner_r=4.2, note="black print on the key")
    say("SYNC", 22.73, 182.04, 7.84, 2.23, dx, level=1.5, color=RD, lit=True)
    say("CUE", 22.46, 209.03, 7.10, 2.67, dx, level=1.5, color=OR, lit=True)
    field(
        "|◄",
        22.73,
        214.83,
        5.49,
        2.75,
        2.64,
        1.78,
        dx,
        level=1.5,
        corner_r=0.3,
        note="light grey field on the key: back to the start, with SHIFT",
    )
    say("▶/❚❚", 22.72, 237.10, 8.23, 2.51, dx, level=1.5, color=GN, lit=True)
    # mode keys and pads
    for t, b, x, w, tw in (
        ("HOT CUE", "BEAT JUMP", 53.55, 15.3, 15.76),
        ("PAD FX1", "PAD FX2", 80.52, 14.1, 11.6),
        ("SLICER", "SLICER LOOP", 107.56, 12.2, 18.25),
        ("SAMPLER", "SEQUENCE CALL", 134.59, 16.45, 17.48),
    ):
        black(bx(x, 195.75, 19.43, 4.20), dx, 2.0, note="black print on the key")
        say(t, x + 0.08, 195.77, w, 2.64, dx, level=2.0, color=RD, lit=True)
        field(b, x + 0.05, 201.92, 21.23, 3.0, tw, 2.1, dx, note=SH)
        for y in (215.7, 242.75):
            black(bx(x, y, 19.83, 19.82), dx, 2.0, corner_r=0.3, note="black print on the pad")
    # loop
    say("LOOP", 165.91, 198.75, 9.21, 2.58, dx)
    line([(153.03, 198.75), (159.70, 198.75)], 0.40, dx, note="line beside LOOP")
    line([(171.71, 198.75), (178.36, 198.75)], 0.40, dx, note="line beside LOOP")
    say("4BEAT", 159.83, 204.72, 9.06, 1.99, dx)
    line([(152.3, 204.72), (154.15, 204.72)], 0.56, dx, note="dash before 4BEAT: hold the key")
    P.print(
        "recess",
        L3((163.4, 207.76, 167.9, 215.02), dx),
        "T5",
        corner_r=0.2,
        note="dark bridge between the two keys, part of their opening",
    )
    for x, t, w in ((158.41, "IN", 2.99), (172.92, "OUT", 6.71)):
        black(bx(x, 211.39, 7.90, 4.41), dx, 1.5, note="black window on the key")
        say(t, x + 0.06, 211.39, w, 2.56, dx, level=1.5, color=OR, lit=True)
    for x, a, aw, b, bw in ((159.03, "RE-", 4.3, "TRIGGER", 10.47), (172.35, "RELOOP", 10.01, "/EXIT", 6.66)):
        P.print(
            "printed_box",
            L3(bx(x, 219.86, 12.01, 5.75), dx),
            "T5",
            color=WHITE,
            corner_r=0.2,
            note="field with two lines of letters; " + SH,
        )
        say(a, x, 218.55, aw, 2.09, dx, color=INK)
        say(b, x, 221.19, bw, 2.12, dx, color=INK)
    # middle of the jog plate
    top = 13.75
    ring = lambda R0: [round(jx - R0, 2), round(jy - R0, 2), round(jx + R0, 2), round(jy + R0, 2)]
    P.print(
        "printed_fill",
        ring(28.2),
        "TOP",
        level=top,
        corner_r=28.2,
        color="#08080a",
        note="black printed disc in the middle of the plate; the marks on it are left bare metal",
    )
    P.print(
        "printed_arc",
        ring(23.4),
        "TOP",
        centre=[jx, jy],
        r_outer=23.4,
        r_middle_of_line=22.1,
        level=round(top + 0.05, 2),
        arcs=[dict(a0=0, a1=360, w0=2.6, w1=2.6)],
        color="#b4b4b8",
        note="bare metal ring",
    )
    P.print(
        "printed_ticks",
        ring(18.15),
        "TOP",
        centre=[jx, jy],
        r0=16.68,
        r1=18.15,
        level=round(top + 0.05, 2),
        marks=[[3 * i, 0.47] for i in range(120)],
        color="#b4b4b8",
        note="120 bare metal ticks",
    )
    P.brand(list(ring(12.0)), "T5+TOP", "software logo in the middle of the jog plate")
P.brand([150.5, 239.5, 180.0, 245.0], "T5", "software logo, left deck")
say("PERFORMANCE", 459.99, 241.59, 21.56, 2.14)
say("DJ CONTROLLER", 459.98, 245.03, 23.5, 2.12)
P.brand([448.5, 248.0, 472.6, 253.2], "T5", "model name, right deck")
# mixer
for x in (185.77, 296.84):
    line([(x, 8.0), (x, 259.33)], 0.60, note="line between a deck and the mixer")
for x in (226.04, 256.58):
    line([(x, 39.6), (x, 156.25)], 0.30, note="line beside the middle column")
line([(219.12, 16.82), (230.44, 16.82)], 0.30, note="line from LOAD to BROWSE")
line([(252.17, 16.82), (263.49, 16.82)], 0.30, note="line from LOAD to BROWSE")
field("BACK", 241.31, 28.20, 10.64, 3.0, 7.69, 2.14, note=SH)
for c in (1, 2):
    a = 65.08 * (c - 1)
    say("LOAD", 209.17, 10.87, 9.07, 2.58, a)
    say("INST. DOUBLES", 209.5, 22.52, 20.5, 2.09, a)
    P.print(
        "printed_dots",
        L3((195.7, 10.5, 203.3, 22.9), a),
        "T5",
        points=[[round(x + a, 2), y] for x, y in ((202.93, 10.87), (196.06, 22.52), (197.56, 22.52))],
        dot_mm=0.6,
        color=WHITE,
        note="one dot = press once, two dots = press twice",
    )
    ids = EQ[c]
    for t, y, w in (
        ("TRIM", 27.94, 8.31),
        ("HI", 53.47, 2.95),
        ("MID", 78.94, 6.10),
        ("LOW", 105.04, 7.54),
        ("FILTER", 131.56, 11.36),
    ):
        say(t, 208.75, y, w, 2.49, a)
    for i, y in enumerate((50.53, 76.11, 101.71, 127.16)):
        scale(
            float(at(ids[i]).x),
            float(at(ids[i]).y),
            f'scale of the {("TRIM", "HI", "MID", "LOW")[i]} knob',
            zero="dot" if i == 0 else "line",
        )
        say("−∞" if i == 0 else "−26", 200.2, y, 5.2, 2.03, a)
        say("+9" if i == 0 else "+6", 217.12, y, 3.9, 2.04, a)
    shape(
        ("F53", "F54") if c == 1 else ("F230", "F231"),
        "scale of the FILTER knob",
        note="two white arcs, thin at the middle, wide at both ends",
    )
    say("LPF", 199.45, 153.75, 4.81, 1.99, a)
    say("HPF", 217.92, 153.75, 5.23, 1.99, a)
    say("EQ", (192.84, 290.04)[c - 1], 92.22, 4.57, 2.83)
    shape(("F49", "F50") if c == 1 else ("F52", "F51"), "bracket", note="bracket that ties HI, MID and LOW together")
    say("CUE", (233.70, 248.71)[c - 1], 146.0, 6.96, 2.61)
    x = (233.82, 248.84)[c - 1]
    black(bx(x, 152.64, 5.36, 5.53), 0.0, 1.0, note="black window on the key")
    say(str(c), x, 152.64, (1.24, 1.99)[c - 1], 2.95, level=1.0, color=OR, lit=True)
    field("TAP", x, 159.54, 7.44, 3.0, 5.15, 2.04, note=SH)
    for x in (200.36, 217.18):
        line([(round(x - 4.5, 2), 163.97), (round(x + 4.5, 2), 163.97)], 2.0, a, note="bar beside the channel number")
    say(str(c), (208.38, 273.82)[c - 1], 163.97, (1.64, 2.67)[c - 1], 3.94)
    for i in range(11):
        say(str(10 - i), (193.02, 289.97)[c - 1], round(175.53 + 3.903 * i, 2), 2.83 if not i else 1.38, 2.02)
say("MASTER LEVEL", 241.67, 40.81, 25.5, 2.6)
say("HEADPHONES", 241.51, 80.94, 23.63, 2.58)
say("LEVEL", 241.50, 91.91, 10.28, 2.48)
say("CUE", 241.20, 123.97, 6.96, 2.61)
field("PANEL", 241.31, 137.12, 10.64, 3.0, 8.66, 2.04, note=SH)
say("CHANNEL LEVEL", 241.56, 169.64, 28.56, 2.59)
for f, y, what in (
    (1128, 64.49, "MASTER LEVEL; a bracket takes the place of the dots at 60, 90 and 120 degrees"),
    (993, 115.55, "HEADPHONES LEVEL"),
):
    scale(float(at(f).x), float(at(f).y), "scale of " + what, zero="dot", skip=(60, 90, 120) if f == 1128 else ())
    say("−∞", 233.6, y, 5.0, 2.0)
    say("0", 247.92, y, 1.35, 2.03)
shape(["F42"], "bracket on the scale of MASTER LEVEL", note="bow with a tick at each end and in the middle")
black(bx(241.30, 130.41, 12.41, 4.43), 0.0, 1.5, note="black window on the key")
say("MASTER", 241.29, 130.41, 11.30, 2.12, level=1.5, color=OR, lit=True)
P.brand([213.5, 223.0, 269.5, 230.2], "T5", "maker logo")
say("‹", 209.0, 247.58, 1.76, 3.31, note="arrow at the left end of the crossfader")
say("›", 273.63, 247.58, 1.75, 3.31, note="arrow at the right end of the crossfader")

# ---- printing on rear and front (x from the left edge of the unit as seen from above, z above the desk) --------------------
for x, w, t, tx, tw in ((63.05, 34.73, "MIC", 63.63, 6.20), (111.21, 35.53, "MASTER", 110.82, 14.02)):
    P.print(
        "printed_frame",
        [round(x - w / 2 + 0.24, 2), 7.2, round(x + w / 2 - 0.24, 2), 31.2],
        "R8",
        face="rear",
        color=WHITE,
        line_mm=0.48,
        corner_r=1.0,
        note="rect = middle of the line; only the two upper corners are round",
    )
    P.print(
        "printed_box",
        [round(x - w / 2, 2), 27.18, round(x + w / 2, 2), 31.47],
        "R8",
        face="rear",
        text=t,
        text_rect=list(bx(tx, 29.18, tw, 2.62)),
        size_mm=2.62,
        text_color=INK,
        color=WHITE,
        corner_r=1.0,
        note="white bar along the top of the frame, its two lower corners are square",
    )
for t, *q in (
    ("R", 122.0, 24.3, 1.68, 1.99),
    ("L", 99.91, 24.31, 1.36, 1.98),
    ("USB", 145.49, 29.17, 6.71, 2.59),
    ("LEVEL", 54.62, 22.84, 8.23, 1.99),
    ("−∞", 60.9, 10.14, 4.5, 1.81),
    ("0", 50.22, 10.16, 1.22, 1.82),
):
    say(t, *q, 0.0, "R8", face="rear")
P.print(
    "printed_dots",
    [49.4, 11.2, 60.05, 20.8],
    "R8",
    face="rear",
    centre=[54.73, 15.44],
    r_mm=5.02,
    dot_mm=0.62,
    angles_deg=list(range(-120, 121, 30)),
    end_dashes=dict(angles_deg=[-150, 150], r0=3.4, r1=5.55, w=0.45),
    color=WHITE,
    note="scale of the MIC LEVEL knob",
)
P.print(
    "printed_icon",
    [150.1, 28.3, 154.05, 30.5],
    "R8+REAR",
    face="rear",
    icon="laptop",
    outlines=[
        [
            [150.51, 28.73],
            [150.51, 30.47],
            [153.63, 30.47],
            [153.63, 28.73],
            [150.51, 28.73],
            [150.76, 28.89],
            [153.38, 28.89],
            [153.38, 30.31],
            [150.76, 30.31],
            [150.76, 28.89],
        ],
        [[150.12, 28.2], [154.02, 28.2], [153.7, 28.6], [150.44, 28.6]],
    ],
    color=WHITE,
    note="outline of a small laptop: screen frame and base",
)
P.print(
    "printed_icon",
    [173.02, 25.97, 176.12, 30.41],
    "R8+REAR",
    face="rear",
    icon="padlock",
    outlines=[
        [[173.02, 25.97], [173.02, 28.45], [176.12, 28.45], [176.12, 25.97]],
        [
            [173.42, 28.45],
            [173.42, 29.2],
            [173.75, 30.0],
            [174.57, 30.41],
            [175.39, 30.0],
            [175.72, 29.2],
            [175.72, 28.45],
            [175.22, 28.45],
            [175.22, 29.1],
            [175.0, 29.65],
            [174.57, 29.9],
            [174.14, 29.65],
            [173.92, 29.1],
            [173.92, 28.45],
        ],
    ],
    color=WHITE,
    note="closed padlock over the slot; draw a plain one, without the letter K of the lock maker",
)
say("PHONES", 202.11, 25.0, 14.4, 2.6, 0.0, "FRONT", face="front")
P.brand([318.0, 11.0, 450.0, 28.5], "R8+REAR", "maker logo", face="rear")
P.brand([340.5, 11.0, 451.0, 28.5], "F8+FRONT", "maker logo", face="front")
P.brand([32.5, 11.0, 133.5, 28.5], "F8+FRONT", "software logo", face="front")
for e in ("left", "right"):
    P.brand([72.0, 21.0, 160.0, 34.0], "ULEFT+URIGHT", "maker's name in thin sunk outlines", face=e)

# ---- spare parts: the pieces on their own; the same maker number in the parts lists of the DDJ-RB and the DDJ-SB2 --------------------------
P.spare(
    ["foot"],
    "VEB1349",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/374247/114748/foot-rubber-11__68547.1556868808.jpg?c=2",
    "https://instrumentalparts.com/foot-rubber-stand-uses-veb1349/",
    "spare part VEB1349 rubber foot, seen from below; the shop's picture shows a square pad, compare with the bottom pictures (exploded view no. 10)",
)
P.spare(
    ["knob"],
    "DAA1324",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371158/116961/DAA1324__06099.1681758990.png?c=2",
    "https://instrumentalparts.com/knob-pls/",
    "black knob with white line for EQ, FILTER, MASTER LEVEL, HEADPHONES and FX LEVEL, whole side view (exploded view no. 16)",
)
P.spare(
    ["knob"],
    "DCS1128",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/391016/115201/DCS1128__49836.1567706047.jpg?c=2",
    "https://instrumentalparts.com/pioneer-ddj-djm-replacement-rotary-pot-dcs1128/",
    "rotary control under the knobs, shaft with flat side",
)
P.spare(
    ["browse_knob"],
    "DAA1273",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371134/113885/knob-s-1__66591.1556868470.jpg?c=2",
    "https://instrumentalparts.com/knob-s/",
    "BROWSE knob, black, no line, whole side view (exploded view no. 15)",
)
P.spare(
    ["tempo_cap"],
    "DNK6530",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/373050/114340/knob-tempo-3__78933.1556868658.jpg?c=2",
    "https://instrumentalparts.com/knob-tempo-dnk6530/",
    "TEMPO slider cap, black with white line, from above at an angle (exploded view no. 37)",
)
P.spare(
    ["tempo_cap"],
    "DCV1034",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371953/114108/tempo-fader-vr1208-vr2201-2__70911.1556868557.jpg",
    "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-ddj-xdj-controller-spare-parts/pioneer-ddj-rb-spare-parts-ddjrb/",
    "TEMPO slider unit on its own",
)
P.spare(
    ["fader_cap"],
    "DAC2684",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/390782/116693/DAC2684__83553.1673991803.png?c=2",
    "https://instrumentalparts.com/knob-fader-black---dac2684/",
    "black cap of the channel faders and the crossfader, 1080 px (exploded view no. 19)",
)
P.spare(
    ["fader_cap"],
    "DAC2685",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371432/117658/photo-shot.png_-_2026-04-27T140925.923__64366.1780601146.png?c=2",
    "https://instrumentalparts.com/knob-fader-insert/",
    "white insert that makes the line of the fader caps, straight on, 1080 px (exploded view no. 20)",
)
P.spare(
    ["fader_cap"],
    "DAC2685",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371432/113982/yhst-15436568105612_2272_2461368__85510.1780601146.jpg?c=2",
    "https://instrumentalparts.com/knob-fader-insert/",
    "white insert of the fader caps, at an angle (exploded view no. 20)",
)
P.spare(
    ["fader_cap"],
    "DNK6009",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/372968/114317/knob-fader-stopper-3__29968.1556868648.jpg?c=2",
    "https://instrumentalparts.com/knob-fader-stopper-dnk6009/",
    "small white clip inside the slider cap (exploded view no. 34)",
)
P.spare(
    ["fader_cap"],
    "DCV1024",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371947/116265/DCV1024_New__28454.1647961650.jpg",
    "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-ddj-xdj-controller-spare-parts/pioneer-ddj-rb-spare-parts-ddjrb/",
    "channel fader unit on its own",
)
P.spare(
    ["fader_cap"],
    "DCV1023",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371946/114104/cross-fader-vr3801-1__82813.1556868555.jpg?c=2",
    "https://instrumentalparts.com/cross-fader-vr3801/",
    "crossfader unit VR3801 on its own",
)
P.spare(
    ["jog_rim"],
    "DNH3137",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/372639/115758/DNH3137__73419.1584652918.jpg?c=2",
    "https://instrumentalparts.com/plate-cnd/",
    "sheet metal ring under the jog, inside (exploded view no. 31)",
)
P.spare(
    ["jog_plate"],
    "DEH1042",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/372384/114180/ds-tape-jog-3__72540.1556868592.jpg?c=2",
    "https://instrumentalparts.com/ds-tape-jog/",
    "ring of tape between jog plate and jog dial (exploded view no. 13)",
)
P.spare(
    ["usb_b"],
    "DKN1237",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/372412/114187/usb-b-port-jack-connector-pioneer-ddj-cdj-djm-xdj-8__02917.1556868595.jpg",
    "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-ddj-xdj-controller-spare-parts/pioneer-ddj-rb-spare-parts-ddjrb/",
    "USB-B socket",
)
P.spare(
    ["mic_level_knob"],
    "DCS1111",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371926/115572/DCS1111__50136.1578595318.jpg",
    "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-ddj-xdj-controller-spare-parts/pioneer-ddj-rb-spare-parts-ddjrb/",
    "control of MIC LEVEL",
)
P.spare(
    ["jack_635"],
    "NKX2FNI",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/374135/114732/nut-steel-9__37089.1556868800.jpg?c=2",
    "https://instrumentalparts.com/nut-m12/",
    "hexagon nut M12 of the 6.3 mm sockets, inside (exploded view no. 40)",
)
P.spare(
    "key_sync",
    "DAC3230",
    "https://www.audiolights.gr/eshop/images/pioneer-dac3230-1020s.jpg",
    "https://www.audiolights.gr/eshop/proionta.php?products_id=11731",
    "SYNC keys, the same number in the DDJ-SB3",
)
P.spare(
    "jack_35",
    "XKN3017",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/374400/116663/XKN3017__95031.1673029514.png",
    "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-ddj-xdj-controller-spare-parts/",
    "the jack on its own",
)
# ---- cameras -----------------------------------------------------------------------------------------------------------------------------
if os.path.exists(os.path.join(P.raw, "work/flat.json")):
    P.flat_file("FLAT", "work/flat.json", note="Straight-on top view with the drawn outlines laid over it.")
for k, f in (("TOP", "top"), ("HERO", "hero"), ("ANGLE", "angle"), ("ANGLE2", "angle2")):
    if os.path.exists(os.path.join(P.raw, f"work/cam-{f}.json")):
        P.camera_file(k, f"work/cam-{f}.json")
# ---- the rest ----------------------------------------------------------------------------------------------------------------------------
P.gaps = [
    "Inside: only the exploded view shows it; ribs and posts are not measured.",
    "Left and right end: no drawing of them for this unit; split line and wall come from the end drawing of the DDJ-SB2, whose case outline is the same; the photos of a used unit show both ends closed, with a sunk name.",
    "Bottom: own to-scale drawing; laid on one photo of a used unit it fits with rms 0.77 mm. Print on the bottom: about 1 mm.",
    "Height of the CUE 1/2 keys: measured on the DDJ-SB3, which has the same keys; not in the elevations. SYNC: from the solved camera only.",
    "Middle print of the jog plate: measured on the maker photo; the drawing has it 12 % smaller.",
    "Pieces with the same maker number as in the DDJ-SB2 (knob, BROWSE knob, fader cap, tempo cap, LOAD key, level window, foot) take their fine shape from its guide; the drawings of the DDJ-RB agree within 0.1 mm.",
    "The published size comes from a review; the maker's guide that is open has no page with the specifications.",
    "Depth of the screw heads, of the grips and of the USB plate: taken over from photos of the DDJ-SB2 with solved cameras.",
    "Pictures of the jog dial DNK6638, the pad sheet DEB2043, the keys and the case halves on their own were not found.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller in black: dark jog wheels in a silver ring, red pads, round CUE and PLAY keys with a white ring.",
    start_from="The DDJ-SB2 build: same case outline, bottom pan, knobs, fader caps, level window and foot.",
    new_shapes=[
        "Openings: sockets and MIC at the rear, PHONES at the front, both ends closed.",
        "Round spun CUE and PLAY keys in dished wells.",
        "Rubber sheet with 4 mode keys and 8 pads per deck.",
        "Dark jog rim with 21 finger scoops, a scoop pointing to the front.",
    ],
)
P.play = [
    "FX ON: effect on or off. BEAT: length of the effect. LEVEL/DEPTH: effect amount.",
    "Jog: scratch on the top plate, nudge on the rim.",
    "Mode keys choose what the eight pads do: hot cues, pad effects, slicer, sampler.",
    "LOOP IN and OUT set a loop; hold IN for four beats.",
    "CUE, PLAY/PAUSE, SYNC, SHIFT: transport.",
    "TRIM, HI, MID, LOW, FILTER, channel fader: per channel. Crossfader: between the two sides.",
    "BROWSE turns through the library, press to go on; LOAD puts the track on a deck.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
