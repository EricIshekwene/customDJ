"""DDJ-SB packet. Run:  python tools/packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("pioneer-dj-ddj-sb", raw=os.environ.get("RAW", "/home/user/raw/pioneer-dj-ddj-sb"), kit=KIT)
M, SP = "manual/DDJ-SB_DRI1200_manual.pdf", "service/ddjsb.pdf"

# ---- sources -------------------------------------------------------------------------------------------------------------
P.source("R7", M, page=7, title="Operating instructions DRI1200 p.7: rear view drawing, to scale", tag="drw", tol=0.15)
P.source("E7", M, page=7, title="Operating instructions p.7: left end drawing, to scale", tag="drw", tol=0.15)
P.source("B7", M, page=7, title="Operating instructions p.7: browser drawing, to scale", tag="drw", tol=0.15)
P.source("D8", M, page=8, title="Operating instructions p.8: left deck drawing with its printing, to scale", tag="drw", tol=0.15)
P.source("X9", M, page=9, title="Operating instructions p.9: mixer drawing with its printing, to scale", tag="drw", tol=0.15)
P.source(
    "F9", M, page=9, title="Operating instructions p.9: effect section drawing with its printing, to scale", tag="drw", tol=0.15
)
P.source(
    "W10",
    M,
    page=10,
    title="Operating instructions p.10: whole unit from above, both decks, with every opening and all printing, to scale",
    tag="drw",
    tol=0.15,
)
P.source(
    "SPEC",
    url="https://www.manualsdir.com/manuals/485648/pioneer-ddj-sb.html?page=13",
    title="Operating instructions of the DDJ-SB, page with the specifications: main unit size and weight (read as text)",
)
P.source("SM46", SP, page=1, title="Service manual p.46: exploded view (scan)", kind="drawing")
P.source("SM47", SP, page=2, title="Service manual p.47: parts list with the maker's numbers (scan)")
P.source(
    "RBSV",
    "service/DDJRB.pdf",
    page=2,
    title="Service manual of the sister unit DDJ-RB (RRV4650) p.47: bottom view to scale. Its pan has the same outline, grips, feet and wells: 13 wells fall on a straight photo of the DDJ-SB of 2014 within 0.6 mm (median)",
    tag="drw",
    tol=0.15,
)
SM = "service/DDJ-SB2.pdf"
Q2 = "operating instructions DRI1281 of the sister unit DDJ-SB2"
SU = "https://www.pioneerdj.com/en/support/documents/ddj-sb2/"
for k, t in (
    ("S7r", "p.7: rear view drawing"),
    ("S7l", "p.7: left end drawing"),
    ("S8", "p.8: left deck drawing"),
    ("S8b", "p.8: browser drawing"),
    ("S9", "p.9: mixer drawing"),
    ("S11", "p.11: whole unit from above"),
):
    P.source(
        k,
        url="https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-SB2/DDJ-SB2_DRI1281A_manual.pdf",
        page=int("".join(c for c in k[1:] if c.isdigit())),
        title=f"{Q2} {t}, to scale; used only for pieces with the same maker part number in both parts lists",
        tag="drw",
        tol=0.15,
    )
# pictures of the sister unit DDJ-SB2: used only for pieces with the same maker part number in both parts lists
for k, u, t in (
    (
        "xC_FILTER",
        "https://images.microcms-assets.io/assets/3b9e29ce734e49babfedb3f8d1e728e3/beb8dbb4d4ca4e4b9bb688fe7dd2e1a0/910BF107-5FEF-43A8-AE14-A82B03CEB7A6.jpg",
        "Sister unit DDJ-SB2: Maker close-up: FILTER knob",
    ),
    (
        "xC_TRANS",
        "https://images.microcms-assets.io/assets/3b9e29ce734e49babfedb3f8d1e728e3/71372f69774a4b9eaf1cf871fafda6ff/23B168CB-19FF-4386-8282-1AF890C1D5D9.jpg",
        "Sister unit DDJ-SB2: Maker close-up: PAD TRANS, VINYL and HOT CUE keys",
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
        "xUPLATE",
        "https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0212/user/a7dc8ecee5a522f55b7afd823164dfd4c1dd65ef26fcb5e419af12e3be774701/i-img1200x1200-17979252358862ijsmej37.jpg",
        "Sister unit DDJ-SB2: Used unit of 2016: type plate",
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
    ("TOP", "pioneerdj_ddj-sb_1.png", "Maker photo from above, 2000 px"),
    ("HERO", "pioneerdj_ddj-sb_2.png", "Maker photo, front left at an angle, 2000 px"),
    ("REAR", "pioneerdj_ddj-sb_3.png", "Maker photo, straight rear view, 5252 px"),
    ("HIGH", "pioneerdj_ddj-sb_4.png", "Maker photo, front from a high angle, 5136 px"),
    ("FLAT", "sera_pioneer-ddj-sb-top-down-flat-xl.jpg", "Serato hardware page, straight-on top view, 1800 px"),
    ("ANGLE", "sera_pioneer-ddj-sb-top-down-angle-xl.jpg", "Serato hardware page, three-quarter view, 1800 px"),
    ("FRONT", "sera_pioneer-ddj-sb-front-xl.jpg", "Serato hardware page, front straight on, 1800 px"),
    ("C_JOG", "2E47C9FF-67F8-493D-A796-AF90B86AB3C6.jpg", "Maker close-up: jog wheel from above"),
    ("C_JOG2", "CBE1472B-4A69-425C-AAFE-A3568EA03C38.jpg", "Maker close-up: jog wheel at an angle"),
    ("C_RCA", "300A02B5-03CF-4344-90C1-AABEB6E164E2.jpg", "Maker close-up: MASTER OUT"),
    ("C_USB", "7174B092-3EC1-497F-8BDA-3BD2C95B4320.jpg", "Maker close-up: USB"),
    ("C_PADS", "76C32BEA-F8CA-4ED1-94E4-8BF84F0C719B.jpg", "Maker close-up: mode keys, pads and big keys, lit"),
    ("C_FADE", "FF9B6B1B-17C7-48FA-A0ED-06CC9CBDB36B.jpg", "Maker close-up: FILTER FADE, faders and crossfader"),
    ("COLOURS", "PEE_DDJ-SB_COLOUR_UPDATE_COMP.jpg", "News picture: the blue, the red and the silver DDJ-SB"),
    ("SILVER", "djworx_zoom_ddj_sb_2_l_s.jpg", "Silver DDJ-SB-S, front left"),
    ("UBOT", "9cc130ef-6209-436f-9faa-300a26bbccf2.jpg", "Used unit of 2014: whole underside straight on"),
    ("UFOOT", "2026_08_03_13_16_17.jpg", "Used unit: type plate, foot and wells close up"),
    ("UBOT2", "2026_08_03_13_16_27.jpg", "Used unit: wells, middle foot and type plate"),
    ("UGRIP", "20260820_151804.jpg", "Second used unit: end wall and grip in the slope, upside down"),
    ("UREAR", "20260803_130859.jpg", "Used unit: rear wall with the sockets close up"),
    ("UREAR2", "ba5cb45a-f97e-4d22-8556-7e8464babe45.jpg", "Third used unit: rear wall straight on"),
    ("ULEFT", "20260803_130821.jpg", "Used unit: left end with knob and jacks"),
    ("ENDL", "bcba6c64-64b3-4d31-8a31-47792ad5dbf8.jpg", "Silver DDJ-SB-S: left end with knob and jacks"),
    ("UENDR", "20260803_130759.jpg", "Used unit: right end from above"),
    ("FRONTR", "20260803_130754.jpg", "Used unit: front right"),
    ("UMODE", "2026_09_19_12_05_24.jpg", "Used unit: mode keys and pads close up, unlit"),
    ("ULOCK", "2026_09_19_12_04_08.jpg", "Used unit: KEY LOCK key close up, unlit"),
    ("UFX", "2026_09_19_12_04_05.jpg", "Used unit: FX keys close up, unlit"),
    ("UMIX", "20260803_130832.jpg", "Used unit: mixer, unlit"),
    ("UDECKL", "20260820_151743.jpg", "Second used unit: left half from above, unlit"),
    ("UDECKR", "20260803_130836.jpg", "Used unit: right deck, unlit"),
    ("UPLATE", "2026_08_03_13_15_11.jpg", "Used unit: left jog plate close up"),
):
    P.source(k, f, title=t)
T, R, S, U = (
    P.drawing("work/whole.json", "W10"),
    P.drawing("work/rear.json", "R7"),
    P.drawing("work/side.json", "E7"),
    P.drawing("work/rb-bottom.json", "RBSV"),
)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = drw(482.6, "W10+R7", "outline between the ends; 487 published minus the 4.7 mm of the MIC LEVEL knob", 0.3), drw(
    267.33, "W10+E7", "outline between the front and the rear wall; 271.2 published minus the RCA sockets", 0.2
)
H = drw(39.5, "R7+E7", "top face at 39.49 on the rear view and 39.54 on the end view", 0.1)
FOOT = drw(1.4, "R7+E7", "lower edge of the front and rear wall above the desk (1.43)", 0.1)
FX0, FY0, FW, FD = (
    drw(2.7, "W10", "edge of the printed face", 0.2),
    drw(2.9, "W10", "edge of the printed face", 0.2),
    drw(477.2, "W10", "printed face", 0.3),
    drw(261.5, "W10", "printed face", 0.3),
)
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-SB",
    maker="Pioneer Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2013, "SPEC", "guide (c) 2013"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black DDJ-SB (measured)", "red DDJ-SB-R", "blue DDJ-SB-L", "silver DDJ-SB-S"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(1.0, "W10", "plan corner", 0.3),
    published=dict(
        width_mm=pub(487, "SPEC", "with the MIC LEVEL knob"),
        depth_mm=pub(271.2, "SPEC", "with the RCA sockets"),
        height_mm=pub(58.5, "SPEC", "desk to the pointer of the knobs"),
        weight_kg=pub(2.1, "SPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=drw(58.7, "R7", "pointer top 58.76 with its stroke", 0.1),
        split_line_above_desk_mm=drw(15.2, "E7", "lower edge of the end wall of the top case", 0.15),
        wall_edge_r=drw(1.0, "R7+E7", "rounded edge band all round", 0.2),
        end_slope=dict(
            top_z=drw(18.5, "R7", "the end wall is upright down to here", 0.15),
            bottom_z=FOOT,
            run_mm=drw(30.5, "R7", "from the end to the flat bottom", 0.2),
            angle_deg=drw(28.2, "R7", "straight part", 0.3),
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
        dict(id="deck_left", x=[2.7, 185.86], finish="dark brushed print"),
        dict(id="mixer", x=[185.86, 296.68], finish="dark brushed print, the same as the decks"),
        dict(id="deck_right", x=[296.68, 479.9], finish="dark brushed print"),
    ],
    seams=[dict(x=185.86), dict(x=296.68)],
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
P.check("overall width: body plus MIC LEVEL knob", 482.6 + 4.70, 487, "SPEC", 0.3)
P.check("overall depth: body plus RCA sockets", 267.33 + 4.20, 271.2, "SPEC", 0.3)
P.check("overall height: desk to the pointer of the knobs", 58.7, 58.5, "SPEC", 0.5)

# ---- case pieces -----------------------------------------------------------------------------------------------------------
# the outline points were read on the drawing of the DDJ-SB2; every point of the DDJ-SB drawing lies within 0.15 mm of them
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
OPENINGS = [
    rear_hole(14.15, 70.16, 16.93),
    rear_hole(14.15, 56.16, 16.93),
    rear_hole(7.0, 63.17, 23.88),
    rear_slit(60.5, 65.8, 17.2, 23.8),
    rear_slit(193.08, 205.60, 10.55, 22.23),
    rear_slit(197.14, 201.54, 21.5, 24.85),
    rear_hole(4.4, 199.34, 24.85),
    rear_slit(89.56, 92.68, 15.92, 23.00),
    left_hole(8.01, 175.16, 30.12),
    left_hole(12.82, 198.20, 30.12),
    left_hole(8.01, 220.22, 30.12),
    left_hole(12.82, 238.25, 30.12),
]
P.part(
    "top_case",
    "Top case: rim and four walls",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        rim_w_ends=FACE["x0"],
        rim_w_front_rear=FACE["y0"],
        wall_edge_r=drw(1.0, "R7+E7", "drawn outline", 0.2),
        wall_thickness_low=drw(1.9, "E7", "the front and rear wall seen on edge at the lower end", 0.15),
        wall_thickness_split=drw(2.13, "E7", "the same wall at the split line", 0.15),
        end_wall_lower_edge_above_desk=drw(15.2, "E7", "split line between the top case and the bottom pan", 0.15),
        wall_panel_inset_outer=drw(4.27, "R7", "drawn outline outer edge", 0.15),
        wall_panel_inset_inner=drw(5.6, "R7", "drawn outline inner edge", 0.15),
        wall_panel_step_width=drw(1.33, "R7", "drawn outline", 0.1),
        wall_panel_step_depth=photo(0.30, "xUREAR", "measured on the sister unit; the drawn step is the same within .15", 0.15),
        wall_panel_groove_w=photo(0.7, "REAR", "dark outer half of the step", 0.15),
        pocket_w=FACE["w"],
        pocket_d=FACE["d"],
        pocket_depth=est(2.0, "as deep as the printed plate is modelled thick", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="front outline pulled along the depth; hollow; cut open for the printed plate and, between the front and the rear wall, for the bottom pan; a sunk panel in the front and the rear wall; the openings of the sockets, the lock, the MIC LEVEL knob and the jacks cut through the walls. x and y from the middle of the case, heights from the lower edge of the walls",
        c="drw",
        src="R7+E7",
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
    maker_part="DNK6280",
    detail=[
        'The real part is one moulding: the printed top face, the rim round it and the four walls ("control panel" in the parts list). The printed face is a piece of its own here (top_cover), so that the print can lie on it.',
        "The front and rear wall reach down to 1.4 mm above the desk and carry the whole trapeze outline; the end walls stop at 15.2 mm, below them the sloped ends of the bottom pan show between the two walls.",
        "Front and rear wall carry a flat smooth panel, sunk 0.3 mm, that follows the outline 4.3 to 5.6 mm in from the edge. The step round it is 1.33 mm wide: outside a dark groove 0.7 mm wide, then a slope up to the panel.",
        "Rear wall: two round holes that touch, with a round lug for a screw between them (MASTER OUT), the lock slot, a square window with a round tab on top (USB). Left end: four round holes.",
        "Both ends carry the maker's name in thin sunk outlines: leave that zone smooth.",
    ],
    refs=[
        ("R7", "outline, sunk panel and its step, openings of the rear wall"),
        ("E7", "end wall, split line, thickness of the front and rear wall, holes of the left end"),
        ("SM46", "number 30 on the exploded view"),
        ("HERO", "front wall, left end and rim"),
        ("FRONTR", "front wall and right end"),
        ("ENDL", "left end straight on"),
        ("UREAR", "rear wall of a used unit close up: panel, step and openings"),
        ("ULEFT", "left end of a used unit"),
        ("UENDR", "right end of a used unit"),
        ("FRONT", "front straight on"),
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
        corner_r=drw(2.66, "W10", "corner of the printed face", 0.3),
        mixer_x0=drw(185.86, "W10", "drawn line: middle of the printed line left of the mixer", 0.1),
        mixer_x1=drw(296.68, "W10", "drawn line: middle of the printed line right of the mixer", 0.1),
    ),
    look=dict(type="plate"),
    material="ABS (est), printed",
    colour="#19191b",
    finish="dark satin print with fine hairlines from left to right over the whole face, mixer too",
    maker_part="DNK6280",
    detail=["One moulding with the top case; the printed field starts 2.7 to 2.9 mm in from the edge of the case."],
    refs=[
        ("W10", "outline drawn outline, every opening"),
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
U = P.drawing("work/rb-bottom.json", "RBSV")
low = lambda v, note="", tol=0.15: drw(v, "RBSV", note, tol)
WELLS = [
    (35.02, 132.12),
    (37.05, 29.99),
    (33.06, 250.29),
    (107.15, 258.79),
    (178.21, 250.28),
    (181.26, 132.18),
    (290.38, 25.02),
    (304.34, 132.17),
    (304.34, 250.28),
    (375.45, 258.79),
    (435.56, 30.05),
    (446.57, 250.28),
    (447.54, 132.17),
]
RIBS, GRIP, PY = (7.51, 12.54, 17.56), 13.5, 133.63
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
        floor_above_desk=drw(1.7, "E7", "floor line", 0.1),
        gap_to_the_walls=drw(0.4, "RBSV+E7", "dark gap between the walls and the pan; the end view shows .6", 0.2),
        floor_thickness=est(2.5, "usual wall of a moulded case", 0.5),
        end_slope_deg=drw(28.2, "R7", "follows the walls", 0.3),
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
            "the floor is level; measured on the sister unit DDJ-SB2, whose grips have the same drawn outline and whose photos look the same (UGRIP)",
            1.5,
        ),
        grip_rib_w=low(1.93, "drawn outline"),
        grip_rib_len=low(70.04, "drawn outline"),
        grip_rib_count=low(3, "in each grip", 0),
        grip_rib_pitch=low(5.02, "drawn outline"),
        grip_rib_h=est(0.9, "half round bars", 0.3),
        screw_well_dia=low(8.5, "13 wells"),
        screw_head_depth=photo(20, "UFOOT", "measured on the sister unit; the wells of the DDJ-SB look as black", 4),
        foot_pocket_w=low(11.2, "square pocket of each foot"),
        foot_pocket_depth=est(0.3, "the plate of the foot looks out of it", 0.2),
        print_field_x0=photo(64.0, "UBOT", "smooth field that carries the print", 1.0),
        print_field_x1=photo(274.5, "UBOT", "smooth field", 1.0),
        print_field_y0=photo(17.0, "UBOT", "smooth field", 1.0),
        print_field_y1=photo(118.0, "UBOT", "smooth field", 1.0),
        **{
            f"{n}_{e}": photo(v, "UBOT", t + " camera fitted on 13 screw wells, rms .45", 1.0)
            for n, t, q in (
                ("type_plate_frame", "white frame with dividers at y 54 and 62;", (205.3, 22.5, 268.3, 91.5)),
                ("serial_sticker", "white sticker;", (121.5, 91.3, 172, 112)),
                ("fcc_frame", "white frame;", (73.3, 22.8, 188.8, 39)),
                ("ices_frame", "small white frame;", (149.5, 41.3, 188.8, 47.3)),
            )
            for e, v in zip(("x0", "y0", "x1", "y1"), q)
        },
    ),
    profile=dict(
        kind="solids",
        what="shell with sloped ends; a finger grip with a level floor in each slope and three half round bars in it; 13 screw wells with their posts; five square pockets for the feet. x and y from the middle of the case, heights from the lower edge of the walls",
        c="drw",
        src="RBSV+R7",
        tol=0.2,
        base="lower edge of the front and rear wall, 1.4 mm above the desk",
        solids=[dict(pts=TRAY, d=262.1), dict(pts=INNER, d=257, cut=True)]
        + [dict(cyl=[11, 24], at=[*loc(x, y), 0.5], colour="#131314") for x, y in WELLS]
        + GRIPS
        + [dict(cyl=[8.5, 21.7], at=[*loc(x, y), -1], cut=True) for x, y in WELLS]
        + POCKETS
        + BARS,
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour="#131314",
    finish="fine matt grain; the printed field is smooth",
    maker_part="DNK6282",
    refs=[
        ("RBSV", "bottom view to scale: outline, grips, ribs, wells, pockets of the feet"),
        ("UBOT", "whole bottom straight on"),
        ("UBOT2", "whole bottom of a second unit, 1200 px"),
        ("UFOOT", "foot, wells and grain close up"),
        ("E7", "floor, gap to the walls and the grip in the slope"),
        ("SM46", "number 31 on the exploded view: posts and ribs inside"),
        ("UGRIP", "slope and grip under the left end"),
    ],
    detail=[
        "Both ends slope up at 28 degrees to the lower edge of the end walls.",
        "Each slope has a finger grip 99 mm long. Its floor is level, so it is flush at the outer edge and about 11 mm deep on the inside; the inner wall leans.",
        "Three half round bars 70 mm long run along the floor of each grip.",
        "13 round screw wells 8.5 mm wide with the head far down (they look black). The two wells inside the type plate that the DDJ-SB2 and the DDJ-RB have are not there.",
        "White print on the smooth field at the rear, read with the rear edge up as seen from below: a framed type plate (the maker logo zone and the lines with the maker's name stay blank), below it a small box, beside it a framed block of small print about the radio rules, a small frame, two rows of approval marks and the white sticker. Write neutral small print there or leave the marks out; never copy the serial number.",
    ],
    build=[
        "Shell with the outline of the lower case, 2.5 mm thick, 0.4 mm short of the front and rear wall.",
        "Cut the two finger grips and set the bars in them.",
        "Cut 13 screw wells with posts behind them.",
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
        w=drw(10.66, "R7+E7", "plate", 0.15),
        d=drw(10.66, "R7+E7", "plate", 0.15),
        h=est(1.9, "plate 1.6 mm above the desk plus the part in its pocket", 0.3),
    ),
    dims=dict(
        pad_w=photo(9.0, "UFOOT", "raised square pad on the plate", 0.5),
        dome_dia=photo(5.4, "UFOOT", "shallow round middle", 0.7),
        foot_lower_face_z=drw(0, "R7+E7", "drawn from 1.77 down to -0.15 with the strokes", 0.15),
        pocket_w=low(11.2, "square pocket in the pan"),
    ),
    profile=dict(
        kind="solids",
        what="heights from the desk: round middle, square pad with leaning sides, plate",
        c="drw",
        src="E7+UFOOT",
        tol=0.25,
        base="desk",
        solids=[
            dict(inset=[[0.2, 0.3], [0, 1.0], [0, 1.5]], w=9.0, d=9.0, r=0.5),
            dict(box=[10.66, 10.66, 0.4], at=[0, 0, 1.5], r=0.4),
            dict(rz=[[0, 0], [1.6, 0.05], [2.4, 0.18], [2.7, 0.3], [2.7, 0.8], [0, 0.8]]),
        ],
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0d",
    finish="matt",
    maker_part="AEB1511",
    detail=[
        "A square plate, on it a square pad with leaning sides and a shallow round middle.",
        "It sits in a shallow square pocket of the pan, with a gap of 0.3 mm round it.",
    ],
    refs=[
        ("UFOOT", "foot in its pocket close up"),
        ("UBOT2", "middle foot"),
        ("E7", "three feet along the depth"),
        ("SM46", "number 8 on the exploded view"),
    ],
    build=["Square plate, pad and round middle as given.", "Set it into its pocket."],
    unknown=["true height of the round middle"],
)


# ---- keys ------------------------------------------------------------------------------------------------------------------
# keys with the same maker number as in the DDJ-SB2 take their body from its guide (drawn there with thin lines); the openings are this unit's own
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
            top_bevel=drw(bevel, "E7", "corner of the elevation", 0.1),
            **kw.pop("dims", {}),
        ),
        look=dict(dict(type=type_, style=style), **({"light": light} if light else {}), **kw.pop("look", {})),
        profile=dict(
            kind="rounded box",
            inset=kw.pop("inset", None) or [[0, -2.0], [0, round(float(h) - bevel, 2)], [bevel, round(float(h), 2)]],
            base="top face; the body goes on down through the opening",
            c="drw",
            src="R7+E7+D8",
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
KEYH = drw(1.5, "E7", "FX keys in the end view", 0.15)
PADH = drw(2.0, "E7", "pads and big keys in the end view", 0.1)
K52 = Q(14.02, 6.01, "S8", "body of the key DAC2952", 0.5), Q(13.02, 5.01, "S8", "flat top of the key DAC2952")
WDW = dict(
    window_w=drw(12.42, "F9+S8", "black window on the top", 0.1),
    window_d=drw(4.45, "F9+S8", "black window on the top", 0.1),
    dash_w=T["F899"].w,
    dash_d=T["F899"].h,
)
for id, name, op, src, ref in (
    ("key_fx", "FX key 1, 2, 3", "F897", "F9", "UFX"),
    ("key_dash", "KEY LOCK and VINYL key", "F893", "D8", "ULOCK"),
    ("key_cue_small", "Headphones CUE key", "F909", "X9", "UMIX"),
):
    key(
        id,
        name,
        T[op],
        *K52,
        KEYH,
        "red edge, black top",
        RED,
        [
            (src, "opening, body, window and dash"),
            ("E7", "height"),
            (ref, "key of a used unit, unlit"),
            ("HIGH", "keys lit"),
            ("SM46", "number 19 on the exploded view"),
        ],
        maker_part="DAC2952",
        dims=dict(WDW),
        detail=["Black window on the top, in its middle a clear dash 5 x 1 mm that lights."]
        + (["The same piece as the FX keys."] if id != "key_fx" else []),
        **(dict(same_as="key_fx") if id != "key_fx" else {}),
    )
key(
    "key_load",
    "LOAD and BACK key",
    T["F222"],
    Q(14.06, 6.17, "B7", "body, 14.21 x 6.32 with its stroke", 0.66, 0.15),
    Q(13.05, 5.13, "S8b", "top of the key of the DDJ-SB2, which the drawing shows alike", None, 0.2),
    KEYH,
    "#141415",
    None,
    [("B7", "plan"), ("E7", "height and domed top"), ("HERO", "three keys"), ("UMIX", "keys of a used unit")],
    maker_part="DAC2950",
    style="rubber",
    material="black plastic",
    finish="satin black",
    look=dict(cap_color="#141415"),
    inset=[[0, -2.0], [0, 0.45], [0.08, 0.53], [0.53, 1.06], [1.1, 1.3], [1.7, 1.42], [2.5, 1.5]],
    dims=dict(top_edge_h=drw(1.06, "E7", "front and rear edge of the top", 0.15)),
    detail=[
        "Not lit. The top is domed from front to back: about 1.06 mm high at its front and rear edge, 1.5 mm along the middle."
    ],
)
PADQ = Q(25.05, 22.03, "D8+E7", "body, 25.20 x 22.18 with its stroke; 22.03 deep on the end view", 0.85, 0.1), Q(
    24.05, 21.03, "D8+E7", "flat top inside the bevel", None, 0.2
)
key(
    "key_mode",
    "Pad mode key",
    T["F38"],
    Q(25.05, 6.18, "D8", "body, 25.20 x 6.33 with its stroke", 0.85, 0.1),
    Q(24.05, 5.18, "D8", "flat top inside the bevel", None, 0.2),
    PADH,
    "red edge, black top",
    RED,
    [("D8", "plan"), ("E7", "height"), ("C_PADS", "mode keys lit"), ("UMODE", "mode keys of a used unit, unlit")],
    maker_part="DEB2009",
    material="translucent rubber, black printed top",
    finish="satin print",
    dims=dict(print_w=T["F886"].w, print_d=T["F886"].h),
    detail=["Part of one rubber sheet with the pads and the four big keys below them."],
)
key(
    "pad",
    "Performance pad",
    T["F22"],
    *PADQ,
    PADH,
    "red edge, black top",
    RED,
    [
        ("D8", "plan"),
        ("E7", "height"),
        ("C_PADS", "pads close up, lit"),
        ("UMODE", "pads of a used unit, unlit"),
        ("HERO", "pads at an angle"),
    ],
    kind="pad",
    type_="performance_pad",
    maker_part="DEB2009",
    material="translucent rubber, black printed top",
    finish="satin print",
    dims=dict(print_w=T["F25"].w, print_d=T["F25"].h),
    look=dict(photo_color=RED),
    travel=1.0,
)
for id, name, col, code, hole, pr in (
    ("key_play", "PLAY/PAUSE key", "green", GREEN, "F50", "F52"),
    ("key_cue", "CUE key", "amber", AMBER, "F878", "F881"),
    ("key_sync", "SYNC key", "amber", AMBER, "F53", "F57"),
    ("key_shift", "SHIFT key", "amber", AMBER, "F58", "F62"),
):
    key(
        id,
        name,
        T[hole],
        *PADQ,
        PADH,
        f"{col} edge, black top",
        code,
        [
            ("D8", "plan"),
            ("E7", "height"),
            ("C_PADS", "key close up, lit"),
            ("UDECKR", "key of a used unit, unlit"),
            ("HERO", "lower row of keys"),
        ],
        maker_part="DEB2009",
        material="translucent rubber, black printed top",
        finish="satin print",
        dims=dict(print_w=T[pr].w, print_d=T[pr].h),
        travel=1.0,
    )


def round_key(id, name, dia, hole, top, h, colour, light, refs, dims=None, **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(opening_dia=hole, top_dia=top, top_bevel=drw(0.5, "S8", "from the body to the flat top", 0.1), **(dims or {})),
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
            src="S8+S7l",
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
    "key_fade",
    "FILTER FADE key",
    drw(10.01, "S9", "body of the key DAC2951", 0.1),
    T["F1615"].w,
    T["F1613"].w,
    drw(1.0, "S7r", "the same piece in the DDJ-SB2", 0.15),
    "blue edge, black top",
    BLUE,
    [("X9", "plan with its well"), ("C_FADE", "key close up"), ("HIGH", "key lit blue"), ("SM46", "number 18")],
    dims=dict(
        print_w=T["F1616"].w,
        print_d=T["F1616"].h,
        well_dia=T["F914"].w,
        well_front_y=drw(7.7, "X9", "the well is cut straight at the front, measured from the middle of the key", 0.2),
    ),
    maker_part="DAC2951",
    detail=[
        "ON is left clear in the black print; it lights blue.",
        "Its dished well is a circle 18.4 mm wide that is cut straight at the front.",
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
        skirt_dia=T["F424"].w,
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
        dia=drw(12.32, "B7+S8b", "the flange and the body are drawn the same in both guides", 0.1),
        h=est(
            12.1,
            "height of the same maker's part DAA1273 in the DDJ-SB3 drawing; no elevation of this knob in the guides of the DDJ-SB",
            0.4,
        ),
        ring_dia=T["F813"].w,
    ),
    look=dict(type="encoder", style="encoder_small fluted", cap_color="#101012", ribs=12),
    dims=dict(
        flange_dia=drw(13.62, "S8b", "flange; 13.90 with its stroke in the own drawing", 0.15),
        top_edge_dia=drw(10.64, "S8b", "drawn outline", 0.1),
        top_flat_dia=drw(9.62, "S8b", "drawn outline", 0.1),
        flute_pitch_deg=drw(30, "S8b", "drawn outline", 0.5),
        flute_w=drw(1.82, "S8b", "drawn outline: chord at the lower end", 0.05),
        flute_depth=drw(0.21, "S8b", "drawn outline", 0.05),
        well_outer_dia=T["F813"].w,
        well_floor_dia=T["F810"].w,
        ring_outer_dia=T["F811"].w,
        ring_inner_dia=T["F812"].w,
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
    detail=[
        "12 flutes from the flange to the top edge.",
        "It stands in a glossy dished well 19.0 mm wide; a white ring 0.5 mm wide is printed round the well.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)),
    refs=[("S8b", "plan with flutes, flange, well and ring"), ("xC_XF", "the middle of the mixer"), ("HERO", "knob in its well")],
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
            w=drw(16.02, "W10+R7", "plan and rear view", 0.1),
            d=drw(18.02, "W10+E7", "plan 18.17 with its stroke", 0.15),
            h=drw(
                10.5, "R7+E7", "top above the panel; the sister cap DNK6530 with the same outline measures 10.7 on photos", 0.25
            ),
            color="#121213",
            finish="satin",
            line=False,
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=drw(1.2, "R7+E7", "drawn outline", 0.1),
        top_w=drw(13.47, "R7", "flat top", 0.1),
        ridge_d=drw(7.38, "E7", "drawn outline at 7.5 mm", 0.1),
        lip_h=drw(3.2, "E7", "drawn outline: front and rear lip", 0.1),
        stem_d=drw(4.59, "E7", "drawn outline: the stem between panel and cap", 0.1),
        stem_w=est(1.2, "steel lever of the slider", 0.4),
    ),
    profile=dict(
        kind="two outlines",
        what="seen from the front and from the end",
        wide=up(TCW),
        narrow=up(TCN),
        c="drw",
        src="R7+E7",
        tol=0.12,
        base="top face; the cap starts 1.2 mm above it",
    ),
    material="plastic",
    colour="#121213",
    finish="satin black, no white line",
    maker_part="DNK6283",
    detail=[
        "Same outline as the cap of the DDJ-SB2 in all three drawings. Saddle: a ridge 7.4 mm deep in the middle; both sides sweep down in a hollow curve to lips 3.2 mm high.",
        "All black: the thin line in the drawing (13.4 x 0.8 mm) is only an edge, real units show no white line.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=drw(45.06, "W10", "first to last line of the scale", 0.2)),
    refs=[
        ("E7", "end outline with the hollow sides"),
        ("R7", "outline from the rear"),
        ("W10", "plan"),
        ("HERO", "cap in its slot"),
    ],
    build=["Cut the body that both outlines share.", "Round the edges 0.4 mm.", "No line on it."],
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
    motion=dict(kind="slide", travel_mm=drw(45.06, "W10", "first to last line of the scale", 0.2)),
    refs=[
        ("S7r", "outline from both sides"),
        ("W10", "plan"),
        ("xC_XF", "crossfader close up"),
        ("SM46", "numbers 15, 16 and 28"),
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
    [65.86, 1.45],
    [60.0, 11.9],
    [59.46, 12.85],
    [58.51, 13.45],
    [56.2, 13.45],
    [55.95, 13.05],
    [55.95, 9.0],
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
    [-2.6, 11.7],
    [0, 12.0],
    [2.6, 11.7],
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
    for a in [90 + 360 / 21 * k for k in range(21)]
]
JREF = [
    ("D8", "plan with 21 scoops"),
    ("R7", "side view with the scoops"),
    ("C_JOG2", "rim and scoops close up"),
    ("C_JOG", "jog from above"),
    ("HERO", "rim and scoops at an angle"),
]
P.part(
    "jog_rim",
    "Jog wheel: rim",
    "jog",
    dict(
        dia=drw(131.8, "R7+W10", "foot of the rim: 131.9 on the rear view, 131.4 in plan", 0.3),
        top_dia=T["F64"].w,
        h=drw(13.45, "R7", "top of the rim above the panel", 0.15),
        recess_dia=T["F66"].w,
        hub_dia=T["F67"].w,
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact scalloped metal",
        top_finish="metal",
        top_color="#9a9a9c",
        rim_color="#a9a9ab",
        hub_color="#101012",
        scallops=21,
        scallop_len_mm=13.0,
    ),
    dims=dict(
        opening_dia=T["F4"].w,
        rim_round_inner_dia=T["F63"].w,
        scallop_count=drw(21, "D8", "counted", 0),
        scallop_pitch_deg=drw(17.14, "D8", "360 / 21", 0.05),
        first_scallop_deg=drw(90, "D8", "a scoop points straight to the right, clockwise from the rear edge", 0.3),
        scallop_width_bottom=drw(14.4, "R7+D8", "at the lower edge", 0.2),
        scallop_h=drw(12.0, "R7", "upper end above the panel", 0.15),
        scallop_back_r=drw(60.0, "D8", "back wall from the axis", 0.2),
        ring_outer_dia=T["F66"].w,
        ring_inner_dia=T["F4"].w,
        plate_seat_dia=T["F68"].w,
    ),
    profile=dict(
        kind="solids",
        what="turned body with 21 finger scoops",
        c="drw",
        src="R7+D8",
        tol=0.15,
        base="top face",
        solids=[dict(rz=JO)] + scoops,
    ),
    material="plastic, painted",
    colour="#a9a9ab",
    finish="silver paint with a fine satin grain",
    maker_part="DNK6277",
    detail=[
        "The side leans in 29 degrees, from 131.8 mm at the foot to 118.9 mm near the top, then a rounded edge.",
        "21 scoops, wide at the bottom, narrow at the top; each has an upright back wall and a half-moon ceiling. Their form was read on the drawing of the DDJ-SB2 and agrees with the outline of the scoops in the rear view.",
        "It stands in a black dished ring: 143.8 mm outside, 134.4 mm inside.",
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
    dict(dia=T["F68"].w, h=est(0.5, "thin metal sheet on tape", 0.2)),
    look=dict(type="jog_plate"),
    dims=dict(
        print_outer_dia=T["F67"].w,
        ring_outer=T["F184"].w,
        ring_inner=T["F212"].w,
        bar_r0=drw(15.0, "D8", "36 bars", 0.1),
        bar_r1=drw(20.0, "D8", "36 bars", 0.1),
        bar_deg=drw(6.2, "D8", "width of a bar", 0.3),
        bar_count=drw(36, "D8", "counted, the first at the top", 0),
        block_r0=drw(20.4, "D8", "72 blocks", 0.1),
        block_r1=drw(22.3, "D8", "72 blocks", 0.1),
        block_count=drw(72, "D8", "counted, two at every bar", 0),
        arc_r0=drw(9.4, "D8", "12 arcs", 0.1),
        arc_r1=drw(10.9, "D8", "12 arcs", 0.1),
        arc_count=drw(12, "D8", "counted, the first in the middle at 15 degrees", 0),
    ),
    material="metal sheet",
    colour="#8f8f91",
    finish="spun, bright fan shaped highlights; black printed disc with bare metal marks in the middle",
    maker_part="DAH2981",
    refs=[
        ("D8", "plan and centre print"),
        ("C_JOG", "plate and print close up"),
        ("UPLATE", "plate of a used unit close up"),
        ("TOP", "both plates from above"),
        ("SM46", "number 9"),
    ],
    build=[
        "Flat disc with a radial anisotropic finish.",
        "Black disc 54.5 mm in the middle; blocks, bars, ring and arcs stay bare metal.",
    ],
    unknown=["true thickness"],
)

# ---- sockets and rear pieces ------------------------------------------------------------------------------------------------------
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
        dict(dia=drw(10.01, "S7r", "collar", 0.15), protrude=drw(4.2, "S7l", "drawn outline past the rear wall", 0.1)),
        look=dict(type="socket", style=f"rca_{colour}"),
        dims=dict(
            flange_dia=drw(10.01, "S7r", "collar", 0.15),
            barrel_dia=drw(8.31, "S7r", "barrel", 0.15),
            insert_dia=drw(6.71, "S7r", "insert", 0.15),
            hole_dia=drw(3.4, "S7r", "hole for the pin", 0.15),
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
        w=drw(9.06, "S7r", "mouth; 9.4 to 10.2 with its strokes in the own drawing", 0.3),
        hgt=drw(8.39, "S7r", "mouth", 0.3),
        recess=photo(
            2.1,
            "UREAR",
            "the plate lies as deep as the wall is thick: width of the dark reveal at the left and lower edge of the window",
            0.4,
        ),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        window_w=drw(12.52, "R7", "window", 0.15),
        window_z0=drw(10.55, "R7", "lower edge of the window", 0.15),
        window_z1=drw(22.23, "R7", "straight part of the window", 0.1),
        tab_w=drw(4.4, "R7", "round tab of the window above the socket", 0.2),
        tab_top_z=drw(27.05, "R7", "top of the round tab", 0.15),
        mouth_corner_w=photo(1.98, "REAR+C_USB", "both upper corners of the mouth are cut off", 0.2),
        mouth_corner_h=photo(2.1, "REAR+C_USB", "the same", 0.2),
        shell_wall=photo(0.45, "C_USB", "bright double line round the mouth", 0.15),
        tongue_w=drw(5.6, "S7r", "tongue", 0.3),
        tongue_h=drw(3.19, "S7r", "tongue", 0.3),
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
        "The wall has a square window 12.5 x 11.7 mm with a round tab on top; behind it lies a bright metal plate that carries the screw in the tab.",
        "On two used DDJ-SB2 the socket sits up to 0.7 mm higher in its window than drawn.",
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
    dict(w=R["F625"].w, hgt=R["F625"].h, recess=est(4, "usual depth of the standard slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=R["F625"].r),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[
        ("S7r", "slot"),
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
    dict(dia=S["F444"].w, protrude=drw(4.7, "S7r", "drawn outline past the left wall", 0.1)),
    look=dict(type="knob", style="smooth", body_color="#0c0c0d"),
    dims=dict(
        cap_dia=S["F445"].w,
        wall_hole_dia=S["F440"].w,
        edge_bevel=drw(0.5, "S7r", "drawn outline", 0.1),
        teeth=photo(44, "ENDL", "fine teeth counted on a quarter of the edge", 6),
        teeth_h=photo(0.2, "ENDL", "fine teeth", 0.1),
        notch_w=photo(0.7, "ENDL", "pointer: a dark notch in the end face", 0.15),
        notch_len=photo(1.85, "ENDL", "from the edge inwards", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="short cylinder with fine teeth, bevelled end and a notch as its pointer",
        c="drw",
        src="S7l+S7r+ENDL",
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
        ("S7l", "three circles"),
        ("ENDL", "knob between its marks: teeth and notch"),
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
    dict(dia=S["F439"].w, protrude=drw(0.5, "S7r", "past the left wall", 0.1)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        wall_hole_dia=S["F439"].w,
        body_dia=drw(11.78, "S7l", "body", 0.15),
        body_across_flats=drw(10.59, "S7l", "across its two flats", 0.15),
        ring_outer_dia=photo(8.72, "ENDL", "gold ring", 0.15),
        ring_inner_dia=photo(6.87, "ENDL", "gold ring; drawn outline of the drawing: 6.42 and 7.02", 0.3),
        hole_dia=drw(6.42, "S7l", "hole for the plug", 0.15),
    ),
    profile=dict(
        kind="solids",
        what="black body with a flat at the top and the bottom, gold ring with a leaning face, dark hole",
        c="drw",
        src="S7l+ENDL",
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
        ("S7l", "hole, body with two flats, ring, hole for the plug"),
        ("ENDL", "both jacks straight on"),
        ("ULEFT", "both jacks on a used unit: gold rings"),
        ("SM46", "number 34: the nut M12 (NKX2FNI) sits inside on the bracket"),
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
    dict(dia=S["F437"].w, protrude=drw(0.2, "S7r", "bush past the left wall", 0.1)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(
        wall_hole_dia=S["F437"].w,
        bush_dia=drw(6.99, "S7l", "bush", 0.15),
        bush_top_dia=drw(5.99, "S7l", "end of the bush", 0.15),
        hole_dia=drw(3.6, "S7l", "hole", 0.15),
    ),
    profile=dict(
        kind="solids",
        what="black bush with a small bevel in its hole",
        c="drw",
        src="S7l+S7r",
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
        ("S7l", "four circles"),
        ("ENDL", "jack between the two big ones"),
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
            5.1, "C_USB+xUPLATE15", "4.95 on the straight close-up of the rear, 5.1 to 5.6 in the wells of the type plate", 0.4
        ),
        h=est(2.0, "usual pan head", 0.4),
    ),
    look=dict(type="screw"),
    dims=dict(
        cross_w=photo(3.4, "REAR+xUPLATE15", "3.0 on the rear, 3.8 in the wells of the type plate", 0.5),
        cross_arm=photo(0.9, "REAR", "width of an arm", 0.2),
        thread_dia=drw(3.0, "SM47", "BPZ30P100: 3 mm", 0.1),
        thread_len=drw(10.0, "SM47", "BPZ30P100: 10 mm", 0.3),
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
    maker_part="BPZ30P100FTB",
    refs=[
        ("SM46", "number 39 on the exploded view"),
        ("SM47", "number 39 of the parts list"),
        ("xSCREWSHOP", "the screw on its own"),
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
    P.place(
        "foot",
        f"foot_{n}",
        low(x, "seen at the same place on the photo UBOT within 1 mm"),
        low(y, "the end view of the DDJ-SB agrees within .1 at the rear and front, 1.6 off at the middle foot"),
        0,
        parent="pan",
    )
for i, (x, y) in enumerate(WELLS):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        low(x, "proved on a straight photo of the DDJ-SB", 0.6),
        low(y, "proved on a straight photo of the DDJ-SB", 0.6),
        photo(21.7 + 2.0, "xUFOOT", "head 20 mm deep in its well, measured on the sister unit", 4),
        face="bottom",
        parent="pan",
    )

# ---- placement: decks -------------------------------------------------------------------------------------------------------------
DECK = dict(
    deck_left=dict(
        n=1,
        fx="FX1",
        fxk=(897, 901, 905),
        lev=368,
        jog=(65, 68),
        slot=18,
        cap=19,
        lock=893,
        vinyl=220,
        modes=(38, 41, 44, 47),
        pads=(22, 26, 30, 34),
        low=(50, 878, 53, 58),
    ),
    deck_right=dict(
        n=2,
        fx="FX2",
        fxk=(1172, 1177, 1182),
        lev=1110,
        jog=(956, 959),
        slot=1519,
        cap=1520,
        lock=1536,
        vinyl=1531,
        modes=(1560, 1563, 1566, 1569),
        pads=(1544, 1548, 1552, 1556),
        low=(1572, 1586, 1576, 1581),
    ),
)
for s, d in DECK.items():
    m = lambda x: dict(manual_ref=f"deck {x}")
    for i, f in enumerate(d["fxk"]):
        P.put(
            "key_fx",
            f"{s}.fx{i + 1}",
            T[f"F{f}"],
            s,
            f'{d["fx"]} effect {i + 1}',
            label=str(i + 1),
            sublabel="SELECT",
            manual_ref=f"effect {i + 1}",
        )
    P.put(
        "knob", f"{s}.fx_level", T[f'F{d["lev"]}'], s, f'{d["fx"]} level', label="LEVEL", sublabel="BEATS", manual_ref="effect 4"
    )
    q = T[f'F{d["slot"]}']
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        T[f'F{d["cap"]}'],
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=q.x, y0=q.y0, y1=q.y1, w=q.w),
        scale=dict(
            x0=round(float(q.x) - 10.72, 2),
            x1=round(float(q.x) + 10.71, 2),
            y0=35.54,
            y1=80.6,
            ticks=11,
            major_every=5,
            line_mm=0.28,
            major_line_mm=1.0,
        ),
        **m("1"),
    )
    j, jp = (T[f"F{f}"] for f in d["jog"])
    P.put("jog_rim", f"{s}.jog", (j.x, j.y), s, "Jog wheel", **m("2"))
    P.place("jog_plate", f"{s}.jog_plate", jp.x, jp.y, float(H) + 13.05, parent=f"{s}.jog")
    P.put("key_dash", f"{s}.key_lock", T[f'F{d["lock"]}'], s, "Key lock", label="KEY LOCK", sublabel="TEMPO RANGE", **m("3"))
    P.put("key_dash", f"{s}.vinyl", T[f'F{d["vinyl"]}'], s, "Vinyl mode", label="VINYL", sublabel="SLIP", **m("4"))
    for f, (i, a, b) in zip(
        d["modes"],
        (
            ("hot_cue", "HOT CUE", "HOTCUE 5-8"),
            ("auto_loop", "AUTO LOOP", "ROLL"),
            ("manual_loop", "MANUAL LOOP", "HOTLOOP"),
            ("sampler", "SAMPLER", "BANK"),
        ),
    ):
        P.put("key_mode", f"{s}.mode_{i}", T[f"F{f}"], s, f"{a.title()} mode", cap_text=a, sublabel=b, **m("5"))
    for i, f in enumerate(d["pads"]):
        P.put("pad", f"{s}.pad{i + 1}", T[f"F{f}"], s, f"Pad {i + 1}", label=("IN", "OUT", "EXIT", "1/2X")[i], **m("6"))
    for f, (i, a, b) in zip(
        d["low"], (("play", "PLAY/PAUSE", None), ("cue", "CUE", None), ("sync", "SYNC", "OFF"), ("shift", "SHIFT", None))
    ):
        P.put(
            f"key_{i}", f"{s}.{i}", T[f"F{f}"], s, a.title(), **dict(m("7"), **({"sublabel": b} if b else {}))
        )  # the words on the key stand in the printing below
# ---- placement: mixer -----------------------------------------------------------------------------------------------------------------
EQ = {1: (424, 295, 228, 546), 2: (1332, 1264, 1196, 1456)}
for c, load, slot, line_, cue in ((1, 222, 701, 712, 909), (2, 226, 1475, 1486, 1491)):
    P.put("key_load", f"mixer.load_{c}", T[f"F{load}"], "mixer", f"Load, deck {c}", label="LOAD", manual_ref="browser")
    for f, i in zip(EQ[c], ("hi", "mid", "low", "filter")):
        P.put("knob", f"mixer.{i}_{c}", T[f"F{f}"], "mixer", f"{i.upper()}, channel {c}", label=i.upper(), manual_ref="mixer")
    P.put(
        "key_cue_small", f"mixer.cue_{c}", T[f"F{cue}"], "mixer", f"Headphones cue, channel {c}", label="CUE", manual_ref="mixer"
    )
    q, l = T[f"F{slot}"], T[f"F{line_}"]
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (l.x, l.y),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=q.x, y0=q.y0, y1=q.y1, w=q.w),
        scale=dict(
            x0=round(float(q.x) - 12.82, 2),
            x1=round(float(q.x) + 12.94, 2),
            y0=164.12,
            y1=209.18,
            ticks=11,
            major_every=10,
            line_mm=0.31,
            major_line_mm=0.6,
        ),
        manual_ref="mixer",
    )
P.put("key_load", "mixer.back", T["F224"], "mixer", "Back", label="BACK", sublabel="PANEL", manual_ref="browser")
P.put("browse_knob", "mixer.browse", T["F816"], "mixer", "Browse, press to go on", label="BROWSE", manual_ref="browser")
for f, i, n in (
    (717, "master_level", "Master level"),
    (547, "phones_mix", "Headphones mix"),
    (615, "phones_level", "Headphones level"),
):
    P.put("knob", f"mixer.{i}", T[f"F{f}"], "mixer", n, label=n.upper(), manual_ref="mixer")
P.put("key_fade", "mixer.filter_fade", T["F1613"], "mixer", "Filter fade", cap_text="ON", label="FILTER FADE", manual_ref="mixer")
P.put(
    "fader_cap",
    "mixer.crossfader",
    (T["F937"].x, T["F937"].y),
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
    slot=dict(y=T["F924"].y, x0=T["F924"].x0, x1=T["F924"].x1, w=T["F924"].h),
    scale=dict(x0=219.72, x1=262.88, y0=233.8, y1=259.9, ticks=5, major_every=4, line_mm=0.29, major_line_mm=0.74),
    manual_ref="mixer",
)
# ---- placement: rear and left end ----------------------------------------------------------------------------------------------------------
P.put(
    "rca_white",
    "rear.master_l",
    (drw(56.16, "R7", "middle of the hole", 0.15), RCAZ),
    "rear",
    "Master out, left",
    face="rear",
    label="L",
    style="rca_white",
    manual_ref="rear",
)
P.put(
    "rca_red",
    "rear.master_r",
    (R["F638"].x, RCAZ),
    "rear",
    "Master out, right",
    face="rear",
    label="R",
    style="rca_red",
    manual_ref="rear",
)
P.put("kensington", "rear.lock", R["F625"], "rear", "Kensington security slot", face="rear", manual_ref="rear")
P.put("usb_b", "rear.usb", R["F627"], "rear", "USB", face="rear", label="USB", manual_ref="rear")
P.put("mic_level_knob", "left.mic_level", S["F444"], "left", "Microphone level", face="left", manual_ref="side")
P.put("jack_635", "left.mic", S["F439"], "left", "Microphone in", face="left", manual_ref="side")
P.put("jack_35", "left.phones_35", S["F437"], "left", "Headphones, 3.5 mm", face="left", manual_ref="side")
P.put("jack_635", "left.phones_635", S["F438"], "left", "Headphones, 6.35 mm", face="left", manual_ref="side")
P.place(
    "case_screw",
    "rear.usb_screw",
    drw(199.34, "R7", "middle of the round tab", 0.3),
    photo(2.1, "xUREAR", "it lies on the plate behind the wall, measured on the sister unit", 0.4),
    photo(23.6, "REAR", "straight rear view", 0.3),
    face="rear",
    parent="case",
)
P.place(
    "case_screw",
    "rear.rca_screw",
    drw(63.17, "R7", "middle between the two sockets", 0.15),
    photo(3.5, "xUREAR", "measured on the sister unit", 0.6),
    photo(23.9, "REAR", "straight rear view", 0.3),
    face="rear",
    parent="case",
)

# ---- printing --------------------------------------------------------------------------------------------------------------------------
WHITE, INK, DRED, RLINE = "#e2e2e2", "#141415", "#c8323e", "#c0303c"
OUTER, FXR, SCALE, PADR, CH = (
    438.5,
    268.33,
    407.16,
    268.22,
    69.0,
)  # what the right deck adds to the left one: outer column, effects and jog, "- 0 +" of the TEMPO scale, pads; channel 2 to channel 1
L3 = lambda q, dx: [round(q[0] + dx, 2), q[1], round(q[2] + dx, 2), q[3]]


def bx(cx, cy, w, h):
    return round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)


def say(t, cx, cy, w, h, dx=0.0, s="W10", **k):
    P.print("printed_text", L3(bx(cx, cy, w, h), dx), s, text=t, size_mm=k.pop("size_mm", h), color=k.pop("color", WHITE), **k)


def field(t, cx, cy, w, h, tw, th, dx=0.0, s="W10", color=WHITE, **k):
    P.print(
        "printed_box",
        L3(bx(cx, cy, w, h), dx),
        s,
        text=t,
        text_rect=L3(bx(cx, cy, tw, th), dx),
        size_mm=th,
        text_color=INK,
        color=color,
        corner_r=k.pop("corner_r", 0.3),
        **k,
    )


def line(pts, w, dx=0.0, s="W10", color=WHITE, **k):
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


def window(q):
    x, y = float(q.x), float(q.y)
    P.print(
        "printed_fill", bx(x, y, 12.42, 4.45), "W10", level=1.5, corner_r=0.2, color="#0b0b0c", note="black window on the key"
    )
    P.print(
        "printed_line",
        bx(x, y, 5.0, 1.0),
        "W10",
        points=[[round(x - 2.0, 2), round(y, 2)], [round(x + 2.0, 2), round(y, 2)]],
        line_mm=1.0,
        level=1.5,
        color="#ff4a55",
        lit=True,
        note="clear dash in the window, round ends",
    )


for s, d in DECK.items():
    r = s == "deck_right"
    dx, do, ds, dp = (FXR, OUTER, SCALE, PADR) if r else (0.0, 0.0, 0.0, 0.0)
    jx, jy = (float(v) for v in (T[f'F{d["jog"][0]}'].x, T[f'F{d["jog"][0]}'].y))
    # effects
    say(d["fx"], 107.2, 16.93, 8.6 + 0.9 * r, 3.95, dx)
    P.print(
        "printed_frame",
        L3((46.55, 16.83, 167.70, 33.06), dx),
        "F9+W10",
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
    for t, x, w in (("1", 62.0, 1.05), ("2", 92.2, 1.7), ("3", 122.4, 1.75)):
        say(t, x, 26.55, w, 2.5, dx)
    for x in (62.08, 92.10, 122.15):
        field("SELECT", x, 39.53, 15.02, 3.0, 10.46, 2.13, dx, note=SH)
    say("LEVEL", 146.3, 20.15, 10.27, 2.48, dx)
    field("BEATS", 159.10, 20.22, 11.55, 3.0, 8.7, 2.13, dx, note=SH)
    for i, (a0, a1, w0, w1, mid) in enumerate(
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
            (152.19 + dx, 33.03),
            mid,
            a0,
            a1,
            w0,
            w1,
            "F9",
            RLINE,
            note=f"red level scale round the LEVEL knob, piece {i + 1} of 6; each piece is wider than the one before"
            + ("; a cross line .4 mm wide closes the thin end, out to r 10.5" if not i else ""),
        )
    # tempo scale, jog words
    say("TEMPO", 22.07, 24.98, 12.12, 2.62, do)
    say("−", 37.7, 35.53, 2.5, 0.5, ds)
    say("0", 37.6, 58.01, 1.7, 2.5, ds)
    say("+", 37.7, 80.59, 2.5, 2.5, ds)
    P.print(
        "printed_arc",
        L3((47.23, 49.62, 76.71, 74.02), dx),
        "D8",
        centre=[round(jx, 2), jy],
        r_inner=73.21,
        r_outer=76.63,
        arcs=[dict(a0=-47.9, a1=-31.4, w0=3.42, w1=3.42)],
        color=WHITE,
        note="white field along the jog, second use of the jog with SHIFT; a thin arrow leaves each end",
    )
    P.print(
        "printed_arc_text",
        L3((47.23, 49.62, 76.71, 74.02), dx),
        "D8",
        text="− SEARCH +",
        centre=[round(jx, 2), jy],
        r_mm=73.85,
        from_deg=-46.9,
        to_deg=-32.3,
        size_mm=2.13,
        color=INK,
        note="dark letters on the white field, their feet toward the jog",
    )
    for a0, a1, tip, barb in ((-52.9, -47.9, -54.8, -52.0), (-31.4, -26.6, -24.6, -27.4)):
        arc(
            (jx, jy),
            73.42,
            a0,
            a1,
            0.43,
            0.43,
            "D8",
            WHITE,
            head=dict(tip=[73.2, tip], barb=[74.43, barb], shape="half an arrow head: only the side away from the jog"),
            note="arrow at the end of the SEARCH field; head = [radius, degrees]",
        )
    say("−", 59.4, 176.0, 1.94, 0.39, dx)
    say("REV", 59.18, 179.41, 6.7, 2.49, dx)
    say("+", 155.1, 175.85, 1.99, 1.99, dx)
    say("FWD", 155.34, 179.25, 7.46, 2.49, dx)
    for a0, a1, tip, barb in ((-146.4, -135.4, -150.5, -146.9), (135.4, 146.4, 150.5, 146.9)):
        arc(
            (jx, jy),
            73.4,
            a0,
            a1,
            0.41,
            0.41,
            "D8",
            WHITE,
            head=dict(tip=[73.2, tip], barb=[74.7, barb], shape="half an arrow head: only the side away from the jog"),
            note="thin arrow that follows the jog; head = [radius, degrees]",
        )
    # outer column
    say("KEY", 22.3, 94.42, 6.66, 2.48, do)
    say("LOCK", 22.3, 97.95, 9.28, 2.61, do)
    P.print(
        "printed_box",
        L3(bx(22.02, 111.99, 15.02, 5.51), do),
        "W10",
        color=WHITE,
        corner_r=0.3,
        note="field with two lines of letters; " + SH,
    )
    say("TEMPO", 22.12, 110.76, 9.73, 2.13, do, color=INK)
    say("RANGE", 22.12, 113.22, 9.49, 2.13, do, color=INK)
    say("VINYL", 22.32, 146.95, 9.83, 2.49, do)
    field("SLIP", 21.96, 159.72, 15.02, 3.0, 5.9, 2.15, do, color=DRED, note=SH)
    # red lines that tie mode keys and pads together
    for pts in (
        [
            (45.9, 195.8),
            (43.6, 195.8),
            (43.05, 195.95),
            (42.78, 196.4),
            (42.78, 215.7),
            (43.05, 216.1),
            (43.6, 216.3),
            (45.9, 216.3),
        ],
        [
            (168.4, 195.8),
            (170.7, 195.8),
            (171.25, 195.95),
            (171.53, 196.4),
            (171.53, 215.7),
            (171.25, 216.1),
            (170.7, 216.3),
            (168.4, 216.3),
        ],
    ):
        line(pts, 0.40, dp, "D8+W10", RLINE, note="red bracket that ties the mode keys and the pads together")
    for y in (195.8, 216.3):
        for a, b in ((72.3, 77.95), (104.3, 110.0), (136.35, 142.0)):
            line([(a, y), (b, y)], 0.40, dp, "D8+W10", RLINE, note="the same red line between two keys")
    for t, x, w in (("IN", 48.40, 2.4), ("OUT", 81.60, 5.7), ("EXIT", 113.47, 5.9), ("1/2X", 145.87, 6.2)):
        say(t, x, 202.05, w, 2.05, dp)
    for t, x, w, tw in (
        ("HOTCUE 5-8", 62.15, 19.02, 16.0),
        ("ROLL", 97.51, 12.01, 7.08),
        ("HOTLOOP", 127.17, 17.02, 14.0),
        ("BANK", 161.68, 12.01, 7.6),
    ):
        field(t, x, 202.01, w, 3.0, tw, 2.13, dp, color=DRED, note=SH)
    # on the keys: level = height of the key
    for t, x, w in (
        ("HOT CUE", 59.1, 15.31),
        ("AUTO LOOP", 91.2, 20.39),
        ("MANUAL LOOP", 123.2, 21.07),
        ("SAMPLER", 155.2, 16.75),
    ):
        P.print(
            "printed_fill",
            L3(bx(round(59.13 + 32.01 * round((x - 59.1) / 32), 2), 195.78, 23.23, 4.2), dp),
            "D8",
            level=2.0,
            color="#0d0d0e",
            note="black print on the key",
        )
        say(t, x, 195.74, w, 2.69, dp, level=2.0, color="#ff4a55", lit=True)
    for i in range(4):
        P.print(
            "printed_fill",
            L3(bx(round(59.12 + 32.01 * i, 2), 216.32, 23.18, 20.41), dp),
            "D8",
            level=2.0,
            color="#0d0d0e",
            corner_r=0.3,
            note="black print on the pad",
        )
    for i in (2, 3):
        P.print(
            "printed_fill",
            L3(bx(round(59.12 + 32.01 * i, 2), 244.33, 23.11, 20.16), dp),
            "D8",
            level=2.0,
            color="#0d0d0e",
            corner_r=0.3,
            note="black print on the key",
        )
    for a, code in (
        (0.0, GREEN),
        (32.02, AMBER),
    ):  # PLAY and CUE: the black print leaves a clear tab at the upper left that is cut off at 45 degrees
        P.print(
            "printed_fill",
            L3((47.6 + a, 234.27, 70.64 + a, 254.42), dp),
            "D8",
            level=2.0,
            color="#0d0d0e",
            corner_r=0.25,
            note="black print on the key",
        )
        tab = [
            [round((x - 47.26) * 0.975 + 47.6 + a + dp, 2), round((y - 233.99) * 0.977 + 234.27, 2)]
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
        ]
        P.print(
            "printed_icon",
            [tab[0][0], tab[0][1], tab[1][0], tab[-1][1]],
            "D8",
            icon="tab",
            outline=tab,
            level=2.0,
            color=code,
            lit=True,
            note="clear tab in the black print, filled: the light of the key shows here",
        )
    say("▶/❚❚", 53.3, 236.8, 9.3, 2.84, dp, level=2.05, color=INK, note="dark, on the clear tab")
    say("CUE", 84.54, 236.66, 8.06, 3.0, dp, level=2.05, color=INK, note="dark, on the clear tab")
    field(
        "|◄",
        83.92,
        242.25,
        5.99,
        2.99,
        2.9,
        1.96,
        dp,
        color=AMBER,
        level=2.05,
        lit=True,
        note="clear field in the black print: back to the start, with SHIFT",
    )
    say("SYNC", 117.54, 236.64, 9.29, 2.64, dp, level=2.05, color=AMBER, lit=True)
    field(
        "OFF",
        116.54,
        242.25,
        6.83,
        3.01,
        5.05,
        2.0,
        dp,
        color=AMBER,
        level=2.05,
        lit=True,
        note="clear field in the black print: " + SH,
    )
    field(
        "SHIFT",
        150.06,
        236.73,
        9.61,
        3.01,
        7.87,
        2.09,
        dp,
        color=AMBER,
        level=2.05,
        lit=True,
        note="clear field in the black print",
    )
    # window and dash of the FX, KEY LOCK and VINYL keys
    for f in (*d["fxk"], d["lock"], d["vinyl"], 909 if not r else 1491):
        window(T[f"F{f}"])
    P.print(
        "recess",
        [round(jx - 71.89, 2), round(jy - 71.89, 2), round(jx + 71.89, 2), round(jy + 71.89, 2)],
        "D8",
        corner_r=71.89,
        note="black glossy ring round the jog, dished down to the 134.4 mm opening; its depth is not known",
    )
    # centre of the jog plate
    top = float(H) + 13.55
    P.print(
        "printed_fill",
        [round(jx - 27.23, 2), round(jy - 27.23, 2), round(jx + 27.23, 2), round(jy + 27.23, 2)],
        "D8+C_JOG",
        level=round(top - float(H), 2),
        corner_r=27.23,
        color="#101012",
        note="black printed disc in the middle of the plate; the marks on it are left bare metal",
    )
    top += 0.05
    sect = lambda a, w, r0, r1: [
        [round(jx + q * math.sin(math.radians(v)), 3), round(jy - q * math.cos(math.radians(v)), 3)]
        for q, vs in ((r1, (0, 0.25, 0.5, 0.75, 1)), (r0, (1, 0.75, 0.5, 0.25, 0)))
        for v in (a - w / 2 + w * u for u in vs)
    ]
    for r0, r1, w, at, what in (
        (15.0, 20.0, 6.2, [10 * i for i in range(36)], "36 bars, one every 10 degrees"),
        (20.4, 22.3, 2.6, [10 * i + e for i in range(36) for e in (-1.8, 1.8)], "72 blocks, two over every bar"),
        (9.4, 10.9, 26.8, [15 + 30 * i for i in range(12)], "12 arcs, the first in the middle at 15 degrees"),
    ):
        P.print(
            "printed_icon",
            [round(jx - r1, 2), round(jy - r1, 2), round(jx + r1, 2), round(jy + r1, 2)],
            "D8",
            icon="marks on the plate",
            outlines=[sect(a, w, r0, r1) for a in at],
            level=round(top - float(H), 2),
            color="#c9c9cb",
            note=f"bare metal in the black disc: {what}; r {r0} to {r1} mm, each {w} degrees wide",
        )
    arc(
        (jx, jy),
        13.21,
        0,
        360,
        1.41,
        1.41,
        "D8",
        "#c9c9cb",
        level=round(top - float(H), 2),
        note="bare metal ring in the black disc",
    )
# left edge of the panel: words for the pieces in the left end
say("MIC", 17.6, 173.5, 6.18, 2.61)
say("LEVEL", 20.0, 177.0, 10.32, 2.48)
line([(4.40, 175.2), (7.91, 175.2)], 0.40, note="points to the MIC LEVEL knob in the left end")
P.print(
    "printed_icon",
    [9.25, 172.33, 12.10, 178.28],
    "D8",
    icon="wedge",
    outline=[[9.25, 178.28], [12.10, 178.28], [12.10, 172.33]],
    color=WHITE,
    note="filled triangle, low at the left, high at the right",
)
say("MIC", 17.62, 198.29, 6.18, 2.61)
line([(4.40, 198.35), (11.23, 198.35)], 0.38, note="points to the MIC jack in the left end")
P.print(
    "printed_icon",
    [14.83, 226.58, 19.02, 231.61],
    "D8",
    icon="headphones",
    outlines=[[[round(x, 2), round(y, 2)] for x, y in T[f].pts] for f in ("F799", "F798", "F800")],
    color=WHITE,
)
line(
    [(4.40, 220.36), (10.85, 220.36), (10.85, 238.36), (4.40, 238.36)],
    0.40,
    note="bracket for both headphone jacks in the left end",
)
P.brand([449.3, 202.9, 472.5, 208.6], "TOP+FLAT", "software partner logo, right deck")
P.brand([448.2, 248.5, 472.8, 252.9], "TOP+FLAT", "model name, right deck")
say("PERFORMANCE", 460.45, 238.2, 22.1, 2.2, 0.0, "TOP")
say("DJ CONTROLLER", 460.45, 241.7, 23.9, 2.2, 0.0, "TOP")
# mixer
P.brand([224.0, 184.5, 258.0, 188.6], "W10+FLAT", "maker logo")
for x in (185.86, 296.68):
    line([(x, 7.75), (x, 259.55)], 0.29, note="line between a deck and the mixer")
say("BROWSE", 241.54, 6.07, 14.86, 2.62, 0.0, "B7")
line([(219.67, 6.11), (232.27, 6.11)], 0.48, 0.0, "B7", note="line beside BROWSE")
line([(250.73, 6.11), (262.92, 6.11)], 0.48, 0.0, "B7", note="line beside BROWSE")
for x in (227.55, 255.17):
    say("LOAD", x, 10.80, 9.12, 2.62, 0.0, "B7")
for x, a in ((215.67, -1), (266.93, 1)):
    P.print(
        "printed_icon",
        list(bx(x, 16.82, 2.4, 2.6)),
        "B7",
        icon="triangle",
        outline=[[round(x + 1.2 * a, 2), 16.82], [round(x - 1.2 * a, 2), 15.52], [round(x - 1.2 * a, 2), 18.12]],
        color=WHITE,
        note="filled triangle that points to the deck of the LOAD key",
    )
say("BACK", 241.33, 54.66, 9.3, 2.62, 0.0, "B7")
field("PANEL", 241.33, 67.43, 15.22, 3.0, 8.4, 2.13, 0.0, "B7", color=DRED, note=SH)
arc((241.30, 38.34), 11.31, 0, 360, 0.49, 0.49, "B7", WHITE, note="ring round the well of the BROWSE knob")
P.print(
    "recess",
    [231.80, 28.84, 250.80, 47.84],
    "B7",
    corner_r=9.5,
    note="glossy dished well round the BROWSE knob, 19.0 mm wide, floor 15.2 mm wide",
)


def scale(x, y, what, zero="line", skip=()):
    P.print(
        "printed_dots",
        [round(x - 10.4, 2), round(y - 10.4, 2), round(x + 10.4, 2), round(y + 10.4, 2)],
        "X9",
        centre=[round(x, 2), round(y, 2)],
        r_mm=9.85,
        dot_mm=1.0,
        angles_deg=[a for a in range(-120, 121, 30) if a not in skip and not (a == 0 and zero == "line")],
        end_dashes=dict(angles_deg=[-150, 150], r0=7.5, r1=10.0, w=0.5),
        color=WHITE,
        note=what,
    )
    zero == "line" and line(
        [(round(x, 2), round(y - 10.58, 2)), (round(x, 2), round(y - 7.50, 2))], 0.5, 0.0, "X9", note="mark for the middle"
    )


for c in (1, 2):
    a = CH * (c - 1)
    kx, ky = zip(*((float(T[f"F{f}"].x), float(T[f"F{f}"].y)) for f in EQ[c]))
    for t, y, w in (("HI", 19.94, 2.95), ("MID", 47.96, 6.1), ("LOW", 76.38, 7.54), ("FILTER", 103.87, 11.36)):
        say(t, 206.72, y, w, 2.49, a, "X9")
    for i in range(3):
        scale(kx[i], ky[i], "scale of an EQ knob")
        say("MIN", 198.46, (43.63, 71.48, 99.33)[i], 4.86, 1.99, a, "X9")
        say("MAX", 215.71, (43.63, 71.48, 99.33)[i], 6.13, 1.99, a, "X9")
    say("LPF", 197.26, 127.08, 4.81, 1.99, a, "X9")
    say("HPF", 215.71, 127.08, 5.23, 1.99, a, "X9")
    for a0, a1, w0, w1 in ((-148.3, -1.9, 1.48, 0.55), (1.9, 148.3, 0.55, 1.48)):
        arc(
            (kx[3], ky[3]),
            9.46,
            a0,
            a1,
            w0,
            w1,
            "X9",
            RLINE,
            note="red scale of the FILTER knob: thin at the middle, wide at both ends",
        )
    say("CUE", 206.70, 133.64, 6.96, 2.61, a, "X9")
    for x in (198.34, 215.17):
        line([(round(x - 4.5, 2), 155.68), (round(x + 4.5, 2), 155.68)], 1.81, a, "X9", note="bar beside the channel number")
    say(str(c), 206.83, 155.55, 1.64 + 1.03 * (c - 1), 3.9, a, "X9")
    field(
        "CH FADER START", 206.75, 217.91, 25.83, 3.02, 23.5, 2.13, a, "X9", color=DRED, note="second use of the fader with SHIFT"
    )
hx = 241.26
f1, f2, f3 = (float(T[f"F{f}"].y) for f in (717, 547, 615))
scale(
    hx,
    f1,
    "scale of MASTER LEVEL; a bracket takes the place of the dots at 60, 90 and 120 degrees",
    zero="dot",
    skip=(60, 90, 120),
)
scale(hx, f2, "scale of HEADPHONES MIX")
scale(hx, f3, "scale of HEADPHONES LEVEL", zero="dot")
arc(
    (hx, f1),
    9.95,
    58,
    122,
    0.70,
    0.70,
    "X9",
    WHITE,
    end_ticks=dict(r0=9.2, r1=10.9, angles_deg=[58, 90, 122], w=0.5),
    note="bracket on the scale of MASTER LEVEL with a tick at each end and in the middle",
)
MID = [
    ("MASTER LEVEL", 241.54, 76.38, 25.69, 2.8),
    ("−∞", 234.1, 99.4, 5.19, 2.19),
    ("0", 247.9, 99.4, 1.53, 2.21),
    ("HEADPHONES MIX", 241.25, 104.06, 26.82, 2.77),
    ("CUE", 232.76, 127.13, 5.75, 2.28),
    ("MASTER", 250.01, 127.13, 11.5, 2.28),
    ("HEADPHONES LEVEL", 240.87, 131.65, 27.54, 2.77),
    ("MIN", 232.99, 155.11, 5.04, 2.18),
    ("MAX", 250.01, 155.11, 6.4, 2.18),
]
for q in MID:
    say(*q, 0.0, "X9")
free = (
    lambda x, y: all(math.hypot(x - hx, y - f) > 8.0 for f in (f1, f2, f3))
    and not any(abs(x - cx) < w / 2 + 0.45 and abs(y - cy) < h / 2 + 0.45 for _, cx, cy, w, h in MID)
    and not any(
        math.hypot(x - hx - 9.85 * math.sin(math.radians(a)), y - f + 9.85 * math.cos(math.radians(a))) < 0.8
        for f in (f1, f2, f3)
        for a in range(-150, 151, 30)
    )
)
DOTS = [[round(224.5 + 0.7 * (j % 2) + 1.4 * i, 2), round(71.45 + 0.7 * j, 2)] for j in range(127) for i in range(24)]
DOTS = [q for q in DOTS if free(*q)]
P.print(
    "printed_dots",
    [224.4, 71.3, 257.5, 160.0],
    "HIGH+FLAT",
    points=DOTS,
    dot_mm=0.28,
    color="#b4b4b6",
    note=f"{len(DOTS)} fine white dots behind the three middle knobs, not in the drawing: field 33.1 x 88.7 mm read on the two photos (.5), 1.40 mm apart in a row, rows 0.70 mm apart, every second row shifted by 0.70 mm (the same pattern as the drawn one of the DDJ-SB2); left out under the knobs and round the words",
)
say("FILTER FADE", 241.88, 202.37, 20.9, 2.49, 0.0, "X9")
P.print(
    "recess",
    [232.09, 207.05, 250.50, 223.97],
    "X9",
    corner_r=8.05,
    note="dished glossy well round FILTER FADE, cut straight at the front",
)
P.print(
    "printed_fill",
    [237.24, 213.13, 245.35, 219.42],
    "X9",
    level=1.0,
    corner_r=2.6,
    color="#0d0d0e",
    note="black print on the key; a clear ring stays round it",
)
say("ON", 241.3, 216.3, 4.84, 2.68, 0.0, "X9", level=1.0, color="#5aa0ff", lit=True)
line(
    [(232.6, 219.89), (227.36, 219.89), (227.36, 223.73), (241.27, 229.33), (255.19, 223.73), (255.19, 219.89), (250.0, 219.89)],
    0.40,
    0.0,
    "X9",
    RLINE,
    note="red arrow plate from FILTER FADE down to the crossfader; it ends at the edge of the well",
)

# ---- printing on the rear and the zones that stay blank on front and ends (x from the left edge of the unit as seen from above, z above the desk) --------------------
P.print(
    "printed_frame",
    [44.6, 8.34, 82.14, 32.76],
    "R7",
    face="rear",
    color=WHITE,
    line_mm=0.48,
    corner_r=1.5,
    note="rect = middle of the line; only the two upper corners are round",
)
P.print(
    "printed_box",
    [44.38, 29.60, 82.36, 33.0],
    "R7",
    face="rear",
    text="MASTER OUT",
    text_rect=[51.8, 29.95, 74.1, 32.62],
    size_mm=2.55,
    text_color=INK,
    color=WHITE,
    corner_r=1.5,
    note="white bar along the top of the frame, its two lower corners are square",
)
for t, *q in (("R", 74.2, 26.3, 1.7, 1.95), ("L", 52.9, 26.3, 1.35, 1.95), ("USB", 214.8, 14.1, 6.95, 2.65)):
    say(t, *q, 0.0, "REAR", face="rear")
P.print(
    "printed_icon",
    [211.90, 17.08, 217.35, 19.58],
    "REAR",
    face="rear",
    icon="usb",
    outlines=[
        [[211.9, 18.33], [212.75, 17.88], [212.75, 18.78]],
        [[212.7, 18.21], [212.7, 18.45], [216.6, 18.45], [216.6, 18.21]],
        [
            [round(216.8 + 0.55 * math.cos(math.radians(30 * k)), 2), round(18.33 + 0.55 * math.sin(math.radians(30 * k)), 2)]
            for k in range(12)
        ],
        [[215.5, 18.4], [214.75, 19.33], [213.9, 19.33], [213.9, 19.13], [214.65, 19.13], [215.25, 18.4]],
        [[213.45, 18.98], [213.45, 19.48], [213.95, 19.48], [213.95, 18.98]],
        [[214.8, 18.26], [214.05, 17.33], [213.5, 17.33], [213.5, 17.53], [213.95, 17.53], [214.55, 18.26]],
        [
            [round(213.4 + 0.27 * math.cos(math.radians(45 * k)), 2), round(17.43 + 0.27 * math.sin(math.radians(45 * k)), 2)]
            for k in range(8)
        ],
    ],
    color=WHITE,
    note="USB trident lying down, the arrow points to the socket",
)
P.print(
    "printed_icon",
    [89.55, 9.75, 92.70, 14.15],
    "R7+REAR",
    face="rear",
    icon="padlock",
    outlines=[
        [[89.575, 9.75], [89.575, 12.2], [92.675, 12.2], [92.675, 9.75]],
        [
            [89.975, 12.2],
            [89.975, 12.95],
            [90.305, 13.74],
            [91.125, 14.15],
            [91.945, 13.74],
            [92.275, 12.95],
            [92.275, 12.2],
            [91.775, 12.2],
            [91.775, 12.85],
            [91.555, 13.4],
            [91.125, 13.65],
            [90.695, 13.4],
            [90.475, 12.85],
            [90.475, 12.2],
        ],
    ],
    color=WHITE,
    note="closed padlock under the slot; draw a plain one, without the letter K of the lock maker",
)
P.brand([363.0, 13.5, 450.0, 27.4], "REAR", "maker logo", face="rear")
P.brand([341.2, 11.9, 450.6, 27.4], "HIGH+FRONT", "maker logo", face="front")
P.brand([34.6, 15.9, 84.0, 27.3], "HIGH+FRONT", "software partner logo", face="front")
for e in ("left", "right"):
    P.brand([100.0, 23.0, 165.0, 33.0], "E7+ENDL", "maker's name in thin sunk outlines", face=e)

# ---- spare parts: the pieces on their own; the same maker number in the parts lists of the DDJ-SB and the DDJ-SB2 --------------------------
P.spare(
    ["key_fx"],
    "DAC2952",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371536/116000/DAC2952__02113.1621626444.jpg?c=2",
    "https://instrumentalparts.com/button-opl/",
    "three clear FX keys 1, 2, 3 with black window and dash (exploded view no. 22)",
)
P.spare(
    ["key_fade"],
    "DAC2951",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371535/115999/DAC2951__73920.1621626427.jpg?c=2",
    "https://instrumentalparts.com/button-mix/",
    "round clear key with ON print, for FILTER FADE and PAD TRANS (exploded view no. 21)",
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
    ["rca_white", "rca_red"],
    "AKB7181",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/370976/113833/jack-master-out-ja702-3__14243.1556868451.jpg",
    "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-ddj-xdj-controller-spare-parts/pioneer-ddj-wego4-spare-parts-1/",
    "double RCA socket of MASTER OUT",
)
P.spare(
    ["rca_white", "rca_red", "usb_b"],
    "DWX3569",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/373751/114650/ifpwassy-2__76176.1556868762.png?c=2",
    "https://instrumentalparts.com/ifpw-assy-dwx3569/",
    "rear board with USB-B socket and RCA sockets (exploded view no. 1)",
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
    ["case_screw"],
    "BPZ30P100FTB",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371032/113842/screw-48__34059.1556868456.jpg?c=2",
    "https://instrumentalparts.com/screw-bpz30p100ftb/",
    "black tapping screw 3 x 10 mm of the bottom and the rear (exploded view no. 45)",
)
P.spare(
    "jog_plate",
    "DAH2981",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/371815/114067/plate-jog-7__83245.1556868540.jpg",
    "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-ddj-xdj-controller-spare-parts/pioneer-ddj-sb-spare-parts-ddj-sb/",
    "the plate on its own",
)
P.spare(
    "tempo_cap",
    "DNK6283",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/373015/114332/knob-sld-2__60362.1556868654.jpg",
    "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-ddj-xdj-controller-spare-parts/pioneer-ddj-sb-spare-parts-ddj-sb/",
    "the cap on its own",
)
# ---- cameras -----------------------------------------------------------------------------------------------------------------------------
if os.path.exists(os.path.join(P.raw, "work/flat.json")):
    P.flat_file("FLAT", "work/flat.json", note="Straight-on top view with the drawn outlines laid over it.")
for k, f in (("TOP", "top"), ("HERO", "hero"), ("HIGH", "high"), ("ANGLE", "angle")):
    if os.path.exists(os.path.join(P.raw, f"work/cam-{f}.json")):
        P.camera_file(k, f"work/cam-{f}.json")
# ---- the rest ----------------------------------------------------------------------------------------------------------------------------
P.gaps = [
    "Inside: only the exploded view shows it; ribs and posts are not measured.",
    "Bottom: measured on the to-scale bottom view of the sister unit DDJ-RB. 13 of its 15 wells, the grips and the feet were laid on one straight photo of a DDJ-SB of 2014: rms 0.45 mm. The two wells inside the type plate are not on the DDJ-SB. Print on the bottom: about 1 mm.",
    "Pieces with the same maker number as in the DDJ-SB2 (big knob, BROWSE knob, fader cap, FX key, FILTER FADE key, sockets) take their fine shape from its guide; the drawings of the DDJ-SB agree within 0.1 to 0.15 mm.",
    "BROWSE knob: its height is not in any drawing of this unit (est).",
    "Foot: the height of its round middle is read on photos only.",
    "Depth of the screw heads, of the grips and of the USB plate: taken over from photos of the DDJ-SB2 with solved cameras.",
    "The published size was read as text on a page that shows the maker's guide; the scan of the guide in the raw folder is the short one without the specifications.",
    "Red, blue and silver units: only the colour was looked at, no shade was measured.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller in black: silver jog wheels, red lit keys, green, amber and blue lights.",
    start_from="The DDJ-SB2 build: same case outline, same knobs, fader caps and sockets. New: panel layout, brushed mixer, tempo cap without a line, pad sheet, jog dial, plate print.",
    new_shapes=[
        "Panel with BACK under BROWSE, framed CUE keys, no TRIM, no level window, no DECK key and no PAD TRANS.",
        "Jog rim with 21 finger scoops and a plate with a black printed disc and bare metal bars in the middle.",
        "Bottom pan with 13 screw wells.",
    ],
)
P.play = [
    "FX 1-3: effect on or off. LEVEL: effect amount.",
    "KEY LOCK: keeps the key when the tempo changes. VINYL: scratch mode.",
    "Jog: scratch on the top plate, nudge on the rim.",
    "Mode keys choose what the four pads do: hot cues, auto loop, manual loop, sampler.",
    "PLAY/PAUSE, CUE, SYNC, SHIFT: transport.",
    "HI, MID, LOW, FILTER, channel fader: per channel. Crossfader: between the two sides.",
    "FILTER FADE: the channel faders also move the filter.",
    "BROWSE turns through the library, press to go on; BACK goes back; LOAD puts the track on a deck.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
