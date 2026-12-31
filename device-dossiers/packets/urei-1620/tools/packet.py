"""UREI 1620 Music Mixer (original, from 1982, 19 inch rack; not the later Soundcraft / UREI 1620LE).
Run:  /home/user/envs/measure/bin/python tools/packet.py [out folder]      (needs the private raw folder; see sources.json)

WHICH WAY IT LIES: the unit stands upright, as in a rack or on a table: the black control panel is the FRONT face (face='front'), the
sockets are on the REAR face, the plain steel cover is the top. x = right as seen from the front (0 = left end of the panel), y = 0 at the outer face of the
rear wall, 186.8 at the front of the panel; z = up from the lower edge of the panel. Measured unit: serial 4311 of June 1993 (ten photos, eight solved cameras).
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "urei-1620"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
WORK = f"{P.raw}/work"
read = lambda n: json.load(open(f"{WORK}/{n}"))

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
MAN = "manual/UREI-1620_manual.pdf"
P.source("MCOVER", MAN, page=1, title="UREI 1620 instruction manual, cover: copyright 1982, 1989")
P.source("MFIG", MAN, page=4, title="UREI 1620 instruction manual p.1: figure 1-1, front panel")
P.source("MDESC", MAN, page=5, title="UREI 1620 instruction manual p.2: description, conductive plastic controls, cards")
P.source("MSPEC4", MAN, page=7, title="UREI 1620 instruction manual p.4: connectors, red LED, fuse 3AG, captive power cord")
P.source("MSPEC", MAN, page=8, title="UREI 1620 instruction manual p.5: size, weight, panel and chassis material")
P.source("MBOARD", MAN, page=18, title="UREI 1620 instruction manual: figure 4-1, main circuit board")
Y = "photo/yimg_i-img1152x"
T = lambda s: f"Original unit, serial 4311 (June 1993), {s}"
P.source("FA", Y + "644-1651415666pl3wsj15557.jpg", title=T("whole front, 1152 px"), tag="photo", tol=0.4)
P.source("FE", Y + "864-16514156661updli16364.jpg", title=T("front from the left and above"), tag="photo", tol=0.5)
P.source("FB", Y + "864-16514156663eypth63100.jpg", title=T("left third of the front, close"), tag="photo", tol=0.2)
P.source("FC", Y + "864-165141566673b1n3425544.jpg", title=T("middle third of the front, close"), tag="photo", tol=0.2)
P.source("FD", Y + "864-1651415666uu3s04185631.jpg", title=T("right third of the front, close"), tag="photo", tol=0.2)
P.source(
    "FT", Y + "864-16514156731mu0yx422446.jpg", title=T("top cover and front from the right and above"), tag="photo", tol=0.5
)
P.source("IN", Y + "864-1651415673bcovzh15328.jpg", title=T("cover off, from above"), tag="photo", tol=1)
P.source("RG", Y + "864-1651415673luuiez15566.jpg", title=T("left half of the rear"), tag="photo", tol=0.4)
P.source("RH", Y + "864-1651415673vnw1ki110732.jpg", title=T("right half of the rear"), tag="photo", tol=0.5)
P.source("RI", Y + "864-1651415673wge9c263123.jpg", title=T("left third of the rear, close"), tag="photo", tol=0.3)
SS = lambda k, n, s: P.source(k, f"photo/spreadsound_{n}.jpg", title=f"Repair shop photo of another original unit: {s}")
for k, n, s in (
    ("S0499", "IMG_0499", "whole front, LED lit"),
    ("S0500", "IMG_0500", "left half of the front, LED lit"),
    ("S0505", "IMG_0505", "bottom cover off, main board from below"),
    ("S2572", "IMG_2572", "input socket board on its own"),
    ("S2583", "IMG_2583", "level and balance control with their knobs"),
    ("S2586", "IMG_2586", "shaft and bush of a level control"),
    ("S2587", "IMG_2587", "the same two controls without knobs"),
    ("S2588", "IMG_2588", "XLR sockets taken out of the rear"),
    ("S2590", "IMG_2590", "left half of the rear, cover off"),
    ("S2592", "IMG_2592", "effects loop jumper cables, plugged and loose"),
    ("S2594", "IMG_2594", "cover off, whole width, folded edges of the chassis"),
    ("S2644", "IMG_2644", "whole front and cover"),
    ("S2646", "IMG_2646", "whole rear and cover"),
    ("S2647", "IMG_2647", "right part of the rear"),
    ("S2885", "IMG_2885", "input socket board taken out, empty slots in the rear wall"),
    ("S2990", "IMG_2990", "controls taken out, bare holes of the front panel"),
    ("S3141", "IMG_3141", "phones jack and nut, bare shafts"),
    ("S3148", "IMG_3148", "whole rear, end wall with screws"),
    ("S3151", "IMG_3151", "whole front"),
    ("S3152", "IMG_3152", "left part of the front, close"),
    ("S3154", "IMG_3154", "whole rear, end wall with both screws"),
    ("S3155", "IMG_3155", "right part of the rear, straight on"),
    ("S3156", "IMG_3156", "left part of the rear, straight on"),
    ("S3936", "IMG_3936", "phones jack, old and new"),
    ("S3945", "IMG_3945", "left part of the rear, close: rivets, fuse holder"),
    ("S4229", "IMG_4229", "whole front, LED lit, serial 375 (1983)"),
    ("S4230", "IMG_4230", "left part of the front, LED lit, serial 375"),
    ("S4231", "IMG_4231", "whole rear, serial 375"),
    ("S4232", "IMG_4232", "left part of the rear with the older label plate, serial 375"),
    ("S4237", "IMG_4237", "single sockets with their nuts, upper edge of the rear wall"),
    ("S4250", "IMG_4250", "bottom cover off, folded edge with notch and screw holes"),
    ("S4257", "IMG_4257", "bottom cover off, folded edge, end wall screw"),
    ("COVER_IN", "ureiparts-0003", "hole cover on its own, inner side with its spring teeth"),
    ("COVERS", "ureiparts-0005", "hole covers and AUX 4 socket, straight on"),
):
    SS(k, n, s)
P.source(
    "KNOBPIC",
    "photo/studioelectronics_large_3980_1620.select.jpg",
    title="Studio Electronics: spare 1620 source selector knob beside an inch ruler",
    tag="photo",
    tol=0.4,
)
P.source(
    "SIDE",
    "photo/audiofanzine_urei-jbl-1620-272251.jpg",
    title="Audiofanzine user photo, close across the panel: knobs from the side",
)
P.source(
    "ISO",
    "manual/Remanufactured_UREi_1620_2.pdf",
    page=1,
    title="Isonoe: remanufactured 1620 with a new engraved panel; tells how the original was made (3 mm punched panel, silk screen, tin-plated phono sockets)",
)
P.source(
    "RACK",
    url="https://digital-loggers.com/rackspecs.html",
    title="EIA-310 rack: hole rows 465.1 mm apart, holes 1/2, 5/8, 5/8 in apart (2.25 in = 57.15 mm from the first hole of one unit to the second of the next)",
    kind="page",
)
P.source(
    "HEXW",
    url="https://cdn.shopify.com/s/files/1/0907/2767/8273/files/HWTSZ.AB.pdf",
    title="Hex washer head screw size table: no. 6 and 8 are 6.35 mm across flats",
    kind="page",
)

# ---- 2. body ----------------------------------------------------------------------------------------------------------------
CL = "FA+FB+FC+FD+FE"  # five cameras solved together: 131 printed words, panel edges and 24 knob caps
RR = "RG+RH+RI"
f_ = lambda v, how=None, tol=0.2: photo(v, CL, how, tol)
r_ = lambda v, how=None, tol=0.4: photo(v, RR, how, tol)
W, H = pub(482.6, "MSPEC", "19 in; the manual rounds it to 483 mm"), pub(133.0, "MSPEC", "5 1/4 in")
PANEL = pub(3.2, "MSPEC", "1/8 in aluminium")
CW = photo(440.7, "FE+FT+RG+RH", "chassis width: corners seen from the front and from behind", 1.5)
CD = photo(183.6, "FE+FT+RG+RH", "rear wall to the back of the panel; the maker's 203 mm include what stands out of the rear", 2)
CH = photo(123.0, RR, "height of the rear wall", 1.0)
D = CD + PANEL
Wf, Hf, Df, CWf, CDf, CHf = float(W), float(H), float(D), float(CW), float(CD), float(CH)
TOPGAP = 6.4  # upper edge of the panel above the upper edge of the chassis
Z0 = Hf - TOPGAP - CHf  # lower edge of the chassis above the lower edge of the panel
X0 = (Wf - CWf) / 2
fz = lambda v: round(Hf - v, 2)  # front readings count down from the upper edge of the panel
rx = lambda v: round(Wf - X0 - v, 2)  # rear readings count from the viewer's left end of the chassis ...
rz_ = lambda v: round(Hf - TOPGAP - v, 2)  # ... and down from its upper edge
P.identity = dict(
    brand="UREI",
    model="1620",
    maker="UREI (United Recording Electronics Industries), later JBL / UREI, Harman Electronics",
    category="mixer",
    decks=0,
    mixer_channels=6,
    year_released=pub(1982, "MCOVER", "first copyright year of the manual"),
    status="discontinued; the latest original unit seen is of June 1993; the 1620LE is a later remake",
    measured_version="serial 4311, label of June 1993 'Harman Electronics Inc.'",
    naming='Show as "in the style of a 6-channel rack rotary mixer"; never as the maker\'s product.',
    colours=["black panel, bare plated steel case"],
)
P.body(
    W,
    D,
    H,
    0.0,
    corner_r=photo(0.4, "FA+FE", "sharp corners of the panel", 0.3),
    published=dict(
        width_mm=W,
        height_mm=H,
        depth_behind_panel_mm=pub(203, "MSPEC", "8 in, with the parts that stand out of the rear"),
        panel_thickness_mm=PANEL,
        weight_kg=pub(5.9, "MSPEC"),
        shipping_weight_kg=pub(6.8, "MSPEC"),
    ),
    measured=dict(
        chassis_width_mm=CW,
        chassis_depth_behind_panel_mm=CD,
        chassis_height_mm=CH,
        knobs_stand_out_mm=f_(19.5, "front of the level knobs", 0.6),
        rear_parts_stand_out_mm=r_(19.0, "ground post, the longest part of the rear", 2),
        overall_depth_mm=photo(225.3, "FE+FT+RG+RH", "ground post to level knob", 3),
    ),
    feet=dict(
        count=0,
        note="none: a rack unit. On a table it stands on the lower edge of the panel and on the screw heads of the bottom cover.",
    ),
    engine=dict(
        body_color="#a9a79f",
        face_color="#1a1919",
        top_color="#8d8c88",
        legend_color="#e9e4d8",
        legend_dim_color="#e9e4d8",
        top_roughness=0.42,
        top_metalness=0.7,
        body_roughness=0.4,
    ),
)
P.materials = [
    dict(
        part="front panel",
        material="aluminium, 3.2 mm",
        finish="black anodized, brushed left to right, white silk screen print",
        color="#1a1919",
        src="MSPEC+FB+FC+FD",
    ),
    dict(
        part="chassis and covers",
        material="steel sheet, cadmium plated",
        finish="bare grey metal, brushed grain along the width, dull spots with age",
        color="#a9a79f",
        src="MSPEC+RG+FT",
    ),
    dict(
        part="knobs",
        material="black plastic with a spun aluminium cap",
        finish="satin black, fluted",
        color="#121212",
        src="KNOBPIC+FC+FD",
    ),
]
P.specs = dict(
    inputs="2 phono (RIAA), 4 auxiliary; each AUX input switches between five line sources A to E and a preamp",
    tone="treble +-10 dB at 10 kHz, bass +-10 dB at 50 Hz, left and right apart",
    power="100-125 / 200-250 V AC, 50 / 60 Hz, 20 W",
    weight_kg=pub(5.9, "MSPEC"),
    controls="conductive plastic",
    connectors="RCA, XLR, 6.3 mm jacks",
)
P.io = [
    dict(panel="front", what="phones, 6.3 mm stereo jack", count=1),
    dict(panel="rear", what="HOUSE out, XLR male, L and R", count=2),
    dict(panel="rear", what="HOUSE out, RCA", count=2),
    dict(panel="rear", what="BOOTH out, RCA", count=2),
    dict(panel="rear", what="TAPE OUT 1 and 2, RCA", count=4),
    dict(panel="rear", what="EFFECTS LOOP out and in, RCA, bridged at the factory by two short cables", count=4),
    dict(panel="rear", what="MONO out, 6.3 mm jack", count=1),
    dict(panel="rear", what="AUX A to E in, RCA", count=10),
    dict(panel="rear", what="AUX 1 to 3 preamp in, RCA", count=6),
    dict(panel="rear", what="PHONO 1 and 2 in, RCA", count=4),
    dict(panel="rear", what="AUX 4 / MIC in, XLR female (AUX 1 to 3 / MIC holes closed by covers)", count=1),
    dict(panel="rear", what="captive power cord, 1.5 m", count=1),
    dict(panel="rear", what="ground terminal", count=1),
]

# ---- 3. pieces --------------------------------------------------------------------------------------------------------------
BLACK, ALU, STEEL, NICKEL, WHITE = "#121212", "#d3cfc8", "#a9a79f", "#b9b2a4", "#e9e4d8"
cs = lambda a: (
    math.sin(math.radians(a)),
    -math.cos(math.radians(a)),
)  # clock angle seen from outside the wall -> x right, y down
circle = lambda r, x=0.0, y=0.0, n=40: [
    [round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]
hexa = lambda af, a0=0: [
    [
        round(af / 1.7320508 * math.cos(math.radians(60 * i + a0)), 3),
        round(af / 1.7320508 * math.sin(math.radians(60 * i + a0)), 3),
    ]
    for i in range(6)
]


def slot_pts(w, h, x=0.0, y=0.0, n=10):
    """opening with round ends, x and y = its middle"""
    r, up = min(w, h) / 2, h > w
    s = max(w, h) / 2 - r
    pts = []
    for k, a0 in ((1, -90), (-1, 90)):
        for i in range(n + 1):
            a = math.radians(a0 + 180 * i / n)
            px, py = k * s + r * math.cos(a), r * math.sin(a)
            pts.append([px, py])
    return [[round(x + (-q[1] if up else q[0]), 3), round(y + (q[0] if up else q[1]), 3)] for q in pts]


def gear(r_out, r_in, n, share=0.52):
    """outline of a fluted body: n ribs"""
    pts = []
    for i in range(n):
        for t, r in ((-share / 2, r_in), (-share / 2 + 0.06, r_out), (share / 2 - 0.06, r_out), (share / 2, r_in)):
            a = 2 * math.pi * (i + t) / n
            pts.append([round(r * math.cos(a), 3), round(r * math.sin(a), 3)])
    return pts


RACK_SLOTS = [(8.35, 37.9), (8.35, 95.05), (473.4, 38.2), (473.4, 95.1)]
LEVEL_Y, BAL_Y, SRC_Y = 105.6, 66.2, 32.2
COLS = [70.7, 115.3, 159.7, 204.2, 248.5, 292.6]
KX = 344.4
POTS = (
    [(x, LEVEL_Y) for x in COLS]
    + [(x, BAL_Y) for x in COLS]
    + [(x, SRC_Y) for x in COLS[2:]]
    + [(KX, 105.5), (KX, SRC_Y), (392.5, 37.8), (392.5, 99.9)]
    + [(435.2, y) for y in (21.4, 41.9, 66.4, 86.9)]
)
JACK, TOG, LED = (435.2, 114.1), (344.4, 66.2), (114.8, 31.9)
SCREWS = [(28.2, 20.3), (28.4, 112.3), (454.0, 20.2), (453.8, 113.0)]
sx = lambda x: round(x - Wf / 2, 3)
sy = lambda y: round(y - Hf / 2, 3)
P.part(
    "front_panel",
    "Front panel (the face with all controls)",
    "panel",
    dict(w=W, d=H, hgt=H, h=PANEL),
    dims=dict(
        rack_slot_w=f_(9.4, "all four slots, round ends", 0.3),
        rack_slot_h=f_(7.2, "all four slots", 0.3),
        rack_slot_rows_apart=f_(465.05, "left to right pair", 0.4),
        rack_slot_pitch=f_(57.0, "upper to lower slot", 0.3),
        first_slot_below_top_edge=f_(38.0, "middle of the upper slots", 0.3),
        control_hole_dia=est(9.6, "holes for a 9.5 mm (3/8 in) threaded bush; hidden under the knobs", 0.5),
        led_hole_dia=est(6.6, "hidden under the ring", 0.6),
        toggle_hole_dia=est(6.5, "1/4 in bush, hidden under the nut", 0.4),
        edge_round=photo(0.3, "FE+FT", "upper edge", 0.2),
        control_column_pitch=f_(44.36, "mean of six columns; 1 3/4 in = 44.45", 0.15),
    ),
    profile=dict(
        kind="solids",
        what="seen from the front, x from the middle, y down from the middle; height = toward the viewer",
        solids=[
            dict(
                xy=[[-Wf / 2, -Hf / 2], [Wf / 2, -Hf / 2], [Wf / 2, Hf / 2], [-Wf / 2, Hf / 2]],
                h=3.2,
                holes=[slot_pts(9.4, 7.2, sx(x), sy(y)) for x, y in RACK_SLOTS]
                + [circle(4.8, sx(x), sy(y), 24) for x, y in POTS]
                + [
                    circle(4.8, sx(JACK[0]), sy(JACK[1]), 24),
                    circle(3.25, sx(TOG[0]), sy(TOG[1]), 24),
                    circle(3.3, sx(LED[0]), sy(LED[1]), 24),
                ],
            )
        ],
        base="back of the panel",
        c="photo",
        src=CL,
        tol=0.3,
    ),
    look=dict(type="panel"),
    material="aluminium",
    colour="#1a1919",
    finish="black anodized, brushed from left to right: fine lines, a broad soft highlight where a lamp stands above",
    detail=[
        "One flat plate; it is wider and higher than the case: 21 mm at each end, 6.4 mm above and 3.6 mm below.",
        "Held by four cross-recess screws near the corners; the controls hold it too.",
        "White silk screen print, slightly raised and crisp; scratches show grey.",
        "On serial 4311 the row artwork (SOURCE, BALANCE, channel scales) runs about 1 mm lower at its right end; serial 375 and others are level: the screens were set by hand.",
    ],
    refs=[
        ("MSPEC", "size, thickness, material, finish"),
        ("FA", "whole panel"),
        ("FB", "left third"),
        ("FC", "middle"),
        ("FD", "right third"),
        ("S2990", "bare holes behind the controls"),
        ("S0499", "another unit"),
        ("ISO", "tells how the original panel was made"),
    ],
    build=[
        "Plate with square corners, edges broken 0.3 mm.",
        "Cut four rack slots with round ends, 27 holes for controls, jack, switch and LED.",
        "Anisotropic brushed grain along x, black, then the white print from the printing list.",
    ],
)
SHEET = est(1.2, "usual steel sheet for a case of this size; the edge of the cover measures 0.9", 0.4)
s_ = 1.2
FL = 15.0
P.part(
    "chassis",
    "Chassis frame: two end walls, front wall and folded edges",
    "chassis",
    dict(w=CW, d=CD, h=CH),
    dims=dict(
        sheet=SHEET,
        folded_edge_w=est(FL, "the cover screws stand 7.6 to 9.8 mm from the edge, in the middle of the folded strip", 3),
        corner_bend_r=photo(2.0, "RG+RH", "rear corners and upper edge", 0.7),
        end_wall_screw_z=photo(22.8, "S3154+S4231", "both screws, above the lower edge of the panel", 4),
        notch_in_folded_edge="one rectangular notch in the rear folded edge, above and below (IMG_4250, IMG_0505)",
    ),
    profile=dict(
        kind="solids",
        what="seen from above, height from the lower edge of the chassis",
        solids=[
            dict(box=[s_, CDf - s_, CHf], at=[-CWf / 2 + s_ / 2, s_ / 2, 0]),
            dict(box=[s_, CDf - s_, CHf], at=[CWf / 2 - s_ / 2, s_ / 2, 0]),
            dict(box=[CWf - 2 * s_, s_, CHf], at=[0, CDf / 2 - s_ / 2 - 0.05, 0]),
        ]
        + [
            dict(
                xy=[[-CWf / 2, -CDf / 2 + s_], [CWf / 2, -CDf / 2 + s_], [CWf / 2, CDf / 2], [-CWf / 2, CDf / 2]],
                h=s_,
                holes=[
                    [
                        [-CWf / 2 + FL, -CDf / 2 + FL],
                        [CWf / 2 - FL, -CDf / 2 + FL],
                        [CWf / 2 - FL, CDf / 2 - FL],
                        [-CWf / 2 + FL, CDf / 2 - FL],
                    ]
                ],
                at=[0, 0, z],
            )
            for z in (0, CHf - s_)
        ],
        base="lower edge of the chassis",
        c="photo",
        src="FE+FT+RG+RH",
        tol=1.5,
    ),
    look=dict(type="chassis"),
    material="steel, cadmium plated",
    colour=STEEL,
    finish="bare metal, satin, fine grain; darker blotches and rust spots at the edges on used units",
    detail=[
        "Welded or folded frame: four walls with edges folded inward, open above and below; both openings are closed by flat covers.",
        "The rear wall is listed as a piece of its own because of its openings.",
        "Whether the panel is backed by a full front wall is not visible; the controls sit directly behind the panel.",
    ],
    refs=[
        ("MSPEC", "material"),
        ("FE", "end wall and upper edge"),
        ("FT", "corner and upper edge"),
        ("S2594", "open frame with folded edges"),
        ("S4250", "folded edge from below, notch and screw holes"),
        ("S4257", "folded edge and end wall screw"),
        ("S3154", "right end seen from behind"),
    ],
    build=[
        "Two end walls and a front wall, 1.2 mm, with 15 mm folded edges above and below, mitred at the corners.",
        "Bend radius 2 mm on all outer edges.",
    ],
    unknown=["true sheet thickness", "front wall behind the panel"],
)
RCA_IN = [314.0, 340.9, 367.8, 394.5, 421.3]
SLOTS = [(76.4, 29.95), (103.1, 30.1), (76.4, 70.9), (102.9, 71.1)] + [(x, 29.6) for x in RCA_IN] + [(x, 67.5) for x in RCA_IN]
CAPS = [("aux2", 240.9, 29.7), ("aux1", 278.9, 29.7), ("aux3", 279.4, 81.7)]
rux, ruy = lambda v: round(v - CWf / 2, 3), lambda v: round(v - CHf / 2, 3)
P.part(
    "rear_wall",
    "Rear wall with its openings",
    "panel",
    dict(w=CW, d=CH, hgt=CH, h=SHEET),
    dims=dict(
        rca_slot_w=r_(12.7, "14 openings with round ends", 0.4),
        rca_slot_h=r_(21.6, "14 openings", 0.4),
        input_slot_pitch=r_(26.85, "five columns", 0.2),
        cover_screw_hole_dia=r_(3.3, "two beside each hole cover, for an XLR socket", 0.4),
        voltage_window_w=r_(12.8, "", 0.4),
        voltage_window_h=r_(5.9, "", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="seen from behind, x from the middle, y down from the middle",
        solids=[
            dict(
                xy=[[-CWf / 2, -CHf / 2], [CWf / 2, -CHf / 2], [CWf / 2, CHf / 2], [-CWf / 2, CHf / 2]],
                h=s_,
                holes=[slot_pts(12.7, 21.6, rux(x), ruy(y)) for x, y in SLOTS]
                + [circle(1.65, rux(x + a), ruy(y + b), 16) for _, x, y in CAPS for a, b in ((-8.4, -13.1), (8.8, 13.2))]
                + [[[rux(14.8), ruy(9.6)], [rux(27.5), ruy(9.6)], [rux(27.5), ruy(15.6)], [rux(14.8), ruy(15.6)]]],
            )
        ],
        base="inner face of the wall",
        c="photo",
        src=RR,
        tol=0.5,
    ),
    look=dict(type="panel"),
    material="steel, cadmium plated, one sheet with the frame",
    colour=STEEL,
    finish="satin metal, grain along the width, black silk screen print",
    detail=[
        "All edges turn round with a 2 mm bend into the folded edges and end walls.",
        "On serial 4311 the plating has dark clouds and rust freckles round the AUX title; serial 375 is evenly grey.",
    ],
    refs=[
        ("RG", "left half"),
        ("RH", "right half"),
        ("RI", "left third close"),
        ("S2885", "the empty slots"),
        ("S3155", "right part of another unit, straight on"),
        ("S3156", "left part of another unit, straight on"),
        ("S4231", "whole rear of serial 375"),
    ],
    build=["Sheet with 14 slots, window, holes.", "Black print from the printing list."],
    unknown=["round holes hidden behind the XLR sockets, fuse holder and hole covers"],
)
COV = est(0.9, "edge of the cover above the rear edge: 4 px on the photo from behind; 20 gauge sheet is 0.91", 0.3)
for pid, nm, src, words in (
    (
        "top_cover",
        "Top cover",
        "FE+FT",
        "Seven screws: three along the rear, two at each end; the front edge touches the panel and has none.",
    ),
    (
        "bottom_cover",
        "Bottom cover",
        "S4250+S0505",
        "Only seen taken off: the folded edge below has the same row of screw holes. Outline and screws are taken over from the top cover.",
    ),
):
    top = pid == "top_cover"
    P.part(
        pid,
        nm,
        "plate" if top else "panel",
        dict(
            w=(
                photo(437.0, "FE+FT+RG", "2 mm inside each end of the chassis", 1.5)
                if top
                else est(437.0, "same as the top cover", 3)
            ),
            d=(
                photo(181.0, "FE+FT", "from the panel to 2 mm before the rear edge", 2)
                if top
                else est(181.0, "same as the top cover", 3)
            ),
            h=COV,
        ),
        profile=dict(
            kind="solids",
            solids=[dict(box=[437.0, 181.0, 0.9])],
            base="folded edge of the chassis",
            c="photo" if top else "est",
            **(dict(src="FE+FT") if top else {}),
            tol=1.5,
        ),
        look=dict(type="plate" if top else "panel"),
        material="steel, cadmium plated",
        colour="#8d8c88",
        finish="satin grey, brushed grain along the width, faint stains",
        detail=["Flat sheet with sharp corners, no vents, no print.", words],
        refs=(
            [("FT", "whole cover"), ("FE", "cover from the left"), ("S2646", "another unit"), ("S4231", "serial 375, clean")]
            if top
            else [
                ("S4250", "folded edge with the holes, cover off"),
                ("S0505", "main board seen through the open bottom"),
                ("S4257", "folded edge near the front"),
            ]
        ),
        build=["Flat plate 437 x 181 x 0.9 mm."],
        unknown=[] if top else ["the cover itself is on no picture"],
    )
P.part(
    "cover_screw",
    "Cover screw: slotted hex head with a washer rim",
    "screw",
    dict(dia=photo(8.1, "RH+FT", "washer rim", 0.4), h=photo(2.9, "RH", "head with rim", 0.4)),
    dims=dict(
        hex_across_flats=tp(6.35, "HEXW", "no. 6 and 8; 6.5 to 7 over the corners on the photo", 0.2),
        slot_w=photo(1.0, "FT", "", 0.3),
        slot_depth=est(1.1, "usual", 0.4),
        rim_h=photo(0.8, "RH+FT", "", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[8.1, 0.8]),
            dict(xy=hexa(6.35), h=2.1, at=[0, 0, 0.75]),
            dict(box=[8.4, 1.0, 1.4], at=[0, 0, 1.85], cut=True),
        ],
        base="the sheet",
        c="photo",
        src="FT+RH",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#8b877d",
    finish="zinc or cadmium, dull",
    detail=["The slot stands at any angle."],
    refs=[("FT", "all of them from above, slots visible"), ("RH", "heads from the side"), ("HEXW", "size table")],
    build=["Disc, hexagon on it, one slot across."],
)
P.part(
    "panel_screw",
    "Front panel screw, cross recess",
    "screw",
    dict(
        dia=f_(8.0, "head", 0.2),
        h=est(1.9, "low round head: its outline follows the panel in the angled photos; no picture from the side", 0.6),
    ),
    dims=dict(cross_over_arms=f_(4.7, "tip to tip", 0.3), cross_arm_w=f_(1.3, "", 0.3), cross_depth=est(1.5, "usual", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.0, 0], [4.0, 0.5], [3.6, 1.1], [2.7, 1.55], [1.4, 1.85], [0, 1.9]]),
            dict(box=[4.7, 1.3, 2], at=[0, 0, 0.4], cut=True),
            dict(box=[1.3, 4.7, 2], at=[0, 0, 0.4], cut=True),
        ],
        base="the panel",
        c="photo",
        src="FB+FD",
        tol=0.5,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#4a423b",
    finish="black oxide worn to brown grey",
    detail=["Four on the front.", "The recess is dark, its arms stand at any angle."],
    refs=[("FB", "left pair close"), ("FD", "right pair close"), ("S0500", "another unit"), ("S3152", "another unit")],
    build=["Dome, cross 1.5 mm deep."],
)
P.part(
    "rear_screw",
    "Rear wall screw, cross recess, large",
    "screw",
    dict(dia=r_(8.4, "head", 0.4), h=est(2.8, "round head, stands out clearly", 0.7)),
    dims=dict(cross_over_arms=r_(4.4, "", 0.4), cross_arm_w=r_(1.2, "", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.2, 0], [4.2, 0.8], [3.8, 1.7], [2.8, 2.4], [1.4, 2.75], [0, 2.8]]),
            dict(box=[4.4, 1.2, 2.4], at=[0, 0, 1.2], cut=True),
            dict(box=[1.2, 4.4, 2.4], at=[0, 0, 1.2], cut=True),
        ],
        base="rear wall",
        c="photo",
        src="RI+RG",
        tol=0.6,
    ),
    look=dict(type="screw"),
    material="steel, zinc plated",
    colour="#a8a69e",
    finish="dull zinc; four of them are darker steel",
    detail=[
        "They hold transformers, boards and the socket board inside.",
        "Eleven on the rear: three on the left, four beside BOOTH and HOUSE, four round the input sockets.",
        "Two of the same kind sit low in each end wall.",
    ],
    refs=[("RI", "close"), ("RG", "left half"), ("RH", "right half"), ("S3154", "end wall")],
    build=["Dome with a cross."],
)
P.part(
    "star_screw",
    "Rear wall screw with toothed washer (earth point)",
    "screw",
    dict(dia=r_(7.0, "washer", 0.4), h=est(2.8, "head on a star washer", 0.7)),
    dims=dict(head_dia=r_(5.8, "", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=gear(3.5, 2.9, 14), h=0.6),
            dict(rz=[[2.9, 0.5], [2.9, 1.2], [2.3, 2.2], [1.2, 2.7], [0, 2.8]]),
            dict(box=[3.4, 0.9, 2], at=[0, 0, 1.6], cut=True),
            dict(box=[0.9, 3.4, 2], at=[0, 0, 1.6], cut=True),
        ],
        base="rear wall",
        c="photo",
        src="RI+RH",
        tol=0.5,
    ),
    look=dict(type="screw"),
    material="steel, zinc plated",
    colour="#b9b7ae",
    finish="bright zinc",
    detail=["One beside the cord, one under AUX 3 / MIC."],
    refs=[("RI", "beside the cord"), ("RH", "under the hole cover"), ("S4232", "serial 375")],
    build=["Star washer, dome, cross."],
)
P.part(
    "rivet",
    "Blind rivet, aluminium",
    "screw",
    dict(dia=r_(6.4, "flange; 6.3 to 6.5 on ten of them", 0.2), h=est(1.0, "usual flange of a 3.2 mm (1/8 in) rivet", 0.3)),
    dims=dict(hole_dia=r_(1.8, "open mandrel hole, dark", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0.9, 0], [3.2, 0], [3.2, 0.25], [2.6, 0.7], [1.7, 1.0], [0.9, 0.8], [0.9, 0]]),
            dict(cyl=[1.8, 0.2], colour="#1a1815"),
        ],
        base="rear wall",
        c="photo",
        src="RI+RG",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="aluminium",
    colour="#c3c1ba",
    finish="matt light grey",
    detail=["Ten on the wall (voltage switch 2, socket pairs 8), eight more in the XLR sockets."],
    refs=[("RI", "close"), ("RG", "all ten"), ("S3945", "another unit, close"), ("S4232", "serial 375, bright")],
    build=["Revolve the flange, dark hole in the middle."],
)


def knob(pid, name, r_out, r_in, ribs, rim, cap_r, top, base_r, use, pointer=None, mark=None, refs=(), unknown=()):
    s = [
        dict(xy=gear(r_out, r_in, ribs), h=rim - 2.0 - 0.8, at=[0, 0, 0.8]),
        dict(cyl=[2 * r_in, 0.7], at=[0, 0, rim - 2.0]),
        dict(xy=gear(r_out, r_in, ribs), h=1.4, at=[0, 0, rim - 1.4]),
    ]
    d = dict(
        rib_count=f_(ribs, "counted over the visible half and closed to a full circle", 1),
        rib_depth=f_(r_out - r_in, "", 0.25),
        base_dia=f_(2 * base_r, "at the panel; the body tapers a little", 0.4),
        body_dia_front=f_(2 * r_out, "front rim across the ribs", 0.3),
        body_front_above_panel=f_(rim, "rim behind the cap", 0.6),
        cap_dia=f_(2 * cap_r, "same on every knob of this kind within 0.2", 0.2),
        cap_h=f_(top - rim, "side of the cap", 0.4),
        groove="a fine groove 1.4 mm behind the front rim runs through all ribs (KNOBPIC)",
        gap_under_knob=est(0.8, "thin dark line between knob and panel", 0.4),
        shaft_dia=est(6.35, "1/4 in shaft with a flat (IMG_2587)", 0.2),
    )
    pose = "round knob without a pointer"
    if pointer:
        a, tip, root, ht, wt, wr = pointer
        ux, uy = cs(a)
        px, py = -uy, ux
        q = lambda r, t: [round(ux * r + px * t, 3), round(uy * r + py * t, 3)]
        s += [
            dict(
                xy=[
                    q(r_in - 0.5, -wr / 2),
                    q(tip - 0.5, -wt / 2),
                    q(tip, -wt / 2 + 0.6),
                    q(tip, wt / 2 - 0.6),
                    q(tip - 0.5, wt / 2),
                    q(r_in - 0.5, wr / 2),
                ],
                h=ht - 0.8,
                at=[0, 0, 0.8],
            )
        ]
        s += [
            dict(
                xy=[q(root, -0.5), q(tip - 0.1, -0.5), q(tip - 0.1, 0.5), q(root, 0.5)],
                h=0.12,
                at=[0, 0, ht - 0.02],
                colour=WHITE,
            )
        ]
        if pid == "knob_level":
            s += [
                dict(
                    xy=[q(tip - 0.2, -0.5), q(tip + 0.08, -0.5), q(tip + 0.08, 0.5), q(tip - 0.2, 0.5)],
                    h=ht - 1.4,
                    at=[0, 0, 1.4],
                    colour="#a59d8c",
                )
            ]
        d.update(
            pointer_tip_r=f_(tip, "from the axis to the end of the pointer", 0.5),
            pointer_top_above_panel=f_(ht, "top of the pointer", 0.8),
            pointer_w_tip=photo(wt, "KNOBPIC+FD", "", 0.5),
            pointer_w_root=photo(wr, "KNOBPIC+FD", "", 0.7),
            line_w=photo(1.0, "KNOBPIC+FD", "white line", 0.15),
            line_len=f_(tip - root, "white line on top of the pointer", 0.4),
        )
        pose = f"drawn at clock angle {a} (0 = up, clockwise), the way the unit was photographed"
    s += [
        dict(rz=[[0, rim - 0.6], [cap_r, rim - 0.6], [cap_r, top - 0.25], [cap_r - 0.25, top], [0, top]], colour=ALU, metal=True)
    ]
    if mark:
        r, od, wd = mark
        s += [dict(xy=circle(od / 2, 0, -r), holes=[circle(od / 2 - wd, 0, -r)], h=0.06, at=[0, 0, top - 0.02], colour="#151515")]
        d.update(
            mark_r=f_(r, "middle of the printed ring from the axis", 0.3),
            mark_dia=f_(od, "black ring printed on the cap, outside", 0.2),
            mark_line_w=f_(wd, "", 0.1),
        )
        pose = "drawn with the ring mark straight up (centre)"
    P.part(
        pid,
        name,
        "knob",
        dict(dia=f_(2 * r_out, "across the ribs at the front rim", 0.3), h=f_(top, "front of the cap above the panel", 0.6)),
        dims=d,
        look=dict(type="knob", style="cap", cap_color=ALU, body_color=BLACK, ribs=ribs),
        profile=dict(
            kind="solids",
            what="seen from the front: x right, y down, height toward the viewer",
            solids=s,
            base="the panel",
            c="photo",
            src=CL,
            tol=0.4,
        ),
        material="black plastic, spun aluminium cap",
        colour=BLACK,
        finish="ribs satin black; cap spun with fine circles, two bright fans of light, a small bevel at its edge",
        detail=[
            use,
            "Straight ribs with flat tops and square grooves between them.",
            "The cap stands proud of the body and shows a bright side all round.",
            pose + ".",
        ],
        motion=dict(
            kind="rotate",
            axis="z",
            range_deg=(
                f_(300, "from 1 to 10 the printed figures span 301 degrees", 5)
                if pid == "knob_level"
                else (
                    est(300, "usual for such a control", 15)
                    if not pid.startswith("knob_select")
                    else f_(150 if pid == "knob_select" else 150, "six printed positions", 15)
                )
            ),
        ),
        mount="set screw on a 6.35 mm shaft (est)",
        refs=list(refs),
        build=[
            "Extrude the ribbed outline up to the groove, a plain ring, then the last 1.4 mm of ribs.",
            "Aluminium cap on top with a small bevel."
            + (" Add the pointer with its white line." if pointer else "")
            + (" Print the black ring mark." if mark else ""),
        ],
        unknown=["set screw", "maker of the knob"] + list(unknown),
    )


KREF = [
    ("FC", "from the front"),
    ("FD", "from the front, right side"),
    ("FE", "from the left and above"),
    ("S2583", "on its own: pointer, ribs, cap"),
    ("SIDE", "from the side"),
    ("S0500", "another unit"),
]
knob(
    "knob_level",
    "Large knob with pointer (levels)",
    11.7,
    10.75,
    39,
    17.2,
    9.86,
    19.5,
    11.85,
    "Nine: six channel levels, headphone level, booth and house.",
    (208, 14.8, 11.5, 16.7, 3.0, 5.5),
    None,
    KREF,
)
SELREF = [
    ("KNOBPIC", "the spare knob beside a ruler"),
    ("FC", "from the front"),
    ("FB", "from the left"),
    ("FE", "from the left and above"),
    ("S3152", "another unit"),
]
knob(
    "knob_select",
    "Source selector knob with short pointer",
    8.4,
    7.65,
    30,
    16.5,
    6.93,
    18.8,
    8.6,
    "Four: source of AUX 1 to 4.",
    (0, 13.6, 9.6, 5.5, 2.7, 5.0),
    None,
    SELREF,
)
knob(
    "knob_select_hp",
    "Headphone selector knob (same knob, pointer at PHONO 1)",
    8.4,
    7.65,
    30,
    16.5,
    6.93,
    19.4,
    8.6,
    "One. The same knob as the source selectors, listed apart only because its pointer rests at another angle. On serial 4311 its cap carries the ring mark of the balance knobs, other units have a plain cap.",
    (-14, 13.6, 9.6, 5.5, 2.7, 5.0),
    None,
    [("FD", "from the front")] + SELREF,
)
knob(
    "knob_balance",
    "Balance knob with ring mark",
    8.4,
    7.65,
    30,
    16.3,
    6.98,
    18.4,
    8.6,
    "Six: balance of each channel. On serial 4311 the first one was left turned toward L.",
    None,
    (4.5, 2.45, 0.4),
    [
        ("FB", "left three"),
        ("FC", "middle"),
        ("FE", "from the left and above"),
        ("S2583", "on its own"),
        ("SIDE", "from the side"),
        ("S3152", "another unit"),
    ],
)
knob(
    "knob_tone",
    "Small tone knob with ring mark",
    5.7,
    5.0,
    20,
    15.6,
    4.1,
    17.8,
    5.85,
    "Four: treble and bass, left and right.",
    None,
    (1.95, 2.25, 0.35),
    [("FD", "all four"), ("FA", "straight on"), ("FT", "from above"), ("S2644", "another unit"), ("S0499", "another unit")],
)
P.part(
    "led_power",
    "Power LED in a black ring",
    "led",
    dict(dia=f_(8.0, "ring", 0.2), h=f_(2.0, "front of the lens above the panel", 0.7)),
    dims=dict(lens_dia=f_(5.2, "red dome", 0.2), ring_h=f_(1.1, "", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[2.6, 0], [4.0, 0], [4.0, 0.8], [3.7, 1.1], [2.8, 1.1], [2.6, 0.9], [2.6, 0]]),
            dict(rz=[[0, 0], [2.6, 0], [2.6, 0.7], [2.2, 1.4], [1.4, 1.85], [0, 2.0]], colour="#6e0f12"),
        ],
        base="the panel",
        c="photo",
        src="FB+FE",
        tol=0.5,
    ),
    look=dict(type="led", light="#ff2414"),
    light=dict(colour="#ff2414", where="whole lens with a white-hot middle", note="lit on IMG_0500 and IMG_4230"),
    material="plastic",
    colour="#2b2a29",
    finish="ring matt dark grey, lens glossy deep red when off",
    refs=[("FB", "off, close"), ("S0500", "lit"), ("S4230", "lit, serial 375"), ("MSPEC4", "red LED")],
    build=["Ring, red dome in it."],
)
P.part(
    "toggle_cue",
    "CUE / PGM toggle switch",
    "switch",
    dict(dia=f_(9.2, "nut, corner to corner", 0.3), h=f_(13.5, "tip of the lever above the panel", 1.5)),
    dims=dict(
        nut_across_flats=f_(8.0, "5/16 in = 7.94", 0.3),
        nut_h=est(2.0, "usual", 0.4),
        bush_dia=est(6.2, "1/4 in thread", 0.3),
        bush_h=f_(3.2, "", 0.8),
        lever_tip_dia=f_(2.8, "ball end", 0.3),
        lever_tilt_deg=f_(22, "resting at PGM (down)", 5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=hexa(8.0, 30), h=2.0),
            dict(rz=[[2.5, 0], [3.1, 0], [3.1, 3.0], [2.9, 3.2], [2.5, 3.2], [2.5, 0]]),
            dict(path=[[0, 0.2, 1.5], [0, 1.6, 5.2], [0, 3.1, 9.3], [0, 3.9, 11.6]], dia=2.1),
            dict(ball=2.8, at=[0, 4.1, 10.7]),
        ],
        base="the panel",
        c="photo",
        src="FA+FD+FE",
        tol=0.8,
    ),
    look=dict(type="switch", style="toggle"),
    material="steel, chrome plated",
    colour="#c2bcb0",
    finish="bright metal, nut a little dull",
    motion=dict(kind="tilt", positions=["CUE (up)", "PGM (down)"], range_deg=est(44, "22 degrees to each side", 8)),
    detail=["Hex nut with a corner up and one down."],
    refs=[
        ("FD", "from the front, close"),
        ("FA", "straight on"),
        ("FE", "lever from the side"),
        ("FT", "lever from above"),
        ("S0499", "another unit"),
    ],
    build=["Nut, bush, lever with a ball end leaning down."],
)
P.part(
    "phones_jack",
    "Phones jack, 6.3 mm, with hex nut and black washer",
    "socket",
    dict(dia=f_(15.6, "black washer", 0.4), h=f_(4.6, "end of the threaded bush", 0.8)),
    dims=dict(
        nut_across_flats=f_(12.7, "12.2 to 12.7 on the photos, a 1/2 in nut", 0.4),
        nut_h=est(2.4, "usual nut of a 6.3 mm jack; only seen from the front", 0.4),
        washer_h=f_(1.0, "", 0.4),
        bush_dia=f_(9.5, "3/8 in thread", 0.3),
        bore_dia=pub(6.3, "MSPEC4"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.7, 0], [7.8, 0], [7.8, 0.7], [7.4, 1.0], [4.7, 1.0], [4.7, 0]], colour="#141414"),
            dict(xy=hexa(12.7, 30), holes=[circle(4.7)], h=2.4, at=[0, 0, 1.0]),
            dict(rz=[[3.25, 0], [4.75, 0], [4.75, 4.3], [4.45, 4.6], [3.6, 4.6], [3.25, 4.2], [3.25, 0]]),
            dict(cyl=[6.5, 0.4], colour="#050505"),
        ],
        base="the panel",
        c="photo",
        src="FD+FA",
        tol=0.5,
    ),
    look=dict(type="socket", style="jack_635"),
    material="brass, nickel plated",
    colour="#b9a88a",
    finish="nut warm nickel, bright bush",
    detail=["Corner of the nut points up."],
    refs=[
        ("FD", "close"),
        ("S3141", "jack and nut on their own"),
        ("S3936", "old and new jack"),
        ("MSPEC4", "6.3 mm, three conductor"),
    ],
    build=["Washer, nut, bush with a bevel, dark bore."],
)
# ---- rear parts
P.part(
    "rca_input",
    "RCA input socket, gold barrel, white insert",
    "socket",
    dict(dia=r_(8.0, "barrel", 0.3), h=r_(9.8, "end of the barrel above the wall", 1.0)),
    dims=dict(
        collar_dia=r_(9.6, "collar inside the slot", 0.5),
        insert_dia=r_(6.9, "white plastic face", 0.3),
        hole_dia=r_(3.3, "", 0.3),
        pair_pitch=r_(11.6, "upper to lower socket", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[0, -2.5], [4.8, -2.5], [4.8, 0.5], [4.0, 0.9], [4.0, 9.5], [3.75, 9.8], [3.45, 9.8], [3.45, 8.3], [0, 8.3]],
                metal=True,
                colour="#b08d4c",
            ),
            dict(rz=[[1.65, 5.0], [3.45, 5.0], [3.45, 9.75], [1.65, 9.75], [1.65, 5.0]], colour="#e6e0d2"),
            dict(cyl=[3.3, 0.3], at=[0, 0, 8.3], colour="#15120e"),
        ],
        base="outer face of the rear wall; the socket sits on a board behind it",
        c="photo",
        src="RH",
        tol=1.0,
    ),
    look=dict(type="socket", style="rca"),
    material="brass, gold plated on this unit",
    colour="#b08d4c",
    finish="dull gold",
    detail=[
        "Twenty, in ten pairs, soldered to one board behind the wall, so each pair looks out of a slot.",
        "Older units (serial 375 and most others) have tin-plated barrels with red or black inserts; gold came later (ISO).",
    ],
    refs=[
        ("RH", "all twenty"),
        ("S2572", "the board with its ten pairs"),
        ("S2885", "the board taken out"),
        ("S3155", "another unit with tin plating and red inserts"),
        ("ISO", "history of the plating"),
    ],
    build=["Revolve barrel, white insert, dark hole."],
)
P.part(
    "rca_pair",
    "RCA socket of the tape and loop pairs, tin barrel, wide white insert",
    "socket",
    dict(dia=r_(9.3, "collar", 0.3), h=r_(5.5, "end above the wall", 1.5)),
    dims=dict(
        insert_dia=r_(7.0, "white face", 0.3),
        hole_dia=r_(3.6, "", 0.3),
        barrel_dia=r_(8.3, "", 0.3),
        pair_pitch=r_(11.6, "", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[0, -2.5], [4.65, -2.5], [4.65, 0.8], [4.15, 1.6], [4.15, 5.2], [3.9, 5.5], [3.5, 5.5], [3.5, 4.0], [0, 4.0]],
                metal=True,
                colour="#b3aea2",
            ),
            dict(rz=[[1.8, 1.0], [3.5, 1.0], [3.5, 5.45], [1.8, 5.45], [1.8, 1.0]], colour="#e6e0d2"),
            dict(cyl=[3.6, 0.3], at=[0, 0, 4.0], colour="#15120e"),
        ],
        base="outer face of the rear wall",
        c="photo",
        src="RI+RG",
        tol=1.0,
    ),
    look=dict(type="socket", style="rca"),
    material="steel or brass, tin plated",
    colour="#b3aea2",
    finish="dull silver",
    detail=[
        "Eight: TAPE OUT 1 and 2, EFFECTS LOOP OUT and IN, each left and right.",
        "Each pair is one part, riveted from inside with two of the wall's rivets.",
    ],
    refs=[("RI", "close"), ("RG", "left half"), ("S3945", "another unit"), ("S4232", "serial 375, straight on")],
    build=["Revolve barrel, white insert, dark hole."],
)
P.part(
    "rca_plate",
    "Mounting plate of an RCA pair, seen in the slot",
    "other",
    dict(
        w=r_(15.0, "must be wider than the slot", 2),
        d=r_(25.0, "must be longer than the slot", 3),
        h=est(0.8, "usual sheet", 0.3),
    ),
    dims=dict(dark_strip_h=r_(6.4, "open strip between both sockets, looks dark brown", 0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[15.0, 25.0, 0.8], colour="#2a1c12"),
            dict(box=[14.6, 8.2, 0.9], at=[0, -8.0, 0.05]),
            dict(box=[14.6, 8.2, 0.9], at=[0, 8.0, 0.05]),
        ],
        base="lies against the inside of the wall",
        c="photo",
        src="RI",
        tol=1.0,
    ),
    look=dict(type="panel"),
    material="steel tabs on brown board",
    colour="#a29d92",
    finish="dull metal; the middle dark",
    detail=[
        "Four on the left half (tape and loop). Behind the ten input slots lies the one light board of the input sockets, almost black in the shadow."
    ],
    refs=[("RI", "close"), ("RG", "all four"), ("S2885", "behind the input slots")],
    build=["Two metal tabs with a dark gap."],
    unknown=["true outline behind the wall"],
)
P.part(
    "socket_board",
    "Input socket board behind the rear wall",
    "other",
    dict(
        w=est(134.0, "covers all ten slots; whole board seen on IMG_2572 and IMG_2885, not measured there", 6),
        d=est(74.0, "covers both rows", 5),
        h=est(1.6, "usual circuit board", 0.2),
    ),
    profile=dict(kind="solids", solids=[dict(box=[134.0, 74.0, 1.6])], base="4 mm behind the wall", c="est", tol=5),
    look=dict(type="panel"),
    material="circuit board, no solder mask",
    colour="#1c1711",
    finish="lies in deep shadow; in light it is pale tan",
    detail=["Only its shadow shows through the slots."],
    refs=[("S2572", "whole board"), ("S2885", "taken out")],
    build=["Thin dark plate behind the slots."],
    unknown=["true size"],
)
P.part(
    "rca_single",
    "Single RCA socket (booth, house), dark nickel",
    "socket",
    dict(dia=r_(7.9, "barrel", 0.4), h=r_(10.2, "", 1.5)),
    dims=dict(collar_dia=r_(8.8, "ring at the wall", 0.5), bore_dia=r_(5.9, "dark opening", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[0, 0], [4.4, 0], [4.4, 1.8], [3.95, 2.2], [3.95, 9.9], [3.65, 10.2], [2.95, 10.2], [2.95, 6.0], [0, 6.0]],
                metal=True,
            ),
            dict(cyl=[5.9, 0.3], at=[0, 0, 6.0], colour="#1b1917"),
            dict(cyl=[3.2, 0.6], at=[0, 0, 6.2], colour="#0a0a0a"),
        ],
        base="rear wall",
        c="photo",
        src="RG+RI",
        tol=1.0,
    ),
    look=dict(type="socket", style="rca"),
    material="brass, dark nickel",
    colour="#77726a",
    finish="dark metal, worn bright at the rim",
    detail=["Four: BOOTH L and R, HOUSE L and R. No coloured insert: the opening looks black."],
    refs=[("RI", "close"), ("RG", "all four"), ("S4237", "serial 375 with nuts"), ("S2588", "another unit")],
    build=["Revolve the barrel, dark bore."],
)
PLUG = lambda y: [
    dict(
        rz=[
            [0, 2.0],
            [4.9, 2.0],
            [4.9, 6.3],
            [4.2, 7.0],
            [4.2, 8.3],
            [3.5, 8.9],
            [3.5, 10.3],
            [2.5, 11.2],
            [1.6, 11.3],
            [0, 11.3],
        ],
        at=[0, y, 0],
        metal=True,
    )
]
P.part(
    "loop_jumper",
    "Effects loop jumper: short cable with two RCA plugs",
    "other",
    dict(w=r_(9.8, "plug", 0.5), d=r_(21.4, "over both plugs", 0.6), h=r_(17.0, "bow of the cable above the wall", 3)),
    dims=dict(
        cable_dia=r_(3.2, "black round cable", 0.4),
        plug_dia=r_(9.8, "widest ring", 0.5),
        plug_out=r_(11.3, "end of the plug above the wall", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=PLUG(-5.8)
        + PLUG(5.8)
        + [
            dict(
                path=[
                    [0, -5.8, 10.5],
                    [-0.2, -5.4, 12.8],
                    [-1.0, -3.4, 14.8],
                    [-1.5, 0, 15.4],
                    [-1.0, 3.4, 14.8],
                    [-0.2, 5.4, 12.8],
                    [0, 5.8, 10.5],
                ],
                dia=3.2,
                colour="#141414",
            )
        ],
        base="rear wall",
        c="photo",
        src="RI+RG",
        tol=2.5,
    ),
    look=dict(type="cable"),
    material="turned metal plugs, rubber cable",
    colour="#b9b19f",
    finish="plugs bright nickel, cable black, smooth",
    detail=[
        "Two: they bridge OUT to IN, left and right, when no effect is connected; fitted at the factory.",
        "Serial 375 has two moulded black bridges instead of cables.",
    ],
    refs=[
        ("RI", "close"),
        ("RG", "both"),
        ("S2592", "plugged and loose"),
        ("S4232", "black bridges of serial 375"),
        ("MSPEC4", "effects loop"),
    ],
    build=["Two plugs, a bow of cable between them."],
)
P.part(
    "xlr_male",
    "XLR male socket, flat rectangular shell",
    "socket",
    dict(w=r_(22.3, "at the wall", 0.6), hgt=r_(34.8, "at the wall", 0.6), h=r_(3.0, "front face above the wall", 0.8)),
    dims=dict(
        opening_dia_shell=r_(16.6, "round opening", 0.4),
        pin_dia=r_(2.4, "", 0.3),
        bevel=r_(1.4, "sloped edge all round", 0.5),
        rivets_apart=r_(26.6, "", 0.4),
        opening_depth=est(12, "usual for this type", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=[[-11.1, -17.4], [11.1, -17.4], [11.1, 17.4], [-11.1, 17.4]], holes=[circle(8.3)], h=1.6),
            dict(xy=[[-10.2, -16.5], [10.2, -16.5], [10.2, 16.5], [-10.2, 16.5]], holes=[circle(8.3)], h=1.4, at=[0, 0, 1.6]),
            dict(cyl=[16.6, 0.2], colour="#11100e"),
        ]
        + [dict(cyl=[2.4, 1.7], at=[x, y, 0.1], colour="#c9bfa8", metal=True) for x, y in ((-3.8, -1.2), (3.8, -1.2), (0, 3.0))]
        + [
            dict(rz=[[0.9, 0], [2.9, 0], [2.9, 0.3], [1.6, 0.7], [0.9, 0.6], [0.9, 0]], at=[0, y, 2.75], colour="#c3c1ba")
            for y in (-13.3, 13.3)
        ],
        base="rear wall",
        c="photo",
        src="RI+RG",
        tol=0.7,
    ),
    look=dict(type="socket", style="xlr_male"),
    material="die-cast zinc, nickel plated",
    colour="#9f968a",
    finish="satin warm grey, slightly rough",
    detail=[
        "Two: HOUSE L and R; pins 1 and 2 above, 3 below.",
        "The maker's small round logo sits lower right: leave it blank.",
        "Each is held by two blind rivets, included here.",
    ],
    refs=[
        ("RI", "close"),
        ("RG", "both"),
        ("S2588", "taken out of another unit"),
        ("S4232", "serial 375"),
        ("S3156", "another unit"),
    ],
    build=["Bevelled plate with a round opening, three pins deep inside, two rivets."],
)
P.part(
    "xlr_female",
    "XLR female socket with PUSH latch",
    "socket",
    dict(w=r_(25.4, "at the wall", 0.6), hgt=r_(36.0, "at the wall", 0.6), h=r_(2.9, "front face above the wall", 0.8)),
    dims=dict(
        shell_ring_dia=r_(19.5, "round recess", 0.5),
        insert_dia=r_(15.6, "black face with three holes", 0.5),
        latch_w=r_(10.6, "PUSH key", 0.4),
        latch_h=r_(5.7, "", 0.4),
        bevel=r_(1.2, "", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=[[-12.7, -18.0], [12.7, -18.0], [12.7, 18.0], [-12.7, 18.0]], holes=[circle(9.75, 0, 1.0)], h=1.7),
            dict(
                xy=[[-11.6, -16.9], [11.6, -16.9], [11.6, 16.9], [-11.6, 16.9]],
                holes=[circle(9.75, 0, 1.0)],
                h=1.2,
                at=[0, 0, 1.7],
            ),
            dict(cyl=[19.5, 0.2], at=[0, 1.0, 0], colour="#0c0c0c"),
            dict(cyl=[15.6, 2.2], at=[0, 1.0, 0.1], bevel=0.5, colour="#191919"),
        ]
        + [dict(cyl=[2.6, 0.1], at=[x, y + 1.0, 2.28], colour="#020202") for x, y in ((-4.0, 1.4), (4.0, 1.4), (0, 5.2))]
        + [dict(inset=[[0, 0], [0, 1.0], [0.5, 1.5]], w=10.6, d=5.7, r=2.6, at=[-2.6, -10.7, 2.6], colour="#8a5b45")]
        + [
            dict(rz=[[0.9, 0], [2.9, 0], [2.9, 0.3], [1.6, 0.7], [0.9, 0.6], [0.9, 0]], at=[x, y, 2.65], colour="#c3c1ba")
            for x, y in ((-8.9, -13.0), (8.2, 12.8))
        ],
        base="rear wall",
        c="photo",
        src="RH",
        tol=0.8,
    ),
    look=dict(type="socket", style="xlr_female"),
    material="die-cast zinc, nickel plated",
    colour="#a49b8b",
    finish="satin warm grey; latch copper coloured where the plating is worn",
    detail=[
        "One: AUX 4 / MIC. The word PUSH is raised on the latch.",
        "The raised maker's name lower left stays blank.",
        "Two blind rivets at opposite corners, included here.",
    ],
    refs=[
        ("RH", "from behind"),
        ("COVERS", "straight on, another unit"),
        ("S2590", "another unit with a green insert"),
        ("S3148", "another unit"),
    ],
    build=["Bevelled plate, recess, black insert with three holes, oval latch, two rivets."],
)
P.part(
    "hole_cover",
    "Hole cover, round nickel cap",
    "other",
    dict(dia=r_(28.6, "three covers: 28.5 to 28.8", 0.3), h=r_(1.8, "domed edge", 0.6)),
    dims=dict(edge_r=r_(1.2, "rolled edge", 0.4), spring_teeth="a ring of bent teeth on the back holds it (COVER_IN)"),
    profile=dict(
        kind="rz",
        rz=[[0, 0], [14.3, 0], [14.3, 0.6], [13.9, 1.3], [13.1, 1.7], [12.0, 1.8], [0, 1.8]],
        base="rear wall",
        c="photo",
        src="RH",
        tol=0.5,
    ),
    look=dict(type="disc"),
    material="steel, nickel plated",
    colour="#8f8570",
    finish="polished, tarnished to brown spots; reflects the room",
    detail=["Three: AUX 1, 2 and 3 / MIC, over the holes for optional XLR sockets."],
    refs=[("RH", "all three"), ("COVER_IN", "inner side"), ("COVERS", "straight on, another unit"), ("S3155", "another unit")],
    build=["Flat cap with a rolled edge; mirror-like metal with stains."],
)
P.part(
    "mono_jack",
    "MONO output jack, 6.3 mm, hex nut",
    "socket",
    dict(dia=r_(14.7, "nut, corner to corner", 0.4), h=r_(5.5, "end of the bush", 1.2)),
    dims=dict(
        nut_across_flats=r_(12.7, "a 1/2 in nut", 0.4),
        nut_h=est(2.4, "usual nut of a 6.3 mm jack", 0.4),
        bush_dia=r_(10.2, "dark ring round the bore", 0.6),
        bore_dia=pub(6.3, "MSPEC4"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=hexa(12.7, 30), holes=[circle(5.0)], h=2.4),
            dict(
                rz=[[3.25, 0], [5.05, 0], [5.05, 5.2], [4.75, 5.5], [3.6, 5.5], [3.25, 5.1], [3.25, 0]],
                colour="#5f584d",
                metal=True,
            ),
            dict(cyl=[6.5, 0.4], colour="#050505"),
        ],
        base="rear wall",
        c="photo",
        src="RI+RG",
        tol=0.7,
    ),
    look=dict(type="socket", style="jack_635"),
    material="brass, nickel plated",
    colour="#9d9078",
    finish="nut worn nickel, bush darker",
    refs=[("RI", "close"), ("RG", "between the XLR sockets"), ("S2588", "another unit"), ("MSPEC4", "6.3 mm, two conductor")],
    build=["Nut, bush, dark bore."],
)
P.part(
    "fuse_holder",
    "Fuse holder, black, press to open",
    "other",
    dict(
        w=r_(20.7, "at the wall", 0.4),
        d=r_(21.3, "at the wall", 0.4),
        hgt=r_(21.3, "at the wall", 0.4),
        h=r_(9.3, "front above the wall", 0.8),
    ),
    dims=dict(
        frame_w=r_(1.9, "rim round the drawer", 0.4),
        drawer_split_from_top=r_(14.6, "step between the FUSE plate and the PRESS bar", 0.6),
        press_bar_h=r_(5.0, "", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[20.7, 21.3, 8.4], bevel=0.6),
            dict(box=[17.0, 12.4, 9.0], at=[0, -2.6, 0], bevel=0.3),
            dict(box=[17.0, 4.6, 9.3], at=[0, 6.5, 0], bevel=0.5),
        ],
        base="rear wall",
        c="photo",
        src="RI+RG",
        tol=0.7,
    ),
    look=dict(type="panel"),
    material="black plastic",
    colour="#151413",
    finish="satin, letters white, dust in the edges",
    detail=[
        "Upper plate with FUSE, lower bar with PRESS and two small arrows; for a 3AG fuse.",
        "Older units show a white line between both.",
    ],
    refs=[
        ("RI", "close"),
        ("RG", "side visible"),
        ("S3945", "another unit"),
        ("S4232", "serial 375, straight on"),
        ("MSPEC4", "fuse type 3AG"),
    ],
    build=["Block with a rim, two plates in it, white words."],
)
P.part(
    "voltage_switch",
    "Voltage selector slide switch behind a window",
    "switch",
    dict(w=r_(12.8, "window", 0.4), hgt=r_(5.9, "window", 0.3), h=est(0.4, "level with the wall or just below", 0.4)),
    dims=dict(slider_w=r_(7.4, "black slider at the left stop", 0.5), rivets_apart=r_(29.1, "", 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[13.4, 6.4, 0.3]), dict(box=[7.4, 5.6, 0.7], at=[-1.6, 0, 0], colour="#0c0c0c")],
        base="inside the window",
        c="photo",
        src="RG+RI",
        tol=0.5,
    ),
    look=dict(type="switch", style="slide"),
    material="black plastic",
    colour="#1c1a19",
    finish="satin",
    motion=dict(kind="slide", travel_mm=est(4, "usual", 1), positions=["115", "230"]),
    detail=["Shows 115 in white, turned by 90 degrees, right of the slider."],
    refs=[("RG", "whole window"), ("RI", "close"), ("S4232", "serial 375"), ("MSPEC4", "selectable on the rear")],
    build=["Dark window, slider, white figures."],
)
P.part(
    "label_plate",
    "Serial label: white sticker on a black frame",
    "label",
    dict(w=r_(39.0, "white sticker", 0.4), d=r_(25.5, "", 0.4), hgt=r_(25.5, "", 0.4), h=est(0.15, "paper label", 0.1)),
    dims=dict(corner_r=r_(2.2, "", 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 0.15]], w=39.0, d=25.5, r=2.2)],
        base="rear wall",
        c="photo",
        src="RI",
        tol=0.4,
    ),
    look=dict(type="label"),
    material="white plastic film",
    colour="#dcd8d6",
    finish="satin, slightly yellowed",
    detail=[
        "A round grey inspection stamp of 9.5 mm sits at its upper right.",
        "Lies in a printed black frame. Words are in the printing list; use an invented serial number.",
        "Early units carry a dark metal plate of 43 x 25 mm here (S4232).",
    ],
    refs=[("RI", "close"), ("RG", "whole"), ("S4232", "the older plate")],
    build=["Thin sticker with round corners."],
)
P.part(
    "cord_grip",
    "Cord grip (strain relief), black",
    "other",
    dict(dia=r_(17.2, "at the wall", 0.5), h=r_(6.2, "rim of the mouth", 1.2)),
    dims=dict(rim_h=r_(4.0, "straight side", 1.0), mouth_dia=r_(10.4, "opening round the cable", 0.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=circle(8.6, n=16), h=4.0),
            dict(rz=[[0, 3.9], [8.4, 3.9], [7.3, 5.4], [5.6, 6.2], [5.2, 6.0], [5.2, 4.4], [0, 4.4]]),
        ],
        base="rear wall",
        c="photo",
        src="RI+RG",
        tol=1.0,
    ),
    look=dict(type="cable"),
    material="black nylon",
    colour="#131313",
    finish="glossy, with moulded letters and two seams on its sloping sides",
    detail=[
        "Round at the wall, its sloping sides are broken into broad flats.",
        "The cable fills the mouth loosely and bends down at once.",
    ],
    refs=[("RI", "from the front"), ("RG", "from the right"), ("S3945", "another unit"), ("S4232", "serial 375")],
    build=["Round flange, sloping flats up to the mouth, cable comes out of the middle."],
)
P.part(
    "power_cord",
    "Captive power cord",
    "other",
    dict(dia=r_(8.5, "round black cable", 1.0), h=r_(60.0, "only the first bow is drawn", 20)),
    dims=dict(length=pub(1500, "MSPEC4", "about 1.5 m, three wires, US earthed plug")),
    profile=dict(
        kind="solids",
        solids=[dict(path=[[0, 0, 4], [0, 1, 11], [0, 4.5, 20], [0, 9, 28], [0, 12, 38], [0, 12.6, 52], [0, 12.6, 66]], dia=8.5)],
        base="rear wall",
        c="photo",
        src="RI+RG",
        tol=8,
    ),
    look=dict(type="cable"),
    material="rubber or PVC",
    colour="#161616",
    finish="satin black",
    detail=["Loose cable: here it bends down to the desk and away from the unit; let it lie as the scene needs."],
    refs=[("RG", "bow to the right"), ("RH", "coil"), ("S2590", "another unit"), ("MSPEC4", "captive, 1.5 m")],
    build=["Tube along a curve."],
)
P.part(
    "ground_post",
    "Ground terminal: long hex post",
    "terminal",
    dict(dia=r_(7.3, "corner to corner", 0.4), h=r_(19.0, "from two readings, 16 and 19 to 20", 2)),
    dims=dict(
        across_flats=r_(6.35, "1/4 in", 0.4),
        hole_dia=r_(3.6, "threaded hole in its end", 0.4),
        rim=r_(5.6, "bright turned ring round the hole", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[8.4, 0.8]),
            dict(xy=hexa(6.35, 30), h=18.2, at=[0, 0, 0.8]),
            dict(cyl=[3.6, 3], at=[0, 0, 16.2], cut=True),
            dict(cyl=[3.6, 0.2], at=[0, 0, 16.2], colour="#0b0a08"),
        ],
        base="rear wall",
        c="photo",
        src="RH",
        tol=1.5,
    ),
    look=dict(type="terminal"),
    material="metal, nickel plated",
    colour="#b3ada0",
    finish="bright, brushed along its length",
    detail=["On this unit the post stands without its screw; other units have a knurled or a black screw in its end (S3148)."],
    refs=[("RH", "from the left"), ("S2647", "another unit"), ("S3155", "another unit"), ("S3148", "with a black screw")],
    build=["Hex bar with a hole in its end, thin washer below."],
)

# ---- 4. places --------------------------------------------------------------------------------------------------------------
P.place("chassis", "body", Wf / 2, CDf / 2, Z0)
P.place("top_cover", "cover.top", Wf / 2, CDf - 90.5, Z0 + CHf)
P.place("bottom_cover", "cover.bottom", Wf / 2, CDf - 90.5, Z0 - 0.9)
P.place("front_panel", "front.panel", Wf / 2, CDf, Hf / 2, face="front")
P.place("rear_wall", "rear.wall", Wf / 2, s_, Z0 + CHf / 2, face="rear")
CS = [(87.5, 9.8), (239.5, 9.8), (391.5, 9.8), (28.5, 44.3), (453.9, 44.3), (28.5, 152.0), (453.9, 152.0)]
for i, (x, y) in enumerate(CS):
    P.place(
        "cover_screw",
        f"cover.screw_{i + 1}",
        photo(x, "FE+FT", "head", 1.5),
        photo(y, "FE+FT", "head", 2),
        Z0 + CHf + 0.9,
        parent="cover.top",
        face="top",
        rot=(20, 75, 130, 60, 15, 100, 35)[i],
    )
    P.place(
        "cover_screw",
        f"cover.screw_below_{i + 1}",
        est(x, "taken over from the top cover", 5),
        est(y, "taken over from the top cover", 5),
        Z0 - 0.9,
        parent="cover.bottom",
        face="bottom",
    )
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "panel_screw", f"front.screw_{i + 1}", f_(x, "head", 0.3), Df, f_(fz(y), "head", 0.3), face="front", parent="front.panel"
    )
for i, (x, y) in enumerate(
    [
        (30.0, 29.8),
        (30.2, 103.0),
        (68.4, 102.8),
        (145.3, 8.9),
        (182.7, 8.5),
        (144.6, 59.0),
        (181.8, 58.6),
        (327.3, 9.4),
        (407.6, 10.3),
        (327.2, 86.5),
        (407.5, 86.9),
    ]
):
    P.place(
        "rear_screw",
        f"rear.screw_{i + 1}",
        r_(rx(x), "foot of the head", 0.6),
        0.0,
        r_(rz_(y), "foot of the head", 0.6),
        face="rear",
        parent="rear.wall",
    )
for i, (x, y) in enumerate([(79.3, 106.6), (295.6, 107.4)]):
    P.place(
        "star_screw",
        f"rear.star_screw_{i + 1}",
        r_(rx(x), "foot of the head", 0.6),
        0.0,
        r_(rz_(y), "foot of the head", 0.6),
        face="rear",
        parent="rear.wall",
    )
for i, (x, y) in enumerate(
    [
        (6.3, 12.8),
        (35.4, 12.9),
        (83.0, 15.1),
        (109.8, 15.2),
        (70.2, 45.4),
        (96.8, 45.6),
        (82.9, 55.8),
        (109.3, 56.1),
        (69.9, 85.6),
        (96.6, 85.5),
    ]
):
    P.place(
        "rivet", f"rear.rivet_{i + 1}", r_(rx(x), "middle", 0.3), 0.0, r_(rz_(y), "middle", 0.3), face="rear", parent="rear.wall"
    )
for side, x, y in (("left", X0, 9.5), ("left", X0, 90.0), ("right", Wf - X0, 9.5), ("right", Wf - X0, 90.0)):
    P.place(
        "rear_screw",
        f"end.{side}_{'rear' if y < 50 else 'middle'}",
        x,
        (
            photo(y, "S3154+S4231", "seen at a flat angle", 4)
            if side == "left" and y < 50
            else est(y, "seen at a flat angle; the right end is taken as the mirror of the left", 15)
        ),
        photo(22.8, "S3154+S4231", "", 4),
        face=side,
        parent="body",
    )
for n, x, y in (("tape_l", 76.4, 29.95), ("tape_r", 103.1, 30.1), ("loop_l", 76.4, 70.9), ("loop_r", 102.9, 71.1)):
    P.place("rca_plate", f"rear.{n}_plate", r_(rx(x), "slot", 0.3), 2.3, r_(rz_(y), "slot", 0.3), face="rear", parent="rear.wall")
P.place(
    "socket_board",
    "rear.input_board",
    r_(rx(367.65), "middle of the slots", 1),
    7.0,
    r_(rz_(48.5), "middle of both rows", 1),
    face="rear",
    parent="rear.wall",
)
P.place(
    "label_plate", "rear.label", r_(rx(27.4), "middle", 0.4), 0.0, r_(rz_(78.75), "middle", 0.4), face="rear", parent="rear.wall"
)
P.place(
    "fuse_holder",
    "rear.fuse",
    r_(rx(53.9), "at the wall", 0.4),
    0.0,
    r_(rz_(13.2), "at the wall", 0.4),
    face="rear",
    parent="rear.wall",
)
P.place(
    "cord_grip",
    "rear.cord_grip",
    r_(rx(52.7), "at the wall", 0.6),
    0.0,
    r_(rz_(103.6), "at the wall", 0.8),
    face="rear",
    parent="rear.wall",
)
P.place(
    "power_cord",
    "rear.cord",
    r_(rx(52.7), "at the wall", 0.6),
    0.0,
    r_(rz_(103.6), "at the wall", 0.8),
    face="rear",
    parent="rear.wall",
    note="loose cable, only its first bow",
)
for n, x, y in CAPS:
    P.place(
        "hole_cover", f"rear.cover_{n}", r_(rx(x), "middle", 0.4), 0.0, r_(rz_(y), "middle", 0.4), face="rear", parent="rear.wall"
    )
for n, x in (("l", 76.4), ("r", 102.9)):
    P.place(
        "loop_jumper", f"rear.loop_jumper_{n}", r_(rx(x), "", 0.6), 0.0, r_(rz_(71.0), "", 0.6), face="rear", parent="rear.wall"
    )
# controls on the front
CH_NAMES = ["PHONO 1", "PHONO 2", "AUX 1", "AUX 2", "AUX 3", "AUX 4/MIC"]
ax = lambda x, y, tol=0.5: (
    f_(x, "axis: caps in two to four solved pictures, columns made even", 0.4),
    f_(fz(y), "axis: caps in two to four solved pictures", tol),
)
for i, (x, n) in enumerate(zip(COLS, CH_NAMES)):
    P.put(
        "knob_level",
        f"ch{i + 1}.level",
        ax(x, LEVEL_Y),
        f"channel_{i + 1}",
        f"{n} level",
        face="front",
        label=n,
        manual_ref="figure 1-1",
    )
    P.put("knob_balance", f"ch{i + 1}.balance", ax(x, BAL_Y), f"channel_{i + 1}", f"{n} balance", face="front", label="L R")
for i, x in enumerate(COLS[2:]):
    P.put(
        "knob_select",
        f"ch{i + 3}.source",
        ax(x, SRC_Y),
        f"channel_{i + 3}",
        f"AUX {i + 1} source: {'MIC' if i == 3 else 'PREAMP'}, A to E",
        face="front",
        label="AUX",
    )
P.put(
    "knob_select_hp",
    "phones.source",
    ax(KX, SRC_Y),
    "headphone",
    "Headphone source: PHONO 1, 2, AUX 1 to 4",
    face="front",
    label="HEADPHONE",
)
P.put("knob_level", "phones.level", ax(KX, 105.5), "headphone", "Headphone level", face="front", label="LEVEL")
P.put(
    "toggle_cue",
    "phones.cue_pgm",
    (f_(TOG[0], "nut", 0.4), f_(fz(TOG[1]), "nut", 0.4)),
    "headphone",
    "Headphone CUE / PGM",
    face="front",
    label="CUE",
)
P.put("knob_level", "master.booth", ax(392.5, 37.8), "master", "Booth level", face="front", label="BOOTH")
P.put("knob_level", "master.house", ax(392.5, 99.9), "master", "House level", face="front", label="HOUSE")
for n, y, lab in (("treble_l", 21.4, "TREBLE"), ("bass_l", 41.9, "BASS"), ("treble_r", 66.4, "TREBLE"), ("bass_r", 86.9, "BASS")):
    P.put(
        "knob_tone",
        f"tone.{n}",
        ax(435.2, y),
        "tone",
        f"{lab.title()} {'left' if n[-1] == 'l' else 'right'}",
        face="front",
        label=lab,
    )
P.put("phones_jack", "phones.jack", (f_(JACK[0], "nut", 0.4), f_(fz(JACK[1]), "nut", 0.4)), "headphone", "Phones", face="front")
P.put("led_power", "power.led", (f_(LED[0], "ring", 0.3), f_(fz(LED[1]), "ring", 0.3)), "power", "Power on", face="front")
# sockets on the rear
rr = lambda x, y, t=0.5: (r_(rx(x), "middle at the wall", t), r_(rz_(y), "middle at the wall", t))
HALF = 5.8
for n, x, y in (("tape_l", 76.4, 29.95), ("tape_r", 103.1, 30.1)):
    for k, s in ((1, -1), (2, 1)):
        P.put(
            "rca_pair",
            f"rear.{n}_{k}",
            rr(x, y + s * HALF),
            "rear",
            f"TAPE OUT {k} {n[-1].upper()}",
            face="rear",
            label="TAPE OUT",
        )
for n, x, y in (("loop_l", 76.4, 70.9), ("loop_r", 102.9, 71.1)):
    for k, s in (("out", -1), ("in", 1)):
        P.put(
            "rca_pair",
            f"rear.{n}_{k}",
            rr(x, y + s * HALF),
            "rear",
            f"EFFECTS LOOP {k.upper()} {n[-1].upper()}",
            face="rear",
            label=k.upper(),
        )
for i, x in enumerate(RCA_IN):
    for s, lr in ((-1, "L"), (1, "R")):
        P.put(
            "rca_input",
            f"rear.aux_{'edcba'[i]}_{lr.lower()}",
            rr(x, 29.1 + s * HALF),
            "rear",
            f"AUX {'EDCBA'[i]} in {lr}",
            face="rear",
            label="EDCBA"[i],
        )
        nm = ("AUX 3", "AUX 2", "AUX 1", "PHONO 2", "PHONO 1")[i]
        P.put(
            "rca_input",
            f"rear.{nm.lower().replace(' ', '_')}_{lr.lower()}",
            rr(x, 67.0 + s * HALF),
            "rear",
            f"{nm} in {lr}",
            face="rear",
            label=nm[-1],
        )
for n, x, y in (("booth_l", 126.0, 13.4), ("booth_r", 163.8, 13.4), ("house_l_rca", 126.2, 54.0), ("house_r_rca", 164.3, 54.0)):
    P.put(
        "rca_single",
        f"rear.{n}",
        rr(x, y, 1.0),
        "rear",
        n.replace("_", " ").upper().replace(" RCA", ", RCA"),
        face="rear",
        label="BOOTH" if "booth" in n else "HOUSE",
    )
P.put("xlr_male", "rear.house_l", rr(126.0, 82.0), "rear", "HOUSE L, XLR", face="rear", label="HOUSE")
P.put("xlr_male", "rear.house_r", rr(163.9, 82.2), "rear", "HOUSE R, XLR", face="rear", label="HOUSE")
P.put("mono_jack", "rear.mono", rr(145.2, 81.4), "rear", "MONO out", face="rear", label="MONO")
P.put("xlr_female", "rear.aux4_mic", rr(241.7, 82.0), "rear", "AUX 4 / MIC in", face="rear", label="AUX 4/MIC")
P.put("voltage_switch", "rear.voltage", rr(21.15, 12.6), "rear", "Voltage selector 115 / 230", face="rear")
P.put("ground_post", "rear.ground", rr(408.0, 47.9, 1.0), "rear", "Ground terminal", face="rear")

# ---- 5. printing ------------------------------------------------------------------------------------------------------------
LW = 0.7  # strokes measure 0.75 on the photos with their blur
for i, v in read("words3.json").items():
    x0, y0, x1, y1 = v["box"]
    P.text(
        v["text"],
        [round(x0, 2), fz(y1), round(x1, 2), fz(y0)],
        {"A": "FA", "B": "FB", "C": "FC", "D": "FD", "E": "FE"}[v["flat"]],
        face="front",
        color=WHITE,
    )


def path(pts, src, title=None):
    pts = [[round(x, 2), fz(y)] for x, y in pts]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    kind = "printed_line" if len(pts) == 2 else "printed_path"
    P.print(
        kind,
        [round(min(xs) - LW / 2, 2), round(min(ys) - LW / 2, 2), round(max(xs) + LW / 2, 2), round(max(ys) + LW / 2, 2)],
        src,
        face="front",
        points=pts,
        line_mm=LW,
        color=WHITE,
        **(dict(title=title) if title else {}),
    )


def bend(cx, cy, r, a0, a1, n=6):
    """points of a corner, clock angles seen from the front"""
    return [
        (cx + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), cy - r * math.cos(math.radians(a0 + (a1 - a0) * i / n)))
        for i in range(n + 1)
    ]


L = {k: v[0] for k, v in read("lines.json").items() if v}
path([(126.5, 11.1)] + bend(128.7, 7.9, 2.2, -90, 0) + [(205.6, 6.05)], "FB+FC", "SOURCE bracket, left half")
path([(228.2, 6.35), (304.1, 6.75)] + bend(304.1, 8.95, 2.2, 0, 90) + [(306.3, 12.2)], "FC+FD", "SOURCE bracket, right half")
path([(58.1, 56.4)] + bend(60.3, 53.2, 2.2, -90, 0) + [(168.15, 51.5)], "FB", "BALANCE bracket, left half")
path([(195.2, 51.75), (303.9, 52.2)] + bend(303.9, 54.4, 2.2, 0, 90) + [(306.1, 57.65)], "FC+FD", "BALANCE bracket, right half")
for i in range(1, 5):
    s, src = f"s{i}_", "FB" if i == 1 else "FC"
    kx, xv, yt, xt = COLS[i + 1], (L[s + "v"][0] + L[s + "w"][0]) / 2, L[s + "t"][1], L[s + "t"][2]
    path([(L[s + "v"][0], L[s + "v"][3])] + bend(L[s + "v"][0] + 2.2, yt + 2.2, 2.2, -90, 0) + [(xt, yt)], src)
    path(
        [(L[s + "w"][0], L[s + "w"][1])]
        + bend(L[s + "w"][0] + 2.2, L[s + "b"][1] - 2.2, 2.2, -90, -180)
        + [(L[s + "b"][2], L[s + "b"][1])],
        src,
    )
    p = L[s + "P"]
    path([(p[0], p[1]), (p[2] - 0.2, p[3]), (p[2] - 0.2, p[3] + 8.0)], src)
    for l, bx, ex, ey in (("A", L[s + "E"][2] - 0.1, 3.0, 5.3), ("B", L[s + "D"][2] + 0.1, 4.0, 2.3)):
        q = L[s + l]
        path([(q[0], q[1]), (bx, q[3]), (bx + ex, q[3] + ey)], src)
    q = L[s + "C"]
    path([(q[0], q[1]), (kx - 5.3, q[3])], src)
    q = L[s + "D"]
    path([(q[0], q[1]), (q[2], q[3]), (q[2] + 4.0, q[3] - 2.3)], src)
    q, q2 = L[s + "E"], L[s + "E2"]
    path([(q[0], q[1]), (q[2] - 0.15, q[3]), (q[2] + 2.9, q[3] - 5.2)], src)
for i, x in enumerate(COLS):
    cy, r = (66.5, 66.5, 66.8, 66.95, 67.2, 67.4)[i], 10.1
    cx = (70.7, 115.1, 159.8, 204.0, 248.3, 292.4)[i]
    path(bend(cx, cy, r, -87, 87, 24), "FB" if i < 3 else "FC", f"balance arc {CH_NAMES[i]}")
    for s in (-1, 1):
        hx = cx + s * r
        P.print(
            "printed_icon",
            [round(hx - 1.1, 2), fz(cy + 1.0), round(hx + 1.1, 2), fz(cy - 1.1)],
            "FB+FC+ISO",
            face="front",
            icon="arrowhead",
            outline=[
                [round(hx - 1.1, 2), fz(cy - 1.1)],
                [round(hx + 1.1, 2), fz(cy - 1.1)],
                [round(hx - 0.1 * s, 2), fz(cy + 1.0)],
            ],
            color=WHITE,
        )
path(
    [(322.7, 5.48), (312.3, 5.45)]
    + bend(312.3, 7.65, 2.2, 0, -90)
    + [(310.05, 65.2)]
    + bend(311.7, 65.2, 1.65, -90, -180, 4)
    + [(318.4, 66.9)]
    + bend(318.4, 68.5, 1.6, 0, 90, 4)
    + [(319.9, 126.0)]
    + bend(321.6, 126.0, 1.7, -90, -180, 4)
    + [(367.4, 127.75)]
    + bend(367.4, 126.15, 1.6, 180, 90, 4)
    + [(369.4, 6.9)]
    + bend(367.8, 6.9, 1.6, 90, 0, 4)
    + [(354.65, 5.3)],
    "FD",
    "HEADPHONE frame",
)
path([(381.8, 5.4), (371.0, 5.35)] + bend(371.0, 6.95, 1.6, 0, -90, 4), "FD")
path(
    [(405.7, 5.43), (414.2, 5.5)]
    + bend(414.2, 6.5, 1.0, 0, 90, 3)
    + [(414.8, 126.9)]
    + bend(413.8, 126.9, 1.0, 90, 180, 3)
    + [(370.6, 127.85)]
    + bend(370.6, 126.25, 1.6, 180, 270, 4),
    "FD",
    "MASTER frame",
)
for pts in (
    [(331.1, 17.0), (341.0, 17.0), (343.3, 25.0)],
    [(330.8, 23.5), (336.0, 23.5), (340.2, 28.0)],
    [(330.6, 29.65), (334.5, 29.65), (339.0, 31.0)],
    [(330.7, 36.1), (334.3, 36.1), (339.0, 34.8)],
    [(330.8, 42.75), (335.0, 42.8), (340.0, 38.0)],
    [(330.8, 49.3), (340.9, 49.35), (343.4, 39.5)],
):
    path(pts, "FD+FA")
for t, v, w, b in (("tL_t", "tL_v", "tL_w", "tL_b"), ("tR_t", "tR_v", "tR_w", "tR_b")):
    x = (L[v][0] + L[w][0]) / 2
    path([(L[t][2], L[t][3])] + bend(x + 2.2, L[t][1] + 2.2, 2.2, 0, -90) + [(x, L[v][3])], "FD")
    path([(x, L[w][1])] + bend(x + 2.2, L[b][1] - 2.2, 2.2, -90, -180) + [(L[b][2], L[b][3])], "FD")
P.brand([57.8, fz(23.0), 77.0, fz(13.4)], "FB", "maker logo, white outline letters", face="front")
INK = "#1b1a18"
for t, k, x0, y0, x1, y1 in read("rwords.json"):
    P.text(
        t,
        [rx(x1), rz_(y1), rx(x0), rz_(y0)],
        {"G": "RG", "H": "RH", "I": "RI"}[k],
        face="rear",
        color=INK,
        **(dict(level=0.16) if t.split()[0] in ("MANUFACTURED", "HARMAN", "SERIAL", "MODEL") else {}),
    )


def rpath(pts, src, lw=0.35):
    pts = [[rx(x), rz_(y)] for x, y in pts]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_line" if len(pts) == 2 else "printed_path",
        [round(min(xs) - lw / 2, 2), round(min(ys) - lw / 2, 2), round(max(xs) + lw / 2, 2), round(max(ys) + lw / 2, 2)],
        src,
        face="rear",
        points=pts,
        line_mm=lw,
        color=INK,
    )


for x0, x1, y in ((82.8, 86.5, 24.9), (91.0, 96.7, 24.9), (82.8, 86.5, 36.9), (91.5, 96.7, 36.9)):
    rpath([(x0, y), (x1, y)], "RI+RG", 0.3)
rpath([(118.4, 15.7)] + bend(124.2, 23.2, 5.8, -90, -180) + [(135.0, 29.0)], "RI")
rpath([(155.3, 29.2), (166.5, 29.2)] + bend(166.5, 23.6, 5.6, 180, 90) + [(172.1, 15.6)], "RI+RG")
rpath([(108.6, 92.7)] + bend(114.4, 101.9, 5.8, -90, -180) + [(135.7, 107.7)], "RI")
rpath([(155.3, 107.7), (176.3, 107.6)] + bend(176.3, 101.9, 5.6, 180, 90) + [(181.9, 93.0)], "RI+RG")
rpath([(126.4, 60.8), (126.4, 64.6)], "RI")
rpath([(164.7, 60.2), (164.7, 64.0)], "RI")
rpath([(300.3, 18.3)] + bend(306.2, 13.0, 5.9, -90, 0) + [(360.2, 7.0)], "RH")
rpath([(373.7, 6.7), (429.2, 6.0)] + bend(429.2, 12.0, 6.0, 0, 90) + [(435.1, 16.8)], "RH")
rpath([(302.1, 87.2), (302.4, 89.2)] + bend(308.0, 88.2, 5.6, -100, -180) + [(335.4, 93.8)], "RH")
rpath(
    [
        (348.2, 93.7),
        (376.5, 93.8),
        (379.3, 93.2),
        (381.3, 91.7),
        (382.4, 89.4),
        (382.6, 86.5),
        (382.9, 89.4),
        (384.1, 91.7),
        (386.2, 93.1),
        (388.8, 93.6),
        (398.8, 93.5),
    ],
    "RH",
)
rpath([(421.2, 93.2), (430.2, 93.1), (433.3, 92.3), (435.5, 90.2), (436.5, 86.4)], "RH")
for y0, y1 in ((24.4, 23.1), (35.6, 34.3), (61.7, 60.9), (72.8, 71.8)):
    for a, b in zip(RCA_IN[:-1], RCA_IN[1:]):
        q = lambda x: y0 + (y1 - y0) * (x - RCA_IN[0]) / (RCA_IN[-1] - RCA_IN[0])
        rpath([(a + 6.35, q(a)), (b - 6.35, q(b))], "RH", 0.3)
P.print(
    "printed_frame",
    [rx(51.9), rz_(57.9), rx(4.4), rz_(36.9)],
    "RG+RI",
    face="rear",
    line_mm=0.4,
    corner_r=0.1,
    color=INK,
    title="POWER REQUIREMENTS",
)
P.print(
    "printed_frame",
    [rx(48.9), rz_(91.9), rx(6.5), rz_(65.0)],
    "RI",
    face="rear",
    line_mm=1.1,
    corner_r=0.1,
    color=INK,
    title="frame round the serial label",
)
P.print(
    "printed_frame",
    [rx(38.6), rz_(83.2), rx(21.1), rz_(79.2)],
    "RI",
    face="rear",
    line_mm=0.2,
    corner_r=0.1,
    color=INK,
    level=0.16,
)
P.text(
    "0000",
    [rx(30.2), rz_(78.6), rx(22.0), rz_(76.2)],
    "RI",
    face="rear",
    color=INK,
    level=0.16,
    note="place of the serial number, 4311 on the unit: use an invented number; plotter-like single stroke figures",
)
P.text("6-93", [rx(36.5), rz_(90.5), rx(30.7), rz_(88.7)], "RI", face="rear", color=INK, level=0.16)
P.text("HI", [rx(11.2), rz_(89.3), rx(9.5), rz_(87.9)], "RI", face="rear", color=INK, level=0.16)
P.text(
    "115",
    [rx(26.7), rz_(14.9), rx(24.7), rz_(10.9)],
    "RG",
    face="rear",
    color="#e6e4de",
    level=0.3,
    rot=90,
    note="turned: read from below upward; the figures are 2.0 mm high",
)
P.text("1620", [rx(30.7), rz_(82.6), rx(22.5), rz_(80.3)], "RI", face="rear", color=INK, level=0.16)
P.text("FUSE", [rx(55.2), rz_(10.7), rx(46.4), rz_(8.0)], "RI", face="rear", color="#d8d4c8", level=9.1)
P.text("PRESS", [rx(55.3), rz_(21.0), rx(46.4), rz_(19.2)], "RI", face="rear", color="#d8d4c8", level=9.4)
P.brand([rx(136.0), rz_(99.0), rx(131.0), rz_(94.0)], "RI", "socket maker's round logo on the XLR shell (twice)", face="rear")
P.brand([rx(240.5), rz_(99.5), rx(228.5), rz_(96.5)], "RH", "socket maker's raised name on the XLR shell", face="rear")

# ---- 6. proof and words -----------------------------------------------------------------------------------------------------
P.check("height of the panel (from five photos, width given)", 133.01, 133.35, "MSPEC", 1.0)
P.check("rack slots, left to right row", 465.05, 465.1, "RACK", 0.3)
P.check("rack slots, upper to lower", 57.0, 57.15, "RACK", 0.7)
P.check("depth behind the panel with the ground post", CDf + 19.0, 203.2, "MSPEC", 1.5)
for k, f in (("FT", "camT"), ("FE", "camE"), ("FA", "camA"), ("FB", "camB"), ("RG", "camG"), ("RI", "camI")):
    if os.path.exists(f"{WORK}/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
if os.path.exists(f"{WORK}/flat.json"):
    P.flat_file("FC", "work/flat.json", note="front view laid over the rectified photos of serial 4311")
P.gaps = [
    "No feet: none exist on a rack unit (no foot piece on purpose).",
    "The input socket board behind the rear slots has estimated outlines: only its dark surface shows through the slots.",
    "The right half of the rear (photo RH) shares only one readable word with the other rear photos, so it has no tested camera of its own: its places come from the joint fit of the three rear photos to the edges of the case.",
    "Bottom: no picture of the closed underside was found. IMG_0505, IMG_4250 and IMG_4257 show it with its cover off: a folded edge with screw holes, so the cover and its seven screws are taken over from the top.",
    "Left and right ends: no straight view; IMG_3154, IMG_3148 and IMG_4231 show the left end (seen from the front) at an angle: plain, two screws low down. The right end is taken as its mirror. No straight top view: the cover was measured from two solved photos.",
    "Depth: the manual says 203 mm behind the panel. The steel case itself measures 183.6 +- 2; the rest is the ground post and sockets at the rear. Front of panel to rear wall is therefore 186.8, not 206.",
    "No maker drawing with sizes exists in the manual; every place is measured on photos of one unit (serial 4311). Rear places are good to about 0.5 mm, in the middle of the rear (x 260 to 300) to 1.0 mm, because the two rear photos hardly overlap there.",
    "Knob axes sit 0.6 to 1.2 mm above the centres of the printed scales on this unit; the printing itself leans by about 1 mm from left to right (SOURCE and BALANCE rows). Other units are level: production spread of the silk screen.",
    "Hidden parts of the leader lines under the selector knobs were completed from the remanufactured panel (ISO), which has the same layout.",
    "Inside (main board, two phono cards, mic card, two output transformers, mains transformer, controls) is seen on many photos but not measured: nothing of it shows on the closed unit.",
    "The two LOOP OUT sockets are hidden behind their jumper plugs, as on the unit. Words on the serial label, fuse holder and voltage switch stand on those pieces (level = mm above the wall), not on the wall.",
    "Rib counts of the knobs are +-1. Knob maker and set screws are not known.",
    "Reverb, eBay, Picclick and Worthpoint listings of further units turned the tool away; only their links are kept.",
    "The later Soundcraft / UREI 1620LE has other knobs, sockets and case: its papers were not used for any number.",
]
P.brief = dict(
    summary="Black 19 inch, 3 unit rack mixer: a brushed black panel with 24 fluted knobs with bright spun caps and white lettering, in front of a plain plated steel box.",
    orientation="Stands upright: the control panel is the front face (knob axes point to the viewer), the sockets are on the rear face, the steel cover is on top. For use as a table mixer turn the whole assembly 90 degrees backward so that the panel looks up.",
    start_from="No measured unit shares its shapes; the way of placing everything on front and rear faces is the same as on rack effect units.",
    new_shapes=[
        "fluted knob with a proud spun aluminium cap and a side pointer, in three sizes",
        "slots with stacked RCA pairs",
        "RCA jumper cables",
        "round hole covers",
        "fuse holder with press bar",
    ],
    variants=[
        "Early units (serial 375, stamped May 1983): dark metal serial plate, tin RCA sockets with red inserts, black moulded loop bridges.",
        "Late units (serial 4311 of June 1993, measured): white Harman sticker, gold input sockets with white inserts, cable jumpers.",
        "Repaired units often carry new gold sockets with red and white inserts and green XLR inserts: not original.",
    ],
    pose="Level pointers rest at 1, source selectors at PREAMP / MIC, headphone selector at PHONO 1, balance and tone marks up, toggle at PGM (down), LED off.",
)
P.play = [
    "PHONO 1, PHONO 2, AUX 1 to 4 level knobs: turn from 1 to 10.",
    "BALANCE knobs: left / right of each channel.",
    "SOURCE selectors: preamp (or mic) and line sources A to E for AUX 1 to 4.",
    "HEADPHONE selector picks the input to hear before its level knob; CUE / PGM toggle switches between it and the mix; LEVEL sets the volume.",
    "BOOTH and HOUSE: output levels.",
    "TREBLE and BASS, left and right apart, work on house, booth, headphone and mono, not on tape out.",
    "LED lights when mains power is on; the unit has no power switch.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
