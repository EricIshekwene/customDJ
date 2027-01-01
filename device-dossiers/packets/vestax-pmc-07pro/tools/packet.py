"""Vestax PMC-07 Pro packet: two-channel scratch mixer, the original version. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/vestax-pmc-07pro/ (manual of the ISP edition, photos, cameras in work/).

Where the numbers come from
  Photos of three real units (A, B, C), 3,000 to 4,300 px, every side. Eleven cameras solved on the printed marks,
  each checked on a fifth of the marks that was kept out: 0.15 to 0.33 mm.
  I5            the manual of the ISP edition draws its top true to scale, 262.0 x 348.0. 21 holes and screws that both editions share agree with
                the photos of the original, mostly within 0.4 mm. The scale of everything here is the published width 262 (ISP, p.15).
Heights h of the controls count from the face of the BLACK top panel (z 84.8 above the desk). The bright lower plate lies 1.1 on top of it.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "vestax-pmc-07pro"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
MAN = "manual/223867.pdf"
for key, page, title in (
    ("I5", 5, "ISP edition, owner's manual p.5: top from above, true to scale"),
    ("I6", 6, "ISP edition, owner's manual p.6: names and functions"),
    ("I7", 7, "ISP edition, owner's manual p.7: front"),
    ("I8", 8, "ISP edition, owner's manual p.8: rear"),
    ("I9", 9, "ISP edition, owner's manual p.9: how to change the faders, with the names of the fader units"),
    ("I12", 12, "ISP edition, owner's manual p.12: hook-up drawing with the rear of the original PMC-07Pro"),
    ("I15", 15, "ISP edition, owner's manual p.15: specifications"),
    ("I17", 17, "ISP edition, owner's manual p.17: declaration of 19 December 2001"),
):
    P.source(key, MAN, page=page, title=title, tag="drw", tol=0.4)
PHOTO = dict(
    A_TOP=("6DBD962D", "Unit A: straight from above", 0.2),
    A_ANG=("7AED2D39", "Unit A: top and front from above the player", 0.2),
    A_FRONT=("2B3B8F48", "Unit A: front and top", 0.2),
    A_REAR=("0554D100", "Unit A: rear and top", 0.25),
    A_RCL=("CBF3A8D4", "Unit A: rear close-up, power and master sockets", 0.3),
    A_CORNER=("6340712D", "Unit A: front right corner, curve knob and PHONES", 0.3),
    A_RIGHT=("C5E292B2", "Unit A: right end", 0.3),
    A_LEFT=("D13182A7", "Unit A: left end", 0.3),
    A_BOT=("D8F439D6", "Unit A: bottom with four feet", 0.4),
    A_C1=("303812EA", "Unit A: close-up of the top", 0.3),
    A_C2=("58FF6025", "Unit A: close-up of the top", 0.3),
    A_C3=("3CA3B5D3", "Unit A: close-up of the top", 0.3),
    A_C4=("5F13AEAD", "Unit A: close-up of the top", 0.3),
    A_C5=("96C3640E", "Unit A: close-up", 0.3),
    A_C6=("CEF1AC6C", "Unit A: close-up", 0.3),
    A_C7=("D5CD8667", "Unit A: close-up", 0.3),
    B_TOP=("E6546CB4", "Unit B: straight from above, gold plate", 0.2),
    B_ANG=("E5C84BBE", "Unit B: whole unit from above at an angle, 4,284 px", 0.3),
    B_ANG2=("EFBF988D", "Unit B: whole unit from above at an angle", 0.2),
    B_ANG3=("599AAB6E", "Unit B: whole unit from above at an angle, 4,284 px", 0.35),
    B_FRONT=("D257A648", "Unit B: front and top", 0.2),
    B_REAR=("AE7CB183", "Unit B: rear almost straight on", 0.2),
    B_REARUP=("6B8F27EF", "Unit B: rear and top", 0.3),
    C_REAR=("CBF3FBC8", "Unit C: rear and top, 4,284 px", 0.25),
    B_RCL=("3D712356", "Unit B: rear close-up, power, AC 12V, master jacks", 0.3),
    B_LEFT=("753EE9C3", "Unit B: left end", 0.3),
    B_RIGHT=("DC112874", "Unit B: right end", 0.3),
    B_BOT=("C782BF26", "Unit B: bottom", 0.4),
    X_BOT=("E8BD9A0D", "Another unit: bottom", 0.4),
    B_CORNER=("1E087CFE", "Unit B: front left corner straight on: panel edge, cover edge, screws, foot", 0.2),
    B_CORN2=("E7939203", "Unit B: front left lower corner from below", 0.4),
    B_CORN3=("B5A95150", "Unit B: front left lower corner", 0.4),
    B_CORN4=("DE270AC4", "Unit B: bottom corner with foot and screw", 0.4),
    B_LOGO=("62985FEC", "Unit B: input toggle and field beside it", 0.3),
    SP_LARGE=("143E14C2", "Spare part: large silver fader cap", 0.5),
    SP_SLOPE=("Adobe_Express", "Spare part: sloped fader cap", 0.5),
    SP_KNOB=("ACAF1C70", "Spare part of the PCV-275, sister of this rotary knob: outside and inside", 0.5),
    SP_KNOB2=("B9F11F49", "Spare part of the PCV-275, sister of this rotary knob", 0.5),
    SP_TOG=("388DC9DC", "Spare part: replacement for the input toggle unit IS-05", 0.5),
    SP_TOG2=("95E9F402", "Spare part: replacement for the input toggle unit IS-05, other side", 0.5),
    SP_FADER=("IMG-0782", "Spare part: input fader unit IF-07", 0.8),
    BLK_TOP=("1C22E4FD", "Black anniversary version: from above", 0.5),
    BLK_EDGE=("21FCE92F", "Black anniversary version: front edge, crossfader and front knobs", 0.5),
    BLK_ANG=("3293D61E", "Black anniversary version: whole unit", 0.5),
    ISP_TOP=("IMG_3454", "ISP edition: from above", 0.8),
    ISP_ANG=("ad4efcf3", "ISP edition: whole unit", 1),
    D_TOP=("korn_190502.jpg", "ProD edition: from above, 500 px", 1),
    D_FRONT=("korn_190502_1", "ProD edition: front, 500 px", 1),
    D_REAR=("korn_190502_2", "ProD edition: rear, 500 px", 1),
    D_ALL=("audiofanzine_vestax-pmc-07-pro-d", "ProD edition: angle, rear and front, 300 px", 2),
)
for key, (part, title, tol) in PHOTO.items():
    P.source(
        key,
        next((r["file"] for r in P.saved if part in r["file"] and r["file"].startswith("photo/")), part),
        title=title,
        tag="photo",
        tol=tol,
    )
KORN = "https://www.musikhaus-korn.de/de/vestax-pmc-07-pro-d/pd/69939"
P.source("KORN", "page/musikhaus-korn_69939.html", title="Shop page of the ProD edition", kind="page")
P.source(
    "SHOP",
    url="https://mixerremix.com/products/vestax-pmc-07-pro-mixer-remix-serviced-mixer-3",
    title="Shop page of unit A: excellent condition, gold faceplate; AC jack, headphone jack and master out jacks replaced",
    kind="page",
)
P.source(
    "SHOPC",
    url="https://mixerremix.com/products/vestax-pmc-07-pro-serviced-mixer-inc-ac-12-psu-1",
    title="Shop page of unit C: a reproduction of the lower plate is fitted",
    kind="page",
)
P.source(
    "SHOPG",
    url="https://mixerremix.com/products/vestax-pmc-07-pro-gold-champagne-reproduction-faceplate",
    title="Shop page: reproduction plate, 1.2 mm aluminium, champagne anodised, silkscreened, close to the original",
    kind="page",
)
P.source(
    "SHOPT",
    url="https://mixerremix.com/products/vestax-is-05-pro-replacement-input-toggle-switch",
    title="Shop page: replacement for the input toggle IS-05; the original lever stands at 90 degrees for phono and 45 degrees for line",
    kind="page",
)
P.source(
    "SHOPBLK",
    url="https://mixerremix.com/products/vestax-pmc-07-pro-black-25th-anniversary-reproduction-faceplate",
    title="Shop page: black 25th anniversary version",
    kind="page",
)

# ---- helpers ---------------------------------------------------------------------------------------------------------------
W = pub(262.0, "I15", "published for the ISP edition; the original has the same panel, all photos are scaled to it")
D = photo(348.0, "A_TOP+B_TOP+A_ANG+I5", "347.96 on the solved photos, 348.0 in the drawing of the ISP edition", 0.3)
FOOT = photo(8.0, "B_CORNER+A_LEFT+A_RIGHT+B_LEFT+B_RIGHT", "desk to case bottom, four end photos and one corner photo", 0.3)
H = photo(84.8, "A_LEFT+A_RIGHT+B_LEFT+B_RIGHT", "desk to the face of the black panel: foot 8.0 + 76.8", 0.4)
UP = photo(1.1, "B_CORNER+A_FRONT+B_FRONT", "the bright lower plate lies so high on the black panel", 0.2)
UPv, Hv = float(UP), float(H)
FYv, RYv = 343.6, 10.4
FY = photo(FYv, "A_FRONT+B_FRONT+A_BOT", "front wall, 4.4 behind the front edge of the panel", 0.7)
RY = photo(RYv, "A_REAR+B_REARUP+C_REAR+A_BOT", "rear wall, 10.4 in front of the rear edge of the panel", 0.7)
Z = lambda z: round(Hv + z, 2)  # heights on the walls were read from the face of the black panel
top = lambda v, how="", tol=0.2: photo(v, "A_TOP+B_TOP", how or "both straight photos", tol)
hi = lambda v, how="", tol=0.3: photo(
    v, "A_ANG+A_FRONT+B_FRONT+B_ANG2+C_REAR", how or "height over the black panel, solved photos", tol
)
frt = lambda v, how="", tol=0.3: photo(v, "A_FRONT+B_FRONT+A_ANG", how or "front wall laid flat from the solved photos", tol)
rer = lambda v, how="", tol=0.3: photo(v, "A_REAR+B_REAR+C_REAR", how or "rear wall laid flat from the solved photos", tol)
bot = lambda v, how="", tol=0.6: photo(v, "A_BOT+B_BOT+X_BOT", how or "three photos from below", tol)
corner = lambda v, how="", tol=0.3: photo(v, "B_CORNER", how, tol)


def arc(cx, cy, r, a0, a1, n=6):
    """points on a circle, degrees counted from +x toward +y"""
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def rr(w, d, r, cx=0.0, cy=0.0, n=6):
    w, d = w / 2 - r, d / 2 - r
    return (
        arc(cx + w, cy + d, r, 0, 90, n)
        + arc(cx - w, cy + d, r, 90, 180, n)
        + arc(cx - w, cy - d, r, 180, 270, n)
        + arc(cx + w, cy - d, r, 270, 360, n)
    )


def ring(cx, cy, dia, n=40):
    return [
        [round(cx + dia / 2 * math.cos(2 * math.pi * i / n), 3), round(cy + dia / 2 * math.sin(2 * math.pi * i / n), 3)]
        for i in range(n)
    ]


def hexa(corners, cx=0.0, cy=0.0):
    return [
        [round(cx + corners / 2 * math.cos(math.radians(60 * i)), 3), round(cy + corners / 2 * math.sin(math.radians(60 * i)), 3)]
        for i in range(6)
    ]


def fluted(r_out, r_in, n):
    """outline of a stem with n small V grooves"""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        out += [
            [round(r * math.cos(a + k * 2 * math.pi / n), 3), round(r * math.sin(a + k * 2 * math.pi / n), 3)]
            for r, k in ((r_in, 0), (r_out, 0.3), (r_out, 0.7))
        ]
    return out


def moved(points, dx, dy, sx=1):
    return [[round(sx * x + dx, 3), round(y + dy, 3)] for x, y in points]


CREAM, INK, RED, BAR = "#d9cfae", "#1b1a17", "#d8352a", "#9fb0b5"
BODY, CAP, CAPTOP, METAL, BLACK = "#a79c8e", "#b9afa2", "#d5cdc0", "#c8bda0", "#1b1b1d"

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
P.identity = dict(
    brand="Vestax",
    model="PMC-07 Pro",
    maker="Vestax Corporation, Japan",
    category="mixer",
    mixer_channels=2,
    layout="two-channel scratch mixer",
    version_measured="the ORIGINAL PMC-07 Pro: black upper panel, bright lower plate, MIC section with PAN; not the ISP edition, not the PMC-07ProD",
    year_released=est(
        1998, "year of the task list; no maker paper with a date was found (the ISP edition is of December 2001)", 1
    ),
    status="discontinued",
    colours=["black with champagne / silver plate"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(1.0, "corners of the black panel", 0.4),
    published=dict(
        width_mm=pub(262.0, "I15", "ISP edition"),
        height_mm=pub(105.0, "I15", "ISP edition, to the knob tops; the original has the same knobs"),
        depth_mm=pub(375.0, "I15", "ISP edition with its front knob guard, which the original does not have: not to be compared"),
        weight_kg=pub(3.5, "I15", "ISP edition; no weight of the original was found"),
    ),
    measured=dict(
        height_to_rotary_knob_top_mm=hi(105.3, "84.8 + 20.5", 0.5),
        depth_with_front_knobs_and_ground_posts_mm=photo(
            366.9, "A_FRONT+A_REAR+B_FRONT+C_REAR", "ground posts end at y -2.2, front knobs at y 364.7", 1.0
        ),
        case_width_mm=photo(241.4, "A_BOT+B_BOT+B_CORNER", "x 10.3 to 251.7", 0.6),
        case_depth_mm=photo(338.1, "A_LEFT+A_RIGHT+A_BOT+B_BOT", "y 7.9 to 346.0", 0.6),
        case_height_mm=photo(76.8, "A_LEFT+A_RIGHT+B_LEFT+B_RIGHT", "case bottom to panel face", 0.3),
        front_wall_y_mm=FY,
        rear_wall_y_mm=RY,
        lower_plate_over_panel_mm=UP,
    ),
    feet=dict(count=4, dia_mm=16.0, centres_mm=[[24.1, 31.2], [237.9, 31.2], [24.1, 322.3], [237.9, 322.3]]),
    engine=dict(
        body_color="#161617",
        face_color="#19191a",
        top_color="#1d1d1f",
        legend_color=CREAM,
        legend_dim_color="#b7ae92",
        top_roughness=0.6,
        top_metalness=0.0,
        body_roughness=0.6,
        top_plate_mm=1.4,
        top_plate_color="#1d1d1f",
    ),
    size_note="the list gave 254 x 335 x 105 mm. Width and depth are wrong: the panel is 262 x 348 (335 is near the depth of the case under it, 338). 105 is right as height to the knob tops.",
)
P.materials = [
    dict(
        part="top panel, case",
        material="steel sheet, painted",
        finish="black with a coarse leather-like texture",
        color="#1d1d1f",
        src="A_C1",
    ),
    dict(
        part="lower plate",
        material="aluminium, brushed along x, anodised",
        finish="champagne gold; unit A looks silver only in the bluish light of its photo, its shop page calls the plate gold",
        color=METAL,
        src="B_TOP",
    ),
    dict(part="printing on black", material="screen print", finish="cream", color=CREAM, src="A_C1"),
    dict(part="printing on the plate", material="screen print", finish="black, red and grey-blue", color=INK, src="B_TOP"),
    dict(
        part="caps and knobs",
        material="plastic, metallic paint",
        finish="satin champagne-silver, tops lighter",
        color=CAP,
        src="SP_LARGE",
    ),
]
P.specs = dict(
    power="AC 12 V, 1000 mA, from the adaptor AC-12A (specification of the ISP edition; the rear of the original says AC 12V)",
    inputs="2 LINE (RCA), 2 PHONO (RCA), SESSION IN (RCA), MAIN MIC and SUB MIC (6.35 mm)",
    outputs="MASTER OUT (RCA), MASTER OUT L and R (6.35 mm TRS, 0 dB), PHONES (6.35 mm)",
    src="I15, B_REAR",
)
P.io = [
    dict(panel="rear", what="RCA pairs: LINE 1, PHONO 1, LINE 2, PHONO 2, SESSION IN, MASTER OUT", count=6),
    dict(panel="rear", what="MASTER OUT L, R, 6.35 mm TRS", count=2),
    dict(panel="rear", what="MAIN MIC, SUB MIC, 6.35 mm", count=2),
    dict(panel="rear", what="ground post", count=2),
    dict(panel="rear", what="AC 12 V inlet", count=1),
    dict(panel="rear", what="power button", count=1),
    dict(panel="front", what="PHONES 6.35 mm", count=1),
]
P.check("overall height to the knob tops (solved photos of the original) against the ISP specification", 105.3, 105.0, "I15", 1.0)
P.check(
    "panel depth on the photos of the original against the maker's scale drawing of the ISP edition", 347.96, 348.0, "I5", 0.5
)
P.check("distance along the depth between the oval holes, photos against the same drawing", 231.1, 231.07, "I5", 0.5)

# ---- 3. case -------------------------------------------------------------------------------------------------------------------
MID = "x and y = middle of the body; the outlines of this sheet count from there"
SX, SY = lambda x: round(float(x) - 131.0, 3), lambda y: round(float(y) - 174.0, 3)
CX0, CX1, CY0, CY1, SH = 10.3, 251.7, 7.9, 346.0, 1.0
cz = lambda z: round(float(z) + 76.8, 3)  # from the panel face to heights over the case bottom
u_shape = (
    [[SX(CX0), cz(-2.1)], [SX(CX0), 3.0]]
    + arc(SX(CX0) + 3, 3.0, 3.0, 180, 270)[1:]
    + arc(SX(CX1) - 3, 3.0, 3.0, 270, 360)
    + [[SX(CX1), cz(-2.1)], [SX(CX1) - SH, cz(-2.1)]]
    + arc(SX(CX1) - 3, 3.0, 2.0, 360, 270)
    + arc(SX(CX0) + 3, 3.0, 2.0, 270, 180)
    + [[SX(CX0) + SH, cz(-2.1)]]
)
P.part(
    "case_shell",
    "Case shell: bottom and both ends in one bent sheet",
    "chassis",
    dict(
        w=photo(CX1 - CX0, "A_BOT+B_BOT+B_CORNER", "x 10.3 to 251.7", 0.6),
        d=photo(CY1 - CY0, "A_LEFT+A_RIGHT+A_BOT+B_BOT", "y 7.9 to 346.0", 0.6),
        h=photo(74.7, "B_CORNER+A_LEFT", "z -76.8 to about -2.1; its upper edge ends 0.1 to 1.3 under the panel", 0.6),
    ),
    look=dict(type="chassis"),
    dims=dict(
        thickness=corner(1.0, "cut edge at the front left corner", 0.2),
        lower_bend_r=corner(3.0, "both long lower edges", 0.4),
        front_lip=photo(2.4, "B_CORNER+B_CORN2", "it stands so far in front of the front wall", 0.5),
        rear_lip=photo(2.5, "B_REARUP+A_BOT", "it stands so far behind the rear wall", 0.7),
    ),
    profile=dict(
        kind="sheet",
        c="photo",
        src="B_CORNER+A_BOT+A_LEFT",
        tol=0.4,
        base="case bottom, 8.0 above the desk; x and y from the middle of the body",
        solids=[dict(pts=u_shape, d=CY1 - CY0, at=[0, SY((CY0 + CY1) / 2), 0])],
    ),
    material="steel sheet, painted",
    colour="#161617",
    finish="black, coarse texture like the panel",
    detail=[
        "Bottom and both ends are one U-shaped sheet; front and rear wall stand inside it.",
        "One countersunk screw in each end, four screws in the bottom near the corners.",
        "The bottom is plain: no vents.",
    ],
    refs=[
        ("B_CORNER", "sheet edge, bend, gap to the panel"),
        ("A_BOT", "whole bottom"),
        ("B_BOT", "whole bottom"),
        ("A_RIGHT", "right end"),
        ("B_LEFT", "left end"),
        ("B_CORN3", "bend at the lower corner"),
    ],
    build=[
        "Bend one 1.0 mm sheet to a U, outer radius 3 along both lower edges.",
        "Set it 10.3 in from both panel ends.",
        "Drill the six screw places.",
    ],
    unknown=["how front and rear wall are fixed to the bottom inside"],
)
WALL_H = 74.4
P.part(
    "front_wall",
    "Front wall",
    "panel",
    dict(
        w=photo(239.4, "A_FRONT+B_CORNER", "between both ends of the shell", 0.8),
        d=est(1.2, "sheet thickness not seen; as the other sheets", 0.4),
        h=photo(WALL_H, "B_CORNER+A_FRONT", "from the bottom sheet to the panel", 0.8),
    ),
    look=dict(type="panel"),
    dims=dict(
        toggle_slot_w=frt(6.2),
        toggle_slot_h=frt(9.1),
        knob_hole_dia=est(8.0, "hidden behind the knob; wide enough for a 7 mm bush", 1.5),
        phones_hole_dia=photo(18.5, "A_CORNER+A_FRONT", "round hole in which the nut of the socket sits", 0.8),
    ),
    profile=dict(
        kind="sheet",
        c="photo",
        src="A_FRONT+B_FRONT",
        tol=0.3,
        base="back of the sheet; x from its middle, y down from its middle",
        solids=[
            dict(
                xy=rr(239.4, WALL_H, 0.4),
                holes=[rr(6.2, 9.1, 3.05, x - 131.0, 22.4 - 38.6) for x in (91, 131, 171)]
                + [ring(x - 131.0, 50 - 38.6, 8.0) for x in (91, 131, 171)]
                + [ring(98.2, 50 - 38.6, 18.5, 60)],
                h=1.2,
            )
        ],
    ),
    material="steel sheet, painted",
    colour="#19191a",
    finish="black, coarse texture, cream print",
    detail=[
        "Three slots for the REV toggles, three holes for the curve knobs, one large one for PHONES.",
        "Four countersunk screws.",
    ],
    refs=[
        ("A_FRONT", "whole front"),
        ("B_FRONT", "whole front"),
        ("B_CORNER", "how it stands inside the shell"),
        ("A_CORNER", "right corner with PHONES"),
    ],
    build=["Flat sheet, cut the slots and holes.", "Its face lies 4.4 behind the front edge of the panel.", "Print."],
)
RCA_X = dict(line1=(69.3, 83.4), line2=(103.0, 117.0), sess=(139.3, 153.2))
JACKS = [
    ("master_l", 177.3, -52.7, "MASTER OUT L, TRS, 0 dB", "L"),
    ("master_r", 197.3, -52.7, "MASTER OUT R, TRS, 0 dB", "R"),
    ("mic_main", 48.6, -53.2, "MAIN MIC", "MAIN"),
    ("mic_sub", 28.2, -53.5, "SUB MIC", "SUB"),
]
own = lambda x, z: (round(131.0 - x, 3), round(-z - 38.6, 3))  # on the rear wall: x to the right as you look at it, y down
P.part(
    "rear_wall",
    "Rear wall",
    "panel",
    dict(
        w=photo(239.4, "B_REAR+A_BOT", "between both ends of the shell", 0.8),
        d=est(1.2, "sheet thickness not seen; as the other sheets", 0.4),
        h=photo(WALL_H, "B_REAR+A_REAR", "from the bottom sheet to the panel", 0.8),
    ),
    look=dict(type="panel"),
    dims=dict(
        rca_hole_dia=rer(11.6, "dark ring round each RCA socket"),
        power_opening_w=rer(8.2),
        power_opening_h=rer(13.6),
        dc_opening_w=rer(6.2),
        dc_opening_h=rer(5.6),
    ),
    profile=dict(
        kind="sheet",
        c="photo",
        src="B_REAR+A_REAR+C_REAR",
        tol=0.3,
        base="back of the sheet; x to the right as you look at the rear, y down, from its middle",
        solids=[
            dict(
                xy=rr(239.4, WALL_H, 0.4),
                holes=[ring(*own(x, z), 11.6) for q in RCA_X.values() for x in q for z in (-36.8, -50.8)]
                + [ring(*own(x, z), 11.6) for _, x, z, _, _ in JACKS]
                + [rr(8.2, 13.6, 0.5, *own(227.3, -46.4)), rr(6.2, 5.6, 0.5, *own(216.8, -57.0))],
                h=1.2,
            )
        ],
    ),
    material="steel sheet, painted",
    colour="#19191a",
    finish="black, coarse texture, cream print",
    refs=[
        ("B_REAR", "whole rear, almost straight on"),
        ("A_REAR", "whole rear"),
        ("C_REAR", "whole rear, 4,284 px"),
        ("I12", "drawing of the rear of the original"),
        ("A_RCL", "left part as you look at it"),
    ],
    build=["Flat sheet, cut the holes.", "Its face lies 10.4 in front of the rear edge of the panel.", "Print."],
)
NOTCH = [(5.02, 59.5), (257.0, 59.5), (5.0, 290.6), (257.0, 290.6)]
EQ_X = [33.0, 58.0, 86.5, 102.5, 118.5, 143.5, 159.5, 175.5]
ROT = [
    ("mic.sub", 33.0, 38.0, "SUB MIC level", "SUB MIC", -103),
    ("mic.main", 58.0, 38.0, "MAIN MIC level", "MAIN MIC", -103),
    ("pgm1.gain", 102.5, 38.0, "GAIN, program 1", "GAIN", -160),
    ("pgm2.gain", 159.5, 38.0, "GAIN, program 2", "GAIN", -160),
    ("master.session", 216.5, 77.0, "SESSION MIX level", "SESSION MIX", -150),
]
SLOPED = [  # id, x, y of the cap, slot, section, name, label
    ("master.level", 216.5, 40.0, dict(x=216.5, y0=24.5, y1=51.5, w=3.0), "master", "MASTER LEVEL", "LEVEL", False),
    ("mic.pan", 45.5, 118.0, dict(y=118.0, x0=32.0, x1=59.0, w=3.0), "mic", "MIC PAN", "PAN", False),
    ("pgm1.balance", 102.5, 118.5, dict(y=118.5, x0=89.0, x1=116.0, w=3.0), "program 1", "BALANCE, program 1", "BALANCE", False),
    ("pgm2.balance", 159.5, 118.5, dict(y=118.5, x0=146.0, x1=173.0, w=3.0), "program 2", "BALANCE, program 2", "BALANCE", False),
    ("monitor.level", 233.0, 169.6, dict(x=233.0, y0=155.5, y1=182.5, w=3.0), "monitor", "MONITOR LEVEL", "MONITOR LEVEL", True),
    ("monitor.cf", 223.0, 210.5, dict(y=210.5, x0=209.5, x1=236.5, w=3.0), "monitor", "C.F. MONITOR", "C.F. MONITOR", True),
]


def slot_hole(s):
    return (
        rr(s["w"], s["y1"] - s["y0"], 1.45, s["x"], (s["y0"] + s["y1"]) / 2)
        if "y0" in s
        else rr(s["x1"] - s["x0"], s["w"], 1.45, (s["x0"] + s["x1"]) / 2, s["y"])
    )


PLATE_HOLES = (
    [slot_hole(s) for *_, s, _, _, _, low in [(q[0], q[1], q[2], q[3], q[4], q[5], q[6], q[7]) for q in SLOPED] if low]
    + [rr(3.0, 52.0, 1.45, x, 249.0) for x in (91, 171)]
    + [rr(52.0, 3.0, 1.45, 131, 317)]
    + [ring(x, 169.3, 12.6) for x in (91, 171)]
)
P.part(
    "top_panel_cover",
    "Top panel (black steel plate over the whole top)",
    "plate",
    dict(w=W, d=D, h=corner(1.4, "edge of the panel", 0.15)),
    look=dict(type="plate"),
    dims=dict(
        corner_r=top(1.0, "", 0.4),
        notch_w=top(7.0, "four rack-style oval holes near the sides: along x"),
        notch_d=top(5.0, "along y"),
        front_relief_depth=top(3.0, "wide shallow cut in the front edge, x 54 to 208, that frees the curve knobs"),
        screw_dish_dia=top(5.8, "dish round the panel screws"),
    ),
    profile=dict(
        kind="plate",
        c="photo",
        src="A_TOP+B_TOP+I5",
        tol=0.2,
        base="underside, 83.4 above the desk; x and y from the middle of the panel",
        xy=[
            [SX(x), SY(y)]
            for x, y in [
                [1, 0],
                [261, 0],
                [262, 1],
                [262, 347],
                [261, 348],
                [208, 348],
                [205.2, 345],
                [57, 345],
                [54, 348],
                [1, 348],
                [0, 347],
                [0, 1],
            ]
        ],
        holes=[moved(rr(7, 5, 2.45, x, y), -131, -174) for x, y in NOTCH],
    ),
    material="steel sheet, painted",
    colour="#1d1d1f",
    finish="black, coarse leather-like texture, cream, red and grey-blue print",
    detail=[
        "The outline here is exact: four oval holes and the relief in the front edge. The quick Blender check draws a plain rectangle instead.",
        "The rear third is seen; in front of y 137.5 the bright plate covers it and only its rim shows.",
        "All openings of the controls go through it.",
    ],
    refs=[
        ("A_TOP", "outline and holes"),
        ("B_TOP", "outline and holes"),
        ("I5", "the same panel in the drawing of the ISP edition"),
        ("B_CORNER", "thickness"),
        ("A_C1", "texture and print"),
    ],
    build=[
        "Outline with the relief in the front edge, 1.4 thick.",
        "Cut four oval holes, then every control opening.",
        "Texture, then print.",
    ],
    unknown=["openings under the bright plate: taken like those of the plate"],
)
side_l = [[2.0, 295.7], [8.1, 295.7]] + arc(8.1, 292.9, 2.8, 90, 0, 5)[1:] + arc(8.1, 288.5, 2.8, 0, -90, 5) + [[2.0, 285.7]]
side_r = (
    [[260.0, 285.7], [253.9, 285.7]]
    + arc(253.9, 288.5, 2.8, 270, 180, 5)[1:]
    + arc(253.9, 292.9, 2.8, 180, 90, 5)
    + [[260.0, 295.7]]
)
plate_xy = (
    [[3, 137.5], [259, 137.5], [260, 138.5]] + side_r + [[260, 341], [259, 342], [3, 342], [2, 341]] + side_l + [[2, 138.5]]
)
PX, PY = 131.0, 239.75
P.part(
    "lower_plate",
    "Bright lower plate",
    "plate",
    dict(w=top(258.0, "x 2.0 to 260.0"), d=top(204.5, "y 137.5 to 342.0"), h=UP),
    look=dict(type="plate"),
    dims=dict(
        corner_r=top(1.0, "", 0.4),
        side_notch_d=top(10.0, "round the two front oval holes, y 285.7 to 295.7"),
        side_notch_w=top(8.9, "from the edge of the plate"),
        meter_opening_w=top(50.6),
        meter_opening_d=top(72.6),
        toggle_hole_dia=top(12.6),
    ),
    profile=dict(
        kind="plate",
        c="photo",
        src="A_TOP+B_TOP",
        tol=0.2,
        base="face of the black panel; x and y from the middle of the plate",
        xy=moved(plate_xy, -PX, -PY),
        h=UPv,
        holes=[moved(q, -PX, -PY) for q in PLATE_HOLES + [rr(50.6, 72.6, 0.4, 131.0, 240.0)]],
    ),
    material="aluminium, brushed along x, anodised",
    colour=METAL,
    finish="champagne, fine straight brushing left to right, print black, red and grey-blue",
    detail=[
        "A rim of 2.0 of the black panel stays free at both sides, 6.0 in front.",
        "Four countersunk black screws near its corners.",
    ],
    refs=[
        ("A_TOP", "outline, openings, print"),
        ("B_TOP", "outline, openings, print, gold tone"),
        ("A_C3", "brushing and print"),
        ("A_FRONT", "its edge on the black panel"),
        ("SHOP", "unit A: gold faceplate, very clean"),
        ("SHOPG", "a reproduction: 1.2 mm aluminium, anodised champagne"),
    ],
    build=[
        "Outline with two side notches, 1.1 thick.",
        "Cut window, slots and two round holes.",
        "Brush along x, anodise, print.",
    ],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=bot(16.0, "widest part, at the case", 0.6), h=FOOT),
    look=dict(type="foot"),
    dims=dict(
        sole_dia=bot(13.0, "flat sole", 0.8), hole_dia=bot(5.0, "round hole in the middle with the screw deep inside", 0.6)
    ),
    profile=dict(
        kind="revolve",
        c="photo",
        src="B_CORNER+A_BOT+B_CORN4",
        tol=0.4,
        base="the desk",
        rz=[[2.5, 5.0], [2.5, 0.0], [5.2, 0.0], [6.5, 0.45], [7.4, 1.4], [7.75, 2.6], [8.0, 8.0], [0, 8.0], [0, 5.0], [2.5, 5.0]],
    ),
    material="rubber",
    colour="#0e0e0e",
    finish="matt",
    refs=[("B_CORN4", "foot from below"), ("A_BOT", "all four"), ("B_CORNER", "side outline")],
    build=["Turn the outline with the hole in the sole."],
    unknown=["the screw in the hole"],
)

# ---- 4. screws -----------------------------------------------------------------------------------------------------------------
cross = lambda size, z, deep=0.8: [
    dict(box=[a, b, deep + 1], at=[0, 0, round(z - deep, 3)], cut=True) for a, b in ((size, 0.7), (0.7, size))
]


def screw(id, name, dia, src, refs, how, colour="#1a1a1b", h=0.9, **kw):
    rz = [[0, 0], [dia / 2 - 0.9, 0], [dia / 2, h - 0.12], [dia / 2 - 0.15, h], [0, h]]
    P.part(
        id,
        name,
        "screw",
        dict(dia=photo(dia, src, how, 0.3), h=est(h, "countersunk head: only its face is seen, flush with the sheet", 0.4)),
        look=dict(type="screw", style="cross"),
        dims=dict(cross_w=photo(2.6, src, "length of the cross", 0.4), **kw),
        profile=dict(
            kind="revolve", c="photo", src=src, tol=0.3, base="bottom of the head", rz=rz, solids=[dict(rz=rz)] + cross(2.6, h)
        ),
        material="steel, black",
        colour=colour,
        finish="black, half gloss, cross recess",
        refs=refs,
        build=["Turn the head, cut the cross."],
        unknown=["thread (hidden)"],
    )


screw(
    "screw_panel",
    "Screw of the top panel, countersunk",
    5.0,
    "A_TOP+B_TOP",
    [("A_TOP", "both rear corners"), ("B_TOP", "both rear corners"), ("A_C1", "close-up")],
    "face of the head in its 5.8 dish",
)
screw(
    "screw_plate",
    "Screw of the bright plate, countersunk",
    4.7,
    "A_TOP+B_TOP",
    [("A_TOP", "four corners of the plate"), ("B_TOP", "four corners of the plate"), ("A_C3", "close-up")],
    "face of the head",
)
screw(
    "screw_end",
    "Screw of the ends, countersunk",
    5.2,
    "A_RIGHT+A_LEFT+B_LEFT",
    [("A_RIGHT", "one in the right end"), ("A_LEFT", "one in the left end"), ("B_LEFT", "one in the left end")],
    "face of the head",
)
rz = [[0, 0], [2.6, 0], [2.6, 0.35], [2.3, 0.75], [1.5, 1.08], [0, 1.2]]
P.part(
    "screw_wall",
    "Screw of front and rear wall, low domed head",
    "screw",
    dict(
        dia=photo(5.2, "A_FRONT+B_REAR+A_CORNER", "rim of the head; the one beside PHONES looks a little smaller", 0.4),
        h=est(1.2, "it throws a shadow on the wall, its height was not measured", 0.4),
    ),
    look=dict(type="screw", style="cross"),
    dims=dict(cross_w=photo(2.6, "A_CORNER", "length of the cross", 0.4)),
    profile=dict(
        kind="revolve", c="photo", src="A_CORNER+A_FRONT", tol=0.4, base="the wall", rz=rz, solids=[dict(rz=rz)] + cross(2.6, 1.2)
    ),
    material="steel, black",
    colour="#1f1e1c",
    finish="black, half gloss, cross recess",
    refs=[
        ("A_CORNER", "two beside PHONES, close-up"),
        ("A_FRONT", "four in the front"),
        ("B_REAR", "in the rear"),
        ("B_CORNER", "front left corner"),
        ("A_RCL", "beside the power button"),
    ],
    build=["Turn the low domed head, cut the cross."],
    unknown=["thread (hidden)"],
)
screw(
    "screw_bottom",
    "Screw of the bottom",
    5.0,
    "A_BOT+B_BOT",
    [("A_BOT", "four near the corners"), ("B_BOT", "four near the corners"), ("B_CORN4", "close-up")],
    "head from below",
)

# ---- 5. knobs and caps -----------------------------------------------------------------------------------------------------------
stem = [
    dict(xy=fluted(r, r - 0.2, 44), h=2.05, at=[0, 0, round(10.3 + 2.0 * i, 2)], colour=BODY)
    for i, r in enumerate((5.4, 5.3, 5.2, 5.1, 5.0))
]
KNOB_RZ = [[0, 0.8], [6.8, 0.8], [6.8, 5.2], [5.6, 8.0], [5.6, 10.3], [5.45, 10.35], [4.95, 20.2], [4.85, 20.5], [0, 20.5]]
P.part(
    "knob",
    "Rotary knob (levels, GAIN, SESSION MIX and the three front curves)",
    "knob",
    dict(dia=hi(13.6, "wide foot"), h=hi(20.5, "flat top"), top_dia=hi(9.7, "flat top disc")),
    look=dict(type="knob", style="pointer", cap_color=CAPTOP, body_color=BODY),
    dims=dict(
        stem_top_dia=hi(9.9, "fluted stem, upper end"),
        stem_bottom_dia=hi(10.9, "fluted stem, at z 10.3"),
        ring_dia=hi(11.2, "smooth cylinder z 8.0 to 10.3 with a bright upper edge"),
        foot_top_z=hi(5.2, "the wide foot is straight from 0.8 to 5.2, then a cone to 8.0"),
        gap_under=hi(0.8, "dark gap over the panel, nut inside", 0.3),
        flutes=photo(44, "A_C1+A_C5+SP_KNOB", "counted on close-ups", 4),
        pointer_w=hi(0.6, "dark notch in the top edge that runs down the stem", 0.2),
    ),
    profile=dict(
        kind="revolve",
        c="photo",
        src="A_ANG+A_FRONT+B_ANG2+C_REAR",
        tol=0.3,
        base="face of the black panel",
        rz=[[0, 0], [4.5, 0]] + KNOB_RZ[1:],
        solids=[
            dict(cyl=[9.0, 1.0], colour="#111112"),
            dict(
                rz=[[0, 0.8], [6.7, 0.8], [6.8, 0.95], [6.8, 5.2], [5.6, 8.0], [5.6, 10.2], [5.5, 10.35], [0, 10.35]], colour=BODY
            ),
        ]
        + stem
        + [
            dict(rz=[[0, 20.0], [4.95, 20.0], [4.95, 20.3], [4.8, 20.5], [0, 20.5]], colour="#e6e2da"),
            dict(box=[0.6, 2.2, 0.16], at=[0, -3.9, 20.4], colour="#2a2825"),
            dict(box=[0.6, 0.9, 10.0], at=[0, -4.78, 10.4], colour="#2a2825"),
        ],
    ),
    material="plastic, metallic paint",
    colour=BODY,
    finish="satin champagne-grey, top disc nearly white silver",
    detail=[
        "Fine upright flutes from z 10.3 to the top.",
        "The pointer is a dark notch cut into the top edge and down the stem; at rest it points to the rear in the piece's own axes.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=top(300, "end ticks at -150 and +150", 4)),
    mount="push fit on the shaft of the control",
    refs=[
        ("A_ANG", "side outline"),
        ("A_FRONT", "on the top and on the front wall"),
        ("A_C1", "flutes and notch"),
        ("SP_KNOB", "sister knob of the PCV-275: same shape, its shaft hole is turned"),
        ("SP_KNOB2", "sister knob of the PCV-275"),
    ],
    build=[
        "Turn the outline.",
        "Mill 44 fine flutes into the stem.",
        "Cut the pointer notch into top edge and stem.",
        "Top disc in a lighter silver.",
    ],
    unknown=["exact number of flutes (44 +-4)", "shaft bore"],
)
lever = lambda w, d, z1: dict(box=[w, d, z1 + 6.0], at=[0, 0, -6.0], colour="#3a3a3b", metal=True)
P.part(
    "eq_cap",
    "EQ slider cap, oval",
    "fader_cap",
    dict(
        cap=dict(
            w=hi(10.2, "along x, at its foot"),
            d=hi(6.2, "along y, at its foot", 0.4),
            h=hi(11.2, "flat top"),
            color=CAP,
            finish="satin champagne",
            line=True,
            line_color="#6e665b",
        )
    ),
    look=dict(type="channel_fader", cap_color=CAP),
    dims=dict(
        top_w=hi(9.3),
        top_d=hi(5.1),
        underside_z=hi(2.3, "gap to the panel"),
        groove_w=hi(0.4, "groove across the top along x", 0.15),
    ),
    profile=dict(
        kind="inset",
        c="photo",
        src="A_ANG+A_C1+B_ANG2",
        tol=0.3,
        base="face of the black panel",
        solids=[
            dict(xy=rr(10.2 - 0.18 * i, 6.2 - 0.2 * i, (6.2 - 0.2 * i) / 2 - 0.02), h=1.65, at=[0, 0, round(2.3 + 1.6 * i, 2)])
            for i in range(5)
        ]
        + [
            dict(xy=rr(9.3, 5.1, 2.5), h=0.95, at=[0, 0, 10.25], colour=CAPTOP),
            dict(box=[12, 0.4, 1.0], at=[0, 0, 10.8], cut=True),
            dict(box=[9.2, 0.38, 0.1], at=[0, 0, 10.75], colour="#6e665b"),
            dict(box=[2.4, 1.0, 8.5], at=[0, 0, -6.0], colour="#1a1a1b"),
        ],
    ),
    material="plastic, metallic paint",
    colour=CAP,
    finish="satin champagne-silver",
    detail=[
        "Both short ends are half round.",
        "Front and rear face carry fine level grip ridges.",
        "One groove runs over the top along x.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=top(20.0, "scale from first to ninth line")),
    mount="pushed on the lever of the slide control",
    refs=[("A_C1", "close-up"), ("A_ANG", "height"), ("A_TOP", "plan"), ("B_ANG2", "outline")],
    build=["Oval outline leaning in from 10.2 x 6.2 to 9.3 x 5.1.", "Fine ridges on front and rear, groove on top."],
    unknown=["number of the grip ridges"],
)
W1 = [[-8.15, 2.2], [-8.0, 3.2], [-7.5, 14.1], [-7.2, 14.4], [7.2, 14.4], [7.5, 14.1], [8.0, 3.2], [8.15, 2.2]]
N1 = [
    [-6.0, 2.2],
    [-6.0, 3.0],
    [-5.0, 4.4],
    [-4.4, 6.2],
    [-4.1, 9.0],
    [-3.95, 14.1],
    [-3.65, 14.4],
    [3.65, 14.4],
    [3.95, 14.1],
    [4.1, 9.0],
    [4.4, 6.2],
    [5.0, 4.4],
    [6.0, 3.0],
    [6.0, 2.2],
]


def cap_solids(wide, narrow, z0, z1, top_w, groove, color):
    return [
        dict(pts=wide, d=40, within=dict(side=narrow, w=60), colour=color),
        dict(box=[40, groove, 1.0], at=[0, 0, z1 - 0.4], cut=True),
        dict(box=[1.0, groove, z1 + 2], at=[top_w / 2 + 0.25, 0, z0 - 1], cut=True),
        dict(box=[1.0, groove, z1 + 2], at=[-top_w / 2 - 0.25, 0, z0 - 1], cut=True),
        dict(box=[top_w - 0.6, groove - 0.02, 0.1], at=[0, 0, z1 - 0.44], colour="#6e665b"),
        dict(box=[4.0, 1.0, z0 + 7.0], at=[0, 0, -6.0], colour="#1a1a1b"),
    ]


P.part(
    "sloped_cap",
    "Sloped slider cap (MASTER, PAN, BALANCE, MONITOR)",
    "fader_cap",
    dict(
        cap=dict(
            w=hi(16.2, "long side, at its foot"),
            d=hi(12.0, "along the travel, at its foot"),
            h=hi(14.4, "flat top"),
            color=CAP,
            finish="satin champagne",
            line=True,
            line_color="#6e665b",
        )
    ),
    look=dict(type="channel_fader", cap_color=CAP),
    dims=dict(
        top_w=hi(14.8),
        top_d=hi(7.9),
        underside_z=hi(2.2, "gap to the panel"),
        groove_w=hi(0.5, "groove over the top and down both short ends", 0.15),
        flare_z=hi(6.0, "below it both wide faces swing out in a hollow curve", 0.6),
    ),
    profile=dict(
        kind="cap",
        c="photo",
        src="A_ANG+A_C2+B_ANG2+C_REAR",
        tol=0.3,
        base="face of the black panel",
        wide=W1,
        narrow=N1,
        solids=cap_solids(W1, N1, 2.2, 14.4, 15.0, 0.5, CAP),
    ),
    material="plastic, metallic paint",
    colour=CAP,
    finish="satin champagne-silver",
    detail=["Long side square to the travel.", "The two wide faces are hollow: steep at the top, flaring out at the foot."],
    motion=dict(kind="slide", axis="along the slot", travel_mm=top(20.0, "scale from first to last line")),
    mount="pushed on the lever of the slide control",
    refs=[("SP_SLOPE", "the part on its own"), ("A_ANG", "height and outline"), ("A_C2", "close-up"), ("B_TOP", "plan")],
    build=["Body shared by the wide and the narrow outline.", "Groove 0.5 over the top and down the short ends."],
    unknown=["inside"],
)
W2 = [[-10.0, 4.4], [-9.75, 15.9], [-9.4, 16.3], [9.4, 16.3], [9.75, 15.9], [10.0, 4.4]]
N2 = [[-4.65, 4.4], [-3.8, 15.9], [-3.4, 16.3], [3.4, 16.3], [3.8, 15.9], [4.65, 4.4]]
P.part(
    "large_cap",
    "Large slider cap (input faders and crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=hi(20.0, "long side, at its foot"),
            d=hi(9.3, "along the travel, at its foot"),
            h=hi(16.3, "flat top"),
            color=CAPTOP,
            finish="satin silver-champagne",
            line=True,
            line_color="#6e665b",
        )
    ),
    look=dict(type="channel_fader", cap_color=CAPTOP),
    dims=dict(
        top_w=hi(19.4),
        top_d=hi(7.4),
        underside_z=hi(4.4, "gap to the black panel; 3.3 to the bright plate"),
        groove_w=hi(0.5, "groove over the top and down both short ends", 0.15),
    ),
    profile=dict(
        kind="cap",
        c="photo",
        src="A_ANG+A_FRONT+B_FRONT",
        tol=0.3,
        base="face of the black panel",
        wide=W2,
        narrow=N2,
        solids=cap_solids(W2, N2, 4.4, 16.3, 19.5, 0.5, CAPTOP),
    ),
    material="plastic, metallic paint",
    colour=CAPTOP,
    finish="satin silver-champagne",
    detail=["Long side square to the travel.", "Flat leaning sides."],
    motion=dict(kind="slide", axis="along the slot", travel_mm=top(44.7, "scale from first to eleventh line")),
    mount="pushed on the lever of the fader",
    refs=[
        ("SP_LARGE", "the part on its own"),
        ("A_FRONT", "height and outline"),
        ("A_ANG", "height and outline"),
        ("SP_FADER", "the input fader unit under it"),
        ("I9", "how the fader units come out"),
    ],
    build=["Body shared by the wide and the narrow outline.", "Groove 0.5 over the top and down the short ends."],
    unknown=["inside"],
)
P.part(
    "slot_strip_long",
    "Dark room under a 52 mm fader slot, with the bright lever rail",
    "strip",
    dict(
        w=est(9.0, "hidden, wider than the slot", 3),
        d=est(56.0, "hidden, longer than the slot", 3),
        h=est(0.5, "stands for the dark inside", 0.4),
    ),
    look=dict(type="strip"),
    dims=dict(slot_w=top(3.0), slot_len=top(52.0), rail_w=top(1.6, "bright strip seen in the slots of the input faders", 0.5)),
    profile=dict(
        kind="strip",
        c="photo",
        src="B_TOP",
        tol=0.6,
        base="its underside",
        solids=[
            dict(box=[9, 56, 0.5], colour="#070707"),
            dict(box=[1.6, 50, 0.1], at=[0, 0, 0.45], colour="#8d8a84", metal=True),
        ],
    ),
    material="black inside; metal rail of the fader",
    colour="#070707",
    finish="matt black, bright strip in the middle",
    refs=[("B_TOP", "input fader slots"), ("SP_FADER", "the fader unit under it")],
    build=["Dark strip a few mm under the slot with a thin bright rail."],
    unknown=["depth: est. 6 mm under the panel face"],
)
P.part(
    "slot_strip_short",
    "Dark room under a short slider slot",
    "strip",
    dict(
        w=est(7.0, "hidden, wider than the slot", 3),
        d=est(30.0, "hidden, longer than the slot", 3),
        h=est(0.5, "stands for the dark inside", 0.4),
    ),
    look=dict(type="strip"),
    dims=dict(slot_w=top(3.0), slot_len=top(27.0, "26 at the EQ sliders")),
    profile=dict(
        kind="strip",
        c="photo",
        src="A_TOP+B_TOP",
        tol=0.6,
        base="its underside",
        solids=[dict(box=[7, 30, 0.5], colour="#070707")],
    ),
    material="black inside",
    colour="#070707",
    finish="matt black",
    refs=[("B_TOP", "dark slots"), ("A_C1", "dark slots")],
    build=["Dark strip a few mm under the slot."],
    unknown=["depth"],
)

# ---- 6. toggles, lights, window ----------------------------------------------------------------------------------------------------
TILT = 0.2  # sideways per mm of height
P.part(
    "toggle_small",
    "Small toggle (PGM REV, MONITOR SELECT, three REV on the front)",
    "switch",
    dict(dia=hi(5.1, "round black lever"), h=hi(9.2, "flat tip over the panel", 0.6)),
    look=dict(type="switch", style="toggle", cap_color="#141416"),
    dims=dict(
        opening_w=top(6.6, "slot with round ends, along x"),
        opening_d=top(9.6, "along y"),
        opening_corner_r=top(3.2),
        lean_mm=hi(1.8, "the tip stands so far off the middle, toward its position", 0.5),
        front_slot_w=frt(6.2),
        front_slot_h=frt(9.1),
        front_protrude=frt(9.8, "tip face in front of the front wall, solved from two photos", 0.8),
        front_tip_up_normal=frt(0.8, "on the front the tip stands so far over the middle of the slot in NORMAL", 0.8),
        front_tip_down_reverse=frt(4.7, "and so far under it in REVERSE (unit B)", 1.0),
    ),
    profile=dict(
        kind="lever",
        c="photo",
        src="A_ANG+B_TOP+A_C1",
        tol=0.5,
        base="face of the black panel; leaning to the rear (NORMAL, MASTER)",
        solids=[
            dict(cyl=[5.1, 14.48], at=[0, 1.0, -5.0], axis=[0, -TILT, 1], bevel=0.5),
            dict(box=[9.0, 12.0, 0.4], at=[0, 0, -6.0], colour="#070707"),
        ],
    ),
    material="plastic",
    colour="#141416",
    finish="satin black, round edge at the tip",
    motion=dict(kind="flip", axis="y", positions=2),
    refs=[
        ("A_C1", "PGM REV close-up"),
        ("A_FRONT", "three on the front"),
        ("B_TOP", "both on the top"),
        ("A_CORNER", "front, PGM 2 REV"),
    ],
    build=["Round lever with a flat tip and a small round edge in a slot with round ends.", "Lean it toward NORMAL."],
    unknown=["what is under the slot"],
)
P.part(
    "toggle_input",
    "Input toggle PHONO / LINE",
    "switch",
    dict(dia=hi(4.7, "round black rod"), h=hi(15.1, "tip over the black panel", 0.4)),
    look=dict(type="switch", style="toggle", cap_color="#141416"),
    dims=dict(
        opening_dia=top(12.6, "round hole in the bright plate"),
        frame_w=top(8.8, "black switch frame seen in the hole", 0.5),
        frame_d=top(8.6, "", 0.5),
    ),
    profile=dict(
        kind="lever",
        c="photo",
        src="A_ANG+B_TOP+B_LOGO",
        tol=0.4,
        base="face of the black panel",
        solids=[
            dict(cyl=[4.7, 20.1], at=[0, 0, -5.0], bevel=0.6),
            dict(cyl=[13.4, 0.4], at=[0, 0, -6.5], colour="#0a0a0a"),
            dict(box=[8.8, 8.6, 2.6], at=[0, 0, -6.2], r=0.4, colour="#101011"),
            dict(box=[6.4, 6.0, 1.0], at=[0, 0, -4.2], r=0.4, colour="#050505"),
        ],
    ),
    material="plastic",
    colour="#141416",
    finish="satin black, flat tip with a small round edge",
    detail=[
        "Original lever: upright (90 degrees) for PHONO, leaning to 45 degrees for LINE. In all photos it stands upright.",
        "The replacement that the shop sells leans 30 degrees to both sides: do not copy that.",
    ],
    motion=dict(kind="flip", axis="x", positions=2, lean_deg=dict(PHONO=0, LINE=tp(45, "SHOPT", "toward the word LINE", 5))),
    maker_part="IS-05",
    refs=[
        ("B_LOGO", "close-up"),
        ("A_ANG", "height"),
        ("SP_TOG", "the replacement switch unit"),
        ("SP_TOG2", "the replacement switch unit"),
        ("SHOPT", "the two positions of the original lever"),
    ],
    build=["Rod in the middle of a 12.6 hole.", "Black switch frame about 4 under the panel face."],
    unknown=["the inside of the original switch"],
)
P.part(
    "led_power",
    "POWER light",
    "led",
    dict(dia=top(3.2, "round dome"), h=hi(1.3, "dome over the panel", 0.4)),
    look=dict(type="led", style="dome", light="#ff2a1e"),
    dims=dict(opening_dia=top(3.4, "", 0.3)),
    profile=dict(
        kind="revolve",
        c="photo",
        src="A_C1+B_TOP",
        tol=0.3,
        base="face of the black panel",
        rz=[[0, -2.0], [1.6, -2.0], [1.6, 0.2], [1.4, 0.8], [0.9, 1.15], [0, 1.3]],
    ),
    light=dict(colour="#ff2a1e", where="the whole dome; no photo shows it lit, the lens is red"),
    material="clear red plastic, 3 mm LED",
    colour="#a5161a",
    finish="glossy, deep red when off",
    refs=[("A_C1", "close-up"), ("B_TOP", "plan"), ("I6", "POWER LED: illuminates when power is on")],
    build=["Red dome in a 3.4 hole."],
)
MZ = 0.5
P.part(
    "meter_window",
    "Window of the INPUT LEVEL meter",
    "lens",
    dict(w=top(50.6), d=top(72.6), h=est(1.0, "thickness of the window is not seen", 0.5)),
    look=dict(
        type="led_meter",
        style="led_meter",
        orientation="vertical",
        window=dict(rect=[105.7, 203.7, 156.3, 276.3], color="#060607"),
    ),
    dims=dict(
        face_below_plate=hi(0.6, "the window lies a little lower than the bright plate", 0.4),
        leds_below_window_top=est(0.2, "seen right under the face", 0.2),
        bar_w=top(1.6),
        bar_d=top(3.5),
        pitch=top(6.37),
    ),
    profile=dict(
        kind="window",
        c="photo",
        src="A_TOP+B_TOP",
        tol=0.2,
        base="0.5 under the face of the black panel",
        solids=[
            dict(box=[50.3, 72.3, 0.8], colour="#060607"),
            dict(box=[50.3, 72.3, 0.19], at=[0, 0, 0.8], bevel=0.05, colour="#1a1a1c", alpha=0.15),
        ]
        + [
            dict(box=[1.6, 3.5, 0.06], at=[x - 131.0, y - 240.0, 0.8], colour="#3a383c")
            for x in (118.1, 143.75)
            for y in (230.0, 236.4, 242.8, 249.0, 255.4, 261.8, 268.2)
        ],
    ),
    material="dark plastic window, print white",
    colour="#060607",
    finish="high gloss, grey bevel along the edge",
    light=dict(colour="not seen lit", where="7 bars for PGM-1, 7 for PGM-2"),
    detail=["Seven upright bars per side, dark grey when off.", "Words and marks are white-lilac."],
    refs=[
        ("A_TOP", "window, bars, print"),
        ("B_TOP", "window, bars, print"),
        ("A_C4", "close-up"),
        ("A_FRONT", "how deep it lies"),
    ],
    build=[
        "Black glossy window in the opening of the bright plate, 0.6 lower than it.",
        "14 grey bars under the face, white print.",
    ],
    unknown=["colours of the bars when lit: no photo of the original with power on was found"],
)

# ---- 7. sockets and the rest of the walls ---------------------------------------------------------------------------------------------
GOLD, NICKEL = "#c9a24a", "#c9c5bb"
P.part(
    "rca",
    "RCA socket, black insert, gold ring",
    "socket",
    dict(dia=rer(8.3, "gold ring"), protrude=rer(8.0, "end of the ring in front of the wall")),
    look=dict(type="socket", style="rca_black"),
    dims=dict(
        barrel_dia=rer(8.6, "at the wall", 0.4),
        wall_hole_dia=rer(11.6, "dark ring in the wall"),
        hole_dia=rer(3.4, "hole of the pin", 0.5),
    ),
    profile=dict(
        kind="socket",
        c="photo",
        src="A_REAR+B_RCL+C_REAR",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(cyl=[14.0, 0.4], at=[0, 0, -2.0], colour="#0a0a0a"),
            dict(cyl=[11.0, 1.9], at=[0, 0, -1.6], colour="#131314"),
            dict(rz=[[3.6, -1.6], [4.15, -1.6], [4.15, 7.8], [3.95, 8.0], [3.6, 8.0], [3.6, -1.6]], colour=GOLD, metal=True),
            dict(rz=[[1.7, -1.6], [3.6, -1.6], [3.6, 7.6], [1.7, 7.6], [1.7, -1.6]], colour="#101011"),
            dict(cyl=[3.4, 0.2], at=[0, 0, 1.0], colour="#040404"),
        ],
    ),
    material="plastic insert, gold plated ring",
    colour=f"#101011; ring {GOLD}",
    finish="bright gold, black inside; left and right look the same",
    refs=[("B_RCL", "close-up"), ("A_REAR", "from above"), ("B_REAR", "straight on"), ("C_REAR", "4,284 px")],
    build=["Gold ring round a black insert with a 3.4 hole.", "It stands in an 11.6 hole of the wall."],
    unknown=["depth inside"],
)
P.part(
    "jack_635",
    "6.35 mm socket with hexagon nut",
    "socket",
    dict(dia=rer(16.2, "corners of the nut"), protrude=rer(8.2, "end of the ring in front of the wall")),
    look=dict(type="socket", style="jack_6_35_hex"),
    dims=dict(
        nut_flats=rer(14.0),
        body_dia=rer(11.5, "threaded black body"),
        ring_dia=rer(9.2, "bright ring"),
        hole_dia=rer(6.4, "opening"),
        nut_h=rer(2.5, "", 0.6),
    ),
    profile=dict(
        kind="socket",
        c="photo",
        src="A_REAR+A_RCL+B_RCL",
        tol=0.3,
        base="face of the wall",
        solids=[
            dict(
                xy=hexa(16.2),
                h=2.5,
                colour="#8f908c",
                metal=True,
                within=dict(rz=[[0, -0.1], [8.1, -0.1], [8.1, 1.9], [7.1, 2.5], [0, 2.5]]),
            ),
            dict(rz=[[4.6, -3], [5.75, -3], [5.75, 7.4], [5.4, 7.8], [4.6, 7.8], [4.6, -3]], colour="#151516"),
            dict(rz=[[3.2, -8], [4.6, -8], [4.6, 8.2], [4.2, 8.2], [3.2, 7.2], [3.2, -8]], colour=NICKEL, metal=True),
            dict(cyl=[6.4, 0.3], at=[0, 0, -7.8], colour="#050505"),
        ],
    ),
    material="plastic body, nickel nut, nickel plated mouth",
    colour=f"#151516; ring {NICKEL}; nut #8f908c",
    finish="bright metal, black thread",
    refs=[("A_REAR", "both MIC sockets"), ("B_RCL", "close-up"), ("B_REAR", "straight on"), ("C_REAR", "all four")],
    build=["Hexagon nut 14.0 across the flats, black threaded body, nickel mouth."],
    detail=[
        "Nickel coloured mouth on units B and C and on both MIC sockets of unit A. The two gold MASTER OUT sockets of unit A are replacements."
    ],
    unknown=["depth inside"],
)
P.part(
    "jack_phones",
    "PHONES socket, 6.35 mm, with hexagon nut",
    "socket",
    dict(dia=frt(16.2, "corners of the nut"), protrude=frt(6.3, "end of the ring in front of the wall", 0.5)),
    look=dict(type="socket", style="jack_6_35_gold_hex"),
    dims=dict(
        nut_flats=frt(14.0),
        body_dia=frt(11.5, "threaded black body"),
        ring_dia=frt(9.6, "gold ring"),
        hole_dia=frt(6.2, "opening"),
        nut_face=frt(0.4, "face of the nut in front of the wall: the nut sits in an 18.5 hole of the wall", 0.5),
    ),
    profile=dict(
        kind="socket",
        c="photo",
        src="A_CORNER+A_FRONT+B_FRONT",
        tol=0.4,
        base="face of the front wall",
        solids=[
            dict(cyl=[20.0, 0.4], at=[0, 0, -2.6], colour="#0a0a0a"),
            dict(
                xy=hexa(16.2),
                h=2.6,
                at=[0, 0, -2.2],
                colour="#8f908f",
                metal=True,
                within=dict(rz=[[0, -2.3], [8.1, -2.3], [8.1, -0.2], [7.1, 0.4], [0, 0.4]]),
            ),
            dict(rz=[[4.8, -3], [5.75, -3], [5.75, 5.6], [5.4, 6.0], [4.8, 6.0], [4.8, -3]], colour="#151516"),
            dict(rz=[[3.1, -8], [4.8, -8], [4.8, 6.3], [4.4, 6.3], [3.1, 5.2], [3.1, -8]], colour=GOLD, metal=True),
            dict(cyl=[6.2, 0.3], at=[0, 0, -7.8], colour="#050505"),
        ],
    ),
    material="plastic body, nickel nut, gold plated mouth",
    colour=f"#151516; ring {GOLD}; nut #8f908f",
    finish="bright metal, black thread",
    detail=[
        "A new socket on unit A. Unit B also has a gold one of the same shape; the rear sockets of the same unit are nickel, so the first PHONES socket may have been nickel as well."
    ],
    refs=[("A_CORNER", "close-up"), ("A_FRONT", "front"), ("B_FRONT", "front"), ("BLK_EDGE", "front edge of the black version")],
    build=["Like the rear sockets, but its nut sits in a large round hole of the wall, about level with it."],
    unknown=["depth inside", "the socket fitted by the factory"],
)
P.part(
    "gnd_post",
    "Ground post",
    "terminal",
    dict(dia=rer(9.0, "knurled nut"), protrude=rer(12.6, "face in front of the wall", 0.5)),
    look=dict(type="terminal", style="ground"),
    dims=dict(face_recess_dia=rer(5.5, "sunk middle of the face", 0.8), shank_dia=est(5.0, "behind the nut, hidden", 1.5)),
    profile=dict(
        kind="revolve",
        c="photo",
        src="A_REAR+C_REAR+B_REARUP",
        tol=0.4,
        base="face of the rear wall",
        rz=[[0, 0], [4.0, 0], [4.0, 2.0], [4.5, 2.2], [4.5, 12.2], [4.1, 12.6], [0, 12.6]],
        solids=[
            dict(rz=[[0, 0], [4.0, 0], [4.0, 3.0], [0, 3.0]], metal=True),
            dict(xy=fluted(4.5, 4.3, 36), h=9.8, at=[0, 0, 2.4], metal=True),
            dict(rz=[[2.75, 12.0], [4.25, 12.0], [4.05, 12.6], [2.75, 12.6], [2.75, 12.0]], metal=True),
            dict(cyl=[5.5, 0.3], at=[0, 0, 12.0], colour="#8f8d88", metal=True),
        ],
    ),
    material="nickel plated metal",
    colour="#b9b7b1",
    finish="knurled side, turned face",
    motion=dict(kind="rotate", axis="out", range_deg=est(720, "a nut on a thread", 360)),
    refs=[("A_REAR", "from above"), ("C_REAR", "from above, 4,284 px"), ("B_REAR", "straight on"), ("I12", "drawing")],
    build=["Knurled nut with a sunk face on a short post."],
    unknown=["count of the knurls (36 taken)"],
)
P.part(
    "power_button",
    "Power button",
    "button",
    dict(w=rer(6.8), hgt=rer(11.8), protrude=rer(7.3, "face in front of the wall", 0.6)),
    look=dict(type="button", style="rect_dark"),
    dims=dict(hole_w=rer(8.2), hole_h=rer(13.6)),
    profile=dict(
        kind="cap",
        c="photo",
        src="A_RCL+B_RCL+B_REAR",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(box=[6.8, 11.8, 11.3], at=[0, 0, -4.0], r=0.5, bevel=0.4),
            dict(box=[9.0, 14.4, 0.3], at=[0, 0, -4.0], colour="#060606"),
        ],
    ),
    material="plastic",
    colour="#161617",
    finish="satin black",
    motion=dict(kind="press", axis="out", travel_mm=est(3.0, "latching push switch; no photo shows it pressed", 1.5)),
    refs=[("A_RCL", "close-up"), ("B_RCL", "close-up"), ("B_REAR", "straight on")],
    build=["Upright black button with small round edges in an 8.2 x 13.6 opening."],
    unknown=["how deep it lies when it is on"],
)
P.part(
    "ac_inlet",
    "AC 12 V inlet",
    "socket",
    dict(
        w=rer(6.0, "opening in the wall 6.2"),
        hgt=rer(5.4, "opening in the wall 5.6"),
        protrude=est(0.2, "a hole in the wall, the socket stands behind it", 0.3),
    ),
    look=dict(type="socket", style="dc_in"),
    dims=dict(pin_dia=est(2.0, "bright pin seen in the dark hole; common size 2.1", 0.5)),
    profile=dict(
        kind="socket",
        c="photo",
        src="A_RCL+B_RCL",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(box=[9.0, 8.4, 0.3], at=[0, 0, -7.0], colour="#050505"),
            dict(rz=[[2.7, -6.8], [4.0, -6.8], [4.0, -1.4], [2.7, -1.4], [2.7, -6.8]], colour="#0e0e0f"),
            dict(cyl=[2.0, 5.0], at=[0, 0, -6.8], bevel=0.4, colour="#b8b6b0", metal=True),
        ],
    ),
    material="plastic, metal pin",
    colour="#0e0e0f",
    finish="black, bright pin",
    refs=[("A_RCL", "close-up"), ("B_RCL", "close-up"), ("I15", "adaptor AC-12A, 12 V AC, 1000 mA")],
    build=["Dark round socket with a bright pin behind a 6.2 x 5.6 opening."],
    unknown=["exact type of the plug, depth"],
)

# ---- 8. places ---------------------------------------------------------------------------------------------------------------------
P.place("case_shell", "body", 131.0, 174.0, FOOT, note=MID)
P.place(
    "front_wall",
    "front_wall",
    131.0,
    FY - 1.2,
    photo(Hv - 38.6, "A_FRONT+B_CORNER", "middle of the wall", 0.4),
    parent="body",
    face="front",
)
P.place(
    "rear_wall",
    "rear_wall",
    131.0,
    RY + 1.2,
    photo(Hv - 38.6, "B_REAR+A_REAR", "middle of the wall", 0.4),
    parent="body",
    face="rear",
)
P.place("top_panel_cover", "top_panel", W / 2, D / 2, H - 1.4, parent="body")
P.place("lower_plate", "lower_plate", top(PX, "middle of the plate"), top(PY, "middle of the plate"), H, parent="top_panel")
for x, a in ((24.1, "left"), (237.9, "right")):
    for y, b in ((31.2, "rear"), (322.3, "front")):
        P.place("foot", f"foot_{b}_{a}", bot(x), bot(y), 0.0, parent="body")
for i, (x, y) in enumerate([(19.0, 17.5), (243.0, 17.5)], 1):
    P.place("screw_panel", f"screw_panel_{i}", top(x), top(y), H - 0.95, parent="top_panel", face="top")
for i, (x, y) in enumerate([(19.0, 143.5), (243.0, 143.5), (19.0, 335.5), (243.0, 335.5)], 1):
    P.place("screw_plate", f"screw_plate_{i}", top(x), top(y), H + UPv - 0.85, parent="lower_plate", face="top")
for i, (x, z) in enumerate([(33.0, -8.6), (33.0, -50.3), (229.4, -8.6)], 1):
    P.place("screw_wall", f"screw_front_{i}", frt(x), FYv, frt(Z(z)), parent="front_wall", face="front")
P.place("screw_wall", "screw_front_4", frt(217.5, "beside PHONES"), FYv, frt(Z(-50.3)), parent="front_wall", face="front")
for i, (x, z) in enumerate(
    [(24.3, -6.7), (130.8, -6.7), (237.5, -6.5), (76.0, -44.0), (110.0, -44.0), (146.0, -44.0), (217.7, -47.0), (238.0, -47.0)], 1
):
    P.place(
        "screw_wall",
        f"screw_rear_{i}",
        rer(x),
        RYv,
        rer(Z(z)),
        parent="rear_wall",
        face="rear",
        note="between the RCA sockets" if 3 < i < 7 else "beside the power button" if i > 6 else None,
    )
for a, x, face in (("left", CX0 + 0.8, "left"), ("right", CX1 - 0.8, "right")):
    P.place(
        "screw_end",
        f"screw_{a}",
        x,
        photo(177.0, "A_LEFT+A_RIGHT+B_LEFT+B_RIGHT", "one screw in the middle of the end", 0.6),
        photo(Z(-7.5), "A_LEFT+A_RIGHT+B_LEFT+B_RIGHT", "close under the panel", 0.5),
        parent="body",
        face=face,
    )
for i, (x, y) in enumerate([(48.0, 16.0), (213.7, 16.0), (48.0, 338.0), (213.7, 338.0)], 1):
    P.place("screw_bottom", f"screw_bottom_{i}", bot(x), bot(y), FOOT + 0.7, parent="body", face="bottom")

for id, x, y, name, label, ang in ROT:
    P.put(
        "knob",
        id,
        (top(x), top(y)),
        id.split(".")[0].replace("pgm", "program "),
        name,
        label=label,
        angle_deg=ang,
        scale=dict(ticks_at_deg=[-150 + 30 * i for i in range(11)], r0_mm=7.0, r1_mm=10.0, note="drawn as printed_ticks"),
        manual_ref="p.6",
    )
for i, (x, id, name, lab) in enumerate(
    [
        (33.0, "mic.lo", "MIC EQ LO", "LO"),
        (58.0, "mic.hi", "MIC EQ HI", "HI"),
        (86.5, "pgm1.lo", "EQ LO, program 1", "LO"),
        (102.5, "pgm1.mid", "EQ MID, program 1", "MID"),
        (118.5, "pgm1.hi", "EQ HI, program 1", "HI"),
        (143.5, "pgm2.lo", "EQ LO, program 2", "LO"),
        (159.5, "pgm2.mid", "EQ MID, program 2", "MID"),
        (175.5, "pgm2.hi", "EQ HI, program 2", "HI"),
    ]
):
    P.put(
        "eq_cap",
        id,
        (top(x), top(77.0, "near its middle in the photos; any place in the slot is right", 1.0)),
        id.split(".")[0].replace("pgm", "program "),
        name,
        label=lab,
        orientation="vertical",
        slot=dict(x=x, y0=64.0, y1=90.0, w=3.0),
        travel_mm=20,
        scale=dict(y0=67.0, y1=87.0, marks=9, range_db=[12, -12] if i < 2 else [6, -24], note="drawn as printed_lines"),
        manual_ref="p.6",
    )
    P.place("slot_strip_short", f"slot_{id.replace('.', '_')}", top(x), top(77.0), H - 6.5, parent="top_panel")
for id, x, y, slot, section, name, label, low in SLOPED:
    flat = "y" in slot
    kw = (
        dict(
            orientation="horizontal",
            cap=dict(w=12.0, d=16.2, h=14.4, color=CAP, finish="satin champagne", line=True, line_color="#6e665b"),
        )
        if flat
        else dict(orientation="vertical")
    )
    P.put(
        "sloped_cap",
        id,
        (top(x), top(y, "as in the photos; any place in the slot is right", 1.0)),
        section,
        name,
        label=label,
        slot=slot,
        travel_mm=20,
        scale=dict(marks=9, note="drawn as printed_lines"),
        manual_ref="p.6",
        **kw,
        **(dict(plate_rise=UPv) if low else {}),
    )
    P.place(
        "slot_strip_short",
        f"slot_{id.replace('.', '_')}",
        x,
        slot["y"] if flat else (slot["y0"] + slot["y1"]) / 2,
        H - 6.5,
        rot=90 if flat else None,
        parent="top_panel",
    )
for i, x in ((1, 91.0), (2, 171.0)):
    P.put(
        "large_cap",
        f"pgm{i}.fader",
        (top(x), top(227.5, "at 10 as in the photos; any place in the slot is right", 1.0)),
        f"program {i}",
        f"Input fader, program {i}",
        label="LEVEL",
        orientation="vertical",
        slot=dict(x=x, y0=223.0, y1=275.0, w=3.0),
        travel_mm=44.7,
        scale=dict(y0=226.9, y1=271.6, marks=11, labels=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0], note="drawn as printed_lines"),
        plate_rise=UPv,
        manual_ref="p.6",
        maker_unit="IF-07PCV or IF-07PRO (named in the manual of the ISP edition)",
    )
    P.place("slot_strip_long", f"slot_fader_{i}", x, 249.0, H - 6.5, parent="top_panel")
    P.put(
        "toggle_input",
        f"pgm{i}.input",
        (top(x), top(169.3)),
        f"program {i}",
        f"Input selector PHONO {i} / LINE {i}",
        label="INPUT",
        sublabel=f"PHONO {i}",
        positions=["PHONO", "LINE"],
        position=0,
        lean_deg=[0, 45],
        line_is="right of the lever" if i == 1 else "left of the lever",
        plate_rise=UPv,
    )
P.put(
    "large_cap",
    "mixer.crossfader",
    (top(131.0, "middle; any place in the slot is right", 1.0), top(317.0)),
    "crossfader",
    "Crossfader",
    type="crossfader",
    style="crossfader",
    orientation="horizontal",
    cap=dict(w=9.3, d=20.0, h=16.3, color=CAPTOP, finish="satin silver-champagne", shape="flat", line=True, line_color="#6e665b"),
    slot=dict(y=317.0, x0=105.0, x1=157.0, w=3.0),
    travel_mm=44.8,
    scale=dict(x0=108.6, x1=153.4, marks=11, note="drawn as printed_lines"),
    plate_rise=UPv,
    manual_ref="p.6",
    maker_unit="CF-05PCV or CF-05PRO (named in the manual of the ISP edition)",
)
P.place("slot_strip_long", "slot_crossfader", 131.0, 317.0, H - 6.5, rot=90, parent="top_panel")
P.put(
    "toggle_small",
    "pgm.reverse",
    (top(131.0), top(39.8)),
    "program",
    "PGM REV: swaps program 1 and 2",
    label="PGM REV",
    positions=["NORMAL", "REVERSE"],
    position=0,
)
P.put(
    "toggle_small",
    "monitor.select",
    (top(233.0), top(119.8)),
    "monitor",
    "MONITOR SELECT: MASTER / CUE",
    label="MONITOR SELECT",
    positions=["MASTER", "CUE"],
    position=0,
)
P.put("led_power", "master.power_led", (top(228.15), top(22.8)), "master", "POWER light", label="POWER")
P.put(
    "meter_window",
    "mixer.input_level",
    (top(131.0), top(240.0)),
    "meter",
    "INPUT LEVEL meter, PGM-1 and PGM-2",
    label="INPUT LEVEL",
    z_base=Hv - 0.5,
    leds=dict(
        count=7,
        pitch=6.367,
        y0=230.0,
        w=1.6,
        d=3.5,
        shape="rect",
        columns=[118.1, 143.75],
        scale_db=[6, 3, 0, -3, -6, -10, -20],
        colors=["#3a383c"] * 7,
        lit=0,
        note="colours as they look when off; lit colours are not known",
    ),
)
FN = [("pgm1", 91.0, "PGM 1", "I.F. REV."), ("cf", 131.0, "CROSS FADER", "C.F. REV."), ("pgm2", 171.0, "PGM 2", "I.F. REV.")]
for id, x, t, r in FN:
    P.put(
        "toggle_small",
        f"front.{id}_reverse",
        (frt(x), frt(Z(-22.4))),
        "front",
        f"{t} reverse",
        face="front",
        face_y=FYv,
        label=r,
        positions=["NORMAL", "REVERSE"],
        position=0,
    )
    P.put(
        "knob",
        f"front.{id}_curve",
        (frt(x), frt(Z(-50.0))),
        "front",
        f"{t} curve",
        face="front",
        face_y=FYv + 0.6,
        label="CURVE",
        angle_deg=0,
        protrude=20.5,
        note="stands on a nut: its top ends 21.1 in front of the wall",
    )
P.put(
    "jack_phones",
    "front.phones",
    (frt(229.2), frt(Z(-50.0))),
    "front",
    "PHONES, 6.35 mm",
    face="front",
    face_y=FYv,
    label="PHONES",
)
for key, a, b in (("line1", "LINE 1", "PHONO 1"), ("line2", "LINE 2", "PHONO 2"), ("sess", "SESSION IN", "MASTER OUT")):
    for x, side in zip(RCA_X[key], "LR"):
        for z, lab in ((-36.8, a), (-50.8, b)):
            P.put(
                "rca",
                f"rear.{lab.lower().replace(' ', '_')}_{side.lower()}",
                (rer(x), rer(Z(z))),
                "rear",
                f"{lab} {side}, RCA",
                face="rear",
                face_y=RYv,
                label=lab,
            )
for id, x, z, name, lab in JACKS:
    P.put("jack_635", f"rear.{id}", (rer(x), rer(Z(z))), "rear", name, face="rear", face_y=RYv, label=lab)
for i, x in ((1, 75.1), (2, 109.4)):
    P.put("gnd_post", f"rear.gnd_{i}", (rer(x), rer(Z(-67.1))), "rear", f"GND {i}", face="rear", face_y=RYv, label=f"GND {i}")
P.put(
    "power_button",
    "rear.power",
    (rer(227.3), rer(Z(-46.4))),
    "rear",
    "Power on / off",
    face="rear",
    face_y=RYv,
    label="POWER",
    d=11.8,
)
P.put("ac_inlet", "rear.ac12v", (rer(216.8), rer(Z(-57.0))), "rear", "AC 12 V inlet", face="rear", face_y=RYv, label="AC 12V")

# ---- 9. printing ---------------------------------------------------------------------------------------------------------------------
LOW = dict(level=UPv)


def T(t, x0, y0, x1, y1, color=CREAM, src="A_TOP+B_TOP", **kw):
    P.text(t, [x0, y0, x1, y1], src, color=color, **kw)


def lines(L, mm, color=CREAM, src="A_TOP+B_TOP", **kw):
    P.print(
        "printed_lines",
        [min(q[0] for q in L), min(min(q[1], q[3]) for q in L), max(q[2] for q in L), max(max(q[1], q[3]) for q in L)],
        src,
        points=[[round(v, 2) for v in q] for q in L],
        line_mm=mm,
        color=color,
        **kw,
    )


def fill(r, color, src="A_TOP+B_TOP", **kw):
    P.print("printed_fill", [round(v, 2) for v in r], src, color=color, corner_r=0.05, **kw)


def bar(x0, xr, x1, y0, y1, **kw):
    fill([x0, y0, xr, y1], RED, note="red square at the left end of the title bar", **kw)
    fill([xr, y0, x1, y1], BAR, note="grey-blue title bar; the title is printed over its upper part", **kw)


def icon(what, outlines, color, src, face="top", **kw):
    pts = [p for o in outlines for p in o]
    P.print(
        "printed_icon",
        [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
        src,
        face=face,
        icon=what,
        outlines=[[[round(a, 2), round(b, 2)] for a, b in o] for o in outlines],
        color=color,
        **kw,
    )


for q in ((24.3, 27.8, 71.5), (77.95, 81.5, 125.6), (136.4, 139.7, 184.4), (190.65, 193.95, 240.4)):
    bar(*q, 16.0, 18.8)
bar(190.5, 193.9, 240.8, 59.25, 61.95)
bar(190.2, 193.5, 240.3, 102.3, 105.1)
lines(
    [
        [18.9, 20.2, 18.9, 135.3],
        [74.7, 16.1, 74.7, 135.3],
        [131.2, 95.0, 131.2, 135.4],
        [187.4, 16.1, 187.4, 135.3],
        [243.2, 20.5, 243.2, 135.2],
    ],
    0.35,
    note="dividers between the sections",
)
for t, *q in (
    ("MIC", 43.1, 14.4, 51.2, 17.3),
    ("PGM 1", 95, 14.4, 109.4, 17.3),
    ("PGM 2", 151.3, 14.4, 165.9, 17.3),
    ("MASTER", 207.5, 14.4, 226, 17.3),
    ("SUB MIC", 25.6, 22.2, 40.5, 24.8),
    ("MAIN MIC", 50.6, 22.2, 67.1, 24.8),
    ("GAIN", 82.4, 21.9, 92, 24.6),
    ("GAIN", 171.3, 21.9, 181, 24.6),
    ("PGM REV", 121.9, 22.1, 141.4, 24.8),
    ("NORMAL", 116.2, 33.2, 128, 35.4),
    ("REVERSE", 116.8, 44.9, 129.7, 47),
    ("MIN", 21.7, 47.3, 27.4, 49.5),
    ("MAX", 37.8, 47.3, 44.6, 49.5),
    ("MIN", 47.2, 47.3, 52.9, 49.5),
    ("MAX", 62.8, 47.3, 69.5, 49.5),
    ("MIN", 90.7, 47.3, 96.2, 49.5),
    ("MAX", 108.5, 47.3, 115.2, 49.5),
    ("MIN", 147.7, 47.3, 153.3, 49.5),
    ("MAX", 165.6, 47.3, 172.3, 49.5),
    ("MIN", 204.8, 86.7, 210.4, 88.9),
    ("MAX", 222.6, 86.7, 229.3, 88.9),
    ("EQ.", 42, 58.4, 48.5, 61.2),
    ("EQ.", 99.5, 58.6, 105.9, 61.4),
    ("EQ.", 157.1, 58.6, 163.4, 61.4),
    ("+12", 42.2, 64.7, 48.1, 67),
    ("0", 44.2, 75.8, 46.1, 78.2),
    ("-12", 42.6, 86.3, 47.8, 88.8),
    ("dB", 43.7, 89.9, 47.4, 92),
    ("+6", 129.3, 65.3, 133.1, 67.8),
    ("-24", 128.7, 86.6, 133.6, 89),
    ("dB", 129.4, 90, 133.1, 92.2),
    ("LO", 30.9, 92.1, 35.1, 94.2),
    ("HI", 56.6, 92.1, 59.9, 94.2),
    ("LO", 84.7, 92.1, 88.6, 94.2),
    ("MID", 100, 92.1, 105.5, 94.2),
    ("HI", 117.1, 92.1, 120.3, 94.2),
    ("LO", 141.7, 92.1, 145.8, 94.2),
    ("MID", 157, 92.1, 162.5, 94.2),
    ("HI", 174.2, 92.1, 177.3, 94.2),
    ("PAN", 42.5, 102.9, 50, 105.5),
    ("BALANCE", 94.4, 103.1, 111.6, 105.8),
    ("BALANCE", 150.8, 103.1, 167.9, 105.8),
    ("L", 28.1, 117.2, 30.1, 119.8),
    ("R", 60.9, 117.2, 63.4, 119.8),
    ("L", 85.6, 117.2, 87.5, 119.8),
    ("R", 118, 117.2, 120.5, 119.8),
    ("L", 142.6, 117.2, 144.3, 119.8),
    ("R", 174.8, 117.2, 177.3, 119.8),
    ("LEVEL", 194.1, 22.2, 205.2, 24.8),
    ("MAX", 198.1, 26.9, 204.8, 29),
    ("MIN", 199.1, 46.5, 204.6, 48.8),
    ("POWER", 229.7, 24.6, 241.3, 27.3),
    ("SESSION MIX", 203.3, 57.8, 230.5, 60.8),
    ("MONITOR SELECT", 198.8, 100.5, 234.5, 103.7),
    ("MASTER", 215.7, 112.4, 230.7, 115),
    ("CUE", 220.4, 124.3, 227.8, 126.9),
):
    T(t, *q, style="bold" if t in ("+12", "0", "-12", "+6", "-24", "dB") else "bold italic")
for _, x, y, *_ in ROT:
    P.print(
        "printed_ticks",
        [x - 10, y - 10, x + 10, y + 8.7],
        "A_TOP+B_TOP",
        centre=[x, y],
        r0=7.0,
        r1=10.0,
        marks=[[-150 + 30 * i, 0.35] for i in range(11)],
        color=CREAM,
        note="eleven ticks every 30 degrees from MIN to MAX",
    )
YS = [67.0 + 2.5 * i for i in range(9)]


def eq_scale(x0, x1, slots):
    for major in (True, False):
        L = []
        for i, y in enumerate(YS):
            if (i % 4 == 0) == major:
                a = x0
                for s in slots:
                    L.append([a, y, s - 1.65, y])
                    a = s + 1.65
                L.append([a, y, x1, y])
        lines(L, 0.55 if major else 0.4, note="EQ scale: lines 1, 5 and 9 are thicker; free round each slot")


eq_scale(24.85, 40.7, [33.0])
eq_scale(50.0, 65.8, [58.0])
eq_scale(78.55, 126.5, [86.5, 102.5, 118.5])
eq_scale(135.9, 183.7, [143.5, 159.5, 175.5])


def scale9(horizontal, a0, a1, parts, color, **kw):
    A = [a0 + (a1 - a0) * i / 8 for i in range(9)]
    L = [[a, p, a, q] if horizontal else [p, a, q, a] for a in A for p, q in parts]
    lines(L, 0.35, color, note="nine lines, free round the slot", **kw)


scale9(False, 27.9, 47.9, [(206.1, 214.8), (218.3, 227.1)], CREAM)
scale9(True, 35.5, 55.6, [(107.7, 116.4), (119.8, 129.0)], CREAM)
scale9(True, 92.7, 112.6, [(108.1, 116.8), (120.3, 129.3)], CREAM)
scale9(True, 149.45, 169.4, [(108.1, 116.8), (120.3, 129.3)], CREAM)
scale9(False, 159.5, 179.5, [(222.3, 231.0), (234.6, 243.3)], INK, **LOW)
scale9(True, 212.75, 232.9, [(200.1, 208.8), (212.6, 221.1)], INK, **LOW)
lines(
    [
        [129.0, 25.8, 129.0, 31.0],
        [133.1, 25.8, 133.1, 31.0],
        [129.0, 48.0, 129.0, 53.9],
        [133.1, 48.0, 133.1, 53.9],
        [129.0, 53.9, 133.1, 58.0],
        [129.0, 58.0, 133.1, 53.9],
        [129.0, 58.0, 129.0, 61.2],
        [133.1, 58.0, 133.1, 61.2],
    ],
    0.35,
    note="PGM REV sign: two straight arrows above the toggle, two crossing arrows below",
)
icon(
    "four arrow heads of the PGM REV sign",
    [[[x - 0.9, y], [x + 0.9, y], [x, y + 2.9]] for x in (129.0, 133.1) for y in (30.8, 60.9)],
    CREAM,
    "A_TOP+B_TOP",
)
# bright plate
K5 = dict(color=INK, **LOW)
for q in (
    (69.6, 72.8, 127.6, 149.9, 152.4),
    (134.2, 137.4, 193.9, 149.9, 152.4),
    (200.3, 203.6, 246.0, 149.9, 152.4),
    (200.3, 203.6, 246.0, 194.6, 197.1),
    (68.4, 71.7, 194.5, 297.5, 300.1),
):
    bar(*q, **LOW)
lines(
    [[66.2, 149.6, 66.2, 342.0], [131.1, 149.6, 131.1, 203.7], [131.1, 276.3, 131.1, 292.4], [197.0, 149.6, 197.0, 342.0]],
    0.4,
    INK,
    note="dividers",
    **LOW,
)
for t, *q in (
    ("PGM 1", 92.4, 148.0, 106.6, 150.8),
    ("PGM 2", 155.9, 148.0, 170.3, 150.8),
    ("INPUT", 73.0, 154.4, 84.5, 157.1),
    ("INPUT", 139.6, 154.4, 151.3, 157.1),
    ("PHONO 1", 68.4, 165.9, 81.6, 168.0),
    ("PHONO 2", 180.3, 165.9, 193.8, 168.0),
    ("LINE 1", 102, 171.5, 110.9, 173.7),
    ("LINE 2", 150.7, 171.5, 159.9, 173.7),
    ("MONITOR LEVEL", 208.6, 148, 237.4, 150.9),
    ("MAX", 213.9, 158.8, 220.4, 160.9),
    ("MIN", 214.8, 178.2, 220.2, 180.2),
    ("C.F. MONITOR", 209.8, 192.7, 235.5, 195.6),
    ("PGM 1", 208.8, 222.8, 218.1, 225),
    ("PGM 2", 227.6, 222.8, 237.1, 225),
    ("LEVEL", 85.6, 216.6, 97.7, 219.3),
    ("LEVEL", 164.9, 216.6, 176.9, 219.3),
):
    T(t, *q, style="bold italic", **K5)
FY11 = [226.9 + 4.47 * i for i in range(11)]
for x, parts in ((75.2, [(74.1, 88.1), (94.4, 103.9)]), (159.4, [(158.2, 167.7), (174.1, 188.0)])):
    lines([[p, y, q, y] for y in FY11 for p, q in parts], 0.4, INK, note="scale of the input fader, 10 at the rear", **LOW)
    for n, y in zip(range(10, -1, -1), FY11):
        wide = 2.9 if n == 10 else 1.5
        T(
            str(n),
            round(x - 0.75, 2),
            round(y - 2.75, 2),
            round(x - 0.75 + wide, 2),
            round(y - 0.65, 2),
            style="bold italic",
            **K5,
        )
lines(
    [[108.6 + 4.48 * i, a, 108.6 + 4.48 * i, b] for i in range(11) for a, b in ((306.4, 315.1), (319.5, 329.05))],
    0.4,
    INK,
    src="A_TOP+I5",
    note="crossfader scale, eleven ticks (worn off on many used units)",
    **LOW,
)
for tip, base, n, a, b in ((83.7, 100.9, "1", 95.7, 97.3), (178.3, 161.1, "2", 162.9, 166.5)):
    icon(
        f"triangle that points away from the crossfader, the figure {n} left open in it",
        [[[tip, 317.9], [base, 313.2], [base, 322.2]]],
        BAR,
        "A_TOP",
        note="grey-blue like the bars",
        **LOW,
    )
    T(
        n,
        a,
        315.2,
        b,
        320.2,
        src="A_CORNER+A_TOP",
        color="#d9d0b8",
        level=round(UPv + 0.02, 2),
        style="bold italic",
        note="bare metal seen through the triangle",
    )
for cx, gaps, L in (
    (91.0, (270, 90), [[69.0, 169.4, 83.1, 169.4], [99.3, 169.4, 111.0, 169.4]]),
    (171.0, (270, 90), [[151.0, 169.4, 162.8, 169.4], [178.9, 169.4, 192.7, 169.4]]),
):
    P.print(
        "printed_arc",
        [cx - 8.5, 160.8, cx + 8.5, 177.8],
        "A_TOP+B_TOP",
        centre=[cx, 169.3],
        r_outer=8.5,
        arcs=[dict(a0=-86, a1=86, w0=0.4, w1=0.4), dict(a0=94, a1=266, w0=0.4, w1=0.4)],
        color=INK,
        note="ring round the input toggle, open at both lines",
        **LOW,
    )
    lines(L, 0.4, INK, note="lines from the ring to PHONO and LINE", **LOW)
MT = dict(level=round(MZ + 0.05, 2))
MW = "#dcd9e6"
for t, *q in (
    ("INPUT LEVEL", 117.6, 206.4, 144.0, 209.3),
    ("PGM-1", 113.8, 217.1, 122.3, 219.3),
    ("PGM-2", 139.3, 217.1, 148.4, 219.3),
    ("dB", 129.1, 271.3, 132.4, 273.3),
):
    T(t, *q, color=MW, **MT)
for t, y, w in zip(
    ("+6", "+3", "0", "-3", "-6", "-10", "-20"),
    (230.0, 236.4, 242.8, 249.0, 255.4, 261.8, 268.2),
    (4.1, 4.1, 1.8, 4.4, 4.4, 5.6, 6.0),
):
    T(t, 131 - w / 2, y - 1.05, 131 + w / 2, y + 1.05, color=MW, **MT)
lines([[130.9, 210.3, 130.9, 227.9]], 0.4, MW, note="line under INPUT LEVEL", **MT)
lines(
    [
        [a, y, b, y]
        for y in (230.0, 236.4, 242.8, 249.0, 255.4, 261.8, 268.2)
        for a, b in ((113.1, 115.1), (121, 126), (135.9, 140.9), (146.8, 148.8))
    ],
    0.35,
    MW,
    note="marks beside the bars",
    **MT,
)
P.brand([6.3, 149.95, 61.8, 161.7], "A_TOP+B_TOP", "maker emblem and name, red", **LOW)
P.brand(
    [6.7, 164.8, 62.4, 168.6],
    "A_TOP+B_TOP",
    "slanted grey-blue bar with the maker's slogan in small black letters, its left 8 mm red",
    **LOW,
)
P.brand([6.3, 169.8, 61.9, 175.1], "A_TOP+B_TOP", "model name in outline letters", **LOW)

# front
FR = "A_FRONT+B_FRONT"


def TW(t, x0, x1, za, zb, face, src, color=CREAM, **kw):
    P.text(t, [x0, Z(min(za, zb)), x1, Z(max(za, zb))], src, face=face, color=color, **kw)


def LW(L, mm, face, src, color=CREAM, **kw):
    L = [[a, Z(b), c, Z(d)] for a, b, c, d in L]
    P.print(
        "printed_lines",
        [
            min(min(q[0], q[2]) for q in L),
            min(min(q[1], q[3]) for q in L),
            max(max(q[0], q[2]) for q in L),
            max(max(q[1], q[3]) for q in L),
        ],
        src,
        face=face,
        points=[[round(v, 2) for v in q] for q in L],
        line_mm=mm,
        color=color,
        **kw,
    )


LW(
    [
        [74.4, -15.1, 74.4, -73],
        [74.4, -15.1, 111.2, -15.1],
        [113.6, -15.1, 113.6, -73],
        [113.6, -15.1, 152.2, -15.1],
        [154.6, -15.1, 154.6, -73],
        [154.6, -15.1, 193, -15.1],
    ],
    0.5,
    "front",
    FR,
    note="angle over and beside each of the three groups",
)
for t, a, b, z0, z1 in (
    ("PGM 1", 84.2, 97.7, -10.5, -13.6),
    ("CROSS FADER", 117.3, 145.6, -10.5, -13.6),
    ("PGM 2", 165, 178.5, -10.5, -13.6),
    ("I.F. REV.", 75.5, 88.3, -16.3, -18.8),
    ("C.F. REV.", 114.8, 128.5, -16.3, -18.8),
    ("I.F. REV.", 156.2, 168.8, -16.3, -18.8),
    ("NORMAL", 95.4, 108.4, -19, -21.5),
    ("NORMAL", 136, 149, -19, -21.5),
    ("NORMAL", 176.2, 189, -19, -21.5),
    ("REVERSE", 94.7, 109.2, -27.4, -30),
    ("REVERSE", 135.2, 149.5, -27.4, -30),
    ("REVERSE", 175.5, 190, -27.4, -30),
    ("CURVE", 98, 108.5, -36, -38.6),
    ("CURVE", 138, 148.5, -36, -38.6),
    ("CURVE", 178, 188.5, -36, -38.6),
    ("PHONES", 222, 235.5, -34.5, -37),
):
    TW(t, a, b, z0, z1, "front", FR, style="bold italic")
for x in (91.0, 131.0, 171.0):
    cf, L = x == 131.0, [[x, -40, x, -43]]
    slow = [[x - 4.7, -40.0, x - 0.5, -37.3], [x - 0.5, -37.3, x + 4.9, -37.3]]  # above: rises, then level
    left = [[x - 14.2, -61.0, x - 7.0, -58.5]]
    right = [[x + 5.4, -61.0, x + 6.9, -58.5], [x + 6.9, -58.5, x + 15.0, -58.5]]
    if cf:  # both curves in one sign: the mirror image is laid over it
        slow = [[x - 4.7, -40.0, x - 1.0, -37.3], [x - 4.7, -37.3, x + 4.7, -37.3], [x + 1.6, -37.3, x + 4.9, -40.0]]
        left = [
            [x - 13.6, -61.0, x - 8.0, -58.5],
            [x - 8.0, -58.5, x - 6.0, -58.5],
            [x - 13.6, -58.5, x - 11.8, -58.5],
            [x - 11.8, -58.5, x - 6.0, -61.0],
        ]
        right = [[x + 6.0, -60.0, x + 6.9, -58.5], [x + 6.9, -58.5, x + 14.2, -58.5], [x + 12.8, -58.5, x + 14.3, -61.0]]
    L += slow + left + right
    LW(
        L,
        0.4,
        "front",
        FR,
        note="small curve signs above, left and right of the knob and the middle tick"
        + ("; the signs of the crossfader show both curves over each other" if cf else ""),
    )
    for s in (-1, 1):
        a = [
            [x + s * r * math.sin(math.radians(t)), Z(-50 + r * math.cos(math.radians(t)))]
            for r in (11.5,)
            for t in range(44, 92, 8)
        ]
        P.print(
            "printed_path",
            [min(p[0] for p in a), min(p[1] for p in a), max(p[0] for p in a), max(p[1] for p in a)],
            FR,
            face="front",
            points=[[round(u, 2), round(v, 2)] for u, v in a],
            line_mm=0.4,
            color=CREAM,
            note="arc with an arrow head beside the knob",
        )
        icon(
            "arrow head",
            [[[x + s * 11.4 - 0.95, Z(-49.2)], [x + s * 11.4 + 0.95, Z(-49.2)], [x + s * 11.3, Z(-51.5)]]],
            CREAM,
            FR,
            face="front",
        )
P.brand([17, Z(-29), 72, Z(-17.3)], FR, "maker emblem and name", face="front", color=CREAM)
P.brand([21, Z(-37.5), 70, Z(-32)], FR, "model name", face="front", color=CREAM)
P.brand([18, Z(-40.8), 71.7, Z(-38.4)], FR, "maker's slogan in small capitals", face="front", color=CREAM)

# rear: x as seen from above (as you look at the rear, x runs from right to left)
RR = "B_REAR+A_REAR+C_REAR"


def frame(x0, x1, za, zb, mm=0.4, **kw):
    P.print("printed_frame", [x0, Z(min(za, zb)), x1, Z(max(za, zb))], RR, face="rear", line_mm=mm, color=CREAM, **kw)


def fillr(x0, x1, za, zb, **kw):
    P.print("printed_fill", [x0, Z(min(za, zb)), x1, Z(max(za, zb))], RR, face="rear", color=CREAM, corner_r=0.1, **kw)


frame(12.8, 59.3, -12.1, -19.4, 0.3, corner_r=1.0)
frame(13.2, 58.3, -20.9, -30.9, 0.3)
fillr(24.7, 46.6, -21.7, -25.6, note="light field with the dark word CAUTION")
frame(17.8, 58.0, -39.7, -59.6)
frame(165.0, 230.8, -20.0, -33.5)
fillr(165.0, 202.0, -26.8, -33.5, note="light field for the stamped serial number")
for x0, x1 in ((59.5, 92.3), (93.6, 127.0), (128.8, 162.2)):
    LW(
        [
            [x0, -39.5, x0, -30.3],
            [x0, -30.3, x1, -30.3],
            [x1, -30.3, x1, -39.5],
            [x0, -39.5, x0 + 2.8, -39.5],
            [x1 - 2.8, -39.5, x1, -39.5],
            [x0, -50, x0, -59],
            [x0, -59, x1, -59],
            [x1, -59, x1, -50],
            [x0, -50, x0 + 2.8, -50],
            [x1 - 2.8, -50, x1, -50],
        ],
        0.4,
        "rear",
        RR,
        note="upper and lower bracket round two pairs of RCA sockets",
    )
LW(
    [
        [165, -39.7, 209.4, -39.7],
        [165, -39.7, 165, -70.9],
        [209.4, -39.7, 209.4, -70.9],
        [165, -70.9, 172.8, -70.9],
        [202, -70.9, 209.4, -70.9],
    ],
    0.4,
    "rear",
    RR,
    note="frame round both MASTER OUT sockets, open below between x 172.8 and 202",
)
for cx, what in ((18.9, "warning triangle with a flash"), (52.0, "warning triangle with an exclamation mark")):
    icon(
        what,
        [[[cx - 4, Z(-29.3)], [cx + 4, Z(-29.3)], [cx, Z(-22.6)]]],
        CREAM,
        RR,
        face="rear",
        note="filled light triangle, the sign in its middle is dark",
    )
for t, a, b, z0, z1 in (
    ("WARNING;SHOCK HAZARD-DO NOT OPEN.", 15.5, 55.5, -13.7, -15.3),
    ("AVIS;RISQUE DE CHOC ELELCTRIQUE -NE PAS OUVRIR.", 13.5, 57.5, -16.2, -18),
    ("RISK OF ELECTRIC", 24.7, 46.6, -26, -27.3),
    ("SHOCK. DO NOT OPEN", 24.7, 46.6, -27.8, -29.2),
    ("SUB", 25.5, 31.9, -41.5, -43.7),
    ("MAIN", 44.6, 52.3, -41.5, -43.7),
    ("LINE 1", 72, 80.8, -27, -29.3),
    ("LINE 2", 105.3, 114.3, -27, -29.3),
    ("SESSION IN", 137, 154, -27, -29.3),
    ("PHONO 1", 69.5, 82.5, -60.3, -62.4),
    ("PHONO 2", 103.3, 116.5, -60.3, -62.4),
    ("MASTER OUT", 136, 155.2, -60.3, -62.4),
    ("L", 61.9, 63.5, -43.3, -45.5),
    ("L", 96.4, 98, -43.3, -45.5),
    ("L", 132, 133.6, -43.3, -45.5),
    ("R", 88.1, 89.9, -43.3, -45.5),
    ("R", 122.1, 123.9, -43.3, -45.5),
    ("R", 158.1, 159.9, -43.3, -45.5),
    ("GND 1", 82, 90.7, -65.6, -67.9),
    ("GND 2", 116.2, 125, -65.6, -67.9),
    ("MADE IN JAPAN", 206.5, 227, -26.7, -28.8),
    ("SERIAL NO.", 203.8, 223, -30.3, -32.4),
    ('MASTER OUT(1/4" TRS 0dB)', 166, 206.7, -36.3, -39),
    ("L", 176.5, 178.1, -63, -65),
    ("R", 196.5, 198.3, -63, -65),
    ("TIP=(+)HOT", 180, 194, -65.5, -67.3),
    ("RING=(-)COLD", 178, 195.8, -68.6, -70.3),
    ("SLEEVE=GND", 178.4, 195.2, -71.7, -73.4),
    ("POWER", 224.6, 237.3, -57.6, -60),
    ("AC 12V", 211.3, 221.3, -63.3, -65.3),
):
    TW(t, a, b, z0, z1, "rear", RR, style="bold", **(dict(note="spelt like this on the unit") if "ELELC" in t else {}))
TW("CAUTION", 26.5, 44.8, -22.4, -24.9, "rear", RR, color="#19191a", style="bold")
icon(
    "CE mark",
    [
        [[229.3, Z(-66)], [232.6, Z(-66)], [232.6, Z(-71.5)], [229.3, Z(-71.5)]],
        [[233.5, Z(-66)], [236.8, Z(-66)], [236.8, Z(-71.5)], [233.5, Z(-71.5)]],
    ],
    CREAM,
    RR,
    face="rear",
    line_mm=0.4,
    note="place and size of the two letters C E",
)
for a, b, z0, z1, what in (
    (144, 162.5, -8.2, -25, "maker emblem"),
    (85, 141.5, -8.2, -25, "maker name"),
    (171.5, 225.3, -14.2, -19.3, "model name"),
    (170, 223.5, -11, -13, "maker's slogan"),
    (179, 217, -21.5, -25, "company name of the maker in the serial number box"),
):
    P.brand([a, Z(z1), b, Z(z0)], RR, what, face="rear", color=CREAM)

# ---- 10. cameras -----------------------------------------------------------------------------------------------------------------------
for key, f, name in (
    ("A_ANG", "7AED2D39", "Photo of unit A from above the player"),
    ("A_FRONT", "2B3B8F48", "Photo of unit A, front and top"),
    ("A_REAR", "0554D100", "Photo of unit A, rear and top"),
    ("B_ANG2", "EFBF988D", "Photo of unit B, whole unit"),
    ("B_FRONT", "D257A648", "Photo of unit B, front and top"),
    ("C_REAR", "CBF3FBC8", "Photo of unit C, rear and top"),
):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(key, f"work/cam-{f}.json", name)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "A_TOP",
        "work/flat.json",
        "photo laid flat on the panel face. Only 7 of 28 pieces lie within 0.5 mm here, because caps and knobs stand 11 to 20 above that plane and lean outward in a photo from close by; print, slots and screws in the plane fit within about 0.3 (seen on the overlay), and the six solved cameras are the real test",
    )

# ---- 11. what is missing, how to use it ---------------------------------------------------------------------------------------------------
P.gaps = [
    "Which version: this packet is the ORIGINAL PMC-07 Pro. No manual of it was found (files named so on archive.org hold the manual of the PMC-007). The ISP edition has a manual with a true-to-scale top drawing, but the original has about 55 good photos of every side, so the original was measured, and the ISP drawing used as a second source for the holes both share.",
    "Scale: the width 262 is published for the ISP edition only. It is the scale of all photos here, so it is no independent check.",
    "Inside: no picture of the inside of this mixer was found; only the fader and toggle units on their own (IF-07, IS-05).",
    "Year 1998 comes from the task list. No source with a date for the original was found. Weight of the original: not found (ISP edition 3.5 kg; the shop page of the ProD gives 5.2 kg as shipping weight).",
    "Meter: no photo of the original with power on was found, so the lit colours of the 14 bars and of the POWER light are not known; the bars are given as they look when off (dark grey).",
    "Not all pieces on the photographed units are from the factory: unit A has new PHONES, MASTER OUT and AC 12V jacks (its shop page says so; its MASTER OUT jacks have gold mouths, all others on the rear of units A, B and C are nickel, so nickel is given here), the page of unit C says that a reproduction of the bright plate is fitted. The bright plate was therefore measured on unit A (its own plate) and on unit B (worn print, so not new); C served for the rear only. The AC inlet behind its opening is probably a replacement on every unit.",
    "Plate colour: champagne gold; the photos differ with the light. The hex value is an average, +-20 per channel.",
    "Front wall and rear wall: their distance from the panel edges is +-0.7 mm; everything on them moves with it. The toggles on the front stand out 9.8 +-0.8.",
    "Quick Blender check: it puts the print of front and rear wall on the outer edge of the panel (y 0 and 348), not on the walls that lie 10.4 and 4.4 further in, and it draws the top panel without its four oval holes and front relief. In photos from above the wall print of that check therefore looks shifted; the places in this packet were proven by drawing them on the photos through the solved cameras.",
    "Hidden and estimated: thickness of the walls (1.2), what lies under the slots (the two slot strips are only a dark floor for them, their outer size is free), depth inside the sockets, thickness of the meter window, screw threads, travel of the power button.",
    "Counts that are not exact: flutes of the knobs 44 +-4, knurls of the ground posts 36, grip ridges of the EQ caps not counted.",
    "Listings on reverb.com and ebay.com, manualslib and zzounds refuse the tool; their links are kept unopened. Reverb listing 52109434 has a crossfader that is not original: nothing was taken from it.",
    "The crossfader, input fader and toggle units carry the names CF-05, IF-07 and IS-05 in the ISP manual and in the shop; that the original left the factory with exactly these was not confirmed.",
]
P.brief = dict(
    summary="Two-channel scratch mixer: black textured upper half with cream print, bright brushed champagne plate on the lower half, champagne-silver knobs and caps, black toggles, black glossy meter window in the middle, three curve knobs and three toggles on the front wall.",
    start_from="Case first: U-shaped shell, front and rear wall set back 4.4 and 10.4 under a 262 x 348 panel, then the bright plate 1.1 on top. Heights of all controls count from the black panel, also those that stand on the bright plate.",
    new_shapes=[
        "Sloped cap with hollow wide faces.",
        "Tall rotary knob with fluted stem, smooth ring, cone and wide foot; the pointer is a dark notch in the edge.",
        "Oval EQ cap.",
        "Input toggle: plain rod in a round hole with a black frame under it.",
    ],
)
P.play = [
    "PGM REV swaps program 1 and 2 as a whole; the three REV toggles on the front turn round the direction of input fader 1, crossfader and input fader 2.",
    "The three CURVE knobs set the curve of input fader 1, crossfader and input fader 2.",
    "INPUT toggles: PHONO or LINE for each program.",
    "MONITOR SELECT: MASTER or CUE in the headphones; C.F. MONITOR fades between program 1 and 2 there.",
    "SESSION MIX sets the level of SESSION IN.",
    "The INPUT LEVEL meter should reach 0 dB with the input fader at 7 or 8 (manual of the ISP edition).",
]
P.extra = dict(
    editions=[
        dict(
            name="PMC-07ProISP (declaration of 19 December 2001)",
            differs="blue upper panel, chrome-silver plate that starts at y 131; EFFECT section in the place of MIC, EFFECT SEND knobs, MASTER TRIM, a longer master fader, two four-way joysticks (Q-stick) with ON/OFF toggles, METER switch, reverse lights; all outputs on 6.35 mm sockets, four RCA pairs for phono; two headphone sockets; a guard in front of the curve knobs; other logos",
            same="262 x 348 panel, screw places, crossfader and input fader places, knobs and caps",
            src="I5, I6, I7, I8, I15, I17, ISP_TOP, ISP_ANG",
        ),
        dict(
            name="PMC-07ProD (Samurai, digital fader control)",
            differs="silver-white upper panel with the maker's print along its rear edge, dark wine-red lower plate; in the place of the maker's print at the left a CURVE PATTERN knob with five steps and a C.F. FINE knob; no curve knob for the crossfader on the front, only its toggle; other line graphics and logo",
            same="rear wall with the same places, caps and knobs as far as 500 px pictures show",
            src="D_TOP, D_FRONT, D_REAR, D_ALL, KORN",
        ),
        dict(
            name="Black 25th anniversary version",
            differs="the original with a black lower plate and light print",
            same="everything else",
            src="BLK_TOP, BLK_ANG, BLK_EDGE, SHOPBLK",
        ),
    ],
    units=dict(
        A="own plate, very clean; new PHONES, MASTER OUT and AC jacks",
        B="own plate, crossfader print worn; several photo sets of the shop, perhaps more than one unit",
        C="reproduction plate; used for the rear",
    ),
)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
