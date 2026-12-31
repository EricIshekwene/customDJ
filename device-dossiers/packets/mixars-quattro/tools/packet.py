"""MIXARS QUATTRO, 4 channel mixer (2016/2017).
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private folder raw/mixars-quattro)
Places on the top come from the straight-down drawing of the manual (p.5, 5.911 px per mm), checked on 62 printed marks of a real unit photographed from above
(bonedo, 0.15 mm rms). Rear places and most heights come from the rear drawing (p.4). What stands out of the drawings was read on three solved photos.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "mixars-quattro"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- sources ---------------------------------------------------------------------------------------------------------------
MAN = "manual/quattro-manual-multi-language_102317rev.2.pdf"
P.source("M5", MAN, page=5, title="Manual p.5 (EN 4): top view drawing, 2,442 px", tag="drw", tol=0.15)
P.source("M4", MAN, page=4, title="Manual p.4 (EN 3): rear view drawing, 1,930 px", tag="drw", tol=0.25)
for k, n, t in (
    ("M6", 6, "Manual p.6 (EN 5): what the controls do"),
    ("M7", 7, "Manual p.7 (EN 6): USB, FX unit and display"),
    ("SPEC", 11, "Manual p.11 (EN 10): specifications"),
):
    P.source(k, MAN, page=n, title=t)
for k, f, t in (
    ("TECH", "manual/QUATTRO-Tech-Details.pdf", "Maker: technical details, 2017"),
    ("SHEET", "manual/quattro_de_2018.pdf", "Product sheet 2018"),
    ("AF", "audiofanzine_mixars-quattro-258690.jpg", "Maker photo from the front right, 2,000 px, lights on"),
    ("B21", "2021_Clubmixer_review_test-1248351.jpg", "bonedo review: real unit from the front left, lights on"),
    ("B04", "bonedo_04_Mixars_Quattro.jpg", "bonedo review: real unit from the front and above, lights off"),
    ("B05", "bonedo_05_Mixars_Quattro.jpg", "bonedo review: real unit, rear straight"),
    ("B06", "bonedo_06_Mixars_Quattro.jpg", "bonedo review: real unit from straight above, lights off"),
    ("B12", "bonedo_12_Mixars_Quattro.jpg", "bonedo review: real unit close from above"),
    ("B15", "bonedo_15_Mixars_Quattro.jpg", "bonedo review: real unit close from above"),
    ("B18", "bonedo_18_Mixars_Quattro.jpg", "bonedo review: USB doors, encoders and right rear corner close up"),
    ("CFX", "bonedo_Mixars_Quattro_CFX.jpg", "bonedo review: filter knobs and effect keys"),
    ("PERF", "bonedo_Mixars_Quattro_Performance.jpg", "bonedo review: lit pads"),
    ("SFX", "bonedo_Mixars_Quattro_SFX.jpg", "bonedo review: effect section with lit display"),
    ("URR", "marktplaats_93bcdc4f-4169-4b64-9df0-ee59a8eacac2.jpg", "Used unit: rear left close up, sockets and ground posts"),
    ("UFAD", "marktplaats_6d2e9621-45bb-46f2-8bbb-85114329217f.jpg", "Used unit: faders, caps and switches close up"),
    ("ULEFT", "marktplaats_cd6a09cb-7732-40d6-b9bb-0b181ac5d535.jpg", "Used unit: left end"),
    ("UBOX", "marktplaats_5abb43d5-dd77-4ef6-994a-b2b899c93680.jpg", "Used unit: box of the extra crossfader Galileo Essential"),
    ("MREAR", "mixars_QUATTRO_rear_1280x768.png", "Maker picture of the rear"),
    ("MTOP", "mixars_mixars-quattro-top-latest-blue.png", "Maker picture from above (squeezed about 6 % in depth)"),
    ("MANG", "mixars_mixars-quattro-threefourths-latest-blue-1.png", "Maker picture, three-quarter view"),
    ("GREAR", "gear4music_preview_5b85f4.jpg", "Shop: maker picture of the rear"),
):
    P.source(k, f, title=t)
t5 = lambda v, what="", tol=0.15: drw(v, "M5", what, tol)
r4 = lambda v, what="", tol=0.25: drw(v, "M4", what, tol)
ph = lambda v, src, what="", tol=0.5: photo(v, src, what, tol)
R2 = lambda v: round(float(v), 3) + 0.0

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(320.0, "SPEC", "the top panel; the drawing was scaled with it"), t5(
    356.9, "top panel without the ground posts; with them 361.7", 0.3
)
FOOT, ZP = r4(6.25, "case bottom above the desk"), 86.1
H = r4(88.25, "desk to the top face of the panel", 0.3)
HZ = 88.25
YU, YL, YF, XC0, XC1, CB, SH = 8.0, 34.5, 349.5, 5.0, 315.0, 6.25, 1.2
SHEET = est(1.2, "usual steel sheet of a mixer case; no cut edge is seen", 0.3)
P.identity = dict(
    brand="MIXARS",
    model="QUATTRO",
    maker="Mixars",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=pub(2016, "TECH", "the maker's files are of January 2017; the batch list says 2016"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel club mixer"; never as the maker\'s product.',
    colours=["black"],
    editions=[
        "Early pictures (Serato, shops): GATE instead of ECHO, DECK 1 and DECK 3 swapped, no TRANSPORT and USER plates.",
        "Production unit (manual rev. 2, bonedo, used units): ECHO, DECK 3 / DECK 1, plates TRANSPORT and USER. This packet is the production unit.",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t5(3.0, "panel corners", 0.5),
    wall_y=dict(rear=YU, front=YF),
    published=dict(
        width_mm=pub(320, "SPEC"),
        depth_mm=pub(362, "SPEC", "with the ground posts"),
        height_mm=pub(107, "SPEC", "to the pointers of the knobs"),
        weight_kg=pub(5.35, "SPEC"),
    ),
    measured=dict(
        case_width_mm=r4(310.0, "x 5 to 315", 0.4),
        overall_height_mm=r4(107.0, "desk to the pointer ridge of the knobs", 0.4),
        depth_with_ground_posts_mm=t5(361.7, "panel front edge to the ends of the ground posts", 0.4),
        overhang=dict(
            left=r4(5.0),
            right=r4(5.0),
            rear=ph(8.0, "AF+B21", "upper rear wall", 1.0),
            front=ph(7.4, "AF+B04", "front cover", 1.0),
        ),
    ),
    feet=dict(
        count=4,
        dia_mm=18.7,
        centres_mm=[[59.9, 60], [259.9, 60], [59.9, 312], [259.9, 312]],
        note="x from the rear drawing, y estimated: no picture from below exists",
    ),
    engine=dict(
        body_color="#232427",
        face_color="#232427",
        top_color="#2b2c2f",
        legend_color="#e9edf0",
        legend_dim_color="#8f9398",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top panel",
        material="metal sheet, painted",
        finish="fine black texture, satin; the two deck fields and the middle strip are printed darker and smoother",
        color="#2b2c2f",
        src="B06",
    ),
    dict(
        part="case",
        material='metal sheet, painted ("metal case" in the product sheet)',
        finish="fine black texture, dull",
        color="#232427",
        src="B05",
    ),
    dict(part="pads and keys", material="milky plastic", finish="satin, lit from below", color="#dfe4e6", src="B06"),
]
P.specs = dict(
    power="AC 100 to 240 V, 50/60 Hz, 20 W",
    weight_kg=5.35,
    usb="two USB ports on the top, each behind a flap; 10 in / 12 out",
    software="Serato DJ",
    display="2 lines of 8 characters",
    effects="15 effects, synced to the beat",
    crossfader="can be changed; the maker sold the Galileo Essential as an extra",
)
P.io = [
    dict(panel="rear", what=w, count=n)
    for w, n in (
        ("MASTER, XLR male", 2),
        ("MASTER, RCA", 2),
        ("RECORD, RCA", 2),
        ("BOOTH, 1/4 in TRS", 2),
        ("SEND, 1/4 in TRS", 2),
        ("RETURN, 1/4 in TRS", 2),
        ("LINE, RCA", 8),
        ("PHONO / LINE (Serato input), RCA", 8),
        ("ground posts", 4),
        ("PHONO / LINE switches", 4),
        ("MIC 1, XLR and 1/4 in combination", 1),
        ("MIC 2, 1/4 in TRS", 1),
        ("TRIM OUTPUT, sunk control", 1),
        ("POWER switch", 1),
        ("AC IN", 1),
    )
] + [
    dict(panel="top", what="USB", count=2),
    dict(panel="top", what="HEADPHONES 1/4 in", count=1),
    dict(panel="top", what="HEADPHONES 3.5 mm", count=1),
]


# ---- shapes ----------------------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=8):
    return [
        [R2(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n))), R2(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]
        for i in range(n + 1)
    ]


def rrect(x0, y0, x1, y1, r, n=5):
    return (
        arc(x1 - r, y0 + r, r, -90, 0, n)
        + arc(x1 - r, y1 - r, r, 0, 90, n)
        + arc(x0 + r, y1 - r, r, 90, 180, n)
        + arc(x0 + r, y0 + r, r, 180, 270, n)
    )


def rr(w, h, r, x=0, y=0, n=4):
    return rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, r, n)


def circle(cx, cy, dia, n=32):
    return arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1)


def hexa(af):
    r = af / math.sqrt(3)
    return [[R2(r * math.cos(math.radians(60 * i))), R2(r * math.sin(math.radians(60 * i)))] for i in range(6)]


def flute(n, r0, z0, r1, z1, dia, off=0):
    """n round grooves that follow the lean of a knob from (r0, z0) to (r1, z1)"""
    L = math.hypot(r1 - r0, z1 - z0) + 1.5
    q = []
    for i in range(n):
        a = math.radians(off + 360 * i / n)
        c, s = math.cos(a), math.sin(a)
        q.append(
            dict(
                cyl=[dia, R2(L)], at=[R2(r0 * c), R2(r0 * s), z0], axis=[R2((r1 - r0) * c), R2((r1 - r0) * s), z1 - z0], cut=True
            )
        )
    return q


CROSS = lambda s, w, z, h: [
    dict(box=[s, w, h], at=[0, 0, R2(z - h)], cut=True),
    dict(box=[w, s, h], at=[0, 0, R2(z - h)], cut=True),
]
WHITE, BLUEP, DARK, GREYR = "#e9edf0", "#3f97e0", "#1c1d20", "#9aa3a8"
CX, CY = 160.0, 178.45

# ---- case ------------------------------------------------------------------------------------------------------------------
zc = lambda z: R2(z - CB)
hw, zt = 155.0, R2(ZP - CB)
ro = 1.8
U = (
    arc(-hw + ro, ro, ro, 180, 270, 5)
    + arc(hw - ro, ro, ro, 270, 360, 5)
    + [[hw, zt], [hw - SH, zt]]
    + arc(hw - ro, ro, ro - SH, 360, 270, 4)
    + arc(-hw + ro, ro, ro - SH, 270, 180, 4)
    + [[-hw + SH, zt], [-hw, zt]]
)
SIDE = [[R2(y - CY), zc(z)] for y, z in ((YL, CB), (331.5, CB), (331.5, ZP), (YU, ZP), (YU, 35.6), (YL, 34.3))]
VENTY = [R2(134.3 + 5.0 * i) for i in range(20)]
P.part(
    "chassis",
    "Chassis: folded tray, bottom and both ends",
    "chassis",
    dict(
        w=r4(310.0, "x 5 to 315", 0.4),
        d=ph(323.5, "AF+B21", "upper rear wall y 8 to the front edge of the ends y 331.5", 1.5),
        h=r4(79.85, "z 6.25 to the underside of the panel, 86.1", 0.4),
    ),
    dims=dict(
        sheet=SHEET,
        fold_r=r4(1.8, "two long lower edges", 0.4),
        step_z=r4(35.0, "the lower rear third stands back", 0.8),
        step_deep=ph(26.5, "AF+B21", "lower rear wall y 34.5 behind the upper one y 8", 1.5),
        vent_count=ph(20, "AF", "upright slots in the right end", 0),
        vent_w=ph(1.6, "AF", "slot", 0.4),
        vent_h=ph(20.0, "AF", "z 37.7 to 57.7", 1.0),
        vent_pitch=ph(5.0, "AF", "from slot to slot", 0.1),
        vent_first_y=ph(134.3, "AF", "first slot from the rear edge of the panel", 1.0),
        front_flange=ph(4.0, "AF", "the front edges of the ends are folded inward", 1.0),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="photo",
        src="AF+M4",
        tol=0.8,
        base="case bottom, 6.25 above the desk; x and y from the middle of the top panel (160, 178.45)",
        solids=[dict(pts=U, d=340, within=dict(pts=SIDE, d=340, turn=90))]
        + [dict(box=[8, 1.6, 20.0], at=[154, R2(y - CY), zc(37.7)], cut=True) for y in VENTY]
        + [dict(box=[4, SH, R2(zt - 2)], at=[s * 152.5, R2(331.5 - SH / 2 - CY), 1.5]) for s in (-1, 1)],
    ),
    material="steel sheet, painted",
    colour="#232427",
    finish="fine black texture, dull",
    detail=[
        "One tray: the two long lower edges are round folds.",
        "Seen from the end the rear edge has a step: the lower 29 mm stand back by 26.5 mm, so plugs of the lower row stay under the upper row.",
        "20 upright slots in the right end; none in the left end.",
        "Between the ends and the front cover a dark gap of about 4.5 mm runs from the bottom up to z 74; it is black inside, one does not see through it.",
        "On the bottom the rear drawing shows pressed-out fields 1.5 mm deep and flat screw heads.",
    ],
    refs=[
        ("AF", "right end with its slots, step and front gap"),
        ("B21", "left end"),
        ("ULEFT", "left end of a used unit"),
        ("M4", "width, bottom, step"),
    ],
    build=[
        "Pull the U (bottom and ends) along the depth, cut it with the stepped side outline.",
        "Cut 20 slots through the right end.",
        "Fold the front edges of the ends inward by 4 mm.",
    ],
    unknown=["sheet thickness", "the bottom itself: no picture from below was found", "inside parts that carry the panel"],
)
P.place("chassis", "chassis", CX, CY, FOOT, note="x and y are the middle of the top panel")

RX = lambda x: R2(160 - x)  # own x of a rear piece: to the right as one looks from behind


def wallh(L, zm):
    return [circle(RX(x), R2(zm - z), d, 28) for x, z, d in L]


CHX = {3: 93.44, 1: 126.91, 2: 192.85, 4: 226.32}
LINEX, PHONOX, GNDX, SLX = (
    (94.7, 140.6, 186.65, 232.7),
    (80.65, 126.7, 172.6, 218.65),
    (64.9, 110.95, 156.9, 202.9),
    (64.65, 110.7, 156.8, 202.8),
)
RCAU = [(x, z) for q in (LINEX, PHONOX) for x in q for z in (62.1, 48.1)]
UZ0, UZ1 = 35.0, 86.1
UZM = (UZ0 + UZ1) / 2
LZ0, LZ1 = 7.6, 34.4
LZM = (LZ0 + LZ1) / 2
uh = (
    wallh(
        [(x, z, 9.6) for x, z in RCAU]
        + [(x, 62.3, 4.2) for x in GNDX]
        + [(x, 48.6, 9.6) for x in (272.8, 252.8, 48.8)]
        + [(24.7, 52.3, 22.6)],
        UZM,
    )
    + [rr(5.6, 4.0, 0.2, RX(x), R2(UZM - 46.0), 2) for x in SLX]
    + [rr(13.0, 18.8, 0.5, RX(299.9), R2(UZM - 50.1), 2)]
)
UXY = (
    [[-153.7, R2(UZM - UZ1)]]
    + [
        q
        for a, b in ((241, 259), (61, 78.5))
        for q in ([RX(b), R2(UZM - UZ1)], [RX(b), R2(UZM - 84.4)], [RX(a), R2(UZM - 84.4)], [RX(a), R2(UZM - UZ1)])
    ]
    + [[153.7, R2(UZM - UZ1)], [153.7, R2(UZM - UZ0)], [-153.7, R2(UZM - UZ0)]]
)
P.part(
    "rear_wall_upper",
    "Rear wall, upper part",
    "panel",
    dict(w=r4(307.4, "between the two ends", 0.6), hgt=r4(51.1, "z 35 to 86.1", 0.6), protrude=SHEET),
    dims=dict(
        rca_hole_dia=est(9.6, "hidden behind the ring of the socket", 0.6),
        jack_hole_dia=est(9.6, "hidden behind the nut", 0.4),
        mic_hole_dia=est(22.6, "hidden behind the ring of the socket", 1),
        slide_hole_w=r4(5.6, "PHONO / LINE switch"),
        slide_hole_h=r4(4.0, "PHONO / LINE switch"),
        rocker_hole_w=est(13.0, "hidden behind the frame", 0.5),
        rocker_hole_h=est(18.8, "hidden behind the frame", 0.6),
        notch_1=r4(18.0, "x 241 to 259: opening at the upper edge", 0.4),
        notch_2=r4(17.5, "x 61 to 78.5: opening at the upper edge", 0.4),
        notch_deep=r4(1.7, "down to z 84.4", 0.3),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M4",
        tol=0.3,
        base="inside of the wall; x to the right and y down as one looks from behind",
        xy=UXY,
        holes=uh,
    ),
    material="steel sheet, painted",
    colour="#232427",
    finish="fine black texture, dull; white print",
    detail=[
        "Its outside stands 8 mm in front of the rear edge of the top panel: the panel is a roof over the sockets.",
        "Two low notches at the upper edge show light metal tabs of the panel.",
    ],
    refs=[
        ("M4", "places and sizes"),
        ("B05", "whole rear of a real unit"),
        ("MREAR", "maker picture of the rear"),
        ("URR", "close up of the rear"),
    ],
    build=["Flat plate with all openings; its outside at y 8.", "Print the words, then set the sockets."],
    unknown=["openings behind the socket rings"],
)
P.place(
    "rear_wall_upper",
    "rear_wall_upper",
    CX,
    YU + SH,
    R2(UZM),
    face="rear",
    note="x, y, z = middle of its inside; its outside is y 8.0",
)
lh = wallh(
    [(x, 22.7, 9.6) for x in (233.9, 213.9, 48.8, 28.85)]
    + [(x, 22.3, 9.6) for x in (176.7, 163.0, 149.0, 135.1)]
    + [(191.9, 22.4, 5.6)]
    + [(x, 20.3, 19.8) for x in (109.8, 74.8)],
    LZM,
) + [rr(27.6, 20.0, 2, RX(285.7), R2(LZM - 22.2), 2)]
P.part(
    "rear_wall_lower",
    "Rear wall, lower part with the shelf above it",
    "panel",
    dict(
        w=r4(307.4, "between the two ends", 0.6),
        hgt=r4(26.8, "z 7.6 to 34.4", 0.6),
        protrude=ph(26.5, "AF+B21", "the shelf reaches from the lower wall to the upper wall", 1.5),
    ),
    dims=dict(
        sheet=SHEET,
        rca_hole_dia=est(9.6, "hidden behind the ring of the socket", 0.6),
        jack_hole_dia=est(9.6, "hidden behind the nut", 0.4),
        xlr_hole_dia=est(19.8, "hidden behind the ring", 1),
        trim_hole_dia=r4(5.6, "sunk control"),
        inlet_hole_w=est(27.6, "hidden behind the flange", 0.8),
        inlet_hole_h=est(20.0, "hidden behind the flange", 0.8),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M4+AF",
        tol=0.8,
        base="inside of the wall; x to the right and y down as one looks from behind",
        solids=[
            dict(
                xy=[[-153.7, R2(LZM - LZ1)], [153.7, R2(LZM - LZ1)], [153.7, R2(LZM - LZ0)], [-153.7, R2(LZM - LZ0)]],
                holes=lh,
                h=SH,
            ),
            dict(box=[307.4, SH, 26.4], at=[0, R2(LZM - LZ1 + SH / 2), SH]),
        ],
    ),
    material="steel sheet, painted",
    colour="#232427",
    finish="fine black texture, dull; white print",
    detail=[
        "Stands back by 26.5 mm; the shelf over it is the underside of the upper row.",
        "In the straight rear view the shelf shows as a dark line at z 34.3 to 35.6.",
    ],
    refs=[
        ("M4", "places and sizes"),
        ("B05", "whole rear of a real unit"),
        ("AF", "step in the right end"),
        ("MREAR", "maker picture of the rear"),
    ],
    build=["Flat plate with all openings, its outside at y 34.5.", "Shelf from it to the upper wall at z 34.4."],
    unknown=["depth of the step within 1.5 mm: seen only at an angle"],
)
P.place(
    "rear_wall_lower",
    "rear_wall_lower",
    CX,
    YL + SH,
    R2(LZM),
    face="rear",
    note="x, y, z = middle of its inside; its outside is y 34.5",
)
FX0, FX1 = 6.0, 313.7
FXM, FW = R2((FX0 + FX1) / 2), R2(FX1 - FX0)
FH = R2(ZP - CB)
RET = [[0, 3.0], [3.0, 0], [13.5, 0], [13.5, FH], [0, FH]]
P.part(
    "front_cover",
    "Front cover: plate with two short side returns",
    "plate",
    dict(
        w=ph(FW, "B04+AF", "x 6 to 313.7", 1.0),
        hgt=ph(FH, "B04", "z 6.25 to the panel", 1.0),
        protrude=ph(13.5, "AF", "side returns y 336 to 349.5", 1.5),
    ),
    dims=dict(sheet=SHEET, return_chamfer=ph(3.0, "AF", "lower rear corner of each return is cut off", 1.0)),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="photo",
        src="B04+AF",
        tol=1.0,
        base="y 336, the rear edges of the returns; x to the right and y down as one looks at the front",
        solids=[dict(box=[FW, FH, SH], at=[0, 0, R2(13.5 - SH)], r=0.4)]
        + [dict(box=[SH, FH, 13.0], at=[s * (FW / 2 - SH / 2), 0, 0]) for s in (-1, 1)]
        + [dict(box=[4, 4.2, 4.2], turn=0, at=[s * (FW / 2 - SH / 2), FH / 2, -2.1], cut=True) for s in (-1, 1)],
    ),
    material="steel sheet, painted",
    colour="#232427",
    finish="fine black texture, dull; white maker logo in the middle (leave blank)",
    detail=["Two dark pan head screws near the upper edge.", "It comes off to change the crossfader."],
    refs=[("B04", "whole front of a real unit"), ("AF", "right return, gap and screw"), ("B21", "left return")],
    build=["Flat plate at y 349.5 with a return of 13.5 mm at each end.", "Cut the lower rear corner of each return."],
    unknown=["whether it is folded under the bottom"],
)
P.place(
    "front_cover",
    "front_cover",
    FXM,
    336.0,
    R2((CB + ZP) / 2),
    face="front",
    note="x, y, z = middle of its rear edges; its face is y 349.5",
)
P.part(
    "panel_top",
    "Top panel",
    "plate",
    dict(w=W, d=D, h=r4(2.15, "z 86.1 to 88.25: the light line under the edge", 0.3)),
    dims=dict(corner_r=t5(3.0, "outer corners", 0.5), screw_hole_dia=t5(6.4, "countersunk, heads lie level")),
    look=dict(type="plate"),
    material="metal sheet, painted",
    colour="#2b2c2f",
    finish="fine black texture, satin; two deck fields and the middle strip are printed darker and smoother; white and blue print",
    detail=[
        "One flat sheet with square edges and small round corners.",
        "It stands over the case on all sides: 5 mm left and right, 8 mm at the rear, 7.4 mm at the front.",
        "20 black countersunk screws with cross slots lie level in it.",
    ],
    refs=[("M5", "outline and all openings"), ("B06", "real unit from above"), ("AF", "edge and overhang")],
    build=["Plate with one opening for every control.", "Print the fields first, then lines and words."],
    unknown=["whether it is steel or aluminium"],
)
P.place("panel_top", "panel_top", CX, CY, 86.1)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=r4(18.7, "both rear feet", 0.3), h=FOOT),
    dims=dict(edge_r=est(1.0, "not drawn", 0.6)),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve", c="drw", src="M4", tol=0.3, base="desk", rz=[[0, 0], [8.6, 0], [9.35, 0.8], [9.35, 6.25], [0, 6.25]]
    ),
    material="rubber",
    colour="#101011",
    finish="matt",
    refs=[("M4", "width, height and x of both rear feet"), ("AF", "front right foot under the case")],
    build=["Turned disc."],
    unknown=["y of the feet and the screw in them: no picture from below"],
)
for a, x in (("left", 59.9), ("right", 259.9)):
    for b, y in (("rear", 60.0), ("front", 312.0)):
        P.place(
            "foot",
            f"foot_{b}_{a}",
            r4(x, "rear drawing"),
            est(y, "no picture from below; seen in the shade under the case on angled photos", 15),
            0,
            parent="chassis",
        )

# ---- screws ----------------------------------------------------------------------------------------------------------------
P.part(
    "screw_top",
    "Countersunk screw of the top panel",
    "screw",
    dict(dia=t5(6.4, "20 of them"), h=est(1.7, "head of an M3.5 countersunk screw", 0.4)),
    dims=dict(slot_len=t5(3.6, "cross slot", 0.3), slot_w=t5(0.9, "cross slot", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M5",
        tol=0.2,
        base="lower end of the head; its flat face is level with the panel",
        solids=[dict(rz=[[0, 0], [1.6, 0], [3.2, 1.55], [3.2, 1.7], [0, 1.7]])] + CROSS(3.6, 0.9, 1.75, 1.1),
    ),
    material="steel, black",
    colour="#17181a",
    finish="black, slightly shiny",
    refs=[("M5", "places and size"), ("AF", "close up of several"), ("B06", "real unit from above")],
    build=["Cone head with a flat face, cross slot."],
)
for i, (x, y) in enumerate(
    (
        (50.98, 14.36),
        (108.94, 14.34),
        (210.84, 14.34),
        (279.77, 14.34),
        (13.27, 45.04),
        (306.49, 45.05),
        (159.88, 80.53),
        (159.88, 168.43),
        (78.83, 149.96),
        (240.92, 149.95),
        (10.02, 175.94),
        (309.74, 175.94),
        (13.26, 283.34),
        (306.6, 283.4),
        (110.17, 293.31),
        (209.58, 293.31),
        (13.26, 342.54),
        (71.0, 342.6),
        (248.9, 342.6),
        (306.63, 342.6),
    ),
    1,
):
    P.place("screw_top", f"screw_top_{i}", t5(x), t5(y), R2(HZ - 1.68), rot=(37 * i) % 90, face="top")


def pan(id, name, dia, h, n, src, c, refs, what):
    P.part(
        id,
        name,
        "screw",
        dict(dia=c(dia), h=c(h, "", 0.4)),
        dims=dict(slot_len=est(R2(dia * 0.55), "usual cross slot", 0.5)),
        look=dict(type="screw"),
        profile=dict(
            kind="solids",
            c="photo",
            src=src,
            tol=0.4,
            base="face of the sheet",
            solids=[
                dict(
                    rz=[[0, 0], [dia / 2, 0], [dia / 2, R2(h * 0.35)], [R2(dia * 0.4), R2(h * 0.8)], [R2(dia * 0.25), h], [0, h]]
                )
            ]
            + CROSS(R2(dia * 0.55), 0.9, h + 0.05, R2(h * 0.7)),
        ),
        material="steel, black",
        colour="#1b1c1e",
        finish="black, slightly shiny",
        detail=what,
        refs=refs,
        build=["Round head with a cross slot."],
    )


pan(
    "screw_side",
    "High pan head screw of the ends",
    6.0,
    1.9,
    8,
    "AF+M4",
    lambda v, w="", t=0.5: ph(v, "AF", w or "seen from the end", t),
    [("AF", "four at the right end"), ("B21", "left end"), ("M4", "their outline left and right of the case")],
    ["They hold the two rear walls and the front cover to the ends."],
)
pan(
    "screw_edge",
    "Flat pan head screw below the panel edge",
    6.0,
    1.1,
    10,
    "AF+M4",
    lambda v, w="", t=0.5: ph(v, "AF", w or "seen from the end", t),
    [("AF", "five at the right end"), ("B18", "two close up"), ("ULEFT", "left end of a used unit")],
    [
        "A row of five in each end just under the panel.",
        "On the real unit they shine like bare steel, the other screws of the case are black.",
    ],
)
P.parts["screw_edge"].update(colour="#9a9c9d", finish="bright steel", material="steel, bright")
for s, x, f in (("right", XC1, "right"), ("left", XC0, "left")):
    for i, (y, z) in enumerate(((11.0, 63.0), (11.0, 43.1), (38.0, 21.1), (343.0, 67.0)), 1):
        P.place(
            "screw_side",
            f"screw_side_{s}_{i}",
            (x if i < 4 else (313.7 if s == "right" else 6.0)),
            ph(y, "AF", "right end; the left end the same", 1.5),
            ph(z, "AF+M4", "", 0.8 if i < 4 else 2.0),
            face=f,
        )
    for i, y in enumerate((44.0, 95.0, 148.0, 202.5, 282.7), 1):
        P.place(
            "screw_edge",
            f"screw_edge_{s}_{i}",
            x,
            ph(y, "AF", "right end; the left end the same", 1.5),
            ph(75.2, "AF", "", 0.8),
            face=f,
        )
pan(
    "screw_front",
    "Pan head screw of the front cover",
    6.0,
    1.6,
    2,
    "B04+AF",
    lambda v, w="", t=0.6: ph(v, "B04", w or "front of a real unit", t),
    [("B04", "both"), ("AF", "the right one")],
    ["Take these out to reach the crossfader."],
)
for i, x in enumerate((70.0, 248.5), 1):
    P.place("screw_front", f"screw_front_{i}", ph(x, "B04", "", 1.0), YF, ph(75.5, "B04", "", 1.0), face="front")
P.part(
    "screw_rear",
    "Pan head screw of the rear walls and sockets",
    "screw",
    dict(dia=r4(6.0, "all of them", 0.3), h=est(1.6, "usual pan head", 0.4)),
    dims=dict(slot_len=r4(3.4, "cross slot", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M4",
        tol=0.3,
        base="face of the wall",
        solids=[dict(rz=[[0, 0], [3.0, 0], [3.0, 0.6], [2.4, 1.3], [1.5, 1.6], [0, 1.6]])] + CROSS(3.4, 0.9, 1.65, 1.1),
    ),
    material="steel, black",
    colour="#1b1c1e",
    finish="black, slightly shiny",
    refs=[("M4", "places and size"), ("B05", "real unit"), ("MREAR", "maker picture")],
    build=["Round head with a cross slot."],
)
for i, (x, z) in enumerate(
    ((50.8, 76), (109, 76), (210.8, 76), (87.9, 55.2), (133.9, 55.2), (179.8, 55.2), (225.8, 55.2), (34.8, 63.6), (14.9, 40.7)), 1
):
    P.place("screw_rear", f"screw_rear_{i}", r4(x), YU, r4(z), face="rear", rot=(23 * i) % 90)
for i, (x, z) in enumerate(((169.8, 29.4), (141.8, 29.4), (99.9, 30.3), (119.7, 10.6), (64.9, 30.3), (84.8, 10.6)), 10):
    P.place("screw_rear", f"screw_rear_{i}", r4(x), YL, r4(z), face="rear", rot=(23 * i) % 90)

# ---- knobs -----------------------------------------------------------------------------------------------------------------
KRZ = [[0, 0.3], [6.3, 0.3], [6.42, 3.8], [5.5, 17.7], [5.0, 18.3], [0, 18.35]]


def small(id, name, ring, hexc, n):
    P.part(
        id,
        name,
        "knob",
        dict(dia=t5(16.07, "coloured ring", 0.2), h=r4(18.8, "panel to the pointer ridge, z 107.0", 0.3)),
        dims=dict(
            opening_dia=t5(16.7, "dark gap round the ring", 0.3),
            body_dia=r4(12.8, "over the grip at its foot", 0.3),
            top_dia=r4(11.0, "flat top", 0.3),
            pointer_w=r4(1.4, "ridge from the middle to the edge", 0.2),
            pointer_above_top=r4(0.45, "ridge over the flat top", 0.2),
            flutes=ph(14, "AF", "round grooves of the grip", 0),
        ),
        look=dict(type="knob", style="pointer", cap_color="#2a2b2e", body_color="#1c1d1f", pointer_color=ring),
        profile=dict(
            kind="solids",
            c="drw",
            src="M4+M5",
            tol=0.3,
            base="panel surface; the pointer looks to the rear",
            solids=[dict(rz=KRZ, colour="#1c1d1f")]
            + flute(14, 6.95, 4.2, 6.0, 17.6, 1.9, 12.86)
            + [
                dict(rz=[[5.8, 0.3], [8.0, 0.3], [8.0, 1.0], [6.5, 2.5], [6.0, 3.0], [5.8, 0.3]], colour=ring),
                dict(box=[1.4, 5.7, 1.1], at=[0, -3.05, 17.7], r=0.3, colour=ring),
                dict(pts=[[-6.75, 2.2], [-5.95, 18.0], [-5.0, 18.0], [-5.8, 2.2]], d=1.4, turn=90, colour=ring),
            ],
        ),
        material="plastic, soft-touch grip",
        colour="#1c1d1f",
        finish="matt black, " + hexc,
        detail=[
            "A coloured ring lies round the foot and turns with the knob; the same colour is on the pointer.",
            "14 round grooves; the top is flat, dark grey and smooth.",
            "The pointer is a raised ridge on the top that goes on down the side to the ring: from the front of the pointer one sees one unbroken coloured line.",
            "The ring is a cone: 16 mm at the panel, 13 mm where the grip starts, 2.5 mm over the panel.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=t5(300, "end marks at 150 degrees left and right", 4)),
        mount="push fit on the shaft of the pot",
        refs=[("M4", "side outline of nine of them"), ("M5", "plan"), ("AF", "close up"), ("B06", "real unit from above")],
        build=["Turn the outline.", "Cut 14 grooves.", "Set the coloured ring and the pointer."],
        unknown=["shaft"],
    )


small("knob_grey", "Small knob with a grey ring (EQ, microphone, headphones)", GREYR, "light grey ring and pointer", 14)
small("knob_white", "Small knob with a white ring (TRIM, BOOTH)", "#eef0f1", "white ring and pointer", 5)
small("knob_blue", "Small knob with a blue ring (MASTER)", BLUEP, "blue ring and pointer", 1)
TK = dict(r0=9.1, r1=10.8)


def ticks(x, y, a=(0, 150, 210), w=0.62, r0=9.1, r1=10.8):
    P.print(
        "printed_ticks",
        [R2(x - r1), R2(y - r1), R2(x + r1), R2(y + r1)],
        "M5",
        centre=[x, y],
        r0=r0,
        r1=r1,
        marks=[[q, w] for q in a],
        color=WHITE,
    )


SEC = {3: "channel 3", 1: "channel 1", 2: "channel 2", 4: "channel 4"}


def kn(part, id, x, y, sec, nm, lab, ref, **kw):
    P.put(
        part,
        id,
        (t5(x), t5(y)),
        sec,
        nm,
        label=lab,
        scale=dict(dots=3, r_mm=9.9, note="three white strokes: left end, middle, right end"),
        manual_ref=ref,
        **kw,
    )
    ticks(x, y)


for c, x in CHX.items():
    kn("knob_white", f"ch{c}.trim", x, 52.55, SEC[c], f"Trim, channel {c}", "TRIM", "47")
    for k, y, nm in (("hi", 80.51, "HI"), ("mid", 108.5, "MID"), ("low", 136.47, "LOW")):
        kn("knob_grey", f"ch{c}.{k}", x, y, SEC[c], f"{nm}, channel {c}", nm, "46")
for id, part, x, y, sec, nm, lab, ref in (
    ("mic1.level", "knob_grey", 38.06, 25.66, "mic", "Mic 1 level", "MIC 1", "56"),
    ("mic1.tone", "knob_grey", 64.04, 25.67, "mic", "Mic 1 tone", "TONE", "55"),
    ("master.level", "knob_blue", 159.88, 25.57, "master", "Master level", "MASTER", "51"),
    ("master.booth", "knob_white", 159.88, 136.47, "master", "Booth level", "BOOTH", "53"),
    ("phones.mix", "knob_grey", 25.0, 263.36, "phones", "Cue / master mix", "MIX", "26"),
    ("phones.level", "knob_grey", 25.0, 293.32, "phones", "Headphones level", "HEADPHONES", "28"),
):
    kn(part, id, x, y, sec, nm, lab, ref)
BAR = [
    [-8.2, 0],
    [8.2, 0],
    [8.2, 5.9],
    [7.43, 6.6],
    [5.36, 8.66],
    [3.67, 11.5],
    [2.44, 14.9],
    [1.97, 17.7],
    [1.95, 18.2],
    [-1.95, 18.2],
    [-1.97, 17.7],
    [-2.44, 14.9],
    [-3.67, 11.5],
    [-5.36, 8.66],
    [-7.43, 6.6],
    [-8.2, 5.9],
]
P.part(
    "knob_source",
    "Source knob: round base with a narrow bar on top",
    "knob",
    dict(dia=t5(16.0, "round base", 0.2), h=r4(18.75, "to the white mark, z 107", 0.3)),
    dims=dict(
        opening_dia=t5(16.6, "dark gap round the base", 0.3),
        base_top=r4(6.8, "where the hollows meet the outside, z 95", 0.5),
        bar_w=r4(4.0, "bar at the top", 0.3),
        mark_w=t5(0.95, "white mark at the rear end of the bar", 0.15),
        mark_len=t5(3.0, "white mark", 0.3),
    ),
    look=dict(type="rotary_switch", style="bar with a white mark", cap_color="#25262a", body_color="#1b1c1f", positions=4),
    profile=dict(
        kind="solids",
        c="drw",
        src="M4+M5",
        tol=0.4,
        base="panel surface; the mark looks to the rear",
        solids=[
            dict(
                pts=BAR,
                d=17,
                within=dict(rz=[[0, 0.3], [7.9, 0.3], [8.0, 0.8], [7.6, 6.8], [7.35, 17.4], [7.0, 18.0], [0, 18.0]]),
            ),
            dict(box=[0.95, 3.0, 0.35], r=0.3, at=[0, -5.6, 18.0], colour="#f2f4f4"),
            dict(box=[0.95, 0.35, 3.0], at=[0, -7.25, 15.1], colour="#f2f4f4"),
        ],
    ),
    material="plastic",
    colour="#1b1c1f",
    finish="satin black; the hollows shine",
    detail=[
        "A round drum; two deep round hollows leave a bar of 4 mm across the top.",
        "The bar is as long as the drum is wide.",
        "White mark on the rear end of the bar; it runs a few mm down the end.",
    ],
    motion=dict(kind="rotate", axis="z", step_deg=30, note="SOURCE has 4 positions, 5 on channel 4; FX CHANNEL has 8"),
    mount="push fit on a rotary switch",
    refs=[
        ("M4", "outline of four of them from behind"),
        ("M5", "plan"),
        ("AF", "close up of the hollows"),
        ("B04", "real unit from the front"),
    ],
    build=["Turn the drum.", "Cut a hollow from each side until the bar is 4 mm wide.", "Lay the white mark on it."],
    unknown=["exact curve of the hollows"],
)
for c, x in CHX.items():
    P.put(
        "knob_source",
        f"ch{c}.source",
        (t5(x), t5(25.6)),
        SEC[c],
        f"Source, channel {c}",
        label="USB 1",
        positions=["USB 1", "LN", "LN/PH", "USB 2"] + (["MIC 2"] if c == 4 else []),
        rot_deg=-15,
        manual_ref="48",
    )
    ticks(x, 25.6, (-45, -15, 15, 45) + ((75,) if c == 4 else ()), 0.5, 8.6, 10.0)
P.put(
    "knob_source",
    "fx.channel",
    (t5(264.85), t5(268.8)),
    "fx",
    "Effect on channel",
    label="FX CHANNEL",
    positions=["1", "2", "3", "4", "MIC1", "A", "B", "MASTER"],
    rot_deg=-45,
    manual_ref="39",
)
ticks(264.85, 268.8, range(-105, 106, 30), 0.45, 8.6, 10.0)
ERZ = [
    [0, 1.6],
    [7.9, 1.6],
    [8.1, 2.75],
    [7.1, 16.75],
    [6.7, 17.2],
    [6.2, 17.25],
    [5.4, 17.05],
    [4.4, 16.8],
    [3.2, 16.55],
    [2.0, 16.38],
    [1.0, 16.3],
    [0, 16.28],
]
P.part(
    "encoder_knob",
    "Encoder knob with a hollow top",
    "encoder",
    dict(dia=r4(16.2, "grip at its foot", 0.3), h=r4(17.25, "rim of the top, z 105.5", 0.3)),
    dims=dict(
        top_dia=r4(14.2, "rim", 0.3),
        hollow_deep=ph(1.0, "AF", "read from its shade", 0.5),
        flutes=ph(18, "AF", "round grooves", 2),
        opening_dia=est(9.0, "hidden under the ring", 1),
    ),
    look=dict(type="encoder", style="fluted, hollow top, no pointer", cap_color="#2c2d31", body_color="#1c1d1f"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M4+AF",
        tol=0.3,
        base="panel surface",
        solids=[dict(rz=ERZ)] + flute(18, 8.6, 3.4, 7.55, 16.6, 1.6),
    ),
    material="plastic, soft-touch",
    colour="#1c1d1f",
    finish="matt black; the hollow top is smooth and dark grey",
    detail=["No pointer: it turns without end and can be pushed.", "The top is a shallow bowl for the finger tip."],
    motion=dict(kind="rotate", axis="z", endless=True, press_mm=est(0.5, "usual for an encoder with push switch", 0.3)),
    mount="push fit on the encoder shaft",
    refs=[("M4", "outline of LOOP and TIME from behind"), ("M5", "plan"), ("AF", "close up"), ("B18", "real unit close up")],
    build=["Turn the outline with the bowl on top.", "Cut 18 grooves."],
    unknown=["number of grooves within 2"],
)
P.part(
    "encoder_ring",
    "Clear ring under each encoder",
    "ring",
    dict(dia=t5(20.1, "outer edge", 0.2), h=r4(2.05, "z 90.3", 0.3)),
    dims=dict(opening_dia=t5(20.7, "dark gap", 0.4), inner_dia=ph(16.6, "AF", "the grip stands in it", 0.5)),
    look=dict(type="ring"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M5+M4",
        tol=0.3,
        base="panel surface",
        solids=[
            dict(xy=circle(0, 0, 20.1, 56), holes=[circle(0, 0, 15.0, 40)], h=1.2),
            dict(rz=[[7.8, 1.2], [10.05, 1.2], [9.6, 2.05], [7.8, 2.05], [7.8, 1.2]]),
        ],
    ),
    material="milky plastic",
    colour="#8d9693",
    finish="satin, grey-green when it is off",
    detail=["A low sloping collar that stays still while the knob turns."],
    refs=[("AF", "ring under LOOP close up"), ("B06", "real unit from above"), ("B18", "real unit close up")],
    build=["Flat ring with a sloping upper edge."],
    unknown=["whether it can light: no picture shows it lit"],
)
ENC = (
    ("left.library", 25.0, 65.53, "left deck", "Left library and load", "LIBRARY", "BACK", "17"),
    ("left.loop", 55.0, 65.56, "left deck", "Left loop", "LOOP", "ROLL", "16"),
    ("right.library", 264.8, 65.53, "right deck", "Right library and load", "LIBRARY", "BACK", "17"),
    ("right.loop", 294.8, 65.59, "right deck", "Right loop", "LOOP", "ROLL", "16"),
    ("fx.time", 294.75, 268.78, "fx", "Effect time", "TIME", None, "38"),
    ("fx.select", 264.77, 295.75, "fx", "Effect select", "FX SELECT", None, "37"),
)
for id, x, y, sec, nm, lab, sub, ref in ENC:
    P.put("encoder_knob", id, (t5(x), t5(y)), sec, nm, label=lab, manual_ref=ref, **({"sublabel": sub} if sub else {}))
    P.place("encoder_ring", id + ".ring", t5(x), t5(y), H)
    if "library" in id:
        P.print(
            "printed_arc",
            [R2(x - 11.14), R2(y - 11.14), R2(x + 11.14), R2(y + 11.14)],
            "M5",
            centre=[x, y],
            r_outer=11.14,
            arcs=[dict(a0=0, a1=360, w0=0.8, w1=0.8)],
            color=BLUEP,
        )


def bigk(id, name, dia, op, detail, refs, base):
    P.part(
        id,
        name,
        "knob",
        dict(dia=t5(dia, "foot", 0.3), h=ph(14.6, "AF+B21", "flat top over the panel: 13.6 to 16 on two photos", 1.2)),
        dims=dict(
            opening_dia=t5(op, "dark edge round it", 0.3),
            body_dia=t5(13.8, "grip over the grooves", 0.4),
            top_dia=ph(12.8, "AF", "flat top", 0.5),
            pointer_w=t5(1.1, "white line", 0.15),
            pointer_len=t5(7.7, "white line, from the edge to the middle", 0.3),
            flutes=t5(16, "grooves at every 22.5 degrees", 0),
        ),
        look=dict(type="knob", style="white line", cap_color="#2a2b2e", body_color="#1b1c1e", pointer_color="#f2f4f4"),
        profile=dict(
            kind="solids",
            c="photo",
            src="AF+M5",
            tol=0.8,
            base="panel surface; the line looks to the rear",
            solids=[dict(rz=base)]
            + flute(16, 7.35, 1.6, 6.85, 14.2, 1.3, 11.25)
            + [dict(box=[1.1, 6.6, 0.15], r=0.4, at=[0, -3.4, 14.5], colour="#f2f4f4")],
        ),
        material="plastic, soft-touch",
        colour="#1b1c1e",
        finish="matt black, flat dark grey top, white line",
        detail=detail,
        motion=dict(kind="rotate", axis="z", range_deg=t5(300, "the blue ring is open at the front from 150 to 210 degrees", 5)),
        mount="push fit on the shaft of the pot",
        refs=refs,
        build=[
            "Turn the outline.",
            "Cut 16 narrow grooves; they leave a toothed edge round the top.",
            "Lay the white line on the top.",
        ],
        unknown=["height within 1.2 mm: no straight side view shows this knob"],
    )


TOPR = [[7.0, 1.2], [6.9, 1.6], [6.45, 14.2], [6.1, 14.6], [0, 14.6]]
bigk(
    "knob_filter",
    "FILTER knob in its sunk collar",
    20.3,
    20.6,
    ["The grip stands in a low black collar of 20.3 mm; round it lies a broad printed blue ring."],
    [("M5", "plan with grooves and ring"), ("AF", "close up"), ("CFX", "real unit close up"), ("B21", "height")],
    [[0, 0], [10.15, 0], [10.15, 0.5], [9.0, 0.7], [8.2, 0.1], [7.0, 0.1]] + TOPR,
)
bigk(
    "knob_depth",
    "DEPTH knob",
    17.0,
    17.6,
    ["The same grip as FILTER on a smaller foot, without a printed ring."],
    [("M5", "plan with grooves"), ("AF", "close up"), ("SFX", "real unit close up")],
    [[0, 0.2], [8.5, 0.2], [8.4, 0.9]] + TOPR,
)
for c, x in CHX.items():
    P.put(
        "knob_filter",
        f"ch{c}.filter",
        (t5(x), t5(168.39)),
        SEC[c],
        f"Sound texture effect, channel {c}",
        label="FILTER",
        manual_ref="44",
    )
    P.print(
        "printed_arc",
        [R2(x - 11.87), 156.52, R2(x + 11.87), 178.8],
        "M5",
        centre=[x, 168.39],
        r_outer=11.87,
        arcs=[dict(a0=-150, a1=150, w0=1.5, w1=1.5)],
        color=BLUEP,
    )
P.put("knob_depth", "fx.depth", (t5(294.76), t5(295.8)), "fx", "Effect depth", label="DEPTH", manual_ref="36")

# ---- deck lever, USB flaps ---------------------------------------------------------------------------------------------------
P.part(
    "deck_lever",
    "Deck lever: slim round rod that leans to the chosen side",
    "lever",
    dict(
        w=t5(14.8, "slot, along x"),
        d=t5(7.1, "slot, along y"),
        h=ph(17.3, "AF+B18", "upper edge of the tip: z 104.6 to 106.5 on two photos", 1.0),
    ),
    dims=dict(
        opening_w=t5(14.8, "slot with round ends"),
        opening_d=t5(7.1, "slot"),
        opening_corner_r=t5(3.5, "round ends", 0.3),
        rod_dia=r4(4.8, "rod", 0.3),
        lean_deg=ph(12, "AF+B18", "from upright; the drawing shows about 30", 4),
        tip_x=ph(
            5.3, "AF+B18", "middle of the tip beside the middle of the slot: 5.4 left on one photo, 5.2 right on the other", 0.8
        ),
        foot_x=ph(1.7, "AF+B18", "the same where it leaves the panel", 0.8),
    ),
    look=dict(type="paddle_lever", style="slim round rod", cap_color="#1d1e20"),
    profile=dict(
        kind="solids",
        c="photo",
        src="AF+B18",
        tol=0.9,
        base="panel surface; the lever leans to the right (DECK 1, DECK 4)",
        solids=[
            dict(cyl=[4.8, 22.7], bevel=0.3, at=[0.6, 0, -5.4], axis=[0.209, 0, 0.978]),
            dict(xy=rr(17, 9, 4), h=0.8, at=[0, 0, -6.2], colour="#0b0b0c"),
        ],
    ),
    material="metal, black (est)",
    colour="#1d1e20",
    finish="black, shiny along its length, flat tip with a bright edge",
    detail=[
        "A straight rod with a flat end, no ball and no flat paddle.",
        "The slot is black inside.",
        "The manual drawing lets it lean by 30 degrees and end at z 102.6; a maker photo and a photo of a real unit both show about 12 degrees and z 105.",
    ],
    motion=dict(kind="tilt", axis="y", range_deg=ph(24, "AF+B18", "leans the same to both sides", 8), positions=2),
    refs=[("B18", "real unit close up"), ("AF", "close up"), ("M5", "slot from above"), ("M4", "both from behind")],
    build=["Rod of 4.8 mm, turned 12 degrees.", "Slot with round ends, black floor."],
    unknown=["material of the rod"],
)
for s, x, a, b in (("left", 39.9, "DECK 3", "DECK 1"), ("right", 279.7, "DECK 2", "DECK 4")):
    P.put(
        "deck_lever",
        f"{s}.deck",
        (t5(x), t5(47.6)),
        f"{s} deck",
        f"{s.capitalize()} strip: {a} or {b}",
        label=a,
        sublabel=b,
        positions=[a, b],
        manual_ref="15",
    )
DOOR = rr(17.8, 22.9, 2.0)
P.part(
    "usb_frame",
    "Frame of the USB flap",
    "bezel",
    dict(
        w=t5(17.8, "outer edge", 0.2),
        d=t5(22.9, "outer edge", 0.2),
        h=est(0.5, "low round rim; it shows as a light line on photos", 0.4),
    ),
    dims=dict(
        opening_w=t5(17.8, "opening in the panel", 0.3),
        opening_d=t5(22.9, "opening in the panel", 0.3),
        opening_corner_r=t5(2.0, "", 0.4),
        rim_w=t5(1.5, "rim to the well", 0.3),
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M5",
        tol=0.3,
        base="panel surface",
        solids=[
            dict(xy=DOOR, holes=[rr(14.8, 19.9, 0.8)], h=2.4, at=[0, 0, -1.9], round=0.3),
            dict(box=[17.4, 22.5, 0.6], at=[0, 0, -3.6], colour="#0c0c0d"),
        ],
    ),
    material="plastic",
    colour="#1d1e21",
    finish="satin black",
    refs=[("M5", "plan"), ("B18", "both close up"), ("AF", "both from the front right")],
    build=["Ring with round corners in the panel, a well inside it."],
    unknown=["USB socket under the flap: no picture shows a flap open; the manual only says USB cable"],
)
P.part(
    "usb_flap",
    "Flap over a USB socket",
    "cable",
    dict(w=t5(14.0, "flap", 0.2), d=t5(16.5, "flap", 0.2), h=r4(4.05, "finger grip, z 92.3", 0.3)),
    dims=dict(
        grip_dia=t5(12.4, "half round finger grip", 0.4), sunk=est(0.6, "the flat of the flap lies a little under the rim", 0.4)
    ),
    look=dict(type="label", style="hinged flap"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M5+M4",
        tol=0.4,
        base="panel surface",
        solids=[
            dict(box=[14.0, 16.5, 1.2], r=0.5, bevel=0.2, at=[0, 0, -1.8]),
            dict(
                rz=[[0, -1.0], [6.2, -1.0], [5.6, 1.2], [4.2, 2.9], [2.2, 3.8], [0, 4.05]],
                at=[0, 7.6, 0],
                within=dict(box=[14, 13.0, 8], at=[0, 1.4, -1.2]),
            ),
        ],
    ),
    material="plastic",
    colour="#202124",
    finish="satin black",
    detail=[
        "Flat flap with a half dome at its front edge; in front of it is a dark slot for the finger nail.",
        "It swings up at its rear edge.",
        "Through the slot a bit of the bright metal shell of the USB socket is seen below the flap.",
    ],
    motion=dict(kind="hinge", axis="x", range_deg=est(95, "has to clear the plug; no picture shows it open", 20)),
    refs=[("M5", "plan"), ("M4", "height of the grip from behind"), ("B18", "both close up"), ("M7", "what is under it")],
    build=["Flat plate in the well.", "Half dome on its front edge, cut off straight at the front."],
    unknown=["hinge"],
)
for n, x in ((1, 266.3), (2, 293.25)):
    P.place("usb_frame", f"usb{n}.frame", t5(x), t5(25.7), H)
    P.place("usb_flap", f"usb{n}.flap", t5(x + 0.1), t5(24.45), H)
    P.control_of(
        [f"usb{n}.frame", f"usb{n}.flap"],
        f"usb{n}",
        (t5(x), t5(25.7)),
        "usb",
        f"USB {n} behind a flap",
        "socket",
        w=17.8,
        d=22.9,
        h=0.5,
        label=f"USB {n}",
        manual_ref="50" if n == 1 else "49",
    )

# ---- pads and keys -------------------------------------------------------------------------------------------------------------
MILK = "#dfe4e6"


def key(id, name, typ, w, d, h, r, ow, od, inset, src, refs, detail, light, tolh=0.5, more=()):
    P.part(
        id,
        name,
        "pad" if typ == "performance_pad" else "button",
        dict(w=t5(w), d=t5(d), h=ph(h, src, "top over the panel", tolh)),
        dims=dict(
            opening_w=t5(ow, "opening in the panel"),
            opening_d=t5(od, "opening in the panel"),
            opening_corner_r=t5(r + 0.4, "", 0.4),
            corner_r=t5(r, "", 0.4),
            edge_slope=ph(inset, src, "the edge falls away over this width", 0.4),
        ),
        look=dict(type=typ, style="translucent", cap_color=MILK),
        profile=dict(
            kind="solids",
            c="photo",
            src=src + "+M5",
            tol=0.4,
            base="panel surface; the key goes on below it",
            solids=[
                dict(
                    inset=[[0, 0], [0, R2(3 + h * 0.3)], [R2(inset * 0.45), R2(3 + h * 0.75)], [inset, R2(3 + h)]],
                    w=w,
                    d=d,
                    r=r,
                    at=[0, 0, -3],
                )
            ]
            + list(more),
        ),
        light=light,
        material="milky translucent plastic",
        colour=MILK,
        finish="satin; white to light grey when it is off",
        detail=detail,
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "usual for such keys", 0.4)),
        refs=refs,
        build=[
            "Rounded box that goes 3 mm under the panel, with sloping edges.",
            "Lit from below: the whole body glows, brightest at the sloping edge.",
        ],
    )


key(
    "pad",
    "Performance pad",
    "performance_pad",
    20.0,
    20.0,
    2.1,
    0.6,
    21.2,
    21.2,
    0.5,
    "AF+B21",
    [("M5", "plan"), ("AF", "height, red and green"), ("PERF", "real unit, lit"), ("B06", "real unit, off")],
    [
        "Eight pads, four in each deck strip.",
        "Flat top with a small round edge.",
        "The four in the right column of each strip carry dark signs near the lower right corner: plus, minus, CUE, play.",
    ],
    dict(colour="RGB, 16 pads in all with free colours", where="whole pad"),
)
key(
    "key_mode",
    "Key CUES, SAMPLER, SHIFT, SYNC",
    "button",
    20.0,
    9.0,
    1.5,
    0.6,
    21.2,
    10.1,
    0.5,
    "AF+B06",
    [("M5", "plan"), ("AF", "SAMPLER close up"), ("B06", "real unit, off"), ("PERF", "real unit, lit")],
    ["As wide as the pads; dark word in the middle."],
    dict(colour="#8adcff", where="whole key; SHIFT white"),
)
DISH = lambda w, d, h: dict(ball=60, at=[0, 0, R2(h - 0.35 + 0)], cut=True)
key(
    "key_cue",
    "Key with round corners (headphone cue, MASTER cue, FX cue, TAP)",
    "button",
    14.0,
    8.6,
    1.0,
    2.0,
    14.7,
    9.2,
    1.7,
    "AF+B06",
    [("M5", "plan"), ("AF", "close up"), ("B06", "real unit, off"), ("B21", "real unit, lit")],
    [
        "Low pillow: the four sides slope over 1.7 mm to a flat, slightly hollow middle.",
        "The sign (headphones, MASTER, TAP) is dark print.",
    ],
    dict(colour="#5fd0ff", where="whole key"),
)
key(
    "key_texture",
    "Key NOISE, FILTER, ECHO, CRUSH",
    "button",
    9.7,
    8.5,
    1.0,
    2.0,
    10.4,
    9.1,
    1.6,
    "AF+CFX",
    [("M5", "plan"), ("AF", "close up of NOISE and CRUSH"), ("CFX", "real unit close up")],
    ["The same low pillow as the cue keys, nearly square."],
    dict(colour="#5fd0ff", where="whole key"),
)
P.part(
    "key_fx_on",
    "Key FX ON, round",
    "button",
    dict(dia=t5(16.5), h=ph(1.2, "AF+B06", "top over the panel", 0.6)),
    dims=dict(edge_slope=ph(1.4, "AF+B06", "slope round the flat top", 0.4)),
    look=dict(type="button", style="translucent", cap_color=MILK),
    profile=dict(
        kind="revolve",
        c="photo",
        src="AF+B06",
        tol=0.5,
        base="panel surface",
        rz=[[0, -3], [8.25, -3], [8.25, 0.3], [7.8, 0.8], [6.85, 1.2], [0, 1.2]],
    ),
    light=dict(colour="#5fd0ff", where="whole key"),
    material="milky translucent plastic",
    colour=MILK,
    finish="satin",
    detail=["Round key with a sloping edge, in a round black collar."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual for a round key", 0.4)),
    refs=[("M5", "plan"), ("AF", "close up"), ("SFX", "real unit, lit"), ("B06", "real unit, off")],
    build=["Turned disc with a sloping edge."],
)
P.part(
    "fx_on_collar",
    "Collar round FX ON",
    "bezel",
    dict(dia=t5(23.5, "outer edge", 0.3), h=r4(1.25, "low round rim; frames end at z 89.5", 0.5)),
    dims=dict(opening_dia=t5(23.0, "opening in the panel, under the rim", 0.6), inner_dia=t5(17.3, "gap round the key", 0.3)),
    look=dict(type="bezel"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="B06+AF+M5",
        tol=0.4,
        base="panel surface",
        rz=[[8.65, -2], [8.65, -0.3], [9.3, -0.2], [10.3, 1.05], [10.9, 1.25], [11.4, 1.0], [11.75, 0], [11.4, -2], [8.65, -2]],
    ),
    material="plastic",
    colour="#1b1c1e",
    finish="satin black, bright light line on the rim",
    detail=["A round roll outside, a shallow valley between it and the key."],
    refs=[("M5", "circles"), ("AF", "close up"), ("B06", "real unit from above")],
    build=["Turn the outline."],
)
P.place("fx_on_collar", "fx.on.collar", t5(279.85), t5(334.95), H)
PADC = {"A": ["#ff5a45", "#ffae70", "#7f86d8", "#fff06a"], "B": ["#8fd04a", "#f79cc8", "#4fc3f7", "#8a62b8"]}


def on(id, word, box, **kw):
    P.text(word, [R2(v) for v in box], "M5", on=id, color=DARK, **kw)


for s, dx in (("left", 0), ("right", 239.8)):
    sec = f"{s} deck"
    L, Rr = 24.99 + (0 if not dx else -0.03 + 239.8), 54.94 + (0 if not dx else 0.01 + 239.8)
    for id, x, y, lab, ref in (
        ("cues", L, 87.6, "CUES", "19"),
        ("sampler", Rr, 87.6, "SAMPLER", "18"),
        ("shift", L, 212.6, "SHIFT", "22"),
        ("sync", Rr, 212.6, "SYNC", "21"),
    ):
        sub = {"cues": "TRANSPORT", "sampler": "USER"}.get(id)
        P.put(
            "key_mode",
            f"{s}.{id}",
            (t5(x), t5(y)),
            sec,
            f"{s.capitalize()} {lab}",
            label=lab,
            light="#ffffff" if id == "shift" else "#8adcff",
            light_src="M5",
            manual_ref=ref,
            **({"sublabel": sub} if sub else {}),
        )
        w = {"CUES": 8.8, "SAMPLER": 15.4, "SHIFT": 9.2, "SYNC": 8.8}[lab]
        on(f"{s}.{id}", lab, [x - w / 2, y - 1.15, x + w / 2, y + 1.15])
    for n, y in enumerate((111.0, 136.95, 162.98, 188.88)):
        for col, x in (("a", L), ("b", Rr)):
            P.put(
                "pad",
                f'{s}.pad_{2 * n + 1 + (col == "b")}',
                (t5(x), t5(y)),
                sec,
                f'{s.capitalize()} pad {2 * n + 1 + (col == "b")}',
                light=PADC[col.upper()][n],
                light_src="M5",
                manual_ref="20",
            )
    on(f"{s}.pad_2", "+", [Rr + 6.9, 118.0, Rr + 8.8, 119.9])
    on(f"{s}.pad_4", "-", [Rr + 6.9, 144.5, Rr + 8.8, 145.1])
    on(f"{s}.pad_6", "CUE", [Rr + 3.0, 169.7, Rr + 8.9, 171.9])
    P.print(
        "printed_icon",
        [R2(Rr + 6.3), 195.2, R2(Rr + 8.9), 198.1],
        "M5",
        on=f"{s}.pad_8",
        icon="play",
        outline=[[R2(Rr + 6.3), 195.2], [R2(Rr + 8.9), 196.65], [R2(Rr + 6.3), 198.1]],
        color=DARK,
    )


def phones_icon(id, x, y):
    a = [[R2(x + 2.1 * math.sin(math.radians(q))), R2(y - 0.1 - 2.1 * math.cos(math.radians(q)))] for q in range(-100, 101, 20)]
    P.print(
        "printed_path",
        [R2(x - 2.5), R2(y - 2.3), R2(x + 2.5), R2(y + 2.3)],
        "M5",
        on=id,
        points=a,
        line_mm=0.45,
        color=DARK,
        what="headphones: band",
    )
    for s in (-1, 1):
        P.print(
            "printed_line",
            [R2(x + s * 2.0 - 0.5), R2(y + 0.5), R2(x + s * 2.0 + 0.5), R2(y + 2.2)],
            "M5",
            on=id,
            points=[[R2(x + s * 2.15), R2(y + 0.5)], [R2(x + s * 1.75), R2(y + 2.1)]],
            line_mm=0.95,
            color=DARK,
            what="headphones: ear cup",
        )


for c, x in CHX.items():
    P.put(
        "key_cue",
        f"ch{c}.cue",
        (t5(x), t5(198.0)),
        SEC[c],
        f"Cue, channel {c}",
        icon="headphones",
        light="#5fd0ff",
        light_src="AF",
        manual_ref="43",
    )
    phones_icon(f"ch{c}.cue", x, 198.0)
P.put(
    "key_cue",
    "master.cue",
    (t5(159.9), t5(198.0)),
    "master",
    "Master on cue",
    label="MASTER",
    light="#5fd0ff",
    light_src="AF",
    manual_ref="30",
)
on("master.cue", "MASTER", [154.4, 196.85, 165.6, 199.1])
P.put(
    "key_cue",
    "fx.cue",
    (t5(264.82), t5(315.9)),
    "fx",
    "Effect on cue",
    icon="headphones",
    light="#5fd0ff",
    light_src="AF",
    manual_ref="35",
)
phones_icon("fx.cue", 264.82, 315.9)
P.put(
    "key_cue",
    "fx.tap",
    (t5(294.92), t5(315.9)),
    "fx",
    "Tap tempo",
    label="TAP",
    sublabel="AUTO BPM",
    light="#5fd0ff",
    light_src="AF",
    manual_ref="34",
)
on("fx.tap", "TAP", [292.0, 314.9, 297.9, 317.1])
for id, x, y, lab, w in (
    ("noise", 150.45, 158.55, "NOISE", 7.1),
    ("filter", 169.43, 158.55, "FILTER", 7.1),
    ("echo", 150.45, 178.51, "ECHO", 6.8),
    ("crush", 169.43, 178.51, "CRUSH", 7.1),
):
    P.put(
        "key_texture",
        f"texture.{id}",
        (t5(x), t5(y)),
        "texture",
        f"Sound texture {lab}",
        label=lab,
        light="#5fd0ff",
        light_src="AF",
        manual_ref="54",
    )
    on(f"texture.{id}", lab, [x - w / 2, y - 1.15, x + w / 2, y + 1.2])
P.put(
    "key_fx_on",
    "fx.on",
    (t5(279.85), t5(334.95)),
    "fx",
    "Effect on",
    label="FX ON",
    light="#5fd0ff",
    light_src="AF",
    manual_ref="33",
)
on("fx.on", "FX ON", [275.1, 333.7, 284.7, 336.2])

# ---- faders --------------------------------------------------------------------------------------------------------------------
WIDE = [[-10.0, 1.3], [10.0, 1.3], [9.6, 15.5], [8.9, 16.25], [-8.9, 16.25], [-9.6, 15.5]]
NARROW = [[-4.5, 1.3], [4.5, 1.3], [4.3, 4.0], [2.9, 15.2], [2.0, 16.25], [-2.0, 16.25], [-2.9, 15.2], [-4.3, 4.0]]


def cap(id, name, line, n, what):
    CAP = dict(
        w=t5(20.0, "long side", 0.2),
        d=t5(9.0, "short side at its foot", 0.3),
        h=r4(16.25, "top of the cap, z 104.5", 0.3),
        color="#17181a",
        finish="satin",
        line=True,
        line_color=line,
    )
    P.part(
        id,
        name,
        "fader_cap",
        dict(cap=CAP),
        dims=dict(
            foot_above_panel=r4(1.3, "lower edge", 0.3),
            top_l=r4(19.2, "long side at the top", 0.3),
            top_w=ph(5.8, "B04+AF", "short side at the top", 0.6),
            line_w=ph(1.6, "B04", "line on the top and down both ends; drawn 1.0 to 1.2", 0.3),
            slot_w=t5(3.15, "slot in the panel"),
            slot_len=t5(52.0, "channel faders; crossfader 50.5"),
            stem_w=est(1.2, "hidden under the cap", 0.4),
        ),
        look=dict(type="channel_fader"),
        profile=dict(
            kind="solids",
            c="photo",
            src="M4+M5+B04",
            tol=0.4,
            base="panel surface; long side along x, the slot runs along y",
            solids=[
                dict(pts=WIDE, d=12, within=dict(pts=NARROW, d=26, turn=90), round=0.3),
                dict(box=[18.4, 1.6, 0.12], r=0.7, at=[0, 0, 16.2], colour=line),
            ]
            + [
                dict(pts=[[R2(s * a), b] for a, b in ((10.08, 1.4), (9.68, 15.5), (9.3, 15.5), (9.7, 1.4))], d=1.5, colour=line)
                for s in (1, -1)
            ]
            + [dict(box=[1.2, 4.0, 8.0], at=[0, 0, -6.0], colour="#8d8f90", metal=True)],
        ),
        material="ABS",
        colour="#17181a",
        finish="satin black, " + what,
        detail=[
            "A slim saddle: both long sides rise steeply to a flat top 5.8 mm wide with slanting edges.",
            "One line runs over the middle of the top and down both narrow ends.",
        ],
        motion=dict(kind="slide", axis="along the slot", travel_mm=t5(45.0, "scale lines y 224.5 to 269.5", 0.5)),
        mount="pushed on the stem of the fader",
        refs=[
            ("M4", "height and long side: seen behind the MASTER knob"),
            ("M5", "plan"),
            ("UFAD", "used unit close up"),
            ("AF", "close up"),
            ("B04", "real unit from the front"),
        ],
        build=[
            "Take the body both outlines share.",
            "Lay the line on the top and both ends.",
            "Turn it by 90 degrees for the crossfader.",
        ],
        unknown=["stem"],
    )


cap("fader_cap", "Fader cap with a white line (channels and crossfader)", "#f2f3f3", 5, "white line")
cap("fader_cap_blue", "Fader cap with a blue line (SAMPLER)", BLUEP, 1, "blue line")


def fscale(x, col):
    P.print(
        "printed_lines",
        [R2(x - 12.5), 224.3, R2(x + 12.5), 269.7],
        "M5",
        points=[
            q
            for i in range(21)
            for q in (
                [R2(x - (12.5 if i % 2 == 0 else 12.2)), R2(224.5 + 2.25 * i), R2(x - 1.95), R2(224.5 + 2.25 * i)],
                [R2(x + 1.95), R2(224.5 + 2.25 * i), R2(x + (12.5 if i % 2 == 0 else 12.2)), R2(224.5 + 2.25 * i)],
            )
        ],
        line_mm=0.32,
        color=col,
        what="21 lines beside the fader",
    )


for c, x in CHX.items():
    P.put(
        "fader_cap",
        f"ch{c}.fader",
        (t5(x), t5(246.9, "as drawn, any place in the slot is right", 1)),
        SEC[c],
        f"Channel {c} fader",
        slot=dict(x=x, y0=221.0, y1=273.0, w=3.15, r=0.6),
        manual_ref="42",
    )
    fscale(x, WHITE)
P.put(
    "fader_cap_blue",
    "master.sampler",
    (t5(159.88), t5(246.9, "as drawn, any place in the slot is right", 1)),
    "master",
    "Sampler volume",
    label="SAMPLER",
    slot=dict(x=159.88, y0=221.0, y1=273.0, w=3.15, r=0.6),
    manual_ref="31",
)
fscale(159.88, BLUEP)
P.put(
    "fader_cap",
    "crossfader",
    (t5(159.88, "as drawn, any place in the slot is right", 1), t5(328.5)),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=328.5, x0=134.7, x1=185.2, w=3.1, r=0.6),
    manual_ref="32",
)
P.print(
    "printed_lines",
    [137.3, 317.2, 182.7, 339.6],
    "M5",
    points=[[x, a, x, b] for x in (137.5, 160.0, 182.5) for a, b in ((317.2, 326.6), (330.3, 339.6))],
    line_mm=0.45,
    color=WHITE,
    what="end marks and middle of the crossfader",
)


# ---- slide switches --------------------------------------------------------------------------------------------------------------
def sw(id, name, w, d, r, ww, wd, wx, wy, sl, off, line, travel, npos, refs, tw=""):
    """frame with sloping inner sides round a sunk window, and the slider in it"""
    P.part(
        id + "_frame",
        "Frame of the " + name,
        "bezel",
        dict(
            w=t5(w, "outer edge; 17.0 between the dark lines on the real unit" if w > 17 else "outer edge", 0.4),
            d=t5(d, "outer edge", 0.4),
            h=est(0.3, "about level with the panel on two photos", 0.3),
        ),
        dims=dict(
            opening_w=t5(w, "opening in the panel", 0.5),
            opening_d=t5(d, "opening in the panel", 0.5),
            opening_corner_r=t5(r, "", 0.4),
            window_w=t5(ww, "window", 0.2),
            window_d=t5(wd, "window", 0.2),
            slope_deep=est(1.3, "the inner sides slope down to the window; read from the shade", 0.5),
        ),
        look=dict(type="bezel"),
        profile=dict(
            kind="solids",
            c="drw",
            src="M5+AF",
            tol=0.4,
            base="panel surface",
            solids=[
                dict(xy=rr(w - 0.3, d - 0.3, r), h=1.9, at=[0, 0, -1.6]),
                dict(
                    inset=[[R2(min(w - ww, d - wd) / 2 - 0.1), 0], [1.0, 1.35], [1.0, 3]],
                    w=w,
                    d=d,
                    r=max(r - 0.2, 0.3),
                    at=[wx, wy, -1.05],
                    cut=True,
                ),
                dict(box=[ww, wd, 4], r=0.2, at=[wx, wy, -3], cut=True),
                dict(box=[R2(w - 1), R2(d - 1), 0.5], at=[0, 0, -3.4], colour="#0a0a0b"),
            ],
        ),
        material="plastic",
        colour="#242528",
        finish="satin black; the sloping sides catch light",
        detail=["A funnel: a narrow flat rim, then four sloping sides down to a black window."],
        refs=refs,
        build=["Rounded plate, slope cut into it, window through its floor.", "Black floor 3 mm down."],
        unknown=["depth of the window"],
    )
    P.part(
        id + "_slider",
        "Slider of the " + name,
        "switch",
        dict(
            w=t5(sl[0], "slider", 0.3),
            d=t5(sl[1], "slider", 0.3),
            h=est(-0.7, "its top lies UNDER the panel (minus), near the floor of the funnel; read from its shade", 0.5),
        ),
        dims=dict(
            line_w=t5(line[0], "white line", 0.15),
            line_d=t5(line[1], "white line", 0.2),
            rest_offset=t5(2.0, "place of the slider as drawn, from the middle of the window", 0.3),
        ),
        look=dict(type="switch", style="slide", cap_color="#2a2b2e"),
        profile=dict(
            kind="solids",
            c="drw",
            src="M5+AF",
            tol=0.4,
            base="panel surface; origin is the middle of the frame",
            solids=[
                dict(box=[sl[0], sl[1], 2.0], r=0.3, bevel=0.2, at=[off[0], off[1], -2.75]),
                dict(box=[line[0], line[1], 0.1], r=0.3, at=[off[0], off[1], -0.8], colour="#f4f5f5"),
            ],
        ),
        material="plastic",
        colour="#2a2b2e",
        finish="satin black, white line",
        motion=dict(
            kind="slide", axis=tw or "x", travel_mm=est(travel, "window minus slider, less a little play", 0.8), positions=npos
        ),
        refs=refs,
        build=["Block in the window with a raised white line."],
    )


SREF = [("M5", "plan"), ("AF", "assign switches close up"), ("B06", "real unit from above"), ("UFAD", "used unit close up")]
sw("switch_wide", "wide slide switch", 17.8, 13.5, 1.8, 11.3, 7.1, 0, 0, (5.4, 6.5), (-1.95, 0), (1.0, 4.7), 4.6, 3, SREF)
sw(
    "switch_split",
    "SPLIT CUE switch",
    14.0,
    9.5,
    1.0,
    11.4,
    7.2,
    0.1,
    0,
    (5.4, 6.6),
    (-1.85, 0),
    (1.0, 4.7),
    4.6,
    2,
    [("M5", "plan"), ("B06", "real unit from above"), ("B04", "real unit from the front")],
)
sw(
    "switch_talkover",
    "TALKOVER switch",
    9.8,
    14.3,
    1.0,
    7.0,
    11.4,
    0,
    0,
    (6.6, 5.2),
    (0, 1.85),
    (4.6, 1.0),
    4.6,
    3,
    [("M5", "plan"), ("B06", "real unit from above"), ("B12", "real unit close up")],
    "y",
)
for id, part, x, y, sec, nm, lab, pos, ref in [
    (
        "mic1.talkover",
        "switch_talkover",
        18.0,
        25.75,
        "mic",
        "Mic 1 talkover, on, off",
        "TALKOVER",
        ["TALKOVER", "ON", "OFF"],
        "14",
    ),
    ("phones.split", "switch_split", 25.0, 236.65, "phones", "Split cue", "SPLIT CUE", ["OFF", "ON"], "24"),
    (
        "crossfader.curve",
        "switch_wide",
        55.1,
        236.6,
        "crossfader",
        "Crossfader curve",
        "CROSSFADER CURVE",
        ["hard", "middle", "soft"],
        "23",
    ),
    (
        "crossfader.reverse",
        "switch_wide",
        55.1,
        263.5,
        "crossfader",
        "Crossfader reverse",
        "CROSSFADER REVERSE",
        ["OFF", "ON"],
        "25",
    ),
    (
        "upfader.curve",
        "switch_wide",
        55.1,
        293.45,
        "faders",
        "Channel fader curve",
        "UPFADER CURVE",
        ["hard", "middle", "soft"],
        "27",
    ),
] + [
    (f"ch{c}.assign", "switch_wide", x, 293.4, SEC[c], f"Channel {c} to crossfader side", "THRU", ["A", "THRU", "B"], "41")
    for c, x in CHX.items()
]:
    P.place(part + "_frame", id + ".frame", t5(x), t5(y), H)
    P.put(part + "_slider", id, (t5(x), t5(y)), sec, nm, label=lab, positions=pos, manual_ref=ref)

# ---- display, meters, headphone sockets ----------------------------------------------------------------------------------------------
P.part(
    "display_frame",
    "Frame of the display",
    "bezel",
    dict(w=t5(52.4, "outer edge", 0.2), d=t5(30.5, "outer edge", 0.2), h=est(0.6, "low rim; light line on photos", 0.4)),
    dims=dict(
        opening_w=t5(52.4, "opening in the panel", 0.4),
        opening_d=t5(30.5, "opening in the panel", 0.4),
        opening_corner_r=t5(1.5, "", 0.4),
        lens_w=t5(48.8, "edge of the clear pane", 0.2),
        lens_d=t5(26.6, "edge of the clear pane", 0.2),
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M5",
        tol=0.3,
        base="panel surface",
        solids=[dict(xy=rr(52.2, 30.3, 1.4), holes=[rr(48.8, 26.6, 0.4)], h=2.4, at=[0, 0, -1.8], round=0.25)],
    ),
    material="plastic",
    colour="#1b1c1e",
    finish="satin black",
    refs=[("M5", "plan"), ("AF", "close up"), ("B06", "real unit from above")],
    build=["Rounded frame that holds the pane."],
)
P.part(
    "display",
    "Display: dark pane over a blue character display",
    "display",
    dict(w=t5(48.8, "pane", 0.2), d=t5(26.6, "pane", 0.2), h=est(0.0, "the pane lies about level with the panel", 0.5)),
    dims=dict(
        window_w=ph(41.4, "B06", "clear window", 0.4),
        window_d=ph(18.8, "B06", "clear window", 0.5),
        window_corner_r=ph(1.0, "B06", "", 0.4),
        window_deep=ph(2.5, "AF+B21", "the glass lies under the pane: read from the shift of its edge", 1.0),
        rows=pub(2, "M7", "", 0),
        characters=ph(8, "SFX+AF", "in a row", 0),
        character_w=t5(3.0, "cell; pitch 3.55", 0.3),
        character_h=t5(5.2, "cell; pitch 6.7", 0.5),
    ),
    look=dict(
        type="display",
        style="black pane, blue display behind it",
        screen_w=41.4,
        screen_d=18.8,
        text_color="#bfe6ff",
        back_color="#1c3fb4",
        lines=["FILTER", "120 2000"],
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B06+M5",
        tol=0.4,
        base="panel surface",
        solids=[
            dict(xy=rr(48.6, 26.4, 0.4), holes=[rr(41.4, 18.8, 1.0, -0.3, -0.3)], h=1.5, at=[0, 0, -1.5], colour="#121315"),
            dict(box=[43, 20, 0.8], at=[-0.3, -0.3, -3.3], colour="#1c3fb4", glow=0.6),
            dict(box=[41.4, 18.8, 0.5], at=[-0.3, -0.3, -1.2], colour="#20242c", alpha=0.35),
        ],
    ),
    light=dict(colour="#2f62ff", where="background; characters nearly white"),
    material="clear plastic pane printed black behind, character display",
    colour="#121315",
    finish="glossy pane",
    detail=[
        "Blue background, light characters of 5 x 7 dots, two lines of eight.",
        "Seen from the side the background turns amber.",
        "BPM and BEAT/TIME are printed on the pane below the window.",
        "Off, the window is an even light grey.",
    ],
    refs=[("SFX", "real unit, lit"), ("AF", "lit, close up"), ("B06", "real unit, off"), ("M7", "what it shows")],
    build=["Black pane with a clear window.", "Blue glowing plate 2.5 mm under it, two lines of characters."],
)
P.place("display_frame", "fx.display.frame", t5(279.9), t5(240.05), H)
P.put("display", "fx.display", (t5(279.8), t5(240.0)), "fx", "Effect display", label="BPM", sublabel="BEAT/TIME", manual_ref="40")
LEDC = ["#ff4a2a"] * 2 + ["#ffab2e"] * 2 + ["#8fe03a"] * 6


def meter(id, name, y0, y1, w, led0, what, W=lambda v, n, *t: t5(v, n, *t)):
    P.part(
        id,
        name,
        "lens",
        dict(
            w=W(w, "dark strip", 0.2),
            d=t5(R2(y1 - y0), "dark strip", 0.2),
            h=est(0.2, "its face is about level with the panel", 0.3),
        ),
        dims=dict(
            opening_w=W(w, "slot in the panel", 0.3),
            opening_d=t5(R2(y1 - y0), "slot in the panel"),
            opening_corner_r=t5(R2(w / 2 - 0.05), "round ends"),
            led_w=t5(1.5, "lit window"),
            led_d=t5(4.7, "lit window"),
            led_pitch=t5(7.0, "from light to light", 0.03),
            leds_below_window_top=est(-0.05, "printed windows, drawn on the face", 0.1),
        ),
        look=dict(type="led_meter", style="dark strip with ten windows"),
        profile=dict(
            kind="solids",
            c="drw",
            src="M5",
            tol=0.3,
            base="panel surface",
            solids=[dict(xy=rr(w - 0.1, R2(y1 - y0 - 0.1), R2(w / 2 - 0.1)), h=1.7, at=[0, 0, -1.5], colour="#1f2022")]
            + [
                dict(box=[1.5, 4.7, 0.06], r=0.3, at=[0, R2(led0 + 2.35 + 7.0 * i - (y0 + y1) / 2), 0.16], colour="#4a4d4c")
                for i in range(10)
            ],
        ),
        light=dict(colour="two red, two amber, six green, from the rear", where="ten windows"),
        material="smoked plastic strip",
        colour="#1f2022",
        finish="satin, dark",
        detail=what,
        refs=[("M5", "plan and colours"), ("AF", "close up"), ("B06", "real unit, off"), ("B21", "real unit")],
        build=["Strip with round ends in its slot.", "Ten small windows, lit from below."],
    )


meter("meter_channel", "Channel meter", 73.1, 144.2, 3.5, 74.25, ["Ten lights stand in one strip beside the equaliser knobs."])
meter(
    "meter_master",
    "Master meter",
    44.9,
    116.35,
    3.5,
    46.55,
    ["Two strips, left and right. The manual drawing shows them 4.2 wide; the real unit has 3.5 (B06)."],
    lambda v, n, *t: ph(v, "B06", n, 0.3),
)


def led(x, y0):
    return dict(count=10, pitch=7.0, y0=y0, columns=[x], w=1.5, d=4.7, colors=LEDC, note="from the rear: 2 red, 2 amber, 6 green")


for c, x in ((3, 79.0), (1, 112.45), (2, 207.45), (4, 240.95)):
    P.put(
        "meter_channel",
        f"ch{c}.meter",
        (t5(x), t5(108.65)),
        SEC[c],
        f"Channel {c} level",
        leds=led(x, 76.6),
        inside=True,
        manual_ref="45",
    )
for s, x in (("l", 152.1), ("r", 167.5)):
    P.put(
        "meter_master",
        f"master.meter_{s}",
        (ph(x, "B06", "middle of the strip", 0.3), t5(80.6)),
        "master",
        "Master level, " + ("left" if s == "l" else "right"),
        label=s.upper(),
        leds=led(x, 48.9),
        inside=True,
        manual_ref="52",
    )
P.part(
    "jack_phones",
    "1/4 in headphone socket in the panel",
    "socket",
    dict(dia=t5(10.3, "dark collar", 0.3), h=est(0.6, "low collar; flat on every photo", 0.5)),
    dims=dict(
        opening_dia=t5(10.5, "opening in the panel", 0.4),
        ring_dia=t5(9.2, "gold ring", 0.2),
        hole_dia=t5(6.6, "mouth", 0.3),
        depth_inside=est(30, "usual for this socket", 5),
    ),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M5",
        tol=0.3,
        base="panel surface",
        solids=[
            dict(rz=[[4.6, -3], [5.15, -3], [5.15, 0.4], [4.9, 0.6], [4.6, 0.5], [4.6, -3]], colour="#1c1d1f"),
            dict(rz=[[3.3, -3], [4.6, -3], [4.6, 0.4], [4.2, 0.5], [3.3, -0.1], [3.3, -3]], colour="#c9a24f", metal=True),
            dict(cyl=[6.6, 0.5], at=[0, 0, -3], colour="#040404"),
        ],
    ),
    material="plastic body, gold-coloured ring",
    colour="#c9a24f",
    finish="bright ring, black hole",
    refs=[("M5", "plan"), ("B04", "real unit from the front"), ("B06", "real unit from above")],
    build=["Two turned rings and a black hole."],
)
P.part(
    "jack_mini",
    "3.5 mm headphone socket in the panel",
    "socket",
    dict(dia=t5(7.6, "collar", 0.3), h=est(0.5, "low collar", 0.4)),
    dims=dict(
        opening_dia=t5(7.8, "opening in the panel", 0.4),
        hole_dia=t5(3.6, "mouth", 0.3),
        depth_inside=est(14, "usual for this socket", 3),
    ),
    look=dict(type="socket", style="jack_3.5"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M5",
        tol=0.3,
        base="panel surface",
        solids=[
            dict(rz=[[1.8, -3], [3.8, -3], [3.8, 0.3], [3.5, 0.5], [2.4, 0.4], [1.8, -0.1], [1.8, -3]], colour="#1c1d1f"),
            dict(cyl=[3.7, 0.5], at=[0, 0, -3], colour="#040404"),
        ],
    ),
    material="black plastic",
    colour="#1c1d1f",
    finish="satin black",
    refs=[("M5", "plan"), ("B04", "real unit from the front"), ("B06", "real unit from above")],
    build=["Turned ring and a black hole."],
)
P.put(
    "jack_phones",
    "phones.jack_quarter",
    (t5(25.0), t5(329.8)),
    "phones",
    "Headphones 1/4 in",
    label="HEADPHONES",
    manual_ref="29",
)
P.put("jack_mini", "phones.jack_mini", (t5(43.0), t5(330.0)), "phones", "Headphones 3.5 mm", label="HEADPHONES", manual_ref="29")


# ---- rear sockets ----------------------------------------------------------------------------------------------------------------
def rp(part, id, x, z, sec, nm, low=False, lab=None, ref="", **kw):
    P.put(
        part,
        id,
        (r4(x), r4(z)),
        sec,
        nm,
        face="rear",
        face_y=YL if low else YU,
        manual_ref=ref,
        **({"label": lab} if lab else {}),
        **kw,
    )


for col, h1 in (("white", "#eceded"), ("red", "#bd2a24")):
    P.part(
        "rca_" + col,
        f"RCA socket, {col}",
        "socket",
        dict(dia=r4(8.4, "gold shell", 0.4), protrude=t5(8.4, "the shells end at y -0.4", 0.5)),
        dims=dict(
            coloured_ring_dia=r4(7.0, "plastic inside the shell"),
            hole_dia=r4(3.4, "middle hole", 0.3),
            collar_dia=r4(11.3, "dark ring round it, in the wall"),
        ),
        look=dict(type="socket", style="rca_" + col),
        profile=dict(
            kind="solids",
            c="drw",
            src="M4+M5",
            tol=0.4,
            base="face of the rear wall",
            solids=[
                dict(rz=[[1.7, 0], [3.5, 0], [3.5, 7.9], [1.7, 7.9], [1.7, 0]], colour=h1),
                dict(rz=[[3.5, 0], [4.2, 0], [4.2, 8.1], [4.0, 8.4], [3.5, 8.4], [3.5, 0]], colour="#d2b061", metal=True),
                dict(cyl=[11.3, 0.5], colour="#151617"),
                dict(cyl=[3.4, 1.0], colour="#050505"),
            ],
        ),
        material="gold-plated shell, coloured plastic",
        colour=h1,
        finish="bright shell",
        refs=[("M4", "places and rings"), ("URR", "used unit close up"), ("B05", "real unit"), ("M5", "length from above")],
        build=["Shell, coloured ring and black hole."],
        standard="rca-panel-jack",
    )
for c, i in ((3, 0), (1, 1), (2, 2), (4, 3)):
    for s, z, col in (("l", 62.1, "white"), ("r", 48.1, "red")):
        rp(
            "rca_" + col,
            f"ch{c}.line_{s}",
            LINEX[i],
            z,
            "inputs",
            f"Line input {c}, " + ("left" if s == "l" else "right"),
            lab="LINE",
            ref="8",
        )
        rp(
            "rca_" + col,
            f"ch{c}.phono_{s}",
            PHONOX[i],
            z,
            "inputs",
            f"Phono / line input {c}, " + ("left" if s == "l" else "right"),
            lab="PHONO",
            ref="9",
        )
for id, x, col, nm, lab, ref in (
    ("master.rca_r", 176.7, "red", "Master RCA, right", "R", "6"),
    ("master.rca_l", 163.0, "white", "Master RCA, left", "L", "6"),
    ("record.r", 149.0, "red", "Record, right", "R", "7"),
    ("record.l", 135.1, "white", "Record, left", "L", "7"),
):
    rp("rca_" + col, id, x, 22.3, "outputs", nm, True, lab, ref)
P.part(
    "ground_post",
    "Ground post",
    "terminal",
    dict(dia=r4(8.0, "round head", 0.3), protrude=t5(12.2, "the heads end at y -4.2 on average", 0.8)),
    dims=dict(slot_w=r4(1.5, "slot across the head", 0.3), stem_dia=est(4.0, "M4 screw, hidden", 0.5)),
    look=dict(type="terminal", style="slotted round head"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M4+M5",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(rz=[[0, 0], [2.0, 0], [2.0, 1.2], [3.6, 1.2], [4.0, 1.6], [4.0, 11.6], [3.6, 12.2], [0, 12.2]]),
            dict(box=[9, 1.5, 1.4], at=[0, 0, 11.0], cut=True),
        ],
    ),
    material="nickel-plated metal",
    colour="#c9cbcc",
    finish="bright, straight knurl along the whole length of the head",
    refs=[("M4", "head and slot"), ("M5", "length from above"), ("URR", "used unit close up"), ("B05", "real unit")],
    build=["Long round head on a screw, slot across its end.", "Straight knurl along the whole head, smooth end face."],
    unknown=["gap between the head and the wall: drawn 1.2, about closed on the used unit (URR)"],
)
for c, i in ((3, 0), (1, 1), (2, 2), (4, 3)):
    rp("ground_post", f"ch{c}.ground", GNDX[i], 62.3, "inputs", f"Ground {c}", lab="GROUND", ref="9")
P.part(
    "slide_phono",
    "PHONO / LINE slide switch",
    "switch",
    dict(
        w=r4(5.6, "opening", 0.2),
        hgt=r4(4.0, "opening", 0.2),
        protrude=est(0.6, "the slider ends about level with the wall", 0.6),
    ),
    dims=dict(slider_w=r4(2.9, "ribbed slider", 0.3), travel=est(2.5, "opening minus slider", 0.4)),
    look=dict(type="switch", style="slide, 2 places"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M4",
        tol=0.3,
        base="face of the rear wall; the slider stands at PHONO, as on the real unit (B05); at LINE it is at x +1.2",
        solids=[
            dict(box=[5.5, 3.9, 0.5], at=[0, 0, -2.4], colour="#0b0b0c"),
            dict(box=[2.8, 3.4, 2.4], at=[-1.2, 0, -1.9], colour="#1c1d1f"),
        ]
        + [dict(box=[0.3, 3.4, 0.25], at=[R2(-1.2 + a), 0, 0.4], colour="#2e2f31") for a in (-0.9, -0.3, 0.3, 0.9)],
    ),
    material="plastic",
    colour="#1c1d1f",
    finish="satin black slider in a black hole; the cut edge of the sheet shines bright beside it",
    motion=dict(kind="slide", axis="x", travel_mm=est(2.5, "opening minus slider", 0.4), positions=2),
    refs=[("M4", "places and size"), ("URR", "used unit close up"), ("B05", "real unit")],
    build=["Black block with upright ribs in a dark opening.", "Bare metal on the cut edge of the opening."],
)
for c, i in ((3, 0), (1, 1), (2, 2), (4, 3)):
    rp(
        "slide_phono",
        f"ch{c}.phono_line",
        SLX[i],
        46.0,
        "inputs",
        f"Phono or line {c}",
        lab="PHONO",
        sublabel="LINE",
        ref="9",
        positions=["PHONO", "LINE"],
    )
P.part(
    "jack_quarter",
    "1/4 in socket with washer and hex nut",
    "socket",
    dict(dia=r4(17.8, "washer", 0.3), protrude=t5(10.1, "the sockets of the upper row end at y -2.1", 0.6)),
    dims=dict(
        nut_flats=r4(14.0, "hexagon across the flats", 0.4),
        ring_dia=r4(9.0, "gold ring", 0.3),
        hole_dia=r4(6.6, "mouth", 0.3),
        washer_h=est(0.8, "usual", 0.3),
        nut_h=est(2.2, "usual", 0.5),
    ),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M4+M5",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(xy=circle(0, 0, 17.8, 48), holes=[circle(0, 0, 9.0, 30)], h=0.8, colour="#c7c9cb", metal=True),
            dict(xy=hexa(14.0), holes=[circle(0, 0, 9.0, 30)], h=2.2, at=[0, 0, 0.8], colour="#cfd1d3", metal=True),
            dict(rz=[[3.3, 0], [5.4, 0], [5.4, 9.4], [4.9, 10.1], [4.5, 10.1], [3.3, 9.4], [3.3, 0]], colour="#1a1b1c"),
            dict(rz=[[3.3, 9.3], [4.6, 10.0], [4.6, 10.1], [3.9, 10.1], [3.3, 9.5], [3.3, 9.3]], colour="#c9a24f", metal=True),
            dict(cyl=[6.6, 0.5], at=[0, 0, 1], colour="#040404"),
        ],
    ),
    material="black plastic thread, gold-coloured ring at the mouth, nickel washer and nut",
    colour="#c7c9cb",
    finish="bright washer and nut",
    refs=[("M4", "places and rings"), ("B05", "real unit"), ("MREAR", "maker picture"), ("M5", "length from above")],
    build=["Washer, hex nut, threaded nose, gold ring at the mouth."],
    unknown=["length of the lower row: taken from the upper row"],
    standard="jack-6.35-panel",
)
for id, x, z, sec, nm, lab, low, ref in (
    ("fx.return_r", 272.8, 48.6, "effect loop", "Return, right", "R", 0, "3"),
    ("fx.return_l", 252.8, 48.6, "effect loop", "Return, left", "L", 0, "3"),
    ("mic2.input", 48.8, 48.6, "inputs", "Mic 2", "MIC 2", 0, "11"),
    ("fx.send_r", 233.9, 22.7, "effect loop", "Send, right", "R", 1, "4"),
    ("fx.send_l", 213.9, 22.7, "effect loop", "Send, left", "L", 1, "4"),
    ("booth.r", 48.8, 22.7, "outputs", "Booth, right", "R", 1, "12"),
    ("booth.l", 28.85, 22.7, "outputs", "Booth, left", "L", 1, "12"),
):
    rp("jack_quarter", id, x, z, sec, nm, bool(low), lab, ref)
P.part(
    "power_switch",
    "POWER rocker switch",
    "switch",
    dict(w=r4(14.9, "frame", 0.2), hgt=r4(20.6, "frame", 0.2), protrude=est(3.8, "usual for this rocker", 1.0)),
    dims=dict(
        rocker_w=r4(10.9, "rocker"), rocker_h=r4(15.9, "rocker"), dot_w=r4(2.2, "white dot", 0.2), frame_h=est(1.6, "usual", 0.5)
    ),
    look=dict(type="switch", style="rocker"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M4",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(xy=rr(14.9, 20.6, 1.4), holes=[rr(11.1, 16.1, 0.3)], h=1.6, colour="#141516"),
            dict(side=[[-7.95, -1], [7.95, -1], [7.95, 3.8], [3.0, 1.9], [-7.95, 1.2]], w=10.9, colour="#1b1c1d"),
            dict(
                xy=[[R2(1.1 * math.cos(a / 8 * math.pi)), R2(-5.6 + 0.85 * math.sin(a / 8 * math.pi))] for a in range(16)],
                h=0.1,
                at=[0, 0, 1.33],
                colour="#f2f2f2",
            ),
        ],
    ),
    material="black plastic",
    colour="#1b1c1d",
    finish="satin black, white dot",
    motion=dict(kind="rock", axis="x", range_deg=est(12, "usual", 4), positions=2),
    refs=[("M4", "place and size"), ("B05", "real unit"), ("GREAR", "shop picture")],
    build=["Frame, tilted rocker, white dot on the ON side."],
    standard="rocker_13x19",
)
rp("power_switch", "power", 299.9, 50.1, "power", "Power switch", lab="POWER", ref="1")
OV = lambda k: [
    [R2(a * k), R2(b * k)]
    for a, b in arc(-20.0, 0, 4.9, 120, 240, 6)
    + [[-14, -10.9], [14, -10.9]]
    + arc(20.0, 0, 4.9, -60, 60, 6)
    + [[14, 10.9], [-14, 10.9]]
]
P.part(
    "power_inlet",
    "AC IN inlet with screw flange",
    "socket",
    dict(w=r4(49.5, "flange", 0.5), hgt=r4(21.8, "body", 0.3), protrude=est(3.0, "collar over the wall", 1.5)),
    dims=dict(
        body_w=r4(29.6, "raised collar", 0.3),
        opening_w=r4(24.0, "opening", 0.3),
        opening_h=r4(16.0, "opening", 0.3),
        screw_distance=r4(40.0, "from screw to screw", 0.3),
        pin_w=r4(2.2, "three contacts", 0.4),
        pin_h=r4(3.9, "three contacts", 0.3),
    ),
    look=dict(type="socket", style="iec_c14"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M4",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(xy=OV(1), holes=[[[-12, -8], [12, -8], [12, 3.2], [7.2, 8], [-7.2, 8], [-12, 3.2]]], h=1.6, colour="#161718"),
            dict(
                xy=rr(29.6, 21.8, 3),
                holes=[[[-12, -8], [12, -8], [12, 3.2], [7.2, 8], [-7.2, 8], [-12, 3.2]]],
                h=3.0,
                colour="#161718",
            ),
            dict(box=[24, 16, 0.5], at=[0, 0, -14], colour="#0a0a0a"),
        ]
        + [
            dict(box=[2.0, 3.9, 11], at=[x, y, -13.5], colour="#d5d6d6", metal=True)
            for x, y in ((-7.0, -2.0), (7.0, -2.0), (0, 2.4))
        ]
        + [dict(cyl=[6.0, 1.2], at=[s * 20, 0, 1.6], colour="#1b1c1e") for s in (-1, 1)],
    ),
    material="black plastic, plated contacts",
    colour="#161718",
    finish="satin black",
    refs=[("M4", "outline, contacts, screws"), ("B05", "real unit"), ("GREAR", "shop picture")],
    build=["Flange with two screws, raised collar, opening with two cut corners, three contacts."],
    standard="iec_c14",
)
rp("power_inlet", "power.inlet", 285.7, 22.2, "power", "Mains inlet", True, "AC IN ~", "2")
P.part(
    "trim_pot",
    "TRIM OUTPUT: sunk screwdriver control",
    "knob",
    dict(dia=r4(5.4, "black disc in its hole of 5.6", 0.2), protrude=est(0.2, "about level with the wall", 0.6)),
    dims=dict(slot_w=r4(0.8, "slot", 0.3), slot_len=est(3.4, "the leader line hides half of it", 0.8)),
    look=dict(type="knob", style="slotted trimmer"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M4",
        tol=0.3,
        base="face of the rear wall",
        solids=[dict(cyl=[5.4, 2.2], at=[0, 0, -2.0]), dict(box=[0.8, 3.4, 0.8], at=[0, -0.9, -0.5], cut=True)],
    ),
    material="black plastic",
    colour="#17181a",
    finish="satin black",
    motion=dict(kind="rotate", axis="y", range_deg=est(270, "usual trimmer", 30)),
    refs=[("M4", "place and size"), ("B05", "real unit"), ("SPEC", "range 0 to -6 dB in the control list")],
    build=[
        "Black disc with a faint slot, about level with the wall; a dark gap of about 1 mm shows round it on the real unit (B05)."
    ],
)
rp("trim_pot", "master.trim", 191.9, 22.4, "outputs", "Output level trim", True, "TRIM OUTPUT", "5")
P.part(
    "xlr_male",
    "MASTER socket: XLR male",
    "socket",
    dict(dia=r4(21.6, "outer ring", 0.3), protrude=est(1.4, "low collar", 0.8)),
    dims=dict(
        bore_dia=r4(17.0, "dark bore", 0.3),
        pin_dia=r4(2.3, "gold pin", 0.2),
        pin_offset=r4(3.85, "pins 1 and 2 above and below the middle", 0.3),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M4",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(rz=[[8.5, -1], [10.8, -1], [10.8, 1.0], [10.3, 1.4], [8.9, 1.4], [8.5, 0.9], [8.5, -1]], colour="#161718"),
            dict(cyl=[17.0, 0.4], at=[0, 0, -12], colour="#0a0a0b"),
        ]
        + [
            dict(cyl=[2.3, 11.5], at=[a, b, -11.8], bevel=0.5, colour="#e2c987", metal=True)
            for a, b in ((0, -3.85), (0, 3.85), (-3.85, 0))
        ],
    ),
    material="black plastic, gold-plated pins",
    colour="#161718",
    finish="satin black",
    refs=[("M4", "rings, pins, screws"), ("B05", "real unit"), ("MREAR", "maker picture")],
    build=["Low collar, deep bore, three pins."],
    standard="xlr_male_pcb_neutrik_a",
)
for s, x in (("r", 109.8), ("l", 74.8)):
    rp(
        "xlr_male",
        f"master.xlr_{s}",
        x,
        20.3,
        "outputs",
        "Master XLR, " + ("right" if s == "r" else "left"),
        True,
        s.upper(),
        "10",
    )
P.part(
    "mic_combo",
    "MIC 1 socket: XLR and 1/4 in combination",
    "socket",
    dict(dia=r4(23.5, "outer ring", 0.3), protrude=t5(10.9, "its front ends at y -2.9", 0.8)),
    dims=dict(
        ring_dia=r4(19.1, "black ring", 0.3),
        face_dia=r4(17.2, "grey face", 0.3),
        hole_dia=r4(6.6, "middle hole for the 1/4 in plug", 0.3),
        latch_w=r4(5.0, "latch on top", 0.4),
    ),
    look=dict(type="socket", style="xlr_combo"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M4+M5",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(rz=[[9.55, 0], [11.75, 0], [11.75, 1.6], [11.2, 2.2], [9.55, 2.2], [9.55, 0]], colour="#17181a"),
            dict(rz=[[8.6, 0], [9.55, 0], [9.55, 10.4], [9.2, 10.9], [8.6, 10.9], [8.6, 0]], colour="#101112"),
            dict(cyl=[17.2, 6.5], at=[0, 0, 1.0], colour="#3a3c3f"),
            dict(cyl=[6.6, 8], at=[0, 0, 2], cut=True),
        ]
        + [dict(cyl=[2.6, 8], at=[a, b, 2], cut=True) for a, b in ((-3.9, 0), (3.9, 0), (0, 3.9))]
        + [dict(box=[5.0, 2.8, 2.2], at=[0, -10.2, 8.7], r=0.3, colour="#141516")],
    ),
    material="black and dark grey plastic",
    colour="#17181a",
    finish="satin",
    refs=[("M4", "rings, holes, latch, screws"), ("B05", "real unit"), ("M5", "length from above"), ("URR", "used unit")],
    build=["Outer ring, round nose, grey face with one big and three small holes, latch at the top."],
    standard="xlr_combo",
)
rp("mic_combo", "mic1.input", 24.7, 52.3, "inputs", "Mic 1", lab="MIC 1", ref="13")

# ---- printing on the top -----------------------------------------------------------------------------------------------------------
FIELD = "#1d1e20"
for q, w in (
    ((6.2, 39.2, 74.0, 223.0), "left deck field"),
    ((245.9, 39.2, 313.9, 223.0), "right deck field"),
    ((143.4, 1.15, 176.5, 309.0), "middle field"),
):
    P.print("printed_fill", list(q), "M5", color=FIELD, what=w + ", darker and smoother than the panel")
for x in (75.5, 244.35):
    P.print("printed_line", [x - 0.2, 6.2, x + 0.2, 350.9], "M5", points=[[x, 6.2], [x, 350.9]], line_mm=0.4, color=WHITE)
tx = lambda w, *b, **k: P.text(w, [R2(v) for v in b], "M5", color=k.pop("color", WHITE), **k)
for w, *b in (
    ("MIC 1", 33.8, 10.66, 42.26, 12.86),
    ("TONE", 59.52, 10.66, 68.65, 12.86),
    ("USB 1", 263.04, 10.66, 269.9, 12.52),
    ("USB 2", 289.77, 10.66, 296.88, 12.52),
    ("TALKOVER", 4.2, 19.96, 12.15, 21.65),
    ("ON", 9.2, 24.9, 12.15, 26.5),
    ("OFF", 8.09, 29.78, 12.15, 31.3),
    ("LOW", 52.75, 34.95, 57.8, 36.54),
    ("HI", 70.3, 34.95, 72.37, 36.54),
    ("MASTER", 153.41, 37.05, 166.44, 39.42),
    ("L", 151.38, 118.76, 153.07, 121.13),
    ("R", 166.61, 118.76, 168.64, 121.13),
    ("BOOTH", 154.4, 148.5, 165.4, 150.9),
    ("MIC 2", 236.7, 22.1, 242.5, 23.7),
    ("3", 77.3, 62.77, 81.0, 67.67),
    ("1", 111.46, 62.77, 113.65, 67.67),
    ("2", 205.69, 62.77, 209.24, 67.67),
    ("4", 239.0, 62.77, 242.8, 67.67),
    ("DECK 3", 17.56, 46.52, 29.4, 48.72),
    ("DECK 1", 49.9, 46.52, 61.72, 48.89),
    ("DECK 2", 257.29, 46.52, 269.3, 48.89),
    ("DECK 4", 290.0, 46.52, 301.95, 48.89),
    ("SAMPLER", 152.1, 276.4, 167.8, 279.0),
    ("SPLIT CUE", 19.6, 228.9, 30.6, 230.6),
    ("OFF", 16.9, 242.5, 21.0, 244.1),
    ("ON", 29.2, 242.5, 32.3, 244.1),
    ("CROSSFADER", 47.8, 224.7, 62.2, 226.4),
    ("CURVE", 51.5, 227.1, 58.8, 228.8),
    ("CROSSFADER", 47.8, 251.6, 62.2, 253.3),
    ("REVERSE", 50.2, 254.0, 60.0, 255.7),
    ("OFF", 47.1, 271.3, 51.2, 272.9),
    ("ON", 59.4, 271.3, 62.6, 272.9),
    ("UPFADER", 50.2, 281.6, 59.9, 283.3),
    ("CURVE", 51.5, 284.1, 58.8, 285.8),
    ("CUE", 14.4, 272.9, 18.9, 274.6),
    ("MASTER", 31.4, 272.9, 40.2, 274.6),
    ("MIX", 22.2, 274.9, 28.0, 277.3),
    ("HEADPHONES", 13.3, 304.9, 36.9, 307.1),
    ("HEADPHONES", 22.3, 339.9, 45.8, 342.1),
    ("FX CHANNEL", 254.9, 279.0, 274.9, 281.3),
    ("TIME", 291.0, 281.0, 298.9, 283.4),
    ("FX SELECT", 256.4, 306.9, 273.4, 309.3),
    ("DEPTH", 289.4, 305.9, 300.3, 308.2),
    ("AUTO BPM", 289.1, 321.4, 304.0, 323.5),
    ("1", 253.8, 271.2, 254.6, 272.6),
    ("2", 253.6, 265.9, 254.6, 267.2),
    ("3", 256.3, 260.6, 257.4, 262.0),
    ("4", 261.3, 257.4, 262.4, 258.8),
    ("MIC1", 265.4, 257.3, 270.3, 258.8),
    ("A", 272.5, 260.6, 273.9, 262.1),
    ("B", 275.3, 265.9, 276.6, 267.2),
    ("MASTER", 275.2, 271.3, 283.9, 272.8),
):
    tx(w, *b)
P.print(
    "printed_line",
    [285.9, 322.2, 287.9, 322.8],
    "M5",
    points=[[285.9, 322.5], [287.9, 322.5]],
    line_mm=0.6,
    color=WHITE,
    what="dash: hold",
)
P.print(
    "printed_path",
    [24.9, 334.1, 43.2, 339.0],
    "M5",
    points=[[25.1, 335.6], [25.1, 338.8], [43.0, 338.8], [43.0, 334.2]],
    line_mm=0.35,
    color=WHITE,
    what="line that joins both headphone sockets",
)
for w, *b in (("BPM", 268.7, 249.8, 274.9, 252.0), ("BEAT/TIME", 280.5, 249.8, 291.3, 252.0)):
    tx(w, *b)
for pts in ([[265.8, 250.2], [265.8, 251.4], [267.3, 251.4]], [[292.4, 251.4], [293.8, 251.4], [293.8, 250.2]]):
    P.print(
        "printed_path",
        [min(p[0] for p in pts) - 0.1, 250.1, max(p[0] for p in pts) + 0.1, 251.6],
        "M5",
        points=pts,
        line_mm=0.3,
        color=WHITE,
        what="corner stroke beside the word",
    )
for c, x in CHX.items():
    d = lambda a: R2(x + a)
    for w, a, b, y0, y1 in (
        ("LN", -4.2, -1.5, 13.5, 15.15),
        ("LN/PH", 0.85, 7.4, 13.5, 15.15),
        ("USB 1", -11.6, -5.75, 16.6, 18.25),
    ) + ((("USB 2", 6.25, 12.3, 16.15, 17.8),) if c == 3 else (("USB 2", 7.3, 13.4, 16.6, 18.25),)):
        tx(w, d(a), y0, d(b), y1)
    for w, a, y0, y1 in (
        ("TRIM", 3.9, 64.1, 66.3),
        ("HI", 1.5, 92.03, 94.25),
        ("MID", 3.05, 119.95, 122.3),
        ("LOW", 3.7, 147.9, 150.2),
        ("FILTER", 5.2, 180.85, 183.2),
    ):
        tx(w, d(-a), y0, d(a), y1)
    for w, a, b in (("A", -7.0, -5.55), ("THRU", -2.85, 3.0), ("B", 5.6, 7.05)):
        tx(w, d(a), 302.2, d(b), 303.9)
for dx in (0, 239.8):
    for w, a, b, box, wd, c0, c1 in (
        ("LIBRARY", 13.33, 26.7, (28.0, 37.02), "BACK", 29.4, 36.0),
        ("LOOP", 45.48, 54.7, (55.7, 64.59), "ROLL", 56.8, 63.5),
    ):
        tx(w, a + dx, 77.7, b + dx, 79.95)
        P.print(
            "printed_box", [R2(box[0] + dx), 76.98, R2(box[1] + dx), 80.53], "M5", color=WHITE, corner_r=0.5, what="white plate"
        )
        tx(wd, c0 + dx, 77.9, c1 + dx, 79.6, color=DARK)
    for w, a, b, c0, c1 in (("TRANSPORT", 16.38, 33.8, 17.6, 32.6), ("USER", 50.55, 59.52, 51.7, 58.4)):
        P.print("printed_box", [R2(a + dx), 94.06, R2(b + dx), 97.62], "M5", color=WHITE, corner_r=0.5, what="white plate")
        tx(w, c0 + dx, 94.95, c1 + dx, 96.75, color=DARK)
CV = dict(line_mm=0.35, color=WHITE)


def path(pts, what):
    P.print(
        "printed_path",
        [min(p[0] for p in pts) - 0.1, min(p[1] for p in pts) - 0.1, max(p[0] for p in pts) + 0.1, max(p[1] for p in pts) + 0.1],
        "M5",
        points=pts,
        what=what,
        **CV,
    )


path([[44.8, 245.25], [49.6, 245.25]], "hard curve: top")
path([[44.8, 248.1], [46.4, 245.25]], "hard curve: left leg")
path([[49.6, 248.1], [48.0, 245.25]], "hard curve: right leg")
path([[52.5, 245.25], [54.0, 245.45], [55.6, 246.4], [57.4, 248.1]], "middle curve: falling")
path([[52.5, 248.1], [54.3, 246.4], [55.9, 245.45], [57.4, 245.25]], "middle curve: rising")
path([[60.2, 245.25], [61.2, 245.4], [64.1, 247.95], [65.1, 248.1]], "soft curve: falling")
path([[60.2, 248.1], [61.2, 247.95], [64.1, 245.4], [65.1, 245.25]], "soft curve: rising")
path([[44.6, 304.8], [48.9, 304.5], [49.6, 304.1], [50.4, 302.3]], "fader curve hard")
path([[52.5, 304.8], [55.3, 304.6], [56.9, 303.9], [58.3, 302.3]], "fader curve middle")
path([[59.8, 304.8], [65.6, 302.3]], "fader curve soft")
P.brand([82.0, 331.1, 118.9, 348.5], "M5", "maker logo, bar and model name in the maker's own lettering")
P.brand([198.75, 339.5, 237.8, 348.9], "M5", "software partner logo")
P.brand([109.4, 29.4, 219.8, 50.9], "B04", "large maker logo on the front cover", face="front")

# ---- printing on the rear: x as on the top, z above the desk ------------------------------------------------------------------------
rx = lambda w, *b, **k: P.text(w, [R2(v) for v in b], "M4", face="rear", color=k.pop("color", WHITE), **k)
for w, *b in (
    ("CAUTION", 296.2, 79.7, 309.6, 81.9),
    ("TO REDUCE THE RISK OF FIRE OR", 282.4, 77.1, 309.8, 78.5),
    ("ELECTRIC SHOCK, DO NOT EXPOSE THIS", 276.4, 74.5, 309.6, 75.8),
    ("APPLIANCE TO RAIN OR MOISTURE. THIS", 276.4, 72.0, 309.8, 73.2),
    ("PRODUCT IS NOT INTENDED FOR USE", 279.0, 69.5, 309.6, 70.7),
    ("OTHER THAN STATED.", 292.2, 67.0, 309.8, 68.1),
    ("WARNING", 259.9, 79.7, 274.2, 81.9),
    ("TO PREVENT ELECTRIC SHOCK DO NOT", 242.0, 77.1, 274.1, 78.5),
    ("REMOVE COVER. NO USER SERVICABLE", 241.8, 74.5, 274.1, 75.8),
    ("PARTS INSIDE. LEAVE SERVICING TO", 244.8, 72.0, 274.1, 73.2),
    ("QUALIFIED SERVICE PERSONAL.", 248.2, 69.5, 274.2, 70.7),
    ("MIC 1", 20.6, 66.0, 29.1, 68.4),
    ("MIC 2", 44.5, 59.2, 53.3, 61.5),
    ("ON", 287.4, 55.3, 290.5, 57.0),
    ("OFF", 286.9, 43.4, 291.0, 45.1),
    ("POWER", 295.4, 36.7, 304.4, 38.5),
    ("R", 272.0, 36.3, 273.6, 38.0),
    ("RETURN", 258.0, 36.1, 268.1, 38.0),
    ("L", 252.2, 36.3, 253.4, 38.0),
    ("-6dB", 194.0, 15.2, 198.6, 16.8),
    ("0dB", 185.7, 15.2, 189.6, 16.8),
    ("TRIM OUTPUT", 184.6, 11.8, 199.3, 13.6),
    ("R", 176.1, 13.5, 177.6, 15.3),
    ("L", 162.2, 13.5, 163.5, 15.3),
    ("R", 148.1, 13.5, 149.6, 15.3),
    ("L", 134.2, 13.5, 135.6, 15.3),
    ("MASTER", 165.6, 10.7, 174.3, 12.4),
    ("RECORD", 137.8, 10.7, 147.0, 12.4),
    ("MASTER", 86.5, 14.2, 96.7, 16.1),
    ("R", 99.4, 10.4, 100.9, 12.2),
    ("L", 64.5, 10.4, 65.9, 12.2),
    ("R", 233.1, 10.4, 234.6, 12.2),
    ("SEND", 220.4, 10.4, 227.1, 12.2),
    ("L", 213.4, 10.4, 214.7, 12.2),
    ("R", 48.0, 10.4, 49.5, 12.2),
    ("BOOTH", 34.5, 10.4, 43.3, 12.2),
    ("L", 27.2, 10.4, 28.6, 12.2),
    ("AC IN ~", 279.6, 8.1, 289.0, 10.0),
):
    rx(w, *b)
for a, c in ((-1, 1), (1, -1)):
    P.print(
        "printed_line",
        [R2(191.9 + (1.6 if a < 0 else -2.9)), 17.2, R2(191.9 + (2.9 if a < 0 else -1.6)), 19.0],
        "M4",
        face="rear",
        points=[[R2(191.9 + (2.0 if a < 0 else -2.0)), 18.9], [R2(191.9 + (2.7 if a < 0 else -2.7)), 17.4]],
        line_mm=0.45,
        color=WHITE,
        what="end stroke of the trim",
    )
for c, x0, x1 in ((3, 58.6, 102.2), (1, 104.4, 148.3), (2, 150.5, 194.3), (4, 196.5, 240.2)):
    P.print("printed_frame", [x0, 70.3, x1, 80.7], "M4", face="rear", line_mm=0.4, corner_r=0, color=WHITE)
    P.print(
        "printed_icon",
        [x0 + 0.3, 70.6, x1 - 0.3, 80.4],
        "M4",
        face="rear",
        icon="white triangle",
        outline=[[x1 - 0.3, 80.4], [x0 + 0.3, 80.4], [x0 + 0.3, 70.9]],
        color=WHITE,
    )
    rx(str(c), x1 - 6.2 if c != 1 else x1 - 5.4, 72.1, x1 - 1.8 if c != 1 else x1 - 2.4, 77.8)
    rx(str(c), x0 + 1.9, 73.5, x0 + 6.2, 79.3, color="#232427", rot_deg=180, note="upside down, dark on the white triangle")
    xs = {3: 87.75, 1: 133.7, 2: 179.7, 4: 225.7}[c]
    P.print("printed_frame", [xs, 39.0, x1, 69.2], "M4", face="rear", line_mm=0.35, corner_r=1.2, color=WHITE, title="LINE")
    P.print("printed_frame", [x0, 36.0, xs, 69.2], "M4", face="rear", line_mm=0.35, corner_r=1.2, color=WHITE, title="PHONO")
    P.print("printed_box", [x0, 36.0, xs, 39.1], "M4", face="rear", color=WHITE, corner_r=0.8, what="white bar")
    rx("SERATO INPUT", xs - 23.7, 36.7, xs - 5.7, 38.5, color="#232427")
    i = (3, 1, 2, 4).index(c)
    L_, P_, G_ = LINEX[i], PHONOX[i], GNDX[i]
    rx("LINE", L_ - 2.4, 39.9, L_ + 2.4, 41.6)
    rx("PHONO", P_ - 3.9, 39.9, P_ + 3.9, 41.6)
    rx("GROUND", G_ - 4.7, 55.3, G_ + 4.7, 57.0)
    rx("PHONO", G_ + 0.5, 41.5, G_ + 8.2, 43.2)
    rx("LINE", G_ - 5.7, 41.5, G_ - 1.0, 43.2)
P.print(
    "printed_icon",
    [244.0, 12.4, 261.5, 21.5],
    "M4",
    face="rear",
    icon="approval signs: CE and crossed bin",
    color=WHITE,
    note="leave blank or draw plain",
)
P.print("printed_box", [244.8, 9.0, 252.2, 11.0], "M4", face="rear", color=WHITE, what="white bar under the bin")
P.brand([9.1, 75.8, 42.7, 83.9], "M4", "software partner logo", face="rear")
P.brand([247.2, 60.2, 279.2, 65.8], "M4", "maker logo", face="rear")

# ---- proof -------------------------------------------------------------------------------------------------------------------------
P.check("panel depth with the ground posts", 361.7, 362, "SPEC", 0.5)
P.check("overall height to the knob pointers", 107.0, 107, "SPEC", 0.7)
P.check("panel width in the drawing at the scale of its depth", 320.0, 320, "SPEC", 0.5)
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("B06", "work/flat.json", note="real unit from straight above (bonedo), laid flat")
for k, s in (("A", "AF"), ("B", "B21"), ("C", "B04"), ("E", "B06")):
    P.camera_file(
        s,
        f"work/cam-{k}.json",
        note="solved on 18 to 62 printed marks of the panel; every mark left out once lies within 0.11 mm on average",
    )
P.gaps = [
    "Listed size 320 x 390 x 108 mm is wrong: the manual says 320 x 362 x 107 mm, and the drawing gives 320 x 361.7 (with the ground posts) x 107.",
    "No bottom picture was found: the y of the four feet is estimated, x and size come from the rear drawing. The rear drawing also shows pressed fields 1.5 mm deep and two flat screws; they are only described.",
    "No inside picture, service manual or exploded view was found: sheet thickness, fader stems, shafts and boards are unknown. No single spare parts of this unit are on sale in the shops we know.",
    "No right end or left end straight from the side: places on the ends come from two solved angled photos (+-1.5 mm).",
    "No picture shows a USB flap open: the socket under it is not described.",
    "FILTER and DEPTH knob height is +-1.2 mm, step of the rear wall +-1.5 mm.",
    "Heights of the low frames (switches, display, USB) are estimates of 0.3 to 0.6 mm: photos show them about level with the panel.",
    "Whether the clear rings under the encoders light up is not shown anywhere.",
    "Straight maker pictures from above (maker, Serato, shops) are squeezed about 6 % in depth and partly show an early print: do not measure on them.",
    "Pages that turned the tool away and were left alone: Serato quick start guide, Thomann manual copy, Musicstore, Gear4music.de, Juno, Guitar Center, zZounds, Scan (page of the Galileo Essential crossfader).",
    "FX CUE and the four CUE keys print a headphone sign: drawn as strokes.",
    "The studio may move small sockets near an end; places are measured, keep them.",
    "The rear lettering sits on the two rear walls (y 8.0 above, y 34.5 below), like the sockets; the check picture of the kit shows it in the plane of the panel edge.",
]
P.brief = dict(
    summary="A flat black 4-channel club mixer: 320 mm wide panel that overhangs a stepped steel case, two strips of milky RGB pads, slim black knobs with coloured rings at their feet, a blue 2-line display and all inputs in two rows at the rear.",
    start_from="rane-sixty-four (case of folded sheet, rear sockets) and pioneer-dj-djm-s9 (pads beside the channels).",
    new_shapes=[
        "small knob with a coloured ring at its foot and a raised pointer of the same colour",
        "source knob: drum with two round hollows",
        "leaning round deck lever",
        "USB flap with a half dome grip",
        "slide switch in a funnel frame",
        "case with a stepped rear",
    ],
)
P.play = [
    "SOURCE picks USB 1, LN, LN/PH or USB 2 (channel 4 also MIC 2).",
    "A / THRU / B sends a channel to a side of the crossfader.",
    "NOISE, FILTER, ECHO, CRUSH choose the sound texture; the FILTER knobs set it for each channel.",
    "FX CHANNEL, FX SELECT, TIME and DEPTH set the beat effect, FX ON switches it on, TAP sets the tempo (hold: AUTO BPM).",
    "CUES and SAMPLER choose the pad mode, with SHIFT they become TRANSPORT and USER.",
    "The deck lever switches a strip between two decks.",
    "Two cue keys at once play both channels in the headphones; MIX blends them with the master.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
