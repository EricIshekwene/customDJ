"""KORG KAOSS DJ packet. Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder /home/user/raw/korg-kaoss-dj/ (see sources.json) and the measure kit."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "korg-kaoss-dj"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
M, G = "cae87b19e06b1b250fff42e3814de9aa.pdf", "3712d559e956c0edb50a9c9e8b1e1d4e.pdf"
P.source("TOP", M, page=3, title="Owner's manual p.3: top view drawing with 26 numbered parts", tag="drw", tol=0.2)
P.source("REAR_D", M, page=6, title="Owner's manual p.6: rear view drawing (printed upside down)", tag="drw", tol=0.3)
P.source(
    "LEFT_D", M, page=7, title="Owner's manual p.7: left end drawing with USB socket and startup mode switch", tag="drw", tol=0.3
)
P.source("SPEC_M", M, page=11, title="Owner's manual p.11: specifications")
P.source("FUNC", G, page=2, title="Operation guide p.2: what each numbered control does")
P.source(
    "SPEC",
    url="https://www.korg.com/us/products/dj/kaoss_dj/specifications.php",
    title="KORG product page: specifications",
    kind="page",
)
P.source(
    "PRODUCT",
    url="https://www.korg.com/us/products/dj/kaoss_dj/",
    title="KORG product page with its picture gallery",
    kind="page",
)
P.source(
    "S_TOP",
    "sera_korg-kaoss-dj-top-down-xl.jpg",
    title="Serato hardware page: straight from above, 1800 px, all lights on",
    tag="photo",
    tol=0.2,
)
P.source(
    "S_ANGLE",
    "sera_korg-kaoss-dj-top-down-angle-xl.jpg",
    title="Serato hardware page: from the front right above, 1800 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "S_FRONT",
    "sera_korg-kaoss-dj-front-xl.jpg",
    title="Serato hardware page: straight on the front, 1800 px",
    tag="photo",
    tol=0.25,
)
P.source(
    "S_REAR",
    "sera_korg-kaoss-dj-reverse-xl.jpg",
    title="Serato hardware page: straight on the rear, 1800 px",
    tag="photo",
    tol=0.25,
)
P.source(
    "S_RIGHT",
    "sera_korg-kaoss-dj-right-xl.jpg",
    title="Serato hardware page: straight on the right end, 1800 px",
    tag="photo",
    tol=0.15,
)
P.source("S_BLACK", "sera_korg-kaoss-dj-hero-shot-xl.jpg", title="Serato hardware page: from above on black, all lights on")
P.source(
    "K_LEFT",
    "korg_c0b2801b1273cd2adb1f9251d4e1b488_pc.png",
    title="KORG product page: straight on the left end, 1200 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "K_HERO",
    "korg_4ab73b131ed578a0a4c5f2c19c95af1c.jpg",
    title="KORG product page: dark picture from the front left, plugged in",
    tag="photo",
    tol=0.6,
)
P.source(
    "K_PAD",
    "korg_269cc10000337f57e05c7320fceb0d80.jpg",
    title="KORG features page: display, program knob and touchpad from close up",
)
P.source(
    "K_KNOBS",
    "korg_af11c0891a2640031ae88ee4aa8cd23e.jpg",
    title="KORG features page: lit knobs from close up, seen from the rear",
)
P.source(
    "K_USB",
    "korg_bc26e9210cc625320cabb45959f78ef9.jpg",
    title="KORG features page: left rear corner with USB plug and lit light bar",
)
P.source(
    "K_RCA",
    "korg_c4711f3b62f4b852c5b8215b1b2e87af.jpg",
    title="KORG features page: right rear corner, RCA sockets, select switch, mic gain",
)
P.source("K_TOP", "korg_cab5df0f3937eed9d9afc4f8db1db3cf.png", title="KORG product page: straight from above, 1200 px")
P.source(
    "D_ANGLE",
    "djtechtools_korg-dj-controller-main.jpg",
    title="DJ TechTools, NAMM 2015: from the front left, both front sockets",
    tag="photo",
    tol=1.0,
)
P.source(
    "D_PAD",
    "djtechtools_kaoss-pad-dj-controller-namm2015.jpg",
    title="DJ TechTools, NAMM 2015: touchpad, display and Load keys from close up",
)
P.source(
    "D_MIX", "djtechtools_korg-mixer-section-kaoss-dj-controller.jpg", title="DJ TechTools, NAMM 2015: mixer knobs from close up"
)
P.source(
    "D_NEWS",
    url="https://djtechtools.com/2015/01/21/namm-2015-korg-kaoss-dj-controller/",
    title="DJ TechTools news of 21 January 2015",
    kind="page",
)
UNDER = "underside of a used unit"
P.source(
    "U_A",
    "audiofanzine_korg-kaoss-dj-7020967.jpg",
    title=f"Audiofanzine, for sale: {UNDER}, first label, 2048 px",
    tag="photo",
    tol=0.35,
)
P.source(
    "U_B",
    "yimg_i-img1200x1200-17939209815270h3jev238.jpg",
    title=f"Yahoo Auctions Japan: {UNDER}, 1200 px",
    tag="photo",
    tol=0.35,
)
P.source(
    "U_C",
    "yimg_i-img1200x900-17889188163060rchliy1162.jpg",
    title=f"Yahoo Auctions Japan: {UNDER}, 1200 px",
    tag="photo",
    tol=0.35,
)
for k, n, t in (
    ("B_OFF", "01_Korg_Kaoss_DJ_Teaser", "whole unit with its lights off, from the front left, 3007 px"),
    ("B_FRONT", "05_Korg_Kaoss_DJ_Schuss_von_vorn-2048x1205", "from the front, lights off"),
    ("B_REAR", "06_Korg_Kaoss_DJ_Schuss_von_hinten-2048x1205", "from the rear"),
    ("B_IN", "07_Korg_Kaoss_DJ_Details_Inputs-2048x1205", "rear panel from close up: inputs, select switch, Mic Gain knob"),
    ("B_OUT", "08_Korg_Kaoss_DJ_Detail_Outputs-2048x1205", "right end from close up: outputs and light bar, off"),
    ("B_USB", "09_Korg_Kaoss_DJ_Details_USB-2048x1204", "left end from close up: USB and startup switch"),
    ("B_SL_A", "10_Korg_Kaoss_DJ_RibbonController-links-2048x1205", "left touch slider and its keys from close up, off"),
    ("B_SL_B", "11_Korg_Kaoss_DJ_RibbonController-rechts-2048x1205", "right touch slider and its keys from close up, off"),
    ("B_EQ", "12_Korg_Kaoss_DJ_Detail_EQ-2048x1205", "knobs, display, Load, Tap and Hold keys from close up, off"),
    ("B_KEYS", "13_Korg_Kaoss_DJ_Details_Transportbuttons-2048x1205", "square keys and pitch cap from close up, off"),
    ("B_HOLD", "15_Korg_Kaoss_DJ_Hold_leuchtet-2048x1205", "Hold key lit"),
    ("B_LIT", "16_Korg_Kaoss_DJ_alle_Lampen_an-2048x1205", "all lamps on, from above"),
):
    P.source(k, f"bonedo_{n}.jpg", title=f"Bonedo test of a real unit: {t}", tag="photo", tol=0.5)
T, R, L = P.drawing("work/top.json", "TOP"), P.drawing("work/rear.json", "REAR_D"), P.drawing("work/left.json", "LEFT_D")

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
# Every height counts from the top face. The drawings put that face at 28.4, the straight pictures at 27.7 (ends) to 28.1 (middle).
F0 = 28.0
for q, top in ((R, 28.38), (L, 28.4)):  # the drawn heights above the feet keep their distance from the top face
    for f in q.F.values():
        if f["y1"] > 2.5:
            for k in ("y", "y0", "y1"):
                f[k] = f[k] + F0 - top
            if f.get("pts"):
                f["pts"] = [[a, b + F0 - top] for a, b in f["pts"]]
HOW_F = "case 26.1 on three straight pictures plus the 1.9 mm foot of the drawing; the manual draws 28.4, the pictures alone give 27.7 at the ends and 28.1 in the middle"
W, D, H = pub(307, "SPEC"), pub(158, "SPEC"), photo(F0, "S_FRONT+S_REAR+S_RIGHT", HOW_F, 0.4)
FOOT = L["F37"].h
CX, CY = float(W) / 2, float(D) / 2
P.identity = dict(
    brand="KORG",
    model="KAOSS DJ",
    maker="KORG Inc.",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2015, "D_NEWS", "shown on 21 January 2015 at NAMM; the manual is (c) 2014", 1),
    status="discontinued",
    naming='Show as "in the style of a compact 2-channel DJ controller with a touchpad"; never as the maker\'s product.',
    colours=["black"],
)
KNOB_TOP = photo(13.0, "S_FRONT+S_REAR+S_RIGHT", "flat top of eleven knobs in three solved pictures", 0.15)
RIB = photo(0.4, "S_FRONT+S_REAR", "pointer rib above the flat top", 0.1)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(4.0, "TOP", "front corners of the cover, F2"),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(42, "SPEC", "desk to the pointer of a knob"),
        weight_kg=pub(0.73, "SPEC", "the owner's manual says 0.75"),
    ),
    measured=dict(
        overall_height_mm=H + KNOB_TOP + RIB,
        outer_corner_front_mm=drw(8.0, "TOP", "outer outline"),
        outer_corner_rear_mm=drw(2.0, "TOP", "outer outline"),
        top_face_ends_mm=photo(27.7, "S_FRONT+S_REAR+S_RIGHT", "face at the ends of the unit", 0.15),
        top_face_middle_mm=photo(
            28.1, "S_FRONT+S_ANGLE", "face in the middle: the cover is slightly crowned from left to right", 0.3
        ),
        layers=[
            dict(what="feet", z0=0.0, z1=1.9),
            dict(what="lower case, curved underside", z0=1.9, z1=9.65),
            dict(what="lower case, walls", z0=9.65, z1=20.5),
            dict(what="lower case, rim", z0=20.5, z1=22.0),
            dict(what="light bars at the ends, black strip at the front, lip of the cover at the rear", z0=22.0, z1=25.0),
            dict(what="top cover", z0=25.0, z1=28.0),
        ],
    ),
    feet=dict(count=4, dia_mm=16.0, centres_mm=[[48.6, 26.4], [258.3, 26.3], [39.7, 127.7], [267.45, 127.7]]),
    engine=dict(
        body_color="#343436",
        face_color="#343436",
        top_color="#2c2c2e",
        legend_color="#e4e5e8",
        legend_dim_color="#151516",
        top_roughness=0.55,
        top_metalness=0.0,
        profile_yz=[
            [0.8, 20.5],
            [1.5, 9.9],
            [4.3, 7.0],
            [9.4, 3.8],
            [18.7, 1.9],
            [134, 1.9],
            [145, 3.8],
            [150, 7.0],
            [153, 9.9],
            [153.7, 18.4],
            [158, 20.6],
            [158, 25],
            [154, 25],
            [154, 28],
            [6, 28],
            [1.8, 26.3],
            [0, 22],
        ],
    ),
    note="The top is level (left end drawing and three straight pictures).",
)
P.materials = [
    dict(part="top cover", material="ABS (est)", finish="fine matt texture", color="#2c2c2e", src="S_TOP"),
    dict(
        part="lower case",
        material="ABS (est)",
        finish="matt texture, a little coarser than the cover",
        color="#343436",
        src="S_RIGHT",
    ),
    dict(
        part="light bars",
        material="clear acrylic (est)",
        finish="clear upper half, frosted lower half",
        color="#c9cbc4",
        src="S_RIGHT",
    ),
    dict(part="touch surfaces", material="textured film or ABS (est)", finish="coarse grain, matt", color="#3c3c3e", src="S_TOP"),
]
P.specs = dict(
    power="USB bus, 500 mA or less",
    audio="24 bit, 44.1 and 48 kHz",
    weight_kg=pub(0.73, "SPEC", "the owner's manual says 0.75"),
    wheels="two touch wheels: flat touch surfaces, nothing turns",
    pads="one KAOSS touchpad, two touch sliders",
    modes="controller or standalone, chosen with the switch on the left end when it is plugged in",
    included="USB cable, owner's manual",
)
P.io = [
    dict(panel="left", what="USB type B", count=1),
    dict(panel="left", what="startup mode slide switch", count=1),
    dict(panel="right", what="Out L/R, RCA", count=2),
    dict(panel="rear", what="In B L/R, RCA", count=2),
    dict(panel="rear", what="In A L/R, RCA", count=2),
    dict(panel="rear", what="Input A Select slide switch, line or mic", count=1),
    dict(panel="rear", what="Mic Gain knob", count=1),
    dict(panel="rear", what="security lock slot", count=1),
    dict(panel="front", what="headphones, 6.35 mm stereo jack", count=1),
    dict(panel="front", what="mic, 6.35 mm mono jack", count=1),
]
P.check("overall height, desk to knob pointer (pictures)", float(H + KNOB_TOP + RIB), 42, "SPEC", 2)
P.check("depth of the top drawing when it is scaled by its width", 158.0, 158, "SPEC", 0.5)
P.check("height of the top face: left end drawing against rear drawing", 28.4, 28.38, "REAR_D", 0.5)
P.check("overall width on the Serato top picture, camera solved from printed words", 307.2, 307, "S_TOP", 0.5)
P.check("overall depth on the Serato top picture, camera solved from printed words", 158.55, 158, "S_TOP", 0.6)

# ---- 3. case pieces --------------------------------------------------------------------------------------------------------
ph = lambda v, src, how, tol=0.25: photo(v, src, how, tol)
mir = lambda half: half + [[-a, b] for a, b in half[::-1]]


def arc(cx, cy, r, a0, a1, n=8):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def yz(points, x0, x1, **k):
    """an outline seen from the end [y, height above the desk], pulled from x0 to x1 (unit places), for a piece placed at the middle"""
    return dict(
        pts=[[round(a - CY, 3), b] for a, b in points], d=round(x1 - x0, 3), turn=90, at=[round((x0 + x1) / 2 - CX, 3), 0, 0], **k
    )


def xz(points, y0, y1, **k):
    return dict(pts=[[round(a - CX, 3), b] for a, b in points], d=round(y1 - y0, 3), at=[0, round((y0 + y1) / 2 - CY, 3), 0], **k)


def block(x0, x1, y0, y1, z0, z1, **k):
    return dict(
        box=[round(x1 - x0, 3), round(y1 - y0, 3), round(z1 - z0, 3)],
        at=[round((x0 + x1) / 2 - CX, 3), round((y0 + y1) / 2 - CY, 3), z0],
        **k,
    )


INSET = [
    [20.0, 1.9],
    [15.1, 3.0],
    [12.8, 3.8],
    [11.1, 4.6],
    [9.7, 5.4],
    [8.6, 6.2],
    [7.6, 7.0],
    [6.8, 7.75],
    [6.0, 8.55],
    [5.2, 9.3],
    [4.75, 9.85],
    [4.2, 18.4],
    [3.4, 19.4],
    [2.4, 19.95],
    [1.2, 20.3],
    [0.3, 20.5],
    [0, 20.7],
    [0, 21.8],
    [0.2, 22.0],
]
REARWALL = [
    [18.7, 1.9],
    [11.6, 3.0],
    [9.3, 3.8],
    [7.6, 4.6],
    [6.3, 5.4],
    [5.2, 6.2],
    [4.2, 7.0],
    [3.3, 7.75],
    [2.5, 8.55],
    [1.9, 9.3],
    [1.5, 10.0],
    [0.8, 20.3],
    [0.3, 20.7],
    [0.3, 22.0],
]
PLAN = (
    [[8, 158]]
    + arc(8, 150, 8, 90, 180)[1:]
    + [[0, 28.26], [1.72, 26.62], [2.5, 25], [2.5, 11], [1.72, 9.37], [0, 7.76]]
    + arc(2, 2, 2, 180, 270, 4)
    + arc(305, 2, 2, 270, 360, 4)
    + arc(299, 150, 8, 0, 90)
)
LPOD = (
    [[9.2, 21.5], [9.6, 12.0]]
    + arc(12.9, 10.1, 3.0, 180, 270, 6)[1:]
    + arc(37.1, 10.1, 3.0, 270, 360, 6)
    + [[40.3, 12.0], [40.7, 21.5]]
)
RPOD = (
    [[7.9, 21.9], [8.1, 16.0]]
    + arc(14.3, 15.4, 6.0, 180, 270, 8)
    + arc(32.0, 15.4, 6.0, 270, 360, 8)
    + [[38.2, 16.0], [38.4, 21.9]]
)
ROPEN = [[9.6, 30], [9.6, 16.7]] + arc(15.1, 16.7, 5.5, 180, 270, 8)[1:] + arc(31.1, 16.7, 5.5, 270, 360, 8) + [[36.6, 30]]
JX = (99.5, 207.5)
JZ = 15.4
SCREWS = [  # name, x, y, lower face of the head above the desk
    ("front_left", 28.25, 141.6, 7.6),
    ("front_mid_left", 111.6, 141.6, 4.1),
    ("front_mid_right", 195.2, 141.6, 4.1),
    ("front_right", 278.75, 141.6, 7.6),
    ("rear_left", 25.1, 14.5, 4.1),
    ("rear_mid", 153.5, 14.4, 4.1),
    ("rear_right", 279.45, 14.2, 4.1),
    ("left", 19.9, 85.6, 6.9),
    ("right", 287.3, 85.4, 6.9),
]
HEAD = 1.8
SHELL = dict(inset=INSET, w=307, d=198, r=8, at=[0, -20, 0])
boss = lambda x: xz([[x - 7.1, 21.5]] + arc(x, JZ, 7.1, 180, 360, 14) + [[x + 7.1, 21.5]], 148, 157.35)
DARK = "#111112"
HX, HY = round(153.45 - CX, 3), round(101.65 - CY, 3)
CASE = (
    [
        dict(
            SHELL,
            within=[
                yz(REARWALL + [[170, 22.0], [170, 1.9]], -2, 309),
                dict(xy=[[round(a - CX, 3), round(b - CY, 3)] for a, b in PLAN], h=40),
            ],
        ),
        dict(inset=[[16, 4.8], [11, 6.8], [8, 9.6], [7.4, 23]], w=307, d=158, r=9, cut=True, colour=DARK),
        block(168.5, 279.7, 7.0, 10.5, 6.2, 21.9),
        yz([[-2, 6.9], [4.3, 6.95], [8, 8.0], [8, 30], [-2, 30]], 171.4, 276.8, cut=True),
        yz(LPOD, 2.95, 10),
        block(1, 12, 11.85, 24.15, 10.2, 21.05, cut=True, colour=DARK),
        block(1, 4.4, 29.6, 38.7, 9.3, 20.4, cut=True),
        block(1, 9, 30.7, 37.8, 10.9, 15.1, cut=True, colour=DARK),
        yz(RPOD, 298, 306.2),
        yz(ROPEN, 290, 310, cut=True, colour=DARK),
    ]
    + [boss(x) for x in JX]
    + [block(x - 6.45, x + 6.45, 154.2, 160, 15.8, 23, cut=True) for x in JX]
    + [dict(cyl=[10.9, 14], at=[x - CX, 146 - CY, JZ], axis=[0, 1, 0], cut=True, colour=DARK) for x in JX]
    + [
        dict(
            cyl=[11, 20.0],
            at=[round(x - CX, 3), round(y - CY, 3), 1.9],
            within=[SHELL, yz(REARWALL + [[170, 22.0], [170, 1.9]], -2, 309)],
        )
        for _, x, y, _ in SCREWS
    ]
    + [
        dict(cyl=[7.45, round(z + HEAD, 2)], at=[round(x - CX, 3), round(y - CY, 3), 0], cut=True, colour=DARK)
        for _, x, y, z in SCREWS
    ]
    + [
        dict(rz=[[0, 1.9], [14.4, 1.9], [10.0, 20.3], [0, 20.3]], at=[HX, HY, 0]),
        dict(
            rz=[[0, -1], [13.1, -1], [13.1, 1.9], [12.45, 2.15], [12.1, 2.8], [7.65, 18.1], [0, 18.1]],
            at=[HX, HY, 0],
            cut=True,
            colour="#1d1d1e",
        ),
    ]
    + [block(36.9, 40.1, -1, 6, 11.75, 18.85, cut=True, colour=DARK), block(36.35, 40.65, -1, 1.35, 18.85, 23, cut=True)]
)
P.part(
    "bottom_case",
    "Lower case",
    "chassis",
    dict(w=W, d=D, h=ph(20.1, "S_FRONT+S_REAR+S_RIGHT", "underside 1.9 to rim 22.0 above the desk", 0.3)),
    dims=dict(
        wall_inset_top=ph(4.2, "S_FRONT+S_RIGHT", "front and end walls below the rim", 0.3),
        wall_inset_bottom=ph(4.75, "S_FRONT+S_RIGHT", "front and end walls at their lower edge: 3.6 degrees of draft", 0.3),
        wall_bottom_edge_z=ph(9.65, "S_FRONT+S_REAR+S_RIGHT", "where the wall turns into the curved underside, above the desk"),
        rear_wall_y_top=ph(0.8, "S_RIGHT+K_LEFT", "rear wall below the rim; the drawing has it upright at 0", 0.3),
        rear_wall_y_bottom=ph(1.5, "S_RIGHT+K_LEFT", "rear wall at its lower edge", 0.3),
        rim_z0=ph(20.5, "S_FRONT+S_RIGHT", "rim all round, above the desk"),
        rim_z1=ph(22.0, "S_FRONT+S_RIGHT", "rim all round, above the desk"),
        underside_flat_inset_front=ph(20, "S_RIGHT", "where the underside gets flat", 2),
        left_pod_y0=L["F9"].x0,
        left_pod_y1=L["F9"].x1,
        left_pod_bottom_z=ph(7.1, "K_LEFT+LEFT_D", "raised field round USB and switch", 0.4),
        left_pod_face_x=drw(2.95, "REAR_D", "F9: 2.6 at the top, 3.2 at the bottom", 0.3),
        switch_recess_y0=L["F10"].x0,
        switch_recess_y1=L["F14"].x1,
        switch_recess_depth=est(1.4, "shading of the recess on the straight left picture", 0.7),
        right_pod_y0=ph(8.1, "S_RIGHT", "raised frame round the two output sockets, outer edge"),
        right_pod_y1=ph(38.2, "S_RIGHT", "raised frame, outer edge"),
        right_pod_bottom_z=ph(9.4, "S_RIGHT", "raised frame, outer edge"),
        right_pod_face_x=drw(306.2, "REAR_D", "F8: 306.5 at the top, 306.1 at the bottom", 0.3),
        right_opening_w=ph(27.0, "S_RIGHT", "opening in the frame, y 9.6 to 36.6"),
        right_opening_bottom_z=ph(11.15, "S_RIGHT", "lower edge of the opening"),
        right_opening_corner_r=ph(5.5, "S_RIGHT", "lower corners of the opening", 0.5),
        rear_field_x0=ph(171.4, "S_REAR", "sunk field with the inputs", 0.3),
        rear_field_x1=ph(276.8, "S_REAR+REAR_D", "sunk field with the inputs", 0.3),
        rear_field_bottom_z=ph(6.95, "S_REAR", "front edge of its sloping floor"),
        rear_field_depth=ph(8.0, "S_REAR+K_RCA", "the printed panel lies this far in from the rear edge", 0.8),
        front_boss_r=ph(7.1, "S_FRONT", "round boss under each jack, its foot is 8.3"),
        front_boss_face_y=drw(157.35, "LEFT_D", "F15 at the height of the jack", 0.3),
        jack_hole_dia=ph(10.9, "S_FRONT", "dark ring round the gold bush", 0.3),
        screw_recess_dia=ph(
            7.45, "U_A+U_B+U_C", "nine round recesses in the underside; 7.5 on the straight front and rear pictures", 0.2
        ),
        screw_head_depth_shallow=ph(
            1.5,
            "U_A+U_B+U_C",
            "head behind the mouth of its recess: three at the rear, two at the front middle; from the shift between two pictures",
            0.8,
        ),
        screw_head_depth_deep=ph(5.0, "U_A+U_B+U_C", "head behind the mouth: the two front corners and both ends", 1.5),
        hollow_mouth_dia=ph(
            24.2, "U_A+U_B+U_C", "round hollow in the middle of the underside, its lip is rounded about 1 mm", 0.3
        ),
        hollow_floor_dia=ph(15.3, "U_A+U_B+U_C", "flat floor of the hollow", 0.4),
        hollow_floor_z=ph(18.1, "U_A+U_B+U_C", "floor above the desk: 16.2 deep, solved with three pictures", 0.45),
        hollow_x=ph(153.45, "U_A+U_B+U_C", "centre", 0.2),
        hollow_y=ph(101.65, "U_A+U_B+U_C", "centre: it lies under the touchpad", 0.2),
        lock_slot_w=ph(3.15, "S_REAR", "slot; a 4.3 mm wide shallow groove runs from it up to the seam"),
        wall=est(2.5, "usual wall of a moulded case, not visible", 1),
    ),
    profile=dict(
        kind="solids",
        solids=CASE,
        base="desk; x from the middle of the unit, y from its middle toward the player",
        c="photo",
        src="S_FRONT+S_REAR+S_RIGHT+K_LEFT",
        tol=0.35,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#343436",
    finish="matt, fine sand texture",
    detail=[
        "A tub: walls lean in 3.6 degrees, the underside curves up to them like the bottom of a boat, a thin rim stands out all round at the top.",
        "Left end: a raised field (1.3 mm proud, lower corners rounded 3 mm) holds the USB socket and the startup switch in a sunk bay.",
        "Right end: a raised frame 1.4 mm wide with an open window for the two RCA outputs; the light bar crosses the window.",
        "Rear: a sunk field 105.4 mm wide and 8 mm deep with the printed input panel; its floor slopes up to the panel. The lock slot stands alone at the left end of the unit.",
        "Front: two U-shaped bosses round the 6.35 mm jacks.",
        "The rim is missing over the USB socket (y 7.8 to 28.3), where the light bar is set back 2.5 mm.",
        "Underside: plain and flat in the middle, no vents, no ribs. Four round feet, nine sunk screws, one round hollow 16 mm deep with a leaning wall in the middle, one rating label.",
        "The curved front, rear and end parts of the underside meet in clean mitres at the four corners.",
    ],
    refs=[
        ("LEFT_D", "end outline, USB field and switch bay"),
        ("REAR_D", "front-to-back outline, input field"),
        ("S_FRONT", "front wall and bosses"),
        ("S_RIGHT", "right end with its window"),
        ("K_LEFT", "left end"),
        ("S_REAR", "rear wall"),
        ("U_A", "underside straight on"),
        ("U_B", "underside at an angle"),
        ("U_C", "underside of another unit"),
        ("B_FRONT", "front wall of a real unit"),
        ("B_IN", "input field of a real unit"),
    ],
    build=[
        "Start from the rounded box in `profile.solids` (its sides move in by [inset, height]) and cut it with the rear wall outline and the plan outline.",
        "Hollow it (wall 2.5 mm, estimate).",
        "Add the raised field left, the raised frame right and the two jack bosses, then cut the openings.",
        "Sink the input field 8 mm into the rear wall.",
        "Cut nine 7.45 mm screw recesses into the underside and the round hollow: 24.2 mm at the mouth, 15.3 mm at its floor, 16.2 mm deep.",
    ],
    unknown=["wall thickness", "what the hollow in the underside is for"],
)
CIN = [225.36, 239.35, 255.34, 269.33]
COVER = (
    [[0, 0]]
    + [[a, b] for a, b in arc(6, 0, 6, 180, 90, 9)[1:]]
    + [[153.4, 6], [153.85, 5.85], [154, 5.4], [154, 3], [2.6, 3], [2.6, 0]]
)
P.part(
    "top_cover",
    "Top cover",
    "plate",
    dict(
        w=T["F2"].w,
        d=T["F2"].h,
        h=ph(6.0, "S_FRONT+S_REAR+S_RIGHT", "3.0 at the front and the ends, 6.0 with the lip at the rear", 0.3),
    ),
    dims=dict(
        edge_h=ph(3.0, "S_FRONT+S_RIGHT", "visible height of the front and end edges", 0.2),
        front_corner_r=drw(4.0, "TOP", "F2"),
        rear_edge_r=drw(
            6.0, "LEFT_D", "F5: the rear edge is one round quarter down to the lower case; the right end picture agrees", 0.3
        ),
        edge_r=drw(0.6, "LEFT_D", "F5: small rounding of the front and end edges", 0.3),
        slot_edge_r=ph(0.25, "S_TOP", "the slots are 3.0 mm wide and look 3.47 wide at the surface", 0.1),
        rca_arch_r=drw(6.5, "REAR_D", "F3: four arches in the rear lip over the inputs, 2.1 mm high"),
        mic_arch_r=ph(7.9, "S_REAR", "fifth arch over the Mic Gain knob, 10.5 mm wide; the drawing leaves it out", 0.5),
        wall=est(2.5, "usual wall of a moulded cover, not visible", 0.8),
    ),
    profile=dict(
        kind="section",
        side=COVER,
        cuts=[dict(cyl=[13.0, 6], at=[round(x - 153.5, 3), -79, -4.26], axis=[0, 1, 0]) for x in CIN]
        + [dict(cyl=[15.8, 6], at=[30.3, -79, -5.6], axis=[0, 1, 0])]
        + [dict(box=[7.1, 8, 3.0], at=[x, -77, 0]) for x in (-146.0, 146.0)],
        base="lower edge of its rear lip, 22.0 above the desk; y from its own rear edge",
        c="drw",
        src="LEFT_D+S_RIGHT",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#2c2c2e",
    finish="fine matt texture",
    detail=[
        "It lies between the light bars: 4 mm in from both ends, 4 mm in from the front, flush at the rear.",
        "The rear edge is rolled down in a 6 mm radius to the seam at 22 mm; four arches over the RCA inputs and a wider one over the Mic Gain knob are cut into that lip, and its ends make room for the light bars.",
        "The hollows of the two touch wheels, the two touch sliders and the touchpad are moulded into it (own pieces here: wheel_hollow, slider_hollow, pad_hollow).",
        "Slightly crowned from left to right on the photographed unit: the middle is 0.4 to 1 mm higher than the ends. Build it flat.",
    ],
    refs=[
        ("TOP", "outline, corner radius and every opening"),
        ("LEFT_D", "rolled rear edge"),
        ("S_TOP", "surface"),
        ("K_RCA", "rolled edge with the arches"),
        ("S_ANGLE", "front edge and hollows"),
    ],
    build=[
        "Plate 299 x 154 x 3 mm with 4 mm front corners.",
        "Roll the rear edge down with a 6 mm radius.",
        "Cut one opening for every control from assembly.json.",
        "Cut the five arches and the two end notches into the rear lip.",
    ],
    unknown=["wall thickness", "screw posts inside"],
)


def bar(side):
    """clear light bar round one end, seen from above, places counted from the middle of its box"""
    pts = [[10.53, 0]] + arc(2, 2, 2, 270, 180, 4)
    pts += (
        [
            [0, 7.76],
            [0.19, 8.15],
            [1.72, 9.37],
            [2.3, 10.1],
            [2.5, 11],
            [2.5, 25],
            [2.3, 25.9],
            [1.72, 26.62],
            [0.19, 27.87],
            [0, 28.26],
        ]
        if side == "l"
        else []
    )
    pts += arc(8, 150, 8, 180, 90) + [[19, 158], [19, 154]] + arc(8, 150, 4, 90, 180) + [[4, 2.8], [10.53, 2.8]]
    return [[round(a - 9.5, 3) if side == "l" else round(9.5 - a, 3), round(b - CY, 3)] for a, b in pts]


ACRYL = dict(
    material="clear acrylic (est)",
    colour="#c9cbc4",
    finish="polished clear upper half, frosted lower half; milky white when off",
    light=dict(
        colour="#5a6bff",
        where="the whole bar glows: blue-white at the front, violet toward the rear; it is the level meter",
        count=8,
    ),
)
OFFBAR = "Off, it is clear with a greenish grey frosted band below; eight LEDs with white posts show through the clear half, 11.9 mm apart. The third from the rear looks yellow-green, the others amber."
for s, nm, x0 in (("l", "left", 0.0), ("r", "right", 288.0)):
    P.part(
        f"light_bar_{nm}",
        f"Light bar, {nm} end",
        "strip",
        dict(
            w=drw(19.0, "TOP", "F0, F1: seam to the front strip" if s == "l" else "F1: seam to the front strip"),
            d=D,
            h=ph(3.0, "S_RIGHT+S_FRONT", "22.0 to 25.0 above the desk", 0.15),
        ),
        dims=dict(
            width_at_the_end=drw(4.0, "TOP", "between the outer edge and the cover"),
            outer_corner_front_r=drw(8.0, "TOP", "outer outline"),
            outer_corner_rear_r=drw(2.0, "TOP", "outer outline"),
            rear_end_w=R["F10"].w,
            frosted_h=ph(1.65, "S_RIGHT", "lower band", 0.2),
            **(
                dict(
                    notch_depth=drw(2.5, "TOP", "set back over the USB plug"),
                    notch_y0=drw(7.76, "TOP", "notch, rear end"),
                    notch_y1=drw(28.26, "TOP", "notch, front end"),
                )
                if s == "l"
                else dict(
                    arch_w=ph(9.2, "S_RIGHT", "two arches over the RCA outputs, top 0.9 mm below its upper face", 0.3),
                    flap_bottom_z=ph(17.6, "S_RIGHT", "a clear flap goes down between and beside the two sockets", 0.3),
                )
            ),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(xy=bar(s), h=1.65, colour="#c3c6bc", alpha=0.85),
                dict(xy=bar(s), h=1.35, at=[0, 0, 1.65], colour="#d6d8da", alpha=0.32),
            ],
            base="its underside, 22.0 above the desk",
            c="drw",
            src="TOP+S_RIGHT",
            tol=0.25,
        ),
        look=dict(type="led_meter", style="side light bar", light="#5a6bff", leds=dict(count=8, pitch=11.9)),
        detail=[
            "Runs along the whole end, round both corners: 19 mm along the front, 10.5 mm along the rear.",
            OFFBAR,
            "Its ends lean a little; a 0.3 mm thin clear foot runs on for 3.5 mm at the front and 1.2 mm at the rear.",
            (
                "Over the USB socket it steps back 2.5 mm so that the plug fits."
                if s == "l"
                else "Over the outputs it has two arches and a clear flap between the sockets."
            ),
        ],
        refs=[
            ("TOP", "outline from above"),
            ("S_RIGHT" if s == "r" else "K_LEFT", "straight on"),
            ("K_USB" if s == "l" else "K_RCA", "corner from close up"),
            ("K_HERO", "lit"),
            ("S_ANGLE", "front corner"),
        ],
        build=[
            "Extrude the plan outline 3 mm.",
            "Frost the lower 1.65 mm.",
            "Polish the rest and put the LEDs behind it.",
            "Light it from inside, blue-white at the front to violet at the rear.",
        ],
        unknown=["how far it goes in under the cover"],
        **ACRYL,
    )
P.part(
    "bar_led",
    "LED of a light bar with its two white posts",
    "led",
    dict(
        w=ph(3.9, "S_RIGHT", "from post to post", 0.3),
        d=ph(1.4, "S_RIGHT", "posts", 0.3),
        h=est(0.8, "small surface-mount LED, only its front can be seen", 0.4),
    ),
    look=dict(type="led", light="#5a6bff"),
    dims=dict(
        led_w=ph(1.4, "S_RIGHT", "amber face", 0.3), pitch=ph(11.9, "S_RIGHT+K_LEFT", "mean of seven steps on both ends", 0.1)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[1.4, 0.8, 0.5], colour="#d8a878"),
            dict(box=[0.8, 1.4, 0.6], at=[-1.55, 0, 0], colour="#f0f0ee"),
            dict(box=[0.8, 1.4, 0.6], at=[1.55, 0, 0], colour="#f0f0ee"),
        ],
        base="the board behind it",
        c="photo",
        src="S_RIGHT",
        tol=0.3,
    ),
    material="LED on a small board, white plastic posts",
    colour="#d8a878",
    finish="amber phosphor when off",
    light=dict(colour="#5a6bff", where="shines into the light bar"),
    refs=[("S_RIGHT", "eight LEDs behind the clear half"), ("K_LEFT", "eight LEDs at the left end"), ("K_HERO", "lit")],
    build=["Small amber chip between two white posts, behind the clear half of the bar."],
    unknown=["size of the board"],
)
P.part(
    "front_strip",
    "Front strip with two tabs",
    "strip",
    dict(
        w=drw(269.0, "TOP", "F0 to F1"),
        d=drw(4.0, "TOP", "F2 to the front edge"),
        h=ph(9.1, "S_FRONT", "3.0 high, 9.1 with the tabs over the jacks", 0.3),
    ),
    dims=dict(
        strip_h=ph(3.0, "S_FRONT", "22.0 to 25.0 above the desk", 0.15),
        tab_w=ph(12.6, "S_FRONT", "tab over each jack", 0.3),
        tab_h=ph(6.1, "S_FRONT", "below the strip", 0.3),
        tab_arch_r=ph(5.86, "S_FRONT", "round cut-out for the jack", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[269, 4, 3], at=[0, 0, 6.1])]
        + [dict(box=[12.6, 2.4, 6.1], at=[x - CX, 0.35, 0]) for x in JX]
        + [dict(cyl=[11.72, 12], at=[x - CX, -6, -0.5], axis=[0, 1, 0], cut=True) for x in JX],
        base="lower edge of the tabs, 15.9 above the desk",
        c="photo",
        src="S_FRONT+TOP",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#2f2f30",
    finish="matt, like the cover",
    detail=[
        "Black strip between the two light bars, in one line with them; a fine light gap separates it from the cover above.",
        "Over each jack a tab goes down and closes the upper half of the round jack hole.",
    ],
    refs=[("S_FRONT", "straight on, with both tabs"), ("TOP", "seams at x 19 and 288"), ("S_ANGLE", "front edge")],
    build=["Bar 269 x 4 x 3 mm.", "Add two tabs and cut the half-round for each jack."],
    unknown=["whether it is one piece with the cover"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        dia=ph(16.0, "U_A+U_B+U_C", "round; 15.95 to 16.0 wide on the drawings, 15.7 to 15.9 on the straight pictures", 0.2),
        h=FOOT,
    ),
    look=dict(type="foot"),
    dims=dict(height_on_pictures=ph(1.65, "S_FRONT+S_REAR+S_RIGHT", "foot under the standing unit", 0.1)),
    material="rubber (est)",
    colour="#2c2b29",
    finish="matt",
    detail=[
        "Round disc with a sharp edge, flat lower face, a little coarser than the case.",
        "The front pair stands 9 mm further out than the rear pair.",
    ],
    refs=[
        ("U_A", "all four straight on"),
        ("U_B", "at an angle"),
        ("LEFT_D", "two feet, F37 and F38"),
        ("S_FRONT", "front feet"),
        ("S_RIGHT", "both rows"),
        ("S_REAR", "rear feet"),
    ],
    build=["Flat disc with a 0.3 mm edge."],
    unknown=["whether it is glued or let in"],
)

P.part(
    "bottom_screw",
    "Case screw in the underside",
    "screw",
    dict(dia=ph(5.5, "U_A+U_B", "round head", 0.4), h=est(HEAD, "usual height of a pan head of this width", 0.4)),
    look=dict(type="screw"),
    dims=dict(
        cross_w=ph(3.1, "U_A+U_B", "cross recess from tip to tip", 0.3), cross_arm_w=ph(0.65, "U_A+U_B", "arm of the cross", 0.15)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.75, 0], [2.75, 0.9], [2.3, 1.55], [1.5, HEAD], [0, HEAD]], metal=True, colour="#3a3a3c"),
            dict(box=[3.1, 0.65, 2], at=[0, 0, 0.7], cut=True, colour="#101011"),
            dict(box=[0.65, 3.1, 2], at=[0, 0, 0.7], cut=True, colour="#101011"),
        ],
        base="floor of its recess: the head points out of the underside",
        c="photo",
        src="U_A+U_B",
        tol=0.4,
    ),
    material="steel, dark plated (est)",
    colour="#3a3a3c",
    finish="dull dark metal",
    detail=["Self-tapping screw with a round head and a cross recess (Phillips)."],
    refs=[("U_A", "rear three from close enough to see the cross"), ("U_B", "at an angle"), ("U_C", "another unit")],
    build=["Low round head 5.5 mm wide with a cross recess, deep in its hole."],
    unknown=["thread and length"],
)
LABEL = [112.0, 28.3, 194.8, 50.2]
P.part(
    "rating_label",
    "Rating label on the underside",
    "label",
    dict(
        w=ph(82.8, "U_A", "x 112.0 to 194.8", 0.3),
        d=ph(21.9, "U_A", "y 28.3 to 50.2", 0.3),
        h=est(0.1, "printed film", 0.05),
        corner_r=ph(1.5, "U_A", "corners", 0.3),
    ),
    look=dict(type="label"),
    dims=dict(
        field_x0=ph(110.4, "U_B+U_C", "faint sunk field round the label", 0.5),
        field_x1=ph(195.0, "U_B+U_C", "faint sunk field round the label", 0.5),
        field_y0=ph(28.0, "U_B+U_C", "faint sunk field round the label", 0.5),
        field_y1=ph(51.0, "U_B+U_C", "faint sunk field round the label", 0.5),
        capital_model_mm=ph(2.0, "U_A", "capitals of the model line", 0.15),
        capital_small_mm=ph(1.35, "U_A", "capitals of the FCC lines", 0.15),
        later_label_x0=ph(147.0, "U_B", "a later unit has a shorter label, x 147.0 to 194.9, y 28.1 to 49.5", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[82.8, 21.9, 0.1], r=1.5, colour="#1f1f21")],
        base="underside of the case, it points down",
        c="photo",
        src="U_A",
        tol=0.3,
    ),
    material="printed plastic film",
    colour="#1f1f21",
    finish="matt black with white print",
    detail=[
        "It reads right when you look from below with the rear edge up; x then runs from right to left. All its words and signs are in `bottom_panel` of dossier.json.",
        "White field for the serial number at its low-x rear corner: leave it blank.",
    ],
    refs=[("U_A", "whole label straight on"), ("U_B", "label of another unit"), ("U_C", "label of a third unit")],
    build=["Thin rounded sheet on the underside.", "Print from `bottom_panel`; leave the maker sign and the serial number out."],
)

# ---- 4. touch surfaces -----------------------------------------------------------------------------------------------------
DEEP = ph(4.4, "S_TOP+S_ANGLE", "the same marks in two solved pictures", 0.3)
HOLLOW = dict(material="part of the cover moulding", colour="#2c2c2e", finish="fine matt, the slope shines a little")
PADF = dict(
    material="textured film or moulding (est)",
    colour="#3c3c3e",
    finish="coarse matt grain with a fine silvery sparkle, lighter than the cover",
)
P.part(
    "wheel_hollow",
    "Hollow of a touch wheel (one piece with the cover)",
    "ring",
    dict(
        dia=ph(77.2, "S_TOP+S_ANGLE", "outer edge with its 0.3 mm rounding; the drawing has 75.0", 0.3),
        h=ph(4.4, "S_TOP+S_ANGLE", "from the top face down to the touch surface", 0.3),
    ),
    dims=dict(
        opening_dia=ph(77.2, "S_TOP+S_ANGLE", "outer edge", 0.3),
        inner_dia=ph(71.5, "S_TOP+S_ANGLE", "end of the slope", 0.3),
        slope_depth=ph(2.1, "S_TOP+S_ANGLE", "the slope ends this deep, then the wall goes straight down", 0.3),
        edge_r=ph(0.3, "S_TOP", "rounding of the edge", 0.1),
    ),
    profile=dict(
        kind="revolve",
        rz=[[38.55, 0], [38.55, 4.25], [38.3, 4.4], [35.75, 2.3], [35.75, 0], [38.55, 0]],
        base="level of the touch surface, 4.4 below the top face",
        c="photo",
        src="S_TOP+S_ANGLE",
        tol=0.3,
    ),
    look=dict(type="label"),
    detail=["A sloping ring 2.85 mm wide leads 2.1 mm down, then a straight wall 2.3 mm down to the touch surface."],
    refs=[
        ("S_TOP", "from above"),
        ("S_ANGLE", "slope and wall"),
        ("TOP", "drawn as two circles, 75 and 67 mm"),
        ("K_RCA", "edge of the right wheel"),
    ],
    build=["Turn the ring outline and join it to the cover."],
    **HOLLOW,
)
P.part(
    "touch_wheel",
    "Touch wheel surface",
    "jog",
    dict(
        dia=ph(71.5, "S_TOP+S_ANGLE", "inside the hollow; the drawing has 67.0", 0.3), h=est(0.6, "thickness is not visible", 0.4)
    ),
    dims=dict(depth_below_top=DEEP),
    look=dict(
        type="jog_wheel",
        style="flat touch surface, sunk, does not turn",
        top_finish="satin",
        top_color="#3c3c3e",
        rim_color="#2c2c2e",
        recess_dia=77.2,
    ),
    detail=[
        "Flat and fixed: it is touched, nothing turns. No print, no dimple, no centre mark.",
        "The coarse grain catches the light, so it looks lighter than the cover.",
    ],
    motion=dict(kind="none", note="touch surface"),
    refs=[("S_TOP", "from above"), ("S_ANGLE", "sunk surface"), ("K_HERO", "left wheel, dark"), ("FUNC", "part 19, touch wheel")],
    build=["Flat disc 4.4 mm below the top face with a coarse bump texture."],
    unknown=["whether it is a film or a separate disc"],
    **PADF,
)


def dish(w, d, r, w1, d1, r1, slope, deep):
    """a hollow with sloping sides: block, minus the slope, minus the straight part; heights from the touch surface"""
    i = (w - w1) / 2
    return [
        dict(inset=[[0, 0], [0, round(deep - 0.12, 2)], [0.15, deep]], w=w - 0.1, d=d - 0.1, r=r),
        dict(
            inset=[[round(i, 3), round(deep - slope, 2)], [0.25, round(deep - 0.12, 2)], [0, deep], [0, deep + 1]],
            w=w,
            d=round(d1 + 2 * i, 3),
            r=r,
            cut=True,
        ),
        dict(inset=[[0, -1], [0, round(deep - slope + 0.02, 2)]], w=w1, d=d1, r=r1, cut=True),
    ]


P.part(
    "slider_hollow",
    "Hollow of a touch slider (one piece with the cover)",
    "ring",
    dict(
        w=ph(62.6, "S_TOP+S_ANGLE", "outer edge with its rounding; the drawing has 62.0", 0.3),
        d=ph(20.6, "S_TOP+S_ANGLE", "outer edge; the drawing has 20.0", 0.3),
        h=ph(4.4, "S_TOP+S_ANGLE", "down to the touch surface", 0.3),
        corner_r=ph(10.3, "S_TOP", "half round ends", 0.2),
    ),
    dims=dict(
        opening_w=ph(62.6, "S_TOP+S_ANGLE", "outer edge", 0.3),
        opening_d=ph(20.6, "S_TOP+S_ANGLE", "outer edge", 0.3),
        opening_corner_r=ph(10.3, "S_TOP", "half round ends", 0.2),
        inner_w=ph(55.0, "S_TOP+S_ANGLE", "end of the slope", 0.3),
        inner_d=ph(13.3, "S_TOP+S_ANGLE", "end of the slope", 0.3),
        slope_depth=ph(3.7, "S_TOP+S_ANGLE", "the slope ends this deep", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=dish(62.6, 20.6, 10.3, 55.0, 13.3, 6.65, 3.7, 4.4),
        base="level of the touch surface, 4.4 below the top face",
        c="photo",
        src="S_TOP+S_ANGLE",
        tol=0.3,
    ),
    look=dict(type="label"),
    detail=["Long hollow with half round ends; the sides slope down 3.7 mm over 3.7 mm, then a small step to the touch surface."],
    refs=[("S_TOP", "from above"), ("S_ANGLE", "slope"), ("K_RCA", "right slider from close up"), ("TOP", "F357 and F358")],
    build=["Cut the stadium shape, slope the sides, join it to the cover."],
    **HOLLOW,
)
P.part(
    "touch_slider",
    "Touch slider surface",
    "other",
    dict(
        w=ph(54.0, "S_TOP+S_ANGLE", "inside the hollow; the drawing has 54.0", 0.3),
        d=ph(12.4, "S_TOP+S_ANGLE", "inside the hollow; the drawing has 12.0", 0.3),
        h=est(0.6, "thickness is not visible", 0.4),
        corner_r=ph(6.2, "S_TOP", "half round ends", 0.2),
    ),
    dims=dict(depth_below_top=DEEP, lamp_pitch=T["F25"].x - T["F27"].x),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 0.6]], w=54.0, d=12.4, r=6.2, colour="#3c3c3e")],
        base="its own underside, 5.0 below the top face",
        c="photo",
        src="S_TOP+S_ANGLE",
        tol=0.3,
    ),
    look=dict(type="touch_strip", style="sunk touch slider", light="#ff2a3c", leds=dict(count=3)),
    detail=[
        "Three red lamps shine through three small round windows on its middle line.",
        "One close-up shows a hair-thin line along the middle from lamp to lamp; the straight top picture does not.",
    ],
    light=dict(colour="#ff2a3c", where="three round windows", count=3),
    motion=dict(kind="none", note="touch surface"),
    refs=[
        ("S_TOP", "from above, lamps on"),
        ("B_SL_A", "left slider of a real unit, off"),
        ("B_SL_B", "right slider of a real unit, off"),
        ("K_RCA", "right slider from close up"),
        ("K_USB", "left slider from close up"),
        ("FUNC", "part 13, touch slider"),
    ],
    build=["Flat stadium shape 4.4 mm below the top face with the coarse grain of the wheels.", "Three red windows 2.0 mm wide."],
    **PADF,
)
P.part(
    "pad_hollow",
    "Hollow of the touchpad (one piece with the cover)",
    "ring",
    dict(
        w=ph(65.4, "S_TOP+S_ANGLE", "outer edge; the drawing has 61.0", 0.25),
        d=ph(55.25, "S_TOP+S_ANGLE", "outer edge; the drawing has 51.0", 0.25),
        h=ph(4.3, "S_TOP+S_ANGLE", "down to the touch surface", 0.3),
        corner_r=ph(2.0, "S_TOP", "outer corners", 0.4),
    ),
    dims=dict(
        opening_w=ph(65.4, "S_TOP+S_ANGLE", "outer edge, x 120.7 to 186.1", 0.25),
        opening_d=ph(55.25, "S_TOP+S_ANGLE", "outer edge, y 74.0 to 129.25", 0.25),
        opening_corner_r=ph(2.0, "S_TOP", "outer corners", 0.4),
        inner_w=ph(56.9, "S_TOP+S_ANGLE", "end of the slope, x 124.9 to 181.8", 0.25),
        inner_d=ph(47.25, "S_TOP+S_ANGLE", "end of the slope, y 77.4 to 124.65", 0.25),
        inner_corner_r=ph(1.75, "S_TOP", "corners of the lip", 0.3),
        slope_depth=ph(2.42, "S_TOP+S_ANGLE", "the slope ends this deep, then the wall goes straight down", 0.2),
        slope_w_rear=ph(3.4, "S_TOP+S_ANGLE", "width of the rear slope seen from above", 0.25),
        slope_w_ends=ph(4.25, "S_TOP+S_ANGLE", "width of the two end slopes", 0.25),
        slope_w_front=ph(4.6, "S_TOP+S_ANGLE", "width of the front slope", 0.25),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 4.18], [0.15, 4.3]], w=65.3, d=55.15, r=2.0),
            dict(
                pts=[[-28.5, 1.88], [-32.7, 4.3], [-32.7, 9], [32.6, 9], [32.6, 4.3], [28.4, 1.88]],
                d=80,
                within=dict(
                    side=[[-24.225, 1.88], [-27.625, 4.3], [-27.625, 9], [27.625, 9], [27.625, 4.3], [23.025, 1.88]], w=80
                ),
                cut=True,
            ),
            dict(inset=[[0, -1], [0, 1.9]], w=56.9, d=47.25, r=1.75, at=[-0.05, -0.6, 0], cut=True),
        ],
        base="level of the touch surface, 4.3 below the top face",
        c="photo",
        src="S_TOP+S_ANGLE",
        tol=0.25,
    ),
    look=dict(type="label"),
    detail=[
        "Like a picture frame: four slopes 2.4 mm deep meet in mitres that are slightly rounded, then a straight wall 1.9 mm down to the pad.",
        "The slopes are not equal: 3.4 mm wide at the rear, 4.25 at the ends, 4.6 at the front.",
    ],
    refs=[
        ("S_TOP", "from above, with the mitres"),
        ("S_ANGLE", "slope and wall"),
        ("K_PAD", "corner from close up"),
        ("D_PAD", "whole frame"),
        ("TOP", "F355 and F356"),
    ],
    build=["Cut the opening, slope the four sides 2.4 mm down to the lip, soften the mitres a little, join it to the cover."],
    **HOLLOW,
)
P.part(
    "touchpad",
    "KAOSS touchpad surface",
    "pad",
    dict(
        w=ph(56.9, "S_TOP+S_ANGLE", "inside the frame; the drawing has 53.0", 0.3),
        d=ph(47.25, "S_TOP+S_ANGLE", "inside the frame; the drawing has 43.0", 0.3),
        h=est(0.6, "thickness is not visible", 0.4),
        corner_r=ph(1.75, "S_TOP", "corners", 0.3),
    ),
    dims=dict(depth_below_top=ph(4.3, "S_TOP+S_ANGLE", "the same marks in two solved pictures", 0.3)),
    look=dict(type="touch_strip", style="sunk xy touchpad"),
    detail=["Flat, no print, no lamps; coarse matt grain like the wheels."],
    motion=dict(kind="none", note="touch surface, x and y"),
    refs=[("S_TOP", "from above"), ("K_PAD", "from close up"), ("D_PAD", "from close up, wider"), ("FUNC", "part 10, touchpad")],
    build=["Flat plate 4.3 mm below the top face with a coarse bump texture."],
    **PADF,
)
P.part(
    "slider_lamp",
    "Lamp window in a touch slider",
    "led",
    dict(dia=T["F25"].w, h=est(0.1, "flush with the touch surface", 0.1)),
    dims=dict(depth_below_top=DEEP),
    look=dict(type="led", light="#ff2a3c"),
    material="clear window in the touch surface",
    colour="#5a4346",
    finish="dull reddish grey when off",
    light=dict(colour="#ff2a3c", where="whole window"),
    refs=[("S_TOP", "six lit lamps"), ("K_USB", "middle lamp lit, the others dim"), ("TOP", "F25 to F30")],
    build=["Round red window 2.0 mm wide, flush."],
)

# ---- 5. knobs, keys, caps --------------------------------------------------------------------------------------------------
BODY = [[0, 1.45], [5.425, 1.45], [4.9, 12.45], [4.78, 12.8], [4.45, 13.0], [0, 13.0]]
RIBP = [[0.25, 12.7], [0.25, 13.4], [4.85, 13.4], [5.2, 13.2], [5.32, 12.9], [5.92, 1.05], [5.3, 1.05], [4.6, 12.7]]
KREF = [
    ("REAR_D", "side view of eleven knobs, F71 to F120"),
    ("S_FRONT", "side view"),
    ("K_KNOBS", "lit, from close up"),
    ("B_EQ", "off, from close up"),
    ("B_LIT", "lit, from above"),
    ("D_MIX", "lit, wider"),
    ("S_TOP", "from above"),
]
KDIMS = dict(
    gap_under_skirt=ph(1.0, "S_FRONT+S_REAR", "the skirt ends this far above the face", 0.15),
    body_h=ph(12.0, "S_FRONT+S_REAR+S_RIGHT", "skirt to flat top", 0.15),
    top_edge_r=ph(0.45, "S_FRONT+S_REAR", "rounding of the top edge", 0.15),
    pointer_w=T["F384"].w if "F384" in T.F and T.F["F384"]["w"] < 1.2 else drw(0.9, "TOP", "pointer of every knob"),
    pointer_rises_above_cap=RIB,
    pointer_reach_r=ph(5.95, "S_TOP+S_FRONT", "the rib goes over the edge and down the side", 0.2),
    pointer_bright_len=ph(2.9, "S_TOP", "bright part, from the middle of the cap outward", 0.3),
    clear_ring_h=ph(0.45, "S_FRONT+S_REAR+K_KNOBS", "clear ring at the skirt edge", 0.15),
    hub_dia=ph(8.45, "S_FRONT+S_REAR", "clear hub that shows under the skirt", 0.2),
)
P.part(
    "knob",
    "Rotary knob with lit pointer",
    "knob",
    dict(
        dia=ph(10.85, "S_FRONT+S_REAR+S_RIGHT", "at the skirt; the drawing has 11.0", 0.15),
        h=KNOB_TOP,
        top_dia=ph(9.7, "S_FRONT+S_REAR", "below the rounded edge", 0.15),
    ),
    dims=KDIMS,
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=BODY),
            dict(rz=[[0, 1.0], [5.47, 1.0], [5.47, 1.45], [0, 1.45]], colour="#4456d8", glow=0.25),
            dict(cyl=[8.45, 1.05], colour="#8d92a4", alpha=0.7),
            dict(pts=RIBP, d=0.9, turn=-90, colour="#4456d8", glow=0.35),
            dict(box=[0.92, 2.9, 0.42], at=[0, -1.45, 13.0], colour="#bcd0ff", glow=1.0),
        ],
        base="top face",
        c="photo",
        src="S_FRONT+S_REAR+S_RIGHT",
        tol=0.2,
    ),
    look=dict(type="knob", style="smooth lit pointer", cap_color="#2a2a2c", body_color="#232325", light="#6f86ff"),
    material="black plastic over a clear light guide",
    colour="#252526",
    finish="satin black, smooth, no flutes",
    light=dict(
        colour="#6f86ff",
        where="pointer rib: blue-white on the inner 2.9 mm of the top, blue over the edge and down the side; the thin ring at the skirt edge glows a little",
    ),
    detail=[
        "The pointer is a clear rib 0.9 mm wide that stands 0.4 mm proud, from the middle of the top over the edge and down the side to the skirt; it is the end of a clear light guide.",
        "The same clear piece shows as a 0.45 mm ring round the skirt edge and as a hub under the knob.",
        "Lit, the rib is brightest (blue-white) on the inner 2.9 mm of the top; further out, down the side and in the ring it is a deeper blue. Off, rib and ring look black or clear grey with shining edges.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual potentiometer; no scale is printed", 20)),
    mount="push fit on a shaft (est)",
    refs=KREF,
    build=[
        "Turn the body: 10.85 mm at the skirt, 9.7 mm at the top, 12 mm high, 0.45 mm edge.",
        "Lay the clear rib over the top and the side.",
        "Clear ring under the skirt, clear hub below.",
    ],
    unknown=["shaft bore", "true range of turn"],
)
SINK = 4.95
P.part(
    "encoder_knob",
    "Encoder knob (Browse, Program/value)",
    "encoder",
    dict(
        dia=ph(10.5, "S_FRONT+S_RIGHT+S_TOP", "at the level of the top face: the same moulding as the knobs, sunk 5 mm", 0.2),
        h=ph(8.05, "S_FRONT+S_REAR+S_RIGHT", "flat top above the face", 0.2),
        top_dia=ph(9.7, "S_FRONT", "below the rounded edge", 0.15),
    ),
    dims=dict(
        opening_dia=ph(15.0, "S_TOP+S_ANGLE", "round well at the surface; the drawing has 15.42", 0.2),
        sunk_by=ph(SINK, "S_FRONT+S_REAR+S_TOP", "against the other knobs", 0.3),
        skirt_dia_below=ph(10.85, "S_TOP+S_ANGLE", "skirt, 3.9 mm below the face", 0.3),
        pointer_w=drw(0.9, "TOP", "F370, F374"),
        pointer_rises_above_cap=RIB,
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[r, round(z - SINK, 2)] for r, z in BODY]),
            dict(cyl=[8.45, 5.0], at=[0, 0, round(-SINK - 4 + 0.1, 2)], colour="#0d0d0e"),
            dict(pts=[[a, round(b - SINK, 2)] for a, b in RIBP], d=0.9, turn=-90, colour="#1c1c1e"),
        ],
        base="top face",
        c="photo",
        src="S_FRONT+S_REAR+S_TOP",
        tol=0.25,
    ),
    look=dict(type="encoder", style="smooth pointer", cap_color="#2a2a2c", body_color="#232325", ring_dia=15.0),
    material="black plastic",
    colour="#252526",
    finish="satin black; the pointer rib is black too, its two edges shine",
    detail=[
        "Same shape as the other knobs, but it stands 5 mm deeper in a black round well 15.0 mm wide, and its pointer does not light."
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, note="endless, with steps"),
    refs=[
        ("TOP", "F368 in its well F4"),
        ("REAR_D", "side view, F103"),
        ("K_PAD", "Program knob from close up"),
        ("S_TOP", "from above"),
        ("K_KNOBS", "Browse knob behind the lit ones"),
        ("B_EQ", "both, off"),
    ],
    build=["Use the knob body without light.", "Sink it 5 mm into a 15.0 mm round hole with a dark straight wall."],
    unknown=["steps per turn", "whether it can be pushed"],
)
KEYH = ph(1.47, "S_REAR+S_RIGHT+S_ANGLE", "top above the face, eight square and nine round keys", 0.15)
OFFKEY = "Off, it is a milky translucent grey (#8f9296)."
SIGN = "Letters and signs are opaque white: clearly white on the grey key when it is off, light grey against the glow when it is lit."
KEYMAT = dict(material="translucent silicone or plastic (est)", mount="on a tact switch (est)")
LIT = "#a9bcff"
key_rz = lambda r: [[0, -2.5], [r, -2.5], [r, 0.65], [r - 0.12, 1.05], [r - 0.42, 1.34], [r - 0.8, 1.47], [0, 1.47]]
kmot = lambda: dict(kind="press", axis="z", travel_mm=est(0.5, "small rubber or tact key", 0.3))
P.part(
    "key_round",
    "Round key, white-blue light",
    "button",
    dict(dia=T["F408"].w, h=KEYH),
    dims=dict(opening_dia=T["F407"].w, edge_r=ph(0.8, "S_ANGLE+K_HERO", "soft rounded edge", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=key_rz(4.0), colour="#c4d2ea", glow=0.55)],
        base="top face",
        c="photo",
        src="S_REAR+S_ANGLE",
        tol=0.2,
    ),
    look=dict(type="button", style="round_icon", light=LIT, cap_color="#8f9296", hole_dia=9.0),
    colour="#8f9296",
    finish="satin, milky",
    light=dict(colour=LIT, where="the whole cap glows blue-white, its edge deep blue"),
    detail=[OFFKEY, SIGN],
    motion=kmot(),
    refs=[
        ("TOP", "F407 to F412, F423 to F429"),
        ("S_TOP", "from above, lit"),
        ("K_USB", "Fx and headphone keys lit, mode key off"),
        ("B_SL_A", "left column, off"),
        ("K_HERO", "left column"),
        ("S_ANGLE", "right column"),
    ],
    build=["Low cylinder 8 mm wide in a 9 mm hole, edge rounded 0.8 mm.", "Sign printed white on top."],
    unknown=["material"],
    **KEYMAT,
)
P.part(
    "key_round_blank",
    "Round key without a sign (the three mode keys)",
    "button",
    dict(dia=T["F414"].w, h=KEYH),
    dims=dict(opening_dia=T["F407"].w, edge_r=ph(0.8, "S_ANGLE+K_HERO", "soft rounded edge", 0.2)),
    profile=dict(
        kind="solids", solids=[dict(rz=key_rz(4.0), colour="#8f9296")], base="top face", c="photo", src="S_REAR+S_ANGLE", tol=0.2
    ),
    look=dict(type="button", style="round_icon", cap_color="#8f9296", hole_dia=9.0),
    colour="#8f9296",
    finish="satin, milky",
    detail=[
        "Same moulding as the other round keys, but it never lights: it stays grey on the picture with all lamps on.",
        "No letters, no sign.",
    ],
    motion=kmot(),
    refs=[
        ("B_LIT", "grey although all lamps are on"),
        ("S_TOP", "from above"),
        ("B_SL_A", "left one from close up"),
        ("B_EQ", "touchpad mode key from close up"),
        ("TOP", "F409, F410, F413, F414, F426, F427"),
    ],
    build=["As key_round, grey, without light and without a sign."],
    unknown=["material"],
    same_as="key_round",
    **KEYMAT,
)
P.part(
    "key_round_red",
    "Round key, red light (Tap, Hold)",
    "button",
    dict(dia=T["F418"].w, h=KEYH),
    dims=dict(opening_dia=T["F417"].w, edge_r=ph(0.8, "S_ANGLE+K_HERO", "soft rounded edge", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=key_rz(4.0), colour="#ff6f86", glow=0.6)],
        base="top face",
        c="photo",
        src="S_REAR+S_ANGLE",
        tol=0.2,
    ),
    look=dict(type="button", style="round_icon", light="#ff2f4a", cap_color="#8f9296", hole_dia=9.0),
    colour="#8f9296",
    finish="satin, milky",
    light=dict(colour="#ff2f4a", where="the whole cap glows pink-red, its edge deep red"),
    detail=[OFFKEY, SIGN, "Same moulding as the other round keys."],
    motion=kmot(),
    refs=[
        ("TOP", "F415 to F418"),
        ("S_TOP", "from above, lit red"),
        ("K_PAD", "Tap lit and Hold off, from close up"),
        ("B_EQ", "both keys off, from close up"),
        ("B_HOLD", "Hold lit"),
        ("D_PAD", "both keys"),
    ],
    build=["As key_round, with red light."],
    unknown=["material"],
    **KEYMAT,
)
P.part(
    "key_square",
    "Square key (Shift, play/pause, Sync, Cue)",
    "button",
    dict(w=T["F270"].w, d=T["F270"].h, h=KEYH, corner_r=drw(2.0, "TOP", "F270.r", 0.3)),
    dims=dict(
        opening_w=T["F269"].w,
        opening_d=T["F269"].h,
        opening_corner_r=drw(2.5, "TOP", "F269.r", 0.3),
        edge_r=ph(0.9, "S_ANGLE", "soft rounded edge", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                inset=[[0, -2.5], [0, 0.6], [0.12, 1.0], [0.45, 1.32], [0.9, 1.47]],
                w=10.0,
                d=10.0,
                r=2.2,
                colour="#c4d2ea",
                glow=0.55,
            )
        ],
        base="top face",
        c="photo",
        src="S_REAR+S_ANGLE",
        tol=0.2,
    ),
    look=dict(type="button", style="lit_full", light=LIT, cap_color="#8f9296"),
    colour="#8f9296",
    finish="satin, milky",
    light=dict(colour=LIT, where="the whole cap glows blue-white, its edge deep blue"),
    detail=[
        OFFKEY,
        SIGN,
        "Four in a row at the front of each deck, 14 mm apart.",
        "The play key shows two bars and then a triangle that points right.",
    ],
    motion=kmot(),
    refs=[
        ("TOP", "F263 to F270, F305 to F312"),
        ("S_TOP", "from above, lit"),
        ("B_KEYS", "off, from close up"),
        ("B_LIT", "lit"),
        ("S_ANGLE", "at an angle"),
        ("K_HERO", "left row"),
    ],
    build=["Rounded box 10 x 10 mm in an 11 x 11 mm hole, edge rounded 0.9 mm.", "Word or sign printed white on top."],
    unknown=["material"],
    **KEYMAT,
)
LOADH = ph(0.6, "S_ANGLE", "swept on the solved angled picture", 0.3)
P.part(
    "key_load",
    "Load key",
    "button",
    dict(dia=T["F262"].w, h=LOADH),
    dims=dict(opening_dia=T["F261"].w, edge_r=ph(0.3, "S_TOP+K_PAD", "small edge", 0.15)),
    look=dict(type="button", style="unlit rubber", cap_color="#2f2f31", hole_dia=7.0),
    material="black plastic (est)",
    colour="#2f2f31",
    finish="matt, like the cover; white letter",
    detail=["Small, low, the same colour as the cover, in a black gap 0.5 mm wide. White A or B on it."],
    motion=kmot(),
    refs=[("TOP", "F259 to F262"), ("S_TOP", "from above"), ("D_PAD", "both keys beside the Browse knob"), ("K_PAD", "B key")],
    build=["Low cylinder 6 mm wide in a 7 mm hole.", "White letter on top."],
)
P.part(
    "led",
    "Mode lamp",
    "led",
    dict(dia=T["F33"].w, h=est(0.05, "flush or slightly sunk", 0.3)),
    dims=dict(opening_dia=ph(2.24, "S_TOP", "mouth of the hole; the drawing has 1.96", 0.15)),
    look=dict(type="led", light="#ff2a3c"),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[2.24, 2.0], at=[0, 0, -2.35], colour="#ff4a5c", glow=1.0)],
        base="top face",
        c="photo",
        src="K_RCA",
        tol=0.3,
    ),
    material="clear LED behind a round hole",
    colour="#1b1b1d",
    finish="dark hole when off",
    light=dict(colour="#ff2a3c", where="whole hole"),
    detail=[
        "The clear lens sits a little below the face: on the close-ups the hole looks black when it is off, with a fine light rim.",
        "The Controller lamp is red on the maker's pictures and violet on the picture with all lamps on: it seems to hold a second, blue light (est).",
    ],
    refs=[
        ("TOP", "F24, F31 to F35"),
        ("S_TOP", "six lit lamps"),
        ("B_LIT", "all lamps on"),
        ("B_SL_A", "off, from close up"),
        ("K_USB", "Loop and Hot Cue lamps off"),
        ("K_RCA", "the same holes at the right deck"),
    ],
    build=["Round hole 2.2 mm wide with a red LED 0.3 mm below the face."],
    unknown=["depth of the lens"],
)

# the display: three 7-segment digits; the shapes of one digit come from the drawing, their size and pitch from the picture
SEG = dict(ul="F318", top="F319", ur="F333", mid="F334", ll="F331", lr="F332", low="F335", dot="F336")
DX0 = [-7.35, 0.1, 7.55]  # middle of each digit from the middle of the window
DEEPD = 1.8


def seg(i, name, lit):
    """one segment: the drawn shape, moved out by 1.17 (x) and 1.114 (y) from the middle of the digit as on the picture, 6 % larger"""
    q = T.F[SEG[name]]
    pts, u, v = q.get("pts") or [], q["x"] - 146.275, q["y"] - 49.01
    cx, cy = (2.91, 4.13) if name == "dot" else (1.17 * u, 1.114 * v)
    k = 1.06 if name != "dot" else 1.09
    loop = [[round((a - q["x"]) * k + cx + DX0[i], 3), round((b - q["y"]) * k + cy - 0.1, 3)] for a, b in pts]
    return dict(
        xy=loop,
        h=0.04,
        at=[0, 0, round(-DEEPD + (0.02 if lit else 0.0), 2)],
        colour="#ff3a52" if lit else "#26161a",
        **(dict(glow=1.0) if lit else {}),
    )


ON = [("ul", "top", "mid", "ll", "dot"), ("ul", "top", "ur", "ll", "lr", "low"), ("ur", "lr")]
P.part(
    "display",
    "Three-digit LED display with its window",
    "display",
    dict(
        w=ph(31.0, "S_TOP", "window; the drawing has 30.0", 0.2),
        d=ph(14.3, "S_TOP", "window; the drawing has 14.0", 0.2),
        h=est(0.05, "flush with the face", 0.2),
        corner_r=drw(2.0, "TOP", "F313.r", 0.3),
    ),
    dims=dict(
        opening_w=ph(31.0, "S_TOP", "opening of the cover; its edge is rounded about 0.4 mm", 0.2),
        opening_d=ph(14.3, "S_TOP", "opening of the cover", 0.2),
        opening_corner_r=drw(2.0, "TOP", "F313.r", 0.3),
        digit_depth=ph(
            DEEPD,
            "S_TOP+S_ANGLE",
            "the segments lie this deep behind the face: shift of 13 segments between two solved pictures",
            0.5,
        ),
        digit_h=ph(9.2, "S_TOP", "height of a digit; the drawing has 8.3", 0.15),
        digit_pitch=ph(7.45, "S_TOP", "from digit to digit", 0.1),
        digit_lean_deg=drw(7, "TOP", "F318 to F333 lean to the right", 1.5),
        segment_w=drw(0.85, "TOP", "F319.h", 0.2),
    ),
    look=dict(type="display", style="segment", accent="#ff3a52"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[30.9, 14.2, 0.5], at=[0, 0, -DEEPD - 0.5], r=1.9, colour="#120c0e")]
        + [seg(i, n, n in ON[i]) for i in range(3) for n in SEG]
        + [dict(box=[30.9, 14.2, 0.3], at=[0, 0, -0.3], r=1.9, colour="#160c10", alpha=0.22)],
        base="top face; the lowest solid is the front of the LED module",
        c="photo",
        src="S_TOP+TOP",
        tol=0.25,
    ),
    material="dark smoky window over a red 7-segment module",
    colour="#120c0e",
    finish="smooth, half gloss; under a flash the window looks as grey as the cover",
    light=dict(colour="#ff3a52", where="seven segments and a point for each digit", count=3),
    detail=[
        "Off, all segments show as slightly lighter shapes.",
        "The edge of the opening is rounded and shines as a fine light line.",
        "The picture shows a program number; show any number of your own.",
    ],
    refs=[
        ("TOP", "window F313 and all segments"),
        ("S_TOP", "lit"),
        ("B_EQ", "off, from close up"),
        ("K_PAD", "from close up"),
        ("D_PAD", "from close up, wider"),
    ],
    build=["Dark window flush with the face.", "Three slanted 7-segment digits 1.8 mm behind it, red, with a point after each."],
    unknown=["thickness of the window"],
)

# caps: one long moulding for both level faders and the crossfader, one saddle moulding for the pitch faders
WIDE = [[-8.15, 1.25], [-7.45, 11.75], [-7.15, 12.05], [7.15, 12.05], [7.45, 11.75], [8.15, 1.25]]
NARROW = [[-3.9, 1.25], [-2.95, 11.75], [-2.7, 12.05], [2.7, 12.05], [2.95, 11.75], [3.9, 1.25]]
LINEP = [[-8.15, 1.25], [-7.38, 11.95], [7.38, 11.95], [8.15, 1.25]]
capsize = lambda w, d: dict(
    w=w,
    d=d,
    h=ph(12.05, "S_FRONT+S_REAR+S_RIGHT", "top above the face", 0.15),
    color="#2a2a2c",
    finish="satin",
    line=True,
    line_color="#eef0f2",
)
P.part(
    "fader_cap",
    "Level fader and crossfader cap",
    "fader_cap",
    dict(
        cap=capsize(
            ph(16.3, "S_FRONT+S_TOP+S_ANGLE", "at the base; the drawing has 20.0", 0.3),
            ph(7.8, "S_RIGHT+S_TOP", "at the base; the drawing has 8.0", 0.2),
        )
    ),
    dims=dict(
        top_w=ph(14.9, "S_FRONT+S_TOP", "flat top, long side", 0.3),
        top_d=ph(5.65, "S_RIGHT+S_TOP", "flat top, short side", 0.2),
        underside_above_face=ph(1.25, "S_FRONT+S_REAR", "gap under the cap", 0.15),
        body_h=ph(10.8, "S_FRONT+S_REAR", "height of the cap itself", 0.15),
        line_w=ph(0.6, "S_TOP+S_ANGLE", "white line in a shallow V-notch", 0.15),
        notch_depth=ph(0.2, "S_ANGLE+K_LEFT", "notch over the top and down both ends", 0.1),
        collar_w=ph(10.4, "S_FRONT", "collar under the cap, long side", 0.3),
        collar_d=ph(4.35, "S_RIGHT", "collar under the cap, short side", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=WIDE, d=9, within=dict(pts=NARROW, d=24, turn=90)),
            dict(
                pts=[[-9, 0], [-9, 14], [9, 14], [9, 0], [8.0, 0], [7.2, 11.85], [-7.2, 11.85], [-8.0, 0]],
                d=0.75,
                cut=True,
                colour="#1a1a1b",
            ),
            dict(pts=[[round(a * 0.985, 3), b] for a, b in LINEP], d=0.6, colour="#eef0f2"),
            dict(box=[10.4, 4.35, 1.2], at=[0, 0, 0.1], colour="#161617"),
            dict(box=[2.0, 2.4, 6.0], at=[0, 0, -5.0], colour="#161617"),
        ],
        base="top face; x along the long side",
        c="photo",
        src="S_FRONT+S_REAR+S_RIGHT+K_LEFT",
        tol=0.25,
    ),
    look=dict(type="channel_fader"),
    material="plastic (est)",
    colour="#2a2a2c",
    finish="satin black, white line",
    detail=[
        "A plain wedge that gets smaller toward the top.",
        "The white line lies in a shallow notch, runs along the long side over the top and down both ends.",
        "The manual draws it 20 x 8 mm; every picture shows 16.3 x 7.8.",
    ],
    motion=dict(kind="slide", travel_mm=est(45, "slot 52 mm long minus the stem", 3)),
    refs=[
        ("S_FRONT", "long side and short side"),
        ("K_LEFT", "end with the white line"),
        ("S_TOP", "from above"),
        ("K_PAD", "from close up"),
        ("K_RCA", "right level cap"),
    ],
    build=[
        "Loft from 16.3 x 7.8 mm to 14.9 x 5.65 mm over 10.8 mm.",
        "Cut the notch over the top and the ends and fill it white.",
        "Black collar under it.",
    ],
    unknown=["stem under the cap", "true travel"],
)
SADDLE = [
    [6.4, 0.8],
    [6.35, 2.85],
    [6.1, 2.95],
    [5.17, 3.4],
    [4.58, 4.0],
    [4.12, 4.6],
    [3.77, 5.2],
    [3.48, 5.8],
    [3.27, 6.4],
    [3.11, 7.0],
    [3.01, 7.6],
    [2.94, 8.2],
    [2.83, 10.9],
    [2.7, 11.35],
    [2.45, 11.6],
]
FRONTP = [[5.95, 0.8], [5.9, 2.95], [5.42, 11.35], [5.2, 11.6]]
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(11.9, "S_FRONT+S_TOP", "at the base; the drawing has 12.0", 0.2),
            d=ph(12.8, "S_RIGHT+S_TOP", "at the base; the drawing has 13.0", 0.2),
            h=ph(11.6, "S_FRONT+S_REAR+S_RIGHT", "top above the face; the drawing has 12.0", 0.15),
            color="#2a2a2c",
            finish="satin",
            line=True,
            line_color="#eef0f2",
        )
    ),
    dims=dict(
        base_h=ph(2.1, "S_RIGHT", "upright edge of the base", 0.15),
        neck_d=ph(5.8, "S_RIGHT", "narrowest part", 0.2),
        top_w=ph(10.7, "S_FRONT", "flat top", 0.2),
        top_d=ph(5.6, "S_RIGHT", "flat top", 0.2),
        underside_above_face=ph(0.8, "S_FRONT+S_RIGHT", "gap under the cap", 0.15),
        line_w=ph(0.6, "S_TOP", "white line, flush", 0.15),
        stem_d=ph(3.5, "S_RIGHT", "stem in the slot", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=mir(FRONTP), d=14, within=dict(pts=mir(SADDLE), d=16, turn=90)),
            dict(box=[10.2, 0.6, 0.25], at=[0, 0, 11.38], colour="#eef0f2"),
            dict(box=[1.9, 3.5, 6.0], at=[0, 0, -5.0], colour="#3a3a3c"),
        ],
        base="top face; the saddle is seen from the end of the unit",
        c="photo",
        src="S_RIGHT+S_FRONT+LEFT_D",
        tol=0.2,
    ),
    look=dict(type="pitch_fader"),
    material="plastic (est)",
    colour="#2a2a2c",
    finish="satin black, white line",
    detail=[
        "Saddle: a square base, front and rear sweep up in a hollow curve to a narrow ridge.",
        "White line across the ridge, flush.",
    ],
    motion=dict(kind="slide", travel_mm=est(39, "slot 52 mm long minus the base of the cap", 4)),
    refs=[
        ("LEFT_D", "side outline, F30"),
        ("S_RIGHT", "side outline"),
        ("S_TOP", "from above"),
        ("K_HERO", "left cap from close up"),
        ("S_FRONT", "front"),
    ],
    build=["Pull the saddle outline 11.9 mm wide.", "Taper both ends to 10.7 mm at the top.", "White line on the ridge."],
    unknown=["stem under the cap", "true travel"],
)
P.part(
    "crossfader_slide",
    "Slide in the crossfader slot",
    "fader_slot",
    dict(
        w=ph(20, "S_TOP", "dark cover strip left and right of the cap", 1),
        d=drw(3.0, "TOP", "F343.h"),
        h=est(0.8, "only its top can be seen", 0.5),
    ),
    dims=dict(
        bright_dot_offset=ph(4.6, "S_TOP", "two bright dots left and right of the cap", 0.2),
        bright_dot_dia=ph(1.2, "S_TOP", "bright dot", 0.3),
        depth_below_top=est(4, "it lies in the shadow of the slot", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[20, 2.9, 0.8], colour="#232226"),
            dict(cyl=[1.2, 0.3], at=[-4.6, 0, 0.7], colour="#d9d9d6", metal=True),
            dict(cyl=[1.2, 0.3], at=[4.6, 0, 0.7], colour="#d9d9d6", metal=True),
        ],
        base="its own underside",
        c="photo",
        src="S_TOP",
        tol=0.4,
    ),
    look=dict(type="label"),
    material="black plastic with two metal rivets (est)",
    colour="#232226",
    finish="dull",
    detail=["Moves with the crossfader cap."],
    refs=[
        ("S_TOP", "beside the crossfader cap"),
        ("B_LIT", "crossfader slot of a real unit with a flash"),
        ("K_TOP", "the same, smaller"),
    ],
    build=["Flat dark strip under the slot, two bright dots 4.6 mm from the middle of the cap."],
    unknown=["depth"],
)

for sid, nm, strip, what in (
    ("slot_inside", "Fader frame seen through a level or pitch slot", "#7a4020", "reddish brown strip"),
    ("slot_inside_cross", "Fader seen through the crossfader slot", "#4e5a24", "dull green strip"),
):
    lips = [
        dict(
            box=[1.2, 54, 0.5],
            at=[a, 0, 3.0],
            colour="#74787e" if sid == "slot_inside" else "#141415",
            metal=sid == "slot_inside",
        )
        for a in (-1.15, 1.15)
    ]
    P.part(
        sid,
        nm,
        "fader_slot",
        dict(
            w=est(3.5, "a little wider than the slot, so that no gap shows", 0.5),
            d=est(54, "a little longer than the slot", 2),
            h=est(3.5, "from the strip up to the frame, only guessed from the shadows", 2),
        ),
        dims=dict(
            gap_w=ph(1.1, "B_LIT", "strip between the two lips, against the 3 mm slot", 0.3),
            depth_below_top=est(4, "it lies in the shadow of the slot", 2),
            slot_corner_r=drw(1.0, "TOP", "ends of every slot", 0.2),
        ),
        profile=dict(
            kind="solids",
            solids=[dict(box=[3.5, 54, 0.3], colour=strip)] + lips,
            base="underside of its strip",
            c="photo",
            src="B_LIT",
            tol=0.5,
        ),
        look=dict(type="label"),
        material="metal frame and brown board (est)" if sid == "slot_inside" else "black plastic and a green board (est)",
        colour="#74787e" if sid == "slot_inside" else "#141415",
        finish="plain grey metal, dull strip",
        detail=[
            f"With a flash you see a {what} 1.1 mm wide in the middle and "
            + ("a grey metal lip on each side." if sid == "slot_inside" else "black walls."),
            "On the maker's pictures the slots look simply black.",
        ],
        refs=[("B_LIT", "all five slots with a flash"), ("B_KEYS", "pitch slot"), ("S_TOP", "slots look black")],
        build=["Dark box under the slot: strip in the middle, one lip on each side about 4 mm below the face."],
        unknown=["true depth", "type of the faders"],
        **({"same_as": "slot_inside"} if sid != "slot_inside" else {}),
    )

# ---- 6. sockets and switches -----------------------------------------------------------------------------------------------
GOLD = "#c79a55"


def rca(colour, extra=()):
    return [
        dict(rz=[[3.27, 0], [3.27, 6.0], [3.45, 6.3], [3.85, 6.3], [4.1, 6.0], [4.1, 0], [3.27, 0]], colour=GOLD, metal=True),
        dict(rz=[[1.65, 0], [1.65, 5.6], [2.2, 6.0], [3.25, 6.0], [3.25, 0], [1.65, 0]], colour=colour),
        dict(cyl=[3.4, 0.4], colour="#0a0a0b"),
        *extra,
    ]


RCADIM = dict(
    insulator_dia=ph(6.5, "S_REAR+S_RIGHT", "coloured ring", 0.2), pin_hole_dia=ph(3.3, "S_REAR+S_RIGHT", "dark hole", 0.2)
)
P.part(
    "rca_in",
    "RCA input socket",
    "socket",
    dict(
        dia=ph(8.2, "S_REAR", "gold barrel; the drawing has 8.0", 0.15),
        protrude=ph(6.3, "S_REAR+K_RCA", "barrel out of the sunk panel, it ends 1.7 mm inside the rear edge", 0.5),
    ),
    dims=RCADIM,
    profile=dict(kind="solids", solids=rca("#e2434f"), base="sunk rear panel", c="photo", src="S_REAR", tol=0.3),
    look=dict(type="socket", style="rca_red"),
    material="gold-plated barrel, plastic insulator",
    colour=GOLD + " barrel; red #e2434f for R, white #f1f1ef for L",
    finish="bright gold, rounded rim",
    standard="rca-panel-jack",
    detail=["No nut and no ring: the barrel comes straight through the printed panel.", "R is red, L is white."],
    refs=[("REAR_D", "circles F74 to F89"), ("S_REAR", "straight on"), ("K_RCA", "from close up")],
    build=["Gold tube 8.2 mm wide with a rounded rim, coloured ring in it, dark hole."],
    unknown=["whether two sockets share one block"],
)
P.part(
    "rca_in_white",
    "RCA input socket, white",
    "socket",
    dict(dia=ph(8.2, "S_REAR", "gold barrel", 0.15), protrude=ph(6.3, "S_REAR+K_RCA", "barrel out of the sunk panel", 0.5)),
    dims=RCADIM,
    profile=dict(kind="solids", solids=rca("#f1f1ef"), base="sunk rear panel", c="photo", src="S_REAR", tol=0.3),
    look=dict(type="socket", style="rca_white"),
    material="gold-plated barrel, plastic insulator",
    colour=GOLD + " barrel, white #f1f1ef ring",
    finish="bright gold, rounded rim",
    standard="rca-panel-jack",
    refs=[("REAR_D", "circles F78 to F89"), ("S_REAR", "straight on"), ("K_RCA", "from close up")],
    build=["As rca_in with a white ring."],
    same_as="rca_in",
)


def outblock(colour):
    # on the wall: x = toward the rear of the unit is left ... seen from the right end, y down, height outward
    return [
        dict(box=[10.05, 12.6, 5.6], at=[0, 1.3, -6.0], colour=colour),
        dict(cyl=[9.4, 1.2], at=[0, 0, -0.5], colour=GOLD, metal=True),
        dict(box=[10.3, 0.5, 0.5], at=[0, -5.35, 0.6], colour=GOLD, metal=True),
        dict(box=[4.2, 1.6, 0.6], at=[0, -4.9, 0.7], colour=GOLD, metal=True),
    ]


for s, nm, col in (("", "red", "#e2434f"), ("_white", "white", "#f1f1ef")):
    P.part(
        f"rca_out{s}",
        f"RCA output socket, {nm}",
        "socket",
        dict(
            dia=ph(8.2, "S_RIGHT", "gold barrel", 0.15),
            protrude=ph(6.3, "S_TOP+S_REAR", "barrel; it ends about level with the raised frame", 0.8),
        ),
        dims=dict(
            RCADIM,
            block_w=ph(10.05, "S_RIGHT", "coloured block behind the barrel", 0.2),
            clip_w=ph(10.3, "S_RIGHT", "thin gold bar above the barrel", 0.3),
        ),
        profile=dict(
            kind="solids", solids=rca(col, outblock(col)), base="front of its coloured block", c="photo", src="S_RIGHT", tol=0.3
        ),
        look=dict(type="socket", style="rca_red" if not s else "rca_white"),
        material="gold-plated barrel, coloured plastic block",
        colour=f"{GOLD} barrel, {nm} {col} block and ring",
        finish="bright gold, gloss plastic",
        standard="rca-panel-jack",
        detail=[
            "Its coloured block and the thin gold ground bar above the barrel can be seen through the window and through the clear light bar."
        ],
        refs=[("S_RIGHT", "straight on"), ("S_ANGLE", "at an angle"), ("K_RCA", "white socket at the corner")],
        build=["Coloured block 10 mm wide, gold barrel in front of it, gold ground bar on top."],
        unknown=["length of the block"],
        **({"same_as": "rca_out"} if s else {}),
    )
P.part(
    "jack_635",
    "6.35 mm jack (headphones, mic)",
    "socket",
    dict(dia=ph(9.15, "S_FRONT", "gold bush", 0.15), protrude=est(0.4, "about level with the boss on the angled picture", 0.4)),
    dims=dict(
        hole_dia=ph(6.33, "S_FRONT", "plug hole", 0.15), ring_dia=ph(10.9, "S_FRONT", "dark ring between bush and case", 0.3)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [3.165, -3],
                    [3.165, 0.15],
                    [3.4, 0.4],
                    [3.75, 0.3],
                    [3.95, 0.05],
                    [4.3, 0.15],
                    [4.575, -0.1],
                    [4.575, -3],
                    [3.165, -3],
                ],
                colour=GOLD,
                metal=True,
            ),
            dict(rz=[[4.6, -4], [4.6, -0.9], [5.4, -0.9], [5.4, -4], [4.6, -4]], colour="#1c1c1d"),
            dict(rz=[[3.2, -9], [3.2, -3], [4.5, -3], [4.5, -9.5], [0, -9.5], [0, -9], [3.2, -9]], colour="#0b0b0c"),
            dict(box=[1.1, 3.0, 0.3], at=[0.2, 0.2, -6], colour="#a98a58", metal=True),
            dict(box=[1.1, 3.0, 0.3], at=[-2.1, 0.2, -6], colour="#7a6440", metal=True),
        ],
        base="face of the round boss",
        c="photo",
        src="S_FRONT",
        tol=0.3,
    ),
    look=dict(type="socket", style="jack_6_35 gold"),
    material="gold-plated bush, black plastic body",
    colour=GOLD + " bush, #1c1c1d ring",
    finish="bright gold, two rounded steps",
    standard="jack-6.35-panel",
    detail=[
        "Gold bush with two rounded steps in a dark ring; its spring contacts can be seen in the hole.",
        "The upper half of the dark ring is covered by the tab of the front strip.",
    ],
    refs=[("S_FRONT", "both jacks straight on"), ("S_ANGLE", "at an angle"), ("D_ANGLE", "from the front left")],
    build=["Turned gold bush 9.15 mm wide with a 6.33 mm hole, in a dark ring 10.9 mm wide."],
    unknown=["length inside"],
)
OCT = [[-4.27, 3.9], [4.27, 3.9], [4.27, -1.85], [2.2, -3.9], [-2.2, -3.9], [-4.27, -1.85]]
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=ph(12.1, "K_LEFT+LEFT_D", "metal shell; the drawing has 12.0", 0.2),
        hgt=ph(10.75, "K_LEFT+LEFT_D", "metal shell; the drawing has 10.6", 0.25),
        recess=ph(0.6, "K_LEFT", "the shell lies a little inside the raised field", 0.4),
    ),
    dims=dict(opening_shell_w=L["F27"].w, opening_shell_h=L["F27"].h, tongue_w=L["F28"].w, tongue_h=L["F28"].h),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[12.1, 10.75, 9], at=[0, 0, -9], r=0.4),
            dict(xy=OCT, h=10, at=[0, 0.1, -8.6], cut=True, colour="#1a1a1b"),
            dict(box=[5.6, 3.2, 7.6], at=[0, 0, -8.6], colour="#2c2c2e"),
        ],
        base="front of its shell",
        c="drw",
        src="LEFT_D+K_LEFT",
        tol=0.3,
    ),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, black tongue",
    colour="#a7a7a8",
    finish="plated, plain",
    standard="usb-b-receptacle",
    detail=["The bare square front of the shell shows in the opening, with a black gap round it."],
    refs=[("LEFT_D", "F26 to F29"), ("K_LEFT", "straight on"), ("K_USB", "with the plug in it")],
    build=["Shared USB-B socket, square shell front 12.1 x 10.75 mm, set 0.6 mm back."],
)


def slider(at, hi):
    q = [dict(box=[7.0, 4.2, 0.4], at=[0, 0, -2.4], colour="#0c0c0d")]
    q += [dict(box=[3.4, 3.0, hi + 2.2], at=[at, 0, -2.2], colour="#1b1b1c")]
    q += [dict(box=[0.25, 3.05, 0.3], at=[at + u, 0, hi - 0.25], cut=True, colour="#070708") for u in (-1.26, -0.42, 0.42, 1.26)]
    return q


P.part(
    "slide_switch",
    "Slide switch (startup mode, Input A Select)",
    "switch",
    dict(
        w=drw(7.02, "REAR_D", "F90 and F31 of the left end: opening"),
        hgt=drw(4.2, "REAR_D", "F90 and F31: opening"),
        protrude=ph(3.5, "K_RCA", "lever out of the sunk panel, scaled by the RCA barrels beside it", 1),
    ),
    dims=dict(
        lever_w=R["F91"].w,
        lever_h=R["F91"].h,
        throw=drw(2.1, "REAR_D", "from the drawn stop to the other end of the opening", 0.4),
    ),
    profile=dict(kind="solids", solids=slider(1.05, 3.5), base="wall round the opening", c="drw", src="REAR_D+S_REAR", tol=0.4),
    look=dict(type="switch", style="slide", shape="slide", position=0),
    material="black plastic",
    colour="#1b1b1c",
    finish="dull black, four fine ribs on the lever",
    detail=["Two positions. The lever is as wide as half the opening."],
    motion=dict(kind="slide", axis="along the wall", travel_mm=drw(2.1, "REAR_D", "free way of the lever in its opening", 0.4)),
    refs=[
        ("REAR_D", "F90 to F95"),
        ("LEFT_D", "F31 to F36"),
        ("S_REAR", "Input A Select at Line"),
        ("K_LEFT", "startup switch at Controller"),
        ("K_RCA", "lever at an angle"),
    ],
    build=["Opening 7.0 x 4.2 mm, black inside.", "Lever 3.4 x 3.0 mm with four ribs."],
    unknown=["how far the lever of the startup switch stands out"],
)
P.part(
    "mic_gain_knob",
    "Mic Gain knob",
    "knob",
    dict(
        dia=ph(6.2, "S_REAR+B_IN", "over the knurl; the drawing has 6.5", 0.2),
        protrude=ph(6.0, "S_REAR+K_RCA", "out of the sunk panel, about as long as the RCA barrels", 1),
    ),
    dims=dict(
        hole_dia=ph(7.5, "S_REAR", "round hole in the panel round it: a black gap 0.65 mm wide", 0.2),
        face_dia=ph(5.2, "S_REAR", "flat grey face inside the bevel; the drawing has 5.5", 0.15),
        pointer_w=ph(0.6, "S_REAR+B_IN", "notch", 0.15),
        pointer_len=ph(1.45, "S_REAR+REAR_D+B_IN", "notch, from the edge of the face inward", 0.2),
        knurl_pitch_deg=ph(9, "B_IN", "about 40 fine teeth, counted on a third of the edge", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[7.5, 0.05], colour="#060607"),
            dict(
                xy=[
                    [
                        round((3.1 if i % 2 else 2.86) * math.cos(math.pi * i / 40), 3),
                        round((3.1 if i % 2 else 2.86) * math.sin(math.pi * i / 40), 3),
                    ]
                    for i in range(80)
                ],
                h=6.0,
                within=dict(rz=[[0, 0], [3.2, 0], [3.2, 5.4], [2.6, 6.0], [0, 6.0]]),
            ),
            dict(cyl=[5.1, 0.04], at=[0, 0, 5.98], colour="#4a4a4c"),
            dict(box=[0.6, 1.5, 0.5], at=[0, -1.9, 5.7], cut=True, colour="#1c1c1d"),
        ],
        base="sunk rear panel",
        c="photo",
        src="S_REAR+B_IN",
        tol=0.4,
    ),
    look=dict(type="knob", style="smooth", body_color="#141415", cap_color="#4a4a4c"),
    material="black plastic",
    colour="#141415",
    finish="satin black, fine knurl; grey textured face",
    detail=[
        "Small shaft knob with a fine knurl and a bevel round its flat face, in a round hole that leaves a black gap.",
        "Its pointer is a straight notch in the face, open to the edge.",
    ],
    motion=dict(kind="rotate", axis="out of the rear wall", range_deg=est(270, "usual small potentiometer", 30)),
    refs=[
        ("B_IN", "knurl, bevel and notch from close up"),
        ("REAR_D", "F96 to F99"),
        ("S_REAR", "straight on"),
        ("K_RCA", "from the side"),
    ],
    build=[
        "Cylinder 6.2 mm wide with 40 fine teeth, front edge bevelled to a 5.2 mm face.",
        "Cut the notch 0.6 x 1.45 mm.",
        "Black hole 7.5 mm wide round it.",
    ],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(
        w=ph(3.15, "S_REAR", "the drawing has 3.0", 0.15),
        hgt=ph(7.1, "S_REAR", "the drawing has 7.0", 0.15),
        recess=est(4, "usual depth of the standard slot", 1.5),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(
        corner_r=drw(1.0, "REAR_D", "F121.r"), groove_w=ph(4.3, "S_REAR", "shallow groove from the slot up to the seam", 0.3)
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[3.1, 7.05, 0.2], at=[0, 0, -4], r=1.0, colour="#060607")],
        base="rear wall",
        c="photo",
        src="S_REAR",
        tol=0.2,
    ),
    material="opening in the case",
    colour="#060607",
    finish="dark",
    standard="kensington-slot",
    refs=[
        ("REAR_D", "F121"),
        ("S_REAR", "straight on"),
        ("FUNC", "not named there; the drawing on p.6 of the owner's manual shows it"),
    ],
    build=["Rounded slot through the rear wall, upright."],
)
P.part(
    "usb_cable",
    "USB cable (supplied)",
    "cable",
    dict(
        w=ph(12.0, "K_HERO", "plug body", 0.8),
        hgt=ph(9.2, "K_HERO", "plug body", 0.8),
        protrude=ph(30, "K_HERO", "plug body outside the socket", 1.5),
    ),
    dims=dict(
        relief_dia=ph(7.0, "K_HERO", "ribbed strain relief", 0.8),
        relief_len=ph(10, "K_HERO", "ribbed strain relief", 1),
        cable_dia=ph(3.5, "K_HERO", "cable", 0.5),
        step_at=ph(22, "K_HERO", "the body gets 1.3 mm narrower here", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[12.0, 9.2, 23], r=1.0, colour="#1d1d1f"),
            dict(box=[10.7, 8.4, 7.2], at=[0, 0, 22.8], r=1.0, colour="#1d1d1f"),
            dict(cyl=[7.0, 2.0], at=[0, 0, 30], colour="#1d1d1f"),
            dict(cyl=[5.6, 9.5], at=[0, 0, 30], colour="#1a1a1c"),
            dict(cyl=[7.0, 2.0], at=[0, 0, 33.2], colour="#1d1d1f"),
            dict(cyl=[7.0, 2.6], at=[0, 0, 37.2], colour="#1d1d1f"),
            dict(cyl=[3.5, 40], at=[0, 0, 39], colour="#18181a"),
            dict(box=[8.4, 7.7, 9], at=[0, 0, -9], colour="#a7a7a8", metal=True),
        ],
        base="front of the socket",
        c="photo",
        src="K_HERO",
        tol=1,
    ),
    look=dict(type="label"),
    material="black PVC",
    colour="#1d1d1f",
    finish="matt, raised USB sign in a sunk panel on top",
    detail=["Type B plug at this end, type A at the other (est)."],
    refs=[("K_HERO", "plugged in"), ("K_USB", "plug from close up"), ("SPEC_M", "listed as included")],
    build=["Plug body with a step, three-ring strain relief, round cable."],
    unknown=["length of the cable", "the other plug"],
)

# ---- 7. places: case -------------------------------------------------------------------------------------------------------
P.place("bottom_case", "body", CX, CY, 0)
P.place("top_cover", "cover", T["F2"].x, T["F2"].y, 22.0, parent="body")
P.place("light_bar_left", "body.light_left", drw(9.5, "TOP", "middle of its box, x 0 to 19"), CY, 22.0, parent="body")
P.place("light_bar_right", "body.light_right", drw(297.5, "TOP", "middle of its box, x 288 to 307"), CY, 22.0, parent="body")
P.place("front_strip", "body.front_strip", CX, drw(156.0, "TOP", "between the cover and the front edge"), 15.9, parent="body")
UND = "U_A+U_B+U_C"
for n, x, y in (
    ("rear_left", ph(48.6, UND, "48.5 on the drawing", 0.3), ph(26.4, UND, "26.0 on the drawing", 0.3)),
    ("rear_right", ph(258.3, UND, "258.5 on the drawing", 0.3), ph(26.3, UND, "26.0 on the drawing", 0.3)),
    (
        "front_left",
        ph(39.7, UND, "39.5 on the drawing; the front feet stand further out", 0.3),
        ph(127.7, UND, "128.0 on the drawing", 0.3),
    ),
    ("front_right", ph(267.45, UND, "267.5 on the drawing", 0.3), ph(127.7, UND, "128.0 on the drawing", 0.3)),
):
    P.place("foot", f"body.foot_{n}", x, y, 0, parent="body")
LEDY = (46.3, 58.3, 70.3, 82.0, 93.8, 106.0, 117.6, 129.7)
for i, y in enumerate(LEDY):
    P.place(
        "bar_led",
        f"light_left.led{i + 1}",
        ph(3.6, "K_LEFT", "behind the clear bar", 0.8),
        ph(y, "S_RIGHT+K_LEFT", "read at both ends", 0.3),
        ph(24.0, "S_RIGHT", "upper half of the bar", 0.3),
        parent="body.light_left",
        face="left",
    )
    P.place(
        "bar_led",
        f"light_right.led{i + 1}",
        ph(303.4, "S_RIGHT", "behind the clear bar", 0.8),
        ph(y, "S_RIGHT+K_LEFT", "read at both ends", 0.3),
        ph(24.0, "S_RIGHT", "upper half of the bar", 0.3),
        parent="body.light_right",
        face="right",
    )

for n, x, y, z in SCREWS:
    zt = 0.8 if z < 5 else 1.5
    P.place(
        "bottom_screw",
        f"body.screw_{n}",
        ph(x, "U_A+U_B+U_C", "middle of its recess on three solved pictures", 0.25),
        ph(y, "U_A+U_B+U_C", "middle of its recess", 0.25),
        ph(
            round(z + HEAD, 2),
            "U_A+U_B+U_C",
            f"back of the head; its face is {z:g} above the desk, from the shift between the pictures",
            zt,
        ),
        parent="body",
        face="bottom",
    )
P.place(
    "rating_label",
    "body.rating_label",
    ph(153.4, "U_A", "middle of its edges", 0.3),
    ph(39.25, "U_A", "middle of its edges", 0.3),
    FOOT,
    parent="body",
    face="bottom",
)

# ---- 8. places: top --------------------------------------------------------------------------------------------------------
DEEPZ = F0 - 4.4
DECKS = (("deck_a", "A", "F430", "F357", 0.0), ("deck_b", "B", "F432", "F400", 0.0))
num_ref = lambda n: dict(manual_ref=f"part {n}")
for d, n, wheel, sl, _ in DECKS:
    P.place("wheel_hollow", f"{d}.wheel_hollow", T[wheel].x, T[wheel].y, DEEPZ, parent="cover")
    P.put("touch_wheel", f"{d}.wheel", T[wheel], d, f"Touch wheel, deck {n}", z_base=DEEPZ - 0.6, h=-4.4, **num_ref(19))
    P.place("slider_hollow", f"{d}.slider_hollow", T[sl].x, T[sl].y, DEEPZ, parent="cover")
    P.put("touch_slider", f"{d}.slider", T[sl], d, f"Touch slider, deck {n}", z_base=DEEPZ - 0.6, h=-4.4, **num_ref(13))
for d, ids in (("deck_a", ("F27", "F25", "F26")), ("deck_b", ("F30", "F28", "F29"))):
    for i, f in enumerate(ids):
        P.put(
            "slider_lamp",
            f"{d}.slider_lamp{i + 1}",
            T[f],
            d,
            f"Slider lamp {('left', 'centre', 'right')[i]}",
            z_base=DEEPZ,
            h=-4.4,
            **num_ref(13),
        )
P.place(
    "pad_hollow",
    "fx.pad_hollow",
    ph(153.4, "S_TOP+S_ANGLE", "middle of its outer edges; 153.5 on the drawing", 0.2),
    ph(101.62, "S_TOP+S_ANGLE", "middle of its outer edges; 101.0 on the drawing", 0.25),
    F0 - 4.3,
    parent="cover",
)
P.put(
    "touchpad",
    "fx.touchpad",
    (
        ph(153.35, "S_TOP+S_ANGLE", "middle of the lip; 153.5 on the drawing", 0.2),
        ph(101.02, "S_TOP+S_ANGLE", "middle of the lip; 101.0 on the drawing", 0.25),
    ),
    "fx",
    "KAOSS touchpad",
    z_base=F0 - 4.9,
    h=-4.3,
    **num_ref(10),
)

MIXER = (
    ("F385", "mixer.phones", "Headphone level", None, 1),
    ("F382", "mixer.balance", "Balance between headphone monitor and master", "Balance", 2),
    ("F362", "mixer.master", "Master level", "Master", 3),
    ("F379", "mixer.hi_a", "EQ Hi, deck A", "Hi", 14),
    ("F388", "mixer.mid_a", "EQ Mid, deck A", "Mid", 14),
    ("F391", "mixer.lo_a", "EQ Lo, deck A", "Lo", 14),
    ("F376", "mixer.gain_a", "Gain, deck A", "Gain", 15),
    ("F365", "mixer.gain_b", "Gain, deck B", "Gain", 15),
    ("F359", "mixer.hi_b", "EQ Hi, deck B", "Hi", 14),
    ("F394", "mixer.mid_b", "EQ Mid, deck B", "Mid", 14),
    ("F397", "mixer.lo_b", "EQ Lo, deck B", "Lo", 14),
)
for f, i, n, lab, k in MIXER:
    P.put("knob", i, T[f], "mixer", n, label=lab, angle_deg=0, **num_ref(k))
P.put("encoder_knob", "browse.encoder", T["F368"], "browse", "Browse: choose a song", label="Browse", **num_ref(4))
P.put("encoder_knob", "fx.program", T["F372"], "fx", "Program/value: choose the effect", **num_ref(7))
P.put("key_load", "browse.load_a", T["F262"], "browse", "Load to deck A", cap_text="A", **num_ref(16))
P.put("key_load", "browse.load_b", T["F260"], "browse", "Load to deck B", cap_text="B", **num_ref(16))
P.put(
    "display",
    "fx.display",
    (
        ph(153.45, "S_TOP", "x 137.95 to 168.95; 153.5 on the drawing", 0.15),
        ph(48.8, "S_TOP", "y 41.6 to 55.95; 49.0 on the drawing", 0.2),
    ),
    "fx",
    "Display: effect number, key, tempo",
    **num_ref(5),
)
P.put("key_round_blank", "fx.pad_mode", T["F414"], "fx", "Touchpad mode: Controller, KAOSS Fx, Sampler", **num_ref(6))
P.put("key_round_red", "fx.tap", T["F418"], "fx", "Tap tempo", cap_text="Tap", **num_ref(8))
P.put("key_round_red", "fx.hold", T["F416"], "fx", "Hold the effect", cap_text="Hold", **num_ref(9))
P.put("led", "fx.led_controller", T["F31"], "fx", "Lamp: Sampler or Controller mode", **num_ref(6))
P.put("led", "fx.led_fx", T["F24"], "fx", "Lamp: Controller or KAOSS Fx mode", **num_ref(6))
for d, n, mode, fx, cue, loop, hot, sq, pitch in (
    ("deck_a", "A", "F410", "F408", "F412", "F33", "F32", ("F270", "F268", "F266", "F264"), ("F434", "F435", 119.53)),
    ("deck_b", "B", "F427", "F425", "F429", "F35", "F34", ("F312", "F310", "F308", "F306"), ("F439", None, 119.53)),
):
    P.put("key_round_blank", f"{d}.slider_mode", T[mode], d, f"Touch slider mode, deck {n}", **num_ref(12))
    P.put("key_round", f"{d}.fx", T[fx], d, f"Fx to deck {n}", cap_text="Fx", **num_ref(17))
    P.put("key_round", f"{d}.phones_cue", T[cue], d, f"Headphone cue, deck {n}", cap_icon="headphones", **num_ref(18))
    P.put("led", f"{d}.led_loop", T[loop], d, "Lamp: slider in Loop mode", side_label="Loop", **num_ref(12))
    P.put("led", f"{d}.led_hotcue", T[hot], d, "Lamp: slider in Hot Cue mode", side_label="Hot Cue", **num_ref(12))
    for f, i, nm, kw, k in zip(
        sq,
        ("shift", "play", "sync", "cue"),
        ("Shift", "Play / pause", "Sync", "Cue"),
        (dict(cap_text="Shift"), dict(cap_icon="play_pause"), dict(cap_text="Sync"), dict(cap_text="Cue")),
        (22, 23, 24, 25),
    ):
        P.put("key_square", f"{d}.{i}", T[f], d, f"{nm}, deck {n}", **kw, **num_ref(k))
    s = T[pitch[0]]
    P.put(
        "pitch_cap",
        f"{d}.pitch",
        (s.x, drw(pitch[2], "TOP", "drawn and photographed in the middle of its slot")),
        d,
        f"Pitch fader, deck {n}",
        slot=dict(x=s.x, y0=s.y0, y1=s.y1, w=s.w, corner_r=1.0),
        **num_ref(20),
    )
for f, i, n in (("F351", "mixer.level_a", "A"), ("F347", "mixer.level_b", "B")):
    s = T[f]
    P.put(
        "fader_cap",
        i,
        (s.x, drw(104.0, "TOP", "F352: drawn and photographed in the middle of its slot")),
        "mixer",
        f"Level fader, deck {n}",
        slot=dict(x=s.x, y0=s.y0, y1=s.y1, w=s.w, corner_r=1.0),
        **num_ref(26),
    )
s = T["F343"]
P.put(
    "fader_cap",
    "mixer.crossfader",
    (s.x, s.y),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    cap=capsize(ph(7.8, "S_FRONT+S_TOP", "short side, across", 0.2), ph(16.3, "S_RIGHT+S_TOP", "long side, front to back", 0.3)),
    slot=dict(y=s.y, x0=s.x0, x1=s.x1, w=s.h, corner_r=1.0),
    **num_ref(11),
)
P.place("crossfader_slide", "mixer.crossfader_slide", s.x, s.y, F0 - 4.8, parent="mixer.crossfader")

for i, f in (("deck_a.pitch", "F434"), ("deck_b.pitch", "F439"), ("mixer.level_a", "F351"), ("mixer.level_b", "F347")):
    P.place(
        "slot_inside", f"{i}_slot", T[f].x, T[f].y, est(F0 - 7.5, "its lips lie about 4 mm below the face", 2), parent="cover"
    )
P.place(
    "slot_inside_cross",
    "mixer.crossfader_slot",
    s.x,
    s.y,
    est(F0 - 9.0, "under the slide of the crossfader", 2),
    rot=90,
    parent="cover",
)

# ---- 9. places: walls ------------------------------------------------------------------------------------------------------
YP = 8.0
for f, i, n, part in (
    ("F74", "rear.in_b_r", "In B, right", "rca_in"),
    ("F78", "rear.in_b_l", "In B, left", "rca_in_white"),
    ("F82", "rear.in_a_r", "In A, right", "rca_in"),
    ("F86", "rear.in_a_l", "In A, left", "rca_in_white"),
):
    P.put(part, i, (R[f].x, R[f].y), "rear", n, face="rear", face_y=YP, label=i[-1].upper(), group_label=n[3])
P.put(
    "slide_switch",
    "rear.input_a_select",
    (R["F90"].x, ph(13.0, "S_REAR+REAR_D", "13.0 on the picture, 12.6 on the drawing", 0.4)),
    "rear",
    "Input A Select: line or mic",
    face="rear",
    face_y=YP,
    label="Input A Select",
    side_labels=["Line", "Mic"],
)
P.put(
    "mic_gain_knob",
    "rear.mic_gain",
    (R["F96"].x, ph(16.6, "S_REAR+REAR_D", "16.7 on the picture, 16.1 on the drawing", 0.4)),
    "rear",
    "Mic Gain",
    face="rear",
    face_y=YP,
    label="Mic Gain",
)
P.put(
    "lock_slot",
    "rear.lock",
    (R["F121"].x, ph(15.3, "S_REAR+REAR_D", "15.3 on the picture, 15.0 on the drawing", 0.3)),
    "rear",
    "Security lock slot",
    face="rear",
    face_y=1.2,
)
P.put(
    "rca_out",
    "right.out_r",
    (ph(30.1, "S_RIGHT", "straight picture; 30.05 on the top drawing", 0.2), ph(17.3, "S_RIGHT", "10.7 below the top face", 0.2)),
    "right",
    "Out, right",
    face="right",
    face_x=300.0,
)
P.put(
    "rca_out_white",
    "right.out_l",
    (
        ph(16.05, "S_RIGHT", "straight picture; 16.02 on the top drawing", 0.2),
        ph(17.3, "S_RIGHT", "10.7 below the top face", 0.2),
    ),
    "right",
    "Out, left",
    face="right",
    face_x=300.0,
)
P.put(
    "usb_b",
    "left.usb",
    (L["F26"].x, ph(15.6, "K_LEFT+LEFT_D", "15.4 on the picture, 15.7 on the drawing", 0.3)),
    "left",
    "USB type B",
    face="left",
    face_x=3.6,
)
P.put(
    "slide_switch",
    "left.startup_mode",
    (
        ph(34.2, "K_LEFT+LEFT_D", "34.4 on the picture, 34.0 on the drawing", 0.3),
        ph(12.9, "K_LEFT+LEFT_D", "13.0 on the picture, 12.3 on the drawing", 0.5),
    ),
    "left",
    "Startup mode: Controller or Standalone",
    face="left",
    face_x=4.4,
)
P.put(
    "jack_635",
    "front.phones",
    (
        ph(99.5, "S_FRONT", "straight picture, the sign above it stands at 99.5 too", 0.2),
        ph(JZ, "S_FRONT", "12.6 below the top face", 0.2),
    ),
    "front",
    "Headphones",
    face="front",
    face_y=157.35,
)
P.put(
    "jack_635",
    "front.mic",
    (ph(207.5, "S_FRONT", "straight picture", 0.2), ph(JZ, "S_FRONT", "12.6 below the top face", 0.2)),
    "front",
    "Mic",
    face="front",
    face_y=157.35,
)
P.place(
    "usb_cable",
    "left.usb_cable",
    ph(-1.5, "K_HERO", "front of the plug body", 0.8),
    L["F26"].x,
    ph(15.6, "K_LEFT+LEFT_D", "middle of the socket", 0.4),
    face="left",
    shown=False,
    parent="left.usb",
)

# ---- 10. printing ----------------------------------------------------------------------------------------------------------
WHITE, BLACK = "#e4e5e8", "#111112"
GLOSS = "gloss black on the matt cover: seen by its shine"


def word(text, box, color=WHITE, **kw):
    P.text(text, T.box(*box), color=color, **kw)


for t, box in (
    ("Balance", (57.5, 6.5, 69.5, 10)),
    ("Master", (80.4, 6.5, 91.2, 10)),
    ("Master", (66.9, 25, 76, 28.4)),
    ("Loop", (25, 40, 31.7, 43.6)),
    ("Loop", (275.6, 40, 282.2, 43.6)),
    ("Hi", (109.5, 6.5, 113.2, 10)),
    ("Mid", (108.5, 28.6, 114.6, 32)),
    ("Lo", (109.7, 50.5, 113.5, 54)),
    ("Gain", (131, 6.5, 138.4, 10)),
    ("Gain", (169, 6.5, 176.3, 10)),
    ("Hi", (194, 6.5, 197.2, 10)),
    ("Mid", (192.8, 28.6, 198.6, 32)),
    ("Lo", (193.7, 50.5, 197.7, 54)),
    ("Browse", (148, 16.8, 159, 20.3)),
    ("Controller", (124.6, 47.6, 137.8, 50.8)),
    ("KAOSS Fx", (125, 56, 138.6, 59.4)),
    ("A", (108.8, 137.8, 115, 146.2)),
    ("B", (193, 137.8, 198.2, 146.2)),
):
    word(t, box)
P.print(
    "printed_text",
    [23.44, 48.6, 33.19, 51.1],
    "TOP+S_TOP",
    text="Hot Cue",
    size_mm=2.5,
    color=WHITE,
    note="0.2 mm left and 0.3 mm in front of the drawn place on the photographed unit",
)
P.print(
    "printed_text",
    [273.85, 48.4, 283.59, 50.9],
    "TOP+S_TOP",
    text="Hot Cue",
    size_mm=2.5,
    color=WHITE,
    note="0.2 mm right and 0.1 mm in front of the drawn place on the photographed unit",
)
word("Sampler", (126, 40, 137.8, 44), "#1a1a1b", note=GLOSS + "; second use with SHIFT")
SIGNS = (
    (("F245", "F246", "F247"), "headphones", WHITE, None),
    (("F248", "F249", "F250"), "headphones, small", WHITE, None),
    (("F121", "F122", "F123"), "headphones", BLACK, "; over the headphone jack"),
    (("F66", "F67"), "microphone, lying at an angle", BLACK, "; over the mic jack"),
    (("F108",), "USB sign, turned 90 degrees", BLACK, "; over the USB socket"),
)


def upright(text, box, deg, src="TOP", **kw):
    """a word that runs along the end of the unit: rect is the word before it is turned round its middle by rot_deg (clockwise)"""
    q = T.box(*box)
    long, tall = float(q.h), float(q.w)
    P.print(
        "printed_text",
        [float(q.x) - long / 2, float(q.y) - tall / 2, float(q.x) + long / 2, float(q.y) + tall / 2],
        src,
        text=text,
        size_mm=round(tall, 2),
        rot_deg=deg,
        color=BLACK,
        note=GLOSS,
        **kw,
    )


upright("Controller", (5.4, 20.8, 9, 34.0), 90)
upright("Standalone", (5.4, 37.4, 9, 52.2), 90)
upright("L", (298.2, 14.8, 301.4, 17), -90)
upright("Out", (298.2, 21, 301.4, 25.8), -90)
upright("R", (298.2, 28.9, 301.4, 31.2), -90)
P.print(
    "printed_dots",
    [6.21, 34.14, 6.97, 37.07],
    "TOP",
    points=[[6.59, 34.52], [6.59, 36.68]],
    dot_mm=0.76,
    color=BLACK,
    note=GLOSS + "; the two places of the startup switch below",
)
P.brand([215.0, 15.6, 254.4, 26.8], "TOP", "product name and its second line, gloss black")
P.brand([261.0, 15.7, 278.5, 22.4], "TOP", "maker logo, gloss black")
KT = 1.5
KEYW = "#e9ebf0"


def sign(ids, what, color, dx=0.0, dy=0.0, **kw):
    """a sign with its true shapes out of the top drawing"""
    q = [T.F[i] for i in ids]
    ring = lambda f: f.get("pts") or [
        [f["x"] + f["dia"] / 2 * math.cos(math.pi * n / 12), f["y"] + f["dia"] / 2 * math.sin(math.pi * n / 12)]
        for n in range(24)
    ]
    shapes = [[[round(a + dx, 2), round(b + dy, 2)] for a, b in ring(f)] for f in q]
    xs, ys = [a for p in shapes for a, _ in p], [b for p in shapes for _, b in p]
    P.print("printed_icon", [min(xs), min(ys), max(xs), max(ys)], "TOP", icon=what, outlines=shapes, color=color, **kw)


for t, box in (
    ("Shift", (38.2, 140, 47.4, 144.2)),
    ("Sync", (66.2, 140, 75.2, 145)),
    ("Cue", (81, 140, 88.4, 144.2)),
    ("Shift", (218.2, 140, 227.4, 144.2)),
    ("Sync", (246.2, 140, 255.2, 145)),
    ("Cue", (261, 140, 268.4, 144.2)),
    ("Fx", (16.8, 56.8, 21.6, 61.2)),
    ("Fx", (285.8, 56.8, 290.6, 61.2)),
    ("Tap", (172.4, 47.3, 178.6, 51.6)),
    ("Hold", (172.2, 64.3, 178.8, 68)),
):
    word(t, box, KEYW, level=KT)
for ids, what, col, where in SIGNS:
    sign(ids, what, col, **(dict(note=GLOSS + where) if where else {}))
for ids in (("F285", "F286", "F287"), ("F302", "F303", "F304")):
    sign(ids, "play_pause: two bars, then a triangle that points right", KEYW, level=KT)
for ids in (("F404", "F405", "F406"), ("F421", "F422", "F423")):
    sign(ids, "headphones", KEYW, level=KT)
for t, box in (("A", (137, 32.4, 139.2, 35.6)), ("B", (168, 32.4, 170, 35.6))):
    word(t, box, level=float(LOADH) + 0.03)
RW = "#c9cbcf"
for t, box in (  # [x0, z0, x1, z1] read on the straight rear picture; the manual draws Line, Mic and their dots 2.8 mm too low
    ("Input", (208.3, 17.75, 214.6, 20.2)),
    ("A", (205.5, 17.8, 207.5, 20.8)),
    ("Select", (196.9, 17.8, 204.8, 20.35)),
    ("Line", (212.35, 11.6, 216.85, 14.05)),
    ("Mic", (196.15, 11.75, 200.65, 14.25)),
    ("Mic Gain", (178.05, 9.3, 189.2, 11.75)),
    ("R", (268.1, 8.75, 269.65, 11.1)),
    ("In", (260.9, 8.75, 263.0, 11.1)),
    ("L", (254.25, 8.8, 255.5, 11.15)),
    ("R", (238.15, 8.85, 239.75, 11.2)),
    ("In", (230.9, 8.85, 233.05, 11.25)),
    ("L", (224.3, 8.9, 225.6, 11.25)),
    ("B", (261.1, 12.1, 262.9, 15.0)),
    ("A", (230.95, 12.25, 233.05, 15.15)),
):
    P.text(
        t,
        list(box),
        "S_REAR+REAR_D",
        face="rear",
        color=RW,
        note="on the sunk panel" + ("; larger than the words beside it" if t in "AB" else ""),
    )
P.print(
    "printed_dots",
    [201.4, 12.3, 211.05, 13.2],
    "S_REAR",
    face="rear",
    points=[[201.74, 12.77], [210.6, 12.67]],
    dot_mm=0.85,
    color=RW,
    note="one dot beside each word of the switch, in line with it",
)

# ---- 11. proof and words ---------------------------------------------------------------------------------------------------
P.extra["top_panel"] = dict(
    wells=[
        dict(rect=[24.9, 55.55, 102.1, 132.75], r=38.6, depth_mm=4.4, what="touch wheel, deck A"),
        dict(rect=[204.95, 55.55, 282.15, 132.75], r=38.6, depth_mm=4.4, what="touch wheel, deck B"),
        dict(rect=[32.2, 31.8, 94.8, 52.4], r=10.3, depth_mm=4.4, what="touch slider, deck A"),
        dict(rect=[212.2, 31.7, 274.8, 52.3], r=10.3, depth_mm=4.4, what="touch slider, deck B"),
        dict(rect=[120.7, 74.0, 186.1, 129.25], r=2.0, depth_mm=4.3, what="touchpad"),
    ]
)
# the underside: every place in the unit's own axes, read on U_A laid flat at the level of the label
LW, BIN = "#e6e8ea", "#1f1f21"


def low(kind, rect, what=None, **kw):
    return dict(kind=kind, rect=rect, src="U_A", c="photo", tol=0.3, **(dict(what=what) if what else {}), **kw)


low_text = lambda t, x0, y0, x1, y1, size: low(
    "printed_text",
    [x0, y0, x1, y1],
    text=t,
    size_mm=size,
    color=LW,
    on="body.rating_label",
    reads="from below with the rear edge up: from high x to low x",
)
P.extra["bottom_panel"] = dict(
    note="x from the left end and y from the rear edge as on the top, so seen from below with the rear edge up the words run from high x to low x and stand upright. Read on one picture laid flat with its solved camera, +-0.3 mm. First label; a later unit has a shorter one.",
    prints=[
        low("printed_fill", LABEL, "the label itself: black film, corners 1.5 mm", corner_r=1.5, color=BIN),
        low("brand_mark", [183.1, 30.1, 193.4, 33.9], "maker name: leave blank"),
        low_text("MODEL: KAOSS DJ", 170.3, 36.2, 193.2, 38.2, 2.0),
        low("approval_mark", [163.1, 30.9, 169.4, 34.9], "FCC"),
        low("approval_mark", [155.2, 30.5, 162.0, 35.8], "CE"),
        low("approval_mark", [149.5, 30.0, 154.3, 35.0], "crossed-out bin"),
        low("printed_fill", [149.9, 36.3, 154.0, 37.4], "bar under the bin", color=LW),
        low("approval_mark", [143.0, 30.7, 149.0, 35.0], "tick mark in a triangle"),
        low("approval_mark", [136.7, 30.2, 142.2, 35.5], "10 in a round arrow"),
        low("number_zone", [113.2, 28.9, 135.0, 34.5], "white field with the serial number: leave it blank", color="#f1f1ee"),
        low_text(
            "This device complies with Part 15 of the FCC Rules. Operation is subject to the following two",
            119.6,
            40.6,
            193.3,
            42.0,
            1.35,
        ),
        low_text(
            "conditions: (1) This device may not cause harmful interference, and (2) this device must accept",
            117.5,
            42.4,
            193.3,
            43.6,
            1.35,
        ),
        low_text(
            "any interference received, including interference that may cause undesired operation.",
            125.4,
            44.2,
            193.3,
            45.3,
            1.35,
        ),
        low_text("CAN ICES-3 B / NMB-3 B", 172.7, 46.3, 193.3, 47.5, 1.3),
        low_text("MADE IN CHINA", 115.1, 46.0, 126.2, 47.5, 1.3),
        low(
            "printed_text",
            [115.1, 47.9, 148.2, 49.2],
            "one line: designed and engineered by the maker, Japan; leave the company name out",
            size_mm=1.2,
            color=LW,
            on="body.rating_label",
        ),
    ],
)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("S_TOP", "work/flat.json", note="")
for k, n, t in (
    ("S_ANGLE", "angle", "from the front right"),
    ("S_TOP", "top", "from above"),
    ("K_HERO", "hero", "from the front left; read by hand on a 1141 px picture"),
    ("S_FRONT", "front", "straight on the front; edges only, one coordinate for each mark"),
    ("S_REAR", "rear", "straight on the rear; edges only, one coordinate for each mark"),
    ("S_RIGHT", "right", "straight on the right end; edges only, one coordinate for each mark"),
    ("K_LEFT", "left", "straight on the left end; edges only, one coordinate for each mark"),
    ("U_A", "underA-pinhole", "underside; feet and screw recesses. The lens bends the picture by up to 0.3 mm at the corners"),
    ("U_B", "underB-pinhole", "underside of another unit; feet and screw recesses"),
    ("U_C", "underC-pinhole", "underside of a third unit; feet and screw recesses"),
):
    P.camera_file(k, f"work/cam-{n}.json", note=t)
P.gaps = [
    "Bottom: measured on three pictures of used units (0.3 mm in plan). How deep the screw heads sit is less sure (0.8 mm for five of them, 1.5 mm for the two front corners and the ends); what the round hollow in the middle is for is not known.",
    "The rating label is the one of an early unit. A later unit has a shorter label; read the note in bottom_panel.",
    "Inside: no picture, teardown, service manual or parts list was found. Wall thickness, screw posts, boards and fader stems are estimates or left open.",
    "Height of the top face: the manual draws 28.4 mm, the straight pictures give 27.7 at the ends and 28.1 in the middle (slightly crowned cover, feet pressed flat). 28.0 +-0.4 is used and the cover is given flat. All heights of controls count from the face and do not depend on this.",
    "Published height is 42 mm; desk to knob pointer comes out at 41.4 mm.",
    "The manual draws the level and crossfader caps 20 x 8 mm, the wheels 75 mm and the pad frame 61 x 51 mm; the pictures show 16.3 x 7.8, 77.2 and 65.4 x 55.25. The pictures are used.",
    "The manual draws the words Line and Mic on the rear 2.8 mm lower than they are on every real unit. The pictures are used for the whole rear print.",
    "Weight: 730 g on the maker's page, 750 g in the manual.",
    "Spare parts: no shop with single pieces of this unit was found.",
    "The left end is known from one 1200 px picture and the manual drawing (0.3 mm).",
    "Not measured: how far the two slide switch levers and the Mic Gain knob stand out (scaled by eye against the RCA barrels, +-1 mm), depth of the slots, cable length.",
]
P.brief = dict(
    summary="Small, flat, black two-deck DJ controller: a boat-shaped tub with a level black cover, clear light bars that glow blue to violet round both ends, two sunk touch wheels, two sunk touch sliders and a sunk touchpad in the middle; blue-lit knob pointers, milky keys and a red three-digit display.",
    start_from="No measured device shares its shapes. Take sockets from the shared parts; build the case, the light bars and the hollows from `parts.json`.",
    new_shapes=[
        "Case like a boat: leaning walls, curved underside, thin rim (profile.solids of bottom_case).",
        "Clear light bars round both ends, lower half frosted, with a step over the USB socket and arches over the outputs.",
        "Cover with a rolled rear edge and arches over the sockets.",
        "Sunk touch surfaces with sloping sides: round, long and square.",
        "Knob with a clear pointer rib that runs over the edge and down the side, and a lit ring under the skirt.",
        "Pitch cap shaped like a saddle.",
    ],
)
P.play = [
    "Headphone knob: headphone level. Balance: between the master and the headphone monitor. Master: output level.",
    "Browse knob: chooses a song; with SHIFT it moves between levels. Load A / Load B: load the song to that deck.",
    "Display: effect number or value, with SHIFT the key or scale.",
    "Touchpad mode key: Controller, KAOSS Fx or Sampler; two lamps show which.",
    "Program/value knob: effect, with SHIFT key and scale. Tap: tempo, held down for automatic BPM. Hold: keeps the effect when the finger leaves the pad.",
    "Touchpad: x and y control of the effect, of the software or of the sampler.",
    "Touch slider mode key: normal, Loop or Hot Cue; two lamps show which. Touch slider: nudge left and right, scratch switch in the middle; loops or hot cues in the other modes.",
    "Touch wheel: scratch or bend, with SHIFT search. Pitch fader: tempo of the deck.",
    "Hi, Mid, Lo, Gain, level fader and crossfader: as on every mixer.",
    "Fx: sends the pad effect to that deck. Headphone key: deck to the headphones; with SHIFT the light bars show the master level.",
    "Shift: second functions. Play/pause (with SHIFT key lock), Sync, Cue.",
    "Light bars at both ends: level meter of deck A (left) and deck B (right).",
    "Left end switch: Controller or Standalone when the power comes on. Rear switch: input A is line or mic.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
