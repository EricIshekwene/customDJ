"""TP-7 field recorder (Teenage Engineering, 2023) packet.
     /home/user/envs/measure/bin/python tools/packet.py            (from the packet folder)
FRONT (y = 90) = the edge with the rec, play and stop keys and the 6.35 mm main out. REAR (y = 0) = the edge with USB-C, three 3.5 mm sockets and the volume lever.
LEFT = rocker. RIGHT = memo key. So width = 62.5 (68 over rocker and keys) and depth = 90 (96 over the volume lever).
Numbers: T L R V N B = read on the maker's straight pictures: top, left, right, front, rear, underside. A = read on angled shop photos with solved cameras.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "teenage-engineering-tp-7"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------
pic = lambda key, name, title, tol=None: P.source(key, "photo/" + name, title=title, tag="photo", tol=tol)
pic("TOP", "teenage_66f277fdbc8939145aaad5fe_4096.webp", "Maker picture, silver unit from straight above, 28.74 px per mm", 0.05)
pic(
    "BOTTOM",
    "teenage_66f277fdbc8939145aaad5f9_2048.webp",
    "Maker picture, silver unit from straight below, 14.48 px per mm",
    0.07,
)
pic("LEFT", "teenage_66f277efbc8939145aaad5ea_4096.webp", "Maker picture, left side straight on, 28.94 px per mm", 0.05)
pic("RIGHT", "teenage_66f277fcbc8939145aaad5f4_4096.webp", "Maker picture, right side straight on, 28.94 px per mm", 0.05)
pic(
    "FRONT",
    "teenage_6458bdde70178aa19814fa76_4096.webp",
    "Maker picture, front edge straight on (keys, main out with adapter), 26.16 px per mm",
    0.05,
)
pic(
    "REAR",
    "teenage_6458bdde70178aa19814fa71_4096.webp",
    "Maker picture, rear edge straight on (USB-C, sockets, volume lever), 26.16 px per mm",
    0.05,
)
pic("BTOP", "teenage_684689e25740f25d964ac614_4096.webp", "Maker picture, black edition from straight above", 0.05)
pic("BBOTTOM", "teenage_684689e2ac16a65d95b7577d_4096.webp", "Maker picture, black edition from below, 28.74 px per mm", 0.05)
pic("BLEFT", "teenage_6847f26a44b8c61146f18ca4_4096.webp", "Maker picture, black edition, left side", 0.05)
pic("BRIGHT", "teenage_684924c1b0123b1db59ce179_4096.webp", "Maker picture, black edition, right side", 0.05)
pic(
    "BANGLE",
    "teenage_6846e19e2ab3f728bee01108_5120.webp",
    "Maker picture, black edition from the front right: lit record lamp and meters",
)
pic(
    "BCLOSE",
    "teenage_6847eb4cba47600f133d4741_5120.webp",
    "Maker picture, black edition close-up: rocker, reel print, record lamp lit red",
)
pic("HAND", "teenage_645bd52238efc47f2e737d02_4096.webp", "Maker photo, unit held in a hand: real light on reel and disc")
pic("S_RL", "thomann_19041063.jpg", "Shop studio photo from the rear left: rocker, hinge pin, rear edge, volume lever", 0.15)
pic("S_REAR", "thomann_19041064.jpg", "Shop studio photo, rear edge straight on")
pic("S_FRONT", "thomann_19041065.jpg", "Shop studio photo, front edge without the adapter")
pic("S_FR", "thomann_19041066.jpg", "Shop studio photo from the front right: side keys, empty main out", 0.15)
pic("S_LEFT", "thomann_19041067.jpg", "Shop studio photo, left side straight on")
pic("S_RIGHT", "thomann_19041072.jpg", "Shop studio photo, right side straight on")
pic("S_BOTTOM", "thomann_19041143.jpg", "Shop studio photo, underside")
pic("S_TOP", "thomann_19041095.jpg", "Shop studio photo from above")
pic("S_A", "thomann_19041123.jpg", "Shop studio photo from the front right, screen on", 0.15)
pic(
    "S_B", "thomann_19041124.jpg", "Shop studio photo from the front left: wall behind the rocker, two screws, speaker slit", 0.15
)
pic("S_C", "thomann_19041096.jpg", "Shop studio photo from the front with the adapter in", 0.15)
pic("S_SET", "thomann_19041093.jpg", "Shop studio photo: unit, usb cable, pulled-out adapter")
pic("S_BOX", "thomann_19041094.jpg", "Shop studio photo: open box")
pic("MR_RIGHT", "futurecdn_TXGy2i9iS8wmvBfKaEGiNY.jpg", "Review photo, close-up of memo key and user buttons")
pic("MR_ADAPT", "futurecdn_VMrvqcMYsP4niTncrh49Kb.jpg", "Review photo, front keys and the adapter pulled out")
pic("MR_REAR", "futurecdn_rhFZHBBZqSWqYHzyYyCkKY.jpg", "Review photo, rear edge straight on")
pic("GN_TOP", "gearnews_Angecheckt_Teenage_Engineering_TP-7_03.jpg", "Review photo from above, 2023")
pic("GN_REAR", "gearnews_Angecheckt_Teenage_Engineering_TP-7_06.jpg", "Review photo, rear edge, volume lever turned")
pic("GN_LEFT", "gearnews_Angecheckt_Teenage_Engineering_TP-7_07.jpg", "Review photo, left side")
pic("GN_FRONT", "gearnews_Angecheckt_Teenage_Engineering_TP-7_08.jpg", "Review photo, front edge without the adapter")
pic("GN_RIGHT", "gearnews_Angecheckt_Teenage_Engineering_TP-7_05.jpg", "Review photo, right side")
pic("GN_KEYS", "gearnews_angecheckt-teenage-engineering-tp-7-11.jpg", "Review photo, close-up of the three keys, meters, adapter")
pic("GN_BOTTOM", "gearnews_angecheckt-teenage-engineering-tp-7-14.jpg", "Review photo, underside")
pic("C77", "core77_1402723_81_123387_AH2pT7nsO.jpg", "Maker picture, close-up of the rear left corner")
P.source(
    "GUIDE_L",
    "drawing/teenage_66eb256ab275fe6ebee9bc15_opt.svg",
    title="Online guide, line drawing of the left side: names rocker, internal speaker, mode",
    tag="drw",
    tol=0.4,
)
P.source(
    "GUIDE_R",
    "drawing/teenage_66eb2568b275fe6ebee9bc0e_opt.svg",
    title="Online guide, line drawing of the right side: names memo button and user buttons",
    tag="drw",
    tol=0.4,
)
P.source(
    "GUIDE_REAR",
    "drawing/teenage_66eb2564b275fe6ebee9bbf9_opt.svg",
    title="Online guide, line drawing of the 'top side' (our rear edge): sockets, volume, usb, microphone",
    tag="drw",
    tol=0.4,
)
P.source(
    "GUIDE_FRONT",
    "drawing/teenage_66eb2564b275fe6ebee9bbf4_opt.svg",
    title="Online guide, line drawing of the 'bottom side' (our front edge): keys and main out",
    tag="drw",
    tol=0.4,
)
P.source(
    "PAGE",
    url="https://teenage.engineering/products/tp-7",
    title="Maker's product page: size, weight, display, sockets, black edition",
    kind="page",
)
P.source(
    "STORE",
    url="https://teenage.engineering/store/tp-7",
    title="Maker's shop page: size, weight, what is in the box",
    kind="page",
)
P.source(
    "GUIDE",
    url="https://teenage.engineering/guides/tp-7",
    title="Maker's online guide: name and use of every control",
    kind="page",
)

_r = lambda key, t: (lambda v, how=None, tol=t: photo(v, key, how, tol))
T, L, R, V, N, B = _r("TOP", 0.05), _r("LEFT", 0.05), _r("RIGHT", 0.05), _r("FRONT", 0.06), _r("REAR", 0.06), _r("BOTTOM", 0.07)
A = lambda v, how, key="S_B", tol=0.2: photo(v, key, how + "; laid flat with a solved camera", tol)

ALU, IVORY, ORANGE, INK, BLACK = "#c4c4c6", "#dcd7d2", "#f45c0c", "#2c3032", "#0b0b0c"
ALU_M = "aluminium (maker: 'durable aluminum'), milled, fine blasted and natural anodised"

# ---- 2. body ---------------------------------------------------------------------------------------------------------
W = photo(62.5, "TOP", "body without rocker and side keys, 1796 px at 28.74 px/mm, same in six views", 0.05)
D = photo(
    90.0,
    "TOP",
    "body without volume lever; scale of the pictures: 90 + lever 5.99 = the maker's 96 and 62.5 + rocker + keys = 68.46",
    0.05,
)
H = photo(15.39, "LEFT", "top face above the underside of the leather", 0.06)
FOOT = photo(0.40, "LEFT", "the leather stands 0.40 out of the metal", 0.05)
Wf, Df, Hf, Z0 = float(W), float(D), float(H), float(FOOT)
ZB = round(Hf - Z0, 3)  # 14.99 metal only
RC = T(2.75, "corner radius of the outline from above", 0.05)
P.identity = dict(
    brand="Teenage Engineering",
    model="TP-7",
    maker="Teenage Engineering AB, Sweden (made in Malaysia, print on the underside)",
    category="standalone pocket recorder (other)",
    decks=0,
    mixer_channels=0,
    year_released=tp(2023, "GN_TOP", "first reviews and pictures of 2023"),
    status="current",
    colours=["silver with orange back (2023)", "black edition (2025)"],
    type_no="TE025AS001 (print on the underside)",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=RC,
    published=dict(
        width_mm=pub(68, "PAGE", "over rocker and side keys"),
        depth_mm=pub(96, "PAGE", "over the volume lever, without the adapter"),
        height_mm=pub(16, "PAGE", "over the + and - keys"),
        weight_kg=pub(0.17, "PAGE"),
    ),
    measured=dict(
        width_over_all_mm=T(68.46, "rocker 5.23 out at the left, user buttons and memo key 0.74 out at the right"),
        depth_over_lever_mm=T(95.99),
        depth_with_lever_and_adapter_mm=T(108.55, "lever to the outer end of the adapter"),
        height_to_plus_minus_tops_mm=L(15.84),
        top_edge_chamfer_mm=T(0.22),
        bottom_edge_chamfer_mm=L(0.23),
    ),
    feet=dict(
        count=1,
        dia_mm=None,
        note="no feet: the unit lies on its synthetic leather pad, 54.5 x 87.5 mm, 0.40 mm proud of the metal",
    ),
    engine=dict(body_color=ALU, face_color=ALU, top_color="#c6c6c8", legend_color=INK, top_roughness=0.38, top_metalness=1.0),
)
P.materials = [
    dict(
        part="body, keys, rocker, reel",
        material="aluminium",
        finish="milled, fine blasted, natural anodised silver, satin with an even fine grain",
        color=ALU,
        src="GUIDE",
    ),
    dict(
        part="rear edge", material="ivory plastic moulded into the metal", finish="matt, very fine grain", color=IVORY, src="REAR"
    ),
    dict(
        part="back",
        material="pu synthetic leather",
        finish="matt, fine wrinkled leather grain, orange (black on the black edition)",
        color="#ec4a14",
        src="GUIDE",
    ),
    dict(part="disc in the middle of the reel", material="polished metal", finish="mirror", color="#d4d2d2", src="S_A"),
]
P.specs = dict(
    power="internal battery, usb-c",
    battery_h=pub(7, "PAGE"),
    weight_kg=pub(0.17, "PAGE"),
    display="64 x 32 pixel monochrome (maker)",
    memory_gb=pub(128, "PAGE"),
    wireless="Bluetooth LE",
    reel="motorised: it turns while playing and recording, and is turned by hand to wind",
)
P.io = [
    dict(panel="rear", what="3.5 mm TRRS socket, input and output", count=3),
    dict(panel="rear", what="USB-C", count=1),
    dict(panel="front", what="6.35 mm TRS main output, takes the 6.35 to 3.5 mm adapter", count=1),
]
P.check("width over rocker and side keys", 68.46, 68, "PAGE", 1.0)
P.check("depth over the volume lever", 95.99, 96, "PAGE", 1.0)
P.check("height over the + and - keys", 15.84, 16, "PAGE", 1.2)

# ---- helpers ---------------------------------------------------------------------------------------------------------
rad = math.radians


def arc(cx, cy, r, a0, a1, n=8):
    return [
        [round(cx + r * math.cos(rad(a0 + (a1 - a0) * i / n)), 3), round(cy + r * math.sin(rad(a0 + (a1 - a0) * i / n)), 3)]
        for i in range(n + 1)
    ]


def rr(w, d, r, cx=0.0, cy=0.0, n=8):
    "rounded rectangle, clockwise seen from above (y toward the player)"
    r = min(r, w / 2 - 1e-3, d / 2 - 1e-3)
    x, y = w / 2 - r, d / 2 - r
    return (
        arc(cx + x, cy - y, r, -90, 0, n)
        + arc(cx + x, cy + y, r, 0, 90, n)
        + arc(cx - x, cy + y, r, 90, 180, n)
        + arc(cx - x, cy - y, r, 180, 270, n)
    )


def hull2(x0, y0, x1, y1, r, n=16):
    "stadium round two points"
    a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return arc(x1, y1, r, a - 90, a + 90, n) + arc(x0, y0, r, a + 90, a + 270, n)


mid = lambda a, b: round((a + b) / 2, 3)
off = lambda x, y, z=0.0: [round(x - Wf / 2, 3), round(y - Df / 2, 3), round(z, 3)]  # place on the plan -> axes of a body piece
at_front = lambda x, z, deep: dict(at=[round(x - Wf / 2, 3), round(Df / 2 - deep, 3), round(z - Z0, 3)], axis=[0, 1, 0], cut=True)
at_left = lambda y, z, deep: dict(
    at=[round(-Wf / 2 + deep, 3), round(y - Df / 2, 3), round(z - Z0, 3)], axis=[-1, 0, 0], cut=True
)
at_right = lambda y, z, deep: dict(at=[round(Wf / 2 - deep, 3), round(y - Df / 2, 3), round(z - Z0, 3)], axis=[1, 0, 0], cut=True)
at_top = lambda x, y, deep: dict(at=off(x, y, ZB - deep), cut=True)
TR = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "print-outlines.json")))

# ---- places used more than once --------------------------------------------------------------------------------------
REEL = (31.25, 36.277)
DX0, DX1, DY0, DY1 = 46.14, 60.13, 2.39, 10.10
MIC, LED, LAMP = (21.24, 5.56), (31.235, 5.557), (7.59, 61.93)
PLUS, MINUS = (57.40, 57.55), (51.81, 63.145)
VU_X, VU_Y = (52.85, 56.58), (68.04, 86.31)
STEP, KY0 = 67.55, 68.05
KEYS = ((0.0, 15.10), (15.63, 30.72), (31.29, 46.38))
WELL_X, FLOOR = 46.92, 9.06
KZ0 = 12.35
STEMS = ((3.04, 12.07), (18.65, 27.69), (34.30, 43.35))
JACKS, JZ = (21.2, 31.2, 41.2), 7.99
USB_X, USB_Z = 53.15, 7.895
VOL = (8.467, 7.927)
MAIN = (54.69, 7.91)
PIV_Y, PIV_X = 36.24, -2.70
STAD_Y, STAD_Z, STAD_L, STAD_R = 36.15, 9.67, 18.6, 3.91
SCR = 6.45
MODE = (70.22, 83.86, 2.92, 6.55)
SLIT = (51.6, 60.78, 7.30, 0.92)
KPIN = (64.5, 10.41)
MEMO = (12.62, 24.60, 4.17, 11.63)
USER, UZ = (30.65, 41.91), 7.90
STRIP_SCREWS = (12.46, 77.50)
WALL = 1.9  # how deep the ivory walls of the sockets reach before the dark socket starts

# the ivory insert seen from the side: straight to y 2.45, then corners that are squarer than a circle
INS = (1.60, 14.22, 7.56)
_c = [[(4.3 * math.cos(rad(a)) ** (2 / 2.6)), (5.1 * math.sin(rad(a)) ** (2 / 2.6))] for a in range(0, 91, 9)]
ins_side = (
    [[-46.5, INS[0] - Z0], [-46.5, INS[1] - Z0]]
    + [[round(INS[2] - 5.1 + v - 45, 3), round(INS[1] - Z0 - 4.3 + u, 3)] for u, v in _c]
    + [[round(INS[2] - 5.1 + v - 45, 3), round(INS[0] - Z0 + 4.3 - u, 3)] for u, v in reversed(_c)]
)

# ---- 3. pieces: body -------------------------------------------------------------------------------------------------
well = [[STEP - 45, 17.0], [STEP - 45, ZB - 0.24], [STEP - 45, FLOOR - Z0 + 2.9]]
well = (
    [[67.31 - 45, 17.0], [67.31 - 45, ZB], [STEP - 45, ZB - 0.24]]
    + arc(STEP - 45 + 2.9, FLOOR - Z0 + 2.9, 2.9, 180, 90)[:0]
    + [
        [round(STEP - 45 + 2.9 - 2.9 * math.cos(rad(a)), 3), round(FLOOR - Z0 + 2.9 - 2.9 * math.sin(rad(a)), 3)]
        for a in range(0, 91, 10)
    ]
    + [[44.84, FLOOR - Z0], [45.6, FLOOR - Z0 - 0.76], [48, FLOOR - Z0 - 0.76], [48, 17.0]]
)
P.part(
    "body",
    "Body, milled from one block",
    "chassis",
    dict(w=W, d=D, h=L(ZB, "metal only: 0.40 to 15.39 above the desk")),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=RC,
        top_edge_chamfer=T(0.22),
        bottom_edge_chamfer=L(0.23),
        reel_opening_dia=T(57.54, "57.98 at the upper edge of its 0.22 chamfer"),
        reel_opening_chamfer=T(0.22),
        display_opening_w=T(DX1 - DX0),
        display_opening_d=T(DY1 - DY0),
        display_opening_r=T(1.6, "outer edge", 0.2),
        mic_hole_dia=T(0.86, "upper edge about 1.0"),
        led_hole_dia=T(0.88),
        lamp_hole_dia=T(4.95),
        key_step_y=T(STEP, "flat top ends at 67.31, then a 0.24 chamfer"),
        key_floor_z=L(FLOOR, "above the desk"),
        key_floor_edge_chamfer=L(0.16),
        key_well_w=T(WELL_X),
        key_well_corner_r=L(2.9, "seen from the left, where step and floor meet"),
        key_well_inner_corner_r=T(0.6, tol=0.15),
        plus_minus_recess_r=T(3.0, "round both keys, one stadium outline: outer edge 3.09, inner 2.90"),
        plus_minus_recess_depth=est(0.1, "a faint step in every picture", 0.05),
        user_recess_len=R(19.06),
        user_recess_h=R(7.82),
        user_recess_depth=est(0.1, "a faint step in every picture", 0.05),
        slit_len=A(9.18, "speaker slit, y 51.6 to 60.78"),
        slit_h=L(0.92, "its front end shows below the rocker"),
        slit_depth=est(3.0, "black, not visible", 1.5),
        back_opening_w=B(60.38),
        back_opening_d=B(87.8),
        back_opening_r=B(1.6, tol=0.1),
        back_rim=B(1.07),
    ),
    profile=dict(
        kind="solids",
        base="underside of the metal, 0.40 above the desk",
        c="photo",
        src="TOP+LEFT+RIGHT+FRONT+BOTTOM",
        tol=0.07,
        solids=[
            dict(inset=[[0.23, 0], [0, 0.23], [0, ZB - 0.22], [0.22, ZB]], w=Wf, d=Df, r=2.75),
            dict(side=well, w=WELL_X + 2, at=[round((WELL_X - 2) / 2 - Wf / 2, 3), 0, 0], cut=True),
            dict(box=[43.9, 9.6, 5.4], r=0.3, at=off(24.96, 65.8, FLOOR - Z0), cut=True),
            dict(side=ins_side, w=70, cut=True),
            dict(
                rz=[[0, -2.2], [28.77, -2.2], [28.77, -0.22], [28.99, 0.0], [29.2, 0.21], [29.2, 1], [0, 1], [0, -2.2]],
                at=off(*REEL, ZB),
                cut=True,
            ),
            dict(
                inset=[[0.30, -1.3], [0.30, -0.28], [0.0, 0.0], [0.0, 0.6]],
                w=round(DX1 - DX0, 3),
                d=round(DY1 - DY0, 3),
                r=1.6,
                at=off(mid(DX0, DX1), mid(DY0, DY1), ZB),
                cut=True,
            ),
            dict(
                rz=[[0, -2.5], [0.40, -2.5], [0.40, -0.08], [0.5, 0.02], [0.5, 1], [0, 1], [0, -2.5]], at=off(*MIC, ZB), cut=True
            ),
            dict(cyl=[0.88, 3], **at_top(*LED, 1.6)),
            dict(cyl=[4.95, 3], **at_top(*LAMP, 1.6)),
            dict(
                xy=hull2(*[round(v, 3) for v in (PLUS[0] - 54.605, PLUS[1] - 60.348, MINUS[0] - 54.605, MINUS[1] - 60.348)], 3.0),
                h=2,
                at=off(54.605, 60.348, ZB - 0.1),
                cut=True,
            ),
            dict(cyl=[5.0, 3], **at_top(*PLUS, 1.6)),
            dict(cyl=[5.0, 3], **at_top(*MINUS, 1.6)),
            *[dict(box=[0.68, round(VU_Y[1] - VU_Y[0] + 0.02, 3), 3], r=0.339, **at_top(x, mid(*VU_Y), 1.6)) for x in VU_X],
            dict(cyl=[9.46, 8], **at_front(*MAIN, 3.0)),
            dict(cyl=[9.3, 36], **at_front(*MAIN, 32.2)),
            *[
                dict(cyl=[6.1, 14], at=[round(x - Wf / 2, 3), -Df / 2 + 13.0, round(JZ - Z0, 3)], axis=[0, -1, 0], cut=True)
                for x in JACKS
            ],
            dict(box=[STAD_L + 0.1, round(2 * STAD_R + 0.1, 3), 6], r=STAD_R + 0.045, **at_left(STAD_Y, STAD_Z, 1.4)),
            dict(box=[9.18, 0.92, 6], r=0.459, **at_left(mid(SLIT[0], SLIT[1]), SLIT[2], 3.0)),
            dict(cyl=[2.75, 6], **at_left(*KPIN, 1.2)),
            dict(box=[13.72, 3.71, 6], r=1.854, **at_left(mid(MODE[0], MODE[1]), mid(MODE[2], MODE[3]), 1.6)),
            dict(box=[12.17, 7.68, 6], r=1.45, **at_right(mid(MEMO[0], MEMO[1]), mid(MEMO[2], MEMO[3]), 1.6)),
            dict(box=[18.84, 7.6, 6], r=3.799, **at_right(mid(26.75, 45.81), UZ, 0.1)),
            *[dict(cyl=[4.97, 6], **at_right(y, UZ, 1.6)) for y in USER],
            dict(xy=rr(60.38, 87.8, 1.6), h=3.1, at=[0.01, 0, -2.0], cut=True),
        ],
    ),
    material=ALU_M,
    colour=ALU,
    finish="satin, very fine blasted grain; crisp 0.22 mm chamfer on the upper edge that catches a bright line",
    detail=[
        "Upper face, side walls and rim are one piece of metal: no seam on any picture.",
        "Rear edge and both rear corners are ivory plastic, flush with the metal (rear_insert), with a thin dark seam.",
        "Front left quarter is cut away as an open well under the three keys: open to the front and to the left, with a black opening in its rear wall behind the key arms.",
        "Left wall, behind the rocker: hinge bracket with two screws, the speaker slit and the turned end of a pin.",
        "Right wall: engraved approval marks in thin outline letters.",
    ],
    refs=[
        ("TOP", "outline, corner radius and every opening"),
        ("LEFT", "height, chamfers, key well, mode opening"),
        ("RIGHT", "openings and marks"),
        ("FRONT", "key well from the front"),
        ("S_B", "wall behind the rocker"),
        ("S_RL", "real light from the rear left"),
    ],
    build=[
        "Rounded box 62.5 x 90 x 14.99, r 2.75.",
        "Chamfer the upper edge 0.22 and the lower edge 0.23.",
        "Cut the key well: x 0 to 46.92, y 67.55 to the front, from 9.06 above the desk upward.",
        "Bore the reel opening 57.54 with a 0.22 chamfer.",
        "Cut the display, lamp, meter, key, socket and side openings.",
        "Open it from below: 60.38 x 87.8, r 1.6.",
    ],
    unknown=[
        "inside of the milled block and wall thickness: no picture of an opened unit was found",
        "depth of the reel opening (2.2 is an estimate)",
    ],
)
P.part(
    "key_well_back",
    "Black opening behind the keys",
    "panel",
    dict(w=est(43.6, "fills the opening", 1), d=est(0.4, "only seen as black", 0.3), hgt=est(5.2, "fills the opening", 0.6)),
    look=dict(type="panel"),
    profile=dict(kind="solids", base="its lower edge", c="est", src="FRONT", tol=0.6, solids=[dict(box=[43.6, 0.4, 5.2], r=0.1)]),
    material="black: inside of the unit, not visible",
    colour="#0b0b0c",
    finish="matt black",
    refs=[
        ("FRONT", "black between the key arms"),
        ("S_FRONT", "real photo"),
        ("GN_FRONT", "real photo"),
        ("LEFT", "black corner behind the key"),
    ],
    build=["Black plate at the rear of the opening."],
    unknown=["everything: only seen as black"],
)
P.part(
    "rear_insert",
    "Rear edge insert with both rear corners",
    "panel",
    dict(
        w=N(62.5),
        d=L(INS[2], "how far it runs along both side walls"),
        h=N(round(INS[1] - INS[0], 2), "seams at 1.60 and 14.22 above the desk"),
    ),
    look=dict(type="panel"),
    dims=dict(
        corner_r_plan=RC,
        end_corner_along=L(5.1, "the round corner of its end takes 5.1 along the wall", 0.2),
        end_corner_up=L(4.3, "and 4.3 in height; squarer than a circle", 0.2),
        jack_hole_dia=N(3.72),
        jack_mouth_dia=N(4.1),
        usb_mouth_w=N(8.69, tol=0.1),
        usb_mouth_h=N(2.95, tol=0.1),
        lever_opening_dia=N(10.06),
        thickness=A(WALL, "the ivory wall of the empty holes is about this deep", "S_RL", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="its lower seam, 1.60 above the desk; middle of the body in plan",
        c="photo",
        src="REAR+LEFT",
        tol=0.07,
        solids=[
            dict(
                xy=rr(Wf, Df, 2.75),
                holes=[rr(Wf - 2 * WALL, Df - 2 * WALL, 0.9)],
                h=20,
                at=[0, 0, -3],
                within=dict(side=[[y, round(z - (INS[0] - Z0), 3)] for y, z in ins_side], w=70),
            ),
        ]
        + [
            dict(
                rz=[[0, 0], [1.86, 0], [1.86, 2.3], [2.05, 2.51], [2.05, 4], [0, 4]],
                at=[round(x - Wf / 2, 3), -42.49, round(JZ - INS[0], 3)],
                axis=[0, -1, 0],
                cut=True,
            )
            for x in JACKS
        ]
        + [
            dict(
                box=[8.31, 2.57, 6],
                r=1.28,
                at=[round(USB_X - Wf / 2, 3), -42.0, round(USB_Z - INS[0], 3)],
                axis=[0, -1, 0],
                cut=True,
            ),
            dict(
                inset=[[0.19, 0], [0.19, 0.4], [0, 0.6], [0, 3]],
                w=8.69,
                d=2.95,
                r=1.47,
                at=[round(USB_X - Wf / 2, 3), -44.4, round(USB_Z - INS[0], 3)],
                axis=[0, -1, 0],
                cut=True,
            ),
            dict(
                box=[21.24, 1.01, 6],
                r=0.5,
                at=[round(34.76 - Wf / 2, 3), -42.0, round(11.98 - INS[0], 3)],
                axis=[0, -1, 0],
                cut=True,
            ),
            dict(cyl=[10.06, 6], at=[round(VOL[0] - Wf / 2, 3), -42.0, round(VOL[1] - INS[0], 3)], axis=[0, -1, 0], cut=True),
        ],
    ),
    material="ivory plastic (polycarbonate or ABS, est), moulded into the metal body",
    colour=IVORY,
    finish="matt, very fine grain",
    detail=[
        "Flush with the metal all round; the ends on the left and right wall are half ovals.",
        "Holes for three 3.5 mm sockets, one USB-C socket and the disc of the volume lever.",
        "A metal bar shows through it above the three sockets (rear_bar).",
        "Black figures 3 2 1 below the sockets as seen from behind, USB in a black box with round corners.",
    ],
    printed="1 2 3, USB",
    refs=[
        ("REAR", "whole edge straight on"),
        ("LEFT", "its end on the side wall"),
        ("MR_REAR", "real photo"),
        ("GN_REAR", "real photo"),
        ("S_RL", "real photo, corner and depth of the holes"),
        ("GUIDE_REAR", "names"),
    ],
    build=[
        "Take the outer skin of the body between z 1.60 and 14.22 from the rear edge to y 7.56, round its ends.",
        "Cut three socket holes, the USB slot, the bar slot and the round hole for the volume lever.",
    ],
    unknown=["how it is keyed into the metal"],
)
P.part(
    "rear_bar",
    "Metal bar in the rear edge",
    "strip",
    dict(w=N(21.2), d=est(WALL, "as thick as the insert", 0.4), hgt=N(0.97)),
    look=dict(type="strip"),
    dims=dict(end_r=N(0.48)),
    profile=dict(
        kind="solids",
        base="its own middle, on the wall",
        c="photo",
        src="REAR",
        tol=0.05,
        solids=[dict(box=[21.2, 0.97, WALL], r=0.484, at=[0, 0, -WALL])],
    ),
    material=ALU_M,
    colour="#a9a9ab",
    finish="satin metal like the body, thin dark seam round it",
    detail=["Both ends fully round, flush with the ivory insert. Shorter than the bar of the TX-6 (24.13)."],
    refs=[("REAR", "place and size"), ("MR_REAR", "real photo"), ("GN_REAR", "real photo"), ("S_RL", "real photo")],
    build=["Bar 21.2 x 0.97 with round ends, flush."],
    unknown=["what it is for (the maker does not say)"],
)
P.part(
    "main_ring",
    "Ring round the 6.35 mm main output",
    "ring",
    dict(
        dia=A(9.46, "four views: 9.45 to 9.47", "S_FR", 0.1),
        h=A(2.0, "ivory wall of the bore, then the black socket", "S_FR", 0.4),
    ),
    look=dict(type="ring"),
    dims=dict(bore_dia=A(6.42, "four views", "S_FR", 0.1)),
    profile=dict(
        kind="solids",
        base="the wall",
        c="photo",
        src="S_FR",
        tol=0.12,
        solids=[dict(rz=[[3.21, -2.0], [4.73, -2.0], [4.73, 0], [3.31, 0], [3.21, -0.1], [3.21, -2.0]])],
    ),
    material="ivory plastic, moulded into the metal",
    colour="#e9e4da",
    finish="matt",
    detail=["Flush with the front edge."],
    refs=[("S_FR", "empty socket"), ("S_A", "empty socket"), ("S_B", "empty socket"), ("GN_FRONT", "real photo")],
    build=["Flat ring, 9.46 outside, 6.42 inside, flush with the front edge."],
)

# ---- sockets ---------------------------------------------------------------------------------------------------------
P.part(
    "jack_35",
    "3.5 mm TRRS socket",
    "socket",
    dict(dia=N(3.72, "hole in the insert"), protrude=est(0.0, "sits behind the wall, nothing stands out", 0.1)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(
        bore_dia=tp(3.58, "std:jack_3_5_plain_samesky_sj1_353", "usual bore of such a socket"),
        depth_seen=est(12, "a 3.5 mm plug is 14 mm long", 2),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="REAR",
        tol=0.1,
        solids=[
            dict(rz=[[1.79, -12], [3.0, -12], [3.0, -WALL], [1.79, -WALL], [1.79, -12]], colour=BLACK),
            dict(cyl=[6.0, 0.4], at=[0, 0, -12.4], colour="#050506"),
        ],
    ),
    material="black plastic socket behind the ivory hole",
    colour=BLACK,
    finish="matt black bore",
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[
        ("REAR", "three sockets straight on"),
        ("GN_REAR", "real photo"),
        ("MR_REAR", "real photo"),
        ("S_RL", "ivory wall, black below it"),
    ],
    build=["Black tube, bore 3.58, behind the ivory insert."],
    unknown=["maker and type of the socket"],
)
P.part(
    "jack_635",
    "6.35 mm main output socket",
    "socket",
    dict(dia=A(6.42, "bore in the ring", "S_FR", 0.1), protrude=est(0.0, "sits behind the wall", 0.1)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        bore_dia=tp(6.35, "std:jack_6_35_enclosed_switchcraft_hidjax", "nominal size of the plug"),
        depth_seen=est(31.6, "a 6.35 mm plug is 31 mm long", 4),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="S_FR",
        tol=0.3,
        solids=[
            dict(rz=[[3.25, -31.6], [4.6, -31.6], [4.6, -2.05], [3.25, -2.05], [3.25, -31.6]], colour=BLACK),
            dict(cyl=[9.0, 0.4], at=[0, 0, -32.0], colour="#050506"),
        ],
    ),
    material="black plastic socket",
    colour=BLACK,
    finish="matt black bore",
    standard="jack_6_35_enclosed_switchcraft_hidjax",
    refs=[
        ("S_FR", "empty socket"),
        ("GN_FRONT", "real photo"),
        ("MR_ADAPT", "with the adapter pulled out"),
        ("GUIDE_FRONT", "name"),
    ],
    build=["Black tube behind the ring."],
    unknown=["maker and type of the socket"],
)
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(w=N(8.31, "opening in the insert"), hgt=N(2.57, tol=0.1), protrude=est(0.0, "sits behind the wall", 0.1)),
    look=dict(type="socket", style="usb_c"),
    dims=dict(
        opening_w=tp(8.34, "std:usb_c_receptacle"),
        opening_h=tp(2.56, "std:usb_c_receptacle"),
        tongue_w=tp(6.7, "std:usb_c_receptacle"),
        tongue_h=tp(0.7, "std:usb_c_receptacle"),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="REAR",
        tol=0.1,
        solids=[
            dict(xy=rr(8.94, 3.16, 1.57), holes=[rr(8.34, 2.56, 1.27)], h=5.4, at=[0, 0, -7.4], colour="#8f9093", metal=True),
            dict(box=[8.9, 3.1, 0.3], r=1.5, at=[0, 0, -7.6], colour=BLACK),
            dict(box=[6.7, 0.7, 5.0], r=0.1, at=[0, 0, -7.4], colour="#141415"),
        ],
    ),
    material="steel shell, black tongue",
    colour="#8f9093",
    finish="dark inside in every picture",
    standard="usb_c_receptacle",
    refs=[
        ("REAR", "straight on"),
        ("MR_REAR", "real photo"),
        ("GN_REAR", "real photo, tongue visible"),
        ("S_RL", "slot in real light"),
    ],
    build=["Shell and tongue of the standard USB-C receptacle behind the insert."],
)

# ---- reel ------------------------------------------------------------------------------------------------------------
P.part(
    "reel",
    "Motorised tape reel wheel",
    "jog",
    dict(
        dia=T(57.12, "wall of the wheel; its flat face ends at 56.66", 0.05),
        h=est(2.0, "only its upper 0.3 mm shows in the gap", 1.0),
    ),
    look=dict(type="jog_wheel", style="alu", cap_color="#c6c6c8"),
    dims=dict(
        opening_dia=T(57.54, "dark gap 0.21 wide all round"),
        flat_dia=T(56.66),
        edge_chamfer=T(0.23),
        height_above_top=A(
            0.0, "flush: +0.02 and +0.08 from its edges in five solved shop photos, no step in the side views", "S_A", 0.08
        ),
        disc_hole_dia=T(15.2, "outer side of the fine groove round the disc", 0.08),
        line_r0=T(8.52),
        line_r1=T(27.64),
        line_w=T(0.08, tol=0.03),
    ),
    profile=dict(
        kind="solids",
        base="its underside, 2.0 below the top face",
        c="photo",
        src="TOP+S_A",
        tol=0.06,
        solids=[dict(rz=[[0, 0], [28.56, 0], [28.56, 1.77], [28.33, 2.0], [7.6, 2.0], [7.6, 1.6], [0, 1.6]])],
    ),
    material=ALU_M,
    colour="#c6c6c8",
    finish="satin like the top face, thin bright chamfer on its edge",
    detail=[
        "Real side outline: a flat plate with a straight wall and one 0.23 mm chamfer of 45 degrees. No dish, no ribs, no knurl, no rim.",
        "It lies flush with the top face; only the dark gap (0.21) between two chamfers separates them.",
        "Printed on it, and turning with it: '96 / 24' and '3, two rings, M in a frame', both turned by 45 degrees, and two hairlines from the disc outward at 45 degrees (upper right and lower left).",
        "Place of rest in the maker's pictures: as printed here.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        endless=True,
        driven="motor: turns while playing and recording; turned by hand to wind, scrub or go through menus (guide)",
    ),
    mount="on a motor below the top face (maker: motorised reel)",
    printed="96 / 24; 3 [two rings] M",
    refs=[
        ("TOP", "plan, gap, lines, print"),
        ("BTOP", "same on the black edition"),
        ("S_A", "real light"),
        ("S_RL", "low view of the edge"),
        ("BCLOSE", "edge and print close up"),
        ("GN_TOP", "real photo"),
        ("GUIDE", "what it does"),
    ],
    build=[
        "Turn a plate 57.12 dia with a 0.23 chamfer.",
        "Turn the seat 15.2 dia for the disc.",
        "Set it in the opening 57.54, flush.",
        "Print words and lines in dark grey.",
    ],
    unknown=["thickness, hub and motor below the top face"],
)
P.part(
    "reel_disc",
    "Mirror disc in the middle of the reel",
    "other",
    dict(dia=T(15.04), h=est(0.4, "only its face shows", 0.3)),
    look=dict(type="other", style="mirror"),
    dims=dict(
        groove_outer_dia=T(15.2, tol=0.08),
        dimple_dia=T(1.13),
        dimple_circle_r=T(5.0),
        dimple_depth=est(0.3, "turned cups, shaded like a cone", 0.15),
        dimple_count=T(3, "120 degrees apart", 0),
    ),
    profile=dict(
        kind="solids",
        base="the seat in the reel",
        c="photo",
        src="TOP+S_A",
        tol=0.06,
        solids=[dict(rz=[[0, 0], [7.52, 0], [7.52, 0.37], [7.49, 0.4], [0, 0.4]])]
        + [
            dict(
                rz=[[0, 0.1], [0.565, 0.4], [0.565, 0.8], [0, 0.8]],
                at=[round(x - REEL[0], 3), round(y - REEL[1], 3), 0],
                cut=True,
            )
            for x, y in ((29.97, 31.435), (36.09, 37.58), (27.74, 39.816))
        ],
    ),
    material="polished metal (steel or aluminium, est)",
    colour="#d4d2d2",
    finish="mirror polish: it reflects the room, black or white by view",
    detail=[
        "Flush with the reel, a fine dark groove round it.",
        "Three turned dimples on a circle of 5.0 mm radius; fine turning rings inside them.",
        "Turns with the reel.",
    ],
    refs=[
        ("TOP", "plan and dimples"),
        ("S_A", "white reflection in real light"),
        ("S_B", "white reflection in real light"),
        ("HAND", "dark reflection"),
        ("BTOP", "black edition"),
    ],
    build=["Disc 15.04, mirror finish.", "Three cone dimples 1.13 dia."],
    unknown=["what the dimples are for"],
)

# ---- display ---------------------------------------------------------------------------------------------------------
P.part(
    "display_glass",
    "Display window",
    "display",
    dict(w=T(13.46, "x 46.46 to 59.92"), d=T(7.23, "y 2.67 to 9.90"), h=est(0.8, "usual cover glass", 0.4)),
    look=dict(type="display", style="oled", screen="oled_mono"),
    dims=dict(
        opening_w=T(13.99),
        opening_d=T(7.71),
        opening_corner_r=T(1.6, tol=0.2),
        corner_r=T(1.4, tol=0.2),
        below_top=A(0.28, "0.2 to 0.35: wall seen above the glass", "S_RL", 0.12),
        active_x0=T(47.17, tol=0.1),
        active_w=T(11.76, "64 pixels", 0.05),
        active_y0=T(3.3, tol=0.15),
        active_d=T(5.88, "32 pixels", 0.05),
        pixel_pitch=T(0.1838, "from the pixel pattern, both directions", 0.0005),
        picture_seems_below_top=A(
            0.6, "shift of the picture against the frame between three views, through the glass", "S_RL", 0.15
        ),
        pixels_w=pub(64, "PAGE"),
        pixels_h=pub(32, "PAGE"),
    ),
    profile=dict(
        kind="solids",
        base="its underside",
        c="photo",
        src="TOP",
        tol=0.07,
        solids=[dict(inset=[[0, 0], [0, 0.72], [0.08, 0.8]], w=13.42, d=7.19, r=1.4)],
    ),
    material="black glass or clear plastic over an OLED (est)",
    colour="#07080b",
    finish="glossy black; light blue-white pixels when on",
    light=None,
    detail=[
        "64 x 32 pixel monochrome, landscape. Off = plain glossy black.",
        "Sits about 0.28 below the top face in an opening with a rounded upper edge.",
        "Our own generic drawing goes on it, never the maker's screens.",
    ],
    refs=[
        ("TOP", "outline, corner and pixels"),
        ("S_RL", "low view, edge of the opening"),
        ("S_A", "real photo, on"),
        ("C77", "close-up, on"),
        ("BTOP", "black edition"),
    ],
    build=[
        "Opening 13.99 x 7.71, r 1.6, upper edge broken by 0.28.",
        "Glass 13.42 x 7.19, 0.28 below the top.",
        "Pixel field 11.76 x 5.88 from x 47.17, y 3.3.",
    ],
    unknown=["type of the display"],
)

# ---- microphone, lights ----------------------------------------------------------------------------------------------
P.part(
    "mic_floor",
    "Bottom of the microphone hole",
    "grille",
    dict(dia=est(0.79, "fills the hole", 0.1), h=est(0.3, "not visible", 0.2)),
    look=dict(type="grille"),
    dims=dict(
        hole_dia=T(0.86),
        hole_upper_edge_dia=T(1.0, tol=0.08),
        below_top=est(2.2, "black in all views, up to 50 degrees from the side the wall shows", 1),
    ),
    profile=dict(kind="solids", base="its underside", c="est", src="TOP", tol=0.3, solids=[dict(cyl=[0.79, 0.3])]),
    material="black cloth or mesh of the microphone (est)",
    colour="#0d0f10",
    finish="matt black",
    detail=["One plain hole, no grille: the internal microphone (guide)."],
    refs=[
        ("TOP", "hole"),
        ("S_B", "hole in real light"),
        ("GUIDE_REAR", "name: microphone"),
        ("BTOP", "same on the black edition"),
    ],
    build=["Hole 0.86 with a small broken edge, black at its bottom."],
    unknown=["depth"],
)
P.part(
    "status_led",
    "Status light",
    "led",
    dict(dia=T(0.86), h=est(1.4, "as deep as the wall", 0.4)),
    look=dict(type="led"),
    dims=dict(opening_dia=T(0.88)),
    profile=dict(
        kind="solids",
        base="its underside; its face lies a hair below the top",
        c="photo",
        src="TOP",
        tol=0.05,
        solids=[dict(cyl=[0.86, 1.4])],
    ),
    material="milky light guide (est)",
    colour="#b9b8b8",
    finish="light grey when off; white or red when lit",
    light=dict(colour="#f4f4f0", off="#b9b8b8", also=["#ff2a1c"], where="whole face"),
    refs=[("TOP", "place, lit white"), ("S_TOP", "lit red"), ("S_A", "real photo"), ("GUIDE", "use")],
    build=["Hole 0.88, fill flush."],
)
P.part(
    "record_lamp",
    "Record lamp",
    "led",
    dict(dia=T(4.91, "4.95 with its edge; 4.82 in the shop photos", 0.07), h=est(1.4, "as deep as the wall", 0.4)),
    look=dict(type="led"),
    dims=dict(opening_dia=T(4.95), above_top=A(0.0, "0.0 to 0.12 in five views", "S_A", 0.1)),
    profile=dict(
        kind="solids",
        base="its underside, its face flush with the top",
        c="photo",
        src="TOP",
        tol=0.06,
        solids=[dict(cyl=[4.91, 1.4])],
    ),
    material="translucent grey plastic (est)",
    colour="#8f9092",
    finish="matt grey when off, red when lit",
    light=dict(colour="#ff2a1c", off="#8f9092", where="whole face"),
    detail=["Flush with the top face, no key: it lights red while recording."],
    refs=[
        ("TOP", "place and size"),
        ("BCLOSE", "lit red"),
        ("BANGLE", "lit red"),
        ("HAND", "lit red in a real photo"),
        ("S_A", "off, real light"),
    ],
    build=["Hole 4.95, fill flush."],
)
P.part(
    "vu_bar",
    "Level meter light bar",
    "led",
    dict(w=T(0.64), d=T(18.25, "y 68.04 to 86.31"), h=est(1.4, "as deep as the wall", 0.4)),
    look=dict(type="led"),
    dims=dict(
        opening_w=T(0.68),
        opening_d=T(18.27),
        end_r=T(0.32),
        divider_count=T(13, "counted", 0),
        divider_pitch=T(1.343, tol=0.01),
        first_divider_y=T(69.09),
        last_divider_y=T(85.20),
        divider_w=T(0.12, tol=0.04),
    ),
    profile=dict(
        kind="solids",
        base="its underside, its face flush with the top",
        c="photo",
        src="TOP",
        tol=0.05,
        solids=[dict(box=[0.64, 18.25, 1.4], r=0.319)]
        + [
            dict(box=[0.62, 0.12, 0.02], r=0.01, at=[0, round(69.09 + 1.3425 * i - mid(*VU_Y), 3), 1.395], colour="#a9aaa8")
            for i in range(13)
        ],
    ),
    material="smoky translucent plastic (est)",
    colour="#5f605d",
    finish="dark grey when off",
    light=dict(colour="#f4f4f0", off="#5f605d", also=["#ff2a1c at the peak"], where="fourteen segments"),
    detail=[
        "14 light segments between 13 lighter dividers. The crosshair line stands at the fourth divider from the rear (y 73.18)."
    ],
    refs=[("TOP", "both bars, dividers"), ("GN_KEYS", "real close-up"), ("BANGLE", "lit"), ("S_A", "real light")],
    build=["Two slots 0.68 x 18.27 with round ends, fill flush.", "13 dividers, 1.343 apart."],
)


# ---- keys on the top -------------------------------------------------------------------------------------------------
def pm(id, name, bars, same=None):
    P.part(
        id,
        name,
        "button",
        dict(dia=T(4.88), h=L(0.45, "above the top face", 0.04)),
        look=dict(type="button", style="alu", cap_color="#bdbdbf"),
        dims=dict(opening_dia=T(5.0, tol=0.08), flat_dia=T(4.41), edge=T(0.23), sign_len=T(1.95), sign_w=T(0.10, tol=0.03)),
        profile=dict(
            kind="solids",
            base="top face of the unit",
            c="photo",
            src="LEFT+TOP",
            tol=0.05,
            solids=[dict(rz=[[0, -1.0], [2.44, -1.0], [2.44, 0.22], [2.36, 0.36], [2.205, 0.45], [0, 0.45]])]
            + [dict(box=[w, d, 0.02], r=0.01, at=[0, 0, 0.445], colour=INK) for w, d in bars],
        ),
        material=ALU_M,
        colour="#bdbdbf",
        finish="satin metal, soft edge",
        printed="+" if len(bars) == 2 else "-",
        detail=["Stands with its neighbour in one faint stadium-shaped recess that leans 45 degrees."],
        motion=dict(kind="press", axis="z", travel_mm=est(0.3, "small dome switch", 0.2)),
        refs=[("TOP", "plan and sign"), ("LEFT", "height"), ("S_B", "real light"), ("GN_KEYS", "real close-up")],
        build=["Pin 4.88 dia, 0.45 out of the top, soft edge.", "Thin dark sign."],
        same_as=same,
    )


pm("plus_key", "Plus key", [(1.95, 0.10), (0.10, 1.95)])
pm("minus_key", "Minus key", [(1.95, 0.10)], "plus_key")
KH, KD = round(Hf - KZ0, 3), round(Df - KY0, 3)
key_side = [
    [round(-KD / 2 + KH / 2 - KH / 2 * math.sin(rad(a)), 3), round(KH / 2 - KH / 2 * math.cos(rad(a)), 3)]
    for a in range(0, 181, 12)
] + [[KD / 2 - 0.18, KH], [KD / 2, KH - 0.18], [KD / 2, 0.18], [KD / 2 - 0.18, 0]]
key_side = [[round(a, 3), round(b, 3)] for a, b in key_side]


def bigkey(id, name, i, sign, words, same=None):
    x0, x1 = KEYS[i]
    w = round(x1 - x0, 3)
    first = i == 0
    plan_ = (
        (
            [[w / 2, -KD / 2 - 1], [w / 2, KD / 2 + 0.01]]
            + arc(-w / 2 + 2.75, KD / 2 - 2.75, 2.75, 90, 180)
            + [[-w / 2, -KD / 2 - 1]]
        )
        if first
        else [[w / 2, -KD / 2 - 1], [w / 2, KD / 2 + 0.01], [-w / 2, KD / 2 + 0.01], [-w / 2, -KD / 2 - 1]]
    )
    plan_ = [[round(a, 3), round(b, 3)] for a, b in plan_]
    P.part(
        id,
        name,
        "button",
        dict(
            w=T(w),
            d=T(KD, "y 68.05 to 90.0"),
            h=L(KH, "thickness: 12.35 to 15.39 above the desk, its face is level with the top"),
        ),
        look=dict(type="button", style="alu", cap_color="#c2c2c4"),
        dims=dict(
            rear_end_r=L(1.52, "the rear end is fully round seen from the side"),
            edge=L(0.18),
            corner_r=T(0.2, "all other corners seen from above", 0.1),
            above_top=L(0.0, "level with the top face", 0.04),
            gap_to_next=T(0.55, "0.53, 0.57, 0.54"),
            gap_to_step=T(0.5),
            **(dict(front_left_corner_r=T(2.75, "follows the body")) if first else {}),
        ),
        profile=dict(
            kind="solids",
            base="its underside, 12.35 above the desk",
            c="photo",
            src="LEFT+TOP+FRONT",
            tol=0.05,
            solids=[dict(side=key_side, w=w, within=dict(xy=plan_, h=6, at=[0, 0, -1]))],
        ),
        material=ALU_M,
        colour="#c2c2c4",
        finish="satin metal, 0.18 chamfer on the long edges",
        printed=words,
        detail=["Overhangs the open well below it; held by a narrower arm (key_arm).", "Sign printed flush: " + sign + "."],
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "long key tilting on its arm; free space below is 3.29", 0.4)),
        refs=[
            ("TOP", "plan and sign"),
            ("LEFT", "side outline of the first key"),
            ("FRONT", "ends of all three"),
            ("S_A", "real light"),
            ("GN_KEYS", "real close-up"),
            ("S_RL", "round rear end"),
        ],
        build=["Bar with a round rear end, 3.04 thick.", "Chamfer the edges 0.18.", "Print the sign."],
        unknown=["how it is hinged inside"],
        same_as=same,
    )


bigkey("rec_key", "Record key", 0, "orange dot 2.31 mm", "record dot")
bigkey("play_key", "Play key", 1, "dark triangle 2.2 mm", "play triangle")
bigkey("stop_key", "Stop key", 2, "dark square 1.9 mm", "stop square", "play_key")
P.part(
    "key_arm",
    "Arm under a big key",
    "other",
    dict(
        w=V(9.04),
        d=photo(20.0, "LEFT", "front end at y 83.5; its rear end is hidden", 2),
        h=V(3.29, "from the floor of the well to the key"),
    ),
    look=dict(type="other"),
    dims=dict(front_end_y=L(83.5), edge_r=V(1.0, "round vertical edges, by their shading", 0.4)),
    profile=dict(
        kind="solids",
        base="just above the floor of the well",
        c="photo",
        src="FRONT+LEFT",
        tol=0.2,
        solids=[dict(xy=rr(9.04, 20.0, 1.0), h=3.29)],
    ),
    material=ALU_M,
    colour="#a8a8aa",
    finish="satin metal, in shadow",
    detail=["Seen from the front between key and floor, one under each key; black space between them."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "moves with its key", 0.4)),
    refs=[
        ("FRONT", "three arms from the front"),
        ("S_FRONT", "real photo"),
        ("GN_FRONT", "real photo"),
        ("LEFT", "side view of the first"),
    ],
    build=["Block 9.04 wide with round front edges, ends 6.5 behind the front edge."],
    unknown=["whether it touches the floor: no gap can be seen", "rear end"],
)

# ---- left wall -------------------------------------------------------------------------------------------------------
# own axes on the left wall: x toward the front, y down, z out of the wall; middle = (y 36.24, z 7.895)
RZ = mid(Z0, Hf)
o_, i_ = 5.227, 2.466  # outer and inner face of the plate, out of the wall
u0, u1 = round(12.41 - PIV_Y, 3), round(60.15 - PIV_Y, 3)
t_ = (o_ - i_) / 2
plate = [
    [round(u1 - t_ + t_ * math.cos(rad(a)), 3), round(mid(i_, o_) + t_ * math.sin(rad(a)), 3)] for a in range(-90, 91, 15)
] + [[round(u0 + t_ - t_ * math.cos(rad(a)), 3), round(mid(i_, o_) + t_ * math.sin(rad(a)), 3)] for a in range(90, -91, -15)]
BR, BC = 2.35, 2.61  # boss: radius and middle, out of the wall
boss = (
    [[-3.55, i_ + 0.4], [-3.45, i_], [-3.05, 2.28], [-2.62, 1.95]]
    + [[round(BR * math.cos(rad(a)), 3), round(BC + BR * math.sin(rad(a)), 3)] for a in range(205, 336, 10)]
    + [[2.62, 1.95], [3.05, 2.28], [3.45, i_], [3.55, i_ + 0.4]]
)
up = lambda z: round(RZ - z, 3)  # height above the desk -> own y
LUG = ((11.42, 13.42), (6.05, 8.10))  # lugs of the body
P.part(
    "rocker",
    "Rocker lever on the left side",
    "lever",
    dict(w=T(47.74, "y 12.41 to 60.15"), hgt=L(ZB, "0.40 to 15.39 above the desk"), protrude=T(o_, "out of the left wall")),
    look=dict(type="switch", style="rocker", cap_color=ALU),
    dims=dict(
        thickness=T(2.76, "2.47 to 5.23 out of the wall"),
        end_r=T(1.38, "both ends almost fully round"),
        boss_r=T(BR, "round boss towards the wall", 0.1),
        boss_reaches=T(0.26, "gap between boss and wall"),
        pivot_out_of_wall=T(2.70),
        pivot_y=T(PIV_Y),
        pin_recess_top_dia=T(1.70),
        pin_recess_bottom_dia=photo(3.04, "BBOTTOM", None, 0.05),
        edge=T(0.12, tol=0.05),
        upper_lug_from_z=L(13.42, "up to the top face of the rocker"),
        middle_lug_from_z=L(8.10),
        middle_lug_to_z=L(11.42),
        lower_lug_to_z=L(6.05, "from its underside"),
    ),
    profile=dict(
        kind="solids",
        base="the left wall; x toward the front, y down",
        c="photo",
        src="TOP+LEFT",
        tol=0.08,
        solids=[dict(pts=plate, d=ZB)]
        + [dict(cyl=[4.2, round(b - a, 3)], at=[0, up(a), 2.70], axis=[0, -1, 0], cut=True) for a, b in LUG]
        + [
            dict(pts=boss, d=round(b - a - 0.04, 3), at=[0, up((a + b) / 2), 0])
            for a, b in ((Z0 + 0.02, 6.05), (8.10, 11.42), (13.42, Hf - 0.02))
        ]
        + [
            dict(cyl=[1.70, 2], at=[0, up(Hf - 0.35), 2.70], axis=[0, -1, 0], cut=True),
            dict(cyl=[3.04, 2], at=[0, up(Z0 + 0.35), 2.66], axis=[0, 1, 0], cut=True),
        ],
    ),
    material=ALU_M,
    colour=ALU,
    finish="satin metal like the body, thin bright edges",
    detail=[
        "A flat bar as high as the whole body that tilts round a standing pin in its middle: push its rear end = forward, its front end = back (printed arrows on the top).",
        "Three lugs of the rocker and two lugs of the hinge bracket interleave on the pin.",
        "At rest it stands parallel to the wall, 2.47 mm away from it.",
    ],
    motion=dict(
        kind="tilt",
        axis="z",
        positions=3,
        throw_deg=est(4, "either way: the ends have 2.47 mm of room over 23.9 mm, 5.9 degrees at most", 2),
        spring_return=True,
    ),
    refs=[
        ("TOP", "plan, boss, pin"),
        ("LEFT", "outer face"),
        ("BBOTTOM", "from below: large pin head"),
        ("S_RL", "real light from the rear"),
        ("S_B", "real light from the front: boss and gap"),
        ("REAR", "lugs from behind"),
        ("GUIDE_L", "name"),
    ],
    build=[
        "Bar 47.74 x 2.76 x 14.99 with round ends.",
        "Add the boss r 2.35 with soft fillets at three heights, leave room for the two lugs of the bracket.",
        "Set the pin.",
    ],
    unknown=[
        "inner side of the bar: a tan coloured glint on the wall near y 17 to 24 hints at a contact or magnet on it, no picture shows it",
        "tilt angle",
    ],
)
fin = (
    [[-3.6, -0.02], [-3.33, 0.45], [-2.9, 0.82], [-2.495, 1.0], [-2.495, 2.2]]
    + [[round(1.75 * math.cos(rad(a)), 3), round(2.70 + 1.75 * math.sin(rad(a)), 3)] for a in range(150, 29, -15)]
    + [[2.495, 2.2], [2.495, 1.0], [2.9, 0.82], [3.33, 0.45], [3.6, -0.02]]
)
P.part(
    "hinge_bracket",
    "Hinge bracket of the rocker",
    "hinge",
    dict(
        w=A(STAD_L, "y 26.9 to 45.4", "S_B", 0.2),
        hgt=A(2 * STAD_R, "z 5.75 to 13.59", "S_B", 0.2),
        protrude=est(4.45, "its lugs reach round the pin, hidden in the rocker", 0.4),
    ),
    look=dict(type="other"),
    dims=dict(
        end_r=A(STAD_R, "stadium shape", "S_B", 0.15),
        lug_width=T(4.99, "y 33.76 to 38.75"),
        lug_root_fillet_r=T(0.95, tol=0.15),
        upper_lug_from_z=L(11.42),
        upper_lug_to_z=L(13.42),
        lower_lug_from_z=L(6.05),
        lower_lug_to_z=L(8.10),
        screw_hole_dia=A(2.8, "two holes", "S_B", 0.2),
        screw_spacing=A(12.9, "between the two screws", "S_B", 0.2),
        plate_thickness=est(1.3, "not visible", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="the left wall; x toward the front, y down",
        c="photo",
        src="S_B+TOP+LEFT",
        tol=0.2,
        solids=[dict(xy=hull2(-(STAD_L / 2 - STAD_R), 0, STAD_L / 2 - STAD_R, 0, STAD_R - 0.03), h=1.3, at=[0, 0, -1.3])]
        + [dict(cyl=[2.8, 3], at=[s * SCR, 0, -0.95], cut=True) for s in (-1, 1)]
        + [
            dict(
                pts=[[round(a + PIV_Y - STAD_Y, 3), b] for a, b in fin],
                d=round(b - a - 0.06, 3),
                at=[0, round(STAD_Z - (a + b) / 2, 3), 0],
            )
            for a, b in LUG
        ],
    ),
    material=ALU_M,
    colour="#b6b6b8",
    finish="satin metal, lies in the shadow of the rocker",
    detail=[
        "Stadium plate let into the wall, flush, with a fine dark seam.",
        "Two lugs stand out of it and carry the pin; soft fillets where they leave the plate.",
    ],
    refs=[
        ("S_B", "plate, screws, lug"),
        ("S_RL", "plate and seam from behind"),
        ("TOP", "lug from above"),
        ("LEFT", "lugs between the rocker lugs, end view"),
        ("BBOTTOM", "lug from below"),
    ],
    build=["Stadium plate 18.6 x 7.82, flush in the wall.", "Two lugs 4.99 wide, 2.0 and 2.05 high.", "Two screws 12.9 apart."],
    unknown=["shape of the lug ends inside the rocker"],
)
six = lambda r, z: [
    dict(
        cyl=[round(0.62 * r, 2), 1],
        at=[round(0.67 * r * math.cos(rad(60 * k)), 3), round(0.67 * r * math.sin(rad(60 * k)), 3), z],
        cut=True,
    )
    for k in range(6)
] + [dict(cyl=[round(1.42 * r, 2), 1], at=[0, 0, z], cut=True)]
P.part(
    "bracket_screw",
    "Six-lobe screw of the hinge bracket",
    "screw",
    dict(dia=A(2.6, "head", "S_B", 0.2), h=est(0.8, "head height is not visible", 0.3)),
    look=dict(type="screw"),
    dims=dict(drive_dia=A(1.55, "over the lobes", "S_B", 0.2), sunk=est(0.15, "head just below the plate", 0.15)),
    profile=dict(
        kind="solids",
        base="the plate's face",
        c="photo",
        src="S_B",
        tol=0.2,
        solids=[dict(cyl=[2.6, 0.8], bevel=0.08, at=[0, 0, -0.95])] + six(0.775, -0.6),
    ),
    material="steel",
    colour="#8d8d90",
    finish="bright satin",
    refs=[("S_B", "both screws"), ("S_RL", "place")],
    build=["Flat head 2.6 with a six-lobe socket."],
    unknown=["thread"],
)
P.part(
    "hinge_pin",
    "Hinge pin of the rocker",
    "other",
    dict(dia=photo(2.60, "BBOTTOM", "lower head", 0.05), h=est(14.4, "both ends lie a little below the rocker faces", 0.4)),
    look=dict(type="other"),
    dims=dict(
        top_dia=T(1.34),
        bottom_head_dia=photo(2.60, "BBOTTOM", None, 0.05),
        bottom_head_h=est(1.0, "not visible", 0.5),
        sunk=est(0.3, "shadow in the recess", 0.15),
    ),
    profile=dict(
        kind="solids",
        base="its lower face",
        c="photo",
        src="TOP+BBOTTOM",
        tol=0.06,
        solids=[dict(rz=[[0, 0], [1.26, 0], [1.30, 0.04], [1.30, 1.0], [0.67, 1.0], [0.67, 14.36], [0.63, 14.4], [0, 14.4]])],
    ),
    material="steel (est)",
    colour="#a9a9ab",
    finish="turned faces with fine rings",
    detail=["Slim round end at the top, large flat head below."],
    refs=[("TOP", "upper end"), ("BBOTTOM", "lower head"), ("S_RL", "upper end, real light"), ("S_B", "upper end, real light")],
    build=["Turned pin with one head."],
    unknown=["length and thread"],
)
P.part(
    "key_pin",
    "Turned pin end in the left wall",
    "other",
    dict(dia=L(2.64), h=est(1.0, "only its face shows", 0.4)),
    look=dict(type="other"),
    dims=dict(hole_dia=L(2.75), sunk=est(0.12, "small shadow", 0.1)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="LEFT",
        tol=0.06,
        solids=[dict(rz=[[0, -1.12], [1.32, -1.12], [1.32, -0.18], [1.26, -0.12], [0, -0.12]])],
    ),
    material="steel (est)",
    colour="#9a9a9c",
    finish="turned face with fine rings",
    detail=["Between rocker and key well; probably the end of the shaft on which the three keys tilt."],
    refs=[("LEFT", "straight on"), ("S_B", "real light"), ("S_LEFT", "real photo"), ("GN_LEFT", "real photo")],
    build=["Round pin 2.64 in a hole 2.75, a hair below the wall."],
    unknown=["what it holds: the maker does not say"],
)
P.part(
    "speaker_floor",
    "Black inside of the speaker slit",
    "grille",
    dict(w=est(9.0, "fills the slit", 0.3), hgt=est(0.88, "fills the slit", 0.1), d=est(0.3, "not visible", 0.2)),
    look=dict(type="grille"),
    dims=dict(slit_len=A(9.18, "y 51.6 to 60.78"), slit_h=L(0.92)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="est",
        src="S_B",
        tol=0.4,
        solids=[dict(box=[9.0, 0.88, 0.3], r=0.43, at=[0, 0, -2.8])],
    ),
    material="black cloth (est)",
    colour="#0b0b0c",
    finish="matt black",
    detail=["The internal speaker (guide) sounds through this one slit; most of it hides behind the front end of the rocker."],
    refs=[("S_B", "whole slit"), ("LEFT", "front end below the rocker"), ("GUIDE_L", "name: internal speaker")],
    build=["Slit 9.18 x 0.92 with round ends, black inside."],
    unknown=["depth, cloth"],
)
P.part(
    "mode_button",
    "Mode button",
    "button",
    dict(w=L(13.64), d=L(3.63, "height on the wall"), hgt=L(3.63), protrude=T(1.00)),
    look=dict(type="button", style="alu", cap_color="#bcbcbe"),
    dims=dict(opening_w=L(13.72), opening_h=L(3.71), end_r=L(1.81), edge=L(0.25, tol=0.08)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="LEFT+TOP",
        tol=0.06,
        solids=[dict(inset=[[0, -1.0], [0, 0.72], [0.07, 0.88], [0.25, 1.0]], w=13.64, d=3.63, r=1.814)],
    ),
    material=ALU_M,
    colour="#bcbcbe",
    finish="satin metal, soft edge",
    detail=["Both ends fully round. No sign on it."],
    motion=dict(kind="press", axis="x", travel_mm=est(0.3, "small dome switch", 0.2)),
    refs=[
        ("LEFT", "straight on"),
        ("TOP", "how far it stands out"),
        ("S_RL", "real light"),
        ("S_B", "real light"),
        ("GUIDE_L", "name: mode"),
    ],
    build=["Stadium 13.64 x 3.63, 1.0 out of the wall, soft edge."],
)

# ---- right wall ------------------------------------------------------------------------------------------------------
P.part(
    "memo_key",
    "Memo key",
    "button",
    dict(w=R(11.98), d=R(7.46, "height on the wall"), hgt=R(7.46), protrude=T(0.74)),
    look=dict(type="button", style="alu", cap_color="#bcbcbe"),
    dims=dict(opening_w=R(12.17), opening_h=R(7.68), corner_r=R(1.35, tol=0.15), edge=R(0.2, tol=0.06)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="RIGHT+TOP",
        tol=0.06,
        solids=[dict(inset=[[0, -1.0], [0, 0.54], [0.06, 0.67], [0.2, 0.74]], w=11.98, d=7.46, r=1.35)],
    ),
    material=ALU_M,
    colour="#bcbcbe",
    finish="satin metal, soft edge",
    detail=["The orange M box on the top face stands beside it."],
    motion=dict(kind="press", axis="x", travel_mm=est(0.3, "small dome switch", 0.2)),
    refs=[
        ("RIGHT", "straight on"),
        ("MR_RIGHT", "real close-up"),
        ("S_FR", "real light"),
        ("GN_RIGHT", "real photo"),
        ("GUIDE_R", "name: memo"),
    ],
    build=["Block 11.98 x 7.46, r 1.35, 0.74 out of the wall."],
)
P.part(
    "user_button",
    "User button",
    "button",
    dict(dia=R(4.93), protrude=T(0.74)),
    look=dict(type="button", style="alu", cap_color="#bcbcbe"),
    dims=dict(hole_dia=R(4.97), edge=R(0.25, tol=0.06)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="RIGHT+TOP",
        tol=0.06,
        solids=[dict(rz=[[0, -1.0], [2.445, -1.0], [2.445, 0.5], [2.36, 0.66], [2.2, 0.74], [0, 0.74]])],
    ),
    material=ALU_M,
    colour="#bcbcbe",
    finish="satin metal, soft edge",
    detail=["Two alike in one faint stadium recess, with the dark U box between them."],
    motion=dict(kind="press", axis="x", travel_mm=est(0.3, "small dome switch", 0.2)),
    refs=[("RIGHT", "straight on"), ("MR_RIGHT", "real close-up"), ("S_FR", "real light"), ("GUIDE_R", "name: user buttons")],
    build=["Pin 4.93 dia, 0.74 out of the wall."],
)

# ---- volume lever ----------------------------------------------------------------------------------------------------
vb = (
    [[-4.76, 0.0], [4.76, 0.0]]
    + [[round(3.76 + math.cos(rad(a)), 3), round(4.99 + math.sin(rad(a)), 3)] for a in range(0, 91, 15)]
    + [[round(-3.76 + math.cos(rad(a)), 3), round(4.99 + math.sin(rad(a)), 3)] for a in range(90, 181, 15)]
)
P.part(
    "volume_lever",
    "Volume knob: disc with a blade",
    "knob",
    dict(dia=N(9.96), h=T(5.99, "out of the rear edge")),
    look=dict(type="knob", style="lever", cap_color="#bdbdbf"),
    dims=dict(
        opening_dia=N(10.06),
        blade_thickness=T(1.96),
        blade_length=N(9.52, "z 3.14 to 12.66"),
        blade_corner_r=L(1.0, "outer corners", 0.15),
        blade_edge=T(0.2, tol=0.06),
        disc_above_wall=est(0.0, "flush", 0.1),
    ),
    profile=dict(
        kind="solids",
        base="the rear edge",
        c="photo",
        src="REAR+TOP+LEFT",
        tol=0.07,
        solids=[dict(cyl=[9.96, 1.6], bevel=0.05, at=[0, 0, -1.6]), dict(side=vb, w=1.96, at=[0, -0.03, -0.01])],
    ),
    material=ALU_M,
    colour="#bdbdbf",
    finish="satin metal, bright edges",
    detail=[
        "One flat blade across a round disc that is flush with the ivory edge.",
        "The blade stands upright in the maker's pictures; turning it sets the volume.",
    ],
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual small pot; the maker shows no scale", 20)),
    mount="on the shaft of a pot behind the rear edge (est)",
    refs=[
        ("REAR", "disc and blade straight on"),
        ("TOP", "how far it stands out"),
        ("LEFT", "blade from the side"),
        ("GN_REAR", "turned, real photo"),
        ("S_RL", "real light"),
        ("C77", "close-up"),
        ("GUIDE_REAR", "name: volume"),
    ],
    build=["Disc 9.96 dia, flush.", "Blade 1.96 x 9.52, 5.99 out, outer corners r 1.0."],
    unknown=["end stops"],
)

# ---- underside -------------------------------------------------------------------------------------------------------
P.part(
    "leather_pad",
    "Leather pad: the unit lies on it",
    "foot",
    dict(w=B(54.5), d=B(87.5), h=photo(1.4, "LEFT", "0.40 out of the metal; the rest sits in the opening (est)", 0.4)),
    look=dict(type="foot"),
    dims=dict(stands_out=L(0.40), bevel_w=V(2.2, "slope of its edge, seen from the front", 0.4), corner_r=B(1.5, tol=0.1)),
    profile=dict(
        kind="solids",
        base="the desk",
        c="photo",
        src="BOTTOM+LEFT+FRONT",
        tol=0.2,
        solids=[dict(inset=[[2.2, 0], [0.5, 0.25], [0.05, 0.6], [0, 1.4]], w=54.5, d=87.5, r=1.5)],
    ),
    material="pu synthetic leather on a plate (guide: 'pu synthetic leather backing')",
    colour="#ec4a14",
    finish="matt, fine wrinkled leather grain with lighter crests, soft pillow edge",
    detail=["Orange on the silver unit, black on the black edition.", "No feet: the pad itself lies on the desk."],
    refs=[
        ("BOTTOM", "outline"),
        ("S_BOTTOM", "grain in real light"),
        ("GN_BOTTOM", "real photo"),
        ("FRONT", "how far it stands out"),
        ("BBOTTOM", "black edition"),
    ],
    build=["Pad 54.5 x 87.5, 0.40 out of the metal, soft edge."],
    unknown=["thickness of the plate behind it"],
)
P.part(
    "back_strip",
    "Metal strip of the back plate",
    "plate",
    dict(w=B(5.5), d=B(87.6), h=est(1.0, "only its face shows", 0.4)),
    look=dict(type="plate"),
    dims=dict(corner_r=B(1.5, tol=0.1), screw_hole_dia=B(2.90)),
    profile=dict(
        kind="solids",
        base="its face, level with the underside of the metal",
        c="photo",
        src="BOTTOM",
        tol=0.07,
        solids=[dict(xy=arc(1.25, -42.3, 1.5, -90, 0) + arc(1.25, 42.3, 1.5, 0, 90) + [[-2.75, 43.8], [-2.75, -43.8]], h=1.0)]
        + [dict(cyl=[2.90, 3], at=[-0.18, round(y - 45, 3), -1], cut=True) for y in STRIP_SCREWS],
    ),
    material=ALU_M,
    colour="#b9b9bb",
    finish="satin metal, dark laser print (light print on the black edition)",
    printed="IC: 9915A-025A; FCC ID: Z23025A; R-R-TEB-TE025AS001; CMIIT ID: 2023DJ14870; [data matrix]; TP-7; [blank zone]; TE025AS001 | [serial]; designed and engineered; by teenage engineering ab; made in malaysia",
    detail=[
        "Lies at the unit's right side. The words run along the strip and read upright when the unit's right side is up, from the front end to the rear end.",
        "Places (x, y on the plan, mm, 0.1): four type lines x 59.6 to 60.3, 58.6 to 59.3, 57.6 to 58.3, 56.6 to 57.3 with letters 0.72 high, y 17.2 to 27.6; data matrix x 56.5 to 60.3, y 28.2 to 32.0; 'TP-7' x 59.0 to 60.4, y 32.8 to 36.9; maker's sign y 40.2 to 49.2 = blank zone, never drawn; four maker lines at the same x, y 60.6 to 72.7.",
        "The shop photo of a sold unit shows 'R-R-TEB' and '2023DJ14870'; the maker's picture still has 'R-C-TEB' and '2022DJ12054'. The single unit's serial is left out here.",
    ],
    refs=[
        ("BOTTOM", "strip, screws, print"),
        ("BBOTTOM", "black edition, print sharper"),
        ("S_BOTTOM", "real photo, print of a sold unit"),
        ("GN_BOTTOM", "real photo"),
    ],
    build=["Strip 5.5 x 87.6, flush with the rim.", "Two holes 2.90 dia, 65.04 apart."],
    unknown=["whether strip and leather plate are one plate"],
)
P.part(
    "back_screw",
    "Six-lobe screw of the back",
    "screw",
    dict(dia=B(2.70, "head", 0.1), h=est(1.0, "head height is not visible", 0.4)),
    look=dict(type="screw"),
    dims=dict(drive_dia=B(1.53, "over the lobes, about T5 to T6", 0.1), sunk=est(0.25, "head below the strip, shaded", 0.15)),
    profile=dict(
        kind="solids",
        base="the strip's face; the head points down",
        c="photo",
        src="BOTTOM",
        tol=0.1,
        solids=[dict(cyl=[2.70, 1.0], bevel=0.08, at=[0, 0, -1.25])] + six(0.765, -0.75),
    ),
    material="steel",
    colour="#77777a",
    finish="satin, dark in most views",
    detail=["Not at the places of the TX-6: 65.04 apart here, 64.40 there."],
    refs=[("BOTTOM", "both screws"), ("S_BOTTOM", "real close view"), ("GN_BOTTOM", "real photo")],
    build=["Flat head 2.7 with a six-lobe socket, a little sunk."],
    unknown=["thread"],
)

# ---- adapter ---------------------------------------------------------------------------------------------------------
P.part(
    "adapter",
    "6.35 mm to 3.5 mm adapter",
    "other",
    dict(dia=T(12.46, "over the knurl"), h=T(12.56, "how far it stands out of the front edge")),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(
        neck_dia=T(8.97, "smooth collar against the wall"),
        neck_len=T(1.47),
        face_disc_dia=V(8.68, "ivory disc in its outer face", 0.08),
        hole_dia=V(3.68),
        hole_depth=est(11, "black in every picture; its floor is not visible", 3),
        plug_dia=tp(6.35, "std:jack_6_35_enclosed_switchcraft_hidjax", "nominal"),
        plug_len=est(31, "standard 6.35 mm plug", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="the front edge; its plug points into the unit",
        c="photo",
        src="TOP+FRONT",
        tol=0.06,
        solids=[
            dict(rz=[[0, 0], [4.485, 0], [4.485, 1.40], [0, 1.40]], metal=True, colour="#bdbdbf"),
            dict(
                rz=[
                    [4.36, 1.40],
                    [4.4, 1.40],
                    [5.93, 1.52],
                    [6.14, 1.75],
                    [6.2, 1.90],
                    [6.23, 2.0],
                    [6.23, 12.1],
                    [6.155, 12.23],
                    [6.035, 12.37],
                    [5.86, 12.51],
                    [4.36, 12.56],
                    [4.36, 1.40],
                ],
                metal=True,
                colour=ALU,
            ),
            dict(rz=[[1.84, 1.5], [4.34, 1.5], [4.34, 12.5], [2.0, 12.5], [1.84, 12.3], [1.84, 1.5]], colour=IVORY),
            dict(rz=[[1.79, 1.45], [1.84, 1.45], [1.84, 11.4], [1.79, 11.4], [1.79, 1.45]], colour="#0c0c0d"),
            dict(cyl=[3.66, 0.1], at=[0, 0, 1.41], colour="#050506"),
            dict(
                rz=[
                    [0, -31.0],
                    [0.9, -30.95],
                    [2.1, -30.0],
                    [3.05, -28.2],
                    [2.9, -27.2],
                    [2.4, -26.4],
                    [3.15, -26.0],
                    [3.15, -21.0],
                    [0, -21.0],
                ],
                metal=True,
                colour="#b5b1a8",
            ),
            dict(cyl=[6.2, 1.2], at=[0, 0, -21.6], colour="#0c0c0d"),
            dict(cyl=[6.35, 5.2], at=[0, 0, -20.4], metal=True, colour="#b5b1a8"),
            dict(cyl=[6.2, 1.2], at=[0, 0, -15.4], colour="#0c0c0d"),
            dict(cyl=[6.35, 14.3], at=[0, 0, -14.2], metal=True, colour="#b5b1a8"),
        ],
    ),
    material="aluminium sleeve and neck, ivory plastic core, nickel plated plug (est)",
    colour=ALU,
    finish="satin metal with a crossed diamond knurl between two smooth bevels",
    detail=[
        "Loose piece from the box: it plugs into the 6.35 mm main output and turns it into a 3.5 mm socket.",
        "Knurl from 1.9 to 12.1 mm out of the wall. The outer size is that of the TX-6 adapter (12.45 there), but the neck is grey metal on this unit's photos.",
    ],
    refs=[
        ("FRONT", "face straight on"),
        ("TOP", "side outline"),
        ("S_C", "neck and knurl in real light"),
        ("S_SET", "pulled out, whole plug"),
        ("MR_ADAPT", "pulled out"),
        ("GN_KEYS", "real photo"),
    ],
    build=[
        "Turn sleeve, core and plug.",
        "Bore the core 3.68; the bore is black from about 1 mm below the face.",
        "Knurl the sleeve.",
    ],
    unknown=["exact rings of the plug"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------
P.place("body", "body", Wf / 2, Df / 2, Z0)
P.place("key_well_back", "body.key_well_back", 24.96, 61.4, FLOOR + 0.05, parent="body")
P.place("rear_insert", "body.rear_insert", Wf / 2, Df / 2, N(INS[0]), parent="body")
P.place("rear_bar", "body.rear_bar", N(34.76), 0, N(11.98), face="rear", parent="body.rear_insert")
P.place("main_ring", "body.main_ring", V(MAIN[0]), Df, V(MAIN[1]), face="front", parent="body")
P.place("leather_pad", "back.leather", B(28.40), B(45.0), 0, parent="body")
P.place("back_strip", "back.strip", B(58.60), B(45.0), Z0, parent="body")
for i, y in enumerate(STRIP_SCREWS):
    P.place("back_screw", f"back.screw_{i + 1}", B(58.42), B(y), Z0, face="bottom", parent="back.strip")

P.put("reel", "reel.wheel", (T(REEL[0]), T(REEL[1])), "reel", "Tape reel wheel", z_base=Hf - 2.0)
P.place("reel_disc", "reel.disc", T(REEL[0]), T(REEL[1]), Hf - 0.4, parent="reel.wheel")
P.put("display_glass", "display", (T(53.19), T(6.285)), "main", "Display", z_base=round(Hf - 1.08, 3))
P.place("mic_floor", "body.mic", T(MIC[0]), T(MIC[1]), Hf - 2.5, parent="body")
P.put("status_led", "lights.status", (T(LED[0]), T(LED[1])), "lights", "Status light", z_base=Hf - 1.43)
P.put("record_lamp", "lights.record", (T(LAMP[0]), T(LAMP[1])), "lights", "Record lamp", z_base=Hf - 1.4)
for i, x in enumerate(VU_X):
    P.put(
        "vu_bar",
        f"lights.level_{i + 1}",
        (T(x), T(mid(*VU_Y))),
        "lights",
        f"Level meter, {'left' if i == 0 else 'right'}",
        z_base=Hf - 1.42,
    )
P.put("plus_key", "main.plus", (T(PLUS[0]), T(PLUS[1])), "main", "Plus", label="+")
P.put("minus_key", "main.minus", (T(MINUS[0]), T(MINUS[1])), "main", "Minus", label="-")
for (id, name), (a, b), (c, d) in zip((("rec", "Record"), ("play", "Play"), ("stop", "Stop")), KEYS, STEMS):
    P.put(f"{id}_key", f"transport.{id}", (T(mid(a, b)), T(mid(KY0, Df))), "transport", name, z_base=KZ0)
    P.place("key_arm", f"transport.{id}_arm", V(mid(c, d)), 73.5, FLOOR, parent=f"transport.{id}")
P.place("rocker", "side.rocker_bar", 0, T(PIV_Y), L(RZ), face="left", parent="side.bracket")
# the rocker is as high as the whole wall: the studio takes no such control, so it is a case piece with its motion in the piece
P.place(
    "hinge_bracket",
    "side.bracket",
    0,
    A(STAD_Y, "middle of the stadium"),
    A(STAD_Z, "middle of the stadium"),
    face="left",
    parent="body",
)
for i, s in enumerate((-1, 1)):
    P.place(
        "bracket_screw",
        f"side.bracket_screw_{i + 1}",
        0,
        A(STAD_Y + s * SCR, "screw"),
        A(STAD_Z, "screw"),
        face="left",
        parent="side.bracket",
    )
P.place("hinge_pin", "side.hinge_pin", T(PIV_X), T(PIV_Y), Z0 + 0.3, parent="side.bracket")
P.place("key_pin", "side.key_pin", 0, L(KPIN[0]), L(KPIN[1]), face="left", parent="body")
P.place(
    "speaker_floor", "side.speaker", 0, A(mid(SLIT[0], SLIT[1]), "middle of the slit"), L(SLIT[2]), face="left", parent="body"
)
P.put("mode_button", "side.mode", (L(mid(MODE[0], MODE[1])), L(mid(MODE[2], MODE[3]))), "side", "Mode", face="left")
P.put("memo_key", "side.memo", (R(mid(MEMO[0], MEMO[1])), R(mid(MEMO[2], MEMO[3]))), "side", "Memo", face="right")
for i, y in enumerate(USER):
    P.put(
        "user_button", f"side.user_{i + 1}", (R(y), R(UZ)), "side", f"User button, {'rear' if i == 0 else 'front'}", face="right"
    )
P.put("volume_lever", "side.volume", (N(VOL[0]), N(VOL[1])), "side", "Volume", face="rear")
for i, x in enumerate(JACKS):
    P.put(
        "jack_35",
        f"io.jack_{i + 1}",
        (N(x), N(JZ)),
        "sockets",
        f"Socket {i + 1}, 3.5 mm TRRS, input and output",
        face="rear",
        label=str(i + 1),
    )
P.put("usb_c", "io.usb", (N(USB_X), N(USB_Z)), "sockets", "USB-C", face="rear", label="USB")
P.put("jack_635", "io.main", (V(MAIN[0]), V(MAIN[1])), "sockets", "Main output, 6.35 mm", face="front")
P.place(
    "adapter",
    "io.adapter",
    V(MAIN[0]),
    Df,
    V(MAIN[1]),
    face="front",
    parent="io.main",
    note="loose piece, shown plugged in as in the maker's pictures",
)


# ---- 5. printing (true outlines traced on the maker's pictures) -------------------------------------------------------
def sign(key, what, src, colour, face="top", parts=None, **kw):
    O = [[[round(a, 3), round(b, 3)] for a, b in o] for o in (TR[key] if parts is None else [TR[key][i] for i in parts])]
    X, Y = [p[0] for o in O for p in o], [p[1] for o in O for p in o]
    if face == "top":
        kw.setdefault("level", 0.01)
    P.print("printed_icon", [min(X), min(Y), max(X), max(Y)], src, face=face, color=colour, icon=what, outlines=O, **kw)


ENG, WHITE = "#77777a", "#f2f2f0"
sign("tp7", "the words TP-7, light grotesque, 3.1 mm high", "TOP", INK)
sign("ff", "two white triangles, tips to the rear: forward (rocker)", "TOP", WHITE)
sign("rw", "white triangle, tip to the front: back (rocker)", "TOP", WHITE)
sign("rw_r", "white letter R, turned a quarter to the left", "TOP", WHITE, parts=[1])
sign("reel_rate", "the words 96 / 24, turned 45 degrees, on the reel", "TOP", INK)
sign("reel_3", "figure 3, two crossing rings and M in a frame, turned 45 degrees, on the reel", "TOP", INK)
sign("memo_m", "orange box with an open M: the memo key is beside it", "TOP", ORANGE)
sign("rec", "record: orange dot", "TOP", ORANGE)
sign("play", "play: dark triangle", "TOP", INK)
sign("stop", "stop: dark square", "TOP", INK)
c45 = math.cos(rad(45))
for sx, sy in ((1, -1), (-1, 1)):
    pts = [[round(REEL[0] + sx * r * c45, 3), round(REEL[1] + sy * r * c45, 3)] for r in (8.52, 27.64)]
    X, Y = sorted(p[0] for p in pts), sorted(p[1] for p in pts)
    P.print(
        "printed_path",
        [X[0], Y[0], X[1], Y[1]],
        "TOP",
        color=INK,
        points=pts,
        line_mm=0.08,
        level=0.01,
        note="hairline on the reel, turns with it",
    )
for a, b in ((49.50, VU_X[0] - 0.36), (VU_X[0] + 0.36, VU_X[1] - 0.36), (VU_X[1] + 0.36, 59.93)):
    P.print("printed_line", [a, 73.145, b, 73.215], "TOP", color=INK, points=[[a, 73.18], [b, 73.18]], line_mm=0.07, level=0.01)
for i, (key, what) in enumerate((("d1", "1"), ("d2", "2"), ("d3", "3"))):
    X, Y = [p[0] for o in TR[key] for p in o], [p[1] for o in TR[key] for p in o]
    P.text(what, [round(min(X), 2), round(min(Y), 2), round(max(X), 2), round(max(Y), 2)], "REAR", face="rear", color="#121213")
UB = [p for o in TR["usb"] for p in o]
ub = [round(f(p[i] for p in UB), 2) for f, i in ((min, 0), (min, 1), (max, 0), (max, 1))]
P.print("printed_fill", ub, "REAR", face="rear", color="#121213", corner_r=0.56)
P.text("USB", [ub[0] + 0.5, ub[1] + 0.35, ub[2] - 0.5, ub[3] - 0.35], "REAR", face="rear", color="#e6e4e2")
sign("u", "dark box with an open U: user buttons", "RIGHT", "#2b2b2d", "right")
sign("u_up", "small arrow to the rear user button", "RIGHT", ENG, "right")
sign("u_dn", "small arrow to the front user button", "RIGHT", ENG, "right")
for key, what in (
    ("giteki", "engraved Japanese radio mark"),
    ("num", "engraved figures 018-230031"),
    ("num_r", "engraved R in a box"),
    ("weee", "engraved crossed-out bin"),
    ("kc", "engraved Korean KC mark"),
    ("ukca", "engraved UKCA letters in outline"),
    ("ce", "engraved CE letters in outline"),
):
    sign(key, what, "RIGHT", ENG, "right")

# ---- 6. proof and words ----------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json")
for key in ("S_B", "S_A", "S_C", "S_RL", "S_FR"):
    if os.path.exists(f"{P.raw}/work/cam-{key}.json"):
        P.camera_file(
            key,
            f"work/cam-{key}.json",
            note="solved on machined edges only; printed words were not used, they lie up to 0.35 mm off from unit to unit",
        )
P.gaps = [
    "inside: no picture of an opened unit was found. The FCC file Z23025A is known, but its pages show a bot check and were left alone; the links are kept. Wall thickness, depth of the reel opening, reel hub and motor are estimates.",
    "The list gives 96 x 68 x 16 without saying which is which: the maker's pictures show 68 = width (over rocker and side keys) and 96 = depth (over the volume lever). The metal body alone is 62.5 x 90 x 14.99.",
    "Place of printed words: on the shop's sold unit TP-7 lies about 0.35 mm further right than on the maker's pictures. The maker's places are given.",
    "Inner side of the rocker: no picture shows it. Its rest angle is taken as parallel to the wall.",
    "The rocker is placed as a case piece (side.rocker_bar), not as a control: it is as high as the whole side wall and the studio refuses such controls. Its motion is in the piece 'rocker'.",
    "No feet, strap or battery door exist on any picture: the unit lies on its leather pad. In the box: usb cable and adapter (S_SET, S_BOX); the cable was not measured.",
]
P.brief = dict(
    summary="Pocket recorder milled from one block of aluminium, 62.5 x 90 x 15.4 mm (68 x 96 x 16 over all), with a flush motorised reel wheel, three long keys over an open well at the front, a tilting rocker along the left side, a blade-shaped volume knob in the ivory rear edge and an orange leather back. FRONT = edge with rec, play, stop and the 6.35 mm main out; REAR = edge with USB-C, sockets 1 2 3 and the volume lever; LEFT = rocker; RIGHT = memo key.",
    start_from="The TX-6 (teenage-engineering-tx-6) has the same shell size, corner radius, ivory rear insert, leather back and adapter size; proven on this unit's own pictures. Different: back screws, length of the rear bar, metal neck of the adapter, and everything on the top.",
    new_shapes=[
        "flush reel wheel with mirror disc",
        "long keys with a round rear end over an open well",
        "full-height rocker on a hinge with interleaved lugs",
        "blade volume knob on a flush disc",
    ],
)
P.play = [
    "Reel: turns by motor while playing or recording; hold or turn it by hand to stop, scrub and move through menus.",
    "Record, play, stop: the three long keys; the record lamp lights red.",
    "Rocker: rear end = forward, front end = back.",
    "Memo key: hold to record a memo at once.",
    "User buttons and + / -: as set in the guide.",
    "Volume lever: turn.",
    "Mode button: changes the mode (guide).",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
