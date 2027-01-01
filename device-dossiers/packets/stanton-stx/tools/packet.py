"""STX packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

Numbers: pub = stated by the maker, drw = read off the maker's to-scale drawings in the user guide, photo = measured on a picture
(pictures 00001 to 00005 are the maker's own, B01 to B18 are photos of a real unit). Where drawing and real unit differ, the real unit
is used and the note says so. The arm is the same moulding as on the PT01 Scratch; every piece of it was compared on photos of the STX.
"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "stanton-stx"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- sources ---------------------------------------------------------------------------------------------------------------
M = "manual/STX_-_User_Guide_-_v1.1.pdf"
for k, n, t in (
    ("M3", 3, "box contents and quick start"),
    ("M4", 4, "true-to-scale top view with every control"),
    ("M5", 5, "what the controls do"),
    ("M6", 6, "true-to-scale view of the socket side, batteries, turning the fader"),
    ("M7", 7, "specifications"),
):
    P.source(
        k, M, page=n, title=f"User guide v1.1, p.{n}: {t}", tag="drw" if n in (4, 6) else None, tol=0.15 if n in (4, 6) else None
    )
for i, t in enumerate(
    (
        "straight from above without lid",
        "closed lid from above",
        "socket side, straight",
        "right side with the handle, straight",
        "unit standing on its lid",
    ),
    1,
):
    P.source(f"DJ{i}", f"com_Stanton-STX-TT-Portable-Scratch-Turntable0000{i}.jpg", title=f"Maker picture, {t}, 2500 px")
for i, f, t in (
    (1, "Test_Review-59390", "whole open unit from the front right"),
    (2, "Seitlich-59399", "open unit at an angle"),
    (4, "Verpackt-59432", "unit packed in its box with the stickers"),
    (5, "Top-59429", "open unit straight from above"),
    (6, "Seite-59408", "right side from a low angle: handle bar, knobs"),
    (7, "Start-59402", "start panel and front latch slot"),
    (8, "Crossfader-59426", "fader plate"),
    (9, "Pitch-59396", "blue strip: pitch slider, switches, knobs"),
    (10, "Tonarm-59405", "tonearm in its rest, speaker grille, rear latch slot"),
    (11, "Back-59384", "socket side with the deep recess, tonearm"),
    (12, "Griff-59414", "closed unit from below at an angle"),
    (13, "Lieferumfang-59393", "supplied items"),
    (14, "mit_Deckel-59423", "closed unit with lid, latch and lid feet"),
    (15, "Bluetooth_USB-59417", "rear right corner, head with stylus guard"),
    (16, "Anschluesse-59411", "socket panel"),
    (17, "Crossfader_Praxis-59420", "fader in use"),
    (18, "Tonabnehmer-59435", "head and cartridge from the side"),
):
    P.source(f"B{i:02d}", f"bonedo_{i:02d}_Stanton_STX_{f}.jpg", title=f"Real photo, {t}")
P.source("TOP", "nitrocdn_stanton-top.jpg", title="Maker picture, straight from above, upright, 1208 px")
P.source("USE", "pcdn_StantonSTX-with-Tablebeats-scaled.jpg", title="Real photo, unit in use from above, 2560 px")
P.source("C2", "co_Stanton_STX-carrousel-_02.jpg", title="Real photo, pitch slider close up")
P.source("C3", "co_Stanton_STX-carrousel-_03.jpg", title="Real photo, speed and pitch switches close up")

# ---- numbers with their source --------------------------------------------------------------------------------------------------
m4 = lambda v, how=None, tol=0.15: drw(v, "M4", how, tol)
r6 = lambda v, how=None, tol=0.15: drw(v, "M6", how, tol)
ph = lambda v, src, how=None, tol=0.5: photo(v, src, how, tol)
bo = lambda v, how="photo from below, camera solved on the case", tol=1.5: photo(v, "B12", how, tol)
cl = lambda v, how="photo of the closed unit, camera solved on the case", tol=0.8: photo(v, "B14", how, tol)
sis = lambda v, src="B10+B18", how="same moulding as the PT01 Scratch; compared on these photos", tol=0.5: photo(v, src, how, tol)

# ---- small shapes ----------------------------------------------------------------------------------------------------------------
R3 = lambda L: [[round(float(a), 3) for a in q] for q in L]
rad = math.radians


def arc(cx, cy, r, a0, a1, n=8, ry=None):
    return [
        [cx + r * math.cos(rad(a0 + (a1 - a0) * k / n)), cy + (ry or r) * math.sin(rad(a0 + (a1 - a0) * k / n))]
        for k in range(n + 1)
    ]


def rr(w, d, r, cx=0.0, cy=0.0, n=6):
    a, b = w / 2 - r, d / 2 - r
    return R3(
        arc(cx + a, cy + b, r, 0, 90, n)
        + arc(cx - a, cy + b, r, 90, 180, n)
        + arc(cx - a, cy - b, r, 180, 270, n)
        + arc(cx + a, cy - b, r, 270, 360, n)
    )


disc = lambda dia, cx=0.0, cy=0.0, n=40: R3(arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1))
move = lambda L, dx, dy: R3([[a + dx, b + dy] for a, b in L])
arch = lambda w, h, x=0.0: R3([[x - w / 2, 0], [x + w / 2, 0]] + arc(x, h - w / 2, w / 2, 0, 180, 14))
sol = lambda L, c, src, tol=0.3, **k: dict(kind="solids", solids=L, c=c, src=src, tol=tol, **k)
cut = lambda **k: dict(cut=True, **k)
cross = lambda w, t, h, z: [cut(box=[w, t, h], at=[0, 0, z]), cut(box=[t, w, h], at=[0, 0, z])]
W_, C = 330.2, 165.1  # width = depth; middle of the case in plan
A = lambda x, y, z=0.0: [round(x - C, 3), round(y - C, 3), round(z, 3)]
XY = lambda L: move(L, -C, -C)


def quarter(r):  # one side of the square, turned round it four times
    out = []
    for k in range(4):
        out += [
            [
                (x - C) * math.cos(k * math.pi / 2) - (y - C) * math.sin(k * math.pi / 2) + C,
                (x - C) * math.sin(k * math.pi / 2) + (y - C) * math.cos(k * math.pi / 2) + C,
            ]
            for x, y in r
        ]
    return out


def line(i, r, a=(89.0, 110.35)):
    """outline of the case, i mm further in, corner radius r: a square with a wide shallow notch in the middle of all four sides"""
    return quarter(arc(i + r, i + r, r, 180, 270, 8) + [[a[0], i], [a[1], 14.9 + i], [W_ - a[1], 14.9 + i], [W_ - a[0], i]])


# ---- body ------------------------------------------------------------------------------------------------------------------------
W, D = pub(330.2, "M7"), pub(330.2, "M7")
H = r6(52.04, "face plate above the desk")
FOOT = r6(1.51, "underside of the case above the desk")
P.identity = dict(
    brand="Stanton",
    model="STX",
    maker="Stanton DJ (inMusic Brands)",
    category="turntable",
    decks=1,
    mixer_channels=0,
    status="on sale since 2021",
    naming='Show as "in the style of a portable scratch turntable"; never as the maker\'s product.',
    colours=["black with blue strip, start panel, feet and handle bar"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=m4(13.3, "outer corners of the case"),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(101.6, "M7", "with the lid on"),
        height_without_lid_mm=pub(82.6, "M7"),
        weight_kg=pub(2.4, "M7"),
    ),
    measured=dict(
        notch_depth_mm=m4(14.9, "middle of all four sides"),
        notch_outer_w_mm=m4(151.8),
        notch_inner_w_mm=m4(109.1),
        seam_z_mm=r6(45.58, "groove between the lower and the upper half; it is 0.97 high"),
        highest_point_open_mm=r6(81.34, "finger lift of the head"),
        height_with_lid_mm=cl(101.6, "blue feet of the lid", 0.8),
    ),
    feet=dict(
        count=4,
        shape="flat blue rubber triangle with two equal sides of 40.8 mm; the square corner points to the corner of the case",
        corners_mm=[dict(x=x, y=y) for x in (31.2, 299.0) for y in (40.0, 290.0)],
    ),
    engine=dict(
        body_color="#2a2a2c",
        face_color="#2a2a2c",
        top_color="#343437",
        legend_color="#ececec",
        legend_dim_color="#b9b9ba",
        top_roughness=0.42,
        top_metalness=0.35,
    ),
)
P.materials = [
    dict(part="case, lid, arm", material="ABS (est)", finish="matt black, very fine grain", color="#29292b", src="B12+B14"),
    dict(
        part="face plate",
        material="aluminium sheet (est)",
        finish="black, brushed from front to rear, long fine lines",
        color="#343437",
        src="B15+B10",
    ),
    dict(
        part="blue strip and start panel",
        material="plastic film or plate (est)",
        finish="satin blue, white print",
        color="#1580d8",
        src="B09+B07",
    ),
    dict(
        part="feet, handle bar, latch knobs",
        material="rubber; anodised metal; plastic (est)",
        finish="satin blue",
        color="#1583d8",
        src="B12+B14",
    ),
    dict(part="slip mat", material="felt", finish="black, fibres visible, white print", color="#1b1b1c", src="B10+B05"),
    dict(part="two round fader plates", material="metal (est)", finish="smooth satin black", color="#2a2a2c", src="B08"),
]
P.specs = dict(
    speeds="33 1/3, 45, 78 rpm",
    pitch_range_pct="+-8, ultra pitch +-50",
    drive="belt (est, not stated)",
    crossfader="innoFADER Nano, plate can be turned; cut-in and curve knobs",
    cartridge="ceramic type with red stylus, CZ-800 family",
    recording="to a USB stick as .WAV",
    bluetooth="input for the speaker",
    power="USB-C 5 V 2 A, 4 h charge; two 3.7 V Li-ion 18650, one works and one is a spare",
    outputs="RCA line out, 6.35 mm and 3.5 mm headphones",
    input="3.5 mm stereo",
    weight_kg=2.4,
    screws="fader plate: 3.0 mm thread, #5 screwdriver",
)
P.io = [
    dict(panel="rear", what="power switch", count=1),
    dict(panel="rear", what="USB-C, charging", count=1),
    dict(panel="rear", what="line out RCA, red and white", count=2),
    dict(panel="rear", what="headphones 6.35 mm", count=1),
    dict(panel="rear", what="headphones 3.5 mm", count=1),
    dict(panel="rear", what="stereo input 3.5 mm", count=1),
    dict(panel="top", what="USB-A for recording, under a rubber cap", count=1),
]
P.check("depth of the top view, scaled by the published width", 330.14, 330.2, "M7", 0.5)
P.check("finger lift above the desk on the rear view, lid off", 81.34, 82.6, "M7", 2.0)
P.check("height with the lid, sum of lid and feet on the closed unit", 101.6, 101.6, "M7", 1.0)
P.check("hole of the 6.35 mm headphone socket", 6.33, 6.35, "M7", 1.0)
P.check("hole of the 3.5 mm headphone socket", 3.56, 3.5, "M7", 2.0)

# ---- case --------------------------------------------------------------------------------------------------------------------------
z1 = lambda z: round(z - 1.51, 3)
RUN, RISE = 17.12, 20.44
L_ = math.hypot(RUN, RISE)
CO, SI = RISE / L_, RUN / L_  # the lower chamfer: 17.12 in on 20.44 of height
EDGE = R3(
    [[x, v * CO] for x, v in ((-240, 0), (-76.1, 0), (-54.75, -14.9), (54.75, -14.9), (76.1, 0), (240, 0), (240, 70), (-240, 70))]
)


def chamfers():
    out = [
        cut(
            pts=EDGE,
            d=90,
            at=A(C + dx * (C - 11.79), C + dy * (C - 11.79), z1(12.75)),
            axis=[round(dx * CO, 5), round(dy * CO, 5), round(-SI, 5)],
        )
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))
    ]
    run = 16.43 * math.sqrt(2)
    l = math.hypot(run, RISE)
    c, s = RISE / l, run / l
    r = 9.4  # the four corners: a leaning round of about 9.4
    tool = R3([[r * math.sin(rad(a)), r * math.cos(rad(a)) * c] for a in range(-45, 46, 9)] + [[60, 60 * c], [-60, 60 * c]])
    m = 21.2
    return out + [
        cut(
            pts=tool,
            d=90,
            at=A(C + dx * (C - m), C + dy * (C - m), z1(12.75)),
            axis=[round(dx * c / math.sqrt(2), 5), round(dy * c / math.sqrt(2), 5), round(-s, 5)],
        )
        for dx in (1, -1)
        for dy in (1, -1)
    ]


MA = math.degrees(math.atan(4.22 / 84.7))
SL = 13.45 / math.hypot(84.7, 13.45)
CL = 84.7 / math.hypot(84.7, 13.45)
half = lambda s: R3(
    [[0, -60], [0, 0]] + [[s * a, b] for a, b in arc(51.1, -10.0, 10.0, 90, 0, 8)] + [[s * 61.1, -60]]
)  # half of the mouth: flat ceiling, round upper corner


def recess():
    out = []
    for s in (-1, 1):
        ym, zm = (14.9 + 99.6) / 2 - 10, 36.54 - 13.45 * (
            (14.9 + 99.6) / 2 - 10 - 14.9
        ) / 84.7  # middle of a tool that begins 20 mm behind the unit
        x = C + s * (4.12 * (99.6 - ym) / 84.7)
        out.append(
            cut(
                pts=half(s),
                d=2 * (99.6 - ym) / CL,
                axis=[0, round(SL, 5), round(CL, 5)],
                turn=round(s * MA, 3),
                at=A(x, ym, z1(zm)),
            )
        )
    return out


BIG = [
    (299.8, 239.0),
    (239.1, 294.1),
    (299.5, 91.0),
    (300.6, 31.2),
    (239.1, 54.9),
    (89.1, 293.1),
    (28.5, 239.0),
    (87.8, 35.2),
    (25.8, 31.1),
    (27.2, 91.3),
    (234.0, 165.0),
    (81.3, 165.0),
]


def bar(x0, y0, x1, y1, w=0.9, h=0.3):  # a raised line on the battery door, by its two ends in plan
    return dict(
        box=[round(math.hypot(x1 - x0, y1 - y0) + w, 2), w, h],
        r=0.4,
        at=[round((x0 + x1) / 2 - 163.85, 2), round(267.3 - (y0 + y1) / 2, 2), 2.4],
        turn=round(math.degrees(math.atan2(-(y1 - y0), x1 - x0)) * -1, 2),
    )


DOOR = (113.5, 214.2, 240.0, 294.6)
ST = 285.7  # line of the start panel on the real unit; the drawing has it at 280.1
SLOTS = {"front": (156.0, 307.6), "rear": (175.0, 22.8)}  # latch slots on the real unit
WELL = (
    [cut(cyl=[174.4, 60], at=A(C, C, z1(44.0)))]
    + [cut(cyl=[73.0, 60], at=A(x, 280, z1(38.0))) for x in (50, 280)]
    + [cut(cyl=[38.0, 60], at=A(280.1, 51.0, z1(46.5)))]
)
P.part(
    "case_bottom",
    "Case, lower half",
    "chassis",
    dict(w=W, d=D, h=r6(44.56, "from 1.51 to the top of the seam groove at 46.07")),
    dims=dict(
        corner_r=m4(13.3),
        notch_x0=m4(89.2),
        notch_x1=m4(110.55),
        notch_depth=m4(14.9),
        chamfer_in=r6(17.12),
        chamfer_h=r6(20.44, "z 2.53 to 22.97"),
        bottom_inset=r6(20.35),
        step_inset=r6(3.23, "z 22.97 to 24.54"),
        ledge_inset=r6(1.84, "z 24.54 to 26.29, a thin second ledge"),
        wall_z0=r6(26.59),
        wall_z1=r6(45.10),
        wall_lean=r6(0.42),
        seam_groove_h=r6(0.97),
        seam_groove_depth=r6(0.45),
        recess_x0=r6(99.83),
        recess_x1=r6(230.3),
        recess_top_z=r6(36.54),
        recess_corner_r=r6(10.0),
        recess_depth=bo(84.7, "from the rear wall to the socket panel", 2),
        recess_top_z_at_panel=r6(23.09),
        handle_y0=bo(108.3),
        handle_y1=bo(222.0),
        handle_top_z=ph(19.3, "DJ4", None, 0.5),
        handle_depth=bo(75.0, "to x 240", 2),
        finger_y0=ph(138.6, "DJ4", None, 0.5),
        finger_y1=ph(180.9, "DJ4", None, 0.5),
        finger_top_z=ph(24.9, "DJ4", None, 0.5),
        screw_well_dia=bo(6.6, tol=0.8),
        screw_well_depth=est(20.0, "only darkness is visible", 8),
        corner_hole_y=ph(314.0, "DJ4", "one deeper hole in the round corner at the front right", 2),
        corner_hole_z=ph(11.0, "DJ4", None, 1.5),
        wall=est(2.3, "usual wall of a moulded case", 0.7),
    ),
    profile=sol(
        [
            dict(xy=XY(line(3.23, 10.7, (88.55, 109.9))), h=z1(24.54)),
            dict(xy=XY(line(1.84, 11.6)), h=2.0, at=[0, 0, z1(24.4)]),
            dict(xy=XY(line(0.3, 13.1)), h=round(45.10 - 26.3, 2), at=[0, 0, z1(26.3)]),
            dict(xy=XY(line(0.45, 12.9)), h=1.1, at=[0, 0, z1(44.97)]),
        ]
        + chamfers()
        + recess()
        + [
            cut(box=[95.0, 113.7, 38.6], r=4.0, at=A(240.3 + 47.5, 165.15, z1(-19.3))),
            cut(box=[40.0, 42.3, 12.0], r=1.0, at=A(300 + 20, 159.75, z1(12.9))),
        ]
        + [cut(cyl=[6.6, 40], at=A(x, y, z1(-18.5))) for x, y in BIG]
        + [cut(cyl=[8.0, 18], at=A(318.0, 318.0, z1(11.0)), axis=[-0.7071, -0.7071, 0])]
        + [
            cut(box=[DOOR[1] - DOOR[0], 90, 4.6], at=A((DOOR[0] + DOOR[1]) / 2, DOOR[2] + 45, z1(-0.5))),
            cut(box=[82.0, 42.0, 22.0], at=A(163.85, 266.0, z1(1.6))),
        ]
        + WELL,
        "drw",
        "M4+M6",
        0.3,
        base="1.51 above the desk; the point is the middle of the case",
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#29292b",
    finish="matt black, very fine grain; recesses smoother and glossier",
    detail=[
        "Seen from above a square of 330.2 mm with 13 mm corners; the middle of all four sides stands 14.9 mm further in between two 35 degree flanks.",
        "Below z 23 all walls lean in at about 40 degrees; the notches follow at the same depth.",
        "Two narrow ledges under the wall: the inverted lid takes them when the unit stands on it.",
        "Rear: a recess that runs 85 mm in to the socket panel, open at the bottom, ceiling falls from z 36.5 to 23.",
        "Right: a recess with the blue handle bar, in the middle of its upper edge a shallow relief for the fingers.",
        "Twelve screw wells in the underside, one hole in the sloping corner at the front right.",
    ],
    refs=[
        ("M4", "outline from above"),
        ("M6", "walls, chamfer, recess from the rear"),
        ("B12", "underside: feet, screws, door, both recesses"),
        ("DJ4", "right side, straight"),
        ("B11", "rear with the recess"),
        ("B06", "right side"),
        ("DJ5", "stands on its lid"),
    ],
    build=[
        "Notched outline, four steps on each other as in the profile.",
        "Cut the leaning lower walls with four long tools and four round corner tools.",
        "Cut the socket recess (ceiling falls, walls close in by 4 mm), the handle recess, the wells, the door pocket and the battery bay.",
    ],
    unknown=["wall thickness and ribs inside", "depth of the screw wells"],
)
P.part(
    "case_top",
    "Case, upper half",
    "chassis",
    dict(w=W, d=D, h=r6(4.46, "from 46.07 to 50.53")),
    dims=dict(corner_r=m4(13.3), lean=r6(0.15), top_z=r6(50.53)),
    profile=sol(
        [dict(xy=XY(line(0.06, 13.3)), h=4.46), cut(cyl=[174.4, 9], at=A(C, C, -1))]
        + [cut(cyl=[73.0, 9], at=A(x, 280, -1)) for x in (50, 280)]
        + [
            cut(cyl=[38.0, 9], at=A(280.1, 51.0, -1)),
            cut(box=[18.6, 160.0, 9], at=A(280.1, 152.5, -1)),
            cut(box=[96.0, 17.0, 9], r=8, at=A(165.1, ST, -1)),
            cut(box=[62.0, 102.0, 9], r=1, at=A(52.0, 165.1, -1)),
            cut(box=[19.0, 9.0, 9], at=A(306.0, 17.3, -1)),
        ]
        + [cut(cyl=[8.4, 9], at=A(x, 17.3, -1)) for x in (255.3, 280.1)]
        + [cut(box=[29.04, 3.9, 9], at=A(x, y, -1)) for x, y in SLOTS.values()],
        "drw",
        "M4+M6",
        0.2,
        base="46.07 above the desk; the point is the middle of the case",
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#29292b",
    finish="matt black, as the lower half",
    detail=[
        "A flat ring 4.5 mm high; the lid rests on its upper edge.",
        "A dark groove of 1 mm parts it from the lower half.",
        "The face plate lies on it, 2 mm further in.",
    ],
    refs=[
        ("M6", "edge, groove"),
        ("M4", "rim from above"),
        ("B10", "rim beside the plate"),
        ("B06", "rim and groove"),
        ("B12", "groove of the closed unit"),
    ],
    build=["Outline of the case, 4.46 high.", "Cut the openings under the face plate."],
    unknown=["ribs and wall thickness inside"],
)

# face plate: outline and all its openings
START = R3(
    [[121.5 + 0, ST - 11.0]]
    + [[150.1 + 0.5, ST - 11.0]]
    + arc(165.07, ST, 15.0, 227.2, 312.8, 10)
    + [[208.6, ST - 11.0]]
    + arc(208.6, ST, 11.0, -90, 90, 12)[1:]
    + arc(165.07, ST, 15.0, 47.2, 132.8, 10)
    + [[121.55, ST + 11.0]]
    + arc(121.55, ST, 11.0, 90, 270, 12)[1:-1]
)
STRIP = R3(
    [[269.27, 71.7]]
    + [[280.13 + 10.86 * k / 6, 74.33 - 2.65 * (k / 6) ** 2] for k in range(-6, 7)][1:-1]
    + [[291.0, 71.7]]
    + arc(280.13, 222.1, 10.865, 0, 180, 16)
)


def grille(g=0.0):
    """the grille: straight on three sides, hollow round the platter on the fourth; g mm further in"""
    a = lambda t, r=89.6: [C + (r + g) * math.cos(rad(t)), C + (r + g) * math.sin(rad(t))]
    return R3(
        [[18.2 + g, 110.4 + g], [88.3, 110.4 + g], [90.2, 111.1 + g], [91.4 - g, 112.7], [91.5 - g, 114.4]]
        + [a(t) for t in range(212, 147, -4)]
        + [[91.5 - g, 215.8], [91.4 - g, 217.5], [90.2, 219.1 - g], [88.3, 219.8 - g], [18.2 + g, 219.8 - g]]
    )


OPEN = [
    disc(174.0, C, C, 90),
    disc(40.5, 280.1, 51.0, 48),
    disc(75.2, 50, 280, 60),
    disc(75.2, 280, 280, 60),
    disc(8.94, 255.3, 17.3, 28),
    disc(8.94, 280.1, 17.3, 28),
    rr(24.4, 12.8, 2.9, 305.43, 17.3),
    grille(-0.12),
] + [rr(29.04, 3.9, 0.3, x, y, 2) for x, y in SLOTS.values()]
grow = lambda L, cx, cy, kx, ky: R3([[cx + (a - cx) * kx, cy + (b - cy) * ky] for a, b in L])
OPEN += [grow(START, 165.07, ST, 1.003, 1.012), grow(STRIP, 280.13, 152.0, 1.018, 1.002)]
P.part(
    "face_plate",
    "Face plate",
    "plate",
    dict(w=m4(326.28), d=m4(326.28), h=r6(1.51, "z 50.53 to 52.04")),
    dims=dict(
        corner_r=m4(11.4),
        rim_inset=m4(1.96),
        notch_depth=m4(14.9),
        latch_slot_w=m4(29.04),
        latch_slot_d=ph(3.9, "B05", "the drawing has 3.1", 0.35),
        platter_opening_dia=est(174.0, "hidden under the lip ring", 1),
        fader_opening_dia=m4(75.2),
        adapter_opening_dia=m4(40.5),
        button_opening_dia=m4(8.94),
    ),
    profile=sol(
        [dict(xy=XY(line(1.96, 11.4, (88.56, 109.91))), holes=[XY(q) for q in OPEN], h=1.51)],
        "drw",
        "M4",
        0.15,
        base="50.53 above the desk",
    ),
    look=dict(type="plate"),
    material="aluminium sheet (est)",
    colour="#343437",
    finish="black, brushed from front to rear: long fine lines, soft gloss",
    detail=[
        "One sheet over the whole deck, 2 mm inside the rim; same notched outline as the case.",
        "The start panel and the two latch slots follow the straight photo of a real unit (B05), not the drawing.",
        "The front latch slot is left of the middle, the rear one right of it: photos of the real unit show it so, the drawing has both on the left.",
    ],
    refs=[
        ("M4", "outline and openings"),
        ("B15", "brushing, rear slot"),
        ("B10", "edge, slot, grille"),
        ("B05", "straight from above"),
        ("B07", "front slot"),
        ("DJ1", "maker picture from above"),
    ],
    build=[
        "Flat sheet with the outline and the twelve openings of the profile.",
        "Brushed-metal shading along y, streaks of 0.05 to 0.2 mm.",
    ],
)
P.part(
    "latch_slot",
    "Latch slot, inside",
    "other",
    dict(w=m4(30.6), d=m4(4.7), h=est(9.0, "only darkness is visible", 4)),
    dims=dict(opening_w=est(0.2, "the opening is cut in the plate itself", 0)),
    profile=sol([dict(box=[31.0, 5.0, 9.0]), cut(box=[29.04, 3.9, 9.0], at=[0, 0, 1.0])], "est", "B15+B07", 3),
    look=dict(type="hinge", style="catch"),
    material="ABS (est)",
    colour="#0b0b0c",
    finish="black, in the shadow",
    detail=["The hook of the lid latch goes in here and slides sideways under the plate."],
    refs=[("B15", "rear slot"), ("B07", "front slot"), ("M4", "plan")],
    build=["Dark box under the slot."],
    unknown=["depth and catch inside"],
)

# ---- socket side --------------------------------------------------------------------------------------------------------------------
P.part(
    "socket_panel",
    "Socket panel",
    "panel",
    dict(w=r6(122.5, "x 103.8 to 226.3"), hgt=r6(21.58, "z 1.51 to 23.09"), protrude=est(2.0, "usual wall", 0.6)),
    dims=dict(
        corner_r=r6(10.0), ledge_z=r6(4.16, "fine step across the panel"), depth_in_case=bo(84.7, "behind the rear wall", 2)
    ),
    profile=sol(
        [
            dict(
                xy=R3(
                    [[-61.5, 10.79], [61.5, 10.79]] + arc(51.0, -0.79, 10.0, 0, -90, 8) + arc(-51.0, -0.79, 10.0, -90, -180, 8)
                ),
                h=2.0,
            ),
            dict(box=[122.4, 2.6, 0.35], at=[0, 9.49, 2.0]),
        ],
        "drw",
        "M6",
        0.3,
        base="2 behind the visible face",
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#1f1f21",
    finish="smooth black, white print",
    detail=[
        "Lies deep in the case; the glossy ceiling mirrors the words.",
        "A fine step runs across it 2.7 mm above its lower edge.",
    ],
    refs=[
        ("M6", "outline, words, sockets"),
        ("B16", "close-up"),
        ("B12", "how deep it lies"),
        ("B11", "whole rear side"),
        ("DJ3", "maker picture"),
    ],
    build=["Flat plate with two round upper corners.", "Print the words."],
)
P.part(
    "power_switch",
    "Power switch",
    "switch",
    dict(w=r6(9.83), hgt=r6(5.79), protrude=r6(2.4, "height of the ribs out of the panel", 1)),
    dims=dict(window_w=r6(8.5), window_h=r6(4.46), cap_w=r6(5.43), cap_h=r6(3.74), travel=r6(3.0, "end to end", 0.4)),
    profile=sol(
        [
            dict(xy=rr(9.83, 5.79, 0.2, 0, 0, 2), holes=[rr(8.5, 4.46, 0.2, 0, 0, 2)], h=0.5),
            dict(box=[8.5, 4.46, 0.15]),
            dict(box=[5.43, 3.74, 1.2], at=[-1.48, 0, 0.1], colour="#19191a"),
        ]
        + [dict(box=[0.45, 3.74, 0.9], at=[round(x - 1.48, 2), 0, 1.3], colour="#19191a") for x in (-2.4, -1.2, 0, 1.2, 2.4)],
        "drw",
        "M6",
        0.3,
    ),
    look=dict(type="switch", style="slide switch"),
    material="plastic",
    colour="#141415",
    finish="satin black",
    motion=dict(kind="slide", axis="x", travel_mm=r6(3.0, None, 0.4), positions=["left: OFF", "right: ON"]),
    refs=[("M6", "frame, window, cap"), ("B16", "close-up"), ("DJ3", "maker picture")],
    build=["Frame with a window, cap with five ribs; drawn at ON."],
)
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(w=r6(8.56), hgt=r6(3.13), protrude=est(0.2, "level with the panel", 0.2)),
    dims=dict(shell=est(0.3, "standard sheet", 0.1), tongue_w=est(6.7, "USB-C standard", 0.1)),
    profile=sol(
        [
            dict(xy=rr(8.56, 3.13, 1.55), holes=[rr(8.0, 2.5, 1.24)], h=0.2),
            dict(xy=rr(8.0, 2.5, 1.24), h=0.05, colour="#050505"),
            dict(box=[6.7, 0.7, 0.15], r=0.1, at=[0, 0, 0.05], colour="#1a1a1a"),
        ],
        "drw",
        "M6",
        0.2,
    ),
    look=dict(type="usb_c"),
    material="steel shell",
    colour="#a9a9ab",
    finish="bare metal",
    standard="usb_c_receptacle",
    refs=[("M6", "outline"), ("B16", "close-up"), ("DJ3", "maker picture")],
    build=["Metal ring, dark inside, tongue in the middle."],
)
for s, n, c in (("red", "red", "#c4232a"), ("white", "white", "#e6e6e2")):
    P.part(
        f"rca_{s}",
        f"RCA socket, {n}",
        "socket",
        dict(dia=r6(10.91), protrude=ph(8.5, "B16+B12", "gilt shells stand out of the panel", 1.5)),
        dims=dict(shell_dia=r6(8.2), insulator_dia=r6(7.24), hole_dia=r6(3.3), hole_ring_dia=r6(4.28)),
        profile=sol(
            [
                dict(
                    rz=[
                        [0, 0],
                        [5.455, 0],
                        [5.455, 0.9],
                        [4.95, 1.3],
                        [4.1, 1.3],
                        [4.1, 8.3],
                        [3.95, 8.5],
                        [3.62, 8.5],
                        [3.62, 0.2],
                        [0, 0.2],
                    ],
                    colour="#c9a550",
                    metal=True,
                ),
                dict(rz=[[1.65, 1.0], [2.14, 1.0], [3.6, 1.0], [3.6, 7.9], [1.65, 7.9], [1.65, 1.0]], colour=c),
                dict(cyl=[3.2, 1.0], at=[0, 0, 0.3], colour="#050505"),
            ],
            "drw",
            "M6",
            0.3,
        ),
        look=dict(type="rca", ring_color=c),
        material="gilt brass, plastic",
        colour=c,
        finish="bright gilt shell, coloured insulator",
        standard="rca_jack",
        refs=[("M6", "circles"), ("B16", "close-up"), ("B12", "shells stand out")],
        build=["Revolve shell and insulator."],
    )
for i, n, o, f, q, pr in (
    ("jack_635", "Headphone socket 6.35 mm", 10.67, 10.31, 6.33, 1.6),
    ("jack_35", "Headphone socket 3.5 mm", 7.24, 6.93, 3.56, 1.2),
    ("jack_35_in", "Stereo input 3.5 mm", 7.24, 6.93, 3.62, 1.2),
):
    P.part(
        i,
        n,
        "socket",
        dict(dia=r6(o), protrude=ph(pr, "B16", "low rim", 0.6)),
        dims=dict(face_dia=r6(f), hole_dia=r6(q)),
        profile=sol(
            [
                dict(
                    rz=R3(
                        [
                            [q / 2, 0.1],
                            [o / 2, 0.1],
                            [o / 2, pr - 0.3],
                            [f / 2, pr],
                            [q / 2 + 0.15, pr],
                            [q / 2, pr - 0.15],
                            [q / 2, 0.1],
                        ]
                    )
                ),
                dict(cyl=[q, 0.15], colour="#040404"),
            ],
            "drw",
            "M6",
            0.2,
        ),
        look=dict(type="jack"),
        material="plastic",
        colour="#161617",
        finish="satin black",
        standard="jack_6.35mm" if q > 5 else "jack_3.5mm",
        refs=[("M6", "circles"), ("B16", "close-up"), ("DJ3", "maker picture")],
        build=["Ring with a dark hole."],
    )

# ---- handle, underside -----------------------------------------------------------------------------------------------------------------
P.part(
    "handle_bar",
    "Handle bar",
    "other",
    dict(w=bo(15.8, tol=2), d=bo(113.9, "y 107.9 to 221.8"), h=ph(6.0, "DJ4", "z 5.7 to 11.7", 0.8)),
    dims=dict(edge_r=ph(2.6, "B06+B12", None, 1), middle_x=bo(285.6, tol=2)),
    profile=sol([dict(pts=rr(15.8, 6.0, 2.6, 0, 3.0, 5), d=113.9)], "photo", "B12+DJ4", 1.5),
    look=dict(type="hinge", style="carrying handle"),
    material="aluminium (est)",
    colour="#0d86e4",
    finish="blue anodised, satin, a long highlight",
    detail=["A flat bar with rounded edges across the recess of the right side; it does not fold."],
    refs=[("B12", "from below"), ("DJ4", "straight from the side"), ("B06", "from a low angle")],
    build=["Extrude the rounded outline along the depth."],
    unknown=["how it is held"],
)
P.part(
    "foot",
    "Foot, blue triangle",
    "foot",
    dict(w=r6(43.2, "at its base"), d=bo(43.2, "as wide as deep"), h=r6(1.71, "1.51 stands out")),
    dims=dict(leg=r6(40.8, "contact face"), slope=r6(1.0, "bevel round the edge", 0.4)),
    profile=sol([dict(xy=[[-14.4, -14.4], [28.8, -14.4], [-14.4, 28.8]], h=1.71, round=0.8)], "drw", "M6", 0.8),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#1583d8",
    finish="matt blue",
    detail=["A flat triangle with one square corner that points to the corner of the case."],
    refs=[("B12", "four feet from below"), ("M6", "width and height"), ("B14", "the same shape on the lid")],
    build=["Triangle with a rounded edge."],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=est(5.6, "usual head for a 3 mm screw; only the wells are visible", 1), h=est(2.0, "usual pan head", 0.6)),
    profile=sol([dict(rz=[[0, 0], [2.8, 0], [2.8, 0.9], [2.1, 1.8], [0, 2.0]])] + cross(2.8, 0.6, 2, 1.0), "est", "B12", 1),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1c",
    finish="black",
    standard="screw_pan_phillips_iso7045",
    refs=[("B12", "twelve wells"), ("B14", "well seen from the side")],
    build=["Pan head deep in its well."],
    unknown=["head and thread: too dark in the photo"],
)
P.part(
    "battery_door",
    "Battery door",
    "panel",
    dict(w=bo(100.3, "x 113.7 to 214"), d=bo(54.2, "y 240.2 to 294.4"), h=est(2.4, "usual wall", 0.6)),
    dims=dict(
        gap=bo(0.3, tol=0.2),
        relief_h=est(0.3, "raised lines", 0.2),
        picture_w=bo(27.2, "x 150.4 to 177.6: two cells side by side", tol=3),
        picture_d=bo(14.6, tol=3),
    ),
    profile=sol(
        [dict(box=[100.3, 54.2, 2.4], r=0.5)]
        + [bar(163.4, 267.0, 148.3, 243.0)]
        + [
            bar(a, y, b, y)
            for a, b, y in (
                (160.0, 165.5, 261.6),
                (157.5, 168.6, 257.7),
                (155.1, 169.6, 253.9),
                (152.7, 172.7, 250.0),
                (150.3, 174.7, 246.1),
            )
        ]
        + [bar(183.4, 290.4, 144.2, 290.4), bar(144.2, 290.4, 144.2, 269.3)]
        + [
            dict(box=[13.0, 14.6, 0.2], r=0.3, at=[x - 163.85, 267.3 - 278.6, 2.4], colour=c)
            for x, c in ((157.2, "#b9b9b7"), (171.0, "#2f2f31"))
        ],
        "photo",
        "B12",
        2.0,
        base="inner side; it points down",
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#29292b",
    finish="matt black, as the underside",
    printed=[dict(text="raised words in small letters on the side of the front edge; not readable", src="B12")],
    detail=[
        "Reaches to the front edge of the underside, there it is pushed forward to open.",
        "Raised picture: a slanting line with five bars that get longer, beside it a picture of two cells; a small white label sits on one of them.",
    ],
    refs=[("B12", "door in place"), ("M6", "the bay with two cells")],
    build=["Flat plate with a hairline gap all round.", "Raised line picture and frame."],
    unknown=["exact places of the relief, 2 to 3 mm", "hooks inside"],
)
P.part(
    "battery",
    "Battery cell 18650",
    "other",
    dict(dia=est(18.5, "size of an 18650 cell by its name", 0.3), h=est(65.2, "size of an 18650 cell by its name", 0.5)),
    profile=sol(
        [
            dict(rz=[[0, 0], [8.9, 0], [9.25, 0.4], [9.25, 63.0], [8.6, 63.8], [4, 63.8], [4, 65.2], [0, 65.2]]),
            dict(cyl=[8.0, 0.3], at=[0, 0, 65.0], colour="#c8c8c8", metal=True),
        ],
        "est",
        "B13+M6",
        0.5,
    ),
    look=dict(type="other", style="battery"),
    material="steel can in a plastic sleeve",
    colour="#b2373c",
    finish="red shrink sleeve",
    detail=["Two cells side by side: one works, the slot beside it says SPARE."],
    refs=[("B13", "two cells beside the unit"), ("M6", "bay with both cells"), ("M3", "box contents: two cells")],
    build=["Plain cell; hidden behind the door."],
    unknown=["colour of the sleeve in every batch"],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=bo(38.6, "x 144.7 to 183.3", 1.5), d=bo(108.2, "y 111.3 to 219.5", 2), h=est(0.1, "sticker", 0.05)),
    profile=sol(
        [dict(xy=rr(38.6, 108.2, 1.3), h=0.1), dict(box=[8.4, 50.8, 0.03], at=[13.4, -26.0, 0.1], colour="#141414")]
        + [dict(box=[0.5, 48, 0.03], at=[x, -26, 0.1], colour="#3a3a3a") for x in (-15, -12, -9, -6, -3, 0, 3, 6)]
        + [dict(box=[0.5, 46, 0.03], at=[x, 27, 0.1], colour="#3a3a3a") for x in (-15, -12.5, -9, -6.5, -4)],
        "photo",
        "B12",
        2.0,
        base="underside; it points down",
    ),
    look=dict(type="label"),
    material="printed film",
    colour="#ececec",
    finish="white, satin, black print",
    printed=[
        dict(text="maker logo: leave blank", src="B12"),
        dict(text="CE, FCC and bin signs; CAUTION, white on black between two warning triangles; small lines of text", src="B12"),
    ],
    detail=["Its lines run along the depth of the unit.", "Address left out on purpose."],
    refs=[("B12", "label from below at an angle"), ("M6", "the underside beside the battery bay")],
    build=["White sticker, made-up small print, logo left blank."],
    unknown=["the small print is not readable"],
)
P.part(
    "serial_label",
    "Bar code label",
    "label",
    dict(w=bo(15.4, "x 183.0 to 198.4", 1.5), d=bo(68.9, "y 111.3 to 180.2", 2), h=est(0.1, "sticker", 0.05)),
    profile=sol(
        [dict(xy=rr(15.4, 68.9, 1.5), h=0.1)]
        + [
            dict(box=[8.0, w, 0.03], at=[1.2, round(-31 + 1.63 * k, 2), 0.1], colour="#141414")
            for k, w in enumerate(
                (
                    0.6,
                    0.3,
                    0.9,
                    0.3,
                    0.6,
                    0.3,
                    0.9,
                    0.3,
                    0.6,
                    0.3,
                    0.9,
                    0.3,
                    0.6,
                    0.3,
                    0.9,
                    0.3,
                    0.6,
                    0.3,
                    0.9,
                    0.3,
                    0.6,
                    0.3,
                    0.9,
                    0.3,
                    0.6,
                    0.3,
                    0.9,
                    0.3,
                    0.6,
                    0.3,
                    0.9,
                    0.3,
                    0.6,
                    0.3,
                    0.9,
                    0.3,
                    0.6,
                    0.3,
                    0.6,
                )
            )
        ],
        "photo",
        "B12",
        2.0,
        base="underside; it points down",
    ),
    look=dict(type="label"),
    material="printed film",
    colour="#f0f0f0",
    finish="white, satin, black print",
    printed=["bar code with a row of figures below it (left out on purpose)"],
    refs=[("B12", "beside the rating label"), ("M6", "the underside beside the battery bay")],
    build=["White sticker with a made-up bar code."],
)

# ---- platter, grille, adapter -----------------------------------------------------------------------------------------------------------
z5 = lambda z: round(z - 52.04, 3)
P.part(
    "well_lip",
    "Lip ring round the platter",
    "ring",
    dict(dia=r6(176.45), h=r6(9.85, "z 44 to 53.85; only the upper 1.81 stand out", 3)),
    dims=dict(inner_dia=m4(172.44), crest_dia=r6(173.6), crest_z=r6(53.85), floor_z=est(44.6, "only darkness is visible", 3)),
    profile=sol(
        [
            dict(
                rz=[
                    [86.22, 0],
                    [86.9, 0],
                    [86.9, 8.04],
                    [88.225, 8.04],
                    [87.2, 9.4],
                    [86.8, 9.75],
                    [86.35, 9.85],
                    [86.22, 9.6],
                    [86.22, 0],
                ]
            ),
            dict(cyl=[173.6, 0.6], colour="#0a0a0b"),
        ],
        "drw",
        "M4+M6",
        0.3,
        base="44.0 above the desk",
    ),
    look=dict(type="platter"),
    material="ABS (est)",
    colour="#242426",
    finish="satin black",
    detail=["A thin raised ring round the platter with a sloped outer side; a dark gap of 1 mm to the platter."],
    refs=[("M6", "crest from the side"), ("M4", "circles"), ("B10", "ring and gap"), ("B18", "low view")],
    build=["Revolve the profile."],
    unknown=["depth of the well"],
)
STROKE = 9.0
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=m4(170.4), h=r6(9.04, "its top edge at 55.54; the lower part is hidden", 3)),
    dims=dict(edge_z=r6(54.03), top_dia=r6(167.1), well_dia=est(150, "hidden under the mat", 10)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [85.2, 0], [85.2, 7.53], [84.6, 8.3], [83.55, 9.04], [0, 9.04]],
        c="drw",
        src="M4+M6",
        tol=0.3,
        base="46.5 above the desk",
    ),
    look=dict(type="platter"),
    material="metal or plastic (not known)",
    colour="#1f1f21",
    finish="satin black, plain rim without dots",
    detail=["About seven inches; only its bevelled edge is visible beside the mat."],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78], direction="clockwise"),
    refs=[("M4", "circles"), ("M6", "edge above the lip"), ("B18", "edge from a low angle"), ("B10", "edge")],
    build=["Revolve the profile."],
    unknown=["underside, material"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "platter",
    dict(dia=m4(163.6), h=r6(0.9, "top at 56.02; about half of it stands above the platter edge", 0.4)),
    dims=dict(hole_dia=m4(7.4, None, 0.3), ring_dia=m4(164.7)),
    profile=dict(
        kind="revolve",
        rz=[[3.7, 0], [81.8, 0], [81.8, 0.7], [81.4, 0.9], [3.7, 0.9], [3.7, 0]],
        c="drw",
        src="M4+M6",
        tol=0.4,
        base="55.12 above the desk",
    ),
    look=dict(type="platter", style="slipmat"),
    material="felt",
    colour="#1b1b1c",
    finish="black felt with short fibres",
    printed=[dict(text="large white maker logo across the mat: leave blank", src="B10+B05")],
    detail=["Loose on the platter: its logo can stand at any angle."],
    refs=[("B10", "felt close up"), ("B05", "from above"), ("M4", "circle"), ("B18", "low view")],
    build=["Thin disc, fibre noise in the shading."],
)
P.part(
    "spindle",
    "Centre spindle",
    "platter",
    dict(dia=m4(6.9), h=ph(14.6, "DJ4", "top about 14 above the mat", 1.0)),
    dims=dict(base_dia=m4(8.0, None, 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [4.0, 0], [4.0, 0.5], [3.45, 0.8], [3.45, 11.3], [3.1, 12.8], [2.2, 14.1], [1.1, 14.5], [0, 14.6]],
        c="drw",
        src="M4+DJ4",
        tol=0.8,
        base="55.5 above the desk",
    ),
    look=dict(type="spindle"),
    material="plated metal",
    colour="#c8bfa4",
    finish="bright, slightly warm plating",
    detail=["Round pin with a bullet-shaped tip."],
    refs=[("B10", "close-up"), ("B18", "from the side"), ("M4", "circles"), ("DJ4", "height")],
    build=["Revolve the profile."],
)


def holes():
    out, X, Y = [], grille(0.45), None
    for k in range(38):
        x = 18.82 + 2.007 * k
        for j in range(48):
            y = (111.87 if k % 2 else 110.71) + 2.307 * j
            if y > 219.9 or x > 91.6:
                continue
            pts = []
            for a in range(0, 360, 36):
                u, v = x + 0.7 * math.cos(rad(a)), y + 0.7 * math.sin(rad(a))
                u, v = max(u, 18.55), min(max(v, 110.75), 219.45)
                r = math.hypot(u - C, v - C)
                if r < 89.95:
                    u, v = C + (u - C) * 89.95 / r, C + (v - C) * 89.95 / r
                pts.append([u - 52.0, v - C])
            corner = x > 87.5 and (y < 113 or y > 217.2)
            keep = (
                math.hypot(x - C, y - C) > 89.8
                and 110.6 < y < 219.6
                and not (corner and (math.hypot(x - 88.3, y - (113.6 if y < 165 else 216.6)) > 2.5))
            )
            if keep:
                out.append(R3(pts))
    return out


HOLES = holes()
P.part(
    "speaker_grille",
    "Speaker grille",
    "grille",
    dict(w=m4(73.3, "x 18.2 to 91.5"), d=m4(109.4, "y 110.4 to 219.8"), h=r6(1.45, "stands above the plate, top at 53.49")),
    dims=dict(
        arc_r=m4(89.6, "hollow side, round the middle of the platter"),
        arc_corner_x=m4(75.5, "narrowest place"),
        hole_dia=ph(1.40, "DJ1", None, 0.06),
        column_pitch=ph(2.007, "DJ1", "counted over the whole width", 0.01),
        row_pitch=ph(2.307, "DJ1", "neighbouring columns are shifted by half of it", 0.01),
        first_column_x=ph(18.82, "DJ1", None, 0.1),
        first_row_y=ph(110.71, "DJ1", "even columns; the odd ones start at 111.87", 0.1),
        hole_count=ph(len(HOLES), "DJ1", "laid out on the measured grid", 10),
    ),
    profile=sol(
        [
            dict(xy=move(grille(), -52.0, -C), holes=HOLES, h=1.0, at=[0, 0, 0.45]),
            dict(xy=move(grille(), -52.0, -C), holes=[move(grille(0.5), -52.0, -C)], h=0.5),
        ],
        "drw",
        "M4+DJ1",
        0.15,
        base="face plate; the point is x 52.0, y 165.1",
    ),
    look=dict(type="grille", style="round holes"),
    material="perforated metal (est)",
    colour="#1e1e20",
    finish="satin black; black behind the holes",
    detail=[
        "Fine round holes in a honeycomb pattern; at the edges the holes are cut through.",
        "Straight on three sides, hollow on the side of the platter.",
    ],
    refs=[("DJ1", "holes from above"), ("M4", "outline"), ("B10", "mesh close up"), ("B05", "from above")],
    build=["Thin sheet with the outline and the holes of the profile.", "Dark room below."],
)
P.part(
    "speaker_cone",
    "Speaker behind the grille",
    "other",
    dict(dia=est(66.0, "fits below the grille", 10), h=est(4.0, "only darkness is visible", 3)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [33, 0], [33, 4.0], [31, 4.0], [14, 1.2], [7, 1.8], [0, 2.4]],
        c="est",
        src="B10",
        tol=8,
        base="46.6 above the desk",
    ),
    look=dict(type="grille"),
    material="paper cone (est)",
    colour="#060607",
    finish="matt black",
    refs=[("B10", "black behind the mesh"), ("DJ1", "black behind the mesh")],
    build=["Plain dark dish under the holes."],
    unknown=["the true speaker: no picture shows it"],
)
P.part(
    "adapter_seat",
    "Seat of the 45 adapter",
    "ring",
    dict(dia=m4(40.4), h=est(4.2, "floor at 47.9: only a shadow gap is visible", 1.5)),
    dims=dict(inner_dia=m4(39.0), post_dia=m4(7.2), post_slot_w=m4(1.03)),
    profile=sol(
        [
            dict(rz=[[0, 0], [20.2, 0], [20.2, 4.1], [19.9, 4.3], [19.5, 4.1], [19.5, 0.6], [0, 0.6]]),
            dict(cyl=[7.2, 3.6], at=[0, 0, 0.4], bevel=0.4),
            cut(box=[1.03, 9, 1.2], at=[0, 0, 3.0]),
        ],
        "drw",
        "M4+B15",
        0.5,
        base="47.9 above the desk",
    ),
    look=dict(type="bezel"),
    material="ABS (est)",
    colour="#1c1c1e",
    finish="satin black",
    detail=["Round tray in the plate; a post with a slot for a coin stands in its middle."],
    refs=[("M4", "circles"), ("B15", "close-up"), ("DJ1", "maker picture")],
    build=["Revolve the tray, add the post with its slot."],
    unknown=["depth"],
)
P.part(
    "adapter",
    "45 rpm adapter",
    "other",
    dict(dia=m4(38.0), h=ph(3.3, "B15", "its top lies a little below the plate", 1)),
    dims=dict(bevel_dia=m4(35.6), hole_dia=m4(9.17), bar_w=m4(11.6)),
    profile=sol(
        [
            dict(rz=[[14.9, 0], [19.0, 0], [19.0, 2.5], [17.8, 3.3], [15.6, 3.3], [14.9, 2.6], [14.9, 0]]),
            dict(box=[11.6, 31.0, 2.9]),
            dict(cyl=[31.0, 0.7]),
            cut(cyl=[9.17, 9], at=[0, 0, -1]),
        ],
        "drw",
        "M4+B15",
        0.4,
        base="48.6 above the desk",
    ),
    look=dict(type="ep_adaptor"),
    material="ABS (est)",
    colour="#1e1e20",
    finish="satin black",
    detail=[
        "A ring with a broad bar across it from rear to front; two moon-shaped pockets beside it.",
        "Rests in its tray, lift it out for records with a large hole.",
    ],
    refs=[("B15", "close-up"), ("M4", "circles and bar"), ("DJ1", "maker picture")],
    build=["Revolve the ring, add the bar and the thin floor of the pockets, cut the middle hole."],
)

# ---- blue strip and start panel -----------------------------------------------------------------------------------------------------------
SX, SY = 280.13, 152.36
KY = (
    (84.7, "cut_in", "X-Fader cut-in", "CUT-IN", "13"),
    (104.5, "curve", "X-Fader curve", "CURVE", "14"),
    (124.4, "audio", "Audio", "AUDIO", "12"),
    (144.2, "tone", "Tone", "TONE", "11"),
)
sw = lambda x, y: rr(10.9, 5.0, 0.25, x, y, 2)
P.part(
    "control_strip",
    "Blue strip",
    "strip",
    dict(w=m4(21.73), d=m4(161.3, "y 71.7 to 233.0"), h=est(1.0, "level with the face plate", 0.5)),
    dims=dict(
        end_r=m4(10.87, "half round at the front"),
        hollow_y=m4(74.33, "rear edge follows the adapter tray"),
        knob_hole_dia=m4(10.9),
        window_w=m4(10.9),
        window_d=m4(5.0),
        pitch_slot_w=m4(2.95),
        pitch_slot_y0=ph(182.1, "DJ1", None, 0.3),
        pitch_slot_y1=m4(209.72),
    ),
    profile=sol(
        [
            dict(
                xy=move(STRIP, -SX, -SY),
                holes=[move(disc(10.9, 280.1, y, 32), -SX, -SY) for y, *_ in KY]
                + [move(sw(280.1, y), -SX, -SY) for y in (158.18, 172.09)]
                + [move(rr(2.95, 27.6, 0.3, 280.1, 195.9, 2), -SX, -SY)],
                h=1.0,
            )
        ],
        "drw",
        "M4",
        0.15,
        base="51.04 above the desk",
    ),
    look=dict(type="plate"),
    material="printed film or plate (est)",
    colour="#1580d8",
    finish="satin blue, white print",
    detail=[
        "Long strip with a hollow rear end round the adapter tray and a half round front end.",
        "Holes for four knobs, two slide switches and the pitch slider.",
    ],
    refs=[("M4", "outline, openings, print"), ("B09", "close-up"), ("DJ1", "maker picture"), ("C2", "edge and print")],
    build=["Flat strip, cut the openings, print the words and scales."],
)
P.part(
    "start_panel",
    "Blue start panel",
    "strip",
    dict(w=m4(109.0, "x 110.6 to 219.6"), d=m4(30.0, "over the round middle"), h=est(1.0, "level with the face plate", 0.5)),
    dims=dict(end_r=m4(11.0), middle_r=m4(15.0), bar_d=m4(22.0), button_hole_dia=m4(21.86), window_w=m4(10.96), window_d=m4(5.0)),
    profile=sol(
        [
            dict(
                xy=move(START, -165.07, -ST),
                holes=[
                    move(disc(21.86, 165.07, ST, 44), -165.07, -ST),
                    move(sw(134.87, ST), -165.07, -ST),
                    move(sw(195.32, ST), -165.07, -ST),
                ],
                h=1.0,
            )
        ],
        "drw",
        "M4",
        0.15,
        base="51.04 above the desk",
    ),
    look=dict(type="plate"),
    material="printed film or plate (est)",
    colour="#1580d8",
    finish="satin blue, white print",
    detail=["A bar with half round ends and a larger round middle for the start button."],
    refs=[
        ("B05", "its real place on the unit"),
        ("M4", "outline, openings, print"),
        ("B07", "close-up"),
        ("DJ1", "maker picture"),
    ],
    build=["Flat plate, cut the button hole and the two windows, print the words."],
)
FL = R3([[q * math.cos(rad(k * 2)), q * math.sin(rad(k * 2))] for k in range(180) for q in ((4.95, 4.8)[k % 2],)])
P.part(
    "knob",
    "Knob",
    "knob",
    dict(dia=m4(9.9), h=r6(12.4, "top at 63.50")),
    dims=dict(
        top_dia=m4(7.95),
        side_top_z=r6(62.41),
        pointer_w=m4(1.09),
        pointer_l=m4(3.3),
        teeth=ph(90, "B09", "fine upright teeth, about .35 apart", 15),
        stem_dia=est(5.0, "hidden", 1),
    ),
    profile=sol(
        [
            dict(cyl=[5.0, 1.6]),
            dict(xy=FL, h=8.6, at=[0, 0, 1.0]),
            dict(rz=[[0, 9.6], [4.95, 9.6], [4.95, 11.31], [3.98, 12.4], [0, 12.4]]),
            dict(box=[1.09, 2.3, 0.06], at=[0, -2.62, 12.4], colour="#f2f2f0"),
            dict(box=[1.09, 1.46, 0.06], at=[0, -4.42, 11.81], axis=[0, -0.7465, 0.6654], colour="#f2f2f0"),
        ],
        "drw",
        "M4+M6",
        0.25,
        base="51.1 above the desk",
    ),
    look=dict(type="knob", cap_color="#161617", pointer_color="#f2f2f0", pointer="line"),
    material="plastic",
    colour="#161617",
    finish="satin black, glossy bevel, white pointer",
    motion=dict(kind="rotate", axis="z", range_deg=m4(300, "first to last tick", 5), rest_deg=0),
    refs=[("M4", "circles, pointer, ticks"), ("B09", "close-up"), ("B06", "outline from the side"), ("B15", "pointer and bevel")],
    build=["Cylinder with fine upright teeth, bevelled smooth top, pointer from the bevel to near the middle."],
)
rib = lambda x, h0, h, l=3.78, w=0.42: dict(box=[w, l, h], at=[x, 0, h0])
P.part(
    "slide_cap",
    "Slide switch cap",
    "switch",
    dict(w=m4(5.4), d=m4(3.8), h=ph(5.0, "B06+B07", "its top stands about 3 above the panel", 1)),
    dims=dict(ribs=ph(5, "B07+C3", "counted", 1)),
    profile=sol(
        [dict(box=[5.4, 3.8, 4.3])] + [rib(round(-2.4 + 1.2 * k, 2), 4.3, 0.7) for k in range(5)],
        "drw",
        "M4",
        0.4,
        base="50.0 above the desk",
    ),
    look=dict(type="switch", style="slide switch"),
    material="plastic",
    colour="#18181a",
    finish="satin black, five ribs across",
    motion=dict(kind="slide", axis="x", travel_mm=m4(4.7, "cap 5.4 in a window of 10.1", 0.5)),
    refs=[("M4", "window and cap"), ("B07", "both fader switches"), ("C3", "speed and pitch switches"), ("B09", "close-up")],
    build=["Small block with five ribs."],
)
P.part(
    "switch_floor",
    "Floor of a switch window",
    "fader_slot",
    dict(w=m4(11.6), d=m4(5.8), h=est(0.6, "dark floor", 0.3)),
    profile=sol([dict(box=[11.6, 5.8, 0.6])], "drw", "M4", 0.5, base="49.4 above the desk"),
    look=dict(type="slot"),
    material="plastic",
    colour="#08080a",
    finish="black",
    refs=[("B07", "dark window"), ("C3", "dark window"), ("M4", "window")],
    build=["Dark plate below the window."],
)
P.part(
    "pitch_floor",
    "Slot of the pitch slider, inside",
    "fader_slot",
    dict(w=m4(4.2), d=m4(29.0), h=est(4.0, "only darkness is visible", 2)),
    profile=sol(
        [dict(box=[4.4, 29.0, 4.0]), cut(box=[3.2, 27.8, 4.0], at=[0, 0, 0.6])], "est", "B09", 2, base="47.0 above the desk"
    ),
    look=dict(type="slot"),
    material="plastic",
    colour="#08080a",
    finish="black",
    refs=[("B09", "dark slot"), ("M4", "slot")],
    build=["Dark trough."],
)
P.part(
    "pitch_cap",
    "Pitch slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=m4(16.9),
            d=m4(9.7, "at its foot"),
            h=r6(13.02, "top at 65.06, 13.02 above the plate; the cap itself is 11.8 high"),
            color="#1a1a1c",
            line=True,
            line_color="#f2f2f0",
        )
    ),
    dims=dict(top_w=m4(16.0), top_d=ph(6.0, "DJ1+C2", None, 0.5), line_w=m4(1.0), stem_w=est(2.0, "hidden", 0.6)),
    profile=sol(
        [
            dict(
                pts=[[-8.45, 0], [8.45, 0], [8.45, 0.6], [7.9, 11.8], [-7.9, 11.8], [-8.45, 0.6]],
                d=20,
                within=dict(
                    side=[
                        [-4.85, 0],
                        [4.85, 0],
                        [4.85, 0.6],
                        [3.5, 8.8],
                        [3.0, 11.8],
                        [1.4, 11.0],
                        [-1.4, 11.0],
                        [-3.0, 11.8],
                        [-3.5, 8.8],
                        [-4.85, 0.6],
                    ],
                    w=30,
                ),
            ),
            dict(box=[15.6, 1.0, 0.08], at=[0, 0, 11.0], colour="#f2f2f0"),
            dict(box=[1.0, 2.0, 2.4], at=[7.65, 0, 8.7], cut=True),
            dict(box=[2.0, 5.0, 4.5], at=[0, 0, -4.3], colour="#0b0b0c"),
        ],
        "drw",
        "M4+M6",
        0.4,
        base="53.24 above the desk",
    ),
    look=dict(type="pitch_fader", cap_color="#1a1a1c", line_color="#f2f2f0"),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black, soft edges, white line",
    motion=dict(
        kind="slide", axis="y", travel_mm=ph(20.0, "DJ1", "outer dots", 1), positions=["rear: -8 %", "middle: 0", "front: +8 %"]
    ),
    refs=[("C2", "close-up"), ("M4", "from above"), ("B09", "close-up"), ("M6", "from the rear")],
    build=["Body shared by the front and the side outline; hollow top with a white line."],
)
P.part(
    "strip_lamp",
    "White lamp in the blue strip",
    "led",
    dict(dia=ph(2.2, "B09", None, 0.3), h=ph(0.2, "B09", "level with the strip", 0.2)),
    dims=dict(glow=est(1, "overexposed in the photos", 0)),
    profile=sol([dict(cyl=[2.2, 0.2], colour="#ffffff", glow=1.0)], "photo", "B09", 0.3, base="strip"),
    look=dict(type="led"),
    material="light guide (est)",
    colour="#ffffff",
    finish="bright white while the unit is on",
    light=dict(color="#ffffff", where="whole dot", states=["on"]),
    detail=[
        "Real units have it near the front end of the strip; the drawing and the maker renders do not show it.",
        "The guide does not name it; it is lit on both photos.",
    ],
    refs=[("B09", "close-up"), ("B01", "in the whole unit")],
    build=["Small round light in the strip."],
    unknown=["what it stands for: probably power"],
)
P.part(
    "start_button",
    "Start / stop button",
    "button",
    dict(dia=m4(21.4), h=ph(4.6, "B07+B06", "face about 2 above the panel", 1)),
    dims=dict(face_dia=ph(17.3, "B07", None, 0.6), ring_dia=m4(19.5)),
    profile=sol(
        [
            dict(rz=[[0, 0], [10.7, 0], [10.7, 2.2], [10.2, 2.7], [0, 2.7]], colour="#141416"),
            dict(rz=[[0, 2.7], [9.75, 2.7], [9.6, 3.9], [8.65, 4.6], [0, 4.6]]),
        ],
        "photo",
        "B07+M4",
        0.8,
        base="49.6 above the desk",
    ),
    look=dict(type="button", style="round, lit"),
    material="see-through plastic",
    colour="#bfc3bc",
    finish="satin, milky grey; lit blue when the unit is on",
    light=dict(color="#2a7bff", where="the whole face and its ring", states=["dim: platter stands", "bright: platter turns"]),
    printed=[dict(text="play and pause sign, dark", src="B07+M4")],
    motion=dict(kind="press", travel_mm=est(0.6, "usual", 0.4)),
    refs=[("B07", "close-up"), ("M4", "circles and sign"), ("M5", "blue light, dim and bright"), ("DJ1", "lit")],
    build=["Dark collar, milky face with a bevel, dark play and pause sign."],
)
P.part(
    "ring_button",
    "Bluetooth and record button",
    "button",
    dict(dia=m4(7.9), h=r6(5.1, "top at 54.15")),
    dims=dict(face_dia=m4(7.0), dark_ring_outer=ph(5.1, "DJ1", None, 0.3), dark_ring_inner=ph(2.9, "DJ1", None, 0.3)),
    profile=sol(
        [
            dict(rz=[[0, 0], [3.95, 0], [3.95, 4.6], [3.5, 5.1], [0, 5.1]]),
            dict(rz=[[1.45, 5.1], [2.55, 5.1], [2.55, 5.15], [1.45, 5.15], [1.45, 5.1]], colour="#2a2a2c"),
        ],
        "drw",
        "M4+M6",
        0.25,
        base="49.05 above the desk",
    ),
    look=dict(type="button", style="round, lit ring"),
    material="see-through plastic",
    colour="#a7adb0",
    finish="milky grey, a printed dark ring; ring and middle light up",
    light=dict(color="#2a7bff", where="outer ring and middle dot", states=["off", "on"]),
    motion=dict(kind="press", travel_mm=est(0.5, "usual", 0.3)),
    refs=[("B15", "both buttons, off"), ("M4", "circles"), ("DJ1", "both lit"), ("M5", "colours of the lights")],
    build=["Milky round button with a dark ring on its face."],
)
P.part(
    "usb_cap",
    "Rubber cap over the USB socket",
    "other",
    dict(w=m4(24.74, "x 292.80 to 317.54, with its tab"), d=m4(12.63), h=r6(2.71, "tab at 54.75")),
    dims=dict(frame_z=r6(53.18), lid_z=r6(53.79), tab_w=m4(3.91), tab_d=m4(5.96), corner_r=m4(2.8)),
    profile=sol(
        [
            dict(xy=rr(24.23, 12.63, 2.8, 0.255, 0), h=1.14),
            dict(xy=rr(21.82, 10.19, 1.6, 0.24, 0), h=1.75, round=0.2),
            dict(box=[3.91, 5.96, 2.71], r=0.7, bevel=0.5, at=[-10.41, 0, 0]),
            dict(box=[7.2, 0.4, 0.24], at=[-0.1, 0.1, 1.75]),
            dict(cyl=[1.6, 0.24], at=[-4.2, 0.1, 1.75]),
            dict(xy=[[3.4, -0.9], [5.0, 0.1], [3.4, 1.1]], h=0.24, at=[0, 0, 1.75]),
            dict(box=[3.4, 0.35, 0.24], at=[-0.2, -0.95, 1.75], turn=-32),
            dict(box=[3.4, 0.35, 0.24], at=[1.0, 1.1, 1.75], turn=32),
            dict(cyl=[1.3, 0.24], at=[1.6, -1.85, 1.75]),
            dict(box=[1.2, 1.2, 0.24], at=[2.6, 2.0, 1.75]),
        ],
        "drw",
        "M4+M6",
        0.3,
        base="face plate; the point is x 305.17, y 17.3",
    ),
    look=dict(type="hinge", style="rubber cap"),
    material="rubber",
    colour="#1c1c1e",
    finish="matt black",
    detail=["Raised frame, lid inside it with a raised USB sign, a tab on the left to lift it."],
    motion=dict(kind="rotate", note="lifts at the tab and stays on its strap"),
    refs=[("B15", "close-up"), ("M4", "frame, lid, tab"), ("M6", "heights"), ("DJ1", "maker picture")],
    build=["Frame, lid, tab, raised USB sign."],
)
P.part(
    "usb_a",
    "USB-A socket for recording",
    "socket",
    dict(w=est(14.5, "USB-A standard", 0.3), d=est(7.0, "USB-A standard", 0.3), h=est(9.0, "under the cap", 4)),
    profile=sol(
        [
            dict(box=[14.5, 7.0, 9.0]),
            cut(box=[13.1, 5.7, 9.0], at=[0, 0, 1.0]),
            dict(box=[11.1, 1.9, 7.0], at=[0, 1.5, 1.0], colour="#e8e8e6"),
        ],
        "est",
        "M4+M5",
        1,
        base="40.5 above the desk",
    ),
    look=dict(type="usb_a"),
    material="steel shell",
    colour="#b0b0b2",
    finish="bare metal",
    standard="usb_a_receptacle",
    detail=["Hidden while the rubber cap is shut."],
    refs=[("M4", "its place under the cap"), ("M5", "what it does")],
    build=["Standard socket below the plate."],
    unknown=["no picture shows the open cap"],
)

# ---- round fader plates ------------------------------------------------------------------------------------------------------------------------
P.part(
    "fader_plate",
    "Fader plate",
    "plate",
    dict(dia=m4(74.8), h=est(1.2, "level with the face plate", 0.4)),
    dims=dict(
        slot_l=m4(38.0, None, 0.4), slot_w=m4(2.35), slot_deg=m4(45, "from front left to rear right"), screw_spacing=m4(50.6)
    ),
    profile=sol(
        [
            dict(
                xy=disc(74.8, n=90),
                holes=[
                    R3(
                        [
                            [0.7071 * (u * 1 + v), 0.7071 * (v - u) + 0.1]
                            for u, v in [[-17.8, -1.175]]
                            + [[17.8, -1.175]]
                            + arc(17.8, 0, 1.175, -90, 90, 8)[1:]
                            + arc(-17.8, 0, 1.175, 90, 270, 8)[:-1]
                        ]
                    )
                ],
                h=1.2,
            )
        ],
        "drw",
        "M4",
        0.2,
        base="50.84 above the desk",
    ),
    look=dict(type="plate"),
    material="metal (est)",
    colour="#2a2a2c",
    finish="smooth satin black, no brushing",
    detail=[
        "Can be turned in its opening after its two screws are out, so the fader runs at another angle.",
        "White and blue print; partner logos stay blank.",
    ],
    refs=[("B08", "close-up"), ("M4", "slot, screws, scale"), ("M6", "turning the fader"), ("B17", "in use")],
    build=["Round disc with the slanting slot."],
)
P.part(
    "blank_plate",
    "Round plate with the model name",
    "plate",
    dict(dia=m4(74.8), h=est(1.2, "level with the face plate", 0.4)),
    dims=dict(screw_spacing=ph(51.2, "B05", "drawing 51.6", 0.4)),
    profile=sol([dict(xy=disc(74.8, n=90), h=1.2)], "drw", "M4", 0.2, base="50.84 above the desk"),
    look=dict(type="plate"),
    material="metal (est)",
    colour="#2a2a2c",
    finish="smooth satin black, no brushing",
    detail=["Same size as the fader plate: the fader can move here for left-handed use."],
    refs=[("M4", "circle, screws"), ("B01", "in the whole unit"), ("B05", "from above"), ("DJ1", "maker picture")],
    build=["Round disc."],
)
P.part(
    "plate_screw",
    "Screw of a round plate",
    "screw",
    dict(dia=m4(5.93), h=est(1.6, "flat head with a short piece of the shaft", 0.5)),
    dims=dict(thread=pub(3.0, "M6", "screws of the fader plate"), cross_w=ph(3.4, "B08", None, 0.4)),
    profile=sol(
        [dict(rz=[[0, 0], [1.5, 0], [1.5, 0.4], [2.965, 1.45], [2.8, 1.6], [0, 1.6]])] + cross(3.4, 0.7, 2, 0.9), "drw", "M4", 0.2
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1c",
    finish="black, faint metal shine in the cross",
    standard="screw_countersunk_phillips_iso7046",
    refs=[("B08", "close-up"), ("M4", "circles"), ("M6", "3.0 mm thread, #5 screwdriver")],
    build=["Countersunk head with a cross recess."],
    unknown=["length"],
)
CAPF = R3(
    [
        [-4.49, 0],
        [4.49, 0],
        [4.49, 0.8],
        [3.3, 13.6],
        [2.85, 14.6],
        [2.2, 14.89],
        [-2.2, 14.89],
        [-2.85, 14.6],
        [-3.3, 13.6],
        [-4.49, 0.8],
    ]
)
P.part(
    "fader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=m4(8.98, "along the slot, at its foot"),
            d=m4(19.9, "across the slot"),
            h=r6(17.06, "top at 69.10, 17.06 above the plate; the cap itself is 14.89 high"),
            color="#19191b",
            line=True,
            line_color="#f2f2f0",
        )
    ),
    dims=dict(top_w=m4(6.3), top_d=m4(18.6), groove_w=m4(2.17), line_w=m4(0.98), stem_w=est(3.0, "hidden", 1)),
    profile=sol(
        [
            dict(
                pts=CAPF,
                d=24,
                within=dict(
                    side=[
                        [-9.95, 0],
                        [9.95, 0],
                        [9.95, 0.8],
                        [9.5, 13.9],
                        [9.2, 14.89],
                        [-9.2, 14.89],
                        [-9.5, 13.9],
                        [-9.95, 0.8],
                    ],
                    w=20,
                ),
            ),
            cut(box=[2.17, 1.0, 30], at=[0, 9.95, -2]),
            cut(box=[2.17, 1.0, 30], at=[0, -9.95, -2]),
            cut(box=[2.17, 30, 1.0], at=[0, 0, 14.3]),
            dict(box=[0.98, 18.6, 0.55], at=[0, 0, 14.3], colour="#f2f2f0"),
            dict(box=[0.98, 0.5, 13.6], at=[0, 9.2, 0.5], colour="#f2f2f0"),
            dict(box=[0.98, 0.5, 13.6], at=[0, -9.2, 0.5], colour="#f2f2f0"),
            dict(box=[3.0, 1.2, 4.6], at=[0, 0, -4.5], colour="#c2c2c4", metal=True),
        ],
        "drw",
        "M4+M6",
        0.3,
        base="54.21 above the desk",
    ),
    look=dict(type="crossfader", cap_color="#19191b", line_color="#f2f2f0"),
    material="plastic, soft to the touch",
    colour="#19191b",
    finish="satin black, soft edges; a white strip over the top and down both ends",
    motion=dict(
        kind="slide",
        axis="along the slot, 45 degrees",
        travel_mm=m4(29.8, "end positions on the scale", 0.6),
        positions=["front left: white dot", "rear right: white ring"],
    ),
    refs=[("B08", "close-up"), ("M4", "from above"), ("M6", "height"), ("B17", "with a finger on it")],
    build=[
        "Body shared by the front and the side outline.",
        "Shallow groove over the top and both ends with a white strip in it.",
    ],
)

# ---- tonearm: pieces in the axes of the arm (y runs from the tail to the head); placed with a quarter turn -------------------------------------
AX, AY, TZ = m4(45.07, "middle of the base"), m4(51.03, "middle of the tube and of the base"), r6(70.4, "middle of the tube")
P.part(
    "arm_base",
    "Arm base",
    "tonearm",
    dict(dia=r6(29.25), h=r6(6.99, "from 52.04 to 59.03")),
    dims=dict(edge_dia=r6(27.55, "z 56.92"), top_dia=r6(22.6)),
    profile=dict(
        kind="revolve",
        rz=R3(
            [[0, 0], [14.625, 0], [13.775, 4.88]]
            + [[11.3 + 2.475 * math.cos(rad(t)), 4.88 + 2.11 * math.sin(rad(t))] for t in range(15, 91, 15)]
            + [[0, 6.99]]
        ),
        c="drw",
        src="M6",
        tol=0.2,
    ),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#242426",
    finish="matt, fine grain",
    detail=["Low round pedestal with a rounded shoulder."],
    refs=[("M6", "outline"), ("B11", "from the rear"), ("B10", "from above")],
    build=["Revolve the profile."],
)
P.part(
    "arm_shaft",
    "Pivot tube of the arm",
    "tonearm",
    dict(dia=est(5.6, "as on the PT01 Scratch, hidden here", 1), h=est(12.0, "only a gap is visible", 3)),
    look=dict(type="tonearm"),
    material="brass (est)",
    colour="#b08d4a",
    finish="plain",
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "from the rest to the end of the record", 15)),
    refs=[("B11", "gap between base and housing"), ("M6", "gap")],
    build=["Round tube in the middle of the base."],
    unknown=["size: hidden"],
)
P.part(
    "arm_bracket",
    "Plate under the arm housing",
    "tonearm",
    dict(w=est(14.0, "hidden under the housing", 4), d=r6(24.24, "x 36.15 to 60.39"), h=r6(1.51, "z 59.45 to 60.96")),
    profile=sol([dict(xy=rr(14.0, 24.24, 3.0, 0, 3.2), h=1.51)], "drw", "M6", 0.4),
    look=dict(type="tonearm"),
    material="sheet steel (est)",
    colour="#8a8a8c",
    finish="bare metal in the shadow",
    refs=[("M6", "thin plate below the housing"), ("B11", "line under the housing")],
    build=["Thin plate between base and housing."],
    unknown=["outline from above"],
)
P.part(
    "arm_spring",
    "Small coil spring under the arm",
    "tonearm",
    dict(dia=r6(3.7, "z 58.25 to 61.99"), h=r6(6.1, "x 61.7 to 67.6")),
    dims=dict(wire_dia=r6(0.36), pitch=r6(0.65)),
    profile=sol(
        [
            dict(
                path=R3([[1.65 * math.cos(rad(a)), 1.65 * math.sin(rad(a)), 0.3 + a / 360 * 0.65] for a in range(0, 3000, 40)]),
                dia=0.36,
            )
        ],
        "drw",
        "M6",
        0.4,
    ),
    look=dict(type="tonearm"),
    material="spring steel (est)",
    colour="#8f8f92",
    finish="bare metal",
    refs=[("M6", "coils in front of the housing"), ("B11", "the same place in the shadow")],
    build=["Coil with nine turns, lies along the arm."],
    unknown=["how its ends are held"],
)
P.part(
    "arm_gimbal",
    "Arm housing (bearing)",
    "tonearm",
    dict(w=sis(30.76, "B10+B11", tol=0.8), d=r6(27.92, "x 31.08 to 59.0"), h=r6(12.72, "z 61.45 to 74.17")),
    dims=dict(
        side_top_z=r6(73.38),
        boss_w=r6(13.81),
        boss_r=r6(6.93),
        boss_out=sis(0.61, "B11+DJ1", tol=0.3),
        screw_hole_dia=r6(5.0),
        pivot_z=r6(66.45),
    ),
    profile=sol(
        [
            dict(
                rz=[[0, 0], [15.38, 0], [15.38, 11.0], [14.9, 11.93], [12, 12.4], [0, 12.72]],
                within=dict(box=[40, 27.92, 30], at=[0, 0, -5]),
            ),
            dict(pts=R3([[-6.93, 0], [6.93, 0], [6.93, 5.0]] + arc(0, 5.0, 6.93, 0, 180, 14)), d=31.98, turn=90),
            cut(cyl=[5.0, 1.4], at=[14.6, 0, 5.0], axis=[1, 0, 0]),
            cut(cyl=[5.0, 1.4], at=[-14.6, 0, 5.0], axis=[-1, 0, 0]),
        ],
        "drw",
        "M6",
        0.3,
        base="61.45 above the desk",
    ),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#242426",
    finish="matt, fine grain",
    detail=["Upright drum; its rear and its front carry a flat arch-shaped face with the bearing screw in a round hole."],
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "from the rest to the end of the record", 15)),
    refs=[("M6", "arch and hole"), ("B11", "from the rear"), ("B10", "from above"), ("DJ1", "drum on both sides of the arm")],
    build=["Drum with two flat arches, a round hole in each."],
)
P.part(
    "pivot_screw",
    "Bearing screw",
    "screw",
    dict(dia=r6(2.1), h=est(0.9, "tip of a pointed screw", 0.4)),
    dims=dict(hole_dia=r6(5.0)),
    profile=dict(kind="revolve", rz=[[0, 0], [1.05, 0], [1.05, 0.6], [0.7, 0.85], [0, 0.9]], c="drw", src="M6", tol=0.2),
    look=dict(type="screw"),
    material="steel",
    colour="#c9c9cb",
    finish="bright",
    refs=[("M6", "small circle in the hole"), ("B11", "bright point in the hole")],
    build=["Small bright cylinder in the hole of the arch."],
    unknown=["slot"],
)
P.part(
    "arm_body",
    "Arm, thick rear part",
    "tonearm",
    dict(w=m4(15.83), d=m4(35.26, "x 28.24 to 63.50"), h=r6(16.4, "z 61.45 to 77.85")),
    dims=dict(waist_w=sis(13.38, "B10+DJ1"), front_chamfer=m4(1.8), rear_chamfer=m4(1.02)),
    profile=sol(
        [
            dict(pts=arch(13.8, 15.4), d=1.2, at=[0, -17.03, 0]),
            dict(pts=arch(15.83, 16.4), d=32.44, at=[0, -0.39, 0]),
            dict(pts=arch(14.0, 15.5), d=1.9, at=[0, 16.68, 0]),
        ],
        "drw",
        "M4+M6",
        0.3,
        base="61.45 above the desk; the point is x 45.87",
    ),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#242426",
    finish="matt, fine grain",
    detail=["Straight sides, half round on top; chamfered at both ends."],
    motion=dict(kind="rotate", axis="x", range_deg=est(20, "lifting height at the head", 8)),
    refs=[("M4", "from above"), ("M6", "from the rear"), ("B10", "from above"), ("B11", "from the rear")],
    build=["Extrude the arch along the arm, chamfer both ends."],
)
P.part(
    "arm_tail",
    "Arm, tail",
    "tonearm",
    dict(w=m4(19.9, "y 41.12 to 60.97"), d=m4(17.89, "x 9.84 to 27.73"), h=r6(18.39, "z 61.45 to 79.84")),
    dims=dict(chamfer=m4(1.0), slot_l=m4(6.86), slot_w=m4(2.95), neck_w=sis(13.0, "B10+DJ1", tol=1)),
    profile=sol(
        [
            dict(pts=arch(19.9, 18.39), d=15.89),
            dict(pts=move(arch(17.9, 17.39), 0, 0.5), d=17.89),
            dict(pts=arch(13.0, 14.9), d=3.0, at=[0, 9.4, 0], colour="#0c0c0d"),
            cut(xy=rr(6.86, 2.95, 1.45, 0, 4.97, 6), h=3, at=[0, 0, 17.3]),
        ],
        "drw",
        "M4+M6",
        0.3,
        base="61.45 above the desk; the point is x 18.785",
    ),
    look=dict(type="counterweight"),
    material="ABS shell, metal block inside (est)",
    colour="#242426",
    finish="matt, fine grain",
    detail=[
        "Takes the place of a counterweight; the balance is fixed.",
        "Flat rear face with a 1 mm chamfer; a small long hole on top near its front edge.",
    ],
    refs=[("M4", "from above with the long hole"), ("M6", "from the rear"), ("B10", "long hole"), ("B11", "from the rear")],
    build=["Extrude the arch, chamfer both ends, cut the long hole."],
)
P.part(
    "arm_collar",
    "Arm, collar of the tube",
    "tonearm",
    dict(w=m4(12.43), d=m4(10.12, "x 63.50 to 73.62"), h=r6(12.6, "z 63.50 to 76.10")),
    dims=dict(chamfer=m4(1.4)),
    profile=sol(
        [dict(pts=arch(12.43, 12.6), d=8.7, at=[0, -0.71, 0]), dict(pts=move(arch(10.2, 11.4), 0, 0.6), d=10.12)],
        "drw",
        "M4+M6",
        0.3,
        base="63.50 above the desk; the point is x 68.56",
    ),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#242426",
    finish="matt, fine grain",
    refs=[("M4", "from above"), ("M6", "from the rear"), ("B10", "from above")],
    build=["Extrude the arch, chamfer its front end."],
)
P.part(
    "arm_tube",
    "Arm tube",
    "tonearm",
    dict(dia=m4(8.14), h=m4(100.33, "visible length, x 73.62 to 173.95")),
    dims=dict(axis_z=r6(70.4)),
    look=dict(type="tonearm"),
    material="aluminium tube (est)",
    colour="#2a2a2d",
    finish="satin black, smoother than the plastic",
    refs=[("M4", "from above"), ("B10", "long highlight"), ("B11", "from the rear")],
    build=["Straight round tube along the arm."],
)
P.part(
    "head_collar",
    "Arm, collar at the head",
    "tonearm",
    dict(w=m4(10.07), d=m4(12.5, "x 173.95 to 186.45"), h=r6(8.14, "z 66.81 to 74.95")),
    dims=dict(top_r=m4(5.03), chamfer=m4(0.77)),
    profile=sol(
        [dict(pts=arch(10.07, 8.14), d=11.73, at=[0, 0.385, 0]), dict(pts=move(arch(8.6, 7.0), 0, 0.5), d=12.5)],
        "drw",
        "M4+M6",
        0.3,
        base="66.81 above the desk; the point is x 180.2",
    ),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#242426",
    finish="matt, fine grain",
    refs=[("M4", "from above"), ("B18", "close-up"), ("B15", "from above")],
    build=["Extrude the arch; it is one piece with the head."],
)
HEAD = lambda u, v: (
    round(183.46 + 0.42262 * u + 0.90631 * v, 3),
    round(47.57 - 0.90631 * u + 0.42262 * v, 3),
)  # u to the rear of the head, v toward its front; it is turned by 25 degrees
P.part(
    "head",
    "Head with finger lift",
    "tonearm",
    dict(w=m4(11.96, "at its rear"), d=m4(41.7), h=r6(10.07, "z 66.81 to 76.88")),
    dims=dict(
        front_w=m4(9.6),
        side_wall_l=m4(24.9, "behind it the side is closed"),
        hood_z=r6(72.7, "lower edge of the front part", 0.4),
        lift_w=m4(5.75),
        lift_reach=m4(28.8, "from the middle line"),
        lift_top_z=r6(81.34),
        lift_low_z=r6(79.29),
        groove_l=m4(6.5, None, 0.4),
        groove_w=m4(1.2, None, 0.3),
        offset_deg=m4(25.0, "against the tube", 0.5),
    ),
    profile=sol(
        [
            dict(xy=[[-5.98, 0], [5.98, 0], [5.98, 24.9], [-5.98, 24.9]], h=10.07, round=0.45),
            dict(xy=[[-5.98, 24.3], [5.98, 24.3], [4.8, 41.7], [-4.8, 41.7]], h=4.17, at=[0, 0, 5.9], round=0.45),
            cut(box=[8.9, 26, 8], at=[0, 14.5, -1.2]),
            cut(box=[1.2, 6.6, 2], r=0.55, at=[0, 38.6, 9.3]),
            dict(
                pts=[[5.0, 0.7], [6.3, 0.7], [6.4, 7.8], [12.6, 12.48], [28.8, 12.48], [28.8, 14.53], [11.9, 14.53], [5.0, 9.6]],
                d=5.75,
                at=[0, 22.0, 0],
                within=dict(
                    xy=R3([[4, 19.12], [25.92, 19.12]] + arc(25.92, 22.0, 2.88, -90, 90, 10) + [[4, 24.88]]), h=30, at=[0, 0, -3]
                ),
            ),
        ],
        "drw",
        "M4+M6",
        0.4,
        base="66.81 above the desk; the point is the middle of its rear edge, y runs to its front",
    ),
    look=dict(type="headshell"),
    material="ABS (est)",
    colour="#242426",
    finish="matt, fine grain, soft edges",
    detail=[
        "Fixed to the arm and turned by 25 degrees: no exchangeable shell.",
        "Closed box behind the finger lift; in front of it only a flat hood, so that one sees through between hood and cartridge.",
        "The finger lift goes up along the rear side, bends and ends round.",
        "A short groove in the front edge of the hood shows where the needle is.",
    ],
    refs=[("B18", "from the side"), ("B15", "from above"), ("M4", "outline"), ("M6", "heights"), ("B10", "from above")],
    build=[
        "Box, hollow from below; flat hood in front of it with the groove.",
        "Bent strip for the finger lift.",
        "Turn the whole by 25 degrees.",
    ],
    unknown=["inside of the box"],
)
P.part(
    "cartridge",
    "Cartridge",
    "tonearm",
    dict(
        w=sis(8.9),
        d=sis(
            30.0,
            how="same cartridge family as on the PT01 Scratch, compared on these photos; pins included",
            tol=0.8,
            src="B18+B15",
        ),
        h=sis(11.2, src="B18", tol=0.6),
    ),
    dims=dict(
        body_l=sis(26.3, "B18", tol=0.8),
        pin_l=sis(3.7, "B18", tol=0.6),
        pin_dia=sis(1.2, "B18", tol=0.3),
        pins=est(4, "two are visible, the family has four", 0),
    ),
    profile=sol(
        [
            dict(side=[[13.1, 4.3], [13.0, 4.9], [10.3, 7.6], [-13.2, 7.6], [-13.2, 0.1], [-2.0, 0.1], [-4.2, 4.2]], w=8.9),
            dict(box=[7.6, 1.2, 3.4], at=[0, 9.0, 7.5]),
            dict(box=[7.6, 1.2, 3.4], at=[0, -6.1, 7.5]),
            dict(box=[6.0, 1.4, 0.5], at=[0, 3.4, 7.5]),
        ]
        + [
            dict(cyl=[1.2, 3.9], at=[a, -13.0, b], axis=[0, -1, 0], colour="#c9b27a", metal=True)
            for a in (-2.0, 2.0)
            for b in (1.6, 3.6)
        ],
        "photo",
        "B18",
        0.6,
        base="62.6 above the desk; the point is the middle of the body",
    ),
    look=dict(type="headshell", style="cartridge"),
    material="plastic, gilt pins",
    colour="#0e0e0f",
    finish="semi-gloss black",
    detail=[
        "Ceramic cartridge of the CZ-800 family: flat black body with a frame on top that snaps into the head.",
        "Bare pins at its rear end.",
    ],
    refs=[("B18", "from the side"), ("B10", "from above"), ("B15", "with the guard")],
    build=["Extrude the side outline, add two posts and the pins."],
    unknown=["snap hooks inside the head", "exact type: not named by the maker"],
)
P.part(
    "stylus",
    "Stylus with its red holder",
    "tonearm",
    dict(w=sis(8.47, tol=0.4), d=sis(17.4, "B18", tol=0.8), h=sis(6.6, "B18", tol=0.6)),
    dims=dict(tip_z=r6(60.0, "arm in its rest", 0.6)),
    profile=sol(
        [
            dict(side=[[8.7, 6.6], [8.35, 3.3], [-6.5, 2.4], [-8.7, 6.5]], w=8.47, round=0.25),
            dict(path=[[0, -0.4, 2.7], [0, 3.0, 2.2], [0, 6.4, 1.2]], dia=0.9, colour="#7a1d16"),
            dict(rz=[[0, 0], [0.18, 0.5], [0.25, 1.4], [0, 1.5]], at=[0.1, 5.7, 0], colour="#d8d8d8"),
        ],
        "photo",
        "B18",
        0.6,
        base="60.2 above the desk; the point is the middle of the red part",
    ),
    look=dict(type="headshell", style="stylus"),
    material="plastic, tip not known",
    colour="#cf231f",
    finish="bright red, slightly see-through",
    refs=[("B18", "from the side with the needle"), ("B10", "red front end"), ("B15", "under its guard")],
    build=["Extrude the side outline.", "Thin lever with the needle under its front end."],
    unknown=["tip shape and material"],
)
R_ = [
    (2023, 98),
    (2023, 116),
    (2140, 116),
    (2150, 110),
    (2160, 93),
    (2164, 75),
    (2161, 58),
    (2152, 42),
    (2138, 30),
    (2122, 23),
    (2100, 21),
    (2072, 19.5),
    (2066, 24),
    (2065, 32),
    (2069, 38),
    (2080, 48),
    (2098, 43.5),
    (2112, 47),
    (2122, 56),
    (2127, 70),
    (2126, 82),
    (2117, 98),
]
P.part(
    "arm_rest",
    "Tonearm rest",
    "tonearm",
    dict(w=m4(5.96), d=ph(20.1, "DJ4+M4", "y 43.6 to 63.7", 0.3), h=ph(28.4, "DJ4", "top at 80.5", 0.5)),
    dims=dict(
        post_dia=ph(6.3, "DJ4", None, 0.4),
        post_y=ph(53.1, "DJ4", None, 0.5),
        hook_low_z=ph(66.8, "DJ4", None, 0.4),
        hook_inner_dia=ph(8.4, "DJ4", "fits round the tube", 0.5),
        lip_z=ph(80.5, "DJ4", None, 0.5),
    ),
    profile=sol(
        [
            dict(cyl=[6.3, 15.4]),
            dict(side=R3([[43.62 + (2164 - a) / 7.03 - 53.1, (219.5 - b) / 7.03] for a, b in R_]), w=5.96, round=0.3),
            dict(
                cyl=[1.6, 5.96],
                at=[-2.98, round(43.62 + (2164 - 2045) / 7.03 - 53.1, 2), round((219.5 - 96) / 7.03, 2)],
                axis=[1, 0, 0],
            ),
        ],
        "photo",
        "DJ4+M4",
        0.4,
        base="face plate; the point is x 155.2, y 53.1",
    ),
    look=dict(type="arm_rest"),
    material="ABS (est)",
    colour="#202022",
    finish="satin black",
    detail=[
        "A round post with a hook in the form of a C on it, open toward the player; the tube snaps in from there.",
        "One piece: no lock and no lid.",
    ],
    refs=[("DJ4", "outline of the hook"), ("B10", "from above"), ("B11", "from the rear"), ("M4", "width"), ("B18", "post")],
    build=["Round post, extrude the outline of the hook along the tube."],
)
P.part(
    "stylus_guard",
    "Stylus guard",
    "other",
    dict(w=ph(9.8, "B15", "just wider than the red part", 0.8), d=ph(17.0, "B15+B11", None, 2), h=ph(8.0, "B11", None, 1.5)),
    dims=dict(wall=est(0.7, "thin moulding", 0.3), window_w=ph(4.5, "B15", "open at the front", 1)),
    profile=sol(
        [
            dict(box=[9.8, 17.0, 8.0], r=1.5, bevel=0.6),
            cut(box=[8.6, 18, 7.2], r=0.8, at=[0, -1.2, 0.8]),
            cut(box=[4.5, 3, 9], at=[0, 8, 2.2]),
        ],
        "photo",
        "B15",
        1.2,
    ),
    look=dict(type="headshell", style="stylus guard"),
    material="plastic",
    colour="#e9e9e6",
    finish="white, slightly see-through",
    detail=["Slips over the stylus for transport; pull it off before use."],
    refs=[("B15", "on the head, from above"), ("B11", "from the rear")],
    build=["Thin open box."],
    unknown=["exact outline"],
)

# ---- lid with its two latches ---------------------------------------------------------------------------------------------------------------------
zl = lambda z: round(z - 50.53, 3)


def lid_chamfer():
    run, rise = 9.18, 10.4
    l = math.hypot(run, rise)
    c, s = rise / l, run / l
    edge = R3(
        [
            [x, v * c]
            for x, v in ((-240, 0), (-76.1, 0), (-54.75, -14.9), (54.75, -14.9), (76.1, 0), (240, 0), (240, 60), (-240, 60))
        ]
    )
    out = [
        cut(pts=edge, d=70, at=A(C + dx * C, C + dy * C, zl(90.4)), axis=[round(dx * c, 5), round(dy * c, 5), round(s, 5)])
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))
    ]
    out += [
        cut(
            pts=R3([[-54.75, 0], [54.75, 0], [54.75, 40], [-54.75, 40]]),
            d=70,
            at=A(C + dx * (C - 14.9), C, zl(75.1)),
            axis=[round(dx * c, 5), 0, round(s, 5)],
        )
        for dx in (1, -1)
    ]
    q = run * math.sqrt(2)
    l = math.hypot(q, rise)
    c, s = rise / l, q / l
    r = 11.5
    tool = R3([[r * math.sin(rad(a)), r * math.cos(rad(a)) * c] for a in range(-45, 46, 9)] + [[60, 60 * c], [-60, 60 * c]])
    m = 13.3 * (1 - math.sqrt(0.5)) + r * math.sqrt(0.5)
    return out + [
        cut(
            pts=tool,
            d=70,
            at=A(C + dx * (C - m), C + dy * (C - m), zl(90.4)),
            axis=[round(dx * c / math.sqrt(2), 5), round(dy * c / math.sqrt(2), 5), round(s, 5)],
        )
        for dx in (1, -1)
        for dy in (1, -1)
    ]


P.part(
    "lid",
    "Lid",
    "other",
    dict(w=cl(330.2, "level with the case", 0.8), d=cl(330.2, "level with the case", 0.8), h=cl(49.97, "z 50.53 to 100.5", 0.8)),
    dims=dict(
        wall_top_z=cl(90.4),
        chamfer_in=cl(9.18, tol=0.5),
        top_z=cl(100.5),
        band_y0=cl(110.0),
        band_y1=cl(220.2),
        band_z=cl(85.4),
        band_slope_y0=cl(87.7, tol=1.5),
        band_slope_y1=cl(242.5, tol=1.5),
        band_wall_top_z=cl(75.1, tol=1),
        corner_r=m4(13.3),
        wall=est(2.4, "usual wall of a moulded cover", 0.7),
        latch_hole_dia=r6(29.9),
    ),
    profile=sol(
        [dict(xy=XY(line(0, 13.3)), h=zl(100.5))]
        + lid_chamfer()
        + [
            cut(
                side=R3(
                    [
                        [87.7 - C, zl(100.5)],
                        [110.0 - C, zl(85.4)],
                        [220.2 - C, zl(85.4)],
                        [242.5 - C, zl(100.5)],
                        [242.5 - C, 80],
                        [87.7 - C, 80],
                    ]
                ),
                w=400,
            ),
            cut(xy=XY(line(2.4, 11.2)), h=zl(72.5) + 5, at=[0, 0, -5]),
            cut(box=[277, 270, 12.0], r=8, at=A(C, C, zl(71.0))),
            cut(box=[300, 56.0, 27.0], r=6, at=A(C, 54.0, zl(71.0))),
            cut(box=[300, 56.0, 27.0], r=6, at=A(C, 276.2, zl(71.0))),
        ]
        + [cut(cyl=[29.9, 12], at=A(C, y, zl(69.4)), axis=[0, s, 0]) for y, s in ((20.0, -1), (310.2, 1))],
        "photo",
        "B14+DJ2",
        1.0,
        base="50.53 above the desk, the edge that rests on the case",
    ),
    look=dict(type="chassis", style="lid"),
    material="ABS (est)",
    colour="#29292b",
    finish="matt black, very fine grain",
    printed=[dict(text="large white maker logo in the sunk band: leave blank", rect=[74.0, 145.0, 256.0, 182.0], src="DJ2+B14")],
    detail=[
        "Same notched outline as the case; top edge with a broad chamfer.",
        "A band across the middle, from left to right, is sunk by 15 mm.",
        "Four blue triangles on top: the unit can stand on the inverted lid, that takes the ledge under the case.",
    ],
    motion=dict(kind="lift off", note="turn both blue knobs, then lift"),
    refs=[
        ("B14", "closed unit"),
        ("DJ2", "from above"),
        ("B12", "walls of the closed unit"),
        ("B13", "from the front"),
        ("DJ5", "inverted, the unit on it"),
        ("M6", "latch in the rear view"),
    ],
    build=[
        "Outline of the case, chamfer with four long and four round tools.",
        "Cut the sunk band and the lower chamfers at its two ends.",
        "Hollow it from below, cut the two round latch holes.",
        "Leave it off in the normal view (shown = false).",
    ],
    unknown=["inside of the lid", "wall thickness"],
)
P.part(
    "lid_foot",
    "Blue triangle on the lid",
    "foot",
    dict(w=cl(45.0, tol=1), d=cl(45.0, tol=1), h=cl(2.1, "1.1 stands out", 0.8)),
    dims=dict(corner_inset=cl(27.9)),
    profile=sol([dict(xy=[[-15, -15], [30, -15], [-15, 30]], h=2.1, round=0.7)], "photo", "B14", 0.8),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#1583d8",
    finish="matt blue",
    detail=["Same shape as the feet under the unit; square corner to the outside."],
    refs=[("B14", "four on the lid"), ("DJ2", "from above"), ("B13", "from the front")],
    build=["Triangle with a rounded edge."],
)
P.part(
    "latch_knob",
    "Latch knob of the lid",
    "knob",
    dict(dia=r6(29.7), h=m4(6.92, "y 9.84 to 16.76")),
    dims=dict(dish_dia=r6(27.7), fin_w=r6(27.4), fin_t=r6(2.4), fin_out=m4(5.0)),
    profile=sol(
        [
            dict(rz=[[0, 0], [14.85, 0], [14.85, 1.6], [14.5, 1.92], [13.85, 1.92], [12.5, 1.2], [8, 0.6], [0, 0.5]]),
            dict(
                xy=rr(27.4, 2.4, 1.1),
                h=6.92,
                within=dict(pts=R3([[-13.7, 0], [13.7, 0], [13.7, 2.2]] + arc(0, 2.2, 13.7, 0, 180, 16, 4.72)), d=20),
            ),
        ],
        "drw",
        "M4+M6",
        0.4,
        base="1.92 behind the wall of the lid",
    ),
    look=dict(type="knob", style="wing"),
    material="plastic",
    colour="#1583d8",
    finish="satin blue",
    detail=["Round dish in the wall with a level fin across it.", "A quarter turn frees the hook."],
    motion=dict(kind="rotate", axis="y", range_deg=est(90, "not stated", 30)),
    refs=[("B14", "knob in the wall"), ("M6", "dish and fin"), ("M4", "from above"), ("B13", "front knob")],
    build=["Dish and rounded fin."],
    unknown=["angle of the turn"],
)
P.part(
    "latch_body",
    "Latch, inner part",
    "hinge",
    dict(
        w=r6(43.4, "x 140.4 to 183.75"), d=m4(7.9, "y 21.3 to 29.2"), h=r6(39.3, "to z 86.77; the end of the hook is hidden", 2)
    ),
    dims=dict(body_w=r6(29.6), body_z0=r6(60.18), body_z1=r6(76.40), eye_z=r6(86.77), hook_w=r6(10.7)),
    profile=sol(
        [
            dict(box=[29.6, 4.3, 16.22], at=[-0.45, 0, 12.71]),
            dict(box=[9.4, 2.05, 14.0], at=[-18.7, -1.1, 0]),
            dict(box=[5.0, 2.05, 4.0], at=[-16.5, -1.1, 11.0]),
            dict(box=[4.4, 5.5, 2.0], at=[-16.2, -3.0, 0]),
            dict(box=[3.9, 3.0, 11.4], r=0.8, at=[0, 0, 27.9]),
            dict(cyl=[5.4, 5.2], at=[0, 0, 20.8], axis=[0, -1, 0], colour="#8a8a8c", metal=True),
            dict(box=[6.47, 7.9, 8.0], at=[15.42, -1.5, 12.71]),
        ],
        "drw",
        "M4+M6",
        0.8,
        base="47.47 above the desk; the point is y 308.0 for the front one",
    ),
    look=dict(type="hinge", style="latch"),
    material="ABS (est), steel screw",
    colour="#1c1c1e",
    finish="satin black",
    detail=[
        "Slides sideways when the knob is turned; its hook goes through the slot of the face plate.",
        "The rear one is the same piece turned by 180 degrees.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=est(6.0, "slot 29 wide, hook 9 to 11 wide", 4)),
    refs=[("M6", "rear view with the latch"), ("M4", "from above"), ("B14", "knob outside"), ("B15", "slot for the hook")],
    build=["Block behind the wall with a hook on one side."],
    unknown=["the end of the hook and the inside of the slot"],
)

# ---- loose pieces --------------------------------------------------------------------------------------------------------------------------------------
P.part(
    "usb_c_cable",
    "USB-C cable",
    "cable",
    dict(dia=est(3.4, "thin black cable, tied in a bag", 0.6), length=est(1000, "not published", 500)),
    dims=dict(coil_w=ph(70, "B13", "as it lies in its bag", 20)),
    profile=sol(
        [
            dict(
                path=R3([[17 * math.cos(rad(a)), 34 * math.sin(rad(a)), 1.8 + a / 360 * 3.3] for a in range(0, 1441, 20)]),
                dia=3.4,
            ),
            dict(box=[10.5, 22, 6.0], r=2.5, at=[30, 6, 0]),
            dict(xy=rr(8.3, 6.6, 0.3, 30, 20.3), h=2.5, at=[0, 0, 1.8], colour="#c4c4c0", metal=True),
            dict(box=[15.0, 24, 7.0], r=2, at=[-32, 0, 0]),
            dict(box=[12.0, 12, 4.5], at=[-32, 18, 1.2], colour="#c4c4c0", metal=True),
        ],
        "photo",
        "B13",
        12,
    ),
    look=dict(type="cable"),
    material="PVC, plated plugs",
    colour="#141415",
    finish="satin black",
    detail=["For charging; the guide asks for 5 V, 2 A."],
    refs=[("B13", "in its bag"), ("M3", "box contents"), ("M7", "5 V, 2 A")],
    build=["Coil with two plugs; lay it beside the unit or leave it out."],
    unknown=["length", "the plug at its other end"],
)
P.part(
    "sticker_sheet",
    "Sheet of stickers",
    "label",
    dict(
        w=ph(260.0, "B04+B13", "against the unit beside it", 40),
        d=ph(185.0, "B04+B13", "against the unit beside it", 35),
        h=est(0.3, "paper", 0.15),
    ),
    profile=sol(
        [dict(box=[260, 185, 0.25], colour="#f1f1ef")]
        + [dict(cyl=[82, 0.05], at=[82, y, 0.25], colour="#26323a") for y in (-45, 46)]
        + [dict(box=[100, 30, 0.05], at=[-75, 68, 0.25], colour="#2c2f33")]
        + [dict(box=[44, 12, 0.05], at=[-38, y, 0.25], colour="#1583d8") for y in (40, 22, 4)]
        + [
            dict(box=[46, 5, 0.05], at=[x, y, 0.25], colour=c)
            for y, c in ((-14, "#1583d8"), (-28, "#2c2f33"), (-42, "#2f8a55"))
            for x in (-96, -40)
        ]
        + [
            dict(cyl=[11, 0.05], at=[x, y, 0.25], colour=c)
            for x in (4, 20)
            for y, c in ((74, "#1583d8"), (56, "#1583d8"), (38, "#2f8a55"), (20, "#2f8a55"), (2, "#2c2f33"), (-16, "#2c2f33"))
        ],
        "photo",
        "B04+B13",
        30,
    ),
    look=dict(type="label"),
    material="paper",
    colour="#f1f1ef",
    finish="satin",
    printed=[dict(text="maker logos on every sticker: leave blank", src="B04")],
    detail=["Two round stickers, one long one, small ones in blue, green, black and white."],
    refs=[("B04", "on the packed unit"), ("B13", "beside the unit")],
    build=["Flat sheet; leave it out in the normal view."],
    unknown=["exact size"],
)

# ---- placement: case ------------------------------------------------------------------------------------------------------------------------------------
CC = m4(165.1)
P.place("case_bottom", "case", CC, CC, FOOT)
P.place("case_top", "case.top", CC, CC, r6(46.07), parent="case")
P.place("face_plate", "plate", CC, CC, r6(50.53), parent="case.top")
P.place(
    "latch_slot",
    "case.latch_front",
    ph(156.0, "B05", "drawing 155.71", 0.4),
    ph(307.6, "B05", "drawing 306.95", 0.4),
    est(41.5, "below the plate", 4),
    parent="case",
)
P.place(
    "latch_slot",
    "case.latch_rear",
    ph(175.0, "B05", "the drawing has it 19 further left", 0.4),
    ph(22.8, "B05", "drawing 23.27", 0.4),
    est(41.5, "below the plate", 4),
    parent="case",
)
P.place(
    "socket_panel", "case.socket_panel", r6(165.05), bo(101.6, "its face lies at y 99.6", 2), r6(12.3), face="rear", parent="case"
)
P.place("handle_bar", "handle.bar", bo(285.6, tol=2), bo(164.85), ph(5.7, "DJ4", None, 0.6), parent="case")
for n, x, y, a in (("rl", 45.6, 54.4, 0), ("rr", 284.6, 54.4, 90), ("fr", 284.6, 275.6, 180), ("fl", 45.6, 275.6, 270)):
    P.place("foot", f"foot_{n}", r6(x), bo(y), 0, rot=a, parent="case")
for i, (x, y) in enumerate(BIG):
    P.place(
        "case_screw",
        f"case.screw_{i + 1}",
        bo(x),
        bo(y),
        est(21.5, "deep in its well", 8),
        face="bottom",
        rot=(20, 65, 10, 40, 75, 30, 50, 5, 15, 80, 35, 60)[i],
        parent="case",
    )
P.place(
    "battery_door",
    "battery_door",
    bo(163.85),
    bo(267.3),
    est(3.91, "its outer side is level with the underside", 0.5),
    face="bottom",
    parent="case",
)
for n, y in (("main", 256.0), ("spare", 276.5)):
    P.place(
        "battery",
        f"battery.{n}",
        est(131.2, "behind the door", 5),
        est(y, "side by side behind the door", 4),
        est(13.5, "in the bay", 3),
        axis=(1, 0, 0),
        parent="case",
    )
P.place("rating_label", "label.rating", bo(164.0, tol=1.5), bo(165.4, tol=2), FOOT, face="bottom", parent="case")
P.place("serial_label", "label.serial", bo(190.7, tol=1.5), bo(145.75, tol=2), FOOT, face="bottom", parent="case")

# ---- placement: socket side --------------------------------------------------------------------------------------------------------------------------------
rear = lambda part, id, x, z, name, **k: P.put(part, id, (r6(x), r6(z)), "rear", name, face="rear", face_y=99.6, **k)
rear("power_switch", "rear.power", 211.165, 13.805, "Power switch", label="POWER", manual_ref="1")
rear("usb_c", "rear.usb_c", 195.28, 16.885, "USB-C, charging", label="USB-C", manual_ref="5")
rear("rca_red", "rear.line_out_r", 182.9, 11.9, "Line out, right", label="R", manual_ref="2")
rear("rca_white", "rear.line_out_l", 168.0, 11.9, "Line out, left", label="L", manual_ref="2")
rear("jack_635", "rear.headphones_635", 151.2, 11.8, "Headphones 6.35 mm", label="HEADPHONES", manual_ref="3")
rear("jack_35", "rear.headphones_35", 132.85, 11.94, "Headphones 3.5 mm", manual_ref="3")
rear("jack_35_in", "rear.stereo_in", 116.95, 11.94, "Stereo input", label="STEREO IN", manual_ref="4")

# ---- placement: deck ------------------------------------------------------------------------------------------------------------------------------------------
P.place("well_lip", "deck.well_lip", CC, CC, est(44.0, "its crest lies at 53.85", 3), parent="case.top")
P.put(
    "platter",
    "deck.platter",
    (CC, CC),
    "deck",
    "Platter",
    z_base=46.5,
    h=r6(3.5, "top edge above the face plate"),
    slipmat=dict(dia=163.6, top_h=3.98, thickness=0.9, color="#1b1b1c"),
    manual_ref="1",
)
P.place("slip_mat", "deck.slip_mat", CC, CC, r6(55.12, None, 0.4), parent="deck.platter")
P.put(
    "spindle",
    "deck.spindle",
    (CC, CC),
    "deck",
    "Centre spindle",
    z_base=55.5,
    h=ph(18.06, "DJ4", "tip above the face plate", 1.0),
)
EX, EY = m4(280.1), m4(51.0)
P.place("adapter_seat", "deck.adapter_seat", EX, EY, est(47.9, "floor not measured", 1.5), parent="case.top")
P.put(
    "adapter",
    "deck.ep_adaptor",
    (EX, EY),
    "deck",
    "45 rpm adapter",
    z_base=48.6,
    h=ph(0.05, "B15", "level with the plate or a little lower", 1),
    manual_ref="5",
)
P.put("speaker_grille", "deck.speaker", (m4(52.0), CC), "deck", "Speaker", z_base=52.04, manual_ref="15")
P.place("speaker_cone", "deck.speaker.cone", m4(52.0), CC, est(46.6, "only darkness is visible", 3), parent="case.top")
P.put(
    "ring_button",
    "deck.bluetooth",
    (m4(255.3), m4(17.3)),
    "deck",
    "Bluetooth",
    z_base=49.05,
    h=r6(2.11, "above the face plate"),
    label="BLUETOOTH",
    light_color="#2a7bff",
    manual_ref="18",
)
P.put(
    "ring_button",
    "deck.usb_record",
    (m4(280.1), m4(17.3)),
    "deck",
    "USB record",
    z_base=49.05,
    h=r6(2.11, "above the face plate"),
    label="USB RECORD",
    light_color="#ff2a2a",
    manual_ref="17",
)
P.place("usb_a", "deck.usb_a", m4(305.2), m4(17.3), est(40.5, "under the cap", 4), parent="case.top")
P.put("usb_cap", "deck.usb_cap", (m4(305.17), m4(17.3)), "deck", "USB port under a rubber cap", z_base=52.04, manual_ref="16")

# ---- placement: strip, start panel, fader plates ---------------------------------------------------------------------------------------------------------------
P.place("control_strip", "strip", m4(SX), m4(SY), r6(51.04, "its top is level with the face plate", 0.3), parent="case.top")
for y, i, n, t, r in KY:
    P.put(
        "knob",
        f"strip.{i}",
        (m4(280.1), m4(y)),
        "strip",
        n,
        z_base=51.1,
        h=r6(11.46, "above the face plate"),
        label=t if i in ("audio", "tone") else f"X-FADER {t}",
        manual_ref=r,
    )
for i, n, y, x, t, r in (
    ("rpm", "Speed switch", 158.18, 277.45, None, "4"),
    ("ultra_pitch", "Ultra pitch", 172.09, 281.9, "ULTRA PITCH", "10"),
):
    P.place("switch_floor", f"strip.{i}.floor", m4(280.1), m4(y), est(49.4, "dark floor", 1), parent="strip")
    P.put(
        "slide_cap",
        f"strip.{i}",
        (m4(x), m4(y)),
        "strip",
        n,
        z_base=50.0,
        h=ph(2.96, "B06+B07", "above the panel", 1),
        manual_ref=r,
        slot=dict(y=y, x0=274.65, x1=285.55, w=5.0),
        **(dict(label=t) if t else {}),
    )
P.put(
    "strip_lamp",
    "strip.lamp",
    (ph(280.3, "B09", None, 0.3), ph(221.9, "B09", None, 0.3)),
    "strip",
    "White lamp",
    z_base=52.0,
    light_color="#ffffff",
)
P.place("pitch_floor", "strip.pitch.floor", m4(280.1), m4(195.9), est(47.0, "dark", 2), parent="strip")
P.put(
    "pitch_cap",
    "strip.pitch",
    (m4(280.1), m4(195.9)),
    "strip",
    "Pitch slider",
    z_base=53.24,
    manual_ref="9",
    slot=dict(x=280.1, y0=182.1, y1=209.7, w=2.95),
)
P.place(
    "start_panel",
    "start",
    m4(165.07),
    ph(ST, "B05", "the drawing and the maker picture have 280.1", 0.5),
    r6(51.04, "its top is level with the face plate", 0.3),
    parent="case.top",
)
P.put(
    "start_button",
    "start.play",
    (m4(165.07), ph(ST, "B05", "the drawing and the maker picture have 280.1", 0.5)),
    "start",
    "Start / stop",
    z_base=49.6,
    h=ph(2.16, "B07+B06", "above the panel", 1),
    light_color="#2a7bff",
    manual_ref="7",
)
for i, n, x, xc, t, r in (
    ("fader_select", "Fader select", 134.87, 136.6, "FADER SELECT", "6"),
    ("fader_reverse", "Fader reverse", 195.32, 193.0, "FADER REVERSE", "8"),
):
    P.place(
        "switch_floor",
        f"start.{i}.floor",
        m4(x),
        ph(ST, "B05", "the drawing and the maker picture have 280.1", 0.5),
        est(49.4, "dark floor", 1),
        parent="start",
    )
    P.put(
        "slide_cap",
        f"start.{i}",
        (m4(xc), ph(ST, "B05", "the drawing and the maker picture have 280.1", 0.5)),
        "start",
        n,
        z_base=50.0,
        h=ph(2.96, "B06+B07", "above the panel", 1),
        label=t,
        manual_ref=r,
        slot=dict(y=ST, x0=round(x - 5.48, 2), x1=round(x + 5.48, 2), w=5.0),
    )
P.place("blank_plate", "fader.blank_plate", m4(50.0), m4(280.0), r6(50.84, "level with the face plate", 0.3), parent="case.top")
P.place("fader_plate", "fader.plate", m4(280.0), m4(280.0), r6(50.84, "level with the face plate", 0.3), parent="case.top")
P.put(
    "fader_cap",
    "fader.crossfader",
    (m4(290.6), m4(269.4)),
    "fader",
    "Crossfader",
    z_base=54.21,
    rot_deg=-45,
    manual_ref="19",
    slot=dict(y=280.0, x0=266.6, x1=293.4, w=2.35),
)
for i, (x, y, a) in enumerate(((67.98, 262.2, 10), (31.6, 298.3, 60), (262.2, 262.2, 30), (298.6, 298.5, 75))):
    P.place(
        "plate_screw",
        f"fader.screw_{i + 1}",
        ph(x, "B05+M4", None, 0.5),
        ph(y, "B05+M4", None, 0.5),
        r6(50.46, "head level with the plate", 0.3),
        rot=a,
        face="top",
        parent="fader.plate" if i > 1 else "fader.blank_plate",
    )

# ---- placement: tonearm, resting -----------------------------------------------------------------------------------------------------------------------------------
Q = dict(rot=270)
P.place("arm_base", "tonearm.base", AX, AY, H, parent="plate")
P.place("arm_shaft", "tonearm.shaft", AX, AY, est(53.3, "hidden in the base", 3), parent="tonearm.base")
P.place("arm_bracket", "tonearm.bracket", AX, AY, r6(59.45), parent="tonearm.shaft", **Q)
P.place("arm_gimbal", "tonearm.gimbal", AX, AY, r6(61.45), parent="tonearm.shaft", **Q)
P.place(
    "arm_spring",
    "tonearm.spring",
    r6(61.6),
    est(51.0, "under the middle of the arm", 3),
    r6(60.12),
    axis=(1, 0, 0),
    parent="tonearm.bracket",
)
for n, y in (("rear", 36.45), ("front", 65.6)):
    P.place(
        "pivot_screw",
        f"tonearm.pivot_screw_{n}",
        AX,
        sis(y, "B11", "in the hole of the arch"),
        r6(66.45),
        face=n,
        parent="tonearm.gimbal",
    )
P.place("arm_body", "tonearm.body", m4(45.87), AY, r6(61.45), parent="tonearm.gimbal", **Q)
P.place("arm_tail", "tonearm.tail", m4(18.785), AY, r6(61.45), parent="tonearm.body", **Q)
P.place("arm_collar", "tonearm.collar", m4(68.56), AY, r6(63.5), parent="tonearm.body", **Q)
P.place("arm_tube", "tonearm.tube", m4(73.62), AY, TZ, axis=(1, 0, 0), parent="tonearm.body")
P.place("head_collar", "tonearm.head_collar", m4(180.2), AY, r6(66.81), parent="tonearm.tube", **Q)
HQ = dict(rot=295)
hx, hy = HEAD(0, 0)
P.place("head", "tonearm.head.shell", m4(hx), m4(hy), r6(66.81), parent="tonearm.tube", **HQ)
hx, hy = HEAD(0, 31.3)
P.place(
    "cartridge", "tonearm.cartridge", sis(hx, "B18+M4"), sis(hy, "B18+M4"), sis(62.6, "B18+M6"), parent="tonearm.head.shell", **HQ
)
hx, hy = HEAD(0, 35.8)
P.place("stylus", "tonearm.stylus", sis(hx, "B18+M4"), sis(hy, "B18+M4"), r6(60.2, None, 0.6), parent="tonearm.cartridge", **HQ)
P.place("arm_rest", "tonearm.rest", m4(155.2), ph(53.1, "DJ4", None, 0.5), H, parent="plate")

# ---- tonearm as the studio reads it --------------------------------------------------------------------------------------------------------------------------------------
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="M4", **k)
tipx, tipy = HEAD(0.1, 41.5)
G(
    "tonearm.arm",
    "Tone arm (straight, pre-balanced)",
    "tonearm",
    (AX, AY),
    [
        "tonearm.base",
        "tonearm.shaft",
        "tonearm.bracket",
        "tonearm.spring",
        "tonearm.gimbal",
        "tonearm.body",
        "tonearm.tail",
        "tonearm.collar",
        "tonearm.tube",
        "tonearm.head_collar",
    ],
    dia=30.76,
    h=27.8,
    manual_ref="2",
    tonearm=dict(
        kind="straight tube, fixed head turned by 25 degrees, pre-balanced, no counterweight",
        pivot=dict(x=45.07, y=51.03),
        effective_length_mm=round(math.hypot(tipx - 45.07, tipy - 51.03), 1),
        offset_angle_deg=25.0,
        pivot_to_spindle_mm=dict(measured=round(math.hypot(45.07 - 165.1, 51.03 - 165.1), 2)),
        rest_stylus=dict(x=tipx, y=tipy),
        arm_axis_h_mm=18.36,
        top_h_mm=27.8,
        tube_dia_mm=8.14,
        tube_path_rest_xy=dict(points=[[73.62, 51.03], [173.95, 51.03]]),
        headshell=dict(
            root_xy=[183.46, 47.57],
            plate_len_mm=41.7,
            plate_w_mm=11.96,
            plate_t_mm=10.07,
            finger_lift_len_mm=28.8,
            color="#242426",
        ),
        arm_rest=dict(x=155.2, y=53.1, h_mm=28.4),
        arm_lift=None,
    ),
)
hx, hy = HEAD(0, 20.85)
G(
    "tonearm.head",
    "Head with cartridge",
    "headshell",
    (m4(hx), m4(hy)),
    ["tonearm.head.shell", "tonearm.cartridge", "tonearm.stylus"],
    w=11.96,
    d=41.7,
    h=29.3,
    rotation_deg=-65.0,
    part_of="tonearm.arm",
)
G("tonearm.arm_rest", "Arm rest", "arm_rest", (m4(155.2), m4(53.1)), ["tonearm.rest"], w=5.96, d=20.1, h=28.4, manual_ref="3")

# ---- placement: loose pieces ------------------------------------------------------------------------------------------------------------------------------------------------------
P.place(
    "lid",
    "lid",
    CC,
    CC,
    r6(50.53),
    shown=False,
    note="clipped on for transport, or under the unit as a stand; left off in the normal view",
)
for n, x, y, a in (("rl", 42.9, 42.9, 0), ("rr", 287.3, 42.9, 90), ("fr", 287.3, 287.3, 180), ("fl", 42.9, 287.3, 270)):
    P.place("lid_foot", f"lid.foot_{n}", cl(x), cl(y), cl(99.5), rot=a, parent="lid", shown=False)
for n, y, yb, a in (("rear", 16.76, 22.2, 180), ("front", 313.44, 308.0, 0)):
    P.place("latch_knob", f"lid.latch_{n}.knob", CC, m4(y), r6(69.4), face=n, parent="lid", shown=False)
    P.place(
        "latch_body",
        f"lid.latch_{n}.body",
        CC,
        m4(yb),
        r6(47.47, "end of the hook not visible", 2),
        rot=a,
        parent="lid",
        shown=False,
    )
hx, hy = HEAD(0, 35.5)
P.place(
    "stylus_guard",
    "accessory.stylus_guard",
    ph(hx, "B15", None, 1.5),
    ph(hy, "B15", None, 1.5),
    ph(59.4, "B11", None, 1.5),
    rot=295,
    parent="tonearm.cartridge",
    shown=False,
    note="for transport only",
)
P.place("usb_c_cable", "accessory.usb_c_cable", 400.0, 90.0, 0, shown=False, note="loose, beside the unit")
P.place("sticker_sheet", "accessory.stickers", 500.0, 230.0, 0, shown=False, note="loose, beside the unit")

# ---- printing ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
WHITE, LV = "#ececec", 0.02
say = lambda t, x0, y0, x1, y1, src="M4", **k: P.text(
    t, [x0, y0, x1, y1], src, color=k.pop("color", WHITE), level=k.pop("level", LV), **k
)
strokes = lambda L, mm, src="M4", color=WHITE, **k: P.print(
    "printed_lines",
    [
        min(min(a, c) for a, b, c, d in L),
        min(min(b, d) for a, b, c, d in L),
        max(max(a, c) for a, b, c, d in L),
        max(max(b, d) for a, b, c, d in L),
    ],
    src,
    points=R3(L),
    line_mm=mm,
    color=color,
    level=k.pop("level", LV),
    **k,
)
fill = lambda L, src="M4", color=WHITE, icon="triangle", **k: P.print(
    "printed_icon",
    [min(a for a, b in L), min(b for a, b in L), max(a for a, b in L), max(b for a, b in L)],
    src,
    icon=icon,
    outline=R3(L),
    color=color,
    level=k.pop("level", LV),
    **k,
)
P.brand([11.89, 10.29, 86.8, 25.55], "M4", "maker logo at the rear left", level=LV)
P.brand([110, 150, 220, 181], "B10", "large maker logo on the slip mat; it turns with the mat", level=3.99)
P.brand([34.0, 264.27, 66.7, 296.9], "M4", "model name in the maker's own letters, at 45 degrees on the round plate", level=LV)
P.brand([251.0, 251.0, 283.0, 284.2], "M4", "logo of the fader partner, at 45 degrees", level=LV)
P.brand([286.4, 286.4, 301.8, 302.4], "M4", "type name of the fader in the partner's letters, at 45 degrees", level=LV)
say("BLUETOOTH", 250.04, 6.38, 260.68, 8.62)
say("USB", 274.27, 6.38, 277.92, 8.62)
say("RECORD", 278.76, 6.38, 286.32, 8.62)
strokes([[255.26, 9.33, 255.26, 12.9]], 0.32, note="from the word to the Bluetooth button")
strokes([[280.1, 9.33, 280.1, 12.9]], 0.39, note="from the word to the record button")
say("X-FADER", 285.55, 75.03, 290.68, 76.44)
say("CUT-IN", 285.2, 76.77, 290.62, 78.62)
say("WIDE", 272.41, 92.53, 276.19, 94.27)
say("SHARP", 284.27, 92.41, 289.2, 94.27)
say("X-FADER", 285.87, 95.29, 290.68, 96.64)
say("CURVE", 285.8, 96.96, 290.68, 98.9)
say("AUDIO", 286.5, 116.51, 290.68, 118.43)
say("MIN", 273.1, 132.2, 276.1, 134.1, "DJ1")
say("MAX", 284.1, 132.2, 287.3, 134.1, "DJ1")
say("TONE", 286.77, 136.57, 290.68, 138.50)
say("LOW", 273.18, 152.09, 276.19, 153.82)
say("HIGH", 284.01, 152.09, 287.54, 153.82)
for t, a, b in (("33", 274.14, 276.32), ("45", 278.95, 281.26), ("78", 284.14, 286.19)):
    say(t, a, 161.45, b, 163.82)
say("ULTRA", 275.30, 166.57, 279.91, 168.43)
say("PITCH", 280.62, 166.57, 284.98, 168.43)
say("ON", 271.51, 171.0, 273.69, 172.92)
say("OFF", 286.64, 171.0, 289.46, 172.92)
say("-%", 277.92, 177.79, 282.80, 179.78)
say("+%", 277.80, 212.86, 282.80, 214.91)
for y, i, *_ in KY:
    P.print(
        "printed_ticks",
        [272.4, round(y - 7.6, 2), 287.8, round(y + 7.1, 2)],
        "M4",
        centre=[280.08, round(y + 0.05, 2)],
        r0=6.1,
        r1=7.55 if i != "tone" else 7.6,
        marks=[[a % 360, 0.7] for a in range(210, 511, 15)],
        color=WHITE,
        level=LV,
        note="21 marks, one every 15 degrees; the first and the last are 1.9 long",
    )
strokes([[280.08, 136.0, 280.08, 138.0]], 0.7, "DJ1", note="longer middle mark over the tone knob")
P.print(
    "printed_icon",
    [272.22, 112.41, 276.06, 114.14],
    "M4",
    icon="flat curve: two lines that cross",
    outlines=[
        [[272.22, 112.5], [273.3, 112.5], [275.0, 114.05], [276.06, 114.05]],
        [[272.22, 114.05], [273.3, 114.05], [275.0, 112.5], [276.06, 112.5]],
    ],
    line_mm=0.3,
    color=WHITE,
    level=LV,
)
P.print(
    "printed_icon",
    [283.95, 112.41, 287.80, 114.14],
    "M4",
    icon="steep curve: a flat top with two steep sides",
    outlines=[[[283.95, 112.5], [287.8, 112.5]], [[284.1, 114.05], [284.8, 112.5]], [[287.65, 114.05], [286.95, 112.5]]],
    line_mm=0.3,
    color=WHITE,
    level=LV,
)
P.print(
    "printed_dots",
    [269.85, 185.25, 290.35, 206.55],
    "M4",
    points=[[270.5, 185.9], [289.7, 185.9], [270.5, 205.9], [289.7, 205.9]],
    dot_mm=1.3,
    color=WHITE,
    level=LV,
    note="large dots of the pitch scale",
)
P.print(
    "printed_dots",
    [270.1, 190.6, 290.1, 201.3],
    "M4",
    points=[[270.5, 191.0], [289.7, 191.0], [270.5, 200.9], [289.7, 200.9]],
    dot_mm=0.85,
    color=WHITE,
    level=LV,
    note="small dots of the pitch scale",
)
P.print(
    "printed_arc",
    [270.05, 195.45, 270.95, 196.35],
    "B09",
    centre=[270.5, 195.9],
    r_outer=0.45,
    arcs=[dict(a0=0, a1=360, w0=0.27, w1=0.27)],
    color=WHITE,
    level=LV,
    note="small open ring at zero",
)
say("0%", 288.56, 195.29, 290.74, 196.45)
fill([[288.76, 194.52], [290.42, 194.52], [289.59, 193.31]])
fill([[288.76, 197.22], [290.42, 197.22], [289.59, 198.43]])
say("FADER", 128.18, 280.06, 134.07, 282.24, "B05")
say("SELECT", 134.78, 280.06, 141.64, 282.24, "B05")
say("FADER", 187.92, 280.06, 193.69, 282.24, "B05")
say("REVERSE", 194.59, 280.06, 202.86, 282.24, "B05")
say("OFF", 189.65, 289.29, 192.66, 290.90, "B05")
say("ON", 198.75, 289.29, 200.87, 290.90, "B05")
fill([[125.42, 285.87], [127.98, 287.35], [127.98, 284.33]], "B05", icon="triangle to the left")
fill([[144.52, 285.87], [141.89, 284.33], [141.89, 287.35]], "B05", icon="triangle to the right")
fill([[161.7, 283.70], [161.7, 287.70], [164.9, 285.70]], "B07", "#2b2b2d", "play sign", level=2.18, on_part="start.play")
strokes(
    [[166.75, 283.70, 166.75, 287.70], [168.4, 283.70, 168.4, 287.70]],
    0.8,
    "B07",
    "#2b2b2d",
    level=2.18,
    on_part="start.play",
    note="pause sign",
)
P.print(
    "printed_dots",
    [258.98, 296.86, 262.9, 300.78],
    "M4",
    points=[[260.94, 298.82]],
    dot_mm=3.9,
    color="#f0f0f0",
    level=LV,
    note="white dot at the front left end of the fader",
)
P.print(
    "printed_arc",
    [297.85, 257.45, 302.75, 262.35],
    "M4",
    centre=[300.3, 259.9],
    r_outer=2.45,
    arcs=[dict(a0=0, a1=360, w0=0.95, w1=0.95)],
    color="#f0f0f0",
    level=LV,
    note="white ring at the rear right end",
)
strokes(
    [[260.74 + 0.4, 282.22 + 0.4, 268.88 - 0.4, 290.30 - 0.4], [269.97 + 0.4, 291.32 + 0.4, 278.12 - 0.4, 299.46 - 0.4]],
    0.95,
    note="thick mark at the front left end",
)
strokes(
    [[282.6, 261.2, 286.4, 265.0], [294.4, 273.0, 299.0, 277.9]],
    0.95,
    "DJ1",
    note="thick mark at the rear right end, partly under the cap",
)
strokes(
    [
        [a + 0.15, b + 0.15, c - 0.15, d - 0.15]
        for a, c, b, d in (
            (266.38, 272.41, 280.49, 286.45),
            (273.82, 279.85, 287.80, 293.88),
            (271.64, 275.87, 278.56, 282.92),
            (277.28, 281.77, 284.27, 288.69),
            (275.23, 279.20, 275.55, 279.59),
            (280.62, 284.72, 281.00, 285.10),
            (278.18, 282.54, 271.90, 276.26),
            (283.95, 288.44, 277.67, 282.03),
            (280.17, 286.13, 266.77, 272.67),
            (287.54, 293.56, 274.08, 280.10),
        )
    ],
    0.4,
    note="five fine marks on each side of the slot",
)
on = lambda t, x0, z0, x1, z1, **k: P.text(t, [x0, z0, x1, z1], "M6", face="rear", color=WHITE, **{"face_y": 99.6, **k})
on("POWER", 207.34, 17.55, 214.70, 20.08)
on("OFF", 206.07, 7.54, 209.45, 9.77)
on("ON", 213.43, 7.54, 215.90, 9.77)
on("USB-C", 191.90, 10.91, 198.48, 13.45)
on("R", 182.13, 18.99, 183.16, 21.16)
on("LINE", 175.32, 18.99, 179.42, 21.16)
on("OUT", 170.86, 18.99, 174.42, 21.16)
on("L", 167.42, 18.99, 168.33, 21.16)
on("HEADPHONES", 134.62, 18.99, 147.34, 21.16)
on("STEREO", 114.78, 16.58, 121.78, 18.81)
on("IN", 112.07, 16.58, 113.81, 18.81)
P.print(
    "printed_lines",
    [168.99, 19.66, 181.41, 20.02],
    "M6",
    face="rear",
    face_y=99.6,
    points=[[180.02, 19.84, 181.41, 19.84], [168.99, 19.84, 170.50, 19.84]],
    line_mm=0.36,
    color=WHITE,
    note="dashes beside LINE OUT",
)
P.print(
    "printed_lines",
    [136.49, 11.8, 145.83, 17.49],
    "M6",
    face="rear",
    face_y=99.6,
    points=[[136.49, 11.85, 145.83, 11.85], [141.1, 11.85, 141.1, 17.49]],
    line_mm=0.3,
    color=WHITE,
    note="line between the two headphone sockets with a stem up to the word",
)
P.brand([140.7, 31.8, 188.8, 41.5], "DJ4", "maker logo on the right wall over the handle", face="right")

# ---- pictures and cameras ------------------------------------------------------------------------------------------------------------------------------------------------------------------------
for q in (
    ("B05", "work/cam-b05p.json", None, "real unit straight from above; outline from 65 edge points, 4 knob tops"),
    ("DJ5", "work/cam-dj5p.json", None, "maker picture, unit on its inverted lid; 13 hand marks at three heights"),
    ("B09", "work/cam-b09.json", None, "real unit, 14 hand marks"),
    ("B12", "work/cam-b12.json", None, "real unit from below, 22 hand marks"),
    ("B01", "work/cam-b01.json", None, "real unit, 14 hand marks, wide-angle phone picture"),
    ("B14", "work/cam-b14.json", None, "closed unit, 35 hand marks; the five heights of the lid come from the same picture"),
):
    if os.path.exists(f"{P.raw}/{q[1]}"):
        P.camera_file(*q)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "DJ1",
        "work/flat.json",
        "maker picture turned upright; the start panel is off here on purpose, the packet follows the real unit",
    )

P.gaps = [
    "The words at the sockets lie on the socket panel, 99.6 mm in front of the rear edge (face_y); the test build draws them at the rear edge.",
    "No picture shows the front or the left side straight on: both are taken from the outline of the top view, the rear view and photos at an angle (B01, B02, B07, B13). No picture shows the inside of the unit.",
    "On the real unit (straight photo B05, also B01 and B07) the whole start panel sits 5.6 mm nearer to the front than in the maker drawing and renders, and the round screws and latch slots differ by up to 3 mm; the packet follows the real unit.",
    "The rear latch slot sits 19 mm further right on the real unit (three photos) than in the drawing and in the maker renders; the packet follows the real unit.",
    "Underside, handle bar, feet, labels and battery door come from one solved photo at an angle: +-1.5 to 2 mm, the relief on the door +-3 mm. The small print of the label is not readable.",
    "Depth of the socket recess (84.7) +-2 mm. Depth of the platter well, adapter tray, switches, latch slots, screw wells and battery bay are estimates: only darkness is visible.",
    "A white lamp near the front end of the blue strip is on the real unit only; what it means is not stated.",
    "The lid was measured on one solved photo of the closed unit (+-0.8 mm); its inside and the end of its latch hook are estimates.",
    "Pivot tube, inner bracket and speaker are hidden or nearly hidden.",
    "Cartridge, stylus and drum were measured on the PT01 Scratch, which carries the same mouldings, and compared on photos of the STX, not measured on it.",
    "USB-C cable, stickers and cells: sizes from one photo or from the name of the cell.",
    "Drive type, cartridge name and platter material are not stated by the maker.",
    "Pages that refused our tool were left alone: Guitar Center, Musician's Friend, Sweetwater, Reverb and eBay listings among them; their links are kept where known.",
]
P.brief = dict(
    summary="Portable battery turntable of 330 x 330 mm in matt black with a wide shallow notch in all four sides, a seven-inch platter, a straight arm with fixed head at the rear left, a perforated speaker field, a blue strip with four knobs and pitch slider on the right, a blue start panel at the front and two round fader plates in the front corners, one of them with a crossfader at 45 degrees. The lid with its two blue latch knobs is a loose piece.",
    start_from="The PT01 Scratch is the nearest finished packet: take over the tonearm pieces only (base, drum, body, tail, tube, head, cartridge). Case, plate, strip, fader and lid follow the profiles here.",
    new_shapes=[
        "Case with a notched outline whose lower half leans in by 40 degrees on all sides, two thin ledges under the wall.",
        "Socket recess that runs 85 mm in with a falling ceiling; handle recess with a flat blue bar.",
        "Brushed face plate with twelve openings, brushing from front to rear.",
        "Honeycomb speaker field that is hollow on the side of the platter.",
        "C-shaped tonearm rest in one piece.",
        "Round fader plate with slanting slot, scale and cap with a white strip.",
        "Lid with a sunk middle band, blue triangles and round latch knobs.",
        "Blue triangle feet.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above; the start button starts and stops it, its blue light is bright while it turns.",
    "Lift the arm out of its hook toward the player; it turns about its pedestal.",
    "The crossfader runs along a line at 45 degrees: white dot at the front left, white ring at the rear right. Fader select chooses the side for left- or right-handed use, fader reverse swaps the ends.",
    "Pitch: rear end is slower, front end is faster; ultra pitch widens 8 to 50 percent.",
    "A twelve-inch record is wider than the unit's platter and covers the strip and the adapter.",
]
if __name__ == "__main__":
    P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
